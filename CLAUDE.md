# Hinweise für jede Claude-Sitzung in diesem Repo

1. Lies zuerst `PROTOKOLL.md`, dann `STATUS.md` und `LOG.md`. Das Protokoll gilt vor allem anderen. Status und Logbuch abgeschlossener Stufen liegen unter `archiv/`. Lies sie nur, wenn dein Auftrag es verlangt oder du etwas aus der Vorgeschichte brauchst.
   - **Ausnahme Prüfer:** Du liest nur Abschnitt 5 von `PROTOKOLL.md` und die Dateien der Positivliste in deinem Auftrag. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` sind für dich gesperrt.
   - **Ausnahme unabhängiger Sucher (früher Blind-Sucher):** Du liest nur diese Datei und die Problemstellung in deinem Auftrag.
2. Du hast genau einen Auftrag und lieferst genau eine Datei, außer du bist der Orchestrator. Ein Portierungsauftrag der Stufe 5 oder ein Lean-Auftrag der Stufen 6, 8, 11 und 12 darf die Dateien ändern, die sein Auftrag nennt. Dasselbe gilt für die Aufträge 3 und 4 der Stufe 9. Seine Zieldatei ist sein Bericht oder die Lean-Datei, die der Auftrag nennt.
3. **Committe deine Zieldatei ohne Rückfrage**, pushe auf deinen eigenen Zweig und öffne einen Pull Request. Der Titel beginnt mit der Auftragsnummer. Ändere nur Dateien deines Auftrags. Kein Force-Push. Commit-Betreffe und Titel nennen Auftragsnummer und Gegenstand, aber keine Zählerstände, Fristen, Budgets, Statuswörter oder Urteile. In Spur P der Stufe 5 geht der Pull Request an den Sammelzweig `portierung`. In Stufe 6 geht jeder Pull Request, der Dateien unter `lean/` oder Workflows ändert, an den Sammelzweig `stufe6`, in Stufe 8 an den Sammelzweig `stufe8`, in Stufe 11 an den Sammelzweig `stufe11`, in Stufe 12 an den Sammelzweig `stufe12` (dort auch Dateien unter `verfahren/`). In den Stufen 9 und 10 gehen alle Pull Requests an `main`.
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

Deine Grenzen stehen in Abschnitt 11.4: kein Budget verlängern, keine Abbruchregel aussetzen, `PROTOKOLL.md` und `CLAUDE.md` nicht ändern, nicht selbst beweisen oder prüfen, nichts veröffentlichen, nicht über Stufe 12 hinaus weiterarbeiten. Stufe 12 ist der Lean-Beweis von R(⟨3,2,8⟩) = 40 (Protokoll Abschnitt 3). Sie hat ein Tor nach Runde 2 (die allgemeinen Bausteine (D1) bis (D4), (E0), (E1) und der Ausschluss der beiden Nebenfälle ohne `sorry`, dazu Bauplan, Gegenprobe mit dem Rechner, Wegprüfung des Hauptfalls durch einen Prüfer und GPT 6.2 Astra, Aussagen-Abgleich und das Verfahren mit 40 Produkten), läuft auf dem Sammelzweig `stufe12`, lässt `main` unter `lean/` unverändert und beginnt mit der Startnachricht von Justus. Die Prosa unter `erkundung/astra-erweiterung-4/` (Antwort von GPT 6.2 Sol und Nachrechnung) ist ungeprüft und gilt nicht als gegeben, ebenso die Prosa unter `erkundung/astra-erweiterung/`, `erkundung/astra-erweiterung-3/` und `erkundung/gemini-frage/`. Einen Merge von `stufe12` nach `main` gibt nur Justus frei.

Gib jedem Prüfer und unabhängigen Sucher eine Positivliste mit genauen Dateipfaden mit, ohne Fristen, Zählerstände oder erwünschtes Ergebnis. Status und Prüfurteile stehen in `pruefvermerke/`, nicht in `behauptungen/`.

Schreibe in jeden Runden-Eintrag den Verbrauch: Zahl der Subagenten, Dauer, Zahl der Fremdmodell-Anfragen. Auch deine Commit-Betreffe und die deiner Schreibhand nennen keine Zählerstände, Fristen, Budgets, Statuswörter oder Urteile.

Verweigert die Plattform das Mergen, sammle die Pull Requests der Runde und bitte Justus einmal pro Runde um den Merge.
