# PROOF_AUDIT — C-03 (R3 on elapsed time)

Target: research/proofs/C-03_r3_elapsed_time/main.tex
Run: scheduled task `c03-proof-run`, 2026-11-07 (user not present).
Reviewer route (D-012): backend codex, tool `mcp__codex__codex`, model `gpt-6-astra`, `model_reasoning_effort: xhigh`, `features.shell_tool: false`, sandbox `read-only`, all material pasted inline (full proof + C-03, X-008, D-003, D-010, D-011, R3, R3b, Fig. 2 parameters, Def. 2 quote, C-01 A1–A7 / Lemma R4 / Theorem excerpts). RENDER_HTML = false.
Effort that actually ran: appliedCaps = "features.multi_agent forced false" on every call (effort xhigh as requested; no effort cap reported as applied). Exact runtime model ID not exposed by the bridge.

## Round 1 (2 fresh calls, same checklist A–H)

- Pass A (taxonomy Groups A+B), threadId 01a1b51a-3ced-7b13-8587-b72663c5c79e. Verdict FAIL: CRITICAL 3 (A-1, A-2, A-3), MINOR 3 (A-4, A-5, A-6). Reviewer: "The conditional race calculation and the central belief invariant are sound"; no counterexample to the main R3 exactness claim.
- Pass B (taxonomy Groups C+D), threadId 01a1b52d-7b83-74d1-86b4-1edd86d60243. Verdict FAIL: CRITICAL 2 (B-01, B-02), MAJOR 4 (B-03–B-06), MINOR 1 (B-07). Reviewer: "The main elapsed-time lumping argument is sound under its explicit assumptions"; numerics of Prop. counter confirmed (0.02379064549…).

### Merged issue list (duplicates merged, higher severity kept)

| Id | Source | Severity | Status / impact | Category | Location | Issue |
|---|---|---|---|---|---|---|
| M1 | A-1 | CRITICAL | INVALID / LOCAL | REGULARITY_GAP | Thm r3 (K1), Def r3 | ψ, θ̄, J̄ used on flowed configurations θ_s y that can leave 𝒴° (e.g. U(2,4) service at elapsed 3.9 flowed by 0.2). Counterexample to the domains (verified). |
| M2 | A-2 | CRITICAL | INVALID / LOCAL | LOGICAL_GAP | Prop ground(a), decision step | Predicate "last action not ⊥" wrong after a postponement followed by an event. Counterexample (verified). |
| M3 | A-3 = B-04 | CRITICAL | INVALID / LOCAL | LOGICAL_GAP | Prop residual | Witness gave a residual to the idle o₂ and ρ_{o1} = 0.7 outside the support for σ < 1.3. Conclusion unaffected. |
| M4 | B-01 = A-4 | CRITICAL | INVALID / LOCAL | HIDDEN_ASSUMPTION | Prop latent, last sentence; Prop ground decision step wording | "Exponential residual independent of H_ℓ" false for service clocks whose rate depends on the observed type. Counterexample (verified). |
| M5 | B-02 | CRITICAL | UNJUSTIFIED / GLOBAL | SCOPE_OVERCLAIM | Remark a4, Status | "C-01's A4 caveat discharged" overclaimed: Cor. info needs the abstract state and action to be measurable in the smaller information set; not shown for the paper's observation model. |
| M6 | B-03 | MAJOR | UNJUSTIFIED / LOCAL | REFERENCE_MISMATCH | Remark paper, Corrections (3) | Fig. 3 conditions on a calendar entry; that does not show the policy observes it. "Conflict" not supported. |
| M7 | B-05 | MAJOR | UNJUSTIFIED / LOCAL | MISSING_DERIVATION | Def step, Thm r3 (K3) | Postpone semantics / K3 for ⊥ not verified. (Δ(x,⊥)=x was in main.tex but missing from the pass-B transcription; the K3 check for ⊥ and the "⊥ never immediate" rule were indeed missing.) |
| M8 | B-06 | MAJOR | UNJUSTIFIED / LOCAL | HIDDEN_ASSUMPTION | Thm r3 simpn sentence | simpn's implementation satisfying E2/E6 independence is not verified; marginal laws alone do not imply it. |
| M9 | A-5 | MINOR | UNCLEAR / LOCAL | QUANTIFIER_ERROR | Lemma lump (K3) | g_x(⊥)=⊥ undefined when ⊥ not allowed. |
| M10 | A-6 | MINOR | UNCLEAR / LOCAL | UNPROVEN_SUBCLAIM | Cor info, C-01 extension | Imported C-01 identity and its hypotheses not stated. |
| M11 | B-07 | MINOR | UNCLEAR / LOCAL | HIDDEN_ASSUMPTION | Prop ground(b), Thm r3, Cor info | G_n (post-action) vs G_ℓ (transition) notation; a_n must be measurable. |
| M12 | A defs | MINOR | UNCLEAR / COSMETIC | — | various | E6/E7 numbering; "unused innovations" = re-indexed tails; latency on the event "clock running"; N = 0 convention; r ≥ 1 in Lemma race; reward sign vs simpn. |

