# methods_E_BS_committed_q4_s2_r10 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 10,
acq qnehvi seed 20261216; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:04:30+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 129.053 | 0.000 | 746.400 | 1126.053 | 0.00000 | 1.00000 | 0.00000 | 0.69608 | 0.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 94.530 | 185.400 | 579.000 | 746.400 | 1855.930 | 0.00000 | 1.00000 | 0.35272 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 36.078 | 185.400 | 579.000 | 746.400 | 1797.478 | 0.00000 | 1.00000 | 0.13462 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 113.968 | 250.600 | 186.830 | 185.400 | 579.000 | 746.400 | 2062.198 | 0.33659 | 1.00000 | 0.69713 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s2_r10`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
