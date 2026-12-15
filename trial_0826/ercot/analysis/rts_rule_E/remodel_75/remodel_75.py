#!/usr/bin/env python3
"""Prompt 75 §3 — Part 2: the seven structural candidates (S0–S6, plus P1 when §2.6 triggers) for N4 and R4 under
criterion (iv) at n = 60, scored per §3.3, selected per §3.4, drawn per §3.5.

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python; cd trial_0826/ercot
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/remodel_75.py --run N4 S1        # one objective x candidate
    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/remodel_75.py --aggregate        # table + selection + figures
    $PY analysis/rts_rule_E/remodel_75/remodel_75.py --figs-only                       # redraw from the frozen csvs

Per run: points_<obj>_<cand>.csv (600 held-out points, prompt-74 columns + lo95/hi95/nlpd), fit_<obj>_<cand>.json
(summary, bootstrap CI, drop-one flips, r1 block, n48 -> r1 block with the deployment check, full-fit hyperparameters
at n = 48 and n = 60, LOO at n = 60 incl. Q^2). Candidates never read each other's data; S5 = S0 under Arm m52+log1p.
"""
from __future__ import annotations

import contextlib
import json
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness_75 as H  # noqa: E402
import fit_v3 as F  # noqa: E402
from analysis.ercot_gp import ercot_gp_status as S  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

OBJS = ["N4", "R4"]
CANDS = ["S0", "S1", "S2", "S3", "S4", "S5", "S6"]
BASELINE = {"N4": "S0", "R4": "house"}                 # the committed fit per objective (N4 v2 = S0; R4 house)
LABEL = {"S0": "S0 fit v2", "S1": "S1 linear trend (marginalised)", "S2": "S2 sum kernel on total injection",
         "S3": "S3 log-linear heteroscedastic noise (8 restarts)", "S4": "S4 measured noise floor", "S5": "S5 log1p output",
         "S6": "S6 Laplace-marginalised predictive", "P1": "P1 profile-centred priors", "house": "house fit (committed R4)"}
UNITS = {"N4": ("h", 1.0), "R4": ("starts", 1.0)}
BAND_INFLATION = 1.25
PROFILE_JSON = os.path.join(HERE, "profile_75.json")
TABLE_CSV = os.path.join(HERE, "candidates_75.csv")
SELECT_JSON = os.path.join(HERE, "selection_75.json")
FIGS = H.FIGS


def points_path(o, c):
    return os.path.join(HERE, f"points_{o}_{c}.csv")


def fit_path(o, c):
    return os.path.join(HERE, f"fit_{o}_{c}.json")


def ctx_and_arm(cand, arms, o, pmax, p1=None):
    arm = arms[o]
    if cand == "house":
        return contextlib.nullcontext(), arm
    if cand == "S5":
        return F.fit_v3("S0"), H.log1p_arm()
    if cand == "P1":
        assert p1 is not None, "P1 needs the profile cell (profile_75.json)"
        return F.fit_v3("P1", p1=p1), arm
    return F.fit_v3(cand, pmax=pmax), arm


def load_p1(o):
    if not os.path.isfile(PROFILE_JSON):
        return None
    J = json.load(open(PROFILE_JSON))
    return (J.get("P1") or {}).get(o)


def _loo_block(gp, y, arm, sig):
    lo = S.loo(gp, y, arm, sig)
    m = lo["metrics"]
    return {"loo_cov95": int(m["cov95"]), "loo_rms_z": float(m["rms_z"]), "loo_nlpd": float(m["nlpd"]), "loo_q2": float(m["r2"]),
            "loo_rmse": float(m["rmse"])}


