# methods_E_BS_committed_q12_s4_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 4,
acq qnehvi seed 20261410; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:58+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 3.692 | 185.400 | 579.000 | 746.400 | 2103.692 | 1.00000 | 1.00000 | 0.01378 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 72.920 | 176.312 | 579.000 | 746.400 | 2163.832 | 1.00000 | 1.00000 | 0.27209 | 0.95098 | 1.00000 | 1.00000 |
| 3 | 338.600 | 250.600 | 139.058 | 152.839 | 579.000 | 746.400 | 2206.497 | 1.00000 | 1.00000 | 0.51887 | 0.82437 | 1.00000 | 1.00000 |
| 4 | 230.087 | 250.600 | 196.284 | 185.400 | 579.000 | 746.400 | 2187.770 | 0.67952 | 1.00000 | 0.73240 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 250.600 | 109.605 | 144.632 | 579.000 | 746.400 | 2168.837 | 1.00000 | 1.00000 | 0.40897 | 0.78011 | 1.00000 | 1.00000 |
| 6 | 1.272 | 250.600 | 206.498 | 185.400 | 579.000 | 746.400 | 1969.170 | 0.00376 | 1.00000 | 0.77051 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 185.400 | 307.685 | 746.400 | 1239.485 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.53141 | 1.00000 |
| 8 | 338.600 | 250.600 | 157.281 | 133.821 | 579.000 | 746.400 | 2205.702 | 1.00000 | 1.00000 | 0.58687 | 0.72180 | 1.00000 | 1.00000 |
| 9 | 0.000 | 59.750 | 0.000 | 185.400 | 579.000 | 0.000 | 824.150 | 0.00000 | 0.23843 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 10 | 18.391 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1033.391 | 0.05431 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 11 | 165.075 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 929.475 | 0.48752 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 12 | 288.949 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 2050.349 | 0.85336 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s4_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
