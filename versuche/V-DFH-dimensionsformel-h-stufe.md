# V-DFH – Eine Brent-Identität der H-Stufe mit beschränkten Defekten

Außerhalb der Stufen, ungeprüft, kein Status.

- **Ziel (offen):** eine untere Schranke für dim HP₁ in den Profilgrößen, die w ≥ s − λv mit λ ≤ 1 gibt, im Idealfall eine Identität wie dim S = r − 3m − g. Bericht: [`erkundung/char2-allgemein/fable-dimensionsformel-h.md`](../erkundung/char2-allgemein/fable-dimensionsformel-h.md).
- **Idee:** Die Koszul-Folge 0 → I → W³ → H³ → HP₁ → 0 auswerten wie auf der J-Stufe und die neuen Defekte durch g, d, e, h* beschränken.
- **Was trägt (hergeleitet, nachgerechnet):**
  - Die Identität w = s − v + 2(5m − r) + d + e + h* + h₂* − g_H mit g_H = dim J/HP₁ und dem Koszul-Defekt h₂* der H-Stufe.
  - Die Wachstumsschranke s − w ≤ v + ⌊v/3⌋ (λ = 4/3), für jeden Teilraum J über jedem Körper, ohne Brent. Über F₃ gibt sie mit Opus' Moore-Lemma die Steigung 2677/551 statt 3303/680.
  - Die Richtungskette s − w ≤ v + D₃(λ) ≤ v + D₂(λ) ≤ v + D₁(λ) und D₁(λ) = γ_λ − 2(5m − r) − d − e mit γ_λ = dim S/(J + a_λJ).
- **Woran es scheiterte:**
  - Auf der J-Stufe kommt der Term 3m + g = dim V/S aus Brent (S ⊂ K′). Auf der H-Stufe steht dort g_H, und HP₁ ⊂ J folgt schon aus der Definition von H. Brent sagt über die Lage von HP₁ in J zunächst nichts.
  - Ohne Brent ist λ = 4/3 scharf: Für J generisch von Kodimension c in einem Koordinatenraum F^T ist v = 3c und s − w = 4c (`fable-dimensionsformel-h/synthetisch-ausgabe.jsonl`). Dieses Modell verletzt Θ(J³) ∩ K′ = 0, aber ich habe daraus keine Ungleichung für g_H − h₂*, D₃(λ) oder γ_λ gewonnen.
  - Die Gegenprobe an 16 Verfahren des Repos ist für die Schranke leer (s = w = 0). Dort ist h₂* = 0 und HP₁ = H ⊕ a₁H ⊕ a₂H, also g_H = v₀ − 2v, zum Beispiel g_H = 7 bei n = 6 im Verfahren `3x2x25-r123-gf3-gf3_25`.
- **Was man daraus lernt:**
  - λ = 2 (Kernzählung) ist für v > 0 nie scharf; Gleichheit hieße HP₁ = H.
  - Wer λ ≤ 1 will, braucht ein Brent-Lemma der Form „D₃(λ) ≤ Budget in g, d" für eine generische Richtung, oder gleichwertig eine obere Schranke für g_H − h₂*. Reine Kettenargumente reichen nicht.
  - Für F₂ und für die Steigung über jedem Körper hilft eine obere Schranke für s − w nicht. Über F₂ bräuchte man eine untere.
- **Nachtrag (hergeleitet, Mechanik nachgerechnet):** Über F₂ und F₃ geht es auf einem anderen Weg. Paare (h, h′) ∈ W² mit ℓ′h = ℓh′ in der Richtung eines rationalen Punktes e geben mit dem Produkt der rationalen Geraden durch e Elemente von S ∩ F^Ω, und für zwei Punkte ist das injektiv. Daraus 2(2s − n) + q_Y ≤ g + 2d über F₃, die Steigung 345/71 und g_H − h₂* ≤ 2(5m − r) + d + e + h* − w + (g + 2d − q_Y)/2 (Bericht §8). **Offen bleibt** dieselbe Schranke ohne Annahme an den Körper: Über einem unendlichen Körper gibt es keine Form beschränkten Grades, die auf allen rationalen Punkten verschwindet. Offen ist auch, ob mehr als zwei Punkte mehr geben.
- **Runde und Datum:** Auftrag `erkundung/char2-allgemein/auftrag-fable-dimensionsformel-h.md`, 21.12.2026.
