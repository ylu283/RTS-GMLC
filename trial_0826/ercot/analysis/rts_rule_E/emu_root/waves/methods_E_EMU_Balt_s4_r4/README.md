# methods_E_EMU_Balt_s4_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 4,
acq qnehvi seed 20261410; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:33:30+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 257.720 | 7.053 | 114.089 | 168.892 | 427.611 | 685.792 | 1661.157 | 0.76113 | 0.02815 | 0.42571 | 0.91096 | 0.73853 | 0.91880 |
| 2 | 0.000 | 0.000 | 113.029 | 185.400 | 351.970 | 746.400 | 1396.799 | 0.00000 | 0.00000 | 0.42175 | 1.00000 | 0.60789 | 1.00000 |
| 3 | 165.917 | 64.281 | 141.775 | 183.377 | 353.171 | 746.400 | 1654.921 | 0.49001 | 0.25651 | 0.52901 | 0.98909 | 0.60997 | 1.00000 |
| 4 | 338.600 | 0.000 | 74.514 | 118.794 | 579.000 | 672.430 | 1783.339 | 1.00000 | 0.00000 | 0.27804 | 0.64075 | 1.00000 | 0.90090 |
| 5 | 0.000 | 250.600 | 48.634 | 185.400 | 0.000 | 746.400 | 1231.034 | 0.00000 | 1.00000 | 0.18147 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 120.523 | 0.000 | 113.873 | 185.400 | 399.157 | 741.813 | 1560.765 | 0.35594 | 0.00000 | 0.42490 | 1.00000 | 0.68939 | 0.99385 |
| 7 | 0.000 | 250.600 | 116.703 | 0.000 | 0.000 | 746.400 | 1113.703 | 0.00000 | 1.00000 | 0.43546 | 0.00000 | 0.00000 | 1.00000 |
| 8 | 338.600 | 51.880 | 109.848 | 159.932 | 485.468 | 678.136 | 1823.864 | 1.00000 | 0.20703 | 0.40988 | 0.86263 | 0.83846 | 0.90854 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s4_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
