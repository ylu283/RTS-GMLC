# methods_E_EMU_B_s3_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 4,
acq qnehvi seed 20261310; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:34:12+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 63.534 | 14.616 | 258.221 | 185.400 | 479.118 | 746.400 | 1747.288 | 0.18764 | 0.05832 | 0.96351 | 1.00000 | 0.82749 | 1.00000 |
| 2 | 338.600 | 0.000 | 268.000 | 139.248 | 579.000 | 746.400 | 2071.248 | 1.00000 | 0.00000 | 1.00000 | 0.75107 | 1.00000 | 1.00000 |
| 3 | 131.621 | 34.259 | 268.000 | 133.280 | 539.276 | 746.400 | 1852.835 | 0.38872 | 0.13671 | 1.00000 | 0.71888 | 0.93139 | 1.00000 |
| 4 | 0.000 | 0.000 | 131.476 | 185.400 | 579.000 | 746.400 | 1642.276 | 0.00000 | 0.00000 | 0.49058 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 225.616 | 185.400 | 418.352 | 746.400 | 1575.767 | 0.00000 | 0.00000 | 0.84185 | 1.00000 | 0.72254 | 1.00000 |
| 6 | 149.109 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 913.509 | 0.44037 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 185.400 | 88.181 | 746.400 | 1358.581 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.15230 | 1.00000 |
| 8 | 0.000 | 250.600 | 268.000 | 0.000 | 579.000 | 746.400 | 1844.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s3_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
