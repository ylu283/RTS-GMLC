# FIGURES_77 — captions (prompt 77 §7)

All figures: matplotlib, vector pdf + 200-dpi png in `figs/`; bold axis labels and bold tick labels; every drawn array asserted finite and of the expected length before the plot call. Colours fixed by role: base_v3:1 black; the bus-120 design (a) blue; the bus-2/75 design (b) orange; six pro rata grey dashed; seed-null min–max envelope light grey, p05–p95 inner band grey. Sign convention: L252 export positive (export = −Flow, Flow positive 87 → 120). Baseline for every design-vs-base quantity: base_v3:1 (identity v3, no PEM). No dual y-axes.

## F1_P

F1 (P). Duration curves (value sorted descending vs hour rank 1–8,760) of pool curtailment (`curt_pool`, the V1-counted curtailment of the 10 pool units), the PEM stream (`pem_stream_total`, the D1 stream of the twins), L252 loading (|flow| / 700 MW; dotted red line = 0.99, the N4 threshold) and thermal dispatch. Runs: base_v3:1 (black), P2_800_b120 (bus 120) (blue), P2_800_b275 (bus 2/75) (orange), P2_800_all (six pro rata) (grey dashed). Units MW (hourly MW ≡ MWh).

## F3_P

F3 (P). Δ-series a − b with a = P2_800_b120 (bus 120) and b = P2_800_b275 (bus 2/75), both identity v3. Three panels: the Δ-series sorted descending (duration curve) for pool curtailment, total cost and thermal unit state transitions, each with the §4 seed-noise band (light grey = min–max envelope over the 48 oriented seed-pair series, the noise criterion; grey = p05–p95 inner band). Fourth panel: the cumulative difference of the L252 at-limit indicator (|flow| ≥ 693 MW) vs hour index, with the §4.3 null max |net count| = 39 as dashed lines (max hours that differ in a seed pair: 180). Units MW, $/h, transitions/h, hours.

## F4_P

F4 (P). Σ of the hourly Δ (design − base_v3:1) of V1 (`curt_nonpem_total`, GWh) and E1 (`total_cost`, M$) by bins defined on the base: `curt_bin` (base pool curtailment 0 / (0, 500] / (500, 2000] / > 2000 MW) and `l252_bin` (base |flow| / 700 < 0.8 / [0.8, 0.99) / ≥ 0.99). Blue = P2_800_b120 (bus 120), orange = P2_800_b275 (bus 2/75). Whiskers: the §4.6 mirrored seed null (bins on the subtrahend), thin = min–max of the 48 oriented bin sums, thick = p05–p95.

## F5_P

F5 (P). Two full Mon 00:00 – Sun 23:00 weeks of 2019 (51 candidates from 2019-01-07 to 2019-12-29): week 1 (left, Mon 2019-03-25) has the largest Σ|ΔV1(a − b)| of the 51, week 2 (right, Mon 2019-02-18) is the 26th. Rows: wind availability of the three bus-120 slate sites (solid) and of the three bus-2/75 slate sites (dashed), input data; pool curtailment (base black, a blue, b orange); PEM stream (a, b); L252 export / 700 (export positive, dotted red = 0.99); thermal dispatch. Same y-axes for the two weeks; units MW.

## F6_P

F6 (P). Left: the base's 5,426 L252 at-limit hours (|flow| ≥ 693 MW) classified per design as stay-pinned or unpinned, plus hours newly pinned outside that set (log scale); dashed = §4.3 seed-null max hours that differ (180). Right: Δ LMP spread (design − base; spread = load-weighted mean LMP − Knox City LMP) vs the design's PEM stream over the base at-limit hours, with the least-squares slope per design; the seed-null slope spread is [-0.0009, 0.0006] $/MWh per MW. Blue = P2_800_b120 (bus 120), orange = P2_800_b275 (bus 2/75). The T2 gate is closed (PTDF difference 0.0), so this panel is description.

## F1_U

F1 (U). Duration curves (value sorted descending vs hour rank 1–8,760) of pool curtailment (`curt_pool`, the V1-counted curtailment of the 10 pool units), the PEM stream (`pem_stream_total`, the D1 stream of the twins), L252 loading (|flow| / 700 MW; dotted red line = 0.99, the N4 threshold) and thermal dispatch. Runs: base_v3:1 (black), P2_500_270 (bus 120) (blue), P2_500_110_140 (bus 2) (orange). Units MW (hourly MW ≡ MWh).

## F3_U

F3 (U). Δ-series a − b with a = P2_500_270 (bus 120) and b = P2_500_110_140 (bus 2), both identity v3. Three panels: the Δ-series sorted descending (duration curve) for pool curtailment, total cost and thermal unit state transitions, each with the §4 seed-noise band (light grey = min–max envelope over the 48 oriented seed-pair series, the noise criterion; grey = p05–p95 inner band). Fourth panel: the cumulative difference of the L252 at-limit indicator (|flow| ≥ 693 MW) vs hour index, with the §4.3 null max |net count| = 39 as dashed lines (max hours that differ in a seed pair: 180). Units MW, $/h, transitions/h, hours.

## F4_U

F4 (U). Σ of the hourly Δ (design − base_v3:1) of V1 (`curt_nonpem_total`, GWh) and E1 (`total_cost`, M$) by bins defined on the base: `curt_bin` (base pool curtailment 0 / (0, 500] / (500, 2000] / > 2000 MW) and `l252_bin` (base |flow| / 700 < 0.8 / [0.8, 0.99) / ≥ 0.99). Blue = P2_500_270 (bus 120), orange = P2_500_110_140 (bus 2). Whiskers: the §4.6 mirrored seed null (bins on the subtrahend), thin = min–max of the 48 oriented bin sums, thick = p05–p95.

