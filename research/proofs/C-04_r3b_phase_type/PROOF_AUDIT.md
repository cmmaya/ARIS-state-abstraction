# PROOF_AUDIT — C-04 (R3b phase-type exactness)

Target: research/proofs/C-04_r3b_phase_type/main.tex (draft by /proof-writer, S6, 2026-11-07).
Reviewer route (D-012): backend codex, tool `mcp__codex__codex`, model `gpt-6-astra`, `model_reasoning_effort: xhigh`, `features.shell_tool: false`, sandbox `read-only`, all material pasted inline (full proof + C-04, C-26, D-004, D-010, D-013, R2, R3, R3b, Fig. 2 parameters, BPMN+OPT latency paragraph, C-01 Lemma R4 / Theorem / Cor. 324, C-03 Def. residual law, E2, E6, Lemma memorylessness, Def. inter-event kernel, Def. step, Prop. ground, Lemma lumpability, Thm r3). RENDER_HTML = false.
Effort that actually ran: appliedCaps = "features.multi_agent forced false" on all 3 calls (effort xhigh as requested; no effort cap reported). Exact runtime model ID not exposed by the bridge.
Phase 0.5: PROOF_SKELETON.md built by the executor sequentially (Tier 3); coverage_complete = true (source units only).

## Round 1 (2 fresh calls, same checklist A–H)

- Pass A (Groups A+B), threadId 01a1b7ab-dc20-7ed0-ab23-535a3ee3df9d. Verdict FAIL: CRITICAL 1 (PA-01), MAJOR 1 (PA-02), MINOR 2 (PA-03, PA-04) + notation table. Reviewer: "The kernel-level lumpability argument is sound"; race lemma (iii) "sound", no illegal interchange.
- Pass B (Groups C+D), threadId 01a1b7bc-740e-7170-8496-15eede28fd2c. Verdict FAIL: CRITICAL 2 (PB-02, PB-03), MAJOR 1 (PB-01), MINOR 3 (PB-04–PB-06). All numbers independently confirmed (503,424; 9,065; 259; Erlang (27,9),(48,12),(75,15),(108,18); P(D≤2)=0.0282338981; separating probability 0.000374862264540157, also via a closed form).

### Merged issue list

| Id | Source | Severity | Status / impact | Category | Location | Issue |
|---|---|---|---|---|---|---|
| M1 | PA-01 | CRITICAL | UNJUSTIFIED / GLOBAL | LOGICAL_GAP | P5(a), prop:markov, prop:belief | Innovation family 𝓘 described as durations and marks only; policy draws not guaranteed independent of the initial remaining paths. Counterexample (verified): ρ_A = −λ⁻¹ log U₁, policy picks o₁ iff U₁ ≤ e^{−λ}; then P(τ<1 ∣ a₁=(1,o₁)) = 0 ≠ 1−e^{−λ}. |
| M2 | PB-02 | CRITICAL | INVALID / LOCAL | DIMENSION_TRACKING | Claim (2) | Displayed abstract state omitted the arrival phase j_A (needed for a PH arrival; counterexample: Erlang-2 arrivals, phase 1 vs 2 give different τ laws). Formal φ_PH was correct. |
| M3 | PB-03 | CRITICAL | INVALID / LOCAL | SCOPE_OVERCLAIM | Claim (3), Status (i) | Non-observability and failure of history-conditioned factorization asserted categorically; false when every m_f = 1. |
| M4 | PB-01 | MAJOR | OVERSTATED / GLOBAL | SCOPE_OVERCLAIM | Status, R3b wording | "Replace elapsed time with the phase index" is not a map on the observable state (Erlang-2 belief (1/(1+νa), νa/(1+νa))). Theorem holds on the phase-augmented domain. |
| M5 | PA-02 | MAJOR | UNJUSTIFIED / LOCAL | REFERENCE_MISMATCH | prop:uniform | Cited C-03 Prop. ground(a), whose E6 hypothesis was not discharged for the comparison state. |
| M6 | PA-03 | MINOR | UNCLEAR / COSMETIC | REGULARITY_GAP | lem:real(a) | χ argument contained the fired clock's phase 0 ∉ [m_f]. |
| M7 | PA-04 = PB-05 | MINOR | OVERSTATED / COSMETIC | UNJUSTIFIED_ASSERTION | def:kappa, prop:markov | "κ̂ never reads an elapsed time": true of the race weights, not of the full output kernel. |
| M8 | PB-04 | MINOR | UNCLEAR / LOCAL | HIDDEN_ASSUMPTION | lem:real(a) | Unhatted conditioning field; must be phase-informed. |
| M9 | PA table + PB-06 | MINOR | UNCLEAR / COSMETIC | notation | various | β as discount and as probability row; T_A clash; p = 1/2; ψ_R3b keeps ages; stopped σ-field conventions; K ∈ ℕ incl. 0. |
| M10 | PA + PB scope notes | MINOR | UNCLEAR / LOCAL | rigor/scope | lem:lump, lem:ph, rem:scope, prop:belief | Immediate branch relied on a model-specific fact; positive PH density not proved; representation dependence; value-inequality direction; H = 200 / truncation scope; restarted arrival phase in prop:belief(b). |

