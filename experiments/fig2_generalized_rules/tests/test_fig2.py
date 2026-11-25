"""Tests of PLAN.md ("Tests").  Needs a simpn bpmnopt checkout @8776bf0:

    SIMPN_DIR=<checkout> python -m pytest experiments/fig2_generalized_rules/tests -q
"""
import json
import os
import random
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(HERE))
for p in (HERE, os.path.join(ROOT, "scripts"), ROOT):
    if p not in sys.path:
        sys.path.insert(0, p)

import count_states_fig2 as csf                                    # noqa: E402
import run_fig2                                                    # noqa: E402
from experiments.simpn_wrapper import load_simpn                   # noqa: E402
from model_fig2 import load_spec, build_model, parse_annotations, PATIENT, ONC, SRC   # noqa: E402
from readers import (ALL, KEEP, AttrSpec, Var, Attr, Law, Table, show_partition)      # noqa: E402
from abstraction import derive, apply_steps, to_phi, phi_direct, group_counts        # noqa: E402


@pytest.fixture(scope="module")
def spec():
    d = os.environ.get("SIMPN_DIR")
    if not d:
        pytest.fail("set SIMPN_DIR to a simpn bpmnopt checkout at commit 8776bf0")
    return load_spec(load_simpn(d).fig2_json)


def derived(spec, variant, override=None):
    specs, readers, extra = build_model(spec, variant, override)
    plans, prop = derive(specs, readers, extra["Obj_written"])
    return specs, readers, extra, plans, prop


def reads(plans, ot, a):
    return {rr.reader: rr for rr in plans[(ot, a)].reads}


# ---------------------------------------------------------------- annotations vs simpn's JSON
def test_annotations_equal_simpn_json(spec):
    ann = parse_annotations(spec)
    rules = spec["process"]["tasks"][0]["processing_time"]["rules"]
    assert len(ann["ptime"]) == len(rules) == 4
    for r in rules:
        key = (r["condition"]["resource.id"], r["condition"]["case.type"])
        assert ann["ptime"][key] == r["distribution"]
    assert ann["ptime"][("phi1", "P1")] == {"type": "uniform", "low": 2, "high": 4}
    assert ann["ptime"][("phi2", "P2")] == {"type": "uniform", "low": 5, "high": 7}
    assert ann["iat"] == {"distribution": "exponential", "mean": 10}
    assert ann["type_mix"] == ("P1", "P2") and ann["type_values"] == ("P1", "P2")
    assert ann["gen"] == {"start": "current_time", "complete": None}
    assert ann["end_behavior"] == {"complete": "current_time"} and ann["task_behavior"] == {}
    assert ann["oncologists"] == (("phi1", "Dr. Smith"), ("phi2", "Dr. Johnson"))
    assert ann["auth"] == (("Oncologist", "Examination"),)
    # the hand-written Mom / Con / Obj encode exactly these labels
    assert ann["moment"] == "exists_unassigned_feasible_pair"
    assert ann["constraints"] == ("at_most_one_resource_per_case", "at_most_one_case_per_resource")
    assert ann["semantics"] == "sequential" and ann["objective"] == "total_cycle_time"


def test_variant_E_has_simpn_means(spec):
    _, _, extra = build_model(spec, "E")
    for (o, k), law in extra["ptime_cells"].items():
        u = parse_annotations(spec)["ptime"][(o, k)]
        assert law.as_dict() == {"type": "exponential", "mean": (u["low"] + u["high"]) / 2}


# ---------------------------------------------------------------- read cases
def test_xi_absent_for_every_reader(spec):
    for v in "EU":
        _, readers, _, plans, _ = derived(spec, v)
        r = reads(plans, PATIENT, "xi")
        assert set(r) == set(readers) and all(rr.cases == ("1",) and rr.partition == ALL for rr in r.values())


def test_type_in_ptime_is_table_two_groups(spec):
    _, _, _, plans, _ = derived(spec, "E")
    rr = reads(plans, PATIENT, "type")["ptime_Examination"]
    assert rr.cases == ("3",) and rr.partition == KEEP
    assert plans[(PATIENT, "type")].op == "keep"
    assert plans[(ONC, "id")].op == "keep identity"


def test_loc_place_in_mom_is_constants(spec):
    _, _, _, plans, _ = derived(spec, "E")
    assert reads(plans, PATIENT, "loc.place")["Mom"].cases == ("2",)
    assert reads(plans, ONC, "loc.place")["Mom"].cases == ("2",)


def test_start_absent_in_accrual_obj(spec):
    _, _, extra, plans, _ = derived(spec, "E")
    assert reads(plans, PATIENT, "start")["Obj"].cases == ("1",)
    p = plans[(PATIENT, "start")]
    assert p.op == "drop" and p.rule == "R4"


def test_loc_since_time_case(spec):
    _, _, _, pE, _ = derived(spec, "E")
    _, _, _, pU, _ = derived(spec, "U")
    rE = reads(pE, ONC, "loc_since")["ptime_Examination"]
    rU = reads(pU, ONC, "loc_since")["ptime_Examination"]
    assert rE.cases == ("5",) and rE.partition == ALL and pE[(ONC, "loc_since")].op == "drop"
    assert rU.cases == ("5",) and rU.partition == KEEP and pU[(ONC, "loc_since")].op == "keep"
    assert reads(pU, SRC, "last")["iat_E"].partition == ALL            # the arrival clock is dropped in both


