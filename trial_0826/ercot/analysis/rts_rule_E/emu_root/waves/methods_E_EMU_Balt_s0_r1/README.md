# methods_E_EMU_Balt_s0_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 1,
acq qnehvi seed 20261007; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:24:39+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 225.420 | 0.000 | 158.098 | 0.000 | 746.400 | 1129.918 | 0.00000 | 0.89952 | 0.00000 | 0.85274 | 0.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 509.183 | 746.400 | 1440.983 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.87942 | 1.00000 |
| 3 | 17.243 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 781.643 | 0.05092 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 227.833 | 39.422 | 65.258 | 180.110 | 579.000 | 746.400 | 1838.023 | 0.67287 | 0.15731 | 0.24350 | 0.97146 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 217.268 | 107.322 | 50.854 | 147.184 | 360.735 | 746.400 | 1629.763 | 0.64167 | 0.42826 | 0.18975 | 0.79387 | 0.62303 | 1.00000 |
| 7 | 330.738 | 117.701 | 94.196 | 137.628 | 579.000 | 746.400 | 2005.664 | 0.97678 | 0.46968 | 0.35148 | 0.74233 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 213.546 | 185.400 | 579.000 | 746.400 | 1724.346 | 0.00000 | 0.00000 | 0.79681 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s0_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
