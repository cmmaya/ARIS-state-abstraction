---
type: paper
node_id: paper:huang2011_finite_horizon_semimarkov
title: "Finite horizon semi-Markov decision processes with application to maintenance systems"
authors: ["Yonghui Huang", "Xianping Guo"]
year: 2011
venue: "European Journal of Operational Research 212(1):131-140"
external_ids:
  arxiv: null
  doi: null
  s2: null
tags: ["smdp", "finite-horizon", "foundations"]
added: 2026-11-07T21:04:12Z
---

# Finite horizon semi-Markov decision processes with application to maintenance systems

## One-line thesis
For finite-horizon SMDPs with denumerable states, the value function is the minimum nonnegative solution of the optimality equation, an optimal policy exists, and an algorithm computes it.

## Problem / Gap
Finite-horizon SMDP optimality over all randomized history-dependent policies (which may use the remaining horizon) was open; Mamer (1986) needs the standard regularity condition and N-step contractions.

## Method
Use an invariant-imbedding of the remaining horizon k_n into the history (horizon-relevant policies) and a minimum nonnegative solution approach instead of contractions.

## Key Results
- The value function is the minimum nonnegative solution of the optimality equation.
- An optimal horizon-relevant stationary policy (depending on state and remaining time) exists (Thm 3.2), with a value-iteration algorithm.
- Maintenance example: lower cost rates do not always give lower expected total cost.

## Assumptions
- Denumerable states, finite admissible action sets, cost rate bounded below.
- Assumption 2.1: under every policy, the number of decision epochs in [0,T] is finite almost surely (implied by, and weaker than, the regularity condition Q(δ, E | i,a) ≤ 1 − ε, Prop 2.1).

## Limitations / Failure Modes
- No approximation or abstraction bounds; existence and computation only.
- Assumption 2.1 is acknowledged to be hard to verify in applications.

## Reusable Ingredients
- The remaining horizon as part of the state/history: the right information state for a finite calendar horizon.
- Assumption 2.1 as the minimal 'finitely many epochs' condition.

## Open Questions
- Policy-uniform moment bounds on the number of epochs (needed for loss bounds) are not addressed.

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Foundation reference for the finite calendar horizon (D-014). Assumption 2.1 is the condition C-02 and C-07 rely on for Fig. 2 (finitely many epochs, incl. zero-length ones); the separate AIS paper needs a stronger, policy-uniform version (G2).

