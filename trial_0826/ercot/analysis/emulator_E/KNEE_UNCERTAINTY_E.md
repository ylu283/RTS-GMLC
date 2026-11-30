# EMULATOR — knee point of the fronts and GP uncertainty maps (prompt 68, 2026-11-30)

**EMULATOR. These are figures for the overnight process report, not results.** No PCM ran. No CRC job ran. Nothing here enters a ledger, the plan or a decision row. "Truth" means the posterior mean of the two committed GPs (V1 house fit, E1 fit v2; `committed_configs.json`, tx123 3daa372), the same truth prompt 66 used. The real n0_E values were read only through `analysis.ercot_gp.ercot_gp_loader.load`; `random_E` was not read.

## 0. Answer in one minute

1. **The knee is one vertex, on every front.** K1 (max distance to the extremes chord) lands on u = (0, 1, 0, 1, 1, 1): sites 140 + 163 + 270 + 274 at pmax (1,761 MW), sites 110 and 146 absent. f = 1.7111 TWh, $8,125.5M. The five s0 lanes, the r0 plug-in front and the best-known front agree to 1e-13 B. On the chain (110 → 146 → 140 → 270/274 → ...) this is the last point before site 140 starts to leave.
2. **K2 (closest to utopia) sits 2–3 chain steps further down,** at 140 fractional (0.07–0.24) or absent: 1.93–2.04 TWh, $8,116.7–8,120.3M. Lane 4, the plug-in and the best-known K2 are the vertex 163 + 270 + 274 (1,511 MW). K1 and K2 differ by 11.5–17.5 B in V1 and 2.8–4.7 B in E1.
3. **The GP is extrapolating at the knee and along the whole front, in B units.** Latent sd at the K1 knee: V1 4.6 B, E1 3.0 B. Median latent sd on the lane-front designs: V1 4.7 B, E1 2.7 B. Inside the training hull the medians are 0.7 B (V1) and 0.5 B (E1). At u = 0 (the E1 optimum) the E1 latent sd is 3.7 B = $6.9M, the largest of all 64 vertices; the "$38M below the data" claim carries a one-sd band of ±$6.9M.
4. **The two fits differ in what their noise says.** V1 (house) infers a noise sd of 0.93 B, 4.0 × σ_c; the observation sd exceeds 1 B at every Sobol point. E1 (v2) infers 0.10 B, 0.61 × σ_c; 31 % of Sobol points have latent sd > 1 B, 80 % for V1.
5. **No number in `EMULATOR_BO.md` section A contradicts these files.** Two statements in prompt 68 §0 and in `EMULATOR_BO.md` §B.0 / §1 are house-block or shorthand values; see §3.

## 1. Knee point (`knee_E.py`; `figs/fig_knee_committed.png`)

### 1.1 Inputs and rule

