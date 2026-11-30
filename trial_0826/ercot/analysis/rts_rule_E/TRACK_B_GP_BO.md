# TRACK_B_GP_BO — track B GPs, EMULATOR BO, A-vs-B comparison (prompt 71 v1.1)

**STATUS: PROVISIONAL / EMULATOR.** Track B = (E1, R4, N4) and the co-equal alternative B′ = (V1, E1, R4) are
prompt 69's provisional vectors (the three acceptance reviewers split 2–1 on N4 vs V1; Kay decides). Every
BO number here is an EMULATOR number (truth = posterior mean of a committed GP + Σ_c chatter; no PCM ran).
Nothing enters a ledger, the plan or a decision row. Branch `ercot/71-trackB-gp-bo` (worktree `RTS-GMLC-e71`)
on `ercot/69-rts-criteria` @ dc5c5b9 (= tx123 c1b1dd3 + the two 69 commits). Output dir `analysis/rts_rule_E/`
only. The holdout (random_E) is RETIRED (exposure 10/24) and was never read; track B is graded by LOO and by a
repeated 6-fold CV only (§1). Python `/opt/anaconda3/envs/bogp-botorch/bin/python`.

Files: `gp_trackB.py` (§1), `emulator_B.py` (§2), `compare_AB.py` (§3), `test_trackB.py` (13 toy tests),
`committed_configs_trackB.json` / `committed_configs_trackBalt.json`, `design_space_E_trackBalt.json`,
`arms_E_track{B,Balt}_emulator.json`, `gp_trackB_*.csv`, `emulator_B_*{,_Balt}.csv/json`, `compare_AB*.csv`,
`compare_AB_tables.md` (every table of §3 in full), `emu_root/` (55 lanes + emulated waves), `runs_compact_B/`,
`figs/fig_trackB_*.png`, `figs/fig_B_*{,_Balt}.png`, `figs/fig_AB_panels.png`, `figs/fig_AB_share.png`.
Acceptance fixes (statistics + audience reviews, 2026-11-30) are applied in place; numbers are unchanged unless stated.

## 0. Answer (five sentences)

1. **B's GPs:** V1 and E1 are track A's committed entries copied verbatim (V1 house rbf+std, E1 fit v2 m52+std;
   the study reproduces both to ≤ 7e-5); the two new objectives were refit by the 54 Part B procedure at n = 48 under
   the pre-registered §9.3 rule, which commits **N4 to fit v2** (m52+std; converged, mode gap 97.7 nats; LOO NLPD
   4.439 vs house 5.165, −0.726 ± 0.049 paired se; LOO cov95 47/48; CV coverage 0.908, rms z 1.19) and **R4 to the
   house fit** (m52+std; its v2 arm rbf+std converged and passed (i)–(iii) — NLPD 5.757 vs 5.801, −0.044 ± 0.021;
   cov95 45/48 — but failed (iv): CV coverage 0.852, rms z 1.44; the house fit fails (iv) as well, 0.865 / 1.33, so
   **R4 is FLAGGED: no fit definition passes (iv)**; the seat is prompt 69's decision; for the real round inflate R4's
   predictive sd by its CV rms z (1.33) when reading C2, or rely on C2 as the live check).
2. **B's emulator BO:** qNEHVI (M = 3, q = 8, cap 4, 5 clean lanes) reaches **0.904–0.917** (mean 0.911) of B's
   best-known HV at r4 from 0.599 at r0, against a plug-in-spread baseline of 0.855 and a random-vertices p95 of 0.795;
   B′ reaches **0.906–0.932** (mean 0.923) from 0.611 (plug-in spread 0.825, vertices p95 0.822); the machinery took
   every expected step (C1 20/20 per track, C2 0 (B) / 1 (B′) fires, C3 0, no halt, τ_exact = 0 → cap-only), and
   the A diagonal reproduces 66's 0.971–0.980. M caveat: 0.904–0.917 at M = 3 and 0.971–0.980 at M = 2 are fractions
   of different references (Ref_B is 12 % above its own Sobol front, 1.027 × its polished front, and is less certain
   than Ref_A at 1.017 ×), so the two fractions are not a ranking of the tracks.
