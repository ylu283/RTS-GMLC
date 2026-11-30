# methods_E_BS_mmB_q8_s2_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 6,
acq qnehvi seed 20261212; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:02:11+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 49.423 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 813.823 | 0.14596 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 2 | 0.000 | 250.600 | 34.592 | 185.400 | 579.000 | 746.400 | 1795.992 | 0.00000 | 1.00000 | 0.12907 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 143.618 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 908.018 | 0.42415 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 338.600 | 0.000 | 17.106 | 185.400 | 579.000 | 746.400 | 1866.506 | 1.00000 | 0.00000 | 0.06383 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 144.781 | 0.000 | 185.400 | 579.000 | 746.400 | 1655.581 | 0.00000 | 0.57774 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 14.451 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2043.851 | 0.04268 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 185.400 | 28.023 | 746.400 | 1298.423 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.04840 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s2_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
