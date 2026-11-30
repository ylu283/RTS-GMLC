# methods_E_EMU_Balt_s4_r2 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 2,
acq qnehvi seed 20261408; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T21:32:26+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 117.624 | 0.000 | 156.898 | 138.866 | 480.478 | 746.400 | 1640.266 | 0.34738 | 0.00000 | 0.58544 | 0.74901 | 0.82984 | 1.00000 |
| 2 | 0.000 | 250.600 | 101.320 | 125.208 | 11.000 | 746.400 | 1234.529 | 0.00000 | 1.00000 | 0.37806 | 0.67534 | 0.01900 | 1.00000 |
| 3 | 193.027 | 62.192 | 148.809 | 128.417 | 505.322 | 746.400 | 1784.167 | 0.57008 | 0.24817 | 0.55526 | 0.69265 | 0.87275 | 1.00000 |
| 4 | 0.000 | 0.000 | 183.696 | 152.070 | 269.158 | 746.400 | 1351.323 | 0.00000 | 0.00000 | 0.68543 | 0.82023 | 0.46487 | 1.00000 |
| 5 | 0.000 | 250.600 | 79.378 | 107.316 | 579.000 | 746.400 | 1762.694 | 0.00000 | 1.00000 | 0.29618 | 0.57884 | 1.00000 | 1.00000 |
| 6 | 0.000 | 0.000 | 268.000 | 177.612 | 0.000 | 746.400 | 1192.011 | 0.00000 | 0.00000 | 1.00000 | 0.95799 | 0.00000 | 1.00000 |
| 7 | 0.000 | 0.000 | 119.246 | 129.387 | 579.000 | 746.400 | 1574.032 | 0.00000 | 0.00000 | 0.44495 | 0.69788 | 1.00000 | 1.00000 |
| 8 | 17.211 | 250.600 | 215.836 | 150.299 | 579.000 | 746.400 | 1959.347 | 0.05083 | 1.00000 | 0.80536 | 0.81067 | 1.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_EMU_Balt_s4_r2`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
