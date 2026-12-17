# S17-06: Eintragstext in die YAML, Schlusslauf, Übersicht

Bericht zum Auftrag `erkundung/stufe17/s17-06-auftrag-schlusslauf.md` (Stufe 17, Protokoll 0.21). Kein Status. Den Status setzt Justus.

## 1. Lesestand und Gelesenes

- Auftrag: `main` bei `a0df1fb5`. Später: `main` nach dem Merge von Pull Request 1459 (Angleichung des Eintragstexts durch den Begleitchat).
- Sammelzweig: `stufe17` bei `c027676d` (Merge von #1447) für Schritt 1. Schlusslauf auf `db7b16e61a20d8bff30e0326b8e5f6449e40ab77` (Merge von #1457).
- Gelesen auf `main`:
  - `CLAUDE.md`;
  - `PROTOKOLL.md`: Abschnitt 3, Stufe 17; Abschnitt 4 mit „Rollen in Stufe 17“; Abschnitt 5;
  - `STATUS.md` und die Einträge der Stufe 17 in `LOG.md`;
  - `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`, Fassung 2, vor und nach #1459;
  - `erkundung/palomar-formalien.md`;
  - `pruefvermerke/s17-aussagenabgleich-pruefer.md` und `pruefvermerke/openrouter/s17-aussagenabgleich-sol.md`;
  - `pruefer/zweitpruefung-s17/bericht.md`;
  - der Eintrag vom 17.12.2026 in `lit/WACHE.md`;
  - `lit/LIZENZEN.md`.
- Gelesen auf `stufe17`:
  - `lean/prosa/s17_01_portierung.md` und `lean/prosa/s17_abhaengigkeiten.md`;
  - die von S17-01 angelegten Dateien: `lean/MatMulRank/ChallengePlusOne.lean`, `lean/MatMulRank/SolutionPlusOne.lean`, `lean/comparatorPlusOne.json`, der Entwurf von `lean/palomarPlusOne/formalization.yaml` und `.github/scripts/s17_probe.lean.txt`;
  - als Vorbild `lean/palomarPappus/formalization.yaml`.
- Für die Herkunft je Satz gelesen: die Berichte der Quellpakete, siehe Abschnitt 3.
- `versuche/` (72 Einträge) habe ich nach Stichworten durchsucht („yaml“, „Eintragstext“, „Schlusslauf“, „overview“). Es gab keinen Treffer.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 2. Pull Requests und Commits

- **#1457** an `stufe17`, „S17-06: Eintragstext Teil I in formalization.yaml“. Commit `f059c4f3fcd92f5741a5b3a98100df15f0d64f63` ändert nur `lean/palomarPlusOne/formalization.yaml`. Justus hat ihn gemergt, der Merge-Commit ist `db7b16e61a20d8bff30e0326b8e5f6449e40ab77`.
- **Zweiter Pull Request** an `stufe17`: dieser Bericht, `lean/palomarPlusOne/OVERVIEW.md` und die Nachträge in der YAML (Abschnitt 6). Er ändert nur diese drei Dateien und keine `.lean`-Datei.

## 3. Herkunft je Satz (Schritt 1)

Je Satz nenne ich, welche Modelle den Beweis geschrieben haben, und wo das steht. „Prosa“ ist der mathematische Entwurf, „Lean“ der Lean-Beweis.

| Satz | Prosa | Lean | Gelesen in |
|---|---|---|---|
| 1, `n ≥ 5`, Quadrat | ChatGPT (`erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`) | Claude Code (Opus) nach Bauplan `erkundung/n2n/claude/lean-bauplan.md` | `erkundung/n2n/lean/paket-quadrat/bericht-etappe-1.md` bis `-4.md` (Quellen); Modell: `LOG.md` Zeile 7130 („Claude Code“). Die Paketberichte nennen das Modell nicht. |
| 1, `n ≥ 5`, Rechteck | ChatGPT (`erkundung/n2n/chatgpt-rechteck-dreierkette.md`) | Claude Code (Opus) | `erkundung/n2n/lean/paket-rechteck/bericht-etappe-1.md`; Modell: `LOG.md` Zeile 7294 („Claude-Code-Sitzung (Opus)“). |
| 1, `n = 4`, `m ≥ 6` | ChatGPT (`erkundung/n2n/chatgpt-n4-beweisfassung.md`, `chatgpt-moonshot-n4-alle-m.md`); Gesamtlesung durch Claude Fable | Claude Code, Opus 5.5 | `erkundung/n2n/lean/paket-n4/bericht-etappe-1.md` bis `-5.md`, Aufträge `auftrag-opus-*` |
| 1, `(4,5)` | ChatGPT (`erkundung/chatgpt-425-geschlossene-beweisfassung.md`). Schritt B2: Minorenargument von Dot (`erkundung/dot-vorschlag-425-b2.md`), repariert von Claude Code, Opus 5.5 (`erkundung/opus-gegenlesung-425-b2-minoren.md`) | Claude Code, Opus 5.5 | `erkundung/n2n/lean/paket-425/bericht-etappe-1.md` und `bericht-e1.md` bis `-e5.md`, `bericht-bilinear.md` |
| 1, `(4,4)` | frühere Stufen (Eintrag `PALOMAR-2026-11-26-000064`) | Bibliothek der Stufe 5 | `lean/YangBounds/Gleich444.lean` (Kopf) |
| 1, Bündelung | — | Claude Code, Opus 5.5 | `erkundung/n2n/lean/paket-buendel/bericht.md` |
| 2 | ChatGPT (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, „S1“); Plan Claude Code, Opus 5.5 (`opus-buendelung-stapleton-yang.md`) | Claude Code, Opus 5.5 | `erkundung/format-npm/lean/paket-stapleton/bericht.md` (Kopf „Claude Code, Opus 5.5“) |
| 3 | — | Claude Code, Opus 5.5 (Etappe E6) | `erkundung/format-npm/lean/paket-stapleton/bericht.md` |
| 4 | Claude Fable für `m ≥ 7` (`erkundung/fable-333-plus-eins.md`); GPT 6.3 Astra in Codex für `m = 5, 6` (`erkundung/codex-astra-333-m5-m6.md`); Gegenlesung Gemini 4 Neon, deren Prüfpunkte der Lean-Beweis von Lemma B folgt | Claude Code, Opus 5.5 | `erkundung/format-npm/lean/paket-stapleton/bericht-333*.md`; Astra-Fassung: `erkundung/auftrag-codex-astra-333-m5-m6.md` und `LOG.md` Zeile 8381 |
| 5 | Zerlegung: AlphaEvolve (Lizenz in `lit/LIZENZEN.md`, Zeile 12); untere Schranke wie Satz 1 bei `(4,5)` | Claude Code, Opus 5.5 | `erkundung/n2n/lean/paket-425-obergrenze/bericht.md` |
| alle | — | Aufräumrunde Claude Code, Opus 5.5 | `erkundung/stufe17-vorbereitung/bericht-aufraeumrunde.md` |

Angaben nach der Antwort des Begleitchats (über Justus, 17.12.2026, festgehalten in `LOG.md`, Eintrag „Berichtigung S17-07 und Abgleich mit S17-06“):

- Dot ist der persönliche Assistent in ChatGPT (OpenAI), kein Mensch. Die YAML nennt Dot nur unter `automation`, als „OpenAI ChatGPT (dot assistant; exact model version not verified)“, mit dem belegten Beitrag zu B2. Unter den Beitragenden der Quelle (`sources[0].contributors`) steht Dot nicht.
- Die Fassung von Fable ist nicht vermerkt. Die YAML nennt „Claude Fable“ ohne Versionsnummer.
- Der Begleitchat läuft auf Claude Opus 5.5 in der Claude-App.

## 4. Abweichungen vom Eintragstext (Schritt 1)

1. **I.3, nicht übernommen:** „derive a contradiction from linear algebra over K or over a rational function field K(z)“. In Lean arbeiten die untere Schranke für ⟨4,2,5⟩ (`Z425.satzZ_closed` unter `IsAlgClosed`, Krulls Höhensatz und Nullstellensatz in `Bilinear425`/`Z425`) und der Basisfall ⟨4,2,4⟩ (Kette `SatzA444` bis `Endsatz444`) auch über dem algebraischen Abschluss. Übernommen ist „… derive a contradiction; no finite-field enumeration is used.“ Der Begleitchat hat den Eintragstext mit #1459 angeglichen.
2. **Zwei doppelte Sätze weggelassen**, damit `project.description` unter 10 000 Zeichen bleibt:
   - im Abstract der Satz zu `m ≥ 1`, der in I.4 wiederkehrt;
   - in I.4 der Satz, dass die Schranke bei (4,4) und (4,5) angenommen wird; er steht schon in I.2.
   Der letzte Absatz von I.6 (Herkunft je Satz) steht unter `sources` und `automation`. In der Beschreibung steht dafür ein Verweis. Länge jetzt: 9 980 Zeichen.
3. **I.8, Stapleton:** Titel aus `lit/WACHE.md` (Eintrag vom 17.12.2026). Den Eintragstext hat der Begleitchat mit #1459 angeglichen.
   - Autorname in der YAML: „M. Drake Stapleton“, wie auf dem Papier, das Justus übergeben hat (`erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`, Zeile 5).
   - Der Eintragstext schreibt seit #1459 „D. Stapleton“; den Vornamen hat der Begleitchat nach eigener Angabe aus der Projektseite erschlossen, nicht nachgesehen.
   - Ich habe die Angabe des Papiers behalten. Der Begleitchat möge entscheiden.
4. **I.6 nach #1459:** Die Aufzählung der KI-Systeme lautet jetzt wie im angeglichenen Eintragstext: „GPT models from OpenAI (in Codex, including GPT 6.3 Astra), OpenAI ChatGPT (dot assistant; exact model version not verified)“.
   - Unter `sources[0].contributors` und `automation` steht weiter „ChatGPT (OpenAI)“ für die Entwürfe mit dem Präfix `chatgpt-`. `LOG.md` nennt sie „ChatGPT“, nicht Dot (Zeilen 7071, 7096, 7177, 7418, 7434, 7878).
   - Ob Dot diese Entwürfe verfasst hat, steht in den Berichten nicht.
5. **Satz 4, I.3:** „generic point over K(z₁,z₂)“ habe ich übernommen. Die Hauptkette in Lean arbeitet über `PlusOne.GField K 2 2`, dem Körper der rationalen Funktionen über `K` in den Einträgen der Matrizen `S` und `T` (`PlusOneGeneric.lean`; benutzt in `ThreeThreeSmall.gen_no_short_decomp_five_of`). Über `K(z₁,z₂)` läuft die Dichotomie (`ThreeThreeDichotomy.rowsDichotomy`, Polynome in zwei Variablen). Die Formulierung ist ungenau, aber nicht falsch. Ich melde sie, ändere sie nicht.
6. **Red Team:** Es bleibt `TO FILL` (Kopfkommentar, `review.reviewers`, Absatz „RED TEAM“ in `review.notes`). Nach der Entscheidung von Justus besetzen es Neon, Fable und Astra nach dem Protokoll.

## 5. Schlusslauf (Schritt 3)

**Commit des Schlusslaufs:** `db7b16e61a20d8bff30e0326b8e5f6449e40ab77`, Kopf von `stufe17` nach dem Merge von #1457. Alle vier Läufe haben diesen Commit geprüft. Die Logs geben ihn aus (`commit:` bzw. `CHECKED COMMIT:`).

Lean build, Second run und Comparator hat der Push auf `stufe17` gestartet. Second run B-016 hat beim Push keinen Pfadfilter getroffen. Ich habe ihn von Hand gestartet (`workflow_dispatch`, `ref=stufe17`), er lief auf demselben Commit.

Die Ergebnisse stammen aus den Job-Logs, abgerufen über die REST-Schnittstelle von GitHub.

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build (`lean-project.yml`) | 50034335121 | 154239909866 „Build lean/ and report axioms“ | Erfolg, 10:43–10:55 UTC |
| Comparator (`comparator.yml`) | 50034335022 | 154239909937 „stage 17 pair“; 154239909550 „earlier pairs“; 154239909842 „stage 16 pair“ | Erfolg, alle drei Jobs |
| Second run (`zweitlauf.yml`) | 50034340540 | 154268138786 „Fresh build, lean4checker, axioms“ | Erfolg, 11:29–13:39 UTC |
| Second run B-016 (`zweitlauf-b016.yml`, von Hand) | 50034420770 | 154240217210 „Check fresh statement file“ | Erfolg |

### Lean build (Lauf 50034335121)

- **Definitionsblock und Kopf** der Aussagen-Datei: gleich denen von `MatMulRank/Definitions.lean`. Zeile `S17-STATEMENT|MatMulRank/ChallengePlusOne.lean|lines=128|bytes=6078|sorry tokens=6`.
- **Palomar-Regeln über das ganze Repo:** `PALOMAR-RULES|OK|589 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`. Jede `.lean`-Datei hat den `module`-Kopf und höchstens 10 000 Zeilen.
- **Die 62 portierten Dateien** sind zeichengleich mit ihren Quellen unter `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`: 62 Zeilen `PORT-COMPARE-S17|…|IDENTICAL`, keine mit `DIFFERS`. Die Vergleiche der Stufen 13 bis 16 sind ebenfalls grün.
- **Bau:** `Build completed successfully (6355 jobs).`
- **`sorry`:** `SORRY-STRICT|OK|0 occurrence(s) outside the statement files`.
- **Axiom-Bericht** (eigene Datei, nur `MatMulRank.SolutionPlusOne` importiert):

  ```
  S17-AXIOMS|MatMulRank.yang_plus_one_all|STANDARD|Classical.choice, Quot.sound, propext
  S17-AXIOMS|MatMulRank.stapleton_plus_one_all|STANDARD|Classical.choice, Quot.sound, propext
  S17-AXIOMS|MatMulRank.plus_one_bundle|STANDARD|Classical.choice, Quot.sound, propext
  S17-AXIOMS|MatMulRank.three_three_plus_one_ge_five|STANDARD|Classical.choice, Quot.sound, propext
  S17-AXIOMS|MatMulRank.rank_four_two_five_eq_32|STANDARD|Classical.choice, Quot.sound, propext
  S17-TOTAL: STANDARD=5
  ```

  Der Bericht über alle Hauptsätze der Bibliothek: `TOTAL: STANDARD=205`.
- **Import-Sperre:** `IMPORT-GUARD-RESULT|OK`. `MatMulRank.SolutionPlusOne` wird mit keiner Aussagen-Datei zusammen importiert, und mit keiner anderen Lösungsdatei als `MatMulRank.Solution`. Geprüft sind die Lean-Dateien und die Prüfprogramme der Workflows, je Datei eine Zeile `IMPORT-GUARD|…|OK`.
- **Probe** über `ZMod 2`, `ZMod 3` und `ZMod 5`:
  - Programm `.github/scripts/s17_probe.lean.txt`, SHA-256 `0caeef046d98c5b4c19569c58629a5a6223d07bce595bd1145c126adb093806c`, gleich wie in S17-01.
  - Die Probe zeigt die Typen der fünf Sätze und wendet sie an, wo die Voraussetzungen gelten: die Sätze 1 bis 4 über allen drei Körpern, Satz 5 nur über `ZMod 3` und `ZMod 5`, weil über `ZMod 2` `2 = 0` gilt.
  - Ergebnis: `PROBE17-EXIT|0`, `PROBE17-AXIOMS|…|STANDARD` für alle fünf, `PROBE17-RESULT|OK`.

### Comparator (Lauf 50034335022, Paar `plusone`)

- **Konfiguration:** `lean/comparatorPlusOne.json`, SHA-256 `ed55d91d2eb7d0bee939e2cfbe115c794b30b9a323518eb523c2d84d8d9e6c94`.
  - `theorem_names` sind die fünf Namen `MatMulRank.yang_plus_one_all`, `MatMulRank.stapleton_plus_one_all`, `MatMulRank.plus_one_bundle`, `MatMulRank.three_three_plus_one_ge_five` und `MatMulRank.rank_four_two_five_eq_32`.
  - `permitted_axioms` sind `propext`, `Quot.sound` und `Classical.choice`.
- **Lauf A** (`lake comparator`): „nanoda kernel accepts the solution“, „Lean default kernel accepts the solution“, „Your solution is okay!“, Exit 0. Jeder der fünf Namen wird exportiert (`COMPARATOR-TARGET|plusone|…|EXPORTED`).
- **Lauf B** (eigene Exporte und Richter): Exit 0, beide Kerne akzeptieren.
  - Export der Aussagen-Datei: 7 718 008 Byte, SHA-256 `9c0ad11d…`.
  - Export der Lösung: 356 516 240 Byte, SHA-256 `208c25d5…`.
- **con-ron:** „accepted 34134 declarations (--verified)“, Exit 0.
- **Gegenprobe** ohne `Classical.choice` in `permitted_axioms`: „Illegal axiom detected: 'Classical.choice'“, Exit 1, wie vorgesehen.
- **Ergebnis:** `COMPARATOR-SUMMARY|plusone|MatMulRank.ChallengePlusOne|MatMulRank.SolutionPlusOne|OK`.
- Die früheren Paare sind ebenfalls `OK`: `444`, `327`, `fam`, `fam3`, `328`, `slope`, `bundle`, `bundle6313` und `pappus`.

**Laufzeit von NanoDa:**

| Messung | Zeit | Gemessen mit |
|---|---|---|
| Lauf A gesamt (Export, NanoDa und Lean-Kern) | 5 min 8 s | `time`: `real 5m7.595s` |
| NanoDa allein, Lauf B | 29 s | Zeitstempel der Log-Zeilen, 10:50:40 bis 10:51:09 UTC |
| Lean-Kern, Lauf B | 1 min 26 s | Zeitstempel der Log-Zeilen |
| Lauf B gesamt | 2 min 5 s | `time` |
| con-ron | 1 min 13 s | `time` |

In Lauf A gibt das Log die Zeilen erst am Ende gesammelt aus. Getrennte Zeiten für die beiden Kerne gibt es dort nicht. S17-01 hatte für Lauf A 4 min 40 s gemessen.

### Second run (Lauf 50034340540)

Gestartet hat ihn der Push um 10:43 UTC. Er lief erst um 11:29 UTC an: Die Concurrency-Gruppe `zweitlauf-refs/heads/stufe17` hielt ihn zurück, bis der Lauf 50016870585 für den vorherigen Kopf `c027676d` fertig war. Den habe ich nicht gestartet und nicht abgebrochen.

- **Ausgangslage:** frischer Checkout von `db7b16e`, Zeile `CHECKED COMMIT: db7b16e61a20d8bff30e0326b8e5f6449e40ab77`. Vor dem Bau war kein `.lake/build` vorhanden (`project .lake/build absent before build: OK`).
- **Bau:** frischer Bau der Bibliothek, 11:31 bis 11:41 UTC.
- **`leanchecker` über alle Projektmodule:** `L4C-SUMMARY|checked=260|ok=260|failed=0`. Darunter sind die 62 portierten Module, `MatMulRank.ChallengePlusOne` und `MatMulRank.SolutionPlusOne` (je `L4C-RESULT|proj_mods|…|exit=0`).
- **`leanchecker --fresh`:** `L4C-FRESH|MatMulRank.SolutionPlusOne|exit=0`, 12:21 bis 13:39 UTC. Der Schritt für die Stufe 17 dauerte 6 min 55 s. Die neun früheren Prüfungen mit `--fresh` endeten ebenfalls mit Exit 0.
- **Axiome** (eigene Datei, nur `MatMulRank.SolutionPlusOne` importiert): `S17-SECOND-RUN-AXIOMS|…|STANDARD` für die fünf Sätze und die sechs Zwischenaussagen:
  - `Rect.rectangle_rank_ge`, `N4.n4_rank_ge_six`, `C425.n425_rank_ge_final`;
  - `PlusOne.stapleton_rank_ge`, `ThreeThree.three_three_rank_ge_five`, `Upper4x2x5.rank_four_two_five_le_32`.
- **Abhängigkeitsprogramm der Stufe 17:** `DEPS-MODULES` und `DEPS-TOTAL` stimmen für alle fünf Sätze mit der Tabelle in `lean/prosa/s17_abhaengigkeiten.md` überein:

  | Satz | geladen | erreicht | nicht erreicht | benutzt | nicht benutzt |
  |---|---:|---:|---:|---:|---:|
  | `yang_plus_one_all` | 93 | 64 | 29 | 1263 | 210 |
  | `stapleton_plus_one_all` | 93 | 30 | 63 | 448 | 368 |
  | `plus_one_bundle` | 93 | 76 | 17 | 1530 | 209 |
  | `three_three_plus_one_ge_five` | 93 | 33 | 60 | 498 | 401 |
  | `rank_four_two_five_eq_32` | 93 | 41 | 52 | 703 | 314 |

  `DEPS-ALL-END` ist vorhanden.

### Second run B-016 (Lauf 50034420770)

- Die frische Aussagen-Datei `Zweitlauf/B016Aussage.lean` (SHA-256 `8f835bf0…`) wird mit `lake env lean` geprüft.
- `B016Aussage.rank_four_two_four_ge_26` und `YangBounds.Transponiert444.rank_four_two_four_ge_26` haben denselben Typ.
- Beide hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab. Ergebnis: Erfolg.

## 6. Übersicht und Nachträge in der YAML (Schritte 4 und 5)

- **`lean/palomarPlusOne/OVERVIEW.md`** (englisch). Je Satz eine Zeile mit:
  - der Aussage im Wortlaut der Aussagen-Datei;
  - dem Bereich mit Körperbedingung;
  - dem Link auf den Beweis in `SolutionPlusOne.lean`;
  - dem entscheidenden Lemma.

  Dazu die Fallunterscheidung in Satz 1 und die Kette in Satz 2. Was beide Beweise gemeinsam nutzen und was nur einer braucht, folgt der Abhängigkeitsliste `lean/prosa/s17_abhaengigkeiten.md` (S17-05).

  Die Links zeigen auf den Commit des Schlusslaufs, wie der Auftrag es verlangt. Das Protokoll (Abschnitt 3, Stufe 17, „Neue Dateien“) nennt den Einreichungscommit. Beide Commits haben dieselben `.lean`-Dateien, die Zeilennummern stimmen also an beiden. Die Lemma-Namen und Zeilen habe ich in `lean/` am Commit `db7b16e` nachgesehen.
- **`formalization.yaml`:**
  - Absatz „FINAL RUN“ in `review.notes` mit den Läufen des Schlusslaufs;
  - Dot unter `automation`, nach Abschnitt 3;
  - der Begleitchat als Claude Opus 5.5 in der Claude-App, unter `sources[0].contributors` und `automation`;
  - die I.6-Aufzählung nach #1459;
  - der Kopfkommentar verweist auf die Angleichung des Eintragstexts.

  Die YAML lässt sich laden (`yaml.safe_load`). `project.description` hat 9 980 Zeichen.

## 7. Abweichungen

Gegenüber dem Auftrag fehlt kein Lauf. Alle Läufe des Schritts 3 liegen auf `db7b16e` und sind grün. Es gibt folgende Abweichungen und Auffälligkeiten:

1. **Zeitpunkt des Second run:** Er startete wegen der Concurrency-Gruppe 46 Minuten nach dem Push (Abschnitt 5). Er lief trotzdem auf demselben Commit.
2. **Second run B-016 von Hand angestoßen.** Der Push-Auslöser dieses Workflows greift nur bei Änderungen an seinen eigenen Pfaden, und die gab es nicht. Der Auftrag sieht das Anstoßen von Hand so vor.
3. **Dauer der Läufe:**
   - Der Job des Second run dauerte 2 h 9 min.
   - Ein einzelner Schritt, „leanchecker over every project module“, dauerte 38 min (11:41:52 bis 12:19:56 UTC).
   - Die Schritte mit `--fresh` haben im Workflow eine Grenze von 30 Minuten; der längste dauerte 13 min 40 s (Stufe 16).
   - Der Workflow ist derselbe wie in S17-01; ich habe ihn nicht geändert.
   - Ob Läufe in Actions unter Regel 15 („Rechenblöcke dauern höchstens 30 Minuten“) fallen, entscheide ich nicht. Ich melde die Dauer.
4. **NanoDa:** Lauf A dauerte 5 min 8 s, in S17-01 4 min 40 s. NanoDa allein, in Lauf B gemessen, brauchte 29 s.
5. **Links der Übersicht:** Sie zeigen auf den Commit des Schlusslaufs, wie der Auftrag es verlangt. Das Protokoll nennt den Einreichungscommit. Die `.lean`-Dateien sind an beiden Commits dieselben (Abschnitt 6).
6. **YAML gegenüber dem Eintragstext:** Abschnitt 4, Punkte 1 bis 5. Offen für den Begleitchat:
   - der Autorname „M. Drake Stapleton“ gegenüber „D. Stapleton“;
   - die Zuordnung der Entwürfe mit dem Präfix `chatgpt-` zu „ChatGPT (OpenAI)“ statt zu Dot;
   - die ungenaue Angabe zu `K(z₁,z₂)` in I.3.

## 8. Verbrauch

- Eine Claude-Code-Sitzung.
- Keine Subagenten, keine Fremdmodell-Anfragen.
- Selbst angestoßen: ein Lauf von Hand, Second run B-016. Die übrigen Läufe startete der Push des Merges.
- Rechenblöcke: lokal keiner. Die Läufe in Actions dauerten je Job höchstens 2 h 9 min (Second run), siehe Abschnitt 7, Punkt 3.

## 9. Nachtrag: Läufe nach den Red-Team-Korrekturen (S17-08)

**Geprüfter Commit:** `ad72b6f15571c11a7cb37331b640c3df4300b4e8`, Kopf von `stufe17` nach dem Merge von #1489. Gegenüber `db7b16e` haben sich dort nur drei Dateien geändert: `lean/palomarPlusOne/formalization.yaml`, `lean/palomarPlusOne/OVERVIEW.md` und dieser Bericht. Keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration hat sich geändert (`git diff --stat db7b16e ad72b6f`).

Alle drei Läufe hat der Push des Merges gestartet. Alle Jobs haben diesen Commit geprüft; die Logs geben ihn aus (`commit:` bzw. `CHECKED COMMIT:`). Die Ergebnisse stammen aus den Job-Logs, abgerufen über die REST-Schnittstelle von GitHub.

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build (`lean-project.yml`) | 50086232801 | 154419941742 „Build lean/ and report axioms“ | Erfolg, 15:17–15:29 UTC |
| Comparator (`comparator.yml`) | 50086232836 | 154419943460 „stage 17 pair“; 154419943763 „earlier pairs“; 154419942947 „stage 16 pair“ | Erfolg, alle drei Jobs, 15:17–15:46 UTC |
| Second run (`zweitlauf.yml`) | 50086232889 | 154469823168 „Fresh build, lean4checker, axioms“ | Erfolg, 16:23–18:16 UTC |

Second run B-016 (`zweitlauf-b016.yml`) lief auf `ad72b6f` nicht erneut. Das genügt, weil die YAML diesen Lauf nur für `de32433` und `db7b16e` angibt und sich seither keine `.lean`-Datei, kein Workflow und keine Comparator-Konfiguration geändert hat.

### Lean build (Lauf 50086232801)

- **Aussagen-Datei:** `S17-STATEMENT|MatMulRank/ChallengePlusOne.lean|lines=128|bytes=6078|sorry tokens=6`, wie in Abschnitt 5.
- **Palomar-Regeln:** `PALOMAR-RULES|OK|589 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`.
- **Portierte Dateien:** 62 Zeilen `PORT-COMPARE-S17|…|IDENTICAL`, keine mit `DIFFERS`.
- **Bau:** `Build completed successfully (6355 jobs).`
- **`sorry`:** `SORRY-STRICT|OK|0 occurrence(s) outside the statement files`.
- **Axiom-Bericht:** `S17-AXIOMS|…|STANDARD|Classical.choice, Quot.sound, propext` für alle fünf Sätze, `S17-TOTAL: STANDARD=5`. Über alle Hauptsätze: `TOTAL: STANDARD=205`.
- **Import-Sperre:** `IMPORT-GUARD-RESULT|OK`.
- **Probe:** Programm `.github/scripts/s17_probe.lean.txt`, SHA-256 `0caeef046d98c5b4c19569c58629a5a6223d07bce595bd1145c126adb093806c`. Ergebnis `PROBE17-EXIT|0`, `PROBE17-AXIOMS|…|STANDARD` für alle fünf, `PROBE17-RESULT|OK`.

### Comparator (Lauf 50086232836, Paar `plusone`)

- **Konfiguration:** `lean/comparatorPlusOne.json`, SHA-256 `ed55d91d2eb7d0bee939e2cfbe115c794b30b9a323518eb523c2d84d8d9e6c94`, wie in Abschnitt 5.
- **Lauf A** (`lake comparator`): „nanoda kernel accepts the solution“, „Lean default kernel accepts the solution“, „Your solution is okay!“, Exit 0. Jeder der fünf Namen wird exportiert (`COMPARATOR-TARGET|plusone|…|EXPORTED`).
- **Lauf B** (eigene Exporte und Richter): Exit 0, beide Kerne akzeptieren.
  - Export der Aussagen-Datei: 7 718 008 Byte, SHA-256 `9c0ad11d…`.
  - Export der Lösung: 356 516 240 Byte, SHA-256 `208c25d5…`.
  - Beide Exporte sind byte-gleich mit denen auf `db7b16e` (gleiche Größe, gleicher Hash).
- **con-ron:** „accepted 34134 declarations (--verified)“, Exit 0.
- **Gegenprobe** ohne `Classical.choice`: „Illegal axiom detected: 'Classical.choice'“, Exit 1, wie vorgesehen.
- **Ergebnis:** `COMPARATOR-SUMMARY|plusone|MatMulRank.ChallengePlusOne|MatMulRank.SolutionPlusOne|OK`.
- Die früheren Paare sind ebenfalls `OK`: `444`, `327`, `fam`, `fam3`, `328`, `slope`, `bundle`, `bundle6313` und `pappus`.

**Laufzeit von NanoDa:**

| Messung | Zeit | Gemessen mit |
|---|---|---|
| Lauf A gesamt (Export, NanoDa und Lean-Kern) | 6 min 14 s | `time`: `real 6m14.447s` |
| NanoDa allein, Lauf B | 33 s | Zeitstempel der Log-Zeilen, 15:25:21 bis 15:25:54 UTC |
| Lean-Kern, Lauf B | 1 min 35 s | Zeitstempel der Log-Zeilen |
| Lauf B gesamt | 2 min 21 s | `time` |
| con-ron | 1 min 20 s | `time` |

### Second run (Lauf 50086232889)

Gestartet hat ihn der Push um 15:17 UTC. Der Job lief erst um 16:23 UTC an: Die Concurrency-Gruppe `zweitlauf-refs/heads/stufe17` hielt ihn zurück, bis der Lauf 50073351744 für den vorherigen Kopf `dbdcff93` um 16:23:55 UTC fertig war. Den habe ich nicht gestartet und nicht abgebrochen.

- **Ausgangslage:** frischer Checkout, Zeile `CHECKED COMMIT: ad72b6f15571c11a7cb37331b640c3df4300b4e8`. Vor dem Bau war kein `.lake/build` vorhanden (`project .lake/build absent before build: OK`).
- **Bau:** frischer Bau der Bibliothek, 16:25 bis 16:35 UTC, `Build completed successfully (6355 jobs).`
- **`leanchecker` über alle Projektmodule:** `L4C-SUMMARY|checked=260|ok=260|failed=0`, 16:35 bis 16:59 UTC.
- **`leanchecker --fresh`:** `L4C-FRESH|MatMulRank.SolutionPlusOne|exit=0`. Der Schritt für die Stufe 17 dauerte 6 min 48 s (18:09:16 bis 18:16:04 UTC). Die neun früheren Prüfungen mit `--fresh` endeten ebenfalls mit Exit 0; die längste dauerte 13 min 7 s (Stufe 16).
- **Axiome:** `S17-SECOND-RUN-AXIOMS|…|STANDARD` für die fünf Sätze und die sechs Zwischenaussagen aus Abschnitt 5.
- **Abhängigkeitsprogramm der Stufe 17:** `DEPS-MODULES` und `DEPS-TOTAL` gleich wie in der Tabelle in Abschnitt 5 (geladen 93; erreicht 64, 30, 76, 33, 41; benutzt 1263, 448, 1530, 498, 703). `DEPS-ALL-END` ist vorhanden.

### Verbrauch für diesen Nachtrag

- Eine Claude-Code-Sitzung (S17-08), keine Subagenten, keine Fremdmodell-Anfragen.
- Keinen Lauf selbst angestoßen; alle drei startete der Push des Merges.
- Der Job des Second run dauerte 1 h 52 min, der längste Einzelschritt („leanchecker over every project module“) 24 min.
