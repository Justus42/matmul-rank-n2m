Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-typ3.md` (A₉, u_Ω = 7, Typ-III-Blöcke)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` (kurz T3). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-typ3.md`.

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (T1)–(T7) | trägt | (T6) ist der richtige Verträglichkeitstest. (T7) hat Grad sieben: Für ein zufälliges Υ ist die Einschränkung auf eine Gerade exakt vom Grad sieben. Für skalares Υ ist (T7) identisch null, also leer |
| 2. (T8)–(T10) | trägt | Die Ausschlüsse aus D §3.2 und §4 sind richtig eingesetzt. Sie bleiben ungeprüfte Eingänge |
| 3. (T11)–(T15) | trägt mit Korrektur | In (T13) muss „nicht konkurrent“ mindestens zwei defekte Geraden voraussetzen. Bei genau einer defekten Geraden kann der dritte Punkt irgendwo auf ihr liegen |
| 4. (T16)–(T23) | trägt | F₄(n_L) = σ_L Tk, dim⟨f_{βi}⟩ ≤ 6 und dim C₄ ≤ 6 folgen. Neu: Für zufällige Blocksysteme ist dim C₄ = 8, also ist (T23) eine echte Bedingung |
| 5. Fehlender Satz §4 | Lücke | Logisch hinreichend: Zusammen mit (T23) und (S18) schlösse er das Profil ganz aus. Aber C₄ hängt nur von der Blockzerlegung ab, nicht von T, N oder Υ. Die Typ-III-Voraussetzung kann daher nur über die Blockgeometrie wirken. Der Satz sollte rein geometrisch gefasst werden |

## 0. Lesestand

**übernommen (Quelle)** — Die Auftragsdatei und T3 liegen noch nicht auf `main`. Gelesen habe ich sie auf dem Zweig `claude/versuch-s-stufe15-a9` (offener PR #706) bei `5565f1612222309f75ffba290881cb3bebca9384`. Auftrag hat die Blob-SHA `ecc3463c1c4401b5a5d0078b1a005b56e8f5d098`, T3 hat `6da6e91661a0e70affff86a9304754e5cbb36ccf`. Von `main` bei `aa1718b944d77af6e5b2eb7abbd81fe33c901a63` gelesen: `claude/chatgpt-a9-saettigung.md` (`026c8970…`), meine `claude/opus-gegenlesung-a9-saettigung.md` (`e3460f4f…`) und `chatgpt-a9-uomega7-defektgerade.md` (`d4f2451e…`, C7–C21, §4–§7). Die übrigen Abschnitte von D kannte ich aus der vorigen Gegenlesung in derselben Sitzung.

**hergeleitet (Prosa)** — Offenlegung: Dateilisten zeigten die Namen von `pruefung-*`-Dateien, `LOG.md`, `erkundung/begleitchat-uebergabe.md` und `erkundung/stufe15-uebergabe.md`. Keine davon habe ich geöffnet. Keine Subagenten, keine Fremdmodelle. Ein Rechenblock unter einer Minute (Anhang).

## 1. (T1)–(T7)

**hergeleitet (Prosa)** — (T1) ist g₁(P)T + g₂(P)N mit den Matrizen aus (S5), Eintrag für Eintrag richtig. (T2) ist die erste Zeile davon, mit g + βh = g_β(P). (T3) ist gleichwertig zur Invarianz von G_P = ker P^[2] und steckt daher schon in U_Z. (T6): Zwei lineare Vorschriften auf Teilräumen A und B setzen sich genau dann gemeinsam fort, wenn sie auf A∩B übereinstimmen. Die Summe P⊗G_P ⊕ P′⊗G_{P′} ist direkt. Die Parameterzahl 3(9 − dim(W_q+Z)) und die Mindestzahl 6 vor den Blockbedingungen stimmen. Richtig.

**hergeleitet (Prosa)** — (T7): Es gilt C(n_L)a_L = Υ_{a_L}ν_L = g₁(b_L)ν_L. Die Abbildung von ker n nach F³/Fν hat also Rang höchstens eins. Daher gilt det(ν, Ca, Cb) = ν·cof(C)(a×b) = 0 mit a×b ∝ n. Die Grade sind 2 + 4 + 1 = 7. Die Rechnung im Anhang zeigt für ein zufälliges Υ über GF(2⁸): R ≠ 0 an allen fünfzig Stichproben. Die Einschränkung auf eine zufällige Gerade hat einen nichtnulligen Koeffizienten bei x⁷. Der Grad fällt also nicht von selbst. Für skalares Υ gilt cof(C) = 0, also R ≡ 0. Dann liefert (T7) nichts. Dass sich (T7) nicht auf eine Kubik reduziert, ist in T3 ehrlich als offen markiert.

## 2. (T8)–(T10)

**hergeleitet (Prosa)** — (T8): Es gilt K₂(β,1) = M(β)k, und M ist blocktreu. Also liegt an jedem P ∈ K eine β-Stelle, und (T9) folgt. ρ = 1: K₂ = (x² + τxy + ηy²)k. Der Punkt (1:0) ist keine Nullstelle, also sind beide Wurzeln endlich, verschieden und F-rational (D §3.1). Mindestens eine Wurzel ist gesättigt. Dann gilt |K| = 3 und K ist das nichtkollineare Dreieck, aber C16 verlangt für |K| ≤ 4 Kollinearität. ρ = 2: D §4.1 gibt eine Markierung auf einer defekten Geraden, also eine gemeinsame Nullstelle (C15). D §4.2 mit C16 gibt |K| ≥ 5. Dann ist m_β ≥ 5 > 4. ρ = 3: C16 und D §3.2 (nach C18) geben |K| ≥ 5, nicht kollinear. Laut D-Tabelle trägt keine defekte Gerade eine Markierung. Nach C9 liegt dann kein Zweierblock auf ihr. Die Eingänge sind richtig eingesetzt. Die Ausschlüsse aus D §4 sind dort mit „hergeleitet (Prosa)“ markiert; sie habe ich hier nicht nachgeprüft.

## 3. (T11)–(T15)

**hergeleitet (Prosa)** — (T11) folgt aus ηN = β²η + βηT und Bk = 0. Die zweite Zeile von (T12) ist die Summe aus der dritten Zeile und β mal der ersten. Die dritte Zeile von (S14) folgt dann aus (T11). Typ III mit k_i ≠ 0: (η, ηT) ist eine Basis, also ist (u_i, v_i) ≠ 0. Rangargument für Rang χ = 2: Die inaktiven Normalen liegen auf der Bildgeraden (höchstens vier) oder sind der eine Frobenius-Urbildpunkt von ker χ. Es bleiben also mindestens fünf aktive Normalen. Bei Rang drei sind es genau die drei Seiten. Richtig.

**hergeleitet (Prosa)** — Gemischte Dreiecke: Mit genau einem Punkt in K sind u_i und v_i null, wegen der Summen. Mit zwei Punkten in K und P_j ∉ K würde eine defekte Gerade, die P_j meidet, D_j(a) = D_j(b) = 0 ergeben, und L wäre die K-Seite. Das ist richtig. **Korrektur:** (T13) braucht mindestens zwei defekte Geraden ohne gemeinsamen Punkt. Bei genau einer defekten Geraden L ist nur P_j ∈ L erzwungen.

**hergeleitet (Prosa)** — (T14) folgt aus Satz A und (T12) nach Division durch s_L/d_L. Ist H_β ≡ 0, so sind alle A_i null, denn in den Koordinaten y_i = n(P_i) hat H drei verschiedene Monome. Das Argument mit acht Geraden stimmt: Quadrik mal Linearform gibt eine Kubik. Die Υ-Kontraktion: Die rechte Seite ist g₁(b)d/s = Σ g₁(P_i)(v_i+βu_i)/n(P_i). Gleichsetzen mit der linken Seite und Einsetzen von (T11) ergibt genau β·(T14). Dabei muss man beide Seiten einsetzen, nicht nur eine. Die Aussage „kein zweiter Test“ ist richtig.

## 4. (T16)–(T23)

**hergeleitet (Prosa)** — In Charakteristik 2 gilt a⊗b + b⊗a = alt(a×b), symbolisch klar und im Anhang an zweihundert Stichproben bestätigt. Also Tz_L = λ_L W₃(n_L). Weil A_n mit T vertauscht, folgt aus C12 F₄(n_L) = σ_L Tk. W₃(n) hat keine Diagonale, also tr = 0, und es liegt in V. Die neun Koordinaten sind die neun Monome n_i n_j². Damit folgen (T18) und (T19). (T21) gilt auch für inaktive L, weil dann s_L v_i = 0 ist. Die Auswertung ev₄ hat einen Kern der Dimension fünf. Also folgen (T22) und dim C₄ ≤ 6. F₄ ∈ V_∞ gilt, weil π_n(alt(n)⊗·) = 0. Richtig.

**hergeleitet (Prosa)** — Neu: C₄ hängt nur von der Blockzerlegung ab (Punkte P und Räume G_P), denn A_n wirkt auf X_P als n(P). Für zufällige Blocksysteme über GF(2⁸) habe ich die Dimension berechnet: Bei 8+1, 7+3, 6+5, 5+7, 4+9 und 3+11 Zweier- plus Einerblöcken ist dim C₄ = 8 in allen achtzehn Stichproben. (T23) ist daher eine scharfe notwendige Bedingung an die Blockgeometrie, unabhängig von T, N, Υ und den Spektralklassen. Das ist eine Stichprobe, keine Klassifikation.

## 5. Der fehlende Satz

**hergeleitet (Prosa)** — Logik: Gälte „zwei Typ-III-Blöcke außerhalb Q ⇒ dim C₄ ≥ 7“, so widerspräche das (T23). Es gäbe also höchstens einen Typ-III-Block, und mit (S18) wäre das Profil 10×(1,3)+1×(1,4) ganz ausgeschlossen. Hinreichend ist der Satz also. Er ist aber nicht leichter als der volle Ausschluss: Seine Folgerung zusammen mit (T23) ist schon der Widerspruch.

**hergeleitet (Prosa)** — Zur Form: C₄ sieht T und N nicht. Die Typ-III-Voraussetzung kann nur über das wirken, was sie an der Geometrie erzwingt. Dazu gehören Zweierblöcke außerhalb Q, die alle defekten Geraden meiden, sowie (T10) und (T13). Deshalb sollte der Satz als Aussage über Blocksysteme formuliert werden. Zum Beispiel: *Jede direkte Blockzerlegung von V, die die Rahmenbedingungen aus (T10) und (S1) für zehn gesättigte Dreiecke erfüllt, hat dim C₄ ≥ 7.* Er wäre dann unabhängig von der Zahl der Typ-III-Blöcke und schlösse das Profil direkt aus. Ein solcher Satz ist endlich prüfbar, weil C₄ lineare Algebra auf der Blockzerlegung ist.

**offen** — Ob Blocksysteme mit dim C₄ ≤ 6 existieren, die die übrigen notwendigen Bedingungen erfüllen, ist nicht entschieden. Die Stichprobe zeigt nur, dass zufällige Systeme die Bedingung verletzen. Dasselbe gilt für die Alternative mit ⟨f_{βi}⟩.

## Anhang: Code und Rohausgabe

Aufruf: `python3 -I -B kontrolle_typ3.py` (nur Standardbibliothek, GF(2⁸) mit Polynom x⁸+x⁴+x³+x+1, fester Seed).

```python
# Checks for chatgpt-a9-typ3.md over GF(2^8) (characteristic 2).
import random, itertools
random.seed(20261208)
POLY = 0x11B
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        if a & 0x100: a ^= POLY
        b >>= 1
    return r
