Außerhalb der Stufen, ungeprüft, kein Status.

# Entwurf für den Protokollabschnitt zu Stufe 15: Steigung 63/13 für ⟨3,2,m⟩ im Hauptbaum

Stand 08.12.2026, Begleitchat. Diese Datei ist kein Protokolltext. Sie wird es erst, wenn Justus sie beschließt und in `PROTOKOLL.md` übernimmt. Vorlage ist der Abschnitt zu Stufe 14 in `PROTOKOLL.md` (Version 0.16). Quellstand: `main` bei `72e6a47`.

## 1. Was sich gegenüber Stufe 14 ändert

**hergeleitet (Prosa)** — Vier Unterschiede, sonst folgt der Entwurf dem Wortlaut von Stufe 14:

- Ein Endsatz statt zwei, sechs Dateien statt 13, alle nach `lean/YangBounds/`.
- **Aussagen-Datei, Lösungsdatei und Comparator-Konfiguration gibt es in der Erkundung nicht.** Der Entwurf lässt die Stufe sie neu schreiben, nach dem Muster der Dateien zu B-039. Das ist die einzige Stelle, an der die Stufe eine Lean-Datei schreibt statt kopiert (Entscheidung 1 in Abschnitt 4).
- Eine Wegdatei statt zwei. Sie setzt `lean/prosa/s14_steigung_weg.md` fort. Ihr langer Teil ist die Rückkehrkette in Charakteristik 2.
- Der Endsatz benutzt keinen geprüften Endsatz des Hauptbaums als Eingang, nur Zwischenaussagen der Kettendateien, die Lean mitprüft. **offen** — Das ist aus den Importen und den Köpfen der Endsätze gelesen, nicht aus einer Abhängigkeitsliste.

## 2. Entwurfstext

**hergeleitet (Prosa)** — Ab hier der vorgeschlagene Wortlaut. Namen, Pfade und Prüfsummen sind am Repo nachgesehen, die Lean-Dateien nicht gebaut.

### Stufe 15: Steigung 63/13 für ⟨3,2,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.17. Stufe 15 beginnt mit seiner Startnachricht, frühestens wenn Version 0.17 auf `main` liegt. Sie überführt vorhandene Lean-Dateien in den Hauptbaum `lean/` und prüft einen Endsatz nach 5.1. Sie ist kein neuer Beweisangriff und sucht kein Verfahren. Zum Ziel gehören nicht: eine bessere Steigung als 63/13, die Steigungen 606/125 und 1392/287, Aussagen, die nur bei 2 ≠ 0 gelten, Yang + 1 für m = 9, 10 oder 11, die Fälle m = 7 und 8, andere Formate.

Ausgangslage: Stufe 14 ist beendet, B-040 und B-041 sind geprüft, und die 13 Dateien liegen seit dem Merge von `stufe14` (Pull Request 676, Merge `bc7d252`) unter `lean/`. Außerhalb der Stufen liegen unter `erkundung/steigung-150-31/lean/` sechs weitere Lean-Dateien aus den Paketen 20 bis 24 (Liste unten, Berichte `paket-20/bericht-20.md` bis `paket-24/bericht-24.md`). Gebaut hat sie nur Claude Code in eigenen Sitzungen, mit von Hand eingebundener Toolchain. Ein Lauf in Actions, ein Zweitlauf, eine Aussagen-Datei und Comparator fehlen. Dazu gehören Prosa unter `erkundung/char2-allgemein/` (`chatgpt-diagonalkern-2.md`, `opus-kette-63-13.md`, `bauplan-rueckkehrkette.md`), Gegenlesungen durch Opus und ChatGPT (`opus-gegenlesung-ret.md`, `chatgpt-gegenlesung-bauplan.md`) und Lesenotizen eines Chats außerhalb des Projekts (`pruefung-*.md`). **Nichts davon ist geprüft, nichts davon hat einen Status, und nichts davon gilt in dieser Stufe als gegeben.** Als gegeben gelten nur die geprüften Sätze des Hauptbaums.

**Ziel.** Der Lean-Satz

```lean
theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, in der Aussagen-Datei `lean/MatMulRank/ChallengeSlope6313.lean` nach dem Muster von `lean/MatMulRank/ChallengeSlope40283.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich), mit der Lösungsdatei `lean/MatMulRank/SolutionSlope6313.lean` nach dem Muster von `lean/MatMulRank/SolutionSlope40283.lean` und der Comparator-Konfiguration `lean/comparatorSlope6313.json`. Ziel ist genau dieser eine Satz. Die sieben vorhandenen Aussagen-Dateien bleiben unverändert.

