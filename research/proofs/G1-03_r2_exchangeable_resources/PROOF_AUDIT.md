# PROOF_AUDIT: G1-03 (R2 on 𝔐_F2)

Target: research/proofs/G1-03_r2_exchangeable_resources/main.tex (draft 2026-11-19 by /proof-writer; checked 2026-11-20, commit ea202b2).
Budget: D-012 (gpt-6-astra, read-only, shell off, all material pasted; ≤ 5 calls). Calls used: 4. Effort: call 1 at xhigh (D-012 before its 2026-11-19 amendment); calls 2–4 at medium (amended D-012 and the user's instruction). appliedCaps on every call: `features.multi_agent forced false`. RENDER_HTML = false.
User override for this run: if round 2 fails, an Opus (high) review, then one gpt-6-astra medium call.

## Round 1, pass A (Groups A+B): call 1, thread 01a1f627-8ff8-7301-8935-3a105d208f36, xhigh
Reviewer verdict FAIL (2 FATAL, 2 CRITICAL, 2 MINOR).

| id | severity | finding | disposition |
|---|---|---|---|
| G103-01 | FATAL (reviewer) | J = ∅ ⇒ empty race | Excerpt artifact: G1-01 (ii) requires J ≠ ∅. Sentence added citing it. Closed in round 2. |
| G103-02 | FATAL (reviewer) | negative weights | Excerpt artifact: G1-01 (vi) has w ≥ 0. Same sentence. Closed in round 2. |
| G103-03 | CRITICAL | flow maps used outside Y°_au / Z | Fixed: ambient spaces 𝒴_au, 𝒵^amb. Closed. |
| G103-04 | CRITICAL (candidate) | canonical labels vs arrival order | Fixed: labels by decreasing age. Closed. |
| G103-05 | MINOR | false sentence in Test 2 | Fixed. Closed. |
| G103-06 | MINOR | "flow doesn't change B" | Fixed. Closed. |

Genuine FATAL on the actual sources: none (both traced to the abridged excerpt), so the blind round 3 was not run.

Call attempted 2026-11-19 for pass B: Codex usage-limit error before executing. Not counted.

## Round 1, pass B (Groups C+D): call 2, thread 01a1f7e0-33b8-7942-96b7-24785640c2a9, medium
FAIL (0 FATAL, 1 CRITICAL, 5 MAJOR). B-01 (S6 must be stated verbatim: projected laws), B-02 (section at ⊥: already present; transcription omitted it), B-03 ("R3 off" undefined), B-04 (pooled identification is constructions only), B-05 CRITICAL (pooled mask equal only on decision states), B-06 ("restates c05:thm:f2"). All fixed.

## Round 2 (fix re-review + Phase 3.5 check, not blind): call 3, thread 01a1f7e3-0d2b-7942-9b92-a53be51ded9a, medium
11 CLOSED, 1 PARTIAL (B-04), 1 new: N-01 (INVALID, LOCAL): postpone omitted in the pooled-mask comparison. Verdict FAIL (local). The Phase 3.5 check of the CRITICAL fixes (G103-03, G103-04, B-05) was in this call, which was therefore not blind.

## Opus review (high, read-only subagent), per the user's override
No FATAL or CRITICAL. N-01 fix confirmed. G103-R2-01 MAJOR: the Fig. 2 test applied r2 to M^R, but ψ12 lives on C-03's model (which keeps ξ), so ψ12 = φ_R2∘ψ_R1; fixed by composing (K1)–(K3). MINORs R2-02 (⊥ in the kept-apart masks), R2-03 (age-ranking cell in the section), R2-04 (θ̄_s on atoms, joint Borel), R2-05 (extend φ_R2 off Y°_au), R2-06 (Test 2 ages: case 8 age 0.1 → 0.25), plus a citation addition. All applied.

## Diff-only: call 4, thread 01a1f7e8-dbec-7b33-8587-034ae42efd62, medium
7/7 CLOSED, no new issue. **PASS.**

## Acceptance gate
Zero open FATAL/CRITICAL. Hypotheses explicit; applications discharged (lumpY closure, B1 at the residual laws, M3 at l = 0). No asymptotic statements. Counterexample pass: reviewers tried J = ∅ and negative weights (outside the class), flow past the support (fixed), the pooled mask with both busy (fixed), postpone (fixed), and simultaneous arrivals in Test 2 (fixed). None of these break the theorem as stated. **Gate: PASS.** main.tex `Status: checked`.

Deviations from the checklist wording (recorded in main.tex): ages kept (R4 is G1-05); (S6) from the kernel identity, not the pathwise coupling.
Test (G1-03): Fig. 2 with singleton classes gives C-05's ψ12 (via R1 then R2); pooled oncologists give the pooled form with ages (C-05's φ^P after age deletion, start-action masks on decision states); 3-resource instance with {r1,r2} exchangeable written out.
