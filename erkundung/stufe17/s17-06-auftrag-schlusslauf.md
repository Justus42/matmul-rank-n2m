# Auftrag S17-06 (Stufe 17): Eintragstext in die YAML, Schlusslauf, Übersicht

Auftraggeber: Begleitchat (Koordination in Stufe 17). Modell: Claude Code, Opus 5.5. Starten, sobald diese Datei auf `main` liegt.

## Lesen

1. `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 17; Abschnitt 4, „Rollen in Stufe 17“; Abschnitt 5), `STATUS.md`, von `LOG.md` die Einträge der Stufe 17.
2. Auf `stufe17`: `lean/prosa/s17_01_portierung.md`, `lean/prosa/s17_abhaengigkeiten.md`, die Dateien, die S17-01 neu angelegt hat, dazu `lean/palomarPappus/formalization.yaml` als Vorbild.
3. Auf `main`:
   - `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`;
   - `erkundung/palomar-formalien.md`;
   - `pruefvermerke/s17-aussagenabgleich-pruefer.md` und `pruefvermerke/openrouter/s17-aussagenabgleich-sol.md`;
   - `pruefer/zweitpruefung-s17/`;
   - der Eintrag zur Stufe 17 in `lit/WACHE.md`.

## Schritte

1. **YAML.** Übertrage Teil I des Eintragstexts nach `lean/palomarPlusOne/formalization.yaml`. Betroffen sind:
   - `project.description`;
   - die Quellen mit Lizenz und die verwandten Einträge (darunter `PALOMAR-2026-11-26-000064`);
   - `automation` und die Beiträge (aus I.6);
   - `review.notes`.
   
   Zu den einzelnen Feldern:
   - **Herkunft je Satz** (in I.6 noch offen): Lies sie aus den Berichten der Quellpakete, die Protokoll Abschnitt 3, Stufe 17, „Ausgangslage“ nennt. Nenne je Satz die Modelle, die den Beweis geschrieben haben. Im Bericht steht, wo du das gelesen hast.
   - **`review.notes`:** Nimm nur Tatsachen aus den Berichten von S17-01 bis S17-05: Läufe, Aussagen-Abgleich, zweites Prüfprogramm, Literaturwache. Die Läufe des Schlusslaufs trägt Schritt 5 nach.
   - **Kopfkommentar „DRAFT“:** Entferne ihn, soweit er erledigte Punkte nennt. Offen bleiben nur die Red-Team-Runden, als `TO FILL`.
   - **Keine inhaltliche Änderung** gegenüber dem Eintragstext. Hältst du eine Aussage des Texts für falsch, übernimm sie nicht und begründe das im Bericht.
2. **Pull Request** an `stufe17`, Titel „S17-06 …“. Melde dem Begleitchat über Justus, wenn er offen ist. Justus mergt.
3. **Schlusslauf** auf dem Kopf von `stufe17` nach dem Merge. Alle Läufe laufen auf einem einzigen Commit:
   - Bau, Axiom-Bericht, Zweitlauf mit `leanchecker` (`--fresh` auf `SolutionPlusOne`);
   - Comparator mit Lean-Kern und NanoDa, alle fünf Namen, mit Gegenprobe;
   - Vergleich der 62 portierten Dateien mit ihren Quellen;
   - Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`;
   - Import-Sperre der Aussagen-Datei;
   - Palomar-Regeln über das ganze Repo: `module`-Kopf, höchstens 10 000 Zeilen je `.lean`-Datei.
   
   Fehlt einer dieser Läufe auf diesem Commit, stoße ihn von Hand an (`workflow_dispatch`), wo der Workflow das erlaubt. Sonst melde es.
4. **Übersicht** `lean/palomarPlusOne/OVERVIEW.md` (englisch), nach Protokoll Abschnitt 3, Stufe 17, „Neue Dateien“. Je Satz eine Zeile mit:
   - der exakten Aussage;
   - dem Gültigkeitsbereich mit Körperbedingung;
   - dem Link auf den Satz in `lean/` am Commit des Schlusslaufs;
   - dem entscheidenden Lemma.
   
   Bei den Sätzen 1 und 2 sagt die Übersicht, was beide Beweise gemeinsam nutzen und wo jeder einen eigenen Schritt braucht. Sie behauptet nichts, was nicht in Lean steht.
5. **Bericht** `lean/prosa/s17_06_schlusslauf.md`. Er enthält:
   - die volle Commit-ID des Schlusslaufs;
   - je Lauf Nummer, Job und Ergebnis;
   - den Axiom-Bericht der fünf Sätze;
   - die Laufzeit von NanoDa;
   - jede Abweichung.
   
   Trage die Läufe des Schlusslaufs in `review.notes` der YAML nach.
   
   Bericht, Übersicht und diese Ergänzung der YAML kommen in einen zweiten kleinen Pull Request an `stufe17`. Er ändert nur diese drei Dateien. Unter `lean/` ändert sich keine `.lean`-Datei. Der Kopf nach diesem zweiten Pull Request ist der Stand für die Einreichung.

## Grenzen

- Nichts unter `erkundung/` ändern, nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md`. Keine `.lean`-Datei ändern.
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Statuswörter nur nach Regel 6. Den Status setzt Justus.
- Nichts einreichen (Regel 9). Rückfragen gehen an den Begleitchat, über Justus.
