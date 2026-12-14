Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenproben zur Gesamtlesung der Beweisfassung ⟨4,2,m⟩, m = 6 bis 9

Hier liegen die drei Programme, mit denen die Gesamtlesung von `erkundung/n2n/chatgpt-n4-beweisfassung.md` ihre Gegenproben gerechnet hat. Der Bericht dazu ist `erkundung/n2n/fable-gesamtlesung-n4.md` (Pull Request #1183), Abschnitte 4 und 6.1. Die Programme sind eigener Code ohne fremde Vorlage.

Die Programme rechnen Beispiele und zählen Fälle auf. Sie belegen keinen Schritt der Beweisfassung und setzen keinen Status.

## Voraussetzungen

- Python 3. Gerechnet wurde mit Python 3.13.18.
- `probe_identities.py` braucht zusätzlich `sympy`. Gerechnet wurde mit sympy 1.14.0. Die beiden anderen Programme brauchen nur die Standardbibliothek.
- Alle Aufrufe gehen vom Wurzelverzeichnis des Repos aus.
- Jedes Programm endet mit Rückgabewert 0, wenn alle Vergleiche stimmen, sonst mit 1.
- Laufzeit: jeder einzelne Aufruf unter zehn Sekunden.

## 1. `case_tree.py`: Aufzählung des Fallbaums

Zählt für m = 6, 7, 8, 9 alle ganzzahligen Tupel (ρ, δ, s, l, t, h) auf, die die Grundschranken aus §2 und §4 der Beweisfassung erfüllen, und ordnet jedes dem Zweig aus §§3 bis 6 zu, der es ausschließt. Ein Tupel ohne Zweig wird als `OPEN` gedruckt. Das Programm vergleicht nur die Arithmetik der Fallunterscheidung, nicht die Lemmata hinter den Zweigen.

Eingabedateien: keine.

```
python3 erkundung/n2n/gegenproben-n4/case_tree.py
```

Erwartete Ausgabe:

```
m = 6: 26 profiles, 0 open
    3.4 (K5)                      19
    5.4 (D1)                       2
    6 (Tline)                      1
    6.1 (Inv)+(Qmin)               3
    6.1 profile (3,5,8,1)          1
m = 7: 41 profiles, 0 open
    3.4 (K5)                      25
    4.1 (BS)                       4
    5.2 (3,1) (Inv)                1
    5.2 (SS)                       7
    5.2 (Tline)                    1
    5.4 (D1)                       2
    6.2 (SI)+(Qmin)                1
m = 8: 67 profiles, 0 open
    3.4 (K5)                      29
    4.1 (BS)                      23
    5.1 m=8 common kernel          1
    5.2 (3,1) (Inv)                1
    5.2 (SS)                       8
    5.2 (Tline)                    1
    5.3 (4,1) (Inv)                1
    5.3 (SS6)                      2
    5.4 (D1)                       1
m = 9: 82 profiles, 0 open
    3.4 (K5)                      32
    4.1 (BS)                      24
    5.1 m=9 (HK)+(Qshort)          2
    5.2 (3,1) (Inv)                1
    5.2 (4,1) (HK)+(Qshort)        1
    5.2 (SS)                      11
    5.2 (Tline)                    1
    5.3 (4,1) (Inv)                1
    5.3 (SS6)                      5
    5.3 (Tline)                    1
    5.4 (D1)                       3
open profiles in total: 0
```

Die Zahlen hinter den Zweigen zählen Tupel einschließlich t, deshalb sind es mehr als die Profile in der Tabelle der Beweisfassung.

## 2. `probe_identities.py`: (S_y), (R), (QS) und (I1) an echten Zerlegungen

Rechnet über K(z), K = ℚ oder 𝔽_p, den gemeinsamen Kern D einer Zerlegung von ⟨n,2,m⟩ aus und vergleicht für jeden Basisvektor y von D:

- die Rückkehrgleichung (S_y) aus §3.1,
- die polare Identität (R) aus §3.1,
- den Rang der gewichteten Quadriken aus (QS), §3.2: erwartet wird n(n+1)/2,
- bei dim D ≥ 2 die Schranke (I1) aus §3.4 für jedes Paar.

Vorab vergleicht das Programm die drei Identitäten (8) aus §3.1. Damit fällt eine fehlerhafte Eingabedatei auf.

Quelle der Zerlegung ist `strassen` (⟨2,2,2⟩, r = 7), `strassen+column` (⟨2,2,3⟩, r = 11: Strassen auf den ersten beiden Spalten, vier Einzelprodukte für die dritte) oder eine Datei im Format von `verfahren/README.md`. Die Charakteristik wählt `--char`, ohne Angabe 0.

Eingabedateien aus `verfahren/`:

- `3x2x5-r25-hk71.json`, `3x2x7-r35-hk71.json`, `3x2x8-r40-hk71.json`: dort ist dim D = 1.
- `3x2x6-r30-hk71.json`, `4x2x4-r26-s001.json`: dort ist D = 0, das Programm meldet das und rechnet nichts weiter.

Aufrufe:

```
python3 erkundung/n2n/gegenproben-n4/probe_identities.py strassen
python3 erkundung/n2n/gegenproben-n4/probe_identities.py strassen --char 2
python3 erkundung/n2n/gegenproben-n4/probe_identities.py strassen+column
python3 erkundung/n2n/gegenproben-n4/probe_identities.py strassen+column --char 2
for f in 3x2x5-r25-hk71 3x2x7-r35-hk71 3x2x8-r40-hk71; do
  for c in 0 2 3; do
    python3 erkundung/n2n/gegenproben-n4/probe_identities.py verfahren/$f.json --char $c
  done
done
python3 erkundung/n2n/gegenproben-n4/probe_identities.py verfahren/3x2x6-r30-hk71.json
python3 erkundung/n2n/gegenproben-n4/probe_identities.py verfahren/4x2x4-r26-s001.json
```

Erwartete Ausgabe, in dieser Reihenfolge:

```
strassen over Q(z): n=2 m=2 r=7 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 2 of 2, weighted quadrics: rank 3 of 3
strassen over GF(2)(z): n=2 m=2 r=7 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 2 of 2, weighted quadrics: rank 3 of 3
strassen+column over Q(z): n=2 m=3 r=11 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 2 of 2, weighted quadrics: rank 3 of 3
strassen+column over GF(2)(z): n=2 m=3 r=11 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 2 of 2, weighted quadrics: rank 3 of 3
3x2x5-r25-hk71.json over Q(z): n=3 m=5 r=25 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x5-r25-hk71.json over GF(2)(z): n=3 m=5 r=25 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x5-r25-hk71.json over GF(3)(z): n=3 m=5 r=25 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x7-r35-hk71.json over Q(z): n=3 m=7 r=35 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x7-r35-hk71.json over GF(2)(z): n=3 m=7 r=35 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x7-r35-hk71.json over GF(3)(z): n=3 m=7 r=35 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x8-r40-hk71.json over Q(z): n=3 m=8 r=40 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x8-r40-hk71.json over GF(2)(z): n=3 m=8 r=40 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x8-r40-hk71.json over GF(3)(z): n=3 m=8 r=40 dim D = 1
    y#0: (S_y) ok, (R) ok, rk E_y = 3 of 3, weighted quadrics: rank 6 of 6
3x2x6-r30-hk71.json over Q(z): n=3 m=6 r=30 dim D = 0
    nothing to probe
4x2x4-r26-s001.json over Q(z): n=4 m=4 r=26 dim D = 0
    nothing to probe
```

Grenzen: Die Beispiele decken nur n = 2 und n = 3 und nur dim D = 1. Die Schranke (I1) braucht dim D ≥ 2 und wird deshalb an keinem dieser Beispiele gerechnet; das Programm würde sie drucken, wenn eine Eingabe sie zuließe. Für n = 4 liegt keine Zerlegung mit D ≠ 0 vor.

Hinweis zur Umsetzung: Gleichheit in K(z) wird über Differenzen verglichen. Über 𝔽_p mit p > 2 legt sympy gleiche Brüche nicht immer in derselben Normalform ab; ein direkter Vergleich meldet dann zu Unrecht eine Abweichung.

## 3. `normal_form.py`: Normalform und Yangs Gleichung (1) an ⟨4,2,4⟩

Liest eine Zerlegung von ⟨4,2,m⟩, setzt für z ein zufälliges Element von 𝔽_p mit p = 2³¹ − 1 ein, baut a, b, W, J, Q, F₁, F₂, F₃, L und H wie in §2 der Beweisfassung und vergleicht die Ränge mit dim Q = r − 5m, Yangs Gleichung (1), (S_t), (S), (BS), ρ ≥ 3, den Schranken für s und (K5). Ohne Angabe laufen die Samen 1 und 2; weitere Samen können hinter dem Dateinamen stehen.

Eingabedatei aus `verfahren/`: `4x2x4-r26-s001.json`.

```
python3 erkundung/n2n/gegenproben-n4/normal_form.py verfahren/4x2x4-r26-s001.json
```

Erwartete Ausgabe:

```
4x2x4-r26-s001.json, seed 1: r=26 m=4 dimQ=6 rho=4 l=6 q=2 h=11 delta=0 t=3 s=0
    ok    dim Q = r - 5m
    ok    Yang (1): 3m + h <= l + 3 dim Q
    ok    (S_t): h >= 2 rho + delta + t
    ok    (S): 2h >= 3 rho + l + 2 delta
    ok    (BS): q <= 2 rho - delta
    ok    q = l - rho
    ok    rho >= 3
    ok    m - rho - 2 delta <= s <= m - rho
    ok    (K5): s >= 2 implies s <= m - 5
4x2x4-r26-s001.json, seed 2: r=26 m=4 dimQ=6 rho=4 l=6 q=2 h=11 delta=0 t=3 s=0
    ok    dim Q = r - 5m
    ok    Yang (1): 3m + h <= l + 3 dim Q
    ok    (S_t): h >= 2 rho + delta + t
    ok    (S): 2h >= 3 rho + l + 2 delta
    ok    (BS): q <= 2 rho - delta
    ok    q = l - rho
    ok    rho >= 3
    ok    m - rho - 2 delta <= s <= m - rho
    ok    (K5): s >= 2 implies s <= m - 5
```

Grenzen: Die Zerlegung hat m = 4 und r = 6m + 2. Die Probe zeigt nur, dass H, L, J und Q hier so gebaut sind, dass Yangs Gleichung (1) und (S_t) an einem echten Beispiel aufgehen; über m = 6 bis 9 sagt sie nichts. Ein zufällig eingesetztes z kann Ränge in seltenen Fällen senken, deshalb zwei Samen.