3. **Cross-evaluation (§9.4, 3 × 3):** A's lane designs evaluated under B's truth give 0.788 of B's reference, i.e.
   **0.61 of B's BO gain**, and B's designs under A give 0.869 (**0.66 of A's gain**); B′ sits between: its designs
   deliver 0.89 of A's gain and 0.80 of B's, while A's designs deliver 0.78 of B′'s gain and B's 0.85 (table in §3.2). Both off-diagonal shares between A and B
   (0.61, 0.66) lie within the random-vertex band of the receiving column (random 32-of-64 vertices deliver 0.72 of A's
   gain and 0.55 of B's; a random 32 of the plug-in front 0.90 and 0.68), so the share mostly measures the geometric
   overlap of the two objective spaces, not a transferable BO value; and Ref_Y includes Y's own lane designs (1.027 ×
   polished for B, 1.019 × for B′, 1.017 × for A), which favours Cell(Y, Y) mildly.
4. **What differs:** B explores the interior rather than the box corners (r1 exact-vertex fraction 0.125 vs A's
   0.525; 37 of 40 r1 designs unique vs 24; site 110 at pmax in 14 of 40 r1 designs vs 5 for A; site 274 at pmax in
   40 of 40), its M-general K2 knee is the vertex 110+163+270+274 at pmax (E1 $8,134–8,137M, R4 14,820–14,843
   on/offs, N4 3,975–4,039 line-h on every lane) and not A's 140+163+270+274 knee — a move A's truth prices at $10.3M
   more E1 for 0.10 TWh less V1 (1.608 TWh / $8,135.8M against A's knee 1.711 TWh / $8,125.5M) — BO beats the plug-in
   spread by +0.056 (B) and +0.097 (B′) against +0.010 for A (a gap confounded with M: 32 spread points cover a 1-D
   front far better than a 2-D surface, so it is not read as "exploration pays"), and a round costs 30 s against 8.5 s.
5. **What this cannot show:** the GPs are graded by LOO and CV only (no holdout; the CV agrees in direction with the
   holdout on both copied ids — V1 v2 rejected, E1 v2 accepted; n = 2 — V1-v2 passes (i)–(iii) with LOO NLPD
   10.795 < 11.733 and cov95 44/48 and is rejected by (iv), coverage 0.856, rms z 1.33, where the holdout gave 37/48:
   LOO on a Sobol prefix is optimistic, 54 §13.1b), and the BO numbers are emulator numbers on GP truths (R4's truth is a short-lengthscale
   house surface with LOO RMSE 0.15 of its range and Q² 0.53, so the emulator inherits a rough, under-covered
   surface; the single-objective R4 run beats random-8 on only 2 of 3 seeds, 0.71 vs 0.79 σ_c, because R4's whole
   range is 8 σ_c and the starts already sit within 1 σ_c of f*); the vectors are PROVISIONAL.

**R4 at seat level.** The real round would optimise R4 on a GP whose LOO RMSE is 0.15 of the observed range (Q²
0.53; the thinnest surface of the five readable candidates in 69) and whose emulator truth is the same rough,
short-lengthscale surface, so the 0.911 HV fraction cannot be read as "BO works on R4": the single-objective R4 run
beats random-8 on 2 of 3 seeds only, its best observed value stays 0.5–0.8 σ_c from f* while a random 8 lands at
0.7–0.9 σ_c, and no fit definition passes the CV bar. The measured-floor arm (m52+std+meas, noise floored at σ_c)
was in the arm table and was not selected: house LOO NLPD 5.805 vs 5.801 (+0.004 ± 0.027 paired se), RMSE 80.9,
cov95 45/48, rms z 0.91, noise 1.04 σ_c; under v2 5.782 vs the selected rbf+std 5.757, RMSE 78.8, cov95 46/48,
rms z 0.92, noise at its floor 1.00 σ_c — its bands are the best-covered of the six R4 arms on LOO, but it was not
run through the CV (the rule grades the selected arm). Mitigations, for Kay: more n for R4 before it steers a
round (its LOO RMSE ratio is still 1.0 at n = 44 → 48 under v2 with a non-monotone curve), the measured-floor arm as
the committed R4 fit (it needs its own CV), or R4 co-reported rather than seated (vector (E1, N4), 69's alternative 2).

**Executor's reading (PROVISIONAL) for the 2–1 decision.** On this memo's own evidence B′ = (V1, E1, R4) is the
better seat set: its designs deliver 0.89 of A's gain and 0.80 of B's (B's designs deliver 0.66 of A's), it has the
largest BO-over-spread margin (+0.097), its V1 × E1 knee is A's knee, and it keeps the one well-calibrated new GP
(N4, v2) as a co-reported monitor while seating V1, whose GP is the best-covered of the four. This is a reading of
emulator numbers on provisional vectors; the choice between N4 and V1 is Kay's.

## 1. GPs for track B and B′ (`gp_trackB.py`)

### 1.1 Procedure

- Data: the 48 grading rows of n0_E (sobol_index 0–47) through `ercot_gp_loader.load(["n0_E"], ids,
  design_space_E_trackB.json)`; never random_E (grep in §4), never pool_standings. Every objective has positive range
  on the 48 (asserted; R1 ≡ 0 is DEAD and is not an objective).
- Arm table per objective = `ercot_gp_status.arm_set(y, meas_use)`: m52+std, m52+std+meas (σ_c > 0 and df 16 ≥ 3
  for all four ids), rbf+std; log1p arms not eligible (max/min < 10 on every id). Selection by LOO NLPD (> 2 paired
  se, tie order) through `ercot_gp_partb.study` at n ∈ {12, 16, …, 48}, house fit (Adam 700) and fit v2
  (`with fit_v2():` MAP, L-BFGS-B, 16 restarts, 24b priors). `run` / `run_v2` were never called.
- Two noise numbers per objective (§9.1): σ_c for the v2 noise prior and the measured-floor arm =
  `seed_floor(ercot_noise_seed.json, id)` (V1 4,376 MWh = 0.0044 TWh; E1 312,423; R4 65.09; N4 10.49; df 16); the emulator chatter =
  sqrt(diag) of `emulator_E.sigma_c(ids)` on `ercot_noise_seed_sigma_c.csv` (LW-shrunk as stored, none applied here:
  V1 3,275 MWh = 0.0033 TWh; E1 398,135; R4 63.05; N4 10.95). Both are in the json.
- **Commit rule for a new objective (§9.3, pre-registered; not "24b minus the holdout"):** v2 iff (i) converged
  (≥ 2 restarts within 1e-3·n nats); (ii) LOO NLPD below the house fit's by > 2 paired se (`ercot_gp_status.paired`
  on the per-point LOO NLPD of the two SELECTED arms at n = 48); (iii) LOO cov95 ∈ [43, 48]; (iv) repeated 6-fold CV
  (8 held out per fold, 10 random partitions, `numpy default_rng(71)`, hyperparameters refit on every 40-row training
  fold, held-out z with the noise-inclusive predictive sd) pooled coverage ≥ 0.90 and pooled rms z ∈ [0.7, 1.3].
  Else house. (ii)–(iv) are reported for the house fit and for the copied ids too.
- n* (rule of `committed_configs.json`, every objective of the track SEATED): 48 under the house fit and under v2
  for B and for B′ (`gp_trackB_nstar_checks.csv`; no n < 48 meets the RMSE-ratio condition). The json pins
  `n_star: 48` as the prompt states.
- V1 / E1 / N4 at n = 48 reproduce track A's committed record (lengthscales, LOO RMSE, cov95, NLPD): V1 house and v2,
  E1 house and v2, N4 house and v2 all within 6.4e-7 (`reproduces_A` in the json).

### 1.2 GP table (every objective of B and B′; the committed definition in bold; LOO on 48, CV pooled over 480 held-out points)

| objective | in A / B / B′ | fit | arm | LOO cov95 | LOO rms z | LOO NLPD | LOO RMSE | RMSE / range | RMSE / σ_c | RMSE / B_j | converged (mode gap, nats) | CV6 cov95 | CV6 rms z | (ii) paired diff ± se | (iii) | (iv) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **V1** | A / co / B′ | **house** | rbf+std | 47/48 | 0.67 | 11.733 | 0.0306 TWh | 0.013 | 7.00 | 1.63 | — | 0.981 | 0.70 | +0.938 ± 0.096 (vs v2) | pass | fail (rms z 0.70 at the bar, cov pass) | house (A's commit; CV also rejects v2) |
| V1 | A / co / B′ | v2 | rbf+std | 44/48 | 0.99 | 10.795 | 0.0119 TWh | 0.005 | 2.71 | 0.63 | True (119.1) | 0.856 | 1.33 | −0.938 ± 0.096 pass | pass | fail | house |
| E1 | A / B / B′ | house | m52+std | 47/48 | 0.88 | 16.252 | $3.30M | 0.065 | 10.57 | 1.77 | — | 0.963 | 0.89 | +0.447 ± 0.068 | pass | pass | v2 |
| **E1** | A / B / B′ | **v2** | m52+std | 45/48 | 0.92 | 15.805 | $1.96M | 0.038 | 6.26 | 1.05 | True (52.9) | 0.912 | 1.18 | −0.447 ± 0.068 pass | pass | pass | v2 (A's commit; rule agrees) |
| **R4** | · / B / B′ | **house** | m52+std | 44/48 | 1.01 | 5.801 | 81.1 on/offs | 0.150 | 1.25 | 0.32 | — | 0.865 | 1.33 | +0.044 ± 0.021 | pass | fail | **house (fallback)** |
| R4 | · / B / B′ | v2 | rbf+std | 45/48 | 1.02 | 5.757 | 77.3 on/offs | 0.143 | 1.19 | 0.31 | True (15.1; 3 of 60 CV fits unconverged) | 0.852 | 1.44 | −0.044 ± 0.021 pass | pass | fail | house |
| N4 | · / B / co | house | m52+std | 46/48 | 0.82 | 5.165 | 54.5 line-h | 0.047 | 5.19 | 1.21 | — | 0.952 | 0.89 | +0.726 ± 0.049 | pass | pass | v2 |
| **N4** | · / B / co | **v2** | m52+std | 47/48 | 0.88 | 4.439 | 27.7 line-h | 0.024 | 2.64 | 0.61 | True (97.7) | 0.908 | 1.19 | −0.726 ± 0.049 pass | pass | pass | **v2** |

"co" = co-reported in that track (entry copied from A, role changed). For V1-house the (iv) rms z is 0.698, i.e.
0.002 under the bar: the house bands are wide (noise 3.97 σ_c), not sharp. The house V1 commit is A's and is not
re-decided here. Lengthscales (u; 110/140/146/163/270/274): R4 house 0.91/1.30/1.05/1.32/0.79/0.71 (the shortest of
the four ids: a rough surface); N4 v2 5.45/7.43/5.29/6.01/2.50/2.70; V1 house 1.85/1.91/1.85/1.95/1.48/1.20; E1 v2
2.75/3.59/4.31/4.33/2.09/1.41. Noise / σ_c: R4 house 0.86, N4 v2 0.49, E1 v2 0.61, V1 house 3.97.

Precision of criterion (iv). The 480 pooled held-out points are 10 correlated replays of the same 48 rows, so the
effective sample is ≈ 48 and the binomial se of a coverage near 0.90 is ≈ 0.04: R4's 0.852 (v2) and 0.865 (house) are
about one se under the 0.90 bar, and the house rms z 1.33 is 0.03 over 1.3, so R4 fails (iv) marginally — the
verdict is a flag, not a measurement of miscalibration. Two further caveats: the kernel arm was selected on the
full-48 LOO before the CV (a mild selection leakage in favour of the selected arm), and every fold fit uses 40 rows,
so the CV is slightly pessimistic for a 48-row fit.

What the CV adds. The CV coverage of the v2 fits is below the LOO coverage for every id (V1 0.856 vs 44/48 =
0.917; E1 0.912 vs 0.938; R4 0.852 vs 0.938; N4 0.908 vs 0.979): LOO on a nested Sobol prefix is optimistic for a
held-out block of 8, as 54 §13.1b found with the i.i.d. holdout. The v2 fits reduce the LOO RMSE by 2.6× (V1), 1.7×
(E1), 2.0× (N4) and only 1.05× (R4); R4 is the one objective where fit v2 does not find a smoother surface
(lengthscales 0.6–1.2 in u, shorter than the house fit's), so its accuracy and calibration are both limited by
the surface, not by the optimizer.

Uncertainty (`fig_trackB_uncertainty.png`, `gp_trackB_uncertainty.csv`; B_j = rule-v2 bars 250.0 (R4) and 45.1
(N4)): R4 latent sd / B_j is 0.15 inside the start hull, 0.20 outside, 0.37 at the vertices, never above 1 — R4's
bar is 4× its σ_c, so the GP is "certain" in B units while its RMSE is 0.15 of the range; N4 latent sd / B_j is
0.22 in hull, 0.39 outside, 1.53 at the vertices (max 1.85), 0.5 % of the box above 1 B.

Figures: `fig_trackB_parity_loo.png` (LOO parity, both definitions, cov95 / rms z / NLPD printed),
`fig_trackB_training_curves.png` / `_v2.png` and `fig_trackB_lengthscales.png` / `_v2.png` (54's `fig_curves` /
`fig_lengthscales` on every n), `fig_trackB_cv6.png` (criterion (iv)), `fig_trackB_uncertainty.png` (68's panels
a / b / f for R4 and N4).

### 1.3 `committed_configs_trackB.json` / `committed_configs_trackBalt.json`

Same schema as A's (`cfg`, `arm`, `floor`, `measured_floor_used`, `sigma_c`, `fit_definition`, `role`,
`loo_cov95 [k, 48]`, `loo_rmse`, `loo_nlpd_mean`, `hyperparameters.{lengthscales_u, outputscale_sd_t,
noise_sd_raw}`, `converged`, `mode_gap_nats`; top-level `E-D7_decided: null`, `n_star: 48`); read by
`common_E.gp_fitters` / `gp_cfg_and_floor` and `n0_tier` (asserted at write time, and by the 55 `Lane` at every
emulator init). New ids carry `commit_rule` (the four criteria for v2 and house), `cv6`, the other definition under
`v2_result` / `house_result`, `sigma_c_emulator_sd`, `B_j`. Copied ids are A's entries verbatim with only
`seated` / `role` set for the track (`track_role_note`). B carries V1 and N1 as co-reported (monitor stream);
B′ carries N4 and N1. `provenance: "prompt 71, PROVISIONAL, LOO only"`. `design_space_E_trackBalt.json` = the 69
json with V1 seated instead of N4 (loads through `read_design_space` and `common_E.DesignSpace`).

## 2. EMULATOR BO for B and B′ (`emulator_B.py`)

### 2.1 Build (66's committed block, M-general)

`emulator_B.py` is a parametrised copy of `emulator_E.py`: it imports only the pure helpers (`GPMean`,
`minimize_fn`, `sigma_c`, `calib`, `real_start_set`, `so_bo`, `pareto_mask`, `in_hull`) and re-implements
`fit_emulator`, `Observer`, `EmuLoader`, `write_emulated_wave`, `run_multi`, the fronts, baselines, knees and
`run_single` for `objectives = the track's vector`; `emulator_E.run_multi` / `fit_emulator` are replaced by a
function that raises. HV = `common_E.hv_exact` (bogp `hypervolume_exact`, any M; toy-tested against closed forms in
2-D and 3-D). Root `analysis/rts_rule_E/emu_root/` (with the `.gitignore` line `wave_writer_E` checks); `ae.Lane`
with the arms copy `arms_E_track{B,Balt}_emulator.json` (design space and committed configs of the track, `part =
"EMULATOR"`, `n0_tier_provisional = 48`, `round_wave_pattern = methods_E_EMU_{B,Balt}_s{seed}_r{k}`); nothing was
written under `analysis/emulator_E/`, `analysis/ercot_gp/`, `analysis/methods_E/` or `waves/` (asserted on every
write and by `git status` in §4).

- Truth f_j(u) = posterior mean of the track's committed GP, refit by its own code path (house: `ercot_gp_status.fit`;
  v2: `FitV2`) on the same 48 rows and keys as 66, frozen into `GPMean` (closed form vs fit ≤ 8.9e-4 on/offs for R4,
  4.8e-6 $ for E1, 2.9e-10 for N4; hyperparameters vs the committed record ≤ 7.4e-5). y = f + ε,
  ε ~ N(0, Σ_c,B): B sd (E1, R4, N4) = (398,135; 63.05; 10.95), corr E1–R4 0.33, E1–N4 0.10, R4–N4 −0.02;
  B′ sd (V1, E1, R4) = (3,275; 398,135; 63.05), corr V1–E1 0.21, V1–R4 −0.11, E1–R4 0.33. Streams
  `default_rng([6666, family, seed_id, 0, track_id])`. Monitors: R1 = 0; R2 = 156.08 + chatter; N1_off = 30,750 +
  chatter; N4 (B′ only) = A's house N4 GP + chatter. Start set = the 48 with f + ε (first draw).
- R from `landing_R.json` (E1 8,163,727,648; R4 15,279.1; N4 5,051.9; V1 3,977,491.39). τ_exact = 0 (exact
  cross-batch covariance identically 0) → cap-only; τ_res (report-only, Σ_c) 1.05e12 (B), 2.65e15 (B′).
- Single-objective optima of the truths: R4 f* = 14,681.4 on/offs at u = (0.69, 0.37, 0.77, 0.81, 0.69, 1.00), an
  interior point 0.318 from the nearest start (f_max 15,200.9: the whole R4 box spans 8.0 σ_c); N4 f* = 3,382.9
  line-h at (1, 1, 1, 0.54, 1, 1), 0.713 from the nearest start (f_max 5,661). Pareto fraction of the 48 starts
  under the truth: B 0.417 (real Y 0.4375, prompt 69), B′ 0.354 (real 0.333), A 0.1875.

### 2.2 Single-objective qLogNEI per new objective (3 seeds × 4 rounds × q 8; regret unit = σ_c)

| track | objective | fit | r4 regret BO, seeds 0/1/2 | r4 regret random-8 | pm-opt regret r4 | r0 plug-in regret | within 2 σ_c by r4 | BO < random |
|---|---|---|---|---|---|---|---|---|
| B | R4 | house | 0.833 / 0.805 / 0.503 | 0.938 / 0.714 / 0.714 | 0.548 / 0.211 / 0.222 | 0.300 | 3/3 | 2/3 (mean 0.71 vs 0.79) |
| B | N4 | v2 | 0.120 / 0.048 / 0.051 | 37.7 / 37.0 / 37.7 | 0.018 / 0.021 / 0.003 | 0.051 | 3/3 | 3/3 (0.07 vs 37.5) |
| B′ | R4 | house | 0.332 / 0.439 / 0.273 | 1.073 / 1.281 / 1.043 | 0.232 / 0.313 / 0.341 | 0.148 | 3/3 | 3/3 (0.35 vs 1.13) |

R4 is the thin seat on the emulator too: the starts are already within ~1 σ_c of f* (range 8 σ_c), so random-8 lands
at 0.7–1.3 σ_c and BO at 0.3–0.8 σ_c; the posterior-mean optimum is the better estimate (0.2–0.5 σ_c). N4 behaves as
V1 / E1 did in 66 (BO 0.05–0.12 σ_c vs random 37 σ_c). One C2 fired on a single-objective R4 batch per track (B seed 0 r2: cov95 4 of 8, mean z
+2.19; B′ seed 2 r2: cov95 3 of 8, mean z +2.23) — record + REVIEW, as 55 says; no C3.

### 2.3 Multi-objective (55 machinery, dry mode; s0 clean, 5 lanes, cap 4, q 8)

| track | lane | true-f HV / best-known, r1–r4 | cov95 per objective r1–r4 | unique / 8 | exact vertices r1–r4 | min distance to evaluated r1–r4 | wall s r1–r4 |
|---|---|---|---|---|---|---|---|
| B | 0 | 0.807/0.875/0.901/0.906 | E1 8/8/8/8; R4 7/8/7/8; N4 8/8/8/8 | 8/8/8/8 | 0/0/1/0 | 0.30/0.26/0.17/0.20 | 26/27/35/43 |
| B | 1 | 0.811/0.874/0.897/0.915 | E1 8/8/8/8; R4 8/8/7/7; N4 8/7/8/8 | 8/8/8/8 | 1/0/0/1 | 0.30/0.19/0.12/0.09 | 26/27/32/44 |
| B | 2 | 0.816/0.854/0.903/0.914 | E1 8/8/8/8; R4 8/6/8/7; N4 8/8/8/8 | 8/8/8/8 | 1/0/2/3 | 0.32/0.28/0.15/0.19 | 26/26/34/39 |
| B | 3 | 0.816/0.877/0.906/0.917 | E1 8/8/8/7; R4 8/8/8/8; N4 8/8/6/8 | 8/8/8/8 | 1/0/2/1 | 0.30/0.20/0.21/0.25 | 26/27/32/36 |
| B | 4 | 0.809/0.857/0.884/0.904 | E1 8/8/8/8; R4 8/7/7/8; N4 8/8/8/6 | 8/8/8/8 | 2/1/2/1 | 0.30/0.31/0.29/0.28 | 24/30/34/42 |
| B′ | 0 | 0.795/0.876/0.915/0.931 | V1 8/8/8/8; E1 8/8/8/8; R4 7/5/8/8 | 8/8/8/8 | 1/1/0/2 | 0.34/0.24/0.18/0.08 | 19/24/30/37 |
| B′ | 1 | 0.793/0.846/0.890/0.917 | V1 8/8/8/8; E1 8/8/8/8; R4 7/4/8/7 | 8/8/8/8 | 2/0/1/0 | 0.34/0.25/0.28/0.19 | 18/25/31/37 |
| B′ | 2 | 0.792/0.882/0.913/0.927 | V1 8/8/8/8; E1 8/8/8/8; R4 7/8/7/6 | 8/8/8/8 | 1/2/0/0 | 0.33/0.30/0.23/0.22 | 19/23/30/38 |
| B′ | 3 | 0.795/0.891/0.915/0.932 | V1 8/8/8/8; E1 8/8/8/7; R4 5/8/7/7 | 8/8/8/8 | 2/1/0/1 | 0.34/0.38/0.29/0.23 | 18/23/29/38 |
| B′ | 4 | 0.791/0.876/0.891/0.906 | V1 8/8/8/8; E1 8/8/8/8; R4 6/7/5/8 | 8/8/8/8 | 3/0/1/0 | 0.38/0.30/0.26/0.25 | 19/24/29/34 |

Pass / fail (`emulator_B_summary{,_Balt}.json`): 5/5 lanes to the cap per track; C1 20/20 per track; C2 / C3 are
the q = 8 constants (C2 = cov95 ≤ 4 of 8, C3 = ≥ 3 of 8 with |z| > 3): multi path B 0 / 0 in 60 (round, objective)
cells, B′ 1 / 0 in 60 (R4, lane 1 r2, cov95 4); fit v2 converged at every round fit (B 40/40 for E1 and N4, B′ 20/20
for E1); cap-only and monitors quiet; R1 0 throughout; no halt; guardrail mode monitor to the cap.

Best-known fronts (66 §A.4 rule, M-general: Sobol 2^14 + 64 vertices + 98 simplex scalarizations [49 weights = the
spacings of a scrambled 2-D Sobol, seed 71, floored at 0.02, × {weighted sum, augmented Chebyshev ρ 0.01}] + every
evaluated design): B HV 3.0146e13, 562 points, 1.027 × polished, Sobol 0.888 of best-known; B′ 7.3172e16, 448
points, 1.019 × polished, Sobol 0.892. Matched-budget baselines (1000 replicates, `default_rng(20261166)`), r4
fractions:

| baseline | B p5 / p50 / p95 | B′ p5 / p50 / p95 | A (66) p5 / p50 / p95 |
|---|---|---|---|
| i.i.d. uniform | 0.613 / 0.633 / 0.663 | 0.623 / 0.643 / 0.673 | 0.667 / 0.683 / 0.712 |
| random box vertices | 0.723 / 0.769 / 0.795 | 0.767 / 0.796 / 0.822 | 0.848 / 0.887 / 0.918 |
| r0 plug-in front, random 32 | 0.778 / 0.811 / 0.839 | 0.759 / 0.806 / 0.840 | 0.910 / 0.945 / 0.964 |
| r0 plug-in front, spread (farthest-point in normalised predicted-objective space; 66 used V1 quantiles) | 0.855 | 0.825 | 0.966 |
| **qNEHVI s0, 5 lanes** | **0.904–0.917** | **0.906–0.932** | **0.971–0.980** |

Reading. On B and B′ the BO is above every baseline (+0.056 / +0.097 over the plug-in spread, +0.116 / +0.101
over the vertices p95); on A it was +0.010 / +0.058. This gap is confounded with M: 32 spread points cover a 1-D
front (M = 2) far better than a 2-D front surface (M = 3), so the plug-in spread is a weaker baseline at M = 3 by
construction and the gap is not read as a causal "exploration pays". The M-general farthest-point spread rule applied
to A's own plug-in front gives 0.965 against 66's V1-quantile rule 0.966, so the baseline definition is not the cause. Seed overlap (E-D4 input): B r1 37/40 unique
(12 % exact vertices), Jaccard 0.00–0.08 over the 32, 3 of 40 r1 runs would duplicate another lane; B′ 34/40, 23 %,
0.03–0.05, 6 duplicates (A: 24/40, 52 %, 0.10–0.16, 16 duplicates). No design was re-proposed (minimum distance to
the evaluated set 0.089 (B), 0.075 (B′)). Cost: 30 s (B) / 26 s (B′) per qNEHVI round at 2 threads against 6.9 s
for M = 2 — the M = 3 box decomposition with n up to 80, not the GP fits.

Knees (`emulator_B_knees{,_Balt}.csv`; fronts clipped to R; K2 = closest to the normalised utopia, M-general; K1
chord on the 2-D projections that contain V1 or E1). **B:** K2 is the same design on the best-known front, lane 0
and (to within site 146 at 0–0.12) every lane and the plug-in: u = (1, 0, ~0, 1, 1, 1) = sites 110+163+270+274 at
pmax (1,849 MW), E1 $8,134–8,137M, R4 14,820–14,843 on/offs, N4 3,975–4,039 line-h. The E1×N4 K1 is the all-pocket
vertex 110+146+270+274 ($8,150M, N4 3,659) and the E1×R4 K1 is 163+274 ($8,098M, R4 14,940, N4 4,927 — outside the
pocket, hence the high N4). **B′:** K2 (M-general) is 163+270+274 at pmax with site 146 fractional (0.34–0.61):
V1 1.80–2.12 TWh, E1 $8,123–8,128M, R4 14,827–14,881; the V1×E1 K1 is A's knee vertex 140+163+270+274 (1.711 TWh,
$8,125.5M) on lanes 0, 2, 3 and the plug-in, and A's K2 point 163+270+274 (2.038 TWh, $8,117M) on lanes 1 and 4.

Figures: `fig_B_front{,_Balt}.png` (pairwise projections of the M = 3 front with starts, lane designs, knees),
`fig_B_hv{,_Balt}.png`, `fig_B_knee{,_Balt}.png`, `fig_B_calibration{,_Balt}.png` (every number re-derived from the
wave tables and the frozen truth before drawing: 80 (B) / 50 (B′) csv numbers asserted).

## 3. A vs B vs B′ (`compare_AB.py`; every table in full in `compare_AB_tables.md`)

### 3.1 Vectors

| objective | track A (65 walk) | track B (69 evidence table) | B′ |
|---|---|---|---|
| V1 | SEATED (role OUTCOME, IDR/B 80.5, RESOLVED) | CO-REPORTED (R5: 0 flips with N4 seated; R6: INSENSITIVE, T-only Q² 0.991) | SEATED (alt. 1: the BORDERLINE V1–N4 pair read as a cluster, V1 survives by meaning) |
| E1 | SEATED (family E MUST, IDR/B 18.0) | SEATED (R2 WELL-MODELLED 0.936; R6 SENSITIVE; E1–N4 −0.946 the one clean trade-off) | SEATED |
| R4 | NOT SEATABLE (PROXY, IDR/B 1.24 < 3) | SEATED (R2 READABLE 0.526; drop flips 6; thin seat) | SEATED |
| N4 | SUPPRESSED (REDUNDANT given V1 ρ 0.966; no ESCAPE, residual Mantel p 0.025) | SEATED (R3 0.957 < 0.96 BORDERLINE, not redundant; R5 flips 5; R6 TILT-ONLY) | CO-REPORTED (displaced by V1) |
| N1 | CO-REPORTED (PROXY, REDUNDANT, FLAGGED) | CO-REPORTED (≤ 1 flip; NOT LOCATIONAL) | CO-REPORTED |

### 3.2 Cross-evaluation (§9.4): HV_Y(f_Y(D_X)) / Ref_Y, mean [min, max] over the 5 lanes; share = (Cell − r0_Y) / (Cell(Y,Y) − r0_Y)

D_X^k = the 48 starts ∪ s0 lane k's 32 designs of X; f_Y = the posterior means of Y's committed GPs (Y's emulator
truth); Ref_Y = Y's best-known HV, frozen (A from `EMU_extras_committed.json`). The diagonal reproduces §2 and 66
(asserted to 1e-8 per lane), r0 and the plug-in spread reproduce the per-track csvs.

| designs \ truth | A = (V1, E1) | B = (E1, R4, N4) | B′ = (V1, E1, R4) |
|---|---|---|---|
| starts only (r0) | 0.660 | 0.599 | 0.611 |
| random vertices, p50 of 1000 | 0.887 (share 0.72) | 0.769 (share 0.55) | 0.796 (share 0.60) |
| plug-in front random 32, p50 of 1000 | 0.945 (share 0.90) | 0.811 (share 0.68) | 0.806 (share 0.63) |
| plug-in spread (own) | 0.966 (share 0.97) | 0.855 (share 0.82) | 0.825 (share 0.69) |
| **A lanes** | 0.976 [0.971, 0.980] share 1.00 | 0.788 [0.775, 0.803] share 0.61 | 0.855 [0.847, 0.871] share 0.78 |
| **B lanes** | 0.869 [0.847, 0.884] share 0.66 | 0.911 [0.904, 0.917] share 1.00 | 0.876 [0.862, 0.889] share 0.85 |
| **B′ lanes** | 0.941 [0.931, 0.949] share 0.89 | 0.847 [0.834, 0.866] share 0.80 | 0.923 [0.906, 0.932] share 1.00 |

Reading. If track B were the right vector and A's designs were run, A's 32 runs per lane would deliver 0.61 of the
HV gain B's own runs deliver (0.788 of B's reference against 0.911); the other way round, B's runs deliver 0.66 of
A's gain. B′ is the compromise: its runs deliver 0.89 of A's gain and 0.80 of B's, and A's runs deliver 0.78 of
B′'s. A's plug-in spread alone delivers 0.97 of A's gain (BO adds almost nothing on A); B's plug-in spread delivers
0.82 of B's and B′'s 0.69 of B′'s. Fractions > 1 did not occur. The floors matter: random vertices alone deliver 0.72 of
A's gain and 0.55 of B's, so A's designs under B (0.61) and B's under A (0.66) sit inside the random-vertex band of
the receiving column — those two shares measure how much of one objective space the other's designs happen to cover,
not transferable BO value. B′'s 0.89 of A's gain is the one off-diagonal cell at the plug-in-random floor (0.90).
Ref_Y includes Y's own lane designs (1.027 × polished for B), so Cell(Y, Y) is mildly favoured. `fig_AB_share.png`
draws the 3 × 3 shares against the two floors.

Knees under the other truths (`compare_AB_knees.csv`, 65 rows): A's K1 knee (140+163+270+274) is non-dominated
under all three truths (under B: E1 $8,125.5M, R4 14,995, N4 4,302; gap 0); B's M-general K2 (110+163+270+274) is
dominated under A (gap 0.027 of A's front range: E1 $8,136M at 1.61 TWh, where A's front has $8,130M) and
non-dominated under B′; B′'s K2 (163+270+274 + 146 fractional) is dominated under A (gap 0.036) and non-dominated
under B (gap 0.029). The A knee survives every truth because it is a corner of all three fronts; B's knee moves
site 140 off and site 110 on, which A's truth prices at $10.3M more E1 for 0.10 TWh less V1 (1.608 TWh / $8,135.8M
against A's 1.711 TWh / $8,125.5M).

Predictive sd of A's committed GPs at the other tracks' lane designs (`compare_AB_sd.csv`; latent sd / B_j, panel-a
logic of `gp_uncertainty_E`): at B's 160 lane designs A's V1 sd is 3.43 B median (max 6.69), E1 2.13 B (max 3.47),
at B′'s 3.04 / 1.88, at A's own 4.77 / 2.85 — B's designs sit closer to the 48 starts (median distance 0.586 vs
0.661) so A's truth extrapolates less there than at A's own designs; the cross-evaluation is a model claim either
way. B's GPs at A's designs: R4 0.34 B (never above 1 B), N4 1.32 B (84 % above 1 B).

