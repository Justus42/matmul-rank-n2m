Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-a9-se9-system.md` (Pull Request 845)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-a9-se9-system.md`, mit Skript `claudecode-a9-se9-system.py`. SHA-256 des Berichts beginnt mit `cdd32845bfafc893`. Gelesen: §2 ganz, Zusammenfassung im Chat. Das Skript hat der Chat mit SymPy 1.14.0 neu ausgeführt (`python3 -I -B …`, etwa 3 min); alle Zahlen stimmen. Abweichung nur in der Reihenfolge der drei Beispiel-Tupel einer Zeile der Reichweitenrechnung (K₄ minus Kante, Blatt am Grad-drei-Knoten): vermutlich Mengen-Reihenfolge über den Hash-Startwert; Anzahlen (144 000 Fälle, 180 mit dim ≥ 3) gleich.

## Ergebnis

**übernommen (Quelle)** —
1. **Die K₄-Außenform von (6,3,1) ist leer,** für alle Kostenfälle und auch für die Einheitsfälle. Argument (§2.2, von Claude Code allein):
   - (R0, R1) An jedem K₄-Knoten tragen nur die drei Kanten bei; die Knotengleichung aus RE1 (RS7 am Knoten) lässt für die drei Kantenkoeffizienten höchstens eine Gerade zu, weil die drei Richtungen paarweise unabhängig und die γ aus ZA6 verschieden sind.
   - (R2) Über alle vier Knoten bilden die Λ-Koeffizienten höchstens einen zweidimensionalen Raum (Paarungs- und Dreiecksargument im K₄).
   - (R3) R ist dreidimensional und nach RS6 injektiv in F^Λ (eine Relation nur auf den vier äußeren Geraden hätte höchstens vier aktive Geraden). 3 > 2.
   - Nicht gebraucht: d_H, P, Q, g_H, β, J, p_H. Nebenbefund: β = α.
2. **Rechnung:** Gröbner-Basen der lokalen Knotensysteme über GF(2) ergeben {1}; Suche über GF(2), GF(4), GF(8) findet global höchstens Dimension 2; Gegenproben ohne verschiedene γ, ohne unabhängige Richtungen oder ohne volles R werden lösbar.
3. **Reichweite (§4), nur generisch gerechnet:** K₃ mit drei Blättern fällt nicht unter das Argument; die übrigen vier Außenformen nur, wenn die τ an jedem Knoten verschieden sind, was außerhalb von K₄ kein Eingang ist. (6,4,0) unberührt.
4. **Offen für eine Gegenlesung:** RE1 für alle c ∈ R auch mit c_E ≠ 0; Übertragung von ZA6 auf r = 6; RS6 für die vier äußeren Geraden; dim R = 3.

## Einordnung

**hergeleitet (Prosa)** —
- Kurz und, soweit der Chat sieht, schlüssig: R1 ist reine lineare Algebra in der Ebene, R2 ein Graphenargument, R3 eine Zählung mit RS6 (gegengelesen). Bemerkenswert ist, dass es **ohne Einheitsrelation** auskommt; das ist genau das Werkzeug, das bei r ≤ 6 fehlte, hier allerdings nur für die starre K₄-Form.
- **Leitlinie (Übergabe):** Die gemeinsame Bedingung, die das Addieren lokaler Einsparungen verhindert, ist hier die gemeinsame Wurzel α mit verschiedenen γ an den Knoten (ZA6): Sie macht jeden Knoten lokal starr (höchstens eine Gerade), und die Kopplung über die Kanten verhindert, dass die lokalen Freiheiten sich zu drei Dimensionen addieren. Abhängig von A₉-Zahlen über RS6 (vier Paarzeilen) und dim R = 3.
- Gegenlesung durch ein Modell einer anderen Familie nötig. Auftrag an ChatGPT: `auftrag-chatgpt-gegenlesung-a9-se9.md`.

**offen** — die anderen fünf Außenformen von (6,3,1); (6,4,0); übrige Tripel mit r ≤ 6.
