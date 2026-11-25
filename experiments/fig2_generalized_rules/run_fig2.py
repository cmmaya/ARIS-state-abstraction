"""Run the generalized reading procedure on Fig. 2 and report it (PLAN.md Steps 1-5).

Usage:
    python experiments/fig2_generalized_rules/run_fig2.py --simpn <simpn bpmnopt checkout @8776bf0>
        [--K 5] [--no-write]

Prints the read table, the entry-selection table, the per-attribute operations, the walkthrough state after
each step, the state counts per step and the (E) vs (U) summary; writes experiments/results/g_rules_fig2.json.
State counts reuse scripts/count_states_fig2.py (no second enumerator) and must equal
experiments/results/rq1_state_counts_fig2.json; the script stops with an error if any differs.
"""
import argparse
import datetime
import json
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, ROOT)

import count_states_fig2 as csf                     # noqa: E402
from experiments.simpn_wrapper import load_simpn    # noqa: E402
from model_fig2 import load_spec, build_model, PATIENT, ONC, SRC   # noqa: E402
from readers import show_partition, n_groups, ALL   # noqa: E402
from abstraction import derive, apply_steps, to_phi, phi_direct, group_counts, STEP_NAMES   # noqa: E402

SIMPN_COMMIT = "8776bf0"
RQ1 = os.path.join(ROOT, "experiments", "results", "rq1_state_counts_fig2.json")
OUT = os.path.join(ROOT, "experiments", "results", "g_rules_fig2.json")
CASE_NAMES = {"1": "absent", "2": "constants", "3": "table", "4": "opaque", "5": "time",
              "naming": "naming", "through": "through"}


# ---------------------------------------------------------------- derivation
def run_variant(spec, variant, ptime_override=None):
    specs, readers, extra = build_model(spec, variant, ptime_override)
    plans, propagated = derive(specs, readers, extra["Obj_written"])
    return specs, readers, extra, plans, propagated


def onc_order(extra):
    return tuple(i for i, _ in extra["annotations"]["oncologists"])


# ---------------------------------------------------------------- ground states
def walkthrough_state(extra, t=10.0):
    """The formulation's running state (Sect. 'Running example').  o2's loc_since is not given there: t - 2.0."""
    o1, o2 = onc_order(extra)
    P = {
        7: {"id": 7, "type": "P1", "loc.place": "waiting", "loc.ptr": None, "start": t - 3.2, "complete": None,
            "loc_since": t - 3.2, "xi": "x0"},
        9: {"id": 9, "type": "P2", "loc.place": "waiting", "loc.ptr": None, "start": t - 0.4, "complete": None,
            "loc_since": t - 0.4, "xi": "x1"},
        6: {"id": 6, "type": "P2", "loc.place": "exec", "loc.ptr": o1, "start": t - 5.1, "complete": None,
            "loc_since": t - 1.3, "xi": "x1"},
    }
    names = dict(extra["annotations"]["oncologists"])
    O = {o1: {"id": o1, "name": names[o1], "loc.place": "exec", "loc.ptr": 6, "loc_since": t - 1.3},
         o2: {"id": o2, "name": names[o2], "loc.place": "idle", "loc.ptr": None, "loc_since": t - 2.0}}
    A = {"A": {"id": "A", "last": t - 0.4, "count": 9}}
    return {"t": t, PATIENT: P, ONC: O, SRC: A}, [(7, o2), (9, o2)]


