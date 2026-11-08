---
type: claim
node_id: claim:level1_horizon_independent
name: "Level 1 exact abstractions are horizon- and discount-independent"
description: "R1-R4 (exponential Fig. 2) preserve optimal values and optimal policies for every horizon H and discount beta >= 0, incl. gamma=1, H=200 (C-02)"
node_type: claim
status: verified
provenance: "research/proofs/C-02_horizon_discount_independence/PROOF_AUDIT.md"
tags: ["C-02", "level1", "proof"]
date: 2026-11-07
added: 2026-11-07T07:03:46Z
---

# Level 1 exact abstractions are horizon- and discount-independent

**status:** `verified`

## Statement
Under C-01's A1-A7, for each psi_j (j=1..4, in particular phi=(n1,n2,b_o1,b_o2)), admissible ground policies and abstract (history-dependent, randomized) policies generate the same set of laws of the abstract trajectory. Hence for every measurable non-negative cost of that trajectory the optimal values coincide and the lift of an (epsilon-)optimal abstract policy is (epsilon-)optimal among all admissible ground policies. In particular this holds for clipped accrual flow time over [0,H) with discount rate beta >= 0, for every H in (0,inf] (H=200, beta=0 included), for simpn's horizon convention, and on the K-truncated model (324 states at K=5).

## Honest scope
R3b/phase-type not covered (C-04), although the original claim named it. Exponential durations only. Accrual form only, not lump-sum or per-patient average cycle time (C-30). Abstract policies may depend on abstract history and time. Sufficiency of (z,t)-Markov policies and existence of an optimal policy are not claimed. The projection is per fixed initial law. The simpn corollary assumes the net's timed events are arrivals and completions. A4 observability is pending C-03.

Update 2026-11-08: C-03 is done (claim:c03-r3-elapsed-time-exact). A4's residual-exclusion part is discharged under D-013 Interpretation I (confirmed by the user 2026-11-08); the full-history part stays open as C-31. C-04 (claim:c04-r3b-phase-type-exact) proves R3b exactness on the PH model only and gives no PH analogue of this claim. No contraction is used, so zero-length epochs (C-07) do not affect this Level 1 result. The audited main.tex (sha256 c750aac2) differs from the current one (ca35ff42) only in the header Status comment (PROOF_AUDIT.json).

## Evidence chain
PROOF_AUDIT.json verdict PASS. Round 1: 2 Codex passes, gpt-6-astra/xhigh, D-012, merged FAIL with 1 CRITICAL (wording) and 3 MAJOR, all fixed. Round 2: 1 call, all closed, no new issues; Phase 3.5 not blind. Counterexamples found only to side statements. Audited main.tex sha256 c750aac2.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

