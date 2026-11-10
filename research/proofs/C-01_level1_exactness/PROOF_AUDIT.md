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

### Resume (superseded by Round 2 below)
Re-run `/proof-checker research/proofs/C-01_level1_exactness/main.tex` after the Codex quota resets, or pass `— reviewer: <other backend>`. A new top-level invocation starts a fresh thread (thread independence), so round 1's findings above serve as the issue list to check closure against.

### Round 2 (Codex, D-012) · 2026-11-06 20:16 EST (scheduled task `c01-proof-round2`)
- **Route:** one fresh `mcp__codex__codex` call; `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`; all material pasted inline (full main.tex at sha256 `619037e9…55212f`, the C-01 checklist item, D-003/D-010/D-011, abstraction_rules.md Fig. 2 parameters + Level 1 header + R1–R4, the round-1 table 1–8 and the S1–S5 table). No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort not lowered: xhigh is at the cap).
- **threadId:** `01a1b389-1120-7283-9084-495ccd394562`
- **Reviewer-Model line:** `Reviewer-Model: unavailable (exact runtime ID not exposed)`. The reviewer withdrew an unverified self-identification. The model is `gpt-6-astra` by route only, not proven.
- **Phase 3.5 check of the CRITICAL fix (issue 1) done in the same call, not blind (D-012).** Result: the elapsed-time fix itself is sound (q and J-weights are elapsed-time free; J carries σ+u, e+u forward). Transition points and measurability are correct; Cases 1–2, controlled non-explosion and the conclusion are correct *assuming the invariant*; the invariant's base case (I_0)(ii) is not implied by A2 + A7 (issue 3 below).

**Verdict: FAIL — FATAL 1 · CRITICAL 0 · MAJOR 0 · MINOR 1**

Closure of earlier issues:

| # | Codex verdict | Reason |
|---|---|---|
| 1 | CLOSED | Claim limited to q and event weights; J carries elapsed coordinates; deletion is the j=3 step |
| 2 | CLOSED | Primitive innovation streams vs conditionally distributed durations/attributes |
| 3 | **PARTIALLY CLOSED → reclassified FATAL** | Filtration, index partitions, L_n, tower projection, a.s. and unchosen-action kernel are supplied; but (I_0)(ii) (freshness of unused innovations given the initial observation) does not follow from A2 + A7 |
| 4 | CLOSED | Standard Borel representations, Borel Γ_j, Q_β via Ionescu–Tulcea + F (label convention: N1) |
| 5 | CLOSED | Both boundary terms Φ(t_1), Φ(t_0) |
| 6 | CLOSED | Initial ties persist while waiting |
| 7 | CLOSED | Ground arr reads m, its ψ₂-image does not |
| 8 | CLOSED | Initial W_k ≤ K, reject at W_k ≥ K |
| S1 | CLOSED | Circularity removed; inherits only issue 3's base-case gap |
| S2 | CLOSED | Two decisions between events |
| S3 | CLOSED | Indexed-tail formulation; its initialization is issue 3 |
| S4 | CLOSED | Measurability of (x,a) ↦ P_G(C\|x,a) |
| S5 | CLOSED | "φ of the configuration at every time" |

Open and new issues:

| id | Severity | Status / impact | Category | Location | Statement | Counterexample | Minimal fix (reviewer) | State |
|---|---|---|---|---|---|---|---|---|
| 3 (retained) | **FATAL** | INVALID / GLOBAL | INSUFFICIENT_ASSUMPTION | A2, A7; prop:ground enlarged filtration, (I_0), Case 2; thm:main second display | A2 + A7 do not imply that unused innovations keep their laws conditionally on the initial observed history. A7 makes the initial residuals independent of the initial information and of later innovations, but does not make the initial information independent of later innovations. | **YES.** Ξ singleton. One waiting type-1 patient, both oncologists idle, initial age α₀ = 1 if k₁ = 1 and α₀ = 2 if k₁ = 2 (k₁ = type of the first future arrival). A2 and A7 hold. Assign the patient to o₁ at time 0; the next decision is at the first arrival, whose type is k₁. Then Pr(W₁(X') = 1 \| G₁) = 1{α₀ = 1}, but P_G(W₁(X') = 1 \| x,a) = p ∈ (0,1). Both ages give the same φ(x) and abstract action, so thm:main's conditional display fails for j = 4. | Replace A7 by a conditional product-law initialization: with I₀ the initially observed σ-algebra, conditionally on I₀ all unused innovation streams have their prescribed independent laws and are independent of the initial residuals, which are conditionally independent exponentials with rates fixed by the initial configuration; derive (I_0) from it. Or restrict to deterministic initial data. **Reviewer: short textual repair, but a substantive added hypothesis, not a mechanical edit.** | **OPEN, not fixed in this run** (changes an assumption; outside the scheduled task's fix scope) |
| N1 | MINOR | UNCLEAR / LOCAL | HIDDEN_ASSUMPTION | def:config; def:dyn; "every feasible ground pair" | Label uniqueness and freshness of m+1 are not stated. | CANDIDATE: two waiting tuples with label 7, one per type; (7,o₁) is ambiguous. | Require labels of present patients distinct and ≤ m; Y = the corresponding Borel subset. Local mechanical clarification. | fixed (below) |

