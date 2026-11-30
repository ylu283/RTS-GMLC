# methods_E_EMU_Balt_s3_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 3,
acq qnehvi seed 20261309; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:31:05+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 85.950 | 199.345 | 185.400 | 0.000 | 746.400 | 1217.095 | 0.00000 | 0.34298 | 0.74383 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 156.288 | 105.030 | 132.982 | 118.751 | 579.000 | 746.400 | 1838.450 | 0.46157 | 0.41911 | 0.49620 | 0.64051 | 1.00000 | 1.00000 |
| 3 | 63.970 | 94.624 | 187.456 | 163.034 | 125.684 | 746.400 | 1381.168 | 0.18892 | 0.37759 | 0.69946 | 0.87936 | 0.21707 | 1.00000 |
| 4 | 259.905 | 135.692 | 163.101 | 116.039 | 579.000 | 746.400 | 2000.137 | 0.76759 | 0.54147 | 0.60859 | 0.62588 | 1.00000 | 1.00000 |
| 5 | 0.000 | 96.808 | 147.971 | 127.173 | 579.000 | 746.400 | 1697.352 | 0.00000 | 0.38631 | 0.55213 | 0.68594 | 1.00000 | 1.00000 |
| 6 | 95.373 | 94.611 | 172.373 | 146.154 | 276.137 | 746.400 | 1531.049 | 0.28167 | 0.37754 | 0.64318 | 0.78832 | 0.47692 | 1.00000 |
| 7 | 23.662 | 250.600 | 212.786 | 174.753 | 579.000 | 746.400 | 1987.201 | 0.06988 | 1.00000 | 0.79398 | 0.94258 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 247.720 | 185.400 | 0.000 | 746.400 | 1179.520 | 0.00000 | 0.00000 | 0.92433 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s3_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
