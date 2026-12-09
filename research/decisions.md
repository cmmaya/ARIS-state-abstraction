# DECISIONS
<!-- Full rationale for each D-id in backlog.md "Decided". Append-only; a changed decision gets a new entry with "Supersedes: D-###".
Format:
### D-### · title
Date · Context · Decision · Alternatives · Consequences · Links -->

### D-001 · Build the research repo on ARIS with project state files
- Date: 2026-11-05
- Context: need memory across agent sessions and a reproducible writing pipeline.
- Decision: ARIS skills + research wiki; research/ state files; custom skills stage-summarizer, related-work-matrix, weekly-report; results→LaTeX macros; GitHub LaTeX CI.
- Alternatives: devcontainer and rliable now → parked (B-001, B-002).
- Consequences: sessions start from STATUS.md + query_pack.md; paper uses only \res… macros.
- Links: S1

### D-002 · Research direction: language-derived state abstraction levels for BPMN+OPT
- Date: 2026-11-06 (proposal 2026-10-24; validation before 2026-11-05)
- Context: BPMN+OPT compiles a process model into an SMDP but solves its Fig. 2 example with the hand-made abstraction (n_P1, n_P2, I) and states no guarantee. Li et al. 2006 give the ladder of exact abstraction types; Abel et al. 2016 give ε-relaxations with loss bounds. Both assume φ is given.
- Decision: derive φ from the model's annotations with syntactic rules and attach a guarantee per level: L1 φ_model (exact, fully syntactic, zero loss); L2 φ_model,ε (partly syntactic, user picks Δ, δ, K; computed bound); L3 φ_Q*,ε / φ_a* (proposed, then validated a posteriori); L4 φ_π* out of scope.
- Alternatives: hand-made abstractions (status quo); learned abstractions without guarantees.
- Consequences: rule catalog in research/abstraction_rules.md; four research phases in RESEARCH_BRIEF.md.
- Links: paper:dijkman2026_bpmnopt_conceptual_modeling, paper:li2006_towards_unified_theory, paper:abel2016_near_optimal_behavior; literature/notes_2026-11-05_state_abstraction_context.pdf

### D-003 · Level 1 exact rules R1–R4 + R3b on observable time
- Date: 2026-11-06
- Context: validation confirmed that L1 is zero-loss, horizon-independent (covers γ = 1, H = 200) and SMDP-exact (joint law of next abstract state, τ and reward preserved). It also found that BPMN+OPT (Def. 2) treats sampled, unrevealed event times as latent.
- Decision: keep R1 relevance slicing, R2 exchangeability, R3 memoryless durations and R4 reward as a rate. R3 acts on elapsed time. Add R3b: the phase-type phase index replaces elapsed time (R3 is the single-phase case).
- Alternatives: R3 on residual time (X-008).
- Consequences: with uniform durations the exact state is infinite, so it needs L2 discretization (rigorous route) or Markovian durations (safe route). Pending checks: chair release semantics for R2 (H-002) and the `measurements` attribute that R1 drops (confirm intent with the BPMN+OPT authors).
- Links: research/abstraction_rules.md; X-003, X-008
- Update 2026-11-07 (C-04): "the phase index replaces elapsed time" is not a map on the observable state. Proven form: on the phase-augmented PH model, delete the elapsed times of running clocks and keep their phases (exact relative to that model and the phase-informed information set). Phases are latent to history-only policies, which see C-03's elapsed-time SMDP with PH laws. R1–R4 (C-01, C-02) and R3 (C-03) proven as stated; latency of residuals rests on D-013 (confirmed 2026-11-08).

### D-004 · Level 2 follows the safe route (Markovian durations)
- Date: 2026-11-06
- Context: Abel 2016 Lemma 2 has an |S| factor. On Fig. 2 with Δ = 0.5 and K = 5, |S_A| = 18,468 and |S_A|·ε_T ≈ 923, which exceeds 1/(1−γ) for every γ, and finer bins make it worse. With exponential or phase-type durations the ground process is a finite CTMDP.
- Decision: annotate durations as exponential/PH, uniformize (Puterman Ch. 11, per-step discount Λ/(Λ+β)), and apply Li/Abel directly. Use Abel's bound only for R6/R7 merges and check that it is non-vacuous numerically. R5 (time bins) belongs only to the rigorous route.
- Alternatives: rigorous route with AIS (parked, B-003); Abel + time bins (discarded, X-004).
- Consequences: state cost on Fig. 2 (queue cap 5): exponential exact 324; moment-matched Erlang exact 503,424. PH fitting error must be measured in simpn. Phases are unobservable, so decide whether guarantees are claimed on the model only. Bounds are stated in continuous-time units.
- Links: paper:puterman1994_markov_decision_processes, paper:buchholz2017_bounded_aggregation_continuous, paper:subramanian2022_approximate_information_state
- Update 2026-11-07 (C-04): the 503,424 count is confirmed (cor:count; 9,065 decision states) with Erlang orders k = 1/CV² exactly. The PH model is a different model from simpn's uniform one (prop:uniform: P(o₁ idle, τ ≤ 2) = 0 vs 3.749e-4), and no fitting-error bound exists yet (H-005). "Model only vs belief over phases" is still C-26; C-04 gives the belief b_f(a) = αe^{Ta}/(αe^{Ta}1) as a function of elapsed time.

