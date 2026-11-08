---
type: claim
node_id: claim:c05-r2-fig1-identity-bound-actions
name: "R2 with identity-bound actions on simpn's Fig. 1 (model M1): counted joint-branch profiles with profile-and-pool labels"
description: ""
node_type: claim
status: unproven
provenance: "research/proofs/C-05_r2_identity_bound_actions/PROOF_AUDIT.md"
tags: []
date: 2026-11-08
added: 2026-11-08T09:22:40Z
---

# R2 with identity-bound actions on simpn's Fig. 1 (model M1): counted joint-branch profiles with profile-and-pool labels

**status:** `unproven`

## Statement
On M1 (simpn Fig. 1 @8776bf0 with exact time, no firing cap, time in state, inert pending assignments dropped), phi_1 = (t, counting measure of case profiles with joint parallel-branch state, pooled resources by pool name, labs by id) with labels (S,d), (Rt,v), (A,T,prof(c),[r]) ([r] = (Ch, rank in the idle-chair lane order) for chairs; isomorphisms preserve that order) preserves masks (Con) and Mom and is a complete invariant; under closure (F1) and kernel equivariance (F2) it is an SMDP homomorphism (thm:sym). The examination label must carry the drug-branch state (prop:neces).

## Honest scope
Conditional on F1, F2 (inspection only); simpn conforms to M1 only up to the idealizations; Markov property of M1 under policies not proved; per-place counting non-exactness not proved. Proof checked (gate PASS, round 3); the R3-01 fix (chair lane order, rank in labels) was made after the last Codex call and not re-reviewed. The theorem is checked as an implication; F1, F2 remain unproven assumptions (C-35).

## Evidence chain
lem:f1inv, prop:f1mask, thm:f1, prop:neces in main.tex; PROOF_AUDIT.json verdict PASS (round 3, thread 01a1bc4f), main.tex Status: checked.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

