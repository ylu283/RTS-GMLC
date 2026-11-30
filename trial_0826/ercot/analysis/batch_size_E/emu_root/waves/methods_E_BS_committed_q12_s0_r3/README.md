# methods_E_BS_committed_q12_s0_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 3,
acq qnehvi seed 20261009; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:57:50+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 117.437 | 144.670 | 579.000 | 746.400 | 2176.707 | 1.00000 | 1.00000 | 0.43820 | 0.78031 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 100.870 | 250.600 | 205.308 | 185.400 | 579.000 | 746.400 | 2067.579 | 0.29790 | 1.00000 | 0.76608 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 37.169 | 113.117 | 185.400 | 579.000 | 746.400 | 1999.686 | 1.00000 | 0.14832 | 0.42208 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 53.065 | 250.600 | 208.396 | 185.400 | 579.000 | 746.400 | 2022.862 | 0.15672 | 1.00000 | 0.77760 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 68.714 | 250.600 | 206.030 | 185.400 | 579.000 | 746.400 | 2036.144 | 0.20294 | 1.00000 | 0.76877 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 1.729 | 250.600 | 205.627 | 185.400 | 579.000 | 746.400 | 1968.756 | 0.00511 | 1.00000 | 0.76727 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 11 | 138.295 | 250.600 | 203.692 | 184.076 | 579.000 | 746.400 | 2102.063 | 0.40843 | 1.00000 | 0.76004 | 0.99286 | 1.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s0_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
