# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T07:36:55+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 0.000 | 14.010 | 746.400 | 1099.010 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.02420 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 185.400 | 152.417 | 746.400 | 1422.817 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.26324 | 1.00000 |
| 3 | 338.600 | 0.000 | 45.054 | 185.400 | 579.000 | 746.400 | 1894.454 | 1.00000 | 0.00000 | 0.16811 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 165.670 | 185.400 | 579.000 | 746.400 | 2015.070 | 1.00000 | 0.00000 | 0.61817 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 245.798 | 30.519 | 163.605 | 86.321 | 499.198 | 746.400 | 1771.840 | 0.72592 | 0.12178 | 0.61047 | 0.46559 | 0.86217 | 1.00000 |
| 6 | 0.000 | 0.000 | 196.035 | 0.000 | 579.000 | 746.400 | 1521.435 | 0.00000 | 0.00000 | 0.73148 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 363.248 | 746.400 | 1633.648 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.62737 | 1.00000 |
| 10 | 164.342 | 0.000 | 144.828 | 0.000 | 579.000 | 746.400 | 1634.569 | 0.48536 | 0.00000 | 0.54040 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 268.000 | 0.000 | 579.000 | 746.400 | 1844.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 268.000 | 185.400 | 579.000 | 0.000 | 1371.000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