## F5_U

F5 (U). Two full Mon 00:00 – Sun 23:00 weeks of 2019 (51 candidates from 2019-01-07 to 2019-12-29): week 1 (left, Mon 2019-03-25) has the largest Σ|ΔV1(a − b)| of the 51, week 2 (right, Mon 2019-02-11) is the 26th. Rows: wind availability of the three bus-120 slate sites (solid) and of the three bus-2/75 slate sites (dashed), input data; pool curtailment (base black, a blue, b orange); PEM stream (a, b); L252 export / 700 (export positive, dotted red = 0.99); thermal dispatch. Same y-axes for the two weeks; units MW.

## F6_U

F6 (U). Left: the base's 5,426 L252 at-limit hours (|flow| ≥ 693 MW) classified per design as stay-pinned or unpinned, plus hours newly pinned outside that set (log scale); dashed = §4.3 seed-null max hours that differ (180). Right: Δ LMP spread (design − base; spread = load-weighted mean LMP − Knox City LMP) vs the design's PEM stream over the base at-limit hours, with the least-squares slope per design; the seed-null slope spread is [-0.0009, 0.0006] $/MWh per MW. Blue = P2_500_270 (bus 120), orange = P2_500_110_140 (bus 2). The T2 gate is closed (PTDF difference 0.0), so this panel is description.

## F1_B

F1 (B). Duration curves (value sorted descending vs hour rank 1–8,760) of pool curtailment (`curt_pool`, the V1-counted curtailment of the 10 pool units), the PEM stream (`pem_stream_total`, the D1 stream of the twins), L252 loading (|flow| / 700 MW; dotted red line = 0.99, the N4 threshold) and thermal dispatch. Runs: base_v3:1 (black), methods_E_qnehvi_s0_r1:3 (bus-120 share 0.79) (blue), methods_E_qnehviB_s0_r1:2 (bus-120 share 0.69) (orange). Units MW (hourly MW ≡ MWh).

## F3_B

F3 (B). Δ-series a − b with a = methods_E_qnehvi_s0_r1:3 (bus-120 share 0.79) and b = methods_E_qnehviB_s0_r1:2 (bus-120 share 0.69), both identity v3. Three panels: the Δ-series sorted descending (duration curve) for pool curtailment, total cost and thermal unit state transitions, each with the §4 seed-noise band (light grey = min–max envelope over the 48 oriented seed-pair series, the noise criterion; grey = p05–p95 inner band). Fourth panel: the cumulative difference of the L252 at-limit indicator (|flow| ≥ 693 MW) vs hour index, with the §4.3 null max |net count| = 39 as dashed lines (max hours that differ in a seed pair: 180). Units MW, $/h, transitions/h, hours.

## F4_B

F4 (B). Σ of the hourly Δ (design − base_v3:1) of V1 (`curt_nonpem_total`, GWh) and E1 (`total_cost`, M$) by bins defined on the base: `curt_bin` (base pool curtailment 0 / (0, 500] / (500, 2000] / > 2000 MW) and `l252_bin` (base |flow| / 700 < 0.8 / [0.8, 0.99) / ≥ 0.99). Blue = methods_E_qnehvi_s0_r1:3 (bus-120 share 0.79), orange = methods_E_qnehviB_s0_r1:2 (bus-120 share 0.69). Whiskers: the §4.6 mirrored seed null (bins on the subtrahend), thin = min–max of the 48 oriented bin sums, thick = p05–p95.

## F5_B

F5 (B). Two full Mon 00:00 – Sun 23:00 weeks of 2019 (51 candidates from 2019-01-07 to 2019-12-29): week 1 (left, Mon 2019-07-15) has the largest Σ|ΔV1(a − b)| of the 51, week 2 (right, Mon 2019-10-14) is the 26th. Rows: wind availability of the three bus-120 slate sites (solid) and of the three bus-2/75 slate sites (dashed), input data; pool curtailment (base black, a blue, b orange); PEM stream (a, b); L252 export / 700 (export positive, dotted red = 0.99); thermal dispatch. Same y-axes for the two weeks; units MW.

## F2

F2. Stream-split waterfall per design (each vs base_v3:1), one panel per contrast. For every design: the D1 stream (light), the part that relieved V1-counted pool curtailment (Σ relief_pool, solid = 'absorbed'), the part drawn from wind the base delivered (Σ displaced, hatched), the annual ΔV1 (design − base, dark) and Σ outside (dotted, with the ± B_V1^seed bar of 18,567 MWh in red). Exact identities: D1 = Σ relief_pool + Σ displaced and ΔV1 = −Σ relief_pool + Σ outside hold hour by hour (asserted). Units TWh.

## F7

F7. Lorenz (concentration) curves: cumulative share of Σ_h |Δ(h)| vs the share of hours, hours sorted by |Δ| descending (log x). Left V1 (`curt_nonpem_total`), right E1 (`total_cost`). Blue lines: the three contrasts' Δ(a − b) (P solid, U dashed, B dotted); grey: the 24 distinct seed-pair null curves; dotted red: the top 5 % of hours (438). A contrast curve above the null band means the annual difference is carried by fewer hours than seed chatter is.
