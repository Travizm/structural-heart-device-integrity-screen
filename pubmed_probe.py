#!/usr/bin/env python3
"""pubmed_probe.py — re-runnable PubMed probe for the device-trial integrity gap.

Prints query -> count -> top titles, and writes evidence/pubmed_probe_full.json
with the query strings, counts and the identifiers returned on the run date.
Stdlib only, no API key.
"""
import json
import os
import time
import urllib.parse
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "evidence", "pubmed_probe_full.json")

QUERIES = {
    "carlisle_and_device": 'Carlisle[tiab] AND (device[tiab] OR devices[tiab])',
    "fabrication_and_device_trial": '("data fabrication"[tiab] OR "fabricated data"[tiab]) AND (device[tiab] OR devices[tiab]) AND (trial[tiab] OR trials[tiab])',
    "research_misconduct_and_device": '"research misconduct"[tiab] AND ("medical device"[tiab] OR "medical devices"[tiab])',
    "baseline_pvalues_all": '"baseline p-values"[tiab] OR "baseline p values"[tiab]',
    "baseline_pvalues_and_device": '("baseline p-values"[tiab] OR "baseline p values"[tiab]) AND (device[tiab] OR devices[tiab])',
    "device_trial_integrity_combined": '("medical device"[tiab] OR "medical devices"[tiab] OR "device trial"[tiab] OR "device trials"[tiab]) AND ("data fabrication"[tiab] OR "fabricated data"[tiab] OR "non-random sampling"[tiab] OR "baseline p-values"[tiab] OR Carlisle[tiab] OR GRIM[tiab] OR statcheck[tiab] OR "research integrity"[tiab])',
    "device_trustworthiness_any": '(trustworthiness[tiab] OR integrity[tiab]) AND ("randomised controlled trial"[tiab] OR "randomized controlled trial"[tiab]) AND (device[tiab] OR devices[tiab])',
    "spine_or_ortho_integrity": '(orthopaedic[tiab] OR orthopedic[tiab] OR arthroplasty[tiab] OR spine[tiab]) AND ("data integrity"[tiab] OR "data fabrication"[tiab] OR "baseline p-values"[tiab] OR "non-random sampling"[tiab])',
}


def esearch(term: str, retmax: int = 8):
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json"
           "&retmax=%d&term=%s" % (retmax, urllib.parse.quote(term)))
    with urllib.request.urlopen(url, timeout=30) as r:
        j = json.load(r)
    res = j["esearchresult"]
    return int(res["count"]), res.get("idlist", [])


def esummary(ids):
    if not ids:
        return {}
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(ids)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r).get("result", {})


def main():
    out = {}
    for key, q in QUERIES.items():
        count, ids = esearch(q)
        summ = esummary(ids)
        rows = []
        for i in ids:
            d = summ.get(i, {})
            rows.append({"pmid": i, "title": d.get("title", ""), "source": d.get("source", ""), "date": d.get("pubdate", "")})
        out[key] = {"query": q, "count": count, "top": rows}
        print("\n## %s -> %d\n   %s" % (key, count, q))
        for r in rows:
            print("   %s | %s | %s %s" % (r["pmid"], r["title"][:100], r["source"], r["date"]))
        time.sleep(0.4)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print("\nwritten", OUT)


if __name__ == "__main__":
    main()
