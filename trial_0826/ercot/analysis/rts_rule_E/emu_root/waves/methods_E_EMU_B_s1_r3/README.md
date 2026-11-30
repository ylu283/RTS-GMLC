# methods_E_EMU_B_s1_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 3,
acq qnehvi seed 20261109; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:29:20+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 203.653 | 0.000 | 579.000 | 746.400 | 2118.253 | 1.00000 | 1.00000 | 0.75990 | 0.00000 | 1.00000 | 1.00000 |
| 2 | 338.600 | 0.000 | 114.785 | 185.400 | 579.000 | 679.257 | 1897.042 | 1.00000 | 0.00000 | 0.42830 | 1.00000 | 1.00000 | 0.91004 |
| 3 | 0.000 | 0.000 | 91.486 | 185.400 | 251.035 | 746.400 | 1274.321 | 0.00000 | 0.00000 | 0.34137 | 1.00000 | 0.43357 | 1.00000 |
| 4 | 338.600 | 0.000 | 32.305 | 185.400 | 579.000 | 746.400 | 1881.705 | 1.00000 | 0.00000 | 0.12054 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 189.179 | 746.400 | 1120.979 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.32673 | 1.00000 |
| 6 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 138.310 | 902.710 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.18530 |
| 7 | 338.600 | 0.000 | 0.000 | 185.400 | 579.000 | 577.928 | 1680.928 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.77429 |
| 8 | 338.600 | 0.000 | 170.486 | 185.400 | 579.000 | 746.400 | 2019.886 | 1.00000 | 0.00000 | 0.63614 | 1.00000 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s1_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
