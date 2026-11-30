# methods_E_BS_committed_q12_s1_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 1,
acq qnehvi seed 20261107; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:29+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 615.441 | 1379.841 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.82455 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 764.400 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 0.000 | 250.600 | 162.275 | 185.400 | 579.000 | 746.400 | 1923.675 | 0.00000 | 1.00000 | 0.60550 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 1761.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 82.454 | 250.600 | 209.293 | 185.400 | 579.000 | 746.400 | 2053.146 | 0.24351 | 1.00000 | 0.78094 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 19.759 | 0.000 | 185.400 | 579.000 | 746.400 | 1530.559 | 0.00000 | 0.07885 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 10 | 98.684 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 863.084 | 0.29145 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 11 | 0.000 | 250.600 | 74.214 | 185.400 | 579.000 | 746.400 | 1835.613 | 0.00000 | 1.00000 | 0.27692 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 153.925 | 250.600 | 213.934 | 185.400 | 579.000 | 746.400 | 2129.259 | 0.45459 | 1.00000 | 0.79826 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s1_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
