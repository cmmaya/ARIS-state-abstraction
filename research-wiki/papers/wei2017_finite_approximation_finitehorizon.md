---
type: paper
node_id: paper:wei2017_finite_approximation_finitehorizon
title: "Finite approximation for finite-horizon continuous-time Markov decision processes"
authors: ["Qingda Wei"]
year: 2017
venue: "4OR 15(1):67-84"
external_ids:
  arxiv: null
  doi: "10.1007/s10288-016-0321-3"
  s2: null
tags: ["ctmdp", "finite-horizon", "approximation", "truncation"]
added: 2026-11-07T21:04:11Z
---

# Finite approximation for finite-horizon continuous-time Markov decision processes

## One-line thesis
Time discretization gives a finite approximation of finite-horizon expected-total-cost CTMDPs (denumerable states, unbounded rates and costs) with error estimates for the value and an approximate optimal policy.

## Problem / Gap
Finite-horizon CTMDP optimality equations rarely solve in closed form; van Dijk's time discretization builds an auxiliary DTMDP and does not cover denumerable states with uncountable actions.

## Method
Two steps. (I) Truncate the state space to S_n = {0,…,j_n} with finite admissible action sets close (Hausdorff distance) to the original ones, and bound the value gap between model M_n and M. (II) Partition [0,T] into equal parts and run a value iteration from the optimality equation directly, without an auxiliary DTMDP, and extract an approximate optimal policy.

## Key Results
- Thm 4.1: |V(t,i) − V_n(t,i)| ≤ Q₁·w(i)/w^{β−2}(j_n) for all t ∈ [0,T]: the truncation error decays with the Lyapunov weight at the truncation level, with constants growing like e^{cT}.
- Thm 4.2: error estimates for the time-discretized values and for the approximate optimal policy.
- Illustrated on a controlled birth-and-death system.

## Assumptions
- Denumerable states, Borel actions, unbounded transition and cost rates under Lyapunov-type drift conditions (Assumptions 3.1, 3.2, 4.1) with a weight function w ≥ 1.
- Finite-horizon expected total cost; existence results from Guo et al. (2015).

## Limitations / Failure Modes
- Truncation is of the state space by index, not an aggregation of similar states.
- Constants are exponential in T; no numerical tightness study beyond the example.

## Reusable Ingredients
- Lyapunov-weighted truncation bound: error ∝ w(i)/w^{β−2}(j_n), a template for the queue-overflow term of R7 on an unbounded queue (D-010).
- Time discretization of the optimality equation without an auxiliary DTMDP.

## Open Questions
- Does the truncation bound stay non-vacuous at H = 200 for Fig. 2's arrival and service rates?

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Template for R7 (queue cap K) on the unbounded Fig. 2 model (D-010, C-09): the cap needs an overflow term, which this paper bounds for finite-horizon CTMDPs. Must-cite under D-014.

