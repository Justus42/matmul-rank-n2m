Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesen: K52, m = 14 und m = 20

Nachrechnung durch den Begleitchat am 02.12.2026 zu `chatgpt-7-k52.md`. Kein Lean-Lauf.

## K52 (d = 0 ⇒ u(J³₀) = 0, b_e = q_Y = 0, E_e = 0, 6n ≤ k − g; bei 2 ≠ 0)

Schritt für Schritt nachgerechnet, kein Fehler gefunden:

- Für u ∈ D₁ = pr₁(D) gibt es w ∈ K′ mit (b₀u − w)|_Y = 0, also b₀u − w ∈ K^Ω ⊆ K″ (Faserinklusion bei d = 0 und FE) und b₀u ∈ K″. Damit D₁ ⊆ L₀ = {u ∈ K′ : b₀u ∈ K″}. Die Gleichheit D₁ = L₀ wird nicht gebraucht.
- u(J³₀) ⊆ S (T-14, bewegter Rahmen) und ⊆ D₁ (T-08), also ⊆ S ∩ L₀, und dim(S ∩ L₀) = d = 0 (T-05).
- T-17 (2 ≠ 0): Q(ker u) ⊆ im u ∩ U = 0, also Q(J³₀) = 0. Mit T-09 verschwinden die gerichteten Fehlerpaare auf H, mit D2* (T-10) dann ψ auf H.
- T-42 mit q_Y = 0 und E_e = 0 gibt K₂(H) = 0; da HP₂ ⊆ JP₁ = S, folgt 6n ≤ dim S = k − g.
- Folge s = 0 bei d = 0: Für 0 ≠ h ∈ V₀ ist (a₁h, −h, 0, 0, 0, 0) ein Element von K₂(H) ungleich 0.
- K54: Mit DIM3 folgt 9m + 35g + 30e ≤ 19x, also r ≥ (93/19)m im Stratum d = 0. Nachgerechnet.

Benutzt: Faserinklusion (FE, T8, K1), T-05, T-08, T-09, T-10, T-14, T-17, T-42. K52 ist stärker als K45 und ersetzt für m = 9 den Weg über Faseridentität, E2 und K43.

Gegenprobe an Daten: In den 40 Rahmen mit d = 0 aus `erkundung/defektprofile/messwerte.txt` gilt überall s = 0 und 6n ≤ k − g. Schwacher Test (n ≤ 1).

## m = 14, r = 68 und m = 20, r = 97

B1 (3m − 8x ≤ 2g + 9d − 15e − 4h*) ist DIM2 zusammen mit der Kernungleichung; nachgerechnet. Die Restlisten stimmen mit der eigenen Aufzählung überein. Alle vier Tupel haben s > 0 und v ≤ 1, fallen also schon durch K39a (s > 0 ⇒ v ≥ 2). Benötigt werden damit nur: Kernungleichung (Pakete 1–3 plus Zusammensetzung), K35a (h ∈ J, h ≠ 0 ⇒ dim hP₁ = 3) und das Wachstumslemma I.

## Nicht gegengelesen

Das Gegenbeispiel zur Ω-Lokalisierung von K35 (Hopcroft–Kerr, m = 5) und die Lean-Abhängigkeitsliste im Einzelnen.
