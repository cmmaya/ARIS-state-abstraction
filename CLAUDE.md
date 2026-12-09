# Project: BPMN+OPT State Abstraction

Research repo on ARIS. Human guide: docs/GUIDE.md (don't load it, except inside /help-aris). Load only the files the rule for the current task names.

## Pipeline Status

```yaml
stage: implementation  # idle | idea-discovery | implementation | training | review | paper
idea: "idea:language_derived_abstraction_levels (D-002), focus since D-019: generalized rules on BPMN+OPT objects; proof route D-020 (model-free)"
contract: ""
current_branch: ""
baseline: "BPMN+OPT hand-made abstraction (n_P1, n_P2, I); FIFO/SPT policies"
training_status: idle
language: en
active_tasks: ["GR-18: doc Prop. Same model (i) + Prop. No loss for a general model (next proof)", "GR-16 exactness theorem, GR-17 quotient lemma (GR-15 checked 2026-12-06)", "Scope of the formulation, with the supervisor (C-44, GR-19)"]
next: "GR-18: prove doc Prop. Same model (i) and Prop. No loss for a general model (folder research/proofs/GR-18_markov_sufficiency/; corollary of GR-15 plus the Borel-space Markov-policy theorem, verify it before citing). Then GR-16, GR-17. C-27 and C-44 wait for the meeting with Arik."
last_updated: "2026-12-08"
```

## Rules

- Session start: read research/STATUS.md (last 3 sessions) and research-wiki/query_pack.md. Nothing else until a task needs it.
- Session end: if /explain ran or the user said what they understood, run /learn-log first; then /stage-summarizer.
- Prior work, ideas, results ("did we try X?", "which paper…"): /research-wiki query "<topic>" first; open wiki pages only if the pack names them. Never read the whole wiki.
- "Was X decided / discarded / parked?": read research/backlog.md.
- Current focus (D-019): the generalized rules formulation. Document of record: paper/generalized_rules_formulation.tex (the user edits it; change it only when asked). Experiment: experiments/fig2_generalized_rules/.
- "What's left / to-do / what do we still need to check?": read research/checklist.md (GR-## items, plus carried-over C-16, C-27, C-42, C-44). New open check → GR-## item there; done → tick [x] with date + evidence. Old checklists are frozen in research/archive/ (C-01–C-44, G1-01–G1-09, Level 2): open them only when a task cites one of those ids; never add items there.
- New file(s) in literature/ ("I added/sent a paper", "ingest the new files"): for each PDF not yet in research-wiki/index.md, read its first pages, get title/authors/year/venue (and arXiv id or DOI if printed), run `python3 .aris/tools/research_wiki.py ingest_paper research-wiki/ …` with them (prefer --arxiv-id), then /wiki-enrich the new page(s) from the PDF. Non-paper documents: ingest only if the user asks; otherwise just read them for the task. Reply with the new paper:<slug> ids.
- General concepts unrelated to the project: answer directly; no wiki, no state files.
- Explanations ("explain X", "I don't get X", "what does this formula mean", "walk me through…"), project or general: /explain. It reads learning/INDEX.md (what the user already understands); open learning/areas/ only for the K-ids it names. Don't load learning/ for other tasks.
- The user shows they understood or misunderstood something, or says "save this to my learning" / "calibrate": /learn-log. The agent changes learning/ only through /learn-log (the user may edit it by hand).
- Methodology (design, metrics, baselines, seeds): read research/backlog.md, research/hypotheses.md; open research/decisions.md only for a D-id's rationale. New decision → D-### row in backlog.md "Decided" + full entry in decisions.md. New hypothesis → H-### in hypotheses.md.
- Idea discovery: read backlog.md first; don't re-propose Discarded items, or Parked items whose "Revisit when" isn't met. After selection: chosen → Decided; unselected → Parked (with revisit condition) or Discarded (with reason).
- Related work: /related-work-matrix → research/related_work_matrix.md.
- Proofs and formal statements (C-/GR-ids that need a proof): one folder `research/proofs/<C-id>_<slug>/` with `main.tex` (format: research/proofs/README.md). First read the C-id's checklist item, every D-/H-id it links (decisions.md, hypotheses.md) and every rule it names (abstraction_rules.md); pass them to /proof-writer as assumptions and definitions, naming those files in the prompt. /proof-writer with that target, then /proof-checker on the folder. New proofs follow README conventions P1–P4 (C-id-prefixed labels, shared research/proofs/macros.tex, every open item → C-id, quoted numbers → results JSON). Checked → write `summary.tex` (README "Feeding the paper"), then tick the C-id with the folder as evidence.
- "Do GR-##" / "next GR item": read research/checklist.md §0 and the item, plus the files and ids it links; stop if an item it depends on is unticked (GR-08 waits for C-44). Section A items are edits to the formulation doc: propose the change to the user first. Proof items (GR-07–GR-09) follow the proof rule above with the GR-id as C-id (folder research/proofs/GR-##_<slug>/, labels grNN:); the checked G1 proofs (research/proofs/G1-*/summary.tex) are their main inputs. Round 1 > 15 issues or a FATAL on definitions → split the item and stop.
- Codex reviewer budget (D-012; overrides ARIS skill defaults): Codex calls run at `model: gpt-6-astra`, `model_reasoning_effort: "medium"` (D-012 amendment 2026-11-19; never `ultra`/`max`), `sandbox: "read-only"`, `features: {"shell_tool": false}`, with all material pasted into the prompt (the full proof plus the exact excerpts of linked D-/H-/R- entries); the bridge also caps effort at xhigh and turns off Codex sub-agents. /proof-checker: round 1 = exactly 2 fresh `mcp__codex__codex` calls on the full proof with the same checklist, pass A focused on taxonomy Groups A+B (logic, measure theory, stochastic process), pass B on Groups C+D (model/parameter tracking, rules and counts, scope); merge their findings. Round 2 = exactly 1 fresh call covering the fix re-review and the Phase 3.5 check of FATAL/CRITICAL fixes, which is then not blind; record that in PROOF_AUDIT.md. Round 3 (blind) = 1 fresh call only if round 1 found a FATAL: the revised proof plus the original FATAL/CRITICAL issues, no fix notes, no round-2 output. Diff-only call = 1 fresh call if fixes landed after the last call: per fix, the issue, before/after excerpt and the full statements it touches. Max 5 calls per run (D-012 amendment). RENDER_HTML = false. Any other Codex call (more rounds, separate blind review, render gate, ultra calibration): ask the user first. Record the effort that actually ran (the result's `appliedCaps`) in the audit files.
- Experiments: write one JSON per run to experiments/results/ (format: experiments/results/README.md), then `python scripts/make_results_tex.py`.
- Writing paper/*.tex (the paper itself; paper/generalized_rules_formulation.tex is the working formulation draft, exempt until its content moves into the paper): read the relevant results JSON and STATUS.md. Numbers only via \res… macros from paper/results.tex; check with `python scripts/make_results_tex.py --lint-paper`. Theorems: only from `Status: checked` proofs. Main body from their `summary.tex`, appendix copied from `main.tex` with labels unchanged and a `% from … @ <commit>` line (research/proofs/README.md, "Writing the paper").
- Friday / "weekly report": /weekly-report.
- "How do I use /x?", "which skill for…?", "make a new skill": /help-aris.
- Don't create figures, diagrams or schematics in state files.

## Files

- research/STATUS.md: last 3 sessions (did, files, results, decided, unfinished) + resume line. /stage-summarizer.
- research/backlog.md: ledger of Decided (D-), Discarded (X-), Parked (B-). One row each, never deleted.
- research/decisions.md: full rationale per D-id. research/hypotheses.md: H-ids + status.
- research/log/YYYY-MM-DD.md: archive of every session entry.
- research/related_work_matrix.md: papers × dimensions + gaps.
- research/checklist.md: the to-do list for the generalized formulation (GR-##, D-019), with done-when criteria.
- research/archive/: frozen checklists of the Level 1 track (checklist_level1_fig2.md: C-01–C-44; checklist_level1_general.md: G1-01–G1-09 on class 𝔐_F2; checklist_level2.md: parked Level 2 onward, B-009).
- paper/generalized_rules_formulation.tex: the formulation (document of record for the current focus). docs/outputs/: other user-requested reports.
- research/proofs/: one folder per proof item (C-id): main.tex (file of record) + summary.tex (paper fragment, once checked) + /proof-checker audit files; macros.tex holds notation shared across proofs.
- research/abstraction_rules.md: rule catalog R1–R7, R3b (level, route, ε, checks on Figs. 1–2). Add new rules in its template.
- learning/: what the user understands. INDEX.md (how they learn, big picture, K-## concept table with levels 0–4, open confusions; ≤ 100 lines) → areas/<area>.md (one entry per K-id, current understanding only) + log.md (append-only). /learn-log writes it, /explain reads it.
- research-wiki/: ARIS knowledge base (papers, ideas, experiments, claims); edit via ARIS skills only.
- RESEARCH_BRIEF.md: project direction (feeds query_pack).
- literature/: user's reference PDFs/docs (not in git). Read only the file a task names.

## Project Constraints

- Every abstraction must carry a stated guarantee (zero loss, computed bound, or estimated a posteriori) derived from BPMN+OPT annotations.
- Rules act on observable (elapsed) time, never on residual event times (latent in BPMN+OPT Def. 2).
- Report discounted bounds as a proxy; evaluate on the undiscounted H = 200 flow-time objective in simpn (github.com/bpogroup/simpn, branch bpmnopt) (D-007).
- Re-read against the source: Abel et al. 2016; Li, Walsh & Littman 2006 (Thms 2–6, finite MDPs only); Ravindran & Barto 2003 (definition only, Section 3; it proves no SMDP policy-lifting result). See their wiki pages. Verify theorem numbers of other references before citing them.

## Non-Goals

- Level 4 (φ_π*) as a target; FIFO/SPT are baselines only.
- Claiming SMDP discounting or discrete-step finite-horizon bounds as novel (X-006, X-007).
- An LLM proposer as a core method (optional comparison, B-004).

## Compute Budget

- Not yet stated. Current work is theory plus small programs on small fragments (Fig. 2 exact: 324 states); a laptop is enough.
<!-- ARIS:BEGIN -->
## ARIS Skill Scope
ARIS skills installed in this project: 88 entries.
Manifest: `.aris/installed-skills.txt` (lists every skill ARIS installed and its upstream target).
For ARIS workflows, prefer the project-local skills under `.claude/skills/` over global skills.
Do not modify or delete files inside any skill that is a symlink (symlinks point into `/home/moncho/work/ITEC/Auto-claude-code-research-in-sleep`).
Update with: `bash /home/moncho/work/ITEC/Auto-claude-code-research-in-sleep/tools/install_aris.sh`  (re-runnable; reconciles new/removed skills).
<!-- ARIS:END -->