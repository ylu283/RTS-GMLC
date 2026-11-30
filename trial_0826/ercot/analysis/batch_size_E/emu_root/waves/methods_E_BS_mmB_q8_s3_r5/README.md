# methods_E_BS_mmB_q8_s3_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 5,
acq qnehvi seed 20261311; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:03:20+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 62.921 | 185.400 | 579.000 | 746.400 | 2162.921 | 1.00000 | 1.00000 | 0.23478 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 117.813 | 185.400 | 0.000 | 746.400 | 1049.613 | 0.00000 | 0.00000 | 0.43960 | 1.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 0.000 | 114.817 | 746.400 | 861.217 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.19830 | 1.00000 |
| 5 | 119.850 | 215.425 | 105.529 | 157.014 | 575.789 | 735.725 | 1909.333 | 0.35396 | 0.85964 | 0.39376 | 0.84689 | 0.99445 | 0.98570 |
| 6 | 338.600 | 250.600 | 90.559 | 185.400 | 579.000 | 746.400 | 2190.559 | 1.00000 | 1.00000 | 0.33791 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 84.791 | 227.564 | 209.850 | 163.004 | 574.465 | 663.262 | 1922.936 | 0.25042 | 0.90808 | 0.78302 | 0.87920 | 0.99217 | 0.88861 |
| 8 | 338.600 | 250.600 | 135.565 | 185.400 | 579.000 | 746.400 | 2235.565 | 1.00000 | 1.00000 | 0.50584 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s3_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
