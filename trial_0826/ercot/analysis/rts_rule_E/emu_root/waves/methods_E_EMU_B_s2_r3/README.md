# methods_E_EMU_B_s2_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 2, round 3,
acq qnehvi seed 20261209; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:31:31+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 190.851 | 0.000 | 94.134 | 185.400 | 368.258 | 746.400 | 1585.043 | 0.56365 | 0.00000 | 0.35125 | 1.00000 | 0.63602 | 1.00000 |
| 2 | 338.600 | 0.000 | 268.000 | 0.000 | 579.000 | 746.400 | 1932.000 | 1.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 |
| 3 | 0.000 | 0.000 | 163.419 | 185.400 | 350.838 | 746.400 | 1446.057 | 0.00000 | 0.00000 | 0.60977 | 1.00000 | 0.60594 | 1.00000 |
| 4 | 210.355 | 78.412 | 183.428 | 127.283 | 381.250 | 746.400 | 1727.129 | 0.62125 | 0.31290 | 0.68443 | 0.68653 | 0.65846 | 1.00000 |
| 5 | 338.600 | 0.000 | 0.000 | 185.400 | 311.824 | 746.400 | 1582.224 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.53856 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 10.517 | 604.583 | 800.499 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.01816 | 0.81000 |
| 7 | 338.600 | 0.000 | 100.896 | 185.400 | 579.000 | 746.400 | 1950.296 | 1.00000 | 0.00000 | 0.37648 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s2_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
