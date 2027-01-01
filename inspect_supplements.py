import fitz, os, re, json

D = "sseds_supp"
man = json.load(open(os.path.join(D, "manifest.json")))
cands = [m for m in man if m.get("rand_mentions", 0) >= 3]
for m in cands:
    fn = os.path.join(D, m["pma"] + m["supplement"] + ".pdf")
    d = fitz.open(fn)
    txt = re.sub(r"\s+", " ", "\n".join(p.get_text() for p in d))
    print("\n" + "=" * 100)
    print(m["pma"], m["supplement"], m["date"], "| pages", m["pages"], "| rand", m["rand_mentions"])
    for i, mm in enumerate(re.finditer(r"randomi[sz]ed|randomly", txt, flags=re.I)):
        if i >= 3:
            break
        print("   …", txt[max(0, mm.start() - 200):mm.start() + 250])
