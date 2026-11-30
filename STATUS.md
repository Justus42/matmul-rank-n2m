# Status

Zuletzt geändert: 30.11.2026, Ende der Stufe 12 (Schreibhand); davor Stufe 12, Runde 4 (Schreibhand); davor Stufe 12, Runde 3 (Schreibhand); davor Stufe 12, Runde 2 und Tor (Schreibhand); davor Stufe 12, Runde 1 (Schreibhand); davor Start Stufe 12 (Schreibhand); davor Zeile B-037 nach dem Merge von `stufe11` (Schreibhand); davor Protokoll 0.14 (Chat außerhalb des Projekts, im Auftrag von Justus); davor 30.11.2026, Freigabe von Justus zu B-037 (Chat außerhalb des Projekts, im Auftrag von Justus); davor 30.11.2026, Ende der Stufe 11 (Schreibhand); davor Stufe 11, Runden 1 bis 4 (Schreibhand); davor Start Stufe 11 (Schreibhand); davor Protokoll 0.13 (Chat außerhalb des Projekts, im Auftrag von Justus); davor 30.11.2026, Ende der Stufe 10 (Schreibhand); davor Start Stufe 10 (Schreibhand); davor 30.11.2026, Protokoll 0.12 (Chat außerhalb des Projekts, im Auftrag von Justus); davor 29.11.2026, Nachtrag zu Stufe 9, Entscheidungen von Justus (Schreibhand); davor Protokoll 0.11 (Chat außerhalb des Projekts, im Auftrag von Justus). Gestrafft am selben Tag im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der vollständige Stand bis dahin steht unverändert in `archiv/STATUS-bis-stufe-6.md`.

Diese Datei soll kurz bleiben: Stand, offene Punkte, Verweise. Einzelheiten der Runden gehören ins Logbuch.

## Stand

