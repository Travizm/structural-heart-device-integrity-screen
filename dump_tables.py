import json, os, re
import pdfplumber

D = "sseds"
OUT = "evidence/table_dumps"
os.makedirs(OUT, exist_ok=True)
RCT = ["P100009", "P100041", "P110021", "P120021", "P130009", "P180029", "P190023", "P220003", "P230007"]

for pma in RCT:
    fn = os.path.join(D, pma + ".pdf")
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
                dumps.append({"page": pno, "n_rows": len(rows), "header": rows[:3],
                              "rows": rows})
    json.dump(dumps, open(os.path.join(OUT, pma + ".json"), "w"), indent=1)
    print("\n" + "=" * 100)
    print(pma, "| candidate tables:", len(dumps))
    for d in dumps:
        print(f"  p{d['page']}: rows={d['n_rows']} | header={d['header'][:2]}")
