# S18-06: Literaturwache, Eintragstext, YAML, Schlusslauf, Übersicht

Bericht zum Auftrag `erkundung/stufe18/s18-06-auftrag-schlusslauf.md` (Stufe 18, Auftraggeber Begleitchat). Kein Status. Den Status setzt Justus.

## 1. Lesestand und Gelesenes

- Auftrag: `main` bei `ea80ea4c`.
- Sammelzweig: `stufe18` bei `8eb2e64a4a8f6723b4b3778af101e0f9463a515d` für die Schritte 1 bis 4. Schlusslauf auf `9a61d1eb2b9d934271d58f07184fea7539b8a1ef` (Merge von #1786).
- Gelesen auf `main`:
  - `CLAUDE.md`;
  - `PROTOKOLL.md`: Abschnitt 3, Stufe 18; Abschnitt 4 mit „Rollen in Stufe 18“; Abschnitte 5 und 7;
  - `STATUS.md` und die Einträge der Stufe 18 in `LOG.md`;
  - `erkundung/stufe18/eintragstext-a9.md` (Rohfassung) und `erkundung/stufe18/s18-02-literaturwache.md`;
  - `erkundung/palomar-formalien.md`;
  - `pruefvermerke/s18-aussagenabgleich-pruefer.md`, `pruefvermerke/openrouter/s18-aussagenabgleich-sol.md`, `pruefvermerke/README.md` (Zeilen B-034 bis B-045);
  - `pruefer/zweitpruefung-s18/bericht.md`;
  - für I.3 und I.6: `erkundung/steigung-150-31/lean/paket-11/bericht-11.md`, die Berichte `paket-a9-a/bericht-a9-a.md` bis `paket-a9-o/bericht-a9-o.md`, `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`, Kopf und Kommentare von `erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean`, die Berichte der Pakete 5 und 7 und die dort genannten Quellen (Abschnitt 4).
- Gelesen auf `stufe18`:
  - `lean/prosa/s18_01_portierung.md` und die von S18-01 angelegten Dateien (`lean/MatMulRank/ChallengeRankNine.lean`, `lean/MatMulRank/SolutionRankNine.lean`, `lean/comparatorRankNine.json`, der Entwurf von `lean/palomarRankNine/formalization.yaml`, `.github/scripts/s18_probe.lean.txt`, `.github/scripts/s18_dependencies.lean.txt`, die Änderungen an den Workflows);
  - als Vorbild `lean/palomarPlusOne/formalization.yaml`, `lean/palomarPlusOne/OVERVIEW.md`, `lean/prosa/s17_06_schlusslauf.md` und `lean/prosa/s17_abhaengigkeiten.md`.
- Abgefragt: die öffentliche Liste der Palomar-Einträge dieses Repos (`data.palomar-registry.org/api/v1/results?repo=Justus42/matmul-rank-n2m`), nur lesend, für die Titel in I.8. Nichts eingereicht.
- `versuche/` (84 Einträge) habe ich nach „Schlusslauf“, „Eintragstext“ und „overview“ durchsucht. Kein Treffer.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 2. Pull Requests und Commits

- **#1787** an `main`, „S18-06: Literaturwache der Stufe 18 und Eintragstext Fassung 2“. Commit `355607afb3437b4b306b8d56196d34d900c27e0f` legt `erkundung/stufe18/eintragstext-a9-fassung2.md` an und ergänzt `lit/WACHE.md`. Commit `e7b10e9a` trägt den Schlusslauf in I.5 nach (Abschnitt 9).
- **#1786** an `stufe18`, „S18-06: Eintragstext in die Palomar-Konfiguration der Stufe 18“. Commit `64c4e48397a98a7dce2fe88f0b05f675531d137e` ändert nur `lean/palomarRankNine/formalization.yaml`. Justus hat ihn gemergt; der Merge-Commit `9a61d1eb2b9d934271d58f07184fea7539b8a1ef` ist der Commit des Schlusslaufs.
- **Zweiter Pull Request** an `stufe18`: dieser Bericht, `lean/palomarRankNine/OVERVIEW.md`, `lean/prosa/s18_abhaengigkeiten.md` und der Nachtrag „FINAL RUN“ in der YAML. Keine `.lean`-Datei.

## 3. Literaturwache (Schritt 1)

- Neuer Abschnitt `## 20.12.2026 (Stufe 18, Auftrag S18-02)` am Ende von `lit/WACHE.md`, nach dem Eintrag zu S17-05.
- Ein einleitender Absatz nennt Quelle (`erkundung/stufe18/s18-02-literaturwache.md`, Pull Request 1753) und Übertragungsweise.
- Darunter der Bericht ohne inhaltliche Änderung. Geändert sind nur die Überschriften: Die Titelzeile ist durch die neue Überschrift ersetzt, alle übrigen Überschriften sind um eine Ebene herabgesetzt, damit sie unter dem Datumsabschnitt stehen wie bei den früheren Einträgen.
- Die Quelldatei ist unverändert.

## 4. Eintragstext, Fassung 2 (Schritt 2)

Datei `erkundung/stufe18/eintragstext-a9-fassung2.md` (auf `main` über #1787). Die Rohfassung bleibt unverändert. Teil II ist unverändert. Gefüllt sind:

| Stelle | Gefüllt mit | Quelle |
|---|---|---|
| I.3, untere Schranke bei 2 ≠ 0 | Übergang zu `K(t)`, Yangs 44, normierte Form mit Faser-Eigenschaft, bewegter Rahmen, sieben ganzzahlige Parameter, zwei Profile mit `d = 0`, quadratische Schranke; wo 2 ≠ 0 eingeht | Kopf und Kommentare von `paket-7/SmallRanksNine.lean` (T-74 bis T-77), `paket-6/SlopeFiberK52.lean` (K52), `paket-5`; `erkundung/steigung-150-31/lean/bauplan-k52-m9.md`, `erkundung/steigung-150-31/quadratisch/chatgpt-7-k52.md` |
| I.3, Charakteristik 2 | zweite Hasse-Ableitung, ein Profil (Fall A), `rank_3_2_9_of_noCaseA`; der Starrheitsbeweis in fünfzehn Schritten, in fünf Gruppen | `paket-11/bericht-11.md`, `erkundung/fable-char2/fable-char2-k52-antwort.md`; die Berichte `paket-a9-a` bis `paket-a9-o`; `codex-astra-a9-lean-bauplan.md` |
| I.4, eigene Einträge | alle acht früheren Einträge geben bei m = 9 höchstens 44 | `pruefvermerke/README.md` (B-034 bis B-045), Palomar-Liste, `lit/WACHE.md` |
| I.5, Werkzeuge | Lean `v4.36.0`, Mathlib `fc4f59e5…` | `lean/lean-toolchain`, `lean/lake-manifest.json` |
| I.5, `leanchecker` | 293 Module | S18-01 (`L4C-SUMMARY|checked=293|ok=293`); im Schlusslauf Abschnitt 6 |
| I.5, Final run | Commit und Läufe | Abschnitt 6, nachgetragen nach dem Lauf (Abschnitt 9) |
| I.6 | Modelle je Teil | Tabelle unten |
| I.7 | Belege für m = 7, 8 und 16 | `pruefvermerke/README.md`, `lean/MatMulRank/ChallengePappus.lean` |
| I.8 | Titel und IDs der acht früheren Einträge | Palomar-Liste (nur lesend) |

Offen bleibt nur „Red-team readings“ in I.5.

### Herkunft je Teil (I.6)

„Prosa“ ist der mathematische Entwurf, „Lean“ der Lean-Beweis.

| Teil | Prosa | Lean | Gelesen in |
|---|---|---|---|
| untere Schranke bei 2 ≠ 0 (Pakete 4 bis 7) | ChatGPT: `chatgpt-7-k52.md` (Kopf „ChatGPT, 2. Dezember 2026“); Lean-Bauplan `bauplan-k52-m9.md` aus dem ChatGPT-Chat | Codex (OpenAI). `LOG.md` nennt das Modell „Sol“ ohne Fassung | `LOG.md` Zeilen 1440–1444 (PR 402, „Codex, Stufe high“, Überschrift „Sol über Codex“) und 1469–1473 (PR 404, nach `bauplan-k52-m9.md`); Commits `be8c0db` (Paket 5) und `596dd71` (Paket 7) |
| Charakteristik 2, Rückführung auf Fall A (Paket 11) | Claude Fable 5.2: `erkundung/fable-char2/fable-char2-k52-antwort.md` | Claude Code, Opus 5.5 | `erkundung/fable-char2/pruefung-fable-char2-k52.md` Zeile 5 (Fable 5.2 über die Claude Console); Commit `2e3e22a` mit Trailer „Claude Opus 5.5“ |
| Charakteristik 2, Ausschluss von Fall A (Pakete a9-a bis a9-o) | ChatGPT: die Dateien `erkundung/char2-allgemein/claude/chatgpt-a9-*.md` (z. B. `chatgpt-a9-globaler-starrheitssatz.md`, `chatgpt-a9-q2-abhaengigkeit.md`, Kopf „ChatGPT im Abo“); Gegenlesung Claude Fable 5.2 (`fable-gegenlesung-a9-starrheitssatz.md`, Modell `claude-fable-5-2`) und Gemini 4 Neon (`neon-gegenlesung-a9-starrheitssatz.md` und `-teil2.md`, Gemini-App); Lean-Bauplan GPT 6.2 Astra in Codex (`codex-astra-a9-lean-bauplan.md`) | Claude Code, Opus 5.5, alle fünfzehn Schritte | `erkundung/char2-allgemein/claude/auftrag-astra-a9-lean-bauplan.md` („GPT 6.2 Astra als Coding-Agent in Codex“); Commits der Pakete a9-a bis a9-m und a9-o (`3924d43`, `997adb9`, `998fa98`, `4ed8b74`, `491d77a`, `7ecdab5`, `56c6164`, `cdb593e`, `984d8db`, `5eff1fe`, `0ec3f16`, `d28e556`, `5db1ff2`, `9860814`), je mit Trailer „Claude Opus 5.5“; Paket a9-n als Squash `bfa4450` (PR 1070), dessen Commit denselben Trailer trägt; `LOG.md` Zeile 5675 („Claude Code (Opus) für Paket A“) |
| Obergrenze (Paket 8, `Upper3x2x9.lean`) | Hopcroft und Kerr | Codex (OpenAI), „Sol“ laut `LOG.md` | `LOG.md` Zeilen 1488–1492 (PR 407, Überschrift „Sol über Codex“); im Hauptbaum seit Stufe 16 |
| Zusammenführung, Aussagen- und Lösungsdatei | — | Claude Code, Opus 5.5 | Paket a9-o (Commit `9860814`), `lean/prosa/s18_01_portierung.md` |

Die Fassung von „Sol“ ist in den Quellen nicht vermerkt. I.6 und die YAML nennen „Codex (OpenAI; the project log names the model Sol, without version)“.

### Abweichung von der Rohfassung: I.7

Die Rohfassung sagt: „The cases 10 ≤ m ≤ 15 are open.“ Das ist falsch, und ich habe es nicht übernommen.

- Der Eintrag PALOMAR-2026-12-16-000056 (B-043, geprüft) enthält `ranks_13_to_15` in `lean/MatMulRank/ChallengePappus.lean` (Zeile 116): Über jedem Körper mit einem Element `a ≠ 0, 1`, also mit mindestens drei Elementen, sind die Ränge für m = 13, 14, 15 gleich 64, 69 und 74, also kleiner als 5m.
- `rank_16` (Zeile 111) hat keine Voraussetzung an den Körper: Der Rang bei m = 16 ist 79 über jedem Körper.
- `upper_floor16` (Zeile 121) gibt für jedes m ≥ 3 und jeden Körper `tensorRank K 3 2 m ≤ 5 * m - m / 16`, also weniger als 5m für jedes m ≥ 16.

Fassung 2 sagt deshalb: Gleichheit mit 5m für 3 ≤ m ≤ 9; keine Gleichheit über jedem Körper für jedes m ≥ 16; für 13 ≤ m ≤ 15 keine Gleichheit über jedem Körper mit mindestens drei Elementen; offen sind 10 ≤ m ≤ 12. Der Fall 13 ≤ m ≤ 15 über `F₂` bleibt in diesem Satz unerwähnt, wie in der Rohfassung. Das beantwortet auch den Hinweis in Teil II, die Angabe zu m = 16 abzugleichen.

### Weitere Prüfungen

- I.4 „Our earlier entries“: Ich habe die Aussage für alle acht Einträge geprüft und die Begründung angefügt (zwei andere Formate, die Familien enthalten m = 9 nicht, m = 7 und 8 geben nach Substitution 41 und 43, die Steigungsschranken 44). Kein Widerspruch zur Rohfassung.
- Teil II ist zeichengleich mit der Rohfassung.

## 5. YAML (Schritt 3)

`lean/palomarRankNine/formalization.yaml`, über #1786:

- `project.name`: „The tensor rank of 3x2 by 2x9 matrix multiplication is 45 over every field“.
- `project.description` (7 312 Zeichen): Abstract, Setting, Aussage, Methoden, Verhältnis zu früheren Arbeiten, KI-Herkunft, offene Fragen, aus Teil I. Nur ASCII außer „Bläser“.
- `sources`: die eigene Quelle mit den Beitragenden aus I.6; Yang (v3, Satz 1; keine Datei benutzt); Hopcroft–Kerr (doi:10.1137/0120004; keine Datei oder Tabelle kopiert, daher keine Lizenz anwendbar); Bläser 1999; Shitov; Ivanov (`mmfield`); Lille-Katalog. Tsyganov habe ich nicht aufgenommen, weil Teil I ihn nicht nennt.
- `related_formalizations`: die acht früheren Einträge.
- `automation`: Claude Code (Opus 5.5); Codex mit GPT 6.2 Astra und „Sol“; sonstige (ChatGPT, Claude Fable 5.2, Gemini 4 Neon, Begleitchat).
- `review.reviewers`: Prüfer-Sitzung, GPT 6.2 Sol, Red Team als `TO FILL`.
- `review.notes`: LEAN, RUNS (S18-01), FINAL RUN (jetzt gefüllt, Abschnitt 9), STATEMENT CHECK, DECOMPOSITION, LITERATURE, RED TEAM (`TO FILL`).
- Die Kennzeichnung „DRAFT“ ist entfernt; der Kopfkommentar nennt als offen nur die Red-Team-Runde.
- `yaml.safe_load` lädt die Datei.

## 6. Schlusslauf (Schritt 5)

**Commit des Schlusslaufs:** `9a61d1eb2b9d934271d58f07184fea7539b8a1ef`, Kopf von `stufe18` nach dem Merge von #1786 (02:14:43 UTC). Alle vier Läufe haben diesen Commit geprüft. Die Logs geben ihn aus (`commit:`, `CHECKED COMMIT:` bzw. `GITHUB_SHA:`).

Lean build, Second run und Comparator hat der Push auf `stufe18` gestartet. Second run B-016 hat beim Push keinen Pfadfilter getroffen. Ich habe ihn von Hand gestartet (`workflow_dispatch`, `ref=stufe18`), er lief auf demselben Commit.

Die Ergebnisse stammen aus den Job-Logs, abgerufen über die REST-Schnittstelle von GitHub.

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build (`lean-project.yml`) | 50712901122 | 156487246670 „Build lean/ and report axioms“ | Erfolg, 02:14–02:27 UTC |
| Comparator (`comparator.yml`) | 50712901112 | 156487246671 „stage 18 pair“; 156487246652 „earlier pairs“; 156487246602 „stage 16 pair“; 156487246327 „stage 17 pair“ | Erfolg, alle vier Jobs, 02:14–02:48 UTC |
| Second run (`zweitlauf.yml`) | 50712901123 | 156519185640 „Fresh build, lean4checker, axioms“ | Erfolg, 03:42–06:12 UTC |
| Second run B-016 (`zweitlauf-b016.yml`, von Hand) | 50712970753 | 156487465621 „Check fresh statement file“ | Erfolg, 02:15–02:18 UTC |

### Lean build (Lauf 50712901122)

- **Definitionsblock und Kopf** der Aussagen-Datei: gleich denen von `MatMulRank/Definitions.lean`. Zeile `S18-STATEMENT|MatMulRank/ChallengeRankNine.lean|lines=95|bytes=4016|sorry tokens=2`.
- **Palomar-Regeln über das ganze Repo:** `PALOMAR-RULES|OK|623 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`. Jede `.lean`-Datei hat den `module`-Kopf und höchstens 10 000 Zeilen.
- **Die 31 portierten Dateien** sind zeichengleich mit ihren Quellen unter `erkundung/steigung-150-31/lean/`: 31 Zeilen `PORT-COMPARE-S18|…|IDENTICAL`, keine mit `DIFFERS`. Die Vergleiche der früheren Stufen sind ebenfalls grün (19, 13, 6, 42 und 62 Zeilen `IDENTICAL`, keine `DIFFERS`).
- **Bau:** `Build completed successfully (18837 jobs).` Die einzige Warnung zu `sorry` betrifft die Aussagen-Datei (`MatMulRank/ChallengeRankNine.lean:91:8: declaration uses 'sorry'`), wie vorgesehen.
- **`sorry`:** `SORRY-STRICT|OK|0 occurrence(s) outside the statement files`.
- **Axiom-Bericht** (eigene Datei, nur `MatMulRank.SolutionRankNine` importiert):

  ```
  S18-AXIOMS|MatMulRank.rank_three_two_nine_eq_45_all|STANDARD|Classical.choice, Quot.sound, propext
  S18-TOTAL: STANDARD=1
  ```

  Der Bericht über alle Hauptsätze der Bibliothek: `TOTAL: STANDARD=211`.
- **Import-Sperre:** `IMPORT-GUARD-RESULT|OK`. `MatMulRank.SolutionRankNine` wird mit keiner Aussagen-Datei zusammen importiert und mit keiner anderen Lösungsdatei als `MatMulRank.Solution`. Geprüft sind die Lean-Dateien und die Prüfprogramme der Workflows, je Datei eine Zeile `IMPORT-GUARD|…|OK`, darunter `.github/scripts/s18_probe.lean.txt`.
- **Probe** über `ZMod 2`, `ZMod 3` und `ZMod 5`:
  - Programm `.github/scripts/s18_probe.lean.txt`, SHA-256 `b927948cb001029ffca86db04fa6b66a9b351d84845e22d38100d9e1f3886129`.
  - Die Probe hält je Körper fest, ob `2 = 0` gilt, wendet den Satz auf alle drei Körper an und leitet aus der Definition von `tensorRank` ab, dass ein Verfahren der Länge 45 existiert und keines der Länge 44 (`S18Probe.exists_45`, `S18Probe.not_exists_44`).
  - Ergebnis: `PROBE18-EXIT|0`, `PROBE18-AXIOMS|MatMulRank.rank_three_two_nine_eq_45_all|STANDARD`, `PROBE18-RESULT|OK`. Auch `exists_45` und `not_exists_44` hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.

### Comparator (Lauf 50712901112, Paar `ranknine`)

- **Konfiguration:** `lean/comparatorRankNine.json`, SHA-256 `720e34dee60ff19db608817dbe4cda51c96ffe73ca411f123e4c9de896ebb664`.
  - `challenge_module` `MatMulRank.ChallengeRankNine`, `solution_module` `MatMulRank.SolutionRankNine`;
  - `theorem_names`: `MatMulRank.rank_three_two_nine_eq_45_all`;
  - `permitted_axioms`: `propext`, `Quot.sound`, `Classical.choice`.
- **NanoDa:** `nanoda_bin` mit SHA-256 `8241c5e6…ece5a8`, Lean 4.36.0.
- **Lauf A** (`lake comparator`): „nanoda kernel accepts the solution“, „Lean default kernel accepts the solution“, „Your solution is okay!“, `COMPARATOR-RESULT|ranknine|runA|exit=0`. Der Satzname wird exportiert (`COMPARATOR-TARGET|ranknine|MatMulRank.rank_three_two_nine_eq_45_all|EXPORTED`).
- **Lauf B** (eigene Exporte und Richter): `COMPARATOR-RESULT|ranknine|runB|exit=0`, beide Kerne akzeptieren.
  - Export der Aussagen-Datei: 7 621 207 Byte, SHA-256 `4d0bc61b1088706a0489db2362adb9db4adb1f6f4c8f78d39e19006f927269c2`.
  - Export der Lösung: 374 144 827 Byte, SHA-256 `c9bd37a5e99ef3eb20c35ef25da44658170b56f49f4bbf5ac5ffbf9ebed1eab0`.
- **con-ron:** „accepted 36981 declarations (--verified)“, Exit 0.
- **Gegenprobe** ohne `Classical.choice` in `permitted_axioms`: „error: Illegal axiom detected: 'Classical.choice'“, `COMPARATOR-RESULT|ranknine|control|exit=1 (expected non-zero)`, wie vorgesehen.
- **Ergebnis:** `COMPARATOR-SUMMARY|ranknine|MatMulRank.ChallengeRankNine|MatMulRank.SolutionRankNine|OK`.
- Die früheren Paare sind ebenfalls `OK`: `444`, `327`, `fam`, `fam3`, `328`, `slope`, `bundle`, `bundle6313` (Job „earlier pairs“), `pappus` (Job „stage 16 pair“) und `plusone` (Job „stage 17 pair“). Jeder Job nennt den Commit `9a61d1eb` (`CHECKED COMMIT`).

**Laufzeit von NanoDa:**

| Messung | Zeit | Gemessen mit |
|---|---|---|
| Lauf A gesamt (Bau, Export, NanoDa und Lean-Kern) | 9 min 40 s | `time`: `real 9m40.184s` |
| NanoDa allein, Lauf B | 23 s | Zeitstempel der Log-Zeilen, 02:26:45 bis 02:27:08 UTC |
| Lean-Kern, Lauf B | 1 min 31 s | Zeitstempel der Log-Zeilen, 02:27:08 bis 02:28:39 UTC |
| Lauf B gesamt | 2 min 5 s | `time` |
| con-ron | 1 min 2 s | `time` |

In Lauf A gibt das Log die Zeilen erst am Ende gesammelt aus. Getrennte Zeiten für die beiden Kerne gibt es dort nicht. S18-01 hatte für Lauf A 12 min 16 s gemessen, für Lauf B 2 min 23 s.

### Second run (Lauf 50712901123)

Gestartet hat ihn der Push um 02:14 UTC. Der Job lief erst um 03:42 UTC an: Die Concurrency-Gruppe `zweitlauf-refs/heads/stufe18` (`cancel-in-progress: false`) hielt ihn zurück, bis der Lauf 50709059008 für den vorherigen Kopf `8eb2e64a` um 03:41:57 UTC fertig war (Erfolg). Den habe ich nicht gestartet und nicht abgebrochen.

- **Ausgangslage:** frischer Checkout, Zeile `CHECKED COMMIT: 9a61d1eb2b9d934271d58f07184fea7539b8a1ef`. Vor dem Bau war kein `.lake/build` vorhanden (`project .lake/build absent before build: OK`).
- **Bau:** frischer Bau der Bibliothek, 03:43 bis 03:55 UTC, `Build completed successfully (18837 jobs).`
- **`leanchecker` über alle Projektmodule:** `L4C-SUMMARY|checked=293|ok=293|failed=0`, 03:55 bis 04:35 UTC. Darunter sind die 31 portierten Module, `MatMulRank.ChallengeRankNine` und `MatMulRank.SolutionRankNine` (je `L4C-RESULT|proj_mods|…|exit=0`).
- **`leanchecker --fresh`:** `L4C-FRESH|MatMulRank.SolutionRankNine|exit=0`. Der Schritt für die Stufe 18 dauerte 28 min 35 s (05:43:44 bis 06:12:19 UTC), bei einer Grenze von 30 Minuten im Workflow (Abschnitt 10). Die zehn früheren Prüfungen mit `--fresh` (`YangBounds.Transponiert444`, `Solution327`, `SolutionFamily`, `SolutionFamily3`, `Solution328`, `SolutionSlope40283`, `SolutionBundle`, `SolutionBundle6313`, `SolutionPappus`, `SolutionPlusOne`) endeten ebenfalls mit Exit 0.
- **Axiome** (eigene Datei, nur `MatMulRank.SolutionRankNine` importiert): `S18-SECOND-RUN-AXIOMS|…|STANDARD` für den Satz und die sechs Zwischenaussagen:
  - `MatMulRank.rank_three_two_nine_eq_45_all`;
  - `YangBounds.Upper3x2x9.rank_three_two_nine_le_45`, `YangBounds.rank_3_2_9`, `YangBounds.rank_3_2_9_of_noCaseA`, `YangBounds.noCaseA_charTwo`, `YangBounds.rank_3_2_9_all`, `MatMulRank.rank_three_two_nine_eq_all`.
- **Abhängigkeitsprogramm der Stufe 18:** Programm-SHA-256 `fa9441700fb774654d1de9f8c2f7e0a2bebeceb12ea0aee91088dabcfd624556`, `DEPS-ALL-END` vorhanden. `DEPS-CLOSURE`: 2492 Projektkonstanten erreicht, davon 2052 Sätze. `DEPS-MODULES`: 130 geladen, 92 erreicht, 38 nicht erreicht. `DEPS-TOTAL`: 1684 benutzt, 905 nicht benutzt. Die Abhängigkeitsprogramme der Stufen 13 bis 17 liefen ebenfalls durch; ihre Zahlen für die Stufe 17 sind dieselben wie in `lean/prosa/s17_abhaengigkeiten.md`.
- Die Dauer des ganzen Jobs: 2 h 30 min. Grenze des Jobs im Workflow: 210 Minuten.

### Second run B-016 (Lauf 50712970753)

- Frischer Checkout von `9a61d1eb` (`GITHUB_SHA: 9a61d1eb2b9d934271d58f07184fea7539b8a1ef`).
- Die frische Aussagen-Datei `Zweitlauf/B016Aussage.lean` (SHA-256 `8f835bf0a08c543c7e61d1ed7960bf7ca6ca2d622112835d2cafa28a5c0eab51`) wird mit `lake env lean` geprüft.
- `B016Aussage.rank_four_two_four_ge_26` und `YangBounds.Transponiert444.rank_four_two_four_ge_26` haben denselben Typ.
- Beide hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab. Ergebnis: Erfolg.

## 7. Abhängigkeitsliste (Schritt 6)

`lean/prosa/s18_abhaengigkeiten.md`, aus den Zeilen `DEPS-…` des Second run 50712901123 (Job 156519185640) auf `9a61d1eb`.

- Das Artefakt `s18-dependencies` (17 516 Byte) war aus der Arbeitsumgebung nicht abrufbar. GitHub leitet auf einen Blob-Speicher weiter, den das Netz dieser Sitzung nicht freigibt (Proxy 403). So war es auch in S17-05. Die Zeilen stammen deshalb aus dem Job-Log, das dieselbe Ausgabe enthält (`tee` in die Datei des Artefakts).
- Ein Skript hat daraus die Tabellen gebaut und dabei geprüft: `DEPS-ALL-END` vorhanden; je Datei Zahl der `DEPS-DECL` gleich `used`, `used + unused` gleich `declarations`; Summen gleich `DEPS-TOTAL`; erreichte und nicht erreichte Dateien gleich `DEPS-MODULES` und zusammen 130; jede der 31 portierten Dateien geladen.
- Format wie `lean/prosa/s17_abhaengigkeiten.md`, auf einen Satz zugeschnitten: Herkunft, Was gezählt wird, Übersicht, die 31 portierten Dateien mit Quelle, alle erreichten Dateien, die nicht erreichten Dateien, die benutzten Deklarationen je Datei und das Programm im Wortlaut. Den Abschnitt „Je Satz“ der Stufe 17 gibt es nicht, weil es nur einen Satz gibt.
- 30 der 31 portierten Dateien werden erreicht. `SmallRanks.lean` ist nur über einen Import von `SmallRanksNine.lean` geladen. Das hat S18-01 schon gemeldet.

## 8. Übersicht (Schritt 7)

`lean/palomarRankNine/OVERVIEW.md` (englisch):

- die Aussage im Wortlaut der Aussagen-Datei, mit Namensraum, und die Definition von `tensorRank` und `BilinearAlgorithm`;
- der Gültigkeitsbereich: das eine Format `⟨3,2,9⟩`, jeder Körper;
- der Link auf den Satz in `ChallengeRankNine.lean` (Zeile 91) und auf den Beweis in `SolutionRankNine.lean` (Zeile 45), am Commit des Schlusslaufs;
- eine Tabelle der entscheidenden Lemmata mit Links: Brücke `tensorRank_eq_yangBounds`, Obergrenze `Upper3x2x9.rank_three_two_nine_le_45`, untere Schranke bei 2 ≠ 0 `rank_3_2_9`, Rückführung `rank_3_2_9_of_noCaseA`, Charakteristik 2 `noCaseA_charTwo`, Zusammenführung `rank_3_2_9_all`;
- je Teil ein Absatz, der den Lean-Beweis nachzeichnet, mit Links auf die benutzten Lemmata (`Upper3x2x6.tensor_identity`, `algorithmThree`, `nine_algorithm_length_bound`, `YangN3.yang_theorem_one_proof`, `Fam.frame_gen`, `exists_moving_frame`, `nine_short_profiles`, `exclude_nine_short_scaled`, `zero_d_quadratic_bound`, `nine_short_profile_any`, `nine_short_scaled_caseA`, `NoCaseA`, `Rigid.noCaseA_iff`, `Rigid.diagonal_witness`, `Rigid.caseA_contradiction`).

Namen und Zeilen habe ich in `lean/` am Commit `9a61d1eb` nachgesehen. Die Absätze folgen den Lean-Quellen (Beweise und Docstrings); was dort steht, ist Prosa und nicht von Lean geprüft, und die Übersicht sagt das.

## 9. Nachträge

- **`formalization.yaml`**, Absatz „FINAL RUN“ in `review.notes`: Commit, Läufe und Ergebnisse aus Abschnitt 6, mit Verweis auf diesen Bericht. `yaml.safe_load` lädt die Datei.
- **Eintragstext Fassung 2**, I.5 „Final run“: Commit, die vier Läufe und die Verweise auf diesen Bericht und die Abhängigkeitsliste, als Commit `e7b10e9a` auf dem Zweig von #1787.

## 10. Abweichungen

Gegenüber dem Auftrag fehlt kein Lauf. Alle Läufe des Schritts 5 liegen auf `9a61d1eb` und sind grün. Es gibt folgende Abweichungen und Auffälligkeiten:

1. **I.7 der Rohfassung nicht übernommen** (Abschnitt 4): „The cases 10 ≤ m ≤ 15 are open“ ist falsch; Fassung 2 nennt die Belege für 13 ≤ m ≤ 15 und m ≥ 16.
2. **Zeitpunkt des Second run:** Er startete wegen der Concurrency-Gruppe 88 Minuten nach dem Push (Abschnitt 6). Er lief trotzdem auf demselben Commit.
3. **Second run B-016 von Hand angestoßen.** Der Push-Auslöser dieses Workflows greift nur bei Änderungen an seinen eigenen Pfaden, und die gab es nicht. Der Auftrag sieht das Anstoßen von Hand so vor.
4. **`leanchecker --fresh` auf `SolutionRankNine` nahe an der Grenze:** 28 min 35 s bei einer Grenze von 30 Minuten je Schritt. In S18-01 waren es 24 min 31 s. Der Schritt ist grün; ein langsamerer Läufer könnte die Grenze reißen. Den Workflow habe ich nicht geändert.
5. **Dauer der Läufe:** Der Job des Second run dauerte 2 h 30 min, der Schritt „leanchecker over every project module“ 40 min. Ob Läufe in Actions unter Regel 15 („Rechenblöcke dauern höchstens 30 Minuten“) fallen, entscheide ich nicht. Ich melde die Dauer.
6. **Abhängigkeitsliste aus dem Job-Log** statt aus dem Artefakt (Abschnitt 7), wie in S17-05.
7. **Links der Übersicht:** Sie zeigen auf den Commit des Schlusslaufs, wie der Auftrag es verlangt. Der zweite Pull Request ändert keine `.lean`-Datei, also stimmen Links und Zeilennummern auch am Kopf danach.
8. **Lizenzangaben in der YAML:** Das Projekt steht unter `license: Apache-2.0`. Die Quellen haben kein eigenes Feld für eine Lizenz; der Text der Quelle sagt es: Von Yang ist keine Datei benutzt. Von Hopcroft–Kerr ist keine Datei und keine Tabelle kopiert; die Lean-Tabellen folgen der Konstruktion über die eigene Datei `verfahren/3x2x6-r30-hk71.json`, also gilt keine fremde Lizenz.
9. **Red Team:** Es bleibt `TO FILL` (Kopfkommentar, `review.reviewers`, Absatz „RED TEAM“ in `review.notes`, I.5 des Eintragstexts).

## 11. Verbrauch

- Eine Claude-Code-Sitzung.
- Keine Subagenten, keine Fremdmodell-Anfragen.
- Selbst angestoßen: ein Lauf von Hand, Second run B-016. Die übrigen Läufe startete der Push des Merges.
- Rechenblöcke: lokal keiner. Die Läufe in Actions: siehe Abschnitt 6.

## 12. Nachtrag (S18-08, 21.12.2026): Läufe nach den Red-Team-Korrekturen

Kopf von `stufe18` nach den Korrekturen aus der Red-Team-Runde und dem Sprach-Check: `a907fa1de0260a451e708ae390b8881eee291faa`, der Merge von Pull Request 1847. Gegenüber `9a61d1eb` sind dort nur `lean/palomarRankNine/formalization.yaml`, `lean/palomarRankNine/OVERVIEW.md`, `lean/prosa/s18_06_schlusslauf.md` und `lean/prosa/s18_abhaengigkeiten.md` geändert; keine `.lean`-Datei (`git diff --stat 9a61d1eb a907fa1 -- '*.lean'` ist leer).

| Workflow | Lauf | Job | Ergebnis |
|---|---|---|---|
| Lean build (`lean-project.yml`) | 50787696525 | 156729803472 „Build lean/ and report axioms“ | Erfolg, 11:11–11:23 UTC |
| Comparator (`comparator.yml`) | 50787696514 | 156729804023 „stage 18 pair“; 156729804206 „earlier pairs“; 156729803766 „stage 16 pair“; 156729804280 „stage 17 pair“ | Erfolg, alle vier Jobs, 11:11–11:40 UTC |
| Second run (`zweitlauf.yml`) | 50787696495 | 156800901792 „Fresh build, lean4checker, axioms“ | Erfolg, 13:14–15:25 UTC |
| Second run B-016 (`zweitlauf-b016.yml`, von Hand) | 50787760314 | 156730035098 „Check fresh statement file“ | Erfolg, 11:11–11:14 UTC |

- **Axiome:** Der Lean build meldet für `MatMulRank.rank_three_two_nine_eq_45_all` wie auf `9a61d1eb` die Axiome `propext`, `Classical.choice` und `Quot.sound`.
- **Wartezeit des Second run:** Er stand wegen der Concurrency-Gruppe bis 13:14 UTC auf „pending“, hinter dem Second run auf dem vorigen Kopf `24c356fd` (Lauf 50768430753, Erfolg). Er lief auf `a907fa1`.
- **`leanchecker --fresh` auf `SolutionRankNine`:** 28 min 50 s (14:56:36–15:25:26 UTC) bei einer Grenze von 30 Minuten je Schritt; vergleiche Abschnitt 10, Punkt 4. Den Workflow habe ich nicht geändert.
- **Läufe auf `24c356fd`:** Die Läufe auf dem Kopf nach Pull Request 1838 sind hier nicht als Schlusslauf eingetragen, weil danach noch die Sprachfassung des Abstracts in der YAML folgte (Pull Request 1847).
