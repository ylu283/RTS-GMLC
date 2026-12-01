# ercot_ab_selection_v1_3.pptx — slide text, source line and speaker notes (results A=landed,B=landed)

## Slide 1

**Source line:** Source: design_space_E_2026-11-24.json, rts_criteria_E_decision.json, arms_E.json; git rev-parse ercot/tx123

ERCOT TX-123BT · TWO SELECTION METHODS, ONE DATASET · 1-ON-1 · 2026-12-01

Two selection methods, one dataset: what changes downstream

rule v2 (track A = (V1, E1), M = 2) vs RTS-GMLC criteria (track B = (E1, R4, N4), M = 3, PROVISIONAL) → GPs → emulator BO → the first real round (two arms, q = 12 each; results: B LANDED · A LANDED)
Kay Lu · data state ercot/tx123 @ 7d45cf3 · every number read from its source file at build
Arm A round 1 landed 03:06 EST (COLLECTED commit) and was graded 05:01 EST; r2 proposed and HELD. Arm B round 1 landed 22:20 EST (COLLECTED commit) and was graded 22:22 EST; r2 proposed and HELD.


**Notes:** Source: design_space_E_2026-11-24.json, rts_criteria_E_decision.json, arms_E.json; git rev-parse ercot/tx123. Say: the same 48 Sobol runs were read by two selection methods. One is ours (rule v2), one is the RTS-GMLC pattern. Both give a vector (a track), a GP set and a BO arm; both arms are running their first real PCM round on CRC since 16:15 / 17:07 EST. Results are pending; this deck is rebuilt when they land. 'Track' = objective vector + GPs; 'arm' = the BO lane that runs.

## Slide 2

**Source line:** Source: rts_criteria_E_decision.json; gp_trackB_summary.csv; compare_AB_cross.csv; SUBMITTED markers + git %ci

Both methods pick E1 and split on one hairline threshold; both first real rounds landed and graded, and today's decisions are the ratifications, the r2 releases and the r2 rule


VECTORS

Both methods pick E1. They split on V1–N4 r = 0.957 vs the 0.96 bar (A seats V1; B seats N4) and on admitting R4 (Q² 0.53, FLAGGED). B is PROVISIONAL (three reviewer readings: 2 accept with notes, 1 reject → B′); B′ = (V1, E1, R4) is co-equal.

GP QUALITY (LOO on 48)

V1 house 47/48 (rms z 0.67, RMSE 1.3 % of range) · E1 v2 45/48 (0.92, 3.8 %) · N4 v2 47/48 (0.88, 2.4 %; CV cov 0.908) · R4 house 44/48 (1.01, 15 %; CV cov 0.865 / rms z 1.33) → R4 FLAGGED: no fit definition passes criterion (iv).

EMULATOR CROSS-CHECK

