"""C-23: the Level-2 (approximate) numbers quoted in RESEARCH_BRIEF.md / abstraction_rules.md, recomputed.

  * d_TV(U(2,4), U(3,5)) (R6 check on Fig. 2: P1 vs P2 on phi1): 1 - overlap of the two densities.
  * R5 eps_T bound against exp(mean 10) arrivals: P(service finishes before the next arrival | residual r)
    = e^{-r/10}, Lipschitz constant 1/10, so two residuals within Delta differ by <= Delta/10.
    Worked example (abstraction_rules.md R5 "Check on Fig. 2"; checklist "Verified arithmetic on
    2026-11-06"): r = 1.0 vs 1.4 (same bin at Delta = 0.5) -> e^{-0.1} - e^{-0.14} = 0.035.
    CAVEAT (C-20 Codex review, 2026-11-10; C-43): Delta/10 bounds only this scalar race probability. It is
    NOT a bound on R5's eps_T (the abstract next-state kernel, which also records elapsed-time bins).
    Counterexample, Delta = 0.5: two P1 waiting, o1 serving P1 with elapsed 1.0 vs 1.4 (same bin), o2 idle;
    assign P1 to o2; o1 (residual U(1,3) vs U(0.6,2.6)) completes first (o2 needs >= 4). P(next decision
    state = one P1 waiting, o1 idle, o2's elapsed bin [0.5, 1)) = 0 vs (1/2) int_{0.6}^{1} e^{-r/10} dr
    = 5 (e^{-0.06} - e^{-0.1}) = 0.1846 > 0.05.
  * Abel 2016 Lemma 2 vacuity (abstraction_rules.md "Level 2"): |S_A| eps_T with |S_A| = the R5 bin count
    (scripts/count_states_fig2.py; 18,468 at Delta = 0.5, K = 5) and eps_T = Delta/10.  The split bound's
    transition term 2 gamma |S_A| eps_T / (1-gamma)^3 is at least the trivial range 1/(1-gamma) (rewards
    in [0, 1]) iff 2 gamma |S_A| eps_T >= (1-gamma)^2; the smallest such gamma is recorded, with the valid
    lower bound below (and, for traceability, with Delta/10).
  * C-43 valid lower bound (pair B): o2 serving P1 (U(4,6)) with elapsed 6-2D vs 6-D-eta (same bin), o1 idle,
    two P1 waiting, assign P1 to o1: o2 completes first (o1 needs >= 2); P(next state = one P1 waiting, o1
    serving P1 in bin [0, D), o2 idle) = (5/D)(1-e^{-D/10}) vs (10/D)(1-e^{-D/10}) as eta -> 0. So
    sup eps_T >= (5/D)(1-e^{-D/10}) for D <= 1 with 6/D integer: 0.488 at D = 0.5, -> 1/2 as D -> 0.
    Both pairs are checked by a ground-model Monte Carlo (next_r5_state).

Usage:
    python scripts/level2_numbers_fig2.py [--out experiments/results/c23_level2_numbers_fig2.json]
"""
import argparse
import datetime
import json
import math
import os
import random
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from scripts.count_states_fig2 import r5_bins  # noqa: E402


def tv_uniform(a1, b1, a2, b2):
    overlap_len = max(0.0, min(b1, b2) - max(a1, a2))
    overlap_mass = overlap_len * min(1 / (b1 - a1), 1 / (b2 - a2))
    return 1.0 - overlap_mass


# ---------------------------------------------------------------- C-43: R5 kernel, ground Monte Carlo
SUPPORT = {(0, 1): (2.0, 4.0), (0, 2): (3.0, 5.0), (1, 1): (4.0, 6.0), (1, 2): (5.0, 7.0)}


def r5_lower_bound(delta, mean=10.0):
    """sup eps_T >= 5 (1 - e^{-Delta/10}) / Delta for Delta <= 1 with 6/Delta integer (C-43 pair B)."""
    return (mean / 2) * (1 - math.exp(-delta / mean)) / delta


