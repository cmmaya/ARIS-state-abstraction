"""C-32: empirical check that simpn's Fig. 2 draws behave as C-03's independent innovations.

Code reading (simpn bpmnopt @8776bf0) already shows the structure: every draw comes from Python's
global `random` stream, is taken fresh at the moment it is needed, and is never reused. This script
adds an empirical sanity check on the same code path that the experiments use (SMDPEnv.run_with_policy).

It logs, in draw order within each episode:
  - interarrival draws (bpmnopt_builder.sample_interarrival),
  - patient-type marks (random.choice in the arrival behavior),
  - examination durations with their (oncologist, type) family (make_ptime_sampler),
and each clock-advancing event firing. Each continuous draw x is mapped to u = F(x) with its stated law
(probability integral transform); under C-03's assumptions the u's are i.i.d. U(0,1) in draw order.

Tests: KS per family and pooled; lag-1 correlations (pooled draw order, interarrivals, services,
service after the preceding interarrival, interarrival vs the mark drawn with it); 10x10 chi-square
on consecutive pairs; P1 share. Also records the first arrival time and which events advance the clock.

Usage:
    git clone --branch bpmnopt https://github.com/bpogroup/simpn.git <dir>
    python scripts/simpn_checks/c32_draw_independence_fig2.py <dir> [n_episodes] [--out experiments/results/c32_draw_independence_fig2.json]
"""
import argparse
import datetime
import json
import math
import os
import random as _random
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

ap = argparse.ArgumentParser()
ap.add_argument("simpn_dir")
ap.add_argument("n_episodes", nargs="?", type=int, default=300)
ap.add_argument("--seed-base", type=int, default=1000)
ap.add_argument("--out", default=None)
args = ap.parse_args()

SIMPN = os.path.abspath(args.simpn_dir)
sys.path[:0] = [os.path.join(SIMPN, "er_paper", "code"), SIMPN]
try:
    import sortedcontainers  # noqa: F401
except ImportError:
    sys.path.insert(0, os.path.join(HERE, "_shim"))

import bpmnopt_builder as B              # noqa: E402
from simpn.simulator import SimProblem   # noqa: E402
from smdp_env import SMDPEnv             # noqa: E402
from solvers import FIFOPolicy, RandomPolicy  # noqa: E402

JSON_PATH = os.path.join(SIMPN, "er_paper", "models", "fig2_problem.json")
with open(JSON_PATH, encoding="utf-8") as f:
    SPEC = json.load(f)
IAT_MEAN = SPEC["process"]["start_events"][0]["interarrival_time"]["mean"]
RULES = SPEC["process"]["tasks"][0]["processing_time"]["rules"]
LAWS = {(r["condition"]["resource.id"], r["condition"]["case.type"]): (r["distribution"]["low"], r["distribution"]["high"])
        for r in RULES}

LOG = []  # per episode: list of (kind, family, x, u)


def cdf_a(x):
    return 1.0 - math.exp(-x / IAT_MEAN)


_orig_iat = B.sample_interarrival


def logged_iat(spec):
    x = _orig_iat(spec)
    LOG.append(("A", "A", x, cdf_a(x)))
    return x


_orig_mps = B.make_ptime_sampler


def logged_mps(rules):
    inner = _orig_mps(rules)

    def sampler(resource_val, case_val):
        x = inner(resource_val, case_val)
        fam = (resource_val["id"], case_val["type"])
        lo, hi = LAWS[fam]
        LOG.append(("S", f"{fam[0]}x{fam[1]}", x, (x - lo) / (hi - lo)))
        return x
    return sampler


class RandomProxy:
    """Forwards to the real `random` module; logs `choice` (only the arrival mark uses it in the builder)."""
    def __getattr__(self, name):
        return getattr(_random, name)

    def choice(self, seq):
        v = _random.choice(seq)
        LOG.append(("M", "M", v, None))
        return v


