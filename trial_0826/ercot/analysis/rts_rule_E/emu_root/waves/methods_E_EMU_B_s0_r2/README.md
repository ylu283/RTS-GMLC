# methods_E_EMU_B_s0_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 2,
acq qnehvi seed 20261008; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:26:36+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 181.161 | 0.000 | 579.000 | 746.400 | 1845.161 | 1.00000 | 0.00000 | 0.67597 | 0.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 164.709 | 185.400 | 579.000 | 746.400 | 1675.509 | 0.00000 | 0.00000 | 0.61459 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 167.263 | 185.400 | 108.179 | 746.400 | 1207.242 | 0.00000 | 0.00000 | 0.62412 | 1.00000 | 0.18684 | 1.00000 |
| 4 | 338.600 | 250.600 | 174.929 | 0.000 | 579.000 | 746.400 | 2089.529 | 1.00000 | 1.00000 | 0.65272 | 0.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 148.181 | 912.580 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.19853 |
| 6 | 210.415 | 47.947 | 168.356 | 125.286 | 408.157 | 746.400 | 1706.561 | 0.62143 | 0.19133 | 0.62819 | 0.67576 | 0.70493 | 1.00000 |
| 7 | 121.341 | 0.000 | 143.938 | 160.283 | 520.123 | 746.400 | 1692.085 | 0.35836 | 0.00000 | 0.53708 | 0.86452 | 0.89831 | 1.00000 |
| 8 | 0.000 | 250.600 | 158.948 | 185.400 | 43.269 | 746.400 | 1384.617 | 0.00000 | 1.00000 | 0.59309 | 1.00000 | 0.07473 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s0_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
