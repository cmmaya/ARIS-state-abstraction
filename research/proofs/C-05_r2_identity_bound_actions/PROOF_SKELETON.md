# PROOF_SKELETON — C-05 (R2 with identity-bound actions)

Built by the executor sequentially (Tier 3). Source units (frozen, source order): U1 Claim/Status; U2 §3 Def. hom; U3 §4 Def. f2abs + measurable structure; U4 Thm f2 + proof; U5 Def. f2pool + Prop. f2pool; U6 Prop. con2; U7 Rem. simpnf2, c33; U8 §5 Thm sym; U9 §6.1 M1 + Assumption F1 (as:m1); U10 Def. f1prof, f1lab; U11 Lemma f1inv; U12 Prop. f1mask; U13 Assumption F2 (as:fm1) + Rem. inspect; U14 Thm f1; U15 Prop. neces + Rems; U16 Corrections/Open risks.
Coverage receipt: planned U1–U16, completed U1–U16, failed none, coverage_complete = true (source-unit coverage only; not a claim of obligation completeness or validity).

## 1. Dependency DAG
- C-03 {E1–E6, Def resid, config, dyn, kappa, step, Lemma memo, Lemma lump (K1–K3), Prop ground(b)} → Thm f2, Prop f2pool
- Def f2abs → Thm f2; Def f2pool → Prop f2pool
- Prop con2: no dependencies (counting)
- Def hom → Thm sym → Thm f1
- M1 description + Assumption F1 → Lemma f1inv → Prop f1mask → Thm f1
- Assumption F2 → Thm f1 (as S6)
- M1 description (step, _fire_pending) → Prop neces
No cycles. C-02 used only in a remark (no edge into a theorem).

## 2. Assumption ledger (location pointers only)
| Result | Hypothesis | Claimed discharge |
|---|---|---|
| Thm f2 | C-03 E1–E6 | assumed (statement) |
| Thm f2 | (K1) | proof, "(K1)" paragraph; case ψ12 paragraph |
| Thm f2 | (K2) | proof "(K2)" |
| Thm f2 | (K3) incl. onto, ⊥ ⇔ ⊥, Δ̄ Borel, Γ̄ Borel | proof "(K3)" |
| Thm f2 | standard Borel image | §4 "Measurable structure" |
| Prop f2pool | F_{o1,k}=F_{o2,k} | statement |
| Prop f2pool | (K1)–(K3) | proof |
| Thm sym | (S1)–(S7) | statement |
| Thm f1 | (S1),(S2) | Lemma f1inv |
| Thm f1 | (S3),(S4),(S5) | Prop f1mask |
| Thm f1 | (S6) | Assumption F2 (UNVERIFIED by proof; Rem. inspect is supporting reading) |
| Thm f1 | (S7) | proof of Thm f1 (canonical section) |
| Lemma f1inv, Prop f1mask | Assumption F1 (a),(b),(c) | assumed; code-reading paragraph after F1 |
| Prop neces | M1 step semantics | code reading §6.1 |

## 3. Typed symbol table
- y, x ∈ 𝒴 (Fig. 2: C-03 configurations (W,B,e,m); Fig. 1: M1 configurations); x ∈ Mom decision configuration.
- A(x): countable set of ground actions; Fig. 2 (c,o) ∈ ℕ×O ∪ {⊥}; Fig. 1 sch(c,d), rt(c,v), as(T,c,r).
- η_f(a) ∈ ℝ≥0 ∪ {⋆}: R3 deletion by family f.
- ψ12(y) = (ω, (B̄_o), e); φ(y) = (n1,n2,b_o1,b_o2,ε); φ^P(y) = (n1,n2,β,ε), β counting measure mass ≤ 2.
- g^{12}_x, g^φ_x, g^P_x, ℓ_1(x,·): label maps on A(x).
- Ā(z) ⊆ Ā (abstract mask), M̄ ⊆ 𝒵, Γ̄ ⊆ 𝒵×Ā.
- κ, w_i, G_i = F_{f_i}^{[a_i]}, J_i: C-03 inter-event kernel ingredients.
- Iso(x,x'): pairs (h_C, h_R); h_*: A(x) → A(x').
- rec_y(c), prof_y(c) ∈ 𝔓_1; φ_1(y) = Σ δ_{prof(c)}.
- 𝖣: deleted fields (Fig. 1).
- P^tri_G (Fig. 2), P^tri_M1 (Fig. 1): kernels to (𝒴∪†)×[0,∞]×[−∞,0].

