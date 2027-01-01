#!/usr/bin/env python3
"""make_lean_build_log.py — record what was verified about the Lean 4 spec before .lake is deleted."""
import hashlib
import json
import os
import subprocess

D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)
env = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, env=env).stdout.strip()


lines = ["Lean 4 build record — lean-spec", "Date: 1 January 2027", ""]
lines.append("lean-toolchain: " + open("lean-toolchain").read().strip())
lines.append("lean --version: " + run("lean --version").splitlines()[-1])
man = json.load(open("lake-manifest.json"))
for p in man["packages"]:
    if p["name"] == "mathlib":
        lines.append("mathlib rev: %s (inputRev %s)" % (p["rev"], p["inputRev"]))
lines.append("")
lines.append("lake build: " + run("lake build 2>&1 | tail -1"))
lines.append("")
lines.append("#print axioms (lake env lean axioms_check.lean):")
ax = run("lake env lean axioms_check.lean")
lines.extend(ax.splitlines())
lines.append("")
lines.append("sha256 of built LeanSpec .olean files:")
ole = ".lake/build/lib/lean/LeanSpec"
if os.path.isdir(ole):
    for f in sorted(os.listdir(ole)):
        if f.endswith(".olean"):
            h = hashlib.sha256(open(os.path.join(ole, f), "rb").read()).hexdigest()
            lines.append("  %s  %s" % (h, f))
lines.append("")
lines.append(".lake (7.6 GB) is not kept in the repository. Rebuild: `lake exe cache get && lake build`.")
open("BUILD_LOG.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
