# methods_E_BS_mmB_q8_s1_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 6,
acq qnehvi seed 20261112; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:00:22+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 151.241 | 227.968 | 150.793 | 179.993 | 548.451 | 737.100 | 1995.546 | 0.44667 | 0.90969 | 0.56266 | 0.97084 | 0.94724 | 0.98754 |
| 2 | 338.600 | 0.000 | 222.785 | 185.400 | 579.000 | 746.400 | 2072.185 | 1.00000 | 0.00000 | 0.83129 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 202.880 | 4.231 | 181.061 | 134.520 | 538.587 | 202.979 | 1264.258 | 0.59917 | 0.01688 | 0.67560 | 0.72557 | 0.93020 | 0.27194 |
| 4 | 27.296 | 250.600 | 227.368 | 185.400 | 579.000 | 746.400 | 2016.064 | 0.08061 | 1.00000 | 0.84839 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 338.600 | 250.600 | 76.578 | 185.400 | 579.000 | 746.400 | 2176.578 | 1.00000 | 1.00000 | 0.28574 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 113.745 | 185.400 | 579.000 | 746.400 | 1875.145 | 0.00000 | 1.00000 | 0.42442 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 184.617 | 185.400 | 579.000 | 746.400 | 2034.017 | 1.00000 | 0.00000 | 0.68887 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s1_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
