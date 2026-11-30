# methods_E_BS_committed_q12_s1_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 3,
acq qnehvi seed 20261109; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:02+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 194.274 | 250.600 | 209.250 | 185.400 | 579.000 | 746.400 | 2164.924 | 0.57376 | 1.00000 | 0.78078 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 105.771 | 250.600 | 199.256 | 185.400 | 579.000 | 746.400 | 2066.426 | 0.31238 | 1.00000 | 0.74349 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 169.315 | 129.584 | 185.400 | 579.000 | 746.400 | 2148.299 | 1.00000 | 0.67564 | 0.48352 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 250.600 | 140.122 | 150.929 | 579.000 | 746.400 | 2205.651 | 1.00000 | 1.00000 | 0.52284 | 0.81407 | 1.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 116.124 | 185.400 | 579.000 | 746.400 | 1877.524 | 0.00000 | 1.00000 | 0.43330 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 54.561 | 0.000 | 746.400 | 1139.561 | 1.00000 | 0.00000 | 0.00000 | 0.29429 | 0.00000 | 1.00000 |
| 9 | 338.600 | 49.296 | 173.144 | 185.400 | 579.000 | 746.400 | 2071.840 | 1.00000 | 0.19671 | 0.64606 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 486.622 | 1251.022 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.65196 |
| 11 | 75.281 | 250.600 | 196.759 | 185.400 | 579.000 | 746.400 | 2033.440 | 0.22233 | 1.00000 | 0.73417 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s1_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
