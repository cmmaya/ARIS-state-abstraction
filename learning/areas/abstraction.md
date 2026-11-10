# abstraction

### K-12 · Reachable vs Cartesian state count
- Level: 1 seen · 2026-11-09 · evidence: explained (C-36); Check question not answered
- My words: (agent's wording) Cartesian = every combination on the grid; reachable = states the system can actually get to from empty.
- Hook: without ⊥, "two waiting, both idle" never happens, so 142 decision states, not 175 (291 vs 324 configurations).
- Formula: $4\big((K+1)^2-1\big)+2=142$: $K$ queue cap (5); $4$ one-idle patterns; $+2$ both idle, one waiting.
- Shaky: —
- Needs: K-11 · Project: C-01 c01:rem (reachable states), C-20, D-016
