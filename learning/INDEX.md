# Learning index
<!-- What Camilo already understands. /explain reads ONLY this file first, then at most the area entries it needs. /learn-log writes it. Keep ≤ 100 lines: one row per concept, one-liners ≤ 12 words; details live in areas/<area>.md. -->

## How I learn
- Plain, simple language; short sentences. No jargon without a one-line meaning.
- Start from the problem: what we want → what goes wrong → what this idea fixes. Place it in the big picture first.
- Summary at the very top, and an "In summary" at the end. If it takes several steps, a short list of the steps before the steps.
- Formulas in LaTeX ($…$ inline, $$…$$ display) so they render. Show it, then name every element (what it is, in words, and its value on Fig. 2), then read it as a sentence.
- As condensed as possible. Build on what I already know (cite the K-id), don't re-explain it.

## Big picture
<!-- Agent's draft from RESEARCH_BRIEF.md. Restate it in your words with /learn-log. ≤ 8 lines. -->
- Goal: BPMN+OPT models (business process + optimization layer) run as an SMDP. Its full state (queues, resources, clocks) is too big to optimize over.
- So we shrink the state (an abstraction φ) and want a promise about what is lost: zero loss, a computed bound, or an estimate.
- Known theory (Li 2006, Abel 2016) gives the types of abstraction and the bounds, but assumes someone hands you φ.
- Our part: rules R1–R7, R3b that read the model's annotations and build φ, with its level and guarantee.
- Level 1 = exact (zero loss), Level 2 = approximate with a bound (safe route: exponential/phase-type durations), Level 3 = checked afterwards.
- Testbed: Fig. 2 (two patient types, two oncologists): exact state 324 vs the paper's 144.

## Levels
0 new · 1 seen (explained once, not checked) · 2 intuition (I can say what/why in my words) · 3 working (I can use the formula on Fig. 2) · 4 solid (I can explain or derive it). /explain treats ≥ 2 as known.

## Areas
- mdp: MDP/SMDP/CTMDP, policies, discounting, horizons, uniformization
- abstraction: φ, Li hierarchy, exactness, ε-bounds, AIS, rules R1–R7
- bpmn-opt: the model language, its semantics, Fig. 1–2, simpn
- probability: distributions, exponential/phase-type, distances (TV), conditioning
- proofs: proof techniques and how our proofs are built

## Concepts
| K | Concept | Lvl | My one-liner | Area |
|---|---------|-----|--------------|------|
| K-01 | Elapsed vs residual time | 1 | elapsed is observable; residual (time until firing) is hidden | bpmn-opt |
| K-02 | Latent state component | 1 | in the true state, but the policy can't see it | mdp |
| K-03 | Operationally known (D-013) | 2 | policy can't see the future; only past events and decisions | bpmn-opt |
| K-04 | Perfect-information benchmark | 1 | policy that sees the future: upper bound, not deployable | mdp |
| K-05 | Belief over a latent component | 1 | probabilities for the hidden value, from what the policy sees | mdp |
| K-06 | Memorylessness | 1 | exponential clock: belief never changes, hiding it costs nothing | probability |
| K-07 | Proof review protocol (D-012) | 2 | two passes, non-blind check, diff-only call, blind round after FATAL | proofs |
| K-08 | Accrual vs lump-sum flow-time cost | 1 | charge n × time as it passes vs whole cycle time at exit | mdp |
| K-09 | Horizon conventions; optimal for which objective | 1 | clipped at 200 vs simpn's first event after 200 | mdp |
| K-10 | Immediate epoch | 1 | another decision at the same instant: τ = 0, reward 0 | mdp |
| K-11 | Postpone action ⊥ | 1 | not relevant for the proof, only for the experiments | bpmn-opt |
| K-12 | Reachable vs Cartesian count | 1 | grid of all combinations vs states actually reachable from empty | abstraction |
| K-13 | Non-idling policy | 1 | must assign whenever possible; can't wait on purpose | mdp |
| K-14 | Phase-informed vs history-only policies | 2 | we cannot see phase, only elapsed times | mdp |
| K-15 | Relaxed optimum as after-the-fact bound | 1 | phase-seeing optimum bounds the loss of implementable policies | mdp |
| K-16 | Information set of a policy | 1 | what the policy may use; exactness needs only enough for φ | mdp |
| K-17 | Merging values no observer can tell apart (Def. 3) | 2 | no output distinguishes them → merge; coarsest merge exists | abstraction |
| K-18 | Observers vs writers | 2 | observers: same output; writers: same group after the update | abstraction |
| K-19 | Quotient as a homomorphism | 2 | swap indistinguishable objects, relabel actions; not Li's notion | abstraction |
| K-20 | Exactness as our own definition (kernel identity) | 1 | law of next abstract state, time, reward depends on abstract pair | abstraction |
| K-21 | Model-free proof route | 2 | prove Def. 3 from assumptions; 𝔐_F2 becomes a corollary | proofs |

## Open confusions
<!-- K-id: what is still shaky. /explain targets these first. -->
- K-09: optimality is relative to the chosen objective, not absolute
- K-11: ⊥ also fixes reported counts (142 vs 175) and model statement A5
- K-13: optimal on Fig. 2 = optimal among non-idling policies
- K-14: phases are never visible in practice; phase-seeing policy is a benchmark
- K-16: full-history assumption was ours, not the paper's; simpn enforces none
- K-17: Li needs the same law over abstract next states, not same state
- K-20: not explained yet; explain after the procedure (GR-13)
