#!/usr/bin/env python3
"""Prompt 75 §2 — Part 1: the hyperparameter profile of the committed structure (closed-form cells on two anchors)
and the null calibration of the pass line.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python; cd trial_0826/ercot
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/profile_75.py --profile        # anchors + 20 cells x 4 anchors + P1 rule
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/profile_75.py --null N4        # 20 null replicates (also R4, E1)
    $PY analysis/rts_rule_E/remodel_75/profile_75.py --null-aggregate               # null_75.csv + rates + figure
    $PY analysis/rts_rule_E/remodel_75/profile_75.py --figs-only

Closed form under a frozen cell (ℓ = a ℓ_s, δ = b δ_anchor; std transform frozen at the anchor's (m_y, s_y)):
    K0 = R(ℓ) + δ I on the fold's 50 rows;  ĉ = 1ᵀK0⁻¹ỹ / 1ᵀK0⁻¹1;  ŝ² = (ỹ − ĉ1)ᵀK0⁻¹(ỹ − ĉ1) / n;
    μ* = ĉ + kᵀK0⁻¹(ỹ − ĉ1);  var* = ŝ² (1 − kᵀK0⁻¹k + δ)   (noise-inclusive).
Null calibration: y* ~ N(m_y + s_y c, s_y² (s² R(ℓ) + σ_n² I)) from the n = 60 MAP fit (the fitted GP as the truth),
20 replicates, default_rng(750 + r); criterion (iv) per replicate with per-fold refit at 8 restarts.
"""
from __future__ import annotations

import json
import math
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness_75 as H  # noqa: E402
import fit_v3 as F  # noqa: E402
from analysis.rts_rule_E import gp_trackB as T  # noqa: E402
from analysis.ercot_gp import ercot_gp_status as S  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

OBJS = ["N4", "R4"]
NULL_OBJS = ["N4", "R4", "E1"]
A_GRID = (0.25, 0.5, 1.0, 2.0, 4.0)
B_GRID = (0.5, 1.0, 2.0, 4.0)
NULL_REPS, NULL_SEED0, NULL_RESTARTS = 20, 750, 8
P1_SCALE = 0.5
OUT_CSV = os.path.join(HERE, "profile_75.csv")
OUT_JSON = os.path.join(HERE, "profile_75.json")
OUT_NULL = os.path.join(HERE, "null_75.csv")
FIG_PROFILE = os.path.join(H.FIGS, "fig_profile_75.png")
FIG_NULL = os.path.join(H.FIGS, "fig_null_75.png")


# --------------------------------------------------------------------------- #
# closed-form machinery
# --------------------------------------------------------------------------- #
def matern52_np(X1, X2, ell):
    a, b = X1 / ell, X2 / ell
    d = np.sqrt(np.maximum(((a[:, None, :] - b[None, :, :]) ** 2).sum(-1), 0.0))
    return (1.0 + math.sqrt(5.0) * d + 5.0 / 3.0 * d ** 2) * np.exp(-math.sqrt(5.0) * d)


def closed_fit(Xtr, ty_tr, ell, delta):
    """(ĉ, ŝ², K0⁻¹(ỹ − ĉ1), chol factor) on the frozen cell."""
    n = len(Xtr)
    K0 = matern52_np(Xtr, Xtr, ell) + delta * np.eye(n)
    L = np.linalg.cholesky(K0)
    solve = lambda v: np.linalg.solve(L.T, np.linalg.solve(L, v))  # noqa: E731
    one = np.ones(n)
    c = float(one @ solve(ty_tr) / (one @ solve(one)))
    r = ty_tr - c
    alpha = solve(r)
    s2 = float(r @ alpha / n)
    return c, s2, alpha, L


def closed_predict(Xtr, Xte, ell, delta, c, s2, alpha, L):
    k = matern52_np(Xte, Xtr, ell)
    mu = c + k @ alpha
    v = np.linalg.solve(L, k.T)
    var = s2 * (1.0 - (v ** 2).sum(0) + delta)
    assert (var > 0).all()
    return mu, np.sqrt(var)


