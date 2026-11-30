# methods_E_BS_mmB_q12_s2_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 4,
acq qnehvi seed 20261210; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:00:38+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1353.600 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 253.899 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1018.299 | 0.74985 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 338.600 | 145.344 | 76.029 | 185.400 | 579.000 | 746.400 | 2070.772 | 1.00000 | 0.57998 | 0.28369 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 142.461 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 906.860 | 0.42073 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 5 | 338.600 | 250.600 | 93.794 | 185.400 | 579.000 | 746.400 | 2193.794 | 1.00000 | 1.00000 | 0.34998 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 17.876 | 0.000 | 185.400 | 579.000 | 0.000 | 1120.876 | 1.00000 | 0.07133 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 338.600 | 160.096 | 86.565 | 185.400 | 579.000 | 746.400 | 2096.062 | 1.00000 | 0.63885 | 0.32301 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 127.780 | 892.179 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.17119 |
| 9 | 0.000 | 250.600 | 233.959 | 185.400 | 579.000 | 746.400 | 1995.359 | 0.00000 | 1.00000 | 0.87298 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 0.000 | 0.000 | 185.400 | 297.472 | 746.400 | 1229.272 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.51377 | 1.00000 |
| 11 | 338.600 | 250.600 | 20.376 | 185.400 | 579.000 | 746.400 | 2120.376 | 1.00000 | 1.00000 | 0.07603 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 250.600 | 115.881 | 185.400 | 579.000 | 746.400 | 2215.881 | 1.00000 | 1.00000 | 0.43239 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s2_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
