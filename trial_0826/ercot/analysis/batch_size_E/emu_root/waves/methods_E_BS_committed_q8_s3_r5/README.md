# methods_E_BS_committed_q8_s3_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 5,
acq qnehvi seed 20261311; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:55:54+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 64.281 | 196.661 | 185.400 | 579.000 | 746.400 | 2110.342 | 1.00000 | 0.25651 | 0.73381 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 216.319 | 185.400 | 579.000 | 746.400 | 1977.719 | 0.00000 | 1.00000 | 0.80716 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 5 | 167.597 | 250.600 | 216.454 | 185.400 | 579.000 | 746.400 | 2145.451 | 0.49497 | 1.00000 | 0.80767 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 50.196 | 250.600 | 219.268 | 185.400 | 579.000 | 746.400 | 2030.864 | 0.14825 | 1.00000 | 0.81817 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 136.509 | 185.400 | 579.000 | 746.400 | 1985.909 | 1.00000 | 0.00000 | 0.50936 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 203.876 | 250.600 | 218.418 | 177.112 | 579.000 | 746.400 | 2175.406 | 0.60211 | 1.00000 | 0.81499 | 0.95530 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s3_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
