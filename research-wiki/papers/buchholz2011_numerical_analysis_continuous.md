---
type: paper
node_id: paper:buchholz2011_numerical_analysis_continuous
title: "Numerical analysis of continuous time Markov decision processes over finite horizons"
authors: ["Peter Buchholz", "Ingo Schulz"]
year: 2011
venue: "Computers & Operations Research"
external_ids:
  arxiv: null
  doi: null
  s2: null
tags: ["ctmdp", "finite-horizon", "uniformization"]
added: 2026-11-07T21:04:13Z
---

# Numerical analysis of continuous time Markov decision processes over finite horizons

## One-line thesis
Uniformization-based computation of finite-horizon CTMDP policies with a computed error bound and adaptive step length (numerical error, not aggregation).

## Problem / Gap
_Not stated in source — PDF not in literature/; summary from Buchholz et al. 2017, which cites it as [8], Comput. OR 38(3):651–659._ Computing ε-optimal policies for finite-horizon CTMDPs.

## Method
Per Buchholz et al. (2017): a uniformization-based backward algorithm that computes an ε-optimal piecewise-constant policy with a computed error bound and adaptive step length; only for rewards that do not depend on the decision.

## Key Results
_Not stated in source (PDF not available)._

## Assumptions
- Finite CTMDP; decision-independent rewards (per the 2017 follow-up).

## Limitations / Failure Modes
- Decision-independent rewards only; superseded in speed and scope by Buchholz et al. 2017.

## Reusable Ingredients
- Uniformization with a computed error bound for finite-horizon CTMDPs.

## Open Questions
_Not stated in source._

## Claims
_No claims tracked yet — populate via /proof-checker._

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

## Relevance to This Project
Numerical foundation for finite-horizon CTMDPs on the safe route (uniformized Fig. 2); bounds numerical error, not abstraction loss (C-18, D-014).