def cell_points(U, y, ell, delta, my, sy, keys):
    ty = (y - my) / sy
    parts = T.cv_partitions(H.N, H.K, H.NPART, H.CV_SEED)
    pts = []
    for p, folds in enumerate(parts):
        for j in range(H.K):
            te = folds[j]
            tr = np.setdiff1d(np.arange(H.N), te)
            c, s2, alpha, L = closed_fit(U[tr], ty[tr], ell, delta)
            mu, sd = closed_predict(U[tr], U[te], ell, delta, c, s2, alpha, L)
            z = (ty[te] - mu) / sd
            for q, i_ in enumerate(te):
                pts.append({"partition": p, "fold": j, "row": int(i_), "key": keys[i_], "is_r1": bool(i_ >= H.N0), "y": float(y[i_]),
                            "pred_median": float(mu[q] * sy + my), "pred_sd_t": float(sd[q] * sy), "z": float(z[q]),
                            "converged": None, "n_within_tol": None, "mode_gap_nats": np.nan, "noise_at_floor": None,
                            "nlpd": float(0.5 * math.log(2 * math.pi * (sd[q] * sy) ** 2) + 0.5 * z[q] ** 2), "fit_wall_s": 0.0,
                            "c_hat": c, "s2_hat": s2})
    pdf = pd.DataFrame(pts)
    assert len(pdf) == H.NPART * H.N
    return pdf


def cell_n48_to_r1(U, y, ell, delta, my, sy):
    ty = (y - my) / sy
    c, s2, alpha, L = closed_fit(U[:H.N0], ty[:H.N0], ell, delta)
    mu, sd = closed_predict(U[:H.N0], U[H.N0:], ell, delta, c, s2, alpha, L)
    z = (ty[H.N0:] - mu) / sd
    cov = int(np.sum(np.abs(z) <= H.Z95))
    return {"n48r1_cov": cov, "n48r1_rms_z": float(np.sqrt(np.mean(z ** 2))), "n48r1_mean_z": float(z.mean()),
            "n48r1_deploy": bool(abs(z.mean()) <= H.DEPLOY_MEANZ and cov >= H.DEPLOY_COV)}


# --------------------------------------------------------------------------- #
# anchors
# --------------------------------------------------------------------------- #
def anchor_from_fit(gp, sites, y):
    h = PB.hyper(gp)
    s2 = h["outputscale_std"]
    nv = h["noise_var_std"]
    return {"ls_u": {s: float(v) for s, v in zip(sites, h["ls_u"])}, "ls_geomean_u": float(np.exp(np.mean(np.log(h["ls_u"])))),
            "s2_std": s2, "noise_var_std": nv, "delta": nv / s2, "c_std": h["mean_const_std"], "my": float(gp.my), "sy": float(gp.sy),
            "noise_sd_raw": h["noise_sd_raw"], "outputscale_sd_t": h["outputscale_sd_t"], "converged": bool(gp.converged),
            "n_within_tol": int(gp.n_within_tol), "n": int(len(y))}


