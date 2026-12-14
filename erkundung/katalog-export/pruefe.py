# Außerhalb der Stufen, ungeprüft, kein Status.
"""Check rank-one decompositions of <3,2,m> (JSON files of this directory)
and matmul witnesses in the Leaps in Bounds YAML format against the Brent
equations of the matrix multiplication tensor, in exact arithmetic.

JSON convention (see the field "konvention" of each file): for all A (3x2),
B (2xm)
    A * B = sum_t <u_t, A> <v_t, B> w_t,
i.e. sum_t u_t[i][j] v_t[j'][l] w_t[i'][l'] = [i=i'][j=j'][l=l'] for all
indices (36 m^2 Brent equations).

YAML convention (Leaps in Bounds, format matmul, constant matmul-rank-n-m-p):
u is n x m, v is m x p, w is p x n and
    sum_t u_t[a][b] v_t[b'][c] w_t[c'][a'] = [a=a'][b=b'][c=c'].

Rings: Z, Z[1/2], Z[1/6] (fractions.Fraction), GF(2), GF(3) (integers mod p),
F2(t) (rational functions over GF(2); polynomials are Python ints, bit i =
coefficient of t^i). Standard library only.

Usage: python3 pruefe.py [files or directories ...]
       (default: bausteine/ and leaps-yaml/ next to this script)
"""

import json
import os
import re
import sys
from fractions import Fraction

# --- GF(2)[t] ----------------------------------------------------------------

def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a, b):
    if b == 0:
        raise ZeroDivisionError("polynomial division by zero")
    q = 0
    db = b.bit_length()
    while a and a.bit_length() >= db:
        s = a.bit_length() - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pdivmod(a, b)[1]
    return a


def plcm(a, b):
    return pdivmod(pmul(a, b), pgcd(a, b))[0]


def parse_poly(s):
    s = s.strip()
    if s.startswith("(") and s.endswith(")"):
        s = s[1:-1]
    r = 0
    for mono in s.split("+"):
        mono = mono.strip()
        if mono == "0":
            e = None
        elif mono == "1":
            e = 0
        elif mono == "t":
            e = 1
        else:
            mt = re.fullmatch(r"t\^(\d+)", mono)
            if not mt:
                raise ValueError("bad monomial %r" % mono)
            e = int(mt.group(1))
        if e is not None:
            r ^= 1 << e
    return r


def parse_ratfunc(s):
    """'P', '(P)/(Q)' or 'P/(Q)' -> (num, den)."""
    s = s.strip()
    depth = 0
    for i, ch in enumerate(s):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == "/" and depth == 0:
            num, den = parse_poly(s[:i]), parse_poly(s[i + 1:])
            if den == 0:
                raise ValueError("zero denominator in %r" % s)
            return num, den
    return parse_poly(s), 1


def only_t_and_t1(den):
    """True if den = t^a (t+1)^b."""
    for f in (2, 3):  # t, t+1
        while den != 1:
            q, r = pdivmod(den, f)
            if r:
                break
            den = q
    return den == 1

# --- rings ---------------------------------------------------------------------

FRACTION_RINGS = {"Z": set(), "Z[1/2]": {2}, "Z[1/6]": {2, 3}, "Q": None}
PRIME_RINGS = {"GF(2)": 2, "GF(3)": 3}


