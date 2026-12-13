# Auftrag S16-05 (Stufe 16): Eintragstext in die YAML, Abhängigkeitsliste, Schlusslauf

Auftraggeber: Begleitchat (Koordination in Stufe 16). Starten erst, wenn Pull Request 1072 (S16-01) nach `stufe16` gemergt ist.

## Lesen

1. `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 16, besonders „Schlusslauf“, dazu Abschnitt 4, „Rollen in Stufe 16“, und Abschnitt 5), `STATUS.md`, von `LOG.md` die Einträge der Stufe 16.
2. `lean/prosa/s16_01_portierung.md` und alle Dateien, die S16-01 neu angelegt oder geändert hat.
3. `erkundung/stufe16/eintragstext-pappus.md`, `erkundung/palomar-formalien.md`, `pruefvermerke/s16-aussagenabgleich-pruefer.md`, `pruefvermerke/openrouter/s16-aussagenabgleich-sol.md`, `pruefer/zweitpruefung-s16/bericht.md`.

## Schritte

1. **YAML.** Übertrage Abschnitt I des Eintragstexts in `lean/palomarPappus/formalization.yaml` (`project.description`, `sources[0].note` und `contributors`, `automation`, `review.notes`), nach Abschnitt II des Eintragstexts.
   - Entferne den Kopfkommentar „DRAFT“, soweit er erledigte Punkte nennt. Offen bleiben nur die Red-Team-Runden und die Literaturwache, beide als `TO FILL`.
   - Prüfe die beiden Sätze, die in Abschnitt II des Eintragstexts genannt sind, gegen die Lösungsdatei.
   - Inhaltlich ändert sich nichts gegenüber dem Eintragstext. Wo du eine Aussage des Texts für falsch hältst, übernimm sie nicht und begründe das im Bericht.
2. **Abhängigkeitsliste** `lean/prosa/s16_abhaengigkeiten.md` mit dem Erzeuger `.github/scripts/s16_dependencies.lean.txt` aus S16-01, nach Protokoll Abschnitt 3, Stufe 16, „Schlusslauf“.
3. **Pull Request** an `stufe16` mit Titel „S16-05 …“. Melde dem Begleitchat über Justus, wenn er offen ist. Justus mergt.
4. **Schlusslauf** auf dem Kopf von `stufe16` nach dem Merge, ein einziger Commit für alles:
   - Bau, Axiom-Bericht, Zweitlauf mit `lean4checker`;
   - Comparator mit Lean-Kern und NanoDa, alle neun Namen, Gegenprobe;
   - Vergleich der 42 portierten Dateien mit ihren Quellen;
   - Probe über `ZMod 2`, `ZMod 3`, `ZMod 5` und GF(4);
   - Import-Sperre;
   - Palomar-Regeln über das ganze Repo: `module`-Kopf, höchstens 10.000 Zeilen.

   Fehlt einer dieser Läufe auf diesem Commit, stoße ihn von Hand an (`workflow_dispatch`), wo der Workflow das erlaubt. Sonst melde es.
5. **Bericht** `lean/prosa/s16_05_schlusslauf.md`. Er enthält:
   - die volle Commit-ID;
   - je Lauf Nummer, Job und Ergebnis;
   - den Axiom-Bericht der neun Sätze;
   - die Laufzeit von NanoDa;
   - jede Abweichung.

   Den Bericht legst du mit einem zweiten kleinen Pull Request an `stufe16` ab. Er darf nur diese Datei enthalten, damit der Commit des Schlusslaufs der Stand für die Einreichung bleibt.

## Grenzen

- Nichts unter `erkundung/` und nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md` ändern. Keine Lean-Datei ändern.
- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Statuswörter nur nach Regel 6. Den Status setzt Justus.
- Rückfragen an den Begleitchat, über Justus.
