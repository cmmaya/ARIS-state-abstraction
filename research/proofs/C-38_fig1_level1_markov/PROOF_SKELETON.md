# PROOF_SKELETON — C-38

Source units (frozen, source order): def:conf, def:prim, def:step, rem:appt, as:draws (G1), as:obs (G2), as:init (G3), lem:struct, lem:tail, "sequential reading of draws", lem:fin, thm:ground, cor:info, lem:image, lem:lump, lem:r4, def:psi, thm:r134, as:f2 (G4), cor:r2. Extracted sequentially by the executor (no fan-out); coverage complete. Validity verdicts come from the Codex rounds in PROOF_AUDIT.md, not from this file.

## Dependency DAG (uses)
- lem:struct ← def:conf, def:prim, def:step; C-03 def:resid, lem:race
- lem:tail ← (elementary)
- lem:fin ← lem:struct, lem:tail, sequential reading, SLLN
- thm:ground ← G1, G2, G3, lem:struct, lem:tail, lem:fin, C-03 lem:race, def:resid
- cor:info ← thm:ground
- lem:image ← Ionescu–Tulcea, π–λ
- lem:lump ← lem:image, lem:fin(c), lem:struct(c)
- lem:r4 ← lem:fin(b), C-01 lem:r4 (Tonelli)
- thm:r134 ← lem:struct(d), lem:lump, lem:r4, thm:ground, C-03 lem:memo
- cor:r2 ← thm:ground, G4 (assumption: C-05 thm:f1 conclusion on this M1, β = 0)
No cycles (forward references in cor:info are conditional).

## Assumption ledger
| Result | Hypotheses | Where discharged (location pointer) |
|---|---|---|
| thm:ground | G1, G2, G3 | stated as assumptions; base case from G3(b); fresh draws from G1+G3(a) via lem:tail |
| thm:r134 kernel identity | G1 | struct(d) for (M2),(M3); (M1) via memo for e |
| thm:r134 conditional | G1–G3 | thm:ground(b) |
| cor:r2 | G1–G3, G4 | G4 assumed (C-35 to prove); domain 𝔇_0 shown in the R2 paragraph |

## Canonical statements
- thm:ground: ∀ admissible π, ∀ℓ (on existence): Law(ρ_ℓ | H_ℓ) = ⊗_i F_{f_i}^{[a_i]}; ∀n, on {n-th decision}: Law(stopped evolution | G^d_n) = P_M1(·|x_n,a_n) a.s.
- thm:r134: ∀β ≥ 0 ∃ kernel Q_β: ∀x ∈ 𝔇, t(x) ≤ 480, ∀a ∈ A(x): P^tri((ψ(X'),τ,R^tok,R^case) ∈ ·|x,a) = Q_β(·|ψ(x),a); and conditional form under G1–G3.
- cor:r2: β = 0; under G1–G4, ∀ admissible π, on {n-th decision}: Law(φ_1(X'),τ,R^tok | G^d_n) = Q_1(·|φ_1(x),ℓ_1(x,a)) a.s.

## Micro-claims (selection)
- MC-1 every action makes Y_0 urgent ⊢ constraint (d) + availability in A(y).
- MC-2 non-urgency is preserved by the flow ⊢ (d), (e), guards read no t/stamp except availability.
- MC-3 κ carried by 𝒴 ⊢ survivor factors F̄(a+s) = F̄(a)Ḡ(s).
- MC-4 drains finite ⊢ ≤ 1 controlled start + 6 immediate firings per case.
- MC-5 decisions ≤ 7𝒦_u ⊢ failed assignment ↦ distinct Observation start.
- MC-6 N ≤ D+16|C(x)|+1 ⊢ next arrival makes sch feasible or crosses 480.
- MC-7 new durations independent of history and old residuals ⊢ lem:tail at the pre-read index.
- MC-8 e can be deleted ⊢ F_A^{[e]} = F_A (memo).

## Limit-order map
No asymptotic statements.
