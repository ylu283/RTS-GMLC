# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T08:09:13+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 338.600 | 0.000 | 46.018 | 185.400 | 579.000 | 746.400 | 1895.418 | 1.00000 | 0.00000 | 0.17171 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 167.657 | 746.400 | 1438.057 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.28956 | 1.00000 |
| 4 | 338.600 | 0.000 | 166.549 | 185.400 | 579.000 | 746.400 | 2015.949 | 1.00000 | 0.00000 | 0.62145 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 0.000 | 61.157 | 746.400 | 1146.157 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.10562 | 1.00000 |
| 6 | 0.000 | 250.600 | 268.000 | 0.000 | 579.000 | 746.400 | 1844.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1593.400 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 65.300 | 185.400 | 579.000 | 746.400 | 1576.100 | 0.00000 | 0.00000 | 0.24366 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 367.418 | 746.400 | 1637.818 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.63457 | 1.00000 |
| 10 | 231.829 | 49.337 | 161.220 | 185.400 | 448.651 | 746.400 | 1822.837 | 0.68467 | 0.19688 | 0.60157 | 1.00000 | 0.77487 | 1.00000 |
| 11 | 204.007 | 0.000 | 138.345 | 0.000 | 483.614 | 746.400 | 1572.367 | 0.60250 | 0.00000 | 0.51621 | 0.00000 | 0.83526 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 0.000 | 181.828 | 746.400 | 1266.828 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.31404 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
