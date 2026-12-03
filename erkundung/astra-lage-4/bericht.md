Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zur Gegenlesung und zum Gerüst

## hergeleitet (Prosa) – Stand und Dateiliste

Ausgangspunkt ist `Justus42/matmul-rank-n2m@8eb254b7bdd432d63c39bfe2f728169269f6827d`, der Merge von PR 422 auf `main`. Alle Herleitungen sind relativ zu den in den Quelldateien benannten Rahmenvoraussetzungen. Der Vorschlag liegt auf `codex/astra-lage-gegenlesung`.

| Neue Datei unter `erkundung/astra-lage-4/` | Inhalt |
|---|---|
| `gegenlesen.md` | Urteile zu den angeforderten Einzelschritten, korrigierte Richtungsrechnung und Stapelränge |
| `geruest.md` | Charakteristikfreier Transfer, Graph, guter Raum, Abschlüsse, Koniken und Rangintervalle |
| `schluss.md` | Im guten Zweig von Fall A ist T invertierbar und der Graph hat Rang neun. Offene Koordinate und Einstieg in Lean |
| `bericht.md` | Quellstand, reproduzierbarer Rechenlauf, Befehle und Prüfsummen |

Die Einzelurteile beziehen sich auf die Quellenkennzeichen in `gegenlesen.md`. Zum früheren Stand gehören auch `pruefung-m16-m10-restfaelle.md` und `pruefung-m16-abschluss.md` (je „Nachgerechnet“ und „Hinweise“). `gemini-13-char2-m9-fallA.md` Schritt 2c liefert die Frobeniusrelation. `gemini-14-char2-m9-kopplung-fragmente.md` Ausschnitte 2–4 und `pruefung-char2-m9-kopplung.md` („Ohne Herleitung“) motivieren die Trennung von Blockdiagonalität und Geradenträger. Alle acht einschlägigen Lesungen stehen unter `erkundung/steigung-150-31/quadratisch/`. Die vier neuen Dateien beziehen ihre Fachresultate aus den Prosarechnungen. Der Zahlenlauf prüft zwei konkret angegebene Rechenbeispiele.

## hergeleitet (Prosa) – Befehle und Exitcodes

Die Befehle zur Nachprüfung laufen ab Repositorywurzel in Bash. Rechenprogramm und Ausgabe entstehen in einem temporären Verzeichnis. Der einzige Python-Import ist `collections.Counter` aus der Standardbibliothek. Die Zeitgrenze ist 30 Minuten je Lauf.

| Kontrolle | Befehl | Exitcode |
|---|---|---|
| Merge-Basis im Arbeitszweig enthalten | `git merge-base --is-ancestor 8eb254b7bdd432d63c39bfe2f728169269f6827d HEAD` | 0 |
| Hauptzweig zum Abgleich | `git ls-remote origin refs/heads/main` | 0, zum Arbeitsbeginn und vor dem Commit die obige SHA |
| Fachlauf | `timeout 30m python3 -I -B "$tmp/probe.py" > "$tmp/probe.txt"` | 0 |
| Skript und vollständige Ausgabe | `sha256sum "$tmp/probe.py" "$tmp/probe.txt"` | 0 |
| Pfade und Leerraum am vorbereiteten Commit | `git diff --cached --name-status` und `git diff --cached --check` | jeweils 0, viermal A |
| Inhalt der Fachdateien | `sha256sum "$d/gegenlesen.md" "$d/geruest.md" "$d/schluss.md"` | 0 |

Extraktion und Wiederholung des Fachlaufs:

```bash
d=erkundung/astra-lage-4
tmp=$(mktemp -d)
sed -n '/^```python$/,/^```$/{ /^```/!p; }' "$d/bericht.md" > "$tmp/probe.py"
timeout 30m python3 -I -B "$tmp/probe.py" > "$tmp/probe.txt"
cat "$tmp/probe.txt"
sha256sum "$tmp/probe.py" "$tmp/probe.txt"
```

Der GF(64)-Teil verwendet die zehn Punkte aus `gemini-16-char2-m9-v1-restfall.md` §3.3, `trial=6`, und λ=1. Er wertet die 18 formalen Spalten von H ⊗ P₂ aus. In M,L,N verschwindet dieselbe Relation R, deshalb stimmen die Matrixränge mit denen auf dem 17-dimensionalen Quotienten überein. Für jede der 4096 Kombinationen ist der Stapel die **vertikale** Zusammenfügung von L+tM und N+sM. `False` bezeichnet t=0. Die Rechnung prüft die Rangtabelle und die Menge der Treffer für diese Ω-Daten. Sie liefert keine Y-Fasern und keinen Ausschluss über andere Körper.

Der Monomialteil prüft die Produktraumdimensionen und gerichteten Ausnahmen aus der Gegenrechnung zu `chatgpt-15-m10-m11-fehlerkerne.md` A2.1 exakt an Exponentenpaaren. Er konstruiert weder ein Verfahren noch ein erstes oder zweites Brent-Fehlerbild.

```python
from collections import Counter

