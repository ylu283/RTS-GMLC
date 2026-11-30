# methods_E_BS_committed_q12_s2_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 2,
acq qnehvi seed 20261208; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:54+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26.984 | 250.600 | 207.493 | 185.400 | 579.000 | 746.400 | 1995.876 | 0.07969 | 1.00000 | 0.77423 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 151.704 | 250.600 | 200.104 | 185.400 | 579.000 | 746.400 | 2113.209 | 0.44803 | 1.00000 | 0.74666 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 101.056 | 0.000 | 185.400 | 579.000 | 746.400 | 1611.856 | 0.00000 | 0.40326 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 125.375 | 0.000 | 185.400 | 579.000 | 0.000 | 1228.375 | 1.00000 | 0.50030 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 5 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 116.759 | 250.600 | 202.083 | 185.400 | 579.000 | 746.400 | 2080.242 | 0.34483 | 1.00000 | 0.75404 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 193.317 | 250.600 | 195.682 | 180.356 | 579.000 | 746.400 | 2145.355 | 0.57093 | 1.00000 | 0.73016 | 0.97279 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 35.769 | 185.400 | 579.000 | 746.400 | 1797.169 | 0.00000 | 1.00000 | 0.13347 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 115.176 | 185.400 | 579.000 | 746.400 | 1876.576 | 0.00000 | 1.00000 | 0.42976 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 45.367 | 118.895 | 185.400 | 579.000 | 746.400 | 2013.663 | 1.00000 | 0.18104 | 0.44364 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s2_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
