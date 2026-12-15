# NULL_77 — seed-noise null for hourly differences (prompt 77 §4)

Source: `noise_seed_E:1…16` (4 n0_E designs × Gurobi seeds 1–4; replicate_of n0_E:25 / 29 / 46 / 4; totals 797 / 1,083 / 1,324 / 1,463 MW); compact tables from `hourly_77/cache/`. For each design and each of the 12 ordered seed pairs (i ≠ j) the Δ-series x_i(h) − x_j(h) of ten signals: 48 oriented series per signal, sign-symmetric by construction. They are 24 distinct differences, dependent (the 6 pairs of one design span 3 dimensions), ≈ 12 effective.

## 1. Duration-curve bands

Each series sorted descending; at each rank min / p05 / p50 / p95 / max over the 48 series. The **min–max envelope is the noise criterion**; p05–p95 is the inner band drawn in grey. Files `null_duration_<signal>.csv` (plus the four per-design envelopes `min_q10 … max_q90`; chatter grows with T in `NOISE_SEED_E.md` fig_seed_chatter_sd).

| signal | envelope at rank 1 (max) | rank 438 (p95 / max) | rank 4,380 (p05 / p95) | rank 8,760 (min) |
|---|---|---|---|---|
| curt_nonpem_total | 2,002.1 | 20.1 / 22.0 | 0.00 / 0.00 | -2,002.1 |
| curt_pool | 443.6 | 16.3 / 18.8 | 0.00 / 0.00 | -443.6 |
| pem_stream_total | 1,040.3 | 23.1 / 23.4 | 0.00 / 0.00 | -1,040.3 |
| total_cost | 223,447.1 | 14,002.1 / 14,522.2 | 0.00 / 0.00 | -223,447.1 |
| var_cost | 129,467.6 | 9,858.8 / 10,557.1 | 0.00 / 0.00 | -129,467.6 |
| fixed_cost | 218,590.2 | 22,468.5 / 23,363.2 | 0.00 / 0.00 | -218,590.2 |
| thermal_mw | 1,856.2 | 57.9 / 60.1 | 0.00 / 0.00 | -1,856.2 |
| transitions | 11.0 | 2.0 / 2.0 | 0.00 / 0.00 | -11.0 |
| l252_export | 391.8 | 25.3 / 26.2 | 0.00 / 0.00 | -391.8 |
| lmp_spread | 87.2 | 3.1 / 3.2 | 0.00 / 0.00 | -87.2 |

## 2. `l252_at_limit` null (indicator; 24 distinct pairs)

Hours where the indicator differs: max 180 (median 156); net count Σ Δ: max |net| 39 (file `null_atlimit_77.csv`). These are the §4.3 null maxima used in §5.4 (ii) and Q4.

| design | pairs | hours differ (min–max) | net count (min–max) |
|---|---|---|---|
| q10 (n0_E:25) | 6 | 126–148 | -7–12 |
| q37 (n0_E:29) | 6 | 141–169 | -21–20 |
| q63 (n0_E:46) | 6 | 153–166 | -22–39 |
| q90 (n0_E:4) | 6 | 144–180 | -2–2 |

## 3. Annual check against B_j^seed (24 distinct pairs)

B_j^seed re-read from `analysis/noise_v3/ercot_noise_seed.json`: V1 18,566.8, E1 1,325,497.4, R4 276.1, N4 44.5.

| objective | signal | max annual |Δ| | max / B_j^seed |
|---|---|---|---|
| V1 | curt_nonpem_total | 14,785.2 | 0.796 |
| E1 | total_cost | 598,215.4 | 0.451 |
| R4 | transitions + OFF@h0 | 176.0 | 0.637 |
| N4 | l252_at_limit | 39.0 | 0.876 |

The max is ≤ 1 by construction of B_j^seed (max |Δ_seed| vs Seed 0 enters the bar); the seed-pair values here are seed-vs-seed, not seed-vs-Seed-0, and are reported as they come.

## 4. Concentration null (share of Σ_h |Δ(h)| in the 438 hours with the largest |Δ|; 24 values)

| signal | min | median | max |
|---|---|---|---|
| curt_nonpem_total | 0.707 | 0.757 | 0.828 |
| curt_pool | 0.700 | 0.738 | 0.833 |
| pem_stream_total | 0.797 | 0.849 | 0.912 |
| total_cost | 0.496 | 0.528 | 0.548 |
| var_cost | 0.327 | 0.345 | 0.372 |
| fixed_cost | 0.394 | 0.418 | 0.439 |
| thermal_mw | 0.596 | 0.626 | 0.649 |
| transitions | 0.298 | 0.306 | 0.316 |
| l252_export | 0.554 | 0.585 | 0.660 |
| lmp_spread | 0.678 | 0.705 | 0.736 |

## 5. Binned null (mirrors §5.2; bins on the subtrahend x_j)

Bins: `curt_bin` on x_j `curt_pool` ['0', '(0, 500]', '(500, 2000]', '> 2000']; `l252_bin` on x_j `l252_abs_frac` ['< 0.8', '[0.8, 0.99)', '>= 0.99']; `wind_bin` on `wind_avail_b120` / Σ pmax(163, 270, 274) with base quartile edges [0.1878, 0.3922, 0.7753] (wind availability is input data, identical across runs); `month`. Per bin the 48 oriented bin sums → min / p05 / p50 / p95 / max. Both orientations of each of the 24 distinct differences are used; because the bins follow the subtrahend, the two orientations fall in different bins and the band is not exactly symmetric. Files `null_bins_<kind>.csv`.

`curt_bin` band for V1 (`curt_nonpem_total`) and E1 (`total_cost`):

| bin | V1 min | V1 p05 | V1 p95 | V1 max | E1 min ($) | E1 p05 | E1 p95 | E1 max | hours (x_j mean) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | -7,247 | -5,641 | 8,240 | 10,110 | -969,493 | -530,788 | 996,072 | 1,192,877 | 6,066 |
| (0, 500] | -5,445 | -4,383 | 4,344 | 6,115 | -915,142 | -747,669 | 767,203 | 853,398 | 1,287 |
| (500, 2000] | -12,099 | -7,359 | 3,081 | 4,966 | -1,119,177 | -839,114 | 829,295 | 932,839 | 1,404 |
| > 2000 | -535 | -370 | 2 | 54 | -90,029 | -49,533 | 47,345 | 89,585 | 2 |

## 6. Caveats

The null comes from four PEM designs at 800–1,460 MW and one year, applied to contrasts at 500–2,100 MW. A seed pair is not a design pair. The base has no seed replicate (the noise_v3 exact copies are bit-identical), so the band measures two PEM runs of one design, not a no-PEM run against a PEM run.
