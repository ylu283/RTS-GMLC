# methods_E_EMU_B_s0_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 3,
acq qnehvi seed 20261009; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:27:11+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 163.175 | 170.241 | 234.710 | 746.400 | 1565.125 | 0.00000 | 1.00000 | 0.60886 | 0.91823 | 0.40537 | 1.00000 |
| 2 | 0.000 | 250.600 | 80.811 | 185.400 | 0.000 | 642.364 | 1159.174 | 0.00000 | 1.00000 | 0.30153 | 1.00000 | 0.00000 | 0.86062 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 25.949 | 609.820 | 821.169 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.04482 | 0.81701 |
| 4 | 201.102 | 139.923 | 153.630 | 139.641 | 377.137 | 746.400 | 1757.832 | 0.59392 | 0.55835 | 0.57325 | 0.75319 | 0.65136 | 1.00000 |
| 5 | 338.600 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1932.000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 0.000 | 16.506 | 185.400 | 579.000 | 746.400 | 1865.906 | 1.00000 | 0.00000 | 0.06159 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 33.453 | 185.400 | 579.000 | 691.346 | 1489.200 | 0.00000 | 0.00000 | 0.12483 | 1.00000 | 1.00000 | 0.92624 |
| 8 | 228.572 | 0.000 | 117.921 | 185.400 | 448.885 | 673.588 | 1654.365 | 0.67505 | 0.00000 | 0.44000 | 1.00000 | 0.77528 | 0.90245 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s0_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
