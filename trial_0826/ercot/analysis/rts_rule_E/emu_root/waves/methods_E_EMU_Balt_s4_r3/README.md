# methods_E_EMU_Balt_s4_r3 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 3,
acq qnehvi seed 20261409; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:32:56+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 241.278 | 224.870 | 23.807 | 60.856 | 324.555 | 746.400 | 1621.766 | 0.71258 | 0.89732 | 0.08883 | 0.32824 | 0.56054 | 1.00000 |
| 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 746.400 | 746.400 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 1.00000 |
| 3 | 0.000 | 250.600 | 0.000 | 88.178 | 0.000 | 746.400 | 1085.178 | 0.00000 | 1.00000 | 0.00000 | 0.47561 | 0.00000 | 1.00000 |
| 4 | 290.638 | 172.176 | 84.216 | 92.083 | 423.755 | 746.400 | 1809.268 | 0.85835 | 0.68705 | 0.31424 | 0.49667 | 0.73187 | 1.00000 |
| 5 | 147.729 | 250.600 | 19.393 | 65.724 | 154.117 | 746.400 | 1383.963 | 0.43629 | 1.00000 | 0.07236 | 0.35450 | 0.26618 | 1.00000 |
| 6 | 0.000 | 250.600 | 58.122 | 123.941 | 130.361 | 746.400 | 1309.425 | 0.00000 | 1.00000 | 0.21687 | 0.66851 | 0.22515 | 1.00000 |
| 7 | 338.600 | 223.939 | 105.902 | 104.068 | 579.000 | 746.400 | 2097.908 | 1.00000 | 0.89361 | 0.39516 | 0.56131 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 0.000 | 83.377 | 579.000 | 0.000 | 662.377 | 0.00000 | 0.00000 | 0.00000 | 0.44971 | 1.00000 | 0.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s4_r3`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
