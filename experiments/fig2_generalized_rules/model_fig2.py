"""Fig. 2 written as BPMN+OPT annotations: object types, attributes, readers as expression trees.

Step 0 outcome (simpn bpmnopt @8776bf0, er_paper/models/fig2_problem.json), recorded 2026-11-23:
  MIXED.  Parsed from the JSON as declarative data (and checked by tests/test_fig2.py):
    * ptime_Examination: list of rules {"resource.id": o, "case.type": k} -> uniform(low, high); simpn's
      builder takes the first matching rule and the conditions are equalities with constants, so the
      rules are a table indexed by (oncologist id, patient type).
    * iat_E: {"distribution": "exponential", "mean": 10}.
    * gen_E: type ~ {"distribution": "choice", "values": [P1, P2]} (simpn: random.choice, i.e. 1/2 each),
      start = current_time, complete = null; id comes from a counter in simpn's code (our `count`).
    * beh: Examination {} (no writes); end event `complete` writes complete = current_time.
    * auth: [{Oncologist, Examination}]; initial resources phi1, phi2 with their `name`.
  Stored only as labels whose meaning is in simpn's Python (smdp_env.get_actions,
  bpmnopt_builder.compute_total_cycle_time), hence written here BY HAND following BPMN+OPT Def. 1 and
  Sect. 4 (literature/BPMN OPT.pdf):
    * Mom  "exists_unassigned_feasible_pair";
    * Con  "at_most_one_resource_per_case", "at_most_one_case_per_resource" (+ sequential semantics);
    * Obj  "total_cycle_time" = sum_c (complete_c or t) - start_c.  The accrual form int n(u) du is
      written here as well (R4: BPMN+OPT Sect. 4.2 states the two are equal); the derivation uses the
      accrual form and reports what the written form would keep.
  Not in the JSON at all, added per formulation Def. 1 / PLAN Step 0:
    * loc (implicit in simpn as the token's place), split into loc.place (Val) and loc.ptr (Ptr);
    * loc_since (cases and resources), the source type A_E = {id, last, count};
    * xi: synthetic patient attribute (finite domain), read by no annotation.

Modelling conventions (stated, not derived):
  * `done` is a vanishing place: the end event `complete` fires at the same instant as the examination
    completion, and observable states are taken after all same-time firings (simpn_wrapper convention).
    So in an observable state a patient's loc.place is `waiting` or `exec`; the end event's write
    (complete = t) is folded into the completion event, after which the patient leaves.
  * Variant "U": simpn's uniform examination laws.  Variant "E": each U(a, b) replaced by the exponential
    with the same mean (a + b) / 2 (the formulation names rates mu(o, k) without values).
"""
import json

from readers import (
    AttrSpec, Var, Attr, Elapsed, Through, Const, Now, Ref, Cmp, And, Implies, Exists, ForAll, Count,
    Sum, Arith, Func, Law, Table, Residual, Integral, Decision, Write, WriteThrough, Create,
    DeleteThrough, Event, Group, kind_from_domain,
)

MOM_LABEL = "exists_unassigned_feasible_pair"
CON_LABELS = ("at_most_one_resource_per_case", "at_most_one_case_per_resource")
OBJ_LABEL = "total_cycle_time"
XI_DOMAIN = ("x0", "x1")            # synthetic, read by no annotation
PATIENT, ONC, SRC = "Patient", "Oncologist", "A_arrival"


def load_spec(json_path):
    with open(json_path, encoding="utf-8") as f:
        return json.load(f)


