# methods_E_BS_committed_q4_s3_r7 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 7,
acq qnehvi seed 20261313; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:05:56+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 185.400 | 33.463 | 746.400 | 1215.863 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.05779 | 1.00000 |
| 2 | 54.895 | 250.600 | 210.625 | 185.400 | 579.000 | 746.400 | 2026.920 | 0.16212 | 1.00000 | 0.78591 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 182.637 | 250.600 | 223.835 | 185.400 | 579.000 | 746.400 | 2167.872 | 0.53939 | 1.00000 | 0.83521 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 224.321 | 185.400 | 579.000 | 0.000 | 1239.320 | 0.00000 | 1.00000 | 0.83702 | 1.00000 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s3_r7`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
