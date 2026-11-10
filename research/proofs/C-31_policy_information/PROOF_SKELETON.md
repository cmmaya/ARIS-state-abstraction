# PROOF_SKELETON — C-31 (policy information on Fig. 2)

Built by the executor sequentially (Tier 3; small proof, 9 source units). Source units: S1 Sources, S2 Claim, S3 Assumptions P1–P2, S4 Def c31:def:ov, S5 Def c31:def:F, S6 Lemma c31:lem:sub, S7 Lemma c31:lem:det, S8 Thm c31:thm:main + Rem c31:rem:mono, S9 Def c31:def:arec + Lemma c31:lem:reduce + Cor c31:cor:opt + Rems c31:rem:path, c31:rem:init. coverage_complete = true (source units only; not a validity claim).

## Dependency DAG (acyclic)
- c31:lem:sub ← c31:def:ov, c31:def:F, C-03 transition filtration (G_ℓ, L_n stopped σ-fields; C-02 measurability paragraph)
- c31:lem:det ← P1, P2, C-03 c03:def:dyn, C-05 c05:def:f2abs, C-01 c01:def:config (labels)
- c31:thm:main ← c31:lem:sub, c31:lem:det, C-05 c05:thm:f2 (2nd display), C-01 c01:thm:main (2nd display), tower / π–λ
- c31:lem:reduce ← C-02 c02:def:traj, c02:def:abs, c02:lem:sel(a), c02:lem:path; regular conditional laws; Tonelli
- c31:cor:opt ← c31:lem:sub, c31:lem:det, c31:lem:reduce, C-02 c02:lem:sel(b)(c), c02:lem:lift, c02:lem:path, c02:cor:flow

## Assumption ledger (location pointers only)
- P1 (C-03 E1–E5, A ∈ Xe): used in lem:det(a) (ε = ⋆), thm:main via c05:thm:f2.
- P2 (empty start): used in lem:det(b) (every service started by a recorded decision); E6 / A7 satisfied (stated in C-03, C-01).
- C-02 setting (C-01 A1–A7, empty start): cor:opt, lem:reduce.

## Canonical statements
- lem:sub: ∀ admissible π, ∀n: r_n is G^-_n-measurable (stopped), (r_n, a_n 1_{D_n}) is G^d_n-measurable; ∀ F-based π: π admissible.
- lem:det: ∀ admissible π, ∀n, on D_n: φ(x_n) = Φ_n(r_n), g^φ_{x_n}(a_n) = Γ_n(r_n, a_n), Φ_n, Γ_n Borel.
- thm:main: ∀β ≥ 0, ∀ admissible π, ∀n: Law(φ(X'), τ, R | F^d_n) = Q_β(· | φ(x_n), g(a_n)) a.s. on D_n; same for ψ_3, ψ_4 (all-exponential), ψ_4 also given σ(O_n, a_n).
- lem:reduce: ∀H ∈ (0,∞], β ≥ 0, ∀ abstract π̄ ∃ record-based π̄' with equal E[C_{H,β}].
- cor:opt: ∀H, β: inf_{F-based} J = inf_{admissible} J = abstract inf; lifts of record-based reductions of (ε-)optimal abstract policies are F-based and (ε-)optimal.

## Micro-claims (selection)
- MC-1 (lem:sub): T_d, x_d, a_d for d < n are G_ℓ-measurable on {L_n = ℓ+1}. Rule: stopped σ-fields, L_d ≤ ℓ.
- MC-2 (lem:det b): busy o serving c at x_n ⇒ ∃! d < n with a_d = (c,o), σ_o(x_n) = T_n − T_d. Rule: Δ sets σ = 0, flow adds time, only dep resets; empty start; labels fresh.
- MC-3 (thm:main): tower from G^d_n to F^d_n with localization over ℓ.
- MC-4 (lem:reduce): law of (r̄_n, ā_n, Σ̄_n) equal under π̄ and π̄' by induction; cost additive over segments with term_n a function of (r̄_n, Σ̄_n).
- MC-5 (cor:opt a): lift a_n = s(x_n, F°_n(r̄_n, U_n)) is a function of (r_n, U_n).

## Limit-order map
No asymptotic statements.