Counterexample attempts reported by the reviewer: surviving elapsed-time difference (the old #1 counterexample; no longer contradicts the revised text); **initial age reveals the next arrival type (successful, issue 3)**; initial unread attribute reveals a future mark (same gap, set aside because of A3's wording); initial data reveal a future service innovation or policy seed (same premise, not counted again); duplicate labels / non-fresh next label (candidate, N1); equal service rates; only the arrival clock; initial type/age ties; K = 0; β = 0; N = ∞; ⊥ aliasing an assignment; repeated ⊥ same-time explosion; Mom at time 0; never-chosen feasible action; non-zero initial ages in the lump-sum identity; reachability counts without ⊥ (291/142 confirmed); random initial service types (folded into the issue-3 repair); uniform durations (out of scope, D-011); age/label-dependent policies such as FIFO. Only the issue-3 attempt succeeded.

Checklist A–H (reviewer summary): **A** definitions coherent except N1. **B** race lemma, Tonelli, Ionescu–Tulcea (κ_G and κ), π–λ, SLLN and (L0)–(L5) for every ψ_j are discharged; the ground-process applications hold conditional on the invariant. **C** inequalities and counts (324, 175, 142, 291) correct. **D** interchanges justified (Tonelli, countable additivity/MCT, tower, π–λ); no domination needed. **E** modes correctly separated (everywhere for kernels, a.s. for conditional laws, pathwise for R4); the counterexample has positive probability, so it is not a version problem. **F** q_max uniform over states, actions, policies, K, β. **G** see the attempts above. **H** no circularity; the failure is at the base of the ground-process induction. Lemma lump and the *first* display of thm:main (the constructed kernel P_G) survive; the *second* display (actual-history conditional law) fails under A2 + A7 as written.

### Phase 2 (round 2): fixes
| Issue | Strategy | Before → after |
|---|---|---|
| N1 | STRENGTHEN_ASSUMPTION (model definition; no assumption A1–A7 or thm:main statement changes) | def:config: "Y denotes the set of configurations, a countable disjoint union …" → added "Labels are identities: the labels of all patients present (waiting or in service) are pairwise distinct and lie in {1,…,m} … so the label m+1 created by the next arrival is fresh, and an action (c,o) determines the patient c. These constraints are preserved by the flow, arrivals, departures and assignments." and "Y denotes the set of configurations satisfying them, a Borel subset of …" |
| 3 | — | **not fixed**: the repair changes Assumption A7 (hence the hypotheses of thm:main); left for the user's decision, and it needs re-review |

main.tex sha256 after the round-2 fix: `957f1abaaeaeaae5162fcf58d39f018f31af233f7b5977bd6363fa7bc1f59c93`. LaTeX lint (no local compiler): braces balanced, environments matched, `$` parity even, no undefined `\ref`. A pdflatex build has **not** been run.

**Acceptance gate: NOT MET** (Codex: FAIL, 1 open FATAL). main.tex stays `Status: draft`; C-01 stays open; no proof_audit_report.tex and no verified wiki claim.

### Resume (superseded by Round 3 below)
Needs the user's decision: (1) adopt the conditional-initialization assumption (or deterministic initial data) in A7, list it under "Corrections or missing assumptions" in main.tex, and re-derive (I_0); (2) a round-3 Codex call to re-review that fix, which under D-012 needs the user's OK.

### Round 3 (Codex, D-012) · 2026-11-06 (user-approved single call)
- **Approval:** the user approved this call in chat on 2026-11-06 ("make the fix and call 1 codex agent for review"; then "for round 3 use a single agent to review").
- **Route:** one fresh `mcp__codex__codex` call; `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Everything was pasted inline: the full main.tex at sha256 `d7e821da…076c08`, the C-01 checklist item, D-003/D-010/D-011, the abstraction_rules.md Fig. 2 parameters, the Level 1 header and R1–R4, and the round-2 records for issue 3 and N1. The preamble and the list environments were condensed to plain text; the math is verbatim. No retry.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort was not lowered).
- **threadId:** `01a1b3e2-b237-7772-b62a-405e658f0f42`
- **Reviewer-Model line:** `Reviewer-Model: unavailable (exact runtime ID not exposed)`. The model is `gpt-6-astra` by route only.
- **Not blind (D-012).** The reviewer was told what changed. This call is the Phase 3.5 re-check of the FATAL fix.

**Round-3 fixes reviewed (made before the call):**
| Issue | Strategy | Before → after |
|---|---|---|
| 3 (FATAL) | STRENGTHEN_ASSUMPTION | A7 "residuals independent of each other, of the information observed at time 0, and of all later innovations" → **conditional product-law initialization**: initial configuration $Y_{\mathrm{init}}$, initial information $\mathcal G_0\supseteq\sigma(Y_{\mathrm{init}})$ contained in every later observed history, and initial residuals $\rho^0$ separate from the streams (the streams index only what starts after time 0). (a) $\mathcal I\perp\mathcal G_0\vee\sigma(\rho^0)$. (b) Given $\mathcal G_0$, the residuals are independent $\Exp(r_i(Y_{\mathrm{init}}))$. Base case (I_0): the one-line citation is replaced by a derivation (tower property, then π–λ on rectangles, with regular conditional laws on standard Borel spaces). The "Part (ii) holds because" sentence now names $\mathcal G_0,\rho^0$ and cites A2 and A7(a). Also added: an Initialization item in Corrections, and a mention in the Status paragraph and the header. The initial configuration is renamed $Y_{\mathrm{init}}$ to avoid a clash with $Y_0=y$ in Def. jh. |

**Verdict (raw reviewer output): WARN. FATAL 0 · CRITICAL 0 · MAJOR 0 · MINOR 1**

| # | Codex verdict | Reason |
|---|---|---|
| 3 | **CLOSED** | A7(a)–(b) give $\Law(\rho^0,\mathcal I\mid\mathcal G_0)=R_{Y_{\mathrm{init}}}\otimes P_{\mathcal I}$, which is exactly (I_0)(i)–(ii). The tower/π–λ step is correct. For full detail, apply it first to a countable generating family of rectangles, then take the null-set union, then π–λ (standard; no new hypothesis). The old counterexample violates A7(a). The indexing convention is consistent with Cases 1–2, non-explosion, the part-(ii) argument and A4 ($\mathcal G_0\subseteq\mathcal G^-_n$). |
| N1 | **CLOSED** | Labels are distinct and ≤ m, so m+1 is fresh. This is preserved by every map, including lost arrivals in the truncated model. |

Scope checks (all fine): lem:r4 keeps the finite initial population pathwise. cor:count inherits A1–A7 and only adds $W_k\le K$. The j=2 tie remark still holds. The two displays of the theorem are still correctly distinguished. "PROVABLE AS STATED" is justified for the qualified theorem.

Counterexample attempts under the new A7: future information in initial ages/attributes (fails A7(a)); future information only in a richer $\mathcal G_0$ (fails A7(a)); an XOR construction $C=B\oplus K$ that is pairwise independent of $\rho^0$ and of $k_1$ but jointly determines $k_1$ (fails A7(a), since (a) uses the joint σ-field); random initial configurations and rates (allowed, no failure); arbitrary initial attributes or heavy-tailed initial populations (no failure). **None succeeded.**

| id | Severity | Status / impact | Category | Location | Statement | Counterexample | Minimal fix (reviewer) | State |
|---|---|---|---|---|---|---|---|---|
| R3-N2 | MINOR | documentation overstatement; assumptions and proof unaffected | SCOPE_OVERCLAIM | Corrections, "Initialization", last sentence | "Deterministic initial data … satisfy (a)–(b)": determinism of $Y_{\mathrm{init}}$ alone does not give (a) | YES, to the sentence only: empty $Y_{\mathrm{init}}$, trivial $\mathcal G_0$, $\rho^0_{\mathsf A}=\epsilon_1/\lambda$ satisfies (b) but not (a) | Replace it with the reviewer's sentence | **fixed** (reviewer's wording, verbatim; not re-reviewed) |

### Phase 2 (round 3): fixes
| Issue | Strategy | Before → after |
|---|---|---|
| R3-N2 | WEAKEN_CLAIM (documentation) | "Deterministic initial data, including the empty start used for the state counts and by simpn, satisfy (a)--(b)." → "Deterministic initial configurations equipped with the independent exponential initialization described in Assumption A7, including the stated empty-start construction, satisfy (a)--(b)." |

main.tex sha256 after round 3: `1a7df151f4cb26bc2355a9b40a305c6a303622ea459f64afe86511ecea51516e` (header `Status: checked`). Compiled with pdflatex (MiKTeX), two passes: 13 pages, no errors, no undefined references.

**Acceptance gate: MET.** There are zero open FATAL or CRITICAL issues, and no MAJOR. Every theorem has explicit hypotheses discharged in the ledger (PROOF_SKELETON.md, with A7 now carrying the base case). The statement has no O(·)/Θ(·) claims. Counterexample passes ran on every key lemma in rounds 1–3. The final verdict is PASS (`all_proofs_complete`): the raw reviewer verdict was WARN only for R3-N2, which is fixed with the reviewer's own wording. That fix has not been re-reviewed (no further Codex call, D-012).

Residual caveats (not gate issues): A4 observability is assumed pending C-03. The R4 result is for the accrual objective only. The rules are proved in the order R1→R4. 324 is a Cartesian count (291 reachable without ⊥).

## Migration 2026-11-08 (C-37: proof-to-paper conventions P1–P4)
- P1: 23 labels prefixed `c01:`; 96 `\ref`s updated; cross-proof references: none (C-01 cites no other proof). State files and logs keep the old names.
- P2: `\input{../macros.tex}` after the packages; local copies removed: \N \R \Rp \idle \Mom \Exp \Law \dead \noop \Jk (10).
- P3: Corrections items tagged with a status; "Open risks" became `\section{Scope and open items}` (c01:sec:scope): postpone/same-time → C-36; reachable count → C-36, C-20; attributes rewritten at events → C-34; Fig. 1 → C-38 (new), C-16. Observability correction → C-31. R4 catalog wording applied in research/abstraction_rules.md.
- P4: experiments/results/proofs/c01_level1_exactness.json (K = 5; Cartesian 324 / 175; reachable 324 / 175 with ⊥, 291 / 142 without) → `\resProofsCZeroOneLevelOneExactness…`
- S: summary.tex written (c01:thm:main, c01:cor:count); statement blocks copied verbatim (diff-checked).
- No mathematical change: every theorem/lemma/proposition/corollary/definition/assumption block equals the block at HEAD d668747 once the `cNN:` prefixes are removed, except cross-proof references that were rewritten as labels (checked by script). Not re-reviewed (README: renaming labels and macros needs no re-check; no Codex call, D-012).
- Compiles clean (pdflatex twice; no undefined or multiply defined references). No label is shared with another research/proofs/*/main.tex.
- main.tex sha256 after migration: 51879551d800785a0189010cf543c51a8c0b1994b7fc605e0c1ebcd60df17938.

## Diff-only re-review (C-39) · 2026-11-08
- **Route (D-012, 2026-11-08 amendment):** 1 fresh `mcp__codex__codex` call, `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Material inline: per fix, the issue as the reviewer stated it (from this file), the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort xhigh as requested). Reviewer-Model line: `unavailable`, so the model is `gpt-6-astra` by route only.
- **Fix covered:** R3-N2 (MINOR, Corrections item "Initialization", last sentence). Before-text: the sentence quoted verbatim in the round-3 fix table above (the pre-fix main.tex was never committed); after-text and touched statements (Assumption A7 c01:as:init, the whole Corrections item) from the current main.tex (sha256 51879551…7938, unchanged by C-39).
- **threadId:** `01a1bea8-2ba5-7191-ba08-98b72072c3f0`
- **Verdict: PASS.** R3-N2 **CLOSED**: the sentence now requires A7's independent exponential initialization, and with deterministic Y_init and G_0 = σ(Y_init) this gives (a) and (b). Counterexample attempts: the round-3 one (ρ⁰_A = ε₁/λ) and an enlarged G_0 revealing a future innovation; both fall outside the revised sentence. No new issue.
- The round-1 items marked "fixed, not re-reviewed" in the first table were re-reviewed in rounds 2–3 (see above); R3-N2 was the only unreviewed fix. main.tex not changed.

