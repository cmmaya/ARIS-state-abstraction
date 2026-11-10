# PROOF_AUDIT — C-02 horizon and discount independence

Target: `research/proofs/C-02_horizon_discount_independence/main.tex`
Reviewer route (D-012): Codex MCP, `gpt-6-astra`, `model_reasoning_effort: xhigh`, sandbox `read-only`, `features: {shell_tool: false, multi_agent: false}`, all material inline (full C-02 proof + verbatim C-01 excerpts + D-003/D-007/D-010/D-011, R1–R4 excerpts). Every call answered "Reviewer-Model: unavailable", so the runtime model id is not proven. The results did not return an `appliedCaps` field; the requested effort was `xhigh`, and the bridge caps effort at xhigh and turns sub-agents off (D-012).
Calls: round 1 pass A `01a1b4ac-e32c-70e0-a0c6-04637dc2f87f` (Groups A+B), round 1 pass B `01a1b4b6-901f-7f50-956d-97accf955347` (Groups C+D), round 2 `01a1b4c8-1a57-7260-8d50-1e35d2d083b9` (fix re-review + Phase 3.5 check). Total 3 calls, within budget; no extra call needed.

## Run 1 · 2026-11-07

### Round 1 (Phase 1), merged passes: verdict FAIL — FATAL 0 · CRITICAL 1 · MAJOR 3 · MINOR 2 (+2 notes)
Pass A alone: WARN (MINOR 2). Pass B alone: FAIL (CRITICAL 1, MAJOR 3, MINOR 2). A-01 merged into B-02 and A-02 into B-01.

| # | Severity | Status / impact | Category | Location | Issue | Fix strategy | State |
|---|---|---|---|---|---|---|---|
| B-01 (+A-02) | CRITICAL | INVALID / LOCAL | SCOPE_OVERCLAIM | lem:sel(b), rem:absmodel | Smallest-label selector described as "longest-waiting patient of type k"; false for initial patients (A7 does not order initial labels by age). Verified counterexample: (label, age) = (2,10), (1,1). Pass A rated it MINOR (cosmetic); by the taxonomy INVALID+LOCAL = CRITICAL. No conclusion depended on it. | WEAKEN_CLAIM (description only): "smallest-label patient; earliest arrival among post-time-0 arrivals; any right inverse works" | CLOSED (R2) |
| B-02 (+A-01) | MAJOR | UNJUSTIFIED / LOCAL | MISSING_DERIVATION | def:run, def:traj, lem:path, lem:lift | Cemetery conventions incomplete: D_n via undefined Σ_{n−1}; r(◇), dur(◇) undefined in C_{H,β}; `h̄_n 1_{D_n}` ill-typed; filtration comparisons at a random decision index not localized. Verified counterexample: K = 0 truncated model from empty (no decision ever). | ADD_DERIVATION: Σ_n := ◇ off D_n, D_{n+1} = D_n ∩ {Σ_n finite}; D̄_n over all earlier segments; recursive t_n ∈ [0,∞], actual-segment set E(υ), total definition of C on T; measurability paragraph localized on {L_n = ℓ+1} ∈ G_ℓ; lem:charac and lem:lift argue per ℓ and sum | CLOSED (R2) |
| B-03 | MAJOR | UNJUSTIFIED / LOCAL | REFERENCE_MISMATCH | cor:trunc | (L0)–(L5) and segment-law exactness on the truncated model attributed to C-01 cor:count without derivation. | ADD_DERIVATION: explicit (L0)–(L5) on the truncated model, arr^K_j for each j (lost arrivals: j=1 m+1 and reset e; j=2 reset e; j=3,4 identity), unchanged prop:ground proof, Poisson arrival attempts | CLOSED (R2) |
| B-04 | MAJOR | UNJUSTIFIED / LOCAL | NORMALIZATION_MISMATCH | B2, cor:flow, Open risks | J_{200,0} (clipped) not identified with simpn's objective; horizon convention unchecked. Verified counterexample to equality of conventions (event at T ∈ (201,202): clipped 200 vs full-epoch T). | ADD_DERIVATION: read simpn bpmnopt @8776bf0 `smdp_env.py` (`_advance_to_decision_epoch_with_cost`): pays n·dt per inter-event interval and stops at the first event after the horizon, unclipped. New cor:simpn proves preservation for J^sim_H = E∫_0^{T*_H} n du with finiteness bound; B2 now says "clipped" | CLOSED (R2), with the proviso that simpn's timed events are arrivals and completions only (assumed from C-14) |
| B-05 | MINOR | UNDERSTATED / LOCAL | HIDDEN_ASSUMPTION | rem:r3b | PH-extension roadmap omitted initialization, fresh randomization, non-explosion, lem:ini, lem:sel analogues. | ADD_DERIVATION (list) | CLOSED (R2) |
| B-06 | MINOR | OVERSTATED / LOCAL | SCOPE_OVERCLAIM | Remark "other objective conventions" | "Objectives needing deleted coordinates are not trajectory functionals" — false in general (from empty, the φ-trajectory records arrival times). | WEAKEN_CLAIM: "not measurable functions of the full abstract trajectory"; lump-sum / average cycle time "not checked, not claimed" | CLOSED (R2) |
| note A | — | — | — | cor:flow | Distinguish optimality transfer when V* = ∞ from ε-transfer. | sentence added | CLOSED (R2) |
| note B | — | — | — | thm:main scope | Projection built for the fixed initial law. | Open risks | CLOSED (R2) |

