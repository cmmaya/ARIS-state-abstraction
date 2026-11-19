---
type: claim
node_id: claim:g102-r1-relevance-slicing
name: "G1-02: R1 relevance slicing is exact on M_F2"
description: ""
node_type: claim
status: verified
provenance: "research/proofs/G1-02_r1_relevance_slicing/PROOF_AUDIT.md"
tags: []
date: 2026-11-19
added: 2026-11-19T23:14:40Z
---

# G1-02: R1 relevance slicing is exact on M_F2

**status:** `verified`

## Statement
For every M in M_F2 with named attributes and declared ptime read sets, deleting attributes outside Reads(M) is a model-irrelevance abstraction of the SMDP (next abstract state, tau, reward), also conditionally on the observed history; reduced model in M_F2.

## Honest scope
One-task class only (no updates/guards: Reads is a union). Syntactic, sufficient not necessary. (A+) fixpoint and reachable-set refinement open (C-44).

## Evidence chain
PROOF_AUDIT.json PASS (4 Codex calls, gpt-6-astra xhigh); Fig. 2 test = C-01 psi_1

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

