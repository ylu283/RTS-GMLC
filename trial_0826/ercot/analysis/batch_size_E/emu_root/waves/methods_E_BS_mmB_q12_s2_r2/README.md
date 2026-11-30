# methods_E_BS_mmB_q12_s2_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 2,
acq qnehvi seed 20261208; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:55+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 124.626 | 0.000 | 185.400 | 579.000 | 0.000 | 889.026 | 0.00000 | 0.49731 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 22.750 | 250.600 | 210.251 | 185.400 | 579.000 | 746.400 | 1994.400 | 0.06719 | 1.00000 | 0.78452 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 148.745 | 250.600 | 195.680 | 185.400 | 579.000 | 746.400 | 2105.825 | 0.43929 | 1.00000 | 0.73015 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 88.759 | 185.400 | 0.000 | 746.400 | 1020.559 | 0.00000 | 0.00000 | 0.33119 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 95.539 | 0.000 | 185.400 | 579.000 | 746.400 | 1606.339 | 0.00000 | 0.38124 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 60.390 | 0.000 | 746.400 | 1145.390 | 1.00000 | 0.00000 | 0.00000 | 0.32573 | 0.00000 | 1.00000 |
| 10 | 338.600 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 1335.600 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 204.533 | 185.400 | 579.000 | 746.400 | 1965.933 | 0.00000 | 1.00000 | 0.76318 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 59.904 | 185.400 | 579.000 | 746.400 | 1821.304 | 0.00000 | 1.00000 | 0.22352 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s2_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
