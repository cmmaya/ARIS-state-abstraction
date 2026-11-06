# PROOF_AUDIT — C-01 Level 1 exactness

Target: `research/proofs/C-01_level1_exactness/main.tex`
Reviewer route: Codex MCP, requested `gpt-6-astra` / `ultra`, read-only sandbox. Thread `01a1b272-a8ee-7562-8a3c-e2b284dc7901`. The reviewer could not report its runtime model id ("Reviewer-Model: unavailable"), so the model identity behind the review is not proven.

## Run 1 · 2026-11-06

### Round 1 (Phase 1): verdict FAIL — FATAL 0 · CRITICAL 1 · MAJOR 2 · MINOR 5

| # | Severity | Status / impact | Category | Location (round-1 file) | Issue | Fix strategy | State |
|---|---|---|---|---|---|---|---|
| 1 | CRITICAL | INVALID / LOCAL | SCOPE_OVERCLAIM | Prop. ground kernel | Claimed the full ground kernel does not depend on elapsed times σ, e. False: the surviving coordinates evolve as σ+u, e+u (counterexample: σ_{o2}=0 vs 1, o1 finishes first, σ'_{o2}−τ differs). | WEAKEN_CLAIM: only q and the event weights are elapsed-time free; removal is the j=3 step | fixed, not re-reviewed |
| 2 | MINOR | UNCLEAR / GLOBAL | HIDDEN_ASSUMPTION | A2 | "Mutually independent" clashes with type-dependent ν_k, μ(o,k). | ADD_DERIVATION: primitive innovations ε_i, (k_i,ξ_i), η_s, U_n | fixed, not re-reviewed |
| 3 | MAJOR | UNJUSTIFIED / LOCAL | LOGICAL_GAP | Prop. proof | G_{ℓ+1}=G_ℓ∨σ(U) wrong (action need not reveal seed); conditional independence of U not justified; random decision index not handled; a.s. qualifier and zero-probability actions. | ADD_DERIVATION: enlarged filtration H_ℓ, invariant incl. unused innovations, partition over fresh-innovation index, ≤3 decisions between events, L_n with {L_n=ℓ+1}∈H_ℓ, projection to G by tower property, P_G defined for every feasible (x,a) | fixed, not re-reviewed |
| 4 | MAJOR | UNJUSTIFIED / LOCAL | REGULARITY_GAP | Lumpability lemma; Z_1–Z_3 | Measurability of Q in (z, ā), standard Borel structure of counting-measure spaces, action graphs, path space not discharged. | ADD_DERIVATION: (L0); sorted-atom-list representation; Borel graphs Γ_j; Q_β built via Ionescu–Tulcea + stopped functional F; path replaced by stopped sequence | fixed, not re-reviewed |
| 5 | MINOR | INVALID / COSMETIC | QUANTIFIER_ERROR | Remark lump-sum | Totals differ by ages at H only; the age-at-0 term was dropped (A7 allows initial ages). | ADD_DERIVATION: both boundary terms, finite windows | fixed, not re-reviewed |
| 6 | MINOR | INVALID / COSMETIC | QUANTIFIER_ERROR | Thm, j=2 | "Ties only at time 0": initial ties persist while waiting. | corrected sentence | fixed, not re-reviewed |
| 7 | MINOR | INVALID / COSMETIC | UNJUSTIFIED_ASSERTION | Thm, j=2 | "No event map reads m": the ground arr reads m. | corrected: its ψ₂-image doesn't | fixed, not re-reviewed |
| 8 | MINOR | UNCLEAR / LOCAL | HIDDEN_ASSUMPTION | Corollary K | Initial queues > K not excluded; W_k = K vs ≥ K mismatch. | STRENGTHEN_ASSUMPTION (corollary only): initial W_k ≤ K, reject at W_k ≥ K | fixed, not re-reviewed |

Reviewer confirmations, round 1: the race lemma, the Tonelli step in R4, the tower and π–λ steps in the lumpability lemma, the immediate (τ = 0) branch, the N = ∞ branch (non-explosion), ⊥ handling, and the (L1)–(L5) discharge table for all four ψ_j are all verified. No circular dependency (the forward reference from Prop. to the R4 lemma is acyclic). D-003/D-010/D-011 are respected. The narrowing of R4 to the accrual form and the R1→R4 order restriction are real narrowings, and both are disclosed.

### Phase 1.5: counterexample red team
- Issue 1: counterexample **verified algebraically** (reviewer construction; it follows directly from θ_u acting on retained σ).
- Issue 5: counterexample verified (initial age a, completion before H: lump a+D vs accrual D).
- Issue 8: counterexample verified under unrestricted initialization (W_1 = K+1).
- Lumpability lemma: attacks via equal rates, one clock, initial equal-age ties, K = 0, β = 0, N = ∞ and ⊥ aliasing. No counterexample found (reviewer + executor).
- Corollary counts: 324/175 recomputed (Cartesian). Reachable from empty: 291/142 without ⊥ and 324/175 with ⊥. Independently verified by the executor (exhaustive search, scratchpad `reach.py`), and the numbers are added to main.tex.

### Phase 2: fixes
All eight issues are edited into main.tex (sha256 after fixes `2d25828c…139b7c`). Notation changes: jump kernel K → J (frees K for the queue cap); ℕ includes 0; the sequence index m → r in the lumpability lemma.

### Round 2 (Phase 3): REVIEW_UNAVAILABLE
`mcp__codex__codex-reply` returned a usage-limit error ("try again at 7:25 PM", local time; the attempt was 15:18 EST). No other provider was substituted (reviewer-backends.md: no silent switch).

**Acceptance gate: NOT MET.** The fixes for the round-1 CRITICAL (#1) and MAJORs (#3, #4) have not been re-reviewed, and the Phase 3.5 blind review of the CRITICAL fix is still pending. main.tex stays `Status: draft`, and C-01 stays open.

### Round 2b · self-review by the executor (Claude Opus 5.5), at the user's request, no external reviewer
**This is a same-family review. It does not satisfy the cross-model invariant of /proof-checker** (Claude reviewing Claude's proof). It is recorded as evidence, not as acceptance.

Closure of the round-1 issues, read against the revised text:

| # | Verdict | Where |
|---|---|---|
| 1 | CLOSED | prop:ground now claims only that q and the J-weights ignore σ, e and ages; it states that J carries those coordinates forward |
| 2 | CLOSED | A2 innovations ε_i, (k_i, ξ_i), η_s, U_n |
| 3 | CLOSED after S1 and S3 below | enlarged filtration H_ℓ, invariant (I_ℓ)(i)+(ii), {L_n=ℓ+1}∈H_ℓ, tower projection to G |
| 4 | CLOSED after S4 below | (L0), sorted atom lists, Γ_j Borel, Q_β via Ionescu–Tulcea + F |
| 5 | CLOSED | rem:lump has both boundary terms |
| 6 | CLOSED | thm:main j=2 |
| 7 | CLOSED | thm:main j=2 |
| 8 | CLOSED | cor:count statement, plus the reachability remark |

New issues found in the self-review, all now fixed in main.tex (sha256 `871b5be7…228559`):

| # | Severity | Status / impact | Category | Location | Issue | Fix |
|---|---|---|---|---|---|---|
| S1 | MAJOR | UNJUSTIFIED / LOCAL | LOGICAL_GAP | Sec. model non-explosion paragraph; prop:ground "Transition points" | Non-explosion of the *controlled* system was asserted with a hand-wave ("at most three clocks run") and used before the invariant that justifies it. | ADD_DERIVATION: after Case 2, ζ_j = q(Y)(T_j − T_{j−1}) are i.i.d. Exp(1) (the conditional law doesn't depend on the conditioning), so T_j ≥ Σζ/q_max → ∞ (SLLN). The induction itself no longer presupposes non-explosion. |
| S2 | MINOR | OVERSTATED / COSMETIC | — | prop:ground | "At most three decisions between events": the true bound is two (two assignments exhaust the idle oncologists; ⊥ ends the batch). | corrected |
| S3 | MINOR | UNCLEAR / LOCAL | UNCLEAR | (I_ℓ) | "Not-yet-used innovations are independent of H_ℓ" had a random index set and no precise meaning. | (I_ℓ)(ii) is now stated on events {a(ℓ)=a₀, b(ℓ)=b₀, s(ℓ)=s₀, d(ℓ)=d₀}, with the reason it holds |
| S4 | MINOR | UNJUSTIFIED / LOCAL | REGULARITY_GAP | prop:ground conclusion | Measurability of (x,a) ↦ P_G(C\|x,a) was needed for the conditional-law version but not stated. | Added a paragraph: Ionescu–Tulcea on κ_G, Borel ground feasible graph, Borel Δ |
| S5 | MINOR | UNCLEAR / COSMETIC | — | cor:count | "Contains every abstract configuration of φ" was ambiguous (𝒵₄ = ψ₄(𝒴) is unbounded). | "contains φ of the configuration at every time" |

Self-review checklist A–H:
- **A (definitions):** J (jump kernel) and K (queue cap) are now distinct. P_G (stopped-sequence law) and P_G^tri (triple) are distinct. No remaining symbol drift found.
- **B (hypothesis discharge):** the (L0)–(L5) table from round 1 still holds. Lemma race is applied on the residual vector under (I_ℓ)(i). Tonelli: non-negative, σ-finite. π–λ: cylinders. Ionescu–Tulcea: κ, κ_G are kernels.
- **C (inequalities):** only λ ≤ q ≤ q_max and T_j ≥ Σζ/q_max; both directions are correct.
- **D (interchanges):** Tonelli in lem:r4; countable additivity/MCT for splitting R over holding intervals; no derivative–integral swaps.
- **E (mode):** the kernel identities hold everywhere (constructive). The conditional-law identities hold a.s. Non-explosion holds a.s.
- **F (uniformity):** no asymptotics. q_max depends on the fixed rates only.
- **G (edge cases):** I attacked with equal rates (fine, exactness only), one clock (empty product), initial ties, K = 0 (9 configurations, 0 decision states), β = 0, N = ∞, ⊥ aliasing and Mom at time 0. No counterexample found. Two known non-examples are confirmed as excluded by the assumptions: an attribute that changes a rate breaks (L1) for ψ₁ (excluded by A3), and non-exponential initial residuals given the observation break (I_0) (excluded by A7).
- **H (dependencies):** acyclic. Non-explosion of the controlled system is now proved inside prop:ground, not imported.

LaTeX lint (no local compiler): braces balanced, environments matched, `$` parity even, no undefined `\ref`. A pdflatex build has **not** been run.

**Self-review verdict:** no open FATAL, CRITICAL or MAJOR issues. The cross-model acceptance gate is still **not met**, because round 2 by an external reviewer has not run.

### Resume
Re-run `/proof-checker research/proofs/C-01_level1_exactness/main.tex` after the Codex quota resets, or pass `— reviewer: <other backend>`. A new top-level invocation starts a fresh thread (thread independence), so round 1's findings above serve as the issue list to check closure against.
