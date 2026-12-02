Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesen: K45 und die Fälle 3 und 4 für m = 10, r = 49

Nachrechnung durch den Begleitchat am 02.12.2026 zu `chatgpt-6-m10.md`. Kein Lean-Lauf.

## K45 (d = 0 ⇒ b_e ≤ 2g − p, q_Y ≤ 2g − p, bei 2 ≠ 0)

Schritt für Schritt nachgerechnet, kein Fehler gefunden:

- L₀ = {u ∈ K′ : b₀u ∈ K″} (Übergabe §1.2). Aus der Faseridentität K^Ω ⊆ K″ folgt b₀U ⊆ K^Ω ⊆ K″, also U ⊆ L₀. Mit dim(S ∩ L₀) ≤ d (L1) folgt bei d = 0: S ∩ U = 0. Achtung: In `gemini-9-pruefung-m9.md`, Schritt 3, ist L₀ mit K′ statt K″ definiert; dort ist die Aussage S ∩ L₀ = 0 schwächer, aber für den dortigen Schluss ausreichend.
- D₁ = pr₁(D): Der Kern von pr₁ auf D ist {(0, w) : w ∈ K′, w|_Y = 0} = 0 × U, also dim D₁ = p − (p − g) = g; U ⊆ D₁ wegen U × U ⊆ D.
- u(J³₀) und E_λ = u_λ(H_λ) liegen in S (L2, bewegter Rahmen) und in D₁ (Fehlerpaare in D), also in S ∩ D₁ mit dim(S ∩ D₁) ≤ g − (p − g) = 2g − p. Die Einschränkung auf Y ist auf S ∩ D₁ injektiv (Kern in S ∩ U = 0), also q_Y ≤ 2g − p.
- Für h ∈ ker u_λ liegt (0, w_λ(h)) in D, also w_λ(h) ∈ U; nach L4 (2 ≠ 0) auch in E_λ; also w_λ(h) = 0 und rk F_λ = rk u_λ auf H. Mit L5 (b_e + r_e ≤ rk F_λ|_H) folgt b_e ≤ 2g − p.

Nicht nachgeprüft: L1, L2, L4, L5 selbst (frühere Prosa, teils in Lean-Paketen 1–3).

Folge: Bei g = 1, p = 2 ist b_e = 0; der letzte Fall für m = 9 fiele damit auch ohne K43 (24 ≤ 16).

## Fall 3 (3,1,0,0,1,4,1) und Fall 4 (3,2,0,0,0,5,2)

- Fall 3: H = h₀P₁ ⊕ Kh′, also HP₂ = h₀P₃ + h′P₂ und dim HP₂ ≤ 16. Faseridentität p ∈ {1, 2}; K45 und Q18 (E_e = 0): p = 1 gibt 18 ≤ 17, p = 2 gibt 24 ≤ 16. Nachgerechnet, ausgeschlossen.
- Fall 4: Wachstumslemma gibt H = V₀P₁ = h₀P₁ + h₁P₁ mit eindimensionalem Schnitt h₀f = h₁g. Dann h₀fP₂ ⊆ h₀P₃ ∩ h₁P₃ mit Dimension 6 (K35 mit D = 3), also dim HP₂ ≤ 14. p ∈ {2, 3, 4}; K45 und Q18 geben 18 ≤ 16, 24 ≤ 15, 30 ≤ 14. Nachgerechnet, ausgeschlossen.
- Fälle 1, 2, 5: nicht gegengelesen; nach ChatGPT offen.

## Nebenbefund aus der Aufzählung (PR 397, eigene Nachrechnung)

Mit DIM1, DIM3, Kernungleichung, Satz über invariante Räume, K39, K42 (bei 2 ≤ n < 6) und E2 bei g = d = 0 bleibt für m = 10 bis 20 erst ab folgendem r ein Tupel:

| m | Yang | 606/125 | erstes r mit Tupel | Hopcroft–Kerr |
|---|---|---|---|---|
| 14 | 68 | 68 | 69 | 70 |
| 20 | 97 | 97 | 98 | 100 |

Für m = 14, r = 68 gibt es nur drei Tupel; zwei fallen durch den Satz über invariante Räume, eins durch K39. Für m = 20, r = 97 gibt es ein Tupel; es fällt durch den Satz über invariante Räume. Das wären bei 2 ≠ 0 die Schranken R(⟨3,2,14⟩) ≥ 69 und R(⟨3,2,20⟩) ≥ 98, je eins über Yang und über 606/125. Ungeprüft; hängt an denselben Bausteinen wie die Fallliste für m = 9.
