# Auftrag S18-08 (Stufe 18): Nacharbeit nach dem Red-Team

Auftraggeber: Begleitchat (Koordination in Stufe 18). Modell: Claude Code, Opus 5.5, Effort medium. Das ist die sechste und letzte Claude-Code-Sitzung der Stufe. Starten, sobald diese Datei auf `main` liegt.

## Lesen

1. `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 18, besonders „Red-Team-Runde“ und „Schlusslauf“; Abschnitt 4, „Rollen in Stufe 18“; Abschnitt 5).
2. Der Auftrag der Red-Team-Runde `erkundung/stufe18/s18-07-auftrag-redteam.md` (mit Nachtrag zu Helium) und die drei Lesungen, alle zum Lesestand `3cd27a04` (Zweig `redteam18-lesestand`):
   - **H:** Gemini 4 Helium, `erkundung/stufe18/redteam/gemini/redteam-helium.md` (kompakt, über die Bridge);
   - **F:** Claude Fable, `erkundung/stufe18/redteam/claude/redteam-fable.md`;
   - **S:** GPT 6.2 Sol, `erkundung/stufe18/redteam/openrouter/redteam-sol.md`.
3. Die gelesenen Dateien:
   - auf `stufe18`: `lean/MatMulRank/ChallengeRankNine.lean`, `lean/MatMulRank/SolutionRankNine.lean`, `lean/palomarRankNine/formalization.yaml`, `lean/palomarRankNine/OVERVIEW.md`;
   - auf `main`: `erkundung/stufe18/eintragstext-a9-fassung2.md`, Teil I (der Lesezweig enthält ihn als `eintragstext-oeffentlich.md`, ohne die Zeile „Red-team readings“).
4. Als Quellen für Tatsachen: `lean/prosa/s18_01_portierung.md`, `lean/prosa/s18_06_schlusslauf.md`, `lean/prosa/s18_abhaengigkeiten.md` (alle auf `stufe18`), `lit/WACHE.md` (Eintrag 20.12.2026), `erkundung/stufe18/s18-02-literaturwache.md`, `pruefer/zweitpruefung-s18/bericht.md`, `pruefvermerke/s18-aussagenabgleich-pruefer.md`, `pruefvermerke/openrouter/s18-aussagenabgleich-sol.md`, die Lean-Dateien, auf die `OVERVIEW.md` verweist, und für I.6 die Quellen, die Abschnitt 4 des Schlusslauf-Berichts nennt.

## Schritte

1. **Antworten** in `erkundung/stufe18/redteam/antworten.md`, nach dem Vorbild `erkundung/stufe17/redteam/antworten.md`.
   - Je Fund eine Zeile: Leser, Fund-Nummer, Stelle, Schwere, Antwort. Die Antwort ist „korrigiert“ (mit neuem Wortlaut oder Verweis) oder „trägt“ (mit Begründung aus einer Quelle).
   - Gleiche Funde verschiedener Leser fasst du zusammen und nennst alle Leser. Sol hat keine Fund-Nummern; zähle seine Tabellenzeilen als S1, S2, … in der Reihenfolge der Datei.
   - Ob ein Fund stimmt, entscheidest du an den Quellen, nicht nach der Zahl der Leser. Was die Lean-Aussage betrifft, prüfst du am Lean-Text.
   - Wo Fable eine Erinnerung an die Literatur nennt (F3-01, F3-06), übernimmst du sie nur, wenn eine Quelle im Repo sie trägt; sonst „nicht übernommen, ohne Beleg im Repo“.
2. **Eintragstext Fassung 3:** Lege `erkundung/stufe18/eintragstext-a9-fassung3.md` an (Fassung 2 bleibt unverändert), mit den Korrekturen in Teil I und einer Notiz „Fassung 3“ in Teil II mit der Liste der Änderungen. Eigener Pull Request an `main`, zusammen mit `antworten.md`.
3. **Korrekturen an `formalization.yaml` und `OVERVIEW.md`:** eigener Pull Request an `stufe18`. Dabei:
   - `TO FILL` bei der Red-Team-Runde durch die drei Lesungen ersetzen: Leser, Weg, Lesestand, gelesene Dateien, ein Satz zum Ergebnis. Die Leser waren Gemini 4 Helium (über die Bridge, kompakt), Claude Fable (Claude Code) und GPT 6.2 Sol (über die Bridge, Batch); nicht GPT Astra. Sag, dass sie die importierten Beweise nicht gelesen haben. In Teil I.5 des Eintragstexts dasselbe in einer Zeile „Red-team readings“.
   - Den Satz zum Stand für die Einreichung so fassen, dass er nach diesem Pull Request stimmt.
   - Text und YAML in allen Tatsachen gleich halten.
   - **Herkunft:** Alle Beiträge aus ChatGPT stammen aus dem persönlichen Assistenten von Justus. Nenne sie einheitlich „OpenAI ChatGPT (dot assistant; exact model version not verified)“, mit den Rollen, die die Quellen belegen. Die übrigen Modellnamen nur so, wie die Quellen sie belegen.
   - Keine `.lean`-Datei ändern.
4. **Läufe:** Nach dem Merge an `stufe18` müssen Lean build, Comparator, Second run und der Zweitlauf für B-016 auf dem neuen Kopf grün sein. Ergänze die Laufnummern in einem kurzen Nachtrag zu `lean/prosa/s18_06_schlusslauf.md`, mit einem dritten kleinen Pull Request an `stufe18`, der nur diese Datei ändert. Den neuen Kopf trägst du danach in I.5 der Fassung 3 nach, mit einem kleinen Pull Request an `main`, der nur diese Datei ändert.

## Grenzen

- Den Inhalt der Aussage änderst du nicht, auch keine `.lean`-Datei. Ein Fund, der eine Änderung an der Aussage verlangt, kommt als „offen, Entscheidung Justus“ in `antworten.md`. Dasselbe gilt für Funde, die eine Entscheidung über Umfang oder Einreichung verlangen (zum Beispiel das Feld `authors`).
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Statuswörter nur nach Regel 6. Nichts einreichen (Regel 9).
- Nach dem Nennen eines Pull Requests nichts mehr auf dessen Zweig pushen; Nachträge auf einem neuen Zweig.
- Titel gleich Commit-Betreff, beginnend mit „S18-08“, sonst ohne Ziffern, Zahlwörter und Urteil. Commits mit `git commit -F`.
- Rückfragen an den Begleitchat, über Justus.
