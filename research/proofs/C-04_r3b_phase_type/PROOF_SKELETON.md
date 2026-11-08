# PROOF_SKELETON — C-04 (R3b phase-type exactness)

Target: research/proofs/C-04_r3b_phase_type/main.tex. Built by the executor (Tier 3, sequential, one pass over the 19 source units below). Extraction only: no unit is marked valid here; validity is the reviewer's call (PROOF_AUDIT.md).

## Source units (frozen, source order)
Sources, Claim, Status, P1 as:structure, P2 as:ph, P3 as:dec, P4 as:obj, P5 as:init, P6 as:pol, Def def:ph, Def def:config, Def def:dyn, Def def:kappa, Def def:step, Def def:info, Lemma lem:ph, Lemma lem:race, Lemma lem:real, Prop prop:markov, Lemma lem:lump, Def def:r3b, Thm thm:r3b, Cor cor:count, Prop prop:belief, Prop prop:obs, Prop prop:uniform, Remark rem:scope, Corrections, Open risks.
Coverage receipt: planned = completed = all units above; failed = uncovered = none; coverage_complete = true (source-unit execution only, not obligation completeness).

## 1. Dependency DAG (edges = "uses")
- lem:ph ← def:ph, P2
- lem:race ← lem:ph, P2 (independence)
- lem:real ← lem:race, P2, def:kappa
- prop:markov ← lem:real, P1–P3, P5(a)(b), P6, def:info, def:step; C-01 Lemma R4 (import)
- lem:lump ← def:step, lem:real(c)
- thm:r3b ← prop:markov, lem:lump, def:r3b, def:kappa
- cor:count ← thm:r3b (proof), lem:race–prop:markov (unchanged under truncation)
- prop:belief ← lem:ph(b)(c), lem:race(iii)(iv), P5(c), P6
- prop:obs ← prop:belief, lem:ph(a)(b)(c)(d), C-03 Def inter-event kernel, C-03 Lemma memorylessness, C-03 Prop ground (structure)
- prop:uniform ← def:step, prop:markov(a), C-03 Prop ground(a), Fig. 2 parameters
- rem:scope ← thm:r3b, prop:obs, prop:uniform, P6
No cycles (all edges point to earlier units or to imports C-01/C-03, which do not cite C-04).

## 2. Assumption ledger (where the paper claims discharge)
| Result | Hypothesis | Claimed discharge |
|---|---|---|
| lem:race | independent chains, deterministic starts, certain absorption | P2; statement |
| lem:real(a) | conditional phase-chain invariant + unused innovations | hypothesis of (a); restored in proof of (a) |
| prop:markov | P5(a)(b) at ℓ=0 | base case |
| prop:markov | policy measurable w.r.t. Ĝ⁻ₙ | P6 |
| lem:lump (M1)–(M3) | factorization | thm:r3b proof |
| thm:r3b | reward = R | C-01 Lemma R4 via prop:markov(c) |
| prop:belief | P5(c) | base case |
| prop:obs(b) | C-03 kernel hypotheses: non-atomic laws, F̄>0 | lem:ph(a)(b) |
| prop:uniform | D ⟂ T_A | prop:markov(a); C-03 Prop ground(a) |

