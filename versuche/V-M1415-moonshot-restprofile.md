Außerhalb der Stufen, ungeprüft, kein Status.

# V-M1415: Restprofile bei ⟨3,2,14⟩ und ⟨3,2,15⟩ über F₂ mit einem gemeinsamen Hebel

- **Ziel (übernommen aus dem Auftrag `erkundung/char2-allgemein/auftrag-opus56-moonshot-m14-m15.md`):** möglichst viele der Restprofile 14.3, 14.7, 14.8, Einrelationenrest von 15.1, 15.3, 15.9, 15.10 über F₂ ausschließen. Was trägt, steht in `erkundung/char2-allgemein/opus56-moonshot-m14-m15.md`. Hier stehen die Wege, die nicht trugen.

## 1. Q0 auf Spann-Ebene für die Klassen mit n = 5

- **Idee (hergeleitet):** 14.7/14.8 und 15.9/15.10 sind je eine Klasse von Produktspannen (Satz I von Fable). Q0 (6n ≤ dim S bei d = 0) verbietet eine Basis mit d = 0. Vielleicht verbietet eine Spann-Fassung von Q0 die ganze Klasse.
- **Woran es scheiterte (hergeleitet):** Q0 braucht d = 0, also eine straffe Basis. Nach Fables (H5) heißt „keine Basis mit d = 0“ bei g = 0 genau θ ≥ 1. Die Abbildung x ↦ G(x) = (a₁x₁ + a₂x₂, x₁ + a₂x₄, x₂ + a₁x₄) ist auf K₂(H) zwar injektiv (s = 0 und Lemma F), aber ihr Bild liegt bei d ≥ 1 nur im Fehlerraum der Dreieckskopplung. Dessen Dimension ist nicht klein genug: Es braucht dim K₂(H) ≥ 3 bei m = 14 und ≥ 1 bei m = 15, und die Schranke (4) aus `chatgpt-restprofile-9-11.md` lässt das mit B ≥ 1 oder η ≥ 1 zu.
- **Was man daraus lernt:** Q0 ordnet die n = 5-Klassen dem Zweig θ ≥ 1 zu, schließt sie nicht aus.

## 2. Das Quotientenlemma (Q) für Spanne mit θ ≥ 1

- **Idee (hergeleitet):** (Q) schließt im straffen Fall viele markierte Daten. Für θ ≥ 1 dieselbe Projektion modulo U + W_c′ benutzen.
- **Woran es scheiterte (hergeleitet):** Ohne Straffheit ist V₀ nicht die direkte Summe der Ω-Endpunktspanne, und Y-Stellen tragen bei. Die Projektion gibt dann nur 3(m − dim W^alle_c′) ≤ dim D_c + dim D_c″ mit dem rechten Spann W^alle_c′ aller Stellen, und der ist im Allgemeinen ganz X. Das ist leer.
- **Was man daraus lernt:** (Q) ist ein Werkzeug für den straffen Typ. Für die sechs Profile mit θ ≥ 1 bleibt die Architektur von m = 13 (Paarbasis, aktive Kernterme) der Weg.

## 3. Fortsetzung nur im Quotienten W/U

- **Idee (hergeleitet):** Nach dem markierten Test die Fortsetzung allein im Quotienten W/W^T entscheiden: unmarkierte Stellen mit Rahmen und Werten modulo U, Spannbedingung Σ ℓ_t ⊗ R̄_t = A ⊗ W̄, Rangbudgets.
- **Woran es scheiterte (hergeleitet):** Diese Bedingungen sind für die Bauarten α (N = 11, w_T = 12) und β (N = 9, w_T = 9) erfüllbar, soweit ich sie von Hand durchgegangen bin; die Zählung reicht nie. Die Widersprüche im Zwölferfall kommen aus Information oberhalb des Quotienten (gleiche rechte Werte über W, nicht nur modulo U; Punktdirektheit und Sättigung einer Farbe). Ein vollständiger Fortsetzungstest mit dieser Information wäre ein Universalraum über die unmarkierten Stellen mit 42^M Rahmenfolgen; das passte nicht in das Budget.
- **Was man daraus lernt:** Der nächste Schritt für α und β braucht die Sättigungs- und Punktdirektheitsbedingungen in einem Programm, nicht nur Quotientenzählung.

## 4. Fehler im ersten Ebenenlauf (behoben)

- **Was passierte (nachgerechnet):** In der ersten Fassung von `planes15.py` stand in der Gruppenspanne die Farbe als globale Variable, die zufällig die Fallnummer war. Die Konsistenzprobe `planes15_check.py` (Mitgliedschaftsrechnung gegen expliziten Quotienten an zufälligen Ebenen) hat das gezeigt. Nach der Korrektur hat die Probe keine Abweichung; der neue Lauf gibt dasselbe Ergebnis.
- **Was man daraus lernt:** Jede Abkürzung eines teuren Tests braucht eine Gegenprobe gegen die direkte Rechnung.

## 5. Nicht monotoner Geradenfilter (behoben)

- **Was passierte (hergeleitet, nachgerechnet):** Die Ebenensuche nimmt nur Ebenen, deren drei Geraden einen Vorfilter bestehen. Der Vorfilter verlangte zuerst auch Punktdirektheit der Endpunkttensoren. Die ist beim Übergang zu einem kleineren Quotienten nicht erhalten: Eine Relation Σ P_i ⊗ b̄ = 0 im Geradenquotienten verschwindet im Ebenenquotienten. Der Filter hätte also Ebenen verlieren können. Nach dem Herausnehmen bestehen bei den beiden Zwölferrahmen je 24 Geraden mehr; die zusätzlichen Ebenen geben keinen Datensatz, alle übrigen Ausgaben sind gleich.
- **Was man daraus lernt:** In einen Vorfilter für Unterräume gehören nur Bedingungen, deren Monotonie hergeleitet ist.

- **Runde und Datum:** opus56-moonshot-m14-m15, 21.12.2026.
