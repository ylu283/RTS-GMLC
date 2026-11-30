# methods_E_BS_mmB_q4_s4_r7 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 7,
acq qnehvi seed 20261413; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:08:34+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 35.532 | 185.400 | 579.000 | 746.400 | 1796.932 | 0.00000 | 1.00000 | 0.13258 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 268.000 | 185.400 | 579.000 | 0.000 | 1032.400 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 338.600 | 250.600 | 48.941 | 185.400 | 579.000 | 746.400 | 2148.941 | 1.00000 | 1.00000 | 0.18262 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 31.551 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2060.951 | 0.09318 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q4_s4_r7`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
