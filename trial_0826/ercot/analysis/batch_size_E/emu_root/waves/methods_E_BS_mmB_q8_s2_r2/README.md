# methods_E_BS_mmB_q8_s2_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 2,
acq qnehvi seed 20261208; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:00:56+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 92.543 | 0.000 | 185.400 | 579.000 | 0.000 | 856.943 | 0.00000 | 0.36928 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1015.000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 25.265 | 250.600 | 205.599 | 185.400 | 579.000 | 746.400 | 1992.264 | 0.07462 | 1.00000 | 0.76716 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 663.536 | 1242.536 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.88898 |
| 6 | 139.173 | 250.600 | 208.644 | 185.400 | 579.000 | 746.400 | 2109.217 | 0.41102 | 1.00000 | 0.77852 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 71.644 | 185.400 | 579.000 | 746.400 | 1833.044 | 0.00000 | 1.00000 | 0.26733 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 1085.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s2_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
