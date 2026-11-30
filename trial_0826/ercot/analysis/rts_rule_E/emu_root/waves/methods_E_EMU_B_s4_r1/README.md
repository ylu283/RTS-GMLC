# methods_E_EMU_B_s4_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 1,
acq qnehvi seed 20261407; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:34:37+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 62.228 | 181.033 | 579.000 | 746.400 | 1907.262 | 1.00000 | 0.00000 | 0.23220 | 0.97645 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 360.514 | 746.400 | 1292.314 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.62265 | 1.00000 |
| 3 | 338.600 | 0.000 | 214.889 | 138.513 | 579.000 | 746.400 | 2017.401 | 1.00000 | 0.00000 | 0.80182 | 0.74710 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 103.314 | 746.400 | 1035.114 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.17844 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 80.383 | 185.400 | 576.678 | 746.400 | 1588.862 | 0.00000 | 0.00000 | 0.29994 | 1.00000 | 0.99599 | 1.00000 |
| 7 | 132.983 | 44.680 | 139.137 | 149.460 | 389.092 | 746.400 | 1601.752 | 0.39274 | 0.17829 | 0.51917 | 0.80615 | 0.67201 | 1.00000 |
| 8 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s4_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