### D-005 · Level 3 as a secondary, propose-then-validate contribution
- Date: 2026-11-06
- Context: Q* abstractions need Q*, which no annotation provides. Lemma 1 (2ε/(1−γ)²) is confirmed, and both Lemma 1 and the Bertsekas aggregation bound diverge at γ = 1 (roughly N²ε̂ over N epochs).
- Decision: the proposer is static analysis (control-flow reachability downstream of the decision point plus the read/write sets of the reached elements). Validate with Monte Carlo Q̂ on states visited under FIFO, compute the spread ε̂ with a CI, and accept or add features back.
- Alternatives: LLM proposer (parked, B-004); AIS for L3 (discarded, X-009).
- Consequences: the guarantee is only estimated a posteriori. Implemented after Level 2 (phase 4).
- Links: paper:abel2016_near_optimal_behavior, paper:bertsekas2012_dynamic_programming_optimal; H-006, B-005

### D-006 · Narrow the novelty claim
- Date: 2026-11-06
- Context: the SMDP-to-MDP effective discount E[e^(−βτ)] is a known corollary (Schweitzer 1971; Puterman Ch. 11), and Abel et al. 2020 already extend abstractions to semi-Markov options. Discrete-step finite-horizon bounds already exist (quadratic in the horizon). Identity-bound actions are handled by SMDP homomorphisms (Ravindran & Barto 2003).
- Decision: claim (a) abstractions and bounds derived from annotations, and (b) the time-horizon setting with a random, policy-dependent number of epochs N_H, including zero-length epochs from same-time sequential decisions.
- Alternatives: claiming the finite-horizon bound (X-006) or continuous-time discounting (X-007) as contributions.
- Consequences: the related-work section must cite these as known. Only Abel 2016 was re-read; verify the theorem numbers of the other references before citing them. Ni et al. 2023 (JMLR 24) was checked through alphaxiv on 2026-11-06. Its Theorem 8 bounds the H-step policy-evaluation error of a learned abstraction by O(H²), which supports the citation.
- Links: paper:schweitzer1971_iterative_solution_functional, paper:abel2020_value_preserving_stateaction, paper:ni2023_learning_good_state, paper:ravindran2003_smdp_homomorphisms_algebraic

### D-007 · Evaluate on the undiscounted H = 200 objective
- Date: 2026-11-06
- Context: Li and Abel bounds are for discounted MDPs, while BPMN+OPT uses γ = 1 and H = 200 (cumulative flow time).
- Decision: treat discounted bounds as certificates for a discounted flow-time proxy. Every abstraction is also evaluated by simulation in simpn on the original undiscounted H = 200 objective, against FIFO/SPT baselines.
- Alternatives: report discounted values only.
- Consequences: Level 1 is unaffected because it is exact. Experiments report both the proxy bound and the simulated undiscounted objective.
- Links: paper:dijkman2026_bpmnopt_conceptual_modeling

### D-008 · RQ2's discretization axis depends on the Level 2 route
- Date: 2026-11-06
- Context: RQ2 asks how empirical loss compares with the theoretical bound as Δ and K vary. Time bins Δ (R5) exist only in the rigorous route (D-004). On that route the Abel bound is vacuous (X-004), so the bound there has to be the AIS time-horizon bound (B-003). The safe route has no Δ; its approximate merges are δ-close ptimes (R6) and the queue cap K (R7).
- Decision (user, 2026-11-06): RQ2 is defined per route.
  - Safe route (active, D-004): grid over (δ, K). Bound = Abel Lemma 2 on the uniformized model (C-08). The empirical-loss reference is the exact optimum of the uniformized ground model, which is finite and computable.
  - Rigorous route (only if B-003 is revived after the AIS audit, C-24/C-25): grid over (Δ, K). Bound = AIS time-horizon bound. The reference is not computable exactly for uniform durations; choose one then (finest feasible Δ, or simulation).
- Alternatives: a single Δ axis on every route (Δ is undefined on the safe route); a Δ axis used only to show Abel's vacuity (still possible as a side remark, not the RQ2 result).
- Consequences: C-21 now waits on C-07 (zero-length epochs), C-08 and C-09 (ε for R7) for the safe-route grid. The rigorous-route grid waits on the AIS audit. RESEARCH_BRIEF.md RQ2 updated.
- Links: D-004, X-004, B-003, H-003; research/checklist.md C-21

### D-009 · Fig. 1 chair semantics follow simpn (pooled chairs)
- Date: 2026-11-06
- Context: the paper's Fig. 1 binds a patient's chair from infusion to observation (guard `chair == patient.chair`). simpn bpmnopt @8776bf0 does not implement this guard. BPMNTask returns the chair to `idle_chair` at infusion end (`simpn/prototypes.py:412`). Observation has no `resource_constraint`, so it takes any idle chair, and `bind_chair` writes a `chair_id` that nothing reads. FIFO trace: 0/2,095 patients observed in their infusion chair, 0 waits, 0 chairs taken in between (C-15, X-010).
- Decision (user, 2026-11-06): Fig. 1 is modelled and evaluated with simpn's pooled-chair semantics as implemented. simpn is not patched.
- Alternatives:
  - paper guard + hold: the idle count is exact, but the simpn builder would need a change so the chair stays busy through observation;
  - paper guard + release: R2 needs reserved-chair counts. The builder supports the guard, but infusion assignment ignores reservations.
- Consequences:
  - R2 on Fig. 1 is a plain idle-chair count with zero loss, so no reserved-chair state is needed.
  - Results on Fig. 1 are for simpn's model, so the paper must state that this deviates from the paper's Fig. 1 guard.
  - Pooling and hold differ only if every chair is taken at the instant infusion ends. That never happened under FIFO, but it can under other policies or heavier load.
  - Reporting the deviation to the BPMN+OPT authors is optional and can go with the C-16 question.
- Links: H-002, X-010, D-003, D-007; research/abstraction_rules.md R2; research/checklist.md C-15, C-28

