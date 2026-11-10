"""C-41 probe: does simpn's Fig. 2 reward charge patients who have already finished?

`SMDPEnv.step` takes n_before = count_patients_in_system() before the action, then drains same-time
firings (`_fire_pending`), then charges the first interval at n_before. count_patients_in_system()
counts every flow, including `done`. When an Examination completes while a patient waits, the decision
is offered before the `complete` end event fires, so the finished patient is still in `done` at
n_before; the drain removes it, but the next interval is charged with it.

The probe counts such steps and the extra cost (n_before - n_after_drain) x (first interval, clipped
at H = 200), relative to simpn's total cost. Exploratory; not a results JSON.

Usage:
    python scripts/simpn_checks/c41_stale_count_probe_fig2.py <simpn_dir> [n_episodes]
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.abspath(sys.argv[1])
N = int(sys.argv[2]) if len(sys.argv) > 2 else 500
sys.path[:0] = [os.path.join(S, "er_paper", "code"), S]
try:
    import sortedcontainers  # noqa: F401
except ImportError:
    sys.path.insert(0, os.path.join(HERE, "_shim"))

from simpn.simulator import SimProblem      # noqa: E402
from smdp_env import SMDPEnv                # noqa: E402
from solvers import FIFOPolicy, RandomPolicy  # noqa: E402

J = os.path.join(S, "er_paper", "models", "fig2_problem.json")
H = 200.0
acc = {"extra": 0.0, "steps": 0, "stale": 0}

_adv = SMDPEnv._advance_to_decision_epoch_with_cost


def adv(self, t_start=None, n_start=None):
    if n_start is not None:
        acc["steps"] += 1
        d = n_start - self.model.count_patients_in_system()
        if d:
            acc["stale"] += 1
            acc["pending"] = (d, t_start)
    return _adv(self, t_start, n_start)


_fire = SimProblem.fire


def fire(self, binding):
    p = acc.pop("pending", None)
    if p and p[1] < H:  # first firing of the advance = end of the first charged interval
        acc["extra"] += p[0] * (min(self.clock, H) - p[1])
    _fire(self, binding)


SMDPEnv._advance_to_decision_epoch_with_cost = adv
SimProblem.fire = fire

for name, pol in (("FIFO", FIFOPolicy()), ("Random", RandomPolicy())):
    acc.update(extra=0.0, steps=0, stale=0)
    tot = 0.0
    for ep in range(N):
        r, _ = SMDPEnv(json_path=J).run_with_policy(pol, seed=1000 + ep)
        tot += -r
    print(f"{name}: episodes {N}, non-immediate steps {acc['steps']}, with a finished patient counted "
          f"{acc['stale']}, mean simpn cost {tot / N:.2f}, mean overcharge {acc['extra'] / N:.2f} "
          f"({acc['extra'] / tot:.2%})")
