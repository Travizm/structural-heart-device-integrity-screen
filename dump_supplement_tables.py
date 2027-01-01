#!/usr/bin/env python3
"""dump_supplement_tables.py — pdfplumber table dump for the eight supplement
SSEDs that carry randomised trials."""
import json
import os
import re

import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
SUPP = os.path.join(HERE, "sseds_supp")
OUT = os.path.join(HERE, "evidence", "supp_table_dumps")
os.makedirs(OUT, exist_ok=True)

TRIALS = ["P140031S182", "P140031S085", "P130021S033", "P130021S058",
          "P130021S002", "P130009S057", "P100009S028", "P220003S029"]

for tid in TRIALS:
    fn = os.path.join(SUPP, tid + ".pdf")
    dumps = []
    with pdfplumber.open(fn) as pdf:
        for pno, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            if not re.search(r"baseline|demographic", text, flags=re.I):
                continue
            for t in page.extract_tables():
                rows = [[(c or "").replace("\n", " ").strip() for c in r] for r in t]
                if len(rows) < 5:
                    continue
                dumps.append({"page": pno, "n_rows": len(rows), "header": rows[:3], "rows": rows})
    json.dump(dumps, open(os.path.join(OUT, tid + ".json"), "w"), indent=1)
    print("\n" + "=" * 100)
    print(tid, "| candidate tables:", len(dumps))
    for d in dumps[:12]:
        print("  p%d: rows=%d | header=%s" % (d["page"], d["n_rows"], str(d["header"][:2])[:180]))
