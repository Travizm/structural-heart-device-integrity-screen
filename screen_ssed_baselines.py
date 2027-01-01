#!/usr/bin/env python3
"""screen_ssed_baselines.py — the pivotal-tier structural-heart screen.

Reads baseline_data.json (parsed from the 14 FDA SSEDs: 9 randomised trials
carry two-arm baseline tables), recomputes a two-sided p-value per baseline
variable, and combines them per trial.

  continuous  Welch t-test from mean, SD, n per arm
  categorical Pearson chi-square on the 2x2 table (no continuity correction)

Per trial two statistics are reported, both calibrated for two-sided p-values
that are Uniform(0,1) under a correct randomisation:

  D = sum_i [Phi^-1(1 - p_i/2)]^2  ~ chi-square(k)   (large = p's too extreme)
  S = sum_i Phi^-1(p_i) / sqrt(k)  ~ N(0,1)         (large = p's hugging 1)

This mirrors the null calibration described in the screening skill; it is NOT
Carlisle's exact Stouffer-Fisher implementation and no threshold is asserted.
"""
import json
import math
import os
import re
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = "evidence/baseline_data.json"

TRIAL_NAMES = {
    "P100009": "EVEREST II RCT (MitraClip vs surgery)",
    "P100041": "PARTNER I Cohort B (SAPIEN vs standard therapy)",
    "P110021": "PARTNER I Cohort A (SAPIEN vs surgical AVR)",
    "P120021": "RESPECT (Amplatzer PFO occluder vs medical therapy)",
    "P130009": "PARTNER II Cohort B (SAPIEN XT vs SAPIEN)",
    "P180029": "REPRISE III (Lotus vs CoreValve)",
    "P190023": "PORTICO RCT (Portico vs commercially available valve)",
    "P220003": "CLASP IID (PASCAL vs MitraClip)",
    "P230007": "TRILUMINATE Pivotal (TriClip vs OMT)",
}


def norm_isf(p):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if 0.5 * math.erfc(mid / math.sqrt(2)) > p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def chi2_sf_1df(x):
    return math.erfc(math.sqrt(max(x, 0.0) / 2.0))


def welch_p(m1, s1, n1, m2, s2, n2):
    if min(n1, n2) < 2 or s1 <= 0 or s2 <= 0:
        return None
    se2 = s1 * s1 / n1 + s2 * s2 / n2
    t = (m1 - m2) / math.sqrt(se2)
    df = se2 * se2 / ((s1 * s1 / n1) ** 2 / (n1 - 1) + (s2 * s2 / n2) ** 2 / (n2 - 1))
    # two-sided p from t via incomplete beta (same routine as integrity_screen.py)
    import sys
    sys.path.insert(0, HERE)
    from integrity_screen import p_two_sided
    try:
        return p_two_sided("t", t, df)
    except Exception:
        return None


def chisq_p(x1, n1, x2, n2):
    if min(n1, n2) < 2:
        return None
    a, b = x1, n1 - x1
    c, d = x2, n2 - x2
    n = a + b + c + d
    den = (a + b) * (c + d) * (a + c) * (b + d)
    if den == 0:
        return None
    chi2 = n * (a * d - b * c) ** 2 / den
    return chi2_sf_1df(chi2)


def clean_label(s):
    return re.sub(r"^[<>]?\s*0?\.\d+\s+", "", s).strip()


def screen():
    data = json.load(open(DATA))
    results = {}
    for pma, blob in data.items():
        n1_default, n2_default = blob["n"]
        rows = []
        seen = set()
        for r in blob["rows"]:
            label = clean_label(r.get("label", ""))
            key = (label, json.dumps(r.get("a")), json.dumps(r.get("b")))
            if key in seen:
                continue
            seen.add(key)
            a, b = dict(r["a"]), dict(r["b"])
            if r["kind"] == "cont":
                n1 = a.get("n") or n1_default
                n2 = b.get("n") or n2_default
                p = welch_p(a["mean"], a["sd"], n1, b["mean"], b["sd"], n2)
            else:
                n1 = a.get("n") or n1_default
                n2 = b.get("n") or n2_default
                p = chisq_p(a["x"], n1, b["x"], n2)
            if p is None or not (0 <= p <= 1):
                continue
            if re.search(r"endpoint|freedom from|safety endpoint", label, flags=re.I):
                continue
            # uninformative rows: no events in either arm
            if r["kind"] == "cat" and a["x"] == 0 and b["x"] == 0:
                continue
            # exact p = 1 (identical rounded means / identical counts) is a
            # rounding or discreteness artefact, not evidence of anything;
            # the rounding-aware methods (reappraised) handle it properly
            if p > 1 - 1e-9:
                continue
            rows.append({"label": label[:70], "kind": r["kind"], "p": p,
                         "reported_p": r.get("reported_p")})
        # drop complementary duplicates (e.g. Male/Female, risk strata that sum to N):
        # they carry the same p-value twice
        dedup, seen_p = [], []
        for row in rows:
            if any(abs(row["p"] - q) < 1e-6 for q in seen_p):
                continue
            seen_p.append(row["p"])
            dedup.append(row)
        rows = dedup
        k = len(rows)
        if k == 0:
            results[pma] = {"k": 0}
            continue
        z = [norm_isf(r["p"] / 2.0) for r in rows]
        D = sum(v * v for v in z)
        S = sum(norm_isf(1.0 - r["p"]) for r in rows) / math.sqrt(k)
        # chi-square upper tail
        import sys
        sys.path.insert(0, HERE)
        from integrity_screen import p_two_sided
        p_D = p_two_sided("chi2", D, k)
        p_S = 0.5 * math.erfc(S / math.sqrt(2))
        # agreement with the reported p where both exist
        both = [r for r in rows if r.get("reported_p") is not None]
        agree = [1 for r in both if abs(r["p"] - r["reported_p"]) <= 0.05
                 or (r["p"] < 0.05) == (r["reported_p"] < 0.05)]
        results[pma] = {"k": k, "D": round(D, 2), "p_dissimilarity": float("%.3g" % p_D),
                        "S": round(S, 2), "p_similarity": float("%.3g" % p_S),
                        "n_reported_p": len(both), "agree_with_reported": len(agree),
                        "rows": rows}
    return results


if __name__ == "__main__":
    res = screen()
    print("%-9s %-52s %4s %7s %9s %7s %9s %s" % ("PMA", "trial", "k", "D", "p_dis", "S", "p_sim", "match reported"))
    for pma, r in res.items():
        if not r.get("k"):
            print(pma, TRIAL_NAMES.get(pma, ""), "NO ROWS")
            continue
        print("%-9s %-52s %4d %7.1f %9.3g %7.2f %9.3g %d/%d" % (
            pma, TRIAL_NAMES.get(pma, "")[:52], r["k"], r["D"], r["p_dissimilarity"],
            r["S"], r["p_similarity"], r["agree_with_reported"], r["n_reported_p"]))
    out = os.path.join(HERE, "evidence", "ssed_screen_results.json")
    json.dump(res, open(out, "w"), indent=1)
    print("\nwritten", out)
