"""Combine the reads over readers, choose the operation per attribute, and apply the steps (PLAN Step 3).

Formulation (docs/outputs/generalized_rules_formulation.tex): f_a = V_rho f_{rho,a} (Def. 3), indirect reads
as a fixpoint through beh (remark after Def. 3), Coarsen (Def. 5) with the time condition, Quotient (Def. 6).

Operation per attribute (PLAN Step 3):
    Val / Time, f_a = one group            -> drop          (R1 unread / R3 memoryless clock / R4 accrual Obj)
    Val / Time, several groups             -> coarsen to f_a (keep, if every value is its own group)
    Id, f_a separates objects (case 3)     -> keep identity  (objects not pooled)
    Id, f_a one group (naming at most)     -> quotient       (R2; objects -> multiset of kept attribute sets)
    Ptr, read through the target           -> replace by the target's kept values (R2, Def. 6 case 2)
    Ptr, not read                          -> drop with the quotient (R2, Def. 6 case 1)
    attribute read only to write an attribute that is dropped or quotiented -> drop (fixpoint)

Ground observable states (Def. 1) used by `apply_steps`:
    {"t": t, "Patient": {pid: {attr: value}}, "Oncologist": {oid: {...}}, "A_arrival": {"A": {...}}}
with loc.ptr holding the target's identifier (or None).
"""
from collections import Counter
from dataclasses import dataclass, field

from readers import ALL, KEEP, classify, combine, n_groups, show_partition, attribute_set_groups

PATIENT, ONC, SRC = "Patient", "Oncologist", "A_arrival"


@dataclass
class AttrPlan:
    spec: object
    reads: list                       # ReadResult per reader
    f: object = ALL                   # f_a after the fixpoint
    through: tuple = ()
    naming: bool = False
    edges: list = field(default_factory=list)   # (src reader, dst_type, dst_attr, partition)
    op: str = ""
    rule: str = ""
    step: int = 0
    note: str = ""
    time_condition: str = ""


def derive(specs, readers, obj_written=None):
    """Return {(otype, attr): AttrPlan} and the list of indirect-read propagations that happened."""
    plans = {}
    for s in specs:
        reads = [classify(rn, e, s) for rn, e in readers.items()]
        p = AttrPlan(spec=s, reads=reads)
        for rr in reads:
            p.f = combine(p.f, rr.partition, s)
            p.through += rr.through
            p.naming |= rr.naming
            p.edges += [(rr.reader,) + e for e in rr.edges]
        plans[(s.otype, s.name)] = p

    def removed(key):
        """dst is dropped or quotiented, so a write into it needs nothing of its sources."""
        q = plans[key]
        if q.spec.kind == "Id":
            return q.f == ALL                       # quotiented
        if q.spec.kind == "Ptr":
            return not q.through
        return q.f == ALL

    # least fixpoint: a source is refined by an edge only while the edge's destination is kept
    propagated = []
    changed = True
    while changed:
        changed = False
        for key, p in plans.items():
            for reader, dt, da, part in p.edges:
                dst = (dt, da)
                if dst == key or removed(dst):
                    continue
                new = combine(p.f, part, p.spec)
                if new != p.f:
                    p.f = new
                    propagated.append((key, dst, reader))
                    changed = True

    written_reads = {}
    if obj_written is not None:
        for s in specs:
            rr = classify("Obj_written", obj_written, s)
            written_reads[(s.otype, s.name)] = rr

    for key, p in plans.items():
        s = p.spec
        five = [rr for rr in p.reads if "5" in rr.cases]
        if s.kind == "Id":
            if p.f == ALL:
                p.op, p.rule, p.step = "quotient", "R2", 2
                merged = [rr.reader for rr in p.reads if rr.cases != ("1",)]
                p.note = ("read by %s, but all objects are equivalent: pooled" % ", ".join(merged) if merged
                          else "read only by naming (relabel actions by g_y)" if p.naming else "not read")
            else:
                p.op, p.rule, p.step = "keep identity", "-", 0
                p.note = "objects told apart by " + ", ".join(rr.reader for rr in p.reads if rr.partition != ALL)
        elif s.kind == "Ptr":
            if p.through:
                p.op, p.rule, p.step = "replace by target", "R2", 2
                p.note = "read through %s" % ", ".join("%s.%s" % t for t in sorted(set(p.through)))
            else:
                p.op, p.rule, p.step = "drop", "R2", 2
                p.note = "pointer not read"
        elif p.f == ALL:
            p.op = "drop"
            if p.edges and not any(rr.cases != ("1",) for rr in p.reads):
                p.rule, p.step = "R2", 2
                p.note = "read only to write %s, which is removed" % ", ".join(
                    sorted({"%s.%s" % (dt, da) for _, dt, da, _ in p.edges}))
            elif s.kind == "Time" and five:
                p.rule, p.step = "R3", 3
                p.note = "memoryless law in " + ", ".join(rr.reader for rr in five)
            elif s.kind == "Time" and key in written_reads and written_reads[key].cases != ("1",):
                p.rule, p.step = "R4", 4
                p.note = "read by Obj as written (cycle time), not by its accrual form"
            elif s.kind == "Time":
                p.rule, p.step = "R1", 3
                p.note = "unread clock"
            else:
                p.rule, p.step = "R1", 1
                readers_ = [rr.reader for rr in p.reads if rr.cases != ("1",)]
                p.note = ("read by %s, but all values are equivalent (merged)" % ", ".join(readers_)
                          if readers_ else "read by no annotation")
        else:
            p.op = "keep" if p.f == KEEP else "coarsen"
            p.rule, p.step = "-", 0
            if s.kind == "Time":
                p.note = "law not memoryless in " + ", ".join(rr.reader for rr in five) + ": clock kept"
            else:
                p.note = "groups " + show_partition(p.f, s)
        if s.kind == "Time":
            # Coarsen's time condition: f(e) = f(e') => f(e + D) = f(e' + D); trivially true for one group
            # (everything stays together) and for one group per value (nothing is merged).
            p.time_condition = "holds (one group)" if p.f == ALL else "holds (identity, nothing merged)"
    return plans, propagated