def anchors(U, Y, sites, arms, sig, ref, log=print):
    out = {}
    with PB.fit_v2():
        for o in OBJS:
            y = Y[o].to_numpy(float)
            gp60 = S.fit(U, y, arms[o], sig[o]); H.assert_prior(gp60, 6)
            gp48 = S.fit(U[:H.N0], y[:H.N0], arms[o], sig[o]); H.assert_prior(gp48, 6)
            a60 = anchor_from_fit(gp60, sites, y)
            a48_fit = anchor_from_fit(gp48, sites, y[:H.N0])
            if o == "N4":
                # the committed json (leak-free control): lengthscales, outputscale sd, noise sd raw, constant; (m_y, s_y) of the 48
                hj = ref[o]["hyperparameters"]
                sy48, my48 = float(np.std(y[:H.N0], ddof=0)), float(y[:H.N0].mean())
                s2 = (float(hj["outputscale_sd_t"]) / sy48) ** 2
                nv = (float(hj["noise_sd_raw"]) / sy48) ** 2
                a48 = {"ls_u": {s: float(hj["lengthscales_u"][s]) for s in sites}, "ls_geomean_u": float(np.exp(np.mean(np.log([hj["lengthscales_u"][s] for s in sites])))),
                       "s2_std": s2, "noise_var_std": nv, "delta": nv / s2, "c_std": float(hj["mean_const_std"]), "my": my48, "sy": sy48,
                       "noise_sd_raw": float(hj["noise_sd_raw"]), "outputscale_sd_t": float(hj["outputscale_sd_t"]), "n": 48,
                       "source": "committed_configs_trackB.json objectives.N4.hyperparameters"}
                rel = max(abs(a48["ls_u"][s] / a48_fit["ls_u"][s] - 1) for s in sites)
                assert rel < 1e-3, rel
                a48["refit_max_rel_ls_diff"] = rel
            else:
                a48 = dict(a48_fit, source="fresh S0-R4 fit at n = 48 (the committed R4 fit is house; the v2 fit is the anchor)")
            a60["source"] = "S0 (fit v2) on the 60 rows (leaky)"
            out[o] = {"n60": a60, "n48": a48, "n48_refit": a48_fit}
            log(f"[anchor {o}] n60 ls geomean {a60['ls_geomean_u']:.3f} delta {a60['delta']:.4f} c {a60['c_std']:+.3f} s2 {a60['s2_std']:.3f}; "
                f"n48 ls geomean {a48['ls_geomean_u']:.3f} delta {a48['delta']:.4f} c {a48['c_std']:+.3f} s2 {a48['s2_std']:.3f}")
    return out


def closed_form_check(U, y, anc):
    """Test 8: at a = b = 1 on the anchor's own rows the closed forms give (ĉ, ŝ²); report the gap to the MAP (c, s²)."""
    n = anc["n"]
    ell = np.asarray(list(anc["ls_u"].values()), float)
    ty = (y[:n] - anc["my"]) / anc["sy"]
    c, s2, _, _ = closed_fit(U[:n], ty, ell, anc["delta"])
    return {"c_hat": c, "c_map": anc["c_std"], "c_abs_diff": abs(c - anc["c_std"]),
            "s2_hat": s2, "s2_map": anc["s2_std"], "s2_rel_diff": abs(s2 / anc["s2_std"] - 1)}


def p1_definition(o, best, A, ell0):
    """P1 (post-review fix, item 1): per-site lengthscale prior loc = ln(a l_s) (scale 0.5); noise prior centred on the CELL's
    noise variance b * delta * s2_hat_cell (s2_hat_cell = the per-fold refit s^2 of that cell, profile_75.csv s2_hat_mean),
    carried as a raw sd = sqrt(b delta s2_hat_cell) * s_y_anchor and re-expressed on each fold's own standardized scale
    inside FitV3 (loc = ln((raw sd / s_y_fold)^2), scale 0.5)."""
    s2_cell = float(best.s2_hat_mean)
    var_std = float(best.b) * A["delta"] * s2_cell
    return {"a": float(best.a), "b": float(best.b), "ls_loc": [float(v) for v in np.log(best.a * ell0)], "ls_scale": P1_SCALE,
            "noise_sd_raw": float(math.sqrt(var_std) * A["sy"]), "noise_var_std_cell": var_std, "noise_loc_anchor_scale": float(math.log(var_std)),
            "noise_loc_anchor_scale_OLD_v1": float(math.log(best.b * A["delta"] * A["s2_std"])), "s2_hat_cell": s2_cell, "noise_scale": P1_SCALE,
            "cell_cov95": float(best.cov95), "cell_rms_z": float(best.rms_z), "cell_nlpd": float(best.nlpd),
            "note": "fit v2 with per-site lengthscale prior LogNormal(ln(a l_s), 0.5) and noise prior LogNormal(ln((raw sd_cell / s_y_fold)^2), 0.5), "
                    "raw sd_cell = sqrt(b delta s2_hat_cell) s_y_anchor; per-fold refit as every §3 candidate. A weak prior (scale sqrt(3)) "
                    "would reproduce S0 (prompt 74: halving the prior mean moved l by 7-8 %); hence scale 0.5."}


