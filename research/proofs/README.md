# research/proofs

One folder for each checklist item that ends in a proof or formal statement, for example C-01–C-06, C-10, C-11, C-13, C-24 and C-25.

## Layout

```
research/proofs/
  C-01_level1_exactness/
    main.tex              statement + assumptions + proof (standalone article, compiles on its own)
    PROOF_AUDIT.md        written by /proof-checker (cumulative audit log)
    PROOF_SKELETON.md     written by /proof-checker
    PROOF_CHECK_STATE.json
    proof_audit_report.tex / .pdf
```

- Name each folder `<C-id>_<short_slug>`, using the id from research/checklist.md. Make one folder per item, even when a later item reuses an earlier result. In that case `\input` or cite the earlier folder.
- `main.tex` is the file of record. Its first lines are a comment header:

  ```latex
  % C-id: C-01   Status: draft | checked | unrecoverable
  % Links: D-003, claim:level1_horizon_independent, rules R1-R4
  % Assumptions: exponential durations, Fig. 2, elapsed-time state (no residuals)
  ```

- Put each result in a `\begin{theorem}...\label{thm:...}` block (or lemma/proposition), so that /proof-checker's statement table can find it.

## Workflow

0. Gather: read the C-id's item in research/checklist.md, every D-/H-id it links (research/decisions.md, research/hypotheses.md) and every rule it names (research/abstraction_rules.md). These are the proof's assumptions and definitions. Name those files in the /proof-writer prompt, because it reads only the files it is given.
1. Draft: `/proof-writer` with the target `research/proofs/<C-id>_<slug>/main.tex`. Without a target it writes `PROOF_PACKAGE.md` in the repo root, so always pass the target.
2. Check: run `/proof-checker` on that folder. Its audit files land next to `main.tex`.
3. When the acceptance gate passes, set `Status: checked` in the header. Before ticking, do the hand-off steps in "Feeding the paper" below: open items → checklist (P3), numbers → results JSON (P4), `summary.tex` (S). Then tick the C-id in research/checklist.md with `evidence: research/proofs/<folder>/main.tex + PROOF_AUDIT.md`, and update the linked wiki claim status.
4. If the proof fails, set `Status: unrecoverable`. Leave the C-id open and add a new C-## item for the missing assumption or lemma.

## Feeding the paper

A proof is used in three places. Each has one source:

| Use | Source | Who reads it |
|---|---|---|
| Paper appendix (full statements + proofs) | `main.tex` | /paper-write, when writing the appendix |
| Paper main body (statement, assumptions, sketch) | `summary.tex` | /paper-plan, /paper-write |
| Status and scope for queries | wiki claim | /research-wiki query, never the paper text |

`main.tex` remains the file of record. `summary.tex` and the paper copy are derived from it and must not say anything it doesn't.

### Conventions for proofs (P1–P4)

- **P1 · Labels carry the C-id.** Prefix every label with the folder's C-id in lowercase without the hyphen: `c01:thm:main`, `c01:as:init`, `c05:def:actions`. A proof that uses another proof's result names it as `C-01, Lemma \texttt{c01:lem:lump}`; in the paper this becomes `\ref{c01:lem:lump}`. Then the appendix can hold all proofs without label clashes.
- **P2 · Shared notation in `research/proofs/macros.tex`.** A symbol used by more than one proof (configurations, rates, policies, abstraction maps) is defined once there. Every `main.tex` loads it with `\input{../macros.tex}` after its packages. Local `\newcommand`s are only for symbols that appear in that proof alone; LaTeX refuses one that redefines a shared macro, so a clash shows up when compiling.
- **P3 · Open items leave the proof.** `main.tex` ends with `\section{Scope and open items}`. Each open item there (an unchecked modelling fact, a missing lemma, a stronger version left out) names a C-id: an existing one, or a new C-## item added to research/checklist.md in the same session. An open item without a C-id blocks the tick.
- **P4 · Numbers the paper will quote go to results JSON.** State counts, ε values and bound constants that appear in a theorem or corollary go to `experiments/results/proofs/<c-id>_<slug>.json`, with `_meta` = `{"proof": "research/proofs/<folder>/main.tex", "commit": "<hash>", "checklist": "<C-id>"}`. Then run `python scripts/make_results_tex.py`. `main.tex` keeps the literal number (it compiles on its own); the paper uses only the `\res…` macro.

### `summary.tex` (S)

Written in the session that sets `Status: checked`, next to `main.tex`. It is not a standalone document, only a fragment for the paper:

```latex
% Summary of research/proofs/<folder>/main.tex @ <commit of the checked main.tex>
% Results: c01:thm:main, c01:cor:count
\begin{theorem}[...]\label{c01:thm:main}   % statement copied verbatim from main.tex
...
\end{theorem}
% Assumptions: one sentence each, citing the labels (c01:as:structure, ...)
% Proof sketch: at most 10 lines, naming the key lemmas by label
% Scope: 1-2 sentences (same as the wiki claim's "Honest scope")
```

/proof-checker doesn't audit `summary.tex`. Statements must be copied unchanged from the checked `main.tex`, so that a diff of each theorem block shows no differences. The sketch may leave out steps, but must not add claims.

### Writing the paper

- Use only proofs with `Status: checked`. A theorem from a draft proof is not stated in the paper, not even as "we conjecture".
- Main body: statements and sketches from `summary.tex`. Appendix: the full statements and proofs from `main.tex`, labels unchanged. Copy `macros.tex` into `paper/` with the proofs. The paper must compile on its own (Overleaf), so copy the text: no `\input` from `research/`.
- Start each copied block with `% from research/proofs/<folder>/main.tex @ <commit>`. Before submitting, and whenever a proof is re-checked, a copy is stale if `git log <commit>..HEAD -- research/proofs/<folder>/main.tex` lists commits; then copy it again.
- When calling /paper-write, give it the paths of the `summary.tex` and `main.tex` files for the theorems in the paper plan, and answer Y to its "Inline full proofs" prompt.
- Numbers that come out of a proof go through `\res…` macros (P4), never as literals copied from the proof.

### Proofs written before P1–P4

C-01–C-05 were written before these conventions: they use unprefixed labels (e.g. `as:obj`, `def:config` appear in several proofs), local macros only, and their open items are not all in the checklist. They must be migrated (labels, `macros.tex`, P3, P4, `summary.tex`) before the paper stage. Re-running /proof-checker is needed only if a statement's mathematical content changes.
