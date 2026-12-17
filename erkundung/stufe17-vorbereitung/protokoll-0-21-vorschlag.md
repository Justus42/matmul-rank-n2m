Außerhalb der Stufen, ungeprüft, kein Status.

# Vorschlag: Protokollversion 0.21 mit Stufe 17 („plus eins für ganze Familien“)

Begleitchat, 16.12.2026, 23:30. Grundlage ist der Entwurf `erkundung/stufe17-protokollentwurf.md` mit dem eingefrorenen Umfang (Nachtrag 23:00). Stufe 16 dient als Vorlage. Die aktuelle Version von `PROTOKOLL.md` ist 0.20, deshalb heißt die neue Version 0.21 und nicht 0.19, wie der Entwurf noch sagt.

Diese Datei ändert nichts. `PROTOKOLL.md` und `CLAUDE.md` werden nur auf ausdrückliche Anweisung von Justus geändert. Dann überträgt der Begleitchat den Text unten wörtlich in einem eigenen Pull Request, und Justus mergt ihn.

**Satznamen sind vorläufig.** Die endgültigen Namen und Dateipfade legt die Aufräumrunde fest (`erkundung/stufe17-vorbereitung/auftrag-opus-aufraeumrunde.md`). Vor der Übertragung werden sie hier nachgetragen.

---

## A. Änderungen an `PROTOKOLL.md`

### A.1 Kopf

Die Zeile „Stand: … · Version 0.20 · …“ wird zu „Stand: <Datum> · Version 0.21 · …“. Die Zeile „Geändert mit Version 0.20: …“ wird ersetzt durch:

> Geändert mit Version 0.21: neu ist Stufe 17 (Abschnitt 3) mit ihren Rollen (Abschnitt 4); Abschnitt 11.4 nennt Stufe 17 neben Stufe 16.

### A.2 Abschnitt 3, Absatz „Stufenwechsel“, am Ende anfügen

> Stufe 17 hat Justus mit Version 0.21 beschlossen. Sie beginnt mit seiner Startnachricht und läuft ohne Orchestrator, nach den Rollen in Abschnitt 4. Nach Stufe 17 wird angehalten.

### A.3 Abschnitt 3, neuer Unterabschnitt nach Stufe 16

