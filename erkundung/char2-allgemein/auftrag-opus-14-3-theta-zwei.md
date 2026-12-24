Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): ⟨3,2,14⟩ über F₂, Profil 14.3 mit θ ≥ 1, zweiter Anlauf mit der Rahmenidentität

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Nach der Sechzehner-Arbeit hängt m = 14 über F₂ (Ziel 70) nur noch an der Klasse θ ≥ 1: an 14.3 mit θ ≥ 1 und am Rest von 14.8 (`erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`, T3, T7, T8). Die straffe Seite ist bis m = 15 ausgeschlossen. Die Berichte dazu sind nicht gegengelesen, die Gegenlesung läuft.

Bei 14.3 mit θ ≥ 1 sind die Hängestellen H1 bis H7 aus `erkundung/char2-allgemein/opus-14-3-theta.md` offen. Neue Werkzeuge aus der Theta-Karte:
- T1: θ + σ₃ = g + u + d_Ω + q;
- T2: bei g = 0 gilt θ ≤ u + d_Ω + q, das Tupel (0, 0, 0) ist ausgeschlossen, und bei u + d_Ω + q = 1 folgen θ = 1, σ₃ = 0 und |Y_c| = dim V − dim D_c;
- T7: die Zuordnung der Hängestellen zu θ und σ₃.

Dazu kommen die Ansätze aus Teil 2 der Karte (T10):
- (A) farbweise Gleichheit |Y_c| = 27 − dim D_c in den Zweigen (0, 0, 1) von H1 und H2;
- (C) H6 und H3 auf der gekürzten Tupelliste mit θ ≤ u + d_Ω + q.

## Ziel

Ein Ziel: **möglichst viele der Hängestellen H1 bis H7 von 14.3 mit θ ≥ 1 schließen.** Fang mit (A) bei H1 und H2 an, dann (C) bei H6 und H3. Danach H4, H5 und der echte θ ≥ 1-Teil von H7 (Senkung von κ₀). Für jede Hängestelle ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle. Eingänge: (IH_14) als Induktionsvoraussetzung, dazu die genannten Berichte. Die Werte R₂(m) = 5m für m ≥ 14 sind keine Eingänge.

**Abbruchregel:** Gibt es bei einer Hängestelle nach drei Ansätzen keinen Fortschritt, geh zur nächsten. Unwahrscheinlichere Wege sind erwünscht, wenn du sie begründest.

## Lieferung

Genau eine Datei `erkundung/char2-allgemein/opus-14-3-theta-zwei.md`, mit Tafel am Anfang. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Bei Rechnungen dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH), Referenzausgabe und **Gegenproben** (mindestens zwei verfälschte Filterstufen, die der Vergleich erkennt). Eigener Zweig von `main`, Pull Request an `main`, Titel beginnt mit `opus-14-3-theta-zwei`, ohne Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
