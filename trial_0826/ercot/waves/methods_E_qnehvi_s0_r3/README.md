# methods_E_qnehvi_s0_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 3,
acq qnehvi seed 20261009; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T14:41:18+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 2 | 254.707 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 2016.107 | 0.75224 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 107.188 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 1868.588 | 0.31656 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 178.141 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 1939.541 | 0.52611 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 28.719 | 185.400 | 579.000 | 746.400 | 1878.119 | 1.00000 | 0.00000 | 0.10716 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 276.407 | 250.600 | 21.578 | 165.646 | 579.000 | 746.400 | 2039.632 | 0.81632 | 1.00000 | 0.08052 | 0.89345 | 1.00000 | 1.00000 |
| 7 | 106.987 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1617.787 | 0.31597 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 71.328 | 0.000 | 185.400 | 579.000 | 746.400 | 1920.728 | 1.00000 | 0.28463 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1576.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 10 | 232.417 | 250.600 | 42.710 | 106.087 | 579.000 | 746.400 | 1957.215 | 0.68641 | 1.00000 | 0.15937 | 0.57221 | 1.00000 | 1.00000 |
| 11 | 0.000 | 250.600 | 268.000 | 0.000 | 579.000 | 746.400 | 1844.000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 12 | 338.600 | 0.000 | 0.000 | 185.400 | 504.581 | 746.400 | 1774.981 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.87147 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehvi_s0_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
