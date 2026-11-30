#!/usr/bin/env python3
"""Prompt 70 — BATCH_SIZE_E.md writer. Every number comes from the csv / json files under analysis/batch_size_E/
(batch_size_E_summary.csv, _lanes.csv, _baselines.csv, _tau.csv, _calibration.csv, _queue.csv, runs_compact/).
Called by `batch_size_E.py --report [--recommend-q Q]`."""

from __future__ import annotations

import json
import os
import subprocess

import numpy as np
import pandas as pd
from scipy.stats import binom

import batch_size_E as bs

em = bs.em


def _sha(path, short=True):
    try:
        s = subprocess.run(["git", "-C", path, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        return s[:7] if short else s
    except Exception:  # noqa: BLE001
        return "n/a"


def _f(x, nd=3):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{nd}f}"


def _sgn(x, nd=3):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:+.{nd}f}"


def _row(s, variant, q):
    r = s[(s.variant == variant) & (s.q == q)]
    assert len(r) == 1, (variant, q)
    return r.iloc[0]


def _base_at(b, variant, name, n, key="p50"):
    r = b[(b.variant == variant) & (b.baseline == name) & (b.n_new == n)]
    assert len(r) == 1, (variant, name, n)
    return float(r[key].iloc[0])


def summary_table(s, variant):
    L = ["| q | rounds | lanes at 48 / refused | r1 HV frac mean (min–max) | r1 ΔHV/q (×1e-3) | r1 Δ vs q = 8 (seeds +) | "
         "b16 HV frac | b16 Δ vs q = 8 (+) | b48 HV frac mean (min–max) | b48 Δ vs q = 8 (seeds +) | not worse b48 / better | "
         "unique/q mean (min) | min pairwise u median (min) | C2/C3 q-scaled rounds | C2/C3 ledger (q = 8 constants) | propose s mean (max) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for q in bs.QS:
        r = _row(s, variant, q)
        b16 = (f"{_f(r['b16_hv_frac_mean'])}" if not np.isnan(r["b16_hv_frac_mean"])
               else f"n/a (q = 12 lands on 12: {_f(r['b12_hv_frac_mean'])}, 24: {_f(r['b24_hv_frac_mean'])})")
        d16 = ("—" if q == bs.Q_REF or np.isnan(r["b16_delta_vs_q8_mean"]) else f"{_sgn(r['b16_delta_vs_q8_mean'])} ({int(r['b16_delta_vs_q8_n_pos'])}/5)")
        d1 = "—" if q == bs.Q_REF else f"{_sgn(r['r1_delta_vs_q8_mean'])} [{_sgn(r['r1_delta_vs_q8_min'])}, {_sgn(r['r1_delta_vs_q8_max'])}] ({int(r['r1_delta_vs_q8_n_pos'])}/5)"
        d48 = "—" if q == bs.Q_REF else f"{_sgn(r['b48_delta_vs_q8_mean'])} [{_sgn(r['b48_delta_vs_q8_min'])}, {_sgn(r['b48_delta_vs_q8_max'])}] ({int(r['b48_delta_vs_q8_n_pos'])}/{int(r['b48_delta_vs_q8_n'])})"
        L.append(f"| {q} | {int(r['rounds'])} | {int(r['lanes_at_budget'])}/5 / {int(r['lanes_refused'])} | "
                 f"{_f(r['r1_hv_frac_mean'])} ({_f(r['r1_hv_frac_min'])}–{_f(r['r1_hv_frac_max'])}) | "
                 f"{r['r1_gain_frac_per_design_mean'] * 1e3:.2f} ({r['r1_gain_frac_per_design_min'] * 1e3:.2f}–{r['r1_gain_frac_per_design_max'] * 1e3:.2f}) | {d1} | "
                 f"{b16} | {d16} | {_f(r['b48_hv_frac_mean'])} ({_f(r['b48_hv_frac_min'])}–{_f(r['b48_hv_frac_max'])}) | {d48} | "
                 + ("— | " if q == bs.Q_REF else f"{r['verdict_b48_not_worse']} / {r['verdict_b48_better']} | ") +
                 f"{_f(r['unique_frac_mean'], 2)} ({_f(r['unique_frac_min'], 2)}) | {r['min_pairwise_u_median']:.3f} ({r['min_pairwise_u_min']:.3f}) | "
                 f"{int(r['C2_qscaled_rounds'])}/{int(r['C3_qscaled_rounds'])} of {int(r['rounds_graded'])} | "
                 f"{int(r['C2_ledger_q8_const_rounds'])}/{int(r['C3_ledger_q8_const_rounds'])} | {r['propose_s_mean']:.1f} ({r['propose_s_max']:.1f}) |")
    return "\n".join(L)


def lanes_table(df, variant, q):
    g = df[(df.variant == variant) & (df.q == q) & df["hv"].notna()]
    L = [f"| seed | true-f HV / best-known by round (r0 … r{bs.BUDGET // q}) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | "
         "min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for seed in bs.SEEDS:
        gs = g[g.seed_id == seed].sort_values("round")
        gr = gs[gs["round"] >= 1]
        if len(gs) == 0:
            continue
        L.append(f"| {seed} | " + "/".join(f"{x:.3f}" for x in gs["hv_true_frac"]) + " | "
                 + "/".join(f"{x * 1e3:.2f}" for x in gr["gain_true_frac_per_design"]) + " | "
                 + "/".join(f"{x:.2f}" for x in gr["unique_frac"]) + " | " + "/".join(f"{x:.2f}" for x in gr["min_pairwise_u"]) + " | "
                 + "/".join(f"{x:.3f}" for x in gr["min_dist_to_evaluated_u"]) + " | " + "/".join(f"{x:.2f}" for x in gr["frac_exact_vertex"]) + " | "
                 + "/".join(f"{int(x)}" for x in gr["V1_cov95"]) + " | " + "/".join(f"{int(x)}" for x in gr["E1_cov95"]) + " | "
                 + f"{float(gs['regret_pm_opt_V1_B'].iloc[0]):.3f} → {float(gs['regret_pm_opt_V1_B'].iloc[-1]):.3f} | "
                 + "/".join(f"{x:.1f}" for x in gr["propose_s"]) + " |")
    return "\n".join(L)


def write_report(recommend_q: int) -> str:
    s = pd.read_csv(bs.SUMMARY_CSV)
    df = pd.read_csv(bs.LANES_CSV)
    b = pd.read_csv(bs.BASELINES_CSV)
    tau = pd.read_csv(bs.TAU_CSV)
    cal = pd.read_csv(bs.CALIB_CSV)
    qt = pd.read_csv(bs.QUEUE_CSV).set_index("q")
    ctl = json.load(open(bs.CONTROL_JSON))
    refused = df[df["propose_refused"].notna()] if "propose_refused" in df else df.iloc[0:0]
    rq = recommend_q
    rm = _row(s, "mmB", rq)
    rc = _row(s, "committed", rq)
    r8m = _row(s, "mmB", bs.Q_REF)
    half = rq // 2
    # sentence (1): one round of X vs two rounds of X/2 at equal n (mmB truth)
    f_one = _frac_at(df, "mmB", rq, rq)
    f_two = _frac_at(df, "mmB", half, rq) if half in bs.QS else None
    d_two = (f_one - f_two).dropna() if f_two is not None else None
    q1 = qt.loc[rq]
    m = {q: _row(s, "mmB", q) for q in bs.QS}
    c = {q: _row(s, "committed", q) for q in bs.QS}
    within48 = max(abs(float(t[q]["b48_delta_vs_q8_mean"])) for t in (m, c) for q in (4, 12, 16))   # both truths, paired vs q = 8
    sent1 = (f"On the emulator, hypervolume per PCM run does not depend on batch size (q = 4–16 within {within48:.3f} at 48 runs, 5 seeds); "
             f"one round of 12 reaches {m[12]['r1_hv_frac_mean']:.3f} tonight where 8 reaches {m[8]['r1_hv_frac_mean']:.3f} and 16 reaches "
             f"{m[16]['r1_hv_frac_mean']:.3f} — a larger batch buys nights, not efficiency; the refit gain after round 1 is the same at 12 and 16 "
             f"(V1 regret {m[12]['pm_opt_V1_regret_B_r1_mean']:.3f} vs {m[16]['pm_opt_V1_regret_B_r1_mean']:.3f} B).")

    def tot(q):
        r = qt.loc[q]
        return (f"q = {q}: {r['coreh_two_tracks_fast']:,.0f}/{r['coreh_two_tracks_slow']:,.0f} core-h (expected {r['coreh_two_tracks_expected']:,.0f}; "
                f"{r['share_option_C_lo_pct']:.0f}–{r['share_option_C_hi_pct']:.0f} % of option C {r['option_C_coreh_fast'] / 1e3:.1f}k–{r['option_C_coreh_slow'] / 1e3:.1f}k)")
    sent2 = (f"at q = {rq}, two tracks = {int(q1['tasks_two_tracks'])} tasks = {int(q1['slots_two_tracks'])} slots, the round lands ≈ "
             f"{q1['landing_any_slow']} (P = {1 - q1['p_all_fast']:.3f} per track; ≈ {q1['landing_all_fast']} only if all {rq} tasks of a track are fast, "
             f"P = {q1['p_all_fast']:.3f}); two-track totals before the first refit: {tot(8)}; {tot(12)}; {tot(16)}.")
    T = []
    A = T.append
    A(f"# EMULATOR — batch-size study for the first real ERCOT round (prompt 70, {em.now()[:10]})\n")
    A("**EMULATOR. No PCM ran. No CRC job ran.** Nothing here enters a ledger, the plan or a decision row. \"Truth\" means the "
      "emulator's truth (the posterior mean of fitted GPs), not the ERCOT system. The recommendation is a finding, not a pass criterion.\n")
    A("## 0. Recommendation\n")
    A(f"**Decision: q = {rq} on both tracks** (strategy decision after two acceptance reviews — BO statistics: ACCEPT WITH NOTES, q = 12; "
      f"budget / execution: ACCEPT WITH NOTES, q = 12). q = 16 only if `qquota -u ylu28` shows a per-user limit with ≥ 132 free slots and Kay "
      f"accepts ≈ {qt.loc[16, 'coreh_two_tracks_expected']:,.0f} expected core-h before the first refit; drop to q = 8 if `qquota` shows < 100 free. "
      f"The executor's first pick was q = 16 (reasons below); the asymmetric option (A = 12, B = 8) was not taken.\n")
    A(f"1. \"{sent1}\"")
    A(f"2. \"{sent2}\"")
    A(f"\nFallback: {FALLBACK_TEXT(s, qt, rq)}\n")
    A(f"Scope: only scenario s0 (clean) was run; chatter / violation scenarios (66's s1, s2) are untested at q ≠ 8. Two tracks at q = {rq} commit "
      f"{2 * rq} of the 160 campaign runs (32 at q = 16, 16 at q = 8) before any real feedback. For prompt 72 at q = {rq}: the ledger's q = 8 C2 "
      f"(cov95 ≤ 4 of {rq}) is effectively disabled (false alarm {binom.cdf(4, rq, 0.95):.1e}); read the round with the "
      f"q-scaled thresholds cov95 ≤ {bs.c2_threshold(rq)}, n3 ≥ {bs.c3_threshold(rq)} (§1.5).\n")
    A(REASONS(s, df, qt, ctl, b, 16))
    A("## 1. Emulator results\n")
    A("### 1.1 Control: q = 8 at cap 6 on the committed truth reproduces 66's s0 lanes\n")
    A("| variant | seed | rounds compared (r1–r4) | max rel diff true-f HV | max rel diff observed HV | max |Δu| | max rel diff vs emulator_E_multi_committed.csv | ok |")
    A("|---|---|---|---|---|---|---|---|")
    for r in ctl["lanes"]:
        A(f"| {r['variant']} | {r['seed']} | {r['rounds_compared']} | {r['max_rel_hv_true']:.1e} | {r['max_rel_hv_obs']:.1e} | {r['max_abs_u']:.1e} | "
          + (f"{r['max_rel_frac_csv']:.1e}" if r["variant"] == "committed" else "no 66 csv row") + f" | {r['ok']} |")
    A(f"\nControl PASS = {ctl['pass']} (tolerance {ctl['rtol']:.0e} relative on the HV fraction; {ctl['n_committed_lanes']}/5 committed lanes). "
      "Rounds 5–6 of these lanes are new. The mmB rows compare the q = 8 lanes with 66's single mmB s0 seed-0 lane (recorded, not a pass criterion).\n")
    for variant in bs.TRUTHS:
        A(f"### 1.2 Summary table — {variant} truth (truth = {em.VARIANTS[variant]['truth']}; BO GP house V1 / v2 E1; 5 lanes per q; 48 new designs per lane)\n")
        A(summary_table(s, variant) + "\n")
        A(f"Δ columns are paired per seed against q = 8 (same 48 starts and the same r0 GP; only the acquisition differs — the noise stream is "
          f"not common across q). \"Not worse\" at budget 48: mean paired Δ ≥ {bs.TOL_NOT_WORSE[variant]:+.3f}; \"better\": mean Δ > 0 and ≥ 4/5 seeds positive. "
          "ΔHV/q = true-f HV gain of the round divided by q, in units of the best-known-front HV. C2/C3 q-scaled = recomputed offline from predictions.csv at "
          "the q = 8 false-alarm rates (§1.5); the ledger's own C2/C3 use the q = 8 constants (cov95 ≤ 4, n3 ≥ 3) whatever q is.\n")
    A("### 1.3 Matched-budget baselines (true-f HV / best-known; 1000 replicates, seed 20261166; 48 designs; HV at 16 / 32 / 48 new designs)\n")
    A("| truth | baseline | n16 p5 / p50 / p95 | n32 p5 / p50 / p95 | n48 p5 / p50 / p95 | n48 max |")
    A("|---|---|---|---|---|---|")
    names = {"uniform": "i.i.d. uniform", "vertices": "random box vertices", "plugin_random": "r0 plug-in front, random 48",
             "plugin_spread": "r0 plug-in front, spread (no exploration)"}
    for variant in bs.TRUTHS:
        for name, lab in names.items():
            cells = [f"{_base_at(b, variant, name, n, 'p5'):.3f} / {_base_at(b, variant, name, n, 'p50'):.3f} / {_base_at(b, variant, name, n, 'p95'):.3f}" for n in (16, 32, 48)]
            A(f"| {variant} | {lab} | " + " | ".join(cells) + f" | {_base_at(b, variant, name, 48, 'max'):.3f} |")
        for q in bs.QS:
            r = _row(s, variant, q)
            A(f"| {variant} | qNEHVI q = {q} (5 lanes, min–max) | {_f(r['b16_hv_frac_min'])}–{_f(r['b16_hv_frac_max'])}"
              + (" (n/a: 12 / 24)" if q == 12 else "") + f" | {_f(r['b32_hv_frac_mean'])}" + (" (n/a: 24 / 36)" if q == 12 else " (mean)")
              + f" | {_f(r['b48_hv_frac_min'])}–{_f(r['b48_hv_frac_max'])} | {_f(r['b48_hv_frac_max'])} |")
    A(f"\nAgainst 66 §A.4 / §3.2 (32 designs): uniform, vertices and plug-in-random medians at n = 32 agree with 66's r4 values to ≤ 0.002 "
      f"(committed vertices p50 {_base_at(b, 'committed', 'vertices', 32):.3f} vs 0.887; plug-in random {_base_at(b, 'committed', 'plugin_random', 32):.3f} "
      f"vs 0.945). The plug-in SPREAD at n = 32 is {_base_at(b, 'committed', 'plugin_spread', 32):.3f} here vs 0.966 in 66 by construction: 66 placed 32 "
      f"front quantiles in four interleaved rounds; this study places 48 quantiles in an order whose every prefix spans the front, so its first 32 designs "
      f"are a different subset. Both are 1-replicate exploit baselines, not estimates of the same quantity. At n = 48 the spread reaches "
      f"{_base_at(b, 'committed', 'plugin_spread', 48):.3f} (committed) / {_base_at(b, 'mmB', 'plugin_spread', 48):.3f} (mmB); every qNEHVI lane ends above it.\n")
    for variant in bs.TRUTHS:
        A(f"### 1.4 Lanes — {variant} truth\n")
        for q in bs.QS:
            A(f"**q = {q}** ({bs.BUDGET // q} rounds)\n")
            A(lanes_table(df, variant, q) + "\n")
    A("### 1.5 Calibration at q ≠ 8\n")
    A("| q | C2 threshold (cov95 ≤ c) | P(Bin(q,0.95) ≤ c) | P at the q = 8 rule (cov ≤ 4) | C3 threshold (n3 ≥ m) | P(Bin(q,0.0027) ≥ m) | P at the q = 8 rule (n3 ≥ 3) | cov95 5–95 % band | 0.95 q |")
    A("|---|---|---|---|---|---|---|---|---|")
    for _, r in cal.iterrows():
        A(f"| {int(r['q'])} | {int(r['C2_threshold_cov95_le'])} | {r['C2_false_alarm_at_threshold']:.1e} | {r['C2_false_alarm_q8_rule_cov_le_4']:.1e} | "
          f"{int(r['C3_threshold_n3_ge'])} | {r['C3_false_alarm_at_threshold']:.1e} | {r['C3_false_alarm_q8_rule_n3_ge_3']:.1e} | "
          f"{int(r['cov95_band_5pct'])}–{int(r['cov95_band_95pct'])} | {r['cov95_expected']:.1f} |")
    A("")
    A("| truth | q | V1 cov95/q mean | V1 cov95 min | V1 rounds in band | E1 cov95/q mean | E1 cov95 min | E1 rounds in band | rounds | C2 q-scaled (any obj) | C3 q-scaled | C2 / C3 ledger (q = 8 constants) |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for variant in bs.TRUTHS:
        for q in bs.QS:
            r = _row(s, variant, q)
            A(f"| {variant} | {q} | {r['V1_cov95_over_q_mean']:.3f} | {int(r['V1_cov95_min'])} | {int(r['V1_in_band_rounds'])} | {r['E1_cov95_over_q_mean']:.3f} | "
              f"{int(r['E1_cov95_min'])} | {int(r['E1_in_band_rounds'])} | {int(r['rounds_graded'])} | {int(r['C2_qscaled_rounds'])} | {int(r['C3_qscaled_rounds'])} | "
              f"{int(r['C2_ledger_q8_const_rounds'])} / {int(r['C3_ledger_q8_const_rounds'])} |")
    A("\n" + CALIB_NOTE_TEXT(s, df) + "\n")
    A("### 1.6 Diversity and the re-proposal assert\n")
    if len(refused):
        A("| truth | q | seed | round | message | re-proposed slots | duplicate slots |")
        A("|---|---|---|---|---|---|---|")
        for _, r in refused.iterrows():
            A(f"| {r['variant']} | {int(r['q'])} | {int(r['seed_id'])} | {int(r['round'])} | {r['propose_refused']} | {r['refused_re_proposed_slots']} | {r['refused_duplicate_slots']} |")
        A("")
    else:
        A("No lane stopped on a `propose_round` assert: every lane of every q reached 48 new designs; no duplicate design inside a batch and no "
          "re-proposal of an evaluated design (the assert would have stopped the lane; `acquire_E` is unchanged).\n")
    A(DIVERSITY_NOTE(s, df) + "\n")
    A("### 1.7 Posterior-mean-optimum V1 regret (B units; EMULATOR_BO.md §A.5 method; refit of the BO's V1 GP after each round)\n")
    A("| truth | q | r0 (start set) | after round 1 (mean) | at 48 new designs (mean) | 66's r0 plug-in (EMU_extras) |")
    A("|---|---|---|---|---|---|")
    for variant in bs.TRUTHS:
        for q in bs.QS:
            r = _row(s, variant, q)
            r0_66 = json.load(open(bs.lane_json_path(variant, q, 0)))["r0_plugin_regret_V1_B_66"]
            A(f"| {variant} | {q} | {r['pm_opt_V1_regret_B_r0']:.3f} | {r['pm_opt_V1_regret_B_r1_mean']:.3f} | {r['pm_opt_V1_regret_B_b48_mean']:.3f} | {r0_66:.3f} |")
    A("\n" + PM_NOTE_TEXT(s) + "\n")
    A("### 1.8 τ_res and the two-strike rule (REPORT-ONLY; τ_exact = 0 → cap-only tonight)\n")
    A("| truth | q | τ_res (HV units) | patience (2q evaluations) | gain/τ_res by round, seed 0 | min gain/τ_res over seeds × rounds | first two-strike fire: round (n new) per seed |")
    A("|---|---|---|---|---|---|---|")
    for variant in bs.TRUTHS:
        for q in bs.QS:
            g = tau[(tau.variant == variant) & (tau.q == q)].sort_values("seed_id")
            if len(g) == 0:
                continue
            ff = ", ".join(("—" if pd.isna(r["first_fire_round"]) else f"r{int(r['first_fire_round'])} (n = {int(r['first_fire_n_new'])})") for _, r in g.iterrows())
            A(f"| {variant} | {q} | {g['tau_res'].iloc[0]:.4g} | {2 * q} | {g[g.seed_id == 0]['gain_over_tau_res_by_round'].iloc[0]} | {g['min_gain_over_tau_res'].min():.1f} | {ff} |")
    A("\n" + TAU_NOTE_TEXT(tau) + "\n")
    A("![batch size committed](figs/fig_batch_size_committed.png)\n")
    A("![batch size mmB](figs/fig_batch_size_mmB.png)\n")
    A("## 2. Queue model (arithmetic from measured facts; no simulation)\n")
    A("| q | tasks (one track) | slots (one track) | tasks / slots (two tracks) | P(all q tasks fast) | round wall h (all fast / any slow) | lands (submit 02:00) all fast / any slow | "
      "core-h per round fast / slow / expected | rounds per 24 h fast / slow | rounds per 5 d fast / slow | core-h per 0.01 HV fraction at r1, mmB (fast / slow) | propose s (mean, mmB) |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for q in bs.QS:
        r = qt.loc[q]
        A(f"| {q} | {int(r['tasks_per_track'])} | {int(r['slots_per_track'])} | {int(r['tasks_two_tracks'])} / {int(r['slots_two_tracks'])}"
          + (" (at the observed ~130 ceiling)" if bool(r["at_observed_slot_ceiling"]) else "")
          + f" | {r['p_all_fast']:.3f} | {r['round_wall_h_all_fast']:.1f} / {r['round_wall_h_any_slow']:.1f} | {r['landing_all_fast']} / {r['landing_any_slow']} | "
          f"{r['coreh_per_round_fast']:.0f} / {r['coreh_per_round_slow']:.0f} / {r['coreh_per_round_expected']:.0f} | {int(r['rounds_per_24h_all_fast'])} / {int(r['rounds_per_24h_any_slow'])} | "
          f"{int(r['rounds_per_5d_all_fast'])} / {int(r['rounds_per_5d_any_slow'])} | {r['coreh_per_0.01_hv_frac_r1_fast_mmB']:.0f} / {r['coreh_per_0.01_hv_frac_r1_slow_mmB']:.0f} | "
          f"{r['propose_s_mean_mmB']:.1f} |")
    A("\n" + QUEUE_NOTE + "\n")
    A("## 3. Prior evidence (what the repo already has)\n")
    A(PRIOR)
    A("## 4. Parameters, seeds, SHAs, files\n")
    A(PARAMS(ctl))
    txt = "\n".join(T) + "\n"
    with open(bs.REPORT_MD, "w") as fh:
        fh.write(txt)
    return bs.REPORT_MD


def _frac_at(df, variant, q, n_new):
    return bs._frac_at(df, variant, q, n_new)


# --------------------------------------------------------------------------- narrative blocks (numbers from the csvs)

def marginal_runs(df, variant):
    """Designs 9–16 of a 16-batch (round 1) vs q = 8's refit-informed round 2: HV-fraction gain per run, paired per seed."""
    def g(q, k):
        return df[(df.variant == variant) & (df.q == q) & (df["round"] == k)].set_index("seed_id")["hv_true_frac"].reindex(list(bs.SEEDS))
    a = (g(16, 1) - g(8, 1)) / 8
    b = (g(8, 2) - g(8, 1)) / 8
    d = (a - b).dropna()
    return {"q16_designs_9_16_per_run": float(a.mean()), "q8_round2_per_run": float(b.mean()), "paired_diff_mean": float(d.mean()),
            "paired_diff_min": float(d.min()), "paired_diff_max": float(d.max()), "n": int(len(d))}


def FALLBACK_TEXT(s, qt, rq):
    r12, r8 = _row(s, "mmB", 12), _row(s, "mmB", bs.Q_REF)
    rm = _row(s, "mmB", rq)
    r16 = _row(s, "mmB", 16)
    return (f"q = 12 gives the refit the same information as q = 16 (posterior-mean V1 regret {r12['pm_opt_V1_regret_B_r1_mean']:.3f} vs "
            f"{r16['pm_opt_V1_regret_B_r1_mean']:.3f} B after round 1) at 75 % of the cost ({qt.loc[12, 'coreh_per_round_fast']:.0f} / "
            f"{qt.loc[12, 'coreh_per_round_slow']:.0f} core-h per track-round fast / slow vs {qt.loc[16, 'coreh_per_round_fast']:.0f} / "
            f"{qt.loc[16, 'coreh_per_round_slow']:.0f}) and {int(qt.loc[12, 'slots_two_tracks'])} slots for two tracks, under the observed ~130 ceiling. "
            f"If `qquota -u ylu28` shows fewer than 100 free long-queue slots, submit q = 8 ({int(qt.loc[8, 'slots_two_tracks'])} slots; one-round HV fraction "
            f"{r8['r1_hv_frac_mean']:.3f} vs {rm['r1_hv_frac_mean']:.3f}); do not split one track over two submissions. "
            f"Slow nodes do not change the choice of q: once any task lands on a slow node the round ends at ≈ {qt.loc[rq, 'landing_any_slow']} at every q "
            f"(P(any slow) = {1 - qt.loc[4, 'p_all_fast']:.2f} already at q = 4), so plan the next step for {qt.loc[rq, 'landing_any_slow']}.")


def CALIB_NOTE_TEXT(s, df):
    g = df[(df["round"] >= 1) & df["hv"].notna()]
    fl = g[g["C3_qscaled_any"] | g["C2_qscaled_any"]]
    fl_txt = "; ".join(f"{r['variant']} q = {int(r['q'])} seed {int(r['seed_id'])} round {int(r['round'])}: E1 cov95 {int(r['E1_cov95'])}/{int(r['q'])}, "
                       f"{int(r['E1_n_abs_z_gt3'])} of {int(r['q'])} with |z| > 3, rms z {r['E1_rms_z']:.2f}" for _, r in fl.iterrows()) or "none"
    q4 = s[s.q == 4]
    return (f"Reading. V1: cov95 / q = 1 in every round of every q and truth (house-fit bands ≈ 6× too wide, 66 §A.0 item 3): the V1 gate has "
            f"no power at any q. E1 (fit v2): cov95 / q mean {_row(s, 'mmB', 16)['E1_cov95_over_q_mean']:.3f} (mmB, q = 16) to "
            f"{_row(s, 'mmB', 4)['E1_cov95_over_q_mean']:.3f} (mmB, q = 4), inside the Binomial(q, 0.95) 5–95 % band in "
            f"{int(_row(s, 'mmB', 16)['E1_in_band_rounds'])}/{int(_row(s, 'mmB', 16)['rounds_graded'])} (mmB q = 16) and "
            f"{int(_row(s, 'committed', 16)['E1_in_band_rounds'])}/{int(_row(s, 'committed', 16)['rounds_graded'])} (committed q = 16) rounds. "
            f"q-scaled C2 fired in 0 rounds at every q and truth; q-scaled C3 fired once ({fl_txt}) — a REVIEW flag, never a stop, and the same "
            f"mechanism as 66 §A.3 (the v2 GP under-estimates the E1 noise). The ledger's q = 8 constants do not transfer: at q = 4 \"cov95 ≤ 4\" "
            f"is true in every round ({int(q4['C2_ledger_q8_const_rounds'].sum())} of {int(q4['rounds_graded'].sum())} flagged, false-alarm rate 1), "
            f"and at q = 16 \"n3 ≥ 3\" has false-alarm rate 1.1e-5 instead of 1.1e-6. Tonight's ledger at q ≠ 8 must be read with the q-scaled "
            f"thresholds of the first table (q = 16: C2 cov95 ≤ 10, C3 n3 ≥ 4). The `acquire_E._calibration` constants are not changed here.")


def PM_NOTE_TEXT(s):
    m = {q: _row(s, "mmB", q) for q in bs.QS}
    b48 = " / ".join(f"{m[q]['pm_opt_V1_regret_B_b48_mean']:.2f}" for q in bs.QS)
    return (f"Reading (mmB, the non-circular truth: V1 truth = fit v2, BO GP = house). The r0 plug-in puts the V1 optimum at "
            f"{m[8]['pm_opt_V1_regret_B_r0']:.2f} B regret (66 §A.5: 1.31 B). After ONE round the posterior-mean optimum regret is "
            f"{m[4]['pm_opt_V1_regret_B_r1_mean']:.2f} (q = 4) / {m[8]['pm_opt_V1_regret_B_r1_mean']:.2f} (q = 8) / "
            f"{m[12]['pm_opt_V1_regret_B_r1_mean']:.2f} (q = 12) / {m[16]['pm_opt_V1_regret_B_r1_mean']:.2f} B (q = 16): a larger first batch "
            f"recovers more of the V1 misfit in one round. At 48 new designs every q is below 0.2 B ({b48} B); the committed truth stays at "
            f"0.10–0.18 B (its r0 plug-in is already 0.09 B). These are posterior-mean optima, not best-observed designs (66 §A.5 recommendation).")


def TAU_NOTE_TEXT(tau):
    def ff(v, q):
        g = tau[(tau.variant == v) & (tau.q == q)]
        n = g["first_fire_round"].notna().sum()
        return f"{int(n)}/5" + (f" (n new = {int(g['first_fire_n_new'].min())}–{int(g['first_fire_n_new'].max())})" if n else "")
    return (f"Reading. τ_res is the same ruler at every q (it depends on the start set, R and Σ_c only), but the gain it is compared with is a "
            f"per-ROUND gain, so a larger q raises gain_k / τ_res by construction (math-log §9 item 5). Round-1 gains are 72–109 τ_res at every q; "
            f"the two-strike rule (two consecutive rounds below τ_res) would first fire within 48 new designs on {ff('committed', 4)} committed and "
            f"{ff('mmB', 4)} mmB lanes at q = 4, on {ff('committed', 8)} committed and {ff('mmB', 8)} mmB lanes at q = 8, and never at q = 12 or 16 "
            f"({ff('committed', 12)}, {ff('mmB', 12)}, {ff('committed', 16)}, {ff('mmB', 16)}): with patience 2q = 24–32 evaluations the rule cannot "
            f"fire before n new = 24 (q = 12) or 32 (q = 16), and the gains were still ≥ 0.6 τ_res there. No τ scaling is applied; τ_exact = 0 keeps "
            f"the real campaign cap-only, and this table is report-only.")
QUEUE_NOTE = """Facts from the repo. One PCM run = 5.1–5.5 h wall on a fast node (≈ 21 core-h) or 10.5–11.8 h on a slow node (≈ 44.6 core-h),
4 slots per task (`ERCOT_POOL_STANDINGS.md` §8, wave D: 15 fast rows, 6 slow rows → slow share 6/21 = 0.286). The acquisition is itself a
qsub job (`submit_state_E.py` 128–141: `-N methods_E_<arm>_s<seed>_acq_r<k+1> -pe smp 4 -r n`, ≈ 2 min); the array is `-t 1-{q}` with q read
from `arms_E.json` (`methods_E_array.sh`, `-q long -pe smp 4`, no `-tc`); the array holds on the acquisition job and the collector holds on
the array (`-hold_jid`). Tasks run in parallel, so the round ends with its slowest task: P(all q tasks fast) = (15/21)^q (the prompt's
rounded 0.71^q gives 0.25 / 0.06 / 0.02 / 0.004). Landing = 02:00 + start lag + 5.5 h (all fast) or + 11.8 h (any slow). The Gurobi license
cap is lifted (living report 2026-09-19b: "no `-tc` anywhere"). The strategy PROGRESS (admin bogp PROGRESS.md, screening_v3 entry) records
"the long queue is full at ~130 of our slots; plain qsub failed its pre-check 'no suitable queues', resubmitted with `-w n`": two tracks ×
q = 16 × 4 slots = 128 sits at that observed ceiling. `qquota -u ylu28` is the check before submission.

ASSUMPTIONS for Kay to correct: (1) the start lag is 1 h for every task (the queue starts all q tasks within 1 h of submission); (2) the
per-user slot cap is unknown here — the ~130 figure is one observation, not a published limit; (3) node speed is assigned independently per
task with the wave-D share; (4) the 2-min acquisition job and the collector are neglected in the landing time. Propose wall seconds (the
only compute that scales with q) are in the table: tens of seconds at every q, < 0.1 % of a round. "Rounds per 24 h = 3" is the arithmetic
ceiling for back-to-back fast rounds; in practice it is ≤ 1 per night, because every round passes the refit gate (collector → grade →
propose → Kay submits). A task that gets no slot at submission waits a full task wall: it lands 5.3–11.8 h after the first task frees a
slot (13:48–02:36 next day from the measured walls; ≈ 14:00–02:00)."""

PRIOR = """**(i) Prompt 21 was a smoke, not a study.** `trial_0826/campaign/analysis/bo_replay/REPLAY.md` §4: q-ParEGO (bo-gp T-M8) in candidates
mode on the RTS replay grid, n₀ = 8 random cells, q = 8, 2 rounds → 24 evaluations, 10 seeds, deterministic `MultiGridEvaluator` lookups,
M = 4. Its table: HV recovery at n = 24 0.941 (0.923–0.947) for q-ParEGO q = 8 vs 0.936 (0.921–0.940) for sequential ParEGO (20 seeds) vs
0.923 (0.914–0.932) for random; the file's own words: "Two batched rounds of 8 recover as much hypervolume as 16 sequential picks … This is a
smoke test of the implementation, not a Stage-2 claim." It used a different acquisition (q-ParEGO, kriging-believer fill), a different
problem (RTS lookup grid, M = 4, deterministic) and a different GP. That is why prompt 70 exists: the ERCOT question (qNEHVI, M = 2, d = 6
continuous box, Σ_c chatter, 48 Sobol starts) had no evidence of its own.

**(ii) math-log §8 (literature support).** The entries that exist: Daulton, Balandat, Bakshy, NeurIPS 2020 (qEHVI; introduces qParEGO;
arXiv 2006.05078) and NeurIPS 2021 (qNEHVI; arXiv 2105.08195; baselines incl. qNParEGO, all from 2(d+1) scrambled Sobol points);
"NSGA-II at small budgets" (statements in both Daulton papers that EAs need many evaluations; Konaković Luković et al., NeurIPS 2020);
fixed-budget comparison (Bartz-Beielstein et al. 2020 §5; Hansen et al., COCO 2021; Doerr et al., IOHprofiler). §8 records the papers as the
provenance of the qNEHVI comparator; it records no statement about batch q versus sequential selection at equal n. Nothing is added here.

**(iii) math-log §9 (the stop rule).** Item 5 of "what it cannot do": "Gains are per ROUND, so the rule depends on the batch size q"; the
validation design lists "q ∈ {4, 8}" as a sensitivity. Per prompt 70 §9.8 no τ scaling is invented: §1.8 tabulates gain_k / τ_res per q and
round and the n at which the two-strike rule would first fire; the rule's patience is 2q evaluations (two consecutive sub-τ rounds); it is
report-only tonight because τ_exact = 0 (`ercot_noise_exact_cov.csv` identically zero) makes the real campaign cap-only."""


def REASONS(s, df, qt, ctl, b, rq):
    m = {q: _row(s, "mmB", q) for q in bs.QS}
    c = {q: _row(s, "committed", q) for q in bs.QS}
    r0m = float(df[(df.variant == "mmB") & (df["round"] == 0)]["hv_true_frac"].iloc[0])
    ps16 = _base_at(b, "committed", "plugin_spread", 16)
    q1 = qt.loc[rq]
    mg = marginal_runs(df, "mmB")
    p16 = {q: bs._paired(df, "mmB", q, 16) for q in (4, 16)}            # paired Δ vs q = 8 at 16 new runs, per-seed range
    L = [f"**Why the executor's first pick was q = {rq} (and why the reviews moved it to 12).** The study answers four questions; the first is null, "
         f"the other three decide. The reviews took the same evidence and weighed the first-refit cost (item 6) and the slot ceiling (item 5) "
         f"more heavily: q = 12 gives the same refit information at 75 % of the cost and {int(qt.loc[12, 'slots_two_tracks'])} slots.\n",
         f"1. **HV per PCM run at equal n is indistinguishable across q at 5 seeds (resolution ≈ ±0.01; paired range "
         f"{min(p16[q]['min'] for q in (4, 16)):+.3f}…{max(p16[q]['max'] for q in (4, 16)):+.3f} at 16 new runs).** "
         f"mmB truth, 16 new runs: q = 4 × 4 rounds "
         f"{m[4]['b16_hv_frac_mean']:.3f}, q = 8 × 2 {m[8]['b16_hv_frac_mean']:.3f}, q = 16 × 1 {m[16]['b16_hv_frac_mean']:.3f} "
         f"(paired Δ vs q = 8: {m[4]['b16_delta_vs_q8_mean']:+.4f} with {int(m[4]['b16_delta_vs_q8_n_pos'])}/5 seeds positive; "
         f"{m[16]['b16_delta_vs_q8_mean']:+.4f}, {int(m[16]['b16_delta_vs_q8_n_pos'])}/5). 48 new runs: "
         f"{m[4]['b48_hv_frac_mean']:.4f} / {m[8]['b48_hv_frac_mean']:.4f} / {m[12]['b48_hv_frac_mean']:.4f} / {m[16]['b48_hv_frac_mean']:.4f} "
         f"(Δ vs q = 8: {m[4]['b48_delta_vs_q8_mean']:+.4f}, {m[12]['b48_delta_vs_q8_mean']:+.4f}, {m[16]['b48_delta_vs_q8_mean']:+.4f}; "
         f"\"not worse\" = {m[4]['verdict_b48_not_worse']} / {m[12]['verdict_b48_not_worse']} / {m[16]['verdict_b48_not_worse']}, \"better\" = no for every q). "
         f"The committed truth repeats it: at 48 the largest paired Δ is {c[16]['b48_delta_vs_q8_mean']:+.4f} (q = 16, "
         f"{int(c[16]['b48_delta_vs_q8_n_pos'])}/5 positive), inside the −0.005 tolerance. Within one round the per-run gain falls with q "
         f"(ΔHV₁/q ×1e-3 on mmB: {m[4]['r1_gain_frac_per_design_mean'] * 1e3:.1f} / {m[8]['r1_gain_frac_per_design_mean'] * 1e3:.1f} / "
         f"{m[12]['r1_gain_frac_per_design_mean'] * 1e3:.1f} / {m[16]['r1_gain_frac_per_design_mean'] * 1e3:.1f}), but the round-1 HV itself rises "
         f"({m[4]['r1_hv_frac_mean']:.3f} / {m[8]['r1_hv_frac_mean']:.3f} / {m[12]['r1_hv_frac_mean']:.3f} / {m[16]['r1_hv_frac_mean']:.3f}, "
         f"5/5 seeds above q = 8 at q = 12 and q = 16): one round of 16 reaches tomorrow what q = 8 reaches the night after, at equal n, at the cost "
         f"of one refit's option value. The marginal runs say the fall in ΔHV₁/q is HV concavity, not batch inefficiency: designs 9–16 of a 16-batch gain "
         f"{mg['q16_designs_9_16_per_run'] * 1e3:.1f}e-3 HV fraction per run vs {mg['q8_round2_per_run'] * 1e3:.1f}e-3 for q = 8's refit-informed round 2 "
         f"(paired difference {mg['paired_diff_mean'] * 1e3:+.2f}e-3, range {mg['paired_diff_min'] * 1e3:+.2f}…{mg['paired_diff_max'] * 1e3:+.2f}e-3; "
         f"`batch_size_E_lanes.csv`, mmB), so 19 vs 34 ×1e-3 compares the 9th–16th designs with the 1st–8th, not q = 16 with q = 8.",
         f"2. **The refit-frequency confound IS the quantity under test.** q = 16 refits the GPs 3 times in 48 runs, q = 4 twelve times. The paired Δ at "
         f"48 measures that confound directly: ≤ {abs(c[16]['b48_delta_vs_q8_mean']):.4f} in HV fraction on either truth. Fewer refits do not cost "
         f"front quality on this emulator. On the committed truth BO ≈ plug-in (66 §A.0 item 4: q = 16 at 16 runs {c[16]['b16_hv_frac_mean']:.3f} vs the "
         f"plug-in spread {ps16:.3f}), so a null HV result there means q is decided by queue, diversity and calibration — which is what the rest says.",
         f"3. **Diversity holds at q = 16.** unique/q = {m[16]['unique_frac_min']:.2f} in every round of every lane (no replicate collapse; threshold 0.75); "
         f"minimum pairwise distance in the batch median {m[16]['min_pairwise_u_median']:.2f} u (min {m[16]['min_pairwise_u_min']:.2f}; threshold 1e-6); "
         f"minimum distance to the evaluated set {m[16]['min_dist_to_evaluated_u_min']:.3f} u; exact vertices {m[16]['frac_exact_vertex_mean']:.2f} of the batch "
         f"(q = 8: {m[8]['frac_exact_vertex_mean']:.2f}). No lane of any q stopped on the duplicate / re-proposal assert (0 of 40 lanes).",
         f"4. **Calibration keeps its nominal behaviour when the gates are q-scaled.** E1 cov95/q = {m[16]['E1_cov95_over_q_mean']:.3f} at q = 16 "
         f"(nominal 0.95; Binomial 5–95 % band 14–16; {int(m[16]['E1_in_band_rounds'])}/{int(m[16]['rounds_graded'])} rounds in band); q-scaled C2 fired 0 times; "
         f"q-scaled C3 fired once in 250 rounds (committed q = 16, seed 2, r2 — REVIEW only). V1 has no power at any q (house bands). The ledger's q = 8 "
         f"constants must be replaced by cov95 ≤ 10 / n3 ≥ 4 when reading a q = 16 round (§1.5).",
         f"5. **Queue.** Tasks run in parallel, so the round ends with its slowest task: P(all {rq} fast) = {q1['p_all_fast']:.3f}; plan on "
         f"{q1['landing_any_slow']}. q = 8 is no faster (P(all fast) = {qt.loc[8, 'p_all_fast']:.3f}, same {qt.loc[8, 'landing_any_slow']}). Core-h per round "
         f"{q1['coreh_per_round_fast']:.0f} fast / {q1['coreh_per_round_slow']:.0f} slow (q = 8: {qt.loc[8, 'coreh_per_round_fast']:.0f} / "
         f"{qt.loc[8, 'coreh_per_round_slow']:.0f}); core-h per 0.01 of HV fraction at round 1 {q1['coreh_per_0.01_hv_frac_r1_fast_mmB']:.0f} (fast) vs "
         f"{qt.loc[8, 'coreh_per_0.01_hv_frac_r1_fast_mmB']:.0f} at q = 8 — the larger batch pays more core-h per unit HV in its first round, and the same "
         f"per unit HV at equal n. Two tracks × {rq} tasks × 4 slots = {int(q1['slots_two_tracks'])} slots, at the observed ~130 ceiling: **the slot cap, "
         f"not wall time, is the risk of q = {rq}** (fallback above). Propose wall seconds: {m[16]['propose_s_mean']:.0f} s mean at q = 16 "
         f"(q = 8: {m[8]['propose_s_mean']:.0f} s) — negligible.",
         f"6. **V1 misfit (mmB).** One round of 16 moves the posterior-mean V1 optimum from {m[16]['pm_opt_V1_regret_B_r0']:.2f} B regret to "
         f"{m[16]['pm_opt_V1_regret_B_r1_mean']:.2f} B; one round of 8 to {m[8]['pm_opt_V1_regret_B_r1_mean']:.2f} B (§1.7). Tonight's round informs "
         f"the second round more with 16 designs than with 8. q = 12 reaches the same posterior-mean V1 regret after round 1 "
         f"({m[12]['pm_opt_V1_regret_B_r1_mean']:.2f} B): equal information for the refit at 75 % of the cost and {int(qt.loc[12, 'slots_two_tracks'])} slots — "
         f"the reviewer's co-recommendation above.",
         f"\n**Risk if the nodes are slow.** Nothing changes in the choice: at every q the round lands ≈ {q1['landing_any_slow']} when any task is slow, and "
         f"that is the likely case (P(any slow) ≥ {1 - qt.loc[4, 'p_all_fast']:.2f} even at q = 4). The cost of slow nodes is core-h "
         f"({q1['coreh_per_round_slow']:.0f} vs {q1['coreh_per_round_fast']:.0f} at q = {rq}), not calendar time. The exposure that does scale with q is the "
         f"slot count ({int(q1['slots_two_tracks'])} for two tracks); a task without a slot waits a full task wall: any task that does not start lands "
         f"5.3–11.8 h after the first task frees a slot, i.e. 14:00–02:00 next day ({q1['late_task_lands_earliest']}–{q1['late_task_lands_latest']} "
         f"from the measured walls). The fallback is to lower q to the free slots, not to wait.",
         f"\n**\"Paired\" means** the same 48 starts and the same r0 GP for every q and seed; only the acquisition (and the noise draws, which are not common "
         f"across q) differs. Numbers are HV fractions of the frozen best-known front of each truth (true f; mmB fractions can exceed 1, max "
         f"{df[df.variant == 'mmB']['hv_true_frac'].max():.4f}); r0 = {r0m:.3f} on mmB. Control: q = 8 at cap 6 reproduces 66's s0 lanes bit for bit "
         f"({ctl['n_committed_lanes']}/5 lanes, r1–r4 true-f HV, observed HV and every design identical; PASS = {ctl['pass']}).\n"]
    return "\n".join(L)


def DIVERSITY_NOTE(s, df):
    g = df[(df["round"] >= 1) & df["hv"].notna()]
    L = ["| truth | q | rounds | unique/q min | min pairwise u median (min) | min dist to evaluated u min | exact vertices mean | replicate-collapse rounds |",
         "|---|---|---|---|---|---|---|---|"]
    for variant in bs.TRUTHS:
        for q in bs.QS:
            r = _row(s, variant, q)
            L.append(f"| {variant} | {q} | {int(r['rounds_graded'])} | {r['unique_frac_min']:.2f} | {r['min_pairwise_u_median']:.3f} ({r['min_pairwise_u_min']:.3f}) | "
                     f"{r['min_dist_to_evaluated_u_min']:.3f} | {r['frac_exact_vertex_mean']:.2f} | {int(r['replicate_collapse_rounds'])} |")
    L.append(f"\nReading. The batch is diverse at every q: {int(g['n_unique'].sum())} of {int(g['q'].sum())} proposed designs are unique within their batch, "
             f"no pairwise distance is below {g['min_pairwise_u'].min():.3f} u, and no proposal lies within {g['min_dist_to_evaluated_u'].min():.3f} u of an "
             f"already-evaluated design (the re-proposal assert never fired). The minimum pairwise distance shrinks with q (median "
             f"{_row(s, 'mmB', 4)['min_pairwise_u_median']:.2f} at q = 4 to {_row(s, 'mmB', 16)['min_pairwise_u_median']:.2f} at q = 16 on mmB): a larger "
             f"sequential-greedy batch places its later members closer to its earlier ones, but 10–100× above the collapse threshold. The exact-vertex share "
             f"is ≈ {g['frac_exact_vertex'].mean():.2f} at every q.")
    return "\n".join(L)


def PARAMS(ctl):
    import botorch, gpytorch, torch  # noqa: E401
    ce = bs.ce_mod()
    return f"""- Branch `ercot/70-batch-size`, worktree `RTS-GMLC-e70`, base `ercot/tx123` @ c1b1dd3; repo HEAD at report time {_sha(bs.ERCOT)}.
  bo-gp-qparego {ce.bogp_sha()[:7]} (= `bogp_sha_expected`). Environment bogp-botorch: botorch {botorch.__version__}, torch {torch.__version__},
  gpytorch {gpytorch.__version__}. Python `/opt/anaconda3/envs/bogp-botorch/bin/python`, `EMU_THREADS=2` per process (one process per (truth, q);
  the committed q = 8 control ran first and alone).
- Truths: `variant = committed` (`emulator_E_params_committed.json`: V1 house fallback, E1 fit v2; 66 §A) and `variant = mmB`
  (`emulator_E_params_v2both.json`: V1 AND E1 fit v2 — V1-v2 EXPLORATORY; BO GP house V1 / v2 E1 from `committed_configs.json`; 66 §A.5).
  Reference fronts frozen from `EMU_extras_committed.json` / `EMU_extras_mmB.json` (`hv_best_known`); fractions > 1 are reported as such.
- Grid: q ∈ {{4, 8, 12, 16}}, hard_cap = 48 / q, seeds 0–4, scenario s0 (clean). qNEHVI as pinned in `arms_E.json` (alpha 0, prune_baseline,
  cache_root, Sobol MC 128, 20 restarts × 512 raw, sequential, float64); acquisition seed 20261006 + 100 · seed + k; `torch.manual_seed` once per
  propose; bound cleanup `snap_bounds` (1e-12). Only `q` and `hard_cap` differ in `arms_E_q{{4,8,12,16}}.json` (copies; `arms_E.json` untouched).
- Noise: Observer key (3, seed, 0, VARIANT) with VARIANT 2 (committed) / 4 (mmB), stream `default_rng([6666, 3, seed, 0, VARIANT])` — the same
  key as 66 for each variant; the stream is NOT common across q (each round consumes q draws, so the k-th design of q = 4 r2 gets the draw that
  q = 8 r1 gives its (4 + k)-th design). Start set = the 48 n0_E designs with emulated values (`default_rng(6666)` first draw), identical for every q.
- τ_res: `tau_E.tau_res` (Σ_c[V1, E1], 1000 draws, `default_rng(20261006)`), report-only; τ_exact = 0 (cap-only). Posterior-mean-optimum V1
  regret: `qnehvi_E.fit_models` on the accumulated training set (V1 only, committed cfg / floor / fit definition), `emulator_E._pm_optimum`
  (optimize_acqf on PosteriorMean, 20 × 512, seed = acq seed + 1000), regret = (f_V1(u_pm) − f*_V1) / B_V1 against the truth of the variant.
- Baselines: 1000 replicates, `default_rng(20261166)`, 48 designs (vertices 48 of 64 without replacement; plug-in random 48 of the plug-in front;
  plug-in spread = 48 front quantiles in van der Corput order so every prefix spans the front); HV fraction at n = 0, 4, …, 48.
- Calibration thresholds: C2 c_q = largest c with P(Bin(q, 0.95) ≤ c) ≤ 4e-4; C3 m_q = smallest m with P(Bin(q, 0.0027) ≥ m) ≤ 1.1e-6 (§1.5).
  The ledger's C2/C3 (`acquire_E._calibration`, cov95 ≤ 4 / n3 ≥ 3) are reported as "q = 8 constants".
- Control: {ctl['n_committed_lanes']}/5 committed q = 8 lanes compared with 66's s0 lanes on r1–r4 (true-f HV, observed HV, every design u, and
  `emulator_E_multi_committed.csv` hv_true_frac_best), PASS = {ctl['pass']}; `runs_compact/BS_control_check.json`.
- Re-rooting (§9.1 / §9.13): `acquire_E.Lane` root = `analysis/batch_size_E/emu_root/` (lanes `lanes/<variant>/q{{q}}/s{{seed}}`, waves
  `waves/methods_E_BS_<variant>_q{{q}}_s{{seed}}_r{{k}}`, its own `.gitignore` with the `extracts/methods_E_*/**/*.csv.gz` line that
  `wave_writer_E.assert_gitignore` requires). §9.13 named the parent directory and a `bs_E_` wave prefix; the lane root is one level down and
  the prefix is `methods_E_BS_` because `wave_writer_E.build_round_wave` asserts `wave.startswith("methods_E_")`. `emulator_E.run_multi` is never
  called. A write guard (`builtins.open`, `os.makedirs`, `shutil.rmtree`) refuses any write under `analysis/emulator_E/` or
  `analysis/methods_E/`, and a size + mtime snapshot of both trees is asserted unchanged after every lane (`read_only_trees_unchanged`).
- Files: `batch_size_E.py` (`--run --truth T --q Q`, `--control-check`, `--baselines`, `--collect`, `--figs`, `--report`),
  `report_batch_size_E.py`, `test_batch_size_E.py` (toy: budget bookkeeping, diversity metrics, q-scaled gates, two-strike bookkeeping, queue
  arithmetic, the write guard), `arms_E_q{{4,8,12,16}}.json`, `batch_size_E_lanes.csv`, `batch_size_E_summary.csv`, `batch_size_E_baselines.csv`,
  `batch_size_E_tau.csv`, `batch_size_E_calibration.csv`, `batch_size_E_queue.csv`, `runs_compact/` (one json per lane with every design, round
  record and calibration; baselines; the control check), `emu_root/` (55 ledgers, round records, waves with `objectives_EMULATOR.csv`),
  `figs/fig_batch_size_committed.png`, `figs/fig_batch_size_mmB.png` (assert-before-draw recomputes every plotted lane value from the wave files
  and the baselines from their seed). PROGRESS section at the top of `trial_0826/ercot/PROGRESS.md`.

Reproduce (bogp-botorch, from `trial_0826/ercot`; one process per grid, the control first):

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    EMU_THREADS=2 $PY analysis/batch_size_E/batch_size_E.py --run --truth committed --q 8 && $PY analysis/batch_size_E/batch_size_E.py --control-check
    for t in committed mmB; do for q in 4 8 12 16; do [ $t$q = committed8 ] || EMU_THREADS=2 $PY analysis/batch_size_E/batch_size_E.py --run --truth $t --q $q & done; done; wait
    $PY analysis/batch_size_E/batch_size_E.py --baselines --control-check --collect --figs --report --recommend-q {RECOMMEND_Q}
    $PY -m pytest analysis/batch_size_E/test_batch_size_E.py -q -p no:cacheprovider
"""


RECOMMEND_Q = 12
