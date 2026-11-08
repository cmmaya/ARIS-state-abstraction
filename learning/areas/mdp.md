# mdp

### K-02 · Latent state component
- Level: 2 intuition · 2026-11-08 · evidence: paraphrased D-013 as "does the policy have access to the event calendar / residual states"
- My words: part of the true (Markov) state that the policy cannot see, e.g. the event calendar's residual times.
- Hook: BPMN+OPT puts the calendar $\mathcal Q_t$ in the execution state but hides it from the policy.
- Shaky: —
- Needs: K-01 · Project: D-013, C-03 Prop. latent, C-04 (phases latent)

### K-04 · Perfect-information benchmark
- Level: 1 seen · 2026-11-08 · evidence: explained once
- My words: (agent's wording) a policy allowed to see the future; not deployable, only an upper bound on what any policy could achieve.
- Hook: reading B of D-013 (full calendar visible) gives this, not the real problem.
- Shaky: —
- Needs: K-02 · Project: D-013
