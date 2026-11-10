# PROOF_AUDIT — C-05 (R2 with identity-bound actions)

Target: research/proofs/C-05_r2_identity_bound_actions/main.tex (draft by /proof-writer, S7, 2026-11-08).
Reviewer route (D-012): backend codex, tool `mcp__codex__codex`, model `gpt-6-astra`, `model_reasoning_effort: xhigh`, `features.shell_tool: false`, sandbox `read-only`, all material pasted inline (full proof; C-03 E1–E6, Defs resid/config/dyn/kappa/step, Lemma memo, Lemma lump with proof, Prop ground(b), Thm r3 (K1) step; C-01 Def abstractions/actions, Remarks; C-02 lift input; D-009, D-011, D-013; R1, R2; BPMN+OPT Fig. 1 annotations, Sec. 3.2, Sec. 4.1; simpn @8776bf0 excerpts of fig1_problem.json, bpmnopt_builder.py, smdp_env.py, simulator.py, prototypes.py). RENDER_HTML = false.
Effort that actually ran: appliedCaps = "features.multi_agent forced false" on every call (effort xhigh as requested; no effort cap reported). Exact runtime model ID not exposed by the bridge.
Phase 0.5: PROOF_SKELETON.md built by the executor sequentially (Tier 3); coverage_complete = true (source units only).
Round-1 input sha256: aa1c7cd0b5921c35d36280c3f2bb13c9e2c69540261caa4fc9f421901ff54f86.

## Round 1 (2 fresh calls, same checklist A–H)

- Pass A (Groups A+B), threadId 01a1ba38-e602-7a82-9c46-f2f51144a10f. Verdict FAIL: PA-01 (INVALID/LOCAL), PA-02 (UNJUSTIFIED/GLOBAL), PA-03 (UNJUSTIFIED/GLOBAL), PA-04 (INVALID/LOCAL), PA-05 (OVERSTATED/LOCAL), PA-06 (UNDERSTATED/LOCAL), PA-07 (UNCLEAR/LOCAL). Reviewer: Fig. 2 quotient, residual kernel, post-action commutation and policy-conditioned conclusion "substantially sound"; pooling, joint Con mask, thm:sym's (H1)–(H3) proof, Fig. 1 combinatorics "sound" under their hypotheses.
- Pass B (Groups C+D), threadId 01a1ba4d-8704-7401-b9d3-cf5a424a6ff9. Verdict FAIL: PB-01 (INVALID/GLOBAL), PB-02 (INVALID/GLOBAL), PB-03 (INVALID/LOCAL), PB-04 (OVERSTATED/LOCAL), PB-05 (UNDERSTATED/LOCAL), PB-06 (UNJUSTIFIED/LOCAL), PB-07 (INVALID/LOCAL), PB-08 = PA-01, PB-09 = PA-02, PB-10 (INVALID/LOCAL), PB-11 (OVERSTATED/LOCAL), PB-12 (UNDERSTATED/LOCAL), PB-13 (UNCLEAR/LOCAL), PB-14 (UNCLEAR/COSMETIC). Reviewer: "The core Fig. 2 reduction is substantially sound, with localized repairs."

### Merged issue list

