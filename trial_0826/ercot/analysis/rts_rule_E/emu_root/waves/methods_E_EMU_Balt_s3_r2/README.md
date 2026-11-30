# methods_E_EMU_Balt_s3_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 2,
acq qnehvi seed 20261308; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:30:36+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 115.381 | 0.000 | 158.006 | 161.589 | 491.989 | 746.400 | 1673.365 | 0.34076 | 0.00000 | 0.58958 | 0.87157 | 0.84972 | 1.00000 |
| 2 | 0.000 | 0.000 | 166.773 | 185.400 | 202.576 | 746.400 | 1301.149 | 0.00000 | 0.00000 | 0.62229 | 1.00000 | 0.34987 | 1.00000 |
| 3 | 187.173 | 58.171 | 160.498 | 144.966 | 516.530 | 746.400 | 1813.738 | 0.55278 | 0.23213 | 0.59887 | 0.78191 | 0.89211 | 1.00000 |
| 4 | 0.000 | 250.600 | 113.755 | 79.879 | 0.000 | 746.400 | 1190.633 | 0.00000 | 1.00000 | 0.42446 | 0.43084 | 0.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 125.420 | 185.400 | 579.000 | 746.400 | 1886.820 | 0.00000 | 1.00000 | 0.46799 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 122.908 | 185.400 | 0.000 | 746.400 | 1054.708 | 0.00000 | 0.00000 | 0.45861 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 163.124 | 185.400 | 579.000 | 746.400 | 1673.924 | 0.00000 | 0.00000 | 0.60867 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s3_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
