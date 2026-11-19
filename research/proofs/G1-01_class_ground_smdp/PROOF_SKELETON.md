# PROOF_SKELETON — G1-01

## Dependency DAG (acyclic)
- def:class → as:dur (M1), as:obs (M2), as:init (M3), def:config → def:dyn → def:kappa → def:step
- lem:real ← c03:lem:race, c03:def:resid, M1, def:kappa, second Borel–Cantelli
- thm:ground ← lem:real, M1–M3, def:dyn, def:step, Ionescu–Tulcea, π–λ
- prop:latent ← thm:ground(a), c03:lem:memo
- lem:accrual ← lem:real(c), Tonelli
- Tests (§6, §7) use all the definitions; no result depends on them.

## Assumption ledger
- thm:ground uses:
  - M1: decision step and lem:real(a);
  - M2: π_n is measurable in (G_ℓ, U_n);
  - M3: base case;
  - an admissible policy.
  All are discharged in the proof of thm:ground.
- lem:real(a): conditional independence of the residuals and fresh innovation tails is the lemma's hypothesis; thm:ground(a) discharges it by induction.
- prop:latent: thm:ground(a); atomless families (def:class ii, iv).
- lem:accrual: non-explosion (lem:real(c)); w ≥ 0.

## Canonical statements
- For every M ∈ 𝔐_F2 and every admissible π, under M1–M3:
  - for every ℓ, the belief invariant holds;
  - for every n, on the event that an n-th decision is taken, Law(stopped evolution | G^d_n) = P_M(·|x_n, a_n) a.s.;
  - for every t < ∞, the number of transitions in [0, t] is finite a.s.
- For every ℓ, every clock slot i and every H_ℓ-measurable Z: P(i running, ρ_i = Z) = 0.
