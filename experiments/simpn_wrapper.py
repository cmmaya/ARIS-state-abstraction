"""Experiment wrapper around simpn's SMDPEnv (bpmnopt @8776bf0): our own reward (C-41, D-015).

simpn's `SMDPEnv.step` charges the first interval after a decision at the count taken *before* the
action and the same-time drain. On Fig. 2 a patient who finished at the decision time is still in the
`done` flow then (the `complete` end event fires in the drain), so it is charged until the next event
(C-41: about 2.7-2.8% of simpn's cost). The wrapper therefore ignores simpn's reward and integrates the
real case count along the path:

    n(u) = cases in the system right after the last firing at or before time u,

i.e. the value after all same-time firings (so a `done` token that the end event removes at the same
instant is never charged). It returns

    clipped  = int_0^H n(u) du            (D-015 objective (a); H = spec horizon, 200 on Fig. 2)
    to_stop  = int_0^T* n(u) du           (simpn's convention (b): up to the first event after H)
    simpn    = simpn's own cost (-reward)  (check only; = to_stop + stale overcharge)

and checks `clipped` against the per-case identity  sum_c |[s_c, f_c) n [0, H]|  (arrival s_c,
completion f_c, f_c = inf while in the system), which is computed from case records only.

Policies receive (state, actions, env) as in simpn. C-31 / C-32 rule for our own policies: compute phi
from case/resource locations and types, log your own assignments with their times, never read token
times (busy-token times are completion times). This module does not enforce it.

Usage:
    from experiments.simpn_wrapper import load_simpn, run_episode
    sim = load_simpn("<simpn checkout>")
    env = sim.SMDPEnv(json_path=sim.fig2_json)
    out = run_episode(env, sim.FIFOPolicy(), seed=1000)
"""
import json
import math
import os
import sys
import types
from contextlib import contextmanager

_HERE = os.path.dirname(os.path.abspath(__file__))
_SHIM = os.path.join(os.path.dirname(_HERE), "scripts", "simpn_checks", "_shim")
_TOL = 1e-9


def load_simpn(simpn_dir):
    """Put a simpn bpmnopt checkout on sys.path and return its modules."""
    root = os.path.abspath(simpn_dir)
    sys.path[:0] = [os.path.join(root, "er_paper", "code"), root]
    try:
        import sortedcontainers  # noqa: F401
    except ImportError:
        sys.path.insert(0, _SHIM)
    from simpn.simulator import SimProblem
    import smdp_env
    import solvers
    return types.SimpleNamespace(
        SimProblem=SimProblem, SMDPEnv=smdp_env.SMDPEnv, solvers=solvers,
        FIFOPolicy=solvers.FIFOPolicy, RandomPolicy=solvers.RandomPolicy,
        SPTPolicy=solvers.ShortestProcessingTimePolicy,
        fig2_json=os.path.join(root, "er_paper", "models", "fig2_problem.json"),
        root=root,
    )


class _PathRecorder:
    """Piecewise-constant integral of the case count, updated after every firing."""

    def __init__(self, horizon):
        self.H = horizon
        self.t_prev = 0.0
        self.n_prev = 0
        self.clipped = 0.0
        self.to_stop = 0.0
        self.trace = []

    def advance_to(self, t):
        dt = t - self.t_prev
        if dt < -_TOL:
            raise RuntimeError(f"clock went back: {self.t_prev} -> {t}")
        self.to_stop += self.n_prev * max(0.0, dt)
        self.clipped += self.n_prev * max(0.0, min(t, self.H) - min(self.t_prev, self.H))
        self.t_prev = max(self.t_prev, t)

    def after_firing(self, t, n, name, keep_trace):
        self.n_prev = n
        if keep_trace:
            self.trace.append((t, name, n))


@contextmanager
def _recording(sim, env, rec, keep_trace):
    orig = sim.SimProblem.fire

    def fire(problem, binding):
        model = env.model
        if model is None or problem is not model.problem:
            return orig(problem, binding)
        rec.advance_to(problem.clock)
        orig(problem, binding)
        rec.after_firing(problem.clock, model.count_patients_in_system(), binding[2].get_id(), keep_trace)

    sim.SimProblem.fire = fire
    try:
        yield
    finally:
        sim.SimProblem.fire = orig


def _case_identity(model, horizon):
    """sum_c |[s_c, f_c) n [0, H]| from case records only (independent of the path recorder)."""
    total = 0.0
    seen = set()

    def add(val, f):
        cid = val["id"]
        if cid in seen:
            return
        seen.add(cid)
        total_part = max(0.0, min(f, horizon) - min(val["start"], horizon))
        nonlocal total
        total += total_part

    for tok in model.get_completed_cases():
        v = tok.value
        add(v, v["complete"] if v.get("complete") is not None else math.inf)
    for flow in model.flows.values():
        for tok in flow.marking:
            add(tok.value, math.inf)
    for task in model.tasks_meta:
        var = model.problem.id2node.get(task + "_busy")
        if var is not None:
            for tok in var.marking:
                add(tok.value[0], math.inf)
    return total


def run_episode(env, policy_fn, seed, keep_trace=False, sim=None):
    """Run one episode with simpn's loop; return our rewards, simpn's cost and the identity check."""
    if sim is None:
        from simpn.simulator import SimProblem
        sim = types.SimpleNamespace(SimProblem=SimProblem)
    H = float(env.horizon)
    rec = _PathRecorder(H)
    with _recording(sim, env, rec, keep_trace):
        simpn_reward, info = env.run_with_policy(policy_fn, seed=seed)
    t_stop = env.model.problem.clock
    rec.advance_to(t_stop)          # simpn stops at the first event after H; it has fired already
    if t_stop < H:                   # stopped early (no bindings): the last count holds until H
        rec.clipped += rec.n_prev * (H - t_stop)
    identity = _case_identity(env.model, H)
    out = {
        "seed": seed,
        "clipped": rec.clipped,
        "to_stop": rec.to_stop,
        "simpn": -simpn_reward,
        "identity": identity,
        "identity_gap": rec.clipped - identity,
        "t_stop": t_stop,
        "n_decisions": info["n_decisions"],
    }
    if keep_trace:
        out["trace"] = rec.trace
    return out


def fig2_spec(sim, horizon=None):
    with open(sim.fig2_json, encoding="utf-8") as f:
        spec = json.load(f)
    if horizon is not None:
        spec["smdp"]["horizon"] = horizon
    return spec
