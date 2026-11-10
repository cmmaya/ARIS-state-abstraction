# PROOF_AUDIT — C-33 (paper's abstraction is not exact)

Target: `research/proofs/C-33_paper_abstraction_not_exact/main.tex` (uses `research/proofs/macros.tex`).
Run: 2026-11-08, /proof-checker under D-012. 3 Codex calls, all fresh `mcp__codex__codex`, model `gpt-6-astra`, `model_reasoning_effort: xhigh`, sandbox read-only, `features.shell_tool: false`, all material inline (full proof + C-01 excerpts A1–A7, def:config/dyn/jh/step, prop:ground, thm:main, cor:count, remark "Paper's abstraction"; checklist C-33; D-011; H-001; R2 + Fig. 2 parameters; BPMN+OPT Sect. 4.2 quote). appliedCaps on every call: `features.multi_agent forced false`. Exact runtime model ID not exposed. RENDER_HTML = false.

## Round 1 (2 calls)
- Pass A, Groups A+B (logic, measure theory, stochastic process): thread `01a1bce1-574b-7de1-95d6-19302c6da2b4`. Verdict **WARN**.
- Pass B, Groups C+D (model/parameter tracking, counts, scope): thread `01a1bceb-4e2f-72f0-a0f2-6a70bfaa744f`. Verdict **WARN**.
- No counterexample to thm:main, lem:nec, lem:laws, cor:paper or prop:onpath. All numbers in prop:num recomputed correctly (gaps 1/114 and 1/24). State counts confirmed: exact 324/175, set reading 144/105, count reading 108/70 (Cartesian/Mom at K = 5).

Merged issues (severity: UNCLEAR+GLOBAL is not in the derived table and is logged as MAJOR, conservatively):

| Id | Source | Severity | Status / impact | Category | Issue | Fix strategy |
|---|---|---|---|---|---|---|
| R1-1 | A01 + B01 | MAJOR | UNCLEAR / GLOBAL | definitions / measurability | def:exact dropped measurability without fixing the abstract σ-algebra; with an indiscrete σ-algebra any ζ is "next-state exact" (verified counterexample to that interpretation only) | ADD_DERIVATION: discrete σ-algebra on ζ(Y) ∪ {†}; dropped requirements concern parameter-measurability of g_x, Q only |
| R1-2 | A02 + B02 | MAJOR | UNJUSTIFIED / LOCAL | hypothesis discharge | prop:onpath applied C-01 prop:ground (A1: unbounded queues) to the K-truncated model | ADD_DERIVATION: pathwise coupling of truncated and unbounded models on 𝓔_j |
| R1-3 | A03 + B03 | MINOR | UNCLEAR / COSMETIC | policy definition | "longest-waiting" tie-break unspecified | tie by smallest label (measurable selection) |
| R1-4 | A04 | MINOR | UNCLEAR / COSMETIC | dependency audit | g^(4)_x not defined in the material | define g^(4)_x(c,o) = (k_c,o) with source |
| R1-5 | B04 | MINOR | UNCLEAR / COSMETIC | interchange naming | Laplace domain and tools | tower property, continuity from above, monotone convergence written out |
| R1-6 | B05 | MINOR | checklist wording | arithmetic | checklist's "means 5 vs 6" are service means; postpone holding-time means are 10/3 vs 15/4 | checklist C-33 note (not main.tex) |
| R1-7 | B | MINOR | UNCLEAR / COSMETIC | scope | cor:paper's feasibility-mask remark holds only for the set reading | parenthetical added |
| R1-8 | B | MINOR | UNCLEAR / COSMETIC | scope | say A3 is unused; holding-time backup argument | rem:notused rewritten |

### Phase 1.5 counterexample log
Attempts by both reviewers (none succeeded against the stated results): λ → ∞, λ ↓ 0, μ(o_1,1) = λ, cross-oncologist equalities, rate differences → 0, K = 2 with lost arrivals (after assignment and after ⊥), tied ages, assignment/postpone relabelling, many-to-one and arbitrary surjective relabellings, coarsest paper-type ζ = (L, |Idle|), p near 0 or 1. Removing surjectivity breaks lem:nec (acknowledged in def:exact). Indiscrete σ-algebra breaks the unrepaired def:exact (R1-1). λ = 0 or type-independent rates at both oncologists are outside the hypotheses.

