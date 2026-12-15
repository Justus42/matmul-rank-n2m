# Logbuch

Nur anhängen, nie umschreiben. Ein Eintrag pro Runde.

Aufbau eines Eintrags: Datum, Rundennummer, Aufträge, gelieferte Dateien, neuer Status je Behauptung, Entscheidung für die nächste Runde.

Die Einträge bis einschließlich Stufe 6 (25.11. bis 29.11.2026) stehen unverändert in `archiv/LOG-bis-stufe-6.md`. Verweise in älteren Dateien auf Zeilen von `LOG.md` meinen diese Archivdatei.

---

## 29.11.2026 · Regeländerung durch Justus: Status und Logbuch gestrafft, CLAUDE.md Regel 1 und 8

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Zustimmung vom 29.11.2026, 14:33 MEZ. Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Anlass:** Jede Sitzung außer den Prüfern liest nach `CLAUDE.md` Regel 1 zuerst Protokoll, Status und Logbuch. `STATUS.md` hatte 605 Zeilen (112254 Zeichen), `LOG.md` 3748 Zeilen (430669 Zeichen). Der größte Teil betraf abgeschlossene Stufen. Stufe 6 ist beendet, der Orchestrator hält an.

**Geändert:**

- `STATUS.md` als Ganzes verschoben nach `archiv/STATUS-bis-stufe-6.md`, Inhalt unverändert (sha256 vorher 86881aac10247322b6c8b35353135ee3dabb630561624a9d3f0d92d8bb13d4a7)
- `LOG.md` als Ganzes verschoben nach `archiv/LOG-bis-stufe-6.md`, Inhalt unverändert (sha256 vorher cfe5ea8488387ad2fc64b7fe456e1a1d8d9a46c8c3c54f53c1828c3355b7960f). Zeilenverweise bleiben in der Archivdatei gültig
- Neue `STATUS.md`: Stand, Hauptergebnisse (Kopie aus `pruefvermerke/README.md`), offene Punkte für Justus im Wortlaut des Abschlusses von Stufe 6, offene Kleinigkeiten, Sperren, Verweise
- Neue `LOG.md`: Kopf, Verweis auf das Archiv, dieser Eintrag
- `CLAUDE.md` Regel 1: Die Archivdateien liest eine Sitzung nur, wenn ihr Auftrag es verlangt oder sie etwas aus der Vorgeschichte braucht
- `CLAUDE.md` Regel 8: Nach dem Ende einer Stufe dürfen Status und Logbuch auf Anweisung von Justus unverändert nach `archiv/` verschoben werden. Archivdateien werden nicht mehr geändert

**Nicht geändert:** `PROTOKOLL.md` (Abschnitt 8 nennt das Logbuch weiter „nur anhängen, nie umschreiben“; das gilt für die neue Datei, und die Archivdatei bleibt, wie sie ist). Status aller Behauptungen. `pruefvermerke/`, `behauptungen/`, README, `ergebnisse/`, alle Lean-Dateien und Workflows. Für Prüfer und unabhängige Sucher bleiben `STATUS.md`, `LOG.md` und `archiv/` gesperrt.

**Nachgesehen vom Chat außerhalb des Projekts** (kein Prüfurteil, ändert keinen Status): Auf 2b72fe7 enden vier Läufe in Actions mit success: `lean-project.yml` 46264702341, Zweitlauf 46264702335, Zweitlauf B-016 46264702358, Comparator 46264702337. Im Log des Comparators steht „COMPARATOR-SUMMARY|327|MatMulRank.Challenge327|MatMulRank.Solution327|OK“, davor „nanoda kernel accepts the solution“ und „Lean default kernel accepts the solution“. Die Gegenprobe ohne `Classical.choice` endet wie erwartet mit Fehler.

## 29.11.2026 · Regeländerung durch Justus: Protokoll 0.9, Freigabe zu B-035

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Nachricht vom 29.11.2026, 14:54 MEZ, im Wortlaut: „Freigabe für Nennung analog zum ersten Palomar-Eintrag freigegeben, 0.9 bestätigt“. Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Freigabe:** Justus gibt frei, dass R(⟨3,2,7⟩) = 35 (B-035) öffentlich als Ergebnis genannt wird, in der Art des ersten Eintrags. README, eine Seite unter `ergebnisse/` und die Metadaten für einen zweiten Eintrag bei Palomar liegen als Entwurf in Pull Request 215 und sind noch nicht auf `main`. Über Merge und Einreichung entscheidet Justus. Kein Agent reicht ein.

**Geändert in `PROTOKOLL.md`:**

- Kopf: Version 0.9
- Abschnitt 2: Zeile zu 3×2×7 nennt 35 und 35 mit B-035
- Abschnitt 3, Stufenwechsel: Stufe 7 ist beschlossen und beginnt mit der Startnachricht von Justus, danach hält der Orchestrator an
- Abschnitt 3: neue Stufe 7, eine Erkundung nach dem Muster von Stufe 3 mit vier Fragen (Übertragbarkeit der 32 Aussagen, Gleichheitsfall für m = 12, Gegenprobe an bekannten Verfahren, Literatur) und einer Einschätzung als Ergebnis. Kein Status über behauptet, keine Änderung unter `lean/`, keine eigene Suche nach Verfahren. Daneben liest ein Prüfer außerhalb der Runden die Metadaten in Pull Request 215
- Abschnitt 6: Zeile der Budgettabelle zu Stufe 7. Abbruchregel 2 wird in Stufe 7 nicht angewandt
- Abschnitt 11.4: Grenze jetzt Stufe 7, kein Beweisangriff. Der Orchestrator hält auch beim Fertig-Kriterium von Stufe 7 an

**Geändert in `CLAUDE.md`:** Abschnitt für den Orchestrator auf Stufe 7 gebracht.

**Geändert in `STATUS.md`:** Protokollversion, Stufe 7 beschlossen, Freigabe vermerkt.

**Nicht geändert:** Abschnitt 5. Status aller Behauptungen. README, `ergebnisse/`, alle Dateien unter `lean/` und alle Workflows.

**Nachgelesen vom Chat außerhalb des Projekts** (keine Wertung): PalomarRegistry/PalomarPolicy steht am 29.11.2026 weiter bei 5bd35cddcfc940532bb5f55e399d68b49b0986a5, dem Stand von `palomar/ANFORDERUNGEN.md`. PalomarRegistry/PalomarSubmission steht bei 351a8fde2398f75215fc3e4ada37061d0ef4f151 (drei Commits nach 0465543: vertrauliche Einreichungen, Darstellung der Aussagen-Datei, Bau nur der importierten Module); `toolchains.json` ist unverändert. Nach CONTRIBUTING.md Zeilen 121 bis 127 und Abschnitt 6.2 ist ein zweites Ergebnis ein eigener Eintrag mit eigener Comparator-Konfiguration, und der Pfad der Metadaten ist frei wählbar, solange die Datei `formalization.yaml` heißt.

## 29.11.2026 · Start Stufe 7 (Schreibhand, aus der Meldung des Orchestrators)

- **Startnachricht von Justus**, 29.11.2026, 13:58:07 UTC, im Projektchat, im Wortlaut: „Ich bin Justus. Protokoll 0.9 steht auf main (Commit 2ad75ccd54ad6a7937aeba1f92104ff20c8a6b4e). STATUS.md und LOG.md sind gestrafft, die alten Fassungen liegen unverändert unter archiv/. Lies PROTOKOLL.md, CLAUDE.md, STATUS.md und LOG.md neu und bestätige mir die Version. Starte dann Stufe 7 nach Abschnitt 3: zuerst Literaturwache, dann Runde 1. Vergib außerhalb der Runden den Prüfer für Pull Request 215. Halte an, wenn das Fertig-Kriterium erfüllt oder das Budget erschöpft ist, und berichte in fünf Sätzen.“
- Laut Orchestrator hat er Version 0.9 im Projektchat bestätigt. Von der Schreibhand nachgesehen: `PROTOKOLL.md` auf `main` bei 2ad75cc nennt im Kopf „Stand: 29.11.2026 · Version 0.9“.
- **Vergeben** (Orchestrator, etwa 14:01 UTC; genaue Zeiten folgen aus Git): S7-LW, Literaturwache nach Abschnitt 7, ein Subagent, Zieldatei `lit/WACHE.md`, Pull Request an `main`.
- **Danach:** Runde 1 nach der Wache. Außerhalb der Runden ein Prüfer für Pull Request 215 (`lean/palomar327/formalization.yaml`, Kopf `866ea29a12ca93441df24dc95be7257b6e00f270`), nach Abschnitt 3 ohne Änderung der Datei und ohne Merge. Vor dessen Vergabe sieht die Schreibhand das Projektgedächtnis durch (Anweisung von Justus vom 25.11.2026).
- **Vergeben außerhalb der Runden** (Orchestrator, etwa 14:02 UTC, nach der Meldung „sauber“ der Schreibhand zur Durchsicht des Projektgedächtnisses): S7-P1, Prüfer. Gegenstand `lean/palomar327/formalization.yaml` am Commit `866ea29` (Pull Request 215), Zieldatei `palomar/nacharbeit/n-08-bericht.md`, Pull Request an `main`. Positivliste: die von der Schreibhand genannten Lean-Dateien, Belege und Läufe, dazu `CLAUDE.md`, Abschnitt 5 von `PROTOKOLL.md` und das Muster `palomar/nacharbeit/n-03-bericht.md`. `archiv/LOG-bis-stufe-6.md` ist dem Prüfer ausdrücklich gesperrt. Er hält fest, was er deshalb nicht nachsehen konnte.

## 29.11.2026 · Stufe 7: Literaturwache S7-LW geliefert, Runde 1 vergeben (Schreibhand, aus Git und der Meldung des Orchestrators)

**S7-LW (Literaturwache nach Abschnitt 7)**

- Geliefert: `lit/WACHE.md` (139 Zeilen angehängt, keine andere Datei), Pull Request 216, Merge `d2b1757` (14:05:03 UTC, Eltern `e72b40e` und `d517976`). Zwischen-Commits `510a368` (14:01:54 UTC, „Teil arXiv und Repos“) und `d517976` (14:04:35 UTC, „Teil FMM-Lille, Palomar und weitere Quellen“), beide auf Basis `2ad75cc`.
- Ergebnis laut Bericht (Abschnitt „Ergebnis für die Abbruchregel 3“, wörtlich): „Abbruchregel 3 ist nicht berührt, soweit die erreichbaren Quellen reichen. Den Status setzt der Orchestrator.“ Keine neue Fassung von arXiv:2609.14393 (v3 vom 12.10.2026) oder 2609.22054 (v1), openai/math unverändert bei `3344da59`, Register Palomar: 1702 Einträge durchgesehen, außer dem projekteigenen Eintrag nichts zu ⟨n,2,m⟩.
- Nicht erreichbar laut Bericht: `www.palomar-registry.org` („HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)“; `palomar-registry.org` und `data.palomar-registry.org` mit 200), ECCC ohne Browser-Kennung (`000`, mit Browser-Kennung nicht versucht), Semantic Scholar nach der ersten Abfrage 429 und 504.
- Orchestrator: kein Anlass für Abbruchregel 3.
- Verbrauch: ein Subagent, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 14:01 UTC (Angabe des Orchestrators), erster Zwischen-Commit 14:01:54 UTC, Merge 14:05:03 UTC, also etwa 4 Minuten. Hinweis ohne Wertung: Der erste Zwischen-Commit liegt weniger als eine Minute nach der genannten Vergabezeit.

**Runde 1 der Stufe 7**

- Vergeben (Orchestrator, etwa 14:06 UTC): vier Subagenten, keine Fremdmodell-Anfrage, Aufträge voneinander unabhängig, je eigene Zieldatei, Pull Requests an `main`:
  - S7-01, Frage 1 (Übertragbarkeit von G-01 bis G-32 auf allgemeines m und r): `erkundung/s7-01-uebertragbarkeit.md`
  - S7-02, Frage 2 (Restfall m = 12, Länge 58): `erkundung/s7-02-restfall-m12.md`
  - S7-03, Frage 2 unabhängig ein zweites Mal: `erkundung/s7-03-restfall-m12.md`
  - S7-04, Frage 3 (Gegenprobe an bekannten Verfahren): `erkundung/s7-04-gegenprobe.md`
- S7-02 und S7-03 lesen einander und die anderen Aufträge nicht.
- Vorgesehen: Frage 4 (Literatur) in Runde 2, die Einschätzung in Runde 3.
- **Auslegung des Orchestrators:** Skripte eines Auftrags liegen neben der Zieldatei in einem eigenen Unterordner `erkundung/s7-0x/`. „Eine Zieldatei“ (CLAUDE.md Regel 2) liest er so, dass der Bericht die eine Datei ist und Rechenbelege dazugehören.

## 29.11.2026 · Stufe 7: Prüfer S7-P1 außerhalb der Runden geliefert (Schreibhand, aus Git, Bericht und Meldung des Orchestrators)

- Geliefert: `palomar/nacharbeit/n-08-bericht.md` (134 Zeilen, keine andere Datei), Commit `c86f147` (14:07:06 UTC, Basis `e72b40e`), Pull Request 217, Merge `bf044ae` (14:07:20 UTC). Gegenstand: `lean/palomar327/formalization.yaml` am Commit `866ea29` (Kopf von Pull Request 215), gelesen gegen die Lean-Dateien beim Merge `2b72fe7` und die Belege der Positivliste.
- Ergebnis laut Bericht (Abschnitt 5, ohne Wertung der Schreibhand): Am Material der Positivliste bestätigt sind Name, Aussage und Annahmen des Satzes, Definitionsblock, Comparator-Konfiguration, gleiche Lean-Quellen bei `866ea29` und `2b72fe7`, das Verfahren mit 35 Produkten, die Schranke 34 nach Yang, die Gliederung in `frame` und `kern`, Bau, Axiome, Zweitlauf, Comparator, con-ron und die Aussagen-Abgleiche. Sechs Abweichungen mit englischen Vorschlägen: R11 (Z. 183–185, „does not depend on that prose“), R2 (Z. 128–129, „independent apart from the shared library“; `Solution327.lean` importiert `Solution.lean`), P15 (Z. 42–43, „generic change of basis“), R7 (Z. 178–179, „Mathlib v4.36.0“ nur als Commit `fc4f59e` belegt), Q4 (Z. 84–85, `yang_theorem_one` neben `yang_n3_infinite`), R8 (Z. 180, `leanchecker` statt „lean4checker“).
- Nicht nachgesehen laut Bericht: Literatur- und Neuheitsangaben, Eintragsnummer des ersten Eintrags, Angaben zu `mm325_proof`, Modellnamen und alles, was sich auf das Logbuch stützt (insbesondere `archiv/LOG-bis-stufe-6.md`, für den Prüfer gesperrt), „intermediate statements were not reviewed separately“, Herkunft der Datei. Nur am Bauplan, nicht an `K327Defs.lean` und den Zahlenangaben des Kerns in Lean gelesen.
- Offenlegung im Bericht: eingeblendet waren der Index des Projektgedächtnisses und ungefragt der Einzeleintrag `git-regeln.md`.
- `lean/palomar327/formalization.yaml` und Pull Request 215 sind unverändert (Kopf weiter `866ea29`, von der Schreibhand nachgesehen). Über die Korrekturen und den Merge entscheidet Justus.
- Verbrauch: der eine Prüfer außerhalb der Runden (damit verbraucht), keine Fremdmodell-Anfrage, kein lokaler Lean-Bau. Dauer aus Git: Vergabe etwa 14:02 UTC (Angabe des Orchestrators), Commit 14:07:06 UTC, also etwa 5 Minuten.

## 29.11.2026 · Stufe 7, Runde 1 abgeschlossen, Runde 2 vergeben (Schreibhand, aus Git, Berichten und Meldung des Orchestrators)

**Runde 1: geliefert** (alles Erkundung, ohne Status nach Abschnitt 3)

| Auftrag | Zieldatei | Pull Request | erster Commit (UTC) | letzter Commit (UTC) | Merge (UTC) |
|---|---|---|---|---|---|
| S7-01 | `erkundung/s7-01-uebertragbarkeit.md`, Rechenbelege `erkundung/s7-01/` (4 Dateien) | 220 | `ea6115c` 14:07:52 | `b28f2f9` 14:14:59 | `5a63013` 14:15:17 |
| S7-02 | `erkundung/s7-02-restfall-m12.md`, Rechenbelege `erkundung/s7-02/` (4 Dateien) | 219 | `864ca3a` 14:10:19 | `4da7637` 14:13:52 | `384f6a9` 14:14:10 |
| S7-03 | `erkundung/s7-03-restfall-m12.md`, Rechenbelege `erkundung/s7-03/` (2 Dateien) | 218 | `d9dcbff` 14:09:59 | `6738aca` 14:11:42 | `49c031b` 14:11:56 |
| S7-04 | `erkundung/s7-04-gegenprobe.md`, Rechenbelege `erkundung/s7-04/` (4 Dateien) | 221 | `798c12e` 14:11:41 | `625bb52` 14:18:40 | `f225272` 14:18:56 |

- Von der Schreibhand am Diff nachgesehen: `git diff --stat 983e1ae f225272` zeigt 18 Dateien, alle unter `erkundung/`. Keine Datei unter `lean/`, keine Workflows, nichts unter `verfahren/`.
- **S7-04, Gegenprobe:** Der Bericht meldet nach Abschnitt 3 Gegenbeispiele zum Profil „4m vom Rang 1, m vom Rang 2“ bei Länge 5m, im Wortlaut (Abschnitt 1, Punkt 1): „Gegenbeispiel: ja. Es gibt öffentliche Verfahren der Länge 5m für ⟨3,2,m⟩, deren Formen α_t nicht das Profil ‚4m vom Rang 1, m vom Rang 2‘ haben.“ Erstes genanntes: `schemes/results/ZT/2x3x7_m35_ZT_v2.json` aus dronperminov/FastMatrixMultiplication (Commit `f70078cd`, MIT), als ⟨3,2,7⟩ gelesen 27 Formen vom Rang 1 und 8 vom Rang 2; beide Prüfprogramme nehmen die Projektfassung an. Weitere laut Bericht für m = 3, 6, 7, 10, 11, 13, 14, 15, 16. 369 Dateien gelesen, 252 von `pruefer/python` und `pruefer/rust` angenommen.
- **S7-04, Quellen und Lizenzen (11.3) laut Bericht:** Perminov (MIT), FMM-Lille (keine Lizenz angegeben) und solven-eu/matmulcatalog (Lacelle, keine Lizenzdatei) wurden außerhalb des Repos geladen (`erkundung/s7-04/holen.sh`). Ins Repo kamen nur Pfade, SHA-256 und Ergebnisse, keine fremden Verfahrensdateien und keine umgerechneten Dateien. Zehn Lille-Dateien mit Parametern blieben nach der strengeren Lesart der Sperre ohne Profil.
- **Befund des Orchestrators aus den Berichten, ohne Wertung:** S7-02 und S7-03 stimmen im Restfall und im ersten Bruch (G-05) überein und gehen bei der Schranke für K″ (G-10 bis G-13) auseinander.
- Verbrauch Runde 1: vier Subagenten, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 14:06 UTC (Angabe des Orchestrators), letzter Merge 14:18:56 UTC, also etwa 13 Minuten.

**Runde 2: vergeben** (Orchestrator, etwa 14:21 UTC; vier Subagenten, keine Fremdmodell-Anfrage, voneinander unabhängig, Pull Requests an `main`)

- S7-05, Frage 4 (Literatur): `erkundung/s7-05-literatur.md`
- S7-06, Nachrechnen der Zählung zu K″ aus S7-02 Abschnitt 4.3 gegen S7-03: `erkundung/s7-06-zaehlung-k2.md`
- S7-07, Einordnung der Gegenbeispiele aus S7-04: `erkundung/s7-07-einordnung-gegenbeispiel.md`
- S7-08, Nachrechnen des geänderten Kerns nach K″ für m = 12 und allgemeines k: `erkundung/s7-08-kern-nach-k2.md`
- Für Runde 3 vorgesehen: die Einschätzung `erkundung/s7-einschaetzung.md`.
- **Auslegung des Orchestrators:** S7-06 und S7-08 sind Nachrechnungen durch Subagenten innerhalb der Erkundung, keine Prüfung nach Abschnitt 5 und kein Prüfer. Sie setzen keinen Status. Der eine Prüfer der Stufe ist mit S7-P1 verbraucht.

## 29.11.2026 · Stufe 7, Runde 2 abgeschlossen, Runde 3 vergeben (Schreibhand, aus Git, Berichten und Meldung des Orchestrators)

**Runde 2: geliefert** (alles Erkundung, ohne Status nach Abschnitt 3)

| Auftrag | Zieldatei | Pull Request | erster Commit (UTC) | letzter Commit (UTC) | Merge (UTC) |
|---|---|---|---|---|---|
| S7-05 | `erkundung/s7-05-literatur.md`, Rechenbeleg `erkundung/s7-05/` (1 Datei) | 224 | `6686848` 14:23:12 | `5bb359f` 14:27:47 | `19c2885` 14:28:03 |
| S7-06 | `erkundung/s7-06-zaehlung-k2.md`, Rechenbelege `erkundung/s7-06/` (2 Dateien) | 222 | `2431f71` 14:22:26 | `5c6d465` 14:25:10 | `c7a7131` 14:25:37 |
| S7-07 | `erkundung/s7-07-einordnung-gegenbeispiel.md`, Rechenbelege `erkundung/s7-07/` (5 Dateien) | 225 | `e2c1250` 14:24:10 | `76b955e` 14:29:09 | `0c27c40` 14:29:25 |
| S7-08 | `erkundung/s7-08-kern-nach-k2.md`, Rechenbelege `erkundung/s7-08/` (6 Dateien) | 223 | `e5e2c59` 14:24:33 | `dfbf993` 14:26:58 | `3bba3fb` 14:27:26 |

- Von der Schreibhand am Diff nachgesehen: `git diff --stat d8a15e8 0c27c40` zeigt 18 Dateien, alle unter `erkundung/`. Keine Datei unter `lean/`, keine Workflows, nichts unter `verfahren/`.
- **S7-05, nicht ladbar** (Bericht Abschnitt 5, wörtlich): `mathnet.ru` / `www.mathnet.ru`: „HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)“, betroffen Burichenko 2024 (dm1804), Alekseev 2015 (cheb433), Alekseev–Smirnov 2013 (spm47), uzku1262; `geodesic.mathdoc.fr`: 403 vom Proxy, betroffen Burichenko 2024. Als offener Punkt für Justus in `STATUS.md` vermerkt (die Freigabeliste ändert nur er).
- **S7-07, Hinweis des Threads:** Die Prüfprogramme liegen unter `pruefer/`, nicht unter `verfahren/`. Der Auftrag des Orchestrators nannte „ein Prüfprogramm aus `verfahren/`“. Laut Orchestrator ein Fehler im Auftragstext, der auch S7-04 betrifft. Benutzt wurden in S7-04 und S7-07 `pruefer/python` und `pruefer/rust`. Hinweis der Schreibhand ohne Wertung: Derselbe Wortlaut „mit einem Prüfprogramm aus `verfahren/`“ steht in `PROTOKOLL.md` Abschnitt 3, Stufe 7, Frage 3.
- Verbrauch Runde 2: vier Subagenten, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 14:21 UTC (Angabe des Orchestrators), letzter Merge 14:29:25 UTC, also etwa 8 Minuten.

**Runde 3: vergeben** (Orchestrator, etwa 14:31 UTC; letzte Runde des Budgets; ein Subagent, keine Fremdmodell-Anfrage)

- S7-09 schreibt aus den acht Berichten S7-01 bis S7-08 die Einschätzung `erkundung/s7-einschaetzung.md` mit Empfehlung nach Abschnitt 3. Die Empfehlung ist nicht vorgegeben.
- Mit ihrer Lieferung ist das Fertig-Kriterium der Stufe erfüllt. Dann hält der Orchestrator an.

## 29.11.2026 · Stufe 7, Runde 3 und Abschluss der Stufe (Schreibhand, aus Git, Bericht und Meldung des Orchestrators)

**Runde 3: geliefert** (Erkundung, ohne Status nach Abschnitt 3)

- S7-09: `erkundung/s7-einschaetzung.md` (244 Zeilen), Rechenbelege `erkundung/s7-09/` (4 Dateien), Pull Request 226. Zwischen-Commits `7c88855` (14:31:30 UTC, Gerüst), `cdd38af` (14:35:24 UTC, Hilfsrechnungen), `1fc32f7` (14:38:55 UTC), Merge `55b3fba` (14:39:24 UTC). Von der Schreibhand am Diff nachgesehen: `git diff --stat e5edff8 55b3fba` zeigt 5 Dateien, alle unter `erkundung/`.
- Empfehlung im Wortlaut (Abschnitt 1): „**Angriff lohnt.**“, beschränkt auf m ≡ 2 modulo 5. Zielaussage (Abschnitt 5) im Wortlaut: „24k + 11 ≤ R_K(⟨3,2,5k+2⟩) für jeden Körper K und jedes k ≥ 1“, zuerst R(⟨3,2,12⟩) ≥ 59. Erstes neu zu beweisendes Glied laut Orchestrator: dim K″ + 3·dim J ≤ 3·dim K′ + dim f_0(N). Gegenprobe (Abschnitt 7): ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩, zuerst der Länge 58 für ⟨3,2,12⟩, in einem öffentlichen Katalog. Vorbehalte stehen in Abschnitt 4 der Datei, darunter wörtlich „Alles ist ungeprüft.“ Nichts davon hat einen Status.
- Verbrauch Runde 3: ein Subagent, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 14:31 UTC (Angabe des Orchestrators), Merge 14:39:24 UTC, also etwa 8 Minuten.

**Feststellung ohne Wertung: Pull Request 215 ist gemergt**

- Merge `dcde45b` um 14:39:45 UTC (Autor Konto Justus42, Committer GitHub). Über dieses Konto laufen alle Merges, auch die der Threads; wer den Merge ausgelöst hat, ist aus Git nicht erkennbar.
- Gemergt wurde der Kopf `c703418`, nicht `866ea29`. Seit dem Bericht n-08 kamen auf den Zweig `palomar-327-metadaten`: `86b7b9f` (Merge von `main`) und `25ec6fc` (14:13:43 UTC, Autor „Claude“, Betreff „Entwurf zu 3x2x7: Anmerkungen aus N-08 und einer Lesung durch Gemini eingearbeitet“), dann `fdc0b56` (Merge von `main`) und `c703418` (14:29:46 UTC, Autor „Claude“, Betreff „Entwurf zu 3x2x7: Index vereinheitlicht, Lean-Namen ausgeschrieben“).
- Der Merge bringt auf `main`: `lean/palomar327/formalization.yaml` (200 Zeilen), `ergebnisse/rang-327.md` (77 Zeilen), `README.md` (16 Zeilen geändert). Die yaml weicht in 53 Zeilen von der Fassung `866ea29` ab, die S7-P1 gelesen hat.
- Zusatz des Orchestrators im Wortlaut: „Der Orchestrator hat keinen Auftrag vergeben, PR 215 zu ändern oder zu mergen; die Commits 25ec6fc und c703418, die genannte Lesung durch Gemini und der Merge stammen nicht aus dem Projekt (vermutlich aus dem Chat außerhalb des Projekts, in dem der Entwurf entstand). Der Bericht n-08 bezieht sich auf 866ea29 und deckt die gemergte Fassung nicht.“
- Die Lesung durch Gemini ist im Projekt nicht vergeben und zählt nicht zum Verbrauch der Stufe.

**Abschluss Stufe 7**

- Das Fertig-Kriterium nach Abschnitt 3 ist erfüllt: Die Einschätzung `erkundung/s7-einschaetzung.md` liegt vor. Zugleich ist das Budget von drei Runden verbraucht.
- Verbrauch der Stufe: Literaturwache 1 Subagent, Runde 1 vier, Runde 2 vier, Runde 3 einer, dazu der eine Prüfer außerhalb der Runden (S7-P1), zusammen 11 Subagenten. Keine Fremdmodell-Anfrage aus dem Projekt. Dauer aus Git: Startnachricht 13:58:07 UTC bis Merge von S7-09 14:39:24 UTC, etwa 41 Minuten.
- Der Orchestrator hält an (Abschnitt 11.4: kein Beweisangriff, nicht über Stufe 7 hinaus) und berichtet Justus in fünf Sätzen.
- Offene Punkte für Justus: Entscheidung über einen Angriff nach der Einschätzung; Pull Request 215 gemergt ohne Prüfung der gemergten Fassung (Bericht n-08 deckt nur `866ea29`); gesperrte Domains `mathnet.ru`, `www.mathnet.ru`, `geodesic.mathdoc.fr`; Wortlaut „`verfahren/`“ gegen `pruefer/` in `PROTOKOLL.md` Abschnitt 3, Stufe 7, Frage 3.

## 29.11.2026 · Regeländerung durch Justus: Protokoll 0.10

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Zustimmung vom 29.11.2026, 15:56 MEZ („Gern“ zum Vorschlag mit Wegprüfung). Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Anlass:** Stufe 7 ist beendet. Die Einschätzung `erkundung/s7-einschaetzung.md` empfiehlt den Angriff auf die Restklasse m ≡ 2 modulo 5.

**Geändert in `PROTOKOLL.md`:**

- Kopf: Version 0.10
- Abschnitt 3, Stufenwechsel: Stufe 8 ist beschlossen und beginnt mit der Startnachricht von Justus, danach hält der Orchestrator an
- Abschnitt 3, Stufe 7: Pfad der Prüfprogramme berichtigt (`pruefer/` statt `verfahren/`)
- Abschnitt 3: neue Stufe 8. Ziel `24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)` für jeden Körper und jedes k ≥ 1, mit k = 1 als Gegenprobe. Tor nach Runde 2: die Dimensionsschranke (★) in Lean und ihre Probe an m = 7. Eine Wegprüfung der Strecke nach K″ durch GPT 6.2 Astra. Danach Bauplan, Gerüst und Beweise nach den Regeln von Stufe 6. Sammelzweig `stufe8`, `main` bleibt unter `lean/` unverändert, Merge nur mit Freigabe von Justus
- Abschnitt 6: Zeile der Budgettabelle zu Stufe 8. Die Fortschrittsregel aus Abschnitt 3 gilt auch für Stufe 8
- Abschnitt 11.1: Sammelzweig `stufe8`
- Abschnitt 11.4: Grenze jetzt Stufe 8. Der Orchestrator hält auch beim Fertig-Kriterium von Stufe 8 an

**Entscheidung von Justus zu Fremdmodellen:** Für die eine Wegprüfung in Stufe 8 ist die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ aufgehoben. Sonst bleibt sie. Angabe von Justus zu den Modellen: GPT 6.2 Astra ist das stärkere Modell für Mathematik, GPT 6.2 Sol das günstigere.

**Geändert in `CLAUDE.md`:** Regel 2 und 3 nennen Stufe 8 und den Sammelzweig `stufe8`. Abschnitt für den Orchestrator auf Stufe 8 gebracht.

**Geändert in `STATUS.md`:** Protokollversion, Stufe 8 beschlossen, vorgesehener Commit für den zweiten Eintrag bei Palomar.

**Nicht geändert:** Abschnitt 5. Status aller Behauptungen. README, `ergebnisse/`, alle Dateien unter `lean/` und alle Workflows.

**Nachgerechnet vom Chat außerhalb des Projekts** (kein Prüfurteil, ändert keinen Status): die Dimensionsschranke (★) aus Abschnitt 6 der Einschätzung von Hand, mit dem Ergebnis 3·13 − 3·7 + 3 = 21 für m = 7.

**Zu Pull Request 215 und 227:** Die Änderungen an `lean/palomar327/formalization.yaml` nach der Lesung N-08 und beide Merges kamen von Justus und dem Chat außerhalb des Projekts. Pull Request 227 hält in der Datei fest, dass N-08 die Fassung 866ea29 gelesen hat.

## 29.11.2026 · Start Stufe 8 (Schreibhand, aus der Meldung des Orchestrators)

- **Startnachricht von Justus**, 29.11.2026, 14:58:13 UTC (Zeitstempel des Projektchats; der Orchestrator nennt 14:58:12 UTC), im Wortlaut: „Ich bin Justus. Protokoll 0.10 steht auf main (Commit 186646d512c34a38cce2ad5920616886f1fcb9ac). Lies PROTOKOLL.md, CLAUDE.md, STATUS.md und LOG.md neu und bestätige mir die Version. Starte dann Stufe 8 nach Abschnitt 3: zuerst Literaturwache, dann Runde 1 mit dem Tor nach Runde 2. Die Wegprüfung geht an GPT 6.2 Astra. Unter lean/ änderst du auf main nichts. Halte an, wenn eine Abbruchregel greift, das Tor nicht erreicht ist oder das Fertig-Kriterium erfüllt ist, und berichte in fünf Sätzen.“
- Laut Orchestrator hat er `PROTOKOLL.md` und `CLAUDE.md` am Commit 186646d und `STATUS.md` und `LOG.md` auf `main` neu gelesen und Version 0.10 im Projektchat bestätigt. Von der Schreibhand nachgesehen: Der Kopf von `PROTOKOLL.md` bei 186646d nennt „Stand: 29.11.2026 · Version 0.10“.
- **Vergeben** (Orchestrator, etwa 15:02 UTC; genaue Zeiten folgen aus Git): S8-LW, Literaturwache nach Abschnitt 7, ein Subagent, Zieldatei `lit/WACHE.md`, Pull Request an `main`. Vor ihrem Ergebnis wird nichts anderes vergeben.
- **Vorgesehen für Runde 1** nach der Wache (noch nicht vergeben): (★) `kpp_dim_bound` in Lean; Bauplan `lean/prosa/s8_familie_bauplan.md`; unabhängige Nachrechnung für k = 2 ohne Sicht auf den Bauplan; Aussagen-Datei; dazu die eine Wegprüfung durch GPT 6.2 Astra über die Bridge, vom Orchestrator selbst gestellt. **Runde 2:** Anwendung und Probe zu (★) und der Aussagen-Abgleich.
- **Auslegungen des Orchestrators:**
  - (a) Den Sammelzweig `stufe8` legt nach Abschnitt 3 der Orchestrator an. Da er nicht selbst schreiben kann, lässt er das die Schreibhand vor Runde 1 tun. Das zählt er nicht als Auftrag der Runde.
  - (b) Justus' Satz „Unter lean/ änderst du auf main nichts“ liest er streng: Auch `lean/prosa/s8_familie_bauplan.md` und die Aussagen-Datei gehen an `stufe8`, nicht an `main`. Berichte und Dateien außerhalb von `lean/` und Workflows gehen an `main`.

## 29.11.2026 · Stufe 8: Literaturwache S8-LW geliefert (Schreibhand, aus Git und der Meldung des Orchestrators)

- Geliefert: `lit/WACHE.md` (114 Zeilen angehängt, keine andere Datei), Pull Request 228, Merge `1845fd9` (15:04:00 UTC, Eltern `b00e643` und `b0fc02b`). Zwischen-Commits auf Basis `186646d`: `4d0996a` (15:01:03 UTC, „arXiv und cs.CC“), `669d874` (15:01:18 UTC, „Repos mm325_proof, openai/math und Kataloge“), `9faa491` (15:02:24 UTC, „FMM-Lille und Register Palomar“), `b0fc02b` (15:03:34 UTC, „weitere Quellen und Zusammenfassung“).
- Ergebnis laut Bericht (Meldung des Orchestrators): nichts, was Abbruchregel 3 berührt, soweit die erreichbaren Quellen reichen; FMM-Lille führt 2x3x12 weiter mit 60; ECCC nicht gesichtet; `www.palomar-registry.org` weiter 403.
- Orchestrator: kein Anlass für Abbruchregel 3.
- Verbrauch: ein Subagent, keine Fremdmodell-Anfrage. Dauer aus Git: erster Zwischen-Commit 15:01:03 UTC bis Merge 15:04:00 UTC, etwa 3 Minuten. Hinweis ohne Wertung: Der erste Zwischen-Commit liegt vor der vom Orchestrator genannten Vergabezeit „etwa 15:02 UTC“.
- Danach: Auftrag an die Schreibhand, den Sammelzweig `stufe8` aus `main` anzulegen und in die Workflows aufzunehmen (Auslegung (a) des Orchestrators, kein Auftrag der Runde).

## 29.11.2026 · Stufe 8: Anfragetext der Wegprüfung zusammengestellt (Schreibhand, Auftrag des Orchestrators)

- Datei `erkundung/s8-wegpruefung/auftrag.md` auf `main`: Kopf im Wortlaut des Orchestrators, dann wörtliche Auszüge nach Zeilenbereichen, je mit einer Zeile, die nur Datei und Zeilenbereich nennt. Teil A: `lean/prosa/s5_327_kette.md` Zeilen 32–106, 126–133, 165–180, 239–489, 571–590, 605–699; `lean/prosa/s6_327_bauplan.md` Zeilen 63–144; `erkundung/s7-02-restfall-m12.md` Zeilen 24–47. Teil B: `erkundung/s7-02-restfall-m12.md` Zeilen 130–207. Teil C: `erkundung/s7-08-kern-nach-k2.md` Zeilen 27–220. Stand der Quellen: Blobs `4c96c29c`, `63632cf7`, `1391b1da`, `ac81b943`, von der Schreibhand nachgesehen.
- **Auslegung des Orchestrators:** „Erwünschtes Ergebnis und Vorgeschichte werden nicht mitgegeben“ (Abschnitt 3, Stufe 8) wird streng gelesen, deshalb Auszüge statt ganzer Dateien. Aus S7-08 bleiben Kopf, „Antwort in Kürze“, „Was offen bleibt“ und „Verbrauch“ weg.

## 29.11.2026 · Stufe 8, Runde 1 vergeben (Schreibhand, aus der Meldung des Orchestrators)

- **Sammelzweig `stufe8`** von der Schreibhand im Auftrag des Orchestrators angelegt (Auslegung (a), kein Auftrag der Runde): aus `main` bei `49cfdf8`, Kopf `678d592` (15:05:20 UTC). Einzige Änderung: `stufe8` in der Liste `push: branches` von `.github/workflows/lean-project.yml`, `zweitlauf.yml`, `comparator.yml` und `zweitlauf-b016.yml`, dazu eine Kommentarzeile in `zweitlauf.yml`. Direkt auf `stufe8` gepusht, ohne Pull Request. Nichts unter `lean/`. Läufe auf `678d592` (15:05:24 UTC angelaufen): Bau 46276410032, Zweitlauf 46276410115, Comparator 46276410061, Zweitlauf B-016 46276410179; Ergebnis folgt.
- **Vergeben** (Orchestrator, etwa 15:06 UTC): vier Subagenten, voneinander unabhängig.
  - S8-01, Tor Punkt 1: `kpp_dim_bound` (★) als Lean-Satz im Wortlaut von Abschnitt 6 der Einschätzung, neue Lean-Datei, Pull Request an `stufe8`.
  - S8-02, Tor Punkt 4: Bauplan `lean/prosa/s8_familie_bauplan.md`, Pull Request an `stufe8`.
  - S8-03, Tor Punkt 4: unabhängige Nachrechnung für k = 2 ohne Sicht auf den Bauplan, `erkundung/s8-03-nachrechnung-k2.md`, Pull Request an `main`. Liest von der Einschätzung nur Abschnitt 5, nicht S7-01 bis S7-08, nicht `stufe8`.
  - S8-04, Tor Punkt 5 (erster Teil): Aussagen-Datei mit `lower_bound_family` nach dem Muster von `Challenge327.lean`, Pull Request an `stufe8`.
- **Fremdmodell, Anfrage 1 der Stufe (Wegprüfung):** gestellt vom Orchestrator um 15:07 UTC an `openai/gpt-6.2-astra` über die Bridge, Denkstufe high, als Batch, Kennung `openrouter:batch-1795964827-6t98ikQspragsB2HPdwT`. Eingabe allein `erkundung/s8-wegpruefung/auftrag.md` am Commit `16c7aa3` (laut Bridge 81.864 Zeichen eingelesen; die Schreibhand zählt mit Python 81.722 Zeichen), kein weiterer Text, keine weiteren Dateien.
- **Auslegungen des Orchestrators:** Die Verweise in den wörtlichen Auszügen (S7-Nummern, Markierungen, Tabelle „trägt/entfällt“, Verweis auf `pruefvermerke/B-033.md`) bleiben stehen, weil das Protokoll diese Texte als Gegenstand nennt und sie nicht umgeschrieben werden sollen. Batch statt Sofortanfrage nach 5.5 (Kosten); die Antwort kann nach dem Ende von Runde 1 eintreffen, die Anfrage selbst liegt in Runde 1.
- **Vorgesehen für Runde 2:** Anwendung von (★) auf skalierte Verfahren und Probe `finrank K (Kpp alg) = 21` (Tor Punkt 2), Aussagen-Abgleich (ein Prüfer, GPT 6.2 Sol), vorher Durchsicht des Projektgedächtnisses durch die Schreibhand.

## 29.11.2026 · Stufe 8, Runde 1: Antwort der Wegprüfung abgelegt (Schreibhand, aus der Datei und der Meldung des Orchestrators)

- Datei `erkundung/s8-wegpruefung/openrouter/antwort.md` unverändert vom Zweig `s8-wegpruefung-antwort` (Commit `827380c`, von der Bridge abgelegt, 15:19:11 UTC) nach `main` übernommen. Blob gleich.
- Angaben laut Kopf der Datei und Meldung des Orchestrators: Modell `openai/gpt-6.2-astra`, Betreiber OpenAI (laut OpenRouter), Denkstufe high, Batch `openrouter:batch-1795964827-6t98ikQspragsB2HPdwT`, abgegeben 15:07 UTC, fertig 15:12 UTC (im Kopf der Datei als 16:07 und 16:12 in MEZ), Tokens 38.241 Eingabe und 6.803 Ausgabe (davon Denken 4.265), Kosten laut OpenRouter 0,29 US-$, finish_reason stop. Die Datei hat nach Zählung der Schreibhand 7.950 Zeichen samt Kopf; der Orchestrator nennt 7.319 Zeichen.
- Befund, erster Satz im Wortlaut: „In der Schlusskette von (A36) in Lage (L) bis zum Widerspruch finde ich keinen Schritt, der nicht folgt.“
- Befund, Schlusssatz im Wortlaut: „Für die gefragte Implikation blieb kein Schritt wegen einer fehlenden Definition oder eines fehlenden Glieds in Teil A unprüfbar. Die erwähnten Lean-Dateien und Zufallsrechnungen werden dafür nicht gebraucht.“ (Hervorhebungen der Datei weggelassen.)
- Die Antwort nennt am Ende „Zwei Abgrenzungen außerhalb des Widerspruchsschlusses“: zu C 4.5 („Der dritte Punkt zeigt, dass der Ersatz genau den Raum V_0 braucht“) und zu C 5 („die Bijektion K′ → K″|_Y in K-37 ginge verloren“).
- **Feststellung des Orchestrators:** Die Antwort nennt keine bestimmte Stelle, an der ein Schritt nicht folgt; nach Abschnitt 3 ist damit keine Lücke gemeldet, kein Status ändert sich, und das ersetzt keinen Lean-Beweis. Die beiden „Abgrenzungen“ am Ende der Antwort (Notwendigkeit von V_0 in C 4.5, Bijektion bei Spielraum in C 5) liegen laut Antwort außerhalb des Widerspruchsschlusses; der Orchestrator gibt sie als Hinweis an den Bauplan weiter, nicht als Lücke.
- Verbrauch: Fremdmodell-Anfrage 1 von höchstens 3 der Stufe.

## 29.11.2026 · Stufe 8, Runde 1 abgeschlossen, Runde 2 vergeben (Schreibhand, aus Git, Job-Logs und der Meldung des Orchestrators)

**Läufe auf dem Kopf von `stufe8` beim Anlegen (`678d592`)**, von der Schreibhand im Log gelesen:

- Bau `lean-project.yml` 46276410032, Job 141388539565: success, „Build completed successfully (4347 jobs)“, „SORRY: 0 declaration(s) …“ und „SORRY: 0 'sorry' token(s) …“, INTENDED 2 (Challenge.lean, Challenge327.lean), „TOTAL: STANDARD=98“, SKELETON 0 mit sorryAx von 32, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“, „shared definitions and imports identical“.
- Comparator 46276410061, Job 141388538711: success. „COMPARATOR-SUMMARY|444|MatMulRank.Challenge|MatMulRank.Solution|OK“ und „COMPARATOR-SUMMARY|327|MatMulRank.Challenge327|MatMulRank.Solution327|OK“; Lauf A und B je „Your solution is okay!“ mit NanoDa und Leans Kern; con-ron „accepted 27008 declarations“ (444) und „accepted 21783 declarations“ (327); Kontrolle ohne `Classical.choice` je „Illegal axiom detected“, exit=1. sha256 von `Challenge327.lean` `30ce257a…7649da`, unverändert.
- Zweitlauf B-016 46276410179: success (Log nicht gelesen).
- Zweitlauf 46276410115: lief bei Redaktionsschluss noch (Schritt `leanchecker --fresh` für Solution327); Ergebnis folgt.

**Runde 1: geliefert**

| Auftrag | Zieldatei | Ziel | Pull Request | Commits (UTC) | Merge (UTC) |
|---|---|---|---|---|---|
| S8-04 | `lean/MatMulRank/ChallengeFamily.lean`, dazu `.github/scripts/lean_report.py` | `stufe8` | 229 | `7491bb0` 15:07:58 | `a1fac2e` 15:12:26 |
| S8-03 | `erkundung/s8-03-nachrechnung-k2.md`, Rechenbelege `erkundung/s8-03/` (2 Dateien) | `main` | 231 | `8399ccd` 15:10:07, `7a304a7` 15:13:40, `04f0550` 15:13:47 | `1341991` 15:14:05 |
| S8-02 | `lean/prosa/s8_familie_bauplan.md` | `stufe8` | 232 | `26e8b15` 15:14:03, `8546f5a` 15:16:59 | `61f787c` 15:17:16 |
| S8-01 | `lean/YangBounds/S8KppDimBound.lean` (neu), je eine Zeile in `lean/YangBounds.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py` | `stufe8` | 230 | `8935cc2` 15:08:35, `218394e` 15:23:04 | nicht gemergt |

- Von der Schreibhand nachgesehen: Auf `main` ist seit `49cfdf8` nichts unter `lean/` und `.github/` geändert. PR 230 setzt auf `678d592` auf und ändert genau die vier genannten Dateien (209 Zeilen hinzu).
- **S8-01** laut Orchestrator: Lauf im Pull Request 46278121570 grün; Axiom-Zeile laut Thread „AXIOM-RESULT|YangBounds.S8.kpp_dim_bound|propext, Classical.choice, Quot.sound“; Wortlaut unverändert, Namensraum `YangBounds.S8`; keine Lücke gemeldet. Den Merge hat das Berechtigungssystem der Umgebung des Threads abgelehnt, im Wortlaut: „Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Destructive or Unwanted Actions].“ Der Befehl hat GitHub nicht erreicht. Nach 11.2 hat der Orchestrator Justus um 15:28 UTC im Projektchat einmal um den Merge von PR 230 gebeten. Er lässt den Merge von keinem anderen Thread ausführen.
- **Befunde laut Orchestrator:** S8-02 Bauplan mit 25 Aussagen, Empfehlung gegen ein Zwischenziel k = 2, keine Lücke gemeldet. S8-03 derselbe eine Restfall, alle elf Glieder folgen dort, keine Lücke gemeldet, Offenlegung zu vier mitgesehenen Zeilen aus Abschnitt 8.1 der Einschätzung. S8-04 Aussagen-Datei.
- **Gesperrte Domains** laut S8-01: `releases.lean-lang.org`, `lakecache.blob.core.windows.net` (403); laut S8-04 auch der Abruf von elan über `github.com/leanprover/elan/releases/latest` (403). Als offener Punkt für Justus in `STATUS.md`.
- **Fortschritt nach der Regel der Stufe** (Orchestrator): Punkte 4 und 5 (Datei) liegen neu auf `stufe8`; Punkt 1 liegt erst im Pull Request.
- **Entscheidung:** kein Zwischenziel k = 2 (Empfehlung des Bauplans).
- Verbrauch Runde 1: vier Subagenten (S8-01 bis S8-04), eine Fremdmodell-Anfrage (Wegprüfung, Astra). Dauer aus Git: Vergabe etwa 15:06 UTC (Angabe des Orchestrators), letzter Commit 15:23:04 UTC, letzter Merge 15:17:16 UTC, also etwa 17 Minuten bis zum letzten Commit.

**Runde 2: vergeben** (Orchestrator, etwa 15:28 UTC; zwei Subagenten und eine Fremdmodell-Anfrage)

- S8-05, Tor Punkt 2: Anwendung von (★) auf skalierte Verfahren und Probe `finrank K (Kpp alg) = 21` ohne `shape_e3`/`shape_e2`; baut auf dem Kopf von PR 230 auf, Pull Request an `stufe8`, Merge erst nach PR 230.
- S8-06, Prüfer, Aussagen-Abgleich von `MatMulRank.lower_bound_family`. Positivliste: `CLAUDE.md`, `PROTOKOLL.md` Abschnitt 5, `lean/MatMulRank/ChallengeFamily.lean` und `lean/MatMulRank/Challenge327.lean` am Commit `a1fac2e`, Log des Jobs 141390674979 (Lauf 46277096118). Zieldatei `erkundung/s8-06-aussagen-abgleich.md`, Pull Request an `main`. Vergeben nach der Meldung „sauber“ der Schreibhand von 15:19 UTC zur Durchsicht des Projektgedächtnisses.
- Fremdmodell, Anfrage 2 der Stufe (Aussagen-Abgleich des Endsatzes): `openai/gpt-6.2-sol`, high, Batch, 15:28 UTC, Kennung `openrouter:batch-1795966126-wye5N8Ohira8d0qDxLpZ`. Eingabe allein `lean/MatMulRank/ChallengeFamily.lean` am Commit `a1fac2e` (4.408 Zeichen) und der Auftragstext mit der Wortaussage. Die Antwort legt der Orchestrator erst im Repo ab, wenn der Prüfer S8-06 geliefert hat.
- **Auslegungen des Orchestrators:** Runde 2 beginnt, obwohl der Merge von PR 230 aussteht; die Lieferung von Runde 1 liegt vor, und das Tor verlangt die Punkte 1 und 2 erst am Ende von Runde 2 auf `stufe8`. Der Aussagen-Abgleich läuft jetzt an der Aussagen-Datei („sobald die Aussagen-Datei steht“, wie in Stufe 6).

## 29.11.2026 · Stufe 8, Runde 2: Prüfer S8-06 und Antwort von GPT 6.2 Sol zum Aussagen-Abgleich (Schreibhand, aus Git, Bericht und Meldung des Orchestrators)

- **S8-06 (Prüfer) geliefert:** `erkundung/s8-06-aussagen-abgleich.md` (164 Zeilen), Commit `365dded` (15:30:35 UTC, Basis `cd6a92f`), Pull Request 233, Merge `0ae4ee0` (15:30:49 UTC). Urteil (Abschnitt 6) im Wortlaut: „**bestätigt.** Der Lean-Satz `MatMulRank.lower_bound_family` in `lean/MatMulRank/ChallengeFamily.lean` am Commit `a1fac2ef662b52809efb2211d2ccf8635d86fe43` ist die Aussage ‚Für jeden Körper K und jede natürliche Zahl k ≥ 1 ist der Tensorrang der Matrixmultiplikation ⟨3,2,5k+2⟩ über K mindestens 24k + 11‘ (Format, Körper und Zahl stimmen). Den Status setzt der Orchestrator.“
- Offenlegung im Bericht (Abschnitt 0): eingeblendet waren der Index `MEMORY.md` und die Einzeleinträge `aussagen-abgleich-n3` und `gemini-bridge`; „Keiner dieser Einträge enthält ein Urteil zu der hier geprüften Aussage. Ich habe nichts daraus benutzt und nichts ins Projektgedächtnis geschrieben.“ Abschnitt 5 nennt den Index, „der erwähnt, dass für den Endsatz von Stufe 8 auch ein Fremdmodell einen Aussagen-Abgleich machen soll, ohne ein Ergebnis zu nennen“. Nachsicht der Schreibhand zu 5.4 auf Bitte des Orchestrators: siehe Meldung an ihn; der Eintrag `aussagen-abgleich-n3` enthält nur Hinweise zur Bridge und zum lokalen Lean-Bau (Wortlaut in der Meldung), kein Urteil und kein erwünschtes Ergebnis zu `lower_bound_family`.
- **Fremdmodell, Anfrage 2 der Stufe:** Antwort von `openai/gpt-6.2-sol` vom Zweig `s8-abgleich-antwort` (Commit `eadc006`, 15:31:10 UTC) unverändert nach `main` übernommen: `erkundung/s8-abgleich/openrouter/antwort-sol.md`. Laut Orchestrator: high, Batch, abgegeben 15:28 UTC, fertig 15:29 UTC, Tokens 1.950 Eingabe und 1.747 Ausgabe, 0,01 US-$, finish_reason stop. Schlusszeile im Wortlaut: „Abgleich: stimmt überein“. Laut Orchestrator erst nach der Meldung des Prüfers abgeholt (15:31 UTC); der Prüfer hat sie nicht gesehen, Sol kannte kein Urteil. Nach Git liegt der Merge des Prüferberichts (15:30:49 UTC) vor dem Commit der Antwort (15:31:10 UTC).
- **Feststellung des Orchestrators:** Punkt 5 des Tors (Aussagen-Datei und Abgleich durch einen Prüfer und ein Fremdmodell) liegt damit vor, vorbehaltlich der Nachsicht der Schreibhand zu 5.4. Kein Status ändert sich; den Status geprüft erhält nur der Endsatz nach 5.1 am Ende.
- Dauer S8-06 aus Git: Vergabe etwa 15:28 UTC (Angabe des Orchestrators), Commit 15:30:35 UTC, etwa 3 Minuten.
- **Zweitlauf 46276410115 auf `stufe8` (`678d592`), Job 141388539493:** success, angelaufen 15:05:24 UTC, fertig 15:26:33 UTC. „Build completed successfully (4347 jobs)“; „L4C-SUMMARY|checked=61|ok=61|failed=0“; „L4C-FRESH|YangBounds.Transponiert444|exit=0“ und „L4C-FRESH|MatMulRank.Solution327|exit=0“; `#print axioms` für alle sieben genannten Sätze (444 und 327) je „[propext, Classical.choice, Quot.sound]“. Damit sind alle vier Läufe auf dem Sammelzweig grün.
- **Entscheidung des Orchestrators (15:32 UTC), im Wortlaut:** „Die Prüfung S8-06 ist nach 5.4 gültig (kein Urteil zur selben Behauptung gesehen, kein erwünschtes Ergebnis; die eingeblendeten Einträge sind offengelegt). Punkt 5 des Tors liegt vor. Offen für das Tor ist nur noch Punkt 1 auf `stufe8` (Merge von PR 230 durch Justus) und Punkt 2 (S8-05).“

### Stufe 8, Runde 1 nachgetragen und Runde 2 abgeschlossen (29.11.2026, Schreibhand)

- **Pull Request 230 (S8-01) gemergt von Justus:** Merge `3b3a472` auf `stufe8`, 15:52:59 UTC (Git), Eltern `61f787c` und `218394e`. Laut Orchestrator schrieb Justus um 15:53:22 UTC im Projektchat: „Merge 230 erfolgt“. Geändert: `lean/YangBounds/S8KppDimBound.lean` (neu, 201 Zeilen), `lean/Axioms.lean`, `lean/YangBounds.lean`, `.github/scripts/lean_report.py`.
- Bau `lean-project.yml` 46280884915 auf `3b3a472`, Job 141402547537: success. „Build completed successfully (4351 jobs)“, „SORRY: 0 declaration(s) …“ und „SORRY: 0 'sorry' token(s) …“, INTENDED 3 (Challenge.lean, Challenge327.lean, ChallengeFamily.lean), „AXIOM-RESULT|YangBounds.S8.kpp_dim_bound|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=99“, SKELETON 0 mit sorryAx von 32, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“, „shared definitions and imports identical“. STATUS Punkt 12 erledigt.
- **S8-05 geliefert:** Commit `e9b811b` (15:34:08 UTC), Pull Request 234, Merge `be51e26` auf `stufe8` (15:56:55 UTC nach Git; der Orchestrator nennt 15:56:58). Neu `lean/YangBounds/S8KppAnwendung.lean` (103 Zeilen) mit `f0N`, `kpp_dim_bound_alg` (F-02, Bauplan-Wortlaut) und `kpp_finrank_eq_21`; dazu `lean/Axioms.lean`, `lean/YangBounds.lean`, `.github/scripts/lean_report.py`. Dauer aus Git: Vergabe etwa 15:28 UTC (Angabe des Orchestrators), Commit 15:34:08 UTC, etwa 6 Minuten.
- Bau `lean-project.yml` 46281236084 auf `be51e26`, Job 141403658824: success. „Build completed successfully (4353 jobs)“, SORRY 0 und 0, INTENDED 3, „AXIOM-RESULT|…“ für `YangBounds.S8.kpp_dim_bound`, `YangBounds.S8.kpp_dim_bound_alg` und `YangBounds.S8.kpp_finrank_eq_21` je „propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=101“, SKELETON 0 mit sorryAx von 32, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“. Die Berichtzeile zu `kpp_finrank_eq_21` lautet „Stage 8, check dim K'' = 21 for <3,2,7>, length 34, without shape_e3/shape_e2“. Den Beleg „ohne shape_e3/shape_e2“ über Importe und Abhängigkeitshülle hat die Schreibhand nicht selbst nachgesehen; er steht laut Orchestrator im Thread.
- Auf `main` ist unter `lean/` und `.github/workflows/` seit `49cfdf8` nichts geändert (git diff leer).
- Keine Lücke gemeldet. S8-06 und Sol siehe oben.
- **Verbrauch Runde 2** (Angabe des Orchestrators): zwei Subagenten (S8-05, S8-06), eine Fremdmodell-Anfrage (Sol, Anfrage 2 der Stufe). Dauer aus Git: Vergabe etwa 15:28 UTC bis Merge `be51e26` 15:56:55 UTC, etwa 29 Minuten.
- **Feststellung des Orchestrators zum Tor nach Runde 2, im Wortlaut:** „Punkt 1 und Punkt 2 liegen ohne `sorry` auf `stufe8` (grüner Lauf, kein `sorryAx`), Punkt 3 (Wegprüfung) nennt keine Stelle, Punkt 4 (Bauplan und unabhängige Nachrechnung k = 2) und Punkt 5 (Aussagen-Datei und Abgleich) liegen vor, keine Lücke ist gemeldet oder bestätigt. Das Tor ist erreicht, die Stufe läuft weiter. Fortschritt nach der Regel der Stufe in Runde 1 und Runde 2 je gegeben (Punkte 4, 5 bzw. 1, 2 neu auf `stufe8`).“

### Stufe 8, Runde 3 vergeben (29.11.2026, etwa 16:04 UTC, Schreibhand)

- Ein Subagent: **S8-07**, Gerüst aller Aussagen F-01 bis F-25 des Bauplans in Lean, 17 mit `sorry`, Endsatz und Gegenprobe k = 1 ohne eigenes `sorry` zusammengesetzt, Bericht `lean/prosa/s8_07_geruest.md`, Pull Request an `stufe8`.
- Vorgesehen danach laut Orchestrator nach dem Bauplan: Runde 4 Strecke nach K″, Runde 5 Restfall und V_0, Runde 6 Rahmen.

### Stufe 8, Runde 3 abgeschlossen und Runde 4 vergeben (29.11.2026, Schreibhand)

- **S8-07 geliefert:** Commits `d53fa9e` (16:11:52 UTC, Gerüst) und `0c6d961` (16:15:33 UTC, Bericht), Pull Request 235, Merge `25c9464` auf `stufe8` (16:19:15 UTC nach Git). Bericht `lean/prosa/s8_07_geruest.md` (462 Zeilen). Neu: 14 Dateien unter `lean/YangBounds/` (`FamBasics`, `FamBrent`, `FamDefs`, `FamDelta`, `FamEndsatz`, `FamFrame`, `FamG4`, `FamGM`, `FamKern`, `FamLocal`, `FamOperators`, `FamRestfall`, `FamSatzG`, `FamV0`), 2 unter `lean/MatMulRank/` (`SolutionFamily.lean`, `FamilyCheck.lean`); geändert `lean/Axioms.lean`, `lean/YangBounds.lean`, `.github/scripts/lean_report.py`. 20 Dateien, 1389 Zeilen dazu, 3 weg. Dauer aus Git: Vergabe etwa 16:04 UTC (Angabe des Orchestrators), erster Commit 16:11:52 UTC, etwa 8 Minuten; Merge 16:19:15 UTC.
- Bau `lean-project.yml` 46283342126 auf `25c9464`, Job 141410273761: success, von der Schreibhand im Log nachgesehen. „Build completed successfully (4385 jobs)“; „SORRY: 17 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 17 'sorry' token(s) in the sources outside comments“, alle in den 13 Dateien `Fam*.lean` außer `FamDefs`, `FamKern` und `FamEndsatz`; INTENDED 3 unverändert. „TOTAL: SORRY=22, STANDARD=102“. „SKELETON <3,2,5k+2> (F-01 to F-25): 22 with sorryAx, 3 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25“; ohne `sorryAx`: F-01 `YangBounds.S8.kpp_dim_bound`, F-02 `YangBounds.S8.kpp_dim_bound_alg`, F-08 `YangBounds.Fam.frame_gen`. F-23 `YangBounds.Fam.lower_bound_family`, F-24 `MatMulRank.lower_bound_family` und F-25 `MatMulRank.lower_bound_family_check_k_one` je „propext, sorryAx, Classical.choice, Quot.sound“. Unverändert: SKELETON <3,2,7> 0 mit sorryAx von 32, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“, die Sätze zu 444 und `kpp_finrank_eq_21` je nur Standard-Axiome, „shared definitions and imports identical“.
- Laut Bericht: 17 Aussagen mit `sorry` (F-03 bis F-07, F-09 bis F-19, F-21), Endsatz und Gegenprobe k = 1 ohne eigenes `sorry`; Wortlaut nur Form (Abschnitt 3 des Berichts, A1 bis A9), keine Lücke gemeldet.
- **Verbrauch Runde 3** (Angabe des Orchestrators): ein Subagent, keine Fremdmodell-Anfrage. Dauer aus Git: etwa 16:04 bis 16:19:15 UTC, etwa 15 Minuten. Fortschritt nach der Regel der Stufe laut Orchestrator: Gerüst neu auf `stufe8` bei grünem Lauf.
- Auf `main` ist unter `lean/` und `.github/workflows/` seit `49cfdf8` weiterhin nichts geändert.
- **Runde 4 vergeben**, etwa 16:26 UTC, fünf Subagenten, je eine eigene Lean-Datei, voneinander unabhängig (jeder darf die Aussagen des Gerüsts benutzen), Pull Requests an `stufe8`: S8-08 F-13, F-14, F-15 in `FamGM.lean`; S8-09 F-16 in `FamSatzG.lean`; S8-10 F-17 in `FamG4.lean`; S8-11 F-18 in `FamOperators.lean`; S8-12 F-19 in `FamLocal.lean`.
- **Auslegungen des Orchestrators, im Wortlaut:** „(a) ‚zuerst die Strecke nach K″‘ streng gelesen, deshalb F-07 (`FamDelta.lean`) erst in Runde 5 mit Restfall und V_0, der Rahmen (F-21) in Runde 6. (b) Kein Beweisauftrag ändert selbst den Wortlaut seiner Aussage oder eine fremde Datei; verlangt ein Beweis eine Änderung, meldet der Thread sie, und der Orchestrator entscheidet und vergibt das Nachziehen.“
- Berichtigung der Schreibhand zum Eintrag oben: Die 17 `sorry` liegen in 11 Dateien (alle 14 `Fam*.lean` außer `FamDefs`, `FamKern` und `FamEndsatz`), nicht in 13.

### Stufe 8, Runde 4 abgeschlossen und Runde 5 vergeben (29.11.2026, Schreibhand)

- **Geliefert und auf `stufe8` gemergt** (Zeiten aus Git, UTC; jeder Merge ändert nur die eigene Lean-Datei, von der Schreibhand mit `git diff` gegen den ersten Elternteil nachgesehen):
  - S8-10: Commit `a7c11ef` (16:26:03), Pull Request 238, Merge `cc31af2` (16:30:02), F-17 in `lean/YangBounds/FamG4.lean` (+56 −3).
  - S8-09: Commits `c988d1e` (16:26:22) und `eb88cb5` (16:30:43, `stufe8` nachgezogen), Pull Request 239, Merge `d87817e` (16:34:24), F-16 in `FamSatzG.lean` (+227 −4).
  - S8-08: Commits `a1d5d43` (16:26:55) und `2617962` (16:31:00, nachgezogen), Pull Request 240, Merge `b9cb987` (16:35:01), F-13, F-14, F-15 in `FamGM.lean` (+110 −6).
  - S8-12: Commits `e846bba` (16:25:53), `7e51ff0` (16:30:12), `10a6bbe` (16:34:09) und zwei Merges von `stufe8`, Pull Request 237, Merge `ee64758` (16:41:32), F-19 in `FamLocal.lean` (+209 −2).
  - S8-11: Commits `6d5a519` (16:25:27), `e3a1f81` (16:30:06) und drei Merges von `stufe8`, Pull Request 236, Merge `3122fa8` (16:46:06), F-18 in `FamOperators.lean` (+120 −1).
- Laut Orchestrator keine Wortlautänderung und keine Lücke gemeldet.
- Bau `lean-project.yml` 46285854653 auf `3122fa8`, Job 141418194043: success, von der Schreibhand im Log nachgesehen. „Build completed successfully (4385 jobs)“; „SORRY: 10 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 10 'sorry' token(s) in the sources outside comments“; INTENDED 3 unverändert; „TOTAL: SORRY=22, STANDARD=102“; „SKELETON <3,2,5k+2> (F-01 to F-25): 22 with sorryAx, 3 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25“ (ohne `sorryAx` weiter F-01, F-02, F-08; F-13 bis F-19 je „SORRY“ im Axiom-Bericht); SKELETON <3,2,7> 0 von 32 mit sorryAx, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“, „shared definitions and imports identical“.
- **Feststellung des Orchestrators zur Fortschrittsregel, im Wortlaut:** „Die sieben Aussagen F-13 bis F-19 haben kein eigenes `sorry` mehr, zeigen im Axiom-Bericht aber weiter `sorryAx`, weil sie an offenen Aussagen hängen. ‚Neu vollständig bewiesen‘ im Sinn der Regel (kein `sorryAx` im Bericht) ist in Runde 4 deshalb keine Aussage, und eine Lücke wurde weder gemeldet noch geschlossen. Runde 4 zählt nach der strengen Lesart als Runde ohne Fortschritt, Zähler 1 von 3. Die Stufe läuft weiter.“
- **Verbrauch Runde 4** (Angabe des Orchestrators): fünf Subagenten, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 16:26 UTC (Angabe des Orchestrators) bis Merge `3122fa8` 16:46:06 UTC, etwa 20 Minuten.
- Feststellung ohne Wertung: Die ersten Commits der fünf Aufträge liegen zwischen 16:25:27 und 16:26:55 UTC, also vor oder an der genannten Vergabezeit „etwa 16:26 UTC“ und 6 bis 8 Minuten nach dem Merge der Basis `25c9464` (16:19:15 UTC).
- Auf `main` ist unter `lean/` und `.github/workflows/` seit `49cfdf8` weiterhin nichts geändert.
- **Runde 5 vergeben**, etwa 16:55 UTC, fünf Subagenten, je eine eigene Lean-Datei, Pull Requests an `stufe8`: S8-13 F-07 in `FamDelta.lean`; S8-14 F-09, F-10 in `FamRestfall.lean`; S8-15 F-11, F-12 in `FamV0.lean`; S8-16 F-03, F-04 in `FamBasics.lean`; S8-17 F-05, F-06 in `FamBrent.lean`. Für Runde 6 laut Orchestrator vorgesehen: F-21 in `FamFrame.lean` (Rahmen, „zuletzt“ streng gelesen), danach der Schlusslauf.

### Stufe 8, Runde 5 abgeschlossen und Runde 6 vergeben (29.11.2026, Schreibhand)

- **Geliefert und auf `stufe8` gemergt** (Zeiten aus Git, UTC; jeder Merge ändert nur die eigene Lean-Datei, von der Schreibhand mit `git diff` gegen den ersten Elternteil nachgesehen):
  - S8-13: Commit `95b9f79` (16:54:40), Pull Request 241, Merge `cd31810` (16:58:24), F-07 in `lean/YangBounds/FamDelta.lean` (+57 −3).
  - S8-14: Commit `4c4923c` (16:54:58) und ein Merge von `stufe8`, Pull Request 242, Merge `f85872d` (17:02:23), F-09, F-10 in `FamRestfall.lean` (+39 −2).
  - S8-17: Commit `407f975` (16:58:26) und ein Merge von `stufe8`, Pull Request 245, Merge `2b6822a` (17:06:50), F-05, F-06 in `FamBrent.lean` (+201 −2).
  - S8-15: Commits `a76ccaa` (16:57:21), `2b2725f` (17:00:53) und ein Merge von `stufe8`, Pull Request 244, Merge `2751f99` (17:08:08), F-11, F-12 in `FamV0.lean` (+157 −4).
  - S8-16: Commit `662b603` (16:56:29) und drei Nachzüge von `stufe8`, Pull Request 243, Merge `880c213` (17:13:53), F-03, F-04 in `FamBasics.lean` (+209 −5).
- Laut Orchestrator keine Wortlautänderung und keine Lücke gemeldet.
- Bau `lean-project.yml` 46288437236 auf `880c213`, Job 141426295046: success, von der Schreibhand im Log nachgesehen. Wörtlich: „SORRY: 1 declaration(s) with 'declaration uses sorry' in the build log“ (`lean/YangBounds/FamFrame.lean:35`), „SORRY: 1 'sorry' token(s) in the sources outside comments“ (`lean/YangBounds/FamFrame.lean:38`); INTENDED 3 unverändert; „TOTAL: SORRY=5, STANDARD=119“; „SKELETON <3,2,5k+2> (F-01 to F-25): 5 with sorryAx, 20 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25“. STANDARD zeigen F-01 bis F-20; SORRY zeigen F-21 `YangBounds.Fam.no_zero_forms_fam`, F-22 `YangBounds.Fam.no_algorithm_family`, F-23 `YangBounds.Fam.lower_bound_family`, F-24 `MatMulRank.lower_bound_family`, F-25 `MatMulRank.lower_bound_family_check_k_one`. Neu ohne `sorryAx` gegenüber Runde 4: F-03 bis F-07 und F-09 bis F-20. SKELETON <3,2,7> 0 von 32 mit sorryAx, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“, „shared definitions and imports identical“.
- **Feststellung des Orchestrators:** „Laut Threads sind mindestens F-03 bis F-07 und F-09 neu ohne `sorryAx`. Damit hat Runde 5 Fortschritt nach der Regel der Stufe, der Zähler steht wieder auf 0.“
- **Verbrauch Runde 5** (Angabe des Orchestrators): fünf Subagenten, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 16:55 UTC (Angabe des Orchestrators) bis Merge `880c213` 17:13:53 UTC, etwa 19 Minuten.
- Feststellung ohne Wertung: Die ersten Commits von S8-13 (16:54:40) und S8-14 (16:54:58) liegen vor der genannten Vergabezeit „etwa 16:55 UTC“, 8 bis 9 Minuten nach dem Merge der Basis `3122fa8` (16:46:06 UTC).
- Auf `main` ist unter `lean/` und `.github/workflows/` seit `49cfdf8` weiterhin nichts geändert.
- **Runde 6 vergeben**, etwa 17:18 UTC, ein Subagent: S8-18, F-21 `no_zero_forms_fam` in `FamFrame.lean`, Pull Request an `stufe8`. Danach laut Orchestrator vorgesehen: Schlusslauf auf `stufe8` (Bau, Axiom-Bericht, Zweitlauf, Comparator auf dem Commit, auf dem der Endsatz liegt) nach 5.1; der Aussagen-Abgleich liegt aus Runde 2 vor. Kein Merge nach `main` ohne Freigabe von Justus.

### Stufe 8, Runde 6 abgeschlossen und Runde 7 vergeben (29.11.2026, Schreibhand)

- **S8-18 geliefert:** Commit `2abe716` (17:18:17 UTC), Pull Request 246, Merge `fb1bd71` auf `stufe8` (17:22:25 UTC nach Git). Geändert nur `lean/YangBounds/FamFrame.lean` (+15 −3), von der Schreibhand mit `git diff` gegen den ersten Elternteil nachgesehen. Laut Orchestrator keine Wortlautänderung, keine Lücke.
- Bau `lean-project.yml` 46289236251 auf `fb1bd71`, Job 141428786775: success, von der Schreibhand im Log nachgesehen. Wörtlich: „Build completed successfully (4385 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, INTENDED 3 unverändert (die drei Aussagen-Dateien), „TOTAL: STANDARD=124“, „SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25“, „AXIOM-RESULT|YangBounds.Fam.lower_bound_family|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.lower_bound_family|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.lower_bound_family_check_k_one|propext, Classical.choice, Quot.sound“; F-21 bis F-25 je STANDARD. Unverändert: SKELETON <3,2,7> 0 von 32 mit sorryAx, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“, „shared definitions and imports identical“.
- `lean/MatMulRank/ChallengeFamily.lean` ist auf `fb1bd71` gleich der Fassung bei `a1fac2e`, an der S8-06 und Sol abgeglichen haben (`git diff` leer, von der Schreibhand nachgesehen).
- Laut Orchestrator Fortschritt nach der Regel der Stufe, Zähler 0. Kein Status: „Den Status geprüft setze ich erst nach dem Schlusslauf.“
- **Verbrauch Runde 6** (Angabe des Orchestrators): ein Subagent, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 17:18 UTC (Angabe des Orchestrators) bis Merge 17:22:25 UTC, etwa 4 Minuten. Feststellung ohne Wertung: Der Commit von S8-18 (17:18:17 UTC) liegt an der genannten Vergabezeit, 4 Minuten nach dem Merge der Basis `880c213` (17:13:53 UTC).
- Auf `main` ist unter `lean/` und `.github/workflows/` seit `49cfdf8` weiterhin nichts geändert.
- **Runde 7 vergeben**, etwa 17:30 UTC, ein Subagent: S8-19, Schlusslauf. Richtet auf `stufe8` Zweitlauf und Comparator für das Paar Familie nach dem Muster 327 ein (Konfiguration und Workflows, keine Lean-Datei mit Aussagen oder Beweisen, keine Registerdaten) und hält die Belege der vier Läufe auf dem Commit von `stufe8` in `lean/prosa/s8_19_schlusslauf.md` fest. Kein Merge nach `main`.
- **Auslegung des Orchestrators, im Wortlaut:** „Der Aussagen-Abgleich aus Runde 2 (Prüfer S8-06 und Sol an `ChallengeFamily.lean` bei a1fac2e) gilt für den Endsatz, wenn die Aussagen-Datei auf dem Schluss-Commit byte-gleich ist und der Comparator Lösung und Aussagen-Datei abgleicht; die dritte Fremdmodell-Anfrage wird dann nicht gebraucht.“

## 29.11.2026 · Stufe 8: Runde 7 und Abschluss Stufe 8 (Schreibhand, aus Git, den Actions-Logs und der Meldung des Orchestrators)

**Runde 7**

- **S8-19 geliefert** (Schlusslauf): Commit `9a506b2` (17:30:10 UTC), Pull Request 247, Merge `3781880` auf `stufe8` (17:55:48 UTC), ändert nur `.github/workflows/comparator.yml` (+8 −5), `.github/workflows/zweitlauf.yml` (+21 −2) und `lean/comparatorFamily.json` (neu). Dann Commit `0473ed1` (18:31:07 UTC), Pull Request 248, Merge `5c19aa6` (18:36:07 UTC), nur `lean/prosa/s8_19_schlusslauf.md` (301 Zeilen). Feststellung ohne Wertung: Der Commit `9a506b2` liegt an der genannten Vergabezeit „etwa 17:30 UTC“.
- **Von der Schreibhand in den Logs nachgesehen, alle auf `3781880`, alle success:**
  - Bau 46292329777, Job 141438483618: „commit: 378188088db29f26bae6f5ffe5763daf282e3200“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, INTENDED 3, „TOTAL: STANDARD=124“, „SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25“, „FAMILY|F-24|STANDARD|MatMulRank.lower_bound_family“, „'MatMulRank.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]“, „FINAL <3,2,7>: 4 of 4 named theorems STANDARD“.
  - Zweitlauf 46292329779, Job 141439182642: „CHECKED COMMIT: 378188088db29f26bae6f5ffe5763daf282e3200“, „lines with 'sorry': 3“, „lines with 'error': 0“, „L4C-SUMMARY|checked=80|ok=80|failed=0“, „L4C-FRESH|MatMulRank.SolutionFamily|exit=0“ (dazu Transponiert444 und Solution327 je exit=0), `#print axioms` für `MatMulRank.lower_bound_family` „[propext, Classical.choice, Quot.sound]“.
  - Comparator 46292329751, Job 141438483348: „CHECKED COMMIT: 378188088db29f26bae6f5ffe5763daf282e3200“, sha256 `0fb7bda2…c12289` für `MatMulRank/ChallengeFamily.lean`, Lauf A und B je „Your solution is okay!“, „con-ron: accepted 21481 declarations (--verified)“, „COMPARATOR-SUMMARY|fam|MatMulRank.ChallengeFamily|MatMulRank.SolutionFamily|OK“, Gegenprobe „error: Illegal axiom detected: 'Classical.choice'“ mit „COMPARATOR-RESULT|fam|control|exit=1 (expected non-zero)“; Paare 444 und 327 im selben Lauf je „OK“.
  - `zweitlauf-b016.yml` lief auf `3781880` nicht (Pfadfilter, laut Orchestrator).
- **Am Diff nachgesehen:** Blob von `lean/MatMulRank/ChallengeFamily.lean` auf `3781880` gleich dem auf `a1fac2e` (`b4597782a1bd…`); von `678d592` bis `3781880` keine Änderung an den Dateien der Einreichungen zu 4×2×4 und 3×2×7; auf `main` unter `lean/` und `.github/workflows/` seit `49cfdf8` nichts geändert.
- Läufe auf dem Kopf `5c19aa6` (Bau 46296172985, Zweitlauf 46296172952, Comparator 46296172956): beim Nachsehen um etwa 18:40 UTC noch nicht fertig.
- **Verbrauch Runde 7** (Angabe des Orchestrators): ein Subagent, keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe etwa 17:30 UTC bis Merge `5c19aa6` 18:36:07 UTC, etwa 66 Minuten (Zweitlauf allein 17:55:51 bis 18:27:20 UTC).
- **Angelegt im Auftrag des Orchestrators:** `behauptungen/B-036.md` (Aussage, Herkunft, Artefakt) und `pruefvermerke/B-036.md` mit den Belegen; Zeilen in beiden Übersichten.
- **Status (Orchestrator): B-036 geprüft** nach 5.1: (1) Bau ohne `sorry` und ohne eigene Axiome, (2) `#print axioms` nur Standard-Axiome, (3) Aussagen-Abgleich durch Prüfer S8-06 (gültig nach 5.4) und GPT 6.2 Sol an der bytegleichen Aussagen-Datei, (4) grüner Lauf in Actions; dazu Zweitlauf und Comparator auf demselben Commit. Vorbehalte im Vermerk: Satz liegt auf `stufe8`, nicht auf `main`; kein Mensch vom Fach hat den Beweis gelesen; Zwischenaussagen ohne eigenen Status; die Wegprüfung durch Astra ändert keinen Status; `zweitlauf-b016.yml` lief nicht; für k = 1 stimmt F-25 mit B-035 überein; nicht öffentlich als Ergebnis zu bezeichnen ohne Freigabe von Justus; README, `ergebnisse/` und die Tabelle im Protokoll unverändert.

**Abschluss Stufe 8**

- Das Fertig-Kriterium nach Abschnitt 3 ist erfüllt: Der Endsatz `MatMulRank.lower_bound_family` ist nach 5.1 geprüft (B-036).
- Verbrauch der Stufe (Angabe des Orchestrators): 7 von 10 Runden. Subagenten: Literaturwache 1, Runden 4, 2, 1, 5, 5, 1, 1, zusammen 20. Fremdmodell 2 von 3 Anfragen (Astra 0,29 US-$, Sol 0,01 US-$). Dauer aus Git: Startnachricht 14:58:13 UTC bis Merge `5c19aa6` 18:36:07 UTC, etwa 3 Stunden 38 Minuten.
- Keine Lücke gemeldet. Keine Abbruchregel hat gegriffen (Zähler nach Runde 4 einmal 1, danach 0).
- Der Orchestrator hält an und berichtet Justus in fünf Sätzen.
- Offene Punkte für Justus: Freigabe des Merges von `stufe8` nach `main`; Freigabe zur öffentlichen Nennung; gesperrte Domains; überholte Kommentare „no comparator configuration“; Vergleich des Definitionsblocks nur für `Challenge.lean`; die beiden Hilfszweige der Bridge (siehe STATUS).

## 29.11.2026 · Regeländerung durch Justus: Protokoll 0.11

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Nachricht vom 29.11.2026, 20:53 MEZ, im Wortlaut: „Protokoll freigegeben.“ Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Anlass:** Stufe 8 ist beendet, B-036 ist geprüft und liegt auf `stufe8`.

**Entscheidungen von Justus vom 29.11.2026** (im Chat außerhalb des Projekts, Wortlaut „Freigegeben“ auf die Frage nach beidem): Der Merge von `stufe8` nach `main` ist freigegeben. B-036 darf öffentlich als Ergebnis genannt werden. Damit sind die Punkte 14 und 15 der Liste in `STATUS.md` entschieden. Den Merge führt Justus selbst aus (Pull Request 249, vom Chat außerhalb des Projekts angelegt).

**Geändert in `PROTOKOLL.md`:**

- Kopf: Version 0.11
- Abschnitt 2: neue Zeile für die Familie 3×2×(5k+2) mit 24k + 11 (B-036) und 25k + 10 (Formel von Hopcroft und Kerr, hier nur für k = 1 nachgerechnet)
- Abschnitt 3, Stufenwechsel: Stufe 9 ist beschlossen und beginnt mit der Startnachricht von Justus, frühestens nach dem Merge von `stufe8` nach `main`. Danach hält der Orchestrator an
- Abschnitt 3: neue Stufe 9, Nacharbeit zum Familiensatz. Eine Runde mit vier Aufträgen: die in Stufe 7 nicht erreichbaren Arbeiten lesen (Burichenko, Alekseev, Alekseev und Smirnov, uzku1262), ein Prüfer für die Metadaten des dritten Eintrags bei Palomar, die überholten Kommentare „no comparator configuration“, der Vergleich des Definitionsblocks für alle drei Aussagen-Dateien. Keine Aussage und kein Beweis in Lean ändert sich. Pull Requests gehen an `main`
- Abschnitt 6: Zeile der Budgettabelle zu Stufe 9 (eine Runde, bis zu vier Subagenten, keine Fremdmodell-Anfrage). Abbruchregel 2 wird in Stufe 9 nicht angewandt
- Abschnitt 11.1: Ziel der Pull Requests in Stufe 9
- Abschnitt 11.4: Grenze jetzt Stufe 9. Der Orchestrator hält auch beim Fertig-Kriterium von Stufe 9 an

**Geändert in `CLAUDE.md`:** Regel 2 und 3 nennen Stufe 9. Abschnitt für den Orchestrator auf Stufe 9 gebracht.

**Geändert in `STATUS.md`:** Protokollversion, Stufe 9 beschlossen, Stand des zweiten Eintrags bei Palomar, Pull Request 249, Vermerke an den Punkten 9, 14, 15, 17 und 18.

**Nicht geändert:** Abschnitt 5 (mit Programm verglichen, bytegleich). Status aller Behauptungen. README, `ergebnisse/`, `pruefvermerke/`, alle Dateien unter `lean/` und alle Workflows.

**Nachgesehen vom Chat außerhalb des Projekts** (kein Prüfurteil, ändert keinen Status):

- Pull Request 249 (`stufe8` nach `main`, Kopf `5c19aa6`, 30 Dateien, keine davon `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` oder `LOG.md`): Bau, Zweitlauf, Zweitlauf B-016 und Comparator enden auf dem Kopf mit success (Abfrage um etwa 19:53 UTC)
- Zweiter Eintrag bei Palomar (3×2×7, Commit 5880fa6fa84c4462b3fe8c2f993aaf220c37ff89): von Justus selbst eingereicht. Nach seinen Bildschirmfotos: Prüfung bestanden um 16:00:47 UTC, automatische Durchsicht ohne Beanstandung um 16:42:30 UTC, Registrierung beantragt um 16:56:34 UTC. In `https://data.palomar-registry.org/recent.json` stand der Eintrag um etwa 19:53 UTC noch nicht. Die neueste Kennung dort war PALOMAR-2026-11-29-000106 von 18:31:05 UTC. Eine Kennung für 3×2×7 gibt es im Repo deshalb noch nicht

**Offen bei Justus:** Merge von Pull Request 249. Startnachricht für Stufe 9, sobald der Entwurf zum dritten Eintrag als Pull Request vorliegt.

## 29.11.2026 · Zweiter Eintrag bei Palomar: Kennung nachgetragen

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der Orchestrator hat daran nicht mitgewirkt.

- **Angabe von Justus** (Link und zwei Bildschirmfotos der Eintragsseite, 29.11.2026, 22:27 und 22:28 MEZ): Der Eintrag zu 3×2×7 steht im Register als **PALOMAR-2026-11-29-000120, Version 1**, `https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000120&version=1`. Auf den Fotos zu lesen: Titel „The tensor rank of 3x2x7 matrix multiplication is 35 over every field“, „Statement dependencies: Mathlib only“, die Aussage `tensorRank K 3 2 7 = 35`, „Registered on 29 November 2026“, geprüft mit dem Lean-Kern und den Kernen nanoda und con-ron, dazu eine automatische Durchsicht.
- **Nicht auf den Fotos:** der Commit und die Uhrzeit der Registrierung. Eingereicht hat Justus nach eigener Angabe den Commit 5880fa6fa84c4462b3fe8c2f993aaf220c37ff89.
- **Nicht selbst nachgelesen:** Die Eintragsseite lädt nur mit JavaScript. Die Liste `https://data.palomar-registry.org/recent.json` endete beim Abruf um etwa 21:25 UTC noch bei PALOMAR-2026-11-29-000106.
- **Geändert:** `README.md` (Statussatz und Abschnitt zu ⟨3,2,7⟩) und `ergebnisse/rang-327.md` (letzter Punkt von „what is not claimed“) nennen die Kennung statt „not registered“. `STATUS.md` nennt sie im Stand.
- **Nicht geändert:** `pruefvermerke/`, der Status aller Behauptungen, die Tabelle „Hauptergebnisse“ in `STATUS.md` (Kopie der Übersicht, die der Orchestrator pflegt), alle Dateien unter `lean/`, alle Workflows.

## 29.11.2026 · Start Stufe 9 (Schreibhand, aus der Meldung des Orchestrators)

- **Startnachricht von Justus**, 29.11.2026, 21:59:45 UTC (Zeitstempel des Projektchats), im Wortlaut: „Start Stufe 9 nach Protokoll 0.11 (Abschnitt 3). stufe8 ist nach main gemergt (7701b36). Eine Runde, vier Aufträge, kein Fremdmodell.

  Zu Auftrag 1: Ich habe die Domain für mathnet.ru in der Umgebung ergänzt. Prüfe zuerst, ob sie erreichbar ist. Wenn nicht, steht das im Bericht, keine Umwege.

  Zu Auftrag 2: Der Entwurf ist Pull Request 251 (Kopf 2bc6141): lean/palomarFamily/formalization.yaml und ergebnisse/schranke-familie.md. Der Prüfer liest beide gegen die Lean-Dateien und nennt den gelesenen Commit. Du änderst und mergst PR 251 nicht.

  Außerdem: Der zweite Eintrag ist registriert als PALOMAR-2026-11-29-000120, Version 1. Bitte die Zeile zu B-035 in pruefvermerke/README.md nachführen.

  Danach anhalten und berichten.“
- Der Orchestrator hat Protokoll **0.11** gelesen.
- Von der Schreibhand in Git nachgesehen: `7701b36` ist der Merge von Pull Request 249 (`stufe8`, Kopf `5c19aa6`) nach `main`, 21:36:41 UTC. Davor `08cd25f` (Pull Request 250, Kennung des zweiten Eintrags) und `c7f2303` (Protokoll 0.11). Kopf von Pull Request 251 ist `2bc6141ee53588a8bbb21eaa695177d75047e705` (22:54:17 MEZ, Elter `7701b36`), ändert `LOG.md`, `README.md`, `STATUS.md`, `ergebnisse/schranke-familie.md` (neu) und `lean/palomarFamily/formalization.yaml` (neu).
- **Vergeben** (Orchestrator): S9-01 (Literatur, Literaturwächter), S9-03 (Kommentare), S9-04 (Workflow). S9-02 (Prüfer für Pull Request 251, Kopf `2bc6141`) folgt nach der Durchsicht des Projektgedächtnisses durch die Schreibhand.
- **Auslegungen des Orchestrators** (jeweils strengere Lesart): (a) Keine gesonderte Literaturwache zu Beginn, weil 11.4 andere als die vier genannten Aufträge verbietet und das Budget vier Subagenten nennt; Auftrag 1 ist selbst Literaturarbeit, letzte Wache heute 15:00 UTC. (b) Der Prüfer wird erst nach „sauber“ vergeben.
- Kein Statuswechsel.
- **Nachgeführt auf Bitte von Justus:** Zeile zu B-035 in `pruefvermerke/README.md` und gleichlautend in der Tabelle „Hauptergebnisse“ in `STATUS.md`: registriert als PALOMAR-2026-11-29-000120, Version 1, nach Angabe von Justus; aus dem Repo heraus nicht im Register gelesen. Sonst keine Änderung an Status oder Vermerken.

## 29.11.2026 · Fremdmodell-Anfrage außerhalb der Stufen: Fragen zur Erweiterung

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts (Zustimmung „Go“, 29.11.2026, 23:04 MEZ). Der Orchestrator hat daran nicht mitgewirkt. Die Anfrage gehört zu keiner Stufe und zählt in kein Budget einer Stufe.

- **Anfrage:** eine, an GPT 6.2 Astra über die Bridge, als Batch. Auftrag `erkundung/astra-erweiterung/auftrag.md`, dazu sechs Dateien aus `lean/prosa/` und `erkundung/` (Liste im Auftrag). Antwort `erkundung/astra-erweiterung/openrouter/antwort.md`. Kosten laut OpenRouter 0,63 US-$, Eingabe 101.339 Tokens, Ausgabe 10.986.
- **Inhalt der Antwort, ohne Wertung:** (1) Für m = 5k + 3 und Länge 24k + 15 nennt sie drei Restfälle A, B, C und den ersten Bruch des Wegs bei Glied 2. (2) Für den Ausschluss von Länge 39 bei m = 8 sieht sie keinen vollständigen Weg. (3) Sie behauptet ein Lemma, dim f_0(Ŝ) ≤ 3·(2·dim K′ − |Y|) für jedes Verfahren mit (SC), und daraus 8r + 3e ≥ 39m mit e = Σ rk α_t − 6m. Sie nennt außerdem eine Stelle in `erkundung/s7-01-uebertragbarkeit.md` (Abschnitt 1 Nr. 6 und 4.4), die sie für berichtigungsbedürftig hält.
- **Stand:** Alles daran ist ungeprüft und hat keinen Status. Niemand hat die Beweise der Antwort nachgelesen. In den sieben Verfahren aus `erkundung/s7-07-einordnung-gegenbeispiel.md` Abschnitt 3.2 ist dim Ŝ = 0; diese Daten können das Lemma deshalb nicht widerlegen und nicht stützen.

## 29.11.2026 · Runde 1 der Stufe 9: Vergabe S9-02, Beleg auf dem Kopf von `main`, Abschluss der Runde (Schreibhand, aus den Meldungen des Orchestrators)

- **Vergabe S9-02** (Orchestrator, Meldung 22:04 UTC): Prüfer für Pull Request 251, Kopf `2bc6141ee53588a8bbb21eaa695177d75047e705`, nach „sauber“ der Schreibhand zur Durchsicht des Projektgedächtnisses. Positivliste mit genauen Dateipfaden, wie im Auftrag.
- **Auslegungen des Orchestrators** (jeweils strengere Lesart), im Wortlaut:
  - (c) „pruefvermerke/B-036.md bleibt für den Prüfer gesperrt, obwohl der Entwurf es zitiert; der Prüfer vermerkt den Verweis als ungeprüft.“
  - (d) „Die Belege mit fremden Urteilen zum selben Satz (erkundung/s8-06-aussagen-abgleich.md, lit/WACHE.md) und der Statussatz in ergebnisse/schranke-familie.md sind Gegenstand der Prüfung, nicht Grundlage; der Prüfer liest zuerst gegen Lean-Dateien, Konfiguration und Läufe, hält das fest und öffnet die Belege erst danach, nur zum Abgleich der Wiedergabe.“ Hinweis der Schreibhand: Von Hand nachgesehen enthält nur `erkundung/s8-06-aussagen-abgleich.md` ein Urteil zum selben Satz, `lit/WACHE.md` nicht.
  - (e) „Der Literaturwächter hat www.mathnet.ru nach Freigabe des Hosts mit Browser-Kennung im Abruf gelesen, weil der Server ohne sie 403 lieferte; kein anderer Host; die Bewertung, ob das unter "keine Umwege" fällt, liegt bei Justus, Abschnitt 8.6 des Berichts nennt die Folge der strengeren Lesart.“
  - Die drei veralteten Gedächtniseinträge bleiben unberührt; sie gehen als Hinweis in den Schlussbericht an Justus (Orchestrator).
- **Geliefert** (Zeiten aus Git, UTC):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S9-03 Kommentare | 252 | `807c326` 22:02:11 | `9271965` 22:06:43 |
  | S9-04 Workflow | 253 | `dc4a526` 22:02:26 | `6cab72b` 22:06:52 |
  | S9-01 Literatur | 255, Nachtrag 257 | `eb23761` 22:06:53; `a2e9496` 22:10:57, `4bb155e` 22:11:03 | `0a32d03` 22:07:18; `34666e4` 22:11:17 |
  | S9-02 Prüfer (Bericht `palomar/nacharbeit/n-09-bericht.md`, gelesener Commit `2bc6141`) | 256 | `5d0f618` 22:09:00, `9f7dd51` 22:12:21 | `521c8a5` 22:12:26 |

  S9-03 ändert nur Kommentarzeilen in `lean/MatMulRank/SolutionFamily.lean` (Zeile 23) und `.github/scripts/lean_report.py` (Zeile 195), S9-04 nur `.github/workflows/lean-project.yml`. Pull Request 251 ist nicht geändert und nicht gemergt.
- **Beleg auf dem Kopf von `main`** (Auftrag des Orchestrators: Bau, Zweitlauf und Comparator auf einem Commit, der beide Merges `9271965` und `6cab72b` enthält, Zweitlauf und Comparator über `workflow_dispatch`). Kopf von `main` beim Auslösen war `0a32d03b849b9edd4520cd3fac2432e6348d9310` (Merge von Pull Request 255), er enthält beide Merges. Von der Schreibhand im Log gelesen:
  - **Bau** `lean-project.yml`, Lauf 46316022955, Job 141513048618, `workflow_dispatch`: success. „commit: 0a32d03…“. Neuer Schritt aus S9-04: „MatMulRank/Challenge.lean: shared definitions and imports identical (33 block lines)“, dieselbe Zeile für `Challenge327.lean` und `ChallengeFamily.lean`, dazu „shared definitions and imports identical in all three statement files“. „Build completed successfully (4385 jobs).“ SORRY 0/0, INTENDED 3, „TOTAL: STANDARD=124“. F-23, F-24 und F-25 STANDARD. FINAL ⟨3,2,7⟩ 4/4.
  - **Comparator** `comparator.yml`, Lauf 46315994252, Job 141516470965, `workflow_dispatch`: success, fertig 22:31:55. „CHECKED COMMIT: 0a32d03…“. Für 444, 327 und die Familie jeweils runA und runB „Your solution is okay!“, exit=0; con-ron nahm 27008, 21783 und 21481 Deklarationen an. Kontrolllauf: „Illegal axiom detected: 'Classical.choice'“, exit=1 (erwartet). „COMPARATOR-SUMMARY|…|OK“ für alle drei Paare. sha256 von `ChallengeFamily.lean` `0fb7bda2caf6f251e08ab62e9c395db01c697a66a31db7987c03d68a33c12289`, von der Schreibhand lokal nachgerechnet, gleich.
  - **Zweitlauf** `zweitlauf.yml`, Lauf 46316020050, Job 141513619777, `workflow_dispatch` mit `ref` `0a32d03`: success, 22:10:02 bis 22:38:58. „CHECKED COMMIT: 0a32d03b849b9edd4520cd3fac2432e6348d9310“, „project .lake/build absent before build: OK“. Die drei beabsichtigten `sorry` in `Challenge.lean`, `Challenge327.lean`, `ChallengeFamily.lean`, sonst keins. „L4C-SUMMARY|checked=80|ok=80|failed=0“. `#print axioms` für `MatMulRank.rank_four_two_four_eq_26`, `MatMulRank.rank_three_two_seven_eq_35`, `MatMulRank.lower_bound_family` und die übrigen sieben genannten Sätze: jeweils „[propext, Classical.choice, Quot.sound]“. „L4C-FRESH|YangBounds.Transponiert444|exit=0“, „L4C-FRESH|MatMulRank.Solution327|exit=0“, „L4C-FRESH|MatMulRank.SolutionFamily|exit=0“.
  - Abgebrochen und nicht Beleg: Zweitlauf 46315991321 (erster Auslöser der Schreibhand mit `ref` `6cab72b`, von ihr abgebrochen, als `0a32d03` Kopf wurde), Bau 46315927648 (push auf `6cab72b`, durch den Auslöser auf `0a32d03` abgebrochen), Bau 46315914537 und Zweitlauf 46315914536 (push auf `9271965`). Der Comparator 46315914551 (push auf `9271965`) endete mit success, enthält aber S9-04 nicht.
- **Seit `0a32d03` auf `main` dazugekommen** (Stand `2ccfd58`): Pull Request 257 (`34666e4`, `lit/LESUNG-2026-11-29-S9.md`), Pull Request 256 (`521c8a5`, `palomar/nacharbeit/n-09-bericht.md`), Pull Request 258 (`2ccfd58`, gemergt von Justus42: `erkundung/astra-erweiterung/auftrag.md`, `erkundung/astra-erweiterung/openrouter/antwort.md` und der Logeintrag „Fremdmodell-Anfrage außerhalb der Stufen“). Nichts unter `lean/` und kein Workflow geändert; die Läufe auf `0a32d03` bleiben der Beleg. Ohne Wertung: Pull Request 258 ist eine Fremdmodell-Anfrage während Stufe 9, die nach eigenem Eintrag zu keiner Stufe gehört; Stufe 9 erlaubt keine.
- **Abschluss der Runde:** vier Aufträge geliefert, vier Subagenten (S9-01 bis S9-04), keine Fremdmodell-Anfrage aus der Stufe, kein unabhängiger Sucher, kein Statuswechsel. Dauer aus Git: Startnachricht 21:59:45 bis zum letzten Merge der Lieferungen `521c8a5` 22:12:26, etwa 13 Minuten; mit dem Zweitlauf bis 22:38:58 etwa 39 Minuten.

## 29.11.2026 · Ende der Stufe 9 (Schreibhand, aus der Meldung des Orchestrators, 22:52 UTC)

- **Feststellung des Orchestrators:** Das Fertig-Kriterium der Stufe 9 ist erfüllt (vier Aufträge geliefert, Beleg auf `0a32d03` eingetragen). Der Orchestrator hält an und berichtet Justus.
- **Offen bei Justus:** die sechs Abweichungen aus `palomar/nacharbeit/n-09-bericht.md` zu Pull Request 251; die Bewertung der Auslegung (e) (Abruf von `www.mathnet.ru` mit Browser-Kennung); die drei veralteten Gedächtniseinträge.
- Kein Statuswechsel an Behauptungen.

## 29.11.2026 · Entwurf zum dritten Eintrag bei Palomar (Familie)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der Orchestrator hat daran nicht mitgewirkt.

- **Merges durch Justus** (aus Git): Pull Request 250 als `08cd25f`, Pull Request 249 (`stufe8` nach `main`) als `7701b36f676af0d3b718647ed263253eff994958`. Zwischen `3781880` und `7701b36` unterscheidet sich unter `lean/` und `.github/` nur `lean/prosa/s8_19_schlusslauf.md` (`git diff --name-only`).
- **Läufe auf `7701b36`** (Abfrage um etwa 22:00 UTC): Bau 46313113319 und Comparator 46313113287 success, Zweitlauf B-016 46313113293 success, Zweitlauf 46313113279 lief noch.
- **Neu:** `lean/palomarFamily/formalization.yaml` (Entwurf der Metadaten, nach dem Muster von `lean/palomar327/formalization.yaml`), `ergebnisse/schranke-familie.md` (Ergebnisseite). **Geändert:** `README.md` (Statussatz, Tabellenzeile, Abschnitt „⟨3,2,5k+2⟩ in Lean“, Plan-Punkte 8 und 9), `STATUS.md`.
- **Stand der Texte:** Kein Prüfer hat sie gelesen. Die Angabe zur Neuheit („to our knowledge“, für k ≥ 2) ist als vorläufig gekennzeichnet, bis die in Stufe 7 nicht erreichbaren Arbeiten gelesen sind. Die Laufnummern gehören zu `3781880`; für den Commit der Einreichung sind sie zu ersetzen.
- **Nicht geändert:** alle Lean-Dateien, alle Workflows, `pruefvermerke/`, der Status aller Behauptungen, die Dateien der Einträge zu 4×2×4 und 3×2×7.

## 30.11.2026 · Entwurf zum dritten Eintrag: Abweichungen aus N-09 eingearbeitet

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der Orchestrator hat daran nicht mitgewirkt.

- **Grundlage:** `palomar/nacharbeit/n-09-bericht.md`, Abschnitt 6 (acht Punkte, gelesen am Commit `2bc6141`).
- **Eingearbeitet in `lean/palomarFamily/formalization.yaml` und `ergebnisse/schranke-familie.md`:** (1) Die Neuheit stützt sich auf die Prüfungen vom 29.11.2026, die der Familie galten; die vom 26.11. betrafen ⟨3,2,7⟩ und ⟨4,2,4⟩. (2) Der Aussagen-Abgleich lag nach `kpp_dim_bound` und vor `kpp_dim_bound_alg`. (3) Tsyganov u. a. geben für m = 5k+2 ebenfalls 24k + 10. (4) Der Kopf der yaml nennt den Stand nach Stufe 9. (5) Modellangaben: Ausnahme für die Literaturwache der Stufe 7, Gemini-Zeile der Vorlage übernommen. (6) Voraussetzungen von `frame_gen` genannt. (7) Voller Name `YangBounds.le_tensorRank_of_infinite`. Punkt (8), Mathlib nur als Commit belegt, bleibt wie in der Vorlage: Der Commit steht dabei.
- **Zu den vier Arbeiten auf mathnet.ru** sagen die Texte nur, welche Formate sie behandeln (⟨3,2,3⟩, ⟨m,2,2⟩, ⟨4,2,2⟩, ⟨5,2,2⟩). Das deckt `lit/LESUNG-2026-11-29-S9.md` schon nach Titeln und Abstracts (Abschnitte 1 bis 7) und ebenso nach dem Nachtrag in Abschnitt 8. Die Texte hängen deshalb nicht davon ab, wie Justus den Abruf mit Browser-Kennung wertet.
- **Läufe auf `0a32d03b849b9edd4520cd3fac2432e6348d9310`, vom Chat außerhalb des Projekts in den Logs nachgesehen** (kein Prüfurteil, ändert keinen Status): Bau 46316022955, Job 141513048618: „commit: 0a32d03b…“, „shared definitions and imports identical in all three statement files“, „SORRY: 0 declaration(s) …“, „AXIOM-RESULT|MatMulRank.lower_bound_family|propext, Classical.choice, Quot.sound“, „SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD)“. Zweitlauf 46316020050, Job 141513619777: „CHECKED COMMIT: 0a32d03b…“, „L4C-SUMMARY|checked=80|ok=80|failed=0“, „L4C-FRESH|MatMulRank.SolutionFamily|exit=0“. Comparator 46315994252, Job 141516470965: „COMPARATOR-SUMMARY|fam|MatMulRank.ChallengeFamily|MatMulRank.SolutionFamily|OK“, con-ron 21481, Kontrolle „exit=1 (expected non-zero)“, dazu 444 und 327 je „OK“. Alle drei Läufe sind von Hand gestartet (`workflow_dispatch`). Zwischen `0a32d03` und `main` (Kopf `a56a476`) ist unter `lean/` und `.github/` nichts geändert.
- **Stand:** Die geänderte Fassung hat kein Prüfer gelesen. Kein Status geändert, keine Lean-Datei, kein Workflow.

## 29.11.2026 · Nachtrag zu Stufe 9: Entscheidungen von Justus (Schreibhand, aus der Meldung des Orchestrators)

- **Nachricht von Justus**, 29.11.2026, 23:34:02 UTC (Zeitstempel des Projektchats), im Wortlaut: „Zu Stufe 9, drei Punkte:

  1. Abruf mit Browser-Kennung: Ich werte das als Graubereich. Abschnitt 8 des Berichts bleibt als Protokoll stehen, aber es gilt der Stand der Abschnitte 1 bis 7. Künftig keine geänderte Kennung ohne meine Freigabe. Das gilt auch für ECCC (lit/WACHE-2026-11-26-S5.md). Bitte im Logbuch vermerken.
  2. PR 251 hat der Chat außerhalb des Projekts überarbeitet (Kopf 2524705). Ich merge selbst.
  3. Die drei veralteten Gedächtniseinträge bitte berichtigen oder löschen. Nur Tatsachen, keine Urteile.

  Sonst nichts starten.“
- **Zu Punkt 1:** Für `lit/LESUNG-2026-11-29-S9.md` gilt der Stand der Abschnitte 1 bis 7; Abschnitt 8 bleibt als Protokoll stehen. Ab jetzt keine geänderte Kennung (etwa Browser-Kennung) ohne Freigabe von Justus, auch nicht bei ECCC. Der Bericht selbst ist nicht geändert. Damit ist Auslegung (e) entschieden.
- **Zu Punkt 2, aus Git nachgesehen:** Pull Request 251 ist gemergt als `34e45d2` (23:33:13 UTC, Justus42), Kopf `2524705` (23:29:19 UTC). Aus dem Projekt wurde Pull Request 251 weder geändert noch gemergt. Die Fassung bei `2524705` hat kein Prüfer gelesen (Eintrag „Entwurf zum dritten Eintrag: Abweichungen aus N-09 eingearbeitet“).
- **Zu Punkt 3:** Im Projektgedächtnis von der Schreibhand im Auftrag des Orchestrators gelöscht: `gemini-bridge` und `aussagen-abgleich-n3` (Angaben zur Bridge überholt, sie liest das Repo inzwischen selbst; übrige Angaben stehen im Index oder in anderen Einträgen). Berichtigt: `repo-schreibrechte` (Pull Requests an `main` und Merge eigener Pull Requests über den GitHub-MCP statt direktem Push, Lesen der Actions-Logs, Ort des Gedächtnis-Archivs). Der Index ist unverändert.
- Kein Statuswechsel.

## 29.11.2026 · Zwei weitere Fremdmodell-Anfragen außerhalb der Stufen

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts (Zustimmung „Go“, 29.11.2026, 23:29 MEZ). Der Orchestrator hat daran nicht mitgewirkt. Die Anfragen gehören zu keiner Stufe und zählen in kein Budget einer Stufe.

- **Anfrage an GPT 6.2 Sol** (Batch, 0,07 US-$): `erkundung/astra-erweiterung/auftrag-sol.md` mit `lemma-zur-pruefung.md` (Lemma und Beweis aus der ersten Antwort, ohne deren Kennzeichen) und zwei Dateien mit Bezeichnungen. Frage: an welcher Stelle folgt ein Schritt nicht. Antwort `openrouter/antwort-sol.md`, im Wortlaut: „Ich finde in den vier Schritten keine Stelle, an der die Folgerung nicht gilt.“ Benutzt werde nur (SC).
- **Anfrage an GPT 6.2 Astra** (Batch, 0,89 US-$): `erkundung/astra-erweiterung/auftrag-2.md`. Antwort `openrouter/antwort-2.md`, Inhalt ohne Wertung: (1) e ≤ δ und e ≤ 2δ gelten nicht für beliebige Länge; angegeben ist ein Verfahren der Länge 6m mit (SC), (SN2), (FE), e = 6m und δ = 2m. (2) Behauptet wird unter (SC) und (FE) die Fassung e ≤ 2δ + 2η mit η = dim K[a_1,a_2]·K′ − dim K″. (3) Aus den Zahlenungleichungen allein folge damit keine Verbesserung über Yangs Schranke. Unter der unbewiesenen Annahme e ≤ 2δ ergäbe sich r ≥ (135m + 8)/28. (4) Der Beweis des Lemmas gebe sogar dim f_0(Ŝ) ≤ 2e.
- **Die Überschlagsrechnung des Chats** außerhalb des Projekts, (183m + 12)/38, ist danach nicht die beste Folgerung und stand unter einer Annahme, die in dieser Allgemeinheit nicht gilt.
- **Stand:** Alles ungeprüft und ohne Status. Zwei Modelle haben den Beweis des Lemmas in Prosa gelesen, eines davon ist sein Urheber. Lean hat nichts davon gesehen.
- **Verbrauch der drei Anfragen zusammen:** 1,59 US-$ (0,63 + 0,07 + 0,89).

## 30.11.2026 · Lesung durch Gemini außerhalb der Stufen

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der Orchestrator hat daran nicht mitgewirkt. Keine Anfrage über die Bridge, keine Kosten im Projekt: Justus hat die Datei `erkundung/gemini-frage/pruefdatei.md` selbst an seine Gemini-App gegeben und die Antwort in sechs Schritten als PDF zurückgebracht. Die Textauszüge liegen unter `erkundung/gemini-frage/antwort/` (mit `pdftotext` erzeugt, Formeln teils verstümmelt). Welches Gemini-Modell geantwortet hat, ist hier nicht festgehalten.

- **Fehler in der Prüfdatei:** Beim Zusammenstellen fiel die Kopfzeile mit „D_N := f_0(N), p := dim K′“ weg. Die Antwort bemerkt das Fehlen und setzt D_N := f_0(N).
- **Inhalt der Antwort, ohne Wertung:** (1) Im Lemma und in der Verschärfung auf dim V_0 ≤ 2e findet sie keine Stelle, an der ein Schritt nicht folgt; gebraucht werde nur (SC). (2) Das Gegenbeispiel der Länge 6m und e ≤ 2δ + 2η hält sie für richtig. (3) Einen Weg zu einer Schranke für η oder e bei Längen unter 5m sieht sie nicht; sie gibt ein weiteres Gegenbeispiel bei Länge 5m + 1 an und behauptet dim(K″/G) ≤ 5r − 24m − 2 für einen Unterraum G von K″. (4) Für m = 5k + 3 und Länge 24k + 15 seien damit für k ≥ 2 zwei der drei Restfälle ausgeschlossen, offen bleibe einer. (5) Als weiteren Weg nennt sie die Übertragung auf ⟨4,2,m⟩ mit einer Schranke dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2.
- **Stand:** Alles ungeprüft und ohne Status. Das Lemma haben damit drei Modelle aus zwei Familien in Prosa gelesen; Lean hat nichts davon gesehen.

## 30.11.2026 · Fremdmodell-Anfrage außerhalb der Stufen: drei Behauptungen aus der Gemini-Lesung

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts (sein Vorschlag vom 30.11.2026, 00:50 MEZ). Der Orchestrator hat daran nicht mitgewirkt. Die Anfrage gehört zu keiner Stufe.

- **Anfrage:** eine, an GPT 6.2 Sol über die Bridge, als Batch, Denkstufe xhigh, 0,14 US-$. Auftrag `erkundung/gemini-frage/auftrag-sol.md` mit der Prüfdatei und den Auszügen `antwort/schritt-3.txt` bis `schritt-5.txt`. Gefragt war nur, an welcher Stelle ein Schritt nicht folgt; neue Ideen waren nicht gefragt. Antwort `erkundung/gemini-frage/openrouter/antwort-sol.md`.
- **Inhalt der Antwort, ohne Wertung:** (1) Der Satz über die Kodimension von G folge; die Bezeichnung von G als „𝒜-stabil“ sei irreführend, a_i·G ⊆ G gelte im Allgemeinen nicht. (2) Die Liste der drei Restfälle für m = 5k + 3, r = 24k + 15 sei für das Ungleichungssystem vollständig; die Fälle 1 und 2a seien für k ≥ 2 ausgeschlossen, sofern (FE) gilt. (3) Die Ungleichung (★)_4 sei im Auszug bewiesen. Von den drei „wörtlich“ übertragenen Punkten folge der erste, der zweite sei nur behauptet, der dritte eine Skizze. Das letzte vorgeschlagene Lemma zu ⟨4,2,m⟩ sei so nicht wohldefiniert, und dim K″ = 4m gebe die Modulstabilität nicht von selbst.
- **Stand:** Alles ungeprüft und ohne Status. Verbrauch der vier Anfragen außerhalb der Stufen zusammen: 1,73 US-$.

## 30.11.2026 · Nachtrag zur Gemini-Lesung (Schritt 7)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Justus hat Gemini die Einordnung des Chats und die Antwort von Sol vorgelegt; der Textauszug der Erwiderung liegt unter `erkundung/gemini-frage/antwort/schritt-7.txt`. Inhalt, ohne Wertung: Gemini nimmt die drei Beanstandungen von Sol an. Es behauptet, Lemma (Teil A) und e ≤ 2δ + 2η (Teil B) gälten mit demselben Beweis für jedes n ≥ 2, im Gleichheitsfall für n = 3 entfielen damit die Glieder 4 und 8 bis 10 und der Teil (G3) von Glied 7, und für ⟨4,2,m⟩ bei Länge 6m + 1 sei die Schwelle dim Z_2 ≤ 2m − 4. Alles ungeprüft und ohne Status.

## 30.11.2026 · Regeländerung durch Justus: Protokoll 0.12

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Nachricht vom 30.11.2026, 01:27 MEZ, im Wortlaut: „Freigabe v0.12 erteilt“. Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Anlass:** Die Antworten dreier Fremdmodelle außerhalb der Stufen (Einträge vom 29. und 30.11.2026) nennen ein Lemma über V_0, eine Ungleichung für den Überschuss e und einen Weg für ⟨4,2,m⟩. Nichts davon ist geprüft.

**Geändert in `PROTOKOLL.md`:**

- Kopf: Stand 30.11.2026, Version 0.12
- Abschnitt 3, Stufenwechsel: Stufe 10 ist beschlossen und beginnt mit der Startnachricht von Justus. Danach hält der Orchestrator an
- Abschnitt 3: neue Stufe 10, eine Erkundung nach dem Muster von Stufe 7 mit fünf Fragen: das Lemma und die Ungleichung für allgemeines n (mit Prüfer), der kurze Weg für ⟨3,2,5k+2⟩, ⟨4,2,m⟩ bei Länge 6m + 1 für m = 4 und 5 (zwei unabhängige Rechnungen, Gegenprobe an m = 4), eine Rechnung an den gespeicherten Verfahren, Literatur. Ergebnis ist eine Einschätzung mit zwei getrennten Empfehlungen. Die Prosa der Fremdmodelle gilt nicht als gegeben
- Abschnitt 6: Zeile der Budgettabelle zu Stufe 10 (drei Runden, je bis zu vier Subagenten, keine Fremdmodell-Anfrage). Abbruchregel 2 wird in Stufe 10 nicht angewandt
- Abschnitt 11.1: Ziel der Pull Requests in Stufe 10
- Abschnitt 11.4: Grenze jetzt Stufe 10. Der Orchestrator hält auch beim Fertig-Kriterium von Stufe 10 an

**Geändert in `CLAUDE.md`:** Regel 3 nennt Stufe 10. Abschnitt für den Orchestrator auf Stufe 10 gebracht.

**Geändert in `STATUS.md`:** Protokollversion, Stufe 10 beschlossen, Stand des dritten Eintrags bei Palomar.

**Nicht geändert:** Abschnitt 5 (mit Programm verglichen, bytegleich). Status aller Behauptungen. README, `ergebnisse/`, `pruefvermerke/`, alle Dateien unter `lean/` und alle Workflows.

**Dritter Eintrag bei Palomar:** Justus hat am 30.11.2026 um 00:26:44 UTC selbst eingereicht. Nach seinem Bildschirmfoto: Commit 34e45d2a0e24d2a855e5a5e1efa89273cc0d42a5, Projekt `lean`, Comparator-Konfiguration `lean/comparatorFamily.json`, Metadaten `lean/palomarFamily/formalization.yaml`, Prüflauf 46328938142, Stand „Preparation and mechanical verification queued“. **Vorher vom Chat außerhalb des Projekts in den Logs nachgesehen** (kein Prüfurteil, ändert keinen Status), alle auf `34e45d2a…`, alle success: Bau 46323943196 (Job 141538265143: „SORRY: 0 declaration(s) …“, „AXIOM-RESULT|MatMulRank.lower_bound_family|propext, Classical.choice, Quot.sound“, „SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD)“, „shared definitions and imports identical in all three statement files“), Zweitlauf 46323943175 (Job 141538264888: „L4C-SUMMARY|checked=80|ok=80|failed=0“, „L4C-FRESH|MatMulRank.SolutionFamily|exit=0“), Comparator 46323943187 (Job 141538265102: „COMPARATOR-SUMMARY|fam|MatMulRank.ChallengeFamily|MatMulRank.SolutionFamily|OK“, con-ron 21481, Kontrolle „exit=1 (expected non-zero)“).

## 30.11.2026 · Start Stufe 10 (Schreibhand, aus der Meldung des Orchestrators)

- **Startnachricht von Justus**, 30.11.2026, 00:34:01 UTC (Zeitstempel des Projektchats), im Wortlaut: „Start Stufe 10 nach Protokoll 0.12 (Abschnitt 3). Erkundung, drei Runden, je bis zu vier Subagenten, kein Fremdmodell.

  Reihenfolge nach deinem Ermessen, mit zwei Vorgaben: Frage 1 (Lemma und Ungleichung ausschreiben, dann Prüfer) gehört in Runde 1, weil die Fragen 2 und 3 darauf bauen. Bei Frage 3 rechnen die zwei Subagenten unabhängig, keiner sieht den Bericht des anderen.

  Die Texte unter erkundung/astra-erweiterung/ und erkundung/gemini-frage/ sind ungeprüfte Prosa von Fremdmodellen. Prüfer bekommen daraus nur, was ihr Auftrag nennt, ohne die Urteile der anderen Modelle.

  Der dritte Eintrag bei Palomar ist eingereicht (Commit 34e45d2), noch nicht registriert. Daran änderst du nichts.

  Danach anhalten und berichten.“
- **Gelesen vom Orchestrator vor der Vergabe:** `PROTOKOLL.md` (Version 0.12), `CLAUDE.md`, `STATUS.md`, `LOG.md` auf `main`. Kopf von `main` beim Eintrag: `683f34b` (Protokoll 0.12).
- **Vergeben** (Orchestrator, nach seiner Angabe etwa 00:40 UTC; genaue Zeiten folgen aus Git): S10-LW, Literaturwache nach Abschnitt 7, ein Subagent, Zieldatei `lit/WACHE.md`, Pull Request an `main`. Vor ihrem Ergebnis wird nichts anderes vergeben.
- **Geplante Aufteilung** (Orchestrator, kann sich ändern): Runde 1: S10-LW, S10-01 (Frage 1, Niederschrift), S10-02 (Frage 5, Literatur), S10-03 (Prüfer zur Niederschrift von S10-01). Runde 2: Frage 2, Frage 3 zweimal unabhängig, Frage 4. Runde 3: Einschätzung.
- **Auslegungen des Orchestrators** (jeweils strengere Lesart), im Wortlaut:
  - (a) „Abschnitt 7 verlangt die Literaturwache zu Beginn jeder Sitzung vor jeder anderen Arbeit; die Budgetzeile der Stufe 10 nennt je Runde bis zu vier Subagenten und anders als bei Stufe 7 keinen Platz außerhalb der Runden. Die Wache läuft deshalb und zählt als einer der vier Plätze von Runde 1.“
  - (b) „Abschnitt 6 sagt, Aufträge einer Runde hängen nie voneinander ab. Justus schreibt in der Startnachricht, Frage 1 („Lemma und Ungleichung ausschreiben, dann Prüfer“) gehöre in Runde 1. Der Prüfer wird deshalb in Runde 1 nach der Lieferung von S10-01 vergeben und zählt dort als Platz. Das folgt der Anweisung von Justus; S10-02 hängt von nichts ab.“
  - (c) „Der Satz zu Frage 1 in PROTOKOLL.md Abschnitt 3 bricht ab: „Ein Prüfer liest die Niederschrift gegen“. Gelesen als: gegen die in der Niederschrift genannten Lean-Dateien aus lean/YangBounds/, mit der Frage, ob jeder Schritt folgt und jedes genannte Lean-Gegenstück das Behauptete sagt. Der abgebrochene Satz ist ein Punkt für Justus in STATUS.md (das Protokoll ändert nur er).“ Von der Schreibhand in `PROTOKOLL.md` bei `683f34b` nachgesehen: Frage 1 endet mit „Ein Prüfer liest die Niederschrift gegen“.
  - (d) „Auch der Prüfer der Stufe 10 ist ein Prüfer im Sinn der Positivlisten-Regel aus Abschnitt 4; nichts aus Stufe 10 erhält einen Status über behauptet.“
- **Durchsicht des Projektgedächtnisses** (Schreibhand, vor der Vergabe an den Prüfer): Index (Fassung vom 30.11.2026, 00:35 UTC) und alle 19 Einzeleinträge. Kein Status, kein Prüfurteil, kein Zähler, kein Rundenverlauf. Zwei Zwischenstände auf Tatsachen gebracht: `pruefer-python-s1-07` (statt „Abgleich der beiden Prüfer noch offen“ jetzt Verweis auf das Abgleichwerkzeug unter `pruefer/abgleich/` seit S1-20; „drei Funde“ heißt jetzt „drei Änderungen über den Auftrag hinaus“) und `verfahren-datenformat` (statt „offen für Freigabe“ und „Justus muss bestätigen“ jetzt „vom Orchestrator am 24.11.2026 bestätigt“). Hinweis: Sechs Einträge (`yang-n3-teil1-lean`, `yang-n3-teil2-lean`, `yang-n3-teil3-lean`, `lean-yang-n3-zusammensetzung`, `lean-upper-3x2x6`, `lean-yang-bounds`) geben Satznamen, Hypothesen und Schnittstellen von Dateien unter `lean/YangBounds/` wieder, gegen die der Prüfer liest. **Entscheidung des Orchestrators:** „Die sechs Einträge zu lean/YangBounds/ bleiben stehen: Sie geben den Inhalt von Dateien wieder, enthalten kein Urteil und lagen bei den früheren Prüfern genauso vor. Der Prüfer legt nach CLAUDE.md Regel 12 offen, was ihm eingeblendet war.“
- Am dritten Eintrag bei Palomar wird aus dem Projekt nichts geändert. Kein Statuswechsel.

## 30.11.2026 · Stufe 10, Runde 1: Literaturwache geliefert, Vergabe S10-01 und S10-02 (Schreibhand, aus der Meldung des Orchestrators)

- **S10-LW geliefert:** Pull Request 266, Merge `feca2b7` (01:21:07 UTC, Justus42), ändert nur `lit/WACHE.md` (127 Zeilen neu). Zwischen-Commits aus Git: `2c9bc0f` 00:37:28 (arXiv-Versionslisten und cs.CC), `756c826` 00:37:40 (Repos mm325_proof, openai/math und Kataloge), `25f9f37` 00:39:07 (FMM-Lille und Register Palomar), `2528b80` 00:40:04 (weitere Quellen), `6b9fc23` 01:20:42 (Nachschau cs.CC und Zusammenfassung). Der erste Commit liegt vor der vom Orchestrator genannten Vergabezeit (etwa 00:40 UTC).
- **Aus der Meldung, ohne Wertung:** Kein Fund berührt B-034, B-035, B-036 oder die Fragen der Stufe 10; Abbruchregel 3 greift nicht. Die cs.CC-Liste vom 30.11. war um 01:20 UTC noch nicht online. www.palomar-registry.org: 403 vom Proxy. ECCC ohne gesetzte Kennung „Empty reply“, kein Versuch mit anderer Kennung.
- **Register Palomar** (laut `lit/WACHE.md`, Abschnitte Suchprotokoll und Pflichtpunkte): PALOMAR-2026-11-29-000120 (3×2×7) steht in den Daten des Registers, `https://data.palomar-registry.org/versions/PALOMAR-2026-11-29-000120.json` → 200, eine Version, `"status": "registered"`, `"version": 1`; `published_at` 2026-11-29T20:25. Damit ist der Eintrag erstmals aus dem Repo heraus im Register gelesen. Der dritte Eintrag (Familie, Commit `34e45d2`) war um 00:38 UTC in den öffentlichen Daten nicht zu sehen.
- **Nachgeführt:** In `STATUS.md` (Stand und Tabelle „Hauptergebnisse“) und in `pruefvermerke/README.md` (Zeile B-035) ist der Satz „aus dem Repo heraus nicht im Register gelesen“ durch die Angabe aus der Wache ersetzt. Am Status ändert das nichts.
- **Vergeben** (Orchestrator, nach seiner Angabe etwa 01:23 UTC): S10-01, Frage 1, Niederschrift, Zieldatei `erkundung/s10-01-lemma-ungleichung.md`; S10-02, Frage 5, Literatur, Zieldatei `erkundung/s10-02-literatur.md`. Der Prüfer S10-03 folgt nach der Lieferung von S10-01.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 10, Runde 1: S10-01 und S10-02 geliefert, Vergabe S10-03 (Schreibhand, aus der Meldung des Orchestrators)

- **S10-02 geliefert** (Frage 5, Literatur): `erkundung/s10-02-literatur.md` (238 Zeilen neu, sonst nichts), Commit `7eaa9f3` 01:30:34 UTC, Pull Request 268, Merge `52fe6e3` 01:31:00 UTC. Aus der Meldung, ohne Wertung: Hilbert-Funktionen nur bei Grenzrang über ℂ (border apolarity), Koszul nur als Koszul-Abflachungen, keine Koszul-Homologie oder Betti-Tabellen bei Rangschranken für Matrixmultiplikations-Formate gefunden; Yang v3 sagt zu n = 4 nur Satz 2 (R(⟨4,2,m⟩) ≥ 6m + 1 für m ≥ 4) mit Schluss in 4.2.1, keine Restfälle, nichts über r ≥ 6m + 1. Nicht erreichbar: Semantic Scholar (429), zwei arXiv-PDF-Adressen mit Versionsnummer (404, ohne Version erreichbar); ECCC nicht abgefragt. Abbruchregel 3 nicht berührt.
- **S10-01 geliefert** (Frage 1, Niederschrift): `erkundung/s10-01-lemma-ungleichung.md` (383 Zeilen), Belege `erkundung/s10-01/gegenprobe.py` und `erkundung/s10-01/gegenprobe-ausgabe.txt`, Commits `3f7f905` 01:28:20 (Gegenprobe-Programm) und `6de418a` 01:31:27 UTC (Niederschrift), Pull Request 269, Merge `7f203ba` 01:31:44 UTC. Aus der Meldung, ohne Wertung: Schritte A1 bis A9 und B1 bis B8; der Thread nennt keine Stelle, an der ein Schritt nicht folgt, und kein Gegenbeispiel; für allgemeines n ändern sich laut Bericht nur Zahlen; die eigentlichen Schritte fehlen in Lean; Gegenprobe 240 Rechnungen ohne Verstoß, laut Thread mit wenig Aussagekraft (überall e = 0, V_0 = 0). Kein Lean-Bau. Nichts davon hat einen Status über behauptet.
- **Vergeben** (Orchestrator, nach seiner Angabe etwa 01:33 UTC, nach dem „sauber“ der Schreibhand von 00:36 UTC; der Index des Gedächtnisses ist seit 00:35:50 UTC unverändert, Dateizeit von der Schreibhand nachgesehen): S10-03, Prüfer, Gegenstand `erkundung/s10-01-lemma-ungleichung.md` am Commit `7f203ba`, Zieldatei `erkundung/s10-03-pruefbericht.md`. Positivliste: `CLAUDE.md`, Abschnitt 5 von `PROTOKOLL.md`, die Niederschrift und aus `lean/YangBounds/` die Dateien `Basic.lean`, `S4BedingterAusschluss.lean`, `YangN3Teil3.lean`, `K327Defs.lean`, `K327Decomp.lean`, `K327Fibers.lean`, `S8KppAnwendung.lean`, `FamDefs.lean`, `FamBasics.lean`, `FamBrent.lean`, `FamV0.lean`, `FamSatzG.lean`, `YangN4Haupt.lean` (alle 13 auf `main` vorhanden, von der Schreibhand nachgesehen). Ausdrücklich gesperrt: `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, alle anderen Dateien unter `erkundung/` (auch `erkundung/s10-01/`, `erkundung/astra-erweiterung/`, `erkundung/gemini-frage/`), `lit/` und Texte von Pull Requests. Der Auftrag nennt kein erwünschtes Ergebnis, keine Frist, keinen Zähler.
- Damit sind die vier Plätze von Runde 1 vergeben (S10-LW, S10-01, S10-02, S10-03).
- Kein Statuswechsel.

## 30.11.2026 · Stufe 10, Runde 1 abgeschlossen, Vergabe Runde 2 (Schreibhand, aus der Meldung des Orchestrators)

- **S10-03 geliefert** (Prüfer zur Niederschrift von S10-01 am Commit `7f203ba`): `erkundung/s10-03-pruefbericht.md` (447 Zeilen neu, sonst nichts), Commit `f666f14` 01:40:45 UTC, Pull Request 271, Merge `ce0c348` 01:40:59 UTC.
- **Aus der Meldung des Orchestrators, im Kern wörtlich und ohne Wertung:** Jeder Schritt (G1–G7, A1–A9, die beiden Zusätze, B1–B8) folgt laut Prüfer, für n = 3 und für allgemeines n; bei G3 (i) sei die Begründung ungenau. Lean für n = 3: alle genannten Deklarationen vorhanden, Wortlaut stimmt, kleine Ungenauigkeiten bei G2, G5, `cVec alg 0 = 0` und den Voraussetzungen von `satzG_G0_G3_fam`; wo „fehlt“ steht, fehlt es. Fehler der Niederschrift: Abschnitt 5.4 sagt, für allgemeines n fehle in Lean jedes Gegenstück; `YangN4Haupt.lean` enthält aber Sätze zu G3 (ii), (i), (iii) und G5 für ⟨d+1,2,m⟩ (`G2`, `G3`, `φ_mem_ker`, `J_le_ker`, `finrank_J`, `φ0_injective`). Eigene Gegenrechnung des Prüfers an rund 17 000 Verfahren über GF(p) ohne Verstoß. Nicht nachgesehen: `S8KppDimBound.lean`, `K327CaseE2*`/`K327CaseE3*` (nicht auf der Positivliste), daher die Angaben zum „anderen e“ und zu `S8.kappa` ungeprüft.
- **Eingeblendet war dem Prüfer** nach seinem Bericht der Index des Gedächtnisses und der Einzeleintrag `yang-n3-prosa`, beide wörtlich im Bericht. Von der Schreibhand nachgesehen (Auftrag des Orchestrators, nur Befund): `yang-n3-prosa` nennt nur, dass die Prosa zu Yang v3 Satz 1 (n = 3) aus S1-02 in `lean/prosa/yang_n3.md` liegt (Pull Request 13, Merge `d003ed0`), und rät, sie Formalisierern als Vorlage zu nennen. Kein Urteil, kein Stand und nichts zur Niederschrift S10-01, zum Lemma über V_0 oder zur Ungleichung. Nicht geändert.
- **Entscheidung des Orchestrators:** Kein Status wird gesetzt; nichts aus Stufe 10 erhält einen Status über behauptet. Die Niederschrift S10-01 wird nicht berichtigt, die Aufträge der Runde 2 bekommen den Prüfbericht mit.
- **Verbrauch Runde 1:** 4 Subagenten (S10-LW, S10-01, S10-02, S10-03), keine Fremdmodell-Anfrage. Dauer aus Git: Startnachricht 00:34:01 UTC bis Merge von S10-03 01:40:59 UTC, etwa 67 Minuten.
- **Runde 2 vergeben** (Orchestrator, nach seiner Angabe etwa 01:44 UTC), vier Subagenten, voneinander unabhängig:
  - S10-04, Frage 2, `erkundung/s10-04-kurzer-weg.md`
  - S10-05, Frage 3, `erkundung/s10-05-n4-laenge-6m1.md`
  - S10-06, Frage 3 unabhängig ein zweites Mal, `erkundung/s10-06-n4-laenge-6m1.md`
  - S10-07, Frage 4, `erkundung/s10-07-rechnung.md`, Programmkopie unter `erkundung/s10-07/`

  S10-05 und S10-06 lesen einander nicht (Vorgabe von Justus); beide Aufträge haben bis auf Nummer und Dateinamen denselben Wortlaut.
- **Auslegungen des Orchestrators:** „Wenn Frage 1 trägt“ liest er nach der Niederschrift und dem Prüfbericht als erfüllt genug, um Frage 2 zu vergeben; das ist kein Status. S10-05 und S10-06 sind normale Subagenten der Erkundung, keine unabhängigen Sucher im Sinn von Abschnitt 4 (die Stufe hat keinen); sie dürfen Protokoll und Vorarbeiten lesen.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 10, Runde 2 abgeschlossen, Vergabe Runde 3 (Schreibhand, aus der Meldung des Orchestrators)

- **Geliefert** (Zeiten aus Git, UTC; Angaben zum Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S10-04 (Frage 2) | 273 | `eab3d67` 01:46:00, `be16e9c` 01:49:22 | `211908d` 01:49:38 |
  | S10-07 (Frage 4) | 274 | `f842873` 01:45:05, `1f785dd` 01:48:25, `766b281` 01:50:49 | `ef53b42` 01:51:05 |
  | S10-05 (Frage 3) | 275 | `a78ae20` 01:46:57, `adf880d` 01:50:25, `e3a26ea` 01:53:19 | `5dbf754` 01:53:35 |
  | S10-06 (Frage 3, unabhängig) | 276 | `45460de` 01:51:08, `869af93` 01:54:12 | `6fdfd2a` 01:54:38 |

  Alle Änderungen liegen unter `erkundung/` (Bericht und Belege im jeweiligen Unterordner). Nichts unter `lean/`, kein Workflow.
- **S10-04** (`erkundung/s10-04-kurzer-weg.md`): Laut Thread bricht der kurze Weg an keiner Stelle; e = 0 kommt aus der Faserzählung von Satz G (F-16), nicht aus dem Restfall; gebraucht 20 Glieder, entfallen 4 (F-11, F-17, F-18, F-19), ersetzt 1 (F-20), in Lean fehlen 10 (N-1 bis N-10), erstes N-1. Gegenprobe k = 1 und Rechnung an drei gespeicherten Verfahren ohne Verstoß. Eingeblendet waren ihm der Index und die Einträge `hk-verfahren-a10` und `lean-upper-3x2x6`.
- **S10-05** (`erkundung/s10-05-n4-laenge-6m1.md`): Schranke mit Z_2 folgt laut Thread, „δ_1(Z_2)“ nicht wohldefiniert; zusammen mit einer unteren Schranke ergibt sich Yangs Ungleichung (2), kein Restfall wird ausgeschlossen. Restfälle: 4 für m = 4, 7 für m = 5. (a) nur in (3;5,8) für m = 4 und (3;6,9), (4;6,9) für m = 5 erzwungen; (b) überall offen; (c) nirgends erzwungen. Gegenprobe m = 4: in keinem der 4 Restfälle Widerspruch.
- **S10-06** (`erkundung/s10-06-n4-laenge-6m1.md`): Schranke stimmt laut Thread, braucht nur (SC), ergibt mit einer neuen unteren Schranke genau Yangs Gleichung (2); „δ_1(Z_2)“ nicht definiert. Restfälle 4 und 7. (a) genau bei rk H = m + 4, erzwungen in denselben drei Fällen; (b) nicht herleitbar; (c) weder hergeleitet noch ausgeschlossen. Gegenprobe m = 4: in keinem der vier Restfälle Widerspruch. Laut Orchestrator ist das der Befund, den das Protokoll für diesen Fall im Bericht verlangt.
- **Unabhängigkeit zu Frage 3:** Beide Threads melden, den Bericht des anderen nicht gesehen zu haben. Aus Git, ohne Wertung: Der Bericht von S10-05 lag ab 01:53:35 UTC auf `main`, der Bericht-Commit von S10-06 folgt um 01:54:12 UTC; die Programme von S10-06 (`45460de`) sind von 01:51:08 UTC, vor diesem Merge.
- **S10-07** (`erkundung/s10-07-rechnung.md`, Programmkopie und Ausgaben unter `erkundung/s10-07/`): 11 Verfahren (4 aus `verfahren/`, 7 aus S7-07, außerhalb des Repos von Perminov geladen, MIT, `f70078cd`, vor der Rechnung mit beiden Prüfprogrammen angenommen), exakt über ℚ. Beide Ungleichungen gelten überall, dim V_0 überall 0; e bei den sieben: 1, 0, 1, 0, 2, 0, 2. Muster bei den zehn Verfahren für ⟨3,2,m⟩ laut Bericht, beim einen für n = 4 nicht. Die Review-Anfrage an Justus hat GitHub abgelehnt (Pull Request unter seinem Konto geöffnet).
- **Verbrauch Runde 2:** 4 Subagenten (S10-04 bis S10-07), keine Fremdmodell-Anfrage. Dauer aus Git: vom Merge von S10-03 (01:40:59 UTC, Ende Runde 1) bis zum letzten Merge der Runde (01:54:38 UTC) etwa 14 Minuten; erster Commit der Runde 01:45:05 UTC.
- **Runde 3 vergeben** (Orchestrator, nach seiner Angabe etwa 01:56 UTC): S10-08, Einschätzung `erkundung/s10-einschaetzung.md` aus den sieben Berichten S10-01 bis S10-07 und dem letzten Eintrag in `lit/WACHE.md`. Die Empfehlungen sind nicht vorgegeben. Ein Subagent; die übrigen Plätze der Runde bleiben frei.
- Nichts aus Stufe 10 hat einen Status über behauptet. Kein Statuswechsel.

## 30.11.2026 · Stufe 10, Runde 3 und Abschluss der Stufe (Schreibhand, aus der Meldung des Orchestrators)

- **S10-08 geliefert** (Einschätzung): `erkundung/s10-einschaetzung.md` (272 Zeilen neu, sonst nichts), Commit `a7270cc` 01:59:36 UTC, Pull Request 278, Merge `4092e5c` 01:59:53 UTC.
- **Aus der Meldung, ohne Wertung:** Beide Empfehlungen der Einschätzung lauten „lohnt nicht“ (Abschnitte 1.1 und 1.2), deshalb ohne Zielaussage, erstes Glied und Gegenprobe.
  - (1) Lean-Stufe zum Lemma und zum kurzen Weg: Der kurze Weg führt nur zu B-036, ersetzt laut Einschätzung etwa 500 von rund 2400 Zeilen durch zehn neue Aussagen N-1 bis N-10 und bringt keine neue Schranke; e = 0 kommt aus der Faserzählung von Satz G; das Lemma für allgemeines n hat in der Stufe keine Anwendung gefunden, die eine Schranke verbessert.
  - (2) Angriff auf ⟨4,2,m⟩ über 6m + 1 hinaus: Gegenprobe gescheitert, S10-05 und S10-06 finden unabhängig für m = 4 in keinem der vier Restfälle einen Widerspruch; die Schranke mit Z_2 stimmt nach beiden Berichten und ist als Zahlenungleichung gleichwertig zu Yangs Ungleichung (2).
  - Benannte, nicht aufgelöste Abweichung zwischen S10-05 und S10-06: Fall (3;6,9) für m = 5; S10-05 lässt dim D_N ≤ 2 offen, S10-06 leitet dim D ≤ 1 her.
- **Feststellung des Orchestrators:** Das Fertig-Kriterium der Stufe 10 ist erfüllt (die Einschätzung liegt vor). Der Orchestrator hält an und berichtet an Justus. Keine Abbruchregel hat gegriffen; kein Merge wurde vom Berechtigungssystem verweigert.
- **Verbrauch Runde 3:** 1 Subagent (S10-08), keine Fremdmodell-Anfrage; aus Git vom letzten Merge der Runde 2 (01:54:38 UTC) bis zum Merge von S10-08 (01:59:53 UTC) etwa 5 Minuten.
- **Verbrauch der Stufe:** 3 von 3 Runden, Subagenten 4, 4 und 1, zusammen 9 (darin die Literaturwache S10-LW und der Prüfer S10-03), keine Fremdmodell-Anfrage. Dauer aus Git: Startnachricht 00:34:01 UTC bis Merge von S10-08 01:59:53 UTC, etwa 1 Stunde 26 Minuten.
- **Von der Schreibhand nachgesehen:** Zwischen `683f34b` (Protokoll 0.12) und `4092e5c` keine Änderung unter `lean/`, `.github/`, an `README.md` oder unter `ergebnisse/` (`git diff --stat` leer).
- Nichts aus Stufe 10 hat einen Status über behauptet. Kein Statuswechsel. Am dritten Eintrag bei Palomar nichts geändert.
- **Offen bei Justus** (in `STATUS.md`): Punkt 20 (abgebrochener Satz in Frage 1 des Protokolls) bleibt; neu die Entscheidung über beide Empfehlungen; die Abweichung zu (3;6,9); der Fehler in Abschnitt 5.4 der Niederschrift S10-01 laut Prüfbericht (nicht berichtigt); Review-Anfragen an Justus lehnt GitHub ab, weil die Pull Requests unter seinem Konto geöffnet werden.

## 30.11.2026 · Fremdmodell-Anfrage außerhalb der Stufen: Vermutung zum Fall δ = 0

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts (Zustimmung „Go“, 30.11.2026, 08:02 MEZ). Der Orchestrator hat daran nicht mitgewirkt. Die Anfrage gehört zu keiner Stufe.

- **Vorlauf:** Justus hat Gemini die Einschätzung der Stufe 10 vorgelegt; der Textauszug der Antwort liegt unter `erkundung/gemini-frage/antwort/schritt-8.txt`. Sie behauptet ein „Stufenlemma“, „Satz 1“ (bei e = 0 ist 3·dim f_0(N) ≤ m) und „Satz 2“ (dim V_0 ≤ 2e − 1 für e ≥ 1) und lässt für m = 5k + 3, r = 24k + 15 einen Restfall „2b“ offen.
- **Vermutung des Chats außerhalb des Projekts:** (M0) aus δ = 0 folgt η = 0; (M1) aus δ = 0 folgt K′ ∩ K^Ω = 0; (M2) 2·d_1 ≤ 3·δ. Dazu eine eigene Rechnung an 31 Verfahren in 93 Normalformen, exakt über ℚ (`erkundung/astra-erweiterung-3/d1test.py`, Ausgabe daneben): kein Verstoß.
- **Anfrage:** eine, an GPT 6.2 Astra über die Bridge, als Batch, 0,69 US-$. Auftrag `erkundung/astra-erweiterung-3/auftrag.md`, Antwort `openrouter/antwort.md`.
- **Inhalt der Antwort, ohne Wertung:** (1) (M0) und (M1) gälten unter (SC) allein. Kern ist die Gleichung a_l·Θ(j) = Σ_i (a_l·b_i − a_i·b_l)·j_i für jedes j ∈ J³_0, deren Summanden in K″ liegen; bei dim K″ = dim K′ + dim J³_0 sei K″ damit ein 𝒜-Modul. (2) (M2) sei falsch; angegeben ist ein Verfahren mit (m, r, δ, d_1) = (1, 6, 1, 2). (3) Stufenlemma, Satz 1 und Satz 2 folgten; im Zusatz zu Satz 1 stehe ein Vorzeichenfehler. (4) Mit Lemma (A), Ungleichung (B), (★) und den Restfällen folge 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) für alle k ≥ 2; für m = 8, r = 39 bleibe ein Restfall mit e = 2.
- **Vom Chat außerhalb des Projekts nachgesehen** (kein Prüfurteil): Die Gleichung in (1) von Hand nachgerechnet. Zweite Rechnung an denselben 93 Normalformen, auch für n = 4 (`m0test.py`, Ausgabe daneben): die Summe K′ + Θ(J_0) ist überall direkt, a_l·Θ(J_0) ⊆ K″ überall erfüllt, und in den 14 Normalformen mit dim K″ = dim K′ + dim J_0 ist η = 0. Die Gegenprobe k = 0 (m = 3, Länge 15, dort gibt es Verfahren) von Hand: die Kette gibt dort keinen Widerspruch.
- **Stand:** Alles ungeprüft und ohne Status. Verbrauch der fünf Anfragen außerhalb der Stufen zusammen: 2,42 US-$.

## 30.11.2026 · Regeländerung durch Justus: Protokoll 0.13

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts, nach seiner Nachricht vom 30.11.2026, 09:08 MEZ, im Wortlaut: „Protokoll freigegeben“. Der Orchestrator hat an dieser Änderung nicht mitgewirkt.

**Anlass:** Nach Stufe 10 liegt als Prosa von Fremdmodellen eine zweite Anwendung des Lemmas über V_0 vor, die eine neue Schranke ergäbe (Einträge vom 30.11.2026). Nichts davon ist geprüft.

**Geändert in `PROTOKOLL.md`:**

- Kopf: Version 0.13
- Abschnitt 3, Stufenwechsel: Stufe 11 ist beschlossen und beginnt mit der Startnachricht von Justus. Danach hält der Orchestrator an
- Abschnitt 3, Stufe 10, Frage 1: der Satz „Ein Prüfer liest die Niederschrift gegen“ ist ausgeschrieben (Punkt 20 in `STATUS.md`); die Stufe ist beendet, die Auslegung des Orchestrators bleibt
- Abschnitt 3: neue Stufe 11. Ziel ist der Lean-Satz `24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)` für 2 ≤ k. Weg in sieben Gliedern; die Glieder 4 bis 6 werden als allgemeiner Satz (K) für alle m und r gefasst. Tor nach Runde 2: Bauplan, unabhängige Nachrechnung der Restfälle mit Gegenproben k = 0 und k = 1, (K1), (K2), (K3) und (K) ohne `sorry`, Wegprüfung, Aussagen-Datei mit Abgleich, Karte der Restklassen als Papierauftrag. Probe nach dem Tor: zweiter Beweis der Aussage von `Fam.kern_fam` aus (K). Sammelzweig `stufe11`. Die Prosa der Fremdmodelle gilt nicht als gegeben
- Abschnitt 6: Zeile der Budgettabelle zu Stufe 11 (zehn Runden, je bis zu sechs Subagenten, höchstens drei Fremdmodell-Anfragen). In Stufe 11 gilt statt Abbruchregel 2 die Fortschrittsregel aus Abschnitt 3
- Abschnitt 11.1: Sammelzweig `stufe11`
- Abschnitt 11.4: Grenze jetzt Stufe 11. Der Orchestrator hält auch beim Fertig-Kriterium von Stufe 11 an

**Geändert in `CLAUDE.md`:** Regel 2 und 3 nennen Stufe 11. Abschnitt für den Orchestrator auf Stufe 11 gebracht.

**Geändert in `STATUS.md`:** Protokollversion, Stufe 11 beschlossen, Vermerk zu den Punkten 20 und 21.

**Nicht geändert:** Abschnitt 5 (mit Programm verglichen, bytegleich). Status aller Behauptungen. README, `ergebnisse/`, `pruefvermerke/`, alle Dateien unter `lean/` und alle Workflows.

**Zu den Empfehlungen der Stufe 10:** Justus hat keinen Angriff auf ⟨4,2,m⟩ beschlossen. Zur Lean-Stufe hat er nach den Fremdmodell-Antworten vom 30.11.2026 anders entschieden als empfohlen; die Einschätzung selbst nennt die Bedingung dafür in Abschnitt 5.3.

## 30.11.2026 · Dritter Eintrag bei Palomar: Kennung nachgetragen

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Der Orchestrator hat daran nicht mitgewirkt.

- **Angabe von Justus** (zwei Bildschirmfotos, 30.11.2026, 08:38 MEZ): Die Statusseite der Einreichung zeigt „Registered in the registry.“, Commit 34e45d2a0e24d2a855e5a5e1efa89273cc0d42a5, Projekt `lean`, `lean/comparatorFamily.json`, `lean/palomarFamily/formalization.yaml`, eingereicht 2026-11-30T00:26:44Z, Prüflauf 46328938142 und den Verweis auf `https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000043&version=1`. Die Eintragsseite zeigt **PALOMAR-2026-11-30-000043, v1**, „Statement dependencies: Mathlib only“, den Titel „A lower bound 24k+11 for the tensor rank of 3x2x(5k+2) matrix multiplication over every field“ und den Anfang des Abstracts.
- **Nicht auf den Fotos:** der Wortlaut der automatischen Durchsicht und die Uhrzeit der Registrierung.
- **Nicht selbst nachgelesen:** Die Eintragsseite lädt nur mit JavaScript; im gelesenen Anfang von `recent.json` (100.000 von rund 455.000 Zeichen, Abruf am 30.11.2026 gegen 05:00 UTC) kam das Repo nicht vor.
- **Geändert:** `README.md` (Statussatz und Abschnitt zur Familie) und `ergebnisse/schranke-familie.md` (letzter Punkt von Abschnitt 5) nennen die Kennung. `STATUS.md` nennt sie im Stand.
- **Nicht geändert:** `pruefvermerke/`, der Status aller Behauptungen, die Tabelle „Hauptergebnisse“ in `STATUS.md`, alle Dateien unter `lean/`, alle Workflows.

## 30.11.2026 · Start Stufe 11 (Schreibhand, aus der Meldung des Orchestrators)

- **Startnachricht von Justus**, 30.11.2026, 08:12:41 UTC (Zeitstempel des Projektchats), im Wortlaut: „Start Stufe 11 nach Protokoll 0.13 (Abschnitt 3). Ziel ist der Lean-Satz MatMulRank.lower_bound_family3. Zehn Runden, je bis zu sechs Subagenten, höchstens drei Fremdmodell-Anfragen an Sol. Tor nach Runde 2.

  Zu den Empfehlungen der Stufe 10: Den Angriff auf <4,2,m> lasse ich. Zur Lean-Stufe habe ich anders entschieden, weil seither eine zweite Anwendung des Lemmas als Prosa vorliegt (Logbuch vom 30.11.). Diese Prosa ist ungeprüft und gilt nicht als gegeben.

  Runde 1: Bauplan, die unabhängige Nachrechnung der Restfälle mit beiden Gegenproben, die Wegprüfung und die Karte der Restklassen. Der Subagent der Nachrechnung sieht weder den Bauplan noch die Texte der Fremdmodelle.

  Der dritte Eintrag ist registriert als PALOMAR-2026-11-30-000043, Version 1. Bitte die Zeile zu B-036 in pruefvermerke/README.md nachführen.

  Am Ende anhalten und berichten.“
- Kopf von `main` beim Start der Arbeit der Schreibhand: `c194805` (Merge von Pull Request 281, 08:12:12 UTC), davor `6481894` (Protokoll 0.13).
- **Durchsicht des Projektgedächtnisses** (Schreibhand, vor der Vergabe von S11-02): Index (Dateizeit 08:15:25 UTC, vom Orchestrator auf Protokoll 0.13 und Stufe 11 gebracht) und alle 19 Einzeleinträge, diese unverändert seit 30.11.2026, 00:36 UTC. Nichts gefunden, was nicht hingehört; nichts geändert. Hinweis wie in Stufe 10: Die sechs Einträge zu `lean/YangBounds/` (Satznamen, Hypothesen) bleiben nach der Entscheidung des Orchestrators vom 30.11.2026 stehen und werden dem Subagenten der Nachrechnung eingeblendet.
- **Sammelzweig `stufe11`** von der Schreibhand im Auftrag des Orchestrators aus `main` bei `c194805` angelegt. Aufnahme in die Workflows (push-Auslöser von `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml`, `comparator.yml`, wie bei `stufe8` in `678d592`): Pull Request 282 an `stufe11` (Zweig `claude/s11-workflows`, Commit `b3c6592`), Merge `7bfcbc4` 08:16:14 UTC. Nichts unter `lean/`, kein Workflow auf `main` geändert.
- **Zeile zu B-036 nachgeführt** in `pruefvermerke/README.md` und gleichlautend in der Tabelle „Hauptergebnisse“ in `STATUS.md`: auf `main` seit dem Merge von `stufe8` (Pull Request 249, `7701b36`, 29.11.2026); bei Palomar registriert als PALOMAR-2026-11-30-000043, Version 1, eingereichter Commit `34e45d2` (Angabe von Justus, 30.11.2026; aus dem Repo heraus nicht im Register gelesen). Von der Schreibhand in Git nachgesehen: `3781880` ist Vorfahr von `7701b36`, dieser von `34e45d2`, dieser von `main`. Der Satz „liegt nicht auf `main`“ in der Prüfvermerk-Spalte ist entfernt. Kein Statuswechsel.
- **Plan des Orchestrators für Runde 1:** S11-01 Bauplan (`lean/prosa/s11_familie3_bauplan.md`, dazu die Vorlage `lean/prosa/s11_wegpruefung_vorlage.md`, an `stufe11`); S11-02 unabhängige Nachrechnung von Glied 2 und 3 mit den Gegenproben k = 0 und k = 1 (`erkundung/s11-02-nachrechnung.md`, an `main`); S11-03 Karte der Restklassen (`erkundung/s11-restklassen.md`, an `main`); Literaturwache S11-LW nach Abschnitt 7 (`lit/WACHE.md`); Wegprüfung S11-W (eine Anfrage an Sol, die der Orchestrator selbst stellt). Vier Subagenten auf die sechs Plätze der Runde; die Schreibhand zählt nicht.
- **Auslegungen des Orchestrators**, im Wortlaut:
  - (a) „Die Literaturwache zählt wie in Stufe 10 als Platz der Runde 1.“
  - (b) „Die Wegprüfung hat nach dem Protokoll die Glieder 3 bis 7 „in der Fassung des Bauplans“ zum Gegenstand und gehört nach Protokoll und Startnachricht in Runde 1. Ich stelle die Anfrage deshalb, sobald der Bauplan auf `stufe11` liegt, in derselben Runde. Die Regel „Aufträge einer Runde hängen nie voneinander ab“ lese ich für die Aufträge an Subagenten; die Anfrage ans Fremdmodell ist kein solcher Auftrag. Eine strengere Lesart (Wegprüfung erst in Runde 2) widerspräche dem Wortlaut der Stufe.“
  - (c) „Der Subagent der Nachrechnung ist kein unabhängiger Sucher im Sinn von Abschnitt 4 (in Stufe 11 läuft keiner) und heißt nicht „blind“. Ich behandle ihn bei den Leseregeln trotzdem wie einen: nur `CLAUDE.md`, die Problemstellung im Auftrag und eine Positivliste mit genauen Pfaden; `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, der Bauplan und die drei Ordner der Fremdmodelle sind für ihn gesperrt, weil Logbuch und Protokoll deren Inhalt wiedergeben. Deshalb auch die Durchsicht des Gedächtnisses vorab.“
  - (d) „Runde 1 enthält genau die vier von Justus genannten Dinge und die Literaturwache. Die Punkte 3 und 5 des Tors ((K1), (K2), (K3), (K) in Lean und die Aussagen-Datei) folgen in Runde 2.“
- Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 1: Bitte um Merge (Schreibhand, aus der Meldung des Orchestrators)

- Das Berechtigungssystem hat den Threads S11-02 und S11-03 den Merge ihrer Pull Requests an `main` verweigert (Pull Request 284, `erkundung/s11-02-nachrechnung.md`; Pull Request 286, `erkundung/s11-restklassen.md`). Kein Umweg.
- Der Orchestrator hat Justus am 30.11.2026 um 08:28 UTC im Projektchat einmal für diese Runde um den Merge von Pull Request 284 und Pull Request 286 gebeten (Protokoll 11.2). Niemand merget sie über einen anderen Thread.
- Der Eintrag zur übrigen Runde 1 folgt nach der Antwort der Wegprüfung.

## 30.11.2026 · Stufe 11, Runde 1 abgeschlossen, Vergabe Runde 2 (Schreibhand, aus den Meldungen des Orchestrators)

- **Geliefert** (Zeiten aus Git, UTC; Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S11-LW Literaturwache | 285 an `main` | `76269bc` 08:18:42, `43cccb6` 08:20:54, `6c44217` 08:21:28 | `c22042d` 08:21:58 |
  | S11-02 Nachrechnung | 284 an `main` | `ed6c965` 08:18:52, `75efc0e` 08:20:20 | offen |
  | S11-03 Karte der Restklassen | 286 an `main` | `fc12e6d` 08:22:33 | offen |
  | S11-01 Bauplan | 287 an `stufe11` | `064b730` 08:29:04, `66eb89d` 08:29:56 | `920e678` 08:30:30 |

  S11-LW ändert nur `lit/WACHE.md`; S11-01 nur `lean/prosa/s11_familie3_bauplan.md` und `lean/prosa/s11_wegpruefung_vorlage.md`. Pull Request 284 bringt `erkundung/s11-02-nachrechnung.md` und `erkundung/s11-02/restfaelle.py`, Pull Request 286 `erkundung/s11-restklassen.md` und vier Dateien unter `erkundung/s11-03/`. Beide sind offen; das Berechtigungssystem hat den Threads den Merge verweigert, die Bitte an Justus steht im Eintrag davor.
- **S11-LW:** Kein Fund zum Ziel, Abbruchregel 3 greift nicht. ECCC ohne geänderte Kennung „Empty reply“, www.palomar-registry.org 403, kein Umweg. Dritter Eintrag im Register gelesen; von der Schreibhand in `lit/WACHE.md` nachgesehen: `versions/PALOMAR-2026-11-30-000043.json` → 200, eine Version, `"status": "registered"`, `"version": 1`; laut Zusammenfassung `published_at` 2026-11-30T05:58:59Z, Commit `34e45d2a…`, Satz `MatMulRank.lower_bound_family`. Die Zeile zu B-036 in `pruefvermerke/README.md` und in `STATUS.md` ist entsprechend ergänzt.
- **S11-02:** Eingeblendet waren dem Subagenten der Index und (Nachtrag) `hk-verfahren-a10`, `verfahren-datenformat`, `pruefer-python-s1-07`, `pruefer-rust`, `pruefer-abgleich-s1-20`; er heißt nicht „blind“. Aus der Meldung: drei Restfälle für k ≥ 1; dim K″ liegt jeweils auf dim K′ + dim J³_0 fest; mit (K) als Annahme schließt der Weg alle Restfälle genau für k ≥ 2; k = 0 kein Widerspruch; k = 1 schließt nur R1. Θ(J³_0) ⊆ K″ steht in den Dateien seiner Positivliste nicht als allgemeiner Satz. **Feststellung des Orchestrators:** Die Nachrechnung nennt keinen Restfall, den der Weg für k ≥ 2 nicht schließt.
- **S11-03:** Karte ohne Status; Inhalt in der Datei nach dem Merge.
- **S11-01:** 15 Aussagen D-01 bis D-15, keine Lücke gemeldet, Wortlaut von (K) wie im Protokoll. Abweichungen der Form bei (K1) und (K2), im Wortlaut aus Abschnitt 6.5 des Bauplans: „**(K1)** enthält über das Protokoll hinaus l = 0 (also Θ(J³_0) ⊆ K″), die Disjunktheit und die Ungleichung dim K′ + dim J³_0 ≤ dim K″. Grund: Glied 3 braucht diese Ungleichung, und sie steht im selben Beweis. Der Inhalt aus dem Protokoll (a_l·Θ(j) ∈ K″ für l = 1, 2; Abschluss bei Gleichheit) ist enthalten, nicht abgeschwächt.“ „**(K2)** steht als `2 * r ≤ 2 * finrank K (Kpp alg) + (Yset alg).card` statt 2·(r − dim K″) ≤ |Y|. Grund: keine abgeschnittene Subtraktion in ℕ. Gleichwertig, weil dim K″ ≤ r (`Submodule.finrank_le`, `Module.finrank_fin_fun`).“
- **S11-W (Wegprüfung):** eine Anfrage an GPT 6.2 Sol, Denkstufe high, Batch, abgegeben um 08:31 UTC, Kennung `openrouter:batch-1796027465-c2WjMcI9rXjag6IAG3S4`. Eingelesen nur `lean/prosa/s11_wegpruefung_vorlage.md` bei `920e678`. Frage: „An welcher Stelle folgt ein Schritt nicht?“, ohne Vorgeschichte, erwünschtes Ergebnis oder Urteile. Batch fertig 08:32 UTC, 0,01 US-$, 9.054 Tokens, finish_reason stop. Antwort abgelegt von der Bridge auf dem Hilfszweig `s11-wegpruefung-antwort` (aus `main`), `erkundung/s11-wegpruefung/openrouter/antwort.md`, Commit `a85c8ba` 08:36:27 UTC; abgeholt vom Orchestrator um 08:36 UTC. Die Schreibhand bringt nur diese Datei mit einem eigenen Pull Request nach `main`. Inhalt ohne Wertung: „Ich finde in Abschnitt 4 keinen logisch ungültigen Schritt“; genannt wird ein Vorwärtsverweis in 4.1, Schritt (3.2), auf Glied 4 (ii), ausdrücklich „kein Zirkelschluss“; ein Punkt in (5.3) „knapp, aber korrekt“. **Feststellung des Orchestrators:** Die Antwort nennt keine Stelle, an der ein Schritt nicht folgt, also keine gemeldete Lücke; das ändert keinen Status und ersetzt keinen Lean-Beweis. Den Hilfszweig merget der Orchestrator nicht.
- **Sammelzweig `stufe11`:** Läufe auf `7bfcbc4` (Aufnahme in die Workflows): Bau 46380247231, Comparator 46380247363 und Zweitlauf B-016 46380247170 success; Zweitlauf 46380247163 lief beim Eintrag noch. Auf `920e678` (Bauplan): Bau 46382305316 success, Comparator 46382305562 und Zweitlauf 46382305203 liefen noch.
- **Fortschritt Runde 1** nach der Regel der Stufe (vor dem Gerüst), Angabe des Orchestrators: Punkt 1 (Bauplan) und Punkt 2 (Nachrechnung, Pull Request offen) liegen neu vor. Keine Lücke gemeldet.
- **Verbrauch Runde 1:** 4 Subagenten (S11-LW, S11-01, S11-02, S11-03), 1 Fremdmodell-Anfrage (1 von 3, 0,01 US-$). Dauer aus Git: Startnachricht 08:12:41 UTC bis zum letzten Merge der Runde (`920e678`, 08:30:30 UTC) etwa 18 Minuten; die Antwort der Wegprüfung kam um 08:36:27 UTC. Pull Request 284 und 286 sind noch offen und warten auf Justus.
- **Vergabe Runde 2** (Orchestrator, 08:37 UTC), zwei Subagenten, beide an `stufe11`:
  - S11-04 Satz (K): D-01 bis D-04 (`Fam3K1.lean`, `Fam3K2.lean`, `Fam3K3.lean`, `Fam3SatzK.lean`, Zeilen im Axiom-Bericht, Bericht `lean/prosa/s11_04_bericht.md`) in einem Auftrag, wie Abschnitt 11.2 des Bauplans begründet (kein Schnitt ohne Abhängigkeit innerhalb der Runde liefert (K) selbst).
  - S11-05 Aussagen-Datei `lean/MatMulRank/ChallengeFamily3.lean` mit Definitionsvergleich im Workflow (Bericht `lean/prosa/s11_05_bericht.md`).
  - Der Aussagen-Abgleich folgt in Runde 3, weil er an der Aussagen-Datei hängt.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 2 abgeschlossen, Tor erreicht, Vergabe Runde 3 (Schreibhand, aus den Meldungen des Orchestrators)

- **Merge-Bitte aus Runde 1 erledigt:** Justus hat Pull Request 284 (S11-02, Merge `6a97522`, 08:47:15 UTC) und Pull Request 286 (S11-03, Merge `ea3e613`, 08:47:33 UTC) nach `main` gemergt.
- **Geliefert** (Zeiten aus Git, UTC; Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S11-05 Aussagen-Datei | 291 an `stufe11` | `fedb3f6` 08:38:33, `c12168c` 08:41:59 | `7c18ccd` 08:46:09 |
  | S11-04 Satz (K) | 292 an `stufe11` | `c80ae98` 08:40:55, `bb0dbba` 08:41:41, `3a3f557` 08:48:34, `da54d16` 08:48:55, `3e21ed3` 08:49:35, `203b141` 08:50:22 | `8301e74` 08:55:35 |

  S11-05 ändert `lean/MatMulRank/ChallengeFamily3.lean`, `lean_report.py`, `.github/workflows/lean-project.yml` und `lean/prosa/s11_05_bericht.md`. S11-04 ändert `lean_report.py`, `lean/YangBounds/Axioms.lean`, `lean/YangBounds/Fam3K1.lean`, `Fam3K2.lean`, `Fam3K3.lean`, `Fam3SatzK.lean` und `lean/prosa/s11_04_bericht.md`.
- **S11-05:** Aussage `MatMulRank.lower_bound_family3` in `lean/MatMulRank/ChallengeFamily3.lean` (Zeile 99, `sorry` in Zeile 101 bei `fedb3f6`), mit Definitionsvergleich im Workflow. Lokal nicht gebaut; laut Bericht weist der Proxy `lakecache.blob.core.windows.net` mit 403 ab, `mathlib4.lean-lang.org` und `reservoir.lean-lang.org` waren nicht erreichbar. Als Bau gilt nach dem Auftrag der Lauf in Actions. Kein Umweg.
- **S11-04:** `YangBounds.Fam3.k1`, `k2`, `k3` und `satzK` ohne `sorry`, ohne eigenes Axiom, ohne `native_decide` (Angabe des Berichts). Lokal gebaut mit der Toolchain `v4.36.0` von `github.com/leanprover/lean4/releases` und dem Mathlib-Cache von `cache.mathlib.org`; `github.com/leanprover/elan/releases/latest` antwortete mit 403, `releases.lean-lang.org` nicht, beides nicht gebraucht. Eingeblendet waren ihm der Index des Gedächtnisses und `lean-yang-bounds`, `lean-upper-3x2x6`, `lean-build-cloud`, `git-regeln`.
- **Bau auf `stufe11` bei `8301e74`**, von der Schreibhand im Log nachgesehen (Lauf 46385874065, Job 141735929554, success): „commit: 8301e749a12fc5bc54c36516a12560d408797068“; „shared definitions and imports identical in all four statement files“; „Build completed successfully (4395 jobs).“; „SORRY: 0 declaration(s)“ und „SORRY: 0 'sorry' token(s)“; „INTENDED: 4 declaration(s) and 4 token(s)“; „'YangBounds.Fam3.satzK' depends on axioms: [propext, Classical.choice, Quot.sound]“; „AXIOM-RESULT|YangBounds.Fam3.k1|propext, Classical.choice, Quot.sound“; „TOTAL: STANDARD=128“. Pull-Request-Lauf 46385144390 (Job 141733604694) auf `203b141` success.
- **Weitere Läufe auf `stufe11`** (Stand 09:02 UTC): Zweitlauf 46380247163 auf `7bfcbc4` success (08:16 bis 08:44 UTC). Auf `920e678`: Comparator 46382305562 success, Zweitlauf 46382305203 läuft seit 08:44 UTC. Auf `7c18ccd`: Bau 46384537844 und Comparator 46384537888 success, Zweitlauf 46384537942 abgebrochen (Concurrency-Gruppe `zweitlauf-refs/heads/stufe11`, `cancel-in-progress: false`; ein wartender Lauf wird vom nächsten ersetzt). Auf `8301e74`: Zweitlauf 46385874158 wartet hinter 46382305203, Comparator 46385874230 läuft. Ergebnisse trägt die Schreibhand nach.
- **Feststellung des Orchestrators**, im Wortlaut: „Das Tor nach Runde 2 ist erreicht“.
- **Fortschritt Runde 2**, Angabe des Orchestrators: Punkt 3 des Tors ((K) in Lean ohne `sorry`) und der erste Teil von Punkt 5 (Aussagen-Datei) liegen neu vor.
- **Verbrauch Runde 2:** 2 Subagenten (S11-04, S11-05), keine Fremdmodell-Anfrage (weiter 1 von 3). Dauer aus Git: Vergabe 08:37 UTC bis zum letzten Merge der Runde (`8301e74`, 08:55:35 UTC) etwa 19 Minuten.
- **Vergabe Runde 3** (Orchestrator, 08:59 UTC), an `stufe11`:
  - S11-06 Gerüst: D-05 bis D-09 mit `sorry`, D-10 bis D-13 und D-15 zusammengesetzt, `lean/comparatorFamily3.json`, Bericht `lean/prosa/s11_06_geruest.md`.
  - S11-07 Probe D-14: `lean/YangBounds/Fam3Probe.lean`, Bericht `lean/prosa/s11_07_probe.md`.
  - Es folgen der Prüfer S11-08 und die Sol-Anfrage 2 von 3 (Aussagen-Abgleich).
- **Vorbereitung S11-08:** Durchsicht des Gedächtnisses durch die Schreibhand ohne Fund, der nicht dorthin gehört (gemeldet). Neue Datei `behauptungen/B-037.md` (nur Aussage, Herkunft, Artefakt) und `pruefvermerke/B-037.md` (Status vermutet), Zeile B-037 in `pruefvermerke/README.md`; Pull Request 293, Commit `172ee79`, Merge `c42219d` auf `main`.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 3: Aussagen-Abgleich zu B-037 (Schreibhand, aus der Meldung des Orchestrators)

- **Sol (Anfrage 2 von 3):** GPT 6.2 Sol, Denkstufe high, Batch `openrouter:batch-1796029198-yVh8zNFSIRmjhRSBGoD0`, abgegeben 08:59 UTC, fertig 09:01 UTC, abgeholt 09:06 UTC, 3.489 Tokens, unter 0,01 US-$, finish_reason stop. Eingelesen nur `lean/MatMulRank/ChallengeFamily3.lean` bei `fedb3f6`; mitgegeben nur die Aussage in Worten, kein Urteil, kein erwünschtes Ergebnis, keine Vorgeschichte. Antwort auf dem Hilfszweig `s11-abgleich-antwort`, `erkundung/s11-abgleich/openrouter/antwort.md`, Commit `e5df3dc` (09:06:16 UTC). Urteil im Wortlaut: „stimmt überein“. Von der Schreibhand bytegleich nach `main` gebracht: Pull Request 298, Commit `dc4dcf1`, Merge `f9f2edd`. Den Hilfszweig merget niemand.
- **Prüfer S11-08:** Urteil im Wortlaut „stimmt überein“, Bericht `pruefer/berichte/s11-08-abgleich.md`, Commit `c5699cd` (09:02:36 UTC), Pull Request 295 an `main`, offen: Das Berechtigungssystem hat ihm den Merge verweigert, kein Umweg; der Orchestrator bittet Justus in der Merge-Bitte dieser Runde darum. Eingeblendet waren ihm der Index und der Eintrag `lean-yang-bounds`. Zwei kleine Abweichungen laut Bericht, ohne Einfluss auf die Aussage: Job 141727970806 baute den Merge-Commit `5b10692` mit gleichem Baum statt `fedb3f6` selbst; ein Kommentar am BEGIN-Marker nennt andere Dateien als der Docstring. Der Prüfer hat die Antwort von Sol nicht gesehen; die Anfrage an Sol war vor seinem Urteil abgegeben und enthielt es nicht.
- **Feststellung des Orchestrators**, im Wortlaut: „5.1 Punkt 3 ist für die Aussage von `lower_bound_family3` von beiden Lesern unabhängig bestätigt. Status von B-037 bleibt vermutet, bis der Endsatz bewiesen und nach 5.1 vollständig geprüft ist.“
- `pruefvermerke/B-037.md` führt beide Urteile getrennt; Zeile B-037 in `pruefvermerke/README.md` nachgeführt.
- S11-06 und S11-07 laufen noch; der Runden-Eintrag folgt. Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 3: Bitte um Merge (Schreibhand, aus der Meldung des Orchestrators, in Git nachgesehen)

- **Pull Request 295** (S11-08, `pruefer/berichte/s11-08-abgleich.md`, Kopf `c5699cd`): Der Orchestrator hat Justus um 09:14 UTC um den Merge gebeten. Justus hat ihn gemergt, Merge `9dacd71`, 09:17:14 UTC.
- **Pull Request 297** (S11-06 Gerüst, an `stufe11`, Kopf `1169e79`): Das Berechtigungssystem hat dem Thread den Merge verweigert (Meldung an den Orchestrator 09:19 UTC). Kein Umweg über einen anderen Thread. Der Orchestrator hat Justus um 09:20 UTC in einem Nachtrag zu derselben Bitte um den Merge gebeten. Stand beim Eintrag: offen.
- **Vermerk des Orchestrators**, im Wortlaut: „Das sind zwei Nachrichten in einer Runde; nach 11.2 wäre zu sammeln gewesen. Ich hatte PR 295 nicht zurückgehalten, bis S11-06 geliefert war. Ohne den Merge von PR 297 kann Runde 4 nicht beginnen; kein Umweg über einen anderen Thread.“
- Pull Request 294 (S11-07, an `stufe11`) ist bereits gemergt: Merge `5a3b8a8`, 09:12:07 UTC, durch Justus. Der Runden-Eintrag zu Runde 3 folgt nach dem Merge von Pull Request 297.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 3 abgeschlossen, Vergabe Runde 4 (Schreibhand, aus den Meldungen des Orchestrators, in Git und Actions nachgesehen)

- **Geliefert** (Zeiten aus Git, UTC; Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S11-07 Probe D-14 | 294 an `stufe11` | `b998fac` 09:01:26, `ac45ab0` 09:02:04, `ec3b494` 09:03:46, `bc361fa` 09:08:21 | `5a3b8a8` 09:12:07 (Justus) |
  | S11-08 Prüfer Aussagen-Abgleich | 295 an `main` | `c5699cd` 09:02:36 | `9dacd71` 09:17:14 (Justus) |
  | S11-06 Gerüst | 297 an `stufe11` | `f1b4ec9` 09:01:58, `9ca608e` 09:01:58, `deb87a9` 09:04:56, `c871cdf` 09:05:49, `4252667` 09:10:14, `1169e79` 09:15:23 (Merge von `stufe11` in den Zweig) | `7945e06` 10:14:07 (Justus) |

  S11-07 ändert `lean/YangBounds/Fam3Probe.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py` und `lean/prosa/s11_07_probe.md`. S11-06 ändert `lean/YangBounds/Fam3Frame.lean`, `Fam3Restfall.lean`, `Fam3J30.lean`, `Fam3Spaces.lean`, `Fam3Kpp.lean`, `Fam3Kern.lean`, `Fam3Endsatz.lean`, `lean/MatMulRank/Family3Check.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/comparatorFamily3.json`, `lean/Axioms.lean`, `.github/scripts/lean_report.py` und `lean/prosa/s11_06_geruest.md`. S11-08 ändert nur `pruefer/berichte/s11-08-abgleich.md`.
- **S11-07:** `YangBounds.Fam3.kern_fam_via_K` ohne `sorry`, nur Standard-Axiome; benutzt laut Meldung direkt `Fam3.satzK`, `Fam.kpp_fam`, `Fam.spaces_fam`, mittelbar `Fam.restfall_fam`, `S8.kpp_dim_bound_alg`; nicht `Fam.kern_fam`, `Fam.satzG_G0_G3_fam`, `Fam.G4'_fam`, `Fam.local_fam`. Von der Schreibhand im Log nachgesehen (Lauf 46387751953, Job 141742258416, auf dem Merge-Commit `bcaa91a`): „SORRY: 0 declaration(s)“, „SORRY: 0 'sorry' token(s)“, „'YangBounds.Fam3.kern_fam_via_K' depends on axioms: [propext, Classical.choice, Quot.sound]“. Die Probe ändert keinen Status.
- **S11-06:** D-05 bis D-09 mit `sorry` (in `Fam3Frame.lean`, `Fam3Restfall.lean`, `Fam3J30.lean`, `Fam3Spaces.lean`, `Fam3Kpp.lean`), D-10 bis D-13 und D-15 zusammengesetzt. Abweichungen im Wortlaut laut Meldung: nur `range` zu `LinearMap.range` (D-06, D-07) und ausgeschriebene Bindungstypen. Keine Lücke gemeldet. Workflows unverändert; `comparatorFamily3.json` kommt erst in die Schleife von `comparator.yml`, wenn kein `sorry` mehr offen ist. Von der Schreibhand im Log nachgesehen (Lauf 46388816888, Job 141745827159, auf dem Merge-Commit `e42b49e`): „SORRY: 5 declaration(s)“, „SORRY: 5 'sorry' token(s)“, „TOTAL: SORRY=10, STANDARD=129“, „SKELETON <3,2,5k+3> (D-01 to D-15): 10 with sorryAx, 4 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14“. Die Zeile zählt 14 Aussagen; D-14 steht nach Angabe des Orchestrators getrennt (Probe S11-07, ohne `sorry`).
- **S11-08 und Sol (Anfrage 2 von 3):** wie im Eintrag „Aussagen-Abgleich zu B-037“ oben; beide Urteile im Wortlaut „stimmt überein“, getrennt in `pruefvermerke/B-037.md`.
- **Merge-Bitte:** wie im Eintrag „Bitte um Merge“ oben. Justus hat Pull Request 297 um 10:14:07 UTC gemergt.
- **Läufe auf `stufe11`** (von der Schreibhand nachgesehen):
  - `920e678`: Zweitlauf 46382305203 success (Job 141730431574, 08:44 bis 09:06 UTC).
  - `8301e74`: Zweitlauf 46385874158 success (Job 141741029401, 09:06 bis 09:39 UTC, „lines with 'error': 0“, lean4checker auch über `MatMulRank.ChallengeFamily3`); Comparator 46385874230 success (Job 141737646729, Paare 327 und fam mit con-ron „OK“).
  - `5a3b8a8`: Bau 46388313234, Comparator 46388313557 und Zweitlauf 46388313261 success (Zweitlauf bis 10:13 UTC).
  - `7945e06`: Bau 46398074577, Comparator 46398074600 und Zweitlauf 46398074791 laufen seit 10:14 UTC. Ergebnisse trägt die Schreibhand nach.
- **Fortschritt Runde 3** nach der Regel der Stufe, Angabe des Orchestrators: Das Gerüst liegt neu auf `stufe11`, der Aussagen-Abgleich (Punkt 5 des Tors) ist vollständig. Stand der Aussagen des Gerüsts laut Summenzeile: 10 mit `sorryAx`, 4 ohne, von 14; dazu D-14 ohne.
- **Verbrauch Runde 3:** 3 Subagenten (S11-06, S11-07, S11-08), 1 Fremdmodell-Anfrage (2 von 3 verbraucht). Dauer aus Git: Vergabe 08:59 UTC bis zum Merge von Pull Request 297 (`7945e06`, 10:14:07 UTC) etwa 75 Minuten. Davon Arbeit bis zur Merge-Bitte um 09:20 UTC etwa 21 Minuten (letzter Commit der Runde `1169e79` 09:15:23 UTC), Wartezeit auf den Merge von Pull Request 297 09:20 bis 10:14 UTC etwa 54 Minuten.
- **Vergabe Runde 4** (Orchestrator, 10:15 UTC), fünf Subagenten, alle an `stufe11`, jeder nur seine Datei und seinen Bericht:
  - S11-09 D-05 `lean/YangBounds/Fam3Frame.lean`
  - S11-10 D-06 `lean/YangBounds/Fam3Restfall.lean`
  - S11-11 D-07 `lean/YangBounds/Fam3J30.lean`
  - S11-12 D-08 `lean/YangBounds/Fam3Spaces.lean`
  - S11-13 D-09 `lean/YangBounds/Fam3Kpp.lean`
  - Begründung des Orchestrators, im Wortlaut: „Keiner hängt am Ergebnis eines anderen: D-08 und D-09 benutzen die Aussagen der anderen, solange sie `sorry` tragen (Bauplan 11.3).“
- Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 4: Bitte um Merge (Schreibhand, aus der Meldung des Orchestrators, in Git nachgesehen)

- **Pull Request 304** (S11-09, D-05 `Fam3.no_zero_forms_fam3`, an `stufe11`, Kopf `269f692`): Das Berechtigungssystem hat dem Thread den Merge verweigert. Kein Umweg über einen anderen Thread. Der Orchestrator hat Justus am 30.11.2026 um 10:41 UTC einmal für diese Runde um den Merge gebeten (Protokoll 11.2). Stand beim Eintrag: offen.
- Lauf auf dem Pull Request, von der Schreibhand im Log nachgesehen (Lauf 46399600168, Job 141782317183, success, Merge-Commit `a73aa83`): „'YangBounds.Fam3.no_zero_forms_fam3' depends on axioms: [propext, Classical.choice, Quot.sound]“; Summenzeile „SKELETON <3,2,5k+3> (D-01 to D-15): 8 with sorryAx, 6 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14“ (gebaut gegen einen Stand von `stufe11` vor den Merges von Pull Request 303, 305 und 306).
- Die übrigen Pull Requests der Runde 4 sind gemergt: 302 (`4bf35e0`, 10:22:44 UTC), 303 (`358fd08`, 10:27:25 UTC), 305 (`b872d0b`, 10:29:15 UTC), 306 (`e0aabfa`, 10:41:12 UTC). Der Runden-Eintrag zu Runde 4 folgt nach dem Merge von Pull Request 304.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 11, Runde 4 abgeschlossen, Vergabe Runde 5 (Schreibhand, aus den Meldungen des Orchestrators, in Git und Actions nachgesehen)

- **Geliefert** (Zeiten aus Git, UTC; alle an `stufe11`; Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Aussage | Pull Request | Commits | Merge |
  |---|---|---|---|---|
  | S11-10 | D-06 `Fam3.restfall_fam3` | 302 | `1fd26d3` 10:18:11, `0c14f26` 10:18:24 | `4bf35e0` 10:22:44 |
  | S11-13 | D-09 `Fam3.kpp_fam3` | 303 | `de2942a` 10:16:05, `63f83e8` 10:18:48, `de726cf` 10:22:56 (Merge von `stufe11`), `40ea28f` 10:23:03 | `358fd08` 10:27:25 |
  | S11-11 | D-07 | 305 | `87c4198` 10:19:19, `d963c6c` 10:19:57, `94f7352` 10:24:28 (Merge von `stufe11`), `d52cf62` 10:24:36 | `b872d0b` 10:29:15 |
  | S11-12 | D-08 `Fam3.spaces_fam3` | 306 | `fdaf946` 10:20:58, `bff0c4e` 10:21:22, `ff4dc26` 10:25:35 (Merge von `stufe11`), `6168d6f` 10:31:54, `7ac2f2a` 10:36:12 (Merge von `stufe11`), `23fb9c0` 10:36:19 | `e0aabfa` 10:41:12 |
  | S11-09 | D-05 `Fam3.no_zero_forms_fam3` | 304 | `2549986` 10:16:27, `4cc570c` 10:18:56, `71c1715` 10:23:44, `269f692` 10:23:45 (Merge von `stufe11`) | `c3bd427` 11:21:53 (Justus) |

  Jeder Pull Request ändert nur seine Datei unter `lean/YangBounds/` (`Fam3Restfall.lean`, `Fam3Kpp.lean`, `Fam3J30.lean`, `Fam3Spaces.lean`, `Fam3Frame.lean`) und seinen Bericht `lean/prosa/s11_NN_bericht.md`.
- Laut Meldung überall: Wortlaut der Aussagen unverändert, keine Lücke gemeldet. S11-12 waren der Index, `lean-yang-bounds` und `git-regeln` eingeblendet. Jobs auf den Pull Requests laut Meldung: 141779448477 (302), 141781939510 (303), 141782765808 (305), 141789130236 (306), 141782317183 (304).
- **Bau auf `stufe11` bei `c3bd427`**, von der Schreibhand im Log nachgesehen (Lauf 46408643313, Job 141813437176, success), im Wortlaut: „commit: c3bd427a216b726ebc45c54c211860af43665a5d“; „Build completed successfully (4415 jobs).“; „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“; „SORRY: 0 'sorry' token(s) in the sources outside comments“; „'YangBounds.Fam3.satzK' depends on axioms: [propext, Classical.choice, Quot.sound]“; „'YangBounds.Fam3.lower_bound_family3' depends on axioms: [propext, Classical.choice, Quot.sound]“; „'MatMulRank.lower_bound_family3' depends on axioms: [propext, Classical.choice, Quot.sound]“; „TOTAL: STANDARD=139“; „SKELETON <3,2,5k+3> (D-01 to D-15): 0 with sorryAx, 14 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14“. Zweitlauf 46408643229 und Comparator 46408643257 auf `c3bd427` liefen beim Eintrag noch; sie gehören zum Schlusslauf S11-14.
- **Läufe auf `7945e06`** (Merge der Runde 3): Bau 46398074577, Comparator 46398074600 und Zweitlauf 46398074791 success (Zweitlauf bis 10:48 UTC).
- **Fortschritt Runde 4**, Angabe des Orchestrators: vier Aussagen des Gerüsts neu ohne `sorryAx` auf `stufe11` (D-06 bis D-09), D-05 mit dem Merge von Pull Request 304. Nach dem Bau auf `c3bd427` steht die Summenzeile bei 0 mit `sorryAx`, 14 ohne, von 14.
- **Verbrauch Runde 4:** 5 Subagenten (S11-09 bis S11-13), keine Fremdmodell-Anfrage (weiter 2 von 3). Dauer aus Git: Vergabe 10:15 UTC bis zum Merge von Pull Request 304 (`c3bd427`, 11:21:53 UTC) etwa 67 Minuten. Davon Arbeit bis zur Merge-Bitte um 10:41 UTC etwa 26 Minuten (letzter Commit der Runde `23fb9c0` 10:36:19 UTC), Wartezeit auf den Merge von Pull Request 304 10:41 bis 11:22 UTC etwa 41 Minuten.
- **Vergabe Runde 5** (Orchestrator, 11:23 UTC), ein Subagent: S11-14 Schlusslauf, Bericht `lean/prosa/s11_14_schlusslauf.md`. Er nimmt `lean/comparatorFamily3.json` in die Schleife von `comparator.yml` auf und belegt Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Merge-Commit, dazu die Bytegleichheit der Aussagen-Datei mit `fedb3f6`.
- Kein Statuswechsel; der Orchestrator meldet ihn nach dem Schlusslauf.

## 30.11.2026 · Stufe 11, Runde 5 und Ende der Stufe (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **Geliefert:** S11-14 Schlusslauf, an `stufe11`:

  | Pull Request | Inhalt | Commits | Merge |
  |---|---|---|---|
  | 308 | Paar `fam3` in `comparator.yml`, Ergänzungen in `zweitlauf.yml`, Bericht `lean/prosa/s11_14_schlusslauf.md` | `a7b685a` 11:23:41 | `ba6273f` 11:52:42 |
  | 310 | Bericht um die Läufe auf dem Merge-Commit ergänzt (nur `lean/prosa/s11_14_schlusslauf.md`) | `2a6b1b5` 12:29:04 | `76fdf7c` 12:33:24 |

- **Läufe auf `ba6273f`**, von der Schreibhand im Log nachgesehen (Wortlaut in `pruefvermerke/B-037.md`):
  - Bau 46413313532, Job 141829549336, success: „SORRY: 0 declaration(s)“, „SORRY: 0 'sorry' token(s)“, „AXIOM-RESULT|MatMulRank.lower_bound_family3|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=139“, „SKELETON <3,2,5k+3> (D-01 to D-15): 0 with sorryAx, 14 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14“.
  - Zweitlauf 46413313393, Job 141829548450, success: „L4C-SUMMARY|checked=95|ok=95|failed=0“, „L4C-FRESH|MatMulRank.SolutionFamily3|exit=0“, „lines with 'error': 0“.
  - Comparator 46413313516, Job 141829549595, success: „COMPARATOR-SUMMARY|fam3|MatMulRank.ChallengeFamily3|MatMulRank.SolutionFamily3|OK“, Gegenprobe ohne `Classical.choice` mit exit=1.
  - `ChallengeFamily3.lean` auf `ba6273f` bytegleich mit `fedb3f6` (sha256 `8a9e9b6f…adfb`). Laut Bericht S11-14: Satzkopf der Lösung zeichengleich, kein eigenes Axiom, kein `native_decide`; von der Schreibhand nachgesehen: kein `axiom`-Befehl in den Family3- und Fam3-Dateien, `native_decide` nur in Kommentaren; `lean/` auf `main` seit `c194805` unverändert.
  - Weitere Läufe: Zweitlauf 46408643229 und Comparator 46408643257 auf `c3bd427` success. Auf `76fdf7c` liefen Bau, Comparator und Zweitlauf beim Eintrag noch (46419778989, 46419778915, 46419779203).
- **Hinweis des Orchestrators:** Der Bericht S11-06 ist in dem Punkt überholt, dass das Paar nicht in der Schleife sei; nicht geändert.
- **Statuswechsel, vom Orchestrator gesetzt:** B-037 (`MatMulRank.lower_bound_family3`, 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) für jeden Körper K und k ≥ 2) erhält den Status **geprüft** nach 5.1, auf `stufe11` bei `ba6273f`: Punkt 1 und 2 durch Bau und Axiom-Bericht, Punkt 3 durch die unabhängigen Urteile von S11-08 und GPT 6.2 Sol an der bytegleichen Aussagen-Datei, Punkt 4 durch die Läufe in Actions, dazu Zweitlauf und Comparator. Stand: liegt auf `stufe11`, nicht auf `main`; Merge nach `main` und öffentliche Nennung nur nach Freigabe von Justus; kein Mensch vom Fach hat den Beweis gelesen. Zwischenaussagen, auch Satz (K) und die Probe, erhalten keinen Status. Eingetragen in `pruefvermerke/B-037.md`, `pruefvermerke/README.md` und in der Tabelle in `STATUS.md`.
- **Feststellung des Orchestrators:** Das Fertig-Kriterium der Stufe 11 ist erfüllt (Endsatz nach 5.1 geprüft). Der Orchestrator hält an und berichtet.
- **Verbrauch Runde 5:** 1 Subagent (S11-14), keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe 11:23 UTC bis zum Schluss-Commit `ba6273f` (11:52:42 UTC) etwa 30 Minuten, bis zum Merge des Berichts (`76fdf7c`, 12:33:24 UTC) etwa 70 Minuten.
- **Verbrauch der Stufe:** 5 von 10 Runden; Subagenten 4, 2, 3, 5, 1, zusammen 15; 2 von 3 Fremdmodell-Anfragen (beide Sol, zusammen etwa 0,02 US-$); keine Lücke gemeldet, keine Abbruchregel gegriffen; Tor nach Runde 2 erreicht. Merge-Bitten an Justus: Runde 1 (PR 284, 286), Runde 3 (PR 295, Nachtrag PR 297), Runde 4 (PR 304).
- **Dauer der Stufe aus Git:** Startnachricht 08:12:41 UTC bis zum Schluss-Commit `ba6273f` 11:52:42 UTC etwa 3 Stunden 40 Minuten, bis zum Merge des Berichts `76fdf7c` 12:33:24 UTC etwa 4 Stunden 21 Minuten. Davon Wartezeit auf Merges durch Justus, die eine Runde aufhielt: Runde 3 09:20 bis 10:14 UTC (etwa 54 Minuten), Runde 4 10:41 bis 11:22 UTC (etwa 41 Minuten), zusammen etwa 1 Stunde 35 Minuten. Die Wartezeit auf PR 284 und 286 (Bitte 08:28 UTC, Merges 08:47 UTC) lief neben Runde 2 und ist nicht abgezogen. Ohne die beiden Wartezeiten etwa 2 Stunden 46 Minuten bis zum Merge des Berichts.
- **Offene Punkte für Justus** in `STATUS.md` neu unter „Aus Stufe 11“ (Punkte 25 bis 30): Merge von `stufe11` nach `main`; öffentliche Nennung von B-037; verweigerte Merges der Threads (fünf Fälle); Hilfszweige `s11-wegpruefung-antwort` und `s11-abgleich-antwort`; überholter Satz im Bericht S11-06; offene Restfälle der Karte `erkundung/s11-restklassen.md` und k = 1 (m = 8), nicht Ziel der Stufe und nicht bearbeitet.

## 30.11.2026 · Stufe 11, Nachtrag: Läufe auf dem Kopf von `stufe11` (Schreibhand)

- Auf `76fdf7c` (Merge von Pull Request 310, Kopf von `stufe11`), von der Schreibhand in Actions nachgesehen: Bau 46419778989 success (bis 12:37 UTC), Comparator 46419778915 success (bis 12:46 UTC), Zweitlauf 46419779203 success (bis 13:14 UTC). Kein Statuswechsel.

## 30.11.2026 · Freigabe von Justus zu B-037: Merge nach `main` und Nennung im Repo (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts.

- **Freigabe:** Justus am 30.11.2026 um 15:06 MEZ, im Wortlaut „Freigabe erteilt“, auf die Bitte des Chats um Freigabe „für Merge und Nennung im Repo“. Sie betrifft die Punkte 25 und 26 aus `STATUS.md`. Kein Statuswechsel; den Status von B-037 hat der Orchestrator gesetzt (`pruefvermerke/B-037.md`).
- **Vom Chat vorher nachgesehen** (Git und Actions, gegen 14:10 UTC): Kopf von `stufe11` ist `76fdf7c`; dort Bau 46419778989, Comparator 46419778915 und Zweitlauf 46419779203 je success. `stufe11` ändert gegenüber dem gemeinsamen Vorfahren `c194805` nur Dateien unter `lean/` und `.github/`; `main` hat dort seit `c194805` nichts geändert. Probe `git merge-tree` von `main` (`5ee4ced`) und `stufe11`: ohne Konflikt.
- **Pull Request 313** (`stufe11` nach `main`) vom Chat angelegt. Den Merge macht Justus.
- **Nennung im Repo**, eigener Pull Request des Chats an `main`: neue Datei `ergebnisse/schranke-familie-3.md` (englisch, nach dem Muster von `ergebnisse/schranke-familie.md`); in `README.md` der Statusabsatz, eine Zeile der Tabelle „Targets“ und der Abschnitt „⟨3,2,5k+3⟩ in Lean“. Die Dateien, auf die sie verweisen, liegen erst nach dem Merge von 313 auf `main`; deshalb zuerst 313. Zahlen, Laufnummern und Satznamen sind aus `pruefvermerke/B-037.md`, `lean/prosa/s11_familie3_bauplan.md` und den Lean-Dateien auf `stufe11` abgelesen. Kein Prüfer hat die beiden Texte gelesen.
- **Nicht geändert:** `PROTOKOLL.md` (auch die Tabelle in Abschnitt 2 nicht), `CLAUDE.md`, `pruefvermerke/`, `behauptungen/`, alles unter `lean/` und `.github/`.
- **Palomar:** keine Einreichung. Justus will dort nicht täglich einreichen. Vorschlag des Chats: B-037 später zusammen mit weiteren Sätzen in einem Eintrag einreichen; Palomars Regeln (CONTRIBUTING.md, Stand vom 26.11.2026, vom Chat gelesen) lassen mehrere Satznamen je Comparator-Konfiguration und Verweise auf frühere Einträge zu. Zeitpunkt und Zuschnitt entscheidet Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.

## 30.11.2026 · Protokoll 0.14: Stufe 12 (3×2×8 in Lean); davor eine Anfrage an GPT 6.2 Sol (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts.

**Anfrage an GPT 6.2 Sol, außerhalb der Stufen.**

- Zustimmung von Justus am 30.11.2026 um 15:36 MEZ, im Wortlaut „Go, aber mit 6.2 Sol“. Gegenstand: der Restfall für m = 8, Länge 39, den der Satz (K) offen lässt. Auftrag `erkundung/astra-erweiterung-4/auftrag.md`, mitgegeben `lean/prosa/s11_familie3_bauplan.md`, `erkundung/astra-erweiterung-3/openrouter/antwort.md`, `erkundung/gemini-frage/antwort/schritt-8.txt`, `erkundung/s10-01-lemma-ungleichung.md`, `lean/prosa/s5_327_kette.md` (zusammen 228.414 Zeichen), gelesen vom Arbeitszweig `claude/astra-frage-4`.
- Batch `openrouter:batch-1796049432-0ucuCy3Bim8pPLbiCh3E`, Denkstufe xhigh (vom Chat gewählt, nicht von Justus vorgegeben), abgegeben 15:37, fertig 15:48 MEZ, 111.874 Tokens, 0,16 US-$, finish_reason stop. Antwort `erkundung/astra-erweiterung-4/openrouter/antwort-sol.md` (Commit `6c3ca8a`).
- Inhalt der Antwort, als Angabe: Ausschluss aller drei Fälle bei Länge 39 ohne Satz 1, Satz 2, Stufenlemma, (A) und (B); für den Hauptfall (|Y| = 28) ein Büschel von Abbildungen D_N → K² vom Rang höchstens 1.
- Der Chat hat die Antwort von Hand nachgerechnet und keinen Fehler gefunden (`erkundung/astra-erweiterung-4/nachrechnung.md`, mit Vorbehalten). Das ist keine Prüfung nach Abschnitt 5 und setzt keinen Status.
- Die drei Dateien liegen in Pull Request 315 an `main`; er ändert das Logbuch nicht. Den Merge macht Justus.
- Fremdmodell-Anfragen außerhalb der Stufen bisher: 0,63 + 0,07 + 0,89 + 0,14 + 0,69 + 0,16 = 2,58 US-$.

**Protokoll 0.14.**

- Freigabe von Justus am 30.11.2026 um 16:39 MEZ, im Wortlaut „Freigabe 0.14“, auf den Entwurf des Chats mit drei genannten Punkten (Budget, Wegprüfung mit GPT 6.2 Astra, Tabelle in Abschnitt 2), ohne Änderung.
- `PROTOKOLL.md`: Version 0.14. Neu Abschnitt 3 „Stufe 12: 3×2×8 in Lean“ (Ziel `rank_three_two_eight_eq_40`, sieben Glieder, allgemeine Bausteine (D1) bis (D4), (E0), (E1), Tor nach Runde 2, Wegprüfung des Hauptfalls durch einen Prüfer und GPT 6.2 Astra, Sammelzweig `stufe12`). Abschnitt 2: zwei Tabellenzeilen (zweite Familie mit B-037; 3×2×8). Stufenwechsel, Budgettabelle (Abschnitt 6), Fortschrittsregel, 11.1 und 11.4 um Stufe 12 ergänzt. **Abschnitt 5 ist bytegleich** (sha256 des Abschnitts vor und nach der Änderung gleich, beginnend `f94bf49716401a9d`).
- `CLAUDE.md`: Regeln 2 und 3 um Stufe 12 ergänzt, Absatz zu den Grenzen des Orchestrators auf Stufe 12 gestellt.
- `STATUS.md`: Stand ergänzt.
- Stufe 12 beginnt erst mit der Startnachricht von Justus.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage (oben).

## 30.11.2026 · Nach dem Merge von `stufe11`: Zeile zu B-037 und Läufe auf `main` (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **Merges von Justus** (Zeiten aus Git, UTC): Pull Request 313 (`stufe11` nach `main`) als `2e1ca30`, 15:37:18; Pull Request 314 (Ergebnisseite und README zu B-037) als `bb9e76d`, 15:37:30; Pull Request 315 (`erkundung/astra-erweiterung-4/`: `auftrag.md`, `nachrechnung.md`, `openrouter/antwort-sol.md`, nur neue Dateien) als `db98026`, 15:45:56. Protokoll 0.14 (`4abd236`, 15:40:01) kam über den Zweig von Pull Request 315 auf `main` und ändert `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md` und `STATUS.md`; Inhalt im Eintrag davor.
- **Von der Schreibhand nachgesehen:** Pull Request 313 bringt die Dateien der Stufe 11 unter `lean/` und `.github/` (Lean-Dateien `Fam3*`, `ChallengeFamily3.lean`, `SolutionFamily3.lean`, `Family3Check.lean`, `comparatorFamily3.json`, Berichte `lean/prosa/s11_*`, Änderungen an `lean_report.py`, `Axioms.lean` und den vier Workflows). `lean/` und `.github/` auf `2e1ca30` sind gleich denen auf `76fdf7c`; seither auf `main` dort nichts geändert. `lean/MatMulRank/ChallengeFamily3.lean` auf `2e1ca30` sha256 `8a9e9b6faa6231ddaa1219130af5ef6d68bc29a4a7dbde731e874e72d0a9adfb`.
- **Läufe auf `main` bei `2e1ca30`** (Push, 15:37 UTC):
  - Bau 46452438665, Job 141966275345, success (15:37:26–15:41:05 UTC). Log wörtlich: „commit: 2e1ca30b557848870d6f735f210b64c568b40536“, „shared definitions and imports identical in all four statement files“, „Build completed successfully (4415 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „AXIOM-RESULT|MatMulRank.lower_bound_family3|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=139“, „SKELETON <3,2,5k+3> (D-01 to D-15): 0 with sorryAx, 14 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14“.
  - Zweitlauf B-016 46452438295, Job 141966274286, success (15:37:26–15:39:44 UTC).
  - Zweitlauf 46452438723 (Job 141966277758) und Comparator 46452439616 (Job 141966281194) liefen beim Eintrag noch. Ergebnisse trägt die Schreibhand nach.
  - Auf `bb9e76d`, `4abd236` und `db98026` liefen keine Workflows (keine Änderung unter `lean/` oder `.github/`).
- **Nachgeführt:** Zeile B-037 in `pruefvermerke/README.md` und in der Tabelle in `STATUS.md` (auf `main` seit `2e1ca30`, Läufe wie oben, Nennung im Repo freigegeben, bei keinem Register eingereicht); Punkt 26 in `STATUS.md` um den Merge von Pull Request 314 ergänzt. Kein Statuswechsel.

## 30.11.2026 · Start Stufe 12 (Schreibhand, aus der Meldung des Orchestrators)

- **Startnachricht von Justus** (Projektchat, 30.11.2026, 15:46:16 UTC), im Wortlaut: „Startnachricht Stufe 12. Protokoll 0.14 liegt auf main (Commit 4abd236), bitte zuerst lesen. Pull Request 313, 314 und 315 sind gemergt. Vor Runde 1 bitte nachführen: die Zeile zu B-037 in pruefvermerke/README.md und in der Tabelle von STATUS.md (liegt jetzt auf main, Merge 2e1ca30) und die Laufnummern von Bau, Zweitlauf und Comparator auf main. Dann Stufe 12 nach Abschnitt 3: Sammelzweig stufe12 anlegen, Runde 1 und 2 nur die sechs Punkte des Tors. Die Prosa unter erkundung/astra-erweiterung-4/ gilt nicht als gegeben. Der Subagent für die Gegenprobe mit dem Rechner sieht weder Bauplan noch Sols Antwort noch die Nachrechnung. Kein README, keine Ergebnisseite, keine Einreichung. Am Tor und am Ende bitte Bericht mit Verbrauch.“
- **Vor Runde 1:** Zeile B-037 und Läufe auf `main` nachgeführt (Eintrag davor, Pull Request 316, Merge `47f56d7`).
- **Durchsicht des Projektgedächtnisses** durch die Schreibhand vor der Vergabe der Gegenprobe: Index (geschrieben 15:47:47 UTC) und 19 Einzeleinträge ohne Fund, der nicht dorthin gehört; einziger Treffer der Suche „Existenz bewiesen“ in `lean-yang-bounds` (Stufe 1), der nach der Entscheidung des Orchestrators vom 30.11.2026 bleibt. Nichts zum Inhalt von Bauplan, Antwort von Sol oder Nachrechnung.
- **Sammelzweig `stufe12`** aus `main` bei `47f56d7` angelegt (Schreibhand, 15:49 UTC). Aufnahme in die Workflows: Pull Request 317 an `stufe12` (Commit `01a19f3`; `stufe12` in den Push-Zweigen von `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml` und `comparator.yml`, eine Kommentarzeile in `zweitlauf.yml`), Merge `6977f77`, 15:50:00 UTC. Läufe auf `6977f77`: Bau 46454856391, Zweitlauf 46454856505, Comparator 46454856191, Zweitlauf B-016 46454859499 (liefen beim Eintrag).
- **Plan des Orchestrators für Runde 1**, fünf Subagenten:
  - S12-LW Literaturwache (`lit/WACHE.md`, an `main`).
  - S12-01 Bauplan (`lean/prosa/s12_328_bauplan.md` und die Vorlage für die Wegprüfung von Glied 5, `lean/prosa/s12_wegpruefung_vorlage.md`, an `stufe12`).
  - S12-02 Gegenprobe mit dem Rechner (`erkundung/s12-02-gegenprobe.md` mit Programmen in `erkundung/s12-02/`, an `main`).
  - S12-03 Verfahren mit 40 Produkten (`verfahren/3x2x8-r40-hk71.json`, von beiden Prüfprogrammen bestätigt, Bericht `lean/prosa/s12_03_verfahren.md`, an `stufe12`).
  - S12-04 Aussagen-Datei `lean/MatMulRank/Challenge328.lean` (an `stufe12`).
- **Runde 2 (Vorschau des Orchestrators):** Punkt 3 des Tors in Lean, die Wegprüfung von Glied 5 (Prüfer und eine Anfrage an Astra), der Aussagen-Abgleich (Prüfer und eine Anfrage an Sol).
- **Auslegungen des Orchestrators**, im Wortlaut:
  - (a) „Die Literaturwache zählt als Platz der Runde 1, wie in Stufe 10 und 11.“
  - (b) „Der Subagent der Gegenprobe ist kein unabhängiger Sucher und heißt nicht „blind“. Er liest nur `CLAUDE.md`, seinen Auftrag mit dem Wortlaut von (D1) bis (D4), (E0), (E1) aus dem Protokoll, die Definitionen (Abschnitt 1 von `lean/prosa/s11_wegpruefung_vorlage.md`, nur dieser Abschnitt) und `erkundung/s10-01/gegenprobe.py` samt den Verfahrensdateien, die es liest. Gesperrt sind für ihn Protokoll, STATUS, LOG, `pruefvermerke/`, `archiv/`, alles übrige unter `erkundung/` (vor allem `astra-erweiterung-4/`), alle `lean/prosa/s12_*` und der Zweig `stufe12`.“
  - (c) „Die Wegprüfung von Glied 5 kommt in Runde 2, weil sie den Bauplan voraussetzt (das Protokoll erlaubt Runde 1 oder 2).“
  - (d) „Abschnitt 11.4 von Protokoll 0.14 nennt beim Anhalten die Stufe 12 nicht in der Liste der Fertig-Kriterien; Abschnitt 3 sagt für Stufe 12 „In jedem Fall hält der Orchestrator an und berichtet“. Ich halte danach an. Das Protokoll ändert nur Justus; bitte als Punkt für ihn in STATUS.“ (In `STATUS.md` als Punkt 31.)
- Justus verlangt Bericht mit Verbrauch am Tor und am Ende.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 12: Abweichung beim Start-Eintrag (Schreibhand)

- Beim Anlegen des Pull Requests für den Start-Eintrag war der Push des Eintrags abgelehnt worden, weil der Arbeitszweig der Schreibhand noch auf dem Workflow-Commit `01a19f3` stand. Der danach angelegte und von der Schreibhand gemergte Pull Request 318 an `main` brachte deshalb nicht den Eintrag, sondern `01a19f3` nach `main` (Merge `fc3e06e`). Folge: `stufe12` steht auch auf `main` in den Push-Zweigen der vier Workflows, inhaltsgleich mit `stufe12` bei `6977f77`. Nach Protokoll gehen Pull Requests, die Workflows ändern, an `stufe12`. Nicht rückgängig gemacht; ob zurückgenommen wird, entscheidet der Orchestrator. `lean/` auf `main` unverändert. Der Start-Eintrag kommt mit einem eigenen Pull Request.

## 30.11.2026 · Stufe 12: Entscheidung des Orchestrators zu Pull Request 318 (Schreibhand)

- Entscheidung des Orchestrators (15:52 UTC), im Wortlaut: „Nimm nichts zurück. […] Ein Zurücknehmen wäre eine weitere Workflow-Änderung auf `main` und würde beim späteren Merge von `stufe12` nach `main` die Zeilen stillschweigend entfernen; die Abweichung vom Protokoll (Workflow-Änderungen gehen an `stufe12`) bleibt als Abweichung stehen, ich melde sie Justus, und er entscheidet, ob sie zurückgenommen wird.“
- Als Punkt 32 in `STATUS.md` aufgenommen.
- Anweisung an die Schreibhand: künftig vor jedem Pull Request an `main` den Diff gegen `main` ansehen.

## 30.11.2026 · Stufe 12, Runde 1 abgeschlossen, Vergabe Runde 2 (Schreibhand, aus der Meldung des Orchestrators, in Git nachgesehen)

- **Geliefert** (Zeiten aus Git, UTC; Inhalt aus der Meldung, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S12-04 Aussagen-Datei | 319 an `stufe12` | `ffc8f75` 15:51:10, `168b7ee` 15:55:10 | `ece28cf` 16:00:00 |
  | S12-LW Literaturwache | 323 an `main` | `85008a2` 15:52:15, `99ac7e3` 15:54:21 | `47e2f96` 15:54:50 |
  | S12-03 Verfahren mit 40 Produkten | 322 an `stufe12` | `65b5c32` 15:52:53 | offen |
  | S12-02 Gegenprobe mit dem Rechner | 324 an `main` | `0e0e2f1` 16:04:16, `20370a5` 16:04:32 (Merge von `main`), `4e1adaf` 16:08:30 | offen |
  | S12-01 Bauplan | 325 an `stufe12` | `1751b47` 16:11:08, `72b5581` 16:12:24, `e9ef102` 16:12:25 (Merge von `stufe12`) | `cf4f875` 16:12:44 |

  Dateien: S12-04 `lean/MatMulRank/Challenge328.lean`, `.github/scripts/lean_report.py`, `.github/workflows/lean-project.yml`, `lean/prosa/s12_04_bericht.md`. S12-LW nur `lit/WACHE.md`. S12-03 `verfahren/3x2x8-r40-hk71.json`, `lean/prosa/s12_03_verfahren.md`, `lean/prosa/s12_03_erzeuger.py`. S12-02 `erkundung/s12-02-gegenprobe.md` und acht Dateien unter `erkundung/s12-02/`. S12-01 nur `lean/prosa/s12_328_bauplan.md` und `lean/prosa/s12_wegpruefung_vorlage.md`.
- **S12-LW:** kein Fund zu ⟨3,2,8⟩, Abbruchregel 3 nicht berührt; ECCC leer, www.palomar-registry.org 403, kein Umweg.
- **S12-03:** `verfahren/3x2x8-r40-hk71.json`, sha256 `ec9d78c3…5770`, Koeffizienten −1, 0, 1; beide Prüfprogramme „ANGENOMMEN … rank=40 ring=Z“. Hinweis des Orchestrators ohne Wertung: Die Paarprodukte der Konstruktion stammen laut Bericht „aus einer eigenen Suche“ innerhalb der Bandkonstruktion von Hopcroft und Kerr; keine allgemeine Suche nach 39. Bau-Job auf dem Pull Request 141977031711 (Lauf 46455439168, `65b5c32`) success. Merge vom Berechtigungssystem verweigert.
- **S12-04:** `lean/MatMulRank/Challenge328.lean` seit `ffc8f75`, sha256 `70ca3978…b784`; Bau-Job 141981738329 (Lauf 46456746195, `ece28cf`) success.
- **S12-02:** Laut Meldung kein Verstoß und kein Befund zur Wohldefiniertheit an 150 Normalformen mit n = 3; |Y| = 2·dim K′ 50-mal, |Y| + 1 = 2·dim K′ 0-mal, D_N ≠ 0 20-mal, V_0 ≠ 0 0-mal; (D3) an keinem Vektor geprüft, (E1) nur leer; Zusatzsuche (1 343 weitere Normalformen) erreicht die Voraussetzung von (E1) 82-mal ohne Verstoß, V_0 auch dort nie ≠ 0. Eingeblendet waren ihm der Index, `lean-upper-3x2x6`, `hk-verfahren-a10`, `pruefer-python-s1-07` und kurz eine alte Fassung von `CLAUDE.md`. Er heißt nicht „blind“. Merge vom Berechtigungssystem verweigert. **Feststellung des Orchestrators:** „Die Gegenprobe findet keinen Verstoß; sie sagt zu (D3) und zu (E1) mit V_0 ≠ 0 nichts aus.“
- **S12-01:** 35 Aussagen L-01 bis L-35, 19 ohne Gegenstück, keine Lücke gemeldet. Abschnitt 0 des Bauplans: „**Basiswechsel ersetzt** durch den stärkeren Rahmen (5R) (Begründung 6.4).“ Abschnitt 6.4, erster Satz: „Das Protokoll erlaubt, den Basiswechsel in Glied 5 durch eine stärkere Fassung des Rahmens zu ersetzen. Ich tue das.“ Abweichungen vom Protokoll, Abschnitt 9.4 des Bauplans im Wortlaut:

  | Aussage | Protokoll | Lean hier | Art und Grund |
  |---|---|---|---|
  | (D1) | dim D = 2·dim K′ − |Y| | `finrank D + |Y| = 2 * finrank K′` | nur Form: keine abgeschnittene Subtraktion in ℕ; gleichwertig, weil dim D ≤ 2·dim K′ |
  | (D2) | F_λ(h) ∈ D und b_0u − s = c·(π(h) + b_0h) | wörtlich, mit F_λ als lineare Abbildung `Fl` auf dem Unterraum D_N | nur Form |
  | (D3) | für v ∈ V_0 | für jedes h ∈ D_N und jedes w ∈ D_N mit w = ℓ·h | stärker: V_0 wird nur gebraucht, damit ℓ·v ∈ D_N ist; (5.17) braucht die allgemeine Fassung nicht, sie ist aber nicht schwerer |
  | (D4) | Multiplikation mit c injektiv | dazu Multiplikation mit c² injektiv | stärker: (E1), (5.17) brauchen c²; der Zusatz ist eine Zeile (wie `hcv` in `Fam3.k3`) |
  | (D3), (D4) | „jedes Verfahren mit (SC)“ | ohne (SC) | stärker: beide Rechnungen brauchen (SC) nicht ((T7) gilt für jedes Verfahren). Braucht der Beweis doch `hs`, darf der Auftrag es ergänzen; das schwächt nichts, was später gebraucht wird |
  | (E0), (E1) | | wörtlich | keine |
  | Nebenfälle | „Ausschluss der beiden Nebenfälle aus Glied 3 und 4 für m = 8, r = 39“ | (N0) dim V_0 = 0 → False; (N1) |Y| = 29 → False, je unter (SC), (SN2), (FE) | Lesart: „Nebenfall aus Glied 3“ = der Fall dim V_0 = 0, „aus Glied 4“ = der Fall |Y| = 29 (Glied 1 des Protokolls). (N1) setzt dim V_0 = 2 nicht voraus, sondern schließt |Y| = 29 ganz aus; das ist stärker |
  | Glied 6 | ohne (FB) | (6a) mit (FB), (6b) ohne (FB) | (6b) ist die Fassung des Protokolls und folgt aus (6a) und (5R) |

- **Merge-Bitte Runde 1:** Der Orchestrator hat Justus einmal, um 16:14 UTC, um den Merge von Pull Request 322 und 324 gebeten, nachdem alle fünf Aufträge geliefert waren. Kein Umweg.
- **Fortschritt Runde 1**, Angabe des Orchestrators: Die Punkte 1, 2 und 6 des Tors und die Aussagen-Datei aus Punkt 5 liegen neu vor.
- **Verbrauch Runde 1:** 5 Subagenten (S12-LW, S12-01 bis S12-04), keine Fremdmodell-Anfrage. Dauer aus Git: Startnachricht 15:46:16 UTC bis zum letzten Commit der Runde (`e9ef102`, 16:12:25 UTC) etwa 26 Minuten, bis zum letzten Merge (`cf4f875`, 16:12:44 UTC) ebenso; Pull Request 322 und 324 offen.
- **Läufe**, von der Schreibhand nachgesehen: auf `main` bei `2e1ca30` Zweitlauf 46452438723 success (bis 16:04:58 UTC) und Comparator 46452439616 success (bis 15:52:35 UTC). Auf `stufe12` bei `6977f77`: Bau 46454856391, Comparator 46454856191 und Zweitlauf B-016 46454859499 success; Zweitlauf 46454856505 lief beim Eintrag noch.
- **Vorbereitung der Prüfer S12-08 und S12-09:** Durchsicht des Gedächtnisses durch die Schreibhand ohne Fund (Index und Einzeleinträge seit 15:47:47 UTC unverändert). Neue Datei `behauptungen/B-038.md` (nur Aussage, Herkunft, Artefakt) und `pruefvermerke/B-038.md` (Status vermutet), je eine Zeile in den Übersichten; Pull Request 326, Commit `62e7dea`, Merge `edce53e` auf `main`.
- **Vergabe Runde 2** (Orchestrator, 16:14 UTC), alle an `stufe12`, Zuschnitt nach Bauplan 15.2:
  - S12-05 Auftrag A: `R328Defs.lean`, `R328D.lean`, L-01 bis L-04.
  - S12-06 Auftrag B: `R328E0.lean`, L-05, L-06.
  - S12-07 Auftrag C: `R328E1.lean`, L-07, L-08.
  - Es folgen zwei Prüfer: S12-08 Wegprüfung von Glied 5, S12-09 Aussagen-Abgleich.
- **Fremdmodell-Anfragen**, beide um 16:14 UTC als Batch abgegeben:
  - Wegprüfung von Glied 5 an GPT 6.2 Astra, Denkstufe high, eingelesen nur `lean/prosa/s12_wegpruefung_vorlage.md` bei `cf4f875`, Kennung `openrouter:batch-1796055260-565EAL2yf0g1WHhDSbBj`.
  - Aussagen-Abgleich an GPT 6.2 Sol, Denkstufe high, eingelesen nur `lean/MatMulRank/Challenge328.lean` bei `ffc8f75`, Kennung `openrouter:batch-1796055262-HgSWu09AIIQnPjmXZl0t`.
  - Damit 2 von 3 Fremdmodell-Anfragen der Stufe verbraucht.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 12, Runde 2 abgeschlossen, Tor erreicht, Vergabe Runde 3 (Schreibhand, aus den Meldungen des Orchestrators, in Git und Actions nachgesehen)

- **Merge-Bitte Runde 1 erledigt:** Justus hat Pull Request 322 (S12-03) als `290762c` (16:15:44 UTC) nach `stufe12` und Pull Request 324 (S12-02) als `9c2b7ae` (16:16:01 UTC) nach `main` gemergt. Der Orchestrator hat die drei neutralen Vermerke der Schreibhand zu Runde 1 gelesen; sie bleiben so stehen.
- **Geliefert** (Zeiten aus Git, UTC; Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S12-09 Prüfer Aussagen-Abgleich | 328 an `main` | `9cd0deb` 16:17:47 | `8f8ac9e` 16:18:05 |
  | S12-08 Prüfer Wegprüfung Glied 5 | 329 an `main` | `782e310` 16:18:43 | `cede209` 16:50:52 |
  | S12-06 Auftrag B, (E0) und Nebenfall dim V_0 = 0 | 330 an `stufe12` | `cae5c83` 16:20:32 | `a65588c` 16:25:06 |
  | S12-05 Auftrag A, Definitionen und (D1) bis (D4) | 331 an `stufe12` | `43773ad`, `f6b4134` 16:20:16, `0697a1e`, `03954f2` (Merge von `stufe12`) 16:20:17, `d9ccb23` 16:20:58, `ae9564b` 16:26:02 (Merge von `stufe12`) | `1003796` 16:29:34 |
  | S12-07 Auftrag C, (E1) und Nebenfall \|Y\| = 29 | 333 an `stufe12` | `4da6aef` 16:23:06, `48851fd` 16:23:07 (Merge von `stufe12`), `c5b4bc1` 16:34:14 (Merge von `stufe12`) | `1d5f51a` 16:38:20 |

  Dateien: S12-09 nur `pruefer/berichte/s12-09-abgleich.md`. S12-08 `pruefer/berichte/s12-08-wegpruefung.md`, `pruefer/berichte/s12-08/check_5R1.py`, `pruefer/berichte/s12-08/check_identities.py`. S12-05 `lean/YangBounds/R328Defs.lean`, `lean/YangBounds/R328D.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, `lean/prosa/s12_05_bericht.md`. S12-06 `lean/YangBounds/R328E0.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, `lean/prosa/s12_06_bericht.md`. S12-07 `lean/YangBounds/R328E1.lean`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, `lean/prosa/s12_07_bericht.md`.
- **S12-09:** Urteil im Wortlaut „stimmt überein“ zu `Challenge328.lean` bei `ffc8f75`. Kleinigkeiten laut Meldung nur in Kommentaren (Dateilisten Zeile 13–16 gegen Zeile 56, überflüssiges `open scoped BigOperators`). Eingeblendet waren ihm der Index und die Einträge `pruefer-abgleich-s1-20`, `verfahren-datenformat`, `pruefer-python-s1-07`, `pruefer-rust`, `verfahren-randfaelle-s1-04`.
- **Sol (Aussagen-Abgleich, Anfrage 1 der Stufe):** GPT 6.2 Sol, Denkstufe high, Batch `openrouter:batch-1796055262-HgSWu09AIIQnPjmXZl0t`, abgegeben 16:14, fertig 16:15 UTC, 1.888 Tokens ein, 1.557 aus (gesamt 3.445), unter 0,01 US-$, finish_reason stop. Urteil im Wortlaut „stimmt überein“. Antwort auf dem Hilfszweig `s12-abgleich-antwort` (Commit `cd91b29`), von der Schreibhand bytegleich nach `main` gebracht: Pull Request 332, Commit `6bb51d9`, Merge `e789de2`.
- **S12-08:** Laut Bericht keine Stelle in Abschnitt 4, an der ein Schritt nicht folgt; „knapp begründet, aber folgend“: (5R.4), (5.2 b), (5.9), (5.15). Merge vom Berechtigungssystem verweigert; Merge-Bitte des Orchestrators an Justus um 16:47 UTC im Projektchat; gemergt 16:50:52 UTC, laut S12-08 nicht vom Prüfer selbst. Der Merger ist aus Git nicht unterscheidbar (alle Merges im Repo laufen über das Konto von Justus).
- **Astra (Wegprüfung, Anfrage 2 der Stufe):** GPT 6.2 Astra, Denkstufe high, Batch `openrouter:batch-1796055260-565EAL2yf0g1WHhDSbBj`, eingelesen nur `lean/prosa/s12_wegpruefung_vorlage.md` bei `cf4f875`, abgegeben 16:14, fertig 16:25 UTC, 9.692 Tokens ein, 1.805 aus (gesamt 11.497), 0,07 US-$, finish_reason stop. Antwort auf dem Hilfszweig `s12-wegpruefung-antwort` (Commit `7bafad5`), von der Schreibhand bytegleich nach `main` gebracht: Pull Request 334, Commit `4e61f90`, Merge `c48731b`. Inhalt im Wortlaut: „Ich finde in Abschnitt 4 **keine Beweislücke**. Nur in **4.2, Schritt (5R.2)** ist beim Satz „der Nenner ist … nach (R) ungleich null“ der Quantor zu präzisieren“; „**Für beliebige invertierbare \(S,T\) folgt das nicht.**“ (mit Gegenbeispiel); „**Für die in (5R.4) getroffene Wahl folgt es.**“; „Damit ist (5R.2) im benötigten Sinn korrekt, nur knapp formuliert.“
- **Feststellung des Orchestrators von 16:27 UTC**, im Wortlaut: „Astra findet in Abschnitt 4 keine Beweislücke. Zu (5R.2) merkt Astra an, dass der Satz 'der Nenner ist nach (R) ungleich null' für beliebige invertierbare S, T nicht gilt (mit Gegenbeispiel), wohl aber für die in (5R.4) getroffene Wahl, und dass (5R.2) im benötigten Sinn korrekt, nur knapp formuliert ist. Der Prüfer S12-08 findet unabhängig davon ebenfalls keine Stelle, an der ein Schritt nicht folgt. Es liegt keine gemeldete Lücke vor. Die Quantor-Bemerkung zu (5R.2) und die vier knappen Stellen des Prüfers (5R.4, 5.2 b, 5.9, 5.15) gehen als Hinweise an die Beweis-Aufgaben zu Glied 5.“
- **Läufe auf `stufe12` bei `1d5f51a`**, von der Schreibhand im Log nachgesehen:
  - Bau 46464205334, Job 142008296582, success (16:38:26–16:41:56 UTC): „commit: 1d5f51a878db1ce4be40c507a1590be004f64f0e“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 5 declaration(s) and 5 token(s) in the statement files (…, MatMulRank/Challenge328.lean), deliberate holes, not counted above“, „TOTAL: STANDARD=147“; „AXIOM-RESULT|YangBounds.R328.<Name>|propext, Classical.choice, Quot.sound“ für `d1`, `d2`, `d3`, `d4`, `e0`, `nebenfall_V0`, `e1`, `nebenfall_Y29`.
  - Comparator 46464205378, Job 142012849607, success (16:45:11–16:59:54 UTC): „CHECKED COMMIT: 1d5f51a…“, Paare 444, 327, fam, fam3 je „OK“ (für ⟨3,2,8⟩ gibt es noch kein Paar).
  - Zweitlauf 46464205430, Job 142018535815, success (16:53:34–17:34:26 UTC): „lines with 'error': 0“, „L4C-SUMMARY|checked=100|ok=100|failed=0“ und vier Zeilen „L4C-FRESH|…|exit=0“ (zusammen 104). Der Axiom-Abschnitt des Zweitlaufs nennt die R328-Sätze nicht (Angabe des Orchestrators).
  - Auf `stufe12` bei `6977f77`: Zweitlauf 46454856505 success (bis 16:25:01 UTC); Bau, Comparator und Zweitlauf B-016 dort schon im Eintrag davor.
- **Feststellung des Orchestrators zum Tor**, im Wortlaut: „Das Tor nach Runde 2 ist erreicht. Punkt 1 (Bauplan, PR 325), Punkt 2 (Gegenprobe, PR 324, kein Verstoß; (D3) an keinem Vektor geprüft, weil V_0 nie ungleich null war, (E1) nur in einer Zusatzsuche erreicht), Punkt 3 ((D1) bis (D4), (E0), (E1) und beide Nebenfälle ohne sorry auf stufe12 bei 1d5f51a, Bau, Zweitlauf und Comparator grün), Punkt 4 (Wegprüfung durch Prüfer S12-08 und Astra), Punkt 5 (Aussagen-Datei PR 319, Abgleich durch Prüfer S12-09 und Sol, beide ‚stimmt überein‘) und Punkt 6 (Verfahren mit 40 Produkten, PR 322, von beiden Prüfprogrammen bestätigt) sind geliefert. Die Gegenprobe hat keinen Verstoß gefunden, keine Lücke ist bestätigt. Auslegung, strengere Lesart: Abweichend von meiner Feststellung von 16:27 UTC werte ich Astras Anmerkung zu (5R.2) (der Satz ‚der Nenner ist nach (R) ungleich null‘ gilt nicht für beliebige invertierbare S, T, sondern nur für die Wahl aus (5R.4)) als gemeldete Lücke im Sinn der Stufe, gemeldet in Runde 2. Sie muss bis Ende von Runde 4 geschlossen sein; S12-10 berichtigt den Wortlaut im Gerüst und als gekennzeichneten Nachtrag im Bauplan. Die vier knappen Stellen des Prüfers bleiben Hinweise.“
- **Bericht am Tor** an Justus im Projektchat um 17:36 UTC (Orchestrator).
- **Vermerk zu B-038:** Beide Urteile des Aussagen-Abgleichs getrennt in `pruefvermerke/B-038.md`; Zeile in `pruefvermerke/README.md` nachgeführt. Kein Statuswechsel.
- **Verbrauch Runde 2:** 5 Subagenten (S12-05 bis S12-09), 2 Fremdmodell-Anfragen (Sol unter 0,01 US-$, Astra 0,07 US-$). Zusammen 10 Subagenten in zwei Runden, 2 von 3 Anfragen. Dauer aus Git und Actions: Vergabe 16:14 UTC bis zum letzten Commit der Runde (`c5b4bc1`, 16:34:14 UTC) etwa 20 Minuten, bis zum letzten Merge (`cede209`, 16:50:52 UTC) etwa 37 Minuten, darin Wartezeit auf den Merge von Pull Request 329 (Bitte 16:47 UTC, Merge 16:50:52 UTC) etwa 4 Minuten; bis zum Ende des Zweitlaufs auf `1d5f51a` (17:34:26 UTC) etwa 80 Minuten. Stufe bis zum Tor: Startnachricht 15:46:16 UTC bis 17:34:26 UTC etwa 1 Stunde 48 Minuten.
- **Vergabe Runde 3** (Orchestrator): S12-10 Gerüst für 3×2×8 in Lean (alle fehlenden Aussagen des Bauplans mit `sorry`, Endsatz ohne eigenes `sorry`, berichtigtes (5R.2)), Pull Request an `stufe12`; ein Subagent, keine Fremdmodell-Anfrage.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 12, Runde 3 abgeschlossen, Vergabe Runde 4 (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **Geliefert:** S12-10 Gerüst, Pull Request 336 an `stufe12`, Commits `8575547` 17:45:01 (Gerüst L-09 bis L-36, Nachtrag zu (5R.2) im Bauplan) und `91813cf` 17:46:42 (Bericht), Merge `c47bc26` 17:51:43 UTC, laut Meldung vom Thread selbst gemergt. Dateien: `lean/MatMulRank/Solution328.lean`, `lean/YangBounds/R328Buendel.lean`, `R328Einschr.lean`, `R328Endsatz.lean`, `R328Fasern.lean`, `R328Frame.lean`, `R328Haupt.lean`, `R328HauptBuendel.lean`, `R328HauptDaten.lean`, `R328Kern.lean`, `R328Raeume.lean`, `R328Zusatz.lean`, `Upper3x2x8.lean`, `lean/comparator328.json`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, `lean/prosa/s12_10_bericht.md`, `lean/prosa/s12_328_bauplan.md`.
- Laut Meldung: Endsatz `MatMulRank.rank_three_two_eight_eq_40` in `Solution328.lean` ohne eigenes `sorry`. `comparator328.json` liegt vor, steht aber noch nicht in der Comparator-Schleife. Abweichung vom Wortlaut: neue Aussage L-36 `b0_change` mit Voraussetzung (SN1), bewiesen; `b0num` und `det2` als eigene `def`.
- **Bau auf `c47bc26`**, von der Schreibhand im Log nachgesehen (Lauf 46477988664, Job 142057249147, success): „commit: c47bc268167475957485d9853d16524d34adc54b“, „SORRY: 20 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 20 'sorry' token(s) in the sources outside comments“, „TOTAL: SORRY=27, STANDARD=148“, „SKELETON <3,2,8> (L-01 to L-36): 27 with sorryAx, 9 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36“, „'MatMulRank.rank_three_two_eight_eq_40' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]“, „'YangBounds.R328.b0_change' depends on axioms: [propext, Classical.choice, Quot.sound]“, „R328|L-36|STANDARD|YangBounds.R328.b0_change“. Zweitlauf 46477988639 (Job 142057250707) und Comparator 46477988869 (Job 142057252032) liefen beim Eintrag noch; Ergebnisse trägt die Schreibhand nach.
- **Feststellung des Orchestrators zu (5R.2)**, im Wortlaut: „Die in Runde 2 gemeldete Lücke (5R.2) ist in Runde 3 geschlossen: Der Bauplan trägt einen Nachtrag mit altem und neuem Wortlaut, und die berichtigte Aussage liegt als L-36 b0_change ohne sorry auf stufe12 bei c47bc26. Das ändert keinen Status.“ Von der Schreibhand nachgesehen: L-36 steht im Axiom-Bericht des Baus auf `c47bc26` als STANDARD (Zeilen oben).
- **Verbrauch Runde 3:** 1 Subagent (S12-10), keine Fremdmodell-Anfrage (weiter 2 von 3). Dauer aus Git: Vergabe nach dem Bericht am Tor (17:36 UTC) bis zum Merge `c47bc26` (17:51:43 UTC) etwa 16 Minuten.
- **Vergabe Runde 4** (Orchestrator, 17:58 UTC), sechs Subagenten, keine Fremdmodell-Anfrage, alle Pull Requests an `stufe12`, je Auftrag eigene Dateien:
  - S12-11 `R328Frame` (L-09, L-10)
  - S12-12 `R328Fasern` (L-11, L-12, L-13, L-15)
  - S12-13 `R328Raeume` (L-14, L-16, L-17, L-18)
  - S12-14 `R328Einschr` und `R328Buendel` (L-19, L-20, L-22, L-23, L-21)
  - S12-15 `R328HauptDaten`, `R328HauptBuendel`, `R328Haupt` (L-24 bis L-27)
  - S12-16 `Upper3x2x8` (L-32)
- Kein Statuswechsel.

## 30.11.2026 · Stufe 12, Runde 4 abgeschlossen, Vergabe Runde 5 (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **Geliefert**, alle an `stufe12`, laut Meldung je vom Thread selbst gemergt, je ohne Abweichung vom Wortlaut und ohne gemeldete Lücke (Zeiten aus Git, UTC; Inhalt aus den Meldungen, ohne Wertung):

  | Auftrag | Pull Request | Commits | Merge |
  |---|---|---|---|
  | S12-16 `Upper3x2x8` (L-32) | 338 | `e2709fa` 17:59:29, `28f5841` 18:04:01 | `65a69ea` 18:09:01 |
  | S12-12 `R328Fasern` (L-11, L-12, L-13, L-15) | 341 | `f691b52` 18:05:02 | `708a07e` 18:09:49 |
  | S12-14 `R328Einschr`, `R328Buendel` (L-19 bis L-23) | 342 | `be3f047` 18:05:16 | `956c31f` 18:10:26 |
  | S12-11 `R328Frame` (L-09, L-10) | 340 | `a1cfad9` 18:03:30, `8558520` 18:08:42, `ed272d9` 18:14:01 (Merge von `stufe12`) | `32ef5dd` 18:18:10 |
  | S12-15 `R328HauptDaten`, `R328HauptBuendel`, `R328Haupt` (L-24 bis L-27) | 343 | `db7429c` 18:08:09, `94b173b` 18:12:54 (Merge von `stufe12`) | `0c43b16` 18:22:08 |
  | S12-13 `R328Raeume` (L-14, L-16, L-17, L-18) | 339 | `c559c4a` 18:03:28, `1b07031` 18:08:00, `3e06b2e` 18:12:44 (Merge von `stufe12`), `6ed20a5` 18:18:11 | `c18e4b7` 18:22:22 |

  Dateien: S12-16 `lean/YangBounds/Upper3x2x8.lean`, `lean/prosa/s12_16_bericht.md`, `lean/prosa/s12_16_erzeuger.py`. S12-12 `lean/YangBounds/R328Fasern.lean`, `lean/prosa/s12_12_bericht.md`. S12-14 `lean/YangBounds/R328Buendel.lean`, `lean/YangBounds/R328Einschr.lean`, `lean/prosa/s12_14_bericht.md`. S12-11 `lean/YangBounds/R328Frame.lean`, `lean/prosa/s12_11_bericht.md`. S12-15 `lean/YangBounds/R328Haupt.lean`, `lean/YangBounds/R328HauptBuendel.lean`, `lean/YangBounds/R328HauptDaten.lean`, `lean/prosa/s12_15_bericht.md`. S12-13 `lean/YangBounds/R328Raeume.lean`, `lean/prosa/s12_13_bericht.md`.
- **Angaben aus den Meldungen:**
  - S12-16: `decide` mit `+kernel` über ℤ, kein `native_decide`; der Erzeuger `lean/prosa/s12_16_erzeuger.py` gleicht die Lean-Tabellen mit `verfahren/3x2x8-r40-hk71.json` ab. Nicht lokal gebaut (lakecache.blob.core.windows.net und releases.lean-lang.org nicht erreichbar).
  - S12-12: Push-Lauf auf `708a07e` abgebrochen (Job 142069069887, cancelled; von der Schreibhand nachgesehen).
  - S12-14: Linter meldet `hs` in L-19 unbenutzt, im Wortlaut belassen.
  - S12-11: kürzerer Weg für (5R.1) als im Bauplan. Offenlegung des Threads: `STATUS.md`, `LOG.md`, Abschnitt 8 des S12-10-Berichts und die Texte der Wegprüfung nicht gelesen; der maßgebliche Lauf steht nicht in seinem Bericht.
  - S12-15: L-25 bis L-27 im Lauf seines Pull Requests noch mit `sorryAx`, allein aus L-14, L-16 bis L-18.
  - S12-13: zusätzlicher Import `R328Fasern` in `R328Raeume`; Linter meldet `hs` in L-17 unbenutzt.
- **Bau-Läufe der Pull Requests**, von der Schreibhand im Log nachgesehen (je success; Zeilen „R328|L-…|STANDARD|…“ und „SKELETON <3,2,8>“ des Axiom-Berichts):

  | Auftrag | Lauf / Job | Kopf | Aussagen des Auftrags | SKELETON <3,2,8> |
  |---|---|---|---|---|
  | S12-16 | 46480220077 / 142065206018 | `28f5841` | L-32 `Upper3x2x8.rank_three_two_eight_le_40` STANDARD | 26 mit `sorryAx`, 10 ohne |
  | S12-12 | 46480402141 / 142065856805 | `f691b52` | L-11 `fibers_YO`, L-12 `k2_eq_fiber`, L-13 `dsp_eq_prod`, L-15 `KOn_Om_le_Kpp` STANDARD | 23 mit, 13 ohne |
  | S12-14 | 46480469934 / 142066088359 | `be3f047` | L-19 `chi_Z_le`, L-20 `chi_V0_le`, L-21 `pencil`, L-22 `fl_linear`, L-23 `key_zero` STANDARD | 22 mit, 14 ohne |
  | S12-11 | 46482037851 / 142071667865 | `ed272d9` | L-09 `pair_b0`, L-10 `frame_b0` STANDARD | 15 mit, 21 ohne |
  | S12-15 | 46482747227 / 142074141044 | `94b173b` | L-24 `haupt_data` STANDARD; `haupt_support`, `haupt_pencil`, `haupt` mit `sorryAx` | 16 mit, 20 ohne |
  | S12-13 | 46482814734 / 142074382813 | `6ed20a5` | L-14 `Z_le_KOn_Om`, L-16 `KOn_Om_le_U_sup_Z`, L-17 `J30_eq_delta`, L-18 `f0N_eq_subP1` STANDARD | 11 mit, 25 ohne |

  Im Lauf zu S12-13 (Kopf ohne S12-15) steht „'MatMulRank.rank_three_two_eight_eq_40' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]“. Kein Lauf zeigt bisher einen Kopf mit allen sechs Pull Requests; die Push-Läufe auf `708a07e`, `32ef5dd` und `0c43b16` sind abgebrochen, auf `956c31f` lief nur der Bau durch (46481377011, success), auf `c18e4b7` liefen Bau 46483561434, Zweitlauf 46483561363 und Comparator 46483561413 beim Eintrag noch.
- **Nachtrag zu `c47bc26` (Runde 3):** Comparator 46477988869, Job 142057252032, success (17:51:46–18:04:12 UTC): „CHECKED COMMIT: c47bc268167475957485d9853d16524d34adc54b“, Paare 444, 327, fam, fam3 je „OK“ (`comparator328.json` noch nicht in der Schleife). Zweitlauf 46477988639, Job 142057250707, lief beim Eintrag noch (gestartet 17:51:50 UTC; Bau, `leanchecker` über alle Module und `#print axioms` success, `leanchecker --fresh` für vier Module ab 18:08:53 UTC, der vierte seit 18:24:06 UTC).
- **Aussagen-Datei:** `lean/MatMulRank/Challenge328.lean` ist auf `stufe12` seit dem Abgleich unverändert. In Git nachgesehen: Der einzige Commit, der die Datei berührt, ist `ffc8f75` (S12-04); auf dem Kopf `c18e4b7` ist sie Blob `7357b0c532d934778809986ee59c3bee83213f1e`, wie bei `ffc8f75` und in `behauptungen/B-038.md`.
- **Verbrauch Runde 4:** 6 Subagenten (S12-11 bis S12-16), keine Fremdmodell-Anfrage. Zusammen 4 Runden, 17 Subagenten, 2 von 3 Anfragen. Dauer aus Git: Vergabe 17:58 UTC bis zum ersten Commit der Runde (`c559c4a`, 18:03:28 UTC) etwa 5 Minuten, bis zum letzten Merge (`c18e4b7`, 18:22:22 UTC) etwa 24 Minuten.
- **Vergabe Runde 5** (Orchestrator, 18:24 UTC): S12-17 Schlusslauf für 3×2×8 auf `stufe12` (Paar 328 in die Comparator-Schleife; Bau, Axiom-Bericht, Zweitlauf und Comparator auf einem Commit; Bericht `lean/prosa/s12_17_schlusslauf.md`), ein Subagent, keine Fremdmodell-Anfrage. Die dritte Fremdmodell-Anfrage (Sol, Aussagen-Abgleich des Endsatzes) ist laut Orchestrator bisher nicht gestellt; der Abgleich von `Challenge328.lean` durch S12-09 und Sol liegt aus Runde 2 vor.
- **Vorbereitung `pruefvermerke/B-038.md`:** Vermerk zum Schlusslauf angelegt, Laufnummern und Feststellung des Orchestrators offen.
- Kein Statuswechsel.

## 30.11.2026 · Stufe 12, Runde 5 abgeschlossen, Schlusslauf, Ende der Stufe (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **Nachtrag zu den Läufen aus Runde 3 und 4**, von der Schreibhand im Log nachgesehen:
  - Zweitlauf auf `c47bc26` (46477988639, Job 142057250707): success, fertig 18:29:13 UTC; „lines with 'error': 0“, „L4C-SUMMARY|checked=113|ok=113|failed=0“, vier Zeilen „L4C-FRESH|…|exit=0“.
  - Auf `c18e4b7` (gemeinsamer Kopf nach Runde 4): Bau 46483561434, Job 142077062147, success: „SORRY: 0 declaration(s) …“, „SORRY: 0 'sorry' token(s) …“, „TOTAL: STANDARD=175“, „SKELETON <3,2,8> (L-01 to L-36): 0 with sorryAx, 36 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36“, „'MatMulRank.rank_three_two_eight_eq_40' depends on axioms: [propext, Classical.choice, Quot.sound]“. Comparator 46483561413 success (Paare 444, 327, fam, fam3 je „OK“, Paar 328 noch nicht in der Schleife). Zweitlauf 46483561363 success (bis 19:06:17 UTC), „lines with 'error': 0“, „L4C-SUMMARY|checked=113|ok=113|failed=0“.
- **Geliefert Runde 5:** S12-17 Schlusslauf, Pull Request 344 an `stufe12`, Commit `fa39c6c` 18:24:25 UTC, Merge `14f8ea4` 18:43:52 UTC. Geändert nur `.github/workflows/comparator.yml` (Paar 328 in der Schleife), `.github/workflows/zweitlauf.yml` (Endsatz, untere und obere Schranke im Axiom-Abschnitt, `leanchecker --fresh` auf `Solution328`) und `lean/prosa/s12_17_schlusslauf.md`. Laut Meldung von S12-17 abgelesen: Diffs zwischen `main` und `stufe12` an README, `ergebnisse/`, den vier Aussagen-Dateien und den Dateien zu B-037 leer; Definitionsblock in `Challenge328.lean` zeichengleich; Zusatz L-35 ohne `sorry`, nur Standard-Axiome (ohne Status). Die Schlussmeldung von S12-17 zum Zweitlauf stand bei der Meldung des Orchestrators noch aus; maßgeblich ist die Lesung der Schreibhand.
- **Läufe auf `14f8ea4`**, von der Schreibhand im Log nachgesehen (wörtliche Zeilen in `pruefvermerke/B-038.md`):
  - Bau 46487499546, Job 142090899401, success (18:43:58–18:48:09 UTC): SORRY 0 (Deklarationen und Tokens), „TOTAL: STANDARD=175“, SKELETON <3,2,8> 0 mit `sorryAx`, 36 ohne; Endsatz, `R328.rank_eq_40`, `R328.lower_bound_328` und `Upper3x2x8.rank_three_two_eight_le_40` je nur `propext`, `Classical.choice`, `Quot.sound`.
  - Comparator 46487499642, Job 142090899123, success (18:43:59–19:02:35 UTC): Paar 328 runA, runB, con-ron je exit=0, Gegenprobe exit=1 (erwartet), „COMPARATOR-SUMMARY|328|MatMulRank.Challenge328|MatMulRank.Solution328|OK“; Paare 444, 327, fam, fam3 je „OK“; sha256 von `Challenge328.lean` im Log `70ca3978…b784`.
  - Zweitlauf 46487499873, Job 142105115844, success (bis 19:49:24 UTC): „lines with 'error': 0“, „L4C-SUMMARY|checked=113|ok=113|failed=0“, fünf Zeilen „L4C-FRESH|…|exit=0“, darunter „L4C-FRESH|MatMulRank.Solution328|exit=0“.
  - `Challenge328.lean` auf `14f8ea4`: Blob `7357b0c`, seit `ffc8f75` unverändert.
- **Feststellung des Orchestrators** (19:50 UTC), im Wortlaut: „Der Endsatz MatMulRank.rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40 liegt auf stufe12 bei 14f8ea4. Auf diesem Commit sind Bau ohne sorry (SORRY 0, SKELETON <3,2,8> 0 mit sorryAx, 36 ohne), Axiom-Bericht (Endsatz nur propext, Classical.choice, Quot.sound), Zweitlauf (113 von 113 OK, L4C-FRESH für Solution328 exit=0) und Comparator (Paar 328 OK, Gegenprobe wie erwartet abgelehnt) grün. Der Aussagen-Abgleich der Aussagen-Datei durch Prüfer S12-09 und GPT 6.2 Sol lautet beide Male ‚stimmt überein‘, und Challenge328.lean ist seither unverändert (Blob 7357b0c). Damit ist B-038 geprüft nach 5.1. Zwischenaussagen, untere und obere Schranke und der Zusatz erhalten keinen eigenen Status. Die in Runde 2 gemeldete Lücke (5R.2) ist seit Runde 3 geschlossen (L-36). Das Fertig-Kriterium der Stufe 12 ist erfüllt, der Orchestrator hält an und berichtet. Kein Mensch vom Fach hat den Beweis gelesen. Nichts davon wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet; README, ergebnisse/ und lean/ auf main sind unverändert, der Merge von stufe12 nach main wartet auf seine Freigabe, kein Agent reicht ein.“
- **Statuswechsel (Orchestrator):** B-038 vermutet → geprüft nach 5.1. Eingetragen in `pruefvermerke/B-038.md`, `pruefvermerke/README.md` und in der Tabelle von `STATUS.md`.
- **Verbrauch Runde 5:** 1 Subagent (S12-17), keine Fremdmodell-Anfrage. Dauer aus Git: Vergabe 18:24 UTC bis zum Merge `14f8ea4` (18:43:52 UTC) etwa 20 Minuten, bis zum Ende des Zweitlaufs (19:49:24 UTC) etwa 85 Minuten.
- **Verbrauch Stufe 12:** 5 von 10 Runden; 18 Subagenten (5, 5, 1, 6, 1); 2 von 3 Fremdmodell-Anfragen (Astra 0,07 US-$, Sol unter 0,01 US-$), die dritte (Sol, Aussagen-Abgleich des Endsatzes) nicht gestellt. Dauer aus Git und Actions: Startnachricht 15:46:16 UTC bis Ende des Zweitlaufs auf `14f8ea4` 19:49:24 UTC, etwa 4 Stunden 3 Minuten. Darin Wartezeit auf Merges durch Justus etwa 6 Minuten: PR 322 und 324 (Bitte 16:14 UTC, Merges 16:15:44 und 16:16:01 UTC, etwa 2 Minuten) und PR 329 (Bitte 16:47 UTC, Merge 16:50:52 UTC, etwa 4 Minuten). Weitere Merge-Bitten an Justus sind in dieser Stufe nicht gemeldet; der Merger ist aus Git nicht unterscheidbar.
- **Offene Punkte für Justus** in `STATUS.md`: 32 (Workflow-Commit aus PR 318 auf `main`), 33 (Merge von `stufe12` nach `main`), 34 (öffentliche Nennung von B-038), 35 (Gegenprobe zu (D3) und (E1)), 36 (Offenlegung von S12-11), 37 (Hilfszweige der Bridge).
- Der Orchestrator hält an und berichtet.

## 30.11.2026 · Stufe 12, Nachtrag nach dem Ende der Stufe (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- S12-17 hat nach dem Schlusslauf seinen Bericht mit Pull Request 346 nach `stufe12` gemergt: Commit `42ed89e` 19:50:24 UTC, Merge `938b5a6` 19:54:56 UTC. Der Kopf von `stufe12` liegt damit einen Commit hinter dem geprüften Commit `14f8ea4`.
- In Git nachgesehen: Pull Request 346 ändert nur `lean/prosa/s12_17_schlusslauf.md` (Diff `14f8ea4`..`938b5a6`: eine Datei). `lean/MatMulRank/Challenge328.lean` (Blob `7357b0c`) und `lean/MatMulRank/Solution328.lean` (Blob `5069c70`) sind auf `14f8ea4` und `938b5a6` gleich.
- Läufe auf `938b5a6`, von der Schreibhand im Log nachgesehen:
  - Bau 46500424188, Job 142136622296, success (19:55:05–19:59:01 UTC): „commit: 938b5a684e485949ca4cdeb1e4a463f3bb14524f“, SORRY 0 (Deklarationen und Tokens), „TOTAL: STANDARD=175“, „SKELETON <3,2,8> (L-01 to L-36): 0 with sorryAx, 36 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36“, „'MatMulRank.rank_three_two_eight_eq_40' depends on axioms: [propext, Classical.choice, Quot.sound]“.
  - Comparator 46500423771, Job 142136620455, success (19:55:04–20:11:36 UTC): „CHECKED COMMIT: 938b5a6…“, Paare 444, 327, fam, fam3 und 328 je „OK“, Gegenprobe zu 328 „exit=1 (expected non-zero)“.
  - Zweitlauf 46500423748, Job 142136620864, success (19:55:04–20:37:36 UTC): „lines with 'error': 0“, „L4C-SUMMARY|checked=113|ok=113|failed=0“, „L4C-FRESH|MatMulRank.Solution328|exit=0“, Endsatz nur `propext`, `Classical.choice`, `Quot.sound`.
- Schlussmeldung von S12-17 zum Zweitlauf auf `14f8ea4` (Lauf 46487499873, Job 142105115844, 19:06:20 bis 19:49:21 UTC) laut Orchestrator gleich der Lesung der Schreibhand.
- Kein Statuswechsel.

## 30.11.2026 · Freigabe von Justus zu B-038: Merge nach `main` und Nennung im Repo (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts.

- **Freigabe:** Justus am 30.11.2026 um 21:05 MEZ, im Wortlaut „Freigabe“, auf den Vorschlag des Chats, nach diesem Wort den Pull Request `stufe12` nach `main` und einen zweiten mit README und `ergebnisse/rang-328.md` anzulegen. Sie betrifft die Punkte 33 und 34 aus `STATUS.md`. Kein Statuswechsel; den Status von B-038 hat der Orchestrator gesetzt (`pruefvermerke/B-038.md`).
- **Vom Chat vorher nachgesehen** (Git und Actions, gegen 20:00 UTC): auf `14f8ea4` Bau 46487499546 („SORRY: 0“ in beiden Zeilen, Endsatz nur mit `propext`, `Classical.choice`, `Quot.sound`; alle 175 Axiom-Zeilen des Laufs nennen nur diese drei), Comparator 46487499642 („COMPARATOR-SUMMARY|328|MatMulRank.Challenge328|MatMulRank.Solution328|OK“, die vier älteren Paare ebenfalls OK) und Zweitlauf 46487499873 („L4C-SUMMARY|checked=113|ok=113|failed=0“), je success. `Challenge328.lean` auf `stufe12` nur von `ffc8f75` berührt, Blob `7357b0c`. In den Lean-Quellen auf `stufe12` kein `sorry` außerhalb der fünf Aussagen-Dateien und der Kommentare, kein `axiom`-Befehl, `native_decide` nur in Kommentaren. Der Kopf von `stufe12` ist `938b5a6` (Pull Request 346) und weicht von `14f8ea4` nur in `lean/prosa/s12_17_schlusslauf.md` ab; dort Bau 46500424188 success, Comparator 46500423771 und Zweitlauf 46500423748 liefen beim Eintrag noch. `stufe12` ändert gegenüber `main` nur Dateien unter `lean/`, `verfahren/` und `.github/`. Probe `git merge-tree` von `main` (`081bbd7`) und `stufe12`: ohne Konflikt.
- **Pull Request 348** (`stufe12` nach `main`) vom Chat angelegt. Den Merge macht Justus.
- **Nennung im Repo**, eigener Pull Request des Chats an `main`: neue Datei `ergebnisse/rang-328.md` (englisch, nach dem Muster von `ergebnisse/rang-327.md`); in `README.md` der Statusabsatz, eine neue Zeile der Tabelle „Targets“, der Schlusssatz der Zeile zu ⟨3,2,5k+3⟩ und der Abschnitt „⟨3,2,8⟩ in Lean“; in `ergebnisse/schranke-familie-3.md` ein datierter Nachtrag unter der Kopfzeile, der Text darunter bleibt. Die Dateien, auf die sie verweisen, liegen erst nach dem Merge von 348 auf `main`; deshalb zuerst 348. Zahlen, Laufnummern, Zeilennummern und Satznamen sind aus `pruefvermerke/B-038.md`, `lean/prosa/s12_328_bauplan.md`, `lean/prosa/s12_17_schlusslauf.md`, den Actions-Logs und den Lean-Dateien auf `stufe12` abgelesen. Kein Prüfer hat die Texte gelesen.
- **Nicht geändert:** `PROTOKOLL.md` (auch die Tabelle in Abschnitt 2 nicht), `CLAUDE.md`, `pruefvermerke/`, `behauptungen/`, alles unter `lean/`, `verfahren/` und `.github/`.
- **Palomar:** keine Einreichung. Zeitpunkt und Zuschnitt eines gemeinsamen Eintrags entscheidet Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.

## 01.12.2026 · Erkundung außerhalb der Stufen: Restfälle nach Stufe 12, Gemini, Astra und Sol zum Restfall m ≡ 4 mod 5 (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Keine Stufe, kein Status, keine Prüfung nach Abschnitt 5; alles Folgende ist ungeprüfte Prosa oder Rechnung.

- **Pull Request 351** (30.11., von Justus gemergt): `erkundung/m3-vermutung/` (Auszählung der Restfälle mit den Werkzeugen aus Stufe 11 und 12; die Vermutung η ≤ d des Chats, durch `m3probe.py` widerlegt) und `versuche/V-M3-moduldefekt.md`. Der Logbuch-Eintrag dazu fehlte bis hierher.
- **Gemini (App, von Justus selbst befragt, ohne Kosten über die Bridge):** Analyse des einen Restfalls für m = 5k + 4 und Ideen zu m = 9; Text unter `erkundung/astra-erweiterung-5/gemini-zusammenfassung.txt`, Nachtrag des Chats in `gemini-nachtrag.md`. Gemini schließt den Restfall nicht.
- **GPT 6.2 Astra** (Bridge, Batch, „Jetzt ein Astra Auftrag dazu“ von Justus am 01.12., 09:02 MEZ; 0,48 US-$): Auftrag `erkundung/astra-erweiterung-5/auftrag.md`, Antwort `openrouter/antwort.md`. Astra gibt einen Prosa-Beweis an, dass der Restfall (rk L = q, rk H = 2k + 3, dim D_N = 3k + 1, dim V_0 = 3k − 1, dim K″ = dim K′ + dim J³_0 + 1) für k ≥ 4 auf einen Widerspruch führt (Kegelschnitt durch die Punkte, auf denen V_0 lebt).
- **GPT 6.2 Sol** (Bridge, Batch, „Go.“ von Justus am 01.12., 09:29 MEZ; 0,09 US-$): Wegprüfung, Auftrag `auftrag-wegpruefung.md`, Antwort `openrouter/wegpruefung-sol.md`. Urteil dort: jeder Schritt folgt, eine Ergänzung zur Glattheit des Kegelschnitts, keine offene Lücke.
- Der Chat hat Astras Text einmal gegen den Bauplan gelesen ((T15), (D2) nachgeschlagen) und keine Lücke gefunden. Das ersetzt keine Prüfung und kein Lean. Dass für k ≥ 3 nur dieser Restfall bleibt, stammt aus der Auszählung, nicht aus Lean.
- Verbrauch: keine Subagenten; zwei Fremdmodell-Anfragen, zusammen 0,57 US-$. Außerhalb der Stufen damit bisher 3,15 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README. Ob daraus eine Stufe wird, entscheidet Justus.

## 01.12.2026 · Erkundung außerhalb der Stufen, zweiter Teil: allgemeine Schranke für dim V_0 und die Frage nach der Steigung (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Keine Stufe, kein Status, keine Prüfung nach Abschnitt 5; alles Folgende ist ungeprüfte Prosa.

- **Gemini (App, von Justus befragt):** wendet den Kegelschnitt-Beweis auf die Restklassen m ≡ 0 und m ≡ 1 mod 5 an; danach bleiben für große k vier Restfälle, alle mit dim(V_0·P_1) ≥ dim V_0 + 3. Geminis Texte dazu liegen nicht im Repo; die Lage steht in `erkundung/astra-erweiterung-6/auftrag.md`.
- **GPT 6.2 Astra** („Go“ von Justus, 10:56 MEZ; 0,49 US-$): `erkundung/astra-erweiterung-6/auftrag.md`, Antwort `openrouter/antwort.md`. Prosa-Beweis einer Schranke dim V_0 ≤ (5t + ε)·B + t²(t − 1) mit t = dim(V_0·P_1) − dim V_0 und B = t(t+1)/2; dazu ein Verfahren in Charakteristik 2, das Geminis allgemeine Fassung für t = 2 bei dim V_0 = 1 widerlegt.
- **GPT 6.2 Sol, Wegprüfung** („Go Sol“, 11:25 MEZ; 0,08 US-$): `auftrag-wegpruefung.md`, Antwort `openrouter/wegpruefung-sol.md`. Urteil dort: keine offene Folgerungslücke nach Ergänzungen an fünf Stellen.
- **GPT 6.2 Sol, Frage nach einer linearen Schranke** („Go Sol.“, 11:39 MEZ; 0,12 US-$): `auftrag-hebel.md`, Antwort `openrouter/hebel-sol.md`. Ergebnis dort: Eine Schranke dim V_0 ≤ C·(t + ε) folgt aus den im Beweis benutzten Eigenschaften nicht; Gegenbeispiel in Charakteristik 2 mit ε = 0 und dim V_0 = t(t−1)/2 aus sehr langen Zerlegungen. Die vier Hilfsungleichungen des Chats (39m − 8r ≤ dim V_0 und drei weitere) gelten mit einer Einschränkung bei der vierten.
- Schwellen, vom Chat ausgerechnet und ungeprüft: Träfen die Prosa-Beweise und die Auszählung zu, läge die untere Schranke eins über Yang für m ≡ 4 mod 5 ab m = 24, für m ≡ 0 ab m = 220, für m ≡ 1 ab m = 476.
- Verbrauch: keine Subagenten; drei Fremdmodell-Anfragen, zusammen 0,69 US-$. Außerhalb der Stufen damit bisher 3,84 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README. Ob daraus eine Stufe wird, entscheidet Justus.

## 01.12.2026 · Erkundung außerhalb der Stufen, dritter Teil: Prosa-Beweis einer Steigung über 24/5 in Charakteristik ≠ 2 (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Keine Stufe, kein Status, keine Prüfung nach Abschnitt 5; alles Folgende ist ungeprüfte Prosa.

- **GPT 6.2 Astra** („Go Astra für die 2 offenen Fragen“ von Justus, 12:00 MEZ; 0,61 US-$): `erkundung/astra-erweiterung-7/auftrag.md`, Antwort `openrouter/antwort.md`. Behauptet wird: Über Körpern der Charakteristik ≠ 2 gilt in einem Rahmen mit einer freien Variablen z (Spaltenwechsel A_i + z·B_i, über K(z)) dim V_0 ≤ 6ε; zusammen mit den Dimensionsgleichungen aus `erkundung/astra-erweiterung-6/openrouter/hebel-sol.md` folgt 5r − 24m ≥ 3m/88, also r ≥ (24/5 + 3/440)·m für jedes Verfahren der Länge r für ⟨3,2,m⟩. Für Charakteristik 2 nur ein Teilergebnis und eine Vermutung.
- **GPT 6.2 Sol, Wegprüfung** („Go Sol (Batch)“, 13:07 MEZ; 0,08 US-$): `auftrag-wegpruefung.md`, Antwort `openrouter/wegpruefung-sol.md`. Urteil dort: keine Lücke außer einer von Sol selbst geschlossenen Ergänzung zum Fehlerraum; die Dimensionsgleichungen brauchen nur (SC).
- **Gemini (App, von Justus befragt, Text nicht im Repo):** findet in fünf Portionen keine Lücke; Nebenbefund dim V_0 ≤ 4ε.
- Der Chat hat den Kern (Ableitungsformel, Abbruch der Zweierkette, beide totalen Ableitungen, Längenrechnung) einmal Formel für Formel nachgerechnet und keinen Fehler gefunden. Das ersetzt weder eine Prüfung nach Abschnitt 5 noch Lean. An echten Verfahren lässt sich die Aussage nicht testen.
- Verbrauch: keine Subagenten; zwei Fremdmodell-Anfragen, zusammen 0,69 US-$. Außerhalb der Stufen damit bisher 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README. Nichts davon ist öffentlich als Ergebnis genannt. Ob daraus eine Stufe wird, entscheidet Justus.

## 01.12.2026 · Erkundung außerhalb der Stufen, vierter Teil: Zahlenprobe der Dimensionsgleichungen und Bauplan für eine Lean-Fassung (Chat außerhalb des Projekts)

Eingetragen im Auftrag von Justus aus einem Chat außerhalb des Projekts. Keine Stufe, kein Status, keine Prüfung nach Abschnitt 5.

- **PR 355** (Zweig `codex/gleichungstest`, von Justus über Codex beauftragt und von ihm gemergt): `erkundung/gleichungstest/` mit `schlupfprobe.py`, `ausgabe.txt`, `notiz.md`. Der Chat hat das Skript nachgelaufen (`python3 -I -B`, 23 s): Ausgabe gleich der abgelegten, 164 Fälle, keine Abweichung. Einschränkung: Die Gleichungen folgen rechnerisch aus den Definitionen der Schlupfgrößen, und in allen Fällen ist V_0 = 0. Die Probe sagt deshalb wenig über den Steigungsbeweis.
- **PR 356** (Zweig `erkundung/steigung-bauplan`, über Codex; nach Angabe von Justus GPT 6.2 Astra, Stufe hoch; beim Eintrag noch offen): `erkundung/steigung-bauplan/bauplan.md` und `QuadraticJet.lean`. Bauplan für eine Lean-Fassung von `2115 * m ≤ 440 * tensorRank K 3 2 m` bei 2 ≠ 0, mit 25 neuen Aussagen (S-01 bis S-25) in sechs Paketen und einem Zwischenziel zum Abbrechen.
- Vom Chat im Repo nachgesehen: Alle in den Abschnitten 2, 4 und 5 des Bauplans genannten Bestandssätze, die der Chat gesucht hat (29 Namen), stehen in den angegebenen Dateien. Bei `S8.kpp_dim_bound_alg`, `S8.hyp_map_mul_le_Kprime`, `R328.d2`, `R328.d4`, `Fam3.k1`, `Fam.brent_groups_gen`, `Fam.decomp_gen` und `Fam.frame_gen` hat er die Voraussetzungen gelesen: beliebige m und r, höchstens (SC); nur `Fam.frame_gen` verlangt einen unendlichen Körper und α ≠ 0. Der Definitionsblock im Entwurf der Aussagen-Datei ist bytegleich mit dem in `lean/MatMulRank/Challenge328.lean`. `le_tensorRank_of_infinite` passt für einen Satz mit 2 ≠ 0 nicht, weil es die Schranke über allen unendlichen Körpern verlangt; der Bauplan geht stattdessen über `baseChange`.
- Vom Chat nicht nachgeprüft: der Lean-Lauf von `QuadraticJet.lean` und des Aussagen-Entwurfs (Angabe des Bauplans), die Mathlib-Namen, die Entwurfssignaturen S-02 bis S-25 und die Aufwandsschätzungen.
- Aus dem Bauplan festzuhalten: Für rationale Funktionen hat der Bauplan in Mathlib keine fertige Ableitung gefunden (S-03, dort als groß geschätzt). Wegen `Fam.frame_gen` braucht der Weg zwei Körpererweiterungen nacheinander. Das Fehlerbudget ε ≤ 3(g+d) muss am bewegten Verfahren bewiesen werden (S-10 bis S-13).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex lief über das ChatGPT-Abo von Justus. Außerhalb der Stufen weiter 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README. Ob daraus eine Stufe wird, entscheidet Justus.

## 01.12.2026 · Erkundung außerhalb der Stufen, fünfter Teil: Paket D des Bauplans in Lean (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **PR 358** (Zweig `codex/steigung-fehlerraum`, von Justus über Codex beauftragt, nach seiner Angabe GPT 6.2 Sol, Stufe hoch; von ihm gemergt): `erkundung/steigung-bauplan/paket-d/` mit `SlopeErrorSpace.lean` und `bericht.md`. Inhalt: S-07, S-10, S-11, S-12 und S-13 des Bauplans, also dim E ≤ 3·(g+d) allein aus (SC).
- Vom Chat in der Lean-Datei nachgesehen: kein `sorry`, kein `admit`, kein `native_decide`, kein `axiom`, keine zusätzliche Hypothese über `variable`; Definitionen wie im Bauplan.
- Vom Chat nicht nachgeprüft: dass die Datei durch Lean läuft (Angabe von Codex im Bericht); ein Mathlib-Bau wäre hier zu teuer.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex lief über das ChatGPT-Abo von Justus. Außerhalb der Stufen weiter 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 01.12.2026 · Erkundung außerhalb der Stufen, sechster Teil: Paket A des Bauplans in Lean (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **PR 360** (Zweig `codex/steigung-polynome`, von Justus über Codex beauftragt, Prompt vom Chat; von Justus gemergt): `erkundung/steigung-bauplan/paket-a/` mit `SlopePolynomial.lean` und `bericht.md`. Inhalt: S-01 bis S-04 des Bauplans, darunter S-03, eine k-Derivation auf `RatFunc k` mit D X = 1 ohne Annahme an die Charakteristik.
- Vom Chat nachgesehen: nur die zwei neuen Dateien; in der Lean-Datei kein `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable` nur für Körper und Indexmenge. Satzköpfe von S-01 bis S-03 und die Definitionen `aff` und `jet` wie im Bauplan; in S-04 ist die Auswertungsstelle ausdrücklich `RatFunc.X`. `#print axioms` laut Bericht nur `propext`, `Classical.choice`, `Quot.sound`.
- Vom Chat nicht nachgeprüft: der Lean-Lauf (Angabe von Codex: Exitcode 0 aus `lean/`, Lean 4.36.0, Mathlib `fc4f59e`).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex lief über das ChatGPT-Abo von Justus. Außerhalb der Stufen weiter 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 01.12.2026 · Erkundung außerhalb der Stufen, siebter Teil: Defektklassifikation für 3×2×12 und 3×2×13 (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/defektklassifikation/`: Skript von ChatGPT (normaler Chat von Justus, kein Codex, keine Bridge), das die ganzzahligen Defekttupel aus den Dimensionsbedingungen von `hebel-sol.md` und `antwort.md` (Steigung) für m = 12, r = 59 und m = 13, r = 64 aufzählt. Dazu Ausgabe, ein Zusatztest mit (E0) und (E1) und eine Notiz.
- Vom Chat nachgelaufen (`python3 -I -B`): 37 und 60 Kerntupel im normalisierten Rahmen, gleich der Angabe von ChatGPT. Acht zitierte Bedingungen gegen die Quellzeilen gehalten, alle passend. Mit (E0) und (E1) fällt kein Kerntupel weg.
- Nicht nachgeprüft: die eigenen Herleitungen von ChatGPT im Skript (markiert mit „D") und die Prosasätze selbst.
- Festzuhalten: Der Steigungsbeweis schließt bei Länge knapp unter 5m nichts aus, weil sein Hauptterm (3m−8x)/5 dort negativ ist; das steht auch in `antwort.md`. Für 3×2×12 und 3×2×13 bräuchte es strukturelle Argumente je Profil oder ein einheitliches.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 01.12.2026 · Erkundung außerhalb der Stufen, achter Teil: Fälle mit d = 0 der Defektklassifikation (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/defektklassifikation/`: `buendel.md` (Prosa von ChatGPT: Identität dim U = p − g bei d = 0 und ein Büschel-Hilfssatz „d = 0, g = 1, p = 2 ⇒ s ≤ 1"), erweitertes Skript mit hier erzeugter Ausgabe, Nachtrag in `notiz.md`. Kerntupel mit d = 0: 22 → 18 (m = 12), 32 → 27 (m = 13).
- Vom Chat gelesen, nicht geprüft; Einzelheiten im Nachtrag der Notiz. Bei g = 0 bleiben Fälle, die keines der vorhandenen Werkzeuge erreicht. Die Linie ruht, Entscheidung von Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, neunter Teil: Brent-Kopplung und (E2) (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/defektklassifikation/brent-kopplung/`: Analyse von Gemini zu den Fällen g = 0 mit abstraktem Gegenmodell, Notiz von ChatGPT zur Kopplung über π mit dem Satz (E2) (6·dim D_N ≤ dim K′ bei D = 0 und 2 ≠ 0), Audit von Gemini, zwei Antworten von ChatGPT, eine Prüfnotiz des Chats.
- Vom Chat nachgerechnet: der Beweis von (E2) und die zitierten Lean-Signaturen; Einzelheiten und alles nicht Nachgesehene in `pruefnotiz.md`. Bei g = 0 fällt damit eines der vier Kerntupel, nur in Charakteristik ≠ 2.
- Nächster Schritt nach Entscheidung von Justus: Lean-Fassung von (E2) durch Codex unter `erkundung/defektklassifikation/e2-lean/`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,53 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Außerhalb der Stufen: Steigung in Lean (Pakete B, C, E, F), Palomar-Metadaten, Gegenlesen durch Sol (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **PR 366 bis 370** (Codex über das ChatGPT-Abo von Justus, Prompts vom Chat; von Justus gemergt): `erkundung/steigung-bauplan/paket-b/` (S-05, S-06), `paket-c/` (S-08, S-09, mit markierter Kopie aus Paket D), `paket-e/` (S-14 bis S-20) und `paket-f/` (gemeinsamer Bau der Pakete, S-21 bis S-25, `ChallengeSlope.lean`, `SolutionSlope.lean`). Endsatz `MatMulRank.rank_three_two_slope_lower_bound`: 2115·m ≤ 440·R(⟨3,2,m⟩) bei 2 ≠ 0.
- Vom Chat je PR nachgesehen: nur Dateien im erlaubten Ordner; kein `sorry` außer dem Satzplatz in `ChallengeSlope.lean`; kein `admit`, `native_decide`, `axiom`, `opaque`; keine Annahmen über `variable`; Satzköpfe gegen den Bauplan; `Moves` feldweise wie im Bauplan; die Kopie aus Paket D in C zeichengleich; sha256 der für den Lauf kopierten Pakete gleich den Dateien auf `main`; `ChallengeSlope.lean` zeichengleich mit dem Lean-Block in Abschnitt 1 des Bauplans, Definitionsblock gleich `Challenge328.lean`.
- Vom Chat nicht nachgeprüft: alle Lean-Läufe (Angaben von Codex, auch der gemeinsame Bau mit Exitcode 0 und den Axiomen `propext`, `Classical.choice`, `Quot.sound`). Kein Lauf in der CI des Projekts, kein Zweitlauf, kein Comparator, kein Aussagen-Abgleich.
- **PR 365:** Entwürfe `lean/palomar328/formalization.yaml` und `lean/palomarFamily3/formalization.yaml` für die Einreichung von B-038 und B-037 als zwei Einträge (Entscheidung von Justus, die Steigung später als eigener Eintrag). Grundlage vom Chat nachgesehen: Lean-Dateien beider Einträge auf `main` gleich den geprüften Commits; Bau, Zweitlauf und Comparator auf `main` bei `7cfdd4b` grün (Läufe 46578903510, 46578903442, 46578903424), beide Paare OK, 113 von 113 Modulen. Literatursuche am 01.12.2026 (zwei Websuchen zu unteren Schranken für ⟨3,2,8⟩ und ⟨3,2,m⟩): nichts Neues über die angegebenen Quellen hinaus.
- **Gegenlesen der Entwürfe** durch GPT 6.2 Sol über die Bridge (`erkundung/palomar-metadaten/openrouter/antwort-sol.md`, 0,13 US-$, Go von Justus). Übernommen: Kopfkommentar zum Einreichungsstand, Verweis auf `Fam.frame_gen` (frame_b0 folgt dessen Beweis, ruft ihn nicht auf), Formulierung zu Yangs allgemeiner Schranke. Nicht übernommen, weil vom Chat an Quellen außerhalb der Anhänge belegt: Läufe auf `7cfdd4b`, Satznamen, Palomar-Nummern, Literaturangaben.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen damit 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, Lean-Dateien, `ergebnisse/`, README.

## 02.12.2026 · Vor der Palomar-Einreichung: Modulpflicht (Chat außerhalb des Projekts)

- `erkundung/steigung-bauplan/QuadraticJet.lean` (PR 356, ohne Modulkopf) in `QuadraticJet.lean.txt` umbenannt, Inhalt unverändert, mit `HINWEIS-QuadraticJet.txt`. Grund: Palomar verlangt das Modulsystem für jede `.lean`-Datei im Repo (`palomar/ANFORDERUNGEN.md`, P-13, OF-1); Vorgehen wie bei `versuche/s2-19-abgleich/Check.lean.txt`. Alle übrigen `.lean`-Dateien außerhalb von `lean/` beginnen mit `module` (vom Chat nachgesehen).

## 02.12.2026 · Erkundung außerhalb der Stufen, zehnter Teil: Lean-Fassung von (E2) (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 372 (Codex): `erkundung/defektklassifikation/e2-lean/R328E2.lean` mit `e2_brent_n1`, `e2_brent_n3`, `e2` (unter `Scaled`, |Y| = 2·dim K′, 2 ≠ 0: 6·dim D_N ≤ dim(J·P₁)), `e2_kprime`, `e2_m12`, dazu `bericht.md`. Die Annahme d = 0 wird nicht gebraucht.
- Vom Chat nachgesehen: nur erlaubte Dateien, kein `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, keine eigenen Definitionen, keine versteckten `variable`-Annahmen, Satzkopf von `e2` zeichengleich mit dem Auftrag, lokale Kopie von `e0_triple` mit unveränderter Aussage.
- Nicht nachgeprüft: der Lean-Lauf (nur Angabe von Codex: Exitcode 0, Axiome nur `propext`, `Classical.choice`, `Quot.sound`). Kein Lauf in der CI, kein Zweitlauf, kein Comparator. Die Datei liegt nicht im Lake-Projekt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, elfter Teil: Lage und Richtungen nach Astra (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 376 (Codex, Modell Astra, Prompt vom Chat): `erkundung/astra-lage/antwort.md`, Lagebild und drei Richtungen. Vorrang hat die Blockfrage aus der Abflachung: Gilt B_u C_tᵀ A_u = δ_tu·I₂ für l Rang-zwei-Summanden, so l ≤ m? Bei p = 0 folgte daraus Länge ≥ 5m.
- Vom Chat nachgerechnet: die Abflachung (Zeilen (i, j′, k), Spalten (j, k′, i′); Summand vom Rang rk A_t; bei p = 0 exakte Blockorthogonalität), die Fälle m = 2 (höchstens ein Block) und m = 3 (l ≤ 3) von Hand, zwei Zitate stichprobenartig. Nicht nachgeprüft: Astras endliche Rechnung bei m = 4 über 𝔽₂, Richtung 1.
- Neu im Ordner: `abflachung_p.py` mit Ausgabe. Die vier Verfahren unter `verfahren/` für m = 5 bis 8 haben alle p = 0 und genau m Rang-zwei-Summanden; die vermutete Schranke wäre dort scharf.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, zwölfter Teil: Blockorthogonalität der Abflachung (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 378 (Codex, Prompt vom Chat): `erkundung/abflachung-bloecke/`. Blockidentität an den vier bekannten Verfahren exakt nachgerechnet (auch Rang-eins-Blöcke); Suche nach l = m + 1 Rang-zwei-Blöcken ohne Fund bei m = 4 über 𝔽₃ und 𝔽₅ und bei m = 5 über 𝔽₂; Prosabeweis für l ≤ m bei m ≤ 4 über jedem Körper. Für m ≥ 5 offen, Stelle benannt.
- Vom Chat nachgesehen: beide Skripte selbst laufen lassen, alle Ausgaben zeichengleich; den Beweis für m = 4 Schritt für Schritt gelesen, keine Lücke gefunden. Keine Literaturprüfung.
- Einordnung: Auch der volle Satz erfasst nur Verfahren mit p = 0; für Länge 59 bei m = 12 reicht er allein nicht.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, dreizehnter Teil: Blockorthogonalität bei fünf Spalten (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 380 (Codex, Sol, Prompt vom Chat): `erkundung/abflachung-bloecke/m5/`. Prosabeweis für l ≤ 5 bei m = 5 über jedem Körper (Rang drei von Cₜ ausgeschlossen, bei Rang zwei drei Zweierzyklen, Widerspruch über die Bildebenen); Suchen ohne Fund für l = 6 bei m = 5 über 𝔽₃ und für l = 7 bei m = 6 über 𝔽₂; Struktur der 240 Bahnen bei m = 5 über 𝔽₂. Ab m = 6 offen, Stelle benannt.
- Vom Chat nachgesehen: nur Dateien im erlaubten Ordner; die Suche m = 5 über 𝔽₃ selbst laufen lassen, Ausgabe zeichengleich; den Beweis Schritt für Schritt gelesen, keine Lücke gefunden. Nicht nachgerechnet: Lauf m = 6 über 𝔽₂, Strukturtabelle. Keine Literaturprüfung.
- Einordnung: Für m ≤ 5 ist 5m als untere Schranke schon bekannt; Wert hat die Linie nur, wenn ein Argument für alle m gelingt, und auch dann nur für Verfahren mit p = 0.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, vierzehnter Teil: Literatur zur Abflachung (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/abflachung-bloecke/literatur/`: Bericht von Gemini Deep Research (Gemini-App, Prompt vom Chat) und Einordnung des Chats.
- Befund: Blockorthogonalität und Defektkorrektur vom Rang Δ sind bekannt (Yang u. a. arXiv:2609.18722, Prop. 5.3; Tomar arXiv:2610.11823, Abschnitt 4.2, vom Chat an der Quelle nachgesehen). Die Schranke l ≤ m für Rang-zwei-Blöcke bei 3×2 fand Gemini nicht. Nachgerechnet: Geminis Familie mit Grenzwert bei m = 2 und die Umformulierung über sl₂. Keine eigene Literaturprüfung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, fünfzehnter Teil: Spurdualität und Defekt eins (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 382 (Codex, Sol, Prompt vom Chat): `erkundung/abflachung-bloecke/allgemein/`. Die Vermutung dim W₀ ≥ 2l ist falsch: bei m = l = 6 über 𝔽₂ gibt es exakte Blöcke mit dim W₀ = 11. Bei m = 4, 5 über 𝔽₂ und 𝔽₃ gilt sie auf allen verträglichen Bahnen. Kürzere Beweise für m = 4 und für den Rang-drei-Ausschluss bei m = 5. Defekt eins: In vollständigen Abflachungen gilt l ≤ m + 1 bei m = 3, 4 über 𝔽₂; ein isolierter Sechserkern bei m = 4 lässt sich nicht ergänzen. Allgemeine Schranken offen.
- Vom Chat nachgesehen: nur Dateien im erlaubten Ordner; `zeugen.py` selbst laufen lassen, Ausgabe zeichengleich (Gegenbeispiel mit dim W₀ = 11, Kern bei Defekt eins). Nicht nachgerechnet: die übrigen Suchen, die Prosa.
- Einordnung: Der Hebel über W₀ ist für allgemeines m erledigt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, sechzehnter Teil: Steigung 150/31 und numerische Gegenprobe (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 383: `erkundung/steigung-150-31/uebergabe-chatgpt.md` (ChatGPT mit Teilen von Gemini: Prosabeweis für 150m ≤ 31r bei 2 ≠ 0 über den bewegten Rahmen, Lemmata L1 bis L7, S2) und `pruefnotiz.md`. Die Kette L1 bis L7 und die Arithmetik haben zwei Chats unabhängig gelesen und nachgerechnet, ohne Fehler zu finden. Nicht nachgesehen: der bewegte Rahmen selbst (aus PR 370), Charakteristik 2, Neuheit.
- PR 384 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/test/`, numerische Gegenprobe über 𝔽_p mit zufälligem z und T: 12 Verfahren × 5 Seeds, 1260 Vergleiche zu L1 bis L7, S2, DIM1 bis DIM3, keine Verletzung, keine Abweichung zwischen Seeds. Vom Chat selbst laufen lassen, Ausgaben zeichengleich.
- Einordnung: Die Gegenprobe fängt grobe Fehler (Vorzeichen, falsche Räume). Nicht trivial getestet sind die Ungleichungen nur an künstlichen Verfahren mit großen Defekten, weit weg von Länge um 4,84m; s > 0 kommt nur in einem Verfahren vor.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 4,66 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, siebzehnter Teil: Gegenlesen der Steigung durch Astra (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 385 (Codex, Astra, Prompt vom Chat): `erkundung/steigung-150-31/gegenlesen-astra.md`. Gegenlesen des Prosabeweises für 150m ≤ 31r (bei 2 ≠ 0) als Gegner, fünf Punkte (bewegter Rahmen, Ableitung nach z, generische Richtung, Rangzählung, Schluss auf die Länge): jeweils kein Fehler gefunden. Damit drei unabhängige Lesungen ohne Fund. Kein Lean-Lauf.
- Vom Chat nachgesehen: nur die eine Datei im PR; Gliederung und die Stelle zum bewegten Rahmen (Verweis auf `exists_moving_frame` und `moving_frame_coordinates` in `paket-b/SlopeFrame.lean`) gelesen.
- Parallel: Anfrage an GPT 6.2 Astra über die Bridge (Batch) zu Wegen über die Steigung 4,875 hinaus, Arbeitszweig `claude/astra-lage-2`; Ergebnis und Kosten folgen.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (siehe oben).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, achtzehnter Teil: Lean-Paket 1 zur Steigung und Astras Wege über 4,875 (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 386 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/lean/` mit `bauplan.md` (T-01 bis T-33 in vier Paketen), `bericht.md` und `paket-1/SlopeBrentFixed.lean` (T-01 bis T-13: Ξ und L1, T17, a_l·Z ⊆ K″, gerichtete Projektion P2, Brent-Paare auf H_λ samt D2*). Laut Codex Dateilauf mit Exitcode 0, Axiome nur `propext`, `Classical.choice`, `Quot.sound`; Satzköpfe der Pakete 2 bis 4 elaborieren, Beweise stehen aus.
- Vom Chat nachgesehen: nur Dateien im erlaubten Ordner; in der Lean-Datei kein `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable` nur Körper, Größen und Verfahren; Satzköpfe von L1 (`finrank_S_inf_L0`: dim(S ⊓ L₀) = d) und P2 (`projected_direction_bound`: ≤ g + d) passen zur Übergabe. Nicht nachgeprüft: der Lean-Lauf selbst, kein Lauf in der CI.
- Bridge: GPT 6.2 Astra (Batch, 0,45 US-$), `erkundung/astra-lage-2/` mit Auftrag und Antwort. Vorschläge: (A) Verlust von E2 auf echten quadratischen Nullrelationen t₂ ≤ 4(g + d), daraus Steigung 210/43 bei 2 ≠ 0; (B) Ergänzungsrang der Abflachung mit Tomars Korrektur, daraus l ≤ m + p und Steigung 5; (C) Einschrittrelationen mit zweitem Scherwert, n − f ≤ g + d, daraus 44/9 in jeder Charakteristik. Alle drei Rangsätze offen; die Konstanten in (A) und (C) sind gewählt, nicht begründet. Vom Chat nachgerechnet: die Folgerungen (A) ⇒ 210/43 und (C) ⇒ 44/9 aus DIM1 und DIM3.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (0,45 US-$). Außerhalb der Stufen damit 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, neunzehnter Teil: Lean-Paket 2, Rangtests, quadratische Relationsanalyse (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 389 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean` und `bericht-2.md`: im bewegten Rahmen L2, L3a, L3b, L4 in beiden Fassungen, RANK, PAIR. Laut Codex Dateilauf und Modulbau mit Exitcode 0, Axiome nur `propext`, `Classical.choice`, `Quot.sound`. Vom Chat nachgesehen: nur die zwei Dateien; kein `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable` ohne Annahmen; `moving_direction_bound` lautet ε ≤ g + 2d; die Richtung in L4 ist ein konstantes λ über k. Lauf nicht nachgeprüft.
- PR 388 (Codex, Sol, Prompt vom Chat): `erkundung/astra-lage-2/test/`, Rangtests zu Astras Vorschlägen (A) und (C): 17 Verfahren × 5 Seeds, nicht trivial (A) in 25, (C) in 35 Rahmen, keine Verletzung. Vom Chat selbst laufen lassen, Messwerte zeichengleich. Einordnung: In allen nicht trivialen Rahmen zu (A) war t₂ = 0; der Test ist dort schwach.
- `erkundung/steigung-150-31/quadratisch/`: Texte von ChatGPT (Steigungen 339/70 und 606/125 bei 2 ≠ 0, Ausrichtungsdefekt) und Gemini (Charakteristik 2, Audit, Ideen) mit Prüfnotiz. Q17 bis Q21 und die Arithmetik zu 606/125 vom Chat nachgerechnet, kein Fehler gefunden; Einzelheiten und Nichtgeprüftes in `pruefnotiz.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, zwanzigster Teil: Lean-Paket 3 zur Steigung 606/125 (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 391 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/lean/bauplan-606.md`, `bericht-3.md`, `paket-3/SlopeQuadratic.lean`. Neues Ziel 606m ≤ 125·R_K bei 2 ≠ 0 statt 150/31; L6 und L7 entfallen. Formalisiert: Q12 (`quadratic_target_bound`), Q17 und Q18 (`quadratic_kernel_bound`), Q19 (`moving_joint_budget`), Q20 (`Y_error_bound`), L5, dim E_e ≤ 2r_e, Wahl einer konstanten Richtung (`GoodDirection`, `exists_good_direction` über unendlichem k). Laut Codex Dateilauf und Modulbau mit Exitcode 0, Axiome nur `propext`, `Classical.choice`, `Quot.sound`. Satzköpfe für Q21 und den Endsatz elaborieren; Zusammensetzung und Rangbrücke folgen in Paket 4.
- Vom Chat nachgesehen: nur die drei Dateien; kein `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable` ohne Annahmen; `GoodDirection` ist eine ausdrückliche Hypothese mit Existenzsatz. Hinweis für Paket 4: Q20 ist mit ν auf H formuliert, Q19 mit ν auf H_λ; die Kombination braucht ν_H ≤ ν_λ. Lauf nicht nachgeprüft.
- Parallel: Gegenlesen von 606/125 durch Antigravity (Gemini), freier Forschungsauftrag an Astra über Codex.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, einundzwanzigster Teil: Gegenlesen zur quadratischen Rangkopplung (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 392 (Urheber im PR nicht genannt, der Dateiname nennt Astra): `erkundung/steigung-150-31/quadratisch/gegenlesen-astra.md`. Gegenlesen des Prosabeweises für 606m ≤ 125r (bei 2 ≠ 0) als Gegner, fünf Punkte (Q17, Q18, Q20, gemeinsamer Rahmen und gemeinsame Richtung, Arithmetik bis Q21 und zur Länge): jeweils kein Fehler gefunden. Kein Lean-Lauf.
- Vom Chat nachgesehen: nur die eine neue Datei im PR. Von Hand nachgerechnet: Q2 und der Schluss von j = 0 auf M = 0 in Q17, die Spaltenzerlegung in Q18, die drei Koszul-Identitäten, das Minorenargument und der Kern von δ in Q20, die Arithmetik bis Q21 und zur Länge; die Schlussidentität zusätzlich mit Zufallszahlen aus DIM1 und DIM3. Kein Fehler gefunden. Nicht nachgeprüft: die Definitionen und Vorlaufsätze der zitierten Dateien (K′, T7, Brent-Gruppen, DIM1 bis DIM3, L2 bis L5) und die Aussage, dass die richtungsunabhängigen Räume schon über K₁(z) definiert sind.
- Anmerkungen: Die Datei führt den Schluss von j = 0 auf M = 0 aus (Zeilen in J³₀, Θ-Injektivität zeilenweise); die Quelle verweist dort nur auf Q3. Sie wählt die Richtung transzendent, λ = (1, T); Lean-Paket 3 wählt einen konstanten Parameter aus dem unendlichen Grundkörper (`exists_good_direction`). Beide Wege zielen auf dieselbe Rangdominanz auf H mit Ausgabe auf Y. Laut Datei wird L3a für Q21 nicht gebraucht; das passt zum geplanten Kopf von `quadratic_master`, der nur ε ≤ g + 2d voraussetzt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, zweiundzwanzigster Teil: invariante Unterräume, Fallliste für ⟨3,2,9⟩, Literatur (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/pruefung-invariant-m9.md`, vom Chat geschrieben. Nachrechnung des Satzes v = 0 ⇒ n = 0 aus `chatgpt-3-ausrichtung.md` §1 (allgemeiner: J enthält keinen von 0 verschiedenen a-invarianten Unterraum), kein Fehler gefunden; nicht nachgeprüft sind die übernommenen Bausteine und die Proportionalität der Formen auf einer Faser. Fallliste für m = 9, r = 44 bei 2 ≠ 0 aus DIM1, DIM3, Kernungleichung und diesem Satz: neun Defekt-Tupel, alle mit v ≥ 1. Kurzer Literaturcheck: keine Steigung über 24/5 für ⟨3,2,m⟩ gefunden; das Argument mit invariantem Unterraum bei Tsyganov u. a. (arXiv:2609.22054) liegt dem Mechanismus nahe.
- Anlass: Codex im Nutzungslimit; Arbeit für ChatGPT-Chat, Gemini-App und Antigravity vorbereitet (quantitative Fassung n ≤ C·v, Gegnerkonstruktion, Messlauf mit Defektprofilen und Kette V_k).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, dreiundzwanzigster Teil: Messlauf Defektprofile, Kettenwachstum, Gegnerkonstruktion (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 394 (Antigravity, Prompt vom Chat): `erkundung/defektprofile/` mit Skript, Messwerten und Bericht. 85 Rahmen über 𝔽ₚ, 75 über 𝔽_{2^16}: DIM1 und DIM3 exakt, Schlupf der Kernungleichung und von Q21 nie negativ, jede Kette V_k endet bei 0. Vom Chat nachgesehen: nur die drei neuen Dateien; Skript nur mit Standardbibliothek, sha256 wie im Bericht; selbst laufen lassen, Exitcode 0, `messwerte.txt` zeichengleich, im Bericht weicht nur die Laufzeit ab. Einordnung: In allen Rahmen ist n ≤ 3 und fast immer s = 0; der Test der Kette ist schwach.
- `erkundung/steigung-150-31/quadratisch/chatgpt-4-kette.md` (ChatGPT-Chat): Wachstum der Kette (K31 bis K34, darunter dim(V₀/V₁) ≤ Δ_H), Satz über Polynomwachstum K35 (aus hP_{D−1} ⊆ J folgt dim hP_D = (D+2 über 2), ohne 2 ≠ 0), daraus m ≤ 9 ⇒ V₁ = 0, und Ausschluss von acht der neun Fälle für m = 9, r = 44; offen bleibt (v, g, d, h*, n, s) = (3, 1, 0, 0, 4, 1). Außerdem: Auch n ≤ C·v liefert mit DIM1, DIM3 und Q21 höchstens 39/8, weil das reine v-Profil (s = 0, n = v = x = 3m/8) zulässig bleibt. Vom Chat nachgerechnet: K32, K33 und K35, kein Fehler gefunden; damit fallen die Fälle 1 bis 4 schon durch K33 und K37. Nicht nachgeprüft: K39 (trägt die Fälle 5 bis 7), die Voraussetzung |Y| = 2k für E2 im Fall 8, §8 zum Restfall.
- `erkundung/steigung-150-31/quadratisch/gemini-7-gegner.md` (Gemini-App, Gegnerauftrag): Familie mit v = 1, n = 3L, g = d = e = h* = 0, die π-Brent-Gleichungen, Scherrahmen und Kernungleichung verletzt. Einordnung des Chats: Die Familie hat a₂ = 0 auf Rang-zwei-Stellen und verletzt damit auch K35; sie bedroht n ≤ C·v nicht.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, vierundzwanzigster Teil: Restfall für ⟨3,2,9⟩ (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-5-m9.md` (ChatGPT-Chat): Prosabeweis-Kandidat, dass es bei 2 ≠ 0 kein Verfahren der Länge 44 für ⟨3,2,9⟩ gibt. Neue Bausteine: Wachstumslemma und K42 (Fälle 1–7), Faseridentität mit E2 (Fall 8), Starrheitslemma K43 (Fall 9). Dazu eine korrigierte Fassung von E2.
- `erkundung/steigung-150-31/quadratisch/pruefung-m9-restfall.md` (Chat): Gegenlesen. In den neuen Schritten kein Fehler gefunden. Offen sind die gemeinsame Rahmenwahl (bewegter Rahmen zugleich mit FE und FB, abzugleichen mit `exists_moving_frame` und `frame_b0`) und die übernommenen Bausteine ohne Lean. Das korrigierte E2 verbessert die Steigung nicht. Literatur: Tsyganov u. a. leiten nicht nach dem Parameter ab und haben keine Wachstums- oder Kettenschranken.
- `erkundung/steigung-150-31/quadratisch/gemini-8-gegner.md` (Gemini-App, Schritt 3): Das reine Polynommodell erzwingt g ≥ n − 1 und taugt nicht als Gegenbeispiel; offen bleibt ein Schlupfwinkel mit großem h*.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, fünfundzwanzigster Teil: zweite Lesung zum Restfall für ⟨3,2,9⟩ (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-9-pruefung-m9.md` (Gemini-App, Prüfauftrag vom Chat, fünf Schritte): Rahmenwahl, K43, Restfall, Fälle 1–8 und Fazit. Kein Fehler gefunden. Gemini rechnet zusätzlich D2* für die Koordinatenrichtungen, T8, D1, a_iZ ⊆ K″ und die quadratische Kopplung bei E_e = 0 direkt nach. Hinweise: E_e ⊆ S braucht den bewegten Rahmen (L2); im Kopf von K43 fehlen „K unendlich“ und K35; nicht geprüft wurden K35, der Ausgangsrahmen aus `R328Frame.lean` und die Kernungleichung samt Fallliste.
- Damit zwei Lesungen ohne Fund (Claude, Gemini), kein Mensch vom Fach, kein Lean.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.
## 02.12.2026 · Palomar: Einreichung von B-038, Familie 3 zurückgestellt (Chat außerhalb des Projekts)

- **Eingereicht von Justus** (07:37 UTC): B-038, Commit `f67037cec70e5164d8e637f07d1e0e9590ce7183`, Projekt `lean`, Comparator `lean/comparator328.json`, Metadaten `lean/palomar328/formalization.yaml`. Lean-Dateien und Workflows dieses Commits gleich `7cfdd4b`; Bau, Zweitlauf und Comparator dort und auf `f085524` (gleiche Lean-Dateien) grün. Palomar: mechanische Prüfung bestanden (Lauf 46834245372), Challenge darstellbar; die KI-Prüfung brach mehrfach ab („could not be completed"). Grund laut Palomar-Statusseite und Zulip-Kanal: Palomar fehlen derzeit API-Guthaben, nach starkem Anstieg der Einreichungen. Kein Fehler im Repo. Noch keine Eintragsnummer.
- **Zurückgestellt (Entscheidung von Justus):** B-037 (Familie 3) wird nicht einzeln eingereicht. Plan: zusammen mit der Steigung in einem gebündelten Eintrag, sobald diese im Projekt geprüft ist, um Palomar Prüfkosten zu sparen. `lean/palomarFamily3/formalization.yaml` bleibt bis dahin Entwurf.
- Rückfallwege, falls Palomar länger ausfällt: Zenodo-DOI für einen Stand des Repos, Lean-Zulip, Kontakt zu Fachleuten, arXiv. Kontakt nach außen nur durch Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage. Außerhalb der Stufen weiter 4,66 US-$.

## 02.12.2026 · Erkundung außerhalb der Stufen, sechsundzwanzigster Teil: K35 geprüft, Fall m = 10, Messlauf zum Polynomwachstum (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-10-pruefung-k35.md` (Gemini-App, Prüfauftrag vom Chat): K35, K36, K37 Schritt für Schritt, kein Fehler gefunden, auch für p | q und in Charakteristik 2. Hinweise für Lean: Nenner A₀ + zB₀ ≠ 0 im unskalierten Rahmen, Randfall q = 1, n = dim H.
- PR 397 (Antigravity, Prompt vom Chat): `erkundung/k35-test/`. Über 66 000 Vektoren aus J und über 14 000 aus H in 85 Rahmen über 𝔽ₚ, keine Abweichung von K35 (D = 1 und D = 2); Aufzählung der Defekt-Tupel für m = 9 bis 20. Vom Chat nachgesehen: nur neue Dateien, Standardbibliothek, sha256 wie angegeben, beide Skripte selbst laufen lassen (Exitcode 0), im Bericht weichen nur die Laufzeiten ab. Die Aufzählung stimmt mit der eigenen überein.
- `erkundung/steigung-150-31/quadratisch/chatgpt-6-m10.md` (ChatGPT-Chat): m = 10, r = 49; neuer Satz K45 (d = 0 ⇒ b_e, q_Y ≤ 2g − p bei 2 ≠ 0), zwei von fünf Fällen ausgeschlossen, drei offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-k45-m10.md` (Chat): K45 sowie die Fälle 3 und 4 nachgerechnet, kein Fehler gefunden; L1, L2, L4, L5 übernommen. Nebenbefund: Nach denselben Filtern bleibt für m = 14 erst ab r = 69 und für m = 20 erst ab r = 98 ein Tupel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, siebenundzwanzigster Teil: K52, Schranken für ⟨3,2,14⟩ und ⟨3,2,20⟩ (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-7-k52.md` (ChatGPT-Chat): K52 (bei d = 0 verschwinden alle Brent-Fehler im bewegten Rahmen, daher 6n ≤ k − g und s = 0; bei 2 ≠ 0). Damit fällt Fall 5 für m = 10; die Fälle 1 und 2 bleiben offen. Prosabeweis-Kandidaten bei 2 ≠ 0: R(⟨3,2,14⟩) ≥ 69 und R(⟨3,2,20⟩) ≥ 98; kürzerer Weg für R(⟨3,2,9⟩) ≥ 45 über K52. Dazu eine Abhängigkeitsliste für Lean.
- `erkundung/steigung-150-31/quadratisch/pruefung-k52.md` (Chat): K52 und die Folgerungen nachgerechnet, kein Fehler gefunden; die Schranken für m = 14 und m = 20 brauchen nur Kernungleichung, K35a und das Wachstumslemma I.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 02.12.2026 · Erkundung außerhalb der Stufen, achtundzwanzigster Teil: Faserprojektion bei positivem Defekt (Astra über Codex, Prüfung durch den Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 400 (Astra, Nachtrag vom Chat): `erkundung/astra-lage-3/` mit Antwort, Zwischenstand und drei Skripten. Kern: Zerlegung d = d_Ω + d_Y; K52 gilt schon bei d_Ω = 0 (über B(E) = P(b₀Z)), auch wenn die Faserinklusion scheitert; ein geteiltes HK-Verfahren realisiert d = 2, d_Ω = 0, τ = 1. Allgemein 6n ≤ dim S + 12(d_Ω + t_λ) + h* − 2ν mit t_λ ≤ d_Ω + g, also 24d in C-E2b durch 24d_Ω ersetzbar. Die allgemeine Steigung bleibt 606/125; bedingte Steigungen 161/33 und 39/8 hängen an der offenen Rangschranke (9).
- Vom Chat nachgesehen: nur neue Dateien unter `erkundung/astra-lage-3/`; Skripte nur Standardbibliothek; alle drei selbst laufen lassen (Exitcode 0), Ausgaben zeichengleich. Nachgerechnet: B(E) = P(b₀Z) und der Schluss d_Ω = 0 ⇒ E = 0 (M_Ω = U ⊕ Z ist a-invariant, b₀ ist auf Ω ein Polynom in ℓ). Nicht nachgerechnet: die Zerlegung (3), (4b), (4c), die Ungleichung (1) im Einzelnen und die Zertifikate.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, neunundzwanzigster Teil: Rangschranke (9) und Grenze der skalaren Methode (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` (ChatGPT-Chat, Prompt vom Chat): Kurzprüfung von Astras (3), (4c) und (1), kein Fehler gefunden. Die Rangschranke (9) bleibt offen. Neu als Prosa: FP1–FP7 (Ableitung und fester Minorenraum, konstantes Büschel, Stabilisatorblöcke, Ausnahmeblock bei d_Ω = 1, projizierter zweiter Fehler). Dazu ganzzahlige Gegenprofile: für m = 10, r = 49 und als Folge mit r/m → 606/125, verträglich mit allen bisherigen skalaren Ungleichungen samt Kettenschranken, aber ohne Brent-Zerlegung. Bedingte Steigungen für t_λ − d_Y ≤ c·d + βg und für t_W ≤ α·t_λ.
- Vom Chat nachgesehen: Die Python-Anlage (nur `fractions`, `math`) selbst laufen lassen, alle Prüfungen bestanden, Steigungstabelle reproduziert. FP1–FP7 nicht im Einzelnen nachgerechnet.
- Einordnung des Chats: Mit skalaren Ungleichungen allein ist über 606/125 nicht mehr hinauszukommen; eine bessere Steigung braucht Struktur der Fehlerräume oder Fasern.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, dreißigster Teil: Lean-Pakete 4 (schlank) und 5 (Sol über Codex, Prüfung durch den Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 402 (Codex, Stufe high, Prompt vom Chat): `erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean` (T-49, T-50, Kernungleichung `quadratic_kernel_inequality`), `paket-5/SlopeGrowth.lean` (`alpha_derivative`, K35a `degree_one_independent`, Wachstumslemma I `degree_one_growth`, K39a `positive_s_defect`), `paket-5/SmallRanks.lean` (Endsätze `rank_3_2_14`: 69 ≤ tensorRank K 3 2 14 und `rank_3_2_20`: 98 ≤ tensorRank K 3 2 20, jeweils bei (2 : K) ≠ 0) und `bericht-4.md`. Laut Bericht Lean 4.36.0, Mathlib v4.36.0, drei Dateiläufe mit Exitcode 0, Axiome nur propext, Classical.choice, Quot.sound; T-51 ausgelassen.
- Vom Chat nachgesehen: genau vier neue Dateien; keine `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable`-Zeilen ohne versteckte Annahmen; Köpfe von T-49, T-50, Kernungleichung und Endsätzen wie im Auftrag; SHA-256 der drei neuen und der Paket-1–3-Dateien stimmen mit dem Bericht überein. Kein eigener Lean-Lauf. Der Endsatz nutzt `YangBounds.tensorRank`; ein öffentlicher Satz im Format von `MatMulRank` mit Aussagen-Abgleich fehlt noch.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, einunddreißigster Teil: ⟨3,2,14⟩ in Charakteristik 2, Bauplan für ⟨3,2,9⟩, m = 10 Fall 2 (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-11-char2-m14.md` (Gemini-App, Auftrag vom Chat): ohne 2 ≠ 0 folgt bei d = 0 die Schranke s ≤ 2·dim U ≤ 2g; damit fallen für m = 14, r = 68 alle Tupel. Prosabeweis-Kandidat R(⟨3,2,14⟩) ≥ 69 über jedem Körper.
- `erkundung/steigung-150-31/lean/bauplan-k52-m9.md` (ChatGPT-Chat): Bauplan T-60 bis T-77 für 45 ≤ tensorRank K 3 2 9 bei (2 : K) ≠ 0 über K52; nutzt die vorhandene Faserinklusion L-15.
- `erkundung/steigung-150-31/quadratisch/chatgpt-9-m10-fall2.md` (ChatGPT-Chat): m = 10, Fall 2, Unterfall t_λ = 0 bis auf einen Haushalt eingegrenzt.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-m14.md` (Chat): Geminis Lemmata L1–L3 und die Schranke s ≤ 2·dim U nachgerechnet, kein Fehler gefunden; dim U ≤ g kürzer über S ∩ L₀ = 0. Vorschlag für K35 vom Grad 2 in Charakteristik 2 über das Quadrat eines Minors. Bauplan stichprobenartig abgeglichen; Fall 2 nicht nachgerechnet.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, zweiunddreißigster Teil: m = 10 Fall 2 weiter eingegrenzt, ⟨3,2,9⟩ in Charakteristik 2 begonnen (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md` (ChatGPT-Chat): m = 10, Fall 2, t_λ = 0. Proportionale erste Fehlerfunktionale ausgeschlossen; im unabhängigen Fall bleibt eine enge Konstellation (E = v₀P₁ ⊆ U, dim U ≥ 3, t_all = 2, d_C = 0, zwei Minorenrichtungen). Präzisierung von Geminis L3 für positiven Defekt. Vom Chat nicht nachgerechnet.
- `erkundung/steigung-150-31/quadratisch/gemini-12-char2-m9-schritt1.md` (Gemini-App, Auftrag vom Chat): Für ⟨3,2,9⟩ in Charakteristik 2 bleiben zwei Fälle; in Fall B gilt dim U = 1, und das im Auftrag gesetzte Ziel dim K₂(H) ≤ 7 war falsch (Fehler des Chats). Schritt 2 brach wegen Umfang ab.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, dreiunddreißigster Teil: Lean-Pakete 6 und 7 (Sol über Codex, Prüfung durch den Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 404 (Codex, Stufe high, Prompt vom Chat nach `bauplan-k52-m9.md`): `erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean` (K35b `degree_two_independent` ohne 2 ≠ 0 über den Frobenius-Minor, Schnittlemma, Wachstumslemma II, K39b `large_s_defect`), `paket-6/SlopeFiberK52.lean` (FE unter Scherung `moving_fiberProp`, Faserinklusion, K52 `zero_d_quadratic_bound`, `usp_le_g`, `c_comb_injective`, `zero_d_s_bound` ohne 2 ≠ 0), `paket-7/SmallRanksNine.lean` (`rank_3_2_9`: 45 ≤ tensorRank K 3 2 9 bei (2 : K) ≠ 0), `paket-7/SmallRanksAnyChar.lean` (`rank_3_2_14_any`: 69 ≤ tensorRank K 3 2 14 über jedem Körper), `bericht-6.md`. Laut Bericht vier Dateiläufe mit Exitcode 0, Axiome nur propext, Classical.choice, Quot.sound.
- Vom Chat nachgesehen: genau fünf neue Dateien; keine `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable`-Zeilen nur Körper, Längen und Verfahren; Köpfe der Endsätze und der zentralen Sätze wie im Auftrag, `degree_two_independent` ohne Annahme an die Charakteristik; SHA-256 der vier Lean-Dateien stimmen mit dem Bericht. Kein eigener Lean-Lauf. Öffentlicher Satz im Format `MatMulRank` mit Aussagen-Abgleich fehlt noch.
- Damit liegen als Lean-Dateiläufe vor: 45 ≤ R(⟨3,2,9⟩) bei 2 ≠ 0 (mit Hopcroft–Kerr also R = 45), 69 ≤ R(⟨3,2,14⟩) über jedem Körper, 98 ≤ R(⟨3,2,20⟩) bei 2 ≠ 0.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, vierunddreißigster Teil: Starrheitslemma bei d_Ω = 1, Neuheitscheck (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-11-m10-starrheit.md` (ChatGPT-Chat): Starrheitslemma (d_Ω = 1, T₁ und T₂ unabhängig ⇒ N = U ⊕ Z ist a-invariant und b₀N ⊆ N); damit fällt der Unterfall t_λ = 0 von m = 10, Fall 2. Vom Chat nachgerechnet (Kommutativität modulo M, Unabhängigkeit über K35a und Kern L₀ von B, Klasse von b₀v₀ in M/N ungleich null), kein Fehler gefunden. Offen für m = 10: Fall 2 mit t_λ = 1 und Fall 1.
- Neuheitscheck (Websuche, arXiv, alphaXiv; nicht erschöpfend): Für ⟨3,2,9⟩, ⟨3,2,14⟩ und ⟨3,2,20⟩ keine Schranken über Yang (⌈(24m+2)/5⌉) und Tsyganov u. a. gefunden; arXiv:2603.07280 betrifft ⟨2,3,4⟩ über 𝔽₂ und ändert nichts.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, fünfunddreißigster Teil: öffentliche Sätze und Obergrenze (Sol über Codex), ⟨3,2,9⟩ in Charakteristik 2, Fall A (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 407 (Codex, Stufe high, Prompt vom Chat): `erkundung/steigung-150-31/lean/paket-8/` mit `Upper3x2x9.lean` (Verfahren der Länge 45 über jedem Körper aus zwei Hopcroft–Kerr-Spaltenblöcken), Challenge- und Solution-Dateien für `rank_three_two_nine_eq_45` (bei (2 : K) ≠ 0), `rank_three_two_fourteen_ge_69` (jeder Körper), `rank_three_two_twenty_ge_98` (bei (2 : K) ≠ 0) und `rank_three_two_quadratic_slope_lower_bound` (606 * m ≤ 125 * tensorRank K 3 2 m bei (2 : K) ≠ 0) samt `SlopeQuadraticRank.lean`, Bericht `bericht-8.md`. Laut Bericht zehn Dateiläufe mit Exitcode 0, Satzkopfvergleiche und Bytevergleiche der Definitionsblöcke gleich.
- Vom Chat nachgesehen: elf neue Dateien nur unter `paket-8/`; je ein `sorry` nur auf den vier Challenge-Satzplätzen, sonst keine `sorry`, `admit`, `native_decide`, `axiom`, `opaque`; `variable` nur Körper; Köpfe der Challenge-Sätze wie im Auftrag; SHA-256 aller zehn Lean-Dateien stimmen mit dem Bericht; Definitionsblock aller vier Challenge-Dateien bytegleich mit `lean/MatMulRank/Challenge.lean` (eigener Vergleich). Kein eigener Lean-Lauf.
- `erkundung/steigung-150-31/quadratisch/gemini-13-char2-m9-fallA.md` (Gemini-App, Auftrag vom Chat): In Charakteristik 2 reduziert sich Fall A (3,0,0,0,1,3,0) auf eine einzige reine Quadratrelation h₀ + a₁²h₁₁ + a₂²h₂₂ = 0 mit H = ⟨h₀, h₁₁, h₂₂⟩; mit den bisherigen lokalen Werkzeugen nicht ausschließbar. Vom Chat nicht nachgerechnet.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, sechsunddreißigster Teil: README-Abschnitt zu den Erkundungsergebnissen (Chat außerhalb des Projekts, auf Anweisung von Justus)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `README.md`: neuer, getrennter Abschnitt „Exploratory results (outside the stages, unchecked)“ mit ⟨3,2,9⟩, ⟨3,2,14⟩, ⟨3,2,20⟩ und der Steigung 606/125, Verweisen auf die Lean-Dateien unter `erkundung/steigung-150-31/lean/` und dem Literaturcheck vom 03.12.2026. Tabelle „Targets“ und übrige Abschnitte unverändert.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`.

## 03.12.2026 · Erkundung außerhalb der Stufen, siebenunddreißigster Teil: Familienschranke eins über Yang (Sol über Codex), Defekt d = 1 und die Lücken m = 10, 11, 15, 16 (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 410 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/lean/paket-9/` mit `YangPlusOne.lean` (`YangBounds.lower_bound_yang_plus_one`: 24 * m + 7 ≤ 5 * tensorRank K 3 2 m für 17 ≤ m bei (2 : K) ≠ 0), Challenge- und Solution-Datei für `MatMulRank.rank_three_two_yang_plus_one`, Bericht `bericht-9.md`. Weg: reiner Arithmetiksatz über die Defekte (DIM1, DIM3, Kernungleichung ohne ν, K39a, K39b, K52 als 6n ≤ r − 3m − g); d = 0 über K52, d = 1 über die Teilbarkeit von m − x durch fünf. Laut Bericht drei abschließende Dateiläufe mit Exitcode 0, Satzköpfe und Definitionsblock bytegleich.
- Vom Chat nachgesehen: vier neue Dateien nur unter `paket-9/`; ein `sorry` nur auf dem Challenge-Satzplatz, sonst keine `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, `variable`, `set_option`; Satzköpfe wie im Auftrag; SHA-256 der drei Lean-Dateien stimmen mit dem Bericht. Kein eigener Lean-Lauf.
- `erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md` (ChatGPT-Chat, Auftrag vom Chat; eigener PR): Für d = 1 ein Haushalt max(6n − (k − g), 5s + 3Δ_H) ≤ min(12(g+2) + h* − 2ν, 13g + 25 − 5ν), daraus s ≤ 3 bei g = 0 (D1c), dazu dim(hP₂ ∩ h′P₂) ≤ 3 für unabhängige h, h′ ∈ V₁, also n ≤ 8 ⇒ dim V₁ ≤ 1 (D1e, braucht K35 für Grad 4, nur Prosa). Damit fallen m = 15 ganz und zwei der drei Tupel von m = 16. Offen: m = 10 (zwei Tupel), m = 11 (vier Tupel), m = 16 (4,0,1,0,0,7,3). Vom Chat nachgerechnet: D1c, D1e (Schnittschranke über ggT-Kürzung) und die Tabelle; kein Fehler gefunden. Die Ausschlüsse hängen nicht an der Starrheitsverschärfung D1a, die der Chat nur überflogen hat.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, achtunddreißigster Teil: Ausschnitte der Gemini-App zur Y↔Ω-Kopplung in Charakteristik 2 (Chat außerhalb des Projekts)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-14-char2-m9-kopplung-fragmente.md` (Gemini-App, Auftrag vom Chat): vier Python-Ausschnitte aus Geminis Denkschritten zu ⟨3,2,9⟩, Fall A, von Justus gesichert und unverändert eingefügt. Die Antwort wurde abgebrochen, die Prosa dazu liegt nicht vor.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-m9-kopplung.md` (Lesung des Chats): Die Ausschnitte enthalten weder einen Ausschluss von Fall A noch eine vollständige Gleichungsliste. Vom Chat wiederholt (`python3 -I -B`, Exitcode 0): Rang Sym³ = 10, Rang J|Ω = 8, Rang K′|Ω = 10 im Beispiel über GF(64); die zehn Geraden einer Desargues-Konfiguration liegen in neun Läufen auf einer dualen Kubik. Von Hand nachgerechnet: die Formel L = M∘T mit D_c und die Zwei-Punkte-Rechnung (mindestens drei Punkte von Y auf jeder Geraden L_ω), diese nur unter zwei Voraussetzungen, die in den Ausschnitten nicht hergeleitet sind (T blockdiagonal; m_ω auf den Fasern über L_ω getragen). Fall A bleibt wie in gemini-13 offen.
- PR 410 und 411 sind gemergt. Der README-Nachtrag dazu ist auf Wunsch von Justus zurückgestellt, bis dort weiteres zu ändern ist.
- Vom Chat formuliert, noch ohne Antwort: Auftrag an den ChatGPT-Chat zum Tupel (4,0,1,0,0,7,3) bei m = 16 und zu Fall 1 bei m = 10.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, neununddreißigster Teil: m = 16 und m = 10, Fall 1 (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-13-m16-m10-restfaelle.md` (ChatGPT-Chat, Auftrag vom Chat): Für das Tupel (4,0,1,0,0,7,3) bei m = 16 eine eigenständige Herleitung des Fehlerhaushalts. Dazu der gesättigte Haushalt mit E = E_λ = W_λ, dim E = 2 und ein Kopplungssatz (A-K): Faktorisiert u_μ nicht durch u_λ, so gilt v₀P₁ ⊆ E. Damit wird der Zweig dim V₁ = 1 ausgeschlossen. Übrig bleibt der Zweig V₁ = 0 mit dem Gleichheitshaushalt b_e = 4, r_e = 0, dim H_e = 3, K₂(H_e) = 0, H_eP₂ = HP₂. Bei m = 10, Fall 1 (3,0,0,0,2,3,0) bleibt genau eine kubische Relation κ₀ auf H; laut Text verschwindet sie auf jeder Rang-zwei-Stelle auf der Ebene ⟨a, b⟩. Die Übertragung auf m = 11 gelingt nicht unmittelbar.
- `erkundung/steigung-150-31/quadratisch/pruefung-m16-m10-restfaelle.md` (Lesung des Chats, von Hand): kein Fehler gefunden. Nachgerechnet sind A0, A1, (A-K), A3, A4 mit A4.1 und A4.2 (einschließlich des Abschlusses in einer Richtung über h* = 0 und e = 0) sowie B1, B2 und die Fundstellenkorrektur zu K36. Hinweis: Die Gleichheit in A0 wird für den Ausschluss nicht gebraucht. Nicht nachgerechnet: B3. Dazu ein Vorschlag des Chats für den Zweig V₁ = 0 bei m = 16.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, vierzigster Teil: Abschluss bei m = 16 und Kopplung bei m = 10 (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md` (ChatGPT-Chat, Auftrag vom Chat): Im Zweig V₁ = 0 von (4,0,1,0,0,7,3) bei m = 16 faktorisiert u_μ nicht durch u_λ. Grund ist eine Zählung mit dem Q17-Zeugen auf dem gemeinsamen Fehlerkern: 12 ≤ dim K₂(C) ≤ 10. Dazu ein Abschluss in generischer Richtung: dim V₀P₁ = 7 und D_ℓ(H) = V₀. Mit (A-K) und K35a ist der Zweig ausgeschlossen. Laut Text ist m = 16 bei 2 ≠ 0 damit abgeschlossen, unter der vorgegebenen Restliste. Für m = 10, Fall 2 mit t_λ = 1 ist die Faktorisierung von u_μ durch u_λ notwendig; dieser Fall bleibt offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-m16-abschluss.md` (Lesung des Chats, von Hand): kein Fehler gefunden in §1 bis §3. Nachgerechnet sind die Zeilenfehlerformel aus u_j und D2*, der Multiplikator f = c_μ/c_λ, die gemeinsame Diagonalisierung, die Zählung 12 ≤ 10, die Determinanten- und Kreuzproduktrechnung in §2.1, das Büschellemma (mit den Kronecker-Blöcken verträglich), §2.3 und §3. Übernommen und nicht neu hergeleitet: R1, L4 und D2*. §4 nur gelesen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, einundvierzigster Teil: Restliste neu aufgezählt (Sol über Codex), Gegenlesen zu m = 16 (Antigravity), m = 10 und m = 11 (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 415 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/restliste/` mit `aufzaehlung.py`, `aufzaehlung.txt` und `bericht.md`. Das Skript nimmt die Voraussetzungen des Arithmetiksatzes aus Paket 9 ohne 17 ≤ m und zählt für m = 7 bis 16 bei r = ⌈(24m+2)/5⌉ alle Profile auf. Ergebnis: zehn Tupel, zwei bei m = 10, vier bei m = 11, eines bei m = 15, drei bei m = 16; für m = 7, 8, 9, 12, 13, 14 keines. Die beiden d = 0-Tupel bei m = 10 und m = 11 fehlen in der Tabelle von chatgpt-12 §4 und stehen dort in §5. Vom Chat nachgesehen: drei neue Dateien nur unter `restliste/`; Skript mit `python3 -I -B` wiederholt, Ausgabe bytegleich; SHA-256 von Skript und Ausgabe stimmen mit dem Bericht.
- PR 416 (Antigravity, Gemini 4 Neon, Reasoning high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-gegenlesen-m16.md`. Kritisches Gegenlesen von D1b, D1c, D1e, chatgpt-13 Teil A und chatgpt-14 §1 bis §3; alle Schritte mit „hält“ unter den gelisteten Eingangssätzen. Gefunden wurden nur redaktionelle Fundstellenfehler. Dazu Python-Gegenproben. Vom Chat nachgesehen: eine neue Datei; kein „bewiesen“; eingebettetes Skript mit `python3 -I -B` wiederholt, Exitcode 0, Ausgabe gleich der eingefügten.
- `erkundung/steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md` (ChatGPT-Chat, Auftrag vom Chat): Ein Rang-eins-Lemma (A15.2) schließt bei m = 10, Fall 2 den Zweig ε = 1 aus; für ε = 2 bleiben sechs notwendige Zweige. Bei m = 11 ist im Tupel (3,0,1,0,1,4,1) t_all = 0 ausgeschlossen, beim Tupel (3,1,1,0,0,5,2) gibt es einen vollständigen generischen Richtungsabschluss. Kein m = 11-Tupel ist ganz ausgeschlossen.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-m11-fehlerkerne.md` (Lesung des Chats, von Hand): kein Fehler in A15.2 gefunden, einschließlich der ψ-Identität und der Q17-Zeugen in A1.2 und A1.3. A2, A3 und Teil B sind weitgehend nur gelesen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, zweiundvierzigster Teil: Schranken bei m = 12 und m = 13 (Sol über Codex), Charakteristik 2 bei ⟨3,2,9⟩, Fall A (Gemini-App)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 418 (Codex, Sol, Prompt vom Chat): `erkundung/steigung-150-31/lean/paket-10/` mit `YangPlusOneSmall.lean` (`YangBounds.lower_bound_yang_plus_one_small`: 24 * m + 7 ≤ 5 * tensorRank K 3 2 m für m = 12 ∨ m = 13 bei (2 : K) ≠ 0), Challenge- und Solution-Dateien für `MatMulRank.rank_three_two_twelve_ge_59` und `MatMulRank.rank_three_two_thirteen_ge_64`, Bericht `bericht-10.md`. Weg: der Beweis aus Paket 9. Laut Bericht dient 17 ≤ m dort außerhalb des Arithmetikteils nur zur Herleitung von 3 ≤ m für Yangs Satz. Grundlage ist die leere Aufzählung aus PR 415. Laut Bericht fünf Lean-Läufe mit Exitcode 0. Diese PR ändert LOG.md nicht; der Eintrag steht hier.
- Vom Chat nachgesehen: sechs neue Dateien nur unter `paket-10/`. Je ein `sorry` nur auf den beiden Challenge-Satzplätzen; sonst keine `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, `variable`, `set_option`. Satzköpfe wie im Auftrag. SHA-256 aller fünf Lean-Dateien stimmen mit dem Bericht. Definitionsblock beider Challenge-Dateien bytegleich mit `lean/MatMulRank/Challenge.lean`. Die Solution-Sätze hängen laut Bericht nur von propext, Classical.choice und Quot.sound ab. Kein eigener Lean-Lauf.
- `erkundung/steigung-150-31/quadratisch/gemini-15-char2-m9-v1-v2.md` (Gemini-App, Auftrag vom Chat): (V2) folgt aus D = 0 und b₀π(h) ∈ K′. (V1) folgt nur unter einer Dimensionsbedingung. (D) folgt aus (V1) und (V2). Dazu eine endliche Suchfrage (S1)–(S10) für den Zweig mit (V1). Fall A bleibt offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-m9-v1-v2.md` (Lesung des Chats, von Hand): kein Fehler gefunden in Schritt 1, im Beweis von (V2) und in der Herleitung von (D). Die Zahlenbeispiele über GF(64) und GF(16) sind nicht wiederholt, weil kein Skript vorliegt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, dreiundvierzigster Teil: README-Nachtrag zu den Erkundungsergebnissen (Chat außerhalb des Projekts, auf Anweisung von Justus)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `README.md`, Abschnitt „Exploratory results (outside the stages, unchecked)“:
  - Neue Zeile für 24m + 7 ≤ 5R bei m ≥ 17 und Charakteristik ≠ 2 (Paket 9), mit dem Hinweis, dass die Familienschranken für m ≡ 2, 3 (mod 5) dasselbe schon geben.
  - Der Pfad in der Zeile zu ⟨3,2,9⟩ ist jetzt relativ wie die übrigen.
  - „Work in progress“ nennt jetzt m = 10, 11, 15, 16 (Charakteristik ≠ 2; für 15 und 16 bisher nur Prosa) und Charakteristik 2 für ⟨3,2,9⟩.
  - Tabelle „Targets“ und übrige Abschnitte unverändert.
- Berichtigung zum zweiundvierzigsten Teil: Paket 10 (PR 418) liefert keine neue Schranke. R ≥ 59 bei m = 12 und R ≥ 64 bei m = 13 sind die Fälle k = 2 der geprüften Familienschranken 24k + 11 (`MatMulRank.lower_bound_family`) und 24k + 16 (`MatMulRank.lower_bound_family3`). Der Chat hatte das bei der Empfehlung des Auftrags übersehen. Deshalb keine README-Zeile für Paket 10.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` und `ergebnisse/`.

## 03.12.2026 · Erkundung außerhalb der Stufen, vierundvierzigster Teil: m = 10, Fall 1 (ChatGPT-Chat); Arbeitsweise im README (Chat außerhalb des Projekts, auf Anregung von Justus)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-16-m10-kubische-relation-y-transfer.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Die Identität B3 aus chatgpt-13 wird vollständig hergeleitet.
  - Charakteristikfreier Transfer jeder Polynomrelation von J auf Y auf die π-Bilder, aus D = 0 und |Y| = 2k.
  - Zwei blockdiagonale Operatoren S₀ und T.
  - Neue Schranke 8 ≤ dim(J|_Ω + π(J)|_Ω) ≤ 9, dazu der exakte Kern der Ω-Paarabbildung und Bedingungen an die einzige kubische Relation in den Fällen 1a und 1b.
  - Bei m = 11, d = 0 gilt ebenfalls p = 0 und |Y| = 2k.
  - Kein Ausschluss.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-y-transfer.md` (Lesung des Chats, von Hand): kein Fehler gefunden in §1, §2, §3 und im Schluss auf p = 0 in §6. Nicht nachgerechnet: (16.5), §4, §4.1.
- `README.md`, Abschnitt „How this project works“: Ein Absatz ergänzt. Er sagt, dass die Liste die Stufen beschreibt, und wie die Erkundung seit dem 01.12.2026 arbeitet: koordinierender Claude-Chat, Prosa von ChatGPT-Chat und Gemini-App, Pull Requests von Codex und Antigravity, gegenseitiges Gegenlesen, Entscheidungen bei Justus, kein Status. Übrige Abschnitte unverändert.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` und `ergebnisse/`.

## 03.12.2026 · Erkundung außerhalb der Stufen, fünfundvierzigster Teil: Restfall von (V1) bei ⟨3,2,9⟩ in Charakteristik 2 (Gemini-App)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-16-char2-m9-v1-restfall.md` (Gemini-App, Auftrag vom Chat):
  - H_{K′} = J, über die Koszul-Surjektivität (e = 0) und die einzige quadratische Relation.
  - Exakte Äquivalenzen für (V1).
  - dim(J|_Ω + π(J)|_Ω) ≥ 7, damit (V1) bis auf den Restfall r₀ = 7 mit dim J₀ = 2.
  - Weitere Struktursätze (N = M∘S₀, Faserschranke N₂ ≤ 4 bei rk M = 10) und die Gleichungsliste (R1)–(R9) des Restfalls.
  - Fall A bleibt offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-m9-v1-restfall.md` (Lesung des Chats, von Hand): kein Fehler in Schritt 1 und Schritt 3.1 gefunden. Nicht nachgerechnet: 3.2, (R1)–(R9) und die GF(64)-Läufe (kein Skript).
- Entscheidung von Justus zu den nächsten Aufträgen: Rangschranke (9) über die Bridge (Astra; Kosten werden vorher geschätzt, Anfrage erst nach „Go“), alles Übrige über Codex.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, sechsundvierzigster Teil: m = 10, Fall 1, Richtungsabschluss und Inzidenzen (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-17-m10-inzidenzen-richtungsabschluss.md` (ChatGPT-Chat, Auftrag vom Chat):
  - (16.5) neu hergeleitet.
  - Generischer Richtungsabschluss in den Fällen 1a und 1b trotz h* = 2, damit H_{K′} = J; der t = 8-Haushalt mit dim H_{K′} = 11 entfällt.
  - Konikenbedingung (17.3) aus den drei Graphzeilen; bei (V1) mindestens drei aktive Y-Punkte je Ω-Gerade, auch bei 2 ≠ 0.
  - Spektral- und Faserfilter, Rohkonstanz, Gruppenrang je Ω-Gerade, Koeffizientenrang ≥ 2 und Teilergrad ≤ 1 für κ₀, konstante Hyperebene C_J in beiden t = 8-Zweigen.
  - Drei Haushalte bleiben offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-inzidenzen.md` (Lesung des Chats, von Hand): kein Fehler gefunden in §1, §2 und §3.1. Nicht nachgerechnet: §3.2, §3.3, §4, §5, §7.
- Beide Dateien liegen auf demselben Zweig wie der fünfundvierzigste Teil (PR 422), weil dieser PR LOG.md bereits ändert und noch offen ist.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,11 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, siebenundvierzigster Teil: Gegenlesung und gemeinsames Gerüst (Astra über Codex), Rangschranke (9) (Astra über die Bridge)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 423 (Codex, GPT 6.2 Astra, Reasoning xhigh, Prompt vom Chat; Zwischenstand wegen Nutzungslimit): `erkundung/astra-lage-4/` mit `gegenlesen.md`, `geruest.md`, `schluss.md`, `bericht.md`.
  - `gegenlesen.md`: Die vom Chat nicht nachgerechneten Schritte aus chatgpt-15 bis -17 werden einzeln beurteilt. Zwei Fehler in chatgpt-15 A2.1: Bei konstanter Schnittrelation L sind Ausnahmerichtungen möglich, mit einem Polynommodell als Gegenbeispiel zur Folgerung. Daraus folgt eine Lücke in A2.2 („f₁ = f₂“) und in der Zusatzspalte von A3. Ein Fehler in einer Randbemerkung von chatgpt-15 B3. Eine Lücke in B1 beim Übergang zu „E = v₀P₁“. Die geprüften Teile von chatgpt-16 §4 und chatgpt-17 §3.2 bis §4.2 halten.
  - `geruest.md`: gemeinsame Bausteine der drei Fälle mit d = 0, p = 0, |Y| = 2k.
  - `schluss.md`: Bei ⟨3,2,9⟩ in Charakteristik 2 im Zweig (V1) folgt W_P ∩ W_even = 0, also T invertierbar und rk M = 9; der Unterfall rk M = 10 entfällt. Für rk M = 9 bleibt eine gewichtete Summe von höchstens vier Zeilen je Faser als fehlende Aussage. Dazu eine Skizze für einen Einstieg in Lean.
  - Vom Chat nachgesehen: vier neue Dateien nur unter `erkundung/astra-lage-4/`; jede beginnt mit der Statuszeile; kein „bewiesen“. Das eingebettete Skript wurde mit `python3 -I -B` wiederholt, Exitcode 0. SHA-256 von Skript, Ausgabe und den drei Fachdateien sowie der normierte Eigenhash des Berichts stimmen. Inhaltlich nicht gegengelesen.
- `erkundung/astra-rangschranke/openrouter/antwort.md` (GPT 6.2 Astra über OpenRouter, Batch, Denkstufe high, Auftrag vom Chat, Go von Justus; Eingabe 64.421, Ausgabe 22.982 Tokens):
  - Lokale Fassung von D1a: Blöcke mit δ_B = 1 und R_B = 1 liegen auf einer Geraden.
  - Richtungsabschluss mit Rest (K) und die Geradenschranke t_λ ≤ L(v + h*).
  - Daraus im Stratum „beitragende Blöcke auf L Geraden“ die Steigung 606/125 + 54/(125(16 + 50L)), also 267/55 bei L = 1.
  - (9) ist nicht hergeleitet, keine neue allgemeine Steigung. B.6 bleibt unberührt, B.7 entfällt bei fester Geradenzahl.
- `erkundung/astra-rangschranke/pruefung.md` (Lesung des Chats): kein Fehler in (K), (G1)/(G) und in der Steigungsrechnung, exakt nachgerechnet. Nicht nachgerechnet: g-Aussage, (G2), (A-K) als Unterraumaussage, (Q), Verallgemeinerung von A15.2, B.7-Rechnung.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Astra-Batch, 0,72 US-$). Außerhalb der Stufen jetzt 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.
## 03.12.2026 · Palomar: B-038 und B-037 registriert (Chat außerhalb des Projekts)

- **B-038** (⟨3,2,8⟩ = 40): registriert als PALOMAR-2026-12-03-000032, Version 1, am 3. Dezember 2026, eingereicht von Justus am 2. Dezember aus Commit `f67037cec70e5164d8e637f07d1e0e9590ce7183` (`lean/comparator328.json`, `lean/palomar328/formalization.yaml`). Mechanische Prüfung bestanden (Lauf 46834245372), KI-Prüfung nach Wiederherstellung der Palomar-Guthaben ohne Beanstandung.
- **B-037** (24k+16 ≤ R(⟨3,2,5k+3⟩), k ≥ 2): entgegen dem Eintrag vom 02.12. doch einzeln eingereicht (Entscheidung von Justus), weil die Metadaten von B-038 den Begleiteintrag als „submitted together" nennen. Registriert als PALOMAR-2026-12-03-000060, Version 1, gleicher Commit (`lean/comparatorFamily3.json`, `lean/palomarFamily3/formalization.yaml`), mechanische Prüfung Lauf 47077710368, KI-Prüfung ohne Beanstandung.
- README, `ergebnisse/rang-328.md` und `ergebnisse/schranke-familie-3.md` nennen die Einträge. Die Steigung bleibt für einen eigenen späteren Eintrag.
- Rezeption, Websuche vom 03.12.: AI Proof Watch führt ⟨4,2,4⟩ = 26 als eigene Seite; sonst nichts gefunden.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.

## 03.12.2026 · Erkundung außerhalb der Stufen, achtundvierzigster Teil: Korrektur zu chatgpt-15 und m = 10 (ChatGPT-Chat), Landkarte (Claude Code, Sonnet)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-18-m10-korrektur-fehlerzweige-graph.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Bestätigt Astras Befunde zu chatgpt-15 A2.1 (Ausnahmerichtungen bei konstantem L), A2.2, A3, B1 und B3 und fasst den Richtungsabschluss korrigiert neu.
  - m = 10, Fall 2: Aus der Faktorisierung und dem korrigierten Abschluss folgt dim HP₁ = 8 und dim HP₂ = 13. Der Zweig (ν, ω) = (0, 0) entfällt (18.9), fünf Zweige bleiben offen. Ein unterwegs angekündigter Ausschluss von (0, 2) ist im Text zurückgenommen.
  - m = 10, Fall 1: T ist im generischen Rahmen bei 2 ≠ 0 invertierbar (18.10), durch Determinantenvergleich und ohne Frobenius. Einen Ausschluss des Haushalts t = 9 gibt das nicht.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-korrektur.md` (Lesung des Chats, von Hand): kein Fehler gefunden in (18.1), (18.2), (18.9) und (18.10). Nicht nachgerechnet: A1.1 im nichtkonstanten Fall, (18.4), (18.6), die Zweige (0, 1) und (1, 1), (18.12) und (18.13).
- PR 426 (Claude Code, Sonnet, Prompt vom Chat): `erkundung/steigung-150-31/stand.md`, eine Landkarte mit Fällen, Bausteinkatalog samt Prüfstand, gemeinsamer Struktur, Lean-Stand, Lücken und Widersprüchen.
  - Vom Chat nachgesehen: eine neue Datei; Statuszeile vorhanden; kein „bewiesen“.
  - Stand: main bei `8eb254b`. Die Angaben aus `erkundung/astra-lage-4/` (PR 423, beim Lauf noch offen) und `erkundung/astra-rangschranke/` (PR 424, beim Lauf noch nicht gemergt) fehlen; damit fehlen auch die von Astra gemeldeten Fehler in chatgpt-15. Die Angabe, `astra-lage-4/` liege auf keinem Zweig, trifft nicht zu (Zweig `codex/astra-lage-gegenlesung`).
  - Inhaltlich nicht gegengelesen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, neunundvierzigster Teil: m = 10, Fall 2, Ξ-Kopplung (ChatGPT-Chat); Landkarte fortgeschrieben (Claude Code, Sonnet)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Neue Kopplung (19.1) zwischen Ξ(b₀x) und P(c_λx) auf S.
  - Trägerlemma (19.3): v₀ ∈ U trifft mindestens zwei Fasern des Ausnahmeblocks.
  - Dritte Koszul-Familie für den zweiten Fehler (19.5); daraus: A ≠ 0 ⇒ Ξ(b₀v₀) = v₀, r_e = 1 ⇒ A = 0.
  - Bei m = 10, Fall 2 entfällt der Zweig (0, 2). Für (0, 1) und (1, 1) wird jeweils der feste FP5-Block (Grad 0) erzwungen. Für die ω = 0-Zweige gilt: nichtverschwindender Y-Fehler und bewegte Relationslinie.
  - Vier Zweige bleiben offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-kopplung.md` (Lesung des Chats, von Hand): kein Fehler gefunden in (19.1)–(19.7) und im Ausschluss von (0, 2). Nicht nachgerechnet: §1.2 im Einzelnen, §3 ((19.8)–(19.11)), (19.12) mit dem Ausschluss des bewegten Blocks, §4.2, §6.
- PR 426 (Claude Code, Sonnet), zweiter Commit „Erkundung: Landkarte fortgeschrieben“ auf demselben Zweig, mit main nach PR 427 zusammengeführt. `stand.md` enthält jetzt die Astra-Befunde, die Rangschranke und chatgpt-18; die Dateien aus PR 423 sind vom Zweig `codex/astra-lage-gegenlesung` gelesen und als noch nicht auf main vermerkt. Vom Chat nachgesehen: weiterhin genau eine Datei im PR, Betreff ohne Zahlen. chatgpt-19 ist darin noch nicht berücksichtigt. Inhaltlich nicht gegengelesen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, fünfzigster Teil: ⟨3,2,9⟩ in Charakteristik 2, Zweig (V1), Rang neun (Gemini-App)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-17-char2-m9-rang-neun.md` (Gemini-App, Auftrag vom Chat, ohne Repo-Zugriff):
  - Schritt 1 bestätigt Astras Herleitung von W_P ∩ W_even = 0, T invertierbar und rk M = 9 im Zweig (V1); dazu die Anmerkung, dass N(w*) = 0 tragend ist.
  - Teilschritt 2a: rk M = 9 ist gleichbedeutend mit 18 Bedingungen E(m, i) = 0 auf den Ω-Daten, mit genau einer universellen Relation; es bleiben 17.
  - Zwei Anläufe zu Schritt 2 bzw. 2b sind abgebrochen; Denkzusammenfassungen und Code sind beigefügt.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-m9-rang-neun.md` (Lesung des Chats): Schritt 1 und die Umformulierung in 2a halten. Der vom Chat vorgeschlagene reine Ω-Weg reicht nach Parameterzählung nicht für einen Ausschluss. Der Zweig bleibt offen.
- PR 426 (Landkarte) und PR 428 sind gemergt; PR 423 bleibt offen, bis Codex weiterarbeitet.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, einundfünfzigster Teil: m = 10, Fall 2, fester Block (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Der feste FP5-Block (Grad 0) ist bei g = 0, d = d_Ω = R = 1, t_λ > 0, s > 0 unmöglich ((20.2)–(20.5)). Weg: u_μ(H) = 0 über Ξ, dann w_μ(H) = 0 über L4 in der konstanten Richtung μ, dann ein Widerspruch zu T7 auf der Kette.
  - Zusammen mit dem Ausschluss des bewegten Blocks entfallen bei m = 10, Fall 2 die Zweige (0, 1) und (1, 1). Offen bleiben (1, 0) und (2, 0), nur mit bewegtem Block.
  - Für diese zwei Zweige ist der fehlende Relationstransfer auf Y-Fasern lokalisiert ((20.6)–(20.8)).
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-fester-block.md` (Lesung des Chats, von Hand): kein Fehler gefunden in (19.12) und in §2, und (20.6) nachgerechnet. Nicht nachgerechnet: der Ausschluss des bewegten Blocks bei (0, 1) im Einzelnen, (20.7), (20.8) und §3.4.
- Abgelegt auf einem eigenen Zweig. Ein versehentlicher Push desselben Commits auf den bereits gemergten Zweig von PR 429 bleibt dort ohne Wirkung auf main.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, zweiundfünfzigster Teil: m = 10, Fall 2 abgeschlossen (ChatGPT-Chat); Zweig (V1) in Charakteristik 2 (Antigravity)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Für den bewegten FP5-Block: die Identitäten (21.3)–(21.5) mit konstantem Punkt P* und eine korrigierte Ableitung für die z-abhängige Richtung μ, (21.6) und (21.7).
  - Damit entfallen (ν, ω) = (2, 0) und (1, 0). Laut Text ist Fall 2 (3,0,1,0,0,4,1) bei m = 10 damit vollständig ausgeschlossen.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-bewegter-block.md` (Lesung des Chats, von Hand): kein Fehler gefunden in §2 bis §5. Als gegeben genommen: L4 und (21.1).
- PR 431 (Antigravity, Gemini 4 Neon, Reasoning high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-rang-neun.md`.
  - Teil 1: Ausschluss des Zweigs (V1) von Fall A bei ⟨3,2,9⟩ in Charakteristik 2, über Ausrichtung eindimensionaler Fasern, lokale Rangschranken auf L_ω, eine Vandermonde-Dichotomie und eine globale Zählung.
  - Teil 2: Orientierungsrechnung über GF(2^k).
  - Vom Chat nachgesehen: eine neue Datei, Statuszeile vorhanden, kein „bewiesen“; Script 1 mit `python3 -I -B` wiederholt, Exitcode 0.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-geradentraeger.md` (Lesung des Chats zu PR 431, von Hand): kein Fehler gefunden in Teil 1. Offen bleibt bei Fall A nur der Zweig r₀ = 7, (R1)–(R9).
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 und die vier Tupel bei m = 11 offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, dreiundfünfzigster Teil: m = 10, Fall 1, drei Haushalte (ChatGPT-Chat)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-22-m10-fall1-haushalte.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Neue Schranken für Ω-Zeilen durch einen Punkt ((22.1)–(22.3)) und eine lokale Vandermonde-Dichotomie, die von der binären ggT-Struktur abhängt ((22.4)–(22.8)).
  - Drei bedingte Ausschlüsse unter der Annahme, dass alle Y-Fasern eindimensional sind (§1.3).
  - Eine konstante Fassung der Graphkopplung ohne die Operatoren T, S₀ ((22.9)–(22.12)).
  - Für die beiden Haushalte mit t = 8: Koeffizientenkopplung (22.13), verschärfte Filter für dünne Blöcke (22.15) und eine gemeinsame Zeilenquadrik auf dem φ-Träger (22.16), (22.17).
  - Im Haushalt mit einer fehlenden guten Dimension ein virtueller Schnittpunkt (22.18), (22.19).
  - Laut Text bleiben alle drei Haushalte offen. Er gibt Suchlisten an.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-haushalte.md` (Lesung des Chats, von Hand): kein Fehler gefunden in (22.1)–(22.8), §1.3 einschließlich des Ganzzahlbeispiels (mit `python3 -I -B` nachgezählt), (22.13), (22.15)–(22.19). Nur in der Struktur gelesen: (22.9)–(22.12). Ein Fehler im Auftrag des Chats (dünner Kernfilter pauschal 2 statt 5 bei t = 9) ist dort vermerkt.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 und die vier Tupel bei m = 11 offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, vierundfünfzigster Teil: Gegenlesung von m = 10, Fall 2 durch GPT 6.2 Astra (Codex)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 423 (Codex, GPT 6.2 Astra, Reasoning high, Prompt vom Chat): Der unterbrochene Lauf ist abgeschlossen. Neu ist nur ein Abschnitt „Nachtrag zum Stand von main“ in `erkundung/astra-lage-4/bericht.md`. Er nennt die spätere Bestätigung der Richtungskorrektur (chatgpt-18 Teil A), die Invertierbarkeit von T bei 2 ≠ 0 ohne Frobenius (chatgpt-18 B1) und den Ausschluss des Zweigs (V1) in Charakteristik 2 ohne rk M = 9 (Antigravity). main ist per Merge übernommen. Die übrigen Dateien des PR sind unverändert.
- PR 434 (Codex, GPT 6.2 Astra, Reasoning high, Prompt vom Chat): `erkundung/astra-lage-5/gegenlesung-m10-fall2.md` und `bericht.md`. Unabhängige Gegenlesung von chatgpt-18 Teil A bis chatgpt-21. Die Lesungen des Chats, LOG.md und STATUS.md waren laut Auftrag ausgeschlossen, und der Bericht nennt sie nicht.
  - 62 Abschnittsurteile, davon zwei Einwände. Beide betreffen Formulierungen, keinen Zweig:
    - chatgpt-19 §5: Begründet ist nur die Richtung „Konstanz der Relationslinie ⇒ Transfer“, nicht die behauptete Äquivalenz. C21 §0 benutzt nur diese Richtung.
    - chatgpt-20 §5: Für das Tupel (3,1,1,0,0,5,2) bei m = 11 stehen d_Ω = R = 1 schon fest. Offen ist nur P(c_μκ(H_μ)) = 0.
  - Laut Text bleibt unter den übernommenen Voraussetzungen bei 2 ≠ 0 keiner der sechs Zweige (ν, ω) offen.
  - Am Ende stehen sechs Kandidaten für eine spätere Lean-Formalisierung, nur benannt.
- Vom Chat nachgesehen: Dateiliste (in 423 ändert sich gegenüber dem früheren Kopf nur bericht.md, in 434 gibt es zwei neue Dateien), Statuszeilen, keine Urteilswörter. Die Einwände habe ich am Text von chatgpt-19 §5 und chatgpt-20 §5 nicht neu gerechnet.
- Damit ist m = 10 Fall 2 zweimal gelesen: vom Chat (Teile 48 bis 52) und von Astra, unabhängig voneinander. Beide Lesungen finden keinen Fehler, der einen Zweig wieder öffnet.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 und die vier Tupel bei m = 11 offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex-Läufe über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, fünfundfünfzigster Teil: Restzweig r₀ = 7 in Charakteristik 2 (Antigravity)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 436 (Antigravity, Gemini 4 Neon, Reasoning high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben.md` mit Skript `antigravity-char2-r0-sieben-pruefung.py`.
  - Im Zweig (R1)–(R9) bei ⟨3,2,9⟩, Fall A:
    - rk M = 10 (Satz 1).
    - N₂ ≤ 4 (Bézout, Hilfssatz 0c).
    - Rang-eins-Zerlegung des (V1)-Defekts (§3.1).
    - Ausschluss von η∘T = 0 und d_η = 1 (Sätze 2 und 4).
    - Ausrichtungsstarrheit (Satz 3).
    - dim ker T = 1 (Satz 5).
    - Daraus Korollare 5a und 5b.
  - Ausschlüsse über GF(2), GF(4) und für das GF(64)-Beispiel trial=6.
  - Laut Text ist der Zweig über allgemeinen Körpern offen. Eine reine Zählung lässt 199 Profile übrig.
  - Vom Chat nachgesehen: zwei neue Dateien, Statuszeile vorhanden. Skript mit `python3 -I -B` wiederholt: Exitcode 0, sha256 wie im Bericht.
- `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben.md` (Lesung des Chats, von Hand):
  - Kein Fehler gefunden in Hilfssatz 0a, 0c, Satz 1, §3.1, Satz 4, Satz 3 Teil 5 und den Korollaren 5a, 5b.
  - Idealdimensionen in Satz 5 mit eigenem Skript nachgerechnet.
  - Lücke in Satz 5 bei N₂ = 3: Eine 1-dim Faser als gemeinsamer affiner Eigenpunkt von E₁ und E₂ ist nicht ausgeschlossen. Dann reicht die Rangschranke nicht.
  - Nicht nachgerechnet: Satz 2, Satz 3 Teile 1–4, §6 und §7.
- Stand Charakteristik 2, ⟨3,2,9⟩ (Prosa): Bei Fall A ist nur der Zweig r₀ = 7 offen, jetzt stark eingeengt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 03.12.2026 · Erkundung außerhalb der Stufen, sechsundfünfzigster Teil: m = 10 Fall 1, höherdimensionale Fasern (ChatGPT-Chat); zwei Tupel bei m = 11 (GPT 6.2 Sol)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-23-m10-fall1-zweidimensionale-fasern.md` (ChatGPT-Chat, Auftrag vom Chat):
  - Neu:
    - Konkurrenzschranke auch am Basispunkt P* ((23.1)) und ein Differentialfilter ((23.3)).
    - Rang-eins-Form und Spektralpaar je Block ((23.5)–(23.7)).
    - Ein lokales Gegenmodell über Q: vier ausgerichtete Zeilen an einem 2er-Block, verträglich mit den lokalen Gleichungen.
    - Klassen-Doppelzählung (23.10). Sie schließt beliebige Faserverteilungen bei vollständiger Ausrichtung und einfachen gemeinsamen Spektralräumen aus.
    - Höchstens eine teilerfreie, nicht ausgerichtete Zeile in der B-Alternative.
    - Eine Ganzzahl-Restliste (§3.1).
  - Laut Text bleiben alle drei Haushalte offen.
- `erkundung/steigung-150-31/quadratisch/pruefung-m10-zweidimensionale-fasern.md` (Lesung des Chats, von Hand): kein Fehler gefunden in (23.1)–(23.6), im Spektralpaar, im Viererbeispiel, in §2.1, §2.2 und der Tabelle §3.1 (Skript aus dem Text mit `python3 -I -B` wiederholt). Nicht nachgerechnet: §1.4, (23.13), das Sechserbeispiel und §4.
- PR 437 (Codex, GPT 6.2 Sol, Reasoning high, Prompt vom Chat): `erkundung/sol-m11/herleitung.md` und `bericht.md`.
  - P(c_μκ(J)) = 0 im festen und im bewegten Block (5).
  - Neue Rechnung (6)–(8): u_λ hat auf H Rang höchstens eins, mit demselben Funktional wie u_μ.
  - Laut Text sind damit bei r = 54 die Tupel (3,1,1,0,0,5,2) (gegen ε ≥ 2) und (3,0,1,0,1,4,1) (gegen (A15.2)) ausgeschlossen.
  - Vom Chat nachgesehen: zwei neue Dateien, Statuszeilen, keine Urteilswörter.
- `erkundung/steigung-150-31/quadratisch/pruefung-sol-m11.md` (Lesung des Chats, von Hand):
  - Kein Fehler gefunden in (5)–(8), im Rang-eins-Schluss und in beiden Abschlüssen.
  - Nicht nachgerechnet: t_all > 0 für Tupel B im Nullzweig, die Kopplung (2) im Einzelnen und die Eingänge aus C15.
  - Vermerkt ist ein Fehler im Auftrag des Chats: Die Länge bei m = 11 ist 54, nicht 55.
- Antigravity (Gemini 4 Neon, Reasoning high) hat die Fortsetzung zu PR 436 wegen eines Zeitkontingents abgebrochen, ohne eine Datei abzulegen. Laut Zwischenstand ist die Lücke in Satz 5 bei N₂ = 3 in Prosa geschlossen, aber noch nicht aufgeschrieben.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 sind die Tupel (3,0,0,0,3,3,0) und (4,0,1,0,0,4,0) offen. Die Rechnung (6)–(8) ist noch nicht unabhängig gegengelesen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, siebenundfünfzigster Teil: Gegenlesung der beiden Tupel bei m = 11 durch GPT 6.2 Astra (Codex)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 439 (Codex, GPT 6.2 Astra, Reasoning high, Prompt vom Chat): `erkundung/astra-lage-6/gegenlesung-sol-m11.md` und `bericht.md`.
  - Unabhängige Gegenlesung von `erkundung/sol-m11/herleitung.md` (PR 437). Die Lesungen des Chats, LOG.md, STATUS.md und die Landkarte waren laut Auftrag ausgeschlossen, und der Bericht nennt sie nicht.
  - Zu (5)–(8) lautet das Urteil „nachgerechnet, kein Einwand“. Im festen Block endet die Rechnung für beide Tupel an T7. Im bewegten Block ergibt sie ein gemeinsames Fehlerfunktional auf H. Das widerspricht bei (3,1,1,0,0,5,2) der Ungleichung 16 ≤ 12ε, bei (3,0,1,0,1,4,1) der Bedingung (A15.2).
  - Kontrollrechnung an m = 10, Fall 2: Der kurze Abschluss trägt dort ebenfalls, Widerspruch (A15.2). t_all > 0 und der positive erste Rang auf H folgen vor der Aufteilung nach (ν, ω). Keine erst in den Zweigen hergestellte Voraussetzung wird gebraucht.
  - Vom Chat nachgesehen: zwei neue Dateien, Statuszeile vorhanden.
- Damit sind die Rechnungen (5)–(8) zweimal gelesen, vom Chat (Teil 56) und von Astra, unabhängig voneinander. Beide Lesungen finden keinen Einwand. m = 10, Fall 2 ist jetzt auf zwei Wegen in Prosa abgeschlossen.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 sind die Tupel (3,0,0,0,3,3,0) und (4,0,1,0,0,4,0) offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, achtundfünfzigster Teil: Tupel (4,0,1,0,0,4,0) bei m = 11, Blockrechnung ohne Kette (GPT 6.2 Sol, Codex)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 441 (Codex, GPT 6.2 Sol, Reasoning high, Prompt vom Chat): `erkundung/sol-m11-zwei/herleitung.md` und `bericht.md`.
  - Gegenstand ist das Tupel (4,0,1,0,0,4,0) bei m = 11 und r = 54 mit s = 0, also V₀ = 0. Die Kette h₀P₁ und (A15.2) stehen dort nicht zur Verfügung.
  - Laut Text entfallen beide Nullzweige t_all = 0 (R = 0 und R = 1). Das Tupel bleibt offen.
  - Fester Block: μ ist die spezielle, bezüglich z konstante Nullrichtung der Rohnormalen. u_μ(H) = 0 ist deshalb mit ε_H ≥ 1 verträglich. Der letzte Schritt der Vorlage gibt bei s = 0 den Richtungsabschluss D_{m₀}(H) = 0.
  - Bewegter Block: (5)–(8) tragen und erzwingen ε_H = 1. Q14 und Q17 beschränken beide Blockarten auf ρ ∈ {1,2}.
  - Verbleibende Profile (R, t_all, t_λ, ε_H, ρ): (1,1,0,1,ρ) mit bewegter Rohnormale und (1,1,1,1,ρ) mit fester oder bewegter Rohnormale, jeweils ρ ∈ {1,2}. Die Herleitung nennt je Zeile die fehlende Aussage.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-sol-m11-zwei.md`. Kein Fehler gefunden.
  - Nachgerechnet: DIM1, die Dimensionen, der Richtungsabschluss über die Koszul-Familien, die kubische Kernbeschreibung für ρ ≤ 2, die Schlüsse in beiden Blockarten und in beiden Nullzweigen, die Zählung der Restprofile.
  - Nur gelesen: die Übertragung von (1)–(8) auf g = 0, h* = 0, s = 0, die Eingänge D2*, L4, T7, T17, Q17, R3, FE und das Trägerlemma, dazu der Absatz zur konstanten Eingabebasis von C.
  - Zwei Anmerkungen zur Darstellung (Fundstelle von K35a, Begründung von v₀|_Y ≠ 0) und eine eigene, nicht weiterverfolgte Beobachtung (p ∈ J in der Zeile zur festen Rohnormale).
  - Vom Chat nachgesehen: zwei neue Dateien, Statuszeile vorhanden, SHA-256 stimmen mit Bericht und PR-Beschreibung überein.
- Fehler im Auftrag des Chats: Das Repo war nicht genannt.
- Eine unabhängige Zweitlesung von PR 441 steht aus.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 sind die Tupel (3,0,0,0,3,3,0) und (4,0,1,0,0,4,0) offen, das zweite nur noch in den genannten Profilen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, neunundfünfzigster Teil: Restprofile des Tupels (4,0,1,0,0,4,0) bei m = 11 (chatgpt-24)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat): die drei Restzeilen aus `erkundung/sol-m11-zwei/herleitung.md`.
  - Neuer Hebel: Der von m₀ auf F^r/K″ induzierte Operator ist diagonalisierbar. Dazu kommt das Lemma L ∩ J = 0 für beide Blockarten.
  - Laut Text entfällt die feste Rohnormale (1,1,1,1,ρ) für ρ = 1, 2. Im bewegten Profil (1,1,0,1,ρ) entfällt der Unterfall v₀ ∈ J.
  - Offen bleiben die bewegte Rohnormale mit (1,1,0,1,ρ) und v₀ ∉ J sowie mit (1,1,1,1,ρ), jeweils ρ ∈ {1,2}. Dafür liefert der Text weitere notwendige Bedingungen: (24.5)–(24.9) mit dim D_{a_δ}(H) = 1 und q_Y = 1, außerdem p, v₀ ∉ J, die Alternative Lift oder Rangabfall in (24.15)–(24.16) und die Nichtinzidenz (24.18).
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-restprofile.md`. Kein Fehler gefunden.
  - Nachgerechnet: (24.1)–(24.4) und damit beide Ausschlüsse, §2.2, die Umformung zu (24.7) und (24.8), dim D_{a_δ}(H) = 1, §3.1, (24.17)–(24.19).
  - Nur gelesen: der Normierungsfaktor in der Ableitungsidentität vor (24.5), die Kommutatoridentität in §2.3, (24.9), (24.10), (24.12) und die Division in (24.15)–(24.16).
  - Im Lift-Fall habe ich selbst nachgesehen, dass der Trick aus §1 dort keinen Widerspruch gibt.
- Eine unabhängige Zweitlesung von SOL2 (PR 441) und chatgpt-24 zusammen steht aus.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen, (4,0,1,0,0,4,0) nur noch in zwei Profilen mit bewegter Rohnormale.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, sechzigster Teil: bewegte Restprofile des Tupels (4,0,1,0,0,4,0) bei m = 11 (chatgpt-25)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-25-m11-bewegte-restprofile.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat): die beiden Restzeilen mit bewegter Rohnormale aus chatgpt-24.
  - Der Normierungsfaktor in der Ableitungsidentität vor (24.5) ist eins.
  - Laut Text entfällt (1,1,0,1,1). Die Ableitung ∇ in Eingabekoordinaten macht aus der einzigen gerichteten Relation eine zweite, unabhängige lineare Relation auf H, (25.21) und (25.22). Das widerspricht ρ = 1.
  - Bei (1,1,0,1,2) sind die Relationsbasis und der Q17-Zeuge festgelegt, und es folgt b_d ≠ 0.
  - Bei (1,1,1,1,ρ) ist die Alternative aus (24.15) enger gefasst. Im reinen Lift ist P_c ein fester Y-Faserpunkt, im echten Rangabfall ist P_c′ ≠ 0.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-bewegte-restprofile.md`. Kein Fehler gefunden.
  - Nachgerechnet: (25.18), (25.1), (25.2), die Kommutatoridentität für u_δ(m₀k), damit auch (24.7), weiter der Ausschluss (25.21)–(25.22), (25.23)–(25.25) und (25.10).
  - Nur gelesen: die bezüglich z konstante Eingabebasis von C aus SOL2, die der Ausschluss braucht. Weiter die Ableitungsidentität (21.6) für die bewegte Nullrichtung, D2*, T7, ganz §1 außer (25.10) sowie (25.26) und (25.27).
- Die Gegenlesung von SOL2 und chatgpt-24 durch GPT 6.2 Astra (Codex) läuft. Ein PR liegt noch nicht vor.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen, von (4,0,1,0,0,4,0) die Profile (1,1,1,1,1), (1,1,1,1,2) und (1,1,0,1,2).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT und Codex über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, einundsechzigster Teil: zweite Relation im Profil (1,1,1,1,1) bei m = 11 (chatgpt-26)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-26-m11-zweite-relation.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat).
  - Teil 0: Die Eingabebasis von C ist bezüglich z konstant, hergeleitet aus L4 über das identische Verschwinden der Rohpolynome, (26.1)–(26.2). Damit stützt sich der Ausschluss von (1,1,0,1,1) aus chatgpt-25 nicht mehr auf einen nur gelesenen Eingang.
  - (1,1,1,1,1): Die Ableitung der einzigen Relation erzwingt keine zweite, unabhängige Relation. Im reinen Lift fängt der j-Term sie auf, im echten Rangabfall erzwingt die Proportionalität die Bedingungen (26.12).
  - Neuer Hebel: der zweite Fehler der verschobenen Syzygie s = s_{F_L,D}(h). Im echten Rangabfall ist Q(s) = a_c(a_x v₀ − a_y p) ∈ U. Laut Text entfallen dort q_Y = 2 und a_y = 0.
  - Im reinen Lift kommt ein Rohgeradenträgerfilter hinzu: Mindestens zwei Ω-Fasern des Ausnahmeblocks liegen auf festen Rohgeraden durch P_c.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-zweite-relation.md`. Kein Fehler gefunden.
  - Nachgerechnet: Teil 0 vollständig, die erste Fehlerformel in (26.13), (26.14)–(26.17).
  - Nur gelesen: L4 für ganze Syzygientripel und (25.8). Beides trägt den neuen Teilausschluss. Ebenfalls nur gelesen: §2, §3.2 und §3.3.
- Die Gegenlesung von SOL2 und chatgpt-24 durch GPT 6.2 Astra (Codex) läuft. Ein PR liegt noch nicht vor.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen, von (4,0,1,0,0,4,0) die Profile (1,1,1,1,1) (reiner Lift sowie echter Rangabfall mit q_Y = 1), (1,1,1,1,2) und (1,1,0,1,2).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT und Codex über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, zweiundsechzigster Teil: Charakteristik 2, Restzweig r₀ = 7, Fortsetzung (Antigravity)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 446 (Antigravity, Gemini 4 Neon, high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2.md` und `antigravity-char2-r0-sieben-2-pruefung.py`.
  - Teil 1: Die Lücke in Satz 5 bei N₂ = 3 wird über S₁₂ = Z(E₁) ∩ Z(E₂) ∩ P_Y und den Z′-Trick geschlossen. Er trägt bei |S₁₂| = 2 unabhängig von der Faserdimension und deckt auch N₂ = 4 ab. Laut Text gelten Satz 5, die Korollare 5a und 5b und §7 damit für alle N₂ ∈ {1,2,3,4}. Dazu kommt Satz 7: E* hat keinen Rang-eins-Typ.
  - Teil 2: die Sätze 8–10 (r_λ = 3, das GCD-Lemma mit Ausschluss proportionaler Kubiken, die Kopplung von Korollar 5a mit (R4) und J₀). Der Restzweig bleibt laut Text über allgemeinen Körpern der Charakteristik 2 offen, enger gefasst in §6.1.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben-2.md`. In Teil 1 kein Fehler gefunden.
  - Nachgerechnet: |S₁₂| ≤ 2, der Z′-Trick samt Nichtkollinearität und Teilbarkeiten, die Schranke 4 < 5 und der Ausschluss des Rang-eins-Typs in Satz 7.
  - Nur gelesen: die Isomorphie W_even/⟨w*⟩ ≅ I₃* in Satz 7.
  - Teil 2 (Sätze 8–10): kein Fehler gefunden. Nachgerechnet sind die Hilfssätze 8a, 8b und 9a, beide Schritte von Satz 8 mit allen Fällen, Satz 9 (Bézout, K₂ für diag₃ und jordan₃) und Satz 10. Nur gelesen sind die Eingänge aus der Vorgängerdatei und die Zuordnung zu den Kubiken über die Isomorphie aus Satz 7. §6.2 nicht gelesen.
  - Vom Chat nachgesehen: Das Skript lief mit Exitcode 0 in 1,2 s, und die SHA-256 stimmt mit dem PR überein.
- Nachtrag zu Teil 61: Zwei Schritte, die der Chat bei chatgpt-26 nur gelesen hatte, sind inzwischen geklärt.
  - L4 für Syzygientripel steht wörtlich im ersten Teil von Lemma L4 der Übergabe (Q(j) = −u(j′)/2 ∈ U).
  - (25.8) hat der Chat nachgerechnet: Die Ableitung von r₁ = Dx − F_L y, ausgewertet an P_c, gibt Ḋ(P_c) = a_c a_y und τ₀′ = a_c a_x.
  - Damit hängt der Teilausschluss q_Y = 2 in (1,1,1,1,1) an keinem nur gelesenen Schritt mehr.
- Eine Zweitlesung der kurzen Ausschlüsse aus chatgpt-25 §2.3 und chatgpt-26 (§1, §3.1) in der Gemini-App läuft.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Antigravity über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, dreiundsechzigster Teil: Isomorphie aus Satz 7 im Restzweig der Charakteristik 2 nachgerechnet

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Nachtrag zur Lesung `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben-2.md` (PR 446, Antigravity).
  - Für alle drei Normalformen von E* (diag(0,1,μ), J₂ ⊕ J₁, J₃) hat der Chat die Abbildung E ↦ det(P, EP, E*P) ausgerechnet. Der Rang ist jeweils 7, der Kern ⟨I, E*⟩. Daraus folgen W_even/⟨w*⟩ ≅ I₃* sowie gcd(Q*) = 1, dim I₂* = 3 und dim I₃* = 7. Die Zurückführung auf drei Normalformen nutzt Satz 7.
  - Ebenso nachgerechnet: die Auswertung w|_P ∝ C_w(P)² auf den 1-dimensionalen Fasern außerhalb von Z(E*), mit dem Fasermodell der Vorgängerdatei.
  - Kein Fehler gefunden. Damit ist der meistgenutzte, bisher nur gelesene Eingang von Teil 2 nachgerechnet.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.
## 04.12.2026 · Rezeption der Palomar-Einträge (Chat außerhalb des Projekts)

Gefunden per Websuche und von Justus; nur gelesen, kein Kontakt aufgenommen.

- **AI Proof Watch** (aiproofwatch.com, betrieben von Cheng Yang mit KI-Hilfe): eigene Seite zu ⟨4,2,4⟩ = 26 mit den Einstufungen „AI-led", „Notable", „Formal (Lean)", menschliches Verständnis „Few". ⟨3,2,7⟩ und die erste Familie in der Sichtung als „Eligible; record pending" (Stand 03.12.).
- **Mathfell** (mathfell.com, Verzeichnis mathematischer Behauptungen mit KI-Beteiligung): Eintrag vom 26.11. zu ⟨4,2,4⟩ = 26 und ⟨3,2,7⟩ = 35, Status „Claimed" mit Fragezeichen; Hinweis, dass außer der eigenen CI und Palomar keine Prüfung von außen gefunden wurde. 3×2×8 und die Familien fehlen dort.
- **Wolfram MathWorld**, Artikel „Matrix Multiplication" (Stand 03.12.): zitiert Jeserigk (2026a) ⟨4,2,4⟩ = 26, (2026b) die erste Familie und (2026c) ⟨3,2,8⟩ = 40, jeweils als „reported a Lean proof", mit den Palomar-Einträgen als Quellen. ⟨3,2,7⟩ und die zweite Familie fehlen.
- Folgerung: Die registrierten Ergebnisse werden zitiert, eine menschliche Fachprüfung gibt es weiterhin nicht. Keine Änderung am Repo nötig.

## 04.12.2026 · Erkundung außerhalb der Stufen, vierundsechzigster Teil: zwei unabhängige Zweitlesungen zum Tupel (4,0,1,0,0,4,0) bei m = 11

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 450 (Codex, GPT 6.2 Astra, Reasoning high, Prompt vom Chat): `erkundung/astra-lage-7/gegenlesung-m11-restprofile.md` und `bericht.md`. Gegenstand sind die unabhängige Gegenlesung von `erkundung/sol-m11-zwei/herleitung.md` (SOL2) und `chatgpt-24-m11-restprofile.md` (C24).
  - Ausgeschlossen waren laut Auftrag alle Lesungen des Chats, LOG.md, STATUS.md, `pruefvermerke/`, die Landkarte und `erkundung/astra-lage-6/`. Laut Bericht lief die Lektüre in einem auf die Positivliste beschränkten Checkout.
  - Ergebnis: Zu fast allen Abschnitten lautet das Urteil „nachgerechnet, kein Einwand“. Darunter sind die kubische Kernbeschreibung für ρ ≤ 2, beide Nullzweige t_all = 0, die Übertragung von (1)–(8) auf s = 0, der Ausschluss der festen Rohnormale durch (24.1)–(24.4) und die Normierung vor (24.5).
  - Zwei Einwände betreffen Begründungen, nicht Ergebnisse. In SOL2 („Feste Rohnormale“) ist das Skalarprodukt mit der vollen Rohnormalen gemeint. In C24 §3.2 (Z. 211) folgt die Sättigung für Relationen auf J aus h* = 0, nicht aus e = 0. (24.14)–(24.16) bleiben gültig. Ein Hinweis trennt den Eigenwert t_* vom Eigenvektor ζ. Der Verweis auf C8 lag außerhalb der Positivliste. Die Blockaussagen stehen auch in C12 und C19.
  - Vom Chat nachgesehen: zwei neue Dateien mit Statuszeile, Abschnittstabelle und Einwandstellen. Die SHA-256 der Eingänge im Bericht für SOL2 und SOL1 stimmen mit den Werten aus Teil 58 überein.
- `erkundung/steigung-150-31/quadratisch/gemini-18-m11-zweitlesung.md` (Gemini-App, Prompt vom Chat): unabhängige Zweitlesung der drei kurzen Ausschlüsse. Gegenstände sind die konstante Eingabebasis von C (C26 §1), der Ausschluss von (1,1,0,1,1) (C25 §2.3) und der Teilausschluss q_Y = 2 und a_y = 0 im echten Rangabfall von (1,1,1,1,1) (C26 §3.1).
  - Grundlage war ein Unterlagendokument mit Auszügen aus der Übergabe sowie SOL1, SOL2, C24, C25 und C26, ohne die Lesungen des Chats.
  - Ergebnis: alle drei „nachgerechnet, kein Einwand“. Die Datei trennt selbst Nachgerechnetes von übernommenen Eingängen.
  - Das Dokument wurde unverändert abgelegt, umbenannt auf den im Auftrag genannten Namen.
- Damit sind bei (4,0,1,0,0,4,0) die Ausschlüsse aus SOL2 und C24 zweimal gelesen, vom Chat und von Astra. Die Ausschlüsse aus C25 §2.3 und C26 §3.1 sind ebenfalls zweimal gelesen, vom Chat und von Gemini. Keine der Lesungen fand einen Fehler im Ergebnis.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen, von (4,0,1,0,0,4,0) die Profile (1,1,1,1,1) (reiner Lift sowie echter Rangabfall mit q_Y = 1), (1,1,1,1,2) und (1,1,0,1,2).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex und die Gemini-App über die Abos von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, fünfundsechzigster Teil: Profil (1,1,0,1,2) des Tupels (4,0,1,0,0,4,0) bei m = 11 (chatgpt-27)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-27-m11-profil-rho-zwei.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat): drei Hebel für das letzte bewegte Profil mit t_λ = 0.
  - (a) Ableitung von r₂: Sie ergibt die neue Bedingung m₀²k + v₀ ∈ HP₁, aber keine dritte unabhängige Relation.
  - (b) Zweiter Fehler im ganzen Syzygienkern: Q(ker u) = Fg_δ. L4 liefert hier nichts Weiteres.
  - (c) Quotientenoperator: Laut Text entfällt das Profil (1,1,0,1,2). Der Y-Träger von v₀ liegt wegen b_d ≠ 0 auf einer einzigen festen Faser P_Y. Deren m₀-Niveau ist über die Quotientenklasse P(b₀v₀|_Y) = −P(b₀v₀|_Ω) ≠ 0 gleich t_*. Daraus folgen P_Y = P_* und t_δ = d_*, im Widerspruch zu (25.26).
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-profil-rho-zwei.md`. Kein Fehler gefunden.
  - Nachgerechnet: Hebel (c) vollständig, also v₀|_Ω ∈ N, (27.13)–(27.15), die einzige Y-Faser, μ(P_Y) = t_* und P_Y = P_*.
  - Nur gelesen: die Blockzerlegung von M hinter (25.10), die konstanten a-Punkte auf Y und die Hebel (a) und (b).
- Von (4,0,1,0,0,4,0) sind damit vier von sechs Profilen ausgeschlossen. Offen bleiben die beiden Profile mit t_λ = 1, (1,1,1,1,1) und (1,1,1,1,2). Bei (1,1,1,1,1) entfällt im echten Rangabfall der Unterfall q_Y = 2. Eine unabhängige Zweitlesung von chatgpt-27 §3 steht aus.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 sind (3,0,0,0,3,3,0) und die beiden Profile oben offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, sechsundsechzigster Teil: letzte Profile des Tupels (4,0,1,0,0,4,0) bei m = 11 (chatgpt-28)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-28-m11-lift-und-rangabfall.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat): die beiden Profile mit t_λ = 1, (1,1,1,1,1) und (1,1,1,1,2).
  - Doppelte Lokalisierung (28.7): Die verschiedenen Y-Fasern haben verschiedene m₀-Niveaus. Deshalb tragen für x ∈ E die Klassen P(x_Y) und P(b₀x_Y) nur auf der Faser P_* bei.
  - Für G = p − b(ℓ_* + τ₀)v₀ verschwindet der Anteil auf P_*. Daraus folgen P(G_Ω) = 0 und P(b₀G_Ω) = bζ ≠ 0. Die Blockidentität auf B_* gibt dagegen P(b₀G_Ω) = 0.
  - Laut Text entfallen damit beide Profile in allen vier Fällen (Lift oder Rangabfall, ρ = 1 oder 2), unabhängig von q_Y.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-lift-und-rangabfall.md`. Kein Fehler gefunden.
  - Nachgerechnet: (28.3)–(28.16) Schritt für Schritt.
  - Nur gelesen: die Blockzerlegung von M und T7, auf denen (25.10) und damit C27 und C28 stehen, sowie die konstanten a-Punkte auf Y.
- **Stand (Prosa):** Mit SOL2 und C24–C28 bleibt für das Tupel (4,0,1,0,0,4,0) bei m = 11, r = 54 laut Text kein Profil offen. Unabhängige Zweitlesungen liegen vor für SOL2 und C24 (Astra, PR 450) sowie für C25 §2.3 und C26 (Gemini, Teil 64). Für C27 §3 und C28 steht sie aus, ebenso für (25.10).
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen.

## 04.12.2026 · Erkundung außerhalb der Stufen, siebenundsechzigster Teil: Charakteristik 2, Restzweig r₀ = 7, Kopplung (Antigravity)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 453 (Antigravity, Gemini 4 Neon, high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-3.md` und `antigravity-char2-r0-sieben-3-pruefung.py`.
  - Teil 0: K₂ für J₂ ⊕ J₁ in beiden Lagen, mit einer Korrektur der Punktbezeichnung aus PR 446.
  - Satz 11 koppelt j* aus Satz 10 an Y.
  - Satz 12: Laut Text ist N₂ = 4 über jedem Körper der Charakteristik 2 ausgeschlossen. Fall A (p* in allgemeiner Lage) geht über das Kegelschnittbüschel durch die vier Punkte von P₂, Bézout mit Schnittvielfachheiten und r_λ = 3. Fall B (p* kollinear mit zwei q_k) geht über die Dreiecksseiten und eine kubische Gleichung im Inneren.
  - N₂ = 3: jordan₃ ist ausgeschlossen, der kollineare Unterfall reduziert (Satz 13). N₂ = 3, 2 und 1 bleiben offen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben-3.md`. In §0.1 und Satz 12 kein Fehler gefunden.
  - Nachgerechnet: Satz 12 mit allen Unterfällen A1–A3, B1 und B2.
  - Nur gelesen: Hilfssatz 2(1), die Zuordnung L·R ↔ L(A)²h_R aus §0.2 und Korollar 5b.
  - Nicht gelesen: §0.2, §1, §§3–6.
  - Vom Chat nachgesehen: Das Skript lief mit Exitcode 0 in 3,6 s, und die SHA-256 stimmt mit dem PR überein.
- Verbrauch beider Teile: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT und Antigravity über die Abos von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, achtundsechzigster Teil: m = 10 Fall 1, Rohsteigungen (GPT 6.2 Astra, Codex)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 455 (Codex, GPT 6.2 Astra, Reasoning high, Prompt vom Chat): `erkundung/astra-lage-8/m10-fall1.md` und `bericht.md`. Der Auftrag suchte einen neuen Ansatz für m = 10 Fall 1 (kubische Relation, r = 49).
  - Der Quotientenhebel aus m = 11 greift bei d = 0 nicht, weil F^Ω ⊆ K″ gilt und eine nichtverschwindende Ω-Klasse fehlt.
  - Neuer Ansatz: der Kern des linearen Büschels auf C_J an jeder Rohsteigung θ. Daraus folgt die notwendige Bedingung Σ_θ ⌊N_θ/3⌋ ≥ 20 − t über die Gruppengrößen N_θ der 38 Y-Stellen.
  - Teilausschluss laut Text: Bei mindestens 15 verschiedenen Rohsteigungen entfallen beide Haushalte mit t = 8, bei mindestens 17 auch t = 9. Bei weniger Rohsteigungen bleibt der Fall offen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m10-rohsteigungen.md`. Kein Fehler gefunden.
  - Nachgerechnet: Träger und Injektivität, die Ordnung k_θ der Minoren, Gleichheit Σk_θ = 20 − t, N_θ ≥ 3k_θ, der kollineare Fall und die Zählung.
  - Nur gelesen: die Eingänge aus C13, C16, C17 und C22.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen, mit der neuen Bedingung an die Rohsteigungen. Bei m = 11 ist (3,0,0,0,3,3,0) offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Codex über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, neunundsechzigster Teil: Zweitlesung des Quotientenschlusses bei m = 11 (Gemini-App)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/gemini-19-m11-quotient.md` (Gemini-App, Prompt vom Chat): unabhängige Zweitlesung der Blockzerlegung und von (25.10), von chatgpt-27 §3 und von chatgpt-28.
  - Grundlage war ein Unterlagendokument mit Auszügen aus der Übergabe, C8 ab §B.3, C12 §1 und C19 sowie SOL1, SOL2, C24 §0–1, C25 §1.3, C27 und C28. Die Lesungen des Chats waren nicht enthalten.
  - Ergebnis: Zu allen Gegenständen lautet das Urteil „nachgerechnet, kein Einwand“, jeweils relativ zu ausdrücklich aufgelisteten übernommenen Eingängen. Die Blockzerlegung M_Ω = ⊕_B M_B wird aus der Stabilisatoralgebra und Lagrange-Interpolation hergeleitet, (25.10) aus T7 und T17 mit g = 0.
  - Die Prüfung, ob der Schluss zu viel zeigt, ergibt keinen Fall, den die Quellen als möglich ausweisen. Die Datei nennt die Grenzen: g ≥ 1, fester Ausnahmeblock (β_d = 0), Nullzweige und reiner Lift für B(j). Mit G = (d_δ − d_*)v₀ erfasst dieselbe Rechnung auch die bewegten Profile mit t_λ = 0. Das ist mit C27 verträglich.
  - Das Dokument wurde unverändert abgelegt, umbenannt auf den im Auftrag genannten Namen.
- Damit sind die Ausschlüsse von C27 §3 und C28 und ihr gemeinsamer Eingang (25.10) zweimal gelesen, vom Chat und von Gemini. Keine Lesung fand einen Fehler.
- **Stand (Prosa):** Für das Tupel (4,0,1,0,0,4,0) bei m = 11, r = 54 bleibt laut SOL2 und C24–C28 kein Profil offen. Alle Ausschlüsse sind zweimal gelesen. Bei m = 11 bleibt (3,0,0,0,3,3,0) offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Gemini-App über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, siebzigster Teil: Tupel (3,0,0,0,3,3,0) bei m = 11 (chatgpt-29)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat): das d = 0-Tupel bei r = 54.
  - Teil 1: Bei d = 0 gelten F^Ω ⊆ K″, U = D = 0, |Y| = 42 und |Ω| = 12. Die Quotientenoperatoren sind verfügbar. Die Ω-Kopplung aus C28 fehlt, ebenso wie Astra es bei m = 10 festgestellt hat (PR 455).
  - Neue Struktur:
    - eine gemischte Präsentation bis Grad drei mit zwei Ergänzungen, (29.3)–(29.7), dim HP₃ ∈ {27, 29, 30};
    - die Injektivität der Graphen auf jeder Y-Faser;
    - 11 ≤ h_K ≤ 12, (29.18);
    - die gesättigte Zweiminor-Abbildung (29.20) mit Drittminor-Rang 12 − t;
    - die Konkurrenzschranke (29.10).
  - Ausgeschlossen laut Text sind nur Teillagen: Rang < 3 der gemischten Matrix, bei t = 10 die vollständig dünne Blocklage, bei t = 8 der Abschluss h_K = 13, dazu bedingte Ausschlüsse bei t = 10. Alle drei Haushalte t = 10, 9 und 8 bleiben offen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-zweites-tupel.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: §1, die Dimensionen in (29.4), (29.12), (29.19)–(29.20) samt Tabellen und die Ranglisten.
  - Nur gelesen: (29.3), (29.5)–(29.11), (29.13)–(29.18), (29.21)–(29.25) und §2.8.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 und bei m = 11 das Tupel (3,0,0,0,3,3,0) offen. Beide sind vom Typ der kubischen Relation mit d = 0.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, einundsiebzigster Teil: Charakteristik 2, Restzweig r₀ = 7, N₂ = 3 (Antigravity)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 459 (Antigravity, Gemini 4 Neon, high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4.md` und `antigravity-char2-r0-sieben-4-pruefung.py`.
  - Teil 0: eigenständige Herleitung von Hilfssatz 2(1), Σ_{P∈L} d_P ≤ 8.
  - Laut Text ist der kollineare Fall p*, q₁, q₂ ∈ L₀ bei N₂ = 3 ausgeschlossen: für E* = diag₃ in beiden Lagen von q₃ (Satz 14) und für J₂ ⊕ J₁ (Satz 15). Das Werkzeug sind Grad-5-Minoren, die Klassifikation ihrer Teiler und eine Grundungleichung aus Bézout mit Schnittvielfachheiten.
  - Im nichtkollinearen Fall sind der teilerfremde Hauptfall und weitere Zweige ausgeschlossen (Satz 16). Entartete Restzweige bleiben offen (§4.2).
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben-4.md`. **Lücke in Satz 14 und Satz 15.**
  - Die Klassifikation der irreduziblen Teiler von Φ̂₂ und Φ̂₃ übersieht nichtlineare Faktoren mit einer verschwindenden partiellen Ableitung, etwa X′² + Z′Y′ in Satz 14 und Y² + ZX in Satz 15.
  - Für solche Faktoren ist die Schranke je Faktor in der Grundungleichung nur bei m₁(F) ≥ m₂(F) belegt. Der Ausschluss des kollinearen Falls trägt deshalb in der vorliegenden Form nicht, die Reparatur ist offen.
  - Nachgerechnet: Teil 0 (Hilfssatz 2(1)), die Hilfssätze 14a und 14b, die Aufstellungen und Grundungleichungen von Satz 14 und Satz 15 mit den Fällen d ≤ 3.
  - Nur gelesen: die Unterfälle in §2.1 und §2.2, die Fälle d = 4 und §3.1.
  - Nicht gelesen: §4 und §5.
  - Vom Chat nachgesehen: Skript mit Exitcode 0, SHA-256 stimmt mit dem PR überein.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 ausgeschlossen (Teil 67). N₂ = 3 ist offen. Der kollineare Fall braucht die Reparatur der Teilerklassifikation, der nichtkollineare ist teilweise offen. N₂ = 2 und 1 sind offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Antigravity über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, zweiundsiebzigster Teil: Rohsteigungsbudget für (3,0,0,0,3,3,0) bei m = 11 (chatgpt-30)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-30-m11-rohsteigungen.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat): Übertragung des Rohsteigungsbudgets aus `erkundung/astra-lage-8/m10-fall1.md` auf das d = 0-Tupel bei m = 11.
  - Bei ε_C = 0 ist die Übertragung exakt: 42 Y-Stellen, rechter Ω-Kern der Dimension 22 − t, Überschuss 3t − 24, also 6, 3 und 0. Ausgeschlossen sind Verteilungen ab 19, 17 bzw. 15 Rohsteigungen für t = 10, 9, 8.
  - Bei ε_C = 1 ist die zusätzliche Dimension ein Stabilitätsdefekt des rechten Ω-Kerns, (30.8). Er erzeugt eine nichtinvariante Kette der Länge l ≥ 1, und der Überschuss steigt auf 3t − 24 + 3l.
  - Neu sind die Ausgabespanne gesättigter Gruppen und ein Überlappungsfilter (30.19)–(30.20): Zwei gesättigte Gruppen haben nicht denselben nichtnulligen Eingaberaum.
  - Laut Text ist kein Haushalt ausgeschlossen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-rohsteigungen.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: die Zählungen (30.1), (30.11), (30.12) und (30.21).
  - Nur gelesen: (30.2)–(30.10), (30.14)–(30.20) und (30.22).
- Fehler im Auftrag des Chats: Die Überschusshypothese 6, 3, 0 hatte ε_C = 1 nicht berücksichtigt.
- Die Stoppregel aus Teil 70 greift, weil kein Haushalt gefallen ist. Vorschlag des Chats: den d = 0-Typ (m = 10 Fall 1 und (3,0,0,0,3,3,0) bei m = 11) vorerst parken. Die Entscheidung liegt bei Justus.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 und (3,0,0,0,3,3,0) bei m = 11 offen. Beide sind vom Typ d = 0 mit kubischer Relation.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, dreiundsiebzigster Teil: Charakteristik 2, Reparatur der Teilerklassifikation bei N₂ = 3; README; Auftrag C31

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 463 (Antigravity, Gemini 4 Neon, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-5.md` und `antigravity-char2-r0-sieben-5-pruefung.py`. Das ist die Reparatur der in Teil 71 gefundenen Lücke.
  - Gradschranke in der „toten“ Variable: höchstens 2. Ein Teiler mit verschwindender Ableitung hat dort genau Grad 2.
  - Neue Teilertypen F₂, F₃ (diag₃) bzw. A und B (J₂ ⊕ J₁) mit Vielfachheit k − 2, die das jeweils andere Polynom nicht teilen.
  - Überschüsse für d = 0 bis 4. Die positiven Einzelfälle fallen über m₁(G), w₁(G), m₂(G) bei d = 4 und über die Reserven der Grundungleichung bei d = 3.
  - Satz 16 hat die Lücke laut Text nicht. Satz 16(3b) wird auf die neuen Typen erweitert.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben-5.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: Gradschranken, Klassifikation, alle Überschussformeln und Reserven, die Schnittmultiplizität in q₃, §1.3, §2.3 und §3.2.
  - Nur gelesen: der Schritt e′ → Z′ | M₂ im Fall ε_Z = 1.
  - Vom Chat selbst gelaufen: Skript mit Exitcode 0, SHA-256 stimmt mit dem PR überein.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 ausgeschlossen (Teil 67). N₂ = 3 kollinear ausgeschlossen, einmal gelesen. N₂ = 3 nichtkollinear: Restzweige aus `-4.md` §4.2 offen. N₂ = 2 und 1 offen.
- README (PR 462, auf Anweisung von Justus): Der Satz „Work in progress“ unter „Exploratory results“ ist ersetzt durch einen Stand vom 04.12.2026 zu m = 10 und 11, m = 15 und 16 sowie Charakteristik 2 für ⟨3,2,9⟩. Mit diesem PR ist der Satz zu N₂ = 3 an die Lesung angepasst: kollinear durch die Reparatur geschlossen, nichtkollinear teilweise offen.
- Auftrag C31 an ChatGPT (Prompt vom Chat): Kopplung des Überlappungsfilters (30.19)/(30.20) mit der gemischten Relationsmatrix aus C29 bei t = 8, ε_C = 0, zuerst im Spezialfall k_θ = 1, d_P = 1. Abbruch, wenn kein Haushalt fällt. Justus hat vor dem Parken des d = 0-Typs diese Runde gewünscht.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Antigravity und ChatGPT über die Abos von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`. README über PR 462 und einen Satz in diesem PR.

## 04.12.2026 · Erkundung außerhalb der Stufen, vierundsiebzigster Teil: Nullüberschuss bei t = 8 für (3,0,0,0,3,3,0), m = 11 (chatgpt-31)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-31-m11-nullueberschuss.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C31 aus Teil 73).
  - Laut Text ist der Spezialfall aus C30 §2.4 ausgeschlossen (14 Gruppen mit k_θ = 1, 21 Fasern mit d_P = 1), für alle fünf Haushalte mit t = 8, ε_C = 0.
  - Weg: Die Relationen zerfallen nach Komponenten des Steigungsgraphen, (31.4). Die Ω-Terme lassen sich je Komponente komprimieren, (31.7). Die allgemeine Schranke 150m′ ≤ 31r′ (Übergabe §7) verlangt dann mehr als zwölf Ω-Stellen.
  - Allgemein: exakte Kopplung (31.12) der gesättigten Gruppen an die volle Paarabbildung und Kompressionslänge 3m_C + (3/2)K_C, (31.14).
  - Fehlend: der Zwang (31.18) zu einer Komponente, die zu kurz ist. Die ungeteilte Komponente (K = 14, m = 11) hat Länge 54 = ⌈1650/31⌉, also kein Widerspruch.
  - Eine lokale Gegenrechnung über ℚ, (31.15)–(31.17), zeigt, dass eine zweidimensionale Faser die eindeutige Fortsetzung entlang einer Kante verliert.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-nullueberschuss.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: (31.5), (31.6), die Aufrundungen in §1.4, (31.14) und (31.15)–(31.17) mit exakter Arithmetik.
  - Nur gelesen: (31.1)–(31.4), die Zulässigkeit der Kompression sowie (31.8)–(31.13).
  - Anmerkung: Rein zahlenmäßig lässt die Kompression im allgemeinen Fall viele Zerlegungen zu.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen, der Spezialfall aus C30 §2.4 ausgeschlossen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, fünfundsiebzigster Teil: Charakteristik 2, N₂ = 3, nichtkollinearer Fall

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 466 (Antigravity, Gemini 4 Neon, high, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-6.md` und `antigravity-char2-r0-sieben-6-pruefung.py`. Der PR wurde vor der Lesung gemergt.
  - Hilfssatz 16a: Das Funktional φ_{p*}(w) = C_w(p*)² auf der zweidimensionalen Faser in p* gibt Q̃₃(p*) ≠ 0 und Φ̃₂^(v)(p*) = Φ̃₃^(v)(p*) = 0 für alle v ∈ U₀.
  - Satz 17: Der Proportionalitätszweig c₁M̃₁ + c₂M̃₂ ≡ 0 fällt, mit |S′| ≤ 8 bzw. 9.
  - §3: Die Grenzfälle 4 + 2 + 4 = 10 aus `-4.md` §4.2 fallen, weil p* eine Nullstelle verbraucht (9 < 10).
  - Satz 18: alle Zerlegungen G = gcd(M̃₁, M̃₂) mit d = 1 bis 4, einschließlich der Teilertypen aus `-5.md`.
  - Laut Text ist der nichtkollineare Fall von N₂ = 3 ausgeschlossen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-r0-sieben-6.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: Hilfssatz 16a, §2.1, Teile von §2.2, die Grenzfälle in §3, die Reserven in §4.1 (d = 3, 4) und §4.2 (d = 3 und ein Unterfall d = 4).
  - Nur gelesen: die Randfälle in §2.2(3) und §2.3, die Liste in §3.3 und mehrere Unterfälle in §4.
  - Vom Chat selbst gelaufen: Skript mit Exitcode 0, SHA-256 stimmt.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 ausgeschlossen (Teil 67). N₂ = 3 ausgeschlossen (Teile 73 und 75), einmal gelesen. N₂ = 2 und 1 offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Antigravity über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- README: Der Satz zur Charakteristik 2 nennt jetzt N₂ = 4 und 3 als ausgeschlossen (schriftlich, vom Chat gelesen), N₂ = 2 und 1 als offen.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`.

## 04.12.2026 · Erkundung außerhalb der Stufen, sechsundsiebzigster Teil: Komponentenbudget für (3,0,0,0,3,3,0), m = 11 (chatgpt-32)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-32-m11-komponenten.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C32).
  - Zählfilter je Steigungskomponente: (32.1) K gerade, m ≤ K < 2m. (32.2) 38m ≤ 31K. (32.5) Überlappung auf allen Teilmengen. (32.6) Gruppenrang.
  - Global: (32.4) 9 ≤ M ≤ 11.
  - Neun Verteilungen bleiben, drei ungeteilt und sechs geteilt. Für (3,4)+(3,4)+(4,6) gibt es ein Y-seitiges Modell.
  - m = 10 Fall 1: Die Kompression gilt nur für gesättigte Komponenten, mit der Korrektur ½ν_C, (32.7). Die ungeteilte Komponente ist nicht gesättigt. Kein neuer Ausschluss.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-komponenten.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: (32.1), (32.2), (32.4), die Aufzählung (Skript im Chat neu gelaufen, gleiche Ausgabe) und (32.7) in der Zählung.
  - Nur gelesen: (32.5), (32.6) und §3.
- Anmerkung des Chats: Die Kompression liefert ein Verfahren für ⟨3,2,m_C⟩. Damit greifen die bekannten exakten Ränge. (3,4)+(8,10) fällt, weil die Komponente (8,10) Länge 39 < 40 = R(⟨3,2,8⟩) hätte. Es bleiben acht Verteilungen. Ein zweites Modell hat das nicht gelesen.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): m = 10 Fall 1 offen. Bei m = 11 ist (3,0,0,0,3,3,0) offen. Im Nullüberschuss t = 8, ε_C = 0 bleiben acht Komponentenverteilungen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 5,83 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, siebenundsiebzigster Teil: Charakteristik 2, zweite Lesung von N₂ = 3 (chatgpt-33); Astra-Batch

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-33-char2-n2-drei-lesung.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C33): unabhängige zweite Lesung von `antigravity-char2-r0-sieben-4.md`, `-5.md` und `-6.md`.
  - Bestätigt: Hilfssatz 16a (A_i wirkt mit p*_i), Hilfssatz 14a, Teil 0, Satz 16 bedingt, die Tangentenrechnung in q₃, die Grenzfälle mit p* und alle elementaren Minima (eigenes Skript, Exitcode 0).
  - Gefunden:
    - (i) die Frobenius-Skalierung in Hilfssatz 14b und den Proportionalitätszweigen;
    - (ii) eine fehlende Geradenfamilie aX′ + bZ′ durch q₃ bei diag₃, (33.4), auch im Skript zu `-6.md`;
    - (iii) fehlende Teilerfremdheit vor Bézout in `-4.md` §2.1 und §3.1;
    - (iv) einen nicht behandelten binären Kubikzweig;
    - (v) die Buchführung mehrfacher Koordinatenseiten und der Reserve bei p*;
    - (vi) fehlende Teilerfremdheit bei den letzten Quotientenkurven in `-6.md` §4.1.
  - Zu jedem Befund gibt es eine lokale Reparatur. Laut Text trägt (33.4) keinen Überschuss.
  - Keine Freigabe der jetzigen Fassung.
  - Die Originalskripte konnte ChatGPT nicht ausführen. Die SHA-256 hat es unabhängig berechnet, und sie stimmen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-n2-drei-zweitlesung.md`.
  - Nachgerechnet: das Beispiel zu (33.4) mit seinen Schranken 3 und 2 sowie die Ersatzschranken 7, 10 und 7 in (iii).
  - Die Lesungen des Chats in den Teilen 73 und 75 haben (ii) und (iii) übersehen.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 ausgeschlossen (Teil 67). N₂ = 3: Es gibt eine schriftliche Herleitung, aber Lücken mit Reparaturvorschlägen. Bis zu einer zusammengeführten und gelesenen Fassung ist N₂ = 3 offen. N₂ = 2 und 1 offen.
- README: Der Satz zu N₂ = 3 ist entsprechend angepasst.
- Astra-Batch über die Bridge auf ausdrücklichen Wunsch von Justus: GPT 6.2 Astra, Reasoning high, Batch `openrouter:batch-1796393430-JewYi9eN5xG8PDzYi7zI`, abgegeben am 04.12.2026 um 15:10.
  - Gegenstand: der d = 0-Typ (m = 10 Fall 1, (3,0,0,0,3,3,0) bei m = 11).
  - Mitgeschickt: 11 Dateien mit 375.138 Zeichen (Übergabe, C15–C17, C22, C23, C29–C32, A8).
  - Ergebnis steht aus. Kosten folgen mit dem Ergebnis.
- Antigravity ist für einige Tage im Nutzungslimit. Die Arbeit läuft ohne Antigravity weiter, über Claude Code, Codex und ChatGPT.
- Verbrauch: keine Subagenten. Eine Fremdmodell-Anfrage über die Bridge (Astra-Batch, Kosten offen). ChatGPT über das Abo von Justus. Außerhalb der Stufen bisher 5,83 US-$ zuzüglich des Astra-Batchs.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`. README nur der Satz zu Charakteristik 2.

## 04.12.2026 · Erkundung außerhalb der Stufen, achtundsiebzigster Teil: Astra-Batch zum d = 0-Typ, Nullüberschuss bei m = 11

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md`: GPT 6.2 Astra über die Bridge, Batch `openrouter:batch-1796393430-JewYi9eN5xG8PDzYi7zI`, Reasoning high. Prompt vom Chat, Teil 77.
  - Tokens 127.879 + 22.349, Kosten 0,96 US-$.
  - Die Bridge hat die Antwort selbst gespeichert, mit ihrem Kopf.
- Inhalt (laut Text):
  - Im Nullüberschuss t = 8, ε_C = 0 von (3,0,0,0,3,3,0) bleibt nur die ungeteilte Verteilung (11,14).
  - Quotientenverfahren (A9.4): R(⟨3,2,11 − M⟩) ≤ 26 − 2M. Damit fällt M = 9, denn ⟨3,2,2⟩ bräuchte höchstens 8.
  - Gleichheitsanalyse bei M = 10, (A9.5)–(A9.7): Die Ω-Stellen zerfallen nach drei Ausgabegeraden, und die linken Formen jeder Gruppe hätten Rang eins statt zwei.
  - (3,4)+(8,10) fällt über R(⟨3,2,8⟩) = 40, übernommen aus Teil 76.
  - Für (11,14) nennt der Text eine hinreichende Aussage (A9.10): Ein explizit gebildeter Raum (A9.9) braucht mindestens zwölf zerlegbare Tensoren.
  - In (31.12)–(31.14), der Kompression C31 §1.3 und (32.4) findet Astra keinen Fehler.
- Lesung des Chats: `erkundung/astra-lage-9/pruefung-astra-m11-nullueberschuss.md`. In den nachgerechneten Teilen kein Fehler gefunden.
  - Nachgerechnet: (A9.3)–(A9.7), der Zerfall des Kerns nach Blöcken, ker C = S und die Zuordnung der Verteilungen.
  - Nur gelesen: die Bildgleichheit (A9.2) (Eingänge aus C29 und C31), die Kontrolle von (32.4) und §4.
  - Das Quotientenverfahren setzt die Sättigung aller Gruppen voraus. Für t = 9, 10, ε_C = 1 und m = 10 greift es nicht ohne Weiteres.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa):
  - m = 10 Fall 1 offen.
  - m = 11, (3,0,0,0,3,3,0): Im Nullüberschuss ist nur (11,14) offen. Die Zweige t = 9, 10 und ε_C = 1 sind offen.
- Verbrauch: keine Subagenten. Eine Fremdmodell-Anfrage über die Bridge, 0,96 US-$. Außerhalb der Stufen damit 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, neunundsiebzigster Teil: Charakteristik 2, zusammengeführte Fassung von N₂ = 3 (Claude Code)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 471 (Claude Code, Opus 5.5, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-7.md` und `claudecode-char2-r0-sieben-7-pruefung.py`. Das ist die zusammengeführte Fassung des Ausschlusses N₂ = 3, kollinear und nichtkollinear, mit den Befunden (i) bis (vi) aus chatgpt-33.
  - Laut Text schließt jeder Teilfall der Schlusstabelle (§15) unter den übernommenen Eingängen. Welche das sind, steht in §14: die Grundlagen aus A2/A3, die Ordnungstabelle, die Rechnung mit L_ν in q₃, die Ordnungen von K und N in Satz 17 und die Restriktionsrechnung im proportionalen Unterzweig der Geraden.
  - (i) Hergeleitet ist ℓ = c₂²ℓ₁ + c₁²ℓ₂. Das Skript findet Gegenbeispiele für die nicht quadrierte Form.
  - (ii) Eine vollständige Teilerliste mit Vollständigkeitsargument (§5), einschließlich der Geraden durch q₃ aus (33.4) und L = Z + sX mit s = 0.
  - (iii) Bézout nur auf Paare mit begründeter Teilerfremdheit.
  - (iv) Der binäre Kubikzweig gibt ≤ 9.
  - (v) Jede Komponente von G wird einmal gezählt, jede lokale Ordnung geht einmal ein.
  - (vi) Restfaktoren werden getrennt gezählt.
  - Abweichungen von chatgpt-33 (§12):
    - Im kollinearen Fall mit zwei aktiven Seiten ist die Zwischenzahl 4 (oder 2 über eine andere Vergleichskurve), nicht 3. Der Ausschluss bleibt.
    - Satz 17 mit D = Z′ schließt genau auf der Schwelle 8.
    - Ohne die Teilung durch eine Koordinatenseite, die S-Punkte trägt, käme der kollineare Diagonalfall bei d = 4 auf 11. Dieser Schritt steht jetzt als eigene Regel da.
    - Eine Gerade durch q₃, die Q₃ nicht teilt, hat im nichtkollinearen Fall die Schranke 4 − 2m_p.
  - Claude Code meldet eine weitere Lücke in A4 §2.1, Unterfall Y′ | L₃: Die Ordnungen dort sind falsch.
- Formale Kontrolle des Chats, keine inhaltliche Lesung:
  - Beide Dateien beginnen mit der Statuszeile. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor.
  - Nur neue Dateien in einem Ordner.
  - Skript im Chat mit `python3 -I -B` gelaufen, Exitcode 0, Laufzeit 0,3 s, Ausgabe „open … 0“ und „all checks passed“.
  - SHA-256 `c7abcf129e8c24c73e6349bc484c4a1e26f34a8680a9423ae6db9a7904cc3a15`, stimmt mit der Meldung überein.
  - Nur Standardbibliothek.
  - Der Commit-Betreff enthält „N₂“. Claude Code hat das selbst gemeldet und keinen Force-Push gemacht. Beim Mergen mit Squash lässt sich der Betreff ändern.
- Die Lesung übernimmt ein anderes Modell als der Autor, nämlich ChatGPT (Auftrag C35).
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 ausgeschlossen (Teil 67). N₂ = 3 hat eine zusammengeführte Fassung ohne Lesung, ist also bis zur Lesung offen. N₂ = 2 und 1 offen.
- Verbrauch: keine Subagenten des Chats, keine Fremdmodell-Anfrage über die Bridge. Claude Code über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, achtzigster Teil: zweite Lesung der Astra-Antwort und Reichweite des Quotientenverfahrens (chatgpt-34)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-34-m11-quotient.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C34).
  - Zweite Lesung von A9 §1–§3 ohne Fehler. Bestätigt sind die Raumgleichheit (A9.2), das Quotientenverfahren und der Gleichheitsfall M = 10, auch für Stellen mit c̄_ω = 0.
  - Neu: (34.13), der rechte Ω-Kern liegt in I_in² ohne Sättigung. Daraus folgt (34.17) I_col = I in allen Zweigen von (3,0,0,0,3,3,0) und bei m = 10 Fall 1.
  - Neu: Der Gleichheitsschluss bei t = 8, ε_C = 1 gilt ohne Sättigung, (34.16).
  - Kein ganzer Zweig fällt. Das fehlende Kriterium für allgemeine Ausgabeprojektionen ist (34.20).
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-quotient.md`.
  - Nachgerechnet: (34.14), (34.15), die Zahlen zu N − t ∈ {2, 3, 4}, die Dimensionsgleichheit in (34.16) und die Tabelle in §2.4.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa):
  - m = 11, (3,0,0,0,3,3,0): Im Nullüberschuss ist nur (11,14) offen. Der Ausschluss der übrigen acht Verteilungen ist zweimal gelesen, von Chat und ChatGPT, Autor ist Astra. Die Zweige t = 9, 10 und ε_C = 1 sind offen.
  - m = 10 Fall 1: offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, einundachtzigster Teil: Charakteristik 2, Lesung der zusammengeführten Fassung von N₂ = 3 (chatgpt-35)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Formfehler:** PR 471 wurde normal gemergt, nicht per Squash. Der Commit-Betreff auf `main` enthält deshalb „N₂“, entgegen der Regel „ohne Zahlen“. Claude Code hatte das vorab gemeldet. Ohne Force-Push lässt sich der Betreff nicht ändern. Inhaltlich hat das keine Folgen.
- **Neue Datei** `erkundung/steigung-150-31/quadratisch/chatgpt-35-char2-n2-drei-fassung.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C35). Sie ist eine Lesung von `claudecode-char2-r0-sieben-7.md` (A7).
  - Bestätigt: die Befunde (i) bis (vi) aus C33, soweit eingearbeitet; die Teilerliste; Hilfssatz 16a; die Sonderregeln T, E1 und E2; die Abweichungen in A7 §12.
  - Drei weitere Stellen, jede mit lokaler Reparatur:
    1. A7 §9.3(b): falsche Quartikordnungen, ersetzt durch (35.3)–(35.7) mit Höchstzahl 8.
    2. A7 §6.5: Im nichtkollinearen Jordan-Fall greift der Teilbarkeitsschluss für q₁p* nicht. Ersatzschranke (35.10) ist 3, die Maxima bleiben [8,8,7,8,9].
    3. Skript Teil E: Der maximale GCD-Grad fehlt. Mit ihm steigt diag D = Z′, c₂ = 0 auf 8, die Schwelle ist 9.
  - Empfehlung von C35: die Korrekturen einarbeiten und das Originalskript neu laufen lassen. ChatGPT konnte das Original nicht ausführen. Die SHA-256 stimmt.
- **Lesung des Chats:** `erkundung/steigung-150-31/quadratisch/pruefung-char2-n2-drei-fassung.md`.
  - Nachgerechnet: (35.3), (35.5), die Bézout-Zahlen in §1.2, der Fall c₁ = 0, (35.10) und das Polynombeispiel in §4.3.
- **Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa):**
  - N₂ = 4 ausgeschlossen (Teil 67).
  - N₂ = 3: zusammengeführte Fassung und zwei Lesungen liegen vor, drei lokale Korrekturen stehen aus. Bis dahin offen.
  - N₂ = 2 und 1 offen.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT läuft über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- **Nicht geändert:** `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` und `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, zweiundachtzigster Teil: Charakteristik 2, korrigierte Fassung von N₂ = 3 (Claude Code)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 475 (Claude Code, Opus 5.5, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-8.md` (A8) und `claudecode-char2-r0-sieben-8-pruefung.py`. Das ist A7 mit den drei Korrekturen aus chatgpt-35 §7, nämlich §9.3(b) nach (35.1)–(35.7), §6.5 mit (35.10) und Teil E mit dem maximalen GCD-Grad.
  - Laut Text hat Claude Code jede Korrektur selbst nachgerechnet und in das Originalskript eingebaut. Alle Maxima aus C35 Anhang A stimmen mit dem Lauf überein.
  - Abweichung von C35: Auch Jordan D = Y, c₁ = 0 steigt von 7 auf 8, wegen (35.10) bei h = 3, 4. Das bleibt unter der zulässigen Grenze.
  - Ohne Spielraum sind zwei Unterfälle von Satz 17: diag D = Z′, c₁c₂ ≠ 0 und diag D = Z′, c₂ = 0.
  - Übernommen, nicht neu hergeleitet: S′ ⊆ {Φ̃₂^(1) = 0} im nichtkollinearen Jordan-Fall (§14 Punkt 8).
- Formale Kontrolle des Chats, keine inhaltliche Lesung:
  - Beide Dateien beginnen mit der Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Es gibt nur neue Dateien in einem Ordner.
  - Das Skript lief im Chat mit `python3 -I -B`: Exitcode 0, 0,5 s, „D: 50 explicit bounds recomputed, 0 above their threshold“, „open … 0“, „all checks passed“.
  - SHA-256 `0158652f17e3989ee2d4db6bee20462fe0e81f693734812c09426d106f73ec3f`. Nur Standardbibliothek.
  - Der Commit-Betreff enthält das Zahlwort „sieben“, der PR-Titel nicht. Beim Mergen mit Squash lässt sich der Betreff ändern.
- Die Lesung der drei Änderungen übernimmt ein anderes Modell als der Autor, nämlich ChatGPT in einem frischen Fenster mit Positivliste (Auftrag C37).
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 ausgeschlossen. N₂ = 3: Die korrigierte Fassung A8 liegt vor, die Lesung der Änderungen steht aus. N₂ = 2 und 1 offen.
- Der Auftrag C36 an ChatGPT, nämlich (A9.10) für (11,14), läuft.
- Verbrauch: keine Subagenten des Chats, keine Fremdmodell-Anfrage über die Bridge. Claude Code und ChatGPT über die Abos von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 04.12.2026 · Erkundung außerhalb der Stufen, dreiundachtzigster Teil: Charakteristik 2, Lesung der Änderungen in A8 (chatgpt-37); Stand N₂ = 3

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Formfehler: PR 475 wurde normal gemergt, nicht per Squash. Der Commit-Betreff `Fassung Charakteristik zwei, Restzweig sieben: …` auf `main` enthält damit das Zahlwort „sieben“, entgegen der Regel „ohne Zahlen“. Ohne Force-Push lässt sich das nicht mehr ändern. Inhaltlich hat es keine Folgen.
- `erkundung/steigung-150-31/quadratisch/chatgpt-37-char2-n2-drei-aenderungen.md` (ChatGPT, GPT 6.2 Sol, frisches Fenster mit Positivliste, Prompt vom Chat, Auftrag C37): Lesung der Änderungen von `claudecode-char2-r0-sieben-8.md` (A8) gegenüber A7.
  - Nachgerechnet:
    - (35.1)–(35.7) mit Fall A 8, 4, 6, 3 und Fall B 8;
    - (35.10) mit dem Wert 3 auf q₁p*;
    - der maximale GCD-Grad in Teil E;
    - der Anstieg bei Jordan D = Y, c₁ = 0 von 7 auf 8. A8 hat damit gegenüber der Zusammenfassung von C35 recht; dessen Anhang enthielt den Wert bereits.
  - Ein exakter Textvergleich zeigt: Die Abschnitte außerhalb der Änderungsliste sind wörtlich gleich.
  - Die SHA-256 des Originalskripts stimmt. Die drei Korrekturen stehen im Quelltext. Den Originallauf konnte ChatGPT nicht ausführen.
  - Sprachliche Präzisierung in A8 §9.3(b), Absatz zum GCD: Z′ muss als gemeinsamer Faktor vorausgesetzt werden. Ein neuer Zahlenfall entsteht dadurch nicht.
  - Übernommen und nicht neu hergeleitet: S′ ⊆ {Φ̃₂^(1) = 0} (A8 §14 Punkt 8). Das ist dieselbe Gleichung (E2) aus `-4.md`, die für jedes v ∈ U₀ in der ganzen Kette verwendet wird.
- Den Originallauf hat der Chat gemacht (Teil 82): `claudecode-char2-r0-sieben-8-pruefung.py` mit Exitcode 0 und SHA-256 `0158652f…`. Damit ist der offene Punkt aus C37 §5 abgedeckt.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa):
  - N₂ = 4 ausgeschlossen (Teil 67).
  - N₂ = 3 ausgeschlossen. Es gibt eine zusammengeführte Fassung A8 mit Prüfskript (Autor Claude Code). Ein anderes Modell als der Autor hat sie dreimal gelesen: C33 zur alten Kette, C35 zu A7, C37 zu den Änderungen. Hinzu kommen die Lesungen des Chats.
  - N₂ = 2 und 1 offen.
- README: Der Satz zu Charakteristik 2 ist entsprechend angepasst.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`. README nur der Satz zu Charakteristik 2.

## 04.12.2026 · Erkundung außerhalb der Stufen, vierundachtzigster Teil: Charakteristik 2, Bauplan für N₂ = 2 (Claude Code)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 478 (Claude Code, Opus 5.5, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-n2-zwei-bauplan.md` und `.py`. Das ist ein Bauplan, kein Ausschluss.
  - N₁ = 13. Alle drei Normalformen sind zulässig, jordan₃ kommt neu dazu. Es gibt 23 Lagen von p* und q.
  - Die Polynome auf S sind das Netz M_x (Grad 6) und Φ_{u,x}, Φ_{w,x} (Grad 7).
  - Zahlenübersicht bei d = 0: Der Rand gegen die zulässige Höchstzahl liegt höchstens bei 0, meist zwischen −1 und −7. Die kollinearen Lagen und die mit Jordanpunkt in P₂ liegen am weitesten weg.
  - Einschätzung: Die Methode von A8 reicht voraussichtlich nicht. Kandidaten für einen Hebel: H1 (drei Kurven zugleich, Plücker-Relation), H2 (Ω-Kubiken aus Satz 11), H3 (Gegenstück zu Satz 13), H4 (Tangentenregel an Eigenpunkten in P₁), H5 (Ω-Seite).
  - Größe einer Ausarbeitung mit Hebel: etwa das Zwei- bis Dreifache von A8.
  - Dazu eine Prüfliste mit zehn Punkten aus den Fehlern der N₂ = 3-Kette.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-n2-zwei-bauplan.md`.
  - Nachgerechnet: die Faserzahlen, die Kernzahl 42 − 30 = 12 und die Zulässigkeit von jordan₃.
  - Das Skript lief im Chat mit Exitcode 0, die SHA-256 stimmt.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 und N₂ = 3 ausgeschlossen. N₂ = 2 offen, ohne Rand bei d = 0. N₂ = 1 offen.
- Verbrauch: keine Subagenten des Chats, keine Fremdmodell-Anfrage über die Bridge. Claude Code über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, fünfundachtzigster Teil: Charakteristik 2, Hebel für N₂ = 2 und N₂ = 1 (Claude Code)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 480 (Claude Code, Opus 5.5, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-hebel.md` und `.py`. Es ist eine Erkundung, kein Ausschluss.
  - Satz 11 (A3 §1.1) ist nachgerechnet und trägt. Offen ist, ob Ψ_{Ω,i} ≡ 0 oder Ψ_{Ω,1} ∥ Ψ_{Ω,2} sein kann.
  - Hebel H2: Die Leitteile von Ψ_{Ω,1} und Ψ_{Ω,2} in q sind B(a, b) und B(T′b, b). Dabei ist B eine alternierende Form auf dem zweidimensionalen Raum F³/⟨q⟩. Das Büschelelement Ψ₊ hat deshalb in q eine Ordnung mehr.
  - N₂ = 2, d = 0: Der Rand ist in jeder Lage mindestens +1. In den kollinearen Lagen gilt das nur im Zweig „L teilt das Büschel nicht“, sonst −1 bis −3. Bestes Paar ist M_q × Ψ₊.
  - Hebel H1: Die Plücker-Verknüpfung bringt keinen Gewinn. Die Ableitungsstruktur in p* hebt die beste Lage des Bauplans auf +1.
  - Tangentenregel H4: An jedem gewöhnlichen Eigenpunkt in P₁ gewinnt jedes Paar eine Einheit. In einem gewichteten Eigenpunkt J ist H4 offen.
  - N₂ = 1: Das Paar Ψ_{Ω,1} × Ψ_{Ω,2} gibt 12 gegen zulässige 14 − k. Der Rand ist +1 mit H4 und −1 ohne.
  - Einschätzung: Ein Abschluss ist möglich, aber nicht sicher. Die Ausarbeitung hätte für N₂ = 2 und N₂ = 1 zusammen etwa 1500 bis 2500 Zeilen.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-char2-hebel.md`.
  - Nachgerechnet: die alternierende Form, die Leitteile von Ψ_{Ω,1} und Ψ_{Ω,2}, die Kernzahlen 9, 10 und 12 sowie die Schnittzahlbegründung von H4.
  - Das Skript lief im Chat mit Exitcode 0, die SHA-256 stimmt.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa): N₂ = 4 und N₂ = 3 ausgeschlossen. N₂ = 2 und N₂ = 1 offen, mit positivem Rand bei d = 0 unter offenen Zweigen.
- Verbrauch: keine Subagenten des Chats, keine Fremdmodell-Anfrage über die Bridge. Claude Code über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, sechsundachtzigster Teil: Zwischenstand zu (A9.10) bei m = 11 (chatgpt-36)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-36-m11-a910.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C36). Justus hat den Auftrag nach etwa zehn Stunden Laufzeit abgebrochen. Die Datei ist der Zwischenbericht, den er danach angefordert hat.
  - Ergebnis: kein Gegenbeispiel zu (A9.10) und keine Herleitung.
  - Korrektur an der Vorbemerkung des Chats im Auftrag C36: dim 𝒟(U_H) ≤ 11 gilt nur im vollständigen Verfahren, (36.2), nicht unter den isolierten Voraussetzungen von (A9.10). Der Weg über den gewöhnlichen Rang zwölf ist deshalb zulässig.
  - Ansatz (36.4), nicht kontrolliert: 𝒟(U_H) = D_inv. Danach lägen die H-Paare schon im Raum der inversen Paare.
  - Ausdrücklich vermerkt: Exakte Rechnungen, die ChatGPT in seinen Arbeitsmeldungen erwähnt hatte, sind ohne Code und Ausgabe nicht belegt. Es gibt keinen numerischen Befund.
- Lesung des Chats: `erkundung/steigung-150-31/quadratisch/pruefung-m11-a910.md`. Die Vorbemerkung des Chats war zu stark, ChatGPT hat recht.
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa): Bei m = 11, (3,0,0,0,3,3,0), ist im Nullüberschuss nur (11,14) offen, Ziel (A9.10). Die Zweige t = 9, 10 und ε_C = 1 sind offen. m = 10 Fall 1 ist offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, siebenundachtzigster Teil: Charakteristik 2, Lesung des Hebels (chatgpt-38)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-38-char2-hebel-lesung.md` (ChatGPT, GPT 6.2 Sol, frisches Fenster mit Positivliste, Prompt vom Chat, Auftrag C38). Unabhängige Lesung von `claudecode-char2-r0-sieben-hebel.md`.
  - Nachgerechnet:
    - Satz 11 einschließlich Konstantenfreiheit, der Eingänge aus Satz 5 (mit A2 §2.2; Kodimension 19 − 7 per GF(2)-Rang für alle drei Normalformen), Korollar 5a und Satz 10(2);
    - ι_e, T′ als lineare Abbildung, (Q1)–(Q4), die alternierende Form B und die Leitteile;
    - H4 an gewöhnlichen Eigenpunkten in P₁;
    - die Kernzahlen 9, 10 und 12, die kollineare Diagonalzeile und eine Jordanzeile für N₂ = 1;
    - das Schnittzahllemma mit Gewicht (1,3).
  - Neu:
    - (38.11): Aus r_λ = 3 folgt det(a,b) ≠ 0. Der Koeffizientenvektor von Ψ₊ ist damit nie null.
    - (38.14): B₀ = 0 gilt genau dann, wenn T′ skalar ist. Bei nichtskalarem T′ ist Ψ₁ ≠ 0. Bei skalarem T′ haben beide Ψ_i die Zusatzordnung.
    - (38.18): Der kollineare Zweig „L teilt das Büschel“ ist äquivalent zu n_L T′ ∈ K n_L, also zur Invarianz einer dualen Faserrichtung unter T′.
  - Korrekturen an der Erkundung:
    - §1.3 nennt exakte Ordnungen, gesichert sind nur untere Schranken.
    - Die Aussage, im Zweig Ψ₊ ≡ 0 bleibe nur die Ordnung 2b(q), gilt nur bei nichtskalarem T′.
    - Der Rückfall auf Rand −1 gilt nur bei k = 0, sonst −2 bzw. −3.
    - Der Satz „keine weiteren erzwungenen Teilbarkeiten“ folgt aus der Skriptabfrage nicht.
  - Offen bleiben der Proportionalitätszweig bei N₂ = 1 sowie bei N₂ = 2 mit nichtskalarem T′, die Invarianz in (38.18), die Teilerfremdheit und H4 im Jordanpunkt.
  - Die beiden SHA-256 hat ChatGPT aus den GitHub-Bytes nachgerechnet, sie stimmen. Einen eigenen Originallauf hat es nicht gemacht. Den Originallauf hat der Chat in Teil 85 gemacht.
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa):
  - N₂ = 4 und N₂ = 3 sind ausgeschlossen.
  - N₂ = 2 und N₂ = 1 sind offen. Der Hebel ist zweimal gelesen (Chat, ChatGPT), Autor Claude Code. Die offenen Zweige sind genau benannt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. ChatGPT über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` und `ergebnisse/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, achtundachtzigster Teil: Rechnerische Erkundung von (A9.10) bei m = 11 (Claude Code)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 484 (Claude Code, Opus 5.5, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/claudecode-m11-a910-erkundung.md` und `.py`.
  - Konstruktion: Die Bedingung A_iU_H, B_iU_H ⊆ V ist gleichwertig damit, dass die zwölf Rang-eins-Tensoren κ^ω ⊗ u^ω höchstens acht Dimensionen aufspannen. Zufällige Daten erfüllen sie nie, zulässige Daten sind immer Sonderlagen. Elf Familien liefern zulässige Daten, vier Familien scheitern, jeweils mit Grund.
  - Prosa (§1.2):
    - (36.4) 𝒟(U_H) = D_inv gilt allgemein. Grund: L⁻¹(n_i x, 0) = τ_i(x) und L⁻¹(0, n_i x) = σ_i(x) sind explizit bekannt.
    - Aus der Bijektivität von 𝓛 folgt dim U_max ≤ 4. Die Unabhängigkeit der neun n_i u_l folgt dann von selbst.
    - Der Kern von Θ_i ist n_i U^(i), wenn n_i keine Nullkoordinate hat.
  - Messung über GF(2³¹ − 1) an 660 zulässigen Instanzen: dim 𝒟 ∈ {12, 15, 16}, nie ≤ 11. Bei dim U_max = 4 gilt genau 12.
  - Einschätzung: (A9.10) ist plausibel wahr, aber ohne Reserve. Zu leiten bleibt die rein lineare Aussage „dim D_inv ≥ 12 für alle zulässigen Daten“. Sie widerspräche (36.2), dim W_I ≤ 11. Damit entfiele (11,14) unter den Eingängen A9 und C34.
- Kontrolle des Chats:
  - Beide Dateien beginnen mit der Statuszeile. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor. PR-Titel und Commit-Betreff sind gleich und regelkonform.
  - Das Skript lief im Chat mit `python3 -I -B`, Exitcode 0. Die SHA-256 `bdad4c89…` stimmt. Die Ausgabe nennt die Verteilung {12: 240, 15: 120, 16: 300} und „dim ≤ 11: 0“.
  - Nachgerechnet:
    - die Koszul-Tripel 𝓛(τ_i(x)) = (n_i x, 0), 𝓛(σ_i(x)) = (0, n_i x);
    - die drei Gleichungen für Θ_j(n_i u);
    - die Injektivität von U_max³ → F¹² mit der Folge dim U_max ≤ 4.
  - Nur gelesen: die Familien in §1.3 und die Aussage ker Θ_i = n_i U^(i).
- Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 (Prosa):
  - m = 11, (3,0,0,0,3,3,0), Nullüberschuss: Nur (11,14) ist offen. Ziel ist jetzt die lineare Aussage dim D_inv ≥ 12.
  - Die Zweige t = 9, 10 und ε_C = 1 sind offen.
  - m = 10 Fall 1 ist offen.
- Parallel vergeben: der Auftrag an eine zweite Claude-Code-Sitzung zu den offenen Zweigen des Hebels in Charakteristik 2, außerdem ein Literaturabgleich zu ⟨3,2,m⟩ per Gemini Deep Research in der Gemini-App.
- Verbrauch: keine Subagenten des Chats, keine Fremdmodell-Anfrage über die Bridge. Claude Code läuft über das Abo von Justus. Außerhalb der Stufen weiterhin 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` und `ergebnisse/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, neunundachtzigster Teil: Charakteristik 2, offene Zweige des Hebels (Claude Code)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR 486 (Claude Code, zweite Sitzung, Opus 5.5, Prompt vom Chat): `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-zweige.md` und `.py`. Alle Ergebnisse gelten nur bei d = 0.
  - Teil 1: Die Korrekturen aus C38 sind als Liste übernommen.
  - Teil 2, Zweig (a), N₂ = 2: Drei weitere Quintiken verschwinden auf S und haben in q denselben Leitteil bis auf einen Faktor. Daraus entsteht ein Ersatzelement mit den Ordnungen von Ψ₊, außer in einem Restzweig D. D erfordert ein v mit `rep(Tv) = Σ[T²v]_k C_k(v)`. Dass es ein solches v nicht gibt, ist die fehlende Aussage (F2). Bis dahin liegt der Rand in D bei −1.
  - Teil 3, Zweig (b), kollineare Lagen: Durch Interpolation auf L gilt |S ∩ L| ≤ 1 immer. Außerhalb der Invarianz (38.18) ist S ∩ L leer. Der Rand ist in jeder kollinearen Lage mindestens +1, auch ohne Ausschluss von (38.18).
  - Teil 4, N₂ = 1: Der Proportionalitätszweig hängt ebenfalls an (F2). H4 überträgt sich auf den gewichteten Jordanpunkt, siehe (Z8). Mit (Z8) ist der Rand +2. (Z8) ist neu.
  - Alle Ränder setzen M_q ≢ 0 und Teilerfremdheit voraus. Beides ist offen.
- Kontrolle des Chats:
  - Beide Dateien beginnen mit der Statuszeile. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor. PR-Titel und Commit-Betreff sind gleich und regelkonform.
  - Das Skript lief im Chat mit `python3 -I -B`, Exitcode 0, „violations: 0“. Die SHA-256 `1cd572e9…` stimmt.
  - Nachgerechnet: §3.1 (i)–(v). Für v⁽²⁾ gilt (t + t_q)λ_kμ₀² = 0. Für v⁽¹⁾ folgt t_qδ²t² + (n_L a)²t + t_qγ² = 0, mit der Wurzel t_q und höchstens einer weiteren. Daraus folgt b_L ≤ 1, und S ∩ L ≠ ∅ erzwingt (38.18).
  - Nur gelesen: §2 (Quintikenfamilie, Ersatzelement, Zweig D) und §4.2 (Z8).
- Stand Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig r₀ = 7 (Prosa):
  - N₂ = 4 und N₂ = 3 ausgeschlossen.
  - N₂ = 2 und N₂ = 1 offen. Bei d = 0 ist der Rand überall positiv, außer im Zweig D, der an (F2) hängt. Offen sind außerdem M_q ≢ 0, die Teilerfremdheit und alle d > 0.
- Verbrauch: keine Subagenten des Chats, keine Fremdmodell-Anfrage über die Bridge. Claude Code über das Abo von Justus. Außerhalb der Stufen weiter 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` und `ergebnisse/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, neunzigster Teil: Literaturabgleich zu ⟨3,2,m⟩ (Gemini Deep Research)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/literatur/gemini-literatur-32m.pdf`: Gemini Deep Research in der Gemini-App, Prompt vom Chat, Bericht mit 24 Seiten, unverändert abgelegt. Dazu `erkundung/literatur/gemini-literatur-32m-notiz.md` (Notiz des Chats).
- Kern des Berichts (Stand 5. Dezember 2026):
  - Es ist kein Algorithmus für ⟨3,2,m⟩ unter 5m bekannt.
  - Die Vermutung von Hopcroft und Kerr für ⟨3,2,m⟩ ist bis m = 8 bestätigt (m = 7, 8 durch die Palomar-Einträge dieses Projekts, als unbegutachtet gekennzeichnet). Ab m = 9 ist sie offen, m = 9 ist der kleinste offene Fall.
  - Eine Steigung über 4,8 ist nicht bekannt.
  - Für ⟨p,2,n⟩ mit p ≥ 4 ist die Vermutung widerlegt, für p = 2 gezeigt (Shitov).
- Kontrolle des Chats: Eine Websuche bestätigt die Kernquellen (Yang, Tsyganov et al., Wang, D'Ambrosio). Einzelangaben sind nicht geprüft. In `lit/QUELLEN.md` fehlen mehrere Quellen; die Ergänzung bleibt den Stufen bzw. dem Palomar-Chat überlassen.
- Einordnung des Chats: Die Erkundungsergebnisse ohne Status mit Lean-Dateien, nämlich die Steigung 606/125 und R(⟨3,2,9⟩) = 45 in Charakteristik ≠ 2, wären nach diesem Bericht neu. Ihnen fehlt das Prüfverfahren nach Abschnitt 5.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Gemini über das Abo von Justus. Außerhalb der Stufen weiterhin 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, einundneunzigster Teil: Lesung C39 zur Zweig-Erkundung N₂ = 2 und 1, Nachprüfung der Literatur

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/quadratisch/chatgpt-39-char2-zweige-lesung.md`: Lesung durch ChatGPT im frischen Fenster mit Positivliste, anderes Modell als der Autor. Dazu `pruefung-char2-zweige-lesung.md` (Notiz des Chats).
  - Die Zweig-Datei trägt mit Präzisierungen.
  - Echte Lücke im allgemeinen Wortlaut von (Z8) bei höheren tatsächlichen Ordnungen. Repariert durch (Z8′) mit den garantierten Ordnungen 2r; das genügt für alle Tabellenzeilen.
  - Der Leitteil von Ψ₅ ist nicht gesichert und wird nicht benutzt.
  - (F2) gehört über den algebraischen Abschluss und ist hinreichend, nicht notwendig.
  - Die Ränder der beiden nachgerechneten Zeilen stimmen. Der Chat hat (39.11), das Gegenbeispiel zu (Z8) und die Zählung N₂ = 2 nachgerechnet.
  - Offen: (F2_K), M_q ≢ 0, Teilerfremdheit, d > 0.
- `erkundung/literatur/literatur-nachpruefung.md`: Nachprüfung der im Gemini-Bericht offenen Quellen.
  - Gesucht wurde in arXiv seit August 2026, im OpenAI-Preprint zum Exponenten, bei Landsberg, in DOI-Auflösungen und im aktuellen Palomar-Feed. Kein Treffer, der eine Projektaussage zu ⟨3,2,m⟩ vorwegnimmt oder ihr widerspricht.
  - Offen: der Volltext von Nazarov 2023 (endliche Körper, n×s mal s×m, Formel ungelesen) sowie ältere Palomar-Einträge und Quellen außerhalb von arXiv.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Außerhalb der Stufen weiterhin 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.
- Nachtrag am selben Tag: Das russische Original von Nazarov 2023 ist gelesen, aber wegen des Urheberrechts nicht abgelegt. Die Schranke für ⟨2,3,m⟩ über F_K lautet 4(1 + K⁻³)·m, also höchstens 4,5·m (über F₂). Damit ist dieser offene Punkt erledigt, ohne dass eine Projektaussage betroffen ist. Siehe `erkundung/literatur/literatur-nachpruefung.md`.

## 05.12.2026 · Erkundung außerhalb der Stufen, zweiundneunzigster Teil: Dimensionsschranke beim Tupel (PR 490), fehlende Aussage in gerader Charakteristik (PR 491)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **PR 490** (`claudecode-m11-dinv.md` und `.py`, Claude Code):
  - Herleitung von dim D_inv = 3u + rk ρ mit u = dim U_max.
  - Im Fall u = 4 gilt D_inv = Koszul-Raum mit genau 12 Dimensionen. Dieser Zweig von (11,14) entfällt unter den ungeprüften Eingängen A9, C34 und C36.
  - Im Fall u = 3 fehlt rk ρ ≥ 3.
  - Der Chat hat §§2–4 und §5.4 nachgerechnet und das Skript reproduziert: 712 Instanzen, bei u = 3 stets rk ρ ≥ 4. Lesenotiz: `pruefung-m11-dinv.md`.
- **PR 491** (`claudecode-char2-r0-sieben-f2.md` und `.py`, Claude Code):
  - (F2) ist offen. Nach dem Einzelvektor-Hilfssatz braucht ein Ausschluss den zweiten Vektor, |S| ≥ 11 oder Ω.
  - Skript reproduziert.
  - Einordnung des Chats mit C39 §5: Das schwächere Ziel V₊ ≠ 0 betrifft von vornherein das Paar v¹, v² und ist der bessere nächste Angriffspunkt. Lesenotiz: `pruefung-char2-f2.md`.
- Nächste Schritte:
  - Lesung von PR 490 durch ChatGPT im frischen Fenster samt Versuch zu rk ρ ≥ 3.
  - Auftrag an Claude Code zu V₊ ≠ 0 statt (F2).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage. Außerhalb der Stufen weiterhin 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, dreiundneunzigster Teil: Lesung C40 zur Dimensionsschranke beim Tupel, Vektorpaar in gerader Charakteristik (PR 494)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`chatgpt-40-m11-dinv-lesung.md`** (ChatGPT, frisches Fenster mit Positivliste, anderes Modell als der Autor):
  - Bestätigt §§2–4 und §5.1–5.4 der Herleitung zu D_inv. Der Fall u = 4 hat damit eine Lesung durch ein anderes Modell.
  - Neu ist, dass generisch U^(c) = U gilt. Dazu kommen die Identität (40.7), die in Charakteristik ≠ 2 den Rang 0 von ρ ausschließt, und der Ausschluss von Rang 0 auch in Charakteristik 2.
  - Offen bleibt rk ρ ≥ 3 bei u = 3, also der Ausschluss der Ränge 1 und 2.
  - Der Chat hat (40.1), (40.2) und (40.7) nachgerechnet. Nachtrag in `pruefung-m11-dinv.md`, mit dem Hinweis auf die Umformung Ψ = Id − N, tr N = 3.
- **PR 494** (`claudecode-char2-r0-sieben-vplus.md` und `.py`, Claude Code):
  - V₊ ≠ 0 über das Vektorpaar ist nicht ausgeschlossen. Die fehlende Aussage ist (V).
  - Bei Zufallspaaren und Modellen sind alle drei Fälle ausgeschlossen.
  - Skript reproduziert, die Nichtentartung in p* nachgerechnet. Lesenotiz: `pruefung-char2-vplus.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage. Außerhalb der Stufen weiterhin 6,79 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, vierundneunzigster Teil: Literaturrecherche außerhalb von arXiv, Restbilanz in gerader Charakteristik (PR 496), Aufträge an Astra und Gemini

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Literaturrecherche:** `erkundung/literatur/gemini-literatur-nicht-arxiv.pdf`, ein Bericht von Gemini Deep Research. Er durchsucht Palomar, GitHub, ResearchGate, Zenodo, HAL, russische und chinesische Zeitschriften, Konferenzbände und Tracker. Ergebnis: kein Fund, der eine Projektaussage zu ⟨3,2,m⟩ vorwegnimmt. Offen ist allein der Volltext von Burichenko 2025 (dm1857, 4×2n). Nachtrag in `literatur-nachpruefung.md`.
- **PR 496** (`claudecode-char2-restbilanz.md`, Claude Code) listet die offenen Aussagen für R(⟨3,2,9⟩) ≥ 45 in Charakteristik 2:
  - **Fall B**, Profil (3,1,0,0,0,4,1), ist unbearbeitet. Dafür braucht es einen neuen Gedanken.
  - **Zweig D** braucht die Aussage (V).
  - Groß nach Umfang ist die Teilerliste für d > 0. Mittel sind M_q und die Gesamtfassung.
  - **Lean:** Die Profilreduktion ist klein, für Fall A fehlt ein Satz von Bézout.
  - Einordnung des Chats: In Charakteristik ≠ 2 sterben beide Profile an der Zählung K52, die 2 ≠ 0 braucht. Die Frage nach einem Ersatz dafür in Charakteristik 2 hat den größten Hebel.
- **Aufträge an Fremdmodelle (Freigabe durch Justus):**
  - Astra (gpt-6.2-astra, xhigh, Batch) zu einem Ersatz für K52 in Charakteristik 2 bzw. zu Fall B. Kennung `openrouter:batch-1796467194-7jzEJBIueWoFCYlaPw6s`.
  - Astra zu rk ρ ≥ 3 bei u = 3 (m = 11). Kennung `openrouter:batch-1796467195-sDLtUKkcrhxAYD45ox9T`.
  - Gemini (gemini-4-neon, Batch) mit einer Zweitlesung von C40 §§4.1, 4.4, 4.5. Kennung `gemini:batches/68c0n6rbtzx2jjideejqm80rkl4rpek7z2xc`. Ein vorheriger Direktaufruf brach mit einer Zeitüberschreitung ab und wurde möglicherweise trotzdem berechnet.
  - Fable über die Claude Console, von Justus per Hand gestellt, zur selben Frage wie der erste Astra-Auftrag.
- **Verbrauch:** keine Subagenten, drei Fremdmodell-Aufträge über die Bridge plus ein abgebrochener. Die Kosten stehen erst mit den Ergebnissen fest.
- **Nicht geändert:** `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, fünfundneunzigster Teil: Gemini-Zweitlesung von C40, Antwort von Fable zum Ersatz für K52

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/steigung-150-31/quadratisch/gemini/gemini-c40-zweitlesung.md`** (gemini-4-neon, Batch, etwa 0,29 US-$):
  - C40 §4.1 und §4.4 korrekt und ohne Lücke, §4.5 korrekt bis (40.10).
  - Die Antwort brach an der Längengrenze ab. (40.11) und der Interpolationsschritt sind ungeprüft.
- **`erkundung/fable-char2/fable-char2-k52-antwort.md`** (Claude Fable 5.2 über die Claude Console, von Justus gestellt, Guthaben der Console):
  - Mit der zweiten Hasse-Ableitung gibt es eine Fassung von `moving_second_brent_range` ohne 2 ≠ 0. Damit gilt bei d = 0 s = 0, und Fall B (3,1,0,0,0,4,1) fällt.
  - Fall A fällt durch Zählung nicht, denn K52′ gilt dort mit Gleichheit.
  - Dazu kommt eine neue Fassung von Fall A ohne bewegten Rahmen.
  - Lesenotiz des Chats: `pruefung-fable-char2-k52.md`. (H2) ist nachgerechnet, die Stelle der 2 in T-42 bestätigt. Die Übersetzung (H2) → (H2′) ist offen.
- **Nächster Schritt:** eine Lean-Fassung von `moving_second_brent_range'` und `zero_d_s_eq_zero` im Erkundungsordner.
- **Verbrauch:** keine Subagenten, ein Fremdmodell-Batch (Gemini). Fable lief über die Console. Außerhalb der Stufen über OpenRouter weiterhin 6,79 US-$ zuzüglich der laufenden Astra-Batches.
- **Nicht geändert:** `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, sechsundneunzigster Teil: Lean-Paket zur Hasse-Ableitung (PR 499), Lesung C41

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **PR 499** (`erkundung/steigung-150-31/lean/paket-11/`, Claude Code): Lean-Umsetzung von Fables Ansatz, ohne `hTwo`, ohne `sorry`, Standardaxiome, Build mit der Toolchain des Projekts (Lean 4.36.0).
  - `moving_second_brent_range'`, `zero_d_brentQ` und `zero_d_s_eq_zero`.
  - Fall B ist ausgeschlossen, und für Länge 44 bleibt in jeder Charakteristik nur Profil A (`nine_short_profile_any`).
  - Bedingter Endsatz `rank_3_2_9_of_noCaseA`: 45 ≤ tensorRank K 3 2 9 unter `NoCaseA (RatFunc K)`.
  - Kurze Aussagenkontrolle des Chats ohne Befund. Ein eigener Build fehlt.
- **`erkundung/fable-char2/chatgpt-41-char2-hasse-lesung.md`** (ChatGPT, frisches Fenster mit Positivliste, erstes Nicht-Claude-Modell an dieser Strecke):
  - Die Konstruktion des Hasse-Paars trägt, ebenso (H2), (H2′), T-17′, die Folgen bei d = 0, die Profilreduktion, `NoCaseA` und die Rangbrücke.
  - Fables §4 trägt: die K₂(H)-Formel, κ = 1, J³₀ = Koszul-Bild ⊕ F·R, c₁²h₁₁ + c₂²h₂₂ = 0 und die Fassung über 𝒳 mit dim 𝒳 = 10.
  - Präzisierungen:
    - T-17′ zielt auf S ∩ Usp, nicht auf range brentU ∩ Usp, und T-18 ist nicht ersetzt.
    - Die Voraussetzung lautet `NoCaseA (RatFunc K)`, nicht `NoCaseA K`.
    - Der alte allgemeine Zeugenbeweis (T-42) braucht 2 ≠ 0 an zwei Stellen.
    - Die „Konstanz“ von J³₀, H und R gilt in den Eingabekoordinaten.
  - Offen bleibt Fall A.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Die Astra-Batches laufen noch.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, siebenundneunzigster Teil: Antwort von Fable zu rk ρ bei m = 11

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/fable-m11/fable-m11-rho-antwort.md`** (Claude Fable 5.2 über die Claude Console, von Justus gestellt):
  - rk ρ ≥ 3 bei u = 3 ist nicht hergeleitet.
  - Fable gibt eine zulässige Instanz mit u = 3, rk ρ = 3 und dim D_inv = 12 an. Die Schranke ist also scharf, und „stets ≥ 4“ war ein Stichprobeneffekt.
  - Dazu kommen eine Blockungleichung für dichte Stellenmengen, eine duale Beschreibung und die fehlende Aussage in drei Fassungen.
  - Die kleinste offene Teilaussage hat sechs Stellen, dim V = 4 und u = 1.
- **Kontrolle:** Der Chat hat die Instanz mit den Funktionen aus `claudecode-m11-dinv.py` nachgerechnet und (3, 12, 3) bestätigt (`pruefung-instanz.py`). Lesenotiz: `pruefung-fable-m11-rho.md`.
- **Fable zu Fall A in Charakteristik 2:** Der erste Lauf hat das Ausgabebudget von 128.000 Tokens mit Nachdenken verbraucht und keine Antwort geliefert. Kosten laut Console 6,16 US-$. Ein Folgeauftrag läuft.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Zwei Astra-Batches laufen noch.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, achtundneunzigster Teil: Antwort von Fable zu Fall A in Charakteristik 2

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/fable-char2/fable-char2-fallA-antwort.md`** (Claude Fable 5.2 über die Claude Console, Folgeauftrag im selben Verlauf, von Justus gestellt):
  - Der Ausschluss von Fall A gelingt nicht.
  - Fable gibt eine rahmenfreie Normalform (N1)–(N6) aller 44 Summanden an. Damit ist Fall A gleichwertig zu einem endlichen Rangsystem (S) mit Koeffizienten in GF(2), Fassung (A*).
  - `NoCaseA` für alle Körper der Charakteristik 2 ist damit gleichwertig zum Ziel selbst. Eine Suche über GF(2^k) könnte Fall A nur widerlegen.
  - Korrektur zu §4 der früheren Antwort: Für den Lean-Weg zu K₂(H) braucht es eine Variante `c_comb_injective'` mit Einträgen in J.
- **Kontrolle:** Der Chat hat dim 𝒦 = 17, dim 𝒳 = 10, h⁰(E(2)) = 17, h⁰(E(3)) = 27 und das Argument über endliche Körper nachgerechnet. Der Schritt zu GF(4) trägt nicht, ist aber für die Hauptlinie unerheblich. (N3), (N4) und die Gleichwertigkeit in §3 sind nicht nachgerechnet. Lesenotiz: `pruefung-fable-char2-fallA.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge. Zwei Astra-Batches laufen noch.
- **`erkundung/begleitchat-uebergabe.md`:** Übergabe des Begleitchats an den nächsten Chatverlauf mit Regeln, Stand, ausstehenden Batches und offenen Punkten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, neunundneunzigster Teil: Lesung C42 und Astra zu Charakteristik 2

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/fable-char2/chatgpt-42-fallA-lesung.md`** (ChatGPT, frisches Fenster, zweites Nicht-Claude-Modell an dieser Strecke):
  - (N3), (N4) und das Rangsystem (S) tragen. Fall A ist damit bestätigt gleichwertig zum Ziel.
  - Präzisierungen: Faktor λ_ω in (N5); die Rückrichtung nutzt die Untergrenze 44 von Yang; die Rangäquivalenz nutzt Rang 17 der projizierten Tensoren.
  - Fehler in der Operatorform: Verschiedene Lösungen der Eigenprobleme ergeben keine Basis. Gegenbeispiel über GF(2), vom Chat nachgerechnet.
  - In der kopierten Fassung fehlen die Inline-Formeln. Lesenotiz: `pruefung-chatgpt-42.md`.
- **`erkundung/astra-lage-10/openrouter/astra-char2-k52.md`** (GPT 6.2 Astra über die Bridge, Batch `openrouter:batch-1796467194-7jzEJBIueWoFCYlaPw6s`, Denkstufe xhigh, Prompt vom Chat, Teil 98):
  - Unabhängig derselbe Weg wie Fable §3 und Paket 11: zweite Hasse-Ableitung, w(ker u) ⊆ S ∩ U, bei d = 0 dann s = 0. Fall B ausgeschlossen, Fall A nicht.
  - Lücke in Fall A: Quelle der quadratischen Auswertung 18, Bild in S mit 17. Ein Kernplatz reicht.
  - Lesenotiz: `erkundung/astra-lage-10/pruefung-astra-char2-k52.md`.
- **Literatur:** Wu–Peng (arXiv 2612.00461) behandeln ein Hexagon-Verfahren für ⟨3,4,4⟩ und ⟨4,4,4⟩ über F₂, ohne Berührung mit ⟨3,2,m⟩.
- Verbrauch: keine Subagenten. Eine Astra-Anfrage abgeholt, die zweite (m = 11, rk ρ) läuft noch.
- **Aufträge zu Fall A** (von Justus gewünscht, parallel): Rechnersuche über GF(2^k) an Claude Code (`erkundung/char2-fallA/auftrag-suche.md`) und Schnittzahl-Argument an ChatGPT (`erkundung/char2-fallA/auftrag-schnittzahl.md`).
- Die Übergabedatei des Begleitchats kommt mit diesem Pull Request auf `main`; sie war nach dem Merge von #502 nur auf dem Zweig.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertster Teil: Lesung C42 mit Formeln

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/fable-char2/chatgpt-42-fallA-lesung.md`** durch die Fassung mit Formeln ersetzt (von Justus übergeben). Inhalt unverändert; der Hinweis auf fehlende Formeln in der Lesenotiz entfällt.
- **Charakteristik 2 allgemein:** Nach Durchsicht der Signaturen stammt jede Voraussetzung 2 ≠ 0 aus zwei Stellen (Division in `SlopeBrentMoving`, Diagonale der Kernschranke in `SlopeQuadratic`). Auftrag zur Bestandsaufnahme und Reserve-Tabelle an Claude Code: `erkundung/char2-allgemein/auftrag-bestandsaufnahme.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertunderster Teil: Bestandsaufnahme zu 2 ≠ 0

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/bestandsaufnahme.md`** und `reserve.py` (Claude Code, Opus, PR #505, Auftrag `auftrag-bestandsaufnahme.md`):
  - Drei Ursprünge der Voraussetzung 2 ≠ 0: W1 (Division in `SlopeBrentMoving`), W2 (Kernschranke in `SlopeQuadratic`, zwei Stellen), W3 (`eq_zero_of_quadratic_jet`, nur Steigung 2115/440).
  - Ohne 2 ≠ 0 erreichbar, wenn K52 durch `zero_d_s_eq_zero` (Paket 11) ersetzt wird: m = 12 und 13 sowie eins über Yang für m ≡ 4 (mod 5), m ≥ 14.
  - Für ⟨3,2,20⟩, eins über Yang bei m ≡ 0, 1 (mod 5) und die Steigung 606/125 fehlt eine Kernungleichung bei d ≥ 1 ohne 2 ≠ 0; mit Zusatz bis 3 würde sie reichen (Steigung dann mit additiver Konstante).
  - ⟨3,2,9⟩ hat keine Reserve und hängt allein an `NoCaseA`.
- Kontrolle: Der Chat hat `reserve.py` laufen lassen, Ausgabe wie im Bericht. Lesenotiz: `pruefung-bestandsaufnahme.md`.
- Verbrauch: eine Claude-Code-Sitzung, keine Fremdmodell-Anfrage.
- **`erkundung/char2-fallA/chatgpt-schnittzahl.md`** (ChatGPT, Auftrag `auftrag-schnittzahl.md`):
  - Die Zahl neun folgt nur aus der nicht hergeleiteten Schranke p ≥ 13; ein Zählbeispiel mit (n₁, n₂) = (1, 8) erfüllt die lokalen Bedingungen.
  - Die Bedingung über gemeinsame Kerne ist strikt schwächer als (S); die Porteous-Klasse ist null und beschränkt nichts.
  - Speziallage über GF(32): 16 Paare mit gemeinsamem Kern, höchstens sechs unabhängige Schnittzeugen. Fall A bleibt offen.
  - Kontrolle: Der Chat hat das Skript aus §4.4 laufen lassen, Ausgabe wie abgedruckt. Lesenotiz: `pruefung-chatgpt-schnittzahl.md`.
- **Aufträge** (von Justus freigegeben): Lean-Paket ohne 2 ≠ 0 für m = 12, 13 und eins über Yang bei m ≡ 4 (mod 5) an Claude Code (`erkundung/char2-allgemein/auftrag-lean-p11.md`); Kernungleichung ohne 2 ≠ 0 bei d ≥ 1 an ChatGPT (`erkundung/char2-allgemein/auftrag-kernungleichung.md`).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundzweiter Teil: Astra zu rk ρ bei m = 11

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/astra-lage-10/openrouter/astra-m11-rho.md`** (GPT 6.2 Astra über die Bridge, Batch `openrouter:batch-1796467195-sDLtUKkcrhxAYD45ox9T`, Denkstufe xhigh, Prompt vom Chat, Teil 98):
  - rk ρ ≥ 3 bei u = 3 gilt, wenn die zwölf Normalen auf einem glatten Kegelschnitt liegen, auch in Charakteristik 2.
  - Allgemein nur notwendige Relationen für rk ρ ≤ 2 über die Abbildung J_{c,d}; der Ausschluss bleibt offen.
  - Lesenotiz: `erkundung/astra-lage-10/pruefung-astra-m11-rho.md`.
- Auftrag für Rechnerkontrollen an Claude Code (von Justus gewünscht): `erkundung/astra-lage-10/auftrag-m11-kegelschnitt.md`.
- Verbrauch: keine Subagenten. Eine Astra-Anfrage abgeholt, keine neue gestellt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertunddritter Teil: Kernungleichung ohne 2 ≠ 0

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-kernungleichung.md`** (ChatGPT, Auftrag `auftrag-kernungleichung.md`):
  - Neuer oberer Dreieckszeuge ohne Faktor 2: W2a entfällt, Restverlust δ_T = dim D_*.
  - W1: σ ≤ d + p_λ mit dem Quotientenrang p_λ.
  - Weg ohne W2: s ≤ 3x + 2p_λ; schon p_λ = O(x) gäbe eine Steigung über Yang in jeder Charakteristik.
  - K ≤ 3 nicht erreicht; offen sind δ_T und p_λ.
- Kontrolle: Der Chat hat Identität (18) nachgerechnet. Lesenotiz: `pruefung-chatgpt-kernungleichung.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundvierter Teil: Paket 12 und Kontrollen zu m = 11

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 12** (Claude Code, Opus, PR #508, Auftrag `erkundung/char2-allgemein/auftrag-lean-p11.md`):
  - Lean-Sätze ohne 2 ≠ 0: 59 ≤ R(⟨3,2,12⟩), 64 ≤ R(⟨3,2,13⟩), 24m + 7 ≤ 5R(⟨3,2,m⟩) für m ≥ 14 mit m ≡ 4 (mod 5), über jedem Körper.
  - Weg über d = 0 und `zero_d_s_eq_zero` (Paket 11); Kernungleichung und K52 kommen nicht vor.
  - Lesenotiz: `erkundung/char2-allgemein/pruefung-paket-12.md`. Kein eigener Build des Chats.
- **Kontrollen zu m = 11** (Claude Code, Opus, PR #510, Auftrag `erkundung/astra-lage-10/auftrag-m11-kegelschnitt.md`):
  - Fables Instanz liegt nicht auf einem Kegelschnitt (elf von zwölf Normalen schon).
  - Keine Lage mit rk ρ ≤ 2 in 1490 Lagen über sechs Körpern; J_{c,d} als Kriterium grob.
  - Lesenotiz: `erkundung/astra-lage-10/pruefung-m11-kontrollen.md`.
- Auftrag zur Messung von p_λ und δ_T an Claude Code (von Justus gewünscht): `erkundung/char2-allgemein/auftrag-messung-p-delta.md`.
- Verbrauch: zwei Claude-Code-Sitzungen, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundfünfter Teil: Rechnersuche zu Fall A

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-fallA/suche-bericht.md`** und `suche/` (Claude Code, Opus, PR #512, Auftrag `auftrag-suche.md`):
  - Über GF(2) ist (A*) leer; „über GF(4) leer“ ist nicht nachvollzogen.
  - Suche über GF(4), GF(8), GF(16): kein Kandidat, Bestwert s = 19 von nötigen 27; Engpass die Kopplung der Ω-Summanden.
  - Zwei unabhängige Prüfer, Positivkontrollen bestanden.
  - Lesenotiz: `erkundung/char2-fallA/pruefung-suche.md`.
- Verbrauch: eine Claude-Code-Sitzung mit drei Blöcken, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundsechster Teil: p_λ, δ_T und Messung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-p-lambda.md`** (ChatGPT, Folgefrage im Fenster der Kernungleichung):
  - P(b₀²W_λ) ⊆ P(c_λK′) in Charakteristik 2; p_λ reduziert auf einen konstanten Transport q^tr.
  - δ_T ≤ 2v + b_E ≤ 2x + p_λ; s ≤ 4x + 2q^tr. Keine unbedingte Schranke.
- **`erkundung/char2-allgemein/messung-p-delta.md`** (Claude Code, Opus, PR #513, Auftrag `auftrag-messung-p-delta.md`):
  - 41 Zerlegungen mit d ≥ 1: p_λ = δ_T = 0, keine Prüfung verletzt; Daten entartet (s ≤ 1, K₂ = 0), Frage nicht entschieden.
  - Beobachtet: U ⊆ L₀ in allen Datensätzen mit d ≥ 1.
- Kontrolle des Chats: drei Schritte der ChatGPT-Antwort nachgerechnet. Lesenotiz: `pruefung-p-lambda-messung.md`.
- Verbrauch: eine Claude-Code-Sitzung, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundsiebter Teil: Kegelschnitt-Argument bei m = 11

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/astra-lage-10/chatgpt-m11-kegelschnitt.md`** (ChatGPT, neues Fenster, Erweiterung von Astras Kegelschnitt-Argument):
  - Bis zu zwei Normalen außerhalb eines glatten Kegelschnitts zulässig: rk ρ ≥ 3 bei u = 3, in jeder Charakteristik; erfasst Fables scharfe Instanz.
  - Sechs Stellen, u = 1: rk ρ ≥ 3 allgemein, damit Fables Teilaussage (2,1) und der Ausschluss des Kandidaten 6+6.
  - Allgemeiner Zwölf-Stellen-Fall offen; ab drei Ausnahmen trägt die lokale Elimination nicht.
- Kontrolle des Chats: §1, §2 und §3.2 nachgerechnet. Lesenotiz: `pruefung-chatgpt-m11-kegelschnitt.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundachter Teil: Ω-Quotient und Steigung 198/41

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-omega-defekt.md`** (ChatGPT, dritte Antwort im Fenster der Kernungleichung):
  - q_Ω ≤ g + d über jedem Körper, ohne FE; daraus p_λ ≤ g + d, s ≤ 4g + 8d und 198m ≤ 41R(⟨3,2,m⟩) für jeden Körper.
  - Gegenbeispiel (SC/FE über GF(4)(z), m = 1, r = 12) zu U ⊆ L₀ und F^Ω ⊆ K″; widerlegt die Vermutung aus Teil 106.
  - Kernungleichung mit K ≤ 3, ⟨3,2,20⟩ und 606/125 in jeder Charakteristik bleiben offen.
- Kontrolle des Chats: Hauptkette (5)–(12) und (26)–(27) nachgerechnet. Lesenotiz: `pruefung-chatgpt-omega-defekt.md`.
- Auftrag für den Lean-Bau an Claude Code (vom Chat vorbereitet, Start durch Justus): `erkundung/char2-allgemein/auftrag-lean-198-41.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundneunter Teil: Paket 13, Restprofile und Steigung 150/31

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 13** (Claude Code, Opus, PR #517, Auftrag `erkundung/char2-allgemein/auftrag-lean-198-41.md`):
  - Lean-Satz über jedem Körper: 198m ≤ 41·R(⟨3,2,m⟩); dazu q_Ω ≤ g + d, p_λ ≤ g + d, ε + σ ≤ 2g + 4d, s ≤ 4g + 8d.
  - `omega_projection_bound` mit `[Infinite K]`; der Hauptsatz braucht das nicht.
  - Der erste Commit-Betreff enthält ein Zahlwort; Merge per Squash mit dem PR-Titel empfohlen.
- **`erkundung/char2-allgemein/chatgpt-restprofile.md`** (ChatGPT, vierte Antwort im Fenster der Kernungleichung):
  - s ≤ 3g + 6d und die Steigung 150m ≤ 31R in jeder Charakteristik.
  - Eins über Yang für alle m ≥ 17 mit m ≡ 0, 1 (mod 5) in jeder Charakteristik; m = 21 über eine Lift- und Frobenius-Rechnung.
  - Offen: m = 15, 16 und kleinere m.
- Kontrolle des Chats: Schritte (13) bis (16) und die Arithmetik zu 150/31 nachgerechnet; §4 nicht. Lesenotiz: `pruefung-paket-13-restprofile.md`.
- Auftrag für den Lean-Bau (Paket 14) an Claude Code, vom Chat vorbereitet: `erkundung/char2-allgemein/auftrag-lean-150-31.md`.
- Verbrauch: eine Claude-Code-Sitzung, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 05.12.2026 · Erkundung außerhalb der Stufen, hundertundzehnter Teil: Defektterm in der Steigung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-defektterm.md`** (ChatGPT, neues Fenster): 198m + 15 ≤ 41R(⟨3,2,m⟩) für m ≥ 10 über jedem Körper, durch Behalten des Defektterms; gibt eins über Yang bei m = 25, 30, 31.
- Kontrolle des Chats: Rechnung nachvollzogen (6m ≤ 41x − 25v − 5g − 80e − 35h*, Fallunterscheidung s ≥ 2 mit K39b und s ≤ 1 mit x ≥ 4, dann 990m + 75 ≤ 205r). Dieselbe Rechnung mit s ≤ 3g + 6d ergibt 6m ≤ 31x − 15v − 5g − 60e − 25h* und daraus 150m + 9 ≤ 31R für m ≥ 10.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundelfter Teil: Fernschuss Spaltenlemma

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Von Justus gewünscht: eine Erkundung, ob sich R(⟨3,2,m⟩) = 5m für alle m über ein Spaltenlemma (R(m+1) ≥ R(m) + 5) oder eine Blockfassung angehen lässt. Auftrag an ChatGPT (neues Fenster): `erkundung/spaltenlemma/auftrag-chatgpt.md`.
- Einordnung des Chats: Die Defektbuchhaltung liefert bisher etwa x ≥ 0,19m; für 5m wäre x ≥ m nötig. Erwartung gering, Ziel ist, Querverbindungen zwischen Einzel- und Familienergebnissen zu finden.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundzwölfter Teil: Paket 14

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 14** (Claude Code, Opus, PR #521, Auftrag `erkundung/char2-allgemein/auftrag-lean-150-31.md`):
  - Lean-Sätze über jedem Körper: 150m ≤ 31·R(⟨3,2,m⟩) und 24m + 7 ≤ 5·R(⟨3,2,m⟩) für alle m ≥ 17 mit m ≡ 0, 1 (mod 5), einschließlich m = 21.
  - Zusammen mit Paket 12 und den Familien gilt eins über Yang damit in jeder Charakteristik für alle m ≥ 17 und für m = 12, 13, 14.
  - Kein Prosa-Schritt gescheitert; mehrere Schritte kommen mit weniger Voraussetzungen aus als die Prosa.
- Kontrolle des Chats: Aussagen und Fallunterscheidung nach 2 = 0 gesehen. Lesenotiz: `erkundung/char2-allgemein/pruefung-paket-14.md`.
- Verbrauch: eine Claude-Code-Sitzung, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertunddreizehnter Teil: Formal Papers von Google DeepMind

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Google DeepMind hat Anfang Dezember 2026 „Formal Papers“ veröffentlicht (KI-erzeugte Lean-4-Formalisierungen von rund 28 000 Arbeiten, Bibliothek PaperLib, unbewiesene Zitate als `@[megatheorem]`-Axiome).
- Auftrag an Antigravity (von Justus angeregt, Gemini 4 Neon, Reasoning hoch): Suche nach Formalisierungen der für uns maßgeblichen Arbeiten (Hopcroft–Kerr, Bläser, Yang, Tsyganov et al., Wang u. a.), deren Axiome, Notizen und Definitionen sowie möglicher Nutzen (Vorlage für ein Spaltenlemma). Datei: `erkundung/formal-papers/auftrag-antigravity.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundvierzehnter Teil: Spaltenlemma und Formal Papers

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/spaltenlemma/chatgpt-spaltenlemma.md`** (ChatGPT, Auftrag `auftrag-chatgpt.md`):
  - 3k ≤ R(m+k) − R(m) ≤ R(k) über jedem Körper; R = 5m für alle m ≥ 3 ist gleichwertig zu R ≥ 5m − o(m).
  - Direkte Extraktion einer Spalte löscht an den optimalen HK-Verfahren (m = 5, 8) über GF(2) höchstens vier Summanden; Rangungleichung davon unberührt.
  - Kleinster offener Test: R(⟨3,2,9⟩) ≥ 45.
- **`erkundung/formal-papers/bericht-antigravity.md`** (Antigravity, Gemini 4 Neon, PR #524, von Justus eröffnet): keine unserer Stützarbeiten in Formal Papers; PaperLib mit gleicher Toolchain und Lizenz Apache 2.0; mögliche Randwerkzeuge (Unterräume beschränkten Rangs, Kronecker-Normalform), keine Spaltenlemma-Vorlage.
- Kontrolle des Chats: Skript zur Löschzählung lokal ausgeführt, Ausgabe identisch; Gleichwertigkeit 5m − o(m) nachvollzogen. Lesenotizen: `erkundung/spaltenlemma/pruefung-chatgpt-spaltenlemma.md`, `erkundung/formal-papers/pruefung-bericht-antigravity.md`.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundfünfzehnter Teil: Restprofile bei m = 15, 16

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`** (ChatGPT, Fenster der Restprofile):
  - Vier von fünf Profilen fallen in jeder Charakteristik (A15, A16, B16 über Innenraum und kubische Unabhängigkeit, D16 über eine Koszul-Kernabrechnung).
  - Damit eins über Yang bei m = 15 in jeder Charakteristik (Prosa).
  - Offen: C16 = (4,0,1,0,0,7,3), auch in Charakteristik ≠ 2; Restzweige genau beschrieben.
- Kontrolle des Chats: Skript ausgeführt, Ausgabe identisch; Ausschlüsse A15/A16 und D16 nachvollzogen. Lesenotiz: `pruefung-restprofile-15-16.md`.
- Aufträge (von Justus gewünscht, laufen über Nacht): Gegenlesung von (10) und (16) an Antigravity (`auftrag-gegenlesung-15-16.md`), Lean-Paket 15 an Claude Code (`auftrag-lean-15-16.md`), Folgefrage zu C16 an ChatGPT (`auftrag-chatgpt-c16.md`), alle in `erkundung/char2-allgemein/`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundsechzehnter Teil: m = 15 in Lean, Gegenlesung, C16

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 15** (Claude Code, Opus, PR #528, Auftrag `erkundung/char2-allgemein/auftrag-lean-15-16.md`): Lean-Satz über jedem Körper R(⟨3,2,15⟩) ≥ 74 (eins über Yang); dazu (10), (7), die Ausschlüsse A15, A16, B16, D16 und die Rückführung von m = 16 auf das Profil C16. Die allgemeine Kernabrechnung (16) fehlt in Lean.
- **Gegenlesung** (Antigravity, Gemini 4 Neon, PR #527, Auftrag `auftrag-gegenlesung-15-16.md`): (7)–(17) der Vorarbeit tragen in jeder Charakteristik, mit exakter Kontrollrechnung.
- **`erkundung/char2-allgemein/chatgpt-c16.md`** (ChatGPT, Fenster der Restprofile): alle Restzweige von C16 fallen in jeder Charakteristik; damit in Prosa R(⟨3,2,16⟩) ≥ 79.
- Kontrolle des Chats: Aussagen von Paket 15 und Fallunterscheidung nach 2 = 0 gesehen; bei C16 Trägerlemma L1 und Gradientensatz nachvollzogen. Lesenotiz: `pruefung-paket-15-c16.md`.
- Aufträge, vom Chat vorbereitet: Lean-Paket 16 zu C16 und R(⟨3,2,16⟩) ≥ 79 (`auftrag-lean-c16.md`), Gegenlesung von `chatgpt-c16.md` durch Antigravity (`auftrag-gegenlesung-c16.md`).
- Verbrauch: eine Claude-Code-Sitzung, eine Antigravity-Sitzung, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundsiebzehnter Teil: Restprofile bei m = 9, 10, 11 und Gegenlesung C16

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Gegenlesung von `chatgpt-c16.md`** (Antigravity, Gemini 4 Neon, PR #530, Auftrag `auftrag-gegenlesung-c16.md`): alle Abschnitte tragen.
- **`erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`** (ChatGPT, Fenster der Restprofile):
  - Charakteristikfrei fallen C₁₀, D₁₁, F₁₁.
  - Offen: A₉ (Charakteristik 2, Fall A), A₁₀, A₁₁, E₁₁ in jeder Charakteristik; B₁₀, B₁₁, C₁₁ in Charakteristik 2.
  - A₉, A₁₀, A₁₁ bilden eine Familie (3,0,0,0,m−8,3,0) mit Diagonalkern höchstens eindimensional in Charakteristik 2.
- **`erkundung/char2-allgemein/chatgpt-defektterm-150-31.md`** (ChatGPT): 150m + 9 ≤ 31R für m ≥ 10 über jedem Körper.
- Kontrolle des Chats: Aufzählungsskript ausgeführt, Zählwerte identisch; (11) und die Defektrechnung nachvollzogen. Lesenotiz: `pruefung-restprofile-9-11-c16-gegenlesung.md`.
- Verbrauch: eine Antigravity-Sitzung, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundachtzehnter Teil: Radar und Methodentransfer

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/radar/radar-2026-12-06.md`** (ChatGPT, Wochenbericht): keine neue externe Untergrenze für ⟨3,2,m⟩; methodisch interessant das Starrheitsargument zu 3×3 über 𝔽₂. Lesenotiz: `erkundung/radar/pruefung-radar-2026-12-06.md` (dort auch Wu–Peng als vermutlicher Hexagon-Eintrag).
- Auftrag an Antigravity (von Justus angeregt, Gemini 4 Neon, Reasoning hoch): Teilschritte aus vier neueren Arbeiten auf die Restfälle A-Familie, E₁₁, B₁₀, B₁₁, C₁₁ abbilden. Datei: `erkundung/radar/auftrag-methodentransfer-antigravity.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.


## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundneunzehnter Teil: A-Familie

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`** (ChatGPT, Fenster der Restprofile): kein Ausschluss. Neu sind die einheitliche Präsentation, das Faserverbot für einzelne a-Punkte, ein Blocksystem ohne Ausgabevektoren und ohne einzelne Y-Summanden, die Quartik (31) für A₁₀ in Charakteristik 2, die Brücke (38) zu A₉ und die Kopplung (39) für A₁₁ mit ℓ-Rang eins.
- Kontrolle des Chats: beide Anhangsskripte ausgeführt, Ausgaben identisch; (36)–(39) nachvollzogen. Lesenotiz: `erkundung/char2-allgemein/pruefung-a-familie-9-11.md`.
- Auftrag an GPT 6.2 Astra, abgesprochen mit Justus als Rückfall nach ChatGPT: `erkundung/char2-allgemein/openrouter/auftrag-astra-a-familie.md`. Abgabe als Batch über die Bridge, Antwort folgt unter `openrouter/`.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundzwanzigster Teil: Paket 16, Zwischenstand

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 16** (Claude Code, Opus, PR #531, Folgeauftrag im selben Zweig): B ≠ 2 in beiden Zweigen in Lean; Budgets, Sättigung und Ratio-Invarianz; die Zweige §2.1, §2.3 und §2.4 sind unter Annahmen ausgeschlossen, die noch nicht hergeleitet sind. Der Hauptsatz für m = 16 fehlt. Lesenotiz: `erkundung/char2-allgemein/pruefung-paket-16-teil.md`.
- Nachtrag zu Teil 119: Der Astra-Batch zur A-Familie ging ohne ausdrückliche Freigabe von Justus für diese Anfrage hinaus. Justus will jede Anfrage über die Bridge einzeln freigeben.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundeinundzwanzigster Teil: Methodentransfer

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/radar/methodentransfer-antigravity.md`** (Antigravity, Gemini 4 Neon, PR #535): Die Sättigung des Split Flattening ist für die A-Familie exakt, liefert aber nur Fables (★) und keinen Widerspruch. Am höchsten eingeschätzt ist Tomars Gram-Form für E₁₁ mit Überschuss eins; mittel die Substitution m = 9 → 8 mit Schlupf 1 bei A₉.
- Kontrolle des Chats: an `hk45.json` Brent, Sättigung (54 = 6m) und alle Kreuzidentitäten über ℚ nachgerechnet. Lesenotiz: `erkundung/radar/pruefung-methodentransfer-antigravity.md`.
- Verbrauch: eine Antigravity-Sitzung, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundzweiundzwanzigster Teil: E₁₁, Substitution bei A₉, Astra zur A-Familie, Inhaltsverzeichnis und Lagebild

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md`** (ChatGPT): Alle Zweige von E₁₁ mit Δ_A = 1 führen in Prosa zum Widerspruch, ebenso Δ_A = 0. Offen bleibt Δ_A ≥ 2.
- **`erkundung/char2-allgemein/chatgpt-a9-substitutionspivot.md`** (ChatGPT): Die Substitutionsschranken bei A₉ sind korrekt, aber redundant zur Blocknormalform; kein Ausschluss.
- **`erkundung/char2-allgemein/openrouter/astra-a-familie.md`** (GPT 6.2 Astra, Batch aus Teil 119): Rangtest u_Ω ≤ m − 1; für A₉ in Charakteristik 2 ist vollständige Inzidenz ausgeschlossen; Gegenbeispiel zur Invarianz δ_H = 0 aus der Y-Struktur allein; der GF(7)-Kandidat für A₁₀ fällt.
- Kontrolle des Chats: Abzählskript zu E₁₁ ausgeführt, Ausgabe identisch; Spurschluss und (G3) nachvollzogen; Astras GF(7)-Rang (10) nachgerechnet. Lesenotiz: `erkundung/char2-allgemein/pruefung-a9-e11-astra.md`.
- Dokumentation: `erkundung/README.md` um die fehlenden Ordner ergänzt; neues Lagebild `erkundung/lage-n2m.md`; `erkundung/begleitchat-uebergabe.md` neu gefasst.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (die aus Teil 119, 0,67 US-$, jetzt abgeholt).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertunddreiundzwanzigster Teil: B₁₀ und B₁₁ bei Überschuss zwei

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md`** (ChatGPT): In Charakteristik 2 führen alle 24 Hilfstupel von B₁₀ und B₁₁ mit Δ_A = 2 in Prosa zum Widerspruch (Gram-Form vom Rang zwei, Ratio-Sättigung, Lift auf V₀). Bei E₁₁ mit Δ_A = 2 fallen 6 von 66 Hilfstupeln. Offen bleibt bei B₁₀ und B₁₁ Δ_A ≥ 3.
- Kontrolle des Chats: Abzählskript ausgeführt, Ausgabe zeichengleich; Formel (4) nachgerechnet. Lesenotiz: `erkundung/char2-allgemein/pruefung-b10-b11-gram.md`. Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundvierundzwanzigster Teil: Gegenlesung zu E₁₁ und Astras Rangtest

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/gegenlesung-e11-astra-antigravity.md`** (Antigravity, Gemini 4 Neon, Reasoning hoch; PR #539): Gegenlesung außerhalb von OpenAI. Nach Antigravity tragen alle vier Kontrollpunkte zu E₁₁ mit Δ_A = 1 und beide zu Astras Rangtest einschließlich des Inzidenzausschlusses bei A₉. Dazu Präzisierungen: dim 𝒟 = Δ_A allgemein, F̄ in (G24) wesentlich, rk(π₀|𝒱) = m ohne Spektraltest, ein fehlender Satz zur reduziblen Kubik bei drei kollinearen vierfach markierten Punkten.
- Kontrolle des Chats: alle drei Skripte ausgeführt, Ausgaben zeilengleich (bis auf eine angefügte Zeile `exitcode=0` im Bericht); dim 𝒟 = Δ_A, das Gegenbeispiel zu j_H = 3 und die Markierungsbilanz von Hand nachgerechnet. Lesenotiz: `erkundung/char2-allgemein/pruefung-gegenlesung-e11-astra.md`. Lagebild und Übergabe nachgeführt.
- Offen bleibt die Gegenlesung zu `chatgpt-b10-b11-deltaA-zwei-gram.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundfünfundzwanzigster Teil: A₉ bei u_Ω = 7, Zusammenbau von Paket 16, Aufträge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`** (ChatGPT): A₉ in Charakteristik 2 bei u_Ω = 7, unterschieden nach ρ = dim⟨k, Tk, Nk⟩. In Prosa fallen fünf Teilfälle (ρ = 1 mit einer defekten Geraden oder nur Ausnahmegeraden, ρ = 2 ohne reguläre defekte Gerade oder mit kollinearem K, ρ = 3 mit kollinearem K). Offen bleiben ρ = 1 mit t ≥ 2, ρ = 2 und ρ = 3 jeweils mit nicht kollinearem K. Lesenotiz: `erkundung/char2-allgemein/pruefung-a9-uomega7.md` (Kapazitätsschranken in §4.1, §4.2, §5.1, §5.2 nachgerechnet).
- **Paket 16** (Claude Code, PR #531): Nach dem Bericht kompiliert 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) für Körper mit 2 ≠ 0 ohne `sorry`, mit Challenge, Solution und Aussagen-Abgleich. Charakteristik 2 nicht begonnen. Lesenotiz: `erkundung/char2-allgemein/pruefung-paket-16-zusammenbau.md` (Dateien, Schlüsselwörter und Aussage des Hauptsatzes nachgesehen, kein eigener Build).
- Aufträge: `auftrag-gegenlesung-b10-a9-claude.md` (Claude Code, frische Sitzung, Gegenlesung beider ChatGPT-Texte zu B₁₀/B₁₁ und A₉) und `auftrag-fable-a9-rho3.md` (Fable über die Bridge, noch nicht abgeschickt).
- Lagebild und Übergabe nachgeführt; `ask_claude` als neues Werkzeug der Bridge vermerkt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundsechsundzwanzigster Teil: Gegenlesung zu B₁₀/B₁₁ und A₉, Fable-Lauf ohne Text

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/gegenlesung-b10-a9-claude.md`** (Claude Code, Opus 5.5, frische Sitzung; PR #544): Gegenlesung der beiden ChatGPT-Texte zu B₁₀/B₁₁ bei Δ_A = 2 und zu A₉ bei u_Ω = 7. Nach Claude Code tragen alle Kontrollpunkte, drei davon mit kleinen Korrekturen (Begründung der Sättigung bei Δ_A = 3, Formulierung „Fernpunkt“ mit Zusatz τ ≠ 0, „mindestens vier“). Präzisierung: Q ist nur bei ρ = 2 kein Y-Blockpunkt. Nebenbefund: Vier kollineare Zweierblöcke spannen in Charakteristik 2 nur sieben Dimensionen.
- Kontrolle des Chats: fünf Skripte ausgeführt, Ausgaben zeichengleich; τ ≠ 0 und eine Zeile der Tabelle zu (C16) von Hand nachgerechnet. Lesenotiz: `erkundung/char2-allgemein/pruefung-gegenlesung-b10-a9.md`.
- **Fable über die Bridge** (Auftrag `erkundung/char2-allgemein/auftrag-fable-a9-rho3.md`, freigegeben von Justus): Der Lauf endete mit `stop_reason: max_tokens`, 128.000 Ausgabe-Tokens nur Denken, kein Text, nichts abgelegt. Eine Fortsetzung über die Batch-ID wird im Bridge-Projekt geplant.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, Batch, rund 2,85 US-$ nach Schätzung der Bridge).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.
- Regelabweichung: Der Betreff des ersten Commits dieses Teils enthält ein Zahlwort. Ohne Force-Push lässt er sich nicht ändern; der PR-Titel ist korrigiert.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundsiebenundzwanzigster Teil: Aufträge an Astra, ChatGPT und Claude Code

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/char2-allgemein/auftrag-astra-a9-rho3.md`: Astra über Codex, A₉ bei u_Ω = 7 im Fall ρ = 3 mit nicht kollinearem K (dieselbe Frage wie der Fable-Lauf ohne Text).
- `erkundung/char2-allgemein/auftrag-chatgpt-a9-rho1-rho2.md`: ChatGPT, die Zweige ρ = 1 (t ≥ 2) und ρ = 2 (K nicht kollinear), dazu die Korrekturen aus der Gegenlesung von Claude Code und der fehlende Satz zur Kubik bei Astra.
- `erkundung/char2-allgemein/auftrag-lean-c16-char2.md`: Claude Code, Paket 16 in Charakteristik 2 bis zum Hauptsatz über jedem Körper.
- Aufträge:
  - `erkundung/char2-allgemein/auftrag-lean-c16-char2-abschluss.md`: Claude Code, Lean-Abschluss von Paket 16 mit den Korrekturen der Gegenlesung.
  - `erkundung/steigung-150-31/auftrag-chatgpt-definitionen-402-83.md`: ChatGPT, Definitionsabgleich der importierten Größen der Kette zu 402/83.
  - `erkundung/char2-allgemein/claude/auftrag-fable-querschnitt-9-11.md`: Fable in Claude Code, Strukturkarte der offenen Reste m = 9 bis 11 mit Lemma-Kandidaten und Transfertest zur Steigung.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundachtundzwanzigster Teil: Aufträge zur Steigung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/auftrag-claudecode-606-char2.md`: Claude Code soll jeden Schritt der Kette zu 606/125 finden, der durch 2 teilt, ihn mit den Werkzeugen für Charakteristik 2 ersetzen oder den Verlust beziffern und die beste Steigung über jedem Körper ausrechnen.
- `erkundung/steigung-150-31/auftrag-antigravity-rangschranke.md`: Antigravity (Gemini 4 Neon, Reasoning hoch) soll die Rangschranke (9) aus `astra-lage-3/antwort.md` für 2 ≠ 0 herleiten oder die kleinste offene Teilaussage benennen; daran hängt die bedingte Steigung 39/8.
- Übergabe nachgeführt. Über Stufe 13 entscheidet Justus nach Rückkehr der laufenden Aufträge.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundneunundzwanzigster Teil: A₉ bei u_Ω = 7, Zweige nach ρ

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-a9-rho1-rho2.md`** (ChatGPT): Korrekturen aus der Gegenlesung eingearbeitet, Prosa-Argument für den Rang sieben bei vier kollinearen Zweierblöcken, Kubiksatz bei Astra ergänzt. ρ = 1: Rangtest an den beiden Parametern, höchstens sieben reguläre defekte Geraden, t = 10 fällt. ρ = 2: d_K ≥ 6, Rangtest mit Ableitung. Beide Zweige offen.
- **`erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`** (GPT 6.2 Astra über Codex, PR #548): Quartiktest R_Φ ≤ 6, |K| ≥ 6, über GF(8) alle Neunpunkt-Systeme ausgeschlossen, Gegenrechnung über GF(16). ρ = 3 mit nicht kollinearem K offen.
- Kontrolle des Chats: drei Programme ausgeführt (darunter Astras C++), Ausgaben zeichengleich; (6), (13) und (I) von Hand nachgerechnet. Lesenotiz: `erkundung/char2-allgemein/pruefung-a9-rho.md`. Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertunddreißigster Teil: Paket 16 in Charakteristik 2, Auftrag an Fable zu A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 16 in Charakteristik 2** (Claude Code, PR #531, `SlopeSixteenCharTwo.lean`): die drei offenen Ungleichungen in Lean; Zweigliste bei B = 3 in jeder Charakteristik; Quadrat-Ebene (30) für ν = 0 über einen Gradientensatz; der Zweig w = 1, B = 3, R = 0, ν = 0 fällt. Offen: w = 0 (Prosa nur in `chatgpt-restprofile-15-16.md`), ν = 1, R = 1, Hauptsatz über jedem Körper. Lesenotiz: `erkundung/char2-allgemein/pruefung-paket-16-char2.md` (Datei, Prüfsumme, Schlüsselwörter und Sätze nachgesehen, kein eigener Build).
- **Auftrag an Fable:** `erkundung/char2-allgemein/auftrag-fable-a9-interpolation.md` enthält Prompt, Problemstellung und Auszüge der vier Quellen zu A₉ bei u_Ω = 7 in einer Datei, zum Einfügen in die Claude Console. Gesucht ist eine strukturelle Idee für das gekoppelte Interpolationsproblem.
- Auftrag `erkundung/char2-allgemein/auftrag-lean-c16-char2-rest.md` an Claude Code: Halbstetigkeit der Ränge, w = 0, ν = 1, R = 1 und Hauptsatz für m = 16 über jedem Körper.
- Aufträge: `erkundung/steigung-150-31/auftrag-lean-402-83.md` (Claude Code, Lean-Paket 17 für 402/83 nach ChatGPTs Bauplan) und `erkundung/char2-allgemein/auftrag-chatgpt-c16-char2-abschluss.md` (ChatGPT, geschlossene Prosa für w = 0 und den Y-Linien-Zweig).
- Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`: Gegenlesung der C16-Prosa durch eine zweite, frische Claude-Code-Sitzung.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundeinunddreißigster Teil: Steigung in Charakteristik 2

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`** (Claude Code, Opus 5.5; PR #551, mit `char2_lp.py` und `gf2k_check.py`): In der Kette zu 606/125 wird 2 ≠ 0 nur bei Q17/Q18 und L4 ⇒ Q19 gebraucht. Q19 ist charakteristikfrei ersetzbar, Q17/Q18 nicht (Verlust 2δ_T, Schranke (D)). Neues charakteristikfreies Lemma R43: s ≤ t + 3κ + 4ν. Mit R43 ergibt das exakte LP die Steigung 402/83 ≈ 4,8434 über jedem Körper. Befund zur Vorlage: Der Restkern des Dreieckszeugen ist nur bei T_E = 0 rein diagonal.
- Kontrolle des Chats: beide Skripte ausgeführt, Ausgaben zeichengleich; R43 von Hand nachgerechnet, kein Fehler gefunden. Die alte Abzählung für Charakteristik 2 mit der schwächeren δ_T-Schranke neu gerechnet: B₁₀, B₁₁, E₁₁ und die A-Familie unverändert, bei C₁₁ im ungünstigsten Fall 258 Tupel mehr. Lesenotiz: `erkundung/steigung-150-31/quadratisch/pruefung-claudecode-606-char2.md`.
- Aufträge: `erkundung/steigung-150-31/auftrag-lean-402-83.md` (Claude Code, Lean-Paket 17 für 402/83 nach ChatGPTs Bauplan) und `erkundung/char2-allgemein/auftrag-chatgpt-c16-char2-abschluss.md` (ChatGPT, geschlossene Prosa für w = 0 und den Y-Linien-Zweig).
- Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`: Gegenlesung der C16-Prosa durch eine zweite, frische Claude-Code-Sitzung.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundzweiunddreißigster Teil: Gegenlesung zu R43

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/auftrag-chatgpt-gegenlesung-r43.md`: ChatGPT liest R43, die Verlustschranke (D), den Befund zu §0 (4) der Restprofile, den Ersatz von Q19 und das LP aus `claudecode-606-char2.md` gegen.
- Aufträge:
  - `erkundung/char2-allgemein/auftrag-lean-c16-char2-abschluss.md`: Claude Code, Lean-Abschluss von Paket 16 mit den Korrekturen der Gegenlesung.
  - `erkundung/steigung-150-31/auftrag-chatgpt-definitionen-402-83.md`: ChatGPT, Definitionsabgleich der importierten Größen der Kette zu 402/83.
  - `erkundung/char2-allgemein/claude/auftrag-fable-querschnitt-9-11.md`: Fable in Claude Code, Strukturkarte der offenen Reste m = 9 bis 11 mit Lemma-Kandidaten und Transfertest zur Steigung.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertunddreiunddreißigster Teil: Fable über die Console ohne Text

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Fable über die Claude Console** (von Justus von Hand gestartet, Auftrag `erkundung/char2-allgemein/auftrag-fable-a9-interpolation.md`): Der Lauf verbrauchte 50.199 Eingabe- und 128.000 Ausgabe-Tokens, nur Denken, kein Text (1259 s).
- Ein Folgeauftrag, den der Begleitchat vorgeschlagen hatte, bat um einen Zwischenstand „auf Grundlage der bisherigen Überlegungen“. Er wurde in fünf Versuchen mit `stop_reason: refusal`, Kategorie `reasoning_extraction`, abgelehnt: Die Bitte, das interne Denken herauszuschreiben, verstößt gegen die Nutzungsbedingungen. Dazu kam ein kleiner Aufruf mit 2.220 Eingabe-Tokens ohne Ausgabe. Die Formulierung des Folgeauftrags war ein Fehler des Begleitchats; die Übergabe vermerkt jetzt, solche Folgeaufträge zu unterlassen.
- Kein Ergebnis zu A₉. Vorschlag des Begleitchats: A₉ ruht.
- Übergabe nachgeführt (Werkzeuge, Ausstehend).
- Verbrauch: keine Subagenten; Fremdmodell-Anfragen über die Console, nicht über die Bridge: ein Hauptlauf und sechs Folgeaufrufe. Geschätzte Kosten zum Standardpreis (8 bzw. 40 US-$ je Million Tokens, abgeleitet aus dem Batch-Preis der Bridge): Hauptlauf rund 5,52 US-$, fünf Ablehnungen zusammen rund 7,13 US-$, der kleine Aufruf rund 0,02 US-$, zusammen rund 12,67 US-$.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundvierunddreißigster Teil: Fables Antwort zu A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/claude/fable-a9-interpolation.md`** (Claude Fable, Console; im selben Verlauf wie Teil 133 nach dem neutralen Folgeauftrag „Liefere die Antwort“, Denkzeit 36 Sekunden): Der Relationenraum der zehn gepaarten Ω-Zeilen liefert für ρ = 1, 2, 3 zugleich: Rang der zehn Ω-Rahmen höchstens 5 (Satz A), einen globalen Tensor Υ, der T_P und N_P auf allen Y-Blöcken bindet (Satz B), und Σ_β δ_β ≥ 11 (Satz C); damit fällt der Fall mit 34 verschiedenen Eigenwerten β_t. Kein Zweig vollständig ausgeschlossen.
- Kontrolle des Chats: Lemma 1 im Fall dreier konkurrenter Geraden und Satz A (ohne den Viererfall) von Hand nachgerechnet, kein Fehler gefunden. Lesenotiz: `erkundung/char2-allgemein/claude/pruefung-fable-a9-interpolation.md`.
- Ein Versuch mit Fable in Claude Code wurde von Justus nach zwei Minuten abgebrochen; nichts abgelegt.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten; eine weitere Fremdmodell-Anfrage über die Console (Kosten bei Abfassung nicht bekannt).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundfünfunddreißigster Teil: Gegenlesung zu R43 und Steigung 402/83

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md`** (ChatGPT): R43 trägt charakteristikfrei; direkte Elimination (C1) gibt 402m ≤ 83·R_K(⟨3,2,m⟩) über jedem Körper. Claudes Einwand gegen den rein diagonalen Restkern trägt nicht: Im vollständigen Dreieckszeugen erzwingt f₀ = 0 schon y = 0; die alten Kappen der Restprofile gelten. Zusätzlich 1806/373 in Charakteristik 2 ohne R43. LP-Optima mit unabhängigem Zertifikatscheck bestätigt. Lean-Bauplan für 402/83.
- Kontrolle des Chats: Prüfskript ausgeführt, Ausgabe zeichengleich; Elimination zu (C1) und der Schritt y = 0 von Hand nachgerechnet. Lesenotiz: `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-gegenlesung-r43.md`.
- Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-gegenlesung-fable-a9.md`: ChatGPT liest Fables Sätze A bis C zu A₉ gegen, Satz C zuerst.
- Aufträge: `erkundung/steigung-150-31/auftrag-lean-402-83.md` (Claude Code, Lean-Paket 17 für 402/83 nach ChatGPTs Bauplan) und `erkundung/char2-allgemein/auftrag-chatgpt-c16-char2-abschluss.md` (ChatGPT, geschlossene Prosa für w = 0 und den Y-Linien-Zweig).
- Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`: Gegenlesung der C16-Prosa durch eine zweite, frische Claude-Code-Sitzung.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundsechsunddreißigster Teil: Paket 16 in Charakteristik 2, zweiter Auftrag

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Paket 16 in Charakteristik 2** (Claude Code, PR #531, Auftrag `auftrag-lean-c16-char2-rest.md`): Halbstetigkeit der Ränge und unendlich viele gute Richtungen in Lean; R = 1 (§5) fällt unter `FiberProp`; bei w = 1 bleibt nur der Y-Linien-Zweig ν = 1. Offen: w = 0 und ν = 1, damit kein Hauptsatz über jedem Körper. Befund: §4.2 von `chatgpt-c16.md` ist nicht in sich geschlossen. Lesenotiz: `erkundung/char2-allgemein/pruefung-paket-16-char2-rest.md` (Datei, Prüfsumme, Schlüsselwörter und Sätze nachgesehen, kein eigener Build).
- Aufträge: `erkundung/steigung-150-31/auftrag-lean-402-83.md` (Claude Code, Lean-Paket 17 für 402/83 nach ChatGPTs Bauplan) und `erkundung/char2-allgemein/auftrag-chatgpt-c16-char2-abschluss.md` (ChatGPT, geschlossene Prosa für w = 0 und den Y-Linien-Zweig).
- Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`: Gegenlesung der C16-Prosa durch eine zweite, frische Claude-Code-Sitzung.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundsiebenunddreißigster Teil: Rangschranke (9)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md`** (Antigravity, Gemini 4 Neon, Reasoning hoch; PR #555): (9) bleibt offen. Astra 3 nachgerechnet, kein Fehler. Bedingte Schranken: 73/15 im Stratum d_Ω = 1, 243/50 bei d_Ω = o(m), schwächere hinreichende Bedingung (9′). Erstes echtes Verfahren mit t_λ = 1 (⟨3,2,15⟩, Länge 151, über 𝔽₅). Kleinste offene Teilaussage auf eine endliche Rechnung reduziert. Abweichung: drei Websuchen nach der Hopcroft–Kerr-Formel.
- Kontrolle des Chats: beide Skripte ausgeführt, Ausgaben zeichengleich; Arithmetik von 73/15 nachgerechnet. Lesenotiz: `erkundung/steigung-150-31/quadratisch/pruefung-antigravity-rangschranke.md`.
- Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`: Gegenlesung der C16-Prosa durch eine zweite, frische Claude-Code-Sitzung.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundachtunddreißigster Teil: C16 in Charakteristik 2 geschlossen in Prosa, Gegenlesung zu Fable

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **`erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`** (ChatGPT): Beide Restzweige von C16 bei B = 3 in Charakteristik 2 in Prosa ausgeschlossen. w = 0 über L = 18, neu hergeleitete Diagonalsurjektivität und Normalformlemma; der Y-Linien-Zweig über die Abrechnung des Y-Anteils, ein Kongruenzlemma für alternierende Matrizen, (24), (33) und einen Rangwiderspruch. Mit Lean-Fahrplan. Lesenotiz: `erkundung/char2-allgemein/pruefung-c16-char2-abschluss.md`.
- **`erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md`** (ChatGPT): Fables Satz C trägt und wird verschärft (Σ δ_β = 11, m_β ≥ 3δ_β, höchstens zwölf Eigenwerte); Satz A trägt mit Normierungskorrektur, Satz B trägt. Kein Zweig von u_Ω = 7 geschlossen. Lesenotiz: `erkundung/char2-allgemein/claude/pruefung-chatgpt-gegenlesung-fable-a9.md`.
- Kontrolle des Chats: beide Skripte ausgeführt (das erste mit SymPy), Ausgaben zeichengleich; Zählung bei w = 0, Kongruenzlemma, (A30), (G5) und (G6) von Hand nachgerechnet.
- Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-c16-char2-claude.md`: Gegenlesung der C16-Prosa durch eine zweite, frische Claude-Code-Sitzung.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundneununddreißigster Teil: Lean-Paket 17, Steigung 402/83

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lean-Paket 17** (Claude Code, Opus 5.5, PR #559, `erkundung/steigung-150-31/lean/paket-17/`): `lower_bound_slope_402_83`, also 402·m ≤ 83·R_K(⟨3,2,m⟩) für jeden Körper K, ohne `sorry`, nur Standardaxiome, mit Challenge, Solution, Aussagen-Abgleich und Probe über ZMod 2 und ZMod 3. R43 als eigener Satz. Regelabweichung: zwei Commit-Betreffe mit Zahlwort bzw. Ziffern, im Bericht vermerkt.
- Kontrolle des Chats: Dateien, Prüfsumme, Schlüsselwörter, Aussage des Hauptsatzes und der Challenge nachgesehen, kein eigener Build. Lesenotiz: `erkundung/steigung-150-31/quadratisch/pruefung-paket-17.md`.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-17.md`: ChatGPT gleicht die Lean-Aussagen von Paket 17 gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertundvierzigster Teil: Abgleich von Paket 17 durch ChatGPT, C16-Gegenlesung durch Claude Code

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgleich Paket 17** (ChatGPT): `erkundung/steigung-150-31/quadratisch/chatgpt-abgleich-paket-17.md`. Hauptaussage, Voraussetzungen und Bericht nach ChatGPT übereinstimmend; Definitionen und Satz-für-Satz mit Abweichungen der Darstellung (κ als Bilddimension, Q19 nur äußere Ungleichung, linear fortgesetzte Paarinverse). Importierte Defekt-Definitionen früherer Pakete nicht in der Leseliste. Lesenotiz mit Handrechnung der Eliminationen: `pruefung-chatgpt-abgleich-paket-17.md`.
- **Gegenlesung der C16-Prosa in Charakteristik 2** (Claude Code, zweite Sitzung, PR #561, `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md`): kein Rechenfehler gefunden; Kontrollpunkt 4 (Normalformlemma, Übergang zum algebraischen Abschluss) und 7 (Lean-Liste) tragen mit Korrektur. Offen: ob der Lean-Satz zur kubischen Unabhängigkeit Vektoren aus I verlangt (Zweig w = 0). Nach Lesung des Chats gilt `sq_minors_independent` in `SlopeSixteen.lean` Z. 514 für die Koordinatenrichtungen, wie Claude Code vermutet; die kubische Frage ist für den Lean-Auftrag mitzunehmen.
- Aufträge:
  - `erkundung/char2-allgemein/auftrag-lean-c16-char2-abschluss.md`: Claude Code, Lean-Abschluss von Paket 16 mit den Korrekturen der Gegenlesung.
  - `erkundung/steigung-150-31/auftrag-chatgpt-definitionen-402-83.md`: ChatGPT, Definitionsabgleich der importierten Größen der Kette zu 402/83.
  - `erkundung/char2-allgemein/claude/auftrag-fable-querschnitt-9-11.md`: Fable in Claude Code, Strukturkarte der offenen Reste m = 9 bis 11 mit Lemma-Kandidaten und Transfertest zur Steigung.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hunderteinundvierzigster Teil: Definitionsabgleich zu 402/83, Lean-Rest von Paket 16, Querschnitt der Restfälle

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Definitionsabgleich zu 402/83** (ChatGPT): `erkundung/steigung-150-31/quadratisch/chatgpt-definitionen-402-83.md`. Rahmen, Defekte und Rangbrücke übereinstimmend; Räume (ψ nur auf H) und Richtungsgrößen (`GoodDirection` als Dominanz gegenüber den Koordinatenrichtungen) mit unschädlicher Abweichung. Lesenotiz mit Nachrechnung von DIM1/DIM2: `pruefung-chatgpt-definitionen-402-83.md`.
- **Lean-Rest von Paket 16** (Claude Code, Opus 5.5, PR #564, `paket-16/SlopeSixteenCharTwoClose.lean`): kein `sorry`, nur Standardaxiome. Erreicht:
  - kubische Unabhängigkeit liegt schon für jedes 0 ≠ h ∈ W vor;
  - Dreieckszeuge;
  - (A10) und der Ausschluss w = 0, R = 0, sowie (A11), beides unter der Voraussetzung H ⊆ WP₁;
  - (A18) bis (A22) und die erste Hälfte von (A23).

  Offen:
  - w = 0 ⇒ dim WP₁ = 7;
  - das Normalformlemma als Matrixsatz;
  - (A23) zweite Hälfte bis (A30).

  Kein Hauptsatz, keine Challenge.
- **Querschnitt m = 9 bis 11** (Fable in Claude Code, PR #565, `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md`, dazu zwei Einträge unter `versuche/`). Kein Rest geschlossen. Drei Lemma-Kandidaten:
  - K1, Diagonalkern;
  - K2, δ-Lemma, verkleinert alle positiven Reste geringfügig;
  - K3, Spektralbudget der A-Familie.

  Keiner ändert die Steigung. Nach Fables Rechnung (Gleitkomma, zurückgerundet) liegt die Ecke des Steigungsprogramms bei 402/83 bei u = 2d, ν = 0. Das ist für d = 1 genau die offene Schicht Δ_A = 4 von B₁₀, B₁₁ und E₁₁. Eine Schranke u ≤ d gäbe rechnerisch 228/47.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertzweiundvierzigster Teil: Aufträge zur Ecke der Steigung und zum Lean-Rest von Paket 16

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auftrag `erkundung/char2-allgemein/auftrag-lean-c16-char2-abschluss-2.md`: Claude Code, die drei Restlücken von Paket 16 (w = 0 ⇒ H ⊆ WP₁, Normalformlemma als Matrixsatz, Y-Linien-Zweig ab (A23)) und der Hauptsatz für m = 16 über jedem Körper.
- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-ecke-deltaA-vier.md`: ChatGPT liest Fables Transfertest gegen, liefert ein exaktes Zertifikat der Ecke bei 402/83 und versucht ein in d lineares Lemma gegen volle Ratio-Sättigung bei u = 2d, ν = 0, zuerst an der Schicht Δ_A = 4 von B₁₀, B₁₁, E₁₁.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertdreiundvierzigster Teil: Ecke der Steigung, linearer Schnitt und 1647/340

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **ChatGPT** (`erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`):
  - Fables Steigungsprogramm Zeile für Zeile belegt, Bezugswerte und Ecke bei 402/83 exakt bestätigt.
  - Schicht Δ_A = 4: B + R ≤ 3 nur für B₁₀/B₁₁, E₁₁ mit acht gesättigten Hilfstupeln.
  - K2 trägt.
  - Neuer linearer Schnitt (N0)/(N1) aus dem Paarraum 𝒟_S, daraus 1647m ≤ 340R_K(⟨3,2,m⟩) über jedem Körper, in Prosa, mit ganzzahligem Zertifikat. Die kleinen Profile schließt der Schnitt nicht.
- **Lesenotiz** `pruefung-chatgpt-ecke-deltaA-vier.md`:
  - beide Skripte nachgelaufen, Optimalwerte identisch, Duale nicht eindeutig;
  - Zertifikate (3) und (23) symbolisch bestätigt;
  - (10) bis (19) von Hand gelesen, kein Fehler gefunden.

  Offen: S-Wertigkeit im bewegten Rahmen, zweite gute Richtung, a″_S ≥ R.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertvierundvierzigster Teil: Aufträge zur Gegenlesung des linearen Schnitts und zu A₁₀ bei 2 ≠ 0

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auftrag `erkundung/steigung-150-31/auftrag-antigravity-gegenlesung-ecke.md`: Antigravity (Gemini 4 Neon, Reasoning hoch) liest ChatGPTs Schnitt (N0)/(N1) und die Steigung 1647/340 gegen, mit Schwerpunkt auf der S-Wertigkeit, den Hebekosten und der zweiten guten Richtung.
- Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-a10-ungerade.md`: ChatGPT zu A₁₀ bei 2 ≠ 0, dem letzten offenen Restprofil für m = 10 in Charakteristik ≠ 2; Bestandsaufnahme, Übertragung der A₉-Werkzeuge, Ausschlussversuch, sonst Reduktion und Rechenplan.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Protokoll 0.15 und Zeile B-038 nach dem Merge von `stufe12` (Schreibhand, im Auftrag des Orchestrators, in Git nachgesehen)

- **Protokoll 0.15:** Pull Request 570 (Zweig `claude/protokoll-steigung-hauptbaum`, Commit `4044697`, 18:57:41 UTC), angelegt aus einem Chat außerhalb des Projekts im Auftrag von Justus, gemergt von Justus als `2e0ed0e` (18:58:48 UTC). Laut Beschreibung des Pull Requests freigegeben von Justus am 06.12.2026 um 19:53 MEZ, im Wortlaut „Einverstanden, Wegdatei und Abhängigkeitsliste ja, Rest wie vorgeschlagen“.
- **Inhalt** (`git diff 4044697^ 4044697`): `PROTOKOLL.md` Version 0.15. Neu Abschnitt 3 „Stufe 13: Steigung 402/83 für ⟨3,2,m⟩ im Hauptbaum“ (Ziel `MatMulRank.rank_three_two_slope_402_83` in `lean/MatMulRank/ChallengeSlope40283.lean`, zeichengleiche Portierung von 19 Dateien aus `erkundung/` nach `lean/` mit Ausgangsstand `main` bei `42fbe80`, Wegdatei `lean/prosa/s13_steigung_weg.md`, Tor nach Runde 2 mit fünf Punkten, Aussagen-Abgleich durch einen Prüfer und GPT 6.2 Sol, Wegprüfung durch einen Prüfer und GPT 6.2 Astra, Schlusslauf mit Abhängigkeitsliste `lean/prosa/s13_abhaengigkeiten.md`, Sammelzweig `stufe13`). Abschnitt 2: Zeile 3×2×8 auf 40/40 mit B-038, neue Zeile 3×2×m. Stufenwechsel, Budgettabelle (Stufe 13: 5 Runden, je bis zu 4 Subagenten, höchstens 3 Fremdmodell-Anfragen), Abbruchregel 2, 11.1 und 11.4 um Stufe 13 ergänzt; 11.4 nennt jetzt auch Stufe 12 bei den Fertig-Kriterien (offener Punkt 31 in `STATUS.md`). `CLAUDE.md`: Regeln 2 und 3 und der Absatz zu den Grenzen des Orchestrators auf Stufe 13 gestellt.
- **Abschnitte 5 und 7 bytegleich** (sha256 des Abschnitts vor und nach `4044697`: Abschnitt 5 `0367b8496d5d1066…10fe`, Abschnitt 7 `c5aaba59d5e6b5cb…2bea`).
- **Zeile B-038:** `stufe12` liegt seit Pull Request 348 auf `main` (Merge `7cfdd4b6f9e7a10312355335fdc5286e8a255915`, gemergt von Justus am 01.12.2026, 04:52:40 UTC). Registerstand nach dem Logbuch (Einträge vom 02.12. und 03.12.2026): bei Palomar registriert als PALOMAR-2026-12-03-000032, Version 1, eingereicht von Justus aus Commit `f67037c`. Nachgeführt in `pruefvermerke/README.md` und in der Tabelle von `STATUS.md`. Kein Statuswechsel.
- **`STATUS.md`:** Stand-Zeile zu Protokoll 0.15 ergänzt, die Zeile zu 0.14 als „Protokoll davor“ belassen.
- Nicht nachgeführt, weil nicht Gegenstand des Auftrags: die Zeile zu B-037 in der Tabelle von `STATUS.md` und in `pruefvermerke/README.md` nennt noch „bei keinem Register eingereicht“, laut Logbuch (03.12.2026) ist B-037 als PALOMAR-2026-12-03-000060 registriert.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.

## 06.12.2026 · Start Stufe 13 (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **Startnachricht von Justus** (Projektchat, 06.12.2026, 19:00:31 UTC), im Wortlaut:

  > Startnachricht Stufe 13. Protokoll 0.15 liegt auf main (Pull Request 570, Merge 2e0ed0e). Lies PROTOKOLL.md, CLAUDE.md, STATUS.md und LOG.md neu und bestätige mir die Version.
  >
  > Vor Runde 1 bitte nachführen:
  > - den Logbuch-Eintrag und die Stand-Zeile in STATUS.md zu Protokoll 0.15 (fehlen beide noch)
  > - die Zeile zu B-038 in pruefvermerke/README.md und in der Tabelle von STATUS.md: liegt seit Pull Request 348 auf main (Merge 7cfdd4b, 01.12.2026), Registerstand nach dem Logbuch
  >
  > Dann Stufe 13 nach Abschnitt 3:
  > - Sammelzweig stufe13 aus main anlegen und in die Workflows aufnehmen. Workflow-Änderungen gehen an stufe13, nicht an main.
  > - Im Start-Eintrag die SHA-256-Summen der 19 Quelldateien festhalten und gegen den Stand von main bei 42fbe80 vergleichen. Weicht eine Datei ab, halte an und frag mich.
  > - Runde 1 und 2 nur die fünf Punkte des Tors. Die Portierung ist zeichengleich; nichts wird gekürzt, umbenannt oder überarbeitet.
  > - lean/ auf main und alles unter erkundung/ bleiben unverändert. Pull Requests der laufenden Erkundung sind nicht deine Sache.
  >
  > Was nicht als gegeben gilt: alles unter erkundung/, auch die Lean-Dateien der Kette, die Paketberichte und die Prosa. Die Abgleiche durch ChatGPT, die Lesenotizen pruefung-*.md, die Paketberichte und erkundung/lage-n2m.md stehen auf keiner Positivliste.
  >
  > Fremdmodelle: Die drei Anfragen aus Abschnitt 3 sind mit dem Protokoll freigegeben (eine an Astra für die Wegprüfung, bis zu zwei an Sol für den Aussagen-Abgleich, die zweite nur bei geänderter Aussagen-Datei). Mehr nicht.
  >
  > Kein README, keine Ergebnisseite, keine Einreichung. Der Merge von stufe13 nach main wartet auf meine Freigabe. Am Tor und am Ende bitte Bericht mit Verbrauch.

- **Version:** `PROTOKOLL.md` und `CLAUDE.md` auf `main` bei `2e0ed0e` gelesen: Version 0.15 (Stand 06.12.2026).
- **Vor Runde 1:** Logbuch-Eintrag und Stand-Zeile zu Protokoll 0.15 und Zeile B-038 nachgeführt (Eintrag davor; Pull Request 571, Commit `5ed9f5e`, Merge `c01a840507654322e807096574365194a5b3e312`, 19:02:54 UTC).
- **SHA-256 der 19 Quelldateien** (Pfade unter `erkundung/`, Ziel unter `lean/` nach Abschnitt 3), berechnet mit `git show <commit>:<pfad> | sha256sum` bei `42fbe80` (`42fbe80c8a221aca6e45e106439f3fe9727f681a`, Ausgangsstand nach Abschnitt 3), bei `2e0ed0e` (Merge von Protokoll 0.15), bei `c01a840` (`main` beim Anlegen des Sammelzweigs) und bei `63fc0bd` (`stufe13` nach Aufnahme in die Workflows):

| Nr. | Quelle | Ziel | SHA-256 bei `42fbe80` | Vergleich |
|---|---|---|---|---|
| 1 | `steigung-bauplan/paket-a/SlopePolynomial.lean` | `YangBounds/SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` | gleich |
| 2 | `steigung-bauplan/paket-b/SlopeFrame.lean` | `YangBounds/SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` | gleich |
| 3 | `steigung-bauplan/paket-d/SlopeErrorSpace.lean` | `YangBounds/SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` | gleich |
| 4 | `steigung-bauplan/paket-e/SlopeMovingRelations1.lean` | `YangBounds/SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` | gleich |
| 5 | `steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` | `YangBounds/SlopeDimensions.lean` | `8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8` | gleich |
| 6 | `steigung-150-31/lean/paket-1/SlopeBrentFixed.lean` | `YangBounds/SlopeBrentFixed.lean` | `d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b` | gleich |
| 7 | `steigung-150-31/lean/paket-2/SlopeBrentMoving.lean` | `YangBounds/SlopeBrentMoving.lean` | `a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66` | gleich |
| 8 | `steigung-150-31/lean/paket-3/SlopeQuadratic.lean` | `YangBounds/SlopeQuadratic.lean` | `018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001` | gleich |
| 9 | `steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean` | `YangBounds/SlopeQuadraticBound.lean` | `58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a` | gleich |
| 10 | `steigung-150-31/lean/paket-5/SlopeGrowth.lean` | `YangBounds/SlopeGrowth.lean` | `879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe` | gleich |
| 11 | `steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean` | `YangBounds/SlopeGrowthTwo.lean` | `67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042` | gleich |
| 12 | `steigung-150-31/lean/paket-6/SlopeFiberK52.lean` | `YangBounds/SlopeFiberK52.lean` | `9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c` | gleich |
| 13 | `steigung-150-31/lean/paket-11/SlopeHasse.lean` | `YangBounds/SlopeHasse.lean` | `70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f` | gleich |
| 14 | `steigung-150-31/lean/paket-13/SlopeOmega.lean` | `YangBounds/SlopeOmega.lean` | `a99df51d1cb15d8514f294f3433046e2062ff2a68843aedfc3c3201e35b65137` | gleich |
| 15 | `steigung-150-31/lean/paket-14/SlopeRestProfiles.lean` | `YangBounds/SlopeRestProfiles.lean` | `e473a55dfe98876df401e442fac30067ffe99a14e203f731f6589d3b5123c7f5` | gleich |
| 16 | `steigung-150-31/lean/paket-14/SlopeTwentyOne.lean` | `YangBounds/SlopeTwentyOne.lean` | `d148b252cb29e399145639c19c4cd0d42b3b2c1749f90a2ac7bad24e87d164a8` | gleich |
| 17 | `steigung-150-31/lean/paket-17/SlopeKappa.lean` | `YangBounds/SlopeKappa.lean` | `271e43771eef44f810489b137d19cd4703b7518cbab56eb93d2e1d7af5d546ec` | gleich |
| 18 | `steigung-150-31/lean/paket-17/ChallengeSlope40283.lean` | `MatMulRank/ChallengeSlope40283.lean` | `ed0adda2f33dad8216f2ed6f236bb2674fe2e24c53cd4494846ccd1021237d9f` | gleich |
| 19 | `steigung-150-31/lean/paket-17/SolutionSlope40283.lean` | `MatMulRank/SolutionSlope40283.lean` | `9c01c160a762dc48faa650368f3bc334fb274721b670c62bb7e05ead7fc3f98f` | gleich |

- **Ergebnis des Vergleichs:** Alle 19 Summen sind bei `2e0ed0e`, `c01a840` und `63fc0bd` gleich denen bei `42fbe80`. Keine Abweichung, kein Anhalten. `git diff 42fbe80 c01a840` zeigt unter `erkundung/steigung-bauplan/`, `erkundung/steigung-150-31/lean/` und `lean/` keine Änderung.
- **Sammelzweig `stufe13`** aus `main` bei `c01a840` angelegt (Schreibhand, per `git push`, 19:03 UTC). Aufnahme in die Workflows: Pull Request 572 an `stufe13` (Commit `f6f8948`; `stufe13` in den Push-Zweigen von `lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml` und `comparator.yml`, eine Kommentarzeile in `zweitlauf.yml`), Merge `63fc0bd9db054c7058e31c79dd55090a9f61f467`, 19:03:32 UTC. Auf `main` ändert sich an den Workflows nichts.
- **Läufe auf `63fc0bd`** (Push, 19:03:35 UTC): Bau 47689045778, Zweitlauf 47689045710, Zweitlauf B-016 47689045780, Comparator 47689045890; liefen beim Eintrag noch.
- **Vorgaben von Justus zur Stufe** (aus der Startnachricht oben): Runde 1 und 2 nur die fünf Punkte des Tors; zeichengleiche Portierung, nichts gekürzt, umbenannt oder überarbeitet; `lean/` auf `main` und alles unter `erkundung/` unverändert, Pull Requests der laufenden Erkundung nicht Sache der Stufe; nichts unter `erkundung/` gilt als gegeben, die Abgleiche durch ChatGPT, die Lesenotizen `pruefung-*.md`, die Paketberichte und `erkundung/lage-n2m.md` stehen auf keiner Positivliste; höchstens drei Fremdmodell-Anfragen (eine an Astra für die Wegprüfung, bis zu zwei an Sol für den Aussagen-Abgleich, die zweite nur bei geänderter Aussagen-Datei); kein README, keine Ergebnisseite, keine Einreichung; Merge von `stufe13` nach `main` nur nach Freigabe von Justus; Bericht mit Verbrauch am Tor und am Ende.
- Verbrauch bis hier: keine Subagenten, keine Fremdmodell-Anfrage. Dauer aus Git: Startnachricht 19:00:31 UTC bis Merge von Pull Request 572 19:03:32 UTC, etwa 3 Minuten.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertfünfundvierzigster Teil: Lean-Paket 16, Zweig w = 0 und Y-Linie

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lean-Paket 16** (Claude Code, Opus 5.5, PR #575, `paket-16/SlopeSixteenCharTwoWzero.lean`, `SlopeSixteenCharTwoYline.lean`, Probe). Kein `sorry`, 31 neue `#print axioms` mit Standardaxiomen.
  - **Erreicht:**
    - `H_le_WP1_of_w0`: elementar, ohne ggT, über einen Determinantentrick mit `cubic_form_zero` und Wachstumssätze.
    - Damit `c16_w0_R0_false` und D_E = D_H bei w = 0, R = 1 ohne Zusatzvoraussetzung.
    - `c16_Yline_false` und `c16_B3_char_two_w_zero`: In Charakteristik 2 bei B = 3 bleibt nur w = 0, R = 1.
  - **Offen:** das Normalformlemma als Matrixsatz und die Brücke zu seinen Voraussetzungen, also primitives Kreuzprodukt und unabhängige Komponenten. Claude Codes Weg zu Ziel 1 liefert sie nicht. Kein Hauptsatz.
  - Abweichung: `versuche/` nicht gelesen, weil der Auftrag die Leseliste beschränkte; im Bericht vermerkt.
- Kontrolle des Chats: Dateiliste, Satzköpfe, Schlüsselwortsuche nach `sorry`, `admit`, `axiom`. Kein eigener Build.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertsechsundvierzigster Teil: A₁₀ bei 2 ≠ 0

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **ChatGPT** (`erkundung/char2-allgemein/chatgpt-a10-ungerade.md`):
  - Kernidentität S⁽¹⁾ = J.
  - Paar-Rang u_Ω = 9 − dim D.
  - Spektralbudget Σδ_β = 20 − u_Ω, m_β ≥ 3δ_β, also Fables K3 für A₁₀ hergeleitet.
  - Geradenträgertest.
  - Es bleiben die Zweige u_Ω = 8 (dim D = 1) und u_Ω = 9 (D = 0); kein Ausschluss.
  - Exaktes Chartproblem mit Spektralgleichung und Plan für eine Gröbnerbasis über ℚ samt Übertragung auf jede Charakteristik ≠ 2.
- **Lesenotiz** `pruefung-chatgpt-a10-ungerade.md`: Skript zeichengleich nachgelaufen, zwei Schritte von Hand nachgerechnet; neue Eingänge (4), (6) bis (9), (12), (13) nicht gelesen.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertsiebenundvierzigster Teil: Aufträge zum letzten Zweig von C16 und zur Gegenlesung von A₁₀

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-c16-w0-r1.md`: ChatGPT sucht einen elementaren Weg für den letzten Lean-Zweig von m = 16 in Charakteristik 2 (w = 0, R = 1), ohne Normalformen, ggT und algebraischen Abschluss, mit Lean-Fahrplan.
- Auftrag `erkundung/char2-allgemein/claude/auftrag-fable-gegenlesung-a10.md`: Fable in Claude Code liest ChatGPTs Reduktion von A₁₀ bei 2 ≠ 0 gegen, mit Schwerpunkt auf S⁽¹⁾ = J, dem Paar-Rang und dem Spektralbudget, und nennt einen kleinsten Chart für einen Pilotlauf.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Stufe 13: Entscheidung von Justus zur Auslegung von Abbruchregel 3 (Schreibhand, im Auftrag des Orchestrators)

- **Anlass:** Zusatzfrage der Literaturwache S13-R1-C (Pull Request 578, Merge `0e5b8c7`, 19:14:05 UTC) nach Abschnitt 3, Stufe 13, Punkt 5 des Tors.
- **Entscheidung von Justus** (Projektchat, 06.12.2026, 19:16:56 UTC), im Wortlaut:

  > Entscheidung zur Auslegungsfrage: Abbruchregel 3 greift in Stufe 13 nur, wenn eine fremde Arbeit für <3,2,m> eine untere Schranke mit Steigung von mindestens 402/83 nennt, oder eine Aussage, aus der das für n = 3 folgt. Yangs Schranke (n+2)m + n − 3 für n ≥ 4 ist kein solcher Fall: Untere Schranken für <n,2,m> mit n ≥ 4 geben nichts für <3,2,m> her. Die Stufe läuft weiter. Bitte die Entscheidung im Wortlaut ins Logbuch und als Punkt in STATUS.md: Der Satz zu Abbruchregel 3 in Abschnitt 3, Stufe 13, ist unscharf formuliert.

- **Nachgeführt:** Punkt 38 in `STATUS.md` (Satz zu Abbruchregel 3 in Abschnitt 3, Stufe 13, unscharf formuliert). `PROTOKOLL.md` nicht geändert; das Protokoll ändert nur Justus. Kein Statuswechsel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertachtundvierzigster Teil: elementarer Weg für den letzten Zweig von C16

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **ChatGPT** (`erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`):
  - Ausschluss von w = 0, R = 1 in Charakteristik 2 ohne Normalformlemma, ggT oder algebraischen Abschluss.
  - Der Weg: ein Syzygienbüschel auf einem dreidimensionalen Richtungsraum, eine gute Ebene und zwei Komponentenbilder der Dimension 3 mit Schnitt ≤ 1 in E der Dimension 4.
  - Dazu ein Lean-Fahrplan.
- **Lesenotiz** `pruefung-chatgpt-c16-w0-r1.md`: Skript zeichengleich nachgelaufen, die neuen Schritte (7) bis (10), (19) und (21) von Hand nachgerechnet, kein Fehler gefunden.
- **Auftrag** `erkundung/char2-allgemein/auftrag-lean-c16-w0-r1.md`: Claude Code formalisiert den Zweig und den Hauptsatz für m = 16 über jedem Körper. Der Lean-Bau übernimmt die Kontrolle der Prosa.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertneunundvierzigster Teil: Gegenlesung des linearen Schnitts durch Antigravity

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Antigravity** (Gemini 4 Neon, Reasoning hoch, PR #582, `erkundung/steigung-150-31/quadratisch/antigravity-gegenlesung-ecke.md`): alle fünf Kontrollpunkte zu (N0), (N1) und 1647/340 tragen, ohne Annahme an die Charakteristik.
  - S-Wertigkeit der ersten Fehler aus der Ableitungsidentität, zusätzlich an bewegten Zerlegungen geprüft.
  - Die zweite Richtung braucht nur Unabhängigkeit.
- **Lesenotiz** `pruefung-antigravity-gegenlesung-ecke.md`: beide Skripte zeichengleich nachgelaufen; Hinweis für Lean zur zweiten Richtung.
- **Auftrag** `erkundung/steigung-150-31/auftrag-lean-1647-340.md`: Claude Code, Lean-Paket 18 mit (N1) und 1647·m ≤ 340·R_K(⟨3,2,m⟩) über jedem Körper.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertfünfzigster Teil: Gegenlesung zu A₁₀ durch Fable, Pilot-Auftrag

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Fable** (Claude Code, PR #585, `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md`): ChatGPTs Reduktion von A₁₀ bei 2 ≠ 0 trägt an allen Kontrollpunkten; es bleiben (u_Ω, dim D) = (8, 1) und (9, 0). Neu: Dreipunkt-Lemma und regulärer Dreipunkt-Chart mit 54 Koordinaten als Pilot.
- **Lesenotiz** `claude/pruefung-fable-gegenlesung-a10.md`: beide Skripte zeichengleich nachgelaufen.
- **Auftrag** `erkundung/char2-allgemein/auftrag-chatgpt-a10-pilot.md`: ChatGPT liest das Dreipunkt-Lemma gegen, zählt die Muster des Pilot-Charts kombinatorisch auf und schreibt das Pilot-System als lauffähiges Programm.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Stufe 13, Runde 1 (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **S13-R1-A Portierung** (Zweig `claude/project-thread-e7w0zw`): Pull Request 574 an `stufe13` (Commit `8ce6c87`, 19:07:19 UTC; 23 Dateien: die 19 Dateien nach der Liste in Abschnitt 3, `lean/comparatorSlope40283.json`, `.github/workflows/lean-project.yml`, `.github/workflows/comparator.yml`, `.github/scripts/lean_report.py`), Merge `0cbfe3b`, 19:31:57 UTC. Bericht `lean/prosa/s13_r1_portierung_bericht.md`: Pull Request 587 an `stufe13` (Commit `9dc6256`, 19:59:43 UTC), Merge `ddfa791`, 20:00:02 UTC.
  - Bau auf `0cbfe3b`: Lauf 47692024772, Job 146216454314, success (19:31:59–19:36:47 UTC). Log wörtlich: „commit: 0cbfe3b6fc0435313e1ca53644398e90f062789d“, „shared definitions and imports identical in all six statement files“, 19 Zeilen „PORT-COMPARE|lean/…|erkundung/…|<sha256>|IDENTICAL“ (Summen gleich der Tabelle im Start-Eintrag), „Build completed successfully (5525 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „'YangBounds.lower_bound_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]“, „MatMulRank/SolutionSlope40283.lean:23:0: 'MatMulRank.rank_three_two_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]“, „TOTAL: STANDARD=179“. Die Aussagen-Datei `ChallengeSlope40283.lean` zeigt wie die übrigen Aussagen-Dateien `sorryAx` (gewolltes Loch der Aussage).
  - Comparator auf `0cbfe3b`: Lauf 47692024763, Job 146216633473, success (19:31:59–19:57:22 UTC), Log: „COMPARATOR-SUMMARY|slope|MatMulRank.ChallengeSlope40283|MatMulRank.SolutionSlope40283|OK“; die fünf übrigen Paare OK.
  - Zweitlauf auf `0cbfe3b`: Lauf 47692024803 lief beim Eintrag noch (Job 146223156048, seit 19:53:04 UTC). Läufe auf `ddfa791` (47694835164, 47694835050, 47694835128) liefen beim Eintrag.
  - Ergebnis nach Meldung des Orchestrators und Log: 19 von 19 Dateien identisch mit der Quelle, nur Standard-Axiome für den Endsatz, keine Abweichung nach Abschnitt 3 gemeldet.
  - **Vermerk (strengere Lesart, Orchestrator):** `.github/scripts/lean_report.py` wurde zusätzlich angepasst (Endsatz, Form mit den Definitionen der Aussagen-Datei und die beiden mitportierten Zwischenaussagen in `MAIN_THEOREMS`; `ChallengeSlope40283.lean` in `CHALLENGE_FILES`; Lösungsmodul in `SOLUTION_MODULES`), ohne im Auftrag genannt zu sein. Das ist eine Überschreitung des Auftragsumfangs (CLAUDE.md Regel 2, Abschnitt 3: „die Dateien unter `lean/` und `.github/` …, die sein Auftrag nennt“). Nicht zurückgenommen. Dazu laut dem Thread ein Push mit `-f` auf den eigenen Zweig, nach seiner Angabe ein reiner Fast-Forward; von der Schreibhand nicht nachgeprüft (Pull Request 574 hat einen Commit).
- **S13-R1-B Wegdatei:** `lean/prosa/s13_steigung_weg.md`, Pull Request 580 an `stufe13` (Commit `d24403f`, 19:15:03 UTC), Merge `a5bb874`, 19:15:27 UTC. Auf `a5bb874`: Bau 47690312432 und Comparator 47690312468 success, Zweitlauf 47690312454 cancelled (abgelöst durch den Push von `0cbfe3b`).
- **S13-R1-C Literaturwache** mit Zusatzfrage: `lit/WACHE.md`, Pull Request 578 an `main` (Zwischen-Commit `a8aeced`, 19:09:40 UTC; Commit `34c48b2`, 19:13:37 UTC), Merge `0e5b8c7`, 19:14:05 UTC. Anlass der Auslegungsfrage zu Abbruchregel 3; Entscheidung von Justus im Eintrag davor (Pull Request 581, Merge `aff6e5a`). Abbruchregel 3 greift nicht.
- **Läufe auf `63fc0bd`** (Start-Eintrag): Bau 47689045778, Zweitlauf B-016 47689045780, Comparator 47689045890 und Zweitlauf 47689045710 success.
- **Stand des Tors** (Feststellung des Orchestrators): Punkt 1 (Portierung, Bau grün ohne `sorry`, Axiom-Bericht) liegt vor; Punkt 2 (Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration auf `stufe13`) liegt vor, der Aussagen-Abgleich fehlt noch; Punkt 3 (Wegdatei) liegt vor; Punkt 4 (Wegprüfung) fehlt; Punkt 5 (Literaturwache) liegt vor. Kein Statuswechsel.
- **Verbrauch Runde 1:** 3 Aufträge, 0 Subagenten, 0 Fremdmodell-Anfragen. Dauer aus Git: erster Commit der Runde 19:07:19 UTC bis Merge des letzten Berichts 20:00:02 UTC, etwa 53 Minuten; seit der Startnachricht (19:00:31 UTC) etwa 60 Minuten.

## 06.12.2026 · Erkundung außerhalb der Stufen, hunderteinundfünfzigster Teil: Yang + 1 für m = 16 über jedem Körper in Lean

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lean-Paket 16, Abschluss** (Claude Code, Opus 5.5, PR #588, `paket-16/SlopeSixteenCharTwoWzeroR1.lean`, `ChallengeYangPlusOneSixteenAny.lean`, `SolutionYangPlusOneSixteenAny.lean`, Probe):
  - `c16_w0_R1_false` nach ChatGPTs elementarem Weg.
  - `c16_B3_char_two_false` und `c16_B_ne_three_any`.
  - Hauptsatz `lower_bound_yang_plus_one_sixteen_any`: 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) für jeden Körper K.
  - Kein `sorry` außer dem Platzhalter der Challenge, 26 `#print axioms` mit Standardaxiomen, `cmp` der `#check`-Ausgaben gleich, Probe über ZMod 2 und ZMod 3.
  - Abweichungen der Form von der Prosa sind im Bericht vermerkt, keine des Inhalts.
- **Kontrolle des Chats:** Dateiliste, Schlüsselwortsuche, Satzköpfe von Challenge, Solution und Hauptsatz nachgesehen. Kein eigener Build.
- **Auftrag** `erkundung/steigung-150-31/auftrag-antigravity-abgleich-paket-16.md`: Antigravity gleicht die Lean-Aussagen und den Zusammenbau gegen die Prosa ab.
- Lagebild und Übergabe nachgeführt. Mit Paket 16 liegt Yang + 1 für jedes m ≥ 12 über jedem Körper in Lean vor, außerhalb der Stufen und ungeprüft.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Stufe 13, Runde 2 und Tor (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **Nachtrag zu Runde 1:** Zweitlauf 47692024803 auf `0cbfe3b` success (bis 20:39:32 UTC). Auf `ddfa791`: Bau 47694835164 und Comparator 47694835128 success, Zweitlauf 47694835050 cancelled (abgelöst durch den folgenden Push).
- **S13-R2-A Aussagen-Abgleich, Prüfer:** `lean/prosa/s13_r2_aussagenabgleich_pruefer.md`, Pull Request 591 an `stufe13` (Commit `d72ee02`, 20:05:12 UTC), Merge `510b2c0`, 20:05:35 UTC. Urteil im Wortlaut: „**bestätigt.** Der Satz `MatMulRank.rank_three_two_slope_402_83` sagt mit den Definitionen der Datei genau: Für jeden Körper K und jedes m ∈ ℕ gilt 402·m ≤ 83·R_K(⟨3,2,m⟩).“ **Vorbehalt nach 5.4**, vom Prüfer selbst offengelegt: „Ich wusste, welches Ergebnis erwünscht ist.“ (aus `CLAUDE.md` und dem eingeblendeten Gedächtnisindex).
- **Aussagen-Abgleich, GPT 6.2 Sol** (erste der bis zu zwei Anfragen): Batch `openrouter:batch-1796587369-7zZu9Gdo6SGNjxlLeGu5`, Denkstufe high, abgegeben 21:02, fertig 21:11 MEZ, 2.411 Tokens, < 0,01 US-$, finish_reason stop. Antwort `lean/prosa/openrouter/s13_r2_aussagenabgleich_sol.md`, von der Bridge direkt auf `stufe13` geschrieben (Commit `78b7309`, 20:17:41 UTC). Urteil: „**bestätigt.** Der Typ von `rank_three_two_slope_402_83` drückt genau die angegebene Ungleichung aus“; „keine inhaltliche Abweichung von der angegebenen Lesart“. Der Hinweis auf `sorry` betrifft das gewollte Loch der Aussagen-Datei.
- **Aussagen-Datei** `lean/MatMulRank/ChallengeSlope40283.lean` auf `stufe13` seit `8ce6c87` unverändert (Blob `86eed77f98c499e6b3f6e61779e5bc2ff94287ca`, sha256 `ed0adda2…237d9f` wie die Quelle). Keine zweite Anfrage an Sol nötig.
- **S13-R2-B Wegprüfung, Prüfer:** `lean/prosa/s13_r2_wegpruefung_pruefer.md`, Pull Request 592 an `stufe13` (Commit `1f37df7`, 20:07:34 UTC), Merge `f527c63`, 20:07:57 UTC. Gegenstand `lean/prosa/s13_steigung_weg.md` (seit `a5bb874` unverändert). Ergebnis im Wortlaut: „**Ich finde keine Stelle, an der ein Schritt nicht folgt.**“ Vier knappe Begründungen (6a, 6c, 3b, 7b), nach dem Prüfer keine Lücken.
- **Wegprüfung, GPT 6.2 Astra** (die eine Anfrage): Batch `openrouter:batch-1796587370-cliRWu1RC0mJsQSsTSVf`, Denkstufe high, abgegeben 21:02, fertig 21:59 MEZ, 19.162 Tokens, 0,14 US-$, finish_reason stop. Antwort `lean/prosa/openrouter/s13_r2_wegpruefung_astra.md`, direkt auf `stufe13` (Commit `049cf8c`, 21:04:35 UTC). Ergebnis: „**Ich finde im Beweisweg keinen Schritt, der aus den angegebenen Voraussetzungen nicht folgt.**“ Präzisierungen zu 6a, 6c und 7b.
- Keiner der beiden Leser nennt eine bestimmte Stelle, an der ein Schritt nicht folgt; nach Abschnitt 3 ist daher kein Vergleichsauftrag nötig. Die Wegprüfung ändert keinen Status.
- **Eingeblendet** waren beiden Prüfern `MEMORY.md` (Index, in der Fassung mit Stufe 13) und `lean-yang-bounds.md`; beide legen es in ihren Berichten offen, beide schreiben, dass keiner der Texte ein Urteil zum Gegenstand enthält.
- **Läufe:** Auf `78b7309` Bau 47696729744 und Comparator 47696729765 success, Zweitlauf 47696729665 lief beim Eintrag. Auf `049cf8c` Bau 47701585358, Comparator 47701585477 und Zweitlauf 47701585369 liefen beim Eintrag. Auf `510b2c0` und `f527c63` wurden Läufe durch die folgenden Pushes abgebrochen (Bau 47695693194 auf `f527c63` success).
- **Tor nach Runde 2** (Feststellung des Orchestrators): Alle fünf Punkte liegen vor. Punkt 1 Portierung (Runde 1), Punkt 2 Aussagen-, Lösungsdatei und Comparator-Konfiguration samt Aussagen-Abgleich (beide Leser bestätigen), Punkt 3 Wegdatei, Punkt 4 Wegprüfung (beide Leser: keine Stelle), Punkt 5 Literaturwache. Kein Statuswechsel.
- **Verbrauch Runde 2:** 2 Aufträge, 0 Subagenten, 2 Fremdmodell-Anfragen (Sol < 0,01 US-$, Astra 0,14 US-$). Dauer aus Git: Merge von Pull Request 589 (20:01:44 UTC) bis Commit der Antwort von Astra (21:04:35 UTC), etwa 63 Minuten, davon etwa 57 Minuten Wartezeit auf den Batch von Astra.
- **Verbrauch der Stufe bis zum Tor:** 2 von 5 Runden (Budgettabelle Abschnitt 6: 5 Runden; die Meldung des Orchestrators nannte „2 von 10“, maßgeblich ist das Protokoll), 5 Aufträge, 0 Subagenten, 2 von 3 Fremdmodell-Anfragen (Sol 1, Astra 1; zusammen etwa 0,15 US-$). Dauer aus Git: Startnachricht 19:00:31 UTC bis 21:04:35 UTC, etwa 2 Stunden 4 Minuten.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertzweiundfünfzigster Teil: Steigung 1647/340 in Lean, Pilot-Chart von A₁₀ leer

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lean-Paket 18** (Claude Code, Opus 5.5, PR #593, `erkundung/steigung-150-31/lean/paket-18/`):
  - `lower_bound_slope_1647_340`: 1647·m ≤ 340·R_K(⟨3,2,m⟩) für jeden Körper.
  - Kein `sorry` außer dem Platzhalter der Challenge, Standardaxiome, `cmp` gleich, Probe über ZMod 2 und ZMod 3.
  - Abweichungen der Form: d statt d_Ω, die Kappe (8) über zwei Ersatzungleichungen, ein anderer Unterraum statt V₃. Ob sie der Prosa gleichwertig sind, steht im Bericht als offen.
  - Regelabweichung: Der erste Commit-Betreff enthält ein Zahlwort und eine Ziffer, im Bericht vermerkt.
  - Kontrolle des Chats: Dateiliste, Schlüsselwortsuche, Satzköpfe von Challenge und Solution.
- **ChatGPT, Pilot-Chart** (`erkundung/char2-allgemein/chatgpt-a10-pilot.md`):
  - Fables Dreipunkt-Lemma trägt.
  - Der reguläre Dreipunkt-Pilot-Chart von A₁₀ bei 2 ≠ 0 ist leer, über die neuen Filter G1 bis G6 und eine vollständige Enumeration: 98 Inzidenztypen, keine Steigungsblätter. Das ist nur ein Teilfall.
- **Lesenotiz** `pruefung-chatgpt-a10-pilot.md`: C++-Programme kompiliert und zeichengleich nachgelaufen (bis auf Zeitangaben), Selbsttest des Generators nachgelaufen.
- **Aufträge:**
  - `erkundung/char2-allgemein/claude/auftrag-fable-gegenlesung-a10-pilot.md`: Fable liest G1 bis G6 und die Enumeration gegen und plant die Überdeckung von A₁₀.
  - `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-18.md`: ChatGPT gleicht Paket 18 gegen seine Prosa ab.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Stufe 13: Entscheidungen von Justus zum Torbericht, Push in S13-R1-A, Verbrauch nach Threads (Schreibhand, im Auftrag des Orchestrators, in Git nachgesehen)

- **Nachricht von Justus** (Projektchat, 06.12.2026, 21:24:45 UTC), im Wortlaut:

  > Zum Torbericht, drei Punkte.
  >
  > 1. Der Prüfer von S13-R2-A hat nach 5.4 offengelegt, dass er das erwünschte Ergebnis kannte. Diese Prüfung ist nach 5.4 ungültig und zählt nicht für 5.1. Sols Abgleich bleibt gültig. Bitte in Runde 3 den Aussagen-Abgleich durch einen neuen Prüfer wiederholen, aber erst, wenn CLAUDE.md das Ziel nicht mehr nennt (Pull Request von mir folgt) und der Gedächtnisindex zu Stufe 13 weder Ziel noch Stand enthält. Positivliste: nur die Aussagen-Datei und die Aussage in Worten. Bis dahin kein Statuswechsel für den Endsatz.
  >
  > 2. Bitte in Git nachsehen, ob der Push mit -f in S13-R1-A ein reiner Fast-Forward war, und das Ergebnis ins Logbuch. Die Änderung an lean_report.py außerhalb des Auftrags gehört in den Schlussbericht.
  >
  > 3. Threads zählen für das Budget wie Subagenten. Bitte den Verbrauch so nachtragen und künftig so melden.

- **Zu Punkt 1:** Die Prüfung S13-R2-A (Pull Request 591, `lean/prosa/s13_r2_aussagenabgleich_pruefer.md`) ist nach 5.4 ungültig und zählt nicht für 5.1. Der Abgleich durch GPT 6.2 Sol (`lean/prosa/openrouter/s13_r2_aussagenabgleich_sol.md`, Commit `78b7309`) bleibt gültig. Wiederholung durch einen neuen Prüfer in Runde 3, erst nach dem Pull Request von Justus zu `CLAUDE.md` und wenn der Gedächtnisindex zu Stufe 13 weder Ziel noch Stand enthält; Positivliste nur Aussagen-Datei und Aussage in Worten. Bis dahin kein Statuswechsel für den Endsatz. Die Angabe im Eintrag zu Runde 2 und Tor, beide Leser des Aussagen-Abgleichs bestätigten, ist damit für 5.1 überholt: gültig bestätigt hat bisher nur Sol.
- **Zu Punkt 2, Push in S13-R1-A** (Zweig `claude/project-thread-e7w0zw`), in Git und der Aktivitäts-Schnittstelle von GitHub (`GET /repos/…/activity?ref=refs/heads/claude/project-thread-e7w0zw`) nachgesehen:
  - Aktivität des Zweigs: `branch_creation` 19:07:21 UTC (vorher `0000000`, nachher `8ce6c87`), danach `push` 19:59:45 UTC (vorher `8ce6c87`, nachher `9dc6256`). GitHub führt den zweiten Push als `push`, nicht als `force_push`.
  - `9dc6256` hat den Vorgänger `0cbfe3b` (Merge von Pull Request 574), dessen zweiter Vorgänger `8ce6c87` ist; `git merge-base --is-ancestor 8ce6c87 9dc6256` ist wahr.
  - **Ergebnis:** Der Push mit `-f` war ein reiner Fast-Forward von `8ce6c87` auf `9dc6256`; kein Commit ging verloren.
  - Die Änderung an `.github/scripts/lean_report.py` außerhalb des Auftrags (Eintrag zu Runde 1) gehört nach der Entscheidung von Justus in den Schlussbericht der Stufe.
- **Zu Punkt 3, Verbrauch mit Threads wie Subagenten gezählt** (Angaben des Orchestrators, mit Git abgeglichen):
  - Vor Runde 1: 1 Thread (Vorbereitung und Schreibhand: Pull Requests 571, 572, 573).
  - Runde 1: 3 Threads (S13-R1-A, S13-R1-B, S13-R1-C).
  - Runde 2: 2 Threads (S13-R2-A, S13-R2-B).
  - Runde 3 bisher: 1 Thread (Schlusslauf).
  - Zusammen bisher 7 Threads, 0 Subagenten der Threads, 2 von 3 Fremdmodell-Anfragen. Die Angaben „0 Subagenten“ in den Einträgen zu Runde 1 und zu Runde 2 und Tor zählten die Threads nicht; maßgeblich sind die Zahlen hier. Künftige Meldungen zählen Threads mit.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertdreiundfünfzigster Teil: Abgleich von Paket 16 durch Antigravity

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Antigravity** (Gemini 4 Neon, Reasoning hoch, PR #594, `paket-16/antigravity-abgleich-paket-16.md`): Hauptaussage, Zusammenbau, Fall 2 = 0 bei B = 3 und Bericht stimmen überein. Der Fall 2 ≠ 0 stimmt mit einer nicht störenden Abweichung (direkter Aufruf von `c16_B_ne_three`). Kein eigener Lean-Lauf.
- **Lesenotiz** `paket-16/pruefung-antigravity-abgleich-paket-16.md`.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertvierundfünfzigster Teil: Abgleich von Paket 18 durch ChatGPT

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **ChatGPT** (`erkundung/steigung-150-31/quadratisch/chatgpt-abgleich-paket-18.md`):
  - Hauptaussage, Definitionen und Kette von Paket 18 stimmen.
  - Die drei Ersatzschritte (d statt d_Ω, Kappen, W' statt V₃) gelten.
  - Das Zertifikat (23) trägt mit den Lean-Zeilen.
  - Zusatzbefund: Andere Gewichtung derselben Lean-Zeilen ergibt 591/122.
- **Lesenotiz** `pruefung-chatgpt-abgleich-paket-18.md`: Zertifikat für 591/122 symbolisch bestätigt. Empfehlung, Mikroverbesserungen ohne neue Mathematik nicht einzeln zu formalisieren.
- Lagebild und Übergabe nachgeführt.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertfünfundfünfzigster Teil: Auftrag zur Grenzanalyse der Steigungsmethode

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-grenzanalyse.md`: ChatGPT listet alle homogenen Ungleichungen der Steigungsmethode und bestimmt das beste Ergebnis, das die Methode erreichen kann. Dazu kommt, welche Zusatzannahme für 4,85, 4,875, 4,9 und 5 nötig wäre und ob die vorhandenen Größen dafür überhaupt reichen. Bewertet werden zwei Fernschüsse: die Rangschranke (9) und die nächste Koszul-Schicht.
- Anlass: Die letzten Verbesserungen der Steigung lagen bei Tausendsteln; vor weiterer Arbeit soll die Grenze der Methode feststehen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Stufe 13, Runde 3: Entscheidung von Justus zu S13-R3-B, Prüfvermerk B-039, Abhängigkeitsliste in Actions (Schreibhand, im Auftrag des Orchestrators)

- **Entscheidung von Justus** (Projektchat, 06.12.2026, 22:02:02 UTC), im Wortlaut:

  > Entscheidung zur Auslegungsfrage: Die Prüfung S13-R3-B zählt für 5.1.
  >
  > Begründung: Der Prüfer hat vor seinem Urteil kein Urteil zum Aussagen-Abgleich gesehen. Sein Wissen aus der eingeblendeten CLAUDE.md, dass der Satz zum Ziel der Stufe gehört, ist bei einem Aussagen-Abgleich schon mit dem Auftrag gegeben und macht ihn nicht ungültig, wenn es offengelegt ist. Die Comparator-Zeile ist kein Urteil zur selben Frage. S13-R2-A bleibt ungültig.
  >
  > Bitte die Entscheidung im Wortlaut ins Logbuch, die Offenlegung des Prüfers in den Prüfvermerk, und als Punkt für mich in STATUS.md: Abschnitt 5.4 ist für Aussagen-Abgleiche bei eingeblendeter CLAUDE.md zu klären. PR 602 merge ich am Ende der Runde.

- **S13-R3-B** (Aussagen-Abgleich durch einen neuen Prüfer): Pull Request 602 an `stufe13` (Zweig `claude/project-thread-ii3ubp`, Commit `649ab8e`, 21:37:49 UTC), Bericht `lean/prosa/s13_r3_aussagenabgleich_pruefer.md`, Urteil „bestätigt“. Beim Eintrag nicht gemergt; Justus mergt ihn am Ende der Runde.
- **Prüfvermerk:** Neue Behauptung B-039 (`behauptungen/B-039.md`, nur Aussage, Herkunft, Artefakt) und `pruefvermerke/B-039.md` mit den drei Urteilen zum Aussagen-Abgleich (Sol gültig; S13-R2-A nach 5.4 ungültig; S13-R3-B zählt für 5.1) und der Offenlegung des Prüfers S13-R3-B (eingeblendet `MEMORY.md` und `CLAUDE.md`; Comparator-Zeile „OK“ im Log von Job 146216633473 gesehen; laut Meldung des Orchestrators nach dem Urteil eine `CLAUDE.md` mit der Zielaussage eingeblendet, im Bericht nicht erwähnt). Je eine Zeile in den Übersichten. Status bei Anlage vermutet; **kein Statuswechsel für den Endsatz**, der Schlusslauf fehlt noch.
- **Punkt für Justus** in `STATUS.md` (Punkt 40): Abschnitt 5.4 ist für Aussagen-Abgleiche bei eingeblendeter `CLAUDE.md` zu klären.
- **S13-R3-A** (Abhängigkeitsliste `lean/prosa/s13_abhaengigkeiten.md`): erzeugt die Liste in Actions, weil `release.lean-lang.org` und `lakecache.blob.core.windows.net` aus dem Thread mit 403 antworten (Meldung des Orchestrators; Regel von Justus vom 26.11.2026: gesperrte Domains nennen).

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertsechsundfünfzigster Teil: Gegenlesung des A₁₀-Piloten und Überdeckungsplan

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Fable** (Claude Code, PR #604, `erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md`): Dreipunkt-Lemma, G1 bis G6 und die Enumeration tragen; eigener Nachbau ohne Symmetriereduktion ebenfalls ohne Blatt. Tragend ist allein die Klassenregel.
- **Überdeckungsplan:** sieben neue Hilfsaussagen Z1 bis Z7 und neun Kartentypen. Eine grobe Zählung ergibt 10⁵ bis 10⁶ Zahlentypen. Hoffnung auf ein einheitliches Prosa-Argument für die Dreipunkt-Familie; für s_ω ≠ 0 fehlt ein Gedanke.
- **Lesenotiz** `claude/pruefung-fable-gegenlesung-a10-pilot.md`.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertsiebenundfünfzigster Teil: Grenzanalyse der Steigung, Auftrag zum Kern des A₁₀-Piloten

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **ChatGPT, Grenzanalyse** (`erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md`):
  - Alle homogenen Zeilen zusammen ergeben exakt 591/122 über jedem Körper und 606/125 bei 2 ≠ 0; die Methode ist ausgereizt.
  - Die Rangschranke (9) gäbe 39/8 bei 2 ≠ 0.
  - Für 4,9 und 5 reicht keine einzelne Nullsetzung.
  - Weg (c) liefert zwei neue Koszul-Identitäten.
  - Empfehlung: (b) zuerst bei 2 ≠ 0.
- **Lesenotiz** `pruefung-chatgpt-grenzanalyse-steigung.md`: beide Skripte zeichengleich nachgelaufen.
- **Auftrag** `erkundung/char2-allgemein/auftrag-chatgpt-a10-dreipunkt-kern.md`: ChatGPT liest Fables Z1 bis Z7 gegen, formuliert den kombinatorischen Kern des Pilot-Ausschlusses, testet die Dreipunkt-Familie n = 10 bis 14 und versucht einen partitionsfreien Beweis.
- Lagebild und Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertachtundfünfzigster Teil: Auftrag zur projizierten Rangschranke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auftrag `erkundung/steigung-150-31/auftrag-fable-rangschranke.md`: Fable in Claude Code leitet die Rangschranke (9) bei 2 ≠ 0 her, als relativen Rangverlust. Ziel ist 39/8; ersatzweise genügt eine schwächere Form über 606/125. Dazu kommt eine Bewertung, was in Charakteristik 2 zusätzlich nötig wäre (Diagonalkernkappe, Fehlerkopplung).
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 06.12.2026 · Erkundung außerhalb der Stufen, hundertneunundfünfzigster Teil: Auftrag zur Empirie der Rangschranke, Zenodo vorgemerkt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auftrag** `erkundung/steigung-150-31/auftrag-antigravity-empirie-rangschranke.md`: Antigravity (Gemini 4 Neon, Reasoning hoch, Lauf über Nacht) prüft die Rangschranke (9) und die beiden neuen Koszul-Identitäten der Grenzanalyse an echten Zerlegungen. Testmenge: HK-Baustein, das Beispiel für m = 15, bewegte Zerlegungen, Summen, zufällige Basiswechsel. Ein Gegenbeispiel würde Fables parallelen Beweisversuch sparen.
- **Vorgemerkt:** Zu den Palomar-Einreichungen sollen später Manuskripte auf Zenodo folgen, nur für geprüfte Ergebnisse, Upload durch Justus. Palomar hat Vorrang.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsechzigster Teil: ChatGPT zum kombinatorischen Kern von A₁₀

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` (ChatGPT, Auftrag `auftrag-chatgpt-a10-dreipunkt-kern.md`): Gegenlesung Z1 bis Z7, Kernmodell K(n) für die reguläre Dreipunkt-Familie, Rechnertest n = 10 bis 14, Lemma D zu Doppelgeraden, Relationsfilter Z7 mit Trägerabbau, Ausblick auf Rohgeraden durch P_*.
- **Lesenotiz** `erkundung/char2-allgemein/pruefung-chatgpt-a10-dreipunkt-kern.md`: Programme hier ausgeführt, Ausgaben stimmen überein (bei den Zeitlimit-Zweigen bis auf laufzeitabhängige Zähler); Zählschritte von Lemma D nachgezählt; Gegenlesung durch eine andere Modellfamilie steht aus.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hunderteinundsechzigster Teil: Lesenotiz zur Rangschranke, Empirie und Herleitungsversuch

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-rangschranke-empirie-fable.md` zu Antigravitys Empirie (PR #610) und Fables Herleitungsversuch (PR #611). Skripte beider Berichte hier ausgeführt, Ausgaben stimmen überein; Antigravitys Rechnung zu k₂ nachgerechnet.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertzweiundsechzigster Teil: Aufträge zum Relationsfilter von A₁₀ und zu kurzen Verfahren für die Rangschranke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auftrag** `erkundung/char2-allgemein/auftrag-chatgpt-a10-z7-kern.md`: ChatGPT sucht das Kernmodell zusammen mit dem Relationsfilter Z7 für n = 11 bis 14 vollständig durch, einschließlich freiwilliger h-Gleichheiten, und rechnet die offenen Doppelgeraden-Fälle für n = 13 zu Ende.
- **Auftrag** `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a10-kern.md`: Opus liest Z7, das Peeling, Lemma D, Z6 und die Modelltreue von K(n) gegen und prüft die vier Blätter mit eigenem Skript.
- **Auftrag** `erkundung/steigung-150-31/auftrag-antigravity-kurzverfahren-tlambda.md`: Antigravity (Gemini 4 Neon, Reasoning hoch) sucht echte Verfahren mit t_λ > 0 und kleinem Abstand zu (9), vorrangig im reinen d-Stratum.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertdreiundsechzigster Teil: Lesenotiz zur Opus-Gegenlesung des Kerns von A₁₀

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a10-kern.md` zur Gegenlesung durch Opus (PR #615). Beide Skripte hier ausgeführt, Ausgaben stimmen überein.
- **Nachtrag** im Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-a10-z7-kern.md`: schärfere Schwelle beim Peeling und die beiden gültigen Formen bei nicht festgelegten Klassen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Stufe 13, Runde 3 (Schreibhand, aus der Meldung des Orchestrators, in Git und Actions nachgesehen)

- **S13-R3-A Schlusslauf und Abhängigkeitsliste** (Zweig `claude/project-thread-ugwjhd`): Pull Request 596 an `stufe13` (Commits `4b2c82e` 21:08:04, `82421a9` 22:03:00, `d208e02` 22:57:59 UTC; Dateien `.github/scripts/s13_dependencies.lean`, `.github/workflows/zweitlauf.yml`, `lean/prosa/s13_abhaengigkeiten.md`), Merge `a946f8b713d85b8379abd5b6cee1a7f485bda7df`, 22:58:13 UTC. Bericht `lean/prosa/s13_r3_schlusslauf.md`: Pull Request 617 an `stufe13` (Commit `552d349`, 00:03:25 UTC), Merge `1762a27`, 00:03:37 UTC.
  - **Bau auf `a946f8b`:** Lauf 47713293239, Job 146283749487, success (22:58:15–23:03:47 UTC). Log wörtlich: „commit: a946f8b713d85b8379abd5b6cee1a7f485bda7df“, „Build completed successfully (5525 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 6 declaration(s) and 6 token(s) in the statement files (…, MatMulRank/ChallengeSlope40283.lean), deliberate holes, not counted above“, „AXIOM-RESULT|YangBounds.lower_bound_slope_402_83|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.rank_three_two_slope_402_83|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=179“; Quellvergleich 19 von 19 „IDENTICAL“, keine Zeile „DIFFERS“.
  - **Zweitlauf auf `a946f8b`:** Lauf 47713293266, Job 146283749700, success (22:58:15 UTC bis 00:02:15 UTC). Log: „CHECKED COMMIT: a946f8b713d85b8379abd5b6cee1a7f485bda7df“, „L4C-SUMMARY|checked=132|ok=132|failed=0“, „L4C-FRESH|MatMulRank.SolutionSlope40283|exit=0“, „'MatMulRank.rank_three_two_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]“.
  - **Comparator auf `a946f8b`:** Lauf 47713293254, Job 146283749381, success (22:58:15–23:16:00 UTC). Log: „COMPARATOR-RESULT|slope|runA|exit=0“, „COMPARATOR-RESULT|slope|runB|exit=0“, „COMPARATOR-RESULT|slope|con-ron|exit=0“, Gegenprobe „COMPARATOR-RESULT|slope|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|slope|MatMulRank.ChallengeSlope40283|MatMulRank.SolutionSlope40283|OK“.
  - **Abhängigkeitsliste** `lean/prosa/s13_abhaengigkeiten.md`, erzeugt in Actions mit dem Programm `.github/scripts/s13_dependencies.lean`; aus dem Job-Log übertragen, weil der Abruf des Artefakts (Blob) mit 403 antwortete; Erzeugung in Actions, weil `release.lean-lang.org` und `lakecache.blob.core.windows.net` aus dem Thread mit 403 antworten (Eintrag davor).
  - Keine Abweichung nach Abschnitt 3 gemeldet.
- **S13-R3-B** (Aussagen-Abgleich, Prüfer): Pull Request 602 an `stufe13` (Commit `649ab8e`) ist offen; den Merge hat das Berechtigungssystem verweigert, Justus mergt ihn am Ende der Runde (Protokoll 11.2). Entscheidung von Justus und Vermerk in `pruefvermerke/B-039.md` im Eintrag davor.
- Kein Statuswechsel (Meldung des Orchestrators).
- **Verbrauch Runde 3:** 2 Threads (S13-R3-A, S13-R3-B), 0 Subagenten der Threads, 0 Fremdmodell-Anfragen. Dauer aus Git: erster Commit der Runde (`4b2c82e`, 06.12.2026, 21:08:04 UTC) bis Merge von Pull Request 617 (00:03:37 UTC), etwa 2 Stunden 56 Minuten; davon Zweitlauf auf `a946f8b` etwa 64 Minuten.
- **Verbrauch der Stufe bisher:** 3 von 5 Runden; Threads je Runde: vor Runde 1: 1, Runde 1: 3, Runde 2: 2, Runde 3: 2, zusammen 8 nach dieser Aufstellung (die Meldung des Orchestrators nennt 9; die Abweichung ist nicht geklärt); 2 von 3 Fremdmodell-Anfragen (etwa 0,15 US-$). Dauer aus Git: Startnachricht (06.12.2026, 19:00:31 UTC) bis 00:03:37 UTC, etwa 5 Stunden 3 Minuten.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertvierundsechzigster Teil: ChatGPT zum Relationsfilter von A₁₀, Vorarbeit für ein Bündel bei Palomar

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/char2-allgemein/chatgpt-a10-z7-kern.md` (ChatGPT): kombinatorische Fassung des Relationsfilters Z7, vollständige Enumeration einer aktiven Obermenge für n = 11 bis 14, die drei offenen Doppelgeradenfälle für n = 13, Quotientenzählung für K₀. Lesenotiz `erkundung/char2-allgemein/pruefung-chatgpt-a10-z7-kern.md`: beide Programme hier ausgeführt, Ausgaben stimmen überein.
- **Auftrag** `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a10-z7.md`: Gegenlesung durch Opus.
- **Entscheidung von Justus:** Yang + 1 ab m = 12 und die beste Steigung kommen gebündelt in einen Palomar-Eintrag; m = 9 bis 11 später als eigene Einträge.
- **Vorarbeit** `erkundung/stufe14-vorbereitung.md`: Ziel, Abdeckung nach Restklassen, Import-Abschluss (neun neue Dateien über die Kette aus Stufe 13 hinaus), offene Entscheidungen für den Protokolltext. **Auftrag** `erkundung/steigung-150-31/auftrag-lean-paket-19-buendel.md`: Bündelsatz in Lean.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertfünfundsechzigster Teil: Lesenotiz zum Lean-Bündel, Auftrag zum Aussagen-Abgleich

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-paket-19.md` zu Paket 19 (PR #620, Claude Code): Aussagen in Challenge und Solution, Definitionsblock, Satzköpfe der Bausteine und die Fallunterscheidung nach m mod 5 nachgesehen. Die 17 Kettendateien sind blobgleich mit den Dateien unter `lean/YangBounds/` auf `stufe13`. Kein eigener Lean-Lauf.
- **Auftrag** `erkundung/steigung-150-31/auftrag-chatgpt-abgleich-paket-19.md`: ChatGPT gleicht die beiden Aussagen und die Fallunterscheidung ab, nach dem Merge von PR #620.
- Übergabe nachgeführt, dabei die Nummer des nächsten LOG-Teils berichtigt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsechsundsechzigster Teil: Auftrag zur Wegekarte für Steigung fünf

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auftrag** `erkundung/auftrag-chatgpt-wegekarte-steigung-fuenf.md`: ChatGPT stellt die bisherigen Wege zusammen und trennt, welche die Steigung 5 nicht erreichen können (Barrieresatz, LP-Grenze, fehlender Fortschritt) und welche übrig bleiben; dazu Grenzrang, Zielgröße und Charakteristik 2.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsiebenundsechzigster Teil: ChatGPTs Aussagen-Abgleich zum Lean-Bündel

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/steigung-150-31/quadratisch/chatgpt-abgleich-paket-19.md` (ChatGPT, von Justus übergeben): Aussagen, Definitionen, Solution und Comparator-Konfiguration, Fallunterscheidung und Bericht zu Paket 19 abgeglichen. Lesenotiz `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-abgleich-paket-19.md`: Restklassenrechnung und der Zusatzhinweis zum Vergleich der Schranken nachgerechnet.
- **Berichtigt** in `erkundung/stufe14-vorbereitung.md` §1: Vergleich der Steigung mit Yang + 1 für die rationalen und die aufgerundeten Schranken getrennt.
- **Entscheidung von Justus:** Der Auftrag zur Wegekarte geht erst nach dem laufenden Gemini-Deep-Research-Bericht an ChatGPT.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertachtundsechzigster Teil: Lesenotiz zu Antigravitys kurzen Verfahren für die Rangschranke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-antigravity-kurzverfahren-tlambda.md` zu Antigravitys Bericht (PR #622). Beide Skripte hier ausgeführt, Ausgaben zeilengleich mit den Rohausgaben. Einwände: Die Dimensionsschranke betrifft dim H, nicht dim H_λ; die Flip-Wanderungen bei ungerader Charakteristik haben die Startlänge nie verlassen.
- **Leseliste** des Auftrags zur Wegekarte um Antigravitys Bericht ergänzt.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Stufe 13: Läufe auf dem Kopf nach PR 602, B-039 nach 5.1, Ende der Stufe (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **Merge von Pull Request 602** (S13-R3-B) durch Justus nach `stufe13`: `9491c97ff653af4ff88daa3962a0f1f31b355b07`, 00:47:32 UTC. Gegenüber `a946f8b` kommen nur `lean/prosa/s13_r3_aussagenabgleich_pruefer.md` und `lean/prosa/s13_r3_schlusslauf.md` hinzu; keine Lean-Datei geändert. `ChallengeSlope40283.lean` und `SolutionSlope40283.lean` auf `stufe13` nur von `8ce6c87` berührt.
- **Läufe auf `9491c97`** (Strengere Lesart von 5.1 durch den Orchestrator: Läufe auf dem Commit, auf dem der Endsatz liegt), von der Schreibhand in den Job-Logs nachgelesen:
  - **Bau mit Axiom-Bericht:** Lauf 47724751298, Job 146320288670, success (00:47:38–00:52:17 UTC). Log wörtlich: „commit: 9491c97ff653af4ff88daa3962a0f1f31b355b07“, „shared definitions and imports identical in all six statement files“, „Build completed successfully (5525 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 6 declaration(s) and 6 token(s) in the statement files (…), deliberate holes, not counted above“, „AXIOM-RESULT|YangBounds.lower_bound_slope_402_83|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.rank_three_two_slope_402_83|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=179“; Quellvergleich 19 Zeilen „IDENTICAL“, keine „DIFFERS“.
  - **Zweitlauf:** Lauf 47724750862, Job 146327073877, success (01:07:12–01:49:55 UTC). Log wörtlich: „CHECKED COMMIT: 9491c97ff653af4ff88daa3962a0f1f31b355b07“, „olean/ilean/trace files in fresh checkout: 0“, „Build completed successfully (5525 jobs).“, „L4C-SUMMARY|checked=132|ok=132|failed=0“, „L4C-FRESH|MatMulRank.SolutionSlope40283|exit=0“, „'MatMulRank.rank_three_two_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]“, „'YangBounds.lower_bound_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]“. Die Zeile „lines with 'error': 10“ zählt Treffer ohne Groß-/Kleinschreibung, hier Namen wie `SlopeErrorSpace`, `error_space_dimension` oder `Y_error_bound`; sie stand gleich auf `a946f8b` (Job 146283749700); der Bau ist vollständig.
  - **Comparator:** Lauf 47724750994, Job 146320287865, success (00:47:38–01:10:06 UTC). Log wörtlich: „CHECKED COMMIT: 9491c97ff653af4ff88daa3962a0f1f31b355b07“, „ed0adda2f33dad8216f2ed6f236bb2674fe2e24c53cd4494846ccd1021237d9f  MatMulRank/ChallengeSlope40283.lean“, „COMPARATOR-RESULT|slope|runA|exit=0“, „COMPARATOR-RESULT|slope|runB|exit=0“, „COMPARATOR-RESULT|slope|con-ron|exit=0“, „COMPARATOR-RESULT|slope|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|slope|MatMulRank.ChallengeSlope40283|MatMulRank.SolutionSlope40283|OK“; die Paare 444, 327, fam, fam3 und 328 je „OK“.
- **5.1 Punkt 3 (Aussagen-Abgleich):** gültig sind GPT 6.2 Sol (`lean/prosa/openrouter/s13_r2_aussagenabgleich_sol.md`, „bestätigt“) und Prüfer S13-R3-B (`lean/prosa/s13_r3_aussagenabgleich_pruefer.md`, „bestätigt“, zählt nach Entscheidung von Justus vom 06.12.2026, 22:02:02 UTC). S13-R2-A ist nach 5.4 ungültig. Die Aussagen-Datei ist seit `8ce6c87` unverändert (sha256 `ed0adda2…237d9f`).
- **Statuswechsel (Orchestrator):** B-039 vermutet → **geprüft** nach 5.1, auf `stufe13` bei `9491c97`. Eingetragen in `pruefvermerke/B-039.md`, `pruefvermerke/README.md` und in der Tabelle von `STATUS.md`. Zwischenaussagen (R43, die mitportierten Sätze zu 150/31 und zu m ≥ 17) erhalten keinen Status.
- **Ende der Stufe 13** (Feststellung des Orchestrators): Fertig-Kriterium erfüllt, der Endsatz `MatMulRank.rank_three_two_slope_402_83` ist nach 5.1 geprüft. Wegdatei (`lean/prosa/s13_steigung_weg.md`), Wegprüfung (Prüfer S13-R2-B und GPT 6.2 Astra, keine Stelle, an der ein Schritt nicht folgt) und Abhängigkeitsliste (`lean/prosa/s13_abhaengigkeiten.md`) liegen vor. Keine Abweichung gemeldet, keine Abbruchregel gegriffen (Abbruchregel 3 nach Entscheidung von Justus nicht). Für den Schlussbericht: Die Änderung an `.github/scripts/lean_report.py` in S13-R1-A (PR 574) lag außerhalb des Auftrags (Punkt 39 in `STATUS.md`); der Push mit `-f` dort war ein reiner Fast-Forward. Der Orchestrator hält an.
- **Verbrauch der Stufe 13:** 3 von 5 Runden; 8 Threads (vor Runde 1: 1, Runde 1: 3, Runde 2: 2, Runde 3: 2), 0 Subagenten der Threads; 2 von 3 Fremdmodell-Anfragen (Sol < 0,01 US-$, Astra 0,14 US-$), die zweite Anfrage an Sol nicht gestellt. Die im Eintrag zu Runde 3 als ungeklärt vermerkte Abweichung (Meldung 9 Threads) ist **geklärt**: Zählfehler des Orchestrators, richtig ist 8. Dauer aus Git und Actions: Startnachricht 06.12.2026, 19:00:31 UTC bis Ende des Zweitlaufs auf `9491c97` (07.12.2026, 01:49:55 UTC), etwa 6 Stunden 49 Minuten; darin Wartezeit auf den Merge von Pull Request 602 durch Justus von der letzten Lieferung der Runde (00:03:37 UTC) bis 00:47:32 UTC, etwa 44 Minuten.
- Nicht geändert: `lean/` auf `main` (seit `42fbe80` unverändert), alle 19 Quelldateien unter `erkundung/` (Summen bei `origin/main` gleich denen bei `42fbe80`), README, `ergebnisse/`, `PROTOKOLL.md`, `CLAUDE.md`. Kein Merge von `stufe13` nach `main`, keine Einreichung, keine öffentliche Nennung; beides nur nach Freigabe von Justus.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertneunundsechzigster Teil: Deep-Research-Bericht zu Barrieren, Lesenotiz zur Opus-Gegenlesung von A₁₀

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/literatur/gemini-deep-research-barrieren.pdf` (Gemini Deep Research, von Justus übergeben) mit Notiz `erkundung/literatur/gemini-deep-research-barrieren-notiz.md`. Kernbefund: Grenzrang-Decke R̲(⟨3,2,m⟩) ≤ 14m/3 + 4/3 aus R̲(⟨2,3,3⟩) = 14; den Wert hat der Chat bei Conner–Harper–Landsberg nachgesehen, die Herleitung nachgerechnet. Viele Quellen von 2026 nicht nachgeprüft.
- **Auftrag zur Wegekarte** um den Bericht und eine Prüffrage zur Grenzrang-Decke ergänzt; er kann an ChatGPT gehen.
- **Lesenotiz** `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a10-z7.md` zu Opus' Gegenlesung des Z7-Kerns (PR #626).
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; eine Websuche.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsiebzigster Teil: Merge von stufe13 nach main und Läufe auf dem Merge-Commit

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5. Vom Begleitchat in Git und Actions nachgesehen.

- **Merge** von `stufe13` nach `main` durch Justus mit Pull Request 629, Merge-Commit `adff120` (Merge-Commit-Verfahren). `9491c97`, der Commit der Prüfung von B-039, liegt in der Geschichte von `main`. Der Pull Request brachte 35 Dateien unter `lean/` und `.github/`; dort hatte sich `main` seit der Abzweigung bei `c01a840` nicht geändert.
- **Läufe auf `adff120`**, aus den Job-Logs:
  - Lean-Bau (Lauf 47754164281): success; „Build completed successfully (5525 jobs).“, „SORRY: 0“ in Log und Quellen; `MatMulRank.rank_three_two_slope_402_83` hängt nur von `propext`, `Classical.choice`, `Quot.sound` ab.
  - Zweitlauf (Lauf 47754164247): success; „L4C-SUMMARY|checked=132|ok=132|failed=0“.
  - Comparator (Lauf 47754164229): success; die Paare 444, 327, fam, fam3, 328 und slope je „OK“.
  - Zweitlauf B-016 (Lauf 47754164160): success.
- Damit ist Voraussetzung 1 aus `erkundung/stufe14-vorbereitung.md` §4 erfüllt.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hunderteinundsiebzigster Teil: ChatGPTs Wegekarte zur Steigung fünf

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/chatgpt-wegekarte-steigung-fuenf.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/pruefung-chatgpt-wegekarte-steigung-fuenf.md`. Nachgerechnet: Äquivalenz der drei Zielstärken über Subadditivität, Defizit-Identität D = 3(5m − r), Form der Koszul-Schicht bei k₂ = 0, Tabelle der Blockkappen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertzweiundsiebzigster Teil: drei Aufträge aus der Wegekarte

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auftrag an ChatGPT** `erkundung/steigung-150-31/auftrag-chatgpt-atomtest-rangschranke.md`: kleinster Fall der projizierten Rangschranke (9), Herleitung oder vollständiges Gegenverfahren.
- **Auftrag an Antigravity** `erkundung/abflachung-bloecke/auftrag-antigravity-ergaenzung.md`: Ergänzungstest der Blockroute bei kleinem Abflachungsdefekt, Rechnung und Versuch einer allgemeinen Schranke.
- **Auftrag an Fable** `erkundung/steigung-150-31/auftrag-fable-koszul-kette.md`: nächste Koszul-Schicht in der Steigungsabrechnung, neue Kettenzeile und exaktes LP.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertdreiundsiebzigster Teil: ChatGPTs Atomtest der Rangschranke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-atomtest-rangschranke.md`. Der kleinste Fall bleibt offen; neu ist eine charakteristikfreie notwendige Bedingung an ein Gegenverfahren (Faserzahl auf der Ausnahmegeraden). Den Kernschluss hat der Chat nachgelesen und das Skript des lokalen Testobjekts in Claude Science neu ausgeführt; die Ausgabe stimmt.
- Übergabe nachgeführt, dabei Protokoll 0.16 vermerkt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Protokoll 0.16 und Nachträge zu B-039 vor Stufe 14 (Schreibhand, im Auftrag des Orchestrators, in Git nachgesehen)

- **Protokoll: Version 0.16** liegt auf `main`. Pull Request 633 (`claude/protokoll-stufe-vierzehn`), Merge-Commit `4bc2028`; darin die Commits `1299837` (Protokoll: neue Stufe zu Yang plus eins und Steigungsschranke im Hauptbaum) und `fcf4cfb` (`CLAUDE.md`: Regeln und Orchestrator-Absatz auf die neue Stufe gestellt). Vom Logbuch-Thread der Stufe 14 neu gelesen: `PROTOKOLL.md` (Kopfzeile „Stand: 07.12.2026 · Version 0.16“), `CLAUDE.md`, `STATUS.md`, `LOG.md`.
- **Inhalt von 0.16:** Abschnitt 3 enthält die neue Stufe 14 (Yang + 1 ab m = 12 und Steigung 1647/340 für ⟨3,2,m⟩ im Hauptbaum). Ziel sind die beiden Sätze `MatMulRank.rank_three_two_yang_plus_one` (24·m + 7 ≤ 5·tensorRank K 3 2 m für m ≥ 12) und `MatMulRank.rank_three_two_slope_1647_340` (1647·m ≤ 340·tensorRank K 3 2 m), beide in einer Aussagen-Datei `lean/MatMulRank/ChallengeBundle.lean` mit Lösungsdatei `lean/MatMulRank/SolutionBundle.lean` und einer Comparator-Konfiguration `lean/comparatorBundle.json`, die beide Namen in `theorem_names` führt. Dazu: zeichengleiche Portierung von 13 Quelldateien, eigener Abschnitt zu Charakteristik 2 (beide Endsätze ohne Annahme an die Charakteristik, Probe über `ZMod 2` und `ZMod 3` als Workflow-Schritt unter `.github/scripts/`), Tor nach Runde 2 mit fünf Punkten, zwei Wegdateien `lean/prosa/s14_steigung_weg.md` und `lean/prosa/s14_yang_plus_one_uebersicht.md`, Wegprüfung, Abhängigkeitsliste `lean/prosa/s14_abhaengigkeiten.md`, Sammelzweig `stufe14`, Abbruchregel 3 nur bei einer fremden Arbeit zu ⟨3,2,m⟩ selbst, höchstens drei Fremdmodell-Anfragen, kein unabhängiger Sucher, Threads zählen für das Budget wie Subagenten. Nichts unter `erkundung/` gilt in der Stufe als gegeben; als gegeben gelten nur die geprüften Sätze des Hauptbaums, hier B-036 und B-037. Die Tabelle in Abschnitt 2 nennt in der Zeile 3×2×m jetzt B-039 (`MatMulRank.rank_three_two_slope_402_83`) und das Ziel der Stufe 14. Abschnitt 11.4 nennt Stufe 14 als Grenze.
- **Nachtrag zu B-039 auf `main`:** B-039 liegt seit dem Merge von `stufe13` nach `main` (Pull Request 629, Merge-Commit `adff120`) auf `main`; `9491c97`, der Commit der Prüfung nach 5.1, liegt in der Geschichte von `main`. Laufnummern auf `adff120` nach dem Eintrag „hundertsiebzigster Teil“ vom 07.12.2026: Bau 47754164281 success („Build completed successfully (5525 jobs).“, SORRY 0, Endsatz nur `propext`, `Classical.choice`, `Quot.sound`), Zweitlauf 47754164247 success („L4C-SUMMARY|checked=132|ok=132|failed=0“), Comparator 47754164229 success (Paare 444, 327, fam, fam3, 328 und slope je „OK“), Zweitlauf B-016 47754164160 success. Eingetragen in die Zeile zu B-039 in `pruefvermerke/README.md` und in der Tabelle von `STATUS.md`. **Der Status von B-039 ändert sich dadurch nicht**; er bleibt geprüft nach 5.1 (ein Merge ändert keinen Status).
- **Offene Punkte in `STATUS.md`:** Punkt 41 (Freigabe des Merges von `stufe13` nach `main`) ist erledigt: Freigabe erteilt und von Justus mit Pull Request 629 ausgeführt. Punkt 42 (öffentliche Nennung von B-039) ist teilweise erledigt: Die Nennung in der Tabelle von `PROTOKOLL.md` Abschnitt 2 ist mit Version 0.16 freigegeben. `README.md` und `ergebnisse/` bleiben unverändert, keine Einreichung bei einem Register; was darüber hinausgeht, entscheidet Justus.
- Verbrauch: 1 Thread (Logbuch- und Vorbereitungsthread der Stufe 14), 0 Subagenten, 0 Fremdmodell-Anfragen.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `erkundung/`, `ergebnisse/` und `lit/`, `README.md`, `pruefvermerke/B-039.md`.

## 07.12.2026 · Start der Stufe 14: Sammelzweig, Workflows und Prüfsummen der 13 Quelldateien (Schreibhand, im Auftrag des Orchestrators, in Git nachgesehen)

- **Startnachricht von Justus** am 07.12.2026 um 07:25:49 UTC im Projektchat. Protokoll 0.16 liegt auf `main` (Pull Request 633, Merge `4bc2028`). Der Logbuch- und Vorbereitungsthread hat `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` und `LOG.md` auf `main` neu gelesen und die Version bestätigt.
- **Sammelzweig `stufe14`** aus `main` bei `eeaedc2` angelegt (Kopf von `main` nach dem Merge von Pull Request 635 mit den Nachträgen zu 0.16 und B-039). In die Push-Zweige der vier Workflows aufgenommen mit Pull Request 636 (`lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml`, `comparator.yml`), Merge `ad49144` auf `stufe14`. Nichts sonst geändert: keine Pfadlisten, keine Schritte, keine Datei unter `lean/` oder `erkundung/`. Die Pfadliste von `lean-project.yml` deckt `erkundung/steigung-150-31/lean/**` schon ab. Anpassungen für die Comparator-Konfiguration `lean/comparatorBundle.json`, für `.github/scripts/lean_report.py` und für die Probe über `ZMod 2` und `ZMod 3` gehören zum Portierungsauftrag; der Auftrag nennt sie ausdrücklich.
- **Prüfsummen der 13 Quelldateien** (Protokoll Abschnitt 3, Stufe 14). Vergleich zwischen dem Ausgangsstand `main` bei `a8c9f1e` und dem Stand beim Anlegen des Sammelzweigs (`origin/stufe14` bei `ad49144`, gleich `main` bei `eeaedc2`). Alle Pfade unter `erkundung/steigung-150-31/lean/`:

| Quelldatei | SHA-256 | Zeilen | Vergleich mit `a8c9f1e` |
|---|---|---|---|
| `paket-12/YangPlusOneAnyChar.lean` | `dae808d31f891fba2378f20a3d4fe271876c217cec49811c6eb4ec511ea9e88d` | 104 | gleich |
| `paket-15/SlopeFifteen.lean` | `4f0df89fe52e293b6d47954835be58da75881d2e56a2efae34e18ca34b49421b` | 1520 | gleich |
| `paket-16/SlopeSixteen.lean` | `938d3004289e91b06d812da8236bbb65033e4a48035a030f8d070d2126cc5c73` | 3764 | gleich |
| `paket-16/SlopeSixteenCharTwo.lean` | `3681b3b14f67da837154cd27f5ab86a30a8cb5b7d8ff69117364498c9717d62c` | 2254 | gleich |
| `paket-16/SlopeSixteenCharTwoClose.lean` | `06bfe1d32303a880df0b5e94626367e2c782f35252d44a5b852a2344c3fcf6f7` | 1231 | gleich |
| `paket-16/SlopeSixteenCharTwoWzero.lean` | `92fe929ab9bb9ce8415ec3473e091eae0c675e554b5793f2f91d861c7ffedcbb` | 563 | gleich |
| `paket-16/SlopeSixteenCharTwoYline.lean` | `fc2c1e3968f67c5b114f94a9078fa67bccc321402728925a52b62a023530c247` | 659 | gleich |
| `paket-16/SlopeSixteenCharTwoWzeroR1.lean` | `79557733f5a8631ec6bf19f6ef5184702ac5a9977784b2e1fe291de1c6fcad19` | 1190 | gleich |
| `paket-18/SlopePairSpace.lean` | `e5c637f5b255fdfac4da793fa62b169a0f0c67ac23d8c8c2589c8313cbc148c4` | 732 | gleich |
| `paket-19/YangPlusOneBundle.lean` | `3ea96a30ed3b8c584843500386e1914892040a25a2139e5d9156f1890887307b` | 76 | gleich |
| `paket-19/ChallengeBundle.lean` | `56465c5d7a8b077aa37edcf46316861dcb31265ea163dd38b404f19f9d730f2f` | 110 | gleich |
| `paket-19/SolutionBundle.lean` | `42d286d3f295baf8fcfd10835c4245a0b64faf3484a8df3ca2b79a2a5ec94cc0` | 47 | gleich |
| `paket-19/comparatorBundle.json` | `0801ba709b14552e37600df619d7f99f6050b3ec9600f47f15fc2057d3c1b2a2` | 6 | gleich |

- **Ergebnis des Vergleichs:** 13 von 13 Quelldateien sind gleich dem Ausgangsstand `a8c9f1e`. Keine Abweichung, kein Anhalten nach Protokoll Abschnitt 3, Stufe 14.
- **Rahmen der Stufe, zur Erinnerung an die Aufträge:** `lean/` auf `main` und alle Dateien unter `erkundung/` bleiben unverändert; die 17 Kettendateien aus Stufe 13 und alle übrigen Dateien unter `lean/` bleiben unverändert; die Portierung ist zeichengleich, nichts wird gekürzt, umbenannt oder überarbeitet; Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen an `stufe14`; kein Push mit `-f`; Threads vergeben keine eigenen Subagenten (`CLAUDE.md` Regel 14). Nichts unter `erkundung/` gilt als gegeben, auch die Lean-Dateien, die Paketberichte und die Prosa nicht; als gegeben gelten nur die geprüften Sätze des Hauptbaums, hier B-036 und B-037. Ohne Positivliste bleiben die Abgleiche und Gegenlesungen durch ChatGPT und Antigravity, die Lesenotizen `pruefung-*.md`, die Paketberichte, `erkundung/stufe14-vorbereitung.md`, `erkundung/begleitchat-uebergabe.md` und `erkundung/lage-n2m.md`. Runden 1 und 2 enthalten nur die fünf Punkte des Tors. Fremdmodell: höchstens drei Anfragen (eine an GPT 6.2 Astra für die Wegprüfung, bis zu zwei an GPT 6.2 Sol für den Aussagen-Abgleich, die zweite nur bei geänderter Aussagen-Datei). Kein README, keine Ergebnisseite, keine Einreichung. Einen Merge von `stufe14` nach `main` gibt nur Justus frei.
- **Zum Aussagen-Abgleich** (Vorgabe von Justus in der Startnachricht): Jeder Leser urteilt über beide Sätze je für sich und prüft ausdrücklich, dass in der Aussagen-Datei keine Annahme an die Charakteristik steht. Der Prüfer liest keine Job-Logs. Für die Gültigkeit nach 5.4 gilt die Regel im Stufenabschnitt; der Orchestrator fragt Justus nur, wenn ein Prüfer ein fremdes Urteil zur selben Frage gesehen hat.
- Verbrauch vor Runde 1: 1 Thread (dieser Logbuch- und Vorbereitungsthread), 0 Subagenten, 0 Fremdmodell-Anfragen. Dauer von der Startnachricht (07:25:49 UTC) bis zu diesem Eintrag aus den Git-Zeitstempeln.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `erkundung/`, `ergebnisse/` und `lit/`, `README.md`.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertvierundsiebzigster Teil: Folgeaufträge zum Atomtest

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auftrag an Opus** `erkundung/steigung-150-31/auftrag-opus-gegenlesung-atomtest.md`: Gegenlesung des Sieben-Faser-Tests aus ChatGPTs Atomtest.
- **Auftrag an ChatGPT** `erkundung/steigung-150-31/auftrag-chatgpt-atomtest-iteration.md`: Restlücke des Atomtests, Herleitung oder vollständiges Gegenverfahren.
- **Geplant** nach dem laufenden Auftrag an Antigravity zur Blockroute: gezielte Suche nach Verfahren mit langer Ausnahmegerade. Noch nicht geschrieben.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertfünfundsiebzigster Teil: Lesenotiz zu Fables Koszul-Kette

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-fable-koszul-kette.md` zu Fables Bericht (PR #643). Das LP-Skript aus dem Anhang hat der Chat in Claude Science neu ausgeführt; die Ausgabe ist zeilengleich. Die Zählung der neuen Turm-Zeile ist nachgelesen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Stufe 14, Runde 1: Portierung, Wegdateien, Literaturwache (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

Vier Aufträge, je ein Thread, keiner hängt von einem anderen ab.

- **S14-R1-A Portierung:** Pull Request 639, Merge `53a7cb1` auf `stufe14` (08:20:54 UTC; Commits `bf09b10` 07:36:11 UTC und Bericht `8eaf2bf` 08:09:04 UTC, `lean/prosa/s14_r1_portierung_bericht.md`). Neu unter `lean/`: die neun Dateien unter `YangBounds/` und `MatMulRank/YangPlusOneBundle.lean`, `MatMulRank/ChallengeBundle.lean`, `MatMulRank/SolutionBundle.lean`, `comparatorBundle.json`. Geändert, im Auftrag genannt: `.github/workflows/lean-project.yml`, `.github/workflows/comparator.yml`, `.github/scripts/lean_report.py`. Keine vorhandene Datei unter `lean/` geändert, nichts unter `erkundung/` (in Git nachgesehen, `ad49144..53a7cb1`). Von der Schreibhand nachgerechnet: alle 13 Dateien unter `lean/` auf `stufe14` haben dieselbe SHA-256 wie ihre Quelle.
  - **Bau mit Axiom-Bericht:** Lauf 47773184787, Job 146474175695, success (07:36:27–07:43:35 UTC), Ereignis `pull_request` auf `bf09b10`, geprüfter Merge-Commit `e606044`. Log wörtlich: „Build completed successfully (5563 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 8 declaration(s) and 8 token(s) in the statement files (…)“, „AXIOM-RESULT|YangBounds.lower_bound_slope_1647_340|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.yang_plus_one_from_twelve|propext, Classical.choice, Quot.sound“, ebenso für `MatMulRank.rank_three_two_yang_plus_one` und `MatMulRank.rank_three_two_slope_1647_340`, „TOTAL: STANDARD=183“; „shared definitions and imports identical in all seven statement files“ (darunter `MatMulRank/ChallengeBundle.lean`); Quellvergleich 19 Zeilen „PORT-COMPARE … IDENTICAL“ (Stufe 13) und 13 Zeilen „PORT-COMPARE-S14 … IDENTICAL“, keine „DIFFERS“.
  - **Comparator:** Lauf 47773184841, Job 146474173791, success (07:36:27–08:07:56 UTC), gleicher Merge-Commit. Log wörtlich: „56465c5d…5f2f  MatMulRank/ChallengeBundle.lean“, „COMPARATOR-RESULT|bundle|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „…|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|bundle|MatMulRank.ChallengeBundle|MatMulRank.SolutionBundle|OK“.
  - **Läufe auf dem Kopf `53a7cb1` von `stufe14`:** Bau 47779516636, Comparator 47779516789, Zweitlauf 47779516656; beim Eintrag noch nicht beendet (Stand 08:2x UTC). Ergebnis folgt mit dem nächsten Eintrag.
  - Keine Abweichung gemeldet. **Tor-Punkt 1 liegt vor.** **Tor-Punkt 2** (Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration auf `stufe14`) liegt vor bis auf den Aussagen-Abgleich.
- **S14-R1-B Wegdatei Steigung:** Pull Request 640, Merge `c227e94` auf `stufe14` (07:41:45 UTC; Commit `d7b9507` 07:41:12 UTC). `lean/prosa/s14_steigung_weg.md`: 9 Schritte, 11 Abweichungen zwischen Prosa und Lean in der Datei festgehalten (maßgeblich ist Lean).
- **S14-R1-C Übersicht Yang + 1:** Pull Request 641, Merge `4e97c13` auf `stufe14` (07:42:22 UTC; Commit `ccfd2aa` 07:41:25 UTC). `lean/prosa/s14_yang_plus_one_uebersicht.md`. **Tor-Punkt 3 liegt vor** (beide Wegdateien).
- **S14-R1-D Literaturwache** mit Zusatzfrage: Pull Request 642, Merge `472e9b3` auf `main` (07:42:09 UTC; Commit `4b35dcc` 07:41:30 UTC). Nach Angabe des Orchestrators: kein Fund für Abbruchregel 3, kein Teilfund; nicht erreichbar waren ECCC, `www.mathnet.ru`, `palomar-registry.org` und `hexagonmath.org`. **Tor-Punkt 5 liegt vor.**
- **Tor-Punkt 4** (Wegprüfung) offen.
- **Verbrauch Runde 1:** 4 Threads, 0 Subagenten der Threads, 0 Fremdmodell-Anfragen. Dauer aus Git: vom Start-Eintrag (Merge `331e17b`, 07:33:06 UTC) bis zur letzten Lieferung (`8eaf2bf`, 08:09:04 UTC) etwa 36 Minuten, bis zum letzten Merge der Runde (`53a7cb1`, 08:20:54 UTC) etwa 48 Minuten. **Stufe 14 bisher:** 1 von 5 Runden, 5 Threads (vor Runde 1: 1, Runde 1: 4), 0 von 3 Fremdmodell-Anfragen.
- Kein Statuswechsel. Zwischenaussagen ohne Status.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `lean/` auf `main`, alles unter `erkundung/`, `ergebnisse/`, `README.md`, `pruefvermerke/`.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsechsundsiebzigster Teil: Lesenotiz zum Ergänzungstest, Auftrag zur Ausnahmegerade

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/abflachung-bloecke/allgemein/pruefung-antigravity-ergaenzung.md` zu Antigravitys Bericht (PR #646). Zwei Skripte hat der Chat in Claude Science neu ausgeführt, die Ausgaben sind zeilengleich. Einordnung: Der lineare Ergänzungstest besteht auch dort, wo der exakte Rang bekannt ist und eine Ergänzung ausschließt; als alleiniges Kriterium trägt er nicht.
- **Auftrag an Antigravity** `erkundung/steigung-150-31/auftrag-antigravity-ausnahmegerade.md`: gezielte Suche nach Verfahren im kleinsten Fall der Rangschranke mit langer Ausnahmegerade.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsiebenundsiebzigster Teil: ChatGPT zur Restlücke des Atomtests

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-atomtest-iteration.md`. Eine der beiden Normalformen im kleinsten Fall der Rangschranke ist nach ChatGPT über jedem Körper ausgeschlossen; den Kernschluss hat der Chat nachgelesen und das Skript des lokalen Versuchs in Claude Science neu ausgeführt, die Ausgabe stimmt.
- **Auftrag an Antigravity zur Ausnahmegerade** an die neuen notwendigen Bedingungen angepasst (vor seinem Start).
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertachtundsiebzigster Teil: Opus-Gegenlesung des Atomtests, zweiter Auftrag an Opus

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-opus-gegenlesung-atomtest.md` zu Opus' Gegenlesung (PR #645): Der Sieben-Faser-Test trägt; zwei Begründungslücken, keine Fehler im Ergebnis.
- **Auftrag an Opus** `erkundung/steigung-150-31/auftrag-opus-gegenlesung-iteration.md`: Gegenlesung von ChatGPTs Folgebericht, vor allem der dualen Regel und des Ausschlusses einer Normalform.
- Logbuchzweige auf den Stand von `main` gebracht (Konflikt durch Einträge der laufenden Stufe), ohne deren Einträge zu ändern.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertneunundsiebzigster Teil: Auftrag zur Rangschranke über mehrere Blöcke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auftrag an ChatGPT** `erkundung/steigung-150-31/auftrag-chatgpt-rangschranke-bloecke.md`: die Werkzeuge aus dem Atomtest (duale Regel, Lokalisierung) auf mehrere Stabilisatorblöcke übertragen, mit dem Ziel einer mitwachsenden Schranke im reinen Defektstratum.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Stufe 14, Runde 2 und Tor (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **Nachtrag Runde 1, Läufe auf dem Kopf `53a7cb1` von `stufe14`** (aus den Job-Logs):
  - **Bau mit Axiom-Bericht:** Lauf 47779516636, Job 146494794024, success (08:20:57–08:27:27 UTC). Log wörtlich: „commit: 53a7cb11ee5c6d661b16f971ead0481af149d385“, „shared definitions and imports identical in all seven statement files“, „Build completed successfully (5563 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 8 declaration(s) and 8 token(s) in the statement files (…)“, „AXIOM-RESULT|YangBounds.lower_bound_slope_1647_340|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.yang_plus_one_from_twelve|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.rank_three_two_yang_plus_one|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.rank_three_two_slope_1647_340|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=183“.
  - **Comparator:** Lauf 47779516789, Job 146494794425, success (08:20:57–08:47:45 UTC). Log wörtlich: „CHECKED COMMIT: 53a7cb11ee5c6d661b16f971ead0481af149d385“; „COMPARATOR-SUMMARY|…|OK“ für die sieben Paare 444, 327, fam, fam3, 328, slope und bundle (`MatMulRank.ChallengeBundle` / `MatMulRank.SolutionBundle`).
  - **Zweitlauf:** Lauf 47779516656, Job 146498775430, gestartet 08:28:52 UTC; beim Eintrag (gegen 09:15 UTC) noch nicht beendet. Ergebnis folgt mit dem nächsten Eintrag.
- **S14-R2-A Aussagen-Abgleich (Prüfer):** Pull Request 651 an `main` (`pruefvermerke/S14-R2-A.md`, Commits `1ec839b` 08:27:10 UTC und `80e9007` 08:27:19 UTC). Gegenstand `lean/MatMulRank/ChallengeBundle.lean` bei `53a7cb1`; die Datei hat dort und auf dem Kopf von `stufe14` sha256 `56465c5d7a8b077aa37edcf46316861dcb31265ea163dd38b404f19f9d730f2f`, gleich ihrer Quelle (von der Schreibhand nachgerechnet). Ergebnis nach Angabe des Orchestrators: beide Sätze „bestätigt“, je für sich, keine Annahme an die Charakteristik. Offenlegung des Prüfers: eingeblendet waren `MEMORY.md`, der Eintrag `pruefer-abgleich-s1-20.md` und `CLAUDE.md`; kein fremdes Urteil zur selben Frage gesehen. **Gültig nach der Regel im Stufenabschnitt** (Entscheidung von Justus vom 06.12.2026, 22:02:02 UTC; Feststellung des Orchestrators). Der Merge wurde vom Berechtigungssystem abgelehnt; der Orchestrator sammelt ihn für Justus.
- **Aussagen-Abgleich (GPT 6.2 Sol, high, Batch):** Auftrag `openrouter:batch-1796631900-CD84PAZ34dCZ3SQsG7T7`, Datei `ChallengeBundle.lean` bei `53a7cb1`. Antwort `pruefvermerke/openrouter/S14-R2-sol-aussagen-abgleich.md` (Commit `20e6605`, 08:36:01 UTC), wörtlich: „Satz 1 — `MatMulRank.rank_three_two_yang_plus_one`: bestätigt.“, „Satz 2 — `MatMulRank.rank_three_two_slope_1647_340`: bestätigt.“, „Die einzige Instanzannahme an `K` ist `[Field K]` … Insbesondere sind Körper der Charakteristik `2` eingeschlossen.“, „Abweichungen von der Wortfassung: keine“. Kosten laut OpenRouter 0,01 US-$.
- **Tor-Punkt 2 liegt vor** (Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration auf `stufe14` und Aussagen-Abgleich durch beide Leser, je beide Sätze bestätigt).
- **S14-R2-B Wegprüfung (Prüfer):** Pull Request 652 an `main` (`pruefvermerke/S14-R2-B.md`, Commit `647d360` 08:30:29 UTC). Nach Angabe des Orchestrators: keine Stelle, an der ein Schritt nicht folgt; K1 bis K12 knapp begründet. Merge vom Berechtigungssystem abgelehnt, gesammelt für Justus.
- **Wegprüfung (GPT 6.2 Astra, high, Batch):** Auftrag `openrouter:batch-1796631901-M1CkY4lP0xVbVfPOMU3H`. Antwort `pruefvermerke/openrouter/S14-R2-astra-wegpruefung.md` (Commit `a837e21`, 09:07:44 UTC), wörtlich: „In den Schlussketten zu den beiden Endsätzen finde ich keine Stelle der Art (1): Beide Endsätze folgen aus den angegebenen Voraussetzungen.“ Unter „(1) Was nicht folgt“ nennt die Antwort zwei bestimmte Stellen, je als stärkere Lesart einer Formulierung: `lean/prosa/s14_steigung_weg.md` **Schritt 15d** („seine Dimension ist ν(λ)“ gilt für den enthaltenen Unterraum, für das ganze Bild nur als Untergrenze; „Genau diese Untergrenze braucht 15d; seine behauptete Ungleichung folgt.“) und `lean/prosa/s14_yang_plus_one_uebersicht.md` **§2.3** („B-037 um eins stärker“ gilt für die rechte Seite beim Vergleich mit 5R, nicht als logisch stärkere Rangschranke; „Die im Beweis benutzte Folgerungsrichtung ist richtig.“). Kosten laut OpenRouter 0,26 US-$. Nach Protokoll (Wegprüfung) vergleicht ein Auftrag der nächsten Runde beide Stellen mit der Lean-Aussage des Schritts und berichtigt die Wegdatei oder hält fest, warum die Stelle trägt.
- Beide Antworten der Fremdmodelle liegen mit Pull Request 656 (Zweig `s14-r2-fremdmodelle`, nur die zwei Dateien unter `pruefvermerke/openrouter/`) auf `main`, Merge `22c7191`.
- **Tor-Punkt 4 liegt vor** (Wegprüfung durch beide Leser). **Tor nach Runde 2 erreicht** (Feststellung des Orchestrators): alle fünf Punkte liegen vor.
- **Verbrauch Runde 2:** 2 Threads (S14-R2-A, S14-R2-B), 0 Subagenten der Threads, 2 Fremdmodell-Anfragen (Sol 0,01 US-$, Astra 0,26 US-$, zusammen 0,27 US-$). Dauer aus Git: vom Ende der Runde 1 (Merge `53a7cb1`, 08:20:54 UTC) bis zur letzten Lieferung (`a837e21`, 09:07:44 UTC) etwa 47 Minuten.
- **Verbrauch bis zum Tor:** 2 von 5 Runden; 7 Threads (vor Runde 1: 1, Runde 1: 4, Runde 2: 2), 0 Subagenten der Threads; 2 von 3 Fremdmodell-Anfragen (zusammen 0,27 US-$), die zweite Anfrage an Sol nicht gestellt. Dauer aus Git: Startnachricht 07:25:49 UTC bis zur letzten Lieferung der Runde 2 (09:07:44 UTC), etwa 1 Stunde 42 Minuten.
- **Kein Statuswechsel.** Beide Endsätze bleiben vermutet bis zum Schlusslauf. Zwischenaussagen ohne Status.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `lean/` auf `main`, alles unter `erkundung/`, `ergebnisse/`, `README.md`.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertachtzigster Teil: Opus-Gegenlesung des Grad-1-Ausschlusses

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-opus-gegenlesung-iteration.md` zu Opus' zweiter Gegenlesung (PR #654): Alle Kontrollpunkte tragen; die duale Regel und die Zerlegung aus den Ausgabeidentitäten sind damit von zwei Modellfamilien gelesen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hunderteinundachtzigster Teil: ChatGPT zur Rangschranke über mehrere Blöcke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/steigung-150-31/quadratisch/chatgpt-rangschranke-bloecke.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-rangschranke-bloecke.md`. Urteil offen; neue Strukturaussagen für beliebig viele Blöcke. Die Rechteckregel und das Kopienargument hat der Chat nachgelesen, das Skript in Claude Science neu ausgeführt, die Ausgabe stimmt.
- Logbuchzweig auf den Stand von `main` gebracht (Konflikt durch Einträge der laufenden Stufe), ohne deren Einträge zu ändern.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.
- Neuer Auftrag an ChatGPT zum globalen Preis der aktiven Blöcke: `erkundung/steigung-150-31/auftrag-chatgpt-globale-kopplung.md`.

## 07.12.2026 · Stufe 14, Runde 3, Zwischenstand: Zweitlauf auf 53a7cb1, Merges von PR 651 und 652, S14-R3-B (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **Zweitlauf auf `53a7cb1`** (Nachtrag zu Runde 1): Lauf 47779516656, Job 146498775430, success (08:28:52–09:27:24 UTC). Log wörtlich: „CHECKED COMMIT: 53a7cb11ee5c6d661b16f971ead0481af149d385“, „olean/ilean/trace files in fresh checkout: 0“, „Build completed successfully (5563 jobs).“, „L4C-SUMMARY|checked=144|ok=144|failed=0“, „'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]“, „'MatMulRank.rank_three_two_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]“, ebenso `MatMulRank.yang_plus_one_from_twelve` und `YangBounds.lower_bound_slope_1647_340`. Die Zeilen „L4C-FRESH|…|exit=0“ nennen `YangBounds.Transponiert444`, `MatMulRank.Solution327`, `SolutionFamily`, `SolutionFamily3`, `Solution328` und `SolutionSlope40283`, **nicht** `MatMulRank.SolutionBundle`; die Prüfung im frischen Checkout erfasst die Bündeldatei auf diesem Stand also noch nicht eigens (der Orchestrator hat S14-R3-A Änderungen an `zweitlauf.yml` erlaubt). Die Zeile „lines with 'error': 13“ zählt Treffer ohne Groß-/Kleinschreibung, hier Namen wie `SlopeErrorSpace` und `error_space_dimension` und eine Warnung von Node; der Bau ist vollständig.
- **Pull Request 651** (S14-R2-A, `pruefvermerke/S14-R2-A.md`) auf `main` gemergt: `3bb3c84`, 09:17:53 UTC. **Pull Request 652** (S14-R2-B, `pruefvermerke/S14-R2-B.md`) auf `main` gemergt: `d60d3e2`, 09:18:09 UTC. Beide nach Ablehnung durch das Berechtigungssystem gesammelt; je nur die eine Datei.
- **Runde 3, S14-R3-B (zwei Stellen der Wegprüfung):** Pull Request 658, Merge `f6c318b` auf `stufe14` (09:11:59 UTC); geändert nur `lean/prosa/s14_steigung_weg.md` und `lean/prosa/s14_yang_plus_one_uebersicht.md`. Nach Angabe des Orchestrators: Schritt 15d auf „Dimension mindestens ν(λ)“ berichtigt, §2.3 auf „gleichwertig zu B-037“ berichtigt, keine Abweichung von Lean. Damit sind beide von GPT 6.2 Astra genannten Stellen behandelt.
- **S14-R3-A** (Schlusslauf, Probe über `ZMod 2` und `ZMod 3`, Abhängigkeitsliste) läuft noch. Der Orchestrator hat dem Auftrag zusätzlich `.github/scripts/s14_dependencies.lean` und Änderungen an `.github/workflows/zweitlauf.yml` erlaubt.
- Kein Statuswechsel. Verbrauch, Dauer und Abschluss der Runde 3 folgen mit dem nächsten Eintrag.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `lean/` auf `main`, alles unter `erkundung/`, `ergebnisse/`, `README.md`.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertzweiundachtzigster Teil: Antigravity zur langen Ausnahmegeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/steigung-150-31/quadratisch/pruefung-antigravity-ausnahmegerade.md` zum Antigravity-Bericht aus PR #663. Nullmessung im Zielprofil, kein Verstoß gegen die Rangschranke. Rechenblock 1 in Claude Science neu ausgeführt, die Ausgabe stimmt.
- **Auftrag** `erkundung/steigung-150-31/auftrag-chatgpt-globale-kopplung.md` angepasst: Ergebnis der Suche, Überschuss-Weg, Charakteristik 2 gleichrangig mit Verwertung bei 2 = 0.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertdreiundachtzigster Teil: ChatGPT zum globalen Preis der aktiven Blöcke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/steigung-150-31/quadratisch/chatgpt-globale-kopplung.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-globale-kopplung.md`.
  - Urteil offen in beiden Charakteristiken, das Abbruchkriterium des Auftrags ist ausgelöst.
  - Die Erhaltungsidentität GK1 hat der Chat nachgerechnet.
  - Beide Skripte in Claude Science neu ausgeführt, die Ausgaben stimmen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertvierundachtzigster Teil: Aufträge zum Diagonalkern in Charakteristik 2

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **LP der Grenzanalyse** (Anhang A) in Claude Science mit Zusatzzeilen zu δ_T ausgeführt, Modell über jedem Körper.
  - δ_T ≤ N gibt 63/13.
  - δ_T ≤ 2v oder δ_T ≤ h* + v gibt 606/125.
  - δ_T ≤ B gibt nichts.
- **Neue Aufträge:**
  - `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern.md` (ChatGPT);
  - `erkundung/char2-allgemein/auftrag-antigravity-diagonalkern-messung.md` (Antigravity).
- **Berichtigung** in der Lesenotiz `erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-globale-kopplung.md`: Die erweiterten LP-Werte gelten nur im reinen Stratum, und e_Ω ≤ EE steht schon im globalen LP.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertfünfundachtzigster Teil: Erkundungsauftrag zum Kompressionsweg

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neuer Auftrag an ChatGPT:** `erkundung/auftrag-chatgpt-kompression.md`. Er betrifft den Kompressions- und Induktionsweg aus Wegekarte §6.4. Darin: Analogie zu ⟨2,2,m⟩, Eliminationsrate statt fester Rate 5, Gegenprobe an den Hopcroft–Kerr-Verfahren, Abbruchkriterium.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsechsundachtzigster Teil: GitHub-Abgleich vor der nächsten Palomar-Einreichung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/literatur/github-abgleich-2026-12-07.md`. Darin der erste Abgleich von ChatGPT (von Justus übergeben) und eine eigene GitHub-Codesuche des Chats; fremde Repos nur gelesen.
- **Ergebnis:** Für 1647/340 und Yang + 1 ab m = 12 wurde kein Vorläufer gefunden. Das ist kein Neuheitsbeleg. Gefunden wurde eine frühere unabhängige Lean-Formalisierung von Yangs Schranke ⌈(24m+2)/5⌉ über jedem Körper (`Sergio280/lean-kronecker-tensor-rank`, Oktober 2026). Sie ist im Repo bisher nicht erwähnt.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/`, `lit/` und `palomar/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsiebenundachtzigster Teil: ChatGPT zum Kompressionsweg

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/chatgpt-kompression.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/pruefung-chatgpt-kompression.md`.
  - Urteil (c): exaktes Trägerkriterium für Spaltenrestriktionen, kein Mechanismus über 24/5.
  - Gegenprobe an den HK-Dateien: Verlustfreier Abbau gelingt nur bei m = 6.
  - Schlupf-Identität und Notwendigkeit des Kriteriums hat der Chat nachgerechnet. Das Suchskript (Node) neu ausgeführt, Ausgabe identisch.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertachtundachtzigster Teil: ChatGPT zum B-Anteil des Diagonalkerns

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/char2-allgemein/chatgpt-diagonalkern.md` (ChatGPT, von Justus übergeben) mit Lesenotiz `erkundung/char2-allgemein/pruefung-chatgpt-diagonalkern.md`.
- **Inhalt:** neue Zeile in Charakteristik 2 für den Kern des Dreieckszeugen, über einen Hasse-Lift zweiter Ordnung und die Überlappungsdimension ℓ₀. Im LP der Grenzanalyse steigt die Grenze über jedem Körper von 591/122 auf 1347/278.
- **Nachgerechnet** hat der Chat die Identität für ℓ₀ und die Zusammensetzung der Zeilen. LP-Skript und lokales Modell in Claude Science neu ausgeführt, die Ausgaben sind identisch. Die Herleitung ist nicht gegengelesen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Stufe 14, Runde 3: Schlusslauf, B-040 und B-041 nach 5.1, Ende der Stufe (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **S14-R3-A Schlusslauf, Probe, Abhängigkeitsliste:** Pull Request 659, Merge `524a01153db16befde4d6dfaa6c9714e5d729554` auf `stufe14` (10:25:10 UTC; Commits `ae22a4c` 09:12:15 UTC und `d256f2d` 10:15:39 UTC). Geändert: `.github/scripts/s14_probe.lean`, `.github/scripts/s14_dependencies.lean` (neu), `.github/workflows/lean-project.yml`, `.github/workflows/zweitlauf.yml` (vom Orchestrator erlaubt) und `lean/prosa/s14_abhaengigkeiten.md` (neu). Keine Lean-Datei unter `lean/` geändert (in Git nachgesehen, `53a7cb1..524a011` berührt unter `lean/` nur Dateien unter `lean/prosa/`).
- **Prüfsumme der Aussagen-Datei:** `lean/MatMulRank/ChallengeBundle.lean` hat bei `53a7cb1` (gelesen von GPT 6.2 Sol und S14-R2-A) und bei `524a011` dieselbe sha256 `56465c5d7a8b077aa37edcf46316861dcb31265ea163dd38b404f19f9d730f2f` (Blob `736c37a7…0b00`), von der Schreibhand nachgerechnet; auf `stufe14` nur von `bf09b10` berührt.
- **Läufe auf `524a011`** (aus den Job-Logs):
  - **Bau mit Axiom-Bericht und Probe:** Lauf 47799953302, Job 146563143764, success (10:25:17–10:32:24 UTC). Log wörtlich: „commit: 524a01153db16befde4d6dfaa6c9714e5d729554“, „shared definitions and imports identical in all seven statement files“, Quellvergleich 13 Zeilen „PORT-COMPARE-S14 … IDENTICAL“ (dazu die 19 aus Stufe 13), „Build completed successfully (5563 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 8 declaration(s) and 8 token(s) in the statement files (…)“, „AXIOM-RESULT|YangBounds.lower_bound_slope_1647_340|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.yang_plus_one_from_twelve|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.rank_three_two_yang_plus_one|propext, Classical.choice, Quot.sound“, „AXIOM-RESULT|MatMulRank.rank_three_two_slope_1647_340|propext, Classical.choice, Quot.sound“, „TOTAL: STANDARD=183“. **Probe über `ZMod 2` und `ZMod 3`:** „(ZMod 2) : ∀ (m : ℕ), 12 ≤ m → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 m“, ebenso `ZMod 3`, „MatMulRank.rank_three_two_slope_1647_340 (ZMod 2) : ∀ (m : ℕ), 1647 * m ≤ 340 * MatMulRank.tensorRank (ZMod 2) 3 2 m“, ebenso `ZMod 3`, „PROBE-EXIT|0“, „PROBE-AXIOMS|MatMulRank.rank_three_two_yang_plus_one|STANDARD“, „PROBE-AXIOMS|MatMulRank.rank_three_two_slope_1647_340|STANDARD“.
  - **Zweitlauf:** Lauf 47799953871, Job 146568332611, success (10:34:21–11:50:11 UTC). Log wörtlich: „CHECKED COMMIT: 524a01153db16befde4d6dfaa6c9714e5d729554“, „olean/ilean/trace files in fresh checkout: 0“, „Build completed successfully (5563 jobs).“, „L4C-SUMMARY|checked=144|ok=144|failed=0“, „L4C-FRESH|MatMulRank.SolutionBundle|exit=0“ (neu gegenüber `53a7cb1`) und dieselben Zeilen für die sechs übrigen Lösungsdateien, „'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]“, „'MatMulRank.rank_three_two_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]“.
  - **Comparator:** Lauf 47799953436, Job 146563143868, success (10:25:22–10:47:23 UTC). Log wörtlich: „CHECKED COMMIT: 524a01153db16befde4d6dfaa6c9714e5d729554“, „56465c5d…5f2f  MatMulRank/ChallengeBundle.lean“, „COMPARATOR-RESULT|bundle|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „…|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|bundle|MatMulRank.ChallengeBundle|MatMulRank.SolutionBundle|OK“; die Paare 444, 327, fam, fam3, 328 und slope je „OK“. `lean/comparatorBundle.json` führt beide Namen in `theorem_names`.
- **Abhängigkeitsliste** `lean/prosa/s14_abhaengigkeiten.md`, erzeugt von `.github/scripts/s14_dependencies.lean` (Lauf 47787611439, Job 146521628992, auf `ae22a4c` mit denselben Lean-Dateien wie `53a7cb1`): `MatMulRank.rank_three_two_yang_plus_one` erreicht 83 Dateien, 1202 benutzte und 368 nicht benutzte Deklarationen; `MatMulRank.rank_three_two_slope_1647_340` erreicht 47 Dateien, 537 benutzte und 488 nicht benutzte. Setzt keinen Status.
- **5.1 Punkt 3 (Aussagen-Abgleich):** gültig GPT 6.2 Sol (`pruefvermerke/openrouter/S14-R2-sol-aussagen-abgleich.md`, `20e6605`, auf `main` mit `22c7191`) und Prüfer S14-R2-A (PR 651, `3bb3c84`), beide je für beide Sätze „bestätigt“, keine Annahme an die Charakteristik (Eintrag zu Runde 2).
- **Neue Nummern:** **B-040** für `MatMulRank.rank_three_two_yang_plus_one` (24·m + 7 ≤ 5·R_K(⟨3,2,m⟩) für m ≥ 12) und **B-041** für `MatMulRank.rank_three_two_slope_1647_340` (1647·m ≤ 340·R_K(⟨3,2,m⟩)), beide über jedem Körper. Angelegt `behauptungen/B-040.md`, `behauptungen/B-041.md`, Zeilen in `behauptungen/README.md`, Vermerke `pruefvermerke/B-040.md` und `pruefvermerke/B-041.md`.
- **Statuswechsel (Orchestrator):** B-040 vermutet → **geprüft** nach 5.1, auf `stufe14` bei `524a011`. B-041 vermutet → **geprüft** nach 5.1, auf `stufe14` bei `524a011`. Jeder Satz für sich, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. Eingetragen in `pruefvermerke/B-040.md`, `pruefvermerke/B-041.md`, `pruefvermerke/README.md` und in der Tabelle von `STATUS.md`. Zwischenaussagen (Bündelsatz `MatMulRank.yang_plus_one_from_twelve`, Schnitt (N1), Sätze der einzelnen Restklassen, `YangBounds.lower_bound_slope_1647_340` und die Sätze, die 2 ≠ 0 voraussetzen) erhalten keinen Status.
- **Ende der Stufe 14** (Feststellung des Orchestrators): Fertig-Kriterium erfüllt, beide Endsätze nach 5.1 geprüft. Wegdateien (`lean/prosa/s14_steigung_weg.md`, `lean/prosa/s14_yang_plus_one_uebersicht.md`), Wegprüfung (Prüfer S14-R2-B keine Stelle; GPT 6.2 Astra zwei Stellen in stärkerer Lesart, mit S14-R3-B in PR 658 berichtigt, keine Abweichung von Lean), Abhängigkeitsliste und Probe über `ZMod 2` und `ZMod 3` liegen vor. Keine Abweichung gemeldet, keine Abbruchregel gegriffen. Der Orchestrator hält an.
- **Verbrauch der Stufe 14:** 3 von 5 Runden; 9 Threads (vor Runde 1: 1, Runde 1: 4, Runde 2: 2, Runde 3: 2), 0 Subagenten der Threads; 2 von 3 Fremdmodell-Anfragen (Sol 0,01 US-$, Astra 0,26 US-$, zusammen 0,27 US-$), die zweite Anfrage an Sol nicht gestellt. Dauer aus Git und Actions: Runde 3 vom Ende der Runde 2 (09:07:44 UTC) bis zur letzten Lieferung (`d256f2d`, 10:15:39 UTC) etwa 68 Minuten, bis zum Merge von PR 659 (10:25:10 UTC) etwa 77 Minuten; die Stufe von der Startnachricht (07:25:49 UTC) bis zum Ende des Zweitlaufs auf `524a011` (11:50:11 UTC) etwa 4 Stunden 24 Minuten.
- Nicht geändert: `lean/` auf `main` (seit `adff120` unverändert), alle Dateien unter `erkundung/`, README, `ergebnisse/`, `PROTOKOLL.md`, `CLAUDE.md`. Kein Merge von `stufe14` nach `main`, keine Einreichung, keine öffentliche Nennung; beides nur nach Freigabe von Justus (Punkte 43 und 44 in `STATUS.md`). Kein Mensch vom Fach hat die Beweise gelesen.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertneunundachtzigster Teil: Gegenlesung, Trägerdaten und Literatursuche beauftragt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neue Aufträge, von Justus gewählt:**
  - `erkundung/char2-allgemein/auftrag-opus-gegenlesung-diagonalkern.md` (Opus, Gegenlesung der Diagonalkern-Zeile);
  - `erkundung/auftrag-claudecode-traeger-deltaA0.md` (Claude Code, Trägertabellen für Verfahren mit Δ_A = 0, statt Antigravity wegen dessen Kapazität);
  - `erkundung/literatur/auftrag-gemini-deep-research-gleichheitsfaelle.md` (Gemini Deep Research, Gleichheitsfälle von Abflachungsschranken).
- Fable erst, wenn ein Ansatzpunkt vorliegt. Keine Anfragen an Menschen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertneunzigster Teil: Opus-Gegenlesung des Diagonalkerns und zwei Folgeaufträge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/char2-allgemein/pruefung-opus-gegenlesung-diagonalkern.md` zur Opus-Gegenlesung aus Pull Request 673. Die Diagonalkern-Zeile trägt. Eine Begründung in DK §1 ist lückenhaft und wird durch K35a über F ersetzt, das damit ausdrücklicher Eingang wird.
- **Folgeaufträge an ChatGPT:**
  - `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern-2.md`;
  - `erkundung/auftrag-chatgpt-dk-bausteine-ungerade.md`.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hunderteinundneunzigster Teil: Auftrag zu Kompression mit Zusammenlegen und biorthogonaler Ergänzung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Anlass:** ChatGPT hat nach ungenutztem Potential im Repo gesucht. Gemeldet wurden zwei Dinge:
  - ein Abbau 40 → 35 im HK-Verfahren m = 8 durch vier Löschungen und Zusammenlegen dreier Terme mit gemeinsamem erstem Faktor (im Repo noch nicht belegt);
  - der Vorschlag, für den F₅-Kern der Blockroute eine gemeinsame biorthogonale Ergänzung zu entscheiden.
- **Neuer Auftrag:** `erkundung/auftrag-chatgpt-ergaenzung-kompression.md`.
- **Nachtrag** in `erkundung/auftrag-claudecode-traeger-deltaA0.md`: zusätzlich den Gewinn durch Zusammenlegen angeben.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertzweiundneunzigster Teil: Rückkehrzeile, DK-Bausteine und Trägertabellen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (ChatGPT) mit Lesenotiz.
  - Neue Zeile in Charakteristik 2 (RET-v). Im LP der Grenzanalyse steigt die Prosa-Steigung über jedem Körper auf 63/13.
  - Die Hauptschritte hat der Chat nachgelesen, das LP neu ausgeführt, die Ausgabe ist identisch.
- **Abgelegt** `erkundung/chatgpt-dk-bausteine.md` (ChatGPT) mit Lesenotiz. Kein Steigungsgewinn, neue Bildzählungen. Das LP neu ausgeführt, die Ausgabe ist identisch.
- **Lesenotiz** `erkundung/pruefung-claudecode-traeger-deltaA0.md` zum Bericht aus Pull Request 677. Drei Vermutungen an 24 Verfahren mit verschwindendem Δ_A. Das Skript neu ausgeführt, die Ausgabe ist zeilengleich.
- **Neuer Auftrag** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-ret.md` (Opus).
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertdreiundneunzigster Teil: Gegenlesung der Rückkehrzeile, Deep Research zu Gleichheitsfällen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/char2-allgemein/pruefung-opus-gegenlesung-ret.md` zur Opus-Gegenlesung aus Pull Request 679. Die Zeile trägt. Es gibt eine Bedingung an die Lesart von R.
- **Abgelegt** `erkundung/literatur/gemini-gleichheitsfaelle.pdf` (Gemini Deep Research) mit Notiz. Die Literatur war fast ganz schon bekannt, neu sind einige eigene Transferanalysen des Berichts.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertvierundneunzigster Teil: Messung des Diagonalkerns, Zwischenstand Kompression

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Stufe 14 auf `main`:** Pull Request 676 ist gemergt, Merge-Commit `bc7d252`, Merge-Commit-Verfahren. Auf `bc7d252` sind grün: Lean-Bau (Lauf 516), Comparator (Lauf 99) und Zweitlauf B-016 (Lauf 30). Der Zweitlauf mit lean4checker (Lauf 149) lief bei Ablage noch.
- **Lesenotiz** `erkundung/char2-allgemein/pruefung-antigravity-diagonalkern-messung.md` zum Bericht von Antigravity (Pull Request 681):
  - Für δ_T > 2v + h* liegt eine Nullmessung vor.
  - Neu ist die Familie `AltS(a, b)` mit geschlossener Form δ_T = 3t, N = v. Daraus folgt δ_T > N ab m = 1605, dort aber ungerechnet.
  - Blöcke 1 und 3 sind nachgerechnet.
  - Den Zusatzfall `AltS(1,1)` habe ich selbst gerechnet, als ersten Fall mit b > 0: Brent erfüllt, Werte wie vorhergesagt.
  - Kein Widerspruch zur RET-Zeile.
- **Abgelegt** `erkundung/chatgpt-ergaenzung-kompression.md`, Zwischenbericht von ChatGPT. Der Chat hing danach. Lesenotiz `erkundung/pruefung-chatgpt-ergaenzung-kompression.md`:
  - Das Anhangskript ist zeichengleich nachgerechnet.
  - Der früher gemeldete Abbau 40 → 35 ist nicht reproduziert.
  - Im Koordinatenraum bringt das Zusammenlegen nichts.
  - Der Projektortest ist nicht ausgewertet.
- **Auftrag** `erkundung/auftrag-claudecode-zusammenlegen-ergaenzung.md` an Claude Code, mit dem Rest aus A1/A3 und B5.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertfünfundneunzigster Teil: Zusammenlegen und Ausschlusstest, Auftrag zur Kappe 2v

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Stufe 14 auf `main`:** Auf `bc7d252` ist auch der Zweitlauf mit lean4checker grün (Lauf 149). Damit sind alle vier Läufe grün.
- **Auftrag** `erkundung/char2-allgemein/auftrag-chatgpt-zweiv.md` (Pull Request 683): Beweisversuch für δ_T ≤ 2v in Charakteristik 2 und LP für schwächere Kappen. Zeitrahmen ist höchstens ein Folgelauf, danach entscheidet Justus über 63/13 in Lean.
- **Lesenotiz** `erkundung/pruefung-claudecode-zusammenlegen-ergaenzung.md` zum Bericht von Claude Code (Pull Request 684). Ich habe alle drei Modi nachgerechnet, die Ausgaben sind zeilengleich mit dem Bericht.
  - Der Zeuge für 40 → 35 existiert im Kandidatenraum nicht.
  - Zusammenlegen bringt für k = 1 und k = 2 nichts über reines Löschen hinaus.
  - Der Projektortest aus dem Zwischenbericht ist leer. Dazu steht ein Nachtrag in `pruefung-chatgpt-ergaenzung-kompression.md`.
  - Der iterierte Biorthogonalitätsfilter schließt den F₅-Kern `m=4 alle-rkB2` für Länge 13 aus. Die Positivkontrolle an HK5 besteht.
  - Vorschlag an Justus: die Kompressionslinie als Versuch ablegen.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsechsundneunzigster Teil: Kompressionslinie abgelegt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Pull Requests 684 und 685 sind gemergt.
- Auf Beschluss von Justus ist die Kompressionslinie als Versuch abgelegt: `versuche/V-C1-kompression-zusammenlegen.md`. Der Eintrag nennt den Grund des Scheiterns und die nicht abgedeckten Teile.
- Aktiv bleibt die Kappe δ_T ≤ 2v in Charakteristik 2 (`erkundung/char2-allgemein/auftrag-chatgpt-zweiv.md`).
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertsiebenundneunzigster Teil: Kappe 2v in Charakteristik 2

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Übergabe:** neue Regel zum Zuschnitt von ChatGPT-Aufträgen (Pull Request 687). Ein Ziel pro Auftrag, höchstens zwei Teilfragen mit Abbruchregel, Rechnungen gehen an Claude Code.
- **Abgelegt** `erkundung/char2-allgemein/chatgpt-zweiv.md` mit Lesenotiz `pruefung-chatgpt-zweiv.md`. Alle Anhangsrechnungen sind nachgerechnet, die Ausgaben zeichengleich.
  - δ_T ≤ 2v + h* genügt für 606/125, hergeleitet ist die Kappe aber nicht.
  - Die neue Zeile SQY bringt mit RET nur 63/13.
  - CopyY zeigt bei festem Scherwert δ_T > 2v mit lösbarem Brent-Test, generisch dagegen nicht. Ein Beweis muss also die Bewegung in z benutzen.
- **Folgeauftrag** `erkundung/char2-allgemein/auftrag-chatgpt-zweiv-2.md`: nur die Restlücke dim 𝒟_K ≤ 2v über die Bewegung in z. Es ist der letzte Lauf zu dieser Kappe.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertachtundneunzigster Teil: zweiter Lauf zur Kappe 2v

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Abgelegt** `erkundung/char2-allgemein/chatgpt-zweiv-2.md` mit Lesenotiz `pruefung-chatgpt-zweiv-2.md`. Beide Anhangsrechnungen sind nachgerechnet, die Ausgaben zeichengleich.
  - Es gibt jetzt genaue Hasse-Tests für das Verlassen des tiefen Kerns.
  - Bei CopyY verschwindet der tiefe Kern generisch.
  - Bei AltS(1,1) bleibt er generisch erhalten, ein allgemeiner Nullschluss über die Bewegung ist damit widerlegt.
  - Die Kappe ist nicht hergeleitet. Der fehlende Schritt ist eine gemeinsame Rangkopplung.
- Nach der Absprache war dies der letzte Lauf zu dieser Kappe. Gemeinsamer Prosastand bleibt 63/13.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, hundertneunundneunzigster Teil: Astra zur Kappe im Diagonalkern, strategische Einschätzung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neue Aufträge** an Fable (Claude Code) und an Astra zur Kappe im Diagonalkern (Pull Request 690). Die Batch-Kennung steht in der Übergabe (Pull Request 691). Die Astra-Anfrage hat Justus freigegeben.
- **Abgelegt** `erkundung/char2-allgemein/openrouter/astra-zweiv.md` mit Lesenotiz `pruefung-astra-zweiv.md`.
  - Die Kappe ist nicht hergeleitet. Astra gibt eine genaue Restbilanz über zwei Scherwerte.
  - Neu und nachgerechnet: Im GA-Modell genügt für 606/125 schon δ_T ≤ (9/2)v + h*. Der LP-Lauf gibt 606/125 für 2, 3, 4 und 9/2 vor v, erst bei 5 fällt der Wert.
- **Abgelegt** `erkundung/radar/chatgpt-strategie-2026-12-07.md`, eine strategische Einschätzung von ChatGPT, von Justus weitergegeben.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage (Astra, 0,51 US-$).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, zweihundertster Teil: Fable zur Kappe im Diagonalkern

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Lesenotiz** `erkundung/char2-allgemein/claude/pruefung-fable-zweiv.md` zum Bericht von Claude Fable (Pull Request 693). Beide Skripte sind nachgerechnet, die Ausgaben zeilengleich.
  - Die Kappe ist nicht hergeleitet.
  - Neu ist der offene Schritt S: T₀ = E₀ ∩ W hat an zwei Scherwerten trivialen Schnitt. Aus S folgt 2t ≤ N + 2R.
  - Unabhängig nachgerechnet: Diese Zeile allein gibt im GA-Modell 1392/287 über jedem Körper, ohne Kappe für δ_T. Im ungeraden Modell gibt sie 747/154.
- **Folgeauftrag** an dieselbe Fable-Sitzung, nur zu S, als Text an Justus.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage. Der Fable-Lauf lief in Claude Code ohne Kosten je Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 07.12.2026 · Erkundung außerhalb der Stufen, zweihunderterster Teil: Gegenlesung der Fable-Werkzeuge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neuer Auftrag** `erkundung/char2-allgemein/auftrag-chatgpt-gegenlesung-fable-zweiv.md` (Pull Request 695).
- **Abgelegt** `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-zweiv.md` mit Lesenotiz `pruefung-chatgpt-gegenlesung-fable-zweiv.md`.
  - Die Reduktion FR (S ⇒ 2t ≤ N + 2R), FE und FP unter (G1)/(G2) tragen.
  - Eine Korrektur: Die feste Fassung bei 0 und ∞ ist für S nur hinreichend.
  - Offen sind S selbst und die Rahmenfrage zu (G1)/(G2).
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiter Teil: zweiter Fable-Lauf zu S, gesättigte Klassen bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neuer Auftrag** `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-saettigung.md` (Pull Request 697).
- **Lesenotiz** `erkundung/char2-allgemein/claude/pruefung-fable-zweiv-2.md` zum Nachtrag von Fable (Pull Request 698). Beide Skripte sind nachgerechnet, die Ausgaben zeilengleich.
  - Die Rahmenfrage ist beantwortet: Eine generische erste linke Zeile ist erlaubt, laut `Fam.frame_gen` und `K327.lemmaA_with_factor`.
  - S ist offen. Die Familie `Tri` verletzt die Zeile nur in einem angepassten Rahmen, bei generischer Zeile ist t = 0.
  - Fehlender Schritt: die Zeilenfassung T₀(x,u) ∩ T₀(y,u) = 0.
- **Abgelegt** `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` mit Lesenotiz `pruefung-chatgpt-a9-saettigung.md`.
  - Lokale Normalform gesättigter δ = 1-Klassen.
  - Für das Profil 10 × (1,3) + 1 × (1,4) ist der skalare Υ-Fall ausgeschlossen.
  - Übrig bleiben mindestens zwei nichtkommutierende Zweierblöcke.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdritter Teil: zwei Läufe zu S, Opus zu A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neue Aufträge** (Pull Request 700): zwei parallele ChatGPT-Läufe zu S (Zeilenfassung und (HH)) und eine Opus-Gegenlesung zu A₉.
- **Abgelegt** `erkundung/char2-allgemein/claude/chatgpt-s-zeilen.md` und `chatgpt-s-hh.md` mit Lesenotiz `pruefung-chatgpt-s.md`.
  - S-1: Gemeinsame Vektoren zweier Zeilen haben in jeder Zeile Grad mindestens 2. Der Bigrad (2,2) ist äquivalent zu einer Quartik-Bedingung. Offen.
  - S-2: ein Brent-Modell mit m = 9, in dem (HH) falsch ist. Dort ist G₀ = 0, also ist weder S noch die Zeile verletzt. Kontrollskript nachgerechnet.
- **Lesenotiz** `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-saettigung.md` zur Opus-Gegenlesung (Pull Request 701). Alle sieben Kontrollpunkte tragen, es gibt nur Darstellungskorrekturen. Skript nachgerechnet.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierter Teil: Astra zum Gradabstieg, Bestandsaufnahme der Kette, A₉ Typ III

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Neue Aufträge** (Pull Request 703): Astra zum Gradabstieg, ChatGPT zu A₉ Typ III, Opus zur Kette zu 63/13.
- **Astra:** Batch `openrouter:batch-1796706031-ZtHMtFtjmeoZSZ8w1C5O`, von Justus freigegeben, 0,45 US-$. Abgelegt `erkundung/char2-allgemein/openrouter/astra-s-gradabstieg.md` mit Lesenotiz.
  - Astra gibt ein Brent-Modell mit m = 420 und G₀ ≠ 0 an, in dem (Q0) und damit die Zeilenfassung (K5) falsch sind.
  - Die Zeile 2t₀ ≤ N₀ ist damit nicht entschieden.
  - Das Modell ist ungeprüft. Vorschlag: numerische Gegenprobe durch Claude Code.
- **Lesenotiz** `erkundung/char2-allgemein/pruefung-opus-kette-63-13.md` zur Bestandsaufnahme von Opus (Pull Request 704). LP-Skript nachgerechnet, zeilengleich.
  - Alle GA-Zeilen des Zertifikats stehen in Lean.
  - Für 2 ≠ 0 lässt sich 63/13 aus vorhandenen Sätzen zusammensetzen.
  - Für 2 = 0 fehlt die Rückkehrkette, geschätzt vier bis sechs Lean-Aufträge.
  - R ist in Lean eine feste gute Richtung.
- **Abgelegt** `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` mit Lesenotiz. Für das Profil 10 × (1,3) + 1 × (1,4) sind ρ = 1 und ρ = 2 ausgeschlossen. Fehlender Satz: dim C₄ ≥ 7 bei zwei Typ-III-Blöcken.
- Übergabe nachgeführt.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage (Astra, 0,45 US-$).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfter Teil: Linie zur Kappe abgelegt, Übergabe für Stufe 15

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auf Beschluss von Justus ist die Linie zur Kappe 2v + h* und zu Schritt S als Versuch abgelegt, ohne weitere Gegenlesung: `versuche/V-Z2-kappe-zwei-v.md`.
- Neue Übergabe `erkundung/stufe15-uebergabe.md` für ein frisches Chatfenster, das Stufe 15 vorbereitet. Ziel ist 63/13 über jedem Körper in Lean.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-typ3.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechster Teil: Vorbereitung von Stufe 15, Auftrag für Lean-Paket 20 und Bauplan

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/steigung-150-31/auftrag-lean-paket-20-zusammenbau.md`: Zertifikatssatz mit δ als Parameter und RET-v als Annahme, Endsatz bei 2 ≠ 0, gute Richtung mit t ≠ 0, `triangle_witness` mit 𝒟′. Noch nicht vergeben.
- Neuer Bauplan `erkundung/char2-allgemein/bauplan-rueckkehrkette.md` für die Pakete B bis E (Claude Fable 5.2 im Begleitchat): Konstanz ohne Skalenerweiterung, κ statt ∇ auf dem Quotienten, 𝒟′ statt 𝒟. Alle drei sind vom ausführenden Lean-Auftrag an der Prosa zu bestätigen.
- Ein LP-Lauf mit den Zertifikatszeilen: RET-v ohne 2ν gibt weiter 3/13. Mit δ_T = 0 geben dieselben Zeilen x/m = 102/427, also 2070/427 bei 2 ≠ 0.
- Reihenfolge nach Absprache mit Justus: erst Paket 20, dann B als Probe.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebter Teil: Lesenotiz zur Gegenlesung der Typ-III-Blöcke, Entscheidung zur Einreichung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-typ3.md` zu PR #707. Das Skript der Gegenlesung lief neu und gab dieselbe Ausgabe.
- Auftrag für Lean-Paket 20 ist vergeben.
- Entscheidung von Justus: In die Einreichung kommt nur, was über jedem Körper gilt. Der Zusatz 2070/427 bei 2 ≠ 0 entfällt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertachter Teil: Auftrag zur Gegenbeispielsuche bei den Blocksystemen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/char2-allgemein/claude/auftrag-claudecode-c4-blocksysteme.md`: Bedingungen an die Blockzerlegung allein sammeln, dann ein zulässiges Blocksystem mit dim C₄ ≤ 6 suchen. Ein Gegenbeispiel beendet die geometrische Fassung des fehlenden Satzes aus der Gegenlesung der Typ-III-Blöcke.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunter Teil: Lesenotiz zu Lean-Paket 20

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-150-31/lean/pruefung-paket-20.md` zu PR #711. Das Zertifikat steht mit δ als Parameter, ebenso der Endsatz bei 2 ≠ 0. Für 2 = 0 fehlt nur noch die Schranke für dim 𝒟′.
- Berichtigung: Die Forderung „Build in Actions“ im Auftrag zu Paket 20 passt nicht zum Workflow, der nur `lean/` baut. Die Übergabe zu Stufe 15 ist angepasst.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzehnter Teil: Gegenbeispiel bei den Blocksystemen, Aufträge für Paket B und zur Gegenlesung des Bauplans

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-claudecode-c4-blocksysteme.md` zu PR #712. Das Skript lief neu und gab dieselbe Ausgabe bis auf Laufzeiten. Die geometrische Fassung über C₄ trägt nicht.
- Neuer Auftrag an Claude Code `erkundung/steigung-150-31/auftrag-lean-paket-21-konstante-eingaben.md`: konstante fehlerfreie Eingaben und Hasse-Lift als Machbarkeitsprobe für die Rückkehrkette.
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/auftrag-chatgpt-gegenlesung-bauplan.md`: Gegenlesung von Bauplan §1 und §2 durch ein Nicht-Claude-Modell.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertelfter Teil: Gegenlesung des Bauplans durch ChatGPT

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Abgelegt unverändert: `erkundung/char2-allgemein/chatgpt-gegenlesung-bauplan.md`, mit Lesenotiz `pruefung-chatgpt-gegenlesung-bauplan.md`. Beide Vereinfachungen des Bauplans tragen: Konstanz ohne Skalenerweiterung über die Schnittstelle (B1), und κ statt ∇ gibt die ganze Abschätzung RET (11) samt H2.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzwölfter Teil: Lesenotiz zu Lean-Paket 21, Auftrag für Paket 22

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-150-31/lean/pruefung-paket-21.md` zu PR #716. Die Machbarkeitsprobe zum konstanten Eingaberaum ist bestanden, ohne G₀ und ohne Tensorprodukt.
- Neuer Auftrag an Claude Code `erkundung/steigung-150-31/auftrag-lean-paket-22-quotient.md`: (9) punktweise, H2 mit KJ als Annahme, dann KJ.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreizehnter Teil: Lesenotiz zu Lean-Paket 22, Auftrag für Paket 23

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-150-31/lean/pruefung-paket-22.md` zu PR #718. Paket C ist ganz erledigt, KJ eingeschlossen.
- Neuer Auftrag an Claude Code `erkundung/steigung-150-31/auftrag-lean-paket-23-rueckkehr.md`: Abstimmung von v und q_Y mit dem Zertifikat, dann (15) bis (19) und RET0.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierzehnter Teil: Lesenotiz zu Lean-Paket 23, Auftrag für Paket 24

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-150-31/lean/pruefung-paket-23.md` zu PR #720. Die Abstimmung von v und q_Y mit dem Zertifikat schließt ohne Lücke; RET0 steht.
- Neuer Auftrag an Claude Code `erkundung/steigung-150-31/auftrag-lean-paket-24-endsatz.md`: Fehlerkappe, RET-v und Endsätze 63/13 über jedem Körper.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfzehnter Teil: Lesenotiz zu Lean-Paket 24

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-150-31/lean/pruefung-paket-24.md` zu PR #722. Die Kette der Pakete 20 bis 24 gibt 63/13 über jedem Körper, ohne offene Annahme, nur lokal gebaut.
- Die Lean-Erkundung zur Vorbereitung von Stufe 15 ist abgeschlossen. Nächster Schritt ist der Protokollentwurf.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechzehnter Teil: Protokollentwurf für Stufe 15

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Entwurf `erkundung/stufe15-protokollentwurf.md`: vorgeschlagener Wortlaut für den Abschnitt zu Stufe 15 nach dem Muster von Stufe 14, Portierung der sechs Dateien der Pakete 20 bis 24 mit dem Endsatz 63/13, dazu Prüfsummen, Folgeänderungen und fünf offene Entscheidungen. Kein Protokolltext; beschließen kann nur Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebzehnter Teil: Protokollentwurf mit gebündelter Aussagen-Datei, Quelle Alejos26 in `lit/`

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/stufe15-protokollentwurf.md` in zweiter Fassung, nach den Entscheidungen von Justus vom 08.12.2026: eine gebündelte Aussagen-Datei mit Yang + 1 ab m = 12 und 63/13, geschrieben in der Stufe; drei Fremdmodell-Anfragen wie in Stufe 14.
- **Auf Anweisung von Justus geändert: `lit/QUELLEN.md`.** Neue Zeile Alejos26 für `Sergio280/lean-kronecker-tensor-rank`, dazu ein Nachtrag bei den offenen Quellenfragen. Gelesen wurden README und Kopf des Satzes in einem flachen Klon; nichts ausgeführt, nichts gebaut, kein Code übernommen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/` und `ergebnisse/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtzehnter Teil: Protokoll 0.17 mit Stufe 15 als Pull Request vorbereitet

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- **Auf Freigabe von Justus vom 08.12.2026 geändert: `PROTOKOLL.md` und `CLAUDE.md`.** Beschlossen ist der Text erst mit dem Merge durch Justus.
- `PROTOKOLL.md`: Version 0.17; neuer Abschnitt zu Stufe 15 nach `erkundung/stufe15-protokollentwurf.md` (zweite Fassung), Ausgangsstand `main` bei `2b69539`; dazu der Satz unter „Stufenwechsel“, das Ziel der Stufe in der Zeile 3×2×m von Abschnitt 2, die Budgetzeile und die Liste der Fortschrittsregeln in Abschnitt 6, der Sammelzweig in 11.1 und die Grenzen in 11.4.
- `CLAUDE.md`: Punkte 2 und 3 und der Absatz für den Orchestrator auf Stufe 15 umgestellt. Der Absatz nennt den zweiten Satz der Aussagen-Datei nicht beim Namen und nennt keinen Prüfstand, weil Prüfer die Datei eingeblendet bekommen.
- Gegenüber dem Entwurf im Protokolltext geändert: die Importangabe zur Portierung genauer gefasst, die Regel zur Gültigkeit nach 5.4 ausgeschrieben, der Bündelsatz als Zwischenaussage ohne Status benannt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Start der Stufe 15: Sammelzweig, Workflows und Prüfsummen der sechs Quelldateien (Schreibhand, im Auftrag des Orchestrators, in Git nachgesehen)

- **Startnachricht von Justus** am 08.12.2026 um 13:50:59 UTC im Projekt. Protokoll 0.17 liegt auf `main` (Pull Request 726, Merge `7d6e7d2`, 13:50:37 UTC). Der Orchestrator hat `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md` und `LOG.md` auf `main` neu gelesen und die Version bestätigt; die Schreibhand hat sie ebenfalls auf `main` gelesen (Kopfzeile von `PROTOKOLL.md`: „Version 0.17“).
- **Vorgaben von Justus in der Startnachricht, im Wortlaut:**
  1. „Im Aussagen-Abgleich urteilt jeder Leser über beide Sätze je für sich und prüft ausdrücklich, dass in der Aussagen-Datei keine Annahme an die Charakteristik steht.“
  2. „Die neue Lösungsdatei und MatMulRank/SolutionBundle.lean werden nirgends zusammen importiert. Lass das in Runde 1 für alle Workflows und Skripte nachsehen.“
  3. „Kein Merge von stufe15 nach main ohne meine Freigabe.“
- **Gedächtnisprüfung vor der Stufe** (Anweisung von Justus vom 25.11.2026): Index und alle 19 Einzeleinträge durchgesehen. Nichts über Behauptungen, Beweise, Ansätze, Status, Zähler, Rundenverlauf oder Ziel und Stand einer Stufe. Auf Bestätigung des Orchestrators berichtigt: im Index Version und Stufe in zwei Zeilen (0.16 zu 0.17, Stufe 14 zu Stufe 15) und der Name des Vorbereitungsthreads; der Eintrag `yang-n3-teil3-lean` nach der strengeren Lesart auf Datei und Pull Request gekürzt (er nannte Name und Aussage eines Lean-Satzes aus Stufe 1).
- **Prüfsummen der sechs Quelldateien** (Protokoll Abschnitt 3, Stufe 15). Vergleich zwischen dem Ausgangsstand `main` bei `2b69539` und dem Stand beim Anlegen des Sammelzweigs (`main` bei `7d6e7d2`, nachgesehen auch auf `origin/stufe15` bei `eb0b05e`). Alle Pfade unter `erkundung/steigung-150-31/lean/`:

| Quelldatei | SHA-256 | Zeilen | Vergleich mit `2b69539` |
|---|---|---|---|
| `paket-20/SlopeSixtyThree.lean` | `2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f` | 383 | gleich |
| `paket-20/SlopeSixtyThreeCharTwo.lean` | `03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1` | 270 | gleich |
| `paket-21/SlopeConstantInputs.lean` | `22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7` | 1020 | gleich |
| `paket-22/SlopeQuotientKappa.lean` | `57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243` | 340 | gleich |
| `paket-23/SlopeQuadraticReturn.lean` | `c975d798614636916d6ff27a3f4856ed029622127729304d63c7f891c8ffe40e` | 488 | gleich |
| `paket-24/SlopeSixtyThreeFinal.lean` | `ef43bdbc65bf0b38ef01c504179f6ffa74249412c42c76c18c2853ce1f14ad7b` | 333 | gleich |

- **Ergebnis des Vergleichs:** 6 von 6 Quelldateien sind gleich dem Ausgangsstand `2b69539`. Keine Abweichung, kein Anhalten nach Protokoll Abschnitt 3, Stufe 15.
- **Sammelzweig `stufe15`** aus `main` bei `7d6e7d2` angelegt (Kopf von `main` nach dem Merge von Pull Request 726). In die Push-Zweige der vier Workflows aufgenommen mit Pull Request 727 (`lean-project.yml`, `zweitlauf.yml`, `zweitlauf-b016.yml`, `comparator.yml`), Merge `eb0b05e` auf `stufe15` (13:53:10 UTC). Nichts sonst geändert: keine Pfadlisten, keine Schritte, keine Datei unter `lean/` oder `erkundung/`. Anpassungen für die Comparator-Konfiguration `lean/comparatorBundle6313.json`, den Vergleich der sechs Dateien mit ihren Quellen, den Vergleich des Definitionsblocks, die Probe `.github/scripts/s15_probe.lean` und `.github/scripts/lean_report.py` gehören zu den Aufträgen der Stufe; der jeweilige Auftrag nennt sie ausdrücklich.
- **Rahmen der Stufe, zur Erinnerung an die Aufträge:** `lean/` auf `main` und alle Dateien unter `erkundung/` bleiben unverändert; die Dateien aus den Stufen 13 und 14 und alle übrigen Dateien unter `lean/` bleiben unverändert, auch `MatMulRank/YangPlusOneBundle.lean`, `ChallengeBundle.lean` und `SolutionBundle.lean`; die Portierung ist zeichengleich, nichts wird gekürzt, umbenannt oder überarbeitet; Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen an `stufe15`; kein Push mit `-f`; Threads vergeben keine eigenen Subagenten (`CLAUDE.md` Regel 14). Nichts unter `erkundung/` gilt als gegeben; als gegeben gilt nur B-040. Runden 1 und 2 enthalten nur die fünf Punkte des Tors. In Stufe 15 läuft kein unabhängiger Sucher. Fremdmodell: höchstens drei Anfragen (eine an GPT 6.2 Astra für die Wegprüfung, bis zu zwei an GPT 6.2 Sol für den Aussagen-Abgleich, die zweite nur bei geänderter Aussagen-Datei). Kein Abruf mit geänderter Browser-Kennung. Kein README, keine Ergebnisseite, keine Einreichung. Einen Merge von `stufe15` nach `main` gibt nur Justus frei.
- Verbrauch vor Runde 1: 1 Thread (dieser Vorbereitungsthread), 0 Subagenten, 0 Fremdmodell-Anfragen. Dauer von der Startnachricht (13:50:59 UTC) bis zu diesem Eintrag aus den Git-Zeitstempeln.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `erkundung/`, `ergebnisse/` und `lit/`, `README.md`.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunzehnter Teil: zwei Aufträge zu A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-c4-ablage.md`: Empfehlung, ob die Route über dim C₄ ≥ 7 als Versuch abgelegt wird. Absprache mit Justus: Rät ChatGPT dazu, wird sie abgelegt.
- Neuer Auftrag an Claude Code `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-groebner.md`: Machbarkeitsprobe für ein Gröbner-Zertifikat über GF(2) zu A₉, in einer vollen Fassung und für das Restprofil, mit Abbruchregel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Stufe 15, Runde 1: Portierung, Aussagen-Datei, Wegdatei, Literaturwache (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **S15-R1-A Portierung** (Pull Request 730 an `stufe15`, Merge `bdeedbd`, 14:30:28 UTC; Bericht `lean/prosa/s15_r1_a_portierung.md`). Die sechs Dateien liegen unter `lean/YangBounds/`; auf `bdeedbd` mit `cmp` nachgesehen: 6 von 6 zeichengleich mit ihren Quellen unter `erkundung/steigung-150-31/lean/`. Bau 48079325319, Job 147522720066 (auf dem Kopf `c165244` des Pull Requests) success: „SORRY: 0“ im Bau-Log und in den Quellen, `YangBounds.lower_bound_slope_63_13` nur `propext`, `Classical.choice`, `Quot.sound`; Vergleich der sechs Dateien mit ihren Quellen im Workflow ohne „DIFFERS“; Definitionsblock in allen acht Aussagen-Dateien gleich. Der letzte Commit des Pull Requests (`3a41ea3`) ändert nur den Bericht; Bau 48080515250 dort ebenfalls success. Keine Abweichung gemeldet.
- **Vorgabe 2 von Justus** (gemeinsamer Import der neuen Lösungsdatei und `MatMulRank/SolutionBundle.lean`), nach dem Bericht S15-R1-A, Abschnitt 5: alle vier Workflows und `.github/scripts/lean_report.py` nachgesehen. Gefahr nur in `lean_report.py gen-check` und im Schritt `#print axioms` von `zweitlauf.yml`. Dagegen: Liste `EXCLUSIVE_IMPORTS` mit Abbruch in `gen-check`, neuer Unterbefehl `import-guard` und neuer Schritt in `lean-project.yml` über die erzeugte Datei, die Lean-Dateien unter `.github/scripts/` und unter `lean/`; eigene Liste `SOLUTION_MODULES_S15` mit `gen-check … s15` und `axiom-report-s15`; im Zweitlauf eine Prüfung mit `grep`. `comparator.yml` und `zweitlauf-b016.yml` ohne gemeinsamen Import. Im Lauf „IMPORT-GUARD-RESULT|OK“, keine Zeile „BOTH“. Grenze laut Bericht: `import-guard` sieht nur direkte Importe; ein indirekter gemeinsamer Import endet in Lean mit doppelter Deklaration (roter Lauf). Die getrennte Axiom-Prüfung für `SolutionBundle6313` lief noch nicht mit der echten Datei.
- **S15-R1-B Aussagen-Datei** (Pull Request 729 an `stufe15`, Merge `127d964`, 14:11:21 UTC): `lean/MatMulRank/ChallengeBundle6313.lean`, SHA-256 `6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2` (auf `bdeedbd` nachgerechnet). Lösungsdatei und Comparator-Konfiguration liegen noch nicht vor; der Aussagen-Abgleich ist nicht begonnen.
- **S15-R1-C Wegdatei** (Pull Request 732 an `stufe15`, Merge `e08ee4a`, 14:06:40 UTC): `lean/prosa/s15_steigung_weg.md`. Schritt 33c ist noch nicht mit Lean abgeglichen, weil die Lösungsdatei fehlte.
- **S15-R1-D Literaturwache** (Pull Request 731 an `main`, Merge `b8df149`, 14:02:38 UTC): kein Fund für Abbruchregel 3.
- **Tor-Punkte nach Runde 1:** 1 (Portierung), 3 (Wegdatei) und 5 (Literaturwache) liegen vor. 2 liegt nur mit der Aussagen-Datei vor, ohne Lösungsdatei, Comparator-Konfiguration und Aussagen-Abgleich. 4 (Wegprüfung) offen.
- Nach dem Merge von `bdeedbd` laufen auf `stufe15` Bau 48082218078, Zweitlauf 48082218217 und Comparator 48082218104; beim Eintrag noch nicht beendet.
- **Verbrauch Runde 1:** 4 Threads, 0 Subagenten der Threads, 0 Fremdmodell-Anfragen. Dauer aus Git: vom Start-Eintrag (Merge `9b755e5`, 13:54:16 UTC) bis zur letzten Lieferung (`3a41ea3`, 14:21:40 UTC) etwa 27 Minuten, bis zum letzten Merge der Runde (`bdeedbd`, 14:30:28 UTC) etwa 36 Minuten. **Stufe 15 bisher:** 1 Runde, 5 Threads (vor Runde 1: 1, Runde 1: 4), 0 von 3 Fremdmodell-Anfragen.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` auf `main`, `erkundung/`, `ergebnisse/` und `lit/`, `README.md`.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzwanzigster Teil: Forschungsanalyse zu m = 9 bis 11, Auftrag zu den Spektralprofilen von A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/chatgpt-forschungsanalyse-m9-11.md`: Forschungsanalyse von ChatGPT, von Justus übergeben, unverändert abgelegt. Lesenotiz `erkundung/pruefung-chatgpt-forschungsanalyse-m9-11.md`.
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-profile.md`: alle Spektralprofile von A₉ aufzählen und mit Eigenwertbudget und Produktrangfilter auf das bearbeitete Profil zurückführen oder ausschließen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundzwanzigster Teil: Route über C₄ bei A₉ als Versuch abgelegt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-c4-ablage.md` (ChatGPT, von Justus übergeben, unverändert), Lesenotiz `pruefung-chatgpt-c4-ablage.md` daneben. ChatGPT rät zur Ablage.
- Neuer Versuch `versuche/V-C4-a9-koeffizientenspann.md`, Text aus §3 des Berichts, nach Absprache mit Justus vom 08.12.2026.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundzwanzigster Teil: Spektralprofile von A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` (ChatGPT, von Justus übergeben, unverändert), Lesenotiz `pruefung-chatgpt-a9-profile.md` und Nachrechnung `pruefung-chatgpt-a9-profile.py` daneben. Die Aufzählung (195 Profile, 83 übrig) ist mit einem eigenen Programm nachgerechnet und stimmt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundzwanzigster Teil: Gegenlesung der Profil-Werkzeuge, Literaturfrage zu Eigenwertklassen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-profile.md`: Gegenlesung von (E1), (P1)/(P2), (A2)/(A3) und nachrangig (A1) aus `chatgpt-a9-profile.md`, als Grundlage für ein Lemma zu gesättigten Klassen mit Korang ≥ 2.
- Neuer Auftrag an Gemini Deep Research `erkundung/literatur/auftrag-gemini-deep-research-korang-zwei.md`: Vorbilder in der Theorie der Büschel und quadratischen Matrixpolynome, optimaler Zerlegungen kleiner Tensoren und gruppierender Beweise für ⟨n,2,m⟩.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundzwanzigster Teil: Lesenotiz zur Gegenlesung der Profil-Werkzeuge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-profile.md` zu PR #742: alle fünf Kontrollpunkte tragen, eine Begründungslücke in (A2)/(A3). Neu: Eine gesättigte Klasse mit Korang vier erzwingt ρ ≤ 2.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundzwanzigster Teil: Auftrag zur gesättigten Klasse mit Korang vier

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-korang-vier.md`: Ausschluss einer gesättigten Klasse (4,12) bei A₉, getrennt nach ρ = 2 und ρ = 1. Sie kommt in 31 der 83 übrigen Spektralprofile vor (eigene Zählung).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundzwanzigster Teil: Lesenotiz zur Gröbner-Probe, Vermerk zu Toeplitz-Rängen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-claudecode-a9-groebner.md` zu PR #745: kein Zertifikat für A₉; der direkte Weg ist zu groß, rechenbar wird es erst nach Elimination der Operatoren durch Prosa-Folgerungen. Teilergebnis nur für das Blocksystem B*.
- Vermerk in `erkundung/begleitchat-uebergabe.md`: Die Idee, Ränge der Rückkehrmatrix modulo z² und z³ als Filter zu nutzen (Block-Toeplitz-Ränge), gibt für A₉ nichts Neues, weil M(x) und Dmat an jedem Eigenwert halbeinfach sind. Ungeprüft bleibt die rechteckige Matrix π₀M(x). Kein Auftrag, Absprache mit Justus vom 08.12.2026.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundzwanzigster Teil: Korang-vier-Klasse bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` (ChatGPT, von Justus übergeben, unverändert), Lesenotiz daneben. ChatGPT schließt eine gesättigte Klasse (4,12) bei ρ = 2 und ρ = 1 aus; damit entfielen 31 von 83 Spektralprofilen. Zählung und Kapazitäten nachgesehen, Lokalisierungsschritt nicht.
- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-korang-vier.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Stufe 15, Runde 2 und Tor (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **S15-R2-A Lösungsdatei, Comparator-Konfiguration, Probe** (Pull Request 735 an `stufe15`, Merge `3b39139`, 16:09:35 UTC; Bericht `lean/prosa/s15_r2_a_loesung.md`). Läufe auf dem Kopf `0b767cf` des Pull Requests, alle success:
  - Bau 48082762843, Job 147534954526: „SORRY: 0“ im Bau-Log und in den Quellen; `YangBounds.lower_bound_slope_63_13`, `MatMulRank.yang_plus_one_from_twelve` und `MatMulRank.rank_three_two_yang_plus_one` nur `propext`, `Classical.choice`, `Quot.sound`; getrennte Axiom-Prüfung von `MatMulRank.SolutionBundle6313` („S15-CHECK|… present, separate check runs“): auch `MatMulRank.rank_three_two_slope_63_13` nur diese drei; „IMPORT-GUARD-RESULT|OK“; Probe über `ZMod 2` und `ZMod 3` „PROBE15-EXIT|0“, „PROBE15-RESULT|OK“, beide Sätze STANDARD.
  - Comparator 48082762727, Job 147534951220: „COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK“, Exporte mit beiden Namen, Gegenprobe ohne `Classical.choice` mit Exit 1 abgelehnt.
  - Zweitlauf 48082762616, Job 147534951573: „L4C-SUMMARY|checked=152|ok=152|failed=0“, „L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0“.
  - Der letzte Commit des Pull Requests (`13a6eb8`) ändert nur den Bericht. Aussagen-Datei `lean/MatMulRank/ChallengeBundle6313.lean` auf `3b39139` nachgerechnet: SHA-256 `6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2`, gleich dem Stand aus Runde 1, also seit dem Abgleich unverändert. Bau, Zweitlauf und Comparator auf `3b39139` (48102425253, 48102425468, 48102425441) liefen beim Eintrag noch.
- **S15-R2-B Prüfer, Aussagen-Abgleich** (Pull Request 736 an `main`, Merge `d8fa5ff`, 14:34:47 UTC; `pruefvermerke/S15-R2-B.md`): Satz zu Yang + 1 und Satz zu 63/13 je für sich „bestätigt“; keine Annahme an die Charakteristik, weder als Voraussetzung noch als Instanz noch in den Definitionen. Offengelegt: eingeblendet waren der Gedächtnisindex und der Einzeleintrag `pruefer-abgleich-s1-20.md`; gesehen fünf Dateinamen aus `pruefvermerke/`, keine Inhalte. Nach der Regel im Stufenabschnitt (Entscheidung von Justus vom 06.12.2026) gültig, weil der Prüfer kein Urteil zur selben Frage gesehen hat (Feststellung des Orchestrators).
- **Aussagen-Abgleich durch GPT 6.2 Sol** (`openrouter:batch-1796740377-nUDrpzIECcONvpmlZNiA`, Denkstufe high, unter 0,01 US-$; `pruefvermerke/openrouter/s15-abgleich-sol.md`): beide Sätze „bestätigt“, keine Annahme an die Charakteristik.
- **Vorgabe 1 von Justus** damit erfüllt: Beide Leser urteilen über beide Sätze je für sich und prüfen die Charakteristik ausdrücklich.
- **Offener Punkt (Befund am Rand von S15-R2-B):** Der Block der gemeinsamen Definitionen der Aussagen-Datei ist zeichengleich mit `Challenge.lean` und `ChallengeBundle.lean`, aber nicht mit dem Block in `lean/MatMulRank/Definitions.lean` (dort 45 statt 33 Zeilen), obwohl ein Kommentar dort Gleichheit nennt. Für das Urteil des Prüfers ohne Belang. Klärung in Runde 3.
- **S15-R2-C Prüfer, Wegprüfung** (Pull Request 737 an `main`, Merge `5fd041d`, 14:37:51 UTC; `pruefvermerke/S15-R2-C.md`): keine Stelle, an der ein Schritt nicht folgt. Zwei ungenaue Verweise (26h Punkt 1 und 27a, je auf 26g.1), Schritt 33c noch ohne Abgleich mit Lean, weil die Lösungsdatei fehlte.
- **Wegprüfung durch GPT 6.2 Astra** (`openrouter:batch-1796740379-UGxOllRlUSFKvv5OlPdl`, Denkstufe high, 0,35 US-$; `pruefvermerke/openrouter/s15-wegpruefung-astra.md`): Die Endungleichung folgt; drei bestimmte Stellen: 26h.1, 27a (Verweis auf 26g.1), 29a.2 (j nur auf H³ definiert, gemeint jRet), dazu eine falsche Nebenangabe in Abschnitt 1. Nach Protokoll Auftrag für Runde 3 (Vergleich mit der Lean-Aussage, Berichtigung der Wegdatei oder Begründung). Die Wegprüfung ändert keinen Status.
- Beide Antworten der Fremdmodelle vom Arbeitszweig `s15-fremdmodell` (Commits `eed40ad`, `0f3f0a6`) mit Pull Request 750 nach `main` gebracht, Merge `a2870e6`.
- **Tor nach Runde 2 erreicht** (Feststellung des Orchestrators): alle fünf Punkte liegen vor. 1 Portierung (Runde 1, PR 730); 2 Aussagen-Datei, Lösungsdatei und Comparator-Konfiguration auf `stufe15` (PR 729 und 735) mit Aussagen-Abgleich durch Prüfer und Sol; 3 Wegdatei (PR 732); 4 Wegprüfung durch Prüfer und Astra; 5 Literaturwache (PR 731). Keine Abweichung gemeldet, keine Abbruchregel.
- **Verbrauch Runde 2:** 3 Threads, 0 Subagenten der Threads, 2 Fremdmodell-Anfragen (Sol unter 0,01 US-$, Astra 0,35 US-$). Dauer aus Git: vom Ende der Runde 1 (Merge `bdeedbd`, 14:30:28 UTC) bis zur letzten Lieferung (`13a6eb8`, 15:59:28 UTC) etwa 89 Minuten, bis zum Merge von PR 735 (16:09:35 UTC) etwa 99 Minuten. **Stufe 15 bisher:** 2 Runden, 8 Threads (vor Runde 1: 1, Runde 1: 4, Runde 2: 3), 0 Subagenten der Threads, 2 von 3 Fremdmodell-Anfragen (etwa 0,36 US-$); von der Startnachricht (13:50:59 UTC) bis zum Merge von PR 735 etwa 2 Stunden 19 Minuten.
- Kein Statuswechsel. Der Satz zu 63/13 bleibt ohne Status bis zum Schlusslauf nach 5.1.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` auf `main`, `erkundung/`, `ergebnisse/` und `lit/`, `README.md`.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundzwanzigster Teil: Notiz zur Übertragung auf ⟨4,2,5⟩

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Notiz `erkundung/chatgpt-transfer-32m-auf-425.md`: Antwort von ChatGPT, ob sich Werkzeuge aus ⟨3,2,m⟩ auf die alten Restfälle zu ⟨4,2,5⟩ übertragen lassen. Merkposten für später, kein Auftrag.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundzwanzigster Teil: Lesenotiz zur Gegenlesung der Korang-vier-Klasse

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-korang-vier.md` zu PR #748: alle fünf Kontrollpunkte tragen, Korrekturen nur an Zitaten und einer Teilbegründung. Unter den übernommenen Eingängen bleiben 52 der 83 Spektralprofile von A₉.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreißigster Teil: Auftrag zu Spektralklassen mit Korang drei

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-korang-drei.md`: Klassen mit Korang drei bei A₉ ausschließen (35 der 52 übrigen Profile). Enthält einen ungeprüften Vorschlag des Begleitchats: Lokalisierung der Ω-Pfade modulo Q_β = M(β)K_β, dim Q_β = 8 − (m_β − δ_β).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinunddreißigster Teil: Bericht zu Spektralklassen mit Korang drei

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md` (ChatGPT, von Justus übergeben, unverändert), Lesenotiz daneben. Kein Ausschluss; neue ungeprüfte Bedingungen (KD1) bis (KD16), darunter: drei volle Bildblöcke einer Klasse liegen kollinear (KD11), und H_β ∩ H_γ = 0 (KD14). Fehlender Satz benannt, am konkretesten im Teilfall (3,10) mit e_β = 0.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiunddreißigster Teil: Auftrag zum Schlupfträger ohne Defektwurzel

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-schlupftraeger.md`: Teilfall (3,10) mit e_β = 0 bei A₉ ausschließen oder auf ein explizites Polynomsystem über einem Körper der Charakteristik 2 zurückführen, das später mit Singular oder msolve geprüft werden kann.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiunddreißigster Teil: Bericht zum Schlupfträger ohne Defektwurzel

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-schlupftraeger.md` (ChatGPT, von Justus übergeben, unverändert), Lesenotiz daneben. Kein Ausschluss; neue Alternative für den Fehlerträger (genau drei Punkte in Normalenrichtung oder mindestens fünf transversal), Zielpunkte defekter Geraden sind Einerblöcke außerhalb K; explizites Polynomsystem mit etwa 278 Primärvariablen für eine spätere Gröbner-Prüfung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierunddreißigster Teil: Gegenlesung der Werkzeuge für Korang drei, Fable-Auftrag zu einem einheitlichen Hebel

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-kd-st.md`: Gegenlesung von (KD1) bis (KD14) und (ST3), (ST7), (ST8).
- Neuer Auftrag an Fable über die Bridge `erkundung/char2-allgemein/claude/auftrag-fable-a9-einheitlicher-hebel.md`: einheitliches Argument gegen gesättigte Klassen mit Korang zwei und drei. Bezahlt; wird erst nach Freigabe der konkreten Anfrage durch Justus abgeschickt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfunddreißigster Teil: Lesenotiz zur Gegenlesung der Werkzeuge für Korang drei, Vermerk zur Steigung 5

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-kd-st.md` zu PR #759: alle sechs Kontrollpunkte tragen, eine Begründungslücke in (KD10).
- Fable-Batch zum einheitlichen Hebel für Korang zwei und drei abgeschickt (Freigabe von Justus, 08.12.2026): `claude:msgbatch_01PYxYZyA1ze5awsuEFeq5vb`, Stand `4da887e`, acht Dateien.
- Vermerk in `erkundung/begleitchat-uebergabe.md` zu einem Vorschlag von ChatGPT für Steigung 5: Der vorgeschlagene erste Test (Identität im Spann der gemeinsam zulässigen Rang-eins-Projektoren) ist der Projektortest aus `versuche/V-C1-kompression-zusammenlegen.md` (B) und dort als leer festgestellt; der Biorthogonalitätsfilter ist schon gelaufen.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage (Fable-Batch, Kosten stehen mit dem Ergebnis fest).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsunddreißigster Teil: Fable zum einheitlichen Hebel bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Fable-Antwort abgeholt und von der Bridge abgelegt: `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md` (Batch `claude:msgbatch_01PYxYZyA1ze5awsuEFeq5vb`, vollständig, geschätzt ~1,66 US-$). Lesenotiz daneben. Kein einheitlicher Ausschluss; die Abrechnung über alle Klassen ist die Gradidentität 23 = 23 und kann δ ≥ 2 nicht ausschließen. Neue Werkzeuge (FL), (GA), (DET); fehlende Kopplung: die Ω-Paarrelationen als Polynomidentität in x (F12-pol).
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-gegenlesung-fable-a9-hebel.md`: Gegenlesung von Fables Werkzeugen durch ein Nicht-Claude-Modell.
- Verbrauch: keine Subagenten; die Fremdmodell-Anfrage ist im zweihundertfünfunddreißigsten Teil gezählt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Stufe 15, Runde 3: Schlusslauf, B-042 nach 5.1, Ende der Stufe (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- **S15-R3-B Stellen der Wegprüfung** (Pull Request 753 an `stufe15`, Merge `f7252d9a614fcc2a799b43f64f837d5cd7ab5d34`, 16:13:43 UTC; Commit `e8200b1`, 16:13:24 UTC; Bericht `lean/prosa/s15_r3_b_wegstellen.md`): alle fünf Stellen der Wegdatei `lean/prosa/s15_steigung_weg.md` mit dem Lean-Text bei `3b39139` verglichen und berichtigt: 26h Punkt 1 und 27a (Verweis auf 26g.1, in Lean `input_of_mem_E0V` mit `hasse_mem_E0V`), 29a.2 (in Lean `jRet` und `jDiag_retTriple`), Abschnitt 1 (Matrix mit Einträgen in k nur für p und q_raw, nicht für q_z), 33c (Abgleich mit `MatMulRank/SolutionBundle6313.lean`). Keine Abweichung von Lean. Geändert nur Prosa unter `lean/prosa/` (in Git nachgesehen: `git diff 3b39139 f7252d9` berührt nur `s15_r3_b_wegstellen.md` und `s15_steigung_weg.md`).
- **S15-R3-A Schlusslauf, Abhängigkeitsliste, Definitionsblock** (Pull Request 751 an `stufe15`, Merge `77cd336`, 18:35:34 UTC; Commits `dd63426` 16:11:16 UTC, `c7553e6` 17:34:13 UTC, `9ebbf64` 18:27:38 UTC; Bericht `lean/prosa/s15_schlusslauf.md`). Geändert: `.github/scripts/s15_dependencies.lean` (neu), `.github/workflows/zweitlauf.yml` (Schritt für die Abhängigkeitsliste), `lean/prosa/s15_abhaengigkeiten.md` und `lean/prosa/s15_schlusslauf.md` (neu). Keine Lean-Datei unter `lean/` geändert.
- **Prüfsumme der Aussagen-Datei:** `lean/MatMulRank/ChallengeBundle6313.lean` hat bei `bdeedbd` (gelesen von S15-R2-B und Sol), bei `3b39139` und bei `f7252d9` dieselbe sha256 `6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2` (Blob `5e3a2428…3197`), von der Schreibhand nachgerechnet; auf `stufe15` nur von `e5477e8` (PR 729) berührt.
- **Läufe auf `f7252d9`** (aus den Job-Logs):
  - **Bau mit Axiom-Bericht und Probe:** Lauf 48103290835, Job 147608350116, success (16:14:08–16:20:34 UTC). Log wörtlich: „commit: f7252d9a614fcc2a799b43f64f837d5cd7ab5d34“, „shared definitions and imports identical in all eight statement files“, Quellvergleich 6 Zeilen „PORT-COMPARE-S15 … IDENTICAL“, „Build completed successfully (5581 jobs).“, „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“, „INTENDED: 10 declaration(s) and 10 token(s) in the statement files (…), deliberate holes, not counted above“, „AXIOM-RESULT|YangBounds.lower_bound_slope_63_13|propext, Classical.choice, Quot.sound“, „S15-CHECK|MatMulRank/SolutionBundle6313.lean present, separate check runs“, „AXIOM-RESULT|MatMulRank.rank_three_two_slope_63_13|propext, Classical.choice, Quot.sound“, „IMPORT-GUARD-RESULT|OK“, „PROBE15-EXIT|0“, „PROBE15-AXIOMS|MatMulRank.rank_three_two_yang_plus_one|STANDARD“, „PROBE15-AXIOMS|MatMulRank.rank_three_two_slope_63_13|STANDARD“, „PROBE15-RESULT|OK“, dazu „MatMulRank.rank_three_two_slope_63_13 (ZMod 2) : ∀ (m : ℕ), 63 * m ≤ 13 * MatMulRank.tensorRank (ZMod 2) 3 2 m“ und dieselbe Zeile für `ZMod 3`.
  - **Zweitlauf:** Lauf 48103290957, Job 147650325773, success (17:10:58–18:27:02 UTC). Log wörtlich: „CHECKED COMMIT: f7252d9a614fcc2a799b43f64f837d5cd7ab5d34“, „olean/ilean/trace files in fresh checkout: 0“, „L4C-SUMMARY|checked=152|ok=152|failed=0“, „L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0“, „BUNDLE-IMPORTS-S15|1“, „'MatMulRank.rank_three_two_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]“.
  - **Comparator:** Lauf 48103290864, Job 147632371030, success (16:46:26–17:17:53 UTC). Log wörtlich: „CHECKED COMMIT: f7252d9a614fcc2a799b43f64f837d5cd7ab5d34“, „6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2  MatMulRank/ChallengeBundle6313.lean“, „COMPARATOR-RESULT|bundle6313|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „…|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK“. `lean/comparatorBundle6313.json` nennt beide Namen in `theorem_names` und die drei Standard-Axiome.
- **Abhängigkeitsliste** `lean/prosa/s15_abhaengigkeiten.md`, erzeugt von `.github/scripts/s15_dependencies.lean` (Lauf 48102824498, Job 147606447922, auf `dd63426` mit denselben Lean-Dateien wie `3b39139` und `f7252d9`): `MatMulRank.rank_three_two_slope_63_13` erreicht 1145 Projektkonstanten in 61 Dateien (59 nicht erreicht), 794 benutzte und 890 nicht benutzte Deklarationen; alle sechs portierten Dateien werden erreicht, `MatMulRank/YangPlusOneBundle.lean` nicht. Setzt keinen Status.
- **Offener Punkt aus Runde 2 geschlossen** (Randbefund S15-R2-B zu `Definitions.lean`): Nach `lean/prosa/s15_schlusslauf.md` Abschnitt 5 ist der Block zwischen `-- BEGIN SHARED DEFINITIONS …` und `-- END SHARED DEFINITIONS` in `Definitions.lean` und allen acht Aussagen-Dateien bytegleich (sha256 des Blocks `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`); Unterschiede nur außerhalb der Marker (Modulkommentar, zweites `namespace` und `universe u`, die Sätze), wie bei allen Paaren seit S5-08. Nichts geändert.
- **5.1 Punkt 3 (Aussagen-Abgleich):** gültig Prüfer S15-R2-B (PR 736, `d8fa5ff`) und GPT 6.2 Sol (`pruefvermerke/openrouter/s15-abgleich-sol.md`, `eed40ad`, auf `main` mit `a2870e6`), beide je für beide Sätze „bestätigt“, keine Annahme an die Charakteristik (Eintrag zu Runde 2).
- **Neue Nummer:** **B-042** für `MatMulRank.rank_three_two_slope_63_13` (63·m ≤ 13·R_K(⟨3,2,m⟩) über jedem Körper). Angelegt `behauptungen/B-042.md`, Zeile in `behauptungen/README.md`, Vermerk `pruefvermerke/B-042.md`.
- **Statuswechsel (Orchestrator):** B-042 vermutet → **geprüft** nach 5.1, auf `stufe15` bei `f7252d9`, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf diesem Commit. Eingetragen in `pruefvermerke/B-042.md`, `pruefvermerke/README.md` und in der Tabelle von `STATUS.md`. Der Satz `MatMulRank.rank_three_two_yang_plus_one` in derselben Aussagen-Datei ist B-040 und erhält keinen zweiten Status; der Schlusslauf belegt für das neue Paar beide Namen. Zwischenaussagen (Zertifikat, Rückkehrzeile RET-v, Sätze mit Annahme an die Charakteristik, Bündelsatz `MatMulRank.yang_plus_one_from_twelve`) erhalten keinen Status.
- **Ende der Stufe 15** (Feststellung des Orchestrators): Fertig-Kriterium erfüllt, der Satz zu 63/13 ist nach 5.1 geprüft. Wegdatei (`lean/prosa/s15_steigung_weg.md`), Wegprüfung (Prüfer S15-R2-C keine Stelle; GPT 6.2 Astra drei Stellen und eine Nebenangabe, mit S15-R3-B in PR 753 berichtigt, keine Abweichung von Lean), Abhängigkeitsliste und Probe über `ZMod 2` und `ZMod 3` liegen vor. Keine Abweichung gemeldet, keine Abbruchregel gegriffen. Der Orchestrator hält an.
- **Verbrauch der Stufe 15:** 3 von 5 Runden; 10 Threads (vor Runde 1: 1, Runde 1: 4, Runde 2: 3, Runde 3: 2), 0 Subagenten der Threads; 2 von 3 Fremdmodell-Anfragen (Sol unter 0,01 US-$, Astra 0,35 US-$, zusammen etwa 0,36 US-$), die zweite Anfrage an Sol nicht gestellt. Dauer aus Git und Actions: Runde 3 vom Ende der Runde 2 (Merge `3b39139`, 16:09:35 UTC) bis zur letzten Lieferung (`9ebbf64`, 18:27:38 UTC) etwa 2 Stunden 18 Minuten, bis zum Merge von PR 751 (18:35:34 UTC) etwa 2 Stunden 26 Minuten, davon etwa 1 Stunde 16 Minuten Laufzeit des Zweitlaufs auf `f7252d9`; die Stufe von der Startnachricht (13:50:59 UTC) bis zum Ende des Zweitlaufs auf `f7252d9` (18:27:02 UTC) etwa 4 Stunden 36 Minuten, bis zum Merge von PR 751 etwa 4 Stunden 45 Minuten.
- Nicht geändert: `lean/` auf `main`, alle Dateien unter `erkundung/`, README, `ergebnisse/`, `PROTOKOLL.md`, `CLAUDE.md`. Kein Merge von `stufe15` nach `main`, keine Einreichung, keine öffentliche Nennung; beides nur nach Freigabe von Justus (Vorgabe 3 der Startnachricht; Punkte 45 und 46 in `STATUS.md`). Kein Mensch vom Fach hat den Beweis gelesen.

## 08.12.2026 · Nachtrag in STATUS.md: Merge von `stufe14` nach `main` (Schreibhand, im Auftrag des Orchestrators, in Git und Actions nachgesehen)

- Anlass: Die Zeilen zu B-040 und B-041 in der Tabelle von `STATUS.md` und der offene Punkt 43 nannten noch den Stand vom Ende der Stufe 14 („auf `stufe14`, nicht auf `main`“), obwohl `stufe14` schon nach `main` gemergt ist. Bemerkt beim Eintrag zum Ende der Stufe 15.
- In Git und Actions nachgesehen: Pull Request 676 („Stufe 14: Sammelzweig nach main“, Kopf `524a011`) ist gemergt, Merge-Commit `bc7d252c47ac1e543905a28ccbb5eb0a2b4b2704`, 07.12.2026, 14:01:44 UTC (Konto Justus42); `524a011` ist Vorfahre von `bc7d252`. Auf `bc7d252` success: Bau 47837061299, Zweitlauf 47837061349, Comparator 47837061730, Zweitlauf B-016 47837061241 (wie im Logbuch vom 07.12.2026 schon festgehalten). Protokoll 0.17 nennt den Merge in der Ausgangslage der Stufe 15.
- Geändert in `STATUS.md`: Zeilen B-040 und B-041 („auf `main` seit dem Merge von `stufe14` …“, die Läufe der Prüfung auf `524a011` bleiben genannt); Punkt 43 als erledigt markiert. Punkt 44 (öffentliche Nennung von B-040 und B-041) bleibt offen.
- Kein Statuswechsel. Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `pruefvermerke/`, `behauptungen/`, alles unter `lean/`, `erkundung/`, `ergebnisse/` und `lit/`, `README.md`.
- Verbrauch: kein neuer Thread, keine Fremdmodell-Anfrage.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenunddreißigster Teil: Fable-Auftrag zur Steigung 5

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Fable über die Bridge `erkundung/steigung-fuenf/auftrag-fable-rang-zwei-kosten.md`: ein mit m und Δ_A skalierender Kandidatensatz für die Kosten der Rang-zwei-Blöcke, mit Prüfstand an Hopcroft–Kerr-Verfahren und bekannten Gegenzeugen. Bezahlt; wird erst nach Freigabe der konkreten Anfrage durch Justus abgeschickt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtunddreißigster Teil: Gegenlesung zu Fables A₉-Hebel, Fable zur Steigung 5

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md` (ChatGPT, von Justus übergeben, unverändert), Lesenotiz daneben: (FL), (F12-pol), (FK) tragen; (DET) nur mit Basisannahme; Fano-Fall durch Unisolvenz nicht ausgeschlossen; Klasse (1,3) erzwingt r ≤ 7 außerhalb des Fano-Falls.
- Fable-Antwort zur Steigung 5 abgeholt und von der Bridge abgelegt: `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (Batch `claude:msgbatch_018es78iuHcdGZQoCLq3SckD`, vollständig, geschätzt ~2,61 US-$), Lesenotiz daneben. Kandidat Konik-Rahmen-Satz; exakter Blockkern mit m = 24, ℓ = 25 über F₂ als Hindernis für eine Kappe aus den Blockgleichungen allein; fehlende Bedingung (KR).
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage (Fable-Batch zur Steigung 5).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertneununddreißigster Teil: drei Aufträge zu Steigung 5 und A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-kern-24.md`: Fables Blockkern m = 24, ℓ = 25 über F₂ bauen, lineare Tests, Prüfung auf einen Konik-Rahmen; Positivkontrolle an einem Hopcroft–Kerr-Verfahren.
- Neuer Auftrag an ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-gegenlesung-fable-rang-zwei.md`: Gegenlesung von Fables Text zur Steigung 5.
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-f12-pol.md`: Relationsträger in Λ und (FL) außerhalb von Λ.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierzigster Teil: Übergaben nach Ende der Stufe 15

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/stufe15-uebergabe.md` und `erkundung/begleitchat-uebergabe.md` nachgeführt: Stufe 15 beendet, B-042 geprüft; Einreichung bei Palomar in einem eigenen Chatfenster. Entscheidung von Justus vom 08.12.2026: Der Palomar-Eintrag steht für sich und ist nicht an einen Zenodo-Artikel gekoppelt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundvierzigster Teil: Kern m = 24, Gegenlesung zur Steigung 5, Paarrelationen bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-kern-24.md` zu PR #768: Kern m = 24, ℓ = 25 über F₂ exakt gebaut; über F₂ kein Konik-Rahmen, aber als Kleinkörpereffekt (auch die Sechserkerne scheitern dort); über F₄ offen.
- Neue Datei `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md` (ChatGPT, unverändert), Lesenotiz daneben: alle fünf Kontrollpunkte tragen.
- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` (ChatGPT, unverändert), Lesenotiz daneben: bei ρ ≤ 2 r ≤ 7 und Λ-Paare unabhängig; Gegenstücke zu (FL) außerhalb von Λ; fehlend ein Mischrelations-Ranglemma.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundvierzigster Teil: zwei Aufträge und Übergabe an einen neuen Begleitchat

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-kern-24-f4.md`: Entscheidung, ob der Kern m = 24, ℓ = 25 über F₄ einen Konik-Rahmen trägt.
- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-f12-pol.md`: Gegenlesung von (FP1) bis (FP18).
- `erkundung/begleitchat-uebergabe.md` auf den Stand vom 08.12.2026, 20:30 Uhr gebracht; der Begleitchat wird in einem frischen Fenster fortgesetzt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundvierzigster Teil: mathematischer Stand in der Übergabe

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/begleitchat-uebergabe.md`: neuer Abschnitt „Mathematischer Stand“ (A₉ und Steigung 5: was steht, was gescheitert ist, offene Lücke, Lesereihenfolge), Stand 20:45 Uhr.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundvierzigster Teil: Gegenlesung zu kurzen Paarrelationen bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-f12-pol.md` zu PR #771 (Opus-Gegenlesung von `chatgpt-a9-f12-pol.md`): alle fünf Kontrollpunkte tragen unter den übernommenen Eingängen; bei ρ ≤ 2 r ≤ 7 und Λ-Paare unabhängig (FP9). Korrekturen an (FP4), (FP6), (FP7), (FP9) und (FP18); ρ ≤ 2 geht nur über dim 𝒞 ≤ 2 ein. Rechenblock vom Chat neu ausgeführt, gleiche Ausgabe.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundvierzigster Teil: Auftrag zum Mischrelations-Ranglemma bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-mischrelation.md`: Mischrelations-Ranglemma zu (FP18) bei ρ ≤ 2, erst r = 7 (Einheitsrelation einer äußeren Geraden), dann r ≤ 6; Abbruchregel nach Teilfrage 1.
- Lesenotiz `pruefung-opus-gegenlesung-a9-f12-pol.md` ergänzt: Die Tabelle aus DQ §3 war in PR #544 Kontrollpunkt und trägt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundvierzigster Teil: Mischrelations-Ranglemma bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` (ChatGPT, unverändert), Lesenotiz `pruefung-chatgpt-a9-mischrelation.md` daneben: beide Teilfragen nach ChatGPT konditional geschlossen, also dim R = 3 bei ρ ≤ 2 unverträglich; Werkzeuge (MR1) bis (MR7) an einer gemeinsamen Defektwurzel. Gegenlesung außerhalb von ChatGPT steht aus; Beobachtung des Chats, dass §3 den Fall r = 7 schon selbst deckt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundvierzigster Teil: Kern m = 24 über F₄

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-kern-24-f4.md` zu PR #776: Rahmen über F₄ nicht entschieden; ausgeschlossen sind Rahmen mit Zeilen nur in F₂-rationalen y-Punkten; Positivkontrolle nur mit auf F₂ beschränkten y-Punkten erfüllt; Kern-Instanz nicht gestartet. Kein weiterer Rechenlauf ohne strukturelle Aussage (Lokalisierung von Rahmen entlang der Blockzerlegung).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundvierzigster Teil: Gegenlesung der Mischrelation und Lokalisierung von Rahmen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-mischrelation.md`: Gegenlesung von (MR1) bis (MR7) und der Frage, ob §3 den Fall r = 7 schon deckt; ein Rechenblock zu (MR2) und Büscheltest erlaubt.
- Neuer Auftrag an ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-rahmen-lokalisierung.md`: Lassen sich Konik-Rahmen auf Blocksummen entlang der Summanden lokalisieren? Abbruchregel nach Teilfrage 1; Hinweis auf Shitovs Gegenbeispiel zur Direktsummen-Vermutung.
- Kein Folgelauf von Claude Code zum Kern über F₄ ohne strukturelle Aussage.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundvierzigster Teil: Lokalisierung von Konik-Rahmen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md` (ChatGPT, unverändert), Lesenotiz `pruefung-chatgpt-rahmen-lokalisierung.md` daneben: Teilfrage 1 schließt nicht. Lineare Daten zerfallen, Biorthogonalität nicht; kleinster Projektionsfehler schon bei zwei Gruppen der Breite eins (vom Chat nachgerechnet), kein Gegenbeispiel zur Lokalisierung selbst. Fehlend das Lemma (LR), eine Rangadditivität für die Etikettenräume.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfzigster Teil: Ideenhebel und Literaturauftrag zur Steigung 5

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Entscheidung von Justus vom 08.12.2026: Der Strang Steigung 5 ruht nicht; zuerst die Ideenhebel Fable und Astra.
- Neue Begleitdatei `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`: in sich geschlossene Darstellung von Problem, Konik-Rahmen, gleichwertigen Formen und gescheiterten Wegen, für Modelle ohne Repozugang.
- Neue Aufträge: an Fable `erkundung/steigung-fuenf/auftrag-fable-biorthogonalitaet.md` (Mechanismus aus (iii) und (KR) für eine skalierende Schranke), an Astra `erkundung/steigung-fuenf/auftrag-astra-biorthogonalitaet.md` (Gegenseite: (LR) und der Kern m = 24), an die Gemini-App `erkundung/steigung-fuenf/auftrag-gemini-app-konik-rahmen.md` (in Teilschritten mit OK), an ChatGPT `erkundung/literatur/auftrag-chatgpt-direktsummen.md` (Rangadditivität auf direkten Summen; Ersatz für Gemini Deep Research).
- Die Batches an Fable und Astra sind bezahlt und gehen erst nach Freigabe der einzelnen Anfrage durch Justus ab.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundfünfzigster Teil: Gegenlesung der Mischrelation bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-mischrelation.md` zu PR #783 (Opus-Gegenlesung von `chatgpt-a9-mischrelation.md`): alle sechs Kontrollpunkte tragen; bei ρ ≤ 2 dim R = 3 unverträglich für jedes r ≤ 7; §3 deckt r = 7 schon selbst. Der offene Punkt (Definition der Markierung) ist durch DQ §2 erledigt. Rechenblock vom Chat neu ausgeführt, gleiche Ausgabe.
- Nach Freigabe durch Justus abgeschickt (bezahlt, über die Bridge, Stand `adc13cb`): Fable `claude:msgbatch_01CtXG9FvN5tNoQN2eTUt9SR` (`auftrag-fable-biorthogonalitaet.md`) und Astra `openrouter:batch-1796766634-QmV6G5REe1XnQszSz3Bg` (`auftrag-astra-biorthogonalitaet.md`).
- Verbrauch: keine Subagenten, zwei Fremdmodell-Anfragen (die beiden Batches).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundfünfzigster Teil: Auftrag zu ρ = 3 bei A₉ und Berichtigung der Begleitdatei

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-rho3-ersatz.md`: Was ersetzt bei ρ = 3 die gemeinsame Defektwurzel aus (MR1)? Abbruchregel nach Teilfrage 1.
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` berichtigt nach Schritt 1 der Gemini-App: (KR) braucht zusätzlich dim G_y = dim U_y, sonst folgt (U) nicht; K_y über alle Punkte von P¹(K) ∖ {y}; projektive Punkte und Vektorkonventionen; Definition von Δ_A; Rolle von E₁₁ in Charakteristik 2. Die laufenden Batches an Fable und Astra lasen die alte Fassung; Fables Quelle (1.5) enthält die Dimensionsbedingung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.


## 08.12.2026 · Außerhalb der Stufen: Merge von `stufe15` nach `main`, Freigabe der öffentlichen Nennung, Vorbereitung der Einreichung bei Palomar (Einreichungschat, in Git und Actions nachgesehen)

Außerhalb der Stufen. Setzt keinen Status. Einreichen tut nur Justus; kein Agent ruft das Formular auf.

- **Merge von `stufe15` nach `main`:** Pull Request 767, von Justus gemergt am 08.12.2026 um 20:49:22 UTC, Merge-Commit `0c27ef28a6311ca4708bed9ceb30db35ba431bc6`. Vor dem Anlegen in Git nachgesehen (Blob-Kennungen): die sechs portierten Dateien unter `lean/YangBounds/` und die drei Bündeldateien (`ChallengeBundle6313.lean` mit sha256 `6646fdec…40e2`, `SolutionBundle6313.lean`, `comparatorBundle6313.json`) am Kopf `77cd336`, bei `f7252d9` und im Probemerge gleich, die sechs Dateien gleich ihren Quellen unter `erkundung/`; 23 Dateien, nur unter `lean/` und `.github/`, kein Konflikt. Nach dem Merge sind die drei Bündeldateien auf `main` gleich `f7252d9`.
- **Läufe auf `0c27ef2`** (aus den Job-Logs): Bau 48158147205 (Job 147803074101) success, „commit: 0c27ef28a6311ca4708bed9ceb30db35ba431bc6“, „Build completed successfully (5581 jobs).“, „SORRY: 0“ zweimal, beide Sätze der Lösungsdatei nur `propext`, `Classical.choice`, `Quot.sound`, Quellvergleich 6 von 6 „PORT-COMPARE-S15“, „IMPORT-GUARD-RESULT|OK“, „PROBE15-RESULT|OK“. Zweitlauf 48158146970 (Job 147803073608) success, „CHECKED COMMIT: 0c27ef28a6311ca4708bed9ceb30db35ba431bc6“, „L4C-SUMMARY|checked=152|ok=152|failed=0“, „L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0“, „BUNDLE-IMPORTS-S15|1“. Comparator 48158146997 (Job 147803073014) success, „COMPARATOR-RESULT|bundle6313|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „…|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK“. Zweitlauf B-016 48158146954 (Job 147803073817) success.
- **Freigabe der öffentlichen Nennung** von B-040, B-041 und B-042 durch Justus am 08.12.2026 (Nachricht im Einreichungschat, 20:37 UTC: „Freigabe für öffentliche Nennung erteilt.“). Umgesetzt mit Pull Request 779: `ergebnisse/schranken-32m.md` (neu), README (zwei Zeilen der Ergebnistabelle, Abschnitt zu den Lean-Sätzen, Stufen 13 bis 15, Quelle Alejos Zapata), Zeile 3×2×m in `PROTOKOLL.md` Abschnitt 2 ohne neue Versionsnummer, Nachträge in `STATUS.md` (Punkte 44 bis 46, Zeilen B-040 bis B-042). Vorgabe von Justus: nüchtern, kein Erstanspruch; im Text steht, dass Neuheit nicht feststeht. B-039 ist für README und `ergebnisse/` nicht freigegeben und dort nicht mit Zahl genannt.
- **Vorbereitung der Einreichung** (Pull Request 781): `lean/palomarBundle6313/formalization.yaml` nach dem Muster von `lean/palomarFamily3/`; Herkunft `original-proof` (Entscheidung von Justus), `Sergio280/lean-kronecker-tensor-rank` und `fallnlove/mm325_proof` unter `related_formalizations`. **Befund zu P-13:** Seit der letzten Einreichung lagen sieben `.lean`-Dateien ohne Modulkopf im Repo (`.github/scripts/s13_dependencies.lean`, `s14_dependencies.lean`, `s15_dependencies.lean`, `s14_probe.lean`, `s15_probe.lean`; `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoProbe.lean`, `SlopeSixteenCharTwoWzeroR1Probe.lean`). Sie sind wie `versuche/s2-19-abgleich/Check.lean.txt` in `.lean.txt` umbenannt, Inhalt gleich, mit Hinweisdateien; `lean-project.yml` und `zweitlauf.yml` nennen die neuen Namen (Zustimmung von Justus). Palomars Prüfcode (`PalomarRegistry/PalomarSubmission`, Commit `e54accd`, `scripts/source_requirements.py`) wurde gelesen, nicht ausgeführt; die Regel dort nachgebaut ergibt 242 `.lean`-Dateien ohne Befund. Der Bau auf dem Pull Request ist mit den neuen Namen grün (Lauf 48164453710, beide Proben OK); ein erster Lauf (48159496245) scheiterte am Import-Wächter, der die Programme über das Muster `*.lean` suchte, behoben mit `6c6cf85`.
- **Fremdmodelle** (jede Anfrage von Justus einzeln freigegeben, 21:14 UTC): Gemini 4 Neon, Sprachkontrolle der Metadaten, `palomar/nacharbeit/gemini/b6313-sprache.md`, etwa 0,17 US-$; GPT 6.2 Sol (high, Batch `openrouter:batch-1796764562-1LjxFGVpJ0AjSmL0uNhV`), Probelauf zu Text und Aussagen, `palomar/nacharbeit/openrouter/b6313-probelauf-sol.md`, 0,04 US-$. Beide außerhalb der Fälle von Abschnitt 5.5, auf ausdrückliche Entscheidung von Justus. Sol: beide Sätze stimmen mit den Formeln überein; berichtigt wurden die Obergrenze 5m (erst ab m ≥ 3) und der Satz zu den Rängen (für 3 ≤ m ≤ 6 trifft 63/13 den bekannten Rang 5m). Die Anmerkungen zu Docstrings der Aussagen-Datei sind nicht umgesetzt (Entscheidung von Justus): kein Fehler der Aussage, und die Datei bleibt unverändert.
- **Verbrauch:** keine Subagenten; zwei Fremdmodell-Anfragen, zusammen etwa 0,21 US-$.
- Nicht geändert: alle Dateien unter `lean/YangBounds/` und `lean/MatMulRank/`, `CLAUDE.md`, `PROTOKOLL.md` außer der genannten Tabellenzeile, `pruefvermerke/`, `behauptungen/`. Keine Einreichung.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundfünfzigster Teil: ρ = 3 bei A₉ und Literatur zur Rangadditivität

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` (ChatGPT, unverändert), Lesenotiz `pruefung-chatgpt-a9-rho3-ersatz.md` daneben: kein Ersatz für die gemeinsame Defektwurzel im Sinn von (MR1); exakte wurzelfreie Quotientengleichung (RE5) und Konsistenzoperator (RE6, RE7); Deckungsbedingung (RE9), Injektivität vom Chat nachgerechnet; kleinster offener Fall (9, 1, 0) mit leerer Defektgerade, fehlend (RE11).
- Neue Datei `erkundung/literatur/chatgpt-direktsummen.md` (ChatGPT mit Websuche, unverändert), Notiz `chatgpt-direktsummen-notiz.md` daneben: positive Fälle der Direktsummen-Additivität und Shitovs Gegenbeispiele; zu (LR) nichts Einschlägiges; Hinweis aus der Büscheltheorie auf eine Endomorphismus-Fassung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundfünfzigster Teil: Ergebnisse der Ideenhebel zur Steigung 5

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Astra-Batch `openrouter:batch-1796766634-QmV6G5REe1XnQszSz3Bg` abgeholt: `erkundung/steigung-fuenf/openrouter/astra-biorthogonalitaet.md` (vollständig, 0,48 US-$), Lesenotiz daneben. Rahmen als Rangsumme in den Originalfaktoren; Unterquotientenkriterium für Kopien; Körpererweiterung als einziger kommutativer Mischmechanismus; ein Paket gemischter Terme mit nur einer Relation lokalisiert ohne Mehrkosten. Offen: überlappende Relationen.
- Fable-Batch `claude:msgbatch_01CtXG9FvN5tNoQN2eTUt9SR`: alle 128.000 Ausgabetokens zum Denken verbraucht, kein Text (`max_tokens`), nichts gespeichert, geschätzt ~2,83 US-$. Kein Folgeauftrag nach dem Denken; ein neuer Lauf nur nach Freigabe.
- Verbrauch: keine Subagenten, keine neue Fremdmodell-Anfrage (Abholung).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundfünfzigster Teil: Fortsetzung des Fable-Laufs und Auftrag zu überlappenden Relationen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Auf ausdrücklichen Wunsch von Justus (08.12.2026) abgeschickt, bezahlt: Fortsetzung `claude:msgbatch_01BLCvXQ9uVKN5QbN8KhUnVq` des Fable-Laufs `claude:msgbatch_01CtXG9FvN5tNoQN2eTUt9SR` über `continue_from` mit der Bitte, die Antwort zu schreiben; 128.000 Ausgabetokens, Stand `adc13cb`. Abweichend von der Regel in der Übergabe (Fortsetzungen wurden am 06.12.2026 abgelehnt); das Ergebnis zeigt, ob die neutrale Bitte durchgeht.
- Neuer Auftrag an ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-lr-ueberlappend.md`: (LR) für Pakete mit mehreren überlappenden Relationen, aufbauend auf Astra §4; der Endomorphismus-Hinweis aus der Gemini-App (Kandidat 2) ist als ungeprüfter Hinweis mitgegeben.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage (Fable-Fortsetzung).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 08.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundfünfzigster Teil: Fable zur Biorthogonalität und Auftrag zum Paartest

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Fable-Fortsetzung `claude:msgbatch_01BLCvXQ9uVKN5QbN8KhUnVq` abgeholt, vollständig (~1,04 US-$, mit dem ersten Lauf zusammen ~3,87 US-$): `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md` (von der Bridge auf PR #790 abgelegt), Lesenotiz `pruefung-fable-biorthogonalitaet.md` daneben. Dreipunktrahmen sind rein linear; ab vier Punkten steckt die Zusatzinformation in den Paarsummen (Lemma C, Paarungleichung); offener linearer Satz (S3); Rechnung R1 am Sechserkern entscheidet den Kern m = 24 über F₄ für Δ_B = 0.
- Die neutrale Fortsetzung über `continue_from` wurde nicht abgelehnt; für die Übergabe festzuhalten.
- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-paartest-f4.md`: Positivkontrolle HK5, R1, Kern 24 direkt, gegebenenfalls (P3) und R2.
- Verbrauch: keine Subagenten, keine neue Fremdmodell-Anfrage (Abholung).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundfünfzigster Teil: Paartest am Kern und Lokalisierung bei überlappenden Relationen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-paartest-f4.md` zu PR #792: Positivkontrolle HK5 stimmt; R1 gibt Σ s_{ik}(6) = 26, das Zählkriterium greift nicht; (P1) scheitert am Kern m = 24 über F₄ und F₆₄ mit Dimension 8, an HK5 nicht. Bedingt auf Lemma C und (P1): kein Rahmen mit Δ_B = 0 über F₄. Teilaufrufe `hk5`, `r1`, `k24` vom Chat neu ausgeführt, gleiche Zahlen.
- Neue Datei `erkundung/steigung-fuenf/chatgpt-lr-ueberlappend.md` (ChatGPT, unverändert), Lesenotiz daneben: Paketbudget, Paketlemma P, kleine Pakete repariert; erster offener Typ fünf Terme, zwei Relationen; fehlend LR(5,2).
- Neuer Auftrag an ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-gegenlesung-fable-paarzerlegung.md`: Gegenlesung von Lemma A bis C und (P1) bis (P3).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundfünfzigster Teil: Gegenlesung der Paarzerlegung und Ergebnis der Gemini-App

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-paarzerlegung.md` (ChatGPT, unverändert), Lesenotiz daneben: alle fünf Kontrollpunkte tragen; Lemma C und (P1) gegengelesen; mit den Zahlen aus PR #792 trägt der Kern m = 24 über F₄ keinen Rahmen mit lauter Rang-eins-B_s.
- Neue Datei `erkundung/steigung-fuenf/gemini-app-konik-rahmen.md` (Gemini-App, unverändert), Notiz daneben: Begleitoperator T; unabhängige Herleitung der Paarzerlegung; offener Fall Rang-zwei-B_s als nichtkommutatives (A, B).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundfünfzigster Teil: Aufträge zu Rang-zwei-Spalten und zu den Sechserkernen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-rang-zwei-spalten.md`: Schranke (B2) für Konik-Rahmen mit Rang-zwei-B_s, Anwendung auf den Kern m = 24 über F₄. Fable als Rückfall nach Absprache mit Justus (09.12.2026).
- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-paartest-sechserkerne.md`: Schnitttest (P1) am einzelnen Sechserkern und an allen dreißig Sechserkernen über F₄ und F₁₆.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechzigster Teil: Rang-zwei-Spalten und Schnitttest an allen Sechserkernen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-rang-zwei-spalten.md` (ChatGPT, unverändert), Lesenotiz daneben: (B2) dim ∩(W_{y_i} + W_{y_k}) ≤ binom(p−2, 2)·⌊b₂/2⌋ ohne Rang-eins-Annahme; am Kern m = 24 über F₄ daher b₂ ≥ 6; die Länge 119 ist damit nicht ausgeschlossen, der Defekt wandert auf die B-Seite.
- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-paartest-sechserkerne.md` zu PR #796: alle dreißig F₂-Sechserkerne haben Schnitt 2 über F₄, F₁₆, F₆₄; der Schnitt 8 am Kern 24 sind die vier gedrehten Kopien; HK4 und HK5 Schnitt 0. Skript vom Chat neu ausgeführt, gleiche Zahlen. Der Test sieht eine Eigenschaft der Sechserkerne, nicht ℓ − m.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundsechzigster Teil: Übergabe und zwei Gegenlese-Aufträge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/begleitchat-uebergabe.md` auf den Stand vom 09.12.2026, 01:00 Uhr gebracht: neuer Abschnitt „Mathematischer Stand“ (A₉: ρ ≤ 2 ausgeschlossen, ρ = 3 offen; Steigung 5: Paarzerlegung, (B2), Kern 24, Sechserkerne), Werkzeugregeln (neutrale Fortsetzung über `continue_from`, Sol, Gemini-App), Titelregel zu tiefgestellten Ziffern, „Laufend“ neu.
- Neue Aufträge an Opus in Claude Code: `erkundung/steigung-fuenf/auftrag-opus-gegenlesung-rang-zwei-spalten.md` (B2) und `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-rho3.md` (RE1 bis RE9).
- Entscheidung von Justus (09.12.2026): Steigung 5 wird mit Ideensuche über Fable, Astra und Sol in einem neuen Chat fortgesetzt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundsechzigster Teil: Begleitdatei ergänzt, Ideensuche zur eingeengten Frage

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` um §7 (Paarzerlegung, Begleitoperator, B-Bilanz, (B2), Messungen an HK, Sechserkernen und Kern 24, Kopien, Vermutungen V1 und V2) und §8 (eingeengte Frage) ergänzt.
- Neue Aufträge zur Ideensuche: Fable `erkundung/steigung-fuenf/auftrag-fable-gemeinsame-groesse.md` (Beweisrichtung, Δ_A = 0), Astra `erkundung/steigung-fuenf/auftrag-astra-defekt-b-seite.md` (Gegenseite, Struktur von T₆), Sol `erkundung/steigung-fuenf/auftrag-sol-kandidaten.md` (Kandidaten und Quelle zu Hopcroft–Kerr über F₂). Jede Anfrage gibt Justus einzeln frei.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.


## 09.12.2026 · Außerhalb der Stufen: Merge der Pull Requests 779 und 781, Läufe auf dem Commit zur Einreichung (Einreichungschat, in Git und Actions nachgesehen)

Außerhalb der Stufen. Setzt keinen Status. Einreichen tut nur Justus; kein Agent ruft das Formular auf.

- **Merges durch Justus:** Pull Request 779 (öffentliche Nennung von B-040, B-041 und B-042) am 08.12.2026 um 22:26:30 UTC, Merge-Commit `b69ce3c`; Pull Request 781 (`lean/palomarBundle6313/formalization.yaml`, Umbenennung der sieben `.lean`-Dateien ohne Modulkopf in `.lean.txt`, Anpassung von `lean-project.yml` und `zweitlauf.yml`, Antworten von Gemini 4 Neon und GPT 6.2 Sol unter `palomar/nacharbeit/`) am 08.12.2026 um 23:37:03 UTC, Merge-Commit `350e0f21147b923ac104a7827b9063047bbd3bd5`.
- **Läufe auf `350e0f2`** (aus den Job-Logs): Bau 48188404516 (Job 147909463140) success, „commit: 350e0f21147b923ac104a7827b9063047bbd3bd5“, „Build completed successfully (5581 jobs).“, „SORRY: 0“ zweimal, `MatMulRank.rank_three_two_yang_plus_one` und `MatMulRank.rank_three_two_slope_63_13` nur `propext`, `Classical.choice`, `Quot.sound`, „IMPORT-GUARD-RESULT|OK“, „PROBE15-RESULT|OK“. Zweitlauf 48188404664 (Job 147909463927) success, „CHECKED COMMIT: 350e0f21147b923ac104a7827b9063047bbd3bd5“, „L4C-SUMMARY|checked=152|ok=152|failed=0“, „L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0“. Comparator 48188404478 (Job 147909463225) success, „COMPARATOR-RESULT|bundle6313|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „…|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK“.
- **Commit zur Einreichung:** `350e0f21147b923ac104a7827b9063047bbd3bd5`, Projekt `lean`, Comparator-Konfiguration `lean/comparatorBundle6313.json`, Metadaten `lean/palomarBundle6313/formalization.yaml`. Spätere Commits auf `main` bis `2292863` ändern keine Datei unter `lean/` oder `.github/` und keine `.lean`-Datei.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen.
## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundsechzigster Teil: Ideensuche abgeschickt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Die drei Aufträge des vorigen Teils sind von Justus ausdrücklich freigegeben (09.12.2026) und als Batch abgeschickt, Stand `c1abcfe`: Fable `claude:msgbatch_01GzPktan14gqUc1LEhn7hXi`, Astra `openrouter:batch-1796774377-GnmJR1482sh3rQIOItB8`, Sol `openrouter:batch-1796774379-o594Oni6Cv8Ra9zJoSFm`. Abholbar bis 07.01.2027 (Fable) bzw. 08.01.2027.
- Verbrauch: keine Subagenten, drei Fremdmodell-Anfragen.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundsechzigster Teil: Lesenotizen zu den Gegenlesungen von (B2) und RE

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-opus-gegenlesung-rang-zwei-spalten.md` zu PR #800: (B2-P1) trägt in allen sechs Punkten; b₂ hängt von der Basis ab, h nicht (Δ_B ≥ 2h); Kern 24 über F₄: p = 4 verlangt b₂ ≥ 16, p = 5 verlangt b₂ ≥ 6. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-rho3.md` zu PR #801: RE §§1–4 tragen; (RE11) ist gleichwertig mit dem Ausschluss des ganzen Falls (9,1,0); kleinerer fehlender Satz in Λ-Form (K₄, K₅ ohne zwei disjunkte Kanten) gäbe r ≤ 7 bei ρ = 3. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundsechzigster Teil: Antworten der Ideensuche

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Abgeholt und von der Bridge abgelegt: `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` (~1,01 US-$), `erkundung/steigung-fuenf/openrouter/astra-defekt-b-seite.md` (0,28 US-$), `erkundung/steigung-fuenf/openrouter/sol-kandidaten.md` (0,08 US-$), je mit Lesenotiz daneben.
- Fable: kein Φ; alle Rahmengrößen aus A- und B-Seite verschwinden bei Δ_A = Δ_B = 0, wo K₀ schon offen ist; Kandidat Netzkorang ν mit ℓ > m ⇒ ν ≥ 1. Astra: T₆ vermutlich aus Relationen der Produkte A_u B_u in Charakteristik 2, prüfbar über F₂. Sol: sechs Rahmenkandidaten, alle von der Basiswahl abhängig oder durch h beschränkt; Hopcroft–Kerr über F₂ nicht bestätigt.
- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-netzkorang.md`: Netzkorang und Produktrelationen an HK, Sechserkernen und Kern 24.
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-lambda-rho3.md`: A₉ bei ρ = 3, minimale Λ-Relationen mit Nebenzielgraph K₄ oder K₅ ausschließen (statt (RE11)), vorher G §2 bei ρ = 3 prüfen.
- Verbrauch: keine Subagenten, keine neue Fremdmodell-Anfrage (die drei Antworten gehören zum vorigen Teil).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundsechzigster Teil: Netzkorang und Lambda-Satz

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-netzkorang.md` zu PR #807: ν = 1 bei HK und allen Sechserkernen, ν = 5 am Kern 24; ν fällt als gesuchte Größe weg. Jeder Sechserkern hat genau die Produktrelation Σ A_u B_u = 0, und T^rel = T₆; Astras Erklärung des Schnitts bestätigt. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (ChatGPT, unverändert), Lesenotiz daneben: Λ-Satz bei ρ = 3 über Übertragung der Fernvektoren auf eine defekte Gerade (LR4 bis LR9); daraus r ≤ 7 und R ∩ F^Λ = 0, (9,1,0), (8,1,1), (8,2,0) entfallen.
- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-lambda-rho3.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundsechzigster Teil: Muster im Netzkorang

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Aufträge zum vermuteten Muster ν = c + (ℓ − m): Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-netzkorang-daten.md` (direkte Summen, Teilkerne, mehr angebaute Terme, polynomialer Kernvektor) und ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-netzkorang.md` (Mechanismus für ν ≥ 1 bei ℓ = m, Bezug zum Rahmen).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundsechzigster Teil: Ende des Netzkorangs, Lambda-Satz gegengelesen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-netzkorang.md` (ChatGPT, unverändert), Lesenotiz und Prüfskript daneben: Gegenkern m = ℓ = 3 mit ν = 0, vom Chat über F₃ und F₄ nachgerechnet.
- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-netzkorang-daten.md` zu PR #812: Muster ν = c + (ℓ − m) gebrochen, ν hängt von den C_t ab; exakte Kerne mit ℓ − m = 3 gebaut. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-lambda-rho3.md` zu PR #810: alle sechs Punkte tragen; bei ρ = 3 bleibt mit t = 1 nur (7,1,2). Skripte vom Chat neu ausgeführt, Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundsechzigster Teil: Zweitmeinung zur Steigung, nächster Fall bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` um §9 ergänzt (h statt b₂, Grenzen der Rahmengrößen, Erklärung von T₆, Scheitern des Netzkorangs, Kerne mit größerem Überschuss, Sols Liste); (B2) als gegengelesen vermerkt.
- Neue Aufträge an ChatGPT: `erkundung/steigung-fuenf/auftrag-chatgpt-zweitmeinung-steigung.md` (Ablage des Netzkorangs, verbleibende Ansätze) und `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-sieben-eins-zwei.md` (A₉, ρ = 3, Fall mit sieben Λ-Geraden, einer defekten und zwei Ausnahmegeraden).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebzigster Teil: Ablage des Netzkorangs, Literatur zu Spektralklassen, zwei Ausnahmegeraden bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-zweitmeinung-steigung.md` (ChatGPT, unverändert), Lesenotiz daneben: Netzkorang ablegen, aktive Suche nach Φ beenden, Werkzeuge behalten; Wiedereinstieg nur über ein Inzidenzlemma für (L_u).
- Neuer Versuch `versuche/V-N1-netzkorang.md` (Ablagetext von ChatGPT übernommen; Vorgehen wie bei V-C4).
- Neue Datei `erkundung/literatur/deep-research-korang-zwei.md` (Deep Research, unverändert), Notiz daneben: kein Satz zu Rangkosten je projiziertem Korang; Sättigung allein schließt Korang ≥ 2 nicht aus.
- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-eins-zwei.md` (ChatGPT, unverändert), Lesenotiz daneben: Fall mit sieben Λ-, einer defekten und zwei Ausnahmegeraden durch Außenkapazität ausgeschlossen; allgemein r ≤ 5 bei zwei Ausnahmegeraden.
- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-sieben-eins-zwei.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundsiebzigster Teil: zwei und drei defekte Geraden bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-sieben-zwei-defekte.md`: bei ρ = 3 die Fälle mit sieben Λ-Geraden und mindestens zwei defekten Geraden.
- `erkundung/literatur/deep-research-korang-zwei-notiz.md`: Werkzeug nach Angabe von Justus ChatGPT Deep Research (Gemini war fehlerhaft).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundsiebzigster Teil: drei defekte Geraden, Gegenlesung der Ausnahmegeraden, Forschungsstränge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ChatGPT, unverändert), Lesenotiz daneben: Fall mit drei defekten Geraden auf den Typ SD6 reduziert, leere defekte Geraden ausgeschlossen; fehlender Satz zur gleichzeitigen Kompensation. Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-sieben-zwei-defekte.md`.
- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-sieben-eins-zwei.md` zu PR #817: Kostenrechnung SZ5 bis SZ8 trägt.
- Neue Datei `erkundung/steigung-fuenf/chatgpt-forschungsstraenge.md` (ChatGPT, mit Kopfzeile), Notiz daneben.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundsiebzigster Teil: Inzidenzdaten für die lokale Identität

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-hk-inzidenzen.md`: Inzidenzen der Rang-eins-Terme mit den Kernräumen beider Seiten, Doppeletikett, Diagonalform und (L_u) an allen vorhandenen Verfahren mit Δ_A = 0, Gegenproben mit Δ_A > 0.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundsiebzigster Teil: Inzidenzdaten und Gegenlesung der Reduktion auf SD6

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-hk-inzidenzen.md` zu PR #821: I_M = I_A ∩ I_B an allen Daten, sechs Terme je Kernindex, Zählung Σ |I_M| ≥ 6ℓ; K₀ bei Δ_A = 0 gleichwertig mit Mittelwert von |I_M| höchstens 3/2. Berichtigung: n_u ≥ 6 gilt ohne Annahme (I). Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-sieben-zwei-defekte.md` zu PR #820: Reduktion auf SD6 trägt. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundsiebzigster Teil: Aufträge zum Inzidenzlemma und zum System SD6

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/steigung-fuenf/auftrag-chatgpt-inzidenzlemma.md`: (L_u), (I) und |I_M| ≤ 2 herleiten, Prüfstein 24m/5; dann der Mittelwert 3/2.
- Neuer Auftrag an Claude Code `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-sd6-system.md`: endliches System zum kleinsten Kostentyp von SD6 aufstellen und entscheiden.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundsiebzigster Teil: Inzidenzlemma

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-inzidenzlemma.md` (ChatGPT, unverändert), Lesenotiz daneben: (L_u) und Σ |I_M| ≥ 6ℓ tragen ohne Zusatzannahme; die termweisen Annahmen (I) und (II) sind auch doppelt exakt falsch (Basiswechsel zweier Terme mit gleichem A-Faktor in zwei HK3-Kopien); fehlender Satz (N) über eine bestmögliche Darstellung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundsiebzigster Teil: der Typ SD6

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-claudecode-a9-sd6-system.md` zu PR #825: Typ SD6 durch eine kurze Reduktion (zwei Sonderblöcke, RE8) für jede Realisierung leer; Gröbner-Basen über GF(2) für Teilsysteme. Skript vom Chat mit SymPy 1.14.0 neu ausgeführt, Rohausgabe gleich.
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-gegenlesung-a9-sd6.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundsiebzigster Teil: Gruppenkosten

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-gruppenkosten.md`: Rang-eins-Terme nach A-Faktor gruppieren, kleinste Inzidenzsumme je Gruppe über alle Basen, Vergleich mit dem Mittelwert 3/2 und der Schranke 6ℓ, Gegenproben.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundsiebzigster Teil: Gegenlesung zum Typ SD6

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-sd6.md` (ChatGPT, unverändert), Lesenotiz daneben: Die Reduktion von Claude Code trägt in allen fünf Punkten; der Fall mit sieben Λ- und drei defekten Geraden entfällt bei ρ = 3 unter den übernommenen Eingängen; für sieben Λ-, zwei defekte und eine Ausnahmegerade fehlt die Reduktion auf zwei Fernvektoren.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtzigster Teil: zwei defekte und eine Ausnahmegerade

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-zwei-defekte-eine-ausnahme.md`: bei ρ = 3 den letzten Fall mit sieben Λ-Geraden (zwei defekte, eine Ausnahmegerade) auf SD6/SD7 reduzieren; Reichweite für r ≤ 6.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundachtzigster Teil: der Fall u_Ω ≤ 6 bei A₉

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Notiz `erkundung/char2-allgemein/claude/notiz-a9-uomega-kleiner-sieben.md`: u_Ω ≤ 6 fällt über das Spektralbudget (Σε_β = 3u_Ω − 20 ≥ 0); Quelle ist Fables einzeiliger Übertrag in `claude/fable-gegenlesung-a10.md`. Für die Wegdatei fehlt die ausgeschriebene Fassung für m = 9 mit Gegenlesung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundachtzigster Teil: zwei defekte und eine Ausnahmegerade, Gruppenkosten

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` (ChatGPT, unverändert), Lesenotiz daneben: der letzte Fall mit sieben Λ-Geraden bei ρ = 3 schließt (Außenbudget der Ausnahmegeraden erzwingt K₄ mit Blattkante; Doppelpaare führen auf zu kurze Paarrelationen oder gleiche Normalen). Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md`.
- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-gruppenkosten.md` zu PR #831: vorhandene Darstellung schon kleinste, Inzidenzsumme genau 6ℓ; die Route zu K₀ ist damit an den Daten zirkulär. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundachtzigster Teil: Bestandsaufnahme der Werkzeuge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Zwei gleichlautende Aufträge zur Bestandsaufnahme der Werkzeuge für die offenen Teilprobleme bei m = 9 bis 11 und K₀: an Claude Code `erkundung/auftrag-bestandsaufnahme-werkzeuge-claudecode.md` (ganzes Repo, höchstens zwanzig Kandidaten) und an ChatGPT `erkundung/auftrag-bestandsaufnahme-werkzeuge-chatgpt.md` (über die Wegweiser, höchstens fünfzehn Kandidaten). Vergleich der Funde danach.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundachtzigster Teil: erster offener Pakettyp der Lokalisierung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/steigung-fuenf/auftrag-claudecode-lr-fuenf-zwei.md`: Pakettyp mit fünf Termen und zwei Relationen fassen, über kleinen Körpern durchsuchen, Lagrange-Beispiel gegen die Rahmenbedingungen prüfen, Verbindung zur Paarzerlegung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundachtzigster Teil: Bestandsaufnahmen und der Fall r = 7

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/bestandsaufnahme-werkzeuge-chatgpt.md` (ChatGPT, unverändert) und Lesenotiz `erkundung/pruefung-bestandsaufnahmen-werkzeuge.md` zu beiden Bestandsaufnahmen (mit PR #835): Claude Code findet mehr und als einziges einen Kandidaten für A₉ bei r ≤ 6 (Restvektor-Schema der Mischrelation an der Paarauswertung).
- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md` zu PR #836: Ausschluss trägt; bei ρ = 3 sind damit alle Tripel mit sieben Λ-Geraden ausgeschlossen. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundachtzigster Teil: höchstens sechs Λ-Geraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-r-hoechstens-sechs.md`: Grundlagen und Einheitsrelationen bei ρ = 3 und r ≤ 6 (Fallliste nach t und e), dann das Restvektor-Schema der Mischrelation an der Paarauswertung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundachtzigster Teil: Relationsraum bei kleinem r, Pakettyp der Lokalisierung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ChatGPT, unverändert), Lesenotiz daneben: Unabhängigkeit der Λ-Paarzeilen für jedes r; äußerer Quotient und Trägerkriterien; jede Relation hat mindestens fünf aktive Geraden; Defekt-Einheitsrelation bei r ≤ 3 ausgeschlossen, bei r = 4 bis 6 nicht erzwungen; fehlender Satz für den kleinsten Fall mit sechs Λ-Geraden.
- Neue Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-lr-fuenf-zwei.md` zu PR #839: Gegenbeispiele auf Paketebene über GF(3) bis GF(5), Einbettung offen; der Typ tritt bei Δ_B = 0 nicht auf. Skript vom Chat neu ausgeführt (ohne GF(5)), Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundachtzigster Teil: Gegenlesung der Grundlagen bei kleinem r, kleinster Fall mit Ausnahmegerade

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Opus `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-r-hoechstens-sechs.md` (RS1 bis RS7, Fallliste).
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-sechs-drei-eins.md`: bei ρ = 3 der Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden über Außenbudget und Restkoordinate; danach der Fall mit vier defekten Geraden.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundachtzigster Teil: sechs Λ-, drei defekte und eine Ausnahmegerade; Gegenlesung der Grundlagen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ChatGPT, unverändert), Lesenotiz daneben: Außenbudget gibt sechs Graphformen, Restkoordinate lokal auf der Ausnahmegeraden mit drei Typen, gemeinsamer Schnittparameter im Nichteinheitsfall; kein Ausschluss, kleinster offener Teilfall mit leeren defekten Geraden in der K₄-Form.
- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a9-r-hoechstens-sechs.md` zu PR #842: RS1 bis RS7 tragen. Skript vom Chat neu ausgeführt, Rohausgabe gleich.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunzigster Teil: System SE9, Übergabe ergänzt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag an Claude Code `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-se9-system.md`: endliches System im kleinsten Teilfall mit sechs Λ-, drei leeren defekten und einer Ausnahmegeraden aufstellen und entscheiden, zuerst nach einem kurzen Argument suchen.
- `erkundung/begleitchat-uebergabe.md`: Stand bei A₉ (ρ = 3) und Steigung 5 auf 15 Uhr ergänzt; Leitlinie zu übertragbaren Strukturlemmata nach Absprache mit Justus aufgenommen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihunderteinundneunzigster Teil: die K₄-Außenform

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Lesenotiz `erkundung/char2-allgemein/claude/pruefung-claudecode-a9-se9-system.md` zu PR #845: im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden ist die K₄-Außenform leer, ohne Einheitsrelation (lokale Starrheit an den Knoten, Graphenlemma, Zählung gegen dim R = 3). Skript vom Chat neu ausgeführt; Zahlen gleich, nur Reihenfolge einiger Beispiel-Tupel anders.
- Neuer Auftrag an ChatGPT `erkundung/char2-allgemein/claude/auftrag-chatgpt-gegenlesung-a9-se9.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertzweiundneunzigster Teil: Gegenlesung zur K₄-Außenform

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-se9.md` (ChatGPT, unverändert), Lesenotiz daneben: Reduktion von Claude Code trägt, die K₄-Außenform im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden entfällt; vier weitere Außenformen unter der Zusatzbedingung verschiedener Zielparameter, K₃ mit drei Blättern bleibt offen.
## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertdreiundneunzigster Teil: Auftrag zu Parameterkollisionen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-tau-kollisionen.md`: ein Ziel, ob die Kollisionstypen der Zielparameter in vier Außenformen des Falls mit sechs Λ-, drei defekten und einer Ausnahmegeraden mit den vollen Eingängen verträglich sind.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertvierundneunzigster Teil: Auftrag zur Profilaufzählung bei zehn und elf

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/auftrag-chatgpt-a10-a11-profile.md`: ein Ziel, die Spektralprofil-Aufzählung mit Eigenwertbudget und Produktrang von A₉ auf A₁₀ und A₁₁ in Charakteristik 2 zu übertragen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertfünfundneunzigster Teil: Parameterkollisionen, Profile bei zehn und elf, Merkposten Diagonale

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien unter `erkundung/char2-allgemein/claude/`: `chatgpt-a9-tau-kollisionen.md` und `chatgpt-a10-a11-profile.md` (ChatGPT, unverändert), je mit Lesenotiz. Erste: neuer Korangfilter an der Ausnahmegeraden, Vollkollisionen der beiden K₄−e-Formen entfallen, keine Form vollständig entschieden. Zweite: Filter übertragen, Programm neu ausgeführt, gleiche Zahlen; Filter P streicht ohne Blockkopplung nichts.
- Neue Datei `erkundung/radar/vorgemerkt-diagonale-n2n.md` (Merkposten nach einer Antwort von ChatGPT an Justus), Verweis in `erkundung/begleitchat-uebergabe.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsechsundneunzigster Teil: Gegenlesung des Korangfilters und Restmuster

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien unter `erkundung/char2-allgemein/claude/`: `auftrag-opus-gegenlesung-a9-tau-kollisionen.md` (Opus in Claude Code, Gegenlesung des Korangfilters an der Ausnahmegeraden und der Folgerungen) und `auftrag-chatgpt-a9-k2-restmuster.md` (ChatGPT, Restmuster der zweiknotigen Außenform; jeder Schritt mit dem Korangfilter markiert). Beide laufen parallel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertsiebenundneunzigster Teil: Restmuster und Gegenlesung des Korangfilters

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-k2-restmuster.md` (ChatGPT, unverändert) mit Lesenotiz: die Restmuster der zweiknotigen Außenform und das skalare Restmuster einer Dreiecksform entfallen über eine Kontraktion des Kernvektors, bedingt auf die Markierungslage aus dem Korangfilter.
- Lesenotiz zur Opus-Gegenlesung des Korangfilters (PR #852): alle Kontrollpunkte tragen; Skript neu ausgeführt, Ausgabe gleich.
## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertachtundneunzigster Teil: Kreuzweise Gegenlesungen zu den Restmustern

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien unter `erkundung/char2-allgemein/claude/`: `auftrag-opus-gegenlesung-a9-k2-restmuster.md` (Opus in Claude Code liest den Ausschluss der Restmuster gegen) und `auftrag-chatgpt-gegenlesung-a9-tk5-strich.md` (ChatGPT liest die Schärfung aus der Opus-Gegenlesung gegen, mit kurzer Reichweitenliste für Teilkollisionen). Beide laufen parallel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, zweihundertneunundneunzigster Teil: Gegenlesung der Schärfung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (ChatGPT, unverändert) mit Lesenotiz: die Schärfung aus der Opus-Gegenlesung trägt, ein Teil mit Reichweitenpräzisierung; kein Widerspruch zur Kapazitätsschranke im Restmusterbericht; vier bedingte Anschlussklassen für Teilkollisionen.
## 09.12.2026 · Erkundung außerhalb der Stufen, dreihundertster Teil: Gegenlesung der Restmuster, Auftrag zu Teilkollisionen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz zur Opus-Gegenlesung des Restmusterberichts (PR #856): alle Kontrollpunkte tragen mit kleinen Präzisierungen; beide Skripte neu ausgeführt, Ausgabe gleich.
- Neue Datei `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-teilkollisionen.md`: ein Ziel, für welche Teilkollisionen der Korangfilter zwei eigene Parameter der Ausnahmegeraden erzwingt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, dreihunderterster Teil: Häufigkeitsschwellen bei Teilkollisionen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (ChatGPT, unverändert) mit Lesenotiz: Zählformel für drei Außenformen, Zeilenraumfilter an vier Zentren, Filter für den Fall mit einer eigenen Markierung der Ausnahmegeraden; in einer Form erzwingen alle Verteilungen zwei eigene Parameter.
## 09.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiter Teil: Gegenlesung der Häufigkeitsschwellen, Kontraktionsweg in einer Außenform

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien unter `erkundung/char2-allgemein/claude/`: `auftrag-opus-gegenlesung-a9-teilkollisionen.md` (Opus in Claude Code liest Zählformel, Zeilenraumfilter und Einmarkierungsfilter gegen) und `auftrag-chatgpt-a9-k4e-blatt-c.md` (ChatGPT wendet den Kontraktionsweg auf die vier Typen der Außenform mit Blatt am Grad-2-Knoten an). Beide laufen parallel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, dreihundertdritter Teil: Markierungshindernis in einer Außenform

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-k4e-blatt-c.md` (ChatGPT, unverändert) mit Lesenotiz: ein Markierungshindernis an skalaren Außenzentren schließt die Außenform mit Blatt am Grad-2-Knoten vor jeder Kontraktion aus, bedingt auf den Zeilenraumfilter; das Hindernis selbst ist formunabhängig.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierter Teil: Gegenlesung der Häufigkeitsschwellen, Aufträge zum Markierungshindernis

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz zur Opus-Gegenlesung der Häufigkeitsschwellen (PR #861): alle Kontrollpunkte tragen, zwei mit Präzisierung bzw. Ergänzung; Skripte neu ausgeführt, Ausgaben gleich.
- Neue Dateien unter `erkundung/char2-allgemein/claude/`: `auftrag-opus-gegenlesung-a9-k4e-blatt-c.md` (Opus liest das Markierungshindernis gegen) und `auftrag-chatgpt-a9-bc1-drei-formen.md` (ChatGPT wendet es auf die übrigen drei Außenformen an). Beide laufen parallel.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfter Teil: Markierungshindernis gegengelesen und in drei Außenformen angewandt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz zur Opus-Gegenlesung des Markierungshindernisses (PR #863): trägt ohne Korrektur; Skript neu ausgeführt, Ausgabe gleich.
- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-bc1-drei-formen.md` (ChatGPT, unverändert) mit Lesenotiz: in den übrigen drei Außenformen bleiben nur zwei benannte Paare eigener Parameter, je Form acht Zweier-Signaturen und die Einer-Signaturen; Häufigkeits- und Inzidenzschlüsse dort ausgeschöpft.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 09.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechster Teil: Übergabe auf den Abendstand

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/begleitchat-uebergabe.md`: Abschnitt zu A₉ um den Stand des Abends ergänzt (Werkzeuge, Ausschlüsse, offene Teile und offene Entscheidung im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden; Profilaufzählung bei zehn und elf).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebter Teil: Kopplung über k für die eigenen Paare

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Aufträge `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-kopplung-k.md` und `auftrag-opus-gegenlesung-a9-bc1-drei-formen.md` nachträglich abgelegt.
- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ChatGPT, unverändert) mit Lesenotiz: in drei Außenformen beide eigenen Paare über die Kopplung an dasselbe k entfallen, konditional auf neue Schritte; Büschelfilter ohne Ausnahmegerade.
- Lesenotiz zur Opus-Gegenlesung von BM1–BM3 (PR #866): trägt, zwei Formkorrekturen; drei Skripte neu ausgeführt, Ausgaben gleich.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-kopplung-k.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.


## 09.12.2026 · Außerhalb der Stufen: kürzerer Abstract mit ORCID, Merge von Pull Request 806, Läufe auf dem neuen Commit zur Einreichung (Einreichungschat, in Git und Actions nachgesehen)

Außerhalb der Stufen. Setzt keinen Status. Einreichen tut nur Justus; kein Agent ruft das Formular auf. Ersetzt den Commit zur Einreichung `350e0f2` aus dem Eintrag davor.

- **Anlass:** Die Beschreibung in `lean/palomarBundle6313/formalization.yaml` ist der öffentliche Abstract. Sie hatte etwa 4.700 Zeichen mit vielen Lean-Namen; die neuesten Einträge in Palomars Index `recent.json` nennen im Abstract keine Lean-Namen. Gekürzt auf etwa 2.500 Zeichen ohne Lean-Namen und Dateipfade; ORCID `0000-0002-4796-075X` bei Autor und Betreuer auf Wunsch von Justus.
- **Durchsichten** (jede Anfrage von Justus freigegeben): Gemini 4 Neon, Sprache, `palomar/nacharbeit/gemini/b6313-sprache-2.md`, etwa 0,13 US-$, 10 von 12 Stellen übernommen. Claude Fable 5.2 (Batch `claude:msgbatch_01LXCv29EhBiX8EiX9hLRZGN`), `palomar/nacharbeit/claude/b6313-abstract-fable.md`, etwa 0,39 US-$ (Schätzung der Bridge); berichtigt: Ergebnis der Literaturwache auf Quellen außerhalb des Repos eingegrenzt (die früheren Einträge liegen über Yangs Schranke), Vergleich von (A) und (B) ab m = 32 vollständig (nachgerechnet bis m = 5000), auch in `ergebnisse/schranken-32m.md`. GPT 6.2 Sol (Batch `openrouter:batch-1796793391-yHCrgUVrCSc1OjsQOFu6`), nur Sachfehler, `palomar/nacharbeit/openrouter/b6313-abstract-sol.md`, 0,02 US-$; berichtigt „no rank“ zu „no new rank“ (für m = 3 bis 6 trifft (B) den bekannten Rang 5m). Danach nach der mit Justus vereinbarten Abbruchregel keine weitere Runde. Körperangabe: Yang über jedem Körper (`lit/QUELLEN.md`), bei Tsyganov u. a. keine Angabe.
- **Merge** von Pull Request 806 durch Justus am 09.12.2026 um 06:00:44 UTC, Merge-Commit `4578e6e745795b91a966dd28535904c06cb8d12c`. Pull Request 804 (Logbuch zu `350e0f2`) ist ebenfalls gemergt.
- **Läufe auf `4578e6e`** (aus den Job-Logs): Bau 48240363778 (Job 148085641721) success, „commit: 4578e6e745795b91a966dd28535904c06cb8d12c“, „Build completed successfully (5581 jobs).“, „SORRY: 0“ zweimal, beide Sätze nur `propext`, `Classical.choice`, `Quot.sound`, „IMPORT-GUARD-RESULT|OK“, „PROBE15-RESULT|OK“. Zweitlauf 48240363759 (Job 148085642255) success, „CHECKED COMMIT: 4578e6e745795b91a966dd28535904c06cb8d12c“, „L4C-SUMMARY|checked=152|ok=152|failed=0“, „L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0“. Comparator 48240363760 (Job 148085642446) success, „COMPARATOR-RESULT|bundle6313|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „…|control|exit=1 (expected non-zero)“, „COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK“.
- **Commit zur Einreichung:** `4578e6e745795b91a966dd28535904c06cb8d12c`, Projekt `lean`, Comparator-Konfiguration `lean/comparatorBundle6313.json`, Metadaten `lean/palomarBundle6313/formalization.yaml`. Spätere Commits auf `main` bis `e92480f` ändern keine Datei unter `lean/` oder `.github/` und keine `.lean`-Datei.
- **Verbrauch:** keine Subagenten; drei Fremdmodell-Anfragen, zusammen etwa 0,54 US-$.


## 10.12.2026 · Außerhalb der Stufen: Registrierung bei Palomar (Einreichungschat)

Außerhalb der Stufen. Setzt keinen Status. Eingereicht und registriert hat Justus selbst; kein Agent hat das Formular aufgerufen.

- **Einreichung** durch Justus am 09.12.2026 um 08:01:17 UTC: Repository `Justus42/matmul-rank-n2m`, Commit `4578e6e745795b91a966dd28535904c06cb8d12c`, Projekt `lean`, Comparator-Konfiguration `lean/comparatorBundle6313.json`, Metadaten `lean/palomarBundle6313/formalization.yaml`. Palomars Verifikationslauf 48257007320, „Verification success“ um 08:10:46 UTC; Prüfung der Darstellbarkeit der Challenge bestanden um 14:11:40 UTC.
- **Automatisches Review** von Palomar (`codex:gpt-6.2-sol`, 09.12.2026, 14:17:07 UTC): „No problems were identified.“ Die redaktionelle Zusammenfassung nennt keinen blockierenden Punkt.
- **Registrierung** durch Justus: Eintrag **PALOMAR-2026-12-10-000009**, Version 1, https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1 („Statement dependencies: Mathlib only“). Quelle: Bildschirmfotos von Justus im Einreichungschat, 09. und 10.12.2026.
- Nachgetragen mit diesem Pull Request: README (Ergebnistabelle, Abschnitt zu den Lean-Sätzen), `ergebnisse/schranken-32m.md` und `STATUS.md` (Zeilen B-040 bis B-042, Punkt 46) nennen den Eintrag.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertachter Teil: Auftrag zu einem einzigen eigenen Parameter, Leseregel

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-einer-signaturen.md`: Kopplung über k für die Einer-Signaturen in drei Außenformen.
- `auftrag-opus-gegenlesung-a9-kopplung-k.md`: Leseregel ergänzt (Regel 1 wie die Ausnahme für Prüfer, Regeln 3 und 4 gelten nicht).
- `erkundung/begleitchat-uebergabe.md`: dieselbe Leseregel als Regel für Claude-Aufträge außerhalb der Stufen; Zähler des nächsten LOG-Teils berichtigt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunter Teil: ein eigener Parameter, Gegenlesung der Kopplung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-einer-signaturen.md` (ChatGPT, unverändert) mit Lesenotiz: in drei Außenformen die Signaturen mit einem eigenen Parameter über gemeinsame Defektauswertung und Sperre für den Defektvektor selbst entfallen, konditional.
- Lesenotiz zur Opus-Gegenlesung der Kopplung über k (PR #869): trägt, mit Ergänzung und Präzisierung; zwei Skripte neu ausgeführt, Ausgaben gleich.
- Neue Aufträge `auftrag-opus-gegenlesung-a9-einer-signaturen.md` und `auftrag-chatgpt-a9-k3-drei-blaetter.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzehnter Teil: Dreieck mit Blättern, Gegenlesung zu einem eigenen Parameter

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-k3-drei-blaetter.md` (ChatGPT, unverändert) mit Lesenotiz: letzte Außenform im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden entfällt, konditional.
- Lesenotiz zur Opus-Gegenlesung der Signaturen mit einem eigenen Parameter (PR #871): trägt; Skript neu ausgeführt, Ausgabe gleich.
- Neue Aufträge `auftrag-opus-gegenlesung-a9-k3-drei-blaetter.md` und `auftrag-chatgpt-a9-sechs-vier-null.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertelfter Teil: Einstieg ohne Ausnahmegerade, Gegenlesung zum Dreieck mit Blättern

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (ChatGPT, unverändert) mit Lesenotiz: Transfer auf alle Defektgeraden und gemeinsame Auswertung ohne Ausnahmegerade bei einem Doppelpunkt; doppelpunktfreier Rest mit eindimensionalem Schnitt offen.
- Lesenotiz zur Opus-Gegenlesung zum Dreieck mit Blättern (PR #873): trägt, nur Darstellung; zwei Skripte neu ausgeführt, Ausgaben inhaltlich gleich.
- Neuer Auftrag `auftrag-opus-gegenlesung-a9-sechs-vier-null.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzwölfter Teil: Auftrag zum doppelpunktfreien Rest

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-vn6.md`: doppelpunktfreier Rest mit eindimensionalem Schnitt im Fall ohne Ausnahmegerade.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreizehnter Teil: Gegenlesung zum Einstieg ohne Ausnahmegerade

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz zur Opus-Gegenlesung des Einstiegs ohne Ausnahmegerade (PR #876): trägt, eine Formulierungskorrektur; Grenze bei den Blockanteilen der übrigen Defektgeraden festgehalten. Skript neu ausgeführt, Ausgabe gleich bis auf die Laufzeit.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierzehnter Teil: doppelpunktfreier Rest, Landkarte

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (ChatGPT, unverändert) mit Lesenotiz: geschlossene Transferformel und gemeinsame Normalenidentität für den Rest mit vier leeren Defektgeraden; kein Ausschluss, explizites notwendiges System.
- Neue Aufträge `auftrag-opus-gegenlesung-a9-vn6.md` (Gegenlesung mit Nachrechnung und Machbarkeit) und `auftrag-chatgpt-a9-landkarte-r5.md` (Werkzeuge für die übrigen Tripel).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfzehnter Teil: Landkarte, Auftrag zu zwei Ausnahmegeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-landkarte-r5.md` (ChatGPT, unverändert) mit Lesenotiz: Werkzeugtabelle für die übrigen Tripel in sechs Gruppen, Empfehlung eines Piloten mit zwei Ausnahmegeraden.
- Neuer Auftrag `auftrag-chatgpt-a9-zwei-ausnahmen.md`: zuerst Budget und Außenlage für alle Tripel mit zwei Ausnahmegeraden, dann die gemeinsame Auswertung im Piloten.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechzehnter Teil: Gegenlesung zum doppelpunktfreien Rest, Rechenauftrag

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz zur Opus-Gegenlesung des doppelpunktfreien Rests (PR #879): Formeln stimmen, kein einfacher geometrischer Widerspruch, Engpass ist die Gleichheit der Defekträume; zwei Skripte neu ausgeführt, Ausgaben gleich bis auf Laufzeiten.
- Neuer Auftrag `auftrag-claudecode-a9-vq-zwei-defekte.md`: Kodimension und gezielte Suche für zwei leere Defektgeraden mit gemeinsamem Raum.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebzehnter Teil: zwei Ausnahmegeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-ausnahmen.md` (ChatGPT, unverändert) mit Lesenotiz: alle Tripel mit zwei Ausnahmegeraden entfallen konditional, über eine gemischte Projektion, kubische Unisolvenz und den Schnittsatz für ebene Kurven.
- Neue Aufträge `auftrag-opus-gegenlesung-a9-zwei-ausnahmen.md` und `auftrag-chatgpt-a9-eine-ausnahme.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtzehnter Teil: eine Ausnahmegerade, zwei Gegenlesungen bzw. Rechnungen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-eine-ausnahme.md` (ChatGPT, unverändert) mit Lesenotiz: gemeinsamer Defektwert für alle Tripel mit einer Ausnahmegeraden; kein Tripelausschluss.
- Lesenotizen zu PR #883 (Opus-Gegenlesung zu zwei Ausnahmegeraden: trägt) und PR #884 (Rechnung zu leeren Defektgeraden: kein Zählwiderspruch für zwei Geraden). Skripte aus Sparsamkeit nicht neu ausgeführt.
- Neuer Auftrag `auftrag-chatgpt-a9-ein-e-kopplung.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunzehnter Teil: Kopplung bei einer Ausnahmegeraden, Gegenlesung durch Gemini

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-ein-e-kopplung.md` (ChatGPT, unverändert) mit Lesenotiz: einheitliche Sperren, kein Ausschluss; fehlender Satz zur gemeinsamen Endpunktkompensation. Die Lesenotiz enthält die Gegenlesung des gemeinsamen Defektwerts durch Gemini Neon (Gemini-App, trägt).
- Neuer Auftrag `auftrag-chatgpt-a9-endpunkte.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini-App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzwanzigster Teil: Endpunktkompensation, Gemini-Gegenlesung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-endpunkte.md` (ChatGPT, unverändert) mit Lesenotiz: gemeinsame Endpunktkompensation als explizites Rangproblem; kein Ausschluss.
- Nachtrag zur Lesenotiz `pruefung-chatgpt-a9-ein-e-kopplung.md`: Gegenlesung des dichtesten Schritts durch Gemini Neon (Gemini-App, trägt).
- Neuer Auftrag `auftrag-chatgpt-a9-ep5.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini-App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundzwanzigster Teil: Steigungsdifferenzen, Rechenauftrag

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-ep5.md` (ChatGPT, unverändert) mit Lesenotiz: Inzidenzfilter und explizites Kleinfeldsystem; kein Ausschluss.
- Nachtrag zur Lesenotiz `pruefung-chatgpt-a9-endpunkte.md`: Gemini Neon liest zwei Schritte gegen (trägt).
- Neuer Auftrag `auftrag-claudecode-a9-ed4.md` (Sonnet, Dimensionsbilanz).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini-App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundzwanzigster Teil: Dimensionsbilanz, Auftrag zu einer Defektgeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz zu PR #889 (Claude Code, Sonnet): Zählung negativ, aber nicht gemessen; keine Lage schon mit einer Defektgeraden gefunden, mögliche Identität.
- Neuer Auftrag `auftrag-chatgpt-a9-eine-h-minimal.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundzwanzigster Teil: kleinste Lage mit einer Ausnahmegeraden an einer Defektgeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-eine-h-minimal.md` (ChatGPT, unverändert) mit Lesenotiz: die kleinste Außenlage entfällt konditional schon an einer Defektgeraden; erklärt den Rechenbefund aus PR #889.
- Neuer Auftrag `auftrag-chatgpt-a9-541-rest.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundzwanzigster Teil: Außenklassen, Auftrag zum Löschsatz

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-541-rest.md` (ChatGPT, unverändert) mit Lesenotiz: zehn Außenklassen, eine Zielteilung unter Nichtentartung ausgeschlossen; Warnung vor Klassenarbeit.
- Nachtrag zur Lesenotiz `pruefung-chatgpt-a9-eine-h-minimal.md`: Gemini Neon liest die kleinste Lage gegen (trägt).
- Neuer Auftrag `auftrag-chatgpt-a9-loeschsatz.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini-App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundzwanzigster Teil: Grenze der Löschung, Auftrag zu mehreren Defektgeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-loeschsatz.md` (ChatGPT, unverändert) mit Lesenotiz: Der vorgeschlagene zusätzliche Hebel trägt nicht; exaktes Löschkriterium, nur eine Eigenwertgruppe je Defektgerade.
- Neuer Auftrag `auftrag-chatgpt-a9-mehrere-h.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundzwanzigster Teil: mehrere Defektgeraden, Fano-Filter

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-mehrere-h.md` (ChatGPT, unverändert) mit Lesenotiz: Normalen in einer gemeinsamen Fano-Ebene; eine Zielteilung entfällt in der kleinsten Klasse; drei verschiedene Ziele offen.
- Neuer Auftrag `auftrag-chatgpt-a9-fano-reichweite.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundzwanzigster Teil: Reichweite des Fano-Filters, Auftrag zur Zwischenbilanz

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-fano-reichweite.md` (ChatGPT, unverändert) mit Lesenotiz: Defektvektor an jedem äußeren Zweierblock nicht null; fünf Budgetklassen entfallen.
- Nachtrag zur Lesenotiz `pruefung-chatgpt-a9-mehrere-h.md`: Gemini Neon liest den Fano-Filter gegen (trägt).
- Neuer Auftrag `auftrag-chatgpt-a9-wegdatei-rho3.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini-App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundzwanzigster Teil: Wegdatei-Entwurf

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3.md` (ChatGPT, unverändert): Bestandsaufnahme für den Fall mit drei Dimensionen in der Defektspur, mit Eingangskette und Gegenlesestand; dreizehn Tripel offen.
- Nachtrag zur Lesenotiz `pruefung-chatgpt-a9-fano-reichweite.md`: Gemini Neon liest zwei Schritte gegen (trägt).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini-App von Justus.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundzwanzigster Teil: Gegenlesung zweier Grundbausteine durch Fable

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Zwei Gegenlesungen durch Fable über die Bridge, einzeln von Justus freigegeben, abgelegt als `erkundung/char2-allgemein/claude/fable-gegenlesung-a9-dq.md` und `fable-gegenlesung-a9-se.md`, mit gemeinsamer Lesenotiz: beide Grundbausteine tragen; eine Zusatzannahme ist durch eine schwächere, herleitbare Aussage ersetzbar; Reichweitenlücke beim gemeinsamen Wert; schwächstes Glied ist die übernommene kubische Unisolvenz.
- Neuer Auftrag `auftrag-chatgpt-a9-kettenpruefung.md`; dritte Fable-Anfrage zur A-Familie abgegeben (Batch, Ergebnis folgt).
- Verbrauch: zwei Fremdmodell-Anfragen (Batch, Console-Guthaben, zusammen etwa 2,14 $ geschätzt); keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreißigster Teil: Fable-Gegenlesung der A-Familie

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Gegenlesung der Grundbausteine der A-Familie durch Fable über die Bridge, von Justus freigegeben, abgelegt als `erkundung/char2-allgemein/claude/fable-gegenlesung-a-familie.md` mit Lesenotiz: kein Rechenfehler; kubische Unisolvenz dort hergeleitet und erweiterungsfest; Kette hängt eine Stufe tiefer an übernommenen Rahmendaten.
- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-kettenpruefung.md` (ChatGPT, unverändert) mit Lesenotiz: keiner der Ausschlüsse braucht die drei von Fable bemängelten Punkte in voller Form.
- Neuer Auftrag `auftrag-chatgpt-a9-mh4-fano.md`; vierte Fable-Anfrage zu den Restprofilen abgegeben (Batch, Ergebnis folgt).
- Verbrauch: eine Fremdmodell-Anfrage (Batch, Console-Guthaben, etwa 0,94 $ geschätzt); keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinunddreißigster Teil: Restprofile, drei Ziele, Rechtfertigung von FE

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Gegenlesung der Restprofile durch Fable über die Bridge, von Justus freigegeben, abgelegt als `erkundung/char2-allgemein/claude/fable-gegenlesung-restprofile-9-11.md` mit Lesenotiz: Rahmendaten hergeleitet; die Eindeutigkeit des Profils bei neun hängt an einer Rahmenannahme.
- Neue Datei `chatgpt-a9-mh4-fano.md` (ChatGPT, unverändert) mit Lesenotiz: drei verschiedene Ziele entfallen unter einer Lageannahme, die der Auftrag ohne Grundlage gesetzt hatte; Rest benannt.
- Neuer Auftrag `auftrag-chatgpt-a9-fe-rechtfertigung.md`.
- Verbrauch: eine Fremdmodell-Anfrage (Batch, Console-Guthaben, etwa 0,75 $ geschätzt); keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiunddreißigster Teil: Rahmenannahme im Lean-Hauptbaum gefunden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-fe-rechtfertigung.md` (ChatGPT, unverändert) mit Lesenotiz: geometrische Rechtfertigung der Faserbedingung über eine gemeinsame transzendente Scherung.
- In der Lesenotiz: Nachweis der Fundstellen im Lean-Hauptbaum (Definition der Faserbedingung, Rahmensatz, bewegter Rahmen, Übertragung, Satz zur Defektzahl null). Die Annahme ist dort ohne Verlust herstellbar.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiunddreißigster Teil: Aufträge zur Wegdatei und zur Lean-Inventur

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Aufträge `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-wegdatei-update.md` und `auftrag-chatgpt-lean-inventur.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierunddreißigster Teil: Wegdatei Fassung zwei, Lean-Inventur

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3-v2.md` und `chatgpt-lean-inventur.md` (ChatGPT, unverändert) mit gemeinsamer Lesenotiz: Lean trägt den Rahmen bis zum Profil und reduziert die Schranke auf eine benannte Restaussage; die Brücke zum geometrischen Rahmen der Prosa fehlt.
- Neuer Auftrag `auftrag-chatgpt-a9-lean-bruecke.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfunddreißigster Teil: Brücke vom Lean-Profil zum Rahmen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-lean-bruecke.md` (ChatGPT, unverändert) mit Lesenotiz: Wörterbuch Lean ↔ Prosa, Rahmen und kubische Unisolvenz aus Lean-Satzköpfen hergeleitet, Defektgleichung als lineare Identität für jedes u_Ω; offen bleibt der Ausschluss von u_Ω ≤ 6.
- Neuer Auftrag `auftrag-chatgpt-a9-uomega-budget.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsunddreißigster Teil: Fable-Gegenlesung der Brücke

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/fable-gegenlesung-a9-lean-bruecke.md` (Claude Fable, unverändert, über die Bridge abgelegt) mit Lesenotiz `pruefung-fable-gegenlesung-a9-lean-bruecke.md`: Die drei gegengelesenen Stellen tragen, gegeben ihre Eingänge; die Hypothesen von `split_operators` sind gegen den Satzkopf abgeglichen, bedingt auf die Zahlen aus §2.1. Offen bleiben §2.2 (ii) (`witness_kernel_diag`, f = λ n^[2]) und der Ausschluss u_Ω ≤ 6.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage (Fable-Batch, von Justus freigegeben, rund 1,08 US-$ nach Schätzung der Bridge).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenunddreißigster Teil: Spektralbudget für allgemeines u_Ω

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-uomega-budget.md` (ChatGPT, unverändert) mit Lesenotiz `pruefung-chatgpt-a9-uomega-budget.md`: S^(1) = J aus der Diagonalrelation, u_Ω = 8 − dim D, Σ δ_β = 18 − u_Ω und m_β ≥ 3δ_β, also u_Ω ≥ 7 ohne den Markierungsausschluss; alles unter dem Rahmen der Brücke. Offen: Konvention des rechten Faktors in (14A) gegen den Satzkopf, Brücke §2.2 (ii).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtunddreißigster Teil: Neon-Gegenlesung zum Spektralbudget, Auftrag an Codex

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/neon-gegenlesung-a9-uomega-budget.md` (Gemini 4 Neon in der App, unverändert); Nachtrag in `pruefung-chatgpt-a9-uomega-budget.md`: §1.1 und §1.5 tragen, §1.5 unter der Voraussetzung der Brent-Identität im bewegten Rahmen.
- Neuer Auftrag `auftrag-codex-a9-rahmen-lean.md` (Sol in Codex): Lean-Belege für die Eingänge der Brücke §2.1 und §2.2 (ii) sowie Konvention und Brent in (14A).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Neon in der App).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertneununddreißigster Teil: Auftrag zum Kern der Restliste

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-restliste-kern.md`: gemeinsame fehlende Aussage der A₉-Restliste finden und als Satz formulieren, als Vorbereitung eines engen Auftrags an Astra in Codex.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierzigster Teil: Lean-Belege für den Rahmen, Kern der Restliste

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/codex-a9-rahmen-lean.md` (GPT 6.2 Sol in Codex, unverändert) mit Lesenotiz: Eingänge der Brücke §2.1 und §2.2 (ii) mit Lean-Satzköpfen belegt, ebenso Konvention und Brent in (14A); ohne Lean-Beleg bleiben die Basis a_i h_l von J und die punktweise Normalenform, letztere als kurzer Prosaschritt aus den belegten Nullrelationen.
- Neue Datei `chatgpt-a9-restliste-kern.md` (ChatGPT, unverändert) mit Lesenotiz: Restliste in drei Gruppen; Kandidat für einen Kernsatz der größten Gruppe (Liftabbildung nicht null) mit Testinstanz VQ3.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Codex und ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundvierzigster Teil: Aufträge zu Kernsatz A und zur Basis von J

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Aufträge `erkundung/char2-allgemein/claude/auftrag-astra-a9-kernsatz-vq3.md` (Astra in Codex, mit Rechnererlaubnis, Ablage per Pull Request) und `auftrag-chatgpt-a9-basis-j.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundvierzigster Teil: Basis von J

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-basis-j.md` (ChatGPT, unverändert) mit Lesenotiz: Die neun Produkte a_i h_l bilden eine Basis von J, hergeleitet aus Lean-belegten Dimensionsaussagen (Kern der quadratischen Auswertung eindimensional, also lineare Auswertung injektiv). Abgleich: `J` in `SlopeQuadratic.lean` ist dasselbe `Jspace` wie in `basics_finrank_Jspace`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundvierzigster Teil: Neon-Gegenlesung zur Basis von J

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/neon-gegenlesung-a9-basis-j.md` (Gemini 4 Neon in der App, unverändert); Nachtrag in `pruefung-chatgpt-a9-basis-j.md`: trägt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Neon in der App).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundvierzigster Teil: Kernsatz A an der Instanz VQ3

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/char2-allgemein/claude/codex-astra-a9-kernsatz-vq3.md` und Skriptordner `codex-astra-a9-kernsatz-vq3/` (GPT 6.2 Astra in Codex, von Codex per Pull Request abgelegt) mit Lesenotiz: Kernsatz A an VQ3 nicht entschieden; ausgeschlossen ist eine offene Teilmenge einer Karte (symbolisch) sowie alles über GF(2), GF(4), GF(8) (Instanztests). In der GF(16)-Stichprobe scheitern alle Kandidaten schon an der Gleichheit der vier Pfadräume. Die Endkörpersuche ist im Begleitchat mit gleichen Zählungen nachgelaufen.
- Verbrauch: keine Subagenten; eine Codex-Sitzung (Astra, Abo), keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundvierzigster Teil: Auftrag zu den Pfadräumen bei VN6

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-vn6-pfadraeume.md`: Gleichheit der vier Räume A_{n_H}U_H bei VN6 mit leerer Markierungsmenge ausschließen oder eingrenzen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundvierzigster Teil: Pfadräume bei VN6, Auftrag Kerndossier

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-vn6-pfadraeume.md` (ChatGPT, unverändert) mit Lesenotiz: VQ2 fixiert genau eine gemeinsame Gerade der vier Pfadräume; Gleichheit der Räume ist äquivalent zu F_n = F_m (explizite 5×2-Matrizen), Rang der Summe 3 + rk der Differenzen. Kein Ausschluss.
- Neuer Auftrag `auftrag-chatgpt-a9-kerndossier.md`: Kernproblem in Standardmathematik, Tabelle der gescheiterten Ansätze, Invarianten; Eingabe für einen Fable-Strategieauftrag und eine Literatursuche mit Gemini Deep Research.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundvierzigster Teil: Kerndossier, Aufträge für Fable und Gemini Deep Research

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-kerndossier.md` (ChatGPT, unverändert) mit Lesenotiz: Kernproblem in Standardmathematik, Tabelle der bisherigen Zugänge, Invarianten.
- Neue Aufträge `auftrag-fable-a9-strategie.md` (Diagnose und drei bis vier Ansätze mit ersten Tests) und `auftrag-gemini-deepresearch-a9-kern.md` (verwandte Probleme in anderen Feldern; enthält Teil 1 des Dossiers).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundvierzigster Teil: globaler Starrheitssatz, Fable-Strategie, Gemini-Literatursuche

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md` (ChatGPT, eigener Forschungsangriff, unverändert) mit Lesenotiz: konditionaler Ausschluss des ganzen u_Ω = 7-Rahmens über einen singulären Block von T, e = 2, ρ = 3 und einen verkürzten Doppel-Ausnahme-Schluss. §§1–3 im Begleitchat nachvollzogen, §4 nicht; unabhängige Gegenlesungen nötig.
- Neue Datei `fable-a9-strategie.md` (Claude Fable, über die Bridge abgelegt) und `erkundung/literatur/gemini-deepresearch-a9-kern.pdf` (Gemini Deep Research) mit gemeinsamer Lesenotiz `pruefung-fable-a9-strategie.md`; zwei Quellen der Literatursuche stichprobenhaft bestätigt.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable-Batch, von Justus freigegeben, rund 1,93 US-$), dazu ChatGPT und Gemini im Abo.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundvierzigster Teil: Ideensammlung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/ideensammlung.md`: Ansätze aus dem Starrheitssatz (mit ChatGPTs Einschätzung zur Übertragung), der Fable-Strategieanalyse und der Gemini-Literatursuche, für A₁₀, A₁₁, die Steigung fünf und die A₉-Reste. Wird ergänzt, nicht umgeschrieben.
- Verbrauch: keine Subagenten, keine neue Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfzigster Teil: Gegenlesungen zum Starrheitssatz

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/char2-allgemein/claude/neon-gegenlesung-a9-starrheitssatz.md` (Gemini 4 Neon in der App, unverändert) und `fable-gegenlesung-a9-starrheitssatz.md` (Claude Fable, über die Bridge abgelegt); Nachtrag in `pruefung-chatgpt-a9-globaler-starrheitssatz.md`: G2 und G4 tragen (Neon); §4 trägt mit sechs kleinen Ergänzungen der Ausschrift, DA3 entbehrlich (Fable). Offen: Gegenlesung von G3, G5, G6, G7 durch ein Nicht-Claude-Modell.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable-Batch, von Justus freigegeben, rund 0,92 US-$), dazu Neon in der App.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundfünfzigster Teil: Neon-Gegenlesung zu G3, G5, G6, G7

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/neon-gegenlesung-a9-starrheitssatz-teil2.md` (Gemini 4 Neon in der App, zwei Chats, unverändert); zweiter Nachtrag in `pruefung-chatgpt-a9-globaler-starrheitssatz.md`: G3, G5, G6, G7 tragen. Damit ist der Starrheitssatz Schritt für Schritt gegengelesen; offen bleiben die Eingänge, besonders DQ §2 und (C8)–(C10) außerhalb der Claude-Familie.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Neon in der App).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundfünfzigster Teil: Aufträge zur Wegdatei und zum Lean-Bauplan

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Aufträge `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-wegdatei-starrheit.md` (Kette vom Lean-Profil bis zum Widerspruch mit Belegstand) und `auftrag-astra-a9-lean-bauplan.md` (Astra in Codex, nach der Wegdatei: Abgleich mit vorhandenem Lean, Paketzuschnitt, Verbesserungen).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundfünfzigster Teil: Wegdatei mit dem Starrheitssatz

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-starrheit.md` (ChatGPT, unverändert) mit Lesenotiz: Kette in 31 Schritten mit Belegstand; was entfällt; fünf Stellen, die noch außerhalb der Claude-Familie gegenzulesen sind. Eingabe für den Lean-Bauplan.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundfünfzigster Teil: Neon zu DQ, Globale Operatorstarrheit II

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/char2-allgemein/claude/neon-gegenlesung-a9-dq.md` (Gemini 4 Neon in der App, unverändert: DQ §2 und (C8)–(C10) tragen) und `chatgpt-globale-operatorstarrheit.md` (ChatGPT, eigener Forschungsangriff, unverändert), gemeinsame Lesenotiz `pruefung-chatgpt-globale-operatorstarrheit.md`. Hervorgehoben: u_Ω ≥ 7 folgt direkt aus der Quotientenbasis (Q2), im Begleitchat nachgerechnet. Ideensammlung um Abschnitt 4 ergänzt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Neon und ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 10.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundfünfzigster Teil: Globale Operatorstarrheit III (A₁₁)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a11-operatorstarrheit.md` (ChatGPT, eigener Forschungsangriff, unverändert) mit Lesenotiz `pruefung-chatgpt-a11-operatorstarrheit.md`. Behauptet: Im A₁₁-Frobeniusrahmen (L = 17) ist rationaler Ergänzungsrang eins für alle u_Ω ausgeschlossen, über den Tangentensatz A11-3 an mindestens vierfachen Schnittpunkten. Für Rang zwei mit u = 8 gibt es nur Filter. §§2–3 im Begleitchat nachgerechnet; A11-1, die AF-Eingänge und A11-5 bis A11-7 sind offen. Die Gegenlesung außerhalb der Claude-Familie steht aus.
- Ideensammlung um Abschnitt 5 ergänzt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundfünfzigster Teil: Lesenotiz zum Lean-Bauplan

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-codex-astra-a9-lean-bauplan.md` zum Bauplan von GPT 6.2 Astra in Codex (PR #920, Datei `codex-astra-a9-lean-bauplan.md`). Der Bauplan gleicht 31 Schritte mit dem Lean-Bestand ab und schneidet fünfzehn Pakete bis `tensorRank K 3 2 9 = 45` über jedem Körper. Angemerkt: Q2 fehlt im Bauplan und könnte das Paket zum Spektral- und Brent-Budget ersetzen, wenn die Quotientenbasis vor der Defektgeraden verfügbar ist. Die Wegdatei liegt auf `main` als `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Astra in Codex im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundfünfzigster Teil: Globale Operatorstarrheit IV (A₁₁, Rang zwei)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/chatgpt-a11-rang2-operatorstarrheit.md` (ChatGPT, eigener Forschungsangriff, unverändert) mit Lesenotiz `pruefung-chatgpt-a11-rang2-operatorstarrheit.md`. Behauptet:
  - Ausschluss von M = ℓ·M₀ für alle u_Ω.
  - Bei irreduzibler Determinantenkonik eine exakte Normalform mit zwei binären Septiken modulo Eichung und ein reziproker Sekanten- und Tangententest.
  - Für u_Ω = 8 gilt d_q ∈ {7, 8} mit einem Graphentest bei d_q = 7.

  Ein exaktes Beispiel über GF(4096) mit 19 Sekanten und Θ-Rang 12 zeigt, dass Grad- und Θ-Filter allein nicht schließen. Nachgerechnet: die Gradientenformel und die Ranktabelle in R2.1, (10) unter Q5, und ein zweiter Lauf des Programms mit gleicher Ausgabe. Offen sind R2.3 bis R2.5 und die Rahmeninvarianz in R2.7. Der Rang-zwei-Typ bleibt offen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo); ein Programmlauf im Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundfünfzigster Teil: Fable-Auftrag zur Gegenlesung von Operatorstarrheit IV

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-fable-a11-rang2-gegenlesung.md`: Gegenlesung der im Begleitchat nicht nachgerechneten Stellen von `chatgpt-a11-rang2-operatorstarrheit.md`, nämlich die Unabhängigkeit in R2.1, R2.2 bis R2.5 und R2.7. Bridge-Batch mit Denkstufe high, nur nach Freigabe der einzelnen Anfrage durch Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundfünfzigster Teil: Neon zu Operatorstarrheit III, Fable abgeschickt, Auftrag Lean-Paket A

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/neon-gegenlesung-a11-operatorstarrheit.md`: Gemini 4 Neon in der App, unverändert. Die AF-Eingänge, A11-1 sowie A11-5 bis A11-7 von `chatgpt-a11-operatorstarrheit.md` tragen nach Neon in allen fünf Schritten. Damit sind die Stellen gegengelesen, die die Lesenotiz offen ließ. §§2–3 (Tangentensatz, Zählung) hat bisher nur der Begleitchat nachgerechnet, außerhalb der Claude-Familie noch niemand.
- Fable-Batch zu `auftrag-fable-a11-rang2-gegenlesung.md` abgeschickt (`claude:msgbatch_01PGQPxGJFqezCBjjfPySJzc`, Ref `67145e3`, Denkstufe high), nach Freigabe durch Justus.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-a.md`: Lean-Paket A des Bauplans (Wegdatei Nr. 1–4). Ablage unter `erkundung/steigung-150-31/lean/paket-a9-a/`, Bau nach Bericht 11, `lean/` bleibt unverändert.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, Batch); Neon in der App.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechzigster Teil: Fable zu Operatorstarrheit IV, Lesenotiz zu Lean-Paket A

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/fable-gegenlesung-a11-rang2.md` (Fable über die Bridge, unverändert, rund 0,86 US-$) mit Lesenotiz `pruefung-fable-gegenlesung-a11-rang2.md`. Alle fünf Punkte tragen, mit kleinen Ergänzungen in R2.3 und R2.5. Kein Gegenfall gefunden.
- Lesenotiz `pruefung-paket-a9-a.md` zu Lean-Paket A (PR #926, Wegdatei Nr. 1–4, Datei `RigidFrameA.lean`). Laut Bericht kein `sorry` und nur die drei Standardaxiome. Der Bau ist bisher nur vom Autor berichtet, weil Actions Dateien unter `erkundung/` nicht kompiliert.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, abgeholt, aus Teil 359); Claude Code (Opus) für Paket A.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundsechzigster Teil: ChatGPT zu Q2 und zum reduziblen Typ, Aufträge Workflow und Lean-Paket B

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/char2-allgemein/claude/chatgpt-a9-q2-abhaengigkeit.md` und `chatgpt-a11-rang2-reduzibel.md` (ChatGPT, unverändert) mit gemeinsamer Lesenotiz `pruefung-chatgpt-q2-und-reduzibel.md`.
  - A₉: Die Quotientenbasis (G2a) hängt nur an Nr. 1–8. Q2, Nr. 12 und Nr. 15 geben u = 7 und dim D = 1, also entfallen Nr. 13–14. Für den Lean-Bau tritt ein kleineres Paket F′ mit G2a und Q2 vor H an die Stelle von F.
  - A₁₁: Im reduziblen Rang-zwei-Typ fehlt der Hebel aus R2.1. Das lokale Beispiel hat einen transversalen Schnitt, im Begleitchat nachgerechnet. Der Typ bleibt offen.
- Neue Aufträge `auftrag-claude-code-workflow-pakete.md` (eigener Actions-Workflow, der die Pakete `paket-a9-*` baut und auf `sorry` und Axiome prüft) und `auftrag-claude-code-a9-paket-b.md` (Wegdatei Nr. 5–6).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundsechzigster Teil: Workflow für die Lean-Pakete, Literaturhinweis

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-workflow-pakete.md` zum neuen Workflow `erkundung-pakete.yml` (PR #929, Claude Code). Die Pakete unter `paket-a9-*` bauen jetzt in Actions, mit Prüfung auf `sorry` und Axiome. Paket A ist grün mit 62 Sätzen, der Negativtest mit `sorry` ist rot.
- Literaturhinweis fürs Radar: Baragaña, Dopico, Marcaida und Roca zu inversen Problemen polynomialer und rationaler Matrizen (J. London Math. Soc., DOI 10.1112/jlms.70614; Preprint arXiv:2505.00699). Vorgeschlagen ist, ihre Grad- und Teilsummenbedingungen auf die projizierte Operatormatrix von A₁₁ anzuwenden. Einschätzung des Begleitchats: geringe Priorität. Es geht um univariate Eigenstruktur, die offenen A₁₁-Fälle liegen in ternären Linearformen. Nicht weiter verfolgt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Claude Code (Sonnet) für den Workflow.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundsechzigster Teil: Moonshot I zur Operatorstarrheit, Lesenotiz zu Lean-Paket B

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md` (ChatGPT, eigener Forschungsangriff, unverändert) mit Lesenotiz `pruefung-chatgpt-moonshot-operatorstarrheit-I.md`. Im exakten A-Split-Fall ist das Lift-Kernlemma eine Normalrangschranke für ein symmetrisches Büschel. Alle rechten Minimalindizes sind mindestens 2, und es gilt 7r ≥ 34m + 4η − h₂. Mit einem Paketlemma h₂ ≤ 4η + c·d und c < 1 läge die Steigung über 63/13. Das Lemma ist nicht belegt. Nachgerechnet: (M9) und (M11)–(M13).
- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-b.md` zu Lean-Paket B (PR #931, Wegdatei Nr. 5–6, `RigidWitnessB.lean`). Laut Bericht 23 Sätze ohne `sorry`. Offen für Paket C: λ ≠ 0 auf Ω.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT im Abo; Claude Code für Paket B.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundsechzigster Teil: Fable-Auftrag zu Moonshot I, Auftrag Lean-Paket C

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-fable-moonshot-lift-kernlemma.md`. Teil 1 ist die Gegenlesung von §§1–4 von Moonshot I. Teil 2 ist ein Ziel: das Paketlemma h₂ ≤ 4η + c·d mit c < 1, oder ein bedingter Beweis, oder ein Gegenbefund. Abgeschickt als Bridge-Batch mit Denkstufe high, nach Freigabe durch Justus.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-c.md`: Lean-Paket C (Wegdatei Nr. 7) mit H-Basis, R₀, λ ≠ 0, Unisolvenz und höchstens vier Normalen durch einen Punkt.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundsechzigster Teil: Lesenotiz zu Lean-Paket C, Fable ohne Text

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-c.md` zu Lean-Paket C (PR #933, Wegdatei Nr. 7, `RigidNormalC.lean`). Laut Bericht gilt: H-Basis, R₀, λ ≠ 0 auf Ω, kubische Unisolvenz (auch nach Erweiterung) und höchstens vier Normalen durch einen Punkt. 36 Sätze ohne `sorry`, ohne Quadratwurzeln.
- Der Fable-Batch zu Moonshot I (`claude:msgbatch_011eA1F8VSQ3jTtWP6LdgsZY`) endete mit `max_tokens`: 96.000 Tokens nur Denken, kein Text, rund 2,11 US-$. Eine Fortsetzung mit `continue_from` wartet auf Freigabe.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, ohne Text); Claude Code für Paket C.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundsechzigster Teil: Fable-Fortsetzung, Auftrag Lean-Paket D

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Fable-Fortsetzung zu Moonshot I mit `continue_from` abgeschickt (`claude:msgbatch_01Y4VuJ1STHV6VaDFCq9RkvH`, Ausgabe bis 32.000 Tokens), nach Freigabe durch Justus.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-d.md`: Lean-Paket D, Wegdatei Nr. 8–9 (Zeilenmodell, Operatoren, Y-Blöcke, Begleiteigenbasis), mit Schnittstelle zu E und F′.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable-Fortsetzung).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundsechzigster Teil: Fable zu Moonshot I

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/claude/fable-moonshot-lift-kernlemma.md` (Fable über die Bridge, unverändert; Fortsetzung mit `continue_from` nach einem Lauf ohne Text) mit Lesenotiz `erkundung/steigung-fuenf/pruefung-fable-moonshot-lift-kernlemma.md`.
  - Gegenlesung von Moonshot I §§1–4: keine Lücke, kleine Ergänzungen.
  - Weiterführung: bedingter Beweis für die Schicht d = 0 mit der offenen Aussage (VD₀): 𝔥₂ ≤ 4η.
  - Notwendige Bedingungen (P1) bis (P6) an Paketkanäle.
  - Messauftrag und zwei Testfälle für Claude Code.
- Verbrauch: keine Subagenten; zwei Fremdmodell-Anfragen über die Bridge (Fable, zusammen rund 2,88 US-$).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundsechzigster Teil: Auftrag Paketmessung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-claudecode-paketmessung.md` an Claude Code (Sonnet). Er misst exakt h₂, 𝔥₂, Relationsträger, den Rang der k_ω und die Injektivität von τ_w an HK3 bis HK8, an Summen und an den beiden Testfällen aus Fables §2.5 (η > 0, B_f ≠ 0).
- ChatGPT arbeitet an (VD₀) im Vierecksfall; den Auftrag hat Justus im Chat übergeben.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundsechzigster Teil: Neon zum Tangentensatz, ChatGPT zu (VD₀)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/char2-allgemein/claude/neon-gegenlesung-a11-tangentensatz.md` (Gemini 4 Neon in der App, unverändert): §2 (Tangentensatz A11-3) und §3 (Zählung, Widerspruch) von `chatgpt-a11-operatorstarrheit.md` tragen. Damit ist Satz A11-R1, der Ausschluss des Rang-eins-Zweigs von A₁₁, vollständig außerhalb der Claude-Familie gegengelesen: §0, §1 und §4 in Teil 359, §§2–3 jetzt.
- Neue Datei `erkundung/steigung-fuenf/chatgpt-vd0-viereck.md` (ChatGPT, unverändert) mit Lesenotiz `pruefung-chatgpt-vd0-viereck.md`. Bei d = 0 und generischer Karte ist der Vierecksfall ausgeschlossen, auch bei mehrdimensionalen Blöcken und in Charakteristik 2. Neu ist die Kanalbilanz 2b_I ≥ 4s − 3r_I; Paketträger mit höchstens sieben Geraden fallen. (VD₀) selbst bleibt offen. Nachgerechnet: (V5) und die Gegenprobe am Viereck.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Neon und ChatGPT im Abo).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebzigster Teil: Lesenotiz zur Paketmessung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-paketmessung.md` zur Paketmessung von Claude Code (PR #937). Alle zehn Verfahren sind Brent-gültig, überall gilt h₂ = 𝔥₂ = 0, und beide Testfälle aus Fables §2.5 treffen die Erwartung. Die Messung bestätigt Programm und Formeln, entscheidet (VD₀) aber nicht. Die HK8-Relationen haben 8 Träger und 5 Richtungen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Claude Code (Sonnet) für die Messung.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundsiebzigster Teil: Lesenotiz zu Lean-Paket D, Auftrag Lean-Paket E

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-d.md` zu Lean-Paket D (PR #939, Wegdatei Nr. 8–9: Zeilenmodell, Blockmodell, Begleiteigenbasis). 98 Sätze ohne `sorry`, beide Actions-Läufe grün, rund 1.500 Zeilen.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-e.md`: Lean-Paket E, Wegdatei Nr. 10–12 (Kontraktion, Kubikkern, Lifts und u + dim D = 8), zugeschnitten auf F′ und H.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Claude Code für Paket D.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundsiebzigster Teil: ChatGPT zur Summierbarkeit, Lesenotiz zu Lean-Paket E, Auftrag Lean-Paket F′

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-vd0-summierbarkeit.md` (ChatGPT, unverändert) mit Lesenotiz `pruefung-chatgpt-vd0-summierbarkeit.md`. Die Kanalbilanz (V5) auf dem Gesamtträger gibt nichts Neues; bei d = 0 folgt nur 𝔥₂ ≤ η + 2(ℓ − m), also wieder (M12). Die Summation bricht am Schnittterm χ der aktiven Blockanteile. (VD₀) bleibt offen.
- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-e.md` zu Lean-Paket E (PR #940, Wegdatei Nr. 10–12): 60 Sätze ohne `sorry`, Actions grün. Bewiesen ist u + dim D = 8, dazu die Folgerungen `finrank_Dsp_le_one` und `finrank_Dsp_eq_one`.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-f2.md`: Lean-Paket F′ mit der Quotientenbasis (G2a) und Q2, also u ≥ 7 und dim D ≤ 1, ohne Nr. 13–16. Es ersetzt Paket F des Bauplans.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT im Abo; Claude Code für Paket E.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundsiebzigster Teil: Fable-Auftrag zum Schnittterm χ

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-fable-schnittterm-chi.md`: eine Schranke für den Schnittterm χ, die die Kanalbilanz (V5) summierbar macht und (VD₀) oder ein c < 1 liefert, alternativ ein konkreter Gegenbefund. Abgeschickt als Bridge-Batch mit Denkstufe high, nach Freigabe durch Justus.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundsiebzigster Teil: Fable zum Schnittterm χ, Lesenotiz zu Lean-Paket F′, Auftrag Lean-Paket G

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/claude/fable-schnittterm-chi.md` (Fable über die Bridge, unverändert, rund 1,59 US-$; Kopie vom Bridge-Zweig `fable-chi-antwort`) mit Lesenotiz `pruefung-fable-schnittterm-chi.md`.
  - Der χ-Weg ist erschöpft: χ ist nur der umgeschriebene Schlupf von (V5), und dieser ist global ≤ 3η.
  - Neue Ansatzpunkte sind die Nichtlift-Vektoren mit T und N, (NL₀), die Netzstruktur (X3) und ein Hesse-Prüfstein.
  - Korrektur des Begleitchats: Beim Budget c·(ℓ − m) liegt die Schwelle über 63/13 bei c < 1/2, nicht bei c < 1.
- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-f2.md` zu Lean-Paket F′ (PR #943): Quotientenbasis G2a und Q2 (u ≥ 7) ohne Nr. 13–16, 29 Sätze, Actions grün.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-g.md`: Lean-Paket G, Wegdatei Nr. 17 und 15 (Quartikschnitt, Dichotomie, D ≠ ⊥), daraus u = 7 und dim D = 1.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, abgeholt, aus Teil 373); Claude Code für Paket F′.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundsiebzigster Teil: Auftrag Hesse-Prüfstein

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-claudecode-hesse-pruefstein.md` an Claude Code (Sonnet) nach Fable §5. Gefragt ist, ob es zur Hesse-Konfiguration aus zwölf Geraden mit zweidimensionalem Relationsraum lokale Blockdaten mit unabhängigen Quotientenklassen gibt. Gerechnet wird über F₇ oder F₁₃, mit Gegenprobe an Zufallsgeraden.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundsiebzigster Teil: Auftrag zur Forschungsrichtung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/auftrag-forschungsrichtung.md` an ChatGPT und Fable, unabhängig voneinander. Gefragt sind die drei lohnendsten Forschungsrichtungen neben der A₉-Formalisierung, jeweils mit Chance, Hauptrisiko, einem Lokal-global-Test und einem ersten Auftrag. Der Lokal-global-Test geht auf einen Hinweis von Justus zurück: Auf MathOverflow #265468 wurde eine Rangvermutung durch Tensorpotenzen mit Ziffernsummen-Schnitt widerlegt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge (Fable erst nach Freigabe).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundsiebzigster Teil: Forschungsrichtung, Antworten von ChatGPT und Fable

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/claude/fable-forschungsrichtung.md` (Fable über die Bridge, unverändert, rund 0,63 US-$) und `erkundung/chatgpt-forschungsrichtung.md` (ChatGPT, unverändert), dazu der Vergleich `erkundung/vergleich-forschungsrichtung.md`.
  - Beide halten den Moonshot für wenig aussichtsreich, empfehlen zuerst den Hesse-Prüfstein und nennen A₁₀.
  - Uneinig bei A₁₁: ChatGPT setzt es auf Rang 1. Fable rät ab, weil bei m = 11 weitere Familien offen sind; der Begleitchat folgt Fable.
  - Neu bei Fable: das Extremalprofil. 63/13 wird bei Δ_A = 12m/13 angenommen, also weit weg vom exakten Split-Fall. Die Arithmetik ist nachgerechnet.
  - Empfehlung: Hesse, dann Extremalprofil-LP (Claude Code), A₁₀ bei 2 ≠ 0 über die Brücke (38) (ChatGPT). A₁₁ ruht.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable); ChatGPT im Abo.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundsiebzigster Teil: Hesse-Prüfstein, Lean-Paket G, drei neue Aufträge

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-hesse-pruefstein.md` zum Hesse-Prüfstein (PR #946). Im lokalen Modell gibt es Blockdaten mit zwölf unabhängigen Klassen ab dim W ≥ 14, mit σ_a = σ_c = 0 und σ_b = 18 bei der universellen Lösung. Ein lokales Argument ohne T und N schließt Hesse also nicht aus. Einschränkung: σ_c = 0 folgt aus der Modellierung.
- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-g.md` zu Lean-Paket G (PR #947, Wegdatei Nr. 17 und 15): Quartikschnitt, Dichotomie, D ≠ ⊥, also dim D = 1 und u = 7. Rund 2.040 Zeilen, Actions grün.
- Neue Aufträge:
  - `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-h.md`: Lean-Paket H, Nr. 16, G0 und Defektgerade.
  - `erkundung/auftrag-claudecode-extremalprofil.md`: exaktes LP der 63/13-Zeilen mit Extremalprofil, dualem Zertifikat und hypothetischen Strata-Zeilen.
  - `erkundung/auftrag-chatgpt-a10-bruecke.md`: Ist die Brücke (38) charakteristikfrei? Damit wäre δ_H ≥ 1 für A₁₀ bei 2 ≠ 0 verfügbar.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Claude Code für Hesse und Paket G.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundsiebzigster Teil: ChatGPT zur Brücke (38)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/chatgpt-a10-bruecke.md` (ChatGPT, unverändert) mit Lesenotiz `erkundung/pruefung-chatgpt-a10-bruecke.md`. Die Projektionsmethode ist charakteristikfrei. Die Schranke 44 + δ_H braucht aber L = 17, also die Frobeniusrelation und damit Charakteristik 2. Bei 2 ≠ 0 gibt die Brücke nur 45 + δ_H, also kein δ_H ≥ 1. Der Hebel aus Fables Richtung 2 trägt nicht; am Text von AF §7.1 bestätigt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT im Abo.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtzigster Teil: Lesenotizen zu Lean-Paket H und zum Extremalprofil

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-h.md` zu Lean-Paket H (PR #950, Wegdatei Nr. 16): `defect_line_G0`, G0, defekte und nichtdefekte Geraden. 34 Sätze, Actions grün.
- Lesenotiz `erkundung/pruefung-claudecode-extremalprofil.md` zum exakten LP der 63/13-Zeilen (PR #951).
  - Das Optimum ist der einzige Punkt (63, 21, 6)·m/13, also Δ_A = 6m/13. Fables Profil mit Δ_A = 12m/13 ist unzulässig.
  - Die Kappe ist bei c = 4/3 aktiv, nicht bei 7/6 wie in der Begleitdatei.
  - Der größte Hebel liegt bei den Paarraum- und Ω-Zeilen (5/26).
  - Die ungeprüften Strata-Zeilen aus PR #555 heben bis 44/9.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Claude Code für Paket H und das LP.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundachtzigster Teil: Aufträge zu den Strata (Fable), zu Lean-Paket I und zur Paarraumzeile (ChatGPT)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-150-31/quadratisch/auftrag-fable-gegenlesung-strata.md`: Gegenlesung von `antigravity-rangschranke.md` (PR #555, 06.12.2026, bisher nicht gegengelesen). Dazu die Frage, ob d_Ω = o(m) durch δ·m ersetzbar ist. Abgeschickt als Fable-Batch mit Denkstufe high, nach Freigabe durch Justus.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-i.md`: Lean-Paket I, Wegdatei Nr. 18–20 (G1, G2b, G3, G4). G2a wird aus F′ übernommen.
- Neuer Auftrag `erkundung/auftrag-chatgpt-paarraumzeile.md`: eine charakteristikfreie Verschärfung einer der Zeilen D_S ≤ u + d + q, q ≤ g + d und d_Ω ≤ d am Extremalprofil, ohne die ungeprüften Strata-Zeilen.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundachtzigster Teil: ChatGPT zur Paarraumzeile (N0+, 354/73)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md` (ChatGPT, unverändert) mit Lesenotiz `pruefung-chatgpt-paarraumzeile.md` und Prüfskript `begleitchat-zertifikat-n0plus.py`.
  - Neu ist die Verschärfung N0+ der Paarraumzeile: u_S entfällt rechts, wegen der Disjunktheit (c₁²W + c₁c₂W) ∩ c₁U_S = 0 aus T7.
  - Damit gibt das LP der charakteristikfreien Zeilen, ohne GA §1.5, die Steigung 354/73 ≈ 4,8493 > 63/13.
  - Das ganzzahlige duale Zertifikat ist im Begleitchat exakt nachgerechnet und stimmt unter den verwendeten Zeilen.
  - Offen sind die Gegenlesung des neuen Schritts §2.2 und die Quellen der zwei zusätzlichen Zeilen `eps-nu-us` und `DS-u-us-ell0`.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT im Abo; ein kurzer Prüflauf im Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundachtzigster Teil: Fable-Auftrag zu N0+

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-150-31/quadratisch/auftrag-fable-gegenlesung-n0plus.md`: Gegenlesung des neuen Schritts von N0+ an drei Stellen (Disjunktheit aus T7, Injektivität von c₁ auf der Summe, Zählung in 𝒬) und der Quellen der Zeilen `eps-nu-us` und `DS-u-us-ell0`. Abgeschickt als Fable-Batch mit Denkstufe high, nach Freigabe durch Justus.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundachtzigster Teil: Fable zu N0+ und zu den Strata, Lesenotiz zu Lean-Paket I

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/steigung-150-31/quadratisch/claude/fable-gegenlesung-n0plus.md` und `fable-gegenlesung-strata.md` (Fable über die Bridge, unverändert, rund 0,93 und 1,50 US-$; Kopien vom Bridge-Zweig `fable-strata-n0plus`) mit gemeinsamer Lesenotiz `pruefung-fable-n0plus-strata.md`.
  - **N0+:** Der neue Schritt und die beiden Zusatzzeilen tragen. 354/73 ist charakteristikfrei gedeckt unter den Eingängen der 63/13-Kette; RET-v gehört zur Rückkehrkette.
  - **Strata:** 73/15 ist bedingt auf das nicht ausgeführte (G1). A1 und 243/50 brauchen 2 ≠ 0 und heben allein nur auf 606/125. 44/9 und 93/19 gelten nur bei d_Ω = 0. Ohne Stratum bleibt es bei 606/125 bzw. 63/13. Neu ist A1\*: Die Lücke in Charakteristik 2 ist genau δ_T.
- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-i.md` zu Lean-Paket I (PR #954, Nr. 18–20, G1–G4), Actions grün.
- Verbrauch: keine Subagenten; zwei Fremdmodell-Anfragen über die Bridge (Fable, abgeholt, aus Teil 381 und 383); Claude Code für Paket I.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundachtzigster Teil: Aufträge LP mit N0+ (ChatGPT), Lean-Paket J; Neon-Gegenlesung von N0+

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-150-31/quadratisch/auftrag-chatgpt-lp-n0plus.md`: N0+ in den LP-Systemen für 2 ≠ 0 (mit odd-Zeilen, mit und ohne A1) und für Charakteristik 2 (mit A1\*).
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-j.md`: Lean-Paket J, Wegdatei Nr. 21–22 (G5, G6), mit Hinweis auf die Einschränkung von G3 auf den Grundkörper.
- Neon-Gegenlesung von N0+ in der Gemini-App angestoßen, mit Gesamtdatei aus Paarraumzeile und EV und einem Prompt in Schritten.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundachtzigster Teil: Auftrag Lean-Paket zur Steigung 354/73

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-150-31/auftrag-lean-paket-354-73.md` an Claude Code: `N0plus_moving`, ε ≤ ν + u_S, D_S ≤ u + u_S + ℓ₀, `weighted_Z354` und `lower_bound_slope_354_73` über jedem Körper. Er baut auf `N0_moving`, `weighted_Z63` und `SlopeSixtyThreeFinal.lean` auf. Ablage unter `erkundung/steigung-150-31/lean/paket-354-73/`, mit einer Pfadzeile im Paket-Workflow.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundachtzigster Teil: N0+ bei Neon und in Lean, LP mit N0+, Lean-Paket J

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-150-31/quadratisch/neon-gegenlesung-n0plus.md` (Gemini 4 Neon, unverändert): N0+ trägt in allen drei Schritten, ohne Doppelabzug und charakteristikfrei.
- Neue Datei `erkundung/steigung-150-31/quadratisch/chatgpt-lp-n0plus.md` (ChatGPT, unverändert). Bei 2 ≠ 0 hebt N0+ das LP von 606/125 auf 1722/355. In Charakteristik 2 bleibt es mit RET-v bei 354/73, A1\* bringt nichts.
- Lesenotiz `pruefung-n0plus-lean-lp.md` zu Neon, zum LP und zum Lean-Paket 354/73 (PR #955, `paket-354-73/SlopePairSpacePlus.lean`). `lower_bound_slope_354_73`: 354·m ≤ 73·tensorRank K 3 2 m über jedem Körper, ohne `sorry`, Actions grün. RET-v liegt in Lean vor (`ret_v`). Offen: 1722/355 in Lean und die Aufnahme in den Hauptbaum.
- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-j.md` zu Lean-Paket J (PR #956, Nr. 21–22, G5 und G6), Actions grün.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Neon und ChatGPT im Abo; Claude Code für die Pakete 354/73 und J.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundachtzigster Teil: Merge-Konflikt PR #956, Auftrag Lean-Paket K

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- PR #956 (Lean-Paket J) hatte einen Konflikt in `erkundung/steigung-150-31/lean/paket-a9-module.txt` mit PR #955. Der Begleitchat hat `main` in den Zweig gemergt und beide Blöcke behalten (Paket 354/73, dann Paket J). Kein Force-Push.
- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-k.md`: Lean-Paket K, Wegdatei Nr. 23–24 (G7 über F(t) und über F, ρk = 3), mit Hinweis auf die beiden offenen Übergänge an Nr. 24. Neue Paketzeilen kommen künftig ans Ende der Modulliste.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundachtzigster Teil: Strategiesynthese Steigung 5, Moonshot Hasse-Paarraum

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien `erkundung/steigung-fuenf/forschungsstrategie-steigung-5.md` (Strategiesynthese, unverändert) und `chatgpt-moonshot-hasse-paarraum.md` (ChatGPT, unverändert) mit Lesenotiz `pruefung-strategie-und-hasse-paarraum.md`.
  - **Strategie:** Für 4,9 braucht es x/m ≥ 1/2. Hinreichend ist eine Kappe ℓ ≤ m + c·Δ_A mit c < 21/20; diese Herleitung ist nachgerechnet. Fünf Moonshots, Priorität M1–M3.
  - **Hasse-Paarraum:** Der Hasse-Graph w + S = G(f) gilt für alle Brent-Paare. Neue Zeilen H1 und H2, aber das LP bleibt bei 354/73, und eine hypothetische Zeile H3? gäbe nur 878/181. Damit ist der lokale Zeilenweg erschöpft.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT im Abo.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunzigster Teil: Aufträge zu den Moonshots M2 (ChatGPT) und M3 (Fable)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-chatgpt-m2-kreuzraum.md`: gemeinsame Normalform der A- und B-Split-Abflachung und ein Kreuzraum, der Δ_A und Δ_B koppelt. Abbruch, wenn nur eine Schranke für Δ_B ohne Rückwirkung entsteht.
- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-fable-m3-stoerung.md`: Störung der Operatoridentitäten aus Moonshot I für Δ_A > 0, mit dem Hasse-Graph als möglichem Baustein. Ziel sind Konstanten a und b mit a + b < 2,1. Abschicken nur nach Freigabe durch Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihunderteinundneunzigster Teil: Ergebnisse zu M2 (ChatGPT) und M3 (Fable), Gemini-Einschätzungen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Dateien unter `erkundung/steigung-fuenf/`, jeweils unverändert: `chatgpt-m2-kreuzraum.md` (ChatGPT), `claude/fable-m3-stoerung.md` (Fable, Bridge-Batch), `gemini-app-m1-m2-einschaetzung.md` (Gemini-App, zwei Teile). Dazu die Lesenotiz `pruefung-m2-m3-gemini.md` und die Skripte `begleitchat-lp-kappe-c.py` und `begleitchat-m2-sl2-pruefung.py`.
  - **M2:** gemeinsame Normalform und Kreuzzeilen M2.1–M2.4, keine neue Steigung.
  - **M3:** Defektbilanz Δ = 2ρ_C + δ_Y + γ, a ≤ 3 (a = 1 bei ε₁ = 0). Die Konstante b hängt am offenen Lift-Kernlemma, keine neue Steigung.
  - **Gemini:** Die Kopplung ρ₁₁ ≤ r − 3m − u_A und das sl₂-Bündel tragen. Die Vermutung zur Kappe trifft nicht zu: Das volle LP braucht für 4,9 weiter c < 21/20 (gerechnet). Um 354/73 zu schlagen, genügt c < 59/48.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable-Batch M3, nach Freigabe); ChatGPT und Gemini-App im Abo.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertzweiundneunzigster Teil: Aufträge zu echten Verfahren, zum sl₂-Netz und zur Literatur

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Dritter Gemini-Teil (Verknüpfung M1–M3, ⟨4,2,m⟩) unverändert an `gemini-app-m1-m2-einschaetzung.md` angehängt, Lesenotiz um §8 ergänzt.
- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-claudecode-reale-verfahren.md`: Δ_A, Δ_B, n_ij, Kreuz- und Netzränge an echten Verfahren. Dazu Flip-Graph-Suche bei r = 5m für ⟨3,2,3⟩ und ⟨3,2,4⟩ sowie AlphaEvolve ⟨4,2,5⟩ mit Rang 32.
- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-chatgpt-sl2-netz.md`: das Netz {D_M : M ∈ sl₂} als gemeinsames Objekt von M1 und M2. Gesucht ist die Bezahlung des Rangabfalls auf der nilpotenten Konik.
- Neuer Auftrag `erkundung/literatur/auftrag-gemini-deep-research-sl2-netz.md`: Räume von Matrizen auf P², Kronecker-Köcher und konstanter Jordan-Typ, Strassen- und Koszul-Gleichungen, Grenzrang von ⟨3,2,m⟩, KI-gestützte Arbeiten 2025–2026.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Websuche durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertdreiundneunzigster Teil: Lean-Paket K, vierter Gemini-Teil, Aufträge überarbeitet

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/char2-allgemein/claude/pruefung-paket-a9-k.md` zu Lean-Paket K (PR #961, Nr. 23–24). Actions sind grün, kein `sorry`. Die offenen Übergänge an Nr. 24 sind als eigene Sätze geschlossen. Statt F(t) wird ein generisches t ∈ F gewählt.
- Vierter Gemini-Teil unverändert an `gemini-app-m1-m2-einschaetzung.md` angehängt, Lesenotiz um §9 ergänzt. Die LP-Rechnung `begleitchat-lp-kappe-c.py` ist erweitert:
  - Bei Δ_A = 0 liegt die Decke bei 44/9.
  - Eine Zeile x ≥ γΔ_A hebt höchstens bis knapp 4,87.
- Auftrag `auftrag-claudecode-reale-verfahren.md` geht jetzt an Codex oder Claude Code. Neu ist ein optionaler Punkt zum gestörten Büschel (h₀, h₁, h₂, a).
- Auftrag `auftrag-chatgpt-sl2-netz.md` ist neu gefasst. Gefragt ist jetzt die nichtgenerische Sekantenanordnung bei Δ = 0, weil der Rangabfall auf der Konik trivial bezahlt ist.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertvierundneunzigster Teil: sl₂-Netz (ChatGPT), Defektmessung an echten Verfahren (Codex), Hinweis zu Schemata-Sammlung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/chatgpt-sl2-netz.md` (ChatGPT, unverändert). Sie enthält die exakte Sekantenformel (SN) im beidseitig exakten Split und einen abstrakten linearen Zeugen bei 44/9. Keine neue Steigung.
- Lesenotiz `erkundung/steigung-fuenf/pruefung-sl2-netz-und-reale-verfahren.md` zu dieser Datei und zum Codex-Bericht aus PR #962. Prüfskript `begleitchat-zeuge-w1.py`: Zeuge W1 für ⟨3,2,3⟩ mit r = 15 und Δ_A = Δ_B = 1 über F₂ nachgerechnet.
  - Echte kurze Verfahren mit Δ > 0 existieren. An ihnen ist a ≥ 2, also trägt der Kronecker-Umweg nicht.
  - AlphaEvolve ⟨4,2,5⟩ mit r = 32 hat Δ_A = Δ_B = 0. Ein Argument gegen Mauer 1 braucht deshalb eine Zutat, die nur für n = 3 gilt.
- Neue Notiz `erkundung/literatur/dot-aviv-stack-notiz.md` (Hinweis von Dot, nicht nachgeprüft).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT im Abo, Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 11.12.2026 · Erkundung außerhalb der Stufen, dreihundertfünfundneunzigster Teil: Auftrag an Fable zur Zutat, die es nur bei n = 3 gibt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-fable-n3-zutat.md`. Gesucht ist eine Aussage über die Ω-Terme im exakten Split, die für n = 3 gilt und am AlphaEvolve-Verfahren für ⟨4,2,5⟩ verletzt ist. Dazu ein Messauftrag zum Test. Abschicken nur nach Freigabe durch Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, dreihundertsechsundneunzigster Teil: Fable zur Zutat für n = 3, Literaturbericht zum sl₂-Netz, Auftrag Schnittgraph

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/claude/fable-n3-zutat.md` (Fable, Bridge-Batch, unverändert). Inhalt:
  - Faserschranke (F) |Ω_y| + dim X^y ≤ n und für n = 3 die Zwei-Geraden-Regel (Z3);
  - Satz T: Unter Hypothese (U) gilt im exakten Split ℓ ≤ m.
- Lesenotiz `pruefung-fable-n3-zutat.md` mit den Skripten `begleitchat-hk-schnittgraph.py` und `begleitchat-ae-schnittgraph.py`.
  - (F) nachgerechnet.
  - HK5–HK8 haben Kreise als Schnittgraphen.
  - Am ⟨4,2,5⟩-Verfahren gilt (U) vollständig, und der Schnittgraph ist dreiregulär. Gebrochen ist nur die Blockfüllung, die n = 3 braucht.
  - Lücke: (U).
- Neuer Auftrag `auftrag-codex-schnittgraph.md`: (U), (F) und der Schnittgraph an HK3–HK8, an den F₂-Sechserkernen und am Blockkern m = 24.
- Neue Dateien `erkundung/literatur/gemini-deep-research-sl2-netz.pdf` (Gemini Deep Research, unverändert) mit Notiz. Keine Vorarbeit zum Netz D_M gefunden; der Grenzrang von ⟨3,2,3⟩ ist 14.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable-Batch, nach Freigabe, rund 2,40 $); Gemini Deep Research im Abo.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, dreihundertsiebenundneunzigster Teil: Lesenotiz zum Schnittgraphen an Blockkernen

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/steigung-fuenf/pruefung-codex-schnittgraph.md` zum Codex-Bericht in PR #965. Die Sechserkerne und der Kern m = 24 verletzen (U) nur durch Fächer aus drei Termen.
- Bilanz ℓ ≤ m + (s + θ − ℓ)/3, an HK, den Sechserkernen und dem Kern 24 nachgerechnet. Die Lücke in Satz T ist damit eine Schranke für die Fächerrelationen θ, vermutlich bezahlt durch Δ_B.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, dreihundertachtundneunzigster Teil: Auftrag an Fable zu Fächern und B-Defekt

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-fable-faecher.md`. Satz T soll ohne Hypothese (U) gefasst werden: Fächerrelationen θ sollen B-Defekt kosten (s + θ − ℓ ≤ c·Δ_B) oder bei Δ_B = 0 ausgeschlossen sein. Dazu ein Messauftrag für Codex. Abschicken nur nach Freigabe durch Justus.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, dreihundertneunundneunzigster Teil: Fable zu Fächern und B-Defekt, Auftrag ε-Kalkül

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Datei `erkundung/steigung-fuenf/claude/fable-faecher.md` (Fable, Bridge-Batch, unverändert). Inhalt:
  - Ein Fächer kommt auch bei Δ_A = Δ_B = 0 vor (Beispiel ℓ = 3, m = 5).
  - ε-Kalkül und Satz T′: Ein Überschuss braucht total redundante Teilkerne.
  - Drei-Punkte-Lemma D: im Drei-Punkte-Fall keine Zahlstelle Δ_B; am Kern 24 χ = 12.
  - B-Seite: dim T ≤ (1 + σ₁)Δ_B.
  - Offen bleibt Frage (Q).
- Lesenotiz `pruefung-fable-faecher.md` mit Skript `begleitchat-faecherbeispiel.py`: Kernzahlen des Fächerbeispiels und die ε/σ-Tabelle nachgerechnet. Der Drei-Punkte-Fall entspricht im Wesentlichen F₂, wo Hopcroft–Kerr bekannt ist. Für den allgemeinen Fall fehlt ein Mehrpunkt-Lemma D.
- Neuer Auftrag `auftrag-codex-epsilon.md`: C5, C1 und C7 aus Fable §7.
- Verbrauch: keine Subagenten; eine Fremdmodell-Anfrage über die Bridge (Fable-Batch, nach Freigabe, rund 2,70 $).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertster Teil: Lesenotiz zum ε-Kalkül und Zwischenbilanz Mauer 1

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Lesenotiz `erkundung/steigung-fuenf/pruefung-codex-epsilon.md` zum Codex-Bericht in PR #968, mit Skript `begleitchat-q-treffer.py`.
  - Das Fächerverfahren (27 Terme) besteht die Brent-Prüfung.
  - Gegenbeispiele zu (Q) über F₃ und F₄ (Pappus), alle mit σ ≥ ε, also ohne Überschuss.
  - Über F₂ kein Fund.
  - Zwischenbilanz: Der Weg über Schnittgraph und Redundanz ist ausgereizt, ε > σ ist äquivalent zur Ausgangsfrage.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhunderterster Teil: Aufträge Lean-Paket L und Schlupfsuche

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-l.md`: Lean-Paket L, Wegdatei Nr. 25–28, Doppel-Ausnahme-Geometrie, auf A bis K aufbauend.
- Neuer Auftrag `erkundung/steigung-fuenf/auftrag-codex-schlupfsuche.md`: Suche nach ergänzbaren Drei-Punkte-Kernen mit ε > σ über F₃ und F₄ (Anbau an die Pappus-Treffer, Stapeln, freie Suche).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `ergebnisse/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiter Teil: Gegenprüfung der Verfahren mit weniger als 5m Produkten (Pappus-Schlupfkopplung)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neuer Ordner `erkundung/steigung-fuenf/pappus/`:
  - ChatGPT-Übergabe `chatgpt-uebergabe-pappus-79.md` und Zertifikat `3x2x16-r79-pappus.json` (beide unverändert);
  - Gegenprüfung `begleitchat-gegenpruefung-pappus.md`;
  - die eigenen Prüfer `begleitchat-pruefung-json.py` und `begleitchat-pruefung-dump.py`.
- Mit den eigenen Prüfern nachgerechnet: volle Identität für ⟨3,2,16⟩ mit 79 Produkten (ChatGPT, GF(3); Codex, GF(3) und GF(4)) und für ⟨3,2,15⟩ mit 74 Produkten (Codex PR #971, GF(3) und GF(4)), jeweils Δ_A = Δ_B = 0.
- Mit Claim A folgen, vorbehaltlich einer Prüfung nach Abschnitt 5, die Ränge 74 und 79 in Charakteristik 3 und über F₄. Die Steigung 5 gilt dort nicht.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT und Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdritter Teil: Aufträge nach dem Pappus-Fund, Übergabe an einen neuen Begleitchat

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Neue Aufträge unter `erkundung/steigung-fuenf/pappus/`:
  - `auftrag-codex-pappus-koerper.md`: Verfahren als JSON festhalten, andere Körper, vor allem Charakteristik 0, kleinste Breite;
  - `auftrag-lean-pappus-rang.md`: Lean-Zertifikat für die Ränge 74 und 79 mit Claim A;
  - `auftrag-fable-pappus-mechanismus.md`: Mechanismus, erst nach dem Codex-Bericht.
- `erkundung/begleitchat-uebergabe.md`: neuer Abschnitt „Neuester Stand (12.12.2026)“ mit der Mathematik der letzten Läufe, dem Pappus-Fund und den offenen Aufträgen. Der alte Abschnitt bleibt als „Stand vom 10.12.2026“ erhalten.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierter Teil: Lesenotiz zum Pappus-Bau über weiteren Körpern

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex (PR #974): Der Pappus-Bau gelingt über GF(5), GF(7), GF(9), GF(101) und ℚ mit m = 15 und r = 74. Die rationalen Koeffizienten haben nur die Nenner 1, 2, 4, 8. In seiner Klasse fand Codex keinen Treffer für m = 9 bis 14.
- Neu unter `erkundung/steigung-fuenf/pappus/`:
  - `begleitchat-pruefung-q.py`: eigener exakter Prüfer über ℚ;
  - `begleitchat-lesenotiz-pappus-koerper.md`: Nachrechnung des ℚ-Zertifikats (alle Matrixeinheitenpaare, keine Fehler, Δ_A = Δ_B = 0) und Folgerungen. Mit Claim A folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R(⟨3,2,15⟩) = 74 über jedem Körper der Charakteristik ≠ 2.
- `auftrag-lean-pappus-rang.md`: neues Ziel 4 (Charakteristik ≠ 2 aus dem ℚ-Zertifikat).
- `erkundung/begleitchat-uebergabe.md`: Nachtrag im Abschnitt „Neuester Stand“.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfter Teil: Nachrechnung des rationalen Verfahrens für m = 16, Sichtung von Paket L

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex (PR #977): Verfahren für ⟨3,2,16⟩ mit 79 Produkten über ℚ (Variante linked), Nenner 1, 2, 4, 8. Der Begleitchat hat es mit `begleitchat-pruefung-q.py` exakt nachgerechnet: alle 192 Matrixeinheitenpaare stimmen, Δ_A = Δ_B = 0. Nachtrag §4 in `pappus/begleitchat-lesenotiz-pappus-koerper.md`. Mit Claim A folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R(⟨3,2,16⟩) = 79 über jedem Körper der Charakteristik ≠ 2.
- Lean-Kette A₉, Paket L (PR #975, Nr. 25 bis 28, `paket-a9-l/`): Beide Actions-Läufe sind grün, auch „Build listed packages“. Die Suche nach `sorry`, `native_decide`, `admit` und `axiom` in den beiden neuen Dateien bleibt ohne Treffer. Laut Bericht nennen alle 67 Axiomzeilen nur `propext`, `Classical.choice` und `Quot.sound`. Eine inhaltliche Lesenotiz steht aus.
- Fable-Batch zum Pappus-Mechanismus abgegeben (`claude:msgbatch_01EDRYjketgjDd7p4oxCfwUN`), Stand `main` @ `29b7f20`. Die Antwort steht noch aus.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fable, Batch); Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechster Teil: Pappus-Bau über GF(8) und GF(32), Sichtung des Lean-Zertifikats

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex (PR #980): Beide Varianten gelingen über GF(8) und GF(32), ohne ω mit ω² + ω + 1 = 0. Über GF(2) scheitert die Einbettung (7 statt 9 Punkte). Der Begleitchat hat alle vier Zertifikate mit `begleitchat-pruefung-gf2k.py` nachgerechnet: alle Matrixeinheitenpaare stimmen, Δ_A = Δ_B = 0. Nachtrag §5 in `pappus/begleitchat-lesenotiz-pappus-koerper.md`.
- Lean-Zertifikat (PR #979, `paket-pappus/`): Sätze `MatMulRank.Pappus.rank15_zmod`, `rank16_zmod`, `rank15_ne_two`, `rank16_ne_two` (`ringChar K ≠ 2`), `rank15_three`, `rank16_three` (`CharP K 3`), `rank15_four`, `rank16_four` (`CharP K 2` mit ω). Alle für `[Field K]` über `exact15`/`exact16` aus `yang_plus_one_from_twelve`.
  - Beide Actions-Läufe sind grün.
  - Kein `sorry`, `native_decide`, `admit` oder `axiom`.
  - Sechs Stellen mit `set_option maxHeartbeats 8000000 in`; der Auftrag hat das nicht ausgeschlossen.
  - Eine inhaltliche Lesenotiz steht aus.
- Verbrauch: keine Subagenten, keine neue Fremdmodell-Anfrage über die Bridge; Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebter Teil: symbolisches Verfahren über F₂(t), Literaturprüfung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex (PR #982): Beide Varianten liegen symbolisch über F₂[t, 1/(t(t+1))] vor. Der Begleitchat hat sie mit dem eigenen Prüfer `begleitchat-pruefung-f2t.py` als Identitäten in F₂[t] nachgerechnet (8.100 bzw. 9.216, keine Fehler; eine Gegenprobe mit verändertem Eintrag wird erkannt). Mit §2 der Lesenotiz und Claim A folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, dass die Ränge 74 und 79 über jedem Körper außer F₂ gelten.
- `pappus/chatgpt-literaturpruefung-unter-5m.md`: ChatGPT-Literaturbericht, unverändert. Unter 15 Quellen fand er kein Verfahren mit weniger als 5m Produkten; Sedoglavic' Tabelle führt ⟨2,3,15⟩ bei 75. Korrektur: Hopcroft–Kerr 1971 belegen 5m für 3×2×m über F₂ nicht allgemein. Lesenotiz §6.
- Gemini liest die Literatur parallel gegen; der Bericht steht aus. Der Fable-Batch (Fortsetzung `claude:msgbatch_013ZWdcRNJgyDQVRcxCuCLjQ`) steht aus.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fortsetzung des Fable-Batchs); Codex, ChatGPT, Gemini.
## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertachter Teil: Fable zum Pappus-Mechanismus

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `pappus/claude/fable-pappus-mechanismus.md` (Fable-Batch über die Bridge, Fortsetzung nach einem Lauf ohne Text): ε zählt Termgewichte (Satz 1), σ zählt Schlupfformen mit ε ≡ σ (mod 2) bei n = 3 (Satz 2). Der Pappus-Keim L₈ hat für jede nicht entartete Einbettung ε = σ = 1 (Satz 3, t, v ∉ {0, 1}), die Kopplung gelingt an jedem der sechs Punkte mit drei Geraden (Satz 4). In der Klasse mit disjunkten Gewichtsträgern ist 74/15 die beste Steigung und m = 15 die kleinste Breite (Satz 5, 6). Alles Handbeweise.
- Fable schlägt für F₂ einen Kandidaten mit neun Termen auf den Fano-Punkten vor, der ⟨3,2,17⟩ mit 84 Produkten über F₂ ergäbe. Messauftrag M1 für Codex, noch nicht gemessen.
- Gegenlesung durch ein Nicht-Claude-Modell steht aus; M1 ist die erste Messung.
- Verbrauch: keine Subagenten; zwei Fremdmodell-Anfragen über die Bridge für diesen Lauf (Fable-Batch ohne Text, Fortsetzung).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunter Teil: Literatur-Gegenlesung durch Gemini

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `pappus/gemini-literaturpruefung-unter-5m.pdf`: Gemini-Deep-Research-Bericht, unverändert. Er bestätigt den ChatGPT-Bericht: Kein Verfahren mit weniger als 5m Produkten für ⟨3,2,m⟩ ist bekannt, über keinem Körper. Sedoglavic führt m = 3 bis 32 bei 5m, und Hopcroft–Kerr beweisen die Schärfe nur für p ≤ 2 und p = n = 3. Lesenotiz §7.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Gemini (App).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzehnter Teil: Verfahren mit weniger als 5m Produkten über F₂

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex M1 (PR #985): Fables F₂-Kandidat trägt. Er ergibt ⟨3,2,17⟩ mit 84 Produkten über F₂; alle Messwerte entsprechen Fables Erwartung (m = 9 → 17, ε = 2, σ = 0). Der Begleitchat hat das Zertifikat mit zwei eigenen Prüfern nachgerechnet: alle Matrixeinheitenpaare stimmen, Δ_A = Δ_B = 0. Lesenotiz §8.
- Damit ist 5m vorbehaltlich einer Prüfung nach Abschnitt 5 über jedem Körper unterschritten (m = 15 für K ≠ F₂, m = 17 in Charakteristik 2). Über F₂ gilt 83 ≤ R(⟨3,2,17⟩) ≤ 84.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertelfter Teil: Verfahren für m = 14 aus überlappenden Keimen, Suche nach kleinen Keimen, Gegenlesung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- ChatGPT M7 (`pappus/chatgpt-pappus-m7.md`, Zertifikate `3x2x14-r69-gf3-m7.json`, `3x2x14-r69-gf4-m7.json`): zwei Pappus-Keime mit einem gemeinsamen Term ergeben ⟨3,2,14⟩ mit 69 Produkten über GF(3) und GF(4). Der Begleitchat hat beides mit eigenen Prüfern nachgerechnet: alle Matrixeinheitenpaare stimmen, Δ_A = Δ_B = 0. Mit Claim A folgt R = 69 in Charakteristik 3 und über F₄ (Lesenotiz §9).
- ChatGPT M6 (`pappus/chatgpt-pappus-m6.md`): Keine Keime mit höchstens sieben Termen über F₃, F₄, F₅.
- ChatGPT, Gegenlesung von Fables Satz 3 und 4 (`pappus/chatgpt-gegenlese-pappus-satz3-4.md`): Beide tragen; Lücken sind benannt und repariert.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT (drei Chats).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzwölfter Teil: Lean für alle Körper außer F₂, m = 14 auf allen Körpern, Suche bei m = 13

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex, Lean (PR #988, `paket-pappus/`): `ranks_of_third` (74 und 79 über jedem Körper mit einem a ∉ {0, 1}), `ranks_finite`, `ranks_infinite`, `rank17_upper` (≤ 84 in Charakteristik 2), `rank17_lower` (≥ 83). Die Identität in Charakteristik 2 läuft über einen Polynomtest mit `poly_sound`, ohne `native_decide`. Der Begleitchat hat gesichtet: beide Actions-Läufe grün, kein `sorry`, `native_decide`, `admit` oder `axiom`.
- Codex (PR #990): Der M7-Bau für ⟨3,2,14⟩ mit 69 Produkten liegt über ℚ (Nenner 1, 2, 4) und symbolisch über F₂[t, 1/(t(t+1))] vor. Der Begleitchat hat beides mit eigenen Prüfern nachgerechnet, ohne Fehler. Mit Claim A folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R(⟨3,2,14⟩) = 69 über jedem Körper außer F₂. Lean für m = 14 steht aus.
- ChatGPT (`pappus/chatgpt-pappus-m7-r64.md`, Programme und Rohausgaben in `chatgpt-pappus-m7-r64-reproduktion/`): In der Klasse zweier Pappus-Keime mit Schnitt 2 oder 3 gibt es über GF(4), GF(5), GF(7), GF(8) keinen Kern für ⟨3,2,13⟩ mit 64 Produkten. Alle 5.832 Blockprüfungen mit D = 17 ergeben Rang 38 statt 39. Das ist ein negatives Ergebnis nur in dieser Klasse.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Codex, ChatGPT.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreizehnter Teil: Auftrag zur Dichte der Ersparnis

Außerhalb der Stufen, ungeprüft, kein Status.

- `pappus/auftrag-fable-dichte.md`: Forschungsauftrag an Fable zur wahren Steigung (Konstruktion dichterer Kerne oder Schranke für ε − σ). Parallel dazu ein ChatGPT-Auftrag mit rechnerischem Blick (im Chat, nicht abgelegt).
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierzehnter Teil: Grund der Rang-38-Barriere, vier Keime

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `pappus/chatgpt-pappus-warum-rang-38.md` (ChatGPT, Auftrag von Dot): Kreuztensor-Lemma. Haben zwei Pappus-Keime genau zwei gemeinsame Terme, bilden diese in beiden Keimen denselben vollständigen Zweierfächer, und sind die Gewichte dort proportional, dann sind die Q-Erzeuger modulo W abhängig. Das gilt über jedem Körper. Es erklärt den Rang 38 statt 39 bei m = 13 in der Zwei-Keime-Klasse. Die Identität ist symbolisch ausgeschrieben, ein Zeuge über GF(5) ist exakt nachgerechnet. Gegenlesung steht aus.
- `pappus/chatgpt-pappus-m7-vier.md` (ChatGPT, Auftrag des Begleitchats): Vier Pappus-Keime mit dem Ziel ℓ = 29, m = 27 (133 Produkte). Der beste Block über GF(4), GF(5) und GF(7) erreicht D = 35, e = ε = 4 und formal σ = 0, hat aber Q-Defekt 1 (dim(W + Q) = 80 statt 81). Kein Verfahren.
- Fable-Batch zur Dichte (`claude:msgbatch_01JXwKmpQrWmcnL6RYHqFGbh`): kein Text, das Denken hat alle Tokens verbraucht.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fable, ohne Text); ChatGPT (zwei Chats).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfzehnter Teil: Fable zur Dichte, Reparaturversuch am Viererblock

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `pappus/claude/fable-dichte.md` (Fable-Batch, Fortsetzung nach einem Lauf ohne Text). Alles sind Handrechnungen:
  - exakte Bilanz dim U = 4ℓ − D − x (Satz 7);
  - Verklebungssatz (Satz 8), der m = 14 mit 69 über jedem Körper mit mindestens drei Elementen aus Satz 3 herleitet und den M7-Anteil 1/4 der Fehlschläge vorhersagt;
  - Kantenlemma (Satz 9), unabhängig gleichwertig zu ChatGPTs Kreuztensor-Lemma;
  - Erhaltungssatz in der Klasse 𝔓 (Pappus-Träger mit privaten Termen, linear): Dort ist 69/14 die Grenze (Satz 10).
  - Außerhalb von 𝔓 nur ε − σ ≤ ℓ/3.
  - Neuer F₂-Kandidat: zwei Fano-Keime mit gemeinsamem Term ergeben ⟨3,2,16⟩ mit 79 Produkten über F₂. Messauftrag F1 für Codex.
- `pappus/chatgpt-pappus-rang80-reparatur.md` (ChatGPT, Auftrag von Dot): Am festen GF(5)-Viererblock gibt es keine Störung erster Ordnung der rechten Zeilen, die dim U von 80 auf 81 hebt. Das Zertifikat B = C·A ist angegeben.
- Hinweis von Dot (Chat): Mit Blöcken der Breite 14, 15 und 16 und Hopcroft–Kerr für die übrigen Reste folgt R ≤ 5m − ⌊m/14⌋ für m ≥ 3 über jedem Körper außer F₂.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fortsetzung des Fable-Batchs); ChatGPT.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechzehnter Teil: ⟨3,2,16⟩ mit 79 Produkten über F₂, Suche mit Pfadverklebung

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- ChatGPT, F1 (`pappus/chatgpt-fano-f1.md`, Zertifikat `3x2x16-r79-gf2.json`): Zwei Fano-Keime mit einem gemeinsamen Term ergeben ⟨3,2,16⟩ mit 79 Produkten über F₂. Alle Messwerte entsprechen Fables Erwartung (`claude/fable-dichte.md` §5). Der Begleitchat hat das Zertifikat mit zwei eigenen Prüfern nachgerechnet:

  ```text
  $ python3 begleitchat-pruefung-json.py 3x2x16-r79-gf2.json 2
  sha256 ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef
  unit-pair checks 192 failed 0  random checks 200 failed 0
  types [((1, 1), 62), ((2, 2), 17)]  Delta_A 0  Delta_B 0  5m - r = 1
  $ python3 begleitchat-pruefung-gf2k.py 3x2x16-r79-gf2.json 1 0b11
  ... m 16 r 79 unit-pair checks 192 failed 0 ... Delta_A 0 Delta_B 0
  ```

  Mit Claim A ((24·16 + 7)/5 = 78,2) und PR #988 folgt, vorbehaltlich einer Prüfung nach Abschnitt 5: **R_K(⟨3,2,16⟩) = 79 über jedem Körper**, auch über F₂. Die Steigung über F₂ ist höchstens 79/16.
- ChatGPT, G1 (`pappus/chatgpt-pappus-g1.md`): Keime mit 9 und 10 Termen über GF(3), GF(4), GF(5) und Verklebung entlang von Pfaden nach Satz 8 ergeben kein Verfahren für ⟨3,2,13⟩ mit 64 Produkten. Die Endwerte der Pfade sind null; der beste Rang ist 37 statt 39. Das Ergebnis gilt nur in dieser Klasse.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT (zwei Chats).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebzehnter Teil: Randreduktion bei 354/73

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `erkundung/steigung-150-31/chatgpt-354-73-d0-rand.md` (ChatGPT, Auftrag von Dot), alles Prosa:
  - Exakte Identität des Steigungsrests S = 73r − 354m als gewichtete Summe nichtnegativer Reste des Zertifikats.
  - Daraus 2ν ≤ S und dim D₀ ≥ (9/73)m + (23v + 15ν)/4 − (939/292)S.
  - Ein zusätzlicher Hebel: der Zusatzrang G der zweiten Koordinatenrückkehr modulo der ersten, mit G + 2ν ≤ S.
  - Eine Steigung über 354/73 folgte aus einer skalierenden Untergrenze für G. Diese ist offen; ein algebraisches Kontrollbeispiel zeigt, dass sie nicht aus der vorhandenen Θ-Separation folgt.
  - Keine neue Steigung.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtzehnter Teil: Fable zum Hebel der zweiten Rückkehr, A₁₀ mit Sondergeraden

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `steigung-150-31/claude/fable-354-73-hebel.md` (Fable-Batch über die Bridge), Prosa:
  - Geschlossene Formel w(f) = c₁²f₁ + c₂²f₂ auf D₀ (Satz A); Kern von w (Satz B).
  - Deckel r_w ≤ r_H + 2α + 2v ≤ 6v (Satz C), also G ≤ 6v. Die Ungleichung (O) ist damit kein erreichbares Ziel; an der Ecke S = v = 0 des Zertifikats ist der Hebel leer.
  - Identität (★): 355r − 1722m + 4δ ist eine nichtnegative Kombination der Reste. Jede Verbesserung von RET hebt die Steigung mit diesen 14 Zeilen höchstens auf 1722/355 ≈ 4,8507.
  - Nebenergebnis: In Charakteristik ≠ 2 ist δ = 0, und es folgt 355r ≥ 1722m, also die Steigung 1722/355 über 354/73. Lean-Auftrag L3 und Codex-Auftrag C1 formuliert, nicht ausgeführt.
  - Offene Aussage (K) über den Kern von w in Charakteristik 2.
- `char2-allgemein/chatgpt-a10-eine-rohgerade-pstern.md` (ChatGPT, Auftrag von Dot): A₁₀ bei 2 ≠ 0 mit genau einer Rohgeraden durch P_*. Der Fall wird in Prosa ausgeschlossen, auf Grundlage übernommener endlicher Kernsätze.
- `char2-allgemein/chatgpt-a10-zwei-rohgeraden-pstern.md` (ChatGPT, Auftrag von Dot): Mit zwei Rohgeraden durch P_* ist die Doppelpaarung lokal möglich. Ein explizites lokales Modell über ℚ liegt vor. Kein Ausschluss, die globale Fortsetzung ist offen.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fable); ChatGPT (zwei Chats).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunzehnter Teil: Nachrechnung der Zeile 1722/355

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- `steigung-150-31/chatgpt-354-73-c1.md` (ChatGPT, Fables Auftrag C1): Die Identität (★) gilt exakt. Aus ihr folgt mit δ = 0 die Schranke 355r ≥ 1722m. Das LP-Optimum des Zeilensatzes ohne RET-v ist 1722/355, mit zulässigem Punkt. Laut Bericht 354/73, Punkt 7, ist δ = 0 in Charakteristik ≠ 2 die Wahl im bestehenden Beweis. Fables Randstrecke gilt nur unter ν = 0, das aus den 14 Zeilen allein nicht folgt.
- Der Begleitchat hat (★) unabhängig nachgerechnet, mit eigener Koeffizientendarstellung ohne SymPy. Die Linearkombination stimmt exakt, und dieselben Zeilen reproduzieren mit den alten Gewichten das 354/73-Zertifikat.
- Codex hat den Lean-Auftrag (paket-1722-355) erhalten.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT, Codex.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzwanzigster Teil: Lean für 1722/355, Gegenlesung des Verklebungssatzes

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex, Lean (PR #1000, `paket-1722-355/`): `lower_bound_slope_1722_355 (K) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) : 1722 * m ≤ 355 * tensorRank K 3 2 m`, dazu Fables L1 und L2 (Formel für `wD0`, dim Mw ≤ 6v) und das Skript C1. Der Begleitchat hat gesichtet: „Build lean/“ grün, kein `sorry`, `native_decide`, `admit` oder `axiom`. Der Lauf „Build listed packages“ lief bei der Sichtung noch.
- `pappus/antigravity-gegenlese-satz8.md` (Antigravity, Gemini 4 Neon): Gegenlesung von Fables Verklebungssatz.
  - (ii) ⇒ (i) trägt. Das ist die Richtung, auf der die Konstruktionen beruhen (m = 14, F₂ bei m = 16).
  - (i) ⇒ (ii) gilt so nicht, sobald die Verklebung neue Fächerrelationen erzeugt (ΔD > 0). Die richtige Form ist dim U₀^⊥ = 2 + ΔD. Neon gibt eine Reparatur an.
  - Dazu kleinere Lücken: der Begriff „zulässig“, die Mehrdeutigkeit von σ(Ω₀), Bedingungen in der Fall-Tabelle und der Fall zweier Kanten an derselben Ecke.
- Folge für Satz 10 (Grenze 69/14 in der Klasse 𝔓): Ob sein Beweis die Richtung (i) ⇒ (ii) benutzt, ist zu prüfen. Bis dahin gilt die Grenze nur mit Vorbehalt.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; Codex, Antigravity.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundzwanzigster Teil: Gegenlesung des Vorschlags 228/47

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex (PR #1002, Entwurf): Untergrenze 47r ≥ 228m in Charakteristik 2 (`steigung-150-31/steigung-228-47.md`, `zertifikat_228_47.py`). Der Begleitchat hat das Skript im Repo ausgeführt: Linearkombination, LP-Optimum 228/47 und Verletzung der alten Randstrecke stimmen.
- `steigung-150-31/claude/fable-gegenlese-228-47.md` (Fable-Batch über die Bridge):
  - Eingang (1), die Paarraumzeile, trägt mit Reparatur. Das Lemma in §4.3 und die Rechnung in §4.4 halten.
  - Lücke L1: Die Schranke rk(u₂|_Y auf H) ≤ ν ist eine Bedingung an die Richtung t. Fable gibt zwei Reparaturen an: generisches t, oder eine zweite generische Richtung statt e₂.
  - Eingang (11) trägt. L2 ist ein offener Abgleich von D_S und A mit `dS` und `aS`.
  - Fables Decke 1722/355 gilt weiter für die 14 alten Zeilen; der Gewinn kommt allein aus der neuen Zeile 15.
  - Beobachtung: Zeile 15 scheint nicht an Charakteristik 2 zu hängen. Dann läge auch bei 2 ≠ 0 eine Untergrenze über 1722/355 (offen).
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fable).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundzwanzigster Teil: Vorschlag 558/115, Lageanalyse

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- Codex/Astra (PR #1004, Entwurf): Untergrenzen 115r ≥ 558m in Charakteristik 2 und 335r ≥ 1626m in Charakteristik ≠ 2 (`steigung-150-31/astra-steigung-558-115.md`, `zertifikat_558_115.py`). Der Begleitchat hat das Skript im Repo ausgeführt: Identitäten, LP-Punkte mit Rest null und die Verletzung der Punkte aus #1000 und #1002 stimmen.
- `steigung-150-31/antigravity-gegenlese-558-115-s32.md` (Antigravity, Gemini 4 Neon): §3.2 (Faktorisierung des zweiten Brent-Fehlers modulo U_S) und die Eingänge aus §2 und §3.1 mit den Lean-Sätzen abgeglichen. Urteil: trägt, in beiden Charakteristiken. §4 ist noch nicht gegengelesen.
- `chatgpt-lageanalyse-2026-12-12.md` (ChatGPT): Schwerpunkt auf Veröffentlichung und Konstruktionen; Untergrenzen nur noch prüfen und konsolidieren; A₁₀ und B₁₀/B₁₁ ruhen lassen.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT, Antigravity.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundzwanzigster Teil: ⟨3,2,27⟩ mit 133 Produkten über GF(7), Gegenlesung 558/115, F₂ bei kleinerer Breite, Palomar-Entwurf

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- ChatGPT, G2 (`pappus/chatgpt-pappus-g2.md`, Zertifikat `3x2x27-r133-gf7-g2.json`, Kern `chatgpt-g2-kern-gf7.json`): ein dichter Block mit vier Gewichten ohne private Terme (ℓ = 29, D = 35, x = σ = 0) ergibt ⟨3,2,27⟩ mit 133 Produkten über GF(7). Der Begleitchat hat das Zertifikat mit `begleitchat-pruefung-json.py` nachgerechnet: alle 324 Matrixeinheitenpaare stimmen, Δ_A = Δ_B = 0, 5m − r = 2. Damit ist die Steigung in Charakteristik 7 höchstens 133/27 ≈ 4,9259, also unter 69/14. Das liegt außerhalb von Fables Klasse 𝔓 und widerspricht Satz 10 nicht. Claim A gibt bei m = 27 nur R ≥ 131.
- ChatGPT (`steigung-150-31/chatgpt-gegenlese-558-115-s4-s6.md`): §4 bis §6 von #1004 gegengelesen. Die Zeilen (7) und (11) und beide Steigungsfolgerungen tragen, in beiden Charakteristiken; kein doppelter Dimensionsabzug. Mit Neons Gegenlesung von §3.2 ist #1004 damit vollständig von zwei Nicht-Astra-Modellen gelesen.
- ChatGPT (`pappus/chatgpt-fano-g1-f2.md`): Über F₂ gibt es in der Klasse der Keime mit 9 und 10 Termen kein Verfahren für m = 15 mit 74 oder m = 14 mit 69 Produkten; der beste Kandidat hat Rang 44 statt 45. Der Keimkatalog (`keims.json`, 2,7 MB) liegt nicht im Repo.
- `erkundung/palomar-entwurf-pappus.md`: ChatGPT-Entwurf für einen Registry-Eintrag, nicht eingereicht.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfrage über die Bridge; ChatGPT (vier Chats).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundzwanzigster Teil: ⟨3,2,27⟩ mit 133 Produkten über weiteren Körpern und über ℚ, Reparatur von Satz 10

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5.

- ChatGPT (`pappus/chatgpt-pappus-g2-koerper.md`, Zertifikate `3x2x27-r133-{gf8,gf9,gf11,gf13,gf17,q}-g2.json`): G2-Blöcke für ⟨3,2,27⟩ mit 133 Produkten über GF(8), GF(9), GF(11), GF(13), GF(17) und ein exakter rationaler Lift des GF(7)-Kerns.
  - Der Begleitchat hat nachgerechnet: ℚ exakt mit `begleitchat-pruefung-q.py`, GF(11), GF(13), GF(17) mit `begleitchat-pruefung-json.py`, GF(8) mit `begleitchat-pruefung-gf2k.py`. Alle 324 Matrixeinheitenpaare stimmen, Δ_A = Δ_B = 0. GF(9) hat er nicht eigens nachgerechnet.
  - Folgerung, vorbehaltlich einer Prüfung nach Abschnitt 5: R(⟨3,2,27⟩) ≤ 133 über jedem Körper der Charakteristik 0, also eine Steigung von höchstens 133/27 ≈ 4,9259 dort.
  - Die Nennerprimzahlen des ℚ-Zertifikats sind 2, 3, 5, 7, 13, 31, 47, 61, 67, 109, 31189. Charakteristik 7 und 13 sowie Körper mit GF(8) oder GF(9) sind durch die endlichen Zertifikate abgedeckt; die übrigen dieser Charakteristiken sind offen.
- Fable (`pappus/claude/fable-satz10-reparatur.md`, Bridge-Batch): Satz 10, die Grenze 69/14 in der Klasse 𝔓, trägt mit Reparatur. Er braucht nur die gültige Hälfte von Satz 8. Fable ersetzt den Zweikeim-Schritt durch ein Zählargument (Lemma K), ergänzt einen fehlenden Fall bei ℓ₀ = 7 und korrigiert „f = 0“ zu D ≥ 9k. G2 liegt außerhalb von 𝔓, ein Widerspruch besteht also nicht.
- Verbrauch: keine Subagenten, eine Fremdmodell-Anfrage über die Bridge (Fable); ChatGPT.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundzwanzigster Teil: ⟨3,2,27⟩ mit 133 Produkten über allen Körpern außer F₂, ⟨3,2,13⟩ mit 64 Produkten, Lagebeurteilung durch Neon

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: Die ChatGPT-Berichte `chatgpt-pappus-g2-ausnahmechar.md` und `chatgpt-g2-klein.md`. Die Zertifikate `3x2x27-r133-{gf3,gf4}-g2.json`, `3x2x27-r133-q-23.json` (Nenner-kgV 192) und `3x2x27-r133-f2t-g2-readable.json`. Der GF(2)-Kern `chatgpt-g2-core-gf2-best1.json` (kein Verfahren). Die Zertifikate `3x2x13-r64-{gf7,gf11,gf13}-g2-small.json`. Die Lagebeurteilung `gemini-neon-lagebeurteilung.md` (Gemini 4 Neon in der App, nach einer Zusammenfassung von ChatGPT). Dazu der neue Prüfer `begleitchat-pruefung-f2t-allgemein.py` (F₂(t) mit beliebigen Nennern).
- Der Begleitchat hat alle sieben Tensorzertifikate mit eigenen Prüfern nachgerechnet: keine Fehler, Δ_A = Δ_B = 0. Der neue F₂(t)-Prüfer wurde mit einem Mutationstest kontrolliert. Lesenotiz: `begleitchat-lesenotiz-pappus-koerper.md` §10.
- Folgerungen, vorbehaltlich einer Prüfung nach Abschnitt 5:
  - R_K(⟨3,2,27⟩) ≤ 133 für jeden Körper K ≠ F₂, also eine Steigung von höchstens 133/27 dort.
  - R(⟨3,2,13⟩) = 64 über GF(7), GF(11), GF(13) und deren Erweiterungen; mit Claim A ist das ein exakter Rang. Damit ist die Aussage überholt, m = 13 sei in allen geprüften Klassen negativ.
- Nachgetragen: Neon hat die Zertifikate über GF(9) und ℚ zu m = 27 aus Teil vierhundertvierundzwanzig unabhängig nachgerechnet (324 Paare, keine Fehler, SHA-256 stimmt).
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT und Gemini liefen in den Apps von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundzwanzigster Teil: ⟨3,2,13⟩ mit 64 Produkten über ℚ und kleinen Körpern

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`:
  - der ChatGPT-Bericht `chatgpt-g2-klein-koerper.md`;
  - die Zertifikate `3x2x13-r64-{q-from3,q-from11,q-from13,gf3-new,gf4-new,gf5-new,gf8-new,gf9-new}.json`;
  - der neue Prüfer `begleitchat-pruefung-gf9.py`.
- Der Begleitchat hat alle acht Zertifikate mit eigenen Prüfern nachgerechnet: keine Fehler, Δ_A = Δ_B = 0. Lesenotiz: `begleitchat-lesenotiz-pappus-koerper.md` §11.
- Folgerung, vorbehaltlich einer Prüfung nach Abschnitt 5: R_K(⟨3,2,13⟩) = 64 in jeder Charakteristik ≠ 2 (ℤ[1/2]) und für jeden Körper der Charakteristik 2, der GF(4) oder GF(8) enthält. Offen sind die übrigen Körper der Charakteristik 2.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundzwanzigster Teil: Suche nach G2 unter ℓ = 14

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: der ChatGPT-Bericht `chatgpt-g2-unter-14.md`.
- Stichprobensuche bei ℓ = 13 über GF(7), GF(11), GF(13). Es gibt keinen Block mit x = 0 und also kein Verfahren für ⟨3,2,12⟩ mit 59 Produkten. Die besten Kerne erfüllen H, scheitern aber an genau einer Q-Relation modulo W. Das ist kein Ausschluss.
- Abgelegt dazu die Kernzeugen `chatgpt-g2-unter-14-best-*.json` und der neue Prüfer `begleitchat-pruefung-g2-unter-14.py`. Der Begleitchat hat die Rangzahlen und die drei Q-Relationen mit eigenem Code nachgerechnet; sie stimmen. H ist nicht nachgerechnet. Lesenotiz: `begleitchat-lesenotiz-pappus-koerper.md` §12.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundzwanzigster Teil: Fable zu dichten Blöcken

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: die Fable-Antwort `claude/fable-dichte-bloecke-codes.md` und die Lesenotiz `begleitchat-lesenotiz-fable-dichte-bloecke.md`.
- Inhalt: die Kennzahl θ = δ/e mit 5r = 24m + δ, ein duales Kriterium, drei Strukturlemmata und eine Vollrang-Schranke (69/14 in der Klasse 𝔐, wenn alle lokalen Ränge voll sind). Dazu fünf Rechentests.
- Der Begleitchat hat die Kennzahlen nachgerechnet; sie stimmen. Er weist auf eine Lücke hin: Fables Ausschluss von ℓ = 12 und ℓ = 11 bei e = 2 stützt sich auf Claim A, der erst ab m = 12 gilt. ⟨3,2,11⟩ mit 54 und ⟨3,2,10⟩ mit 49 Produkten sind durch die bekannten Untergrenzen nicht ausgeschlossen.
- Verbrauch: keine Subagenten; eine Bridge-Anfrage (Fable, Batch, von Justus freigegeben).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundzwanzigster Teil: ⟨3,2,13⟩ mit 64 Produkten über F₂(t)

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: der ChatGPT-Bericht `chatgpt-g2-klein-f2t.md` und das Zertifikat `3x2x13-r64-f2t-g2-readable.json`.
- Der Begleitchat hat das Zertifikat mit eigenem Prüfer nachgerechnet: keine Fehler, Nenner t²(t+1)². Lesenotiz: `begleitchat-lesenotiz-pappus-koerper.md` §13.
- Folgerung, vorbehaltlich einer Prüfung nach Abschnitt 5: R_K(⟨3,2,13⟩) = 64 und R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/13⌋ (m ≥ 3) für jeden Körper K ≠ F₂.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreißigster Teil: Gegenlesung des Punktsatzes und SAT-Suche über F₂

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `gemini-neon-gegenlesung-punktsatz.md` und `antigravity-fano-sat-f2-l14.md`, beide aus Antigravity (Gemini 4 Neon).
- Neon liest Fables Punktsatz im Dreigeradenfall gegen; Urteil: trägt. Der Begleitchat hat die Herleitung nachvollzogen.
- Die SAT-Suche findet über F₂ bei ℓ = 14 keinen Block in der Klasse 𝔐 (vollständig, zwei Solver); der beste Abstand ist (1, 1). Allgemeinere Kerne sind nur teilweise abgedeckt. Nicht nachgerechnet, weil die Skripte nicht vorliegen. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §4 und §5.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; Antigravity von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinunddreißigster Teil: Fables Tests T1 und T2, A₁₀ mit zwei Sondergeraden

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-t1-t2-dichte-bloecke.md` mit Skripten im gleichnamigen Ordner und dem neuen Prüfer `begleitchat-pruefung-g2-stabilisator.py`; `erkundung/char2-allgemein/chatgpt-a10-z7-t1-t2-zwei-sondergeraden.md` mit Lesenotiz `begleitchat-lesenotiz-a10-zwei-sondergeraden.md`.
- T1: Prüfredundanz gleich m in allen sechs Blöcken, Paarlemma in 𝔐 bestätigt; Fables Aussage über F₂ (nur Kanten und Triaden) ist am binären 79er widerlegt. T2: G2 zerfällt nicht (Stabilisatoralgebra nur Skalare, vom Begleitchat unabhängig nachgerechnet). Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §6.
- A₁₀: T1 und T2 gelten auch mit zwei Sondergeraden; Dots Zählung trägt (gelesen, nicht gegengelesen).
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiunddreißigster Teil: Daten der Fano-Suche nachgerechnet

- Antigravity hat seine SAT-Skripte und Orbit-Zeugen per PR #1015 unter `erkundung/steigung-fuenf/pappus/antigravity-fano-sat/` abgelegt.
- Der Begleitchat hat die drei Orbit-Zeugen mit eigenem Prüfer nachgerechnet (m = 13, dim U = 38 statt 39, eine Q-Relation), und die Kodierung der Einzelgewichts-Schranke ist geklärt. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §5.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiunddreißigster Teil: erweiterte Suche bei ℓ = 13 und 12, Auftrag an Fable

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-g2-erweitert.md`, die sechs besten Kerne `chatgpt-g2-erweitert-best-*.json` und der Fable-Auftrag `claude/auftrag-fable-eine-relation.md`.
- Kein Block mit x = 0 bei ℓ = 13 oder 12 (Stichprobe); alle Blöcke haben x = 1 mit einer kurzen Q-Relation. Die sechs Kerne hat der Begleitchat mit eigenem Prüfer nachgerechnet. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §7.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierunddreißigster Teil: Gegenlesung zu A₁₀ mit zwei Sondergeraden, Fable-Batch

- Abgelegt: `erkundung/char2-allgemein/gemini-gegenlesung-a10-t1-zwei-sondergeraden.md` (Gemini-App, mit Begleitdatei). Urteil zu §2 und §3 des ChatGPT-Berichts: trägt. Lesenotiz: `begleitchat-lesenotiz-a10-zwei-sondergeraden.md`, Nachtrag.
- Fable-Batch `claude:msgbatch_011jdDUaKJzDHkyo5hLk2oYJ` zur Q-Relation abgeschickt (Auftrag `pappus/claude/auftrag-fable-eine-relation.md`, ref a81aa9e8), von Justus freigegeben; Ablage als `pappus/claude/fable-eine-relation.md`. An ChatGPT vergeben: Block mit e = 4 bei ℓ = 27.
- Verbrauch: keine Subagenten; eine Bridge-Anfrage (Fable, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfunddreißigster Teil: Suche mit e = 4, Fable zur einen Relation

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-g2-e4-unter-28.md` mit zwei gekoppelten Kernen, `claude/fable-eine-relation.md`, neuer Prüfer `begleitchat-pruefung-stabilisator-kern.py`.
- e = 4 bei ℓ = 27 und 26: kein Block, bester Abstand x = 1, auch an unzerlegbaren Kernen (nachgerechnet). Fable: Monotonie von x unter Teilkernen, Schnittbudget, Kollaps- und Keimlemma; die Q-Relation des ℓ = 12-Kerns kommt aus einem Teilkern mit fünf Termen (nachgerechnet). Kein Hindernis für die ganze Klasse. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §8 und §9.
- Verbrauch: keine Subagenten; die Bridge-Anfrage ist in Teil vierhundertvierunddreißig gezählt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsunddreißigster Teil: Gegenlesung von Fables Sätzen A–D, Tests T6 und T7

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-gegenlesung-eine-relation.md`, `chatgpt-t6-t7-eine-relation.md` und der Prüfer `begleitchat-pruefung-t6-richtung.py`.
- Gegenlesung: A und B tragen, C und D mit Reparatur. T6: Bei allen zwölf x = 1-Kernen verletzt genau eine Richtung ihr Kollapsbudget um eins, und der minimale Teilkern ist der Q-Träger. T7 bestätigt die Vorhersagen am 64er. Zwei Kerne vom Begleitchat nachgerechnet. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §10.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenunddreißigster Teil: Kollapsfilter, Starrheitstransfer und Geradenkomponenten-Schranke

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-t8-kollapsfilter.md` mit `chatgpt-t8-obstruktionen/`, `chatgpt-starrheit-transfer.md`, `chatgpt-whiteley-geradenkomponenten.md` und der neue Prüfer `begleitchat-pruefung-teilkern.py`.
- T8: Bei ℓ = 13 (e = 2) besteht kein Kandidat Fables Filter; in jedem der 118 konstruktiven Rangmuster bleibt eine Komponente unüberdeckbar. Starrheit: Die Übersetzung trägt als Inzidenz-Hebungssystem (Whiteley). Die neue Geradenkomponenten-Schranke erklärt auch die beiden e = 4-Beinahetreffer durch einen lokalen Kollaps; die Teilkerne hat der Begleitchat exakt nachgerechnet. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §11.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtunddreißigster Teil: Gegenlesung der Geradenkomponenten-Schranke, Fable-Batch

- Abgelegt: `erkundung/steigung-fuenf/pappus/gemini-gegenlesung-gks.md` (Gemini-App, mit Begleitdatei). Urteil zu §2.3 und §2.4 von `chatgpt-whiteley-geradenkomponenten.md`: trägt. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §12.
- Fable-Batch `claude:msgbatch_015eecJ4FpBrJEjzRoF9nrs1` abgeschickt (Auftrag `pappus/claude/auftrag-fable-schranke-14.md`, ref 34229fcd), von Justus freigegeben; Ablage als `pappus/claude/fable-schranke-14.md`. ChatGPT sucht bei e = 4 mit GKS-Filter.
- Verbrauch: keine Subagenten; eine Bridge-Anfrage (Fable, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertneununddreißigster Teil: Lean für die Untergrenzen 558/115 und 1626/335, e = 4 mit GKS-Filter, Fable ohne Text

- **Lean (Codex, PR #1021, von Justus gemergt):** `erkundung/steigung-150-31/lean/paket-558-115/` mit den Endsätzen `lower_bound_slope_558_115` (558m ≤ 115·R_K für CharP K 2) und `lower_bound_slope_1626_335` (1626m ≤ 335·R_K für 2 ≠ 0). Der Begleitchat hat geprüft: beide CI-Läufe grün, Axiome laut Log nur propext, Classical.choice und Quot.sound, Wortlaut wie beabsichtigt, Verträglichkeit mit allen bekannten Obergrenzen. Nicht nach Abschnitt 5 geprüft.
- **e = 4, ℓ = 27 (ChatGPT):** `erkundung/steigung-fuenf/pappus/chatgpt-gks27-hyperplane.md` mit zwei Zeugen. 500 Kandidaten, 376 bestehen GKS, alle mit x = 3. Neuer, geradenübergreifender Mechanismus über eine gemeinsame Gewichtslinie. Zwei Kerne und ihre minimalen Teilkerne hat der Begleitchat nachgerechnet. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §13.
- **Fable-Batch `claude:msgbatch_015eecJ4FpBrJEjzRoF9nrs1`:** endete mit max_tokens, nur Denken und kein Text (etwa 2,91 US-$). Fortsetzung mit `continue_from` nur nach Freigabe durch Justus.
- Verbrauch: keine Subagenten; keine neue Bridge-Anfrage (der Fable-Batch ist in Teil vierhundertachtunddreißig gezählt).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierzigster Teil: OpenAI-Paper „Arithmetic tensor geometry“

- Abgelegt: `erkundung/literatur/chatgpt-arithmetic-tensor-geometry-n2m.md` (ChatGPT liest das Paper vom 9.12.2026 mit Blick auf n2m; das Paper selbst ist urheberrechtlich geschützt und nicht abgelegt).
- Befund, deckungsgleich mit Dot und dem Begleitchat: Die direkte Anwendung gibt für ⟨3,2,m⟩ nur das Flattening 3m, auch in einer Variante mit sechs Faktoren. Das Paper ist keine Konkurrenz zu unseren Ergebnissen. Die Anhänge A (Konnektivität von Codes) und B (gewichtete Matroidbasen) sind methodisch verwandt mit Gewichtscodes und Schnittbudgets. ChatGPT räumt selbst ein, dass Anhang A aus derselben Rangfunktion keine neue Information gewinnt.
- Einschätzung des Begleitchats: Den geradenübergreifenden Defekt aus Teil vierhundertneununddreißig erfasst schon die komprimierte Inzidenzmatrix in `chatgpt-gks27-hyperplane.md` §4.1. Ein Auftrag zu Anhang A hat deshalb keinen Vorrang.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; ChatGPT in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundvierzigster Teil: Fable zu ℓ ≥ 14

- Abgelegt: `erkundung/steigung-fuenf/pappus/claude/fable-schranke-14.md` (Fortsetzung `claude:msgbatch_015HLg1sb6QhtXVZ7ezjtAcq`, von Justus freigegeben, etwa 1,11 US-$) und der neue Prüfer `begleitchat-pruefung-abstand.py`.
- Fable: Satz K (Gewichtscode jedes Blocks in 𝔐 hat Minimalabstand ≥ 8) und Satz L (bei e = 2 in 𝔐 kein Block mit ℓ ≤ 13), beide von Hand, nicht gegengelesen. Satz K hat der Begleitchat an acht Kernen geprüft; alle Daten passen. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §14.
- Verbrauch: keine Subagenten; eine Bridge-Anfrage (Fable-Fortsetzung, Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundvierzigster Teil: Gegenlesung der Sätze K und L, Lean für ⟨3,2,13⟩

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-satz-k-l.md`. Das ist die Gegenlesung von Fables Satz K und Satz L durch ChatGPT, auf Commit 7259813.
- Urteil von ChatGPT: beide tragen mit lokalen Reparaturen. Bei Satz K war die pauschale Unabhängigkeit der Verlustformen falsch. Bei Satz L fehlte im letzten Fall bei ℓ = 13 ein Zweig. Der Begleitchat hat drei neue Argumente von Hand nachvollzogen, die Budgets im letzten Fall nicht. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §15.
- Gemergt wurde PR #1023 (Codex, Zweig `pappus-klein`). Er bringt `rank13_of_third`, also tensorRank K 3 2 13 = 64 für jeden Körper mit einem Element außer 0 und 1. Außerdem bringt er `upper_bound_floor13`, also tensorRank K 3 2 m ≤ 5m − ⌊m/13⌋ für m ≥ 3. Der Begleitchat hat vor dem Merge geprüft: CI grün, nur Standardaxiome, kein `sorryAx`, kein `native_decide`. Eine Prüfung nach Abschnitt 5 steht aus.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundvierzigster Teil: T13 und T15, Fable-Auftrag zu e = 4

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-t13-aufzaehlung.md` mit Programmen und Rohdaten unter `chatgpt-t13-aufzaehlung/`. Das ist die vollständige koordinatenfreie Profilaufzählung bei e = 2 durch ChatGPT, auf Commit 7259813.
- Ergebnis: Für ℓ = 9 bis 13 besteht kein Profil (bedingt auf Satz K). Bei ℓ = 14 bestehen 41 Profile, der 64er ist eines davon. Der Begleitchat hat alle Zähler reproduziert, ebenso den Budget-Nachlauf und das Profil des 64er aus der JSON-Datei. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §16.
- Neu: Fable-Auftrag `erkundung/steigung-fuenf/pappus/claude/auftrag-fable-e4.md` (e = 4, ℓ ≤ 27). Ein Batch geht erst nach Freigabe durch Justus raus.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundvierzigster Teil: T14 bei vier Gewichten

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-t14-e4-27.md` mit den Ausschlusszeugen `chatgpt-t14-mutations-ausschluss.json` und `chatgpt-t14-crossnet-ausschluss.json`. 62 000 Ziehungen bei e = 4, ℓ = 27 mit J = 0 ergaben keinen Überlebenden; die neue Hürde ist das Mehrfachtripelbudget. Die feste Unterraumanordnung des alten gekoppelten 27ers ist laut Bericht vollständig ausgeschlossen. Daraus folgt kein Ausschluss von (4, 27).
- Nachgerechnet mit eigenen Prüfern: Zeuge A hat x = 1, mit einem Schnitt wie im Bericht. Zeuge C hat x = 3, und der Scan findet 16 Rang-3-Schnitte mit x = 1, alle durch die Achse e₄. ChatGPT meldet dort nur einen GKS-Verstoß. Möglicherweise gibt es also auch bei J = 0 einen geradenübergreifenden Defekt (Vermutung). Neues Prüfskript `begleitchat-pruefung-schnitt-scan.py`. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §17.
- Fable-Batch `claude:msgbatch_0144neT3KcxEH1D93MqTsCiR` (Auftrag `auftrag-fable-e4.md`) endete ohne Text, weil das Denken die Ausgabegrenze erreichte. Die Fortsetzung wartet auf die Freigabe.
- Verbrauch: keine Subagenten, keine neue Bridge-Anfrage (Abholung kostenlos). ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundvierzigster Teil: Fable zu vier Gewichten, Kandidat F27

- Abgelegt: `erkundung/steigung-fuenf/pappus/claude/fable-e4.md`, erst nach der Fortsetzung `claude:msgbatch_01GAvSZm73DtjzwxAtnvjkRv`. Fable baut einen expliziten Kern F27 mit e = 4 und ℓ = 27 und leitet dazu die Sätze R, J, N und 7e her. Alles ist ungegengelesen.
- Nachgerechnet mit eigenem Code: F27 hat über GF(11) x = 0 (dim U = 75), mit Koordinaten- und mit Zufallsbasen. Dazu gelten B1 an allen zwölf Punkten, D = 33 und σ_f = 0; der Abstand und der Schnittscan sind unauffällig, und der Stabilisator ist eindimensional. Nach dem Bilanzrahmen ergäbe das ⟨3,2,25⟩ mit 123 Produkten über GF(11) und die Steigung 123/25 < 64/13. Bisher ist das nur ein Kern, ein Zertifikat fehlt. Neue Dateien: `begleitchat-f27-bau.py`, `begleitchat-pruefung-b1.py`, `begleitchat-f27-kern-gf11.json`, `begleitchat-f27-kern-gf11-zufall.json`. Lesenotiz §18.
- Neu: Auftrag `auftrag-chatgpt-f27-zertifikat.md` (explizites Verfahren und Brent-Identitäten über GF(11)).
- Verbrauch: keine Subagenten, eine Bridge-Anfrage (Fortsetzung des Fable-Batches, freigegeben von Justus).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundvierzigster Teil: Zertifikat aus F27, Lean-Auftrag

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-f27-zertifikat.md` und `3x2x25-r123-gf11-f27.json`. Aus Fables Kern F27 baut ChatGPT ein explizites Verfahren für ⟨3,2,25⟩ mit 123 Produkten über GF(11). Mit eigenem Prüfer nachgerechnet: 300 Einheitenpaare, 0 Fehler, Δ_A = Δ_B = 0, Mutationstest greift. Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R_K(⟨3,2,25⟩) ≤ 123 in Charakteristik 11 und eine Steigung von höchstens 123/25 dort. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §19.
- Neu: Lean-Auftrag `erkundung/steigung-150-31/auftrag-lean-pappus-f27.md` (Codex).
- Nicht für die Einreichung am 13.12. vorgesehen.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundvierzigster Teil: binäres Verfahren bei achtzehn Spalten

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-b89-universelle-schranke.md` und `3x2x18-r89-gf2.json`. ChatGPT baut ⟨3,2,18⟩ mit 89 Produkten über F₂ aus einer asymmetrischen Fano-Kopplung (Keime aus neun und zehn Termen).
- Mit eigenem Prüfer nachgerechnet: 216 Einheitenpaare, 0 Fehler, Δ_A = Δ_B = 0, Mutationstest greift. Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ für jeden Körper und jedes m ≥ 3 ohne Ausnahme; per Programm für m bis 400 gegengerechnet. Die Steigung bleibt unverändert. Lesenotiz: `begleitchat-lesenotiz-pappus-koerper.md` §14.
- Codex arbeitet am Lean-Auftrag `auftrag-lean-pappus-f27.md`.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundvierzigster Teil: binäre Suchen ohne Treffer

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-moonshot-b74.md` und `chatgpt-moonshot-b69.md`. Beide Suchen über F₂ blieben ohne Treffer. Mit eigenem Code nachgerechnet habe ich keine davon.
  - B74 (Restriktion und Flips am binären 79er): Die beste Länge bei m = 15 ist 75, also keine Ersparnis gegenüber 5m. Der Bericht nennt zwei verschiedene 75er-Zertifikate; sie liegen nur im ZIP und sind nicht abgelegt.
  - B69 (zwei Streichungen aus dem binären F1-Kern, dazu beliebige zweidimensionale rechte Quotienten): Laut Bericht ist diese feste Familie vollständig ausgeschlossen, mit dem kleinsten Q-Defekt eins. Die Zeugen A bis E zeigen zwei Defekttypen: identische Rahmen und eine echte Q-Abhängigkeit bei vollem Rang. Ein allgemeiner Ausschluss von 69 über F₂ folgt nicht.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundvierzigster Teil: binäre Rangoptimierung, Fable-Auftrag zu Umleitungsblöcken

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-moonshot-b64.md`. Bei der direkten binären Rangoptimierung für ⟨3,2,13⟩ war 65 das Beste, ein 64er fand sich nicht. Neu ist eine rangmetrische Barriere: An mehreren 65ern sind die Paarränge additiv, und deshalb senkt keine gemeinsame Matrixänderung beliebigen Rangs die Rangsumme. Das gilt nur lokal und ergibt keine Untergrenze. Nicht nachgerechnet; die Zeugen liegen nur im ZIP.
- Neu: Fable-Auftrag `erkundung/steigung-fuenf/pappus/claude/auftrag-fable-umleitung.md` (Theorie der Umleitungsblöcke, Konstruktion oder Grenze für ℓ/e unter 27/4). Der Batch geht erst nach Freigabe durch Justus raus.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfzigster Teil: Fable-Lauf zu Umleitungsblöcken, Lean-Abgleich, nächster Lean-Auftrag

- Fable-Batch `claude:msgbatch_013krYeWAYQwmMt2P6eGzqab` abgeschickt, nach Freigabe durch Justus. Auftrag `erkundung/steigung-fuenf/pappus/claude/auftrag-fable-umleitung.md`, Stand main 3c85855, acht Begleitdateien, Denkstufe high, Ausgabegrenze 128 000 Tokens.
- PR #1028 (Codex, Lean für ⟨3,2,25⟩ in Charakteristik 11) habe ich durchgesehen, ohne Prüfung nach Abschnitt 5. Die Satzköpfe `rank25_upper_char11` und `rank25_bounds_char11` stimmen wörtlich mit dem Auftrag überein. Beide Actions-Läufe sind grün, `#print axioms` zeigt nur `propext`, `Classical.choice` und `Quot.sound`, es gibt kein `sorry` und kein `native_decide`. Geändert sind nur die Modulliste und neue Dateien. Die Lean-Daten habe ich mit eigenem Code zurückkodiert: alle 123 Terme sind in gleicher Reihenfolge identisch mit `3x2x25-r123-gf11-f27.json`.
- Neu: Lean-Auftrag `erkundung/steigung-150-31/auftrag-lean-pappus-b89.md` (Codex: binärer 89er, `rank18_upper` und `upper_bound_floor16`).
- Verbrauch: keine Subagenten, eine Bridge-Anfrage (der Fable-Batch).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundfünfzigster Teil: F27 über weiteren Körpern, Test und Gegenlesung von Satz R

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-f27-q.md`, `chatgpt-f27-char2.md`, `chatgpt-satz-r-test.md` und `chatgpt-gegenlesung-fable-e4.md`, dazu die Zertifikate `3x2x25-r123-q-f27.json`, `3x2x25-r123-gf4-f27.json` und `3x2x25-r123-f2t-f27.json`.
- Mit eigenen Prüfern nachgerechnet (neu: `begleitchat-pruefung-q-gf4.py`): Alle drei Zertifikate haben 0 Fehler, ℚ mit Nennern, die 6 teilen, F₂(t) mit Nenner t²(t+1)². Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R ≤ 123 bei m = 25 über jedem Körper außer in Charakteristik 3 und über F₂.
- Satz R stimmt an vier Kernen numerisch. Die Gegenlesung ergibt: R trägt, J, N und 7e tragen mit Reparatur, die Verlustregel bleibt offen. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §20.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundfünfzigster Teil: Charakteristik drei, Literatur zu den neuen Werten

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-f27-char3.md` mit den Zertifikaten über GF(3), GF(9) und F₃(t), dazu `chatgpt-literatur-123-89.md` (nach Angabe eine Rekonstruktion).
- Mit eigenen Prüfern nachgerechnet: Die Zertifikate über GF(3) und GF(9) sind fehlerfrei, der Mutationstest greift. Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R ≤ 123 bei m = 25 über jedem Körper ≠ F₂. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §21.
- Die Literatur nennt keinen Treffer für 123 bzw. 89. Drei formatnahe Quellen von 2026 sind noch nicht abgeglichen.
- Fable-Batch `claude:msgbatch_013krYeWAYQwmMt2P6eGzqab` endete ohne Text.
- Verbrauch: keine Subagenten, keine neue Bridge-Anfrage (Abholung kostenlos). ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.
- Nachtrag: Die Fable-Fortsetzung `claude:msgbatch_013jPXZ4KHWSqKBvXDUbu8Ee` ging nach Freigabe durch Justus raus (eine Bridge-Anfrage). PR #1031 (Codex, `rank18_upper` und `upper_bound_floor16`) habe ich durchgesehen, ohne Prüfung nach Abschnitt 5. Satzköpfe wie beauftragt, beide Actions-Läufe grün, nur die drei Standardaxiome. Geändert sind nur die Modulliste und neue Dateien. Die Lean-Daten habe ich mit eigenem Code zurückkodiert: alle 89 Terme sind in gleicher Reihenfolge identisch mit `3x2x18-r89-gf2.json`.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundfünfzigster Teil: Lean-Auftrag für den Kandidaten über allen Körpern außer F₂

- Neu: Lean-Auftrag `erkundung/steigung-150-31/auftrag-lean-pappus-f27-lift.md` (Codex). Ziel: `rank25_upper_of_third` und `rank25_bounds_of_third` aus den Zertifikaten über ℤ[1/6], F₂(t) und GF(3).
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundfünfzigster Teil: Fable zu Umleitungsblöcken, neue Kerne, Literaturabgleich

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `claude/fable-umleitung.md` (Fortsetzung `claude:msgbatch_013jPXZ4KHWSqKBvXDUbu8Ee`, freigegeben von Justus), dazu `chatgpt-familienschranke-25.md` und `chatgpt-abgleich-formatnahe-quellen.md`.
- Mit eigenem Code nachgerechnet: Die Kerne F40 (e = 6, ℓ = 40) und F108 (e = 18, ℓ = 108) über GF(11) haben x = 0, σ_f = 0, B1 an allen Punkten und einen eindimensionalen Stabilisator. Nach dem Bilanzrahmen ergäbe das ⟨3,2,37⟩ mit 182 und ⟨3,2,99⟩ mit 486 Produkten, Steigung bis 54/11. Bisher sind das nur Kerne. Neue Dateien: `begleitchat-f40-f108-bau.py`, `begleitchat-f40-kern-gf11.json`, `begleitchat-f108-kern-gf11.json`. Korrigiert: `begleitchat-pruefung-b1.py` las fest vier Gewichtszeilen. Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §22.
- Literatur: Eriksson (AIRR, 10.12.2026) baut auf diesem Repo auf und zitiert es; seine Untergrenzen sind schwächer als 1626/335, eine Konstruktion unter 5m enthält er nicht.
- Verbrauch: keine Subagenten, eine Bridge-Anfrage (die Fable-Fortsetzung). ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundfünfzigster Teil: Zertifikate aus den neuen Kernen, Gegenlesung der Atomtheorie

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-f40-zertifikat.md`, `chatgpt-f108-zertifikat.md`, `chatgpt-gegenlesung-fable-umleitung.md`, `chatgpt-t3-e4-26.md` und die Zertifikate `3x2x37-r182-gf11-f40.json` und `3x2x99-r486-gf11-f108.json`.
- Mit eigenem Prüfer nachgerechnet: Beide Zertifikate haben 0 Fehler, der Mutationstest greift. Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, in Charakteristik 11 R ≤ 182 bei m = 37 und R ≤ 486 bei m = 99, Steigung dort höchstens 54/11.
- Gegenlesung: Die Grenze ℓ ≥ 6e im einfachen Koordinatenmodell trägt mit Reparatur, die Spannregel in ganz 𝔐 trägt nicht. T-3 findet im Modell kein (4, 26). Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §23.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundfünfzigster Teil: Durchsicht des Lean-Lifts, nächste Aufträge

- PR #1034 (Codex, `rank25_upper_of_third` und `rank25_bounds_of_third`) habe ich durchgesehen, ohne Prüfung nach Abschnitt 5. Satzköpfe wie beauftragt, beide Actions-Läufe grün, nur die drei Standardaxiome. Geändert sind nur die Modulliste und neue Dateien. Die GF(3)-Daten habe ich mit eigenem Code zurückkodiert: alle 123 Terme sind identisch mit `3x2x25-r123-gf3-f27.json`. Für die ℚ- und F₂(t)-Daten gilt der Rückrechnungsabgleich aus dem Codex-Bericht, nicht selbst nachgerechnet.
- Neu: Lean-Auftrag `erkundung/steigung-150-31/auftrag-lean-pappus-familie25-asymptotik.md` (Codex) und Fable-Auftrag `erkundung/steigung-fuenf/pappus/claude/auftrag-fable-jenseits-k.md`. Der Fable-Batch geht erst nach Freigabe durch Justus raus.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundfünfzigster Teil: F108 in Charakteristik 2, Fable-Batch jenseits des Modells

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-f108-char2.md` mit den Zertifikaten `3x2x99-r486-gf4-f108.json` und `3x2x99-r486-f2t-f108.json`. Die SHA-256-Werte stimmen mit dem Bericht überein.
- Mit eigenem Prüfer nachgerechnet: über GF(4) und über F₂(t) je 1188 Paare und 352836 Brent-Gleichungen, 0 Fehler. Der gemeinsame Nenner über F₂(t) ist t³(t+1)³. Der Mutationstest über GF(4) greift. Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R ≤ 486 bei m = 99 für jeden Körper der Charakteristik 2 außer F₂.
- Fable-Batch `claude:msgbatch_01Cd3NVNaszuRD7Wr2NYuPLR` zum Auftrag `claude/auftrag-fable-jenseits-k.md`, freigegeben von Justus, Stand nach dem Merge von #1036.
- Verbrauch: keine Subagenten, eine Bridge-Anfrage (der Fable-Batch). ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 12.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundfünfzigster Teil: F108 über ℚ und in Charakteristik 3

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-f108-q-char3.md` mit den Zertifikaten `3x2x99-r486-q-f108.json`, `3x2x99-r486-gf9-f108.json` und `3x2x99-r486-f3t-f108.json`. Die SHA-256-Werte stimmen mit dem Bericht überein.
- Mit eigenem Prüfer nachgerechnet: über ℚ (exakt mit Brüchen), über GF(9) und über F₃(t) je 1188 Paare und 352836 Brent-Gleichungen, 0 Fehler. Für F₃(t) gibt es den neuen Prüfer `begleitchat-pruefung-fpt.py` (F_p(t) für beliebiges p, exakte Polynomidentitäten nach Multiplikation mit dem kgV der Nenner). Er liefert den Nenner t²(t−1)(t+1)² wie im Bericht. Kontrollen: Die F₂(t)-Datei aus Teil 457 besteht auch hier mit Nenner t³(t+1)³, die F27-Datei `3x2x25-r123-f3t-f27.json` besteht mit Nenner t(t−1)(t+1), eine verfälschte F₃(t)-Datei fällt durch.
- Daraus folgt, vorbehaltlich einer Prüfung nach Abschnitt 5, R ≤ 486 bei m = 99 über jedem Körper außer F₂ und GF(3); obere Steigung dort 54/11.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundfünfzigster Teil: Einordnung in Nachbargebiete

- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `gemini-deep-research-querbezuege.pdf` (Gemini Deep Research, von Justus gestartet). Lesenotiz: `begleitchat-lesenotiz-fable-dichte-bloecke.md` §24, dort auch der Stand zu F108 nach den Teilen 457 und 458.
- Eigene Rechnung: Im GF(4)-Netz der F108-Zertifikate sind alle drei Farbklassen kollinear; die Behauptung des Berichts, man brauche freie Netze ab GF(7) bzw. GF(16), trägt damit nicht.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechzigster Teil: Asymptotik in Lean, Kandidat für die Untergrenze in Charakteristik 2

- PR #1037 (Codex, `PappusAsymptotic.lean`) habe ich durchgesehen, ohne Prüfung nach Abschnitt 5. Satzköpfe von `upper_bound_floor25`, `lower_bound_slope_558_115_all`, `rank_subadditive`, `tendsto_rankSlope`, `rankSlope_lower` und `rankSlope_bounds` wie beauftragt, kein `sorry`, beide Actions-Läufe grün, nur neue Dateien und die Modulliste geändert.
- Abgelegt: `erkundung/steigung-150-31/chatgpt-qy-rueckkehr-rand.md`. ChatGPT leitet in Prosa 129·R ≥ 626·m in Charakteristik 2 her. Nachgerechnet habe ich nur die Arithmetik: die Kombination 3·(11′) + 2·(7) + (13′), die Umformung mit (12) und den Schluss auf 626/129 (Abstand zu 558/115 genau 8/14835). Die beiden neuen Stellen (19)/(20) und (26)/(10′) sind nicht gegengelesen. Die Kontrollen im Bericht haben W = 0 und testen die neuen Stellen daher nicht.
- Neu: Lean-Auftrag `erkundung/steigung-150-31/auftrag-lean-626-129.md` (Codex).
- Verbrauch: keine Subagenten, eine Bridge-Anfrage (die Fable-Fortsetzung `claude:msgbatch_01SUCYH5rYY2Yz3XTLcZKbfj`, freigegeben von Justus). ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundsechzigster Teil: Fable jenseits des Koordinatenmodells

- Abgelegt: `erkundung/steigung-fuenf/pappus/claude/fable-jenseits-k.md` (Fortsetzung `claude:msgbatch_01SUCYH5rYY2Yz3XTLcZKbfj`, freigegeben von Justus). Fable leitet von Hand Satz W her: Sind alle Geradenräume in einer gemeinsamen Basis Koordinatenräume, gilt ℓ ≥ 6e in jeder Geometrie. Die einzige Minimalform ist das Dreieck mit drei Transversalen. Für ganz 𝔐 bleibt die Frage offen. Das abstrakte System Q11 (5,5e) zeigt, dass Rang, Stützung und lokale Erzeugung allein 6e nicht erzwingen; als Block scheitert es an den Farben.
- Eigene Rechnung: Die Inzidenzen der zehn Orte und sieben Geraden von Q11 über GF(11) stimmen mit Fables Tabelle überein. Satz W und die Farbaussage sind nicht gegengelesen.
- Verbrauch: keine Subagenten, keine weitere Bridge-Anfrage (die Fortsetzung steht in Teil 460).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundsechzigster Teil: Untergrenze in Lean, Gegenlesung von Satz W, Übergabe

- PR #1042 (Codex, `paket-626-129`) habe ich durchgesehen, ohne Prüfung nach Abschnitt 5. Satzköpfe `lower_bound_slope_626_129` (Charakteristik 2) und `lower_bound_slope_626_129_all` (jeder Körper): 626·m ≤ 129·R. Beide Actions-Läufe grün, laut Log nur propext, Classical.choice und Quot.sound, kein `sorry`, nur neue Dateien und die Modulliste geändert.
- Abgelegt unter `erkundung/steigung-fuenf/pappus/`: `chatgpt-gegenlesung-fable-satz-w.md` (Satz W trägt mit einer Reparatur beim Vierfachpunkt; Farbaussagen nicht allgemein; Rechnungen an F27, F40, F108) und `chatgpt-schraege-geradenraeume.md` (Q11 mit x = 2 bestätigt; bei e = 4 schräge Geradenräume mit Σw = 25, 26, aber keine passende Färbung gefunden; Suche unvollständig). Nicht selbst nachgerechnet.
- Neu: Lean-Auftrag `erkundung/steigung-150-31/auftrag-lean-pappus-asymptotik-oben.md`. Übergabe `erkundung/begleitchat-uebergabe.md` auf den Stand von heute früh gebracht.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief in der App von Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundsechzigster Teil: Palomar-Formalien, binäre Schranke, Fernpunkte, Eriksson

- Neu: `erkundung/palomar-formalien.md`. Die Anforderungen von Palomar habe ich nach den Seiten `how-to-submit` und `PalomarTemplate` zusammengestellt (zwischengespeicherte Fassungen vom 12.12.2026), dazu die Folgen für den Pappus-Eintrag. Alle 305 `.lean`-Dateien auf `main` haben den `module`-Kopf und höchstens 10.000 Zeilen.
- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-f2-schranke.md` (ChatGPT, unverändert, SHA-256 `a08c3e4a…173c`). Die Skripte der Anhänge A und B habe ich ausgeführt, sie reproduzieren die Ausgaben. Die Argumente sind nicht gegengelesen.
- PR #1045 (Codex, F40 und F108 über GF(3)): Beide Zertifikate habe ich mit dem eigenen Prüfer bei p = 3 nachgerechnet, ohne Fehler. Lesenotiz §25 enthält auch eine Korrektur meiner Aussage vom Morgen zu GF(3).
- Eriksson (ARR-2026-2RB6E9VZMG86RT9Z-v1) gelesen und mit unseren Untergrenzen verglichen. Das PDF liegt nicht im Repo.
- Den Konflikt in PR #1043 (Modulliste) habe ich durch einen Merge von `main` in den PR-Zweig gelöst, ohne Force-Push. Justus hat danach gemergt.
- Übergabe `erkundung/begleitchat-uebergabe.md` um den Stand von 8:30 Uhr ergänzt.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT und Codex liefen über Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.
- Nachtrag: Neu ist `erkundung/stufe16-protokollentwurf.md`, ein Entwurf für eine schlanke Stufe 16 ohne Orchestrator. Er gilt erst nach Freigabe durch Justus. `PROTOKOLL.md` und `CLAUDE.md` sind nicht geändert.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundsechzigster Teil: Stufe-16-Entwurf in zweiter Fassung, F₂-Ergebnisse, Radar

- `erkundung/stufe16-protokollentwurf.md` überarbeitet: Teil B ist nach Entscheidung von Justus Pflicht, ohne eigene Wegprüfung. 54/11 ist aufgenommen. Vor der Einreichung kommen Red-Team-Runden mit Neon, Fable und Astra. `PROTOKOLL.md` und `CLAUDE.md` sind nicht geändert.
- Abgelegt: `erkundung/chatgpt-palomar-pappus-v2.md` (ChatGPT, unverändert, SHA-256 beginnt mit `467803f0ab3b13b7`). Korrekturbedarf steht in der Lesenotiz §26.
- Die Zertifikate aus PR #1049 (zweiter binärer 79er) habe ich mit dem eigenen Prüfer nachgerechnet, ohne Fehler. Die Flip-Graph-Suche aus PR #1051 fand nichts.
- Zwei Arbeiten aus dem Radar gelesen (arXiv:2612.14593, 2612.09548). Beide berühren die Neuheitsaussage nicht.
- Verbrauch: eine Bridge-Anfrage, Claude Fable als Batch (Konstruktionssatz), von Justus freigegeben. Keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundsechzigster Teil: Fables Kernsatz

- Fables Bericht zum Konstruktionssatz abgeholt und als `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` abgelegt (über die Bridge direkt auf diesen Zweig).
- Die treue Realisierung in §5.3 habe ich mit `begleitchat-pruefung-fable-realisierung.py` nachgerechnet, ohne Abweichung. Die Sätze A bis C sind nicht gegengelesen. Lesenotiz §27.
- PR #1046 auf den Stand von `main` gebracht (Merge ohne Konflikt, kein Force-Push). Er enthält jetzt nur noch die überarbeitete Fassung von `bericht-pappus-f108.md`.
- Verbrauch: eine Bridge-Anfrage, Claude Fable als Batch, rund 2,34 US-$. Freigegeben von Justus. Keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundsechzigster Teil: Gegenlesung und Gegenprobe zum Kernsatz

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-kernsatz.md` (ChatGPT, unverändert; Urteil „trägt“ mit drei Präzisierungen).
- Neu: `begleitchat-kernsatz-gegenprobe.py`. Es baut die Netzkerne S + S, F27, F40 und F108 nach Fables Satz F, rechnet die Kenngrößen und erzeugt die Verfahren nach Satz A über GF(3), GF(4), GF(5) und GF(7). Alle stimmen, kein Fehler auf den Einheitspaaren. Lesenotiz §28.
- PR #1054 (Antigravity, Vorprüfung der Aussagen) gelesen: alle sieben Punkte „passt“, vier offene Fragen, darunter die fehlende ∃-L-Fassung für 54/11.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT und Antigravity liefen über Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundsechzigster Teil: A₉ Nr. 31 ohne Bézout, Übergabe zu ⟨4,2,5⟩

- Abgelegt: `erkundung/char2-allgemein/claude/chatgpt-a9-nr31-ohne-bezout.md` (ChatGPT, unverändert). Nr. 31 läuft über eine univariate Elimination statt über projektives Bézout. Die algebraischen Identitäten habe ich mit `begleitchat-pruefung-a9-nr31.py` modulo 2 nachgerechnet, ohne Abweichung. Lesenotiz `pruefung-chatgpt-a9-nr31-ohne-bezout.md`.
- Abgelegt: `erkundung/chatgpt-425-uebergabe.md` (ChatGPT mit DOT, unverändert). Übergabe der Erkundung zu ⟨4,2,5⟩, Fall 5-6 und 5-7, für einen späteren Angriff. Nicht gegengelesen, nicht nachgerechnet.
- PR #1056 (Protokoll 0.18, Claude Code) gelesen. Die offenen Punkte daraus stehen in der Antwort an Justus.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundsechzigster Teil: Sammlung vom Mittag

- Abgelegt:
  - `erkundung/literatur/gemini-deep-research-3-2-m-2026-12-13.pdf` (Gemini Deep Research, Literaturlage, unverändert);
  - `erkundung/steigung-fuenf/pappus/chatgpt-pappus-gf3-m15-sternrelationen.md` (ChatGPT; Skripte ausgeführt, Angaben reproduziert).
- Astras Durchsicht (PR #1059): Die Linearkombination für 165/34 habe ich symbolisch nachgerechnet. Lesenotiz §29.
- Paket M der A₉-Kette (PR #1060, Claude Code): Nr. 29 und Nr. 30 in Lean ohne `sorry`, nur lokal gebaut. Den Konflikt in der Modulliste habe ich durch einen Merge von `main` gelöst, ohne Force-Push.
- Lean-Kernsatz (PRs #1057, #1061, #1063, Claude Code): Etappen 1 bis 3 mit den Endpunkten 123, 182, 486 unter ∃ a ∉ {0, 1}.
- Protokoll 0.18 bis 0.20 (PRs #1056, #1062, #1064, Claude Code, von Justus beauftragt). Für Stufe 16 gilt: Den Schritt der Stufe nenne ich im LOG statt einer Rundennummer, weil Stufe 16 keine Runden im Sinn von Abschnitt 6 hat. Die Anfragen an Fremdmodelle für die Red-Team-Runden stehen im Budget der Stufe; die Freigabe je Anfrage durch Justus bleibt.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT, Gemini und Codex liefen über Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundsechzigster Teil: Sternquotient

- Abgelegt: `erkundung/steigung-fuenf/pappus/chatgpt-kernsatz-sternquotient.md` (ChatGPT, unverändert). Satz SQ erweitert Satz B um sternweise vorgegebene Zusatzrelationen und ist hinreichend für Verfahren mit 6m − ℓ Produkten.
- Das Skript aus Anhang A habe ich ausgeführt, einschließlich des optionalen Abgleichs mit den drei Zertifikaten: Rangbilanz 51 = 51 (GF(3), m = 15), 54 = 54 (GF(3), m = 16), 54 = 54 (GF(2), m = 16). Die Kerneingaben stimmen mit allen 576, 646 und 646 Einträgen überein. Der Beweis von SQ ist nicht gegengelesen (Auftrag an Neon).
- Eriksson: Die Fundstelle https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/ ist erreichbar, mit ARK ark:/77985/a1arr20262rb6e9vzmg86rt9z.v1. Laut Seite ein Arbeitspapier ohne Peer Review.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebzigster Teil: Paket M, Kernsatz auf main, Gegenlesung zum Sternquotienten, Palomar-Entwurf

- Gelesen: PRs #1060 (Paket M), #1063 (Kernsatz, Etappe 3) und #1068 (Antigravity, Gegenlesung zu Satz SQ). Alle drei sind gemergt, die Lean-Läufe grün. Lesenotiz §30.
- Abgelegt: `erkundung/chatgpt-palomar-pappus-v3.md` (ChatGPT, unverändert). Korrekturen für die Endfassung in Lesenotiz §30.
- Abgelegt: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-n.md` (Auftrag für Paket N, Weg ohne Bézout).
- PR #1066: Den Konflikt in der Modulliste habe ich durch einen Merge von `main` gelöst, ohne Force-Push.
- Übergabe aktualisiert, für einen neuen Chatverlauf des Begleitchats.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT und Antigravity liefen über Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Start der Stufe 16: Startnachricht, Sammelzweig, Auftrag zur Portierung (Begleitchat als Koordination und Schreibhand, in Git und Actions nachgesehen)

- **Startnachricht von Justus** am 13.12.2026 um 13:10 MEZ (12:10 UTC), im Wortlaut: „Start Stufe 16 (Protokoll 0.20). Variante der universellen Untergrenze: 165/34 (paket-165-34 grün auf main). Beweisweg für 486: Konstruktionssatz (paket-kernsatz grün auf main).“ Kopfzeile von `PROTOKOLL.md` auf `main`: „Version 0.20“.
- **Stand von `main`:** `9375494`, Merge von Pull Request 1066 (12:10:00 UTC). Die Läufe auf dem Kopf `055bf4d` des Pull Requests: 49104895512 („Lean build (own project lean/)“) success, 49104895522 („Lean build (erkundung packages paket-a9)“, mit `paket-kernsatz` und `paket-165-34`) success. Auf `9375494` selbst liefen bei diesem Eintrag noch 49107792522 und 49107792671 (push). Ihr Ergebnis trage ich nach. Ist einer davon nicht grün, melde ich das Justus wegen der Variante nach Abschnitt 3.
- **Sammelzweig `stufe16`** aus `main` bei `9375494` angelegt (12:12 UTC), ohne weitere Änderung. Die Aufnahme in die Workflows ist Schritt 1 des Auftrags S16-01.
- **Auftrag S16-01** (Portierung, Aussagen-Datei, Lösungsdatei, Comparator- und Palomar-Konfiguration) an eine frische Claude-Code-Sitzung: `erkundung/stufe16/s16-01-auftrag-portierung.md`. Die SHA-256-Tabelle des Importabschlusses kommt aus dem Bericht dieses Auftrags. Ich trage sie als Nachtrag zu diesem Eintrag ein.
- Mein eigener Lauf über die Importe, als Hinweis im Auftrag und ohne Status: Mit den Wurzeln `KernsatzEnd`, `Slope165`, `PappusHeadline`, `PappusAsymptotic`, `PappusRank13`, `PappusRank14`, `PappusFloor16` und `PappusFloor` kommen 44 Dateien aus `erkundung/` in den Abschluss, keine F108-Datei darunter. Jede `.lean`-Datei im Repo hat einen `module`-Kopf. Die längste hat 3764 Zeilen.
- Offen neben der Stufe: Pull Request 1070 (A₉ Paket N, an `main`, nur `erkundung/`) wartet auf den Merge durch Justus, per Squash.
- Verbrauch: 0 Claude-Code-Sitzungen von 10, 0 Fremdmodell-Anfragen, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Schritt der Prüfprogramme: Auftrag für das zweite Prüfprogramm, Nachtrag zum Start (Begleitchat)

- Nachtrag zum Start-Eintrag: Die Push-Läufe auf `main` bei `9375494` sind abgeschlossen, 49107792522 („Lean build (own project lean/)“) success, 49107792671 („Lean build (erkundung packages paket-a9)“) success. Die Variante 165/34 und der Weg über den Konstruktionssatz bleiben.
- S16-01 läuft als Pull Request 1072 an `stufe16`.
- Auftrag S16-02 (zweites Prüfprogramm nach 5.2, parallel zu S16-01): `erkundung/stufe16/s16-02-auftrag-zweitpruefer.md`. Er umfasst die achtzehn JSON-Dateien unter `erkundung/steigung-fuenf/pappus/`, die in den Dateien des Importabschlusses genannt sind, mit SHA-256 bei `9375494`. Die beiden HK71-Verfahren unter `verfahren/` sind nicht dabei, sie haben eigene Behauptungen. Positivliste ohne `pruefer/`, Generatoren und Lean-Dateien.
- Verbrauch: 2 Claude-Code-Sitzungen von 10 vergeben (S16-01, S16-02), 0 Fremdmodell-Anfragen, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Vorbereitung des Endtexts: Herkunftstabelle (Begleitchat)

- Abgelegt: `erkundung/stufe16/herkunftstabelle-pappus.md`. Sie ordnet jeder der 44 Lean-Dateien des Importabschlusses und den 18 JSON-Zertifikaten den ersten Pull Request auf `main` und das ausführende Modell zu. Grundlage sind GitHub-API, LOG, Zweignamen und das Feld `origin`. Offen sind die Modellangabe bei #1007 und die Herkunft der Prosa-Vorlagen, die ich für den Endtext nachziehe.
- Literaturwache: Justus verweist auf die Gemini-Deep-Research von heute (LOG-Teil vierhundertachtundsechzig). Für die Zusatzfrage nach Abschnitt 3 ist sie eine Grundlage. Die Punkte aus Abschnitt 7 und der Eintrag in `lit/WACHE.md` fehlen noch.
- Verbrauch: unverändert 2 Claude-Code-Sitzungen von 10, 0 Fremdmodell-Anfragen, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Schritt Aussagen-Abgleich und Prüfprogramme: Durchsicht S16-02, Vorbereitung S16-03 und S16-04 (Begleitchat)

- **S16-02** (Pull Request 1075 an `main`, Claude Code): Ich habe `python3 -I pruefer/zweitpruefung-s16/pruefe.py --gegenprobe` auf dem PR-Kopf selbst ausgeführt.
  - Ergebnis: alle 18 Prüfsummen gleich; in allen Dateien alle Brent-Gleichungen erfüllt, bei m = 25 je 22 500; Gesamtzeit etwa 6 s.
  - Laut Bericht hat die Sitzung zu Beginn Dateinamen und oberste Schlüssel weiterer JSON-Dateien gesehen. Inhalte von Prüfern, Generatoren oder Lean-Dateien hat sie nicht gesehen. Das ist im Bericht offengelegt.
  - Keine Prüfung nach Abschnitt 5, kein Status.
- **S16-01** (Pull Request 1072): Auf dem Kopf `be22c61` waren beim Eintrag „Lean build“ und „Second run B-016“ success, „Second run“ und „Comparator“ liefen noch. Portiert sind 42 Dateien, mein Hinweis nannte 44. Die Abweichung kläre ich mit dem Bericht und ziehe die Herkunftstabelle nach.
- **Vorbereitet für den Aussagen-Abgleich**, beide über `ChallengePappus.lean` bei `be22c61` (SHA-256 `d4e7ece3…51bd8`):
  - Prüferauftrag S16-03: `erkundung/stufe16/s16-03-auftrag-pruefer-aussagen.md`;
  - Anfrage S16-04 an GPT 6.2 Sol: `erkundung/stufe16/s16-04-anfrage-sol-aussagen.md`. Sie geht erst nach Justus' Freigabe raus.
- Verbrauch: 3 Claude-Code-Sitzungen von 10 vergeben (S16-01 bis S16-03), 0 Fremdmodell-Anfragen, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Schritt Aussagen-Abgleich: beide Leser liegen vor (Begleitchat)

- **S16-03, Prüfer** (Claude Code, Pull Request 1077 an `main`, `pruefvermerke/s16-aussagenabgleich-pruefer.md`): Der Prüfer hat alle neun Sätze einzeln bestätigt.
  - Seine Vorprüfungen: Die Prüfsumme der Datei stimmt. Der Definitionsblock ist byteweise gleich dem in `Definitions.lean`. Die einzige Instanz ist `[Field K]`.
  - Offengelegt: Er hat die Überschriften von `PROTOKOLL.md` gesehen, nicht den Text der übrigen Abschnitte. Der Kopfkommentar der Datei nennt einen Fall von `sInf ∅ = 0` nicht; das ist ohne Folge für die Sätze.
- **S16-04, GPT 6.2 Sol** (Batch `openrouter:batch-1797166901-3Yg3pkAaeW6EzQAJlfCd`, hohe Denkstufe, freigegeben von Justus um 14:01, Kosten 0,01 US-$, `pruefvermerke/openrouter/s16-aussagenabgleich-sol.md`): Sol hat alle neun Sätze einzeln bestätigt („CONFIRMED“). Gelesen hat Sol nur `ChallengePappus.lean` bei `be22c61` und `Definitions.lean`.
- Damit hat keiner der beiden Leser einen Satz nicht bestätigt, und es gibt keinen Anlass zum Anhalten nach Abschnitt 3. Ob Punkt 3 von 5.1 erfüllt ist, entscheidet Justus. Die übrigen Punkte von 5.1 hängen am Abschluss von S16-01 (Zweitlauf 49110483286 läuft noch) und am Schlusslauf.
- Herkunftstabelle nachgezogen: Nach dem Bericht zu S16-01 hat der Abschluss 42 Dateien. Die Lösungsdatei importiert `PappusHeadline` und `PappusAsymptoticUpper` nicht.
- Verbrauch: 3 Claude-Code-Sitzungen von 10, 1 Fremdmodell-Anfrage (Sol) von 3, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Vorbereitung der Red-Team-Runden: Eintragstext (Begleitchat)

- Abgelegt: `erkundung/stufe16/eintragstext-pappus.md`, ein englischer Eintragstext für Palomar. Grundlage sind ChatGPTs Entwurf v3, die Korrekturen aus Lesenotiz §30, die Herkunftstabelle und `ChallengePappus.lean` bei `be22c61`. Er hat nur noch Variante A und den Kernsatz-Weg. Die Folgerung ⌈54m/11⌉ + 1 ist gestrichen, weil sie kein Lean-Satz ist. Die Fundstelle des früheren Eintrags ist berichtigt, die Lean-Arbeit nach der Herkunftstabelle zugeordnet.
- Offene Platzhalter: Schlusslauf, Red-Team-Runden, Literaturwache. Die Übertragung in `lean/palomarPappus/formalization.yaml` macht eine Lean-Sitzung der Stufe.
- Autor ist ein Claude-Modell. Gegengelesen wird er in den Red-Team-Runden, darunter von zwei Modellen außerhalb von Anthropic (Neon, Astra).
- Verbrauch: unverändert 3 Claude-Code-Sitzungen von 10, 1 Fremdmodell-Anfrage von 3, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.
- Nachtrag im selben Schritt: Auftrag S16-05 (Eintragstext in die YAML, Abhängigkeitsliste, Schlusslauf) abgelegt als `erkundung/stufe16/s16-05-auftrag-schlusslauf.md`. Er startet nach dem Merge von Pull Request 1072.
- Nachtrag im selben Schritt, auf Wunsch von Justus: Die Hauptaussage steht jetzt am Anfang des Abstracts und in I.4: soweit bekannt, die ersten exakten bilinearen Verfahren für ⟨3,2,m⟩ mit weniger als 5m Produkten. Sie bleibt an die Literaturwache gebunden.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundsiebzigster Teil: Auftrag zur Folgerung 54/11

- Neuer Auftrag an Claude Code: `erkundung/steigung-150-31/auftrag-lean-paket-5411.md`. Gegenstand ist ein Lean-Paket für 11·R(m) ≤ 54m + 21 unter ∃ a ∉ {0, 1}, m ≥ 3. Die Folgerung stammt aus Astras Durchsicht. Sie ist nicht Teil der Einreichung in Stufe 16, und kein Budget der Stufe wird dafür verbraucht. Auf Wunsch von Justus.
- Die Restabschätzung s − 11⌊2s/25⌋ ≤ 21 habe ich mit einem Programm nachgerechnet, ebenso die Blockschranke für 3 ≤ m < 3000. Das Maximum 21 liegt bei s = 98.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Vorbereitung der Red-Team-Runden: Gegenlesung des Eintragstexts, Fassung 2 (Begleitchat)

- Abgelegt: `erkundung/stufe16/chatgpt-gegenlesung-eintragstext.md` (ChatGPT, unverändert, Auftrag vom Begleitchat). ChatGPT findet keine Abweichung zwischen den neun Lean-Aussagen und dem Text, verlangt aber Korrekturen in Abstract, Methoden, Literatur, Prüfung und Herkunft. Dazu kommt eine Prioritätssuche: Kataloge, Flip-Graph-Arbeiten, AlphaTensor, AlphaEvolve. Sie findet kein früheres exaktes bilineares Verfahren unter 5m für ⟨3,2,m⟩ oder eine Permutation. Laut ChatGPT ist die Suche nicht vollständig, die Restlücken sind in §2.3 aufgeführt.
- Nachgesehen in den Lean-Quellen:
  - M3: `F108` ist ein `PairedSystem 18 27` mit 108 Kerntermen, `exists_realization` gilt je Körper. Meine Angabe „108 Punkte“ war falsch.
  - M5: `hopcroft_kerr` gilt für alle m ≥ 3.
  - M6: `lower_bound_slope_165_34_all` unterscheidet Charakteristik 2 von Charakteristik ≠ 2, wo es über 1626/335 läuft.

  Alle drei Funde stimmen. Yangs Titel und Schranke habe ich auf arXiv nachgesehen.
- Eintragstext, Fassung 2: Alle Funde sind eingearbeitet. Der Prioritätssatz steht weiter im Abstract, als „We are not aware of …“, zusammen mit den Breiten, ab denen die Ersparnis gilt.
- Verbrauch: unverändert. ChatGPT lief über Justus.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Schritt Prüfprogramme: Durchsicht S16-01, Hopcroft–Kerr-Zertifikate nachgerechnet (Begleitchat)

- **S16-01** (Pull Request 1072, nach `stufe16` gemergt): Bericht `lean/prosa/s16_01_portierung.md` mit Zwischenstand von `37cfdc9` gelesen.
  - Auf `be22c61` grün: Bau 49110483288 (42 von 42 Dateien gleich ihren Quellen, kein `sorry`, nur Standardaxiome, Probe ohne Fehler), Comparator 49110483281 (alle neun Namen, Gegenprobe abgelehnt), „Second run B-016“ 49110483335.
  - Der Zweitlauf 49110483286 lief beim Merge noch; S16-05 übernimmt ihn.
  - Die vier Auslegungen aus Abschnitt 8 (Wurzeln, Ausnahmen der Import-Sperre, Instanz in der Probe, `maxHeartbeats` im Abhängigkeitsprogramm) trage ich mit. Keine davon berührt eine Aussage.
  - Die Probe nutzt `RatFunc (ZMod 2)` statt GF(4); der Eintragstext ist angepasst.
- **Lücke nach 5.2 geschlossen, ohne Status:** `PappusHopcroftKerr.hopcroft_kerr` stützt sich auf ganzzahlige Hopcroft–Kerr-Listen für die Breiten 3, 4 und 5. S16-02 hatte sie nicht im Umfang. Breite 4 lag als `four.json` nicht im Repo, Breite 3 nur als Einschränkung von `3x2x6-r30-hk71.json`. Neu unter `erkundung/stufe16/hk-zertifikate/`:
  - `four.json`, mit dem Rezept aus `bericht-pappus-summe.md` erzeugt; SHA-256 `b35d0551…5208`, gleich dem Sollwert dort und in S16-01;
  - `3x2x3-r15-hk71-s16.json`: die ersten 15 Produkte von `3x2x6-r30-hk71.json`, v und w auf die Spalten 0 bis 2 eingeschränkt;
  - der Lauf des unveränderten Prüfprogramms aus S16-02 über diese beiden Dateien und `verfahren/3x2x5-r25-hk71.json`, `verfahren/3x2x6-r30-hk71.json`, mit Gegenprobe (`begleitchat-lauf-hk.py`, Ausgabe `begleitchat-lauf-hk.txt`). Ergebnis: alle 324, 576, 900 und 1296 Brent-Gleichungen erfüllt, Gegenprobe greift.
  - Das Programm stammt aus einer unabhängigen Sitzung, gestartet habe ich es. Ob das für 5.2 genügt, entscheidet Justus.
  - Nicht abgeglichen ist, ob die Lean-Listen in `PappusHopcroftKerr.lean` diesen JSON-Dateien entsprechen (Kodierung zur Basis 5). Das gilt auch für die übrigen Zertifikate.
- Verbrauch: unverändert 4 Claude-Code-Sitzungen von 10 vergeben, 1 Fremdmodell-Anfrage von 3, keine Subagenten.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `verfahren/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Vorbereitung der Red-Team-Runden: Auftrag (Begleitchat)

- Abgelegt: `erkundung/stufe16/redteam/auftrag-redteam.md`. Darin stehen ein gemeinsamer englischer Anfragetext für Neon, Fable und Astra 6.3 und die Leseliste: Challenge, Solution, YAML und der öffentliche Abschnitt I des Eintragstexts. Alle Leser bekommen denselben Commit von `stufe16` nach S16-05, auf einem Lesezweig mit nur dieser einen zusätzlichen Datei.
- Astra läuft wie im Protokoll vorgesehen über die Bridge, nicht über Codex. Codex sähe im Repo die Vorgeschichte, und das Protokoll verlangt Leser ohne Herkunft.
- S16-05 (läuft): Die Sitzung hat gemeldet, dass die YAML auf Dateien verweist, die nur auf `main` lagen. Mit Pull Request 1085 ist `main` nach `stufe16` gemergt, dabei ohne Änderung unter `lean/` und `.github/` und ohne Änderung an einer der 42 Quelldateien. Absprache: `review.notes` zitiert die Läufe auf `1a47909` und nennt genau, welche Pfade auf dem Einreichungs-Commit byte-gleich sind. Der Schlusslauf nach Protokoll läuft per `workflow_dispatch` auf dem Kopf von `stufe16` nach dem Merge der YAML. Dasselbe Muster gilt nach S16-06 für den Endcommit.
- Verbrauch: unverändert 4 Claude-Code-Sitzungen von 10, 1 Fremdmodell-Anfrage von 3.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundsiebzigster Teil: Paket 54/11

- PR #1082 (Claude Code, an `main`) durchgesehen, ohne Prüfung nach Abschnitt 5. In `paket-5411/Upper5411.lean` stehen `upper_54_11` (11·R(m) ≤ 54m + 21) und `upper_54_11_ceil` (R(m) ≤ (54m + 10)/11 + 1), beide unter ∃ a ∉ {0, 1} und für m ≥ 3. Der Lauf 49117738702 auf `b71d655` ist grün, nur Standardaxiome. Geändert sind nur das Paket, sein Bericht und die Modulliste. Den Wert 21 erreichen laut Bericht die Reste 87 und 98, das deckt sich mit meiner Rechnung vom selben Tag.
- Nicht Teil der Einreichung in Stufe 16.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Red-Team-Runden: Entscheidung zur Reihenfolge, Lesestand (Begleitchat)

- **Durchsicht S16-05** (Pull Request 1088 an `stufe16`, gemergt, Kopf `e363ec8`): Geändert sind nur `lean/palomarPappus/formalization.yaml` und die neue Abhängigkeitsliste `lean/prosa/s16_abhaengigkeiten.md`. Der Inhalt der YAML entspricht dem Eintragstext auf `main`. `review.notes` zitiert die Läufe auf `1a47909`, alle grün: Bau 49118101300, Zweitlauf 49118101331, Comparator 49118101347 mit NanoDa, B-016 49118101341. Offen bleiben drei Platzhalter: zweimal die Literaturwache, einmal das Red-Team. Den Zweitlauf 49110483286 aus S16-01 habe ich als success nachgesehen.
- **Entscheidung von Justus** (13.12.2026, 17:11 MEZ, im Wortlaut): „Jetzt Red Team, ein Schlusslauf am Ende“. Abweichung von der Reihenfolge in Abschnitt 3, Stufe 16: Die Red-Team-Runden lesen den Stand nach S16-05 vor dem Schlusslauf. S16-05 stößt keinen eigenen Schlusslauf an. Der einzige Schlusslauf läuft nach S16-06 auf dem Einreichungs-Commit, mit allen vier Workflows. Lean ist auf `e363ec8` byte-gleich zu `1a47909`, wo alle Läufe grün sind.
- **Lesestand der Red-Team-Runden:** Zweig `redteam-lesestand` bei `b94cca5`, das ist `e363ec8` plus eine einzige Datei `eintragstext-oeffentlich.md` im Wurzelverzeichnis. Sie enthält Abschnitt I des Eintragstexts von `main`, in I.5 ergänzt um die Läufe auf `1a47909` aus `review.notes`. Challenge, Solution und YAML sind dort byte-gleich mit `e363ec8`.
- Verbrauch: 4 Claude-Code-Sitzungen von 10 vergeben (S16-01, S16-02, S16-03, S16-05; S16-04 war die Sol-Anfrage), 1 Fremdmodell-Anfrage von 3, keine Subagenten.
## 13.12.2026 · Stufe 16, Red-Team-Runden: Antworten, Eintragstext Fassung 3, Auftrag S16-06 (Begleitchat)

- Abgelegt unter `erkundung/stufe16/redteam/`:
  - Fable: `claude/fable-redteam.md`; Batch `claude:msgbatch_018Lk95mFoL7Ehnk41Ad71zy`, von Justus freigegeben um 17:12, ~0,90 US-$ nach Schätzung der Bridge;
  - Astra 6.3: `openrouter/astra-redteam.md`; Batch `openrouter:batch-1797178378-PoxOo9Vtm69j2VyDdSVf`, freigegeben um 17:12, 0,33 US-$;
  - Neon über Antigravity: `antigravity/neon-redteam-teil1.md` und `antigravity/neon-redteam-teil2.md` (bricht in N3.9 ab).
- Ergebnis: Keiner der drei Leser findet einen Fehler in den neun Lean-Aussagen. Die Funde zu Eintragstext und YAML sind in `antworten.md` beantwortet, jeder mit Fundnummer: Neon 17, Fable 32, Astra 47. Die meisten sind übernommen, einige begründet abgelehnt. „Blocking“ waren:
  - die Probe-Formulierung (Neon, Astra): übernommen;
  - der Verweis auf den Endcommit und den nicht vorhandenen Bericht `s16_05_schlusslauf.md` (Neon, Fable): übernommen;
  - F15 und F16 bei Astra, Prüfbarkeit aus vier Dateien: begründet, Formulierung angepasst.
- Den Befund zu R(7) und R(8) über jedem Körper habe ich in den Challenge-Dateien nachgesehen (nur `[Field K]`).
- Eintragstext Fassung 3 (`erkundung/stufe16/eintragstext-pappus.md`). Challenge und Solution bleiben unverändert, der Aussagen-Abgleich über `d4e7ece3…` gilt weiter.
- Auftrag S16-06 abgelegt: `erkundung/stufe16/s16-06-auftrag-abschluss.md`. Er umfasst Literaturwache, Nachtrag in der YAML und den einzigen Schlusslauf auf dem Einreichungs-Commit.
- Verbrauch: 4 Claude-Code-Sitzungen von 10 (S16-06 wird die fünfte), 3 Fremdmodell-Anfragen von 3 (Sol, Fable, Astra), keine Subagenten. Neon lief über Antigravity.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundsiebzigster Teil: zwei Vorarbeiten abgelegt, Auftrag für Paket O

- Abgelegt, unverändert bis auf die verlangte erste Zeile beim zweiten Text:
  - `erkundung/steigung-fuenf/pappus/chatgpt-c7-barriere-m21.md` (ChatGPT mit DOT): Barriere für drei C7-1-Kopien bei m = 21 über GF(3), keine Ranguntergrenze;
  - `erkundung/steigung-150-31/quadratisch/chatgpt-39-8-gerichteter-fehler.md` (ChatGPT mit DOT): Die 39/8-Route bleibt offen, die Lücke ist genau benannt.

  Beide sind nur überflogen, weder gegengelesen noch nachgerechnet. In der Übergabe sind sie für nach der Einreichung vorgemerkt.
- Neuer Auftrag an Claude Code: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-o.md`, Paket O der A₉-Kette nach dem Bauplan (NoCaseA in Charakteristik 2, R(⟨3,2,9⟩) = 45 über jedem Körper). Er läuft parallel zu Stufe 16, aber nur auf `main` unter `erkundung/`, und wird erst nach der Einreichung gemergt.
- Übergabe ergänzt: Abschnitt „Nach der Einreichung vormerken“.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage. ChatGPT lief über Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Eintragstext: Abstract gestrafft (Begleitchat)

- Auf Nachfrage von Justus gestrafft, weil das Abstract am meisten gelesen wird. Die Inhalte sind dieselben wie in Fassung 3, nur Doppelungen sind entfernt und die Reihenfolge ist neu: Hauptaussage, Priorität, exakte Ränge, dann die übrigen Schranken, dann Methode und Herkunft. Kein neuer Anspruch. Die Red-Team-Leser hatten das Abstract der Fassung davor gelesen; die Funde dazu (Fa1.1, Fa1.7, N1.7, N3.6, N3.8, F1, F2, F6) sind weiter erfüllt.
- S16-06 (Pull Requests 1092 an `main`, 1093 an `stufe16`) übernimmt das neue Abstract in `project.description`, bevor 1093 gemergt wird.
- Abweichungen aus S16-06, mitgetragen:
  - Der Satz zur Byte-Gleichheit ist auf `.lean`-Dateien unter `lean/` eingeengt, weil über `main` neue `.lean`-Dateien unter `erkundung/` nach `stufe16` kamen (Pakete N und 54/11);
  - der Umfang von `project.description` ist genau benannt;
  - die Astra-Version der Herleitung bleibt getrennt vom Red-Team-Leser.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Eintragstext: sprachliche Gegenlesung des Abstracts (Begleitchat)

- Auf ausdrückliche Anweisung von Justus (18:13 MEZ: „Schick das Abstract nochmal Gemini und Fable via Bridge zum gegenlesen, vor allem sprachlich“) gingen zwei Bridge-Batches raus. Sie liegen außerhalb des Fremdmodell-Budgets der Stufe, das schon ausgeschöpft war, und betreffen nur die sprachliche Gegenlesung eines Texts unter `erkundung/`:
  - Fable, `claude:msgbatch_01M4GJtHKpT2SZofvLa3c9A2`, ~0,19 US-$;
  - Gemini 4 Neon, `gemini:batches/ws1e6e6nra3q5t7cnkbbwhj6has08kfhadfc`, ~0,07 US-$.

  Antworten unter `erkundung/stufe16/abstract/`.
- Endfassung des Abstracts im Eintragstext, aus beiden Vorschlägen zusammengeführt:
  - R(m) ist jetzt definiert;
  - die Quelle der unteren Schranke für die exakten Ränge ist genannt (5R(m) ≥ 24m + 7 für m ≥ 12; beide Leser fanden die Herkunft der Werte 69, 74, 79 unklar);
  - die Bereiche von m sind bei allen Schranken genannt;
  - „all larger widths“ ist zu „all other widths m ≥ 3“ geworden;
  - „nine statements“ ist erklärt;
  - die Sätze sind aufgeteilt.

  Kein neuer Anspruch, keine Zahl geändert.
- S16-06 überträgt die Endfassung in `project.description` vor dem Merge von Pull Request 1093.
- Kein Statuswechsel.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundsiebzigster Teil: drei weitere Vorarbeiten abgelegt

- Abgelegt, unverändert bis auf die verlangte erste Zeile bei den beiden Moonshot-Texten:
  - `erkundung/steigung-fuenf/pappus/chatgpt-pappus-m22-barriere.md`;
  - `erkundung/steigung-fuenf/chatgpt-moonshot-polgrad-ab-kopplung.md`;
  - `erkundung/steigung-fuenf/chatgpt-moonshot-ii-ausgabelokalisierung.md`.

  Alle drei von ChatGPT und nur überflogen. In der Übergabe sind sie für die Gegenlesung nach der Einreichung vorgemerkt, mit den Stellen, die zuerst zu prüfen sind.
- Stand des Schlusslaufs von S16-06 auf `bebced2`:
  - `lean-project` 49140335894 success, `zweitlauf-b016` 49140337728 success;
  - `comparator` 49140339720 läuft seit 17:55 UTC;
  - `zweitlauf` 49140341597 wartet in der Concurrency-Gruppe hinter dem älteren Zweitlauf 49132345033 (Push von `e363ec8`, läuft seit 16:10 UTC).
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundsiebzigster Teil: Moonshot IV–VI und F108-Rahmenbarriere abgelegt

- Abgelegt, alle unverändert (ChatGPT, ungeprüft, nur überflogen):
  - `erkundung/steigung-fuenf/chatgpt-moonshot-iv-gerichteter-ableitungsquotient.md`;
  - `erkundung/steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md`;
  - `erkundung/steigung-fuenf/chatgpt-moonshot-vi-konstanter-y-kern.md`;
  - `erkundung/steigung-fuenf/pappus/chatgpt-f108-rahmenbarriere.md`.
- Moonshot IV und V beanspruchen in Charakteristik ≠ 2 die unteren Steigungen 2626/541 bzw. 233/48, beide über 1626/335, VI eine affine Verbesserung. Nichts davon ist gegengelesen. Für die laufende Einreichung ändert es nichts, sie registriert 1626/335. In der Übergabe ist es als Vorrang nach der Einreichung vorgemerkt.
- Stand des Schlusslaufs auf `bebced2`:
  - Comparator 49140339720 success (18:25 UTC);
  - Zweitlauf 49140341597 läuft seit 18:02 UTC.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Schlusslauf und Status: B-043 (Begleitchat als Schreibhand)

- **Schlusslauf S16-06** auf `stufe16` bei `bebced2` (Bericht `lean/prosa/s16_06_schlusslauf.md`, PR #1100):
  - Lean build 49140335894 success;
  - Second run B-016 49140337728 success;
  - Comparator 49140339720 success (Paar der Stufe 16 mit Lean-Kern und NanoDa, alle neun Namen, Kontrolllauf abgelehnt);
  - Zweitlauf 49140341597 success (`leanchecker` über 196 Module, `--fresh` auf den Lösungsmodulen).

  Der `git diff` von `1a47909` über `lean/` und `.github/` ist leer. Die Prüfsumme der Aussagen-Datei ist unverändert `d4e7ece3…51bd8`. Den Abschluss des Zweitlaufs habe ich in der Actions-API nachgesehen.
- **Status, gesetzt von Justus** am 13.12.2026 um 20:33 MEZ, im Wortlaut: „B-043: Die neun Sätze in lean/MatMulRank/ChallengePappus.lean (SHA-256 d4e7ece3…51bd8) sind geprüft, 13.12.2026.“ Als Schreibhand übertragen in `pruefvermerke/README.md` und `STATUS.md`, dazu die neue Datei `behauptungen/B-043.md`.
- Offen: Einreichung bei Palomar durch Justus (Commit `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1`), danach Merge von `stufe16` nach `main` (Freigabe Justus) und Ende der Stufe.
- Verbrauch der Stufe: 5 Claude-Code-Sitzungen von 10 (S16-01, S16-02, S16-03, S16-05, S16-06). Dazu 3 Fremdmodell-Anfragen von 3 (Sol, Fable, Astra 6.3) und 2 sprachliche Gegenlesungen auf Anweisung von Justus außerhalb des Budgets. Keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Kürzung der Metadaten (S16-07) und Einreichung bei Palomar (Begleitchat als Schreibhand)

- **Vorprüfung bei Palomar** auf `bebced2` (Bildschirmfotos von Justus, 20:42 MEZ), zwei Befunde in `lean/palomarPappus/formalization.yaml`:
  - `project.description` hatte 14584 Zeichen, erlaubt sind höchstens 10000;
  - die Rolle von Beitragendem 2 in Quelle 1 (ChatGPT) hatte 231 Zeichen, erlaubt sind höchstens 200.

  Justus hat nicht eingereicht.
- **Vorlage und Auftrag** vom Begleitchat (PR #1102 und Nachtrag #1103 an `main`): `erkundung/stufe16/yaml-kuerzung/formalization.yaml` und `erkundung/stufe16/s16-07-auftrag-yaml-kuerzung.md`.
  - Gekürzt sind die Abschnitte Setting, Aussagen, Methoden, Literatur und Herkunft. Abstract und Offene Fragen sind wortgleich, ebenso der Rest der Datei.
  - Die Beschreibung hat jetzt 9912 Zeichen, die Rolle 196.
  - #1103 stellt einen Satz wieder mit der Einschränkung des Eintragstexts her („not by themselves … of the same length“).
- **S16-07** (Claude-Code-Sitzung, PR #1104 an `stufe16`, gemergt von Justus; Bericht `lean/prosa/s16_07_yaml_kuerzung.md`):
  - Vorlage byte-gleich eingesetzt, SHA-256 `8759d918…f371cba0`.
  - Datenstruktur bis auf die zwei Felder gleich.
  - 71 von 73 Sätzen sinngemäß in Abschnitt I des Eintragstexts. Die zwei Stellen zur Literaturwache stützen sich auf `lit/WACHE.md` (S16-06) und die Beschreibung auf `bebced2`.
  - Zwei Rückfragen an den Begleitchat: Literaturwache als gedeckt gewertet; die Grenze 9900 im Auftrag war ein Puffer des Begleitchats und wurde durch Palomars Grenze 10000 ersetzt.
- **Einreichung** durch Justus am 13.12.2026, 19:58:25 UTC (Statusseite, Bildschirmfoto von Justus):
  - Commit `0599b77ac64d9c50a2ed6e82860221038c405ffc`, Projekt `lean`, Comparator `lean/comparatorPappus.json`, Metadaten `lean/palomarPappus/formalization.yaml`;
  - Palomars Verifikationslauf 49156565738, Stand: Vorbereitung und mechanische Prüfung in der Warteschlange.

  Gegenüber `bebced2` ändern sich nur die YAML und die Berichte `lean/prosa/s16_06_schlusslauf.md` und `lean/prosa/s16_07_yaml_kuerzung.md`. Alle `.lean`-Dateien und `.github/` sind unverändert.
- Eigene Läufe auf `0599b77` gestartet (Lean build 49156332635, Comparator 49156332655, Zweitlauf 49156332633).
- Offen:
  - Palomar-ID nach der Registrierung;
  - Merge von `stufe16` nach `main` (Freigabe Justus) und Ende der Stufe.
- Verbrauch der Stufe: 6 Claude-Code-Sitzungen von 10 (dazu S16-07), Fremdmodell-Anfragen unverändert 3 von 3. Keine Subagenten.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/` (die YAML änderte S16-07), `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Stufe 16, Palomars Prüfung und Vorlage für S16-08 (Begleitchat als Schreibhand)

- **Palomar** zur Einreichung auf `0599b77` (Bildschirmfotos von Justus, 21:58 MEZ): Verifikation erfolgreich (20:13:17 UTC), Darstellbarkeit der Challenge bestanden (20:41:42 UTC), automatische redaktionelle Prüfung durch `codex:gpt-6.2-sol` ohne blockierendes Problem (20:46:07 UTC). Ein Hinweis: `review.notes` sagt, die vier Workflows seien auf dem Einreich-Commit erneut gelaufen; der Bericht `lean/prosa/s16_06_schlusslauf.md` hält sie auf `bebced2` fest.
- **Eigene Läufe auf `0599b77`:** Lean build 49156332635 und Comparator 49156332655 erfolgreich, Zweitlauf 49156332633 seit 19:56 UTC wartend, B-016 nicht gestartet. Die Angabe in `review.notes` trifft also nicht zu.
- **Entscheidung von Justus:** registrieren, die Angabe später als neue Version derselben Palomar-ID berichtigen (Korrekturen werden laut `erkundung/palomar-formalien.md` neue Versionen derselben ID), gebündelt mit der nächsten Änderung. Registrierung beantragt am 13.12.2026, 21:08:18 UTC (Bildschirmfoto von Justus); die Palomar-ID steht noch aus. Keine weiteren Läufe auf `0599b77`; die neue Angabe hängt von keinem neuen Lauf ab.
- **Vorlage** `erkundung/stufe16/yaml-korrektur/formalization.yaml` (SHA-256 `8e1b5755…654fc82b`) und Auftrag `erkundung/stufe16/s16-08-auftrag-laufangaben.md`:
  - der Satz in `review.notes` nennt jetzt die vier Läufe auf `bebced2` mit IDs, die Abweichung des Einreich-Commits (nur Metadaten und Prosa unter `lean/prosa/`) und Palomars eigene Verifikation;
  - der Kopfkommentar (Zeilen 21–22) ist entsprechend angepasst;
  - gemessen: `project.description` 9912 Zeichen, längste Rolle 196; als Datenstruktur ändert sich nur `review.notes`;
  - `git diff --stat bebced2 0599b77`: nur die YAML und die Berichte S16-06 und S16-07.
- Verbrauch der Stufe: unverändert 6 Claude-Code-Sitzungen von 10 (dazu S16-07), Fremdmodell-Anfragen 3 von 3. Keine Subagenten. Die Fable-Gegenlesung von Moonshot IV–VI (Bridge-Batch, Freigabe von Justus) liegt außerhalb der Stufe und wird gesondert abgelegt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundsiebzigster Teil: Fables Gegenlesung von Moonshot IV–VI

- Bridge-Batch an `claude-fable-5-2` (Denkstufe high), Freigabe dieser einen Anfrage durch Justus. Stand `4588b68`, acht Dateien: Moonshot IV, V, VI und fünf Lean-Dateien (Liste in der Lesenotiz). Geschätzt rund 1,68 US-$.
- Abgelegt:
  - `erkundung/steigung-fuenf/claude/gegenlesung-fable-moonshot-iv-vi.md` (unverändert);
  - `erkundung/steigung-fuenf/claude/begleitchat-lesenotiz-fable-moonshot-iv-vi.md`.
- Fable (ungeprüft): IV und V tragen, V-cert nachgerechnet. Lücke bei der RP-Kappe für den vollen Paarraum, mit Reparaturvorschlag. Fehler in VI §1/Y2, berührt die späteren Schritte nicht. Erkundungspaket nach drei Schnittstellen möglich, erste Etappe N-IV.
- Begleitchat: die vermissten Lemmata `dS_le` und `qOm_le` liegen in `lean/YangBounds/SlopePairSpace.lean`; zusammen mit Fables Einbettung ergäben sie die Kappe. Die Einbettung ist offen.
- Als Nächstes: Gegenlesung durch Gemini 4 Neon (Antigravity), eng zugeschnitten. Keine neuen Moonshot-Läufe vorher.
- Verbrauch: keine Subagenten, eine Bridge-Anfrage (Fable, außerhalb der Stufe).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundsiebzigster Teil: Neons Gegenlesung zum Rahmenschritt von Moonshot V

- Gemini 4 Neon über Antigravity (Reasoning High), enger Auftrag zu Moonshot V §3 und §5. Abgelegt (unverändert, mit Kopfzeile): `erkundung/steigung-fuenf/antigravity-gegenlesung-moonshot-v-rahmen.md`.
- Neon (ungeprüft): §3 teilt nach dem Basiswechsel durch B₀(t), ohne B₀(t) ≠ 0 zu zeigen; `Scaled`, `StronglyNormalized` und `FiberProp` schließen B₀(t) = 0 nicht aus. Das ist eine Lücke im Rahmenschritt, mit Reparaturvorschlägen; Fable hatte den Schritt als tragend gewertet. §5 trägt.
- Nachtrag in `erkundung/steigung-fuenf/claude/begleitchat-lesenotiz-fable-moonshot-iv-vi.md`. Der Begleitchat hält die Reparatur (B′ = B + cA, c außerhalb endlich vieler Werte) für naheliegend; offen ist die Verträglichkeit mit G1 und c₁ ≠ 0.
- Dieser Teil sollte noch in #1107 stehen, der aber schon gemergt war; daher ein eigener PR.
- Zweite enge Neon-Runde zur RP-Kappe, abgelegt als `erkundung/steigung-fuenf/antigravity-gegenlesung-rp-kappe.md`: Die Einbettung 𝒟/DS ↪ K′/S trägt (Kern der ersten Komponente ist DS); mit `dS_le` und `qOm_le` folgt c ≤ y + g. Nachtrag in der Lesenotiz.
- Als Nächstes: Verträglichkeit der Rahmenreparatur mit G1 und c₁ ≠ 0; Fables Befund zu VI zurückgestellt. Keine neuen Moonshot-Läufe vorher.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 13.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundsiebzigster Teil: Ein-Punkt-Randkopplung für Pappus-Kerne geparkt

- Abgelegt (ChatGPT, unverändert, ungeprüft; von Justus in den Begleitchat gegeben):
  - `erkundung/steigung-fuenf/pappus/chatgpt-pappus-gemeinsamer-schnitt.md`;
  - Lesenotiz `erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-gemeinsamer-schnitt.md`.
- Inhalt: notwendige Bedingung EPR (Kopplung mehrerer Geradenkomponenten an einem Punkt). Verwirft Kandidat 234 über GF(11) auf einem Teilkern, den die alte GKS durchlässt. Laut Text selbst nicht neu gegenüber dem J-Filter; kein Kandidat, der GKS und J besteht und defekt ist.
- Entscheidung von Justus: geparkt. Wiederaufnahme nur, wenn eine spätere Suche Kandidaten mit J = 0 und x > 0 liefert.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundsiebzigster Teil: A₁₀ mit zwei Sondergeraden und Defektreduktion bei m = 12 abgelegt

- Abgelegt (ChatGPT, unverändert, ungeprüft; von Justus in den Begleitchat gegeben):
  - `erkundung/char2-allgemein/chatgpt-a10-zwei-sondergeraden-global.md`;
  - `erkundung/chatgpt-m12-defektreduktion.md`;
  - Lesenotiz `erkundung/begleitchat-lesenotiz-a10-m12.md`.
- A₁₀ (2 ≠ 0): Ausschluss des Charts mit zwei einfachen Sondergeraden ((9,0), K₀ = 0), Prosa plus vollständige gelockerte Enumeration; weitere Charts offen.
- m = 12: Reduktion auf 9 bzw. 8 Restprofile, kein 59er-Verfahren gefunden.
- Vorschlag: A₁₀ vor m = 12; m = 12 geparkt.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtzigster Teil: Nachbau des Sondergeraden-Modells gelesen, A₁₀-Landkarte abgelegt

- Gelesen: Bericht von Claude Code in PR #1112 (`erkundung/char2-allgemein/claude/a10-zwei-sondergeraden-modell-bericht.md`). Unabhängiger Python-Nachbau des Modells aus §5.2 von `chatgpt-a10-zwei-sondergeraden-global.md`: dieselben vier nichtleeren Profile, kein Überlebender, nach Umzählung dieselben Musterzahlen wie §6; Brute-Force-Kontrolle 30 von 30. Die Herleitung des Modells aus der Geometrie ist damit nicht geprüft.
- Abgelegt (ChatGPT, unverändert, ungeprüft): `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`, Entscheidungsbaum und Ausschlussregister für A₁₀.
- Lesenotiz: `erkundung/char2-allgemein/begleitchat-lesenotiz-a10-nachbau-landkarte.md`.
- Als Nächstes: Gegenlesung der Prosa von NEU (§3, dann §4 und §5) durch ein Nicht-Claude-Modell, danach die Brücke auf (8,1).
- Verbrauch: eine Claude-Code-Sitzung außerhalb der Stufe (Nachbau), keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundachtzigster Teil: Neon zu D1–D3, Beweisvorschlag für ⟨5,2,5⟩

- Gegenlesung Gemini 4 Neon (Antigravity, Reasoning High) zu §3 von `chatgpt-a10-zwei-sondergeraden-global.md`, abgelegt als `erkundung/char2-allgemein/antigravity-gegenlesung-a10-d1-d3.md`: D1, D2 und D3 tragen, einschließlich U_L = ker κ(P) an einfach markierten Punkten, der Blocksumme 6 und des Einerblock-Arguments.
- Abgelegt (ChatGPT, unverändert, ungeprüft): `erkundung/n2n/chatgpt-525-gemeinsamer-kern.md`, Beweisvorschlag für R_K(⟨5,2,5⟩) ≥ 38 über jedem Körper. Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-525.md`: Yangs Gl. (1) mit den Zahlen für ⟨5,2,5⟩ abgeglichen, Einzelschritte durchgesehen ohne Fehlerfund; keine vollständige Gegenlesung.
- Als Nächstes: Fable-Gegenlesung von ⟨5,2,5⟩ über die Claude-App; bei A₁₀ Neon zu §4 von NEU.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundachtzigster Teil: Verallgemeinerung auf quadratische Formate abgelegt

- Abgelegt (ChatGPT, unverändert, ungeprüft; Auftrag aus dem Begleitchat): `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, Beweisvorschlag für R_K(⟨n,2,n⟩) ≥ n² + 3n − 2 für alle n ≥ 5 über jedem Körper.
- Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-allgemein.md`: Umformung (4) nachgerechnet, Schwelle n ≥ 5 und Verträglichkeit mit Hopcroft–Kerr geprüft; keine vollständige Gegenlesung.
- Als Nächstes: Gegenlesung der allgemeinen Fassung durch Claude Code (Opus, high) mit Positivkontrolle.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundachtzigster Teil: Opus-Gegenlesungen zu den quadratischen Formaten gelesen

- Gelesen: Berichte in PR #1116 (⟨5,2,5⟩) und PR #1117 (allgemeines n ≥ 5), Claude Code (Opus, high). Beide ohne Fehlerfund; Rechenproben mit eigenen Verfahren für n = 5 und 6 halten.
- Abgleich: Yangs Satz 2 liegt unbedingt in Lean (`yang_theorem_two`). Die Sternverfeinerung mit δ steht schon als `lemma13Prime` in `lean/YangBounds/Lemma13Prime.lean` (S2-14), der Quadrikenschluss für n = 4 als `satzC_kern`.
- Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-opus-gegenlesung.md`.
- Als Nächstes: Lean-Erkundungspaket (Freigabe Justus), Literaturwache.
- Verbrauch: eine Claude-Code-Sitzung außerhalb der Stufe (Gegenlesung mit Nachtrag), keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundachtzigster Teil: Literaturwache zu den quadratischen Formaten abgelegt

- Abgelegt (ChatGPT, unverändert, ungeprüft; Auftrag aus dem Begleitchat): `erkundung/n2n/chatgpt-literaturwache-2026-12-14.md`, Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-literaturwache.md`.
- Keine frühere Schranke n² + 3n − 2 gefunden (begrenzte Suche, Zitationsindizes nicht abrufbar). Obergrenzen 56 (n = 6) und 76 (n = 7, char ≠ 3) unter Hopcroft–Kerr.
- Bauplan für das Lean-Erkundungspaket liegt als PR #1119 vor (Claude Code); Antworten des Begleitchats auf die Rückfragen im Chat.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundachtzigster Teil: Beweisvorschlag für Rechtecke abgelegt

- Abgelegt (ChatGPT, unverändert, ungeprüft; explorativer Auftrag aus dem Begleitchat): `erkundung/n2n/chatgpt-rechteck-dreierkette.md`, Beweisvorschlag für R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für alle m > n ≥ 5 über jedem Körper (Verkürzung des gemeinsamen Kerns, Dreierkette, Rückkehridentität).
- Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-rechteck.md`: Schritte durchgesehen ohne Fehlerfund; ⟨2,5,6⟩ laut Leaps in Bounds zwischen 44 und 47, verträglich.
- Anlass: Hinweis von Dot (⟨5,2,6⟩, injektives E genügt), von Justus weitergegeben.
- Als Nächstes: Opus-Gegenlesung mit Rechenprobe, Katalogabgleich.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundachtzigster Teil: Rechtecke über die Zählung abgelegt

- Abgelegt (ChatGPT, unverändert, ungeprüft): `erkundung/n2n/chatgpt-rechteck-zaehlung.md`, Beweisvorschlag für R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 bei n = 5, m = 6 und bei n ≥ 6, m < (n² − n + 2)/2, über die Zählung der Quadriken. Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-rechteck-zaehlung.md`.
- Gemeinsame Schritte mit der Dreierkette stimmen überein; der Bereich ist darin enthalten. Rückfallebene, falls die Dreierkette nicht trägt.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundachtzigster Teil: Katalogabgleich der Rechteckschranke

- Abgelegt (ChatGPT, unverändert, ungeprüft; Auftrag aus dem Begleitchat): `erkundung/n2n/chatgpt-katalogabgleich-2026-12-14.md`. Alle 78 Formate ⟨2,n,m⟩ mit 5 ≤ n ≤ m ≤ 16 gegen die besten gefundenen Obergrenzen (Lille-Katalog, Hopcroft–Kerr, AlphaEvolve, Kauers–Moosbauer, Kauers–Wood, Perminov).
- Ergebnis: kein Gegenzeuge; jede Obergrenze liegt über (n+2)m + n − 2, kleinster Abstand +2 bei ⟨2,5,5⟩ (40) und ⟨2,5,6⟩ (47). Das widerlegt nichts und beweist nichts.
- Begleitchat: Stichproben der Tabelle nachgerechnet (B-Werte, Hopcroft–Kerr bei ⟨2,5,9⟩, Zusammensetzungen bei ⟨2,6,10⟩ und ⟨2,6,15⟩).
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundachtzigster Teil: Opus-Gegenlesung der Dreierkette gelesen

- Gelesen: Bericht in PR #1126 (`erkundung/n2n/claude/nachtrag-rechteck-dreierkette.md`, Claude Code, Opus, high). Gegenlesung von `chatgpt-rechteck-dreierkette.md` ohne Fehler oder Lücke; alle neuen Schritte (Verkürzung, (11), (12), Kettenlemma, (R) mit injektivem E und Nullgewichten, Schluss (14) in Charakteristik 2) tragen. Rechenprobe an Verfahren für ⟨5,2,6⟩ und ⟨5,2,8⟩ über mehreren Körpern; synthetische Tests des Kettenlemmas ohne Fehlschlag.
- Begleitchat: Damit sind Quadrat und Rechteck je von Opus gegengelesen, die Rechteckschritte zusätzlich durch zwei unabhängige ChatGPT-Läufe gestützt, der Katalogabgleich ohne Gegenzeugen. Yangs Lemma 6 und 10 liegen in Lean vor (`yang_theorem_two`).
- Als Nächstes: Lean-Paket Quadrat (Etappen 3 und 4), danach Erweiterung auf Rechtecke.
- Verbrauch: eine Claude-Code-Sitzung außerhalb der Stufe (Nachtrag), keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundachtzigster Teil: Sternprofile für ⟨4,2,5⟩, Lean-Paket Quadrat vollständig

- Abgelegt (ChatGPT, unverändert, ungeprüft; Moonshot aus dem Begleitchat): `erkundung/chatgpt-425-sternprofile.md`. Bei Länge 31 lassen Yangs Gl. (1) und die Sternabschätzung mit δ neun Profile zu, nach der Koszul-Bedingung aus S10-06 acht. In fünf davon (alte Fälle 5-1 bis 5-5, δ = 0) ist ein zweidimensionaler gemeinsamer Kern erzwungen, in 5-7 ein eindimensionaler, in 5-4b und 5-6b (δ = 1) keiner; lineare Modelle zeigen, dass die Rangdaten dort Kerndimension 0 zulassen. Abbruch nach Schritt 1, kein Ausschluss beansprucht.
- Begleitchat: Die fünf Profile mit zweidimensionalem Kern haben genau die Eingänge der Dreierkette (dim ℬ′ = 5 = n + 1); das ist der nächste kleine Schritt. Offen bleiben dann 5-4b, 5-6b (Zweig D = 0) und 5-7.
- Lean-Paket Quadrat: Etappe 4 als PR #1129 (Claude Code), Workflow grün; `square_rank_ge` und Fall n = 5 in `SquareSolution.lean`, Aussagen-Datei `SquareStatements.lean` im Challenge-Format, Abgleich nur lokal. Damit ist der Bauplan abgearbeitet; das Paket ist Erkundung ohne Prüfung nach Abschnitt 5.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; Claude-Code-Sitzungen außerhalb der Stufe für Etappen 1 bis 4.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunzigster Teil: Dreierkette schließt fünf Profile von ⟨4,2,5⟩

- Abgelegt (ChatGPT, unverändert, ungeprüft; Auftrag aus dem Begleitchat): `erkundung/chatgpt-425-dreierkette.md`. In der generischen Normalform eines Verfahrens für ⟨4,2,5⟩ kann der gemeinsame Kern nicht Dimension ≥ 2 haben; damit fallen bei Länge 31 die Profile 5-1, 5-2, 5-3, 5-4a und 5-5, auch in Charakteristik 2. Die erzwungene Gleichheit aus der Rechteckdatei wird nicht gebraucht, nur ρ = 3 und δ = 0 aus dem jeweiligen Profil.
- Begleitchat: Der Beweis ist die Dreierkette mit s = 2 und n = 4 ohne Verkürzung; die Eingangstabelle §2.3 deckt sich mit der Opus-Gegenlesung der Rechteckdatei, die n ≥ 5 nur in der Gleichheitsfolgerung fand. Eigene Gegenlesung steht aus.
- Für R(⟨4,2,5⟩) ≥ 32 offen: 5-4b (dim D ∈ {0,1}), 5-6b (dim D = 0; D = 1 laut altem Transfer ausgeschlossen) und 5-7 (dim D = 1).
- Sammelzweig der Stufe nach main gemergt (#1130, Freigabe Justus); Erkundungs-Workflows auf main von Hand gestartet.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhunderteinundneunzigster Teil: Reichweite der Dreierkette bei ⟨4,2,m⟩

- Abgelegt (ChatGPT, unverändert, ungeprüft; Auftrag aus dem Begleitchat): `erkundung/chatgpt-n4-dreierkette-reichweite.md`. Abbruch nach Schritt 1: Die Dreierkette braucht nicht nur dim D ≥ 2, sondern einen verkürzten rechten Raum der Dimension n + 1, also dim D ≥ m − n + 1. Bei n = 4 und m = 5 ist das dim D ≥ 2; für größeres m nicht. Zahlenzeuge m = 6, (ρ, l, h, δ) = (4, 6, 9, 0) mit dim D = 2.
- Begleitchat: Die Prämisse des Auftrags („nur dim D ≥ 2, nicht m = 5“) war falsch; der Abbruch ist berechtigt. Kein Einfluss auf die Rechteckdatei (dort ist dim D = m − n + 1 für n ≥ 5 erzwungen) und auf die fünf Profile von ⟨4,2,5⟩. Für ⟨4,2,m⟩ greift die Kette genau in Profilen mit ρ = 3 und δ = 0; geparkt.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertzweiundneunzigster Teil: Gegenlesungen zu Fables Teilsymmetrien für ⟨4,2,5⟩

- Fable (Claude Code, PR #1134, gemergt): `erkundung/claude-425-teilsymmetrien.md` mit Satz Z (Nullteilerschranke), Satz A (ρ = 3, δ = 1, Kern 0), Satz B (Kern 1) und Satz C (Kern ≥ 1, l = 6, h ∈ {8, 10, 11}); damit wären die drei offenen Profile 5-4b, 5-6b und 5-7 ausgeschlossen. Fable beansprucht R ≥ 32 ausdrücklich nicht.
- Abgelegt (unverändert, ungeprüft):
  - `erkundung/chatgpt-gegenlesung-425-teilsymmetrien.md` (ChatGPT, ganze Datei): alle Teile tragen, mit Präzisierungen (x₀ von Anfang an generisch; Geometrie in A/B über dem algebraischen Abschluss; Satz Z braucht m ≥ n bzw. nichtleeren Multiplikatorraum). Profilliste von Hand neu aufgezählt, neun Profile, deckt sich mit der Sternprofildatei; 5-6a fällt schon an der Dreierkette. Urteil: Die Folgerung R_K(⟨4,2,5⟩) ≥ 32 trägt unter Übernahme von Yangs Satz 2.
  - `erkundung/antigravity-gegenlesung-425-satz-z.md` (Gemini 4 Neon): Satz Z trägt für m ≥ n − 1, insbesondere (4,5); für m ≤ n − 2 ist der Wortlaut falsch (fehlende Voraussetzung p ≥ 1 in Lemma 2.4), mit Gegenbeispiel. Für ⟨4,2,5⟩ ohne Belang.
- Begleitchat: Zwei Nicht-Claude-Lesungen ohne tragenden Fehler. Vor einer Rangaussage noch: Opus-Prüfung der ganzen Kette mit Profilaufzählung per Skript, Literaturwache, Körperbereich der Obergrenze 32 (AlphaEvolve) klären. Kein Status.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage; eine Fable-Sitzung (Claude Code).
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertdreiundneunzigster Teil: Sternprofile für ⟨5,2,5⟩ bei Länge 38

- Abgelegt (ChatGPT, unverändert, ungeprüft; Vorbereitungsauftrag aus dem Begleitchat): `erkundung/n2n/chatgpt-525-r38-sternprofile.md`. Bei Länge 38 lassen Yangs Gl. (1) (h − l ≤ 12) und die Sternabschätzung mit δ 82 Profile zu: 25 mit gemeinsamem Kern der Dimension 1 (Gruppe Q), 45 mit ρ = 4, δ = 1 bis 3 und Kern 0 (T1 bis T3), 12 mit ρ = 5 (V). Werkzeugzuordnung ohne Ausschlüsse.
- Begleitchat: Gruppe Q fällt unmittelbar mit dem Quadrikenschluss des Quadrats, denn er verlangt 15 = dim Sym²X ≤ dim ker W = 13; das gilt für jedes r ≤ 39 bei ⟨5,2,5⟩ (ungeprüft, Prosa). Für T1 bis T3 und V gibt es kein vorhandenes Werkzeug; nötig wären neue Ideen (Transporter mit 3×1-Paarung, mehrere Zusatzrichtungen, Gruppe V ohne Multiplikator). Geparkt hinter ⟨4,2,5⟩.
- Verbrauch: keine Subagenten, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertvierundneunzigster Teil: Opus-Prüfung der Kette für ⟨4,2,5⟩ gelesen

- Gelesen: Bericht in PR #1137 (`erkundung/claude-425-pruefung/`, Claude Code, Opus, high, Leseregel wie für Prüfer, ohne Kenntnis der anderen Gegenlesungen). Profilliste per Skript selbst hergeleitet: genau die neun Profile der Sternprofildatei. Dreierkette und Fables Sätze Z, A, B, C tragen; zwei Darstellungslücken: L1 (Basispunkt x₀ von Anfang an generisch wählen) und L2 (Satz B, Schritt B2 in Charakteristik p: Bertini oder Sekantenargument nachtragen). Koszul-Rang in Satz C unabhängig bestätigt (nur 8, 10, 11).
- Obergrenze: Das 32er-Verfahren (AlphaEvolve, aus dem Lille-Katalog) erfüllt die Brent-Gleichungen exakt, einziger Nenner 2; gültig in jeder Charakteristik ≠ 2, nicht in Charakteristik 2. Dort belegt der Katalog 34; Hopcroft–Kerr mit 33 nicht geprüft.
- Begleitchat: Drei unabhängige Gegenlesungen (ChatGPT, Neon für Satz Z, Opus mit Skripten) ohne tragenden Fehler. Beanspruchbar nach Schließen von L1 und L2: R_K(⟨4,2,5⟩) ≥ 32 über jedem Körper, also = 32 bei Charakteristik ≠ 2. Kein Status; Literaturwache steht aus.
- Verbrauch: eine Claude-Code-Sitzung außerhalb der Stufe, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertfünfundneunzigster Teil: Gesamtfassung und Literaturwache zu ⟨4,2,5⟩, Übergabe

- Abgelegt: `erkundung/chatgpt-425-geschlossene-beweisfassung.md` (ChatGPT, Lesestand `3d590175`): zusammenhängende Fassung von R_K(⟨4,2,5⟩) ≥ 32 über jedem Körper, mit L1 (generischer Basispunkt, Neuwahl in C2) und L2 (Transversalität in B2 durch Zählung der Tangentialgeraden, ohne Bertini) eingearbeitet. Profilaufzählung vom Begleitchat nachgerechnet; Fallbilanz vollständig. Gegenlesung durch ein Nicht-ChatGPT-Modell steht aus.
- Abgelegt: `erkundung/chatgpt-425-literaturwache-2026-12-14.md`: kein früherer Beweis von R ≥ 32 gefunden; veröffentlicht sind 31 (Yang v3) und 32 (AlphaEvolve, Nenner 2). Kauers–Moosbauer belegen 33 über jedem Körper, also auch in Charakteristik 2; die Angabe „Katalog 34“ im 494. Teil ist damit überholt. Dumitriu et al. geben Grenzrang ≤ 31 über ℂ.
- Lesenotiz: `erkundung/begleitchat-lesenotiz-425-gesamtfassung.md`.
- Läufe auf `main` nach dem Merge von `stufe16` (742d44e): Lean build, Zweitlauf, Comparator, B-016, Erkundung n2n und A₉ grün.
- Übergabe: neuer Abschnitt „Neuester Stand (14.12.2026, 13:30 Uhr)“ in `erkundung/begleitchat-uebergabe.md` für den nächsten Begleitchat.
- Verbrauch: zwei ChatGPT-Läufe im Abo, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertsechsundneunzigster Teil: Auftrag zum Abgleich mit Leaps in Bounds und Lille

- Abgelegt: `erkundung/auftrag-chatgpt-katalogabgleich-ergebnisse.md`. Ziel: feststellen, welche der nach 5.1 geprüften Ergebnisse (B-034 bis B-043) bei Leaps in Bounds und in Lille schon vermerkt sind oder dort einen Eintrag verbessern würden. Keine Kontaktaufnahme, keine Einreichung.
- Gesehen am 14.12.: Leaps in Bounds führt ⟨2,4,4⟩ = 26 mit PALOMAR-2026-11-26-000064 als beste Untergrenze (Zertifikat von einem Dritten am 11.12.).
- Entscheidung von Justus: Zenodo und Manuskript werden zurückgestellt; Palomar dient als Zwischenstand.
- Übergabe ergänzt (Nachtrag 14.12.2026, 13:30 Uhr).
- Verbrauch: keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertsiebenundneunzigster Teil: Reihenfolge für eine Meldung zu ⟨4,2,5⟩

- Entscheidung von Justus (14.12.2026, 13:28 Uhr): ⟨4,2,5⟩ wird nirgends gemeldet, solange der Beweis nicht in Lean vorliegt. Danach zuerst Palomar, dann andere Seiten (Leaps in Bounds, Lille). Kein Preprint dafür.
- Damit ist Vorschlag 2 im Abschnitt „Neuester Stand (14.12.2026, 13:30 Uhr)“ der Übergabe überholt; dort vermerkt.
- Übergabe ergänzt (Nachtrag 14.12.2026, 13:35 Uhr).
- Verbrauch: keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertachtundneunzigster Teil: Katalogabgleich abgelegt

- Abgelegt: `erkundung/chatgpt-katalogabgleich-ergebnisse.md` (ChatGPT, Abo) und `erkundung/begleitchat-lesenotiz-katalogabgleich.md`. Die Zahlen der Tabelle für m = 3 bis 30 sind vom Begleitchat nachgerechnet.
- Berichtigung zur Übergabe: L ≤ 54/11 gehört zu B-043 (`limit_bounds`); der Nachtrag 13:30 Uhr nannte es fälschlich ungeprüft.
- Palomar: Registrierung weiter ausstehend. Keine Kontaktaufnahme, keine Einreichung.
- Übergabe ergänzt (Nachtrag 14.12.2026, 13:45 Uhr).
- Verbrauch: ein ChatGPT-Lauf im Abo, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Stufe 16, Ende der Stufe (Begleitchat als Schreibhand)

- **Fertig-Kriterium** (Protokoll Abschnitt 3, Stufe 16: jeder Satz des Ziels nach 5.1 geprüft) ist erfüllt: alle neun Sätze in `ChallengePappus.lean` als B-043, Status gesetzt von Justus am 13.12.2026. Die Registrierung bei Palomar gehört nicht zum Kriterium. Feststellung des Stufenendes von Justus am 14.12.2026; damit wird angehalten (Abschnitt 4).
- **Stand bei Ende:** Schlusslauf auf `bebced2` grün. Einreichung bei Palomar aus `0599b77` (13.12.2026, 19:58:25 UTC), Registrierung beantragt um 21:08:18 UTC; die Palomar-ID stand am 14.12.2026, 13:40 MEZ, noch aus. Merge von `stufe16` nach `main` mit Pull Request 1130 (`742d44e`, 14.12.2026, 09:32:53 UTC), Läufe dort grün.
- **Nach dem Ende offen, außerhalb der Stufe:** Palomar-ID in `STATUS.md`, `pruefvermerke/README.md` und README nachtragen; Berichtigung von `review.notes` als neue Version derselben ID (Vorlage `erkundung/stufe16/yaml-korrektur/`, Auftrag S16-08), nur nach Freigabe durch Justus und gebündelt mit der nächsten Änderung.
- **Verbrauch der Stufe:** 6 Claude-Code-Sitzungen von 10 (dazu S16-07), Fremdmodell-Anfragen 3 von 3. Keine Subagenten.
- `STATUS.md` und `LOG.md` bleiben an ihrem Platz; das Verschieben nach `archiv/` nur auf Anweisung von Justus (Regel 8). Der Zweig `stufe16` wird nicht gelöscht.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, alles unter `lean/`, `.github/`, `ergebnisse/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, vierhundertneunundneunzigster Teil: Definitionsabgleich mit Leaps, n = 6 über endlichen Körpern

- Abgelegt: `erkundung/chatgpt-definitionsabgleich-leaps.md` mit Lesenotiz `erkundung/begleitchat-lesenotiz-definitionsabgleich-leaps.md`; `erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md` mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n6-steigung.md`. Beide ChatGPT im Abo.
- Auftrag an ChatGPT abgelegt: `erkundung/n2n/auftrag-chatgpt-spektralschranke-reichweite.md` (Konsistenztest bei n = 3, Reichweite für allgemeines n).
- Koeffizienten-Export der Verfahren für ⟨3,2,m⟩ an Claude Code vergeben; Ergebnis steht aus.
- Übergabe ergänzt (Nachtrag 14.12.2026, 14 Uhr).
- Verbrauch: keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertster Teil: Koeffizienten-Export nachgerechnet

- Claude-Code-Sitzung (Opus) hat den Koeffizienten-Export abgelegt (PR #1144, gemergt von Justus): 17 Bausteine, Prüf- und Bauskripte, acht Zeugen im Format von Leaps in Bounds unter `erkundung/katalog-export/`.
- Vom Begleitchat nachgerechnet: alle acht Zeugen mit eigenem Prüfer in der Konvention von Leaps; GF(2)- und GF(3)-Bausteine modulo p; `pruefe.py` und `baue.py` laufen durch. Lesenotiz `erkundung/katalog-export/begleitchat-lesenotiz.md`, Prüfskript `erkundung/katalog-export/begleitchat-gegenpruefung-leaps.py`.
- Lille-Einzelseiten (Abruf 14.12.2026): ⟨2×3×13⟩ mit 65, ⟨2×3×16⟩ mit 80.
- Übergabe ergänzt (Nachtrag 14.12.2026, 14:15 Uhr).
- Verbrauch: eine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhunderterster Teil: Reichweite der Spektralschranke

- Abgelegt: `erkundung/n2n/chatgpt-spektralschranke-reichweite.md` (ChatGPT, Abo) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-spektralschranke-reichweite.md`.
- Inhalt: Konsistenztest bei n = 3 bestanden; Untergrenzen (n+2+ε_{n,q})m über festem 𝔽_q für n ≥ 4, für n = 4 mit neuem Beweis. Tabelle und Elimination für n = 4 vom Begleitchat nachgerechnet. Gegenlesung und Literaturwache stehen aus.
- Flip-Graph-Suche ab den eigenen Verfahren (m = 25 bis 30, GF(3)) an Claude Code vergeben (Idee von Justus).
- Übergabe ergänzt (Nachtrag 14.12.2026, 14:20 Uhr).
## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiter Teil: Literaturwache zur Spektralschranke

- Abgelegt: `erkundung/literatur/chatgpt-wache-spektralschranke.md` (ChatGPT, Abo). Befund: in neun Quellen keine Steigung über n+2 für ⟨n,2,m⟩ über endlichen Körpern; Shpilka (2003) hat für den quadratischen Fall denselben q³-Maßstab. Negativer Recherchebefund, kein Neuheitsnachweis; Ja'Ja'–Takche (1985) nur sekundär.
- Arbeitsweise (Justus): Zangenangriff aus exakten Werten und großen Schranken; Musteranalyse durch Fable später, mit Dossier.
- Übergabe ergänzt (Nachtrag 14.12.2026, 14:25 Uhr).
- Verbrauch: ein ChatGPT-Lauf im Abo, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdritter Teil: Spektralprinzip bei n = 3

- Abgelegt: `erkundung/n2n/chatgpt-spektralprinzip-n3.md` (ChatGPT, Abo) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-spektralprinzip-n3.md`.
- Inhalt: über 𝔽₂ r ≥ 135m/28, unter der geprüften Schranke 165/34; keine Körpertrennung. Schwellen für eine Trennung (A < 1/2) und Träger-Rang-Test für echte Verfahren. Elimination und Fünf-Schnitt-Argument vom Begleitchat nachgesehen.
- Übergabe ergänzt (Nachtrag 14.12.2026, 14:30 Uhr).
- Verbrauch: ein ChatGPT-Lauf im Abo, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierter Teil: Gegenlesung der Spektralschranke

- Claude-Code-Sitzung (Opus) hat die Spektralschranke für ⟨n,2,m⟩ über festem 𝔽_q gegengelesen (PR #1150, `erkundung/n2n/claude/opus-gegenlesung-spektralschranke.md`): Spektralkettenlemma und Zählung, Minorenübergang und simultane Wahl, n = 4, n ≥ 5 tragen ohne Reparatur; Prüfskripte eingebettet. Einschränkung: κ > 0 nur über κ ≤ 2δ.
- Offenlegung der Sitzung: Datei vom Zweig `begleitchat-spektralschranke-ablage` gelesen; Erwähnung von B-043 und Namen von Lesenotizen gesehen, nicht geöffnet.
- Übergabe ergänzt (Nachtrag 14.12.2026, 14:35 Uhr).
- Verbrauch: eine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfter Teil: Träger-Rang-Diagnose und Produktvariante

- Claude-Code-Sitzung (Opus) hat die Träger-Rang-Diagnose an acht vorhandenen Verfahren abgelegt (PR #1153, `erkundung/diagnose/`). Befund: Restträgerränge weit über der Schwelle des bedingten Wegs; Unterschiede zwischen GF(2) und GF(3) sichtbar, aber nur eingeschränkt vergleichbar. Offenlegung der Sitzung: Ausgangsdatei vom Zweig `begleitchat-spektralprinzip-n3` gelesen.
- Vorschlag von Dot: Produktvariante der Spektralschranke für n ≥ 5 mit Nenner q²+q statt q³. Vom Begleitchat vorläufig nachgesehen, ungegengelesen.
- Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-diagnose-und-produkt.md`. Übergabe ergänzt (Nachtrag 14.12.2026, 14:50 Uhr).
- Verbrauch: eine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechster Teil: Produktvariante

- Abgelegt: `erkundung/n2n/chatgpt-produktvariante.md` (Vorschlag von Dot, ausgearbeitet von ChatGPT im Abo) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-produktvariante.md`.
- Inhalt: Steigungszusatz über festem 𝔽_q mit Nenner q²+q statt q³, für n ≥ 5 und mit neuer Ungleichung κ ≤ t auch für n = 4. Vom Begleitchat nachgerechnet; Gegenlesung steht aus.
- Übergabe ergänzt (Nachtrag 14.12.2026, 15 Uhr).
- Verbrauch: ein ChatGPT-Lauf im Abo, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebter Teil: Gegenlesung der Produktvariante

- Claude-Code-Sitzung (Opus) hat die Produktvariante gegengelesen (PR #1156, `erkundung/n2n/claude/opus-gegenlesung-produktvariante.md`): alle fünf Punkte tragen ohne Reparatur; 92 Spielzeuginstanzen und 85 Läufe mit echten Verfahren ohne Verletzung (für n ≥ 4 an echten Verfahren nur trivial, d = 0).
- Offenlegung der Sitzung: Dateinamen von Lesenotizen und aus `versuche/` in Verzeichnislisten gesehen, nicht geöffnet; die ersten 80 Zeilen von `erkundung/katalog-export/pruefe.py` außerhalb der Leseliste gelesen (Datenformat).
- Übergabe ergänzt (Nachtrag 14.12.2026, 15:20 Uhr).
- Verbrauch: eine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachter Teil: Rechteck in Lean, Landkarte, Übergabe gekürzt

- Claude-Code-Sitzung (Opus): Lean-Paket `erkundung/n2n/lean/paket-rechteck/` (PR #1159) mit `rectangle_rank_ge`: (n+2)m + n − 2 ≤ R_K(⟨n,2,m⟩) für alle 5 ≤ n ≤ m über jedem Körper, in einer Etappe. Actions auf dem PR grün (paket-rechteck, paket-quadrat); laut Bericht kein `sorry` außerhalb der Aussagen-Datei, nur Standardaxiome; der Quadratfall stimmt mit `square_rank_ge` überein. Workflow `erkundung-n2n.yml` auf beide Pakete erweitert. Comparator nicht gelaufen; Aussagen-Abgleich steht aus.
- Claude-Code-Sitzung (Opus): `erkundung/LANDKARTE.md` und Ergänzung von `erkundung/README.md` (PR #1158, gemergt). Offenlegung der Sitzung: Abschnitt „Sperren“ in STATUS.md gesehen und zitiert.
- Klarstellung von Justus (14.12.2026, 15:48): Die Sperre „Keine allgemeine SAT- oder Flip-Graph-Suche mehr“ (25.11.) betraf ungezielte Suchen in Spur B; gezielte Suchen als Ansatzpunkt für Forschung sind erlaubt.
- Entscheidung von Justus: m = 9 und Yang + 1 werden getrennt eingereicht; eine gemeinsame schlanke Stufe 17 ist denkbar.
- Übergabe gekürzt: alte Abschnitte unverändert nach `erkundung/archiv-uebergabe/begleitchat-uebergabe-bis-2026-12-14.md`; neuer Abschnitt „Neuester Stand (14.12.2026, 16 Uhr)“; `erkundung/lage-n2m.md` als veraltet markiert.
- Verbrauch: zwei Claude-Code-Sitzungen, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunter Teil: Aussagen-Abgleich Rechteck

- Abgelegt: `erkundung/n2n/chatgpt-aussagenabgleich-rechteck.md` (ChatGPT, Abo), Lesestand PR-Kopf `673b4ab` von #1159.
- Inhalt: Definitionsblock zeichengleich mit `Definitions.lean`; vier Satzköpfe in Aussagen- und Lösungsdatei zeichengleich; keine Abschneidung durch natürliche Subtraktion; jeder Körper; genau Yangs Satz 2 plus eins für m ≥ n ≥ 5. Nicht geprüft: elaborierte Abhängigkeiten, Comparator, Beweise. Reichweite nach außen: „für alle m ≥ n ≥ 5“, nicht für n = 4.
- Übergabe ergänzt (Nachtrag 16 Uhr).
- Verbrauch: ein ChatGPT-Lauf im Abo, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzehnter Teil: Protokollentwurf Stufe 17

- Abgelegt: `erkundung/stufe17-protokollentwurf.md` (Begleitchat), Entwurf einer schlanken Stufe 17 nach dem Muster von Stufe 16: Ziel A R(⟨3,2,9⟩) = 45 über jedem Körper, Ziel B Yang + 1 für alle 5 ≤ n ≤ m; je Ziel eigene Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration und `formalization.yaml`; nur Portierung und Prüfung nach 5.1.
- Vorabrechnung aus den Importen auf `main` (Merge von #1161): Abschluss A 30 Dateien unter `erkundung/` (rund 13.400 Zeilen), Abschluss B 11 Dateien (rund 2.600 Zeilen, das Rechteck importiert das Quadrat); alle mit `module`-Kopf, die längste 1.140 Zeilen.
- Befund für den Entwurf: Der Satzname `rank_three_two_nine_eq_all` ist in `RankNineAllO.lean` schon vergeben; die Aussagen-Datei für A braucht einen anderen Namen.
- Vorschlag mit Zustimmungsvorbehalt: Red-Team mit einem Leser je Ziel (Neon über Antigravity), Rückfall Astra.
- Verbrauch: keine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertelfter Teil: Dossier Yang + 1 für n = 4

- Abgelegt: `erkundung/n2n/dossier-n4-yang-plus-eins.md` (Begleitchat) und `erkundung/n2n/auftrag-chatgpt-n4-abstieg.md` (Auftrag an ChatGPT, noch nicht vergeben).
- Inhalt des Dossiers: bekannte Punkte 26 (B-034) und 32 (Prosa) liegen genau auf 6m + 2; die Empfehlung „lohnt nicht“ aus Stufe 10 betraf den Weg über Z₂ und ist durch die ⟨4,2,5⟩-Werkzeuge überholt. Profilzählung bei Länge 6m + 1: Die Schnittstelle der Dreierkette hält genau bei ρ = 3, δ = 0; der Rest wächst von 3 (m = 5, genau die Profile der Sätze A, B, C) auf 95 (m = 12).
- Auftrag: Abstiegslemma (ein Verfahren der Länge 6m + 1 für ⟨4,2,m⟩, m ≥ 6, ergibt eines der Länge 6(m − 1) + 1); Rückfall: zweidimensionaler Teilkern bei ρ ≥ 4.
- Entscheidung von Justus (14.12.2026): Der Strang wird trotz der Empfehlung aus Stufe 10 aufgenommen.
- Verbrauch: keine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzwölfter Teil: Abstieg bei n = 4, Zweikernbarriere, Flip-Graph über GF(3)

- Abgelegt: `erkundung/n2n/chatgpt-n4-abstieg.md` (ChatGPT, Abo, Lesestand `43518b6`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-abstieg.md`. Der Abstieg um sechs Produkte schließt nicht (vier gehen stets). Neu: Lemma (I1), wonach sich zwei Multiplikatorbilder höchstens in einer Geraden schneiden; daraus (P7) gemeinsamer Produktrang ≥ 7 und (K5) dim D ≤ m − 5. Bei Länge 6m + 1 fallen δ = 0, ρ ≤ 4 für m ≥ 6; bei m = 6 und 7 der ganze Zweig δ = 0. Vom Begleitchat nachgerechnet, einschließlich der m-Unabhängigkeit von (QS). Nebenbefund: (P7) ersetzt die Dreierkette der ⟨4,2,5⟩-Fassung (dim ℬ = 5 < 7).
- Auftrag für die Gegenlesung: `erkundung/n2n/auftrag-antigravity-gegenlesung-zweikern.md` (Neon, noch nicht vergeben).
- Lesenotiz zum Flip-Graph-Lauf (PR #1164): `erkundung/begleitchat-lesenotiz-flipgraph-gf3.md`. Kein Treffer bei m = 25, 26, 27, 28 und 30; m = 29 nicht gelaufen. Die Ziele bei m = 25 bis 27 liegen genau auf der Untergrenze aus B-043. Der Vorschlag der Sitzung, bei m = 13 unter 64 zu suchen, ist durch B-043 ausgeschlossen (R(13) ≥ 64 über jedem Körper).
- Landkarte: Stränge 5 und 10 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo; die Flip-Graph-Sitzung ist eine Claude-Code-Sitzung (acht Kernstunden); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreizehnter Teil: Gegenlesung der Zweikernbarriere, Aufträge Mehrkern und Musteranalyse

- Gegenlesung durch Antigravity (Gemini 4 Neon, Reasoning hoch, Lesestand `fcc3050`) nach `erkundung/n2n/auftrag-antigravity-gegenlesung-zweikern.md`, laut Zusammenfassung, die Justus in den Begleitchat gegeben hat: alle drei Punkte „trägt“ ((QS) für jedes m; (I1) auch in Charakteristik 2; (K5) und dim ℬ′ = 6 bei δ = 0, ρ = 4). Hinweis von Neon: Der Gesamtausschluss von δ = 0 bei m = 6 und 7 hängt zusätzlich an den Profilungleichungen (1) und (S) der ⟨4,2,5⟩-Fassung, die nicht mitgelesen wurden. Die Datei `erkundung/n2n/antigravity-gegenlesung-zweikern.md` liegt noch nicht im Repo.
- Abgelegt: `erkundung/n2n/auftrag-chatgpt-mehrkern.md` (Schranke für dim(𝒜 ⊙ b(D)) bei s-dimensionalem Kern; f(s) > (3s + 7)/2 schlösse den Zweig δ = 0 für alle m ≥ 6) und `erkundung/auftrag-fable-musteranalyse.md` (offener Auftrag an Fable mit in sich geschlossenem Dossier über alle Stränge). Beide noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: eine Antigravity-Anfrage (Abo); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierzehnter Teil: Mehrkernschranke, Musteranalyse, Gleichheitsfamilie

- Abgelegt: `erkundung/n2n/chatgpt-n4-mehrkern.md` (ChatGPT, Abo, Lesestand `15189db`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-mehrkern.md`. Ergebnis: dim(𝒜 ⊙ b(D)) ≥ s + 5 für jeden Kern der Dimension s ≥ 2; ein Polynommodell zeigt, dass mehr aus (SN), (S_y), Linearität und (QS) allein nicht folgt. Vom Begleitchat nachgerechnet, das Modell auch über F₁₀₀₀₇ für s = 2 bis 6.
- Musteranalyse von Fable: PR #1168 (`erkundung/fable-musteranalyse.md`), in derselben Lesenotiz abgeglichen. Fables Modellwert 8 bei s = 3 stimmt mit s + 5 überein; Fables Vermutung „≥ 10 bei s = 4“ ist durch das Polynommodell (Wert 9) im abstrakten Rahmen widerlegt. Graph-Buchführung, Vermutungen zu m = 10 bis 12 und zu den Körpereffekten nicht nachgesehen; nach Fable liest ein Nicht-Claude-Modell.
- Neue Schnittstelle: Bei δ = 0 und ρ = 5 gilt 𝒜 ⊙ b(D) = ℬ für jedes m ≥ 8 (Gleichheitsfamilie); bis m = 10 sind das alle offenen Profile mit δ = 0.
- Auftrag abgelegt: `erkundung/n2n/auftrag-chatgpt-gleichheitsfamilie.md` (Ausschluss über (R), W oder Yangs Gleichung (1)), noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Fable-Sitzung (Claude Code); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfzehnter Teil: Gleichheitsfamilie ρ = 5, δ = 0 bei ⟨4,2,m⟩

- Abgelegt: `erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md` (ChatGPT, Abo, Lesestand `fef2a9f`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-gleichheitsfamilie.md`. Anspruch: Bei Länge 6m + 1 gibt es für kein m ≥ 8 ein Profil mit ρ = 5, δ = 0. Werkzeuge: Kopplung (C) im Quotienten Y/D, innerer Kern D₀ mit dim ≥ s − 3, quadratische Verkürzung (Qshort), für m = 8 Gleichheit in der Sternabschätzung. Vom Begleitchat Schritt für Schritt nachgerechnet, keine Lücke gefunden.
- Übertragung durch den Begleitchat (nicht gegengelesen): H-Kern-Lemma und (Qshort) gelten für jeden gemeinsamen Kern; danach ist der Zweig δ = 0 bis m = 10 leer, und im Zweig δ ≥ 1 ist ab m = 7 ein großer Teil des Rests ein Gleichheitsfall dim D = m − 5.
- Aufträge abgelegt: `erkundung/n2n/auftrag-antigravity-gegenlesung-gleichheitsfamilie.md` (Neon) und `erkundung/n2n/auftrag-chatgpt-gleichheitsfall-delta.md` (ChatGPT), noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechzehnter Teil: Gleichheitsfall bei δ ≥ 1, Gegenlesung der Gleichheitsfamilie

- Gegenlesung der Gleichheitsfamilie durch Antigravity (Neon, PR #1171): alle drei Punkte „trägt“, einschließlich (1) und (S) für jedes m.
- Abgelegt: `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md` (ChatGPT, Abo, Lesestand `35fe5c9`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-gleichheitsfall-delta.md`. Anspruch: dim D = m − 5 mit δ ≥ 1 ist bei Länge 6m + 1 für m ≥ 7 ausgeschlossen. Neue Werkzeuge: verschärfte Sternabschätzung (S_t), 2q ≤ 3t, Matrixbüschel (Z_i = 0, C_iB_i = 0, C_iA_iB_i = 0 aus der Maximalität von ρ). Vom Begleitchat Schritt für Schritt nachgerechnet. Mit der Gleichheitsfamilie ist damit der ganze Gleichheitsfall dim D = m − 5 für m ≥ 7 ausgeschlossen.
- Rest nach Rechnung des Begleitchats: kleine Kerne (dim D ≤ 1) bei m = 6 und 7; ab m = 8 vor allem dim D = m − 6.
- Aufträge abgelegt: `erkundung/n2n/auftrag-antigravity-gegenlesung-gleichheitsfall-delta.md` (Neon), `erkundung/n2n/auftrag-chatgpt-fastgleichheit.md` (ChatGPT), noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Antigravity-Anfrage (Abo); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebzehnter Teil: Fast-Gleichheitsfall, Büschelschranke, Berichtigung der Zählungen

- Gegenlesung des Gleichheitsfalls bei δ ≥ 1 durch Antigravity (Neon, PR #1173): alle drei Punkte „trägt“.
- Abgelegt: `erkundung/n2n/chatgpt-n4-fastgleichheit.md` (ChatGPT, Abo, Lesestand `393177c`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md`. Anspruch: dim D = m − 6 ist bei Länge 6m + 1 für m ≥ 8 unmöglich; damit erzwingt dim D ≥ 2 für m ≥ 8 dim D ≤ m − 7. Vom Begleitchat Schritt für Schritt nachgerechnet, einschließlich der Invarianz beim Basiswechsel.
- Neu vom Begleitchat (nicht gegengelesen): Büschelschranke q ≤ 2ρ − δ aus Z_i = 0 und C_iB_i = 0, daraus mit (1) und (S) δ ≤ 2 bei Länge 6m + 1; bei δ = 2 gilt jede Ungleichung mit Gleichheit.
- Berichtigung: Die Profilzählungen vom 14.12. (Dossier §4, Lesenotizen, Fable-Auftrag) haben δ ≤ 2 ohne Begründung angenommen; ab m = 8 lassen (1) und (S) allein auch δ ≥ 3 zu (m = 8: 39 statt 38, m = 12: 147 statt 131). Die Büschelschranke begründet δ ≤ 2 nachträglich. Die Beweise von ChatGPT zählen nicht und sind nicht berührt.
- Rest nach Rechnung des Begleitchats: bei m = 8 ein Zahlenprofil (3, 7, 10, 2) mit dim D = 1; allgemein die δ = 2-Familie (ρ, 3ρ − 2, 3ρ + 1, 2) und dim D = m − 7 ab m = 9 (m = 12: sieben Profile, m = 14: zwölf).
- Aufträge abgelegt: `erkundung/n2n/auftrag-antigravity-gegenlesung-fastgleichheit.md` (Neon, mit der Büschelschranke) und `erkundung/n2n/auftrag-chatgpt-delta-zwei.md` (ChatGPT), noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Antigravity-Anfrage (Abo); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtzehnter Teil: δ = 2 ausgeschlossen, Kettenschluss für ⟨4,2,8⟩ und ⟨4,2,9⟩

- Abgelegt: `erkundung/n2n/chatgpt-n4-delta-zwei.md` (ChatGPT, Abo, Lesestand `c7b415b`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-delta-zwei.md`. ChatGPT bestätigt die Büschelschranke des Begleitchats (δ ≤ 2) und schließt δ = 2 für jedes m aus: Defektbilanz plus gemischter Büschelkoeffizient C₂B₃ + C₃B₂ = 0. Vom Begleitchat nachgerechnet. Damit δ ≤ 1 bei Länge 6m + 1.
- Kettenschluss des Begleitchats (nicht gegengelesen): Aus (K5), Gleichheitsfall, Fast-Gleichheit und δ ≤ 1 bleibt bei m = 8 und m = 9 kein Profil. Folgerung in Prosa: R_K(⟨4,2,8⟩) ≥ 50 und R_K(⟨4,2,9⟩) ≥ 56 über jedem Körper. Vorbehalte: sechs Prosaschritte, drei davon von Neon gegengelesen, einer beauftragt, zwei offen; keine Literaturwache zu diesen Formaten; keine Zusammenschau.
- Rest: fünf Zahlenprofile mit dim D = 1 bei m = 6 und 7; ab m = 10 einzelne Profile mit δ = 1.
- Aufträge abgelegt: `erkundung/n2n/auftrag-antigravity-gegenlesung-delta-zwei.md` (Neon) und `erkundung/n2n/auftrag-chatgpt-kleine-kerne.md` (ChatGPT), noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunzehnter Teil: kleine Kerne, Stand ⟨4,2,m⟩ für m = 6 bis 9

- Gegenlesung von δ = 2, Kettenschluss m = 8, 9 und Mehrkernschranke durch Antigravity (Neon, PR #1177): alle vier Punkte „trägt“. Der vierte Punkt (P_s) stand nicht in der abgelegten Auftragsdatei `auftrag-antigravity-gegenlesung-delta-zwei.md`, sondern nur in der Fassung, die der Begleitchat Justus im Chat gab.
- Abgelegt: `erkundung/n2n/chatgpt-n4-kleine-kerne.md` (ChatGPT, Abo, Lesestand `b32be3c`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-kleine-kerne.md`. Anspruch: Die fünf Profile mit dim D = 1 bei m = 6, 7 sind unmöglich; Werkzeuge (Qmin) aus dem Quadrikenraum und ein Stern-Invarianz-Lemma (SI). Vom Begleitchat nachgerechnet; dazu Kettenschluss des Begleitchats, dass diese fünf Profile genau der Rest bei m = 6, 7 sind.
- Stand in Prosa: R_K(⟨4,2,m⟩) ≥ 6m + 2 für m = 6, 7, 8, 9 (38, 44, 50, 56) über jedem Körper. Abgleich mit Lille (Abruf 14.12.2026): beste Verfahren 39, 45, 51, 58; kein Widerspruch.
- Aufträge abgelegt: `erkundung/n2n/auftrag-antigravity-gegenlesung-kleine-kerne.md` (Neon) und `erkundung/n2n/auftrag-chatgpt-literaturwache-n4.md` (ChatGPT), noch nicht vergeben.
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Antigravity-Anfrage (Abo), drei Abrufe der Lille-Seiten durch den Begleitchat; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzwanzigster Teil: Literaturwache ⟨2,4,m⟩, Gegenlesung der kleinen Kerne

- Gegenlesung der kleinen Kerne und des Kettenschlusses m = 6, 7 durch Antigravity (Neon, PR #1179): alle vier Punkte „trägt“. Damit ist jedes Glied der Kette für R_K(⟨4,2,m⟩) ≥ 6m + 2, m = 6 bis 9, von Neon gegengelesen.
- Abgelegt: `erkundung/n2n/chatgpt-literaturwache-n4.md` (ChatGPT, Abo, Lesestand `812e67d`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-n4-literaturwache.md`. Literaturintervalle [37, 39], [43, 45], [49, 51], [55, 58] (Char. 2 bei m = 9: [55, 59]); keine Arbeit mit 38, 44, 50 oder 56, kein Verfahren darunter.
- Auftrag abgelegt: `erkundung/n2n/auftrag-chatgpt-beweisfassung-n4.md` (zusammenhängende Beweisfassung für m = 6 bis 9), noch nicht vergeben.
- Palomar-ID zu B-043: laut Justus weiter keine Reaktion (Antrag 13.12.).
- Landkarte: Strang 5 nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Antigravity-Anfrage (Abo); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinundzwanzigster Teil: Beweisfassung ⟨4,2,m⟩, Hinweise zur Unabhängigkeit und zu Palomar

- Abgelegt: `erkundung/n2n/chatgpt-n4-beweisfassung.md` (ChatGPT, Abo, Lesestand `d81a553`), zusammenhängende Fassung von R_K(⟨4,2,m⟩) ≥ 6m + 2 für m = 6 bis 9. ChatGPT meldet keine Lücke beim Zusammenfügen; die Abweichungsliste nennt nur redaktionelle Änderungen. Der Begleitchat hat Fallbaum und Bilanz (§§5, 6) stichprobenartig mit seinen Lesenotizen abgeglichen und keinen Unterschied gefunden.
- Hinweis von Justus: Alle Neon-Gegenlesungen (#1167, #1171, #1173, #1175, #1177, #1179) stammen aus einer einzigen Antigravity-Sitzung; sie sind also nicht voneinander unabhängig.
- Auftrag abgelegt: `erkundung/n2n/auftrag-fable-gesamtlesung-n4.md` (Fable über Claude Code, Gesamtlesung am Stück; Wahl von Justus), noch nicht vergeben.
- Hinweis von Justus: Pro Repo nimmt Palomar nur eine Einreichung gleichzeitig an. Reihenfolge damit: B-043 (Antrag 13.12., noch ohne Reaktion), dann die Ziele der Stufe 17 nacheinander.
- Vorschlag von Dot (nicht im Repo, nicht gegengelesen): Verschärfung der Produktvariante (Strang 8) für ⟨4,2,m⟩ über F_q von ε = 2/(18(q² + q) − 5) auf 4/(27(q² + q) − 1), über F₂ also von 2/103 auf 4/161; die aufgerundete Schranke schlüge Yang dann ab m = 41 statt m = 52. Arithmetik vom Begleitchat nachgerechnet, der Schritt in §2.2 nicht. Mitnehmen beim nächsten Check der endlichen Schranke.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiundzwanzigster Teil: zwei Moonshot-Aufträge

- Auf Wunsch von Justus zwei Moonshot-Aufträge an ChatGPT abgelegt, beide noch nicht vergeben: `erkundung/n2n/auftrag-chatgpt-moonshot-n4-alle-m.md` (Yang + 1 für ⟨4,2,m⟩ für alle m ≥ 10, gleichmäßiges Argument) und `erkundung/n2n/auftrag-chatgpt-moonshot-525.md` (Yang + 2 bei ⟨5,2,5⟩, R ≥ 39, mit dem Matrixbüschel gegen T1 bis T3).
- Verbrauch: keine Claude-Code-Sitzung, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiundzwanzigster Teil: Ergebnisse der beiden Moonshots

- Abgelegt: `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` und `erkundung/n2n/chatgpt-moonshot-525.md` (ChatGPT, Lesestand `f1bb8151…`), dazu `erkundung/n2n/begleitchat-lesenotiz-moonshots.md`.
- ⟨4,2,m⟩: ChatGPT legt ein gleichmäßiges Argument für R ≥ 6m + 2 bei allen m ≥ 10 vor (Kopplungsabschätzung bei beliebigem k, Richtungsvariation für δ = 0, gemeinsame Bildgerade für δ = 1). Vom Begleitchat Schritt für Schritt nachgerechnet, keine Lücke gefunden. Nach der Lesenotiz reicht das Argument weiter als beansprucht: δ = 0 ab m = 6, δ = 1 ab m = 8. Nicht gegengelesen. Auftrag abgelegt: `erkundung/n2n/auftrag-gegenlesung-n4-alle-m.md`.
- ⟨5,2,5⟩: Teilresultat und Abbruch nach der Abbruchregel. 10 der 45 T-Profile ausgeschlossen, mit Q zusammen 35 von 82. Das abstrakte Modell (Ex) erfüllt alle Büschelbedingungen bei den Profilen 48, 52, 55 (vom Begleitchat numerisch nachgebaut); es fehlt ein Werkzeug aus der Produktform. Strang bleibt geparkt.
- Fable-Gesamtlesung der Beweisfassung m = 6 bis 9 liegt als PR #1183 vor (nicht vom Begleitchat). Fable fragt, ob die Programme der Gegenproben in einem eigenen Pull Request nachkommen sollen; Empfehlung des Begleitchats: ja.
- Verbrauch: zwei ChatGPT-Läufe im Abo, eine Fable-Sitzung (Claude Code), eine kurze numerische Prüfung des Begleitchats; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 14.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierundzwanzigster Teil: Rückmeldung der Gemini-App, Ziele von Dot, Fable-Auftrag Grundfragen

- #1183 (Fable-Gesamtlesung), #1184 und #1185 (Programme der Gegenproben) gemergt.
- Abgelegt: `erkundung/gemini-app-rueckmeldung-projektstand.md` mit der Rückmeldung der Gemini-App auf das Projektdokument und einem Zielvorschlag von Dot, beides mit Einordnung durch den Begleitchat. Im Projektdokument (Claude Docs, nicht im Repo) den fehlenden Block 9 auf 99 nachgetragen und einen Nachtrag zu ⟨4,2,m⟩ eingefügt.
- Auftrag abgelegt, noch nicht vergeben: `erkundung/auftrag-fable-grundfragen.md` (Leitfrage nach Dot: warum sich manche lokale Einsparungen wiederholen lassen; Zugänge proportionaler Aufpreis über jedem Körper, Kopplungsregel mit Hesse-Konfiguration als Kandidat, Verbindung beider Seiten).
- Hinweis: Für Yang + 1 bei allen m ≥ n ≥ 4 ist m = 5 das schwächste Glied (Prosa, Gegenlesung der Gesamtfassung durch ein Nicht-ChatGPT-Modell weiter offen).
- Verbrauch: keine Claude-Code-Sitzung des Begleitchats, keine Bridge-Anfrage; eine Anfrage in der Gemini-App durch Justus.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfundzwanzigster Teil: Gegenlesung n = 4 ab m = 10, Fable-Grundfragen, ChatGPT zu n = 6, vier Aufträge

- #1187 gemergt: Gegenlesung von `n2n/chatgpt-moonshot-n4-alle-m.md` durch Fable, ohne Reparatur; alles für n = 4 hängt an (I1), (P5) ohne Spielraum; nicht unabhängig (dieselbe Sitzung wie die Gesamtlesung).
- Fable-Grundfragen liegen als PR #1188 vor (noch nicht gemergt). Frage B (Hesse) dort nicht bearbeitet.
- Abgelegt: `erkundung/n2n/chatgpt-n6-steigung-ueber-jedem-koerper.md` (ChatGPT, Lesestand `0a97d5cd…`; kein universelles ε, neue Identitäten aus der zweiten Familie, Modell verletzt die gemischten Gleichungen für x₁ bis x₅) und `erkundung/begleitchat-lesenotiz-grundfragen.md` (Lesenotiz zu allen drei; Stichproben aus dem n = 6-Bericht nachgerechnet).
- Aufträge abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-chatgpt-zweite-familie.md`, `erkundung/n2n/auftrag-opus-polynommodell-abgleich.md`, `erkundung/auftrag-claudecode-hesse-superatom.md`, `erkundung/n2n/auftrag-opus-lean-n4.md`.
- Entwurf Stufe 17 ergänzt (Reihenfolge der Einträge, Bündel mit n = 4 als Option; Vorschlag an Justus). Hinweis von Justus: Auf n = 4 wird nicht wochenlang gewartet, etwas Zeit ist aber eingeplant. Palomar weiter ohne Reaktion.
- Verbrauch: ein ChatGPT-Lauf im Abo, Fable in Claude Code für die Gegenlesung und die Grundfragen; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechsundzwanzigster Teil: zweite Familie bei Grad 1, Auftrag Grad 2, Übergabe neu

- #1188 und #1189 gemergt.
- Abgelegt: `erkundung/n2n/chatgpt-zweite-familie.md` (ChatGPT, Lesestand `c82731a1…`): Fables Polynommodell bei Grad 1 ist eine echte Zerlegung mit allen vier Brent-Gleichungen (⟨3,2,3⟩ mit 15, ⟨4,2,4⟩ mit 26 Produkten, Profil (3, 6, 8, 1), δ = 0). Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-zweite-familie.md`; Prüfprogramm exakt nachgerechnet, die Formel gibt für n = 3 bis 6 die Hopcroft–Kerr-Längen.
- Auftrag abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-chatgpt-grad-zwei.md` (n = 4, Grad 2, m = 10, Länge 62).
- Übergabe des Begleitchats neu gefasst für einen Fensterwechsel; die bisherige Fassung unverändert unter `erkundung/archiv-uebergabe/begleitchat-uebergabe-bis-2026-12-15.md`.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine kurze numerische Prüfung des Begleitchats; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebenundzwanzigster Teil: Grad 2, Polynommodell-Abgleich, Lean n = 4 Etappe 1, Hesse-Superatom

- #1191, #1192 und #1193 gemergt.
- #1191 (Opus, `erkundung/n2n/opus-polynommodell-abgleich.md`, Programm `grundfragen-programme/rm_abgleich.py`): Das Polynommodell verletzt keinen Eingang der vier n2n-Texte (n = 4 mit D = 1 bis 4, n = 5 mit D = 1 und 2). Fables Ausnahme in (B8) ist zu eng: Fünf Eingänge (Lage der α_t über F_q, W mit Brent-Identität, (8) und (R), starke Normalisierung, z-Gestalt) sind am Modell nicht prüfbar; die fehlende Bedingung muss aus ihnen kommen. Für ⟨5,2,5⟩ sagt das Modell nichts (erst ab Länge 40).
- #1192 (Opus, `erkundung/n2n/lean/paket-n4/`): Etappe 1 der Lean-Fassung für n = 4, Quadrikenschluss (QS), (I1), (P7), (P_s) und (K5), ohne `sorry`, nur Standardaxiome; Actions grün für paket-n4, paket-quadrat und paket-rechteck. Gerechnet am generischen Punkt statt über K(z), wie bei Quadrat und Rechteck. Plan für weitere Etappen im Bericht.
- #1193 (Claude Code, `erkundung/steigung-fuenf/claudecode-hesse-superatom.md`, `versuche/V-H1-hesse-superatom-suche.md`): kein Baustein unter 54/11 auf Hesse. Im Koordinatenbild schließt Satz W aus; die Zufallssuche findet die bekannten Kerne nicht wieder, ihr Nichtfund zählt nicht. Lokal neu: der Vierfachstern (offen).
- Abgelegt: `erkundung/n2n/chatgpt-grad-zwei.md` (ChatGPT, Lesestand `1c22d317…`): Grad 2 weder gefunden noch ausgeschlossen. Mit konstanter Identifikation unmöglich; bei bewegter notwendige Bedingungen (Q4), (Q4+), (Vel), (Exact62) an Quartikbudget und Mischrang. Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md`; Gitterbeispiel und dim L exakt nachgerechnet, Äquivalenz (V) in §1 ohne Beweis.
- Landkarte (Stränge 1.4 und 5) und Übergabe nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, zwei Opus-Sitzungen und eine Claude-Code-Sitzung; eine kurze exakte Rechnung des Begleitchats; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtundzwanzigster Teil: Gegenlesung Grad 2, Auftrag vierte Gleichung

- #1194, #1195 und #1196 gemergt (Ablage Grad 2; Aufträge an Antigravity und an Claude Code für Lean n = 4 Etappe 2).
- Abgelegt: `erkundung/n2n/antigravity-gegenlesung-grad-zwei.md` (Gemini 4 Neon, Reasoning hoch, frische Sitzung, Lesestand `94f2cd53…`): §1 trägt mit Reparatur (Rückrichtung braucht Unendlichkeit von K(z), kubische Nichtverschwindung und Kernbedingung), §3.1 und §3.2 tragen. Nachtrag in `erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md`.
- Auftrag abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-chatgpt-grad-zwei-vierte-gleichung.md`.
- Hinweis von Justus: Antigravity-Aufträge verlangen künftig einen eigenen PR (Übergabe, Regeln).
- Landkarte (Strang 5) und Übergabe nachgeführt.
- Verbrauch: eine Antigravity-Sitzung; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunundzwanzigster Teil: maschinenlesbarer Projektstand

- #1197 gemergt.
- Neu: `erkundung/stand.yml` (Format Version 1, Erstbefüllung aus `STATUS.md`, Tabelle Hauptergebnisse, und `erkundung/LANDKARTE.md`): Ergebnisse mit Format, Wert, Körper, Marke und maßgeblicher Datei; Stränge; Beweiskette n = 4; laufende Aufträge; Palomar. Quelle für ein privates Dashboard von Justus. Die Datei setzt keinen Status; bei Abweichung gilt die Fundstelle.
- Entscheidung von Justus: Der Begleitchat pflegt `stand.yml` ab jetzt bei jeder Ablage mit; die Landkarte bleibt für Begründungen und Dateien (Übergabe, Regeln).
- Verbrauch: keine Fremdmodell-Anfrage, keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreißigster Teil: vierte Gleichung, Lean n = 4 Etappe 2, Prüf-Action

- #1198 gemergt. #1199 und #1200 offen, Actions grün.
- #1199 (Opus, `erkundung/n2n/lean/paket-n4/`, drei neue Dateien, Bericht `bericht-etappe-2.md`): Basiswahl mit festem x₀, U = Y/D, (S_t), (Zahl), Kopplung bis (P5) ohne `sorry`, nur Standardaxiome. Abgleich: Die Lean-Sätze gelten an der Normalform des generischen Punkts, nicht an der K(z)-Normalform der Prosa; das trägt, solange alle Etappen dort bleiben.
- #1200 (Claude Code): Schema `erkundung/stand.schema.json`, Prüfskript `erkundung/stand_check.py`, Workflow `stand-pruefen.yml`; liest nur. Auslegungen im PR-Text (Regel „geprüft nur mit `b`“ nur für Ergebnisse und Glieder; `gelesen_von` optional).
- Abgelegt: `erkundung/n2n/chatgpt-grad-zwei-vierte-gleichung.md` (ChatGPT, Lesestand `6374834e…`): weitere notwendige Bedingungen (E4), (RE4), (S4), (Z2), kein Ausschluss, Abbruch nach Teilfrage 1. Nachtrag in `erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md`.
- Auftrag abgelegt: `erkundung/n2n/auftrag-antigravity-gegenlesung-vierte-gleichung.md` (Antigravity schreibt und öffnet seinen PR selbst).
- `erkundung/stand.yml`, Landkarte (Strang 5) und Übergabe nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo, zwei Claude-Code-Sitzungen; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinunddreißigster Teil: Gegenlesung vierte Gleichung, Codex-Auftrag, Palomar-Vorrat, Dashboard

- #1199, #1200 und #1201 gemergt. #1202 offen (Antigravity, erstmals mit eigenem PR).
- #1202 (Gemini 4 Neon, `erkundung/n2n/antigravity-gegenlesung-vierte-gleichung.md`, Lesestand `c294ac58…`): §4 ((H4), (Sy4)) trägt, §5 ((Shift), (Span2), Wechsel zu J(w), Schnittdimension 18) trägt. Nachtrag in `erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md`.
- Aufträge abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-codex-astra-grad-zwei.md` (Codex mit Astra 6.3, medium; Vorschlag von Justus, weil das Projekt bei Grad 2 festhängt und Codex rechnen kann; keine Doppelbearbeitung durch Fable) und `erkundung/stufe16/auftrag-claudecode-yaml-variante-b.md` (berichtigte Palomar-YAML als Entwurfs-PR, für eine neue Einreichung oder eine neue Version; ändert mit Erlaubnis von Justus genau `lean/palomarPappus/formalization.yaml`).
- Palomar: Antrag für B-043 seit 13.12. ohne Reaktion; frühere Einträge hatten ihre ID am selben oder nächsten Tag. Justus fragt am Abend bei Palomar nach, wenn bis dahin nichts kommt; keine neue Einreichung, solange der alte Antrag nicht geklärt ist.
- Dashboard (privates Repo `n2m-dashboard`, PR #1 dort): vom Begleitchat gelesen; eine Korrektur am Absatz „Yang + 1“ der Erklärseite angefordert (Formel gilt nicht für n = 3).
- `erkundung/stand.yml`, Landkarte (Strang 5) und Übergabe nachgeführt.
- Verbrauch: eine Antigravity-Sitzung, eine Claude-Code-Sitzung im Dashboard-Repo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiunddreißigster Teil: Astra zu Grad 2, Palomar-Entwurf abgebrochen, Dashboard-PR geprüft

- Der zweite Begleitchat wurde geschlossen; die Ablagen führt wieder der erste.
- #1203 gemergt: `erkundung/n2n/grad-zwei-astra/bericht.md` (Astra 6.3 über Codex). Fables Polynommodell bei Grad 2 mit der generischen Identität (V) ist keine echte Zerlegung (Rangzuwachs höchstens 17 statt 18 bei ⟨3,2,6⟩, 39 statt 40 bei ⟨4,2,10⟩). Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-grad-zwei-astra.md`; Dimensionen und Schlusswiderspruch nachgerechnet, §§2 bis 5 nicht.
- Entwurfs-PR #1205 (Palomar-YAML für B-043) gelesen: Die YAML-Änderungen sind schlüssig; der Auftrag brach ab, weil 13 Lean-Dateien unter `erkundung/n2n/lean/` (`paket-n4`, `paket-rechteck`) mit einer Kommentarzeile statt mit `module` beginnen. Vom Begleitchat auf `main` bestätigt. Der Workflow `lean-project.yml` scheitert daran im Schritt der Palomar-Regeln; eine künftige Einreichung von `main` könnte an denselben Dateien scheitern. B-043 ist nicht betroffen (älterer Einreich-Commit). #1205 nicht mergen, bis die Dateien berichtigt sind.
- Dashboard-PR #1 im Repo `n2m-dashboard` vom Begleitchat gebaut (Typprüfung und Build ohne Fehler), `stand.yml` von `main` eingelesen (30 Ergebnisse). Hinweis an Justus: die workers.dev-Adresse ist bis zum Einrichten von Access öffentlich.
- Aufträge abgelegt: `erkundung/auftrag-claudecode-module-kopf.md`, `erkundung/n2n/auftrag-opus-gegenlesung-grad-zwei-astra.md`. Regel für künftige Lean-Aufträge: `module` in Zeile 1, der Kommentar dahinter.
- `stand.yml` nachgeführt (Grad 2, Aufträge); `erkundung/stand_check.py` ohne Befund.
- Verbrauch: keine Claude-Code-Sitzung des Begleitchats; ein Build im Arbeitsbereich; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiunddreißigster Teil: Gegenlesung Grad 2, Dots Vorschlag zu B2, zwei Aufträge

- #1206 (`module` als erste Zeile, aus dem zweiten Begleitchat) und #1207 gemergt; der Auftrag `erkundung/auftrag-claudecode-module-kopf.md` ist damit erledigt und wurde nicht vergeben. Palomar-Regel auf dem Stand von #1206 vom Begleitchat ausgeführt: 396 `.lean`-Dateien ohne Befund. #1205 auf den Stand von `main` gebracht und wieder als Entwurf markiert; der Lean-Lauf lief beim Schreiben noch.
- Gegenlesung des Astra-Berichts durch Opus liegt als #1208 vor (noch nicht gemergt): trägt, nur innerhalb des Modells. Nachtrag in `erkundung/n2n/begleitchat-lesenotiz-grad-zwei-astra.md`.
- Abgelegt: `erkundung/dot-vorschlag-425-b2.md` (Dot: Satz B2 für ⟨4,2,5⟩ über Minoren und ggT statt Transversalität; nicht nachgerechnet) mit Auftrag `erkundung/auftrag-opus-gegenlesung-425-b2-minoren.md`; `erkundung/n2n/auftrag-chatgpt-laenge-6m2-m10.md` (im Chat als Block weitergegeben).
- `stand.yml` nachgeführt; `erkundung/stand_check.py` ohne Befund. Landkarte Stränge 5 und 6 nachgeführt.
- Verbrauch: eine Opus-Sitzung (Gegenlesung); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierunddreißigster Teil: ⟨4,2,10⟩ bei Länge 62

- #1208 und #1209 gemergt.
- Abgelegt: `erkundung/n2n/chatgpt-laenge-6m2-m10.md` (ChatGPT, Lesestand `62eda920…`) mit Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-laenge62.md`. Kein R ≥ 63. Brücke: Echte Zerlegungen der Länge 62 mit innerem Rückkehrkern D₀ ≠ 0 erfüllen die generische Identität (V) und fallen mit Astras Argument; daraus h ≤ 30 − 4s. Profilfilter 261 → 238 (Zählcode vom Begleitchat ausgeführt); Zweig D₀ = 0 offen.
- `stand.yml` und Landkarte (Strang 5) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- #1205: Lean-Lauf nach dem Update noch nicht fertig.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfunddreißigster Teil: B2 gegengelesen, drei Lean-Aufträge

- #1210 und #1211 gemergt. #1205 (berichtigte Palomar-YAML) nach dem Update auf `main`: Lean-Lauf grün (49498176250); bleibt Entwurf und Vorrat.
- Gegenlesung von Dots Minorenargument für B2 durch Opus (#1211): trägt mit Reparatur. Lesenotiz `erkundung/begleitchat-lesenotiz-425-b2.md`.
- Aufträge abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-opus-lean-425-b2.md` (Lean B2 als geschlossene algebraische Aussage), `erkundung/n2n/auftrag-opus-bestandsaufnahme-lean-425.md` (Plan für ⟨4,2,5⟩ ≥ 32 in Lean, Satz Z, Satz A, R3), `erkundung/n2n/auftrag-opus-lean-n4-etappe3.md` (Matrixbüschel, δ ≤ 1). Alle mit der Regel „`module` in Zeile 1“.
- Zweck: Grundlage für die Entscheidung, ob das Bündel „Yang + 1 für alle m ≥ n ≥ 4“ in absehbarer Zeit in Lean möglich ist.
- `stand.yml` und Landkarte (Strang 6) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: eine Opus-Sitzung (Gegenlesung); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechsunddreißigster Teil: Etappe 3 n = 4, Bestandsaufnahme ⟨4,2,5⟩, vier Aufträge

- #1212 gemergt. #1213 (Lean n = 4, Etappe 3: (MP), (MPmix), (Def), (BS), δ ≤ 2, δ ≤ 1; Actions grün) und #1214 (Bestandsaufnahme ⟨4,2,5⟩ in Lean) liegen vor. Nachtrag in `erkundung/begleitchat-lesenotiz-425-b2.md`; Argument Q1 vom Begleitchat von Hand nachgerechnet.
- Aufträge abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-chatgpt-gegenlesung-q1-425.md`, `erkundung/n2n/auftrag-opus-lean-n4-etappe4.md`, `erkundung/n2n/auftrag-opus-lean-n4-etappe5.md` ((Qmin) zuerst, für beide Pakete), `erkundung/n2n/auftrag-opus-lean-425-bilinear.md` (größtes Risiko zuerst).
- `stand.yml` und Landkarte (Strang 6) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: zwei Opus-Sitzungen (Etappe 3, Bestandsaufnahme); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebenunddreißigster Teil: Q1 gegengelesen, Auftrag E1 für ⟨4,2,5⟩

- #1213, #1214 und #1215 gemergt.
- Abgelegt: `erkundung/n2n/chatgpt-gegenlesung-q1-425.md` (ChatGPT, Lesestand `3d71c1be…`): Q1 trägt, Satz B ist für ⟨4,2,5⟩ entbehrlich. Nachtrag in `erkundung/begleitchat-lesenotiz-425-b2.md`.
- Auftrag abgelegt, noch nicht vergeben: `erkundung/n2n/auftrag-opus-lean-425-e1.md` (Gerüst; Start erst, wenn (Qmin) aus der n = 4-Etappe 5 auf `main` liegt).
- `stand.yml` und Landkarte (Strang 6) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtunddreißigster Teil: ⟨4,2,m⟩ ab m = 10 in Lean, bilineare Schranke, B2

- #1216, #1217 und #1219 gemergt.
- #1219 (Opus, Lean n = 4, Etappe 4): `n4_rank_ge`, 6m + 2 ≤ R_K(⟨4,2,m⟩) für jeden Körper und m ≥ 10, in `erkundung/n2n/lean/paket-n4/` (N4Relation, N4Large), ohne `sorry`, nur Standardaxiome; benutzt Yangs Satz 2 nicht. Lean in der Erkundung, nicht geprüft.
- #1217 (Opus, ⟨4,2,5⟩ Etappe E6): bilineare Schranke über algebraisch abgeschlossenem Körper (dim U + 2 ≤ dim V + dim W) in `erkundung/n2n/lean/paket-425/Bilinear425.lean`, 359 Zeilen, Segre-Ring, Höhensatz, Nullstellensatz; Zählfehler in der Kette der Bestandsaufnahme gefunden (ohne Folgen).
- #1218 (Opus, B2 in Lean) hätte nach #1217 an Bauliste und Workflow kollidiert. Vom Begleitchat als #1220 neu aufgesetzt: Lean-Dateien und Bericht byte-gleich übernommen, Bauliste zusammengeführt. #1218 kann ungemergt geschlossen werden.
- `stand.yml` (Ergebnis n = 4 ab 10, Kettenglieder, Aufträge) und Landkarte (Stränge 5, 6) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: drei Opus-Sitzungen; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneununddreißigster Teil: A₁₀ und ⟨4,2,10⟩ mit den neuen Werkzeugen, n = 4 ab m = 6 in Lean

- #1220 und #1221 gemergt, #1218 ungemergt geschlossen (ersetzt durch #1220). #1222 (Lean n = 4, Etappe 5: m = 6 bis 9, (Qmin) auch für m = 5; mit Etappe 4 der Satz `n4_rank_ge_six`, 6m + 2 ≤ R_K(⟨4,2,m⟩) für alle m ≥ 6) liegt vor, Actions grün.
- Abgelegt (ChatGPT, Lesestand `82d2ea04…`): `erkundung/char2-allgemein/chatgpt-a10-neue-werkzeuge.md` (kein Ausschluss, Übersetzung in die Kernbuchführung), `erkundung/char2-allgemein/chatgpt-a10-defekttraeger.md` (Teilausschluss im Chart F: nichtinzidente Träger mindestens fünf Punkte), `erkundung/n2n/chatgpt-moonshot-4210.md` (kein Ausschluss; Dualspalt ≤ Yang-Schlupf, (DS); Obergrenze 64 bei 2 ≠ 0). Lesenotiz `erkundung/begleitchat-lesenotiz-a10-4210.md`; (KW), (AK), (DS) und der Zählcode vom Begleitchat nachgerechnet.
- Aufträge abgelegt: die beiden im Chat weitergegebenen ChatGPT-Aufträge zur Ablage; neu `erkundung/n2n/auftrag-opus-gegenlesung-ds.md`, `erkundung/char2-allgemein/auftrag-opus-gegenlesung-a10-defekttraeger.md`, `erkundung/n2n/auftrag-chatgpt-4210-gesaettigt.md`.
- `stand.yml` nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: drei ChatGPT-Läufe im Abo, eine Opus-Sitzung (Etappe 5); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierzigster Teil: n = 4 ab m = 6 in Lean, Gerüst ⟨4,2,5⟩, zwei Gegenlesungen, vier Lean-Aufträge

- #1222, #1223, #1224, #1225, #1226 gemergt.
- #1222: `n4_rank_ge_six`, 6m + 2 ≤ R_K(⟨4,2,m⟩) für jeden Körper und alle m ≥ 6, in Lean (Erkundung, nicht geprüft). #1224 (E1): Gerüst für ⟨4,2,5⟩ ≥ 32, Endsatz `n425_rank_ge` mit den Hypothesen `SatzA425`, `SatzC425`; Q1 in Lean.
- #1226 (Opus): (KW), (AK), (DS), (SB) und (ZS) aus dem Moonshot ⟨4,2,10⟩ tragen, für jede Länge 6m + e. #1225 (Opus): alle Ausschlüsse aus „A₁₀, Defektträger“ tragen.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-lean-425-e3.md` und `-e5.md` (sofort), `-e2.md` und `-e4.md` (nach E3), `erkundung/n2n/auftrag-chatgpt-moonshot-steigung-n4.md` (im Chat weitergegeben).
- `stand.yml` und Landkarte (Stränge 5, 6) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: drei Opus-Sitzungen (E1, zwei Gegenlesungen); keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinundvierzigster Teil: ⟨4,2,10⟩, gesättigte Profile bei Länge 62

- #1227 gemergt.
- Abgelegt: `erkundung/n2n/chatgpt-4210-gesaettigt.md` (ChatGPT, Lesestand `49c7ea5e…`): alle 139 Profile mit Yang-Schlupf 0 bei ⟨4,2,10⟩, Länge 62, über jedem Körper ausgeschlossen; 99 Profile (Schlupf 1 und 2) offen, kein R ≥ 63. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`; Sättigung, (KON), §2.4 und der Zählcode vom Begleitchat nachgerechnet.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4210-gesaettigt.md`, `erkundung/n2n/auftrag-chatgpt-4210-schlupf-eins.md`.
- `stand.yml` und Landkarte (Strang 5) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiundvierzigster Teil: Moonshot Steigung ⟨4,2,m⟩, Werkzeugregister, Erkundung kleinste Dimension 3

- #1228 gemergt.
- Abgelegt: `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` (ChatGPT, Lesestand `b5822b51…`): keine unbedingte Steigung über 6; bedingt (ZW), (STAB), (AS) in jeder Charakteristik mit (K1), Bedingung aus der vierten Gleichung, lokales Modell als Prüfstein. Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-steigung-n4.md`; Rechnungen vom Begleitchat nachgerechnet.
- Neu: `erkundung/werkzeugregister.md` (Übertragbarkeit von Werkzeugen zwischen Formaten, geführt vom Begleitchat), auf Wunsch von Justus.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-steigung-n4.md`, `erkundung/auftrag-fable-innere-dimension-drei.md`.
- `stand.yml` und Landkarte (Strang 5, „Wo sonst nachsehen“) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiundvierzigster Teil: Schlupf eins bei ⟨4,2,10⟩, kleinste Dimension 3, Lean E3 und E5

- #1229, #1230, #1231, #1232 gemergt. #1233 (Lean E3) wegen eines Konflikts in der Bauliste durch #1235 ersetzt (Dateien zeichengleich, Blöcke E5 und E3 untereinander) und geschlossen.
- Abgelegt: `erkundung/n2n/chatgpt-4210-schlupf-eins.md` (ChatGPT, Lesestand `75bf4720…`): 73 der 75 Profile mit Schlupf 1 ausgeschlossen, zwei offen; Profilfilter vom Begleitchat nachgefahren. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md` (auch zur Gegenlesung #1229).
- Abgelegt: `erkundung/gemini-app-uebertragbarkeit.md` (Gemini-App, unverändert); Lesenotiz `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md` zu Fable (#1234) und Gemini, mit Abruf der Eintragsseite Zenodo 24732045.
- Werkzeugregister: Abschnitt B aus Fables Tabelle gefüllt, Abschnitt A nachgeführt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4210-schlupf-eins.md`, `erkundung/n2n/auftrag-chatgpt-4210-rho7.md`, `erkundung/auftrag-opus-gegenlesung-innere-dimension-drei.md`.
- Übergabe: Werkzeuge nach `erkundung/begleitchat-werkzeuge.md` ausgelagert, Abschnitt „Neuester Stand“ für einen Fensterwechsel neu gefasst.
- `stand.yml` und Landkarte (Stränge 5, 6, „Wo sonst nachsehen“) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Antwort der Gemini-App; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierundvierzigster Teil: Lesenotiz Stapleton (Zenodo 24732045)

- #1234, #1235, #1236 gemergt.
- Neu: `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`. Papier und drei Lean-Dateien (von Justus übergeben, nicht im Repo) gelesen; Schlussidentitäten nachgerechnet; kein Fehler gefunden, nicht gebaut (`Defs.lean`, `Main.lean` fehlen). ⟨n,2,m⟩ nicht berührt; Lemma 12 für n = 3 charakteristikfrei.
- Werkzeugregister (Abschnitt B) um eine Zeile ergänzt; Hinweis im Auftrag `erkundung/auftrag-opus-gegenlesung-innere-dimension-drei.md` ergänzt; Landkarte („Wo sonst nachsehen“) nachgeführt.
- Verbrauch: keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfundvierzigster Teil: Schlupf eins geschlossen, drei Aufträge

- Rückläufer (offen zum Merge): #1237 (Opus, Gegenlesung kleinste Dimension 3: Punkte 3 bis 6 tragen), #1238 (Opus, Gegenlesung Schlupf eins: trägt), #1240 (Lean E4, Satz A, Build grün).
- Abgelegt: `erkundung/n2n/chatgpt-4210-rho7.md` (ChatGPT, Lesestand `6119200d…`): die zwei letzten Profile mit Schlupf 1 ausgeschlossen. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`; Dimensionsschranken vom Begleitchat nachgerechnet.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4210-rho7.md`, `erkundung/n2n/auftrag-chatgpt-4210-schlupf-zwei.md`, `erkundung/auftrag-chatgpt-dimension-drei-h.md`.
- `stand.yml`, Landkarte (Stränge 5, 6, „Wo sonst nachsehen“) und Werkzeugregister nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechsundvierzigster Teil: ⟨4,2,5⟩ in Lean, Schlupf eins gegengelesen, Ende des Strangs kleinste Dimension 3

- #1237 bis #1243 gemergt (ohne #1239 und #1241, die schon zuvor), darunter #1242: Lean E2 (Satz C) und der Endsatz `n425_rank_ge_final` (32 ≤ R_K(⟨4,2,5⟩) über jedem Körper, ohne Hypothese).
- Rückläufer: #1244 (Opus, Gegenlesung der zwei letzten Profile mit Schlupf eins: trägt). Damit sind bei ⟨4,2,10⟩, Länge 62, alle Profile mit Schlupf 0 und 1 von Opus gegengelesen ausgeschlossen; 24 mit Schlupf 2 offen.
- Abgelegt: `erkundung/chatgpt-dimension-drei-h.md` (ChatGPT, Lesestand `fe875779…`): (H) offen; Zeilenraumbarriere (Z); Prüfprogramm vom Begleitchat nachgefahren. Nachtrag in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`: Strang nach Abbruchregel beendet.
- Landkarte und `stand.yml`: Rechteck als Lean in der Erkundung (#1159) nachgetragen (stand dort noch als „nicht beauftragt“); ⟨4,2,5⟩ als Lean ohne Hypothese.
- Auftrag abgelegt: `erkundung/n2n/auftrag-opus-lean-buendel-yang-plus-eins.md`.
- Werkzeugregister nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebenundvierzigster Teil: Schlupf zwei, Bündelsatz Yang + 1 in Lean

- #1244, #1245 gemergt. Rückläufer: #1246 (Opus, Bündelsatz `yang_plus_one_all` für alle 4 ≤ n ≤ m, ohne `sorry`, über die vorhandene Brücke `tensorRank_eq_yangBounds`; Build lief beim Ablegen noch).
- Abgelegt: `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` (ChatGPT, Lesestand `fe875779…`): 10 von 24 Profilen mit Schlupf 2 ausgeschlossen, 14 offen. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`; Zahlenfilter nachgefahren.
- Auftrag abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4210-schlupf-zwei.md`.
- Kleinste Dimension 3: Justus schaut die Frage in einem einzelnen ChatGPT-Chat weiter an; Meldung bei einem substantiellen Fund.
- `stand.yml` (neuer Eintrag Bündelsatz), Landkarte und Werkzeugregister nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtundvierzigster Teil: Aussagen-Abgleich Bündelsatz, drei Aufträge

- #1248 gemergt: Aufträge `erkundung/n2n/auftrag-chatgpt-aussagenabgleich-buendel.md`, `erkundung/n2n/auftrag-chatgpt-4210-rest14.md` (Start nach der Opus-Gegenlesung Schlupf zwei), `erkundung/n2n/auftrag-codex-astra-buendel.md`.
- Abgelegt: `erkundung/n2n/chatgpt-aussagenabgleich-buendel.md` (ChatGPT, Lesestand PR-Kopf `17f72f20…` von #1248, weil der Auftrag beim Abruf noch nicht auf `main` lag; geprüfte Dateien laut Bericht zeichengleich mit `main` `57f7b45d…`). Ergebnis: Definitionsblock und Satzköpfe zeichengleich, keine leere Lesart, der Satz ist genau Yangs Satz 2 plus eins in dessen ganzem Bereich 4 ≤ n ≤ m. Vorschlag einer symmetrischen Fassung für m < n mit min und max. Die Rechnung (n − m Unterschied, Beispiel (5,4): 32) vom Begleitchat nachgerechnet.
- `stand.yml`, Landkarte (Strang 5) nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunundvierzigster Teil: Codex zum Bündelsatz, Gegenlesung Schlupf zwei, drei Aufträge, Stufe-17-Ergänzung

- #1249 (Codex/Astra) und #1250 gemergt. Codex: `yang_plus_one_symmetric` für alle n, m ≥ 4 in Lean über das vorhandene Transpositionslemma; Tabelle exakter Fälle bis 16: ⟨4,2,4⟩ = 26 (alle Körper), ⟨4,2,5⟩ = 32 bei Charakteristik ≠ 2; Schwelle 4 nötig (`erkundung/n2n/codex-astra-buendel.md`).
- Rückläufer: #1251 (Opus, Gegenlesung Schlupf zwei): trägt; Hinweis, dass die Restliste von 14 am nicht gegengelesenen 238er-Filter hängt (ohne Filter 42).
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-lean-425-obergrenze.md`, `erkundung/n2n/auftrag-antigravity-gegenlesung-profilfilter.md`, `erkundung/n2n/auftrag-antigravity-abgleich-buendel.md`.
- `erkundung/stufe17-protokollentwurf.md`: Ergänzung (Ziel B auf n ≥ 4 mit den Bündelsätzen, optional B′ = ⟨4,2,5⟩ = 32 bei 2 ≠ 0, beide Ziele parallel vorbereiten, Reihenfolge entscheidet Justus). Zustimmung offen.
- `stand.yml`, Landkarte nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein Codex-Lauf; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfzigster Teil: ⟨3,3,m⟩ über endlichen Körpern, Literaturwache Dot

- #1251, #1252 gemergt.
- Abgelegt: `erkundung/chatgpt-dimension-drei-gesamtbericht.md` (ChatGPT, Justus' eigenes Fenster nach dem Ende des Strangs): Satz F, R_{𝔽_q}(⟨3,3,m⟩) ≥ ⌈(6 + 3/(8L_q − 11))m⌉, über 𝔽₂ Steigung 2097/349; bedingte Steigungen bei Δ = 0 und b beweglichen Klassen. Nachtrag in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`; Arithmetik von Satz F nachgerechnet.
- Abgelegt: `erkundung/literatur/dot-literaturwache-2026-12-15.md` (Dot): Peng–Wu benutzen B-034 in einem Beweis zu ⟨3,4,4⟩; Leaps führt ⟨2,4,5⟩ über ℂ noch mit 31 bis 32; Lille ⟨2,3,16⟩ noch 80; kein direkter Konkurrent für Yang + 1.
- Auftrag abgelegt: `erkundung/auftrag-opus-gegenlesung-dimension-drei-satz-f.md`.
- `stand.yml`, Landkarte, Werkzeugregister nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Fenster von Justus (mehrere Läufe), eine Literaturwache von Dot; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinundfünfzigster Teil: ⟨4,2,5⟩ = 32 bei 2 ≠ 0 in Lean, sechs Restprofile, fünf Aufträge

- #1253 (Antigravity, zweiter Aussagen-Abgleich Yang + 1: bestanden) und #1254 gemergt.
- Rückläufer: #1255 (Opus, Obergrenze ⟨4,2,5⟩ ≤ 32 bei 2 ≠ 0 in Lean, AlphaEvolve-Verfahren aus `google-deepmind/alphaevolve_results`, Apache 2.0/CC BY 4.0; Build grün; `rank_four_two_five_eq_32`). Die nach 11.3 nötige Zeile in `lit/LIZENZEN.md` fehlt; der Begleitchat ändert `lit/` nicht. #1256 (Antigravity, Profilfilter: Bedingung 2 trägt, 1 und 3 Herkunft offen).
- Abgelegt: `erkundung/n2n/chatgpt-4210-rest14.md` (ChatGPT): 8 von 14 Profilen ausgeschlossen, 6 offen. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4210-rest14.md`, `erkundung/n2n/auftrag-chatgpt-4210-rest6-kopplung.md`, `erkundung/n2n/auftrag-chatgpt-425-char2.md`, `erkundung/n2n/auftrag-antigravity-profilfilter-bed13.md`, `erkundung/auftrag-fable-bruecke-schnitte.md`.
- `stand.yml`, Landkarte nachgeführt; `erkundung/stand_check.py` ohne Befund.
- Verbrauch: ein ChatGPT-Lauf im Abo, zwei Antigravity-Läufe, eine Literaturwache von Dot; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiundfünfzigster Teil: Lizenzzeile AlphaEvolve, Literaturwache Satz F

- #1255 und #1256 gemergt.
- `lit/LIZENZEN.md`: zwei Zeilen nach Protokoll 11.3 ergänzt, für `google-deepmind/alphaevolve_results` (Apache 2.0 / CC BY 4.0, übernommen nur `decomposition_245` als `scheme-2x4x5-r32.json`) und für den Lille-Katalog (keine Lizenz, nicht kopiert). Angaben aus dem Bericht zu #1255 §3. Der Begleitchat ändert `lit/` sonst nicht; diese Ausnahme hat Justus am 15.12. ausdrücklich freigegeben. Die Literaturwachen und Lesungen unter `lit/` bleiben unberührt.
- Auftrag abgelegt: `erkundung/auftrag-chatgpt-literaturwache-satz-f.md` (normaler ChatGPT-Chat).
- `erkundung/stand_check.py` ohne Befund. Verbrauch: keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/` und `verfahren/`, README; unter `lit/` nur die Tabelle in `LIZENZEN.md`.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiundfünfzigster Teil: Satz F gegengelesen, Filter vollständig, ⟨4,2,5⟩ in Charakteristik 2

- #1257, #1258, #1259 gemergt. #1260 (Antigravity, Filterbedingungen 1 und 3: tragen) zurück.
- Abgelegt: `erkundung/n2n/chatgpt-425-char2.md` (ChatGPT, Moonshot Charakteristik 2): R ≥ 33 in Charakteristik 2 offen. Für das AlphaEvolve-Verfahren ist tr(M₂M₅) = 1/2 eine Invariante seiner Bahn, also hat keine Zerlegung dieser Bahn eine Reduktion nach Charakteristik 2. Vom Begleitchat nachgerechnet: M₂, M₅, Spur 1/2, Verfahrensidentität an drei Zufallspunkten; 16 der 496 Paare haben eine 2-adisch nichtganze gemischte Spur. Nicht nachgerechnet: die Profilliste bei Länge 32 (§2), (D32). Strang geparkt.
- Satz F (⟨3,3,m⟩ über 𝔽_q) nach #1257 als gegengelesen eingetragen: `stand.yml` (neuer Eintrag `satz-f-333`), Landkarte, Werkzeugregister, Nachtrag in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`.
- 238er-Filter nach #1256 und #1260 vollständig gegengelesen; Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: ein ChatGPT-Lauf im Abo, ein Antigravity-Lauf; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierundfünfzigster Teil: 14 → 6 gegengelesen, Literaturwache Satz F, Strang geparkt

- #1260 und #1262 gemergt. #1261 (Opus, Gegenlesung 14 → 6: trägt) zurück.
- Abgelegt: `erkundung/literatur/chatgpt-literaturwache-satz-f.md` (ChatGPT). Kein früherer Fund mit Steigung über 6 bei ⟨3,3,m⟩; Nazarov 2023 nicht im Volltext geprüft. Der Begleitchat hat eine Suche ergänzt: Nazarovs Schranke verbessert nach einer frei zugänglichen Zusammenfassung die bekannte Schranke für großes m bei festen Formaten, ihre Formel blieb unzugänglich. Nachtrag in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`.
- Strang ⟨3,3,m⟩ / Satz F auf Entscheidung von Justus geparkt bis zu einer neuen Idee.
- Länge 62 bei ⟨4,2,10⟩: alle 232 Ausschlüsse gegengelesen, 6 offen. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- `stand.yml`, Landkarte nachgeführt; `erkundung/stand_check.py` ohne Befund. Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfundfünfzigster Teil: Nazarov 2023 gelesen

- Justus hat das russische Original von Nazarov 2023 beschafft. Der Begleitchat hat es vollständig gelesen und eine Lesung abgelegt: `erkundung/literatur/begleitchat-lesung-nazarov-2023.md`. Das PDF liegt wegen des Urheberrechts nicht im Repo.
- Ergebnis: Die Schranke lautet (n + s − 1)(1 + 1/(f(K,n,s) − 1))m. Exakt eingesetzt ergibt sie bei ⟨3,3,m⟩ über 𝔽₂ 245/44 und bei ⟨n,2,m⟩ (n + 1)(1 + 1/K^n). Beides liegt unter 6 bzw. unter n + 2. Der Vorbehalt der Literaturwache zu Satz F entfällt.
- `stand.yml`, Landkarte, Lesenotiz nachgeführt; `erkundung/stand_check.py` ohne Befund. Verbrauch: keine Fremdmodell-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechsundfünfzigster Teil: die letzten sechs Profile bei ⟨4,2,10⟩, zwei Aufträge

- #1261, #1263, #1264 gemergt.
- Abgelegt: `erkundung/n2n/chatgpt-4210-rest6-kopplung.md` (ChatGPT, Kopplung nach Peng–Wu). Alle sechs Restprofile bei Länge 62 sind danach ausgeschlossen. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md` mit dem, was der Begleitchat nachgerechnet hat.
- `stand.yml`: neuer Eintrag `n4210-63` (R ≥ 63, Marke nur Prosa, Bedingungen im Hinweis). Landkarte nachgeführt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4210-rest6.md`, `erkundung/n2n/auftrag-opus-kette-4210-63.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebenundfünfzigster Teil: letzte sechs gegengelesen, Brückenfrage, Auftrag Astra

- #1265 gemergt. Zurück: #1266 (Fable, Brückenfrage, mit Programmen) und #1267 (Opus, Gegenlesung der sechs Restprofile: trägt).
- Länge 62 bei ⟨4,2,10⟩: Alle 238 Profile sind gegengelesen ausgeschlossen. R ≥ 63 bleibt in `stand.yml` „nur Prosa“, bis die Kettenprüfung zurück ist. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- Brückenfrage: (BR) ist gleichwertig zur Steigung, geparkt. Nachtrag in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`, Landkarte.
- Auftrag abgelegt: `erkundung/n2n/auftrag-codex-astra-gegenlesung-4210-rest6.md` (unabhängige Lesung durch ein Nicht-Claude-Modell).
- `erkundung/stand_check.py` ohne Befund. Verbrauch: kein Fremdmodell durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtundfünfzigster Teil: Kette zu R(⟨4,2,10⟩) ≥ 63 geschlossen, Auftrag Astra Brücke

- #1266, #1267, #1268 gemergt. Zurück: #1269 (Opus, Kettenprüfung): Die Kette schließt, die ungelesenen Filterglieder in Länge 62 §2 sind gegengelesen.
- `stand.yml`: `n4210-63` jetzt mit Marke gegengelesen (Opus #1267, #1269); Hinweis auf fehlende Leser außerhalb von ChatGPT und Claude. Landkarte: Satz zu (Vel) und Lemma 1 korrigiert. Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- Der Astra-Auftrag zu den sechs Restprofilen läuft mit Denkstufe medium statt hoch.
- Auftrag abgelegt: `erkundung/auftrag-codex-astra-bruecke.md` (offene Erkundung auf #1266, auf Wunsch von Justus).
- `erkundung/stand_check.py` ohne Befund. Verbrauch: kein Fremdmodell durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunundfünfzigster Teil: Astra liest die Kernschritte des Schlussglieds

- #1269 und #1270 gemergt. Zurück: #1271 (Codex, Astra 6.3 medium, unabhängige Lesung): (DM), (PW*)/(E0)/(E1), (K7) tragen.
- `stand.yml` (`n4210-63`: Astra unter gelesen_von), Landkarte, Nachtrag in `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: kein Fremdmodell durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechzigster Teil: Aufträge Antigravity (Kette) und ChatGPT (Länge 63)

- #1271 und #1272 gemergt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-antigravity-kette-4210.md`, neun Teile für die Glieder G7, G8 und G15–G21, die bisher nur ChatGPT und Claude gelesen haben. Antigravity darf keine Opus-, Astra- oder Begleitchat-Lesung lesen. Dazu `erkundung/n2n/auftrag-chatgpt-4210-laenge63.md`: ein explorativer Moonshot, ob die Werkzeuge auch Länge 63 tragen. Die Obergrenze 64 ist ⟨4,2,5⟩ ⊕ ⟨4,2,5⟩; R = 64 hieße Additivität.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: kein Fremdmodell durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinundsechzigster Teil: Astra-Brücke, Gegenlesung beauftragt

- #1273 gemergt. Zurück: #1274 (Codex, Astra 6.3 medium, offene Erkundung auf Fables Brückenbericht): (ZW) verschärft zu 2m ≤ 31e + 12b₂, abgeschwächte Brücke mit δ′ < 1/6, Kalibrierung ⟨2,2,m⟩.
- Nachtrag in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`, Landkarte, `stand.yml`.
- Auftrag abgelegt: `erkundung/auftrag-opus-gegenlesung-astra-bruecke.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: kein Fremdmodell durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiundsechzigster Teil: Antigravity-Kettenlesung in zwei Läufen

- Auf Wunsch von Justus: `erkundung/n2n/auftrag-antigravity-kette-4210.md` läuft in zwei Läufen statt neun (Lauf A: Teile 1–4, Lauf B: Teile 5–9). Weiter eine Ergebnisdatei je Teil, aber ein Pull Request je Lauf.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiundsechzigster Teil: Kette von Antigravity gelesen, Länge 63, zwei Aufträge

- #1276 gemergt. Zurück: #1277 (Opus, Gegenlesung Astra-Brücke: trägt; abgeschwächte Brücke gleichwertig zur Steigung), #1278 und #1279 (Antigravity, Kettenlesung: alle neun Teile tragen).
- Abgelegt: `erkundung/n2n/chatgpt-4210-laenge63.md` (ChatGPT, Moonshot Länge 63). Zählprogramm vom Begleitchat neu gelaufen, gleiche Ausgabe.
- Korrigiert: Der Nachtrag von 17:10 in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md` hatte die abgeschwächte Brücke als Relativierung von Fables Befund dargestellt. Das stimmt nicht; die Korrektur steht als neuer Nachtrag dort und in der Landkarte.
- `stand.yml`: `n4210-63` mit Antigravity unter gelesen_von.
- Aufträge abgelegt: `erkundung/n2n/auftrag-chatgpt-4210-laenge63-schlupf0.md`, `erkundung/n2n/auftrag-codex-astra-laenge63-filter.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: kein Fremdmodell durch den Begleitchat.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierundsechzigster Teil: Filterprüfung Länge 63 an Opus statt Astra

- #1280 gemergt. Auf Wunsch von Justus geht die Prüfung des Filters bei Länge 63 an Opus statt an Astra; Astra bleibt für neue Ansätze. Die Auftragsdatei heißt jetzt `erkundung/n2n/auftrag-opus-laenge63-filter.md`, der Inhalt ist bis auf Adressat und Dateinamen gleich.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfundsechzigster Teil: Strang 7 (⟨5,2,5⟩) wieder aufgenommen

- Justus fragte, welcher Strang am meisten zu Unrecht vernachlässigt ist. Der Begleitchat schlägt Strang 7 vor: ⟨5,2,5⟩ bei Länge 38, R ≥ 39 wäre Yang + 2. Der Strang war geparkt, weil ein Werkzeug aus der Produktform fehlte. Bei ⟨4,2,10⟩ ist genau dieses Werkzeug inzwischen gebaut und gegengelesen.
- Auftrag abgelegt: `erkundung/n2n/auftrag-chatgpt-525-werkzeuge.md`. `stand.yml` und Landkarte nachgeführt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechsundsechzigster Teil: ⟨5,2,5⟩ 47 → 19, Länge 63 geprüft und pausiert

- #1282 gemergt. Zurück: #1283 (Opus, Filterprüfung Länge 63: Zählung bestätigt, Übertragung trägt, nicht zu scharf; KT bei δ = 3, 4 offen).
- Abgelegt: `erkundung/n2n/chatgpt-525-werkzeuge.md` (47 → 19) und `erkundung/n2n/chatgpt-4210-laenge63-schlupf0.md` (25 → 15). Beide Zählprogramme und `filter63.py` hat der Begleitchat neu laufen lassen, die Ausgaben sind gleich. Nachträge in `erkundung/n2n/begleitchat-lesenotiz-525.md` und `erkundung/begleitchat-lesenotiz-a10-4210.md`.
- Korrigiert: K63 streicht Zustände, keine ganzen Profile (Landkarte, `stand.yml`).
- Länge 63 pausiert. Strang 7 (⟨5,2,5⟩) hat Vorrang.
- Auftrag abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-525-werkzeuge.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: zwei ChatGPT-Läufe im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebenundsechzigster Teil: Familie ⟨4,2,m⟩ und Yangs Lemmata

- #1283 und #1284 gemergt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-familie-4m-yang2.md`. Das ist eine Bestandsaufnahme, ob die Methode von m = 10 eine Familie R(⟨4,2,m⟩) ≥ 6m + 3 trägt: m-Abhängigkeit der Glieder, Filter für m = 6–14, Obergrenzen. Dazu `erkundung/n2n/auftrag-antigravity-yang-lemmata-10-11.md` für die bisher ungelesene Herkunft von (3)/(11) der Produktvariante.
- `erkundung/stand_check.py` ohne Befund.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtundsechzigster Teil: ⟨5,2,5⟩ 47 → 19 gegengelesen, zwei Aufträge

- #1285 gemergt. Zurück: #1286 (Opus, Gegenlesung ⟨5,2,5⟩: trägt, Restliste 19 bestätigt).
- Nachtrag in `erkundung/n2n/begleitchat-lesenotiz-525.md`, Landkarte, `stand.yml`.
- Aufträge abgelegt: `erkundung/n2n/auftrag-chatgpt-525-rest-v.md` (8 V-Profile), `erkundung/n2n/auftrag-chatgpt-525-rest-t.md` (11 T-Profile).
- `erkundung/stand_check.py` ohne Befund.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunundsechzigster Teil: ⟨5,2,5⟩ 19 → 10, Familie ⟨4,2,m⟩, Yangs Lemmata, ⟨4,4,3⟩

- #1287 gemergt. Zurück: #1288 (Antigravity, Yangs Lemmata 10 und 11: tragen) und #1289 (Opus, Familie ⟨4,2,m⟩: übertragbare Tests schließen ab m = 16, gerechnet bis 200).
- Abgelegt: `erkundung/n2n/chatgpt-525-rest-t.md` und `erkundung/n2n/chatgpt-525-rest-v.md` (zusammen 19 → 10); `erkundung/format-443/chatgpt-moonshot-443.md` und `-443-ii.md` (ChatGPT, von Justus gestartet: R(⟨4,4,3⟩) ≥ 32 über jedem Körper) samt Lesenotiz `erkundung/format-443/begleitchat-lesenotiz-443.md`. Der Wert 32 über jedem Körper ist schon bekannt (Peng–Wu, Theorem th:main, 9.12.2026); ein Neubeweis wäre unabhängig, aber nicht neu.
- Beide 525-Zählprogramme hat der Begleitchat neu laufen lassen, die Ausgaben sind gleich.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-525-rest-tv.md`, `erkundung/n2n/auftrag-chatgpt-familie-4m-einheitlich.md`.
- `erkundung/stand_check.py` ohne Befund. Verbrauch: vier ChatGPT-Läufe im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebzigster Teil: Rangkatalog in stand.yml

- #1290 gemergt. Auf Wunsch von Justus (Rangübersicht und Katalog in der PWA): neuer Abschnitt `raenge` in `erkundung/stand.yml`. 42 Einträge, je Format ⟨n,k,m⟩ (n ≤ m) und Körperbedingung, mit unterer und oberer Schranke, Marke, Quelle und dem Kennzeichen `eigen`. Neue Marke `literatur`. Der Abschnitt ist ein Entwurf des Begleitchats.
- `erkundung/stand.schema.json` um `raenge` erweitert. `erkundung/stand_check.py` prüft jetzt auch die Marken in `raenge`, unten ≤ oben, n ≤ m und eindeutige ids. Eine Gegenprobe mit unten > oben wird erkannt.
- Auftrag abgelegt: `erkundung/auftrag-opus-pruefung-raenge.md`, Prüfung jeder Zahl im Katalog. Den Auftrag für die Rangansicht im Repo n2m-dashboard hat der Begleitchat Justus als Block gegeben.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinundsiebzigster Teil: Familie ⟨4,2,m⟩, Gegenlesung ⟨5,2,5⟩

- #1291 gemergt. Abgelegt: `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` (ChatGPT): R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 16 über jedem Körper, ohne Annahme über D₀ und ohne (HK). Offen bleiben m = 11 bis 15. Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-familie-4m.md`: Die Zahlenschlüsse (Lemma 1, (FAM), m = 16 und 17) hat der Begleitchat von Hand nachgerechnet, die Hüllenargumente nicht.
- Opus-Gegenlesung der ⟨5,2,5⟩-Restberichte T und V (#1292, eigener PR) in der Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-525.md` nachgetragen.
- Landkarte (Strang 5 und 7), `erkundung/stand.yml` und `erkundung/werkzeugregister.md` nachgeführt.
- Auftrag abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-familie-4m.md` (Gegenlesung und Restzählung für m = 11 bis 15).
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Opus-Sitzung; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiundsiebzigster Teil: Rangkatalog korrigiert, Stapleton + 1

- #1292, #1293 gemergt. Opus hat den Rangkatalog gegen die Quellen gelesen (#1294, eigener PR). Alle 42 Untergrenzen stimmen. Danach in `raenge` eingetragen:
  - Obergrenzen ⟨5,2,6⟩ ≤ 47, ⟨5,2,7⟩ ≤ 55 (Charakteristik ≠ 3) und ⟨5,2,8⟩ ≤ 63 (Charakteristik ∉ {3, 7});
  - ⟨4,4,4⟩ ≤ 48 bei 2 ≠ 0 und ≤ 47 in Charakteristik 2;
  - Obergrenzen mit B-Nummern (B-034, B-035, B-038, B-043) und Lean (A₉);
  - Quellen und Hinweise (Shitov über Yang, Yang Thm. 1, Peng–Wu stützen sich auf B-034).
- Die Einträge „Charakteristik 2“ bei ⟨4,2,5⟩, ⟨4,2,9⟩, ⟨4,2,10⟩ und ⟨4,2,13⟩ gelten über jedem Körper und heißen jetzt `-alle`. Neues Feld `deckt` (allgemein, ungerade, char2): für welche Schalterstellung des Dashboards ein Eintrag gilt. Schema erweitert, `stand_check.py` ohne Befund.
- Abgelegt: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (ChatGPT-Moonshot, von Justus gestartet): R(⟨n,p,m⟩) ≥ (n+p)m + n − 1 für n ≥ 4, p ≥ 3, m ≥ 4, eins über Stapleton. Lesenotiz mit nachgerechneter Arithmetik. Neuer Strang 12 in Landkarte und `stand.yml`, Zeile im Werkzeugregister.
- Aufträge abgelegt: Opus-Gegenlesung und ChatGPT-Literaturwache zu Stapleton + 1.
- Dashboard-PR #2 (Ansicht Ränge): `npm run check` ohne Fehler. Anpassung an `deckt` folgt als eigener Auftrag.
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Opus-Sitzung, eine Dashboard-Sitzung; eine Websuche; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiundsiebzigster Teil: Familie ⟨4,2,m⟩ gegengelesen

- #1294, #1296 gemergt. Opus-Gegenlesung der Familie ⟨4,2,m⟩ (#1295, eigener PR, mit Zählprogramm): trägt. Damit gilt R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 16 über jedem Körper, gegengelesen, kein Lean. Rest bei m = 11 bis 15: 32, 19, 8, 4 und 1 Profile.
- Nachgetragen: Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-familie-4m.md`, Landkarte Strang 5, `erkundung/stand.yml`, Werkzeugregister.
- Auftrag abgelegt: `erkundung/n2n/auftrag-chatgpt-4215-letztes-profil.md` (m = 15, ein Profil).
- Verbrauch: eine Opus-Sitzung; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertvierundsiebzigster Teil: ⟨4,2,15⟩ ≥ 93, Stapleton + 1 gegengelesen

- #1295, #1297 gemergt. Abgelegt: `erkundung/n2n/chatgpt-4215-letztes-profil.md` (ChatGPT). Das letzte Profil bei m = 15 fällt, also R(⟨4,2,15⟩) ≥ 93 (nur Prosa). Die Regel dahinter ist allgemein: (HK) zusammen mit der Mehrkernschranke auf D₀. Der Begleitchat hat sie mit einem kleinen Programm auf Opus' Restlisten angewandt (`erkundung/n2n/begleitchat-hk-teilraum/`). Ergebnis bei m = 11 bis 14: 24, 13, 4 und 2 Profile statt 32, 19, 8 und 4.
- Opus-Gegenlesung von Stapleton + 1 (#1298, eigener PR): trägt. Abgelegt: `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md` (ChatGPT). Keine frühere Schranke enthält (S+1) im ganzen Bereich.
- Nachgetragen: zwei Lesenotizen, Landkarte (Strang 5 und 12), `erkundung/stand.yml`, Werkzeugregister.
- Auftrag abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4215.md`.
- Dashboard-PR #3 (Auswahl nach `deckt`): `npm run check` ohne Fehler.
- Verbrauch: zwei ChatGPT-Läufe im Abo, eine Opus-Sitzung, eine Dashboard-Sitzung; ein Rechenlauf unter einer Minute; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertfünfundsiebzigster Teil: Auftrag Antigravity zu Stapleton + 1

- #1298, #1299 gemergt. Auf Wunsch von Justus Auftrag abgelegt: `erkundung/format-npm/auftrag-antigravity-stapleton-plus-eins.md`, unabhängige Lesung in einem Lauf (Teile A–D), ohne Kenntnis der Opus-Lesung. Landkarte Strang 12 und `erkundung/stand.yml` nachgeführt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsechsundsiebzigster Teil: ⟨4,2,15⟩ gegengelesen, drei ChatGPT-Aufträge

- #1300 gemergt. Opus-Gegenlesung zu ⟨4,2,15⟩ (#1301, eigener PR): trägt. Damit gilt R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 15, gegengelesen. Neuer Katalogeintrag r-4215 (93–96). Restprofile in die Einträge zu ⟨4,2,11⟩ bis ⟨4,2,14⟩ geschrieben.
- Aufträge abgelegt: `erkundung/n2n/auftrag-chatgpt-4214-rest.md`, `erkundung/n2n/auftrag-chatgpt-4213-rest.md`, `erkundung/format-npm/auftrag-chatgpt-stapleton-plus-zwei.md`.
- Nachgetragen: Lesenotiz Familie, Landkarte (Strang 5 und 12), `erkundung/stand.yml`, Werkzeugregister.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertsiebenundsiebzigster Teil: Stapleton + 1 unabhängig gelesen

- #1301, #1302 gemergt. Antigravity-Lesung zu Stapleton + 1 (#1303, eigener PR, Gemini 4 Hydrogen): Alle vier Teile tragen, ohne Kenntnis der Opus-Lesung. Lesenotiz, Landkarte Strang 12 und `erkundung/stand.yml` nachgeführt.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtundsiebzigster Teil: ⟨4,2,13⟩, ⟨4,2,14⟩, Stapleton + 2

- #1303, #1304 gemergt. Abgelegt (ChatGPT, nur Prosa): `erkundung/n2n/chatgpt-4214-rest.md` (R(⟨4,2,14⟩) ≥ 87), `erkundung/n2n/chatgpt-4213-rest.md` (R(⟨4,2,13⟩) ≥ 81), `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` ((n + p)m + n in einer Teilfamilie, insbesondere ⟨n,n,m⟩ ≥ 2nm + n für m ≥ n ≥ 5). Der Begleitchat hat die Arithmetik aller drei von Hand nachgerechnet.
- Rangkatalog: ⟨4,2,13⟩ und ⟨4,2,14⟩ unten 81 und 87 mit Marke „nur Prosa“. Lesenotizen, Landkarte (Strang 5, 12), `erkundung/stand.yml` und Werkzeugregister nachgeführt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4213-4214.md`, `erkundung/format-npm/auftrag-opus-gegenlesung-stapleton-plus-zwei.md`, `erkundung/n2n/auftrag-chatgpt-4212-rest.md`.
- Verbrauch: drei ChatGPT-Läufe im Abo; ein Sichtungslauf unter einer Sekunde; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertneunundsiebzigster Teil: m = 12, Gegenlesungen m = 13, 14 und Stapleton + 2

- #1305 gemergt. Opus-Gegenlesungen (eigene PRs): ⟨4,2,13⟩ und ⟨4,2,14⟩ tragen (#1306), Stapleton + 2 trägt (#1307).
- Abgelegt: `erkundung/n2n/chatgpt-4212-rest.md` (ChatGPT): R(⟨4,2,12⟩) ≥ 75, nur Prosa; Arithmetik vom Begleitchat nachgerechnet.
- Sichtungsprogramm `erkundung/n2n/begleitchat-hk-teilraum/rest_klein.py` mit Ausgabe: grobe Restlisten für m = 6–11.
- Rangkatalog: ⟨4,2,13⟩ und ⟨4,2,14⟩ jetzt „gegengelesen“, ⟨4,2,12⟩ unten 75 „nur Prosa“. Lesenotizen, Landkarte und `erkundung/stand.yml` nachgeführt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4212.md`, `erkundung/n2n/auftrag-chatgpt-4211-rest.md`.
- Verbrauch: ein ChatGPT-Lauf im Abo, zwei Opus-Sitzungen; ein Sichtungslauf unter einer Minute; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertachtzigster Teil: m = 12 gegengelesen, m = 11

- #1306, #1307, #1308 gemergt. Opus-Gegenlesung ⟨4,2,12⟩ (#1309, eigener PR): trägt.
- Abgelegt: `erkundung/n2n/chatgpt-4211-rest.md` (ChatGPT): R(⟨4,2,11⟩) ≥ 69, nur Prosa; Arithmetik vom Begleitchat nachgerechnet. Rangkatalog: ⟨4,2,12⟩ gegengelesen, ⟨4,2,11⟩ unten 69 „nur Prosa“. Lesenotiz, Landkarte, `erkundung/stand.yml` nachgeführt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-4211.md`, `erkundung/n2n/auftrag-opus-restlisten-4m-klein.md` (Bestandsaufnahme m = 6–9).
- Verbrauch: ein ChatGPT-Lauf im Abo, eine Opus-Sitzung; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhunderteinundachtzigster Teil: ⟨4,2,m⟩ ≥ 6m + 3 für alle m ≥ 10, Restlisten m = 6–9

- #1309, #1310 gemergt. Opus-Gegenlesung ⟨4,2,11⟩ (#1311, eigener PR): trägt. Damit ist R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 10 gegengelesen (kein Lean, kein Status).
- Opus-Bestandsaufnahme m = 6–9 (#1312, eigener PR, mit Programm): 66, 56, 49, 38 Restprofile, Pakete für m = 8 und 9.
- Auftrag abgelegt: `erkundung/n2n/auftrag-chatgpt-4m-pakete.md` (ein Paket je ChatGPT-Lauf). Rangkatalog, Lesenotiz, Landkarte, `erkundung/stand.yml` nachgeführt.
- Verbrauch: zwei Opus-Sitzungen; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertzweiundachtzigster Teil: vier Pakete für m = 8, 9

- #1311, #1312, #1313 gemergt. Abgelegt (ChatGPT, nur Prosa): `erkundung/n2n/chatgpt-4m-paket-a9-3.md`, `-a9-4.md`, `-a8-3.md`, `-a8-4.md`. Alle Profile dieser Pakete fallen. Arithmetik vom Begleitchat nachgerechnet.
- Paketauftrag `erkundung/n2n/auftrag-chatgpt-4m-pakete.md` um die neuen Bausteine ergänzt. Rangkatalog, Lesenotiz, Landkarte und `erkundung/stand.yml` nachgeführt.
- Aufträge abgelegt: `erkundung/n2n/auftrag-opus-gegenlesung-pakete-9.md`, `erkundung/n2n/auftrag-opus-gegenlesung-pakete-8.md`.
- Verbrauch: vier ChatGPT-Läufe im Abo; ein Prüflauf unter einer Sekunde; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.

## 15.12.2026 · Erkundung außerhalb der Stufen, fünfhundertdreiundachtzigster Teil: Paket A9-1, Gegenlesung gebündelt

- Abgelegt: `erkundung/n2n/chatgpt-4m-paket-a9-1.md` (ChatGPT, nur Prosa): alle sechs konstanten Zustände bei m = 9 fallen; Arithmetik vom Begleitchat nachgerechnet.
- Paketauftrag ergänzt: neue Bausteine aus A9-1; die Zweige Δ = 1 von Profilen mit Schlupf 1, deren Δ = 0-Zweig in A8-1 bzw. A9-1 liegt, gehören zu A8-2 bzw. A9-2. ChatGPT hatte die Lücke gemeldet.
- Auf Wunsch von Justus: Gegenlesung der Pakete gebündelt am Ende, je m. Die Aufträge `auftrag-opus-gegenlesung-pakete-8.md` und `-9.md` sind gestrichen, bevor sie gestartet wurden.
- Lesenotiz, Landkarte, `erkundung/stand.yml` nachgeführt.
- Verbrauch: ein ChatGPT-Lauf im Abo; keine Bridge-Anfrage.
- Nicht geändert: `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `ergebnisse/`, alles unter `lean/`, `verfahren/` und `lit/`, README.
