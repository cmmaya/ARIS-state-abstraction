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
| K-02 | Latent state component | 2 | in the true state, but the policy can't see it | mdp |
| K-03 | Operationally known (D-013) | 2 | policy can't see the future; only past events and decisions | bpmn-opt |
| K-04 | Perfect-information benchmark | 1 | policy that sees the future: upper bound, not deployable | mdp |

## Open confusions
<!-- K-id: what is still shaky. /explain targets these first. -->
