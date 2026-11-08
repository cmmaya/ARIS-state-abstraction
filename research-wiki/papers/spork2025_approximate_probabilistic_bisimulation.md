---
type: paper
node_id: paper:spork2025_approximate_probabilistic_bisimulation
title: "Approximate Probabilistic Bisimulation for Continuous-Time Markov Chains"
authors: ["Timm Spork", "Christel Baier", "Joost-Pieter Katoen", "Sascha Klüppelholz", "Jakob Piribauer"]
year: 2025
venue: "CAV 2025"
external_ids:
  arxiv: "2505.15587"
  doi: null
  s2: null
tags: ["ctmc", "approximate-bisimulation", "time-bounded"]
added: 2026-11-07T21:04:15Z
---

# Approximate Probabilistic Bisimulation for Continuous-Time Markov Chains

## One-line thesis
(epsilon, delta)-bisimulation for CTMCs bounding differences in time-bounded and reward-bounded reachability; uncontrolled.

## Problem / Gap
CTMC model-checking results should be robust to imprecise rates; existing τ-quasi-lumpability uses one additive tolerance and cannot separate transition-probability changes from exit-rate changes.

## Method
(ε, δ)-bisimulation: additive tolerance ε on transition probabilities and multiplicative tolerance δ on exit rates. Bounds on timed reachability come from uniformization plus a DTMC bound, and, for the (0, δ) case, from Erlang-CTMC and spectral arguments.

## Key Results
- (ε, δ)-bisimilarity is the largest such relation, additive in ε and δ, and equals strong bisimilarity iff ε = δ = 0 (Thm 7).
- DTMC bound used: |Pr(◇^{≤k} g) difference| ≤ 1 − (1 − ε)^k (Thm 4, from prior work).
- The uniformization-based bound is tight for δ = 0 but usually performs poorly when δ > 0 (exit-rate differences); Erlang and spectral bounds do better.

## Assumptions
- Finite uncontrolled CTMCs; unique absorbing goal state for the reachability bounds.

## Limitations / Failure Modes
- No nondeterminism/actions; rewards only as reward-bounded reachability.
- Spectral bounds are tight in shape but inflated by large constants.

## Reusable Ingredients
- Separate multiplicative tolerance for exit rates.
- Evidence that uniformization-based bounds are loose for rate perturbations.

## Open Questions
- Extension with reward tolerance and to controlled models (listed as future work).

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Warning for the safe route: R6 merges oncologists whose service rates differ (an exit-rate perturbation, δ > 0), exactly the case where uniformization-based bounds perform poorly. Bears on C-08 and H-003.

## Abstract (original)

> We introduce $(\varepsilon, δ)$-bisimulation, a novel type of approximate probabilistic bisimulation for continuous-time Markov chains. In contrast to related notions, $(\varepsilon, δ)$-bisimulation allows the use of different tolerances for the transition probabilities ($\varepsilon$, additive) and total exit rates ($δ$, multiplicative) of states. Fundamental properties of the notion, as well as bounds on the absolute difference of time- and reward-bounded reachability probabilities for $(\varepsilon,δ)$-bisimilar states, are established.

