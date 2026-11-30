# methods_E_EMU_Balt_s0_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 3,
acq qnehvi seed 20261009; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:25:34+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 20.890 | 245.703 | 185.400 | 199.642 | 746.400 | 1398.036 | 0.00000 | 0.08336 | 0.91680 | 1.00000 | 0.34481 | 1.00000 |
| 2 | 0.000 | 0.000 | 160.844 | 185.400 | 0.000 | 746.400 | 1092.644 | 0.00000 | 0.00000 | 0.60017 | 1.00000 | 0.00000 | 1.00000 |
| 3 | 54.861 | 91.416 | 222.807 | 185.400 | 252.983 | 746.400 | 1553.868 | 0.16202 | 0.36479 | 0.83137 | 1.00000 | 0.43693 | 1.00000 |
| 4 | 0.000 | 250.600 | 62.575 | 185.400 | 579.000 | 746.400 | 1823.975 | 0.00000 | 1.00000 | 0.23349 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 154.436 | 250.600 | 182.089 | 157.827 | 579.000 | 746.400 | 2070.352 | 0.45610 | 1.00000 | 0.67944 | 0.85128 | 1.00000 | 1.00000 |
| 6 | 53.582 | 250.600 | 205.554 | 185.400 | 579.000 | 746.400 | 2020.535 | 0.15824 | 1.00000 | 0.76699 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 189.404 | 185.400 | 171.840 | 746.400 | 1293.044 | 0.00000 | 0.00000 | 0.70673 | 1.00000 | 0.29679 | 1.00000 |
| 8 | 0.000 | 0.000 | 71.083 | 185.400 | 0.000 | 746.400 | 1002.883 | 0.00000 | 0.00000 | 0.26524 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s0_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
