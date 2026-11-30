# methods_E_BS_mmB_q8_s0_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 6,
acq qnehvi seed 20261012; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:37+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 0.000 | 0.000 | 0.000 | 746.400 | 997.000 | 0.00000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 0.000 | 60.726 | 579.000 | 0.000 | 639.726 | 0.00000 | 0.00000 | 0.00000 | 0.32754 | 1.00000 | 0.00000 |
| 4 | 267.164 | 105.897 | 264.321 | 60.179 | 364.893 | 692.979 | 1755.434 | 0.78902 | 0.42258 | 0.98627 | 0.32459 | 0.63021 | 0.92843 |
| 5 | 0.000 | 250.600 | 115.437 | 185.400 | 579.000 | 746.400 | 1876.837 | 0.00000 | 1.00000 | 0.43073 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 727.718 | 1492.118 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.97497 |
| 7 | 153.081 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 917.481 | 0.45210 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 8 | 208.079 | 250.600 | 159.645 | 185.400 | 579.000 | 746.400 | 2129.124 | 0.61453 | 1.00000 | 0.59569 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s0_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