## C-31 wording update (2026-11-09)
Scope/Corrections item on A4 (full-history part) now cites C-31 (checked: research/proofs/C-31_policy_information/). Wording only, no mathematical change, no Codex call (as for C-37). C-02 also states the record now; macros cem, Seg, Tr, Qs, segend moved to research/proofs/macros.tex (C-02 local definitions removed; same symbols).

## C-32 start wording (2026-11-10, C-20 session)
Assumption c01:as:init's closing sentence no longer says the empty start (first interarrival drawn at 0) is "as in simpn": C-32 found that simpn's first patient arrives at t = 0 with a random type; the sentence now states that this start also satisfies (a)–(b) (Y_init = just after that arrival, ρ⁰ = the Exp(λ) interarrival drawn in the same firing) and that the counts are unchanged. Wording only, no mathematical change, no Codex call. After the C-20 Codex review (1 call, gpt-6-astra, xhigh, appliedCaps `features.multi_agent forced false`; thread 01a1c69c-7c8c-79c1-8599-afa0446b6a41; MINOR: "reach each other" is false for ground configurations since m never decreases, and the t = 0 patient needs the initial-label convention) the sentence says the reachable sets coincide under φ and the skeleton, not for ground configurations or in law, and gives the patient label 1 counted in m = 1. That revision is not re-reviewed. Recompiled twice: 14 pages, no undefined references. main.tex sha256: 6ab73f50c5882695aba9135572a13c390857ea9f976bfed6f3de5d805fe28d2c.
