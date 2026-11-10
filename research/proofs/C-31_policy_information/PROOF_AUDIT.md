# PROOF_AUDIT — C-31 (policy information on Fig. 2)

Target: research/proofs/C-31_policy_information/main.tex (draft by /proof-writer, S13, 2026-11-09).
Reviewer route (D-012): backend codex, tool `mcp__codex__codex`, model `gpt-6-astra`, `model_reasoning_effort: xhigh`, `features.shell_tool: false`, sandbox `read-only`, all material pasted inline (full proof; C-03 E2–E4, E6, Defs config/dyn/step, Prop ground(a)(b), Cor info, Rem a4; C-05 Def f2abs, Thm f2; C-01 Defs config/abstractions/actions, Thm main, A4; C-02 as:c01, as:obj, Defs seg/run/traj/abs, Lemmas sel/lift/path, Cor flow, Thm main(b); D-013, D-015, D-016, D-018; BPMN+OPT Def. 1, Fig. 2 objects, Def. 2 and the latency paragraph, Sec. 3.2, p. 10 sequential semantics; simpn @8776bf0 facts). RENDER_HTML = false.
Effort that actually ran: appliedCaps = "features.multi_agent forced false" on every call (effort xhigh as requested; no effort cap reported). Exact runtime model ID not exposed by the bridge.
Phase 0.5: PROOF_SKELETON.md built by the executor sequentially (Tier 3); coverage_complete = true (source units only).
Calls: 4 of 5 (round 1: 2; round 2: 1; diff-only: 1). No FATAL in round 1, so no blind round 3.
Input sha256: round 1 93953a4e6c42ed380ef6e4fc281fc2cc2ded8f752f04755fbdc75360728e56d3; round 2 be55b1a05dfd6c802522c8227e1ac94ed3dfbe091633c166ec54aa6e322e7162; diff-only 0219c4fa01059554cca40e8424f8bb9f8d8750a810444d21f99e082a39ca39fe; final in PROOF_AUDIT.json.

## Round 1 (2 fresh calls, same checklist A–H)

- Pass A (Groups A+B), threadId 01a1c29c-a0e3-7452-95c8-ef7207cd1397. Verdict WARN: A01 (INVALID/LOCAL), A02–A05 (UNCLEAR/LOCAL), A06 (UNJUSTIFIED/LOCAL). Reviewer: "the formal exactness and J_{H,β}-optimality arguments survive"; interchange, inequality and edge-case audits found no substantive error.
- Pass B (Groups C+D), threadId 01a1c2ac-1e85-7720-942a-c99f1330e76b. Verdict FAIL "as a sign-off on the stated D-018/paper-information claim": B01 (OVERSTATED/GLOBAL), B02 (UNJUSTIFIED/LOCAL), B03 (INVALID/LOCAL), B04, B05 (UNCLEAR/LOCAL), B06 (OVERSTATED/LOCAL), B07 (INVALID/LOCAL). Reviewer: the larger-record argument, the service-time reconstruction and the additive-cost reduction are sound.

### Merged issue list