Reviewer confirmations, round 1 (both passes): C-01 supplies the full stopped-segment law (lem:lump "Moreover"), not only the triple; lem:ini follows from (I_0), Cases 1–2 and the stopped-prefix induction; RCD versions can be repaired into feasible abstract-policy kernels; fresh U_n after localization; projection + lift give equality of achievable trajectory laws; zero-length epochs and infinite segments leave no partition gap; flow cost is a measurable non-negative trajectory functional for every (H, β); Tonelli/monotone convergence used with non-negativity; the population bound and finiteness constants (mH + λH²/2; m/β + λ/β²) are correct and policy-uniform; the j=4 abstract model matches C-01; 324/175 counts; truncation preserves what is needed. No dependency cycle (def:abs forward-references lem:seg, which does not use def:abs).

### Phase 1.5: counterexample red team
- B-01: counterexample verified (reviewer; checked by the executor: labels {1,2} distinct, ⊆ {1..m}, m = 2; A7 places no order constraint).
- B-02: K = 0 example verified (no decision ever; the old formula evaluated cemetery quantities). After the fix, C(υ) is total and equals 0 there.
- B-04: verified for inequality of the clipped and full-epoch conventions; the simpn convention is a third one, now proved separately.
- B-06: verified (empty start, known e(0) = 0).
- Key lemmas attacked (reviewers + executor): no decision ever (N_0 = ∞), immediate τ = 0 epochs, ⊥ present/absent, β = 0 with H = ∞ (values +∞, identities in [0,∞]), initial ties, policies using G_0 beyond Y_init (A7 blocks leakage), randomized history-dependent abstract policies, degenerate rates μ(o1,·) = μ(o2,·) (exactness, not minimality), K = 0. No counterexample to the theorem or corollaries.

### Phase 2: fixes
All issues edited into main.tex. Audited (round-2) main.tex sha256 `c750aac2110746bb969bd58c3c9fe0373fe5cea6a57246af64d7b55fc5b14347`; final main.tex `ca35ff42a41aa36f20719f13b45992ea3a08abdcd96e340bf9fc57615a88aacb` (differs only in the header line `Status: checked`). Compiles cleanly (pdflatex ×2).

### Round 2 (Phase 3 + Phase 3.5, one fresh call, D-012): verdict PASS — new issues: 0
All 8 issue ids and both notes CLOSED. **Phase 3.5 was not blind**: under D-012 the single round-2 call both re-reviewed the fixes and checked the CRITICAL fix (B-01), with the round-1 critique visible. Reviewer caveat (kept in main.tex, cor:simpn source note): the simpn corollary is conditional on the correspondence between simpn's Fig. 2 net and the mathematical model (timed events = arrivals and completions; decision semantics), which the inline material does not establish independently.

### Phase 3.5: global closure (executor)
- Statement–conclusion match: thm:main (a)–(c), cor:flow, cor:simpn, cor:trunc end exactly with what they state.
- No silent assumption strengthening: the only added hypotheses (E n(Y_init) < ∞ for finiteness; W_k ≤ K initially for cor:trunc; simpn event correspondence) are in the statements or the source note.
- Regression: DAG unchanged except cor:simpn (new leaf); no cycle.
- Assumption delta: none on thm:main; B2 narrowed in wording to "clipped" (it always was clipped); a new corollary for simpn's convention.

