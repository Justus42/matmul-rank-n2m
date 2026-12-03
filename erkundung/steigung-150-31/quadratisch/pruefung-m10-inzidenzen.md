Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-17 (m = 10, Fall 1: Richtungsabschluss und Inzidenzen)

Gegenstand: `chatgpt-17-m10-inzidenzen-richtungsabschluss.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: die Daten aus chatgpt-6 §3 und chatgpt-16, K35a, die Brent-Gruppen und T7.

**Ergebnis der Lesung:** Kein Fehler gefunden in §1 ((16.5) neu hergeleitet), §2 (H_{K′} = J) und §3.1 (Drei-Punkte-Folgerung über die Konikenbedingung). Damit entfällt der t = 8-Haushalt mit dim H_{K′} = 11. Drei Haushalte bleiben offen.

## Nachgerechnet

- **§1.**
  - Für T: aus a_iκ(x) − c_ix ∈ K′ und κ(a_jh) = −(b_j + b₀a_j)h auf Ω folgt (a_ib_j + b₀a_ia_j + c_ia_j)h = (2b₀a_ia_j + a_ic_j + c_ia_j)h.
  - Für S₀: b_iπ(a_jh) ∈ K′ mit Y-Wert A_i(b₀π(a_jh))_Y, weil b_i = a_ib₀ auf Y.
  - Deutung: Mit der Euler-Gleichung ist Σ b_i∂_if(a) = 2b₀f(a) + D_cf(a). Die drei Graphzeilen sind also die drei Koeffizienten von f(a + Xb).
- **§2.1 (Fall 1a).**
  - X₀ ∈ Λ, und die generische Richtung ℓ liegt nicht in Λ, sonst wäre Λ = P₁.
  - Für x = G + bj* folgt b = 0, weil J ⊆ HP₂ und ℓj* ∉ HP₂.
  - Modulo X₀ würde q ≠ 0 eine nichtnullige binäre Form über F durch X₁ + TX₂ teilbar machen; das ist unmöglich, weil T transzendent ist. Also X₀ | G und x ∈ H.
- **§2.2 (Fall 1b).**
  - J ∩ HP₂ = HP₁.
  - Bei b ≠ 0 gibt Einsetzen (−T, 1) die Identität X₂F̄₁ = X₁F̄₂, also F̄_i = X_iḠ₀.
  - Der Vektor x₀ = j* − G₀(a) liegt in J, und (a_i − α_i)x₀ ∈ HP₁ ⊆ J. Damit x₀ ∈ H, aber x₀ ∉ HP₁. Widerspruch.
- **§2.3.** Die Ränge 3m − n = 27 = 3k − dim K″ (57 − 30) stimmen. Die Koszul-Kette D_ℓ(J) = H ⇒ D_ℓ(K′) = J ⇒ H_{K′} = J braucht nur die generische Richtung.
- **§3.1.** Wegen der Blockdiagonalität von T und S₀ verschwinden die drei Graphzeilen an ω, sobald f auf den aktiven Punkten mit h_p ≠ 0 verschwindet. Dann verschwinden alle drei Koeffizienten von f(a + Xb), also enthält f die Gerade L_ω. Bei höchstens zwei aktiven Punkten auf L_ω gibt es eine Konik durch diese Punkte, die L_ω nicht enthält. Das ist das Gegenstück zu gemini-15 Schritt 4A, gilt bei 2 ≠ 0 und braucht T_p ≠ 0 nicht.

## Hinweise

- **Nicht nachgerechnet:**
  - §3.2: Spektralbedingung bei genau drei Punkten.
  - §3.3: Faserdimensionen, Injektivität von Γ|W_p, Filter |I_*|.
  - §4: Rohkonstanz, (17.5), Gruppenrang (17.6), Koeffizientenrang und Teilergrad von κ₀ (17.7).
  - §5: konstante Hyperebene C_J, (17.8) bis (17.11).
  - §7 (m = 11).
- **Weiteres Vorgehen.** Die offenen Teile sind lang und bauen aufeinander auf. Sie sind ein Kandidat für das gemeinsame Gegenlesen durch Astra zusammen mit gemini-16. Die Konikenbedingung (17.3) in Charakteristik ≠ 2 und Geminis Drei-Punkte-Schluss (D) in Charakteristik 2 sind zwei Fassungen derselben Aussage.
