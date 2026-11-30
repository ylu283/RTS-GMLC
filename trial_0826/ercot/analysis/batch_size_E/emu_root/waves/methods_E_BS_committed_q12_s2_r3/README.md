# methods_E_BS_committed_q12_s2_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 3,
acq qnehvi seed 20261209; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:00:15+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 128.813 | 146.919 | 579.000 | 746.400 | 2190.332 | 1.00000 | 1.00000 | 0.48065 | 0.79244 | 1.00000 | 1.00000 |
| 3 | 221.486 | 250.600 | 196.705 | 185.400 | 579.000 | 746.400 | 2179.591 | 0.65412 | 1.00000 | 0.73397 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 39.792 | 579.000 | 0.000 | 618.792 | 0.00000 | 0.00000 | 0.00000 | 0.21463 | 1.00000 | 0.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 663.247 | 1242.247 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.88859 |
| 6 | 0.000 | 0.000 | 0.000 | 94.673 | 579.000 | 0.000 | 673.673 | 0.00000 | 0.00000 | 0.00000 | 0.51064 | 1.00000 | 0.00000 |
| 7 | 0.000 | 250.600 | 0.000 | 95.048 | 579.000 | 0.000 | 924.648 | 0.00000 | 1.00000 | 0.00000 | 0.51267 | 1.00000 | 0.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 502.067 | 1266.467 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.67265 |
| 9 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1576.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 10 | 267.554 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1031.954 | 0.79018 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 11 | 146.446 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 910.846 | 0.43250 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 12 | 73.885 | 250.600 | 174.902 | 185.400 | 579.000 | 746.400 | 2010.187 | 0.21821 | 1.00000 | 0.65262 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s2_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
