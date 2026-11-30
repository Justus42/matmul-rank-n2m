# S11-14: Belege zum Schlusslauf für die Familie ⟨3,2,5k+3⟩ auf `stufe11`

Auftrag S11-14 (Stufe 11, Runde 5). Diese Datei hält fest, was auf dem Commit von `stufe11`
gelaufen ist, auf dem der Endsatz `MatMulRank.lower_bound_family3` zusammen mit Zweitlauf und
Comparator für das Paar Familie 3 liegt, mit Laufnummer, Job und den maßgeblichen Zeilen wörtlich
(Zeitstempel der Actions-Logs entfernt). Sie setzt keinen Status und enthält kein Urteil; den
Status setzt der Orchestrator. Muster ist `lean/prosa/s8_19_schlusslauf.md`.

Nichts wurde eingereicht, kein Formular aufgerufen, kein Kontakt nach außen. Nach `main` wurde
nichts gemergt.

Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11) und 5.1; `STATUS.md`; `LOG.md`
(Einträge zur Stufe 11); auf `stufe11` (Kopf `c3bd427`) `lean/prosa/s11_06_geruest.md`, Abschnitt
8.3 von `lean/prosa/s11_familie3_bauplan.md`, `lean/prosa/s8_19_schlusslauf.md`,
`.github/workflows/comparator.yml`, `zweitlauf.yml`, `lean/comparatorFamily3.json`,
`lean/MatMulRank/SolutionFamily3.lean`, die Zeilen zu Familie 3 in `.github/scripts/lean_report.py`
und `lean/Axioms.lean`.

## 1. Einrichtung (erster Pull Request)

Ausgangspunkt `stufe11` bei `c3bd427` (Merge von PR #304, D-05). Geändert:

- `.github/workflows/comparator.yml`: viertes Paar `fam3:comparatorFamily3.json` in derselben
  Schleife wie 444, 327 und fam (Lauf A, Lauf B, con-ron, Gegenprobe ohne `Classical.choice`),
  dazu die Konfiguration im Pfadfilter für Pull Requests, in `sha256sum` und `cat`. Der Kopf-
  kommentar nennt das neue Paar; seine erste Zeile sprach von „both“ Paaren und ist berichtigt.
  Die Paare 444, 327 und fam sind unverändert.
- `.github/workflows/zweitlauf.yml`: `THEOREMS_FAM3` (`MatMulRank.lower_bound_family3`,
  `YangBounds.Fam3.lower_bound_family3`, `YangBounds.Fam3.no_algorithm_family3`) für
  `#print axioms` (mit `import YangBounds.Fam3Endsatz` und `import MatMulRank.SolutionFamily3`),
  neuer Schritt `leanchecker --fresh MatMulRank.SolutionFamily3` (höchstens 30 Minuten, wie bei
  327 und fam), Kopfkommentar ergänzt.
- Diese Datei.

Nicht geändert: `lean/comparatorFamily3.json` (liegt seit S11-06 vor), `lean-project.yml`,
`lean_report.py` und `lean/Axioms.lean`. Der Axiom-Bericht des Baus erfasst
`MatMulRank.lower_bound_family3` (D-13) und die Summenzeile `SKELETON <3,2,5k+3>` schon seit
S11-06 (`SKELETON_FAMILY3` in `lean_report.py`, Zeilen D-01 bis D-15 ohne D-14 in
`lean/Axioms.lean`, dazu D-14 getrennt). Keine Lean-Datei geändert.

Die Lauf- und Jobnummern auf dem Kopf dieses Pull Requests und auf seinem Merge-Commit trägt ein
zweiter Pull Request nach, der nur diese Datei ändert. Belegt werden die Läufe auf dem Merge-Commit
des ersten Pull Requests, nicht die auf dem Merge-Commit des zweiten.