Totals after merge: FATAL 0, CRITICAL 5, MAJOR 3, MINOR 4.

### Phase 1.5 counterexample log (from both reviewers; none against the main theorem)
- Memo: deterministic and lattice durations fail the premise; no break.
- Race: single clock, disjoint supports, singular atomless laws; formula holds.
- Non-explosion: near-zero and infinite-mean interarrivals; no break.
- Ground invariant: history-dependent service families preserve the conditional invariant; break only the unconditional-independence wording (M4); postpone + arrival breaks the transition predicate (M2).
- Latent: posterior mean/quantile predictors; no positive-probability equality.
- R3 (Thm r3): mixed exponential/uniform clocks expose the domain issue (M1), not a failure of exactness.
- Counter: σ = 0, 1, 1.5, σ ↑ 2 all match; σ > 2 out of stated range.
- Residual: σ = 0 and idle o₂ expose M3; repaired witness works.
- Observation: hiding service age from a smaller information set (M5); correlated draws with right marginals (M8); pre-action conditioning of a randomized action (M11).

## Fixes (applied before round 2)

### Fix 1 (M1, CRITICAL) — ADD_DERIVATION
BEFORE: θ̄, arr̄, dep̄ and ψ used on 𝒵 = ψ(𝒴°) only. AFTER: ψ_R3 defined on the ambient 𝒴; θ̄, arr̄, dep̄ defined on 𝒵^amb = ψ(𝒴); commutation holds for every y ∈ 𝒴; κ̄ constructed as a kernel from 𝒵 to ℝ≥0 × 𝒵^amb and shown carried by ℝ≥0 × 𝒵 because κ(y,·) is carried by ℝ≥0 × 𝒴°. Standard-Borel proof of 𝒵, 𝒵^amb via canonical representatives 𝒴₀ (deleted coordinates = 0), Borel injection, Lusin–Souslin; w̄_i measurable via the Borel inverse.

### Fix 2 (M2, CRITICAL) — ADD_DERIVATION
Decision predicate now: transition ℓ+1 is a decision iff Mom(Y*_ℓ) and transition ℓ is not itself a ⊥ decision (after ⊥ comes an event, after which a decision follows if Mom holds). H_ℓ-measurable.

### Fix 3 (M3, CRITICAL) — ADD_DERIVATION
Prop residual witness: x_{1.5}, pre-action residuals (ρ_A, ρ_{o1}) = (0.5, 0.7) or (2, 0.7); o₂'s new service drawn after the action, U(4,6) ≥ 4. τ = max(ρ_A, 0.7) ∈ {0.7, 2}.

### Fix 4 (M4, CRITICAL) — WEAKEN_CLAIM
Prop latent: conditional law Exp(r_f) with history-dependent rate for service clocks; unconditional independence only for the arrival clock (fixed rate). Statement now on the event "clock i running": P(i running, ρ_i = Z) = 0. Prop ground decision step: new service residual "conditionally on H_ℓ ∨ σ(U_n)" independent, not "of everything".

### Fix 5 (M5, CRITICAL) — WEAKEN_CLAIM
Remark a4, Status, Corrections: C-01's A4 caveat only partially discharged — the residual-exclusion part (modulo Interpretation I). The full-history part remains an assumption; Cor. info only weakens the requirement to measurability of (abstract state, abstract action). Named the unverified points (elapsed service times not in O_t; whether O_t records which type each oncologist serves).

### Fix 6 (M6, MAJOR) — WEAKEN_CLAIM
Remark paper and Corrections: Fig. 3 conditions on a calendar entry; the excerpt does not settle observability; no conflict claimed.

