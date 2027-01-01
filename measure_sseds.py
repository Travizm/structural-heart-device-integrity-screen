#!/usr/bin/env python3
"""measure_sseds.py — measure the pivotal-tier corpus (FDA SSEDs) already fetched.

Reads sseds/*.pdf, writes sseds/manifest.json with page count, characters and
token count (tiktoken o200k_base) per document, and prints the totals.
"""
import json
import os

import fitz
import tiktoken

HERE = os.path.dirname(os.path.abspath(__file__))
SSED_DIR = os.path.join(HERE, "sseds")
NAMES = {
    "P100041": "Edwards SAPIEN", "P110021": "Edwards SAPIEN (2012)", "P130021": "Medtronic CoreValve",
    "P130009": "Edwards SAPIEN XT", "P140031": "Edwards SAPIEN 3", "P180029": "Boston Scientific LOTUS Edge",
    "P190023": "Abbott Portico/Navitor", "P250024": "JenaValve Trilogy", "P100009": "Abbott MitraClip",
    "P220003": "Edwards PASCAL", "P230007": "Abbott TriClip", "P120021": "Abbott Amplatzer PFO Occluder",
    "P050006": "Gore HELEX septal occluder", "P000049": "NMT CardioSEAL",
}
enc = tiktoken.get_encoding("o200k_base")
rows = []
for fn in sorted(os.listdir(SSED_DIR)):
    if not fn.endswith(".pdf"):
        continue
    pma = fn[:-4]
    d = fitz.open(os.path.join(SSED_DIR, fn))
    txt = "\n".join(p.get_text() for p in d)
    rows.append({"pma": pma, "device": NAMES.get(pma, ""), "pages": d.page_count,
                 "chars": len(txt), "tokens": len(enc.encode(txt)),
                 "has_baseline_text": "baseline" in txt.lower()})
    d.close()

tot = sum(r["tokens"] for r in rows)
print("SSEDs:", len(rows), "| total tokens:", tot, "| mean:", round(tot / len(rows)),
      "| min:", min(r["tokens"] for r in rows), "| max:", max(r["tokens"] for r in rows))
print("with baseline text:", sum(1 for r in rows if r["has_baseline_text"]), "of", len(rows))
for r in rows:
    print("  %s | %-32s | %2d pp | %6d tok | baseline=%s" % (r["pma"], r["device"], r["pages"], r["tokens"], r["has_baseline_text"]))
with open(os.path.join(SSED_DIR, "manifest.json"), "w") as fh:
    json.dump({"sseds": rows, "total_tokens": tot}, fh, indent=1)
print("manifest written")
