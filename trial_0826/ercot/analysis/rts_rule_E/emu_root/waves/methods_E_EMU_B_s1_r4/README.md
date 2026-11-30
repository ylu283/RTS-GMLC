# methods_E_EMU_B_s1_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 4,
acq qnehvi seed 20261110; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:30:03+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 143.249 | 170.651 | 187.459 | 113.729 | 285.908 | 746.400 | 1647.397 | 0.42306 | 0.68097 | 0.69947 | 0.61342 | 0.49380 | 1.00000 |
| 2 | 0.000 | 0.000 | 137.626 | 185.400 | 579.000 | 746.400 | 1648.426 | 0.00000 | 0.00000 | 0.51353 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 227.324 | 81.153 | 0.000 | 746.400 | 1305.477 | 0.00000 | 1.00000 | 0.84822 | 0.43772 | 0.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 93.567 | 89.161 | 579.000 | 746.400 | 1846.729 | 1.00000 | 0.00000 | 0.34913 | 0.48091 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 43.714 | 746.400 | 975.514 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.07550 | 1.00000 |
| 6 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 24.848 | 185.400 | 579.000 | 746.400 | 1535.647 | 0.00000 | 0.00000 | 0.09271 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 243.130 | 103.967 | 167.909 | 109.100 | 559.554 | 746.400 | 1930.060 | 0.71804 | 0.41487 | 0.62653 | 0.58846 | 0.96641 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s1_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
