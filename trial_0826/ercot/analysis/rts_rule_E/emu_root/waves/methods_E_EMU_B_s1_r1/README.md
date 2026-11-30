# methods_E_EMU_B_s1_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 1,
acq qnehvi seed 20261107; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:28:21+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 63.448 | 181.052 | 579.000 | 746.400 | 1908.500 | 1.00000 | 0.00000 | 0.23675 | 0.97655 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 351.767 | 746.400 | 1283.567 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.60754 | 1.00000 |
| 3 | 338.600 | 0.000 | 205.709 | 148.160 | 579.000 | 746.400 | 2017.869 | 1.00000 | 0.00000 | 0.76757 | 0.79914 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 95.433 | 746.400 | 1027.233 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.16482 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 79.981 | 185.400 | 579.000 | 746.400 | 1590.781 | 0.00000 | 0.00000 | 0.29844 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 134.186 | 39.477 | 137.024 | 151.219 | 397.501 | 746.400 | 1605.807 | 0.39630 | 0.15753 | 0.51128 | 0.81564 | 0.68653 | 1.00000 |
| 8 | 0.000 | 250.600 | 2.069 | 185.400 | 0.092 | 746.400 | 1184.561 | 0.00000 | 1.00000 | 0.00772 | 1.00000 | 0.00016 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s1_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