**Charakteristik 2.** Der Satz gilt für jeden Körper, Charakteristik 2 eingeschlossen. Die Aussagen-Datei enthält keine Annahme an die Charakteristik, weder als Voraussetzung noch als Instanz.

- Die Kette trennt im Beweis nach 2 ≠ 0 (Paket 20) und 2 = 0 (Pakete 21 bis 24)
- Zwischenaussagen mit einer Annahme an die Charakteristik kommen mit, etwa `YangBounds.lower_bound_slope_63_13_ne_two` und `slope_63_13_moving_two`. Sie gelten nur unter ihrer Voraussetzung und werden nirgends als Aussage über jedem Körper geführt
- Die Leser des Aussagen-Abgleichs prüfen ausdrücklich, dass der Satz ohne Annahme an die Charakteristik formuliert ist
- Zum Schlusslauf gehört eine Probe, die den Satz der Lösungsdatei auf `ZMod 2` und `ZMod 3` anwendet (Vorbild: `.github/scripts/s14_probe.lean`). Sie liegt als `.github/scripts/s15_probe.lean` vor, nicht unter `lean/`, und läuft als Schritt im Workflow. Sie setzt keinen Status. Läuft sie nicht durch, hält der Orchestrator an und fragt Justus

**Portierung.** Die sechs Dateien kommen zeichengleich nach `lean/`, in dieser Bau-Reihenfolge:

| Quelle unter `erkundung/steigung-150-31/lean/` | Ziel unter `lean/` |
|---|---|
| `paket-20/SlopeSixtyThree.lean` | `YangBounds/SlopeSixtyThree.lean` |
| `paket-20/SlopeSixtyThreeCharTwo.lean` | `YangBounds/SlopeSixtyThreeCharTwo.lean` |
| `paket-21/SlopeConstantInputs.lean` | `YangBounds/SlopeConstantInputs.lean` |
| `paket-22/SlopeQuotientKappa.lean` | `YangBounds/SlopeQuotientKappa.lean` |
| `paket-23/SlopeQuadraticReturn.lean` | `YangBounds/SlopeQuadraticReturn.lean` |
| `paket-24/SlopeSixtyThreeFinal.lean` | `YangBounds/SlopeSixtyThreeFinal.lean` |

- Ausgangsstand ist `main` bei ‹Commit beim Beschluss eintragen›. Der Orchestrator hält die SHA-256-Summen der sechs Quelldateien im Start-Eintrag fest. Weicht eine Quelldatei beim Anlegen des Sammelzweigs von diesem Stand ab, hält er an und fragt
- Nichts wird gekürzt, umbenannt oder überarbeitet. Die Dateien aus den Stufen 13 und 14 und alle übrigen Dateien unter `lean/` bleiben unverändert
- Jede der sechs Dateien importiert nur die vorige und Module, die schon unter `lean/YangBounds/` liegen (`SlopePairSpace`, `SlopeSixteen`, `SlopeQuadraticBound`, `SlopeSixteenCharTwoClose`, `SlopeHasse`), die letzte dazu `Mathlib.Algebra.Field.ZMod`
- Verlangt der Bau im Hauptbaum eine Änderung an einer der sechs Dateien, ist das eine Abweichung (siehe unten). Keine eigenen Axiome, kein `native_decide`
- Ein Schritt im Workflow vergleicht jede der sechs Dateien unter `lean/` mit ihrer Quelle und meldet jede Abweichung. Die Vergleiche aus den Stufen 13 und 14 bleiben bestehen
- Die Dateien enthalten mehr, als der Endsatz braucht, darunter die Sätze `…_ne_two` aus Paket 20, `YangBounds.slope_63_13_algorithm_length`, zwei `example` über `ZMod 2` und `ZMod 3` und Zeilen mit `#print axioms`. Das kommt als Zwischenaussage oder unverändert mit. Es erhält keinen Status und keine eigene Aussagen-Datei
- Ein Portierungsauftrag darf die Dateien unter `lean/` und `.github/` ändern, die sein Auftrag nennt. Der Auftrag nennt die Workflows und `.github/scripts/lean_report.py` ausdrücklich, wenn sie angepasst werden müssen. Seine Zieldatei ist sein Bericht. Die Anforderungen aus `palomar/ANFORDERUNGEN.md` gelten für alle neuen Lean-Dateien