- **Stufe 12 ist beendet** (nach Runde 5, Fertig-Kriterium erfüllt: Endsatz `MatMulRank.rank_three_two_eight_eq_40` nach 5.1 geprüft, B-038; Feststellung des Orchestrators am 30.11.2026). Gestartet von Justus am 30.11.2026 um 15:46:16 UTC. Der Orchestrator hält an. Der Satz liegt auf dem Sammelzweig `stufe12` (Schluss-Commit `14f8ea4`, PR 344), nicht auf `main`; Bau 46487499546, Zweitlauf 46487499873 und Comparator 46487499642 (Paar 328 OK) auf `14f8ea4` grün. Aussagen-Abgleich von `Challenge328.lean` (Blob `7357b0c`, seit dem Abgleich unverändert): S12-09 und Sol je „stimmt überein“. Die in Runde 2 gemeldete Lücke (5R.2) ist seit Runde 3 geschlossen (L-36). Zwischenaussagen, untere und obere Schranke und der Zusatz L-35 erhalten keinen eigenen Status. Kein Mensch vom Fach hat den Beweis gelesen. Verbrauch: 5 von 10 Runden, 18 Subagenten (5, 5, 1, 6, 1), 2 von 3 Fremdmodell-Anfragen (Astra 0,07 US-$, Sol unter 0,01 US-$), die dritte nicht gestellt; Dauer aus Git und Actions: Startnachricht 15:46:16 UTC bis Ende des Zweitlaufs auf `14f8ea4` (19:49:24 UTC) etwa 4 Stunden 3 Minuten, darin Wartezeit auf Merges durch Justus etwa 6 Minuten (PR 322 und 324, PR 329). README, `ergebnisse/` und `lean/` auf `main` unverändert; Merge von `stufe12` nach `main` und öffentliche Nennung nur nach Freigabe von Justus (Punkte 33 und 34); kein Agent reicht ein. Die Prosa unter `erkundung/astra-erweiterung-4/` gilt nicht als gegeben (Logbuch)
- **Stufe 8 ist beendet** (nach Runde 7, Fertig-Kriterium erfüllt: Endsatz `MatMulRank.lower_bound_family` nach 5.1 geprüft, B-036). Gestartet von Justus am 29.11.2026 um 14:58 UTC. Der Orchestrator hält an. Der Satz liegt auf dem Sammelzweig `stufe8` (Schluss-Commit `3781880`, Kopf `5c19aa6`), nicht auf `main`; Bau, Zweitlauf und Comparator auf `3781880` grün, Belege in `lean/prosa/s8_19_schlusslauf.md` und `pruefvermerke/B-036.md`. Verbrauch: 7 von 10 Runden, 20 Subagenten (Literaturwache 1, Runden 4, 2, 1, 5, 5, 1, 1), 2 von 3 Fremdmodell-Anfragen (Astra 0,29 US-$, Sol 0,01 US-$), etwa 3 Stunden 38 Minuten. Keine Lücke gemeldet, keine Abbruchregel gegriffen. Kein Merge nach `main` ohne Freigabe von Justus.
- Stufe 7 ist beendet (Fertig-Kriterium erfüllt: Einschätzung `erkundung/s7-einschaetzung.md` liegt vor, PR 226; zugleich Budget von drei Runden verbraucht). Der Orchestrator hält an. Gestartet von Justus am 29.11.2026 um 13:58 UTC. Verbrauch: 11 Subagenten (Literaturwache 1, Runden 4, 4 und 1, Prüfer S7-P1 außerhalb der Runden), keine Fremdmodell-Anfrage aus dem Projekt, etwa 41 Minuten. Die Einschätzung empfiehlt „Angriff lohnt“, beschränkt auf m ≡ 2 mod 5, Zielaussage 24k + 11 ≤ R_K(⟨3,2,5k+2⟩); nichts davon hat einen Status, alles ist ungeprüft
- Stufe 6 ist beendet (nach Runde 7, Fertig-Kriterium erfüllt)
- Entwurf zum dritten Eintrag (Pull Request 251): Die Abweichungen aus `palomar/nacharbeit/n-09-bericht.md` hat der Chat außerhalb des Projekts am 30.11.2026 eingearbeitet; die geänderte Fassung (Kopf `2524705`) hat kein Prüfer gelesen. Gemergt von Justus als `34e45d2`, 23:33:13 UTC. Es reicht nur Justus ein
- **Stufe 9 ist beendet** (Feststellung des Orchestrators am 29.11.2026, 22:52 UTC: Fertig-Kriterium erfüllt). Der Orchestrator hält an. Danach von Justus entschieden (23:34 UTC, Logbuch): Browser-Kennung als Graubereich, es gilt Abschnitte 1 bis 7 von `lit/LESUNG-2026-11-29-S9.md`, künftig keine geänderte Kennung ohne seine Freigabe (auch ECCC); Pull Request 251 mergt er selbst; die drei veralteten Gedächtniseinträge sind berichtigt oder gelöscht. Runde 1: Gestartet von Justus am 29.11.2026 um 21:59:45 UTC nach dem Merge von `stufe8` nach `main` (`7701b36`). Vier Aufträge geliefert: S9-01 Literatur (`lit/LESUNG-2026-11-29-S9.md`), S9-02 Prüfer für Pull Request 251 bei `2bc6141` (`palomar/nacharbeit/n-09-bericht.md`), S9-03 Kommentare, S9-04 Definitionsvergleich im Workflow. Bau, Zweitlauf und Comparator auf `0a32d03` grün (Lauf- und Jobnummern im Logbuch). Verbrauch: 4 Subagenten, keine Fremdmodell-Anfrage aus der Stufe, etwa 13 Minuten bis zur letzten Lieferung. Kein Statuswechsel.
- **Stufe 10 ist beendet** (Feststellung des Orchestrators am 30.11.2026: Fertig-Kriterium erfüllt, Einschätzung `erkundung/s10-einschaetzung.md` liegt vor, Pull Request 278). Der Orchestrator hält an. Gestartet von Justus am 30.11.2026 um 00:34:01 UTC. Beide Empfehlungen der Einschätzung: „lohnt nicht“ (Lean-Stufe zum Lemma und zum kurzen Weg; Angriff auf ⟨4,2,m⟩ über 6m + 1 hinaus). Verbrauch: 3 von 3 Runden, 9 Subagenten (4, 4, 1, darin Literaturwache und Prüfer), keine Fremdmodell-Anfrage, etwa 1 Stunde 26 Minuten. Keine Abbruchregel gegriffen. Nichts aus Stufe 10 hat einen Status über behauptet, nichts unter `lean/`, an Workflows, README oder `ergebnisse/` geändert
- **Stufe 11 ist beendet** (nach Runde 5, Fertig-Kriterium erfüllt: Endsatz `MatMulRank.lower_bound_family3` nach 5.1 geprüft, B-037; Feststellung des Orchestrators am 30.11.2026). Gestartet von Justus am 30.11.2026 um 08:12:41 UTC. Der Orchestrator hält an. Der Satz liegt auf dem Sammelzweig `stufe11` (Schluss-Commit `ba6273f`, Kopf `76fdf7c`), nicht auf `main`; Bau, Zweitlauf und Comparator auf `ba6273f` grün, Belege in `lean/prosa/s11_14_schlusslauf.md` und `pruefvermerke/B-037.md`. `lean/` auf `main` seit `c194805` unverändert. Verbrauch: 5 von 10 Runden, 15 Subagenten (Runden 4, 2, 3, 5, 1, darin Literaturwache und Prüfer), 2 von 3 Fremdmodell-Anfragen (beide Sol, zusammen etwa 0,02 US-$), etwa 4 Stunden 21 Minuten bis zum Merge des Schlussberichts, davon etwa 1 Stunde 35 Minuten Wartezeit auf Merges durch Justus (Runde 3 und 4). Tor nach Runde 2 erreicht. Keine Lücke gemeldet, keine Abbruchregel gegriffen. Kein Merge nach `main` ohne Freigabe von Justus.
- **Freigabe von Justus zu B-037 (30.11.2026, 15:06 MEZ, im Chat außerhalb des Projekts, im Wortlaut „Freigabe erteilt“):** Merge von `stufe11` nach `main` und öffentliche Nennung von B-037 im Repo. Dazu vom Chat angelegt: Pull Request 313 (`stufe11` nach `main`, Kopf `76fdf7c`; Bau 46419778989, Comparator 46419778915 und Zweitlauf 46419779203 dort grün, vom Chat in Actions nachgesehen; Probe mit `git merge-tree` gegen `main` bei `5ee4ced` ohne Konflikt) und ein Pull Request mit `ergebnisse/schranke-familie-3.md` und den README-Zeilen zu B-037. Beide mergt Justus selbst, zuerst 313. Die Ergebnisseite und die README-Zeilen hat kein Prüfer gelesen. Nicht nachgeführt, weil nicht Sache des Chats: die Zeile zu B-037 in `pruefvermerke/README.md` und in der Tabelle unten (Stand „liegt auf `stufe11`“) und die Tabelle in `PROTOKOLL.md` Abschnitt 2. Bei Palomar wird B-037 vorerst nicht eingereicht (Justus am 30.11.2026: er will dort nicht täglich einreichen; Vorschlag des Chats: später ein gemeinsamer Eintrag für mehrere Sätze; Zeitpunkt und Zuschnitt entscheidet Justus)
- **Protokoll: Version 0.14** (30.11.2026, freigegeben von Justus um 16:39 MEZ, im Wortlaut „Freigabe 0.14“). Stufe 12 (Lean-Beweis von R(⟨3,2,8⟩) = 40, Tor nach Runde 2, Sammelzweig `stufe12`) ist beschlossen und beginnt mit der Startnachricht von Justus, frühestens wenn `erkundung/astra-erweiterung-4/` auf `main` liegt (Pull Request 315). Pull Request 313 (`stufe11` nach `main`) und 314 (Nennung von B-037) hat Justus gemergt (`2e1ca30`, `bb9e76d`). Die Tabelle in `PROTOKOLL.md` Abschnitt 2 nennt jetzt B-037 und 3×2×8. Außerhalb der Stufen: eine Anfrage an GPT 6.2 Sol zum Restfall bei m = 8, Länge 39 (0,16 US-$); Antwort und eine Nachrechnung von Hand liegen in Pull Request 315, beides ungeprüft und ohne Status
- Protokoll davor: Version 0.13. Stufe 11 (Lean-Beweis der unteren Schranke 24k + 16 für ⟨3,2,5k+3⟩, k ≥ 2, Tor nach Runde 2) ist beschlossen. Punkt 20 der Liste unten ist damit erledigt (Satz im Protokoll ausgeschrieben). Zu Punkt 21: Justus hat die Empfehlung 1.2 (⟨4,2,m⟩) nicht aufgegriffen; an die Stelle von 1.1 tritt Stufe 11
- Dritter Eintrag bei Palomar (Familie): von Justus am 30.11.2026 um 00:26:44 UTC eingereicht (Bildschirmfoto: Commit 34e45d2a0e24d2a855e5a5e1efa89273cc0d42a5, Projekt `lean`, `lean/comparatorFamily.json`, `lean/palomarFamily/formalization.yaml`, Prüflauf 46328938142). **Registriert als PALOMAR-2026-11-30-000043, Version 1** (Bildschirmfotos von Justus vom 30.11.2026, 08:38 MEZ: Statusseite „Registered in the registry“ mit demselben Commit und denselben Pfaden, Eintragsseite mit Kennung und Titel). README und `ergebnisse/schranke-familie.md` nennen die Kennung. Die Zeile zu B-036 in `pruefvermerke/README.md` und in der Tabelle unten nennt die Kennung seit dem 30.11.2026 (Schreibhand, im Auftrag des Orchestrators)
- Zweiter Eintrag bei Palomar (3×2×7): von Justus am 29.11.2026 eingereicht (Commit 5880fa6), Registrierung beantragt um 16:56:34 UTC (Angabe von Justus, Bildschirmfotos). **Registriert als PALOMAR-2026-11-29-000120, Version 1** (Link und Bildschirmfotos der Eintragsseite von Justus, 29.11.2026, 22:27 MEZ: „Registered on 29 November 2026“). In den Daten des Registers aus dem Repo heraus erstmals gelesen von der Literaturwache S10-LW am 30.11.2026 (`versions/PALOMAR-2026-11-29-000120.json`: `registered`, Version 1, `published_at` 2026-11-29T20:25; `lit/WACHE.md`). README und `ergebnisse/rang-327.md` nennen die Kennung. Die Zeile zu B-035 in der Tabelle unten und in `pruefvermerke/README.md` nennt die Kennung seit Pull Request 254
- Pull Request 249 (`stufe8` nach `main`) ist gemergt (`7701b36`, 21:36:41 UTC)
- Für einen zweiten Eintrag bei Palomar vorgesehen: Commit 5880fa6fa84c4462b3fe8c2f993aaf220c37ff89 (Merge von Pull Request 227), Comparator-Pfad `lean/comparator327.json`, Metadaten `lean/palomar327/formalization.yaml`. Es reicht nur Justus ein
- Lean-Stand auf `main`: Merge von `stufe6` bei 2b72fe7 (Bau, Zweitlauf und Comparator dort gelaufen, siehe `palomar/BELEGE-327.md`)

