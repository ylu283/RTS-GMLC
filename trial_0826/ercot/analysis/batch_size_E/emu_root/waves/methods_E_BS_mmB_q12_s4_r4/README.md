# methods_E_BS_mmB_q12_s4_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 4,
acq qnehvi seed 20261410; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:03:06+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 206.120 | 0.000 | 185.400 | 579.000 | 746.400 | 2055.520 | 1.00000 | 0.82250 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 127.377 | 185.400 | 579.000 | 746.400 | 2227.377 | 1.00000 | 1.00000 | 0.47529 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 67.035 | 579.000 | 0.000 | 646.035 | 0.00000 | 0.00000 | 0.00000 | 0.36157 | 1.00000 | 0.00000 |
| 5 | 217.960 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1232.960 | 0.64371 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 244.445 | 180.600 | 162.606 | 171.718 | 578.596 | 642.306 | 1980.270 | 0.72193 | 0.72067 | 0.60674 | 0.92620 | 0.99930 | 0.86054 |
| 7 | 338.600 | 250.600 | 68.439 | 185.400 | 579.000 | 746.400 | 2168.439 | 1.00000 | 1.00000 | 0.25537 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 265.987 | 107.945 | 198.924 | 176.477 | 558.244 | 704.520 | 2012.097 | 0.78555 | 0.43075 | 0.74225 | 0.95187 | 0.96415 | 0.94389 |
| 9 | 164.964 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 929.364 | 0.48719 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 10 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 515.348 | 1279.748 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.69044 |
| 11 | 0.000 | 0.000 | 0.000 | 116.351 | 579.000 | 0.000 | 695.351 | 0.00000 | 0.00000 | 0.00000 | 0.62757 | 1.00000 | 0.00000 |
| 12 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1353.600 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s4_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
