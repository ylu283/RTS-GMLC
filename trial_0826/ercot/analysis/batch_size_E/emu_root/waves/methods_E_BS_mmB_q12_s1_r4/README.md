# methods_E_BS_mmB_q12_s1_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 4,
acq qnehvi seed 20261110; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:20+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 56.204 | 185.400 | 0.000 | 746.400 | 1238.604 | 0.00000 | 1.00000 | 0.20972 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 0.000 | 95.417 | 0.000 | 185.400 | 579.000 | 746.400 | 1606.217 | 0.00000 | 0.38076 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 250.600 | 83.907 | 185.400 | 579.000 | 746.400 | 2183.907 | 1.00000 | 1.00000 | 0.31309 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 250.600 | 0.000 | 36.607 | 0.000 | 0.000 | 625.807 | 1.00000 | 1.00000 | 0.00000 | 0.19745 | 0.00000 | 0.00000 |
| 5 | 338.600 | 250.600 | 107.322 | 185.400 | 579.000 | 746.400 | 2207.322 | 1.00000 | 1.00000 | 0.40046 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 62.339 | 185.400 | 0.000 | 746.400 | 994.139 | 0.00000 | 0.00000 | 0.23261 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 2100.000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 66.127 | 579.000 | 0.000 | 645.127 | 0.00000 | 0.00000 | 0.00000 | 0.35667 | 1.00000 | 0.00000 |
| 9 | 42.828 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 807.228 | 0.12648 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 10 | 0.000 | 0.000 | 84.696 | 0.000 | 0.000 | 746.400 | 831.096 | 0.00000 | 0.00000 | 0.31603 | 0.00000 | 0.00000 | 1.00000 |
| 11 | 0.000 | 124.591 | 0.000 | 185.400 | 579.000 | 0.000 | 888.991 | 0.00000 | 0.49717 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 12 | 0.000 | 0.000 | 118.370 | 185.400 | 0.000 | 746.400 | 1050.170 | 0.00000 | 0.00000 | 0.44168 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s1_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