| Id | Source | Severity | Status / impact | Category | Location | Issue |
|---|---|---|---|---|---|---|
| M1 | PB-01 | FATAL | INVALID / GLOBAL | REFERENCE_MISMATCH | M1, F2, thm:f1 | simpn's step reads `clock > horizon` (480); the counted state had no time, so F2 cannot hold for the literal simulator. Counterexample (verified): wb patient + idle lab2 at t = 0 vs t = 479. |
| M2 | PB-02 | FATAL | INVALID / GLOBAL | REFERENCE_MISMATCH | M1 phases, prop:f1mask, prop:neces | simpn's 10⁻⁹ tolerances (`_token_available`, `_fire_pending` filter) are not M1's exact-time rules. Counterexamples (verified): sch(δ) with δ < 10⁻⁹ is assignable; an arrival within 10⁻⁹ fires in the drain. |
| M3 | PA-02 = PB-09 | CRITICAL | UNJUSTIFIED / GLOBAL | QUANTIFIER_ERROR | F1, lem:f1inv, prop:f1mask, thm:f1 (S2),(S3) | F1 and the lemmas were stated at decision configurations only, while (S2),(S3) quantify over the whole configuration space, which was not defined. |
| M4 | PA-03 | CRITICAL | UNJUSTIFIED / GLOBAL | REGULARITY_GAP | def:f1prof, def:f1lab, thm:f1 (S7) | Image φ₁(𝒴) not shown Borel; canonical section not shown to land in the ground domain. Counterexample (verified, literal unrestricted domain): z = δ_arr + 3δ_{par(ex(Onc,0),dd)} needs 3 oncologists. |
| M5 | PA-01 = PB-08 | CRITICAL | INVALID / LOCAL | LOGICAL_GAP | thm:sym | (S1)–(S7) do not force ℓ(x,⊥)=⊥ ⇔ a=⊥, required by def:hom. Counterexample (verified): one-state model with ℓ swapping a and ⊥. |
| M6 | PB-07 | CRITICAL | INVALID / LOCAL | INSUFFICIENT_ASSUMPTION | def:f2pool, prop:f2pool | Pooled mask omitted ⊥ although E4 allows it. |
| M7 | PB-03 | CRITICAL | INVALID / LOCAL | REFERENCE_MISMATCH | M1 reward, rem:tokens | `step` charges the first interval at n_before (count before the action and the drain). Counterexample (verified): dn patient discharged in the drain, 21 vs 20 tokens. |
| M8 | PB-10 (+ PA-04 wording) | CRITICAL | INVALID / LOCAL | DIMENSION_TRACKING | prop:neces | "all other resources idle" contradicts dp(r′,σ′) (r′ busy). |
| M9 | PA-04 | rejected | — | — | prop:neces | Claimed `_fire_pending` lets `bindings()` advance the clock. The executor's excerpt in pass A omitted the line `problem.clock = saved_clock`; verbatim code (smdp_env.py lines 124–134, re-read 2026-11-08) restores the clock before breaking. Pass B, given the verbatim code, did not repeat it. The 10⁻⁹-tolerance part is real and is M2. |
| M10 | PB-06 | MAJOR | UNJUSTIFIED / LOCAL | REFERENCE_MISMATCH | §3 "Ground actions" | Value-0 valuation identified with ⊥; different semantics (paper: Mom re-evaluated, another decision at the same time; ⊥ waits for an event). |
| M11 | PB-04 | MINOR | OVERSTATED / LOCAL | REFERENCE_MISMATCH | M1 transient phases | "checks after every single firing" true only for the advance loop; the drain runs before the check; pi(std/int) not seen at decision epochs. |
| M12 | PB-05 | MINOR | UNDERSTATED / LOCAL | INSUFFICIENT_ASSUMPTION | F1(b), rem:inspect | 200-firing cap can leave a live pending assignment (verified on an initialized marking with 201 dn patients). |
| M13 | PA-05 | MINOR | OVERSTATED / LOCAL | REGULARITY_GAP | after def:hom, end of thm:f2 proof | (K3) does not include joint measurability of (x,a) ↦ g_x(a). |
| M14 | PA-06, PB-14 | MINOR | UNDERSTATED / LOCAL; UNCLEAR / COSMETIC | REGULARITY_GAP; DIMENSION_TRACKING | prop:f2pool | h must depend on z, not only (β,b); β clashes with the discount rate. |
| M15 | PA-07, PB-13 | MINOR | UNCLEAR / LOCAL | DIMENSION_TRACKING | prop:con2 | I undefined; post-decision b_o must be (k,η(0)); pooled aggregate is integer, not binary. |
| M16 | PB-11 | MINOR | OVERSTATED / LOCAL | SCOPE_OVERCLAIM | rem:simpnlabels | "(H2) fails for any pooled φ" too broad. |
| M17 | PB-12 | MINOR | UNDERSTATED / LOCAL | REFERENCE_MISMATCH | rem:paperf1 | Missing discrepancies: paper's Bloodwork U(5,15) for both labs (one pool of 2), arrivals exp(10) vs mean 6, appointment guard == vs >=. |
| M18 | PA (definitions) | MINOR | UNCLEAR / COSMETIC | DIMENSION_TRACKING | def:f1prof, def:f1lab | D used for drug branch and deleted set; task aliases Drug/Std/Int undeclared; masks outside M̄ unstated. |

