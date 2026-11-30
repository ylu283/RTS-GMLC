#!/usr/bin/env python3
"""Prompt 68 part 1 — EMULATOR knee points of the committed-GP fronts (no PCM, no CRC).

EMULATOR. Every front here is the emulator's truth (posterior mean of the committed
GPs: V1 house fit, E1 fit v2). Nothing enters a ledger, the plan or a decision row.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    $PY analysis/emulator_E/knee_E.py compute     # knee_E_committed.csv, knee_E_fronts_committed.csv, knee_E_stability_committed.csv
    $PY analysis/emulator_E/knee_E.py fig         # assert every plotted number against the csvs, then figs/fig_knee_committed.png
    $PY analysis/emulator_E/knee_E.py all         # both

Fronts (all evaluated with the frozen truth `emulator_E.true_f`, variant committed):
  (a) best-known   `runs_compact/EMU_extras_committed.json` best_known.front (f only, no u);
  (b) lane k       the non-dominated set (true f) of the 32 designs of s0 lane k (r1-r4 waves);
  (c) plug-in      r0 plug-in front `plugin_front_u` re-evaluated with the truth, then the
                   non-dominated subset (the plug-in front is non-dominated under the r0
                   posterior mean, not under the truth).
Every front is clipped to the R box (f_V1 < R_V1 and f_E1 < R_E1) before any knee computation.

Knees on the clipped front, both objectives normalized to [0, 1] (min -> 0, max -> 1):
  K1  largest signed perpendicular distance to the chord between the two extreme points
      (Das 1999 / Branke 2004); signed = toward the utopia point (0, 0).
  K2  smallest Euclidean distance to the utopia point (0, 0).
Trade-off slope at a knee = (E1[i+1] - E1[i-1]) / (V1[i+1] - V1[i-1]) between the knee's
neighbours on the V1-sorted front; $ per MWh equals $M per TWh.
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
for p in (HERE, ERCOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import emulator_E as em  # noqa: E402

LABEL = "EMULATOR"
VARIANT = "committed"
SCEN = "s0"
LANES = (0, 1, 2, 3, 4)
ROUNDS = (1, 2, 3, 4)
SITES = ["110", "140", "146", "163", "270", "274"]
UCOLS = [f"u_{s}" for s in SITES]
MWCOLS = [f"mw_{s}" for s in SITES]
EXTRAS = os.path.join(em.RUNS, "EMU_extras_committed.json")
POOL_B = os.path.join(ERCOT, "analysis", "pool", "pool_ed1b_v2.csv")
CSV_KNEE = os.path.join(HERE, "knee_E_committed.csv")
CSV_FRONTS = os.path.join(HERE, "knee_E_fronts_committed.csv")
CSV_STAB = os.path.join(HERE, "knee_E_stability_committed.csv")
FIG = os.path.join(em.FIGS, "fig_knee_committed.png")
TOL_BOUND = 1e-9              # u within TOL_BOUND of 0 / 1 counts as "at the bound" (55 snaps at 1e-12)
TOL_F = 1e-3                  # |true_f(u) - f_* column| tolerance (MWh, $); recorded max 2e-6
FRONTS = ["best_known"] + [f"lane{k}" for k in LANES] + ["plugin"]


# --------------------------------------------------------------------------- #
# inputs (read-only)
# --------------------------------------------------------------------------- #

def truth():
    em.set_truth(VARIANT)
    emu = em.load_emulator()
    assert emu["P"]["truth"] == VARIANT and emu["P"]["configs_file"].endswith("committed_configs.json")
    land = json.load(open(em.LANDING_R))
    R = np.asarray([float(land["R"][o]) for o in em.SEATED], float)
    assert np.allclose(R, emu["R"], rtol=0, atol=1e-6), ("landing_R != emulator R", R, emu["R"])
    assert abs(R[0] - 3977491.39) < 0.01 and abs(R[1] - 8163727647.92) < 0.01, R      # prompt 68 §0
    return emu, R


def bars():
    """B_j: emulator_E.B (prompt-66 brief values) asserted against the rule-v2 table pool_ed1b_v2.csv."""
    t = pd.read_csv(POOL_B).set_index("id")
    B = {o: float(em.B[o]) for o in em.SEATED}
    for o in em.SEATED:
        assert abs(B[o] / float(t.loc[o, "B_j"]) - 1) < 1e-3, (o, B[o], t.loc[o, "B_j"])
    assert B["E1"] == 1.862e6 and B["V1"] == 18739.0, B
    return B


def pmax():
    ds = json.load(open(em.DS_PATH))
    assert [s["site"] for s in ds["sites"]] == SITES, "site order"
    return np.asarray([float(s["gen_pmax"]) for s in ds["sites"]], float)


def lane_designs(k):
    """(U (32, 6), F (32, 2)) of s0 lane k: design_matrix u_* and objectives_EMULATOR f_V1 / f_E1 (true f)."""
    U, F = [], []
    for r in ROUNDS:
        w = os.path.join(HERE, "waves", f"methods_E_EMU_{VARIANT}_{SCEN}_s{k}_r{r}")
        dm = pd.read_csv(os.path.join(w, "design_matrix.csv"), float_precision="round_trip").sort_values("index")
        ob = pd.read_csv(os.path.join(w, "objectives_EMULATOR.csv"), float_precision="round_trip").sort_values("index")
        assert (dm["index"].to_numpy() == ob["index"].to_numpy()).all() and len(dm) == 8, w
        assert not ob["suspect"].astype(bool).any() and (ob["R1"].to_numpy(float) <= 1.0).all(), w
        U.append(dm[UCOLS].to_numpy(float))
        F.append(ob[["f_V1", "f_E1"]].to_numpy(float))
    U, F = np.vstack(U), np.vstack(F)
    assert U.shape == (32, 6) and np.all((U >= 0) & (U <= 1)) and not np.any((U > 0) & (U < 1e-9))
    dev = np.abs(em.true_f(U) - F).max(0)
    assert np.all(dev <= TOL_F), ("objectives_EMULATOR f != true_f(u)", k, dev)
    return U, F


def plugin_designs():
    X = json.load(open(EXTRAS))
    assert X["variant"] == VARIANT and X["truth"] == VARIANT
    U = np.asarray(X["r0_plugin"][VARIANT]["plugin_front_u"], float)
    assert U.shape[1] == 6 and np.all((U >= 0) & (U <= 1))
    return U, em.true_f(U), X


# --------------------------------------------------------------------------- #
# knee definitions (pure functions; tested on a toy front in test_knee_E.py)
# --------------------------------------------------------------------------- #

def clip_box(F, R):
    """Mask of the rows strictly inside the R box (minimization)."""
    F = np.atleast_2d(np.asarray(F, float))
    return np.all(F < np.asarray(R, float), axis=1)


def normalize(F):
    """Each objective of the (clipped) front to [0, 1]: min -> 0, max -> 1."""
    F = np.asarray(F, float)
    lo, hi = F.min(0), F.max(0)
    assert np.all(hi > lo), "degenerate front (zero range)"
    return (F - lo) / (hi - lo)


def knee_points(F):
    """Knees of a 2-objective non-dominated set F (n >= 3). Returns a dict with the V1-sorted order,
    normalized coordinates, signed chord distance d1, utopia distance d2 and the K1 / K2 indices
    (indices refer to the sorted front)."""
    F = np.asarray(F, float)
    assert F.ndim == 2 and F.shape[1] == 2 and len(F) >= 3, F.shape
    order = np.argsort(F[:, 0], kind="stable")
    Fs = F[order]
    assert np.all(np.diff(Fs[:, 1]) < 0), "front not strictly non-dominated after sorting by f1"
    X = normalize(Fs)
    assert np.allclose(X[0], [0, 1]) and np.allclose(X[-1], [1, 0]), "extremes are not (0,1) and (1,0)"
    # chord between the extremes (0, 1) -> (1, 0): x + y = 1; signed distance toward (0, 0)
    d1 = (1.0 - X[:, 0] - X[:, 1]) / np.sqrt(2.0)
    d2 = np.sqrt((X ** 2).sum(1))
    k1, k2 = int(np.argmax(d1)), int(np.argmin(d2))
    return {"order": order, "F_sorted": Fs, "X": X, "d_chord": d1, "d_utopia": d2, "K1": k1, "K2": k2}


def slope_at(Fs, i):
    """Trade-off slope dE1/dV1 between the neighbours of point i on the V1-sorted front ($/MWh = $M/TWh);
    one-sided at an end point."""
    lo, hi = max(i - 1, 0), min(i + 1, len(Fs) - 1)
    return float((Fs[hi, 1] - Fs[lo, 1]) / (Fs[hi, 0] - Fs[lo, 0]))


def chain_position(u):
    at1 = [s for s, v in zip(SITES, u) if v >= 1 - TOL_BOUND]
    at0 = [s for s, v in zip(SITES, u) if v <= TOL_BOUND]
    frac = [f"{s}={v:.3f}" for s, v in zip(SITES, u) if TOL_BOUND < v < 1 - TOL_BOUND]
    return "+".join(at1) or "-", "+".join(at0) or "-", "+".join(frac) or "-"


# --------------------------------------------------------------------------- #
# compute
# --------------------------------------------------------------------------- #

def fronts_raw(emu, R):
    """{name: (U or None, F)} of the raw (unclipped) candidate sets, plus the dominated-removal counts."""
    out, info = {}, {}
    _, _, X = plugin_designs()
    Fb = np.asarray(X["best_known"]["front"], float)
    assert em.pareto_mask(Fb).all(), "best-known front has dominated rows"
    out["best_known"] = (None, Fb)
    info["best_known"] = {"n_raw": int(len(Fb)), "n_dominated": 0}
    for k in LANES:
        U, F = lane_designs(k)
        m = em.pareto_mask(F)
        out[f"lane{k}"] = (U[m], F[m])
        info[f"lane{k}"] = {"n_raw": int(len(F)), "n_dominated": int((~m).sum())}
    Up, Fp, _ = plugin_designs()
    m = em.pareto_mask(Fp)
    out["plugin"] = (Up[m], Fp[m])
    info["plugin"] = {"n_raw": int(len(Fp)), "n_dominated": int((~m).sum())}
    return out, info


def compute(write=True, log=print):
    emu, R = truth()
    B = bars()
    pm = pmax()
    raw, info = fronts_raw(emu, R)
    P = emu["P"]
    frows, krows = [], []
    knees = {}
    for name in FRONTS:
        U, F = raw[name]
        inbox = clip_box(F, R)
        n_clip = int((~inbox).sum())
        Fc = F[inbox]
        Uc = U[inbox] if U is not None else None
        kp = knee_points(Fc)
        o = kp["order"]
        Fs, Us = kp["F_sorted"], (Uc[o] if Uc is not None else None)
        # fronts csv: every raw point, flags, sorted order for the kept ones
        pos = -np.ones(len(F), int)
        pos[np.where(inbox)[0][o]] = np.arange(len(Fc))
        for i in range(len(F)):
            r = {"front": name, "raw_index": i, "in_box": bool(inbox[i]), "order": int(pos[i]),
                 "f_V1_MWh": F[i, 0], "f_E1_usd": F[i, 1]}
            for j, c in enumerate(UCOLS):
                r[c] = U[i, j] if U is not None else np.nan
            if inbox[i]:
                r["x_V1"] = kp["X"][pos[i], 0]; r["x_E1"] = kp["X"][pos[i], 1]
                r["d_chord"] = kp["d_chord"][pos[i]]; r["d_utopia"] = kp["d_utopia"][pos[i]]
            else:
                r["x_V1"] = r["x_E1"] = r["d_chord"] = r["d_utopia"] = np.nan
            frows.append(r)
        knees[name] = {}
        for kd in ("K1", "K2"):
            i = kp[kd]
            u = Us[i] if Us is not None else None
            at1, at0, frac = chain_position(u) if u is not None else ("-", "-", "-")
            r = {"label": LABEL, "front": name, "knee": kd, "order": i, "n_raw": info[name]["n_raw"],
                 "n_dominated_removed": info[name]["n_dominated"], "n_clipped": n_clip, "n_front": int(len(Fc)),
                 "f_V1_MWh": Fs[i, 0], "f_E1_usd": Fs[i, 1], "f_V1_TWh": Fs[i, 0] / 1e6, "f_E1_musd": Fs[i, 1] / 1e6,
                 "x_V1": kp["X"][i, 0], "x_E1": kp["X"][i, 1], "d_chord": kp["d_chord"][i], "d_utopia": kp["d_utopia"][i],
                 "slope_musd_per_TWh": slope_at(Fs, i), "sites_at_1": at1, "sites_at_0": at0, "sites_frac": frac}
            for j, s in enumerate(SITES):
                r[f"u_{s}"] = u[j] if u is not None else np.nan
                r[f"mw_{s}"] = u[j] * pm[j] if u is not None else np.nan
            r["mw_total"] = float(np.sum(u * pm)) if u is not None else np.nan
            krows.append(r)
            knees[name][kd] = {"u": u, "f": Fs[i]}
        log(f"[knee {name}] raw {info[name]['n_raw']} dominated {info[name]['n_dominated']} clipped {n_clip} front {len(Fc)}: "
            f"K1 #{kp['K1']} {np.round(Fs[kp['K1']] / 1e6, 4).tolist()} d {kp['d_chord'][kp['K1']]:.4f}; "
            f"K2 #{kp['K2']} {np.round(Fs[kp['K2']] / 1e6, 4).tolist()} d {kp['d_utopia'][kp['K2']]:.4f}")
    # stability
    srows = []
    lane_names = [f"lane{k}" for k in LANES]
    U1 = np.asarray([knees[n]["K1"]["u"] for n in lane_names])
    U2 = np.asarray([knees[n]["K2"]["u"] for n in lane_names])
    F1 = np.asarray([knees[n]["K1"]["f"] for n in lane_names])
    Bv = np.asarray([B["V1"], B["E1"]])

    def pair_max(U):
        D = np.sqrt(((U[:, None, :] - U[None, :, :]) ** 2).sum(-1))
        return float(D.max()), [int(v) for v in np.unravel_index(np.argmax(D), D.shape)]

    def is_vertex(u):
        return bool(np.all((u <= TOL_BOUND) | (u >= 1 - TOL_BOUND)))

    d1, pair1 = pair_max(U1)
    d2, pair2 = pair_max(U2)
    same_vertex = all(is_vertex(u) for u in U1) and all(np.allclose(u, U1[0], atol=TOL_BOUND) for u in U1)
    srows.append({"item": "K1 across lanes 0-4: max pairwise |du|", "value": d1, "note": f"lanes {pair1[0]} vs {pair1[1]}"})
    srows.append({"item": "K1 across lanes 0-4: all exact vertices", "value": float(all(is_vertex(u) for u in U1)),
                  "note": "+".join("V" if is_vertex(u) else "f" for u in U1) + " (V = vertex, f = fractional)"})
    srows.append({"item": "K1 across lanes 0-4: the same vertex", "value": float(same_vertex), "note": ""})
    srows.append({"item": "K1 across lanes 0-4: max |df_V1| / B_V1", "value": float(np.ptp(F1[:, 0]) / Bv[0]), "note": ""})
    srows.append({"item": "K1 across lanes 0-4: max |df_E1| / B_E1", "value": float(np.ptp(F1[:, 1]) / Bv[1]), "note": ""})
    srows.append({"item": "K2 across lanes 0-4: max pairwise |du|", "value": d2, "note": f"lanes {pair2[0]} vs {pair2[1]}"})
    for n in lane_names:
        du = float(np.sqrt(((knees[n]["K1"]["u"] - knees[n]["K2"]["u"]) ** 2).sum()))
        df = (knees[n]["K1"]["f"] - knees[n]["K2"]["f"]) / Bv
        srows.append({"item": f"{n}: |u(K1) - u(K2)|", "value": du,
                      "note": f"df (K1 - K2) in B: V1 {df[0]:+.2f}, E1 {df[1]:+.2f}" + ("; same point" if du == 0 else "")})
    up = knees["plugin"]["K1"]["u"]
    fp = knees["plugin"]["K1"]["f"]
    dp = np.sqrt(((U1 - up) ** 2).sum(1))
    srows.append({"item": "plug-in K1 vs lane K1: min |du|", "value": float(dp.min()), "note": f"lane {int(np.argmin(dp))}"})
    srows.append({"item": "plug-in K1 vs lane K1: max |du|", "value": float(dp.max()), "note": f"lane {int(np.argmax(dp))}"})
    srows.append({"item": "plug-in K1 vs lane K1: max |df_V1| / B_V1", "value": float(np.abs(F1[:, 0] - fp[0]).max() / Bv[0]), "note": ""})
    srows.append({"item": "plug-in K1 vs lane K1: max |df_E1| / B_E1", "value": float(np.abs(F1[:, 1] - fp[1]).max() / Bv[1]), "note": ""})
    fb = knees["best_known"]["K1"]["f"]
    srows.append({"item": "best-known K1 vs lane K1: max |df_V1| / B_V1", "value": float(np.abs(F1[:, 0] - fb[0]).max() / Bv[0]), "note": ""})
    srows.append({"item": "best-known K1 vs lane K1: max |df_E1| / B_E1", "value": float(np.abs(F1[:, 1] - fb[1]).max() / Bv[1]), "note": ""})
    # the two out-of-box single-objective optima (committed truth) and the all-ones / all-zeros vertices
    extra = []
    for o in em.SEATED:
        us = np.asarray(P["objectives"][o]["u_star"], float)
        f = em.true_f(us[None, :])[0]
        assert abs(f[em.SEATED.index(o)] - P["objectives"][o]["f_star"]) <= 1e-3 * max(1.0, abs(f[em.SEATED.index(o)]))
        extra.append({"label": LABEL, "point": f"opt_{o}", "f_V1_MWh": f[0], "f_E1_usd": f[1], "in_box": bool(clip_box(f, R)[0]),
                      **{f"u_{s}": us[j] for j, s in enumerate(SITES)}})
    for nm, uv in (("u_all_ones", np.ones(6)), ("u_all_zeros", np.zeros(6))):
        f = em.true_f(uv[None, :])[0]
        extra.append({"label": LABEL, "point": nm, "f_V1_MWh": f[0], "f_E1_usd": f[1], "in_box": bool(clip_box(f, R)[0]),
                      **{f"u_{s}": uv[j] for j, s in enumerate(SITES)}})
    for e in extra:
        assert not e["in_box"], ("single-objective optimum inside the R box?", e)
    kdf, fdf, sdf = pd.DataFrame(krows), pd.DataFrame(frows), pd.DataFrame(srows)
    edf = pd.DataFrame(extra)
    if write:
        kdf.to_csv(CSV_KNEE, index=False, float_format="%.10g")
        fdf.to_csv(CSV_FRONTS, index=False, float_format="%.17g")
        sdf.to_csv(CSV_STAB, index=False, float_format="%.10g")
        edf.to_csv(os.path.join(HERE, "knee_E_corners_committed.csv"), index=False, float_format="%.17g")
        with open(os.path.join(HERE, "knee_E_committed.json"), "w") as fh:
            json.dump({"label": LABEL, "variant": VARIANT, "R": R.tolist(), "B": B, "pmax": pm.tolist(), "sites": SITES,
                       "fronts": {n: {**info[n], "n_clipped": int(kdf[(kdf.front == n)]["n_clipped"].iloc[0]),
                                      "n_front": int(kdf[(kdf.front == n)]["n_front"].iloc[0])} for n in FRONTS},
                       "knee_rule": {"K1": "max signed perpendicular distance to the chord between the normalized extremes (0,1)-(1,0)",
                                     "K2": "min Euclidean distance to the normalized utopia point (0,0)",
                                     "normalization": "per objective on the clipped front: (f - min) / (max - min)",
                                     "clip": "f_V1 < R_V1 and f_E1 < R_E1 (landing_R.json)"},
                       "generated_utc": em.now()}, fh, indent=1, default=float)
            fh.write("\n")
    return kdf, fdf, sdf, edf


# --------------------------------------------------------------------------- #
# figure (assert-before-draw)
# --------------------------------------------------------------------------- #

def _read():
    kdf = pd.read_csv(CSV_KNEE, float_precision="round_trip")
    fdf = pd.read_csv(CSV_FRONTS, float_precision="round_trip")
    sdf = pd.read_csv(CSV_STAB, float_precision="round_trip")
    edf = pd.read_csv(os.path.join(HERE, "knee_E_corners_committed.csv"), float_precision="round_trip")
    return kdf, fdf, sdf, edf


def _assert_frozen(log=print):
    """Recompute everything from the wave tables, the extras json and the frozen truth; assert == csv."""
    kdf, fdf, sdf, edf = _read()
    k2, f2, s2, e2 = compute(write=False, log=lambda *a, **k: None)
    num = lambda df: df.select_dtypes(include=[np.number]).to_numpy(float)  # noqa: E731
    for a, b, nm in ((kdf, k2, "knee"), (fdf, f2, "fronts"), (sdf, s2, "stability"), (edf, e2, "corners")):
        assert list(a.columns) == list(b.columns) and len(a) == len(b), nm
        A, Bm = num(a), num(b)
        ok = np.isclose(A, Bm, rtol=1e-8, atol=1e-9, equal_nan=True)
        assert ok.all(), (nm, np.argwhere(~ok)[:5])
        for c in a.columns:
            if a[c].dtype == object:
                assert (a[c].fillna("").astype(str).to_numpy() == b[c].fillna("").astype(str).to_numpy()).all(), (nm, c)
    log(f"[assert] knee {len(kdf)} rows, fronts {len(fdf)} rows, stability {len(sdf)} rows, corners {len(edf)} rows == recomputed")
    return kdf, fdf, sdf, edf


def fig(log=print):
    from emulator_E_report import _plt, _bold
    kdf, fdf, sdf, edf = _assert_frozen(log)
    emu, R = truth()
    pm = pmax()
    plt = _plt()
    figure, (ax, ax2) = plt.subplots(1, 2, figsize=(15, 6.4), gridspec_kw={"width_ratios": [1.25, 1]})
    cols = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    # ---- left: objective space ----
    bk = fdf[fdf.front == "best_known"].sort_values("f_V1_MWh")
    ax.plot(bk["f_V1_MWh"] / 1e6, bk["f_E1_usd"] / 1e6, "-", color="0.55", lw=2.2, label="best-known front (233; grey)", zorder=1)
    bko = bk[~bk.in_box]
    ax.plot(bko["f_V1_MWh"] / 1e6, bko["f_E1_usd"] / 1e6, "o", color="0.55", ms=3, mfc="white", zorder=1,
            label=f"best-known outside R ({len(bko)} clipped)")
    for i, k in enumerate(LANES):
        fr = fdf[(fdf.front == f"lane{k}") & fdf.in_box].sort_values("order")
        ax.plot(fr["f_V1_MWh"] / 1e6, fr["f_E1_usd"] / 1e6, "-", color=cols[i], lw=0.9, alpha=0.9, zorder=2,
                label=f"lane {k} front ({len(fr)})")
    for i, k in enumerate(LANES):
        r1 = kdf[(kdf.front == f"lane{k}") & (kdf.knee == "K1")].iloc[0]
        r2 = kdf[(kdf.front == f"lane{k}") & (kdf.knee == "K2")].iloc[0]
        ax.plot(r1["f_V1_TWh"], r1["f_E1_musd"], "o", color=cols[i], ms=10, mec="black", mew=0.8, zorder=5,
                label="K1 knees (filled)" if i == 0 else None)
        ax.plot(r2["f_V1_TWh"], r2["f_E1_musd"], "s", color=cols[i], ms=11, mfc="none", mew=1.8, zorder=5,
                label="K2 knees (hollow)" if i == 0 else None)
    p1 = kdf[(kdf.front == "plugin") & (kdf.knee == "K1")].iloc[0]
    p2 = kdf[(kdf.front == "plugin") & (kdf.knee == "K2")].iloc[0]
    ax.plot(p1["f_V1_TWh"], p1["f_E1_musd"], "*", color="black", ms=16, zorder=6, label="r0 plug-in K1 (star)")
    ax.plot(p2["f_V1_TWh"], p2["f_E1_musd"], "*", color="black", ms=17, mfc="none", mew=1.5, zorder=6, label="r0 plug-in K2 (hollow star)")
    b1 = kdf[(kdf.front == "best_known") & (kdf.knee == "K1")].iloc[0]
    ax.plot(b1["f_V1_TWh"], b1["f_E1_musd"], "D", color="0.3", ms=14, mfc="none", mew=1.6, zorder=4, label="best-known K1 (diamond)")
    k1 = kdf[kdf.knee == "K1"]
    if len(k1.drop_duplicates(["f_V1_MWh", "f_E1_usd"])) == 1:        # every K1 knee is the same point: say so
        lane0 = kdf[(kdf.front == "lane0") & (kdf.knee == "K1")].iloc[0]
        u_txt = "/".join(f"{lane0[f'u_{s}']:.0f}" for s in SITES)
        ax.annotate(f"all {len(k1)} K1 knees coincide:\nu = {u_txt} (sites 140+163+270+274 at pmax)\n"
                    f"{b1['f_V1_TWh']:.3f} TWh, ${b1['f_E1_musd']:.1f}M",
                    (b1["f_V1_TWh"], b1["f_E1_musd"]), xytext=(40, 55), textcoords="offset points", fontsize=9,
                    fontweight="bold", arrowprops=dict(arrowstyle="->", lw=0.8))
    # R corner
    ax.axvline(R[0] / 1e6, color="firebrick", ls="--", lw=1.2, zorder=0)
    ax.axhline(R[1] / 1e6, color="firebrick", ls="--", lw=1.2, zorder=0)
    ax.plot(R[0] / 1e6, R[1] / 1e6, "s", color="firebrick", ms=8, zorder=6, label="R corner (landing_R)")
    ax.annotate("R", (R[0] / 1e6, R[1] / 1e6), xytext=(6, 6), textcoords="offset points", color="firebrick", fontweight="bold")
    # single-objective optima (outside R)
    for pt, txt, dx in (("opt_V1", "V1 optimum\n(outside R: E1 > R_E1)", (8, -36)), ("opt_E1", "E1 optimum, u = 0\n(outside R: V1 > R_V1)", (-150, 10))):
        e = edf[edf.point == pt].iloc[0]
        assert not bool(e["in_box"])
        ax.plot(e["f_V1_MWh"] / 1e6, e["f_E1_usd"] / 1e6, "x", color="black", ms=12, mew=2.5, zorder=7)
        ax.annotate(txt, (e["f_V1_MWh"] / 1e6, e["f_E1_usd"] / 1e6), xytext=dx, textcoords="offset points", fontsize=9,
                    fontweight="bold", arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.set_xlabel("f_V1 (TWh; EMULATOR truth)")
    ax.set_ylabel("f_E1 ($M; EMULATOR truth)")
    ax.set_title("EMULATOR — fronts clipped to R and their knees (V1 x E1)")
    ax.legend(fontsize=7.5, loc="lower left", ncol=1, framealpha=0.9)
    _bold(ax)
    # ---- right: knee station MW ----
    names = [f"lane{k}" for k in LANES] + ["plugin"]
    labels = [f"lane {k} K1" for k in LANES] + ["plug-in K1"]
    x = np.arange(len(SITES))
    w = 0.8 / len(names)
    ax2.bar(x, pm, width=0.86, color="none", edgecolor="black", lw=1.6, ls="-", label="pmax (hollow)", zorder=1)
    for i, (n, lab) in enumerate(zip(names, labels)):
        r = kdf[(kdf.front == n) & (kdf.knee == "K1")].iloc[0]
        mw = np.asarray([r[f"mw_{s}"] for s in SITES], float)
        assert np.allclose(mw, np.asarray([r[f"u_{s}"] for s in SITES], float) * pm, rtol=1e-8)   # csv at 10 sig. digits
        ax2.bar(x - 0.4 + w * (i + 0.5), mw, width=w, color=cols[i] if n != "plugin" else "black", zorder=2, label=lab)
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"site {s}" for s in SITES])
    ax2.set_ylabel("PEM MW at the K1 knee (u x pmax)")
    ax2.set_title("EMULATOR — K1 knee station MW (5 lanes + plug-in)")
    ax2.legend(fontsize=8, ncol=2)
    _bold(ax2)
    figure.suptitle("EMULATOR — knee points of the committed-GP fronts (no PCM; truth = posterior mean of the committed GPs)",
                    fontweight="bold")
    figure.tight_layout()
    os.makedirs(em.FIGS, exist_ok=True)
    figure.savefig(FIG, dpi=150)
    log(f"[fig] {os.path.relpath(FIG, ERCOT)}")


def md_tables(log=print):
    """Print the markdown tables for KNEE_UNCERTAINTY_E.md from the csvs (no retyping)."""
    kdf, fdf, sdf, edf = _read()
    log("| front | n raw | dominated removed | clipped (outside R) | n front | knee | # on front | f_V1 (TWh) | f_E1 ($M) | x_V1 | x_E1 | d (K1 chord / K2 utopia) | slope dE1/dV1 ($M per TWh) | u (110/140/146/163/270/274) | MW (110/140/146/163/270/274) | sites at 1 | at 0 | fractional |")
    log("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for _, r in kdf.iterrows():
        u = "-" if np.isnan(r["u_110"]) else "/".join(f"{r[f'u_{s}']:.3f}" for s in SITES)
        mw = "-" if np.isnan(r["mw_110"]) else "/".join(f"{r[f'mw_{s}']:.0f}" for s in SITES) + f" (sum {r['mw_total']:.0f})"
        d = r["d_chord"] if r["knee"] == "K1" else r["d_utopia"]
        log(f"| {r['front']} | {r['n_raw']} | {r['n_dominated_removed']} | {r['n_clipped']} | {r['n_front']} | {r['knee']} | {r['order']} | "
            f"{r['f_V1_TWh']:.4f} | {r['f_E1_musd']:.2f} | {r['x_V1']:.3f} | {r['x_E1']:.3f} | {d:.4f} | {r['slope_musd_per_TWh']:.2f} | "
            f"{u} | {mw} | {r['sites_at_1']} | {r['sites_at_0']} | {r['sites_frac']} |")
    log("")
    log("| stability item | value | note |")
    log("|---|---|---|")
    for _, r in sdf.iterrows():
        log(f"| {r['item']} | {r['value']:.4g} | {r['note'] if isinstance(r['note'], str) else ''} |")
    log("")
    log("| point | u (110/140/146/163/270/274) | f_V1 (TWh) | f_E1 ($M) | inside R |")
    log("|---|---|---|---|---|")
    for _, r in edf.iterrows():
        u = "/".join(f"{r[f'u_{s}']:.3f}" for s in SITES)
        log(f"| {r['point']} | {u} | {r['f_V1_MWh'] / 1e6:.4f} | {r['f_E1_usd'] / 1e6:.2f} | {bool(r['in_box'])} |")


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
