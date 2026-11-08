---
type: claim
node_id: claim:c03-r3-elapsed-time-exact
name: "R3 on elapsed time: deleting exponential elapsed times is SMDP-exact; residual times are latent"
description: "C-03: exact deletion of exponential elapsed times (mixed clocks allowed); residuals latent under BPMN+OPT Def. 2 paragraph"
node_type: claim
status: verified
provenance: "research/proofs/C-03_r3_elapsed_time/PROOF_AUDIT.md"
tags: []
date: 2026-11-07
added: 2026-11-07T09:26:01Z
---

# R3 on elapsed time: deleting exponential elapsed times is SMDP-exact; residual times are latent

**status:** `verified`

## Statement
On Fig. 2 with independent non-atomic durations and elapsed-time state, deleting the elapsed time of every exponential clock preserves the joint law of (next abstract state, holding time, reward) for every action (Theorem r3), whatever the laws of the other clocks. Under the paragraph after BPMN+OPT Def. 2 (p. 8) and Interpretation I, no quantity computable from the observed history equals a residual with positive probability (Prop. latent).

## Honest scope
Not claimed: exactness for non-exponential deletions (fails on Fig. 2: 0 vs 0.0238); deletion of residual times (fails, X-008); phase-type R3b (C-04); that simpn satisfies the independence assumptions E2/E6; the full-history part of C-01 A4 (still assumed); Fig. 1.

Update 2026-11-08: Interpretation I (= D-013) confirmed by the user. Reason recorded in decisions.md: a deployable policy may use only what the real process knows; simulator-drawn arrival and completion times are not known, and the full-calendar (Fig. 3) reading would let the policy see the future. Prop. latent and the residual-exclusion part of C-01 A4 therefore stand without the 'pending' caveat.

## Evidence chain
PROOF_AUDIT.json verdict PASS (round 2 raw WARN, 1 MINOR fixed verbatim); 3 Codex calls gpt-6-astra xhigh (D-012); no counterexample to the main theorem; main.tex sha256 e764977f...b7688a73

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

