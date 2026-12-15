# Criterion (iv) at n = 60, arm B (PROVISIONAL)

Generated 2026-12-01T03:44:46+00:00 by `analysis/rts_rule_E/cv6_n60_B.py`. Zero simulation.

Note (prompt 76, 2026-12-15): the committed json moved on after this report. `committed_configs_trackB.json` now commits N4 to fit v3-S2 from the r3 proposal onward (prompt 75 §3.2 S2; see `remodel_75/PROMPT76.md`). The numbers below are the v2 state of 2026-12-01 and were not rerun.

## Data

- n = 60: the 48 n0_E starts (sobol 0..47) + the 12 rows of `waves/methods_E_qnehviB_s0_r1` (Y from `extracts/methods_E_qnehviB_s0_r1`).
- Loader: `acquire_E.Lane(root, arms_E.json, 'qnehvi_B', 0).accumulated(1)` — the real 54 loader, the track-B design space. The first 48 rows equal `gp_trackB.grading()` (asserted). `random_E` is not read.
- The 12 round-1 rows: none SUSPECT, none R1 violation (asserted).

## Method

- Criterion (iv) of the prompt-71 §9.3 rule: repeated 6-fold CV, 10 random partitions, `numpy default_rng(71)` (`gp_trackB.cv_partitions(60)`), 10 held out per fold, hyperparameters refit on each fold's 50 rows. Held-out z uses the noise-inclusive predictive sd (`gp.predict_t`).
- Pass: pooled cov95 >= 0.90 and pooled rms z in [0.7, 1.3].
- Fit definitions: the committed ones (R4 house; N4 v2; E1 v2 = control). Arm m52+std for all three.
- N4 diagnostic (`v2tight`): fit v2 with the lengthscale prior changed from LogNormal(loc = sqrt(2) + 0.5 ln 6 = 2.310, scale = sqrt(3)) to LogNormal(loc = 2.310 - ln 2 = 1.617, scale = sqrt(3)). Prior median 10.1 u -> 5.0 u; prior mean 45.2 u -> 22.6 u (halved). Noise prior, restarts, optimizer and the 15 restart initial draws are unchanged. Not a commit candidate.

## Result