def define_p1(log=print):
    """Rewrite profile_75.json['P1'] from the frozen profile_75.csv (no cell recomputation)."""
    J = json.load(open(OUT_JSON))
    df = pd.read_csv(OUT_CSV)
    sites = SITES_ORDER
    for o in OBJS:
        d = df[(df.objective == o) & (df.anchor == "n48") & df.pass_iv].copy()
        if not len(d):
            continue
        d["dist11"] = np.abs(np.log2(d.a)) + np.abs(np.log2(d.b))
        best = d.sort_values(["nlpd", "dist11"]).iloc[0]
        A = J["anchors"][o]["n48"]
        ell0 = np.asarray([A["ls_u"][s] for s in sites], float)
        J["P1"][o] = p1_definition(o, best, A, ell0)
        log(f"[P1 {o}] a {best.a:g} b {best.b:g}: s2_hat_cell {best.s2_hat_mean:.2f} (anchor s2 {A['s2_std']:.2f}); noise sd raw {J['P1'][o]['noise_sd_raw']:.2f}; "
            f"loc on the anchor scale {J['P1'][o]['noise_loc_anchor_scale']:.2f} (v1 used {J['P1'][o]['noise_loc_anchor_scale_OLD_v1']:.2f})")
    with open(H.out(OUT_JSON), "w") as f:
        json.dump(J, f, indent=1, default=float)
    H.progress("post-review fix 1: P1 redefined — " + "; ".join(f"{o}: noise sd raw {J['P1'][o]['noise_sd_raw']:.2f} (anchor-scale loc "
               f"{J['P1'][o]['noise_loc_anchor_scale']:.2f}, was {J['P1'][o]['noise_loc_anchor_scale_OLD_v1']:.2f}), per-site ls loc" for o in OBJS if o in J["P1"]))
    return J["P1"]


SITES_ORDER = ["110", "140", "146", "163", "270", "274"]


