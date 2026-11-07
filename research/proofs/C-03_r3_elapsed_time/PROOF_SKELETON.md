# PROOF_SKELETON — C-03 (R3 on elapsed time)

Built sequentially by the executor (Tier 3, no fan-out). Extraction only; no validity verdicts.
Source units: main.tex §Source text, §Claim, §Assumptions (E1–E7, Interp. I), §Notation (Defs 1–5), §Proof (Lemmas memo, race, real, lump; Props ground, latent, counter, residual; Thm r3; Cor info; Remarks paper, a4). Coverage: all units read (coverage_complete: true).

## 1. Dependency DAG (uses →)
- lem:memo → def:resid
- lem:race → def:resid; Fubini; π–λ
- lem:real (a,b,c) → lem:race, def:kappa, E2; second Borel–Cantelli
- prop:ground (a,b,c) → lem:real, E1–E4, E7, def:step; C-01 structure
- prop:latent → prop:ground(a), lem:memo, regular conditional laws
- lem:lump → def:step, lem:real(c), Ionescu–Tulcea, π–λ
- thm:r3 → lem:memo, lem:lump, prop:ground(b,c), C-01 Lemma R4
- cor:info → thm:r3 (and C-01 Thm main), tower property
- prop:counter → lem:real(b), lem:memo, E2 (simpn Fig. 2 laws)
- prop:residual → case analysis of prop:counter (pathwise)
No cycles detected.

## 2. Assumption ledger (claimed discharge locations)
- E7(a,b) → base case of prop:ground(a).
- Admissibility of configurations → def:config; preservation: def:kappa paragraph, def:step note on Δ.
- No atoms (E2) → lem:race ties; prop:latent non-atomic conditional law.
- Interp. I → used only for the textual link Def. 2 paragraph ↔ E3 (rem:a4); not used in any proof.
- C-01 Lemma R4 (pathwise, needs non-explosion + finite initial population) → def:step note; thm:r3 proof.

## 3. Typed symbols
- F_A, F_{o,k}: probability laws on (0,∞), no atoms. F̄: survival, [0,∞)→[0,1].
- F^{[a]}: residual law, defined for F̄(a)>0.
- 𝔛 ⊆ {A} ∪ (O×{1,2}): exponential families.
- y=(W,B,e,m) ∈ 𝒴°: admissible ground configuration; a_i(y): elapsed of clock i.
- κ: kernel 𝒴° → ℝ≥0 × 𝒴°. P_G, P^tri_G: step laws. ψ_R3: 𝒴° → 𝒵 (⋆ for deleted).
- 𝒢_ℓ (observed), ℋ_ℓ = 𝒢_ℓ ∨ σ(U_1..U_d(ℓ)).

## 4. Canonical statements
- thm:r3: ∀β≥0 ∃ kernel Q_β on Γ s.t. ∀ admissible x with Mom(x), ∀a∈A(x): P^tri_G((ψ_R3(X'),τ,R)∈·|x,a) = Q_β(·|ψ_R3(x),a); and ∀ admissible policy, a.s. at every decision: Law(ψ_R3(X'),τ,R | 𝒢_n) = Q_β(·|ψ_R3(x),a).
- prop:latent: ∀ admissible policy, ∀ℓ, ∀ running clock i, ∀ ℋ_ℓ-measurable Z: P(ρ_i = Z) = 0; Law(ρ_i|𝒢_ℓ) = F_i^{[a_i]}.
- prop:counter: on simpn Fig. 2 laws, P(τ≤1 | x_σ, a) = (1−e^{−0.1})·clip((σ−1)/2), σ∈[0,2).
- prop:residual: in the calendar state, τ = max(ρ_A, 0.7) for the given residuals.

## 5. Micro-claims (selection)
- MC-1: lem:race product formula on rectangles, then π–λ in C.
- MC-2: κ is a probability kernel carried by 𝒴°.
- MC-3: event step preserves the belief invariant (lem:real a).
- MC-4: realization ⇒ non-explosion of κ-chain (lem:real b,c).
- MC-5: decision step: new service residual law F_{o,k}=F^{[0]}, independent (prop:ground a).
- MC-6: (K1) for ψ_R3 via lem:memo and commutation of θ, arr, dep.
- MC-7: τ = max(R_A, R_1) on {max < R_2}; {τ≤1} = {R_A≤1, R_1≤1}.

## 6. Limit-order map
No asymptotic statements. Only a.s. statements and one SLLN-free divergence (Borel–Cantelli).
