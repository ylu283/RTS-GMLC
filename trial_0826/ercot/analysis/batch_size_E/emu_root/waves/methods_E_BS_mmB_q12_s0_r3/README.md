# methods_E_BS_mmB_q12_s0_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 3,
acq qnehvi seed 20261009; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:57:50+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 79.906 | 579.000 | 0.000 | 909.506 | 0.00000 | 1.00000 | 0.00000 | 0.43099 | 1.00000 | 0.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 3 | 40.954 | 250.600 | 235.674 | 185.400 | 579.000 | 746.400 | 2038.028 | 0.12095 | 1.00000 | 0.87938 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 136.086 | 250.600 | 163.768 | 185.400 | 579.000 | 746.400 | 2061.254 | 0.40191 | 1.00000 | 0.61107 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 71.610 | 0.000 | 185.400 | 579.000 | 746.400 | 1582.410 | 0.00000 | 0.28576 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 28.400 | 579.000 | 746.400 | 1353.800 | 0.00000 | 0.00000 | 0.00000 | 0.15318 | 1.00000 | 1.00000 |
| 9 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 245.730 | 1010.130 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.32922 |
| 10 | 338.600 | 250.600 | 86.702 | 185.400 | 579.000 | 746.400 | 2186.702 | 1.00000 | 1.00000 | 0.32351 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 35.570 | 185.400 | 579.000 | 746.400 | 1796.970 | 0.00000 | 1.00000 | 0.13272 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s0_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
