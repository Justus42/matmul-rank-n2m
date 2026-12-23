Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Fables Satz 1 und der Steigung 885/181 über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/moonshots/claude/fable-randtyp-steigung.md` (Fable, #1992) mit Programmen im Ordner daneben. Behauptet ist über F₂:
- **Satz 1:** dim K₂(H) ≤ 7D + 5u − 3μ₀ ≤ 12(g + d + q) ≤ 24(g + d);
- daraus 20m ≥ 181k + g + 60e, also 181·R ≥ 885·m, und eine Steigung von mindestens 885/181;
- im Randtyp g = e = 0, d = 1, ρ_H = 1 fällt m = 9k + 2 für k ≥ 23.

Eingänge laut Bericht: Lemma F, q ≤ g + d (`qOm_le`), n ≥ 3k + g + d, Dots Kopplungspreis mit Formel für M_{Y,0} (gegengelesen #1977), Dots Schranke (B).

## Prüfpunkte

1. **§2:** der feste Fehlerraum D₁ mit dim D₁ = g + d_Ω + q, und dass alle ersten Brent-Fehler darin liegen.
2. **§§3–5:** Satz 1 Schritt für Schritt, besonders der Kernschritt. Fable konnte ihn nicht an echten Kernvektoren nachrechnen, weil keines der Testverfahren eine quadratische H-Relation hat.
3. **Die lineare Arithmetik** zu 181·R ≥ 885·m (Zertifikat in `schranke.py`) und der Randtyp-Schluss. Unabhängig nachrechnen.
4. **Die Lage der Konstanten:** Stimmt Fables Analyse in §8, dass β = 6 die Grenze dieser Art Argument ist und dass 6B der teure Summand ist?

Die Programme laufen lassen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten. Trägt Satz 1 nicht, benenne die Lücke genau.

## Lieferung

Ein Bericht `erkundung/moonshots/claude/opus-gegenlesung-fable-randtyp.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte, keine ausgeführten Beweise. Nenne dort auch, welcher Hebel zur Senkung von β am meisten verspricht.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-fable-randtyp`.
