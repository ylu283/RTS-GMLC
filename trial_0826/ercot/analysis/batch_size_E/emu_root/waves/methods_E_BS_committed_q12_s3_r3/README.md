# methods_E_BS_committed_q12_s3_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 3,
acq qnehvi seed 20261309; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:29+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 114.459 | 250.600 | 212.255 | 185.400 | 579.000 | 746.400 | 2088.114 | 0.33804 | 1.00000 | 0.79200 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 49.025 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 813.425 | 0.14479 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 162.776 | 250.600 | 222.643 | 185.400 | 579.000 | 746.400 | 2146.819 | 0.48073 | 1.00000 | 0.83076 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 18.930 | 250.600 | 200.638 | 185.400 | 579.000 | 746.400 | 1980.968 | 0.05591 | 1.00000 | 0.74865 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 78.005 | 179.252 | 185.400 | 579.000 | 705.034 | 2065.291 | 1.00000 | 0.31127 | 0.66885 | 1.00000 | 1.00000 | 0.94458 |
| 7 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 708.705 | 1473.105 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.94950 |
| 9 | 194.364 | 250.600 | 230.150 | 182.837 | 579.000 | 746.400 | 2183.351 | 0.57402 | 1.00000 | 0.85877 | 0.98618 | 1.00000 | 1.00000 |
| 10 | 294.647 | 222.002 | 112.374 | 104.614 | 571.468 | 698.238 | 2003.343 | 0.87019 | 0.88588 | 0.41930 | 0.56426 | 0.98699 | 0.93547 |
| 11 | 0.000 | 87.220 | 0.000 | 185.400 | 579.000 | 746.400 | 1598.020 | 0.00000 | 0.34805 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 99.486 | 250.600 | 209.561 | 185.400 | 579.000 | 746.400 | 2070.447 | 0.29382 | 1.00000 | 0.78195 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s3_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
