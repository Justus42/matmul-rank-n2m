Außerhalb der Stufen, ungeprüft, kein Status.

# Beilage zu `fable-m15-q-merkmal.md`

Lesestand des Repos: `e5e15e93ad71fea82834b47d4d3f78da8977e4cd`.

## Aufruf

    sh run.sh

Der Aufruf funktioniert aus jedem Verzeichnis und braucht einen C++17-Compiler (`CXX`, Vorgabe `g++`) und `python3` (`PYTHON`). Python läuft immer mit `-I`, daher hat `PYTHONSAFEPATH` keinen Einfluss. Rückgabecode 0 gibt es nur, wenn alle Abgleiche mit `ref/` und alle Gegenproben stimmen. Laufzeit auf 2 Kernen: knapp 3 Minuten (Referenzlauf: 2 min 38 s, siehe `lauf.txt`). Am längsten dauert die Python-Nachrechnung.

## Inhalt

- `src/qmerk.cpp`: der Q-Merkmal-Test im reinen Sechserraummodell (k_H=15, dim K₀=1). Aufruf: `qmerk MODUS < Modellzeilen`.
  - `base`: Zielspanntest und Ebenenmenge der Eingangszeilen, mit eigenem Code nachgerechnet.
  - `u2`: die 54 Modelle mit Ebene, u=2. Zusammenfassung je Modell und Zeilen `S` für jede bestehende Formklasse.
  - `u3`: die Modelle ohne Ebene mit B*=26 oder 27, u=3.
  - `u2free`, `u3free`: Gegenprobe, der Wert der Form auf χ=1-Typen bleibt frei.
  - `cover`: Summe der Bahnlängen der Klassenvertreter gegen eine unabhängige Zählung.
  - `sample K`: wie `u2`/`u3`, gibt aber jeden K-ten Kandidaten mit seiner höchsten Zahl an Zielrichtungen aus (Zeilen `C`).
- `check/verify.py`: unabhängige Nachrechnung in Python, ohne gemeinsamen Code mit dem C++-Programm. Proben V1 bis V6, siehe Bericht §6.
- `ref/models.txt`: die 228 Überlebenden aus `chatgpt-m15-theta-vier/ref/c4.txt` und `c3.txt` (Zeilen ohne `R`), Format `B* c Familienindex p… | T | planes P`.
- `ref/u2.sum`, `ref/u3.sum`: Zusammenfassung je Modell. Bei erzwungener Klasse: Quadrik, höchste Zahl an Zielrichtungen, Zahl der bestehenden n und Histogramm über n. Bei aufgezählter Klasse: Zahl der Kandidaten, Zahl der bestehenden Klassen und Histogramm über die Kandidaten.
- `ref/u2-rest.cksum`, `ref/u3-rest.cksum`: `cksum` der sortierten Zeilen `S`. Die Listen selbst erzeugt `qmerk u2` bzw. `qmerk u3` in etwa 15 Sekunden.
- `ref/u2free.sum`, `ref/u3free.sum`, `ref/cover.txt`, `ref/verify.txt`, `ref/tally.txt`: Referenzen der Gegenproben und der Zählung.
- `lauf.txt`: Protokoll des Referenzlaufs (dash, aus `/` gestartet, `PYTHONSAFEPATH=1`, auf zwei Kerne beschränkt).

## Kodierung

- x∈X′⊂A⊗V*: 18 Bits, Bit i·6+g ist die A-Koordinate i am Label g (wie in `sext15.cpp`).
- Quadrik q∈Sym²A*⊗V: 36 Bits, Bit k·6+g für das Monom k in der Reihenfolge x₀², x₁², x₂², x₀x₁, x₀x₂, x₁x₂.
- Bilinearform Φ∈A*⊗A*⊗V: 54 Bits, Bit (i·3+j)·6+g. Die obere Hebung einer Quadrik setzt das Monom x_ix_j (i≤j) auf den Eintrag (i,j).
- Funktional θ: sieben Werte t_p∈V (6 Bits) für p=1,…,7, zu lesen modulo T(p).
- n(z): drei Vektoren n⁰, n¹, n² in A für die Koeffizienten von z₀², z₀z₁, z₁². Bei u=2 laufen sie über die beiden Achsen außerhalb der Ebenennormalen.

## Gelesene Dateien des Repos (Stand oben)

- `erkundung/char2-allgemein/auftrag-fable-m15-q-merkmal.md`
- `erkundung/char2-allgemein/chatgpt-m15-theta.md`, `-zwei.md`, `-drei.md`, `-vier.md`
- `erkundung/char2-allgemein/chatgpt-m15-theta-vier/` (`src/sext15.cpp`, `check/verify.py`, `ref/`, `run.sh`)
- `erkundung/steigung-150-31/uebergabe-chatgpt.md` (§1, Rahmen)
- `erkundung/a10-a12/fable-beweisarchitektur.md` (§3, Lemma S)
- `versuche/README.md`, `versuche/V-M1415-moonshot-restprofile.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`
