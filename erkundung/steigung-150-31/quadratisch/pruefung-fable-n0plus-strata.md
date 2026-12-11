Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu den Fable-Gegenlesungen von N0+ und der Strata (PR #555)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: beide Antworten ganz.

## N0+ und 354/73 (`claude/fable-gegenlesung-n0plus.md`, rund 0,93 US-$)

**übernommen (Quelle)** — Alle drei kritischen Stellen tragen:

1. **Disjunktheit vor c₁:** (c₁W + c₂W) ∩ U_S ⊆ Z ∩ K′ = 0, mit Z_H ⊆ Θ(J³₀), T7 und U_S ⊆ K′ nach Definition.
2. **Disjunktheit nach c₁:** c₁ ist auf ganz F^Ω ein invertierbarer Diagonaloperator, also vertauscht er mit Schnitten.
3. **Zählung in 𝒬:** Sauber gefasst als Quotient 𝒬 / c₁U_S. u_S steht in der Schranke genau einmal; ein doppelter Abzug liegt nicht vor.

Die zwei zusätzlichen Zeilen tragen ebenfalls:

- **`eps-nu-us`:** über L2, im selben Rahmen wie N0+.
- **`DS-u-us-ell0`:** reine lineare Algebra, EV (8).

Das Zertifikat benutzt keine Zeile aus GA §1.5. Gesamturteil: 354/73 ist charakteristikfrei gedeckt, unter den Eingängen der 63/13-Kette. Offen war für Fable nur die Fundstelle von RET-v.

**hergeleitet (Prosa)** — Zu RET-v: Die Zeile gehört zur Rückkehrkette (`char2-allgemein/bauplan-rueckkehrkette.md`, Gegenlesung `pruefung-opus-gegenlesung-ret.md`) und damit zur 63/13-Kette, die laut README (Punkt 15) in Lean vorliegt. Neu gegenüber dem Lean-Bestand sind also genau drei Dinge: N0+, `eps-nu-us` und `DS-u-us-ell0`. Ob diese beiden Zeilen schon in Lean stehen, habe ich nicht geprüft. Die Gegenlesung stammt von einem anderen Modell als der Autor (ChatGPT), aber aus der Claude-Familie.

## Strata aus PR #555 (`claude/fable-gegenlesung-strata.md`, rund 1,50 US-$)

**übernommen (Quelle)**

- **Astra 3:** trägt mit vier Ergänzungen, unter anderem einem fehlenden Schritt a_i·Z ⊆ K″ und der aus R8 übernommenen Zeile ε ≤ d_Ω + t_λ.
- **73/15 (d_Ω = 1):** Die Arithmetik stimmt, aber (G1) ist in AR nicht ausgeführt. Das Ergebnis ist also bedingt, und es braucht 2 ≠ 0.
- **243/50 (A1):** trägt mit Ergänzung, braucht 2 ≠ 0. A1 ist eine Kombination vorhandener Zeilen des 2 ≠ 0-LP und hebt allein nur auf 606/125. Die Bedingung o(m) ist nicht nötig: Bei 2 ≠ 0 gilt r/m ≥ max(606/125, 243/50 − δ/10) für d_Ω ≤ δ·m.
- **44/9 und 93/19:** gelten nur im Fall d_Ω = 0, also nicht am Optimum.
- **Ohne Stratumannahme:** Es bleibt bei 606/125 (2 ≠ 0) bzw. 63/13 (Charakteristik 2).
- **Neu, A1\*:** In jeder Charakteristik gilt 3m + 2v + 7d_Y + 19e + 6h* + 2ν ≤ 10x + 5d_Ω + δ_T. Die Lücke zwischen 63/13 und 606/125 ist genau δ_T. In Charakteristik 2 liegt der Hebel also bei einer Kappe für δ_T.

**hergeleitet (Prosa)** — Die Strata heben die allgemeine Schranke nicht. Der Wert 44/9 aus dem LP (PR #951) gehört zum Sonderfall d_Ω = 0. Die Lesenotiz zum Extremalprofil hat ihn zu hoch gewichtet. Zusammen mit N0+ steht jetzt neu 354/73 charakteristikfrei, über dem bisherigen 606/125 bei 2 ≠ 0.

## Offen

**offen** — Drei Dinge sind offen:

- ein LP mit N0+ zusätzlich im 2 ≠ 0-System, also mit A1 und den odd-Zeilen;
- eine Kappe für δ_T in Charakteristik 2;
- die Formalisierung von N0+ und der zwei Zeilen in Lean.