### 3.3 Proposals (r1, 5 lanes × 8 designs)

| item | A | B | B′ |
|---|---|---|---|
| unique designs of 40 / exact-vertex fraction | 24 / 0.525 | 37 / 0.125 | 34 / 0.225 |
| site 110 at 0 / fractional / 1 | 29 / 6 / 5 | 20 / 6 / 14 | 19 / 21 / 0 |
| site 140 | 20 / 3 / 17 | 30 / 7 / 3 | 19 / 20 / 1 |
| site 146 | 30 / 10 / 0 | 17 / 23 / 0 | 24 / 16 / 0 |
| site 163 | 0 / 0 / 40 | 0 / 18 / 22 | 1 / 20 / 19 |
| site 270 | 5 / 0 / 35 | 1 / 19 / 20 | 11 / 9 / 20 |
| site 274 | 12 / 5 / 23 | 0 / 0 / 40 | 5 / 0 / 35 |
| mean total u (of 6) | 3.32 | 3.46 | 3.11 |

Jaccard on exact designs: A–B 0.000 (min cross distance 0.157 u), A–B′ 0.018 (one shared vertex), B–B′ 0.000
(0.051). Pattern: A fills the bus-120 pocket at pmax (163 always, 270 35/40, 274 23/40) and keeps 146 off; B keeps
274 at pmax on every design, puts 163 / 270 fractional half the time, and is the only track that turns site 110
on at pmax (14/40) — R4 and N4 want generation outside the pocket; B′ uses 110 and 140 fractionally (21 and 20 of
40) and never at pmax.

