# methods_E_BS_mmB_q12_s4_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 3,
acq qnehvi seed 20261409; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:47+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 100.222 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 864.622 | 0.29599 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 338.600 | 250.600 | 4.809 | 185.400 | 579.000 | 746.400 | 2104.809 | 1.00000 | 1.00000 | 0.01794 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 288.849 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1053.249 | 0.85307 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 0.000 | 58.530 | 0.000 | 185.400 | 579.000 | 746.400 | 1569.330 | 0.00000 | 0.23356 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 719.526 | 1483.926 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.96400 |
| 6 | 0.000 | 250.600 | 207.374 | 185.400 | 579.000 | 746.400 | 1968.774 | 0.00000 | 1.00000 | 0.77378 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 115.340 | 185.400 | 579.000 | 746.400 | 1876.740 | 0.00000 | 1.00000 | 0.43037 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 180.891 | 250.600 | 221.782 | 185.400 | 579.000 | 746.400 | 2164.073 | 0.53423 | 1.00000 | 0.82754 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 31.590 | 0.000 | 0.000 | 746.400 | 1028.590 | 0.00000 | 1.00000 | 0.11787 | 0.00000 | 0.00000 | 1.00000 |
| 12 | 0.000 | 150.177 | 0.000 | 185.400 | 579.000 | 746.400 | 1660.977 | 0.00000 | 0.59927 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s4_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
