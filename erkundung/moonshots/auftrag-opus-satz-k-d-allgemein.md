Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Ebenensatz K und Satz D für allgemeines m

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Zweck

Die Kartierung `erkundung/moonshots/claude/opus-kartierung-allgemein.md` (§6) stellt zwei Hebel an die Spitze:
- **H1:** den Ebenensatz K in m-Form;
- **H2:** Satz D mit Dimensionsparameter.

Beide sind im Kern schon frei von m, nur ihre Folgerungen sind mit den Zahlen von m = 14 geschrieben. Justus' Leitlinie: Bei ähnlichem Lean-Aufwand ist der allgemeinere oder elegantere Beweis zu bevorzugen. Ein menschlicher Leser soll die Sätze ohne die Profilberichte verstehen können.

## Quellen

Unter `erkundung/char2-allgemein/`, keine davon gegengelesen außer wo vermerkt:
- `chatgpt-14-3-h4.md` §§4–6: labelkorrigierte Kontraktion, 3h ≤ 14, Codepreis. Gegengelesen in `opus-gegenlesung-dot-h4.md`, Präzisierungen Q1–Q3.
- `chatgpt-14-3-h5.md`: §2 (Binarität bei θ = 1, Rang-11-Ausschluss), §3 (Satz D, Fano-Tafel), §3.1 (Codedimension, Griesmer).
- `chatgpt-14-3-h5-theta-eins.md` §2: affiner Viererträger, reiner Relationspreis β_c − w_c ≥ 2, κ₀ ≤ 11 ohne K5.
- Für die Instanz bei 13: `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md` §3.2.

## Aufgabe

1. **Satz K (Ebenensatz):** Formuliere ihn für allgemeines m und k_H als Satz mit vollständigen Voraussetzungen und beweise ihn sauber. Kern: Liegen alle aktiven Ω in einer binären Ebene, dann gilt A ⊗ M_f = U und 3h ≤ m. Dazu kommt die Binaritätsfolgerung bei θ = 1, einschließlich des Ausschlusses eines ausgerichteten Bildes von Kodimension eins. Arbeite Q1–Q3 ein.
2. **Satz D:** Formuliere den Relationscodesatz (Mindestgewicht ≥ 9) frei von m. Gib die Dimensionsschranke des Codes und die Griesmer-Folgerung mit m, β, H als Parametern an. Nimm den reinen Relationspreis aus `h5-theta-eins` §2 auf, wenn er sich ohne Zusatzannahmen allgemein fassen lässt.
3. **Instanzen:** Zeige für m = 13, 14 und 15 je in einer Tafel, welche bisherigen Einzelschlüsse reine Instanzen sind. Nenne, wo eine Voraussetzung bei 15 nicht erfüllt ist (etwa dim K ≥ 3).
4. **Unabhängige Nachrechnung:** Rechne die endliche Fano-Tafel von Satz D (Linienmultimengen bis n = 8, Kreuzrang modulo Endpunktspann) mit eigenem Code nach, ohne Dots `relation.py` zu verwenden. Nimm eine absichtlich verfälschte Gegenprobe dazu (ohne Gruppengleichungen muss der Ausschluss scheitern).

Wo ein Schritt einer Quelle nicht trägt, schreib das offen hin, mit genauer Stelle. Keine neuen Profilfälle bearbeiten.

## Lieferung

- `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- `erkundung/moonshots/claude/opus-satz-k-d-allgemein/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-satz-k-d-allgemein` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
