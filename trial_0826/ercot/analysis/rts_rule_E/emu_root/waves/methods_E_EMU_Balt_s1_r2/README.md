# methods_E_EMU_Balt_s1_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 2,
acq qnehvi seed 20261108; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:26:55+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 27.177 | 0.000 | 746.400 | 1024.177 | 0.00000 | 1.00000 | 0.00000 | 0.14659 | 0.00000 | 1.00000 |
| 2 | 93.731 | 18.679 | 152.189 | 151.168 | 429.631 | 746.400 | 1591.798 | 0.27682 | 0.07454 | 0.56787 | 0.81536 | 0.74202 | 1.00000 |
| 3 | 0.000 | 0.000 | 73.344 | 161.659 | 385.331 | 746.400 | 1366.733 | 0.00000 | 0.00000 | 0.27367 | 0.87195 | 0.66551 | 1.00000 |
| 4 | 230.963 | 146.394 | 115.735 | 110.396 | 377.912 | 746.400 | 1727.800 | 0.68211 | 0.58417 | 0.43185 | 0.59545 | 0.65270 | 1.00000 |
| 5 | 0.000 | 250.600 | 0.000 | 109.125 | 93.871 | 746.400 | 1199.996 | 0.00000 | 1.00000 | 0.00000 | 0.58859 | 0.16213 | 1.00000 |
| 6 | 0.000 | 250.600 | 200.808 | 174.528 | 579.000 | 746.400 | 1951.336 | 0.00000 | 1.00000 | 0.74928 | 0.94136 | 1.00000 | 1.00000 |
| 7 | 70.125 | 0.000 | 89.488 | 154.184 | 426.138 | 746.400 | 1486.335 | 0.20710 | 0.00000 | 0.33391 | 0.83163 | 0.73599 | 1.00000 |
| 8 | 250.738 | 192.737 | 0.998 | 74.889 | 340.067 | 746.400 | 1605.830 | 0.74052 | 0.76910 | 0.00372 | 0.40393 | 0.58734 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s1_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
