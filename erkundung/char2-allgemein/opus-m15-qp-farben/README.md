Außerhalb der Stufen, ungeprüft, kein Status.

# Beilage zu `opus-m15-qp-farben.md`

Lesestand des Repos: `a06513349458ab0ea79366b041c4fc4564a84db2`.

## Aufruf

    sh run.sh

Der Aufruf funktioniert aus jedem Verzeichnis. Er braucht einen C++17-Compiler (`CXX`, Vorgabe `g++`) und `python3` (`PYTHON`), ohne Zusatzpakete. Python läuft immer mit `-I`, daher hat `PYTHONSAFEPATH` keinen Einfluss. Rückgabecode 0 gibt es nur, wenn alle Abgleiche mit `ref/` und alle Gegenproben stimmen. Laufzeit auf zwei Kernen: siehe `lauf.txt`.

## Inhalt

- `src/qpf.cpp`: Farbverfeinerung des Q-Merkmal-Tests. Aufruf `qpf MODUS [K] < Modellzeilen`.
  - `rank [K]`: je Modell Fables Spanntest, Γ-Test und Rangschranke (Satz R des Berichts) für jede Klasse des Registers und jedes n. Ausgabe: eine Zusammenfassung je Modell, Zeilen `R` für die verbleibenden Paare (θ,n) und mit K>0 Zeilen `C` für jedes K-te Paar, das Fables Test besteht.
  - `sample K`: nur die Zeilen `C`.
  - `strong K`: starker relaxierter Test mit lokaler Suche auf den ersten K Restpaaren je Modell.
  - `free`: Farbtest ohne Formbedingung, maximale Färbung.
- `check/verify.py`: unabhängige Nachrechnung der Zeilen `C` in Python, ohne gemeinsamen Code mit dem C++-Programm.
- `ref/models.txt`: die 30 Modelle (aus `fable-m15-q-merkmal/ref/models.txt`, Tafeln {32,1024,65536} und {16,512,32768}).
- `ref/fable-u2.sum`: die Zeilen dieser 30 Modelle aus `fable-m15-q-merkmal/ref/u2.sum`, für den Abgleich der Klassenzahlen.
- `ref/rank.sum`, `ref/rest.cksum`: Zusammenfassung je Modell und `cksum` der sortierten Zeilen `R`.
- `ref/verify.txt`, `ref/free.txt`, `ref/strong.txt`: Referenzen der Gegenproben.
- `lauf.txt`: Protokoll des Referenzlaufs.

## Kodierung

Wie in `fable-m15-q-merkmal/README.md`. Zusätzlich:

- Produkt (a₀,a₁;b₀,b₁): 216 Bits, Position ((j·3+i)·36 + jj·18 + q) für die A-Koordinate i von a_j und das Bit q von b_jj.
- ε-Bild: 3×54 Bits, Block v für die binäre Farbe v=(1,0),(0,1),(1,1), darin Bit i·18+q für e_i⊗x.
- Graphpaar der Farbe v am Punkt p mit Label η: die Produkte κ_a p ⊗ κ_b(p⊗η) und κ_b p ⊗ κ_a(p⊗η), wobei {a,b} die beiden anderen Farben sind und κ_a an der Farbe a verschwindet.

## Gelesene Dateien des Repos

- `CLAUDE.md`, `erkundung/char2-allgemein/auftrag-opus-m15-qp-farben.md`
- `versuche/README.md`, `versuche/V-QM-q-merkmal-m15.md`
- `erkundung/char2-allgemein/fable-m15-q-merkmal.md` und `fable-m15-q-merkmal/` (`src/qmerk.cpp`, `run.sh`, `README.md`, `ref/`)
- `erkundung/char2-allgemein/chatgpt-m15-theta.md` (§5.1), `chatgpt-m15-theta-zwei.md` (Zeilentafel), `chatgpt-m15-theta-drei.md`, `chatgpt-m15-theta-vier.md` (§1–4)
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md`
