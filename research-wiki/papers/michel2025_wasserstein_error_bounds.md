---
type: paper
node_id: paper:michel2025_wasserstein_error_bounds
title: "Wasserstein error bounds for aggregations of continuous-time Markov chains"
authors: ["Fabian Michel"]
year: 2025
venue: "arXiv"
external_ids:
  arxiv: "2512.16634"
  doi: null
  s2: null
tags: ["ctmc", "aggregation", "wasserstein", "transient"]
added: 2026-11-07T21:04:16Z
---

# Wasserstein error bounds for aggregations of continuous-time Markov chains

## One-line thesis
Wasserstein error bounds on transient distributions of aggregated CTMCs, with coarse Ricci curvature controlling error propagation; uncontrolled.

## Problem / Gap
Aggregation error bounds for CTMCs exist in total variation; they ignore the metric structure of the state space, and continuous-state processes need a metric-aware distance.

## Method
Bound the dynamics error of an aggregated CTMC by a Wasserstein matrix norm of ΠA − AQ, and control the propagation of accumulated error with the coarse Ricci curvature of the original chain.

## Key Results
- Thm 17: bound on the growth rate of W₁(p_t, p̃_t).
- Nonnegative curvature (e.g. translation-invariant chains) gives non-exploding bounds; negative curvature gives exponentially growing bounds, which make the bounds useless on several realistic examples.
- TV is the special case with the discrete metric.

## Assumptions
- Finite uncontrolled CTMCs with a chosen metric on states.

## Limitations / Failure Modes
- Exponential blow-up under negative curvature; the easier proxy for curvature makes it worse.
- No control or rewards.

## Reusable Ingredients
- Coarse Ricci curvature as the propagation constant in Wasserstein aggregation bounds.
- Stated as a first step toward discretizing continuous-state processes (aggregation = discretization).

## Open Questions
- When does a queueing/workflow chain have nonnegative curvature?

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Key for the separate AIS paper (D-014): binning elapsed times is a discretization of a continuous state, and the novelty check suggested Wasserstein instead of TV. This paper shows Wasserstein bounds can still blow up unless curvature is nonnegative, so the elapsed-time Lipschitz problem (G4) remains open.

## Abstract (original)

> We study the approximation of a (finite) continuous-time Markov chain by a Markov chain on a reduced state space, and we provide formal error bounds for the approximated transient distributions in the Wasserstein distance. These bounds extend previous work on error bounds in the total variation distance, and are the first step towards a generalization to continuous-time Markov processes with continuous state spaces. A Wasserstein matrix norm is used to bound the error caused by the lower-dimensional approximation of the dynamics. In order to control the propagation of the accumulated error, we rely on the concept of coarse Ricci curvature of a Markov chain. The practical applicability of the presented bounds depends strongly on the curvature of the chain. Examples for CTMCs taken from the literature (where we added a metric on the state space) show that a negative curvature results in exponentially exploding bounds. On the other hand, certain CTMCs which we call translation-invariant always have non-negative curvature. When measuring the error in the total variation distance (a special case of the Wasserstein distance with the discrete metric), the curvature is also always non-negative. If it is strictly positive, the bounds presented in this paper are an improvement over previous work.

