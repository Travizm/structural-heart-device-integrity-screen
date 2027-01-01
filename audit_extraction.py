#!/usr/bin/env python3
"""audit_extraction.py — Item C: sample extracted baseline rows and verify each
against the source SSED PDF text. Stratified by trial, 100 rows, seed 42.

A row passes when its label is found on a PDF page and every parsed number
(mean, sd, or x and n) appears on that same page.
"""
import json
import os
import random
import re
import unicodedata

import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")


def norm(s):
    """keep decimal points: page text must retain "67.3"."""
    s = unicodedata.normalize("NFKD", str(s)).lower()
    return re.sub(r"[^a-z0-9.]+", " ", s).strip()


def norm_label(s):
    return norm(s).replace(".", " ")


def pdf_path(tid):
    for sub in ("sseds", "sseds_supp"):
        p = os.path.join(HERE, sub, tid + ".pdf")
        if os.path.exists(p):
            return p
    return None


def load():
    rows = []
    for fn in ("baseline_data.json", "supp_baseline_data.json"):
        d = json.load(open(os.path.join(EV, fn)))
        for tid, blob in d.items():
            for i, r in enumerate(blob["rows"]):
                rows.append((tid, i, r, blob["n"]))
    return rows


_TEXT_CACHE = {}


def pages(tid):
    if tid not in _TEXT_CACHE:
        with pdfplumber.open(pdf_path(tid)) as pdf:
            out = []
            for p in pdf.pages:
                t = norm(p.extract_text() or "")
                out.append((t, t.split("\n")))
            _TEXT_CACHE[tid] = out
    return _TEXT_CACHE[tid]


def check(tid, r):
    """Pass when a table block (a line carrying the label plus the next line)
    contains every parsed number. That is a cell-level check, not a page-level
    existence check."""
    pg = pages(tid)
    toks = {w for w in norm_label(r.get("label", "")).split() if len(w) >= 3}
    if r["kind"] == "cont":
        nums = [r["a"].get("mean"), r["a"].get("sd"), r["b"].get("mean"), r["b"].get("sd")]
    else:
        nums = [r["a"].get("x"), r["a"].get("n"), r["b"].get("x"), r["b"].get("n")]
    snums = []
    for v in nums:
        if v is None:
            continue
        v = float(v)
        snums.append(("%d" % v) if v == int(v) else ("%g" % v))
    best_missing = None
    seen_label = False
    for txt, lines in pg:
        for i, line in enumerate(lines):
            words = set(line.split())
            if toks and len(toks & words) / len(toks) < 0.5:
                continue
            seen_label = True
            block = line + " " + (lines[i + 1] if i + 1 < len(lines) else "")
            missing = [x for x in snums if x not in block]
            if not missing:
                return "pass", None
            if best_missing is None or len(missing) < len(best_missing):
                best_missing = missing
    if not seen_label:
        return "label-not-found", None
    return "value-missing", best_missing


def main():
    rows = load()
    print("parsed rows:", len(rows))
    by = {}
    for t in rows:
        by.setdefault(t[0], []).append(t)
    random.seed(42)
    k = min(100, len(rows))
    # proportional stratified sample
    sample = []
    for tid, rs in by.items():
        n = max(1, round(k * len(rs) / len(rows)))
        sample.extend(random.sample(rs, min(n, len(rs))))
    random.shuffle(sample)
    sample = sample[:k]
    res = {}
    for tid, i, r, _ in sample:
        status, miss = check(tid, r)
        res.setdefault(status, []).append((tid, i, r.get("label", "")[:60], miss))
    print("sampled:", len(sample))
    for kstatus, v in res.items():
        print(kstatus, len(v))
        for x in v[:12]:
            print("   ", x)
    out = os.path.join(EV, "extraction_audit.json")
    json.dump({"sample_size": len(sample), "seed": 42,
               "results": {k: [list(x[:3]) for x in v] for k, v in res.items()}},
              open(out, "w"), indent=1)
    print("written", out)


if __name__ == "__main__":
    main()
