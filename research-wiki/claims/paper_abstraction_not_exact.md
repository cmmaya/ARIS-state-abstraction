---
type: claim
node_id: claim:paper_abstraction_not_exact
name: "BPMN+OPT's Fig. 2 abstraction (n_P1, n_P2, I) is not exact"
description: "C-33 (checked): no paper-type abstraction of exponential Fig. 2 is next-state exact under any surjective state-dependent action relabelling, if some oncologist's rate depends on type"
node_type: claim
status: verified
provenance: "research/proofs/C-33_paper_abstraction_not_exact/ (main.tex Status: checked, PROOF_AUDIT.md)"
tags: []
date: 2026-11-08
added: 2026-11-08T21:12:13Z
---

# BPMN+OPT's Fig. 2 abstraction (n_P1, n_P2, I) is not exact

**status:** `verified`

## Statement
On C-01's exponential Fig. 2 SMDP (A1, A2, A5, A6), if mu(o,1) != mu(o,2) for some oncologist o, no paper-type abstraction (a function of (n_P1, n_P2, Idle) from which the number waiting and |Idle| can be read; covers the paper's I subset of {1,2} and the count reading) is next-state exact, hence not SMDP-exact, for any abstract action set depending only on the abstract state and any state-dependent surjective action maps, with or without postpone, any beta >= 0, unbounded queues or cap K >= 2 (incl. K = 5). With the paper's (type, oncologist) labels the label (1,o1) already gives different next-state laws at two states with image (2,0,{o1}). The failure is on the path of an admissible policy from the empty start (c33:prop:onpath).

## Honest scope
Model-exactness only: no value loss is claimed (H-001, tested in C-22). Exponential model only (D-011), not simpn's uniform model. Says nothing when mu(o,1) = mu(o,2) for both o. Witnesses differ from the checklist's one-waiting candidate (two waiting P1 patients, c33:rem:witness). Fix R2-01 (require zeta measurable) not re-reviewed.

## Evidence chain
/proof-checker under D-012, 3 Codex calls at xhigh (appliedCaps: features.multi_agent forced false): round 1 WARN/WARN (2 MAJOR, 6 MINOR, no counterexample), all fixed; round 2 closed them, raw WARN for 1 new MINOR fixed with the reviewer's wording, not re-reviewed; gate PASS. Numeric instance: experiments/results/proofs/c33_paper_abstraction_not_exact.json.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

