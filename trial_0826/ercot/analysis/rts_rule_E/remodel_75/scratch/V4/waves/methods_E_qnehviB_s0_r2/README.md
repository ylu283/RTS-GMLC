# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T08:28:19+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 185.400 | 180.482 | 746.400 | 1450.882 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.31171 | 1.00000 |
| 3 | 338.600 | 0.000 | 45.625 | 185.400 | 579.000 | 746.400 | 1895.025 | 1.00000 | 0.00000 | 0.17024 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 252.006 | 35.465 | 160.616 | 96.909 | 498.283 | 746.400 | 1789.679 | 0.74426 | 0.14152 | 0.59931 | 0.52270 | 0.86059 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 338.600 | 0.000 | 171.066 | 185.400 | 579.000 | 746.400 | 2020.466 | 1.00000 | 0.00000 | 0.63831 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 185.400 | 348.983 | 746.400 | 1619.383 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.60273 | 1.00000 |
| 8 | 0.000 | 0.000 | 138.572 | 0.000 | 579.000 | 746.400 | 1463.972 | 0.00000 | 0.00000 | 0.51706 | 0.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 16.453 | 746.400 | 1101.453 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.02842 | 1.00000 |
| 10 | 169.816 | 0.000 | 145.663 | 0.000 | 579.000 | 746.400 | 1640.879 | 0.50152 | 0.00000 | 0.54352 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 0.000 | 185.400 | 95.687 | 746.400 | 1366.087 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.16526 | 1.00000 |
| 12 | 0.000 | 250.600 | 268.000 | 0.000 | 579.000 | 746.400 | 1844.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
