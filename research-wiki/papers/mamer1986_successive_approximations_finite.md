---
type: paper
node_id: paper:mamer1986_successive_approximations_finite
title: "Successive Approximations for Finite Horizon, Semi-Markov Decision Processes with Application to Asset Liquidation"
authors: ["John W. Mamer"]
year: 1986
venue: "Operations Research 34(4):638-644"
external_ids:
  arxiv: null
  doi: "10.1287/opre.34.4.638"
  s2: null
tags: ["smdp", "finite-horizon", "foundations"]
added: 2026-11-07T21:04:12Z
---

# Successive Approximations for Finite Horizon, Semi-Markov Decision Processes with Application to Asset Liquidation

## One-line thesis
Finite-horizon SMDPs with undiscounted total reward are solved by successive approximation, since the time-dependent optimality operator is an N-step contraction; illustrated by deadline asset liquidation.

## Problem / Gap
Optimal policies for finite-horizon SMDPs in continuous time depend on state and remaining time, and the usual route (discretize time, solve a sequence of discrete MDPs) gives little structural insight.

## Method
Define approximating problems that stop after N transitions or at the horizon W, whichever is first; show the dynamic programming operator on functions of (state, time) is an N-step contraction in a weighted sup norm (Lippman's unbounded-reward framework), so value iteration converges.

## Key Results
- Thm 1: the operators are N-step contractions, V is the unique solution of V = AV, and successive approximations converge to V.
- Asset liquidation by a deadline: a nonstationary reservation-price policy is optimal; several properties of the infinite-horizon policy carry over.

## Assumptions
- Regularity: there are α > 0, ε > 0 with sup F(α | x,a,y) ≤ 1 − ε (each sojourn exceeds α with probability ≥ ε), which rules out infinitely many transitions in finite time.
- General state and action spaces; w-bounded rewards (|R| ≤ w, ∫ w dp ≤ w + b).

## Limitations / Failure Modes
- No state abstraction or approximation-error bound; the result is existence and convergence.
- The regularity condition is what the N-step contraction needs (Huang & Guo 2011 later weaken it).

## Reusable Ingredients
- Choosing N > W/α makes the operator a contraction even without discounting: a way to get contraction on a finite time horizon with γ = 1.
- Truncating after N transitions as an approximating problem.

## Open Questions
- Same-time sequential decisions (sojourn 0 with positive probability) are allowed only with probability ≤ 1 − ε per step; does Fig. 2's sequential-decision semantics meet this?

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Foundation for finite calendar-horizon SMDPs; shows the horizon formulation is not new (D-014). Its regularity condition and N-step-contraction argument bear on C-07 (zero-length epochs) and on G2 for the separate AIS paper.

