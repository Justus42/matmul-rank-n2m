Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: Gegenlesung „Yang + 1 für ⟨4,2,m⟩, alle m ≥ 10“

Vorgesehen für Claude Fable (Claude Code), am besten in der Sitzung, die die Gesamtlesung (PR #1183) geschrieben hat. Ein anderes Modell als ChatGPT geht auch.

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` enthält; nenne ihn im Bericht. Du bist Leser, nicht Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11), dann `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` vollständig. Die Eingänge stehen in `erkundung/n2n/chatgpt-n4-beweisfassung.md`; weitere Dateien nur zum Nachschlagen, dann im Bericht nennen.

**Ziel:** Ist §§1–5 des Berichts ein richtiger Beweis von R_K(⟨4,2,m⟩) ≥ 6m + 2 für jeden Körper und jedes m ≥ 10, relativ zu den Eingängen der Beweisfassung?

Den Weg wählst du selbst. Was mich besonders interessiert:

- Die Richtungsvariation im Zweig δ = 0 (§3): Gelten (S_t), (C) und (P5) für jede maximalrangige Richtung als erste Sternrichtung, ohne dass etwas aus der ursprünglichen Basiswahl mitgeschleppt wird?
- Der Zweig δ = 1 (§4): die gemeinsame Bildgerade auch bei j = 1, der Basiswechsel x₃ ↦ x₂ + λx₃ und der Schluss U_* ⊆ M.
- Die Reichweite: Der Begleitchat meint, das Argument brauche nur s ≥ 2, schließe also δ = 0 schon ab m = 6 und δ = 1 ab m = 8 aus (`erkundung/n2n/begleitchat-lesenotiz-moonshots.md`, §1). Stimmt das?
- Lässt sich (P5) an einem Beispiel mit dim D ≥ 2 prüfen, oder gibt es einen Grund, warum solche Beispiele bei n ≤ 3 nicht vorkommen?

**Abbruchregel:** Findest du einen Fehler, der die Aussage für ein m kippt, beschreibe ihn genau und hör dort auf. Kein Lean, keine Arbeit an ⟨5,2,5⟩.

**Form:** Markdown-Datei `erkundung/n2n/gegenlesung-n4-alle-m.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Urteil zuerst: „trägt“, „trägt mit Reparatur“ (Reparatur ausschreiben) oder „Lücke“ (Stelle nennen). Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Programme, die du dafür schreibst, dürfen in denselben Pull Request unter `erkundung/n2n/gegenproben-n4/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
