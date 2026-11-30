# methods_E_BS_mmB_q12_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:57:33+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.423 | 250.600 | 220.009 | 185.400 | 579.000 | 746.400 | 2002.832 | 0.06327 | 1.00000 | 0.82093 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 94.472 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 858.872 | 0.27901 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 0.000 | 250.600 | 114.828 | 185.400 | 579.000 | 746.400 | 1876.228 | 0.00000 | 1.00000 | 0.42846 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 139.486 | 250.600 | 218.962 | 185.400 | 579.000 | 746.400 | 2119.849 | 0.41195 | 1.00000 | 0.81702 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 37.063 | 0.000 | 0.000 | 185.400 | 579.000 | 8.045 | 809.508 | 0.10946 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.01078 |
| 6 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 211.914 | 185.400 | 579.000 | 746.400 | 1973.314 | 0.00000 | 1.00000 | 0.79073 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 318.216 | 746.400 | 1250.016 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.54960 | 1.00000 |
| 9 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 0.000 | 27.375 | 579.000 | 746.400 | 1603.375 | 0.00000 | 1.00000 | 0.00000 | 0.14766 | 1.00000 | 1.00000 |
| 11 | 175.620 | 250.600 | 221.370 | 185.400 | 579.000 | 746.400 | 2158.390 | 0.51867 | 1.00000 | 0.82601 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
