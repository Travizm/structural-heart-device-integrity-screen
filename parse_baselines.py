#!/usr/bin/env python3
"""parse_baselines.py — pull the randomised-arm baseline rows out of the SSED
table dumps (pdfplumber) for the seven cleanly-structured trials.

Writes baseline_data.json: per trial, a list of rows
  {label, kind: cont|cat, a:{...}, b:{...}, reported_p}
It does NOT compute statistics — screen_ssed_baselines.py does that.
"""
import json
import os
import re

DUMPS = "evidence/table_dumps"

CFG = {
    # trial: pages, arm column indexes in the flattened non-empty row, N per arm
    "P100009": dict(pages=[15], n=(184, 95)),
    "P120021": dict(pages=[17, 18], n=(499, 481)),
    "P130009": dict(pages=[26], n=(284, 276)),
    "P180029": dict(pages=[26, 27], n=(607, 305)),
    "P190023": dict(pages=[25, 26], n=(381, 369)),
    "P220003": dict(pages=[19, 20], n=(117, 63)),
    "P230007": dict(pages=[23], n=(175, 175)),
}

CONT_PM = re.compile(r"^(\d+(?:\.\d+)?)[±+](\d+(?:\.\d+)?)(?:\((\d+)\))?$")
CONT_PARENS = re.compile(r"^(\d+(?:\.\d+)?)\((\d+(?:\.\d+)?)\)(?:\((\d+)\))?$")
CAT_NN = re.compile(r"^(\d+)/(\d+)\((\d+(?:\.\d+)?)%\)$")
CAT_PN = re.compile(r"^(\d+(?:\.\d+)?)%\((\d+)/(\d+)\)$")
CAT_N = re.compile(r"^(\d+)\((\d+(?:\.\d+)?)%\)$")


def parse_cell(cell, allow_parens_cont=False):
    c = re.sub(r"\s+", "", cell or "")
    if not c:
        return None
    m = CONT_PM.match(c)
    if m:
        return ("cont", float(m.group(1)), float(m.group(2)), int(m.group(3)) if m.group(3) else None)
    m = CAT_NN.match(c)
    if m:
        return ("cat", int(m.group(1)), int(m.group(2)))
    m = CAT_PN.match(c)
    if m:
        return ("cat", int(m.group(2)), int(m.group(3)))
    m = CAT_N.match(c)
    if m:
        return ("cat", int(m.group(1)), None)
    if allow_parens_cont:
        m = CONT_PARENS.match(c)
        if m:
            return ("cont", float(m.group(1)), float(m.group(2)), int(m.group(3)) if m.group(3) else None)
    return None


def parse_page_rows(rows, allow_parens_cont=False):
    out = []
    for row in rows:
        cells = [c for c in row if c and c.strip()]
        if len(cells) < 3:
            continue
        label = cells[0]
        parsed = [parse_cell(c, allow_parens_cont) for c in cells[1:]]
        parsed = [p for p in parsed if p]
        if len(parsed) < 2:
            continue
        a, b = parsed[0], parsed[1]
        if a[0] != b[0]:
            continue
        rec = {"label": label.strip()[:80], "kind": a[0]}
        if a[0] == "cont":
            rec["a"] = {"mean": a[1], "sd": a[2], "n": a[3]}
            rec["b"] = {"mean": b[1], "sd": b[2], "n": b[3]}
        else:
            rec["a"] = {"x": a[1], "n": a[2]}
            rec["b"] = {"x": b[1], "n": b[2]}
        # optional reported p: last cell that looks like a p-value
        for c in cells[::-1]:
            cc = c.strip().replace(">", "").replace("<", "").replace("=", "")
            if re.fullmatch(r"0?\.\d+", cc) or cc in ("1", "1.0", "0", "1.00"):
                try:
                    rec["reported_p"] = float(cc)
                except ValueError:
                    pass
                break
        out.append(rec)
    return out


def main():
    data = {}
    for pma, cfg in CFG.items():
        dump = json.load(open(os.path.join(DUMPS, pma + ".json")))
        rows = []
        for d in dump:
            if d["page"] in cfg["pages"]:
                rows.extend(parse_page_rows(d["rows"], allow_parens_cont=(pma == "P190023")))
        data[pma] = {"n": cfg["n"], "rows": rows}
        print(pma, "| parsed rows:", len(rows),
              "| cont:", sum(1 for r in rows if r["kind"] == "cont"),
              "| cat:", sum(1 for r in rows if r["kind"] == "cat"))
        for r in rows[:6]:
            print("   ", r)

    json.dump(data, open(os.path.join(os.path.dirname(DUMPS), "baseline_data.json"), "w"), indent=1)
    print("\nwritten baseline_data.json")


if __name__ == "__main__":
    main()
