"""phi adapter for simpn's Fig. 2 (C-20; C-31 rule, D-018) and its check run.

phi(y) = (n1, n2, b1, b2) (C-01 psi_4, c01:def:abstractions): n_k = number of WAITING type-k patients,
b_o = idle or the type of the patient oncologist o serves (o1 = phi1, o2 = phi2).

How phi is computed (C-31 / C-32 wrapper rule):
  * from LOCATIONS and TYPES in simpn's marking only, i.e. token *values*:
      - waiting patients = tokens of the decision's case flow (`waiting`), type = value["type"];
      - idle oncologists = tokens of the resource lane (`idle_oncologist`), id = value["id"];
      - busy oncologists = tokens of `<task>_busy`, value = (case, resource) -> (resource id, case type);
  * never a token's `.time` (a busy token's time is its completion time, i.e. a residual; a lane or flow
    token's time is a past event time, not needed). While phi() runs, `SimToken.time` is guarded: any
    read raises TokenTimeRead, so the check run below proves mechanically that phi reads no token time;
  * the adapter logs the policy's own assignments with their times (simpn's clock at the decision, which
    the policy observes) and cross-checks the busy statuses against that log;
  * simpn's level-1 `get_state()` is (type counts, idle ids) = the paper's s~, NOT phi; it is only
    compared with s~(phi) as a check.
Patients in the `done` flow (finished; the `complete` end event has not fired yet, C-41) are neither
waiting nor in service and do not enter phi.

Check run (`python experiments/phi_fig2.py <simpn_dir>`): FIFO, SPT, Random, N episodes each with
disjoint seeds, through experiments/simpn_wrapper.run_episode (C-41 reward). It checks that
  1. every phi at a decision epoch is a decision state of the enumerated reachable set
     (scripts/count_states_fig2.py; K = 5 when n1, n2 <= 5, else the enumeration at a larger K);
  2. every phi after every simpn firing lies in the enumerated reachable set (same rule);
  3. simpn's feasible actions, mapped to (type, oncologist), equal phi's abstract action set;
  4. simpn's level-1 state equals s~(phi) and its level-0 state equals (n1, n2, #idle);
  5. busy statuses agree with the adapter's own assignment log, and every recorded assignment is seen
     as a busy token before the next decision epoch;
  6. concrete_action resolves the policy's own abstract choice back to the same (type, oncologist);
and records how often a queue exceeds K = 5 (W_1 > 5 or W_2 > 5, C-01's per-type truncation) at
decision epochs and per episode.

Usage:
    python experiments/phi_fig2.py <simpn_dir> [n_episodes] [--seed-base 30000] [--out experiments/results/c20_phi_adapter_fig2.json]
"""
import argparse
import datetime
import json
import math
import os
import subprocess
import sys
from contextlib import contextmanager

_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

IDLE = 0
TYPE_INDEX = {"P1": 1, "P2": 2}
ONC_IDS = ("phi1", "phi2")            # o1, o2


class TokenTimeRead(RuntimeError):
    pass


@contextmanager
def no_token_times(SimToken):
    """Make any read of SimToken.time raise while the block runs."""
    orig = SimToken.__getattribute__

    def guarded(self, name):
        if name == "time":
            raise TokenTimeRead("phi adapter read a token time")
        return orig(self, name)

    SimToken.__getattribute__ = guarded
    try:
        yield
    finally:
        SimToken.__getattribute__ = orig


def _val(tok):
    return tok.value


def _get(v, key):
    return v[key] if isinstance(v, dict) else getattr(v, key)


