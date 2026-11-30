# methods_E_BS_committed_q12_s3_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 4,
acq qnehvi seed 20261310; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:49+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 137.428 | 0.000 | 185.400 | 579.000 | 746.400 | 1648.228 | 0.00000 | 0.54840 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 116.600 | 61.825 | 579.000 | 746.400 | 2093.025 | 1.00000 | 1.00000 | 0.43508 | 0.33347 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 138.995 | 185.400 | 579.000 | 746.400 | 1900.395 | 0.00000 | 1.00000 | 0.51864 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 165.352 | 250.600 | 203.435 | 159.384 | 579.000 | 746.400 | 2104.170 | 0.48834 | 1.00000 | 0.75908 | 0.85967 | 1.00000 | 1.00000 |
| 5 | 132.321 | 250.600 | 210.471 | 183.474 | 579.000 | 746.400 | 2102.267 | 0.39079 | 1.00000 | 0.78534 | 0.98961 | 1.00000 | 1.00000 |
| 6 | 70.487 | 250.600 | 206.677 | 185.400 | 579.000 | 746.400 | 2038.564 | 0.20817 | 1.00000 | 0.77118 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 43.252 | 250.600 | 205.101 | 185.400 | 579.000 | 746.400 | 2009.753 | 0.12774 | 1.00000 | 0.76530 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 187.244 | 250.600 | 209.954 | 144.831 | 579.000 | 746.400 | 2118.029 | 0.55299 | 1.00000 | 0.78341 | 0.78118 | 1.00000 | 1.00000 |
| 9 | 46.609 | 219.749 | 246.610 | 162.418 | 568.414 | 682.126 | 1925.927 | 0.13765 | 0.87689 | 0.92019 | 0.87604 | 0.98172 | 0.91389 |
| 10 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 11 | 338.600 | 226.768 | 98.434 | 94.661 | 579.000 | 746.400 | 2083.863 | 1.00000 | 0.90490 | 0.36729 | 0.51058 | 1.00000 | 1.00000 |
| 12 | 79.609 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 909.209 | 0.23511 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s3_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
