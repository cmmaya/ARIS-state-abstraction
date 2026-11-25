# proofs

### K-07 · Proof review protocol (D-012)
- Level: 2 intuition · 2026-11-08 · evidence: asked whether Codex use was enough, chose the amendment (S10)
- My words: (agent's wording, confirmed) round 1 = two focused Codex passes that find the real errors; round 2 = one non-blind call checking fixes; a diff-only call re-reviews fixes made after the last call; a blind round 3 only when round 1 found a FATAL. Max 5 calls.
- Hook: every run so far ended with fixes no reviewer had seen (C-03, C-04, C-05).
- Shaky: —
- Needs: — · Project: D-012, /proof-checker

### K-21 · Model-free proof route (assumptions instead of a model class)
- Level: 2 intuition · 2026-11-24 · evidence: proposed it unprompted (S21), adopted as D-020 point 4
- My words: picking a model class like 𝔐_F2 is not needed: Def. 3 can be proven one step before, from assumptions on the annotations; 𝔐_F2 then becomes a corollary.
- Hook: the assumptions are (A1) durations drawn at start, (A2) atomless laws, (A3) finitely many events in bounded time.
- Shaky: —
- Needs: K-17 · Project: D-020, GR-15, GR-16, C-44
