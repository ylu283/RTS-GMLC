# methods_E_BS_mmB_q12_s3_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 3,
acq qnehvi seed 20261309; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:33+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 47.820 | 185.400 | 579.000 | 746.400 | 2147.820 | 1.00000 | 1.00000 | 0.17843 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 137.603 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 902.003 | 0.40639 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 9.667 | 56.503 | 20.876 | 10.551 | 574.777 | 361.987 | 1034.361 | 0.02855 | 0.22547 | 0.07790 | 0.05691 | 0.99271 | 0.48498 |
| 4 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 207.408 | 185.400 | 579.000 | 746.400 | 1968.808 | 0.00000 | 1.00000 | 0.77391 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 128.407 | 250.600 | 178.166 | 185.400 | 579.000 | 746.400 | 2067.973 | 0.37923 | 1.00000 | 0.66480 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 166.528 | 220.082 | 173.627 | 170.025 | 540.806 | 731.387 | 2002.456 | 0.49181 | 0.87822 | 0.64786 | 0.91707 | 0.93404 | 0.97989 |
| 8 | 0.000 | 0.000 | 0.000 | 60.046 | 579.000 | 0.000 | 639.046 | 0.00000 | 0.00000 | 0.00000 | 0.32388 | 1.00000 | 0.00000 |
| 9 | 0.000 | 47.557 | 0.000 | 185.400 | 579.000 | 746.400 | 1558.357 | 0.00000 | 0.18977 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 11 | 0.000 | 250.600 | 0.000 | 71.775 | 579.000 | 746.400 | 1647.775 | 0.00000 | 1.00000 | 0.00000 | 0.38713 | 1.00000 | 1.00000 |
| 12 | 338.600 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 1168.200 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s3_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
