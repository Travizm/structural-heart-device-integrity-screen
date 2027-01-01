#!/usr/bin/env python3
"""build_reappraised_inputs.py — reshape the parsed baseline data of the 17
randomised trials (9 original SSEDs + 8 supplement SSEDs) into the two data
frames reappraised::load_clean() expects.

Outputs (evidence/):
  reappraised_cont.csv     study,var,n1,n2,n3,n4,m1,m2,m3,m4,s1,s2,s3,s4,p
  reappraised_cat_all.csv  study,var,level,recode,levels_no,group,n1,n2,n3,N1,N2,N3,p,stat
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")

cont_rows, cat_rows = [], []

# canonical row set: same inclusion rule as the naive screen (see canonical_rows.py)
CANON = {(r["study"], r["idx"]) for r in json.load(open(os.path.join(EV, "canonical_rows.json")))
         if r["status"] == "included"}


def add_trial(tid, blob):
    seen = [{}]
    for i, r in enumerate(blob["rows"]):
        if (tid, i) not in CANON:
            continue
        label = r.get("label", "").strip().replace(",", ";")[:70] or "var"
        if r["kind"] == "cont":
            a, b = r["a"], r["b"]
            d1, d2 = blob["n"]
            cont_rows.append({
                "study": tid, "var": label, "n1": a.get("n") or d1, "n2": b.get("n") or d2,
                "n3": "", "n4": "", "m1": a["mean"], "m2": b["mean"], "m3": "", "m4": "",
                "s1": a["sd"], "s2": b["sd"], "s3": "", "s4": "",
                "p": r.get("reported_p", ""),
            })
        else:
            a, b = r["a"], r["b"]
            n1 = a.get("n") or blob["n"][0]
            n2 = b.get("n") or blob["n"][1]
            x1, x2 = a["x"], b["x"]
            if not n1 or not n2 or n1 <= 0 or n2 <= 0:
                continue
            # load_clean(cat_all) requires a unique var label per study: a repeated
            # label (e.g. two "0"/"1" category rows, or a blank label) breaks the
            # complete-sequence-of-levels check
            seen[0][label] = seen[0].get(label, 0) + 1
            if seen[0][label] > 1:
                label = "%s #%d" % (label, seen[0][label])
            for level, c1, c2 in ((2, x1, x2), (1, n1 - x1, n2 - x2)):
                cat_rows.append({
                    "study": tid, "var": label, "level": level, "recode": level,
                    "levels_no": 2, "group": 2, "n1": c1, "n2": c2, "n3": "",
                    "N1": n1, "N2": n2, "N3": "",
                    "p": ("" if r.get("reported_p") is None else r.get("reported_p")),
                    "stat": "Chisq",
                })


orig = json.load(open(os.path.join(EV, "baseline_data.json")))
supp = json.load(open(os.path.join(EV, "supp_baseline_data.json")))
for tid, blob in orig.items():
    add_trial(tid, blob)
for tid, blob in supp.items():
    add_trial(tid, blob)

with open(os.path.join(EV, "reappraised_cont.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["study", "var", "n1", "n2", "n3", "n4", "m1", "m2",
                                       "m3", "m4", "s1", "s2", "s3", "s4", "p"])
    w.writeheader()
    w.writerows(cont_rows)
with open(os.path.join(EV, "reappraised_cat_all.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["study", "var", "level", "recode", "levels_no", "group",
                                       "n1", "n2", "n3", "N1", "N2", "N3", "p", "stat"])
    w.writeheader()
    w.writerows(cat_rows)

print("continuous rows:", len(cont_rows), "| trials:", len({r['study'] for r in cont_rows}))
print("categorical rows:", len(cat_rows), "| trials:", len({r['study'] for r in cat_rows}))
print("written reappraised_cont.csv and reappraised_cat_all.csv")
