Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-kette-63-13.md` (Pull Request 704)

Gegenlesung und Bestandsaufnahme von Claude Opus in Claude Code, Auftrag `auftrag-opus-kette-63-13.md`.

## Nachrechnung

Das LP-Skript aus Anhang A lief mit dem LP-Modul aus `chatgpt-zweiv.md` Anhang A und `python -I -B`. Die Ausgabe stimmt zeilengleich mit Anhang B (36 Zeilen):
- Die Zertifikatszeilen allein geben 63/13.
- Lässt man eine Zeile weg, sinkt der Wert, außer bei der Gleichung für ℓ.

## Ergebnis

1. **R:** In der Prosa ist R der Rang maximiert über alle Richtungen. In Lean ist es der Rang einer festen guten Richtung l = (1, t) (`GoodDirection`, `SlopeQuadratic.lean`).
   - RET (21) braucht nur eine Richtung mit beiden Koeffizienten ungleich null.
   - Das ist l bei t ≠ 0. Dafür ist nur ein kleiner Umbau von `exists_good_direction` nötig.
2. **K35a** steht als `degree_one_independent` in `lean/YangBounds/SlopeGrowth.lean`, über RatFunc k für jeden Körper und schon für h ∈ J. Das ist stärker als die Prosa.
3. **Rahmenlemmata:**
   - Br und T7: `brent_groups_gen`, `decomp_gen` (`FamBrent.lean`).
   - T-17′: `moving_second_brent_range'` (`SlopeHasse.lean`).
   - DK3 nur Prosa, von RET-v nicht gebraucht.
   - `triangle_witness` beschränkt in Charakteristik 2 nur D_E statt 𝒟. Ein kleiner Umbau genügt, weil die Fehlerbedingungen im Beweis schon stehen.
4. **Alle GA-Zeilen des Zertifikats stehen in Lean auf `main`.**
5. **Aufwand für Stufe 15:**
   - Für 2 ≠ 0 lässt sich 63/13 aus vorhandenen Lean-Sätzen zusammensetzen.
   - Für 2 = 0 fehlt die Rückkehrkette aus RET §2 und §3, vor allem der konstante Eingaberaum mit Hasse-Lift. Opus schätzt grob 2500 bis 4000 Lean-Zeilen in vier bis sechs Lean-Aufträgen.

## Einordnung

Damit ist Stufe 15 planbar. Sie ist kein Portierungsauftrag wie die Stufen 13 und 14, sondern braucht eigene Lean-Erkundung für die Rückkehrkette in Charakteristik 2. Die Fundstellen in der Tabelle sind von Opus mit grep gesucht, Lean hat Opus nicht gebaut.
