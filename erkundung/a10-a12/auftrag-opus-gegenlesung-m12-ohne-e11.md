Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Hängt R₂(⟨3,2,12⟩) = 60 an E₁₁?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

Nach `erkundung/lage-n2m.md` §3 hängt R₂(12) = 60 über A₁₂ (Lemma S mit k ≤ 11) an R₂(11) = 55 und damit an E₁₁ (11,21). C₁₂ nutzt zudem den E₁₁-Hebel als Rahmeneingang. Opus vermutet in `erkundung/char2-allgemein/opus-gegenlesung-typ-3000-4001.md`, Teil 2 Punkt 1, das Gegenteil:
- Jeder 59er mit g = d = 0 (A₁₂) ist nach der Rahmenbrücke straff. Er fällt nach FB Satz 1′ mit AS §§3–6, ohne Lemma S.
- C₁₂ braucht nach Opus #1942 weder die 55 noch die 60 noch die Nichtexistenz von E₁₁ (Nachtrag 22.12. in der Lage).

Ungeprüft sind dabei die Rahmenbrücke bei m = 12 und die C₁₂-Kette in dieser Hinsicht.

Dateien: FB = `erkundung/a10-a12/fable-beweisarchitektur.md`, AS = `erkundung/a10-a12/codex-astra-a11-a12-f2.md`, Rahmenbrücke = `erkundung/char2-allgemein/opus-lean-rahmenbruecke.md`, FA = `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` (H5), C₁₂-Kette und ihre Gegenlesungen nach Lage §3 (Zeile 12, Spalte F₂) und `erkundung/a10-a12/begleitchat-lesenotiz.md`.

## Ziel

Eine Gegenlesung mit einer Frage: Gilt R₂(12) = 60 ohne E₁₁ und ohne R₂(11) = 55? Dazu:
1. Den vollständigen Abhängigkeitsbaum von R₂(12) = 60 aufstellen: Profilliste bei 12 (sind A₁₂ und C₁₂ alle Profile?), A₁₂, C₁₂ samt Rahmeneingängen, Suchprogramme.
2. Für jeden Knoten prüfen, ob er die 55, E₁₁ oder Lemma S mit k = 11 benutzt. Wo ja: Gibt es einen Ersatz, wie ihn Opus für S1 bei m = 14 gefunden hat?
3. Die Rahmenbrücke bei m = 12 nachvollziehen (g = d = 0 ⇒ straff).

Programme, die ein Knoten benutzt, laufen lassen und gegen ihre Ausgaben vergleichen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten. Stößt du auf einen Knoten, der die 55 wirklich braucht und keinen Ersatz hat, benenne ihn genau und brich dort ab.

## Lieferung

Ein Bericht `erkundung/a10-a12/opus-gegenlesung-m12-ohne-e11.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Knoten trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte, keine ausgeführten Beweise.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-m12-ohne-e11`.
