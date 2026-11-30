# methods_E_qnehviB_s0_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi_B`, seed_id 0, round 1,
acq qnehvi seed 20261007; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T22:00:08+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 111.075 | 185.400 | 579.000 | 746.400 | 1960.475 | 1.00000 | 0.00000 | 0.41446 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1932.000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1849.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 122.505 | 185.400 | 99.772 | 746.400 | 1154.078 | 0.00000 | 0.00000 | 0.45711 | 1.00000 | 0.17232 | 1.00000 |
| 5 | 0.000 | 0.000 | 268.000 | 185.400 | 579.000 | 746.400 | 1778.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 63.970 | 746.400 | 995.770 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.11048 | 1.00000 |
| 7 | 0.000 | 0.000 | 181.184 | 185.400 | 198.266 | 746.400 | 1311.250 | 0.00000 | 0.00000 | 0.67606 | 1.00000 | 0.34243 | 1.00000 |
| 8 | 338.600 | 0.000 | 253.757 | 185.400 | 579.000 | 746.400 | 2103.157 | 1.00000 | 0.00000 | 0.94685 | 1.00000 | 1.00000 | 1.00000 |
| 9 | 175.044 | 0.000 | 180.600 | 185.400 | 386.841 | 746.400 | 1674.285 | 0.51696 | 0.00000 | 0.67388 | 1.00000 | 0.66812 | 1.00000 |
| 10 | 338.600 | 0.000 | 0.000 | 0.000 | 579.000 | 746.400 | 1664.000 | 1.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 |
| 11 | 338.600 | 0.000 | 127.759 | 0.000 | 579.000 | 746.400 | 1791.759 | 1.00000 | 0.00000 | 0.47671 | 0.00000 | 1.00000 | 1.00000 |
| 12 | 0.000 | 0.000 | 4.523 | 185.400 | 579.000 | 746.400 | 1515.323 | 0.00000 | 0.00000 | 0.01688 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_qnehviB_s0_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
