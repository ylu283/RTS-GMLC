# methods_E_BS_committed_q12_s2_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 4,
acq qnehvi seed 20261210; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:00:36+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.174 | 250.600 | 180.458 | 185.400 | 579.000 | 746.400 | 1957.032 | 0.04481 | 1.00000 | 0.67335 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 54.780 | 250.600 | 181.498 | 185.400 | 579.000 | 746.400 | 1997.678 | 0.16178 | 1.00000 | 0.67723 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 223.625 | 250.600 | 204.333 | 174.623 | 579.000 | 746.400 | 2178.581 | 0.66044 | 1.00000 | 0.76244 | 0.94187 | 1.00000 | 1.00000 |
| 4 | 178.412 | 247.801 | 254.148 | 177.129 | 538.406 | 730.761 | 2126.657 | 0.52691 | 0.98883 | 0.94831 | 0.95539 | 0.92989 | 0.97905 |
| 5 | 84.262 | 250.600 | 182.598 | 185.400 | 579.000 | 746.400 | 2028.260 | 0.24885 | 1.00000 | 0.68134 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 141.938 | 146.233 | 185.400 | 579.000 | 724.147 | 2115.318 | 1.00000 | 0.56639 | 0.54564 | 1.00000 | 1.00000 | 0.97019 |
| 7 | 112.575 | 250.600 | 185.282 | 185.400 | 579.000 | 746.400 | 2059.257 | 0.33247 | 1.00000 | 0.69135 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 142.415 | 250.600 | 189.133 | 185.400 | 579.000 | 746.400 | 2092.948 | 0.42060 | 1.00000 | 0.70572 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 24.316 | 1127.315 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.03258 |
| 10 | 28.611 | 250.600 | 180.539 | 185.400 | 579.000 | 746.400 | 1970.550 | 0.08450 | 1.00000 | 0.67365 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 336.107 | 99.870 | 233.973 | 139.395 | 553.065 | 710.680 | 2073.090 | 0.99264 | 0.39852 | 0.87303 | 0.75186 | 0.95521 | 0.95214 |
| 12 | 0.000 | 250.600 | 137.666 | 185.400 | 579.000 | 746.400 | 1899.066 | 0.00000 | 1.00000 | 0.51368 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s2_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