def test_indirect_reads_checked(spec):
    _, _, _, plans, prop = derived(spec, "E")
    assert prop == []                                                   # none expected on Fig. 2 ...
    p = plans[(SRC, "count")]
    assert p.edges and p.op == "drop" and p.rule == "R2"                # ... but count's write edge is seen


# ---------------------------------------------------------------- derived abstraction = phi
def test_walkthrough_reaches_phi(spec):
    _, _, extra, plans, _ = derived(spec, "E")
    y, acts = run_fig2.walkthrough_state(extra)
    steps = apply_steps(plans, y, acts)
    order = run_fig2.onc_order(extra)
    assert to_phi(steps[-1][1], order) == (1, 1, "P2", "idle") == phi_direct(y, order)
    final_actions = steps[-1][2]
    assert [dict(c)["type"] for c, o in final_actions] == ["P1", "P2"] and {o for _, o in final_actions} == {"phi2"}


def test_derived_equals_phi_on_random_states(spec):
    _, _, extra, plans, _ = derived(spec, "E")
    order = run_fig2.onc_order(extra)
    rng = random.Random(1)
    skel = csf.skel_cartesian(5, "per_type")
    for s in rng.sample(skel, 500):
        y, acts = run_fig2.ground_from_skeleton(s, extra, rng)
        final = apply_steps(plans, y, acts)[-1][1]
        assert to_phi(final, order) == phi_direct(y, order)
        assert run_fig2.phi_to_csf(phi_direct(y, order)) == csf.skel_to_phi(s)


def test_counts_equal_rq1(spec):
    _, _, extra, plans, _ = derived(spec, "E")
    cnt = run_fig2.counts_block(5, plans, extra, random.Random(0))
    with open(run_fig2.RQ1, encoding="utf-8") as f:
        rq1 = json.load(f)
    assert cnt["checked_equal_rq1"]
    assert cnt["phi"]["cartesian"] == {"states": 324, "decision_states": 175}
    assert cnt["phi"]["reachable"] == {"states": 291, "decision_states": 142}
    assert cnt["skeleton"]["cartesian"] == {"states": 8307, "decision_states": 4610}
    assert cnt["skeleton"]["reachable"] == {"states": 7387, "decision_states": 3690}
    assert cnt["s_tilde"] == rq1["paper_s_tilde"]


# ---------------------------------------------------------------- negative tests
def test_equal_laws_for_types_drop_type(spec):
    same = {("phi1", "P1"): Law.of({"type": "exponential", "mean": 3.0}),
            ("phi1", "P2"): Law.of({"type": "exponential", "mean": 3.0}),
            ("phi2", "P1"): Law.of({"type": "exponential", "mean": 5.0}),
            ("phi2", "P2"): Law.of({"type": "exponential", "mean": 5.0})}
    _, _, _, plans, _ = derived(spec, "E", same)
    p = plans[(PATIENT, "type")]
    assert p.f == ALL and p.op == "drop" and "merged" in p.note
    assert plans[(ONC, "id")].op == "keep identity"


def test_equal_laws_for_oncologists_pool_them(spec):
    pooled = {("phi1", "P1"): Law.of({"type": "exponential", "mean": 3.0}),
              ("phi1", "P2"): Law.of({"type": "exponential", "mean": 4.0}),
              ("phi2", "P1"): Law.of({"type": "exponential", "mean": 3.0}),
              ("phi2", "P2"): Law.of({"type": "exponential", "mean": 4.0})}
    _, _, extra, plans, _ = derived(spec, "E", pooled)
    p = plans[(ONC, "id")]
    assert p.op == "quotient" and "pooled" in p.note
    y, acts = run_fig2.walkthrough_state(extra)
    final = apply_steps(plans, y, acts)[-1][1]
    assert isinstance(final[ONC][0][1], int)                            # oncologists became a multiset
    assert {o for _, o in apply_steps(plans, y, acts)[-1][2]} == {"phi2"}


def test_attribute_set_merges_more_than_grid():
    """The formulation's priority example: per attribute 4 groups, per attribute set 3."""
    c = Var("c", "Patient")
    L = {k: Law.of({"type": "exponential", "mean": m}) for k, m in (("L1", 1), ("L2", 2), ("L3", 3))}
    cells = ((("P1", "low"), L["L1"]), (("P1", "high"), L["L3"]), (("P2", "low"), L["L2"]), (("P2", "high"), L["L3"]))
    readers = {"ptime": Table("ptime", (Attr(c, "type"), Attr(c, "priority")), cells)}
    specs = [AttrSpec("Patient", "id", "Id", "N"),
             AttrSpec("Patient", "type", "Val", ("P1", "P2")),
             AttrSpec("Patient", "priority", "Val", ("low", "high")),
             AttrSpec("Oncologist", "id", "Id", ("o",)), AttrSpec("A_arrival", "id", "Id", ("A",))]
    plans, _ = derive(specs, readers)
    assert plans[("Patient", "type")].f == KEEP and plans[("Patient", "priority")].f == KEEP
    g = group_counts(plans, specs, readers)["Patient"]
    assert g["grid_groups"] == 4 and g["set_groups"] == 3
    merged = [grp for grp in g["groups"] if len(grp) == 2][0]
    assert {d["type"] for d in merged} == {"P1", "P2"} and {d["priority"] for d in merged} == {"high"}
