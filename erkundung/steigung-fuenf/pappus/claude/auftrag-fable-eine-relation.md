Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Warum fehlt genau eine Dimension?

Du hast im letzten Lauf (`claude/fable-dichte-bloecke-codes.md`, beigelegt) die Kennzahl θ = δ/e, das duale Kriterium, Paarlemma, Punktsatz und die Vollrang-Schranke geliefert. Seitdem ist Folgendes passiert. Alles ist vom Begleitchat nachgerechnet, soweit nicht anders gesagt. Einzelheiten stehen in der beigelegten Lesenotiz.

- **Lücke in deinem §1:** Den Ausschluss von ℓ = 12 und 11 bei e = 2 hattest du auf δ ≥ 7 gestützt. Das kommt aus Claim A und gilt erst ab m = 12. ⟨3,2,11⟩ mit 54 und ⟨3,2,10⟩ mit 49 Produkten sind durch die bekannten Untergrenzen nicht ausgeschlossen.
- **Suche bei e = 2 (ChatGPT, zwei Läufe, beigelegt):** Gesucht wurde bei ℓ = 13 und ℓ = 12 über GF(7), GF(11), GF(13). Der Suchraum umfasste L9, Dreiecks- und additive Netze, freie Punktpartitionen, private Terme, bis zehn Umhängungen und deinen Punktsatz als exakten B1-Test. Kein Block mit x = 0. Jeder der rund 3000 ranggeprüften Blöcke hat x = 1, σ = 0: H ist erfüllt, die Farben sind direkt, die lokalen Ränge stimmen. Es fehlt genau eine Dimension, weil die ℓ Q-Erzeuger q_t = g_t ⊗ ρ_t modulo W eine Relation haben. Diese Relation lebt auf 5 bis 7 Termen. Bei ℓ = 14 dagegen gelingt der Block (64er, Kern beigelegt).
- **Über F₂ bei ℓ = 14 (Antigravity, SAT, beigelegt):** In 𝔐 gibt es keinen Block, das ist vollständig geprüft. Der beste Abstand ist (x, σ) = (1, 1), wieder mit genau einer Q-Relation (dim U = 38 statt 39). Er wird von drei Orbits erreicht.
- **Deine Tests T1 und T2 (ChatGPT, beigelegt):**
  - Die Prüfredundanz ist in allen sechs Blöcken gleich m.
  - Das Paarlemma gilt in 𝔐.
  - δ_c ist gleich dem Dreifachschnitt, wo die Voraussetzung gilt.
  - Der Punktsatz im Dreigeradenfall ist von Neon gegengelesen und trägt.
  - **Widerlegt** ist deine Aussage, über F₂ bestehe jeder Block in 𝔐 lokal nur aus Kanten und Triaden. Der binäre 79er hat Punkte mit vier gefärbten Tripeln auf zwei geometrischen Geraden und abhängigen Spalten je Gerade.
  - G2 (e = 4) zerfällt nicht: Die Stabilisatoralgebra besteht nur aus Skalaren.
- **Stand der Obergrenze:** R_K(⟨3,2,13⟩) = 64 für jeden Körper ≠ F₂, Steigung ≤ 64/13 dort.

## Die Frage

Woher kommt die eine Q-Relation, und ist sie erzwungen?

Konkret, nach deiner Wahl des Wegs:

1. **Hindernis:** Gibt es bei e = 2 und ℓ ≤ 13 (und über F₂ bei ℓ = 14) einen Grund, warum die Q-Erzeuger modulo W nie unabhängig sind? Das wäre eine Schranke vom Typ δ ≥ 7 innerhalb der Klasse, die nicht auf Claim A beruht. Schon für 𝔐 allein wäre sie wertvoll.
2. **Oder Konstruktion:** Wenn die Relation nicht erzwungen ist, welche Struktur würde sie vermeiden? Welche Anordnung von Punkten kleinen Rangs bräuchte ein Block bei ℓ = 13 oder 12?
3. **Ausblick auf e ≥ 4:** G2 ist unzerlegbar. Was sagt deine Antwort über die Ziele (e, ℓ) = (4, 27) und (4, 26) (Steigungen 123/25 und 59/12)? Gilt dort dasselbe Hindernis, oder öffnet das größere e einen Ausweg?

Du kannst gewichten, wie du willst. Ein sauberes Teilergebnis ist mehr wert als ein Überblick. Prüfe deine Behauptungen, wenn möglich, an den beiden beigelegten Kernen: dem x = 1-Kern bei ℓ = 12 und dem x = 0-Kern bei ℓ = 14. Wenn ein Schritt nur durch Rechnung entscheidbar ist, formuliere ihn als endlichen Test für ChatGPT.

## Form

Markdown. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Das Ergebnis steht vorn. Absätze tragen die Marken „hergeleitet“, „übernommen“, „gerechnet (Hand)“, „vermutet“ oder „offen“. Nie „bewiesen“ oder „gelöst“. Am Ende eine kurze Liste der Lücken.

## Beigelegte Dateien (unter `erkundung/steigung-fuenf/pappus/`)

1. `claude/fable-dichte-bloecke-codes.md` (dein letzter Lauf)
2. `begleitchat-lesenotiz-fable-dichte-bloecke.md` (Lesenotiz mit allen Nachträgen)
3. `claude/fable-dichte.md` (Satz 7, Bilanz, H)
4. `chatgpt-g2-klein.md` (wie der 64er-Block entstand)
5. `chatgpt-g2-erweitert.md` (Suche bei ℓ = 13 und 12, Q-Relationen)
6. `chatgpt-t1-t2-dichte-bloecke.md` (deine Tests T1, T2)
7. `antigravity-fano-sat-f2-l14.md` (SAT über F₂)
8. `chatgpt-g2-erweitert-best-7-12.json` (x = 1, ℓ = 12, GF(7); Q-Relation (0,4,3,4,4,0,1,0,0,0,0,0))
9. `chatgpt-g2-unter-14-best-7-14-714.json` (x = 0, ℓ = 14, GF(7))
10. `chatgpt-g2-unter-14.md` (erster Suchlauf, Konventionen)

Format der Kerne: `points[t]` sind die drei Eckpunkte (g, h, g + h, projektiv normiert) von Term t, `weights` die 2 × ℓ-Gewichtsmatrix. Die Konvention für q_t, W und U steht in `chatgpt-g2-unter-14.md` §2 und §4.
