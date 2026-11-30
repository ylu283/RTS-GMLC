# methods_E_EMU_Balt_s3_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 4,
acq qnehvi seed 20261310; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:31:43+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 250.600 | 171.368 | 185.400 | 62.886 | 746.400 | 1416.654 | 0.00000 | 1.00000 | 0.63943 | 1.00000 | 0.10861 | 1.00000 |
| 2 | 274.093 | 0.000 | 142.140 | 144.004 | 579.000 | 746.400 | 1885.636 | 0.80949 | 0.00000 | 0.53037 | 0.77672 | 1.00000 | 1.00000 |
| 3 | 311.997 | 0.000 | 0.000 | 185.400 | 579.000 | 680.492 | 1756.889 | 0.92143 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.91170 |
| 4 | 0.000 | 0.000 | 61.990 | 185.400 | 0.000 | 746.400 | 993.790 | 0.00000 | 0.00000 | 0.23131 | 1.00000 | 0.00000 | 1.00000 |
| 5 | 0.000 | 250.600 | 58.141 | 185.400 | 0.000 | 746.400 | 1240.541 | 0.00000 | 1.00000 | 0.21695 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 0.000 | 250.600 | 0.000 | 185.400 | 579.000 | 746.400 | 1761.400 | 0.00000 | 1.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 241.892 | 0.000 | 80.375 | 153.767 | 579.000 | 685.693 | 1740.727 | 0.71439 | 0.00000 | 0.29991 | 0.82938 | 1.00000 | 0.91867 |
| 8 | 254.180 | 75.224 | 158.639 | 140.769 | 461.545 | 746.400 | 1836.757 | 0.75068 | 0.30017 | 0.59194 | 0.75927 | 0.79714 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s3_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
