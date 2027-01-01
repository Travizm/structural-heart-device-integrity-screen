#!/usr/bin/env python3
"""parse_supp_baselines.py — parse the two-arm baseline tables of the eight
randomised supplement SSEDs into evidence/supp_baseline_data.json.

Row shape matches the original-SSED baseline_data.json:
  {label, kind: cont|cat, a:{...}, b:{...}, reported_p?}
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DUMPS = os.path.join(HERE, "evidence", "supp_table_dumps")
OUT = os.path.join(HERE, "evidence", "supp_baseline_data.json")

# tid: pages, label col, arm A col, arm B col, arm n, which table (substring of header to pick)
CFG = {
    "P140031S182": dict(pages=[12, 13], lc=0, a=1, b=2, n=(455, 446), must="Demographics and Baseline"),
    "P140031S085": dict(pages=[13, 14], lc=0, a=1, b=2, n=(496, 454), must="Demographics and Baseline"),
    "P130021S033": dict(pages=[16], lc=1, a=4, b=7, n=(796, 864), must="Demographics and Baseline"),
    "P130021S058": dict(pages=[14], lc=1, a=4, b=7, n=(725, 678), must="Demographics and Baseline"),
    "P100009S028": dict(pages=[13, 14, 15, 16], lc=0, a=1, b=2, n=(302, 312), must="Demographics and Baseline"),
    "P220003S029": dict(pages=[13, 14, 15], lc=0, a=1, b=2, n=(294, 148), must="Demographics and Baseline"),
    "P130009S057": dict(pages=[12, 13], lc=0, a=4, b=13, n=(1011, 1021), must="Demographics"),
    "P130021S002": dict(pages=[14, 15], lc=1, a=16, b=19, n=(394, 401), must="Demographic"),
}

CONT = re.compile(r"^(\d+(?:\.\d+)?)\s*±\s*(\d+(?:\.\d+)?)\s*(?:\((\d+)\))?$")
CAT1 = re.compile(r"^([\d.]+)%\s*\((\d+)\s*/\s*(\d+)\)$")
CAT2 = re.compile(r"^(\d+)\s*/\s*(\d+)\s*(?:\(([\d.]+)%\))?$")
CAT3 = re.compile(r"^\((\d+)\s*/\s*(\d+)\)$")
PNUM = re.compile(r"^[<>]?\s*(0?\.\d+|1(?:\.0+)?)$")


def parse_cell(c):
    s = re.sub(r"\s+", " ", (c or "").strip())
    s2 = s.replace(" ", "")
    if not s2:
        return None
    m = CONT.match(s)
    if m:
        return ("cont", float(m.group(1)), float(m.group(2)), int(m.group(3)) if m.group(3) else None)
    m = CAT1.match(s2)
    if m:
        return ("cat", int(m.group(2)), int(m.group(3)))
    m = CAT2.match(s2)
    if m:
        return ("cat", int(m.group(1)), int(m.group(2)))
    m = CAT3.match(s2)
    if m:
        return ("cat", int(m.group(1)), int(m.group(2)))
    return None


def main():
    out = {}
    for tid, cfg in CFG.items():
        dump = json.load(open(os.path.join(DUMPS, tid + ".json")))
        rows, label_buf = [], ""
        for d in dump:
            if d["page"] not in cfg["pages"]:
                continue
            header = " ".join(" ".join(r) for r in d["header"][:2])
            if cfg["must"].lower() not in header.lower():
                continue
            for row in d["rows"]:
                cells = row
                def get(i):
                    return cells[i] if i < len(cells) else ""
                a = parse_cell(get(cfg["a"]))
                b = parse_cell(get(cfg["b"]))
                lab = " ".join(c for c in cells[: cfg["lc"] + 1] if c).strip()
                if a and b and a[0] == b[0]:
                    full = (label_buf + " " + lab).strip()
                    rec = {"label": full[:70], "kind": a[0]}
                    if a[0] == "cont":
                        rec["a"] = {"mean": a[1], "sd": a[2], "n": a[3]}
                        rec["b"] = {"mean": b[1], "sd": b[2], "n": b[3]}
                    else:
                        rec["a"] = {"x": a[1], "n": a[2]}
                        rec["b"] = {"x": b[1], "n": b[2]}
                    # reported p (last numeric-looking cell after arm columns)
                    for c in cells[cfg["b"] + 1:]:
                        if c and PNUM.match(c.strip()):
                            try:
                                rec["reported_p"] = float(c.strip().replace(">", "").replace("<", ""))
                            except ValueError:
                                pass
                            break
                    rows.append(rec)
                    label_buf = ""
                elif lab:
                    label_buf = (label_buf + " " + lab).strip()[-120:]
        out[tid] = {"n": cfg["n"], "rows": rows}
        print(tid, "rows", len(rows), "| cont", sum(1 for r in rows if r["kind"] == "cont"),
              "| cat", sum(1 for r in rows if r["kind"] == "cat"))
        for r in rows[:5]:
            print("   ", r)
    json.dump(out, open(OUT, "w"), indent=1)
    print("written", OUT)


if __name__ == "__main__":
    main()
