---
type: paper
node_id: paper:li2006_towards_unified_theory
title: "Towards a Unified Theory of State Abstraction for MDPs"
authors: ["Lihong Li", "Thomas J. Walsh", "Michael L. Littman"]
year: 2006
venue: "ISAIM 2006"
external_ids:
  arxiv: null
  doi: null
  s2: null
tags: ["state-abstraction", "mdp", "hierarchy"]
added: 2026-11-06T16:32:39Z
---

# Towards a Unified Theory of State Abstraction for MDPs

## One-line thesis
Orders five exact state abstractions of finite MDPs (model, Q^π, Q*, a*, π*-irrelevance) and states which keep planning, Q-learning and model-based learning optimal; π*-irrelevance keeps none.

## Problem / Gap
Abstraction schemes (bisimulation, homomorphisms, utile distinction, policy irrelevance, …) were developed independently, with known negative results (McCallum; Gordon's SARSA chattering) but no unified definition or account of what each preserves.

## Method
- Finite MDP ⟨S, A, P, R, γ⟩, γ ∈ [0,1], bounded R (Section 2, p. 2). Abstraction φ: S → S̄ with a weighting function w over each block defines the abstract MDP (Definition 1, p. 3); abstract policies lift by π(s,a) = π̄(φ(s),a) (p. 4). The action set A is the same in ground and abstract MDP.
- "Finer than" order ⪰ on abstractions (Definition 2, p. 4), a partial order (Theorem 1, p. 4).
- Five abstraction types (Definition 3, pp. 4–5), with w arbitrary but fixed: (1) φ_model: equal R^a and equal block transition sums for every a; (2) φ_Q^π: equal Q^π for every π; (3) φ_Q*: equal Q*; (4) φ_a*: a common optimal action per block with equal Q*(·,a*) = max Q*; (5) φ_π*: a common optimal action per block (values may differ).
- Q-learning on the abstract state-action space with Robbins–Monro step sizes; model-based RL that estimates the abstract MDP; "locally checkable" abstractions Φ_lc (Section 3.5).

## Key Results
Checked against source 2026-11-10 (literature/Li Walsh & Littman 2006.pdf, 10 pp.). The PDF prints no venue, DOI or arXiv id; "ISAIM 2006" is from the existing record, not re-verified. All theorem proofs are sketches; Theorem 2's strictness ("not equal in general") is asserted without examples.
- **Ladder:** Theorem 2 (Section 3.4, p. 5): for any MDP, φ_0 ⪰ φ_model ⪰ φ_Q^π ⪰ φ_Q* ⪰ φ_a* ⪰ φ_π*.
- **Planning:** Theorem 3 (p. 5): with φ_model, φ_Q^π, φ_Q*, φ_a* the optimal abstract policy is optimal in the ground MDP; for φ_π* there are examples where it is suboptimal ([14], Figure 1(b), p. 7). Proof sketch: contraction of the abstract value-iteration operator (needs γ < 1, not stated).
- **Q-learning:** Theorem 4 (p. 5), assuming every (s,a) is visited infinitely often and Σα_t = ∞, Σα_t² < ∞: (1) with φ_model, φ_Q^π, φ_Q* Q-learning converges to the ground Q* and the abstract greedy policy is optimal; (2) with φ_a* it need not converge (chattering under a changing behaviour policy, Figure 1(a,c)), but with a fixed behaviour policy it converges to a Q̄* (w-dependent) whose greedy policy is optimal; (3) with φ_π* it can converge to a Q whose greedy policy is suboptimal.
- **Model-based RL:** Theorem 5 (p. 6): with φ_model, φ_Q^π, φ_Q*, φ_a* and fixed w, the empirical abstract model converges and model-based RL yields a greedy policy optimal in the ground MDP; for φ_π* optimality is not guaranteed in general.
- **Coarsest guaranteed type:** Theorem 6 (Section 3.5, p. 7): within locally checkable abstractions Φ_lc, φ_a* is the coarsest for which model-based RL (Thm 5 conditions) or Q-learning with a fixed policy converges to a greedy-optimal value function (argument only).
- Summary (Section 3.6, p. 8): with φ_π* "even optimal planning is generally lost", although an optimal policy is representable. Table 2 (p. 9): abstract-state counts on TAXI, COFFEE, BITFLIP.

## Assumptions
- Finite S and A; one shared action set (no action recoding); bounded rewards; discount factor γ.
- Exact equality in Definition 3; a fixed weighting function w (Theorems 4(2), 5).
- Tabular learners; Q-learning convergence needs infinite visitation and Robbins–Monro step sizes.

## Limitations / Failure Modes
- MDPs only: no SMDPs, holding times, finite horizons or continuous state spaces.
- Proofs are sketches; strictness of the ladder is asserted, not exhibited.
- The discovery problem (how to find φ) is explicitly left open (Section 5, p. 9); exact equality is "often too stringent" (Section 5).

## Reusable Ingredients
- The five-level ladder as a vocabulary for "what a φ preserves" (our Levels 1–4).
- The split between planning (Thm 3), Q-learning (Thm 4) and model-based learning (Thm 5) guarantees: φ_a* preserves planning but not Q-learning under a changing policy.
- The Figure 1(b) construction showing why φ_π* breaks Bellman backups.

## Open Questions
- Extensions named by the authors (Section 5, p. 9): approximate/soft abstraction, abstraction with action homomorphisms (Ravindran & Barto 2003), hierarchical RL, operations on abstractions.
- How to discover φ_Q^π or φ_Q* without enumerating value functions.

## Claims
- claim:paper_abstraction_not_exact (uses)
- claim:level1_horizon_independent (uses)
- claim:c01-level1-smdp-exactness (uses: model-irrelevance type)
- claim:c03-r3-elapsed-time-exact (uses: model-irrelevance type)
- claim:c04-r3b-phase-type-exact (uses: model-irrelevance type, on the PH model)

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
The ladder behind the four levels (Theorem 2). Level 4 (φ_π*) is out of scope because Li gives no planning, Q-learning or model-based guarantee for it (Thms 3–5; X-005). Li leaves the discovery of φ open (Section 5), which is gap G1. Our "model-irrelevance abstraction of the SMDP" is an extension of Definition 3(1): joint law of (next state, holding time, reward) instead of expected one-step reward and block transitions, and (C-01, C-05) state-dependent action labels, which Li lists as future work (C-42).

Source check 2026-11-10 (C-17), uses and verdicts:
- RESEARCH_BRIEF.md l. 8, 10; decisions.md D-002; stage_one_summary.tex l. 86, 231 (ladder; exact notions known; both assume φ is given): exact (Theorem 2; Section 5 "discovery problem").
- stage_one_summary.tex Table (l. 101–106), "Abstraction type \cite{li2006}": Level 1 "model-irrelevance, exact" needs rewording (SMDP analogue with action labels; C-42); Level 2 "model-irrelevance, ε" is Abel 2016's relaxation, not Li; Levels 3–4 exact.
- backlog X-005 ("no learning guarantee"): exact (Thm 4(3), Thm 5); Li also shows no planning guarantee (Thm 3, Section 3.6).
- abstraction_rules.md Level 1 line ("optimal policy and tabular Q-learning convergence are preserved"): Thm 3 and Thm 4(1), but for finite discounted MDPs with a shared action set; reworded 2026-11-10 (Q-learning on our SMDP not claimed, C-42).
- C-02 main.tex l. 282 ("state policy preservation for discounted MDPs via Bellman equations"): exact in substance (Thm 3, contraction sketch); reworded to name Theorem 3 (wording only, C-02 PROOF_AUDIT.md).
- C-01 l. 22, 314; C-03 l. 281; C-04 l. 296 and their summary.tex ("model-irrelevance abstraction of the SMDP (next abstract state, holding time and reward jointly)"): the parenthesis defines our SMDP notion; it extends Li's MDP Definition 3(1), and C-01 adds state-dependent action maps. Not wrong, but the term should say it is an extension (C-42). No proof math touched.
- Level 3 (φ_a*) caveat: Li's Thm 4(2) says Q-learning with φ_a* can chatter unless the behaviour policy is fixed.
