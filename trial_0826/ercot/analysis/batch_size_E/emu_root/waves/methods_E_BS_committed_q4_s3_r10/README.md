# methods_E_BS_committed_q4_s3_r10 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 10,
acq qnehvi seed 20261316; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:06:26+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.189 | 250.600 | 207.304 | 185.400 | 579.000 | 746.400 | 2039.893 | 0.21024 | 1.00000 | 0.77352 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 138.784 | 185.400 | 579.000 | 746.400 | 1900.184 | 0.00000 | 1.00000 | 0.51785 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 192.718 | 149.006 | 116.920 | 579.000 | 746.400 | 2122.644 | 1.00000 | 0.76903 | 0.55599 | 0.63064 | 1.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 187.568 | 185.400 | 579.000 | 746.400 | 1948.968 | 0.00000 | 1.00000 | 0.69988 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s3_r10`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