### 3.4 Pareto fraction, HV gain, timing (§9.5)

| item | A | B | B′ |
|---|---|---|---|
| Pareto fraction of the 48 starts (true f) | 0.188 | 0.417 | 0.354 |
| Pareto fraction of the 32 new designs per lane (non-dominated within the 80; mean of 5) | 0.81 | 0.91 | 0.94 |
| HV fraction r0 → r4 (mean) | 0.660 → 0.976 | 0.599 → 0.911 | 0.611 → 0.923 |
| BO − plug-in spread, r4 | +0.010 | +0.056 | +0.097 |
| BO − vertices p95, r4 | +0.058 | +0.116 | +0.101 |
| qNEHVI s per round (2 threads) | 6.9 | 30.2 | 25.8 |
| C2 / C3 fires (multi, 20 rounds) | 0 / 0 | 0 / 0 | 1 / 0 |
| new objective u*, f*, nearest start | — | R4 (0.69, 0.37, 0.77, 0.81, 0.69, 1.00) 14,681 on/offs, 0.318; N4 (1, 1, 1, 0.54, 1, 1) 3,383 line-h, 0.713 | R4 as B |

The "32 new designs in 80" and "32 alone" fractions coincide for every track: no BO design is dominated by a start.
The r0 → r4 gains are fractions of three different references and are not compared across tracks.

