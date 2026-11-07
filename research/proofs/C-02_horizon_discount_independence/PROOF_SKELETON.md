# PROOF_SKELETON — C-02 horizon and discount independence

Target: `research/proofs/C-02_horizon_discount_independence/main.tex`. Built sequentially by the executor (Tier 3, no fan-out; the proof has 10 labeled results). This is extraction, not a validity verdict.

Coverage receipt: source units = {Sources, Claim, Status, B1, B2, Notation, def:seg, def:run, def:traj (+ measurability paragraph), def:abs, lem:seg, lem:ini, lem:sel, lem:charac (+ projection paragraph), lem:lift, thm:main, lem:path, lem:finite, cor:flow, cor:simpn, cor:trunc, Remarks, Corrections, Open risks}; all covered; `coverage_complete: true`.

## 1. Dependency DAG (edges = "uses")

- C-01 (checked): A1–A7, def:jh, def:step, prop:ground (+ proof internals: (I_ℓ), Cases 1–2, non-explosion, "Conclusion at a decision"), lem:lump (+ identification), thm:main (verification of (L0)–(L5)), cor:count.
- lem:seg ← C-01 lem:lump (construction, identification), (L0)–(L5).
- lem:ini ← C-01 prop:ground proof ((I_0), Case 1, Case 2, stopped-prefix induction), A7, lem:lump identification, (L4).
- lem:sel ← C-01 def:abstractions, def:actions; monotone class; randomization lemma.
- lem:charac ← prop:ground, lem:seg, lem:ini, measurability paragraph (localization at L_n), RCDs, π–λ.
- projection paragraph ← RCD existence, lem:sel(a), monotone class.
- lem:lift ← lem:sel(b,c), measurability paragraph, C-01 (I_ℓ)(ii), lem:charac.
- thm:main ← lem:charac + projection paragraph, lem:lift.
- lem:path ← def:run, (L2), (L4), C-01 controlled and jump–hold non-explosion, monotone convergence.
- lem:finite ← A2, A7, Tonelli.
- cor:flow ← thm:main, lem:path, lem:finite.
- cor:simpn ← lem:path (argument), thm:main, lem:finite (Poisson structure), A7; simpn code reading (smdp_env.py @8776bf0).
- cor:trunc ← C-01 cor:count + thm:main proof (F1), explicit (L3) with arr^K_j, prop:ground proof (unchanged clocks).

Cycle check: none. def:abs forward-references lem:seg (definition of Q^seg only; lem:seg does not use def:abs).

## 2. Assumption ledger

| Result | Hypotheses | Claimed discharge location |
|---|---|---|
| lem:seg | (L0)–(L5) for ψ_j | Notation ¶ (C-01 thm:main proof) |
| lem:ini | A7(a,b); (I_0); Case 1/2; (L1)–(L4) | proof of lem:ini, citing C-01 prop:ground proof |
| lem:sel | Γ Borel; g_x onto; A_G countable; κ_n kernel; standard Borel A | proof (a)–(c) |
| lem:charac | admissible π; κ_n abstract-policy version of RCD; prop:ground; lem:seg; lem:ini | proof; projection paragraph |
| lem:lift | lem:sel; (I_ℓ)(ii) unused U_n; {L_n=ℓ+1} ∈ G_ℓ | proof; measurability ¶ |
| thm:main | B1; C measurable ≥ 0; (c): V̄* < ∞ | proof |
| lem:path | non-explosion; (L2), (L4) | proof |
| lem:finite | E n(Y_init) < ∞; H<∞ or β>0 | statement |
| cor:flow | B1, B2 | proof |
| cor:simpn | B1; events = arrivals + completions (simpn) | proof; "Source of the convention" ¶ (assumed from C-14, not re-checked) |
| cor:trunc | truncated A1, A7 (W_k ≤ K) | proof |

Usage-minimal: A3 is used only through C-01's (L3); A6 only through B2/lem:r4.

## 3. Typed symbol table

- ψ = ψ_j : Y → Z_j measurable; Z_4 = ℕ²×{idle,1,2}² countable.
- S : standard Borel space of abstract segments (finite or infinite); r : S → ℕ∪{∞}; end : S → Z∪{†}; dur : S → [0,∞].
- st, st_0 : (Z×ℝ≥0)^ℕ → S measurable stopping maps.
- Σ_n : ground segment (or ◇ off D_n); Σ̄_n = ψ(Σ_n).
- D_n : event "n-th decision taken"; D̄_n ⊆ T_n measurable.
- T = S × Π((A∪{◇})×(S∪{◇})); T_n finite product; h̄_n ∈ T_n; ā_n ∈ A∪{◇}.
- Q^seg : kernel Γ → S (β-free); Q^ini : kernel Z → S; μ̄_0 : probability on S.
- κ_n : kernel T_n → A∪{◇}; π̄ = (κ_n); P̄^{π̄}_{μ̄} : law on T.
- σ̄ : {M̄} → A selector; s : feasible pairs → A_G selector; F_n : T_n×[0,1] → A∪{◇}.
- t_n ∈ [0,∞] segment start times; E(υ) actual segment indices; C_{H,β}, C^sim_H : T → [0,∞].
- L_n : transition index of n-th decision (C-01 notation).

## 4. Canonical quantified statements

- thm:main: ∀ j∈{1..4}, ∀ admissible π ∃ abstract π̄^π: Law_π(Υ) = P̄^{π̄^π}_{μ̄_0}; ∀ abstract π̄ ∃ admissible π̄↑: Law_{π̄↑}(Υ) = P̄^{π̄}_{μ̄_0}; ∀ measurable C ≥ 0: V* = V̄*; ∀ ε ≥ 0 (V̄* < ∞): ε-optimality transfers both ways. Initial law fixed.
- cor:flow: ∀ H ∈ (0,∞], ∀ β ≥ 0, ∀ j: same, with C = C_{H,β}; finiteness under E n(Y_init) < ∞ and (H<∞ or β>0).
- cor:simpn: ∀ H < ∞: same with C = C^sim_H; finite bound (E n_0 + λH + 1)(H + 1/λ).
- cor:trunc: ∀ K ∈ ℕ: thm:main, cor:flow on the K-truncated model.

## 5. Micro-claims (main ones)

- MC-1 (lem:seg): ψ-image of P_G(·|x,a) = Q^seg(·|ψ(x),g_x(a)) ∀ feasible (x,a). Rule: lem:lump identification + (L4).
- MC-2 (lem:ini): Law(ψ(Σ_0)|G_0) = Q^ini(·|ψ(Y_init)). Rule: (I_0) + Case 2 induction + π–λ.
- MC-3 (lem:charac): marginal of h̄_{n+1} = Law(h̄_n,ā_n) ⊗ segment kernel. Rule: prop:ground on {L_n=ℓ+1} + tower + countable sum.
- MC-4 (projection): RCD can be repaired into an abstract-policy kernel. Rule: monotone class, null-set modification.
- MC-5 (lem:lift): Law(ā_n|h̄_n) = κ_n under the lift. Rule: U_n fresh given H_ℓ (C-01 (I_ℓ)(ii)), Fubini.
- MC-6 (lem:path): holding intervals partition [0,∞) a.s. Rule: non-explosion (controlled; jump–hold).
- MC-7 (cor:simpn): event times of ground run = jump times in abstract segments. Rule: ψ coordinatewise on jump–hold sequence.

## 6. Limit-order map

No asymptotic statements. Only H → ∞ appears in the long-run-average remark (limsup over rational H; measurability only).
