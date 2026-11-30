# methods_E_EMU_Balt_s1_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 1,
acq qnehvi seed 20261107; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:26:30+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 226.031 | 0.000 | 156.873 | 0.000 | 746.400 | 1129.304 | 0.00000 | 0.90196 | 0.00000 | 0.84613 | 0.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1510.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 20.727 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 785.127 | 0.06121 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 242.261 | 43.255 | 52.307 | 178.184 | 579.000 | 746.400 | 1841.406 | 0.71548 | 0.17261 | 0.19518 | 0.96108 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 217.579 | 109.054 | 46.851 | 146.749 | 357.943 | 746.400 | 1624.576 | 0.64258 | 0.43517 | 0.17482 | 0.79152 | 0.61821 | 1.00000 |
| 7 | 320.268 | 133.538 | 87.877 | 128.967 | 579.000 | 746.400 | 1996.049 | 0.94586 | 0.53287 | 0.32790 | 0.69561 | 1.00000 | 1.00000 |
| 8 | 198.584 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1709.384 | 0.58648 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s1_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