def next_r5_state(rng, queue, busy, delta, K=5, mean=10.0):
    """One SMDP step of the ground Fig. 2 model after an action, run to the next decision epoch.

    queue: list of waiting types; busy: {o: (type, elapsed)} for busy oncologists (elapsed 0 = just assigned).
    Durations U(a, c) conditioned on exceeding the elapsed time; exp(mean) arrivals, type 1/2 w.p. 1/2,
    lost if W_k >= K. Returns the R5 abstract state (n1, n2, s_o1, s_o2), s_o = 'idle' or (type, bin).
    """
    n = [queue.count(1), queue.count(2)]
    res = {}
    for o, (k, e) in busy.items():
        a, c = SUPPORT[(o, k)]
        res[o] = rng.uniform(max(a, e), c) - e
    el = {o: e for o, (k, e) in busy.items()}
    typ = {o: k for o, (k, e) in busy.items()}
    t = 0.0
    while True:
        t_arr = t + rng.expovariate(1 / mean)
        o_next = min(res, key=res.get) if res else None
        if o_next is not None and res[o_next] + 0.0 <= t_arr - t:
            dt = res[o_next]
            t += dt
            for o in res:
                res[o] -= dt
                el[o] += dt
            del res[o_next], el[o_next], typ[o_next]
            if n[0] + n[1] >= 1:                       # completion with a waiting patient: Mom
                break
        else:
            dt = t_arr - t
            t = t_arr
            for o in res:
                res[o] -= dt
                el[o] += dt
            k = 1 if rng.random() < 0.5 else 2
            if n[k - 1] < K:
                n[k - 1] += 1
            if len(res) < 2 and n[0] + n[1] >= 1:      # arrival finds an idle oncologist: Mom
                break
    s = []
    for o in (0, 1):
        s.append("idle" if o not in typ else (typ[o], int(math.floor(el[o] / delta + 1e-12))))
    return (n[0], n[1], s[0], s[1])