## 4. Canonical quantified statements
- Thm f2: ∀ non-atomic laws satisfying E1–E6, ∀β ≥ 0, for (ψ,g) ∈ {(ψ12,g12),(φ,gφ)}: ∃ kernel Q_β on Γ̄ s.t. ∀ admissible x ∈ Mom, ∀a ∈ A(x): P^tri((ψ(X'),τ,R)∈·|x,a) = Q_β(·|ψ(x),g_x(a)); and ∀ admissible policy, a.s. ∀n on {n-th decision}: Law(ψ(X'),τ,R | G^d_n) = Q_β(·|ψ(x_n), g_{x_n}(a_n)).
- Prop f2pool: same with (φ^P,g^P) under F_{o1,k}=F_{o2,k} ∀k.
- Prop con2: ∀x: {aggregates of Con-feasible X} = X̄(φ(x)).
- Thm sym: (S1)–(S7) ⇒ (φ, ℓ(x,·)) satisfies (H1)–(H3) with Q = P^tri∘(φ,id,id)^{-1}∘s.
- Lemma f1inv: ∀ decision configs y,y' of M1 (under F1): φ_1(y)=φ_1(y') ⟺ Iso(y,y') ≠ ∅; h_* bijective A(y)→A(y').
- Prop f1mask: ∀x decision config: ℓ_1(x,A(x)) = Ā_1(φ_1(x)); Mom ⟺ M̄_1; invariance; transitivity.
- Thm f1: under F1, F2: ∃ kernel Q_1 on Γ̄_1 ∀x ∀a ∈ A(x): P^tri_M1((φ_1(X'),τ,R)∈·|x,a) = Q_1(·|φ_1(x),ℓ_1(x,a)).
- Prop neces: for the stated x, a_1, a_2: φ_1(X') are distinct Diracs.

## 5. Micro-claims (selection)
- MC-1 (Thm f2, K1): clock slots are indexed by O, not patient labels ⊢ w_i(y,·) = w̄_i(φ(y),·). Rule: C-03 Lemma memo + kept elapsed. Side: measurability of a ↦ F^{[a]} (C-03 Def resid).
- MC-2 (Thm f2, K1): φ∘arr = arr̄∘φ irrespective of new label. Rule: label/attribute/age deleted.
- MC-3 (Thm f2, K1): image kernel carried by φ(𝒴°). Rule: as C-03 Thm r3 proof.
- MC-4 (Thm f2, K3 onto): n_k ≥ 1 ⇒ ∃ waiting type-k c.
- MC-5 (Prop f2pool, K1): Σ_{o busy} f(b_o, β−δ_{b_o}) = ∫ β(db) f(b, β−δ_b). Rule: counting measure with multiplicity.
- MC-6 (Prop f2pool, K3): Δ̄ independent of which idle o. Rule: η_{(o,k)} = η_k.
- MC-7 (Prop con2 onto): disjoint O_k, injection into type-k waiting patients.
- MC-8 (Thm sym H3): (x0,a0) → (x,a) via k∘h ∈ Iso(x0,x).
- MC-9 (Lemma f1inv ⇒): slotwise h_R well defined by F1(a).
- MC-10 (Prop f1mask transitivity): swap c↔c', slot resources, r↔r' is an automorphism (F1(a)).
- MC-11 (Thm f1 S7): canonical section Borel and ℓ_1∘s = id.
- MC-12 (Prop neces): _fire_pending fires only the assigned exam; same_time return.

## 6. Limit-order map
No asymptotic statements.
