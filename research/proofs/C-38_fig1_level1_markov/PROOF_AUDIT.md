# PROOF_AUDIT — C-38 (Level 1 on Fig. 1, model M1: Markov property and R1, R3, R4)

Target: `research/proofs/C-38_fig1_level1_markov/main.tex` (uses `research/proofs/macros.tex`).
Run: 2026-11-08, /proof-checker under D-012 with the 2026-11-08 amendment. 5 Codex calls (the maximum), all fresh `mcp__codex__codex`, model `gpt-6-astra`, `model_reasoning_effort: xhigh`, sandbox read-only, `features.shell_tool: false`, all material inline (full proof; excerpts of C-03 def:resid, lem:memo, lem:race, prop:ground, lem:lump, cor:info, prop:counter; C-01 lem:r4, lem:lump (L0)–(L5); C-05 M1 section, def:f1conf, def:f1prof, def:f1lab, as:m1, as:fm1, thm:f1; checklist C-38; D-009, D-013; R1, R3, R4; simpn bpmnopt @8776bf0 code excerpts of `step`, `_fire_pending`, `_advance_to_decision_epoch_with_cost`, `bindings`, `bfs`, task/gateway/scheduling builders, action functions, `count_patients_in_system`). appliedCaps on every call: `features.multi_agent forced false`. Exact runtime model ID not exposed. RENDER_HTML = false.

## Round 1 (2 calls)
- Pass A, Groups A+B: thread `01a1be43-e800-7dc1-966a-99954c6b07bd`. Verdict **FAIL** (1 FATAL, 3 CRITICAL, 2 MAJOR, 5 MINOR).
- Pass B, Groups C+D: thread `01a1be59-fadf-7db2-906e-7417cf47e6c2`. Verdict **FAIL** (1 FATAL, 4 CRITICAL, 2 MAJOR, 4 MINOR).
- Both found the same FATAL independently. Neither found a counterexample to the main belief-invariant / Markov argument ("appears repairable").

Merged issues:

| Id | Source | Severity | Category | Issue | Fix strategy |
|---|---|---|---|---|---|
| R1-01 | A01+B01 | FATAL | state space / urgency | idle resources not required to have stamp ≤ t; pending assignment could name a future-stamped token: an action need not make Y_0 urgent (idle labs stamped 100 ⇒ "immediate" case with τ=0 after time passed); flow could create urgency (wo case, future-stamped chairs) | STRENGTHEN (state constraints (d), (e)); ADD_DERIVATION (every action makes Y_0 urgent; non-urgency under flow) |
| R1-02 | A02+B02 | CRITICAL | flow domain | θ not a semiflow on 𝒴 (elapsed past support end; sa with A ≥ t) | ADD_DERIVATION (ambient 𝒴^amb, 𝒴^amb_0; κ into ℝ≥0×𝒴^amb carried by ℝ≥0×𝒴) |
| R1-03 | A03 (+B08) | MAJOR | adaptive sampling | arrival durations i.i.d. not justified by "distinct draws" | ADD_DERIVATION (Lemma tail moved first; "sequential reading of draws"; pre-read stopping time) |
| R1-04 | A04+B08 | CRITICAL | counting | "≤ 7 decisions per case" false (Observation of other cases can defeat one infusion case's assignments repeatedly; verified counterexample) | WEAKEN_CLAIM (aggregate bound 7𝒦_u; total ≤ 1+23𝒦_u) |
| R1-05 | A05 | MAJOR | stopping times | N < ∞ not proved; S_∞ undefined | ADD_DERIVATION (Lemma fin(c): N ≤ D+16\|C(x)\|+1 surely; defaults) |
| R1-06 | A06+B06 | CRITICAL | domain interface | sa allowed in 𝔇 and Y_init; C-05's φ_1 undefined there | STRENGTHEN (G3 excludes sa) + ADD_DERIVATION (decisions and X' lie in 𝔇_0); G4 restricted to 𝔇_0 |
| R1-07 | A07 | MINOR | terminated histories | conventions after the horizon | absorption convention in G2 |
| R1-08 | B05 | CRITICAL | reward normalization | R^tok described as a path integral of the token count; false when the drain discharges a case (verified) | WEAKEN_CLAIM (R4 rate form only for R^case; start deletion for R^tok from its functional) |
| R1-09 | B04 | CRITICAL | initial information | Y_init not required G_0-measurable (label could encode ρ⁰) | STRENGTHEN (G_0 ⊇ σ(Y_init); G^-_n, G^d_n defined) |
| R1-10 | A10+B07 | MAJOR | β scope | C-05's identity is undiscounted; G4 stated without β | WEAKEN_CLAIM (G4 and Cor. r2 at β = 0) |
| R1-11 | A11 | MINOR | sign | R^case is minus the flow time | wording |
| R1-12 | A08 | MINOR | definitions | f_c for undischarged cases | f_c = ∞ |
| R1-13 | A09+B10 | MINOR | overstatement | appointment remark (labs busy, horizon) | reworded |
| R1-14 | B03 | MINOR | observability | busy-token completion stamps reveal residuals | busy stamps and busy-place orders excluded from the configuration |
| R1-15 | B09 | MAJOR | reference transfer | C-03 prop:counter transferred to M1 without proof | WEAKEN_CLAIM (only: the argument does not justify the deletion) |
| R1-16 | B11 | MINOR | event enumeration | XOR route is two events | E10_std, E10_int; twelve immediate events |
| R1-17 | A (citation boundary) | MINOR | reference | C-01's (L0)–(L5) not literally checked | paragraph: Lemma lump replaces them; Corrections item |

