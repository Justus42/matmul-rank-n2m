Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots Steigung 44/9 über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` (Dot) mit Prüfer im Ordner daneben. Behauptet ist über F₂ für jedes m:
- m ≥ 9k + 2g + d + 3e + ν + (g + d − q), mit k = 5m − r;
- daraus 9R ≥ 44m (+1), also Steigung ≥ 44/9.

Bisher steht über F₂ die Untergrenze 327/67 [gg: Opus #1801] in `erkundung/lage-n2m.md` §2. Fable hat 44/9 nur unter ρ_H = 0 hergeleitet (`erkundung/moonshots/claude/fable-ersparnis-und-steigung.md` §3, (3′)).

Eingänge laut Bericht:
- in Lean `lean/YangBounds/SlopeDimensions.lean` und `lean/YangBounds/SlopePairSpace.lean` (`uS_add_nu_le`, `qOm_le`);
- Lemma F in `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §§1.1–2.2;
- Lemma D in `erkundung/a10-a12/fable-beweisarchitektur.md` §8;
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0 und §3;
- `erkundung/char2-allgemein/chatgpt-m18-f2-fortsetzung.md` §§1–2.

## Prüfpunkte

1. **§1, Identität (1):** n = 3k + g + d + e und dim S = 2m − k − g aus DIM1/DIM2 mit s = 0. Gilt s = 0 für jedes binäre Minimalverfahren jeder Breite?
2. **§2, Ungleichung (2) ρ_H ≤ u_S:** Q(R) ∈ S, Verschwinden auf Y, Injektivität nach Lemma F nach dem Basiswechsel. Und die Unterscheidung u gegen u_S bei g > 0.
3. **§2, Lean-Eingänge:** Passen die Voraussetzungen von `uS_add_nu_le` und `qOm_le` (Moves, Scaled, Richtung l) auf jedes binäre Minimalverfahren jeder Breite? Gibt es immer eine solche Rahmung?
4. **§2, (K) und 9R ≥ 44m:** die Rechnung, und warum Fable dafür ρ_H = 0 brauchte. Ist die Kette schlüssig oder fehlt ein Glied?
5. **§§3–6 nachrangig:** Syzygienfreiheit (NS) für jedes ρ_H, (K+), die Schranke (B) mit der Tafel und der Rand m = 9k + 2. Diese Abschnitte nur prüfen, wenn §2 trägt.

Den Prüfer laufen lassen. Die Arithmetik von (K) und (B) unabhängig nachrechnen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten. Trägt §2 nicht, benenne die Lücke genau und prüfe §§3–6 nicht weiter.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte, keine ausgeführten Beweise. Nenne dort auch, ob §2 in Lean auf den vorhandenen Sätzen aufbauen könnte und was dafür fehlt.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-kopplungspreis`.
