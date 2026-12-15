# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T08:12:18+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 0.000 | 42.460 | 746.400 | 1127.460 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.07333 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 160.477 | 746.400 | 1430.877 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.27716 | 1.00000 |
| 4 | 338.600 | 0.000 | 167.645 | 185.400 | 579.000 | 746.400 | 2017.045 | 1.00000 | 0.00000 | 0.62554 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 2.473 | 0.000 | 0.000 | 0.000 | 0.000 | 2.473 | 0.00000 | 0.00987 | 0.00000 | 0.00000 | 0.00000 | 0.00000 |
| 6 | 0.000 | 250.600 | 157.325 | 185.400 | 579.000 | 746.400 | 1918.725 | 0.00000 | 1.00000 | 0.58704 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 0.000 | 234.102 | 746.400 | 1319.102 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.40432 | 1.00000 |
| 8 | 161.264 | 0.000 | 125.615 | 0.000 | 579.000 | 746.400 | 1612.279 | 0.47627 | 0.00000 | 0.46871 | 0.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 359.710 | 746.400 | 1630.110 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.62126 | 1.00000 |
| 10 | 237.992 | 50.910 | 157.878 | 185.400 | 447.140 | 746.400 | 1825.720 | 0.70287 | 0.20315 | 0.58910 | 1.00000 | 0.77226 | 1.00000 |
| 11 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
