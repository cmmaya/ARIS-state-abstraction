> **ARCHIVED 2026-11-24 (D-019).** Frozen record of the general Level 1 plan on class 𝔐_F2 (G1-01–G1-07 done and checked). G1-08 parked (B-010); G1-09 superseded by docs/outputs/generalized_rules_formulation.tex (X-012). Active to-do list: research/checklist.md. IDs and proof folders stay valid for citations.

# CHECKLIST: general Level 1 for Fig. 2-type models (scope A, single-stage assignment)
<!-- Written 2026-11-19. Sub-plan of C-44 (research/checklist.md), scope (A) restricted to Fig. 2-type models.
Same conventions as research/checklist.md: stable ids, never delete, tick [x] with date + evidence.
This is a self-contained sub-checklist: ids are G1-## and are NOT copied into research/checklist.md. Progress, ticks and evidence are recorded here only.
Proof folder per item: research/proofs/G1-##_<slug>/ (research/proofs/README.md conventions, with the G1-id in place of the C-id; P1 label prefix g1NN:, e.g. g101:thm:ground).
Open items found during a proof go to a new G1-## here if they are within this plan, otherwise to research/checklist.md as a C-##.
One item = one LLM proof session: gather → /proof-writer → /proof-checker (D-012: ≤ 5 Codex calls) → tests → summary.tex → tick.
If an item's round 1 returns > 15 issues or a FATAL on the definitions, split it instead of extending the session. -->

## 1. Objective

Prove Level 1 (zero-loss) exactness of R1–R4 (and R3b on the phase-augmented model) **for every model in a class 𝔐_F2 of Fig. 2-type BPMN+OPT models**, then recover Fig. 2 as a corollary. Concretely, for every M ∈ 𝔐_F2 whose annotations pass the rule preconditions:

