# EMULATOR — batch-size study for the first real ERCOT round (prompt 70, 2026-11-30)

**EMULATOR. No PCM ran. No CRC job ran.** Nothing here enters a ledger, the plan or a decision row. "Truth" means the emulator's truth (the posterior mean of fitted GPs), not the ERCOT system. The recommendation is a finding, not a pass criterion.

## 0. Recommendation

**Decision: q = 12 on both tracks** (strategy decision after two acceptance reviews — BO statistics: ACCEPT WITH NOTES, q = 12; budget / execution: ACCEPT WITH NOTES, q = 12). q = 16 only if `qquota -u ylu28` shows a per-user limit with ≥ 132 free slots and Kay accepts ≈ 888 expected core-h before the first refit; drop to q = 8 if `qquota` shows < 100 free. The executor's first pick was q = 16 (reasons below); the asymmetric option (A = 12, B = 8) was not taken.

1. "On the emulator, hypervolume per PCM run does not depend on batch size (q = 4–16 within 0.003 at 48 runs, 5 seeds); one round of 12 reaches 0.960 tonight where 8 reaches 0.939 and 16 reaches 0.974 — a larger batch buys nights, not efficiency; the refit gain after round 1 is the same at 12 and 16 (V1 regret 0.619 vs 0.618 B)."
2. "at q = 12, two tracks = 24 tasks = 96 slots, the round lands ≈ 14:48 (P = 0.982 per track; ≈ 08:30 only if all 12 tasks of a track are fast, P = 0.018); two-track totals before the first refit: q = 8: 336/714 core-h (expected 444; 5–21 % of option C 3.4k–7.1k); q = 12: 504/1,070 core-h (expected 666; 7–32 % of option C 3.4k–7.1k); q = 16: 672/1,427 core-h (expected 888; 9–42 % of option C 3.4k–7.1k)."

Fallback: q = 12 gives the refit the same information as q = 16 (posterior-mean V1 regret 0.619 vs 0.618 B after round 1) at 75 % of the cost (252 / 535 core-h per track-round fast / slow vs 336 / 714) and 96 slots for two tracks, under the observed ~130 ceiling. If `qquota -u ylu28` shows fewer than 100 free long-queue slots, submit q = 8 (64 slots; one-round HV fraction 0.939 vs 0.960); do not split one track over two submissions. Slow nodes do not change the choice of q: once any task lands on a slow node the round ends at ≈ 14:48 at every q (P(any slow) = 0.74 already at q = 4), so plan the next step for 14:48.

