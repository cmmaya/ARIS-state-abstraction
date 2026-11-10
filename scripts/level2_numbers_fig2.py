"""C-23: the Level-2 (approximate) numbers quoted in RESEARCH_BRIEF.md / abstraction_rules.md, recomputed.

  * d_TV(U(2,4), U(3,5)) (R6 check on Fig. 2: P1 vs P2 on phi1): 1 - overlap of the two densities.
  * R5 eps_T bound against exp(mean 10) arrivals: P(service finishes before the next arrival | residual r)
    = e^{-r/10}, Lipschitz constant 1/10, so two residuals within Delta differ by <= Delta/10.
    Worked example (abstraction_rules.md R5 "Check on Fig. 2"; checklist "Verified arithmetic on
    2026-11-06"): r = 1.0 vs 1.4 (same bin at Delta = 0.5) -> e^{-0.1} - e^{-0.14} = 0.035.
    CAVEAT (C-20 Codex review, 2026-11-10; C-42): Delta/10 bounds only this scalar race probability. It is
    NOT a bound on R5's eps_T (the abstract next-state kernel, which also records elapsed-time bins).
    Counterexample, Delta = 0.5: two P1 waiting, o1 serving P1 with elapsed 1.0 vs 1.4 (same bin), o2 idle;
    assign P1 to o2; o1 (residual U(1,3) vs U(0.6,2.6)) completes first (o2 needs >= 4). P(next decision
    state = one P1 waiting, o1 idle, o2's elapsed bin [0.5, 1)) = 0 vs (1/2) int_{0.6}^{1} e^{-r/10} dr
    = 5 (e^{-0.06} - e^{-0.1}) = 0.1846 > 0.05.
  * Abel 2016 Lemma 2 vacuity (abstraction_rules.md "Level 2"): |S_A| eps_T with |S_A| = the R5 bin count
    (scripts/count_states_fig2.py; 18,468 at Delta = 0.5, K = 5) and eps_T = Delta/10.  The split bound's
    transition term 2 gamma |S_A| eps_T / (1-gamma)^3 is at least the trivial range 1/(1-gamma) (rewards
    in [0, 1]) iff 2 gamma |S_A| eps_T >= (1-gamma)^2; the smallest such gamma is recorded. Since the true
    eps_T at Delta = 0.5 is >= 0.1846 > Delta/10 (caveat above), the vacuity holds a fortiori.

Usage:
    python scripts/level2_numbers_fig2.py [--out experiments/results/c23_level2_numbers_fig2.json]
"""
import argparse
import datetime
import json
import math
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from scripts.count_states_fig2 import r5_bins  # noqa: E402


def tv_uniform(a1, b1, a2, b2):
    overlap_len = max(0.0, min(b1, b2) - max(a1, a2))
    overlap_mass = overlap_len * min(1 / (b1 - a1), 1 / (b2 - a2))
    return 1.0 - overlap_mass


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
    # C-42 counterexample to eps_T <= Delta/10 for the full R5 kernel (needs Delta = 0.5: bins [1,1.5), [0.5,1))
    ce_gap = 5 * (math.exp(-0.06) - math.exp(-0.1)) if args.delta == 0.5 else None
    _, _, s_a = r5_bins(args.K, args.delta)
    prod = s_a * eps_t
    # smallest gamma with 2 gamma prod >= (1 - gamma)^2:  gamma^2 - (2 + 2 prod) gamma + 1 = 0
    c = 2 + 2 * prod
    gamma_star = (c - math.sqrt(c * c - 4)) / 2
    gamma_literal = 1 - 1 / prod          # |S_A| eps_T > 1/(1-gamma) iff gamma < this
    sweep = []
    for d in (1.0, 0.5, 0.25, 0.1):
        _, _, s = r5_bins(args.K, d)
        sweep.append({"delta": d, "S_A": s, "eps_T": d / lam_mean, "S_A_times_eps_T": s * d / lam_mean})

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
                      "'kernel_counterexample_gap' (0.1846, C-42) is a pair of states in one bin whose "
                      "probabilities of one abstract next state differ by that much, so eps_T >= 0.1846 at "
                      "Delta = 0.5. Vacuity: computed with eps_T = Delta/10, which is below the true eps_T, so "
                      "the conclusion holds a fortiori. The brief's literal 'S_A eps_T ~ 923 > 1/(1-gamma) for "
                      "every gamma' holds only for gamma < gamma_literal; the claim that holds is that Lemma 2's "
                      "transition term 2 gamma S_A eps_T/(1-gamma)^3 is >= 1/(1-gamma) for every gamma >= "
                      "gamma_vacuous_from (equality at gamma_vacuous_from, strict above)."),
            "S_A_source": "experiments/results/rq1_state_counts_fig2.json: r5_bins.formula_states",
            "delta_sweep": sweep,
        },
        "_precision": 4,
        "_format": {"vacuity.gamma_vacuous_from": ".2e", "vacuity.S_A_times_eps_T": ".1f",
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
        },
        "vacuity": {
            "S_A_times_eps_T": prod,
            "gamma_vacuous_from": gamma_star,
            "gamma_literal": gamma_literal,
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
