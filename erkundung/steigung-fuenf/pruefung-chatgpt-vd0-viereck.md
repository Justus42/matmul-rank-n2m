Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-vd0-viereck.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Antwort ganz.

## Inhalt

**übernommen (Quelle)** — ChatGPT zum Auftrag (VD₀), im exakten Split-Fall mit d = 0, blocktreu, mit verschiedenen Rohgeraden und generischer Karte wie in Fables (P5):

- **Vierecksfall ausgeschlossen:** Das gilt auch bei mehrdimensionalen Y-Blöcken und in Charakteristik 2. Die Paarrelationen erzwingen in jedem aktiven Blockpunkt eindimensionale aktive Anteile (V2). Der aktive Kanalraum hat dann Dimension ≤ 3 (V3), und der Widerspruch kommt aus der Quotientenbasis (V4).
- **Kanalbilanz (V5):** 2b_I ≥ 4s − 3r_I für jeden Ω-Träger I mit s = |I|, r_I = dim R_I und b_I der Dimension der aktiven Blockanteile.
- **Träger der Größe sieben ausgeschlossen:** über (V5) und eine lokale Schranke (V6). Damit fallen alle quadratischen Pakete mit höchstens sieben Rohgeraden im Träger.
- **Offen:** Ab Größe acht schließt das nicht mehr. Es fehlt jede Verbindung zu η; 𝔥₂ ≤ 4η bleibt offen.

## Im Begleitchat nachgerechnet

**hergeleitet (Prosa)**

- **(V5):** Die Lifts zu I liegen in V_I ∩ ker π_g und spannen bei d = 0 einen Raum der Dimension s − r_I. Also ist dim W_I ≤ b_I − s + r_I. Bei generischer Karte ist g(P) ≠ 0 an den Blockpunkten, daher V_I ⊂ V ∩ (A⊗W_I). Die s unabhängigen θ_i liegen deshalb in einem Bild der Dimension ≤ 3·dim W_I − b_I. Zusammen folgt 2b_I ≥ 4s − 3r_I.
- **Gegenprobe Viereck:** Mit s = 6 und r_I = 2 verlangt (V5) b_I ≥ 9. Das Viereck hat nach (V2) sieben Punkte mit je höchstens eindimensionalem Anteil, also b_I ≤ 7. Der Widerspruch folgt also schon aus (V5) und (V2). Das passt zu (V3)/(V4).
- **Größe sieben:** (V5) verlangt b_I ≥ 11. Die Schranke (V6) und ihre Summation auf b_I ≤ 11 habe ich nicht nachgerechnet, ebenso wenig die Gruppenzerlegung 3, 3, 1.

## Einordnung

**hergeleitet (Prosa)** — Die Kanalbilanz (V5) ist die erste Ungleichung in dieser Linie, die die Quotientenbasis mit den Blockdimensionen eines einzelnen Relationsträgers koppelt. Für das Ziel 𝔥₂ ≤ 4η reicht sie nicht: Sie schließt kleine Träger aus, beschränkt aber nicht die Gesamtdimension des Paketraums. Die Voraussetzungen sind verschiedene Rohgeraden und eine generische Karte. Mehrfache Rohgeraden sind nicht abgedeckt.

## Offen

**offen** — Die Gegenlesung außerhalb von OpenAI steht aus, vor allem für (V2), (V3) und (V6). Die Paketmessung von Claude Code (Auftrag `auftrag-claudecode-paketmessung.md`) zeigt, ob 𝔥₂ an den HK-Daten überhaupt positiv wird.
