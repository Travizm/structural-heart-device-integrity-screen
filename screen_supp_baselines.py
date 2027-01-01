#!/usr/bin/env python3
"""screen_supp_baselines.py — run the same baseline screen on the eight
randomised supplement SSEDs (evidence/supp_baseline_data.json)."""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from screen_ssed_baselines import norm_isf, welch_p, chisq_p  # noqa: E402
from integrity_screen import p_two_sided  # noqa: E402

DATA = os.path.join(HERE, "evidence", "supp_baseline_data.json")
OUT = os.path.join(HERE, "evidence", "supp_screen_results.json")

NAMES = {
    "P140031S182": "EARLY TAVR (TAVR vs clinical surveillance)",
    "P140031S085": "PARTNER 3 (TAVR vs SAVR, low risk)",
    "P130021S033": "SURTAVI (TAVR vs SAVR, intermediate risk)",
    "P130021S058": "Evolut Low Risk (TAVR vs SAVR)",
    "P130021S002": "CoreValve High Risk (TAVR vs SAVR)",
    "P130009S057": "PARTNER II Cohort A (SAPIEN XT vs SAVR)",
    "P100009S028": "COAPT (MitraClip + GDMT vs GDMT)",
    "P220003S029": "CLASP II TR (PASCAL + OMT vs OMT)",
}


def run():
    data = json.load(open(DATA))
    res = {}
    for tid, blob in data.items():
        n1d, n2d = blob["n"]
        rows, seen = [], set()
        for r in blob["rows"]:
            label = re.sub(r"^[<>]?\s*0?\.\d+\s+", "", r.get("label", "")).strip()
            key = (label, json.dumps(r.get("a")), json.dumps(r.get("b")))
            if key in seen:
                continue
            seen.add(key)
            a, b = dict(r["a"]), dict(r["b"])
            if r["kind"] == "cont":
                n1 = a.get("n") or n1d
                n2 = b.get("n") or n2d
                p = welch_p(a["mean"], a["sd"], n1, b["mean"], b["sd"], n2)
            else:
                n1 = a.get("n") or n1d
                n2 = b.get("n") or n2d
                if a["x"] == 0 and b["x"] == 0:
                    continue
                p = chisq_p(a["x"], n1, b["x"], n2)
            if p is None or not (0 <= p <= 1):
                continue
            if re.search(r"endpoint|freedom from", label, flags=re.I):
                continue
            if p > 1 - 1e-9:
                continue
            rows.append({"label": label[:70], "kind": r["kind"], "p": p,
                         "reported_p": r.get("reported_p")})
        # dedupe complementary duplicates
        ded, seen_p = [], []
        for row in rows:
            if any(abs(row["p"] - q) < 1e-6 for q in seen_p):
                continue
            seen_p.append(row["p"])
            ded.append(row)
        rows = ded
        k = len(rows)
        if k == 0:
            res[tid] = {"k": 0}
            continue
        z = [norm_isf(row["p"] / 2.0) for row in rows]
        D = sum(v * v for v in z)
        S = sum(norm_isf(1.0 - row["p"]) for row in rows) / math.sqrt(k)
        p_D = p_two_sided("chi2", D, k)
        p_S = 0.5 * math.erfc(S / math.sqrt(2))
        both = [r for r in rows if r.get("reported_p") is not None]
        agree = sum(1 for r in both if abs(r["p"] - r["reported_p"]) <= 0.05
                    or (r["p"] < 0.05) == (r["reported_p"] < 0.05))
        res[tid] = {"k": k, "D": round(D, 2), "p_dissimilarity": float("%.3g" % p_D),
                    "S": round(S, 2), "p_similarity": float("%.3g" % p_S),
                    "n_reported_p": len(both), "agree_with_reported": agree, "rows": rows}
    return res


if __name__ == "__main__":
    res = run()
    print("%-13s %-46s %4s %7s %9s %6s %9s %s" % ("PMA/S", "trial", "k", "D", "p_dis", "S", "p_sim", "match"))
    for tid, r in res.items():
        if not r.get("k"):
            print(tid, "NO ROWS")
            continue
        print("%-13s %-46s %4d %7.1f %9.3g %6.2f %9.3g %d/%d" % (
            tid, NAMES.get(tid, "")[:46], r["k"], r["D"], r["p_dissimilarity"], r["S"],
            r["p_similarity"], r["agree_with_reported"], r["n_reported_p"]))
    json.dump(res, open(OUT, "w"), indent=1)
    print("written", OUT)
