# methods_E_EMU_B_s3_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 2,
acq qnehvi seed 20261308; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:33:04+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 104.378 | 134.645 | 0.000 | 746.400 | 1236.023 | 0.00000 | 1.00000 | 0.38947 | 0.72624 | 0.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 131.750 | 129.897 | 579.000 | 746.400 | 1925.647 | 1.00000 | 0.00000 | 0.49160 | 0.70063 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 12.471 | 649.582 | 847.453 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.02154 | 0.87029 |
| 4 | 0.000 | 0.000 | 194.539 | 169.628 | 175.013 | 746.400 | 1285.579 | 0.00000 | 0.00000 | 0.72589 | 0.91493 | 0.30227 | 1.00000 |
| 5 | 36.930 | 54.992 | 219.226 | 126.861 | 359.356 | 746.400 | 1543.765 | 0.10907 | 0.21944 | 0.81801 | 0.68425 | 0.62065 | 1.00000 |
| 6 | 338.600 | 100.588 | 186.390 | 92.483 | 579.000 | 746.400 | 2043.460 | 1.00000 | 0.40139 | 0.69548 | 0.49883 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 237.788 | 185.400 | 27.349 | 746.400 | 1196.937 | 0.00000 | 0.00000 | 0.88727 | 1.00000 | 0.04724 | 1.00000 |
| 8 | 0.000 | 0.000 | 146.828 | 135.483 | 579.000 | 698.982 | 1560.294 | 0.00000 | 0.00000 | 0.54787 | 0.73076 | 1.00000 | 0.93647 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s3_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
