# methods_E_BS_committed_q8_s1_r5 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 5,
acq qnehvi seed 20261111; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:54:04+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 207.471 | 250.600 | 214.384 | 181.243 | 579.000 | 746.400 | 2179.098 | 0.61273 | 1.00000 | 0.79994 | 0.97758 | 1.00000 | 1.00000 |
| 2 | 131.133 | 250.600 | 212.524 | 185.400 | 579.000 | 746.400 | 2105.057 | 0.38728 | 1.00000 | 0.79300 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 303.746 | 241.676 | 202.280 | 9.018 | 573.400 | 675.535 | 2005.654 | 0.89706 | 0.96439 | 0.75478 | 0.04864 | 0.99033 | 0.90506 |
| 4 | 0.000 | 250.600 | 115.704 | 185.400 | 579.000 | 746.400 | 1877.104 | 0.00000 | 1.00000 | 0.43173 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 250.600 | 0.000 | 185.400 | 382.182 | 0.000 | 1156.782 | 1.00000 | 1.00000 | 0.00000 | 1.00000 | 0.66007 | 0.00000 |
| 6 | 0.000 | 121.790 | 0.000 | 0.000 | 0.000 | 746.400 | 868.190 | 0.00000 | 0.48600 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 7 | 133.003 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 897.403 | 0.39280 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 338.600 | 162.013 | 172.293 | 185.400 | 579.000 | 708.663 | 2145.969 | 1.00000 | 0.64650 | 0.64288 | 1.00000 | 1.00000 | 0.94944 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s1_r5`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
