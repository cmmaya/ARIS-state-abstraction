"""C-20 (Fig. 2 part): enumerate the Fig. 2 abstract state graphs at queue cap K and count states.

Model (C-01 c01:def:config, c01:def:dyn, c01:def:step; D-016; C-01 c01:cor:count for the truncation):
  * two oncologists o1 = phi1, o2 = phi2; patient types 1 = P1, 2 = P2;
  * an oncologist is idle or busy with a patient of type k; a waiting patient has a type;
  * K-truncation (R7, D-010, c01:cor:count): an arrival of type k that finds W_k >= K waiting is lost;
  * decision state (Mom): some waiting patient AND some idle oncologist;
  * no postpone action (D-016): at a decision state the only moves are assignments (k, o) with
    n_k >= 1, o idle (one per epoch, sequential; the next state may again be a decision state);
  * at a non-decision state the moves are the events: an arrival of either type, or the departure of a
    busy oncologist's patient.  Every event has positive probability in the exponential model of C-01
    (D-011); the uniform-duration model of simpn reaches the same phi-graph (checked empirically by
    experiments/phi_fig2.py, not claimed here).
  * start: the empty system.  simpn's first patient arrives at t = 0 (C-32), i.e. it starts at
    "one waiting patient of a random type, both idle"; that state and the empty state reach each other,
    so the reachable sets coincide (asserted below).

Abstractions counted (all at K, default 5):
  (a) phi    = (n1, n2, b1, b2), b_o in {idle, 1, 2}        [C-01 psi_4]; reproduces 324 / 291 / 142
  (b) s~     = (n1, n2, I), I = SET of idle oncologists      [paper, BPMN OPT.pdf Sect. 4.2 p. 13]
  (c) simpn0 = (n1, n2, |I|), the NUMBER of idle oncologists [simpn `_abstract_state_simple`, level 0]
      (b), (c): Cartesian counts, and reachable / decision counts as the image of phi's reachable /
      decision sets (Mom is a function of s~ and of simpn0, so the images are their decision sets).
  (d) Level 0: uncountable (ages, elapsed service times and the elapsed interarrival time are continuous;
      c01:def:config).  Counted: its timeless skeleton = (queue as an ordered list of types, b1, b2),
      i.e. labels, attributes, ages, elapsed times and the arrival counter deleted, arrival order kept.
      Under C-01's per-type truncation (W_k <= K) and, for reference, under a total-length cap
      (L <= K, a different truncation).
  (e) R5 time bins of width Delta (rigorous route): Cartesian FORMULA count
      (K+1)^2 * (1 + ceil(4/D) + ceil(5/D)) * (1 + ceil(6/D) + ceil(7/D)); elapsed service time of a
      U(a, b) examination lies in [0, b); the exp(10) interarrival elapsed time is dropped (R3).
  (f) R3b Erlang (k = 27, 48, 75, 108): Cartesian formula, checked against c04_r3b_phase_type.json.

Numbers that already have a JSON (phi: c01_level1_exactness.json; Erlang: c04_r3b_phase_type.json) are
re-derived, asserted equal, and written under "_reproduced" (no second macro, README P4).

Usage:
    python scripts/count_states_fig2.py [--K 5] [--delta 0.5] [--out experiments/results/rq1_state_counts_fig2.json]
"""
import argparse
import datetime
import itertools
import json
import math
import os
import subprocess
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDLE = 0
TYPES = (1, 2)
ONCS = (0, 1)                       # o1 = phi1, o2 = phi2
# Examination supports (C-14): (oncologist, type) -> U(a, b)
SUPPORT = {(0, 1): (2, 4), (0, 2): (3, 5), (1, 1): (4, 6), (1, 2): (5, 7)}
ERLANG = {(0, 1): 27, (0, 2): 48, (1, 1): 75, (1, 2): 108}


# ---------------------------------------------------------------- generic search
def bfs(starts, succ):
    seen = set(starts)
    todo = deque(starts)
    while todo:
        s = todo.popleft()
        for t in succ(s):
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return seen


