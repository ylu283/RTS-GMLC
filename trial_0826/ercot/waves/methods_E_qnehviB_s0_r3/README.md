# methods_E_qnehviB_s0_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 3,
acq qnehvi seed 20261009; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-16T07:08:40+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 233.358 | 185.400 | 0.000 | 746.400 | 1415.758 | 0.00000 | 1.00000 | 0.87074 | 1.00000 | 0.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 0.000 | 185.400 | 0.000 | 746.400 | 1182.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 185.615 | 0.000 | 0.000 | 746.400 | 1182.614 | 0.00000 | 1.00000 | 0.69259 | 0.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 |
| 6 | 338.600 | 109.073 | 0.000 | 185.400 | 579.000 | 746.400 | 1958.473 | 1.00000 | 0.43525 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 276.226 | 71.245 | 142.675 | 185.400 | 463.485 | 715.679 | 1854.709 | 0.81579 | 0.28430 | 0.53237 | 1.00000 | 0.80049 | 0.95884 |
| 8 | 0.000 | 250.600 | 5.647 | 0.000 | 0.000 | 746.400 | 1002.647 | 0.00000 | 1.00000 | 0.02107 | 0.00000 | 0.00000 | 1.00000 |
| 9 | 338.600 | 250.600 | 33.689 | 185.400 | 579.000 | 746.400 | 2133.689 | 1.00000 | 1.00000 | 0.12571 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 0.000 | 63.694 | 185.400 | 579.000 | 746.400 | 1574.494 | 0.00000 | 0.00000 | 0.23766 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1914.600 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 12 | 202.044 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1712.844 | 0.59670 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
