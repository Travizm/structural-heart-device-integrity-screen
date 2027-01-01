#!/usr/bin/env python3
"""make_exclusion_log.py — row-level exclusion log for the canonical screen.

Reads evidence/canonical_rows.json (built by canonical_rows.py) and writes
evidence/exclusion_log.csv: one row per parsed baseline row with its status
(included / excluded) and the reason.
"""
import csv
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")
OUT = os.path.join(EV, "exclusion_log.csv")


def main():
    rows = json.load(open(os.path.join(EV, "canonical_rows.json")))
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["study", "row", "label", "kind", "status", "reason"])
        w.writeheader()
        for r in rows:
            w.writerow({"study": r["study"], "row": r["idx"], "label": r["label"],
                        "kind": r["kind"], "status": r["status"], "reason": r["reason"]})
    print("rows:", len(rows), "excluded:", sum(1 for r in rows if r["status"] == "excluded"),
          "included:", sum(1 for r in rows if r["status"] == "included"))
    print(Counter(r["reason"] for r in rows if r["reason"]))
    print("written", OUT)


if __name__ == "__main__":
    main()
