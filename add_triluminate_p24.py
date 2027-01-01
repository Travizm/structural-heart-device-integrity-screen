#!/usr/bin/env python3
"""add_triluminate_p24.py — append the P230007 (TRILUMINATE) baseline rows that
continue onto page 24 of the SSED, which has no ruled table for pdfplumber.

The table has three arms (Device, Control, Single-Arm); the screen uses the
first two.
"""
import json
import os
import re

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "evidence/baseline_data.json"

VAL = re.compile(r"(\d+(?:\.\d+)?)\s*[±+]\s*(\d+(?:\.\d+)?)(?:\s*\((\d+)\))?|"
                 r"(\d+(?:\.\d+)?)%\s*\((\d+)/(\d+)\)")


def tokenise(line):
    out = []
    for m in VAL.finditer(line):
        if m.group(1) is not None:
            out.append({"kind": "cont", "mean": float(m.group(1)), "sd": float(m.group(2)),
                        "n": int(m.group(3)) if m.group(3) else None})
        else:
            out.append({"kind": "cat", "x": int(m.group(5)), "n": int(m.group(6))})
    return out


def main():
    d = fitz.open(os.path.join(HERE, "sseds", "P230007.pdf"))
    lines = [l.strip() for l in d[23].get_text().split("\n") if l.strip()]
    rows, buf, label = [], [], None
    for line in lines:
        toks = tokenise(line)
        if toks:
            buf.extend(toks)
            if len(buf) >= 3:
                a, b = buf[0], buf[1]
                if a["kind"] == b["kind"] and label:
                    rec = {"label": label[:80], "kind": a["kind"]}
                    if a["kind"] == "cont":
                        rec["a"] = {"mean": a["mean"], "sd": a["sd"], "n": a["n"]}
                        rec["b"] = {"mean": b["mean"], "sd": b["sd"], "n": b["n"]}
                    else:
                        rec["a"] = {"x": a["x"], "n": a["n"]}
                        rec["b"] = {"x": b["x"], "n": b["n"]}
                    rows.append(rec)
                buf, label = [], None
        else:
            if not re.search(r"PMA P230007|Summary of Safety|^\d+ of \d+$|^PMA", line):
                label = line
    data = json.load(open(OUT))
    have = {(r["label"], str(r.get("a")), str(r.get("b"))) for r in data["P230007"]["rows"]}
    added = 0
    for r in rows:
        key = (r["label"], str(r.get("a")), str(r.get("b")))
        if key not in have:
            data["P230007"]["rows"].append(r)
            added += 1
    json.dump(data, open(OUT, "w"), indent=1)
    print("page-24 rows parsed:", len(rows), "| new added:", added)
    for r in rows:
        print("  ", r)


if __name__ == "__main__":
    main()