1. φ = ψ_R4 ∘ ψ_R3 ∘ ψ_R2 ∘ ψ_R1 is exact in the C-42 sense: Mom = M̄ ∘ φ, and the joint law of (next abstract state, holding time τ, reward) given (x, a) depends only on (φ(x), g_x(a)), also conditionally on the observed history under every admissible policy;
2. optimal and ε-optimal policies on φ lift to the ground model for every measurable trajectory cost, including flow time on [0, H] for every H ∈ (0, ∞], β ≥ 0 (H = 200, β = 0 included);
3. the policy information "clock + object valuation + action log" determines φ (C-31's result, for the class);
4. the precondition of R2 is also necessary in the sense of C-33: when a resource's duration law depends on the case class, any state keeping only idle/busy status is not exact;
5. Fig. 2 is an instance, and the general count formula plus enumeration reproduce 324 / 291 / 142 at K = 5.

### The class 𝔐_F2 (to be fixed formally in G1-01)

A **single-stage assignment model**: the Fig. 2 constructs, with every number left free.

- **Cases:** finitely many case classes κ ∈ 𝒦 (Fig. 2: P1, P2). Arrivals come from one or more start events, each with a non-atomic interarrival law F_A^j and a mark law over (class, attributes ξ) (Fig. 2: one stream, exp(10), P(P1) = 0.5). Identifiers in arrival order, never reused.
- **Resources:** one or more lanes with finitely many resources r ∈ 𝓡, an authorization relation auth(r, κ) (Fig. 2: all authorized).
- **One task** ("Examination") with non-atomic ptime F_{r,κ}, possibly reading kept case attributes. One resource per case, no preemption; the case leaves at completion.
- **Decisions:** assignment only, x(c, r) for a waiting case c and an idle authorized r. Mom = "some waiting case has an idle authorized resource"; Con = one case per resource, one resource per case. Sequential decisions, no ⊥ (D-016; ⊥ as an option, all results with or without it). Information per D-013 / D-018.
- **Objective:** accrual E ∫₀^H e^{−βu} Σ_c w_{κ(c)} du over cases in the system (flow time: w ≡ 1).
- **Queues:** unbounded (D-010); K-truncation (R7) only for counts.
- **Durations:** independent non-atomic laws; exponential ones are where R3 applies; phase-type ones are where R3b applies.

**Out of scope (each stated in the paper with its reason):** several tasks in sequence, gateways (XOR/AND), loops, scheduling and routing decisions, uncontrolled tasks, waits (these belong to scope (A)/(A+), research/scope/C-44_scope_risk_llm.md §4); atoms in durations; terminal objectives; joint decisions; multi-resource tasks and batching (BPMN+OPT p. 12–13).

## 2. Context: what is already done

The Fig. 2 Level 1 theory is complete and checked; this plan lifts it from one model to 𝔐_F2. Overview: docs/outputs/fig2_level1_walkthrough.tex (plain language); scope analysis and risk register: research/scope/C-44_scope_risk_llm.md (§3 table "general vs model-specific", §5 formal sketch, §6 risks K1–K14). Full statements live in each proof's `main.tex`; read `summary.tex` first.

| Result (checked) | Label | What carries over to 𝔐_F2 |
|---|---|---|
| Exactness of R1–R4, exponential Fig. 2 | `c01:thm:main`, `c01:lem:lump` (L0–L5) | The lumpability lemma is already model-free (kernel-level hypotheses). The rest is per model. |
| Policy preservation, any horizon/discount | `c02:thm:main`, `c02:lem:charac`, `c02:lem:lift` | Proof uses only conditional exactness; assumption B1 (= C-01) must be replaced by the class theorem. |
| R3 on elapsed time, any non-atomic laws; latency of residuals | `c03:thm:r3`, `c03:prop:ground`, `c03:prop:latent`, `c03:lem:race`, `c03:lem:memo`, `c03:cor:info` | Race, memorylessness and info corollary are general; ground kernel and latency are stated for Fig. 2 but the argument has no Fig. 2-specific step except the event list. |
| R3b phase-type | `c04:thm:r3b`, `c04:prop:markov`, `c04:prop:obs` | PH-generic argument, Fig. 2 statement; caveat D-017. |
| R2 with identity-bound actions, any non-atomic laws | `c05:thm:f2`, `c05:thm:sym` (S0–S7), `c05:prop:f2pool`, `c05:prop:con2` | `c05:thm:sym` is general; (S6) kernel equivariance checked only for Fig. 2. |
| Policy information | `c31:thm:main`, `c31:lem:det` | In 𝔐_F2 every task start is a policy action, so the C-31 argument should lift (risk K7 does not arise). |
| Paper's (n_P1, n_P2, I) not exact | `c33:thm:main` | Witness construction generalizes to "ptime depends on κ for some r". |
| Counts 324 / 291 / 142 (K = 5) | `c01:cor:count`; scripts/count_states_fig2.py; experiments/results/rq1_state_counts_fig2.json | Script is Fig. 2-specific. |
| Decisions fixing semantics | D-009, D-010, D-011, D-013, D-015, D-016, D-017, D-018 | Reused unchanged. |

Estimated: ≈ 60 % of the mathematics exists; what is missing is the class definition, the class-level ground kernel, general (S6), composition, and instance tests.

## 3. What is left

Order = dependency order. Each item lists: **Read** (files to pass to /proof-writer), **Deliverable**, **Test**, **Done when**.

- [x] **G1-01 · Class 𝔐_F2 and its ground SMDP.** Define 𝔐_F2 formally (§1): annotations, configuration space (kept/deleted coordinates, elapsed times, no residuals), events (arrivals per stream, completions per busy resource), urgent/same-time semantics (D-016), one SMDP step, admissible policies (c03:as:obs form), initial condition (c03:as:init form), accrual reward. Prove the ground theorem: belief invariant (residuals given the observed history are independent with laws F^{[a]}), controlled kernel P_M(· | x, a), finitely many transitions in bounded time, and latency of residuals (generalize `c03:prop:ground`, `c03:prop:latent`). Add the shared class notation to research/proofs/macros.tex (P2).
  - Read: C-03 main.tex (§§ assumptions, model, `c03:prop:ground`, `c03:prop:latent`), C-01 `c01:def:step`, D-010, D-013, D-016, BPMN OPT.pdf Def. 1–3 (p. 6–11), this file §1.
  - Test: instantiate the definition on Fig. 2 and check, symbol by symbol, that it equals C-03's `c03:def:config` / `c03:def:step` (table in the proof); one instance with 3 classes, 3 resources, 2 arrival streams written out.
  - Done when: proof folder checked; the Fig. 2 instance table is in main.tex.
  - Done 2026-11-19. Evidence: research/proofs/G1-01_class_ground_smdp/main.tex (Status: checked; g101:thm:ground, g101:prop:latent, g101:lem:accrual) + PROOF_AUDIT.md (4 Codex calls, xhigh, PASS) + summary.tex. Test: Fig. 2 table (§6) equals C-03 symbol by symbol; 3-class/3-resource/2-stream instance (§7) written out, numbers confirmed by both reviewers. Shared notation added to research/proofs/macros.tex (\MF, \Kc, \Rs, \Js, uth, 
w); all other proofs still compile.

- [x] **G1-02 · R1 on 𝔐_F2: relevance slicing.** Define Reads(M): case attributes read by ptime selectors, auth, Mom, Con or w (in 𝔐_F2 there are no updates or guards, so no fixpoint is needed; say so and point to scope (A+) for the fixpoint). Prove: ξ ∉ Reads(M) ⇒ deleting ξ is exact (L0–L5 of `c01:lem:lump`, or C-03's K1–K3). Give the incompleteness example (an attribute read only through a condition that never changes the outcome).
  - Read: G1-01 main.tex, `c01:lem:lump`, `c03:lem:lump`, abstraction_rules.md R1.
  - Test: Fig. 2 instance: ξ (unread attribute) deleted, matches C-01's R1 step.
  - Done when: checked.
  - Done 2026-11-19. Evidence: research/proofs/G1-02_r1_relevance_slicing/main.tex (Status: checked; g102:thm:r1, g102:lem:image, g102:lem:lump, g102:prop:incomplete) + PROOF_AUDIT.md (4 Codex calls, gpt-6-astra xhigh, appliedCaps multi_agent off; round 1 2×WARN, 0 FATAL/CRITICAL; round 2 WARN; diff-only PASS) + summary.tex. Test: Fig. 2 with Λ_{o,k}=∅ gives Reads=∅ and ψ_R1 = C-01's ψ_1 with g^(1)=id (§ g102:sec:fig2; reviewer B confirmed the reduced exponential kernel equals C-01's). Read sets are presentation data (Reads(M;𝔞)); reduced model stays in 𝔐_F2. Open: (A+) fixpoint and reachable-set refinement → C-44.

- [x] **G1-03 · R2 on 𝔐_F2: exchangeable resources and counted cases.** Partition resources into classes with equal auth and equal ptime per κ (and per kept attribute value); define φ_R2 = (waiting counts per (κ, kept attributes), per resource class the multiset of busy statuses (κ, elapsed time) and the idle count), action labels (κ, resource class), and the transportation form of Con (generalize `c05:prop:con2`). Prove (S0)–(S7) of `c05:thm:sym` for the class, in particular (S6) kernel equivariance once for 𝔐_F2 by the relabelling coupling of draws (C-05 `rem:inspect`). Pooling (`c05:prop:f2pool`) becomes the case of a class with > 1 resource. Lane order: show 𝔐_F2 has no order-dependent selection (all starts are decisions), so the C-05 R3-01 issue does not arise, or keep the order as a label.
  - Read: C-05 main.tex (§§ hom, f2, sym), G1-01, G1-02, D-009, risk K3/K4 in the scope brief.
  - Test: Fig. 2 instance gives `c05:def:f2abs`; a 3-resource instance with two exchangeable resources gives the pooled form.
  - Done when: checked.
  - Done 2026-11-20. Evidence: research/proofs/G1-03_r2_exchangeable_resources/main.tex (Status: checked @ ea202b2; g103:thm:r2, g103:prop:sym, g103:prop:con, g103:lem:inv, g103:lem:meas, g103:lem:lumpY) + PROOF_AUDIT.md (4 Codex calls, gpt-6-astra: pass A xhigh, pass B / round 2 / diff-only medium, appliedCaps multi_agent off; plus Opus high review per the user; diff-only PASS) + summary.tex. Test: singleton classes on Fig. 2 give C-05's ψ12 (= φ_R2 ∘ ψ_R1, (K1)–(K3) composed); pooled oncologists give the pooled form with ages (C-05's φ^P after age deletion; start-action masks agree on decision states); 3-resource instance with {r1,r2} exchangeable worked out. Deviations: ages kept (deleting them is R4, G1-05); (S6) from the kernel identity, not the pathwise coupling. Results on the invariant authorized set Y°_au; kernel equality needed on authorized pairs only.

