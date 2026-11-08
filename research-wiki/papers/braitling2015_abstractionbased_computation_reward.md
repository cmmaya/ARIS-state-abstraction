---
type: paper
node_id: paper:braitling2015_abstractionbased_computation_reward
title: "Abstraction-Based Computation of Reward Measures for Markov Automata"
authors: ["Bettina Braitling", "Luis María Ferrer Fioriti", "Hassan Hatefi", "Ralf Wimmer", "Bernd Becker", "Holger Hermanns"]
year: 2015
venue: "VMCAI 2015 (LNCS)"
external_ids:
  arxiv: null
  doi: "10.1007/978-3-662-46081-8_10"
  s2: null
tags: ["ctmdp", "markov-automata", "abstraction", "time-bounded", "bounds"]
added: 2026-11-07T21:04:10Z
---

# Abstraction-Based Computation of Reward Measures for Markov Automata

## One-line thesis
First abstraction-refinement framework for Markov reward automata: a two-player stochastic reward game gives safe upper and lower bounds on optimal time-bounded accumulated rewards.

## Problem / Gap
Time-bounded properties of Markov automata (nondeterminism + exponential timing + instantaneous transitions) cannot use uniformization because of nondeterminism; discretization scales only to a few thousand states. Prior abstraction work covered only unbounded or step-bounded reachability in probabilistic automata.

## Method
Partition the state space and build a game abstraction that keeps the model's own nondeterminism (player 1) apart from the nondeterminism introduced by abstraction (player 2). A fixed-point characterization of expected time-bounded reward (ETR) on stochastic games is discretized with step δ; scheduler- and value-based refinement split blocks when the bound gap is too large.

## Key Results
- Thm 1 (soundness): the abstract least fixed points bracket the concrete one, lfp(inf) ≤ lfp(concrete) ≤ lfp(sup), for every state and time bound T.
- Thm 2: discretization error of the game value with step δ = T/k is O(δ) (explicit constant in the exit rate, reward rates and T).
- Experiments: substantial state-space reduction and speed-up versus direct analysis (IMCA).

## Assumptions
- Exponential (Markovian) timing only; no general durations.
- Finite models; rewards as state rates plus instantaneous rewards.

## Limitations / Failure Modes
- Gives two-sided bounds on the optimal value, not a loss bound for a policy computed on the abstraction and lifted back.
- Quality depends on the initial partition and refinement; no a priori bound from model syntax.

## Reusable Ingredients
- Game-based abstraction that separates model nondeterminism from abstraction nondeterminism; the bound gap is a built-in quality measure.
- Fixed-point characterization of time-bounded accumulated reward and its discretization error.

## Open Questions
- Can the partition be derived from model annotations instead of refinement loops?
- Extension to non-exponential timing (the paper lists bounded rewards and long-run average as future work).

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Closest controlled continuous-time abstraction work with time-bounded rewards (D-014 must-cite). For the BPM paper it is a neighbor for Level 2 on the safe route (exponential timing); our delta is that φ and its guarantee come from BPMN+OPT annotations, and we bound policy loss rather than bracket values.

