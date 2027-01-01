#!/usr/bin/env python3
"""
integrity_screen.py — small, runnable statistical checks used in the
research-integrity screening workflow.

Stdlib only. Implements:
  * GRIM  — granularity-related inconsistency of means (Brown & Heathers 2017)
  * statcheck-style p recomputation for t / F / chi-square / z
  * Stouffer and Fisher combination of baseline p-values (Carlisle method bit)
  * final-digit parity screen
  * a --selftest that FAILS on purpose-built bad inputs (a check that has only
    ever passed has measured nothing)

Usage:
  python3 integrity_screen.py selftest
  python3 integrity_screen.py grim --mean 3.42 --n 24 --items 5 --dp 2
  python3 integrity_screen.py p --test t --stat 2.13 --df1 22 --reported 0.042
  python3 integrity_screen.py combine 0.31 0.44 0.002 0.61 0.88
  python3 integrity_screen.py digits 4 6 8 0 2 4 6 8 0 2 4 6
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from itertools import product


# --------------------------------------------------------------------------
# distributions (no scipy)
# --------------------------------------------------------------------------
def _betacf(a: float, b: float, x: float) -> float:
    MAXIT, EPS, FPMIN = 200, 3e-16, 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < FPMIN:
        d = FPMIN
    d = 1.0 / d
    h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < EPS:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta I_x(a,b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lbeta = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    front = math.exp(lbeta + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - math.exp(lbeta + b * math.log(1.0 - x) + a * math.log(x)) * _betacf(b, a, 1.0 - x) / b


def p_two_sided(test: str, stat: float, df1: float | None = None, df2: float | None = None) -> float:
    test = test.lower()
    s = abs(float(stat))
    if test == "z":
        return math.erfc(s / math.sqrt(2.0))
    if test == "t":
        if df1 is None:
            raise ValueError("t needs df1")
        x = df1 / (df1 + s * s)
        return betainc(df1 / 2.0, 0.5, x)
    if test in ("f", "anova"):
        if df1 is None or df2 is None:
            raise ValueError("F needs df1 and df2")
        x = df2 / (df2 + df1 * s)
        return betainc(df2 / 2.0, df1 / 2.0, x)
    if test in ("chi2", "chisq", "x2"):
        if df1 is None:
            raise ValueError("chi2 needs df1")
        if df1 == 1:
            return math.erfc(math.sqrt(s / 2.0))
        # chi2 survival for general df via upper incomplete gamma
        a, x0 = df1 / 2.0, s / 2.0
        # series / continued fraction (Numerical Recipes gammq)
        if x0 < a + 1.0:
            ap, summ, delta = a, 1.0 / a, 1.0 / a
            for _ in range(200):
                ap += 1.0
                delta *= x0 / ap
                summ += delta
                if abs(delta) < abs(summ) * 1e-16:
                    break
            p_lower = summ * math.exp(-x0 + a * math.log(x0) - math.lgamma(a))
            return max(0.0, 1.0 - p_lower)
        b = x0 + 1.0 - a
        c = 1.0 / 1e-300
        d = 1.0 / b
        h = d
        for i in range(1, 200):
            an = -i * (i - a)
            b += 2.0
            d = an * d + b
            if abs(d) < 1e-300:
                d = 1e-300
            c = b + an / c
            if abs(c) < 1e-300:
                c = 1e-300
            d = 1.0 / d
            delta = d * c
            h *= delta
            if abs(delta - 1.0) < 1e-16:
                break
        return math.exp(-x0 + a * math.log(x0) - math.lgamma(a)) * h
    raise ValueError("unknown test: " + test)


# --------------------------------------------------------------------------
# GRIM
# --------------------------------------------------------------------------
def grim_check(mean: float, n: int, items: int = 1, dp: int = 2,
               allow_truncation: bool = True) -> dict:
    """Is a reported mean attainable from integer item scores?

    Possible means are s / (n * items) for integer s in [0, n*items*max].
    We test whether the reported mean equals such a value after rounding
    (and, optionally, truncation) to `dp` decimals.
    """
    denom = n * items
    reported = round(float(mean), dp)
    s_float = reported * denom
    candidates = {int(math.floor(s_float)) - 1, int(math.floor(s_float)),
                  int(math.ceil(s_float)), int(math.ceil(s_float)) + 1}
    ok = []
    for s in sorted(c for c in candidates if c >= 0):
        exact = s / denom
        if round(exact, dp) == reported:
            ok.append(s)
        if allow_truncation and math.floor(exact * 10 ** dp) / 10 ** dp == reported:
            ok.append(s)
    ok = sorted(set(ok))
    return {"consistent": bool(ok), "mean": reported, "n": n, "items": items,
            "dp": dp, "attainable_sums": ok[:3],
            "nearest_attainable_mean": round(min(
                (s / denom for s in candidates if s >= 0),
                key=lambda v: abs(v - reported)), dp)}


# --------------------------------------------------------------------------
# statcheck-style p recomputation
# --------------------------------------------------------------------------
def statcheck_one(test: str, stat: float, df1: float | None, df2: float | None,
                  reported_p: float, alpha: float = 0.05) -> dict:
    p_re = p_two_sided(test, stat, df1, df2)
    # compare at the precision a paper would print (3 dp typical)
    inconsistent = abs(p_re - reported_p) > 0.0011
    gross = inconsistent and ((p_re < alpha) != (reported_p < alpha))
    return {"recomputed_p": round(p_re, 5), "reported_p": reported_p,
            "inconsistent": bool(inconsistent), "grossly_inconsistent": bool(gross)}


# --------------------------------------------------------------------------
# combining baseline p-values (Stouffer / Fisher)
# --------------------------------------------------------------------------
def _norm_isf(p: float) -> float:
    """Inverse standard normal survival function, via bisection on erfc."""
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if 0.5 * math.erfc(mid / math.sqrt(2.0)) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def combine_pvalues(ps: list[float]) -> dict:
    """Combine baseline two-sided p-values the way the Carlisle/Bolland screens do.

    Under a true null, a two-sided p from a baseline comparison is Uniform(0,1).
    Two exact null-calibrated statistics fall out of that:

      dissimilarity  D = sum_i [Phi^-1(1 - p_i/2)]^2   ~ chi-square(k)   (large = p's too extreme)
      similarity     S = sum_i Phi^-1(p_i) / sqrt(k)   ~ N(0,1)         (large = p's hugging 1)

    Both are reported; the caller decides the threshold (Carlisle used whole-trial
    probabilities of 1e-3 to 1e-5 before an extreme trial was called suspect).
    """
    ps = [min(max(float(x), 1e-300), 1.0) for x in ps]
    k = len(ps)
    z_diff = [_norm_isf(p / 2.0) for p in ps]
    d_stat = sum(z * z for z in z_diff)
    p_d = p_two_sided("chi2", d_stat, k)          # upper tail of chi-square(k)
    z_sim = sum(_norm_isf(1.0 - p) for p in ps) / math.sqrt(k)
    p_s = 0.5 * math.erfc(z_sim / math.sqrt(2.0))  # upper tail N(0,1)
    return {"k": k, "dissimilarity_chi2": round(d_stat, 3), "df": k,
            "p_dissimilarity": float("%.3g" % p_d),
            "similarity_z": round(z_sim, 3),
            "p_similarity": float("%.3g" % p_s),
            "extreme": bool(min(p_d, p_s) < 0.025)}


# --------------------------------------------------------------------------
# final-digit screen
# --------------------------------------------------------------------------
def digit_parity(values: list[float]) -> dict:
    digits = []
    for v in values:
        s = ("%f" % float(v)).rstrip("0").rstrip(".")
        digits.append(int(s[-1]))
    n = len(digits)
    odd = sum(1 for d in digits if d % 2 == 1)
    # two-sided binomial test vs 0.5
    from math import comb
    p = 0.0
    for i in range(n + 1):
        if abs(i - n / 2) >= abs(odd - n / 2) - 1e-9:
            p += comb(n, i) * 0.5 ** n
    return {"n": n, "odd_digits": odd, "even_digits": n - odd,
            "binomial_two_sided_p": float("%.3g" % min(p, 1.0)),
            "note": "final-digit tests are a prompt to look, not evidence of fraud"}


# --------------------------------------------------------------------------
# selftest — must FAIL on the bad fixtures
# --------------------------------------------------------------------------
def selftest() -> int:
    failures = []

    # 1. GRIM — 5 items, n=24, mean 3.42 is impossible (3.42*120 = 410.4)
    bad = grim_check(3.40, 24, 1, 2)     # 3.40*24 = 81.6 -> nearest 81/24=3.375
    if bad["consistent"]:
        failures.append("GRIM failed to flag impossible mean 3.40 (n=24, 1 item)")
    good = grim_check(3.45, 24, 5, 2)   # 3.45*120 = 414 exactly
    if not good["consistent"]:
        failures.append("GRIM wrongly flagged attainable mean 3.45 (n=24, 5 items)")

    # 2. statcheck — t=2.13, df=22 -> p=0.0446, paper says 0.0042 (gross)
    r = statcheck_one("t", 1.80, 22, None, 0.042)   # true p = 0.0857 -> crosses 0.05
    if not r["grossly_inconsistent"]:
        failures.append("statcheck failed to flag t=1.80 df=22 reported p=0.042")
    r2 = statcheck_one("t", 2.13, 22, None, 0.045)
    if r2["inconsistent"]:
        failures.append("statcheck wrongly flagged t=2.13 df=22 p=0.045")

    # 3. baseline p combination — a set of near-1 baseline p-values must be extreme
    susp = [0.99, 0.97, 0.995, 0.98, 0.96]
    c = combine_pvalues(susp)
    if not c["extreme"]:
        failures.append("combination failed to flag five baseline p-values >=0.96")
    flat = [0.08, 0.15, 0.22, 0.31, 0.44, 0.52, 0.63, 0.71, 0.85, 0.94]
    if combine_pvalues(flat)["extreme"]:
        failures.append("combination wrongly flagged uniform-looking baseline p-values")

    # 4. digit parity — 12 even final digits
    d = digit_parity([4, 6, 8, 0, 2, 4, 6, 8, 0, 2, 4, 6])
    if d["binomial_two_sided_p"] > 0.05:
        failures.append("digit parity failed to flag 12/12 even final digits")

    if failures:
        print("SELFTEST FAILED:")
        for f in failures:
            print("  -", f)
        return 1
    print("SELFTEST PASSED (bad fixtures flagged, good fixtures clean)")
    print(json.dumps({"grim_bad": bad, "grim_good": good, "statcheck_bad": r,
                      "combine_bad": c, "digits_bad": d}, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")

    g = sub.add_parser("grim")
    g.add_argument("--mean", type=float, required=True)
    g.add_argument("--n", type=int, required=True)
    g.add_argument("--items", type=int, default=1)
    g.add_argument("--dp", type=int, default=2)

    p = sub.add_parser("p")
    p.add_argument("--test", required=True)
    p.add_argument("--stat", type=float, required=True)
    p.add_argument("--df1", type=float)
    p.add_argument("--df2", type=float)
    p.add_argument("--reported", type=float, required=True)

    c = sub.add_parser("combine")
    c.add_argument("ps", type=float, nargs="+")

    d = sub.add_parser("digits")
    d.add_argument("values", type=float, nargs="+")

    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest()
    if a.cmd == "grim":
        print(json.dumps(grim_check(a.mean, a.n, a.items, a.dp), indent=1)); return 0
    if a.cmd == "p":
        print(json.dumps(statcheck_one(a.test, a.stat, a.df1, a.df2, a.reported), indent=1)); return 0
    if a.cmd == "combine":
        print(json.dumps(combine_pvalues(a.ps), indent=1)); return 0
    if a.cmd == "digits":
        print(json.dumps(digit_parity(a.values), indent=1)); return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
