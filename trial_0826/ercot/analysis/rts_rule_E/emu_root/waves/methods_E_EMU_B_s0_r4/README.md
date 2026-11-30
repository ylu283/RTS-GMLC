# methods_E_EMU_B_s0_r4 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 0, round 4,
acq qnehvi seed 20261010; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:27:54+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 108.194 | 0.000 | 102.644 | 185.400 | 449.940 | 624.583 | 1470.760 | 0.31953 | 0.00000 | 0.38300 | 1.00000 | 0.77710 | 0.83679 |
| 2 | 0.000 | 250.600 | 206.632 | 88.691 | 0.000 | 746.400 | 1292.323 | 0.00000 | 1.00000 | 0.77102 | 0.47838 | 0.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 145.120 | 169.694 | 441.602 | 746.400 | 1841.416 | 1.00000 | 0.00000 | 0.54149 | 0.91529 | 0.76270 | 1.00000 |
| 4 | 4.005 | 0.000 | 123.305 | 185.400 | 421.174 | 704.014 | 1437.897 | 0.01183 | 0.00000 | 0.46009 | 1.00000 | 0.72742 | 0.94321 |
| 5 | 172.152 | 0.000 | 115.544 | 185.400 | 412.540 | 606.648 | 1492.283 | 0.50842 | 0.00000 | 0.43113 | 1.00000 | 0.71250 | 0.81276 |
| 6 | 338.600 | 250.600 | 0.000 | 0.000 | 94.218 | 0.000 | 683.418 | 1.00000 | 1.00000 | 0.00000 | 0.00000 | 0.16273 | 0.00000 |
| 7 | 0.000 | 250.600 | 182.819 | 0.000 | 0.000 | 746.400 | 1179.819 | 0.00000 | 1.00000 | 0.68216 | 0.00000 | 0.00000 | 1.00000 |
| 8 | 230.672 | 55.251 | 131.464 | 157.109 | 410.861 | 641.561 | 1626.919 | 0.68125 | 0.22048 | 0.49054 | 0.84740 | 0.70961 | 0.85954 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_B_s0_r4`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
