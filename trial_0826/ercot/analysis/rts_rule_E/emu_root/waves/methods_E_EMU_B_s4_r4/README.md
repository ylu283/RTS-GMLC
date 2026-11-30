# methods_E_EMU_B_s4_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 4,
acq qnehvi seed 20261410; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:36:22+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 84.895 | 68.443 | 208.766 | 163.740 | 231.064 | 746.400 | 1503.308 | 0.25072 | 0.27311 | 0.77898 | 0.88317 | 0.39907 | 1.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 83.724 | 0.000 | 492.927 | 827.251 | 0.00000 | 1.00000 | 0.00000 | 0.45159 | 0.00000 | 0.66041 |
| 3 | 0.000 | 73.669 | 204.818 | 164.266 | 156.830 | 746.400 | 1345.983 | 0.00000 | 0.29397 | 0.76425 | 0.88601 | 0.27086 | 1.00000 |
| 4 | 247.203 | 76.765 | 147.148 | 164.148 | 485.833 | 694.710 | 1815.808 | 0.73007 | 0.30633 | 0.54906 | 0.88537 | 0.83909 | 0.93075 |
| 5 | 338.600 | 77.728 | 268.000 | 0.000 | 579.000 | 746.400 | 2009.728 | 1.00000 | 0.31017 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 6 | 171.611 | 0.000 | 98.346 | 185.400 | 579.000 | 695.283 | 1729.640 | 0.50682 | 0.00000 | 0.36696 | 1.00000 | 1.00000 | 0.93152 |
| 7 | 338.600 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1932.000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 64.977 | 198.399 | 144.804 | 44.086 | 746.400 | 1198.666 | 0.00000 | 0.25929 | 0.74030 | 0.78104 | 0.07614 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s4_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