class PhiAdapter:
    """Computes phi from simpn's marking (values only) and logs the policy's assignments."""

    def __init__(self, env, SimToken, guard=True):
        self.env = env
        self.SimToken = SimToken
        self.guard = guard
        dec = env.spec["decision"]["variables"]
        self.case_flow = dec["case_flow"]
        self.lane = dec["resource_lane"]
        tasks = [t for t in env.spec["process"]["tasks"] if t.get("controlled")]
        assert len(tasks) == 1, "Fig. 2 has one controlled task"
        self.task = tasks[0]["name"]
        self._model = None
        self.log = []                 # (clock, case_id, type, resource_id) per assignment, own record
        self._onc_case = {}           # resource_id -> (case_id, type) of the last assignment
        self.pending = set()          # recorded assignments not yet seen as busy tokens

    # ---- episode bookkeeping
    def _sync(self):
        if self.env.model is not self._model:
            self._model = self.env.model
            self.log = []
            self._onc_case = {}
            self.pending = set()

    # ---- phi
    def _phi_values(self):
        m = self.env.model
        n = [0, 0]
        for tok in m.flows[self.case_flow].marking:
            n[TYPE_INDEX[_get(_val(tok), "type")] - 1] += 1
        idle = {_get(_val(tok), "id") for tok in m.lanes[self.lane].marking}
        busy = {}
        for tok in m.problem.id2node[self.task + "_busy"].marking:
            case, res = _val(tok)
            rid = _get(res, "id")
            assert rid not in busy, "oncologist busy twice"
            busy[rid] = (_get(case, "id"), TYPE_INDEX[_get(case, "type")])
        b = []
        for o in ONC_IDS:
            assert (o in idle) != (o in busy), f"oncologist {o} must be idle xor busy"
            b.append(IDLE if o in idle else busy[o][1])
        return (n[0], n[1], b[0], b[1]), busy

    def phi(self):
        self._sync()
        if self.guard:
            with no_token_times(self.SimToken):
                z, busy = self._phi_values()
        else:
            z, busy = self._phi_values()
        for rid, (cid, k) in busy.items():          # busy statuses vs own assignment log
            assert self._onc_case.get(rid) == (cid, k), f"busy {rid} not explained by the assignment log"
            self.pending.discard((rid, cid, k))     # converse: the recorded assignment did start
        return z

    # ---- actions
    def waiting_types(self):
        with no_token_times(self.SimToken):
            return {_get(_val(t), "id"): TYPE_INDEX[_get(_val(t), "type")]
                    for t in self.env.model.flows[self.case_flow].marking}

    def abstract_actions(self, actions):
        """simpn assign actions -> set of (type, oncologist index)."""
        wt = self.waiting_types()
        return {(wt[a[2]], ONC_IDS.index(a[3])) for a in actions if a[0] == "assign"}

    def concrete_action(self, k, o, actions):
        """Resolve abstract (type k, oncologist index o) to a simpn action: lowest case label of type k
        (labels are arrival-ordered ids; by R2 any same-type patient gives the same abstract law)."""
        wt = self.waiting_types()
        cands = [a for a in actions if a[0] == "assign" and a[3] == ONC_IDS[o] and wt.get(a[2]) == k]
        return min(cands, key=lambda a: a[2]) if cands else None

    def record(self, action):
        """Log an assignment chosen by the policy, with simpn's clock at the decision."""
        self._sync()
        if action[0] != "assign":
            return
        _, _task, cid, rid = action
        k = self.waiting_types()[cid]
        self.log.append((self.env.model.problem.clock, cid, k, rid))
        self._onc_case[rid] = (cid, k)
        self.pending.add((rid, cid, k))


# ---------------------------------------------------------------- abstraction images (cf. count_states_fig2)
def s_tilde_simpn_form(z):
    """s~(phi) in simpn's level-1 format: (sorted nonzero type counts, sorted idle ids)."""
    counts = tuple(sorted((t, z[i - 1]) for t, i in TYPE_INDEX.items() if z[i - 1] > 0))
    idle = tuple(sorted(o for j, o in enumerate(ONC_IDS) if z[2 + j] == IDLE))
    return (counts, idle)


def level0_simpn_form(z):
    counts, idle = s_tilde_simpn_form(z)
    return (counts, len(idle))


