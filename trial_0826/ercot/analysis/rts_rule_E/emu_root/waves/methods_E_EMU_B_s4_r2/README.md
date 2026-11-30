# methods_E_EMU_B_s4_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 2,
acq qnehvi seed 20261408; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:35:07+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 185.400 | 531.135 | 183.487 | 900.021 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.91733 | 0.24583 |
| 2 | 192.022 | 114.400 | 154.449 | 114.217 | 300.474 | 746.400 | 1621.962 | 0.56711 | 0.45650 | 0.57630 | 0.61606 | 0.51895 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 531.275 | 453.533 | 1170.209 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.91757 | 0.60763 |
| 4 | 338.600 | 7.396 | 123.231 | 142.535 | 579.000 | 746.400 | 1937.162 | 1.00000 | 0.02951 | 0.45982 | 0.76880 | 1.00000 | 1.00000 |
| 5 | 0.000 | 189.774 | 155.085 | 106.972 | 47.957 | 746.400 | 1246.188 | 0.00000 | 0.75728 | 0.57868 | 0.57698 | 0.08283 | 1.00000 |
| 6 | 338.600 | 250.600 | 177.994 | 0.000 | 579.000 | 746.400 | 2092.594 | 1.00000 | 1.00000 | 0.66416 | 0.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 103.698 | 191.004 | 117.551 | 256.136 | 746.400 | 1414.789 | 0.00000 | 0.41380 | 0.71270 | 0.63404 | 0.44238 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s4_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
