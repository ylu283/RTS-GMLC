# methods_E_BS_mmB_q8_s3_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 6,
acq qnehvi seed 20261312; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:03:36+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 65.274 | 250.600 | 210.946 | 185.400 | 579.000 | 746.400 | 2037.620 | 0.19278 | 1.00000 | 0.78711 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 40.844 | 185.400 | 579.000 | 746.400 | 1890.244 | 1.00000 | 0.00000 | 0.15240 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 250.600 | 0.000 | 185.400 | 579.000 | 0.000 | 1353.600 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 6 | 338.600 | 250.600 | 78.882 | 185.400 | 579.000 | 746.400 | 2178.882 | 1.00000 | 1.00000 | 0.29434 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 250.600 | 0.000 | 0.000 | 579.000 | 746.400 | 1576.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 8 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 638.350 | 1741.350 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.85524 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s3_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