### D-010 · C-01 is stated on unbounded queues, with a corollary at K = 5
- Date: 2026-11-06
- Context: simpn's Fig. 2 has no queue cap (C-14). The state counts 324 / 144 / 18,468 / 503,424 all assume each queue is truncated at K = 5 (C-29).
- Decision (user, 2026-11-06): the Level 1 exactness theorem (C-01) is stated on the unbounded-queue model, which has a countable state space, as simpn implements it. The 324-state count, and 144 for the paper's (n_P1, n_P2, I), are a corollary for the model truncated at K = 5 per queue.
- Alternatives: state everything on the truncated model. That is simpler and finite, but it proves exactness for a model that blocks arrivals, which is not simpn's model.
- Consequences:
  - Truncation stays an R7 approximation (Level 2) and is not part of Level 1.
  - Value iteration and H-001 run on the truncated model, so they must report K.
  - The RQ1 state-count JSONs (C-20) record K.
- Links: C-01, C-20, C-29, R7, H-001, D-003

### D-011 · Level 1 proofs use generic exponential rates
- Date: 2026-11-06
- Context: the 324-state Level 1 model needs exponential durations, while simpn's Fig. 2 uses uniform ones.
- Decision (user, 2026-11-06): proofs use symbolic parameters: arrival rate λ > 0, P(P1) = p ∈ (0,1), and service rates μ(o, type) > 0 depending only on (oncologist, patient type). The numeric instance for experiments matches the uniform means:
  - φ₁ × P1 = 3, φ₁ × P2 = 4;
  - φ₂ × P1 = 5, φ₂ × P2 = 6;
  - arrivals mean 10, p = 0.5.
- Alternatives: prove only for the numeric instance. That is no simpler and less general.
- Consequences:
  - The theorem claims exactness, not minimality. For degenerate rates, e.g. μ(φ₁, ·) = μ(φ₂, ·), the oncologists become exchangeable and could be merged further; the proof names this case.
  - Experiments (H-001, C-20, C-22) use the numeric instance.
- Links: C-01, D-003, D-004, H-001; research/abstraction_rules.md "Model parameters"

### D-012 · Codex reviewer budget for the Plus plan
- Date: 2026-11-06
- Context: the first /proof-checker run on C-01 used `gpt-6-astra` at `ultra` effort. At `ultra`, Codex delegates on its own: the main reviewer spawned 3 sub-agents per round (stochastic, lumpability, rules/counts). The 7 Codex sessions used ~5.4M input tokens (~5.1M cached) and ~49k output, of which ~27k was reasoning. The Plus 5-hour window went from 33% to 97% in ~15 minutes and round 2 failed on the usage limit. Most of the cost came from each agent re-reading the 46 KB proof and linked files on every call.
- Decision (user, 2026-11-06):
  - Codex reviewer = `gpt-6-astra` at `xhigh`; `ultra`/`max` are not used.
  - Codex's own sub-agents are off. The "sub-agents" are separate fresh calls that Claude makes, so their number is fixed.
  - Read-only: sandbox `read-only`, shell tool off, all material pasted into the prompt.
  - /proof-checker round 1 = 2 focused calls (taxonomy Groups A+B; Groups C+D). Round 2 = 1 call covering the fix re-review and the check of FATAL/CRITICAL fixes.
  - Any further call (round 3, separate blind review, HTML render gate) needs the user's OK.