A↔B shares (0.61, 0.66) are inside the random-vertex band; B′ transfers more (0.89 of A's gain) — overlap, not value (plug-in truths; references differ by M); real cross-grading of the 24 runs replaces this.

REAL ROUND 1 · BOTH LANDED

q = 12 on both arms; SUBMITTED markers committed 16:15 / 17:07 EST 11-30 (qsub in the same minute). B landed 22:20 EST (12/12 in 4.6–4.9 h): gain 6.33 τres = 78 % of predicted; in band E1 11/12 · R4 10/12 · N4 7/12 → C2 REVIEW on N4; r2 proposed, HELD. A landed 03:06 EST (12/12 in 4.7–10.5 h): gain 102 τres = 103 % of predicted; in band V1 9/12 · E1 10/12; no C2; r2 proposed, HELD. Criterion (iv) at n = 60: FAIL for R4 and N4 (prompt 74, B9). The 24 runs were submitted on Kay's instruction under the per-night grant before PI ratification; they land as data either way (sunk 504–1,070 core-h).

Decisions today (slide 10):
(1) ratify E-D7 = 48 + D1–D11 and settle the open D-items · (2) the r2 continue rule per arm · (3) the real cross-grade of the 24 runs · (4) V1 vs N4, M = 2 vs M = 3 vs B′ — after r1 grades · (5) the r2 budget (A only / A + B / A + B′). D1–D11 = the eleven overnight plan decisions (Appendix C). Status: A landed 03:06 + graded 05:01 EST; B landed 22:20 + graded 22:22 EST; both r2 HELD for Kay.

**Notes:** Source: rts_criteria_E_decision.json; gp_trackB_summary.csv; compare_AB_cross.csv; SUBMITTED markers + git %ci. Vectors: rts_criteria_E_decision.json (objectives, alternative_coequal, adjudication_number 'V1–N4 min(r_P,r_S) 0.957 vs bar 0.96 (Fisher-z 90 % [0.931, 0.974])'); the three readings: RTS_RULE_SELECTION.md §3 (statistics ACCEPT WITH NOTES · audience ACCEPT WITH NOTES · power systems REJECT → B′). GP row: gp_trackB_summary.csv (loo_cov95, loo_rms_z, loo_rmse_over_range, loo_r2, cv6_cov95, cv6_rms_z, rule_iv_pass). Cross-check: compare_AB_cross.csv shares and the random-vertex min / max rows (prompt 73 §7 item 1 wording). Real round: waves/<wave>/SUBMITTED (array JIDs); times = git %ci of the bot commits dbc0858 / 7bfd551 (the qsub ran in the same minute: admin PROGRESS 'all started 16:15:41'); predicted gain as % of HV_0 from r1_table_E.py --json (run at build) over the ledger HV_0; landing window 21:30–05:00 EST = prompt 73 §7 item 3 (CRC qstat; not a repo file); sunk core-h: batch_size_E_queue.csv.

## Slide 3

**Source line:** Source: RTS_RULE_SELECTION.md §1–§3; rts_criteria_E_candidates.csv; rts_criteria_E_decision.json

The RTS criteria read the same 48 runs as B = (E1, R4, N4): no pair clusters, V1 drops by drop-one (0 flips), R4 is seated at Q² 0.53 — three reviewer readings: 2 accept with notes, 1 reject → B′


| candidate | readable (Q², LOO RMSE) | cluster: rP / rS / τb vs closest | drop-one | location Δloc (share of headroom) | verdict |
| E1 system cost | WELL-MODELLED (0.936, $3.30M) | R4: −0.74 / −0.76 / −0.58 DISTINCT | 20 flips | SENSITIVE (+0.247, 80 %) | SEAT (both) |
| V1 curtailment | WELL-MODELLED (0.993, 49.8k MWh) | N4: 0.957 / 0.966 / 0.858 BORDERLINE | 0 flips | INSENSITIVE (+0.002, 18 % of 0.009) | CO-REPORT B · SEAT B′ |
| R1 load shed | DEAD (0 on 48/48) | — | — | — | DROP (guardrail) |
| R2 reserve shortfall | UNREADABLE (0.064) | — | — | TILT-ONLY | DROP (guardrail) |
| R4 thermal on/offs | READABLE (0.526, 81; range/RMSE 6.7) | N4: 0.76 / 0.77 / 0.59 DISTINCT | 6 flips | TILT-ONLY (+0.059, 11 %) | SEAT (thin; both) |
| N1 all-line congestion | WELL-MODELLED (0.909, 89 line-h) | N4: 0.956 / 0.950 / 0.821 BORDERLINE | 1 flip | TILT-ONLY (−0.013) | CO-REPORT |
| N4 L252 flowgate h | WELL-MODELLED (0.955, 54.5 line-h) | V1: 0.957 / 0.966 / 0.858 BORDERLINE | 5 flips | TILT-ONLY (+0.047, 51 % of 0.093) | SEAT B · CO-REPORT B′ |

PROVISIONAL: B = (E1, R4, N4), M = 3 (Pareto fraction 0.44, 21 of 48) · co-equal B′ = (V1, E1, R4), M = 3 (0.33, 16) · alternative (E1, N4), M = 2 (0.27, 13) · track A: 0.19, 9. Pre-registered collapse: M → 2 (E1, N4) if R4's Q² falls below 0.5 on the next wave. Fronts of the 48: observed y A 9 / B 21 / B′ 16 (trackAB.csv); emulator-truth f 9 / 20 / 17 (compare_AB.csv).

ACCEPT WITH NOTES

statistics: every number reproduces; the R4 seat is defensible but 0.526 crosses the bar inside its own sampling spread; (V1, E1, R4) is an equally faithful reading.

ACCEPT WITH NOTES

audience: faithful item by item; the V1→N4 swap is a hairline judgment (0.957 vs 0.96) that the memo itself undercuts (4 of N4's 5 extra front points within its LOO RMSE).

REJECT → B′

power systems: R6 is bounded by 1 − Q²T, so V1 and N4 cannot be SENSITIVE by construction; the E-D3 slate hides location; V1 (outcome) and N4 (the L252 mechanism) are the same physics on two ledgers.

**Notes:** Source: RTS_RULE_SELECTION.md §1–§3; rts_criteria_E_candidates.csv; rts_criteria_E_decision.json. Table: rts_criteria_E_candidates.csv (q2, rmse, range_over_rmse, dropone_from_survivors_flipped, delta_loc, dloc_over_headroom, dloc_headroom, location, readable); cluster triples quoted from RTS_RULE_SELECTION.md §2 (asserted). Pareto: rts_criteria_E_decision.json + rts_criteria_E_trackAB.csv (observed y); the emulator-truth counts (compare_AB.csv pareto_fraction_48_starts_true_f × 48) differ by one point for B and B′. Votes: RTS_RULE_SELECTION.md §3 (verbatim; asserted).

## Slide 4

**Source line:** Source: fig_clustermap_n0E.png, fig_dropone_overlap.png (69); rts_criteria_E_candidates.csv; pool_pairs_v2.csv

The two methods agree on E1 and differ on one third-decimal threshold: V1–N4 r = 0.957 against a 0.96 bar whose 90 % interval [0.931, 0.974] contains the bar


•  Agreement core: E1 — rule v2 IDR/B 18.0 (family E MUST); RTS Q² 0.936, SENSITIVE, 20 drop-one flips.
•  The split: rule v2 reads raw ρ(N4, V1) = 0.966 ≥ 0.90 as REDUNDANT (composition gate failed, Mantel p 0.0253 > 0.01); the RTS bar is 0.96 on min(rP, rS) = 0.957: BORDERLINE, not clustered. A single-threshold gate decides in the third decimal.
•  Drop-one then prefers N4: V1 flips 0 points with N4 present, N4 flips 5 — but 4 of those 5 lie within N4's LOO RMSE.
•  The one domain reviewer rejected N4 → B′ = (V1, E1, R4): same physics on two ledgers; V1 is the outcome.
•  Slate artefact: all 48 rows have all six sites nonzero, so Δloc is a within-slate read with a 1 − Q²T ceiling (V1 0.009); screening_v3 (16 sites) grades V1 the most locational id.

•  Clustermap: Pearson (top) / Spearman (bottom) on the 48 rows; no pair reaches 0.96 on min(rP, rS) (max 0.957). Bars: drop-one flips from the five-survivor set (red = adds nothing).

**Notes:** Source: fig_clustermap_n0E.png, fig_dropone_overlap.png (69); rts_criteria_E_candidates.csv; pool_pairs_v2.csv. Figures copied byte for byte from analysis/rts_rule_E/figs/ (69). Rule-v2 side: pool_pairs_v2.csv N4|V1 rho_raw, pool_ed1b_v2.csv mantel_p_resid, IDR_over_B; RTS side: rts_criteria_E_candidates.csv (max_min_r_to_other_readable = 0.957); '4 of 5 within N4's LOO RMSE', slate artefact and screening_v3 read: RTS_RULE_SELECTION.md §3 (asserted). 'The decision hinges on a third-decimal threshold' = prompt 73 §6 item 4 reading.

## Slide 5

**Source line:** Source: compare_AB_tables.md §3.1; pool_ed1b_v2.csv; pool_pairs_v2.csv; rts_criteria_E_candidates.csv; trackAB.csv

Where the two methods disagree and why: five objectives, three verdicts that flip, and the one statistic behind each


| objective | rule v2 (track A) | RTS criteria (track B) | the statistic that decided | B′ |
| V1 curtailment | SEATED (OUTCOME, IDR/B 80.5, RESOLVED) | CO-REPORTED (drop-one 0 flips with N4; INSENSITIVE within the slate) | RTS R5 / R6: 0 flips; Δloc +0.002 of a 0.009 headroom (η²T 0.978 says the same; rule v2 does not demote for it) | SEATED |
| E1 system cost | SEATED (family E MUST, IDR/B 18.0) | SEATED (Q² 0.936, SENSITIVE, strongest trade-off E1–N4 −0.946) | both: no disagreement | SEATED |
| R4 thermal on/offs | NOT SEATABLE (PROXY of E2 start-up cost; IDR/B 1.24 < 3) | SEATED (READABLE Q² 0.526; 6 flips; thin) | rule v2's noise bar: IDR is 1.24 Bj (bar 3); RTS has no role table and no IDR/B bar | SEATED |
| N4 L252 flowgate hours | SUPPRESSED (REDUNDANT given V1, ρ 0.966 ≥ 0.90; no ESCAPE, residual Mantel p 0.0253 > 0.01) | SEATED (min(rP, rS) 0.957 < 0.96 BORDERLINE; 5 flips) | the cluster bar: 0.90 on raw ρ with a residual escape (A) vs 0.96 with no residual test (B) | CO-REPORTED |
| N1 all-line congestion | CO-REPORTED (PROXY, REDUNDANT, FLAGGED) | CO-REPORTED (≤ 1 flip; NOT LOCATIONAL) | both: no disagreement | CO-REPORTED |

•  Same data, same 48 runs. Rule v2 carries a noise ruler (Bj) and a residual test; the RTS criteria carry neither (RTS_RULE_SELECTION.md §5). HV of the reference box: A 0.700, B 0.451, B′ 0.550 — front size is inflation by M, not quality. Fronts of the 48: observed y A 9 / B 21 / B′ 16 (trackAB.csv); emulator-truth f 9 / 20 / 17 (compare_AB.csv).
•  The next dataset is the real test of both operators: rule v2 is pre-registered unchanged; the RTS bars (0.5, 0.96, 0.86, ≤ 1 flip, 0.10) are now written down.

**Notes:** Source: compare_AB_tables.md §3.1; pool_ed1b_v2.csv; pool_pairs_v2.csv; rts_criteria_E_candidates.csv; trackAB.csv. Verdict strings: compare_AB_tables.md §3.1 and RTS_RULE_SELECTION.md §4 (asserted); numbers: pool_ed1b_v2.csv (IDR_over_B, mantel_p_resid, eta2_T), pool_pairs_v2.csv (N4|V1 rho_raw), rts_criteria_E_candidates.csv (q2, delta_loc, dloc_headroom, flips); fronts and HV: rts_criteria_E_trackAB.csv (pareto_count on observed y, hv_fraction_of_box; HV comparable only within one M); emulator-truth fronts: compare_AB.csv.

## Slide 6

**Source line:** Source: gp_trackB_summary.csv; committed_configs_trackB.json (commit rule); committed_configs.json; TRACK_B_GP_BO.md §1

Four committed GPs on the same 48 runs: V1, E1 and N4 pass the pre-registered commit rule; R4 fails criterion (iv) under both fit definitions (CV coverage 0.865, rms z 1.33) and is FLAGGED


| objective (track) | fit · arm | LOO cov95 | rms z | NLPD | RMSE / range | RMSE / σc | CV6 cov · z | criteria (ii) · (iii) · (iv) | holdout (A) |
| V1 (A, B′) | house · rbf+std | 47/48 | 0.67 | 11.733 | 0.013 | 7.00 | 0.981 · 0.698 | — · pass · fail (0.698 < 0.7) | 45/48 |
| V1 fit v2 (rejected) | v2 · rbf+std | 44/48 | 0.99 | 10.795 | 0.005 | 2.71 | 0.856 · 1.33 | pass · pass · FAIL | 37/48 (retired) |
| E1 (A, B, B′) | v2 · m52+std | 45/48 | 0.92 | 15.805 | 0.038 | 6.26 | 0.912 · 1.18 | pass · pass · pass | 48/48 |
| R4 (B, B′) | house · m52+std | 44/48 | 1.01 | 5.801 | 0.150 | 1.25 | 0.865 · 1.33 | v2: pass · pass · FAIL (0.852 / 1.44) | none (new id) |
| N4 (B) | v2 · m52+std | 47/48 | 0.88 | 4.439 | 0.024 | 2.64 | 0.908 · 1.19 | pass · pass · pass | none (new id) |

•  Commit rule (71 §9.3, pre-registered): v2 iff (i) converged, (ii) LOO NLPD better by > 2 paired se, (iii) LOO cov95 ∈ [43, 48], (iv) repeated 6-fold CV coverage ≥ 0.90 and rms z ∈ [0.7, 1.3]. On A's V1 it rejects v2 by criterion (iv), the direction of the retired holdout (37/48). R4's (iv) verdict is marginal (se ≈ 0.04): a flag, not a measured miscalibration.
•  R4's LOO RMSE ≈ 1.25 σc and its IDR ≈ 1.24 Bj: the GP resolves little beyond solver chatter. B's round 1 runs on this R4 GP; row 9 of its batch (interior, smallest R4 sd) is the test.
•  Holdout retired (exposure 10/24): track B is graded by LOO + repeated 6-fold CV; A's copied V1 / E1 keep their holdout grades.

**Notes:** Source: gp_trackB_summary.csv; committed_configs_trackB.json (commit rule); committed_configs.json; TRACK_B_GP_BO.md §1. Figure: top row of analysis/rts_rule_E/figs/fig_trackB_parity_loo.png (committed definition per objective), cropped. Table: gp_trackB_summary.csv (loo_cov95, loo_rms_z, loo_nlpd, loo_rmse_over_range, loo_rmse_over_sigma_c, cv6_cov95, cv6_rms_z, rule_ii/iii/iv_pass; V1 house CV rms z printed with 3 decimals, 0.698); holdout: committed_configs.json holdout_cov95 / holdout_v2. Commit rule: committed_configs_trackB.json commit_rule (asserted). 'se ≈ 0.04', 'flag not a measurement': TRACK_B_GP_BO.md §1.2. R4 IDR/B 1.24: pool_ed1b_v2.csv. The plan AMENDMENT 2026-12-01 quotes the init-time LOO rms z (V1 0.65, R4 0.99, round_records.json); this slide prints the committed csv (0.67 / 1.01).

## Slide 7

**Source line:** Source: SUBMITTED markers + git %ci; plan AMENDMENT 2026-12-01; batch_size_E_queue.csv; compare_AB_cross.csv; landing_R.json

Round 1 was submitted before ratification; here is what is sunk and what you decide


SUNK — executed, irreversible
•  24 real PCM runs (12 per arm): SUBMITTED markers committed 16:15 / 17:07 EST 11-30 (qsub in the same minute), on Kay's instruction under the per-night qsub grant, before PI ratification (arrays 1845252 / 1845459).
•  ≈ 504–1,070 core-h (7–32 % of plan option C); landing window 21:30–05:00 EST.
•  Baked into those runs: E-D7 = 48 (D1); q = 12 (D3); one seed lane per arm (D2); D4 radius 0.05 u as applied to r1; D6 incumbents by posterior mean; D7 both arms in full (0 cross-arm duplicates); D8 τres in the ledger; D9 round flags; D11 C2 ≤ 7 / C3 ≥ 4 at q = 12.
•  Every run returns all 29 pool ids, so all 24 points extend both tracks' GPs to n = 72 whichever vector is ratified. If D1–D11 are not ratified, the runs still land as data.
•  But a run is worth more to its own track: B's 12 designs deliver about a random vertex's share of A's BO gain (0.66; vertex floor 0.72), A's 12 deliver 0.61 of B's (floor 0.55) — emulator numbers, backup B0b.

YOU DECIDE — slide 10
•  (1) Ratify E-D7 = 48 + D1–D11 as executed, and settle the D-items still open before r2: the D4 rule for r2 (keep / change the radius), the D10 HOLD_FOR_KAY release, the D5 reading of a C2 on replicates.
•  (2) The rule under which an arm continues to r2 — set it now, before the results land.
•  (3) The real cross-grade: score B's 12 runs in (V1, E1) and A's 12 in (E1, R4, N4) from the same slim tables; it replaces the emulator shares. First pass (strategy, 12-01; not a file): non-dominated of the 24 r1 runs A 10 / B 8 under (V1, E1), 10 / 10 under the two M = 3 vectors; B8 has the lowest V1 (1.2936 TWh).
•  (4) V1 vs N4: M = 2 (A) vs B vs B′ — after r1 grades and the cross-grade.
•  (5) The r2 budget: A only / A + B / A + B′ (B′ has no runs yet: its init round is 12 runs, 252–535 core-h); CRC allocation remaining: not in files.
D1–D11 = the eleven overnight plan decisions, verbatim in Appendix C. 'Track' = objective vector + GPs; 'arm' = the BO lane that runs.

What a non-ratification changes: which arm continues, not whether the 24 runs count. The sunk cost buys n = 72 for both tracks' GPs either way.

**Notes:** Source: SUBMITTED markers + git %ci; plan AMENDMENT 2026-12-01; batch_size_E_queue.csv; compare_AB_cross.csv; landing_R.json. Times: git %ci of dbc0858 / 7bfd551 (SUBMITTED markers); 'qsub in the same minute': admin PROGRESS 'all started 16:15:41'. Core-h: batch_size_E_queue.csv coreh_two_tracks fast / slow, share_option_C; D-items: plan AMENDMENT 2026-12-01 table; C2 / C3: ledger calibration_thresholds. 29 ids: landing_R.json. Shares and floors: compare_AB_cross.csv. 'not ratified → still data': every run carries every id (landing_R.json; the slim tables). Allocation remaining: no file states it.

## Slide 8

**Source line:** Source: waves/<wave>/{design_matrix,predictions}.csv + SUBMITTED; r1_table_E.py --json; ledgers + round_records; wallclock.csv

Round 1 landed on both arms (24 PCM runs, SUBMITTED 16:15 / 17:07 EST 11-30 under Kay's per-night grant, before PI ratification); on real runs each arm's batch is about as good on the other vector as on its own (pooled fronts A 10 / B 8 and 10 / 10)


Authority: SUBMITTED markers committed 16:15 / 17:07 EST 11-30 (qsub in the same minute), on Kay's instruction under the per-night qsub grant, before PI ratification (arrays 1845252 / 1845459); sunk ≈ 504–1,070 core-h; every run returns all 29 pool ids → both GPs to n = 72.

Arm A (landed 03:06 EST; pred → obs, z): 7 vertices; gain 102 τres = 103 % of predicted; V1 9/12 · E1 10/12 in band, no C2 (B10)

| # | u (110 … 274) | ΣMW | V1 TWh pred→obs (z) | E1 $M pred→obs (z) | why look |
| 11 | 0 0 0 1 1 0 | 764 | 3.44→3.72 (+3.13) | 8,084.9→8,082.1 (−0.56) | new best E1 (−$25.5M); V1 z +3.13: 163+270 only, 274 = 0 |
| 1 | .07 0 0 1 1 0 | 788 | 3.38→3.65 (+3.16) | 8,086.7→8,085.4 (−0.28) | V1 z +3.16: 163+270 only, 274 = 0 |
| 7 | .22 1 .77 1 1 1 | 2,044 | 1.29→1.32 (+0.37) | 8,149.1→8,162.7 (+2.65) | new best V1 (−84 GWh); E1 z +2.65 |
| 4 | 0 0 0 1 1 1 | 1,511 | 2.04→2.05 (+0.31) | 8,116.7→8,110.6 (−2.28) | r1 posterior-mean knee K1+K2 (163+270+274) |
| 6 | 0 1 0 1 1 1 | 1,761 | 1.71→1.62 (−1.03) | 8,125.5→8,129.0 (+0.62) | the 68 emulator knee 140+163+270+274 |

Arm B (landed 22:20 EST; pred → obs, z): 4 vertices + 8 on the 140=0/274=1 face; gain 6.33 τres = 78 % of predicted (B8); (iv) at n = 60 FAIL (B9)

| # | u (110 … 274) | ΣMW | E1 $M pred→obs (z) | R4 on/off pred→obs (z) | N4 line-h pred→obs (z) | why look |
| 2 | 1 0 1 0 1 1 | 1,932 | 8,150.1→8,148.5 (−0.24) | 14,815→14,781 (−0.30) | 3,659→3,754 (+1.28) | N4 inside its band |
| 8 | 1 0 .95 1 1 1 | 2,103 | 8,154.3→8,161.7 (+1.33) | 14,757→14,701 (−0.52) | 3,637→3,523 (−1.63) | new best N4 (−254 h vs ideal) |
| 9 | .52 0 .67 1 .67 1 | 1,674 | 8,145.1→8,144.1 (−0.45) | 14,713→14,758 (+0.55) | 4,051→4,076 (+1.24) | interior; cleanest R4 test |
| 3 | 1 0 0 1 1 1 | 1,849 | 8,134.2→8,136.3 (+0.37) | 14,843→14,746 (−0.90) | 4,039→3,999 (−0.60) | B's K2 knee 110+163+270+274 |
| 6 | 0 0 0 1 .11 1 | 996 | 8,102.8→8,094.5 (−1.55) | 14,928→15,255 (+3.02) | 4,823→4,960 (+1.99) | new best E1 (−$13M); R4 z +3.02 |
| 4 | 0 0 .46 1 .17 1 | 1,154 | 8,113.3→8,110.3 (−0.78) | 14,854→15,121 (+2.79) | 4,647→4,786 (+3.10) | R4 z +2.79, N4 z +3.10 outside |

•  B calibration, q = 12: E1 rms z 0.99, mean z −0.30 (11/12) · R4 rms z 1.48, mean z 0.75 (10/12) · N4 rms z 1.91, mean z 0.90 (7/12) → C2 REVIEW on N4.
•  A calibration, q = 12: V1 rms z 1.71, mean z 1.03 (9/12) · E1 rms z 1.49, mean z −0.23 (10/12) → no C2 (gate ≤ 7); no guardrail flags on either arm; both r2 HELD.
•  Pooled cross-grade of the 24 r1 runs (strategy, pool_row on extracts, 12-01; not a file): non-dominated A 10 / B 8 under (V1, E1); 10 / 10 under both M = 3 vectors; B8 has the lowest V1 of all 24 (1.2936 TWh). The emulator said B's designs deliver 0.66 of A's gain (B0b); the real runs say overlap.

**Notes:** Source: waves/<wave>/{design_matrix,predictions}.csv + SUBMITTED; r1_table_E.py --json; ledgers + round_records; wallclock.csv. Rows: r1_table_E.py --json (run at build; u, vertex flag, hull count, predicted HV gain / τ_res) checked against waves/<wave>/design_matrix.csv and predictions.csv; ΣMW printed from design_matrix.csv pem_mw (A row 9 = 1,286.52 → 1,287). Station counts recomputed from design_matrix.csv (B: 163 at pmax 9/12 — the amendment's arm-B paragraph says 10 of 12; the csv value governs). Authority and sunk cost: SUBMITTED markers, git %ci of dbc0858 / 7bfd551, admin PROGRESS 'all started 16:15:41', batch_size_E_queue.csv (coreh_two_tracks fast / slow), landing_R.json (29 ids). Share 0.66: compare_AB_cross.csv. Batch-size row: batch_size_E_summary.csv (mmB r1_hv_frac_mean). Landing window: prompt 73 §7 item 3 (CRC qstat). Look-first rows: predictions.csv vs rts_criteria_E_candidates.csv y_min; reviewer wording from admin PROGRESS (72 r1 reviews). Observed values of a landed arm: round_records.json 'realized' (the collected pool rows); z = (observed − predicted) / predicted sd; per-objective rms z, mean z, cov95 recomputed and asserted against the ledger calibration block; landing time = git %ci of the COLLECTED bot commit; task walls from extracts/<wave>/wallclock.csv. The strategy poll's 'A: 6 of 12 landed at 22:30 EST' is not a file and is not printed. BO review of arm B r1 (11-30; the reviewer's reading, not a file): "N4's miss is a mean-shift from over-smoothness, not band width: the v2 fit's lengthscales of 5.3–7.4 u on sites 110/140/146/163 make the GP treat those sites as near-irrelevant and extrapolate the interior trend with small sd into the u_110 = 0 corner that the Sobol starts never sampled (2/48 starts with u_110, u_140 < 0.2); the five u_110 = 0 rows average z +1.9, the six u_110 = 1 rows ≈ 0, and the largest |z| sit on the smallest sd — over-confidence, not noise (no replicates; §A.3 mechanism excluded). R4's miss is two rows (4, 6; +327 on/offs at the lowest-MW design, 996 MW); the other ten have rms z 0.95. The search worked (gain 0.78 of predicted; new bests E1 and N4 ×3; all 12 r1 designs enter the r2 non-dominated set); the n = 60 refit absorbed the shift as noise (N4 noise 0.49 → 0.87 σ_c), not as mean structure. Recommendation: CONTINUE to r2 with C2 recorded, after running criterion (iv) CV at n = 60 for R4 and N4 (manual, minutes); r2 gate: N4 ≥ 10/12 in band and |z_N4| < 2 on r2 rows 3/4; a second N4 ≤ 7/12, or R4 CV rms z > 1.3 with coverage < 0.85, → STOP before r3 for a refit with tighter lengthscale priors or a 110 × 270 interaction term." The checkable numbers (mean z +1.9 over the five u_110 = 0 rows, ≈ 0 over the six u_110 = 1 rows, +327 on/offs at 996 MW, rms z over the other ten R4 rows, lengthscales 5.3–7.4 u, r1 designs in the r2 non-dominated set, 2 of 48 starts) are recomputed at build and logged beside the reviewer's values in ASSERTIONS.md (the file value is what the slides print). Prompt 74 (criterion (iv) at n = 60 for arm B): backup B9.

## Slide 9

**Source line:** Source: TRACK_B_GP_BO.md §1.2; committed_configs_trackB.json; plan AMENDMENT 2026-12-01; KNEE_UNCERTAINTY_E.md; arms_E.json

What this night cannot show: one seed lane, one round, emulator truths that are the GPs themselves, no holdout for the new fits, and eleven PROVISIONAL decisions


•  GP grading: the holdout is retired (exposure 10/24). B's new fits (R4, N4) are graded by LOO + repeated 6-fold CV only; A's V1 / E1 keep their holdout grades. LOO on a Sobol prefix is optimistic (V1 v2: LOO cov95 44/48, CV 0.856, holdout 37/48).
•  R4 has no out-of-sample-calibrated fit: both definitions fail CV criterion (iv) by about one se (0.04). Its LOO RMSE is 0.15 of the range (Q² 0.53); C2 on R4 is nearly powerless, so 'no flag' is not 'calibrated'.
•  Emulator BO ≈ plug-in on a self-consistent truth: the truth is the committed GP's own posterior mean, so A's BO ends 0.971–0.980 against a no-search spread of 0.966. The cross-evaluation inherits this: shares measure overlap, not value (backup B0b).
•  One round, one lane per arm (D2): no seed-dispersion claim, no stop-rule evidence (τexact = 0 → cap only; τres report-only). N4's v2 band (fit noise 0.49 σc) was too narrow on the 140 = 0 / 274 = pmax face: 7/12 in band, rms z 1.91, C2 REVIEW; the r2 refit on n = 60 raised it to 0.87 σc. Prompt 74: a tighter lengthscale prior does not recover coverage (540 vs 539 of 600 covered); the r1 region (274 = pmax, 140 = 0) is thinly covered by the Sobol starts.
•  Both vectors are PROVISIONAL: B by three reviewer readings: 2 accept with notes, 1 reject → B′ with a co-equal B′; A's rule v2 is post hoc (disclosed) and pre-registered unchanged for the next dataset.
•  D1–D11 are PROVISIONAL (Kay's 11-30 overnight instruction; PI to ratify); the first real round ran before ratification, under the per-night qsub grant. Both ROUND_LOG headers name the plan block 'AMENDMENT 2026-11-30'; the plan names it 'AMENDMENT 2026-12-01' (a known inconsistency).
•  Round 1 cannot resolve a one-bar V1 difference anywhere in the box (V1 house noise sd = 3.97 σc; deck 67 B7).
•  Arm A: V1's house band missed the two 274 = 0 designs (rows 1 and 11, z +3.16 / +3.13; 9/12 in band, no C2): curtailment is higher than the GP predicts when site 274 is off. The r1 posterior-mean knee dropped site 140 (row 4 = 163+270+274) — one round, one lane; the 68 emulator knee was 140+163+270+274.

**Notes:** Source: TRACK_B_GP_BO.md §1.2; committed_configs_trackB.json; plan AMENDMENT 2026-12-01; KNEE_UNCERTAINTY_E.md; arms_E.json. Holdout retired, LOO + CV: committed_configs_trackB.json holdout / commit_rule; optimistic LOO: TRACK_B_GP_BO.md §0 item 5. R4: gp_trackB_summary.csv + TRACK_B_GP_BO.md §1.2 (se ≈ 0.04); 'C2 on R4 nearly powerless': admin PROGRESS (B r1 review). Emulator ≈ plug-in: compare_AB.csv (A hv_frac_r4 vs plug-in spread). One lane: arms_E.json seed_ids [0]; D2. PROVISIONAL: plan AMENDMENT 2026-12-01 header + disclosure; ROUND_LOG.md headers (asserted). One-bar V1: KNEE_UNCERTAINTY_E.md §2 (asserted); noise / σ_c: gp_trackB_summary.csv.

## Slide 10

**Source line:** Source: plan AMENDMENT 2026-12-01; batch_size_E_queue / _calibration.csv; ledgers; TRACK_B_GP_BO.md; rts_criteria_E_decision.json

Five decisions today: ratify what already ran, fix the r2 continue rule before the results land, approve the real cross-grade, adjudicate V1 vs N4 after r1 grades, and set the r2 budget


| decision | options | cost | recommendation (Kay's proposal, not the files') | what would change it |
| (1) Ratify what ran; settle the open D-items | Executed: E-D7 = 48; q = 12; one lane per arm (D2); D4 radius 0.05 u as applied to r1; D6, D7, D8, D9; D11 C2 ≤ 7 / C3 ≥ 4. Still open: D4 rule for r2; D10 HOLD release; D5 reading of a C2 on replicates | sunk: 504–1,070 core-h | Ratify as executed (PROVISIONAL → ratified); keep D4 / D5; release HOLD only after the r1 grade is read. | A HALT-class finding in r1 (C1 fail, R1 violation, SUSPECT ≥ 2); a replicate-heavy r2 proposal. |
| (2) Continue an arm to r2 iff | (i) ≥ 10/12 r1 points inside the 95 % band per objective (Binomial(12, 0.95) 5–95 %; live gate C2 cov95 ≤ 7); (ii) realized HV gain ≥ 0.5 × predicted (strategy's proposal); (iii) B only: R4 refit at n = 60 passes criterion (iv) and LOO Q² ≥ 0.5; Q² < 0.5 → collapse to (E1, N4) (pre-registered); (iv) fail → HOLD_FOR_KAY — MANUAL; RUN (74): R4 FAIL (0.878 / 1.21), N4 FAIL (0.898 / 1.22) | r2 per arm 252–535 core-h; wall 6.5 h all-fast / 12.8 h any-slow | Adopt (i)–(iii). B vs the rule: (i) N4 7/12 FAIL (C2 fired), E1 11/12 · R4 10/12 pass; (ii) 0.78 PASS; (iii) FAIL (0.878 / 0.898, prompt 74) → B's r2 stays HELD; the reviewer's CONTINUE was conditional on (iv). A: (i) V1 9/12, E1 10/12; (ii) 1.03 PASS → may continue on HOLD release. | BO reviewer: r2 gate N4 ≥ 10/12 and |z_N4| < 2 on r2 rows 3 / 4; a second N4 ≤ 7/12, or R4 CV rms z > 1.3 with coverage < 0.85 → STOP before r3. |
| (3) Approve the r1 cross-grading | score B's 12 runs in (V1, E1) and A's 12 in (E1, R4, N4) from the same slim tables (every run carries all 29 ids); HV gain under each truth (first pass on slide 8; strategy, 12-01; not a file) | none (analysis only) | Done (first pass): A 10 / B 8 under (V1, E1), 10 / 10 under both M = 3 vectors — overlap; ratify the method and let the executor commit it as a file. | Nothing: both arms' outputs carry every id. |
| (4) M = 2 (A) vs B vs B′ | V1–N4 min(rP, rS) 0.957 vs the 0.96 bar (90 % [0.931, 0.974]); N4's extra front points 4 of 5 within its LOO RMSE; R4 FLAGGED (Q² 0.53); the memo's own evidence favours B′ | no new runs | The cross-grade shows overlap, so the split is moot for what gets found; decide M = 2 vs 3 by physics / reporting (which knee is reported), not by r1 results. | The cross-grade: if one vector's designs deliver the other's gain, the split is moot. |
| (5) r2 budget | A only / A + B / A + B′ (B′ has no runs: its init round = 12 runs); CRC allocation remaining: not in files | 252–535 core-h per arm | A r2 now (rule (2) passes on (ii); 9/12 on V1 noted); B r2 after N4 / R4 re-modelling. | B's designs beat A's vertex floor (share > 0.72). |

**Notes:** Source: plan AMENDMENT 2026-12-01; batch_size_E_queue / _calibration.csv; ledgers; TRACK_B_GP_BO.md; rts_criteria_E_decision.json. Row (1): plan AMENDMENT 2026-12-01 D1–D11 (asserted); sunk core-h: batch_size_E_queue.csv coreh_two_tracks fast / slow. Row (2): band 10–12 = batch_size_E_calibration.csv cov95_band_5pct / 95pct at q = 12; C2 7 = ledger calibration_thresholds; r2 cost and wall: batch_size_E_queue.csv q = 12 (coreh_per_round fast / slow; round_wall_h all-fast / any-slow); (ii) 0.5 × predicted has no file source (strategy's proposal); (iii) is a manual step (gp_trackB.py CV path; prompt 73 §7 item 10); the Q² < 0.5 collapse is pre-registered in RTS_RULE_SELECTION.md §3. Row (3): landing_R.json 29 ids. Row (4): rts_criteria_E_decision.json adjudication_number; TRACK_B_GP_BO.md executor's reading; admin PROGRESS 71 acceptance. Row (5): queue csv q = 12 per-arm core-h; no file states the CRC allocation remaining. Every 'recommendation' is Kay's proposal (strategy session), not a file statement; row (2)'s CONTINUE line and its 'what would change it' are the BO reviewer's (message 11-30), checkable numbers asserted at build (B8 notes). The next-dataset hybrid is backup B0's closing line. BO review of arm B r1 (11-30; the reviewer's reading, not a file): "N4's miss is a mean-shift from over-smoothness, not band width: the v2 fit's lengthscales of 5.3–7.4 u on sites 110/140/146/163 make the GP treat those sites as near-irrelevant and extrapolate the interior trend with small sd into the u_110 = 0 corner that the Sobol starts never sampled (2/48 starts with u_110, u_140 < 0.2); the five u_110 = 0 rows average z +1.9, the six u_110 = 1 rows ≈ 0, and the largest |z| sit on the smallest sd — over-confidence, not noise (no replicates; §A.3 mechanism excluded). R4's miss is two rows (4, 6; +327 on/offs at the lowest-MW design, 996 MW); the other ten have rms z 0.95. The search worked (gain 0.78 of predicted; new bests E1 and N4 ×3; all 12 r1 designs enter the r2 non-dominated set); the n = 60 refit absorbed the shift as noise (N4 noise 0.49 → 0.87 σ_c), not as mean structure. Recommendation: CONTINUE to r2 with C2 recorded, after running criterion (iv) CV at n = 60 for R4 and N4 (manual, minutes); r2 gate: N4 ≥ 10/12 in band and |z_N4| < 2 on r2 rows 3/4; a second N4 ≤ 7/12, or R4 CV rms z > 1.3 with coverage < 0.85, → STOP before r3 for a refit with tighter lengthscale priors or a 110 × 270 interaction term." The checkable numbers (mean z +1.9 over the five u_110 = 0 rows, ≈ 0 over the six u_110 = 1 rows, +327 on/offs at 996 MW, rms z over the other ten R4 rows, lengthscales 5.3–7.4 u, r1 designs in the r2 non-dominated set, 2 of 48 starts) are recomputed at build and logged beside the reviewer's values in ASSERTIONS.md (the file value is what the slides print).

## Slide 11

**Source line:** 

BACKUP

Backup slides B0a–B7 and Appendices A–D

B0a the BO problem and the two selection operators (math) · B0b emulator overlap check (cross-evaluation shares) · B0 method table · B1 track-B emulator HV and knee · B2 track-B GP curves and CV · B3 batch-size study · B4 prompt-72 code changes and tests · B5 knee point (67 B6 copy) · B6 the two r1 design tables in full · B7 CRC submission record · B8 arm B round 1 landed (1/2 predicted / observed / z; 2/2 the r2 proposal, held) · B9 criterion (iv) at n = 60 for arm B (prompt 74) · B10 arm A round 1 landed (two slides) · A process log (git times) · B the 13-item checklist after 72 · C AMENDMENT 2026-12-01 verbatim · D review verdicts

## Slide 12

**Source line:** Source: ledgers (R, τ_res, q, cap); arms_E.json (C2 / C3 by q); pool_n0E_v2 constants; RTS_RULE_SELECTION.md §6 bars

B0a · One BO problem, two selection operators: Srule fixes f and M by noise-bar gates, SRTS by LOO Q², clusters, drop-one and judgment


The BO problem (both arms; tonight's symbols)

Srule (rule v2): fixes f = (V1, E1), M = 2; scale = the noise bar Bj

SRTS (RTS criteria): fixes f = (E1, R4, N4), M = 3; scale = LOO RMSE

Same data: the 48 n0_E runs. Same PCM, same R rule, same qNEHVI. The operators differ in what they measure against: Srule asks 'does the objective move above its own noise bar and carry new information?'; SRTS asks 'is it readable, distinct, and does it change the front?'

**Notes:** Source: ledgers (R, τ_res, q, cap); arms_E.json (C2 / C3 by q); pool_n0E_v2 constants; RTS_RULE_SELECTION.md §6 bars. Equations: figs/eq_bo_1..5.png (rendered here; q, cap, R_A, R_B, C2 / C3 from the ledgers and arms_E.json), figs/eq_rule_1..4.png (byte copies of deck 67's rule-v2 lines; thresholds 2, 0.01, 2·B_j, 3, 0.90, 0.50 asserted against pool_n0E_v2 constants), figs/eq_rts_1..4.png (rendered here; bars from RTS_RULE_SELECTION.md §6: Q² 0.5 / 0.8, r 0.96, τ 0.86, ≤ 1 flip, Δ_loc 0.10, M 3–5 target). 'all 29 pool ids': landing_R.json R has 29 ids. 'no noise ruler, no residual test': RTS_RULE_SELECTION.md §5.

## Slide 13

**Source line:** Source: compare_AB.csv, compare_AB_cross.csv (§9.4 / §9.5); fig_AB_share.png (71 fix commit); TRACK_B_GP_BO.md §0, §3.2

B0b · Emulator overlap check, pending the real cross-grade: each track's BO reaches 0.90–0.98 of its own reference, and the A↔B transfer shares sit inside the random-vertex band


| track (M) | r0 → r4 HV of own ref. | plug-in spread | vertices p95 | qNEHVI s / round |
| A (2) | 0.660 → 0.971–0.980 | 0.966 | 0.918 | 6.9 |
| B (3) | 0.599 → 0.904–0.917 | 0.855 | 0.795 | 30.2 |
| B′ (3) | 0.611 → 0.906–0.932 | 0.825 | 0.822 | 25.8 |

•  Cross-evaluation uses the other track's committed GP as truth — plug-in, not PCM. References differ by M, so the fractions are not a ranking.
•  Floors (share): random vertices p50 0.72 / 0.55 / 0.60; plug-in random 0.90 / 0.68 / 0.63 (A / B / B′).

•  Random-vertex SHARE band (min–max of the vertex baseline): A 0.60–0.82, B 0.40–0.63, B′ 0.50–0.68. Only A→B 0.61 and B→A 0.66 sit inside the receiving column's band; B′→A 0.89 sits at A's plug-in-random floor (0.90); B→B′ 0.85 and A→B′ 0.78 are above both floors.
•  Memo reading (71): the share measures objective-space overlap, not transferable BO value. The real cross-grade of the 24 PCM runs (slide 10, row 3) replaces this table.
•  Knees: B's K2 knee = 110+163+270+274 at pmax; A's truth prices that move at $10.3M more E1 for 0.10 TWh less V1 than A's knee (140+163+270+274). r1 pattern (5 lanes × 8): exact-vertex fraction A 0.525 / B 0.125 / B′ 0.225; unique 24 / 37 / 34 of 40.

**Notes:** Source: compare_AB.csv, compare_AB_cross.csv (§9.4 / §9.5); fig_AB_share.png (71 fix commit); TRACK_B_GP_BO.md §0, §3.2. HV fractions, spreads, vertices p95, qNEHVI seconds: compare_AB.csv per track (§9.5). Shares and floors: compare_AB_cross.csv (share column; vertex band recomputed as (min − r0) / (Cell(Y,Y) − r0) from the vertex row's min / max: A 0.596–0.817, B 0.398–0.627, B′ 0.501–0.678; prompt 73 §7 item 1 rounds B to 0.39–0.62). Knee pricing: TRACK_B_GP_BO.md §3.2 (asserted). Figure: analysis/rts_rule_E/figs/fig_AB_share.png (c98e8e1), copied.

## Slide 14

**Source line:** Source: RTS_RULE_SELECTION.md §4 (rows quoted, asserted); pool_ed1b_v2.csv (Mantel p 0.0253)

B0 · Rule v2 vs the RTS criteria on the same 48 runs: which rule-v2 reasons the RTS read accepts or rejects (8 of 10 rows)


| rule-v2 reason (track A) | RTS criteria read |
| V1 SEATED: role OUTCOME, IDR/B 80.5, floor pass, RESOLVED | ACCEPT "readable" (Q² 0.993); the seat is the adjudicated point |
| E1 SEATED: family E MUST, IDR/B 18.0 | ACCEPT: WELL-MODELLED (0.936), SENSITIVE, the strongest trade-off in the pool |
| N4 SUPPRESSED: REDUNDANT given V1 (raw ρ 0.966 ≥ 0.90); no ESCAPE (residual Mantel p 0.0253 > 0.01) | REJECT: the RTS bar is 0.96 on min(rP, rS) = 0.957, so the pair is BORDERLINE, not redundant |
| N1 role PROXY, REDUNDANT given V1 / E6 / N4, FLAGGED, co-reported | ACCEPT in effect: N1 adds ≤ 1 flip (R5), TILT-ONLY (R6) |
| R4 role PROXY (E2 start-up cost), NOT SEATABLE (IDR/B 1.24 < 3) | REJECT: RTS has no role table and no IDR/B bar |
| X1 SUPPRESSED, REDUNDANT given E1 (0.982) | AGREE: X1 is a diagnostic column by R1 and tracks E1 (0.989 / 0.982) |
| one seat per family (family cap), global survivor order | NOT an RTS item; B is one seat per family by outcome (E, R, N; V empty) |
| M = 2 as walked | RTS R8 targets 3–5; V1 · E1 leaves 9 of 48 rows non-dominated (0.19) |

Next-dataset hybrid (strategy's proposal, not a file statement): keep the pool freeze, role gate, noise ruler, family cap and override protocol; replace single-threshold gates by interval reports + a human call; use location / front sensitivity as descriptive evidence; hold out a small independent selection set outside the BO starts.

**Notes:** Source: RTS_RULE_SELECTION.md §4 (rows quoted, asserted); pool_ed1b_v2.csv (Mantel p 0.0253). Rows: RTS_RULE_SELECTION.md §4 'Which rule-v2 reasons would the RTS criteria accept or reject' (10 rows; the R2-guard and trade-off-residual rows are omitted here); the N4 row prints the pool csv's Mantel p 0.0253 where the §4 text rounds to 0.025. The hybrid: prompt 73 §5 decision row (4).

## Slide 15

**Source line:** Source: fig_B_hv.png, fig_B_knee.png (71; K2 panel crop); emulator_B_summary.json; compare_AB_tables.md knees

B1 · Track B on the emulator: five lanes reach 0.904–0.917 of B's best-known HV from 0.599; its K2 knee turns site 110 on and 140 off


•  Machinery on B: 5/5 lanes to the cap, C1 20/20, fit v2 converged 40/40 (E1, N4), C2 0 / C3 0 in the multi path (R4 single path: C2 1); HV fraction r4 0.904–0.917 (mean 0.911).
•  B's emulator knee (K2, M-general; right panel) is the vertex 110+163+270+274 at pmax on every lane and the plug-in; A's knee is 140+163+270+274 (B5). The two differ by one site swap.
•  Full panel figure (LOO parity · HV · front with knee · r1 station pattern for A, B, B′): analysis/rts_rule_E/figs/fig_AB_panels.png (7d45cf3); the E1×R4 and E1×N4 K1 knee panels: fig_B_knee.png.

**Notes:** Source: fig_B_hv.png, fig_B_knee.png (71; K2 panel crop); emulator_B_summary.json; compare_AB_tables.md knees. pass_fail: emulator_B_summary.json; hv_frac_r4: compare_AB.csv; knees: compare_AB_tables.md 'Knees under every truth'. Figures: fig_B_hv.png byte copy; fig_B_knee.png cropped to its K2 panel (x 0–940, y 95–728 px).

## Slide 16

**Source line:** Source: fig_trackB_training_curves_v2.png (R4, N4 crop), fig_trackB_cv6.png (suptitle cropped) (71); gp_trackB_summary.csv

B2 · Track-B GP study: R4's LOO RMSE ratio is still 1.0 at n = 44 → 48 under v2 (non-monotone), N4 converges; the repeated-CV criterion (iv) per objective


•  Criterion (iv) (pooled 480 held-out points, 10 partitions × 6 folds): V1 house 0.981 / 0.698 (rms z just under the 0.7 bar), V1 v2 0.856 / 1.33, E1 v2 0.912 / 1.18, R4 house 0.865 / 1.33, R4 v2 0.852 / 1.44, N4 v2 0.908 / 1.19.
•  Posterior sd in Bj units (fig_trackB_uncertainty.png, not shown): R4 latent sd / Bj 0.15 in hull, 0.20 outside, 0.37 at the vertices, never above 1 (the bar is 4× its σc); N4 0.22 / 0.39 / 1.53 (max 1.85).
•  Left: training-size curves for the two new objectives (LOO RMSE ratio, NLPD, cov95 / n with the binomial 90 % region, inferred noise / σc); black = the selected arm.

**Notes:** Source: fig_trackB_training_curves_v2.png (R4, N4 crop), fig_trackB_cv6.png (suptitle cropped) (71); gp_trackB_summary.csv. Uncertainty numbers: TRACK_B_GP_BO.md §1.2 (asserted); CV: gp_trackB_summary.csv cv6_*. Figures: crop (R4, N4 columns + legend strip); fig_trackB_cv6.png with its clipped suptitle cropped off (y 55–572 px).

## Slide 17

**Source line:** Source: batch_size_E_summary.csv, _queue.csv, _calibration.csv; BATCH_SIZE_E.md §0, §2; fig_batch_size_mmB.png (b, c, d)

B3 · Batch-size study (70, EMULATOR): HV per PCM run is flat over q = 4–16 at 48 new runs (|Δ| ≤ 0.0034); one round reaches more with bigger q (0.872 → 0.974)


| q (mmB truth) | one round HV | 16 new runs | 48 new runs | Δ vs q = 8 at 48 | V1 regret after r1 (B) | core-h / round (fast / slow) | two arms: tasks / slots |
| 4 | 0.872 | 0.975 | 0.9964 | −0.0014 | 1.011 | 84 / 178 | 8 / 32 |
| 8 | 0.939 | 0.976 | 0.9978 | 0.0000 | 0.859 | 168 / 357 | 16 / 64 |
| 12 | 0.960 | — | 0.9975 | −0.0003 | 0.619 | 252 / 535 | 24 / 96 |
| 16 | 0.974 | 0.974 | 0.9978 | 0.0000 | 0.618 | 336 / 714 | 32 / 128 |

•  DECISION q = 12 on both arms (BO statistics ACCEPT WITH NOTES · budget / execution ACCEPT WITH NOTES); the executor's first pick was 16.
•  P(all 12 fast) 0.018 per arm; the round ends with its slowest task: wall 6.5 / 12.8 h; for a 02:00 submission 08:30 / 14:48.
•  q-scaled gates at 12: C2 cov95 ≤ 7, C3 n3 ≥ 4; the q = 8 constants would be disabled at q = 12 (false alarm 1.6e-08).
•  Prompt 21's 'batch 8' evidence was a smoke, not a study.

**Notes:** Source: batch_size_E_summary.csv, _queue.csv, _calibration.csv; BATCH_SIZE_E.md §0, §2; fig_batch_size_mmB.png (b, c, d). Table: batch_size_E_summary.csv (variant mmB: r1_hv_frac_mean, b16_hv_frac_mean, b48_hv_frac_mean, b48_delta_vs_q8_mean, pm_opt_V1_regret_B_r1_mean) and batch_size_E_queue.csv (coreh_per_round_fast / slow, tasks / slots two tracks, p_all_fast, round_wall_h). Title: |Δ| ≤ 0.0034 = the largest |b48_delta_vs_q8_mean| over both truths (BATCH_SIZE_E.md: '≤ 0.0034 … on either truth'); 0.872 → 0.974 = r1_hv_frac_mean at q = 4 and 16 on mmB (panel b). Decision, votes, first pick, smoke: BATCH_SIZE_E.md §0 / §3 (asserted). Figure: panels (b), (c), (d) cropped.

## Slide 18

**Source line:** Source: PROGRESS.md prompt 72 phases 1 / 2a / 2a.1 / 2b; plan AMENDMENT 2026-12-01; git log c1b1dd3..c98e8e1

B4 · Prompt 72 machinery (55 Part B): eleven D-items as code, 89 tests green, one review BLOCKER fixed before submission


•  Phase 1 (009f8af): per-arm overrides (objectives / configs / design space); Part B asserts + pre-flight per arm; q-general gates with C2 / C3 by q (D11); re-proposal rule with one re-optimisation and replicate slots (D4); replicate-C2 reading (D5); posterior-mean incumbents + knee (D6); HOLD_FOR_KAY after round 1 (D10); -w n on every qsub; idempotent grade; R3 / N3 / N1_off round flags (D9; via pool_row — the live pool_full_metrics.json lacks them); τres in the ledger (D8); cross-arm duplicate report (D7); real-loader ingest test on a fake __ALL__ wave; stale text (item 9); tests 54 → 64.
•  Phase 2a (3160241): q = 12, part B, seed_ids [0], hold_after_round 1; D1 E-D7 = 48; plan AMENDMENT 2026-12-01; arm A init + r1 proposal.
•  Phase 2a.1 (2dc012e, machinery-review BLOCKER): the array qsub had no -o, so the collector's job-log glob would miss, identity.txt never written, C1 '0 of 12' → FAILED_r1. Fix: -o waves/<wave> -j y + a row-count assert before -t 1-q; test evaluates the collector's own JOBLOG line. Tests 66.
•  Flock path (9dfae7e, b6b34d7, b2479f3): the CRC clone is a worktree (.git is a file) → git rev-parse --git-dir in the acquisition job, the collector template and the Python repo_lock.
•  Phase 2b (cce8a92): arm qnehvi_B = track B init (E1 · R4 · N4; configs from analysis/rts_rule_E/), pre-flight PASS, r1 proposal, D7 report (0 duplicates). Tests 89 green (methods_E + emulator + rts_rule_E).
•  Bot commits dbc0858 / 7bfd551: SUBMITTED markers after each qsub (16:15:43 / 17:07:41 -0500).

**Notes:** Source: PROGRESS.md prompt 72 phases 1 / 2a / 2a.1 / 2b; plan AMENDMENT 2026-12-01; git log c1b1dd3..c98e8e1. Every line: PROGRESS.md prompt 72 section (asserted snippets) and git log (SHAs asserted as ancestors of c98e8e1). '89 tests' is the PROGRESS claim ('Tests 89 green'), cited, not re-run at build (prompt 73 §7 item 8).

## Slide 19

**Source line:** Source: analysis/emulator_E/figs/fig_knee_committed.png (68; crop as deck 67 v1.2 B6); KNEE_UNCERTAINTY_E.md §1

B5 · Reference (deck 67 B6): on A's emulator all seven fronts share one knee vertex, 140+163+270+274 at pmax (1.711 TWh, $8,125.5M)


•  A's knee is non-dominated under all three truths (A, B, B′); B's K2 knee (110 on, 140 off) is dominated under A by 0.027 of A's front range (compare_AB_tables.md). A's r1 row 6 and B's r1 row 3 are these two knees; both are in flight.

**Notes:** Source: analysis/emulator_E/figs/fig_knee_committed.png (68; crop as deck 67 v1.2 B6); KNEE_UNCERTAINTY_E.md §1. Figure: byte copy of analysis/emulator_E/figs/fig_knee_committed.png with the suptitle cropped (as deck 67 v1.2 B6). Knee dominance: TRACK_B_GP_BO.md §3.2 (asserted).

## Slide 20

**Source line:** Source: waves/<wave>/{design_matrix,predictions}.csv; r1_table_E.py --json (at build); ledgers (τ_res, HV_0)

B6 · The two round-1 design tables in full: arm A 7 vertices (gain 98.7 τres), arm B 4 vertices + 8 on the 140=0/274=1 face (gain 8.1 τres; different rulers)


Arm A (V1, E1): 0/12 in hull; 163 at pmax 12/12, 270 10/12; gain 44 % of HV0

| # | u (110 … 274) | ΣMW | V1 TWh | E1 $M | v |
| 1 | .07 0 0 1 1 0 | 788 | 3.38 ± 0.09 | 8,086.7 ± 4.6 |  |
| 2 | 1 0 0 1 1 0 | 1,103 | 2.72 ± 0.10 | 8,104.9 ± 5.7 | Y |
| 3 | 0 1 .54 1 1 1 | 1,905 | 1.47 ± 0.09 | 8,135.9 ± 5.4 |  |
| 4 | 0 0 0 1 1 1 | 1,511 | 2.04 ± 0.05 | 8,116.7 ± 2.7 | Y |
| 5 | 0 1 0 1 1 0 | 1,015 | 2.97 ± 0.11 | 8,098.8 ± 6.3 | Y |
| 6 | 0 1 0 1 1 1 | 1,761 | 1.71 ± 0.09 | 8,125.5 ± 5.7 | Y |
| 7 | .22 1 .77 1 1 1 | 2,044 | 1.29 ± 0.09 | 8,149.1 ± 5.1 |  |
| 8 | 0 1 0 1 0 1 | 1,182 | 2.58 ± 0.10 | 8,109.3 ± 5.8 | Y |
| 9 | 0 0 0 1 1 .70 | 1,287 | 2.32 ± 0.05 | 8,113.1 ± 2.9 |  |
| 10 | 0 0 0 1 0 1 | 932 | 3.00 ± 0.11 | 8,098.2 ± 6.1 | Y |
| 11 | 0 0 0 1 1 0 | 764 | 3.44 ± 0.09 | 8,084.9 ± 5.0 | Y |
| 12 | 0 1 .25 1 1 1 | 1,827 | 1.59 ± 0.09 | 8,130.5 ± 5.4 |  |

Arm B: 0/12 in hull; 140 = 0, 274 = 1 on 12/12, 163 on 9/12; gain 39 %

| # | u (110 … 274) | ΣMW | E1 $M | R4 on/off | N4 line-h | v |
| 1 | 1 0 .41 1 1 1 | 1,960 | 8,144.2 ± 5.0 | 14,774 ± 104 | 3,834 ± 57 |  |
| 2 | 1 0 1 0 1 1 | 1,932 | 8,150.1 ± 6.5 | 14,815 ± 112 | 3,659 ± 74 | Y |
| 3 | 1 0 0 1 1 1 | 1,849 | 8,134.2 ± 5.7 | 14,843 ± 107 | 4,039 ± 67 | Y |
| 4 | 0 0 .46 1 .17 1 | 1,154 | 8,113.3 ± 3.9 | 14,854 ± 96 | 4,647 ± 45 |  |
| 5 | 0 0 1 1 1 1 | 1,779 | 8,133.2 ± 4.4 | 14,838 ± 105 | 4,113 ± 60 | Y |
| 6 | 0 0 0 1 .11 1 | 996 | 8,102.8 ± 5.4 | 14,928 ± 108 | 4,823 ± 69 |  |
| 7 | 0 0 .68 1 .34 1 | 1,311 | 8,122.6 ± 3.0 | 14,810 ± 89 | 4,470 ± 33 |  |
| 8 | 1 0 .95 1 1 1 | 2,103 | 8,154.3 ± 5.5 | 14,757 ± 108 | 3,637 ± 70 |  |
| 9 | .52 0 .67 1 .67 1 | 1,674 | 8,145.1 ± 2.0 | 14,713 ± 82 | 4,051 ± 20 |  |
| 10 | 1 0 0 0 1 1 | 1,664 | 8,129.9 ± 6.4 | 14,865 ± 110 | 4,169 ± 70 | Y |
| 11 | 1 0 .48 0 1 1 | 1,792 | 8,140.8 ± 6.0 | 14,810 ± 107 | 3,892 ± 64 |  |
| 12 | 0 0 .02 1 1 1 | 1,515 | 8,117.0 ± 2.6 | 14,938 ± 87 | 4,490 ± 31 |  |

Predicted HV gain (posterior means added at R): A 4.41e13 = 98.7 τres (44 % of HV0 1.00918e14); B 7.54e12 = 8.1 τres (39 % of HV0 1.91735e13); τres A 4.474e11, B 9.327e11 (report-only rulers in different HV units — not comparable across arms). Distance to the 48 starts: A 0.39–0.82 u, B 0.38–0.94 u; min pairwise distance A 0.070 / B 0.277 u; 0 cross-arm duplicates (nearest B12 ↔ A4 at 0.017 u). qNEHVI 6.9 s (A) / 34.8 s (B). u = 1 means pmax; ΣMW from design_matrix.csv pem_mw. 'v' = exact box vertex.

**Notes:** Source: waves/<wave>/{design_matrix,predictions}.csv; r1_table_E.py --json (at build); ledgers (τ_res, HV_0). r1_table_E.py --json at build (u, vertex, hull, predicted gain, τ_res ratio), cross-checked against design_matrix.csv / predictions.csv; ΣMW printed from pem_mw (A row 9 = 1,286.52 → 1,287). 163-at-pmax for B = 9/12 from the design matrix (the plan amendment's arm-B paragraph says 10 of 12).

## Slide 21

**Source line:** Source: waves/<wave>/SUBMITTED; git %ci of dbc0858 / 7bfd551; round_records.json proposed_at; admin PROGRESS (qstat; frozen)

B7 · CRC submission record: two arrays of 12 tasks, two collectors held on them, times from git and qstat


| arm | wave | proposed (UTC → EST) | array JID (12 tasks) | collector JID | SUBMITTED marker commit (git %ci) | nodes (qstat, admin PROGRESS) |
| A: qnehvi (V1, E1) | methods_E_qnehvi_s0_r1 | 19:57:35 → 14:57 EST | 1845252 | 1845253 | dbc0858 · 2026-11-30 16:15:43 -0500 | all started 16:15:41 on d12chas350/348 + d32cepyc128, 4 slots each |
| B: qnehvi_B (E1, R4, N4) | methods_E_qnehviB_s0_r1 | 22:00:08 → 17:00 EST | 1845459 | 1845460 | 7bfd551 · 2026-11-30 17:07:41 -0500 | all started on d32cepyc127 |

•  SUBMITTED markers committed 16:15 / 17:07 EST 11-30 (qsub in the same minute): the arrays started within the marker's minute (A 16:15:41 per qstat). Before submission: 72 integrated into tx123; check-env PASS; dry-run showed exactly array + collector; CRC clone synced to 7d45cf3 after the 71 fix commit.
•  Landing window 21:30–05:00 EST; first A run landed ≈ 20:55 EST (≈ 4 h 40 min after the 16:15 start; strategy-session poll — an earlier draft said 21:55, a UTC/EST slip). Collector writes extracts/<wave>/COLLECTED; then `acquire_E.py run --arm <arm> --seed 0 --round 1 --no-submit --no-push` grades r1 and proposes r2 under HOLD_FOR_KAY.
•  Stop now: `touch analysis/methods_E/<arm>/s0/STOP` on the CRC clone, then qdel the lane's JIDs (ROUND_LOG.md header).
•  Date labels: both arms' ROUND_LOG.md headers cite 'AMENDMENT 2026-11-30, PROVISIONAL' and the plan's arm-B paragraph says 'local, 2026-12-01', while the plan block is 'AMENDMENT 2026-12-01' and arm B's proposal is stamped 2026-11-30 22:00:08 UTC (17:00 EST; commit cce8a92 17:01 −0500) — inconsistencies, cited.

**Notes:** Source: waves/<wave>/SUBMITTED; git %ci of dbc0858 / 7bfd551; round_records.json proposed_at; admin PROGRESS (qstat; frozen). JIDs: SUBMITTED markers (asserted); times: round_records.json proposed_at (UTC) and git %ci (-0500); node lines: admin PROGRESS 11-30 entries (external; frozen in external_snippets.json). 20:55 = 16:15:43 + 4 h 40 min (prompt 73 §7 item 3, strategy poll). This deck used no ssh and read no extracts.

## Slide 22

**Source line:** Source: qnehvi_B/s0/{ledger,round_records}.json + ROUND_LOG.md; waves/…qnehviB_s0_r1/predictions.csv; extracts/…/wallclock.csv

B8 (1/2) · Arm B round 1 landed 22:20 EST: 12 of 12 in 4.6–4.9 h; HV gain 6.33 τres = 78 % of predicted; in band E1 11/12 · R4 10/12 · N4 7/12 → C2 REVIEW on N4


| # | u (110 … 274) | ΣMW | E1 $M pred→obs (z) | R4 on/off pred→obs (z) | N4 line-h pred→obs (z) |
| 1 | 1 0 .41 1 1 1 | 1,960 | 8,144.2→8,150.7 (+1.29) | 14,774→14,808 (+0.32) | 3,834→3,695 (−2.45) |
| 2 | 1 0 1 0 1 1 | 1,932 | 8,150.1→8,148.5 (−0.24) | 14,815→14,781 (−0.30) | 3,659→3,754 (+1.28) |
| 3 | 1 0 0 1 1 1 | 1,849 | 8,134.2→8,136.3 (+0.37) | 14,843→14,746 (−0.90) | 4,039→3,999 (−0.60) |
| 4 | 0 0 .46 1 .17 1 | 1,154 | 8,113.3→8,110.3 (−0.78) | 14,854→15,121 (+2.79) | 4,647→4,786 (+3.10) |
| 5 | 0 0 1 1 1 1 | 1,779 | 8,133.2→8,132.6 (−0.13) | 14,838→14,943 (+1.00) | 4,113→4,088 (−0.41) |
| 6 | 0 0 0 1 .11 1 | 996 | 8,102.8→8,094.5 (−1.55) | 14,928→15,255 (+3.02) | 4,823→4,960 (+1.99) |
| 7 | 0 0 .68 1 .34 1 | 1,311 | 8,122.6→8,120.8 (−0.60) | 14,810→14,956 (+1.64) | 4,470→4,548 (+2.37) |
| 8 | 1 0 .95 1 1 1 | 2,103 | 8,154.3→8,161.7 (+1.33) | 14,757→14,701 (−0.52) | 3,637→3,523 (−1.63) |
| 9 | .52 0 .67 1 .67 1 | 1,674 | 8,145.1→8,144.1 (−0.45) | 14,713→14,758 (+0.55) | 4,051→4,076 (+1.24) |
| 10 | 1 0 0 0 1 1 | 1,664 | 8,129.9→8,125.1 (−0.74) | 14,865→15,004 (+1.26) | 4,169→4,291 (+1.74) |
| 11 | 1 0 .48 0 1 1 | 1,792 | 8,140.8→8,140.0 (−0.13) | 14,810→14,698 (−1.05) | 3,892→4,004 (+1.76) |
| 12 | 0 0 .02 1 1 1 | 1,515 | 8,117.0→8,111.8 (−1.99) | 14,938→15,037 (+1.14) | 4,490→4,566 (+2.42) |

Calibration at q = 12 (ledger): E1 rms z 0.99, mean z −0.30, 11/12 inside the 95 % band, 0 with |z| > 3 · R4 rms z 1.48, mean z 0.75, 10/12 inside the 95 % band, 1 with |z| > 3 · N4 rms z 1.91, mean z 0.90, 7/12 inside the 95 % band, 1 with |z| > 3. Gates: C2 cov95 ≤ 7 → fired on N4 (REVIEW only); C3 n|z| > 3 ≥ 4 → not reached. Guardrails R3 / N3 / N1_off: no flag; SUSPECT 0; no HALT.
HV at R: 1.9173e+13 → 2.5081e+13 (n = 60); realized gain 5.91e+12 = 6.33 τres vs predicted 7.54e+12 = 8.1 τres (78 %). New bests: E1 row 6 $8094.5M = $13.1M below the start ideal $8107.6M; N4 row 8 3,523 = 254 below the start ideal 3,777. Timeline: tasks started 17:08 EST, last ended 22:02, COLLECTED committed 22:20 (af914e2), graded + r2 proposed 22:22 (c464859).
BO review of arm B r1 (11-30; the reviewer's reading): N4's miss is a mean-shift from over-smoothness, not band width — lengthscales 5.3–7.4 u on sites 110/140/146/163, extrapolated into the u_110 = 0 corner the starts never sampled (2/48 with u_110, u_140 < 0.2): the five u_110 = 0 rows average N4 z +1.9, the six u_110 = 1 rows ≈ +0.0. R4's miss is rows 4 and 6 (+327 on/offs at the lowest-MW design, 996 MW); the other ten have rms z 0.96 (reviewer: 0.95). 12 of 12 r1 designs enter the r2 non-dominated set. Full text and the recommendation: notes, slide 10. Prompt 74 ran criterion (iv) at n = 60: FAIL for R4 and N4 (B9).

**Notes:** Source: qnehvi_B/s0/{ledger,round_records}.json + ROUND_LOG.md; waves/…qnehviB_s0_r1/predictions.csv; extracts/…/wallclock.csv. Observed = round_records.json r1 'realized' (collected pool rows; = ROUND_LOG incumbents 'observed'); predicted = predictions.csv; z recomputed; rms z / mean z / cov95 / n|z|>3 asserted equal to the ledger calibration block (ASSERTIONS.md). Gain, τ_res ratio, flags, C2/C3: ledger entry round 1. Start ideals: rts_criteria_E_candidates.csv y_min. Times: wallclock.csv epochs (America/New_York) and git %ci of the COLLECTED / graded bot commits. BO review of arm B r1 (11-30; the reviewer's reading, not a file): "N4's miss is a mean-shift from over-smoothness, not band width: the v2 fit's lengthscales of 5.3–7.4 u on sites 110/140/146/163 make the GP treat those sites as near-irrelevant and extrapolate the interior trend with small sd into the u_110 = 0 corner that the Sobol starts never sampled (2/48 starts with u_110, u_140 < 0.2); the five u_110 = 0 rows average z +1.9, the six u_110 = 1 rows ≈ 0, and the largest |z| sit on the smallest sd — over-confidence, not noise (no replicates; §A.3 mechanism excluded). R4's miss is two rows (4, 6; +327 on/offs at the lowest-MW design, 996 MW); the other ten have rms z 0.95. The search worked (gain 0.78 of predicted; new bests E1 and N4 ×3; all 12 r1 designs enter the r2 non-dominated set); the n = 60 refit absorbed the shift as noise (N4 noise 0.49 → 0.87 σ_c), not as mean structure. Recommendation: CONTINUE to r2 with C2 recorded, after running criterion (iv) CV at n = 60 for R4 and N4 (manual, minutes); r2 gate: N4 ≥ 10/12 in band and |z_N4| < 2 on r2 rows 3/4; a second N4 ≤ 7/12, or R4 CV rms z > 1.3 with coverage < 0.85, → STOP before r3 for a refit with tighter lengthscale priors or a 110 × 270 interaction term." The checkable numbers (mean z +1.9 over the five u_110 = 0 rows, ≈ 0 over the six u_110 = 1 rows, +327 on/offs at 996 MW, rms z over the other ten R4 rows, lengthscales 5.3–7.4 u, r1 designs in the r2 non-dominated set, 2 of 48 starts) are recomputed at build and logged beside the reviewer's values in ASSERTIONS.md (the file value is what the slides print).

## Slide 23

**Source line:** Source: qnehvi_B/s0/round_records.json (r2), HOLD_FOR_KAY_r2.md; waves/…qnehviB_s0_r2/{design_matrix,predictions}.csv, HOLD marker

B8 (2/2) · Arm B round 2 proposed on n = 60 and HELD (HOLD_FOR_KAY): 12 designs, 4 exact vertices; refit noise / σc E1 0.62, N4 0.87


| # | u (110 … 274) | ΣMW | E1 $M pred ± sd | R4 on/off pred ± sd | N4 line-h pred ± sd | v |
| 1 | 1 0 0 0 .07 1 | 1,128 | 8,102.5 ± 4.5 | 15,016 ± 110 | 4,779 ± 75 |  |
| 2 | 1 0 0 1 .29 1 | 1,436 | 8,120.1 ± 3.8 | 14,933 ± 104 | 4,434 ± 62 |  |
| 3 | 1 0 .17 1 1 1 | 1,895 | 8,142.7 ± 0.3 | 14,787 ± 75 | 3,865 ± 12 |  |
| 4 | 1 0 .62 1 1 1 | 2,016 | 8,156.0 ± 0.3 | 14,724 ± 75 | 3,610 ± 13 |  |
| 5 | .73 .12 .61 .46 .86 1 | 1,773 | 8,151.1 ± 1.2 | 14,690 ± 76 | 3,900 ± 22 |  |
| 6 | 1 0 0 1 1 0 | 1,103 | 8,102.6 ± 5.4 | 15,035 ± 111 | 4,776 ± 85 | Y |
| 7 | 0 0 1 0 1 1 | 1,593 | 8,128.6 ± 4.7 | 14,926 ± 109 | 4,215 ± 72 | Y |
| 8 | 0 0 .48 0 1 1 | 1,454 | 8,122.0 ± 4.0 | 14,916 ± 102 | 4,441 ± 60 |  |
| 9 | 1 0 0 0 .27 1 | 1,241 | 8,111.0 ± 3.9 | 14,979 ± 104 | 4,627 ± 64 |  |
| 10 | .49 0 .50 0 1 1 | 1,624 | 8,135.1 ± 2.2 | 14,797 ± 87 | 4,190 ± 33 |  |
| 11 | 1 0 0 1 0 1 | 1,270 | 8,107.6 ± 4.9 | 15,005 ± 113 | 4,706 ± 78 | Y |
| 12 | 0 1 1 0 1 1 | 1,844 | 8,141.3 ± 5.1 | 14,917 ± 112 | 3,864 ± 78 | Y |

Proposed 03:22:22 UTC = 22:22 EST on the n = 60 refit (acq seed 20261008, qNEHVI 41.7 s); refit LOO rms z E1 1.03 · R4 1.01 · N4 1.04. Re-proposal radius 0.05 u: no re-optimisation, no replicate slots; cross-arm duplicates 0.
HOLD (D10): `submit_ready_E.sh` submits nothing for this lane while `s0/HOLD_FOR_KAY_r2.md` and the wave's `HOLD_FOR_KAY` marker exist; the array exits 1 on the marker. Release = Kay: `git mv` the lane file to `HOLD_r2_RELEASED.md`, `git rm` the wave marker, commit, push, record the decision in PROGRESS.md, then `submit_ready_E.sh --no-hold`.
Against decision row (2): (i) E1 11/12 pass, R4 10/12 pass, N4 7/12 FAIL; (ii) 0.78 PASS; (iii) R4 refit criterion (iv) at n = 60: RUN — FAIL for R4 and N4 (prompt 74, B9) → B stays HELD; the BO reviewer's CONTINUE was conditional on (iv) and does not hold.

**Notes:** Source: qnehvi_B/s0/round_records.json (r2), HOLD_FOR_KAY_r2.md; waves/…qnehviB_s0_r2/{design_matrix,predictions}.csv, HOLD marker. Designs: round_records.json round 2 designs_u (asserted 12 × 6) and the r2 wave's design_matrix.csv (pem_mw); predictions: that wave's predictions.csv; fit_info / loo_rms_z / qnehvi_seconds / acq_seed: the round-2 record; HOLD mechanics and release: HOLD_FOR_KAY_r2.md (asserted). Nothing here was submitted.

## Slide 24

**Source line:** Source: analysis/rts_rule_E/cv6_n60_B.{csv,md}, cv6_n60_B_points.csv, figs/fig_cv6_n60_B.png (prompt 74, tx123 f9e1756)

B9 · Criterion (iv) at n = 60 for arm B (prompt 74): no committed definition passes — R4 house cov 0.878 / rms z 1.21, N4 v2 0.898 / 1.22; the 12 r1 rows are the problem


| objective · fit | role | cov95 | rms z | r1 cov | r1 rms z | n0 cov | (iv) |
| R4 · house | committed | 0.878 | 1.21 | 0.792 | 1.50 | 0.900 | FAIL |
| N4 · v2 | committed | 0.898 | 1.22 | 0.633 | 1.99 | 0.965 | FAIL |
| E1 · v2 | control | 0.890 | 1.24 | 0.975 | 0.94 | 0.869 | FAIL |
| N4 · v2tight | diagnostic | 0.900 | 1.20 | 0.642 | 1.94 | 0.965 | PASS (on bar) |

•  The E1 v2 control also fails (0.890 / 1.24; its r1 rows are fine, 0.975): part of the shift is the harder fold geometry at n = 60 (10 held out, 50 trained).
•  N4 tighter-prior diagnostic: 0.900 = 540 vs 539 of 600 covered — one point, on the bar; not a commit candidate.

•  The 12 r1 rows are the problem, not the 48 starts: N4 v2 covers 0.965 of the n0 held-out points but 0.633 of the r1 points (rms z 1.99, max |z| 4.59); R4 house r1 coverage 0.792, rms z 1.50; r1 run_index 1 (u = 1, 0, .41, 1, 1, 1) has z −2.8 to −4.6 in every partition (mean −3.5).
•  N4 lengthscales shorten from n = 48 to 60 (geomean 4.54 → 3.63 u; site 140 7.43 → 5.32) and the inferred noise rises 5.1 → 9.1 line-h: the model is adjusting to a region (274 = pmax, 140 = 0, 163 mostly 1) that the Sobol starts cover thinly. LOO at n = 60 is in band for all.
•  Consequence for row (2)(iii): FAIL → B's r2 stays HOLD_FOR_KAY; the reviewer's CONTINUE was conditional on (iv) and does not hold. A tighter prior does not recover coverage; next: more starts in the r1 region or a 110 × 270 term (reviewer).

**Notes:** Source: analysis/rts_rule_E/cv6_n60_B.{csv,md}, cv6_n60_B_points.csv, figs/fig_cv6_n60_B.png (prompt 74, tx123 f9e1756). Table: cv6_n60_B.csv (cv6_cov95, cv6_rms_z, r1_cov95, r1_rms_z, n0_cov95, pass_iv; 10 partitions × 6 folds × 10 held out = 600 points; numpy default_rng(71)); lengthscales / noise: ls_u_*_n48 / _n60, noise_sd_raw_n48 / _n60; run_index 1: cv6_n60_B_points.csv (key methods_E_qnehviB_s0_r1:1, 10 partitions, mean z asserted ≈ −3.5); readings: cv6_n60_B.md §Reading (asserted). Figure: byte copy of figs/fig_cv6_n60_B.png.

## Slide 25

**Source line:** Source: qnehvi/s0/{ledger,round_records}.json + ROUND_LOG.md; waves/…qnehvi_s0_r1/predictions.csv; extracts/…/wallclock.csv

B10 (1/2) · Arm A round 1 landed 03:06 EST: 12 of 12 in 4.7–10.5 h; HV gain 102 τres = 103 % of predicted; in band V1 9/12 · E1 10/12 → no C2


| # | u (110 … 274) | ΣMW | V1 TWh pred→obs (z) | E1 $M pred→obs (z) |
| 1 | .07 0 0 1 1 0 | 788 | 3.38→3.65 (+3.16) | 8,086.7→8,085.4 (−0.28) |
| 2 | 1 0 0 1 1 0 | 1,103 | 2.72→2.88 (+1.67) | 8,104.9→8,099.4 (−0.97) |
| 3 | 0 1 .54 1 1 1 | 1,905 | 1.47→1.44 (−0.35) | 8,135.9→8,146.0 (+1.88) |
| 4 | 0 0 0 1 1 1 | 1,511 | 2.04→2.05 (+0.31) | 8,116.7→8,110.6 (−2.28) |
| 5 | 0 1 0 1 1 0 | 1,015 | 2.97→3.08 (+1.03) | 8,098.8→8,094.5 (−0.69) |
| 6 | 0 1 0 1 1 1 | 1,761 | 1.71→1.62 (−1.03) | 8,125.5→8,129.0 (+0.62) |
| 7 | .22 1 .77 1 1 1 | 2,044 | 1.29→1.32 (+0.37) | 8,149.1→8,162.7 (+2.65) |
| 8 | 0 1 0 1 0 1 | 1,182 | 2.58→2.70 (+1.17) | 8,109.3→8,101.3 (−1.38) |
| 9 | 0 0 0 1 1 .70 | 1,287 | 2.32→2.36 (+0.92) | 8,113.1→8,109.0 (−1.41) |
| 10 | 0 0 0 1 0 1 | 932 | 3.00→3.30 (+2.69) | 8,098.2→8,087.5 (−1.74) |
| 11 | 0 0 0 1 1 0 | 764 | 3.44→3.72 (+3.13) | 8,084.9→8,082.1 (−0.56) |
| 12 | 0 1 .25 1 1 1 | 1,827 | 1.59→1.53 (−0.65) | 8,130.5→8,137.8 (+1.34) |

Calibration at q = 12 (ledger): V1 rms z 1.71, mean z 1.03, 9/12 inside the 95 % band, 2 with |z| > 3 · E1 rms z 1.49, mean z −0.23, 10/12 inside the 95 % band, 0 with |z| > 3. Gates: C2 cov95 ≤ 7 → not fired; C3 n|z| > 3 ≥ 4 → not reached. Guardrails R3 / N3 / N1_off: no flag; SUSPECT 0; no HALT.
HV at R: 1.0092e+14 → 1.4659e+14 (n = 60); realized gain 4.57e+13 = 102.07 τres vs predicted 4.41e+13 = 98.7 τres (103 %). New bests: V1 row 7 1.325 TWh = 0.084 TWh below the start ideal 1.409 TWh; E1 row 11 $8082.1M = $25.5M below the start ideal $8107.6M. Timeline: tasks started 16:15 EST, last ended 02:47, COLLECTED committed 03:06 (bee81ff), graded + r2 proposed 05:01 (7d45cf3).
Posterior-mean front after r1 (ROUND_LOG r2 incumbents): 14 designs = all 12 r1 designs + n0_E:14, n0_E:37; r1 row 7 (the new best V1) is its lowest-V1 end. The K1+K2 knee moved from n0_E:17 (pre-round GP) to r1 row 4 = 163+270+274 at pmax (1,511 MW; V1 2.057 TWh / E1 $8,110.6M) — one round, one lane; the 68 emulator knee was 140+163+270+274. Rows 1 and 11 (163+270 only, 274 = 0): observed curtailment above the prediction (V1 z +3.16 / +3.13); A's best E1 $8,082.1M is $12.4M below arm B's r1 best. Timeline: the six runs on the slow group ended 02:47 EST.

**Notes:** Source: qnehvi/s0/{ledger,round_records}.json + ROUND_LOG.md; waves/…qnehvi_s0_r1/predictions.csv; extracts/…/wallclock.csv. Observed = round_records.json r1 'realized' (collected pool rows; = ROUND_LOG incumbents 'observed'); predicted = predictions.csv; z recomputed; rms z / mean z / cov95 / n|z|>3 asserted equal to the ledger calibration block (ASSERTIONS.md). Gain, τ_res ratio, flags, C2/C3: ledger entry round 1. Start ideals: rts_criteria_E_candidates.csv y_min. Times: wallclock.csv epochs (America/New_York) and git %ci of the COLLECTED / graded bot commits.

## Slide 26

**Source line:** Source: qnehvi/s0/round_records.json (r2), HOLD_FOR_KAY_r2.md; waves/…qnehvi_s0_r2/{design_matrix,predictions}.csv, HOLD marker

B10 (2/2) · Arm A round 2 proposed on n = 60 and HELD (HOLD_FOR_KAY): 12 designs, 4 exact vertices; refit noise / σc E1 0.72


| # | u (110 … 274) | ΣMW | V1 TWh pred ± sd | E1 $M pred ± sd | v |
| 1 | 0 .39 0 1 1 1 | 1,608 | 1.85 ± 0.03 | 8,120.1 ± 1.0 |  |
| 2 | 1 .44 .34 .75 1 1 | 2,003 | 1.33 ± 0.06 | 8,152.5 ± 3.8 |  |
| 3 | 1 0 0 1 1 1 | 1,849 | 1.63 ± 0.09 | 8,129.7 ± 5.8 | Y |
| 4 | 0 0 0 0 0 1 | 746 | 3.56 ± 0.10 | 8,085.4 ± 5.0 | Y |
| 5 | 1 .02 .35 1 1 1 | 1,948 | 1.46 ± 0.08 | 8,142.2 ± 5.0 |  |
| 6 | 1 1 .53 .13 1 1 | 2,080 | 1.28 ± 0.07 | 8,157.5 ± 4.1 |  |
| 7 | 0 0 0 1 .07 1 | 973 | 3.18 ± 0.03 | 8,091.1 ± 0.6 |  |
| 8 | 1 1 0 .38 1 1 | 1,985 | 1.45 ± 0.09 | 8,145.2 ± 5.1 |  |
| 9 | 0 .62 0 1 1 1 | 1,666 | 1.75 ± 0.03 | 8,124.4 ± 1.0 |  |
| 10 | 1 .47 .46 .85 1 1 | 2,063 | 1.27 ± 0.06 | 8,157.7 ± 3.8 |  |
| 11 | 0 1 0 0 1 0 | 830 | 3.39 ± 0.09 | 8,088.1 ± 4.7 | Y |
| 12 | 1 0 0 0 0 1 | 1,085 | 2.82 ± 0.10 | 8,100.7 ± 5.7 | Y |

Proposed 10:01:38 UTC = 05:01 EST on the n = 60 refit (acq seed 20261008, qNEHVI 7.5 s); refit LOO rms z V1 0.69 · E1 1.04. Re-proposal radius 0.05 u: no re-optimisation, no replicate slots; cross-arm duplicates 0.
HOLD (D10): `submit_ready_E.sh` submits nothing for this lane while `s0/HOLD_FOR_KAY_r2.md` and the wave's `HOLD_FOR_KAY` marker exist; the array exits 1 on the marker. Release = Kay: `git mv` the lane file to `HOLD_r2_RELEASED.md`, `git rm` the wave marker, commit, push, record the decision in PROGRESS.md, then `submit_ready_E.sh --no-hold`.
Against decision row (2): (i) V1 9/12 pass, E1 10/12 pass; (ii) 1.03 PASS; (iii) does not apply to arm A.

**Notes:** Source: qnehvi/s0/round_records.json (r2), HOLD_FOR_KAY_r2.md; waves/…qnehvi_s0_r2/{design_matrix,predictions}.csv, HOLD marker. Designs: round_records.json round 2 designs_u (asserted 12 × 6) and the r2 wave's design_matrix.csv (pem_mw); predictions: that wave's predictions.csv; fit_info / loo_rms_z / qnehvi_seconds / acq_seed: the round-2 record; HOLD mechanics and release: HOLD_FOR_KAY_r2.md (asserted). Nothing here was submitted.

## Slide 27

**Source line:** Source: git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections

Appendix A (1/3): process log — SHA · commit time (git %ci, 2026, EST) · subject · review / event; oldest first


| SHA | time (git %ci) | subject | review / event |
| 240fc95 | 11-30 13:45:46 | 67 v1.2: backup slides B6 knee, B7 GP uncertainty | 67 v1.2 deck (68 figures) |
| 8ec3817 | 11-30 14:57:53 | 69: track B objective vector by RTS-GMLC criteria (PROVISIONAL) | 69 stage 1 |
| 0a2afbc | 11-30 14:57:53 | 69: track B stage 2 — §4 comparison with track A, HV, design_space_… | 69 stage 2 |
| 46e30d0 | 11-30 14:57:53 | 69: acceptance fixes (co-equal readings, R6 headroom, location cont… | 69 acceptance: stats · audience ACCEPT WITH NOTES, power systems REJECT → B′ |
| b1e0c5b | 11-30 14:59:24 | 70: batch-size study on the ERCOT emulator | 70 study (first pick q = 16) |
| 73f0cad | 11-30 14:59:24 | 70: acceptance fixes (resolution wording, q = 12 equal-information … | 70 acceptance ×2 ACCEPT WITH NOTES → q = 12 |
| 009f8af | 11-30 16:09:40 | 72 phase 1: 55 Part B machinery (per-arm overrides, q-general gates… | 72 phase 1 (tests 54 → 64) |

**Notes:** Source: git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections. SHAs and times: git log on ercot/tx123 (19 commits c1b1dd3..c98e8e1; all asserted). Review labels: admin PROGRESS 11-30 entries and the prompts' v1 → v1.1 review headers (asserted, external snippets frozen).

## Slide 28

**Source line:** Source: git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections

Appendix A (2/3): process log — SHA · commit time (git %ci, 2026, EST) · subject · review / event; oldest first


| SHA | time (git %ci) | subject | review / event |
| 3160241 | 11-30 16:09:40 | 72 phase 2a: q = 12, E-D7 = 48 (PROVISIONAL), plan amendment, arm A… | 72 phase 2a: arm A r1 — BO stats GO |
| 2dc012e | 11-30 16:09:40 | 72 phase 2a.1: array -o/-j y so the collector finds the job logs (B… | 72 2a.1: machinery review NO-GO → BLOCKER fixed |
| abda3c5 | 11-30 16:12:08 | 70: pin the batch-size study baseline (q 8, cap 4, five seeds, EMUL… |  |
| bb5dae7 | 11-30 16:12:42 | 70: test compares the arms copy against the pinned study baseline |  |
| 9dfae7e | 11-30 16:14:04 | 72: flock path via git rev-parse --git-dir (the CRC clone is a work… |  |
| b6b34d7 | 11-30 16:14:47 | 72: flock path via git rev-parse --git-dir in the acquisition job a… |  |
| dbc0858 | 11-30 16:15:43 | ercot-bot: methods_E SUBMITTED markers (1) | ARM A SUBMITTED (bot) |

**Notes:** Source: git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections. SHAs and times: git log on ercot/tx123 (19 commits c1b1dd3..c98e8e1; all asserted). Review labels: admin PROGRESS 11-30 entries and the prompts' v1 → v1.1 review headers (asserted, external snippets frozen).

## Slide 29

**Source line:** Source: git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections

Appendix A (3/3): process log — SHA · commit time (git %ci, 2026, EST) · subject · review / event; oldest first


| SHA | time (git %ci) | subject | review / event |
| 2363c87 | 11-30 16:57:44 | 71: track B (and B′) GPs + emulator BO + A-vs-B comparison (PROVISI… | 71 — acceptance ×2 ACCEPT WITH NOTES |
| b2479f3 | 11-30 16:59:06 | 72: Python repo_lock via git rev-parse --git-dir (same flock file a… |  |
| cce8a92 | 11-30 17:01:34 | 72 phase 2b: arm qnehvi_B (track B = E1 · R4 · N4, PROVISIONAL) ini… | 72 phase 2b: arm B r1 — BO review GO (89 tests) |
| 7bfd551 | 11-30 17:07:41 | ercot-bot: methods_E SUBMITTED markers (1) | ARM B SUBMITTED (bot) |
| c98e8e1 | 11-30 17:09:59 | 71: acceptance fixes (random floor for the cross-evaluation, R4 sea… | 71 acceptance fixes (random floor etc.) |

Pre-execution reviews: 68: 0 (strategy look); 69: 3 (GP/statistics · power systems · exec-feasibility); 70: 3 (BO statistics · audience · CRC/exec); 71: 2 (execution feasibility · GP/BO statistics); 72: 2 (CRC/SGE execution · BO machinery) + 1 proposal review per arm + 1 machinery review. Acceptance: 69: 3 readings; 70: 2; 71: 2. At least three rate-limit interruptions (two strategy handoffs, the 71 executor); executors resumed from saved state. All times are git commit times (-0500); the admin board's '12-01 hh:xx' labels are the strategy session's own clock and are not used here.

**Notes:** Source: git log --format='%h %ci %s' c1b1dd3..c98e8e1; reviews: admin PROGRESS 11-30 (frozen); prompts 69–72 review sections. SHAs and times: git log on ercot/tx123 (19 commits c1b1dd3..c98e8e1; all asserted). Review labels: admin PROGRESS 11-30 entries and the prompts' v1 → v1.1 review headers (asserted, external snippets frozen).

## Slide 30

**Source line:** Source: EMULATOR_BO.md §8; plan AMENDMENT 2026-12-01 (D1–D11); PROGRESS.md prompt 72 phases; admin PROGRESS (check-env)

Appendix B: the 55 Part B checklist (EMULATOR_BO.md §8, 13 items) after prompt 72 — all 13 closed, six of them PROVISIONALLY (D-items)


DONE

1. Zero-site fix + real-loader ingest test — b2b2142 (66); ingest test on a fake __ALL__ wave (72 phase 1)

DONE (PROV.)

2. Duplicate rule; idempotent grade; commit before propose — D4 radius 0.05 u, re-optimise once; grade refuses a graded round

DONE

3. Fit v2 in qnehvi_E per fit_definition; convergence flag — 36b74b7 hook (66 §A.6); fit_info per round record

DONE

4. New committed_configs.json under fit v2; dry run rerun — 240bde1 (54 v2); 66 committed block

DONE (PROV.)

5. E-D7 decided in committed_configs.json — D1: E-D7_decided = 48 in both configs (Kay 11-30; PI to ratify)

DONE (PROV.)

6. E-D5 amendment appended; README wording — AMENDMENT 2026-12-01 E-D5 line; README (72 phase 1)

DONE (PROV.)

7. arms_E.json complete (part B; R3 / N3 / N1_off wired) — part B, q 12; D9 round flags via pool_row (72 phase 1 / 2a)

DONE

8. τres written into the ledger — D8: ledger tau_res A 4.474e11, B 9.327e11

DONE

9. Stale README / runbook text (M = 4, 'pairwise distinct') — 72 phase 1 item 9 (README, runbook, submit_ready_E.sh)

DONE (not re-run)

10. dry_round_E.py aligned; tests for the c7576a6 branches — 72 phase 1: aligned, not re-run (25 min); refusal tests

DONE

11. Real-loader ingest test on a fake __ALL__ wave — test_real_loader_ingest_fake_all_wave_from_one_n0_run PASS

DONE (DEFERRED)

12. Kay's decision on cross-lane duplicate runs — D7: both arms run in full, duplicates reported (0 found); one lane per arm (D2)

DONE

13. CRC: --check-env, GAP_DECISION.json, --dry-run, one lane first — check-env PASS; dry-run = array + collector; one lane per arm (D2)

**Notes:** Source: EMULATOR_BO.md §8; plan AMENDMENT 2026-12-01 (D1–D11); PROGRESS.md prompt 72 phases; admin PROGRESS (check-env). Items 1–13 from EMULATOR_BO.md §8 (asserted header + item 13); closure evidence: plan AMENDMENT 2026-12-01 D-items and PROGRESS.md prompt 72 phase 1 / 2a / 2a.1 / 2b lines (asserted). 'PROV.' = closed by Kay's 11-30 overnight instruction, PI to ratify; item 10's dry round was aligned but not re-run (25 min); item 12 deferred by D7 (both arms run in full; 0 duplicates found).

## Slide 31

**Source line:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## ')

Appendix C (1/5): ERCOT_BO_PLAN.md AMENDMENT 2026-12-01, verbatim


## AMENDMENT 2026-12-01 (PROVISIONAL — Kay's 11-30 overnight instruction; PI to ratify): first real round (prompt 72; appendable, §10)
**What had been seen.** Everything up to AMENDMENT 2026-11-24b, the 66 emulator dry run (EMULATOR_BO.md §7–§8), the 68 knee / GP-uncertainty figures, the 70 batch-size study (two acceptance reviews) and the 69/71 track-B objective work. Kay (2026-11-30 night): "用来 Sobol sampling 的 ground truth 就用旧点; BO selection 的跑一下 PCM, 然后重新拟合, 再看要不要继续跑; ssh crc 开着". The 48 n0_E runs are the start set; the first real qNEHVI round is run; refit; Kay decides on round 2. Every decision below is PROVISIONAL (overnight proxy decision) until the PI ratifies; the plan's frozen forms, gate rules and the ref rule are unchanged.
| # | decision (one line) | applied where |
|---|---|---|
| D1 | E-D7 = 48 (n* = 48, mixed fit as committed: V1 house fallback, E1 v2) | `committed_configs.json["E-D7_decided"] = 48`, `E-D7_decided_by` = "Kay 2026-11-30 overnight instruction, PROVISIONAL (PI to ratify)"; same keys in `committed_configs_trackB.json` (arm B block, added when the 71 files land) |
| D2 | One seed lane per arm tonight (seed 0); cap 4 unchanged; round 1 only; round 2 after Kay sees round 1 | `arms_E.json` arms.qnehvi.seed_ids = [0] (arm B likewise); `tonight_note` |
| D3 | q = 12 (prompt 70, two acceptance reviews: same refit payoff as 16; 24 runs / 96 slots for two tracks; 504–1,070 core-h). NOT a no-op: the plan §8 arithmetic is q = 8; every reader (array `-t 1-q`, collector row count, C1, C2/C3, wave writer) takes q from `arms_E.json["q"]` (1 ≤ q ≤ 16) | `arms_E.json["q"] = 12`; `common_E.load_config` |

**Notes:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## '). Verbatim text (markdown markers kept). Split by length only.

## Slide 32

**Source line:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## ')

Appendix C (2/5): ERCOT_BO_PLAN.md AMENDMENT 2026-12-01, verbatim


| D4 | Re-proposal rule: a proposed design within **0.05 u (Euclidean)** of any evaluated design or of another design of the same batch is re-optimized ONCE for that slot with the sequential optimizer (`optimize_acqf(q = 1, X_pending = the other q − 1)`, seed + 1000 + slot; acq before / after recorded); still within 0.05 → kept as a replicate (`replicate_slots`; an exact duplicate fills `replicate_of`); more than q/2 replicate slots → REVIEW flag. Never an assert (66 saw min distance 0.067; tonight's arm A r1: 0.070) | `acquire_E.propose_round`, `qnehvi_E.reoptimize_slot`, `wave_writer_E.build_round_wave`; tests |
| D5 | C2 on a batch whose flagged objective's designs are replicates of an evaluated design = REVIEW only (`replicate_c2`; cov95 split new / replicate); C2 / C3 never halt (unchanged) | `acquire_E.grade_round`; README |
| D6 | Incumbents reported by the posterior MEAN of the pre-round GP (non-dominated subset + knee K1 / K2 of prompt 68) AND by replicates (`n_replicates`) in `ROUND_LOG.md`, never by best observed alone | `acquire_E` round-log writer |
| D7 | Cross-arm duplicates (a design equal to 1e-10 in u across the two arms' r1): tonight BOTH arms run in full; the duplicates are REPORTED in the r1 record (count, index pairs, u) and double as the first multi-site exact-replicate check (md5 of `overall_simulation_output.csv` across the two runs, reported after collection). Shared runs (run once, collector copies the row) are deferred | `cross_arm_duplicates` in `round_records.json` / manifest |
| D8 | τres (report-only, prompt 63 A5) written into the ledger at init from Σ_c (`ercot_noise_seed_sigma_c.csv`, the arm's objective block) and the start set, per arm; `gain / τres` printed per round; never a stop rule | `acquire_E.cmd_init`, `tau_E.tau_res` |
| D9 | Guardrails R3 (> 1 MWh), N3 (> base_v3 90,951 + 2 B_N3 = 22.7 MWh), N1_off flag (a) (ΔN1_off ≥ 462.7 line-h) graded as round flags (record only; never halt) from the collected pool columns — `pool_full_metrics.json` where it carries R3 / N3 / N1 / N4, else `pool_objectives.pool_row` on the committed slim tables (the live json does NOT carry them: the pool_row path is what runs); N1_off (b) / (c) analysis-time | `acquire_E.round_flags`; tests |

**Notes:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## '). Verbatim text (markdown markers kept). Split by length only.

## Slide 33

**Source line:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## ')

Appendix C (3/5): ERCOT_BO_PLAN.md AMENDMENT 2026-12-01, verbatim


| D10 | Model-review trigger after round 1 (deck bundle item 5): the round-1 acquisition grades, writes `ROUND_LOG.md` (HV gain, τ ratios, C2/C3, guardrail flags, calibration table, incumbents) and proposes r2 marked HOLD_FOR_KAY (`s0/HOLD_FOR_KAY_r2.md` + `waves/<wave>/HOLD_FOR_KAY`); `submit_ready_E.sh` submits nothing for the lane and the array exits 1 while the markers exist; Kay releases by renaming the lane file and removing the wave marker | `arms_E.json["hold_after_round"] = 1`; `acquire_E`, `submit_state_E`, the array template |
| D11 | C2 / C3 thresholds by q: C2(q) = largest c with P(Bin(q, 0.95) ≤ c) ≤ P(Bin(8, 0.95) ≤ 4) = 3.72e-4; C3(q) = smallest m with P(Bin(q, 0.0027) ≥ m) ≤ P(Bin(8, 0.0027) ≥ 3) = 1.09e-6. Table (C2 / C3): q = 4: 0 / 3; 8: **4 / 3** (= §6.4 exactly); 12: **7 / 4** (tonight); 16: 10 / 4. The per-objective false-alarm rates stay ≤ the §6.4 numbers; the gate rules are unchanged | `arms_E.json["calibration"]["C2"\|"C3"]["threshold_by_q"]`, read by `_calibration` and asserted equal to the rule |
**E-D5 (plan §6.1 readings of a fire):** moot under τexact = 0 → cap-only (plan §3): would_stop never fires, gain / τ is null, the budget cap is the stop; gain / τres is reported beside it (report-only). One line, as the 66 review asked.
**Budget at q = 12 (standings 8 actuals, 21–45 core-h per run):** per round per track 12 × 21 = **252 core-h (fast node)** / 12 × 44.6 ≈ **535 core-h (slow node)**; two tracks tonight 504–1,070 core-h for round 1 (96 slots); 4 rounds × 2 tracks would be 2.0k–4.3k core-h (plan §8's option C at q = 8 was 3.2k–6.7k for 5 lanes). Landing window per round: 5.3–11.8 h per task + queue wait.

**Notes:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## '). Verbatim text (markdown markers kept). Split by length only.

## Slide 34

**Source line:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## ')

Appendix C (4/5): ERCOT_BO_PLAN.md AMENDMENT 2026-12-01, verbatim


**Arm A (`qnehvi`, track A, V1 · E1) after init (72 phase 2a, local, branch `ercot/72-real-round1`):** start set = the 48 n0_E runs (E-D7 = 48; real loader; `committed_configs.json`; design space 2026-11-24; pre-flight PASS for V1 and E1: design-space status SEATED, in landing_R, in the exact cov, pool_row columns). R = (V1 3,977,491.385 MWh, E1 $8,163,727,647.919) from `landing_R.json` (unchanged). τ_joint = τ_marginal = **0** (Σ_exact ≡ 0; cap-only). τres = **4.474e11** (HV units; Σ_c V1/E1 block, marginal sd V1 3,275 MWh, E1 $398,135; 1,000 draws, rng 20261006). HV0 at R = 1.00918e14 (48 of 48 inside R). GP at init: V1 rbf+std house fallback (noise_raw 17,368 MWh; LOO rms z 0.65), E1 m52+std v2 (converged, 12 of 16 restarts within tol, noise 190,820 $ = 0.61 σc; LOO rms z 0.92). Round 1 (`waves/methods_E_qnehvi_s0_r1`, acq seed 20261007, qNEHVI 128 MC × 20 restarts × 512 raw, sequential, 6.9 s): 12 designs, 7 exact box vertices, min pairwise distance 0.070 u (rows 1 / 11: 23.8 MW vs 0 at site 110 — above the 0.05 radius, no re-optimisation fired, no replicate slots), min / max distance to the starts 0.39 / 0.82 u, 0 of 12 inside the start hull (expected: qNEHVI pushes to the box faces), every design has 163 at pmax and 10 of 12 have 270 at pmax; predicted HV gain (posterior means added at R) 4.41e13 = 98.7 τres. Cross-arm duplicates: none yet (arm B not initialised). Arm B's block is appended when the 69/71 files land.
**Disclosure.** The first real round is run before the PI has ratified D1–D11; the CRC submission (prompt 72 step 4) is the strategy session's under Kay's per-night qsub grant. Nothing in this block changes a frozen form, gate rule or the ref rule; D11 generalises §6.4's numbers to q ≠ 8 by the same false-alarm calibration and recovers §6.4 at q = 8.

**Notes:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## '). Verbatim text (markdown markers kept). Split by length only. Discrepancy: this paragraph quotes the init-time LOO rms z (V1 0.65; round_records.json); slide 6 prints the committed csv value 0.67 (gp_trackB_summary.csv). Also '10 of 12 have 270 at pmax' is confirmed by the design matrix (10/12).

## Slide 35

**Source line:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## ')

Appendix C (5/5): ERCOT_BO_PLAN.md AMENDMENT 2026-12-01, verbatim


**Arm B (`qnehvi_B`, track B = RTS-criteria vector, prompt 69, PROVISIONAL; configs prompt 71, PROVISIONAL) after init (72 phase 2b, local, 2026-12-01):** objectives **E1 · R4 · N4 (M = 3)**, design space `analysis/rts_rule_E/design_space_E_trackB.json` (status "PROVISIONAL (prompt 69, RTS criteria)" for all three; V1 and N1 co-reported), committed configs `analysis/rts_rule_E/committed_configs_trackB.json` with `E-D7_decided = 48` (D1, same provisional line as A). Pre-flight PASS for E1, R4, N4 (design-space status, in landing_R, in the exact cov, pool_row columns). Start set = the same 48 n0_E runs. R = (E1 $8,163,727,647.919, R4 15,279.1 on/offs, N4 5,051.9 h) from `landing_R.json` (plan §6.3 rule; unchanged file). τ_joint = τ_marginal = **0** (Σ_exact ≡ 0; cap-only; E-D5 moot as for A). τres = **9.327e11** (HV units at M = 3; Σ_c E1/R4/N4 block, marginal sd E1 $398,135, R4 63.1, N4 10.9; 1,000 draws). HV0 at R = 1.91735e13 (48 of 48 inside R). GP definitions as committed by 71 §9.3: E1 m52+std **v2** (A's entry verbatim; converged, noise $190,820 = 0.61 σc), **R4 m52+std house** (prompt 71 §9.3 fallback — the v2 fit did not pass the commit rule, so NO out-of-sample-calibrated fit exists for R4; its band is the house inferred noise 55.8 on/offs, LOO rms z 0.99), N4 m52+std **v2** (converged, 13 of 16 restarts within tol, noise 5.09 h = 0.49 σc, LOO rms z 0.88). Round 1 (`waves/methods_E_qnehviB_s0_r1`, acq seed 20261007 — the same integer as A on a different (X, Y), statistically harmless —, qNEHVI 128 MC × 20 × 512 sequential, alpha 0 exact partitioning at M = 3, 34.8 s): 12 designs, 4 exact box vertices, min pairwise distance 0.277 u (no D4 re-optimisation, no replicate slots), min / max distance to the starts 0.38 / 0.94 u, 0 of 12 inside the start hull; every design has 140 at 0 and 274 at pmax, 10 of 12 have 163 at pmax; predicted HV gain (posterior means added at R) 7.54e12 = **8.1 τres** (A: 98.7 τres — the two rulers are in different HV units and are not comparable across arms). D6 at M = 3: the incumbent table lists the posterior-mean non-dominated set (20 of 48 starts) with `n_replicates`; the knee K1 / K2 (a 2-objective construction, prompt 68) is null at M = 3. **D7 cross-arm duplicate report (vs `waves/methods_E_qnehvi_s0_r1`): 0 exact duplicates (1e-10 in u)** — nearest cross-arm pair B row 12 ↔ A row 4 at 0.017 u (site 146 at 4.5 MW vs 0; everything else equal: 163 / 270 / 274 at pmax, 110 / 140 at 0), then B row 6 ↔ A row 10 at 0.11 u; both arms run in full (24 runs, 96 slots); no shared rows. The D4 radius is within-arm only; the 0.017-u cross-arm near-pair is recorded here, not re-optimised (a decision for the PI: it doubles as a near-replicate check of the 146 = 4.5 MW effect).

**Notes:** Source: ERCOT_BO_PLAN.md (the block from its header to the next '## '). Verbatim text (markdown markers kept). Split by length only. Discrepancies: 'local, 2026-12-01' vs round_records proposed_at 2026-11-30T22:00:08Z (17:00 EST) and commit cce8a92 17:01 −0500 (a date-label inconsistency, like the ROUND_LOG headers); R4 init-time LOO rms z 0.99 vs the committed csv 1.01 (slide 6); '10 of 12 have 163 at pmax' vs the design matrix's 9/12 (B6).

## Slide 36

**Source line:** Source: RTS_RULE_SELECTION.md §3 (69); BATCH_SIZE_E.md §0 (70); admin PROGRESS 11-30 (71, 72; frozen); prompts' review sections

Appendix D: review verdicts — every reviewer, every round (prompts 68–72)


| prompt | pre-execution reviews | acceptance | verdicts |
| 68 | 0 (strategy look) | — | integrated (tx123 c1b1dd3 → 240fc95 as deck 67 v1.2) |
| 69 | 3: GP/statistics · ERCOT power systems · exec-feasibility | 3 readings | statistics ACCEPT WITH NOTES · audience ACCEPT WITH NOTES · power systems REJECT → (V1, E1, R4); majority keeps B PROVISIONAL |
| 70 | 3: BO statistics · audience (Kay) · CRC/exec | 2 | BO statistics ACCEPT WITH NOTES, q = 12 · budget / execution ACCEPT WITH NOTES, q = 12 (executor's first pick 16) |
| 71 | 2: execution feasibility · GP/BO statistics | 2 | statistics · audience, both ACCEPT WITH NOTES; off-diagonal shares inside the random-vertex band; R4 FLAGGED not unseated; memo's evidence favours B′ (pre-§7 wording; see the overlap-check backup B0b) |
| 72 | 2: CRC / SGE execution · BO machinery | 1 proposal review per arm + 1 machinery review | arm A r1: BO stats GO; machinery NO-GO → one BLOCKER (array -o / -j y), fixed before submission (2dc012e); arm B r1: BO review GO |

Prompt 73 (this deck): storyboard fact-check + PI-persona review before the build (§6, §7 applied); post-build fact-check, PI persona and consistency QA → FIX THEN SHIP, applied as v1.1.

**Notes:** Source: RTS_RULE_SELECTION.md §3 (69); BATCH_SIZE_E.md §0 (70); admin PROGRESS 11-30 (71, 72; frozen); prompts' review sections. 69: RTS_RULE_SELECTION.md §3 acceptance votes (verbatim, asserted) — three reviewer readings: 2 accept with notes, 1 reject → B′. 70: BATCH_SIZE_E.md §0 decision line. 71 / 72: admin PROGRESS 11-30 entries (asserted; external snippets frozen); the 71 line reproduces the acceptance reviewers' wording ('inside the random-vertex band') which predates the §7 band recomputation (B0b). Pre-execution counts: the prompts' v1 → v1.1 headers (asserted).

