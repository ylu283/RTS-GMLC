# methods_E_EMU_Balt_s2_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 3,
acq qnehvi seed 20261209; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:29:16+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 68.370 | 239.664 | 182.330 | 115.162 | 746.400 | 1351.926 | 0.00000 | 0.27283 | 0.89427 | 0.98344 | 0.19890 | 1.00000 |
| 2 | 78.422 | 90.101 | 206.471 | 157.775 | 221.721 | 746.400 | 1500.889 | 0.23161 | 0.35954 | 0.77041 | 0.85100 | 0.38294 | 1.00000 |
| 3 | 202.357 | 165.061 | 123.152 | 106.198 | 390.048 | 746.400 | 1733.215 | 0.59763 | 0.65866 | 0.45952 | 0.57280 | 0.67366 | 1.00000 |
| 4 | 0.000 | 0.000 | 135.746 | 185.400 | 0.000 | 746.400 | 1067.546 | 0.00000 | 0.00000 | 0.50652 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 157.564 | 250.600 | 193.728 | 142.447 | 579.000 | 746.400 | 2069.739 | 0.46534 | 1.00000 | 0.72287 | 0.76832 | 1.00000 | 1.00000 |
| 6 | 0.000 | 78.690 | 268.000 | 185.400 | 0.000 | 746.400 | 1278.490 | 0.00000 | 0.31401 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 53.147 | 250.600 | 204.883 | 162.136 | 579.000 | 746.400 | 1996.166 | 0.15696 | 1.00000 | 0.76449 | 0.87452 | 1.00000 | 1.00000 |
| 8 | 4.513 | 0.000 | 0.000 | 71.405 | 579.000 | 0.000 | 654.918 | 0.01333 | 0.00000 | 0.00000 | 0.38514 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s2_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
