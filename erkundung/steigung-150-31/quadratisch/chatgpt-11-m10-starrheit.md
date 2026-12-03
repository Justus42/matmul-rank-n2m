Außerhalb der Stufen, ungeprüft, kein Status. ChatGPT-Chat, Folgerunde zu `chatgpt-10-m10-fall2-kopplung.md` §5 (m = 10, Fall 2, t_λ = 0); Text von Justus übermittelt, unverändert.

Der verbleibende Haushalt aus §5 lässt sich ausschließen. Eine obere Schranke für τ ist dafür nicht nötig. Entscheidend ist die Kommutativität der beiden Multiplikationen zusammen mit der Unabhängigkeit von T₁ und T₂.

1. Bewiesen: Starrheitslemma bei d_Ω = 1. Setze N = U ⊕ Z, M = K″ ∩ F^Ω, dim(M/N) = 1. Nach K1 gilt a₁N ⊆ M, a₂N ⊆ M. Definiere Tᵢ : M/N → F^Ω/M, Tᵢ([x]) = [aᵢx]. Sei η eine Basis von M/N. Für jedes x ∈ N existieren Skalare βᵢ(x) mit [aᵢx] = βᵢ(x)η modulo N. Aus a₁a₂x = a₂a₁x folgt modulo M: β₂(x)T₁(η) = β₁(x)T₂(η). Sind T₁(η), T₂(η) linear unabhängig, verschwinden beide Koeffizienten. Also: d_Ω = 1 und T₁, T₂ unabhängig ⇒ a₁N ⊆ N und a₂N ⊆ N. Nach FE ist b₀ auf Ω eine Funktion der a-Fasern; Polynominterpolation gibt b₀N ⊆ N.

2. Bewiesen: Anwendung auf §5. Im verbliebenen Haushalt gilt L₀ = Fv₀, v₀ ∈ J, E = v₀P₁ ⊆ U. Nach K35a sind v₀, a₁v₀, a₂v₀ unabhängig. Da B auf K′ genau den Kern L₀ hat, sind B(a₁v₀), B(a₂v₀) unabhängig. Wegen b₀v₀ ∈ M gilt Tᵢ([b₀v₀]) = B(aᵢv₀). Damit ist die Voraussetzung des Starrheitslemmas erfüllt, und es folgt b₀U ⊆ b₀N ⊆ N ⊆ K″, also U ⊆ L₀ und dim U ≤ dim L₀ = 1. Nach §5 aber 3 = dim(v₀P₁) ≤ dim U. Widerspruch. Alternativ: b₀Z ⊆ N gibt über Astras (4a) t_all = dim P(b₀Z) = 0, im Widerspruch zu t_all = 2.

3. Ergebnis: Der gesamte Unterfall t_λ = 0 ist unter den bisherigen Herleitungen ausgeschlossen. Benutzt werden K1, FE, K35a, L1 und die Kommutativität. Offen: unabhängiges Gegenlesen sowie der Unterfall t_λ = 1.
