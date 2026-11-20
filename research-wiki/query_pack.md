# Research Wiki Query Pack

_Auto-generated. Do not edit._

## Project Direction
**Problem**

BPMN+OPT (paper:dijkman2026_bpmnopt_conceptual_modeling) adds an optimization layer to BPMN: case/resource attributes, stochastic durations, decision moments, decision variables, constraints and objectives. Its execution semantics is an SMDP whose state holds queues, resources, case attributes and the event calendar Q_t. The paper solves its Figure 2 fragment (P1/P2 patients, ~exp(10) arrivals, two oncologists with uniform durations) with the hand-made abstraction (n_P1, n_P2, I), where I is the set of idle oncologists, and never states what that abstraction preserves.

We derive abstractions from the model's annotations and attach a guarantee to each. Li, Walsh & Littman (2006) give the ladder of exact abstraction types, and Abel, Hershkowitz & Littman (2016) give ε-relaxations with loss bounds. Both assume someone supplies the abstraction φ. Our contribution is the derivation: syntactic rules over BPMN+OPT annotations that decide the level of an abstraction and, where possible, compute its ε from the model.

**Constraints**

- **Compute**: tabular methods on small fragments; simulation via simpn (github.com/bpogroup/simpn, branch bpmnopt). Budget not yet stated.
- **Timeline / venue**: not yet stated.
- Rules must act on observable (elapsed) time. Residual event times are latent (BPMN+OPT, paragraph after Def. 2; D-013: only times fixed by past events or decisions are known).

**Background**

- **Field**: RL / MDP theory applied to business process management (BPM).
- **Sub-area**: state abstraction for SMDPs; model-derived abstractions.
- **Key papers**: Dijkman et al. (BPMN+OPT); Li et al. 2006; Abel et al. 2016; Subramanian et al. 2022 (AIS); Puterman 1994 Ch. 11 (uniformization); Ravindran & Barto 2003; Buchholz et al. 2017 (CTMDP aggregation with phase-type sojourns); Braitling et al. 2015 (abstraction of Markov automata, time-bounded rewards); Wei 2017, Buchholz et al. 2011/2017 C&OR (finite-horizon CTMDPs); Rigter et al. 2022 (queue state abstraction).
- **What was already done**: the proposal (2026-10-24) and a validation pass. Abel 2016, Li et al. 2006 and Ravindran & Barto 2003 were re-read against the source; verify theorem numbers of the other references before citing them.
- **What didn't work**: Abel Lemma 2 with time binning (R5) on Figure 2. With Δ = 0.5 and K = 5, |S_A| = 18,468 and R5's ε_T ≥ 0.488, so |S_A|·ε_T ≥ 9,007 and the bound's transition term is at least the value range 1/(1−γ) for every γ ≥ 5.6·10⁻⁵. Finer bins make it worse: ε_T does not shrink with Δ (it tends to 1/2) while |S_A| grows like 1/Δ² (C-43).

**Non-goals**

- Level 4 (φ_π*) as a target.
- Claiming the continuous-time discounting or discrete-step finite-horizon bounds as novel; both already exist.
- An LLM proposer as a core method (optional, non-reproducible experiment only).

**Domain Knowledge**

- R1 doubles as a model-validation check: `measurements` is never read, so either routing ignores clinical state on purpose or a constraint is missing.
- PH phases are latent to the policy. R3b's zero loss holds on the PH model only; an implementable policy sees elapsed times and a phase belief b_f(a) (C-04; C-26 open). Exponential durations have no caveat.
- The SMDP-to-MDP effective discount E[e^(−βτ)] is a known corollary (Schweitzer 1971; Puterman Ch. 11), not a contribution.
## Open Gaps
# Gap Map

_Field gaps with stable IDs._

