# STATUS
<!-- Last 3 sessions only, newest first. Written by /stage-summarizer. Older sessions: research/log/. -->

**Resume:** (2026-12-08) GR-13 agreed and GR-15 checked (merged from the other environment; its clock-form item is now GR-19). Next: GR-18, prove doc Prop. Same model (i) and Prop. No loss for a general model (proof rule, folder research/proofs/GR-18_markov_sufficiency/). Then GR-16, GR-17. C-27 and C-44 wait for the meeting with Arik.
**Stage:** implementation · **Updated:** 2026-11-24

## S21 · 2026-11-24 · Formulation doc: observers/writers, proof route
- Did: formulation doc: §8 (procedure, 5 steps: kinds, read forms, combine observers, split for writers, operation) and §9 (Fig. 2 experiment following the same steps, f_a table, state count per step) rewritten; "readers" renamed observers ρ / writers w, Def. 3 gets the writer (stability) condition and coarsest-grouping existence; exactness sketches after Coarsen (exactness meaning, bisimulation, assumptions A1–A3) and Quotient (homomorphism), Remark on writers creating objects. Proof route recorded as D-020 (kernel-identity part pending GR-13); GR-13–GR-17 added, GR-14 ticked. Givan, Dean & Greig 2003 ingested in the wiki (Crossref metadata). Learning log K-17–K-21.
- Files: docs/outputs/generalized_rules_formulation.tex (+ .pdf), research/{backlog,decisions,checklist,STATUS}.md, research/log/2026-11-24.md, research-wiki/papers/givan2003_equivalence_notions_model.md, research-wiki/{index,log,query_pack}.md, learning/{INDEX,log}.md, learning/areas/{abstraction,proofs}.md, CLAUDE.md
- Results: Fig. 2, variant E: discrete states 8,307 after R1 → 324 after R2 (reachable 7,387 → 291), finite after R3, R4 (experiments/results/g_rules_fig2.json)
- Decided/discarded: D-020
- Unfinished: GR-13 gate: explain the procedure (doc §8), then the exactness notion (/explain), record the user's agreement; GR-15–GR-17 wait for it. GR-01–GR-06, GR-11, GR-12 open; C-27, C-44 wait for Arik. /wiki-enrich of paper:givan2003_equivalence_notions_model waits for its PDF in literature/. Pre-existing typo `emph{attribute set}` in Def. 1 not fixed.

## S20 · 2026-11-24 · Refocus repo on generalized rules formulation
- Did: recorded the direction change D-019: new research/checklist.md (GR-01–GR-12 + moved C-16, C-27, C-42, C-44); old checklists frozen in research/archive/; brief, query pack, rule catalog note, CLAUDE.md rules updated; .gitignore for LaTeX build files. Not logged before: G1-06, G1-07 done and checked 2026-11-20 (8db9146, f826979, bcacaac, cee830d); formulation doc and the Fig. 2 derivation experiment (GR-10) produced 2026-11-21..23.
- Files: research/checklist.md (new), research/archive/{checklist_level1_fig2,checklist_level1_general,checklist_level2}.md (moved), research/{backlog,decisions,hypotheses,abstraction_rules,STATUS}.md, research/log/2026-11-24.md, RESEARCH_BRIEF.md, research-wiki/query_pack.md, CLAUDE.md, .gitignore
- Results: Fig. 2 derivation, variant E: derived φ = (n₁, n₂, b_o₁, b_o₂), 324 / 175 / 291 / 142 states at K = 5 (experiments/results/g_rules_fig2.json)
- Decided/discarded: D-019, X-012, B-009, B-010, H-007
- Unfinished: GR-01–GR-06 (definitions in the formulation doc), GR-07 (bridge proof to 𝔐_F2), GR-11, GR-12 open; GR-08 waits for C-44. Nothing committed: this session's changes plus docs/outputs/generalized_rules_formulation*.tex, experiments/fig2_generalized_rules/, experiments/results/g_rules_fig2.json, paper/results.tex. Untracked LaTeX build files (.aux/.log/.out) are now ignored, not deleted.

## S19 · 2026-11-20 · G1-05: R4, composition, main theorem
- Did: G1-05: R4 after R1–R3 (g105:thm:r4), Lemma C in kernel and random-action forms (g105:lem:compK, g105:lem:compM), Lemma S (g105:lem:S; deletion sets descend only if fibre-saturated), main theorems for R1→R2→R3→R4 (g105:thm:main) and R1→(R2+R3b)→R4 (g105:thm:mainph, with R1 on the PH model, g105:lem:r1ph); Fig. 2 corollary = c01:thm:main (g105:cor:fig2). /proof-checker: 3 Codex calls (gpt-6-astra, medium, appliedCaps multi_agent off): round 1 pass A, pass B FAIL (2 CRITICAL PH route, 2 MAJOR, 1 MINOR) fixed; round 2 PASS; Opus review not triggered. Committed 2010c76, 76bf389.
- Files: research/proofs/G1-05_r4_composition_main/ (main.tex, summary.tex, PROOF_AUDIT.md/.json, PROOF_CHECK_STATE.json), research/checklist_level1_general.md, research/{STATUS.md,log/2026-11-20.md}, CLAUDE.md
- Results: —
- Decided/discarded: —
- Unfinished: G1-05 done. Next G1-06 (policy preservation and information on 𝔐_F2). Wiki claim for G1-05 not added. Still uncommitted from before: CLAUDE.md, research/checklist.md, research/checklist_level2.md, research/scope/, docs/outputs/, skills/, wiki claim g104. C-27, C-44 wait for the meeting.
