Außerhalb der Stufen, ungeprüft, kein Status.

# Entwurf: Stufe 16 (Pappus-Schranken im Hauptbaum), schlanke Stufe ohne Orchestrator

Entwurf des Begleitchats vom 13.12.2026 für eine Protokollversion 0.18. Er gilt erst, wenn Justus ihn freigibt und die Änderungen an `PROTOKOLL.md` und `CLAUDE.md` selbst mergt. Der Begleitchat ändert keine der beiden Dateien. Vorbild ist Stufe 15; abweichend von ihr gibt es keinen Orchestrator.

## Neuer Abschnitt für Abschnitt 3: Stufe 16

### Stufe 16: Verfahren unter 5m für ⟨3,2,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.18. Stufe 16 beginnt mit seiner Startnachricht, frühestens wenn Version 0.18 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft die neuen Endsätze nach 5.1 und stellt sie in eine gemeinsame Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff und sucht kein Verfahren.

**Ausgangslage.** Unter `erkundung/steigung-150-31/lean/paket-pappus/` liegen Lean-Dateien mit expliziten Verfahren (Zertifikate, mit `decide +kernel` geprüft) und den daraus folgenden Schranken. Gebaut werden sie bisher nur in Actions über `erkundung-pakete.yml`, als Kopie in den Baum `lean/`. Die Schlusssatz-Datei `PappusHeadline.lean` (PR #1047) fasst die Aussagen über die Rangdefinition aus `lean/MatMulRank/Definitions.lean` zusammen. Die Untergrenzen der Teile A und B stützen sich nur auf die geprüften Sätze B-040 (Yang + 1 ab m = 12) und B-042 (63/13).

**Ziel, Teil A (Pflicht).** Lean-Sätze im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`:

1. Für jeden Körper K mit einem Element a ≠ 0, 1: R(⟨3,2,m⟩) = 64, 69, 74, 79 für m = 13, 14, 15, 16
2. Für jeden Körper: R(⟨3,2,16⟩) = 79
3. R(⟨3,2,m⟩) < 5m für jeden Körper und m ≥ 16 sowie für Körper mit drittem Element und m ≥ 13
4. 122 ≤ R(⟨3,2,25⟩) ≤ 123 für Körper mit drittem Element
5. Es gibt einen Grenzwert L von R(⟨3,2,m⟩)/m mit 63/13 ≤ L ≤ 79/16 für jeden Körper und L ≤ 123/25 für Körper mit drittem Element
6. Falls bis zum Start auf `main`: L ≤ 54/11 für Körper mit drittem Element (F108, mit dem GF(3)-Zertifikat aus PR #1045)

**Ziel, Teil B (wahlweise, Entscheidung von Justus in der Startnachricht).** Die Untergrenzen 626/129 für jeden Körper und 1626/335 bei 2 ≠ 0 für L. Dazu kommen die Dateien unter `paket-626-129/` und `paket-558-115/` samt Abhängigkeiten und eine Wegdatei mit Wegprüfung wie in Stufe 15. Teil B hat ein eigenes Tor. Scheitert es, endet Teil B mit Bericht, und Teil A wird ohne B abgeschlossen.

**Charakteristik.** Jeder Satz nennt seine Körperbedingung als Hypothese (∃ a, a ≠ 0 ∧ a ≠ 1), nicht als Instanz. Satz 2 und die Teile von 3 und 5 für jeden Körper haben keine Bedingung. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5` als Schritt im Workflow, nach dem Vorbild von `.github/scripts/s15_probe.lean`.

**Portierung.**

- Ein Programm bestimmt aus den Importen die Liste aller nötigen Dateien unter `erkundung/` (transitiver Abschluss) und schreibt sie mit SHA-256 in den Start-Eintrag.
- Die Dateien kommen zeichengleich nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet.
- Alle übrigen Dateien unter `lean/` bleiben unverändert. Ein Schritt im Workflow vergleicht jede portierte Datei mit ihrer Quelle.
- Verlangt der Bau eine Änderung, ist das eine Abweichung (wie in Stufe 15).
- Kein `native_decide`, keine eigenen Axiome.
- Jede `.lean`-Datei im Repo braucht den `module`-Kopf und höchstens 10.000 physische Zeilen (Anforderung von Palomar, siehe `erkundung/palomar-formalien.md`).

**Neue Dateien.**

- `lean/MatMulRank/ChallengePappus.lean`: Block der gemeinsamen Definitionen zeichengleich, die Sätze aus Teil A (und B) mit `sorry`. Nur Lean-Kern und Mathlib. Grenzwertaussagen mit ∃ L, ohne eigene Definition einer Steigung.
- `lean/MatMulRank/SolutionPappus.lean`
- `lean/comparatorPappus.json`
- `lean/palomarPappus/formalization.yaml`

**Verfahren nach 5.2.** Für jedes Zertifikat, auf das sich ein Satz stützt, gilt Lean (`decide +kernel` auf dem ausgeschriebenen Verfahren) als eines der beiden Prüfprogramme. Das zweite schreibt eine frische Sitzung in einer anderen Sprache, mit exakter Arithmetik und ohne Einsicht in vorhandene Prüfer. Es prüft dieselben JSON-Dateien wie die Generatoren, über die Prüfsumme festgestellt. Je Zertifikat wird der Zahlbereich angegeben.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, an `ChallengePappus.lean`: ein Prüfer (frische Sitzung, Positivliste) und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe als Batch. Jeder Leser urteilt über jeden Satz für sich. Herkunft, Vorgeschichte und andere Urteile werden nicht mitgegeben. Bestätigt ein Leser einen Satz nicht, wird angehalten und Justus gefragt.

**Literaturwache** nach Abschnitt 7, mit Zusatzfrage: Ist ein bilineares Verfahren für ⟨3,2,m⟩ (oder eine Permutation des Formats) mit weniger als 5m Produkten für ein m ≥ 3 bekannt, und über welchen Körpern? Vorarbeit ohne Status: `erkundung/literatur/`, `erkundung/radar/`, Lesenotiz §25 (Eriksson).

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit ein Verfahren für ⟨3,2,m⟩ mit weniger als 5m Produkten enthält. Bei Teil B greift sie auch bei einer Untergrenze mit Steigung von mindestens 626/129 über jedem Körper. Dann wird angehalten und Justus gefragt.

**Zweig.** Sammelzweig `stufe16` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Fertig, wenn:** jeder Satz aus Teil A nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.

**Budget.** Höchstens zehn Claude-Code-Sitzungen (Portierung, Lean-Dateien, Prüfer, zweites Prüfprogramm, Nacharbeit). Fremdmodell: eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich, bei Teil B dazu eine an GPT 6.2 Astra für die Wegprüfung. Jede Anfrage gibt Justus einzeln frei.

## Neuer Unterabschnitt für Abschnitt 4: Rollen in Stufe 16

In Stufe 16 gibt es keinen Orchestrator-Chat. An seine Stelle treten:

- **Koordination durch den Begleitchat.** Er schreibt die Aufträge, legt Positivlisten fest, rechnet nach und führt Logbuch. Er prüft nicht nach 5.1, setzt keinen Status, mergt nicht und ändert nichts unter `lean/`, `PROTOKOLL.md` oder `CLAUDE.md`.
- **Aufträge** an frische Claude-Code-Sitzungen. Portierungs- und Lean-Aufträge dürfen die Dateien unter `lean/` und `.github/` ändern, die ihr Auftrag nennt.
- **Prüfer** sind frische Sitzungen mit Positivliste nach Abschnitt 4. Sie lesen nur Abschnitt 5 von `PROTOKOLL.md` und ihre Liste. Ihren Prüfvermerk legen sie unter `pruefvermerke/` ab.
- **Status setzt Justus.** Er nennt dem Begleitchat Wortlaut und Datum. Der Begleitchat überträgt den Eintrag als Schreibhand in `STATUS.md` und `pruefvermerke/README.md`, mit Verweis auf den Prüfvermerk.
- **Merge** nur durch Justus.

## Nötige Änderungen an bestehenden Stellen

- Abschnitt 11.4 und `CLAUDE.md` („nicht über Stufe 15 hinaus“): Zusatz, dass Stufe 16 ohne Orchestrator nach den Rollen oben läuft.
- `CLAUDE.md` Regel 2: Portierungs- und Lean-Aufträge der Stufe 16 aufnehmen.
- `CLAUDE.md` Regel 3: Sammelzweig `stufe16` aufnehmen.
- `CLAUDE.md` Regel 6: In Stufe 16 setzt Justus den Status.

**offen** — Ob Teil B dazugehört, ob 54/11 (Satz 6) rechtzeitig auf `main` liegt, und die Nummer des Eintrags B-043 ff.