Figures. `fig_AB_share.png`: the 3 × 3 share matrix as grouped bars with each column's random-vertex and
plug-in-random floors (every bar and floor re-derived from `compare_AB_cross.csv`). `fig_AB_panels.png`: rows A, B, B′; columns LOO parity per objective (committed fits), HV fraction with the
baselines, front with the lane-0 knee (A: V1×E1; B: E1×N4 projection; B′: V1×E1 projection), r1 station-MW pattern.
Every plotted number is asserted against the csvs (cov95 recomputed from the LOO rows, HV fractions from the
cross-evaluation cells, the stacked bars sum to 1).

## 4. Parameters, seeds, SHAs, checks

- Base `ercot/69-rts-criteria` @ dc5c5b9; branch `ercot/71-trackB-gp-bo`; worktree `RTS-GMLC-e71`. bo-gp-qparego
  60e6328 (`hypervolume_exact`). torch 2.12.0, botorch 0.16.1, gpytorch 1.15.2, python 3.10.20 (bogp-botorch).
- GP study: `ercot_gp_partb.study` (house `ercot_gp_status.fit` = D-1025 FlexGP Adam 700 lr 0.01 float32
  `torch.manual_seed(0)`; v2 `FitV2` 16 restarts `default_rng(5454)`); CV `default_rng(71)`, 10 partitions × 6 folds × 8;
  wall 978 s at 2 threads.
