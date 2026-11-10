# mdp

### K-02 · Latent state component
- Level: 1 seen · 2026-11-08 · evidence: asked what it is; confirmed the re-explanation (S10)
- My words: (agent's wording, confirmed) part of the true state that drives what happens next, but that the policy can't see; on Fig. 2 the residual times in the calendar $\mathcal Q_t$, and the phases under phase-type durations.
- Hook: poker: the opponent's cards decide the outcome, but you only see your cards and the bets.
- Shaky: —
- Needs: K-01 · Project: D-013, C-03 Prop. latent, C-04 (phases latent)

### K-04 · Perfect-information benchmark
- Level: 1 seen · 2026-11-08 · evidence: explained once
- My words: (agent's wording) a policy allowed to see the future; not deployable, only an upper bound on what any policy could achieve.
- Hook: reading B of D-013 (full calendar visible) gives this, not the real problem.
- Shaky: —
- Needs: K-02 · Project: D-013

### K-05 · Belief over a latent component
- Level: 1 seen · 2026-11-08 · evidence: explained, wording confirmed (S10)
- My words: (agent's wording, confirmed) the policy replaces a hidden value by probabilities for it, given what it has seen; on Fig. 2 the belief depends only on elapsed time, so an SMDP on elapsed times is enough.
- Hook: exam U(2,4) started 1.2 ago: residual belief $U(0.8, 2.8)$.
- Formula: $b(x)=\Pr(\text{hidden}=x\mid\text{seen})$; PH phases $b_f(a)=\alpha e^{Ta}/(\alpha e^{Ta}\mathbf 1)$: $\alpha$ start-phase probabilities, $T$ phase rates, $a$ elapsed time
- Shaky: —
- Needs: K-01, K-02 · Project: C-03 Prop. ground, C-04 prop:belief, C-26

### K-08 · Accrual vs lump-sum flow-time cost
- Level: 1 seen · 2026-11-08 · evidence: explained once (C-30)
- My words: (agent's wording) accrual charges patients-in-system × time as it passes; lump-sum books each patient's whole cycle time when they leave. They differ by the ages of patients still inside at H.
- Hook: patient arriving at 195, still waiting at 200: accrual charges 5, lump-sum charges nothing yet.
- Formula: $\sum_{c\text{ left}}(f_c-s_c)=\int_0^{H} n\,du-(\Phi(H)-\Phi(0))$: $f_c,s_c$ departure/arrival times, $n$ patients in system, $\Phi$ sum of current ages
- Shaky: —
- Needs: K-02 · Project: C-01 rem:lump, C-02, C-30, D-015

### K-09 · Horizon conventions and "optimal for which objective"
- Level: 1 seen · 2026-11-08 · evidence: explained; asked whether simpn's convention is "more optimal"; then weighed trade-offs and chose (a) (D-015)
- My words: (agent's wording) clipped stops charging at exactly H = 200; simpn charges until the first event after 200. Each has its own optimal policy; neither is "more optimal", C-02 covers both.
- Hook: (a) = (b) minus the last interval cut at 200: $n_{\text{last}}(T^\ast_{200}-200)$.
- Shaky: optimality is relative to the chosen score; a policy is optimal *for* an objective.
- Needs: K-08 · Project: C-02 c02:cor:flow / c02:cor:simpn, C-30, D-015, H-001, C-22

### K-10 · Immediate epoch (same-time decision)
- Level: 1 seen · 2026-11-09 · evidence: explained (C-36)
- My words: (agent's wording) after one assignment another decision is still possible at the same instant, so the next epoch has τ = 0 and reward 0.
- Hook: both oncologists idle, two patients waiting: assign one, then immediately the other.
- Shaky: —
- Needs: — · Project: C-01 A5, c01:def:step, C-07, D-016

### K-13 · Non-idling policy
- Level: 1 seen · 2026-11-09 · evidence: explained (C-36); chose no postpone (D-016)
- My words: (agent's wording) a policy that must assign whenever a patient waits and an oncologist is idle; it can never wait on purpose.
- Hook: with ⊥ a policy could keep the fast oncologist free for a likely P1; without ⊥ it cannot.
- Shaky: "optimal" on Fig. 2 now means optimal among non-idling policies (same lesson as K-09).
- Needs: K-11, K-09 · Project: D-016, C-22

### K-14 · Phase-informed vs history-only policies
- Level: 2 intuition · 2026-11-09 · evidence: paraphrased correctly (C-26)
- My words: the problem is that we cannot see phase, only elapsed times.
- Hook: Erlang-27 "phases" are a counting device of the fit; nobody can observe "phase 13 of 27" of an exam.
- Formula: $b_f(a)=\alpha_f e^{T_f a}/(\alpha_f e^{T_f a}\mathbf 1)$: phase belief from elapsed time $a$; start vector $\alpha_f$; phase rates $T_f$.
- Shaky: thought the policy can see phases in practice; it cannot, only a self-built PH simulator could expose them.
- Needs: K-01, K-05, K-04 · Project: C-04, C-26, D-017

### K-15 · Relaxed-model optimum as an after-the-fact bound
- Level: 1 seen · 2026-11-09 · evidence: explained (C-26)
- My words: (agent's wording) the phase-seeing optimum is at least as good as any implementable policy, so its gap to the policy we run bounds that policy's loss.
- Formula: $V^*_{\text{hist}}-V^\pi\le V^*_{\text{phase}}-V^\pi$: best implementable value; value of our policy; phase-seeing optimum.
- Shaky: —
- Needs: K-14, K-04 · Project: D-017, C-40

### K-16 · Information set of a policy
- Level: 1 seen · 2026-11-09 · evidence: explained (C-31); asked whether the paper lets the policy see everything
- My words: (agent's wording) what the policy may use to decide; exactness only needs information that lets you compute φ.
- Hook: Fig. 2: clock + object valuation $O_t$ + own action log are enough; $O_t$ names who serves whom.
- Shaky: the full-history assumption was ours (C-01 A4), not the paper's; the paper gives $O_t$, simpn enforces nothing.
- Needs: K-03, K-02 · Project: C-31, D-018, C-03 cor:info
