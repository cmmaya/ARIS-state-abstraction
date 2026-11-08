---
type: paper
node_id: paper:li2026_learning_hand_off
title: "Learning to Hand Off: Provably Convergent Workflow Learning under Interface Constraints"
authors: ["Jiayu Li", "Enpei Zhang", "Dawei Zhou", "Elynn Chen", "Yujun Yan"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2605.19140"
  doi: null
  s2: null
tags: ["ais", "smdp", "options", "concurrent"]
added: 2026-11-07T21:04:14Z
---

# Learning to Hand Off: Provably Convergent Workflow Learning under Interface Constraints

## One-line thesis
Option-level SMDP extension of approximate information state with a representation bound under an effective discount below 1 (concurrent work; does not cover an undiscounted fixed time horizon).

## Problem / Gap
Multi-agent LLM pipelines that hand off a shared artifact across organizational boundaries have no learning framework with guarantees: Dec-POMDPs assume concurrent action, options assume a fully observing meta-controller, and AIS is single-agent and primitive-step.

## Method
Interface-constrained SMDP (IC-SMDP) with decision epochs at handoff times; each agent's observation is treated as an AIS of the latent SMDP state (reward error ε, evolution error δ in an IPM). IC-Q: asynchronous decentralized Q-learning with a random per-epoch discount γ^{τ}, coordinated by one scalar per handoff.

## Key Results
- The IC-SMDP induces a well-defined SMDP at handoff times to which AIS lifts with a quantifiable interface gap.
- Thm 1: finite-sample bound decomposing into neural approximation error, AIS interface gap, and mixing-time residual.
- IC-Q matches a centralized oracle on synthetic and multi-LLM tasks.

## Assumptions
- Discounted SMDP with random discount γ^{τ} and an SMDP-level Bellman contraction (A6).
- AIS conditions (B1) reward and (B2) evolution sufficiency per agent.

## Limitations / Failure Modes
- Discounted only; no undiscounted fixed calendar horizon and no random epoch count N_H.
- Theory needs contraction; zero-length epochs (γ^{0} = 1) are not discussed.

## Reusable Ingredients
- Lifting AIS (ε, δ) to SMDP decision epochs with random discount.

## Open Questions
- AIS for undiscounted finite calendar horizons (the separate paper's target).

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Concurrent work for the separate AIS foundations paper (D-014): it extends AIS to SMDPs but only discounted. Not a veto; it narrows the delta to the undiscounted fixed-time-horizon case with random N_H.

## Abstract (original)

> We study workflow learning in a setting where specialized agents hand off control through a shared artifact, each agent observes only a local function of that artifact and its own private state, and no centralized learner accesses joint trajectories -- the operating regime of multi-agent LLM pipelines that span organizational, vendor, or trust boundaries. We formalize this regime as an interface-constrained semi-Markov decision process (IC-SMDP), whose decision epochs occur at handoff times, and design IC-$Q$, an asynchronous decentralized $Q$-learning algorithm in which cross-agent coordination at every handoff is exactly one scalar. Our main result is a finite-sample bound for neural IC-$Q$ that decomposes into three independently controllable error sources: neural function-approximation error, interface representation gap, and a mixing-time residual, under the random option-duration discount. Establishing this bound requires lifting the approximate information state (AIS) framework from single-agent primitive-step MDPs to multi-agent SMDPs and controlling Markovian noise under random duration, neither of which has been done in prior work. To our knowledge this is the first finite-sample guarantee for neural $Q$-learning under decentralized partial observability. Four experiments: a controlled synthetic IC-SMDP that validates the bound term-by-term, multi-LLM mathematical reasoning, multi-agent routing, and multi-agent CPU programming, show that IC-$Q$ matches a centralized oracle without any agent observing joint trajectories, with each of the three error sources scaling along its corresponding axis as the bound predicts.

