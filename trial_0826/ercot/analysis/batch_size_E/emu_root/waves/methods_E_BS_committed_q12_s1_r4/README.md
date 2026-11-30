# methods_E_BS_committed_q12_s1_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 4,
acq qnehvi seed 20261110; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:20+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 185.400 | 32.080 | 746.400 | 963.880 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.05541 | 1.00000 |
| 2 | 0.000 | 0.000 | 85.001 | 185.400 | 0.000 | 746.400 | 1016.801 | 0.00000 | 0.00000 | 0.31717 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 137.361 | 0.000 | 746.400 | 883.761 | 0.00000 | 0.00000 | 0.00000 | 0.74089 | 0.00000 | 1.00000 |
| 4 | 210.252 | 250.600 | 210.494 | 177.779 | 579.000 | 746.400 | 2174.526 | 0.62095 | 1.00000 | 0.78543 | 0.95890 | 1.00000 | 1.00000 |
| 5 | 176.541 | 250.600 | 206.723 | 184.738 | 579.000 | 746.400 | 2144.002 | 0.52139 | 1.00000 | 0.77135 | 0.99643 | 1.00000 | 1.00000 |
| 6 | 185.973 | 250.600 | 206.626 | 182.952 | 579.000 | 746.400 | 2151.551 | 0.54924 | 1.00000 | 0.77099 | 0.98680 | 1.00000 | 1.00000 |
| 7 | 24.803 | 250.600 | 188.176 | 185.400 | 579.000 | 746.400 | 1974.379 | 0.07325 | 1.00000 | 0.70215 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 36.257 | 185.400 | 579.000 | 746.400 | 1797.657 | 0.00000 | 1.00000 | 0.13529 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 23.075 | 1126.075 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.03092 |
| 10 | 338.600 | 207.324 | 161.299 | 185.400 | 579.000 | 650.897 | 2122.520 | 1.00000 | 0.82731 | 0.60186 | 1.00000 | 1.00000 | 0.87205 |
| 11 | 115.413 | 250.600 | 198.701 | 185.400 | 579.000 | 746.400 | 2075.515 | 0.34085 | 1.00000 | 0.74142 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s1_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