| Id | Source | Severity | Status / impact | Category | Location | Issue |
|---|---|---|---|---|---|---|
| M1 | B01 + A02 | MAJOR | OVERSTATED / GLOBAL | SCOPE_OVERCLAIM | def:F, lem:reduce, cor:opt | The record (all past object valuations) is larger than D-018's information; D-018 omits the current clock, which elapsed service times need (verified counterexample: same O_n and assignment log, different T_n); D-018 names ψ_R3, the theorem uses C-05's φ. |
| M2 | A01 = B03 | CRITICAL | INVALID / LOCAL | LOGICAL_GAP | thm:main proof, Corrections (1) | "After the last-arrived patient departs, e is not in the record" was false for the record with past valuations (verified counterexample). |
| M3 | B02 | MAJOR | UNJUSTIFIED / LOCAL | HIDDEN_ASSUMPTION | def:ov, lem:det(b), cor:opt(a) | Representation of the paper's identifiers by fresh integer labels in arrival order not stated; `complete`; departed objects. |
| M4 | A03 | MINOR | UNCLEAR / LOCAL | REFERENCE_MISMATCH | paragraph after thm:main | General F′ statement omitted D_n ∈ F′ (counterexample to the unqualified claim: trivial F′). |
| M5 | A04 | MINOR | UNCLEAR / LOCAL | REGULARITY_GAP | def:F, def:arec, lem:reduce, cor:opt(a) | Record domains; selector defined only on M̄; feasibility only on decision records; Φ_n defaults. |
| M6 | A05 + B06 | MINOR | UNCLEAR / OVERSTATED, LOCAL | INSUFFICIENT_ASSUMPTION | rem:init | G_0 is not an observation; E6/A7 must still be assumed (verified counterexample: known elapsed time, deterministic residual). |
| M7 | B07 | CRITICAL | INVALID / LOCAL | LOGICAL_GAP | rem:path, last sentence | "A lost arrival does not change O, so reconstruction fails on the truncated model" is wrong when every transition is recorded. |
| M8 | A06 | MAJOR | UNJUSTIFIED / LOCAL | UNPROVEN_SUBCLAIM | rem:path | Full-trajectory reconstruction stated without proof. |
| M9 | B04 | MINOR | UNCLEAR / LOCAL | NORMALIZATION_MISMATCH | lem:det, thm:main, lem:reduce | C-05's φ (5 coordinates) vs C-01's ψ_4 identification; n̄ formula. |
| M10 | B05 | MINOR | UNCLEAR / LOCAL | DIMENSION_TRACKING | cor:opt(a) | s(x, ⊥) = ⊥ not displayed. |
| M11 | A, B notation | MINOR | UNCLEAR / COSMETIC | DIMENSION_TRACKING | passim | V·1_E as pasting; π′_n(G⁻_n, U_n) shorthand; ages need (T_n, O_n). |

### Phase 1.5: counterexample red team (executor)
- lem:det(b): tried immediate epochs (σ = 0), a second assignment to the same oncologist after a departure, postpone between assignments, n = 1. No counterexample; the last-assignment form (adopted in the fix) needs no patient-id uniqueness.
- lem:reduce: tried two histories with equal (t, z) and different past costs; the reduction preserves the per-segment joint laws with their start time and state, which is all an additive cost needs (the round-2 reviewer confirms). Not valid for non-additive objectives (J^sim): recorded as scope.
- thm:main: trivial F′ without D_n (M4) is a counterexample to the unqualified paragraph only.
- Verified counterexamples from the reviewers: M1 (clock), M2 (departed last arrival, larger record), M6 (deterministic residual), M7 (repeated timestamped valuation). None against the exactness theorem for the defined information.

## Fixes (round 1 → round-2 input)

### Fix 1 (M1, MAJOR) — WEAKEN_CLAIM / ADD_DERIVATION
BEFORE: r_n = (T_1, O_1, a_1, …, T_n, O_n); lem:reduce reduced to policies reading the abstract decision-epoch record. AFTER: r_n = (T_n, O_n, Λ_n), Λ_n the action log (D-018's information plus the current clock; the text says why the clock is needed). Past valuations moved to rem:mono. lem:reduce now reduces to time-state-based abstract policies (reading only (t̄_n, z_n)); cor:opt says the lifts are (T, O)-based. D-018 amended in research/decisions.md (clock; C-05's φ).

### Fix 2 (M2, CRITICAL) — ADD_DERIVATION
AFTER: rem:mono reconstructs m and e from the larger record (every arrived patient appears in the current valuation or in the one recorded just before its assignment), covering ψ_1, ψ_2 there; for D-018's information ψ_1, ψ_2 are not claimed, with the reason.

### Fix 3 (M3, MAJOR) — STRENGTHEN_ASSUMPTION
AFTER: new Assumption P3 (identifiers = fresh integer labels in arrival order, as in simpn; type, start; departed objects with complete ≠ ⊥ deleted by a measurable map). lem:det(b) uses the last assignment to o.

