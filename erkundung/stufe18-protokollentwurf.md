Außerhalb der Stufen, ungeprüft, kein Status.

# Entwurf: Stufe 18 (R(⟨3,2,9⟩) = 45 im Hauptbaum), schlanke Stufe ohne Orchestrator

Erste Fassung des Begleitchats vom 20.12.2026, 18:45 Uhr, für eine Protokollversion 0.22. Sie gilt erst, wenn Justus sie freigibt. `PROTOKOLL.md` und `CLAUDE.md` ändern sich nur auf seine ausdrückliche Anweisung. Vorbild sind die Stufen 16 und 17 (`erkundung/stufe17-protokollentwurf.md`). Wie dort gibt es keinen Orchestrator.

## Vorbereitung

**Entscheidung von Justus (20.12.2026, 18:28):** A₉ wird allein eingereicht, parallel zur Forschung über F₂. Die F₂-Ergebnisse (m = 10 bis 12, später 13) kommen in einen eigenen, späteren Eintrag. Das ersetzt den Nachtrag vom 16.12., 22:30 in `erkundung/stufe17-protokollentwurf.md` („Zweiter, späterer Eintrag: kleine ⟨3,2,m⟩“), soweit er A₉ mit A₁₀ und A₁₁ bündeln wollte.

**Gründe (Begleitchat, 20.12.):**
- A₉ gilt über jedem Körper und passt zur Reihe der bisherigen Einträge. Die F₂-Ergebnisse erzählen eine andere Geschichte: Der Rang hängt vom Körper ab, sobald bei m = 13 über F₂ 65 gilt (über Körpern mit mindestens drei Elementen ist es 64, B-043).
- Fables kürzerer Weg für die A-Profile über F₂ setzt R(⟨3,2,9⟩) = 45 voraus (`erkundung/a10-a12/fable-beweisarchitektur.md` §3). Mit A₉ zuerst baut der F₂-Eintrag auf einem eingereichten Satz auf.
- A₉ kostet 4 bis 6 Sitzungen (`erkundung/lean-machbarkeit/opus-machbarkeit-a9-plus-zwei.md` §A.5), das F₂-Bündel ein Vielfaches.

**Stand der Voraussetzungen (übernommen aus Opus, Machbarkeit §A.1–A.3):**
- Das Paket baut gegen `lean/` auf `main`, ohne `sorry`, nur mit `propext`, `Classical.choice`, `Quot.sound`.
- 31 Dateien aus `erkundung/steigung-150-31/lean/` (13 469 Zeilen, größte 1 140, alle mit `module`-Kopf), dazu 98 Module, die schon im Hauptbaum liegen.
- Kein Dateiname kollidiert mit `main` oder mit `stufe17`.
- Endsatz in der Erkundung: `MatMulRank.rank_three_two_nine_eq_all (K : Type u) [Field K] : tensorRank K 3 2 9 = 45`, ohne Körperbedingung. Innen wird nach `(2 : K) = 0` unterschieden.
- Die Obergrenze 45 kommt aus `lean/YangBounds/Upper3x2x9.lean` auf `main`.
- Die Prosa hinter der Charakteristik-2-Kette (Pakete a bis n) hat keinen Status. Für die Stufe zählt nur der Lean-Beweis und der Aussagen-Abgleich.
- Die Palomar-Warteschlange des Repos ist frei: B-044 ist registriert (PALOMAR-2026-12-19-000180).

## Neuer Abschnitt für Abschnitt 3: Stufe 18

### Stufe 18: R(⟨3,2,9⟩) = 45 über jedem Körper im Hauptbaum

Beschlossen von Justus mit Version 0.22. Stufe 18 beginnt mit seiner Startnachricht, frühestens wenn Version 0.22 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft den Endsatz nach 5.1 und stellt ihn in eine Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff.

