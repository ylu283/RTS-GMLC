# methods_E_BS_mmB_q8_s4_r6 — methods_E acquisition round (prompt 55; NOT submitted by the writer)

Arm `qnehvi`, seed_id 4, round 6,
acq qnehvi seed 20261412; bo-gp 60e6328236e745b3d34dc8cd704bb72888ae5d15; botorch
0.16.1; guardrail_mode monitor. Created 2026-11-30T19:04:56+00:00.

Rows are `oat_site = __ALL__` multi-site designs (contract 5): `mw_<site>` /
`u_<site>` at full precision, `pem_mw = sum mw`, `tier = bo`. The retrofit dict
`retrofit_gen_dict_<i>.json` lists every site with mw > 0 (a site at exactly 0
is ABSENT). Bid 40.0 $/MWh, full year from 01-01-2019.

| row | MW 110 | MW 140 | MW 146 | MW 163 | MW 270 | MW 274 | sum MW | u 110 | u 140 | u 146 | u 163 | u 270 | u 274 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 338.600 | 250.600 | 78.655 | 185.400 | 579.000 | 746.400 | 2178.655 | 1.00000 | 1.00000 | 0.29349 | 1.00000 | 1.00000 | 1.00000 |
| 2 | 0.000 | 250.600 | 35.772 | 185.400 | 579.000 | 746.400 | 1797.172 | 0.00000 | 1.00000 | 0.13348 | 1.00000 | 1.00000 | 1.00000 |
| 3 | 338.600 | 0.000 | 0.000 | 185.400 | 0.000 | 746.400 | 1270.400 | 1.00000 | 0.00000 | 0.00000 | 1.00000 | 0.00000 | 1.00000 |
| 4 | 0.000 | 250.600 | 239.598 | 185.400 | 579.000 | 746.400 | 2000.998 | 0.00000 | 1.00000 | 0.89402 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 134.456 | 0.000 | 0.000 | 185.400 | 579.000 | 0.000 | 898.856 | 0.39709 | 0.00000 | 0.00000 | 1.00000 | 1.00000 | 0.00000 |
| 6 | 115.073 | 192.786 | 264.951 | 177.327 | 513.526 | 161.467 | 1425.130 | 0.33985 | 0.76930 | 0.98862 | 0.95646 | 0.88692 | 0.21633 |
| 7 | 99.944 | 250.600 | 208.996 | 185.400 | 579.000 | 746.400 | 2070.340 | 0.29517 | 1.00000 | 0.77983 | 1.00000 | 1.00000 | 1.00000 |
| 8 | 120.944 | 213.885 | 9.899 | 31.446 | 473.257 | 61.302 | 910.733 | 0.35719 | 0.85349 | 0.03694 | 0.16961 | 0.81737 | 0.08213 |

Submission: Kay runs `bash analysis/methods_E/submit_ready_E.sh` on the CRC
login node (generic `methods_E_array.sh` + `methods_E_collect.sh`, `-v WAVE=methods_E_BS_mmB_q8_s4_r6`,
`-wd trial_0826/ercot/waves`, identity from `waves/GAP_DECISION.json` at run
time, every row `--full`, slim tables + `pool_full_metrics.json` + `COLLECTED`
committed, `*.csv.gz` left in storage). `predictions.csv` holds the pre-round
GP mean / total sd per objective (calibration gates C2 / C3 at grading).
