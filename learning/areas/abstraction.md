# abstraction

### K-12 · Reachable vs Cartesian state count
- Level: 1 seen · 2026-11-09 · evidence: explained (C-36); Check question not answered
- My words: (agent's wording) Cartesian = every combination on the grid; reachable = states the system can actually get to from empty.
- Hook: without ⊥, "two waiting, both idle" never happens, so 142 decision states, not 175 (291 vs 324 configurations).
- Formula: $4\big((K+1)^2-1\big)+2=142$: $K$ queue cap (5); $4$ one-idle patterns; $+2$ both idle, one waiting.
- Shaky: —
- Needs: K-11 · Project: C-01 c01:rem (reachable states), C-20, D-016

### K-17 · Merging values no observer can tell apart (Def. 3)
- Level: 2 intuition · 2026-11-24 · evidence: paraphrased Def. 3 and its justification in session (S21), one correction
- My words: if no annotation's output can distinguish two attribute values, we can merge them; there is a coarsest function that merges all such values. This is the model-irrelevance idea of Li.
- Hook: `count := count + 1` is never read for a value, only to name new patients, so it is dropped once patients are quotiented.
- Shaky: Li asks for the same *law* over abstract next states, not the same next state; Li's theorems are for finite MDPs only.
- Needs: — · Project: Def. 3 (docs/outputs/generalized_rules_formulation.tex), D-019, D-020, GR-14

### K-18 · Observers vs writers
- Level: 2 intuition · 2026-11-24 · evidence: proposed the split unprompted (S21), adopted as D-020
- My words: annotations either read the state and return a value (observers, ρ: cond, ptime, iat, auth, Obj, Con, Mom) or update it (writers, w: beh, gen). Observers need the same output on merged values; writers need merged values to stay in the same group after the update.
- Hook: start from what the observers need, then split groups until every writer keeps them stable (procedure steps 3–4).
- Shaky: —
- Needs: K-17 · Project: D-020, GR-14, doc §6 and §8

### K-19 · Quotient as a homomorphism
- Level: 2 intuition · 2026-11-24 · evidence: stated it in own words (S21)
- My words: quotienting identifiers is not Li's model irrelevance but a homomorphism: swapping objects no annotation tells apart is a symmetry, and actions are relabelled (g_y).
- Hook: "c_7 to o_2" becomes "P1 to o_2".
- Shaky: —
- Needs: K-17 · Project: D-020, GR-17, C-05, G1-03, R2

### K-20 · Exactness as our own definition (kernel identity)
- Level: 1 seen · 2026-11-24 · evidence: named in session, not yet explained or agreed (gate GR-13)
- My words: (agent's wording) exact = the joint law of (next abstract decision state, time until it, reward) depends only on the abstract state and the relabelled action.
- Hook: —
- Shaky: not yet explained; the user agrees only after the procedure (§8) is explained (GR-13).
- Needs: K-17, K-18 · Project: D-020, GR-13, GR-16, G1-05 (K1–K3, lumpability lemma)
