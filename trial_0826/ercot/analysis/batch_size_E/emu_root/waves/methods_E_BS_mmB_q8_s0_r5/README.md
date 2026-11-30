# methods_E_BS_mmB_q8_s0_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 5,
acq qnehvi seed 20261011; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:17+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 47.058 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 811.458 | 0.13898 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 0.000 | 90.439 | 0.000 | 185.400 | 579.000 | 746.400 | 1601.239 | 0.00000 | 0.36089 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 250.577 | 56.209 | 185.400 | 579.000 | 746.400 | 2156.185 | 1.00000 | 0.99991 | 0.20973 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 121.868 | 886.268 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.16327 |
| 5 | 33.981 | 250.600 | 219.467 | 185.400 | 579.000 | 746.400 | 2014.848 | 0.10036 | 1.00000 | 0.81891 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 41.537 | 746.400 | 973.337 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.07174 | 1.00000 |
| 7 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 8 | 106.960 | 250.600 | 193.881 | 185.400 | 579.000 | 746.400 | 2062.241 | 0.31589 | 1.00000 | 0.72343 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s0_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
