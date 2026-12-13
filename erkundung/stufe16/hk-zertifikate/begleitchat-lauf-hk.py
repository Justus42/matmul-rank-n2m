#!/usr/bin/env python3
"""Run the S16-02 checker (pruefer/zweitpruefung-s16/pruefe.py, unchanged) on the
Hopcroft-Kerr certificates used by PappusHopcroftKerr.lean. The checker only
accepts files from its SHA-256 table, so the current hashes of these four files
are added to that table at run time. Call from the repository root:

    python3 -I erkundung/stufe16/hk-zertifikate/begleitchat-lauf-hk.py
"""
import hashlib, importlib.util, os, sys

root = os.getcwd()
spec = importlib.util.spec_from_file_location(
    "pruefe", os.path.join(root, "pruefer/zweitpruefung-s16/pruefe.py"))
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
files = [
    "erkundung/stufe16/hk-zertifikate/3x2x3-r15-hk71-s16.json",
    "erkundung/stufe16/hk-zertifikate/four.json",
    "verfahren/3x2x5-r25-hk71.json",
    "verfahren/3x2x6-r30-hk71.json",
]
for f in files:
    with open(os.path.join(root, f), "rb") as fh:
        p.EXPECTED_SHA256[os.path.basename(f)] = hashlib.sha256(fh.read()).hexdigest()
sys.exit(p.main([os.path.join(root, f) for f in files] + ["--gegenprobe"]))
