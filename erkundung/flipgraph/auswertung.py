# Außerhalb der Stufen, ungeprüft, kein Status.
"""Collect the run logs in protokolle/ into a Markdown table.

The root .gitignore of the repository excludes *.log. This script therefore
first turns every protokolle/**/*.log into a .txt file whose first line is
the required header, then reads the block logs and prints one table row per
run and the best length per m and field.

Usage: python3 auswertung.py
Standard library only.
"""

import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HINWEIS = "Außerhalb der Stufen, ungeprüft, kein Status."
SETTINGS = {  # options passed by lauf.sh via FGOPTS, per block (see laufprotokoll.md)
    "block1": "L=2e5 E=3 R=2e7",
    "block2": "L=2e5 E=3 R=2e8",
    "block3": "L=2e5 E=3 R=2e8",
    "block4": "L=2e5 E=6 R=2e8",
}


def convert():
    for path in glob.glob(os.path.join(HERE, "protokolle", "**", "*.log"), recursive=True):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        with open(path[:-4] + ".txt", "w", encoding="utf-8") as f:
            f.write(HINWEIS + "\n" + text)
        os.remove(path)


def main():
    convert()
    rows = []
    best = {}
    for path in sorted(glob.glob(os.path.join(HERE, "protokolle", "block*.txt"))):
        name = os.path.basename(path)[:-4]
        block, rest = name.split("-", 1)
        start, seed = rest.rsplit("-s", 1)
        text = open(path, encoding="utf-8").read()
        mm = re.search(r"m=(\d+) P=(\d+) r=(\d+)", text)
        me = re.search(r"end: start=(\d+) best=(\d+) flips=(\d+) plus=(\d+) reductions=(\d+) "
                       r"restarts=(\d+) time=([\d.]+)s rate=(\d+)/s", text)
        bad = [int(x) for x in re.findall(r"violated=(\d+)", text)]
        m, p, r0 = (int(x) for x in mm.groups())
        _, b, flips, plus, red, rest_, t, rate = me.groups()
        rows.append((block, m, p, start, seed, SETTINGS[block], r0, int(b), int(flips), int(plus),
                     int(rest_), float(t), int(rate), max(bad)))
        key = (m, p)
        best[key] = min(best.get(key, 10 ** 9), int(b))
    print("| Block | m | Körper | Startpunkt | Seed | Einstellungen | Start | beste | Flips | Plus | "
          "Neustarts | Zeit (s) | Flips/s | max. violated |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for row in rows:
        (block, m, p, start, seed, st, r0, b, flips, plus, rest_, t, rate, bad) = row
        print("| %s | %d | GF(%d) | `%s` | %s | %s | %d | %d | %s | %d | %d | %.0f | %s | %d |"
              % (block, m, p, start, seed, st, r0, b, format(flips, ",").replace(",", "."), plus,
                 rest_, t, format(rate, ",").replace(",", "."), bad))
    print()
    print("| m | beste Länge GF(3) | beste Länge GF(2) | Flips GF(3) | Flips GF(2) | 54/11 unterboten ab |")
    print("|---|---|---|---|---|---|")
    for m in sorted({k[0] for k in best}):
        f3 = sum(r[8] for r in rows if r[1] == m and r[2] == 3)
        f2 = sum(r[8] for r in rows if r[1] == m and r[2] == 2)
        print("| %d | %s | %s | %s | %s | %d |" % (
            m, best.get((m, 3), "–"), best.get((m, 2), "–"),
            format(f3, ",").replace(",", "."), format(f2, ",").replace(",", "."),
            5 * m - (2 * m) // 25 - 1))


if __name__ == "__main__":
    main()
