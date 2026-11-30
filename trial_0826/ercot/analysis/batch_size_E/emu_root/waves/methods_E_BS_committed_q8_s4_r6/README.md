# methods_E_BS_committed_q8_s4_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 6,
acq qnehvi seed 20261412; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:56:56+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 119.248 | 68.033 | 579.000 | 746.400 | 2101.881 | 1.00000 | 1.00000 | 0.44496 | 0.36696 | 1.00000 | 1.00000 |
| 2 | 338.600 | 7.190 | 268.000 | 185.400 | 579.000 | 746.400 | 2124.590 | 1.00000 | 0.02869 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 24.076 | 250.600 | 188.503 | 185.400 | 579.000 | 746.400 | 1973.980 | 0.07110 | 1.00000 | 0.70337 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 105.662 | 250.600 | 194.159 | 183.487 | 579.000 | 746.400 | 2059.308 | 0.31206 | 1.00000 | 0.72447 | 0.98968 | 1.00000 | 1.00000 |
| 5 | 46.897 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 811.296 | 0.13850 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 43.537 | 0.000 | 185.400 | 579.000 | 746.400 | 1554.337 | 0.00000 | 0.17373 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 218.525 | 250.600 | 207.083 | 161.511 | 579.000 | 746.400 | 2163.119 | 0.64538 | 1.00000 | 0.77270 | 0.87115 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s4_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
