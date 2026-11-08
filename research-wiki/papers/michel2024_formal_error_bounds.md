---
type: paper
node_id: paper:michel2024_formal_error_bounds
title: "Formal Error Bounds for the State Space Reduction of Markov Chains"
authors: ["Fabian Michel", "Markus Siegle"]
year: 2024
venue: "Performance Evaluation 2024"
external_ids:
  arxiv: "2403.07618"
  doi: null
  s2: null
tags: ["ctmc", "aggregation", "transient", "bounds"]
added: 2026-11-07T21:04:14Z
---

# Formal Error Bounds for the State Space Reduction of Markov Chains

## One-line thesis
Formal error bounds on approximated transient distributions of reduced (e.g. aggregated) DTMCs and CTMCs, bounding the error growth rate in continuous time; uncontrolled.

## Problem / Gap
Formal error bounds for approximate (non-lumpable) aggregation of Markov chains are rare; earlier CTMC bounds went through uniformization.

## Method
Approximate the chain on a reduced space via a disaggregation matrix A and reduced matrix Π (weighted aggregates allowed). Bound the transient error by the error matrix ΠA − AP (DTMC) or ΠA − AQ (CTMC, directly, without uniformization). Two algorithms (SVDdir, SVD + SEBA) search for aggregations with small error bounds.

## Key Results
- Thm 4 (DTMC): ‖e_k‖₁ ≤ ‖initial error‖₁ + Σ_j ⟨|π̃_j|, |ΠA − AP|·1⟩; for a stochastic Π, ≤ initial error + k·‖ΠA − AP‖.
- Thm 5 (CTMC): d/dt ‖e_t‖₁ ≤ ⟨|π̃_t|, |ΠA − AQ|·1⟩, so the error grows at most linearly in t.
- The bounds are tight for transient distributions in general, not for stationary ones; zero bound relates to (but is not equivalent to) lumpability notions.

## Assumptions
- Finite, uncontrolled DTMCs/CTMCs.

## Limitations / Failure Modes
- No actions, policies or rewards; transient distributions only.
- Finding a good aggregation is hard in general.

## Reusable Ingredients
- Error-matrix bound ΠA − AQ that grows linearly in time without uniformization: a direct per-unit-time ε_T for safe-route merges.

## Open Questions
- Extension to controlled chains (policy loss).

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Uncontrolled machinery for ε_T of safe-route merges R6/R7 over a time horizon (C-08, C-09); linear-in-t growth matches the corollary-level safe-route time bound noted in D-014.

## Abstract (original)

> We study the approximation of a Markov chain on a reduced state space, for both discrete- and continuous-time Markov chains. In this context, we extend the existing theory of formal error bounds for the approximated transient distributions. As a special case, we consider aggregated (or lumped) Markov chains, where the state space reduction is achieved by partitioning the state space into macro states. In the discrete-time setting, we bound the stepwise increment of the error, and in the continuous-time setting, we bound the rate at which the error grows. In addition, the same error bounds can also be applied to bound how far an approximated stationary distribution is from stationarity. Subsequently, we compare these error bounds with relevant concepts from the literature, such as exact and ordinary lumpability, as well as deflatability and aggregatability. These concepts define stricter than necessary conditions to identify settings in which the aggregation error is zero. We also consider possible algorithms for finding suitable aggregations for which the formal error bounds are low, and we analyse first experiments with these algorithms on a range of different models.

