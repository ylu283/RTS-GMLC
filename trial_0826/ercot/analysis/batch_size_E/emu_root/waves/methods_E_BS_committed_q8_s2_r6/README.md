# methods_E_BS_committed_q8_s2_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 6,
acq qnehvi seed 20261212; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:55:11+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 44.280 | 250.600 | 200.419 | 185.400 | 579.000 | 746.400 | 2006.099 | 0.13077 | 1.00000 | 0.74783 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 40.987 | 579.000 | 0.000 | 619.987 | 0.00000 | 0.00000 | 0.00000 | 0.22107 | 1.00000 | 0.00000 |
| 3 | 72.130 | 250.600 | 201.508 | 185.400 | 579.000 | 746.400 | 2035.038 | 0.21302 | 1.00000 | 0.75190 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1576.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1353.600 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 164.429 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 928.829 | 0.48562 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 131.829 | 250.600 | 202.785 | 185.400 | 579.000 | 746.400 | 2096.014 | 0.38933 | 1.00000 | 0.75666 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 250.600 | 101.471 | 51.287 | 579.000 | 746.400 | 2067.357 | 1.00000 | 1.00000 | 0.37862 | 0.27663 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s2_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
