#!/usr/bin/env python3
"""make_figures.py — Figure 1 (ECDF of continuous baseline p-values) and
Figure 2 (corpus flow), written as plain SVG so no plotting library is needed."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "evidence")
FIG = os.path.join(HERE, "figures")
os.makedirs(FIG, exist_ok=True)


def ecdf(pvals):
    """AUC of the empirical CDF as reappraised::auc_calc computes it:
    rank with ties.method='max', y = rank/n, then trapezoid area."""
    n = len(pvals)
    sx = sorted(pvals)
    ranks = {}
    i = 0
    while i < n:
        j = i
        while j + 1 < n and sx[j + 1] == sx[i]:
            j += 1
        for k in range(i, j + 1):
            ranks[sx[i]] = j + 1
        i = j + 1
    y = [ranks[v] / n for v in pvals]
    order = sorted(range(n), key=lambda k: y[k])
    pts = [(0.0, 0.0)] + [(pvals[k], y[k]) for k in order] + [(1.0, 1.0)]
    a = sum((pts[i + 1][0] - pts[i][0]) * (pts[i][1] + pts[i + 1][1]) / 2 for i in range(len(pts) - 1))
    return pts, a


def fig1():
    rows = list(csv.DictReader(open(os.path.join(EV, "continuous_p_calc.csv"))))
    p = [float(r["p_calc"]) for r in rows]
    pts, auc = ecdf(p)
    W, H = 660, 440
    L, R, T, B = 70, 25, 30, 60
    pw, ph = W - L - R, H - T - B

    def X(x):
        return L + x * pw

    def Y(y):
        return H - B - y * ph

    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (W, H, W, H),
         '<rect width="100%" height="100%" fill="white"/>']
    # axes
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#333" stroke-width="1.2"/>' % (X(0), Y(0), X(1), Y(0)))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#333" stroke-width="1.2"/>' % (X(0), Y(0), X(0), Y(1)))
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#333"/>' % (X(t), Y(0), X(t), Y(0) + 5))
        o.append('<text x="%.1f" y="%.1f" font-size="12" text-anchor="middle">%s</text>' % (X(t), Y(0) + 20, ('%.2f' % t).rstrip('0').rstrip('.')))
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#333"/>' % (X(0), Y(t), X(0) - 5, Y(t)))
        o.append('<text x="%.1f" y="%.1f" font-size="12" text-anchor="end">%s</text>' % (X(0) - 8, Y(t) + 4, ('%.2f' % t).rstrip('0').rstrip('.')))
    # uniform diagonal
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#999" stroke-width="1.5" stroke-dasharray="6 4"/>' % (X(0), Y(0), X(1), Y(1)))
    # ECDF step
    d = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", X(x), Y(y)) for i, (x, y) in enumerate(pts))
    o.append('<path d="%s" fill="none" stroke="#1f3550" stroke-width="1.8"/>' % d)
    # labels
    o.append('<text x="%.1f" y="%.1f" font-size="14" text-anchor="middle">Calculated baseline p-value (continuous variables)</text>' % (L + pw / 2, H - 12))
    o.append('<text x="18" y="%.1f" font-size="14" text-anchor="middle" transform="rotate(-90 18 %.1f)">Cumulative proportion</text>' % (T + ph / 2, T + ph / 2))
    o.append('<text x="%.1f" y="%.1f" font-size="12.5" text-anchor="start">n = %d variables, %d trials</text>' % (X(0.05), Y(0.93), len(p), len({r["study"] for r in rows})))
    o.append('<text x="%.1f" y="%.1f" font-size="12.5" text-anchor="start">ECDF AUC = %.3f (0.5 expected)</text>' % (X(0.05), Y(0.93) + 17, auc))
    o.append('<text x="%.1f" y="%.1f" font-size="12.5" text-anchor="start" fill="#777">dashed: Uniform(0,1)</text>' % (X(0.05), Y(0.93) + 34))
    o.append('</svg>')
    open(os.path.join(FIG, "fig2_ecdf.svg"), "w").write("\n".join(o))
    return auc, len(p)


def fig2():
    """Corpus flow. Boxes laid out as two source columns feeding a corpus box."""
    W, H = 720, 520
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Helvetica, Arial, sans-serif">' % (W, H, W, H),
         '<rect width="100%" height="100%" fill="white"/>']

    def box(x, y, w, h, lines, fill="#f2f5f8", stroke="#1f3550"):
        o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="%s" stroke="%s"/>' % (x, y, w, h, fill, stroke))
        for i, ln in enumerate(lines):
            o.append('<text x="%d" y="%d" font-size="%d" text-anchor="middle">%s</text>' % (x + w / 2, y + 20 + i * 17, 13 if i == 0 else 11.5, ln))

    def arrow(x1, y1, x2, y2):
        o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#555" stroke-width="1.4" marker-end="url(#a)"/>' % (x1, y1, x2, y2))

    o.append('<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#555"/></marker></defs>')
    o.append('<text x="%d" y="22" font-size="14" text-anchor="middle">Corpus flow: FDA SSEDs to screened baseline rows</text>' % (W // 2))
    box(20, 40, 210, 62, ["Original PMA SSEDs", "14 retrieved (14 requested)", "9 with two randomised arms"])
    box(20, 130, 210, 62, ["Indication supplements", "52 enumerated, 17 retrieved", "8 with two randomised arms"])
    box(270, 70, 190, 95, ["17 randomised trials", "13,865 participants", "547 baseline rows parsed", "96 continuous · 409 binary"])
    box(490, 45, 210, 62, ["Naive screen (505 rows)", "", "42 excluded: 20 p not", "computable · 19 duplicates", "3 outcome rows"])
    box(490, 150, 210, 82, ["Reappraised inputs", "505 rows (same set)", "17 trials continuous", "17 trials binary"])
    box(270, 220, 190, 62, ["Original-approval trials", "258 variables · 9 trials", "pooled D 216.6, p 0.97"])
    box(270, 300, 190, 62, ["Supplement trials", "247 variables · 8 trials", "pooled D 276.6, p 0.095"])
    box(270, 380, 190, 62, ["All trials", "505 variables · 17 trials", "pooled D 493.2, p 0.64"])
    box(20, 220, 210, 62, ["Not screenable", "5 of 14 originals", "9 of 17 retrieved supplements"])
    arrow(230, 71, 270, 100)
    arrow(230, 161, 270, 130)
    arrow(460, 105, 490, 76)
    arrow(460, 130, 490, 181)
    arrow(365, 165, 365, 220)
    arrow(365, 282, 365, 300)
    arrow(365, 362, 365, 380)
    o.append('</svg>')
    open(os.path.join(FIG, "fig1_flow.svg"), "w").write("\n".join(o))


if __name__ == "__main__":
    auc, n = fig1()
    fig2()
    print("fig1 ECDF: n=%d, ECDF AUC=%.3f" % (n, auc))
    print("written", os.path.join(FIG, "fig2_ecdf.svg"), "and fig2_flow.svg")
