# REMODEL_75 — Track B at n = 60: hyperparameter tuning, structural change, and the pass line itself (prompt 75 v1.2)

Generated 2026-12-15T14:41:25+00:00 on branch `ercot/75-trackB-remodel` (base `ercot/tx123` 05d71eb). Zero PCM. Live state read-only. Post-review fixes applied (acceptance review, FIX THEN ACCEPT; list in §0).

1. Hyperparameter tuning: **boundary** — with hyperparameters held fixed the committed structure passes the line (19/20 cells on the leak-free n = 48 anchor, the committed point itself at 542/600), the per-fold refit fails (539/600), and P1 (fit v2 with priors centred on the best cell) gives N4 556/600 (PASS), R4 530/600 (FAIL).
2. Structural change: **yes for N4 by the rule, no for R4** — N4 has 6 selectable candidates (S2, S3, P1, S1, S6, S4; the rule picks P1, 556/600), R4 has none (best P1, 530/600); the N4 PASS/FAIL difference between S0 and every candidate is inside the line's own sampling band (null median 553, 5–95 % [527, 575]; bootstrap P(cov < 0.90) P1 0.16, S1 0.26, S2 0.20), only S6 (P 0.07) is clear of it.
3. Deployment check (n48 -> r1): **FAIL for both objectives** — N4 S2 (best NLPD) covers 8/12 with mean z +1.49 ± 0.60, N4 P1 (selected) 7/12 with +0.75 ± 0.50; R4 P1 covers 10/12 with mean z +0.94 ± 0.35.
4. Implication for arm A's E1: the same line gives E1 0.890; under the null calibration a correct model fails it with probability 0.10 (95 % binomial band [0.00, 0.25]; N4 0.20, R4 0.70), and the real E1 sits at the 5th percentile of its correct-model null on cov95 and the 95th on rms z: evidence of miscalibration, not only of a harsh line.

## 0. Base, data, pre-registration, deviations

- Base SHA 05d71eb (`ercot/tx123`); worktree `RTS-GMLC-e75`; HEAD at report time `b9f51db`. Python bogp-botorch, EMU_THREADS=4, 14-core host; parts 1–3 ran as parallel processes.
- Data (R-A): the 60 rows of `cv6_n60_B.accumulated()` = 48 n0_E Sobol starts (`n0_E:*`) + the 12 rows of `methods_E_qnehviB_s0_r1` (rows 48–59 = run_index 1–12). The loader asserts the 48 equal `gp_trackB.grading()`, no SUSPECT, no R1 violation; random_E is not read.
- R-E baseline reproduction: N4 v2 539/600 covered (prompt 74: 539), max |Δz| 4.4e-16; R4 house 527/600 (527), max relative |Δz| 1.5e-05 (bound 1e-3). Both OK.
- The line (criterion (iv)): repeated 6-fold CV, 10 partitions `default_rng(71)`, 10 held out, every free hyperparameter refit per fold, z from the noise-inclusive predictive sd; PASS iff pooled cov95 >= 0.90 AND pooled rms z in [0.7, 1.3]. Constants from `gp_trackB.CV_*`.
- Selection rule (§3.4): selectable iff PASS AND paired row-aggregated NLPD vs S0 below −1 se (n = 60 rows); among selectable the lowest NLPD; candidates within 1 paired se of it tie; ties go to the fewer free hyperparameters. The r1 rows never enter PASS/FAIL or selection (R-C).
- Multiplicity: 7 structural candidates + P1 = 8 PASS tests per objective, 16 in all; Part 1 cells are a profile, not candidates.
- Deviations from the spec (all recorded in PROGRESS.md as they arose):
    - Corrections 1–8 of the second engineering pass applied (S5 = S0 under Arm m52+log1p, z in log1p units; S6 Laplace as an explicit θ log-posterior with c at the MAP; scratch lane via a deep-copied cfg; `waves_root` kwarg; V5/V6 re-initialised ledger; live-r2 tolerance 1e-4, reported; S4 floor fraction; protected hashes).
    - S2 has 11 free hyperparameters (6 + 1 lengthscales, 2 outputscales, σ_n², c), not the 12 the spec wrote. The total-injection kernel computes t inside the kernel from the 6-D input instead of appending a 7th column; the model is the same and the acquisition can wrap it.
    - Test 8: the closed-form ĉ at a = b = 1 reproduces the MAP constant to |Δc| <= 3.8e-04 (the L-BFGS-B stopping tolerance, not 1e-6); ŝ² differs from the MAP s² by 1.9–2.9 % because the v2 noise prior acts on σ_n² at fixed δ (the MAP is not a stationary point of the δ-frozen likelihood). The test asserts |Δc| <= 1e-3 and the s² gap <= 5 %.
    - Test 4: on purely linear synthetic data S1's far-extrapolation sd is SMALLER than S0's (S0 reverts to its constant with sd ≈ its outputscale; S1 has identified the trend). The test asserts the trend-uncertainty growth instead (sd at u = 3·1 > 1.5 × sd at the centre) and S1 < S0.
    - P1 was run for BOTH objectives (§2.6 is per anchor; the v1.1 change log says 'P1-R4 dropped' for the v1 house-anchored definition).
    - S6 in the acquisition (Part 3) proposes with the MAP predictive: the mixture cannot pass through `SingleTaskGP`. S6 was not a Part-3 fit here (best candidates are S2 / P1).
    - The null calibration took ≈ 3–4 min per replicate under the shared 14-core load (the spec estimated 25 min in total); 20 replicates per objective were run.