### Phase 1.5 counterexample log (round 1)
Successful (all against the first draft, all repaired): future-stamped idle lab / chair (R1-01); flow past a uniform support end and past sa(A) (R1-02); repeated Observation theft from one infusion case (R1-04); initial sa with an actionable case (R1-06); busy labs at the first post-appointment firing (R1-13); drain discharge separating R^tok from the token-count integral (R1-08); initial label encoding ρ⁰ (R1-09, candidate). Unsuccessful: stochastic ties; measurements sharing the duration stream (fresh-tail argument holds); decisions at urgent configurations; horizon equality and overshoot; AND-split/join token multiplicities; deleting a uniform age (fails, as expected; ψ keeps them).

## Fixes (after round 1)
As in the table. Compile clean (14 pages).

## Round 2 (1 call; fix re-review + Phase 3.5, NOT blind, per D-012)
Thread `01a1be76-f709-71e0-80af-6e09e35e856d`. Raw verdict **FAIL**.
- R1-03 … R1-17 except R1-01, R1-02: **CLOSED**. R1-01, R1-02: **PARTIALLY CLOSED** (the original counterexamples are repaired; see R2-01, R2-02).
- New **R2-01** (CRITICAL, INVALID/LOCAL): constraint (e) not invariant: a pending Bloodwork assignment naming a case in sa(5) at t = 0 satisfies (e) vacuously; E1 then creates a future-stamped token named by P, so κ(y,·) leaves 𝒴 (a verified counterexample to Lemma struct(a) on all of 𝒴; not reachable from G3 under admissible actions). Fix: (e) also excludes c in sa(A) with A > t; preservation argument extended (E1 writes future stamps only for sa(A), A > t; such a case is not pending; as(T,c,r) needs c available in T's input; sch only when P = ∅).
- New **R2-02** (MINOR): θ_0 of a configuration with sa used in the firing step; ψ applied to ambient states. Fix: pre-firing configuration w⁻; ψ^amb, 𝒦^amb_0 in Theorem r134, kernel restricted to 𝒦 at the end.
- New **R2-03** (MINOR): time origin t(Y_init) > 0. Fix: t_0 in Lemma fin(b); initial start ≤ t(Y_init) in Lemma r4.
- Also adopted: convention A(y) = ∅ when P ≠ ∅; explicit "role fixed before the draw is read".
- Phase 3.5 (non-blind part): the FATAL/CRITICAL fixes were checked in this call; not blind.

## Round 3 — blind Phase 3.5 (1 call; round 1 had a FATAL, D-012 amendment, no user OK needed)
Thread `01a1be8a-c977-7c92-8256-a90dd42ea4cc`. Material: the full revised proof (after the round-2 fixes) and the six round-1 FATAL/CRITICAL issues as the reviewers stated them; no fix notes, no round-2 output. Raw verdict **WARN**.
- I-1 (R1-01), I-2 (R1-02), I-3 (R1-04), I-4 (R1-06), I-5 (R1-08), I-6 (R1-09): all **RESOLVED**.
- Independent audit of the whole proof: no FATAL, CRITICAL or MAJOR finding; no counterexample to the ground Markov property, the R1/R3/R4 kernel identity or the R2 corollary under G4. The round-2 fixes (R2-01 … R2-03) were in the text it reviewed and raised no objection.
- New **N-1** (MINOR): ambient urgency and drop not defined for Φ̄* outside 𝒦. Fix: ambient Ū^amb and drop̄ on 𝒦^amb; Φ̄* defined before restriction.
- New **N-2** (MINOR): G1's "all randomness" vs G3's initial residuals. Fix: G1 now reads "Initial data are distributed as in G3. All subsequent simulator randomness …" (reviewer's wording).

## Diff-only call (1 call; fixes after the last call, D-012 amendment)
Thread `01a1be98-a7b6-76f2-b8de-2f20f3a1a5fe`. Material: per fix, the issue as stated, before/after excerpt, and the full statements touched (G1; part (M1) of the proof of Theorem r134; Theorem r134; Lemma lump (M1)). Raw verdict **WARN**.
- N-2: **CLOSED**, no new error. N-1: **CLOSED**; new MINOR (OVERSTATED/LOCAL): "Φ̄* defined pointwise on all of 𝒦^amb_0" is too broad for i = ∗. Fixed after the call with the reviewer's wording ("for timed triggers … on all of 𝒦^amb_0; for i = ∗, it is defined on 𝒦"); **not re-reviewed** (5 of 5 calls used).

## Acceptance gate
1. Zero open FATAL/CRITICAL: yes (R1-01, R1-02, R1-04, R1-06, R1-08, R1-09 resolved in the blind round 3; R2-01 fixed before round 3 and not objected to there).
2. Explicit hypotheses, justified interchanges, discharged applications: yes (round 2 hypothesis-discharge table; round 3 independent audit).
3. Big-O statements: none (explicit counting bounds only, checked in rounds 2 and 3).
4. Counterexample pass executed on all key results: yes (logs above and in each call).

**Gate: PASS.** main.tex set to `Status: checked`. Not re-reviewed: the final one-clause domain fix after the diff-only call (wording, MINOR).

## Effort that ran
`model_reasoning_effort: xhigh` on all 5 calls; appliedCaps `features.multi_agent forced false`. No render gate, no ultra.

## Diff-only re-review (C-39) · 2026-11-08
Second diff-only call, outside this run's 5-call budget: it is checklist item C-39's call for the fix made after the run's last call (D-012 amendment: 1 diff-only call per proof with late fixes).
- **Route (D-012, 2026-11-08 amendment):** 1 fresh `mcp__codex__codex` call, `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Material inline: per fix, the issue as the reviewer stated it (from this file), the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort xhigh as requested). Reviewer-Model line: `unavailable`, so the model is `gpt-6-astra` by route only.
- **Fix covered:** D-1 (MINOR), the domain clause of Φ̄* in part (M1) of the proof of c38:thm:r134 (the fix after the first diff-only call above). Before/after **exact**: the pre-fix file (sha256 9e0f2a5e…, recovered from the local edit history) differs from the current one (sha256 b7cf322a…2973, unchanged by C-39) only in this clause and the Status line. Touched statements in full: c38:def:step, c38:lem:struct (statement), c38:def:psi, c38:thm:r134 with proof.
- **threadId:** `01a1bead-4351-7fd0-a222-33de566cd119`
- **Verdict: PASS.** D-1 **CLOSED**: timed triggers keep domain 𝒦^amb_0 and i = ∗ has domain 𝒦, matching the earlier declaration of Φ̄. Counterexample attempt: y ∉ Ur with θ̄_s ψ(y) ∉ 𝒦, evaluating Φ̄*(·, ∗, ζ) there; it fails because the race formula evaluates only timed triggers at flowed states (and lem:struct(c) excludes immediate events along the flow), while the urgent branch evaluates at ψ(y) ∈ 𝒦. No new issue. main.tex not changed. With this call no fix in C-38 is unreviewed.
