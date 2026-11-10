---
type: paper
node_id: paper:ravindran2003_smdp_homomorphisms_algebraic
title: "SMDP Homomorphisms: An Algebraic Approach to Abstraction in Semi-Markov Decision Processes"
authors: ["Balaraman Ravindran", "Andrew G. Barto"]
year: 2003
venue: "IJCAI 2003"
external_ids:
  arxiv: null
  doi: null
  s2: null
tags: ["smdp", "homomorphism", "state-action-abstraction"]
added: 2026-11-06T16:32:40Z
---

# SMDP Homomorphisms: An Algebraic Approach to Abstraction in Semi-Markov Decision Processes

## One-line thesis
Defines SMDP homomorphisms (a state map plus state-dependent surjective action recodings preserving block transition-time probabilities and expected rewards) as a unified formalism for abstraction in SMDPs.

## Problem / Gap
Approximation and abstraction methods for MDPs and SMDPs implicitly use homomorphism-like maps but never state the concept; earlier minimization (Dean & Givan 1997) cannot merge states that are equivalent only up to a recoding of actions, as in symmetric problems.

## Method
- Discrete-time SMDP ⟨S, A, Ψ, P, R⟩ (Section 2, p. 2, following Dietterich 2000): P(s,a,s',N) is the probability of reaching s' from s under a in N ∈ ℕ time steps; R(s,a,N) the expected discounted reward for a in s completed in N steps.
- SMDP homomorphism (Section 3, p. 2, unnumbered Definition, Eqs. (1)–(2)): h: Ψ → Ψ' surjective, given by surjections f: S → S' and g_s: A_s → A'_{f(s)} for each s, with P'(f(s), g_s(a), f(s'), N) = Σ_{s''∈[s']_f} P(s,a,s'',N) and R'(f(s), g_s(a), N) = R(s,a,N) for all s, s' ∈ S, a ∈ A_s, N ∈ ℕ. An MDP homomorphism drops N.
- Isomorphisms, automorphisms and the symmetry group Aut M (Section 3, p. 3); simple projection homomorphisms for factored MDPs (Section 5, p. 3, Eqs. (3)–(4)); relativized options built on partial homomorphisms (Section 6.3, p. 4).

## Key Results
Checked against source 2026-11-10 (literature/ravindran_b_IJCAI03.pdf, 6 pp.; venue not printed on the PDF; Li, Walsh & Littman 2006, ref. [23], gives "IJCAI-03, pages 1011–1016").
- **Definition of SMDP homomorphism:** Section 3, p. 2, unnumbered; conditions are Eqs. (1) (block transition probabilities, jointly in next state and holding time N) and (2) (expected reward given N). Per-state action maps g_s are surjective onto A'_{f(s)}; the paper calls this state-dependent recoding "a key innovation".
- **Optimal-policy lifting is NOT proved here.** Section 4, p. 3, reports that the MDP result (an optimal policy of the homomorphic image induces an optimal policy of the original MDP; equal optimal values for pairs with the same image) is in the 2001 UMass tech report 01-43, and states only "It is easy to extend these results to SMDP models."
- Symmetry groups induce homomorphisms (Section 3, p. 3, citing the 2001 report); simple projection homomorphisms can be found by a backward search on the 2-TBN in time polynomial in the number of features (Section 5, p. 4); homomorphism conditions generalize Dietterich's MaxQ safe state-abstraction conditions (Section 6.5, p. 5, unnumbered definition of a "safe" projection).
- Empirical: one relativized option learns faster than five regular options on a rooms gridworld (Figure 3, p. 5); qualitative only.

## Assumptions
- Finite state and action sets (S = {1,…,n}, A finite, Section 2); A_s non-empty for every s.
- Discrete time: holding times N ∈ ℕ; rewards enter only through the expected reward R(s,a,N), not their distribution.
- The homomorphism is given (exact conditions); no metric or approximation in this paper.

## Limitations / Failure Modes
- Conditions (1) and (2) are very strict and often not met exactly (Section 7); approximate homomorphisms are deferred to Ravindran & Barto 2002 (SARA), and hierarchical variations in transition-time distributions are future work.
- Finding a minimal image is NP-hard (Section 7).
- No proofs in the paper itself: the policy-lifting result for SMDPs is asserted as an easy extension of the 2001 report.

## Reusable Ingredients
- State-dependent action recoding g_s with surjectivity onto the image's admissible set: the right notion when actions name objects (C-05's identity-bound actions).
- The holding-time-joint transition condition (1) as the template for SMDP lumpability, generalizable to the joint law of (next state, τ, reward).
- Automorphism groups of an SMDP as a source of homomorphisms (C-05 Theorem c05:thm:sym is the measure-theoretic analogue).

## Open Questions
- Is the SMDP policy-lifting result proved anywhere for continuous holding times and general state spaces? (Our C-01/C-03/C-05 prove what they need directly.)
- How to bound the loss of an approximate SMDP homomorphism with varying transition-time distributions (Section 7 calls this ongoing work)?

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
C-05 uses only the notion (no theorem cited): counting cases and resources with state-dependent action labels is an SMDP homomorphism in the sense of Section 3, extended to continuous holding times and the joint law of (next state, τ, reward), plus the decision-moment condition (H1) and measurability, which the paper does not have. Since the paper does not prove optimal-policy lifting for SMDPs, our zero-loss claims must rest on C-01/C-02/C-03, not on this citation.

Source check 2026-11-10 (C-17), uses and verdicts:
- C-05 main.tex l. 46 ("used only for the notion …; no theorem of it is cited"): exact.
- C-05 main.tex l. 87 (per-state surjective action maps, holding time in the transition law): exact; reworded to name Section 3 / Eqs. (1)–(2), the finite discrete-time setting and the expected-reward condition (wording only, recorded in C-05 PROOF_AUDIT.md).
- C-33 main.tex l. 79 ("surjectivity of a state-dependent action map in an SMDP homomorphism"): exact (g_s surjective).
- paper/stage_one_summary.tex l. 194 ("it is an SMDP homomorphism \cite{ravindran2003}") and l. 231 (exactness notions known): consistent as citations of the notion; when the paper is written, say "in the sense of Ravindran & Barto, extended to continuous holding times".
- research/decisions.md D-006 ("Identity-bound actions are handled by SMDP homomorphisms"): consistent; the paper treats symmetric equivalence via state-dependent action recoding, not object-naming actions or BPMN.
- checklist C-05 ("a state-dependent action map that preserves feasibility masks (Con) and decision moments (Mom)"): Con ↔ admissible pairs Ψ and surjectivity onto A'_{f(s)} is in the paper; Mom is our addition.
- Former one-line thesis on this page ("so optimal abstract policies lift to the ground SMDP"): not proved in this paper (Section 4 defers to the 2001 report); corrected above.
