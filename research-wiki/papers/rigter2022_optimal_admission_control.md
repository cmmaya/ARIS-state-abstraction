---
type: paper
node_id: paper:rigter2022_optimal_admission_control
title: "Optimal Admission Control for Multiclass Queues with Time-Varying Arrival Rates via State Abstraction"
authors: ["Marc Rigter", "Danial Dervovic", "Parisa Hassanzadeh", "Jason Long", "Parisa Zehtabi", "Daniele Magazzeni"]
year: 2022
venue: "AAAI 2022"
external_ids:
  arxiv: "2203.08019"
  doi: null
  s2: null
tags: ["queueing", "state-abstraction", "finite-horizon", "continuous-time"]
added: 2026-11-07T21:04:11Z
---

# Optimal Admission Control for Multiclass Queues with Time-Varying Arrival Rates via State Abstraction

## One-line thesis
Admission control for a bufferless multiclass queue with time-varying Poisson arrivals over a finite horizon, solved via a discrete-time hybrid-state MDP that converges to the continuous-time optimum, with a state-abstraction approximation for scale.

## Problem / Gap
Admission control for a bufferless multiclass queue with N identical servers, continuous task prices and time-varying Poisson arrivals over a finite horizon; prior multiclass queue control assumes infinite horizon and constant rates.

## Method
Discretize time into a finite-horizon discrete-time hybrid factored MDP (at most one arrival considered per step); show the value is piecewise-linear in price, giving a critical-price threshold policy, and solve exactly. For scale, aggregate task-class combinations by k-means clustering of Q-values and critical prices from a stationary average-rate problem.

## Key Results
- Props 1–3: structure of the optimal value (piecewise-linear in price) and an optimal threshold policy.
- Prop 4: the discrete-time solution converges to the continuous-time optimum as the time step → 0.
- Prop 5: states whose rejection Q-values and critical prices are within ε/2 have ε-close Q-values; with Abel et al. (2016) (Eq. 18) the loss of the lifted abstract policy is then claimed to be O(ε).
- Better average total price than baselines on synthetic data and a financial fraud data set.

## Assumptions
- Exponential service rates per class; time-varying Poisson arrivals with Lipschitz rates; no buffer.
- Abstraction step uses optimal Q-values of a surrogate stationary problem.

## Limitations / Failure Modes
- The abstraction guarantee rests on Q*-similarity (Abel 2016, a discounted result) applied to a finite-horizon problem; the clustering heuristic itself has no bound.
- Authors list reward lower bounds as a function of abstract-state count as future work.

## Reusable Ingredients
- Cluster states by Q-values of a cheaper stationary surrogate: a practical propose step for value-based (Level 3) abstraction.
- Proof that a time-discretized finite-horizon MDP converges to the continuous-time optimum.

## Open Questions
- What finite-horizon guarantee holds for the Q-value clustering?

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Closest application neighbor (finite-horizon continuous-time queues with state abstraction). Its abstraction is value-based, like our Level 3 (D-005), and its guarantee is cited, not derived from the model; our delta is annotation-derived φ with a stated guarantee per level (D-006 a, D-014).

## Abstract (original)

> We consider a novel queuing problem where the decision-maker must choose to accept or reject randomly arriving tasks into a no buffer queue which are processed by $N$ identical servers. Each task has a price, which is a positive real number, and a class. Each class of task has a different price distribution and service rate, and arrives according to an inhomogenous Poisson process. The objective is to decide which tasks to accept so that the total price of tasks processed is maximised over a finite horizon. We formulate the problem as a discrete time Markov Decision Process (MDP) with a hybrid state space. We show that the optimal value function has a specific structure, which enables us to solve the hybrid MDP exactly. Moreover, we prove that as the time step is reduced, the discrete time solution approaches the optimal solution to the original continuous time problem. To improve the scalability of our approach to a greater number of task classes, we present an approximation based on state abstraction. We validate our approach on synthetic data, as well as a real financial fraud data set, which is the motivating application for this work.