**Ziel.** Ein Lean-Satz im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`, ohne Bedingung an den Körper: tensorRank K 3 2 9 = 45.

**Portierung.** Wie in den Stufen 16 und 17:
- transitiver Abschluss der Importe ab `RankNineAllO.lean` per Programm, mit SHA-256 im Start-Eintrag;
- die 31 Dateien zeichengleich nach `lean/YangBounds/`, ohne Kürzen oder Umbenennen;
- ein Workflow-Schritt vergleicht jede portierte Datei mit ihrer Quelle;
- jede nötige Änderung ist eine Abweichung;
- kein `native_decide`, keine eigenen Axiome, `module`-Kopf, höchstens 10 000 physische Zeilen je Datei.

**Neue Dateien.**
- `lean/MatMulRank/ChallengeRankNine.lean`: gemeinsamer Definitionsblock zeichengleich, der Satz mit `sorry`, nur Lean-Kern und Mathlib. Der Satzname unterscheidet sich von `MatMulRank.rank_three_two_nine_eq_all`, weil `RankNineAllO.lean` diesen Namen schon deklariert (Opus §A.4), etwa `rank_three_two_nine_eq_45_all`.
- `lean/MatMulRank/SolutionRankNine.lean`;
- `lean/comparatorRankNine.json`;
- `lean/palomarRankNine/formalization.yaml`, dazu `OVERVIEW.md` wie in Stufe 17.

**Zweites Prüfprogramm (5.2).** Für die Zerlegung hinter `Upper3x2x9` (über `Upper3x2x6`) prüft der erste Auftrag, ob schon ein zweites Prüfprogramm gelaufen ist. Wenn nicht, folgt ein kleiner Auftrag (Opus, Machbarkeit §A.4, offen).

**Charakteristik.** Keine Bedingung. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, lesen `ChallengeRankNine.lean`:
- ein Prüfer: frische Sitzung, Positivliste;
- eine Anfrage an GPT 6.2 Sol, hohe Denkstufe, als Batch.

Bestätigt ein Leser den Satz nicht, wird angehalten und Justus gefragt.

**Literaturwache** nach Abschnitt 7, durch ChatGPT. Zusatzfrage: Ist R(⟨3,2,9⟩) = 45 oder eine untere Schranke 45 irgendwo bekannt, über einem Körper oder allen? Bekannt sind 44 ≤ R (Yang, arXiv:2609.14393) und R ≤ 45 (Hopcroft–Kerr).

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit R(⟨3,2,9⟩) ≥ 45 über jedem Körper beweist. Dann wird angehalten und Justus gefragt.

**Zweig.** Sammelzweig `stufe18` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Red-Team-Runde (vor der Einreichung, nach dem Schlusslauf).** Drei Leser lesen unabhängig voneinander die Aussagen-Datei, die Lösungsdatei, `formalization.yaml` und den Eintragstext: Gemini 4 Helium (Antigravity), Claude Fable (Claude Code) und GPT 6.3 Astra (Codex). Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet.

**Fertig, wenn:** der Satz nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.

**Budget.** Höchstens sechs Claude-Code-Sitzungen: Portierung, Prüfer, Literaturwache, Schlusslauf, Nacharbeit, gegebenenfalls zweites Prüfprogramm. Fremdmodelle über die Bridge: eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich. Helium, Fable und Astra laufen über ihre Apps. Jede Bridge-Anfrage gibt Justus einzeln frei.

## Abschnitt 4: Rollen in Stufe 18

Wie in den Stufen 16 und 17:
- Koordination durch den Begleitchat;
- Aufträge an frische Claude-Code-Sitzungen;
- Prüfer mit Positivliste;
- den Status setzt Justus, der Begleitchat überträgt ihn als Schreibhand;
- Merge nur durch Justus;
- es reicht nur Justus ein.

## Nötige Änderungen an bestehenden Stellen

- `PROTOKOLL.md` Kopf: Version 0.22, Änderungsvermerk.
- `PROTOKOLL.md` Abschnitt 3, Absatz „Stufenwechsel“: Stufe 18 mit Version 0.22, ohne Orchestrator, nach Stufe 18 wird angehalten.
- `PROTOKOLL.md` Abschnitt 3: der neue Abschnitt oben.
- `PROTOKOLL.md` Abschnitt 4 und 11.4: Stufe 18 neben den Stufen 16 und 17.
- `CLAUDE.md` Regel 2: Portierungs- und Lean-Aufträge der Stufe 18.
- `CLAUDE.md` Regel 3: Sammelzweig `stufe18`.
- `CLAUDE.md` Regeln 4, 6 und 14 und der Orchestrator-Absatz: „Stufen 16 und 17“ wird „Stufen 16 bis 18“.

## Offen

- **Eintragstext:** Rohfassung durch den Begleitchat, nach der Literaturwache. Kernsatz: R(⟨3,2,9⟩) = 45 über jedem Körper; das schließt die Lücke 44 ≤ R ≤ 45. Ein Verweis auf den späteren F₂-Eintrag gehört nicht hinein.
- **Pull Request 1205** (berichtigte Palomar-Metadaten des Pappus-Eintrags, als neue Version derselben ID): mergen oder schließen, bevor Stufe 18 einreicht. Pro Repo läuft nur eine Einreichung zugleich.
- **Merge von `stufe17` nach `main`:** Laut Opus stört er die Portierung nicht, weil `stufe17` unter `lean/` nur Dateien hinzufügt. Wenn Justus ihn vorher freigibt, zweigt `stufe18` vom gemergten Stand ab.
- Satzname und B-Nummer.
