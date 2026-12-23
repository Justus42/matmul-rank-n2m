Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots F₂-Beweisarchitektur

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/char2-allgemein/chatgpt-f2-architektur.md` (Dot) mit Prüfer im Ordner daneben. Gelesen werden nur die **neuen** Aussagen, nicht die übernommenen alten Ketten.

## Prüfpunkte

1. **§1.1:** die Restliste nach K, K+, Q0 und SK für m = 10 bis 15 und 19, unabhängig nachgezählt.
2. **§1.2, der H-Quadrikpreis:** (G), HP₃ ≥ 3k_H aus Lemma F, (G1)–(G3), also ρ_H ≤ 1 bei k = 1, g = 0, d + e ≤ 2, und bei ρ_H = 1 die exakte Präsentation R·P₁. Folgen in §1.3: Fallen bei C₁₂ die alten Fälle Nr. 6 und 7 und (11,20) wirklich weg, und bei 14.8 und 15.10 die Fälle k_H = 12, 13?
3. **§2.1, der partielle Quadriklift:** B₀ binär, dim B₀ = h*, die augmentierte Zeile, direkte Punktkerne bei HP₂ ≠ S.
4. **§2.3, das Festigkeitslemma:** feste W_P bei ℓ_P = 0 und d_Ω = d. Ist `IsConstMat` eine Instanz davon? Abgleich mit `opus-lean-e11-festigkeit.md` (#1986), das die Festigkeit anders herleitet.
5. **§3.1, der neue A₁₀-Weg:** die Bildraumreduktion bei c = 1, das Matroid-Lemma (minimale Relationen monochrom) und der Farbtest an allen 324 Vollranglisten. Unabhängig nachbauen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-f2-architektur.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte, keine ausgeführten Beweise.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-f2-architektur`.
