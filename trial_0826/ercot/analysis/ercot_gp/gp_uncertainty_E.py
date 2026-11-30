#!/usr/bin/env python3
"""Prompt 68 part 2 — EMULATOR GP uncertainty maps of the two committed GPs (no PCM, no CRC).

EMULATOR. The two GPs are rebuilt by the SAME code path prompt 66 used for the emulator truth
(`emulator_E.fit_emulator`, truth = committed): V1 = house fit (`ercot_gp_status.fit`, D-1025
FlexGP, Adam 700 steps, float32, torch.manual_seed(0)); E1 = fit definition v2 (`FitV2`, MAP,
L-BFGS-B, 16 restarts). Training rows = the n* = 48 grading rows of n0_E read ONLY through
`analysis.ercot_gp.ercot_gp_loader.load` (never random_E). The hyperparameters are asserted
equal to `emulator_E_params_committed.json` and to `committed_configs.json` before any map is
drawn; the posterior mean is asserted equal to `emulator_E.true_f`.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    $PY analysis/emulator_E/knee_E.py compute                 # first: the lane fronts and K1 knees (part 1)
    $PY analysis/ercot_gp/gp_uncertainty_E.py compute          # gp_uncertainty_E*.csv + gp_uncertainty_E.json
    $PY analysis/ercot_gp/gp_uncertainty_E.py fig              # assert every plotted number against the csvs, then figs/fig_gp_uncertainty_committed.png
    $PY analysis/ercot_gp/gp_uncertainty_E.py all

Two posterior sds, both in the original units (MWh, $) and divided by the rule-v2 bar B_j:
  latent sd        sd of f(u) (no noise term)            `ercot_gp_status.latent_sd_t`
  observation sd   sd of y(u) = f(u) + eps (with noise)   `gp.predict_t` (lik(model(x)))
Panels (a)-(e) show the LATENT sd. Panel (f) shows the LOO predictive sd (noise-inclusive, the
same closed form as 54's loo_nlpd: `gp.loo_t`) against |LOO residual|.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ERCOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EMU_DIR = os.path.join(ERCOT, "analysis", "emulator_E")
for p in (EMU_DIR, ERCOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import emulator_E as em  # noqa: E402  (pins bo-gp-qparego, sets torch threads as 66 did)
import knee_E as kn  # noqa: E402

LABEL = "EMULATOR"
SITES = kn.SITES
UCOLS = kn.UCOLS
N_SOBOL = 2 ** 12
SOBOL_SEED = 6868
SLICE_N = 41
SLICE_AX = ("270", "274")
FIGS = os.path.join(HERE, "figs")
FIG = os.path.join(FIGS, "fig_gp_uncertainty_committed.png")
CSV_SITES = os.path.join(HERE, "gp_uncertainty_E.csv")
CSV_SLICE = os.path.join(HERE, "gp_uncertainty_E_slice.csv")
CSV_LOO = os.path.join(HERE, "gp_uncertainty_E_loo.csv")
CSV_SUMMARY = os.path.join(HERE, "gp_uncertainty_E_summary.csv")
JSON_OUT = os.path.join(HERE, "gp_uncertainty_E.json")
TOL_HYP_PARAMS = 1e-4         # refit vs emulator_E_params_committed.json (66 recorded <= 7.4e-5 vs the committed record)
TOL_HYP_COMMITTED = 1e-3      # refit vs committed_configs.json
TOL_MEAN = {"V1": 50.0, "E1": 100.0}   # |posterior mean - true_f| (MWh, $); 66 recorded 17.4 MWh / 4.8e-6 $


# --------------------------------------------------------------------------- #
# the two committed GPs, by 66's code path
# --------------------------------------------------------------------------- #

def build_gps(log=print):
    from analysis.ercot_gp import ercot_gp_status as S
    from analysis.ercot_gp.ercot_gp_partb import hyper, FitV2
    em.set_truth("committed")
    emu = em.load_emulator()
    P = emu["P"]
    cc = json.load(open(em.CONFIGS))
    assert cc["n_star"] == em.N_STAR and P["configs_file"].endswith("committed_configs.json")
    X, U, Y, meta = em.real_start_set()                    # n0_E through the real 54 loader, sobol order
    Un = U.to_numpy(float)
    assert Un.shape == (48, 6) and list(map(str, U.index)) == P["start_set"]["keys"]
    assert np.allclose(Un, np.asarray(P["start_set"]["U"], float), atol=1e-12)
    assert np.allclose(Y[em.SEATED].to_numpy(float), np.asarray(P["start_set"]["real_Y"], float), rtol=1e-12)
    gps, checks = {}, {}
    for o in em.SEATED:
        c = cc["objectives"][o]
        fdef = em._truth_fit_def("committed", o, cc)
        y = Y[o].to_numpy(float)
        if fdef == "v2":
            sig = float(c["sigma_c"])
            gp = FitV2(Un, y, 1e-9, tuple(c["cfg"]), sigma_c=sig, measured=False)
            assert gp.converged, o
        else:
            gp = S.fit(Un, y, S.Arm(c["arm"], tuple(c["cfg"]), "inferred"), 0.0)
        h = hyper(gp)
        ref = P["objectives"][o]
        assert ref["fit"]["fit_definition"] == fdef, (o, fdef, ref["fit"])
        ls_ref = np.asarray([ref["hyperparameters"]["ls_u"][s] for s in SITES], float)
        ls_com = np.asarray([c["hyperparameters"]["lengthscales_u"][s] for s in SITES], float)
        rel = {"ls_u_vs_params": float(np.max(np.abs(np.asarray(h["ls_u"]) / ls_ref - 1))),
               "outputscale_vs_params": float(abs(h["outputscale_sd_t"] / ref["hyperparameters"]["outputscale_sd_t"] - 1)),
               "noise_vs_params": float(abs(h["noise_sd_raw"] / ref["hyperparameters"]["noise_sd_raw"] - 1)),
               "ls_u_vs_committed": float(np.max(np.abs(np.asarray(h["ls_u"]) / ls_com - 1))),
               "outputscale_vs_committed": float(abs(h["outputscale_sd_t"] / c["hyperparameters"]["outputscale_sd_t"] - 1)),
               "noise_vs_committed": float(abs(h["noise_sd_raw"] / c["hyperparameters"]["noise_sd_raw"] - 1))}
        for k, v in rel.items():
            tol = TOL_HYP_PARAMS if k.endswith("params") else TOL_HYP_COMMITTED
            assert v <= tol, (o, k, v, tol)
        # LOO metrics == the committed record (the fit IS the committed one)
        lo = S.loo(gp, y, S.Arm(c["arm"], tuple(c["cfg"]), "inferred"), 0.0)
        assert int(lo["metrics"]["cov95"]) == int(c["loo_cov95"][0]), (o, lo["metrics"]["cov95"], c["loo_cov95"])
        assert abs(lo["metrics"]["rmse"] / float(c["loo_rmse"]) - 1) <= 1e-3, (o, lo["metrics"]["rmse"], c["loo_rmse"])
        # posterior mean == the frozen truth
        Uchk = em.VERTICES
        mu, _ = gp.predict_t(Uchk)
        dev = float(np.abs(mu - emu["f"][o](Uchk)).max())
        assert dev <= TOL_MEAN[o], (o, dev)
        gps[o] = gp
        checks[o] = {"fit_definition": fdef, "arm": c["arm"], "cfg": list(c["cfg"]), "hyperparameters": h,
                     "rel_diff": rel, "loo_cov95": int(lo["metrics"]["cov95"]), "loo_rmse": float(lo["metrics"]["rmse"]),
                     "posterior_mean_vs_true_f_max_abs_on_vertices": dev, "sigma_c": float(c["sigma_c"]),
                     "converged": bool(getattr(gp, "converged", True)), "mode_gap_nats": float(getattr(gp, "mode_gap_nats", np.nan))}
        log(f"[gp {o}] {fdef} {c['arm']}: ls_u {np.round(h['ls_u'], 4).tolist()} os_sd {h['outputscale_sd_t']:.6g} noise_sd "
            f"{h['noise_sd_raw']:.6g}; max rel diff vs params {max(v for k, v in rel.items() if k.endswith('params')):.2e}, "
            f"vs committed {max(v for k, v in rel.items() if k.endswith('committed')):.2e}; LOO cov95 {lo['metrics']['cov95']}; "
            f"mean vs true_f {dev:.3g}")
    return gps, checks, Un, Y


def sds(gp, U):
    """(mean, latent sd, observation sd) in original units."""
    from analysis.ercot_gp import ercot_gp_status as S
    U = np.atleast_2d(np.asarray(U, float))
    mu, sd_obs = gp.predict_t(U)
    sd_lat = S.latent_sd_t(gp, U)
    noise = S.noise_sd(gp)[1]
    assert np.all(sd_obs >= sd_lat - 1e-6 * sd_obs)
    assert np.allclose(sd_obs ** 2, sd_lat ** 2 + noise ** 2, rtol=2e-3), "obs sd^2 != latent sd^2 + noise sd^2"
    return mu, sd_lat, sd_obs


def nearest_train(U, U0):
    U = np.atleast_2d(U)
    D = np.sqrt(((U[:, None, :] - U0[None, :, :]) ** 2).sum(-1))
    return D.min(1)


# --------------------------------------------------------------------------- #
# compute
# --------------------------------------------------------------------------- #

def compute(write=True, log=print):
    from scipy.stats import qmc
    from analysis.ercot_gp import ercot_gp_status as S
    gps, checks, U0, Y = build_gps(log)
    B = kn.bars()
    kdf = pd.read_csv(kn.CSV_KNEE, float_precision="round_trip")
    fdf = pd.read_csv(kn.CSV_FRONTS, float_precision="round_trip")
    # sites
    Us = qmc.Sobol(6, scramble=True, seed=SOBOL_SEED).random(N_SOBOL)
    Uv = em.VERTICES
    lf = fdf[fdf.front.str.startswith("lane") & fdf.in_box].sort_values(["front", "order"])
    Ul = lf[UCOLS].to_numpy(float)
    kk = kdf[kdf.knee == "K1"].dropna(subset=["u_110"])
    Uk = kk[[f"u_{s}" for s in SITES]].to_numpy(float)
    blocks = [("sobol", Us, [""] * len(Us)), ("vertex", Uv, [""] * len(Uv)),
              ("train", U0, [f"n0_E:{i + 1}" for i in range(len(U0))]),
              ("lane_front", Ul, [f"{a}:{int(b)}" for a, b in zip(lf["front"], lf["order"])]),
              ("knee_K1", Uk, list(kk["front"])), ("u_all_zeros", np.zeros((1, 6)), [""]), ("u_all_ones", np.ones((1, 6)), [""])]
    rows = []
    hull = em.in_hull(U0, Us)
    for kind, U, tags in blocks:
        d = nearest_train(U, U0)
        res = {o: sds(gps[o], U) for o in em.SEATED}
        inh = hull if kind == "sobol" else (np.ones(len(U), bool) if kind == "train" else em.in_hull(U0, U))
        for i in range(len(U)):
            r = {"label": LABEL, "kind": kind, "tag": tags[i], "dist_train": float(d[i]), "in_hull": bool(inh[i])}
            r.update({c: float(U[i, j]) for j, c in enumerate(UCOLS)})
            for o in em.SEATED:
                mu, sl, so = res[o]
                r[f"mean_{o}"] = float(mu[i]); r[f"latent_sd_{o}"] = float(sl[i]); r[f"obs_sd_{o}"] = float(so[i])
                r[f"latent_sd_{o}_over_B"] = float(sl[i] / B[o]); r[f"obs_sd_{o}_over_B"] = float(so[i] / B[o])
            rows.append(r)
    sdf = pd.DataFrame(rows)
    # slice over (u_270, u_274), the other four at the lane-0 K1 knee
    k0 = kdf[(kdf.front == "lane0") & (kdf.knee == "K1")].iloc[0]
    fixed = {s: float(k0[f"u_{s}"]) for s in SITES if s not in SLICE_AX}
    g = np.linspace(0, 1, SLICE_N)
    G1, G2 = np.meshgrid(g, g, indexing="ij")
    Ug = np.zeros((SLICE_N * SLICE_N, 6))
    for j, s in enumerate(SITES):
        Ug[:, j] = G1.ravel() if s == SLICE_AX[0] else (G2.ravel() if s == SLICE_AX[1] else fixed[s])
    srows = []
    sl = {o: sds(gps[o], Ug)[1] for o in em.SEATED}
    for i in range(len(Ug)):
        r = {"label": LABEL, f"u_{SLICE_AX[0]}": float(Ug[i, SITES.index(SLICE_AX[0])]),
             f"u_{SLICE_AX[1]}": float(Ug[i, SITES.index(SLICE_AX[1])])}
        r.update({f"fixed_u_{s}": v for s, v in fixed.items()})
        for o in em.SEATED:
            r[f"latent_sd_{o}_over_B"] = float(sl[o][i] / B[o])
        srows.append(r)
    sldf = pd.DataFrame(srows)
    # LOO (noise-inclusive predictive sd, 54's loo_t closed form) at the 48 training designs
    lrows = []
    for o in em.SEATED:
        mu, sd, t = gps[o].loo_t()
        y = Y[o].to_numpy(float)
        assert np.allclose(t, y, rtol=1e-6)
        for i in range(len(y)):
            lrows.append({"label": LABEL, "objective": o, "key": f"n0_E:{i + 1}", "loo_sd": float(sd[i]),
                          "loo_abs_resid": float(abs(y[i] - mu[i])), "loo_sd_over_B": float(sd[i] / B[o]),
                          "loo_abs_resid_over_B": float(abs(y[i] - mu[i]) / B[o]), "loo_z": float((y[i] - mu[i]) / sd[i])})
    ldf = pd.DataFrame(lrows)
    # summary table
    summ = []
    sob = sdf[sdf.kind == "sobol"]; ver = sdf[sdf.kind == "vertex"]; kne = sdf[sdf.kind == "knee_K1"]
    for o in em.SEATED:
        col = f"latent_sd_{o}_over_B"
        noise = S.noise_sd(gps[o])[1]
        summ.append({"label": LABEL, "objective": o, "fit_definition": checks[o]["fit_definition"], "B": B[o],
                     "sigma_c_over_B": checks[o]["sigma_c"] / B[o], "noise_sd_over_B": noise / B[o],
                     "median_latent_sd_over_B_sobol": float(sob[col].median()),
                     "median_latent_sd_over_B_sobol_in_hull": float(sob[sob.in_hull][col].median()),
                     "median_latent_sd_over_B_sobol_out_hull": float(sob[~sob.in_hull][col].median()),
                     "n_sobol_in_hull": int(sob.in_hull.sum()),
                     "median_latent_sd_over_B_vertices": float(ver[col].median()),
                     "max_latent_sd_over_B_vertices": float(ver[col].max()),
                     "median_latent_sd_over_B_knees_K1": float(kne[col].median()),
                     "latent_sd_over_B_u0": float(sdf[sdf.kind == "u_all_zeros"][col].iloc[0]),
                     "latent_sd_over_B_u1": float(sdf[sdf.kind == "u_all_ones"][col].iloc[0]),
                     "frac_sobol_latent_sd_over_B_gt_1": float((sob[col] > 1).mean()),
                     "frac_sobol_obs_sd_over_B_gt_1": float((sob[f"obs_sd_{o}_over_B"] > 1).mean()),
                     "median_latent_sd_over_B_train": float(sdf[sdf.kind == "train"][col].median()),
                     "median_latent_sd_over_B_lane_front": float(sdf[sdf.kind == "lane_front"][col].median()),
                     "loo_rms_z": float(np.sqrt((ldf[ldf.objective == o]["loo_z"] ** 2).mean())),
                     "loo_cov95": int((ldf[ldf.objective == o]["loo_z"].abs() <= 1.96).sum())})
    mdf = pd.DataFrame(summ)
    for o in em.SEATED:
        assert int(mdf[mdf.objective == o]["loo_cov95"].iloc[0]) == checks[o]["loo_cov95"]
    if write:
        sdf.to_csv(CSV_SITES, index=False, float_format="%.10g")
        sldf.to_csv(CSV_SLICE, index=False, float_format="%.10g")
        ldf.to_csv(CSV_LOO, index=False, float_format="%.10g")
        mdf.to_csv(CSV_SUMMARY, index=False, float_format="%.10g")
        with open(JSON_OUT, "w") as fh:
            json.dump({"label": LABEL, "truth": "committed", "gps": checks, "B": B,
                       "sites": {"sobol": {"n": N_SOBOL, "seed": SOBOL_SEED, "scramble": True}, "vertices": 64, "train": 48,
                                 "lane_front": int(len(Ul)), "knee_K1": list(kk["front"])},
                       "slice": {"axes": list(SLICE_AX), "n": SLICE_N, "fixed": fixed, "fixed_at": "lane 0 K1 knee"},
                       "hull": "in_hull = convex combination of the 48 training designs (LP feasibility, emulator_E.in_hull)",
                       "sd_definitions": {"latent": "ercot_gp_status.latent_sd_t: sd of f(u), no noise term, original units",
                                          "observation": "gp.predict_t: sd of y = f + eps (noise included), original units",
                                          "loo": "gp.loo_t: closed-form LOO predictive sd (noise-inclusive), 54's loo_nlpd definition"},
                       "generated_utc": em.now()}, fh, indent=1, default=float)
            fh.write("\n")
    return sdf, sldf, ldf, mdf


# --------------------------------------------------------------------------- #
# figure (assert-before-draw)
# --------------------------------------------------------------------------- #

def _read():
    return (pd.read_csv(CSV_SITES, float_precision="round_trip"), pd.read_csv(CSV_SLICE, float_precision="round_trip"),
            pd.read_csv(CSV_LOO, float_precision="round_trip"), pd.read_csv(CSV_SUMMARY, float_precision="round_trip"))


V1_RTOL, V1_ATOL_RAW, V1_ATOL_B = 5e-3, 60.0, 5e-3      # float32 house-fit wobble (see docstring of _assert_frozen)
RAW_COLS = ("mean_V1", "latent_sd_V1", "obs_sd_V1", "loo_sd", "loo_abs_resid", "B")


def _assert_frozen(log=print):
    """Refit the two GPs by 66's code path, recompute every value and assert == csv.

    Tolerance: E1 (fit v2, float64) is bit-identical from fit to fit: rtol 1e-6. The V1 house fit is float32 Adam:
    a fresh process reproduces the frozen truth exactly, but the SECOND fit inside one process (the Makefile runs
    compute then fig in one process) differs by 1.4e-6 in lengthscale, 24 MWh in the posterior mean and 0.17 % in the
    latent sd. V1 cells therefore get rtol 5e-3 with an absolute floor of 60 MWh on raw-unit columns and 5e-3 on
    B-unit / z columns. The csvs hold the first-fit values, which equal `emulator_E_params_committed.json`."""
    got = _read()
    new = compute(write=False, log=lambda *a, **k: None)
    for a, b, nm in zip(got, new, ("sites", "slice", "loo", "summary")):
        assert list(a.columns) == list(b.columns) and len(a) == len(b), nm
        cols = [c for c in a.columns if a[c].dtype != object]
        A, Bm = a[cols].to_numpy(float), b[cols].to_numpy(float)
        if "objective" in a.columns:
            v1 = np.repeat((a["objective"].to_numpy() == "V1")[:, None], len(cols), axis=1)
        else:
            v1 = np.repeat(np.asarray(["V1" in c for c in cols])[None, :], len(a), axis=0)
        raw = np.repeat(np.asarray([c in RAW_COLS for c in cols])[None, :], len(a), axis=0)
        rtol = np.where(v1, V1_RTOL, 1e-6)
        atol = np.where(v1, np.where(raw, V1_ATOL_RAW, V1_ATOL_B), 1e-9)
        ok = np.isclose(A, Bm, rtol=rtol, atol=atol, equal_nan=True)
        assert ok.all(), (nm, [(cols[j], A[i, j], Bm[i, j]) for i, j in np.argwhere(~ok)[:5]])
        for c in a.columns:
            if a[c].dtype == object:
                assert (a[c].fillna("").astype(str).to_numpy() == b[c].fillna("").astype(str).to_numpy()).all(), (nm, c)
    log(f"[assert] sites {len(got[0])}, slice {len(got[1])}, loo {len(got[2])}, summary {len(got[3])} rows == recomputed")
    return got


def fig(log=print):
    from emulator_E_report import _plt, _bold
    sdf, sldf, ldf, mdf = _assert_frozen(log)
    kdf = pd.read_csv(kn.CSV_KNEE, float_precision="round_trip")
    plt = _plt()
    plt.rcParams.update({"axes.titlesize": 11})
    figure, axes = plt.subplots(2, 3, figsize=(19, 11))
    cols = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    sob, ver, tr, lf, kne = (sdf[sdf.kind == k] for k in ("sobol", "vertex", "train", "lane_front", "knee_K1"))
    u0, u1 = sdf[sdf.kind == "u_all_zeros"].iloc[0], sdf[sdf.kind == "u_all_ones"].iloc[0]
    # (a, b) latent sd / B vs distance to the nearest training design
    for j, o in enumerate(em.SEATED):
        ax = axes[0, j]
        col = f"latent_sd_{o}_over_B"
        m = mdf[mdf.objective == o].iloc[0]
        ax.scatter(sob["dist_train"], sob[col], s=6, color="0.6", alpha=0.5, label=f"Sobol 2^12 (median {m['median_latent_sd_over_B_sobol']:.2f})")
        ax.scatter(tr["dist_train"], tr[col], s=18, marker="^", color="tab:green", label=f"48 training designs (median {m['median_latent_sd_over_B_train']:.2f})", zorder=3)
        ax.scatter(lf["dist_train"], lf[col], s=22, color=cols[0], edgecolor="black", lw=0.4, label=f"lane-front designs ({len(lf)}; median {m['median_latent_sd_over_B_lane_front']:.2f})", zorder=4)
        ax.scatter(ver["dist_train"], ver[col], s=40, marker="x", color="black", lw=1.2, label=f"64 vertices (median {m['median_latent_sd_over_B_vertices']:.2f})", zorder=5)
        ax.scatter(kne["dist_train"], kne[col], s=160, marker="*", color="gold", edgecolor="black", lw=0.8, label=f"K1 knees ({m['median_latent_sd_over_B_knees_K1']:.2f})", zorder=6)
        ax.scatter([u0["dist_train"]], [u0[col]], s=90, marker="s", color="tab:red", edgecolor="black", lw=0.8, zorder=7, label=f"u = 0 ({u0[col]:.2f})")
        ax.scatter([u1["dist_train"]], [u1[col]], s=90, marker="D", color="tab:red", edgecolor="black", lw=0.8, zorder=7, label=f"u = 1 ({u1[col]:.2f})")
        ax.axhline(1.0, color="firebrick", ls="--", lw=1)
        ax.axhline(m["noise_sd_over_B"], color="tab:purple", ls=":", lw=1.2)
        ax.text(0.02, 0.97, f"B = {m['B']:,.0f}; noise sd / B {m['noise_sd_over_B']:.2f} (dotted)\nsigma_c / B {m['sigma_c_over_B']:.2f}\n"
                            f"median sd/B: in hull {m['median_latent_sd_over_B_sobol_in_hull']:.2f} ({int(m['n_sobol_in_hull'])} pts)\n"
                            f"out of hull {m['median_latent_sd_over_B_sobol_out_hull']:.2f}, vertices {m['median_latent_sd_over_B_vertices']:.2f}\n"
                            f"Sobol with sd/B > 1: {100 * m['frac_sobol_latent_sd_over_B_gt_1']:.1f} %",
                transform=ax.transAxes, va="top", fontsize=8.5, fontweight="bold", bbox=dict(facecolor="white", alpha=0.85, lw=0))
        ax.set_xlabel("Euclidean distance (u) to the nearest training design")
        ax.set_ylabel(f"latent sd of {o} / B_{o}")
        ax.set_title(f"({'ab'[j]}) EMULATOR — {o} latent sd / B vs distance to data")
        ax.legend(fontsize=7.5, loc="lower right")
        _bold(ax)
    # (c, d) 2-D slice, same colour scale
    vmax = float(max(sldf[f"latent_sd_{o}_over_B"].max() for o in em.SEATED))
    k0 = kdf[(kdf.front == "lane0") & (kdf.knee == "K1")].iloc[0]
    fixed_txt = ", ".join(f"u_{s} = {sldf[f'fixed_u_{s}'].iloc[0]:.0f}" for s in SITES if s not in SLICE_AX)
    for j, o in enumerate(em.SEATED):
        ax = axes[0, 2] if j == 0 else axes[1, 0]
        col = f"latent_sd_{o}_over_B"
        piv = sldf.pivot(index=f"u_{SLICE_AX[1]}", columns=f"u_{SLICE_AX[0]}", values=col)
        im = ax.pcolormesh(piv.columns.to_numpy(float), piv.index.to_numpy(float), piv.to_numpy(float), vmin=0, vmax=vmax,
                           cmap="viridis", shading="nearest")
        ax.scatter(tr[f"u_{SLICE_AX[0]}"], tr[f"u_{SLICE_AX[1]}"], s=14, color="white", edgecolor="black", lw=0.5, label="48 training designs (projected)")
        ax.plot(k0[f"u_{SLICE_AX[0]}"], k0[f"u_{SLICE_AX[1]}"], "*", color="gold", ms=18, mec="black", label="lane 0 K1 knee")
        cb = figure.colorbar(im, ax=ax)
        cb.set_label(f"latent sd / B (shared scale 0 to {vmax:.2f})", fontweight="bold")
        for t in cb.ax.get_yticklabels():
            t.set_fontweight("bold")
        ax.set_xlabel(f"u_{SLICE_AX[0]}"); ax.set_ylabel(f"u_{SLICE_AX[1]}")
        ax.set_title(f"({'cd'[j]}) EMULATOR — {o} latent sd / B, slice (u_270, u_274)")
        ax.text(0.03, 0.80, f"other sites at the lane-0 K1 knee:\n{fixed_txt}", transform=ax.transAxes, va="top", fontsize=8.5,
                fontweight="bold", bbox=dict(facecolor="white", alpha=0.85, lw=0))
        ax.legend(fontsize=8, loc="upper left")
        _bold(ax)
    # (e) along the lane-0 chain
    ax = axes[1, 1]
    ch = sdf[(sdf.kind == "lane_front") & sdf.tag.str.startswith("lane0:")].copy()
    ch["order"] = ch.tag.str.split(":").str[1].astype(int)
    ch = ch.sort_values("order")
    for j, o in enumerate(em.SEATED):
        ax.plot(ch["order"], ch[f"latent_sd_{o}_over_B"], "-o", color=cols[j], ms=5, label=f"{o} latent sd / B")
    i1 = int(kdf[(kdf.front == "lane0") & (kdf.knee == "K1")]["order"].iloc[0])
    i2 = int(kdf[(kdf.front == "lane0") & (kdf.knee == "K2")]["order"].iloc[0])
    ax.axvline(i1, color="gold", lw=2.5, alpha=0.9, label=f"K1 knee (chain #{i1})")
    ax.axvline(i2, color="0.4", lw=1.5, ls="--", label=f"K2 knee (chain #{i2})")
    ax.axhline(1.0, color="firebrick", ls="--", lw=1)
    ax.set_xlabel("lane 0 front, chain order (0 = low-V1 end, all-PEM side; last = low-E1 end)")
    ax.set_ylabel("latent sd / B_j")
    ax.set_title("(e) EMULATOR — latent sd / B along the lane-0 chain")
    ax.legend(fontsize=8)
    _bold(ax)
    # (f) LOO calibration
    ax = axes[1, 2]
    for j, o in enumerate(em.SEATED):
        d = ldf[ldf.objective == o]
        m = mdf[mdf.objective == o].iloc[0]
        ax.scatter(d["loo_sd_over_B"], d["loo_abs_resid_over_B"], s=30, color=cols[j], edgecolor="black", lw=0.4,
                   label=f"{o} (LOO cov95 {int(m['loo_cov95'])}/48, rms z {m['loo_rms_z']:.2f})")
    lim = float(max(ldf["loo_sd_over_B"].max(), ldf["loo_abs_resid_over_B"].max())) * 1.05
    xx = np.linspace(0, lim, 2)
    ax.plot(xx, xx, "-", color="0.4", lw=1, label="|resid| = sd")
    ax.plot(xx, 1.96 * xx, "--", color="0.4", lw=1, label="|resid| = 1.96 sd")
    ax.set_xlim(0, lim); ax.set_ylim(0, lim)
    ax.set_xlabel("LOO predictive sd (noise-inclusive) / B_j")
    ax.set_ylabel("|LOO residual| / B_j")
    ax.set_title("(f) EMULATOR — LOO calibration, 48 training designs")
    ax.legend(fontsize=8)
    _bold(ax)
    figure.suptitle("EMULATOR — posterior sd of the committed GPs (V1 house fit, E1 fit v2) in B_j units; (a)-(e) latent sd, (f) LOO sd",
                    fontweight="bold")
    figure.tight_layout()
    os.makedirs(FIGS, exist_ok=True)
    figure.savefig(FIG, dpi=140)
    log(f"[fig] {os.path.relpath(FIG, ERCOT)}")


def md_tables(log=print):
    sdf, sldf, ldf, mdf = _read()
    J = json.load(open(JSON_OUT))
    log("| objective | fit | sigma_c / B | fitted noise sd / B | median latent sd / B: Sobol 2^12 | in hull (n) | out of hull | 64 vertices (max) | five K1 knees | u = 0 | u = 1 | training designs | lane-front designs | Sobol with latent sd/B > 1 | Sobol with obs sd/B > 1 | LOO cov95 | LOO rms z |")
    log("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for _, m in mdf.iterrows():
        log(f"| {m['objective']} | {m['fit_definition']} | {m['sigma_c_over_B']:.3f} | {m['noise_sd_over_B']:.3f} | {m['median_latent_sd_over_B_sobol']:.3f} | "
            f"{m['median_latent_sd_over_B_sobol_in_hull']:.3f} ({int(m['n_sobol_in_hull'])}) | {m['median_latent_sd_over_B_sobol_out_hull']:.3f} | "
            f"{m['median_latent_sd_over_B_vertices']:.3f} ({m['max_latent_sd_over_B_vertices']:.3f}) | {m['median_latent_sd_over_B_knees_K1']:.3f} | "
            f"{m['latent_sd_over_B_u0']:.3f} | {m['latent_sd_over_B_u1']:.3f} | {m['median_latent_sd_over_B_train']:.3f} | "
            f"{m['median_latent_sd_over_B_lane_front']:.3f} | {100 * m['frac_sobol_latent_sd_over_B_gt_1']:.1f} % | "
            f"{100 * m['frac_sobol_obs_sd_over_B_gt_1']:.1f} % | {int(m['loo_cov95'])}/48 | {m['loo_rms_z']:.2f} |")
    log("")
    log("| objective | fit | ARD lengthscales (u; 110/140/146/163/270/274) | outputscale sd | noise sd (raw) | max rel diff vs emulator_E_params_committed.json | vs committed_configs.json | mean vs true_f (max abs, 64 vertices) |")
    log("|---|---|---|---|---|---|---|---|")
    for o, c in J["gps"].items():
        h = c["hyperparameters"]; r = c["rel_diff"]
        log(f"| {o} | {c['fit_definition']} ({c['arm']}) | {' / '.join(f'{v:.4f}' for v in h['ls_u'])} | {h['outputscale_sd_t']:.6g} | {h['noise_sd_raw']:.6g} | "
            f"{max(v for k, v in r.items() if k.endswith('params')):.1e} | {max(v for k, v in r.items() if k.endswith('committed')):.1e} | {c['posterior_mean_vs_true_f_max_abs_on_vertices']:.3g} |")
    log("")
    ch = sdf[(sdf.kind == "lane_front") & sdf.tag.str.startswith("lane0:")].copy()
    ch["order"] = ch.tag.str.split(":").str[1].astype(int)
    ch = ch.sort_values("order")
    log("| lane-0 chain # | u (110/140/146/163/270/274) | dist to data | V1 latent sd / B | E1 latent sd / B |")
    log("|---|---|---|---|---|")
    for _, r in ch.iterrows():
        log(f"| {int(r['order'])} | {'/'.join(f'{r[c]:.2f}' for c in UCOLS)} | {r['dist_train']:.3f} | {r['latent_sd_V1_over_B']:.2f} | {r['latent_sd_E1_over_B']:.2f} |")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["compute", "fig", "all", "tables"])
    a = ap.parse_args(argv)
    if a.cmd in ("compute", "all"):
        compute()
    if a.cmd in ("fig", "all"):
        fig()
    if a.cmd == "tables":
        md_tables()
    return 0


if __name__ == "__main__":
    sys.exit(main())