- [x] **G1-04 · R3 and R3b on 𝔐_F2.** R3: for every exponential family (arrival stream or (resource class, κ) service), deleting its elapsed time after R1–R2 is exact, whatever the other non-atomic laws (lift `c03:thm:r3`). R3b: on the phase-augmented model, keep phases, delete elapsed times (lift `c04:thm:r3b`); state the D-017 caveat and the history-only belief (`c04:prop:obs`).
  - Read: C-03 `c03:thm:r3`, `c03:prop:counter`; C-04 main.tex; D-017; G1-01, G1-03.
  - Test: Fig. 2 all-exponential gives C-01's φ after R3; simpn's Fig. 2 (only arrivals exponential) gives C-05's φ; Erlang instance matches `c04:cor:count`.
  - Done when: checked.
  - Done 2026-11-20. Evidence: research/proofs/G1-04_r3_r3b_class/main.tex (Status: checked; g104:thm:r3, g104:cor:info, g104:prop:counter, g104:prop:markov, g104:thm:r3b, g104:prop:obs, g104:rem:d017) + PROOF_AUDIT.md (4 Codex calls, gpt-6-astra medium, appliedCaps multi_agent off; round 1 pass A WARN, pass B FAIL with 2 CRITICAL (domain of admissibility for unauthorized pairs; race-lemma independence) + 5 MAJOR + 1 MINOR, all fixed; round 2 WARN (full-history regeneration) fixed; diff-only PASS; Opus review not triggered) + summary.tex. Test: Fig. 2 all-exponential gives C-01's φ after the age deletion (via φ₃∘ψ_R1 on C-03's model); simpn's Fig. 2 gives C-05's φ with 𝔛 = {A}; Erlang instance gives C-04's φ_PH, count 36·76·184 = 503,424 = c04:cor:count (and the c04 results JSON); 3-resource instance: Exp(ν) and arrival elapsed times deleted, deleting r₃'s U(1,3) elapsed time shown not exact. Deviations: ages kept (R4, G1-05); R3b requires equal representations within a class, not only equal laws. Local copies of G1-03 macros in main.tex (move to macros.tex at G1 migration, P2).

