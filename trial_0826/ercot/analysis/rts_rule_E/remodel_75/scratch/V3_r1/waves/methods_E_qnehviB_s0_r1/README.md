# methods_E_qnehviB_s0_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 1,
acq qnehvi seed 20261007; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T07:39:31+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 76.126 | 185.400 | 579.000 | 746.400 | 1925.526 | 1.00000 | 0.00000 | 0.28405 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 125.409 | 185.400 | 23.882 | 746.400 | 1081.091 | 0.00000 | 0.00000 | 0.46794 | 1.00000 | 0.04125 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 202.644 | 185.400 | 579.000 | 746.400 | 2052.043 | 1.00000 | 0.00000 | 0.75613 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 268.000 | 185.400 | 579.000 | 746.400 | 1778.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 160.007 | 185.400 | 159.859 | 746.400 | 1251.666 | 0.00000 | 0.00000 | 0.59704 | 1.00000 | 0.27609 | 1.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 168.487 | 0.000 | 180.327 | 185.400 | 360.932 | 746.400 | 1641.546 | 0.49760 | 0.00000 | 0.67286 | 1.00000 | 0.62337 | 1.00000 |
| 10 | 0.000 | 0.000 | 14.110 | 185.400 | 579.000 | 746.400 | 1524.910 | 0.00000 | 0.00000 | 0.05265 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
