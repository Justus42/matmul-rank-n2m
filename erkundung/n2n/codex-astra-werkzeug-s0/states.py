"""Recount the cited lists. No geometric claims are tested here."""
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]


def lower(n, m):
    if min(n, m) >= 3:
        return n + m
    return n + m - 1


def test525(idx, ell, gamma, kappa):
    r = 5 + ell
    if r < lower(5, 5):
        return "rank"
    if idx in (21, 63):  # SL5, c = 2
        assert 5 < lower(3, 3)
        return "SL5"
    if idx == 71 and r + 2 * (2 - gamma) < 13:
        return "blocks"
    if kappa == 1 and (ell - 5 >= 2 or idx == 52):
        # The common right factor needs quotient dimension at least 5+4.
        loss = (ell - (4 if idx == 52 else 5)) + 2
        assert r - loss < lower(5, 4)
        return "fiber"
    return "open"


def count525():
    data = (BASE / "opus-werkzeuge-n2m-allgemein/ausgabe.txt").read_text()
    results = {}
    for group in data.split("\nID ")[1:]:
        idx = int(group[:2])
        ell = int(re.search(r"s\)=\(\d, (\d),", group)[1])
        delta, gammas = re.search(r"Delta=(\d) gamma=\[([0-9, ]+)\]", group).groups()
        kappas = re.findall(r"branch kappa=(\d)", group)
        for gamma in map(int, gammas.split(",")):
            key = idx, int(delta), gamma
            assert key not in results and kappas
            results[key] = [test525(idx, ell, gamma, int(k)) for k in kappas]
            print(key, *results[key])
    for char2 in [False, True]:
        keys = [k for k in results if char2 or k[0] != 21]
        rest = [k for k in keys if "open" in results[k]]
        assert len(keys) == 24 + 3 * char2
        assert rest == [(71, 2, 0), (75, 1, 0), (82, 0, 0)]
        print(f"char2={char2} excluded={len(keys)-len(rest)}/{len(keys)} rest={rest}")


def count4m():
    for m in (6, 7):
        assert m + (m+2) - 10 < lower(4, m-4)
        print(f"m={m} rank-4 image: {2*m-8} < {lower(4,m-4)}")
    assert 3*6 + 12 < 20 + 5 + 6
    print("full right line, m=6, s=1, h=12: 30 < 31")
    source = (BASE / "opus-gegenlesung-4m-m6-m7.md").read_text().split("## 7. Offene")[1]
    rows = re.findall(r"^\| ([67]) \| (\([0-9,]+\)) \| ([01]) \| ([01–]) \|",
                      source, flags=re.MULTILINE)
    assert len(set(rows)) == len(rows) == 17
    for m, profile, delta, gamma in rows:
        result = "open"
        if delta == "1" and gamma == "0" and profile in {
            "(5,8,13,1,0)", "(5,8,12,0,1)", "(5,8,13,0,1)", "(6,9,14,0,1)"
        }:
            result = "excluded" if profile == "(5,8,12,0,1)" else "rank-4 removed"
        print(m, profile, delta, gamma, result)


if __name__ == "__main__":
    count525()
    count4m()
