# methods_E_EMU_Balt_s1_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 3,
acq qnehvi seed 20261109; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:27:26+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 132.562 | 66.994 | 177.622 | 181.538 | 359.680 | 746.400 | 1664.796 | 0.39150 | 0.26733 | 0.66277 | 0.97917 | 0.62121 | 1.00000 |
| 2 | 0.000 | 0.000 | 137.078 | 185.400 | 579.000 | 746.400 | 1647.878 | 0.00000 | 0.00000 | 0.51148 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 60.829 | 0.000 | 0.000 | 0.000 | 746.400 | 807.229 | 0.00000 | 0.24273 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 283.579 | 746.400 | 1215.379 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.48977 | 1.00000 |
| 5 | 0.000 | 64.253 | 231.824 | 185.400 | 579.000 | 746.400 | 1806.877 | 0.00000 | 0.25640 | 0.86501 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 44.922 | 184.422 | 185.400 | 281.674 | 746.400 | 1442.818 | 0.00000 | 0.17926 | 0.68814 | 1.00000 | 0.48648 | 1.00000 |
| 8 | 0.000 | 250.600 | 210.203 | 0.000 | 0.000 | 746.400 | 1207.203 | 0.00000 | 1.00000 | 0.78434 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s1_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
