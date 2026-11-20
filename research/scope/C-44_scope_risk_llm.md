# C-44 · Scope and risks of a general Level 1 soundness theorem (brief for LLM sessions)

Written 2026-11-10 (side session of S14). Status: proposal. Nothing here is decided. The scope becomes a D-id only after the meeting with the supervisor (C-44 "Done when"). Plain-language version: `research/scope/C-44_scope_risk_report.md`.

Source rule: every claim cites a file and label in this repo, or an external reference with what was actually read. "Abstract read" means only the abstract or catalogue record was read, not the full text. Do not cite theorem numbers of external references unless this file marks them verified.

---

## 1. Problem statement

Level 1 (zero-loss) exactness is proved only per model:
- Fig. 2, exponential: C-01 `c01:thm:main`.
- Fig. 2, general non-atomic durations for R3: C-03 `c03:thm:r3`.
- Fig. 2, phase-type: C-04 `c04:thm:r3b`.
- Fig. 2 R2 with identity-bound actions: C-05 `c05:thm:f2`.
- simpn's Fig. 1 model M1, R1/R3/R4: C-38 `c38:thm:r134`. R2 there is conditional on `c38:as:f2`, i.e. on C-05's F1, F2, which are open in C-35.

The rules R1–R4 and R3b in `research/abstraction_rules.md` are stated as *syntactic* preconditions over BPMN+OPT annotations. No theorem says: "for every model M in a stated class, if the precondition of rule Rk holds on M, then the abstraction Rk(M) is exact." Without such a theorem the contribution "derive φ and its guarantee from annotations" (D-006 (a), D-014) is shown only on two examples.

C-44 asks four things:
- Which class of models should the general theorem cover?
- What does proving it cost?
- What can go wrong?
- What must the supervisor settle?

Level 2 is out of scope here. It goes the other way: first a non-vacuous bound on Fig. 2 (H-003, C-43), then a general version (C-44 note).

## 2. Definitions (as used in the repo)

- **BPMN+OPT model** (literature/BPMN OPT.pdf, Def. 1, p. 6–7, read this session). M = (T, E, G, F, C, R, auth, X, Obj, Con, Mom):
  - Tasks carry cond_T ∈ Expr, beh_T ∈ Upd ("possibly stochastic update") and ptime_T(r, c) ∈ Dist(R≥0).
  - Events are of type start, intermediate or end. Start events carry iat and gen. Intermediate events carry ptime and beh.
  - **Gateways have type ∈ {XOR, AND} × {split, join} only.** No OR gateway, no event-based gateway, no boundary events, no sub-processes.
  - Flows may carry cond_F ∈ Expr.
  - Expr is a side-effect-free grammar with constants, attributes, variables, operators, quantifiers over finite object sets and aggregations (p. 5). Upd is not given a grammar: "an update rule maps a current object valuation to a distribution over admissible successor valuations" (p. 5).
  - The paper itself warns that Def. 1 "does not imply that every conforming model induces a finite or tractably solvable SMDP" (p. 6).
- **Execution state** (Def. 2, p. 8): σ_t = (O_t, Q_t). Q_t is visible to the policy only for operationally known events. Our reading is D-013, and C-03 `c03:prop:latent` proves residuals latent on Fig. 2.
- **Induced SMDP** (Def. 3 and text, p. 9–11):
  - Decision states are those where some Mom holds.
  - Actions are primitive (instance, value) pairs feasible under Con. Decisions are sequential ("primitive sequential decision semantics", p. 10).
  - Reward is "derived from Obj and may be terminal or accumulated over time" (p. 11). Out of scope in the paper: native batching and tasks needing several resources at once (p. 12–13).
