Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Ist ℓ = 13 bei e = 2 in 𝔐 unmöglich?

Dein letzter Lauf (`claude/fable-eine-relation.md`, beigelegt) hat die Sätze A bis D und die Tests T6 bis T10 geliefert. Seitdem ist Folgendes passiert. Einzelheiten stehen in der beigelegten Lesenotiz §10 und §11.

- **Gegenlesung (ChatGPT):** A und B tragen, B unter σ_f(Ω) = 0. C trägt mit Reparatur: Bei abhängigen Spalten ist die Paarformel nur eine Untergrenze. D trägt mit Reparatur: Die Fallliste war unvollständig, und der Fall (4, 3, 2) war zu knapp begründet.
- **T6/T7:** Alle zwölf x = 1-Kerne im Repo scheitern an genau einer Richtung, deren Kollapsverlust das Budget um eins übersteigt. Der minimale Teilkern ist jedes Mal der Q-Träger. Deine Vorhersagen am 64er stimmen exakt.
- **T8:** ChatGPT hat bei ℓ = 13 (e = 2, GF(7), GF(11), GF(13)) mit deinen Bedingungen als harten Filtern gesucht. Kein einziger Kandidat besteht alle Filter. Im konstruktiven Lauf (118 Rangmuster) bleibt in **jedem** Muster eine Gleichheitskomponente der Rang-1-Punkte, die keine zulässige Richtungsklasse überdeckt. Auch eine koordinatenfreie kombinatorische Stichprobe fand keinen Zeugen. Drei Obstruktionen liegen als JSON bei.
- **Geradenkomponenten-Schranke (ChatGPT, nicht gegengelesen):** x(Ω) ≥ Σ_C L_C − B(T), summiert über die Zusammenhangskomponenten je geometrischer Gerade im Komplement eines Schnitts. Das verallgemeinert deinen Satz C. Im reinen Ein-Gewichts-Fall ist es eine Zyklenzahl, also Whiteleys graphischer Fall.
- **e = 4:** Die beiden unzerlegbaren Beinahetreffer bei ℓ = 27 und 26 scheitern je an einem Hyperebenenschnitt vom Rang 3 (Dreifachtripel). Vom Begleitchat exakt nachgerechnet.
- **Starrheit:** Die Übersetzung trägt als gewichtetes Inzidenz-Hebungssystem im Sinne von Whiteley 1989, nicht als Stabwerk.

## Die Frage

Kannst du beweisen, dass es in 𝔐 bei e = 2 keinen Block mit ℓ ≤ 13 gibt, also ℓ ≥ 14? Oder findest du die Stelle, an der ein solcher Beweis notwendig scheitert, und damit ein Muster, das ChatGPT gezielt bauen könnte?

T8 legt nahe, dass der Widerspruch schon kombinatorisch entsteht. Er entsteht im Zusammenspiel von Rang-1-Punkten (die Gleichheitskomponenten von Richtungen erzwingen), Paarlemma, Straffheit und Kollapsbudget, noch bevor Koordinaten eine Rolle spielen. Wie du den Beweis anlegst, entscheidest du. Brauchbar wären auch Teilergebnisse: etwa ℓ ≥ 14 unter einer klar benannten Zusatzannahme, oder der Ausschluss von ℓ = 12 und ℓ = 11 allein.

Zweitens, kürzer: Was folgt aus deiner Antwort für e = 4? Welches Rangprofil müsste ein Block bei (4, 27) haben, damit kein Hyperebenenschnitt kollabiert?

Prüfe deine Behauptungen, wo möglich, an den beigelegten Daten. Entscheidbare Rechenschritte formuliere als endlichen Test für ChatGPT.

## Form

Markdown. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Das Ergebnis steht vorn. Absätze tragen die Marken „hergeleitet“, „übernommen“, „gerechnet (Hand)“, „vermutet“ oder „offen“. Nie „bewiesen“ oder „gelöst“. Am Ende eine Liste der Lücken.

## Beigelegte Dateien (unter `erkundung/steigung-fuenf/pappus/`)

1. `claude/fable-eine-relation.md` (dein letzter Lauf)
2. `begleitchat-lesenotiz-fable-dichte-bloecke.md` (Lesenotiz, besonders §9 bis §11)
3. `chatgpt-gegenlesung-eine-relation.md`
4. `chatgpt-t6-t7-eine-relation.md`
5. `chatgpt-t8-kollapsfilter.md`
6. `chatgpt-t8-obstruktionen/obstruction-7.json`
7. `chatgpt-whiteley-geradenkomponenten.md`
8. `claude/fable-dichte.md` (Satz 7, H)
9. `chatgpt-g2-unter-14-best-7-14-714.json` (x = 0, ℓ = 14, zum Vergleich)
