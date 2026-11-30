# methods_E_EMU_B_s4_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 3,
acq qnehvi seed 20261409; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:35:41+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 151.953 | 158.821 | 426.942 | 746.400 | 1484.116 | 0.00000 | 0.00000 | 0.56699 | 0.85664 | 0.73738 | 1.00000 |
| 2 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 281.039 | 20.981 | 136.624 | 141.334 | 452.582 | 698.799 | 1731.360 | 0.83000 | 0.08372 | 0.50979 | 0.76232 | 0.78166 | 0.93623 |
| 4 | 0.000 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1593.400 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 250.600 | 0.000 | 0.000 | 93.228 | 0.000 | 682.428 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.16102 | 0.00000 |
| 6 | 0.000 | 0.000 | 214.697 | 185.400 | 160.763 | 746.400 | 1307.260 | 0.00000 | 0.00000 | 0.80111 | 1.00000 | 0.27766 | 1.00000 |
| 7 | 70.987 | 0.000 | 202.958 | 114.144 | 414.431 | 746.400 | 1548.919 | 0.20965 | 0.00000 | 0.75730 | 0.61566 | 0.71577 | 1.00000 |
| 8 | 15.090 | 205.937 | 222.913 | 106.344 | 265.093 | 746.400 | 1561.778 | 0.04457 | 0.82178 | 0.83176 | 0.57359 | 0.45785 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s4_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
