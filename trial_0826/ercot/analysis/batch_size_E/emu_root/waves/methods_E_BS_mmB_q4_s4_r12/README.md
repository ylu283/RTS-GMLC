# methods_E_BS_mmB_q4_s4_r12 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 12,
acq qnehvi seed 20261418; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:09:28+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 1168.200 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 2 | 45.705 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 810.105 | 0.13498 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 19.452 | 1122.452 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.02606 |
| 4 | 204.857 | 61.384 | 219.646 | 38.791 | 37.442 | 544.127 | 1106.247 | 0.60501 | 0.24495 | 0.81958 | 0.20923 | 0.06467 | 0.72900 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q4_s4_r12`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
