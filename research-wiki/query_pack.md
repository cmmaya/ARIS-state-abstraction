# Research Wiki Query Pack

_Auto-generated. Do not edit._

## Project Direction
**Problem**

BPMN+OPT (paper:dijkman2026_bpmnopt_conceptual_modeling) adds an optimization layer to BPMN: case/resource attributes, stochastic durations, decision moments, decision variables, constraints and objectives. Its execution semantics is an SMDP whose state holds every object with its attributes and the event calendar Q_t. The paper solves its Fig. 2 fragment (P1/P2 patients, exp(10) arrivals, two oncologists) with the hand-made abstraction (n_P1, n_P2, I) and never states what it preserves; it is in fact not exact (C-33).

Li, Walsh & Littman (2006) and Abel et al. (2016) say what an exact or ε-approximate abstraction is, but assume φ is given. Our contribution is the derivation: checks on the model's annotations decide which state information can be dropped, with a stated guarantee.

**Constraints**

- **Compute**: tabular methods and small fragments; simulation via simpn (github.com/bpogroup/simpn, branch bpmnopt @8776bf0). A laptop is enough.
- **Timeline / venue**: not yet stated (C-27; BPM 2027 recommended, to settle with the supervisor).
- Rules act on observable (elapsed) time only. Residual event times are latent (D-013).
- Every abstraction carries a stated guarantee.

**Direction**

**Current focus (D-019): one formulation of the rules for any BPMN+OPT model** (docs/outputs/generalized_rules_formulation.tex):
- Observable state y_t: objects with attributes, plus `loc_since` per object and a source type A_E (last arrival, count). Times of past events replace the event calendar, whose residual times are latent (D-013).
- Each attribute has a kind (Id, Ptr, Time, Val), which picks the operation. Each annotation is a reader; f_{ρ,a} groups the values of a that ρ cannot tell apart, and f_a joins them over readers (or f_O over whole attribute sets).
- Two operations: coarsen a to f_a (one group = drop; Time attributes only if groups evolve on their own), and quotient an Id type into counts, with pointers dropped, replaced by the target's kept values, or kept as an equality pattern; actions are relabelled.
- The old rules are instances: R1 drop unread attributes, R2 quotient identities, R3 drop memoryless clocks, R4 drop `start` under an accrual objective. R3b (phase augmentation) is not yet placed (GR-04).

Open work, in order: make the definitions precise (GR-01–GR-06); prove the procedure sound on the checked class 𝔐_F2 (GR-07, via G1-05), then on a wider scope still being evaluated (GR-08, C-44); test it on Fig. 1 (GR-12). Scope is provisional.

**Background**

- **Field**: RL / MDP theory applied to business process management (BPM).
- **Sub-area**: state abstraction for SMDPs; model-derived abstractions.
- **Key papers**: Dijkman et al. (BPMN+OPT); Li et al. 2006; Abel et al. 2016; Ravindran & Barto 2003 (definition only); Subramanian et al. 2022 (AIS); Puterman 1994 Ch. 11; Buchholz et al. 2017; Braitling et al. 2015; Rigter et al. 2022.
- **What was already done (checked proofs)**: Level 1 on Fig. 2 (C-01–C-05, C-31, C-33): φ = (n₁, n₂, b_o₁, b_o₂) is exact, 324 states at queue cap K = 5 (291 reachable, 142 decision) vs 144 for the paper's state; policies carry over for every horizon and discount (C-02). Level 1 on class 𝔐_F2 of single-stage assignment models (G1-01–G1-07): R1–R4 exact and composable, policy preservation and information, and keeping the served class is necessary when durations depend on it.
- **What didn't work**: Abel Lemma 2 with time binning (R5) on Fig. 2 is vacuous (|S_A|·ε_T ≥ 9,007 at Δ = 0.5; finer bins worse; C-43, X-004).

**Non-goals**

- Level 4 (φ_π*) as a target; FIFO/SPT are baselines only.
- Claiming SMDP discounting or discrete-step finite-horizon bounds as novel (X-006, X-007).
- An LLM proposer as a core method (B-004).
- For now (parked, B-009/B-010): Level 2 ε-bounds, Level 3, the AIS route (separate paper, D-014), Table 1 reproduction.

