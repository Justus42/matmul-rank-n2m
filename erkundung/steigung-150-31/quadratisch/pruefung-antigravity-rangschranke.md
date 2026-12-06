Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `antigravity-rangschranke.md` (PR #555)

**übernommen (Quelle)** — Antigravity (Gemini 4 Neon, Reasoning hoch, Auftrag `auftrag-antigravity-rangschranke.md`):
- **(9) bleibt offen.** Es gibt keine neue unbedingte Steigung über 606/125 (2 ≠ 0).
- **Astra 3 nachgerechnet:** Die Herleitungen von (2), (3), (4a), (4c), (6), (7), (8), die L-Ungleichung und die beiden hinreichenden Bedingungen enthalten keinen Fehler. Die Elimination ist exakt über ℚ geprüft.
- **Neue Schranken in Strata, ohne Geradenannahme:**
  - Bei d_Ω = 1 gilt 3m + 17d_Y + 17e + 4h* + 2ν ≤ 9x + 6, also r ≥ (73m − 2)/15, Steigung **73/15 ≈ 4,8667**.
  - Bei d_Ω = o(m) gilt asymptotisch **243/50 = 4,86**.
  - Für 39/8 reicht die schwächere Bedingung (9′): 12(t_λ − d_Y) ≤ 3d + 10g + 15e + 4h* + 2ν.
- **Erstes echtes Verfahren mit t_λ = 1:** ⟨3,2,15⟩ der Länge 151 über 𝔽₅, Rahmen in 𝔽₅⁴, Gegenprobe über 𝔽₁₀₁ und 𝔽₁₀₀₀₀₀₀₀₀₇. Es liegt außerhalb der hinreichenden Bedingung 8d_Ω + g ≤ 5d und erfüllt (9) deutlich. Bisher war t_λ nur an Hopcroft–Kerr-Summen gemessen, dort immer null.
- **Kleinste offene Teilaussage:** Gilt bei (d, d_Ω, d_Y, g) = (1, 1, 0, 0) und 2 ≠ 0 stets t_λ = 0? Das kleinste offene Profil unter 39/8 ist (m, r) = (15, 73). Der Fall ist auf eine endliche Rechnung reduziert.
- **Abweichung von der Leseliste:** Antigravity hat drei Websuchen nach der Hopcroft–Kerr-Formel für ⟨3,2,3⟩ gemacht. Das Verfahren selbst hat es danach per Skript konstruiert.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- Beide Skripte ausgeführt (`python -I -B`); die Ausgaben sind zeichengleich mit den Rohausgaben.
- Die Arithmetik von 73/15: Aus 3m ≤ 9x + 6 folgt x ≥ (m − 2)/3, also 15r = 3(24m + x) ≥ 73m − 2.

**offen** — Nicht nachgerechnet:
- der Übergang d_Ω = 1 ⇒ t_λ ≤ v + h* über D1a und (G1);
- die Zerlegung M_Ω^∞ (A4) und das Lemma über konstante Syzygien (A3);
- die Formel im Grad-1-Fall;
- die Reduktion auf Minimalblöcke und die Profilabzählung.

Die Schranken in den Strata sind bedingt, auf das jeweilige Stratum und auf 2 ≠ 0 beschränkt; sie geben keine allgemeine Steigung. Eine Gegenlesung durch ein Nicht-Gemini-Modell steht aus. Das Verfahren mit t_λ = 1 ist ein brauchbares Testobjekt für künftige Rangaussagen, etwa R43 oder Fables Sätze, die sich auf echte Verfahren beziehen.