# ======================================================================== applying the steps

STEP_NAMES = {1: "drop unread values (R1)", 2: "quotient identities (R2)", 3: "drop clocks (R3 / unread)",
              4: "drop objective times (R4)"}


def _ops(plans, otype, step):
    return {a for (ot, a), p in plans.items() if ot == otype and p.step == step and p.op == "drop"}


def _drop(v, otype, plans, step):
    """Drop the attributes removed at `step` from an attribute set, including nested target sets."""
    for a in _ops(plans, otype, step):
        v.pop(a, None)
    for x in v.values():
        if isinstance(x, dict) and "_type" in x:
            _drop(x, x["_type"], plans, step)


def apply_steps(plans, y, actions):
    """Apply the derived steps, in the walkthrough's order, to a ground state y and its actions.

    Returns [(step, frozen state, frozen actions)] with step 0 = the ground state.  After the quotient,
    a quotiented type is a multiset of kept attribute sets, a pointer read through its target holds the
    target's attribute set, and an action (c, o) becomes (c's attribute set, o) (the map g_y of Def. 6).
    """
    st = {ot: {oid: dict(v) for oid, v in y[ot].items()} for ot in (PATIENT, ONC, SRC)}
    acts = [(c, o) for c, o in actions]
    out = [(0, _freeze(st), _freeze_actions(acts))]
    for step in (1, 2, 3, 4):
        if step == 2:
            st, acts = _quotient(plans, st, acts)
        for ot in (PATIENT, ONC, SRC):
            for v in _objects(st, ot):
                _drop(v, ot, plans, step)
        for c, _ in acts:
            if isinstance(c, dict):
                _drop(c, PATIENT, plans, step)
        out.append((step, _freeze(st), _freeze_actions(acts)))
    return out


def _objects(st, ot):
    coll = st[ot]
    return list(coll.values()) if isinstance(coll, dict) else list(coll)


