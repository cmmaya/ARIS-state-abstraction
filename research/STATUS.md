# STATUS
<!-- Last 3 sessions only, newest first. Written by /stage-summarizer. Older sessions: research/log/. -->

**Resume:** C-04: prove R3b phase-type exactness in research/proofs/C-04_r3b_phase_type/main.tex (/proof-writer, then /proof-checker under D-012); confirm D-013 (reading of "operationally known"); decide C-30 (evaluation objective) before experiments.
**Stage:** implementation · **Updated:** 2026-11-07

## S5 · 2026-11-07 · C-02 proof: horizon and discount independence
- Did: wrote the C-02 proof (work done before S4, summarized now). Ground and abstract policies generate the same set of abstract-trajectory laws (projection + lift), so any non-negative trajectory cost keeps its optimum and (ε-)optimal abstract policies lift. This covers clipped flow time for every H, β ≥ 0 (incl. H = 200, β = 0), simpn's horizon convention (read from smdp_env.py @8776bf0: pays up to the first event after H), and K-truncation. /proof-checker under D-012 (3 Codex calls, xhigh): round 1 FAIL (1 CRITICAL wording, 3 MAJOR, 2 MINOR), fixed; round 2 PASS, no new issues (not blind). C-02 ticked, wiki claim level1_horizon_independent → verified (R3b excluded). Committed with S4's C-03 work in two commits.
- Files: research/proofs/C-02_horizon_discount_independence/{main.tex,PROOF_AUDIT.md,PROOF_AUDIT.json,PROOF_CHECK_STATE.json,PROOF_SKELETON.md,proof_audit_report.tex}, research/{checklist,abstraction_rules,STATUS}.md, research/log/2026-11-07.md, research-wiki/claims/level1_horizon_independent.md (+ edges, index, log, query_pack), CLAUDE.md
- Results: — (proof only)
- Decided/discarded: —
- Unfinished: C-04 (R3b phase-type exactness) is next; C-30 (which objective the experiments report: clipped, simpn's convention, or per-patient average cycle time, which C-02 does not cover; also confirm simpn's Fig. 2 timed events are only arrivals and completions) is open.

## S4 · 2026-11-07 · C-03 proof: R3 on elapsed time
- Did: scheduled run c03-proof-run (gate passed: no other run active, C-02 ticked). Quoted BPMN+OPT Def. 2 (p. 8) and wrote the C-03 proof: residuals latent, R3 on elapsed time exact for exponential clocks also with non-exponential other clocks, scope counterexamples. /proof-checker under D-012 (3 Codex calls, xhigh): round 1 FAIL (5 CRITICAL, 3 MAJOR, 4 MINOR), fixed; round 2 closed all, raw WARN for 1 MINOR fixed verbatim; gate PASS. C-03 ticked; C-01 A4 caveat partly discharged. Note: S3 (C-01/C-02 work, 2026-11-06/07) has no STATUS entry; its decisions are in backlog.md as S3. Nothing committed.
- Files: research/proofs/C-03_r3_elapsed_time/{main.tex,PROOF_AUDIT.md,PROOF_AUDIT.json,PROOF_CHECK_STATE.json,PROOF_SKELETON.md,proof_audit_report.tex}, research/{checklist,backlog,decisions,abstraction_rules,STATUS}.md, research/log/2026-11-07.md, research-wiki/claims/c03-r3-elapsed-time-exact.md (+ index, query_pack), CLAUDE.md
- Results: — (proof only; P(τ ≤ 1) = 0 vs 0.0238 is a closed-form value in main.tex Prop. counter, not an experiment)
- Decided/discarded: D-013 (reading of "operationally known"; executor's choice, needs user confirmation)
- Unfinished: C-04 (R3b phase-type exactness) is next in phase A. New open checks: C-31 (policy information / rest of C-01 A4), C-32 (simpn draws independent). Optional: a round-3 Codex call to re-review C-03's MINOR N1 wording fix needs the user's OK (D-012).

## S2 · 2026-11-06 · Initialize project from state-abstraction context notes
- Did: organized literature/notes_2026-11-05_state_abstraction_context.pdf (proposal 2026-10-24 + validation) into brief, rule catalog, backlog, decisions, hypotheses; ingested 10 cited references into the wiki (3 fully enriched via alphaxiv, 7 Claims/Relevance only); added idea, 3 claims, gaps G1–G3. Defined RQ1–RQ3 in the brief; created research/checklist.md (C-01–C-27) as the to-do list.
- Files: CLAUDE.md, RESEARCH_BRIEF.md, .claude/skills/stage-summarizer/SKILL.md, research/{checklist,abstraction_rules,backlog,decisions,hypotheses}.md, research-wiki/{papers/*(10 new),ideas/language_derived_abstraction_levels,claims/*(3),gap_map,index,log,query_pack,graph/edges.jsonl}
- Results: — (state counts 324 / 18,468 / 503,424 are from the notes, not yet in experiments/results/)
- Decided/discarded: D-002–D-008, X-003–X-009, B-003–B-005, H-001–H-006
- Unfinished: all of research/checklist.md. Start with C-01 (Level 1 exactness proof) and C-14/C-15 (Fig. 2 parameters, chair semantics in simpn); C-07 (zero-length epochs ⇒ γ_max = 1) blocks the safe-route bounds; C-21 (RQ2) is now route-dependent (D-008): safe-route grid over (δ, K) waits on C-07–C-09.
