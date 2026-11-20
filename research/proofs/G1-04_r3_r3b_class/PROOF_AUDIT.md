# PROOF_AUDIT: G1-04 (R3 and R3b on 𝔐_F2)

Target: research/proofs/G1-04_r3_r3b_class/main.tex (draft 2026-11-19 by /proof-writer; reconciled with checked G1-03 @ ea202b2 and checked 2026-11-20 in the scheduled run finish-g1-04).
Budget: D-012 and the user's override for this run (gpt-6-astra, `model_reasoning_effort: "medium"`, `sandbox: "read-only"`, `features: {"shell_tool": false}`, all material pasted; ≤ 5 calls). Calls used: **4**. Effort that ran: medium on every call. appliedCaps on every call: `features.multi_agent forced false`. No usage-limit error. RENDER_HTML = false.

## Before the review: reconciliation with G1-03 (proof-writer, 2026-11-20)
The 2026-11-19 draft was written against a draft of G1-03. Changes: G1-03 cited as checked @ ea202b2 (header, Sources, Status; "dependence on a draft" paragraph and scope item removed); Test 4 uses G1-03's final configuration (case 8 age 0.25, not 0.1); Tests 1–2 add the composition φ₃∘ψ_R1 on C-03's model, as G1-03 §g103:sec:fig2 does for ψ12. No statement changed.

## Round 1, pass A (Groups A+B): call 1, thread 01a1f870-cde4-73f3-a286-fcbfd1b072c1, medium
Verdict WARN (0 FATAL, 0 CRITICAL, 2 MAJOR). All named results otherwise passed A–H (interchanges are of non-negative functions against kernels; empty busy sets, all/no deletions, ties, order-1 PH, zero entries of α checked).

| id | severity | finding | disposition |
|---|---|---|---|
| G104-A01 | MAJOR | prop:counter's general sentence: memorylessness lemma (as paraphrased in the excerpt) assumed everywhere-positive survival | Excerpt artifact (the exact c03:lem:memo quantifies over a with F̄(a)>0); fixed anyway by quoting the exact statement and spelling out the contrapositive. ADD_REFERENCE. Closed in round 2. |
| G104-A02 | MAJOR | Test 4: non-exactness of deleting r₃'s elapsed time asserted from unequal residual laws only | Fixed: explicit comparison y vs y₀ (σ_{r3}=0); for 0.7<t<1, P(τ>t)=e^{-νt}(2.7−t)/2 vs e^{-νt}. ADD_DERIVATION. Closed. |

## Round 1, pass B (Groups C+D): call 2, thread 01a1f874-3821-7b81-947c-222b396d3dcd, medium
Verdict FAIL (0 FATAL, 2 CRITICAL, 3 MAJOR, 1 MINOR). Counts re-derived by the reviewer: 36·76·184 = 503,424; 9,065; 324; ¼(1−e^{-0.1}) ≈ 0.0238.

| id | severity | finding | disposition |
|---|---|---|---|
| G104-B01 | MAJOR | Claim (B) omitted ξ-independent orders, Borel representations, phase-level initial condition, init(c) for the belief part | Fixed: Claim (B) now names as:ph, as:init(a)(b), as:phclasses, and as:init(c) for the history-only sentence (the theorem statements already had them). Closed. |
| G104-B02 | CRITICAL (INVALID+LOCAL) | "every configuration is admissible: 𝒴° = 𝒴" false for unauthorized pairs with bounded-support laws | Fixed: 𝒴°_au = 𝒴_au; unauthorized pairs never occur in 𝒴°_au or in the augmented space; same change in lem:measph. Closed. |
| G104-B03 | CRITICAL (candidate) | mutual independence of clocks for c04:lem:race not discharged | Largely an excerpt artifact (as:init states mutual independence); fixed by an explicit discharge paragraph in prop:markov step (1). Round 2: PARTIAL → N01. |
| G104-B04 | MAJOR | φ̂ identified with "C-04's ψ_R3b followed by counting waiting cases" | Fixed: restricted to Fig. 2 after R1, all R2 deletions and the coordinate correspondence listed. Closed. |
| G104-T04 | MAJOR | = A02 | Same fix. Closed. |
| G104-R01 | MINOR | R3's precondition is an annotation; link to Borel deletion sets missing | Fixed: "Rule interface" sentence in def:del. Closed. |

## Round 2 (fix re-review + Phase 3.5 check of the CRITICAL fixes B02, B03; not blind): call 3, thread 01a1f877-c30c-7290-b57b-b60118302c8d, medium
6 issue groups CLOSED, B03 PARTIAL, 1 new: **G104-N01** (MAJOR): regeneration in prop:markov step (1) must hold given the full next information field (slot phase processes on the interval), not only event data and endpoint phases. Verdict WARN (not FAIL), so the Opus review of the user's override was not triggered. The Phase 3.5 check of the CRITICAL fixes was part of this call, which was therefore not blind; no FATAL in round 1, so no blind round 3.
Fix: C-04 Lemma c04:lem:race(iii) conditions on 𝓔 = σ(I, whole stopped paths of all clocks), which contains the slot phase processes on [t_ℓ, t_ℓ+E]; sentence added stating this and the strong Markov reading of (iii). ADD_REFERENCE.

## Diff-only: call 4, thread 01a1f879-b4fa-7b12-9ebf-89501b154b8c, medium
N01 CLOSED, fix correct, no new issue. **PASS.**

## Acceptance gate
1. Zero open FATAL/CRITICAL: yes (B02 closed; B03 closed via N01).
2. Hypotheses explicit; applications discharged (lumpY closure from g103:lem:inv; G1-03's (K1) display reused with the ambient-space convention; c03:lem:memo at deleted families; c04:lem:race hypothesis at every transition point; c04:lem:lump's (M1)–(M4)): yes.
3. No asymptotic statements.
4. Counterexample pass: reviewers tried unauthorized pairs with bounded support (B02, fixed), attribute-dependent Erlang orders (B01, excluded by as:ph), shared renewal sequences between streams (B03, excluded by as:init), information enlargement (N01, fixed), empty busy sets, all/no deletions, ties, order-1 PH, zero α entries, postpone variant. None breaks the theorems as stated.
**Gate: PASS.** main.tex `Status: checked`.

## Test (G1-04)
- Fig. 2 all exponential: φ₃ (maximal deletion set) followed by the age deletion of R4 is C-01's φ = (n₁,n₂,b_{o1},b_{o2}) up to constant ⋆ coordinates (Test 1); on C-03's model via φ₃∘ψ_R1.
- simpn's Fig. 2 (only arrivals exponential): φ₃ followed by age deletion is C-05's φ with 𝔛 = {A} (Test 2); prop:counter shows σ_{o1} cannot be deleted.
- Erlang instance: φ̂ after age deletion is C-04's φ_PH; Cartesian count (K+1)²(1+27+48)(1+75+108) = 36·76·184 = 503,424 at K = 5, equal to c04:cor:count and to experiments/results/proofs/c04_r3b_phase_type.json (checked by script 2026-11-20; also 9,065 decision states).
- 3-resource instance (Test 4): R3 deletes case 5's Exp(ν) elapsed time and the arrival clock; deleting r₃'s U(1,3) elapsed time is shown not exact.
Age deletion (R4) and composition remain G1-05.
