Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-19 (m = 10, Fall 2: Ξ-Kopplung und Ausnahmeblock)

Gegenstand: `chatgpt-19-m10-ausnahmeblock-kopplung.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: T7, T17, K1, D2* und die Brent-Gruppen aus der Übergabe, Astra (2)–(4c), FP3–FP5, die Faktorisierung (18.1) und den korrigierten Richtungsabschluss aus chatgpt-18.

**Ergebnis der Lesung:** Kein Fehler gefunden in (19.1)–(19.7). Damit entfällt der Zweig (ν, ω) = (0, 2) bei m = 10, Fall 2. Vier Zweige bleiben offen. Den Ausschluss des bewegten Blocks über (19.12) und die Rechnungen in §3 habe ich nicht nachgerechnet.

## Nachgerechnet

- **(19.1).**
  - Für x = Σ a_ij_i ∈ S gilt punktweise b₀x = Θ(j) − Σ c_ij_i, mit Σ c_ij_i ∈ M (T17). Also Ξ(b₀x) = x − δ(Σ c_ij_i)v₀; dabei ist Ξ(M) = L₀ und ker(Ξ|M) = N, weil d_Ω = dim L₀ = 1.
  - Mit T17 folgt P(c_λa_ij_i) = P(ℓc_ij_i) = δ(c_ij_i)·ζ, wobei ℓN ⊆ K″ (K1) und M/N eindimensional ist.
  - ζ = T_λ[η] ≠ 0, weil R = 1 und T_μ = 0.
- **(19.2).** Fallunterscheidung γ = 1 bzw. γ = 0 bei x = v₀.
- **(19.3).**
  - Läge v₀ ∈ U ⊆ N auf B* nur in einer Faser oder gar nicht, so wären b₀ und c_λ dort skalar (FE), und die übrigen Blöcke sind invariant. Dann b₀v₀ ∈ N und c_λv₀ ∈ M, also Ξ(b₀v₀) = 0 und P(c_λv₀) = 0. Das widerspricht (19.2).
  - Eine Annullatorrichtung γ ∦ μ trennt die Fasern auf der Geraden a_μ = t* des Blocks.
- **(19.4).**
  - Aus ν = 0 folgt E ⊆ U. Bei A = 0 gilt m₀E ⊆ E mit zwei verschiedenen Eigenwerten, weil Eigenräume in K′ höchstens eindimensional sind.
  - Die Eigenlinie mit Eigenwert ≠ t* verschwindet auf B*, hat also B-Bild null und ist L₀. Das widerspricht (19.3).
  - **Ausschluss (0, 2).** Bei A ≠ 0 ist die Eigenlinie mit f_j ≠ 0 gleich L₀; ihr Annullator hat Richtung μ − f_jλ ∦ μ. Das widerspricht (19.3).
- **(19.5).**
  - Q₃(h) = b_μπ(ℓh) − b_λπ(m₀h) liegt in K′ (vierte Brent-Gruppe). Mit π(a_ih) = a_iπ(h) − c_ih + u_i(h) und b_i = a_ib₀ + c_i folgt Q₃ = (ℓc_μ − m₀c_λ)(π(h) + b₀h) + b_μe − b_λAe.
  - D2* gibt m₀w_λ − ℓw_μ = (ℓc_μ − m₀c_λ)(π(h) + b₀h) + b₀(m₀e − ℓAe).
  - Die Differenz ist c_μe − c_λAe und liegt in K″.
- **(19.6), (19.7).**
  - P(c_μS) = 0 gibt P(c_λAE) = 0; bei A ≠ 0 folgt P(c_λv₀) = 0 und damit Ξ(b₀v₀) = v₀.
  - Bei r_e = 1 gibt es h ∈ H_e mit u_λ(h) = v₀. D2* gibt w_λ(h) = b₀v₀ ∈ K′, weil c_λ = 0 auf Y und ψ(h) = 0. Also Ξ(b₀v₀) = 0 und A = 0.

## Hinweise

- **Nicht nachgerechnet:**
  - §1.2: Kriterium für den festen Block im Einzelnen.
  - §3: (19.8)–(19.11), insbesondere die konstante Eingabebasis von C und die Relationsprojektion.
  - §4.1: die Ableitung (19.12) und damit der Ausschluss des bewegten Blocks bei (0, 1).
  - §4.2: (1, 1).
  - §6: m = 11.
- **Verbleibende Ziele.**
  - Bei ω = 1 genügt ein Verbot des festen FP5-Blocks (Grad 0) unter den genannten Bedingungen.
  - Bei ω = 0 genügt der Transfer der einzigen quadratischen Relation von C auf die π-Bilder auf Y, gleichbedeutend mit ihrer Konstanz in der konstanten Eingabebasis.
  - Der zweite Punkt ähnelt dem Transfer (16.4) bei d = 0, der dort aus F^Y = W ⊕ βW folgt. Bei d = 1 fehlt diese Zerlegung bisher.
