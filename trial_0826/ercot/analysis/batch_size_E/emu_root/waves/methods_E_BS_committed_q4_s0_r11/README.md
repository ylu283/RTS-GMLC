# methods_E_BS_committed_q4_s0_r11 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 11,
acq qnehvi seed 20261017; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:59:30+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 259.892 | 166.080 | 140.368 | 121.077 | 579.000 | 746.400 | 2012.817 | 0.76755 | 0.66273 | 0.52376 | 0.65306 | 1.00000 | 1.00000 |
| 2 | 194.792 | 250.600 | 217.728 | 174.496 | 579.000 | 746.400 | 2163.016 | 0.57529 | 1.00000 | 0.81242 | 0.94119 | 1.00000 | 1.00000 |
| 3 | 35.211 | 250.600 | 221.790 | 185.400 | 579.000 | 746.400 | 2018.401 | 0.10399 | 1.00000 | 0.82757 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 109.046 | 222.220 | 99.198 | 579.000 | 746.400 | 2094.464 | 1.00000 | 0.43514 | 0.82918 | 0.53505 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s0_r11`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
