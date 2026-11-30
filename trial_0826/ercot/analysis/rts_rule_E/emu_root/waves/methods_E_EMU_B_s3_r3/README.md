# methods_E_EMU_B_s3_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 3,
acq qnehvi seed 20261309; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:33:36+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 172.693 | 82.529 | 189.638 | 134.844 | 397.991 | 746.400 | 1724.096 | 0.51002 | 0.32932 | 0.70761 | 0.72731 | 0.68738 | 1.00000 |
| 2 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 268.000 | 185.400 | 579.000 | 746.400 | 1778.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 204.029 | 672.262 | 1061.691 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.35238 | 0.90067 |
| 5 | 0.000 | 130.803 | 189.330 | 163.087 | 131.021 | 746.400 | 1360.641 | 0.00000 | 0.52196 | 0.70646 | 0.87965 | 0.22629 | 1.00000 |
| 6 | 338.600 | 250.600 | 200.125 | 0.000 | 579.000 | 746.400 | 2114.725 | 1.00000 | 1.00000 | 0.74674 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 186.698 | 0.000 | 177.929 | 185.400 | 579.000 | 746.400 | 1875.427 | 0.55138 | 0.00000 | 0.66391 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 162.979 | 185.400 | 579.000 | 746.400 | 2012.379 | 1.00000 | 0.00000 | 0.60813 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s3_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