# ---------------------------------------------------------------- check run
def main():
    from scripts.count_states_fig2 import reachable_phi, phi_mom
    from experiments.simpn_wrapper import load_simpn, run_episode

    ap = argparse.ArgumentParser()
    ap.add_argument("simpn_dir")
    ap.add_argument("n_episodes", nargs="?", type=int, default=2000)
    ap.add_argument("--seed-base", type=int, default=30000)
    ap.add_argument("--K", type=int, default=5)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    K = args.K

    sim = load_simpn(args.simpn_dir)
    from simpn.simulator import SimToken
    with open(sim.fig2_json, encoding="utf-8") as f:
        spec = json.load(f)

    reach_K = reachable_phi(K)
    dec_K = {s for s in reach_K if phi_mom(s)}
    big = {"K": K, "reach": reach_K}

    def in_reach(z, decision):
        kk = max(z[0], z[1])
        if kk <= K:
            return z in (dec_K if decision else reach_K)
        if kk > big["K"]:
            big["K"] = max(2 * kk, 40)
            big["reach"] = reachable_phi(big["K"])
            assert {s for s in big["reach"] if max(s[0], s[1]) <= K} == reach_K
        return z in big["reach"] and (phi_mom(z) if decision else True)

    orig_fire = sim.SimProblem.fire
    res = {}
    policies = (("FIFO", sim.FIFOPolicy()), ("SPT", sim.SPTPolicy(spec)), ("Random", sim.RandomPolicy()))
    for j, (name, pol) in enumerate(policies):
        env = sim.SMDPEnv(json_path=sim.fig2_json)        # default abstraction_level = 1 (s~)
        ad = PhiAdapter(env, SimToken)
        st = {"epochs": 0, "epochs_over": 0, "epochs_over_total": 0, "episodes_over": 0, "episodes_over_dec": 0, "concrete_same_case": 0,
              "fire_states": 0, "fire_states_over": 0, "violations": 0, "max_n": [0, 0],
              "visited_dec": set(), "visited_fire": set(), "assignments": 0, "same_time": 0}
        ep_flag = {"over": False, "over_any": False}

        def wrapped(state, actions, env_, pol=pol, ad=ad, st=st):
            z = ad.phi()
            # every assignment recorded at an earlier epoch was seen as a busy token (services last >= 2,
            # and phi runs after every firing, so the start cannot be missed)
            assert not ad.pending, ("recorded assignment never started", ad.pending)
            st["epochs"] += 1
            over = max(z[0], z[1]) > K
            st["epochs_over"] += over
            st["epochs_over_total"] += (z[0] + z[1]) > K
            ep_flag["over"] |= over
            st["max_n"] = [max(st["max_n"][0], z[0]), max(st["max_n"][1], z[1])]
            if not in_reach(z, decision=True):
                st["violations"] += 1
            if not over:
                st["visited_dec"].add(z)
            # 3. feasible abstract actions
            want = {(k, o) for k in (1, 2) for o in (0, 1) if z[k - 1] >= 1 and z[2 + o] == IDLE}
            assert ad.abstract_actions(actions) == want, (z, actions)
            # 4. simpn's own abstract states vs images of phi (simpn's code, not the adapter)
            assert state == s_tilde_simpn_form(z), (state, z)
            env_.abstraction_level = 0
            s0 = env_.get_state()
            env_.abstraction_level = 1
            assert s0 == level0_simpn_form(z), (s0, z)
            a = pol(state, actions, env_)
            # exercise abstract -> concrete resolution on the policy's own abstract choice
            ka, oa = ad.waiting_types()[a[2]], ONC_IDS.index(a[3])
            ca = ad.concrete_action(ka, oa, actions)
            assert ca in actions and (ad.waiting_types()[ca[2]], ONC_IDS.index(ca[3])) == (ka, oa)
            st["concrete_same_case"] += ca == a
            ad.record(a)
            st["assignments"] += 1
            return a

        def fire(problem, binding, ad=ad, st=st, env=env):
            orig_fire(problem, binding)
            if env.model is not None and problem is env.model.problem:
                z = ad.phi()
                st["fire_states"] += 1
                st["fire_states_over"] += max(z[0], z[1]) > K
                ep_flag["over_any"] |= max(z[0], z[1]) > K
                if not in_reach(z, decision=False):
                    st["violations"] += 1
                if max(z[0], z[1]) <= K:
                    st["visited_fire"].add(z)

        clipped = []
        sim.SimProblem.fire = fire
        try:
            for ep in range(args.n_episodes):
                ep_flag["over"] = ep_flag["over_any"] = False
                out = run_episode(env, wrapped, seed=args.seed_base + j * args.n_episodes + ep, sim=sim)
                assert abs(out["identity_gap"]) < 1e-8
                clipped.append(out["clipped"])
                st["episodes_over_dec"] += ep_flag["over"]
                st["episodes_over"] += ep_flag["over"] or ep_flag["over_any"]
        finally:
            sim.SimProblem.fire = orig_fire
        n = len(clipped)
        m = sum(clipped) / n
        sd = math.sqrt(sum((x - m) ** 2 for x in clipped) / (n - 1))
        res[name] = {
            "episodes": n,
            "decision_epochs": st["epochs"],
            "violations": st["violations"],
            "decision_states_visited": len(st["visited_dec"]),
            "reachable_states_visited": len(st["visited_fire"]),
            "overflow": {
                "epoch_share": st["epochs_over"] / st["epochs"],
                "episode_share": st["episodes_over"] / n,
                # exact one-sided 95% upper bound on P(episode overflows) when none did (Clopper-Pearson, x = 0)
                "episode_share_upper95": (1 - 0.05 ** (1 / n)) if st["episodes_over"] == 0 else None,
                "episodes_at_decision_epochs": st["episodes_over_dec"],
                "epochs": st["epochs_over"],
                "episodes": st["episodes_over"],
                "epoch_share_total_queue": st["epochs_over_total"] / st["epochs"],
                "max_waiting_p_one": st["max_n"][0],
                "max_waiting_p_two": st["max_n"][1],
            },
            "_firing_states_checked": st["fire_states"],
            "_firing_states_over": st["fire_states_over"],
            "_concrete_action_same_case": st["concrete_same_case"],
            "_clipped_check": {"mean": m, "ci_half": 1.96 * sd / math.sqrt(n),
                               "note": "objective (a), wrapper reward; sanity only (C-41 holds the macros)"},
            "_seeds": [args.seed_base + j * n, args.seed_base + (j + 1) * n - 1],
            "_unvisited_decision_states": sorted(dec_K - st["visited_dec"]),
        }

    try:
        commit = subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    seeds = [args.seed_base, args.seed_base + 3 * args.n_episodes - 1]
    out = {
        "_meta": {
            "commit": commit + " (working tree uncommitted)",
            "date": datetime.date.today().isoformat(),
            "checklist": "C-20 (Fig. 2 part)",
            "hypothesis": "H-001",
            "env": "simpn bpmnopt @8776bf0, er_paper/models/fig2_problem.json, H = 200",
            "seeds": seeds,
            "seed_rule": "policy j (FIFO 0, SPT 1, Random 2), episode e: seed_base + j*N + e",
            "objective": "clipped (only in _clipped_check)",
            "script": "experiments/phi_fig2.py",
            "K": K,
            "notes": ("phi from token values (locations, types) only; SimToken.time guarded during every phi "
                      "computation (no read occurred, else the run would have raised); busy statuses matched "
                      "the adapter's own assignment log at every phi, and conversely every recorded assignment "
                      "was seen as a busy token before the next decision epoch; concrete_action(type, onc) was "
                      "resolved for every policy choice and mapped back to the same (type, onc); "
                      "simpn's feasible actions matched phi's "
                      "abstract action set and simpn's level-1 / level-0 states matched s~(phi) / "
                      "(n1, n2, #idle) at every decision epoch. 'violations' counts phis outside the enumerated "
                      "reachable (decision) set: K = 5 enumeration when n1, n2 <= 5, a larger-K enumeration "
                      "otherwise. Overflow = W_1 > 5 or W_2 > 5 (C-01's per-type truncation); "
                      "'epoch_share_total_queue' uses W_1 + W_2 > 5 for reference. 'episodes' counts episodes "
                      "with an overflow at any firing in [0, T*] (T* = first event after 200); "
                      "'episodes_at_decision_epochs' only at decision epochs. 'episode_share_upper95' = exact "
                      "one-sided 95% Clopper-Pearson upper bound on P(an H = 200 episode overflows), per policy "
                      "(not simultaneous over policies), assuming i.i.d. episodes; set only when no episode "
                      "overflowed. Scope: zero overflow means the K = 5 cap would not have changed any sampled "
                      "path of these three policies on [0, T*]; it says nothing about other policies (e.g. "
                      "learned ones) or longer horizons, and is not a bound on the truncation's cost error."),
        },
        "_precision": 4,
        "_format": {f"{p}.overflow.{k}": "pct2" for p in ("FIFO", "SPT", "Random")
                    for k in ("epoch_share", "episode_share", "episode_share_upper95",
                              "epoch_share_total_queue")},
        **res,
    }
    text = json.dumps(out, indent=2)
    print(text)
    if args.out:
        path = args.out if os.path.isabs(args.out) else os.path.join(ROOT, args.out)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