# ---------------------------------------------------------------- (a) phi graph
def phi_mom(s):
    n1, n2, b1, b2 = s
    return (n1 + n2 >= 1) and (b1 == IDLE or b2 == IDLE)


def phi_succ(K, postpone=False):
    def succ(s):
        n = [s[0], s[1]]
        b = [s[2], s[3]]
        out = []
        if phi_mom(s):
            for k in TYPES:
                for o in ONCS:
                    if n[k - 1] >= 1 and b[o] == IDLE:
                        n2, b2 = n[:], b[:]
                        n2[k - 1] -= 1
                        b2[o] = k
                        out.append((n2[0], n2[1], b2[0], b2[1]))
            if not postpone:
                return out
        for k in TYPES:                                   # arrival (lost if W_k >= K)
            n2 = n[:]
            if n2[k - 1] < K:
                n2[k - 1] += 1
            out.append((n2[0], n2[1], b[0], b[1]))
        for o in ONCS:                                    # departure
            if b[o] != IDLE:
                b2 = b[:]
                b2[o] = IDLE
                out.append((n[0], n[1], b2[0], b2[1]))
        return out
    return succ


def phi_cartesian(K):
    return [(n1, n2, b1, b2) for n1 in range(K + 1) for n2 in range(K + 1)
            for b1 in (IDLE, 1, 2) for b2 in (IDLE, 1, 2)]


EMPTY_PHI = (0, 0, IDLE, IDLE)
SIMPN_START_PHI = [(1, 0, IDLE, IDLE), (0, 1, IDLE, IDLE)]    # first patient at t = 0 (C-32)


def reachable_phi(K, postpone=False, starts=None):
    return bfs(starts or [EMPTY_PHI], phi_succ(K, postpone))


# ---------------------------------------------------------------- (b), (c) images of phi
def s_tilde(s):
    """Paper's s~ = (n_P1, n_P2, I), I = set of idle oncologists (as a sorted tuple of indices)."""
    return (s[0], s[1], tuple(o for o in ONCS if s[2 + o] == IDLE))


def simpn_level0(s):
    """simpn level 0 = (type counts, number of idle oncologists)."""
    return (s[0], s[1], sum(1 for o in ONCS if s[2 + o] == IDLE))


def image_mom(z):
    idle = z[2] if isinstance(z[2], int) else len(z[2])
    return z[0] + z[1] >= 1 and idle >= 1


# ---------------------------------------------------------------- (d) Level-0 timeless skeleton
def skel_mom(s):
    q, b1, b2 = s
    return len(q) >= 1 and (b1 == IDLE or b2 == IDLE)


def skel_succ(K, cap):
    """cap = 'per_type' (C-01: W_k <= K) or 'total' (L <= K)."""
    def admits(q, k):
        if cap == "per_type":
            return q.count(k) < K
        return len(q) < K

    def succ(s):
        q, b1, b2 = s
        b = [b1, b2]
        out = []
        if skel_mom(s):                                   # no postpone: assign any waiting patient
            for i, k in enumerate(q):
                for o in ONCS:
                    if b[o] == IDLE:
                        bb = b[:]
                        bb[o] = k
                        out.append((q[:i] + q[i + 1:], bb[0], bb[1]))
            return out
        for k in TYPES:
            out.append(((q + (k,)) if admits(q, k) else q, b1, b2))
        for o in ONCS:
            if b[o] != IDLE:
                bb = b[:]
                bb[o] = IDLE
                out.append((q, bb[0], bb[1]))
        return out
    return succ


def skel_cartesian(K, cap):
    out = []
    maxlen = 2 * K if cap == "per_type" else K
    for L in range(maxlen + 1):
        for q in itertools.product(TYPES, repeat=L):
            if cap == "per_type" and (q.count(1) > K or q.count(2) > K):
                continue
            for b1 in (IDLE, 1, 2):
                for b2 in (IDLE, 1, 2):
                    out.append((q, b1, b2))
    return out


def skel_to_phi(s):
    q, b1, b2 = s
    return (q.count(1), q.count(2), b1, b2)


