# methods_E_BS_committed_q12_s1_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 2,
acq qnehvi seed 20261108; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:44+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 44.601 | 250.600 | 177.319 | 185.400 | 579.000 | 746.400 | 1983.320 | 0.13172 | 1.00000 | 0.66164 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1015.000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 18.917 | 250.600 | 174.638 | 185.400 | 579.000 | 746.400 | 1954.955 | 0.05587 | 1.00000 | 0.65164 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 47.842 | 185.400 | 0.000 | 746.400 | 1230.242 | 0.00000 | 1.00000 | 0.17851 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 0.000 | 26.009 | 579.000 | 746.400 | 1602.009 | 0.00000 | 1.00000 | 0.00000 | 0.14028 | 1.00000 | 1.00000 |
| 6 | 48.326 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 812.726 | 0.14272 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 156.256 | 0.000 | 185.400 | 579.000 | 0.000 | 920.656 | 0.00000 | 0.62353 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 9 | 0.000 | 103.523 | 0.000 | 185.400 | 579.000 | 746.400 | 1614.323 | 0.00000 | 0.41310 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 49.706 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1064.706 | 0.14680 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 11 | 131.162 | 250.600 | 189.416 | 185.400 | 579.000 | 746.400 | 2081.978 | 0.38737 | 1.00000 | 0.70678 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 70.572 | 250.600 | 181.447 | 185.400 | 579.000 | 746.400 | 2013.419 | 0.20842 | 1.00000 | 0.67704 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s1_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
