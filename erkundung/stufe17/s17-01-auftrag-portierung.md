# Auftrag S17-01 (Stufe 17): Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration

Auftraggeber: Begleitchat, Koordination in Stufe 17 (Protokoll Abschnitt 4, „Rollen in Stufe 17“). Das ist die erste von höchstens zwölf Claude-Code-Sitzungen der Stufe.

## Lesen

1. `CLAUDE.md`, dann `PROTOKOLL.md` (Version 0.21). Maßgeblich sind:
   - Abschnitt 3, „Stufe 17“;
   - Abschnitt 4, „Rollen in Stufe 17“;
   - Abschnitt 5.
   
   Dazu `STATUS.md` und aus `LOG.md` den Eintrag zum Start der Stufe 17.
2. `erkundung/palomar-formalien.md` (Anforderungen von Palomar).
3. Das zu portierende Paket:
   - `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` mit Bauliste `erkundung/stufe17-vorbereitung/lean/paket-plus-eins-module.txt`;
   - Aussagen-Datei `PlusOneFamilyStatements.lean`, Lösungsdatei `PlusOneFamilySolution.lean`, `comparatorPlusOneFamily.json`;
   - Bericht `erkundung/stufe17-vorbereitung/bericht-aufraeumrunde.md`.
4. Vorbild ist Stufe 16:
   - `lean/MatMulRank/ChallengePappus.lean`, `lean/MatMulRank/SolutionPappus.lean`, `lean/comparatorPappus.json`, `lean/palomarPappus/`;
   - die Skripte `.github/scripts/s16_*`, `.github/scripts/lean_report.py`;
   - die vier Workflows `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml`, `comparator.yml`;
   - der Bericht `lean/prosa/s16_01_portierung.md`.

Die Dateien unter `erkundung/` sind ungeprüft und gelten nicht als gegeben.

## Zweig

Eigener Zweig aus `stufe17`. Der Sammelzweig ist aus `main` bei `485181f` angelegt. Pull Request an `stufe17`, Titel beginnt mit „S17-01“. Kein Force-Push.

## Schritte

1. **Workflows.** Nimm `stufe17` in die Push-Zweige der vier Workflows auf, wie in Stufe 16. Laufen die Workflows bei einem Pull Request an `stufe17` nicht, ziehe diesen Schritt als eigenen kleinen Pull Request vor und melde es dem Begleitchat.
2. **Importabschluss per Programm.** Die Wurzeln sind die Dateien, die die Lösungsdatei importiert. Das Programm folgt den `import YangBounds.*`-Zeilen transitiv. Es listet jede nötige Datei unter `erkundung/`, die nicht schon unter `lean/YangBounds/` liegt. Zum Bericht gehören das Programm selbst und eine Tabelle mit Pfad, SHA-256 und Zeilenzahl.
   - Zum Abgleich, nur als Hinweis: Nach dem Begleitchat enthält das Paket 64 Lean-Dateien einschließlich Aussagen- und Lösungsdatei. Keiner ihrer Dateinamen liegt schon unter `lean/YangBounds/`. Dein Programm entscheidet.
3. **Zeichengleiche Portierung** dieser Dateien nach `lean/YangBounds/`.
   - Nichts wird gekürzt, umbenannt oder überarbeitet.
   - Gibt es dort schon eine Datei gleichen Namens mit anderem Inhalt, halte an und melde es.
   - Alle übrigen Dateien unter `lean/` bleiben unverändert.
   - Ein Workflow-Schritt vergleicht jede portierte Datei mit ihrer Quelle.
   - Verlangt der Bau eine Änderung, ist das eine Abweichung nach dem Protokoll.
4. **Neue Dateien**, nur diese:
   - `lean/MatMulRank/ChallengePlusOne.lean`. Der Block der gemeinsamen Definitionen kommt zeichengleich aus der bestehenden Challenge. Die fünf Sätze aus Protokoll Abschnitt 3, Stufe 17, „Ziel“, stehen darin mit `sorry`, mit Namen und Wortlaut wie in `PlusOneFamilyStatements.lean`. Nur Lean-Kern und Mathlib, höchstens 300 Zeilen, Körperbedingungen als Hypothesen. Weichen Kopf oder Importe von `PlusOneFamilyStatements.lean` ab, weil der Kopfvergleich in `lean-project.yml` es verlangt, nenne jede Abweichung.
   - `lean/MatMulRank/SolutionPlusOne.lean`
   - `lean/comparatorPlusOne.json`
   - `lean/palomarPlusOne/formalization.yaml`, als Entwurf nach dem Vorbild von `lean/palomarPappus/formalization.yaml`. Die Beschreibung (`project.description`) bleibt ein Platzhalter. Den Text liefert der Begleitchat aus `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md` nach dem Schlusslauf.
   
   `lean/palomarPlusOne/OVERVIEW.md` ist **nicht** Teil dieses Auftrags. Diese Datei entsteht nach dem Schlusslauf.
5. **Palomar-Regeln.**
   - Jede `.lean`-Datei im Repo hat einen `module`-Kopf und höchstens 10 000 Zeilen.
   - Erlaubt sind nur die Axiome `propext`, `Classical.choice` und `Quot.sound`.
   - Kein `native_decide`, keine eigenen Axiome.
6. **Prüfungen im Workflow**, nach dem Vorbild von Stufe 16:
   - Bau ohne `sorry` außerhalb der Challenge;
   - Axiom-Bericht für die fünf Sätze;
   - Comparator-Schleife mit allen fünf Namen und Gegenprobe;
   - Import-Sperre: `SolutionPlusOne` wird nie zusammen mit einer anderen Lösungsdatei importiert;
   - Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`, für Satz 5 mit der Hypothese (2 : K) ≠ 0 nur über `ZMod 3` und `ZMod 5`;
   - Erzeugerdatei für die Abhängigkeitsliste (`.github/scripts/s17_dependencies.lean.txt`). Die Liste `lean/prosa/s17_abhaengigkeiten.md` selbst entsteht erst im Schlusslauf.

## Bericht

`lean/prosa/s17_01_portierung.md` mit:
- dem Programm zum Importabschluss und der SHA-256-Tabelle;
- der Liste aller neuen und geänderten Dateien;
- jeder Abweichung;
- den Nummern der Actions-Läufe und Jobs mit Ergebnis;
- dem Axiom-Bericht der fünf Sätze;
- der Probe über die kleinen Körper.

Statuswörter nur nach Regel 6, „bewiesen“ oder „gelöst“ gar nicht. Den Status setzt Justus.

## Grenzen

- Nichts unter `erkundung/` ändern, nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md`.
- Keine Fremdmodell-Anfragen, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Rückfragen an den Begleitchat, über Justus.
- Wird der Bau in Actions nicht grün, liefere den Zwischenstand mit Fehlerbild und stoppe.