def run(o, cand, log=print):
    t0 = time.time()
    U, Y, keys, sites, lane = H.accumulated()
    arms, sig, ref = H.committed_arms()
    pmax = np.asarray(lane.ds.gen_pmax, float)
    assert list(lane.ds.sites) == sites and pmax.shape == (6,)
    p1 = load_p1(o) if cand == "P1" else None
    if cand == "P1" and p1 is None:
        log(f"[{o} P1] NOT RUN: no passing n = 48 cell in profile_75.json")
        return None
    ctx, arm = ctx_and_arm(cand, arms, o, pmax, p1)
    y = Y[o].to_numpy(float)
    log(f"[part 2] {o} {cand} ({LABEL[cand]}) arm {arm.name}")
    pdf = H.cv6_n(U, y, arm, sig[o], ctx, keys, log, label=f"{o} {cand}")
    pdf.insert(0, "arm", arm.name); pdf.insert(0, "fit", cand); pdf.insert(0, "objective", o)
    pdf.to_csv(H.out(points_path(o, cand)), index=False, float_format="%.12g")
    summ = H.summarise(pdf)
    drop_table = summ.pop("drop_one_table")
    r = H.n48_to_r1(U, y, arm, sig[o], ctx)
    gp48 = r.pop("gp")
    with ctx:
        gp60 = S.fit(U, y, arm, sig[o])
        H.assert_prior(gp60, U.shape[1])
        loo60 = _loo_block(gp60, y, arm, sig[o])
        loo48 = _loo_block(gp48, y[:H.N0], arm, sig[o])
    h60 = gp60.hyper() if hasattr(gp60, "hyper") else PB.hyper(gp60)
    h48 = gp48.hyper() if hasattr(gp48, "hyper") else PB.hyper(gp48)
    for h in (h60, h48):
        h.pop("t_train", None)
    rec = {"objective": o, "candidate": cand, "label": LABEL[cand], "arm": arm.name, "cfg": list(arm.cfg),
           "free_hyperparameters": F.FREE_HYPERS[cand], "n_restarts": (8 if cand == "S3" else (None if cand == "house" else 16)),
           "sigma_c": float(sig[o]), "p1": p1, "summary": summ, "drop_one_table": drop_table,
           "n48_to_r1": r, "full_fit_n60": {"hyper": h60, **loo60, "converged": getattr(gp60, "converged", None),
                                            "n_within_tol": getattr(gp60, "n_within_tol", None),
                                            "mode_gap_nats": getattr(gp60, "mode_gap_nats", None)},
           "full_fit_n48": {"hyper": h48, **loo48, "converged": getattr(gp48, "converged", None),
                            "n_within_tol": getattr(gp48, "n_within_tol", None)},
           "wall_s": time.time() - t0, "generated_utc": H.utc(), "sites": sites}
    with open(H.out(fit_path(o, cand)), "w") as f:
        json.dump(rec, f, indent=1, default=_jsonable)
    s = summ
    msg = (f"part 2 {o} {cand}: cov95 {s['cov95_count']}/600 ({s['cov95']:.4f}) rms z {s['rms_z']:.3f} NLPD {s['nlpd']:.4f} "
           f"-> {'PASS' if s['pass_iv'] else 'FAIL'}; CI cov [{s['cov95_ci05']:.3f}, {s['cov95_ci95']:.3f}] P(cov<0.90) {s['p_cov_below']:.2f}; "
           f"r1 cov {s['r1_cov95']:.3f} rms z {s['r1_rms_z']:.2f}; n48->r1 cov {r['n48r1_cov']}/12 mean z {r['n48r1_mean_z']:+.2f} "
           f"deploy {r['n48r1_deploy']}; converged {s['n_converged']}/{s['n_fits']}; {rec['wall_s']:.0f} s")
    H.progress(msg)
    return rec


def _jsonable(v):
    if isinstance(v, (np.floating, np.integer)):
        return v.item()
    if isinstance(v, np.ndarray):
        return v.tolist()
    if isinstance(v, (np.bool_,)):
        return bool(v)
    return str(v)


# --------------------------------------------------------------------------- #
# aggregation: candidate table (§3.3), selection (§3.4)
# --------------------------------------------------------------------------- #
def available(o):
    out = []
    for c in CANDS + ["P1"] + (["house"] if o == "R4" else []):
        if os.path.isfile(fit_path(o, c)) and os.path.isfile(points_path(o, c)):
            out.append(c)
    return out


