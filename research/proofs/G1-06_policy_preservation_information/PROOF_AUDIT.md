# PROOF_AUDIT — G1-06 (policy preservation and policy information on 𝔐_F2)

Target: research/proofs/G1-06_policy_preservation_information/main.tex · 2026-11-20 · /proof-checker under D-012 (RENDER_HTML = false).

## Reviewer calls (4 of max 5; appliedCaps: features.multi_agent forced false on every call)
| # | Round | Thread | Model / effort (applied) | Scope | Verdict |
|---|---|---|---|---|---|
| 1 | R1 pass A | 01a1fa1e-004b-7303-800e-b2a780df2518 | gpt-6-astra / medium, read-only, shell off | Groups A+B, full proof + excerpts (G1-01..G1-05, C-02, C-31, D-015, D-018) pasted | FAIL (as stated; I3-core valid) |
| 2 | R1 pass B | 01a1fa21-21dc-7501-911a-a0c0bd5aa528 | gpt-6-astra / medium, read-only, shell off | Groups C+D, same material | FAIL (as stated; I3-core supported) |
| 3 | R2 (fix re-review; NOT blind, no FATAL/CRITICAL fixes to re-check) | 01a1fa26-e50b-7f61-af84-dbb19e930463 | gpt-6-astra / medium | issues + before/after + full touched statements | WARN (N1, local) |
| 4 | Diff-only (fix after call 3) | 01a1fa28-31c5-7fd0-b6e3-9aad321cca2f | gpt-6-astra / medium | N1 before/after + full Lemma reduce | PASS |

No FATAL in round 1, so no blind round 3. No FATAL/CRITICAL fix, so no Phase 3.5 blind check. Opus fallback not triggered. No usage-limit errors.

## Round 1 issues (merged)
| id | Severity | Category | Location | Summary | Fix | Outcome |
|---|---|---|---|---|---|---|
| A-01 = B-01 | MAJOR (OVERSTATED GLOBAL) | hypothesis discharge / measurability | Claim (A) | Claim quantified over maps satisfying (K) only; (K) allows non-jointly-Borel labels, so abstract actions may be non-measurable (reviewer counterexample: label swap on a non-measurable attribute set) | WEAKEN_CLAIM: Claim (A) now requires I3 = (K)+(K4)+(K5); new Remark g106:rem:K4 with the counterexample. Theorem/corollaries were already stated under I3 | CLOSED (R2) |
| A-02 | MAJOR (UNJUSTIFIED LOCAL) | total policy construction | cor:opt(a) | F-based lift defined only on realized records; fallback records could leave M̄₄ or lack a representative | ADD_DERIVATION: total Borel extension π_n (valid set V_n, else first feasible action), equal to the lift on D_n for every u | CLOSED (R2) |
| B-02 | MAJOR (UNJUSTIFIED LOCAL) | missing derivation | lem:reduce | proof only recalled C-31's steps | ADD_DERIVATION: full proof (construction with null-set repair, segment kernel given (s̄,ā), induction, cost via Tonelli; immediate epochs, termination, infinite costs; n-dependent kernels) | PARTIAL (R2: N1) → CLOSED (diff-only) |
| B-03 | MINOR→MAJOR-local (UNJUSTIFIED) | constants | cor:testc02 | did not recover c02:cor:simpn's numerical bound | ADD_DERIVATION: lem:finite gives E A_j(u)=λ_j u for exponential streams (Poisson by M1, M3); test bounds are C-02's or smaller | CLOSED (R2) |
| B-04 | MAJOR (UNDERSTATED LOCAL) | reference coverage | cor:testc31 | test covered only uniform and all-exponential services | ADD_DERIVATION: clause (i) for every 𝔛∋A allowed by c31:as:model, with explicit bijection to C-05's φ | CLOSED (R2) |
| B-05 | MINOR (UNCLEAR) | normalization | cor:testc31 proof | valuation identification "dropped constant πξ" though both carry full ξ | wording: rename task/resources, keep ξ; π only in reconstruction | CLOSED (R2) |
| B-06 | MINOR (UNCLEAR) | scope | Scope list | time-state reduction vs open C-06 items | wording | CLOSED (R2) |
| N1 (R2) | MAJOR-local (UNJUSTIFIED) | logical gap | lem:reduce identity (1) | recursion s̄_{n+1}=G_n(s̄_n,Σ̄_n) claimed on every trajectory | restated a.s. under every abstract-policy law, proved from the cemetery rule | CLOSED (diff-only) |

Counterexample pass: reviewers tried noop variant, infinite segments, τ = 0 epochs, empty vs non-empty start, β = 0 with H = ∞, classes with no authorized resource, uncountable attribute spaces, kept vs deleted families, several streams, full vs R1-reduced attributes in the valuation. Found: the (K)-only counterexample (A-01, outside the corrected claim) and the pathwise counterexample to identity (1) (N1, outside the corrected a.s. form). Remark g106:rem:stream's kept-stream example is C-31's (checked there).

## Acceptance gate
Zero open FATAL/CRITICAL; hypotheses discharged per both passes' tables; no asymptotic statements; counterexample pass executed. **PASS.** Assumption delta: Claim (A) restricted to I3 (theorems unchanged); Lemma reduce and cor:opt unchanged in statement, proofs completed; cor:testc31(i) widened to every C-31 service-law configuration. Status: checked.

Test (checklist G1-06): Fig. 2 instance gives c02:cor:flow (and c02:cor:simpn with C-02's bounds) for j = 1..4 — cor:testc02; and c31:thm:main (every 𝔛 ∋ A) plus c31:cor:opt — cor:testc31(i),(ii); new: c31's open "uniform-model policy preservation" item is covered by cor:testc31(iii). Both reviewers and round 2 confirmed the transport arguments.

audited main.tex sha256 (after header update): 3dff6af3034ab48bda3b44549aee16c40e27b1f449c35c44e208177cb53d0b15