- Enforcement: `mcp-servers/codex-exec/server.py` in the ARIS repo lowers any effort above `CODEX_EXEC_MAX_EFFORT` (default `xhigh`) and forces `features.multi_agent=false` unless `CODEX_EXEC_MULTI_AGENT=on`. Each result reports `appliedCaps`. This is a local change to the ARIS clone: an ARIS update can overwrite it. The procedure is in CLAUDE.md (Rules).
- Alternatives: keep `ultra` (exceeds the Plus budget); `high` (cheaper, but below ARIS's `xhigh` floor for a review that gives a verdict); prompt-only "don't spawn" (can't be enforced).
- Consequences:
  - Review breadth comes from the 2 focused passes instead of 3 parallel `ultra` specialists. Single-pass `xhigh` may miss subtle gaps that `ultra` would catch; not measured.
  - Round 2's check of CRITICAL fixes is not blind; PROOF_AUDIT.md says so.
  - Other ARIS deep-audit skills (research-review, kill-argument, experiment-audit, paper-claim-audit, result-to-claim) also run at `xhigh` through the bridge cap.
- Amendment (user, 2026-11-08, S10):
  - Context: in C-03, C-04 and C-05, round 1 always found real problems (C-05: 2 FATAL), but round 2 also raised new issues every time, and their fixes went in without any reviewer seeing them (C-03: 1 MINOR; C-04: 2 MINOR; C-05: 1 MAJOR). Round 2's check of FATAL/CRITICAL fixes is not blind.
  - Blind round 3, only when round 1 found at least one FATAL: 1 fresh call with the full revised proof and the original FATAL/CRITICAL issues as the reviewer stated them, without the executor's fix notes or round-2 output; the reviewer judges whether each issue is resolved. No user OK needed. Record it as the blind Phase 3.5 in PROOF_AUDIT.md.
  - Diff-only call, when fixes land after the last Codex call: 1 fresh call whose prompt has, per fix, the issue as stated, the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No user OK needed; it closes the run's "not re-reviewed" list.
  - Same settings as above (gpt-6-astra, xhigh, read-only, shell off, Codex sub-agents off, material inline). Max 5 Codex calls per run (2 + 1 + 1 blind + 1 diff-only). New issues from either extra call are fixed and listed as not re-reviewed; any call beyond these needs the user's OK.
  - Not adopted now: a one-off `ultra` calibration of xhigh (sub-agents still off) on a checked proof, and a non-Codex reviewer family for pass B. Both stay optional and need the user's OK.
  - Consequences: proofs whose last fixes were never re-reviewed (C-03 N1; C-04 N1, N2; C-05 R3-01) can get a diff-only call; that is a separate run and needs to be requested.
- Amendment (user, 2026-11-19):
  - Reviewer effort lowered from `xhigh` to `medium` for every Codex call (proof-checker rounds, blind round 3, diff-only, and other ARIS audit skills). Model, sandbox, shell off, sub-agents off, inline material and the 5-call cap are unchanged.
  - This deliberately goes below ARIS's `xhigh` floor for verdict-giving reviews; CLAUDE.md overrides the skill default. The bridge cap (`CODEX_EXEC_MAX_EFFORT`) is a ceiling, so `medium` passes through unchanged.
  - Consequences: cheaper reviews, but a medium-effort review may miss gaps that xhigh would catch (not measured). Proofs checked before this date were reviewed at xhigh; later audit files record `medium`. B-006's calibration question now also covers medium vs xhigh.
- Links: C-01; research/proofs/C-01_level1_exactness/PROOF_CHECK_STATE.json

### D-013 · Reading of "operationally known" (BPMN+OPT, paragraph after Def. 2)
- Date: 2026-11-07
- Context: C-03 needs residual times to be latent. BPMN+OPT says so in the paragraph right after Def. 2 (p. 8), not in Def. 2 itself, and only for events whose times are not "operationally known"; the phrase is undefined. The paper's Fig. 3 example conditions on a calendar entry ("next arrival scheduled for t + 10") without saying whether the policy sees it.
- Decision (executor, unattended scheduled run c03-proof-run; confirmed by the user 2026-11-08): an event time is operationally known at t iff it is determined by events that have already occurred and by deterministic annotations (e.g. an appointment time set by a scheduling decision). On Fig. 2 (assignment decisions only, exponential arrivals, uniform examinations) no future arrival or completion time is known.
- Alternatives: treat simulator-sampled times as known (Fig. 3 reading). Then residuals are observable, the problem is the paper's full-calendar SMDP, and X-008 must be revisited.
- Confirmation (user, 2026-11-08, S6): reading A kept. Reason: a policy meant to run in the real process may use only what that process knows when it decides; nobody knows when the next patient arrives or exactly when an exam ends, the simulator knows it only because it draws these times in advance. The full-calendar reading lets the policy see the future; it is admissible only as a perfect-information benchmark (an upper bound on any policy), not as the decision problem. Times that are truly known (appointments set by a decision, fixed-length tasks, announced arrivals) count as known under this reading. The paper's latency paragraph supports it; its Fig. 3 example is written from the full execution state and does not say the policy sees the entry. X-008 stays discarded. No question to the BPMN+OPT authors was opened.
- Consequences:
  - C-03's latency result (Prop. latent) and C-01 A4's residual-exclusion part rest on this reading.
  - On Fig. 1, appointment times set by y_t(c) are operationally known and belong in the observable state.
- Links: C-03, C-01 (A4), X-008, research/proofs/C-03_r3_elapsed_time/main.tex (Interpretation I)

### D-014 · Two papers: this one is the BPM contribution on the safe route; the AIS route is a separate foundations paper
- Date: 2026-11-07
- Supersedes: D-006 part (b) (random time horizon N_H as a novelty claim of this paper). D-006 part (a) stands.
- Context: novelty check 2026-11-07 (/novelty-check, 1 Codex call, gpt-6-astra xhigh, D-012 settings, appliedCaps "features.multi_agent forced false"; trace .aris/traces/novelty-check/2026-11-07_run01/). Verdicts:
  - Rigorous route (binned elapsed times, uniform durations, AIS-type loss bound over a fixed time horizon H): 6/10, PROCEED. No published paper found with this result. Delta: a computable flow-time loss bound for policies on binned observable elapsed times, with explicit binning and queue-overflow error terms, under non-exponential durations.
  - Safe route plus a finite-time-horizon bound: 4/10, PROCEED WITH CAUTION. The general bound is a standard finite-horizon perturbation argument (corollary-level). It carries only as an explicit certificate built from the annotations, with a truncation term and a non-vacuous number at H = 200.
  - On the safe route as planned (D-004, D-007), Level 2 bounds certify a discounted proxy, so N_H does not appear in them. At Level 1, random N_H is already covered by C-02 at zero loss.
  - The AIS extension is not developed and needs its own theory work, so it is a separate paper whatever the audit finds.
- Decision (user, 2026-11-07):
  - This paper = BPM contribution: rules R1–R7, R3b derive φ and its guarantee from BPMN+OPT annotations (Level 1 exact, Level 2 on the safe route, Level 3 estimated a posteriori). Novelty claim = D-006 (a) only. Random N_H appears only as what C-02 proves for Level 1 (zero loss for any H, β ≥ 0, incl. zero-length epochs), not as a new bound.
  - The rigorous route (AIS over a continuous-time horizon) is a separate foundations paper. B-003 stays parked as that paper's starting point; its audit (C-24, C-25) now scopes the separate paper instead of deciding whether it joins this one.
- Alternatives: keep (b) in this paper by adding a safe-route finite-time-horizon bound (corollary-level, 4/10); keep the AIS audit's "corollary → joins this paper" branch (not realistic: the AIS extension needs new development either way).
- Consequences:
  - H-004's "joins this paper" branch is closed; H-004 stays open as a technical question for the separate paper.
  - Findings for the separate paper (reviewer's assessment, not yet proven): G2 (random N_H) is likely manageable on Fig. 2 (bounded same-time bursts, Poisson arrivals, positive minimum service time give policy-uniform bounds on N_H; a stopped Bellman argument with remaining time H − t in the state). G4 splits: value span is ≤ C_K·h with a queue cap, but the Lipschitz constant in elapsed time is the hard part. Under U(ℓ,b), the TV distance between residual laws at ages a < a′ is (a′ − a)/(b − a), near 1 in the last bin for any bin width; the W₁ distance is (a′ − a)/2, so the bound should use Wasserstein/coupling. Truncating unbounded queues needs an overflow term.
  - A safe-route finite-time-horizon bound stays optional for this paper, framed as an annotation-derived certificate, not new theory.
  - Must-cite neighbors (both papers): Braitling et al. VMCAI 2015 (most important missing reference), Wei 4OR 2017, Buchholz et al. C&OR 2011 and 2017, Rigter et al. AAAI 2022, Mamer OR 1986, Huang & Guo EJOR 2011. Concurrent work for the separate paper: Li et al. arXiv 2605.19140 (discounted AIS for SMDP options).
  - RESEARCH_BRIEF.md, B-003, H-004, gap G2 and checklist C-24/C-25 are updated to match.
- Links: D-006, D-004, D-007, B-003, H-004, C-02, C-24, C-25, gap G2, paper:subramanian2022_approximate_information_state

### D-015 · Evaluation objective: clipped accrual over [0, 200)
- Date: 2026-11-08
- Refines: D-007 (which fixed "undiscounted H = 200 flow time in simpn" without saying how the horizon is cut or which flow-time form is reported).
- Context: C-30 listed three candidates. (a) Clipped accrual $J_a=\mathbb E\int_0^{200} n(u)\,du$. (b) simpn's convention (`_advance_to_decision_epoch_with_cost`, simpn bpmnopt @8776bf0): each inter-event interval is paid in full and the episode stops at the first event after H, so the cost is $\mathbb E\int_0^{T^\ast_{200}} n\,du$. (c) The per-patient average cycle time that simpn's `fig2_results.md` and the paper's Table 1 report. C-02 proves policy preservation for (a) (c02:cor:flow) and (b) (c02:cor:simpn, which also assumes the only timed events are arrivals and service completions), not for (c): by C-01 rem:lump the total cycle time of finished cases equals (a) minus the ages present at H, ages are deleted at Level 1, and (c) divides by a random count; whether (c) is a functional of the abstract trajectory is not checked (C-02 Remarks).
- Decision (user, 2026-11-08, S11):
  - The objective stated in the paper and used for H-001 and C-21 on Fig. 2 is (a).
  - It is computed from ordinary simpn runs, without changing simpn, by clipping the last interval: $\int_0^{200} n\,du=\int_0^{T^\ast_{200}} n\,du-n_{\text{last}}(T^\ast_{200}-200)$, where $n_{\text{last}}$ is the count during the interval that crosses 200 (constant between events).
  - (b) appears only as simpn's implementation detail; it may be reported alongside (a) as a check that the horizon convention does not change the conclusion.
  - (c) is reported only for the Table 1 reproduction in C-22, labelled as the paper's metric and not covered by C-02.
  - Fig. 1 is not decided here: simpn's Fig. 1 reward counts tokens (C-05 c05:rem:tokens), so the Fig. 1 objective is part of C-34.
- Why (a) over (b): (a) is the objective as written (fixed window [0, 200), standard finite-horizon form); it is C-02's main corollary, while (b) needs c02:cor:simpn and its extra timed-events assumption; (b) is an event-driven implementation choice, not a modelling one (inferred: simpn documents no reason).
- Alternatives: (b) as the reported objective (zero code, but a random end time to explain and one more assumption); (c) (comparable with Table 1, but no guarantee).
- Consequences:
  - simpn's learners (Q-learning, EVI in C-22) are trained on (b); scoring them on (a) is valid but they were tuned for a target that differs in the last interval. State this in the paper.
  - Optimal policies for (a) and (b) can differ near t = 200; solve and score with the same one. Value iteration after uniformization gives a stationary policy, while the finite-horizon optimum may depend on H − t (C-02 remark; C-06).
  - Every results JSON for Fig. 2 records which objective each number is ((a), (b) or (c)); experiments/results/README.md says so.
  - Evaluation in simpn still relies on simpn matching C-01's model (C-32, and C-30's timed-events check).
- Amendment 2026-11-10 (C-41; agent correction, objective unchanged): simpn's reward is not $\int_0^{T^\ast_{200}} n\,du$ of the real count. When a completion leaves a patient waiting, `step` charges the next interval at the count taken before the same-time drain, which still includes the finished patient (`done` flow); about 2.6–2.8% of simpn's cost under FIFO / SPT / Random (experiments/results/c41_reward_wrapper_fig2.json). So (a) is no longer computed by clipping simpn's cost: experiments/simpn_wrapper.py integrates the case count after all same-time firings along the path (`clipped` = (a), `to_stop` = (b)), checked against the per-case identity $\sum_c|[s_c,f_c)\cap[0,200]|$ (max gap $3\cdot10^{-14}$ over 6,000 episodes) and a hand-traced episode. simpn is still not changed. c02:cor:simpn covers (b) as the path integral (`to_stop`), not simpn's raw cost, and simpn's learners (Q-learning, EVI) are trained on the raw cost, a further reason to state the training target in C-22.
- Links: C-30, D-007, C-02 (c02:cor:flow, c02:cor:simpn), C-01 (c01:rem:lump), H-001, C-21, C-22, C-34, C-41

### D-016 · Fig. 2 without a postpone action; sequential same-time decisions
- Date: 2026-11-09
- Context: C-36. C-01 A5 (and C-02, C-03 E4, C-05, C-33) allow an optional postpone action $\bot$ (change nothing, wait for the next event). It decides the reachable counts at K = 5: with $\bot$ 324 configurations / 175 decision states, without $\bot$ 291 / 142 (C-01 c01:rem "Reachable states at K=5"; 324 / 175 are also the Cartesian counts). C-01 "Open risks" also asked whether same-time decisions are batched.
- Findings (read 2026-11-09):
  - simpn bpmnopt @8776bf0: `bpmnopt_builder.get_all_feasible_actions` (l. 434–439) returns only schedule, route and assign actions; `apply_action` raises on any other type; `smdp_env._advance_to_decision_epoch_with_cost` (l. 136–173) stops at every state with a feasible action, so the policy must act; `smdp_env.step` (l. 96–122) applies one action, fires same-time bindings, and returns reward 0 with `same_time=True` if another action is feasible. Compiled `fig2_smdp.json`: 4 actions, all (type, oncologist). So: no $\bot$, one assignment per epoch.
  - BPMN+OPT (Dijkman et al.): sequential is explicit. p. 10: "primitive sequential decision semantics: each primitive action assigns one value to one decision-variable instance, after which decision moments are re-evaluated"; p. 12: same-time assignments "are made one by one"; native batching is out of scope (end of Sect. 4.1). On $\bot$ the paper is ambiguous: A(s) formally admits $(\iota,v)$ for every $v\in\mathrm{Dom}(\iota)=\{0,1\}$, but its example lists only value-1 actions as admissible; a value-0 action would leave the decision moment true and be followed by another decision at the same time, so it is not a postpone (as C-05 already reads it).
- Decision (user, 2026-11-09, S13): the Fig. 2 model has no $\bot$, as in simpn. Same-time decisions are sequential (C-01 Def. c01:def:step unchanged). The paper reports 291 reachable configurations / 142 decision states at K = 5; 324 / 175 are quoted only as Cartesian counts.
- Why: no simpn change; matches the paper's own examples; results stay comparable with Table 1 (C-22). Every proof holds with or without $\bot$, so nothing is re-proved.
- Alternatives: keep $\bot$ (175 decision states; a larger policy class that may keep the fast oncologist free for a likely P1, but needs a simpn change and leaves the paper's model).
- Consequences:
  - Optimality claims on Fig. 2 are over non-idling policies (optimal relative to this model, K-09). Say so in the paper's model section.
  - The paper states A5 as "sequential decisions, immediate epochs, no postpone". C-33 quotes its "without $\bot$" branch (c33:thm:main proof, onpath example with $\pi^\circ$).
  - C-20's RQ1 JSON reports 291 / 142 as the reachable counts (the numbers are already in experiments/results/proofs/c01_level1_exactness.json; cite it, no second macro).
- Links: C-36, C-01 (A5, c01:def:step), C-02 (A5), C-05, C-33, C-20, C-22, D-010

### D-017 · Scope of the phase-type (safe-route) guarantee
- Date: 2026-11-09
- Context: C-26. C-04 (checked) proves R3b exact on the phase-augmented PH model with respect to phase-informed information (c04:thm:r3b; 503,424 / 9,065 states at K = 5). Phases are not observable: under D-013 only history-only policies are implementable, their phase belief is $b_f(a)=\alpha_f e^{T_f a}/(\alpha_f e^{T_f a}\mathbf 1)$, a deterministic function of elapsed time (c04:prop:belief), and the process they face is C-03's elapsed-time SMDP with PH laws (c04:prop:obs). For Erlang of order ≥ 2 the phase is never determined at positive elapsed time. Separately, the PH model is not simpn's uniform model (c04:prop:uniform) and no fitting-error bound exists (H-005). Phases are a device of the PH representation (c04:rem:scope iii): neither simpn nor a real process exposes them; only a purpose-built PH simulator could.
- Options weighed: (A) model only; (B) belief over phases (POMDP); (C) model-level theorem plus a history-only remark, exponential as the main case.
- Decision (user, 2026-11-09, S13): (C).
  - The C-04 theorem is stated as proved: zero loss on the PH model, its fixed representation, for phase-informed policies. Nothing is re-proved.
  - The paper adds a remark: history-only policies face C-03's elapsed-time SMDP with PH laws; by class inclusion (c04:rem:scope ii) the phase-informed optimum is at least as good as the best history-only value, so it is an optimistic reference. Candidate a-posteriori use (agent's inference, not yet written as a proof → C-40): for an implementable π evaluated on the PH model, $V^*_{\text{hist}}-V^\pi\le V^*_{\text{phase}}-V^\pi$.
  - Exponential Fig. 2 (D-011 instance, all $m_f=1$, 324 / 175 Cartesian, 291 / 142 reachable by D-016) is the main safe-route case: phases are constant, both information sets coincide, and R6/R7 bounds (C-08, H-003) carry no caveat. The PH model is the extension for non-exponential durations, with its two caveats stated.
  - No belief-over-phases treatment in this paper.
- Why not (B): the belief state carries continuous elapsed times, so the model is not a finite CTMDP (C-06 cannot uniformize it); making it finite needs elapsed-time bins (R5, vacuous with Abel, X-004) or AIS, which is the rigorous route (B-003), a separate paper by D-014.
- Why not (A) alone: correct but misleading; a phase-reading optimal policy cannot be run, and readers would take the guarantee as one for a deployable policy (project constraint: every abstraction states its guarantee).
- Consequences:
  - C-06 and C-08 build the uniformized model first for exponential durations, then for PH.
  - H-005's test must compare implementable policies: a policy that reads phases cannot run in simpn's uniform model, so the PH-side policy must be phase-free or belief-based.
  - R3b's catalog entry names the policy class (phase-informed) in its Guarantee field (already there) and points to D-017.
  - Writing: the safe-route section states the policy class next to every PH guarantee.
- Links: C-26, C-04 (c04:thm:r3b, c04:prop:belief, c04:prop:obs, c04:prop:uniform, c04:rem:scope), D-004, D-011, D-013, D-014, D-016, X-004, B-003, H-003, H-005, C-06, C-08, C-40

### D-018 · Policy information on Fig. 2: object valuation plus own assignment times
- Date: 2026-11-09
- Context: C-31. C-01 A4 (c01:as:obs) and C-03 (c03:as:obs) assume the policy observes the whole event history. The residual-exclusion part is the paper's statement (paragraph after Def. 2) read through D-013; the whole-history part is not in the paper and was our assumption (c03:rem:a4). C-03 c03:cor:info: the conditional exactness statements hold for any σ-field F contained in the observed history that makes the abstract state and abstract action measurable.
- Findings (2026-11-09):
  - BPMN+OPT Def. 1 (p. 6–7): resource loc ∈ {idle} ∪ ({executing} × T × C), case loc ∈ ({waiting} × (T ∪ E ∪ G)) ∪ ({executing} × (T ∪ E) × R); Fig. 2 patient attributes (id, type, loc, start, complete). Def. 2: execution state Σ_t = (O_t, Q_t); Q_t available only for operationally known events. So O_t gives per-type queue counts and the type each oncologist serves, but no task-start time.
  - simpn bpmnopt @8776bf0: policies are called as `policy_fn(state, actions, env)` with the whole env (`smdp_env.run_with_policy`); `state` at level 1 is (type counts, idle ids), the paper's s̃ (does not determine φ); `env` exposes the marking, whose busy-token times are completion times (residuals). simpn enforces no information set.
- Decision (user, 2026-11-09, S13): option (1). On Fig. 2 the policy information is F = σ(O_t at the decision, times of the policy's own past assignments). A short lemma (research/proofs/C-31_policy_information/) shows: F ⊆ the observed history; F determines φ = (n₁, n₂, b_{o1}, b_{o2}) and the abstract action on the exponential model (C-01), and C-03's ψ_R3 state (elapsed service time = now − assignment time) on the uniform model; hence c03:cor:info gives exactness for F-based policies, and the optimal abstract policy is F-based (C-02 carries over). Fig. 1 keeps A4 as an explicit assumption (reported conditionally; C-34, C-35, C-38).
- Why: removes the only part of A4 not grounded in the paper; no theorem changes; the experiment wrapper gets a precise rule.
- Alternatives: (2) keep A4 as an explicit assumption in the paper (no work, a visible weak spot).
- Consequences:
  - Existing proofs unchanged; their "Scope and open items" cite the C-31 lemma (wording only, no re-check, as in C-37).
  - Paper: A4 reads "the policy sees O_t and its own decision times".
  - Experiments: the wrapper computes φ from O_t (case/resource loc and type), records assignment times itself, and never reads token times.
- Links: C-31, C-01 (c01:as:obs), C-02, C-03 (c03:as:obs, c03:cor:info, c03:rem:a4), D-013, C-38
- Amendment 2026-11-09 (C-31 /proof-checker round 1, M1): the information is made precise as r_n = (current time T_n, object valuation O_t at the decision, action log of the policy's own past actions with their times). The current time was implicit and is needed (same O_t and log, different T_n give different elapsed service times). On the uniform model the abstraction is C-05's φ (= R1, R2, R3 on exponential clocks, R4 on C-03's model), not C-03's ψ_R3. Past object valuations are not part of the information (a larger record is allowed by c31:rem:mono). Optimality (c31:cor:opt, all-exponential, J_{H,β}) needs only (T_n, O_n). Identifiers are assumed to be integer labels in arrival order (c31:as:rep, as in simpn). Proof: research/proofs/C-31_policy_information/ (checked).

### D-019 · Focus: generalized rules on BPMN+OPT objects
- Date: 2026-11-24
- Context: G1-01–G1-07 (2026-11-19/20) proved Level 1 exactness of R1–R4 (and R3b on the phase model) for the class 𝔐_F2 of single-stage assignment models, all checked. Between 2026-11-21 and 2026-11-23, docs/outputs/generalized_rules_formulation.tex restated the rules for any BPMN+OPT model: an observable state y_t (times of past events replace the event calendar, D-013); four kinds of attribute (Id, Ptr, Time, Val); readers = the annotations, with f_{ρ,a} the grouping of an attribute's values a reader cannot tell apart and f_a their join; two operations (coarsen to f_a, quotient Id types into counts, with pointers handled by how they are read). experiments/fig2_generalized_rules/ showed that a program applying this procedure to Fig. 2's annotations derives φ = (n₁, n₂, b_o₁, b_o₂) and the known counts (experiments/results/g_rules_fig2.json).
- Decision (user, 2026-11-24): the working objective is this formulation: make its definitions precise, test it mechanically on models, and prove it sound, first on 𝔐_F2 through the checked G1 results (GR-07), then on a scope still being evaluated (C-44, GR-08). The Fig. 2 and 𝔐_F2 Level 1 results are the proved base and the formulation's instances, not targets. Level 2, Level 3, the rigorous route and the Level 1 track's remaining experiments are parked (B-009, B-010).
- Why: the formulation is what makes the contribution (deriving φ and its guarantee from annotations, D-002) general and mechanical, and it reuses every checked proof.
- Alternatives: continue the G1 plan (G1-08 counts and Monte Carlo test, G1-09 general walkthrough), then Level 2 (archived plan).
- Consequences:
  - research/checklist.md replaced by GR-## items; old checklists frozen in research/archive/ (IDs stay valid); C-16, C-27, C-42, C-44 moved to the new checklist.
  - G1-08 parked (B-010); G1-09 superseded by the formulation doc (X-012).
  - Proof items use folders research/proofs/GR-##_<slug>/ with label prefix grNN:.
  - RESEARCH_BRIEF.md and CLAUDE.md describe the new focus; D-002–D-018 stay in force (semantics, information, objective).
- Links: D-002, D-003, D-013, D-018, C-44, C-27, H-007, GR-07, GR-08, G1-01–G1-07

### D-020 · Proof route: model-free, observers vs writers, own kernel identity
- Date: 2026-11-24
- Context: D-019 planned soundness via 𝔐_F2 (GR-07) and then a class fixed by C-44 (GR-08: Fig. 2-like, A, A+). Discussion on the formulation doc: Def. 3 ("same output") works for readers that return a value but is too strict for readers that update the state (count := count + 1 would never be dropped, yet the experiment drops it); quotienting relabels actions, so it is a homomorphism, not Li's φ_model; Li's theorems are for finite MDPs. The G1 proofs already use their own exactness notion (kernel identity from K1–K3, g102:lem:lump / g103:lem:lumpY) and a model-free composition lemma (g105:lem:compK); only G1-01 (y_t gives an SMDP) depends on the class.
- Decision (user, 2026-11-24): prove the formulation without a model class.
  1. Readers are observers (cond, Mom, Con, auth, ptime, iat, Obj: same output on equivalent values) or writers (beh, gen, post-action map, time flow: same group after the update). Def. 3 gets the writer condition (GR-14); the procedure does not change.
  2. Exactness is our own definition, the kernel identity; Li 2006, Ravindran & Barto 2003 and Givan et al. are cited only as "the SMDP analogue of", never as lemmas (C-42).
  3. Quotient = SMDP homomorphism through the identifier-swap symmetry (GR-17).
  4. The class is replaced by assumptions on the annotations (GR-15); 𝔐_F2 becomes a corollary.
  - ~~Pending~~ **Agreed 2026-12-06 (GR-13):** the user accepted the kernel-identity part (point 2) as stated, after the explanation of the identity, K1–K3 and policy preservation as its consequence. All four points are now agreed; GR-15–GR-17 may start.
- Why: keeps the mechanism self-contained (no adapted theorems); reuses the model-free parts of the G1 proofs; avoids enumerating model classes (gateways and loops become readers and writers, not cases).
- Alternatives: GR-07 bridge on 𝔐_F2 then GR-08 on a C-44 class (D-019 plan); cite an SMDP adaptation of Li's model irrelevance.
- Consequences:
  - New items GR-13 (gate), GR-14 (Def. 3 for writers), GR-15 (semantics lemma), GR-16 (exactness theorem), GR-17 (quotient lemma). GR-15–GR-17 wait for GR-13.
  - GR-07 becomes an optional sanity check; GR-08 replaced as a route by GR-15–GR-17.
  - C-44 becomes "which models meet GR-15's assumptions"; still to confirm with Arik.
- Note 2026-12-03 (formulation doc §4): the observable SMDP is stated in elapsed times; Remark `rem:samemodel` (since 2026-12-04 its own section, §5 "The observable SMDP", `sec:obssmdp`) records (i) same model (only the information changes: A unchanged, P/Rew/Θ averaged over hidden residuals), (ii) Q_t-policies are not admissible (D-013), (iii) J*_Q ≤ J*_y = J*_hist. Point (iii) added as GR-18, a corollary of GR-15 plus the standard Markov-policy result; neither (i) nor (iii) needs a model class, consistent with point 4 above. GR-15 gets a hidden condition in (A1): what fixed a duration's law at its start must stay readable in y_t. Correction recorded: "y_t is not worse than using Q_t" is false; Q_t-policies are clairvoyant and give a lower cost bound.
- Links: D-019, D-013, D-018, C-42, C-44, GR-03, GR-04, GR-05, GR-07, GR-08, GR-13–GR-19, G1-01, G1-03, G1-05, C-05

### D-021 · Def. 3 as minimum information
- Date: 2026-11-24
- Context: Def. 3 of the formulation doc called a grouping that every writer keeps grouped "stable"; the user asked "stable with respect to what?" and proposed reading the definition as the minimum information the annotations need.
- Decision (user, 2026-11-24): frame Def. 3 as minimizing information. Observers decide what the abstract state must show now (f̂), writers what it must keep to show it after every update (condition (ii)). The kept grouping f, the coarsest grouping finer than f̂ that meets (ii) for every writer, is *the minimum information the annotations need*; the abstract state f(y_t) carries exactly that. The word "stable" is no longer used in the doc.
- Scope of "minimum": minimum among groupings that meet Def. 3's conditions (per-attribute or per-attribute-set reading of the annotations). It is not a claim that f is the coarsest exact abstraction of the model: that is GR-09, and Reads(M) is sufficient, not necessary (g102:prop:incomplete).
- Why: one principle explains observers, writers and the procedure ("keep a distinction only if an annotation needs it"); reads better than "stable"; matches the paper narrative.
- Alternatives: keep "stable under every writer" (fixpoint language).
- Consequences: doc §6 (Def. 3 closing sentence and the paragraph after it, per-attribute-set paragraph) reworded; the paper's claim must keep the scope above.
- Links: D-019, D-020, GR-09, GR-14, GR-16
