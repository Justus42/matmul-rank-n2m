# S12-03: Verfahren mit 40 Produkten für ⟨3,2,8⟩

Auftrag S12-03, Stufe 12, Runde 1, Rolle Verfahrenssucher. Datum 30.11.2026. Punkt 6 des Tors und Glied 7 des Wegs (Protokoll Abschnitt 3, Stufe 12).

Dieser Bericht setzt keinen Status. Den Status setzt nur der Orchestrator. Er hält fest, was gebaut wurde und welche Läufe gemacht wurden.

## Ergebnis

- Datei: `verfahren/3x2x8-r40-hk71.json`
- SHA-256 der Datei: `ec9d78c303279d7e92496731f901c6c82985147d8c81ebe77c51d77572d35770`
- 40 Produkte für C = A·B mit A 3×2 und B 2×8, Zahlbereich `"Z"`
- Erzeuger: `lean/prosa/s12_03_erzeuger.py` (SHA-256 `defaa07a65266162195515db7ffa058e28f4cc363f059c9e6d7e3321135d5537`), nur Python-Standardbibliothek. Ein zweiter Lauf des Erzeugers liefert eine byte-gleiche Datei (gleicher SHA-256)
- Beide Prüfprogramme geben `ANGENOMMEN` mit Rückgabewert 0 aus (Wortlaut unten)

## Zahlbereich

`ring` ist `"Z"`. Alle Koeffizienten sind ganze Zahlen, und zwar in `u`, `v` und `w` nur −1, 0 und 1. Nach Abschnitt 4 von `verfahren/README.md` gilt das Verfahren damit über ℤ und folglich über jedem Körper jeder Charakteristik, auch Charakteristik 2 und 3. Es gibt keine Nenner, also keine ausgenommenen Charakteristiken.

## Quelle und Herkunft

Eigener Bau nach dem Bauplan von J. E. Hopcroft und L. R. Kerr, On minimizing the number of multiplications necessary for matrix multiplication, SIAM J. Appl. Math. 20(1) (1971), 30–36, Satz 1, auf demselben Weg wie `verfahren/3x2x5-r25-hk71.json` und `verfahren/3x2x7-r35-hk71.json` (Beschreibung in `verfahren/3x2x7-r35-nachrechnung.md`). Die Diagonalverfahren stammen aus `3x2x5-r25-hk71`. Das Original HK71 hat der Verfasser nicht gelesen. Es wurden **keine fremden Daten und kein fremder Code übernommen**; der Erzeuger ist neu geschrieben, die Paarprodukte bestimmt er selbst durch Suche. Deshalb gibt es keinen neuen Eintrag in `lit/LIZENZEN.md` (Protokoll 11.3). Es fand keine allgemeine Suche statt (kein SAT, kein Flip-Graph) und keine Suche nach einem Verfahren mit 39 Produkten.

40 = (3·3·8 + 8)/2 ist die Hopcroft-Kerr-Zahl ⌈(3pn + max(n,p))/2⌉ für p = 3, n = 8.

## Konstruktion in Kürze

1. **Ergänzung von A.** Ā = M·A mit 8 Zeilen, M = [e0; e1; e2; e0; e1; e2; e0+e1; e0+e2]. Für jedes l bilden die Zeilen l−1, l, l+1 (zyklisch mod 8) von M eine 3×3-Matrix mit Determinante ±1. Der Erzeuger findet M durch Tiefensuche über Zeilen mit Einträgen −1, 0, 1 und prüft alle 8 Fenster.
2. **Paarung.** Zeile r von Ā, x_r = (a_r, b_r), gehört zu Spalte r von B, y_r = (c_r, d_r).
3. **Diagonalen, Produkte 1 bis 16.** Zeile r berechnet x_r·y_r mit 2 Produkten nach Diagonalverfahren 1, 2, 1, 2, 1, 2, 1, 2 für r = 0 … 7:
   - Verfahren 1: b(c+d) und (a−b)c
   - Verfahren 2: a(c+d) und (a−b)d, letzteres mit Vorzeichen −1

   Weil 8 gerade ist, braucht der Kreis kein Verfahren 3 (anders als bei 3×2×5 und 3×2×7).
4. **Nachbarpaare, Produkte 17 bis 40.** Für jedes zyklische Paar (r, r+1), in der Reihenfolge (0,1), (1,2), …, (7,0), kommen 3 Produkte dazu, sodass die 7 Produkte des Paars x_r·y_{r+1} und x_{r+1}·y_r aufspannen. Gesucht wurde erschöpfend über alle Linearformen mit Koeffizienten −1, 0, 1 in den lokalen Koordinaten (a_r, b_r, a_s, b_s) und (c_r, d_r, c_s, d_s): Kandidaten werden nach ihrem Bild modulo des Raums aus den 4 Diagonalformen und den 2 Zielformen gruppiert, in jeder Gruppe werden Tripel getestet; gewählt wird das Tripel mit der kleinsten Summe der Beträge. Die Suche rechnet modulo einer großen Primzahl; die Richtigkeit hängt daran nicht, sie folgt aus Schritt 6 und den Prüfprogrammen. Paartypen (1,2) und (2,1) abwechselnd. Gefundene lokale Produkte (α, β):
   - Typ (1,2): ((0,1,−1,0), (1,0,0,−1)), ((0,1,0,−1), (0,1,0,1)), ((1,0,−1,0), (1,0,1,0))
   - Typ (2,1): ((0,1,0,−1), (0,1,0,−1)), ((1,0,−1,0), (1,0,−1,0)), ((1,0,0,−1), (0,1,1,0))
