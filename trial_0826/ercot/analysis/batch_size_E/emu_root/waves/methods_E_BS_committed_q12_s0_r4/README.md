# methods_E_BS_committed_q12_s0_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 4,
acq qnehvi seed 20261010; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:58:11+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 234.950 | 142.872 | 185.400 | 579.000 | 680.842 | 2161.664 | 1.00000 | 0.93755 | 0.53310 | 1.00000 | 1.00000 | 0.91217 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 48.198 | 746.400 | 979.998 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.08324 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 25.843 | 1128.843 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.03462 |
| 4 | 338.600 | 250.600 | 124.053 | 185.400 | 579.000 | 635.750 | 2113.403 | 1.00000 | 1.00000 | 0.46288 | 1.00000 | 1.00000 | 0.85175 |
| 5 | 61.479 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 825.879 | 0.18157 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |
| 7 | 0.000 | 170.115 | 0.000 | 185.400 | 579.000 | 746.400 | 1680.915 | 0.00000 | 0.67883 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 6.903 | 250.600 | 229.086 | 185.400 | 579.000 | 746.400 | 1997.389 | 0.02039 | 1.00000 | 0.85480 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 202.399 | 153.216 | 146.238 | 579.000 | 746.400 | 2165.853 | 1.00000 | 0.80766 | 0.57170 | 0.78877 | 1.00000 | 1.00000 |
| 10 | 0.000 | 0.000 | 0.000 | 0.000 | 579.000 | 643.319 | 1222.319 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.86190 |
| 11 | 197.891 | 250.600 | 215.118 | 171.946 | 579.000 | 746.400 | 2160.955 | 0.58444 | 1.00000 | 0.80268 | 0.92743 | 1.00000 | 1.00000 |
| 12 | 166.614 | 250.600 | 212.650 | 185.400 | 579.000 | 746.400 | 2140.664 | 0.49207 | 1.00000 | 0.79347 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q12_s0_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
