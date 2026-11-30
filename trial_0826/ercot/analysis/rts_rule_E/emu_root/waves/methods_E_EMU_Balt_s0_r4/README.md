# methods_E_EMU_Balt_s0_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 4,
acq qnehvi seed 20261010; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:26:11+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 194.570 | 205.931 | 70.528 | 109.809 | 354.646 | 746.400 | 1681.883 | 0.57463 | 0.82175 | 0.26316 | 0.59228 | 0.61251 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 559.967 | 1324.367 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.75022 |
| 3 | 0.000 | 0.000 | 44.138 | 185.400 | 579.000 | 746.400 | 1554.938 | 0.00000 | 0.00000 | 0.16469 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 268.000 | 185.400 | 376.599 | 746.400 | 1576.399 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.65043 | 1.00000 |
| 5 | 218.166 | 182.424 | 123.293 | 119.280 | 413.476 | 746.400 | 1803.038 | 0.64432 | 0.72795 | 0.46005 | 0.64336 | 0.71412 | 1.00000 |
| 6 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 1761.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 8 | 193.094 | 0.000 | 82.814 | 185.400 | 306.037 | 746.400 | 1513.745 | 0.57027 | 0.00000 | 0.30901 | 1.00000 | 0.52856 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s0_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
