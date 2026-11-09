# PROOF_SKELETON — C-33

Ledger built sequentially (Tier 3; 6 labelled results, one shard). Extraction only; validity is the reviewers' call (PROOF_AUDIT.md).

## Dependency DAG (acyclic)
- c33:def:paper, c33:def:exact, c33:def:witness: C-01 def:config, def:dyn
- c33:lem:nec ← def:exact
- c33:lem:laws ← C-01 def:dyn, def:jh, def:step, cor:count (truncated arrivals); A1, A2, A5
- c33:thm:main ← lem:nec, lem:laws, def:paper, def:witness
- c33:cor:paper ← lem:laws
- c33:prop:onpath ← C-01 prop:ground (A1, A2, A4, A5, A7; unbounded), lem:laws; truncated case: pathwise coupling
- c33:prop:num ← lem:laws, D-011

## Assumption ledger
| Result | Hypotheses | Discharge location |
|---|---|---|
| lem:nec | ζ exact / next-state exact; Mom(x), Mom(x'); ζ(x) = ζ(x') | statement |
| lem:laws | witness x_j; K ≥ 2 if truncated; ⊥ allowed for (b) | def:witness; statement |
| thm:main | A1, A2, A5, A6; μ(o,1) ≠ μ(o,2) for some o; ζ paper-type | reduction to o_2 in proof; def:witness gives lem:nec's hypotheses |
| cor:paper | thm:main's assumptions, μ(o_2,1) ≠ μ(o_2,2) (or exchanged) | statement |
| prop:onpath | + A4, A7 (empty start) | C-01 prop:ground; coupling paragraph |
| prop:num | D-011 rates | statement |
Used vs stated: A3 unused; A6/β unused in thm:main (next-state marginal only).

## Typed symbols
- λ > 0, p ∈ (0,1), μ(o,k) > 0 (rates; Exp parametrized by rate)
- s_j = μ(o_1,1) + μ(o_2,j), r_j = μ(o_2,j) : scalars > 0
- L(y) ∈ N, Idle(y) ⊆ O, χ(y) ∈ N² × 2^O
- ζ = h∘χ with L = ℓ∘ζ, |Idle| = ι∘ζ; image countable, discrete σ-algebra
- 𝔏(x), 𝔐(x): sets of probability measures
- D: first-departure index; q = λ + s_j; τ = S_D
- π°: deterministic policy; 𝓔_j: path event; H_3, 𝒢_3 = σ(H_3)

## Canonical statements
- thm:main: ∀ λ>0, p∈(0,1), μ>0 with ∃o μ(o,1)≠μ(o,2), ∀ β≥0, ∀ K≥2 or K=∞, with or without ⊥, ∀ paper-type ζ: ¬(∃ A♯, Ā(·), onto g_x, Q with (E) for the next-state marginal).
- lem:laws: ∀ j, ∀ witness x_j: P_G(L(X')=1 | x_j, assign) = s_j/(λ+s_j), |Idle(X')|=1 a.s., τ ~ Exp(s_j); P_G(|Idle(X')|=2 | x_j, ⊥) = r_j/(λ+r_j), τ ~ Exp(λ+r_j).

## Micro-claims (key)
- MC-1: before the first departure, q constant and departure weight s_j/q (def:dyn).
- MC-2: {L(X')=1} = {D=1} (first arrival accepted since W_k ≤ 1 < K).
- MC-3: Laplace transform by tower property + monotone convergence; uniqueness gives Exp(s_j).
- MC-4: under ⊥, N = 1 and |Idle(Y_1)| = 2 iff o_2 departs.
- MC-5: surjectivity ⇒ equal law sets (lem:nec).
- MC-6: t ↦ t/(λ+t) strictly increasing.
- MC-7: coupling: truncated = unbounded on 𝓔_j through the sixth event when it is a departure.

## Limit-order map
No asymptotic statements.