# ---------------------------------------------------------------- (e), (f) formula counts
def r5_bins(K, delta):
    per_onc = []
    for o in ONCS:
        per_onc.append(1 + sum(math.ceil(SUPPORT[(o, k)][1] / delta - 1e-12) for k in TYPES))
    return (K + 1) ** 2, per_onc, (K + 1) ** 2 * per_onc[0] * per_onc[1]


def erlang_counts(K):
    per_onc = [1 + sum(ERLANG[(o, k)] for k in TYPES) for o in ONCS]
    states = (K + 1) ** 2 * per_onc[0] * per_onc[1]
    dec = ((K + 1) ** 2 - 1) * (per_onc[0] * per_onc[1] - (per_onc[0] - 1) * (per_onc[1] - 1))
    return per_onc, states, dec


# ---------------------------------------------------------------- driver
def counts(states, mom):
    return {"states": len(states), "decision_states": sum(1 for s in states if mom(s))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--K", type=int, default=5)
    ap.add_argument("--delta", type=float, default=0.5)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    K = args.K
    if K < 1 or not (math.isfinite(args.delta) and args.delta > 0):
        ap.error("need K >= 1 (the simpn start has one waiting patient) and a finite delta > 0")

    # (a) phi
    cart = phi_cartesian(K)
    reach = reachable_phi(K)
    reach_post = reachable_phi(K, postpone=True)
    assert reach <= set(cart) and reach_post <= set(cart)
    for st in SIMPN_START_PHI:                         # simpn start <-> empty system
        assert EMPTY_PHI in reachable_phi(K, starts=[st]) and st in reach
        assert reachable_phi(K, starts=[st]) == reach
    dec = {s for s in reach if phi_mom(s)}
    phi = {"cartesian": counts(cart, phi_mom), "reachable": counts(reach, phi_mom),
           "reachable_with_postpone": counts(reach_post, phi_mom)}
    # closed form of c01's remark: without postpone, both idle => at most one waiting
    unreach = set(cart) - reach
    assert unreach == {s for s in cart if s[2] == IDLE and s[3] == IDLE and s[0] + s[1] >= 2}

    # (b), (c) images
    st_img, st_dec = {s_tilde(s) for s in reach}, {s_tilde(s) for s in dec}
    s0_img, s0_dec = {simpn_level0(s) for s in reach}, {simpn_level0(s) for s in dec}
    assert st_dec == {z for z in st_img if image_mom(z)} and s0_dec == {z for z in s0_img if image_mom(z)}
    st_cart = {s_tilde(s) for s in cart}
    s0_cart = {simpn_level0(s) for s in cart}
    assert len(st_cart) == (K + 1) ** 2 * 4 and len(s0_cart) == (K + 1) ** 2 * 3

    # (d) skeleton
    skel = {}
    for cap in ("per_type", "total"):
        sc = skel_cartesian(K, cap)
        empty = ((), IDLE, IDLE)
        sr = bfs([empty], skel_succ(K, cap))
        for k in TYPES:
            st = ((k,), IDLE, IDLE)
            assert bfs([st], skel_succ(K, cap)) == sr
        assert sr <= set(sc)
        skel[cap] = {"cartesian": counts(sc, skel_mom), "reachable": counts(sr, skel_mom)}
        if cap == "per_type":                          # phi is the image of the skeleton
            assert {skel_to_phi(s) for s in sr} == reach
            assert {skel_to_phi(s) for s in sc} == set(cart)
            n_queues = len({s[0] for s in sc})
        else:
            n_queues_total = len({s[0] for s in sc})
            phi_total = {skel_to_phi(s) for s in sc}

    # (e), (f)
    q_vectors, r5_per_onc, r5_states = r5_bins(K, args.delta)
    er_per_onc, er_states, er_dec = erlang_counts(K)

    # cross-check against the proof JSONs (README P4: cite, do not duplicate)
    with open(os.path.join(ROOT, "experiments/results/proofs/c01_level1_exactness.json"), encoding="utf-8") as f:
        c01 = json.load(f)
    with open(os.path.join(ROOT, "experiments/results/proofs/c04_r3b_phase_type.json"), encoding="utf-8") as f:
        c04 = json.load(f)
    if K == c01["K"]:
        assert phi["cartesian"] == c01["cartesian"], (phi["cartesian"], c01["cartesian"])
        assert phi["reachable"] == c01["reachable"]["without_postpone"]
        assert phi["reachable_with_postpone"] == c01["reachable"]["with_postpone"]
    if K == c04["K"]:
        assert er_states == c04["cartesian"]["states"] and er_dec == c04["cartesian"]["decision_states"]

    try:
        commit = subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"

    res = {
        "_meta": {
            "commit": commit + " (working tree uncommitted)",
            "date": datetime.date.today().isoformat(),
            "checklist": "C-20 (Fig. 2 part), C-23, C-36",
            "hypothesis": "H-001",
            "env": "BPMN+OPT Fig. 2 (simpn bpmnopt @8776bf0 fig2_problem.json)",
            "script": "scripts/count_states_fig2.py",
            "K": K,
            "conventions": ("K-truncated model of c01:cor:count (an arrival of type k finding W_k >= K waiting "
                            "is lost); no postpone action (D-016); decision state = some waiting patient and "
                            "some idle oncologist; reachable = positive-probability reachability from the empty "
                            "system under some admissible action sequence (exhaustive search of the finite "
                            "abstract graph); simpn's start (first patient at t = 0, C-32) reaches the same set. "
                            "s~ and simpn level 0: reachable / decision counts are images of phi's sets."),
            "level0": ("Level 0 (ground configurations, c01:def:config) is uncountable: ages, elapsed service "
                       "times and the elapsed interarrival time are continuous. 'level0_skeleton' counts its "
                       "timeless skeleton (queue as an ordered list of types, each oncologist's status). "
                       "'per_type_cap' uses C-01's truncation (W_k <= K): sum_{a,b<=K} C(a+b,a) = C(2K+2,K+1)-1 "
                       "ordered queues. 'total_cap' (L <= K, 2^(K+1)-1 ordered queues) is a different truncation "
                       "under which phi itself would have only " + str(len(phi_total)) + " states, so it is "
                       "not comparable with 324."),
            "r5_bins": ("Formula count, not an enumeration: (K+1)^2 * (1 + ceil(4/D) + ceil(5/D)) * "
                        "(1 + ceil(6/D) + ceil(7/D)); each busy oncologist carries (type, bin of elapsed service "
                        "time in [0, b) for U(a, b)); the exp(10) interarrival elapsed time is dropped by R3. "
                        "Cartesian only."),
            "objective": "none (state counts)",
        },
        "_reproduced": {
            "_note": ("Re-derived and asserted equal to the proof JSONs; cite those, not this file (README P4)."),
            "phi": {"source": "experiments/results/proofs/c01_level1_exactness.json", **phi},
            "erlang_r3b": {"source": "experiments/results/proofs/c04_r3b_phase_type.json",
                           "per_oncologist_statuses": er_per_onc,
                           "cartesian": {"states": er_states, "decision_states": er_dec}},
        },
        "paper_s_tilde": {
            "cartesian": {"states": len(st_cart), "decision_states": sum(1 for z in st_cart if image_mom(z))},
            "reachable": {"states": len(st_img), "decision_states": len(st_dec)},
        },
        "simpn_level0": {
            "cartesian": {"states": len(s0_cart), "decision_states": sum(1 for z in s0_cart if image_mom(z))},
            "reachable": {"states": len(s0_img), "decision_states": len(s0_dec)},
        },
        "level0_skeleton": {
            "per_type_cap": {"ordered_queues": n_queues, **skel["per_type"]},
            "total_cap": {"ordered_queues": n_queues_total, **skel["total"]},
        },
        "r5_bins": {
            "delta": args.delta,
            "queue_vectors": q_vectors,
            "statuses_o1": r5_per_onc[0],
            "statuses_o2": r5_per_onc[1],
            "formula_states": r5_states,
        },
    }
    text = json.dumps(res, indent=2)
    print(text)
    if args.out:
        with open(os.path.join(ROOT, args.out) if not os.path.isabs(args.out) else args.out, "w",
                  encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