### Fixes 4–11 (M4–M11, MINOR) — ADD_DERIVATION
M4: D_n ∈ F′ required. M5: domains I_n, I^dec_n, feasibility only on I^dec_n, Φ_n defaults, repair on R₊ × M̄. M6: rem:init assumes E6/A7 in addition, explicit initial observation, σ_o(0) + T_n. M7: truncated-model sentence removed. M8: rem:path reworded ("should"), stated not proved, reconstruction sketch; not needed for D-015. M9: def:ident (Borel bijection ι, n̄ formula). M10: s(x, ⊥) = ⊥ displayed. M11: localization paragraph.

## Round 2 (1 fresh call; fix re-review + Phase 3.5 check, not blind per D-012)

threadId 01a1c39f-8c03-7162-b2bb-270b29e93472. Verdict WARN. M1 CLOSED (for the amended D-018 information), M2 PARTIALLY CLOSED (wording, R2-2), M3 CLOSED (conditional on P3), M4–M7 CLOSED, M8 PARTIALLY CLOSED (stays stated, not proved, outside the main chain), M9 PARTIALLY CLOSED (R2-1), M10, M11 CLOSED. The reviewer re-ran the CRITICAL/MAJOR fixes as independent checks: clock counterexample resolved; time-state reduction survives the equal-(t, z) attack; larger-record reconstruction valid; last-assignment argument sound.
Phase 3.5 for the CRITICAL fixes (M2, M7) ran inside this call and was not blind (D-012).

New issues:
- R2-1 (MAJOR; UNJUSTIFIED/LOCAL): def:ident identified the kernels "by uniqueness of conditional laws" (a.e. only; counterexample to the inference).
- R2-2 (MINOR; OVERSTATED/LOCAL): "its arrival time is not available" too strong (counterexample: a log entry that must be an arrival time).
- R2-3 (MINOR; UNCLEAR/COSMETIC): Γ's domain lacked cem.

Fixes after round 2: R2-1 → def:ident uses the pointwise ground-kernel identities (first displays of c05:thm:f2 and c01:thm:main) on the feasible graph plus surjectivity onto feasible abstract pairs. R2-2 → "not in general determined", with the reviewer's non-recoverability example; Corrections updated. R2-3 → Γ on (𝕆 ⊔ {cem}) × (A_G ⊔ {cem}).

## Diff-only call (D-012 amendment: fixes after the last call)

threadId 01a1c3ad-65e3-7963-ad9c-fa9678870b25; per fix: the issue, before/after excerpts and the statements that use it. R2-1, R2-2, R2-3 CLOSED; one new COSMETIC (N1: ι's declared domain lacked cem although its mapping clause names it). Raw verdict WARN.
N1 fixed with the reviewer's wording (cem added to ι's domain and codomain) after the last call; not re-reviewed (cosmetic, no mathematical content). Calls used: 4 of 5.

## Acceptance gate
1. Zero open FATAL/CRITICAL: yes (M2, M7 closed; round 2 and the diff-only call confirm).
2. Hypotheses explicit, interchanges justified, applications discharged: yes (reviewers' hypothesis-discharge and interchange tables; P1–P3 cover every application).
3. No asymptotic statements.
4. Counterexample pass executed (Phase 1.5 and both reviewers).

**PASS** (raw verdict of the last call: WARN for one cosmetic item, fixed with the reviewer's wording).

## Proven / assumed / open
- Proven: lem:sub, lem:det, thm:main (C-05's φ; ψ_3, ψ_4 on the all-exponential model; ψ_4 given (O_n, a_n) only), lem:reduce, cor:opt (all-exponential, J_{H,β}).
- Assumed: P1 (C-03 E1–E5, exponential arrivals), P2 (empty start), P3 (identifier representation), D-013's reading of the calendar.
- Open / not claimed: rem:path (other objectives; stated, not proved), uniform-model policy preservation, Fig. 1 (C-38, C-34), general initial condition (rem:init), simpn adapter (C-32).
