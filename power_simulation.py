#!/usr/bin/env python3
"""power_simulation.py — null calibration and power of the trial-level screen.

Simulates p-values from the null (Uniform) and from a simple tampered
alternative (Beta(a,1), whose mean is 1/(a+1)) to quantify what a k-variable
baseline table can detect at the pre-specified flag rule min(p_D, p_S) < 0.025.
Writes evidence/power_simulation.json and prints a small table.
"""
import json
import math
import os
import random
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "evidence", "power_simulation.json")
ND = NormalDist()
random.seed(42)


def chi2_sf(x, df):
    # upper tail of chi-square, via regularised upper incomplete gamma
    if df == 1:
        return math.erfc(math.sqrt(max(x, 0.0) / 2.0))
    a, x0 = df / 2.0, x / 2.0
    if x0 < a + 1.0:
        ap, summ, delta = a, 1.0 / a, 1.0 / a
        for _ in range(500):
            ap += 1.0
            delta *= x0 / ap
            summ += delta
            if abs(delta) < abs(summ) * 1e-16:
                break
        p_lower = summ * math.exp(-x0 + a * math.log(x0) - math.lgamma(a))
        return max(0.0, min(1.0, 1.0 - p_lower))
    b, c, d, h = x0 + 1.0 - a, 1e300, 1.0 / (x0 + 1.0 - a), 1.0 / (x0 + 1.0 - a)
    for i in range(1, 500):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < 1e-300:
            d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1.0 / d
        h *= d * c
    return math.exp(-x0 + a * math.log(x0) - math.lgamma(a)) * h


def stats(ps):
    k = len(ps)
    eps = 1e-15
    D = sum(ND.inv_cdf(min(max(1.0 - p / 2.0, eps), 1.0 - eps)) ** 2 for p in ps)
    S = sum(ND.inv_cdf(min(max(p, eps), 1.0 - eps)) for p in ps) / math.sqrt(k)
    pd_ = chi2_sf(D, k)
    ps_ = 0.5 * math.erfc(S / math.sqrt(2.0))
    return D, S, pd_, ps_


def draw(n, mean_p):
    # Beta(a,1) has CDF p^a, mean a/(a+1): a = mean_p/(1-mean_p); p = u^(1/a)
    if mean_p >= 0.5:
        return [random.random() for _ in range(n)]
    a = mean_p / (1.0 - mean_p)
    return [random.random() ** (1.0 / a) for _ in range(n)]


def power_at(k, mean_p, reps=2000):
    flagged = 0
    Dsum = 0.0
    for _ in range(reps):
        ps = draw(k, mean_p)
        D, S, pd_, ps_ = stats(ps)
        if min(pd_, ps_) < 0.025:
            flagged += 1
    return flagged / reps


def corpus_power(ks, mean_p, reps=1000):
    any_flag = 0
    pooled = 0
    for _ in range(reps):
        ps = []
        flagged = False
        for k in ks:
            p_i = draw(k, mean_p)
            ps.extend(p_i)
            if not flagged:
                D, S, pd_, ps_ = stats(p_i)
                flagged = min(pd_, ps_) < 0.025
        any_flag += flagged
        Dp = sum(ND.inv_cdf(1.0 - p / 2.0) ** 2 for p in ps)
        pooled += chi2_sf(Dp, len(ps)) < 0.05
    return any_flag / reps, pooled / reps


def main():
    # observed continuous-variable k per trial (reappraised continuous inputs)
    import csv
    from collections import Counter
    rows = list(csv.DictReader(open(os.path.join(HERE, "evidence", "reappraised_cont.csv"))))
    ks = list(Counter(r["study"] for r in rows).values())
    out = {"n_trials": len(ks), "k_values": sorted(ks), "k_total": sum(ks), "sims": 2000}
    # null calibration
    out["null_flag_rate_k22"] = power_at(22, 0.5)
    out["null_flag_rate_k15"] = power_at(15, 0.5)
    out["null_corpus_any_flag"] = corpus_power(ks, 0.5, reps=1000)[0]
    # power by k and mean p
    tab = {}
    for k in (15, 22, 40, 76):
        tab[str(k)] = {str(m): power_at(k, m) for m in (0.45, 0.40, 0.35, 0.30, 0.25)}
    out["power_trial_level"] = tab
    for m in (0.35, 0.30):
        any_f, pooled = corpus_power(ks, m, reps=1000)
        out["corpus_any_flag_mean_%s" % m] = any_f
        out["corpus_pooled_D_mean_%s" % m] = pooled
    json.dump(out, open(OUT, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "k_values"}, indent=1)[:2000])
    print("k values:", sorted(ks))
    print("written", OUT)


if __name__ == "__main__":
    main()
