# methods_E_EMU_B_s2_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 1,
acq qnehvi seed 20261207; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:30:31+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 60.384 | 183.017 | 579.000 | 746.400 | 1907.401 | 1.00000 | 0.00000 | 0.22531 | 0.98715 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 353.332 | 746.400 | 1285.132 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.61025 | 1.00000 |
| 3 | 338.600 | 0.000 | 207.600 | 145.465 | 579.000 | 746.400 | 2017.065 | 1.00000 | 0.00000 | 0.77463 | 0.78460 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 103.033 | 746.400 | 1034.833 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.17795 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 81.841 | 185.400 | 485.437 | 746.400 | 1499.078 | 0.00000 | 0.00000 | 0.30538 | 1.00000 | 0.83841 | 1.00000 |
| 7 | 146.255 | 46.322 | 138.476 | 148.681 | 392.893 | 746.400 | 1619.027 | 0.43194 | 0.18484 | 0.51670 | 0.80195 | 0.67857 | 1.00000 |
| 8 | 0.000 | 0.000 | 224.372 | 179.594 | 579.000 | 746.400 | 1729.367 | 0.00000 | 0.00000 | 0.83721 | 0.96868 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s2_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
