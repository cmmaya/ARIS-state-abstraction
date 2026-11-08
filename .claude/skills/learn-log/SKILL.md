---
name: learn-log
description: "Adds what the user now understands (or still finds shaky) to the learning doc learning/ (INDEX.md + areas/<area>.md), condensed, in the user's own words, with an evidence-based level. Also calibrates the doc and records explanation-style feedback. Use when the user says \"/learn-log\", \"I get it now\", \"I understand X as…\", \"save this to my learning\", \"add to my learning doc\", \"calibrate my learning\", or at session end after /explain was used."
argument-hint: "[empty = harvest this session | <what I understood, in my words> | calibrate [area] | style: <feedback>]"
allowed-tools: Read, Write, Edit, Glob, Grep, AskUserQuestion
---

# Learn Log

Input: $ARGUMENTS

Writes only learning/. Answer in the user's language; write entries in the language the user used for them.

## 1. Read

learning/INDEX.md. Then only the areas/<area>.md files whose K-ids you will touch (grep `### K-##`).

## 2. Collect evidence (by mode)

- **Empty → harvest:** from this conversation: concepts explained (/explain or otherwise), the user's paraphrases, answers to "Check" questions, stated confusions ("I don't get…", "unclear: …"), style feedback.
- **Free text:** the user's statement is the "My words" of that concept; infer the concept, prerequisites, project links.
- **calibrate [area]:** list ≤ 12 core concepts not yet in INDEX (from the INDEX areas, RESEARCH_BRIEF.md, research/abstraction_rules.md headings). Ask the user to reply `n:level` per concept (0–4, see INDEX Levels), optionally with one line in their words. Write rows with source "self-rated".
- **style: …** → update `## How I learn` only (add, merge or replace a bullet; ≤ 8 bullets). Skip §3–4 unless concepts were also given.

## 3. Levels (evidence, not guesses)

- Only explained to the user → 1 seen. Paraphrased correctly in their own words → 2. Used the formula / applied it to Fig. 2 / answered a Check → 3. Explained or derived it unprompted → 4. Self-rated → the user's number.
- Raise one step per piece of evidence. Lower only when the user shows a confusion; then add it to Open confusions.

## 4. Write (condense, don't accumulate)

1. Match existing K by name or synonym → update in place. Else next free K-id (highest in INDEX + 1). Area = best fit from INDEX `## Areas`; new area only if none fits (add it there, one line).
2. Entry in learning/areas/<area>.md (create with `# <area>` if missing), ≤ 10 lines:
```
### K-07 · Uniformization
- Level: 2 intuition · 2026-11-07 · evidence: paraphrased in session
- My words: <user's phrasing, verbatim or tightened; if none: ≤ 2 lines marked "(agent's wording)">
- Hook: <example/analogy that made it click> or —
- Formula: $<LaTeX>$: <each element ($symbol$) in 3–5 words> (only if central)
- Shaky: <what is still unclear> or —
- Needs: K-03, K-05 · Project: R3b, D-008, C-04
```
3. Entry = current understanding only: replace old wording (git keeps history). Merge duplicate or overlapping entries. Area file > 150 lines → condense the longest entries.
4. INDEX: upsert the row `| K-07 | Uniformization | 2 | <one-liner ≤ 12 words, from My words> | mdp |`, ordered by K. Sync `## Open confusions` (`- K-07: <shaky, ≤ 12 words>`; remove when Shaky is —). If the user restated the project, update `## Big picture` in their words (≤ 8 lines) and drop its "agent's draft" comment. INDEX > 100 lines → merge rows into broader concepts.
5. Append to learning/log.md: `<date> · <topic> · K-07 new (1), K-03 1→2, style +1`.

## 5. Reply

≤ 3 lines: K-ids added/changed with levels, open confusions (worth an `/explain` next), anything the user should restate in their own words.
