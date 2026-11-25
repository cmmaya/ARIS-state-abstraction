# Experiment plan: generalized rules on Fig. 2 (simpn)

Written 2026-11-23. Source of the method: `docs/outputs/generalized_rules_formulation.tex`
(observable state Def. 1, readers Def. 3 + attribute sets, Coarsen Def. 5, Quotient Def. 6, Fig. 2 walkthrough).

## Goal

Run the generalized procedure mechanically on Fig. 2:

1. take the Fig. 2 model written with its BPMN+OPT annotations;
2. for every (reader, attribute) pair, decide the read case from the written expression and get the groups f_{ρ,a};
3. combine over readers (f_a, f_O), choose the operation (drop / coarsen / quotient) per attribute;
4. print the table of reads and the abstractions applied, and the number of states before and after.

Success = the procedure, given only the annotations, reaches φ = (n1, n2, b_o1, b_o2) and the counts already in
`experiments/results/rq1_state_counts_fig2.json` (K = 5): start without clocks 8,307 / 4,610 / 7,387 / 3,690;
φ 324 / 175 / 291 / 142; paper's s~ 144 / 105 / 111 / 72 (all / decision / reachable / reachable decision).

What this experiment shows: the rules can be *derived* from the annotations by a fixed procedure.
What it does not show: exactness. That comes from the checked proofs (C-01, C-03, C-05, G1-01..G1-07) and, for
the reading procedure in general, from a soundness statement that is not proved yet (add a C-## for it).

## Folder layout

```
experiments/fig2_generalized_rules/
  PLAN.md               this file
  model_fig2.py         Fig. 2 as BPMN+OPT annotations (types, attributes, readers as expression trees)
  readers.py            expression AST + the read-case classifier + f_{ρ,a} / f_O construction
  abstraction.py        combine over readers, pick the operation per attribute, compose the steps
  run_fig2.py           entry point: builds everything, prints the report, writes the results JSON
  tests/test_fig2.py    checks listed under "Tests"
```

Results: one JSON in `experiments/results/g_rules_fig2.json` (format: `experiments/results/README.md`), then
`python scripts/make_results_tex.py`.

## Step 0: simpn and the model source

- simpn: github.com/bpogroup/simpn, branch `bpmnopt`, commit `8776bf0` (the one every Fig. 2 result uses).
  It is not checked out on this machine; clone it outside the repo and pass its path as an argument.
  Load it with `experiments/simpn_wrapper.load_simpn(simpn_dir)`; the model is `er_paper/models/fig2_problem.json`.
- First task: open `fig2_problem.json` and record **how** each annotation is stored there
  (ptime per (oncologist, type), arrival law, type mix, Mom, Con, Obj, behaviours). Two outcomes:
  - stored as declarative data / expressions → parse them into our AST directly;
  - stored as Python code or hard-wired in `smdp_env` → write them in `model_fig2.py` as expressions, by hand,
    following BPMN+OPT Def. 1 and Section 4 (`literature/BPMN OPT.pdf`, p. 6–7, 11–13), and add a test that
    every hand-written number equals the simpn JSON value.
  Write the outcome at the top of `model_fig2.py`.
- Durations: simpn's Fig. 2 uses **uniform** examination times; the formulation's walkthrough uses the
  **exponential** version (rates μ(o, k)). Run both variants (see Step 3).
- `ξ` is not in simpn: add it as a synthetic case attribute (finite domain, read by no annotation), as in the
  walkthrough, so the first step is exercised.

## Step 1: the model as annotations (`model_fig2.py`)

- Types (Section 3 + Def. 1): Patient = {id, type ∈ {P1, P2}, loc, start, complete, loc_since, ξ};
  Oncologist = {id, loc, loc_since}; source A_E = {id, last, count}.
- `loc` split into `loc.place` (Val) and `loc.ptr` (Ptr), as in "Kinds of attribute".
- Readers (Ann), each an expression tree over `v_t(o, a)`:
  `ptime_Examination` (table indexed by oncologist id and patient type), `iat_E`, `gen_E` (type mix, ξ),
  `beh` (writes loc, loc_since, start, complete), `auth`, `Mom`, `Con`, `Obj` (accrual form ∫ n(u) du).
- Kind of each attribute (Id / Ptr / Time / Val), from its domain.

## Step 2: the read-case checks (`readers.py`)

For each reader ρ and attribute a, walk ρ's expression and classify how a occurs:

| Case | How a occurs in ρ | f_{ρ,a} |
|---|---|---|
| 1 absent | not at all | one group, Dom(a) |
| 2 constants | only in comparisons with constants (a = c, a > c, ...) | the regions cut by those constants |
| 3 table entry | as the index of a table (e.g. ptime per (o, type)) | values whose table entries are equal |
| 4 opaque | inside arithmetic or a general function | one group per value (keep everything) |
| 5 time | a Time attribute (elapsed t − v_t(o, a)) read through a duration law | one group if the law is memoryless (exponential); otherwise keep the clock |

- Case 3 ("table from entry selection"): build the table explicitly (rows = values of the indexing attributes,
  cells = the law or value), compare cells, and print it. On Fig. 2: ptime(o, type) → P1 ≠ P2 for each o
  (keep type); o1 ≠ o2 (keep oncologist identity). Attribute-set version: compare cells jointly over the
  indexing attributes (as in the formulation's priority example) and report if it merges more than per attribute.
- Indirect reads: if `beh` writes b from a and some reader reads b, a is read through b (fixpoint). On Fig. 2
  none is expected; the code must check and report it, not assume it.
- Time attributes: also check the time condition of Coarsen (the kept group evolves on its own). Case 5 decides
  it from the law: exponential → drop; uniform → keep (state stays continuous; report, do not hide).
- Ptr (`loc.ptr`): record what the reader reads *through* the pointer (here: the served patient's type).

## Step 3: combine and apply (`abstraction.py`)

- f_a = join over readers of f_{ρ,a}; f_O per type for attribute sets.
- Operation per attribute: single group → drop; Val/Ptr/Time with several groups → coarsen to f_a;
  Id → quotient (patients by kept attribute set; oncologists keep identity if ptime differs between them);
  Ptr read through the target → replace by the target's kept value (b_o).
- Apply in the walkthrough's order (drop ξ, quotient, drop clocks, drop start) and record the state after each.
- Variants: (E) exponential durations; (U) simpn's uniform durations. Expected: (E) reaches φ;
  (U) keeps loc_since of busy oncologists (not memoryless), so the result is φ + one clock per busy oncologist.
  Report (U) as such; it is where R3b / R5 would come in (out of this experiment).

## Step 4: count states

- Reuse `scripts/count_states_fig2.py` (enumeration at K = 5, reachable from the empty system, no postpone, D-016)
  for the timeless states; do not write a second enumerator. Assert the counts equal
  `rq1_state_counts_fig2.json` and store them under `_reproduced` (results README rule P4: no second macro).
- New numbers only for what the old JSON does not have (e.g. per-step counts if they differ, the (U) variant's
  discrete part, the attribute-set vs per-attribute group counts).

## Step 5: report (`run_fig2.py`)

Print, in this order:
1. the read table: reader × attribute → case, groups;
2. the entry-selection table(s) built in case 3;
3. per attribute: kind, f_a (groups), operation, rule name (R1–R4) it corresponds to;
4. the state after each step (on the walkthrough's example state) and the state counts per step;
5. variant (E) vs (U) summary.

Then write `experiments/results/g_rules_fig2.json` (`_meta`: commit, date, simpn commit 8776bf0, K = 5,
variant, script path; no seeds needed: no simulation) and run `python scripts/make_results_tex.py`.

Optional, only if time: a simulation check with `experiments/phi_fig2.py`'s rule (φ from token values, never
token times) that the derived φ equals the existing adapter's φ along simpn runs.

## Tests (`tests/test_fig2.py`)

- every hand-written annotation number equals simpn's JSON (if Step 0 needs hand-writing);
- read cases: ξ → case 1 for every reader; type in ptime → case 3, two groups; loc.place in Mom → case 2;
  start in Obj (accrual form) → case 1; loc_since in ptime → case 5, one group under (E), kept under (U);
- the derived abstraction equals φ = (n1, n2, b_o1, b_o2) of C-01 (`c01:def:abstractions`);
- counts equal `rq1_state_counts_fig2.json` (324 / 175 / 291 / 142; 8,307 / 4,610 / 7,387 / 3,690);
- a negative test: change ptime so that P1 and P2 have equal laws for both oncologists → type is dropped
  and the procedure reports the merge; change one cell so o1 = o2 → oncologists are pooled.

## Out of scope

AND gateways, loops, several tasks (outside 𝔐_F2); minimal groupings; proving the reading procedure sound
(separate C-## proof item); the paper's text.
