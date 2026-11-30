# methods_E_EMU_B_s2_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 2,
acq qnehvi seed 20261208; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:30:57+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 160.815 | 925.215 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.21545 |
| 2 | 0.000 | 250.600 | 56.533 | 136.222 | 0.000 | 746.400 | 1189.755 | 0.00000 | 1.00000 | 0.21094 | 0.73475 | 0.00000 | 1.00000 |
| 3 | 338.600 | 36.139 | 100.309 | 132.232 | 579.000 | 746.400 | 1932.680 | 1.00000 | 0.14421 | 0.37429 | 0.71323 | 1.00000 | 1.00000 |
| 4 | 338.600 | 98.494 | 268.000 | 0.000 | 579.000 | 746.400 | 2030.494 | 1.00000 | 0.39303 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 139.281 | 94.752 | 98.868 | 284.741 | 746.400 | 1702.642 | 1.00000 | 0.55579 | 0.35355 | 0.53327 | 0.49178 | 1.00000 |
| 6 | 0.000 | 148.245 | 169.277 | 112.175 | 154.631 | 746.400 | 1330.729 | 0.00000 | 0.59156 | 0.63163 | 0.60504 | 0.26707 | 1.00000 |
| 7 | 0.000 | 0.000 | 22.454 | 185.400 | 579.000 | 713.314 | 1500.168 | 0.00000 | 0.00000 | 0.08378 | 1.00000 | 1.00000 | 0.95567 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 437.541 | 1201.941 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.58620 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s2_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
