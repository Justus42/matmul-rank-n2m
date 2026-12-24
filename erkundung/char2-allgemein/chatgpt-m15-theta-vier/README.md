Außerhalb der Stufen, ungeprüft, kein Status.

# Beilage zu `chatgpt-m15-theta-vier.md`

Lesestand des Repos: `c2e2e474e256cde27b11f0c2a6778e58518b8e74`.

## Aufruf

    sh run.sh

Der Aufruf funktioniert aus jedem Verzeichnis und braucht einen C++17-Compiler (`CXX`, Vorgabe `g++`) und `python3` (`PYTHON`). Python läuft immer mit `-I`, daher hat `PYTHONSAFEPATH` keinen Einfluss. Rückgabecode 0 gibt es nur, wenn alle Abgleiche mit `ref/` und alle Gegenproben stimmen. Laufzeit auf 4 Kernen: etwa 12 Minuten (Referenzlauf: 11 min 44 s, siehe `lauf.txt`). Am längsten dauern der dritte Teil des c=3-Registers und die Python-Nachrechnung.

## Inhalt

- `src/sext15.cpp`: reines Sechserraumregister für k_H=15 und m'=15 (dim K₀=1), mit Determinantenbedingung, Injektivitätsfilter, B*-Filter, 45er-Zielspann und u=2-Ebenentest. Aufruf: `sext15 c minB mode [part nparts [stride]]`.
  - Modus 0: normal.
  - Modus 1: χ je Label.
  - Modus 2: ohne det.
  - Modus 3: ohne J₂-Tausch.
- `check/verify.py`: unabhängige Nachrechnung. Gemeinsam mit dem C++-Programm hat sie nur das Zeilenformat, keinen Code. Sie rechnet B*, det≢0 (Auswertung in GF(256)), den Zielspann (Parametrisierung auf einer Basis von X'), die Ebenenmenge, den beweglichen Rang-eins-Transporter und dim(Ziel∩𝒴_univ) nach.
- `ref/c4.txt`, `ref/c3.txt`: Überlebende (B* c Familienindex p… | T | planes) und Stichproben abgelehnter Modelle (`R dim(Ziel∩Spann) …`).
- `ref/c4.sum`, `ref/c3.sum`: Zähler und Histogramm von dim(Ziel∩Spann).
- `ref/c4.head`, `ref/c3.head`: Kopfzeile mit Bahnen und Familien.
- `ref/tables.txt`: Überlebende je Relationentafel und Zahl der u=2-Modelle.
- `ref/c4-mode{1,2,3}.txt|.sum`: Referenzen der Gegenprobe B.

## Gegenproben in `run.sh`

- **A:** `verify.py` auf allen Überlebenden und den abgelehnten Stichproben.
- **B:** Die Modi 1, 2 und 3 auf c=4 müssen die Zählung ändern. Die Lockerungen 1 und 2 müssen alle Überlebenden von Modus 0 behalten.
- **C:** Die Zahl der Q-Räume muss den Gaußschen Binomialkoeffizienten [6 über 3]₂ und [9 über 3]₂ gleichen, die Zahl der Familien 42 und 168.

## Referenzen im Repo (gelesen, Stand oben)

- `erkundung/char2-allgemein/auftrag-chatgpt-m15-theta-vier.md`
- `erkundung/char2-allgemein/chatgpt-m15-theta.md` (§1.2, §1.3, §5.1, §5.2, §6)
- `erkundung/char2-allgemein/chatgpt-m15-theta-zwei.md`
- `erkundung/char2-allgemein/chatgpt-m15-theta-drei.md` (§§3–5) und das ZIP-Programm dort als Vorbild für Kodierung und Zielvektoren
- `erkundung/char2-allgemein/chatgpt-14-8-u-zwei.md` (§§0–3)
- `erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md` (§§1–3.1)
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` (Graphpaar-Begriff)
