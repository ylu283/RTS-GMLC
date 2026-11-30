# methods_E_BS_mmB_q12_s3_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 4,
acq qnehvi seed 20261310; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:57+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 133.367 | 0.000 | 185.400 | 579.000 | 746.400 | 1644.167 | 0.00000 | 0.53219 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 96.328 | 185.400 | 579.000 | 746.400 | 2196.328 | 1.00000 | 1.00000 | 0.35943 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 696.948 | 1461.348 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.93375 |
| 4 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 135.215 | 237.936 | 185.400 | 579.000 | 746.400 | 1883.951 | 0.00000 | 0.53956 | 0.88782 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 117.808 | 185.400 | 0.000 | 746.400 | 1049.608 | 0.00000 | 0.00000 | 0.43958 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 515.018 | 1279.418 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.69000 |
| 8 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 9 | 139.450 | 250.600 | 199.545 | 185.400 | 579.000 | 746.400 | 2100.395 | 0.41184 | 1.00000 | 0.74457 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 338.600 | 226.367 | 0.000 | 185.400 | 579.000 | 746.400 | 2075.767 | 1.00000 | 0.90330 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 2100.000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 206.504 | 250.600 | 153.594 | 185.400 | 579.000 | 746.400 | 2121.499 | 0.60988 | 1.00000 | 0.57311 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s3_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
