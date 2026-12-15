# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T07:37:41+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 |
| 2 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 65.955 | 185.400 | 579.000 | 746.400 | 1576.755 | 0.00000 | 0.00000 | 0.24610 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 151.592 | 185.400 | 579.000 | 746.400 | 1912.992 | 0.00000 | 1.00000 | 0.56564 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 22.328 | 185.400 | 579.000 | 746.400 | 1783.728 | 0.00000 | 1.00000 | 0.08331 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1015.000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 67.229 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2096.629 | 0.19855 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 10 | 338.600 | 0.000 | 0.000 | 185.400 | 3.099 | 746.400 | 1273.499 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00535 | 1.00000 |
| 11 | 338.600 | 250.600 | 147.891 | 0.000 | 579.000 | 746.400 | 2062.491 | 1.00000 | 1.00000 | 0.55183 | 0.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 250.600 | 198.582 | 185.400 | 579.000 | 746.400 | 1959.982 | 0.00000 | 1.00000 | 0.74098 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
