# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T07:35:52+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 0.000 | 28.359 | 746.400 | 1113.359 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.04898 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 |
| 3 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 2.896 | 165.713 | 185.400 | 579.000 | 746.400 | 2018.009 | 1.00000 | 0.01156 | 0.61833 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 0.000 | 305.908 | 746.400 | 1390.908 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.52834 | 1.00000 |
| 6 | 0.000 | 250.600 | 158.194 | 185.400 | 579.000 | 746.400 | 1919.594 | 0.00000 | 1.00000 | 0.59027 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 185.400 | 3.691 | 746.400 | 1274.091 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00637 | 1.00000 |
| 8 | 262.592 | 54.658 | 161.935 | 29.692 | 491.449 | 746.400 | 1746.726 | 0.77552 | 0.21811 | 0.60423 | 0.16015 | 0.84879 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 344.427 | 746.400 | 1614.827 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.59487 | 1.00000 |
| 10 | 161.540 | 0.000 | 140.757 | 0.000 | 579.000 | 746.400 | 1627.697 | 0.47708 | 0.00000 | 0.52521 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 0.000 | 0.000 | 81.579 | 185.400 | 579.000 | 746.400 | 1592.379 | 0.00000 | 0.00000 | 0.30440 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 210.640 | 0.000 | 0.000 | 746.400 | 1207.640 | 0.00000 | 1.00000 | 0.78597 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