## Hauptergebnisse

Kopie aus `pruefvermerke/README.md`, Stand 30.11.2026. Maßgeblich für den Status ist die Übersicht dort.

| Nr. | Inhalt | Status | Stand |
|---|---|---|---|
| B-034 | R(⟨4,2,4⟩) = 26 über jedem Körper, Lean `Gleich444.rank_four_two_four_eq_26` | geprüft | bei Palomar registriert als `MatMulRank.rank_four_two_four_eq_26` (PALOMAR-2026-11-26-000064, Commit 53e9608398bbeaaa7b9306d5b732f23ff6997171) |
| B-035 | R(⟨3,2,7⟩) = 35 über jedem Körper, Lean `MatMulRank.rank_three_two_seven_eq_35` (`main`, 2b72fe7) | geprüft | bei Palomar registriert als PALOMAR-2026-11-29-000120, Version 1 (Angabe von Justus, 29.11.2026; in den Daten des Registers gelesen von der Literaturwache S10-LW am 30.11.2026: `registered`, Version 1, `lit/WACHE.md`). Freigabe zur öffentlichen Nennung erteilt von Justus am 29.11.2026, „analog zum ersten Palomar-Eintrag“ |
| B-036 | 24k + 11 ≤ R(⟨3,2,5k+2⟩) über jedem Körper für k ≥ 1, Lean `MatMulRank.lower_bound_family` (`stufe8`, 3781880) | geprüft | auf `main` seit dem Merge von `stufe8` (PR 249, `7701b36`, 29.11.2026); bei Palomar registriert als PALOMAR-2026-11-30-000043, Version 1, eingereichter Commit `34e45d2` (Angabe von Justus, 30.11.2026; in den Daten des Registers gelesen von der Literaturwache S11-LW am 30.11.2026: `registered`, Version 1, `lit/WACHE.md`) |
| B-037 | 24k + 16 ≤ R(⟨3,2,5k+3⟩) über jedem Körper für k ≥ 2, Lean `MatMulRank.lower_bound_family3` (`stufe11`, ba6273f) | geprüft | auf `main` seit dem Merge von `stufe11` (PR 313, `2e1ca30`, 30.11.2026); dort Bau 46452438665 und Zweitlauf B-016 46452438295 success, Zweitlauf 46452438723 und Comparator 46452439616 success (Logbuch). Nennung im Repo von Justus freigegeben (`ergebnisse/schranke-familie-3.md`, PR 314); bei keinem Register eingereicht |
| B-038 | R(⟨3,2,8⟩) = 40 über jedem Körper, Lean `MatMulRank.rank_three_two_eight_eq_40` (`stufe12`, 14f8ea4) | geprüft | auf `stufe12`, nicht auf `main`; Bau 46487499546, Zweitlauf 46487499873 und Comparator 46487499642 auf `14f8ea4` success (Logbuch, `pruefvermerke/B-038.md`). Merge nach `main` und öffentliche Nennung nur nach Freigabe von Justus; bei keinem Register eingereicht |
| B-033 | Kette zu R(⟨3,2,7⟩) ≥ 35 in Prosa, Glieder K-1 bis K-41 | behauptet | Kettendatei nicht berichtigt; der Lean-Beweis zu B-035 geht den kurzen Weg nach `lean/prosa/s6_327_bauplan.md` |

