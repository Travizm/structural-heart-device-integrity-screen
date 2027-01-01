#!/usr/bin/env python3
"""canonical_rows.py — one canonical row set for the naive and reappraised analyses.

Applied to both parsed files (baseline_data.json, supp_baseline_data.json):
  1. drop exact duplicate rows (same label and values)
  2. drop outcome rows (label matches endpoint|freedom from|safety endpoint)
  3. drop rows whose p is not computable (incl. zero events in both arms)
  4. among the remaining rows with p < 1, drop complementary duplicates
     (a second row with the same p to 1e-6 — e.g. Male/Female)
  5. KEEP rows with p = 1 (identical rounded statistics): they contribute 0 to D
     and +1 to df, and enter the rounding-aware reappraised inputs

Writes evidence/canonical_rows.json: [{study, idx, kind, label, p, status, reason}]
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from screen_ssed_baselines import welch_p, chisq_p, clean_label  # noqa: E402

EV = os.path.join(HERE, "evidence")


def build():
    out = []
    for fn in ("baseline_data.json", "supp_baseline_data.json"):
        data = json.load(open(os.path.join(EV, fn)))
        for tid, blob in data.items():
            n1d, n2d = blob["n"]
            seen = set()
            kept_p = []
            for i, r in enumerate(blob["rows"]):
                label = clean_label(r.get("label", ""))
                key = (label, json.dumps(r.get("a")), json.dumps(r.get("b")))
                p = None
                reason = ""
                if key in seen:
                    reason = "duplicate row"
                else:
                    seen.add(key)
                    a, b = dict(r["a"]), dict(r["b"])
                    if r["kind"] == "cont":
                        n1 = a.get("n") or n1d
                        n2 = b.get("n") or n2d
                        p = welch_p(a["mean"], a["sd"], n1, b["mean"], b["sd"], n2)
                    else:
                        n1 = a.get("n") or n1d
                        n2 = b.get("n") or n2d
                        p = chisq_p(a["x"], n1, b["x"], n2)
                    if p is None or not (0 <= p <= 1):
                        reason = "p not computable"
                    elif re.search(r"endpoint|freedom from|safety endpoint", label, flags=re.I):
                        reason = "outcome row"
                    elif p > 1 - 1e-9:
                        reason = ""  # p = 1 kept: D contribution 0, df +1, S-arm excluded
                    elif any(abs(p - q) < 1e-6 for q in kept_p):
                        reason = "complementary duplicate"
                    else:
                        kept_p.append(p)
                out.append({"study": tid, "idx": i, "kind": r["kind"], "label": label[:70],
                            "p": p, "status": "excluded" if reason else "included",
                            "reason": reason})
    return out


def main():
    rows = build()
    inc = [r for r in rows if r["status"] == "included"]
    from collections import Counter
    print("parsed rows:", len(rows), "| included:", len(inc), "| excluded:", len(rows) - len(inc))
    print(Counter(r["reason"] for r in rows if r["reason"]))
    p1 = [r for r in inc if r["p"] is not None and r["p"] > 1 - 1e-9]
    print("included with p=1:", len(p1), "| k for D (all included):", len(inc),
          "| k for S (p<1):", len(inc) - len(p1))
    json.dump(rows, open(os.path.join(EV, "canonical_rows.json"), "w"), indent=1)
    print("written evidence/canonical_rows.json")


if __name__ == "__main__":
    main()