- **G1** (open): Process-model SMDPs (BPMN+OPT) are solved with hand-made state abstractions whose guarantees are never stated. Li 2006 / Abel 2016 assume phi is given; nobody derives phi and its guarantee from model annotations. Targeted by idea:language_derived_abstraction_levels.
- **G2** (open): State-abstraction bounds for an SMDP over a time horizon with a random, policy-dependent number of decision epochs N_H (incl. zero-length epochs). Discrete-step finite-horizon bounds exist (AIS; quadratic in horizon) but not this setting. Gated by the AIS audit (backlog B-003). Since D-014 (2026-11-07) targeted by a separate foundations paper, not by idea:language_derived_abstraction_levels (which covers N_H only at Level 1, zero loss, C-02). Novelty check 2026-11-07: no published match; G2 likely manageable, the elapsed-time Lipschitz constant (G4) is the hard part.
- **G3** (open): Approximate-abstraction loss bounds that stay non-vacuous under time discretization. Abel 2016 Lemma 2 scales with |S_A| and is vacuous on BPMN+OPT Fig. 2; AIS-style distribution distances may remove the factor.

## Key Papers (22 total)
- [paper:abel2016_near_optimal_behavior] Near Optimal Behavior via Approximate State Abstraction: Relaxes exact abstraction types (model, Q*, a*, Boltzmann) to epsilon-approximate versions and bounds the value loss of the lifted abstract policy (Le
- [paper:abel2020_value_preserving_stateaction] Value Preserving State-Action Abstractions: Identifies state-abstraction plus option pairings that keep near-optimal policies representable, extending approximate abstractions to semi-Markov opt
- [paper:bertsekas2012_dynamic_programming_optimal] Dynamic Programming and Optimal Control, Vol. II: Approximate Dynamic Programming: Reference text; its aggregation chapter bounds the error of aggregated DP by the within-aggregate value spread, ||J*-J~|| <= eps/(1-alpha).
- [paper:braitling2015_abstractionbased_computation_reward] Abstraction-Based Computation of Reward Measures for Markov Automata: First abstraction-refinement framework for Markov reward automata: a two-player stochastic reward game gives safe upper and lower bounds on optimal ti
- [paper:buchholz2011_numerical_analysis_continuous] Numerical analysis of continuous time Markov decision processes over finite horizons: Uniformization-based computation of finite-horizon CTMDP policies with a computed error bound and adaptive step length (numerical error, not aggregati
- [paper:buchholz2017_bounded_aggregation_continuous] Bounded Aggregation for Continuous Time Markov Decision Processes: Partitions the state space of a CTMDP (discounted or average reward) into blocks, models the sojourn time in each block with a phase-type distribution
- [paper:buchholz2017_optimal_decisions_continuous] Optimal decisions for continuous time Markov decision processes over finite planning horizons: Computes epsilon-optimal time-dependent pol
## Recent Relationships (41 total)
  claim:c04-r3b-phase-type-exact --depends_on--> claim:c03-r3-elapsed-time-exact
  claim:c04-r3b-phase-type-exact --depends_on--> claim:c01-level1-smdp-exactness
  paper:huang2011_finite_horizon_semimarkov --extends--> paper:mamer1986_successive_approximations_finite
  paper:buchholz2017_optimal_decisions_continuous --extends--> paper:buchholz2011_numerical_analysis_continuous
  claim:c01-level1-smdp-exactness --uses--> paper:dijkman2026_bpmnopt_conceptual_modeling
  claim:c01-level1-smdp-exactness --uses--> paper:li2006_towards_unified_theory
  claim:c01-level1-smdp-exactness --addresses_gap--> gap:G1
  claim:c01-level1-smdp-exactness --depends_on--> claim:c03-r3-elapsed-time-exact
  claim:c03-r3-elapsed-time-exact --uses--> paper:dijkman2026_bpmnopt_conceptual_modeling
  claim:c03-r3-elapsed-time-exact --uses--> paper:li2006_towards_unified_theory
  claim:c03-r3-elapsed-time-exact --ad
