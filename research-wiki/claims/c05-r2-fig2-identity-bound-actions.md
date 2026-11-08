---
type: claim
node_id: claim:c05-r2-fig2-identity-bound-actions
name: "R2 with identity-bound actions is an SMDP homomorphism on Fig. 2 (any non-atomic durations)"
description: ""
node_type: claim
status: verified
provenance: "research/proofs/C-05_r2_identity_bound_actions/PROOF_AUDIT.md"
tags: []
date: 2026-11-08
added: 2026-11-08T09:22:40Z
---

# R2 with identity-bound actions is an SMDP homomorphism on Fig. 2 (any non-atomic durations)

**status:** `verified`

## Statement
On C-03's elapsed-time Fig. 2 model (E1-E6, independent non-atomic durations), counting patients (psi_12: type-age atoms; phi: (n1,n2,b_o1,b_o2,eps) with b_o = served type and elapsed time unless exponential) with state-dependent labels ((k,alpha),o) and (k,o) satisfies C-03 Lemma lump (K1)-(K3): the joint law of (next abstract state, tau, R) depends only on (psi(x), g_x(a)), also conditionally on the history under every admissible policy. With F_{o1,k}=F_{o2,k} the oncologists can be pooled (busy measure, label (k,Onc)). Con for joint decisions aggregates to a transportation constraint.

## Honest scope
Fig. 2 only; one-step and policy-conditioned identity, not a re-run of C-02 on C-03's model; joint-decision step kernel not treated; Fig. 1 is claim c05-r2-fig1-identity-bound-actions.

## Evidence chain
thm:f2, prop:f2pool, prop:con2 in main.tex; round 2 (thread 01a1ba67) confirmed statement-conclusion match, all round-1 issues on these results closed; gate for the whole file PENDING only because of Fig. 1 items N1, N2.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