# --------------------------------------------------------------------------- #
# the profile
# --------------------------------------------------------------------------- #
def profile(log=print):
    t0 = time.time()
    U, Y, keys, sites, lane = H.accumulated()
    arms, sig, ref = H.committed_arms()
    anc = anchors(U, Y, sites, arms, sig, ref, log)
    S74 = pd.read_csv(H.P74_SUMMARY)
    rows, checks = [], {}
    for o in OBJS:
        y = Y[o].to_numpy(float)
        for an in ("n60", "n48"):
            A = anc[o][an]
            checks[f"{o}_{an}"] = closed_form_check(U, y, A)
            ell0 = np.asarray([A["ls_u"][s] for s in sites], float)
            for a in A_GRID:
                for b in B_GRID:
                    pdf = cell_points(U, y, a * ell0, b * A["delta"], A["my"], A["sy"], keys)
                    s = H.summarise(pdf)
                    s.pop("drop_one_table")
                    r = cell_n48_to_r1(U, y, a * ell0, b * A["delta"], A["my"], A["sy"])
                    rows.append({"objective": o, "anchor": an, "a": a, "b": b, "ls_geomean_u": float(np.exp(np.mean(np.log(a * ell0)))),
                                 "delta": b * A["delta"], **{k: v for k, v in s.items() if k != "drop_one_flips"},
                                 "drop_one_flips": json.dumps(s["drop_one_flips"]), **r,
                                 "c_hat_mean": float(pdf["c_hat"].mean()), "s2_hat_mean": float(pdf["s2_hat"].mean())})
            log(f"[profile {o} {an}] done ({time.time() - t0:.0f} s)")
    df = pd.DataFrame(rows)
    df.to_csv(H.out(OUT_CSV), index=False, float_format="%.10g")
    # ---- §2.6 reading rule and P1 ----
    reading, P1 = {}, {}
    for o in OBJS:
        d = df[df.objective == o]
        p48 = d[(d.anchor == "n48") & d.pass_iv]
        p60 = d[(d.anchor == "n60") & d.pass_iv]
        if len(p48) == 0 and len(p60) == 0:
            verdict = "no passing cell on either anchor: the committed structure has no passing hyperparameter point; Part 2 decides"
        elif len(p48) == 0:
            verdict = f"{len(p60)} cell(s) pass on the n = 60 anchor only -> leakage; no candidate"
        else:
            verdict = f"{len(p48)} cell(s) pass on the n = 48 anchor -> candidate P1"
            cand = p48.copy()
            cand["dist11"] = np.abs(np.log2(cand.a)) + np.abs(np.log2(cand.b))
            best = cand.sort_values(["nlpd", "dist11"]).iloc[0]
            A = anc[o]["n48"]
            ell0 = np.asarray([A["ls_u"][s] for s in sites], float)
            P1[o] = p1_definition(o, best, A, ell0)
        base = S74[(S74.objective == o) & (S74.fit == ("v2" if o == "N4" else "house"))].iloc[0]
        frozen11 = d[(d.anchor == "n60") & (d.a == 1) & (d.b == 1)].iloc[0]
        reading[o] = {"n48_passing_cells": int(len(p48)), "n60_passing_cells": int(len(p60)), "verdict": verdict,
                      "n48_pass_cells": [[float(r.a), float(r.b)] for _, r in p48.iterrows()],
                      "n60_pass_cells": [[float(r.a), float(r.b)] for _, r in p60.iterrows()],
                      "committed_baseline": {"fit": base.fit, "cov95": float(base.cv6_cov95), "rms_z": float(base.cv6_rms_z), "pass": bool(base.pass_iv)},
                      "frozen_anchor_cell_1_1_n60": {"cov95": float(frozen11.cov95), "rms_z": float(frozen11.rms_z), "nlpd": float(frozen11.nlpd)},
                      "best_n48_cell_by_nlpd": (lambda b_: {"a": float(b_.a), "b": float(b_.b), "cov95": float(b_.cov95), "rms_z": float(b_.rms_z), "nlpd": float(b_.nlpd)})(
                          d[d.anchor == "n48"].sort_values("nlpd").iloc[0])}
        log(f"[reading {o}] {verdict}")
    J = {"generated_utc": H.utc(), "anchors": anc, "closed_form_check_a1b1": checks, "grid": {"a": list(A_GRID), "b": list(B_GRID)},
         "reading": reading, "P1": P1, "wall_s": time.time() - t0}
    with open(H.out(OUT_JSON), "w") as f:
        json.dump(J, f, indent=1, default=float)
    draw_profile()
    H.progress("part 1 profile: " + "; ".join(f"{o}: {reading[o]['verdict']} (n48 pass {reading[o]['n48_passing_cells']}/20, n60 pass {reading[o]['n60_passing_cells']}/20)" for o in OBJS)
               + "; closed-form a=b=1 check: " + ", ".join(f"{k} |dc| {v['c_abs_diff']:.1e} s2 rel {v['s2_rel_diff']:.1e}" for k, v in checks.items())
               + f"; {J['wall_s']:.0f} s")
    return J


# --------------------------------------------------------------------------- #
# null calibration
# --------------------------------------------------------------------------- #
def null_path(o):
    return os.path.join(HERE, f"null_{o}.csv")


