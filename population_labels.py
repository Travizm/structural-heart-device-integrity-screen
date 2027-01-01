#!/usr/bin/env python3
"""population_labels.py — Item B: find the population label of the baseline table
and the randomised total for each of the 17 trials, from the SSED text."""
import json
import os
import re

import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")
PATS = re.compile(r"(intent[- ]to[- ]treat|intention[- ]to[- ]treat|\bITT\b|\bmITT\b|as[- ]treated|as treated|modified ITT|implant(ed)? population|randomi[sz]ed population|safety population|per[- ]protocol)", re.I)


def pages(tid):
    for sub in ("sseds", "sseds_supp"):
        p = os.path.join(HERE, sub, tid + ".pdf")
        if os.path.exists(p):
            with pdfplumber.open(p) as pdf:
                return [pg.extract_text() or "" for pg in pdf.pages]
    return []


def main():
    ids = list(json.load(open(os.path.join(EV, "baseline_data.json"))).keys()) + \
          list(json.load(open(os.path.join(EV, "supp_baseline_data.json"))).keys())
    out = {}
    for tid in ids:
        pg = pages(tid)
        hits = []
        for i, t in enumerate(pg):
            for line in t.split("\n"):
                if PATS.search(line) and ("baseline" in line.lower() or "demograph" in line.lower() or "table" in line.lower()):
                    hits.append((i + 1, line.strip()[:150]))
        rand = []
        for i, t in enumerate(pg):
            for line in t.split("\n"):
                if re.search(r"\brandomi[sz]ed\b.*\b(\d{2,4}|N\s*=)", line, re.I) or re.search(r"(\d{2,4})\s*(patients|subjects|participants)[^.]{0,40}randomi[sz]ed", line, re.I):
                    rand.append((i + 1, line.strip()[:150]))
        out[tid] = {"labels": hits[:6], "randomised": rand[:6]}
        print("==", tid)
        for h in hits[:6]:
            print("   L", h)
        for r in rand[:4]:
            print("   R", r)
    json.dump(out, open(os.path.join(EV, "population_labels_probe.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
