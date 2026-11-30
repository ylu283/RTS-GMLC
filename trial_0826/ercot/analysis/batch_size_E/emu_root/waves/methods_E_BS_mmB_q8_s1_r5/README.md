# methods_E_BS_mmB_q8_s1_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 5,
acq qnehvi seed 20261111; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:57+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 0.000 | 94.969 | 579.000 | 746.400 | 2009.569 | 1.00000 | 1.00000 | 0.00000 | 0.51224 | 1.00000 | 1.00000 |
| 2 | 338.600 | 130.566 | 102.533 | 185.400 | 579.000 | 746.400 | 2082.499 | 1.00000 | 0.52101 | 0.38259 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 209.269 | 185.400 | 579.000 | 746.400 | 1970.669 | 0.00000 | 1.00000 | 0.78085 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 34.979 | 185.400 | 579.000 | 746.400 | 1796.379 | 0.00000 | 1.00000 | 0.13052 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 154.914 | 238.830 | 134.275 | 183.097 | 552.940 | 686.767 | 1950.823 | 0.45751 | 0.95303 | 0.50103 | 0.98758 | 0.95499 | 0.92011 |
| 6 | 338.600 | 250.600 | 110.900 | 185.400 | 579.000 | 746.400 | 2210.900 | 1.00000 | 1.00000 | 0.41381 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 49.936 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 814.336 | 0.14748 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 45.235 | 250.600 | 220.548 | 185.400 | 579.000 | 746.400 | 2027.182 | 0.13359 | 1.00000 | 0.82294 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s1_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
