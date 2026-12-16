# methods_E_qnehvi_s0_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 4,
acq qnehvi seed 20261010; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-16T07:07:15+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 0.000 | 185.400 | 476.281 | 746.400 | 1997.280 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 0.82259 | 1.00000 |
| 2 | 338.600 | 134.748 | 0.000 | 185.400 | 560.335 | 746.400 | 1965.483 | 1.00000 | 0.53770 | 0.00000 | 1.00000 | 0.96776 | 1.00000 |
| 3 | 338.600 | 250.600 | 32.837 | 158.713 | 539.306 | 746.400 | 2066.456 | 1.00000 | 1.00000 | 0.12253 | 0.85606 | 0.93144 | 1.00000 |
| 4 | 338.600 | 250.600 | 0.000 | 172.812 | 550.182 | 746.400 | 2058.595 | 1.00000 | 1.00000 | 0.00000 | 0.93211 | 0.95023 | 1.00000 |
| 5 | 0.000 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1593.400 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 250.600 | 46.259 | 152.490 | 537.892 | 746.400 | 2072.241 | 1.00000 | 1.00000 | 0.17261 | 0.82249 | 0.92900 | 1.00000 |
| 7 | 0.000 | 0.000 | 268.000 | 0.000 | 579.000 | 0.000 | 847.000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 |
| 8 | 338.600 | 250.600 | 20.799 | 169.042 | 525.176 | 746.400 | 2050.617 | 1.00000 | 1.00000 | 0.07761 | 0.91177 | 0.90704 | 1.00000 |
| 9 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 627.257 | 1980.857 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.84038 |
| 10 | 0.000 | 0.000 | 34.015 | 185.400 | 579.000 | 746.400 | 1544.815 | 0.00000 | 0.00000 | 0.12692 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 250.600 | 0.000 | 185.400 | 410.445 | 746.400 | 1931.445 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 0.70889 | 1.00000 |
| 12 | 338.600 | 0.000 | 204.008 | 185.400 | 573.432 | 746.400 | 2047.840 | 1.00000 | 0.00000 | 0.76123 | 1.00000 | 0.99038 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehvi_s0_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
