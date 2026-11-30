# methods_E_EMU_B_s0_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 1,
acq qnehvi seed 20261007; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:26:09+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 0.000 | 60.814 | 182.340 | 579.000 | 746.400 | 1907.154 | 1.00000 | 0.00000 | 0.22692 | 0.98350 | 1.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 347.902 | 746.400 | 1279.702 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.60087 | 1.00000 |
| 3 | 338.600 | 1.159 | 202.387 | 150.377 | 579.000 | 746.400 | 2017.922 | 1.00000 | 0.00463 | 0.75517 | 0.81109 | 1.00000 | 1.00000 |
| 4 | 0.000 | 0.000 | 0.000 | 185.400 | 90.795 | 746.400 | 1022.595 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.15681 | 1.00000 |
| 5 | 268.526 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1779.326 | 0.79305 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 74.686 | 185.400 | 579.000 | 746.400 | 1585.486 | 0.00000 | 0.00000 | 0.27868 | 1.00000 | 1.00000 | 1.00000 |
| 7 | 149.892 | 54.550 | 134.965 | 145.856 | 368.440 | 746.400 | 1600.102 | 0.44268 | 0.21768 | 0.50360 | 0.78671 | 0.63634 | 1.00000 |
| 8 | 0.000 | 250.600 | 0.000 | 174.861 | 17.138 | 746.400 | 1188.999 | 0.00000 | 1.00000 | 0.00000 | 0.94315 | 0.02960 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s0_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
