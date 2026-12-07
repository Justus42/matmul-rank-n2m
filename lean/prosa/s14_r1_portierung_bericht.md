# Bericht S14-R1-A: Portierung der 13 Dateien für Yang + 1 und die Steigung 1647/340 nach `lean/`

Auftrag S14-R1-A, Stufe 14, Runde 1 (Tor-Punkt 1 und die Dateien von Tor-Punkt 2 ohne Aussagen-Abgleich). Grundlage: `PROTOKOLL.md` Version 0.16, Abschnitt 3, Stufe 14, `CLAUDE.md` und `palomar/ANFORDERUNGEN.md`, auf `origin/main` gelesen. Dieser Bericht setzt keinen Status. Keine Fremdmodell-Anfragen, keine eigenen Subagenten, kein Gedächtniseintrag. Eingeblendet war das Projektgedächtnis (Index und Einzeleinträge zum Lean-Bau, zum Workflow und zu Git-Regeln); daraus wurde nichts als gegeben übernommen. Nichts unter `erkundung/` wurde gelesen außer den 13 Quelldateien selbst (für Kopie, Importe und Prüfsummen); kein Paketbericht, keine Prosa, kein Abgleich.

## 1. Ausgangsstand der Quellen

Die 13 Quelldateien auf `stufe14` (Stand `ad49144`) sind bytegleich mit `main` bei `a8c9f1e` (`git show a8c9f1e:<pfad> | sha256sum`), und ihre SHA-256 stimmen mit dem Start-Eintrag im Logbuch überein. Alle Quellen unter `erkundung/steigung-150-31/lean/`:

| Quelle | Ziel unter `lean/` | Zeilen | SHA-256 |
|---|---|---|---|
| `paket-12/YangPlusOneAnyChar.lean` | `YangBounds/YangPlusOneAnyChar.lean` | 104 | `dae808d31f891fba2378f20a3d4fe271876c217cec49811c6eb4ec511ea9e88d` |
| `paket-15/SlopeFifteen.lean` | `YangBounds/SlopeFifteen.lean` | 1520 | `4f0df89fe52e293b6d47954835be58da75881d2e56a2efae34e18ca34b49421b` |
| `paket-16/SlopeSixteen.lean` | `YangBounds/SlopeSixteen.lean` | 3764 | `938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73` |
| `paket-16/SlopeSixteenCharTwo.lean` | `YangBounds/SlopeSixteenCharTwo.lean` | 2254 | `3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c` |
| `paket-16/SlopeSixteenCharTwoClose.lean` | `YangBounds/SlopeSixteenCharTwoClose.lean` | 1231 | `06bfe1d32303a880df0b5e94626367e2c782f35252d44a5b852a2344c3fcf6f7` |
| `paket-16/SlopeSixteenCharTwoWzero.lean` | `YangBounds/SlopeSixteenCharTwoWzero.lean` | 563 | `92fe929ab9bb9ce8415ec3473e091eae0c675e554b5793f2f91d861c7ffedcbb` |
| `paket-16/SlopeSixteenCharTwoYline.lean` | `YangBounds/SlopeSixteenCharTwoYline.lean` | 659 | `fc2c1e3968f67c5b114f94a9078fa67bccc321402728925a52b62a023530c247` |
| `paket-16/SlopeSixteenCharTwoWzeroR1.lean` | `YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 1190 | `79557733f5a8631ec6bf19f6ef5184702ac5a9977784b2e1fe291de1c6fcad19` |
| `paket-18/SlopePairSpace.lean` | `YangBounds/SlopePairSpace.lean` | 732 | `e5c637f5b255fdfac4da793fa62b169a0f0c67ac23d8c8c2589c8313cbc148c4` |
| `paket-19/YangPlusOneBundle.lean` | `MatMulRank/YangPlusOneBundle.lean` | 76 | `3ea96a30ed3b8c584843500386e1914892040a25a2139e5d9156f1890887307b` |
| `paket-19/ChallengeBundle.lean` | `MatMulRank/ChallengeBundle.lean` | 110 | `56465c5d7a8b077aa37edcf46316861dcb31265ea163dd38b404f19f9d730f2f` |
| `paket-19/SolutionBundle.lean` | `MatMulRank/SolutionBundle.lean` | 47 | `42d286d3f295baf8fcfd10835c4245a0b64faf3484a8df3ca2b79a2a5ec94cc0` |
| `paket-19/comparatorBundle.json` | `comparatorBundle.json` | 6 | `0801ba709b14552e37600df619d7f99f6050b3ec9600f47f15fc2057d3c1b2a2` |

## 2. Was geändert wurde

Pull Request 639 an `stufe14`, Commit `bf09b10` (Portierung und Workflows), dazu dieser Bericht.

**Die 13 Dateien:** mit `cp` kopiert, keine davon geändert. Jede Lean-Datei beginnt mit `module`, keine hat mehr als 3764 Zeilen (Palomar P-13, P-14), keine ist eine Verknüpfung. Ein Grep fand in den 12 Lean-Dateien kein `native_decide` und keine `axiom`-Deklaration; `sorry` steht nur an den beiden Satzplätzen von `ChallengeBundle.lean` (Zeilen 101 und 108). Die Importe der neuen Dateien nennen schon die Zielnamen; jedes importierte Projektmodul liegt im Hauptbaum oder unter den 13 Dateien. `lean/lakefile.toml`, `lean/YangBounds.lean`, die 17 Kettendateien aus Stufe 13 und alle übrigen Dateien unter `lean/` sind unverändert. Die Globs `YangBounds.+` und `MatMulRank.+` erfassen die neuen Module.

**Geänderte Dateien unter `.github/`** (alle im Auftrag ausdrücklich genannt):

- `.github/workflows/lean-project.yml`
  - Neuer Schritt „The 13 files of stage 14 are identical to their sources under erkundung/ (S14-R1-A)“: vergleicht jede der 13 Dateien mit `cmp` mit ihrer Quelle, gibt je Paar `PORT-COMPARE-S14|<ziel>|<quelle>|<sha256>|IDENTICAL` oder `DIFFERS` mit `diff` aus, verlangt genau 13 Paare und schlägt bei jeder Abweichung fehl. Der Schritt für die 19 Dateien aus Stufe 13 bleibt unverändert.
  - Der Schritt der gemeinsamen Definitionen prüft auch `MatMulRank/ChallengeBundle.lean` (Block und Kopf gegen `MatMulRank/Definitions.lean`); Schlusszeile jetzt „… in all seven statement files“.
- `.github/workflows/comparator.yml`: Paar `bundle:comparatorBundle.json` in der Schleife, mit Lauf A, Lauf B, con-ron und Gegenprobe ohne `Classical.choice`; beide Namen kommen über `theorem_names` aus der Konfiguration. Die Datei steht in den Pfaden des Auslösers, in `sha256sum` und in `cat`. Kopfkommentar ergänzt.
- `.github/scripts/lean_report.py`: vier Zeilen im Axiom-Bericht (`YangBounds.lower_bound_slope_1647_340`, `MatMulRank.yang_plus_one_from_twelve`, `MatMulRank.rank_three_two_yang_plus_one`, `MatMulRank.rank_three_two_slope_1647_340`), `MatMulRank/ChallengeBundle.lean` in `CHALLENGE_FILES` (gewollte Satzplätze), `MatMulRank.YangPlusOneBundle` und `MatMulRank.SolutionBundle` in `SOLUTION_MODULES` (die Aussagen-Datei wird nicht importiert, sie trägt dieselben Namen wie die Lösungsdatei).

**Nicht geändert:** `.github/workflows/zweitlauf.yml` und `zweitlauf-b016.yml` (für Tor-Punkt 1 nicht nötig; der Zweitlauf baut und prüft ohnehin alle Module. Die Aufnahme der beiden Endsätze in seinen `#print axioms`-Schritt und die Probe über `ZMod 2` und `ZMod 3` gehören zum Schlusslauf). Nichts geändert auf `main`, unter `erkundung/`, an `PROTOKOLL.md`, `CLAUDE.md`, README oder `ergebnisse/`.