Kein Mensch vom Fach hat einen der Beweise gelesen.

## Offene Punkte für Justus

Aus dem Abschluss von Stufe 6, im Wortlaut:

1. (Entschieden am 29.11.2026: Freigabe erteilt, siehe Logbuch.) Freigabe, ob und wie das Ergebnis öffentlich genannt wird. README und `ergebnisse/` sind unverändert; die Tabelle in PROTOKOLL.md Abschnitt 2 nennt für 3×2×7 weiter 34/35 und kann nur von ihm geändert werden.
2. Zweiter Eintrag bei Palomar und `formalization.yaml` (enthält nichts zu 3×2×7).
3. Lesart zum gewollten `sorry` der Aussagen-Datei `Challenge327.lean` auf `main` (weniger strenge Lesart des Orchestrators, Vergabe Runde 7).
4. Zeitangabe des Eintrags zu 4×2×4: Register 2026-11-26T23:15:51Z gegen 23:18:25 UTC im Repo (S6-LW-N).
5. Vier veraltete Einzeleinträge im Projektgedächtnis (Durchsicht vor S6-05).
6. Hinweis von Sol zum Kommentar „r tensors of rank one“ im Block der gemeinsamen Definitionen (zeichengleich, nicht geändert).
7. Der Zweig `stufe6` steht noch; ob er gelöscht wird.

