# methods_E_BS_mmB_q8_s2_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 3,
acq qnehvi seed 20261209; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:01:09+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 30.409 | 579.000 | 746.400 | 1606.409 | 0.00000 | 1.00000 | 0.00000 | 0.16402 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 102.977 | 0.000 | 746.400 | 849.377 | 0.00000 | 0.00000 | 0.00000 | 0.55543 | 0.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 206.074 | 185.400 | 579.000 | 746.400 | 1967.474 | 0.00000 | 1.00000 | 0.76893 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 271.833 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 1036.233 | 0.80282 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 716.802 | 1481.202 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.96035 |
| 6 | 338.600 | 250.600 | 126.831 | 185.400 | 579.000 | 746.400 | 2226.831 | 1.00000 | 1.00000 | 0.47325 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 45.860 | 250.600 | 219.889 | 185.400 | 579.000 | 746.400 | 2027.149 | 0.13544 | 1.00000 | 0.82048 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 165.511 | 250.600 | 224.566 | 185.400 | 579.000 | 746.400 | 2151.477 | 0.48881 | 1.00000 | 0.83793 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s2_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
