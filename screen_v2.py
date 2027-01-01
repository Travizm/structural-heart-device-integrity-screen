#!/usr/bin/env python3
"""screen_v2.py — the naive screen on the canonical row set (505 rows).

D = sum_i [Phi^-1(1 - p_i/2)]^2 over ALL included rows (p = 1 contributes 0 and
  1 to df)  ~ chi-square(k)
S = sum_i Phi^-1(p_i)/sqrt(k) over the included rows with p < 1  ~ N(0,1)
flag when min(p_D, p_S) < 0.025
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from screen_ssed_baselines import norm_isf  # noqa: E402
from integrity_screen import p_two_sided  # noqa: E402

EV = os.path.join(HERE, "evidence")


def main():
    rows = json.load(open(os.path.join(EV, "canonical_rows.json")))
    inc = [r for r in rows if r["status"] == "included"]
    by = {}
    for r in inc:
        by.setdefault(r["study"], []).append(r)
    out = {}
    tot_D = tot_k = 0
    for tid, rs in by.items():
        k = len(rs)
        z = [norm_isf(r["p"] / 2.0) for r in rs]
        D = sum(v * v for v in z)
        pD = p_two_sided("chi2", D, k)
        sub = [r for r in rs if r["p"] < 1 - 1e-9]
        kS = len(sub)
        S = sum(norm_isf(1.0 - r["p"]) for r in sub) / math.sqrt(kS)
        pS = 0.5 * math.erfc(S / math.sqrt(2))
        out[tid] = {"k": k, "k_S": kS, "D": round(D, 2), "p_D": float("%.3g" % pD),
                    "S": round(S, 2), "p_S": float("%.3g" % pS),
                    "flag": bool(min(pD, pS) < 0.025)}
        tot_D += D
        tot_k += k
        print("%-13s k=%3d D=%7.2f p_D=%9.3g   S=%6.2f p_S=%9.3g %s"
              % (tid, k, D, pD, S, pS, "FLAG" if min(pD, pS) < 0.025 else ""))
    p_all = p_two_sided("chi2", tot_D, tot_k)
    print("POOLED D=%.2f on %d df  p=%.3g" % (tot_D, tot_k, p_all))
    out["_pooled"] = {"D": round(tot_D, 2), "k": tot_k, "p": float("%.3g" % p_all)}
    json.dump(out, open(os.path.join(EV, "screen_v2_results.json"), "w"), indent=1)
    print("written evidence/screen_v2_results.json")


if __name__ == "__main__":
    main()
