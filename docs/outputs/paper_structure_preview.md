# Paper structure: first preview (2026-11-20)

Draft outline for the Level 1 paper. It is not a plan of record; the section list will change after the meeting with Arik (C-27, C-44 scope).

## 1. What changes in the narrative from the Fig. 2 walkthrough

| Fig. 2 walkthrough | General paper |
|---|---|
| The object of study is Fig. 2. | The object is a **class** 𝔐_F2 of single-stage assignment models. Fig. 2 is the **running example** and a **corollary**. |
| The rules are steps we applied to one model. | The rules are **checks on annotations** that work for any model in the class. These checks are the method. |
| "The derived state is (n₁, n₂, b_o₁, b_o₂)". | "For every M that passes the checks, φ = R4∘R3∘R2∘R1 is exact; on Fig. 2 it gives (n₁, n₂, b_o₁, b_o₂)". |
| The paper's state (n_P1, n_P2, I) is not exact. | **When** the idle-set state fails: whenever some resource's duration depends on the case class (G1-07). Fig. 2 is one witness. |
| Assumptions are spread through a table. | Assumptions get **their own section**, stated on the BPMN+OPT annotations, each with the reason it is needed. |
| Proof ideas for one model. | One insight per result: lumpability, symmetry, race/memorylessness, accrual, composition, trajectory laws. |

The reader should finish the paper able to answer three questions:
1. Which models does this cover? (§3, assumptions)
2. What do I check on the annotations, and what do I get? (§5–6, the rules and the main theorem)
3. Why should I trust it, and where does it stop? (insights in §5–6, necessity in §6, scope in §9)

## 2. Proposed structure

### Abstract
BPMN+OPT compiles an annotated process into an SMDP whose state is too large to solve. Prior work picks a small state by hand and gives no guarantee. We derive the state from the annotations: each rule checks an annotation and, if the check passes, deletes part of the state with zero loss. For a class of resource-assignment models we prove that the composed abstraction is exact for the SMDP (joint law of next state, holding time and cost) and that optimal policies carry over for every horizon and discount, including undiscounted finite horizons. We also prove the precondition is necessary. On the paper's Fig. 2 this gives a 324-state model where the hand-made state is not exact.

### 1. Introduction
- Problem: the BPMN+OPT state holds identities, attributes, ages and elapsed times, so it is continuous and unbounded. The paper solves Fig. 2 with (n_P1, n_P2, I) and does not say what this loses.
- Gap: state-abstraction theory (Li et al. 2006) says *what* an exact abstraction is but assumes φ is given (their §5). It is stated for finite discounted MDPs with a shared action set.
- Idea: annotations already contain the information needed to *find* φ.
- Contributions (each maps to a checked proof):
  1. Exactness condition for SMDPs with state-dependent action labels, conditional on the observed history (C-42, G1-01).
  2. Rules R1–R4 (+R3b) with annotation-level preconditions, each proved exact on 𝔐_F2 (G1-02–G1-04).
  3. Composition theorem: the composed state is exact for every model passing the checks (G1-05).
  4. Policy preservation for any trajectory cost, any H ∈ (0, ∞], β ≥ 0, with no Bellman/contraction argument; plus what the policy has to observe (G1-06).
  5. Necessity: when durations depend on the case class, the idle-set state cannot be exact (G1-07, *open*).
  6. Fig. 2 and a second instance: counts and an empirical check (G1-08, *open*).
- Figure 1: Fig. 2 of BPMN+OPT next to the derived state.

### 2. Background
- 2.1 BPMN+OPT: annotations (Def. 1–3): objects, time annotations, Mom, Con, Obj, decision variables. Introduce Fig. 2 here, once.
- 2.2 SMDPs and decision epochs; how BPMN+OPT induces one.
- 2.3 State abstraction: Li et al.'s five types, why type 1 (model-irrelevance) is the only one checkable before solving. Ravindran & Barto homomorphisms (definition only).

### 3. The model class and its assumptions  ← new, central section
A table with one row per assumption: statement, why it is needed, and where it is used. The "On Fig. 2" column shows the instance.

| Assumption | Why | On Fig. 2 |
|---|---|---|
| Finitely many case classes; arrivals from start events with non-atomic interarrival laws and a mark law (class, attributes) | Ground SMDP well defined | 1 stream, exp(10), P(P1)=0.5 |
| Finite resources, authorization relation | Feasible actions | 2 oncologists, all authorized |
| One task, non-atomic duration per (resource, class), possibly reading kept attributes; no preemption | Single-stage structure | U(2,4)…U(5,7), or exponential with same means |
| Independent durations | Belief invariant over residuals | yes |
| Decisions: assignment only, sequential (one per epoch), optional postpone | Action labels, Con | yes |
| The policy observes history (events, elapsed times), never residual times | BPMN+OPT Def. 2 latency; rules act on elapsed time | yes |
| Accrual objective ∫ e^{−βu} Σ w_κ du, weights read only the class | R4; lump-sum objectives excluded (counterexample) | flow time, w ≡ 1 |
| Unbounded queues | Level 1 is exact before any cap | cap K=5 only for counts (R7, Level 2) |

Then one paragraph on the **ground theorem** (G1-01): given the observed history, residuals are independent with known conditional laws, so the elapsed-time configuration is a valid SMDP state; residuals are latent. Insight: this is what makes "rules act on observable time" a theorem, not a choice.

Out of scope, each with its reason: sequences of tasks, gateways, loops, routing/scheduling decisions, joint decisions, batching, atoms in durations, terminal objectives.