def aggregate(log=print):
    rows, sel = [], {}
    for o in OBJS:
        cands = available(o)
        assert "S0" in cands, f"{o}: S0 missing"
        recs = {c: json.load(open(fit_path(o, c))) for c in cands}
        pts = {c: pd.read_csv(points_path(o, c)) for c in cands}
        p0 = pts["S0"]
        for c in cands:
            R, s, r = recs[c], recs[c]["summary"], recs[c]["n48_to_r1"]
            dm, se = H.paired_nlpd(pts[c], p0)
            row = {"objective": o, "candidate": c, "label": R["label"], "arm": R["arm"], "free_hyperparameters": R["free_hyperparameters"],
                   "n_restarts": R["n_restarts"], "cov95_count": s["cov95_count"], "cov95": s["cov95"], "rms_z": s["rms_z"], "mean_z": s["mean_z"],
                   "cov95_ci05": s["cov95_ci05"], "cov95_ci95": s["cov95_ci95"], "rms_z_ci05": s["rms_z_ci05"], "rms_z_ci95": s["rms_z_ci95"],
                   "p_cov_below": s["p_cov_below"], "pass_iv": s["pass_iv"], "nlpd": s["nlpd"],
                   "paired_nlpd_vs_S0": dm, "paired_se": se, "beats_S0": bool(dm < -se),
                   "n_converged": s["n_converged"], "n_fits": s["n_fits"], "n_within_tol_min": s["n_within_tol_min"],
                   "mode_gap_nats_min": s["mode_gap_nats_min"], "frac_fits_at_floor": s["frac_fits_at_floor"],
                   "fit_wall_s_total": s["fit_wall_s_total"], "wall_s": R["wall_s"],
                   "r1_cov95": s["r1_cov95"], "r1_rms_z": s["r1_rms_z"], "r1_mean_z": s["r1_mean_z"],
                   "n48r1_cov": r["n48r1_cov"], "n48r1_rms_z": r["n48r1_rms_z"], "n48r1_mean_z": r["n48r1_mean_z"], "n48r1_deploy": r["n48r1_deploy"],
                   "drop_one_flips": json.dumps(s["drop_one_flips"]), "drop_one_n_flips": s["drop_one_n_flips"],
                   "loo60_q2": R["full_fit_n60"]["loo_q2"], "loo60_cov95": R["full_fit_n60"]["loo_cov95"], "loo60_rms_z": R["full_fit_n60"]["loo_rms_z"],
                   "loo60_nlpd": R["full_fit_n60"]["loo_nlpd"],
                   "sd_ratio_vs_S0_all": (H.sd_ratio(pts[c], p0) if c != "S5" else np.nan),           # S5 sd is in log1p units: no ratio
                   "sd_ratio_vs_S0_r1": (H.sd_ratio(pts[c], p0, r1_only=True) if c != "S5" else np.nan),
                   "unconverged_frac": (1.0 - s["n_converged"] / s["n_fits"]) if s["n_converged"] is not None else None}
            row["band_inflation"] = bool(c == "S3" and row["sd_ratio_vs_S0_r1"] > BAND_INFLATION)
            row["selectable"] = bool(row["pass_iv"] and row["beats_S0"] and c not in ("house",))
            h = R["full_fit_n60"]["hyper"]
            row["ls_u_geomean_n60"] = float(np.exp(np.mean(np.log(h["ls_u"]))))
            row["noise_sd_raw_n60"] = h["noise_sd_raw"]
            row["noise_over_sigma_c_n60"] = h["noise_sd_raw"] / R["sigma_c"]
            rows.append(row)
        # ---- selection (§3.4) ----
        T = pd.DataFrame([x for x in rows if x["objective"] == o]).set_index("candidate")
        selectable = T[T.selectable].sort_values("nlpd")
        chosen, reason = None, "no selectable fit at n = 60"
        if len(selectable):
            best = selectable.index[0]
            tied = [best]
            for c in selectable.index[1:]:
                dm, se = H.paired_nlpd(pts[c], pts[best])
                if abs(dm) <= se:
                    tied.append(c)
            chosen = min(tied, key=lambda c: (T.loc[c, "free_hyperparameters"], float(T.loc[c, "nlpd"])))
            reason = f"selectable {list(selectable.index)}; lowest NLPD {best}; within 1 paired se of it {tied}; fewest free hyperparameters -> {chosen}"
        # best by paired NLPD (pass or not) for §5 V1/V2/V3
        cands_np = [c for c in T.index if c not in ("house",)]
        best_nlpd = min(cands_np, key=lambda c: float(T.loc[c, "paired_nlpd_vs_S0"]))
        over20 = [c for c in T.index if T.loc[c, "unconverged_frac"] is not None and float(T.loc[c, "unconverged_frac"]) > 0.2]
        sel[o] = {"selected": chosen, "reason": reason, "selectable": list(selectable.index), "best_by_paired_nlpd": best_nlpd,
                  "best_paired_nlpd_vs_S0": float(T.loc[best_nlpd, "paired_nlpd_vs_S0"]), "passing": list(T.index[T.pass_iv]),
                  "unconverged_over_20pct": over20, "n_pass_tests": int(len(cands_np)),
                  "baseline": BASELINE[o], "r4_q2_best": (float(T["loo60_q2"].max()) if o == "R4" else None),
                  "deploy_best": bool(T.loc[best_nlpd, "n48r1_deploy"]), "deploy_selected": (bool(T.loc[chosen, "n48r1_deploy"]) if chosen else None)}
        log(f"[select {o}] {sel[o]}")
    df = pd.DataFrame(rows)
    df.to_csv(H.out(TABLE_CSV), index=False, float_format="%.10g")
    with open(H.out(SELECT_JSON), "w") as f:
        json.dump({"selection": sel, "rule": "selectable iff PASS (iv) AND paired NLPD vs S0 < -1 se; lowest NLPD; ties within 1 paired se -> fewer free hyperparameters",
                   "multiplicity": {o: sel[o]["n_pass_tests"] for o in OBJS}, "generated_utc": H.utc()}, f, indent=1)
    H.progress("part 2 aggregated: " + "; ".join(f"{o}: selected {sel[o]['selected']} (selectable {sel[o]['selectable']}; passing {sel[o]['passing']}; "
                                                   f"best by paired NLPD {sel[o]['best_by_paired_nlpd']})" for o in OBJS))
    return df, sel


