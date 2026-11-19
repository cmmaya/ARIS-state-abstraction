# PROOF_AUDIT — G1-01 (class 𝔐_F2 and its ground SMDP)

Run: 2026-11-19, /proof-checker under the D-012 budget. Reviewer: Codex MCP, model gpt-6-astra (requested; exact runtime ID not exposed), effort xhigh, sandbox read-only, shell_tool off, all material pasted inline. appliedCaps on every call: "features.multi_agent forced false". Codex calls: 4 of 5. RENDER_HTML = false.

## Round 1 (2 fresh calls, same checklist)

**Pass A** (Groups A+B; thread 01a1f569-9749-7092-87a8-8ff456c5e673): WARN. Received the full proof text.
- A-01 CRITICAL (INVALID+LOCAL): "A(x) nonempty iff Mom(x)" is false in the ⊥ variant (⊥ ∈ A(x) while Mom fails).
- A-02 MAJOR: the headline claim left out M1–M3 (counterexample: dependent initial residuals across streams, which M3(b) excludes).
- A-03 MAJOR: measurability of y ↦ G_i(y,·) was not shown when the service law varies with the attribute; atomless laws need not have densities.
- A-04 MAJOR: measurability of the stopping map and of the reward on every sequence (including explosive ones) was not shown.
- A-05 MINOR: 0·∞ in the accrual lemma when w = 0 and presence is infinite.
- A-06 MINOR: "reward equals cost" had the wrong sign.
- A-07 MINOR: Test 2 left the service laws on unauthorized pairs unspecified.
- Checked and accepted by pass A: the quantile construction, the configuration space, the event-step posterior (race-lemma hypotheses discharged), realization, non-explosion, the belief invariant, the controlled kernel, latency, the Tonelli step and the Test 2 numbers.

**Pass B** (Groups C+D; thread 01a1f575-ce4e-7180-b5cc-71ea1ad7bbc6): FAIL.
- B-01 CRITICAL (UNJUSTIFIED+GLOBAL): the event step's joint posterior of the surviving clocks and the measurability of the parameterized residual kernels were not established. Note: pass B received a condensed Lemma real; pass A, which had the full proof, accepted the posterior step. It was fixed anyway (an explicit display plus kernel measurability, shared with A-03).
- B-02 CRITICAL: same as A-01. Δ(x,⊥) = x was already defined.
- B-03 MINOR: initial services by unauthorized resources were not excluded.
- B-04 MAJOR: D-013 was cited beyond Fig. 2; atomless durations plus assignment-only decisions do not by themselves imply latency.
- B-05 MINOR: "unbounded cost" was overstated (w = 0, or β > 0).
- Confirmed by pass B: quantiles with uncountable Ξ, the race kernel, no simultaneous firings across streams, non-explosion, degenerate authorization, the accrual identity against C-01, the use of D-010 and D-016, the Test 1 identifications and the Test 2 numbers (R = −6E₁ at β = 0).

**Counterexample pass.** The reviewers' counterexamples were checked: A-01/B-02 (no waiting case, A(x) = {⊥}); A-02 (dependent initial residuals, excluded by M3(b)); B-03 (auth = ∅ with an initially busy resource); B-05 (zero weights, τ = ∞, R = 0; and an example with E[−R] = 2). None of them refutes Theorem g101:thm:ground under its stated assumptions.

## Fixes (with strategy)
1. A-01/B-02, definition fix: actions are defined only at decision configurations, and A_asg(x) ≠ ∅ ⇔ Mom(x).
2. B-01/A-03, ADD_DERIVATION: Lemma real(a) now displays the survivor posterior ⊗F_h^{[a_h+t]}; the kernel G_i(y,B) is written out and shown measurable without densities.
3. A-02, statement wording: the headline now says "under M1–M3 and any admissible policy" (the theorem already had these assumptions).
4. A-04, ADD_DERIVATION: N is Borel through cylinders, the stopping map is Borel, and the reward is a non-negative series with h_β, defined on every sequence.
5. B-04, WEAKEN wording: latency is now stated as a consequence of M1–M3 (Prop. latent); the extension of D-013 to the class is stated as our reading.
6. A-05/B-05: weights moved inside the integrals; scope wording changed.
7. A-06: now "negative of the weighted accrual cost".
8. A-07: U(1,2) on unauthorized pairs.
9. B-03: M3 requires that initial services are authorized.

## Round 2 (1 fresh call, thread 01a1f581-b530-7e63-b06e-b07e8d3c407f): fix re-review plus the Phase 3.5 check of the CRITICAL fixes. Not blind (D-012).
Verdict WARN. Fixes 1–6, 8 and 9 CLOSED; fix 7 PARTIAL. The independent check of the CRITICAL fixes confirmed that ⊥ cannot repeat at the same instant, and confirmed the survivors' product law and the independence of the unused innovation tails. Two new MINOR issues: R2-01 (τ = Σ E on explosive sequences conflicts with τ = ∞) and R2-02 (the lemma title still had the wrong sign).
Round 1 found no FATAL, so there is no blind round 3.

## Diff-only call (1 fresh call, thread 01a1f585-8908-7c82-82fb-ca01409e0ce3)
R2-01 fixed (τ = S_N if N < ∞, τ = ∞ otherwise; the series identity is stated only on non-explosive sequences). R2-02 fixed (title). Both CLOSED. Verdict PASS.

## Acceptance gate
- Zero open FATAL or CRITICAL issues.
- Every hypothesis explicit.
- Every interchange justified (Tonelli, π–λ, Ionescu–Tulcea, regular conditional laws).
- No asymptotic statements.
- Counterexample pass logged.

**PASS.** Status set to checked.

Hashes: round-1 input sha256:a4642d0a8d35dbe59bbad964253eb91a522bd599bf4f4bcf800d049babe10fcd; final main.tex (after the diff-only fixes and the Status line) sha256:960a68d46249a66c144e0b31716c08a34512d0cd8eaad020799f6daa4d926413.