> ### Stufe 17: Plus eins für ganze Familien im Hauptbaum
>
> Beschlossen von Justus mit Version 0.21. Stufe 17 beginnt mit seiner Startnachricht, frühestens wenn Version 0.21 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft die Endsätze nach 5.1 und stellt sie in eine gemeinsame Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff und sucht kein Verfahren.
>
> **Ausgangslage.** Das Paket `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` aus der Aufräumrunde fasst die nötigen Lean-Dateien zusammen, mit Bauliste, gemeinsamer Aussagen-Datei und Lösungsdatei. Es stammt aus diesen Paketen:
> - `erkundung/n2n/lean/paket-buendel/` mit `paket-rechteck`, `paket-quadrat`, `paket-n4` und `paket-425` (Yang + 1);
> - `erkundung/format-npm/lean/paket-stapleton/` (Stapleton + 1 und ⟨3,3,m⟩);
> - `erkundung/n2n/lean/paket-425-obergrenze/` (⟨4,2,5⟩ ≤ 32).
>
> Gebaut wird bisher nur in Actions, als Kopie in den Baum `lean/`. Ist das Paket aus der Aufräumrunde bei Stufenstart nicht grün, werden stattdessen die genannten Quellpakete portiert. Alles unter `erkundung/` ist ungeprüft und gilt nicht als gegeben.
>
> **Ziel.** Fünf Lean-Sätze im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`. Die Namen sind vorläufig:
>
> 1. `yang_plus_one_all`: Für jeden Körper und 4 ≤ n ≤ m gilt (n + 2)m + n − 2 ≤ R(⟨n,2,m⟩).
> 2. `stapleton_plus_one_all`: Für jeden Körper, 4 ≤ n ≤ m und p ≥ 3 gilt (n + p)m + n − 1 ≤ R(⟨n,p,m⟩).
> 3. `plus_one_bundle`: Für jeden Körper, 4 ≤ n ≤ m und p ≥ 2 gilt (n + p)m + n − 2 + [p ≥ 3] ≤ R(⟨n,p,m⟩). Das ist eine Folgerung aus 1 und 2.
> 4. `three_three_plus_one_ge_five`: Für jeden Körper und m ≥ 5 gilt 6m + 2 ≤ R(⟨3,3,m⟩).
> 5. `rank_four_two_five_eq_32`: Unter (2 : K) ≠ 0 gilt R(⟨4,2,5⟩) = 32.
>
> R(⟨4,2,4⟩) = 26 über jedem Körper ist B-034 und bei Palomar schon registriert. Der Eintragstext nennt den Satz, die Aussagen-Datei enthält ihn nicht. Sie enthält genau die fünf Sätze und bleibt unter 300 Zeilen.
>
> **Charakteristik.** Jede Körperbedingung steht als Hypothese im Satz, nicht als Instanz. Nur Satz 5 hat eine, nämlich (2 : K) ≠ 0. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5` als Schritt im Workflow, wie in Stufe 16.
>
> **Portierung.** Wie in Stufe 16:
> - Ein Programm bestimmt den transitiven Abschluss der Importe und schreibt ihn mit SHA-256 in den Start-Eintrag.
> - Die Dateien kommen zeichengleich nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet.
> - Alle übrigen Dateien unter `lean/` bleiben unverändert. Ein Schritt im Workflow vergleicht jede portierte Datei mit ihrer Quelle.
> - Verlangt der Bau eine Änderung, ist das eine Abweichung.
> - Kein `native_decide`, keine eigenen Axiome.
> - Jede `.lean`-Datei im Repo braucht den `module`-Kopf und höchstens 10 000 physische Zeilen.
>
> **Neue Dateien.**
> - `lean/MatMulRank/ChallengePlusOne.lean`: Block der gemeinsamen Definitionen zeichengleich, die Sätze des Ziels mit `sorry`, nur Lean-Kern und Mathlib;
> - `lean/MatMulRank/SolutionPlusOne.lean`;
> - `lean/comparatorPlusOne.json`;
> - `lean/palomarPlusOne/formalization.yaml`.
> - `lean/palomarPlusOne/OVERVIEW.md` (englisch). Je Satz des Ziels eine Zeile mit der exakten Aussage, dem Gültigkeitsbereich mit Körperbedingung, dem Link auf den Satz in `lean/` am Einreichungscommit und dem entscheidenden Lemma. Bei den Sätzen 1 und 2 nennt die Übersicht, was beide Beweise gemeinsam nutzen und wo ein eigener Schritt nötig ist. Sie entsteht nach dem Schlusslauf und behauptet nichts, was nicht in Lean steht. Vorbild ist die Veröffentlichung der Lean-Beweise von Alpöge (Hinweis von Dot), in kleiner Form, ohne eigenen Explorer.
>
> **Verfahren nach 5.2.** Die Obergrenze in Satz 5 stützt sich auf eine Zerlegung der Länge 32 (`scheme-2x4x5-r32.json`, Herkunft und Lizenz nach 11.3 im Eintragstext). Lean gilt als eines der beiden Prüfprogramme. Das zweite schreibt eine frische Sitzung in einer anderen Sprache, mit exakter Arithmetik und ohne Einsicht in vorhandene Prüfer. Es prüft dieselbe Datei, über die Prüfsumme festgestellt. Der Zahlbereich wird angegeben.
>
> **Aussagen-Abgleich.** Zwei Leser lesen `ChallengePlusOne.lean` unabhängig voneinander:
> - ein Prüfer (frische Sitzung, Positivliste);
> - eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe.
>
> Jeder Leser urteilt über jeden Satz für sich. Herkunft, Vorgeschichte und andere Urteile werden nicht mitgegeben. Bestätigt ein Leser einen Satz nicht, wird angehalten und Justus gefragt.
>
> **Literaturwache.** Nach Abschnitt 7, mit einer Zusatzfrage zur Neuheitsabgrenzung: Wo sind bekannte Schranken in Teilbereichen gleich stark oder stärker als die Sätze 1, 2 und 4, und über welchen Körpern? Zu prüfen sind mindestens:
> - Bläser 1999 (quadratisch und rechteckig, auch mit Substitution) und Bläser 2003;
> - Landsberg 2014 (über ℂ);
> - Yang (arXiv:2609.14393);
> - Stapletons Ansprüche ((n + p)m + n − 2 und 6m + 1 für ⟨3,3,m⟩);
> - Peng–Wu und Wu–Peng;
> - Ivanov (⟨3,3,3⟩ ≥ 21);
> - die Ergebnisse über 𝔽₂: ⟨3,3,3⟩ = 23 (Tomar), Schranken von Wang und Sun, besonders für ⟨3,3,5⟩ und ⟨3,3,6⟩ über endlichen Körpern.
>
> Vorarbeit ohne Status:
> - `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`;
> - `erkundung/format-npm/chatgpt-literaturwache-445.md`;
> - `erkundung/opus-grenzverschiebung.md` §5.
>
> Der Eintragstext nennt die Bereiche, in denen eine Schranke neu ist, und behauptet nicht pauschal Neuheit.
>
> **Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit einen der Sätze 1, 2 oder 4 in seinem ganzen Bereich über jedem Körper beweist. Dann wird angehalten und Justus gefragt.
>
> **Schlusslauf.** Er läuft wie in Stufe 16 auf einem Commit von `stufe17`:
> - Bau, Axiom-Bericht, Zweitlauf und Comparator mit NanoDa;
> - Vergleich jeder portierten Datei mit ihrer Quelle;
> - Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`;
> - Prüfung aller `.lean`-Dateien des Repos auf `module`-Kopf und Zeilenzahl;
> - Abhängigkeitsliste `lean/prosa/s17_abhaengigkeiten.md`.
>
> **Zweig.** Sammelzweig `stufe17` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.
>
> **Red-Team-Runden (vor der Einreichung, nach dem Schlusslauf).** Drei Leser lesen unabhängig voneinander die Aussagen-Datei, die Lösungsdatei, `formalization.yaml` und den Eintragstext: Gemini 4 Neon (Antigravity), Claude Fable und GPT Astra, jeweils in der aktuellen Fassung. Die Frage ist dieselbe wie in Stufe 16. Hinzu kommt die Neuheitsabgrenzung. Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet, mit einer Korrektur oder mit einer Begründung, warum die Stelle trägt.
>
> **Fertig, wenn:** jeder Satz des Ziels nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.
>
> **Budget.** Höchstens zwölf Claude-Code-Sitzungen: Portierung, Lean-Dateien, Prüfer, zweites Prüfprogramm, Nacharbeit. Fremdmodelle:
> - eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich;
> - je eine an Claude Fable und GPT Astra für die Red-Team-Runden.
>
> Neon läuft über Antigravity. Jede Anfrage gibt Justus einzeln frei, auch den Weg (Bridge, Claude-App oder Codex).

### A.4 Abschnitt 4, neuer Unterabschnitt nach „Rollen in Stufe 16“

> ### Rollen in Stufe 17
>
> Wie in Stufe 16: Es gibt keinen Orchestrator-Chat. Koordination durch den Begleitchat, Aufträge an frische Claude-Code-Sitzungen, Prüfer mit Positivliste, Status setzt Justus (der Begleitchat überträgt ihn als Schreibhand), Merge nur durch Justus.

### A.5 Abschnitt 11.4

- Im fünften Punkt der ersten Liste wird „Stufe 16 läuft ohne Orchestrator, nach den Rollen in Abschnitt 4 („Rollen in Stufe 16“)“ ersetzt durch „Die Stufen 16 und 17 laufen ohne Orchestrator, nach den Rollen in Abschnitt 4“.
- Der letzte Absatz „In Stufe 16 gibt es keinen Orchestrator. …“ beginnt künftig mit „In den Stufen 16 und 17 gibt es keinen Orchestrator.“

---

## B. Änderungen an `CLAUDE.md`

- **Regel 2:** „Ein Portierungsauftrag der Stufen 5, 13, 14, 15 und 16 oder ein Lean-Auftrag der Stufen 6, 8, 11, 12, 13, 14, 15 und 16“ wird zu „… der Stufen 5, 13, 14, 15, 16 und 17 oder ein Lean-Auftrag der Stufen 6, 8, 11, 12, 13, 14, 15, 16 und 17“.
- **Regel 3:** Nach „in Stufe 16 an den Sammelzweig `stufe16`“ wird eingefügt: „, in Stufe 17 an den Sammelzweig `stufe17`“.
- **Regel 4:** „In Stufe 16 gehen sie an den Begleitchat.“ wird zu „In den Stufen 16 und 17 gehen sie an den Begleitchat.“
- **Regel 6:** „In Stufe 16 setzt Justus den Status.“ wird zu „In den Stufen 16 und 17 setzt Justus den Status.“
- **Regel 14:** „In Stufe 16 meldest du es dem Begleitchat“ wird zu „In den Stufen 16 und 17 meldest du es dem Begleitchat“.
- **Abschnitt „Wenn du der Orchestrator bist“:**
  - „Stufe 16 läuft ohne Orchestrator, nach den Rollen in Abschnitt 4 des Protokolls („Rollen in Stufe 16“).“ wird zu „Die Stufen 16 und 17 laufen ohne Orchestrator, nach den Rollen in Abschnitt 4 des Protokolls.“
  - In der Liste ungeprüfter Texte wird ergänzt: „die Dateien unter `erkundung/stufe17-vorbereitung/` außer dem Lean-Paket, das Stufe 17 portiert“.

---

## C. Offen vor der Übertragung

- Endgültige Satznamen und Pfade aus der Aufräumrunde.
- Freigabe durch Justus, Wortlaut für Wortlaut.
- Herkunft und Lizenz der Zerlegung `scheme-2x4x5-r32.json` sind schon geklärt: AlphaEvolve (Novikov u. a., arXiv:2506.13131), `github.com/google-deepmind/alphaevolve_results` bei Commit `4226acb`, Apache-2.0 und CC-BY-4.0. Nachgewiesen sind sie in `lit/LIZENZEN.md` und in `erkundung/n2n/lean/paket-425-obergrenze/bericht.md` §3. Der Eintragstext übernimmt den Urheberhinweis.

## D. Nachtrag 17.12., 0:00: Ergebnis der Aufräumrunde (#1427)

- **Satznamen:** Die fünf Namen in A.3 sind bestätigt. Die Aussagen-Datei `PlusOneFamilyStatements.lean` hat 137 Zeilen und enthält genau diese Sätze.
- **Pfade:** Lösungsdatei `PlusOneFamilySolution.lean`, Comparator-Konfiguration `comparatorPlusOneFamily.json`, Bauliste `erkundung/stufe17-vorbereitung/lean/paket-plus-eins-module.txt`.
- **Umfang:** 64 Dateien, 21 817 Zeilen; der Importabschluss vorher hatte 23 544 Zeilen. Die größte Datei hat 860 Zeilen. Alles baut in Actions ohne `sorry`, 1968 Sätze, nur Standardaxiome.
- **Neue Dateinamen in `lean/`:** In A.3 bleiben `ChallengePlusOne.lean`, `SolutionPlusOne.lean` und `comparatorPlusOne.json`. Die Portierung übernimmt den Inhalt der Dateien aus dem Paket.
- **Offen, kosmetisch:** Modulköpfe und Docstrings der übernommenen Dateien nennen teils noch ihr altes Paket. Die Portierung ist zeichengleich, deshalb müsste eine Korrektur vorher in der Erkundung geschehen. Das ist nicht nötig, solange der Eintragstext auf die Übersicht `OVERVIEW.md` verweist. Justus entscheidet.

- **17.12., 6:15:** Kopfkommentare erledigt (#1430). Ohne Kommentare ist der Code unverändert, Actions sind grün. Damit ist das Paket für den Start bereit.
