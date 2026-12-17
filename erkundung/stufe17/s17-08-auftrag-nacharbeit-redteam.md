# Auftrag S17-08 (Stufe 17): Nacharbeit nach dem Red-Team

Auftraggeber: Begleitchat (Koordination in Stufe 17). Modell: Claude Code, Opus 5.5. Starten, sobald diese Datei auf `main` liegt.

## Lesen

1. `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 17, besonders „Red-Team-Runden“; Abschnitt 4, „Rollen in Stufe 17“; Abschnitt 5).
2. Die drei Red-Team-Lesungen, alle zum Lesestand `9c44fd5` (Zweig `redteam17-lesestand`):
   - `erkundung/stufe17/redteam/antigravity/redteam-neon.md`;
   - `erkundung/stufe17/redteam/claude/redteam-fable.md`;
   - `erkundung/stufe17/redteam/openrouter/redteam-astra.md`.
3. Die gelesenen Dateien:
   - auf `stufe17`: `lean/MatMulRank/ChallengePlusOne.lean`, `lean/MatMulRank/SolutionPlusOne.lean`, `lean/palomarPlusOne/formalization.yaml`, `lean/palomarPlusOne/OVERVIEW.md`;
   - auf `main`: `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`, Teil I.
4. Als Quellen für Tatsachen: `lean/prosa/s17_01_portierung.md`, `lean/prosa/s17_06_schlusslauf.md`, `lit/WACHE.md` (Eintrag 17.12.), die Lean-Dateien, auf die `OVERVIEW.md` verweist.

## Schritte

1. **Antworten** in `erkundung/stufe17/redteam/antworten.md`.
   - Je Fund eine Zeile in einer Tabelle: Leser, Fund-Nummer, Stelle, Schwere, Antwort. Die Antwort ist entweder „korrigiert“ (mit dem neuen Wortlaut oder einem Verweis darauf) oder „trägt“ (mit Begründung aus einer Quelle).
   - Gleiche Funde verschiedener Leser fasst du zusammen und nennst alle Leser.
   - Ob ein Fund stimmt, entscheidest du an den Quellen, nicht nach der Zahl der Leser.
   - Was die Lean-Aussagen selbst betrifft, prüfst du am Lean-Text.
2. **Korrekturen am Eintragstext**, Teil I in `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`: eigener Pull Request an `main`. Teil II bekommt eine Notiz „Fassung 3“ mit der Liste der Änderungen.
3. **Korrekturen an `formalization.yaml` und `OVERVIEW.md`**: eigener Pull Request an `stufe17`. Dabei:
   - `TO FILL` bei den Red-Team-Runden durch die drei Lesungen ersetzen (Leser, Weg, Lesestand, Dateien);
   - den Satz zum Stand für die Einreichung so fassen, dass er nach diesem Pull Request stimmt;
   - Text und YAML in allen Tatsachen gleich halten, besonders bei der Probe über ZMod, der Gegenprobe des Comparators, dem Titel, der Neuheitsabgrenzung und den Grenzen der Literaturwache.
   - **Herkunft:** Alle Beiträge aus ChatGPT stammen aus dem persönlichen Assistenten von Justus. Nenne sie einheitlich „OpenAI ChatGPT (dot assistant; exact model version not verified)“, mit den Rollen, die die Quellen belegen.
   - Stapletons Autorname ist „M. Drake Stapleton“.
   - Keine `.lean`-Datei ändern.
4. **Läufe:** Nach dem Merge an `stufe17` müssen Lean build, Comparator und Second run auf dem neuen Kopf grün sein. Ergänze die Laufnummern in einem kurzen Nachtrag zu `lean/prosa/s17_06_schlusslauf.md`, mit einem dritten kleinen Pull Request an `stufe17`, der nur diese Datei ändert.

## Grenzen

- Den Inhalt der fünf Sätze änderst du nicht, auch keine `.lean`-Datei. Ein Fund, der eine Änderung an einer Aussage verlangt, kommt als „offen, Entscheidung Justus“ in `antworten.md`.
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Statuswörter nur nach Regel 6. Nichts einreichen (Regel 9).
- Rückfragen an den Begleitchat, über Justus.
