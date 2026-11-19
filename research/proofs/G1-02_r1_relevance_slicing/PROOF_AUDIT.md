# PROOF_AUDIT — G1-02 R1 relevance slicing on M_F2

Reviewer: Codex MCP, model gpt-6-astra, effort xhigh (appliedCaps: features.multi_agent forced false), sandbox read-only, shell_tool off, all material pasted (D-012). 4 calls of max 5. RENDER_HTML = false.

## Round 1 (2 fresh calls)
- Pass A (Groups A+B), thread 01a1f609-a7e0-7eb0-b233-46393f37a24a — WARN.
  - A01 UNJUSTIFIED/LOCAL: filtration must include holding times. Source already had F_r = σ(Y_0,E_1,…,Y_r); transcription artefact. No change.
  - A02 UNCLEAR/LOCAL: read sets are presentation data; incompleteness proof conflated model and presentation.
  - A03 INVALID/LOCAL: (A+) fixpoint propagated relevance forward (to outputs). Counterexample z:=x.
- Pass B (Groups C+D), thread 01a1f60f-6648-7381-a284-7a7850506feb — WARN.
  - B-01 = A03. B-02 = A02. B-03 UNCLEAR/LOCAL: ψ_R1(†) undefined.
  - Fig. 2 test confirmed (reduced exponential kernel = C-01's; g^(1)=id).
- No FATAL/CRITICAL. Counterexample pass: reviewers tried correlated marks, empty/total deletion, zero weights, β=0, N=∞, postpone, unauthorized pairs; none breaks the theorem.

## Fixes
1. A03/B-01 (WEAKEN/CORRECT remark): backward fixpoint S ↦ S ∪ ⋃_{Writes(b)∩S≠∅} Reads(b). Out-of-scope remark only.
2. A02/B-02 (ADD_DERIVATION): presentation data 𝔞, Reads(M;𝔞); same kernels ⇒ same ground model; proposition applies theorem to (M,𝔞').
3. B-03 (ADD_DERIVATION): ψ_R1(†)=†.

## Round 2 (1 fresh call, NOT blind: it saw the fixes and round-1 issues), thread 01a1f615-5ef0-70c2-9ea5-ee044c7fa29d — WARN
- A01, A02, B-03 closed; A03 partial: fixpoint lacked a seed (least fixpoint ∅). Phase 3.5: statement–conclusion match unaffected, no assumption strengthened.
- Fix 4: seed S_0 (direct reads) added.

## Diff-only call, thread 01a1f616-6ac1-7ea3-8a10-6cf32d0872b3 — PASS
No round 3 (no FATAL in round 1).

## Verdict: PASS. Theorem statement unchanged across fixes.
