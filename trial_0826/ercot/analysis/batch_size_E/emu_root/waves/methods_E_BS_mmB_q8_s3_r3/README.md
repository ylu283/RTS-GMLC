# methods_E_BS_mmB_q8_s3_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 3,
acq qnehvi seed 20261309; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:51+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 114.330 | 250.600 | 206.263 | 185.400 | 579.000 | 746.400 | 2081.992 | 0.33765 | 1.00000 | 0.76964 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 140.801 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 905.201 | 0.41583 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 0.000 | 88.632 | 0.000 | 185.400 | 579.000 | 746.400 | 1599.432 | 0.00000 | 0.35368 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 570.391 | 1149.391 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.76419 |
| 5 | 338.600 | 250.600 | 25.342 | 185.400 | 579.000 | 746.400 | 2125.341 | 1.00000 | 1.00000 | 0.09456 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 3.827 | 250.600 | 200.999 | 185.400 | 579.000 | 746.400 | 1966.227 | 0.01130 | 1.00000 | 0.75000 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 177.811 | 250.600 | 214.366 | 185.400 | 579.000 | 746.400 | 2153.577 | 0.52514 | 1.00000 | 0.79987 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 115.180 | 185.400 | 579.000 | 746.400 | 1876.580 | 0.00000 | 1.00000 | 0.42978 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s3_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