### Phase 1.5: counterexample red team (executor)
- Fig. 2 (thm:f2, prop:f2pool): tried tied atoms (two waiting patients with equal (k,α)), both oncologists idle, immediate epochs, ⊥, both busy oncologists with equal atoms in the pooled case. No counterexample; both passes agree.
- prop:con2: tried n_k = 0, |I| = 0, two same-type assignments in the pooled case. No counterexample (PB-13 is a definition gap).
- Fig. 1 complete invariant: tried a case referencing an oncologist and a pharmacist at once, identical profiles with distinct references, labs. No counterexample on a domain satisfying Def. f1conf(a).
- Verified counterexamples from the reviewers: M1 (horizon), M2 (tolerance), M4 (capacity, literal domain), M5 (⊥), M7 (stale count), M12 (cap). All are against the M1-vs-simpn reading or the general theorem's hypothesis list; none against the Fig. 2 theorem.

## Fixes (round 1 → round-2 input)

### Fix 1 (M1, FATAL) — STRENGTHEN_ASSUMPTION (state augmented)
BEFORE: φ₁ was a counting measure of profiles; F2 described simpn's step including its horizon. WHY WRONG: the horizon stop reads absolute time. AFTER: M1 idealization (I3): the configuration carries the current time t; φ₁(y) = (t, Σδ_prof); isomorphisms exist only between configurations with the same t; Remark inspect adds "Horizon stop: reads t, preserved". Text notes t can be dropped without a horizon.

### Fix 2 (M2, FATAL) — WEAKEN_CLAIM (statement restricted to an explicit idealization)
AFTER: M1 is defined as simpn's environment under (I1) exact time (tolerance 0), (I2) no 200-firing cap, (I3) time in the state, (I4) inert pending assignments dropped. Status (ii), Assumption F2, Open risks and the remark after prop:neces state that simpn conforms only up to these; prop:neces is stated for M1 and the 10⁻⁹ arrival event (probability 1 − e^{−10⁻⁹/6}) is named.

### Fix 3 (M3, CRITICAL) — ADD_DERIVATION
AFTER: new Definition def:f1conf: configuration space 𝒴₁ (time, cases with phases and data, e, resource stamps, counter) with (a) single references / idle iff unreferenced, (b) no case–case references, (c) elapsed times below the support's upper end, (d) no pending assignment; 𝒴₁ standard Borel; Mom₁ = {A(y) ≠ ∅}. Lemma f1inv and Prop f1mask now hold for every y ∈ 𝒴₁; Mom₁ = φ₁⁻¹(M̄₁) on all of 𝒴₁. Old F1 replaced by Assumption F1 = closure of 𝒴₁ under M1's step (with the code reading).

### Fix 4 (M4, CRITICAL) — ADD_DERIVATION
AFTER: 𝒵₁ defined with capacity bounds (labs ≤ 1, Onc ≤ 2, Ph ≤ 6, Ch ≤ 20) and admissible coordinates; Lemma f1inv(i): φ₁(𝒴₁) = 𝒵₁, Borel. The canonical section in thm:f1 now checks Def. f1conf(a)–(d) (capacities give enough resources; coordinates copied; no pending; start and time stamps set to t).

