Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag S18-14 an Claude Code (Opus 5.5, Effort medium): Sol als eigener Eintrag in automation.methods

Repo: github.com/Justus42/matmul-rank-n2m. Lies zuerst `CLAUDE.md`. Arbeite auf einem eigenen Zweig von `stufe18` und öffne den Pull Request an `stufe18`. Der Titel beginnt mit der Auftragsnummer und enthält sonst keine Ziffern, Zahlwörter oder Urteile.

## Anlass

Die zweite Probedurchsicht hat einen Widerspruch gefunden (`erkundung/stufe18/s18-probedurchsicht-zweite.md`, Punkt 2). In `lean/palomarRankNine/formalization.yaml` führt der Codex-Eintrag unter `automation.methods` in `models` nur `openai/gpt-6.2-astra`. Sein `tool_setup` schreibt die Lean-Beweise für die obere Schranke und für die untere Schranke bei 2 ≠ 0 aber einem Modell „Sol“ zu, dessen Version das Logbuch nicht nennt.

## Änderung (nur diese)

1. **Teile den Codex-Eintrag in zwei Einträge:**
   - Astra (`models: ["openai/gpt-6.2-astra"]`) für den Lean-Plan zum Ausschluss bei Charakteristik 2, mit dem Teil des bisherigen `tool_setup`, der Astra betrifft.
   - Ein neuer Eintrag mit `framework: "Codex"` und `models: ["Sol (OpenAI, version unknown)"]`, oder der Schreibweise, die der Stil der Datei nahelegt. Er übernimmt den Teil des `tool_setup`, der Sol betrifft. Dort steht ausdrücklich: Das Logbuch nennt das Modell Sol ohne Version; es ist nicht gleichzusetzen mit dem GPT 6.2 Sol (openai/gpt-6.2-sol), das an anderer Stelle der Datei als Prüfer genannt ist.
2. **Übernimm den Wortlaut des bisherigen `tool_setup` sinngemäß und ohne neue Behauptungen.** Prüfe die Angaben zu Sol vorher an `LOG.md` und `archiv/` (Suche nach „Sol“) und nenne die Fundstelle im Bericht.
3. **Ergänze den Kopfkommentar** um eine Zeile „revised by task S18-14 (separate entry for Sol)“ im Stil der vorhandenen.
4. **Prüfe die Erwähnungen von Sol und Astra anderswo:** in `project.description` (Abschnitt AI PROVENANCE), in `sources[0].contributors` und in `OVERVIEW.md`. Widersprechen sie den neuen Einträgen? Ändere sie nur, wenn sie sonst widersprächen, und liste das Ergebnis im Bericht.

## Nicht ändern

- keine `relationship`-Werte;
- keine `.lean`-Datei, keine Comparator-Konfiguration, keine Workflows;
- nichts unter `verfahren/`, keinen Eintragstext;
- keine weiteren Hinweise der Probedurchsichten umsetzen.

## Prüfen vor dem Pull Request

- YAML ist gültig.
- `project.description` hat höchstens 10 000 Zeichen (Zahl im Bericht).
- `git diff stufe18 --stat` zeigt nur `formalization.yaml`, gegebenenfalls `OVERVIEW.md` und den Bericht.

## Lieferung

Bericht `erkundung/stufe18/s18-14-bericht.md`:
- Vorher/Nachher der geänderten Einträge;
- Fundstellen zu Sol;
- die Prüfungen von oben.

Keine Statuswörter außer „vermutet“. Keine Fremdmodelle, keine Einreichung.
