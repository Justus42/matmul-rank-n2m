Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-16 (m = 10, Fall 1: B3 und Transfer über Y)

Gegenstand: `chatgpt-16-m10-kubische-relation-y-transfer.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: die Daten von Fall 1 aus chatgpt-6 §3 (D = 0, alle Brent-Fehler null, N3), die Brent-Gruppen und T7 aus der Übergabe, K35a.

**Ergebnis der Lesung:** Kein Fehler gefunden in §1 (B3), §2 (Transfer), §3 mit 3.1 und 3.2 (ρ, 8 ≤ t ≤ 9, Kern von L) und dem Schluss auf p = 0 in §6. Fall 1 bei m = 10 bleibt offen, jetzt mit t = dim(J|_Ω + π(J)|_Ω) ∈ {8, 9}.

## Nachgerechnet

- **§1 (B3).**
  - σ(j) = ℓ(a)j* − F₂(a) = 0, also j ∈ J³₀.
  - Aus u(j) = 0 und Q(j) = 0 mit π(a_jh) = −b_jh auf Ω folgen die beiden Identitäten; die Symmetrie h_ij = h_ji gibt den Faktor 2.
  - Die drei X-Koeffizienten von (16.1) stimmen.
  - Elimination gibt κ₀(a + Xb) = 0. Das verschwindet auch für den X³-Koeffizienten, also auf der ganzen Ebene ⟨a, b⟩; damit ist es durch deren Linearform teilbar.
- **§2.**
  - D = 0 und |Y| = 38 = 2·19 geben F^Y = W ⊕ βW.
  - W ist A-invariant, weil a_iK″ ⊆ K″ (K1 bei d = 0).
  - x = Σ f_l(A)κ(j_l)_Y ∈ W gleicht Σ f_l(A)π(j_l)_Y, und βx ∈ W wegen b₀π(J) ⊆ K′; also x = 0. Das gilt charakteristikfrei und für jeden Grad.
- **§2.1.**
  - S₀(j_Y) = (b₀π(j))_Y und T(j_Y) = −κ(j)_Y, aus b₀π(j) = b₀κ(j) + b₀²j.
  - Das lokale Gegenbeispiel zu T_p ≠ 0 bei 2 ≠ 0 stimmt: β = (t, −t), W_p = F(1, 1), dann β²W_p ⊆ W_p.
- **§3.**
  - Aus a_iκ(j) = (a_iπ(j) − b_ij) + c_ij folgt ρ(κ(j)) = −j|_Ω.
  - Aus a_ib₀π(j) = b_iπ(j) − c_iπ(j) folgt ρ(b₀π(j)) = π(j)|_Ω.
  - Damit 10 + t ≤ 19, das ist K47.
- **§3.1.**
  - L(j|_Ω) = (σ(j), Θ(j))|_Ω = (0, z₀) und L(π(j)|_Ω) = (u(j) + Θ(j), Q(j))|_Ω = (z₀, 0), mit Z = F^Ω. Also ist L surjektiv auf einen Raum der Dimension 22, und 3t ≥ 22 ergibt t ≥ 8.
  - Die Tabelle der Haushalte folgt aus 10 ≤ dim H_{K′} und dim H_{K′} + rk ρ ≤ 19 mit rk ρ ≥ t.
- **§3.2.** a × b = (a₁b₂ − a₂b₁, a₂b₀ − b₂, b₁ − a₁b₀) = (Δ, −c₂, c₁) mit b_i = a_ib₀ + c_i. Daraus folgt (16.8).
- **§6 (p = 0 bei m = 11, d = 0).**
  - Aus (u, w) ∈ D folgt b₀u − w ∈ F^Ω ⊆ K″, also u ∈ ker B = L₀ = 0.
  - Danach liegt w in U, und U ⊆ L₀ = 0.
  - Also |Y| = 2k = 42, |Ω| = 12, und es gilt 8 ≤ t ≤ 10.

## Hinweise

- **Nicht nachgerechnet:** die Graphformeln (16.5) im Einzelnen, §4 (die Bedingungen in den Fällen 1a und 1b, v* ≠ 0, Nichtteilbarkeit von κ₀ durch L ∈ Λ) und §4.1.
- **Folgen von t ≤ 9 für den Ausschluss.** Wegen t ≤ 9 kann ein Ausschluss nicht über eine einzige Schranke t ≥ 10 laufen, wenn diese aus K47 kommt. Gebraucht wird ein Widerspruch sowohl für t = 8 als auch für t = 9. Bei t = 9 gilt (V1) samt H_{K′} = J; damit ist dieselbe Inzidenzfrage wie in Charakteristik 2 bei m = 9 auch hier verfügbar, jetzt mit 11 Ω-Stellen.
- **Verbindung zu gemini-15.** Der Transfer (16.4) und die Operatoren S₀, T sind dieselben Werkzeuge wie in Charakteristik 2. Die Arbeit an m = 9 in Charakteristik 2 und an m = 10, 11 in Charakteristik ≠ 2 läuft damit auf dasselbe Gerüst hinaus.
