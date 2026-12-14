Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: zusammenhängende Beweisfassung R_K(⟨4,2,m⟩) ≥ 6m + 2 für m = 6 bis 9

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand d81a553602e79e337d34a9f20d846c3851f364ce. Lies `erkundung/n2n/begleitchat-lesenotiz-n4-literaturwache.md` (Tabelle der Glieder) und die dort genannten Dateien und Abschnitte, außerdem die Gegenlesungen `erkundung/n2n/antigravity-gegenlesung-*.md` zu diesen Gliedern, soweit am Lesestand vorhanden (die Gegenlesung der kleinen Kerne liegt in PR #1179).

**Ziel (nur eins, Schreiben):** Eine in sich geschlossene Beweisfassung des Satzes: Für jeden Körper K und m ∈ {6, 7, 8, 9} gilt R_K(⟨4,2,m⟩) ≥ 6m + 2.

**Anforderungen:**

- Ein Text, der ohne die Einzelberichte lesbar ist. Gleiche Bezeichnungen durchgehend; jede Größe einmal definiert.
- Aufbau: Aussage; Normalform und Eingänge aus Yang (Satz 2, Gleichung (1)) mit genauer Angabe, was übernommen wird; Werkzeuge (S_y), (R), (QS), (S), (S_t), (MP) mit gemischtem Koeffizienten, (C), Zweikernbarriere, (P_s), H-Kern, (Qshort), (Qmin), (SI); Fallbaum; Fallbilanz für m = 6, 7, 8, 9; Charakteristik 2.
- Nur Schritte, die in den Einzelberichten stehen und gegengelesen sind. Wo du beim Zusammenfügen eine Lücke oder einen Widerspruch zwischen den Berichten findest, schreib sie in einen eigenen Abschnitt „Befunde beim Zusammenfügen“ und erfinde keine Reparatur ohne sie zu markieren.
- Am Ende eine Liste aller Stellen, an denen die Fassung von einem Einzelbericht abweicht (Umformulierung zählt nicht, inhaltliche Änderung schon).

**Abbruchregel:** Findest du eine Lücke, die nicht in wenigen Zeilen zu schließen ist, schreib die Fassung bis dorthin, benenne die Lücke und hör auf. Keine neuen Ausschlüsse, kein m ≥ 10, kein Lean.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-beweisfassung.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit. Keine Kontaktaufnahme, keine Einreichung.
