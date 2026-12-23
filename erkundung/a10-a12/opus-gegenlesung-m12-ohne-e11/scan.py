#!/usr/bin/env python3
"""Rank-input scan over the dependency tree of R_F2(<3,2,12>) = 60 (Python 3, stdlib).

For every file of the tree (list below, paths relative to erkundung/) print each line
that mentions a possible use of the 55, of E11 as a result, of Lemma S / insertion
with a width up to 11, or of the 60.  The hits are classified by hand in the report;
this script only makes the search reproducible.  Usage: python3 scan.py <repo root>
"""
import re
import sys
from pathlib import Path

TREE = {
    "A12": [
        "a10-a12/codex-astra-a11-a12-f2.md",
        "a10-a12/codex-astra-a11-a12-f2/test.py",
        "char2-allgemein/chatgpt-a-familie-9-11.md",
        "a10-a12/codex-astra-a10-f2-aufzaehlung.md",
        "a10-a12/fable-beweisarchitektur.md",
        "char2-allgemein/opus-lean-rahmenbruecke.md",
        "char2-allgemein/lean/paket-rahmenbruecke/RBCount.lean",
        "char2-allgemein/lean/paket-rahmenbruecke/RBFrame.lean",
        "char2-allgemein/lean/paket-rahmenbruecke/RBBridge.lean",
        "char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean",
    ],
    "C12-frame": [
        "a10-a12/codex-astra-e11-c12-f2.md",
        "a10-a12/codex-astra-e11-c12-f2/test.py",
        "a10-a12/chatgpt-c12-f2-e11-hebel.md",
        "a10-a12/chatgpt-c12-f2-e11-hebel/c12-e11-hebel-pruefer.py",
        "a10-a12/chatgpt-e11-f2-letzter-datensatz.md",
        "a10-a12/codex-astra-e11-u2-luecke.md",
        "a10-a12/opus-c12-resttest.md",
        "a10-a12/opus-binaerer-schritt-m10-12.md",
        "char2-allgemein/chatgpt-restprofile-9-11.md",
        "chatgpt-m12-defektreduktion.md",
    ],
    "C12-cases": [
        "a10-a12/antigravity-c12-reste.md",
        "a10-a12/opus-moonshot-c12.md",
        "a10-a12/chatgpt-c12-lemma-b.md",
        "a10-a12/fable-c12-neuer-ansatz.md",
        "a10-a12/codex-astra-c12-rest3.md",
        "a10-a12/codex-astra-c12-rest3/search.cpp",
        "a10-a12/codex-astra-c12-rest3/lift.cpp",
        "a10-a12/chatgpt-c12-singulaere-projektion.md",
        "a10-a12/chatgpt-c12-singulaere-projektion/search.cpp",
        "a10-a12/chatgpt-c12-singulaere-projektion/search4orb.cpp",
        "a10-a12/opus-c12-j1-lauf.md",
        "a10-a12/opus-c12-j1-lauf/search4orb-j1.cpp",
        "a10-a12/chatgpt-c12-restfaelle.md",
        "a10-a12/chatgpt-c12-restfaelle/pruefer.py",
        "a10-a12/chatgpt-c12-gemeinsamer-lift.md",
        "a10-a12/chatgpt-c12-gemeinsamer-lift/projection.cpp",
        "a10-a12/chatgpt-c12-gemeinsamer-lift/lift.cpp",
        "a10-a12/chatgpt-c12-atomreste.md",
        "a10-a12/chatgpt-c12-atomreste/trio.cpp",
        "a10-a12/chatgpt-c12-atomreste/zwei.cpp",
        "a10-a12/chatgpt-c12-atomreste/tl_fast.cpp",
        "a10-a12/chatgpt-c12-l0-reste.md",
        "a10-a12/chatgpt-c12-nr1-luecke.md",
        "a10-a12/chatgpt-c12-nr1-drei-rahmen.md",
        "a10-a12/chatgpt-c12-nr1-rest.md",
        "a10-a12/chatgpt-c12-nr1-rest/projection.cpp",
        "a10-a12/chatgpt-c12-nr1-rest/h3.cpp",
        "a10-a12/chatgpt-c12-nr2-grad2.md",
        "a10-a12/antigravity-c12-nr7-nr8.md",
        "a10-a12/antigravity-c12-nr7-unterfaelle.md",
        "a10-a12/opus-c12-nr7-a1.md",
        "a10-a12/chatgpt-c12-nr7-iia3.md",
    ],
}

PATTERNS = [
    ("55/54", r"(?<![0-9.,])5[45](?![0-9])"),
    ("60", r"(?<![0-9.,])60(?![0-9])"),
    ("R<3,2,10..12>", r"⟨3,\s*2,\s*1[012]⟩|langle\s*3,\s*2,\s*1[012]"),
    ("Lemma S/Einsetzen", r"Lemma S|Einsetz|S1\b|S2\b|\(B4\)|\(B5\)|B4\b|B5\b|Satz C\b"),
    ("2j-1", r"2j\s*[−-]\s*1|2\*j|2 \* j"),
    ("5k", r"5\s*\*\s*k\b|5k\b|5\(12"),
    ("E11-Ergebnis", r"E₁₁ (fällt|leer|ist ausgeschlossen)|kein E₁₁|ohne E₁₁|NoProfile11|noE11"),
    ("tensorRank", r"tensorRank|five_mul_le_rank|rank_ge"),
]


def main(root):
    base = Path(root) / "erkundung"
    total = 0
    for part, files in TREE.items():
        print(f"######## {part}")
        for rel in files:
            p = base / rel
            if not p.exists():
                print(f"MISSING {rel}")
                continue
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
            hits = []
            for i, line in enumerate(lines, 1):
                tags = [name for name, pat in PATTERNS if re.search(pat, line)]
                if tags:
                    hits.append((i, tags, line.strip()))
            print(f"== {rel}: {len(hits)} hits")
            for i, tags, line in hits:
                short = line if len(line) <= 220 else line[:217] + "..."
                print(f"  {i}: [{','.join(tags)}] {short}")
            total += len(hits)
    print(f"total hits {total}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../../..")
