Außerhalb der Stufen, ungeprüft, kein Status.

# V-M13: Wege zu einem einheitlichen Ausschluss von 13.3 über F₂

- **Ziel (übernommen aus dem Auftrag `erkundung/moonshots/3213-fanokern/auftrag-fable-beweisarchitektur-m13.md`):** ein Plan, der R_F₂(⟨3,2,13⟩) = 65 entscheidbar macht, mit einheitlichen Argumenten statt Fallarbeit. Was trägt, steht in `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`. Hier stehen die Wege, die nicht tragen.

## 1. 13.3 durch einen Basiswechsel auf 13.2 zurückführen

- **Idee (hergeleitet):** Das Rahmenprofil hängt von der Wahl der Rang-eins-Basis im Produktspann R ab. Nur v, g, h*, n, s und d + e sind fest. 13.2 und 13.3 unterscheiden sich allein in (d, e). Fände man in jedem Spann des Typs 13.3 eine Basis mit d = 0, so hätte sie das Profil 13.2, und die straffe Kette schlösse den Spann aus.
- **Woran es scheiterte (hergeleitet):** Für g = 0 gibt es genau dann eine Basis mit d = 0, wenn θ = Σ dim D_c − dim V null ist. θ hängt nur von R ab. Ein Spann mit θ ≥ 1 hat in jeder Basis d = 1.
- **Was man daraus lernt:** Die Trennung 13.2 gegen 13.3 ist die Trennung θ = 0 gegen θ ≥ 1. Der Basiswechsel ordnet die Fälle, er schließt keinen.

## 2. Flip-Wanderungen als Quelle für Spanne mit Defekt

- **Idee:** Von bekannten binären Verfahren aus mit Flips zu Verfahren gleicher Länge mit θ > 0 oder g > 0 gelangen, um die Sätze an echten Daten zu prüfen.
- **Woran es scheiterte (nachgerechnet, `fable-beweisarchitektur-m13/lauf2.py`):** Flips an gleichen linken oder gleichen rechten Faktoren lassen R fest. Nur Flips an gleichen Ausgaben ändern R, und in 400 000 Schritten je Start (m = 5, 6, 7, 13, 16) kam kein einziger vor.
- **Was man daraus lernt:** Die bekannten binären Verfahren liefern auf diesem Weg keine Vergleichsdaten für θ ≥ 1. Ich habe stattdessen Spanne der Länge 5m + 1 und 5m + 2 benutzt. Für minimale Länge fehlt weiter jedes Beispiel.

## 3. Das Büschel zweiter Ordnung

- **Idee (hergeleitet):** dim C ist der generische Rang des Büschels u₀τ₁ + u₁τ₂ mit τ_c: e_t ↦ ℓ_c(t) ⊗ z(t). Die Kronecker-Form sollte über die Rangabfälle an den drei binären Punkten eine Ungleichung für g + d liefern.
- **Woran es scheiterte (hergeleitet):** Die einzige allgemeine Schranke für den Rang an der Farbe c ist r − |Y_c|. Damit verlangt die Bilanz des regulären Teils nur 3(g + d) − 25 − 2u − ℓ₀ ≤ ρ_reg, und die linke Seite ist negativ.
- **Was man daraus lernt:** An den binären Punkten ist der Rang viel kleiner als r − |Y_c|. Ohne eine genaue Formel dafür sagt das Büschel nichts. Die erste Ordnung (Auswertung von V) gibt dagegen eine saubere Gradidentität (Bericht §4).

## 4. Zählung über die Quotienten nach Paarvektoren

- **Idee (hergeleitet):** Der Quotient nach einem Paarvektor y ist ein optimales 60er-Verfahren mit θ̄ = θ + 1 − F(y). Aus Σ_i (F(y_i) − 1) ≤ dim V̂ − β sollte folgen, dass fast alle Quotienten θ̄ = θ haben, und mit „optimale Verfahren sind rein“ ein Widerspruch.
- **Woran es scheiterte (hergeleitet):** Die Ungleichung gilt nicht. Die Räume F₂⁹ ⊗ y_i sind nur für linear unabhängige y_i unabhängig, und es gibt mindestens 22 Paarvektoren in 13 Dimensionen. Außerdem ist „optimale Verfahren sind rein“ (Q(m) im Bericht) unbelegt.
- **Was man daraus lernt:** Der Schluss ist nur als Skizze unter Q(12) und für θ = 1 haltbar, mit offenen Sonderlagen (Bericht §6.3).

## 5. Astras Datensatz in der Farbhülle

- **Idee (hergeleitet):** Die Hülle R̂ ist rein und hat die Länge 64 + θ. Auf sie die straffe Kette anwenden.
- **Woran es scheiterte (hergeleitet):** In der Hülle ist die Farbspannsumme 25 + θ. Astras Daten verlangen höchstens 25. Bei θ = 1 ist die Hülle vom Typ der bekannten 65er, die es gibt.
- **Was man daraus lernt:** Die Hülle allein ist nie widersprüchlich. Der Widerspruch muss aus dem Schnitt kommen, also aus den aktiven Termen.

## 6. Zweite Pfadidentität über die Fahnen der Fano-Ebene

- **Idee (hergeleitet):** Dasselbe Verfahren ist eines für ⟨2,3,m⟩, wenn man die Rollen von B und C tauscht. Die Brent-Gleichungen lauten dann Σ_t (xᵀA_t) ⊗ (x′ᵀC_t) ⊗ B_t = x′(x) · Id, und an den 21 Fahnen (x, x′) mit x′(x) = 0 entstehen Kernvektoren, die die Ränge der Ausgaben C_t sehen.
- **Woran es scheiterte (hergeleitet):** Für Y-Stellen am Punkt P verschwindet der linke Wert an den drei Punkten x der Geraden P^⊥, aber die Kontraktion mit spurlosen Abbildungen erreicht dort jede Richtung der Ausgabe. Eine Zählidentität wie bei drei Farben habe ich nicht gefunden. Nicht weiterverfolgt.
- **Was man daraus lernt:** Die drei Farben hängen an der Kontraktion über F₂². Bei den anderen beiden Kontraktionen fehlt ein Gegenstück zu „jede Y-Stelle verschwindet in genau einer Farbe“.

## 7. Nachbarspanne optimaler Verfahren

- **Idee:** Von den Hopcroft–Kerr-Spannen für m = 3, 4, 5 aus einen Rang-eins-Tensor hinzufügen und zu einer anderen Hyperebene übergehen, die wieder ein Produktspann ist. So sollten optimale Verfahren mit θ > 0 entstehen oder ihre Seltenheit sichtbar werden.
- **Woran es scheiterte (nachgerechnet, `fable-beweisarchitektur-m13/lauf7.py`):** In je 150 Sekunden gab es keinen einzigen Übergang. Für m = 3 wurden je Schritt alle 127 Hyperebenen geprüft, für m = 4, 5 bis zu 400 zufällige.
- **Was man daraus lernt:** Unter diesem Schritt sind die Hopcroft–Kerr-Spanne isoliert, soweit die Stichprobe reicht. Ob es optimale Verfahren mit θ > 0 gibt, bleibt offen; dafür braucht es eine vollständige Liste, etwa der binären 15er für ⟨3,2,3⟩.

- **Runde und Datum:** fable-beweisarchitektur-m13, 21.12.2026.
