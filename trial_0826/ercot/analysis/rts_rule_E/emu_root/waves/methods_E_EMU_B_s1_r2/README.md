# methods_E_EMU_B_s1_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 2,
acq qnehvi seed 20261108; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:28:48+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 136.800 | 185.400 | 93.433 | 746.400 | 1162.033 | 0.00000 | 0.00000 | 0.51045 | 1.00000 | 0.16137 | 1.00000 |
| 2 | 338.600 | 0.000 | 130.418 | 149.286 | 579.000 | 746.400 | 1943.704 | 1.00000 | 0.00000 | 0.48663 | 0.80521 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 9.020 | 654.473 | 848.893 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.01558 | 0.87684 |
| 4 | 0.000 | 86.531 | 208.176 | 133.768 | 155.673 | 746.400 | 1330.549 | 0.00000 | 0.34530 | 0.77678 | 0.72151 | 0.26887 | 1.00000 |
| 5 | 338.600 | 72.997 | 115.515 | 124.751 | 446.829 | 746.400 | 1845.093 | 1.00000 | 0.29129 | 0.43103 | 0.67288 | 0.77173 | 1.00000 |
| 6 | 0.000 | 0.000 | 199.591 | 161.772 | 579.000 | 746.400 | 1686.763 | 0.00000 | 0.00000 | 0.74474 | 0.87255 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.609 | 268.000 | 102.008 | 579.000 | 746.400 | 2034.617 | 1.00000 | 0.00243 | 1.00000 | 0.55020 | 1.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 268.000 | 3.097 | 579.000 | 746.400 | 1847.097 | 0.00000 | 1.00000 | 1.00000 | 0.01670 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s1_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
