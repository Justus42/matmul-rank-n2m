Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `claudecode-606-char2.md` (PR #551)

**übernommen (Quelle)** — Claude Code (Opus 5.5, Auftrag `auftrag-claudecode-606-char2.md`) findet in der Kette zu 606/125 genau zwei Stellen, an denen 2 ≠ 0 wirklich gebraucht wird:
- **Q17/Q18:** „Θ(j) = 0“ aus „−2Θ(j) = 0“ und die Diagonale 2h_ii (`paket-3/SlopeQuadratic.lean`).
- **L4 ⇒ Q19:** die Halbierung im zweiten Fehler (`paket-2/SlopeBrentMoving.lean`).

Weiter nach Claude Code:
- **Q19 ist ersetzbar,** und zwar charakteristikfrei über `nu_add_sigma_le` und `pair_rank_bound` aus Paket 14.
- **Q17/Q18 ist nicht ersetzbar.** Es bleibt ein Verlust 2δ_T in Q21 mit der Schranke (D): δ_T ≤ h* + v + B + min(B, t_E).
- **Befund:** Der Restkern des Dreieckszeugen ist nur bei T_E = 0 rein diagonal, so wie es `chatgpt-restprofile-9-11.md` §0 (4) annimmt. Allgemein kommt ein Koszul-Anteil y ∈ T_E dazu.
- **Neues Lemma R43, charakteristikfrei:** s ≤ t + 3κ + 4ν mit κ = dim(ψ(H) + C_T) − 2t. Es enthält §4.3 von Paket 14 als Spezialfall.
- **LP (exakt, mit dualem Zertifikat):**
  - Es reproduziert 606/125 und 150/31.
  - Mit der Verlustschranke (D) allein gibt es keinen Gewinn.
  - Unter der Zusatzannahme T_E-Anteil = 0 ergibt sich 702/145.
  - Mit R43 ergibt sich über jedem Körper **402/83 ≈ 4,8434**, statt bisher 150/31 ≈ 4,8387.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- **Skripte:** `char2_lp.py` und `gf2k_check.py` ausgeführt (`python -I -B`). Die Ausgaben sind zeichengleich mit `char2_lp.out.txt` und `gf2k_check.out.txt`.
- **R43 Schritt für Schritt nachgerechnet:**
  - Aus (14) bei h folgt c₁(x′ − a₁x + h) + c₂(y′ − a₁y) = u₁(h)|_Ω mit beiden Klammern in H, denn T ⊆ W.
  - Mit C4 und der c-Injektivität modulo K′ folgt y′ = a₁y.
  - Dann ist ψ(a₁y) = 0, und (14) bei y gibt c₁y = u₁(y)|_Ω; mit C6 folgt y = 0. Für x gilt dasselbe mit a₂.
  - Kosten: Die drei Bedingungen ψ(·) ∈ C_T kosten je höchstens κ, die vier Restriktionen auf Y je höchstens ν. Es folgt s − 3κ − 4ν ≤ dim(V₀ ∩ E) = t.
  - Die Schranken κ ≤ B und κ ≤ B + dim EE − 2t folgen aus dim C_T = 2t und C_T ⊆ ψ(H) + EE|_Ω.
  - Ich habe keinen Fehler gefunden, unter den übernommenen Eingängen (14), c-Injektivität modulo K′ und (u_i(h), w_i(h)) ∈ K′ × K′.
- **Folgen des Befunds zu δ_T für die alte Abzählung** in `chatgpt-restprofile-9-11.md` §9, Charakteristik 2:
  - Variante A: Die Schranke h* + v + B wird durch h* + v + B + min(B, t) ersetzt, alle anderen Kappen bleiben. Dann ändert sich bei keinem Profil die Tupelzahl.
  - Variante B: Nur (D) gilt, alle anderen Kappen entfallen, auch die für s = 1 und s = 2. Dann sind A₉, A₁₀, A₁₁, B₁₀, B₁₁ und E₁₁ unverändert. Bei C₁₁ kommen 258 Tupel hinzu (2421 statt 2163).
  - Die Ausschlüsse bei B₁₀/B₁₁ und E₁₁ sind also nicht berührt; C₁₁ wird ohnehin nicht bearbeitet.

**offen** — Nicht nachgerechnet:
- die Schranke (D) einschließlich der Beschreibung von ker Δ|H³ bei 2 = 0;
- der Ersatz von Q19 über Paket 14;
- die Modellierung des LP: dass alle Ungleichungen im selben Rahmen mit derselben guten Richtung gelten, und ob die Liste vollständig und richtig übertragen ist.

Ob die Kappen 2v + B und 2N sowie die Verfeinerungen für s = 1 und s = 2 in (4) ebenfalls auf der Annahme „rein diagonal“ beruhen, ist offen; davon hängt nur C₁₁ ab. Die neue Steigung 402/83 hängt an R43 und braucht eine Gegenlesung durch ein Nicht-Claude-Modell (Autor und Begleitchat sind Claude), danach gegebenenfalls Lean. Ein numerischer Test von R43 an echten Verfahren fehlt.
