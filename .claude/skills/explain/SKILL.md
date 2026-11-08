---
name: explain
description: "Personalized explanation for Camilo: builds on what the user already understands (learning/INDEX.md), narrates from the problem inside the project's big picture, summary first, step overview when multi-step, every formula element named, condensed and iterated. Use when the user says \"/explain\", \"explain X\", \"I don't get X\", \"what does this formula mean\", \"walk me through…\", \"why do we need X\", or replies \"unclear: …\" / \"shorter\" / \"example\" to a previous explanation."
argument-hint: "<topic | formula | R-/D-/C-/K-id | file:section> [— unclear: <part> | shorter | example]"
allowed-tools: Read, Glob, Grep, Skill
---

# Explain

Request: $ARGUMENTS

Read-only. Answer in the user's language. Never invent project facts; if a source doesn't say it, say so.

## 1. Know the reader (cheap)

1. Read learning/INDEX.md only: How I learn, Big picture, Concepts, Open confusions.
2. List the prerequisites of the topic. For each: K-row with Lvl ≥ 2 → known (reuse their one-liner, don't re-explain); Lvl 1 → recall in one line; absent/0 → must explain, as a step or one inline line.
3. Open areas/<area>.md only for K-ids you will lean on or that are in Open confusions (grep `### K-##`, read that entry). Use their "Hook" (analogy that worked) and avoid what is listed as "Shaky" without addressing it.

## 2. Get the facts (CLAUDE.md routing, minimum reads)

- R-id → grep its section in research/abstraction_rules.md. D-id → its entry in research/decisions.md. H-id → research/hypotheses.md. C-id → its item in research/checklist.md, then grep the lemma in research/proofs/<C-id>_*/main.tex.
- Paper/prior result → `/research-wiki query "<topic>"`, then only the pages the pack names.
- General concept (not project) → from your own knowledge, but still tie it to the Big picture when it helps.
- Prefer Fig. 2 numbers (two patient types, two oncologists, 324 vs 144 states) as the running example.

## 3. Draft in this shape

```
**In short:** <2–3 plain lines: the answer itself>

**Where it fits:** <project goal> → <sub-problem> → <this>.   (1–2 lines, from Big picture)

**The problem:** <what we want, what goes wrong without this; concrete, on Fig. 2 if possible>

**Steps:** 1. <title> 2. <title> 3. <title>        (only if > 1 step; ≤ 5)

### 1. <title>
<problem this step solves → the idea → what it buys us>. Link known ideas: "(this is K-04: <their one-liner>)".
$$<formula in LaTeX>$$
- $<symbol>$: <what it is, in words> (Fig. 2: <value/meaning>)
- … every symbol, including indices and constants
Read it as: "<the formula as one plain sentence>". <one line: what makes it big/small>

**In summary:** <2–4 bullets: the chain problem → idea → result, with the key formula if any; what to remember, now that the steps are seen>

**Check:** <one short question whose answer shows they got the key point>
**New for you:** <concepts not in INDEX or that went up a level> → `/learn-log` saves them
```

Formulas: always LaTeX so they render: display formulas in `$$…$$` on their own lines, symbols and short expressions inline in `$…$` (e.g. $\gamma$, $\varepsilon_T$, $|S_A|$, $\mathbb{E}[e^{-\beta\tau}]$). Never put math in backticks or plain Unicode. A tiny number example only when it makes the formula click.

## 4. Iterate before sending (≥ 2 passes)

Pass A (correct): every symbol defined? every claim backed by a source from §2? steps in dependency order?
Pass B (condense): delete sentences that don't serve the problem; replace jargon with plain words or a K-id they know; no repeats between "In short" and the steps; "In summary" ties the steps together (problem → idea → result), it doesn't copy "In short"; one idea per sentence.
Budget: ≤ 30 lines single step, ≤ 60 multi-step. Over budget → explain steps up to the budget and end with "Next: step k (<title>) — say 'go on'".

## 5. Follow-ups

- "unclear: X" → re-explain only X, from a different angle (new example or analogy), shorter than before; no repeat of the rest.
- "shorter" → "In short" + step titles + formulas + "In summary" only. "example" → one worked Fig. 2 example.
- The user paraphrases correctly / answers the Check → tell them in one line, and note it for /learn-log (it is evidence for a level).