def null(o, log=print, n_restarts=NULL_RESTARTS, reps=NULL_REPS, out_path=None):
    t0 = time.time()
    U, Y, keys, sites, lane = H.accumulated()
    arms, sig, ref = H.committed_arms()
    y = Y[o].to_numpy(float)
    with PB.fit_v2():
        gp = S.fit(U, y, arms[o], sig[o])
        H.assert_prior(gp, 6)
    h = PB.hyper(gp)
    ell = np.asarray(h["ls_u"], float)
    Kstd = h["outputscale_std"] * matern52_np(U, U, ell) + h["noise_var_std"] * np.eye(H.N)
    L = np.linalg.cholesky(Kstd)
    rows = []
    out_path = out_path or null_path(o)
    for r in range(reps):
        rng = np.random.default_rng(NULL_SEED0 + r)
        ystar = gp.my + gp.sy * (h["mean_const_std"] + np.dot(L, rng.standard_normal(H.N)))   # np.dot: Accelerate's matmul warns spuriously
        assert np.isfinite(ystar).all()
        pdf = H.cv6_n(U, ystar, arms[o], sig[o], F.fit_v3("S0", n_restarts=n_restarts), keys, log=lambda *_: None, label=f"null {o} {r}")
        cov, rz = H.pooled(pdf["z"])
        fits = pdf.drop_duplicates(["partition", "fold"])
        rows.append({"objective": o, "rep": r, "seed": NULL_SEED0 + r, "cov95": cov, "cov95_count": int(round(cov * 600)), "rms_z": rz,
                     "mean_z": float(pdf["z"].mean()), "nlpd": float(pdf["nlpd"].mean()), "pass_iv": H.passes(cov, rz),
                     "pass_cov": bool(cov >= H.COV_MIN), "pass_rmsz": bool(H.RMSZ[0] <= rz <= H.RMSZ[1]),
                     "n_converged": int(fits["converged"].astype(bool).sum()), "n_fits": int(len(fits)),
                     "r1_cov95": float(np.mean(np.abs(pdf[pdf.is_r1].z) <= H.Z95)), "n_restarts": n_restarts, "wall_s": time.time() - t0})
        log(f"[null {o}] rep {r}: cov95 {cov:.4f} rms z {rz:.3f} -> {'PASS' if rows[-1]['pass_iv'] else 'FAIL'} ({time.time() - t0:.0f} s)")
        pd.DataFrame(rows).to_csv(H.out(out_path), index=False, float_format="%.10g")
    d = pd.DataFrame(rows)
    H.progress(f"part 1 null {o}: {reps} replicates at {n_restarts} restarts; P(FAIL) {1 - d.pass_iv.mean():.2f}, P(cov<0.90) {1 - d.pass_cov.mean():.2f}, "
               f"P(rms z outside) {1 - d.pass_rmsz.mean():.2f}; cov95 median {d.cov95.median():.3f} [{d.cov95.min():.3f}, {d.cov95.max():.3f}]; "
               f"rms z median {d.rms_z.median():.3f}; {time.time() - t0:.0f} s")
    return d


def null_aggregate(log=print):
    frames = [pd.read_csv(null_path(o)) for o in NULL_OBJS if os.path.isfile(null_path(o))]
    d = pd.concat(frames, ignore_index=True)
    real = pd.read_csv(H.P74_SUMMARY)
    for o in d.objective.unique():                 # the real S0 value: prompt 74 (N4 v2, E1 v2); R4 from this prompt's S0 run
        if o == "R4":
            fp = os.path.join(HERE, "fit_R4_S0.json")
            sm = json.load(open(fp))["summary"] if os.path.isfile(fp) else {"cov95": np.nan, "rms_z": np.nan}
            rc, rz = float(sm["cov95"]), float(sm["rms_z"])
        else:
            rr = real[(real.objective == o) & (real.fit == "v2")].iloc[0]
            rc, rz = float(rr.cv6_cov95), float(rr.cv6_rms_z)
        d.loc[d.objective == o, "real_cov95"] = rc
        d.loc[d.objective == o, "real_rms_z"] = rz
    d.to_csv(H.out(OUT_NULL), index=False, float_format="%.10g")
    J = json.load(open(OUT_JSON)) if os.path.isfile(OUT_JSON) else {}
    rates = {}
    for o in d.objective.unique():
        x = d[d.objective == o]
        rates[o] = {"n_reps": int(len(x)), "false_fail_rate": float(1 - x.pass_iv.mean()), "p_cov_below_0p90": float(1 - x.pass_cov.mean()),
                    "p_rmsz_outside": float(1 - x.pass_rmsz.mean()), "cov95_q05": float(x.cov95.quantile(0.05)), "cov95_median": float(x.cov95.median()),
                    "cov95_q95": float(x.cov95.quantile(0.95)), "rms_z_q05": float(x.rms_z.quantile(0.05)), "rms_z_median": float(x.rms_z.median()),
                    "rms_z_q95": float(x.rms_z.quantile(0.95)), "real_cov95": float(x.real_cov95.iloc[0]), "real_rms_z": float(x.real_rms_z.iloc[0]),
                    "real_cov95_null_percentile": float(np.mean(x.cov95 <= x.real_cov95.iloc[0])),
                    "note": "false-PASS is undefined under a correct-model null; the pass rate of a correct model is 1 - false_fail_rate"}
    J["null"] = {"reps": NULL_REPS, "restarts": NULL_RESTARTS, "seed_rule": "default_rng(750 + r)", "rates": rates}
    with open(H.out(OUT_JSON), "w") as f:
        json.dump(J, f, indent=1, default=float)
    draw_null()
    H.progress("part 1 null aggregated: " + "; ".join(f"{o}: false-FAIL {v['false_fail_rate']:.2f} (cov<0.90 {v['p_cov_below_0p90']:.2f}, rms z out {v['p_rmsz_outside']:.2f}), "
                                                         f"real cov95 at null percentile {v['real_cov95_null_percentile']:.2f}" for o, v in rates.items()))
    return rates


