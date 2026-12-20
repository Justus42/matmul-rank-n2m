# V-C12-neuer-ansatz-global: Globale Wege zum Ausschluss von C₁₂ über F₂

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-fable-c12-neuer-ansatz.md`):** C₁₂ über F₂ mit einem globalen oder strukturellen Argument ausschließen, das nicht über die Restliste geht. Außerhalb der Stufen. Was trägt, steht in `erkundung/a10-a12/fable-c12-neuer-ansatz.md`. Hier stehen die Wege, die nicht tragen.

## 1. Die Zählidentität r = 6m − |Ω| + σ/2 allein

- **Idee (hergeleitet):** Bei C₁₂ ist |Ω| = 15 + u, also σ₁ + σ₂ + σ₃ = 4 + 2u. Man hofft, dass die drei Fehlbeträge nicht zugleich so groß sein können.
- **Woran es scheiterte (hergeleitet):** Aus dem Wörterbuch folgt nur σ₁ ≥ u. Bei u = 2 und ℓ₀ = 0 ist σ₁ = dim V₀ − 19, σ₃ = 6 − Σ(dim D_c − β_c), σ₂ = 21 + Σ(dim D_c − β_c) − dim V₀. Jede Verteilung mit 21 ≤ dim V₀ ≤ 27 ist zulässig.
- **Was man daraus lernt:** Die Identität ist Buchhaltung. Sie verbietet erst etwas, wenn die Klassen unabhängig sind, und das sind sie nur auf den Stellen mit Signatur null.

## 2. Einsetzen mit R_F₂(⟨3,2,11⟩) = 55 allein

- **Idee (hergeleitet):** Lemma S gibt dim(V ∩ (F₂³ ⊗ U′)³) ≤ 2j − 1 für jeden Teilraum U′ der Dimension j. Der reine Y-Teil ∏ B_c hat Dimension 23 − u. Man sucht ein U′, das die Schranke verletzt.
- **Woran es scheiterte (hergeleitet):** Für U′ = X steht 21 ≤ 23 da, mit Lücke genau u. Für kleine U′ verlangt die Schranke nur, dass die 21 Räume W_{P,c} sich paarweise trivial schneiden und nirgends zu dicht liegen. Die Schranken von links (höchstens 5 je Punkt, 11 je Gerade für Σ_c dim W_{P,c}) sind bei Summe 21 erfüllbar.
- **Was man daraus lernt:** Einsetzen liefert die Ungleichung, mit der die Relationenzählung arbeitet, aber keinen Widerspruch für sich.

## 3. Die duale Identität (rechter Rang statt linker)

- **Idee (hergeleitet):** Das Wörterbuch ist in ℓ und ρ symmetrisch. Mit den Stellen vom rechten Rang eins an der Stelle von Y gilt dieselbe Identität. Zwei Identitäten könnten zusammen mehr sagen.
- **Woran es scheiterte (hergeleitet):** Beide haben dasselbe V₀ und dieselben D_c. Die zweite liefert nur σ₁ ≥ Zahl der Stellen mit linkem Rang zwei und rechtem Rang eins. Über die Y-Stellen mit rechtem Rang zwei, also fast alle, sagt sie nichts.
- **Was man daraus lernt:** Die Asymmetrie 3 gegen m ist nicht nutzbar; der Engpass sitzt links.

## 4. Fünf Farben über F₄

- **Idee (hergeleitet):** Ein binäres Verfahren ist auch eines über F₄. Dort gibt es die Farben ω, ω̄. Die Ω-Stellen sitzen an ω auf den 14 nichtbinären Punkten der sieben binären Geraden, und die sechs Rahmen einer Geraden zerfallen in zwei Dreierklassen nach dem Punkt. Das wäre eine Größe, die F₂ von F₄ trennt.
- **Woran es scheiterte (hergeleitet):** An ω hat keine Stelle linken Wert null. (W2) zählt dort nichts, und die Zählidentität mit den Farben (ω, ω̄, c) gibt nur |Y_c| ≤ 33 + |Ω|.
- **Was man daraus lernt:** Die Kraft der drei binären Farben kommt daher, dass jede Y-Stelle in einer Farbe verschwindet. Über F₄ verschwindet an den neuen Farben nichts.

## 5. Der Grad von H

- **Idee (hergeleitet):** H ist am generischen Parameter ein Raum von Abbildungen X → F³ der Dimension vier. Als Unterbündel des trivialen Bündels über der Parametergeraden hat es einen Grad ≥ 0. Grad null heißt: H ist konstant, also über F₂ definiert. Der Grad erfasst H unabhängig von seiner Definiertheit.
- **Woran es scheiterte (hergeleitet):** In den Fünferfällen ist H der Kern von 𝒟 ⊗ O → O(2 − e), der Grad also höchstens 2 − e. Das ist Lemma B. Eine weitere Schranke, etwa aus den Grenzräumen an den drei binären Farben, habe ich nicht gefunden: Dort ist nur dim H_c ≥ 4 erzwungen.
- **Was man daraus lernt:** Der Grad ist die richtige Größe für „H nicht binär“, aber ohne eine zweite Ungleichung leer.

## 6. Die straffe Maschine auf alle Ω-Stellen ausdehnen

- **Idee (hergeleitet):** Die Relationenzählung auf U^⊥ statt auf F₂^{Ω₀} führen. Dort ist die Klassenabbildung noch bijektiv.
- **Woran es scheiterte (hergeleitet):** Der Auslassungsschluss (L) braucht, dass Teilsummen von Klassen nicht verschwinden. Teilmengen eines Trägers in U^⊥ liegen im Allgemeinen nicht in U^⊥. Außerdem haben die Stellen mit Signatur ≠ 0 Endpunkte außerhalb der Farbräume; nach Lemma H sind dort affine Muster über mindestens vier weitere Punkte möglich, und (G) und (S) gelten nicht.
- **Was man daraus lernt:** Die Maschine reicht genau so weit wie die Signatur null. Für die Reste mit ℓ₀ > 0 kommt hinzu, dass der Y-Raum E_Y kleiner ist als der Spann der gekreuzten Y-Tensoren; an nichtstraffen Verfahren der Länge 5m gibt es dann Relationen mit nur vier Stellen (`erkundung/a10-a12/fable-c12-neuer-ansatz/lauf-datensatz.txt`).

- **Runde und Datum:** fable-c12-neuer-ansatz, 20.12.2026.
