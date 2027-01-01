#!/usr/bin/env python3
"""make_sha256sums.py — SHA-256 manifest of every git-tracked file in the deposit.

Writes ./SHA256SUMS (sorted, format: <hash>  <path>), excluding itself.
"""
import hashlib
import os
import subprocess

root = os.path.dirname(os.path.abspath(__file__))
os.chdir(root)
files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
files = sorted(f for f in files if f != "SHA256SUMS")
lines = []
for f in files:
    h = hashlib.sha256(open(f, "rb").read()).hexdigest()
    lines.append("%s  %s" % (h, f))
open("SHA256SUMS", "w").write("\n".join(lines) + "\n")
print(len(lines), "files hashed")
print("\n".join(lines[:5]))
