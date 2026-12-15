Außerhalb der Stufen, ungeprüft, kein Status.

# Entwurf: Stufe 17 (m = 9 und Yang + 1 im Hauptbaum), schlanke Stufe ohne Orchestrator

Entwurf des Begleitchats vom 14.12.2026 für eine Protokollversion nach Stufe 16. Er gilt erst, wenn Justus ihn freigibt und die Änderungen an `PROTOKOLL.md` und `CLAUDE.md` selbst mergt. Der Begleitchat ändert keine der beiden Dateien. Vorbild sind der Abschnitt „Stufe 16“ und „Rollen in Stufe 16“ in `PROTOKOLL.md` sowie `erkundung/stufe16-protokollentwurf.md`. Marken: Der Entwurfstext ist **hergeleitet (Prosa)** als Vorschlag; die Dateizahlen unter „Ausgangslage“ sind **hergeleitet (Rechnung des Begleitchats)** aus den Importzeilen auf `main` (Merge von #1161); Stellen mit **offen** entscheidet Justus.

## Neuer Abschnitt für Abschnitt 3: Stufe 17

### Stufe 17: R(⟨3,2,9⟩) = 45 und Yang + 1 für ⟨n,2,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.xx. Stufe 17 beginnt mit seiner Startnachricht, frühestens wenn diese Version auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft zwei Ziele nach 5.1 und stellt jedes in eine eigene Aussagen-Datei, die je ein eigener Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff, sucht kein Verfahren und schreibt keinen Beweis neu.

**Ausgangslage.**

- Ziel A: `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean` (Paket O, PR #1094) mit `MatMulRank.rank_three_two_nine_eq_all`. Gebaut wird es bisher nur in Actions über `erkundung-pakete.yml` und `erkundung/steigung-150-31/lean/paket-a9-module.txt`. Der transitive Abschluss der Importe enthält 30 Dateien unter `erkundung/`, die noch nicht unter `lean/YangBounds/` liegen (Pakete 5, 7, 11, A bis N), zusammen rund 13.400 Zeilen, die längste 1.140 Zeilen. Die Obergrenze 45 kommt aus `lean/YangBounds/Upper3x2x9.lean` (`rank_three_two_nine_le_45`), das schon im Hauptbaum liegt.
- Ziel B: `erkundung/n2n/lean/paket-rechteck/` (PR #1159) mit `rectangle_rank_ge`. Das Rechteck importiert das Quadrat (`RectGeneric` → `SquareGeneric`, `RectEnd` → `SquareEnd`). Der Abschluss enthält 11 Dateien unter `erkundung/` (sechs `Rect*`, fünf `Square*`, ohne die Aussagen- und Lösungsdateien der Pakete), zusammen rund 2.600 Zeilen. Gebaut wird er bisher über `erkundung-n2n.yml`.
- Aussagen-Abgleich vorhanden nur außerhalb der Stufen: für B durch ChatGPT im Abo (`erkundung/n2n/chatgpt-aussagenabgleich-rechteck.md`), für A keiner. Beides gilt in der Stufe nicht als gegeben.

**Ziel.** Lean-Sätze im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`, ohne Bedingung an den Körper:

- **A** (Aussagen-Datei `ChallengeNine.lean`): Für jeden Körper K gilt R_K(⟨3,2,9⟩) = 45. Satzname nicht `rank_three_two_nine_eq_all`, weil `RankNineAllO.lean` diesen Namen in `MatMulRank` schon vergibt und die Lösungsdatei diese Datei importieren muss; Vorschlag: `rank_3_2_9_eq_45`. Wahlweise dazu die Fassung über Verfahren (jedes bilineare Verfahren für ⟨3,2,9⟩ hat mindestens 45 Produkte), nach dem Muster von `rectangle_rank_ge_algorithm`.
- **B** (Aussagen-Datei `ChallengeRect.lean`): die vier Satzköpfe aus `erkundung/n2n/lean/paket-rechteck/RectStatements.lean` zeichengleich, also `rectangle_rank_ge`, `rectangle_rank_ge_algorithm`, `rectangle_yang_plus_one` und `rectangle_square_case`, je für jeden Körper K und 5 ≤ n ≤ m.

Jede Aussagen-Datei bleibt unter 300 Zeilen. Formulierung nach außen: für A „R(⟨3,2,9⟩) = 45 über jedem Körper“, für B „Yangs Satz 2 plus eins für alle m ≥ n ≥ 5“, nicht „in Yangs ganzem Bereich“ (n = 4 fehlt).

**Charakteristik.** Keiner der Sätze hat eine Körperbedingung. Zum Schlusslauf gehört je Ziel eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5` als Schritt im Workflow, nach dem Vorbild von `.github/scripts/s16_probe.lean.txt`. Für A ist die Probe über `ZMod 2` die wichtigste, weil der Fall A in Charakteristik 2 der neue Teil ist.

**Portierung.**

- Ein Programm bestimmt aus den Importen je Ziel die Liste aller nötigen Dateien unter `erkundung/` (transitiver Abschluss) und schreibt sie mit SHA-256 in den Start-Eintrag. Für A gehört `RankNineAllO.lean` selbst dazu.
- Die Dateien kommen zeichengleich nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet. Die Aussagen- und Lösungsdateien der Pakete (`RectStatements`, `RectSolution`, `SquareStatements`, `SquareSolution`) werden nicht portiert.
- Alle übrigen Dateien unter `lean/` bleiben unverändert. Ein Schritt im Workflow vergleicht jede portierte Datei mit ihrer Quelle.
- Verlangt der Bau eine Änderung, ist das eine Abweichung (wie in Stufe 15 und 16).
- Kein `native_decide`, keine eigenen Axiome. Jede `.lean`-Datei braucht den `module`-Kopf und höchstens 10.000 physische Zeilen (Anforderung von Palomar). Nach der Vorabrechnung erfüllen alle 41 Dateien beides.
- Startbedingung: Der letzte Lauf von `erkundung-pakete.yml` (für A) bzw. `erkundung-n2n.yml` (für B) auf `main` ist grün. Sonst ruht das betroffene Ziel, das andere läuft weiter.

**Neue Dateien.** Je Ziel vier:

- A: `lean/MatMulRank/ChallengeNine.lean`, `lean/MatMulRank/SolutionNine.lean`, `lean/comparatorNine.json`, `lean/palomarNine/formalization.yaml`
- B: `lean/MatMulRank/ChallengeRect.lean`, `lean/MatMulRank/SolutionRect.lean`, `lean/comparatorRect.json`, `lean/palomarRect/formalization.yaml`

Jede Aussagen-Datei enthält den Block der gemeinsamen Definitionen zeichengleich und die Sätze ihres Ziels mit `sorry`, nur Lean-Kern und Mathlib. Die Lösungsdateien setzen nur vorhandene Sätze zusammen. **offen:** ob `ChallengeRect.lean` der Inhalt von `RectStatements.lean` zeichengleich sein darf (Vorteil: der vorhandene Abgleich passt genau; Nachteil: der Kommentar verweist auf Pfade unter `erkundung/`). Vorschlag: Satzköpfe zeichengleich, Kopfkommentar neu.

**Verfahren nach 5.2.** Entfällt. Keines der Ziele stützt sich auf ein neues Verfahren; die Obergrenze 45 liegt mit `Upper3x2x9.lean` schon im Hauptbaum, und B ist eine reine Untergrenze.

**Aussagen-Abgleich.** Je Ziel zwei Leser, unabhängig voneinander: ein Prüfer (frische Sitzung, Positivliste) und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe als Batch. A und B gehen in getrennten Aufträgen und getrennten Anfragen hinaus. Jeder Leser urteilt über jeden Satz für sich. Herkunft, Vorgeschichte und andere Urteile werden nicht mitgegeben, auch nicht der ChatGPT-Abgleich zu B. Bestätigt ein Leser einen Satz nicht, wird für dieses Ziel angehalten und Justus gefragt; das andere Ziel läuft weiter.

**Literaturwache** nach Abschnitt 7, mit je einer Zusatzfrage:

- A: Ist R(⟨3,2,9⟩) = 45 (oder für eine Permutation des Formats) über einem Körper der Charakteristik 2 bekannt, oder ein Verfahren mit 44 Produkten über irgendeinem Körper?
- B: Ist eine Untergrenze von mindestens (n+2)m + n − 2 für R(⟨n,2,m⟩) mit n ≥ 5 (oder eine Permutation des Formats) bekannt, auch in einer neueren Fassung von arXiv:2609.14393?

Vorarbeit ohne Status: `erkundung/n2n/chatgpt-literaturwache-2026-12-14.md`, `erkundung/literatur/`.

**Abbruchregel 3.** Sie greift für A, wenn eine fremde Arbeit R(⟨3,2,9⟩) = 45 über jedem Körper oder ein Verfahren mit 44 Produkten enthält; für B, wenn eine fremde Arbeit die Schranke aus `rectangle_rank_ge` für alle 5 ≤ n ≤ m oder mehr enthält. Sie hält nur das betroffene Ziel an. Dann wird Justus gefragt.

**Schlusslauf.** Je Ziel auf einem Commit von `stufe17`: Bau, Axiom-Bericht, Zweitlauf und Comparator mit NanoDa wie im Workflow `comparator.yml`, der Vergleich jeder portierten Datei mit ihrer Quelle und die Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`. Beide Paare aus Aussagen- und Lösungsdatei stehen in der Schleife des Comparators, mit allen Namen und mit Gegenprobe. Dazu je Ziel eine Abhängigkeitsliste (`lean/prosa/s17_abhaengigkeiten_nine.md`, `lean/prosa/s17_abhaengigkeiten_rect.md`) nach dem Muster von Stufe 16. Sie setzt keinen Status und ändert keine Lean-Datei.

**Zweig.** Sammelzweig `stufe17` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Red-Team (vor der Einreichung, nach dem Schlusslauf).** **offen, Vorschlag des Begleitchats, braucht die Zustimmung von Justus:** ein Leser je Ziel statt drei. Vorschlag: Gemini 4 Neon über Antigravity (Modell und Reasoning-Stufe „hoch“ im Auftrag genannt), getrennt für A und B. Begründung: Beide Ziele sind eine einzige, kurze Aussage ohne Körperfallunterscheidung und ohne Grenzwert; der Aussagen-Abgleich nach 5.1 hat schon ein Fremdmodell aus der OpenAI-Familie, Neon bringt eine dritte Familie dazu und kostet keine Bridge-Anfrage. Rückfall: Findet Neon etwas, das nicht klar korrigiert oder begründet werden kann, kommt für dieses Ziel ein zweiter Leser dazu (GPT Astra über die Bridge, nach Freigabe der einzelnen Anfrage). Gelesen werden Aussagen-Datei, Lösungsdatei, `formalization.yaml` und Eintragstext. Die Frage lautet wie in Stufe 16: Wo sagt der Text mehr als die Lean-Aussage, wo ist eine Aussage leer, trivial oder anders, als sie gelesen wird, und was würde ein kritischer Gutachter beanstanden? Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet, mit Korrektur oder Begründung. Das Red-Team setzt keinen Status. Eingereicht wird erst, wenn Justus nach den Antworten freigibt.

**Fertig, wenn:** je Ziel, getrennt: jeder Satz des Ziels nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder Abbruchregel 3 für das Ziel greift. Die Stufe endet, wenn beide Ziele so abgeschlossen sind oder das Budget erschöpft ist. Dann folgt ein Bericht.

**Budget.** Höchstens acht Claude-Code-Sitzungen (Portierung, Lean-Dateien, je Ziel ein Prüfer für den Aussagen-Abgleich, Schlusslauf, Nacharbeit). Fremdmodell: je eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich von A und von B, also zwei über die Bridge. Neon läuft über Antigravity. Höchstens eine weitere Bridge-Anfrage, nur für den Rückfall im Red-Team. Jede Anfrage gibt Justus einzeln frei.

## Neuer Unterabschnitt für Abschnitt 4: Rollen in Stufe 17

Wie in Stufe 16. In Stufe 17 gibt es keinen Orchestrator-Chat. An seine Stelle treten:

- **Koordination durch den Begleitchat.** Er schreibt die Aufträge, legt Positivlisten fest, rechnet nach und führt Logbuch. Er prüft nicht nach 5.1, setzt keinen Status, mergt nicht und ändert nichts unter `lean/`, `PROTOKOLL.md` oder `CLAUDE.md`.
- **Aufträge** an frische Claude-Code-Sitzungen. Portierungs- und Lean-Aufträge dürfen die Dateien unter `lean/` und `.github/` ändern, die ihr Auftrag nennt.
- **Prüfer** sind frische Sitzungen mit Positivliste nach Abschnitt 4. Sie lesen nur Abschnitt 5 von `PROTOKOLL.md` und ihre Liste. Ihren Prüfvermerk legen sie unter `pruefvermerke/` ab.
- **Status setzt Justus**, je Ziel getrennt. Er nennt dem Begleitchat Wortlaut und Datum. Der Begleitchat überträgt den Eintrag als Schreibhand in `STATUS.md` und `pruefvermerke/README.md`, mit Verweis auf den Prüfvermerk.
- **Merge** nur durch Justus.

## Nötige Änderungen an bestehenden Stellen

- Abschnitt 6: „In Stufe 16 gibt es keine Runden …“ auf die Stufen 16 und 17 erweitern; in Abbruchregel 2 Stufe 17 zu den Stufen ohne Stillstandsregel nehmen; Hinweis „In Stufe 16 meldet er es dem Begleitchat“ auf Stufe 17 erweitern.
- Abschnitt 11.4 und `CLAUDE.md` (Orchestrator-Abschnitt): Zusatz, dass Stufe 17 ohne Orchestrator nach den Rollen oben läuft.
- `CLAUDE.md` Regel 2: Portierungs- und Lean-Aufträge der Stufe 17 aufnehmen.
- `CLAUDE.md` Regel 3: Sammelzweig `stufe17` aufnehmen.
- `CLAUDE.md` Regeln 4, 6 und 14: „In Stufe 16“ auf die Stufen 16 und 17 erweitern.
- `CLAUDE.md`, Liste der ungeprüften Texte: `erkundung/n2n/` (Prosa, Abgleiche, Lesenotizen) und diesen Entwurf aufnehmen.

## Offen

**offen** — Satzname für A und ob die Verfahrensfassung dazugehört; ob `ChallengeRect.lean` zeichengleich aus `RectStatements.lean` übernommen wird; das schlanke Red-Team; die Nummern B-044 ff. und ob A oder B zuerst eingereicht wird; die Versionsnummer des Protokolls.

## Ergänzung vom 15.12.2026: Reihenfolge der Einträge und n = 4

**Vorschlag, braucht die Zustimmung von Justus.** Palomar nimmt je Repo nur eine Einreichung gleichzeitig an. Reihenfolge damit:

1. B-043 (wartet auf die ID).
2. Ziel A, R(⟨3,2,9⟩) = 45. Wartet auf nichts.
3. Ziel B wird in Stufe 17 geprüft, aber noch nicht eingereicht. Parallel läuft ein Lean-Strang für ⟨4,2,m⟩ in der Erkundung (`erkundung/n2n/auftrag-opus-lean-n4.md`).
4. Entscheidung, sobald Ziel A registriert ist: Liegt n = 4 bis dahin für alle m ≥ 4 in Lean vor und ist geprüft, geht Ziel B als Bündel „Yang + 1 für alle m ≥ n ≥ 4“ hinaus. Sonst geht Ziel B allein für n ≥ 5, und n = 4 folgt als eigener Eintrag.

Der kritische Teil für das Bündel ist m = 5: R(⟨4,2,5⟩) ≥ 32 ist Prosa, und Lean braucht dort einen Ersatz für die algebraische Geometrie in Satz B (Landkarte, Strang 6).

## Ergänzung vom 15.12.2026, nachmittags: Ziel B für n ≥ 4, beide Ziele parallel

**Vorschlag, braucht die Zustimmung von Justus.** Seit dem 15.12. liegt Yang + 1 für n = 4 vollständig in Lean in der Erkundung vor (`erkundung/n2n/lean/paket-425/C425End.lean`, `paket-n4/N4Small.lean`, B-034). Zusammengesetzt mit dem Rechteck gibt es zwei Bündelsätze:

- `MatMulRank.yang_plus_one_all` (`erkundung/n2n/lean/paket-buendel/`): 4 ≤ n ≤ m ⟹ (n+2)m + n − 2 ≤ R_K(⟨n,2,m⟩); Aussagen-Abgleich ChatGPT bestanden (`erkundung/n2n/chatgpt-aussagenabgleich-buendel.md`).
- `yang_plus_one_symmetric` (`erkundung/n2n/lean/paket-buendel-astra/BundleSymmetric.lean`, Codex/Astra): n, m ≥ 4 ⟹ n·m + n + m + max(n,m) ≤ R_K(⟨n,2,m⟩) + 2, ohne Sortierung und ohne abgeschnittene Subtraktion.

Änderungen am Entwurf:

1. **Ziel B** wird „Yangs Satz 2 plus eins in seinem ganzen Bereich“: Aussagen-Datei `ChallengeYangPlusOne.lean` mit dem symmetrischen Satz und, zeichengleich aus `BundleStatements.lean`, `yang_plus_one_all`. Die vier Rechteck-Satzköpfe entfallen als eigene Ziele. Der transitive Abschluss wird wie bisher vom Programm bestimmt; er umfasst nun zusätzlich die Pakete n4 und 425 (Vorabschätzung: deutlich mehr als 11 Dateien, Zeilen- und `module`-Prüfung neu rechnen).
2. **Optional B′:** R_K(⟨4,2,5⟩) = 32 für jeden Körper mit 2 ≠ 0, sobald die Obergrenze in Lean liegt (`erkundung/n2n/auftrag-opus-lean-425-obergrenze.md`). In Charakteristik 2 bleibt 32 oder 33 offen.
3. **Beide Ziele parallel vorbereiten** bis zur Einreichungsreife (Portierung, Aussagen-Datei, Comparator, Proben über `ZMod 2`, `ZMod 3`, `ZMod 5`, Literaturwache). Die Reihenfolge der Einreichungen entscheidet Justus, sobald B-043 registriert ist. Vorschlag des Begleitchats: B vor A (größere Tragweite, Wettlauf mit Yang, Shitov und Stapleton); A ist länger vorbereitet.
4. **Zweiter Aussagen-Abgleich** für B durch ein Modell außerhalb von Claude und ChatGPT (Antigravity, `erkundung/n2n/auftrag-antigravity-abgleich-buendel.md`), vor der Einreichung.
5. Formulierung nach außen für B: „Yangs Satz 2 plus eins für alle m ≥ n ≥ 4, über jedem Körper“.