### Fix 5 (M5, CRITICAL) — STRENGTHEN_ASSUMPTION
AFTER: thm:sym has (S0) (postpone preservation); proof cites it. Fig. 1 discharges (S0) vacuously (no ⊥).

### Fix 6 (M6, CRITICAL) — ADD_DERIVATION
AFTER: def:f2pool masks "plus ⊥ if the model allows it"; proof adds g(⊥)=⊥, Δ̄(z,⊥)=z.

### Fix 7 (M7, CRITICAL) — ADD_DERIVATION
AFTER: M1 "Reward" item describes n_before, the stale first interval and the horizon charge; Remark inspect row "Reward" notes n_before is a function of φ₁(x); Remark tokens and Corrections record it (C-30).

### Fix 8 (M8, CRITICAL) — ADD_DERIVATION (witness corrected)
AFTER: prop:neces: "r′ is busy with c₂'s drug preparation, and every other resource is idle"; σ′ ∈ [0,40); proof adds why no automatic binding fires at t (residuals have no atoms) and that the drain restores the clock.

### Fix 9 (M10, MAJOR) — WEAKEN_CLAIM
AFTER: §3 analyses value-1 assignments only; value-0 is not an action; ⊥ is a separate C-01/C-03 modelling option. Corrections item added.

### Fixes 10–16 (MINOR)
M11: "When phases are seen" item separates drain and advance; pi(std/int) not seen at decision epochs. M12: (I2) and Open risks. M13: §3 text corrected; thm:f2 proof adds joint measurability on countable slices; prop:f2pool cites it. M14: busy measure renamed 𝖡 (|𝖡| its mass); h(z,b,ds,C). M15: prop:con2 defines C_W(x), I(x), b′_o formula, pooled integer image and busy-measure update. M16: rem:simpnlabels restricted to φ₁, with the note that both simpn levels merge a₁, a₂. M17: rem:paperf1 (b), (c) added; Corrections updated. M18: deleted set renamed Del; aliases declared; masks empty outside M̄.

Compile check: clean (17 pages, no errors or undefined references). Round-2 input sha256: b449add11da018e5c7fc8345d15bebb5cda575a5eb04cbdc7d0d5f692a8d6d09.

## Round 2 (1 fresh call: fix re-review + Phase 3.5, not blind per D-012)

threadId 01a1ba67-3437-79c0-a1a7-0c0a6712e2ee, appliedCaps "features.multi_agent forced false". Raw verdict FAIL. Reviewer: "No original FATAL issue remains open, but a verified CRITICAL issue remains: N1."

