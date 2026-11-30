# methods_E_BS_mmB_q8_s2_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 4,
acq qnehvi seed 20261210; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:28+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 138.809 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1153.809 | 0.40995 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 100.076 | 250.600 | 225.352 | 185.400 | 579.000 | 746.400 | 2086.828 | 0.29556 | 1.00000 | 0.84086 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 111.237 | 185.400 | 579.000 | 746.400 | 1872.637 | 0.00000 | 1.00000 | 0.41506 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 6 | 338.600 | 250.600 | 91.140 | 185.400 | 579.000 | 746.400 | 2191.140 | 1.00000 | 1.00000 | 0.34008 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 268.000 | 0.000 | 0.000 | 746.400 | 1014.400 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 130.901 | 185.400 | 0.000 | 746.400 | 1062.701 | 0.00000 | 0.00000 | 0.48844 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s2_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
