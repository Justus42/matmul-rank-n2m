#!/usr/bin/env python3
"""S7-04: rank profiles of known schemes for <3,2,m>.

Usage:
    python3 -I gegenprobe.py <data dir from holen.sh> <output dir outside repo> <repo root>

For every scheme found in the data directory (and the three files in
verfahren/ of the repository) this script

 1. reads the scheme in its source format,
 2. brings it into the project format of verfahren/README.md as a scheme for
    <3,2,m> (only permutations of the three factors and transposes; no other
    change of the scheme),
 3. writes the project file into the output directory (never into the repo),
 4. runs the project checker pruefer/python/pruefer.py on it,
 5. only if the checker prints ANGENOMMEN: computes the rank profile
    (ranks of u_t as 3x2 matrix = alpha_t, of v_t as 2xm matrix = beta_t,
    of w_t as 3xm matrix) over Q, GF(2) and GF(3).

Output: one TSV line per scheme on stdout, plus a summary.
Exact arithmetic only (int / fractions.Fraction).
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from fractions import Fraction
from itertools import permutations

# ---------------------------------------------------------------- linear algebra


def rank_q(mat):
    rows = [[Fraction(x) for x in r] for r in mat]
    return _rank(rows, None)


def rank_p(mat, p):
    rows = []
    for r in mat:
        row = []
        for x in r:
            x = Fraction(x)
            if x.denominator % p == 0:
                return None
            row.append(x.numerator * pow(x.denominator, -1, p) % p)
        rows.append(row)
    return _rank(rows, p)


def _rank(rows, p):
    rows = [list(r) for r in rows]
    nr = len(rows)
    nc = len(rows[0]) if nr else 0
    rk = 0
    for c in range(nc):
        piv = None
        for i in range(rk, nr):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        inv = pow(pv, -1, p) if p else 1 / pv
        for i in range(nr):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] * inv
                rows[i] = [(a - f * b) % p if p else a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def T(mat):
    return [list(r) for r in zip(*mat)]


# ---------------------------------------------------------------- scheme model
# A scheme is (dims=(n,k,m), products=[(u,v,w)]) in the project convention:
# u is n x k, v is k x m, w is n x m (NOT transposed), C[i][l] += w[i][l]*a*b.


def tensor_ok(dims, prods, p=None):
    """Internal quick test (only used to pick the orientation of a source
    format; the decision on correctness is the project checker's)."""
    n, k, m = dims
    acc = {}
    for u, v, w in prods:
        U = [(i, j, u[i][j]) for i in range(n) for j in range(k) if u[i][j] != 0]
        V = [(j, l, v[j][l]) for j in range(k) for l in range(m) if v[j][l] != 0]
        W = [(i, l, w[i][l]) for i in range(n) for l in range(m) if w[i][l] != 0]
        for a in U:
            for b in V:
                for c in W:
                    key = (a[0], a[1], b[0], b[1], c[0], c[1])
                    acc[key] = acc.get(key, 0) + a[2] * b[2] * c[2]
    if p:
        acc = {key: val % p for key, val in acc.items()}
    for key, val in acc.items():
        i, j, j2, l, i2, l2 = key
        want = 1 if (i == i2 and j == j2 and l == l2) else 0
        if val != want:
            return False
    count = sum(1 for key, val in acc.items() if val != 0)
    return count == n * k * m


def cyc(dims, prods):
    """<n,k,m> -> <k,m,n>: u'=v, v'=w^T, w'=u^T."""
    n, k, m = dims
    return (k, m, n), [(v, T(w), T(u)) for u, v, w in prods]


def tr(dims, prods):
    """<n,k,m> -> <m,k,n> via C^T = B^T A^T: u'=v^T, v'=u^T, w'=w^T."""
    n, k, m = dims
    return (m, k, n), [(T(v), T(u), T(w)) for u, v, w in prods]


def to_32m(dims, prods):
    """Return all (scheme for <3,2,m>, description of the permutation).
    For m = 2 and m = 3 there are two embeddings that differ in which
    factor of the source becomes alpha; both are returned."""
    cands = []
    d, p = dims, prods
    for t in range(2):
        for c in range(3):
            cands.append((d, p, ("T" if t else "") + "C" * c))
            d, p = cyc(d, p)
        d, p = tr(dims, prods)
    return [(d, p, how or "id") for d, p, how in cands if d[0] == 3 and d[1] == 2]


# ---------------------------------------------------------------- readers


def mat(flat, r, c):
    assert len(flat) == r * c, (len(flat), r, c)
    return [[flat[i * c + j] for j in range(c)] for i in range(r)]


def resolve_fresh(base_count, fresh, items):
    """Perminov 'reduced' format: index < base_count is a base variable,
    index >= base_count is fresh variable index-base_count, defined by fresh[]."""
    memo = {}

    def expand(idx):
        if idx < base_count:
            return {idx: Fraction(1)}
        if idx in memo:
            return memo[idx]
        out = {}
        for t in fresh[idx - base_count]:
            for b, cf in expand(t["index"]).items():
                out[b] = out.get(b, 0) + cf * Fraction(t["value"])
        memo[idx] = out
        return out

    res = []
    for terms in items:
        vec = [Fraction(0)] * base_count
        for t in terms:
            for b, cf in expand(t["index"]).items():
                vec[b] += cf * Fraction(t["value"])
        res.append(vec)
    return res


class Skip(Exception):
    pass


def read_perminov(path):
    """Perminov format; also used for the catalogue of Lacelle (same keys,
    entries may be strings "a/b", extra keys 'fields' and 'commutative')."""
    d = json.load(open(path))
    if "u" not in d:
        raise Skip("keine Koeffizienten in der Datei (nur Abstammung: " + str(d.get("lineage_compact", ""))[:60] + ")")
    if d.get("commutative"):
        raise Skip("kommutatives Verfahren (nicht bilinear)")
    n1, n2, n3 = d["n"]
    R = d["m"]
    ring = "GF(2)" if d.get("z2") else None
    if "fields" in d and "Q" not in d["fields"] and "Z" not in d["fields"]:
        if d["fields"] == ["F2"]:
            ring = "GF(2)"
        else:
            raise Skip("Koerper " + ",".join(d["fields"]))
    if "u_fresh" in d:
        U = resolve_fresh(n1 * n2, d["u_fresh"], d["u"])
        V = resolve_fresh(n2 * n3, d["v_fresh"], d["v"])
        # w: one entry per output element, combination of products
        Wout = resolve_fresh(R, d["w_fresh"], d["w"])
        assert len(Wout) == n1 * n3
        Wflat = [[Wout[e][r] for e in range(n1 * n3)] for r in range(R)]
    else:
        U = [[Fraction(x) for x in r] for r in d["u"]]
        V = [[Fraction(x) for x in r] for r in d["v"]]
        Wflat = [[Fraction(x) for x in r] for r in d["w"]]
    assert len(U) == len(V) == len(Wflat) == R
    # orientation of w: try n1 x n3 and n3 x n1 (transposed)
    for orient in ("n1xn3", "n3xn1"):
        prods = []
        for r in range(R):
            u = mat(U[r], n1, n2)
            v = mat(V[r], n2, n3)
            w = mat(Wflat[r], n1, n3) if orient == "n1xn3" else T(mat(Wflat[r], n3, n1))
            prods.append((u, v, w))
        if tensor_ok((n1, n2, n3), prods, 2 if ring == "GF(2)" else None):
            return (n1, n2, n3), prods, ring, "w " + orient
    raise ValueError("no orientation of w fits: " + path)


TRIAD = re.compile(r"Triad\(\[\s*Matrix\((\d+),\s*(\d+),\s*(\[\[.*?\]\])\),\s*"
                   r"Matrix\((\d+),\s*(\d+),\s*(\[\[.*?\]\])\),\s*"
                   r"Matrix\((\d+),\s*(\d+),\s*(\[\[.*?\]\])\)\s*\]\)", re.S)


class Parametric(Exception):
    pass


NUM = re.compile(r"^-?\d+(/\d+)?$")


def parse_maple_mat(s):
    rows = re.findall(r"\[([^\[\]]*)\]", s)
    for r in rows:
        for x in r.split(","):
            if not NUM.match(x.strip().replace(" ", "")):
                raise Parametric(x.strip())
    return [[Fraction(x.strip().replace(" ", "")) for x in r.split(",")] for r in rows]


def read_lille(path):
    txt = open(path).read()
    a = re.search(r"A:=Matrix\((\d+), (\d+)", txt)
    b = re.search(r"B:=Matrix\((\d+), (\d+)", txt)
    n1, n2 = int(a.group(1)), int(a.group(2))
    n3 = int(b.group(2))
    prods = []
    for g in TRIAD.findall(txt):
        U = parse_maple_mat(g[2])
        V = parse_maple_mat(g[5])
        W = parse_maple_mat(g[8])  # n3 x n1, C = sum tr(U^T A) tr(V^T B) W^T
        prods.append((U, V, T(W)))
    # number of triads must match the last line "i=1..R"
    R = int(re.search(r"i=1\.\.(\d+)\)\)", txt).group(1))
    assert len(prods) == R, (path, len(prods), R)
    return (n1, n2, n3), prods, None, "w = W^T"


def read_project(path):
    d = json.load(open(path))
    prods = [([[Fraction(x) for x in r] for r in p["u"]],
              [[Fraction(x) for x in r] for r in p["v"]],
              [[Fraction(x) for x in r] for r in p["w"]]) for p in d["products"]]
    return (d["n"], d["k"], d["m"]), prods, d["ring"], "Projektformat"


# ---------------------------------------------------------------- writer


def fstr(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def write_project(outdir, short, dims, prods, ring, source):
    n, k, m = dims
    R = len(prods)
    if ring is None:
        ring = "Z" if all(Fraction(x).denominator == 1 for p in prods for M in p for r in M for x in r) else "Q"
    ident = f"{n}x{k}x{m}-r{R}-{short}"
    obj = {
        "format_version": 1,
        "id": ident,
        "n": n, "k": k, "m": m,
        "rank": R,
        "ring": ring,
        "origin": {
            "source": source,
            "method": "S7-04, erkundung/s7-04/gegenprobe.py: nur Vertauschung der Faktoren und Transposition",
            "created": "2026-11-29",
            "created_by": "Subagent, S7-04 (nur Arbeitskopie, nicht im Repo)",
        },
        "products": [{"u": [[fstr(x) for x in r] for r in u],
                      "v": [[fstr(x) for x in r] for r in v],
                      "w": [[fstr(x) for x in r] for r in w]} for u, v, w in prods],
    }
    path = os.path.join(outdir, ident + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)
    return path, ring


# ---------------------------------------------------------------- profile


def profile(prods):
    out = {}
    for name, idx in (("a", 0), ("b", 1), ("c", 2)):
        for fld, fn in (("Q", rank_q), ("F2", lambda M: rank_p(M, 2)), ("F3", lambda M: rank_p(M, 3))):
            hist = {}
            for p in prods:
                r = fn(p[idx])
                hist[r] = hist.get(r, 0) + 1
            out[(name, fld)] = hist
    # joint (alpha,beta) profile over Q
    joint = {}
    for p in prods:
        key = (rank_q(p[0]), rank_q(p[1]))
        joint[key] = joint.get(key, 0) + 1
    out["joint"] = joint
    # rank-2 alpha_t up to a non-zero scalar factor (over Q): number of classes
    # and the multiset of class sizes
    classes = {}
    for p in prods:
        if rank_q(p[0]) != 2:
            continue
        flat = [Fraction(x) for r in p[0] for x in r]
        lead = next(x for x in flat if x != 0)
        key = tuple(x / lead for x in flat)
        classes[key] = classes.get(key, 0) + 1
    sizes = {}
    for v in classes.values():
        sizes[v] = sizes.get(v, 0) + 1
    out["a2cls"] = f"{len(classes)} Klassen, Groessen " + hist_str(sizes) if classes else "-"
    return out


def hist_str(h):
    return "/".join(f"{k}:{h[k]}" for k in sorted(h, key=lambda x: (x is None, x)))


# ---------------------------------------------------------------- main


def short_name(prefix, fname):
    s = re.sub(r"[^a-z0-9]+", "-", fname.lower().rsplit(".", 1)[0]).strip("-")
    s = re.sub(r"^\d+x\d+x\d+-", "", s)
    s = (prefix + "-" + s)
    if len(s) > 60:
        s = s[:40] + "-" + hashlib.sha1(s.encode()).hexdigest()[:8]
    return s


def main():
    data, outdir, repo = sys.argv[1:4]
    os.makedirs(outdir, exist_ok=True)
    checker = os.path.join(repo, "pruefer", "python", "pruefer.py")
    jobs = []
    for f in sorted(os.listdir(os.path.join(repo, "verfahren"))):
        if re.match(r"3x2x\d+-r\d+-.*\.json$", f):
            jobs.append(("repo", os.path.join(repo, "verfahren", f), f"verfahren/{f}", read_project))
    for rel in open(os.path.join(data, "perm_liste.txt")).read().split():
        jobs.append(("perm", os.path.join(data, "perm", rel), "Perminov " + rel, read_perminov))
    if os.path.exists(os.path.join(data, "lac_liste.txt")):
        for rel in open(os.path.join(data, "lac_liste.txt")).read().split():
            jobs.append(("lac", os.path.join(data, "lac", rel), "Lacelle " + rel, read_perminov))
    for f in sorted(os.listdir(os.path.join(data, "lille"))):
        if f.endswith("_tensor.mpl"):
            jobs.append(("lille", os.path.join(data, "lille", f), "FMM-Lille " + f, read_lille))

    print("\t".join(["quelle", "sha256_quelle", "format_quelle", "m", "laenge", "umformung", "ring",
                     "pruefer", "alpha_Q", "beta_Q", "w_Q", "alpha_F2", "alpha_F3", "beta_F2", "beta_F3",
                     "alpha_beta_Q", "alpha_rang2_klassen_Q"]))
    for kind, path, label, reader in jobs:
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        try:
            dims, prods, ring, how_read = reader(path)
        except Skip as e:
            print("\t".join([label, sha, "uebersprungen: " + str(e), "-", "-", "-", "-", "NICHT GEPRUEFT"]), flush=True)
            continue
        except Parametric as e:
            print("\t".join([label, sha, "parametrisch (Eintrag " + str(e)[:40] + ")", "-", "-",
                             "-", "-", "NICHT GEPRUEFT (Pruefprogramm kennt keine Parameter)"]), flush=True)
            continue
        convs = to_32m(dims, prods)
        if not convs:
            print("\t".join([label, sha, "x".join(map(str, dims)), "-", str(len(prods)), "kein 3x2xm", "", "", ""]))
            continue
        for e, (d, p, how) in enumerate(convs):
            short = short_name(kind, os.path.basename(path)) + (f"-e{e + 1}" if len(convs) > 1 else "")
            jpath, ring_e = write_project(outdir, short, d, p, ring, label)
            res = subprocess.run([sys.executable, "-I", checker, jpath], capture_output=True, text=True)
            first = res.stdout.splitlines()[0] if res.stdout else "(keine Ausgabe)"
            verdict = first.split()[0]
            row = [label + (f" [Einbettung {e + 1}]" if len(convs) > 1 else ""), sha,
                   "x".join(map(str, dims)) + " (" + how_read + ")", str(d[2]), str(len(p)), how, ring_e,
                   verdict + f" (rc={res.returncode})"]
            if verdict == "ANGENOMMEN":
                pr = profile(p)
                row += [hist_str(pr[("a", "Q")]), hist_str(pr[("b", "Q")]), hist_str(pr[("c", "Q")]),
                        hist_str(pr[("a", "F2")]), hist_str(pr[("a", "F3")]),
                        hist_str(pr[("b", "F2")]), hist_str(pr[("b", "F3")]),
                        hist_str({f"{k[0]}{k[1]}": v for k, v in pr["joint"].items()}), pr["a2cls"]]
            print("\t".join(row), flush=True)


if __name__ == "__main__":
    main()
