# Auftrag S17-05 (Stufe 17): Literaturwache und Abhängigkeitsliste

Auftraggeber: Begleitchat, Koordination in Stufe 17. Grundlage: Protokoll Abschnitt 3, Stufe 17 („Literaturwache“, „Abbruchregel 3“, „Schlusslauf“), und Abschnitt 7.

## Lesen

- `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 3 „Stufe 17“, 4, 5 und 7), `STATUS.md`, aus `LOG.md` die Einträge der Stufe 17.
- `lit/WACHE.md` und `lit/`, soweit nötig.
- **Vorarbeit ohne Status, nur als Liste nachzusehender Stellen:**
  - `erkundung/stufe17-vorbereitung/begleitchat-lesenotiz-literatur.md` mit Nachtrag;
  - `erkundung/literatur/gemini-deep-research-plus-eins-2026-12-17.pdf`;
  - `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`;
  - `erkundung/format-npm/chatgpt-literaturwache-445.md`;
  - `erkundung/opus-grenzverschiebung.md` §5.
- Auf `stufe17`: `lean/MatMulRank/ChallengePlusOne.lean`, `lean/prosa/s17_01_portierung.md`.

## Schritte

1. **Literaturwache nach Abschnitt 7.** Alle Punkte von Abschnitt 7, dazu die Zusatzfrage der Stufe zur Neuheitsabgrenzung: Wo sind bekannte Schranken in Teilbereichen gleich stark oder stärker als die Sätze 1, 2 und 4, und über welchen Körpern? Sieh jede Quelle direkt nach. „Nicht gefunden“ in der Vorarbeit ist kein Beleg; Deep Research hat Peng–Wu und Sun übersehen. Mindestens nachzusehen:
   - Yang (arXiv:2609.14393, neueste Fassung);
   - Stapleton (Zenodo 24732045): Volltext, genaue Ansprüche zu (n+p)m + n − 2 und 6m + 1;
   - Bläser 1999 (FOCS, Comput. Complexity 8) und 2003; Landsberg 2014; die Substitutionsfolgerungen, nur als Rechnung gekennzeichnet;
   - Peng und Wu, `github.com/zxcipo753/all-field-matmul-lower-bounds` (Manuskript vom 9.12.2026, Theorem 1.1), mit Commit-ID;
   - Wu und Peng (Zenodo 24836644), Tomar (arXiv:2610.11823, hexagon:2611.00372);
   - Sun, `github.com/Lotus-in-Igne/rank334-f2`, mit Commit-ID;
   - Ivanov, `github.com/AIV5/mmrank21`;
   - Wang (arXiv:2603.07280);
   - Palomar: alle Einträge zum Tensorrang von Matrixmultiplikation seit dem letzten Eintrag in `lit/WACHE.md`;
   - bekannte Zerlegungen von ⟨4,2,5⟩ mit höchstens 32 Produkten in Charakteristik 2.
   
   Das Ergebnis kommt mit Datum in `lit/WACHE.md`. Es enthält eine Tabelle je Satz: Quelle, Aussage, Körper, Bereich, Verhältnis zu unserem Satz. **Greift Abbruchregel 3, hältst du an und meldest es, ohne weiteren Schritt.**
2. **Abhängigkeitsliste** `lean/prosa/s17_abhaengigkeiten.md` mit dem Erzeuger `.github/scripts/s17_dependencies.lean.txt` aus S17-01, nach dem Muster von `lean/prosa/s16_abhaengigkeiten.md`.
3. **Pull Requests:**
   - `lit/WACHE.md` an `main`;
   - die Abhängigkeitsliste an `stufe17`.
   
   Titel je „S17-05 …“. Melde dem Begleitchat über Justus, wenn sie offen sind.

## Grenzen

- Nichts unter `erkundung/` und nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md` ändern. Keine Lean-Datei ändern.
- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Statuswörter nur nach Regel 6. Den Status setzt Justus.