- Post-review fixes (acceptance review, applied in commits `75: fix — …`):
    1. P1 noise prior centred on the CELL's noise variance b·δ·ŝ²_cell (ŝ²_cell = the cell's per-fold refit s², profile_75.csv `s2_hat_mean`: N4 284.2 vs anchor s² 21.8; R4 4.35 vs 1.33), carried as a raw sd (N4 18.4 h, R4 69.2 starts) and re-expressed on each fold's own standardized scale; lengthscale prior loc per site = ln(a ℓ_s). v1 of this report had centred the noise prior on the ANCHOR's noise (anchor-scale loc N4 -7.83 vs the cell's -5.27; R4 -2.25 vs -1.06). P1 was rerun for both objectives (16 restarts, per-fold refit); v1 P1 rows were N4 514/600, R4 509/600. Because the selection outcome changed (N4 selected = P1; R4 best by paired NLPD = P1), the dormant plug-in was extended so a P1 fit can be proposed with: `common_E.gp_fitters` passes `objectives.<id>.p1` through as `fitter['p1']`, `qnehvi_E.fit_v3(..., p1=)` hands it to `FitV3(structure='P1', p1=)`, and the scratch committed json written by `repropose_scratch_75.variant_json` carries the P1 cell parameters from `profile_75.json`. House / v2 / v3-S* paths are unchanged (tests 7, 11, 12). Part 3 (V0–V6 + the r1 counterfactual) was rerun; V2, V3, V4 and V3_r1 now use P1.
    2. Headline 1 now comes from §2 (fixed-hyperparameter cells vs per-fold refit vs P1).
    3. Headline 2 and §3 qualified by the null band and the bootstrap.
    4. Null calibration read two-sided (percentiles on cov95 AND rms z), binomial bands on the rates at 20 replicates; R4 null repeated at 16 restarts for 5 replicates (seeds 750–754).
    5. §6 'release the old r2' judged on the SELECTED fit (V4) as primary and V3 as secondary.
    6–9. se on the n48 → r1 mean z; S6 wording (width, not accuracy; Laplace without the Jacobian term); collapse-rule margin; HV caveat; S4 vs house paired NLPD.

## 1. Part 0 — what the prompt-74 point table already says

### 1.1 Rows with |mean z| > 1.96 over the 10 partitions (fig `figs/fig_rowz_75.png`; full table `rowz_75.csv`)

| objective | fit | row | kind | mean z | sd z | observed | u (110, 140, 146, 163, 270, 274) |
|---|---|---|---|---|---|---|---|
| N4 | v2 | 13 | n0 | -2.47 | 0.24 | 3777 | (0.63, 0.92, 0.81, 0.00, 0.80, 0.99) |
| N4 | v2 | 48 | r1 #1 | -3.51 | 0.69 | 3695 | (1.00, 0.00, 0.41, 1.00, 1.00, 1.00) |
| N4 | v2 | 51 | r1 #4 | +2.12 | 0.43 | 4786 | (0.00, 0.00, 0.46, 1.00, 0.17, 1.00) |
| N4 | v2 | 56 | r1 #9 | +2.53 | 0.67 | 4076 | (0.52, 0.00, 0.67, 1.00, 0.67, 1.00) |
| N4 | v2 | 59 | r1 #12 | +1.97 | 0.36 | 4566 | (0.00, 0.00, 0.02, 1.00, 1.00, 1.00) |
| N4 | v2tight | 13 | n0 | -2.45 | 0.25 | 3777 | (0.63, 0.92, 0.81, 0.00, 0.80, 0.99) |
| N4 | v2tight | 48 | r1 #1 | -3.42 | 0.68 | 3695 | (1.00, 0.00, 0.41, 1.00, 1.00, 1.00) |
| N4 | v2tight | 51 | r1 #4 | +2.11 | 0.40 | 4786 | (0.00, 0.00, 0.46, 1.00, 0.17, 1.00) |
| N4 | v2tight | 56 | r1 #9 | +2.51 | 0.66 | 4076 | (0.52, 0.00, 0.67, 1.00, 0.67, 1.00) |
| R4 | house | 4 | n0 | +2.10 | 0.27 | 15225 | (0.28, 0.07, 0.58, 0.72, 0.83, 0.01) |
| R4 | house | 17 | n0 | +2.02 | 0.29 | 15112 | (0.90, 0.72, 0.98, 0.22, 0.00, 0.45) |
| R4 | house | 29 | n0 | +2.50 | 0.53 | 15009 | (0.72, 0.56, 0.62, 0.87, 0.61, 0.25) |
| R4 | house | 32 | n0 | -2.12 | 0.22 | 14746 | (0.15, 0.21, 0.51, 0.91, 0.56, 0.89) |
| R4 | house | 38 | n0 | +2.98 | 0.48 | 15155 | (0.82, 0.08, 0.44, 0.24, 0.34, 0.23) |
| R4 | house | 44 | n0 | +2.14 | 0.23 | 15141 | (0.48, 0.00, 0.90, 0.05, 0.07, 0.66) |
| R4 | house | 50 | r1 #3 | -2.35 | 0.58 | 14746 | (1.00, 0.00, 0.00, 1.00, 1.00, 1.00) |
| R4 | house | 53 | r1 #6 | +2.10 | 0.55 | 15255 | (0.00, 0.00, 0.00, 1.00, 0.11, 1.00) |
| R4 | house | 57 | r1 #10 | +2.38 | 0.48 | 15004 | (1.00, 0.00, 0.00, 0.00, 1.00, 1.00) |
| E1 | v2 | 3 | n0 | +3.59 | 0.47 | 8149974621 | (0.40, 0.53, 0.87, 0.62, 0.99, 0.37) |
| E1 | v2 | 8 | n0 | +2.24 | 0.51 | 8121497941 | (0.10, 0.14, 0.94, 0.36, 0.29, 0.31) |
| E1 | v2 | 10 | n0 | -2.65 | 0.44 | 8145960109 | (0.51, 0.50, 0.52, 0.15, 0.90, 0.63) |
| E1 | v2 | 12 | n0 | +2.14 | 0.45 | 8135049892 | (0.46, 0.37, 0.46, 0.95, 0.25, 0.49) |

### 1.2 Drop-one-row sensitivity (no refit; `dropone_75.csv`)

| case | cov95 | rms z | (iv) | rows whose removal flips | which |
|---|---|---|---|---|---|
| N4 v2 | 539/600 | 1.220 | FAIL | 8 | r1 #1, r1 #3, r1 #4, r1 #9, r1 #11, r1 #12; n0 rows [13, 32] |
| N4 v2tight | 540/600 | 1.196 | PASS | 44 | r1 #5; n0 rows [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 28, 29, 30, 31, 33, 34, 35, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47] |
| R4 house | 527/600 | 1.206 | FAIL | 0 |  |
| E1 v2 | 534/600 | 1.240 | FAIL | 4 | n0 rows [3, 8, 10, 12] |

N4 v2tight sits exactly on the line (540/600): removing any one of 44 rows flips it to FAIL. N4 v2 flips to PASS when any one of 8 rows is removed. R4 house has no single-row flip.

### 1.3 Row 48 and its neighbours (`row48_75.csv`; predictions from the committed fits at n = 48)

| row | key | u | t (pmax-weighted) | dist to row 48 (u) | N4 obs | N4 pred n48 ± sd | N4 gap / σ_c | R4 obs | R4 pred n48 ± sd | R4 gap / σ_c |
|---|---|---|---|---|---|---|---|---|---|---|
| 48 | methods_E_qnehviB_s0_r1:1 | (1.00, 0.00, 0.41, 1.00, 1.00, 1.00) | 0.828 | 0.00 | 3695 | 3834 ± 57 | -13.3 | 14808 | 14774 ± 104 | +0.5 |
| 50 | methods_E_qnehviB_s0_r1:3 | (1.00, 0.00, 0.00, 1.00, 1.00, 1.00) | 0.781 | 0.41 | 3999 | 4039 ± 67 | -3.8 | 14746 | 14843 ± 107 | -1.5 |
| 55 | methods_E_qnehviB_s0_r1:8 | (1.00, 0.00, 0.95, 1.00, 1.00, 1.00) | 0.888 | 0.53 | 3523 | 3637 ± 70 | -10.9 | 14701 | 14757 ± 108 | -0.9 |
| 9 | n0_E:10 | (0.81, 0.58, 0.28, 0.68, 0.73, 0.81) | 0.696 | 0.77 | 4002 | 4003 ± 7 | -0.1 | 14741 | 14751 ± 69 | -0.2 |
| 6 | n0_E:7 | (0.87, 0.29, 0.88, 0.76, 0.48, 0.93) | 0.726 | 0.80 | 3940 | 3940 ± 7 | -0.0 | 14684 | 14728 ± 71 | -0.7 |

The row-48 N4 gap is -139 h = -13.3 σ_c (σ_c 10.5 h): outside 3 σ_c. Chatter does not explain it; the committed fit's own sd at that point (57 h) puts it at z -2.45. Rows 50 and 55 differ from row 48 only in u_146 (0 and 0.95 against 0.41) and sit at -3.8 and -10.9 σ_c. N4 has a short-scale feature along u_146 on this face. The R4 gap at row 48 is +0.52 σ_c: inside 3 σ_c.

### 1.4 Row-level bootstrap (2000 draws, `default_rng(75)`; used in every later table)

| case | cov95 | 90 % CI cov95 | rms z | 90 % CI rms z | P(cov95 < 0.90) |
|---|---|---|---|---|---|
| N4 v2 | 539/600 | [0.843, 0.945] | 1.220 | [1.04, 1.41] | 0.50 |
| N4 v2tight | 540/600 | [0.847, 0.947] | 1.196 | [1.02, 1.38] | 0.48 |
| R4 house | 527/600 | [0.817, 0.933] | 1.206 | [1.03, 1.38] | 0.72 |
| E1 v2 | 534/600 | [0.842, 0.935] | 1.240 | [1.06, 1.41] | 0.60 |

## 2. Part 1 — hyperparameter profile and the null calibration

### 2.1 Anchors (fit v2 = S0; standardized scale)

| objective | anchor | source | ℓ_s (u) | geomean | δ = σ_n²/s² | c | s² | m_y / s_y |
|---|---|---|---|---|---|---|---|---|
| N4 | n60 | S0 (fit v2) on the 60 rows (leaky) | 4.69, 5.32, 3.72, 4.75, 2.11, 2.45 | 3.63 | 7.80e-05 | +5.070 | 10.672 | 4399.3 / 315.9 |
| N4 | n48 | committed_configs_trackB.json objectives.N4.hyperparameters | 5.45, 7.43, 5.29, 6.01, 2.50, 2.70 | 4.54 | 1.82e-05 | +7.271 | 21.835 | 4451.4 / 255.5 |
| R4 | n60 | S0 (fit v2) on the 60 rows (leaky) | 1.00, 1.30, 0.98, 2.16, 0.88, 0.84 | 1.12 | 1.68e-01 | +1.386 | 1.289 | 14924.9 / 131.1 |
| R4 | n48 | fresh S0-R4 fit at n = 48 (the committed R4 fit is house; the v2 fit is the anchor) | 0.90, 1.49, 1.00, 1.58, 0.76, 0.69 | 1.02 | 1.59e-01 | +0.721 | 1.330 | 14931.0 / 117.7 |

Closed form under a frozen cell (ℓ = a ℓ_s, δ = b δ_anchor; transform frozen at the anchor): K₀ = R(ℓ) + δI on the 50 training rows; ĉ = 1ᵀK₀⁻¹ỹ / 1ᵀK₀⁻¹1; ŝ² = (ỹ − ĉ1)ᵀK₀⁻¹(ỹ − ĉ1) / 50; prediction μ = ĉ + kᵀK₀⁻¹(ỹ − ĉ1), var = ŝ²(1 − kᵀK₀⁻¹k + δ). Test 8 gap at a = b = 1: see §0.

### 2.2 Cells (`profile_75.csv`; fig `figs/fig_profile_75.png`): pooled cov95 count / rms z / NLPD; bold = PASS

**N4, anchor n48** (leak-free); committed baseline v2: 539/600, rms z 1.220 (FAIL).

|  | a = 0.25 | a = 0.5 | a = 1 | a = 2 | a = 4 |
|---|---|---|---|---|---|
| b = 0.5 | **595 / 0.72 / 5.479** | **571 / 0.94 / 5.090** | 539 / 1.23 / 5.118 | **557 / 1.12 / 4.981** | **569 / 0.95 / 5.100** |
| b = 1 | **595 / 0.72 / 5.479** | **571 / 0.94 / 5.090** | **542 / 1.19 / 5.080** | **565 / 1.05 / 4.979** | **570 / 0.88 / 5.170** |
| b = 2 | **595 / 0.72 / 5.479** | **571 / 0.93 / 5.090** | **550 / 1.13 / 5.036** | **570 / 1.00 / 5.010** | **567 / 0.85 / 5.285** |
| b = 4 | **595 / 0.72 / 5.479** | **571 / 0.93 / 5.090** | **558 / 1.06 / 5.002** | **571 / 0.94 / 5.061** | **567 / 0.85 / 5.440** |

**N4, anchor n60** (leaky); committed baseline v2: 539/600, rms z 1.220 (FAIL).

|  | a = 0.25 | a = 0.5 | a = 1 | a = 2 | a = 4 |
|---|---|---|---|---|---|
| b = 0.5 | **595 / 0.73 / 5.714** | **579 / 0.84 / 5.165** | **559 / 1.07 / 5.016** | **569 / 1.01 / 4.966** | **574 / 0.86 / 5.186** |
| b = 1 | **595 / 0.73 / 5.714** | **579 / 0.84 / 5.167** | **560 / 1.04 / 5.003** | **572 / 0.95 / 5.000** | **574 / 0.83 / 5.320** |
| b = 2 | **595 / 0.73 / 5.715** | **579 / 0.84 / 5.169** | **565 / 0.99 / 4.996** | **577 / 0.89 / 5.061** | **573 / 0.85 / 5.485** |
| b = 4 | **595 / 0.73 / 5.715** | **580 / 0.83 / 5.175** | **574 / 0.93 / 5.008** | **578 / 0.84 / 5.146** | **572 / 0.88 / 5.657** |

**R4, anchor n48** (leak-free); committed baseline house: 527/600, rms z 1.206 (FAIL).

|  | a = 0.25 | a = 0.5 | a = 1 | a = 2 | a = 4 |
|---|---|---|---|---|---|
| b = 0.5 | **576 / 1.01 / 6.229** | **547 / 1.07 / 6.063** | 537 / 1.15 / 6.010 | **555 / 1.05 / 5.918** | **554 / 1.01 / 5.999** |
| b = 1 | **578 / 1.01 / 6.235** | **560 / 1.04 / 6.037** | **548 / 1.07 / 5.946** | **552 / 1.01 / 5.933** | **562 / 0.99 / 6.039** |
| b = 2 | **578 / 1.01 / 6.245** | **563 / 1.00 / 6.025** | **558 / 1.01 / 5.930** | **556 / 0.98 / 5.973** | **570 / 0.98 / 6.087** |
| b = 4 | **576 / 1.02 / 6.261** | **565 / 0.97 / 6.041** | **554 / 0.97 / 5.958** | **567 / 0.97 / 6.029** | **573 / 0.98 / 6.142** |

**R4, anchor n60** (leaky); committed baseline house: 527/600, rms z 1.206 (FAIL).

|  | a = 0.25 | a = 0.5 | a = 1 | a = 2 | a = 4 |
|---|---|---|---|---|---|
| b = 0.5 | **575 / 1.01 / 6.204** | **542 / 1.10 / 6.059** | 539 / 1.14 / 5.981 | **553 / 1.03 / 5.913** | **558 / 1.00 / 6.010** |
| b = 1 | **576 / 1.01 / 6.210** | **553 / 1.05 / 6.022** | **547 / 1.06 / 5.927** | **551 / 1.00 / 5.940** | **564 / 0.98 / 6.051** |
| b = 2 | **577 / 1.01 / 6.222** | **561 / 1.00 / 6.005** | **555 / 1.00 / 5.922** | **561 / 0.97 / 5.986** | **571 / 0.97 / 6.103** |
| b = 4 | **578 / 1.01 / 6.241** | **564 / 0.97 / 6.022** | **558 / 0.96 / 5.959** | **568 / 0.96 / 6.046** | **578 / 0.98 / 6.163** |

Per cell r1 and n48 -> r1 blocks are in `profile_75.csv` (columns r1_cov95, r1_rms_z, r1_mean_z, n48r1_cov, n48r1_rms_z, n48r1_mean_z, n48r1_deploy).

### 2.3 Reading (§2.6) and P1

- N4: 19/20 cells pass on the n = 48 anchor, 20/20 on the n = 60 anchor. The frozen anchor cell (1, 1) on n = 60 gives 560/600, rms z 1.036; the committed per-fold refit gives 539/600. Best n = 48 cell by NLPD: a = 2, b = 1 (565/600, rms z 1.053, NLPD 4.979).
- R4: 19/20 cells pass on the n = 48 anchor, 19/20 on the n = 60 anchor. The frozen anchor cell (1, 1) on n = 60 gives 547/600, rms z 1.058; the committed per-fold refit gives 527/600. Best n = 48 cell by NLPD: a = 2, b = 0.5 (555/600, rms z 1.053, NLPD 5.918).
- P1-N4 (cell a = 2, b = 1): fit v2 with per-site lengthscale prior LogNormal(ln(a ℓ_s), 0.5) (medians 10.90, 14.85, 10.59, 12.02, 5.01, 5.40 u) and noise prior LogNormal(ln((sd_cell / s_y_fold)²), 0.5), sd_cell = √(b δ ŝ²_cell) s_y = 18.4 raw (the cell's own noise; ŝ²_cell 284.25 against the anchor s² 21.84); per-fold refit, 16 restarts. Result: 556/600, rms z 1.127 (PASS); the n = 60 fit lands at ℓ geomean 6.56 u (cell 9.07 u) and noise sd 17.3 raw (cell 18.4). A prior of scale √3 would reproduce S0 (prompt 74: halving the prior mean moved ℓ by 7–8 %); hence 0.5.
- P1-R4 (cell a = 2, b = 0.5): fit v2 with per-site lengthscale prior LogNormal(ln(a ℓ_s), 0.5) (medians 1.81, 2.97, 2.00, 3.15, 1.53, 1.38 u) and noise prior LogNormal(ln((sd_cell / s_y_fold)²), 0.5), sd_cell = √(b δ ŝ²_cell) s_y = 69.2 raw (the cell's own noise; ŝ²_cell 4.35 against the anchor s² 1.33); per-fold refit, 16 restarts. Result: 530/600, rms z 1.165 (FAIL); the n = 60 fit lands at ℓ geomean 1.53 u (cell 2.04 u) and noise sd 64.6 raw (cell 69.2). A prior of scale √3 would reproduce S0 (prompt 74: halving the prior mean moved ℓ by 7–8 %); hence 0.5.
- The cells at a = 0.25 pass with cov95 ≈ 595/600 and rms z ≈ 0.72: a near-nugget model whose bands are the marginal sd. The line accepts it. This is a property of the line, not a fit to use.

### 2.4 Null calibration (`null_75.csv`; fig `figs/fig_null_75.png`)

y* ~ N(m_y + s_y c, s_y²(s²R(ℓ) + σ_n²I)) at the 60 u from the n = 60 MAP fit (the fitted GP as the truth); 20 replicates, `default_rng(750 + r)`; criterion (iv) with per-fold refit at 8 restarts (runtime bound; stated). False-PASS is undefined under a correct-model null; the pass rate of a correct model is 1 − false-FAIL.

| objective (S0 truth) | reps | null cov95 count: median [5 %, 95 %] | null rms z median [5 %, 95 %] | false-FAIL [95 % binomial band] | P(cov95 < 0.90) | P(rms z outside) | real cov95 count / rms z | real percentile in the null: cov95 / rms z | fits converged |
|---|---|---|---|---|---|---|---|---|---|
| N4 | 20 | 553 [527, 575] (sd 17.7) | 1.104 [0.94, 1.25] | 0.20 [0.05, 0.40] | 0.20 | 0.00 | 539 / 1.220 | 20th / 90th | 1200/1200 |
| R4 | 20 | 534 [511, 555] (sd 14.5) | 1.257 [1.15, 1.33] | 0.70 [0.50, 0.90] | 0.65 | 0.20 | 511 / 1.311 | 15th / 90th | 1172/1200 |
| E1 | 20 | 559 [538, 577] (sd 14.5) | 1.064 [0.98, 1.23] | 0.10 [0.00, 0.25] | 0.10 | 0.00 | 534 / 1.240 | 5th / 95th | 1200/1200 |

R4 at 16 restarts (item 6; seeds 750–754, the same y* as the first 5 replicates at 8 restarts): cov95 counts [528, 526, 511, 529, 525] vs [528, 526, 511, 529, 526] at 8 restarts; rms z [1.269, 1.295, 1.323, 1.26, 1.292] vs [1.269, 1.295, 1.323, 1.26, 1.287]; FAIL 5/5 vs 5/5; converged fits 285/300 vs 284/300. The 8-restart false-FAIL rate holds at 16 restarts.

Reading (two-sided). R4 and E1 sit at the tail of their own correct-model null on both statistics (E1 cov95 at the 5th percentile, rms z at the 95th; R4-S0 cov95 at the 15th, rms z at the 90th) — evidence of miscalibration, not only of a harsh line; N4 sits at the 20th percentile on cov95 and the 90th on rms z. The rates carry the binomial uncertainty of 20 replicates (bands in the table).

## 3. Part 2 — structural candidates (`candidates_75.csv`, `fit_<obj>_<cand>.json`, `points_<obj>_<cand>.csv`)

Figures: `figs/fig_parity_cv_N4.png`, `figs/fig_parity_cv_R4.png`, `figs/fig_z_cv_N4.png`, `figs/fig_z_cv_R4.png`, `figs/fig_n48_to_r1.png`, `figs/fig_hyper_75.png`.

### 3.1 N4

| candidate | free θ | cov95 (count/600) [90 % CI] | rms z [90 % CI] | P(cov<0.90) | (iv) | NLPD | paired NLPD vs S0 ± se | selectable | r1 rows: cov / rms z / mean z | n48 → r1: cov / rms z / mean z → deploy | converged | min mode gap (nats) | fit wall (s) | drop-one flips | sd ratio vs S0 all / r1 | LOO Q² n=60 | folds at noise floor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S0 — S0 fit v2 | 9 | 539/600 [0.843, 0.945] | 1.220 [1.04, 1.41] | 0.50 | FAIL | 5.1835 | 0 (ref) | no | 0.633 / 1.99 / +0.51 | 7/12 / 1.90 / +0.90 → FAIL | 60/60 | 54.69 | 162 | 8 [13, 32, 48, 50, 51, 56, 58, 59] | 1.000 / 1.000 | 0.988 | 0.00 |
| S1 — S1 linear trend | 9 | 550/600 [0.867, 0.958] | 1.111 [0.93, 1.30] | 0.26 | PASS | 5.1018 | -0.082 ± 0.036 | yes | 0.667 / 1.85 / +0.47 | 7/12 / 1.97 / +0.89 → FAIL | 60/60 | 18.95 | 242 | 0 | 1.048 / 1.031 | 0.990 | 0.00 |
| S2 — S2 sum kernel (t) | 11 | 554/600 [0.870, 0.967] | 1.124 [0.95, 1.31] | 0.20 | PASS | 5.0127 | -0.171 ± 0.134 | yes | 0.767 / 1.67 / +0.58 | 8/12 / 2.48 / +1.49 → FAIL | 60/60 | 13.69 | 386 | 0 | 0.952 / 1.013 | 0.991 | 0.00 |
| S3 — S3 log-linear noise | 15 | 555/600 [0.877, 0.967] | 1.121 [0.96, 1.28] | 0.18 | PASS | 5.0622 | -0.121 ± 0.050 | yes | 0.758 / 1.61 / +0.42 | 7/12 / 1.87 / +0.86 → FAIL | 60/60 | 58.55 | 78 | 0 | 1.002 / 1.108 | 0.990 | 0.00 |
| S4 — S4 measured floor | 9 | 547/600 [0.858, 0.957] | 1.154 [0.99, 1.33] | 0.34 | PASS | 5.1269 | -0.057 ± 0.022 | yes | 0.667 / 1.84 / +0.45 | 7/12 / 1.80 / +0.74 → FAIL | 60/60 | 0.06 | 161 | 0 | 1.023 / 1.030 | 0.988 | 0.90 |
| S5 — S5 log1p | 9 | 541/600 [0.847, 0.950] | 1.249 [1.02, 1.48] | 0.46 | PASS | 5.2728 | +0.089 ± 0.050 | no | 0.667 / 2.14 / +0.52 | 5/12 / 2.01 / +0.82 → FAIL | 60/60 | 18.75 | 178 | 0 | — / — | 0.988 | 0.00 |
| S6 — S6 Laplace mixture | 9 | 563/600 [0.893, 0.975] | 1.037 [0.88, 1.20] | 0.07 | PASS | 5.1213 | -0.062 ± 0.044 | yes | 0.750 / 1.65 / +0.43 | 8/12 / 1.77 / +0.81 → FAIL | 60/60 | 54.69 | 215 | 0 | 1.166 / 1.180 | 0.989 | 0.00 |
| P1 — P1 profile priors | 9 | 556/600 [0.878, 0.967] | 1.127 [0.97, 1.29] | 0.16 | PASS | 5.0716 | -0.112 ± 0.056 | yes | 0.758 / 1.66 / +0.42 | 7/12 / 1.83 / +0.75 → FAIL | 60/60 | — | 75 | 0 | 1.008 / 1.018 | 0.989 | 0.00 |

Selection (N4): selectable ['S2', 'S3', 'P1', 'S1', 'S6', 'S4']; lowest NLPD S2; within 1 paired se of it ['S2', 'S3', 'P1', 'S1', 'S6', 'S4']; fewest free hyperparameters -> P1. Best by paired NLPD (pass or not; feeds §5): S2 (-0.171). Deployment check for it: FAIL.

### 3.2 R4

| candidate | free θ | cov95 (count/600) [90 % CI] | rms z [90 % CI] | P(cov<0.90) | (iv) | NLPD | paired NLPD vs S0 ± se | selectable | r1 rows: cov / rms z / mean z | n48 → r1: cov / rms z / mean z → deploy | converged | min mode gap (nats) | fit wall (s) | drop-one flips | sd ratio vs S0 all / r1 | LOO Q² n=60 | folds at noise floor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| house — house (committed R4) | 9 | 527/600 [0.817, 0.933] | 1.206 [1.03, 1.38] | 0.72 | FAIL | 6.0817 | -0.093 ± 0.038 | no | 0.792 / 1.50 / +0.34 | 10/12 / 1.48 / +0.75 → FAIL | n/a (Adam) | — | 69 | 0 | 1.041 / 1.080 | 0.511 | 0.00 |
| S0 — S0 fit v2 | 9 | 511/600 [0.783, 0.913] | 1.311 [1.11, 1.51] | 0.89 | FAIL | 6.1748 | 0 (ref) | no | 0.742 / 1.71 / +0.34 | 10/12 / 1.48 / +0.79 → FAIL | 59/60 | 0.08 | 249 | 0 | 1.000 / 1.000 | 0.560 | 0.00 |
| S1 — S1 linear trend | 9 | 494/600 [0.748, 0.890] | 1.410 [1.23, 1.59] | 0.97 | FAIL | 6.2981 | +0.123 ± 0.052 | no | 0.675 / 1.81 / +0.34 | 8/12 / 1.60 / +0.72 → FAIL | 58/60 | 0.08 | 283 | 0 | 0.992 / 0.983 | 0.537 | 0.00 |
| S2 — S2 sum kernel (t) | 11 | 491/600 [0.747, 0.882] | 1.450 [1.26, 1.64] | 0.99 | FAIL | 6.3205 | +0.146 ± 0.071 | no | 0.625 / 2.00 / +0.38 | 9/12 / 1.62 / +0.32 → PASS | 59/60 | 0.08 | 368 | 0 | 0.957 / 0.928 | 0.571 | 0.00 |
| S3 — S3 log-linear noise | 15 | 516/600 [0.792, 0.922] | 1.280 [1.09, 1.47] | 0.84 | FAIL | 6.1067 | -0.068 ± 0.037 | no | 0.758 / 1.57 / +0.34 | 9/12 / 1.61 / +0.86 → FAIL | 60/60 | 0.18 | 143 | 0 | 0.981 / 1.106 | 0.590 | 0.00 |
| S4 — S4 measured floor | 9 | 536/600 [0.830, 0.948] | 1.120 [0.95, 1.28] | 0.55 | FAIL | 6.0217 | -0.153 ± 0.060 | no | 0.758 / 1.42 / +0.33 | 10/12 / 1.39 / +0.69 → FAIL | 60/60 | 9.01 | 231 | 7 [4, 17, 38, 44, 50, 53, 57] | 1.086 / 1.102 | 0.567 | 1.00 |
| S5 — S5 log1p | 9 | 508/600 [0.777, 0.910] | 1.324 [1.12, 1.53] | 0.90 | FAIL | 6.1888 | +0.014 ± 0.013 | no | 0.725 / 1.75 / +0.31 | 10/12 / 1.48 / +0.79 → FAIL | 59/60 | 0.46 | 209 | 0 | — / — | 0.561 | 0.00 |
| S6 — S6 Laplace mixture | 9 | 530/600 [0.822, 0.937] | 1.149 [0.97, 1.32] | 0.67 | FAIL | 6.0705 | -0.104 ± 0.047 | no | 0.783 / 1.50 / +0.25 | 10/12 / 1.31 / +0.54 → FAIL | 59/60 | 0.08 | 196 | 0 | 1.116 / 1.114 | 0.566 | 0.00 |
| P1 — P1 profile priors | 9 | 530/600 [0.822, 0.938] | 1.165 [1.00, 1.33] | 0.67 | FAIL | 6.0086 | -0.166 ± 0.053 | no | 0.775 / 1.44 / +0.39 | 10/12 / 1.48 / +0.94 → FAIL | 60/60 | — | 33 | 0 | 1.017 / 1.051 | 0.571 | 0.00 |

Selection (R4): no selectable fit at n = 60. Best by paired NLPD (pass or not; feeds §5): P1 (-0.166). Deployment check for it: FAIL. R4 best LOO Q² at n = 60: 0.590.

S3 band-inflation label (mean sd ratio to S0 over the 120 r1 points > 1.25): N4 1.108 → not band inflation; R4 1.106 → not band inflation. S6 sd ratio to S0 (all / r1): N4 1.166 / 1.180; R4 1.116 / 1.114.

Two facts on the sign of the residuals. (a) Prospective (suggestive: 12 points): fitted on the 48 starts, every candidate under-predicts the 12 r1 rows — the n48 → r1 mean z runs from +0.32 to +1.49 (N4 S0 +0.90 ± 0.51, S2 +1.49 ± 0.60, R4 S4 +0.69 ± 0.36; se over the 12 r1 rows; the smallest is R4 S2 at +0.32). (b) At n = 60, once face rows are in training, the pooled CV mean z lies between -0.02 and +0.06 for every candidate: the misfit is dispersion, not shift. The r1 rows keep a residual mean z of +0.25 to +0.58 inside the CV (N4 S0: +0.51 ± 0.49 over the 12 row means) because each r1 row is predicted from the other 50, of which only 9–11 lie on the face.

Against the line's own sampling band: the N4 correct-model null has cov95 median 553/600, 5–95 % [527, 575], sd ≈ 18 points; S0 → P1 is +17 points and S0 → S1 +11; S1 (550) lies below the null median and every candidate but S6 lies inside the 5–95 % band; bootstrap P(cov < 0.90): P1 0.16, S1 0.26, S2 0.20, S6 0.07. The N4 PASS/FAIL difference between S0 and every candidate is inside the line's own sampling band; only S6 (P 0.07) is clear of it. S6 adds width, not accuracy: its means differ from S0's by rms 3.9 h, and S0's z divided by the S6/S0 sd ratio 1.166 covers 562/600 against S6's 563/600; it is the honest plug-in correction, not a BO precision gain (the Laplace is of the constrained-value density in log coordinates, without the Jacobian term, c held at the MAP). For R4 the committed house fit beats S0 by -0.093 ± 0.038, so the 'beats S0' bar is low; S4 vs house paired NLPD -0.060 ± 0.035.

Reading. For N4 every structural change but the output transform passes, and S6 passes with the widest margin: the committed N4 band is a plug-in band. No candidate repairs the r1 rows (r1 cov95 <= 0.80 and n48 → r1 mean z >= +0.3 for every candidate) and only R4 S2 passes the deployment check, with the worst R4 coverage of all. For R4 nothing passes; S4 (noise bounded below by σ_c) is nearest and is the only R4 candidate whose folds all sit at the floor. S5 is not comparable in sd ratio (log1p units) and adds nothing on either objective. P1 (priors centred on the best cell): N4 556/600 (PASS), R4 530/600 (FAIL); the per-fold refit lands at ℓ geomean 6.56 u (N4) / 1.53 u (R4) against the cells' 9.07 / 2.04 u, i.e. the prior holds the fit near the cell and the cell's pass carries over for N4 but not for R4.

Literature anchors: universal kriging / DACE regpoly1 (Sacks et al. 1989; Rasmussen & Williams 2006 §2.7) for S1; sum kernels (Duvenaud et al. 2011) for S2; log-linear heteroscedastic noise (Goldberg et al. 1998; Kersting et al. 2007) for S3; stochastic kriging (Ankenman et al. 2010) for S4; hyperparameter marginalisation (Rasmussen & Williams §5.4; Snoek et al. 2012) for S6; emulator diagnostics (Bastos & O'Hagan 2009) for the held-out z; the lengthscale prior in use (Hvarfner et al. 2024).

## 4. What changed in the fits (n = 60 full fits; fig `figs/fig_hyper_75.png`)

| objective | candidate | ℓ per site (u; 110, 140, 146, 163, 270, 274) | geomean | noise sd raw | noise / σ_c | outputscale sd (raw; S5 in log1p units) | structure-specific |
|---|---|---|---|---|---|---|---|
| N4 | S0 | 4.69, 5.32, 3.72, 4.75, 2.11, 2.45 | 3.63 | 9.11 | 0.87 | 1032 |  |
| N4 | S1 | 2.21, 2.64, 1.71, 2.19, 1.04, 1.04 | 1.69 | 6.69 | 0.64 | 242 | β̂ (std y / u) = (-1.31, -0.98, -1.20, -0.33, -1.40, -1.51); raw × s_y |
| N4 | S2 | 2.85, 2.74, 2.07, 2.55, 1.39, 1.25 | 2.04 | 6.68 | 0.64 | 277 | ℓ_t 0.36 u; fraction on t 0.72 (restarts 0.72–0.94) |
| N4 | S3 | 5.72, 6.55, 5.46, 6.04, 2.70, 2.89 | 4.61 | 11.20 | 1.07 | 1350 | γ̂ = (+0.04, -0.57, -0.25, +0.85, +0.47, +1.08); noise sd at u = ½: 11.2 |
| N4 | S4 | 4.83, 5.47, 3.91, 4.95, 2.21, 2.51 | 3.76 | 10.49 | 1.00 | 1072 | noise at floor: True |
| N4 | S5 | 4.16, 5.13, 3.29, 4.39, 2.00, 2.35 | 3.36 | 8.65 | 0.82 | 0 |  |
| N4 | S6 | 4.69, 5.32, 3.72, 4.75, 2.11, 2.45 | 3.63 | 9.11 | 0.87 | 1032 | Laplace θ sd (ln ℓ₁..₆, ln s², ln σ_n²) = (0.28, 0.28, 0.25, 0.26, 0.25, 0.22, 0.60, 1.17); clipped eigenvalues 0 |
| N4 | P1 | 8.20, 9.69, 7.29, 8.74, 3.92, 4.01 | 6.56 | 17.31 | 1.65 | 2424 |  |
| R4 | house | 0.98, 1.30, 0.91, 1.51, 0.88, 0.82 | 1.04 | 61.87 | 0.95 | 143 |  |
| R4 | S0 | 1.00, 1.30, 0.98, 2.16, 0.88, 0.84 | 1.12 | 60.99 | 0.94 | 149 |  |
| R4 | S1 | 0.74, 0.22, 0.41, 0.85, 0.75, 0.63 | 0.55 | 36.20 | 0.56 | 101 | β̂ (std y / u) = (-1.10, -0.85, -0.72, -0.28, -0.75, -1.35); raw × s_y |
| R4 | S2 | 0.68, 0.22, 0.43, 0.99, 1.02, 0.77 | 0.61 | 38.45 | 0.59 | 102 | ℓ_t 0.27 u; fraction on t 0.49 (restarts 0.48–0.58) |
| R4 | S3 | 0.93, 1.65, 0.93, 2.67, 0.94, 0.83 | 1.20 | 54.75 | 0.84 | 147 | γ̂ = (+0.71, -1.35, +0.19, +0.16, -0.20, -0.26); noise sd at u = ½: 54.7 |
| R4 | S4 | 1.03, 1.34, 1.03, 2.41, 0.90, 0.86 | 1.17 | 65.09 | 1.00 | 149 | noise at floor: True |
| R4 | S5 | 1.00, 1.30, 0.98, 2.16, 0.88, 0.84 | 1.13 | 60.96 | 0.94 | 0 |  |
| R4 | S6 | 1.00, 1.30, 0.98, 2.16, 0.88, 0.84 | 1.12 | 60.99 | 0.94 | 149 | Laplace θ sd (ln ℓ₁..₆, ln s², ln σ_n²) = (0.36, 0.50, 0.39, 0.83, 0.35, 0.37, 0.44, 0.29); clipped eigenvalues 0 |
| R4 | P1 | 1.33, 1.98, 1.39, 2.81, 1.12, 1.11 | 1.53 | 64.63 | 0.99 | 191 |  |

### 4.1 The 12 r1 rows under the N4 best (S2) and selected (P1) candidates vs S0 (held-out z, mean over 10 partitions)

| r1 run_index | N4 observed (h) | z S0 | z S2 | z P1 | z S6 |
|---|---|---|---|---|---|
| 1 | 3695 | -3.51 | -1.79 | -3.29 | -3.01 |
| 2 | 3754 | +0.41 | +0.21 | +0.43 | +0.36 |
| 3 | 3999 | +1.31 | +0.58 | +0.72 | +0.93 |
| 4 | 4786 | +2.12 | +2.86 | +1.61 | +1.80 |
| 5 | 4088 | -0.19 | +0.84 | -0.01 | -0.12 |
| 6 | 4960 | -0.52 | -0.33 | -0.44 | -0.39 |
| 7 | 4548 | -1.18 | -0.97 | -0.88 | -0.85 |
| 8 | 3523 | +1.18 | +0.52 | +0.55 | +0.73 |
| 9 | 4076 | +2.53 | +0.92 | +1.75 | +2.13 |
| 10 | 4291 | +0.22 | +0.12 | +1.03 | +0.34 |
| 11 | 4004 | +1.71 | +0.82 | +1.33 | +1.44 |
| 12 | 4566 | +1.97 | +3.25 | +2.26 | +1.76 |

## 5. Part 3 — scratch re-proposal (`repropose_75.json`, `repropose_75.csv`, `r1_counterfactual_75.csv`; scratch dirs under `scratch/`)

Every variant re-proposes round 2 with the live seed `acq_seed(cfg, 0, 2)` = 20261008 on a scratch lane; the live lane dir, the live r2 wave, `committed_configs_trackB.json` and `arms_E.json` were hashed before and after every run (unchanged, asserted). V5/V6 start from a re-initialised ledger (R, Σ, τ_res restricted to (E1, N4); hv0 for M = 2). The face is u_140 = 0 AND u_274 = 1.

| variant | definition | fits | face count | nearest live-r2 design: median u distance | slots > 0.25 u from live r2 | HV gain of predicted means (exact) | live r2 designs within 1 sd of the committed prediction | note |
|---|---|---|---|---|---|---|---|---|
| V0 | committed (reproduces the live r2) | E1: v2, R4: house, N4: v2 | 9/12 | 0.000 | 0 | 2.124e+12 (now 2.508e+13) | 12/12 (max |z| 0.00) | max |Δu| vs live r2 5.6e-17 |
| V1 | best-N4 (S2 by paired NLPD), R4 and E1 committed | E1: v2, R4: house, N4: v3-S2 | 6/12 | 0.203 | 5 | 2.342e+12 (now 2.508e+13) | 10/12 (max |z| 1.07) |  |
| V2 | best-R4 (P1 by paired NLPD), N4 and E1 committed | E1: v2, R4: v3-P1, N4: v2 | 9/12 | 0.018 | 3 | 2.062e+12 (now 2.508e+13) | 12/12 (max |z| 0.26) |  |
| V3 | best-both (N4 S2, R4 P1) | E1: v2, R4: v3-P1, N4: v3-S2 | 7/12 | 0.083 | 5 | 2.344e+12 (now 2.508e+13) | 10/12 (max |z| 1.07) |  |
| V4 | selected only ({'N4': 'P1'}) | E1: v2, R4: house, N4: v3-P1 | 9/12 | 0.032 | 1 | 2.196e+12 (now 2.508e+13) | 11/12 (max |z| 1.14) |  |
| V5 | collapse (E1, N4), N4 committed; ledger re-initialised (R, Sigma, tau_res for M = 2) | E1: v2, N4: v2 | 7/12 | 0.526 | 6 | 5.344e+09 (now 5.157e+10) | 12/12 (max |z| 0.00) |  |
| V6 | collapse (E1, N4) + best-N4 (S2); ledger re-initialised | E1: v2, N4: v3-S2 | 3/12 | 1.036 | 10 | 6.761e+09 (now 5.157e+10) | 10/12 (max |z| 1.07) |  |

HV gains are computed under each variant's own fits (predicted means differ by fit) and are not comparable across variants; V5/V6 are M = 2 hypervolumes.

### 5.1 Designs per variant (u; MW = u × pmax in `repropose_75.csv`)

**V0** — committed (reproduces the live r2)

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (1.000, 0.000, 0.000, 0.000, 0.074, 1.000) | 1128 | #1 at 0.000 | n0_E:3 at 0.699 | E1 8.102e+09 ± 4.51e+06; R4 1.502e+04 ± 110; N4 4779 ± 75 |
| 2 | (1.000, 0.000, 0.000, 1.000, 0.286, 1.000) | 1436 | #2 at 0.000 | n0_E:15 at 0.701 | E1 8.12e+09 ± 3.8e+06; R4 1.493e+04 ± 104; N4 4434 ± 62.2 |
| 3 | (1.000, 0.000, 0.168, 1.000, 1.000, 1.000) | 1895 | #3 at 0.000 | methods_E_qnehviB_s0_r1:3 at 0.168 | E1 8.143e+09 ± 2.83e+05; R4 1.479e+04 ± 74.5; N4 3865 ± 12 |
| 4 | (1.000, 0.000, 0.621, 1.000, 1.000, 1.000) | 2016 | #4 at 0.000 | methods_E_qnehviB_s0_r1:1 at 0.207 | E1 8.156e+09 ± 3.24e+05; R4 1.472e+04 ± 75.4; N4 3610 ± 13 |
| 5 | (0.727, 0.123, 0.610, 0.464, 0.864, 1.000) | 1773 | #5 at 0.000 | methods_E_qnehviB_s0_r1:11 at 0.584 | E1 8.151e+09 ± 1.22e+06; R4 1.469e+04 ± 75.7; N4 3900 ± 22.4 |
| 6 | (1.000, 0.000, 0.000, 1.000, 1.000, 0.000) | 1103 | #6 at 0.000 | n0_E:43 at 0.706 | E1 8.103e+09 ± 5.44e+06; R4 1.504e+04 ± 111; N4 4776 ± 84.9 |
| 7 | (0.000, 0.000, 1.000, 0.000, 1.000, 1.000) | 1593 | #7 at 0.000 | n0_E:21 at 0.923 | E1 8.129e+09 ± 4.66e+06; R4 1.493e+04 ± 109; N4 4215 ± 72.3 |
| 8 | (0.000, 0.000, 0.478, 0.000, 1.000, 1.000) | 1454 | #8 at 0.000 | n0_E:37 at 0.704 | E1 8.122e+09 ± 3.97e+06; R4 1.492e+04 ± 102; N4 4441 ± 59.7 |
| 9 | (1.000, 0.000, 0.000, 0.000, 0.270, 1.000) | 1241 | #9 at 0.000 | n0_E:29 at 0.726 | E1 8.111e+09 ± 3.89e+06; R4 1.498e+04 ± 104; N4 4627 ± 63.9 |
| 10 | (0.489, 0.000, 0.497, 0.000, 1.000, 1.000) | 1624 | #10 at 0.000 | methods_E_qnehviB_s0_r1:11 at 0.511 | E1 8.135e+09 ± 2.17e+06; R4 1.48e+04 ± 87.5; N4 4190 ± 32.9 |
| 11 | (1.000, 0.000, 0.000, 1.000, 0.000, 1.000) | 1270 | #11 at 0.000 | n0_E:3 at 0.803 | E1 8.108e+09 ± 4.85e+06; R4 1.501e+04 ± 113; N4 4706 ± 78.4 |
| 12 | (0.000, 1.000, 1.000, 0.000, 1.000, 1.000) | 1844 | #12 at 0.000 | n0_E:14 at 0.694 | E1 8.141e+09 ± 5.07e+06; R4 1.492e+04 ± 112; N4 3864 ± 77.8 |

**V1** — best-N4 (S2 by paired NLPD), R4 and E1 committed

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (0.000, 0.000, 0.000, 0.000, 0.000, 0.000) | 0 | #1 at 1.416 | n0_E:1 at 0.809 | E1 8.068e+09 ± 6.71e+06; R4 1.515e+04 ± 120; N4 5107 ± 315 |
| 2 | (1.000, 0.000, 0.000, 0.000, 0.050, 1.000) | 1114 | #1 at 0.024 | n0_E:3 at 0.699 | E1 8.101e+09 ± 4.6e+06; R4 1.502e+04 ± 111; N4 4781 ± 59.7 |
| 3 | (0.000, 1.000, 1.000, 1.000, 1.000, 1.000) | 2029 | #12 at 1.000 | n0_E:40 at 0.641 | E1 8.145e+09 ± 4.81e+06; R4 1.491e+04 ± 109; N4 3704 ± 66.7 |
| 4 | (1.000, 0.085, 0.680, 0.571, 1.000, 1.000) | 1973 | #5 at 0.333 | methods_E_qnehviB_s0_r1:1 at 0.511 | E1 8.157e+09 ± 1.08e+06; R4 1.47e+04 ± 75.3; N4 3621 ± 20.5 |
| 5 | (1.000, 0.000, 0.000, 1.000, 0.264, 1.000) | 1424 | #2 at 0.021 | n0_E:15 at 0.710 | E1 8.119e+09 ± 3.86e+06; R4 1.494e+04 ± 105; N4 4444 ± 53.6 |
| 6 | (0.691, 0.000, 0.588, 0.406, 1.000, 1.000) | 1792 | #5 at 0.197 | methods_E_qnehviB_s0_r1:11 at 0.522 | E1 8.147e+09 ± 1.38e+06; R4 1.472e+04 ± 78.8; N4 3926 ± 21.2 |
| 7 | (0.000, 0.000, 0.493, 0.000, 1.000, 1.000) | 1457 | #8 at 0.014 | n0_E:37 at 0.714 | E1 8.122e+09 ± 3.98e+06; R4 1.491e+04 ± 102; N4 4422 ± 49 |
| 8 | (1.000, 0.000, 0.000, 1.000, 0.000, 1.000) | 1270 | #11 at 0.000 | n0_E:3 at 0.803 | E1 8.108e+09 ± 4.85e+06; R4 1.501e+04 ± 113; N4 4667 ± 60.9 |
| 9 | (1.000, 0.000, 0.000, 1.000, 0.636, 1.000) | 1639 | #2 at 0.350 | methods_E_qnehviB_s0_r1:3 at 0.364 | E1 8.13e+09 ± 2.47e+06; R4 1.485e+04 ± 88.9; N4 4212 ± 37.4 |
| 10 | (1.000, 1.000, 0.041, 0.000, 1.000, 1.000) | 1926 | #5 at 1.184 | n0_E:14 at 0.880 | E1 8.142e+09 ± 4.35e+06; R4 1.489e+04 ± 110; N4 3885 ± 61.5 |
| 11 | (1.000, 0.000, 0.000, 1.000, 1.000, 0.000) | 1103 | #6 at 0.000 | n0_E:43 at 0.706 | E1 8.103e+09 ± 5.44e+06; R4 1.504e+04 ± 111; N4 4808 ± 67.5 |
| 12 | (0.676, 0.221, 0.621, 0.631, 0.807, 1.000) | 1781 | #5 at 0.209 | methods_E_qnehviB_s0_r1:9 at 0.482 | E1 8.154e+09 ± 1.12e+06; R4 1.468e+04 ± 74.7; N4 3869 ± 19.7 |

**V2** — best-R4 (P1 by paired NLPD), N4 and E1 committed

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (1.000, 0.000, 0.000, 1.000, 1.000, 0.000) | 1103 | #6 at 0.000 | n0_E:43 at 0.706 | E1 8.103e+09 ± 5.44e+06; R4 1.506e+04 ± 109; N4 4776 ± 84.9 |
| 2 | (1.000, 0.000, 0.172, 1.000, 1.000, 1.000) | 1895 | #3 at 0.003 | methods_E_qnehviB_s0_r1:3 at 0.172 | E1 8.143e+09 ± 2.83e+05; R4 1.479e+04 ± 75.5; N4 3863 ± 12 |
| 3 | (1.000, 0.000, 0.000, 1.000, 0.290, 1.000) | 1438 | #2 at 0.004 | n0_E:15 at 0.700 | E1 8.12e+09 ± 3.78e+06; R4 1.493e+04 ± 101; N4 4431 ± 62.1 |
| 4 | (1.000, 0.000, 0.621, 1.000, 1.000, 1.000) | 2016 | #4 at 0.000 | methods_E_qnehviB_s0_r1:1 at 0.207 | E1 8.156e+09 ± 3.24e+05; R4 1.472e+04 ± 75.4; N4 3610 ± 13 |
| 5 | (1.000, 0.000, 0.000, 0.000, 0.106, 1.000) | 1146 | #1 at 0.032 | n0_E:3 at 0.701 | E1 8.104e+09 ± 4.39e+06; R4 1.502e+04 ± 107; N4 4752 ± 72.7 |
| 6 | (0.000, 1.000, 1.000, 0.000, 1.000, 1.000) | 1844 | #12 at 0.000 | n0_E:14 at 0.694 | E1 8.141e+09 ± 5.07e+06; R4 1.491e+04 ± 109; N4 3864 ± 77.8 |
| 7 | (0.000, 0.000, 1.000, 0.000, 1.000, 1.000) | 1593 | #7 at 0.000 | n0_E:21 at 0.923 | E1 8.129e+09 ± 4.66e+06; R4 1.493e+04 ± 101; N4 4215 ± 72.3 |
| 8 | (0.000, 0.000, 0.244, 1.000, 1.000, 1.000) | 1576 | #5 at 0.992 | methods_E_qnehviB_s0_r1:12 at 0.227 | E1 8.119e+09 ± 6.33e+05; R4 1.497e+04 ± 77.8; N4 4415 ± 16.2 |
| 9 | (1.000, 0.000, 0.000, 1.000, 0.635, 1.000) | 1638 | #2 at 0.349 | methods_E_qnehviB_s0_r1:3 at 0.365 | E1 8.13e+09 ± 2.48e+06; R4 1.485e+04 ± 87.2; N4 4192 ± 43.8 |
| 10 | (0.685, 0.197, 0.602, 1.000, 0.775, 1.000) | 1823 | #4 at 0.435 | methods_E_qnehviB_s0_r1:9 at 0.289 | E1 8.153e+09 ± 9.26e+05; R4 1.47e+04 ± 74.3; N4 3873 ± 17.4 |
| 11 | (0.603, 0.000, 0.516, 0.000, 0.835, 1.000) | 1572 | #10 at 0.201 | methods_E_qnehviB_s0_r1:11 at 0.432 | E1 8.137e+09 ± 1.9e+06; R4 1.478e+04 ± 79.9; N4 4206 ± 31.8 |
| 12 | (1.000, 0.000, 0.000, 0.000, 0.314, 1.000) | 1267 | #9 at 0.044 | methods_E_qnehviB_s0_r1:10 at 0.686 | E1 8.113e+09 ± 3.77e+06; R4 1.497e+04 ± 99.7; N4 4597 ± 61.9 |

**V3** — best-both (N4 S2, R4 P1)

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (0.000, 1.000, 1.000, 1.000, 1.000, 1.000) | 2029 | #12 at 1.000 | n0_E:40 at 0.641 | E1 8.145e+09 ± 4.81e+06; R4 1.49e+04 ± 106; N4 3704 ± 66.7 |
| 2 | (1.000, 0.000, 0.000, 0.000, 0.073, 1.000) | 1127 | #1 at 0.000 | n0_E:3 at 0.699 | E1 8.102e+09 ± 4.51e+06; R4 1.503e+04 ± 109; N4 4763 ± 58.5 |
| 3 | (1.000, 0.000, 0.000, 1.000, 0.277, 1.000) | 1431 | #2 at 0.009 | n0_E:15 at 0.705 | E1 8.12e+09 ± 3.82e+06; R4 1.494e+04 ± 101; N4 4435 ± 53.4 |
| 4 | (1.000, 0.000, 0.626, 1.000, 1.000, 1.000) | 2017 | #4 at 0.004 | methods_E_qnehviB_s0_r1:1 at 0.211 | E1 8.156e+09 ± 3.25e+05; R4 1.472e+04 ± 75.5; N4 3597 ± 10.9 |
| 5 | (0.000, 0.010, 0.000, 0.000, 0.000, 0.000) | 2 | #1 at 1.416 | n0_E:1 at 0.804 | E1 8.068e+09 ± 6.67e+06; R4 1.519e+04 ± 120; N4 5107 ± 314 |
| 6 | (0.000, 1.000, 0.587, 1.000, 1.000, 1.000) | 1919 | #12 at 1.082 | n0_E:40 at 0.635 | E1 8.139e+09 ± 4.61e+06; R4 1.491e+04 ± 101; N4 3871 ± 60.6 |
| 7 | (1.000, 0.000, 0.000, 0.000, 0.404, 1.000) | 1319 | #9 at 0.134 | methods_E_qnehviB_s0_r1:10 at 0.596 | E1 8.116e+09 ± 3.51e+06; R4 1.495e+04 ± 96.6; N4 4527 ± 50 |
| 8 | (0.476, 0.000, 0.469, 0.000, 1.000, 1.000) | 1612 | #10 at 0.032 | methods_E_qnehviB_s0_r1:11 at 0.524 | E1 8.134e+09 ± 2.19e+06; R4 1.481e+04 ± 82.9; N4 4234 ± 29.6 |
| 9 | (1.000, 0.000, 0.000, 1.000, 0.621, 1.000) | 1630 | #2 at 0.335 | methods_E_qnehviB_s0_r1:3 at 0.379 | E1 8.13e+09 ± 2.54e+06; R4 1.485e+04 ± 87.8; N4 4220 ± 38.4 |
| 10 | (0.703, 0.203, 0.589, 1.000, 0.772, 1.000) | 1826 | #4 at 0.427 | methods_E_qnehviB_s0_r1:9 at 0.306 | E1 8.153e+09 ± 9.41e+05; R4 1.47e+04 ± 74.4; N4 3829 ± 19.8 |
| 11 | (1.000, 0.000, 0.000, 1.000, 0.000, 1.000) | 1270 | #11 at 0.000 | n0_E:3 at 0.803 | E1 8.108e+09 ± 4.85e+06; R4 1.502e+04 ± 113; N4 4667 ± 60.9 |
| 12 | (1.000, 0.000, 0.000, 1.000, 1.000, 0.000) | 1103 | #6 at 0.000 | n0_E:43 at 0.706 | E1 8.103e+09 ± 5.44e+06; R4 1.506e+04 ± 109; N4 4808 ± 67.5 |

**V4** — selected only ({'N4': 'P1'})

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (1.000, 0.000, 0.000, 1.000, 0.000, 1.000) | 1270 | #11 at 0.000 | n0_E:3 at 0.803 | E1 8.108e+09 ± 4.85e+06; R4 1.501e+04 ± 113; N4 4697 ± 67.2 |
| 2 | (1.000, 0.000, 0.000, 1.000, 0.312, 1.000) | 1451 | #2 at 0.026 | methods_E_qnehviB_s0_r1:3 at 0.688 | E1 8.121e+09 ± 3.72e+06; R4 1.493e+04 ± 103; N4 4396 ± 50.7 |
| 3 | (1.000, 0.000, 0.170, 1.000, 1.000, 1.000) | 1895 | #3 at 0.002 | methods_E_qnehviB_s0_r1:3 at 0.170 | E1 8.143e+09 ± 2.83e+05; R4 1.479e+04 ± 74.5; N4 3875 ± 21.2 |
| 4 | (0.744, 0.142, 0.599, 0.523, 0.861, 1.000) | 1790 | #5 at 0.065 | n0_E:7 at 0.563 | E1 8.152e+09 ± 1.18e+06; R4 1.469e+04 ± 75.1; N4 3882 ± 23.8 |
| 5 | (1.000, 0.000, 0.000, 1.000, 1.000, 0.000) | 1103 | #6 at 0.000 | n0_E:43 at 0.706 | E1 8.103e+09 ± 5.44e+06; R4 1.504e+04 ± 111; N4 4798 ± 71 |
| 6 | (1.000, 0.000, 0.638, 1.000, 1.000, 1.000) | 2020 | #4 at 0.017 | methods_E_qnehviB_s0_r1:1 at 0.224 | E1 8.156e+09 ± 3.28e+05; R4 1.472e+04 ± 75.5; N4 3627 ± 21.4 |
| 7 | (1.000, 0.000, 0.000, 1.000, 0.603, 1.000) | 1619 | #2 at 0.317 | methods_E_qnehviB_s0_r1:3 at 0.397 | E1 8.13e+09 ± 2.63e+06; R4 1.486e+04 ± 90.5; N4 4186 ± 39.6 |
| 8 | (0.000, 0.000, 0.517, 0.000, 1.000, 1.000) | 1464 | #8 at 0.039 | n0_E:37 at 0.730 | E1 8.123e+09 ± 4.01e+06; R4 1.491e+04 ± 103; N4 4451 ± 51.9 |
| 9 | (1.000, 0.000, 0.000, 0.000, 0.028, 1.000) | 1101 | #1 at 0.045 | n0_E:3 at 0.700 | E1 8.1e+09 ± 4.69e+06; R4 1.502e+04 ± 111; N4 4869 ± 66.8 |
| 10 | (0.502, 0.000, 0.544, 0.000, 1.000, 1.000) | 1641 | #10 at 0.048 | methods_E_qnehviB_s0_r1:11 at 0.503 | E1 8.136e+09 ± 2.17e+06; R4 1.479e+04 ± 87.6; N4 4168 ± 31.6 |
| 11 | (1.000, 0.000, 0.000, 1.000, 0.165, 1.000) | 1366 | #2 at 0.121 | n0_E:15 at 0.758 | E1 8.115e+09 ± 4.18e+06; R4 1.496e+04 ± 108; N4 4527 ± 56.5 |
| 12 | (0.000, 1.000, 1.000, 0.000, 1.000, 1.000) | 1844 | #12 at 0.000 | n0_E:14 at 0.694 | E1 8.141e+09 ± 5.07e+06; R4 1.492e+04 ± 112; N4 3886 ± 65.6 |

**V5** — collapse (E1, N4), N4 committed; ledger re-initialised (R, Sigma, tau_res for M = 2)

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (1.000, 0.000, 0.000, 1.000, 1.000, 0.000) | 1103 | #6 at 0.000 | n0_E:43 at 0.706 | E1 8.103e+09 ± 5.44e+06; N4 4776 ± 84.9 |
| 2 | (0.000, 0.000, 0.243, 1.000, 1.000, 1.000) | 1576 | #5 at 0.992 | methods_E_qnehviB_s0_r1:12 at 0.226 | E1 8.119e+09 ± 6.32e+05; N4 4415 ± 16.2 |
| 3 | (1.000, 0.000, 0.000, 0.000, 0.013, 1.000) | 1092 | #1 at 0.061 | n0_E:3 at 0.700 | E1 8.099e+09 ± 4.77e+06; N4 4833 ± 80.6 |
| 4 | (0.000, 1.000, 1.000, 1.000, 1.000, 1.000) | 2029 | #12 at 1.000 | n0_E:40 at 0.641 | E1 8.145e+09 ± 4.81e+06; N4 3819 ± 76.8 |
| 5 | (0.000, 1.000, 0.000, 1.000, 1.000, 0.000) | 1015 | #6 at 1.414 | n0_E:24 at 0.809 | E1 8.096e+09 ± 6.08e+06; N4 4909 ± 88.6 |
| 6 | (0.000, 1.000, 1.000, 0.000, 1.000, 1.000) | 1844 | #12 at 0.000 | n0_E:14 at 0.694 | E1 8.141e+09 ± 5.07e+06; N4 3864 ± 77.8 |
| 7 | (1.000, 0.000, 0.624, 1.000, 1.000, 1.000) | 2017 | #4 at 0.003 | methods_E_qnehviB_s0_r1:1 at 0.210 | E1 8.156e+09 ± 3.25e+05; N4 3609 ± 13 |
| 8 | (0.000, 1.000, 0.126, 1.000, 1.000, 1.000) | 1795 | #12 at 1.328 | n0_E:24 at 0.551 | E1 8.128e+09 ± 4.73e+06; N4 4220 ± 70 |
| 9 | (0.000, 0.000, 0.000, 1.000, 0.494, 1.000) | 1218 | #2 at 1.021 | methods_E_qnehviB_s0_r1:6 at 0.383 | E1 8.107e+09 ± 1.52e+06; N4 4678 ± 35.3 |
| 10 | (0.000, 0.000, 1.000, 0.000, 1.000, 1.000) | 1593 | #7 at 0.000 | n0_E:21 at 0.923 | E1 8.129e+09 ± 4.66e+06; N4 4215 ± 72.3 |
| 11 | (0.000, 0.000, 0.126, 1.000, 1.000, 1.000) | 1545 | #3 at 1.001 | methods_E_qnehviB_s0_r1:12 at 0.109 | E1 8.115e+09 ± 4.1e+05; N4 4489 ± 13.4 |
| 12 | (1.000, 0.000, 0.000, 1.000, 0.000, 1.000) | 1270 | #11 at 0.000 | n0_E:3 at 0.803 | E1 8.108e+09 ± 4.85e+06; N4 4706 ± 78.4 |

**V6** — collapse (E1, N4) + best-N4 (S2); ledger re-initialised

| slot | u (110, 140, 146, 163, 270, 274) | MW | nearest live r2 | nearest evaluated | predicted mean ± sd |
|---|---|---|---|---|---|
| 1 | (0.000, 0.000, 0.000, 0.000, 0.000, 0.000) | 0 | #1 at 1.416 | n0_E:1 at 0.809 | E1 8.068e+09 ± 6.71e+06; N4 5107 ± 315 |
| 2 | (0.000, 1.000, 1.000, 1.000, 1.000, 1.000) | 2029 | #12 at 1.000 | n0_E:40 at 0.641 | E1 8.145e+09 ± 4.81e+06; N4 3704 ± 66.7 |
| 3 | (0.000, 1.000, 0.000, 1.000, 0.000, 1.000) | 1182 | #11 at 1.414 | n0_E:48 at 0.673 | E1 8.104e+09 ± 4.62e+06; N4 4750 ± 61.3 |
| 4 | (0.000, 0.000, 0.246, 1.000, 1.000, 1.000) | 1577 | #5 at 0.991 | methods_E_qnehviB_s0_r1:12 at 0.229 | E1 8.119e+09 ± 6.37e+05; N4 4420 ± 13.9 |
| 5 | (0.000, 1.000, 0.566, 1.000, 1.000, 1.000) | 1913 | #12 at 1.090 | n0_E:40 at 0.642 | E1 8.139e+09 ± 4.61e+06; N4 3882 ± 60.5 |
| 6 | (0.000, 1.000, 0.083, 1.000, 1.000, 1.000) | 1784 | #12 at 1.357 | n0_E:24 at 0.545 | E1 8.127e+09 ± 4.76e+06; N4 4202 ± 60.3 |
| 7 | (0.000, 1.000, 0.000, 1.000, 1.000, 0.000) | 1015 | #6 at 1.414 | n0_E:24 at 0.809 | E1 8.096e+09 ± 6.08e+06; N4 4872 ± 67.8 |
| 8 | (0.199, 1.000, 1.000, 1.000, 1.000, 1.000) | 2097 | #12 at 1.020 | n0_E:40 at 0.663 | E1 8.154e+09 ± 4.58e+06; N4 3603 ± 67.4 |
| 9 | (1.000, 0.000, 0.000, 0.000, 0.000, 1.000) | 1085 | #1 at 0.074 | n0_E:3 at 0.701 | E1 8.099e+09 ± 4.83e+06; N4 4819 ± 62.6 |
| 10 | (1.000, 0.000, 0.000, 1.000, 0.005, 1.000) | 1273 | #11 at 0.005 | n0_E:3 at 0.803 | E1 8.108e+09 ± 4.82e+06; N4 4662 ± 60.6 |
| 11 | (1.000, 1.000, 0.552, 0.000, 1.000, 1.000) | 2062 | #5 at 1.040 | n0_E:14 at 0.500 | E1 8.158e+09 ± 3.29e+06; N4 3582 ± 49.8 |
| 12 | (0.000, 1.000, 0.741, 1.000, 1.000, 1.000) | 1960 | #12 at 1.033 | n0_E:40 at 0.605 | E1 8.142e+09 ± 4.63e+06; N4 3795 ± 61.7 |

### 5.2 The 12 LIVE r2 designs under each variant's fits (z = (committed mean − variant mean) / variant sd)

| variant | objectives | live r2 #1 | live r2 #2 | live r2 #3 | live r2 #4 | live r2 #5 | live r2 #6 | live r2 #7 | live r2 #8 | live r2 #9 | live r2 #10 | live r2 #11 | live r2 #12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V0 | E1, R4, N4 | +0.00 / -0.00 / +0.00 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 / -0.00 | +0.00 / +0.00 / -0.00 | -0.00 / -0.00 / +0.00 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 / +0.00 | +0.00 / -0.00 / +0.00 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 / +0.00 | +0.00 / +0.00 / +0.00 |
| V1 | E1, R4, N4 | +0.00 / -0.00 / +0.28 | +0.00 / +0.00 / +0.11 | +0.00 / +0.00 / +0.22 | +0.00 / +0.00 / +1.03 | -0.00 / -0.00 / -0.05 | +0.00 / +0.00 / -0.47 | +0.00 / +0.00 / -1.07 | +0.00 / -0.00 / +0.27 | +0.00 / +0.00 / +0.17 | +0.00 / +0.00 / -0.90 | +0.00 / +0.00 / +0.64 | +0.00 / +0.00 / -0.77 |
| V2 | E1, R4, N4 | +0.00 / -0.16 / +0.00 | +0.00 / -0.02 / +0.00 | +0.00 / -0.03 / -0.00 | +0.00 / +0.07 / -0.00 | -0.00 / -0.26 / +0.00 | +0.00 / -0.20 / +0.00 | +0.00 / +0.01 / +0.00 | +0.00 / -0.18 / +0.00 | +0.00 / -0.01 / +0.00 | +0.00 / -0.10 / +0.00 | +0.00 / -0.17 / +0.00 | +0.00 / +0.06 / +0.00 |
| V3 | E1, R4, N4 | +0.00 / -0.16 / +0.28 | +0.00 / -0.02 / +0.11 | +0.00 / -0.03 / +0.22 | +0.00 / +0.07 / +1.03 | -0.00 / -0.26 / -0.05 | +0.00 / -0.20 / -0.47 | +0.00 / +0.01 / -1.07 | +0.00 / -0.18 / +0.27 | +0.00 / -0.01 / +0.17 | +0.00 / -0.10 / -0.90 | +0.00 / -0.17 / +0.64 | +0.00 / +0.06 / -0.77 |
| V4 | E1, R4, N4 | +0.00 / -0.00 / -0.75 | +0.00 / +0.00 / +0.32 | +0.00 / +0.00 / -0.50 | +0.00 / +0.00 / -1.14 | -0.00 / -0.00 / -0.17 | +0.00 / +0.00 / -0.31 | +0.00 / +0.00 / -0.57 | +0.00 / -0.00 / -0.58 | +0.00 / +0.00 / -0.63 | +0.00 / +0.00 / -0.25 | +0.00 / +0.00 / +0.14 | +0.00 / +0.00 / -0.34 |
| V5 | E1, N4 | +0.00 / +0.00 | +0.00 / +0.00 | +0.00 / -0.00 | +0.00 / -0.00 | -0.00 / +0.00 | +0.00 / +0.00 | +0.00 / +0.00 | +0.00 / +0.00 | +0.00 / +0.00 | +0.00 / +0.00 | +0.00 / +0.00 | +0.00 / +0.00 |
| V6 | E1, N4 | +0.00 / +0.28 | +0.00 / +0.11 | +0.00 / +0.22 | +0.00 / +1.03 | -0.00 / -0.05 | +0.00 / -0.47 | +0.00 / -1.07 | +0.00 / +0.27 | +0.00 / +0.17 | +0.00 / -0.90 | +0.00 / +0.64 | +0.00 / -0.77 |

### 5.3 Would r1 have differed? (fit on the 48 starts, live r1 seed 20261007, scratch round 1)

| variant | fits (n = 48) | face count | median u distance to the nearest actual r1 design | slots > 0.25 u | per slot: nearest actual r1 run_index at distance |
|---|---|---|---|---|---|
| V0 | E1: v2, R4: house, N4: v2 | 12/12 | 0.000 | 0 | #1 at 0.00, #2 at 0.00, #3 at 0.00, #4 at 0.00, #5 at 0.00, #6 at 0.00, #7 at 0.00, #8 at 0.00, #9 at 0.00, #10 at 0.00, #11 at 0.00, #12 at 0.00 |
| V3 | E1: v2, R4: v3-P1, N4: v3-S2 | 11/12 | 0.084 | 1 | #1 at 0.11, #4 at 0.15, #5 at 0.00, #8 at 0.17, #3 at 0.00, #12 at 0.03, #6 at 0.11, #5 at 1.00, #10 at 0.00, #2 at 0.00, #7 at 0.21, #9 at 0.06 |

## 6. The four E-D8 options and their pre-registered conditions

| option | pre-registered condition | what the data give | verdict |
|---|---|---|---|
| release the re-proposed r2 (prompt 76) | a selectable candidate for N4 AND R4, both passing the deployment check | N4 selectable P1 (deploy FAIL); R4 none | NOT MET |
| release the old r2 as is | no selectable candidate AND the 12 live r2 designs within 1 sd under the best candidates — read as the SELECTED fit (V4, primary) and best-both (V3, secondary) | N4 has 6 selectable (first clause fails); V4 (N4 P1): 11/12 within 1 sd, 1 slots > 0.25 u, median 0.032 u; V3: 10/12, 5 slots, median 0.083 u | NOT MET |
| collapse R4 → (E1, N4) | R4 best LOOCV Q² at n = 60 < 0.5 (`rts_criteria_E_decision.json`) | best Q² 0.590 (S3); committed house 0.511; margin above 0.5: +0.011 (house), +0.090 (best) | NOT MET |
| stop arm B | no selectable for either AND V3 vs V0 nearest distance > 0.25 u for >= 6 slots AND deployment fails for both | N4 selectable exists; V3 slots > 0.25 u: 5; deploy best N4 FAIL, R4 FAIL | NOT MET |

No option meets its pre-registered condition. The facts the PI decides on: N4 passes the line under five structures and none of them repairs the r1 rows or the prospective check; R4 passes under nothing; R4 and E1 sit at the tail of their own correct-model null on both statistics — evidence of miscalibration, not only of a harsh line; N4 sits at the 20th percentile; the N4 model choice moves the batch (V1: 5 slots > 0.25 u from the live r2, face count 6/12 vs 9/12) while the R4 choice barely moves it (V2: 3 slots, median distance 0.018 u) and the selected N4 fit gives V4: 1 slots, median 0.032 u, 11/12 within 1 sd.

## 7. Files

- Code: `harness_75.py`, `fit_v3.py`, `part0_75.py`, `profile_75.py`, `remodel_75.py`, `repropose_scratch_75.py`, `report_75.py`; tests `tests/test_remodel_75.py` (+ `tests/remodel_75_frozen_predict_raw.npz`). Plug-in edits: `common_E.gp_fitters` (v3), `qnehvi_E.ObjGP` (v3 branch, `_NegMean`, `fit_v3`), `wave_writer_E.build_round_wave(waves_root=)`, `acquire_E.propose_round` (passes `lane.waves_root`).
- Part 0: `baseline_points_75.csv`, `baseline_75.json`, `rowz_75.csv`, `dropone_75.csv`, `row48_75.csv`, `part0_75.json`, `figs/fig_rowz_75.png`.
- Part 1: `profile_75.csv`, `profile_75.json`, `null_N4.csv`, `null_R4.csv`, `null_E1.csv`, `null_75.csv`, `figs/fig_profile_75.png`, `figs/fig_null_75.png`.
- Part 2: `points_<obj>_<cand>.csv`, `fit_<obj>_<cand>.json`, `candidates_75.csv`, `selection_75.json`, `figs/fig_parity_cv_*.png`, `figs/fig_z_cv_*.png`, `figs/fig_n48_to_r1.png`, `figs/fig_hyper_75.png`.
- Part 3: `repropose_75.json`, `repropose_75.csv`, `r1_counterfactual_75.csv`, `scratch/<variant>/` (scratch lane, scratch committed json, scratch wave).
- `PROGRESS.md` (timestamped steps), `logs/` (untracked run logs).

## 8. Recipe for prompt 76 (the live plug-in; gated on a human reading this report)

1. Decide the fit per objective from §3 and §6. Write it into `analysis/rts_rule_E/committed_configs_trackB.json`: `objectives.<id>.fit_definition = "v3-<S>"` and `objectives.<id>.structure = "<S>"` (S5: `v3-S0` with `cfg` transform `log1p`); `common_E.gp_fitters` and `qnehvi_E.ObjGP` already read it (test 7, 12). Keep `sigma_c`. Record the change in the json's `fit_definition_amendment` and in PROGRESS.md.
2. Supersede the held r2: `git mv waves/methods_E_qnehviB_s0_r2 waves/methods_E_qnehviB_s0_r2_SUPERSEDED_<date>` (`build_round_wave` refuses an existing dir); remove record "2" from `analysis/methods_E/qnehvi_B/s0/round_records.json` (`write_round_section` merges into an existing record); delete the ROUND_LOG block between `<!-- BEGIN r2 -->` and `<!-- END r2 -->`; archive `HOLD_FOR_KAY_r2.md` (`write_hold` overwrites it without a check). No `waves/<wave>/SUBMITTED` or `extracts/<wave>/COLLECTED` marker exists for r2 (asserted before the move).
3. Re-propose on the real lane with `acquire_E.propose_round(lane, 2)` from a Python session (never `acquire_E.py run`: it pulls, rebases, hits the double-spend guard and commits a FAILED marker). The seed is `acq_seed(cfg, 0, 2)` = 20261008, so the new designs differ from the held r2 only through the fits; compare them with `scratch/<variant>/waves/methods_E_qnehviB_s0_r2/design_matrix.csv` from this prompt (same seed, same code) to 1e-10 as the acceptance check.
4. The hold re-arms itself (`hold_after_round = 1`): `HOLD_FOR_KAY_r2.md` and the wave marker are rewritten; Kay releases as before.
5. Grading rules unchanged: C2/C3 at q = 12 read `predictions.csv` of the new wave; the calibration of the r2 grading uses the new fits' bands.
6. Tests to run after the edit: `tests/test_remodel_75.py` (12 must pass for the chosen structure; 11 for the untouched house/v2 paths) and `tests/test_methods_E_acquire.py`.