| objective | fit | role | cov95 (n = 60) | rms z | fits converged | r1 cov95 (120 pts) | r1 rms z | r1 max abs z | r1 rows ever outside | n48 cov95 | n48 rms z | (iv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4 | house | committed | 0.8783 | 1.206 | n/a (Adam) | 0.792 | 1.499 | 3.84 | 6/12 | 0.865 | 1.327 | FAIL |
| N4 | v2 | committed | 0.8983 | 1.220 | 60/60 | 0.633 | 1.990 | 4.59 | 11/12 | 0.908 | 1.193 | FAIL |
| E1 | v2 | control | 0.8900 | 1.240 | 60/60 | 0.975 | 0.944 | 2.08 | 2/12 | — | — | FAIL |
| N4 | v2tight | diagnostic | 0.9000 | 1.196 | 60/60 | 0.642 | 1.943 | 4.54 | 11/12 | — | — | PASS |

Pass/fail (iv) at n = 60: R4 house FAIL (cov 0.878, rms z 1.21); N4 v2 FAIL (cov 0.898, rms z 1.22); E1 v2 FAIL (cov 0.890, rms z 1.24); N4 v2tight PASS (cov 0.900, rms z 1.20).

## Reading

| objective | fit | cov95 n0 rows (480 pts) | rms z n0 rows | cov95 r1 rows (120 pts) | rms z r1 rows | mean z r1 rows |
|---|---|---|---|---|---|---|
| R4 | house | 0.900 | 1.121 | 0.792 | 1.499 | +0.34 |
| N4 | v2 | 0.965 | 0.933 | 0.633 | 1.990 | +0.51 |
| E1 | v2 | 0.869 | 1.303 | 0.975 | 0.944 | -0.34 |
| N4 | v2tight | 0.965 | 0.918 | 0.642 | 1.943 | +0.48 |

- No committed definition passes (iv) at n = 60. R4 house fails on coverage (0.878; it also failed at n = 48, 0.865). N4 v2 fails on coverage (0.898 = 539/600; it passed at n = 48, 0.908). The E1 control also drops below 0.90 (0.890), so part of the shift is the harder fold geometry at n = 60 (10 held out, 50 trained) and not N4 alone.
- The 12 round-1 rows are the problem for N4 and R4, not the 48 starts. N4 v2 covers 0.965 of the n0 held-out points but only 0.633 of the r1 points (rms z 1.99, mean z +0.51: the GP trained on the other 50 rows under-predicts N4 at the qNEHVI proposals). 11 of the 12 r1 rows fall outside the band in at least one partition; r1 run_index 1 (u = (1, 0, 0.41, 1, 1, 1)) has z about -3.5 in every partition. R4 house: r1 coverage 0.792, rms z 1.50. E1 v2: the r1 rows are fine (0.975); its deficit is on the n0 rows.
- The N4 tighter-prior diagnostic does NOT recover coverage in a meaningful way: 0.9000 = 540/600 versus 539/600, a one-point difference, and it sits exactly on the 0.90 bar (one fewer covered point is a FAIL). The r1 rows stay outside (0.642, rms z 1.94). Halving the prior mean shortens the fitted lengthscales by 7-8 % per site (geomean 3.63 -> 3.37 u at n = 60) and moves the held-out z by < 0.2 for 99 % of the 600 points (max 0.92). The prior is not the cause.
- Lengthscales shorten from n = 48 to n = 60 for N4 (geomean 4.54 -> 3.63 u; every site; largest drop at site 140, 7.43 -> 5.32) and the inferred noise sd rises 5.1 -> 9.1 line-h (sigma_c 10.5). The 12 proposals sit in a region (u_274 = 1, u_140 = 0, u_163 mostly 1) that the 48 Sobol starts cover thinly; the model is adjusting to them. R4 house lengthscales move < 0.2 u per site (geomean 0.99 -> 1.04).
- LOO at n = 60 (full fit, closed form) is in band for all four cases (55-56/60, rms z 1.03-1.05); the (iv) failures appear only when 10 rows are held out at once.

## Lengthscales (u units, per site), full fit at n = 48 vs n = 60

| objective | fit | n | 110 | 140 | 146 | 163 | 270 | 274 | geomean | noise sd (raw) | converged | LOO cov95 | LOO rms z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R4 | house | 48 | 0.910 | 1.305 | 1.049 | 1.323 | 0.788 | 0.708 | 0.986 | 55.83 | n/a | 44/48 | 1.009 |
| R4 | house | 60 | 0.976 | 1.304 | 0.908 | 1.511 | 0.878 | 0.821 | 1.039 | 61.87 | n/a | 55/60 | 1.050 |
| N4 | v2 | 48 | 5.451 | 7.427 | 5.294 | 6.011 | 2.504 | 2.701 | 4.536 | 5.089 | True (13/16) | 47/48 | 0.879 |
| N4 | v2 | 60 | 4.693 | 5.316 | 3.720 | 4.753 | 2.109 | 2.446 | 3.627 | 9.112 | True (14/16) | 56/60 | 1.041 |
| E1 | v2 | 48 | 2.751 | 3.588 | 4.305 | 4.331 | 2.094 | 1.414 | 2.858 | 1.908e+05 | True (12/16) | 45/48 | 0.916 |
| E1 | v2 | 60 | 3.174 | 4.297 | 4.109 | 4.432 | 2.427 | 1.633 | 3.154 | 1.949e+05 | True (16/16) | 56/60 | 1.033 |
| N4 | v2tight | 48 | 5.084 | 6.925 | 4.960 | 5.678 | 2.382 | 2.542 | 4.263 | 5.076 | True (12/16) | 47/48 | 0.869 |
| N4 | v2tight | 60 | 4.319 | 4.947 | 3.447 | 4.420 | 1.964 | 2.283 | 3.368 | 8.201 | True (13/16) | 56/60 | 1.031 |

The n = 48 refits reproduce the committed json lengthscales (max relative difference 2.32e-05).

## Files

- `cv6_n60_B.csv` — one row per objective x fit (this table + lengthscales).
- `cv6_n60_B_points.csv` — every held-out point (600 per objective x fit; `is_r1` marks the 12 round-1 rows).
- `figs/fig_cv6_n60_B.png` — coverage and rms z per case (pooled, per partition, r1-only), and the z of the 12 r1 rows.
