# methods_E_qnehviB_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T07:34:46+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 0.000 | 46.761 | 746.400 | 1131.761 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.08076 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 185.400 | 168.971 | 746.400 | 1439.371 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.29183 | 1.00000 |
| 3 | 338.600 | 0.000 | 166.993 | 185.400 | 579.000 | 746.400 | 2016.393 | 1.00000 | 0.00000 | 0.62311 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 45.709 | 185.400 | 579.000 | 746.400 | 1895.109 | 1.00000 | 0.00000 | 0.17055 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1593.400 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1103.000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 238.957 | 51.727 | 161.740 | 103.004 | 478.930 | 746.400 | 1780.758 | 0.70572 | 0.20641 | 0.60351 | 0.55558 | 0.82717 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 0.000 | 182.861 | 746.400 | 1267.861 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.31582 | 1.00000 |
| 9 | 171.913 | 0.000 | 128.596 | 0.000 | 579.000 | 746.400 | 1625.909 | 0.50772 | 0.00000 | 0.47984 | 0.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 250.600 | 268.000 | 0.000 | 0.000 | 746.400 | 1265.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 0.000 | 185.400 | 346.205 | 746.400 | 1616.605 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.59794 | 1.00000 |
| 12 | 338.600 | 0.000 | 116.458 | 0.000 | 327.549 | 746.400 | 1529.007 | 1.00000 | 0.00000 | 0.43455 | 0.00000 | 0.56572 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
