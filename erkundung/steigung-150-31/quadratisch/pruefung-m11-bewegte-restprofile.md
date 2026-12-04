Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-25 (bewegte Restprofile des Tupels (4,0,1,0,0,4,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-25-m11-bewegte-restprofile.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `27a218956e78e59cdea9680fd50a3b4b4790b4fbf0e63837b2bbd5313fc3e5b1`. Laut Datei gelesen am main-Stand `9a04695`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden. Laut Text entfällt das Profil (1,1,0,1,1). Offen bleiben (1,1,1,1,1), (1,1,1,1,2) und (1,1,0,1,2). Der Ausschluss ist kurz. Eine unabhängige Zweitlesung steht aus.

## Nachgerechnet

- (25.18): Der Normierungsfaktor in der Ableitungsidentität vor (24.5) ist eins. Totale Ableitung von R_i(z) = 0 gibt R_i(z; ξ̇, η̇_i) = D_z u_i(h). Wegen A_i(z) = D_z a_i ist die linke Seite D_z(q_zη̇_i − a_ih^d). Damit ist der offene Punkt aus meiner Lesung zu chatgpt-24 erledigt.
- (25.2): die Produktregel für ∇ bei bewegter Richtung. ∇ ist eine Derivation, ∇(f y) = f∇y + ḟy. Für x ∈ H gilt ∇(a_ix) = a_i∇x + u_i(x) nach (25.18). Linearkombination mit γ_i(z) gibt den Zusatzterm a_{γ′}x. Die Regel braucht a_1x, a_2x ∈ J einzeln, also x ∈ H. In §2.3 ist das erfüllt.
- (25.1): Aus H = C ⊕ Fh und ∇C ⊆ C folgt ∇x = φ(x)h^d + x_H.
- Die Kommutatoridentität für u_δ(m₀k) aus der Definition u_γ(x) = π(a_γx) − a_γπ(x) + c_γx. Damit ist auch (24.7) nachgerechnet, den ich bei chatgpt-24 nur gelesen hatte.
- **Ausschluss (1,1,0,1,1), §2.3:**
  - x = (d_δ − s_δ)k liegt in C, weil φ(x) = 0. x ≠ 0 nach K35a.
  - r₁ in (25.21) wertet zu null aus.
  - Die Rechnung für ∇x mit ∇k = a_k m₀k + y₁ und a_{δ′} = a_d d_δ + b_d m₀ ergibt genau die Nullauswertung von r₂ in (25.22). Alle Einträge von r₂ liegen in H.
  - Der X_μ-Koeffizient von r₁ ist null. Der von r₂ ist a_kx + b_dk, und der ist nicht null: φ ergibt a_k b_d, und aus b_d = 0 folgte x = 0. Also sind r₁ und r₂ unabhängig. Der lineare Relationsraum hat Dimension ρ, weil dim H⊗P₁ = 12 und dim HP₁ = 12 − ρ. Widerspruch zu ρ = 1.
- (25.23)–(25.25): f = φ(r₁) und g = φ(r₂). Der v₀-Koeffizient des Zeugen ist a_k²b_d(d_δ − s_δ). Mit d_δ = t_δ auf dem Y-Träger und t_δ − s_δ = b_d/a_k folgt e_R|_Y = a_k b_d² v₀|_Y. Daraus folgt b_d ≠ 0.
- (25.10): Außerhalb von B_* gilt M_B = F^B. Begründung: c_λJ ⊆ M, c_λ ist auf B invertierbar, und T7 gibt F^r = K′ ⊕ Θ(J³). Deshalb liegt P(F^Ω) im t_*-Eigenraum. Die Invarianz von Θ(J³) unter den Faserfunktionen auf B habe ich nur gelesen.

## Nur gelesen, nicht nachgerechnet

- **Die bezüglich z konstante Eingabebasis von C** (SOL2, „Verbleibende Zweige“). Der Ausschluss braucht sie für ∇x ∈ C. Mein Verständnis der Begründung: Auf C verschwinden u_i und w_i, also R_i, R_i′ und R_i″ bei z. Weil R_i in X quadratisch ist und 2 ≠ 0 gilt, verschwindet R_i dann identisch, und diese Bedingung ist von z unabhängig. Das habe ich nicht gegen L4 nachgeprüft. Es ist der wichtigste Eingang dieses Ausschlusses.
- Die Ableitungsidentität für die bewegte Nullrichtung, 2w_δ(h) + u_{δ′}(h) = −u_δ(h^d), nach C21 (21.6).
- D2*, T7, die Θ-Injektivität und damit w_δ(h) ≠ 0.
- §1: (25.4)–(25.8), (25.11)–(25.17), die Lage von P_c als Y-Faserpunkt im reinen Lift und P_c′ ≠ 0 im echten Rangabfall.
- (25.26) und (25.27).

## Anmerkungen

- Der neue Hebel ist die Ableitung ∇ in Eingabekoordinaten. Mit ihr wird aus einer einzigen gerichteten Relation eine zweite lineare Relation. Ob das auch bei (1,1,1,1,1) eine zweite Relation erzwingt, etwa über (25.7), hat der Text für den echten Rangabfall nur bis P_c′ ≠ 0 verfolgt.
- Zur gleichzeitig laufenden Gegenlesung durch Astra: Laut ihrem Zwischenstand bestätigt sie (24.1)–(24.4) und die Normierung vor (24.5). Bei (24.14) meldet sie eine abweichende Zuordnung der Koszul-Sättigung. Der PR steht noch aus.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