- **Event-system form** (repo): configurations with kept and deleted parts, flow θ, immediate and timed events, urgent drain, one SMDP step. See C-38 `c38:def:conf`, `c38:def:prim`, `c38:def:step`. This is the template for the general class.
- **Exactness** (C-42 sense; C-01, C-03, C-05). An abstraction (ψ, (g_x)) with state-dependent action maps g_x : A(x) → Ā(ψ(x)), onto, is *exact* if three conditions hold:
  - Mom = M̄ ∘ ψ;
  - there is a kernel Q with P^tri((ψ(X'), τ, R) ∈ · | x, a) = Q(· | ψ(x), g_x(a)) for every feasible (x, a);
  - the same identity holds conditionally on the observed history under every admissible policy.

  This is the SMDP analogue of Li 2006's model-irrelevance (Def. 3(1)), with action labels as in Ravindran & Barto 2003 (Section 3, unnumbered definition). Both were checked against the PDFs: C-17, C-19, C-42.
- **Policy preservation**: C-02 `c02:thm:main`. The achievable laws of the abstract trajectory coincide, so every measurable non-negative trajectory cost has the same optimum. Lifts of (ε-)optimal abstract policies are (ε-)optimal.

## 3. What is already general vs. model-specific

| Ingredient | Label | General? |
|---|---|---|
| Race of independent non-atomic clocks | `c03:lem:race` | General (any finite family of non-atomic laws) |
| Memorylessness ⇔ exponential | `c03:lem:memo` | General |
| Ground controlled kernel on elapsed-time states (Markov property under admissible policies) | `c03:prop:ground` (Fig. 2), `c38:thm:ground` (M1) | Proof pattern is general (belief invariant + fresh tails). Statements are per model. |
| Lumpability of the inter-event chain | `c03:lem:lump` (K1–K3), `c38:lem:lump` (M1–M3) | Nearly general: hypotheses are kernel-level. Only the step definition is model-specific. |
| Symmetry ⇒ homomorphism | `c05:thm:sym` (S0–S7) | General. Its only dynamic hypothesis is kernel equivariance (S6). |
| Exactness ⇒ policy preservation for any trajectory cost | `c02:thm:main` | Proof uses only conditional exactness plus measurable-selection lift (`c02:lem:charac`, `c02:lem:lift`). The statement assumes C-01 (B1). Restating it for a class is mostly bookkeeping. |
| Smaller information sets | `c03:cor:info` | General: any σ-field ⊆ observed history that makes ψ(x), g_x(a) measurable |
| Policy information = clock, object valuation, action log | `c31:thm:main`, `c31:lem:det` | Fig. 2 only. In general it fails for uncontrolled non-exponential tasks; see risk K7. |
| R3b on the phase-augmented model | `c04:prop:markov`, `c04:thm:r3b` | Fig. 2 statement, PH-generic argument |
| R4 (rate form) | `c01:lem:r4`, `c38:lem:r4` | Tonelli argument is general for accrual objectives |
| Negative results | `c33:thm:main`, `c03:prop:counter`, `c03:prop:residual`, `c05:prop:neces` | Witnesses that preconditions are needed |

Code and tools:
- `experiments/simpn_wrapper.py` (C-41 reward: integrates the case count after all same-time firings; identity-checked).
- `experiments/phi_fig2.py` (φ adapter; guards `SimToken.time` so any token-time read raises, a mechanical check of the C-31 information rule).
- `scripts/count_states_fig2.py` (enumerates reachable and decision sets; reproduces 324 / 291 / 142).
- simpn's `bpmnopt_schema.json` is named in the task. It was **not read in this session**, because no local simpn checkout was found. Read it before fixing the class grammar (C-45 below).

## 4. Scope options

### 4.1 Constructs per option

- **(A) Exactly the constructs Figs. 1–2 use, with arbitrary multiplicity.** This means:
  - start events with exponential or non-atomic iat and a finite mark generator;
  - tasks with non-atomic ptime per (resource class, case class), one resource per task, resource lanes;
  - one intermediate "wait until a known time" event (Fig. 1 scheduling wait, `c38:def:prim` E1);
  - XOR split by routing attribute and XOR merge;
  - block-structured AND split/join matched on case id (`c38:def:prim` E8, E9);
  - uncontrolled tasks that take the first idle resource in lane order (E7);
  - decisions of assignment, scheduling from a finite offset set, and routing from a finite domain;
  - sequential, no ⊥ (D-016);
  - accrual flow-time objective;
  - acyclic control flow.
- **(A+) = (A) plus XOR loops (rework cycles)**, under the syntactic condition that every cycle of the flow graph passes through a timed element whose law has no atom at 0. Recommended.
- **(B) = (A+) plus OR gateways and boundary or timer events.** Two notes:
  - OR gateways and boundary events are **not part of BPMN+OPT Def. 1** (gateway types are XOR/AND only, p. 6). So (B) first extends the language, then proves things about the extension.
  - Timer delays already exist as intermediate events with ptime (Def. 1). Boundary timers that interrupt a running task do not.
- **(C) Any BPMN+OPT model (Def. 1).** This adds to (A+):
  - unrestricted Expr/Upd, including stochastic behaviour updates;
  - flow conditions that may overlap or all be false;
  - Dist(R≥0) with atoms (deterministic durations);
  - intermediate events with arbitrary ptime;
  - terminal Obj;
  - structured-domain decision variables (joint decisions, p. 10);
  - several case types interacting through attributes.

### 4.2 Comparison

| | (A) Figs. 1–2 constructs | (A+) (A) + guarded XOR loops | (B) (A+) + OR, boundary/timer | (C) any Def. 1 model |
|---|---|---|---|---|
| Semantic choices forced | tie-break among same-time immediate events (simpn: uniform choice, `c38:def:prim`); lane order for uncontrolled starts; appointment = event or not (`c38:rem:appt`); no ⊥ (D-016); information (D-013, D-018) | (A) + loop-exit evaluation time; non-Zeno condition | (A+) + OR-join enablement (non-local, see §8 Dumas et al.); cancellation of a running clock by an interrupting event; what "elapsed time" of a cancelled task means | everything in (B) minus OR/boundary, plus: atoms and ties of timed events; timing and independence of stochastic Upd draws; overlapping or empty XOR conditions; terminal rewards; joint-decision step kernel (not treated, `c05` Scope) |
| R1 (relevance) | easy: fixed attribute set; reads analysis over a small expression grammar | easy (fixpoint over loops) | moderate (OR enablement reads the marking) | hard: Upd has no grammar, so "read" must be defined semantically or the grammar fixed by us |
| R2 (exchangeability) | moderate: joint branch profile per case (`c05:prop:neces`); lane-order preservation (C-05 R3-01) | moderate: profile adds loop position (and an iteration counter only if read) | hard: OR-join enablement depends on other branches of the same case | hard: attribute-dependent rates break symmetry unless restricted |
| R3 (exponential elapsed time) | easy: `c03:thm:r3` argument | easy | moderate: interrupting events race with the task; fine for the race lemma, but a cancelled clock's elapsed time must be dropped from state | hard where atoms occur: the race lemma needs non-atomic laws |
| R3b (phase type) | easy on the PH-augmented model (`c04:thm:r3b`), same D-017 caveat | easy | moderate | moderate |
| R4 (rate) | easy (accrual) | easy | easy | breaks for terminal or lump-sum Obj (`c01:rem:lump`; paper p. 11 allows terminal rewards) |
| Composition | needed in all options (see §5.4) | same | same | same, plus more precondition interactions |
| Effort (proof weeks, /proof-writer + /proof-checker at D-012, ≤ 5 Codex calls per run) | 3–4 (C-44 time box; ≈ 5 proof C-ids of C-38's size) | 4–5 | 8–12 (language extension + OR semantics + interrupt kernel) | ≥ 12, open-ended (the class itself must be built; several sub-results probably false without new restrictions) |
| Fit: BPM 2027 Foundations (paper 18 Mar 2027, to confirm) | good, but a reviewer may call it "two figures, generalized" | good: rework loops are standard process content | poor: does not fit the time left together with Level 2 and experiments | not feasible |
| Fit: journal extension | subset | base for journal | journal candidate | no; at most "Def. 1 models that satisfy the class conditions" |

Calendar check: 10 Nov 2026 → 18 Mar 2027 is about 18 weeks. That time also covers:
- H-001 and the experiments (C-20 to C-22);
- the Fig. 2 Level 2 bound (H-003);
- writing.

### 4.3 Recommendation

**(A+)**: the constructs of Figs. 1–2 with arbitrary multiplicity, plus XOR loops in which every cycle passes a timed element. Reasons:
1. (A+) covers the BPMN+OPT constructs that BPM reviewers expect (sequence, XOR, AND, loops, resource lanes, the three decision types). OR and boundary events are outside BPMN+OPT Def. 1 anyway.
2. Every rule extends with tools that already exist (§3). The new work is the class definition, the reads analysis, the general symmetry check (S6) and composition. Each piece has a checked one-model prototype.
3. It fits the C-44 time box (about 4–5 weeks), leaving room before 18 March.
4. As a by-product it discharges C-35. M1 is an instance of the class, so the general R2 theorem proves F1 and F2 on M1 (`c38:as:f2` becomes a corollary).

Options (B) and (C)-restricted go to the journal version. The paper states what (A+) excludes, with the counterexample or obstacle for each (§6).

## 5. Formal sketch of the general theorem (scope A+)

### 5.1 Model class 𝔐 (to be fixed in C-45)

A model M ∈ 𝔐 consists of the following.

- **Object types.** Finitely many case classes and resource classes. Attributes take finite or Borel values. Identifiers are integer labels in arrival order, never reused (`c31:as:rep`).
- **Flow graph.**
  - A directed graph on tasks, intermediate events, gateways and start/end events.
  - AND splits and joins are block-structured and matched on case id.
  - XOR splits are decided either by a routing decision z(c) or by a deterministic Expr guard. Guards must be mutually exclusive and exhaustive on reachable valuations; this is a proof obligation.
  - Every directed cycle contains a timed element whose law has no atom at 0.
- **Timed elements.**
  - Start events with iat F_A, a non-atomic law on (0, ∞).
  - Tasks with ptime F_{T,ρ,κ} non-atomic on (0, ∞) for resource class ρ and case class κ. The law may depend only on ρ, κ and kept attributes.
  - "Wait until a known time" intermediate events whose time is a kept stamp set by a decision or by a past event (D-013).
- **Immediate elements.** Gateway firings, task starts on a pending assignment, uncontrolled starts (first idle resource in lane order), discharge. Same-time order follows a fixed selection rule ς: uniform choice over enabled events, in simpn's breadth-first binding order (`c38:def:prim`). ς is part of the model.
- **Behaviour updates.** Two allowed forms:
  - deterministic Expr-defined assignments;
  - draws from a finite or Borel mark law that is independent of everything else and has a fixed number of draws per firing (`c38:def:prim`: the number of draws is a function of (w, i) and the chosen event).
- **Decisions.**
  - Variables: assignment x(c, r), scheduling y(c) ∈ t + D with D finite, routing z(c) ∈ finite domain.
  - Mom and Con are written in a fixed Expr fragment: Boolean combinations of loc-predicates and comparisons of kept attributes, with ∃/∀ over finite object sets.
  - Decisions are sequential with no ⊥ (D-016). ⊥ is an optional variant: every Fig. 2 proof holds with or without it (D-016 "Why").
- **Objective.** Accrual form E ∫_0^H e^{−βu} w(Y(u)) du, where w is a sum over cases of a weight that reads kept attributes only (flow time: w = case count). Terminal rewards are excluded (risk K6).
- **Semantics.**
  - Configurations, flow θ, immediate and timed firings, urgent drain and one SMDP step exactly as in `c38:def:conf` / `c38:def:prim` / `c38:def:step`, generalized from M1's twelve events to the constructs above.
  - Kept/deleted split per rule.
  - Busy-token completion times are not part of the configuration (D-013).
- **Information.** Admissible policies are measurable in the observed history: times, kinds and elapsed-time configurations of all transitions, plus their own randomization (`c38:as:obs`). Residuals are excluded. Initial condition as in `c38:as:init`.

### 5.2 Ground theorem (G0)

For M ∈ 𝔐, under every admissible policy:
- (a) the belief invariant holds: given the observed history, the residuals are independent with laws F^{[a]};
- (b) the conditional law of the evolution to the next decision is the controlled kernel P_M(· | x, a);
- (c) there are finitely many transitions in bounded time.

The proof pattern is `c03:prop:ground` / `c38:thm:ground`. The new ingredient is a general drain-finiteness lemma (generalizing C-38's "drains ≤ 1 + 6|C|"). It follows from block-structure plus the no-instantaneous-cycle condition.

### 5.3 Per-rule preconditions and claims

Each claim reads: if the precondition holds, then (ψ_Rk, g^{Rk}) is exact on M in the §2 sense.

- **R1 (relevance slicing).** Precondition: attribute ℓ ∉ Reads*(M). Reads*(M) is the least set closed under:
  - (i) attributes occurring in any cond_T, cond_F, XOR guard, ptime selector, Mom, Con, w;
  - (ii) attributes occurring in the right-hand side or guard of an update that writes an attribute in Reads*;
  - (iii) implicit readers: identifiers used by the AND-join match or by lane and place orders. If an order depends on ℓ, ℓ is read (this is the C-05 R3-01 lesson).

  Kernel-level obligation: `c38:lem:lump` (M1)–(M3) for the kept part. Soundness lemma: ℓ ∉ Reads* ⇒ (M1)–(M3). The analysis is incomplete by design, and the paper must give one example of a droppable attribute that Reads* keeps. Fig. 1 instance: `c38:thm:r134` (measurements, chair_id, appointment after the wait).
- **R2 (exchangeability).** Precondition: a partition of resources into classes with equal auth and equal ptime laws for every case class and kept attribute value. Lane-order positions are kept as labels, or ς and the lane rule are order-invariant (C-05 R3-01).
  - Cases are counted by *profile*: the case's kept local state, i.e. the joint marking of its own AND block(s) with kept attributes and elapsed times (`c05:def:f1prof`, `c05:prop:neces`).
  - Actions get labels (task, profile, resource class or rank).

  Claim via `c05:thm:sym`. (S1)–(S5) and (S7) are combinatorial and checked per construct. (S6), kernel equivariance, is proved once for the class by the relabelling coupling of draws (C-05 `rem:inspect`; C-35's open item). Fig. 2 instance: `c05:thm:f2`, plus `c05:prop:f2pool` when laws coincide.
- **R3 (memoryless).** Precondition: the clock family is annotated Exp(r), with r a function of kept attributes. Claim: deleting its elapsed time is exact, whatever the (non-atomic) laws of the other clocks. Argument: `c03:thm:r3` via `c03:lem:race` and `c03:lem:lump` (K1).
- **R3b (phase type).** Precondition: fixed PH representation (α, T), absorption certain. Claim on the phase-augmented model M̂: keep phases, delete elapsed times. The guarantee is relative to phase-informed policies (D-017; `c04:thm:r3b`, `c04:prop:obs`).
- **R4 (rate).** Precondition: Obj in accrual form with w reading kept attributes, start not otherwise read. Claim: deleting start is exact (`c01:lem:r4`, `c38:lem:r4`).

### 5.4 Composition (new)

- **Lemma C (composition).** Let (ψ₁, g¹) be exact for M with abstract kernel Q₁. Let (ψ₂, g²) be exact for the abstract SMDP M/ψ₁ = (ψ₁(𝒴), Ā₁, Q₁, M̄₁). Then (ψ₂∘ψ₁, (g²_{ψ₁(x)} ∘ g¹_x)) is exact for M. Proof: push Q₁ forward by ψ₂ and use exactness of ψ₂ on Q₁ (a one-line image-measure argument). The conditional form needs the history-conditional identity of ψ₁ (C-01 style).
- **Lemma S (stability).** The syntactic precondition of R_{k+1}, evaluated on M, implies its kernel-level precondition on M/ψ_{≤k}. Required pairs, in the fixed order R1 → R2 → R3 → R4 (as in C-01):
  - R2 after R1: fewer kept attributes leave fewer symmetry obligations;
  - R3 after R1, R2: exponential families stay exponential, and rates read kept attributes only;
  - R4 after R1–R3: start is not kept by profiles.
  - R3b runs on M̂ instead of R3.
- **Main Theorem (Level 1 soundness for 𝔐).** For M ∈ 𝔐 and φ = ψ_{R4} ∘ ψ_{R3} ∘ ψ_{R2} ∘ ψ_{R1}, with each step's syntactic precondition holding on M:
  - φ is exact in the §2 sense;
  - by the generalized `c02:thm:main`, optimal and ε-optimal abstract policies lift to optimal and ε-optimal ground policies for every measurable trajectory cost, including J_{H,β} for every H ∈ (0, ∞] and β ≥ 0, and the clipped objective (a) of D-015;
  - by `c03:cor:info`, the conclusions hold for any smaller information set that determines φ and the labels.
- **Corollaries.**
  - Fig. 2 (exponential): φ = (n₁, n₂, b_{o1}, b_{o2}). At K = 5 this gives 324 Cartesian, 291 reachable and 142 decision states (`c01:cor:count`, D-016, `scripts/count_states_fig2.py`).
  - Fig. 2 (uniform): C-05's φ.
  - Fig. 1 (M1): `c38:cor:r2` without `c38:as:f2`, which closes C-35.

### 5.5 Explicitly excluded (each with its reason)

| Excluded | Reason / witness |
|---|---|
| Deleting elapsed time of non-exponential clocks | `c03:prop:counter` (0 vs 0.0238) |
| Deleting residuals | `c03:prop:residual`, X-008 |
| Paper-type abstractions keeping only the idle set | `c33:thm:main` |
| Labels without the case profile | `c05:prop:neces` |
| Terminal or lump-sum objectives (per epoch) | `c01:rem:lump` |
| Atoms in random durations | the race lemma needs non-atomic laws (`c03:lem:race`); ties then carry positive mass |
| OR-join, boundary events | not in BPMN+OPT Def. 1 (p. 6); OR enablement is non-local (§8) |
| Joint (structured-domain) decisions | joint-decision step kernel not treated (`c05` Scope) |
| Multi-resource tasks, batching | out of the paper's scope (p. 12–13) |

## 6. Risk register

L = likelihood, I = impact (H/M/L).

| ID | Risk | L | I | Early warning sign | Mitigation |
|---|---|---|---|---|---|
| K1 | **Semantics the BPMN+OPT paper leaves open.** Order of same-time events; postpone (value-0 actions are ambiguous, D-016); whether an appointment is an event (simpn: no, `c38:rem:appt`); what is "operationally known" (D-013); when beh_T fires (start or completion) and with which draws; XOR guards that overlap or are all false. | H | H | A /proof-checker FATAL or CRITICAL that names a semantic choice (C-01 issue 3 and C-38's FATAL were of this kind); a simpn behaviour contradicting the paper (C-34) | Make each choice a named parameter of 𝔐 (selection rule ς, appointment-as-event flag, ⊥ flag). Prove the theorems for every value, or state which values they hold for. Default to simpn where the paper is silent (D-009 precedent). Ask the supervisor (§9). |
| K2 | **Deterministic durations and ties.** Def. 1 allows Dist(R≥0) with atoms. Every proof assumes non-atomic laws (`c03:lem:race`). Grid appointment offsets (Fig. 1, {0, 5, …, 20}) make same-time firings occur with positive probability, so ς enters the kernel. C-41 was a same-time ordering bug. | H | M | A model in the test set with deterministic durations; a kernel-equivariance (S6) proof step that needs ς to be order-invariant | Random durations must be non-atomic. Deterministic times are allowed only as kept stamps (known times). ς is part of the model, and R2 must keep the order information ς reads. Add one test model with deterministic ties (C-52). |
| K3 | **AND blocks for R2.** A case's branches are not independent: the label must carry the joint branch state (`c05:prop:neces`). simpn counts tokens, not cases, so a case in an AND block counts twice (C-30 note, `c38` R^tok). Non-block-structured AND or a join not matched on id breaks the profile construction. | M | H | A profile definition that needs global marking information; reward discrepancies between token and case counts | Restrict to block-structured, id-matched AND (as in Fig. 1). Define profiles as the case's local marking. Use the case-count reward R^case for the theorem and treat simpn's R^tok as a separate instance (as `c38:thm:r134` does). |
| K4 | **Syntactic preconditions must be sound.** The R1 reads analysis passes through expressions, updates and implicit readers (tie-break orders, lane order, id matching: C-05 R3-01 was exactly a missed implicit reader). Upd has no grammar in the paper. The analysis is sound but incomplete. | H | H | A counterexample where an attribute with ℓ ∉ Reads* changes the kernel; reviewers asking "what is Expr/Upd?" | Fix an Expr/Upd grammar (C-45, after reading `bpmnopt_schema.json`). Define Reads* as a least fixpoint including implicit readers. Prove soundness (Reads* ⇒ M1–M3). Give one incompleteness example. Add the mechanical check of `experiments/phi_fig2.py` (attribute and time read guards) to the simpn instances. |
| K5 | **Rule composition.** A precondition is checked on M but needed on the reduced model. Order matters (C-01 proves only R1 → R4 in that order). | M | M | Lemma S fails for a pair (e.g. R2 needs an attribute that R1 deleted, or R3's rate reads a counted-away label) | Prove Lemma C (generic) and Lemma S per ordered pair. Fix the order R1 → R2 → R3/R3b → R4. State that other orders are not claimed. |
| K6 | **R4 depends on the objective form.** The paper allows terminal rewards (p. 11), and its Fig. 3 example books −(cycle time) at completion. Lump-sum per epoch is not exact (`c01:rem:lump`). The per-patient average (C-30 (c)) is not covered by C-02. | H | M | The supervisor wants the paper's Table 1 metric as the objective | The class has accrual objectives only. For terminal objectives drop R4 (keep start); R1–R3 still hold. Report (c) only as in D-015. |
| K7 | **Information and observability in general.** C-31's set (clock, O_t, action log) determines φ only on Fig. 2. In general an uncontrolled non-exponential task (Fig. 1 Observation, E7) starts without a policy action, so its elapsed time is not in the action log. With PH laws, phases are latent (D-017). | H | M | `c31:lem:det` analogue fails on M1 | State G0 and the main theorem with the observed-event-history information (`c38:as:obs`). Give the C-31 form as a corollary when every non-exponential timed task is controlled, or when O_t records start times. Ask what O_t records (§9). |
| K8 | **The general definition grows out of hand.** M1 alone needed constraints (a)–(e), twelve immediate events and 5 Codex calls with one FATAL (C-38). | H | H | Draft definition > 3 pages; round 1 of /proof-checker returns FATAL on the definition rather than the proof | Define 𝔐 through an abstract event-system interface (κ, urgent set, Φ, draw count) with per-construct instantiation lemmas. Prove the rules against the interface (K1–K3 / M1–M3). Main body: class in ≤ 1 page; details in the appendix. Hold the time box (C-44: 3–4 weeks + 1). |
| K9 | **Simulator conformance.** The theorem is about 𝔐; experiments run in simpn. Known gaps: stale count (C-41, fixed in the wrapper), first arrival at t = 0 (C-32), appointment not an event and Fig. 1 parameters ≠ paper (C-34), F1/F2 (C-35), 10⁻⁹ same-time window and single stream (C-32). | H | M | New simpn behaviour found while instantiating a construct | Choose 𝔐's defaults so simpn is an instance (as M1 is). List the idealizations (I1)–(I4). Per construct, add a conformance probe in the style of `scripts/simpn_checks/` and a results JSON. |
| K10 | **Novelty and reviewer perception.** Exact aggregation is old: lumpability (Buchholz 1994); symmetry reduction for stochastic coloured nets via a syntactic restriction (stochastic well-formed nets, Chiola et al. 1993) and for probabilistic model checking (Kwiatkowska et al. 2006); MDP bisimulation and minimization (Givan et al. 2003); Li 2006; Ravindran & Barto 2003; BPMN formal semantics via Petri nets (Dijkman et al. 2008). A reviewer may say "this is SWN symmetry for a BPMN subset". | M | H | Reviewer-style critique (/kill-argument) naming SWN or Givan; the related-work matrix showing no differentiating column | Position the contribution as: decision-making SMDP with policies and action labels (absent in SWN/lumpability), non-exponential durations with elapsed-time states and proved latency of residuals (C-03, D-013), rules stated on BPMN+OPT annotations with negative results (C-33, `c05:prop:neces`), and policy preservation for any trajectory cost incl. γ = 1, H = 200 (C-02). Cite SWN and Givan as closest. Read their full texts before the related-work section (only abstracts read so far, §8). Update `research/related_work_matrix.md`. |
| K11 | **Schedule.** About 18 weeks to 18 March 2027 (to confirm, C-27). The general theorem is 4–5 weeks; Level 2 on Fig. 2 (H-003), experiments (H-001, C-20 to C-22) and writing compete. The Codex usage limit blocked C-01 once. | M | H | Milestone M2 (§7) not met by week 5; two consecutive /proof-checker FAIL rounds on the same C-id | Time box with gates (§7). Fallback 1: scope (A) (drop loops). Fallback 2: the conference states the general theorem for (A) with the Fig. 1–2 instances, and the journal gets (A+)/(B). Run H-001 in parallel (STATUS resume line). |
| K12 | **Checker budget per run.** One general proof exceeds the D-012 limit of 5 Codex calls per run; FATALs appeared in round 1 of C-01 and C-38. | M | M | Proof > ~15 pages; round-1 issue count > 15 | Split into C-ids of C-38's size (§7), each with its own /proof-checker run. Reuse checked lemmas by label instead of re-proving. |
| K13 | **The language is a moving target.** BPMN+OPT is a manuscript ("venue not printed", wiki page). If Def. 1 changes, 𝔐 drifts. | M | M | A new version of the manuscript or simpn branch | Pin the version (PDF hash, simpn @8776bf0). Ask the supervisor about status and freeze (§9). |
| K14 | **Generality without tractability.** For uniform durations Level 1 keeps elapsed times, so the state stays uncountable (C-20 note, `c38` Scope). A reviewer may ask what the general theorem buys. | M | M | No test model with a finite Level 1 state besides exponential or PH | Report on each test model which coordinates are deleted. Pair with R3b (finite on PH) and with the Level 2 route (H-003). Keep the claim at "exact and derived", not "small". |

## 7. Step plan (C-ids to create; numbering = next free IDs at creation, here proposed as C-45 to C-52)

| Proposed C-id | Content | Depends on | Done when | Est. |
|---|---|---|---|---|
| C-45 | Model class 𝔐: grammar (read `bpmnopt_schema.json`), event-system interface, constructs, semantic parameters (ς, appointment flag, ⊥ flag); G0 (ground kernel) + drain-finiteness lemma | supervisor answers §9 Q1–Q7 | proof folder checked | 1.5 wk |
| C-46 | R1: Reads* fixpoint, soundness lemma, incompleteness example | C-45 | checked | 0.5 wk |
| C-47 | R2: profiles, labels, (S0)–(S7) per construct, general (S6) by draw-relabelling coupling; M1 instance closes C-35 | C-45 | checked; C-35 ticked | 1 wk |
| C-48 | R3, R3b general (lift `c03:thm:r3`, `c04:thm:r3b`; D-017 caveat) | C-45 | checked | 0.5 wk |
| C-49 | R4 and the objective class (accrual; terminal excluded with witness) | C-45 | checked | 0.25 wk |
| C-50 | Lemma C, Lemma S, Main Theorem, generalized `c02:thm:main` and `c03:cor:info` | C-46 to C-49 | checked | 0.75 wk |
| C-51 | Corollaries: Figs. 1–2 as instances; reproduce 324 / 291 / 142 with `scripts/count_states_fig2.py` | C-50 | numbers in results JSON (P4) | 0.25 wk |
| C-52 | Test models beyond the figures: (i) rework loop; (ii) two case classes sharing a resource class; (iii) deterministic-tie appointment model; (iv) a negative model where a precondition fails and exactness fails. simpn instances and conformance probes. | C-45 (models), C-50 (claims) | JSON per model in experiments/results/ | 0.75 wk (parallel) |

Gates:
- M1 (end of week 2): C-45 checked.
- M2 (end of week 4): C-46 to C-49 checked.
- M3 (end of week 5): C-50 and C-51 done.

If M1 slips by more than a week, fall back to scope (A).

## 8. External references used here (what was read)

| Reference | Read | Used for |
|---|---|---|
| Dijkman, Senderovich, Rinderle-Ma, BPMN+OPT (manuscript), literature/BPMN OPT.pdf | Def. 1–3 and p. 5–13 text, this session | Constructs (XOR/AND only), Expr/Upd, Dist(R≥0), terminal rewards allowed, scope exclusions |
| Dijkman, Dumas, Ouyang, "Semantics and analysis of business process models in BPMN", Inf. Softw. Technol. 50(12):1281–1294, 2008, doi:10.1016/j.infsof.2008.02.006 | Catalogue record and abstract only (full text not fetched) | Prior formal BPMN semantics via Petri nets; formalization exposed gaps in the BPMN spec |
| Dumas, Grosskopf, Hettel, Wynn, "Semantics of Standard Process Models with OR-joins" (venue not printed in the copy read) | Abstract and §1 | OR-join semantics is ambiguous. Their earlier BPMN formalization left the OR-join aside. Their proposed enablement check is quadratic in model size (linear after a quadratic precomputation). |
| Chiola, Dutheillet, Franceschinis, Haddad, "Stochastic well-formed colored nets and symmetric modeling applications", IEEE Trans. Computers 42(11):1343–1360, 1993 | Abstract only | Closest prior "syntactic restriction ⇒ symmetric (lumped) state space" result (K10) |
| Kwiatkowska, Norman, Parker, "Symmetry reduction for probabilistic model checking", CAV 2006, LNCS 4144:234–248 | Abstract only | Symmetry quotient is bisimilar (K10) |
| Givan, Dean, Greig, "Equivalence notions and model minimization in Markov decision processes", Artif. Intell. 2003 | Abstract and catalogue summaries | MDP bisimulation and minimization (K10) |
| Buchholz, "Exact and ordinary lumpability in finite Markov chains", J. Appl. Probab. 31(1):59–75, 1994 | Abstract only | Exact lumpability (K10) |
| Haas, Stochastic Petri Nets: Modelling, Stability, Simulation, Springer 2002 | Publisher record only | GSMP/SPN background for elapsed-time semantics (optional) |
| Durán, Rocha, Salaün, "Stochastic analysis of BPMN with time in rewriting logic", Sci. Comput. Program. 168:1–17, 2018 | Abstract only | Prior stochastic BPMN semantics (simulation, statistical model checking) |
| Ajmone Marsan, Conte, Balbo, GSPN (1984) | Secondary sources only; not cited | Background on immediate transitions, vanishing markings and confusion. Do not cite until the primary text is read. |
| Li, Walsh, Littman 2006; Ravindran & Barto 2003; Abel et al. 2016 | Verified against PDFs (C-17, C-19, wiki pages) | Exactness notion (§2) |

No theorem number of the external references above is cited.

## 9. Open questions (for the supervisor, Arik Senderovich)

Semantics (only the authors can settle these):
1. Same-time events: what is the intended order of same-time immediate events and of a completion versus a decision? Is simpn's uniform choice the reference?
2. Postpone: is a value-0 assignment (⊥-like) meant to exist (D-016 reads no)?
3. Appointments: does a decision moment fire *at* the appointment time? simpn: no (`c38:rem:appt`).
4. "Operationally known": is D-013 the intended reading? Does O_t record task start times and which case type each resource serves (K7)?
5. Durations: may ptime have atoms (deterministic durations)? If so, how are ties resolved?
6. beh_T: does it apply at task start or at completion? Are stochastic updates independent fresh draws?
7. Gateways: are XOR/AND the intended gateway set (Def. 1)? Are cycles allowed? What happens with overlapping or empty XOR guards? Is the AND-join always matched on case id?
8. Objective: accrual flow time for the theory, and the paper's Table 1 metric only as a report (D-015)?
9. Fig. 1: is `measurements` meant to be unread (C-16)? Which Fig. 1 is the reference, paper or simpn (C-34)?

Scope and venue:

10. Is (A+) enough for BPM 2027 Foundations, or does the supervisor expect OR or boundary events?
11. Conference = general Level 1 + Fig. 2 experiments; journal = + Level 2 general. Agree?
12. Confirm the BPM 2027 dates (abstract 4 March, paper 18 March; the site also lists 30 June) and the page limit (C-27).
13. Publication status and citation of BPMN+OPT. Is Def. 1 frozen? Authorship.
