# Auftrag S16-06 (Stufe 16): Literaturwache, Nachtrag in der YAML, Schlusslauf

Auftraggeber: Begleitchat (Koordination in Stufe 16). Grundlage: Protokoll Abschnitt 3, Stufe 16 (Literaturwache, Abbruchregel 3, Schlusslauf), und Abschnitt 7. Entscheidung von Justus vom 13.12.2026, 17:11: ein einziger Schlusslauf, auf dem Einreichungs-Commit.

## Lesen

- `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 3, Stufe 16, 4, 5 und 7), `STATUS.md`, von `LOG.md` die Einträge der Stufe 16.
- `lit/WACHE.md`, `lit/` soweit nötig.
- Auf `main`: `erkundung/stufe16/eintragstext-pappus.md` (Fassung 3, Abschnitt I), `erkundung/stufe16/redteam/antworten.md`, `erkundung/stufe16/chatgpt-gegenlesung-eintragstext.md` (Abschnitt 2, Prioritätssuche), `erkundung/literatur/` und `erkundung/radar/` als Vorarbeit.
- Auf `stufe16`: `lean/palomarPappus/formalization.yaml`, `lean/prosa/s16_01_portierung.md`.

## Schritte

1. **Literaturwache nach Abschnitt 7.** Alle fünf Punkte von Abschnitt 7, dazu die Zusatzfrage der Stufe: Ist ein bilineares Verfahren für ⟨3,2,m⟩ oder eine Permutation mit weniger als 5m Produkten für ein m ≥ 3 bekannt, und über welchen Körpern? Die Prioritätssuche von ChatGPT ist Vorarbeit. Sieh mindestens nach:
   - neue Fassungen und neue Arbeiten seit ihrem Stand;
   - Sedoglavics Tabelle;
   - Perminovs `ranks.md` mit Commit-ID.

   Prüfe auch, ob eine fremde Untergrenze über jedem Körper eine Steigung von mindestens 165/34 hat. Das Ergebnis kommt mit Datum in `lit/WACHE.md`. **Greift Abbruchregel 3, hältst du an und meldest es, ohne weiteren Schritt.**
2. **YAML.** Übertrage Abschnitt I von Fassung 3 in `lean/palomarPappus/formalization.yaml`, wie in S16-05. Fülle die Platzhalter:
   - **Literaturwache:** Datum, Umfang, Ergebnis.
   - **Red-Team:** Drei KI-Modelle (Gemini 4 Neon, Claude Fable `claude-fable-5-2`, GPT `openai/gpt-6.3-astra`) lasen Challenge, Solution, Metadaten und Eintragstext ohne Projektgeschichte. Keiner fand einen Fehler in den neun Aussagen. Ihre Funde zum Text sind beantwortet in `erkundung/stufe16/redteam/antworten.md`, mit den drei Berichten im selben Ordner.
   - **Schlusslauf:** Belasse den Satz zu den Läufen auf `1a47909`. Ergänze: „The same four workflows are re-run on the submission commit; that run is recorded in `lean/prosa/s16_06_schlusslauf.md`, added after the submission commit.“ Entferne den Verweis auf `lean/prosa/s16_05_schlusslauf.md`.

   Setze außerdem die Punkte um, die `antworten.md` an S16-06 verweist:
   - Fa1.13: Dateiname und Fassung der Vorlage im Kopfkommentar;
   - Fa3.13: ein Bezeichner je Modell, einheitlich, Neon ergänzt;
   - F37: Originalität in `sources[0].note`;
   - Fa1.12: Importabschluss der Solution liegt in den 196 Modulen;
   - die Liste offener Punkte im Kopfkommentar bereinigen.

   Nichts in der YAML darf mehr sagen als Fassung 3.
3. **Pull Request** an `stufe16` (YAML) und an `main` (`lit/WACHE.md`), je mit Titel „S16-06 …“. Melde dem Begleitchat über Justus, wenn sie offen sind. Der Begleitchat öffnet danach einen Pull Request von `main` nach `stufe16`, Justus mergt alle.
4. **Schlusslauf** auf dem dann aktuellen Kopf von `stufe16`:
   - die vier Workflows `lean-project`, `zweitlauf`, `zweitlauf-b016` und `comparator` per `workflow_dispatch` anstoßen;
   - zusätzlich `git diff` von `1a47909` zu diesem Kopf über alle `.lean`-Dateien, die Lake-Dateien, `lean/comparatorPappus.json` und `.github/` (soll leer sein).
5. **Bericht** `lean/prosa/s16_06_schlusslauf.md`, als eigener kleiner Pull Request an `stufe16` nach dem Lauf. Er enthält:
   - die volle Commit-ID des Schlusslaufs;
   - je Lauf Nummer, Job und Ergebnis;
   - den Axiom-Bericht der neun Sätze;
   - Comparator mit NanoDa und Laufzeit;
   - Probe, Vergleich mit den Quellen, Palomar-Regeln, Import-Sperre;
   - das Ergebnis des `git diff`;
   - jede Abweichung.

   Dieser Commit ist der Kandidat für die Einreichung. Der spätere Bericht ändert ihn nicht.

## Grenzen

- Keine Lean-Datei ändern. Nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `LOG.md` oder unter `erkundung/` ändern.
- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten; die Wartezeit auf Actions zählt nicht.
- Statuswörter nur nach Regel 6. Den Status setzt Justus.
- Keine Einreichung bei Palomar (Regel 9).
- Rückfragen an den Begleitchat, über Justus.
