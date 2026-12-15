#!/usr/bin/env python3
"""Prompt 75 §1 — Part 0: what the prompt-74 CV data already say. Reads cv6_n60_B_points.csv (frozen) + two refits
(the committed N4 v2 and R4 house fits at n = 48, for the row-48 gap).

    EMU_THREADS=4 $PY analysis/rts_rule_E/remodel_75/part0_75.py            # tables + json + figure
    $PY analysis/rts_rule_E/remodel_75/part0_75.py --figs-only              # redraw from the frozen csvs

Writes rowz_75.csv (§1.1), dropone_75.csv (§1.2), row48_75.csv (§1.3), part0_75.json (§1.3 gap, §1.4 bootstrap CIs),
figs/fig_rowz_75.png.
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
from analysis.ercot_gp import ercot_gp_status as S  # noqa: E402
from analysis.ercot_gp import ercot_gp_partb as PB  # noqa: E402

CASES = [("N4", "v2"), ("N4", "v2tight"), ("R4", "house"), ("E1", "v2")]
ROWS_OF_INTEREST = [48, 50, 55]                     # r1 run_index 1, 3, 8: same u except u_146 = 0.41 / 0 / 0.95
OUT_ROWZ = os.path.join(HERE, "rowz_75.csv")
OUT_DROP = os.path.join(HERE, "dropone_75.csv")
OUT_R48 = os.path.join(HERE, "row48_75.csv")
OUT_JSON = os.path.join(HERE, "part0_75.json")
OUT_FIG = os.path.join(H.FIGS, "fig_rowz_75.png")


def main(log=print):
    t0 = time.time()
    U, Y, keys, sites, lane = H.accumulated()
    arms, sig, ref = H.committed_arms()
    pmax = np.asarray(lane.ds.gen_pmax, float)
    w = pmax / pmax.sum()
    P = pd.read_csv(H.P74_POINTS)
    S74 = pd.read_csv(H.P74_SUMMARY)
    rowz, drop, boots = [], [], {}
    for o, fit in CASES:
        d = P[(P.objective == o) & (P.fit == fit)]
        assert len(d) == H.NPART * H.N
        # the frozen csv must agree with the frozen summary before anything is derived from it
        s = S74[(S74.objective == o) & (S74.fit == fit)].iloc[0]
        cov, rz = H.pooled(d["z"])
        assert abs(cov - s.cv6_cov95) <= 1e-9 and abs(rz - s.cv6_rms_z) <= 1e-9, (o, fit)
        t = H.row_z_table(d)
        t.insert(0, "fit", fit); t.insert(0, "objective", o)
        for j, s_ in enumerate(sites):
            t[f"u_{s_}"] = U[t["row"].to_numpy(int), j]
        t["run_index"] = np.where(t.is_r1, t["row"] - H.N0 + 1, 0)
        rowz.append(t)
        do = H.drop_one(d)
        for r in do["drop_one_table"]:
            drop.append({"objective": o, "fit": fit, **r, "flip": r["row"] in do["drop_one_flips"]})
        boots[f"{o}_{fit}"] = {"cov95": cov, "cov95_count": int(round(cov * 600)), "rms_z": rz, "pass_iv": H.passes(cov, rz),
                               **H.boot_ci(d), "drop_one_flips": do["drop_one_flips"],
                               "drop_one_flip_run_index": [int(r - H.N0 + 1) for r in do["drop_one_flips"] if r >= H.N0],
                               "r1": H.r1_block(d)}
        log(f"[part 0] {o} {fit}: cov95 {cov:.4f} rms z {rz:.3f}; boot CI cov [{boots[f'{o}_{fit}']['cov95_ci05']:.3f}, "
            f"{boots[f'{o}_{fit}']['cov95_ci95']:.3f}] P(cov<0.90) {boots[f'{o}_{fit}']['p_cov_below']:.2f}; drop-one flips {do['drop_one_flips']}")
    rowz = pd.concat(rowz, ignore_index=True)
    rowz.to_csv(H.out(OUT_ROWZ), index=False, float_format="%.10g")
    pd.DataFrame(drop).to_csv(H.out(OUT_DROP), index=False, float_format="%.10g")
    # ---- §1.3 row 48 and its neighbours: two refits (committed fits at n = 48) ----
    d48 = np.linalg.norm(U[:H.N0] - U[48], axis=1)
    near = np.argsort(d48)[:2].tolist()
    rows = ROWS_OF_INTEREST + near
    preds = {}
    for o, ctx in (("N4", PB.fit_v2()), ("R4", contextlib.nullcontext())):
        y = Y[o].to_numpy(float)
        with ctx:
            gp = S.fit(U[:H.N0], y[:H.N0], arms[o], sig[o])
            H.assert_prior(gp, 6)
            mu, sd = gp.predict_t(U[rows])
        preds[o] = (mu, sd)
    tab = []
    for i, r in enumerate(rows):
        rec = {"row": int(r), "key": keys[r], "is_r1": bool(r >= H.N0), "run_index": int(r - H.N0 + 1) if r >= H.N0 else None,
               "dist_u_to_row48": float(np.linalg.norm(U[r] - U[48])), "t_pmax_weighted": float(U[r] @ w)}
        for j, s_ in enumerate(sites):
            rec[f"u_{s_}"] = float(U[r, j])
        for o in ("N4", "R4"):
            y = float(Y[o].to_numpy(float)[r])
            mu, sd = float(preds[o][0][i]), float(preds[o][1][i])
            rec.update({f"{o}_obs": y, f"{o}_sigma_c": float(sig[o]), f"{o}_pred_n48": mu, f"{o}_sd_n48": sd,
                        f"{o}_gap": y - mu, f"{o}_gap_over_sigma_c": (y - mu) / sig[o], f"{o}_gap_over_sd": (y - mu) / sd,
                        f"{o}_gap_within_3sigma_c": bool(abs(y - mu) <= 3 * sig[o])})
        tab.append(rec)
    r48 = pd.DataFrame(tab)
    r48.to_csv(H.out(OUT_R48), index=False, float_format="%.10g")
    g = r48[r48.row == 48].iloc[0]
    out = {"generated_utc": H.utc(), "cases": boots, "nearest_n0_rows_to_48": near,
           "row48": {"u": [float(v) for v in U[48]], "t": float(U[48] @ w),
                     "N4": {"obs": g.N4_obs, "pred_n48": g.N4_pred_n48, "sd_n48": g.N4_sd_n48, "gap": g.N4_gap, "gap_over_sigma_c": g.N4_gap_over_sigma_c,
                            "within_3_sigma_c": bool(g.N4_gap_within_3sigma_c), "sigma_c": float(sig["N4"])},
                     "R4": {"obs": g.R4_obs, "pred_n48": g.R4_pred_n48, "sd_n48": g.R4_sd_n48, "gap": g.R4_gap, "gap_over_sigma_c": g.R4_gap_over_sigma_c,
                            "within_3_sigma_c": bool(g.R4_gap_within_3sigma_c), "sigma_c": float(sig["R4"])}},
           "wall_s": time.time() - t0}
    with open(H.out(OUT_JSON), "w") as f:
        json.dump(out, f, indent=1, default=float)
    draw(log)
    H.progress(f"part 0 done: N4 v2 drop-one flips (run_index) {boots['N4_v2']['drop_one_flip_run_index']} + n0 rows "
               f"{[r for r in boots['N4_v2']['drop_one_flips'] if r < 48]}; row-48 N4 gap {g.N4_gap:+.1f} h = {g.N4_gap_over_sigma_c:+.2f} sigma_c "
               f"({'within' if g.N4_gap_within_3sigma_c else 'OUTSIDE'} 3 sigma_c), R4 gap {g.R4_gap:+.1f} = {g.R4_gap_over_sigma_c:+.2f} sigma_c; "
               f"P(cov<0.90): " + ", ".join(f"{k} {v['p_cov_below']:.2f}" for k, v in boots.items()) + f"; {out['wall_s']:.0f} s")
    return out


def draw(log=print):
    rowz = pd.read_csv(OUT_ROWZ)
    P = pd.read_csv(H.P74_POINTS)
    plt = H.plt_()
    fig, axes = plt.subplots(2, 2, figsize=(17, 9.5))
    for ax, (o, fit) in zip(axes.ravel(), CASES):
        t = rowz[(rowz.objective == o) & (rowz.fit == fit)].sort_values("row")
        d = P[(P.objective == o) & (P.fit == fit)]
        zm, zs = t["z_mean"].to_numpy(float), t["z_sd"].to_numpy(float)
        assert len(t) == H.N and np.isfinite(zm).all() and np.isfinite(zs).all() and (zs >= 0).all()
        chk = d.groupby("row")["z"].mean().sort_index().to_numpy()
        assert np.allclose(chk, zm, rtol=0, atol=1e-9)                       # the csv is what the points say
        r1 = t["is_r1"].to_numpy(bool)
        x = t["row"].to_numpy(int)
        ax.axhspan(-H.Z95, H.Z95, color="C2", alpha=0.12)
        ax.axhline(0, color="0.3", ls=":", lw=1)
        ax.errorbar(x[~r1], zm[~r1], yerr=zs[~r1], fmt="o", mfc="none", mec="C0", ecolor="C0", ms=5, lw=1, label="n0 rows (hollow): mean z ± sd over 10 partitions")
        ax.errorbar(x[r1], zm[r1], yerr=zs[r1], fmt="o", color="C3", ms=6, lw=1.2, label="r1 rows (filled)")
        for xi, zi, ri, isr in zip(x, zm, t["run_index"].to_numpy(int), r1):
            if abs(zi) > H.Z95:
                ax.annotate(f"r1 #{ri}" if isr else f"n0 row {xi}", (xi, zi), fontsize=7.5, fontweight="bold", xytext=(3, 4), textcoords="offset points")
        cov, rz = H.pooled(d["z"])
        ax.set_title(f"{o} {fit}: pooled cov95 {int(round(cov * 600))}/600, rms z {rz:.3f} -> {'PASS' if H.passes(cov, rz) else 'FAIL'}", fontsize=10.5)
        ax.set_xlabel("row (0–47 = n0_E Sobol starts; 48–59 = r1 run_index 1–12)")
        ax.set_ylabel("held-out z, mean ± sd over the 10 partitions")
        ax.axvline(H.N0 - 0.5, color="0.5", lw=1)
        ax.legend(fontsize=8, loc="upper left")
        H.bold(ax)
    fig.suptitle("Prompt 75 Part 0 — per-row held-out z from the prompt-74 criterion-(iv) point table (cv6_n60_B_points.csv); "
                 "labels where |mean z| > 1.96", fontweight="bold", fontsize=11.5)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    H.check_fig_bold(fig)
    fig.savefig(H.out(OUT_FIG), dpi=110)
    plt.close(fig)
    log(f"[fig] {OUT_FIG}")
    return fig


if __name__ == "__main__":
    if "--figs-only" in sys.argv:
        draw()
    else:
        main()
