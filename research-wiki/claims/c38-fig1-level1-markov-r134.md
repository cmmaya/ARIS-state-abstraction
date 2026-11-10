---
type: claim
node_id: claim:c38-fig1-level1-markov-r134
name: "C-38: M1's elapsed-time configuration is Markov; R1, R3, R4 exact on Fig. 1 (simpn model M1)"
description: "Markov property of simpn's Fig. 1 (M1, formal event system) under admissible policies; R1/R3/R4 exact for both rewards; R2 conditional on C-05's identity"
node_type: claim
status: sound-modulo-imports
provenance: "research/proofs/C-38_fig1_level1_markov/PROOF_AUDIT.md"
tags: []
date: 2026-11-09
added: 2026-11-09T04:45:29Z
---

# C-38: M1's elapsed-time configuration is Markov; R1, R3, R4 exact on Fig. 1 (simpn model M1)

**status:** `sound-modulo-imports`

## Statement
On M1 (simpn bpmnopt @8776bf0 Fig. 1 as a formal event system: exact time, no firing cap, inert pending assignments dropped, idealized single uniform stream), under every admissible policy the conditional law of the evolution to the next decision given the observed history is the one-step kernel P_M1(.|x,a) (thm:ground); deleting measurements, chair_id, the appointment attribute after the scheduling wait, the arrival elapsed time and start is exact for (next abstract state, holding time, token reward, case-count reward), every beta >= 0 (thm:r134); with C-05's kernel identity on this M1 at beta = 0 assumed (G4), phi_1 is exact conditionally on the history (cor:r2).

## Honest scope
simpn's model only, not the paper's Fig. 1 (C-34); simpn conformance and C-05's F1, F2 open (C-35); R2 part is conditional on G4 (imported, unproved); uniform elapsed times kept, no finite state count; appointments are not events in simpn (rem:appt).

## Evidence chain
PROOF_AUDIT.json verdict PASS (5 Codex calls xhigh; blind round 3 resolved the round-1 FATAL and 5 CRITICAL; one final MINOR clause not re-reviewed)

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