# --------------------------------------------------------------------------- #
# figures (R-G): parity + z panels per candidate, n48 -> r1, hyperparameters
# --------------------------------------------------------------------------- #
def _title(o, c, row):
    return (f"{o} {c}: cov95 {int(row.cov95_count)}/600 [{row.cov95_ci05:.3f}, {row.cov95_ci95:.3f}], rms z {row.rms_z:.2f} "
            f"[{row.rms_z_ci05:.2f}, {row.rms_z_ci95:.2f}] -> {'PASS' if row.pass_iv else 'FAIL'}")


def draw_parity(o, kind="parity"):
    """kind = 'parity': observed vs held-out predictive median with 95 % bars; kind = 'z': z vs observed."""
    df = pd.read_csv(TABLE_CSV)
    T = df[df.objective == o].set_index("candidate")
    cands = list(T.index)
    plt = H.plt_()
    ncol = 4
    nrow = int(np.ceil(len(cands) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(5.6 * ncol, 5.0 * nrow), squeeze=False)
    unit, k = UNITS[o]
    for i, c in enumerate(cands):
        ax = axes[i // ncol, i % ncol]
        P = pd.read_csv(points_path(o, c))
        row = T.loc[c]
        y, med, lo, hi, z = (P[v].to_numpy(float) for v in ("y", "pred_median", "lo95_raw", "hi95_raw", "z"))
        r1 = P["is_r1"].to_numpy(bool)
        for v in (y, med, lo, hi, z):
            assert v.shape == (600,) and np.isfinite(v).all(), (o, c)
        assert (lo <= med).all() and (med <= hi).all()
        cov, rz = H.pooled(z)
        assert abs(cov - float(row.cov95)) <= 1e-9 and abs(rz - float(row.rms_z)) <= 1e-9 and int(np.sum(np.abs(z) <= H.Z95)) == int(row.cov95_count)
        if kind == "parity":
            ax.vlines(y[~r1] * k, lo[~r1] * k, hi[~r1] * k, color="C0", alpha=0.18, lw=2)
            ax.vlines(y[r1] * k, lo[r1] * k, hi[r1] * k, color="C3", alpha=0.3, lw=2)
            ax.plot(y[~r1] * k, med[~r1] * k, "o", mfc="none", mec="C0", ms=4, label="n0 rows (hollow)")
            ax.plot(y[r1] * k, med[r1] * k, "o", color="C3", ms=4, label="r1 rows (filled)")
            lim = np.array([min(y.min(), lo.min()), max(y.max(), hi.max())]) * k
            ax.plot(lim, lim, "--", color="0.3", lw=1.2, label="1:1")
            ax.set_xlabel(f"observed {o} ({unit})")
            ax.set_ylabel(f"held-out predictive median ({unit})")
        else:
            ax.axhspan(-H.Z95, H.Z95, color="C2", alpha=0.12)
            ax.axhline(0, color="0.3", ls=":", lw=1)
            ax.plot(y[~r1] * k, z[~r1], "o", mfc="none", mec="C0", ms=4, label="n0 rows")
            ax.plot(y[r1] * k, z[r1], "o", color="C3", ms=4, label="r1 rows")
            rr = P[r1].groupby("row").agg(y=("y", "first"), z=("z", "mean"))
            for rw, q in rr.iterrows():
                if abs(q.z) > 1.0:
                    ax.annotate(str(int(rw) - H.N0 + 1), (q.y * k, q.z), fontsize=7, fontweight="bold", xytext=(3, 3), textcoords="offset points")
            ax.set_xlabel(f"observed {o} ({unit})")
            ax.set_ylabel("held-out z (noise-inclusive sd)")
        ax.set_title(_title(o, c, row), fontsize=8.5)
        if i == 0:
            ax.legend(fontsize=7)
        H.bold(ax)
    for j in range(len(cands), nrow * ncol):
        axes[j // ncol, j % ncol].axis("off")
    fig.suptitle(f"Prompt 75 — {o}: criterion (iv) at n = 60 per candidate ({'held-out parity' if kind == 'parity' else 'held-out z vs observed; r1 rows labelled by run_index when |mean z| > 1'}); "
                 f"10 partitions x 6 folds x 10 held out; bootstrap 90 % CI in brackets", fontweight="bold", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    return fig


def draw_n48_to_r1():
    df = pd.read_csv(TABLE_CSV)
    plt = H.plt_()
    rows_ = []
    for o in OBJS:
        for c in df[df.objective == o]["candidate"]:
            rows_.append((o, c))
    ncol = 7
    nrow = int(np.ceil(len(rows_) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(4.4 * ncol, 4.3 * nrow), squeeze=False)
    U, Y, keys, sites, lane = H.accumulated()
    for i, (o, c) in enumerate(rows_):
        ax = axes[i // ncol, i % ncol]
        R = json.load(open(fit_path(o, c)))["n48_to_r1"]
        y = Y[o].to_numpy(float)[H.N0:]
        med, lo, hi, z = (np.asarray(R[v], float) for v in ("n48r1_pred_median", "n48r1_lo95", "n48r1_hi95", "n48r1_z"))
        for v in (med, lo, hi, z):
            assert v.shape == (12,) and np.isfinite(v).all()
        assert int(R["n48r1_cov"]) == int(np.sum((lo <= y) & (y <= hi))) and abs(z.mean() - R["n48r1_mean_z"]) <= 1e-9
        unit, k = UNITS[o]
        ax.vlines(y * k, lo * k, hi * k, color="C3", alpha=0.35, lw=3)
        ax.plot(y * k, med * k, "o", color="C3", ms=5)
        for j in range(12):
            ax.annotate(str(j + 1), (y[j] * k, med[j] * k), fontsize=7, fontweight="bold", xytext=(3, 3), textcoords="offset points")
        lim = np.array([min(y.min(), lo.min()), max(y.max(), hi.max())]) * k
        ax.plot(lim, lim, "--", color="0.3", lw=1.2)
        ax.set_xlabel(f"observed {o} r1 ({unit})")
        ax.set_ylabel(f"predicted from the 48 starts ({unit})")
        ax.set_title(f"{o} {c}: cov {R['n48r1_cov']}/12, mean z {R['n48r1_mean_z']:+.2f}, rms z {R['n48r1_rms_z']:.2f}\n"
                     f"deployment check {'PASS' if R['n48r1_deploy'] else 'FAIL'} (|mean z| <= 0.5 and cov >= 9)", fontsize=8.5)
        H.bold(ax)
    for j in range(len(rows_), nrow * ncol):
        axes[j // ncol, j % ncol].axis("off")
    fig.suptitle("Prompt 75 — n48 -> r1: the 12 round-1 designs predicted from the 48 starts (the only prospective test); 95 % noise-inclusive bars; "
                 "labels = r1 run_index", fontweight="bold", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    return fig


def draw_hyper():
    df = pd.read_csv(TABLE_CSV)
    plt = H.plt_()
    fig, axes = plt.subplots(2, 3, figsize=(19, 10))
    sites = None
    for r_, o in enumerate(OBJS):
        cands = list(df[df.objective == o]["candidate"])
        recs = {c: json.load(open(fit_path(o, c))) for c in cands}
        sites = recs["S0"]["sites"]
        ax = axes[r_, 0]
        for j, c in enumerate(cands):
            ls = np.asarray(recs[c]["full_fit_n60"]["hyper"]["ls_u"], float)
            assert ls.shape == (6,) and (ls > 0).all() and np.isfinite(ls).all()
            ax.plot(np.arange(6) + (j - len(cands) / 2) * 0.08, ls, "o-", ms=5, lw=1, label=c)
        ax.set_yscale("log")
        ax.set_xticks(range(6)); ax.set_xticklabels([f"site {s}" for s in sites], fontsize=9)
        ax.set_ylabel("ARD lengthscale (u units), n = 60 fit")
        ax.set_title(f"{o}: lengthscales per site and candidate", fontsize=10)
        ax.legend(fontsize=7, ncol=2)
        H.bold(ax)
        ax = axes[r_, 1]
        sig = recs["S0"]["sigma_c"]
        vals = [recs[c]["full_fit_n60"]["hyper"]["noise_sd_raw"] / sig for c in cands]
        assert np.isfinite(vals).all() and (np.asarray(vals) > 0).all()
        ax.bar(range(len(cands)), vals, color=["C3" if c == "S3" else "C0" for c in cands])
        ax.axhline(1.0, color="0.3", ls=":", lw=1)
        ax.set_xticks(range(len(cands))); ax.set_xticklabels(cands, fontsize=9)
        ax.set_ylabel("fitted noise sd / sigma_c (S3: at u = 1/2)")
        ax.set_title(f"{o}: noise sd relative to the chatter sd sigma_c = {sig:.3g}", fontsize=10)
        H.bold(ax)
        ax = axes[r_, 2]
        h1 = recs.get("S1", {}).get("full_fit_n60", {}).get("hyper", {})
        h3 = recs.get("S3", {}).get("full_fit_n60", {}).get("hyper", {})
        h2 = recs.get("S2", {}).get("full_fit_n60", {}).get("hyper", {})
        x = np.arange(6)
        if h1:
            b = np.asarray(h1["beta_std"], float); assert np.isfinite(b).all()
            ax.bar(x - 0.2, b, width=0.4, label="S1 beta-hat (standardized y per unit u)", color="C1")
        if h3:
            g = np.asarray(h3["gamma"], float); assert np.isfinite(g).all()
            ax.bar(x + 0.2, g, width=0.4, label="S3 gamma-hat (log noise variance per unit u)", color="C3")
        ax.axhline(0, color="0.3", lw=1)
        ax.set_xticks(x); ax.set_xticklabels([f"site {s}" for s in sites], fontsize=9)
        ax.set_ylabel("coefficient (standardized scale)")
        t2 = f"\nS2 fraction of variance on t = {h2['frac_t']:.2f} (restarts {h2['frac_t_restarts_min']:.2f}-{h2['frac_t_restarts_max']:.2f})" if h2 else ""
        ax.set_title(f"{o}: S1 beta-hat and S3 gamma-hat{t2}", fontsize=9.5)
        ax.legend(fontsize=7)
        H.bold(ax)
    fig.suptitle("Prompt 75 — what changed in the fits (n = 60 full fits): lengthscales, noise / sigma_c, S1 beta-hat, S3 gamma-hat, S2 fraction. "
                 "Standardized scale; raw = x s_y (N4 h, R4 starts).", fontweight="bold", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    return fig


def figs(log=print):
    os.makedirs(FIGS, exist_ok=True)
    plt = H.plt_()
    outs = {}
    for o in OBJS:
        for kind, name in (("parity", f"fig_parity_cv_{o}.png"), ("z", f"fig_z_cv_{o}.png")):
            fig = draw_parity(o, kind)
            H.check_fig_bold(fig)
            p = H.out(os.path.join(FIGS, name)); fig.savefig(p, dpi=110); plt.close(fig); outs[name] = p
    for fn, name in ((draw_n48_to_r1, "fig_n48_to_r1.png"), (draw_hyper, "fig_hyper_75.png")):
        fig = fn()
        H.check_fig_bold(fig)
        p = H.out(os.path.join(FIGS, name)); fig.savefig(p, dpi=110); plt.close(fig); outs[name] = p
    log(f"[figs] {list(outs)}")
    return outs


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--run"]:
        run(a[1], a[2])
    elif a[:1] == ["--aggregate"]:
        aggregate()
        figs()
    elif a[:1] == ["--figs-only"]:
        figs()
    else:
        print(__doc__)