**Neue Dateien.** Aussagen-Datei, Lösungsdatei und Comparator-Konfiguration schreibt ein Lean-Auftrag der Stufe, denn in der Erkundung liegen sie nicht vor.

- Die Aussagen-Datei enthält den Block der gemeinsamen Definitionen zeichengleich und genau den einen Satz mit `sorry`. Sie hängt nicht von der Portierung ab
- Die Lösungsdatei importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.SlopeSixtyThreeFinal`. Ihr Beweis rechnet mit `tensorRank_eq_yangBounds` um und schließt mit `YangBounds.lower_bound_slope_63_13`. Mehr enthält er nicht
- Die Comparator-Konfiguration nennt die beiden Module, den einen Namen in `theorem_names` und die drei Standard-Axiome
- Der Schritt im Workflow, der den Block der gemeinsamen Definitionen vergleicht, prüft auch die neue Aussagen-Datei

**Wegdatei.** Es gibt eine: `lean/prosa/s15_steigung_weg.md`. Sie setzt `lean/prosa/s14_steigung_weg.md` fort und enthält den Weg von dort bis 63·m ≤ 13·r. Weicht die Prosa von einer Lean-Aussage ab, steht die Abweichung in der Wegdatei. Maßgeblich ist Lean. Die Wegdatei setzt keinen Status.

- Schritte: das Zertifikat mit δ als Parameter (`weighted_Z63`), die gute Richtung mit t ≠ 0, der Abschluss bei 2 ≠ 0, in Charakteristik 2 das konstante Eingabesystem mit Hasse-Lift, die ∇-Stabilität, der Quotientenschritt KJ, die quadratische Rückkehr (RET0), die Zeilen (20) für 𝒟′ und (21), die Rückkehrzeile RET-v, die Zusammenführung beider Fälle und die Rangbrücke
- Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage
- Quellen sind `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (§2 und §3), `opus-kette-63-13.md`, `bauplan-rueckkehrkette.md`, `paket-20/bericht-20.md` (Ziele 1 bis 4), die Abschnitte „Wo die Lean-Fassung von der Prosa abweicht“ in `bericht-21.md` bis `bericht-24.md` und die sechs Lean-Dateien

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Die Portierung: Die sechs Dateien liegen auf `stufe15`, der Bau in Actions ist grün und ohne `sorry`, und der Axiom-Bericht zeigt für `YangBounds.lower_bound_slope_63_13` nur Standard-Axiome
2. Die Aussagen-Datei, die Lösungsdatei und die Comparator-Konfiguration auf `stufe15`, danach den Aussagen-Abgleich (siehe unten)
3. Die Wegdatei
4. Die Wegprüfung (siehe unten)
5. Die Literaturwache nach Abschnitt 7 mit einer Zusatzfrage: Ist für das Format ⟨3,2,m⟩ eine untere Schranke für den Rang bekannt, deren Steigung in m über 24/5 liegt, und über welchen Körpern? Vorarbeit ohne Status: `erkundung/radar/` und `erkundung/literatur/`

Liegt Punkt 1 am Ende von Runde 2 nicht vor, endet die Stufe mit Bericht.

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit für das Format ⟨3,2,m⟩ selbst den Endsatz oder eine stärkere Aussage enthält: eine untere Schranke mit Steigung von mindestens 63/13 über jedem Körper. Dem steht eine Aussage gleich, aus der das für n = 3 folgt. Schranken für ⟨n,2,m⟩ mit n ≥ 4 sind kein solcher Fall. Deckt ein Fund nur einen Teil ab, etwa nur bestimmte Körper, hält der Orchestrator an und fragt Justus.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, an der Aussagen-Datei auf `stufe15`: ein Prüfer und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe über die Bridge, als Batch. Herkunft, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Die Aussage des Endsatzes wird nicht geändert. Bestätigt ein Leser den Abgleich nicht, hält der Orchestrator an und berichtet. Eine zweite Anfrage an Sol gibt es nur, wenn sich die Aussagen-Datei nach dem ersten Abgleich ändert. Für die Gültigkeit nach 5.4 gilt die Regelung aus Stufe 14 weiter (Entscheidung von Justus vom 06.12.2026).

