# methods_E_BS_mmB_q4_s2_r11 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 11,
acq qnehvi seed 20261217; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:05:14+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 111.944 | 0.000 | 16.854 | 185.400 | 579.000 | 0.000 | 893.198 | 0.33061 | 0.00000 | 0.06289 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 366.902 | 1131.302 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.49156 |
| 3 | 338.600 | 140.999 | 167.915 | 185.400 | 579.000 | 746.400 | 2158.313 | 1.00000 | 0.56264 | 0.62655 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 18.515 | 250.600 | 250.747 | 185.400 | 579.000 | 746.400 | 2030.662 | 0.05468 | 1.00000 | 0.93562 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q4_s2_r11`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
