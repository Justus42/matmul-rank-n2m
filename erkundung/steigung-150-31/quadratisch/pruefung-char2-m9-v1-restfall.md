Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu gemini-16 (Charakteristik 2, m = 9, Fall A: Restfall von (V1))

Gegenstand: `gemini-16-char2-m9-v1-restfall.md` (Gemini-App, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026. Die GF(64)-Läufe sind nicht wiederholt, weil kein Skript vorliegt. Als gegeben genommen: der Rahmen aus gemini-13 und gemini-15, e = 0, Θ injektiv auf J³ (T7).

**Ergebnis der Lesung:** Kein Fehler gefunden in Schritt 1 (H_{K′} = J) und Schritt 3.1 (r₀ ≥ 7). (V1) kann damit nur bei r₀ = 7 scheitern; dann gilt dim J₀ = 2. Fall A bleibt offen.

## Nachgerechnet

- **1.1.**
  - ev₁(κ(j)) = 0.
  - ker κ = {(h, a₁h, a₂h) : h ∈ H}, also hat κ den Rang 27 − 3 = 24 = 3k − dim K″ und ist surjektiv.
  - j_R = (h₀, a₁h₁₁, a₂h₂₂) liegt in J³₀. Läge es im Koszul-Bild von H³, so ergäbe die zweite Komponente eine lineare Relation (q₂, h₁₁, −q₀) ∈ K₁(H) = 0.
- **1.2.**
  - Aus κ(u) = (−a₁x, x, 0) folgt u₁ = a₁u₀ und x = a₂u₀ − u₂; aus κ(w) = (−a₂x, 0, x) folgt w₂ = a₂w₀ und x = w₁ − a₁w₀.
  - Der Vektor j = (−u₂ − w₁, w₀, u₀) liegt in J³₀.
  - Zerlegung mit j_R: Aus u₁ = a₁u₀ ∈ J folgt eine quadratische Relation mit XY-Koeffizient −αh₂₂ und Y²-Koeffizient 0. Da sie ein Vielfaches von R ist, folgt α = β = 0 und q₀ = 0. Also u₀ = q₁ ∈ H und x ∈ J.
  - Das Argument ist charakteristikfrei.
- **3.1.**
  - ev₁ : J₀³ → J₀P₁ ist injektiv, weil Θ(u) = c₁u₁ + c₂u₂ verschwindet (c_i = 0 auf Y, u_i = 0 auf Ω).
  - J₀P₁ ⊆ K′ ∩ K^Y = V_Y.
  - rk L = 9 (Bild von c₁H, c₂H, ΔH; das sind neun der zehn Basisvektoren λ·Sym³) gibt rk M ∈ {9, 10}, also dim V_Y ≤ 8. Damit dim J₀ ≤ 2 und dim J|_Ω ≥ 7.
- **Gegenprobe mit chatgpt-16 §3.1.** Dessen Surjektivitätsschluss (3t ≥ 2|Ω|, bei verschwindenden Fehlern) gäbe hier mit |Ω| = 10 ebenfalls nur t ≥ 7. Beide Wege stimmen überein und bringen nicht mehr.

## Hinweise

- **Schritt 2** (Äquivalenzen für (V1)) ist nur gelesen. Er ist mit gemini-15 §2 und chatgpt-16 §3 verträglich.
- **Nicht nachgerechnet:**
  - 3.2: Injektivität von M|_{W_p}, die Büschelidentität mit N = M∘S₀ und die Faserschranke N₂ ≤ 4 über Bézout.
  - Die Gleichungsliste (R1)–(R9).
  - Die GF(64)-Analyse.
- **Restfall r₀ = 7.** Er ist eng beschrieben, aber nicht ausgeschlossen. Eine Rechnersuche kann ihn nur für feste Körper bestätigen oder finden, nicht allgemein ausschließen.
- **Parallele zu m = 10.** chatgpt-16 hat bei m = 10 dieselbe Struktur in Charakteristik ≠ 2: t ∈ {8, 9}, (V1) bei t = 9. Ein Gegenlesen und Vereinfachen beider Stränge zusammen liegt nahe.
