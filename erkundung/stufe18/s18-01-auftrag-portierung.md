# Auftrag S18-01 (Stufe 18): Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration

Auftraggeber: Begleitchat, Koordination in Stufe 18 (Protokoll Abschnitt 4, „Rollen in Stufe 18“). Das ist die erste von höchstens sechs Claude-Code-Sitzungen der Stufe.

## Lesen

1. `CLAUDE.md`, dann `PROTOKOLL.md` (Version 0.22). Maßgeblich sind:
   - Abschnitt 3, „Stufe 18“;
   - Abschnitt 4, „Rollen in Stufe 18“;
   - Abschnitt 5.

   Dazu `STATUS.md` und aus `LOG.md` den Eintrag zum Start der Stufe 18.
2. `erkundung/palomar-formalien.md` (Anforderungen von Palomar).
3. Das zu portierende Paket:
   - Wurzel `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean`, Bericht `erkundung/steigung-150-31/lean/paket-a9-o/bericht-a9-o.md`;
   - Bauliste `erkundung/steigung-150-31/lean/paket-a9-module.txt`;
   - Vorarbeit ohne Status: `erkundung/lean-machbarkeit/opus-machbarkeit-a9-plus-zwei.md` §A.
4. Vorbild ist Stufe 17:
   - `lean/MatMulRank/ChallengePlusOne.lean`, `lean/MatMulRank/SolutionPlusOne.lean`, `lean/comparatorPlusOne.json`, `lean/palomarPlusOne/`;
   - die Skripte unter `.github/scripts/` zu Stufe 16 und 17, `.github/scripts/lean_report.py`;
   - die Workflows `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml`, `comparator.yml`;
   - der Bericht `lean/prosa/s17_01_portierung.md`.

Die Dateien unter `erkundung/` sind ungeprüft und gelten nicht als gegeben.

## Zweig

Eigener Zweig aus `stufe18`. Der Sammelzweig ist aus `main` bei `38f765f` angelegt. Pull Request an `stufe18`, Titel beginnt mit „S18-01“, ohne Zahlwörter im übrigen Titel. Kein Force-Push.

## Schritte

1. **Workflows.** Nimm `stufe18` in die Push-Zweige der Workflows auf, wie in Stufe 17. Laufen die Workflows bei einem Pull Request an `stufe18` nicht, ziehe diesen Schritt als eigenen kleinen Pull Request vor und melde es dem Begleitchat.
2. **Importabschluss per Programm.** Wurzel ist `RankNineAllO.lean`. Das Programm folgt den `import YangBounds.*`-Zeilen transitiv und listet jede nötige Datei unter `erkundung/`, die nicht schon unter `lean/YangBounds/` liegt. Zum Bericht gehören das Programm und eine Tabelle mit Pfad, SHA-256 und Zeilenzahl.
   - Nur als Hinweis: Nach Opus' Machbarkeit sind es 31 Dateien mit 13 469 Zeilen. Dein Programm entscheidet.
3. **Zeichengleiche Portierung** dieser Dateien nach `lean/YangBounds/`.
   - Nichts wird gekürzt, umbenannt oder überarbeitet.
   - Gibt es dort schon eine Datei gleichen Namens mit anderem Inhalt, halte an und melde es.
   - Alle übrigen Dateien unter `lean/` bleiben unverändert.
   - Ein Workflow-Schritt vergleicht jede portierte Datei mit ihrer Quelle.
   - Verlangt der Bau eine Änderung, ist das eine Abweichung nach dem Protokoll.
4. **Neue Dateien**, nur diese:
   - `lean/MatMulRank/ChallengeRankNine.lean`: Block der gemeinsamen Definitionen zeichengleich aus der bestehenden Challenge; der Satz `tensorRank K 3 2 9 = 45` für jeden Körper `K` mit `sorry`, unter einem eigenen Namen (nicht `rank_three_two_nine_eq_all`, den `RankNineAllO.lean` schon deklariert; Vorschlag `rank_three_two_nine_eq_45_all`). Nur Lean-Kern und Mathlib.
   - `lean/MatMulRank/SolutionRankNine.lean`;
   - `lean/comparatorRankNine.json`;
   - `lean/palomarRankNine/formalization.yaml`, als Entwurf nach dem Vorbild von `lean/palomarPlusOne/formalization.yaml`. Die Beschreibung bleibt ein Platzhalter; den Text liefert der Begleitchat nach dem Schlusslauf.

   `lean/palomarRankNine/OVERVIEW.md` ist **nicht** Teil dieses Auftrags.
5. **Verfahren nach 5.2.** Stelle fest, ob für die Zerlegung hinter `lean/YangBounds/Upper3x2x9.lean` (über `Upper3x2x6.lean`) schon zwei Prüfprogramme nach 5.2 gelaufen sind, und nenne die Belege mit Pfad. Schreibe selbst kein Prüfprogramm. Fehlt eines, melde es im Bericht.
6. **Palomar-Regeln.**
   - Jede `.lean`-Datei im Repo hat einen `module`-Kopf und höchstens 10 000 Zeilen.
   - Erlaubt sind nur die Axiome `propext`, `Classical.choice` und `Quot.sound`.
   - Kein `native_decide`, keine eigenen Axiome.
7. **Prüfungen im Workflow**, nach dem Vorbild von Stufe 17:
   - Bau ohne `sorry` außerhalb der Challenge;
   - Axiom-Bericht für den Satz;
   - Comparator-Schleife mit dem Satznamen und Gegenprobe;
   - Import-Sperre: `SolutionRankNine` wird nie zusammen mit einer anderen Lösungsdatei importiert;
   - Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`;
   - Erzeugerdatei für die Abhängigkeitsliste (`.github/scripts/s18_dependencies.lean.txt`). Die Liste `lean/prosa/s18_abhaengigkeiten.md` selbst entsteht erst im Schlusslauf.

## Bericht

`lean/prosa/s18_01_portierung.md` mit:
- dem Programm zum Importabschluss und der SHA-256-Tabelle;
- der Liste aller neuen und geänderten Dateien;
- jeder Abweichung;
- dem Befund zu Schritt 5;
- den Nummern der Actions-Läufe und Jobs mit Ergebnis;
- dem Axiom-Bericht des Satzes;
- der Probe über die kleinen Körper.

Statuswörter nur nach Regel 6, „bewiesen“ oder „gelöst“ gar nicht. Den Status setzt Justus.

## Grenzen

- Nichts unter `erkundung/` ändern, nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md`.
- Keine Fremdmodell-Anfragen, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Rückfragen an den Begleitchat, über Justus.
- Wird der Bau in Actions nicht grün, liefere den Zwischenstand mit Fehlerbild und stoppe.
