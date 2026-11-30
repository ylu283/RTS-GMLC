# methods_E_BS_committed_q12_s4_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 2,
acq qnehvi seed 20261408; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:24+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 55.967 | 0.000 | 746.400 | 802.367 | 0.00000 | 0.00000 | 0.00000 | 0.30187 | 0.00000 | 1.00000 |
| 2 | 22.217 | 250.600 | 218.597 | 185.400 | 579.000 | 746.400 | 2002.213 | 0.06561 | 1.00000 | 0.81566 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 96.425 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 860.825 | 0.28478 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 35.737 | 1138.737 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.04788 |
| 5 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 35.543 | 185.400 | 579.000 | 746.400 | 1796.943 | 0.00000 | 1.00000 | 0.13262 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 269.814 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1034.214 | 0.79685 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 50.483 | 250.600 | 215.776 | 185.400 | 579.000 | 746.400 | 2027.659 | 0.14909 | 1.00000 | 0.80513 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 11 | 117.629 | 250.600 | 208.275 | 185.400 | 579.000 | 746.400 | 2087.304 | 0.34740 | 1.00000 | 0.77715 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 114.887 | 185.400 | 579.000 | 746.400 | 1876.287 | 0.00000 | 1.00000 | 0.42868 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s4_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
