#!/usr/bin/env python3
"""Second checker for the Pappus certificates of stage 16 (task S16-02).

Checks every listed file under erkundung/steigung-fuenf/pappus/:

1. SHA-256 of the raw file bytes against the fixed table below.
   A file with a different hash is not checked further.
2. Number domain from the field `ring`.
3. All (nk)(km)(nm) Brent equations
       sum_r u_r[i][j] * v_r[j'][l] * w_r[i'][l'] = [i=i'][j=j'][l=l']
   (verfahren/README.md, section 2; `w` is not transposed), plus
   rank == len(products) and n, k, m, rank matching the file name.
4. Deviations from the format of verfahren/README.md are reported as
   findings; the equations are checked anyway whenever the shapes allow.

Exact arithmetic only. No floating point number is ever created:
JSON numbers with a fraction or exponent are kept as strings and reported.

Every file is computed on two paths; both must agree.
First path, domains and how they are computed:
  Q, Z      Python integers after multiplying u, v and w each by the lcm of
            all their denominators (Du, Dv, Dw); the target on the diagonal
            is then Du*Dv*Dw instead of 1. Exact, since Q is a field.
  GF(p)     Python integers, reduced mod p at the end.
  GF(4)     polynomials over GF(2) in X stored as int bit masks
            (bit i = coefficient of X^i), carry-less multiplication,
            reduced modulo the polynomial given in `ring` at the end.
  F2(t),    rational functions over GF(2): every coefficient is parsed into
  F2[t,..]  a reduced fraction p/q of GF(2)[t] polynomials (int bit masks);
            u, v, w are multiplied by the lcm of their denominators, the sums
            are computed in GF(2)[t], the diagonal target is Du*Dv*Dw.
Second path: the same sums directly with field elements, reduced after every
operation (fractions.Fraction for Q and Z, residues for GF(p), reduced
residues mod the defining polynomial for GF(4), reduced fractions of GF(2)[t]
polynomials for F2(t)).

Usage (from the repository root):
    python3 -I pruefer/zweitpruefung-s16/pruefe.py
    python3 -I pruefer/zweitpruefung-s16/pruefe.py --selbsttest
    python3 -I pruefer/zweitpruefung-s16/pruefe.py --gegenprobe
        (additionally changes single coefficients of each file in memory and
        requires every change to be caught as a violation)
    python3 -I pruefer/zweitpruefung-s16/pruefe.py FILE.json ...   (checks
        only the named files; their base names must be in the table)

Exit code 0 if every file has the expected hash and satisfies all Brent
equations, 1 otherwise (format findings alone do not change the exit code).
Python 3 standard library only.
"""

import datetime
from fractions import Fraction
import hashlib
import json
import os
import re
import sys
import time

# ---------------------------------------------------------------------------
# Fixed table from the task (state of main at commit 9375494).
# ---------------------------------------------------------------------------

EXPECTED_SHA256 = {
    "3x2x13-r64-f2t-g2-readable.json": "e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e",
    "3x2x13-r64-q-from3.json": "e3919a9e7778e2ca87ec2d44c54d1b5c3301a558be723178a4ddf9680d677687",
    "3x2x14-r69-f2t-m7.json": "ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2",
    "3x2x14-r69-q-m7.json": "e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec",
    "3x2x15-r74-f2t.json": "6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15",
    "3x2x15-r74-gf3.json": "ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b",
    "3x2x15-r74-gf4.json": "bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b",
    "3x2x15-r74-q.json": "9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1",
    "3x2x16-r79-f2t.json": "830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d",
    "3x2x16-r79-gf2.json": "ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef",
    "3x2x16-r79-gf3.json": "9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467",
    "3x2x16-r79-gf4.json": "bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902",
    "3x2x16-r79-q.json": "2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93",
    "3x2x17-r84-gf2.json": "88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70",
    "3x2x18-r89-gf2.json": "897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c",
    "3x2x25-r123-f2t-f27.json": "906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99",
    "3x2x25-r123-gf3-f27.json": "fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35",
    "3x2x25-r123-q-f27.json": "be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2",
}

DEFAULT_DIR = os.path.join("erkundung", "steigung-fuenf", "pappus")


class Unreadable(Exception):
    """The file (or a part of it) cannot be read unambiguously."""


# ---------------------------------------------------------------------------
# Integer helpers
# ---------------------------------------------------------------------------

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a // gcd(a, b) * b


