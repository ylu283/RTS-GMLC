# methods_E_BS_mmB_q4_s3_r12 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 12,
acq qnehvi seed 20261318; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:07:28+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 124.859 | 137.200 | 57.330 | 47.026 | 342.876 | 351.764 | 1061.055 | 0.36875 | 0.54748 | 0.21392 | 0.25365 | 0.59219 | 0.47128 |
| 2 | 206.082 | 168.726 | 26.871 | 117.017 | 515.764 | 541.990 | 1576.450 | 0.60863 | 0.67329 | 0.10026 | 0.63116 | 0.89078 | 0.72614 |
| 3 | 148.448 | 51.779 | 131.439 | 2.315 | 220.168 | 385.568 | 939.717 | 0.43842 | 0.20662 | 0.49044 | 0.01249 | 0.38026 | 0.51657 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 153.256 | 917.656 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.20533 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q4_s3_r12`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
