# ABSTRACTION RULES
<!-- Catalog of syntactic abstraction rules over BPMN+OPT annotations. One block per rule in the template below.
Status labels: Validated | Corroborated | Corrected | Open | Check (meanings in RESEARCH_BRIEF.md source doc).
Route: safe = exponential/phase-type durations (Li/Abel after uniformization); rigorous = general durations (AIS, parked B-003).
Figures refer to Dijkman et al. (paper:dijkman2026_bpmnopt_conceptual_modeling): Fig. 1 = chemotherapy clinic, Fig. 2 = oncologist fragment.
Source: literature/notes_2026-11-05_state_abstraction_context.pdf. -->

> **2026-11-24 (D-019).** These rule blocks are the Fig. 2-era catalog. The current formulation restates R1–R4 as instances of two operations on BPMN+OPT objects (coarsen an attribute to f_a, quotient an Id type), chosen by attribute kind and by what the annotations read: docs/outputs/generalized_rules_formulation.tex, to-do in research/checklist.md (GR-##). Mapping: R1 = drop (read form "absent"); R2 = quotient + pointers read through the target; R3 = drop a Time attribute read by a memoryless law; R4 = drop `start` under an accrual Obj; R3b not yet placed (GR-04). R5–R7 (Level 2) are parked (B-009). Keep the blocks below as the record; add new rules in the formulation doc first.

## Template
```
### R<n>: <name>
- Level: 1 (exact) | 2 (approximate) | 3 (proposal)
- Route: safe | rigorous | both
- Status: <label>
- Syntactic precondition: <which annotations must hold>
- Abstraction φ: <what is dropped, counted, binned or merged>
- Parameters: none | Δ, δ, K
- ε_R: <formula from Obj, or 0>
- ε_T: <formula from the annotated distributions, or 0>
- Guarantee: zero loss | computed bound | estimated a posteriori
- Check on Fig. 2: <result>
- Check on Fig. 1: <result>
- Open questions: <...>
```

## Model parameters (simpn bpmnopt @8776bf0, er_paper/models/)
Fig. 2 (`fig2_problem.json`, `final_model_fig2.md`; C-14, checked 2026-11-06):
- Arrivals: exp with mean 10 (`expovariate(1/10)`), one Patient per arrival, type = `random.choice({P1, P2})`, so P(P1) = P(P2) = 0.5.
- Resources: φ₁ (`phi1`), φ₂ (`phi2`). Examination ptime: φ₁ × P1 = U(2,4), φ₁ × P2 = U(3,5), φ₂ × P1 = U(4,6), φ₂ × P2 = U(5,7). This confirms the inferred φ₂ values.
- Lifecycle: patient and oncologist are both busy during ptime, then the oncologist returns to `idle_oncologist`. Examination has no behavior.
- Decisions: sequential, one (patient, oncologist) pair per epoch. Mom = an unassigned waiting patient and an unassigned idle oncologist both exist. Con = at most one per patient and per oncologist. Same-time epochs return reward 0 (`smdp_env.step`, `same_time=True`), so zero-length epochs exist in the simulator (C-07).
- Postpone and batching (C-36, read 2026-11-09; D-016): no postpone action ⊥. `get_all_feasible_actions` returns only schedule/route/assign actions, `apply_action` raises on any other type, and `_advance_to_decision_epoch_with_cost` stops at every state with a feasible action, so the policy must assign (non-idling). Same-time decisions are sequential, not batched. BPMN+OPT agrees on sequential: "primitive sequential decision semantics" (p. 10), same-time assignments "are made one by one" (p. 12), native batching out of scope; on ⊥ it is ambiguous (A(s) admits value 0, but its example lists only value-1 actions, and value 0 leaves Mom true, so it is not a postpone). Reachable at K = 5 from empty: 291 configurations / 142 decision states (324 / 175 are Cartesian).
- No queue cap in the model. K = 5 in our state counts is our truncation (R7), not a model feature (C-29).
- Random draws and timed events (C-32, read @8776bf0 and checked 2026-11-10): every draw comes from Python's one global `random` stream: interarrival `expovariate` and then the type `choice` in the same arrival firing, the examination duration `uniform` when the task starts, simpn's tie-break `choice` among same-time bindings (`PRIORITY_QUEUE_BINDING`, which also consumes the stream on one-element lists) and the Random / ε-greedy policies. Each draw is taken fresh when needed and never reused, so the draws match C-03's independent innovations (c03:as:dur), with the stream treated as i.i.d. uniforms (stated idealization; also: `random()` = 0 gives a zero interarrival with probability 2⁻⁵³, and `_fire_pending` fires bindings within 10⁻⁹ of the decision time). Empirical check: 26 tests on 2 × 2,000 episodes (FIFO, Random), min p = 0.028, none below 1% (experiments/results/c32_draw_independence_fig2.json). Start: the arrival timer token is at time 0, so the first patient (random type) arrives at t = 0 in every episode, not after an Exp(10) time; this initial condition satisfies c03:as:init (a)–(b) (one waiting patient, both idle, arrival clock elapsed 0 with an Exp(10) residual independent of the type), so C-03 holds; results are on this start (default kept 2026-11-10). Only two timed tokens exist: the arrival timer and the Examination busy token (the `complete` end event is immediate; scheduling events exist only in Fig. 1).
- Routing and tie-breaking are not in the model; they live in the policies. FIFO picks the longest-waiting patient, ties broken by the lower resource id (`solvers.assign_fifo`). SPT picks the pair with the shortest expected ptime.
- Objective: minimize total cycle time over H = 200 with discount 1.0. The env pays `n_in_system × dt` per step. Horizon convention (`_advance_to_decision_epoch_with_cost`, read 2026-11-07): it pays each inter-event interval in full and stops at the first event after H, so the interval that crosses H is not clipped. C-02 covers this convention and the clipped one (→ C-30). Stale count (found 2026-11-10, C-41): `count_patients_in_system` counts the `done` flow, and when a completion leaves a patient waiting the decision comes before the `complete` end event fires, so `step` charges the first interval with the finished patient still counted (≈ 6% of non-immediate steps, ≈ 2.7–2.8% of simpn's cost under FIFO / Random; probe scripts/simpn_checks/c41_stale_count_probe_fig2.py). simpn's reward is therefore not ∫ n du of the real count on Fig. 2. Fixed in our evaluation (C-41, 2026-11-10): experiments/simpn_wrapper.py integrates the count after all same-time firings; overcharge 2.6–2.8% under FIFO / SPT / Random (experiments/results/c41_reward_wrapper_fig2.json).
- Env abstraction level 0 = (type counts, number of idle oncologists), recorded as the paper's s̃ (n_P1, n_P2, I). The paper's I is the set of idle oncologists, I ⊆ {1,2} (Sect. 4.2, p. 13; 144 states at K = 5), not their number (108); simpn implements the number: `_abstract_state_simple` returns `len(avail_lane)` at level 0 (read 2026-11-09), so simpn's level 0 has 108 states at K = 5, not the paper's 144 (C-20). Level 1 = type counts plus idle oncologist ids.
- simpn's own `code/output/fig2_results.md` (100 eval episodes, avg cycle time): FIFO 82.88, SPT 82.73, Random 94.55, Q-learning 85.47, VI 85.48. These differ from the paper's Table 1 values used as targets in C-22.

Fig. 1 (`fig1_problem.json`): interarrival exp(mean 6). 2 lab staff (senior U(2,8), junior U(10,20)), 2 oncologists U(5,15), 6 pharmacists U(20,40), 20 chairs. Standard infusion U(25,35), intensive U(70,110), observation U(30,40), uncontrolled. Scheduling offsets {0, 5, 10, 15, 20}. Chair semantics: see R2.

## Level 1: exact (φ_model)
Level-wide findings: zero loss. On finite discounted MDPs, φ_model preserves the optimal policy (Li et al. 2006, Thm 3) and tabular Q-learning convergence (Thm 4.1: every pair visited infinitely often, Robbins–Monro step sizes); Li's φ_model keeps the same action set and is MDP-only. On our SMDP, policy preservation is C-02's result; Q-learning convergence is not claimed (C-42). Abel et al. (2016) bounds are exactly 0 at ε = 0. Horizon-independent (exact bisimulation), so γ = 1, H = 200 is covered — Corroborated. SMDP exactness needs the joint law of (next abstract state, τ, reward) preserved; R1–R4 do this — Corroborated.

### R1: relevance slicing
- Level: 1 · Route: both · Status: Validated
- Syntactic precondition: attribute is read by no condition, ptime, Con, Mom or Obj, directly or through a behavior that writes something read.
- Abstraction φ: drop the attribute.
- Parameters: none · ε_R: 0 · ε_T: 0 · Guarantee: zero loss
- Check on Fig. 2: —
- Check on Fig. 1: `complications` is written but never read, so it is dropped. `measurements` is never read either (Check). On simpn's model M1 (no `complications`), C-38 (checked 2026-11-08, thm:r134) proves R1 exact for `measurements`, `chair_id`, the appointment attribute after the scheduling wait (while a case waits for the scheduling wait, its appointment is read and kept) and `complete` (never in the state), jointly with R3 and R4, conditionally on the history (thm:ground). `measurements` stays subject to C-16.
- Open questions: is ignoring `measurements` in routing intended, or is a constraint missing? Confirm with the BPMN+OPT authors. R1 doubles as a model-validation check.

### R2: exchangeability
- Level: 1 · Route: both · Status: Validated (chairs: pooled, D-009)
- Syntactic precondition: cases with identical relevant attributes; resources of the same type with identical cond and ptime. With parallel branches (Fig. 1's AND-join matches on case.id) the case's joint state over its branches counts as a relevant attribute: cases are counted by joint state, which is sufficient (C-05 thm:f1, under F1, F2); per-place counting is not claimed to fail. Actions naming objects are relabelled by a state-dependent map (C-05; wording from C-05's Corrections, applied 2026-11-08 by C-37).
- Abstraction φ: replace the objects by counts.
- Parameters: none · ε_R: 0 · ε_T: 0 · Guarantee: zero loss
- Check on Fig. 2: oncologists φ₁ and φ₂ differ in ptime, so they are not counted. The exact state needs each oncologist's status in {idle, P1, P2}: 324 states (queue cap 5). The paper's (n_P1, n_P2, I) has 144 states and is not exact even with exponential durations (Corrected; proved in C-33, checked 2026-11-08: if some oncologist's rate depends on type, no abstraction that keeps only the type counts and the idle set or count is even next-state exact, for any surjective action relabelling, with or without ⊥).
- Check on Fig. 1: the paper's guard `chair == patient.chair` is not implemented in simpn (bpmnopt @8776bf0). Infusion returns the chair to `idle_chair` on completion. Observation has no `resource_constraint`, so it takes any idle chair. `bind_chair` writes `chair_id`, which nothing reads. Trace: 2,095 patients over 30 FIFO episodes, none observed in their infusion chair (experiments/results/c15_chair_trace_fig1.json). So, by semantics:
  - simpn as implemented: chairs are pooled, and the idle-chair count is exact.
  - paper guard + release: R2 needs reserved-chair counts.
  - paper guard + hold: the idle count is exact, but simpn would need a builder change.
  (H-002 refuted as stated.) **Chosen: simpn pooled (D-009).** The 20 chairs become an idle-chair count with zero loss. Results are on simpn's model, not on the paper's guard.
- Open questions: none for Fig. 1 chairs. Optionally report the missing guard to the BPMN+OPT authors with C-16.

### R3: memoryless durations
- Level: 1 · Route: safe · Status: Corrected
- Syntactic precondition: event/duration annotated as exponential.
- Abstraction φ: drop the elapsed time of the exponential event. It must act on elapsed time (observable), not residual time, because sampled but unrevealed event times are latent in BPMN+OPT (paragraph after Def. 2, p. 8; reading of "operationally known" = D-013).
- Parameters: none · ε_R: 0 · ε_T: 0 · Guarantee: zero loss (C-03, checked 2026-11-07; holds even when the other durations are non-exponential)
- Check on Fig. 2: exp(10) arrival timing dropped; exact also on simpn's uniform-service model (C-03 Thm r3; simpn's draws and t = 0 start conform, C-32 checked 2026-11-10). Dropping a U(2,4) elapsed time is not exact (P(τ ≤ 1) = 0 vs 0.0238), and dropping a residual is not exact (X-008).
- Check on Fig. 1: arrival timing dropped; exact on simpn's model M1 with uniform tasks, immediate firings and appointment offsets (C-38 thm:r134, checked 2026-11-08; idealized draws, C-35). simpn's fig1_problem.json uses interarrival exp(mean 6), not exp(10). Check against the paper's Fig. 1 (C-34).
- Open questions: none. R3 is the single-phase case of R3b.

### R3b: phase-type durations
- Level: 1 · Route: safe · Status: Corrected (C-04, checked 2026-11-07)
- Syntactic precondition: duration annotated as phase-type with a fixed representation (α, T) (e.g. Erlang-k, CV = 1/√k), absorption certain from every phase.
- Abstraction φ: on the phase-augmented PH model (state carries the current phase of every running clock), delete the elapsed times of running clocks and keep their phases. Not "replace elapsed time with the phase index": the phase is not a function of elapsed time and history (Erlang-2 belief at elapsed a > 0: (1/(1+νa), νa/(1+νa))).
- Parameters: none (phase count k is a modeling choice) · ε_R: 0 · ε_T: 0 on the model · Guarantee: zero loss on the PH model, relative to its representation and to phase-informed information (C-04 thm:r3b; with R1, R2, R4 the state is (n₁, n₂, b̂_{o1}, b̂_{o2}, j_A))
- Check on Fig. 2: moment-matched Erlang (k, ν) = (27, 9), (48, 12), (75, 15), (108, 18) matches mean and variance exactly (k = 1/CV²) and gives 503,424 Cartesian states, 9,065 decision states (queue cap 5). Not a guarantee for simpn's uniform model: one-step laws differ (P(o₁ idle, τ ≤ 2) = 0 vs 3.749·10⁻⁴ at one waiting P1, both idle, assign to o₁; C-04 prop:uniform).
- Check on Fig. 1: not done.
- Open questions: fewer phases shrink the state but add fitting error (measure in simpn; no bound yet). Phases are latent for history-only policies; their belief is b_f(a) = αe^{Ta}/(αe^{Ta}1), a function of elapsed time, so the observed process is C-03's elapsed-time SMDP with PH laws (C-04 prop:obs). Scope decided by D-017 (C-26): the guarantee is claimed on the PH model for phase-informed policies, with a remark that implementable (history-only) policies face the elapsed-time SMDP and that the phase-informed optimum is an optimistic reference for them (a-posteriori gap: C-40); exponential durations are the main safe-route case. The state count depends on the chosen representation.

### R4: reward as a rate
- Level: 1 · Route: both · Status: Validated
- Syntactic precondition: Obj is cumulative flow time, accrued within each epoch (each case pays its time in system inside the epoch, simpn's n × dt). Not exact per epoch for a lump-sum cycle time booked at completion (C-01 rem:lump; wording from C-01's Corrections, applied 2026-11-08 by C-37).
- Abstraction φ: rewrite Obj as −∫ n(u) du, so c.start need not be stored.
- Parameters: none · ε_R: 0 · ε_T: 0 · Guarantee: zero loss
- Check on Fig. 2 / Fig. 1: applies to both (flow-time objective). On Fig. 1 (C-38 lem:r4, thm:r134) the rate form holds for the case-count flow time; simpn's Fig. 1 reward counts tokens (2 per case in the parallel section) and charges the first interval at the pre-action count, so it is not a path integral of a count, but it reads no start either, and deleting start is exact for it too (C-30 for which reward Fig. 1 uses).
- Open questions: none.

## Level 2: approximate (φ_model,ε)
Merge condition (Abel et al. 2016): |R(s₁,a) − R(s₂,a)| ≤ ε_R and |Σ_{g′∈G(s̃′)} [T(s₁,a,g′) − T(s₂,a,g′)]| ≤ ε_T.
Bound (Abel 2016, Lemma 2, rewards in [0,1]; Validated): V^{π*_G}_G(s) − V^{π_GA}_G(s) ≤ (2ε + 2γε(|S_G|−1))/(1−γ)³. Split through the proof's intermediate step: loss ≤ 2ε_R/(1−γ)² + 2γ|S_A|ε_T/(1−γ)³.
Vacuity (Corrected; ε_T corrected 2026-11-10, C-43): finite |S_A| is not enough. On Fig. 2 with Δ = 0.5, K = 5: |S_A| = 36 × 19 × 27 = 18,468 and R5's ε_T ≥ 0.488 (not Δ/10, see R5), so |S_A|·ε_T ≥ 9,007 and Lemma 2's transition term 2γ|S_A|ε_T/(1−γ)³ is ≥ 1/(1−γ), the whole value range, for every γ ≥ 5.6·10⁻⁵. Finer bins make it worse: ε_T does not shrink (it tends to 1/2 as Δ → 0) while |S_A| ∝ 1/Δ². Cause: the proof bounds the sum of per-cluster errors by |S_A| × max error. The earlier wording "|S_A|·ε_T ≈ 923 > 1/(1−γ) for every γ" used ε_T = Δ/10 and is literally true only for γ < 0.99892. Numbers: experiments/results/c23_level2_numbers_fig2.json.

### R5: time discretization
- Level: 2 · Route: rigorous only · Status: Validated (rule); guarantee Corrected (vacuous via Abel)
- Syntactic precondition: non-memoryless durations or appointment slots.
- Abstraction φ: bin elapsed times and appointment slots with width Δ.
- Parameters: Δ · ε_R: 0 on Fig. 2 · ε_T: ≥ (5/Δ)(1 − e^{−Δ/10}) on Fig. 2 (0.488 at Δ = 0.5, → 1/2 as Δ → 0; valid for Δ ≤ 1 with 6/Δ an integer; C-43), so no bound that shrinks with Δ. Δ/10 bounds only the race probability P(finish before the next arrival | residual r) = e^{−r/10}, not the abstract next-state kernel, which also records elapsed-time bins.
- Guarantee: computed bound, but vacuous under Abel Lemma 2. Needs an AIS-style bound (B-003).
- Check on Fig. 2: race probability only: Δ = 0.5, r = 1.0 vs 1.4 gives 0.905 vs 0.869, a gap of 0.035 (≤ Δ/10). Kernel (C-43; closed forms, checked by a ground-model Monte Carlo): (A) o1 serving P1 at elapsed 1.0 vs 1.4, o2 idle, two P1 waiting, assign P1 to o2: P(next state = one P1 waiting, o1 idle, o2's elapsed in [0.5, 1)) = 0 vs 0.185; (B) o2 serving P1 at elapsed 5.0 vs just below 5.5, o1 idle, two P1 waiting, assign P1 to o1: P(one P1 waiting, o1's elapsed in [0, 0.5), o2 idle) = 0.488 vs 0.975. Shifting e within a bin shifts the residual law, and the residual becomes the next state's elapsed time of the other oncologist, so the bin it lands in changes; near the end of the support the residual law is also compressed (pair B). Numbers: experiments/results/c23_level2_numbers_fig2.json.
- Check on Fig. 1: not done.
- Open questions: rigorous route only (AIS audit G2, G4).

### R6: near-identical resources or case types
- Level: 2 · Route: both · Status: Validated
- Syntactic precondition: objects whose ptime distributions are within δ (total variation or Wasserstein).
- Abstraction φ: merge them.
- Parameters: δ · ε_R: from Obj · ε_T: from the ptime distance · Guarantee: computed bound
- Check on Fig. 2: P1 vs P2 on φ₁, U(2,4) vs U(3,5): d_TV = 0.5 (Validated), so they are kept separate, as the paper does.
- Check on Fig. 1: not done.
- Open questions: compute the Abel bound on the uniformized safe-route model and check non-vacuity.

### R7: queue truncation
- Level: 2 · Route: both · Status: Validated
- Syntactic precondition: unbounded queue counts.
- Abstraction φ: cap queue counts at K.
- Parameters: K · ε_R, ε_T: from the arrival/service annotations (to derive) · Guarantee: computed bound
- Check on Fig. 2: K = 5 used in all state counts.
- Check on Fig. 1: not done.
- Open questions: compute the Abel bound on the uniformized safe-route model and check non-vacuity. K also keeps the flow-time reward bounded (needed for AIS G4).

## Level 3: value-based (φ_Q*,ε, φ_a*): propose, then validate
Merge condition |Q*(s₁,a) − Q*(s₂,a)| ≤ ε ∀a. Cannot be certified from syntax, because no annotation provides Q* (Validated). Bounds: loss ≤ 2ε̂/(1−γ)² (Abel 2016, Lemma 1; Validated) and ‖J* − J̃‖∞ ≤ ε̂/(1−α) (Bertsekas 2012). Both diverge at γ = 1: N decision epochs give roughly N²ε̂ growth (Corroborated). AIS does not help here, because AIS bounds model-based abstractions.
1. Propose φ by static analysis: control-flow reachability downstream of the decision point plus read/write sets of the reached elements (R1 applied locally). LLM proposer optional (B-004).
2. Validate: sample merged ground states visited under a baseline (FIFO), estimate Q̂ per action by Monte Carlo, compute the spread ε̂ with a CI.
3. Decide: accept if ε̂ is small; else add the ignored feature back and repeat.
- Fig. 1 example: at the infusion gateway, downstream elements read chairs, infusion and the chair guard, so the grouping ignores pharmacy load. Accept if busy pharmacists 2 vs 4 (of 6) give Q̂ within 1 (H-006).
- Open: upstream activity can matter indirectly. A stronger result would show that local reachability implies small ε, e.g. when downstream resources are never saturated (B-005).