def parse_annotations(spec):
    """The declarative part of fig2_problem.json, as plain Python data."""
    pr = spec["process"]
    (task,) = pr["tasks"]
    (se,) = pr["start_events"]
    (ee,) = pr["end_events"]
    ptime = {}
    for rule in task["processing_time"]["rules"]:
        cond = rule["condition"]
        assert set(cond) == {"resource.id", "case.type"}, cond
        key = (cond["resource.id"], cond["case.type"])
        assert key not in ptime, "duplicate rule %s (simpn would take the first)" % (key,)
        ptime[key] = dict(rule["distribution"])
    ptype = next(a for a in spec["object_types"]["case_types"][0]["attributes"] if a["name"] == "type")
    (lane,) = pr["initial_resources"]
    return {
        "task": task["name"],
        "ptime": ptime,
        "iat": dict(se["interarrival_time"]),
        "type_values": tuple(ptype["values"]),
        "type_mix": tuple(se["case_generator"]["type"]["values"]),
        "gen": {k: v for k, v in se["case_generator"].items() if k != "type"},
        "task_behavior": dict(task["behavior"]),
        "end_behavior": dict(ee["behavior"]),
        "auth": tuple((a["resource_type"], a["task"]) for a in spec["authorization"]),
        "oncologists": tuple((i["id"], i["name"]) for i in lane["instances"]),
        "moment": spec["decision"]["moments"]["condition"],
        "constraints": tuple(c["type"] for c in spec["decision"]["constraints"]),
        "semantics": spec["decision"]["variables"]["semantics"],
        "objective": spec["decision"]["objectives"][0]["type"],
    }


def ptime_cells(ann, variant):
    """(oncologist id, type) -> law, for variant U (simpn) or E (exponential, same mean)."""
    cells = {}
    for key, d in ann["ptime"].items():
        assert d["type"] == "uniform"
        if variant == "U":
            cells[key] = Law.of(d)
        elif variant == "E":
            cells[key] = Law.of({"type": "exponential", "mean": (d["low"] + d["high"]) / 2})
        else:
            raise ValueError(variant)
    return cells


