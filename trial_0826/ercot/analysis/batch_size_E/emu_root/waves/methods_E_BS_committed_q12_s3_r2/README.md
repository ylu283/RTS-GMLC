# methods_E_BS_committed_q12_s3_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 2,
acq qnehvi seed 20261308; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:10+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 157.326 | 250.600 | 202.415 | 185.400 | 579.000 | 746.400 | 2121.141 | 0.46464 | 1.00000 | 0.75528 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 23.742 | 250.600 | 217.489 | 185.400 | 579.000 | 746.400 | 2002.631 | 0.07012 | 1.00000 | 0.81153 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 35.796 | 185.400 | 579.000 | 746.400 | 1797.196 | 0.00000 | 1.00000 | 0.13357 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1015.000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 5 | 202.203 | 250.600 | 201.102 | 185.400 | 579.000 | 746.400 | 2164.705 | 0.59717 | 1.00000 | 0.75038 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 51.917 | 250.600 | 215.010 | 185.400 | 579.000 | 746.400 | 2028.327 | 0.15333 | 1.00000 | 0.80228 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 48.701 | 185.400 | 579.000 | 0.000 | 1063.701 | 0.00000 | 1.00000 | 0.18172 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 116.243 | 185.400 | 579.000 | 746.400 | 1877.643 | 0.00000 | 1.00000 | 0.43374 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 250.600 | 66.738 | 185.400 | 579.000 | 746.400 | 2166.738 | 1.00000 | 1.00000 | 0.24902 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 213.935 | 185.400 | 579.000 | 746.400 | 1975.335 | 0.00000 | 1.00000 | 0.79827 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s3_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