- Emulator: `EMU_SEED 6666`; families single_R4 11, single_N4 12, multi 13; track ids B 1, B′ 2; single-objective
  seeds 20261007 + 100·seed_id + k, acquisition seeds 20261006 + 100·seed_id + k (55 rule), `torch.manual_seed(s)`
  once per round; qNEHVI α 0, 128 MC, 20 restarts × 512 raw, sequential, q 8, cap 4; baselines `default_rng(20261166)`
  × 1000; fronts Sobol 2^14 seed 6614 (truth) / 6615 (plug-in); simplex weights seed 71. Wall 1,556 s (B), 1,389 s
  (B′) at 2 threads.
- Never read: `extracts/random_E`, `waves/random_E` (the loader is called with `["n0_E"]` only and the emulated wave
  loader asserts no `random_E` wave; `grep -n random_E analysis/rts_rule_E/*.py` returns only the guards and
  docstrings, and `test_no_random_E_in_the_prompt_71_scripts` checks it). Never called: `ercot_gp_partb.run` /
  `run_v2`, `emulator_E.run_multi` / `fit_emulator` (replaced by raising stubs). No write outside
  `analysis/rts_rule_E/` (every writer passes `out()`; `git status` shows no change under `analysis/emulator_E/`,
  `analysis/ercot_gp/`, `analysis/methods_E/`, `waves/`).
- Tests: `test_trackB.py` 13/13 (M-general non-dominated mask vs brute force, exact HV in 3-D and 2-D vs `hv2d`,
  simplex weights, K2 knee and scale invariance, farthest-point subset, CV partitions, every §9.3 criterion can veto,
  Σ_c block PSD and the N1_off chatter sd by Monte Carlo, the cross-evaluation share identity on toy truths,
  dominance and normalised gap, the B′ design space, the arms copies, no random_E).
- Guesses the reader should know: (a) the M-general "plug-in spread" uses greedy farthest-point selection in the
  normalised predicted-objective space (66 used quantiles of predicted V1, which has no M = 3 analogue); (b) the 49
  simplex weights are the spacings of a 2-D scrambled Sobol (seed 71) mapped by w = 0.02 + 0.94·d (66's 1-D
  linspace is recovered at M = 2); (c) K1 (chord) is undefined at M = 3 and is reported on the 2-D projections that
  contain V1 or E1; (d) the single-objective regret unit for a new objective is its σ_c (A's B_j beside it for
  V1 / E1); (e) `n_star` is pinned at 48 as the prompt states; the rule's own value is also 48; (f) the copied
  entries keep A's holdout numbers; they are A's and are not re-scored.