### Fix 7 (M7, MAJOR) — ADD_DERIVATION
Def step: ⊥ is never immediate (runs to at least the next event). Thm r3 (K3): Δ̄(z,⊥) = z and g_x(a) = ⊥ iff a = ⊥.

### Fix 8 (M8, MAJOR) — WEAKEN_CLAIM
Thm r3's simpn sentence is now conditional on E2/E6 structure; Open risks: simpn's independence of draws assumed, not verified.

### Fix 9–12 (MINOR)
- M9: (K3) rewritten as "g_x(a) = ⊥ iff a = ⊥ (vacuous when ⊥ not allowed)".
- M10: Cor info states the imported C-01 identity, its hypotheses (A1–A7, all exponential), and that it does not apply to non-exponential durations.
- M11: defined 𝒢^d_n = 𝒢^-_n ∨ σ(a_n) (history stopped at L_n); used in Prop ground(b), Thm r3, Cor info; a_n is 𝒢_{ℓ+1}-measurable.
- M12: header E7 → E6; unused innovations = re-indexed tails (defined in Prop ground(a)); N = 0 for the immediate case and disjoint-union sequence space; r ≥ 1 in Lemma race; reward sign vs simpn's positive cost.

Compile: pdflatex ×2, no errors or warnings (14 pages). main.tex sha256 after fixes: 36b3fc4eae8650d7c49ea829a80e67e757e4efe14fa7ab8855a3141f8097c686.

## Round 2 (1 fresh call: fix re-review + Phase 3.5 check of the CRITICAL fixes M1–M5)

threadId 01a1b542-ee93-7653-a454-b54453cdac6d; gpt-6-astra, xhigh, read-only, shell off, full revised main.tex + excerpts + round-1 issue list and fix summaries pasted inline. appliedCaps = "features.multi_agent forced false".

**Phase 3.5 was not blind** (D-012): the same call that re-reviewed the fixes also did the closure check of the CRITICAL fixes, with the round-1 critique visible. No separate blind call was made.

Result: M1–M12 all CLOSED. M1–M5 pass the substantive closure check (ambient-domain construction of κ̄; corrected decision predicate; legal residual witness; conditional-law statement for service clocks; A4 discharge split). Global closure: each statement's proof ends with what it claims; no silent assumption strengthening; no dependency cycle; checklist A–H found no further issue.

New issue: **N1 (MINOR, UNCLEAR/COSMETIC)**: Lemma lump (K3) parenthetical "vacuous when ⊥ is not allowed" is not literally vacuous (it then requires g_x(a) ≠ ⊥). Verified finite-set example of the wording problem; not a counterexample to formal K3; Theorem r3 satisfies K3 with g_x = id.

Raw reviewer verdict: **WARN** (open: FATAL 0, CRITICAL 0, MAJOR 0, MINOR 1).

Counterexample attempts (round 2): bounded-support domain escape (handled); postpone then event (handled); calendar residual witness (verified); type-dependent exponential rates (only against the dropped independence claim); correlated clocks with right marginals (violate E2/E6); same-time postponement loops (excluded by forced-event semantics); K3 wording (N1).

### Fix N1 (MINOR), after the call, reviewer's wording
K3 parenthetical replaced by "(when ⊥ ∉ A(x), this requires g_x(a) ≠ ⊥ for every feasible a)". Not re-reviewed: a round-3 call needs the user's OK under D-012, and was not made.

## Acceptance gate
1. Zero open FATAL/CRITICAL: yes (round 2).
2. Explicit hypotheses, justified interchanges, discharged applications: confirmed by round 2.
3. Big-O statements: none in the proof.
4. Counterexample pass on key lemmas: executed in both rounds (logged above).

