# ERCOT BO machinery — runbook (prompt 55 v3.1 + 72 v1.1; `analysis/methods_E/`)

Every Kay-side command, in order. Zero simulation is started by any script
here except `submit_ready_E.sh` (login node, literal `yes` not required — it
prints the state table and `qquota` first; use `--dry-run` to look).

Budget per round (standings 8 actuals): q runs (q = `arms_E.json["q"]`; the
plan §8 arithmetic is q = 8) x 5.3 h wall / 21 core-h on a fast node (group A)
or 11 h / 45 core-h on a slow node (group B) = **21–45 core-h per run, 170–360
core-h per round per lane at q = 8**, ~1 round per calendar day per lane; the
lanes of all arms run in parallel (q slots each). Tonight (72, AMENDMENT
2026-11-30 PROVISIONAL): two arms (`qnehvi` = track A V1 · E1, `qnehvi_B` =
track B), one seed lane each, cap 4, round 1 only, round 2 held for Kay.

## 0. Gates before anything runs (Part B, prompt 55 section 3; 72 §1.2)

| gate | file / decision | who |
|---|---|---|
| committed GP configs | the ARM's `committed_configs` (A: `analysis/ercot_gp/committed_configs.json`, 54 Part B; B: `analysis/rts_rule_E/committed_configs_trackB.json`, 71) | 54 / 71 |
| 52 frozen incl. the exact covariance | `analysis/noise_v3/ercot_noise.json`, `ercot_noise_exact_cov.csv` | 52 / 54 B step 0 |
| R | `waves/n0_E/landing_R.json` (53 landing) | 53 |
| E-D7 | `<committed configs>["E-D7_decided"]` = 32 or 48 (72 D1: 48, PROVISIONAL) | Kay / PI |
| E-D5 | moot under tau_exact = 0 -> cap-only (72 amendment line) | Kay |
| objective pre-flight (72 item 13) | every objective of the arm in its design space with a `status`, in `landing_R["R"]`, in the exact cov, a `pool_row` column | init |

`arms_E.json["part"] = "B"` makes `init` ASSERT all of the above for EVERY arm
(real loader, the arm's real configs, landing_R, exact cov, E-D7 decided, the
pre-flight; the memberships are printed). Part A (`"part": "A"`) runs on the
stub loader + placeholders and is for the dry round only.

Per-arm overrides (72 §1.1): `arms.<arm>.objectives / committed_configs /
design_space` take precedence over the top-level keys (`common_E.arm_cfg`);
the ledger records which source each came from (`arm_override_source`).

## 1. One-time environment check (login node)

    cd /groups/adowling/ylu28/RTS-GMLC-ercot          # the CRC clone (ercot/tx123)
    git pull --ff-only origin ercot/tx123
    cd trial_0826/ercot
    ARM=qnehvi SEED=0 bash analysis/methods_E/acquire_E_job.sh --check-env   # env BOGP_CRC_botorch + bo-gp SHA

The bo-gp clone (`arms_E.json["bogp_clone_crc"]`) must be at
`bogp_sha_expected` (60e6328…). A mismatch refuses: no mid-campaign brain swap.

## 2. T0 — init every lane + propose r1 (one authorized push, K6)

Locally (bogp-botorch) by the executor after Part B, OR on CRC by Kay:

    cd trial_0826/ercot
    /opt/anaconda3/envs/bogp-botorch/bin/python analysis/methods_E/acquire_E.py init-all --arm qnehvi
    /opt/anaconda3/envs/bogp-botorch/bin/python analysis/methods_E/acquire_E.py init-all --arm qnehvi_B
    /opt/anaconda3/envs/bogp-botorch/bin/python analysis/methods_E/acquire_E.py recompute-tau --arm qnehvi --seed 0
    /opt/anaconda3/envs/bogp-botorch/bin/python analysis/methods_E/acquire_E.py status

`init-all` writes, per lane `analysis/methods_E/<arm>/s<seed>/`: `ledger.json`
(R, tau_joint / tau_marginal computed ONCE from the start set, tau_res
(report-only, 72 D8, from `noise_sigma_c`), hv0, guardrail_mode monitor, the
C2/C3 thresholds at q, the pre-flight memberships), `tau_init.json`,
`ROUND_LOG.md`, `round_records.json` (r1), and `waves/<wave pattern>_r1/`
(design_matrix.csv with q rows, q retrofit dicts, predictions.csv,
manifest.json, README.md). With several seed lanes it asserts the r1 SETS
DIFFER across seeds (prompt 66 change 2c; pairwise disjointness was stricter
and fails legitimately on box vertices) and records the shared designs. The
r1 record also carries the D7 cross-arm duplicate report (count, index pairs,
u), the D4 re-optimisation record and the D6 incumbents. The arm README
(`<arm>/README.md`) carries the tau statement, the E-D5 line, the banned
framings and the M = 2 gate rates. **STOP — Kay action (K6):** commit + push
fast-forwarded into ercot/tx123 by the strategy session after a fresh rebase;
the CRC clone pulls. tau and R are appended to `ERCOT_BO_PLAN.md` as a dated
AMENDMENT. Never run `acquire_E.py run` from a worktree: `run` pulls and
pushes `cfg["repo_branch"]` (ercot/tx123) from whatever branch is checked out
(72 §7 items 6 / 14) — only from the tx123 checkout, `--no-push` locally.