def mc_pair(rng, N, before_a, before_b, target, delta):
    """Estimate P(target | s_a, action) and P(target | s_b, action) by N runs each."""
    out = []
    for q, busy in (before_a, before_b):
        hits = sum(next_r5_state(rng, list(q), dict(busy), delta) == target for _ in range(N))
        p = hits / N
        out.append((p, math.sqrt(p * (1 - p) / N)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--K", type=int, default=5)
    ap.add_argument("--delta", type=float, default=0.5)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.K < 1 or not (math.isfinite(args.delta) and args.delta > 0):
        ap.error("need K >= 1 and a finite delta > 0")
    lam_mean = 10.0

    d_tv = tv_uniform(2, 4, 3, 5)
    eps_t = args.delta / lam_mean
    r_lo, r_hi = 1.0, 1.4
    p_lo, p_hi = math.exp(-r_lo / lam_mean), math.exp(-r_hi / lam_mean)
    gap = p_lo - p_hi
    assert gap <= eps_t
    # C-43 counterexample to eps_T <= Delta/10 for the full R5 kernel (needs Delta = 0.5: bins [1,1.5), [0.5,1))
    ce_gap = 5 * (math.exp(-0.06) - math.exp(-0.1)) if args.delta == 0.5 else None
    _, _, s_a = r5_bins(args.K, args.delta)
    prod = s_a * eps_t
    # smallest gamma with 2 gamma prod >= (1 - gamma)^2:  gamma^2 - (2 + 2 prod) gamma + 1 = 0
    c = 2 + 2 * prod
    gamma_star = (c - math.sqrt(c * c - 4)) / 2
    gamma_literal = 1 - 1 / prod          # |S_A| eps_T > 1/(1-gamma) iff gamma < this
    # C-43 pair B: valid lower bound on sup eps_T (needs Delta <= 1 and 6/Delta integer)
    aligned = args.delta <= 1 and abs(6 / args.delta - round(6 / args.delta)) < 1e-9
    eps_lo = r5_lower_bound(args.delta, lam_mean) if aligned else None
    prod_lo = s_a * eps_lo if aligned else None
    gamma_star_lo = None
    if aligned:
        c2 = 2 + 2 * prod_lo
        gamma_star_lo = (c2 - math.sqrt(c2 * c2 - 4)) / 2
    # Monte Carlo check of both counterexample pairs on the ground model (fixed seed)
    rng = random.Random(43)
    N = 200000
    mc = {}
    if args.delta == 0.5:
        (pa1, sa1), (pa2, sa2) = mc_pair(rng, N, ([1], {0: (1, 1.0), 1: (1, 0.0)}),
                                         ([1], {0: (1, 1.4), 1: (1, 0.0)}), (1, 0, "idle", (1, 1)), args.delta)
        assert pa1 == 0 and abs(pa2 - ce_gap) < 4 * sa2
        mc["pair_A"] = {"p_elapsed_1_0": pa1, "p_elapsed_1_4": pa2, "se": sa2, "analytic_gap": ce_gap}
    if aligned:
        e_lo, e_hi = 6 - 2 * args.delta, 6 - args.delta - 1e-9
        (pb1, sb1), (pb2, sb2) = mc_pair(rng, N, ([1], {0: (1, 0.0), 1: (1, e_lo)}),
                                         ([1], {0: (1, 0.0), 1: (1, e_hi)}), (1, 0, (1, 0), "idle"), args.delta)
        a1 = (lam_mean / (2 * args.delta)) * (1 - math.exp(-args.delta / lam_mean))
        assert abs(pb1 - a1) < 4 * sb1 and abs(pb2 - 2 * a1) < 4 * sb2
        mc["pair_B"] = {"elapsed_low": e_lo, "elapsed_high": e_hi, "p_low": pb1, "se_low": sb1,
                        "p_high": pb2, "se_high": sb2, "analytic_low": a1, "analytic_high": 2 * a1}
    mc["N_per_state"] = N
    mc["seed"] = 43
    sweep = []
    for d in (1.0, 0.5, 0.25, 0.1):
        _, _, s = r5_bins(args.K, d)
        lo = r5_lower_bound(d, lam_mean)
        sweep.append({"delta": d, "S_A": s, "race_bound": d / lam_mean, "S_A_times_race_bound": s * d / lam_mean,
                      "eps_T_lower_bound": lo, "S_A_times_eps_T_lower_bound": s * lo})

    try:
        commit = subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    res = {
        "_meta": {
            "commit": commit + " (working tree uncommitted)",
            "date": datetime.date.today().isoformat(),
            "checklist": "C-23",
            "hypothesis": "H-003",
            "env": "BPMN+OPT Fig. 2 parameters (C-14; abstraction_rules.md 'Model parameters')",
            "script": "scripts/level2_numbers_fig2.py",
            "K": args.K,
            "objective": "none (model constants and bound arithmetic)",
            "notes": ("|S_A| = 18,468 is cited from rq1_state_counts_fig2.json (r5_bins.formula_states), not "
                      "repeated here as a macro. Gap 0.035 traced to abstraction_rules.md R5 'Check on Fig. 2' "
                      "and research/checklist.md 'Verified arithmetic on 2026-11-06' (r = 1.0 vs 1.4, two "
                      "residuals in one Delta = 0.5 bin). 'race_bound' = Delta/10 bounds only the scalar race "
                      "probability e^{-r/10}; it is NOT a valid eps_T for R5's abstract kernel: "
                      "'kernel_counterexample_gap' (0.1846, C-43) is a pair of states in one bin whose "
                      "probabilities of one abstract next state differ by that much (pair A). 'eps_T_lower_bound' "
                      "(pair B, C-43): o2 serving P1 (U(4,6)) with elapsed 6-2D vs 6-D-eta (one bin), o1 idle, "
                      "two P1 waiting, assign P1 to o1; P(next state = one P1 waiting, o1 serving P1 in bin "
                      "[0, D), o2 idle) = (5/D)(1-e^{-D/10}) vs (10/D)(1-e^{-D/10}) as eta -> 0, so "
                      "sup eps_T >= (5/D)(1-e^{-D/10}) (0.488 at D = 0.5; -> 1/2 as D -> 0; valid for D <= 1 "
                      "with 6/D integer). eps_T does not shrink with D. Both pairs checked by ground Monte Carlo "
                      "(mc_check). Vacuity: 'gamma_vacuous_from' = smallest gamma with 2 gamma S_A eps_T >= "
                      "(1-gamma)^2 using the valid lower bound (the Lemma 2 transition term is >= 1/(1-gamma) "
                      "from there on, equality at the threshold); '..._race_bound' entries use the invalid "
                      "D/10 and are kept for traceability. The brief's literal 'S_A eps_T ~ 923 > 1/(1-gamma) "
                      "for every gamma' holds only for gamma < gamma_literal."),
            "S_A_source": "experiments/results/rq1_state_counts_fig2.json: r5_bins.formula_states",
            "delta_sweep": sweep,
            "mc_check": mc,
        },
        "_precision": 4,
        "_format": {"vacuity.gamma_vacuous_from": ".2e", "vacuity.gamma_vacuous_from_race_bound": ".2e",
                    "vacuity.S_A_times_race_bound": ".1f", "vacuity.S_A_times_eps_T_lower_bound": ",.0f",
                    "r5_eps_T.eps_T_lower_bound": ".3f", "r5_eps_T.eps_T_lower_bound_limit": ".1f",
                    "vacuity.gamma_literal": ".5f", "r5_eps_T.example_gap": ".3f", "r5_eps_T.kernel_counterexample_gap": ".3f",
                    "r6_tv.d_tv_phi_one_p_one_p_two": ".1f"},
        "r6_tv": {"d_tv_phi_one_p_one_p_two": d_tv},
        "r5_eps_T": {
            "_delta": args.delta,            # macro lives in rq1_state_counts_fig2.json (r5_bins.delta)
            "_arrival_mean": lam_mean,
            "race_bound": eps_t,
            "example_r_low": r_lo,
            "example_r_high": r_hi,
            "example_p_low": p_lo,
            "example_p_high": p_hi,
            "example_gap": gap,
            "kernel_counterexample_gap": ce_gap,
            "eps_T_lower_bound": eps_lo,
            "eps_T_lower_bound_limit": lam_mean / (2 * lam_mean),
        },
        "vacuity": {
            "S_A_times_race_bound": prod,
            "gamma_vacuous_from_race_bound": gamma_star,
            "gamma_literal": gamma_literal,
            "S_A_times_eps_T_lower_bound": prod_lo,
            "gamma_vacuous_from": gamma_star_lo,
        },
    }
    text = json.dumps(res, indent=2)
    print(text)
    if args.out:
        path = args.out if os.path.isabs(args.out) else os.path.join(ROOT, args.out)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