### 4. Exactness for SMDPs
- Definition (the key box from the walkthrough, now general): joint law of (ψ(X'), τ, R) given (x, a) depends only on (ψ(x), g_x(a)), and the same holds conditionally on the observed history under every admissible policy.
- Table "Li et al. assume / we need / how we handle it" (reuse the walkthrough's Table, generalized).
- Insight: **lumpability lemma** (L1–L5). If the abstract state answers five questions (event rate, flow between events, outcome probabilities, decision due + cost rate, feasible actions and their effect), merged states have the same joint law. Each rule's precondition is what keeps one of these questions answerable.

### 5. The rules
One subsection per rule, with the same four parts: **precondition on annotations → deletion → result → insight**, followed by an "On Fig. 2" box.

| Rule | Precondition | Deletes | Insight (no proof) |
|---|---|---|---|
| R1 relevance slicing | the attribute ∉ Reads(M) (no duration selector, auth, Mom, Con or w reads it) | the attribute | Nothing downstream can tell it apart. The check is sound but not complete (an attribute read by a condition that never changes the outcome). |
| R2 exchangeability | resources in a class have equal auth and equal duration laws per class | identities → counts | Permuting identities is a symmetry of the kernel. Actions are relabelled state-dependently ("a P1 to class o"). Con becomes a transportation constraint. |
| R3 memoryless durations | the family is exponential | its elapsed time | Race between exponential clocks + memorylessness. It holds whatever the other (non-atomic) laws are. The converse holds: a non-exponential elapsed time cannot be deleted. |
| R3b phase-type | PH representation, equal within a class | elapsed time, keeping the phase | Exact on the phase-augmented model with phase-informed policies; it is not exact w.r.t. the original model (D-017 caveat, stated). |
| R4 reward as rate | accrual objective whose weights read only the class | ages (arrival times) | The cost rate and the race never read ages. A lump-sum objective breaks it (counterexample). |

### 6. Main results
- **Thm 1 (composition, G1-05).** For every M ∈ 𝔐_F2 passing the checks, each prefix φ^(1..4) is exact. φ = waiting counts per (class, kept attribute) + per resource class the busy statuses (class, elapsed or deleted) + stream clocks or deleted. Insight: *Lemma C* (exact ∘ exact = exact, by image measures on an invariant subset) and *Lemma S* (a check done on M still holds on the reduced model, so all checks are read once on the original annotations). Only the orders R1→R2→R3→R4 and R1→(R2+R3b)→R4 are claimed.
- **Thm 2 (policy preservation, G1-06).** The set of laws of abstract trajectories reachable by ground policies equals the set reachable by abstract policies. So any cost that is a function of the abstract trajectory has the same optimum, and lifted (ε-)optimal policies are (ε-)optimal against ground policies that see everything. Insight: the argument uses trajectory laws, with no discounting and no contraction, which is why H = 200, β = 0 and simpn's "first event after H" are covered.
- **Thm 3 (what the policy needs to observe, G1-06).** Clock + current object valuation + action log determine φ (elapsed service = now − last assignment). Requires exponential, deleted arrival streams.
- **Thm 4 (necessity, G1-07, *not yet proved*).** If some resource's law differs between two authorized classes, no state keeping only waiting counts and the idle set is exact; otherwise the served class can be dropped. So R2 must keep the served class *exactly* when durations depend on it.
- **Cor (Fig. 2).** Recovers C-01's theorem; the paper's (n_P1, n_P2, I) is an instance of Thm 4.

### 7. Instances and evaluation
- Fig. 2: counts at K = 5 (324 / 291 reachable / 142 reachable decision vs. 144 for the paper's state); the non-exactness witness numbers (from c33 JSON).
- Second instance (3 classes, 3 resources, 2 exchangeable): count formula + enumerator (G1-08).
- Empirical exactness test: Monte Carlo on pairs with equal φ (equal within CI) and one negative pair from Thm 4 (differs) (G1-08).
- *Decision pending:* whether the paper also reports policy quality on simpn at H = 200 (D-007) or keeps that for the Level 2 paper.

### 8. Related work
State abstraction and model-irrelevance (Li et al. 2006; Abel et al. 2016), MDP homomorphisms (Ravindran & Barto 2003, definition), lumpability of Markov chains, symmetry in queueing control, RL/optimization for business processes and BPMN+OPT. Source: research/related_work_matrix.md. Verify every theorem number before citing it (CLAUDE.md constraint).

### 9. Scope and limitations
- Single-stage assignment only; the next step is the (A)/(A+) class (sequences, gateways, Reads fixpoint).
- Level 1 is exact but may be continuous (uniform durations keep elapsed times). Finite states need R3b (guarantee relative to the PH model) or Level 2 rules (R5–R7, bounds in progress).
- K-cap is a Level 2 rule; its loss is not bounded in this paper.
- Exact, not minimal.
- Policy preservation is proved for the elapsed-time route only, not the PH route.

### Appendix
Full proofs copied from each G1 `main.tex` (labels unchanged, `% from … @ <commit>`), in order G1-01 … G1-07.

## 3. What the paper can say today

| Section | Source | Status |
|---|---|---|
| §3 ground theorem | G1-01 | checked |
| §5 R1, R2, R3/R3b | G1-02, G1-03, G1-04 | checked |
| §6 Thm 1 (composition) | G1-05 | checked |
| §6 Thm 2–3 (policies, information) | G1-06 | checked |
| §6 Thm 4 (necessity) | G1-07 | open; Fig. 2 version checked (C-33) |
| §7 counts, second instance, Monte Carlo | G1-08 | open; Fig. 2 counts exist (c01 JSON) |
| Readable general walkthrough | G1-09 | open |

Numbers in the actual paper go through `\res…` macros from paper/results.tex. Main-body theorems come from `summary.tex` files.
