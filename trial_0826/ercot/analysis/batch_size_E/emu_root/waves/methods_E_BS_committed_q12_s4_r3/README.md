# methods_E_BS_committed_q12_s4_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 3,
acq qnehvi seed 20261409; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:40+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 24.698 | 579.000 | 746.400 | 1600.698 | 0.00000 | 1.00000 | 0.00000 | 0.13322 | 1.00000 | 1.00000 |
| 2 | 193.754 | 250.600 | 201.793 | 183.466 | 579.000 | 746.400 | 2155.013 | 0.57222 | 1.00000 | 0.75296 | 0.98957 | 1.00000 | 1.00000 |
| 3 | 115.499 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 861.899 | 0.34111 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 94.346 | 0.000 | 185.400 | 579.000 | 746.400 | 1605.146 | 0.00000 | 0.37648 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 162.553 | 0.000 | 185.400 | 579.000 | 0.000 | 926.953 | 0.00000 | 0.64866 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 338.600 | 115.793 | 131.665 | 185.400 | 579.000 | 746.400 | 2096.858 | 1.00000 | 0.46206 | 0.49129 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 140.153 | 250.600 | 203.162 | 185.400 | 579.000 | 746.400 | 2104.715 | 0.41392 | 1.00000 | 0.75807 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 0.000 | 829.600 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 10 | 338.600 | 69.686 | 110.134 | 185.400 | 579.000 | 746.400 | 2029.220 | 1.00000 | 0.27808 | 0.41095 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 88.084 | 185.400 | 579.000 | 746.400 | 1937.484 | 1.00000 | 0.00000 | 0.32867 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 175.205 | 250.600 | 204.587 | 185.400 | 579.000 | 746.400 | 2141.192 | 0.51744 | 1.00000 | 0.76339 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s4_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
