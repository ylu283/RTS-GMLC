# methods_E_EMU_Balt_s3_r1 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 3, round 1,
acq qnehvi seed 20261307; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:30:13+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 228.033 | 0.000 | 156.180 | 0.000 | 746.400 | 1130.613 | 0.00000 | 0.90995 | 0.00000 | 0.84240 | 0.00000 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 185.400 | 579.000 | 746.400 | 1510.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 18.488 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 782.888 | 0.05460 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 4 | 240.218 | 42.721 | 57.903 | 175.966 | 579.000 | 746.400 | 1842.209 | 0.70945 | 0.17048 | 0.21606 | 0.94912 | 1.00000 | 1.00000 |
| 5 | 0.000 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 931.800 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 6 | 219.692 | 108.559 | 49.636 | 147.619 | 360.334 | 746.400 | 1632.240 | 0.64882 | 0.43320 | 0.18521 | 0.79622 | 0.62234 | 1.00000 |
| 7 | 325.684 | 121.478 | 92.828 | 136.223 | 579.000 | 746.400 | 2001.613 | 0.96186 | 0.48475 | 0.34637 | 0.73475 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 185.400 | 314.002 | 746.400 | 1245.802 | 0.00000 | 0.00000 | 0.00000 | 1.00000 | 0.54232 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s3_r1`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
