Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Astras Summenkern und Register bei m = 15

Auftragsnummer: `opus-gegenlesung-astra-fuenfzehn`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.

## Gegenstand

Zwei Berichte von Astra (Codex), beide noch ohne Gegenlesung:

1. `erkundung/moonshots/astra-summenkern-vierzehn.md` (#2267) mit Programmen. Ergebnis: Bei κ₀ = m − 3 mit Inaktivrelation entfällt die zusätzliche Richtung im Summenkern, u = 2 fällt bei allen κ₀. Offen bleibt κ₀ = m − 3 ohne Inaktivrelation.
2. `erkundung/moonshots/astra-gegenbeispiel-fuenfzehn.md` (#2271) mit Programmen. Ergebnis:
   - Karte von 15.3 bei θ ≥ 2 (§1).
   - Im Zweig π′ = θ = 2 keine höheren Punktrelationen; bei κ₀ = 12 keine Inaktivrelation (§§2–5).
   - Restliste von 132 Zeilen bei m = 15 (§§6–7). Für m = 12, 13, 14 bleiben 0, 6 und 27 Zeilen.
   - Die neun Fenster der oberen Seite (§§9–10).

Der Rahmen steht in `astra-lean-kuerzung.md` mit deiner Gegenlesung `opus-gegenlesung-astra-lean-kuerzung.md` (#2260). Den Stand bei m = 15 fasst `erkundung/lage-fuenfundsiebzig.md` zusammen. Lauf-Dateien des Begleitchats liegen neben den Berichten.

## Ziel

Trägt jeder hergeleitete Schritt, und zählen die Programme das, was die Prosa sagt? Prüfe vor allem:
- in (1) §§2–4 die Dimensionsrechnung im Summenkern und den Paartest;
- in (2) §§2–5 den Punktpreis ohne Schranke für den Auswertungskern;
- den dualen Test in §6, der die Restliste erzeugt;
- die Fensterrechnung in §9.1 (n ≤ t − 2 und 3n − 1 ≤ k).

Sag auch, was davon die Lean-Form der 70 verkürzt und was nur m = 15 betrifft.

## Form

Bericht `erkundung/moonshots/opus-gegenlesung-astra-fuenfzehn.md`, gegebenenfalls mit eigenen Programmen in einem gleichnamigen Ordner (`run.sh`, `SHA256SUMS`). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

- **Teil 1, Urteil zuerst und vollständig:** je Abschnitt „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“, mit Begründung.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben. Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