def ground_from_skeleton(s, extra, rng, t=50.0):
    """A ground state whose timeless skeleton (count_states_fig2 (d)) is s, with random times and xi."""
    q, b1, b2 = s
    oncs = onc_order(extra)
    names = dict(extra["annotations"]["oncologists"])
    tname = {1: "P1", 2: "P2"}
    P, O = {}, {}
    pid = 0
    starts = sorted((rng.uniform(0, t) for _ in q), reverse=True)        # queue order = arrival order
    for k, st in zip(q, starts[::-1]):
        pid += 1
        P[pid] = {"id": pid, "type": tname[k], "loc.place": "waiting", "loc.ptr": None, "start": st,
                  "complete": None, "loc_since": st, "xi": rng.choice(("x0", "x1"))}
    for o, b in zip(oncs, (b1, b2)):
        if b == csf.IDLE:
            O[o] = {"id": o, "name": names[o], "loc.place": "idle", "loc.ptr": None, "loc_since": rng.uniform(0, t)}
        else:
            pid += 1
            st = rng.uniform(0, t)
            ls = rng.uniform(st, t)
            P[pid] = {"id": pid, "type": tname[b], "loc.place": "exec", "loc.ptr": o, "start": st, "complete": None,
                      "loc_since": ls, "xi": rng.choice(("x0", "x1"))}
            O[o] = {"id": o, "name": names[o], "loc.place": "exec", "loc.ptr": pid, "loc_since": ls}
    A = {"A": {"id": "A", "last": rng.uniform(0, t), "count": pid + rng.randint(0, 20)}}
    acts = []
    if csf.skel_mom(s):
        acts = [(c, o) for c, v in P.items() if v["loc.place"] == "waiting" for o in oncs
                if O[o]["loc.place"] == "idle"]
    return {"t": t, PATIENT: P, ONC: O, SRC: A}, acts


def phi_to_csf(phi):
    m = {"idle": csf.IDLE, "P1": 1, "P2": 2}
    return (phi[0], phi[1], m[phi[2]], m[phi[3]])


# ---------------------------------------------------------------- printing
def fmt_time(x, t):
    if isinstance(x, float):
        d = round(t - x, 4)
        return "t" if d == 0 else "t-%g" % d
    return x


def fmt_state(fz, t):
    def f(v):
        if isinstance(v, tuple) and v and all(isinstance(e, tuple) and len(e) == 2 and isinstance(e[0], str)
                                               for e in v):
            return "(" + ", ".join("%s=%s" % (k, f(x)) for k, x in v) + ")"
        return str(fmt_time(v, t))
    parts = []
    for ot in (PATIENT, ONC, SRC):
        items = fz[ot]
        if not items:
            parts.append("%s: {}" % ot)
            continue
        if isinstance(items[0][1], int):                      # multiset
            parts.append("%s: {%s}" % (ot, ", ".join(("%d x " % m if m > 1 else "") + f(a) for a, m in items)))
        else:
            parts.append("%s: %s" % (ot, "; ".join("%s:%s" % (k, f(v)) for k, v in items)))
    return "\n      ".join(parts)


def print_report(variant, specs, readers, extra, plans, propagated, wt_steps, t):
    print("=" * 100)
    print("VARIANT %s  (%s examination laws)" % (variant, {"E": "exponential, same means", "U": "simpn uniform"}[variant]))
    print("=" * 100)
    print("\n1. Read table: reader x attribute -> case [groups of f_{rho,a}]   (blank = case 1 absent)")
    rnames = list(readers)
    print("   readers absent on Fig. 2: %s" % ", ".join(extra["absent_readers"]))
    for key, p in plans.items():
        cells = []
        for rr in p.reads:
            tags = [CASE_NAMES[c] for c in rr.cases if c != "1"]
            if rr.naming:
                tags.append("naming")
            if rr.through:
                tags.append("through " + ",".join("%s.%s" % x for x in rr.through))
            if rr.edges:
                tags.append("write->" + ",".join(sorted({"%s.%s" % (d, a) for d, a, _ in rr.edges})))
            if tags:
                g = "" if rr.partition == ALL else " [%s]" % show_partition(rr.partition, p.spec)
                cells.append("%s: %s%s" % (rr.reader, "+".join(tags), g))
        print("   %-21s %s" % ("%s.%s" % key, "; ".join(cells) if cells else "(no reader)"))
    print("   indirect reads propagated by the beh fixpoint: %s" % (propagated or "none"))

    print("\n2. Entry-selection table (case 3): ptime_Examination[oncologist id, patient type]")
    cells = extra["ptime_cells"]
    oncs = sorted({o for o, _ in cells})
    types = sorted({k for _, k in cells})
    print("   %-8s" % "" + "".join("%-34s" % k for k in types))
    for o in oncs:
        print("   %-8s" % o + "".join("%-34s" % dict(cells[(o, k)].spec) for k in types))
    pt, po = plans[(PATIENT, "type")], plans[(ONC, "id")]
    print("   -> type: %s ; oncologist id: %s" % (show_partition(pt.f, pt.spec), show_partition(po.f, po.spec)))
    gc = group_counts(plans, specs, readers)
    for ot, g in gc.items():
        print("   attribute set %s over %s: grid %d groups, attribute-set %d groups%s" % (
            ot, g["attributes"], g["grid_groups"], g["set_groups"],
            " (merges more)" if g["set_groups"] < g["grid_groups"] else " (no extra merge)"))

    print("\n3. Per attribute: kind | f_a | operation | rule | step | why")
    for key, p in plans.items():
        print("   %-21s %-5s %-34s %-18s %-3s %s  %s%s" % (
            "%s.%s" % key, p.spec.kind, show_partition(p.f, p.spec)[:34], p.op, p.rule,
            p.step or "-", p.note, ("; time condition " + p.time_condition) if p.time_condition else ""))

    print("\n4. Walkthrough state after each step")
    for step, fz, acts in wt_steps:
        print("   after %s%s:" % (step, "" if step == 0 else " (" + STEP_NAMES[step] + ")"))
        print("      " + fmt_state(fz, t))
        print("      actions: %s" % ", ".join("%s -> %s" % (_fmt_act(c, t), o) for c, o in acts))