**Wegprüfung.** Zwei Leser, unabhängig voneinander: ein Prüfer und eine Anfrage an GPT 6.2 Astra mit hoher Denkstufe über die Bridge, als Batch. Gegenstand ist die Wegdatei, dazu `lean/prosa/s13_steigung_weg.md` und `lean/prosa/s14_steigung_weg.md` als Grundlage. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Herkunft, erwünschtes Ergebnis, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Nennt ein Leser eine bestimmte Stelle, vergleicht ein Auftrag der nächsten Runde sie mit der Lean-Aussage des Schritts und berichtigt die Wegdatei oder hält fest, warum die Stelle trägt. Die Wegprüfung ändert keinen Status. Sie gehört nicht zur Bedingung des Tors und beendet die Stufe nicht, denn den Beweis prüft Lean. Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese beiden Leser auf.

**Positivlisten.** Jeder Prüfer bekommt eine Positivliste nach Abschnitt 4. Die Gegenlesungen durch Opus und ChatGPT, die Lesenotizen `pruefung-*.md`, die Berichte der Pakete, `erkundung/stufe15-uebergabe.md`, `erkundung/stufe15-protokollentwurf.md`, `erkundung/begleitchat-uebergabe.md` und `erkundung/lage-n2m.md` stehen auf keiner Positivliste.

**Schlusslauf.** Auf einem Commit von `stufe15` laufen Bau, Axiom-Bericht, Zweitlauf und Comparator, dazu der Vergleich der sechs Dateien mit ihren Quellen und die Probe über `ZMod 2` und `ZMod 3`. Das Paar aus Aussagen- und Lösungsdatei steht in der Schleife des Comparators, mit Gegenprobe. Zum Schlusslauf gehört die **Abhängigkeitsliste** `lean/prosa/s15_abhaengigkeiten.md`: eine von Lean erzeugte Liste der Deklarationen aus `YangBounds` und `MatMulRank`, von denen der Endsatz abhängt, nach Dateien geordnet, mit dem Programm, das sie erzeugt hat, und je Datei der Zahl der benutzten und der nicht benutzten Deklarationen. Sie setzt keinen Status und ändert keine Lean-Datei.

**Zweig.** Sammelzweig `stufe15`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Das gilt während der Stufe auch für Arbeiten außerhalb der Stufen. Ändert sich `lean/` auf `main` doch, weil Justus es freigegeben hat, mergt der Orchestrator `main` nach `stufe15` und wiederholt Bau, Zweitlauf und Comparator. Einen Merge von `stufe15` nach `main` gibt nur Justus frei, und erst, wenn der Endsatz nach 5.1 geprüft ist.

**Laufende Erkundung.** Außerhalb der Stufen laufen Arbeiten unter `erkundung/` weiter. Die Stufe ändert keine Datei unter `erkundung/`. Ergebnisse der Erkundung gelten in der Stufe nicht als gegeben und ändern ihr Ziel nicht. Eine bessere Steigung aus der Erkundung ist kein Fall von Abbruchregel 3 und nicht Teil der Stufe 15.

**Abweichungen und Fortschritt.** Eine Abweichung liegt vor, wenn eine der sechs Dateien unter `lean/` nicht zeichengleich mit ihrer Quelle ist oder nicht baut, oder wenn der Bau in Actions ein `sorry`, ein eigenes Axiom oder ein anderes als die Standard-Axiome zeigt. Das gewollte `sorry` der Aussagen-Datei zählt nicht. Die Meldung steht mit Begründung in einer Datei. In der nächsten Runde bekommt ein Auftrag die Abweichung zum Beheben. Geschlossen ist sie, wenn der Bau grün ist und jede Änderung mit altem und neuem Wortlaut im Bericht des Auftrags und im Logbuch steht. Aussagen und Definitionen der sechs Dateien dürfen dabei nur geändert werden, wenn der Bau es verlangt. Als Fortschritt einer Runde nach Abbruchregel 2 zählt nur: Einer der Punkte 1 bis 4 des Tors liegt neu vor; oder eine Abweichung wird neu gemeldet oder geschlossen; oder der Schlusslauf ist auf einem Commit grün.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status, auch das Zertifikat, die Rückkehrzeile RET-v und die Sätze mit Annahme an die Charakteristik nicht. Den Status geprüft erhält nur der Endsatz, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. Nichts aus Stufe 15 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein.

