Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): nichtbinäres θ ≥ 2 bei 14.3 mit der Länge

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Lage

Fable zeigt in `erkundung/moonshots/claude/fable-theta-zwei.md` (Satz M), dass (R1), die universelle Lage, a = 4, k_H = 12, K₂ = 0 und m = 14 ein nichtbinäres ℰ zulassen, sobald die Länge frei ist. Das Maximalmodell hat 128 oder 129 Produkte statt 69. Jeder Ausschluss muss also einen Eingang benutzen, der dim V = 27 sieht: Klassenbudgets, |Ω|, Lemma S mit einer Aussage über Erzeugung oder einen Punktpreis.

Fables Werkzeuge:
- Satz G: Gradform; bei Graden ≤ 1 ein binäres Problem in A ⊗ F₂^h mit h > a.
- Satz N: |Ω| ≥ 3h_bin − dim Z(U).
- Lemma S1: Keilpunkt.
- Satz P: Normalenpreis mit Keilpunkt, im Typ (3,1) Schlupf eins.

Seine Wiedereinstiege (§9 und `versuche/V-FTZ-theta-zwei-laenge.md`):
- (a) Satz B (Punktpreis) für Produkte der Form x = p ⊗ ν + a₀ ⊗ t, y = q ⊗ ν + a₀ ⊗ s in der fast direkten Lage, die Satz P erzwingt;
- (b) vollständige Aufzählung der Teilräume der Kodimension ≥ 2 im verfeinerten Modell bis auf Symmetrie.

Der binäre Teil (r_σ = 0) geht getrennt an Dot und ist nicht Gegenstand.

## Ziel

Ein Ziel: **Schließe den nichtbinären Typ (3,1) bei θ = 2 aus**, also H4 außen und H5 bei θ = 2, jeweils r_σ = 1 mit Graden ≤ 1, über einen Eingang, der die Länge sieht. Danach, falls Zeit bleibt: die übrigen Typen und θ = 3. Hochrisiko-Routen sind erlaubt.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt benennst du die Hängestelle und legst den Ansatz unter `versuche/` ab.

## Lieferung

- `erkundung/moonshots/claude/opus-theta-zwei-laenge.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird, `erkundung/moonshots/claude/opus-theta-zwei-laenge/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-theta-zwei-laenge` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
