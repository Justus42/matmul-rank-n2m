Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Kürzeste tragfähige Beweisarchitektur für m = 10–12 über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Über F₂ sind R(⟨3,2,10⟩) = 50 und R(⟨3,2,11⟩) = 55 in Prosa gezeigt, bedingt auf übernommene Eingänge. Bei m = 12 ist nur C₁₂ offen. Die Kette ist über viele Berichte verteilt, alle in `erkundung/a10-a12/`:
- Opus' binärer Schritt (`opus-binaerer-schritt-m10-12.md`);
- Astras Abstieg für die A-Profile (`codex-astra-a11-a12-f2.md`), der auch A₁₀ abdeckt;
- E₁₁ in drei Stufen (`chatgpt-e11-f2-fano-gram-filtern.md`, `codex-astra-e11-c12-f2.md`, `chatgpt-e11-f2-letzter-datensatz.md`);
- der Stand zu C₁₂ (`chatgpt-c12-f2-e11-hebel.md`).

Gegenlesungen liegen dort ebenfalls, ebenso deine eigenen Berichte zu Dreiwurzeln und Nichtinzidenz.

Opus schätzt die Lean-Formalisierung des Bündels m = 9–11 auf etwa 30 Sitzungen (`erkundung/lean-machbarkeit/opus-schaetzung-m9-11.md`). Der teuerste Teil ist Astras E₁₁-Stufe (5,5–10 Sitzungen). Helium vermutet zweimal, dass sich die Endaufzählungen durch kurze Fano-Argumente ersetzen lassen (`antigravity-gegenlesung-farben.md` und `antigravity-gegenlesung-a11-a12.md`, jeweils Teil 2).

## Frage

Gibt es einen kürzeren, einheitlicheren Beweis für R_F₂(⟨3,2,m⟩) = 5m bei m = 10, 11, und wenn möglich 12, der sich deutlich billiger formalisieren lässt?

Den Weg wählst du selbst. Mögliche Richtungen:
- ein gemeinsames Argument für alle Profile mit n = 4 (E₁₁ und C₁₂), etwa Dots Hebel aus dem E₁₁-Schluss direkt aus den Profildaten, ohne Astras Zwischenstufe;
- ein kurzes Fano-Argument statt der Endaufzählungen;
- weniger übernommene Eingänge.

Ein vollständiger Ausschluss von C₁₂ wäre ein willkommener Nebengewinn, ist aber nicht das Ziel.

## Lieferung

- Ein Bericht `erkundung/a10-a12/fable-beweisarchitektur.md`. Er enthält:
  - die vorgeschlagene Kette als Liste von Lemmata, jedes mit Aussage, Beweisskizze oder Beweis, Eingängen und einer groben Lean-Größe;
  - einen Vergleich mit Opus' Kostentafel;
  - eine klare Kennzeichnung, was neu und was übernommen ist (hergeleitet, nachgerechnet oder übernommen).
- Rechnungen gehören als Skript ins Repo.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `fable-beweisarchitektur`.