**Fertig, wenn:** der Endsatz nach 5.1 geprüft ist; oder das Tor nach Runde 2 nicht erreicht ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 2 oder 3 greift; oder eine gemeldete Abweichung am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet. Der Bericht nennt auch, ob Wegdatei, Wegprüfung, Abhängigkeitsliste und Probe vorliegen.

In Stufe 15 läuft kein unabhängiger Sucher. Threads zählen für das Budget wie Subagenten. Fremdmodell: höchstens drei Anfragen, eine an GPT 6.2 Astra für die Wegprüfung und zwei an GPT 6.2 Sol für den Aussagen-Abgleich des Endsatzes. Abrufe aus dem Netz ohne geänderte Browser-Kennung. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

## 3. Prüfsummen und Folgeänderungen

**übernommen (Quelle)** — SHA-256 der sechs Quelldateien auf `main` bei `72e6a47`, hier neu gerechnet und gleich mit `paket-24/bericht-24.md`:

```
2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f  paket-20/SlopeSixtyThree.lean
03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1  paket-20/SlopeSixtyThreeCharTwo.lean
22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7  paket-21/SlopeConstantInputs.lean
57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243  paket-22/SlopeQuotientKappa.lean
c975d798614636916d6ff27a3f4856ed029622127729304d63c7f891c8ffe40e  paket-23/SlopeQuadraticReturn.lean
ef43bdbc65bf0b38ef01c504179f6ffa74249412c42c76c18c2853ce1f14ad7b  paket-24/SlopeSixtyThreeFinal.lean
```

**hergeleitet (Prosa)** — Stellen, die mit dem Beschluss außerhalb des Abschnitts zu Stufe 15 mitzuziehen sind:

- `PROTOKOLL.md`: Kopfzeile (Version 0.17, Datum); Abschnitt 3 „Stufenwechsel“ (Satz zu Stufe 15); Abschnitt 6 (Zeile im Rundenbudget wie bei Stufe 14: fünf Runden, je bis zu vier Subagenten, höchstens drei Fremdmodell-Anfragen, Tor nach Runde 2; Stufe 15 in der Liste der Stufen mit eigener Fortschrittsregel); Abschnitt 11.1 (Sammelzweig `stufe15`); Abschnitt 11.4 („über Stufe 15 hinaus“).
- `CLAUDE.md`: Punkt 2 (Portierungs- und Lean-Aufträge der Stufe 15), Punkt 3 (Sammelzweig `stufe15`), der Absatz für den Orchestrator (Ziel und Grenzen der Stufe 15; Liste der ungeprüften Dateien um die Pakete 20 bis 24, `erkundung/stufe15-uebergabe.md` und diesen Entwurf ergänzt).

## 4. Offene Entscheidungen für Justus

**offen** —

1. **Wer schreibt Aussagen- und Lösungsdatei?** Der Entwurf lässt es die Stufe tun. Näher am Muster der Stufen 13 und 14 wäre ein kleines Lean-Paket 25 vorab in `erkundung/`, danach neun Dateien zeichengleich. Das kostet einen Auftrag an Claude Code mehr und bringt wenig, weil die Aussagen-Datei ohnehin durch den Abgleich geht.
2. **Einzelsatz oder Bündel für das Register?** 63/13 ersetzt 1647/340, aber nicht Yang + 1: Erst ab m = 31 gibt 63·m/13 mindestens so viel wie (24m + 7)/5. Soll der Eintrag bei Palomar eine Datei mit beiden Sätzen sein (Beschluss vom 07.12.2026: Bündel), dann gehört Yang + 1 im Wortlaut von `ChallengeBundle.lean` mit in die neue Aussagen-Datei. Der Entwurf nimmt den Einzelsatz. Das muss vor dem Beschluss feststehen, denn nach dem Abgleich wird die Aussagen-Datei nicht mehr geändert.
3. **Fremdmodelle.** Drei bezahlte Anfragen wie in Stufe 14. Die Wegprüfung durch Astra gehört nicht zum Tor und könnte entfallen, wenn gespart werden soll. Die Rückkehrkette ist allerdings der Teil, den bisher nur Claude-Modelle und ChatGPT gelesen haben.
4. **`Sergio280/lean-kronecker-tensor-rank`.** Die frühere Formalisierung von Yangs Schranke steht noch nicht in `lit/`. Entweder trägt sie der Literaturwächter der Stufe ein, oder sie kommt vorher außerhalb der Stufe dazu.
5. **Ausgangsstand.** Der Commit von `main` ist beim Beschluss einzutragen.
