# STATUS
<!-- Last 3 sessions only, newest first. Written by /stage-summarizer. Older sessions: research/log/. -->

**Resume:** Do G1-06 (policy preservation and information, research/checklist_level1_general.md), building on research/proofs/G1-05_r4_composition_main/main.tex; C-27 and C-44 still wait for the meeting with Arik.
**Stage:** implementation · **Updated:** 2026-11-20

## S19 · 2026-11-20 · G1-05: R4, composition, main theorem
- Did: G1-05: R4 after R1–R3 (g105:thm:r4), Lemma C in kernel and random-action forms (g105:lem:compK, g105:lem:compM), Lemma S (g105:lem:S; deletion sets descend only if fibre-saturated), main theorems for R1→R2→R3→R4 (g105:thm:main) and R1→(R2+R3b)→R4 (g105:thm:mainph, with R1 on the PH model, g105:lem:r1ph); Fig. 2 corollary = c01:thm:main (g105:cor:fig2). /proof-checker: 3 Codex calls (gpt-6-astra, medium, appliedCaps multi_agent off): round 1 pass A, pass B FAIL (2 CRITICAL PH route, 2 MAJOR, 1 MINOR) fixed; round 2 PASS; Opus review not triggered. Committed 2010c76, 76bf389.
- Files: research/proofs/G1-05_r4_composition_main/ (main.tex, summary.tex, PROOF_AUDIT.md/.json, PROOF_CHECK_STATE.json), research/checklist_level1_general.md, research/{STATUS.md,log/2026-11-20.md}, CLAUDE.md
- Results: —
- Decided/discarded: —
- Unfinished: G1-05 done. Next G1-06 (policy preservation and information on 𝔐_F2). Wiki claim for G1-05 not added. Still uncommitted from before: CLAUDE.md, research/checklist.md, research/checklist_level2.md, research/scope/, docs/outputs/, skills/, wiki claim g104. C-27, C-44 wait for the meeting.

## S18 · 2026-11-20 · G1-04: R3 and R3b on 𝔐_F2
- Did: G1-04 (scheduled run finish-g1-04): reconciled the 2026-11-19 draft with checked G1-03 (status, Test 4 ages, φ₃∘ψ_R1 composition); R3 after R1–R2 exact for any Borel deletion set of exponential families (g104:thm:r3, converse g104:prop:counter), R3b on the phase-augmented model with equal representations per class (g104:thm:r3b), history-only process = G1-01's elapsed-time SMDP (g104:prop:obs, D-017). /proof-checker: 4 Codex calls (gpt-6-astra, medium, appliedCaps multi_agent off): pass A WARN, pass B FAIL (2 CRITICAL, 3 MAJOR, 1 MINOR) fixed, round 2 WARN (full-history regeneration) fixed, diff-only PASS; Opus review not triggered. Committed d896e3b, 8a033d8. Chaining to finish-g1-05 refused: creating a scheduled task needs a person's approval and nobody was present; not created.
- Files: research/proofs/G1-04_r3_r3b_class/ (main.tex, summary.tex, PROOF_AUDIT.md/.json, PROOF_CHECK_STATE.json), research/checklist_level1_general.md, research-wiki/claims/g104-r3-r3b-class.md, research-wiki/{index,log,query_pack}.md, research-wiki/graph/edges.jsonl, research/{STATUS.md,log/2026-11-20.md}, CLAUDE.md
- Results: — (Test 3 count 503,424 = experiments/results/proofs/c04_r3b_phase_type.json)
- Decided/discarded: —
- Unfinished: G1-04 done. Next G1-05 (R4, composition, main theorem); the scheduled task finish-g1-05 must be created by the user (prompt in the S18 run report). Wiki claim g104 not committed. G1-03/G1-04 local macros to move to macros.tex at G1 migration (P2). Still uncommitted from before: CLAUDE.md, research/checklist.md, research/checklist_level2.md, research/scope/, docs/outputs/, skills/. C-27, C-44 wait for the meeting.

## S17 · 2026-11-19/20 · G1-03: R2 exchangeable resources on 𝔐_F2
- Did: G1-03: resource classes (equal auth + ptime kernels on authorized pairs), φ_R2 = counting measures of waiting (class, attribute, age) and per-class busy statuses, labels (case type, class); proved SMDP homomorphism on the invariant authorized set Y°_au (g103:thm:r2), (S0)–(S7) (g103:prop:sym), transportation form of Con (g103:prop:con); Fig. 2 gives C-05's ψ12 = φ_R2∘ψ_R1 and the pooled form with ages; 3-resource test. /proof-checker: 4 Codex calls (gpt-6-astra; pass A xhigh, then medium ×3 per D-012 amendment), appliedCaps multi_agent off; one usage-limit call not counted; round 2 FAIL (local) → Opus high review (user's instruction) → diff-only PASS. Scheduled task finish-g1-04 (5:00 AM 2026-11-20, chains G1-05, G1-06). Committed ea202b2, 4f13bf1.
- Files: research/proofs/G1-03_r2_exchangeable_resources/ (main.tex, summary.tex, PROOF_AUDIT.md/.json, PROOF_CHECK_STATE.json), research/checklist_level1_general.md, research-wiki/claims/g103-r2-exchangeable-resources.md, research-wiki/{index,log,query_pack}.md, research/{STATUS.md,log/2026-11-20.md}, CLAUDE.md
- Results: —
- Decided/discarded: — (D-012 medium amendment already recorded 2026-11-19)
- Unfinished: G1-03 done. Next G1-04 (scheduled run finish-g1-04). Ages deletion and composition → G1-05. Still uncommitted from before: CLAUDE.md, research/checklist.md, research/checklist_level2.md, research/scope/, docs/outputs/, skills/. C-27, C-44 wait for the meeting.
