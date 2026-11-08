---
type: claim
node_id: claim:c04-r3b-phase-type-exact
name: "R3b on the PH model: the phase index makes Fig. 2 Markov and deleting elapsed times given phases is SMDP-exact"
description: "C-04: exact on the phase-augmented PH model (fixed representation, phase-informed information); 503,424 states at K=5 for moment-matched Erlang; not a guarantee for simpn's uniform model"
node_type: claim
status: verified
provenance: "research/proofs/C-04_r3b_phase_type/PROOF_AUDIT.md"
tags: []
date: 2026-11-07
added: 2026-11-07T21:11:49Z
---

# R3b on the PH model: the phase index makes Fig. 2 Markov and deleting elapsed times given phases is SMDP-exact

**status:** `verified`

## Statement
On Fig. 2 with phase-type durations (fixed representations, absorption certain from every phase) and independent phase-path innovations (policy draws included, P5(a)), the configuration augmented with current phases is a Markov state under every phase-informed policy (prop:markov). Deleting running-clock elapsed times while keeping phases (R3b), and then R1, R2, R4 (state (n1,n2,b_o1,b_o2,j_A), b_o in {idle} or (type, phase)), preserves the joint law of (next abstract state, holding time, reward) for every action (thm:r3b). Moment-matched Erlang orders 27, 48, 75, 108 give 503,424 Cartesian states and 9,065 decision states at K=5 (cor:count). Under history-only policies the phase belief is b_f(a) = alpha e^{Ta}/(alpha e^{Ta} 1) and the observed process is C-03's elapsed-time SMDP with PH laws (prop:belief, prop:obs).

## Honest scope
Zero loss is relative to the phase-augmented PH reference model, its representation and the phase-informed information set. Not a guarantee for simpn's uniform model: one-step laws differ (prop:uniform: 0 vs 3.749e-4); no fitting-error bound. Phases are latent for history-only policies (Erlang order >= 2 at positive elapsed time); 'replace elapsed time with the phase index' is not a map on the observable state. Does not decide C-26; no PH analogue of C-02 (finite horizon), no uniformization (C-06), no truncation-loss claim (R7), no minimality.

## Evidence chain
PROOF_AUDIT.json verdict PASS (gate); round 1 FAIL 3 CRITICAL/2 MAJOR/5 MINOR, no counterexample to thm:r3b; round 2 closed all; N1/N2 MINOR wording fixed, not re-reviewed; 3 Codex calls gpt-6-astra xhigh (D-012)

Added 2026-11-08: audited main.tex sha256 96e238f1...2794ea (= current file); appliedCaps "features.multi_agent forced false"; Phase 3.5 ran inside the round-2 call, not blind (D-012). The moment-matched Erlang (k, nu) = (27, 9), (48, 12), (75, 15), (108, 18) match the uniforms' mean and variance exactly (k = 1/CV^2). Prop:uniform's case: one waiting P1, both oncologists idle, assign to o1; P(o1 idle, tau <= 2) = 0 under U(2,4) vs 3.749e-4 under Erlang-27. The R3b entry in research/abstraction_rules.md was corrected to match (Status: Corrected, C-04).

Added 2026-11-08: D-013 confirmed by the user, so on Fig. 2 only history-only policies are implementable (phases and residuals latent); the phase-informed class is the reference class in which the PH model is Markov. thm:r3b's truth does not depend on D-013, only its use. rem:scope wording updated accordingly (no math change, not re-reviewed); current main.tex sha256 7c798bae...de0e differs from the audited 96e238f1...94ea only there. Inputs for C-26: belief b_f(a) is a function of elapsed time, so a deployable PH policy needs elapsed times again.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