def _quotient(plans, st, acts):
    """Def. 6 on every type whose Id is quotiented; each pointer handled according to how it is read."""
    absorbed = set()
    for ot in (PATIENT, ONC):
        for v in st[ot].values():
            for a in [a for a in v if plans[(ot, a)].spec.kind == "Ptr"]:
                p = plans[(ot, a)]
                if p.op == "replace by target":
                    if v[a] is not None:
                        tt = p.spec.target
                        absorbed.add((tt, v[a]))
                        v[a] = {"_type": tt, **{k: x for k, x in st[tt][v[a]].items()
                                                if plans[(tt, k)].spec.kind not in ("Ptr", "Id")}}
                else:
                    v.pop(a)
    # actions are relabelled before identities are forgotten: g_y(c, o) = (kept attribute set of c, o)
    acts = [({k: x for k, x in st[PATIENT][c].items() if plans[(PATIENT, k)].spec.kind not in ("Ptr", "Id")}, o)
            for c, o in acts]
    new = {}
    for ot in (PATIENT, ONC, SRC):
        if plans[(ot, "id")].op == "quotient":
            new[ot] = [{k: x for k, x in v.items() if k != "id"}
                       for oid, v in st[ot].items() if (ot, oid) not in absorbed]
        else:
            new[ot] = {oid: {k: x for k, x in v.items() if k != "id"} for oid, v in st[ot].items()}
    return new, acts


def _fz(v):
    if isinstance(v, dict):
        return tuple(sorted((k, _fz(x)) for k, x in v.items() if k != "_type"))
    return v


def _freeze(st):
    out = {}
    for ot in (PATIENT, ONC, SRC):
        coll = st[ot]
        if isinstance(coll, dict):
            out[ot] = tuple(sorted((oid, _fz(v)) for oid, v in coll.items()))
        else:
            out[ot] = tuple(sorted(Counter(_fz(v) for v in coll).items(), key=repr))
    return out


def _freeze_actions(acts):
    return sorted({(_fz(c), o) for c, o in acts}, key=repr)


def to_phi(final, onc_order):
    """Read (n_1, n_2, b_o1, b_o2) off the final abstract state (a renaming, not a further abstraction).

    After the four steps a patient's kept attribute set is (type, loc.place) with loc.place = waiting for
    every free patient and = exec for every absorbed one (asserted), so n_k = multiplicity of type k in the
    patient multiset and b_o = type of the absorbed target, or idle.
    """
    counts = {}
    for aset, m in final[PATIENT]:
        d = dict(aset)
        assert d.get("loc.place") == "waiting", d
        counts[d["type"]] = counts.get(d["type"], 0) + m
    b = {}
    for oid, aset in final[ONC]:
        d = dict(aset)
        ptr = d.get("loc.ptr")
        if ptr is None:
            assert d["loc.place"] == "idle"
            b[oid] = "idle"
        else:
            pd = dict(ptr)
            assert d["loc.place"] == "exec" and pd["loc.place"] == "exec"
            b[oid] = pd["type"]
    return (counts.get("P1", 0), counts.get("P2", 0)) + tuple(b[o] for o in onc_order)


def phi_direct(y, onc_order):
    """C-01's phi computed directly from the ground state (c01:def:abstractions)."""
    n1 = sum(1 for v in y[PATIENT].values() if v["loc.place"] == "waiting" and v["type"] == "P1")
    n2 = sum(1 for v in y[PATIENT].values() if v["loc.place"] == "waiting" and v["type"] == "P2")
    b = []
    for o in onc_order:
        v = y[ONC][o]
        b.append("idle" if v["loc.ptr"] is None else y[PATIENT][v["loc.ptr"]]["type"])
    return (n1, n2) + tuple(b)


def group_counts(plans, specs, readers):
    """Per-attribute grid vs attribute-set groups, per type (finite Val attributes)."""
    res = {}
    for ot in (PATIENT, ONC, SRC):
        groups, names = attribute_set_groups(readers, specs, ot)
        grid = 1
        for a in names:
            grid *= n_groups(plans[(ot, a)].f, plans[(ot, a)].spec)
        res[ot] = {"attributes": names, "grid_groups": grid, "set_groups": len(groups), "groups": groups}
    return res
