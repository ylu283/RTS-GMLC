# methods_E_EMU_Balt_s1_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 4,
acq qnehvi seed 20261110; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:28:03+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 85.168 | 77.168 | 183.298 | 185.400 | 262.479 | 746.400 | 1539.913 | 0.25153 | 0.30793 | 0.68395 | 1.00000 | 0.45333 | 1.00000 |
| 2 | 139.635 | 250.600 | 217.877 | 171.589 | 579.000 | 746.400 | 2105.101 | 0.41239 | 1.00000 | 0.81298 | 0.92551 | 1.00000 | 1.00000 |
| 3 | 0.000 | 128.651 | 0.000 | 185.400 | 0.000 | 746.400 | 1060.451 | 0.00000 | 0.51337 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 148.141 | 185.400 | 207.354 | 746.400 | 1287.295 | 0.00000 | 0.00000 | 0.55277 | 1.00000 | 0.35812 | 1.00000 |
| 5 | 189.082 | 88.253 | 175.844 | 185.400 | 345.603 | 746.400 | 1730.582 | 0.55842 | 0.35217 | 0.65613 | 1.00000 | 0.59690 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 97.062 | 579.000 | 0.000 | 676.062 | 0.00000 | 0.00000 | 0.00000 | 0.52353 | 1.00000 | 0.00000 |
| 7 | 46.460 | 250.600 | 230.398 | 185.400 | 579.000 | 746.400 | 2038.258 | 0.13721 | 1.00000 | 0.85969 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 557.322 | 1321.722 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.74668 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s1_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