Aus Stufe 7:

8. (Laut Eintrag von Justus zu Protokoll 0.10 kamen die Änderungen und beide Merges von ihm und dem Chat außerhalb des Projekts; Pull Request 227 hält in der yaml fest, dass N-08 die Fassung 866ea29 gelesen hat.) Pull Request 215 am 29.11.2026 um 14:39 UTC gemergt (`dcde45b`, Kopf `c703418`); die gemergte Fassung der yaml hat im Projekt niemand gelesen; ob die Korrekturen aus n-08 drin sind und ob noch ein Prüfer liest, entscheidet Justus. Der Orchestrator hat keinen Auftrag vergeben, PR 215 zu ändern oder zu mergen; die Commits 25ec6fc und c703418, die genannte Lesung durch Gemini und der Merge stammen nicht aus dem Projekt (vermutlich aus dem Chat außerhalb des Projekts, in dem der Entwurf entstand). Der Bericht n-08 bezieht sich auf 866ea29 und deckt die gemergte Fassung nicht. Mit dem Merge liegen auch `README.md` und `ergebnisse/rang-327.md` auf `main`.
9. (S9-01: `www.mathnet.ru` nach Freigabe erreichbar; ohne Browser-Kennung antwortet der Server mit 403. Justus am 29.11.2026: Abruf mit Browser-Kennung ist Graubereich, es gilt der Stand der Abschnitte 1 bis 7 von `lit/LESUNG-2026-11-29-S9.md`, künftig keine geänderte Kennung ohne seine Freigabe, auch bei ECCC. `doi.org` und `geodesic.mathdoc.fr` weiter 403.) Früherer Stand: Freigabeliste: `mathnet.ru`, `www.mathnet.ru` und `geodesic.mathdoc.fr` weist der Proxy mit 403 ab (S7-05). Nicht gelesen wurden deshalb Burichenko 2024 (Diskretn. Mat., dm1804), Alekseev 2015 (cheb433), Alekseev–Smirnov 2013 (spm47) und uzku1262. Die Freigabeliste ändert nur Justus.
10. (Erledigt mit Protokoll 0.10: Pfad berichtigt.) `PROTOKOLL.md` Abschnitt 3, Stufe 7, Frage 3 nennt „ein Prüfprogramm aus `verfahren/`“; die Prüfprogramme liegen unter `pruefer/` (Hinweis aus S7-07). Benutzt wurden die beiden unter `pruefer/`.
11. (Entschieden: Stufe 8 nach Protokoll 0.10.) Entscheidung über einen Angriff nach der Einschätzung `erkundung/s7-einschaetzung.md` (Empfehlung „Angriff lohnt“, beschränkt auf m ≡ 2 mod 5; ungeprüft).