def _fmt_act(c, t):
    if isinstance(c, tuple):
        return "(" + ", ".join("%s=%s" % (k, fmt_time(x, t)) for k, x in c) + ")"
    return "c%s" % c


# ---------------------------------------------------------------- counts
def counts_block(K, plans_E, extra, rng):
    """Per-step timeless counts with count_states_fig2's enumerator, checked against rq1."""
    cart = csf.phi_cartesian(K)
    reach = csf.reachable_phi(K)
    sc = csf.skel_cartesian(K, "per_type")
    sr = csf.bfs([((), csf.IDLE, csf.IDLE)], csf.skel_succ(K, "per_type"))
    skel = {"cartesian": csf.counts(sc, csf.skel_mom), "reachable": csf.counts(sr, csf.skel_mom)}
    phi = {"cartesian": csf.counts(cart, csf.phi_mom), "reachable": csf.counts(reach, csf.phi_mom)}
    st_cart = {csf.s_tilde(s) for s in cart}
    st_reach = {csf.s_tilde(s) for s in reach}
    st = {"cartesian": {"states": len(st_cart), "decision_states": sum(1 for z in st_cart if csf.image_mom(z))},
          "reachable": {"states": len(st_reach),
                        "decision_states": len({csf.s_tilde(s) for s in reach if csf.phi_mom(s)})}}

    # the DERIVED map applied to one ground state per skeleton state: its image must be phi's sets
    order = onc_order(extra)
    img = {}
    finals = {}
    for name, coll in (("cartesian", sc), ("reachable", sr)):
        phis, fins = set(), set()
        for s in coll:
            y, acts = ground_from_skeleton(s, extra, rng)
            steps = apply_steps(plans_E, y, acts)
            final = steps[-1][1]
            ph = phi_to_csf(to_phi(final, order))
            assert ph == phi_to_csf(phi_direct(y, order)) == csf.skel_to_phi(s), (s, ph)
            phis.add(ph)
            fins.add(repr(final))
        img[name] = phis
        finals[name] = len(fins)
    assert img["cartesian"] == set(cart) and img["reachable"] == reach
    assert finals["cartesian"] == len(cart) and finals["reachable"] == len(reach)   # renaming is a bijection

    with open(RQ1, encoding="utf-8") as f:
        rq1 = json.load(f)
    checks = {
        "skeleton": (skel, {k: rq1["level0_skeleton"]["per_type_cap"][k] for k in ("cartesian", "reachable")}),
        "phi": (phi, {k: rq1["_reproduced"]["phi"][k] for k in ("cartesian", "reachable")}),
        "paper_s_tilde": (st, rq1["paper_s_tilde"]),
    }
    diffs = [(k, a, b) for k, (a, b) in checks.items() if a != b]
    if K == rq1["_meta"]["K"] and diffs:
        sys.exit("STOP: counts differ from rq1_state_counts_fig2.json: %s" % diffs)

    # new numbers: start WITH xi (|Dom xi| = 2 per patient), still without clocks
    def with_xi(coll):
        tot = dec = 0
        for s in coll:
            n_pat = len(s[0]) + sum(1 for b in s[1:] if b != csf.IDLE)
            m = 2 ** n_pat
            tot += m
            dec += m if csf.skel_mom(s) else 0
        return {"states": tot, "decision_states": dec}

    # (U): phi's states by number of busy oncologists (= number of continuous clocks kept)
    def by_busy(coll):
        out = {}
        for s in coll:
            nb = sum(1 for b in s[2:] if b != csf.IDLE)
            out["busy_%d" % nb] = out.get("busy_%d" % nb, 0) + 1
        return dict(sorted(out.items()))

    return {"skeleton": skel, "phi": phi, "s_tilde": st,
            "start_with_xi": {"cartesian": with_xi(sc), "reachable": with_xi(sr)},
            "u_by_busy": {"cartesian": by_busy(cart), "reachable": by_busy(reach)},
            "checked_equal_rq1": not diffs}


