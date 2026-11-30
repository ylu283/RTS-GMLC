# methods_E_BS_committed_q4_s4_r11 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 11,
acq qnehvi seed 20261417; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:08:35+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 147.456 | 0.000 | 185.400 | 579.000 | 746.400 | 1658.256 | 0.00000 | 0.58841 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 190.635 | 186.931 | 243.125 | 166.224 | 564.989 | 675.276 | 2027.179 | 0.56301 | 0.74594 | 0.90718 | 0.89657 | 0.97580 | 0.90471 |
| 3 | 0.000 | 250.600 | 185.777 | 185.400 | 579.000 | 746.400 | 1947.177 | 0.00000 | 1.00000 | 0.69320 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 205.489 | 250.600 | 199.805 | 185.400 | 579.000 | 746.400 | 2166.693 | 0.60688 | 1.00000 | 0.74554 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s4_r11`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
