# V-BA: Wege zu einer kürzeren Beweisarchitektur für m = 10–12 über F₂

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-fable-beweisarchitektur.md`):** ein kürzerer, einheitlicher Beweis für R_F₂(⟨3,2,m⟩) = 5m bei m = 10, 11 und wenn möglich 12. Außerhalb der Stufen. Was trägt, steht in `erkundung/a10-a12/fable-beweisarchitektur.md`. Hier stehen die Wege, die nicht tragen.

## 1. Projektion auf neun Spalten über H allein

- **Idee (hergeleitet):** Im straffen Fall mit n = 3 bilden die drei Abbildungen Y aus H die rechten Werte X surjektiv auf F₂³ ⊗ H₀* ab. Jeder rechte Wert wird ein reiner Tensor P ⊗ η, alle Pfadwerte werden symmetrisch. Man hofft auf einen Widerspruch im neundimensionalen Bild, unabhängig von m.
- **Woran es scheiterte (hergeleitet):** Das Bild ist widerspruchsfrei. Drei Kopien des Hopcroft–Kerr-Verfahrens für ⟨3,2,3⟩ (Ω-Stellen auf den drei Seiten eines Dreiecks, an sechs Punkten je eine volle Farbe) erfüllen alle Bedingungen des Bildes: k_H = 9, L = 18, direkte Farbräume mit Summe 18, neun unabhängige Klassen. Der Widerspruch sitzt im Kern K der Projektion (Dimension m − 9), nicht im Bild.
- **Was man daraus lernt:** H hilft erst zusammen mit K. Für m = 10 ist K eine Gerade und der Weg gangbar, für m = 11, 12 verzweigt er. Der Bericht benutzt H deshalb nicht.

## 2. Rekursion auf dem Kern K

- **Idee (hergeleitet):** V₀ ∩ (F₂³ ⊗ K) hat in F₂³ ⊗ K die Kodimension dim K + 1, dieselbe Zahlenform wie ein straffer Datensatz für m′ = m − 9. Wäre es einer, fiele jedes straffe Verfahren mit n = 3 für alle m.
- **Woran es scheiterte (hergeleitet und nachgerechnet):** Die Klassen im Kern kommen von Relationen. Eine Relation trifft mindestens sechs Geraden und ist keine einzelne Stelle mit Rahmen. Außerdem wäre der Schluss zu stark: Die binären Verfahren der Länge 5m − 1 für m = 16, 17, 18 sind straff (`erkundung/a10-a12/fable-beweisarchitektur/lauf.txt`).
- **Was man daraus lernt:** Kein Ausschluss straffer Verfahren kann für alle m gelten. Jeder Kandidat muss an m = 16 scheitern. Diese drei Verfahren sind die Positivkontrolle.

## 3. Punktdirektheit allein aus d = 0

- **Idee (hergeleitet):** Bei g = d = 0 ist C = K′ ⊕ F^Ω, also K′|_Y invariant unter den a-Multiplikatoren und nach Punkten zerlegt. Daraus sollte e_c = 0 für Astras Endpunkträume folgen, und seine Induktion wäre überflüssig.
- **Woran es scheiterte (hergeleitet):** Die Zerlegung betrifft die Werte der Y-Stellen. Ein Ω-Endpunkt P ⊗ u kann in D_c liegen, ohne dass u im Y-Raum an P liegt, nämlich wenn u in den Y-Räumen zweier anderer Punkte mit Summe P liegt. Genau das ist der Auslöser von Astras Abstieg.
- **Was man daraus lernt:** Man braucht die trivialen Schnitte. Der Bericht gewinnt sie aus dem Einsetzen (Lemma S) statt aus einer abstrakten Induktion.

## 4. E₁₁ auf den straffen Fall zurückführen

- **Idee (hergeleitet):** Astras abstrakter Satz verlangt nur einen Raum der Kodimension k ≥ m + 1 mit k unabhängigen Klassen und Farbspannsumme ≤ 2m − 1. In den Fehlbeträgen der Zählidentität heißt das σ₁ + σ₂ ≤ δ mit δ = |Ω| − m − 1. Man nimmt V₀ als diesen Raum.
- **Woran es scheiterte (hergeleitet aus übernommenen Eingängen):** Bei E₁₁ enthält V₀ ⊗ F den generischen Zeilenraum der Dimension 21. Gleichheit hieße, dass alle Fehler verschwinden, und dann wäre K₁(H) = 0, also k_H = 12 > 11. Fehler sind also erzwungen, dim V₀ ≥ 22 und codim V₀ ≤ 11 < m + 1. Zwei Varianten scheitern ebenso: der reine Teil von V (nicht alle Ω-Endpunkte liegen darin) und das Einsetzen über F₂(z) (dort fehlt die Rangvoraussetzung für ⟨3,2,10⟩).
- **Was man daraus lernt:** E₁₁ ist nicht straff und wird es auch nach einer Projektion nicht. Die Relationenzählung des Berichts greift dort nicht, weil b ≥ 2 aus der Straffheit kommt.

## 5. Kurzes Argument für alle n = 4-Profile

- **Idee (hergeleitet):** Bei d = 0 gibt k_H = 3n und L = 6n ≤ 2m − 1 − g einen einzigen Zählschluss für alle Profile mit n ≥ 4 bis m = 12. Für d = 1 bildet Ŷ die rechten Werte nach F³ ⊗ H* ab; bei k_H = m ist das Verfahren eines für vier Kopien von ⟨3,2,3⟩ mit symmetrischen Stellen.
- **Woran es scheiterte (hergeleitet):** Für d = 1 ist H nicht über F₂ definiert, die Symmetrie gilt nur am generischen Parameter, und die Zählung über die Kopien (jede braucht 15 aktive Stellen) gibt nur r ≥ 20. Einen Widerspruch habe ich daraus nicht gewonnen.
- **Was man daraus lernt:** Als Modell für E₁₁ und C₁₂ ist die Beobachtung brauchbar, als Beweis nicht. Der einzige Teilgewinn ist der Frobenius-Dreh (Lemma D im Bericht).

- **Runde und Datum:** fable-beweisarchitektur, 20.12.2026.
