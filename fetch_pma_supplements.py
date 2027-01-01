#!/usr/bin/env python3
"""fetch_pma_supplements.py — Item D: enumerate every PMA supplement for the seven
structural-heart PMAs from the openFDA PMA endpoint and classify each against the
SSED retrieval attempt.

Outputs evidence/openfda_supplements.json and a printed classification table.
"""
import json
import os
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")
PMAS = ["P140031", "P130021", "P190023", "P130009", "P100009", "P220003", "P230007"]
BASE = "https://api.fda.gov/device/pma.json"


def fetch(pma):
    out, skip = [], 0
    while True:
        q = urllib.parse.urlencode({"search": 'pma_number:"%s"' % pma, "limit": 100, "skip": skip})
        with urllib.request.urlopen(BASE + "?" + q, timeout=90) as fh:
            d = json.load(fh)
        res = d.get("results", [])
        out.extend(res)
        if len(res) < 100:
            break
        skip += 100
    return out


def main():
    allrec = {}
    for pma in PMAS:
        recs = fetch(pma)
        sups = [r for r in recs if (r.get("supplement_number") or "").strip()]
        allrec[pma] = sups
        print(pma, "records", len(recs), "supplements", len(sups))
    json.dump(allrec, open(os.path.join(EV, "openfda_supplements.json"), "w"), indent=1)

    man = json.load(open(os.path.join(HERE, "sseds_supp", "manifest.json")))
    got = {(m["pma"] + m["supplement"]): m for m in man}
    keys = set()
    for pma, sups in allrec.items():
        for r in sups:
            sn = r["supplement_number"].strip()
            keys.add(pma + sn)
    print("openFDA supplement count:", len(keys), "| manifest:", len(got))
    print("in manifest not in openFDA:", sorted(set(got) - keys)[:20])
    print("in openFDA not in manifest:", len(keys - set(got)))

    # classification of the manifest 52
    from collections import Counter
    c = Counter()
    for k, m in got.items():
        rec = next((r for pma, sups in allrec.items() for r in sups
                    if pma + r["supplement_number"].strip() == k), None)
        st = (rec or {}).get("supplement_type", "?")
        c[(str(m["status"])[:20], st)] += 1
    for k, v in sorted(c.items(), key=lambda x: -x[1]):
        print(v, k)


if __name__ == "__main__":
    main()
