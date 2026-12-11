Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (oder Claude Code): Schnittgraph und Hypothese (U) an Blockkernen

Außerhalb der Stufen. Lies zuerst `CLAUDE.md`; seine Regeln gelten für dich wie für jede Claude-Sitzung. Regel 1 gilt in der Form der Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste. Die Regeln 3 und 4 gelten hier nicht, die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/steigung-fuenf/claude/fable-n3-zutat.md`: §1 (Bezeichnungen), §2 (Lemma (F), (Z3)), §3 (Schnittgraph, Hypothese (U), Satz T) und §5 (Messauftrag M1–M6).
- `erkundung/steigung-fuenf/pruefung-fable-n3-zutat.md`: Was schon gerechnet ist.
- `erkundung/steigung-fuenf/begleitchat-ae-schnittgraph.py` und `begleitchat-hk-schnittgraph.py`: vorhandene Rechnungen, als Vorbild.
- Datenquellen:
  - `verfahren/`;
  - `erkundung/steigung-fuenf/claudecode-reale-verfahren.py` (Lader für HK3, HK4, das AlphaEvolve-Verfahren und die Zeugen);
  - `erkundung/steigung-fuenf/claudecode-paartest-sechserkerne.md` mit `.py` (F₂-Sechserkerne);
  - `erkundung/steigung-fuenf/claudecode-kern-24-f4.md` mit den zugehörigen Skripten (Blockkern m = 24, ℓ = 25).

## Ziel

Ein Programm, das für jedes Objekt unten zuerst die Gleichungen prüft, die es erfüllen soll, und dann ausgibt:

1. **M2 aus Fable §5:**
   - alle Schnittpunkte der Ω-Zeilenräume;
   - je Punkt |Ω_y|, dim X^y, den Rang der linken Faktoren und die Einstufung „geteilt“, „Dreifachpunkt“ oder „windschiefe Kreuzung“;
   - die Kontrolle von (F) an allen Schnittpunkten und an 100 Zufallspunkten, ebenso transponiert.
2. **M3:**
   - den Schnittgraphen mit seinen Komponenten;
   - je Komponente ℓ_c, Kantenzahl, dim R_c, dim W_c, dim Σ T_c und ob n·dim R_c = dim Σ T_c gilt;
   - global dim W₀ gegen dim X.
3. **(U) vollständig:** für jedes u und jede Teilmenge der übrigen Ω-Terme, soweit in 30 Minuten machbar, sonst für alle Teilmengen bis Größe 4 und die volle Menge. Bei Verletzungen das kleinste Beispiel und die Einstufung:
   - **Fächer:** viele Terme mit gemeinsamem linken Punkt x;
   - **Relation:** eine lineare Relation unter den W_t, die nicht aus geteilten Konikelementen kommt;
   - sonst „anders“, mit Beschreibung.
4. **M6 aus Fable §5:** das kleinste N.

## Objekte, in dieser Reihenfolge

1. HK3–HK8 über F₃ und F₁₀₁. Erwartung: Kreise, (U) überall erfüllt.
2. Die F₂-Sechserkerne (ℓ = m = 6), soweit als Daten vorhanden, über F₂ oder einem Erweiterungskörper. Fable vermutet, dass sie (U) über die Relation Σ A_uB_u = 0 verletzen.
3. Der Blockkern m = 24, ℓ = 25, soweit seine Ω-Daten im Repo explizit vorliegen. Er erfüllt nur die Blockgleichungen, nicht die volle Brent-Identität. Hier ist die Hauptfrage: Wie verletzt er (U)? Liegen die Daten nicht vor, vermerke das.
4. Zur Kontrolle das ⟨4,2,5⟩-Verfahren über F₃. Erwartet ist dasselbe wie im Begleitchat über F₁₀₁.

## Ablage

- Programm: `erkundung/steigung-fuenf/codex-schnittgraph.py` (Python 3, Code englisch).
- Bericht: `erkundung/steigung-fuenf/codex-schnittgraph.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
  - Eine Tabelle je Objekt.
  - Die unveränderte Rohausgabe.
  - Absätze mit der Marke „gerechnet (Programm)“ oder „offen“. Keine Folgerungen über allgemeine Verfahren.

## Grenzen und Abgabe

- Jeder Rechenblock dauert höchstens 30 Minuten. Keine Beweise.
- Fehlt ein Objekt als Datei, lass es weg und vermerke es.
- Öffne einen Pull Request an `main` nur mit den beiden Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Schnittgraph und Hypothese U an Blockkernen“. Lesenotiz und LOG schreibt der Begleitchat.