Scope: only scenario s0 (clean) was run; chatter / violation scenarios (66's s1, s2) are untested at q ≠ 8. Two tracks at q = 12 commit 24 of the 160 campaign runs (32 at q = 16, 16 at q = 8) before any real feedback. For prompt 72 at q = 12: the ledger's q = 8 C2 (cov95 ≤ 4 of 12) is effectively disabled (false alarm 1.6e-08); read the round with the q-scaled thresholds cov95 ≤ 7, n3 ≥ 4 (§1.5).

**Why the executor's first pick was q = 16 (and why the reviews moved it to 12).** The study answers four questions; the first is null, the other three decide. The reviews took the same evidence and weighed the first-refit cost (item 6) and the slot ceiling (item 5) more heavily: q = 12 gives the same refit information at 75 % of the cost and 96 slots.

1. **HV per PCM run at equal n is indistinguishable across q at 5 seeds (resolution ≈ ±0.01; paired range -0.014…+0.009 at 16 new runs).** mmB truth, 16 new runs: q = 4 × 4 rounds 0.975, q = 8 × 2 0.976, q = 16 × 1 0.974 (paired Δ vs q = 8: -0.0003 with 3/5 seeds positive; -0.0017, 2/5). 48 new runs: 0.9964 / 0.9978 / 0.9975 / 0.9978 (Δ vs q = 8: -0.0014, -0.0003, +0.0000; "not worse" = yes / yes / yes, "better" = no for every q). The committed truth repeats it: at 48 the largest paired Δ is -0.0034 (q = 16, 1/5 positive), inside the −0.005 tolerance. Within one round the per-run gain falls with q (ΔHV₁/q ×1e-3 on mmB: 51.8 / 34.2 / 24.5 / 19.3), but the round-1 HV itself rises (0.872 / 0.939 / 0.960 / 0.974, 5/5 seeds above q = 8 at q = 12 and q = 16): one round of 16 reaches tomorrow what q = 8 reaches the night after, at equal n, at the cost of one refit's option value. The marginal runs say the fall in ΔHV₁/q is HV concavity, not batch inefficiency: designs 9–16 of a 16-batch gain 4.4e-3 HV fraction per run vs 4.6e-3 for q = 8's refit-informed round 2 (paired difference -0.21e-3, range -1.72…+1.15e-3; `batch_size_E_lanes.csv`, mmB), so 19 vs 34 ×1e-3 compares the 9th–16th designs with the 1st–8th, not q = 16 with q = 8.
2. **The refit-frequency confound IS the quantity under test.** q = 16 refits the GPs 3 times in 48 runs, q = 4 twelve times. The paired Δ at 48 measures that confound directly: ≤ 0.0034 in HV fraction on either truth. Fewer refits do not cost front quality on this emulator. On the committed truth BO ≈ plug-in (66 §A.0 item 4: q = 16 at 16 runs 0.961 vs the plug-in spread 0.921), so a null HV result there means q is decided by queue, diversity and calibration — which is what the rest says.
3. **Diversity holds at q = 16.** unique/q = 1.00 in every round of every lane (no replicate collapse; threshold 0.75); minimum pairwise distance in the batch median 0.16 u (min 0.05; threshold 1e-6); minimum distance to the evaluated set 0.050 u; exact vertices 0.28 of the batch (q = 8: 0.28). No lane of any q stopped on the duplicate / re-proposal assert (0 of 40 lanes).
4. **Calibration keeps its nominal behaviour when the gates are q-scaled.** E1 cov95/q = 0.950 at q = 16 (nominal 0.95; Binomial 5–95 % band 14–16; 15/15 rounds in band); q-scaled C2 fired 0 times; q-scaled C3 fired once in 250 rounds (committed q = 16, seed 2, r2 — REVIEW only). V1 has no power at any q (house bands). The ledger's q = 8 constants must be replaced by cov95 ≤ 10 / n3 ≥ 4 when reading a q = 16 round (§1.5).
5. **Queue.** Tasks run in parallel, so the round ends with its slowest task: P(all 16 fast) = 0.005; plan on 14:48. q = 8 is no faster (P(all fast) = 0.068, same 14:48). Core-h per round 336 fast / 714 slow (q = 8: 168 / 357); core-h per 0.01 of HV fraction at round 1 11 (fast) vs 6 at q = 8 — the larger batch pays more core-h per unit HV in its first round, and the same per unit HV at equal n. Two tracks × 16 tasks × 4 slots = 128 slots, at the observed ~130 ceiling: **the slot cap, not wall time, is the risk of q = 16** (fallback above). Propose wall seconds: 16 s mean at q = 16 (q = 8: 12 s) — negligible.
6. **V1 misfit (mmB).** One round of 16 moves the posterior-mean V1 optimum from 1.31 B regret to 0.62 B; one round of 8 to 0.86 B (§1.7). Tonight's round informs the second round more with 16 designs than with 8. q = 12 reaches the same posterior-mean V1 regret after round 1 (0.62 B): equal information for the refit at 75 % of the cost and 96 slots — the reviewer's co-recommendation above.

**Risk if the nodes are slow.** Nothing changes in the choice: at every q the round lands ≈ 14:48 when any task is slow, and that is the likely case (P(any slow) ≥ 0.74 even at q = 4). The cost of slow nodes is core-h (714 vs 336 at q = 16), not calendar time. The exposure that does scale with q is the slot count (128 for two tracks); a task without a slot waits a full task wall: any task that does not start lands 5.3–11.8 h after the first task frees a slot, i.e. 14:00–02:00 next day (13:48–02:36 from the measured walls). The fallback is to lower q to the free slots, not to wait.

**"Paired" means** the same 48 starts and the same r0 GP for every q and seed; only the acquisition (and the noise draws, which are not common across q) differs. Numbers are HV fractions of the frozen best-known front of each truth (true f; mmB fractions can exceed 1, max 1.0005); r0 = 0.665 on mmB. Control: q = 8 at cap 6 reproduces 66's s0 lanes bit for bit (5/5 lanes, r1–r4 true-f HV, observed HV and every design identical; PASS = True).

## 1. Emulator results

### 1.1 Control: q = 8 at cap 6 on the committed truth reproduces 66's s0 lanes

| variant | seed | rounds compared (r1–r4) | max rel diff true-f HV | max rel diff observed HV | max |Δu| | max rel diff vs emulator_E_multi_committed.csv | ok |
|---|---|---|---|---|---|---|---|
| committed | 0 | 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 | 3.8e-11 | True |
| committed | 1 | 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 | 4.7e-11 | True |
| committed | 2 | 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 | 4.8e-11 | True |
| committed | 3 | 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 | 4.9e-11 | True |
| committed | 4 | 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 | 4.1e-11 | True |
| mmB | 0 | 4 | 0.0e+00 | 0.0e+00 | 0.0e+00 | no 66 csv row | True |

Control PASS = True (tolerance 1e-09 relative on the HV fraction; 5/5 committed lanes). Rounds 5–6 of these lanes are new. The mmB rows compare the q = 8 lanes with 66's single mmB s0 seed-0 lane (recorded, not a pass criterion).

### 1.2 Summary table — committed truth (truth = committed; BO GP house V1 / v2 E1; 5 lanes per q; 48 new designs per lane)

| q | rounds | lanes at 48 / refused | r1 HV frac mean (min–max) | r1 ΔHV/q (×1e-3) | r1 Δ vs q = 8 (seeds +) | b16 HV frac | b16 Δ vs q = 8 (+) | b48 HV frac mean (min–max) | b48 Δ vs q = 8 (seeds +) | not worse b48 / better | unique/q mean (min) | min pairwise u median (min) | C2/C3 q-scaled rounds | C2/C3 ledger (q = 8 constants) | propose s mean (max) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 12 | 5/5 / 0 | 0.876 (0.876–0.876) | 53.97 (53.92–54.11) | -0.055 [-0.059, -0.050] (0/5) | 0.964 | +0.001 (5/5) | 0.982 (0.976–0.984) | -0.000 [-0.005, +0.002] (4/5) | yes / no | 1.00 (1.00) | 0.634 (0.048) | 0/0 of 60 | 60/0 | 8.2 (13.1) |
| 8 | 6 | 5/5 / 0 | 0.931 (0.926–0.934) | 33.89 (33.25–34.30) | — | 0.963 | — | 0.982 (0.975–0.987) | — | — | 1.00 (1.00) | 0.197 (0.071) | 0/0 of 30 | 0/0 | 6.4 (9.6) |
| 12 | 4 | 5/5 / 0 | 0.952 (0.944–0.957) | 24.33 (23.65–24.71) | +0.021 [+0.018, +0.024] (5/5) | n/a (q = 12 lands on 12: 0.952, 24: 0.972) | — | 0.982 (0.981–0.983) | -0.000 [-0.005, +0.007] (2/5) | yes / no | 1.00 (1.00) | 0.097 (0.029) | 0/0 of 20 | 0/0 | 13.0 (16.4) |
| 16 | 3 | 5/5 / 0 | 0.961 (0.957–0.965) | 18.82 (18.55–19.04) | +0.030 [+0.027, +0.032] (5/5) | 0.961 | -0.002 (2/5) | 0.979 (0.977–0.981) | -0.003 [-0.006, +0.004] (1/5) | yes / no | 1.00 (1.00) | 0.078 (0.028) | 0/1 of 15 | 0/1 | 15.0 (19.7) |

Δ columns are paired per seed against q = 8 (same 48 starts and the same r0 GP; only the acquisition differs — the noise stream is not common across q). "Not worse" at budget 48: mean paired Δ ≥ -0.005; "better": mean Δ > 0 and ≥ 4/5 seeds positive. ΔHV/q = true-f HV gain of the round divided by q, in units of the best-known-front HV. C2/C3 q-scaled = recomputed offline from predictions.csv at the q = 8 false-alarm rates (§1.5); the ledger's own C2/C3 use the q = 8 constants (cov95 ≤ 4, n3 ≥ 3) whatever q is.

### 1.2 Summary table — mmB truth (truth = v2both; BO GP house V1 / v2 E1; 5 lanes per q; 48 new designs per lane)

| q | rounds | lanes at 48 / refused | r1 HV frac mean (min–max) | r1 ΔHV/q (×1e-3) | r1 Δ vs q = 8 (seeds +) | b16 HV frac | b16 Δ vs q = 8 (+) | b48 HV frac mean (min–max) | b48 Δ vs q = 8 (seeds +) | not worse b48 / better | unique/q mean (min) | min pairwise u median (min) | C2/C3 q-scaled rounds | C2/C3 ledger (q = 8 constants) | propose s mean (max) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 12 | 5/5 / 0 | 0.872 (0.872–0.873) | 51.75 (51.72–51.77) | -0.067 [-0.070, -0.063] (0/5) | 0.975 | -0.000 (3/5) | 0.996 (0.991–1.000) | -0.001 [-0.007, +0.002] (3/5) | yes / no | 1.00 (1.00) | 0.751 (0.068) | 0/0 of 60 | 60/0 | 8.9 (16.4) |
| 8 | 6 | 5/5 / 0 | 0.939 (0.936–0.942) | 34.19 (33.80–34.61) | — | 0.976 | — | 0.998 (0.995–0.999) | — | — | 1.00 (1.00) | 0.213 (0.048) | 0/0 of 30 | 0/0 | 11.6 (18.9) |
| 12 | 4 | 5/5 / 0 | 0.960 (0.956–0.967) | 24.54 (24.19–25.14) | +0.021 [+0.014, +0.028] (5/5) | n/a (q = 12 lands on 12: 0.960, 24: 0.985) | — | 0.997 (0.996–0.999) | -0.000 [-0.004, +0.002] (3/5) | yes / no | 1.00 (1.00) | 0.148 (0.070) | 0/0 of 20 | 0/0 | 13.4 (18.6) |
| 16 | 3 | 5/5 / 0 | 0.974 (0.966–0.979) | 19.28 (18.80–19.57) | +0.035 [+0.029, +0.041] (5/5) | 0.974 | -0.002 (2/5) | 0.998 (0.996–0.999) | +0.000 [-0.001, +0.001] (2/5) | yes / no | 1.00 (1.00) | 0.158 (0.053) | 0/0 of 15 | 0/0 | 16.0 (24.0) |

Δ columns are paired per seed against q = 8 (same 48 starts and the same r0 GP; only the acquisition differs — the noise stream is not common across q). "Not worse" at budget 48: mean paired Δ ≥ -0.010; "better": mean Δ > 0 and ≥ 4/5 seeds positive. ΔHV/q = true-f HV gain of the round divided by q, in units of the best-known-front HV. C2/C3 q-scaled = recomputed offline from predictions.csv at the q = 8 false-alarm rates (§1.5); the ledger's own C2/C3 use the q = 8 constants (cov95 ≤ 4, n3 ≥ 3) whatever q is.

### 1.3 Matched-budget baselines (true-f HV / best-known; 1000 replicates, seed 20261166; 48 designs; HV at 16 / 32 / 48 new designs)

| truth | baseline | n16 p5 / p50 / p95 | n32 p5 / p50 / p95 | n48 p5 / p50 / p95 | n48 max |
|---|---|---|---|---|---|
| committed | i.i.d. uniform | 0.661 / 0.672 / 0.696 | 0.667 / 0.683 / 0.709 | 0.673 / 0.692 / 0.721 | 0.755 |
| committed | random box vertices | 0.771 / 0.828 / 0.874 | 0.850 / 0.888 / 0.916 | 0.896 / 0.921 / 0.936 | 0.939 |
| committed | r0 plug-in front, random 48 | 0.830 / 0.895 / 0.934 | 0.908 / 0.946 / 0.965 | 0.948 / 0.970 / 0.975 | 0.977 |
| committed | r0 plug-in front, spread (no exploration) | 0.921 / 0.921 / 0.921 | 0.948 / 0.948 / 0.948 | 0.972 / 0.972 / 0.972 | 0.972 |
| committed | qNEHVI q = 4 (5 lanes, min–max) | 0.960–0.967 | 0.976 (mean) | 0.976–0.984 | 0.984 |
| committed | qNEHVI q = 8 (5 lanes, min–max) | 0.959–0.964 | 0.976 (mean) | 0.975–0.987 | 0.987 |
| committed | qNEHVI q = 12 (5 lanes, min–max) | n/a–n/a (n/a: 12 / 24) | n/a (n/a: 24 / 36) | 0.981–0.983 | 0.983 |
| committed | qNEHVI q = 16 (5 lanes, min–max) | 0.957–0.965 | 0.973 (mean) | 0.977–0.981 | 0.981 |
| mmB | i.i.d. uniform | 0.666 / 0.678 / 0.702 | 0.672 / 0.690 / 0.715 | 0.678 / 0.698 / 0.726 | 0.761 |
| mmB | random box vertices | 0.786 / 0.843 / 0.891 | 0.869 / 0.908 / 0.938 | 0.919 / 0.943 / 0.960 | 0.964 |
| mmB | r0 plug-in front, random 48 | 0.861 / 0.910 / 0.943 | 0.933 / 0.963 / 0.976 | 0.961 / 0.984 / 0.988 | 0.990 |
| mmB | r0 plug-in front, spread (no exploration) | 0.933 / 0.933 / 0.933 | 0.950 / 0.950 / 0.950 | 0.983 / 0.983 / 0.983 | 0.983 |
| mmB | qNEHVI q = 4 (5 lanes, min–max) | 0.971–0.979 | 0.990 (mean) | 0.991–1.000 | 1.000 |
| mmB | qNEHVI q = 8 (5 lanes, min–max) | 0.969–0.980 | 0.990 (mean) | 0.995–0.999 | 0.999 |
| mmB | qNEHVI q = 12 (5 lanes, min–max) | n/a–n/a (n/a: 12 / 24) | n/a (n/a: 24 / 36) | 0.996–0.999 | 0.999 |
| mmB | qNEHVI q = 16 (5 lanes, min–max) | 0.966–0.979 | 0.990 (mean) | 0.996–0.999 | 0.999 |

Against 66 §A.4 / §3.2 (32 designs): uniform, vertices and plug-in-random medians at n = 32 agree with 66's r4 values to ≤ 0.002 (committed vertices p50 0.888 vs 0.887; plug-in random 0.946 vs 0.945). The plug-in SPREAD at n = 32 is 0.948 here vs 0.966 in 66 by construction: 66 placed 32 front quantiles in four interleaved rounds; this study places 48 quantiles in an order whose every prefix spans the front, so its first 32 designs are a different subset. Both are 1-replicate exploit baselines, not estimates of the same quantity. At n = 48 the spread reaches 0.972 (committed) / 0.983 (mmB); every qNEHVI lane ends above it.

### 1.4 Lanes — committed truth

**q = 4** (12 rounds)

| seed | true-f HV / best-known by round (r0 … r12) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.660/0.876/0.933/0.951/0.960/0.965/0.966/0.968/0.972/0.974/0.974/0.975/0.976 | 54.11/14.24/4.30/2.34/1.28/0.21/0.64/0.82/0.64/0.01/0.11/0.31 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.94/0.82/0.83/0.40/0.49/0.62/1.35/0.39/1.03/0.10/0.46/0.84 | 0.391/0.288/0.124/0.133/0.122/0.131/0.078/0.061/0.096/0.373/0.060/0.191 | 0.25/0.50/0.25/0.00/0.50/0.50/0.25/0.00/0.25/0.00/0.00/0.00 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/3/3/4/4/2/4/4/4/4 | 0.086 → 0.016 | 7.2/8.4/8.6/8.6/9.6/9.6/10.2/9.0/11.2/10.2/9.6/11.7 |
| 1 | 0.660/0.876/0.934/0.950/0.966/0.969/0.973/0.977/0.979/0.983/0.983/0.983/0.984 | 53.94/14.67/3.90/4.02/0.83/0.87/1.14/0.38/0.95/0.00/0.06/0.15 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.83/0.67/0.95/0.58/0.17/1.02/0.42/1.11/0.14/0.49/0.11 | 0.409/0.205/0.218/0.158/0.081/0.096/0.063/0.054/0.040/0.493/0.057/0.048 | 0.50/0.50/0.25/0.25/0.25/0.00/0.25/0.00/0.25/0.50/0.25/0.00 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/3/3/3/4/4/4/4/4/4 | 0.086 → 0.116 | 9.5/9.1/8.5/9.5/8.9/11.2/10.7/11.6/13.1/11.9/10.9/12.5 |
| 2 | 0.660/0.876/0.934/0.958/0.965/0.969/0.974/0.975/0.978/0.978/0.981/0.981/0.984 | 53.94/14.67/5.77/1.92/0.99/1.11/0.31/0.72/0.18/0.54/0.17/0.62 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.82/0.64/0.08/0.82/0.47/1.05/1.00/0.23/0.22/0.21/0.60 | 0.409/0.207/0.193/0.157/0.111/0.108/0.306/0.081/0.041/0.076/0.046/0.047 | 0.50/0.50/0.00/0.25/0.50/0.25/0.25/0.25/0.25/0.00/0.25/0.25 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/3/4/3/4/4/3/3/4/4 | 0.086 → 0.146 | 7.6/6.7/6.1/5.8/6.0/7.6/6.9/8.2/7.8/9.3/9.3/10.2 |
| 3 | 0.660/0.876/0.931/0.952/0.962/0.967/0.970/0.972/0.976/0.979/0.980/0.983/0.984 | 53.92/13.75/5.31/2.44/1.40/0.59/0.68/0.81/0.83/0.20/0.78/0.27 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.54/0.73/0.41/0.99/0.86/0.38/0.33/0.76/0.18/0.67/0.23 | 0.410/0.212/0.267/0.178/0.075/0.093/0.058/0.052/0.063/0.042/0.134/0.051 | 0.50/0.25/0.50/0.50/0.25/0.25/0.00/0.00/0.00/0.00/0.00/0.25 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/4/4/3/4/4/3/4/4/4 | 0.086 → 0.090 | 5.6/5.5/5.2/5.8/5.3/6.5/6.4/6.2/6.7/7.7/8.8/9.8 |
| 4 | 0.660/0.876/0.934/0.958/0.967/0.971/0.971/0.975/0.977/0.979/0.980/0.981/0.981 | 53.93/14.55/6.02/2.17/1.01/0.13/0.83/0.63/0.39/0.33/0.26/0.08 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.73/0.42/1.27/0.86/1.00/0.13/1.12/0.05/0.23/0.34/0.56 | 0.410/0.271/0.172/0.259/0.087/0.097/0.041/0.154/0.041/0.052/0.035/0.026 | 0.50/0.50/0.00/0.50/0.25/0.75/0.00/0.25/0.00/0.50/0.00/0.00 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/4/4/4/2/4/4/4/4/4 | 0.086 → 0.124 | 5.6/5.2/5.6/5.4/5.2/7.1/7.0/6.8/7.5/8.3/8.8/9.9 |

**q = 8** (6 rounds)

| seed | true-f HV / best-known by round (r0 … r6) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.660/0.926/0.959/0.966/0.971/0.972/0.975 | 33.25/4.18/0.77/0.66/0.16/0.35 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.31/0.39/0.48/0.16/0.15/0.11 | 0.391/0.151/0.136/0.073/0.038/0.050 | 0.50/0.12/0.62/0.12/0.12/0.12 | 8/8/8/8/8/8 | 8/8/8/7/7/8 | 0.086 → 0.135 | 5.5/5.3/5.1/6.4/7.0/6.7 |
| 1 | 0.660/0.934/0.964/0.973/0.976/0.980/0.983 | 34.29/3.70/1.13/0.35/0.53/0.40 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.19/0.07/0.17/0.67/0.23/0.07 | 0.390/0.107/0.088/0.067/0.051/0.026 | 0.50/0.25/0.25/0.25/0.00/0.12 | 8/8/8/8/8/8 | 8/8/5/7/8/7 | 0.086 → 0.179 | 5.5/5.5/5.3/6.3/6.9/9.6 |
| 2 | 0.660/0.934/0.964/0.972/0.977/0.980/0.983 | 34.30/3.70/0.99/0.58/0.38/0.47 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.20/0.37/0.16/0.25/0.13/0.08 | 0.392/0.174/0.098/0.096/0.065/0.041 | 0.50/0.12/0.25/0.38/0.12/0.25 | 8/8/8/8/8/8 | 8/8/7/7/7/7 | 0.086 → 0.149 | 6.3/6.1/6.2/6.9/7.0/7.4 |
| 3 | 0.660/0.934/0.962/0.971/0.977/0.979/0.982 | 34.29/3.40/1.19/0.75/0.28/0.39 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.19/0.40/0.23/0.12/0.12/0.31 | 0.390/0.085/0.106/0.092/0.063/0.084 | 0.50/0.25/0.25/0.12/0.25/0.00 | 8/8/8/8/8/8 | 8/6/8/8/8/6 | 0.086 → 0.110 | 5.7/5.6/5.5/7.1/6.9/6.8 |
| 4 | 0.660/0.927/0.964/0.972/0.980/0.983/0.987 | 33.31/4.73/0.97/1.00/0.33/0.47 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.30/0.11/0.22/0.36/0.12/0.24 | 0.410/0.121/0.091/0.082/0.039/0.036 | 0.62/0.25/0.25/0.12/0.25/0.12 | 8/8/8/8/8/8 | 8/8/7/7/7/8 | 0.086 → 0.126 | 5.7/5.5/5.6/6.9/7.0/7.9 |

**q = 12** (4 rounds)

| seed | true-f HV / best-known by round (r0 … r4) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.660/0.944/0.973/0.978/0.982 | 23.65/2.45/0.38/0.32 | 1.00/1.00/1.00/1.00 | 0.24/0.19/0.05/0.11 | 0.391/0.077/0.043/0.035 | 0.33/0.08/0.42/0.08 | 12/12/12/12 | 12/10/12/12 | 0.086 → 0.071 | 10.6/10.7/12.1/16.4 |
| 1 | 0.660/0.957/0.975/0.979/0.982 | 24.71/1.50/0.35/0.31 | 1.00/1.00/1.00/1.00 | 0.19/0.08/0.09/0.03 | 0.390/0.072/0.051/0.029 | 0.42/0.17/0.25/0.08 | 12/12/12/12 | 12/11/12/10 | 0.086 → 0.138 | 11.2/11.3/14.3/14.7 |
| 2 | 0.660/0.954/0.971/0.980/0.983 | 24.50/1.43/0.76/0.25 | 1.00/1.00/1.00/1.00 | 0.20/0.10/0.30/0.04 | 0.392/0.101/0.088/0.033 | 0.50/0.25/0.17/0.00 | 12/12/12/12 | 12/9/12/8 | 0.086 → 0.169 | 13.0/11.6/16.4/16.0 |
| 3 | 0.660/0.956/0.970/0.979/0.981 | 24.62/1.24/0.72/0.18 | 1.00/1.00/1.00/1.00 | 0.19/0.07/0.05/0.08 | 0.390/0.102/0.044/0.043 | 0.42/0.25/0.17/0.08 | 12/12/12/12 | 12/12/10/11 | 0.086 → 0.123 | 12.5/11.0/13.6/15.6 |
| 4 | 0.660/0.950/0.972/0.977/0.982 | 24.17/1.79/0.48/0.36 | 1.00/1.00/1.00/1.00 | 0.19/0.08/0.06/0.12 | 0.390/0.048/0.053/0.054 | 0.42/0.25/0.17/0.00 | 12/12/12/12 | 12/12/10/11 | 0.086 → 0.163 | 12.8/10.5/12.2/14.1 |

**q = 16** (3 rounds)

| seed | true-f HV / best-known by round (r0 … r3) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.660/0.957/0.972/0.979 | 18.55/0.93/0.49 | 1.00/1.00/1.00 | 0.16/0.10/0.03 | 0.391/0.072/0.030 | 0.38/0.25/0.12 | 16/16/16 | 16/14/16 | 0.086 → 0.135 | 12.9/13.0/15.5 |
| 1 | 0.660/0.962/0.975/0.978 | 18.86/0.81/0.18 | 1.00/1.00/1.00 | 0.10/0.05/0.08 | 0.390/0.081/0.065 | 0.44/0.19/0.12 | 16/16/16 | 16/15/16 | 0.086 → 0.161 | 15.3/12.6/16.6 |
| 2 | 0.660/0.965/0.976/0.980 | 19.04/0.68/0.24 | 1.00/1.00/1.00 | 0.17/0.05/0.06 | 0.392/0.064/0.032 | 0.44/0.19/0.19 | 16/16/16 | 16/11/15 | 0.086 → 0.139 | 14.0/11.7/16.1 |
| 3 | 0.660/0.964/0.975/0.977 | 18.98/0.67/0.13 | 1.00/1.00/1.00 | 0.18/0.06/0.07 | 0.390/0.087/0.059 | 0.44/0.12/0.25 | 16/16/16 | 16/12/15 | 0.086 → 0.179 | 16.3/13.4/18.8 |
| 4 | 0.660/0.959/0.970/0.981 | 18.66/0.72/0.65 | 1.00/1.00/1.00 | 0.17/0.17/0.07 | 0.390/0.081/0.037 | 0.50/0.25/0.19 | 16/16/16 | 16/14/16 | 0.086 → 0.276 | 15.8/12.7/19.7 |

### 1.4 Lanes — mmB truth

**q = 4** (12 rounds)

| seed | true-f HV / best-known by round (r0 … r12) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.665/0.873/0.943/0.965/0.972/0.980/0.986/0.987/0.990/0.994/0.994/0.994/0.996 | 51.77/17.61/5.53/1.71/2.03/1.53/0.25/0.80/0.80/0.15/0.07/0.29 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.73/0.43/1.41/0.96/0.52/1.41/0.45/0.13/0.73/0.22/0.92 | 0.410/0.268/0.145/0.224/0.075/0.081/0.655/0.129/0.115/0.055/0.040/0.072 | 0.50/0.50/0.25/0.50/0.25/0.00/0.75/0.25/0.00/0.25/0.00/0.25 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/4/3/3/4/4/4/4/4/4 | 1.314 → 0.071 | 7.4/8.1/8.6/8.5/9.5/9.8/11.3/10.5/11.7/12.6/14.6/16.4 |
| 1 | 0.665/0.872/0.942/0.962/0.971/0.974/0.981/0.985/0.987/0.988/0.989/0.990/0.991 | 51.74/17.51/4.99/2.26/0.60/1.91/0.97/0.37/0.40/0.09/0.39/0.08 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.82/0.47/0.11/1.41/0.07/0.98/1.00/0.25/0.26/1.26/0.40 | 0.411/0.217/0.157/0.175/0.735/0.120/0.090/0.137/0.100/0.200/0.054/0.067 | 0.50/0.50/0.25/0.25/1.00/0.25/0.25/0.50/0.00/0.25/0.00/0.00 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/4/4/3/4/4/3/4/4/4 | 1.314 → 0.084 | 10.2/9.4/8.7/9.3/9.2/12.9/13.9/13.6/12.8/10.0/11.9/12.3 |
| 2 | 0.665/0.872/0.942/0.968/0.978/0.980/0.984/0.988/0.990/0.994/0.995/0.999/1.000 | 51.72/17.50/6.47/2.47/0.60/0.90/1.09/0.50/0.93/0.32/0.77/0.26 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.81/0.50/1.27/0.66/1.00/0.58/0.18/0.44/0.66/0.60/0.72 | 0.410/0.215/0.169/0.151/0.103/0.078/0.123/0.079/0.051/0.060/0.072/0.284 | 0.50/0.50/0.25/0.50/0.50/0.25/0.00/0.25/0.00/0.25/0.00/0.25 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/4/2/4/4/4/4/4/4/4 | 1.314 → 0.002 | 6.2/6.2/6.2/5.8/6.0/9.8/9.1/9.5/10.2/9.3/8.4/10.1 |
| 3 | 0.665/0.872/0.943/0.966/0.976/0.979/0.984/0.987/0.990/0.994/0.994/0.996/0.996 | 51.76/17.61/5.83/2.36/0.79/1.20/0.87/0.82/0.85/0.02/0.54/0.00 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.74/0.50/1.08/1.00/1.34/0.42/1.08/1.02/0.34/1.05/0.55 | 0.411/0.265/0.165/0.198/0.673/0.116/0.133/0.079/0.091/0.114/0.076/0.205 | 0.50/0.50/0.00/0.50/1.00/0.25/0.00/0.00/0.25/0.25/0.25/0.00 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/3/4/4/4/4/4/4/4/4/4 | 1.314 → 0.467 | 5.5/5.4/5.3/5.4/5.4/7.7/8.4/9.0/8.4/7.8/9.1/10.3 |
| 4 | 0.665/0.873/0.943/0.967/0.979/0.985/0.987/0.990/0.992/0.995/0.995/0.997/1.000 | 51.77/17.62/6.04/2.97/1.41/0.60/0.68/0.54/0.67/0.05/0.53/0.87 | 1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00/1.00 | 0.82/0.73/0.91/0.34/0.79/1.00/0.87/1.03/0.20/0.12/0.77/0.87 | 0.410/0.271/0.224/0.193/0.157/0.155/0.070/0.138/0.053/0.468/0.132/0.026 | 0.50/0.50/0.50/0.25/0.25/0.50/0.25/0.25/0.00/0.25/0.00/0.25 | 4/4/4/4/4/4/4/4/4/4/4/4 | 4/4/4/4/4/4/3/4/4/4/4/4 | 1.314 → 0.001 | 5.8/5.6/5.6/5.7/5.5/8.3/9.0/8.0/8.4/7.8/9.0/7.5 |

**q = 8** (6 rounds)

| seed | true-f HV / best-known by round (r0 … r6) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.665/0.936/0.977/0.986/0.988/0.994/0.999 | 33.80/5.20/1.04/0.31/0.72/0.69 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.30/0.35/0.20/0.38/0.21/0.64 | 0.410/0.156/0.082/0.103/0.038/0.120 | 0.62/0.12/0.25/0.25/0.12/0.25 | 8/8/8/8/8/8 | 8/8/6/8/8/8 | 1.314 → 0.018 | 8.8/9.2/8.8/12.2/13.5/16.2 |
| 1 | 0.665/0.939/0.969/0.984/0.989/0.995/0.997 | 34.16/3.83/1.78/0.62/0.86/0.23 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.30/0.12/0.73/0.51/0.14/0.14 | 0.411/0.146/0.097/0.022/0.063/0.059 | 0.62/0.25/0.25/0.12/0.00/0.12 | 8/8/8/8/8/8 | 8/7/8/8/6/8 | 1.314 → 0.002 | 10.4/9.7/10.2/12.9/15.9/18.9 |
| 2 | 0.665/0.942/0.976/0.987/0.989/0.992/0.999 | 34.61/4.23/1.31/0.33/0.31/0.87 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.20/0.34/0.14/0.51/0.14/0.05 | 0.391/0.165/0.075/0.085/0.081/0.129 | 0.50/0.38/0.00/0.38/0.25/0.12 | 8/8/8/8/8/8 | 8/8/7/7/7/8 | 1.314 → 0.002 | 12.2/10.8/9.7/14.5/16.1/16.7 |
| 3 | 0.665/0.942/0.975/0.986/0.995/0.995/0.995 | 34.57/4.12/1.41/1.03/0.07/0.05 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.19/0.35/0.19/0.25/0.10/0.14 | 0.390/0.174/0.073/0.066/0.053/0.044 | 0.50/0.38/0.00/0.25/0.12/0.50 | 8/8/8/8/8/8 | 8/7/8/8/8/8 | 1.314 → 0.046 | 10.1/8.3/7.9/11.1/10.7/11.9 |
| 4 | 0.665/0.936/0.980/0.985/0.990/0.993/0.998 | 33.81/5.50/0.64/0.64/0.40/0.59 | 1.00/1.00/1.00/1.00/1.00/1.00 | 0.30/0.13/1.00/0.21/0.14/0.32 | 0.410/0.146/0.120/0.073/0.077/0.046 | 0.62/0.12/0.62/0.38/0.12/0.12 | 8/8/8/8/8/8 | 8/8/8/7/5/8 | 1.314 → 0.126 | 7.7/7.4/7.5/10.7/11.9/15.0 |

**q = 12** (4 rounds)

| seed | true-f HV / best-known by round (r0 … r4) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.665/0.958/0.986/0.992/0.996 | 24.40/2.33/0.51/0.27 | 1.00/1.00/1.00/1.00 | 0.20/0.07/0.15/0.10 | 0.390/0.110/0.082/0.031 | 0.50/0.25/0.33/0.17 | 12/12/12/12 | 12/12/11/11 | 1.314 → 0.000 | 10.7/10.1/12.3/14.5 |
| 1 | 0.665/0.967/0.983/0.991/0.997 | 25.14/1.35/0.64/0.54 | 1.00/1.00/1.00/1.00 | 0.21/0.07/0.20/0.09 | 0.392/0.136/0.022/0.059 | 0.50/0.33/0.08/0.08 | 12/12/12/12 | 12/11/9/11 | 1.314 → 0.145 | 11.6/10.9/14.3/16.2 |
| 2 | 0.665/0.958/0.982/0.994/0.998 | 24.42/1.98/0.96/0.35 | 1.00/1.00/1.00/1.00 | 0.20/0.07/0.14/0.07 | 0.391/0.172/0.102/0.060 | 0.58/0.33/0.08/0.08 | 12/12/12/12 | 12/11/12/12 | 1.314 → 0.346 | 13.3/11.4/16.1/18.0 |
| 3 | 0.665/0.956/0.986/0.993/0.997 | 24.19/2.51/0.61/0.33 | 1.00/1.00/1.00/1.00 | 0.19/0.08/0.20/0.10 | 0.390/0.104/0.075/0.038 | 0.50/0.17/0.25/0.25 | 12/12/12/12 | 12/10/12/11 | 1.314 → 0.128 | 13.6/11.3/14.5/18.6 |
| 4 | 0.665/0.960/0.985/0.994/0.999 | 24.58/2.06/0.78/0.39 | 1.00/1.00/1.00/1.00 | 0.20/0.26/0.12/0.22 | 0.391/0.108/0.088/0.132 | 0.50/0.25/0.17/0.17 | 12/12/12/12 | 12/12/9/12 | 1.314 → 0.326 | 12.7/9.7/13.5/15.6 |

**q = 16** (3 rounds)

| seed | true-f HV / best-known by round (r0 … r3) | ΔHV/q by round (×1e-3) | unique/q | min pairwise u | min dist to evaluated | exact vertices | V1 cov95 | E1 cov95 | pm-opt V1 regret (B) r0 → last | propose s |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.665/0.977/0.992/0.999 | 19.47/0.92/0.48 | 1.00/1.00/1.00 | 0.17/0.16/0.05 | 0.390/0.090/0.062 | 0.44/0.25/0.12 | 16/16/16 | 16/15/15 | 1.314 → 0.048 | 13.2/12.1/18.6 |
| 1 | 0.665/0.979/0.992/0.996 | 19.57/0.84/0.27 | 1.00/1.00/1.00 | 0.16/0.15/0.08 | 0.392/0.073/0.063 | 0.38/0.25/0.25 | 16/16/16 | 16/15/14 | 1.314 → 0.002 | 14.3/12.9/20.6 |
| 2 | 0.665/0.971/0.990/0.998 | 19.12/1.14/0.55 | 1.00/1.00/1.00 | 0.17/0.15/0.07 | 0.391/0.067/0.050 | 0.50/0.19/0.19 | 16/16/16 | 16/15/14 | 1.314 → 0.319 | 15.1/13.7/24.0 |
| 3 | 0.665/0.976/0.990/0.996 | 19.44/0.82/0.40 | 1.00/1.00/1.00 | 0.18/0.07/0.16 | 0.390/0.075/0.084 | 0.38/0.38/0.12 | 16/16/16 | 16/15/15 | 1.314 → 0.002 | 16.2/11.9/19.3 |
| 4 | 0.665/0.966/0.989/0.999 | 18.80/1.45/0.60 | 1.00/1.00/1.00 | 0.17/0.20/0.06 | 0.391/0.074/0.062 | 0.38/0.25/0.06 | 16/16/16 | 16/14/16 | 1.314 → 0.505 | 16.2/13.7/19.0 |

### 1.5 Calibration at q ≠ 8

| q | C2 threshold (cov95 ≤ c) | P(Bin(q,0.95) ≤ c) | P at the q = 8 rule (cov ≤ 4) | C3 threshold (n3 ≥ m) | P(Bin(q,0.0027) ≥ m) | P at the q = 8 rule (n3 ≥ 3) | cov95 5–95 % band | 0.95 q |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 6.3e-06 | 1.0e+00 | 3 | 7.9e-08 | 7.9e-08 | 3–4 | 3.8 |
| 8 | 4 | 3.7e-04 | 3.7e-04 | 3 | 1.1e-06 | 1.1e-06 | 6–8 | 7.6 |
| 12 | 7 | 1.8e-04 | 1.6e-08 | 4 | 2.6e-08 | 4.3e-06 | 10–12 | 11.4 |
| 16 | 10 | 8.1e-05 | 3.7e-13 | 4 | 9.4e-08 | 1.1e-05 | 14–16 | 15.2 |

| truth | q | V1 cov95/q mean | V1 cov95 min | V1 rounds in band | E1 cov95/q mean | E1 cov95 min | E1 rounds in band | rounds | C2 q-scaled (any obj) | C3 q-scaled | C2 / C3 ledger (q = 8 constants) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| committed | 4 | 1.000 | 4 | 60 | 0.938 | 2 | 58 | 60 | 0 | 0 | 60 / 0 |
| committed | 8 | 1.000 | 8 | 30 | 0.925 | 5 | 29 | 30 | 0 | 0 | 0 / 0 |
| committed | 12 | 1.000 | 12 | 20 | 0.925 | 8 | 18 | 20 | 0 | 0 | 0 / 0 |
| committed | 16 | 1.000 | 16 | 15 | 0.933 | 11 | 13 | 15 | 0 | 1 | 0 / 1 |
| mmB | 4 | 1.000 | 4 | 60 | 0.967 | 2 | 59 | 60 | 0 | 0 | 60 / 0 |
| mmB | 8 | 1.000 | 8 | 30 | 0.946 | 5 | 29 | 30 | 0 | 0 | 0 / 0 |
| mmB | 12 | 1.000 | 12 | 20 | 0.942 | 9 | 18 | 20 | 0 | 0 | 0 / 0 |
| mmB | 16 | 1.000 | 16 | 15 | 0.950 | 14 | 15 | 15 | 0 | 0 | 0 / 0 |

Reading. V1: cov95 / q = 1 in every round of every q and truth (house-fit bands ≈ 6× too wide, 66 §A.0 item 3): the V1 gate has no power at any q. E1 (fit v2): cov95 / q mean 0.950 (mmB, q = 16) to 0.967 (mmB, q = 4), inside the Binomial(q, 0.95) 5–95 % band in 15/15 (mmB q = 16) and 13/15 (committed q = 16) rounds. q-scaled C2 fired in 0 rounds at every q and truth; q-scaled C3 fired once (committed q = 16 seed 2 round 2: E1 cov95 11/16, 4 of 16 with |z| > 3, rms z 2.34) — a REVIEW flag, never a stop, and the same mechanism as 66 §A.3 (the v2 GP under-estimates the E1 noise). The ledger's q = 8 constants do not transfer: at q = 4 "cov95 ≤ 4" is true in every round (120 of 120 flagged, false-alarm rate 1), and at q = 16 "n3 ≥ 3" has false-alarm rate 1.1e-5 instead of 1.1e-6. Tonight's ledger at q ≠ 8 must be read with the q-scaled thresholds of the first table (q = 16: C2 cov95 ≤ 10, C3 n3 ≥ 4). The `acquire_E._calibration` constants are not changed here.

### 1.6 Diversity and the re-proposal assert

No lane stopped on a `propose_round` assert: every lane of every q reached 48 new designs; no duplicate design inside a batch and no re-proposal of an evaluated design (the assert would have stopped the lane; `acquire_E` is unchanged).

| truth | q | rounds | unique/q min | min pairwise u median (min) | min dist to evaluated u min | exact vertices mean | replicate-collapse rounds |
|---|---|---|---|---|---|---|---|
| committed | 4 | 60 | 1.00 | 0.634 (0.048) | 0.026 | 0.24 | 0 |
| committed | 8 | 30 | 1.00 | 0.197 (0.071) | 0.026 | 0.25 | 0 |
| committed | 12 | 20 | 1.00 | 0.097 (0.029) | 0.029 | 0.23 | 0 |
| committed | 16 | 15 | 1.00 | 0.078 (0.028) | 0.030 | 0.27 | 0 |
| mmB | 4 | 60 | 1.00 | 0.751 (0.068) | 0.026 | 0.29 | 0 |
| mmB | 8 | 30 | 1.00 | 0.213 (0.048) | 0.022 | 0.28 | 0 |
| mmB | 12 | 20 | 1.00 | 0.148 (0.070) | 0.022 | 0.28 | 0 |
| mmB | 16 | 15 | 1.00 | 0.158 (0.053) | 0.050 | 0.28 | 0 |

Reading. The batch is diverse at every q: 1920 of 1920 proposed designs are unique within their batch, no pairwise distance is below 0.028 u, and no proposal lies within 0.022 u of an already-evaluated design (the re-proposal assert never fired). The minimum pairwise distance shrinks with q (median 0.75 at q = 4 to 0.16 at q = 16 on mmB): a larger sequential-greedy batch places its later members closer to its earlier ones, but 10–100× above the collapse threshold. The exact-vertex share is ≈ 0.27 at every q.

### 1.7 Posterior-mean-optimum V1 regret (B units; EMULATOR_BO.md §A.5 method; refit of the BO's V1 GP after each round)

| truth | q | r0 (start set) | after round 1 (mean) | at 48 new designs (mean) | 66's r0 plug-in (EMU_extras) |
|---|---|---|---|---|---|
| committed | 4 | 0.086 | 0.107 | 0.098 | 0.086 |
| committed | 8 | 0.086 | 0.118 | 0.140 | 0.086 |
| committed | 12 | 0.086 | 0.128 | 0.133 | 0.086 |
| committed | 16 | 0.086 | 0.133 | 0.178 | 0.086 |
| mmB | 4 | 1.314 | 1.011 | 0.125 | 1.314 |
| mmB | 8 | 1.314 | 0.859 | 0.039 | 1.314 |
| mmB | 12 | 1.314 | 0.619 | 0.189 | 1.314 |
| mmB | 16 | 1.314 | 0.618 | 0.175 | 1.314 |

Reading (mmB, the non-circular truth: V1 truth = fit v2, BO GP = house). The r0 plug-in puts the V1 optimum at 1.31 B regret (66 §A.5: 1.31 B). After ONE round the posterior-mean optimum regret is 1.01 (q = 4) / 0.86 (q = 8) / 0.62 (q = 12) / 0.62 B (q = 16): a larger first batch recovers more of the V1 misfit in one round. At 48 new designs every q is below 0.2 B (0.12 / 0.04 / 0.19 / 0.18 B); the committed truth stays at 0.10–0.18 B (its r0 plug-in is already 0.09 B). These are posterior-mean optima, not best-observed designs (66 §A.5 recommendation).

### 1.8 τ_res and the two-strike rule (REPORT-ONLY; τ_exact = 0 → cap-only tonight)

| truth | q | τ_res (HV units) | patience (2q evaluations) | gain/τ_res by round, seed 0 | min gain/τ_res over seeds × rounds | first two-strike fire: round (n new) per seed |
|---|---|---|---|---|---|---|
| committed | 4 | 4.426e+11 | 8 | 75.5/20.1/6.2/3.2/1.9/0.2/0.7/1.0/0.7/0.0/0.3/0.4 | 0.0 | r7 (n = 28), r11 (n = 44), r8 (n = 32), r7 (n = 28), r10 (n = 40) |
| committed | 8 | 4.426e+11 | 16 | 92.7/11.9/2.3/1.6/0.5/1.1 | 0.5 | —, —, —, —, — |
| committed | 12 | 4.426e+11 | 24 | 99.9/9.0/1.6/1.7 | 0.6 | —, —, —, —, — |
| committed | 16 | 4.426e+11 | 32 | 104.0/4.8/2.5 | 0.9 | —, —, —, —, — |
| mmB | 4 | 4.417e+11 | 8 | 72.1/25.3/7.6/2.2/2.8/1.8/0.4/1.0/1.2/0.1/0.1/0.4 | 0.0 | r11 (n = 44), r9 (n = 36), —, r11 (n = 44), r9 (n = 36) |
| mmB | 8 | 4.417e+11 | 16 | 94.5/14.2/2.8/0.9/2.1/1.9 | 0.2 | —, —, —, r6 (n = 48), — |
| mmB | 12 | 4.417e+11 | 24 | 102.5/9.7/1.9/1.2 | 1.2 | —, —, —, —, — |
| mmB | 16 | 4.417e+11 | 32 | 108.8/5.0/2.7 | 1.0 | —, —, —, —, — |

Reading. τ_res is the same ruler at every q (it depends on the start set, R and Σ_c only), but the gain it is compared with is a per-ROUND gain, so a larger q raises gain_k / τ_res by construction (math-log §9 item 5). Round-1 gains are 72–109 τ_res at every q; the two-strike rule (two consecutive rounds below τ_res) would first fire within 48 new designs on 5/5 (n new = 28–44) committed and 4/5 (n new = 36–44) mmB lanes at q = 4, on 0/5 committed and 1/5 (n new = 48–48) mmB lanes at q = 8, and never at q = 12 or 16 (0/5, 0/5, 0/5, 0/5): with patience 2q = 24–32 evaluations the rule cannot fire before n new = 24 (q = 12) or 32 (q = 16), and the gains were still ≥ 0.6 τ_res there. No τ scaling is applied; τ_exact = 0 keeps the real campaign cap-only, and this table is report-only.

![batch size committed](figs/fig_batch_size_committed.png)

![batch size mmB](figs/fig_batch_size_mmB.png)

## 2. Queue model (arithmetic from measured facts; no simulation)

| q | tasks (one track) | slots (one track) | tasks / slots (two tracks) | P(all q tasks fast) | round wall h (all fast / any slow) | lands (submit 02:00) all fast / any slow | core-h per round fast / slow / expected | rounds per 24 h fast / slow | rounds per 5 d fast / slow | core-h per 0.01 HV fraction at r1, mmB (fast / slow) | propose s (mean, mmB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 16 | 8 / 32 | 0.260 | 6.5 / 12.8 | 08:30 / 14:48 | 84 / 178 / 111 | 3 / 1 | 18 / 9 | 4 / 9 | 8.9 |
| 8 | 8 | 32 | 16 / 64 | 0.068 | 6.5 / 12.8 | 08:30 / 14:48 | 168 / 357 / 222 | 3 / 1 | 18 / 9 | 6 / 13 | 11.6 |
| 12 | 12 | 48 | 24 / 96 | 0.018 | 6.5 / 12.8 | 08:30 / 14:48 | 252 / 535 / 333 | 3 / 1 | 18 / 9 | 9 / 18 | 13.4 |
| 16 | 16 | 64 | 32 / 128 (at the observed ~130 ceiling) | 0.005 | 6.5 / 12.8 | 08:30 / 14:48 | 336 / 714 / 444 | 3 / 1 | 18 / 9 | 11 / 23 | 16.0 |

Facts from the repo. One PCM run = 5.1–5.5 h wall on a fast node (≈ 21 core-h) or 10.5–11.8 h on a slow node (≈ 44.6 core-h),
4 slots per task (`ERCOT_POOL_STANDINGS.md` §8, wave D: 15 fast rows, 6 slow rows → slow share 6/21 = 0.286). The acquisition is itself a
qsub job (`submit_state_E.py` 128–141: `-N methods_E_<arm>_s<seed>_acq_r<k+1> -pe smp 4 -r n`, ≈ 2 min); the array is `-t 1-{q}` with q read
from `arms_E.json` (`methods_E_array.sh`, `-q long -pe smp 4`, no `-tc`); the array holds on the acquisition job and the collector holds on
the array (`-hold_jid`). Tasks run in parallel, so the round ends with its slowest task: P(all q tasks fast) = (15/21)^q (the prompt's
rounded 0.71^q gives 0.25 / 0.06 / 0.02 / 0.004). Landing = 02:00 + start lag + 5.5 h (all fast) or + 11.8 h (any slow). The Gurobi license
cap is lifted (living report 2026-09-19b: "no `-tc` anywhere"). The strategy PROGRESS (admin bogp PROGRESS.md, screening_v3 entry) records
"the long queue is full at ~130 of our slots; plain qsub failed its pre-check 'no suitable queues', resubmitted with `-w n`": two tracks ×
q = 16 × 4 slots = 128 sits at that observed ceiling. `qquota -u ylu28` is the check before submission.

ASSUMPTIONS for Kay to correct: (1) the start lag is 1 h for every task (the queue starts all q tasks within 1 h of submission); (2) the
per-user slot cap is unknown here — the ~130 figure is one observation, not a published limit; (3) node speed is assigned independently per
task with the wave-D share; (4) the 2-min acquisition job and the collector are neglected in the landing time. Propose wall seconds (the
only compute that scales with q) are in the table: tens of seconds at every q, < 0.1 % of a round. "Rounds per 24 h = 3" is the arithmetic
ceiling for back-to-back fast rounds; in practice it is ≤ 1 per night, because every round passes the refit gate (collector → grade →
propose → Kay submits). A task that gets no slot at submission waits a full task wall: it lands 5.3–11.8 h after the first task frees a
slot (13:48–02:36 next day from the measured walls; ≈ 14:00–02:00).

## 3. Prior evidence (what the repo already has)

**(i) Prompt 21 was a smoke, not a study.** `trial_0826/campaign/analysis/bo_replay/REPLAY.md` §4: q-ParEGO (bo-gp T-M8) in candidates
mode on the RTS replay grid, n₀ = 8 random cells, q = 8, 2 rounds → 24 evaluations, 10 seeds, deterministic `MultiGridEvaluator` lookups,
M = 4. Its table: HV recovery at n = 24 0.941 (0.923–0.947) for q-ParEGO q = 8 vs 0.936 (0.921–0.940) for sequential ParEGO (20 seeds) vs
0.923 (0.914–0.932) for random; the file's own words: "Two batched rounds of 8 recover as much hypervolume as 16 sequential picks … This is a
smoke test of the implementation, not a Stage-2 claim." It used a different acquisition (q-ParEGO, kriging-believer fill), a different
problem (RTS lookup grid, M = 4, deterministic) and a different GP. That is why prompt 70 exists: the ERCOT question (qNEHVI, M = 2, d = 6
continuous box, Σ_c chatter, 48 Sobol starts) had no evidence of its own.

**(ii) math-log §8 (literature support).** The entries that exist: Daulton, Balandat, Bakshy, NeurIPS 2020 (qEHVI; introduces qParEGO;
arXiv 2006.05078) and NeurIPS 2021 (qNEHVI; arXiv 2105.08195; baselines incl. qNParEGO, all from 2(d+1) scrambled Sobol points);
"NSGA-II at small budgets" (statements in both Daulton papers that EAs need many evaluations; Konaković Luković et al., NeurIPS 2020);
fixed-budget comparison (Bartz-Beielstein et al. 2020 §5; Hansen et al., COCO 2021; Doerr et al., IOHprofiler). §8 records the papers as the
provenance of the qNEHVI comparator; it records no statement about batch q versus sequential selection at equal n. Nothing is added here.

**(iii) math-log §9 (the stop rule).** Item 5 of "what it cannot do": "Gains are per ROUND, so the rule depends on the batch size q"; the
validation design lists "q ∈ {4, 8}" as a sensitivity. Per prompt 70 §9.8 no τ scaling is invented: §1.8 tabulates gain_k / τ_res per q and
round and the n at which the two-strike rule would first fire; the rule's patience is 2q evaluations (two consecutive sub-τ rounds); it is
report-only tonight because τ_exact = 0 (`ercot_noise_exact_cov.csv` identically zero) makes the real campaign cap-only.
## 4. Parameters, seeds, SHAs, files

- Branch `ercot/70-batch-size`, worktree `RTS-GMLC-e70`, base `ercot/tx123` @ c1b1dd3; repo HEAD at report time 89a74dc.
  bo-gp-qparego 60e6328 (= `bogp_sha_expected`). Environment bogp-botorch: botorch 0.16.1, torch 2.12.0,
  gpytorch 1.15.2. Python `/opt/anaconda3/envs/bogp-botorch/bin/python`, `EMU_THREADS=2` per process (one process per (truth, q);
  the committed q = 8 control ran first and alone).
- Truths: `variant = committed` (`emulator_E_params_committed.json`: V1 house fallback, E1 fit v2; 66 §A) and `variant = mmB`
  (`emulator_E_params_v2both.json`: V1 AND E1 fit v2 — V1-v2 EXPLORATORY; BO GP house V1 / v2 E1 from `committed_configs.json`; 66 §A.5).
  Reference fronts frozen from `EMU_extras_committed.json` / `EMU_extras_mmB.json` (`hv_best_known`); fractions > 1 are reported as such.
- Grid: q ∈ {4, 8, 12, 16}, hard_cap = 48 / q, seeds 0–4, scenario s0 (clean). qNEHVI as pinned in `arms_E.json` (alpha 0, prune_baseline,
  cache_root, Sobol MC 128, 20 restarts × 512 raw, sequential, float64); acquisition seed 20261006 + 100 · seed + k; `torch.manual_seed` once per
  propose; bound cleanup `snap_bounds` (1e-12). Only `q` and `hard_cap` differ in `arms_E_q{4,8,12,16}.json` (copies; `arms_E.json` untouched).
- Noise: Observer key (3, seed, 0, VARIANT) with VARIANT 2 (committed) / 4 (mmB), stream `default_rng([6666, 3, seed, 0, VARIANT])` — the same
  key as 66 for each variant; the stream is NOT common across q (each round consumes q draws, so the k-th design of q = 4 r2 gets the draw that
  q = 8 r1 gives its (4 + k)-th design). Start set = the 48 n0_E designs with emulated values (`default_rng(6666)` first draw), identical for every q.
- τ_res: `tau_E.tau_res` (Σ_c[V1, E1], 1000 draws, `default_rng(20261006)`), report-only; τ_exact = 0 (cap-only). Posterior-mean-optimum V1
  regret: `qnehvi_E.fit_models` on the accumulated training set (V1 only, committed cfg / floor / fit definition), `emulator_E._pm_optimum`
  (optimize_acqf on PosteriorMean, 20 × 512, seed = acq seed + 1000), regret = (f_V1(u_pm) − f*_V1) / B_V1 against the truth of the variant.
- Baselines: 1000 replicates, `default_rng(20261166)`, 48 designs (vertices 48 of 64 without replacement; plug-in random 48 of the plug-in front;
  plug-in spread = 48 front quantiles in van der Corput order so every prefix spans the front); HV fraction at n = 0, 4, …, 48.
- Calibration thresholds: C2 c_q = largest c with P(Bin(q, 0.95) ≤ c) ≤ 4e-4; C3 m_q = smallest m with P(Bin(q, 0.0027) ≥ m) ≤ 1.1e-6 (§1.5).
  The ledger's C2/C3 (`acquire_E._calibration`, cov95 ≤ 4 / n3 ≥ 3) are reported as "q = 8 constants".
- Control: 5/5 committed q = 8 lanes compared with 66's s0 lanes on r1–r4 (true-f HV, observed HV, every design u, and
  `emulator_E_multi_committed.csv` hv_true_frac_best), PASS = True; `runs_compact/BS_control_check.json`.
- Re-rooting (§9.1 / §9.13): `acquire_E.Lane` root = `analysis/batch_size_E/emu_root/` (lanes `lanes/<variant>/q{q}/s{seed}`, waves
  `waves/methods_E_BS_<variant>_q{q}_s{seed}_r{k}`, its own `.gitignore` with the `extracts/methods_E_*/**/*.csv.gz` line that
  `wave_writer_E.assert_gitignore` requires). §9.13 named the parent directory and a `bs_E_` wave prefix; the lane root is one level down and
  the prefix is `methods_E_BS_` because `wave_writer_E.build_round_wave` asserts `wave.startswith("methods_E_")`. `emulator_E.run_multi` is never
  called. A write guard (`builtins.open`, `os.makedirs`, `shutil.rmtree`) refuses any write under `analysis/emulator_E/` or
  `analysis/methods_E/`, and a size + mtime snapshot of both trees is asserted unchanged after every lane (`read_only_trees_unchanged`).
- Files: `batch_size_E.py` (`--run --truth T --q Q`, `--control-check`, `--baselines`, `--collect`, `--figs`, `--report`),
  `report_batch_size_E.py`, `test_batch_size_E.py` (toy: budget bookkeeping, diversity metrics, q-scaled gates, two-strike bookkeeping, queue
  arithmetic, the write guard), `arms_E_q{4,8,12,16}.json`, `batch_size_E_lanes.csv`, `batch_size_E_summary.csv`, `batch_size_E_baselines.csv`,
  `batch_size_E_tau.csv`, `batch_size_E_calibration.csv`, `batch_size_E_queue.csv`, `runs_compact/` (one json per lane with every design, round
  record and calibration; baselines; the control check), `emu_root/` (55 ledgers, round records, waves with `objectives_EMULATOR.csv`),
  `figs/fig_batch_size_committed.png`, `figs/fig_batch_size_mmB.png` (assert-before-draw recomputes every plotted lane value from the wave files
  and the baselines from their seed). PROGRESS section at the top of `trial_0826/ercot/PROGRESS.md`.

Reproduce (bogp-botorch, from `trial_0826/ercot`; one process per grid, the control first):

    PY=/opt/anaconda3/envs/bogp-botorch/bin/python
    EMU_THREADS=2 $PY analysis/batch_size_E/batch_size_E.py --run --truth committed --q 8 && $PY analysis/batch_size_E/batch_size_E.py --control-check
    for t in committed mmB; do for q in 4 8 12 16; do [ $t$q = committed8 ] || EMU_THREADS=2 $PY analysis/batch_size_E/batch_size_E.py --run --truth $t --q $q & done; done; wait
    $PY analysis/batch_size_E/batch_size_E.py --baselines --control-check --collect --figs --report --recommend-q 12
    $PY -m pytest analysis/batch_size_E/test_batch_size_E.py -q -p no:cacheprovider