def inv(a):
    r, e = 1, 254
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r
def rank(rows):
    rows = [list(r) for r in rows]; rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = inv(rows[rk][c]); rows[rk] = [mul(iv, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [x ^ mul(f, y) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def solve(cols, target):
    # solve sum x_j cols[j] = target; return x
    n = len(cols); m = len(target)
    A = [[cols[j][i] for j in range(n)] + [target[i]] for i in range(m)]
    rk = 0; pivc = []
    for c in range(n):
        piv = next((i for i in range(rk, m) if A[i][c]), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]
        iv = inv(A[rk][c]); A[rk] = [mul(iv, x) for x in A[rk]]
        for i in range(m):
            if i != rk and A[i][c]:
                f = A[i][c]; A[i] = [x ^ mul(f, y) for x, y in zip(A[i], A[rk])]
        pivc.append(c); rk += 1
    assert all(A[i][n] == 0 for i in range(rk, m)), "not in span"
    x = [0] * n
    for i, c in enumerate(pivc): x[c] = A[i][n]
    return x
SYM = [(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]   # coordinates of symmetric tensor
def tens(S, h):   # S: dict (i,j)->val symmetric, h: 3-vector -> 18 coords
    return [mul(S.get(ij, 0), h[k]) for ij in SYM for k in range(3)]
def sq(P): return {(i, j): mul(P[i], P[j]) for (i, j) in SYM}
def dot(a, b):
    r = 0
    for x, y in zip(a, b): r ^= mul(x, y)
    return r
def frob(v): return [mul(x, x) for x in v]
def rnd(): return random.randrange(1, 256)
def perp_basis(w):  # basis of {h : w.h = 0}
    # w[2] != 0 assumed after choice
    i = next(k for k in range(3) if w[k]); others = [k for k in range(3) if k != i]
    B = []
    for o in others:
        h = [0, 0, 0]; h[o] = 1; h[i] = mul(w[o], inv(w[i])); B.append(h)
    return B
def tr(vec):  # sum_i S_ii h_i
    r = 0
    for idx in range(3):
        for k in range(3):
            if k == idx: r ^= vec[idx * 3 + k]
    return r

def block_system(n2, n1):
    while True:
        pts = [[1, rnd(), rnd()] for _ in range(n2 + n1)]
        blocks = []
        for t, P in enumerate(pts):
            B = perp_basis(frob(P))
            if t >= n2:  # one-block: random direction in G_P
                c = [rnd(), rnd()]
                B = [[mul(c[0], B[0][k]) ^ mul(c[1], B[1][k]) for k in range(3)]]
            blocks.append((P, [tens(sq(P), g) for g in B]))
        basis = [v for _, bl in blocks for v in bl]
        if len(basis) == 17 and rank(basis) == 17:
            return blocks, basis

def W3(n):
    S = {(1, 2): n[0], (0, 2): n[1], (0, 1): n[2]}
    return tens(S, frob(n))

def pi0(vec):  # contract first factor with e0: (S (x) h) -> sum_j S_0j e_j (x) h
    out = [0] * 9
    for t, (i, j) in enumerate(SYM):
        for k in range(3):
            x = vec[t * 3 + k]
            if not x: continue
            if i == 0: out[j * 3 + k] ^= x
            if j == 0 and i != j: out[i * 3 + k] ^= x
    return out

# quartic monomials in n
MONO4 = [e for e in itertools.product(range(5), repeat=3) if sum(e) == 4]
def mono(n, e):
    r = 1
    for x, k in zip(n, e):
        for _ in range(k): r = mul(r, x)
    return r

def C4_dim(blocks, basis):
    # F4(n) = sum_P n(P) pr_P W3(n); get coefficient vectors by interpolation at 15+ random n
    sizes = [len(bl) for _, bl in blocks]
    samples = []
    for _ in range(40):
        n = [rnd(), rnd(), rnd()]
        w = W3(n)
        assert tr(w) == 0
        x = solve(basis, w)
        F = [0] * 18; pos = 0
        for (P, bl), sz in zip(blocks, sizes):
            nP = dot(n, P)
            for j in range(sz):
                c = mul(nP, x[pos + j])
                if c:
                    for t in range(18): F[t] ^= mul(c, bl[j][t])
            pos += sz
        assert pi0(F) == [0] * 9, "F4 not in V_inf"
        samples.append((n, F))
    # dim C4 = rank of matrix whose rows are F(n) for many n (span of values = span of coefficients
    # when sample points >= enough generic); also verify via interpolation solve.
    vals = rank([F for _, F in samples])
    # coefficient-span check: solve monomial interpolation
    M = [[mono(n, e) for e in MONO4] for n, _ in samples]
    return vals, rank(M)

print("== dim C4 (span of F4 values) for random block systems; (#2-blocks, #1-blocks) ==")
for (n2, n1) in [(8, 1), (7, 3), (6, 5), (5, 7), (4, 9), (3, 11)]:
    res = []
    for trial in range(3):
        blocks, basis = block_system(n2, n1)
        d, mr = C4_dim(blocks, basis)
        res.append(d)
    print((n2, n1), "dim C4 =", res, " (monomial matrix rank", mr, ")")

print("== alt(a x b) = a(x)b + b(x)a in char 2 ==")
ok = True
for _ in range(200):
    a = [rnd(), rnd(), rnd()]; b = [rnd(), rnd(), rnd()]
    n = [mul(a[1], b[2]) ^ mul(a[2], b[1]), mul(a[2], b[0]) ^ mul(a[0], b[2]), mul(a[0], b[1]) ^ mul(a[1], b[0])]
    S = {(i, j): (mul(a[i], b[j]) ^ mul(a[j], b[i])) for (i, j) in SYM}
    alt = {(0, 0): 0, (1, 1): 0, (2, 2): 0, (1, 2): n[0], (0, 2): n[1], (0, 1): n[2]}
    ok &= all(S[k] == alt[k] for k in SYM)
print("identity holds on 200 samples:", ok)

print("== (T7): R(n) = (n^[2])^T cof(C(n)) n, random Upsilon ==")
def matvec(M, v): return [dot(row, v) for row in M]
def cross(u, v): return [mul(u[1], v[2]) ^ mul(u[2], v[1]), mul(u[2], v[0]) ^ mul(u[0], v[2]), mul(u[0], v[1]) ^ mul(u[1], v[0])]
Ups = [[[rnd() for _ in range(3)] for _ in range(3)] for _ in range(3)]  # Ups[i] = matrix of Upsilon_{e_i}
def Cmat(n):
    nu = frob(n); cols = [matvec(Ups[i], nu) for i in range(3)]
    return [[cols[j][i] for j in range(3)] for i in range(3)]
def R(n):
    C = Cmat(n)
    # choose basis a,b of ker n; a x b = c n ; det(nu, Ca, Cb) = nu . (Ca x Cb)
    i = next(k for k in range(3) if n[k])
    others = [k for k in range(3) if k != i]
    a = [0, 0, 0]; a[others[0]] = 1; a[i] = mul(n[others[0]], inv(n[i]))
    b = [0, 0, 0]; b[others[1]] = 1; b[i] = mul(n[others[1]], inv(n[i]))
    ab = cross(a, b); c = next(ab[k] for k in range(3) if ab[k]); cn = next(n[k] for k in range(3) if ab[k])
    scale = mul(cn, inv(c))  # n = scale * (a x b) componentwise
    Ca = matvec(C, a); Cb = matvec(C, b)
    return mul(scale, dot(frob(n), cross(Ca, Cb)))
nz = sum(1 for _ in range(50) if R([rnd(), rnd(), rnd()]))
print("nonzero values of R at 50 random n:", nz)
# degree along a random line: R(x*p + q) as polynomial in x has degree <= 7; interpolate on 9 points
p = [rnd(), rnd(), rnd()]; q = [rnd(), rnd(), rnd()]
xs = random.sample(range(1, 256), 9)
rows = [[1] + [0] * 8 for _ in xs]
for r_, x in zip(rows, xs):
    for d in range(1, 9): r_[d] = mul(r_[d - 1], x)
ys = [R([mul(x, pi) ^ qi for pi, qi in zip(p, q)]) for x in xs]
coef = solve([[rows[i][d] for i in range(9)] for d in range(9)], ys)
print("restriction to a random line, coefficients x^0..x^8:", coef)
print("scalar Upsilon (Ups_e_i = l_i I) gives R == 0:", end=" ")
Ups = [[[rnd() if r_ == c_ else 0 for c_ in range(3)] for r_ in range(3)] for _ in range(3)]
for i in range(3):
    l = rnd(); Ups[i] = [[l if r_ == c_ else 0 for c_ in range(3)] for r_ in range(3)]
print(all(R([rnd(), rnd(), rnd()]) == 0 for _ in range(30)))
```

Rohausgabe:

```
== dim C4 (span of F4 values) for random block systems; (#2-blocks, #1-blocks) ==
(8, 1) dim C4 = [8, 8, 8]  (monomial matrix rank 15 )
(7, 3) dim C4 = [8, 8, 8]  (monomial matrix rank 15 )
(6, 5) dim C4 = [8, 8, 8]  (monomial matrix rank 15 )
(5, 7) dim C4 = [8, 8, 8]  (monomial matrix rank 15 )
(4, 9) dim C4 = [8, 8, 8]  (monomial matrix rank 15 )
(3, 11) dim C4 = [8, 8, 8]  (monomial matrix rank 15 )
== alt(a x b) = a(x)b + b(x)a in char 2 ==
identity holds on 200 samples: True
== (T7): R(n) = (n^[2])^T cof(C(n)) n, random Upsilon ==
nonzero values of R at 50 random n: 50
restriction to a random line, coefficients x^0..x^8: [21, 33, 125, 241, 124, 213, 145, 32, 0]
scalar Upsilon (Ups_e_i = l_i I) gives R == 0: True
```

**hergeleitet (Prosa)** — Lesehinweis: „monomial matrix rank 15“ heißt, dass die vierzig Stützstellen die fünfzehn Quartikkoeffizienten bestimmen. Der Spann der Werte F₄(n) ist dann gleich C₄. Die Ausgabe zum skalaren Υ steht hinter dem Doppelpunkt der vorangehenden Zeile.
