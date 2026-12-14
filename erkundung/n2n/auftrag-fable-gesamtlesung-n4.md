Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable (Claude Code): Gesamtlesung der Beweisfassung zu ⟨4,2,m⟩, m = 6 bis 9

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand 5932fc9fdd31417be71c04827335b164b39ea4ba. Du bist Leser, nicht Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11), dann `erkundung/n2n/chatgpt-n4-beweisfassung.md` vollständig. Weitere Dateien nur, wenn du eine Stelle nachschlagen musst; nenne sie dann im Bericht. Jason Yang, arXiv:2609.14393v3, darfst und sollst du direkt lesen.

**Ziel:** Ist das ein richtiger Beweis von R_K(⟨4,2,m⟩) ≥ 6m + 2 für jeden Körper K und m = 6, 7, 8, 9?

Lies die Fassung am Stück, wie ein kritischer Gutachter. Alle bisherigen Gegenlesungen stammen aus einer einzigen Sitzung eines Modells (Gemini 4 Neon) und haben jeweils nur ein Glied gelesen; dein Wert liegt darin, das Ganze zu sehen. Den Weg wählst du selbst. Was mich besonders interessiert:

- Stimmt die Übernahme aus Yang: Gleichung (1) in genau dieser Normalform, mit dim Q = m + 1, und Satz 2 für m ≥ n = 4 über jedem Körper? Vergleich mit dem Original, nicht mit den Repo-Berichten.
- Ist der Fallbaum in §§5 und 6 vollständig, oder fällt ein Fall (ρ, δ, dim D) zwischen die Zweige?
- Gibt es eine Stelle, an der stillschweigend eine Generizität, Basiswahl oder Charakteristik vorausgesetzt wird, die an anderer Stelle nicht mehr gilt (etwa nach dem Basiswechsel x₃ ↦ x₂ + λx₃)?
- Was ist der schwächste Schritt, und wie würdest du ihn absichern?

**Abbruchregel:** Findest du einen Fehler, der die Aussage für eines der vier m kippt, beschreibe ihn genau und hör dort auf. Keine neuen Ausschlüsse für m ≥ 10, kein Lean.

**Form:** Markdown-Datei `erkundung/n2n/fable-gesamtlesung-n4.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Urteil zuerst: „trägt“, „trägt mit Reparatur“ (Reparatur ausschreiben) oder „Lücke“ (Stelle nennen). Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