- [x] **G1-05 · R4, composition, and the main theorem.** R4: for accrual w reading only κ, deleting arrival times is exact (lift `c01:lem:r4`; the lump-sum counterexample `c01:rem:lump` as the reason terminal objectives are excluded). Lemma C (composition of exact abstractions) and Lemma S (each rule's precondition, checked on M, holds on the reduced model) for the order R1 → R2 → R3/R3b → R4. Main theorem: exactness of φ for every M ∈ 𝔐_F2 passing the preconditions, conditionally on the observed history.
  - Read: G1-01–G1-04 main.tex, `c01:thm:main`, `c01:lem:r4`, `c01:rem:lump`, scope brief §5.4.
  - Test: Fig. 2 corollary restates `c01:thm:main` exactly; check that no other order is claimed.
  - Done when: checked.
  - Done 2026-11-20. Evidence: research/proofs/G1-05_r4_composition_main/main.tex (Status: checked @ 2010c76; g105:thm:r4, g105:lem:compK, g105:lem:compM, g105:lem:S, g105:thm:main, g105:thm:mainph, g105:cor:fig2, g105:rem:order) + PROOF_AUDIT.md (3 Codex calls, gpt-6-astra medium, appliedCaps multi_agent off; round 1 pass A and pass B FAIL (local): 2 CRITICAL on the PH route (init hypotheses of g104:thm:r3b for M^R; noop branch, already in file) + 2 MAJOR (Lemma S(b) only for fibre-saturated deletion sets; history-only remark needs g104:as:init(c)) + 1 MINOR, all fixed; round 2 PASS; no diff-only call needed; Opus review not triggered) + summary.tex. Test: Fig. 2 corollary gives c01:thm:main for j=1..4 (maps, labels, masks via explicit bijections; conditional form via c01:prop:ground), reviewer B confirmed the exact restatement; only orders R1→R2→R3→R4 and R1→(R2+R3b)→R4 are claimed (g105:rem:order). Also re-derives C-05's φ and φ^P on simpn's Fig. 2. Deviations: Lemma S(b) restricted to fibre-saturated deletion sets; PH route adds g105:as:phR (representations read only Reads(M)) and proves R1 on the phase-augmented model (g105:lem:r1ph).

- [x] **G1-06 · Policy preservation and policy information for the class.** Restate `c02:thm:main` with B1 replaced by G1-05's theorem (every H ∈ (0, ∞], β ≥ 0, clipped objective (a) of D-015, simpn's convention (b)); restate `c03:cor:info` and lift `c31:thm:main`: clock + object valuation + action log determine φ and the labels on 𝔐_F2 (elapsed service time = clock − time of last assignment to r).
  - Read: C-02 main.tex (assumptions, `c02:lem:charac`, `c02:lem:lift`, `c02:cor:flow`, `c02:cor:simpn`), C-31 main.tex, D-015, D-018, G1-05.
  - Test: Fig. 2 instance gives `c02:cor:flow` and `c31:thm:main`.
  - Done when: checked.
  - Done 2026-11-20. Evidence: research/proofs/G1-06_policy_preservation_information/main.tex (Status: checked @ 8db9146; g106:thm:main, g106:cor:flow, g106:cor:simpn, g106:cor:phi, g106:thm:info, g106:cor:opt, g106:lem:reduce, g106:cor:testc02, g106:cor:testc31) + PROOF_AUDIT.md (4 Codex calls, gpt-6-astra medium, appliedCaps multi_agent off; round 1 pass A and pass B FAIL as stated, 0 FATAL/CRITICAL: Claim (A) overstated for (K)-only maps (labels must be jointly Borel, g106:rem:K4), F-based lift not total on records, Lemma reduce not written out, plus 2 test-coverage MAJORs and 2 MINORs, all fixed; round 2 WARN (recursion in Lemma reduce only a.s.) fixed; diff-only PASS; Opus review not triggered) + summary.tex. Test: Fig. 2 exponential gives c02:cor:flow and c02:cor:simpn for j=1..4 with C-02's bounds (g106:cor:testc02); Fig. 2 gives c31:thm:main for every exponential-family set 𝔛∋A and c31:cor:opt (g106:cor:testc31(i),(ii)); new: F-based policies are optimal for J_{H,β} on simpn's uniform Fig. 2, the item C-31 left open (g106:cor:testc31(iii)). Deviations: generic theorem for any map satisfying I3 = (K) + jointly Borel labels + Borel selector; information part needs every arrival stream exponential and deleted (kept streams: g106:rem:stream, C-44) and adds an initial elapsed-service record (empty under the empty start, so D-018's information there); claims for φ^(3), φ^(4) only (φ^(1), φ^(2) keep stream elapsed times); PH route not covered (g106:rem:ph).

- [x] **G1-07 · Necessity: when the idle-set state fails.** Generalize `c33:thm:main`: for M ∈ 𝔐_F2, if some resource r has F_{r,κ} ≠ F_{r,κ'} for two authorized classes, no abstraction keeping only waiting counts and the idle set (or idle count) is exact, for any surjective state-dependent action labels; conversely, if every r's law is the same for all κ, the type of the served case can be dropped (exact). This gives the paper's precise statement "R2 must keep the class being served exactly when durations depend on it".
  - Read: C-33 main.tex, G1-03, G1-05.
  - Test: Fig. 2 numbers 16/19 vs 5/6 and 2/3 vs 5/8 recovered (experiments/results/proofs/c33_paper_abstraction_not_exact.json).
  - Done when: checked; numbers via results JSON (P4).
  - Done 2026-11-20. Evidence: research/proofs/G1-07_necessity_served_class/main.tex (Status: checked @ bcacaac; g107:thm:nec, g107:thm:suff, g107:prop:one, g107:thm:main, g107:cor:pipe, g107:cor:fig2, g107:lem:epoch, g107:lem:sep, g107:lem:prod, g107:lem:shift, g107:lem:DK) + PROOF_AUDIT.md (4 Codex calls, gpt-6-astra medium, appliedCaps multi_agent off; round 1 pass A WARN (A1 CRITICAL-by-taxonomy: v_ρ undefined for classes authorized for nothing; A2 empty family in lem:prod), pass B FAIL as written on scope (B-01 checklist sentence omits weights and the one-resource exception; B-02 "keep" vs "cannot discard all"; B-03 paper's counts are waiting counts; B-05, B-06), all fixed; round 2 PASS; diff-only PASS; Opus review not triggered) + summary.tex. Test: Fig. 2 witness = C-33's x_j; 16/19 vs 5/6, 2/3 vs 5/8, mean τ 15/8 vs 2, 10/3 vs 15/4 recomputed from g107:lem:epoch, equal to c33 JSON, stored in experiments/results/proofs/g107_necessity_served_class.json (\resProofsGOneZeroSeven… macros). Deviations: precise statement is an iff per resource: an exact map blind at r exists iff (H_r) (same ptime kernels at every attribute **and** same weights across r's authorized classes) or r is the only working resource; covers every blind map (not only waiting counts + idle set), separation by holding-time / (τ,R) laws, so C-33's next-state-only strengthening is not lifted; necessity on all authorized admissible configurations (on-path for blind maps open, C-44). New: with type-independent rates the paper's (n_P1, n_P2, I) is exact on Fig. 2 (C-33's open degenerate case). Open (C-44): on-path version, merging classes with equal kernels and weights, PH route.

- [ ] **G1-08 · Counts and an empirical exactness test.** Closed-form count of φ at cap K for 𝔐_F2 (exponential case: Π_κ (K+1) × Π_classes (number of multisets of statuses)), and a general enumerator replacing scripts/count_states_fig2.py (Cartesian / reachable / decision, with and without ⊥). Empirical test on Fig. 2 and on one non-trivial instance (e.g. 3 classes, 3 resources with 2 exchangeable): pick pairs of ground states with equal φ, simulate the next (φ', τ, R) from each (Monte Carlo, ≥ 10⁵ runs), and check equality within CI; one negative pair (G1-07) must differ.
  - Read: scripts/count_states_fig2.py, experiments/results/README.md, G1-05, G1-07.
  - Test: reproduces 324 / 291 / 142 (and 175) and asserts equality with experiments/results/proofs/c01_level1_exactness.json; results JSON per run; `python scripts/make_results_tex.py`.
  - Done when: scripts and JSONs exist, macros generated, counts in the proof's corollary match.

- [ ] **G1-09 · General walkthrough document.** Write docs/outputs/level1_general_walkthrough.tex, the general version of docs/outputs/fig2_level1_walkthrough.tex: same structure (summary, the model class, the method and rule table with preconditions stated on annotations, walkthrough, why the rules are exact, key results, scope), stated for any M ∈ 𝔐_F2, with Fig. 2 as the running example in every section (each general step followed by "on Fig. 2: …"), plus the second instance from G1-08. Only checked results; numbers from the results JSONs; a "where each statement comes from" table pointing to the G1 proof folders. Compiles with pdflatex.
  - Read: docs/outputs/fig2_level1_walkthrough.tex, summary.tex of G1-01–G1-07, G1-08 JSONs.
  - Test: compiles twice without warnings about undefined references; every theorem cited is `Status: checked`; every number traceable to a JSON.
  - Done when: PDF built and the user has read it.

**After G1-09:** add one progress note to C-44 in research/checklist.md pointing to this file (no G1 items copied there).
