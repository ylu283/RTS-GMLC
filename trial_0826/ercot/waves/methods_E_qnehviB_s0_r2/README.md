# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-01T03:22:22+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 0.000 | 42.741 | 746.400 | 1127.741 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.07382 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 185.400 | 165.534 | 746.400 | 1435.934 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.28590 | 1.00000 |
| 3 | 338.600 | 0.000 | 45.114 | 185.400 | 579.000 | 746.400 | 1894.514 | 1.00000 | 0.00000 | 0.16834 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 166.476 | 185.400 | 579.000 | 746.400 | 2015.876 | 1.00000 | 0.00000 | 0.62118 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 246.005 | 30.763 | 163.611 | 85.966 | 500.398 | 746.400 | 1773.142 | 0.72654 | 0.12276 | 0.61049 | 0.46368 | 0.86424 | 1.00000 |
| 6 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 0.000 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1593.400 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 128.184 | 0.000 | 579.000 | 746.400 | 1453.584 | 0.00000 | 0.00000 | 0.47830 | 0.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 156.284 | 746.400 | 1241.284 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.26992 | 1.00000 |
| 10 | 165.739 | 0.000 | 133.278 | 0.000 | 579.000 | 746.400 | 1624.417 | 0.48948 | 0.00000 | 0.49731 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 268.000 | 0.000 | 579.000 | 746.400 | 1844.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
