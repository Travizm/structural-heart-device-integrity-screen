#!/usr/bin/env python3
"""add_partner_rows.py — add the two PARTNER SSEDs (P100041 Cohort B, P110021
Cohort A) to baseline_data.json.

P110021: line-based parse of the fitz text (label line, v1 line, v2 line, p line).
P100041: pdfplumber text-strategy table (its default line-based table detector
returns nothing because the table has no ruling lines).
"""
import json
import os
import re

import fitz
import pdfplumber

BASE = os.path.dirname(os.path.abspath(__file__))
SSED = os.path.join(BASE, "sseds")
OUT = "evidence/baseline_data.json"

VAL = re.compile(r"^(?:\d+(?:\.\d+)?\s*[±+]\s*\d+(?:\.\d+)?|\d+/\d+\s*\([\d.]+%?\)|\d+\s*\([\d.]+%?\)|\d+(?:\.\d+)?%?\s*\(\d+/\d+\))$")
PVAL = re.compile(r"^[<>]?\s*(0?\.\d+|1(?:\.0+)?)$")


def parse_val_line(line):
    s = line.strip().replace(" ", "")
    m = re.match(r"^(\d+(?:\.\d+)?)[±+](\d+(?:\.\d+)?)$", s)
    if m:
        return {"kind": "cont", "mean": float(m.group(1)), "sd": float(m.group(2))}
    m = re.match(r"^(\d+)/(\d+)\((\d+(?:\.\d+)?)%?\)$", s)
    if m:
        return {"kind": "cat", "x": int(m.group(1)), "n": int(m.group(2))}
    m = re.match(r"^(\d+)\((\d+(?:\.\d+)?)%?\)$", s)
    if m:
        return {"kind": "cat", "x": int(m.group(1)), "n": None}
    m = re.match(r"^(\d+(?:\.\d+)?)%?\((\d+)/(\d+)\)$", s)
    if m:
        return {"kind": "cat", "x": int(m.group(2)), "n": int(m.group(3))}
    return None


def parse_pval(line):
    s = line.strip()
    m = PVAL.match(s)
    if m:
        try:
            return float(m.group(1))
        except ValueError:
            return None
    return None


def p110021_rows():
    d = fitz.open(os.path.join(SSED, "P110021.pdf"))
    lines = [l.strip() for l in d[22].get_text().split("\n") if l.strip()]
    rows, label, i = [], "", 0
    while i < len(lines):
        v1 = parse_val_line(lines[i]) if VAL.match(lines[i].replace(" ", "")) else None
        if v1 and i + 1 < len(lines):
            v2 = parse_val_line(lines[i + 1]) if VAL.match(lines[i + 1].replace(" ", "")) else None
            if v2 and v1["kind"] == v2["kind"]:
                rec = {"label": label.strip()[:80], "kind": v1["kind"]}
                if v1["kind"] == "cont":
                    rec["a"] = {"mean": v1["mean"], "sd": v1["sd"], "n": None}
                    rec["b"] = {"mean": v2["mean"], "sd": v2["sd"], "n": None}
                else:
                    rec["a"] = {"x": v1["x"], "n": v1["n"]}
                    rec["b"] = {"x": v2["x"], "n": v2["n"]}
                if i + 2 < len(lines):
                    p = parse_pval(lines[i + 2])
                    if p is not None:
                        rec["reported_p"] = p
                rows.append(rec)
                i += 2
                label = ""
                continue
        if not VAL.match(lines[i].replace(" ", "")):
            label = (label + " " + lines[i]).strip()
        i += 1
    return rows


def p100041_rows():
    rows = []
    with pdfplumber.open(os.path.join(SSED, "P100041.pdf")) as pdf:
        page = pdf.pages[22]
        tables = page.extract_tables({"vertical_strategy": "text", "horizontal_strategy": "text"})
    for t in tables:
        for r in t:
            cells = [(c or "").replace("\n", " ").strip() for c in r]
            cells = [c for c in cells if c]
            vals = [parse_val_line(c) for c in cells]
            idx = [i for i, v in enumerate(vals) if v]
            if len(idx) < 2:
                continue
            i1, i2 = idx[0], idx[1]
            v1, v2 = vals[i1], vals[i2]
            if v1["kind"] != v2["kind"]:
                continue
            label = " ".join(c for c in cells[:i1]).strip()
            rec = {"label": label[:80], "kind": v1["kind"]}
            if v1["kind"] == "cont":
                rec["a"] = {"mean": v1["mean"], "sd": v1["sd"], "n": None}
                rec["b"] = {"mean": v2["mean"], "sd": v2["sd"], "n": None}
            else:
                rec["a"] = {"x": v1["x"], "n": v1["n"]}
                rec["b"] = {"x": v2["x"], "n": v2["n"]}
            if i2 + 1 < len(vals) and vals[i2 + 1] is None:
                p = parse_pval(cells[i2 + 1])
                if p is not None:
                    rec["reported_p"] = p
            rows.append(rec)
    return rows


data = json.load(open(OUT))
for pma, rows in [("P110021", p110021_rows()), ("P100041", p100041_rows())]:
    data[pma] = {"n": (348, 351) if pma == "P110021" else (179, 179), "rows": rows}
    print(pma, "rows:", len(rows), "| cont:", sum(1 for r in rows if r["kind"] == "cont"),
          "| cat:", sum(1 for r in rows if r["kind"] == "cat"))
    for r in rows[:8]:
        print("   ", r)
json.dump(data, open(OUT, "w"), indent=1)
print("updated", OUT)