B.sample_interarrival = logged_iat
B.make_ptime_sampler = logged_mps
B.random = RandomProxy()

timed_events = Counter()
first_arrival_times = []
_orig_fire = SimProblem.fire
_state = {"prev": 0.0, "first": None}


def fire(self, binding):
    name = binding[2].get_id()
    if self.clock > _state["prev"] + 1e-12:
        timed_events[name] += 1
    if _state["first"] is None and name.startswith("arrival"):
        _state["first"] = self.clock
    _state["prev"] = self.clock
    _orig_fire(self, binding)


SimProblem.fire = fire

episodes = {}
for j, (pname, pol) in enumerate((("FIFO", FIFOPolicy()), ("Random", RandomPolicy()))):
    eps = []
    for ep in range(args.n_episodes):
        LOG.clear()
        _state.update(prev=0.0, first=None)
        # disjoint seed ranges per policy, so the two samples do not share draws
        SMDPEnv(json_path=JSON_PATH).run_with_policy(pol, seed=args.seed_base + j * args.n_episodes + ep)
        eps.append(list(LOG))
        first_arrival_times.append(_state["first"])
    episodes[pname] = eps
SimProblem.fire = _orig_fire


# ---------- statistics (pure Python) ----------
def ks_uniform(us):
    us = sorted(us)
    n = len(us)
    d = max(max((i + 1) / n - u, u - i / n) for i, u in enumerate(us))
    lam = (math.sqrt(n) + 0.12 + 0.11 / math.sqrt(n)) * d
    p = 2 * sum((-1) ** (k - 1) * math.exp(-2 * k * k * lam * lam) for k in range(1, 101))
    return {"n": n, "D": d, "p": min(1.0, max(0.0, p))}


def corr(pairs):
    n = len(pairs)
    xs, ys = [a for a, _ in pairs], [b for _, b in pairs]
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((a - mx) * (b - my) for a, b in pairs)
    sxx = sum((a - mx) ** 2 for a in xs)
    syy = sum((b - my) ** 2 for b in ys)
    r = sxy / math.sqrt(sxx * syy)
    z = r * math.sqrt(n)
    return {"n": n, "r": r, "p": math.erfc(abs(z) / math.sqrt(2))}


def chi2_pairs(pairs, k=10):
    cnt = Counter((min(k - 1, int(a * k)), min(k - 1, int(b * k))) for a, b in pairs)
    n = len(pairs)
    e = n / (k * k)
    x2 = sum((cnt.get((i, j), 0) - e) ** 2 / e for i in range(k) for j in range(k))
    df = k * k - 1
    # Wilson-Hilferty normal approximation for the chi-square tail
    z = ((x2 / df) ** (1 / 3) - (1 - 2 / (9 * df))) / math.sqrt(2 / (9 * df))
    return {"n": n, "chi2": x2, "df": df, "p": 0.5 * math.erfc(z / math.sqrt(2))}


