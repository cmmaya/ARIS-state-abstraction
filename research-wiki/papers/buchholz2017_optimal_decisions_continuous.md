---
type: paper
node_id: paper:buchholz2017_optimal_decisions_continuous
title: "Optimal decisions for continuous time Markov decision processes over finite planning horizons"
authors: ["Peter Buchholz", "Iryna Dohndorf", "Dimitri Scheftelowitsch"]
year: 2017
venue: "Computers & Operations Research"
external_ids:
  arxiv: null
  doi: null
  s2: null
tags: ["ctmdp", "finite-horizon", "uniformization"]
added: 2026-11-07T21:04:13Z
---

# Optimal decisions for continuous time Markov decision processes over finite planning horizons

## One-line thesis
Computes epsilon-optimal time-dependent policies for CTMDPs over finite time intervals, where the optimal policy may change at arbitrary times; addresses the lack of a naive finite-horizon CTMDP-to-DTMDP policy correspondence.

## Problem / Gap
Finite-horizon CTMDP optimal policies may switch at arbitrary times, and there is no direct correspondence between the CTMDP and its uniformized DTMDP, so standard policy iteration does not apply; the uniformization algorithm of Buchholz & Schulz (2011) needed decision-independent rewards.

## Method
Two uniformization-based backward algorithms for decision-dependent rewards: one computes an ε-optimal piecewise-constant policy with strict upper and lower bounds on the gain vector via a new, tighter upper bound; the other approximates the upper bound to adapt iterations and step size.

## Key Results
- ε-optimal piecewise-constant policies (Miller 1968 guarantees finitely many switches) with strict gain bounds for decision-dependent rewards.
- Faster than Buchholz & Schulz (2011) also for decision-independent rewards, especially when the policy rarely changes.

## Assumptions
- Finite state and action spaces; exponential sojourns; finite horizon (0,T].

## Limitations / Failure Modes
- Numerical solution error only; no state aggregation.
- Upper bound still conservative in the exact algorithm (hence the approximate variant).

## Reusable Ingredients
- Warning and remedy: a finite-horizon CTMDP is not solved by policy iteration on the uniformized DTMDP; use time-dependent backward computation.
- Strict upper/lower gain bounds as a certificate for a computed policy.

## Open Questions
- Combining these bounds with aggregation error (EPEW 2017 covers discounted/average only).

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
If the BPM paper adds a safe-route finite-time-horizon certificate (D-014, optional), this is the computational backbone and the reason a Poisson(ΛH) step-count shortcut is not valid. Must-cite under D-014; C-18.

