# methods_E_EMU_Balt_s2_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 2,
acq qnehvi seed 20261208; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:28:46+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 107.726 | 5.885 | 146.484 | 168.176 | 448.902 | 746.400 | 1623.574 | 0.31815 | 0.02349 | 0.54658 | 0.90710 | 0.77531 | 1.00000 |
| 2 | 0.000 | 0.000 | 89.682 | 185.400 | 579.000 | 746.400 | 1600.482 | 0.00000 | 0.00000 | 0.33464 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 5.898 | 0.000 | 746.400 | 1002.898 | 0.00000 | 1.00000 | 0.00000 | 0.03181 | 0.00000 | 1.00000 |
| 4 | 164.241 | 71.635 | 165.078 | 151.689 | 424.114 | 746.400 | 1723.157 | 0.48506 | 0.28585 | 0.61596 | 0.81817 | 0.73249 | 1.00000 |
| 5 | 0.000 | 250.600 | 173.565 | 185.400 | 579.000 | 746.400 | 1934.965 | 0.00000 | 1.00000 | 0.64763 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 7 | 68.749 | 0.000 | 129.970 | 179.874 | 579.000 | 746.400 | 1703.992 | 0.20304 | 0.00000 | 0.48496 | 0.97019 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s2_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
