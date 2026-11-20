# PROOF_AUDIT — G1-07 (necessity: when the served class must be kept, on 𝔐_F2)

Target: research/proofs/G1-07_necessity_served_class/main.tex · 2026-11-20 · /proof-checker under D-012 (RENDER_HTML = false).

## Reviewer calls (4 of max 5; appliedCaps: features.multi_agent forced false on every call)
| # | Round | Thread | Model / effort (applied) | Scope | Verdict |
|---|---|---|---|---|---|
| 1 | R1 pass A | 01a1fa63-62db-7913-8442-2e9ec43f9994 | gpt-6-astra / medium, read-only, shell off | Groups A+B; full proof + excerpts (G1-01..G1-05, C-03 resid, C-33, D-011, D-016, R2) pasted | WARN (A1, A2) |
| 2 | R1 pass B | 01a1fa66-97be-7f63-94bb-2c40e1f5a05c | gpt-6-astra / medium, read-only, shell off | Groups C+D; same material + checklist item text | FAIL as written (scope/precision; math supported) |
| 3 | R2 (fix re-review + Phase 3.5 closure of the CRITICAL-labelled A1; NOT blind) | 01a1fa6a-466f-7332-ae3e-5f0568625165 | gpt-6-astra / medium | issues + before/after + touched statements | PASS (one wording remark on B-06) |
| 4 | Diff-only (wording fix after call 3) | 01a1fa6a-edf3-72e0-9b66-3287438cf6f1 | gpt-6-astra / medium | B-06 remark before/after | PASS |

No FATAL in round 1, so no blind round 3. A1 is CRITICAL only by the taxonomy (INVALID + LOCAL: an undefined symbol in a definition); its closure was checked in call 3, which had seen the critique (recorded: not blind). Opus fallback not triggered. No usage-limit errors.

## Round 1 issues (merged)
| id | Severity | Category | Location | Summary | Fix | Outcome |
|---|---|---|---|---|---|---|
| A1 = B-04 | CRITICAL (INVALID LOCAL; definitional) | undefined quantity / empty case | g107:def:D, n̄_D | v_ρ undefined for classes authorized for nothing, though P' may contain them (main(ii) uses P'=P) | ADD_DERIVATION: v_ρ = 0, E_ρ = ∅ for K_ρ = ∅; atom conditions guarded by K_ρ ≠ ∅ | CLOSED (R2) |
| A2 | MINOR (UNDERSTATED LOCAL) | missing hypothesis | g107:lem:prod | empty family makes the lemma false | STRENGTHEN_ASSUMPTION: m ≥ 1; application notes F_0 ≠ ∅ (κ(s) ∈ K_Q ∩ K_s) | CLOSED (R2) |
| B-01 | MAJOR (OVERSTATED GLOBAL) | rule-level scope | Claim / checklist sentence | "keep the class exactly when durations depend on it" omits the weight condition and the one-resource exception | WEAKEN_CLAIM (wording): new paragraph "Reading of the checklist sentence (rule R2)" with the exact criterion | CLOSED (R2) |
| B-02 | MAJOR (OVERSTATED LOCAL) | scope | Claim, Test 2 | "must keep the class" read as full identifier retention | WEAKEN_CLAIM: "cannot discard all served-class information"; merging equal classes put in Scope (C-44), not claimed | CLOSED (R2) |
| B-03 | MAJOR (UNJUSTIFIED LOCAL) | reference identification | g107:cor:fig2 | paper's n_Pk as waiting counts not documented | ADD_REFERENCE: BPMN+OPT Sect. 4.2 definition (via C-33's Sources), s̃ = C-33's χ, unbounded queues | CLOSED (R2) |
| B-05 | MINOR (OVERSTATED LOCAL) | example scope | g107:rem:nextstate | constant map need not be next-state exact since ζ(†)=† | example restricted to Fig. 2 (X' ≠ † a.s.) | CLOSED (R2) |
| B-06 | MINOR (UNJUSTIFIED LOCAL) | reachability | Scope; Test 1 | C-33's on-path result covers paper-type maps only; zero-age witness unreachable | scope reworded (on-path for blind maps open, C-44); Test 1 extends values to reachable ages and e by memorylessness of services and Poisson arrivals | CLOSED (R2 + diff-only) |

Counterexample pass (both reviewers): |K_r| = 1, resources authorized for nothing, s with a single authorized class, shared selected classes, bounded supports, b(F) = ∞, weights zero, weights-only differences, β = 0, with/without postpone, one or zero working resources, non-class-uniform deletion sets, pooled classes, unreachable witnesses. Found: the empty-authorization definitional gap (A1, fixed), the empty-family case of Lemma prod (A2, fixed), the one-resource and weights-only examples showing the checklist wording is not the proved criterion (B-01, outside the corrected reading), the cemetery counterexample to the constant-map remark on general M (B-05, outside the corrected remark).

## Acceptance gate
Zero open FATAL/CRITICAL; hypotheses discharged per pass A's table (Lemma epoch, Thm nec, Lemma DK, Thm suff) and pass B's table (G1-01 real, G1-02 image, G1-03 classes/inv/lumpY, G1-04 deletion, G1-05 r4/compK/main, C-33 exact/nec/laws/num); no asymptotic statements; counterexample pass executed. **PASS.** Assumption delta: no theorem statement changed in substance; Def D extended to classes with no authorized class; Lemma prod requires m ≥ 1; claim text now states the exact R2 reading.

Test (checklist G1-07): Fig. 2 numbers 16/19 vs 5/6 and 2/3 vs 5/8 (and mean holding times 15/8 vs 2, 10/3 vs 15/4) recomputed from g107:lem:epoch at C-33's witnesses (§ g107:sec:fig2); equal to c33_paper_abstraction_not_exact.json and stored in experiments/results/proofs/g107_necessity_served_class.json (macros \resProofsGOneZeroSevenNecessityServedClass…). Pass B confirmed Tests 1, 2 and Corollary fig2 (a), (b).

audited main.tex sha256 (after header update): see PROOF_AUDIT.json.