def analyse(eps):
    out = {}
    cont = [[(k, fam, u) for (k, fam, x, u) in ep if k != "M"] for ep in eps]
    pooled = [u for ep in cont for (_, _, u) in ep]
    out["ksPooled"] = ks_uniform(pooled)
    for fam in ["A"] + [f"{o}x{t}" for (o, t) in LAWS]:
        us = [u for ep in cont for (_, f_, u) in ep if f_ == fam]
        out["ks" + fam.replace("phi", "Phi").replace("x", "X")] = ks_uniform(us)
    out["lagPooled"] = corr([(ep[i][2], ep[i + 1][2]) for ep in cont for i in range(len(ep) - 1)])
    a_seq = [[u for (k, _, u) in ep if k == "A"] for ep in cont]
    s_seq = [[u for (k, _, u) in ep if k == "S"] for ep in cont]
    out["lagArrival"] = corr([(s[i], s[i + 1]) for s in a_seq for i in range(len(s) - 1)])
    out["lagService"] = corr([(s[i], s[i + 1]) for s in s_seq for i in range(len(s) - 1)])
    sa = []
    for ep in cont:
        last_a = None
        for (k, _, u) in ep:
            if k == "A":
                last_a = u
            elif last_a is not None:
                sa.append((last_a, u))
    out["serviceAfterArrival"] = corr(sa)
    am = []  # interarrival drawn in the same firing as the mark (interarrival first, then mark)
    for ep in eps:
        for i in range(len(ep) - 1):
            if ep[i][0] == "A" and ep[i + 1][0] == "M":
                am.append((ep[i][3], 1.0 if ep[i + 1][2] == "P1" else 0.0))
    out["arrivalVsMark"] = corr(am)
    out["chiPairs"] = chi2_pairs([(ep[i][2], ep[i + 1][2]) for ep in cont for i in range(len(ep) - 1)])
    marks = [x for ep in eps for (k, _, x, _) in ep if k == "M"]
    n1 = sum(1 for m in marks if m == "P1")
    z = (n1 - 0.5 * len(marks)) / math.sqrt(0.25 * len(marks))
    out["markShare"] = {"n": len(marks), "pOne": n1 / len(marks), "p": math.erfc(abs(z) / math.sqrt(2))}
    return out


res = {p: analyse(e) for p, e in episodes.items()}
pvals = [v["p"] for r in res.values() for v in r.values()]

try:
    commit = subprocess.run(["git", "-C", SIMPN, "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
except OSError:
    commit = ""

fmt = {}
for p, r in res.items():
    for key, v in r.items():
        for sub in v:
            if sub == "n":
                fmt[f"{p}.{key}.n"] = ",d"
            elif sub in ("p", "D", "r"):
                fmt[f"{p}.{key}.{sub}"] = ".4f"

result = {
    "_meta": {
        "date": datetime.date.today().isoformat(),
        "simpn_commit": commit,
        "simpn_branch": "bpmnopt",
        "model": "er_paper/models/fig2_problem.json",
        "policies": ["FIFO (solvers.FIFOPolicy)", "Random (solvers.RandomPolicy; shares the random stream)"],
        "seeds": {"FIFO": [args.seed_base, args.seed_base + args.n_episodes - 1],
                  "Random": [args.seed_base + args.n_episodes, args.seed_base + 2 * args.n_episodes - 1]},
        "checklist": "C-32",
        "objective": "n/a (draw check, no objective computed)",
        "timed_events": dict(timed_events),
        "notes": "Probability integral transform u = F(x) with the stated laws (Exp(mean 10), U(a,b) per "
                 "oncologist x type). Under C-03 c03:as:dur the u's are i.i.d. U(0,1) in draw order. "
                 "KS: asymptotic Kolmogorov p; correlations: z = r sqrt(n); chi-square: 10x10 grid on "
                 "consecutive pairs, Wilson-Hilferty p. 'arrivalVsMark' pairs the interarrival with the mark "
                 "drawn right after it in the same arrival firing. Seeds: inclusive range per policy, disjoint. "
                 "timed_events: firings at which the clock had advanced (the t = 0 first arrival is not counted).",
    },
    "_format": fmt,
    "_precision": 3,
    "nEpisodesPerPolicy": args.n_episodes,
    **res,
    "nTests": len(pvals),
    "minP": min(pvals),
    "nBelowOnePct": sum(1 for p in pvals if p < 0.01),
    "firstArrivalAtZero": sum(1 for t in first_arrival_times if t == 0),
    "nEpisodesTotal": len(first_arrival_times),
}
result["_format"].update({"minP": ".4f", "nTests": "d", "nBelowOnePct": "d",
                          "firstArrivalAtZero": ",d", "nEpisodesTotal": ",d", "nEpisodesPerPolicy": ",d"})

print(json.dumps(result, indent=2))
if args.out:
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
