# methods_E_BS_mmB_q12_s3_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 2,
acq qnehvi seed 20261308; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:14+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 86.957 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 851.357 | 0.25681 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 24.877 | 250.600 | 211.684 | 185.400 | 579.000 | 746.400 | 1997.961 | 0.07347 | 1.00000 | 0.78986 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 87.727 | 0.000 | 185.400 | 579.000 | 746.400 | 1598.527 | 0.00000 | 0.35007 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 152.281 | 250.600 | 200.238 | 185.400 | 579.000 | 746.400 | 2113.919 | 0.44974 | 1.00000 | 0.74716 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 194.577 | 250.600 | 197.366 | 185.400 | 579.000 | 746.400 | 2153.343 | 0.57465 | 1.00000 | 0.73644 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 60.448 | 185.400 | 579.000 | 746.400 | 1821.848 | 0.00000 | 1.00000 | 0.22555 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 250.600 | 20.905 | 185.400 | 579.000 | 746.400 | 2120.905 | 1.00000 | 1.00000 | 0.07800 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 0.000 | 250.600 | 107.577 | 185.400 | 579.000 | 746.400 | 1868.977 | 0.00000 | 1.00000 | 0.40141 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 11 | 273.877 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1038.277 | 0.80885 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 12 | 51.916 | 250.600 | 211.030 | 185.400 | 579.000 | 746.400 | 2024.346 | 0.15333 | 1.00000 | 0.78742 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s3_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