Aus Stufe 8:

12. (Erledigt: Justus hat Pull Request 230 am 29.11.2026 gemergt, Merge `3b3a472`, 15:52:59 UTC.) Merge von Pull Request 230 (S8-01, `kpp_dim_bound`, an `stufe8`): Das Berechtigungssystem der Umgebung des Threads hat den Merge abgelehnt; der Orchestrator hat Justus am 29.11.2026 um 15:28 UTC im Projektchat darum gebeten.
13. Freigabeliste: `releases.lean-lang.org` und `lakecache.blob.core.windows.net` (403, S8-01), Abruf von elan über `github.com/leanprover/elan/releases/latest` (403, S8-04). Die Freigabeliste ändert nur Justus.
14. (Entschieden am 29.11.2026: Freigabe erteilt, siehe Logbuch. Pull Request 249, den Merge führt Justus aus.) Freigabe des Merges von `stufe8` nach `main` (Schluss-Commit `3781880`, Kopf `5c19aa6`). Nur Justus.
15. (Entschieden am 29.11.2026: Freigabe erteilt, siehe Logbuch. Die Tabelle im Protokoll nennt die Familie seit Version 0.11; README und `ergebnisse/` folgen mit dem Pull Request zum dritten Eintrag.) Freigabe, ob und wie B-036 öffentlich genannt wird. README, `ergebnisse/` und die Tabelle in PROTOKOLL.md Abschnitt 2 sind unverändert.
16. Freigabeliste insgesamt: `releases.lean-lang.org`, `lakecache.blob.core.windows.net`, elan-Release (Punkt 13), Blob-Speicher der Actions-Logs, weiter `mathnet.ru` usw. (Punkt 9).
17. (Erledigt mit S9-03, Pull Request 252, `9271965`.) Überholte Kommentare „no comparator configuration“ in `lean/MatMulRank/SolutionFamily.lean` (Zeile 23) und `.github/scripts/lean_report.py`; seit PR 247 gibt es `lean/comparatorFamily.json` (Hinweis S8-19, nicht geändert).
18. (Erledigt mit S9-04, Pull Request 253, `6cab72b`; im Bau auf `0a32d03` für alle drei Dateien „identical“.) Der Workflow-Schritt aus S5-08 vergleicht den Definitionsblock nur für `Challenge.lean` automatisch, nicht für `Challenge327.lean` und `ChallengeFamily.lean` (Hinweis S8-04).
19. Die beiden Hilfszweige der Bridge `s8-wegpruefung-antwort` und `s8-abgleich-antwort` stehen noch; ob sie gelöscht werden.

