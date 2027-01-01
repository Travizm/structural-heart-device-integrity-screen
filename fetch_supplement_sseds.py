#!/usr/bin/env python3
"""fetch_supplement_sseds.py — attempt to download the SSED for every
indication-change supplement of the seven main structural-heart PMAs.

Writes to sseds_supp/<PMA><SN>.pdf, and a manifest with HTTP status, size,
page count and whether the text mentions randomisation.
"""
import json
import os
import re
import urllib.request

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "sseds_supp")
SRC = "evidence/supplements.json"


def url_for(pma, sn):
    yy = pma[1:3].lstrip("0") or "0"
    return "https://www.accessdata.fda.gov/cdrh_docs/pdf%s/%s%sB.pdf" % (yy, pma, sn)


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    sup = json.load(open(SRC))
    manifest = []
    for pma, rows in sup.items():
        for sn, date, reason, trade, track in rows:
            url = url_for(pma, sn)
            fn = os.path.join(OUTDIR, pma + sn + ".pdf")
            ok, status = False, None
            if not os.path.exists(fn):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                    b = urllib.request.urlopen(req, timeout=60).read()
                    if b[:5] == b"%PDF-":
                        open(fn, "wb").write(b)
                        ok = True
                    status = 200
                except Exception as e:
                    status = str(e)[:40]
            else:
                ok = True
                status = "cached"
            rec = {"pma": pma, "supplement": sn, "date": date, "url": url, "status": status, "have": ok}
            if ok:
                try:
                    d = fitz.open(fn)
                    txt = "\n".join(p.get_text() for p in d)
                    rec["pages"] = d.page_count
                    rec["chars"] = len(txt)
                    rec["rand_mentions"] = len(re.findall(r"randomi[sz]ed|randomly", txt, flags=re.I))
                    rec["baseline_mentions"] = len(re.findall(r"baseline", txt, flags=re.I))
                    d.close()
                except Exception as e:
                    rec["error"] = str(e)[:60]
            manifest.append(rec)
            print("%s%-5s %-12s pages=%-4s rand=%-4s %s" % (pma, sn, str(date), rec.get("pages"), rec.get("rand_mentions"), status))
    json.dump(manifest, open(os.path.join(OUTDIR, "manifest.json"), "w"), indent=1)
    have = sum(1 for m in manifest if m["have"])
    print("\nSSEDs found: %d of %d supplements" % (have, len(manifest)))
    print("with randomisation mentions >= 3:", sum(1 for m in manifest if m.get("rand_mentions", 0) >= 3))


if __name__ == "__main__":
    main()