def mul(a, b):
    """Produkt modulo X^6 + X + 1 in der Polynombasis."""
    value = 0
    while b:
        if b & 1:
            value ^= a
        a <<= 1
        if a & 64:
            a ^= 0b1000011
        b >>= 1
    return value


product = [[mul(a, b) for b in range(64)] for a in range(64)]
inverse = [0] + [row.index(1) for row in product[1:]]


def rank(rows):
    """Rang über GF(64) durch zeilenweise Elimination."""
    pivots = {}
    for orig in rows:
        row = orig.copy()
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [product[inverse[x]][y] for y in row]
                break
            row = [y ^ product[x][z] for y, z in zip(row, pivots[i])]
    return len(pivots)


def add_multiple(left, scalar, right):
    return [[x ^ product[scalar][y] for x, y in zip(r, s)]
            for r, s in zip(left, right)]


def tensor(h, f):
    return [product[s][v] for s in h for v in f]

points = [(1,23),(5,60),(7,25),(8,6),(9,7),(14,6),(34,45),
          (38,63),(42,45),(50,37)]
M, L, N, J, P, cubics = [], [], [], [], [], []
# Basis je H-Komponente: 1, X, Y, X², XY, Y². Es gilt λ=1.
for x, y in points:
    x2, y2, xy = mul(x, x), mul(y, y), mul(x, y)
    c1, c2 = y ^ x2, 1 ^ xy
    delta = mul(x, c2) ^ mul(y, c1)
    h = [mul(v, v) for v in (delta, c2, c1)]
    M.append(tensor(h,[1,x,y,x2,xy,y2]))
    L.append(tensor(h,[0,c1,c2,0,delta,0]))
    N.append(tensor(h,[x2,xy,x,y2,y,1]))
    J.append(tensor(h,[1,x,y]))
    P.append(tensor(h,[x,y,1]))
    cubics.append(tensor(h,[delta,c2,c1]) + [mul(mul(delta,c2),c1)])
print("Sym3, J, J+piJ, M, L, N:",
      rank(cubics), rank(J), rank([a+b for a, b in zip(J, P)]),
      rank(M), rank(L), rank(N))
first = [add_multiple(L,t,M) for t in range(64)]
second = [add_multiple(N,s,M) for s in range(64)]
counts = Counter()
hits = []
for t, rows in enumerate(first):
    for s, more in enumerate(second):
        r = rank(rows + more)
        counts[t != 0,r] += 1
        if t and r < 17:
            hits.append((t,s))
print("Stapel:", sorted(counts.items()))
lines = {(t,mul(mu,t)^mul(mu,mu)) for mu in (1,58,59)
         for t in range(1,64)}
print("Treffer, exakt drei Geraden:", len(hits), set(hits) == lines)
assert (rank(M), rank(L), rank(N)) == (10, 9, 10)
assert rank(M + L + N) == 17
assert counts == {(False, 14): 3, (False, 16): 61,
                  (True, 14): 3, (True, 15): 183, (True, 17): 3846}
assert set(hits) == lines

# Monomialräume aus C15 A2.1, Exponentenpaare im Polynomring.
linear = {(0, 0), (1, 0), (0, 1)}
def prolong(exponents):
    return {(i+a, j+b) for i, j in exponents for a, b in linear}

def direction(exponents, a, b):
    return {(i, j) for i, j in exponents if (i+a, j+b) in exponents}