- R from `waves/n0_E/landing_R.json`: V1 3,977,491.39 MWh, E1 $8,163,727,647.92 (asserted equal to the emulator's R).
- B_j: V1 18,739 MWh, E1 $1,862,000 (`emulator_E.B`, asserted within 1e-3 of `analysis/pool/pool_ed1b_v2.csv` B_j: 18,739.14 / 1,861,892.79).
- Site order 110, 140, 146, 163, 270, 274; pmax 338.6 / 250.6 / 268.0 / 185.4 / 579.0 / 746.4 MW (`waves/design_space_E_2026-11-24.json`).
- Fronts: (a) best-known front = `EMU_extras_committed.json` `best_known.front` (233 points, f only); (b) lane k = the non-dominated set (true f) of the 32 designs of s0 lane k (`waves/methods_E_EMU_committed_s0_s<k>_r<1-4>/`; `f_V1`, `f_E1` asserted equal to `true_f(u)` to 2e-6); (c) plug-in = `plugin_front_u` (61 designs) re-evaluated with the truth, then the non-dominated subset (4 designs are dominated under the truth).
- Clip: keep f_V1 < R_V1 and f_E1 < R_E1. Best-known 28 of 233 clipped, plug-in 14 of 57 clipped, lanes 0 of 25–28 clipped.
- K1: normalize each objective on the clipped front to [0, 1]; the extremes are (0, 1) and (1, 0); K1 = the point with the largest signed perpendicular distance to the chord x + y = 1 (toward utopia). K2 = the point closest to (0, 0) in the normalized space. Slope = ΔE1 / ΔV1 between the knee's two neighbours on the V1-sorted front ($ per MWh = $M per TWh).
- Every number below is in `knee_E_committed.csv` (knees), `knee_E_fronts_committed.csv` (every front point, flags), `knee_E_stability_committed.csv`, `knee_E_corners_committed.csv`. `knee_E.py fig` recomputes all of them from the wave tables and asserts equality before it draws.

### 1.2 Knee table

| front | n raw | dominated removed | clipped (outside R) | n front | knee | # on front | f_V1 (TWh) | f_E1 ($M) | x_V1 | x_E1 | d (K1 chord / K2 utopia) | slope dE1/dV1 ($M per TWh) | u (110/140/146/163/270/274) | MW (110/140/146/163/270/274) | sites at 1 | at 0 | fractional |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| best_known | 233 | 0 | 28 | 205 | K1 | 114 | 1.7111 | 8125.51 | 0.208 | 0.548 | 0.1723 | -24.67 | - | - | - | - | - |
| best_known | 233 | 0 | 28 | 205 | K2 | 141 | 2.0383 | 8116.71 | 0.326 | 0.439 | 0.5471 | -23.35 | - | - | - | - | - |
| lane0 | 32 | 7 | 0 | 25 | K1 | 11 | 1.7111 | 8125.51 | 0.250 | 0.525 | 0.1590 | -20.10 | 0.000/1.000/0.000/1.000/1.000/1.000 | 0/251/0/185/579/746 (sum 1761) | 140+163+270+274 | 110+146 | - |
| lane0 | 32 | 7 | 0 | 25 | K2 | 13 | 1.9271 | 8120.33 | 0.346 | 0.456 | 0.5724 | -34.27 | 0.000/0.244/0.000/1.000/1.000/1.000 | 0/61/0/185/579/746 (sum 1572) | 163+270+274 | 110+146 | 140=0.244 |
| lane1 | 32 | 7 | 0 | 25 | K1 | 10 | 1.7111 | 8125.51 | 0.209 | 0.552 | 0.1689 | -27.28 | 0.000/1.000/0.000/1.000/1.000/1.000 | 0/251/0/185/579/746 (sum 1761) | 140+163+270+274 | 110+146 | - |
| lane1 | 32 | 7 | 0 | 25 | K2 | 12 | 2.0007 | 8117.98 | 0.319 | 0.455 | 0.5553 | -23.59 | 0.000/0.079/0.000/1.000/1.000/1.000 | 0/20/0/185/579/746 (sum 1531) | 163+270+274 | 110+146 | 140=0.079 |
| lane2 | 32 | 5 | 0 | 27 | K1 | 11 | 1.7111 | 8125.51 | 0.242 | 0.539 | 0.1548 | -27.31 | 0.000/1.000/0.000/1.000/1.000/1.000 | 0/251/0/185/579/746 (sum 1761) | 140+163+270+274 | 110+146 | - |
| lane2 | 32 | 5 | 0 | 27 | K2 | 13 | 1.9918 | 8118.28 | 0.365 | 0.443 | 0.5744 | -23.59 | 0.000/0.098/0.000/1.000/1.000/1.000 | 0/25/0/185/579/746 (sum 1535) | 163+270+274 | 110+146 | 140=0.098 |
| lane3 | 32 | 7 | 0 | 25 | K1 | 9 | 1.7111 | 8125.51 | 0.245 | 0.535 | 0.1559 | -16.45 | 0.000/1.000/0.000/1.000/1.000/1.000 | 0/251/0/185/579/746 (sum 1761) | 140+163+270+274 | 110+146 | - |
| lane3 | 32 | 7 | 0 | 25 | K2 | 12 | 2.0053 | 8117.83 | 0.374 | 0.434 | 0.5725 | -28.77 | 0.000/0.069/0.000/1.000/1.000/1.000 | 0/17/0/185/579/746 (sum 1528) | 163+270+274 | 110+146 | 140=0.069 |
| lane4 | 32 | 4 | 0 | 28 | K1 | 10 | 1.7111 | 8125.51 | 0.212 | 0.535 | 0.1788 | -28.34 | 0.000/1.000/0.000/1.000/1.000/1.000 | 0/251/0/185/579/746 (sum 1761) | 140+163+270+274 | 110+146 | - |
| lane4 | 32 | 4 | 0 | 28 | K2 | 14 | 2.0383 | 8116.71 | 0.336 | 0.424 | 0.5414 | -32.58 | 0.000/0.000/0.000/1.000/1.000/1.000 | 0/0/0/185/579/746 (sum 1511) | 163+270+274 | 110+140+146 | - |
| plugin | 61 | 4 | 14 | 43 | K1 | 20 | 1.7111 | 8125.51 | 0.206 | 0.543 | 0.1777 | -8.43 | 0.000/1.000/0.000/1.000/1.000/1.000 | 0/251/0/185/579/746 (sum 1761) | 140+163+270+274 | 110+146 | - |
| plugin | 61 | 4 | 14 | 43 | K2 | 26 | 2.0383 | 8116.71 | 0.324 | 0.435 | 0.5425 | -28.45 | 0.000/0.000/0.000/1.000/1.000/1.000 | 0/0/0/185/579/746 (sum 1511) | 163+270+274 | 110+140+146 | - |

Reading. "# on front" counts from the low-V1 end (0) of the clipped, V1-sorted front. The slope depends on the neighbour spacing: the plug-in front has two neighbours very close to the knee (slope −8.4 $M/TWh), the lanes have coarser neighbours (−16 to −28). Across the knee the front turns from ≈ −81 $M/TWh (median segment slope over the first quarter of the chain, the all-PEM end; best-known and lane 0 agree) to −18 to −28 $M/TWh (last quarter, the low-E1 end); the K1 point is where site 140 stops being worth its energy at the emulator's price. This is the emulator's trade-off, not ERCOT's.

### 1.3 Stability

| stability item | value | note |
|---|---|---|
| K1 across lanes 0-4: max pairwise \|du\| | 0 | lanes 0 vs 0 |
| K1 across lanes 0-4: all exact vertices | 1 | V+V+V+V+V (V = vertex, f = fractional) |
| K1 across lanes 0-4: the same vertex | 1 |  |
| K1 across lanes 0-4: max \|df_V1\| / B_V1 | 0 |  |
| K1 across lanes 0-4: max \|df_E1\| / B_E1 | 0 |  |
| K2 across lanes 0-4: max pairwise \|du\| | 0.2436 | lanes 0 vs 4 |
| lane0: \|u(K1) - u(K2)\| | 0.7564 | df (K1 - K2) in B: V1 -11.52, E1 +2.78 |
| lane1: \|u(K1) - u(K2)\| | 0.9212 | df (K1 - K2) in B: V1 -15.46, E1 +4.04 |
| lane2: \|u(K1) - u(K2)\| | 0.9018 | df (K1 - K2) in B: V1 -14.98, E1 +3.88 |
| lane3: \|u(K1) - u(K2)\| | 0.9308 | df (K1 - K2) in B: V1 -15.70, E1 +4.12 |
| lane4: \|u(K1) - u(K2)\| | 1 | df (K1 - K2) in B: V1 -17.46, E1 +4.72 |
| plug-in K1 vs lane K1: min \|du\| | 0 | lane 0 |
| plug-in K1 vs lane K1: max \|du\| | 0 | lane 0 |
| plug-in K1 vs lane K1: max \|df_V1\| / B_V1 | 1.739e-13 |  |
| plug-in K1 vs lane K1: max \|df_E1\| / B_E1 | 5.122e-13 |  |
| best-known K1 vs lane K1: max \|df_V1\| / B_V1 | 1.739e-13 |  |
| best-known K1 vs lane K1: max \|df_E1\| / B_E1 | 5.122e-13 |  |

Reading. Every lane evaluated the vertex (0, 1, 0, 1, 1, 1) (it is one of the cross-lane duplicate vertices of EMULATOR_BO.md §A.4), so the K1 knee is the same design, not a nearby one. K1 is stable because the front has one clear corner. K2 is less stable (0.24 in u across lanes) because the normalized front is flat near (0.35, 0.45) and the K2 point depends on which fractional-140 designs a lane happened to evaluate. The plug-in GP (the r0 start-set fit) already puts its knee on the same vertex: the knee is a property of the committed GP, not of the BO rounds.

### 1.4 Out-of-box single-objective optima (committed truth)

| point | u (110/140/146/163/270/274) | f_V1 (TWh) | f_E1 ($M) | inside R |
|---|---|---|---|---|
| opt_V1 | 1.000/0.980/1.000/0.763/1.000/0.967 | 1.0473 | 8171.52 | False |
| opt_E1 | 0.000/0.000/0.000/0.000/0.000/0.000 | 5.2535 | 8069.55 | False |
| u_all_ones | 1.000/1.000/1.000/1.000/1.000/1.000 | 1.0669 | 8171.23 | False |
| u_all_zeros | 0.000/0.000/0.000/0.000/0.000/0.000 | 5.2535 | 8069.55 | False |

Both optima lie outside the R box (plan AMENDMENT 2026-11-24b; EMULATOR_BO.md §A). The V1 optimum is a box face (163 at 0.76, 274 at 0.97), not the all-ones vertex; f(all ones) is 1.04 B above f*(V1).

### 1.5 Figure

![knee](figs/fig_knee_committed.png)

Caption. Left: objective space (V1 TWh × E1 $M), emulator truth. Grey = the best-known front (233 points; hollow circles = the 28 outside R); thin coloured = the five s0 lane fronts (25–28 points each, none clipped); filled circles = K1 knees, hollow squares = K2 knees (one per lane); black star / hollow star = the r0 plug-in K1 / K2; hollow diamond = the best-known K1. All seven K1 knees coincide. Red dashed lines and square = the R corner. Crosses = the single-objective optima, both outside R. Right: PEM MW at the K1 knee per station (five lanes + plug-in, all identical) with pmax as the hollow outline. Bold axis labels and tick values; every plotted number was asserted against the csvs before drawing.

Regenerate: `make -f analysis/emulator_E/Makefile knee` (= `$PY analysis/emulator_E/knee_E.py all`). Tests: `make -f analysis/emulator_E/Makefile test` (`test_knee_E.py`: K1/K2 on a known convex arc, scale invariance, an asymmetric front, clipping, sorting, slope, chain labels; 7 tests).

## 2. GP uncertainty (`analysis/ercot_gp/gp_uncertainty_E.py`; `analysis/ercot_gp/figs/fig_gp_uncertainty_committed.png`)

### 2.1 The two GPs

The script rebuilds both GPs by the code path `emulator_E.fit_emulator(truth="committed")` uses: V1 = `ercot_gp_status.fit` (D-1025 FlexGP, Adam 700 steps, float32, `torch.manual_seed(0)`, floor 1e-9); E1 = `ercot_gp_partb.FitV2` (MAP, L-BFGS-B, 16 restarts, σ_c prior; converged, mode gap 52.9 nats). Training rows = the 48 grading rows of n0_E (sobol_index < 48) through the real loader, asserted equal to the start set recorded in `emulator_E_params_committed.json`.

| objective | fit | ARD lengthscales (u; 110/140/146/163/270/274) | outputscale sd | noise sd (raw) | max rel diff vs emulator_E_params_committed.json | vs committed_configs.json | mean vs true_f (max abs, 64 vertices) |
|---|---|---|---|---|---|---|---|
| V1 | house (rbf+std) | 1.8501 / 1.9054 / 1.8491 / 1.9502 / 1.4780 / 1.2010 | 759011 | 17368.5 | 0.0e+00 | 3.1e-06 | 14.4 |
| E1 | v2 (m52+std) | 2.7511 / 3.5880 / 4.3050 / 4.3311 / 2.0938 / 1.4138 | 4.11681e+07 | 190824 | 0.0e+00 | 7.4e-05 | 4.77e-06 |

The refit reproduces the frozen emulator hyperparameters exactly and the committed record to ≤ 7.4e-5 relative. The LOO metrics equal the committed record (V1 cov95 47/48, RMSE 30,633 MWh; E1 45/48, RMSE $1.956M). The posterior mean equals `true_f` to 14 MWh (V1, float32) and $5e-6 (E1). Float32 caveat: the V1 house fit is bit-identical across processes, but the second fit inside one process differs by 1.4e-6 in lengthscale, 24 MWh in the mean and 0.17 % in the latent sd (E1, float64, is bit-identical). The assert-before-draw therefore allows 5e-3 relative on V1 columns (1e-6 on E1); the csvs are the first-fit values, which equal the frozen truth.

Two sds, both in original units and divided by B_j: the **latent sd** (sd of f(u), no noise term; `ercot_gp_status.latent_sd_t`) and the **observation sd** (sd of y = f + ε; `gp.predict_t`). The script asserts obs sd² = latent sd² + noise sd² at every site. Panels (a)–(e) show the latent sd. Panel (f) shows the LOO predictive sd (noise-inclusive, the closed form of 54's `loo_nlpd`). Both sds are in `gp_uncertainty_E.csv`.

Sites: Sobol 2^12 (scrambled, seed 6868) in [0, 1]^6; the 64 box vertices; the 48 training designs; the 130 lane-front designs of §1 (five lanes, in-box, with u); the K1 knees; u = 0 and u = 1. "In hull" = a convex combination of the 48 training designs (LP feasibility); 296 of 4,096 Sobol points are inside.

### 2.2 Uncertainty table

| objective | fit | sigma_c / B | fitted noise sd / B | median latent sd / B: Sobol 2^12 | in hull (n) | out of hull | 64 vertices (max) | five K1 knees | u = 0 | u = 1 | training designs | lane-front designs | Sobol with latent sd/B > 1 | Sobol with obs sd/B > 1 | LOO cov95 | LOO rms z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V1 | house | 0.234 | 0.927 | 1.407 | 0.723 (296) | 1.463 | 5.060 (6.689) | 4.621 | 6.445 | 6.403 | 0.838 | 4.748 | 80.2 % | 100.0 % | 47/48 | 0.67 |
| E1 | v2 | 0.168 | 0.102 | 0.828 | 0.506 (296) | 0.859 | 3.066 (3.714) | 3.034 | 3.714 | 3.421 | 0.102 | 2.746 | 31.4 % | 31.9 % | 45/48 | 0.92 |

What each row means for the first real round (where the GP extrapolates, in B units):

- **σ_c / B.** The measured chatter is 0.23 B (V1) and 0.17 B (E1): a replicate resolves a quarter of a bar. Any GP band wider than this is model uncertainty, not noise.
- **Fitted noise sd / B.** V1 (house) sets its noise at 0.93 B, 4.0 × σ_c; its observation sd is above 1 B everywhere, so a single V1 observation can never be "inside one B" of the prediction by the GP's own account. E1 (v2) sets 0.10 B, 0.61 × σ_c: the v2 fit trusts single observations more than the chatter warrants (the under-estimated-noise mechanism of EMULATOR_BO.md §A.3).
- **Median latent sd over Sobol.** 1.4 B (V1) and 0.8 B (E1) at a typical interior point: the model is a one-bar model over the box.
- **In hull vs out of hull.** Inside the data hull the latent sd is 0.7 B (V1) and 0.5 B (E1); outside it doubles. The 48 Sobol starts cover 7 % of the box by hull; every BO proposal to date was outside it (EMULATOR_BO.md §4.2).
- **64 vertices.** Median 5.1 B (V1, max 6.7) and 3.1 B (E1, max 3.7). BO goes to vertices (r1 52 % exact vertices); the first round's bands there are 3–7 B wide per sd.
- **Five K1 knees.** The knee is a vertex: latent sd 4.6 B (V1) and 3.0 B (E1). The knee's position on the real front is a model claim with a ± 4.6 B / ± 3.0 B one-sd band.
- **u = 0 and u = 1.** The E1 optimum u = 0 has the largest E1 latent sd of any vertex (3.7 B = $6.9M); the V1 corner has 6.4 B (V1) = 120 GWh. The "20.5 B below the lowest observed E1" extrapolation is a 5.5-sd claim by the GP's own band.
- **Training designs.** Latent sd 0.84 B (V1) and 0.10 B (E1) at the data: E1 v2 fits its 48 points to one tenth of a bar; V1 house keeps a near-one-bar band even at the data (noise-dominated).
- **Lane-front designs.** Median 4.7 B (V1) and 2.7 B (E1): the emulated fronts live where the model is least certain. The 25–28 front points of each lane are at 2.4–6.0 B (V1) and 1.3–3.4 B (E1).
- **Fraction of Sobol with sd/B > 1.** 80 % (V1) and 31 % (E1) of the box has a latent one-sd band wider than one bar; with the noise, 100 % for V1. The first real round cannot resolve a one-bar V1 difference anywhere in the box.
- **LOO.** V1 cov95 47/48 with rms z 0.67 (bands wide); E1 45/48 with rms z 0.92 (bands about right). Both equal the committed record.

### 2.3 Along the lane-0 chain (panel e)

| lane-0 chain # | u (110/140/146/163/270/274) | dist to data | V1 latent sd / B | E1 latent sd / B |
|---|---|---|---|---|
| 0 | 0.59/1.00/0.75/0.97/1.00/1.00 | 0.800 | 4.85 | 2.66 |
| 1 | 0.51/1.00/0.71/1.00/1.00/1.00 | 0.779 | 4.82 | 2.67 |
| 2 | 0.38/1.00/0.72/1.00/1.00/1.00 | 0.701 | 4.80 | 2.68 |
| 3 | 0.23/1.00/0.80/1.00/1.00/1.00 | 0.638 | 4.90 | 2.76 |
| 4 | 0.20/1.00/0.69/1.00/1.00/1.00 | 0.632 | 4.74 | 2.73 |
| 5 | 0.11/1.00/0.70/1.00/1.00/1.00 | 0.613 | 4.78 | 2.79 |
| 6 | 0.04/1.00/0.67/1.00/1.00/1.00 | 0.613 | 4.80 | 2.85 |
| 7 | 0.00/1.00/0.60/1.00/1.00/1.00 | 0.632 | 4.77 | 2.89 |
| 8 | 0.00/1.00/0.43/1.00/1.00/1.00 | 0.669 | 4.65 | 2.87 |
| 9 | 0.00/1.00/0.27/1.00/1.00/1.00 | 0.593 | 4.57 | 2.90 |
| 10 | 0.00/1.00/0.13/1.00/1.00/1.00 | 0.552 | 4.55 | 2.95 |
| 11 | 0.00/1.00/0.00/1.00/1.00/1.00 | 0.544 | 4.62 | 3.03 |
| 12 | 0.00/1.00/0.00/0.30/1.00/1.00 | 0.734 | 4.42 | 2.78 |
| 13 | 0.00/0.24/0.00/1.00/1.00/1.00 | 0.431 | 2.50 | 1.54 |
| 14 | 0.00/0.00/0.00/1.00/1.00/0.94 | 0.391 | 2.50 | 1.25 |
| 15 | 0.00/0.00/0.00/1.00/1.00/0.70 | 0.464 | 2.65 | 1.56 |
| 16 | 0.00/0.00/0.00/1.00/0.42/1.00 | 0.610 | 4.01 | 2.01 |
| 17 | 0.00/1.00/0.00/1.00/0.00/1.00 | 0.673 | 5.09 | 3.11 |
| 18 | 1.00/0.00/0.00/1.00/1.00/0.00 | 0.706 | 5.02 | 3.06 |
| 19 | 0.00/0.22/0.00/1.00/0.00/1.00 | 0.788 | 5.42 | 3.05 |
| 20 | 0.00/1.00/0.00/1.00/1.00/0.00 | 0.809 | 5.70 | 3.38 |
| 21 | 0.00/0.00/0.00/1.00/0.00/1.00 | 0.817 | 5.99 | 3.30 |
| 22 | 0.28/0.00/0.00/1.00/1.00/0.00 | 0.617 | 3.76 | 2.06 |
| 23 | 0.00/0.00/0.00/0.00/0.00/1.00 | 0.735 | 5.63 | 3.37 |
| 24 | 0.05/0.00/0.00/1.00/1.00/0.00 | 0.706 | 4.56 | 2.51 |

Reading. The K1 knee (#11) sits on the 4.6 / 3.0 B plateau of the all-at-1 faces. The sd drops to 2.5 / 1.3 B at #13–15 (140 fractional, 274 fractional, 163 + 270 at 1): those designs are 0.39–0.46 from the nearest start point, the vertices 0.54–0.82. The K2 knees sit in this dip. The low-E1 end (#17–23: 270 or 274 alone with 163) is the least certain part of the front, 5–6 B (V1) and 3.0–3.4 B (E1).

### 2.4 Figure

![uncertainty](../ercot_gp/figs/fig_gp_uncertainty_committed.png)

Caption. (a, b) Latent sd / B_j against the Euclidean distance (u) to the nearest training design: Sobol 2^12 cloud (grey), the 48 training designs (green triangles, at distance 0), the 130 lane-front designs (blue), the 64 vertices (crosses), the K1 knee (star), u = 0 (red square) and u = 1 (red diamond). Dashed red = 1 B; dotted purple = the fitted noise sd / B. (c, d) Latent sd / B over (u_270, u_274) with u_110 = 0, u_140 = 1, u_146 = 0, u_163 = 1 (the lane-0 K1 knee), 41 × 41 grid, one colour scale 0–5.70 for both objectives; white dots = the training designs projected onto (u_270, u_274); star = the knee at (1, 1). (e) Latent sd / B along the lane-0 front chain, from the low-V1 end (#0) to the low-E1 end (#24); K1 at #11 (gold), K2 at #13 (dashed). (f) LOO predictive sd / B against |LOO residual| / B for the 48 training designs, both objectives, with the |resid| = sd and |resid| = 1.96 sd lines. Bold axis labels and tick values; every plotted number was asserted against the csvs (which the script recomputes from a fresh refit) before drawing.

Regenerate: `make -f analysis/emulator_E/Makefile uncertainty` (= `knee_E.py compute`, then `$PY analysis/ercot_gp/gp_uncertainty_E.py all`).

## 3. Checks against `EMULATOR_BO.md` (flagged, not reconciled)

1. **Section A numbers: consistent.** f*(V1) 1.047 TWh at u* = (1, 0.98, 1, 0.76, 1, 0.97); f*(E1) $8,069.6M at u = 0; E1 lengthscales 2.75 / 3.59 / 4.31 / 4.33 / 2.09 / 1.41; "u = 0 lies 0.34 lengthscales from the nearest start point" (recomputed 0.337 with the E1 lengthscales); best-known front HV 1.5285e14 (not touched); LOO cov95 47 / 45 of 48.
2. **Prompt 68 §0 and `EMULATOR_BO.md` §B.0 "Limits of this test": house-block values, not committed ones.** §B.0 says "V1-corner E1 $8,166.9M > R_E1; E1-corner V1 5.21 TWh > R_V1". On the committed truth the V1 optimum has E1 $8,171.5M and the E1 optimum has V1 5.2535 TWh (table 1.4). Prompt 68 §0 repeats $8,166.9M and 5.25 TWh as facts of the committed truth; the first is the house value. Section A of `EMULATOR_BO.md` never restates these corner values, so the md itself is not wrong; the prompt's fact is. The conclusion (both optima outside R) holds on both truths.
3. **"u = 1" is shorthand.** Prompt 68 §0 and `EMULATOR_BO.md` §1 ("f*(V1) = 1.047 TWh at the all-PEM corner") name the all-ones vertex. The V1 optimum is a box face with 163 at 0.76 and 274 at 0.97; f(all ones) = 1.0669 TWh is 1.04 B above f*. The figure draws the optimum, not the vertex, and lists both in table 1.4.
4. **The r0 plug-in front contains 4 designs that are dominated under the truth** (61 → 57); `EMULATOR_BO.md` §A.4 counts the plug-in front as 61 designs under the r0 posterior mean. Not a contradiction; stated so the "61" and "43 in box" are both traceable.

## 4. Files and every parameter

- Branch `ercot/68-knee-uncertainty`, worktree `RTS-GMLC-e68`, base `ercot/tx123` 3daa372. Environment bogp-botorch (`/opt/anaconda3/envs/bogp-botorch/bin/python`), the same as prompt 66.
- Read only: `runs_compact/EMU_extras_committed.json`, `waves/methods_E_EMU_committed_s0_s<0-4>_r<1-4>/{design_matrix,objectives_EMULATOR}.csv`, `emulator_E_params_committed.json`, `analysis/ercot_gp/committed_configs.json`, `waves/n0_E/landing_R.json`, `waves/design_space_E_2026-11-24.json`, `analysis/pool/pool_ed1b_v2.csv`, n0_E through the loader. Nothing under `waves/`, no ledger, no committed config was modified.
- Written (`analysis/emulator_E/`): `knee_E.py`, `test_knee_E.py`, `Makefile`, `knee_E_committed.csv`, `knee_E_fronts_committed.csv`, `knee_E_stability_committed.csv`, `knee_E_corners_committed.csv`, `knee_E_committed.json`, `figs/fig_knee_committed.png`, this file.
- Written (`analysis/ercot_gp/`): `gp_uncertainty_E.py`, `gp_uncertainty_E.csv` (4,346 sites), `gp_uncertainty_E_slice.csv` (1,681), `gp_uncertainty_E_loo.csv` (96), `gp_uncertainty_E_summary.csv`, `gp_uncertainty_E.json`, `figs/fig_gp_uncertainty_committed.png`.
- Parameters: Sobol 2^12 seed 6868 (scrambled); slice 41 × 41 over (u_270, u_274); bound tolerance 1e-9 for "at 0 / at 1"; true-f check tolerance 1e-3; hyperparameter tolerances 1e-4 (vs the emulator params) and 1e-3 (vs the committed record); posterior-mean tolerance 50 MWh / $100; assert-before-draw tolerance 1e-6 relative (E1 cells, knee csvs) and 5e-3 relative with a 60 MWh / 5e-3 B floor (V1 cells; float32 house-fit wobble, §2.1); csvs at 10 significant digits (fronts at 17).
