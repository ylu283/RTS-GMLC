# PAIRS_77 — the BO pair for contrast B (prompt 77 §5.3; X only, before any BO hourly read)

Rows: 36 (`design_matrix_used.csv` of methods_E_qnehvi_s0_r1, methods_E_qnehvi_s0_r2, methods_E_qnehviB_s0_r1); SUSPECT from `pool_objectives.pool_row` through `ercot_gp_loader.suspect_flag` (S1 ∧ S2 ∧ S3a). SUSPECT rows: 0. No hourly table of any BO run was read by this script.

## Rule (verbatim)

Pair (a, b) with T̄ = (T_a + T_b)/2 ≥ 1,800 MW, |T_a − T_b| / T̄ ≤ 0.05, bus-120 share difference |Σ_{120 sites} mw^a / T_a − Σ_{120 sites} mw^b / T_b| ≥ 0.08, both non-SUSPECT, maximising the allocation distance Σ_s |mw_s^a − mw_s^b| / T̄; tie → lower key order (wave name, then index).

Eligible pairs: 9.

## Top 5 eligible pairs

| rank | a | b | T_a | T_b | T̄ | rel ΔT | share_120 a | share_120 b | Δshare | distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | methods_E_qnehviB_s0_r1:2 | methods_E_qnehvi_s0_r1:3 | 1932.0 | 1904.8 | 1918.4 | 0.0142 | 0.686 | 0.793 | 0.107 | 0.4687 |
| 2 | methods_E_qnehviB_s0_r1:11 | methods_E_qnehvi_s0_r1:12 | 1791.8 | 1827.4 | 1809.6 | 0.0197 | 0.740 | 0.827 | 0.087 | 0.4622 |
| 3 | methods_E_qnehvi_s0_r1:3 | methods_E_qnehvi_s0_r2:8 | 1904.8 | 1984.6 | 1944.7 | 0.0410 | 0.793 | 0.703 | 0.090 | 0.3072 |
| 4 | methods_E_qnehviB_s0_r1:2 | methods_E_qnehviB_s0_r1:3 | 1932.0 | 1849.4 | 1890.7 | 0.0437 | 0.686 | 0.817 | 0.131 | 0.2398 |
| 5 | methods_E_qnehviB_s0_r1:2 | methods_E_qnehvi_s0_r2:3 | 1932.0 | 1849.4 | 1890.7 | 0.0437 | 0.686 | 0.817 | 0.131 | 0.2398 |

## Chosen pair

**a = `methods_E_qnehvi_s0_r1:3`** (T 1904.8 MW, bus-120 share 0.793); **b = `methods_E_qnehviB_s0_r1:2`** (T 1932.0 MW, bus-120 share 0.686); distance 0.4687; share difference 0.107.

Per-site MW:

| key | mw_110 | mw_140 | mw_146 | mw_163 | mw_270 | mw_274 | pem_mw | suspect |
|---|---|---|---|---|---|---|---|---|
| methods_E_qnehvi_s0_r1:3 | 0.0 | 250.6 | 143.4 | 185.4 | 579.0 | 746.4 | 1904.8 | False |
| methods_E_qnehviB_s0_r1:2 | 338.6 | 0.0 | 268.0 | 0.0 | 579.0 | 746.4 | 1932.0 | False |

## Disclosure

A v1 reviewer ran this rule on X only and obtained `methods_E_qnehvi_s0_r1:3` (1,905 MW) vs `methods_E_qnehviB_s0_r1:2` (1,932 MW), distance 0.469, share difference 0.107; the executor's run is the one that counts. Executor's result equals the reviewer's pair (compared as an unordered pair). Orientation fixed here: a = the member with the larger bus-120 share, as in P and U where a is the bus-120 design.

## Read for B (fixed here)

Headline V1 and E1, each raw and H_C-scaled (e = relief / H_C, H_C per `waves/location_contrast_E/README.md`). The ≤ 5 % total-MW difference alone is worth ≈ 0.2 B_V1 per MW (prompt 61 P rows), so only the H_C-scaled residual is read for B.