## 3. Each round — Kay, on the CRC login node (~1 per calendar day)

    bash trial_0826/ercot/analysis/methods_E/submit_ready_E.sh --dry-run    # look
    bash trial_0826/ercot/analysis/methods_E/submit_ready_E.sh              # submit everything READY

Hold mode (default): for a lane whose round-k wave is `COLLECTED` (or has no
ledger yet), it submits the acquisition job (`acquire_E_job.sh`, grades k and
proposes k+1, `--no-submit`, commit + push), then the round-(k+1) array held
on the acquisition (`-hold_jid`) and the collector held on the array
(`-hold_jid`, `-M ylu28@nd.edu -m ea`). The array reads the design at task
start and fails loudly if the acquisition wrote none. Markers
`waves/<wave>/SUBMITTED` and `s<seed>/SUBMITTED_acq_r<k>` are committed, so a
re-run never double-submits. `--no-hold` submits only arrays whose design
exists (two visits per round). Every qsub carries `-w n` (72 §7 item 3: the
long queue was full at ~130 slots on 11-17 and plain qsub failed its
pre-check). Tonight (72 step 4) both visits use `--no-hold`: the design exists
before the first visit, and hold mode would queue the r2 array on the r1
acquisition before any HOLD marker exists.

**HOLD_FOR_KAY (72 D10).** With `arms_E.json["hold_after_round"] = k`
(tonight 1), the acquisition that grades round k proposes round k+1 and
writes `s<seed>/HOLD_FOR_KAY_r<k+1>.md` + `waves/<wave>/HOLD_FOR_KAY`.
`submit_ready_E.sh` prints `HOLD_FOR_KAY` for the lane and submits nothing;
the array exits 1 on the wave marker if it was queued anyway. Kay reviews the
round-k grading (ROUND_LOG.md: HV gain, tau ratios, C2/C3, guardrail flags,
calibration table, incumbents), then releases: `git mv
s<seed>/HOLD_FOR_KAY_r<k+1>.md s<seed>/HOLD_r<k+1>_RELEASED.md`, `git rm
waves/<wave>/HOLD_FOR_KAY`, commit, push, PROGRESS.md, `submit_ready_E.sh
--no-hold`. Until the marker exists nobody re-runs `submit_ready_E.sh` after
COLLECTED (in `--no-hold` mode a COLLECTED lane is READY_ACQ and would be
qsub'd).

Collector (`methods_E_collect.sh`): gate on every row's
`overall_simulation_output.csv` -> `extract_ercot.py --full` per row ->
`runtimes.csv`, `wallclock.csv`, `identity.txt` -> `pool_objectives.py
--run-dir -> pool_full_metrics.json` -> `extracts/<wave>/COLLECTED` ->
ercot-bot commit of the slim tables + json + marker (`*.csv.gz` stay in
`$GROUP` storage; `.gitignore` line `extracts/methods_E_*/**/*.csv.gz`), 5-retry
push. Identity: `--ruc_mipgap / --ruc_time_limit` from `waves/GAP_DECISION.json`
at run time (the array refuses without it); `SMOKE_GATE` on
`waves/smoke_v2/SMOKE_PASS`.

Acquisition job (`acquire_E_job.sh`): `run --round k --no-submit` = pull ->
**C1 ingest gate** (all q runs at the v3 identity, objectives finite, design
matrix == proposal, SUSPECT and shed checks) -> double-spend guards (incl.
"round k already graded": `grade_round` is idempotent and refuses a second
entry, 72 item 2) -> grade k (record_only) -> propose k+1 -> commit + push ->
STOP. A crash writes `s<seed>/WEDGED_r<k>.md`; a gate refusal writes
`FAILED_r<k>.md` and proposes nothing.

## 4. Grading: what the ledger records each round

`gain_k = HV_k - HV_{k-1}` over the accumulated lane set at the frozen R
(SUSPECT and R1-violating runs excluded), `gain / tau_joint`, `gain /
tau_marginal`, `would_stop_joint`, `would_stop_marginal` (stateless two-strike:
`(gain_k < tau) AND (gain_{k-1} < tau)`), `gain / tau_res` (report-only), the
joint-vs-marginal sensitivity column, `first_fire_round` per ruler,
`n_outside_ref`, calibration z-stats with the **C2** (covered <= C2(q) of q,
any objective) and **C3** (>= C3(q) of q with |z| > 3, any objective) REVIEW
flags — q = 8: 4 of 8 / 3 of 8 (plan 6.4); other q by the binomial rule
(72 D11, `arms_E.json["calibration"]`) — `replicate_c2` (72 D5: C2 fired AND
the batch had replicate slots; cov95 split new / replicate), R1 violations,
SUSPECT keys, the R2 flag, and the 72 D9 round flags R3 (> 1 MWh), N3
(> base + 2 B_N3) and N1_off (a) (dN1_off >= 462.7 line-h) read per run from
`pool_full_metrics.json` when it carries R3 / N3 / N1 / N4, else from
`pool_objectives.pool_row` on the committed slim tables (N1_off (b) / (c)
are analysis-time). The rule NEVER halts and C2/C3/D9 NEVER halt; every lane
runs to `hard_cap` (DONE.md). If tau = 0 (all exact zero): `gain_tau` is null,
`would_stop` is false — budget-cap-only, the cap governs; E-D5 is moot under
tau_exact = 0 (72 amendment line). Where Sigma_exact > 0 (scratch / dry
round) both E-D5 readings of a fire stay in the README.

**Re-proposal rule (72 D4) and incumbents (D6).** A proposed design within
`reproposal.radius_u` = 0.05 (u, Euclidean) of an evaluated design or of
another design of the batch is re-optimized ONCE for that slot
(`optimize_acqf(q = 1, X_pending = the other designs)`, seed + 1000 + slot;
`reopt_slots` with acq before / after); if still within the radius it is kept
as a replicate (`replicate_slots`; an exact duplicate fills the design
matrix's `replicate_of` with the evaluated key, in-batch duplicates with the
earlier row of the wave); `n_replicate_slots > q / 2` = REVIEW. Never an
assert; ledger keys `<wave>:<i>` stay unique. Incumbents are listed in
ROUND_LOG.md by the posterior MEAN of the pre-round GP (non-dominated subset +
knee K1 / K2 of prompt 68, `n_replicates` column), never by best observed
alone. Cross-arm duplicates (D7) are REPORTED in the r1 record; shared runs
are deferred — both arms run in full.

## 5. HALT FOR DECISION (plan 1.2 / 1.3) — the only machinery halts

`s<seed>/HALT_FOR_DECISION.md` is written when, in ONE round, >= 2 runs have
shed > 1 MWh or >= 2 runs are SUSPECT. The round is graded and recorded;
nothing is proposed; `propose` / `run` refuse while the file exists;
`submit_ready_E.sh` prints HALT and submits nothing for that lane. Kay
decides (continue / change the config by a dated plan amendment / stop the
lane), renames the file (`HALT_FOR_DECISION.md` -> `HALT_r<k>_DECIDED.md`,
the text the marker itself prints), records the decision in `PROGRESS.md`,
and re-runs `submit_ready_E.sh`. The cost objective is never switched
mid-campaign. (HOLD_FOR_KAY, section 3, is not a halt: the round is proposed
and only its submission waits.)

A SINGLE shed violation does not halt: the run is marked infeasible-for-claims
and excluded from fronts/HV, and from the NEXT round the lane's acquisition is
constrained qNEHVI (shed GP, shed <= 1 MWh; `guardrail_mode: constrain` in the
ledger; `settings.constraint` in the round record). R2 > 312.16 MWh (2 x
base_v3 156.08, design space 2026-11-24), R3, N3 and N1_off are round flags
only.

## 6. Stop a lane now / recover

    touch analysis/methods_E/qnehvi/s<seed>/STOP      # next acquisition writes DONE.md and proposes nothing
    qdel <array/collector/acq JIDs from the SUBMITTED markers>

Never re-run an acquisition for a round that already proposed (the
double-spend guards refuse: record / wave dir / `qstat -r` full job name).
A FAILED wave (missing rows): resubmit the missing tasks ONCE by hand
(`qsub -wd waves -v WAVE=<wave> -t <i> -N <wave>_array analysis/methods_E/methods_E_array.sh`),
then the collector; remove the `FAILED_<wave>.md` marker when it lands.

## 7. Local tests (bogp-botorch, by file name)

    cd trial_0826/ercot
    /opt/anaconda3/envs/bogp-botorch/bin/python -m pytest tests/test_methods_E_tau.py tests/test_methods_E_hv.py \
        tests/test_methods_E_wave.py tests/test_methods_E_acquire.py tests/test_methods_E_partb.py \
        analysis/emulator_E/test_emulator_E.py analysis/emulator_E/test_knee_E.py -q -p no:cacheprovider
    /opt/anaconda3/envs/bogp-botorch/bin/python analysis/methods_E/dry_round_E.py      # pinned-settings dry round (~25 min)

The acquisition tests swap the 100-s botorch call for a cheap stand-in except
`test_real_fast_acquisition_init_and_r1`; `dry_round_E.py` runs the real
pinned settings and writes `DRY_ROUND_REPORT.md` (aligned with the "sets
differ" assert, D4 / D9 / D10 lines). `test_methods_E_partb.py` (72 phase 1)
covers the per-arm overrides with a fake second arm, q general + the C2/C3
table, D4 / D5 / D6 / D7 / D8 / D9 / D10, the Part B refusals, the injected
loader, `-w n`, and a REAL-loader ingest of a fake `__ALL__` methods_E wave
copied from one n0_E run (on a mirror of the live tree; skipped where the
n0_E extracts are absent).