## Fixes (Phase 2)
- **Fix 1 (R1-1).** BEFORE: "measurability requirements dropped", no target σ-algebra. AFTER: ζ(Y) ∪ {†} carries the discrete σ-algebra; laws are on it (× Borel for τ, R); paper-type ζ has countable image; the sentence after the definition says only parameter-measurability of g_x, Q is dropped; thm:main's proof says the distinguishing events are measurable because the space is discrete.
- **Fix 2 (R1-2).** BEFORE: prop:ground applied to the truncated model. AFTER: new paragraph in prop:onpath's proof: both models built from the same innovations and run under π°; they coincide until the first lost arrival; on 𝓔_j no arrival is lost through decision 3 nor before the sixth event when it is a departure; for every measurable history set C, Pr(𝓔_j ∩ {H_3 ∈ C} ∩ {L(X_3')=1}) is the same in both models and equals s_j/(λ+s_j)·Pr(𝓔_j ∩ {H_3 ∈ C}); dependency map updated.
- **Fixes 3–8 (MINOR).** As in the table.
- Compile: clean (8 pages).

## Round 2 (1 call; fix re-review + Phase 3.5, NOT blind, per D-012)
Thread `01a1bcf8-59fa-7b42-baf8-9e4f4b11b5ce`. Raw verdict **WARN**.
- Closure: R1-1, R1-2, R1-3, R1-4, R1-5, R1-7, R1-8 **CLOSED**. R1-6 **PARTIALLY CLOSED** (math verified; the checklist edit was outside the pasted material). The coupling argument was checked in detail and accepted.
- New: **R2-01** (UNCLEAR / LOCAL, MINOR): def:exact should require ζ measurable into its discrete image (a countable-image ζ built from a non-measurable set of elapsed times is not measurable; not paper-type, no effect on the theorem). Fixed after round 2 with the reviewer's wording ("require ζ to be measurable from the ground configuration measurable space into its discrete image") plus one sentence that paper-type ζ are measurable; **not re-reviewed**.
- Phase 3.5: no FATAL or CRITICAL issue occurred in any round, so no blind re-review of such fixes was needed; the round-2 call covered the closure checks (not blind).

## Acceptance gate
1. Zero open FATAL/CRITICAL: yes (none ever raised).
2. Explicit hypotheses, justified interchanges, discharged applications: yes after Fixes 1, 2, 5 (round 2 confirmed).
3. Big-O statements: none.
4. Counterexample pass executed on all key results: yes (log above).

**Gate: PASS.** main.tex set to `Status: checked`. Open after this run: R2-01 fix not re-reviewed (wording only); R1-6 fixed in research/checklist.md.

## Effort that ran
`model_reasoning_effort: xhigh` on all 3 calls; appliedCaps `features.multi_agent forced false`. No round 3, no blind review, no render gate (D-012).

## Post-audit edit 2026-11-08 (C-37 migration of C-01)
- 43 `\texttt{…}` references to C-01 labels renamed to C-01's new prefixed labels (`\texttt{def:config}` → `\texttt{c01:def:config}`, …), in main.tex and in the c33:cor:paper block of summary.tex. Wording only, no mathematical change, not re-reviewed. Compiles clean with the extended macros.tex.
- main.tex sha256 now 79633384a14606ead769aaae1efef406c269f1b94429cc871dfc7aa943467ea2.

## Diff-only re-review (C-39) · 2026-11-08
- **Route (D-012, 2026-11-08 amendment):** 1 fresh `mcp__codex__codex` call, `model: gpt-6-astra`, `model_reasoning_effort: xhigh`, `sandbox: read-only`, `features.shell_tool: false`. Material inline: per fix, the issue as the reviewer stated it (from this file), the before/after excerpt, and the full text of every statement the fix touches; not the whole proof. No retry, no second call.
- **appliedCaps (as returned):** `features.multi_agent forced false` (effort xhigh as requested). Reviewer-Model line: `unavailable`, so the model is `gpt-6-astra` by route only.
- **Fix covered:** R2-01 (MINOR, measurability of ζ in c33:def:exact). Before-text **reconstructed** from the round-2 note above (first sentence without the measurability clause; parenthetical without "and it is measurable, …"; the pre-fix main.tex was never committed); the prompt said so. After-text and touched statements (c33:def:paper, c33:def:exact and the paragraph after it, c33:thm:main with proof) from the current main.tex (sha256 79633384…7ea2, unchanged by C-39).
- **threadId:** `01a1beab-c266-7203-ac91-72d2013d0cf1`
- **Verdict: PASS.** R2-01 **CLOSED**: for paper-type ζ = h∘χ, ζ⁻¹(B) is a countable union of measurable χ-fibers, so any h is fine. Counterexample attempt: ζ(y) = (χ(y), 1_V(t(y))) with V non-Borel; it violates the new requirement and is not paper-type. The distinguishing events in thm:main stay measurable. No new issue. main.tex not changed.
