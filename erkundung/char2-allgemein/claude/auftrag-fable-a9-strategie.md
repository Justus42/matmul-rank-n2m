Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: Strategieanalyse zum Interpolationskern von A₉

Außerhalb der Stufen. Für dich gilt: Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer (nur `CLAUDE.md` und die beigefügten Dateien, nicht `PROTOKOLL.md`, `STATUS.md`, `LOG.md`); die Regeln 3 und 4 gelten hier nicht. Deine Antwort wird von der Bridge abgelegt.

## Lage

**übernommen (Quelle)** — A₉ in Charakteristik 2 ist auf den Spezialzweig u_Ω = 7, dim ker B = 1 reduziert; der Rahmen ist mit Lean-Satzköpfen belegt. Offen sind drei Restgruppen A, B, C. `chatgpt-a9-kerndossier.md` fasst den gemeinsamen Kern zusammen: Teil 1 das Problem, Teil 2 die gescheiterten Zugänge, Teil 3 die Invarianten. Das schärfste konkrete Testproblem ist VN6: Die vier Pfadräume E_{n_H} sind genau dann gleich, wenn F_{n_H} für alle vier H denselben Wert hat (`chatgpt-a9-vn6-pfadraeume.md`, P3, P5). Astra fand über GF(16) nur Kandidaten mit Differenzrang drei bis fünf, nie null.

Zwei frühere Läufe von dir haben einen globalen Hebel gesucht und nicht geschlossen (`fable-a9-interpolation.md`, `fable-a9-einheitlicher-hebel.md`, mit Gegenlesungen durch ChatGPT). Wiederhole diese Wege nicht.

## Ein Ziel

**Diagnostiziere, warum die bisherigen Werkzeuge am Kern scheitern, und schlage drei bis vier wirklich verschiedene Ansätze vor, jeden mit einem billigen ersten Test.**

1. **Diagnose** (höchstens eine Seite). Was haben die gescheiterten Zugänge gemeinsam? Welche Information benutzen sie nicht, die in den Daten steckt? Beispiele: die genaue Gestalt der rationalen Abbildung n ↦ F_n, den Schlupf eins, die Frobenius-Struktur, die Lage der vier H zueinander.
2. **Ansätze.** Drei bis vier, davon mindestens einer außerhalb des bisherigen Rahmens, etwa ein anderes Invariantensystem, ein Argument über Grad oder Schnittzahl der Abbildung n ↦ F_n, ein Deformations- oder Spezialisierungsargument oder eine vollständige Computeralgebra-Strategie, die alle Karten erfasst. Für jeden Ansatz:
   - die Kernidee in drei bis fünf Sätzen;
   - der **erste Test**: ein Prosaschritt von höchstens einer Seite, den ChatGPT ausführen kann, oder eine Rechnung, die Astra in Codex in höchstens 30 Minuten ausführen kann; jeweils so konkret, dass man ihn direkt als Auftrag weitergeben kann;
   - das **Abbruchkriterium**: welches Testergebnis zeigt, dass der Ansatz nicht trägt;
   - die **Reichweite**: nur VN6 oder Gruppe A, oder auch B und C.
3. **Reihenfolge.** Ordne die Ansätze nach erwartetem Ertrag je Aufwand und begründe das kurz.

**Abbruchregel:** Keine ausgeschriebenen Beweise. Wird ein Ansatz zum Beweisversuch, beende ihn mit dem ersten Test. Antworte mit Text; verbrauche nicht das ganze Budget mit Nachdenken.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Höchstens etwa 5 Seiten.
