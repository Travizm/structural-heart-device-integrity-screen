#!/usr/bin/env python3
"""classify_supplements.py — Item D: for each of the 52 enumerated indication-change
supplements, read the FDA PMA page and record whether it links an SSED, and
reconcile with the 17 retrieved files.
"""
import json
import os
import re
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")
BASE = "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=%s"


def main():
    man = json.load(open(os.path.join(HERE, "sseds_supp", "manifest.json")))
    out = []
    for m in man:
        tid = m["pma"] + m["supplement"]
        url = BASE % tid
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
            links = re.findall(r'href="([^"]*?%s[^"]*?\.pdf)"' % re.escape(m["pma"] + m["supplement"]), html, flags=re.I)
        except Exception as e:  # noqa: BLE001
            html, links = "", []
            print("ERR", tid, e)
        out.append({"id": tid, "retrieved": bool(m.get("have")), "status": str(m["status"]),
                    "ssed_link_on_page": bool(links), "links": links[:2]})
        time.sleep(0.2)
    json.dump(out, open(os.path.join(EV, "supplement_classification.json"), "w"), indent=1)
    from collections import Counter
    c = Counter((o["retrieved"], o["ssed_link_on_page"]) for o in out)
    print("retrieved x page-has-SSED-link:", dict(c))
    # any mismatch?
    for o in out:
        if o["ssed_link_on_page"] != o["retrieved"]:
            print("MISMATCH", o["id"], o["retrieved"], o["ssed_link_on_page"], o["links"])
    print("written evidence/supplement_classification.json")


if __name__ == "__main__":
    main()