Totals after merge: FATAL 0, CRITICAL 3, MAJOR 2, MINOR 5. No counterexample to the main theorem (thm:r3b) or to prop:markov under the intended assumptions.

### Phase 1.5 counterexample log (both reviewers)
- Initial residual encoded in U₁ → breaks prop:markov under the duration/mark-only reading of 𝓘 (M1; verified). Closed by the revised P5(a).
- Erlang-2 arrival, both oncologists idle, assign one → omitting j_A merges different τ laws (M2; verified).
- All m_f = 1 → refutes categorical non-observability wording (M3; verified).
- Erlang-2 belief at a > 0 → no observable elapsed-time-to-phase map (M4).
- Same phases, different elapsed coordinates → raw κ̂ differs, projected kernel equal (M7).
- Two-phase exponential representation α=(1/2,1/2), T=[[−2,1/2],[1,−3/2]] → representation dependence (M10).
- Passed (no break): one-phase models, reducible PH representations, zero exit rates in intermediate phases, zero entries of α, immediate sequential assignments, postpone at every opportunity, N = ∞, infinite undiscounted cost (R = −∞ allowed), Erlang age 0 (phase known; prop:obs requires a > 0), K = 0, uniform vs Erlang separation.

## Fixes (applied before round 2)

### Fix 1 (M1, CRITICAL) — STRENGTHEN_ASSUMPTION (made explicit)
BEFORE: P5 said 𝓘 "indexes only durations and marks that start after time 0". WHY WRONG: the policy draws were then not covered by (a); an action could reveal an initial residual. AFTER: P5 defines 𝓘 = ((Π^A_i),(Π^f_s),(k_i,ξ_i),(U_n)), "including the policy draws"; (a) requires 𝓘 (policy draws included) ⟂ Ĝ₀ ∨ σ(X⁰) and states the counterexample. Empty start still satisfies it. Corrections list the item. DOWNSTREAM: prop:markov, thm:r3b (second display), prop:belief, prop:obs — no change of their statements (they already assume P5).

### Fix 2 (M2, CRITICAL) — correct the Claim
Claim (2) now shows (n₁,n₂,b̂_{o1},b̂_{o2},j_A) and says j_A is constant on Fig. 2 (m_A = 1), so 503,424 is unchanged.

### Fix 3 (M3, CRITICAL) — WEAKEN_CLAIM
Claim (3): "In general the phase index is not observable (for Erlang services of order ≥ 2 it is not, at every positive elapsed time)". Status (i): history-conditioned law = mixture of the phase-level kernel over the belief; the state is not observed when some belief is non-degenerate; when every m_f = 1 both information sets give the same abstract state.

### Fix 4 (M4, MAJOR) — WEAKEN_CLAIM
Status: PROVABLE AS STATED for C-04's wording on the phase-augmented PH model; the catalog wording is corrected. Corrections: precise rule (fixed phase-augmented PH reference model; delete running-clock elapsed times keeping current phases; zero loss relative to that model, its representation and the phase-informed information set), with the Erlang-2 belief example.

