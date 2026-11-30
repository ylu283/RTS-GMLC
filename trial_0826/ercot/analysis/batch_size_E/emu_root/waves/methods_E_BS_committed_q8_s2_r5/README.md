# methods_E_BS_committed_q8_s2_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 5,
acq qnehvi seed 20261211; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:55:01+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 731.109 | 1495.509 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.97951 |
| 2 | 0.000 | 250.600 | 34.662 | 185.400 | 0.000 | 746.400 | 1217.062 | 0.00000 | 1.00000 | 0.12933 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 200.856 | 0.000 | 0.000 | 746.400 | 947.256 | 0.00000 | 0.00000 | 0.74946 | 0.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 0.000 | 185.400 | 474.556 | 746.400 | 1656.956 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 0.81961 | 1.00000 |
| 6 | 214.595 | 250.600 | 205.938 | 183.054 | 579.000 | 746.400 | 2179.588 | 0.63377 | 1.00000 | 0.76843 | 0.98735 | 1.00000 | 1.00000 |
| 7 | 170.198 | 250.600 | 201.826 | 185.400 | 579.000 | 746.400 | 2133.423 | 0.50265 | 1.00000 | 0.75308 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 196.273 | 0.000 | 185.400 | 0.000 | 746.400 | 1128.072 | 0.00000 | 0.78321 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s2_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
