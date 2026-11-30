# methods_E_BS_mmB_q8_s4_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 5,
acq qnehvi seed 20261411; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:04:37+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 129.748 | 185.400 | 579.000 | 746.400 | 2229.748 | 1.00000 | 1.00000 | 0.48414 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 90.996 | 185.400 | 579.000 | 746.400 | 2190.996 | 1.00000 | 1.00000 | 0.33954 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1576.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 190.707 | 0.000 | 185.400 | 579.000 | 746.400 | 2040.107 | 1.00000 | 0.76100 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 147.796 | 0.000 | 185.400 | 579.000 | 746.400 | 1658.596 | 0.00000 | 0.58977 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 20.508 | 185.400 | 579.000 | 0.000 | 1035.508 | 0.00000 | 1.00000 | 0.07652 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 42.970 | 250.600 | 225.874 | 185.400 | 579.000 | 746.400 | 2030.243 | 0.12690 | 1.00000 | 0.84281 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 250.600 | 33.994 | 185.400 | 579.000 | 746.400 | 2133.994 | 1.00000 | 1.00000 | 0.12684 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s4_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
