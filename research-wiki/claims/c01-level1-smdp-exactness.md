---
type: claim
node_id: claim:c01-level1-smdp-exactness
name: "R1-R4 are exact (model-irrelevance) abstractions of the exponential Fig. 2 SMDP"
description: "Joint law of (next abstract state, tau, reward) preserved for every action after R1, R1-R2, R1-R3, R1-R4 (C-01)"
node_type: claim
status: verified
provenance: "research/proofs/C-01_level1_exactness/PROOF_AUDIT.md"
tags: ["C-01", "level1", "proof"]
date: 2026-11-07
added: 2026-11-07T02:50:33Z
---

# R1-R4 are exact (model-irrelevance) abstractions of the exponential Fig. 2 SMDP

**status:** `verified`

## Statement
Under A1-A7 (Fig. 2 structure, unbounded queues; exponential durations with generic rates; R1 precondition; observability of events only; sequential decisions with optional postpone; accrual flow-time reward with discount beta >= 0; conditional product-law initialization), for each j=1..4 there is a kernel Q_{j,beta} on the abstract feasible graph with P_G((psi_j X', tau, R) in . | x,a) = Q_{j,beta}(. | psi_j x, g_x(a)) for every feasible (x,a), and under every admissible policy the conditional law given the observed history at each decision equals the same kernel. Corollary: at K=5 per queue, 324 Cartesian abstract states (175 decision states).

## Honest scope
Fig. 2 only; exponential durations only (not simpn's uniform ones); accrual reward, not lump-sum at completion; rules applied in the order R1->R4; exactness, not minimality; observability A4 is assumed pending C-03; horizon/discount policy preservation is C-02, not this claim; 324 is Cartesian (291 reachable without postpone).

## Evidence chain
PROOF_AUDIT.json verdict PASS (raw Codex round-3 verdict WARN, one MINOR fixed verbatim); rounds 1-3 via Codex gpt-6-astra (round 1 ultra pre-D-012, rounds 2-3 xhigh); counterexample passes found no counterexample to the final statement; main.tex sha256 1a7df151.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

