# Auftrag S18-06 (Stufe 18): Eintragstext in die YAML, Literaturwache, Schlusslauf, Übersicht

Auftraggeber: Begleitchat (Koordination in Stufe 18). Modell: Claude Code, Opus 5.5. Starten, sobald diese Datei auf `main` liegt.

## Lesen

1. `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 18; Abschnitt 4, „Rollen in Stufe 18“; Abschnitt 5; Abschnitt 7), `STATUS.md`, von `LOG.md` die Einträge der Stufe 18.
2. Auf `stufe18`: `lean/prosa/s18_01_portierung.md`, die Dateien, die S18-01 neu angelegt hat, dazu `lean/palomarPlusOne/formalization.yaml` und `lean/palomarPlusOne/OVERVIEW.md` als Vorbild.
3. Auf `main`:
   - `erkundung/stufe18/eintragstext-a9.md` (Rohfassung des Begleitchats);
   - `erkundung/stufe18/s18-02-literaturwache.md`;
   - `erkundung/palomar-formalien.md`;
   - `pruefvermerke/s18-aussagenabgleich-pruefer.md`, `pruefvermerke/openrouter/s18-aussagenabgleich-sol.md`, `pruefvermerke/README.md` (Zeilen B-034 bis B-045);
   - `pruefer/zweitpruefung-s18/bericht.md`;
   - für die Stellen [OFFEN] in I.3 und I.6: `erkundung/steigung-150-31/lean/paket-11/bericht-11.md`, die Berichte `erkundung/steigung-150-31/lean/paket-a9-a/bericht-a9-a.md` bis `paket-a9-o/bericht-a9-o.md`, `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md` und die Quellen, die diese Berichte für die Mathematik nennen. Für die untere Schranke bei 2 ≠ 0 den Kopf und die Kommentare von `erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean` und die Quellen, die dort oder in den Berichten der Pakete 5 und 7 genannt sind.

## Schritte

1. **Literaturwache.** Übertrage `erkundung/stufe18/s18-02-literaturwache.md` als neuen Eintrag der Stufe 18 nach `lit/WACHE.md`, im Format der früheren Einträge, ohne inhaltliche Änderung. Die Quelldatei bleibt unverändert.
2. **Eintragstext.** Fülle die Stellen [OFFEN] in Teil I der Rohfassung aus den genannten Quellen. Nenne in I.6 je Teil des Beweises die Modelle, die ihn geschrieben haben, und im Bericht, wo du das gelesen hast. Sonst keine inhaltliche Änderung; hältst du eine Aussage für falsch, übernimm sie nicht und begründe das im Bericht. Lege den gefüllten Text als `erkundung/stufe18/eintragstext-a9-fassung2.md` ab (die Rohfassung bleibt).
3. **YAML.** Übertrage Teil I nach `lean/palomarRankNine/formalization.yaml`: `project.name`, `project.description`, Quellen mit Lizenz und verwandte Einträge, `automation`, die Beiträge (aus I.6) und `review.notes` (nur Tatsachen aus den Berichten S18-01 bis S18-05 und dem Schlusslauf). Entferne die Kennzeichnung „DRAFT“, soweit sie erledigte Punkte nennt; offen bleibt nur die Red-Team-Runde, als `TO FILL`.
4. **Pull Request** an `stufe18` mit `lean/palomarRankNine/formalization.yaml`, dazu ein Pull Request an `main` mit `lit/WACHE.md` und `erkundung/stufe18/eintragstext-a9-fassung2.md`. Titel beginnen mit „S18-06“. Justus mergt.
5. **Schlusslauf** auf dem Kopf von `stufe18` nach dem Merge. Alle Läufe auf einem einzigen Commit:
   - Bau, Axiom-Bericht, Zweitlauf mit `leanchecker` (`--fresh` auf `SolutionRankNine`);
   - Comparator mit Lean-Kern und NanoDa, mit Gegenprobe;
   - Vergleich der 31 portierten Dateien mit ihren Quellen;
   - Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`;
   - Import-Sperre der Aussagen-Datei;
   - Palomar-Regeln über das ganze Repo.
   
   Fehlt einer dieser Läufe auf diesem Commit, stoße ihn von Hand an (`workflow_dispatch`), wo der Workflow das erlaubt. Sonst melde es.
6. **Abhängigkeitsliste** `lean/prosa/s18_abhaengigkeiten.md` aus dem Artefakt `s18-dependencies` des Zweitlaufs, im Format von `lean/prosa/s17_abhaengigkeiten.md`.
7. **Übersicht** `lean/palomarRankNine/OVERVIEW.md` (englisch), nach Protokoll Abschnitt 3, Stufe 18, „Neue Dateien“: die exakte Aussage, der Gültigkeitsbereich, der Link auf den Satz in `lean/` am Commit des Schlusslaufs und die entscheidenden Lemmata (Obergrenze, untere Schranke bei 2 ≠ 0, Charakteristik 2, Zusammenführung). Sie behauptet nichts, was nicht in Lean steht.
8. **Bericht** `lean/prosa/s18_06_schlusslauf.md` mit der vollen Commit-ID, je Lauf Nummer, Job und Ergebnis, dem Axiom-Bericht, der Laufzeit von NanoDa und jeder Abweichung. Trage die Läufe in `review.notes` und in I.5 des Eintragstexts nach.
   
   Bericht, Übersicht, Abhängigkeitsliste und die Ergänzung der YAML kommen in einen zweiten kleinen Pull Request an `stufe18`. Unter `lean/` ändert sich keine `.lean`-Datei. Der Kopf nach diesem Pull Request ist der Stand für die Einreichung.

## Grenzen

- Unter `erkundung/` nur die neue Datei `erkundung/stufe18/eintragstext-a9-fassung2.md`. Nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md`. Keine `.lean`-Datei ändern.
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Statuswörter nur nach Regel 6. Den Status setzt Justus.
- Nichts einreichen (Regel 9). Rückfragen gehen an den Begleitchat, über Justus.
