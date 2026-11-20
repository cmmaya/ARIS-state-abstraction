# Making the exact rules general: scope and risks (C-44)

10 November 2026. This is a proposal for the meeting with Arik. Nothing is decided yet. The technical version is `research/scope/C-44_scope_risk_llm.md`.

## Summary

- **Recommendation:** prove one general theorem for the process constructs that Figures 1 and 2 use, in any size, plus loops (rework). Leave OR gateways and boundary events to the journal version.
- **Effort:** about 4–5 weeks of proof work. That leaves time for the experiments and the Figure 2 error bound before the BPM deadline (18 March 2027, to confirm).
- **Top risks:** the BPMN+OPT paper leaves some execution rules open; the definition of the model class could grow too large; reviewers may say "this is old aggregation theory".

## The value in one sentence

For a whole class of BPMN+OPT models, simple checks on the model's annotations tell you which state information can be dropped with zero loss. This turns a hand-made abstraction, with no guarantee, into one with a proof.

## What is proved now

Each result below is proved and checked, but only for one figure.

| What | Where | Model |
|---|---|---|
| The four exact rules (drop unused attributes, count interchangeable objects, drop the clock of exponential events, use flow time as a rate) keep the problem exactly the same | C-01, C-05 | Fig. 2 |
| Dropping the clock of an exponential event is exact even when other durations are uniform | C-03 | Fig. 2 |
| Phase-type durations (chains of exponential steps) also give an exact rule, on the phase model | C-04 | Fig. 2 |
| The same rules on the full chemotherapy process (one rule still rests on two unproved steps) | C-38 | Fig. 1 (simpn) |
| Exact means the best policy stays the best, for any horizon, also without discounting; the paper's hand-made abstraction is *not* exact | C-02, C-33 | Fig. 2 |

Terms used above:
- **Exact**: the reduced model predicts the next reduced state, the waiting time and the cost exactly as the full model does.
- **Phase-type**: a duration built from several exponential steps in a row.

## What "generalizing" means

Today we have checked two examples. We want one statement of the form: *for every model in class 𝔐, if rule k's check passes on the model, then rule k's reduction is exact.*

Concretely, we must do four things:
1. Describe the class 𝔐 precisely: which BPMN elements, which durations, which decisions.
2. Write each rule's check as a precise test on the model.
3. Prove each rule exact for every model in the class.
4. Prove that the rules can be applied one after the other.

Figures 1 and 2 then become examples, and they must give the known numbers again (324, 291 and 142 states for Fig. 2).

## Three scope options

| Option | What it covers | Proof effort | Fits BPM 2027? |
|---|---|---|---|
| A | Exactly the elements of Figs. 1–2 (tasks, resource pools, XOR/AND gateways, appointments, the three decision types), in any number | 3–4 weeks | Yes, but may look like "two figures, generalized" |
| **A+ (recommended)** | A, plus loops (rework) that always pass through a timed task | 4–5 weeks | **Yes** |
| B | A+, plus OR gateways and boundary or timer events | 8–12 weeks | No (journal) |
| C | Any BPMN+OPT model | More than 12 weeks; part of it is likely false | No |

A useful finding: the BPMN+OPT paper itself allows only XOR and AND gateways (Def. 1). OR gateways and boundary events are not in the language. Option B therefore means extending BPMN+OPT first. Option A+ covers everything the language really uses. It also closes an open item for Fig. 1 (C-35) as a side effect.

## Top 5 risks and what we do about each

1. **The paper leaves some execution rules open.** Examples: the order of events that happen at the same time; whether an appointment time triggers a decision (in simpn it does not); whether "do nothing now" is allowed; what the policy may observe.
   *What we do:* make each choice an explicit setting of the model class, follow simpn where the paper is silent, and ask Arik (questions below).
2. **The class definition grows out of hand.** Writing out Fig. 1 alone took a long definition, and the first review found a fatal gap in it.
   *What we do:* describe the class through a few general building blocks, prove the rules once against those blocks, and keep a strict time box. If we fall behind by week 2, we drop loops (go back to option A).
3. **Reviewers may say "this is old theory".** Exact aggregation of Markov models is known: lumpability, symmetry reduction in coloured Petri nets, and minimization of decision processes.
   *What we do:* cite these works as the closest related work. Stress what is new: decisions and policies, non-exponential durations, rules read directly from the BPMN+OPT annotations, and proofs that the hand-made abstraction fails. Read the full texts of the closest papers before writing related work (so far only their abstracts were read).
4. **Durations without randomness, and ties.** BPMN+OPT allows fixed durations. Our proofs assume random durations with no exact ties. Appointments on a 5-minute grid do create ties.
   *What we do:* allow fixed times only as known times (such as appointments). Make the tie-breaking rule part of the model. Add a test model with ties.
5. **Schedule.** About 18 weeks remain to 18 March. The general theorem, the Fig. 2 error bound, the experiments and the writing all compete for that time.
   *What we do:* set checkpoints at weeks 2, 4 and 5, with a fallback to option A. Run the main experiment (H-001) in parallel. Move option B and the general error bound to the journal version.

Other risks are in the technical file (K1–K14). They include: cases running parallel branches, a cost booked as a lump at the end, what the policy can observe, and differences between simpn and the paper.

## What we need from Arik

Questions about the meaning of BPMN+OPT:
- When two events happen at the same time, which one goes first? Is simpn's random choice the reference?
- Is "do nothing now" (a 0-valued assignment) allowed as a decision?
- Should an appointment time itself trigger a decision?
- What does the policy see? Does the object state record when a task started, and which patient type each oncologist serves?
- May durations be fixed (non-random)? How are ties resolved then?
- Does a task's attribute update happen at its start or at its end? Is the random part a fresh draw each time?
- Are only XOR and AND gateways intended? Are loops allowed? What happens if no XOR condition, or more than one, is true?
- Is the `measurements` attribute meant to be unused? Which Fig. 1 is the reference: the paper's or simpn's?

Questions about scope and venue:
- Is option A+ enough for a BPM 2027 Foundations paper, or are OR or boundary events expected?
- Is this split right: conference = general exact theorem + Fig. 2 experiments; journal = + general error bounds?
- Can you confirm the BPM 2027 dates (4 and 18 March; the site also shows 30 June) and the page limit?
- What is the publication status of BPMN+OPT, and how should we cite it? Is its definition frozen? Who are the authors of our paper?
