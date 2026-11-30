# methods_E_EMU_Balt_s2_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 4,
acq qnehvi seed 20261210; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:29:54+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 212.438 | 71.495 | 103.873 | 185.400 | 374.581 | 672.779 | 1620.566 | 0.62740 | 0.28530 | 0.38759 | 1.00000 | 0.64695 | 0.90136 |
| 2 | 0.000 | 250.600 | 38.156 | 185.400 | 579.000 | 746.400 | 1799.556 | 0.00000 | 1.00000 | 0.14237 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 97.713 | 9.721 | 253.187 | 185.400 | 103.918 | 746.400 | 1396.340 | 0.28858 | 0.03879 | 0.94473 | 1.00000 | 0.17948 | 1.00000 |
| 4 | 139.211 | 65.228 | 171.695 | 185.400 | 244.723 | 746.400 | 1552.658 | 0.41114 | 0.26029 | 0.64065 | 1.00000 | 0.42267 | 1.00000 |
| 5 | 182.084 | 39.745 | 38.814 | 185.400 | 442.562 | 665.463 | 1554.068 | 0.53776 | 0.15860 | 0.14483 | 1.00000 | 0.76436 | 0.89156 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 595.681 | 1360.081 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.79807 |
| 7 | 0.000 | 0.000 | 268.000 | 185.400 | 124.779 | 746.400 | 1324.579 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.21551 | 1.00000 |
| 8 | 314.298 | 216.867 | 0.000 | 0.000 | 372.877 | 572.560 | 1476.602 | 0.92823 | 0.86539 | 0.00000 | 0.00000 | 0.64400 | 0.76710 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s2_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
