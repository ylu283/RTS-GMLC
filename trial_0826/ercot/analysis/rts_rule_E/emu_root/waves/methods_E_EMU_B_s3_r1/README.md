# methods_E_EMU_B_s3_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 1,
acq qnehvi seed 20261307; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:32:37+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 61.689 | 181.426 | 579.000 | 746.400 | 1907.116 | 1.00000 | 0.00000 | 0.23018 | 0.97857 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 345.834 | 746.400 | 1277.634 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.59730 | 1.00000 |
| 3 | 338.600 | 3.198 | 203.149 | 146.811 | 579.000 | 746.400 | 2017.157 | 1.00000 | 0.01276 | 0.75802 | 0.79186 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 97.247 | 746.400 | 1029.047 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.16796 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 202.324 | 173.955 | 579.000 | 746.400 | 1701.679 | 0.00000 | 0.00000 | 0.75494 | 0.93827 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 62.851 | 185.400 | 579.000 | 746.400 | 1573.651 | 0.00000 | 0.00000 | 0.23452 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 156.247 | 46.673 | 135.993 | 150.232 | 387.848 | 746.400 | 1623.393 | 0.46145 | 0.18624 | 0.50744 | 0.81031 | 0.66986 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s3_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
