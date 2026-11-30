# methods_E_BS_committed_q12_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:57:34+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 40.059 | 250.600 | 183.344 | 185.400 | 579.000 | 746.400 | 1984.803 | 0.11831 | 1.00000 | 0.68412 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 98.350 | 0.000 | 185.400 | 579.000 | 0.000 | 862.750 | 0.00000 | 0.39246 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 396.272 | 1160.672 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.53091 |
| 4 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1576.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 64.413 | 0.000 | 185.400 | 579.000 | 746.400 | 1575.213 | 0.00000 | 0.25703 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 35.598 | 185.400 | 579.000 | 746.400 | 1796.998 | 0.00000 | 1.00000 | 0.13283 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 114.116 | 185.400 | 579.000 | 746.400 | 1875.516 | 0.00000 | 1.00000 | 0.42581 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 113.830 | 878.230 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.15251 |
| 9 | 120.966 | 250.600 | 202.194 | 185.400 | 579.000 | 746.400 | 2084.560 | 0.35725 | 1.00000 | 0.75446 | 1.00000 | 1.00000 | 1.00000 |
| 10 | 0.000 | 127.932 | 0.000 | 185.400 | 579.000 | 746.400 | 1638.732 | 0.00000 | 0.51050 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 11 | 0.000 | 0.000 | 0.000 | 69.358 | 579.000 | 0.000 | 648.358 | 0.00000 | 0.00000 | 0.00000 | 0.37410 | 1.00000 | 0.00000 |
| 12 | 181.942 | 250.600 | 210.196 | 178.650 | 579.000 | 746.400 | 2146.789 | 0.53734 | 1.00000 | 0.78431 | 0.96359 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
