# methods_E_BS_committed_q8_s0_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 5,
acq qnehvi seed 20261011; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:53:14+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 54.074 | 185.400 | 579.000 | 746.400 | 1815.474 | 0.00000 | 1.00000 | 0.20177 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1325.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 3 | 105.778 | 250.600 | 198.376 | 185.400 | 579.000 | 746.400 | 2065.554 | 0.31240 | 1.00000 | 0.74021 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 5.816 | 266.038 | 185.400 | 579.000 | 746.400 | 2121.254 | 1.00000 | 0.02321 | 0.99268 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 48.368 | 250.600 | 191.894 | 185.400 | 579.000 | 746.400 | 2001.662 | 0.14285 | 1.00000 | 0.71602 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 138.152 | 174.684 | 185.400 | 579.000 | 707.769 | 2123.605 | 1.00000 | 0.55129 | 0.65181 | 1.00000 | 1.00000 | 0.94824 |
| 7 | 0.000 | 250.600 | 0.000 | 87.368 | 579.000 | 746.400 | 1663.368 | 0.00000 | 1.00000 | 0.00000 | 0.47124 | 1.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 182.362 | 185.400 | 579.000 | 746.400 | 1943.762 | 0.00000 | 1.00000 | 0.68046 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s0_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
