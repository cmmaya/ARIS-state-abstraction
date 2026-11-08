---
type: claim
node_id: claim:paper_abstraction_not_exact
name: "BPMN+OPT's Fig. 2 abstraction (n_P1, n_P2, I) is not exact"
description: "Completion rates depend on type in service; exact L1 state needs oncologist status: 324 vs 144 states (queue cap 5)"
node_type: claim
status: unproven
provenance: "research/checklist.md C-33 (no proof folder yet)"
tags: []
date: 2026-11-08
added: 2026-11-08T07:17:09Z
---

# BPMN+OPT's Fig. 2 abstraction (n_P1, n_P2, I) is not exact

**status:** `unproven`

## Statement
Even with exponential durations, (n_P1, n_P2, I) is not a model-irrelevance abstraction of the Fig. 2 SMDP; the exact Level-1 abstraction tracks each oncologist's status in {idle, P1, P2}, giving 324 states at queue cap 5 versus 144.

## Honest scope
Model-exactness only; whether the paper's abstraction loses value is untested (H-001). Not proved: a failed sufficient condition (C-01 remark 'Paper's abstraction') is not a proof of non-exactness, and the 324 vs 144 count says nothing about exactness. Candidate proof (unchecked sketch, C-33): one waiting P1, o1 idle, o2 serving P1 vs P2; same image (1,0,1); under postpone tau ~ Exp(lambda+mu(o2,1)) vs Exp(lambda+mu(o2,2)), which differ when mu(o2,1) != mu(o2,2). Without postpone the argument needs the abstract action map fixed to the paper's (type, oncologist) labels.

## Evidence chain
State count computed during validation (notes 2026-11-05); not yet a results JSON. Note 2026-11-08: no proof folder backs this claim. C-01 (research/proofs/C-01_level1_exactness/main.tex, remark 'Paper's abstraction') shows only that its sufficient condition fails for (n_P1, n_P2, I) when mu(o,1) != mu(o,2); in its own words a failed sufficient condition is not a proof of non-exactness, and this claim lies outside C-01. Status 2026-11-08: downgraded from verified (set at project initialization from the 2026-11-06 notes, never /proof-checker) to unproven; becomes verified only when C-33 passes /proof-checker.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