### Fix 5 (M5, MAJOR) — ADD_DERIVATION
prop:uniform compares the two one-step kernels directly (C-03's P_G via its inter-event kernel with residual laws F_A^{[e]} = Exp(1/10), F^{[0]} = U(2,4); P̂ via κ̂ and lem:race), no policy-level result. T_A renamed D_A. Closed form (9/9.1)^27 Q₂₇(18.2) − e^{−0.2} Q₂₇(18) added.

### Fixes 6–10 (MINOR)
M6: lem:real(a) uses ((X_l(E))_{l≠I}, j_I). M7: def:kappa, prop:markov and the strategy say "race weights"; the projected kernel is free of deleted coordinates. M8: lem:real(a) declares a generic σ-field satisfying the hypothesis (phase-informed in applications). M9: probability rows renamed η; notation paragraph in P2 (p = 1/2 on Fig. 2); def:info explains stopped σ-fields and the stopped-sequence space; def:r3b keeps ages until R4. M10: new hypothesis (M4) in lem:lump, checked in thm:r3b; lem:ph(b) proves density > 0 for s > 0; rem:scope (iii) representation example; rem:scope (ii) value direction; rem:scope (iv) H = 200 and truncation not claimed; prop:belief(b) handles the restarted arrival phase.

Compile check: clean (16 pages, no errors or undefined references).

## Round 2 (1 fresh call: fix re-review + Phase 3.5; NOT blind, D-012)

threadId 01a1b7ce-31f7-7213-b525-1293a6ee58e2. The prompt contained the merged issue list, the fix summaries and the full revised proof. Phase 3.5's independent check of the CRITICAL fixes ran inside this call and is therefore not blind (D-012).
- M1–M10: all CLOSED. Independent re-checks of M1 (conditional product law after randomized decisions), M2 (Erlang-2 arrival phase retained), M3 (Erlang posterior, exceptions a = 0 and m_f = 1 respected) passed.
- Global closure: statement–conclusion match confirmed for every result; no silent assumption strengthening (P5(a) explicit, P5(c) localized, M4 stated and discharged); edge cases (immediate epochs, postpone, N = ∞, m_f = 1, K = 0, β = 0) covered; no dependency cycle.
- New issues: N1 MINOR (lem:race(iii): admissible test-function class not stated), N2 MINOR (Q₂₇ not defined explicitly). Raw verdict WARN.

### Fixes after round 2 (not re-reviewed)
N1: "For every collection of bounded Borel functions G_l on the corresponding phase-path spaces" (reviewer's wording). N2: "Q_k(x) := Pr(Poisson(x) ≥ k) = 1 − e^{−x} Σ_{r<k} x^r/r!" (reviewer's wording). Recompiled clean. A round-3 call to re-review these two wording fixes would need the user's OK (D-012); not requested.

## Acceptance gate
1. Zero open FATAL/CRITICAL: yes.
2. Every result has explicit hypotheses, justified interchanges, discharged hypotheses at applications: yes (round 2, with N1 fixed).
3. Big-O statements: none.
4. Counterexample pass: executed on all key lemmas (log above).
**Gate: PASS** (raw round-2 reviewer verdict WARN for two MINOR wording issues, fixed with the reviewer's wording).

## Proven / assumed / open
- Proven (on the phase-augmented PH model, fixed representation, phase-informed information): the phase-augmented configuration is a Markov state (prop:markov); deleting running-clock elapsed times, and then R1, R2, R4, is exact for (next abstract state, τ, R) jointly (thm:r3b); 503,424 / 9,065 Cartesian counts at K = 5 (cor:count); under history-only policies the phase belief is b_f(a) and the observed process is C-03's elapsed-time SMDP with PH laws (prop:belief, prop:obs); the PH and uniform one-step laws differ at a feasible Fig. 2 pair (prop:uniform).
- Assumed: P1–P6 (notably P5(a) with policy draws; P5(c) for the belief results); D-013 reading (confirmed by the user 2026-11-08) for the claim that only history-only policies are implementable.
- Open / not claimed: C-26 (model-only vs belief treatment); PH fitting-error bound to simpn's uniform model; C-02 analogue for PH (finite H needs time to horizon); uniformization (C-06); minimality of φ_PH; truncation loss (R7); PH model not implemented in simpn.

## Post-audit edit (2026-11-08)
- rem:scope: "D-013 (needs user confirmation)" → "D-013 (confirmed by the user 2026-11-08)". Wording only, no mathematical change, not re-reviewed. Audited main.tex sha256 96e238f1…94ea; current 7c798bae…de0e.

## Migration 2026-11-08 (C-37: proof-to-paper conventions P1–P4)
- P1: 27 labels prefixed `c04:`; 130 `\ref`s updated; cross-proof references: 12 quoted references to C-01/C-03 results → `\texttt{c01:…}`/`\texttt{c03:…}`, plus the Sources lines. State files and logs keep the old names.
- P2: `\input{../macros.tex}` after the packages; local copies removed: \N \R \Rp \idle \Mom \Exp \Law \dead \noop \Jk (10); local: \PH \one \hY \hy \hx \hk \hG \hH \Fam.
- P3: Corrections tagged (R3b wording and k = 1/CV²: catalog already updated); scope section c04:sec:scope: C-26; PH model not in simpn → C-06, C-32; quadrature value → results JSON; standard facts used by name (project convention, not open).
- P4: experiments/results/proofs/c04_r3b_phase_type.json (K = 5; Erlang orders 27/48/75/108; Cartesian 503,424 / 9,065; c04:prop:uniform 3.749e-4, re-computed 3.74862e-4, vs 0) → `\resProofsCZeroFourRThreeBPhaseType…`
- S: summary.tex written (c04:prop:markov, c04:thm:r3b, c04:cor:count, c04:prop:belief, c04:prop:obs, c04:prop:uniform); statement blocks copied verbatim (diff-checked).
- No mathematical change: every theorem/lemma/proposition/corollary/definition/assumption block equals the block at HEAD d668747 once the `cNN:` prefixes are removed, except cross-proof references that were rewritten as labels (checked by script). Not re-reviewed (README: renaming labels and macros needs no re-check; no Codex call, D-012).
- Compiles clean (pdflatex twice; no undefined or multiply defined references). No label is shared with another research/proofs/*/main.tex.
- main.tex sha256 after migration: f2b423d4f3dc8b3b24aeb1aeb47294c51ec4b1c17470467d584d9900a3e1e509.

## Diff-only re-review (C-39) · 2026-11-08
- **Route (D-012, 2026-11-08 amendment):** 1 fresh `mcp__codex__codex` call, `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Material inline: per fix, the issue as the reviewer stated it (from this file), the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort xhigh as requested). Reviewer-Model line: `unavailable`, so the model is `gpt-6-astra` by route only.
- **Fixes covered:** N1 (MINOR, c04:lem:race(iii) test-function class) and N2 (MINOR, definition of Q_k in c04:prop:uniform). Before-text **reconstructed** from "Fixes after round 2" above (the inserted clauses absent; the pre-fix main.tex was never committed); the prompt said so. After-text and touched statements (c04:lem:race and c04:prop:uniform, each with its proof) from the current main.tex (sha256 f2b423d4…e509, unchanged by C-39). The post-audit D-013 wording edit and the C-37 migration need no call (no math change).
- **threadId:** `01a1beaa-386c-7052-b266-273a5ece68a8`
- **Verdict: PASS.** N1 **CLOSED** (bounded Borel G_l is the class the Markov-property and monotone-class argument needs; selection-bias attempt with G_2 = 1{ω(u) ≠ 0} on two exponential chains fails; r = 1 gives empty products). N2 **CLOSED**: the reviewer re-derived by parts ∫₀² F_D(t)(1/10)e^{−t/10}dt = (9/9.1)²⁷Q₂₇(18.2) − e^{−0.2}Q₂₇(18) for D ~ Erlang(27, 9), with F_D(t) = Q₂₇(9t), and Pr(D ≤ 2) = Q₂₇(18); the k = 1 off-by-one check gives Q₁(x) = 1 − e^{−x}. No new issue. main.tex not changed.