## 3. Läufe auf dem Pull Request

Geprüfter Commit: Merge-Commit von GitHub `e6060446f6396c8d355e856b9577991c8c1f1dd5` (Kopf `bf09b10` auf `stufe14` bei `ad49144`).

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build (own project lean/) | 47773184787 | 146474175695 | grün, 07:36 bis 07:43 UTC |
| Comparator (Challenge vs Solution) | 47773184841 | 146474173791 | grün, 07:36 bis 08:07 UTC |

Aus dem Log von Job 146474175695:

- Vergleich Stufe 14: 13 Zeilen `PORT-COMPARE-S14|…|IDENTICAL`, „compared 13 files“, keine Zeile `DIFFERS`. Die SHA-256 sind die aus Abschnitt 1.
- Vergleich Stufe 13: 19 Zeilen `PORT-COMPARE|…|IDENTICAL`, „compared 19 files“.
- Gemeinsame Definitionen: „MatMulRank/ChallengeBundle.lean: shared definitions and imports identical (33 block lines)“, „shared definitions and imports identical in all seven statement files“.
- Bau: „Build completed successfully (5563 jobs).“
- `sorry`: „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“; „INTENDED: 8 declaration(s) and 8 token(s)“ in den sieben Aussagen-Dateien, darunter die beiden Satzplätze von `ChallengeBundle.lean`.
- Axiom-Bericht (je `AXIOM-RESULT|…|propext, Classical.choice, Quot.sound`, Einstufung STANDARD):
  - `YangBounds.lower_bound_slope_1647_340`
  - `MatMulRank.yang_plus_one_from_twelve`
  - `MatMulRank.rank_three_two_yang_plus_one`
  - `MatMulRank.rank_three_two_slope_1647_340`
  - Gesamt: „TOTAL: STANDARD=183“, keine Zeile SORRY, OTHER oder MISSING.

Aus dem Log von Job 146474173791: Paare 444, 327, fam, fam3, 328 und slope je „OK“ wie bisher. Paar bundle (`MatMulRank.ChallengeBundle` gegen `MatMulRank.SolutionBundle`, `theorem_names` mit beiden Namen): Lauf A exit 0, Lauf B exit 0, con-ron exit 0, Gegenprobe exit 1 („Illegal axiom detected: 'Classical.choice'“, erwartet), „COMPARATOR-SUMMARY|bundle|…|OK“. Die Exportziele von Lauf A nennen `MatMulRank.rank_three_two_yang_plus_one` und `MatMulRank.rank_three_two_slope_1647_340`.

## 4. Abweichungen

Keine. Alle 13 Dateien sind zeichengleich mit ihren Quellen, der Bau verlangte keine Änderung an ihnen, kein `sorry` außerhalb der Satzplätze, keine anderen als die Standard-Axiome.

## 5. Verbrauch

1 Thread (dieser), 0 Subagenten, 0 Fremdmodell-Anfragen. Dauer aus den Git-Zeitstempeln der Commits dieses Pull Requests.
