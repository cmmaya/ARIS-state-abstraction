---
type: claim
node_id: claim:abel_lemma2_vacuous_time_bins
name: "Abel 2016 Lemma 2 is vacuous on BPMN+OPT Fig. 2 with time binning"
description: "Delta=0.5, K=5: |S_A|=18,468, R5 eps_T >= 0.488 (not Delta/10), |S_A|*eps_T >= 9,007; transition term >= 1/(1-gamma) for gamma >= 5.6e-5; finer bins worse (eps_T -> 1/2)"
node_type: claim
status: verified
provenance: ""
tags: []
date: 2026-11-10
added: 2026-11-10T18:20:40Z
---

# Abel 2016 Lemma 2 is vacuous on BPMN+OPT Fig. 2 with time binning

**status:** `verified`

## Statement
loss <= 2 eps_R/(1-gamma)^2 + 2 gamma |S_A| eps_T/(1-gamma)^3. On Fig. 2 with R5 elapsed-time bins of width Delta (K = 5): |S_A| = 36(1+4/D+5/D)(1+6/D+7/D) (18,468 at D = 0.5) and sup eps_T >= (5/D)(1-e^{-D/10}) (0.488 at D = 0.5, -> 1/2 as D -> 0; D <= 1, 6/D integer). So |S_A| eps_T >= 9,007 at D = 0.5, the transition term is >= 1/(1-gamma) (the value range) for every gamma >= 5.6e-5, and it grows like 1/D^2 as D shrinks. Corrected 2026-11-10 (C-43): the earlier eps_T <= Delta/10 bounds only the race probability e^{-r/10}, not the abstract next-state kernel; the earlier '|S_A| eps_T ~ 923 > 1/(1-gamma) for every gamma' was literally true only for gamma < 0.99892.

## Honest scope
Applies to the |S_A|-scaled Abel bound with elapsed-time bins; the eps_T value is a lower bound from one explicit pair of states (exact sup not computed). Says nothing about AIS-style bounds or R6/R7 merges.

## Evidence chain
Lemma 2 re-read against Abel et al. 2016 (ICML). Counts: experiments/results/rq1_state_counts_fig2.json (scripts/count_states_fig2.py). eps_T: experiments/results/c23_level2_numbers_fig2.json (scripts/level2_numbers_fig2.py; closed forms + ground Monte Carlo, 2e5 runs per state); counterexample to Delta/10 from the C-20 Codex review 2026-11-10; research/checklist.md C-23, C-43.

## Connections
_Edges are recorded in `graph/edges.jsonl`; summarize here for human readers._

