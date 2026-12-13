# Auftrag S16-01 (Stufe 16): Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration

Auftraggeber: Begleitchat (Koordination in Stufe 16, Protokoll Abschnitt 4, „Rollen in Stufe 16“). Erste von höchstens zehn Claude-Code-Sitzungen der Stufe.

## Lesen

1. `CLAUDE.md`, dann `PROTOKOLL.md` (Version 0.20; maßgeblich Abschnitt 3, „Stufe 16“, Abschnitt 4, „Rollen in Stufe 16“, und Abschnitt 5). `STATUS.md` und von `LOG.md` den Eintrag zum Start der Stufe 16.
2. `erkundung/palomar-formalien.md` (Anforderungen von Palomar).
3. `erkundung/codex-durchsicht-einreichungsplan.md`, nur die organisatorischen Punkte (siehe unten, Punkt 7).
4. Als Vorbild aus Stufe 15: `lean/MatMulRank/ChallengeBundle6313.lean`, die zugehörige Lösungsdatei, `lean/comparatorBundle6313.json`, `lean/palomarBundle6313/`, `.github/scripts/s15_probe.lean.txt`, `.github/scripts/s15_dependencies.lean.txt`, `.github/scripts/lean_report.py` und die vier Workflows `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml`, `comparator.yml`.

Die Dateien unter `erkundung/` sind ungeprüft und gelten nicht als gegeben.

## Zweig

Eigener Zweig aus `stufe16` (angelegt aus `main` bei `9375494`). Pull Request an `stufe16`. Titel beginnt mit „S16-01“. Kein Force-Push.

## Schritte

1. **Workflows.** `stufe16` in die Push-Zweige der vier Workflows aufnehmen, wie Pull Request 727 in Stufe 15. Laufen die Workflows bei einem Pull Request an `stufe16` nicht, diesen Schritt als eigenen kleinen Pull Request vorziehen und dem Begleitchat melden.
2. **Importabschluss per Programm.** Wurzeln sind die Dateien, die die Lösungsdatei importiert. Das Programm folgt den `import YangBounds.*`-Zeilen transitiv und listet jede nötige Datei unter `erkundung/`, die nicht schon unter `lean/YangBounds/` liegt. Zum Bericht gehören das Programm selbst und eine Tabelle mit Pfad, SHA-256 und Zeilenzahl.
   - Die Obergrenze 486 kommt aus `tensorRank_3_2_99_le` in `erkundung/steigung-150-31/lean/paket-kernsatz/KernsatzEnd.lean`. Die untere Schranke von `lower_all` ist 165/34 aus `paket-165-34/Slope165.lean`.
   - Keine F108-Datei darf im Abschluss liegen (`PappusData99*`, `PappusCheck99*`, `PappusLift99`, `PappusLift99Three`, `PappusSplit`, `PappusSigned`, `PappusPolyMod`). Liegt doch eine darin, ist das eine Abweichung: anhalten und melden.
   - Zum Abgleich: Der Begleitchat kam mit den Wurzeln `KernsatzEnd`, `Slope165`, `PappusHeadline`, `PappusAsymptotic`, `PappusRank13`, `PappusRank14`, `PappusFloor16`, `PappusFloor` auf 44 Dateien, ohne F108. Das ist nur ein Hinweis. Dein Programm entscheidet.
3. **Zeichengleiche Portierung** dieser Dateien nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet. Gibt es dort schon eine Datei gleichen Namens mit anderem Inhalt, anhalten und melden. Alle übrigen Dateien unter `lean/` bleiben unverändert. Dazu kommt ein Workflow-Schritt, der jede portierte Datei mit ihrer Quelle vergleicht. Verlangt der Bau eine Änderung, ist das eine Abweichung nach dem Protokoll.
4. **Neue Dateien**, nur diese:
   - `lean/MatMulRank/ChallengePappus.lean`: Der Block der gemeinsamen Definitionen kommt zeichengleich aus der bestehenden Challenge. Die neun Sätze aus Protokoll Abschnitt 3, Stufe 16, „Ziel“, stehen darin mit `sorry`, mit Namen und Wortlaut wie dort. Nur Lean-Kern und Mathlib. Höchstens 300 Zeilen und 32 KiB, Körperbedingungen als Hypothesen, nicht als Instanzen. Grenzwerte schreibst du als `∃ L` mit `Tendsto`, ohne eigene Steigungsdefinition. `ranks_13_to_15` ist eine Konjunktion unter H. `upper_floor25` verwendet `(2 * m) / 25`.
   - `lean/MatMulRank/SolutionPappus.lean`
   - `lean/comparatorPappus.json`
   - `lean/palomarPappus/formalization.yaml`
5. **Palomar-Regeln.** Jede `.lean`-Datei im Repo hat einen `module`-Kopf und höchstens 10.000 Zeilen. Erlaubt sind nur die Axiome `propext`, `Classical.choice` und `Quot.sound`, kein `native_decide` und keine eigenen Axiome.
6. **Prüfungen im Workflow**, nach dem Vorbild von Stufe 15:
   - Bau ohne `sorry` außerhalb der Challenge;
   - Axiom-Bericht für die neun Sätze;
   - Comparator-Schleife mit allen neun Namen und Gegenprobe;
   - Import-Sperre: `SolutionPappus` wird nie zusammen mit einer anderen Lösungsdatei importiert;
   - Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`.
7. **Organisatorische Punkte aus der Durchsicht** (`erkundung/codex-durchsicht-einreichungsplan.md`), soweit sie diese Dateien betreffen:
   - Import-Kopf der Challenge gegen den Kopfvergleich in `lean-project.yml`;
   - Import für `Tendsto`;
   - in der Probe zusätzlich GF(4) oder `RatFunc (ZMod 2)`;
   - die fehlende `four.json` für hk4;
   - Anpassung von `lean_report.py`;
   - Erzeugerdatei für die Abhängigkeitsliste (`.github/scripts/s16_dependencies.lean.txt`). Die Liste `lean/prosa/s16_abhaengigkeiten.md` selbst entsteht erst im Schlusslauf.

   Was du davon nicht umsetzt, nennst du im Bericht mit Grund.

## Bericht

`lean/prosa/s16_01_portierung.md`. Er enthält:

- das Programm zum Importabschluss und die SHA-256-Tabelle;
- die Liste aller neuen und geänderten Dateien;
- jede Abweichung;
- die Nummern der Actions-Läufe und Jobs mit Ergebnis;
- den Axiom-Bericht der neun Sätze;
- die Probe über die kleinen Körper.

Statuswörter verwendest du nur nach Regel 6, „bewiesen“ oder „gelöst“ gar nicht. Den Status setzt Justus.

## Grenzen

- Nichts unter `erkundung/` und nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md` ändern.
- Keine Fremdmodell-Anfragen, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Rückfragen an den Begleitchat, über Justus.
- Wird der Bau in Actions nicht grün, lieferst du den Zwischenstand mit Fehlerbild und stoppst.