Aus Stufe 10:

20. `PROTOKOLL.md` Abschnitt 3, Stufe 10, Frage 1 endet mitten im Satz: „Ein Prüfer liest die Niederschrift gegen“. Der Orchestrator liest es als: gegen die in der Niederschrift genannten Lean-Dateien aus `lean/YangBounds/` (Auslegung (c), Logbuch). Das Protokoll ändert nur Justus.
21. Entscheidung über beide Empfehlungen der Einschätzung `erkundung/s10-einschaetzung.md` (je „lohnt nicht“). Nur Justus.
22. Abweichung zwischen S10-05 und S10-06 im Fall (3;6,9) für m = 5: S10-05 lässt dim D_N ≤ 2 offen, S10-06 leitet dim D ≤ 1 her. Nicht aufgelöst.
23. Fehler in Abschnitt 5.4 der Niederschrift `erkundung/s10-01-lemma-ungleichung.md` laut Prüfbericht `erkundung/s10-03-pruefbericht.md` (Lean-Gegenstücke für allgemeines n in `YangN4Haupt.lean` vorhanden); nicht berichtigt.
24. Review-Anfragen an Justus lehnt GitHub ab, weil die Pull Requests unter seinem Konto geöffnet werden.

Aus Stufe 11 (Angaben des Orchestrators):

25. Freigabe des Merges von `stufe11` nach `main`. Nur Justus. Erteilt am 30.11.2026 (Stand oben); Pull Request 313, von Justus gemergt als `2e1ca30`.
26. Freigabe, ob und wie B-037 öffentlich genannt wird. README, `ergebnisse/` und die Tabelle in PROTOKOLL.md Abschnitt 2 sind unverändert. Erteilt am 30.11.2026 für die Nennung im Repo (Stand oben): README und `ergebnisse/schranke-familie-3.md`; die Tabelle in PROTOKOLL.md Abschnitt 2 bleibt unverändert, bis Justus es ausdrücklich anweist. Keine Einreichung bei einem Register. Pull Request 314 von Justus gemergt als `bb9e76d` (15:37:30 UTC); seit Protokoll 0.14 nennt die Tabelle in Abschnitt 2 B-037.
27. Das Berechtigungssystem verweigert manchen Threads den Merge eigener Pull Requests (fünf Fälle in dieser Stufe: Pull Request 284, 286, 295, 297, 304; jeweils von Justus gemergt).
28. Die Hilfszweige der Bridge `s11-wegpruefung-antwort` (`a85c8ba`) und `s11-abgleich-antwort` (`e5df3dc`) stehen noch; ob sie gelöscht werden.
29. Der Bericht `lean/prosa/s11_06_geruest.md` ist im Satz, das Paar `comparatorFamily3.json` komme nicht in die Schleife von `comparator.yml`, überholt (seit PR 308); nicht geändert.
30. Die offenen Restfälle der Karte `erkundung/s11-restklassen.md` und k = 1 (m = 8) gehören nicht zum Ziel der Stufe und sind nicht bearbeitet.

Aus Stufe 12:

31. Abschnitt 11.4 von `PROTOKOLL.md` (Fassung 0.14) nennt Stufe 12 nicht in der Liste der Fertig-Kriterien, bei denen der Orchestrator anhält; Abschnitt 3 sagt für Stufe 12 „In jedem Fall hält der Orchestrator an und berichtet“. Der Orchestrator hält danach an (Auslegung (d), Logbuch). Das Protokoll ändert nur Justus.
32. Pull Request 318 der Schreibhand hat den Workflow-Commit `01a19f3` (Aufnahme von `stufe12` in die Push-Zweige der vier Workflows) versehentlich nach `main` gebracht (Merge `fc3e06e`, 30.11.2026); nach Protokoll gehen Workflow-Änderungen an `stufe12`. Nicht zurückgenommen (Entscheidung des Orchestrators, Logbuch). Ob zurückgenommen wird, entscheidet Justus.
33. Freigabe des Merges von `stufe12` nach `main`. Nur Justus. Auf `stufe12` liegt der Schluss-Commit `14f8ea4` (Ende der Stufe 12); `main` ist unter `lean/` seit `2a6b1b5` unverändert.
34. Freigabe, ob und wie B-038 öffentlich genannt wird. README, `ergebnisse/` und die Tabelle in PROTOKOLL.md Abschnitt 2 sind unverändert. Keine Einreichung bei einem Register.
35. Die Gegenprobe mit dem Rechner (S12-02, PR 324) hat (D3) an keinem Vektor geprüft, weil V_0 nie ungleich null war, und (E1) nur in einer Zusatzsuche erreicht (Feststellung des Orchestrators am Tor, Logbuch). Sie fand keinen Verstoß.
36. S12-11 (PR 340) legt offen, `STATUS.md`, `LOG.md`, Abschnitt 8 des S12-10-Berichts und die Texte der Wegprüfung nicht gelesen zu haben; der maßgebliche Lauf steht nicht in seinem Bericht (Logbuch, Runde 4).
37. Die Hilfszweige der Bridge `s12-abgleich-antwort` (`cd91b29`) und `s12-wegpruefung-antwort` (`7bafad5`) stehen noch; ob sie gelöscht werden.

## Offene Kleinigkeiten

Übernommen aus dem alten Stand, nicht neu nachgesehen:

- `ergebnisse/rang-444.md` Zeile 28 nennt als Lean-Quellstand noch `c3c3884` (laut Bericht A7-T)
- `lean/README.md` Zeilen 26 und 132 veraltet (laut Berichten S4-26 und A7-T)
- Label „(R-C1)“ in `.github/scripts/lean_report.py`, erscheint im Actions-Log (Rest aus PR #80)
- Veraltete Kommentare „open“ in `lean/YangBounds/Statements.lean` und `lean/YangBounds/Upper3x2x6.lean` (Nebenbefund S1-18)
- `lean/Axioms.lean` importiert das Wurzelmodul und lässt sich mit `lake env lean` nicht direkt ausführen
- Formatnachtrag zu den Rückgabewerten in `verfahren/README.md` und beiden Prüfprogrammen (Wortlaut im Archiv, Abschnitt „Offene Kleinigkeiten“)

## Sperren

- Spur B ist aufgegeben (Entscheidung von Justus, 25.11.2026). Keine allgemeine SAT- oder Flip-Graph-Suche mehr. Ein 25er-Verfahren darf nur ein Auftrag der Spur A aus den Restfällen bauen (Abschnitt 3)
- Fremdmodelle vorerst nur bei kritischen Punkten (Entscheidung von Justus, 25.11.2026): Aussagen-Abgleiche nach 5.1 Punkt 3 und Befunde, die eine Abbruchregel berühren. Dafür GPT 6.2 Sol mit hoher Denkstufe als Batch über die Bridge. Das Gegenlesen von Prosa vor einer Formalisierung entfällt vorerst
- Keine Arbeit an Stufe 3 ohne Budget von Justus
- Fremder Code nur nach der Lizenzregel (Protokoll Abschnitt 11.3)

## Hinweis

Erledigt heißt: Datei geliefert und auf `main`. Ein Merge ändert keinen Status. Den Status ändert nur die Prüfung nach Abschnitt 5.

## Wo was steht

- Status und Vermerke aller Behauptungen: `pruefvermerke/README.md` und `pruefvermerke/B-xxx.md`
- Behauptungen: `behauptungen/`
- Gescheiterte Ansätze: `versuche/`
- Belege für Palomar: `palomar/BELEGE.md` (4×2×4), `palomar/BELEGE-327.md` (3×2×7)
- Bauplan und Gerüst zu 3×2×7: `lean/prosa/s6_327_bauplan.md`, `lean/prosa/s6_04_geruest.md`
- Stufen 0 bis 6 im Einzelnen (Aufträge, Runden, Abschlüsse der Stufen 4, 5 und 6): `archiv/STATUS-bis-stufe-6.md` und `archiv/LOG-bis-stufe-6.md`

Verweise in älteren Dateien auf Abschnitte von `STATUS.md` oder Zeilen von `LOG.md` meinen die beiden Archivdateien.
