Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: C16 in Charakteristik 2, geschlossene Prosa für w = 0 und den Y-Linien-Zweig

Ergebnis als neue Datei `chatgpt-c16-char2-abschluss.md`; Justus legt sie ab. Die Prosa soll so geschrieben sein, dass Claude Code sie danach in Lean übertragen kann.

## Lage

Für m = 16, Profil C16, Charakteristik 2, ist in Lean (Paket 16, PR #531) bei B = 3 alles ausgeschlossen bis auf zwei Teile. Für beide ist nach Claude Code auch die Prosa nicht in sich geschlossen:
1. **w = 0 bei B = 3:** `chatgpt-c16.md` behandelt den Fall nicht. Die Vorarbeit `chatgpt-restprofile-15-16.md` §4.2 und §4.3 braucht das δ_T-Budget, eine Diagonalsurjektivität und das Normalformlemma.
2. **Y-Linien-Zweig bei w = 1, B = 3, R = 0, ν = 1**, mit (ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2). §4.2 von `chatgpt-c16.md` übernimmt (33) nur als notwendige Bedingung, und die Herleitung hängt an (24) aus der Vorarbeit. In Lean gilt der Gradientenweg ohne ν = 0 nur unter q_Y = 0 (`theta_grad_E0`). Bei q_Y = 1 bleibt der Anteil des ersten Brent-Fehlers außerhalb von Ω, der nicht in K′ liegt. Es fehlt eine Fassung von `koszul_squares` mit nur zwei Quadrat-Koszulrelationen, dazu der Kongruenzschluss für alternierende 3×3-Matrizen aus §4.5 der Vorarbeit.

Neu verfügbar ist deine eigene Gegenlesung `steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §2 und §3. Sie enthält eine charakteristikfreie Herleitung des Dreieckszeugen (C3)–(C6) und die Kappen δ_T ≤ min(h* + v + B, 2v + B, 2N) (C2).

## Aufgabe

1. **w = 0 bei B = 3:** Schließe den Fall in sich geschlossen aus. Benutze dabei die Kappen aus der Gegenlesung statt des alten δ_T-Budgets, wo das trägt. Nenne jeden benutzten Baustein mit Fundstelle. Bausteine, die schon in Lean vorliegen (Bericht 16), sind als solche zu kennzeichnen.
2. **Y-Linien-Zweig:** Leite (24) und (33) für diesen Zweig selbst her oder schließe ihn auf anderem Weg aus. Behandle ausdrücklich q_Y = 1 und den Fehleranteil außerhalb von Ω.
3. Gelingt einer der beiden Teile nicht, benenne die kleinste offene Teilaussage und, wenn möglich, eine exakte endliche Rechnung, die sie entscheidet.

## Lies

- `erkundung/char2-allgemein/chatgpt-c16.md` §0, §1, §4
- `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` §0, §2, §3, §4
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §2, §3
- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` (Zweig `claude/auftrag-lean-c16-22b6od`, falls PR #531 nicht gemergt ist), die Abschnitte zu Charakteristik 2 und „Wo es hängt“

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Ganzzahlige Rechnungen und endliche Prüfungen als ausführbares Python-Skript mit Rohausgabe.
- Am Ende eine Bilanz und eine kurze Liste der Schritte für Lean, mit den vorhandenen Lean-Sätzen aus Bericht 16, an die sie anschließen.
