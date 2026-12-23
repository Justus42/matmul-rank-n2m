Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): Lean-Machbarkeit eines gemeinsamen F₂-Eintrags

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

Justus will die F₂-Ergebnisse zu ⟨3,2,m⟩ möglichst in **einem** Palomar-Eintrag einreichen, und zwar in Lean. Der Stand ist in `erkundung/lage-n2m.md` §3 (mit dem Nachtrag vom 23.12.) und in `erkundung/stand.yml` (Rangkatalog `r-3210` bis `r-3213`, Ergebnisse `f2-…`):

| Teil | Stand |
|---|---|
| m = 10, R = 50 | Lean in der Erkundung (#1859) |
| m = 11, R = 55 | Lean unter ¬E₁₁; E₁₁ (11,21) in Lean teilweise (`paket-e11-*`); Auftrag `opus-lean-e11-festigkeit` läuft |
| m = 12, R = 60 | Prosa mit Programmen, gegengelesen, ohne E₁₁ (`erkundung/a10-a12/opus-gegenlesung-m12-ohne-e11.md`) |
| m = 13, R = 65 | Prosa mit Programmen, alle Teile gegengelesen |
| Steigung 44/9 | gegengelesen (#1977); Auftrag `opus-lean-kopplungspreis` läuft |

Vorgänger: `erkundung/lean-machbarkeit/opus-machbarkeit-f2-kette.md` (m = 10, vom 20.12.) und `opus-machbarkeit-a9-plus-zwei.md` (Maßstab für Zeilen je Sitzung).

## Fragen

1. Was kostet R_F₂(⟨3,2,12⟩) ≥ 60 in Lean? Und was R_F₂(⟨3,2,13⟩) ≥ 65? Jeweils Bausteine, Zeilen und Sitzungen. Was ist schon in Lean vorhanden (Hauptbaum und `erkundung/**/lean`)?
2. Wie lassen sich die vielen Suchprogramme der C₁₂-Kette und bei m = 13 in Lean abbilden: `decide`, Zertifikate mit Prüfer in Lean, oder ein Umbau des Beweises? Welche Programme sind die teuersten?
3. Welcher Zuschnitt ist realistisch? Etwa: 44/9, 50 und 55 jetzt, 60 und 65 später als Version 2; oder alles zusammen; oder ein anderer Schnitt. Mit grober Zeitachse in Sitzungen.

**Abbruchregel:** höchstens sechs Rechenblöcke, je höchstens 30 Minuten. Keine Formalisierung, nur Lesen, Zählen und Schätzen.

## Lieferung

- Ein Bericht `erkundung/lean-machbarkeit/opus-machbarkeit-f2-eintrag.md` mit Kurzantwort am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder geschätzt kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-machbarkeit-f2-eintrag`.
