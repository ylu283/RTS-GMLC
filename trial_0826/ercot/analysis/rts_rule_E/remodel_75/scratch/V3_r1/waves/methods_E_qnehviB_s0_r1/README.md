# methods_E_qnehviB_s0_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 1,
acq qnehvi seed 20261007; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-12-15T08:30:38+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 82.652 | 185.400 | 579.000 | 746.400 | 1932.052 | 1.00000 | 0.00000 | 0.30840 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 138.449 | 185.400 | 22.636 | 746.400 | 1092.885 | 0.00000 | 0.00000 | 0.51660 | 1.00000 | 0.03909 | 1.00000 |
| 3 | 0.000 | 0.000 | 268.000 | 185.400 | 579.000 | 746.400 | 1778.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 338.600 | 0.000 | 208.189 | 185.400 | 579.000 | 746.400 | 2057.589 | 1.00000 | 0.00000 | 0.77682 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 13.416 | 185.400 | 579.000 | 746.400 | 1524.216 | 0.00000 | 0.00000 | 0.05006 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 8 | 0.000 | 250.600 | 268.000 | 185.400 | 579.000 | 746.400 | 2029.400 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 10 | 338.600 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1932.000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 0.000 | 0.000 | 213.367 | 185.400 | 96.437 | 746.400 | 1241.605 | 0.00000 | 0.00000 | 0.79615 | 1.00000 | 0.16656 | 1.00000 |
| 12 | 173.383 | 0.000 | 194.873 | 185.400 | 368.520 | 746.400 | 1668.576 | 0.51206 | 0.00000 | 0.72714 | 1.00000 | 0.63648 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