**Domain Knowledge**

- R1 doubles as a model-validation check: Fig. 1's `measurements` is never read (C-16).
- Mom, Con and Obj are code in simpn, so the experiment writes them as expressions by hand (GR-11). R4 needs Obj in accrual form ∫ n(u) du.
- PH phases are latent to the policy; R3b's zero loss holds on the phase model for phase-informed policies (D-017).

**Existing Results**

- Generalized procedure on Fig. 2 by program (GR-10, experiments/results/g_rules_fig2.json): from the annotations alone it derives φ; 16 attributes, 8 readers: 9 dropped, 2 quotiented, 1 pointer replaced, 3 kept. With uniform durations it keeps one clock per busy oncologist. Three negative tests pass. This shows derivability, not exactness (exactness: GR-07).
- State counts, Fig. 2, K = 5: start without clocks 8,307 (7,387 reachable); φ 324 (291); paper's s̃ 144 (111) (experiments/results/rq1_state_counts_fig2.json).
## Open Gaps
# Gap Map

_Field gaps with stable IDs._

- **G1** (open): Process-model SMDPs (BPMN+OPT) are solved with hand-made state abstractions whose guarantees are never stated. Li 2006 / Abel 2016 assume phi is given; nobody derives phi and its guarantee from model annotations. Targeted by idea:language_derived_abstraction_levels.
- **G2** (open): State-abstraction bounds for an SMDP over a time horizon with a random, policy-dependent number of decision epochs N_H (incl. zero-length epochs). Discrete-step finite-horizon bounds exist (AIS; quadratic in horizon) but not this setting. Gated by the AIS audit (backlog B-003). Since D-014 (2026-11-07) targeted by a separate foundations paper, not by idea:language_derived_abstraction_levels (which covers N_H only at Level 1, zero loss, C-02). Novelty check 2026-11-07: no published match; G2 likely manageable, the elapsed-time Lipschitz constant (G4) is the hard part.
- **G3** (open): Approximate-abstraction loss bounds that stay non-vacuous under time discretization. Abel 2016 Lemma 2 scales with |S_A| and is vacuous on BPMN+OPT Fig. 2; AIS-style distribution distances may remove the factor.

## Key Papers (23 total)
- [paper:abel2016_near_optimal_behavior] Near Optimal Behavior via Approximate State Abstraction: Relaxes exact abstraction types (model, Q*, a*, Boltzmann) to epsilon-approximate versions and bounds the value loss of the lifted abstract policy (Le
- [paper:abel2020_value_preserving_stateaction] Value Preserving State-Action Abstractions: Identifies state-abstraction plus option pairings that keep near-optimal policies representable, extending approximate abstractions to semi-Markov opt
- [paper:bertsekas2012_dynamic_programming_optimal] Dynamic Programming and Optimal Control, Vol. II: Approximate Dynamic Programming: Reference text; its aggregation chapter bounds the error of aggregated DP by the within-aggregate value spread, ||J*-J~|| <= eps/(1-alpha).
- [paper:braitling2015_abstractionbased_computation_reward] Abstraction-Based Computation of Reward Measures for Markov Automata: First abstraction-refinement framework for Markov reward automata: a two-player stochastic reward game gives safe upper and lower bounds on optimal ti
- [paper:buchholz2011_numerical_analysis_continuous] Numerical analysis of continuous time Markov decision processes over finite horizons: Uniformization-based computation of finite-horizon CTMDP policies with a computed error bound and adaptive step length (numerical error, not aggregati
- [paper:buchholz2017_bounded_aggregation_continuous] Bounded Aggregation for Continuous Time Markov Decision Processes: Partitions the state space of a CTMDP (discounted or average reward) into blocks, models the sojourn time in each block with a phase-type distribution
- [paper:buchholz2017_optimal_decisions_continuous] Optimal decisions for continuous time Markov decision processes over finite planning horizons: Computes epsilon-optimal time-dependent pol
## Recent Relationships (41 total)
  claim:c04-r3b-phase-type-exact --depends_on--> claim:c03-r3-elapsed-time-exact
...(truncated)
