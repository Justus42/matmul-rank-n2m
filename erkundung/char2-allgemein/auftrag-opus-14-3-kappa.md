Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3 mit θ ≥ 1, Hängestelle H7 (Senkung von κ₀) und H2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

`erkundung/char2-allgemein/opus-14-3-theta-zwei.md` (nicht gegengelesen):
- H1 fällt in allen Zweigen.
- H2 ist im Zweig „voll + billig kollinear“ mit 24 = 24 offen, im Zweig „billig + billig“ mit Gleichheit in Lemma S.
- **H3a hängt an H7:** Der Widerspruch steht, sobald κ₀ ≤ 8 ist. Auch H6 hängt an H7 (κ₀ ≤ 11 bei π′ = 1).

Die Herkunft von κ₀ und (K5) stehen in `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §6, der Vorgänger in `opus-14-3-theta.md` §9.

## Ziel

Ein Ziel, in dieser Reihenfolge:
1. **H7:** κ₀ ≤ 8 im Zweig π′ = 4, (0,1,1) von H3a zeigen, oder κ₀ ≥ 9 genau beschreiben. Danach, wenn möglich, κ₀ ≤ 11 bei π′ = 1 (H6).
2. **H2:** die beiden Gleichheitszweige mit der verschärften Struktur aus §4 des Vorgängers.

Für jeden Punkt ein Ergebnis: ausgeschlossen bzw. gezeigt, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle. Eingänge: (IH_14) als Induktionsvoraussetzung und die genannten Berichte. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Punkt nach drei Ansätzen keinen Fortschritt, geh zum nächsten. Unwahrscheinlichere Wege sind erwünscht, wenn du sie begründest.

## Lieferung

Genau eine Datei `erkundung/char2-allgemein/opus-14-3-kappa.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Bei Rechnungen dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH), Referenzausgabe und Gegenproben. Eigener Zweig, Pull Request an `main`, Titel beginnt mit `opus-14-3-kappa`, ohne Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
