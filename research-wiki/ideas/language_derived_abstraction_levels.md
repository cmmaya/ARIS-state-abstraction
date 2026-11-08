---
type: idea
node_id: idea:language_derived_abstraction_levels
title: "Language-derived state abstraction levels for BPMN+OPT"
stage: active
outcome: pending
added: 2026-11-06T16:35:49Z
based_on: ["paper:dijkman2026_bpmnopt_conceptual_modeling", "paper:li2006_towards_unified_theory", "paper:abel2016_near_optimal_behavior"]
target_gaps: ["gap:G1", "gap:G2", "gap:G3"]
tags: ["state-abstraction", "bpmn", "smdp", "bounds"]
---

# Language-derived state abstraction levels for BPMN+OPT

**stage:** `active`  ·  **outcome:** `pending`

Syntactic rules over BPMN+OPT annotations decide the abstraction level (Li hierarchy) and compute its epsilon

## Thesis
Four levels on Li's hierarchy. L1 exact (R1 relevance slicing, R2 exchangeability, R3/R3b memoryless and phase-type durations on elapsed time, R4 reward as rate): zero loss, fully syntactic, validated. L2 epsilon-approximate (R5 time bins, R6 near-identical objects, R7 queue truncation): safe route via exponential/PH durations + uniformization + Abel bounds for R6/R7; rigorous route via AIS parked. L3 value-based: static-analysis proposer + Monte Carlo validation. L4 out of scope. Details: research/abstraction_rules.md.

Proof status 2026-11-08 (phase A, all checked by /proof-checker under D-012): R1-R4 exact on exponential Fig. 2 (claim:c01-level1-smdp-exactness, C-01); optimal policies kept for every horizon H and discount beta >= 0, incl. H = 200, beta = 0 (claim:level1_horizon_independent, C-02); R3 exact on elapsed time, residuals latent under Def. 2 (claim:c03-r3-elapsed-time-exact, C-03); R3b exact only on the phase-augmented PH model, not on simpn's uniform one (claim:c04-r3b-phase-type-exact, C-04). Open in phase A: C-05 (R2 with identity-bound actions), C-31 (policy information). D-013 confirmed by the user 2026-11-08: an event time is known only if fixed by past events or deterministic annotations (e.g. an appointment set by a decision), never just because the simulator has drawn it; so residuals are latent, policies act on elapsed time, X-008 stays discarded, and the full-calendar reading is at most a perfect-information benchmark.

## Key risks
Abel Lemma 2 vacuous with time bins (|S_A| factor). Discounted bounds certify only a proxy for the gamma=1, H=200 objective. PH phases unobservable at deployment (made precise by C-04: latent for history-only policies, belief b_f(a) = alpha e^{Ta}/(alpha e^{Ta} 1); C-26 still undecided). Novelty must be narrowed: SMDP discounting and discrete finite-horizon bounds are known.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

