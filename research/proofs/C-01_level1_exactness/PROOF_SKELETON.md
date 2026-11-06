# PROOF_SKELETON — C-01 (main.tex after round-1 fixes)

Ledger built sequentially (Tier 3: one file, 9 labelled source units). Coverage: all units below → `coverage_complete: true` (execution coverage only).

Source units: A1–A7 (assumptions), Def config/dyn/jh/step/abstractions/actions, lem:race, prop:ground, lem:r4, rem:lump, lem:lump, thm:main, cor:count.

## 1. Dependency DAG
```
A2 ──► lem:race ──► prop:ground ◄── A4, A5, A7, non-explosion(Def jh)
A7, non-explosion ──► lem:r4
Def jh, (L0)-(L5), π–λ, Ionescu–Tulcea ──► lem:lump
prop:ground, lem:r4, lem:lump, A3 ──► thm:main ──► cor:count
```
Acyclic. No result uses a later one, except that rem:lump uses lem:r4's setting (no dependency on the theorem).

## 2. Assumption ledger (location pointers only — not validity judgments)
| Result | Hypothesis | Claimed discharge |
|---|---|---|
| lem:race | independent exponentials, ρ_i > 0 | statement; applied in prop:ground Case 2 via invariant (I_ℓ) |
| prop:ground | (I_0) | A7 + A2 |
| prop:ground | fresh U_n independent | A2, A4; Case 1 |
| prop:ground | fresh η, marks independent | A2; partition over H_ℓ-measurable index (Case 1/2) |
| prop:ground | finitely many transitions in bounded time | ≤3 decisions between events + non-explosion (Sec. model) |
| lem:r4 | Tonelli: non-negative, σ-finite | proof of lem:r4 |
| lem:r4 | finitely many cases at each u | A7 + non-explosion |
| lem:lump | (L0) | Def abstractions "Measurable structure", Def actions Γ_j |
| lem:lump | (L1) | (F1) in thm:main |
| lem:lump | (L2) | per-j paragraphs of thm:main |
| lem:lump | (L3) | (F1)+(F2) display in thm:main; A3 for ξ |
| lem:lump | (L4) | thm:main "(L4)" paragraph |
| lem:lump | (L5) | per-j paragraphs + Def actions (onto) |
| cor:count | initial W_k ≤ K | corollary statement (added) |

Usage-minimal: μ(o,k) > 0 is not used for exactness, only for finite service durations. λ > 0 is used (q > 0). p ∈ (0,1) is not needed for exactness.

## 3. Typed symbol table
- y ∈ 𝒴: ground configuration (W, B, e, m); standard Borel.
- θ_u: 𝒴 → 𝒴, semiflow on ages/elapsed times.
- q: 𝒴 → [λ, q_max], total event rate; q_max = λ + 2 max μ.
- J: kernel 𝒴 → 𝒴 (jump kernel; was K in round 1).
- κ_G: kernel 𝒴 → ℝ≥0 × 𝒴.
- n: 𝒴 → ℕ; Mom: 𝒴 → {0,1}.
- A(x), Δ(x,a), ⊥; g^{(j)}_x: A(x) → Ā_j(ψ_j x), onto.
- ψ_j: 𝒴 → 𝒵_j, j = 1..4; φ = ψ_4, 𝒵_4 = ℕ² × {idle,1,2}².
- ω: finite counting measure on {1,2}×ℝ≥0 (sorted atom list).
- P_G(·|x,a): law of stopped sequence Σ; P_G^tri: law of (X', τ, R).
- Q_{j,β}: kernel Γ_j → (𝒵_j ∪ {†}) × [0,∞] × [−∞,0].
- β ≥ 0 discount rate; K ∈ ℕ queue cap (corollary only).
- H_ℓ ⊇ G_ℓ: enlarged / observed σ-fields at transition ℓ; L_n: index of n-th decision.

## 4. Canonical quantified statements
- **thm:main**: ∀ parameters (λ>0, p∈(0,1), μ>0, Ξ, ν), ∀β≥0, ∀j∈{1,2,3,4}, ∃ kernel Q_{j,β} on Γ_j such that ∀ feasible (x,a): P_G^tri((ψ_j X', τ, R) ∈ ·|x,a) = Q_{j,β}(·|ψ_j x, g^{(j)}_x a); and ∀ admissible policy, ∀n, a.s. on {n-th decision exists}: Law(ψ_j X', τ, R | G_n) = Q_{j,β}(·|ψ_j x, g^{(j)}_x a).
- **cor:count**: ∀K∈ℕ, on the K-truncated model with initial W_k ≤ K: same conclusion; |{0..K}²×{idle,1,2}²| = 9(K+1)²; |Mom subset| = 5((K+1)²−1).
- No O(·)/Θ(·) statements. Limit-order map: empty.

## 5. Micro-claims (selection; full list follows the ledger rows)
- MC-1: (I_ℓ) ⊢ (I_{ℓ+1}) at a decision. Rule: U_n and η_{s+1} unused ⇒ independent of H_ℓ ∨ residuals. Discharge: Prop. Case 1.
- MC-2: (I_ℓ) ⊢ (I_{ℓ+1}) at an event, and the conditional law of the next pair = κ_G(Y*_ℓ, ·). Rule: lem:race conditionally. Discharge: Prop. Case 2.
- MC-3: law given H_{ℓ+1} is a function of (x,a) ⊢ the same law given G_{ℓ+1}. Rule: tower property, G ⊆ H. Discharge: Prop. conclusion.
- MC-4: (L1)–(L3) ⊢ Law(V_{r+1}) = Law(V_r) ⊗ κ. Rule: tower property. Discharge: lem:lump.
- MC-5: finite-dim laws ⊢ the sequence law. Rule: π–λ. Discharge: lem:lump.
- MC-6: R = Σ over holding intervals. Rule: countable additivity / MCT, non-explosion when N = ∞. Discharge: lem:lump.
- MC-7: (F2) for j = 1..4. Discharge: per-j paragraphs of thm:main.
