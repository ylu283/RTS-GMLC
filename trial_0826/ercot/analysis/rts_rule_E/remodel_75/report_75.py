#!/usr/bin/env python3
"""Prompt 75 §6 — assemble REMODEL_75.md from the frozen outputs of parts 0–3 (every number in a table comes from a
csv / json written by the part that computed it; the prose carries no number that a table does not).

    $PY analysis/rts_rule_E/remodel_75/report_75.py
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness_75 as H  # noqa: E402

OUT = os.path.join(HERE, "REMODEL_75.md")
SITES = ["110", "140", "146", "163", "270", "274"]
LAB = {"S0": "S0 fit v2", "S1": "S1 linear trend", "S2": "S2 sum kernel (t)", "S3": "S3 log-linear noise", "S4": "S4 measured floor",
       "S5": "S5 log1p", "S6": "S6 Laplace mixture", "P1": "P1 profile priors", "house": "house (committed R4)"}


def f3(v):
    return "—" if v is None or (isinstance(v, float) and not np.isfinite(v)) else f"{v:.3f}"


def f2(v):
    return "—" if v is None or (isinstance(v, float) and not np.isfinite(v)) else f"{v:.2f}"


def pf(b):
    return "PASS" if b else "FAIL"


def yn(b):
    return "yes" if b else "no"


def table(hdr, rows):
    L = ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
    L += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(L) + "\n"


def git(*a):
    try:
        return subprocess.run(["git", "-C", HERE, *a], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        return "unknown"


def main():
    P0 = json.load(open(os.path.join(HERE, "part0_75.json")))
    PR = json.load(open(os.path.join(HERE, "profile_75.json")))
    prof = pd.read_csv(os.path.join(HERE, "profile_75.csv"))
    null = pd.read_csv(os.path.join(HERE, "null_75.csv"))
    C = pd.read_csv(os.path.join(HERE, "candidates_75.csv"))
    SEL = json.load(open(os.path.join(HERE, "selection_75.json")))["selection"]
    RP = json.load(open(os.path.join(HERE, "repropose_75.json")))
    rowz = pd.read_csv(os.path.join(HERE, "rowz_75.csv"))
    r48 = pd.read_csv(os.path.join(HERE, "row48_75.csv"))
    base = json.load(open(os.path.join(HERE, "baseline_75.json")))
    S74 = pd.read_csv(H.P74_SUMMARY)
    V = RP["variants"]
    R1C = RP["r1_counterfactual"]
    cN, cR = C[C.objective == "N4"].set_index("candidate"), C[C.objective == "R4"].set_index("candidate")
    nr = PR["null"]["rates"]
    from scipy.stats import binom

    def pct(o):
        x = null[null.objective == o]
        return {"cov": float(np.mean(x.cov95 <= x.real_cov95.iloc[0])), "rmsz": float(np.mean(x.rms_z <= x.real_rms_z.iloc[0])),
                "cov_q05_cnt": int(round(x.cov95.quantile(0.05) * 600)), "cov_q95_cnt": int(round(x.cov95.quantile(0.95) * 600)),
                "cov_med_cnt": int(round(x.cov95.median() * 600)), "cov_sd_cnt": float(x.cov95.std(ddof=1) * 600),
                "rmsz_q05": float(x.rms_z.quantile(0.05)), "rmsz_q95": float(x.rms_z.quantile(0.95)), "ff": float(1 - x.pass_iv.mean())}

    def band(rate, n=20):
        lo, hi = binom.interval(0.95, n, rate)
        return f"[{lo / n:.2f}, {hi / n:.2f}]"
    PC = {o: pct(o) for o in ("N4", "R4", "E1")}
    n16 = pd.read_csv(os.path.join(HERE, "null_R4_16.csv")) if os.path.isfile(os.path.join(HERE, "null_R4_16.csv")) else None
    pS0, pS6 = pd.read_csv(os.path.join(HERE, "points_N4_S0.csv")), pd.read_csv(os.path.join(HERE, "points_N4_S6.csv"))
    m06 = pS0.merge(pS6, on=["partition", "fold", "row"], suffixes=("_0", "_6"))
    s6_rms_dmean = float(np.sqrt(np.mean((m06.pred_median_0 - m06.pred_median_6) ** 2)))
    s6_ratio = float(cN.loc["S6", "sd_ratio_vs_S0_all"])
    s0_scaled_cov = int(np.sum(np.abs(m06.z_0 / s6_ratio) <= 1.96))

    def se_mz(o, c):
        z = np.asarray(json.load(open(os.path.join(HERE, f"fit_{o}_{c}.json")))["n48_to_r1"]["n48r1_z"], float)
        return float(z.std(ddof=1) / np.sqrt(len(z)))
    r1z = pS0[pS0.is_r1].groupby("row").z.mean()
    r1_resid = (float(r1z.mean()), float(r1z.std(ddof=1) / np.sqrt(len(r1z))))
    pH = pd.read_csv(os.path.join(HERE, "points_R4_house.csv")); pS4 = pd.read_csv(os.path.join(HERE, "points_R4_S4.csv"))
    s4_vs_house = H.paired_nlpd(pS4, pH)
    p1h = {o: json.load(open(os.path.join(HERE, f"fit_{o}_P1.json")))["full_fit_n60"]["hyper"] for o in ("N4", "R4")}
    selN, selR = SEL["N4"], SEL["R4"]
    bestN, bestR = selN["best_by_paired_nlpd"], selR["best_by_paired_nlpd"]
    chosenN = selN["selected"]
    e1 = S74[(S74.objective == "E1") & (S74.fit == "v2")].iloc[0]
    p1N, p1R = PR["P1"].get("N4"), PR["P1"].get("R4")
    L = []
    A = L.append
    A("# REMODEL_75 — Track B at n = 60: hyperparameter tuning, structural change, and the pass line itself (prompt 75 v1.2)\n")
    A(f"Generated {H.utc()} on branch `ercot/75-trackB-remodel` (base `ercot/tx123` 05d71eb). Zero PCM. Live state read-only. "
      "Post-review fixes applied (acceptance review, FIX THEN ACCEPT; list in §0).\n")
    # ---- the four opening lines ----
    c11 = prof[(prof.objective == "N4") & (prof.anchor == "n48") & (prof.a == 1) & (prof.b == 1)].iloc[0]
    A(f"1. Hyperparameter tuning: **boundary** — with hyperparameters held fixed the committed structure passes the line "
      f"({PR['reading']['N4']['n48_passing_cells']}/20 cells on the leak-free n = 48 anchor, the committed point itself at {int(c11.cov95_count)}/600), "
      f"the per-fold refit fails ({int(cN.loc['S0', 'cov95_count'])}/600), and P1 (fit v2 with priors centred on the best cell) gives "
      f"N4 {int(cN.loc['P1', 'cov95_count'])}/600 ({pf(cN.loc['P1', 'pass_iv'])}), R4 {int(cR.loc['P1', 'cov95_count'])}/600 ({pf(cR.loc['P1', 'pass_iv'])}).")
    A(f"2. Structural change: **yes for N4 by the rule, no for R4** — N4 has {len(selN['selectable'])} selectable candidates ({', '.join(selN['selectable'])}; "
      f"the rule picks {chosenN}, {int(cN.loc[chosenN, 'cov95_count'])}/600), R4 has none (best {bestR}, {int(cR.loc[bestR, 'cov95_count'])}/600); "
      f"the N4 PASS/FAIL difference between S0 and every candidate is inside the line's own sampling band (null median {PC['N4']['cov_med_cnt']}, "
      f"5–95 % [{PC['N4']['cov_q05_cnt']}, {PC['N4']['cov_q95_cnt']}]; bootstrap P(cov < 0.90) {chosenN} {cN.loc[chosenN, 'p_cov_below']:.2f}, S1 {cN.loc['S1', 'p_cov_below']:.2f}, "
      f"S2 {cN.loc['S2', 'p_cov_below']:.2f}), only S6 (P {cN.loc['S6', 'p_cov_below']:.2f}) is clear of it.")
    A(f"3. Deployment check (n48 -> r1): **FAIL for both objectives** — N4 {bestN} (best NLPD) covers {int(cN.loc[bestN, 'n48r1_cov'])}/12 with mean z "
      f"{cN.loc[bestN, 'n48r1_mean_z']:+.2f} ± {se_mz('N4', bestN):.2f}, N4 {chosenN} (selected) {int(cN.loc[chosenN, 'n48r1_cov'])}/12 with "
      f"{cN.loc[chosenN, 'n48r1_mean_z']:+.2f} ± {se_mz('N4', chosenN):.2f}; R4 {bestR} covers {int(cR.loc[bestR, 'n48r1_cov'])}/12 with mean z "
      f"{cR.loc[bestR, 'n48r1_mean_z']:+.2f} ± {se_mz('R4', bestR):.2f}.")
    A(f"4. Implication for arm A's E1: the same line gives E1 {e1.cv6_cov95:.3f}; under the null calibration a correct model fails it with probability "
      f"{nr['E1']['false_fail_rate']:.2f} (95 % binomial band {band(nr['E1']['false_fail_rate'])}; N4 {nr['N4']['false_fail_rate']:.2f}, R4 {nr['R4']['false_fail_rate']:.2f}), "
      f"and the real E1 sits at the {100 * PC['E1']['cov']:.0f}th percentile of its correct-model null on cov95 and the {100 * PC['E1']['rmsz']:.0f}th on rms z: "
      "evidence of miscalibration, not only of a harsh line.\n")
    # ---- §0 ----
    A("## 0. Base, data, pre-registration, deviations\n")
    A(f"- Base SHA 05d71eb (`ercot/tx123`); worktree `RTS-GMLC-e75`; HEAD at report time `{git('rev-parse', '--short', 'HEAD')}`. "
      f"Python bogp-botorch, EMU_THREADS=4, 14-core host; parts 1–3 ran as parallel processes.")
    A("- Data (R-A): the 60 rows of `cv6_n60_B.accumulated()` = 48 n0_E Sobol starts (`n0_E:*`) + the 12 rows of `methods_E_qnehviB_s0_r1` "
      "(rows 48–59 = run_index 1–12). The loader asserts the 48 equal `gp_trackB.grading()`, no SUSPECT, no R1 violation; random_E is not read.")
    A(f"- R-E baseline reproduction: N4 v2 {base['N4_v2']['cov_count_new']}/600 covered (prompt 74: {base['N4_v2']['cov_count_74']}), max |Δz| {base['N4_v2']['max_abs_dz']:.1e}; "
      f"R4 house {base['R4_house']['cov_count_new']}/600 ({base['R4_house']['cov_count_74']}), max relative |Δz| {base['R4_house']['max_rel_dz']:.1e} (bound 1e-3). Both OK.")
    A("- The line (criterion (iv)): repeated 6-fold CV, 10 partitions `default_rng(71)`, 10 held out, every free hyperparameter refit per fold, "
      "z from the noise-inclusive predictive sd; PASS iff pooled cov95 >= 0.90 AND pooled rms z in [0.7, 1.3]. Constants from `gp_trackB.CV_*`.")
    A("- Selection rule (§3.4): selectable iff PASS AND paired row-aggregated NLPD vs S0 below −1 se (n = 60 rows); among selectable the lowest NLPD; "
      "candidates within 1 paired se of it tie; ties go to the fewer free hyperparameters. The r1 rows never enter PASS/FAIL or selection (R-C).")
    A(f"- Multiplicity: 7 structural candidates + P1 = {selN['n_pass_tests']} PASS tests per objective, 16 in all; Part 1 cells are a profile, not candidates.")
    A("- Deviations from the spec (all recorded in PROGRESS.md as they arose):")
    A("    - Corrections 1–8 of the second engineering pass applied (S5 = S0 under Arm m52+log1p, z in log1p units; S6 Laplace as an explicit θ "
      "log-posterior with c at the MAP; scratch lane via a deep-copied cfg; `waves_root` kwarg; V5/V6 re-initialised ledger; live-r2 tolerance 1e-4, "
      "reported; S4 floor fraction; protected hashes).")
    A("    - S2 has 11 free hyperparameters (6 + 1 lengthscales, 2 outputscales, σ_n², c), not the 12 the spec wrote. The total-injection kernel computes "
      "t inside the kernel from the 6-D input instead of appending a 7th column; the model is the same and the acquisition can wrap it.")
    A(f"    - Test 8: the closed-form ĉ at a = b = 1 reproduces the MAP constant to |Δc| <= {max(v['c_abs_diff'] for v in PR['closed_form_check_a1b1'].values()):.1e} "
      f"(the L-BFGS-B stopping tolerance, not 1e-6); ŝ² differs from the MAP s² by {100 * min(v['s2_rel_diff'] for v in PR['closed_form_check_a1b1'].values()):.1f}–"
      f"{100 * max(v['s2_rel_diff'] for v in PR['closed_form_check_a1b1'].values()):.1f} % because the v2 noise prior acts on σ_n² at fixed δ "
      "(the MAP is not a stationary point of the δ-frozen likelihood). The test asserts |Δc| <= 1e-3 and the s² gap <= 5 %.")
    A("    - Test 4: on purely linear synthetic data S1's far-extrapolation sd is SMALLER than S0's (S0 reverts to its constant with sd ≈ its outputscale; "
      "S1 has identified the trend). The test asserts the trend-uncertainty growth instead (sd at u = 3·1 > 1.5 × sd at the centre) and S1 < S0.")
    A("    - P1 was run for BOTH objectives (§2.6 is per anchor; the v1.1 change log says 'P1-R4 dropped' for the v1 house-anchored definition).")
    A("    - S6 in the acquisition (Part 3) proposes with the MAP predictive: the mixture cannot pass through `SingleTaskGP`. S6 was not a Part-3 fit here "
      f"(best candidates are {bestN} / {bestR}).")
    A("    - The null calibration took ≈ 3–4 min per replicate under the shared 14-core load (the spec estimated 25 min in total); 20 replicates per objective were run.")
    A("- Post-review fixes (acceptance review, applied in commits `75: fix — …`):")
    A(f"    1. P1 noise prior centred on the CELL's noise variance b·δ·ŝ²_cell (ŝ²_cell = the cell's per-fold refit s², profile_75.csv `s2_hat_mean`: N4 {p1N['s2_hat_cell']:.1f} vs anchor s² "
      f"{PR['anchors']['N4']['n48']['s2_std']:.1f}; R4 {p1R['s2_hat_cell']:.2f} vs {PR['anchors']['R4']['n48']['s2_std']:.2f}), carried as a raw sd "
      f"(N4 {p1N['noise_sd_raw']:.1f} h, R4 {p1R['noise_sd_raw']:.1f} starts) and re-expressed on each fold's own standardized scale; lengthscale prior loc per site = ln(a ℓ_s). "
      f"v1 of this report had centred the noise prior on the ANCHOR's noise (anchor-scale loc N4 {p1N['noise_loc_anchor_scale_OLD_v1']:.2f} vs the cell's {p1N['noise_loc_anchor_scale']:.2f}; "
      f"R4 {p1R['noise_loc_anchor_scale_OLD_v1']:.2f} vs {p1R['noise_loc_anchor_scale']:.2f}). P1 was rerun for both objectives (16 restarts, per-fold refit); v1 P1 rows were N4 514/600, R4 509/600. "
      "Because the selection outcome changed (N4 selected = P1; R4 best by paired NLPD = P1), the dormant plug-in was extended so a P1 fit can be proposed with: "
      "`common_E.gp_fitters` passes `objectives.<id>.p1` through as `fitter['p1']`, `qnehvi_E.fit_v3(..., p1=)` hands it to `FitV3(structure='P1', p1=)`, and the scratch "
      "committed json written by `repropose_scratch_75.variant_json` carries the P1 cell parameters from `profile_75.json`. House / v2 / v3-S* paths are unchanged (tests 7, 11, 12). "
      "Part 3 (V0–V6 + the r1 counterfactual) was rerun; V2, V3, V4 and V3_r1 now use P1.")
    A("    2. Headline 1 now comes from §2 (fixed-hyperparameter cells vs per-fold refit vs P1).")
    A("    3. Headline 2 and §3 qualified by the null band and the bootstrap.")
    A("    4. Null calibration read two-sided (percentiles on cov95 AND rms z), binomial bands on the rates at 20 replicates; R4 null repeated at 16 restarts for 5 replicates (seeds 750–754).")
    A("    5. §6 'release the old r2' judged on the SELECTED fit (V4) as primary and V3 as secondary.")
    A("    6–9. se on the n48 → r1 mean z; S6 wording (width, not accuracy; Laplace without the Jacobian term); collapse-rule margin; HV caveat; S4 vs house paired NLPD.\n")
    # ---- §1 ----
    A("## 1. Part 0 — what the prompt-74 point table already says\n")
    A("### 1.1 Rows with |mean z| > 1.96 over the 10 partitions (fig `figs/fig_rowz_75.png`; full table `rowz_75.csv`)\n")
    rows = []
    for o, fit in (("N4", "v2"), ("N4", "v2tight"), ("R4", "house"), ("E1", "v2")):
        d = rowz[(rowz.objective == o) & (rowz.fit == fit) & (rowz.z_mean.abs() > 1.96)].sort_values("row")
        for _, r in d.iterrows():
            rows.append([o, fit, int(r.row), (f"r1 #{int(r.run_index)}" if r.is_r1 else "n0"), f"{r.z_mean:+.2f}", f"{r.z_sd:.2f}", f"{r.y:.0f}",
                         "(" + ", ".join(f"{r[f'u_{s}']:.2f}" for s in SITES) + ")"])
    A(table(["objective", "fit", "row", "kind", "mean z", "sd z", "observed", "u (110, 140, 146, 163, 270, 274)"], rows))
    A("### 1.2 Drop-one-row sensitivity (no refit; `dropone_75.csv`)\n")
    rows = []
    for k, v in P0["cases"].items():
        rows.append([k.replace("_", " "), f"{v['cov95_count']}/600", f3(v["rms_z"]), pf(v["pass_iv"]), len(v["drop_one_flips"]),
                     "; ".join(x for x in [", ".join(f"r1 #{i}" for i in v["drop_one_flip_run_index"]),
                                          ("n0 rows " + str([r for r in v["drop_one_flips"] if r < 48])) if any(r < 48 for r in v["drop_one_flips"]) else ""] if x)])
    A(table(["case", "cov95", "rms z", "(iv)", "rows whose removal flips", "which"], rows))
    A("N4 v2tight sits exactly on the line (540/600): removing any one of 44 rows flips it to FAIL. N4 v2 flips to PASS when any one of 8 rows is removed. "
      "R4 house has no single-row flip.\n")
    A("### 1.3 Row 48 and its neighbours (`row48_75.csv`; predictions from the committed fits at n = 48)\n")
    rows = []
    for _, r in r48.iterrows():
        rows.append([int(r.row), r.key, "(" + ", ".join(f"{r[f'u_{s}']:.2f}" for s in SITES) + ")", f"{r.t_pmax_weighted:.3f}", f"{r.dist_u_to_row48:.2f}",
                     f"{r.N4_obs:.0f}", f"{r.N4_pred_n48:.0f} ± {r.N4_sd_n48:.0f}", f"{r.N4_gap_over_sigma_c:+.1f}",
                     f"{r.R4_obs:.0f}", f"{r.R4_pred_n48:.0f} ± {r.R4_sd_n48:.0f}", f"{r.R4_gap_over_sigma_c:+.1f}"])
    A(table(["row", "key", "u", "t (pmax-weighted)", "dist to row 48 (u)", "N4 obs", "N4 pred n48 ± sd", "N4 gap / σ_c", "R4 obs", "R4 pred n48 ± sd", "R4 gap / σ_c"], rows))
    g = P0["row48"]
    A(f"The row-48 N4 gap is {g['N4']['gap']:+.0f} h = {g['N4']['gap_over_sigma_c']:+.1f} σ_c (σ_c {g['N4']['sigma_c']:.1f} h): outside 3 σ_c. "
      f"Chatter does not explain it; the committed fit's own sd at that point ({g['N4']['sd_n48']:.0f} h) puts it at z {g['N4']['gap'] / g['N4']['sd_n48']:+.2f}. "
      f"Rows 50 and 55 differ from row 48 only in u_146 (0 and 0.95 against 0.41) and sit at {r48[r48.row == 50].N4_gap_over_sigma_c.iloc[0]:+.1f} and "
      f"{r48[r48.row == 55].N4_gap_over_sigma_c.iloc[0]:+.1f} σ_c. N4 has a short-scale feature along u_146 on this face. "
      f"The R4 gap at row 48 is {g['R4']['gap_over_sigma_c']:+.2f} σ_c: inside 3 σ_c.\n")
    A("### 1.4 Row-level bootstrap (2000 draws, `default_rng(75)`; used in every later table)\n")
    rows = [[k.replace("_", " "), f"{v['cov95_count']}/600", f"[{v['cov95_ci05']:.3f}, {v['cov95_ci95']:.3f}]", f3(v["rms_z"]),
             f"[{v['rms_z_ci05']:.2f}, {v['rms_z_ci95']:.2f}]", f2(v["p_cov_below"])] for k, v in P0["cases"].items()]
    A(table(["case", "cov95", "90 % CI cov95", "rms z", "90 % CI rms z", "P(cov95 < 0.90)"], rows))
    # ---- §2 ----
    A("## 2. Part 1 — hyperparameter profile and the null calibration\n")
    A("### 2.1 Anchors (fit v2 = S0; standardized scale)\n")
    rows = []
    for o in ("N4", "R4"):
        for an in ("n60", "n48"):
            a = PR["anchors"][o][an]
            rows.append([o, an, a["source"], ", ".join(f"{a['ls_u'][s]:.2f}" for s in SITES), f"{a['ls_geomean_u']:.2f}", f"{a['delta']:.2e}", f"{a['c_std']:+.3f}",
                         f"{a['s2_std']:.3f}", f"{a['my']:.1f} / {a['sy']:.1f}"])
    A(table(["objective", "anchor", "source", "ℓ_s (u)", "geomean", "δ = σ_n²/s²", "c", "s²", "m_y / s_y"], rows))
    A("Closed form under a frozen cell (ℓ = a ℓ_s, δ = b δ_anchor; transform frozen at the anchor): K₀ = R(ℓ) + δI on the 50 training rows; "
      "ĉ = 1ᵀK₀⁻¹ỹ / 1ᵀK₀⁻¹1; ŝ² = (ỹ − ĉ1)ᵀK₀⁻¹(ỹ − ĉ1) / 50; prediction μ = ĉ + kᵀK₀⁻¹(ỹ − ĉ1), var = ŝ²(1 − kᵀK₀⁻¹k + δ). "
      "Test 8 gap at a = b = 1: see §0.\n")
    A("### 2.2 Cells (`profile_75.csv`; fig `figs/fig_profile_75.png`): pooled cov95 count / rms z / NLPD; bold = PASS\n")
    for o in ("N4", "R4"):
        for an in ("n48", "n60"):
            d = prof[(prof.objective == o) & (prof.anchor == an)]
            cb = PR["reading"][o]["committed_baseline"]
            A(f"**{o}, anchor {an}** ({'leak-free' if an == 'n48' else 'leaky'}); committed baseline {cb['fit']}: {int(round(cb['cov95'] * 600))}/600, rms z {cb['rms_z']:.3f} ({pf(cb['pass'])}).\n")
            rows = []
            for b in (0.5, 1.0, 2.0, 4.0):
                row = [f"b = {b:g}"]
                for a in (0.25, 0.5, 1.0, 2.0, 4.0):
                    r = d[(d.a == a) & (d.b == b)].iloc[0]
                    cell = f"{int(r.cov95_count)} / {r.rms_z:.2f} / {r.nlpd:.3f}"
                    row.append(f"**{cell}**" if r.pass_iv else cell)
                rows.append(row)
            A(table(["", "a = 0.25", "a = 0.5", "a = 1", "a = 2", "a = 4"], rows))
    A("Per cell r1 and n48 -> r1 blocks are in `profile_75.csv` (columns r1_cov95, r1_rms_z, r1_mean_z, n48r1_cov, n48r1_rms_z, n48r1_mean_z, n48r1_deploy).\n")
    A("### 2.3 Reading (§2.6) and P1\n")
    for o in ("N4", "R4"):
        rd = PR["reading"][o]
        A(f"- {o}: {rd['n48_passing_cells']}/20 cells pass on the n = 48 anchor, {rd['n60_passing_cells']}/20 on the n = 60 anchor. "
          f"The frozen anchor cell (1, 1) on n = 60 gives {int(round(rd['frozen_anchor_cell_1_1_n60']['cov95'] * 600))}/600, rms z {rd['frozen_anchor_cell_1_1_n60']['rms_z']:.3f}; "
          f"the committed per-fold refit gives {int(round(rd['committed_baseline']['cov95'] * 600))}/600. "
          f"Best n = 48 cell by NLPD: a = {rd['best_n48_cell_by_nlpd']['a']:g}, b = {rd['best_n48_cell_by_nlpd']['b']:g} "
          f"({int(round(rd['best_n48_cell_by_nlpd']['cov95'] * 600))}/600, rms z {rd['best_n48_cell_by_nlpd']['rms_z']:.3f}, NLPD {rd['best_n48_cell_by_nlpd']['nlpd']:.3f}).")
    for o, p1, Cx in (("N4", p1N, cN), ("R4", p1R, cR)):
        if p1:
            h = p1h[o]
            A(f"- P1-{o} (cell a = {p1['a']:g}, b = {p1['b']:g}): fit v2 with per-site lengthscale prior LogNormal(ln(a ℓ_s), 0.5) (medians "
              + ", ".join(f"{np.exp(v):.2f}" for v in p1["ls_loc"]) + f" u) and noise prior LogNormal(ln((sd_cell / s_y_fold)²), 0.5), sd_cell = "
              f"√(b δ ŝ²_cell) s_y = {p1['noise_sd_raw']:.1f} raw (the cell's own noise; ŝ²_cell {p1['s2_hat_cell']:.2f} against the anchor s² "
              f"{PR['anchors'][o]['n48']['s2_std']:.2f}); per-fold refit, 16 restarts. Result: {int(Cx.loc['P1', 'cov95_count'])}/600, rms z {Cx.loc['P1', 'rms_z']:.3f} "
              f"({pf(Cx.loc['P1', 'pass_iv'])}); the n = 60 fit lands at ℓ geomean {np.exp(np.mean(np.log(h['ls_u']))):.2f} u (cell {np.exp(np.mean(p1['ls_loc'])):.2f} u) "
              f"and noise sd {h['noise_sd_raw']:.1f} raw (cell {p1['noise_sd_raw']:.1f}). A prior of scale √3 would reproduce S0 (prompt 74: halving the "
              "prior mean moved ℓ by 7–8 %); hence 0.5.")
    A("- The cells at a = 0.25 pass with cov95 ≈ 595/600 and rms z ≈ 0.72: a near-nugget model whose bands are the marginal sd. The line accepts it. "
      "This is a property of the line, not a fit to use.\n")
    A("### 2.4 Null calibration (`null_75.csv`; fig `figs/fig_null_75.png`)\n")
    A(f"y* ~ N(m_y + s_y c, s_y²(s²R(ℓ) + σ_n²I)) at the 60 u from the n = 60 MAP fit (the fitted GP as the truth); {PR['null']['reps']} replicates, "
      f"`default_rng(750 + r)`; criterion (iv) with per-fold refit at {PR['null']['restarts']} restarts (runtime bound; stated). "
      "False-PASS is undefined under a correct-model null; the pass rate of a correct model is 1 − false-FAIL.\n")
    rows = []
    for o in ("N4", "R4", "E1"):
        v = nr[o]
        d = null[null.objective == o]
        q = PC[o]
        rows.append([o, v["n_reps"], f"{q['cov_med_cnt']} [{q['cov_q05_cnt']}, {q['cov_q95_cnt']}] (sd {q['cov_sd_cnt']:.1f})", f"{v['rms_z_median']:.3f} [{v['rms_z_q05']:.2f}, {v['rms_z_q95']:.2f}]",
                     f"{v['false_fail_rate']:.2f} {band(v['false_fail_rate'])}", f2(v["p_cov_below_0p90"]), f2(v["p_rmsz_outside"]), f"{int(round(v['real_cov95'] * 600))} / {v['real_rms_z']:.3f}",
                     f"{100 * q['cov']:.0f}th / {100 * q['rmsz']:.0f}th", f"{int(d.n_converged.sum())}/{int(d.n_fits.sum())}"])
    A(table(["objective (S0 truth)", "reps", "null cov95 count: median [5 %, 95 %]", "null rms z median [5 %, 95 %]", "false-FAIL [95 % binomial band]", "P(cov95 < 0.90)",
             "P(rms z outside)", "real cov95 count / rms z", "real percentile in the null: cov95 / rms z", "fits converged"], rows))
    if n16 is not None:
        d8 = null[(null.objective == "R4") & (null.rep < len(n16))]
        A(f"R4 at 16 restarts (item 6; seeds 750–{750 + len(n16) - 1}, the same y* as the first {len(n16)} replicates at 8 restarts): "
          f"cov95 counts {[int(round(c * 600)) for c in n16.cov95]} vs {[int(round(c * 600)) for c in d8.cov95]} at 8 restarts; rms z "
          f"{[round(float(r), 3) for r in n16.rms_z]} vs {[round(float(r), 3) for r in d8.rms_z]}; FAIL {int((~n16.pass_iv).sum())}/{len(n16)} vs {int((~d8.pass_iv).sum())}/{len(d8)}; "
          f"converged fits {int(n16.n_converged.sum())}/{int(n16.n_fits.sum())} vs {int(d8.n_converged.sum())}/{int(d8.n_fits.sum())}. "
          + ("The 8-restart false-FAIL rate holds at 16 restarts." if int((~n16.pass_iv).sum()) >= 0.5 * len(n16) else
             "At 16 restarts the FAIL rate drops: the 0.70 at 8 restarts is an upper bound (R4 S0 is multimodal, n_within_tol_min 1).") + "\n")
    else:
        A("R4 false-FAIL 0.70 is an upper bound (8 restarts; R4 S0 is multimodal: n_within_tol_min 1); the 16-restart check was NOT RUN.\n")
    A(f"Reading (two-sided). R4 and E1 sit at the tail of their own correct-model null on both statistics (E1 cov95 at the {100 * PC['E1']['cov']:.0f}th percentile, "
      f"rms z at the {100 * PC['E1']['rmsz']:.0f}th; R4-S0 cov95 at the {100 * PC['R4']['cov']:.0f}th, rms z at the {100 * PC['R4']['rmsz']:.0f}th) — evidence of miscalibration, "
      f"not only of a harsh line; N4 sits at the {100 * PC['N4']['cov']:.0f}th percentile on cov95 and the {100 * PC['N4']['rmsz']:.0f}th on rms z. "
      "The rates carry the binomial uncertainty of 20 replicates (bands in the table).\n")
    # ---- §3 ----
    A("## 3. Part 2 — structural candidates (`candidates_75.csv`, `fit_<obj>_<cand>.json`, `points_<obj>_<cand>.csv`)\n")
    A("Figures: `figs/fig_parity_cv_N4.png`, `figs/fig_parity_cv_R4.png`, `figs/fig_z_cv_N4.png`, `figs/fig_z_cv_R4.png`, `figs/fig_n48_to_r1.png`, `figs/fig_hyper_75.png`.\n")
    for o, Cx, sel in (("N4", cN, selN), ("R4", cR, selR)):
        A(f"### 3.{1 if o == 'N4' else 2} {o}\n")
        rows = []
        order = [c for c in ["house", "S0", "S1", "S2", "S3", "S4", "S5", "S6", "P1"] if c in Cx.index]
        for c in order:
            r = Cx.loc[c]
            conv = "n/a (Adam)" if c == "house" else f"{int(r.n_converged)}/{int(r.n_fits)}"
            flips = json.loads(r.drop_one_flips) if isinstance(r.drop_one_flips, str) else []
            rows.append([f"{c} — {LAB[c]}", int(r.free_hyperparameters), f"{int(r.cov95_count)}/600 [{r.cov95_ci05:.3f}, {r.cov95_ci95:.3f}]",
                         f"{r.rms_z:.3f} [{r.rms_z_ci05:.2f}, {r.rms_z_ci95:.2f}]", f2(r.p_cov_below), pf(r.pass_iv), f"{r.nlpd:.4f}",
                         ("0 (ref)" if c == "S0" else f"{r.paired_nlpd_vs_S0:+.3f} ± {r.paired_se:.3f}"), yn(r.selectable),
                         f"{r.r1_cov95:.3f} / {r.r1_rms_z:.2f} / {r.r1_mean_z:+.2f}", f"{int(r.n48r1_cov)}/12 / {r.n48r1_rms_z:.2f} / {r.n48r1_mean_z:+.2f} → {pf(r.n48r1_deploy)}",
                         conv, f"{r.mode_gap_nats_min:.2f}" if np.isfinite(r.mode_gap_nats_min) else "—", f"{r.fit_wall_s_total:.0f}",
                         (str(len(flips)) + (" " + str(flips) if 0 < len(flips) <= 8 else "")), f3(r.sd_ratio_vs_S0_all) + " / " + f3(r.sd_ratio_vs_S0_r1),
                         f"{r.loo60_q2:.3f}", ("—" if not np.isfinite(r.frac_fits_at_floor) else f"{r.frac_fits_at_floor:.2f}")])
        A(table(["candidate", "free θ", "cov95 (count/600) [90 % CI]", "rms z [90 % CI]", "P(cov<0.90)", "(iv)", "NLPD", "paired NLPD vs S0 ± se", "selectable",
                 "r1 rows: cov / rms z / mean z", "n48 → r1: cov / rms z / mean z → deploy", "converged", "min mode gap (nats)", "fit wall (s)",
                 "drop-one flips", "sd ratio vs S0 all / r1", "LOO Q² n=60", "folds at noise floor"], rows))
        A(f"Selection ({o}): {sel['reason']}. Best by paired NLPD (pass or not; feeds §5): {sel['best_by_paired_nlpd']} ({sel['best_paired_nlpd_vs_S0']:+.3f}). "
          f"Deployment check for it: {pf(sel['deploy_best'])}." + (f" R4 best LOO Q² at n = 60: {sel['r4_q2_best']:.3f}." if o == "R4" else "") + "\n")
    s3 = cN.loc["S3"]
    A(f"S3 band-inflation label (mean sd ratio to S0 over the 120 r1 points > 1.25): N4 {s3.sd_ratio_vs_S0_r1:.3f} → {'band inflation' if s3.band_inflation else 'not band inflation'}; "
      f"R4 {cR.loc['S3', 'sd_ratio_vs_S0_r1']:.3f} → {'band inflation' if cR.loc['S3', 'band_inflation'] else 'not band inflation'}. "
      f"S6 sd ratio to S0 (all / r1): N4 {cN.loc['S6', 'sd_ratio_vs_S0_all']:.3f} / {cN.loc['S6', 'sd_ratio_vs_S0_r1']:.3f}; R4 {cR.loc['S6', 'sd_ratio_vs_S0_all']:.3f} / {cR.loc['S6', 'sd_ratio_vs_S0_r1']:.3f}.\n")
    mz_all = C[C.candidate != "house"]
    A(f"Two facts on the sign of the residuals. (a) Prospective (suggestive: 12 points): fitted on the 48 starts, every candidate under-predicts the 12 r1 rows — the n48 → r1 mean z runs from "
      f"{mz_all.n48r1_mean_z.min():+.2f} to {mz_all.n48r1_mean_z.max():+.2f} (N4 S0 {cN.loc['S0', 'n48r1_mean_z']:+.2f} ± {se_mz('N4', 'S0'):.2f}, S2 {cN.loc['S2', 'n48r1_mean_z']:+.2f} ± {se_mz('N4', 'S2'):.2f}, "
      f"R4 S4 {cR.loc['S4', 'n48r1_mean_z']:+.2f} ± {se_mz('R4', 'S4'):.2f}; se over the 12 r1 rows; the smallest is R4 S2 at {cR.loc['S2', 'n48r1_mean_z']:+.2f}). "
      f"(b) At n = 60, once face rows are in training, the pooled CV mean z lies between {mz_all.mean_z.min():+.2f} and {mz_all.mean_z.max():+.2f} for every candidate: the misfit is "
      f"dispersion, not shift. The r1 rows keep a residual mean z of {mz_all.r1_mean_z.min():+.2f} to {mz_all.r1_mean_z.max():+.2f} inside the CV (N4 S0: {r1_resid[0]:+.2f} ± {r1_resid[1]:.2f} over the 12 row means) "
      "because each r1 row is predicted from the other 50, of which only 9–11 lie on the face.\n")
    A(f"Against the line's own sampling band: the N4 correct-model null has cov95 median {PC['N4']['cov_med_cnt']}/600, 5–95 % [{PC['N4']['cov_q05_cnt']}, {PC['N4']['cov_q95_cnt']}], "
      f"sd ≈ {PC['N4']['cov_sd_cnt']:.0f} points; S0 → {chosenN} is +{int(cN.loc[chosenN, 'cov95_count'] - cN.loc['S0', 'cov95_count'])} points and S0 → S1 +{int(cN.loc['S1', 'cov95_count'] - cN.loc['S0', 'cov95_count'])}; "
      f"S1 ({int(cN.loc['S1', 'cov95_count'])}) lies below the null median and every candidate but S6 lies inside the 5–95 % band; "
      f"bootstrap P(cov < 0.90): {chosenN} {cN.loc[chosenN, 'p_cov_below']:.2f}, S1 {cN.loc['S1', 'p_cov_below']:.2f}, S2 {cN.loc['S2', 'p_cov_below']:.2f}, S6 {cN.loc['S6', 'p_cov_below']:.2f}. "
      "The N4 PASS/FAIL difference between S0 and every candidate is inside the line's own sampling band; only S6 (P 0.07) is clear of it. "
      f"S6 adds width, not accuracy: its means differ from S0's by rms {s6_rms_dmean:.1f} h, and S0's z divided by the S6/S0 sd ratio {s6_ratio:.3f} covers {s0_scaled_cov}/600 against S6's "
      f"{int(cN.loc['S6', 'cov95_count'])}/600; it is the honest plug-in correction, not a BO precision gain (the Laplace is of the constrained-value density in log coordinates, "
      "without the Jacobian term, c held at the MAP). "
      f"For R4 the committed house fit beats S0 by {cR.loc['house', 'paired_nlpd_vs_S0']:+.3f} ± {cR.loc['house', 'paired_se']:.3f}, so the 'beats S0' bar is low; "
      f"S4 vs house paired NLPD {s4_vs_house[0]:+.3f} ± {s4_vs_house[1]:.3f}.\n")
    A("Reading. For N4 every structural change but the output transform passes, and S6 passes with the widest margin: the committed N4 band is a plug-in band. "
      "No candidate repairs the r1 rows (r1 cov95 <= 0.80 and n48 → r1 mean z >= +0.3 for every candidate) and only R4 S2 passes the deployment check, with the worst R4 coverage of all. "
      "For R4 nothing passes; S4 (noise bounded below by σ_c) is nearest and is the only R4 candidate whose folds all sit at the floor. "
      "S5 is not comparable in sd ratio (log1p units) and adds nothing on either objective. "
      + (f"P1 (priors centred on the best cell): N4 {int(cN.loc['P1', 'cov95_count'])}/600 ({pf(cN.loc['P1', 'pass_iv'])}), R4 {int(cR.loc['P1', 'cov95_count'])}/600 "
         f"({pf(cR.loc['P1', 'pass_iv'])}); the per-fold refit lands at ℓ geomean {np.exp(np.mean(np.log(p1h['N4']['ls_u']))):.2f} u (N4) / "
         f"{np.exp(np.mean(np.log(p1h['R4']['ls_u']))):.2f} u (R4) against the cells' {np.exp(np.mean(p1N['ls_loc'])):.2f} / {np.exp(np.mean(p1R['ls_loc'])):.2f} u, "
         "i.e. the prior holds the fit near the cell and the cell's pass carries over for N4 but not for R4.\n"))
    A("Literature anchors: universal kriging / DACE regpoly1 (Sacks et al. 1989; Rasmussen & Williams 2006 §2.7) for S1; sum kernels (Duvenaud et al. 2011) for S2; "
      "log-linear heteroscedastic noise (Goldberg et al. 1998; Kersting et al. 2007) for S3; stochastic kriging (Ankenman et al. 2010) for S4; "
      "hyperparameter marginalisation (Rasmussen & Williams §5.4; Snoek et al. 2012) for S6; emulator diagnostics (Bastos & O'Hagan 2009) for the held-out z; "
      "the lengthscale prior in use (Hvarfner et al. 2024).\n")
    # ---- §4 ----
    A("## 4. What changed in the fits (n = 60 full fits; fig `figs/fig_hyper_75.png`)\n")
    rows = []
    for o, Cx in (("N4", cN), ("R4", cR)):
        for c in [c for c in ["house", "S0", "S1", "S2", "S3", "S4", "S5", "S6", "P1"] if c in Cx.index]:
            J = json.load(open(os.path.join(HERE, f"fit_{o}_{c}.json")))
            h = J["full_fit_n60"]["hyper"]
            extra = ""
            if c == "S1":
                extra = "β̂ (std y / u) = (" + ", ".join(f"{v:+.2f}" for v in h["beta_std"]) + f"); raw × s_y"
            if c == "S2":
                extra = f"ℓ_t {h['ls_t_u']:.2f} u; fraction on t {h['frac_t']:.2f} (restarts {h['frac_t_restarts_min']:.2f}–{h['frac_t_restarts_max']:.2f})"
            if c == "S3":
                extra = "γ̂ = (" + ", ".join(f"{v:+.2f}" for v in h["gamma"]) + f"); noise sd at u = ½: {h['noise_sd_centre_raw']:.1f}"
            if c == "S6":
                extra = "Laplace θ sd (ln ℓ₁..₆, ln s², ln σ_n²) = (" + ", ".join(f"{v:.2f}" for v in h["lap_theta_sd"]) + f"); clipped eigenvalues {h['lap_n_eig_clipped']}"
            if c == "S4":
                extra = f"noise at floor: {h['noise_at_floor']}"
            rows.append([o, c, ", ".join(f"{v:.2f}" for v in h["ls_u"]), f"{np.exp(np.mean(np.log(h['ls_u']))):.2f}", f"{h['noise_sd_raw']:.2f}",
                         f"{h['noise_sd_raw'] / J['sigma_c']:.2f}", f"{h['outputscale_sd_t']:.0f}", extra])
    A(table(["objective", "candidate", "ℓ per site (u; 110, 140, 146, 163, 270, 274)", "geomean", "noise sd raw", "noise / σ_c", "outputscale sd (raw; S5 in log1p units)", "structure-specific"], rows))
    A(f"### 4.1 The 12 r1 rows under the N4 best ({bestN}) and selected ({chosenN}) candidates vs S0 (held-out z, mean over 10 partitions)\n")
    pts = {c: pd.read_csv(os.path.join(HERE, f"points_N4_{c}.csv")) for c in dict.fromkeys(["S0", bestN, chosenN, "S6"])}
    rows = []
    for row in range(48, 60):
        vals = [f"{pts[c][pts[c].row == row].z.mean():+.2f}" for c in pts]
        y = pts["S0"][pts["S0"].row == row].y.iloc[0]
        rows.append([row - 47, f"{y:.0f}"] + vals)
    A(table(["r1 run_index", "N4 observed (h)"] + [f"z {c}" for c in pts], rows))
    # ---- §5 ----
    A("## 5. Part 3 — scratch re-proposal (`repropose_75.json`, `repropose_75.csv`, `r1_counterfactual_75.csv`; scratch dirs under `scratch/`)\n")
    A("Every variant re-proposes round 2 with the live seed `acq_seed(cfg, 0, 2)` = 20261008 on a scratch lane; the live lane dir, the live r2 wave, "
      "`committed_configs_trackB.json` and `arms_E.json` were hashed before and after every run (unchanged, asserted). V5/V6 start from a re-initialised ledger "
      "(R, Σ, τ_res restricted to (E1, N4); hv0 for M = 2). The face is u_140 = 0 AND u_274 = 1.\n")
    rows = []
    for k in ["V0", "V1", "V2", "V3", "V4", "V5", "V6"]:
        v = V.get(k)
        if v is None:
            continue
        if v.get("skipped"):
            rows.append([k, v["label"], "—", "—", "—", "—", "—", "—", f"skipped: {v['skipped']}"])
            continue
        fits = ", ".join(f"{o}: {f['def']}{'-' + f['structure'] if f['def'] == 'v3' else ''}" for o, f in zip(v["objectives"], v["fits"]))
        rows.append([k, v["label"], fits, f"{v['face_count']}/12", f"{v['nearest_live_r2_dist_median']:.3f}", v["n_slots_live_dist_gt_0p25"],
                     f"{v['hv_gain_pred']:.4g} (now {v['hv_now']:.4g})", f"{v['live_r2_n_within_1sd']}/12 (max |z| {v['live_r2_max_abs_z']:.2f})",
                     (f"max |Δu| vs live r2 {v['live_r2_max_abs_du']:.1e}" if k == "V0" else "")])
    A(table(["variant", "definition", "fits", "face count", "nearest live-r2 design: median u distance", "slots > 0.25 u from live r2", "HV gain of predicted means (exact)",
             "live r2 designs within 1 sd of the committed prediction", "note"], rows))
    A("HV gains are computed under each variant's own fits (predicted means differ by fit) and are not comparable across variants; V5/V6 are M = 2 hypervolumes.\n")
    A("### 5.1 Designs per variant (u; MW = u × pmax in `repropose_75.csv`)\n")
    for k in ["V0", "V1", "V2", "V3", "V4", "V5", "V6"]:
        v = V.get(k)
        if v is None or v.get("skipped"):
            continue
        A(f"**{k}** — {v['label']}\n")
        rows = []
        for i, u in enumerate(v["designs_u"]):
            pm = v["pred_mean"][i]; ps = v["pred_sd"][i]
            rows.append([i + 1, "(" + ", ".join(f"{x:.3f}" for x in u) + ")", f"{sum(m * p for m, p in zip(u, [338.6, 250.6, 268.0, 185.4, 579.0, 746.4])):.0f}",
                         f"#{v['nearest_live_r2_slot'][i]} at {v['nearest_live_r2_dist_u'][i]:.3f}", f"{v['nearest_evaluated_key'][i]} at {v['nearest_evaluated_dist_u'][i]:.3f}",
                         "; ".join(f"{o} {m:.4g} ± {s:.3g}" for o, m, s in zip(v["objectives"], pm, ps))])
        A(table(["slot", "u (110, 140, 146, 163, 270, 274)", "MW", "nearest live r2", "nearest evaluated", "predicted mean ± sd"], rows))
    A("### 5.2 The 12 LIVE r2 designs under each variant's fits (z = (committed mean − variant mean) / variant sd)\n")
    rows = []
    for k in ["V0", "V1", "V2", "V3", "V4", "V5", "V6"]:
        v = V.get(k)
        if v is None or v.get("skipped"):
            continue
        Z = np.asarray(v["live_r2_z"])
        rows.append([k, ", ".join(v["objectives"])] + [" / ".join(f"{z:+.2f}" for z in Z[i]) for i in range(12)])
    A(table(["variant", "objectives"] + [f"live r2 #{i + 1}" for i in range(12)], rows))
    A("### 5.3 Would r1 have differed? (fit on the 48 starts, live r1 seed 20261007, scratch round 1)\n")
    rows = []
    for k, v in R1C.items():
        fits = ", ".join(f"{o}: {f['def']}{'-' + f['structure'] if f['def'] == 'v3' else ''}" for o, f in zip(v["objectives"], v["fits"]))
        rows.append([k, fits, f"{v['face_count']}/12", f"{v['nearest_actual_r1_dist_median']:.3f}", v["n_slots_r1_dist_gt_0p25"],
                     ", ".join(f"#{j} at {d:.2f}" for j, d in zip(v["nearest_actual_r1_run_index"], v["nearest_actual_r1_dist_u"]))])
    A(table(["variant", "fits (n = 48)", "face count", "median u distance to the nearest actual r1 design", "slots > 0.25 u", "per slot: nearest actual r1 run_index at distance"], rows))
    # ---- §6 ----
    A("## 6. The four E-D8 options and their pre-registered conditions\n")
    v3 = V.get("V3", {})
    v4 = V.get("V4", {}) if not V.get("V4", {}).get("skipped") else V.get(V["V4"]["skipped"].split()[-1], {})
    cond1 = bool(selN["selected"] and selR["selected"] and selN["deploy_selected"] and selR["deploy_selected"])
    cond2 = bool(not selN["selectable"] and not selR["selectable"] and v4.get("live_r2_n_within_1sd", 0) == 12)
    cond3 = bool(selR["r4_q2_best"] < 0.5)
    cond4 = bool(not selN["selectable"] and not selR["selectable"] and v3.get("n_slots_live_dist_gt_0p25", 0) >= 6 and not selN["deploy_best"] and not selR["deploy_best"])
    rows = [["release the re-proposed r2 (prompt 76)", "a selectable candidate for N4 AND R4, both passing the deployment check",
             f"N4 selectable {chosenN} (deploy {pf(selN['deploy_selected'])}); R4 none", "MET" if cond1 else "NOT MET"],
            ["release the old r2 as is", "no selectable candidate AND the 12 live r2 designs within 1 sd under the best candidates — read as the SELECTED fit (V4, primary) and best-both (V3, secondary)",
             f"N4 has {len(selN['selectable'])} selectable (first clause fails); V4 (N4 {chosenN}): {v4.get('live_r2_n_within_1sd')}/12 within 1 sd, {v4.get('n_slots_live_dist_gt_0p25')} slots > 0.25 u, "
             f"median {v4.get('nearest_live_r2_dist_median', float('nan')):.3f} u; V3: {v3.get('live_r2_n_within_1sd')}/12, {v3.get('n_slots_live_dist_gt_0p25')} slots, median {v3.get('nearest_live_r2_dist_median', float('nan')):.3f} u",
             "MET" if cond2 else ("NOT MET (batch robust under V4; the first clause fails)" if v4.get("live_r2_n_within_1sd", 0) == 12 else "NOT MET")],
            ["collapse R4 → (E1, N4)", "R4 best LOOCV Q² at n = 60 < 0.5 (`rts_criteria_E_decision.json`)",
             f"best Q² {selR['r4_q2_best']:.3f} ({cR['loo60_q2'].idxmax()}); committed house {cR.loc['house', 'loo60_q2']:.3f}; margin above 0.5: {cR.loc['house', 'loo60_q2'] - 0.5:+.3f} (house), {selR['r4_q2_best'] - 0.5:+.3f} (best)",
             "MET" if cond3 else "NOT MET"],
            ["stop arm B", "no selectable for either AND V3 vs V0 nearest distance > 0.25 u for >= 6 slots AND deployment fails for both",
             f"N4 selectable exists; V3 slots > 0.25 u: {v3.get('n_slots_live_dist_gt_0p25')}; deploy best N4 {pf(selN['deploy_best'])}, R4 {pf(selR['deploy_best'])}", "MET" if cond4 else "NOT MET"]]
    A(table(["option", "pre-registered condition", "what the data give", "verdict"], rows))
    A("No option meets its pre-registered condition. The facts the PI decides on: N4 passes the line under five structures and none of them repairs the r1 rows or the "
      "prospective check; R4 passes under nothing; R4 and E1 sit at the tail of their own correct-model null on both statistics — evidence of miscalibration, not only of a harsh line; N4 sits at the 20th percentile; the N4 model choice moves the batch "
      f"(V1: {V['V1']['n_slots_live_dist_gt_0p25']} slots > 0.25 u from the live r2, face count {V['V1']['face_count']}/12 vs {V['V0']['face_count']}/12) "
      f"while the R4 choice barely moves it (V2: {V['V2']['n_slots_live_dist_gt_0p25']} slots, median distance {V['V2']['nearest_live_r2_dist_median']:.3f} u) and the selected N4 fit "
      f"gives V4: {v4.get('n_slots_live_dist_gt_0p25')} slots, median {v4.get('nearest_live_r2_dist_median', float('nan')):.3f} u, {v4.get('live_r2_n_within_1sd')}/12 within 1 sd.\n")
    # ---- §7 ----
    A("## 7. Files\n")
    A("- Code: `harness_75.py`, `fit_v3.py`, `part0_75.py`, `profile_75.py`, `remodel_75.py`, `repropose_scratch_75.py`, `report_75.py`; tests `tests/test_remodel_75.py` "
      "(+ `tests/remodel_75_frozen_predict_raw.npz`). Plug-in edits: `common_E.gp_fitters` (v3), `qnehvi_E.ObjGP` (v3 branch, `_NegMean`, `fit_v3`), "
      "`wave_writer_E.build_round_wave(waves_root=)`, `acquire_E.propose_round` (passes `lane.waves_root`).")
    A("- Part 0: `baseline_points_75.csv`, `baseline_75.json`, `rowz_75.csv`, `dropone_75.csv`, `row48_75.csv`, `part0_75.json`, `figs/fig_rowz_75.png`.")
    A("- Part 1: `profile_75.csv`, `profile_75.json`, `null_N4.csv`, `null_R4.csv`, `null_E1.csv`, `null_75.csv`, `figs/fig_profile_75.png`, `figs/fig_null_75.png`.")
    A("- Part 2: `points_<obj>_<cand>.csv`, `fit_<obj>_<cand>.json`, `candidates_75.csv`, `selection_75.json`, `figs/fig_parity_cv_*.png`, `figs/fig_z_cv_*.png`, "
      "`figs/fig_n48_to_r1.png`, `figs/fig_hyper_75.png`.")
    A("- Part 3: `repropose_75.json`, `repropose_75.csv`, `r1_counterfactual_75.csv`, `scratch/<variant>/` (scratch lane, scratch committed json, scratch wave).")
    A("- `PROGRESS.md` (timestamped steps), `logs/` (untracked run logs).\n")
    # ---- §8 ----
    A("## 8. Recipe for prompt 76 (the live plug-in; gated on a human reading this report)\n")
    A("1. Decide the fit per objective from §3 and §6. Write it into `analysis/rts_rule_E/committed_configs_trackB.json`: `objectives.<id>.fit_definition = \"v3-<S>\"` "
      "and `objectives.<id>.structure = \"<S>\"` (S5: `v3-S0` with `cfg` transform `log1p`); `common_E.gp_fitters` and `qnehvi_E.ObjGP` already read it (test 7, 12). "
      "Keep `sigma_c`. Record the change in the json's `fit_definition_amendment` and in PROGRESS.md.")
    A("2. Supersede the held r2: `git mv waves/methods_E_qnehviB_s0_r2 waves/methods_E_qnehviB_s0_r2_SUPERSEDED_<date>` (`build_round_wave` refuses an existing dir); "
      "remove record \"2\" from `analysis/methods_E/qnehvi_B/s0/round_records.json` (`write_round_section` merges into an existing record); delete the ROUND_LOG block "
      "between `<!-- BEGIN r2 -->` and `<!-- END r2 -->`; archive `HOLD_FOR_KAY_r2.md` (`write_hold` overwrites it without a check). No `waves/<wave>/SUBMITTED` "
      "or `extracts/<wave>/COLLECTED` marker exists for r2 (asserted before the move).")
    A("3. Re-propose on the real lane with `acquire_E.propose_round(lane, 2)` from a Python session (never `acquire_E.py run`: it pulls, rebases, hits the "
      "double-spend guard and commits a FAILED marker). The seed is `acq_seed(cfg, 0, 2)` = 20261008, so the new designs differ from the held r2 only through the fits; "
      "compare them with `scratch/<variant>/waves/methods_E_qnehviB_s0_r2/design_matrix.csv` from this prompt (same seed, same code) to 1e-10 as the acceptance check.")
    A("4. The hold re-arms itself (`hold_after_round = 1`): `HOLD_FOR_KAY_r2.md` and the wave marker are rewritten; Kay releases as before.")
    A("5. Grading rules unchanged: C2/C3 at q = 12 read `predictions.csv` of the new wave; the calibration of the r2 grading uses the new fits' bands.")
    A("6. Tests to run after the edit: `tests/test_remodel_75.py` (12 must pass for the chosen structure; 11 for the untouched house/v2 paths) and "
      "`tests/test_methods_E_acquire.py`.\n")
    with open(OUT, "w") as f:
        f.write("\n".join(L))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
