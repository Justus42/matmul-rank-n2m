# V-C12-quotient-222: Die Stellen im Träger von U bei C₁₂ über F₂

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-fable-c12-quotient-222.md`):** die Stellen im Träger von U ausschließen, sodass Satz C aus `erkundung/a10-a12/fable-c12-neuer-ansatz.md` zu einem Widerspruch wird, für einen der Reste Nr. 3 bis 6 oder einen der Fälle e = 0, e = 1. Außerhalb der Stufen. Was trägt, steht in `erkundung/a10-a12/fable-c12-quotient-222.md`. Hier stehen die Wege, die nicht tragen.

## 1. ker ζ als Produkt reiner Teile

- **Idee (hergeleitet):** Für ζ ∈ U ist ker ζ ⊇ V_Y ein Raum der Dimension 22. Wäre er ein Produkt reiner Teile, so liefe die straffe Maschine auf den Stellen außerhalb des Trägers von ζ, mit höchstens einer Klassenabhängigkeit.
- **Woran es scheiterte (hergeleitet aus Lemma B, übernommen):** In Nr. 3, 4, 6 ist für eine aktive Stelle T(ρ_c) ≡ γ_c(T)·(zweiter Punkt) modulo ⟨ℓ_c⟩ bei e = 0 und ≡ γ_c(T)·d_t bei e = 1, mit γ_c(T) = c(T)(v_c). Wegen r ≥ 2 sind mindestens zwei γ_c ungleich null. Also hat jede aktive Stelle in mindestens zwei Kanälen einen Endpunkt außerhalb des Farbraums. ker ζ = V_Y ⊕ ⟨z(t)⟩ hat dann dieselben reinen Teile wie V_Y.
- **Was man daraus lernt:** „H nicht binär“ (r ≥ 2) heißt in binärer Sprache genau: Die Signatur stört zwei Farbkanäle zugleich. Ein Farbraum-Argument kann die aktiven Stellen nicht einzeln aufnehmen.

## 2. Quotient nach d mit dem Rang von ⟨2,2,12⟩

- **Idee (hergeleitet):** Im Fall e = 0 liegen die aktiven Stellen auf den drei Geraden durch d. Im Quotienten nach d werden sie zu Stellen vom linken Rang eins. Der Rang 42 von ⟨2,2,12⟩ (übernommen, Shitov) sollte ihre Zahl begrenzen.
- **Woran es scheiterte (hergeleitet):** Der Quotient hat Länge 47 − δ_d mit δ_d = dim(V ∩ (d ⊗ X)³). Der Rang gibt nur δ_d ≤ 5. Die Zählidentität für ⟨2,2,m⟩ gibt, ohne Shitov, mindestens 1 + δ_d Stellen auf den Geraden, die d meiden. Zusammen mit Dots Schranke (mindestens 5 − z_d) bleibt das unter der oberen Schranke 9 + s für die inaktiven Stellen. Die aktiven Stellen selbst zählt keine der Ungleichungen.
- **Was man daraus lernt:** Ein Quotient hilft nur, wenn er nahe am Rang liegt. Hier fehlen bis zu fünf Produkte, und die Fehlbeträge sind frei.

## 3. Satz F mit dem Einsetzen schließen

- **Idee (hergeleitet):** In Nr. 3 enthält X einen binären Raum Z = F₂³ ⊗ λ₁, der bei s = 0 an sechs Punkten Q einen Vektor x(Q) ∈ W_Q hat. Sechs reine Tensoren in F₂³ ⊗ Z wären mehr als die fünf, die das Einsetzen erlaubt.
- **Woran es scheiterte (hergeleitet):** Das Einsetzen zählt nur Tensoren Q ⊗ w mit w in einem Farbraum W_{Q,c}. x(Q) liegt in der Summe der drei Farbräume und kann gemischt sein. Ein gemischter Vektor zählt nicht.
- **Was man daraus lernt:** Die Farbzerlegung der W_Q ist die Größe, die fehlt. Inaktive Stellen mit η_t = λ₁ würden Farbreinheit an ihren drei Punkten erzwingen.

## 4. Die Relationen ℛ allein aufzählen

- **Idee (hergeleitet):** X ⊂ F₂³ ⊗ F₂⁵ ist durch einen dreidimensionalen Relationsraum ℛ bestimmt. Notwendige Bedingungen an ℛ (Summe der Punktdimensionen mindestens 21, höchstens 4 je Punkt, höchstens 11 je Gerade, s ≤ 1, k_H = 12) könnten alle ℛ ausschließen.
- **Woran es scheiterte (nachgerechnet, `erkundung/a10-a12/fable-c12-quotient-222/lauf-konstanter-teil.txt` und eine Nebenrechnung):** Nur der Fall ohne konstanten Teil fällt. Mit konstantem Teil der Dimension 1, 2, 3 bleiben rund 14 000, 150 000 und 35 000 Teilräume (vor Symmetrie).
- **Was man daraus lernt:** Die Entscheidung liegt nicht bei ℛ, sondern bei den Teilräumen Λ_{P,c} und den Stellen. Eine gestufte Suche müsste dort weitergehen.

## 5. Kanalsumme für aktive Stellen

- **Idee (hergeleitet):** Für inaktive Stellen liegt die Kanalsumme im neundimensionalen Raum 𝒦 der affinen Relationen. Dasselbe für aktive Stellen gäbe eine Schranke für alle 17.
- **Woran es scheiterte (hergeleitet):** Die Kanalsumme einer aktiven Stelle hat den nichtsymmetrischen Teil N_t ⊗ c₁ und einen symmetrischen Teil mit Diagonale ungleich null. Nur Differenzen von Stellen derselben Geraden liegen in Φ(B), und auch sie nicht in Alt₀ ⊗ Λ.
- **Was man daraus lernt:** Für die aktiven Stellen fehlt ein Raum fester kleiner Dimension, in dem sie unabhängig liegen müssen.

- **Runde und Datum:** fable-c12-quotient-222, 20.12.2026.
