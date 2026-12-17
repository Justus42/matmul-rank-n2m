# Außerhalb der Stufen, ungeprüft, kein Status.
"""Check (and with --schreibe-index write) the release folder for solven-eu/matmulcatalog.

The folder erkundung/katalog-export/freigabe-mmc/ is what matmulcatalog may fetch from this
repository: once the repository is wired, its sync imports every file that matches the path
pattern given at wiring, or that the index file lists, now and later. This script checks:

1. Pattern: over every file of the repository (tracked and untracked, not ignored), exactly
   the files in freigabe-mmc/schemes/ match PATTERN (the regular expression to give
   matmulcatalog, matched against the whole repository-relative path, as
   UpstreamSchemeRepo.parse does). Nothing else in the repository may match it. For
   comparison it also counts files that would match the same file name with any prefix.
2. Content: each scheme file is read as matmulcatalog reads the dense-rows layout
   (CONTRIBUTING.md: A n x m and B m x p row-major, C n x p column-major, product r is
   (sum u[r][x] A_x)(sum v[r][y] B_y) and adds w[r][z] times itself to C_z) and the
   matrix multiplication identity is checked exactly over Q. Format and rank in the file
   name must equal "n" and "m" in the file and the row counts; the class tag Q/Z/ZT must
   fit the coefficients.
3. Index: matmulcatalog-index.json parses with the rules of
   io.SchemeRepositoryIndex.parse (spec, licence, citation, layout, c_order; per scheme
   path, format, rank, class, sha256, claim), lists exactly the files of schemes/, and its
   sha256 values are those of the bytes as stored.

Usage: python3 pruefe-freigabe.py [--schreibe-index]
Standard library only. Exit 0 when every check passes.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REL = "erkundung/katalog-export/freigabe-mmc"
PATTERN = re.compile(r"erkundung/katalog-export/freigabe-mmc/schemes/(\d+)x(\d+)x(\d+)_m(\d+)_(ZT|Z|Q)\.json")
LOOSE = re.compile(r"(?:.*/)?(\d+)x(\d+)x(\d+)_m(\d+)_(ZT|Z|Q)\.json(?:\.gz)?")
INDEX = "matmulcatalog-index.json"

REPO = "https://github.com/Justus42/matmul-rank-n2m"
COMMIT = "0599b77ac64d9c50a2ed6e82860221038c405ffc"
PALOMAR = "PALOMAR-2026-12-16-000056"

# Release list: only what is checked in this repository and submitted to or registered on
# Palomar (README.md of this folder). Format (n, m, p) -> (rank, provenance note).
RELEASED = {}
for _m in range(13, 33):
    RELEASED[(2, 3, _m)] = 5 * _m - (2 * _m) // 25


def repo_root():
    return subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip()


def repo_files(root):
    out = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root)
    return sorted(set(p for p in out.decode("utf-8").split("\0") if p))


def coeff(x):
    if isinstance(x, bool):
        raise ValueError("boolean coefficient")
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, str) and re.fullmatch(r"-?\d+(/\d+)?", x):
        return Fraction(x)
    raise ValueError("coefficient %r is neither an integer nor a string a/b" % (x,))


def check_scheme(path, n, mm, p, rank, cls):
    """Return a list of problems (empty when the file is a correct scheme)."""
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    probs = []
    if doc.get("n") != [n, mm, p]:
        probs.append("n is %r, file name says %r" % (doc.get("n"), [n, mm, p]))
    if doc.get("m") != rank:
        probs.append("m is %r, file name says %d" % (doc.get("m"), rank))
    u, v, w = doc["u"], doc["v"], doc["w"]
    if not (len(u) == len(v) == len(w) == rank):
        probs.append("row counts %d/%d/%d, rank %d" % (len(u), len(v), len(w), rank))
        return probs
    na, nb, nc = n * mm, mm * p, n * p
    U = [[coeff(x) for x in row] for row in u]
    V = [[coeff(x) for x in row] for row in v]
    W = [[coeff(x) for x in row] for row in w]
    if any(len(r) != na for r in U) or any(len(r) != nb for r in V) or any(len(r) != nc for r in W):
        probs.append("row lengths do not fit the format")
        return probs
    allc = [x for M in (U, V, W) for r in M for x in r]
    integral = all(x.denominator == 1 for x in allc)
    ternary = integral and all(x in (-1, 0, 1) for x in allc)
    if cls == "Z" and not integral:
        probs.append("class Z but non-integer coefficients")
    if cls == "ZT" and not ternary:
        probs.append("class ZT but coefficients outside {-1, 0, 1}")
    # Exact identity: for all positions x of A, y of B, z of C,
    # sum_r U[r][x] V[r][y] W[r][z] = 1 if x = (i,j), y = (j,k), z = k*n + i, else 0.
    bad = 0
    nzU = [[(x, c) for x, c in enumerate(r) if c] for r in U]
    nzV = [[(y, c) for y, c in enumerate(r) if c] for r in V]
    nzW = [[(z, c) for z, c in enumerate(r) if c] for r in W]
    total = {}
    for t in range(rank):
        for x, a in nzU[t]:
            for y, b in nzV[t]:
                ab = a * b
                for z, c in nzW[t]:
                    key = (x, y, z)
                    total[key] = total.get(key, 0) + ab * c
    want = {}
    for i in range(n):
        for j in range(mm):
            for k in range(p):
                want[(i * mm + j, j * p + k, k * n + i)] = 1
    for key in set(total) | set(want):
        if total.get(key, 0) != want.get(key, 0):
            bad += 1
    if bad:
        probs.append("%d violated equations (dense rows, C column-major)" % bad)
    return probs


def build_index(entries):
    return {
        "spec": "matmulcatalog-index/1",
        "name": "matmul-rank-n2m: schemes released for matmulcatalog",
        "authors": ["Justus Jeserigk (coordinator; research and formalization by AI systems) "
                    "<https://orcid.org/0000-0002-4796-075X>"],
        "licence": "Apache-2.0",
        "citation": "Justus Jeserigk (coordinator; research and formalization by AI systems), "
                    "matmul-rank-n2m, 2026, %s. Lean proofs registered on Palomar as %s v1 "
                    "(https://palomar-registry.org/entry.html?id=%s&version=1), commit %s."
                    % (REPO, PALOMAR, PALOMAR, COMMIT),
        "layout": "dense-rows",
        "c_order": "column-major",
        "schemes": entries,
    }


def check_index(idx, files, root):
    """Rules of io.SchemeRepositoryIndex.parse, plus: lists exactly `files`, hashes match."""
    probs = []
    if idx.get("spec") != "matmulcatalog-index/1":
        probs.append("spec")
    for key in ("licence", "citation"):
        if not isinstance(idx.get(key), str) or not idx[key].strip():
            probs.append("%s is required" % key)
    if idx.get("layout") not in (None, "dense-rows", "sparse-rows", "catalog-sparse"):
        probs.append("layout")
    if idx.get("c_order") not in (None, "column-major", "row-major"):
        probs.append("c_order")
    listed = []
    for k, s in enumerate(idx.get("schemes", [])):
        where = "schemes[%d]" % k
        path = s.get("path")
        f = s.get("format")
        if not path:
            probs.append(where + ": path")
            continue
        listed.append(path)
        if not (isinstance(f, list) and len(f) == 3 and all(isinstance(d, int) and d > 0 for d in f)):
            probs.append(where + ": format")
        if not (isinstance(s.get("rank"), int) and s["rank"] > 0):
            probs.append(where + ": rank")
        if s.get("class") not in ("ZT", "Z", "Q"):
            probs.append(where + ": class")
        if s.get("claim") not in (None, "new", "rediscovery", "unknown"):
            probs.append(where + ": claim")
        mt = PATTERN.fullmatch(path)
        if not mt:
            probs.append(where + ": path %s does not match the pattern" % path)
        else:
            n, mm, p, r = (int(mt.group(g)) for g in range(1, 5))
            if [n, mm, p] != f or r != s.get("rank") or mt.group(5) != s.get("class"):
                probs.append(where + ": format/rank/class differ from the path")
        full = os.path.join(root, path)
        if not os.path.isfile(full):
            probs.append(where + ": %s does not exist" % path)
            continue
        sha = s.get("sha256")
        if not (isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{64}", sha)):
            probs.append(where + ": sha256 missing or not 64 hex")
        else:
            with open(full, "rb") as fh:
                if hashlib.sha256(fh.read()).hexdigest() != sha:
                    probs.append(where + ": sha256 differs from the bytes of %s" % path)
    if len(set(listed)) != len(listed):
        probs.append("duplicate paths")
    if sorted(listed) != sorted(files):
        probs.append("index lists %d files, the folder holds %d matching files" % (len(listed), len(files)))
    return probs


def main():
    root = repo_root()
    allfiles = repo_files(root)
    ok = True

    print("== 1. pattern over the whole repository (%d files)" % len(allfiles))
    print("   pattern: %s" % PATTERN.pattern)
    hits = [p for p in allfiles if PATTERN.fullmatch(p)]
    outside = [p for p in hits if not p.startswith(REL + "/schemes/")]
    in_folder = sorted(
        REL + "/schemes/" + n for n in os.listdir(os.path.join(HERE, "schemes")))
    stray = [p for p in in_folder if not PATTERN.fullmatch(p)]
    loose = [p for p in allfiles if LOOSE.fullmatch(p) and not PATTERN.fullmatch(p)]
    print("   matching files: %d, of them outside %s/schemes/: %d" % (len(hits), REL, len(outside)))
    print("   files in schemes/ that do not match: %d" % len(stray))
    print("   (same file name with any other prefix, not matched: %d, e.g. %s)"
          % (len(loose), loose[0] if loose else "-"))
    if outside or stray:
        ok = False
        for p in outside + stray:
            print("   PROBLEM: %s" % p)

    print("== 2. schemes, exact check over Q as matmulcatalog reads dense rows")
    entries = []
    for path in sorted(hits, key=lambda s: [int(x) for x in PATTERN.fullmatch(s).groups()[:4]]):
        n, mm, p, r = (int(g) for g in PATTERN.fullmatch(path).groups()[:4])
        cls = PATTERN.fullmatch(path).group(5)
        try:
            probs = check_scheme(os.path.join(root, path), n, mm, p, r, cls)
        except (KeyError, ValueError, TypeError) as e:
            probs = ["unreadable as dense rows: %r" % (e,)]
        if RELEASED.get((n, mm, p)) != r:
            probs.append("not on the release list of this script (README.md)")
        with open(os.path.join(root, path), "rb") as fh:
            raw = fh.read()
        try:
            doc = json.loads(raw)
        except ValueError:
            doc = {}
        print("   %-24s <%d,%d,%d> rank %3d  ring %-7s %s"
              % (os.path.basename(path), n, mm, p, r, doc.get("ring", "?"), "; ".join(probs) or "ok"))
        if probs:
            ok = False
        construction = doc.get("construction", "")
        entries.append({
            "path": path,
            "format": [n, mm, p],
            "rank": r,
            "class": cls,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "construction": "direct sum along the columns of B of " + construction,
            "claim": "new",
            "note": "ring %s; blocks are Lean-checked coefficient certificates of %s v1 "
                    "(%s, commit %s) and Hopcroft-Kerr blocks; found by AI systems"
                    % (doc.get("ring", "?"), PALOMAR, REPO, COMMIT),
        })

    index_path = os.path.join(HERE, INDEX)
    if "--schreibe-index" in sys.argv:
        with open(index_path, "w", encoding="ascii", newline="\n") as f:
            json.dump(build_index(entries), f, indent=1)
            f.write("\n")
        print("== wrote %s/%s" % (REL, INDEX))

    print("== 3. index %s/%s" % (REL, INDEX))
    with open(index_path, encoding="utf-8") as f:
        idx = json.load(f)
    probs = check_index(idx, hits, root)
    if json.loads(json.dumps(build_index(entries))) != idx:
        probs.append("index differs from what --schreibe-index would write")
    print("   %d schemes listed, licence %s: %s" % (len(idx.get("schemes", [])), idx.get("licence"),
                                                  "; ".join(probs) or "ok"))
    if probs:
        ok = False

    print("all OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
