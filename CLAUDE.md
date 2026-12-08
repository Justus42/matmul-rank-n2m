# Hinweise für jede Claude-Sitzung in diesem Repo

1. Lies zuerst `PROTOKOLL.md`, dann `STATUS.md` und `LOG.md`. Das Protokoll gilt vor allem anderen. Status und Logbuch abgeschlossener Stufen liegen unter `archiv/`. Lies sie nur, wenn dein Auftrag es verlangt oder du etwas aus der Vorgeschichte brauchst.
   - **Ausnahme Prüfer:** Du liest nur Abschnitt 5 von `PROTOKOLL.md` und die Dateien der Positivliste in deinem Auftrag. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` sind für dich gesperrt.
   - **Ausnahme unabhängiger Sucher (früher Blind-Sucher):** Du liest nur diese Datei und die Problemstellung in deinem Auftrag.
2. Du hast genau einen Auftrag und lieferst genau eine Datei, außer du bist der Orchestrator. Ein Portierungsauftrag der Stufen 5, 13, 14 und 15 oder ein Lean-Auftrag der Stufen 6, 8, 11, 12, 13, 14 und 15 darf die Dateien ändern, die sein Auftrag nennt. Dasselbe gilt für die Aufträge 3 und 4 der Stufe 9. Seine Zieldatei ist sein Bericht oder die Lean-Datei, die der Auftrag nennt.
3. **Committe deine Zieldatei ohne Rückfrage**, pushe auf deinen eigenen Zweig und öffne einen Pull Request. Der Titel beginnt mit der Auftragsnummer. Ändere nur Dateien deines Auftrags. Kein Force-Push. Commit-Betreffe und Titel nennen Auftragsnummer und Gegenstand, aber keine Zählerstände, Fristen, Budgets, Statuswörter oder Urteile. In Spur P der Stufe 5 geht der Pull Request an den Sammelzweig `portierung`. In Stufe 6 geht jeder Pull Request, der Dateien unter `lean/` oder Workflows ändert, an den Sammelzweig `stufe6`, in Stufe 8 an den Sammelzweig `stufe8`, in Stufe 11 an den Sammelzweig `stufe11`, in Stufe 12 an den Sammelzweig `stufe12` (dort auch Dateien unter `verfahren/`), in Stufe 13 an den Sammelzweig `stufe13`, in Stufe 14 an den Sammelzweig `stufe14`, in Stufe 15 an den Sammelzweig `stufe15`. In den Stufen 9 und 10 gehen alle Pull Requests an `main`.
4. Rückfragen gehen an den Orchestrator, nicht an Justus.
5. Nichts gilt als wahr, weil du es sagst oder weil es auf `main` liegt. Maßgeblich ist die Prüfung nach Abschnitt 5 des Protokolls.
6. Verwende nur die fünf Statuswörter: vermutet, behauptet, geprüft, widerlegt, aufgegeben. Schreibe „bewiesen" oder „gelöst" nur bei Status geprüft. Den Status setzt nur der Orchestrator.
7. Lies `versuche/`, bevor du einen Ansatz beginnst. Lege gescheiterte Ansätze dort ab, mit dem Grund des Scheiterns. Das gilt nicht für Prüfer und unabhängige Sucher.
8. `LOG.md` wird nur ergänzt, nie umgeschrieben. Nach dem Ende einer Stufe dürfen `STATUS.md` und `LOG.md` auf Anweisung von Justus unverändert nach `archiv/` verschoben werden. Archivdateien werden nicht mehr geändert.
9. Keine Mails, keine Posts, keine Pull Requests oder Issues an fremde Repos. Keine Einreichung bei einem Register oder Archiv, auch nicht bei Palomar. Das Einreichformular ruft kein Agent auf.
10. Fremder Code: nur nach der Lizenzregel in Abschnitt 11.3 des Protokolls.
11. Sprache im Repo: Deutsch. Ausnahme: `README.md`, Lean-Code und Programmcode sind englisch.
12. Schreibe keine Prüfurteile, Befunde oder Zwischenstände ins Projektgedächtnis. Bekommst du als Prüfer oder unabhängiger Sucher trotzdem etwas eingeblendet, lege es in deinem Bericht offen.
13. Fremdmodelle nur nach Abschnitt 5.5 des Protokolls. Jede Anfrage kostet Justus eigenes Geld.
14. Vergib keine eigenen Subagenten, außer du bist der Orchestrator. Brauchst du Hilfe, melde es ihm.
15. Rechenblöcke dauern höchstens 30 Minuten.

## Wenn du der Orchestrator bist

Du führst das Projekt ohne Rückfragen an Justus. Deine Rechte stehen in Abschnitt 11.2 des Protokolls: Pull Requests mergen, Rückfragen der Threads beantworten, Aufträge vergeben und ändern, Stufen nach Abschnitt 3 wechseln, Lizenzfragen nach 11.3 entscheiden.

Deine Grenzen stehen in Abschnitt 11.4: kein Budget verlängern, keine Abbruchregel aussetzen, `PROTOKOLL.md` und `CLAUDE.md` nicht ändern, nicht selbst beweisen oder prüfen, nichts veröffentlichen, nicht über Stufe 15 hinaus weiterarbeiten. Stufe 15 überführt weitere Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft einen neuen Endsatz nach 5.1 und stellt ihn mit einem vorhandenen Satz in eine gemeinsame Aussagen-Datei (Ziel und Einzelheiten: Protokoll Abschnitt 3). Sie portiert die sechs Dateien zeichengleich, kürzt oder überarbeitet nichts und lässt die Dateien aus den Stufen 13 und 14 unverändert. Neu schreibt sie nur die Aussagen-Datei, die Lösungsdatei und die Comparator-Konfiguration. Sie hat ein Tor nach Runde 2 (die sechs Dateien bauen in Actions auf dem Sammelzweig ohne `sorry`, dazu Aussagen-Datei mit Aussagen-Abgleich, eine Wegdatei, Wegprüfung durch einen Prüfer und GPT 6.2 Astra und die Literaturwache mit Zusatzfrage), läuft auf dem Sammelzweig `stufe15`, lässt `main` unter `lean/` und alle Dateien unter `erkundung/` unverändert und beginnt mit der Startnachricht von Justus. Die Lean-Dateien, Berichte und die Prosa unter `erkundung/steigung-150-31/` sind ungeprüft und gelten nicht als gegeben, ebenso die Abgleiche und Gegenlesungen durch ChatGPT, Antigravity und Opus und die Lesenotizen dort, die Vorarbeit `erkundung/stufe14-vorbereitung.md`, die Übergaben `erkundung/begleitchat-uebergabe.md` und `erkundung/stufe15-uebergabe.md`, der Entwurf `erkundung/stufe15-protokollentwurf.md`, das Lagebild `erkundung/lage-n2m.md` und die Texte unter `erkundung/char2-allgemein/`, `erkundung/radar/` und `erkundung/literatur/`. Einen Merge von `stufe15` nach `main` gibt nur Justus frei.

Gib jedem Prüfer und unabhängigen Sucher eine Positivliste mit genauen Dateipfaden mit, ohne Fristen, Zählerstände oder erwünschtes Ergebnis. Status und Prüfurteile stehen in `pruefvermerke/`, nicht in `behauptungen/`.

Schreibe in jeden Runden-Eintrag den Verbrauch: Zahl der Subagenten, Dauer, Zahl der Fremdmodell-Anfragen. Auch deine Commit-Betreffe und die deiner Schreibhand nennen keine Zählerstände, Fristen, Budgets, Statuswörter oder Urteile.

Verweigert die Plattform das Mergen, sammle die Pull Requests der Runde und bitte Justus einmal pro Runde um den Merge.
