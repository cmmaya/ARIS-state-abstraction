# PROOF_AUDIT — GR-15 (research/proofs/GR-15_ground_smdp_general/main.tex)

Date: 2026-12-06. Reviewer: Codex MCP, model gpt-6-astra, model_reasoning_effort medium, sandbox read-only, features.shell_tool false (D-012 + amendment 2026-11-19). appliedCaps on every call: "features.multi_agent forced false". Material pasted into prompts (proof + excerpts of D-013, D-018, D-020, c03:def:resid, c03:lem:race, G1-01 results). Calls used: 4 of 5.

| Call | Kind | Thread | Result |
|---|---|---|---|
| 1 | Round 1 pass A (Groups A+B), full proof | 01a24a45-8d03-72f1-ba79-f4942b4a1141 | REJECT: 1 CRITICAL, 1 MAJOR, 1 MINOR |
| 2 | Round 1 pass B (Groups C+D), full proof (condensed transcription) | 01a24a47-9367-70f0-ab87-7ef8ac1ddb29 | REJECT: 5 MAJOR, 1 MINOR |
| 3 | Round 2: fix re-review + Phase 3.5 check of the CRITICAL fix (NOT blind: saw round-1 issues and fix notes) | 01a24a49-f1d3-7733-93ae-ecba0bc213ee | ACCEPT WITH FIXES: 7 resolved, 2 partial, 3 new MINOR |
| 4 | Diff-only on N-01–N-03 | 01a24a4b-8857-7683-a06e-9aafb488c792 | ACCEPT |

Round 1: 9 issues, no FATAL (≤ 15, no split). No round 3 (no FATAL).
Note: pass B received a condensed faithful transcription of the proof, not the verbatim file; pass A received the full proof.

## Issues and fixes
- A-01 CRITICAL — decision protocol unspecified (Mom eligibility ≠ immediate decision). Fixed: explicit sequential protocol (D-016) in (S5); theorem hypotheses list it. Round 2: RESOLVED; theorem (b) checked to follow.
- A-02 MAJOR — cemetery/empty calendar/0·∞ in reward. Fixed: Ŷ = Y°∪{†}, kernel to [0,∞]×Ŷ, reward as extended integral with conventions, A3(a) allows finite event sequences. Round 2 PARTIAL → N-01 fixed → RESOLVED.
- A-03 MINOR — (A1) wording overclaimed independence. Fixed (fresh innovations; conditional law). RESOLVED.
- B-01 MAJOR — F_i(y) need not recover the start-time law. Fixed: recoverability is a representation requirement in (S2), may enlarge y_t (GR-18). RESOLVED.
- B-02 MAJOR — probabilistic hypotheses stronger than doc (A1); init is a hypothesis. Fixed: stated explicitly in theorem headline and (A1) text. RESOLVED.
- B-03 MAJOR — no representation contract to BPMN+OPT semantics. Fixed: "Representation contract" paragraph; theorem conditional on it (GR-18). RESOLVED.
- B-04 MAJOR — observation filtration attributed to D-013. Fixed: filtration defined directly; expired slot observed is an assumption; D-018 policies a subclass. RESOLVED.
- B-05 MAJOR — M_F2 corollary overclaim. Fixed: restricted to G1-01's init and policies; hypothesis-by-hypothesis check. PARTIAL → N-02 fixed → RESOLVED.
- B-06 MINOR — flow premise. Fixed: θ_u(O+,t)=(O+,t+u). RESOLVED.
- N-01, N-02, N-03 MINOR (round 2) — transitions after termination; S4 disjointness vs restart; time-0 innovations. Fixed; diff-only call RESOLVED.

## Verdict
Status: checked. The theorem is conditional on the clock form (incl. representation contract, recoverable start-time laws, observed expired slot, sequential protocol) and on (A3) as a hypothesis; both are open item GR-18.
