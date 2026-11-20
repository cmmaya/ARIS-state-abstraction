---
type: claim
node_id: claim:g104-r3-r3b-class
name: "G1-04: R3 and R3b are exact on MF after R1-R2"
description: ""
node_type: claim
status: verified
provenance: "research/proofs/G1-04_r3_r3b_class/PROOF_AUDIT.md"
tags: []
date: 2026-11-20
added: 2026-11-20T10:23:15Z
---

# G1-04: R3 and R3b are exact on MF after R1-R2

**status:** `verified`

## Statement
For M in MF after R1 and R2 (resource classes with equal auth and kernels), deleting the elapsed times of any Borel set of exponential families (streams, (class, case class, attribute) services) is exact: (next abstract state, holding time, reward) has a law depending only on (abstract state, G1-03 label), any beta>=0, with or without postpone, also conditionally on the observed history; non-exponential deletion fails on Fig. 2 with simpn's laws. On the phase-augmented model with fixed PH representations (attribute-independent orders, equal representations within a class) and a phase-level initial condition, counting cases/resources, keeping phases and deleting all elapsed times is exact relative to phase-informed information; history-only policies face G1-01's elapsed-time SMDP with PH laws.

## Honest scope
Ages kept (R4, composition: G1-05). R3b guarantee only on the PH model, its representation, phase-informed information (D-017; C-40 for the a-posteriori use); no PH-vs-original bound (H-005). Mixed PH/general families and pooling of representation-different resources not claimed (C-44).

## Evidence chain
PROOF_AUDIT.json verdict PASS; 4 Codex calls gpt-6-astra medium; round 1 2 CRITICAL + 5 MAJOR + 1 MINOR fixed; diff-only PASS. Tests: Fig. 2 gives C-01 phi and C-05 phi after age deletion; Erlang count 503,424 = c04:cor:count.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

