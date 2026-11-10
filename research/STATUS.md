# STATUS
<!-- Last 3 sessions only, newest first. Written by /stage-summarizer. Older sessions: research/log/. -->

**Resume:** Commit S9–S13 (nothing committed since 9365728), then C-32: check simpn's draws against C-03 E2/E6, the Fig. 2 timed-events check and the C-31 wrapper rule; then the C-20 + C-23 state-count script with our own φ adapter (closes C-36).
**Stage:** implementation · **Updated:** 2026-11-09

## S13 · 2026-11-09 · C-36, C-26 decided; C-31 proved
- Did: C-36: read simpn @8776bf0 (no ⊥; one assignment per epoch) and BPMN+OPT (sequential, p. 10/12; ⊥ ambiguous); user chose no ⊥ (291 / 142 reachable at K = 5); simpn's level 0 counts idle oncologists (108), its level 1 is the paper's s̃ (144), not φ. C-26: option (C). C-31: user chose to name the information; /proof-writer + /proof-checker (4 Codex calls, xhigh, D-012): clock + object valuation + action log suffice; PASS. Learning: K-10–K-16.
- Files: research/{backlog,decisions,checklist,abstraction_rules,hypotheses,STATUS}.md, research/log/2026-11-09.md, research/proofs/C-31_policy_information/ (main.tex, summary.tex, PROOF_AUDIT.md/.json, PROOF_SKELETON.md, PROOF_CHECK_STATE.json), research/proofs/macros.tex, research/proofs/{C-01,C-02,C-03}_*/main.tex + PROOF_AUDIT.md (C-31 wording), research-wiki/claims/c31-policy-information-fig2.md, CLAUDE.md, learning/{INDEX.md,log.md,areas/mdp.md,areas/bpmn-opt.md,areas/abstraction.md}
- Results: —
- Decided/discarded: D-016 (no postpone on Fig. 2; counts 291 / 142), D-017 (PH guarantee on the phase-augmented model + history-only remark; exponential main case), D-018 (+ amendment: policy information = clock, object valuation, action log), X-011 (belief-over-phases treatment in this paper)
- Unfinished: C-31 and C-26 done; C-36 open only for C-20's RQ1 JSON (291 / 142); new C-40 (after-the-fact bound, Level 2). Next: commit S9–S13, then C-32 (now incl. the wrapper rule), then the C-20 + C-23 script with our own φ adapter (simpn has none). C-19 → C-17 need the PDFs; C-27 needs the venue.

## S12 · 2026-11-08 · C-39: diff-only re-review of late fixes
- Did: ran C-39 (side session). 6 fresh diff-only Codex calls (gpt-6-astra, xhigh, read-only, shell off, inline; issue + before/after + touched statements only): C-01 R3-N2, C-03 N1, C-04 N1/N2, C-33 R2-01, C-38 D-1 PASS; C-05 R3-01 closed, raw WARN with one new MINOR C39-01 (measurability sentence in c05:thm:f1's proof), fixed with the reviewer's wording, then re-reviewed with the user's OK (1 call): PASS. C-02 had no unreviewed fix. Before-text exact for C-05/C-38 (local edit history), reconstructed from audit notes for C-01/C-03/C-04/C-33. No fix in any checked proof is now unreviewed.
- Files: research/proofs/{C-01,C-02,C-03,C-04,C-05,C-33,C-38}_*/PROOF_AUDIT.md, research/proofs/{C-01,C-03,C-04,C-05,C-33,C-38}_*/PROOF_AUDIT.json, research/proofs/C-05_r2_identity_bound_actions/main.tex, research/{checklist,STATUS}.md, research/log/2026-11-08.md, CLAUDE.md
- Results: —
- Decided/discarded: —
- Unfinished: C-39 done. Next C-26, then C-32. Nothing committed: the working tree also holds S9–S11.

## S11 · 2026-11-08 · C-30: choose the evaluation objective
- Did: explained C-30's three objectives: (a) clipped accrual ∫₀²⁰⁰ n du, (b) simpn's convention (pays until the first event after 200), (c) per-patient average cycle time; C-02 covers (a) and (b), not (c) (C-01 rem:lump: ages are deleted at Level 1 and (c) is a ratio). Linked the choice to H-001, C-21, C-22 (Table 1 targets are (c)). User chose (a); simpn's reason for (b) is not documented. Learning doc: K-08, K-09 new (1); open confusion K-09.
- Files: research/{backlog,decisions,checklist,hypotheses,STATUS}.md, research/log/2026-11-08.md, experiments/results/README.md, CLAUDE.md, learning/{INDEX.md,log.md,areas/mdp.md}
- Results: —
- Decided/discarded: D-015 (Fig. 2 objective = (a), computed from simpn runs by clipping the interval that crosses 200; (b) only as a check; (c) only for the Table 1 reproduction in C-22, not covered by C-02; Fig. 1 left to C-34); H-001 test now names (a)
- Unfinished: C-30 done; its timed-events check moved to C-32. Next C-26; C-39 any time. Nothing committed: the working tree also holds S9 and S10.
