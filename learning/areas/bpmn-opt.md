# bpmn-opt

### K-01 · Elapsed vs residual time
- Level: 1 seen · 2026-11-08 · evidence: explained (D-013); user used "residual states" in their question
- My words: (agent's wording) elapsed = how long a running clock has been going (observable); residual = time until it fires (sampled, hidden).
- Hook: Fig. 2 exam U(2,4) started 1.2 ago: residual is "somewhere in [0.8, 2.8]", not the drawn 1.9.
- Formula: $R \mid a \sim U(2-a,\,4-a)$: $R$ residual, $a$ elapsed time, $U(2,4)$ exam length
- Shaky: —
- Needs: — · Project: R3, C-03, X-008

### K-03 · "Operationally known" event times (D-013)
- Level: 2 intuition · 2026-11-08 · evidence: framed the question and chose reading A with its reason
- My words: the policy can't see the future; it only knows times fixed by what already happened or by a decision (an appointment), not times the simulator drew in advance.
- Hook: "is it logical that the policy can see the future?" No: nobody in a clinic knows when the next patient walks in.
- Shaky: —
- Needs: K-01, K-02 · Project: D-013, C-03, C-01 A4, X-008, Fig. 1 appointments y_t(c)

### K-11 · Postpone action ⊥
- Level: 1 seen · 2026-11-09 · evidence: explained; asked "so this is not relevant for the proof, only for the experiments?"
- My words: not relevant for the proof, only for the experiments.
- Hook: simpn has no ⊥ (the env always forces an assignment); the paper's value-0 action is not a postpone.
- Shaky: right that no theorem changes; it also fixes the reported counts (142 vs 175) and the model statement (A5).
- Needs: K-10 · Project: C-36, D-016, C-01 A5, C-33