def only_primes(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


class Ring:
    """Parse entries of one ring and accumulate exact sums."""

    def __init__(self, name):
        self.name = name
        self.notes = []
        self.bad = 0

    def parse(self, s):
        name = self.name
        if name in FRACTION_RINGS:
            x = Fraction(s)
            primes = FRACTION_RINGS[name]
            if primes is not None and not only_primes(x.denominator, primes):
                self.bad += 1
            return x
        if name in PRIME_RINGS:
            p = PRIME_RINGS[name]
            x = int(s)
            if not 0 <= x < p:
                self.bad += 1
            return x % p
        if name == "F2(t)":
            num, den = parse_ratfunc(s)
            if not only_t_and_t1(den):
                self.bad += 1
            return (num, den)
        raise ValueError("unknown ring %r" % name)


def scale_factor_f2t(entries):
    """Common denominator of a list of (num, den); returns (L, list of polys)."""
    L = 1
    for (num, den) in entries:
        if num:
            L = plcm(L, den)
    return L, [pmul(num, pdivmod(L, den)[0]) if num else 0 for (num, den) in entries]


def brent(terms, ring, n, k, p, trace):
    """terms: list of (U, V, W) flat row-major lists of parsed entries.
    trace=False: JSON convention, U n x k, V k x p, W n x p, target [i=i'][j=j'][l=l'].
    trace=True: Leaps convention, U n x k, V k x p, W p x n, target [a=a'][b=b'][c=c'].
    Returns (number of equations, number of violated equations)."""
    name = ring.name
    scale = None
    if name == "F2(t)":
        # clear denominators factor by factor
        Lu, us = scale_factor_f2t([x for t in terms for x in t[0]])
        Lv, vs = scale_factor_f2t([x for t in terms for x in t[1]])
        Lw, ws = scale_factor_f2t([x for t in terms for x in t[2]])
        su, sv, sw = len(terms[0][0]), len(terms[0][1]), len(terms[0][2])
        terms = [(us[i * su:(i + 1) * su], vs[i * sv:(i + 1) * sv], ws[i * sw:(i + 1) * sw])
                 for i in range(len(terms))]
        scale = pmul(pmul(Lu, Lv), Lw)
        add = lambda a, b: a ^ b
        mul = pmul
        one, zero = scale, 0
    elif name in PRIME_RINGS:
        pr = PRIME_RINGS[name]
        add = lambda a, b: (a + b) % pr
        mul = lambda a, b: a * b % pr
        one, zero = 1, 0
    else:
        add = lambda a, b: a + b
        mul = lambda a, b: a * b
        one, zero = Fraction(1), Fraction(0)

    acc = {}
    for (U, V, W) in terms:
        nu = [(x, c) for x, c in enumerate(U) if c != zero]
        nv = [(y, c) for y, c in enumerate(V) if c != zero]
        nw = [(z, c) for z, c in enumerate(W) if c != zero]
        for x, cu in nu:
            for y, cv in nv:
                cuv = mul(cu, cv)
                if cuv == zero:
                    continue
                for z, cw in nw:
                    key = (x, y, z)
                    acc[key] = add(acc.get(key, zero), mul(cuv, cw))

    def target(x, y, z):
        if not trace:
            i, j = divmod(x, k)
            j2, l = divmod(y, p)
            i2, l2 = divmod(z, p)
            return i == i2 and j == j2 and l == l2
        a, b = divmod(x, k)
        b2, c = divmod(y, p)
        c2, a2 = divmod(z, n)
        return a == a2 and b == b2 and c == c2

    bad = 0
    for key, val in acc.items():
        if val != (one if target(*key) else zero):
            bad += 1
    # diagonal positions never reached by any product
    if trace:
        diag = [(a * k + b, b * p + c, c * n + a)
                for a in range(n) for b in range(k) for c in range(p)]
    else:
        diag = [(i * k + j, j * p + l, i * p + l)
                for i in range(n) for j in range(k) for l in range(p)]
    bad += sum(1 for key in diag if key not in acc)
    equations = (n * k) * (k * p) * (n * p)
    return equations, bad


# --- JSON files ------------------------------------------------------------------

def check_json_data(data):
    """Check a decomposition given as a dict in the JSON format of this
    directory. Returns (ok, one-line report)."""
    n, k, m = data["format"]
    ring = Ring(data["ring"])
    terms = []
    shape_ok = True
    for t in data["summanden"]:
        U, V, W = t["u"], t["v"], t["w"]
        if (len(U) != n or any(len(r) != k for r in U) or len(V) != k
                or any(len(r) != m for r in V) or len(W) != n
                or any(len(r) != m for r in W)):
            shape_ok = False
            break
        terms.append(([ring.parse(x) for r in U for x in r],
                      [ring.parse(x) for r in V for x in r],
                      [ring.parse(x) for r in W for x in r]))
    if not shape_ok:
        return False, "Matrixformate falsch"
    count_ok = len(terms) == data["rang"]
    eq, bad = brent(terms, ring, n, k, m, trace=False)
    ok = count_ok and bad == 0 and ring.bad == 0
    msg = ("<%d,%d,%d> Ring %-7s Summanden %3d (Rang-Feld %3d)  Brent-Gleichungen %6d, "
           "verletzt %d, Einträge außerhalb des Rings %d  -> %s"
           % (n, k, m, data["ring"], len(terms), data["rang"], eq, bad, ring.bad,
              "OK" if ok else "FEHLER"))
    return ok, msg


def check_json(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return check_json_data(data)

# --- Leaps in Bounds YAML (only the fields written by this directory) -----------

def check_yaml(path):
    text = open(path, encoding="utf-8").read()
    mc = re.search(r"^constant:\s*matmul-rank-(\d+)-(\d+)-(\d+)\s*$", text, re.M)
    mv = re.search(r"^value:\s*(\d+)\s*$", text, re.M)
    md = re.search(r"^\s+data:\s*\|\s*\n((?:\s{4,}.*\n?)+)", text, re.M)
    if not (mc and mv and md and re.search(r"^\s+format:\s*matmul\s*$", text, re.M)):
        return False, "YAML-Felder nicht gefunden"
    n, k, p = (int(x) for x in mc.groups())
    value = int(mv.group(1))
    ring = Ring("Q")
    terms = []
    for line in md.group(1).splitlines():
        if not line.strip():
            continue
        parts = line.split(";")
        if len(parts) != 3:
            return False, "Zeile ohne drei Matrizen"
        U, V, W = ([ring.parse(x) for x in part.split()] for part in parts)
        if len(U) != n * k or len(V) != k * p or len(W) != p * n:
            return False, "Matrixformate falsch"
        terms.append((U, V, W))
    eq, bad = brent(terms, ring, n, k, p, trace=True)
    ok = bad == 0 and len(terms) <= value
    return ok, ("matmul-rank-%d-%d-%d  Zeilen %3d (value %3d)  Brent-Gleichungen %6d, "
                "verletzt %d  -> %s" % (n, k, p, len(terms), value, eq, bad,
                                        "OK" if ok else "FEHLER"))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    args = sys.argv[1:] or [os.path.join(here, "bausteine"), os.path.join(here, "leaps-yaml")]
    files = []
    for a in args:
        if os.path.isdir(a):
            files += sorted(os.path.join(a, f) for f in os.listdir(a)
                            if f.endswith((".json", ".yml", ".yaml")))
        else:
            files.append(a)
    all_ok = True
    for f in files:
        ok, msg = (check_yaml if f.endswith((".yml", ".yaml")) else check_json)(f)
        all_ok &= ok
        print("%-36s %s" % (os.path.basename(f), msg))
    print("Gesamt: %s (%d Dateien)" % ("alle OK" if all_ok else "FEHLER", len(files)))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
