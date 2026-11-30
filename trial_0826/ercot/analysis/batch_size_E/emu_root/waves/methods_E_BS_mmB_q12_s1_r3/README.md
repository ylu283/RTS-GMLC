# methods_E_BS_mmB_q12_s1_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 3,
acq qnehvi seed 20261109; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:00+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 185.400 | 268.371 | 746.400 | 1200.171 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.46351 | 1.00000 |
| 2 | 100.941 | 250.600 | 224.862 | 185.400 | 579.000 | 746.400 | 2087.202 | 0.29811 | 1.00000 | 0.83904 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 139.302 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 903.702 | 0.41140 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 0.000 | 250.600 | 0.000 | 185.400 | 31.724 | 746.400 | 1214.124 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.05479 | 1.00000 |
| 5 | 176.328 | 250.600 | 206.103 | 185.400 | 579.000 | 746.400 | 2143.832 | 0.52076 | 1.00000 | 0.76904 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 338.600 | 101.043 | 156.243 | 185.400 | 579.000 | 746.400 | 2106.686 | 1.00000 | 0.40320 | 0.58300 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 250.600 | 52.011 | 185.400 | 579.000 | 746.400 | 2152.011 | 1.00000 | 1.00000 | 0.19407 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 72.757 | 77.674 | 185.400 | 579.000 | 746.400 | 1999.831 | 1.00000 | 0.29033 | 0.28983 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 16.575 | 1119.575 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.02221 |
| 11 | 0.000 | 250.600 | 135.088 | 185.400 | 579.000 | 746.400 | 1896.488 | 0.00000 | 1.00000 | 0.50406 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 36.512 | 250.600 | 241.580 | 185.400 | 579.000 | 746.400 | 2039.492 | 0.10783 | 1.00000 | 0.90142 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s1_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
