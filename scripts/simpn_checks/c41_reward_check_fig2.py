"""C-41: check experiments/simpn_wrapper.py's reward against simpn's on Fig. 2.

For each policy (FIFO, SPT, Random) and episode, the wrapper's clipped accrual (D-015 objective (a))
must equal the per-case identity sum_c |[s_c, f_c) n [0, H]| (computed from case records only), and
simpn's cost minus the wrapper's to-stop accrual is the stale-count overcharge (>= 0).

Usage:
    python scripts/simpn_checks/c41_reward_check_fig2.py <simpn_dir> [n_episodes] [--out experiments/results/c41_reward_wrapper_fig2.json]
"""
import argparse
import datetime
import json
import math
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from experiments.simpn_wrapper import load_simpn, run_episode  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("simpn_dir")
ap.add_argument("n_episodes", nargs="?", type=int, default=2000)
ap.add_argument("--seed-base", type=int, default=1000)
ap.add_argument("--out", default=None)
args = ap.parse_args()

sim = load_simpn(args.simpn_dir)
with open(sim.fig2_json, encoding="utf-8") as f:
    spec = json.load(f)


def stats(xs):
    n = len(xs)
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    h = 1.96 * sd / math.sqrt(n)
    return {"mean": m, "std": sd, "ci_low": m - h, "ci_high": m + h}


res = {}
policies = (("FIFO", sim.FIFOPolicy()), ("SPT", sim.SPTPolicy(spec)), ("Random", sim.RandomPolicy()))
for j, (name, pol) in enumerate(policies):
    env = sim.SMDPEnv(json_path=sim.fig2_json)
    outs = [run_episode(env, pol, seed=args.seed_base + j * args.n_episodes + ep, sim=sim)
            for ep in range(args.n_episodes)]
    over = [o["simpn"] - o["to_stop"] for o in outs]
    res[name] = {
        "clipped": stats([o["clipped"] for o in outs]),
        "toStop": stats([o["to_stop"] for o in outs]),
        "simpn": stats([o["simpn"] for o in outs]),
        "overcharge": stats(over),
        "overchargeShare": sum(over) / sum(o["simpn"] for o in outs),
        "episodesWithOvercharge": sum(1 for x in over if x > 1e-9),
        "minOvercharge": min(over),
        "maxIdentityGap": max(abs(o["identity_gap"]) for o in outs),
    }

try:
    commit = subprocess.run(["git", "-C", sim.root, "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
except OSError:
    commit = ""

fmt = {}
for name, r in res.items():
    fmt[f"{name}.overchargeShare"] = "pct1"
    fmt[f"{name}.episodesWithOvercharge"] = ",d"
    fmt[f"{name}.maxIdentityGap"] = ".1e"
    fmt[f"{name}.minOvercharge"] = ".1e"

result = {
    "_meta": {
        "date": datetime.date.today().isoformat(),
        "simpn_commit": commit,
        "simpn_branch": "bpmnopt",
        "model": "er_paper/models/fig2_problem.json",
        "objective": "clipped",
        "policies": ["FIFO (solvers.FIFOPolicy)", "SPT (solvers.ShortestProcessingTimePolicy)",
                     "Random (solvers.RandomPolicy)"],
        "seeds": {name: [args.seed_base + j * args.n_episodes, args.seed_base + (j + 1) * args.n_episodes - 1]
                  for j, (name, _) in enumerate(policies)},
        "checklist": "C-41",
        "decision": "D-015",
        "hand_trace": "H = 60, FIFO, seed 1166: at t = 56.7983 a completion leaves a patient waiting; simpn "
                      "charges [56.7983, 58.9037) at n = 3 instead of 2, so its cost exceeds the path integral "
                      "by 2.1054 (24.9588 vs 22.8534); clipped at 60: 21.7136 = per-case identity.",
        "notes": "clipped = wrapper's int_0^200 n du of the real count (D-015 (a)); toStop = same up to the first "
                 "event after 200 (simpn's convention (b)); simpn = simpn's own cost; overcharge = simpn - toStop "
                 "(stale count, C-41). maxIdentityGap = max |clipped - sum_c |[s_c,f_c) n [0,200]||. CI: normal, "
                 "1.96 sd / sqrt(n), per policy over episodes. Disjoint seed ranges per policy.",
    },
    "_format": fmt,
    "_precision": 2,
    "nEpisodesPerPolicy": args.n_episodes,
    "horizon": spec["smdp"]["horizon"],
    **res,
}
print(json.dumps(result, indent=2))
if args.out:
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
