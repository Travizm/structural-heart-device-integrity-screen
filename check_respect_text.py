#!/usr/bin/env python3
"""check_respect_text.py — Item C: does the RESPECT SSED (P120021) print continuous
baseline variables, and did the parser miss them?"""
import re

import pdfplumber

PDF = "sseds/P120021.pdf"

with pdfplumber.open(PDF) as pdf:
    print("pages:", len(pdf.pages))
    for i, pg in enumerate(pdf.pages):
        t = pg.extract_text() or ""
        if re.search(r"\bage\b", t, re.I) or re.search(r"baseline|demographic", t, re.I):
            hits = [l for l in t.split("\n") if re.search(r"\bage\b|baseline|demographic", l, re.I)]
            print(f"--- page {i+1} ({len(t)} chars) ---")
            for h in hits[:12]:
                print("  ", h[:140])
            tabs = pg.extract_tables()
            print("   tables on page:", len(tabs))
            for tb in tabs[:3]:
                rows = [r for r in tb if any(c and re.search(r"age|n\s*=|mean|sd", str(c), re.I) for c in r)]
                for r in rows[:6]:
                    print("   ROW:", [str(c)[:30] if c else "" for c in r][:8])