# --------------------------------------------------------------------------- #
# figures
# --------------------------------------------------------------------------- #
def draw_profile():
    df = pd.read_csv(OUT_CSV)
    J = json.load(open(OUT_JSON))
    plt = H.plt_()
    panels = [(o, an) for o in OBJS for an in ("n48", "n60")]
    fig, axes = plt.subplots(len(panels), 3, figsize=(16, 4.4 * len(panels)), squeeze=False)
    for i, (o, an) in enumerate(panels):
        d = df[(df.objective == o) & (df.anchor == an)]
        assert len(d) == len(A_GRID) * len(B_GRID)
        base = J["reading"][o]["committed_baseline"]
        for j, (col, lab, fmt) in enumerate((("cov95_count", "pooled cov95 (count / 600)", "{:.0f}"), ("rms_z", "pooled rms z", "{:.2f}"), ("nlpd", "pooled NLPD (nats)", "{:.3f}"))):
            ax = axes[i, j]
            M = np.full((len(B_GRID), len(A_GRID)), np.nan)
            Pm = np.zeros_like(M, dtype=bool)
            for _, r in d.iterrows():
                ia, ib = A_GRID.index(float(r.a)), B_GRID.index(float(r.b))
                M[ib, ia] = float(r[col]); Pm[ib, ia] = bool(r.pass_iv)
            assert np.isfinite(M).all()
            im = ax.imshow(M, origin="lower", cmap="viridis", aspect="auto")
            for ib in range(len(B_GRID)):
                for ia in range(len(A_GRID)):
                    ax.text(ia, ib, fmt.format(M[ib, ia]), ha="center", va="center", fontsize=8, fontweight="bold",
                            color="w" if M[ib, ia] < np.nanmean(M) else "k")
                    if Pm[ib, ia]:
                        ax.add_patch(plt.Rectangle((ia - 0.5, ib - 0.5), 1, 1, fill=False, ec="red", lw=2.5))
            ax.set_xticks(range(len(A_GRID))); ax.set_xticklabels([f"{a:g}" for a in A_GRID])
            ax.set_yticks(range(len(B_GRID))); ax.set_yticklabels([f"{b:g}" for b in B_GRID])
            ax.set_xlabel("lengthscale factor a (all six sites)")
            ax.set_ylabel("nugget-ratio factor b on delta")
            A = J["anchors"][o][an]
            ax.set_title(f"{o} anchor {an} ({'leaky' if an == 'n60' else 'leak-free'}; geomean {A['ls_geomean_u']:.2f} u, delta {A['delta']:.2g})\n{lab}; "
                         f"baseline {base['fit']} {int(round(base['cov95'] * 600))}/600, rms z {base['rms_z']:.2f} ({'PASS' if base['pass'] else 'FAIL'}); red = PASS",
                         fontsize=8)
            fig.colorbar(im, ax=ax, fraction=0.046)
            H.bold(ax)
    fig.suptitle("Prompt 75 Part 1 — hyperparameter profile of the committed structure (closed-form cells; std transform frozen at the anchor; "
                 "c and s^2 refit per fold)", fontweight="bold", fontsize=11.5)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    H.check_fig_bold(fig)
    fig.savefig(H.out(FIG_PROFILE), dpi=110)
    plt.close(fig)
    return fig


