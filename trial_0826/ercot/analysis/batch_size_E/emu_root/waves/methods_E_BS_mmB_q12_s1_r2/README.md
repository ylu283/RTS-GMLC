# methods_E_BS_mmB_q12_s1_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 2,
acq qnehvi seed 20261108; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:42+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 135.110 | 250.600 | 221.487 | 185.400 | 579.000 | 746.400 | 2117.997 | 0.39903 | 1.00000 | 0.82644 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 18.817 | 250.600 | 222.289 | 185.400 | 579.000 | 746.400 | 2002.505 | 0.05557 | 1.00000 | 0.82944 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 4 | 338.600 | 250.600 | 123.183 | 185.400 | 579.000 | 746.400 | 2223.183 | 1.00000 | 1.00000 | 0.45964 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 6 | 0.000 | 250.600 | 112.945 | 185.400 | 579.000 | 746.400 | 1874.345 | 0.00000 | 1.00000 | 0.42143 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 209.002 | 185.400 | 579.000 | 746.400 | 1970.402 | 0.00000 | 1.00000 | 0.77986 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 0.000 | 16.532 | 579.000 | 746.400 | 1592.532 | 0.00000 | 1.00000 | 0.00000 | 0.08917 | 1.00000 | 1.00000 |
| 11 | 62.937 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 892.537 | 0.18587 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 12 | 45.884 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1060.884 | 0.13551 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s1_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