def build_model(spec, variant="E", ptime_override=None):
    """Return (attribute specs, readers, extra) for Fig. 2.

    readers: the annotations used for the derivation (Obj in accrual form).
    extra["Obj_written"]: Obj as written in the JSON (cycle-time form), used only to label R4.
    ptime_override: optional {(o, k): Law} replacing the parsed table (negative tests).
    """
    ann = parse_annotations(spec)
    assert ann["moment"] == MOM_LABEL and ann["constraints"] == CON_LABELS and ann["objective"] == OBJ_LABEL, \
        "fig2_problem.json labels changed; the hand-written Mom / Con / Obj below may no longer match"
    onc_ids = tuple(i for i, _ in ann["oncologists"])
    onc_names = tuple(n for _, n in ann["oncologists"])
    types = ann["type_values"]

    doms = {
        (PATIENT, "id"): ("id", "N"),
        (PATIENT, "type"): ("enum", types),
        (PATIENT, "loc.place"): ("enum", ("waiting", "exec")),
        (PATIENT, "loc.ptr"): ("ptr", ONC),
        (PATIENT, "start"): ("time",),
        (PATIENT, "complete"): ("time",),
        (PATIENT, "loc_since"): ("time",),
        (PATIENT, "xi"): ("enum", XI_DOMAIN),
        (ONC, "id"): ("id", onc_ids),
        (ONC, "name"): ("enum", onc_names),
        (ONC, "loc.place"): ("enum", ("idle", "exec")),
        (ONC, "loc.ptr"): ("ptr", PATIENT),
        (ONC, "loc_since"): ("time",),
        (SRC, "id"): ("id", ("A",)),
        (SRC, "last"): ("time",),
        (SRC, "count"): ("nat",),
    }
    specs = []
    for (ot, a), d in doms.items():
        kind = kind_from_domain(d)
        if kind == "Ptr":
            specs.append(AttrSpec(ot, a, kind, "ids", target=d[1]))
        elif kind == "Time":
            specs.append(AttrSpec(ot, a, kind, "T"))
        elif d[0] == "nat":
            specs.append(AttrSpec(ot, a, kind, "N"))
        else:
            specs.append(AttrSpec(ot, a, kind, d[1] if isinstance(d[1], tuple) else d[1]))

    c, r, A, cn = Var("c", PATIENT), Var("r", ONC), Var("A", SRC), Var("c_new", PATIENT)
    cells = ptime_override if ptime_override is not None else ptime_cells(ann, variant)
    cell_t = tuple(sorted(cells.items()))

    # ptime_Examination: law of a new examination (action c -> r) and residual law of a running one
    ptime_new = Table("ptime", (Attr(r, "id"), Attr(c, "type")), cell_t)
    ptime_running = Residual(Table("ptime", (Attr(r, "id"), Through(r, "loc.ptr", PATIENT, "type")), cell_t),
                             Elapsed(r, "loc_since"))
    ptime = Group((ptime_new, ptime_running))

    iat = Residual(Law.of(ann["iat"]), Elapsed(A, "last"))

    gen_writes = [Write(cn, "id", Arith("+", (Attr(A, "count"), Const(1)))),
                  Write(cn, "type", Law.of({"type": "choice", "values": list(ann["type_mix"])}))]
    for attr, v in ann["gen"].items():          # start = current_time, complete = null
        gen_writes.append(Write(cn, attr, Now() if v == "current_time" else Const(v)))
    gen_writes += [Write(cn, "loc.place", Const("waiting")), Write(cn, "loc.ptr", Const(None)),
                   Write(cn, "loc_since", Now()),
                   Write(cn, "xi", Law.of({"type": "choice", "values": list(XI_DOMAIN)}))]
    gen = Group((Create(cn, tuple(gen_writes)),
                 Write(A, "count", Arith("+", (Attr(A, "count"), Const(1)))),
                 Write(A, "last", Now())))

    assert ann["task_behavior"] == {}, "Examination behaviour is no longer empty"
    end_writes = tuple(WriteThrough(r, "loc.ptr", PATIENT, a, Now() if v == "current_time" else Const(v))
                       for a, v in ann["end_behavior"].items())
    beh = Group((
        Event("start_examination", (c, r), Const(True), (
            Write(c, "loc.place", Const("exec")), Write(c, "loc.ptr", Ref(r)), Write(c, "loc_since", Now()),
            Write(r, "loc.place", Const("exec")), Write(r, "loc.ptr", Ref(c)), Write(r, "loc_since", Now()))),
        Event("complete_examination", (r,), Cmp("==", Attr(r, "loc.place"), Const("exec")), end_writes + (
            DeleteThrough(r, "loc.ptr"),
            Write(r, "loc.place", Const("idle")), Write(r, "loc.ptr", Const(None)), Write(r, "loc_since", Now()))),
    ))

    auth = Const(ann["auth"])                    # a static relation: reads no state attribute

    feasible = And((Cmp("==", Attr(c, "loc.place"), Const("waiting")), Cmp("==", Attr(r, "loc.place"), Const("idle"))))
    mom = Exists((c, r), feasible)
    c2, r2 = Var("c2", PATIENT), Var("r2", ONC)
    con = And((
        ForAll((c,), Cmp("<=", Sum((r2,), Decision("x", (c, r2))), Const(1))),     # at most one resource per case
        ForAll((r,), Cmp("<=", Sum((c2,), Decision("x", (c2, r))), Const(1))),     # at most one case per resource
        Cmp("<=", Sum((c, r), Decision("x", (c, r))), Const(1)),                  # sequential semantics
        ForAll((c, r), Implies(Cmp("==", Decision("x", (c, r)), Const(1)), feasible)),
    ))
    obj_accrual = Integral(Count(c, Const(True)))                                # int n(u) du
    obj_written = Sum((c,), Arith("-", (Func("complete_or_now", (Attr(c, "complete"), Now())), Attr(c, "start"))))

    readers = {"ptime_Examination": ptime, "iat_E": iat, "gen_E": gen, "beh": beh, "auth": auth,
               "Mom": mom, "Con": con, "Obj": obj_accrual}
    extra = {"Obj_written": obj_written, "annotations": ann, "ptime_cells": cells,
             "absent_readers": ("cond_T", "cond_F", "ptime_T")}   # no gateways, one task on Fig. 2
    return specs, readers, extra