H = linear | {(1, 1)}
Jmon = prolong(H) | {(8, 0), (0, 8)}
Kmon = prolong(Jmon)
assert direction(H, 1, 0) & direction(H, 0, 1) == {(0, 0)}
assert direction(Jmon, 1, 0) & direction(Jmon, 0, 1) == H
assert (0, 3) in direction(Kmon, 1, 0) - Jmon
assert (3, 0) in direction(Kmon, 0, 1) - Jmon
dims = [len(space) for space in (prolong(H), Jmon, Kmon, prolong(Kmon))]
assert dims == [8, 10, 19, 31]
print("Monomialraeume HP1, J, K', K'P1:", dims)
```

Vollständige Standardausgabe bei Exitcode 0:

```text
Sym3, J, J+piJ, M, L, N: 10 7 7 10 9 10
Stapel: [((False, 14), 3), ((False, 16), 61), ((True, 14), 3), ((True, 15), 183), ((True, 17), 3846)]
Treffer, exakt drei Geraden: 186 True
Monomialraeume HP1, J, K', K'P1: [8, 10, 19, 31]
```

## hergeleitet (Prosa) – Prüfsummen

SHA-256 über die jeweiligen vollständigen Dateien einschließlich des abschließenden Zeilenumbruchs:

```text
d5920ab9cbb97f42c3ec30e3bae1a2ffd903e554d83f108c6fe7b7aff6f4505d  erkundung/astra-lage-4/gegenlesen.md
6ff3ecbb19e2aff6ef0df44759be4a814294a3a0adbfa276d5460eae223833ab  erkundung/astra-lage-4/geruest.md
c4ad4a7d01a3e23b5ed4cc0c95b89f16b551e9d469b25e1586921c67afdf2196  erkundung/astra-lage-4/schluss.md
def3537f486582a8206394b6acbe3c6159dfb20a73b69ac9736e6c0afd86ddb3  probe.py
5cd2e6090f8906463d06d92e11c9a6aa2199bd0080aad9e5cf16909184fb2d52  probe.txt
```

Für den Eigenhash wird nur das nachfolgende 64-stellige Feld durch 64 Nullen ersetzt. Dadurch lässt sich auch der Inhalt dieses Berichts aus seiner eigenen Prüfsumme verifizieren. Die gewöhnliche SHA-256 der unveränderten Berichtsdatei steht zusätzlich im PR-Text.

Eigenhash (normiert) 6e9651641dfde8a69bc5c9a21e851949bf07b99a38a7a21aa463dbcc75328213

```bash
sed -E '/^Eigenhash /s/[0-9a-f]{64}$/0000000000000000000000000000000000000000000000000000000000000000/' "$d/bericht.md" | sha256sum
```

## offen – Reichweite

Der Zweig mit Geradenträger in Charakteristik zwei verbleibt bei Graphenrang neun. Das gewichtete Blockfunktional in `schluss.md` bezeichnet die fehlende Aussage für seinen vollständigen Ausschluss. Der Restfall ohne (V1) und die drei Haushalte bei m=10, Fall eins, erhalten hier keinen vollständigen Ausschluss. Die Lean-Prioritäten sind eine Skizze.

## Nachtrag zum Stand von main

Stand `80ea7156de171c323526e37edc237db77bc314fb`. Die Prüfsummen oben beziehen sich auf die Fassung bei `d09dac6`. Beide nachfolgenden Fundstellen liegen unter `erkundung/steigung-150-31/quadratisch/`.

`chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, Teil A, bestätigt die Richtungskorrektur zu chatgpt-15 A2.1. Bei konstantem L bestimmen die Linearfaktoren des quadratischen Leitteils die Ausnahmerichtungen. A1.2 korrigiert den Koszul-Abschluss, A3 streicht (ν,ω)=(0,0). Für Fall eins leitet B1 bei 2 ≠ 0 die Invertierbarkeit von T im generischen Scherparameter aus einer Faserdeterminante her, siehe (18.10). In Charakteristik zwei kann ihr entscheidender Leitkoeffizient verschwinden.

`antigravity-char2-rang-neun.md`, §§1.1–1.5, schließt den Zweig (V1) von Fall A in Charakteristik zwei durch eine Doppelzählung der Faserinzidenzen aus. Die Zählung braucht den Zwischenbefund rk M = 9 aus schluss.md nicht. Damit entfällt für diesen Zweig auch die dort offengebliebene Frage nach der gewichteten Blocksumme.
