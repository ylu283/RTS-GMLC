# methods_E_BS_committed_q4_s1_r8 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 8,
acq qnehvi seed 20261114; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:41+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 172.295 | 250.600 | 212.789 | 185.400 | 579.000 | 746.400 | 2146.484 | 0.50884 | 1.00000 | 0.79399 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 250.600 | 77.297 | 137.996 | 579.000 | 746.400 | 2129.893 | 1.00000 | 1.00000 | 0.28842 | 0.74432 | 1.00000 | 1.00000 |
| 3 | 27.774 | 182.209 | 66.062 | 139.284 | 558.154 | 743.794 | 1717.277 | 0.08203 | 0.72709 | 0.24650 | 0.75126 | 0.96400 | 0.99651 |
| 4 | 0.000 | 250.600 | 115.809 | 185.400 | 579.000 | 746.400 | 1877.209 | 0.00000 | 1.00000 | 0.43212 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q4_s1_r8`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
