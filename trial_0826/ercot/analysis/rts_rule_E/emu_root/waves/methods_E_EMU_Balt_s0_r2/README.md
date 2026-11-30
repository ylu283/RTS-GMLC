# methods_E_EMU_Balt_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:25:03+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 88.248 | 7.317 | 180.446 | 149.260 | 442.968 | 746.400 | 1614.638 | 0.26063 | 0.02920 | 0.67330 | 0.80507 | 0.76506 | 1.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 31.616 | 0.000 | 746.400 | 1028.616 | 0.00000 | 1.00000 | 0.00000 | 0.17053 | 0.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 268.000 | 185.400 | 43.459 | 746.400 | 1243.259 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.07506 | 1.00000 |
| 4 | 0.000 | 0.000 | 96.749 | 142.505 | 579.000 | 746.400 | 1564.654 | 0.00000 | 0.00000 | 0.36100 | 0.76864 | 1.00000 | 1.00000 |
| 5 | 187.329 | 105.374 | 147.612 | 131.941 | 398.177 | 746.400 | 1716.833 | 0.55325 | 0.42049 | 0.55079 | 0.71166 | 0.68770 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 190.769 | 173.646 | 579.000 | 746.400 | 1940.414 | 0.00000 | 1.00000 | 0.71182 | 0.93660 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 192.598 | 144.831 | 434.260 | 746.400 | 1518.090 | 0.00000 | 0.00000 | 0.71865 | 0.78118 | 0.75002 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
