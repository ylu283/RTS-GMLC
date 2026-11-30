# methods_E_BS_committed_q4_s3_r11 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 11,
acq qnehvi seed 20261317; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:06:38+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 216.287 | 250.600 | 203.283 | 154.480 | 579.000 | 746.400 | 2150.050 | 0.63877 | 1.00000 | 0.75852 | 0.83323 | 1.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 52.095 | 579.000 | 746.400 | 1628.095 | 0.00000 | 1.00000 | 0.00000 | 0.28099 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 35.957 | 185.400 | 579.000 | 746.400 | 1797.356 | 0.00000 | 1.00000 | 0.13417 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 85.295 | 0.000 | 185.400 | 579.000 | 746.400 | 1596.095 | 0.00000 | 0.34036 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s3_r11`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