5. **Rücklösen.** Spalte l von C ist A·y_l. Aus den Produkten liegen x_{l−1}·y_l, x_l·y_l und x_{l+1}·y_l vor, die Einträge von (Fenster von M)·A·y_l; das Fenster ist ganzzahlig invertierbar.
6. **w.** Für jeden der 24 Einträge von C bestimmt der Erzeuger die Koeffizienten durch exakte Gauß-Elimination über ℚ (`fractions.Fraction`) aus den 40 Bilinearformen. Alle Werte sind ganz; der Erzeuger bricht ab, wenn ein Nenner ≠ 1 auftritt.

Laufzeit des Erzeugers: etwa 0,3 Sekunden auf einem Kern. Nach Abschnitt 5.2 zählt der Erzeuger nicht als Prüfung.

Aufruf:

```
$ python3 lean/prosa/s12_03_erzeuger.py verfahren/3x2x8-r40-hk71.json
M = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1)]
methods = [1, 2, 1, 2, 1, 2, 1, 2]
pair types = [(1, 2), (2, 1), (1, 2), (2, 1), (1, 2), (2, 1), (1, 2), (2, 1)]
pair (1, 2) [((0, 1, -1, 0), (1, 0, 0, -1)), ((0, 1, 0, -1), (0, 1, 0, 1)), ((1, 0, -1, 0), (1, 0, 1, 0))]
pair (2, 1) [((0, 1, 0, -1), (0, 1, 0, -1)), ((1, 0, -1, 0), (1, 0, -1, 0)), ((1, 0, 0, -1), (0, 1, 1, 0))]
coefficients in u = [-1, 0, 1]
coefficients in v = [-1, 0, 1]
coefficients in w = [-1, 0, 1]
```

## Läufe der Prüfprogramme

Umgebung: Python 3.13.18; cargo 1.97.0 (c980f4866 2026-06-30), rustc 1.97.0 (2d8144b78 2026-07-07). Die Prüfprogramme sind unverändert, Stand `stufe12` bei Commit `6977f77edc5b33794eb19f37bb6f69d3c2d1de38`. Aufrufe aus der Wurzel des Repos, Datei mit dem SHA-256 oben.

### Programm 1, Python

```
$ python3 pruefer/python/pruefer.py verfahren/3x2x8-r40-hk71.json
ANGENOMMEN 3x2x8-r40-hk71 3x2x8 rank=40 ring=Z
```

Rückgabewert: 0

### Programm 2, Rust

```
$ (cd pruefer/rust && cargo build --release)
   Compiling num-rational v0.4.2
   Compiling pruefer-rust v0.1.0 (/home/user/matmul-rank-n2m/pruefer/rust)
    Finished `release` profile [optimized] target(s) in 7.56s
$ pruefer/rust/target/release/pruefer verfahren/3x2x8-r40-hk71.json
ANGENOMMEN 3x2x8-r40-hk71 3x2x8 rank=40 ring=Z
```

Rückgabewert: 0

Beide Ausgaben haben keine Hinweiszeilen, also kein Produkt mit ganz null `u`, `v` oder `w`. Beide Programme rechnen exakt (ganze Zahlen beziehungsweise Brüche, keine Gleitkommazahlen).

### Gegenprobe

Eine Kopie mit einem absichtlichen Vorzeichenfehler (`products[0].w[0][0]` von `1` auf `-1`, außerhalb des Repos im Arbeitsordner der Sitzung) lehnen beide Programme ab:

```
$ python3 pruefer/python/pruefer.py <kopie>/3x2x8-r40-hk71.json
ABGELEHNT 3x2x8-r40-hk71 2 von 2304 Gleichungen verletzt, erste: i=0 j=1 j'=0 l=0 i'=0 l'=0 Wert=-2 erwartet=0
VERLETZT i=0 j=1 j'=1 l=0 i'=0 l'=0 Wert=-1 erwartet=1
```

Rückgabewert: 1

```
$ pruefer/rust/target/release/pruefer <kopie>/3x2x8-r40-hk71.json
ABGELEHNT 3x2x8-r40-hk71 2 von 2304 Gleichungen verletzt, erste: i=0 j=1 j'=0 l=0 i'=0 l'=0 Wert=-2 Soll=0
VERLETZT i=0 j=1 j'=0 l=0 i'=0 l'=0 Wert=-2 Soll=0
VERLETZT i=0 j=1 j'=1 l=0 i'=0 l'=0 Wert=-1 Soll=1
```

Rückgabewert: 1

2304 = (3·2)·(2·8)·(3·8) Gleichungen, wie in Abschnitt 2 des Formats.

## Hinweise für den Orchestrator

- Am Format und an den Programmen ist nichts aufgefallen, das nicht passt.
- Beide Programme hat derselbe Agent (dieser Verfahrenssucher) aufgerufen. Geschrieben wurden sie von verschiedenen Subagenten (A-08, A-09, S1-07, S1-08). Ob das für Abschnitt 5.2 reicht oder ob ein Prüfer die Läufe wiederholen soll, entscheidet der Orchestrator.
- Für Glied 7 (Lean-Satz nach dem Muster von `lean/YangBounds/Upper3x2x7.lean`) sind die Koeffizienten klein (nur −1, 0, 1).

## Verbrauch

0 Subagenten, 0 Fremdmodell-Anfragen. Dauer aus den Git-Zeitstempeln der Commits auf dem Zweig.