# ---------------------------------------------------------------- main
def summary(plans):
    cases = {}
    for p in plans.values():
        for rr in p.reads:
            for c in rr.cases:
                cases[CASE_NAMES[c]] = cases.get(CASE_NAMES[c], 0) + 1
    ops = {}
    for p in plans.values():
        ops[p.op.replace(" ", "_")] = ops.get(p.op.replace(" ", "_"), 0) + 1
    kept_clocks = sorted("%s.%s" % k for k, p in plans.items() if p.spec.kind == "Time" and p.op == "keep")
    return cases, ops, kept_clocks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--simpn", required=True, help="path of a simpn checkout (branch bpmnopt, commit 8776bf0)")
    ap.add_argument("--K", type=int, default=5)
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()

    sim = load_simpn(args.simpn)
    try:
        head = subprocess.check_output(["git", "-C", sim.root, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        head = "unknown"
    if not SIMPN_COMMIT.startswith(head[:7]) and not head.startswith(SIMPN_COMMIT):
        sys.exit("simpn checkout is at %s, expected %s" % (head, SIMPN_COMMIT))
    spec = load_spec(sim.fig2_json)

    results = {}
    for variant in ("E", "U"):
        specs, readers, extra, plans, propagated = run_variant(spec, variant)
        y, acts = walkthrough_state(extra)
        steps = apply_steps(plans, y, acts)
        print_report(variant, specs, readers, extra, plans, propagated, steps, y["t"])
        results[variant] = (specs, readers, extra, plans, propagated, steps)

    specs, readers, extra, plans_E, propagated_E, steps_E = results["E"]
    order = onc_order(extra)
    final_phi = to_phi(steps_E[-1][1], order)
    assert final_phi == (1, 1, "P2", "idle"), final_phi         # the walkthrough's last row
    rng = random.Random(0)
    cnt = counts_block(args.K, plans_E, extra, rng)

    print("\n5. State counts at K = %d (timeless part; reachable = from the empty system, no postpone, D-016)" % args.K)
    rows = [("start / after 1 (ordered queue, statuses; no clocks, no xi)", cnt["skeleton"]),
            ("start with xi, no clocks (new)", cnt["start_with_xi"]),
            ("after 2, 3, 4: phi = (n1, n2, b_o1, b_o2)", cnt["phi"]),
            ("paper's s~ (not exact)", cnt["s_tilde"])]
    for name, c in rows:
        print("   %-62s all %6d / %6d   reachable %6d / %6d" % (
            name, c["cartesian"]["states"], c["cartesian"]["decision_states"],
            c["reachable"]["states"], c["reachable"]["decision_states"]))
    print("   counts equal rq1_state_counts_fig2.json: %s" % cnt["checked_equal_rq1"])
    print("   derived map on one ground state per skeleton state: image = phi's sets, bijective renaming: True")

    print("\n6. Variant summary")
    for variant in ("E", "U"):
        cases, ops, kept = summary(results[variant][3])
        print("   (%s) operations %s; continuous clocks kept: %s" % (variant, ops, kept or "none"))
    print("   (U) result: phi + loc_since of each busy oncologist (phi states by #busy: %s, reachable %s)"
          % (cnt["u_by_busy"]["cartesian"], cnt["u_by_busy"]["reachable"]))

    if args.no_write:
        return
    try:
        commit = subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    gcE = group_counts(plans_E, specs, readers)
    per_variant = {}
    read_tables = {}
    for variant in ("E", "U"):
        _, _, _, plans, propagated, _ = results[variant]
        cases, ops, kept = summary(plans)
        per_variant["variant" + variant] = {
            "attributes": len(plans),
            "readers": len(readers),
            "dropped": ops.get("drop", 0),
            "quotiented": ops.get("quotient", 0),
            "pointer_replaced": ops.get("replace_by_target", 0),
            "kept": ops.get("keep", 0) + ops.get("coarsen", 0),
            "kept_identity": ops.get("keep_identity", 0),
            "clocks_kept": len(kept),
            "indirect_reads_propagated": len(propagated),
        }
        read_tables[variant] = {
            "%s.%s" % k: {"kind": p.spec.kind, "groups": show_partition(p.f, p.spec), "op": p.op,
                          "rule": p.rule, "step": p.step, "note": p.note,
                          "reads": {rr.reader: [CASE_NAMES[c] for c in rr.cases if c != "1"]
                                    + (["naming"] if rr.naming else [])
                                    + ["through %s.%s" % x for x in rr.through]
                                    for rr in p.reads if rr.cases != ("1",) or rr.naming or rr.through}}
            for k, p in plans.items()}
    res = {
        "_meta": {
            "commit": commit + " (working tree uncommitted)",
            "date": datetime.date.today().isoformat(),
            "env": "BPMN+OPT Fig. 2 (simpn bpmnopt @%s er_paper/models/fig2_problem.json)" % SIMPN_COMMIT,
            "simpn_commit": SIMPN_COMMIT,
            "script": "experiments/fig2_generalized_rules/run_fig2.py",
            "plan": "experiments/fig2_generalized_rules/PLAN.md",
            "K": args.K,
            "variants": "E = exponential examination laws with simpn's means (a+b)/2; U = simpn's uniform laws",
            "objective": "none (state counts)",
            "seeds": "none (no simulation); ground states for the image check drawn with random.Random(0)",
            "notes": ("The procedure, given the annotations, derives phi = (n1, n2, b_o1, b_o2) under (E). "
                      "This shows derivability, not exactness: exactness comes from C-01, C-03, C-05, "
                      "G1-01..G1-07; soundness of the reading procedure itself is not proved."),
        },
        "_format": {"reduction_start_to_phi": ".1f"},
        "_reproduced": {
            "_note": "Re-derived with scripts/count_states_fig2.py and asserted equal to "
                     "experiments/results/rq1_state_counts_fig2.json; cite that file (README P4).",
            "start_without_clocks": cnt["skeleton"],
            "phi": cnt["phi"],
            "paper_s_tilde": cnt["s_tilde"],
        },
        "_read_table": read_tables,
        "_walkthrough_final_phi": list(final_phi),
        **per_variant,
        "attribute_sets": {ot.replace("_", ""): {"grid_groups": g["grid_groups"], "set_groups": g["set_groups"]}
                           for ot, g in gcE.items()},
        "start_with_xi": cnt["start_with_xi"],
        "variantU_phi_by_busy": cnt["u_by_busy"],
        "reduction_start_to_phi": round(cnt["skeleton"]["cartesian"]["states"]
                                        / cnt["phi"]["cartesian"]["states"], 1),
    }
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(json.dumps(res, indent=2) + "\n")
    print("\nwrote %s" % os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
