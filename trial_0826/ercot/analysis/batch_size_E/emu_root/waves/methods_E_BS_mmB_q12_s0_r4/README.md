# methods_E_BS_mmB_q12_s0_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 4,
acq qnehvi seed 20261010; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:09+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 57.019 | 185.400 | 579.000 | 746.400 | 2157.019 | 1.00000 | 1.00000 | 0.21276 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 194.783 | 0.000 | 185.400 | 0.000 | 746.400 | 1126.583 | 0.00000 | 0.77727 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 268.000 | 185.400 | 579.000 | 0.000 | 1032.400 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 338.600 | 250.600 | 131.457 | 185.400 | 0.000 | 0.000 | 906.057 | 1.00000 | 1.00000 | 0.49051 | 1.00000 | 0.00000 | 0.00000 |
| 5 | 0.000 | 0.000 | 111.916 | 185.400 | 579.000 | 746.400 | 1622.716 | 0.00000 | 0.00000 | 0.41760 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 23.430 | 1126.430 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.03139 |
| 7 | 338.600 | 0.000 | 0.000 | 0.000 | 0.000 | 707.036 | 1045.636 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.94726 |
| 8 | 14.086 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2043.486 | 0.04160 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1353.600 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 10 | 0.000 | 137.872 | 0.000 | 185.400 | 579.000 | 746.400 | 1648.672 | 0.00000 | 0.55017 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 250.600 | 29.888 | 185.400 | 579.000 | 746.400 | 2129.888 | 1.00000 | 1.00000 | 0.11152 | 1.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 250.600 | 130.548 | 185.400 | 579.000 | 746.400 | 2230.548 | 1.00000 | 1.00000 | 0.48712 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q12_s0_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