def is_prime_u64(n):
    """Deterministic Miller-Rabin, valid for all n < 2^64."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime_factors(n, limit=10 ** 6):
    """Prime factors of n > 0 by trial division up to `limit`.
    Returns (sorted list of primes, unfactored rest or 1)."""
    out = []
    p = 2
    while p * p <= n and p <= limit:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    rest = 1
    if n > 1:
        # no prime factor <= min(limit, sqrt(n)) is left in n
        if n < (limit + 1) * (limit + 1) or (n < 2 ** 64 and is_prime_u64(n)):
            out.append(n)
        else:
            rest = n
    return sorted(out), rest


# ---------------------------------------------------------------------------
# Polynomials over GF(2) as int bit masks (bit i = coefficient of x^i)
# ---------------------------------------------------------------------------

def deg2(a):
    return a.bit_length() - 1  # deg(0) = -1


def clmul(a, b):
    if a.bit_length() < b.bit_length():
        a, b = b, a
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a, b):
    if b == 0:
        raise ZeroDivisionError("division by the zero polynomial")
    q = 0
    db = deg2(b)
    while a and deg2(a) >= db:
        s = deg2(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pmod(a, b):
    return pdivmod(a, b)[1]


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def plcm(a, b):
    return clmul(pdivmod(a, pgcd(a, b))[0], b)


def ppow(a, e):
    r = 1
    while e:
        if e & 1:
            r = clmul(r, a)
        a = clmul(a, a)
        e >>= 1
    return r


def pstr(a, var="t"):
    if a == 0:
        return "0"
    terms = []
    for i in range(deg2(a), -1, -1):
        if (a >> i) & 1:
            if i == 0:
                terms.append("1")
            elif i == 1:
                terms.append(var)
            else:
                terms.append("%s^%d" % (var, i))
    return "+".join(terms)


def pfactor(a):
    """Factor a nonzero GF(2) polynomial into irreducibles by trial division.
    Returns a sorted list of (irreducible, multiplicity)."""
    if a == 0:
        raise ValueError("cannot factor 0")
    out = []
    d = 2  # the polynomial x
    while a != 1 and 2 * deg2(d) <= deg2(a):
        if pmod(a, d) == 0:
            e = 0
            while pmod(a, d) == 0:
                a = pdivmod(a, d)[0]
                e += 1
            out.append((d, e))  # d is irreducible: all smaller factors are gone
        d += 1
    if a != 1:
        for i, (f, e) in enumerate(out):
            if f == a:
                out[i] = (f, e + 1)
                break
        else:
            out.append((a, 1))
    return sorted(out, key=lambda fe: (deg2(fe[0]), fe[0]))


def pirreducible(a):
    return deg2(a) >= 1 and pfactor(a) == [(a, 1)]


def fstr(factors, var="t"):
    parts = []
    for f, e in factors:
        s = pstr(f, var)
        if "+" in s:
            s = "(" + s + ")"
        parts.append(s if e == 1 else "%s^%d" % (s, e))
    return "*".join(parts) if parts else "1"


# ---------------------------------------------------------------------------
# Rational functions over GF(2): reduced pairs (num, den), den != 0
# ---------------------------------------------------------------------------

def rnorm(n, d):
    if d == 0:
        raise ZeroDivisionError("denominator is the zero polynomial")
    g = pgcd(n, d)
    return pdivmod(n, g)[0], pdivmod(d, g)[0]


def radd(a, b):
    return rnorm(clmul(a[0], b[1]) ^ clmul(b[0], a[1]), clmul(a[1], b[1]))


def rmul(a, b):
    return rnorm(clmul(a[0], b[0]), clmul(a[1], b[1]))


def rdiv(a, b):
    if b[0] == 0:
        raise ZeroDivisionError("division by zero")
    return rnorm(clmul(a[0], b[1]), clmul(a[1], b[0]))


def rpow(a, e):
    return (ppow(a[0], e), ppow(a[1], e))


class ExprParser:
    """Strict recursive-descent parser for expressions over GF(2)(var):

        expr   := term (('+' | '-') term)*
        term   := factor (('*' | '/') factor)*
        factor := atom ('^' INT)?
        atom   := INT | var | '(' expr ')'

    INT is [0-9]+ in ASCII; integer constants are reduced mod 2, exponents
    are taken as written. No spaces, no other characters. Every '/' that
    is written is recorded with the polynomial value of its right operand
    when that operand is a polynomial (for the list of written denominators).
    """

    def __init__(self, text, var="t"):
        self.s = text
        self.i = 0
        self.var = var
        self.written_dens = []
        self.used_minus = False

    def error(self, msg):
        raise Unreadable("Ausdruck %r: %s (Stelle %d)" % (self.s, msg, self.i))

    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else ""

    def parse(self):
        if not self.s:
            self.error("leer")
        v = self.expr()
        if self.i != len(self.s):
            self.error("unerwartetes Zeichen %r" % self.peek())
        return v

    def expr(self):
        v = self.term()
        while self.peek() in ("+", "-"):
            if self.peek() == "-":
                self.used_minus = True
            self.i += 1
            v = radd(v, self.term())
        return v

    def term(self):
        v = self.factor()
        while self.peek() in ("*", "/"):
            op = self.peek()
            self.i += 1
            w = self.factor()
            if op == "*":
                v = rmul(v, w)
            else:
                if w[0] == 0:
                    self.error("Division durch 0")
                if w[1] == 1:
                    self.written_dens.append(w[0])
                v = rdiv(v, w)
        return v

    def integer(self):
        j = self.i
        while self.peek() and self.peek() in "0123456789":
            self.i += 1
        if j == self.i:
            self.error("Zahl erwartet")
        return int(self.s[j:self.i])

    def factor(self):
        v = self.atom()
        if self.peek() == "^":
            self.i += 1
            v = rpow(v, self.integer())
        return v

    def atom(self):
        c = self.peek()
        if c == "(":
            self.i += 1
            v = self.expr()
            if self.peek() != ")":
                self.error("')' erwartet")
            self.i += 1
            return v
        if c == self.var:
            self.i += 1
            return (2, 1)
        if c and c in "0123456789":
            return (self.integer() % 2, 1)
        self.error("unerwartetes Zeichen %r" % c)


def parse_poly(text, var):
    p = ExprParser(text, var)
    n, d = p.parse()
    if d != 1:
        raise Unreadable("%r ist kein Polynom" % text)
    return n


# ---------------------------------------------------------------------------
# Strict JSON reading (verfahren/README.md, 9.1)
# ---------------------------------------------------------------------------

class FloatLiteral:
    """A JSON number with fraction or exponent, kept as its text."""

    def __init__(self, text):
        self.text = text

    def __repr__(self):
        return "FloatLiteral(%s)" % self.text


SURROGATE = re.compile("[\ud800-\udfff]")


def strict_json(raw, findings):
    if raw.startswith(b"\xef\xbb\xbf"):
        findings.append("Byte-Order-Mark am Anfang (9.1.1)")
        raw = raw[3:]
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as e:
        raise Unreadable("kein gültiges UTF-8: %s" % e)

    dups = []

    def hook(pairs):
        seen = set()
        for key, _ in pairs:
            if key in seen:
                dups.append(key)
            seen.add(key)
        return dict(pairs)

    floats = []

    def on_float(s):
        floats.append(s)
        return FloatLiteral(s)

    def on_constant(s):
        raise Unreadable("JSON-Konstante %s (9.1.1)" % s)

    try:
        data = json.loads(text, object_pairs_hook=hook, parse_float=on_float,
                          parse_constant=on_constant)
    except json.JSONDecodeError as e:
        raise Unreadable("kein gültiges JSON: %s" % e)
    if dups:
        findings.append("doppelte Schlüssel %s (9.1.2); gelesen wurde jeweils der letzte Wert"
                        % sorted(set(dups)))
    if floats:
        findings.append("JSON-Zahlen mit Dezimalpunkt oder Exponent: %s" % floats[:5])

    def walk(x):
        if isinstance(x, str):
            if SURROGATE.search(x):
                findings.append("einzelnes Surrogat in Zeichenkette (9.1.3)")
        elif isinstance(x, dict):
            for k, v in x.items():
                walk(k)
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(data)
    if not isinstance(data, dict):
        raise Unreadable("oberster JSON-Wert ist kein Objekt (9.1.5)")
    return data


# ---------------------------------------------------------------------------
# Number domains
# ---------------------------------------------------------------------------

COEFF_RE = re.compile(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", re.ASCII)
INT_COEFF_RE = re.compile(r"-?(0|[1-9][0-9]*)", re.ASCII)


class Domain:
    """Base class. `prepare(products)` turns the coefficient strings of all
    products into computation values; `kind` selects the engine:
    'int'  : + and *, final value reduced mod self.modulus if set;
    'gf2x' : XOR and carry-less *, final value reduced mod self.modulus if set.
    After prepare, self.target is the required diagonal value (after the final
    reduction) and every off-diagonal value must be 0.
    """
    kind = None
    modulus = None
    label = ""

    def report_lines(self):
        return []


class RationalDomain(Domain):
    kind = "int"

    def __init__(self, integral, findings):
        self.integral = integral
        self.findings = findings
        self.label = "ℤ" if integral else "ℚ"
        self.dens = set()

    def parse(self, s):
        if not isinstance(s, str):
            raise Unreadable("Koeffizient ist keine Zeichenkette: %r" % (s,))
        if not COEFF_RE.fullmatch(s):
            raise Unreadable("Koeffizient %r passt nicht zum Ausdruck aus Abschnitt 3" % s)
        if self.integral and "/" in s:
            raise Unreadable("Bruchstrich bei ring Z: %r" % s)
        if "/" in s:
            a, b = s.split("/")
            a, b = int(a), int(b)
        else:
            a, b = int(s), 1
        g = gcd(a, b)
        a, b = a // g, b // g
        if b != 1:
            self.dens.add(b)
        return a, b

    def prepare(self, mats):
        parsed = [[[self.parse(x) for x in row] for row in mat] for mat in mats]
        D = 1
        for mat in parsed:
            for row in mat:
                for a, b in row:
                    D = lcm(D, b)
        out = [[[a * (D // b) for a, b in row] for row in mat] for mat in parsed]
        return out, D

    def finish(self, Du, Dv, Dw):
        self.target = Du * Dv * Dw
        self.scale = (Du, Dv, Dw)

    def report_lines(self):
        primes = set()
        rest = []
        for d in self.dens:
            ps, r = prime_factors(d)
            primes.update(ps)
            if r != 1:
                rest.append(r)
        lines = ["Nenner (gekürzt): %s" % (sorted(self.dens) if self.dens else "keine")]
        lines.append("Primteiler der Nenner: %s" % (sorted(primes) if primes else "keine"))
        if rest:
            lines.append("nicht zerlegte Restfaktoren: %s" % rest)
        self.primes = sorted(primes)
        return lines


class PrimeFieldDomain(Domain):
    kind = "int"

    def __init__(self, p):
        self.modulus = p
        self.label = "GF(%d)" % p
        self.out_of_range = 0

    def prepare(self, mats):
        out = []
        for mat in mats:
            m2 = []
            for row in mat:
                r2 = []
                for s in row:
                    if not isinstance(s, str):
                        raise Unreadable("Koeffizient ist keine Zeichenkette: %r" % (s,))
                    if not INT_COEFF_RE.fullmatch(s):
                        raise Unreadable("Koeffizient %r ist keine ganze Zahl nach Abschnitt 3" % s)
                    v = int(s)
                    if not 0 <= v < self.modulus:
                        self.out_of_range += 1
                    r2.append(v % self.modulus)
                m2.append(r2)
            out.append(m2)
        return out, 1

    def finish(self, Du, Dv, Dw):
        self.target = 1

    def report_lines(self):
        if self.out_of_range:
            return ["%d Koeffizienten außerhalb 0..%d, mod %d reduziert"
                    % (self.out_of_range, self.modulus - 1, self.modulus)]
        return []


class GF2ExtDomain(Domain):
    """GF(2^d) = GF(2)[X]/(f) with an explicit integer encoding."""
    kind = "gf2x"

    def __init__(self, q, f, encoding, ring_text):
        self.modulus = f
        self.encoding = encoding  # dict str -> bit mask
        self.label = "GF(%d) = GF(2)[X]/(%s), Kodierung %s" % (
            q, pstr(f, "X"),
            ", ".join("%s = %s" % (k, pstr(v, "X")) for k, v in sorted(encoding.items())))

    def prepare(self, mats):
        out = []
        for mat in mats:
            m2 = []
            for row in mat:
                r2 = []
                for s in row:
                    if not isinstance(s, str) or s not in self.encoding:
                        raise Unreadable("Koeffizient %r gehört nicht zur Kodierung" % (s,))
                    r2.append(self.encoding[s])
                m2.append(r2)
            out.append(m2)
        return out, 1

    def finish(self, Du, Dv, Dw):
        self.target = 1


class F2tDomain(Domain):
    """Rational functions over GF(2) in one variable.
    If `allowed` is not None (ring F2[t, 1/(...)]), every reduced denominator
    must be a product of the irreducible factors listed in `allowed`."""
    kind = "gf2x"

    def __init__(self, var, allowed, ring_label):
        self.var = var
        self.allowed = allowed  # set of irreducible bit masks or None
        self.label = ring_label
        self.reduced_dens = {}   # reduced denominator -> count of coefficients
        self.written_dens = {}   # denominator as written after '/' -> count
        self.not_reduced = 0
        self.minus = 0
        self.cache = {}
        self.violations_allowed = []

    def parse(self, s):
        if not isinstance(s, str):
            raise Unreadable("Koeffizient ist keine Zeichenkette: %r" % (s,))
        if s in self.cache:
            val, wd, nr, mi = self.cache[s]
        else:
            p = ExprParser(s, self.var)
            val = p.parse()
            wd = list(p.written_dens)
            mi = p.used_minus
            nr = False
            if len(wd) == 1:
                # written as (A)/(B): is it reduced as written?
                m = re.fullmatch(r"\((.*)\)/\((.*)\)", s)
                if m:
                    a = parse_poly(m.group(1), self.var)
                    b = parse_poly(m.group(2), self.var)
                    nr = pgcd(a, b) != 1
            self.cache[s] = (val, wd, nr, mi)
        n, d = val
        if d != 1:
            self.reduced_dens[d] = self.reduced_dens.get(d, 0) + 1
        for w in wd:
            self.written_dens[w] = self.written_dens.get(w, 0) + 1
        if nr:
            self.not_reduced += 1
        if mi:
            self.minus += 1
        return val

    def prepare(self, mats):
        parsed = [[[self.parse(x) for x in row] for row in mat] for mat in mats]
        D = 1
        for mat in parsed:
            for row in mat:
                for n, d in row:
                    D = plcm(D, d)
        out = [[[clmul(n, pdivmod(D, d)[0]) for n, d in row] for row in mat] for mat in parsed]
        return out, D

    def finish(self, Du, Dv, Dw):
        self.target = clmul(clmul(Du, Dv), Dw)
        self.scale = (Du, Dv, Dw)

    def factor_table(self):
        """Irreducible factors over all reduced denominators with the maximal
        multiplicity in a single denominator and the number of distinct
        denominators that contain them."""
        tab = {}
        for d in self.reduced_dens:
            for f, e in pfactor(d):
                mx, cnt = tab.get(f, (0, 0))
                tab[f] = (max(mx, e), cnt + 1)
        return tab

    def report_lines(self):
        v = self.var
        lines = []
        dens = sorted(self.reduced_dens, key=lambda d: (deg2(d), d))
        lines.append("verschiedene Nenner nach Kürzen: %d" % len(dens))
        for d in dens:
            lines.append("  Nenner %s = %s  (%d Koeffizienten)"
                         % (pstr(d, v), fstr(pfactor(d), v), self.reduced_dens[d]))
        wd = sorted(self.written_dens, key=lambda d: (deg2(d), d))
        if set(wd) != set(dens):
            lines.append("verschiedene Nenner wie geschrieben: %d" % len(wd))
            for d in wd:
                lines.append("  geschrieben %s = %s  (%d Koeffizienten)"
                             % (pstr(d, v), fstr(pfactor(d), v), self.written_dens[d]))
        else:
            lines.append("Nenner wie geschrieben: dieselben")
        tab = self.factor_table()
        lines.append("irreduzible Nennerfaktoren: %s" % (
            ", ".join("%s (Grad %d, höchste Vielfachheit %d)" % (pstr(f, v), deg2(f), tab[f][0])
                      for f in sorted(tab, key=lambda f: (deg2(f), f))) or "keine"))
        if self.not_reduced:
            lines.append("%d Koeffizienten als ungekürzter Bruch geschrieben" % self.not_reduced)
        if self.minus:
            lines.append("%d Koeffizienten mit '-' (in Charakteristik 2 gleich '+')" % self.minus)
        return lines


def parse_ring(ring, data, findings):
    """Return a Domain for the `ring` string; deviations from section 4 of
    verfahren/README.md go to `findings`. Raises Unreadable if no unambiguous
    reading exists."""
    if not isinstance(ring, str):
        raise Unreadable("ring ist keine Zeichenkette")
    if ring == "Z":
        return RationalDomain(True, findings)
    if ring == "Q":
        return RationalDomain(False, findings)
    m = re.fullmatch(r"GF\(([1-9][0-9]*)\)", ring, re.ASCII)
    if m:
        p = int(m.group(1))
        if p >= 2 ** 64 or not is_prime_u64(p):
            raise Unreadable("GF(%d): kein Primkörper nach 9.6.2" % p)
        return PrimeFieldDomain(p)

    findings.append("ring %r liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))"
                    % ring)

    # GF(2^d) with an explicit encoding, e.g. "GF(4), 2 = X, 3 = X+1, X^2 = X+1"
    m = re.fullmatch(r"GF\(([1-9][0-9]*)\)((?:, [^,]+)+)", ring, re.ASCII)
    if m:
        q = int(m.group(1))
        d = q.bit_length() - 1
        if q < 4 or q != 1 << d:
            raise Unreadable("ring %r: nur GF(2^d) mit Kodierung wird gelesen" % ring)
        clauses = [c.strip() for c in m.group(2).split(",") if c.strip()]
        f = None
        enc = {"0": 0, "1": 1}
        for c in clauses:
            mm = re.fullmatch(r"X\^([0-9]+) = (.+)", c, re.ASCII)
            if mm:
                if int(mm.group(1)) != d or f is not None:
                    raise Unreadable("ring %r: Klausel %r" % (ring, c))
                rhs = parse_poly(mm.group(2), "X")
                if deg2(rhs) >= d:
                    raise Unreadable("ring %r: Klausel %r" % (ring, c))
                f = (1 << d) ^ rhs
                continue
            mm = re.fullmatch(r"([0-9]+) = (.+)", c, re.ASCII)
            if mm:
                key = mm.group(1)
                if key in enc:
                    raise Unreadable("ring %r: Kodierung von %s doppelt" % (ring, key))
                enc[key] = parse_poly(mm.group(2), "X")
                continue
            raise Unreadable("ring %r: Klausel %r nicht lesbar" % (ring, c))
        if f is None:
            raise Unreadable("ring %r: kein definierendes Polynom" % ring)
        if not pirreducible(f):
            raise Unreadable("ring %r: %s ist nicht irreduzibel" % (ring, pstr(f, "X")))
        vals = sorted(pmod(v, f) for v in enc.values())
        if vals != list(range(q)):
            raise Unreadable("ring %r: Kodierung ist keine Bijektion auf GF(%d)" % (ring, q))
        enc = {k: pmod(v, f) for k, v in enc.items()}
        return GF2ExtDomain(q, f, enc, ring)

    # F2(t), with free descriptive text after the first comma
    m = re.fullmatch(r"F2\(([a-z])\)(, .*)?", ring, re.ASCII)
    if m:
        var = m.group(1)
        if m.group(2) is not None:
            desc = m.group(2)[2:]
            known = "polynomial expressions with coefficients mod 2, ^ denotes exponent"
            if desc != known:
                raise Unreadable("ring %r: Beschreibung nicht bekannt" % ring)
        return F2tDomain(var, None, "𝔽₂(%s), rationale Funktionen über GF(2)" % var)

    # F2[t, 1/(P)]: localisation of GF(2)[t] at P
    m = re.fullmatch(r"F2\[([a-z]),1/\((.+)\)\]", ring, re.ASCII)
    if m:
        var = m.group(1)
        P = parse_poly(m.group(2), var)
        if P == 0:
            raise Unreadable("ring %r: Nenner 0" % ring)
        allowed = {f for f, _ in pfactor(P)} if deg2(P) > 0 else set()
        return F2tDomain(var, allowed, "𝔽₂[%s, 1/(%s)] = 𝔽₂[%s, 1/(%s)], Teilring von 𝔽₂(%s)"
                         % (var, m.group(2), var, fstr(pfactor(P), var), var))

    raise Unreadable("ring %r nicht lesbar" % ring)


# ---------------------------------------------------------------------------
# Format checks (verfahren/README.md, sections 3, 5, 6, 9)
# ---------------------------------------------------------------------------

TOP_KEYS = ["format_version", "id", "n", "k", "m", "rank", "ring", "origin",
            "claim", "notes", "products"]
TOP_REQUIRED = {"format_version", "id", "n", "k", "m", "rank", "ring", "origin", "products"}
ORIGIN_KEYS = ["source", "method", "created", "created_by", "derived_from"]
ORIGIN_REQUIRED = {"source", "method", "created", "created_by"}
ID_RE = re.compile(r"([1-9][0-9]*)x([1-9][0-9]*)x([1-9][0-9]*)-r([1-9][0-9]*)-([a-z0-9]+(-[a-z0-9]+)*)",
                   re.ASCII)
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", re.ASCII)


def is_json_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def nonblank(s):
    return isinstance(s, str) and s.strip(" \t\n\r") != ""


def format_checks(data, fname, findings):
    """Report deviations from the format. Return (n, k, m, rank) as read
    from the file (None where unusable)."""
    extra = [k for k in data if k not in TOP_KEYS]
    if extra:
        findings.append("zusätzliche Schlüssel auf oberster Ebene: %s (9.2.1)" % extra)
    missing = sorted(TOP_REQUIRED - set(data))
    if missing:
        findings.append("fehlende Pflichtfelder: %s" % missing)

    dims = {}
    for key in ("format_version", "n", "k", "m", "rank"):
        if key not in data:
            dims[key] = None
            continue
        v = data[key]
        if not is_json_int(v) or v < 1:
            findings.append("%s ist keine Ganzzahl >= 1: %r (9.2.2)" % (key, v))
            dims[key] = None
        else:
            dims[key] = v
    if dims["format_version"] not in (None, 1):
        findings.append("format_version ist %r, nicht 1" % dims["format_version"])
    if dims["k"] not in (None, 2):
        findings.append("k ist %r, im Projekt immer 2" % dims["k"])

    # file name and id (9.4)
    if not fname.endswith(".json"):
        findings.append("Dateiname endet nicht auf .json")
        stem = fname
    else:
        stem = fname[:-5]
    fm = ID_RE.fullmatch(stem)
    if not fm:
        findings.append("Dateiname %r passt nicht zur Form aus 9.4.2" % fname)
    else:
        fn = tuple(int(fm.group(i)) for i in range(1, 5))
        have = (dims["n"], dims["k"], dims["m"], dims["rank"])
        if fn != have:
            findings.append("Dateiname nennt n,k,m,rank = %s, Datei hat %s" % (fn, have))
    if "id" in data:
        idv = data["id"]
        if not isinstance(idv, str):
            findings.append("id ist keine Zeichenkette")
        else:
            if idv != stem:
                findings.append("id %r weicht vom Dateinamen %r ab (9.4.1)" % (idv, stem))
            im = ID_RE.fullmatch(idv)
            if not im:
                findings.append("id %r passt nicht zur Form aus 9.4.2" % idv)
            else:
                iv = tuple(int(im.group(i)) for i in range(1, 5))
                have = (dims["n"], dims["k"], dims["m"], dims["rank"])
                if iv != have:
                    findings.append("id nennt n,k,m,rank = %s, Datei hat %s" % (iv, have))

    # origin (3, 9.2.3, 9.2.4, 9.2.5, 9.3)
    if "origin" in data:
        o = data["origin"]
        if not isinstance(o, dict):
            findings.append("origin ist kein Objekt")
        else:
            ex = [k for k in o if k not in ORIGIN_KEYS]
            if ex:
                findings.append("zusätzliche Schlüssel in origin: %s" % ex)
            ms = sorted(ORIGIN_REQUIRED - set(o))
            if ms:
                findings.append("fehlende Pflichtfelder in origin: %s" % ms)
            for k, v in o.items():
                if not nonblank(v):
                    findings.append("origin.%s ist keine nichtleere Zeichenkette: %r" % (k, v))
            c = o.get("created")
            if isinstance(c, str):
                ok = False
                if DATE_RE.fullmatch(c):
                    y, mo, d = int(c[0:4]), int(c[5:7]), int(c[8:10])
                    try:
                        datetime.date(y, mo, d)
                        ok = y >= 1
                    except ValueError:
                        ok = False
                if not ok:
                    findings.append("origin.created %r ist kein gültiges Datum (9.3)" % c)
            dfm = o.get("derived_from")
            if isinstance(dfm, str) and not ID_RE.fullmatch(dfm):
                findings.append("origin.derived_from %r hat nicht die Form einer id (9.2.5)" % dfm)
    for key in ("claim", "notes"):
        if key in data and not nonblank(data[key]):
            findings.append("%s ist keine nichtleere Zeichenkette: %r" % (key, data[key]))

    return dims["n"], dims["k"], dims["m"], dims["rank"]


def read_products(data, n, k, m, findings):
    """Return the lists (us, vs, ws) of coefficient-string matrices. Raises
    Unreadable if the shapes do not allow the equations to be checked."""
    prods = data.get("products")
    if not isinstance(prods, list):
        raise Unreadable("products ist keine Liste")
    if None in (n, k, m):
        raise Unreadable("n, k oder m nicht lesbar")
    us, vs, ws = [], [], []
    extra_keys = set()
    for r, p in enumerate(prods):
        if not isinstance(p, dict):
            raise Unreadable("Produkt %d ist kein Objekt" % r)
        for key in p:
            if key not in ("u", "v", "w"):
                extra_keys.add(key)
        for key, rows, cols, dst in (("u", n, k, us), ("v", k, m, vs), ("w", n, m, ws)):
            mat = p.get(key)
            if (not isinstance(mat, list) or len(mat) != rows
                    or any(not isinstance(row, list) or len(row) != cols for row in mat)):
                raise Unreadable("Produkt %d: %s hat nicht die Form %dx%d" % (r, key, rows, cols))
            dst.append(mat)
    if extra_keys:
        findings.append("zusätzliche Schlüssel in Produkten: %s (9.2.1)" % sorted(extra_keys))
    return us, vs, ws


# ---------------------------------------------------------------------------
# Brent equations
# ---------------------------------------------------------------------------

def brent(us, vs, ws, n, k, m, dom):
    """Accumulate all products into a sparse tensor and compare with the
    target. Returns (number of equations, list of violations)."""
    gf2 = dom.kind == "gf2x"
    mul = clmul if gf2 else (lambda a, b: a * b)
    T = {}
    for U, V, W in zip(us, vs, ws):
        nu = [(i * k + j, U[i][j]) for i in range(n) for j in range(k) if U[i][j]]
        nv = [(j * m + l, V[j][l]) for j in range(k) for l in range(m) if V[j][l]]
        nw = [(i * m + l, W[i][l]) for i in range(n) for l in range(m) if W[i][l]]
        if not (nu and nv and nw):
            continue
        uv = [((a * (k * m) + b), mul(x, y)) for a, x in nu for b, y in nv]
        for ab, xy in uv:
            base = ab * (n * m)
            for c, z in nw:
                key = base + c
                if gf2:
                    T[key] = T.get(key, 0) ^ clmul(xy, z)
                else:
                    T[key] = T.get(key, 0) + xy * z

    def reduce(x):
        if dom.modulus is None:
            return x
        return pmod(x, dom.modulus) if gf2 else x % dom.modulus

    target = dom.target
    n_eq = (n * k) * (k * m) * (n * m)
    bad = []
    diag = set()
    for i in range(n):
        for j in range(k):
            for l in range(m):
                diag.add(((i * k + j) * (k * m) + (j * m + l)) * (n * m) + (i * m + l))
    keys = set(k2 for k2, val in T.items()) | diag
    for key in sorted(keys):
        val = reduce(T.get(key, 0))
        want = target if key in diag else 0
        if val != want:
            bad.append((key, val, want))
    out = []
    for key, val, want in bad:
        c = key % (n * m)
        ab = key // (n * m)
        b = ab % (k * m)
        a = ab // (k * m)
        i, j = divmod(a, k)
        j2, l = divmod(b, m)
        i2, l2 = divmod(c, m)
        out.append(((i, j, j2, l, i2, l2), val, want))
    return n_eq, out


def direct_ops(dom):
    """Element parser and field operations for the second computation path,
    which works directly with reduced field elements (no common denominators,
    reduction after every operation)."""
    if isinstance(dom, RationalDomain):
        def val(s):
            a, b = (s.split("/") + ["1"])[:2]
            return Fraction(int(a), int(b))
        return val, (lambda a, b: a + b), (lambda a, b: a * b), Fraction(0), Fraction(1)
    if isinstance(dom, PrimeFieldDomain):
        p = dom.modulus
        return (lambda s: int(s) % p), (lambda a, b: (a + b) % p), (lambda a, b: a * b % p), 0, 1
    if isinstance(dom, GF2ExtDomain):
        f = dom.modulus
        return (lambda s: dom.encoding[s]), (lambda a, b: a ^ b), \
            (lambda a, b: pmod(clmul(a, b), f)), 0, 1
    if isinstance(dom, F2tDomain):
        return (lambda s: ExprParser(s, dom.var).parse()), radd, rmul, (0, 1), (1, 1)
    raise ValueError("unknown domain")


def brent_direct(us, vs, ws, n, k, m, dom):
    """Second path: sum_r u*v*w for every index, directly in the field.
    Returns the number of violated equations."""
    val, add, mul, zero, one = direct_ops(dom)
    cache = {}

    def V(s):
        if s not in cache:
            cache[s] = val(s)
        return cache[s]

    T = {}
    for U, Vm, W in zip(us, vs, ws):
        nu = [((i, j), V(U[i][j])) for i in range(n) for j in range(k)]
        nv = [((j, l), V(Vm[j][l])) for j in range(k) for l in range(m)]
        nw = [((i, l), V(W[i][l])) for i in range(n) for l in range(m)]
        nu = [(a, x) for a, x in nu if x != zero]
        nv = [(b, y) for b, y in nv if y != zero]
        nw = [(c, z) for c, z in nw if z != zero]
        for a, x in nu:
            for b, y in nv:
                xy = mul(x, y)
                for c, z in nw:
                    key = (a, b, c)
                    T[key] = add(T.get(key, zero), mul(xy, z))
    bad = 0
    for i in range(n):
        for j in range(k):
            for l in range(m):
                if T.get(((i, j), (j, l), (i, l)), zero) != one:
                    bad += 1
    for (a, b, c), v in T.items():
        diag = a[0] == c[0] and a[1] == b[0] and b[1] == c[1]
        if not diag and v != zero:
            bad += 1
    return bad


def zero_products(us, vs, ws):
    z = []
    for r, (U, V, W) in enumerate(zip(us, vs, ws)):
        parts = [name for name, M in (("u", U), ("v", V), ("w", W))
                 if all(x == 0 for row in M for x in row)]
        if parts:
            z.append((r, parts))
    return z


# ---------------------------------------------------------------------------
# Checking one file
# ---------------------------------------------------------------------------

def compare_declared(data, dom, findings, notes):
    """Compare the denominator factors with `nonzero` / `denominator_factors`."""
    v = dom.var
    tab = dom.factor_table()
    mine = set(tab)
    if dom.allowed is not None:
        outside = sorted(f for f in mine if f not in dom.allowed)
        if outside:
            findings.append("Nennerfaktoren außerhalb des Rings %s: %s"
                            % (dom.label, [pstr(f, v) for f in outside]))
        else:
            notes.append("alle Nenner sind Produkte der in ring erlaubten Faktoren %s"
                         % [pstr(f, v) for f in sorted(dom.allowed, key=lambda f: (deg2(f), f))])
        if dom.allowed - mine:
            notes.append("in ring erlaubt, aber in keinem Nenner: %s"
                         % [pstr(f, v) for f in sorted(dom.allowed - mine)])
    if "parameter" in data:
        if data["parameter"] != v:
            findings.append("parameter %r passt nicht zur Variablen %r in ring" % (data["parameter"], v))
        else:
            notes.append("Feld parameter = %r passt zur Variablen in ring" % v)
    if "nonzero" in data:
        nz = data["nonzero"]
        try:
            declared = [parse_poly(s, v) for s in nz]
        except (Unreadable, TypeError) as e:
            findings.append("Feld nonzero nicht lesbar: %s" % e)
        else:
            dfac = set()
            for p in declared:
                for f, _ in pfactor(p):
                    dfac.add(f)
            if dfac == mine:
                notes.append("Feld nonzero %s: stimmt mit den irreduziblen Nennerfaktoren überein" % nz)
            else:
                findings.append("Feld nonzero %s weicht ab: Nennerfaktoren %s"
                                % (nz, [pstr(f, v) for f in sorted(mine)]))
            if dom.allowed is not None and dfac != dom.allowed:
                findings.append("Feld nonzero %s passt nicht zum Nenner in ring" % nz)
    if "denominator_factors" in data:
        df = data["denominator_factors"]
        ok = isinstance(df, list)
        decl = {}
        if ok:
            for e in df:
                if (not isinstance(e, dict) or set(e) != {"polynomial", "multiplicity", "degree"}
                        or not isinstance(e["polynomial"], str)
                        or not is_json_int(e["multiplicity"]) or not is_json_int(e["degree"])):
                    ok = False
                    break
                try:
                    p = parse_poly(e["polynomial"], v)
                except Unreadable:
                    ok = False
                    break
                if p in decl:
                    ok = False
                    break
                decl[p] = (e["multiplicity"], e["degree"])
        if not ok:
            findings.append("Feld denominator_factors nicht lesbar: %r" % (df,))
        else:
            probs = []
            for p, (mult, dg) in decl.items():
                if not pirreducible(p):
                    probs.append("%s ist nicht irreduzibel" % pstr(p, v))
                if deg2(p) != dg:
                    probs.append("%s hat Grad %d, angegeben %d" % (pstr(p, v), deg2(p), dg))
                if p in tab and tab[p][0] != mult:
                    probs.append("%s: höchste Vielfachheit in einem Nenner %d, angegeben %d"
                                 % (pstr(p, v), tab[p][0], mult))
            if set(decl) != mine:
                probs.append("Faktoren angegeben %s, gefunden %s"
                             % ([pstr(p, v) for p in sorted(decl)], [pstr(p, v) for p in sorted(mine)]))
            if probs:
                findings.append("Feld denominator_factors weicht ab: " + "; ".join(probs))
            else:
                notes.append("Feld denominator_factors stimmt überein (Faktoren, Grad, "
                             "Vielfachheit gelesen als höchste Vielfachheit in einem gekürzten Nenner)")


def check_data(fname, raw):
    """Check one file given its name and bytes. Returns a result dict."""
    res = {"file": fname, "findings": [], "notes": [], "domain": "-",
           "equations": 0, "violations": None, "result": "", "extra": []}
    findings, notes = res["findings"], res["notes"]
    try:
        data = strict_json(raw, findings)
        n, k, m, rank = format_checks(data, fname, findings)
        prods = data.get("products")
        if isinstance(prods, list):
            res["products"] = len(prods)
            if rank is not None and rank != len(prods):
                findings.append("rank = %d, aber %d Produkte" % (rank, len(prods)))
                res["rank_ok"] = False
            else:
                res["rank_ok"] = rank is not None
        if "ring" not in data:
            raise Unreadable("ring fehlt")
        dom = parse_ring(data["ring"], data, findings)
        res["domain"] = dom.label
        res["ring"] = data["ring"]
        us, vs, ws = read_products(data, n, k, m, findings)
        if isinstance(dom, RationalDomain) or isinstance(dom, F2tDomain):
            (us2, Du) = dom.prepare(us)
            (vs2, Dv) = dom.prepare(vs)
            (ws2, Dw) = dom.prepare(ws)
            dom.finish(Du, Dv, Dw)
        else:
            us2, _ = dom.prepare(us)
            vs2, _ = dom.prepare(vs)
            ws2, _ = dom.prepare(ws)
            dom.finish(1, 1, 1)
        res["extra"] = dom.report_lines()
        if isinstance(dom, F2tDomain):
            compare_declared(data, dom, findings, notes)
            res["f2t_factors"] = dom.factor_table()
            res["f2t_var"] = dom.var
            Du, Dv, Dw = dom.scale
            notes.append("gemeinsame Nenner: u %s, v %s, w %s"
                         % (fstr(pfactor(Du), dom.var), fstr(pfactor(Dv), dom.var),
                            fstr(pfactor(Dw), dom.var)))
        if isinstance(dom, RationalDomain):
            res["q_primes"] = getattr(dom, "primes", [])
        z = zero_products(us2, vs2, ws2)
        if z:
            notes.append("Produkte mit ganz verschwindendem Faktor (vor Reduktion): %s" % z[:10])
        n_eq, bad = brent(us2, vs2, ws2, n, k, m, dom)
        bad2 = brent_direct(us, vs, ws, n, k, m, dom)
        res["equations"] = n_eq
        res["violations"] = bad
        res["violations_direct"] = bad2
        if bad2 != len(bad):
            findings.append("INTERN: die beiden Rechenwege widersprechen sich (%d gegen %d)"
                            % (len(bad), bad2))
            bad = bad or [((-1,) * 6, "Widerspruch", "-")]
            res["violations"] = bad
        notes.append("zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): %d Verletzungen"
                     % bad2)
        ok = not bad and res.get("rank_ok", False)
        res["eq_ok"] = not bad
        if bad:
            res["result"] = "Gleichungen verletzt (%d von %d)" % (len(bad), n_eq)
        elif not res.get("rank_ok", False):
            res["result"] = "alle %d Gleichungen erfüllt, aber rank passt nicht" % n_eq
        else:
            res["result"] = "alle %d Gleichungen erfüllt" % n_eq
        res["ok"] = ok
    except Unreadable as e:
        res["result"] = "nicht prüfbar: %s" % e
        res["ok"] = False
    return res


# ---------------------------------------------------------------------------
# Self test
# ---------------------------------------------------------------------------

STRASSEN = [
    ([["1", "0"], ["0", "1"]], [["1", "0"], ["0", "1"]], [["1", "0"], ["0", "1"]]),
    ([["0", "0"], ["1", "1"]], [["1", "0"], ["0", "0"]], [["0", "0"], ["1", "-1"]]),
    ([["1", "0"], ["0", "0"]], [["0", "1"], ["0", "-1"]], [["0", "1"], ["0", "1"]]),
    ([["0", "0"], ["0", "1"]], [["-1", "0"], ["1", "0"]], [["1", "0"], ["1", "0"]]),
    ([["1", "1"], ["0", "0"]], [["0", "0"], ["0", "1"]], [["-1", "1"], ["0", "0"]]),
    ([["-1", "0"], ["1", "0"]], [["1", "1"], ["0", "0"]], [["0", "0"], ["0", "1"]]),
    ([["0", "1"], ["0", "-1"]], [["0", "0"], ["1", "1"]], [["1", "0"], ["0", "0"]]),
]


def mk(id_, n, k, m, ring, prods, **extra):
    d = {"format_version": 1, "id": id_, "n": n, "k": k, "m": m, "rank": len(prods),
         "ring": ring,
         "origin": {"source": "Selbsttest", "method": "von Hand", "created": "2026-12-13",
                    "created_by": "Zweitprüfer, S16-02"},
         "products": [{"u": u, "v": v, "w": w} for u, v, w in prods]}
    d.update(extra)
    return (id_ + ".json", json.dumps(d).encode("utf-8"))


def selftest():
    import copy
    cases = []
    cases.append((mk("2x2x2-r7-strassen", 2, 2, 2, "Z", STRASSEN), True, 0))
    cases.append((mk("2x2x2-r7-strassenq", 2, 2, 2, "Q", STRASSEN), True, 0))
    bad = copy.deepcopy(STRASSEN)
    bad[1][2][1][1] = "1"
    cases.append((mk("2x2x2-r7-falsch", 2, 2, 2, "Z", bad), False, 2))
    # over GF(2) the sign flip is invisible
    cases.append((mk("2x2x2-r7-falschgf2", 2, 2, 2, "GF(2)", bad), True, 0))
    # over GF(3) it is visible again
    cases.append((mk("2x2x2-r7-falschgf3", 2, 2, 2, "GF(3)", bad), False, 2))
    # Strassen with rational scaling: u*2, w*1/2 in product 1
    sc = copy.deepcopy(STRASSEN)
    sc[0] = ([["2", "0"], ["0", "2"]], sc[0][1], [["1/2", "0"], ["0", "2/4"]])
    cases.append((mk("2x2x2-r7-skaliert", 2, 2, 2, "Q", sc), True, 0))
    sc2 = copy.deepcopy(sc)
    sc2[0] = (sc2[0][0], sc2[0][1], [["1/2", "0"], ["0", "1/3"]])
    cases.append((mk("2x2x2-r7-skaliertfalsch", 2, 2, 2, "Q", sc2), False, 4))
    # GF(4): X * (X+1) = X^2 + X = 1
    g4 = "GF(4), 2 = X, 3 = X+1, X^2 = X+1"
    cases.append((mk("1x1x1-r1-gf4", 1, 1, 1, g4, [([["2"]], [["3"]], [["1"]])]), True, 0))
    cases.append((mk("1x1x1-r1-gf4falsch", 1, 1, 1, g4, [([["2"]], [["2"]], [["1"]])]), False, 1))
    # F2(t): t * 1/t = 1 ; t * 1/(t+1) != 1 ; (t^2+t)/(t^2) * (t)/(t+1) = 1
    f2 = "F2(t), polynomial expressions with coefficients mod 2, ^ denotes exponent"
    cases.append((mk("1x1x1-r1-f2t", 1, 1, 1, f2, [([["t"]], [["(1)/(t)"]], [["1"]])]), True, 0))
    cases.append((mk("1x1x1-r1-f2tfalsch", 1, 1, 1, f2, [([["t"]], [["(1)/(t+1)"]], [["1"]])]),
                  False, 1))
    cases.append((mk("1x1x1-r1-f2tb", 1, 1, 1, f2,
                     [([["(t^2+t)/(t^2)"]], [["(t)/(t+1)"]], [["1"]])]), True, 0))
    # two products summing in F2(t): t/(t+1) + 1/(t+1) = 1
    cases.append((mk("1x1x1-r2-f2tc", 1, 1, 1, f2,
                     [([["t"]], [["(1)/(t+1)"]], [["1"]]),
                      ([["1"]], [["(1)/(t+1)"]], [["1"]])]), True, 0))
    # localisation: 1/(t^2+t+1) is outside F2[t,1/(t*(t+1))]
    loc = "F2[t,1/(t*(t+1))]"
    cases.append((mk("1x1x1-r1-loc", 1, 1, 1, loc,
                     [([["t^2+t+1"]], [["(1)/(t^2+t+1)"]], [["1"]])]), True, 0))
    # Strassen over F2(t) with t-scaling
    st = [tuple([[x.lstrip("-") for x in row] for row in M] for M in p) for p in STRASSEN]
    st[3] = ([["0", "0"], ["0", "t"]], [["(1)/(t)", "0"], ["(1)/(t)", "0"]], st[3][2])
    cases.append((mk("2x2x2-r7-f2t", 2, 2, 2, f2, st), True, 0))
    # file-name / rank mismatch is a finding, equations still checked
    cases.append((mk("2x2x3-r7-name", 2, 2, 2, "Z", STRASSEN), True, 0))

    fails = 0
    for (fname, raw), want_ok, want_bad in cases:
        r = check_data(fname, raw)
        got_bad = len(r["violations"]) if r["violations"] is not None else -1
        eq_ok = r.get("eq_ok", False)
        good = (eq_ok == want_ok) and got_bad == want_bad
        good = good and r.get("violations_direct") == want_bad
        good = good and not any(f.startswith("INTERN") for f in r["findings"])
        if fname.startswith("1x1x1-r1-loc"):
            good = good and any("außerhalb des Rings" in f for f in r["findings"])
        if fname.startswith("2x2x3-r7-name"):
            good = good and any("Dateiname nennt" in f for f in r["findings"])
        print("%s %-34s %s" % ("ok    " if good else "FEHLER", fname, r["result"]))
        if not good:
            fails += 1
            for f in r["findings"]:
                print("        Befund:", f)
    # unit checks of the GF(2)[t] helpers
    assert pfactor(0b1100) == [(0b10, 2), (0b11, 1)]          # t^3+t^2 = t^2 (t+1)
    assert pfactor(0b10101) == [(0b111, 2)]                    # t^4+t^2+1 = (t^2+t+1)^2
    assert pirreducible(0b1011) and not pirreducible(0b101)    # t^3+t+1 ; t^2+1
    assert clmul(0b11, 0b11) == 0b101
    assert is_prime_u64(18446744073709551557) and not is_prime_u64(3215031751)
    print("Selbsttest: %d Fälle, %d Fehler" % (len(cases), fails))
    return fails == 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def mutate_coeff(s, ring):
    """Add a nonzero element to one coefficient (as a string)."""
    if ring in ("Z", "Q"):
        if "/" in s:
            a, b = s.split("/")
            return "%d/%s" % (int(a) + int(b), b)
        return str(int(s) + 1)
    m = re.fullmatch(r"GF\(([1-9][0-9]*)\)", ring, re.ASCII)
    if m:
        p = int(m.group(1))
        return str((int(s) + 1) % p)
    if ring.startswith("GF(4)"):
        return {"0": "1", "1": "0", "2": "3", "3": "2"}[s]
    return "(" + s + ")+1"


def counter_test(fname, raw):
    """Change one nonzero coefficient of u, v and w in three products each;
    every change must produce violated equations. Returns (tried, caught)."""
    data = json.loads(raw.decode("utf-8"))
    prods = data["products"]
    ring = data["ring"]
    tried = caught = 0
    for r in sorted({0, len(prods) // 2, len(prods) - 1}):
        for key in ("u", "v", "w"):
            mat = prods[r][key]
            pos = next(((i, j) for i, row in enumerate(mat) for j, x in enumerate(row)
                        if x != "0"), None)
            if pos is None:
                continue
            i, j = pos
            old = mat[i][j]
            mat[i][j] = mutate_coeff(old, ring)
            res = check_data(fname, json.dumps(data).encode("utf-8"))
            mat[i][j] = old
            tried += 1
            if res["violations"]:
                caught += 1
    return tried, caught


def fmt_violation(v, var):
    (i, j, j2, l, i2, l2), val, want = v
    return "i=%d j=%d j'=%d l=%d i'=%d l'=%d: Wert %r, verlangt %r" % (i, j, j2, l, i2, l2, val, want)


def main(argv):
    if "--selbsttest" in argv:
        return 0 if selftest() else 1
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        files = [os.path.join(root, DEFAULT_DIR, f) for f in sorted(EXPECTED_SHA256)]
    t_all = time.perf_counter_ns()
    print("Zweitprüfung S16-02, Python %s" % sys.version.split()[0])
    print("Selbsttest vor dem Lauf:")
    st_ok = selftest()
    print()
    all_ok = st_ok
    summary = []
    for path in files:
        fname = os.path.basename(path)
        t0 = time.perf_counter_ns()
        print("=" * 78)
        print("Datei:", fname)
        try:
            with open(path, "rb") as fh:
                raw = fh.read()
        except OSError as e:
            print("  nicht lesbar:", e)
            summary.append((fname, "-", "-", "-", 0, "nicht lesbar", ""))
            all_ok = False
            continue
        sha = hashlib.sha256(raw).hexdigest()
        exp = EXPECTED_SHA256.get(fname)
        print("  SHA-256:", sha)
        if exp is None:
            print("  nicht in der Tabelle des Auftrags; nicht nachgerechnet")
            summary.append((fname, sha, "nicht in Tabelle", "-", 0, "nicht nachgerechnet", ""))
            all_ok = False
            continue
        if sha != exp:
            print("  ABWEICHUNG vom Tabellenwert %s; nicht nachgerechnet" % exp)
            summary.append((fname, sha, "weicht ab", "-", 0, "nicht nachgerechnet", ""))
            all_ok = False
            continue
        print("  SHA-256 gleich dem Tabellenwert")
        r = check_data(fname, raw)
        dt = (time.perf_counter_ns() - t0) // 1_000_000
        print("  Zahlbereich:", r["domain"])
        if "ring" in r:
            print("  Feld ring:", repr(r["ring"]))
        for line in r["extra"]:
            print("  " + line)
        for f in r["findings"]:
            print("  Befund (Format):", f)
        for nline in r["notes"]:
            print("  Hinweis:", nline)
        print("  Gleichungen nachgerechnet:", r["equations"])
        if r["violations"]:
            for v in r["violations"][:10]:
                print("  VERLETZT", fmt_violation(v, r.get("f2t_var", "t")))
        print("  Ergebnis:", r["result"])
        print("  Zeit: %d ms" % dt)
        if "--gegenprobe" in argv and r.get("ok"):
            tried, caught = counter_test(fname, raw)
            print("  Gegenprobe: %d Koeffizienten einzeln verändert, %d davon als Verletzung erkannt"
                  % (tried, caught))
            if tried == 0 or caught != tried:
                all_ok = False
        if not r.get("ok"):
            all_ok = False
        fac = ""
        if "f2t_factors" in r:
            v = r["f2t_var"]
            fac = ", ".join("%s (Vielfachheit bis %d)" % (pstr(f, v), r["f2t_factors"][f][0])
                            for f in sorted(r["f2t_factors"], key=lambda f: (deg2(f), f)))
        elif "q_primes" in r:
            fac = "Primteiler der Nenner: %s" % (r["q_primes"] or "keine")
        summary.append((fname, sha, "gleich", r["domain"], r["equations"], r["result"], fac,
                        len(r["findings"])))
    total = (time.perf_counter_ns() - t_all) // 1_000_000
    print("=" * 78)
    print("Übersicht")
    for row in summary:
        print(" | ".join(str(x) for x in row))
    print("Gesamtzeit: %d ms" % total)
    print("Gesamtergebnis:", "alle nachgerechneten Dateien erfüllen alle Gleichungen"
          if all_ok else "mindestens eine Datei nicht nachgerechnet oder Gleichungen verletzt")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