def draw_null():
    d = pd.read_csv(OUT_NULL)
    J = json.load(open(OUT_JSON))
    objs = [o for o in NULL_OBJS if o in set(d.objective)]
    plt = H.plt_()
    fig, axes = plt.subplots(1, len(objs), figsize=(5.8 * len(objs), 5.2), squeeze=False)
    for ax, o in zip(axes[0], objs):
        x = d[d.objective == o]
        cov, rz = x["cov95"].to_numpy(float), x["rms_z"].to_numpy(float)
        assert len(x) == NULL_REPS and np.isfinite(cov).all() and np.isfinite(rz).all() and (cov <= 1).all() and (rz > 0).all()
        rt = J["null"]["rates"][o]
        assert abs(rt["false_fail_rate"] - float(np.mean(~x.pass_iv.astype(bool)))) <= 1e-12
        ax.axvspan(H.COV_MIN, 1.0, color="C2", alpha=0.08)
        ax.axhspan(H.RMSZ[0], H.RMSZ[1], color="C2", alpha=0.08)
        ax.axvline(H.COV_MIN, color="firebrick", ls="--", lw=1.2)
        ax.axhline(H.RMSZ[0], color="firebrick", ls="--", lw=1); ax.axhline(H.RMSZ[1], color="firebrick", ls="--", lw=1)
        ax.plot(cov, rz, "o", color="0.4", ms=6, label=f"{NULL_REPS} null replicates (correct model, {NULL_RESTARTS} restarts)")
        ax.plot([rt["real_cov95"]], [rt["real_rms_z"]], "*", color="C3", ms=16, mec="k", label="real data (fit v2, prompt 74)")
        ax.set_xlabel("pooled cov95 (600 held-out points)")
        ax.set_ylabel("pooled rms z")
        ax.set_title(f"{o}: false-FAIL rate {rt['false_fail_rate']:.2f} (cov95 < 0.90: {rt['p_cov_below_0p90']:.2f}; rms z outside: {rt['p_rmsz_outside']:.2f})\n"
                     f"null cov95 median {rt['cov95_median']:.3f} [{rt['cov95_q05']:.3f}, {rt['cov95_q95']:.3f}]; real cov95 at null percentile {rt['real_cov95_null_percentile']:.2f}",
                     fontsize=9)
        ax.legend(fontsize=8, loc="upper left")
        H.bold(ax)
    fig.suptitle("Prompt 75 Part 1 — null calibration of the pass line: criterion (iv) applied to data simulated from the n = 60 MAP fit "
                 "(y* ~ N(c, s^2 R + sigma_n^2 I) on the 60 u; per-fold refit)", fontweight="bold", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    H.check_fig_bold(fig)
    fig.savefig(H.out(FIG_NULL), dpi=110)
    plt.close(fig)
    return fig


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--profile"]:
        profile()
    elif a[:1] == ["--null"]:
        null(a[1])
    elif a[:1] == ["--null16"]:                     # post-review item 6: R4 null at 16 restarts, seeds 750..754
        null(a[1], n_restarts=16, reps=5, out_path=os.path.join(HERE, f"null_{a[1]}_16.csv"))
    elif a[:1] == ["--define-p1"]:
        define_p1()
    elif a[:1] == ["--null-aggregate"]:
        null_aggregate()
    elif a[:1] == ["--figs-only"]:
        draw_profile()
        if os.path.isfile(OUT_NULL):
            draw_null()
    else:
        print(__doc__)