**Acceptance gate: MET.** Zero open FATAL/CRITICAL; every result has explicit hypotheses and justified interchanges; no asymptotic statements; counterexample pass executed. Verdict **PASS**.

## Migration 2026-11-08 (C-37: proof-to-paper conventions P1–P4)
- P1: 23 labels prefixed `c02:`; 93 `\ref`s updated; cross-proof references: 53 `\texttt{…}` references to C-01 labels → `\texttt{c01:…}`. State files and logs keep the old names.
- P2: `\input{../macros.tex}` after the packages; local copies removed: \N \R \Rp \idle \Mom \Exp \Law \dead \noop \Jk (10); local: \cem \Seg \Tr \Qs \Qz \segend.
- P3: Corrections tagged; scope section c02:sec:scope: inherited A4/A5 → C-31, C-36; simpn's horizon convention and the evaluation metric → C-30; two non-claims (re-used induction; projection per fixed initial law) stated as not needed by any project result.
- P4: no number of its own: c02:cor:trunc's 324 is C-01's (`\resProofsCZeroOneLevelOneExactnessCartesianStates`), H = 200 is D-007's.
- S: summary.tex written (c02:thm:main, c02:cor:flow, c02:cor:simpn, c02:cor:trunc); statement blocks copied verbatim (diff-checked).
- No mathematical change: every theorem/lemma/proposition/corollary/definition/assumption block equals the block at HEAD d668747 once the `cNN:` prefixes are removed, except cross-proof references that were rewritten as labels (checked by script). Not re-reviewed (README: renaming labels and macros needs no re-check; no Codex call, D-012).
- Compiles clean (pdflatex twice; no undefined or multiply defined references). No label is shared with another research/proofs/*/main.tex.
- main.tex sha256 after migration: 55fe887a7c7f2ec942abe1375a1461b69e9f2c10a5a6e8572f95b318dd65d95b.

## Diff-only re-review (C-39) · 2026-11-08
No call. Every fix in this file was reviewed by the round-2 call (`01a1b4c8-…`); the final main.tex differed from the audited one only in the `Status: checked` header line, and the C-37 migration changed labels only (README: no re-check). Nothing for C-39 to cover here.

## C-31 wording update (2026-11-09)
Scope/Corrections item on A4 (full-history part) now cites C-31 (checked: research/proofs/C-31_policy_information/). Wording only, no mathematical change, no Codex call (as for C-37). C-02 also states the record now; macros cem, Seg, Tr, Qs, segend moved to research/proofs/macros.tex (C-02 local definitions removed; same symbols).

## Source check of Li, Walsh & Littman 2006 (C-17) · 2026-11-10
- **Source:** literature/Li Walsh & Littman 2006.pdf (10 pp.), read in full. Theorem 3 (Section 3.4, p. 5): with φ_model, φ_Q^π, φ_Q*, φ_a*, the optimal abstract policy is optimal in the ground MDP. Setting: finite MDP ⟨S, A, P, R, γ⟩, γ ∈ [0,1] (Section 2, p. 2), abstract MDP via a fixed weighting w (Definition 1, p. 3). Proof is a sketch: the value-iteration operator of the abstract MDP is a contraction (which needs γ < 1, not stated).
- **Verdict on the remark "Why no discount or contraction is needed"** ("Li et al. (2006) … state policy preservation for discounted MDPs via Bellman equations"): exact in substance. Reworded to name the theorem and the contraction argument.
- **Wording fix (remark, no mathematical change):** before: "Li et al.\ (2006) and Abel et al.\ (2016) state policy preservation for discounted MDPs via Bellman equations." After: the same sentence followed by "(Li et al.: Theorem~3, finite MDPs, proof sketch by contraction of the abstract value-iteration operator)." The Abel part is unchanged. No definition, statement or proof touched; summary.tex unaffected (it has no such sentence). No Codex call (task rule; wording only).
- Recompiled in a scratch directory: pdflatex twice, exit 0, no undefined or multiply defined references. main.tex sha256 before: 593cddfe…f9bb (working tree = HEAD); after: cc5e2647eca17394bd8578ba5d7b3f17fa1be101e6ae43237bd59b575380ae82.
- **Gate:** unchanged, PASS.
