# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T15:45:19+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 0.000 | 28.710 | 746.400 | 1113.710 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.04959 | 1.00000 |
| 3 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 21.360 | 182.138 | 105.913 | 579.000 | 746.400 | 1973.411 | 1.00000 | 0.08524 | 0.67962 | 0.57127 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 153.142 | 746.400 | 1423.542 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.26449 | 1.00000 |
| 6 | 234.078 | 0.000 | 157.521 | 75.221 | 579.000 | 746.400 | 1792.220 | 0.69131 | 0.00000 | 0.58776 | 0.40572 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 132.003 | 0.000 | 579.000 | 746.400 | 1457.403 | 0.00000 | 0.00000 | 0.49255 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 368.388 | 746.400 | 1638.788 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.63625 | 1.00000 |
| 10 | 338.600 | 250.600 | 10.992 | 0.000 | 579.000 | 746.400 | 1925.592 | 1.00000 | 1.00000 | 0.04102 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 12 | 228.963 | 55.325 | 166.350 | 117.027 | 467.050 | 746.400 | 1781.114 | 0.67620 | 0.22077 | 0.62071 | 0.63121 | 0.80665 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