Closure of round-1 issues (reviewer's table): M1–M8 CLOSED (each re-derived independently; e.g. M4 "the former counterexample with three simultaneous oncologist slots is excluded by busy_Onc ≤ 2"; M8 "the revised immediate-step example is sound"); M9 rejection accepted ("The restored-clock line defeats the original 'probing advances the returned clock' argument"); M10–M15, M17, M18 CLOSED; M16 PARTIAL (see N4). Statement–conclusion match confirmed for thm:f2, prop:f2pool, prop:con2, thm:sym; for lem:f1inv, prop:f1mask under the readiness reading (N2); thm:f1's abstract deduction sound, concrete model blocked by N1.

| Id | Severity | Status / impact | Location | Issue | Executor fix (after round 2, not re-reviewed) |
|---|---|---|---|---|---|
| N1 | CRITICAL | INVALID / GLOBAL (Fig. 1) | M1 "Reward", F2, thm:f1 | Reviewer: the horizon accounting can give R > 0: (i) crossing at 479+u charged 1·u + 2(480−479−u) = 2−u < 0; (ii) a start at t = 481 adds 1·(480−481). | (i) comes from the executor's abridged excerpt: verbatim `_advance_to_decision_epoch_with_cost` (smdp_env.py lines 136–172, re-read 2026-11-08) has a second check `if problem.clock > self.horizon: done; return` right after each firing, so the crossing interval is charged in full at the pre-firing count and there is no overshoot subtraction; the top-of-loop subtraction runs only if the clock exceeds 480 on entry. The M1 text "charges up to 480" was wrong and is replaced by the verbatim behaviour. (ii) is real: 𝒴₁ and 𝒵₁ now require t ∈ [0,480]; F1 states X′ has t ≤ 480; F2 states R ∈ [−∞,0]. |
| N2 | MAJOR | UNCLEAR / GLOBAL if admitted | def:f1conf(a) | Idle resource stamps not required ≤ t (candidate: chair stamps 10 vs 0 at t = 0). | New def:f1conf(e): available case tokens and idle resource tokens have stamps ≤ t; only sch(δ) tokens are timed in the future; lem:f1inv(iii) cites (a),(e); F1 code reading covers (e); section sets stamps to t. |
| N3 | MINOR | UNCLEAR / LOCAL | def:hom etc. | φ(†) not declared. | def:hom: every abstraction extended by † ↦ †, target 𝒵 ⊔ {†} (reviewer's wording). |
| N4 | MINOR | OVERSTATED / LOCAL | rem:simpnlabels | Parenthetical exceeds prop:neces. | Replaced by the reviewer's sentence ("Any refinement of φ₁ that additionally retains resource identities still fails (H3)…"). |
| N5 | MINOR | OVERSTATED / LOCAL | Corrections | Joint-state necessity read as proved. (The "only the chair choice has a decision" sentence was in the executor's condensed paste, not in main.tex, which says "the other discrepancies have no decision yet".) | Corrections: "The abstraction constructed here counts cases by their joint state …; that this is sufficient is thm:f1 (under F1, F2); that per-place counting is not exact is not proved." |

Compile check: clean (18 pages, no errors or undefined references). Final main.tex sha256: 9f168ebc5cf1bb658a3565b72287c5b1e3ab38326b223539f83507f296369016.

## Round 3 (1 fresh call, user's OK 2026-11-08 "Yes, run round 3"; fix re-review + Phase 3.5, not blind)

threadId 01a1bc4f-2a64-7993-96eb-aebc73dd2fc6, model gpt-6-astra, effort xhigh, sandbox read-only, shell_tool false, all material inline (full main.tex sha256 9f168ebc…, verbatim `reset`, `step`, `_fire_pending`, `_advance_to_decision_epoch_with_cost`, `_token_available`, `count_patients_in_system`, scheduling note; D-009, D-013, R2 excerpts; round-2 findings and the executor's responses). appliedCaps "features.multi_agent forced false". Raw verdict **PASS** ("for the acceptance gate's explicitly conditional theorem").

Closure: N1 CLOSED (reviewer traced the verbatim code: from t ≤ 480 the top-of-loop branch is unreachable, every charged term is prev_n·(nonnegative length); landing exactly at 480 gives a decision at t = 480, which Y₁ and Z₁ include; t = 481 still gives R = +1 but is outside the domain; positive tolerances break it, hence I1). N2 CLOSED (d = 0 gives wb with stamp t, not sch(0); (e) is preserved and Borel; the canonical section realizes every (t,z), including t = 480). N3, N4, N5 CLOSED. Reviewer's executed checks (isolated harnesses, not a SimPN install): 61,082 scripted advance traces, 6,002 constructed configurations, prop:neces at σ′ ∈ {0, 20, 39.999999}; no failure.

| Id | Severity | Status / impact | Location | Issue | Executor action (after round 3, not re-reviewed) |
|---|---|---|---|---|---|
| R3-01 | MAJOR | UNJUSTIFIED / LOCAL | Remark inspect "first binding"; F2 | Observation's chair is chosen by simpn's timestamp order, a deleted field. Candidate: c ∈ w(std), o ∈ wo, all chairs idle, x and x′ differ only by swapping the stamps of ch1, ch2; a = as(Std,c,ch1): Pr(τ=0) = ½ from x, 0 from x′. Reviewer flagged it as a candidate pending the binding-enumeration code. | **Verified against the code:** `SimProblem.event_bindings` (simulator.py 1127–1163) returns one binding per event, the first combination in a BFS (`bfs`, 1086–) over markings sorted by `token.time` (SimVar default priority, `_sorted_by_time = True`; the builder sets no priority); `PRIORITY_QUEUE_BINDING` chooses uniformly between events. So the counterexample is real, and F2 as stated in the round-3 input was false on Y₁ (thm:f1 conditionally valid but its hypothesis failed for M1). Fix: Y₁ carries the lane order of idle chairs; Del deletes it; isomorphisms must be order-preserving on idle chairs (the only lane read by an uncontrolled event); chair-assignment labels carry the rank ρ ∈ {1,…,20 − busy_Ch}; mask, lem:f1inv(ii) (unique order-preserving extension), (iii), prop:f1mask (invariance by order preservation; transitivity: equal rank ⇒ same chair), canonical section (lane order by index; a₀ uses the named rank), Remark inspect (completion row: returned chair goes to the end of the lane in both runs; first-binding row rewritten with the BFS rule and R3-01), Corrections updated. The counted state φ₁ is unchanged; only labels and Iso change. Whether ranks ≥ 2 can be merged is not examined. |

Compile check: clean (18 pages, no errors or undefined references). Final main.tex sha256: f314f4b6aac5f93ee9980636edf0cf0e73413f394f3beabee7bd93b1ba78f59b.

## Acceptance gate

**PASS (round 3, reviewer).** Zero FATAL or CRITICAL open; N1–N5 closed by the reviewer; counterexample pass executed on the revised items. The one MAJOR raised in round 3 (R3-01) does not block the gate; it was verified against simpn's code by the executor and fixed after the last call; the fix (lane order of idle chairs, rank in chair labels) has **not** been re-reviewed. A round-4 call would need the user's OK (D-012). main.tex set to `Status: checked`.

Scope of the check: Fig. 2 (thm:f2, prop:f2pool), prop:con2, thm:sym unconditional on C-03's model; Fig. 1 (thm:f1) conditional on F1 and F2, which are supported by code inspection only (C-35).

Counterexamples: found and verified: M1, M2, M4 (literal domain), M5, M7, M12 (round 1), N1 (ii) (round 2), R3-01 (round 3, verified against simpn's binding code); N1 (i) traced to an abridged excerpt. None against thm:f2, prop:f2pool, prop:con2 or thm:sym as revised.

## Migration 2026-11-08 (C-37: proof-to-paper conventions P1–P4)
- P1: 26 labels prefixed `c05:`; 99 `\ref`s updated; cross-proof references: 26 quoted references to C-01/C-02/C-03 results → `\texttt{c0N:…}`, plus the Sources line and the dependency map. State files and logs keep the old names.
- P2: `\input{../macros.tex}` after the packages; local copies removed: \N \R \Rp \idle \Mom \Law \dead \noop \del \Exp \Xe (11); local: \Iso \prof \rec \U \Del \BP.
- P3: Corrections tagged (R2 Fig. 1 catalog wording applied; simpn vs paper Fig. 1 → C-34; Fig. 1 reward → C-30, C-34; value-0 assignments → C-36); scope section c05:sec:scope: F1/F2, conformance and ties → C-35; Markov property of M1 → C-38 (new); Fig. 1 state counts → C-20.
- P4: no number the paper will quote (supports and laws in statements are model parameters from abstraction_rules.md).
- S: summary.tex written (c05:thm:f2, c05:prop:f2pool, c05:prop:con2, c05:thm:sym, c05:thm:f1, c05:prop:neces); statement blocks copied verbatim (diff-checked).
- No mathematical change: every theorem/lemma/proposition/corollary/definition/assumption block equals the block at HEAD d668747 once the `cNN:` prefixes are removed, except cross-proof references that were rewritten as labels (checked by script). Not re-reviewed (README: renaming labels and macros needs no re-check; no Codex call, D-012).
- Compiles clean (pdflatex twice; no undefined or multiply defined references). No label is shared with another research/proofs/*/main.tex.
- main.tex sha256 after migration: be059494da109f7e656818dd98e8aafd8a2da59d01441d1669a74a1323b781e7.

## Diff-only re-review (C-39) · 2026-11-08
- **Route (D-012, 2026-11-08 amendment):** 1 fresh `mcp__codex__codex` call, `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Material inline: per fix, the issue as the reviewer stated it (from this file), the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort xhigh as requested). Reviewer-Model line: `unavailable`, so the model is `gpt-6-astra` by route only.
- **Fix covered:** R3-01 (MAJOR: lane order of idle chairs, chair rank in labels). Before/after **exact**: the round-3 input (sha256 9f168ebc…, recovered from the local edit history) against the fixed file (sha256 f314f4b6…, commit 8bd8710), sent as a word-level diff of the 13 changed paragraphs. Touched statements in full from the current main.tex (sha256 be059494…81e7, labels prefixed by C-37): c05:thm:sym (statement), c05:def:f1conf, c05:as:m1, c05:def:f1prof, c05:def:f1lab, c05:lem:f1inv and c05:prop:f1mask with proofs, c05:as:fm1, c05:rem:inspect, c05:thm:f1 with proof, the Corrections item. Also pasted: simpn @8776bf0 `Marking`/`SimVar` (sorted by token time), `bfs`, `event_bindings`, `PRIORITY_QUEUE_BINDING`.
- **threadId:** `01a1beb0-3c09-71d0-a46c-6035640413e3`
- **Verdict: WARN** (raw). R3-01 **CLOSED**: the round-3 counterexample (swapping ch1, ch2 in the lane) now changes the label of the fixed action, and an admissible isomorphism maps it to the same-rank assignment. Checks reported: lane evolution (Observation removes the head, an infusion start removes its named chair, a returned chair stamped u ≥ every idle stamp is appended under the insertion-order tie rule; time flow does not reorder); f1inv(ii)–(iii) and f1mask invariance/transitivity with ranks; φ₁ without the lane order is consistent with (S1)–(S7) (any two idle-chair orders of equal size admit an order-preserving bijection); canonical section and its Borel cells; tied chair stamps with reversed insertion orders (no gap; Remark inspect's separate caveat (i) on other ties stays). F2 stays an assumption (C-35).
- **New issue C39-01** (MINOR, UNJUSTIFIED / LOCAL), c05:thm:f1 proof, sentence "ℓ₁ is Borel": the justification named only the case's phase coordinates, but a chair label also reads the rank in the lane order. Measurability itself holds.

| Issue | Before | After (reviewer's wording, verbatim) | State |
|---|---|---|---|
| C39-01 | "$\ell_1$ is Borel: $\Gamma_G$ is the countable union over ground actions $a$ (countable ambient set) of Borel slices, and on each slice $\ell_1$ reads the phase coordinates of the named case, a coordinate lookup on Borel cells." | "$\ell_1$ is Borel: $\Gamma_G$ is the countable union over ground actions $a$ (a countable ambient set) of Borel slices. On each slice, $\ell_1$ reads the phase coordinates of the named case and, for a chair assignment, the rank of the named chair in the stored lane order. These are Borel lookups: the phase coordinates are Borel, and the idle-chair set together with its linear order takes values in a finite discrete space." | **fixed** after the call; not re-reviewed (wording, MINOR; a further call needs the user's OK) |

- Recompiled: pdflatex twice, 18 pages, no errors, no undefined or multiply defined references. main.tex sha256 after C-39: 44478a8b192967b9dd03eac5f10161752af0e34af06bb6d891756a3bae5d75f8. summary.tex unaffected (the change is inside a proof).
- **Gate:** unchanged, PASS. R3-01 is now reviewed; the only unreviewed text is C39-01's one-sentence measurability wording.

### C39-01 re-review · 2026-11-08 (user's OK in chat: "review c39-01")
- **Route:** 1 fresh `mcp__codex__codex` call, same settings as above (`gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`), material inline: the issue as the C-39 reviewer stated it, the exact before/after sentence, and the touched statements (c05:def:f1conf, the profile/rank part of c05:def:f1prof, the label part of c05:def:f1lab, c05:thm:f1 with proof). appliedCaps `features.multi_agent forced false`; Reviewer-Model `unavailable`.
- **threadId:** `01a1bec2-c44b-7ca1-a321-d83b4f03c03c`
- **Verdict: PASS.** C39-01 **CLOSED**: the stored idle-chair order is a Borel coordinate with finitely many values (20 chairs), so the rank lookup on each fixed-action slice is Borel. Counterexample attempt: swap two equal-stamp idle chairs in the first two lane positions; the label of the assignment to one of them changes, but the two orders lie in distinct Borel cells, so measurability holds. No new issue, no replacement wording. main.tex unchanged by this call (sha256 44478a8b…75f8). No fix in C-05 is now unreviewed.

## Source check of Ravindran & Barto 2003 (C-17) · 2026-11-10
- **Source:** literature/ravindran_b_IJCAI03.pdf (6 pp.), read in full. The definition is unnumbered: Section 3 "SMDP Homomorphisms", p. 2, Eqs. (1)–(2). Setting (Section 2, p. 2): finite discrete-time SMDP ⟨S, A, Ψ, P, R⟩, S = {1,…,n}, A finite, Ψ ⊆ S × A the admissible pairs, P(s,a,s',N) the probability of reaching s' in N ∈ ℕ steps, R(s,a,N) the expected discounted reward given completion in N steps. h: Ψ → Ψ' is a surjection given by surjections f: S → S' and g_s: A_s → A'_{f(s)}; (1) P'(f(s), g_s(a), f(s'), N) = Σ_{s''∈[s']_f} P(s,a,s'',N) and (2) R'(f(s), g_s(a), N) = R(s,a,N), for all s, s' ∈ S, a ∈ A_s, N ∈ ℕ.
- **Verdicts.** Line 46 ("used only for the notion …; no theorem of it is cited"): exact. Line 87 (the parenthetical gloss of their notion): exact — per-state action maps are surjective onto the image's admissible set, and the holding time is part of the transition law. What it left unsaid: their definition is for finite, discrete-time SMDPs, and it preserves only the expected reward given N, not a joint law; (H1) Mom and the measurability in (H2) have no counterpart there. Def. c05:def:hom is therefore an extension (continuous holding times, joint law of (next state, τ, R)), which the sentence "written for the joint law …" already signalled.
- **Wording fix (remark paragraph after c05:def:hom, no mathematical change):** before: "This is Ravindran and Barto's notion (a state map and, for every state, a surjective map of its admissible actions onto those of the image, preserving dynamics and reward) written for the joint law of next state, holding time and reward, which is the form C-01 and C-03 prove". After: "This is Ravindran and Barto's notion (2003, Section~3, unnumbered definition, Eqs.~(1)--(2): …). They state it for finite, discrete-time SMDPs: the holding time $N\in\N$ is part of the transition law $P(s,a,s',N)$, and the reward condition equates the expected reward $R(s,a,N)$ given $N$. Here it is written for the joint law of next state, holding time and reward, with continuous holding times on standard Borel spaces; (H1) and the measurability in (H2) have no counterpart in their definition. This joint-law form is the form C-01 and C-03 prove". No definition, statement or proof touched; summary.tex unaffected (the paragraph is not in it). No Codex call (task rule; wording only).
- Recompiled in a scratch directory: pdflatex twice, exit 0. main.tex sha256 before: 44478a8b…75f8 (HEAD); after: 1b50f93290dba00a31e2393676dcbb4cdb1711ec407707cf7ed9202c91845cad.
- **Gate:** unchanged, PASS.
