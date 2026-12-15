# PROMPT 76 — N4 committed to fit v3-S2 for the r3 proposal onward; r2 untouched (v2)

Generated 2026-12-15 on branch `ercot/76-trackB-n4-s2` (base `ercot/tx123` def7350). Zero PCM. Zero simulation. The live lane dir, the live r2 wave (SUBMITTED, running on CRC), `arms_E.json` and every wave are read-only and were hashed before and after every step (unchanged, asserted). `random_E` was not read.

## 0. What changed

Base SHA def7350. One live file changed: `analysis/rts_rule_E/committed_configs_trackB.json`. Two guards added: `cv6_n60_B.committed_arms()` accepts N4 `v2` or `v3-S2`; `gp_trackB.main()` refuses to overwrite the json once it carries the prompt-76 amendment (pass `--force` to override). New files: `remodel_75/verify_76.py`, `remodel_75/verify_76.json`, `remodel_75/scratch/V76/`, `tests/test_prompt76.py`, `tests/prompt76_frozen_predict_raw.npz`, this report.

| objective | fit before (12-01, prompt 71) | fit after (prompt 76) | first round affected |
|---|---|---|---|
| E1 | v2 (arm A's copy) | v2 — unchanged | — |
| R4 | house | house — unchanged | — |
| N4 | v2 (AMENDMENT 2026-11-24b) | **v3-S2**: fit v2 + a second Matérn 5/2 kernel on the total slate injection t = Σ pmax·u / Σ pmax (prompt 75 §3.2 S2) | r3 proposal (made after r2 lands) |

The N4 json entry: `fit_definition` → the v3-S2 string (prompt 75 numbers inside), `structure = "S2"`, `fit_spec` → the S2 definition (also at top level as `fit_v3_S2_spec`), `previous_fit` = the 12-01 `fit_definition`, `fit_spec`, `hyperparameters`, `provenance` verbatim, `hyperparameters_v3_S2` = the n = 60 S2 fit copied from `fit_N4_S2.json` (lengthscales per site 2.850, 2.741, 2.068, 2.554, 1.394, 1.247 u; ℓ_t 0.356 u; outputscales 0.771 / 1.975 standardized, fraction on t 0.719 (restarts 0.719–0.943); noise sd raw 6.68 h = 0.637 σ_c; converged, 15/16 restarts within tolerance, mode gap 45.3 nats), `first_round_proposed_under_v3_S2 = 3`. `cfg`, `floor`, `sigma_c`, `seated`, `role`, `loo_cov95`, `hyperparameters` (the v2 block), `commit_rule`, `cv6` are unchanged. Top level: `fit_definition_amendment` and `provenance` carry " + prompt 76 (2026-12-15): N4 fit v3-S2 from the r3 proposal onward; r2 proposed and graded under v2". E1, R4, V1, N1 entries are byte-identical to the 12-01 state.

Why S2 and not the rule's P1: S2 is the best of the eight candidates by paired NLPD (−0.171 ± 0.134 vs S0) and a structural change with a physical rationale (the slate total drives N4), not a prior re-centring. The strategy session made the choice; this prompt executes it.

## 1. The three honesty facts (verbatim in the json's `provenance`, N4 and top level)

S2 passes criterion (iv) inside the line's own sampling band (null 527–575), does NOT pass the prospective n48 → r1 check (8/12, mean z +1.49 ± 0.60), and moves the r2 batch by 5 slots in the scratch re-proposal (prompt 75 §5 V1).

## 2. Verification (`verify_76.py`, 62 s; results in `verify_76.json`)

1. **Fitter mapping.** `load_config` + `arm_cfg(cfg, "qnehvi_B")` + `gp_fitters` → N4 `{"def": "v3", "structure": "S2", "sigma_c": 10.4917}`; E1 `{"def": "v2", "sigma_c": 312422.74}` and R4 `{"def": "house"}` equal the pre-edit fitters frozen in the npz. PASS.
2. **Lane constructs.** `acquire_E.Lane(root, cfg, "qnehvi_B", 0)` on the real root with the edited json: every Part-B assert passes (E1, R4, N4 in the design space with a status, in `landing_R`, in the exact cov, pool_row columns); n0 tier 48; C2/C3 at q = 12 = 7/4. PASS.
3. **The wrapper equals FitV3.** `qnehvi_E.fit_models` on `accumulated(1)` (n = 60, the same U and Y as the pre-edit record) returns a `ModelListGP`; the N4 model is the v3 wrapper (`fit_def "v3"`, structure S2, converged, 14/16 restarts within tolerance, mode gap 40.1 nats, noise sd 6.68 h). `ObjGP.predict_raw` at the 50 frozen Sobol query points vs `FitV3(structure="S2").predict_t`: max |Δμ| 7.2e-11 h (bound 1e-6 s_y = 3.2e-4), max relative Δsd 8.5e-13. E1 and R4 predictions are bit-identical to the pre-edit record (`tests/prompt76_frozen_predict_raw.npz`, written by `verify_76.py --record-pre` BEFORE the edit; `np.array_equal` on mean and sd). The copied `hyperparameters_v3_S2` agree with a fresh fit in this process to 1.3e-4 relative (L-BFGS-B stopping precision; the json keeps the prompt-75 numbers, not refit). Information only: at the 50 query points the S2 mean moves by 0.49 v2-sd on average (max 1.96) and the S2 sd is 0.93 × the v2 sd (median). PASS.
4. **Scratch r3 dry run (the end-to-end path).** Lane dir copied to `remodel_75/scratch/V76/lane_s0` (record 2 and the ROUND_LOG r2 block removed), `lane_dir_pattern` redirected, `committed_configs` left at the LIVE edited json, `waves_root` = the scratch dir; `propose_round(lane, 2)` wrote `scratch/V76/waves/methods_E_qnehviB_s0_r2` with fits [v2, house, v3-S2], seed 20261008, n = 60, 47.8 s. The 12 designs equal prompt 75's scratch V1 r2 designs to max |Δu| 9.7e-17 (bound 1e-10); the predictions.csv bands (E1, R4, N4 mean and sd) are identical to V1's (max |Δ| 0). Face count 6/12, no D4 re-optimisation, no replicate slot, cross-arm duplicates 0, the hold file written in the scratch lane. The live json now reproduces what prompt 75 studied. Hashes of the live lane dir, the live r2 wave, `arms_E.json` and the json: unchanged before vs after. PASS.
5. **Grading isolation.** `acquire_E._calibration` is defined at line 1122; line 1125 builds `wdir = waves/<wave>`; line 1126 reads `predictions.csv` (the bands written at proposal time); the body (lines 1122–1150) contains none of `fit_models`, `fit_v2`, `fit_v3`, `ObjGP`, `FitV2`, `FitV3`, `train_gp`, `propose`. `grade_round` (line 1153) calls it at line 1172. Runtime: with every fitter entry point patched to raise, `_calibration(lane, 2, Yk)` on the live lane with Yk = the live r2 predicted means returned cov95 12/12 per objective, C2 False, C3 False, fitter calls 0. The r2 grade therefore uses the v2 bands in `waves/methods_E_qnehviB_s0_r2/predictions.csv`; the fit change cannot alter it. PASS.
6. **Tests.** `tests/test_methods_E_acquire.py` 16 passed (34 s); `tests/test_remodel_75.py` 15 passed (54 s; tests 7, 11, 12 cover the v3 plug-in); `analysis/rts_rule_E/test_trackB.py` 13 passed (2 s); new `tests/test_prompt76.py` 5 passed (14 s: items 1, 2, 3, 5 and the json schema incl. `previous_fit` == the def7350 entry via `git show`, E1 / R4 == the prompt-75 scratch copy of the 12-01 json). The `gp_trackB.main()` guard fires on the edited json and `--force` passes it; `cv6_n60_B.committed_arms()` accepts the new string.

## 3. What the strategy session does after r2 lands

1. From the local tx123 checkout (after this branch is merged): `acquire_E.py run --arm qnehvi_B --seed 0 --round 2 --no-submit --no-push`.
2. The r2 grade reads the v2 bands from the wave's `predictions.csv` (§2 item 5). The r3 proposal fits N4 with v3-S2 (§2 item 4 is its dry run on n = 60; the real r3 fits on n = 72).
3. `hold_after_round = 1`: r3 is proposed WITHOUT a hold and is not submitted (`--no-submit`). Submission stays with Kay.
4. Do not run `gp_trackB.py` without `--force`: it would rewrite the json to the v2 state. `cv6_n60_B.py` still CVs the v2 definition (its md carries a note).

## 4. Deviations from the spec

- `objectives.N4.fit_spec` was updated to the S2 definition (the spec lists `fit_spec` only inside `previous_fit`). The old string is kept verbatim in `previous_fit.fit_spec`. A v2 `fit_spec` under a v3-S2 `fit_definition` would mislead a reader.
- `remodel_75/PROGRESS.md` was not edited (REMODEL_75.md §8 step 1 says to record the change there; the prompt-76 rules name the json, the two guards and the new files as the only edits).
- The pre-edit E1 / R4 reference is a fresh record made before the edit (`--record-pre`), not `tests/remodel_75_frozen_predict_raw.npz` (that file holds synthetic single-objective data, not the lane's E1 / R4).
- The added json ↔ fresh-fit consistency check (not in the spec) is bounded at 1e-3 relative; it reads 1.3e-4.
