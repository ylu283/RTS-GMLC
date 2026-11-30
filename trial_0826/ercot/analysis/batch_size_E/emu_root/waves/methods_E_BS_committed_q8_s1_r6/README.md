# methods_E_BS_committed_q8_s1_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 1, round 6,
acq qnehvi seed 20261112; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T18:54:16+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.000 | 0.000 | 0.000 | 347.340 | 746.400 | 1093.740 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.59990 | 1.00000 |
| 2 | 163.831 | 250.600 | 215.349 | 185.400 | 579.000 | 746.400 | 2140.580 | 0.48385 | 1.00000 | 0.80354 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 167.970 | 160.266 | 141.559 | 579.000 | 746.400 | 2133.795 | 1.00000 | 0.67027 | 0.59801 | 0.76353 | 1.00000 | 1.00000 |
| 4 | 68.024 | 250.600 | 208.436 | 185.400 | 579.000 | 746.400 | 2037.860 | 0.20090 | 1.00000 | 0.77775 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 97.928 | 250.600 | 210.597 | 185.400 | 579.000 | 746.400 | 2069.925 | 0.28921 | 1.00000 | 0.78581 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 45.237 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 809.637 | 0.13360 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 7 | 139.743 | 250.600 | 213.562 | 185.400 | 579.000 | 746.400 | 2114.706 | 0.41271 | 1.00000 | 0.79687 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 0.000 | 0.000 | 268.000 | 185.400 | 0.000 | 746.400 | 1199.800 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 | 1.00000 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_committed_q8_s1_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