## 3. Typed symbol table
- f ∈ Fam = {A} ∪ O×{1,2}: duration family. (α_f, T_f): PH representation, α_f ∈ Δ([m_f]) row vector, T_f ∈ ℝ^{m_f×m_f} sub-generator; t_f = −T_f 1 ∈ ℝ^{m_f}_{≥0}.
- P_f(s) = e^{T_f s} ∈ ℝ^{m_f×m_f}_{≥0}, s ≥ 0.
- b_f(a) ∈ Δ([m_f]): phase belief at elapsed time a ≥ 0.
- ŷ ∈ Ŷ: augmented configuration (standard Borel). ϖ: Ŷ → 𝒴 forgets phases.
- χ(ŷ,s,j'): flow by s + phase overwrite. ŵ arr, dep: event maps. Ĵ_A, Ĵ_o: event kernels.
- w_i(ŷ,s,j') ≥ 0: race weight; κ̂: kernel Ŷ → ℝ≥0 × Ŷ.
- Δ̂(x̂,a,·): kernel (random initial phase). P̂, P̂^tri: step laws.
- Ĝ_ℓ ⊇ 𝒢_ℓ: phase-informed vs observed histories; Ĥ_ℓ, 𝓗_ℓ add policy draws. Ĝ^d_n excludes the new service's initial phase.
- ψ_R3b, φ_PH: abstractions; 𝒵^R3b standard Borel, 𝒵^PH countable. Q^ψ_β: abstract kernels.
- No symbol changes meaning across units (executor's extraction; not a validity claim).

## 4. Canonical quantified statements
- thm:r3b: ∀ β ≥ 0, ∀ ψ ∈ {ψ_R3b, φ_PH}, ∃ kernel Q^ψ_β on Γ^ψ such that ∀ x̂ ∈ Ŷ with Mom(x̂), ∀ a ∈ A(x̂): P̂^tri((ψ(X̂'),τ,R) ∈ · | x̂,a) = Q^ψ_β(· | ψ(x̂), g_x̂(a)); and ∀ phase-informed admissible π, a.s. at every decision n: Law(ψ(X̂'),τ,R | Ĝ^d_n) = Q^ψ_β(· | ψ(x̂), g_x̂(a)).
- prop:markov(b): ∀ phase-informed admissible π, ∀ n, a.s. on {n-th decision}: Law(stopped sequence | Ĝ^d_n) = P̂(· | x̂, a).
- prop:belief: ∀ history-only admissible π, ∀ ℓ: conditionally on 𝓗_ℓ, phases ⟂ with laws b_{f_i}(a_i).
- prop:obs(b): ∀ history-only admissible π, ∀ n: Law(observed stopped sequence | 𝒢^d_n) = C-03 P_G(· | x, a) with F_f = PH(α_f,T_f).
- cor:count: ∀ K ∈ ℕ: |{0..K}² × B̂_{o1} × B̂_{o2} × [m_A]| = (K+1)²(1+Σ_k m_{o1,k})(1+Σ_k m_{o2,k}) m_A; = 503,424 at K = 5 with orders 27, 48, 75, 108.
- prop:uniform: for the stated (x, a): P(o₁ idle in X', τ ≤ 2) = 0 (U(2,4)) vs ∫₀² P(D<t) e^{−t/10}/10 dt > 0 (Erlang(27,9)).

## 5. Micro-claims (sequent form, with claimed discharge)
- MC-1 (lem:ph a): finite CTMC ⊢ lower-right block of exp(generator) = e^{Ts}. Rule: block-triangular series.
- MC-2 (lem:ph b): T = −cI + N, N ≥ 0 ⊢ e^{Ts} ≥ e^{−cs} I. Rule: commuting exponentials, nonnegative series.
- MC-3 (lem:race iii): condition on independent X_i ⊢ Markov property at fixed s for others. Rule: Fubini + monotone class.
- MC-4 (lem:real a): regular conditional law given 𝓗 ⊢ deterministic starting phases. Rule: standard Borel spaces.
- MC-5 (prop:markov a): new service path unused on {s_f = j} ⊢ phase chain from α_f, independent. Rule: counter argument (as C-03).
- MC-6 (prop:markov b): tower property + measurability of P̂ in (x̂,a) ⊢ conditional law given Ĝ^d_n.
- MC-7 (lem:lump): Mom does not read phases ⊢ immediate branch deterministic.
- MC-8 (thm:r3b M1): w_i reads only families + phases; event images factor ⊢ κ̄ exists.
- MC-9 (prop:belief): Bayes over phases with β_l P(s) 1 > 0 ⊢ b(a_l + s).
- MC-10 (prop:obs b): mixture over b(a) ⊢ C-03's κ.
- MC-11 (prop:uniform): D ≥ 2 a.s. under U(2,4); Erlang CDF > 0 on (0,2] ⊢ separation.

## 6. Limit-order map
No asymptotic statements. Only limits: monotone convergence of the reward series (non-positive terms), S_i → ∞ a.s. (lem:real c).
