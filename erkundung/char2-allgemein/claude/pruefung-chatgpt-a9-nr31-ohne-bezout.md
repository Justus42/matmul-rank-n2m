Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-a9-nr31-ohne-bezout.md`

**übernommen (Quelle)** — ChatGPT ersetzt in Nr. 31 (Paket N, `torus_bound`) das projektive Bézout mit lokalen Längen durch eine univariate Elimination. Der Weg:

- In der Karte x₂ = 1 führt die zweite Gleichung zu D(t)·u = t·B(t).
- Elimination von u liefert ein nichtnulliges Polynom H vom Grad ≤ 3 in t.
- Die einzige mögliche singuläre Faser (D = B = 0) enthält höchstens zwei Punkte, nämlich Nullstellen einer Quadrik in u. Dann ist H = (T + t₀)²·J mit J vom Grad ≤ 1, und außerhalb der Faser bleibt höchstens ein Punkt.
- Ergebnis: höchstens 3 Toruspunkte, über jedem Körper der Charakteristik 2. Ohne Teilerfremdheit, ohne algebraischen Abschluss, ohne das Rangziel im Grad zehn.
- Dazu ein Bauplan N1 bis N8 für Lean. N8 muss an die tatsächliche Schnittstelle aus Paket M angepasst werden.

**gerechnet (Programm)** — `begleitchat-pruefung-a9-nr31.py` (sympy, modulo 2) bestätigt:

- (3): die zweite Gleichung ist D·u − t·B;
- die Elimination: D²·(u²A − cu − dt) − t²·H liegt im Ideal von D·u − t·B (Rest null);
- die Koeffizienten (5);
- die Identität (6): e·d·h₀ + c·f·h₁ = d²·Δ;
- (8) und die Faktorisierung (11) H = (T + t₀)²·J unter c = e·t₀², d = f·t₀.

Nicht nachgerechnet sind die Fallunterscheidung und die Zählung in §1.3 und §1.4. Diese Prosa ist kurz und elementar, aber nicht gegengelesen.

**offen** — Gegenlesung durch ein Nicht-OpenAI-Modell. Abgleich mit der tatsächlichen Schnittstelle CubicData, sobald Paket M vorliegt. Danach Auftrag für Paket N auf diesem Weg statt über Bézout.
