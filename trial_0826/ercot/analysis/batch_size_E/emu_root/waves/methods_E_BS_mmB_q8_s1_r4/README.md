# methods_E_BS_mmB_q8_s1_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 4,
acq qnehvi seed 20261110; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:37+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 106.019 | 185.400 | 0.000 | 746.400 | 1037.819 | 0.00000 | 0.00000 | 0.39559 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 0.000 | 93.512 | 0.000 | 185.400 | 579.000 | 746.400 | 1604.311 | 0.00000 | 0.37315 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 156.030 | 0.000 | 185.400 | 579.000 | 0.000 | 920.430 | 0.00000 | 0.62262 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 338.600 | 250.600 | 93.948 | 185.400 | 579.000 | 746.400 | 2193.948 | 1.00000 | 1.00000 | 0.35055 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 16.283 | 1119.283 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.02182 |
| 6 | 161.009 | 250.600 | 161.630 | 185.400 | 579.000 | 746.400 | 2084.039 | 0.47551 | 1.00000 | 0.60310 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 17.118 | 9.559 | 1.839 | 140.801 | 511.066 | 544.601 | 1224.983 | 0.05055 | 0.03814 | 0.00686 | 0.75944 | 0.88267 | 0.72964 |
| 8 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s1_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
