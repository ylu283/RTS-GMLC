# methods_E_EMU_Balt_s2_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 1,
acq qnehvi seed 20261207; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:28:23+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 228.292 | 0.000 | 155.805 | 0.000 | 746.400 | 1130.497 | 0.00000 | 0.91098 | 0.00000 | 0.84037 | 0.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 498.371 | 746.400 | 1430.171 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.86074 | 1.00000 |
| 3 | 19.464 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 783.864 | 0.05748 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 235.237 | 40.804 | 54.107 | 180.829 | 579.000 | 746.400 | 1836.377 | 0.69474 | 0.16283 | 0.20189 | 0.97534 | 1.00000 | 1.00000 |
| 5 | 221.111 | 112.852 | 47.416 | 143.685 | 358.283 | 746.400 | 1629.747 | 0.65302 | 0.45033 | 0.17693 | 0.77500 | 0.61880 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 326.903 | 129.430 | 86.914 | 132.853 | 579.000 | 746.400 | 2001.499 | 0.96545 | 0.51648 | 0.32430 | 0.71658 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 245.985 | 746.400 | 1177.785 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.42484 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s2_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
