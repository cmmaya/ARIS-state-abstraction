---
type: claim
node_id: claim:g101-class-ground-smdp
name: "G1-01: ground SMDP of every single-stage assignment model (class MF)"
description: ""
node_type: claim
status: verified
provenance: "research/proofs/G1-01_class_ground_smdp/PROOF_AUDIT.md"
tags: []
date: 2026-11-19
added: 2026-11-19T20:37:35Z
---

# G1-01: ground SMDP of every single-stage assignment model (class MF)

**status:** `verified`

## Statement
For every M in MF under M1-M3 and any admissible policy: belief invariant (residuals independent with laws F^[a] given the observed history), controlled kernel P_M(.|x,a), finitely many transitions in bounded time, residuals latent; epoch reward = negative weighted accrual cost.

## Honest scope
Ground model only; full event-history information; horizon objective and policy information in G1-06; no abstraction result.

## Evidence chain
PROOF_AUDIT.json verdict PASS, 4 Codex calls xhigh

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

