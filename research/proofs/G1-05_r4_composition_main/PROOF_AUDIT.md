# PROOF_AUDIT — G1-05 (R4, composition, main theorem)

Target: research/proofs/G1-05_r4_composition_main/main.tex · 2026-11-20 · /proof-checker under D-012.

## Reviewer calls (3 of max 5; appliedCaps: features.multi_agent forced false on every call)
| # | Round | Thread | Model / effort (applied) | Scope | Verdict |
|---|---|---|---|---|---|
| 1 | R1 pass A | 01a1f930-4cca-74b3-957f-f54fef52a213 | gpt-6-astra / medium, read-only, shell off | Groups A+B, full proof + excerpts pasted | FAIL (local) |
| 2 | R1 pass B | 01a1f933-9928-7800-802e-c4bcc333810d | gpt-6-astra / medium, read-only, shell off | Groups C+D, full proof + excerpts pasted | FAIL (local) |
| 3 | R2 (fix re-review + Phase 3.5 check of CRITICAL fixes; NOT blind) | 01a1f936-64fe-7e50-8adf-290e8f0696b8 | gpt-6-astra / medium | issues + fixed text + G1-04 excerpts | PASS |

No FATAL in round 1, so no blind round 3. No fixes after call 3, so no diff-only call. Round 2 passed, so the Opus fallback review was not triggered. No usage-limit errors.

## Round 1 issues (merged)
| id | Severity | Category | Location | Summary | Fix | Outcome |
|---|---|---|---|---|---|---|
| A-01 = B-03 | MAJOR (OVERSTATED) | quantifier / scope | Lemma S(b), claim (C), thm:main parenthetical | Deletion sets on M descend to M^R only if fibre-saturated (counterexample Ξ={0,1}, E={0}) | WEAKEN_CLAIM: restrict to fibre-saturated sets, state counterexample; precondition wording "selection conditions read only Reads(M)" | CLOSED (R2) |
| A-02 | CRITICAL (UNJUSTIFIED, PH branch) | hypothesis discharge | thm:mainph, R2+R3b step | g104:thm:r3b assumes as:init(a)(b), not discharged for M^R | ADD_DERIVATION: cite the (M1)–(M4) verification of g104:thm:r3b's proof (uses only def:aug, as:ph, as:phclasses, c04:lem:race); kernel lemma applied to M only; non-explosion from g104:prop:markov(c) step (3) clock construction | CLOSED (R2) |
| A-03 = B-02 | CRITICAL (INVALID LOCAL, per excerpt) | case incomplete | def:r4ph, r1ph (M3) | noop branch of PH R4 action kernel | File already had Δ̄^ph_4(ẑ,noop)=δ (pasted excerpt had omitted it); r1ph noop check made explicit | CLOSED (R2) |
| B-01 | MAJOR (OVERSTATED LOCAL) | hidden assumption | paragraph after thm:mainph | history-only identification needs g104:as:init(c) | STRENGTHEN_ASSUMPTION in that sentence | CLOSED (R2) |
| B-04 | MINOR (UNCLEAR) | measurability | Lemma C (C3) | composed labels not required jointly Borel | note: lumpY does not need it; concrete labels are Borel for conditional forms | CLOSED (R2) |

Counterexample pass: reviewers tried empty queues, no busy resource, singleton classes, noop, age ties merged by deletion (multiplicities), empty deletion set, Reads=all, PH order 1, Z_1' ⊊ Z_1; only the A-01 counterexample (to the unrestricted Lemma S(b) wording) and the B-01 deterministic-phase counterexample were found, both outside the corrected statements.

## Acceptance gate
Zero open FATAL/CRITICAL; hypotheses discharged per both passes' tables; no asymptotic statements; counterexample pass executed. **PASS.** Assumption delta: thm:main unchanged; Lemma S(b) weakened to fibre-saturated sets; history-only remark after thm:mainph adds as:init(c). Status: checked.

audited main.tex sha256 (after header update): 5789f862f61ed80c59eb9ab8302457b7e585aebd3b323a5ed99daac206fd6901
