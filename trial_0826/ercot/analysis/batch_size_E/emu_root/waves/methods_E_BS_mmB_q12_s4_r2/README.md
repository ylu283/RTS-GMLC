# methods_E_BS_mmB_q12_s4_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 2,
acq qnehvi seed 20261408; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:30+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 21.151 | 0.000 | 746.400 | 767.551 | 0.00000 | 0.00000 | 0.00000 | 0.11408 | 0.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 3 | 30.910 | 250.600 | 198.254 | 185.400 | 579.000 | 746.400 | 1990.564 | 0.09129 | 1.00000 | 0.73976 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 148.129 | 0.000 | 185.400 | 579.000 | 0.000 | 912.529 | 0.00000 | 0.59110 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 5 | 0.000 | 99.901 | 0.000 | 185.400 | 579.000 | 746.400 | 1610.701 | 0.00000 | 0.39865 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 255.198 | 1019.598 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.34190 |
| 7 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 665.561 | 1244.561 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.89169 |
| 8 | 51.783 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 816.183 | 0.15293 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 9 | 0.000 | 250.600 | 36.180 | 185.400 | 579.000 | 0.000 | 1051.180 | 0.00000 | 1.00000 | 0.13500 | 1.00000 | 1.00000 | 0.00000 |
| 10 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 11 | 118.556 | 250.600 | 206.374 | 185.400 | 579.000 | 746.400 | 2086.331 | 0.35014 | 1.00000 | 0.77005 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s4_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