**Gate: PASS** (raw reviewer verdict WARN for one MINOR, fixed with the reviewer's wording; same pattern as C-01). main.tex Status: checked.

Codex calls in this run: 3 (round 1: 2; round 2: 1). No round 3, no separate blind review, no render gate.

## Final status
- Proven: Lemma memo, Lemma race, Lemma real, Prop ground (the elapsed-time state is an exact SMDP state for any independent non-atomic durations), Prop latent, Lemma lump, Theorem r3 (deleting exponential elapsed times is exact, mixed clocks allowed), Cor info, Prop counter (deleting a U(2,4) elapsed time is not exact: 0 vs 0.0238), Prop residual (X-008: deleting a residual is not exact).
- Assumed: E1–E6; Interpretation I of "operationally known"; simpn satisfies E2/E6 (not verified).
- Open (outside C-03's done-when): C-01's A4 full-history part stays an assumption; whether O_t determines C-01's φ (which type each oncologist serves) is unchecked.
- main.tex sha256 (final): e764977f7cc96e17328afd93f783392d7cd679688bdde9c0904b948eb7688a73. Compiles cleanly (pdflatex ×2, 14 pages).

## Migration 2026-11-08 (C-37: proof-to-paper conventions P1–P4)
- P1: 29 labels prefixed `c03:`; 123 `\ref`s updated; cross-proof references: 8 quoted references (``R4'', ``ground controlled kernel'', ``race'', ``lumpability'') → `\texttt{c01:…}`, plus the Sources line; definition titles "C-01 Definition 2/3" (numbers were off by one) → `\texttt{c01:def:config}`, `\texttt{c01:def:dyn}`. State files and logs keep the old names.
- P2: `\input{../macros.tex}` after the packages; local copies removed: \N \R \Rp \idle \Mom \Exp \Law \dead \noop \Jk \del \Xe (12; \del and \Xe moved to macros.tex, shared with C-05).
- P3: Corrections tagged (latency wording: catalog already updated; Interpretation I and Fig. 3 settled by D-013; A4 → C-31); scope section c03:sec:scope: D-013, C-31 (twice), C-36, C-32, C-38 (new).
- P4: experiments/results/proofs/c03_r3_elapsed_time.json (c03:prop:counter: 0 at σ = 0, 0.0238 at σ = 1.5) → `\resProofsCZeroThreeRThreeElapsedTime…`
- S: summary.tex written (c03:prop:latent, c03:thm:r3, c03:cor:info, c03:prop:counter, c03:prop:residual); statement blocks copied verbatim (diff-checked).
- No mathematical change: every theorem/lemma/proposition/corollary/definition/assumption block equals the block at HEAD d668747 once the `cNN:` prefixes are removed, except cross-proof references that were rewritten as labels (checked by script). Not re-reviewed (README: renaming labels and macros needs no re-check; no Codex call, D-012).
- Compiles clean (pdflatex twice; no undefined or multiply defined references). No label is shared with another research/proofs/*/main.tex.
- main.tex sha256 after migration: 7f2221dd32e8d6b67b92be018f0039bd7e95a3b9d95524810271b148ab0b2494.

## Diff-only re-review (C-39) · 2026-11-08
- **Route (D-012, 2026-11-08 amendment):** 1 fresh `mcp__codex__codex` call, `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Material inline: per fix, the issue as the reviewer stated it (from this file), the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort xhigh as requested). Reviewer-Model line: `unavailable`, so the model is `gpt-6-astra` by route only.
- **Fix covered:** N1 (MINOR, Lemma lump (K3) parenthetical). Before-text **reconstructed** from the "Fix N1" note above, "(vacuous when ⊥ is not allowed)" (the pre-fix main.tex was never committed); the prompt said so. After-text and touched statements (c03:def:step, c03:lem:lump with proof, the (K3) step of c03:thm:r3's proof) from the current main.tex (sha256 7f2221dd…94b3, unchanged by C-39).
- **threadId:** `01a1bea9-1934-7d71-b7ef-c543025d1a22`
- **Verdict: PASS.** N1 **CLOSED**: when ⊥ ∉ A(x) the biconditional is exactly "g_x(a) ≠ ⊥ for every feasible a". Counterexample attempt: A(x) = {a}, a ≠ ⊥, Γ_{ψ(x)} = {⊥}, g_x(a) = ⊥; it violates (K3) both before and after, so it fails. Theorem r3's g_x = id still discharges (K3). No new issue. main.tex not changed.

## C-31 wording update (2026-11-09)
Scope/Corrections item on A4 (full-history part) now cites C-31 (checked: research/proofs/C-31_policy_information/). Wording only, no mathematical change, no Codex call (as for C-37). C-02 also states the record now; macros cem, Seg, Tr, Qs, segend moved to research/proofs/macros.tex (C-02 local definitions removed; same symbols).
