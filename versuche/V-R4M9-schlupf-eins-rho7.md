Außerhalb der Stufen, ungeprüft, kein Status.

# V-R4M9: (7,11,16,0,2) bei q = 5, 6 über Hülle und konstanten Zweikern

- **Ziel:** Bei ⟨4,2,9⟩ mit Länge 56 die Zustände (7,11,16,0,2) mit q = 5 und q = 6 (γ = 0, 1) ausschließen. Bericht: `erkundung/n2n/opus-rest-4m-m9.md`.
- **Idee:** Die Hüllenschranke HH9 gibt ρ⁺ ≥ 7, und ρ⁺ = 7 erzwingt einen konstanten Zweikern am generischen Anker. Das Kommutationslemma KZ schließt einen solchen Zweikern aus. Der zweite Weg: einen konstanten Zweikern D(v), v ∈ Z, mit Paarrang 7 über den Transport an einen generischen Anker bringen.
- **Woran es scheiterte:**
  1. Bei ρ = 7 ist ρ⁺ = 7 nicht erzwungen. Die Containerschranke für e gibt bei q = 5, 6 kein e ≤ 1, weil G_z nicht in einem kleinen konstanten Raum liegt. Der Gleichheitsfall GL liefert nur dim G^c ≥ 4, und das ist mit g − 1 verträglich.
  2. Für den Transport fehlt ein Paarrang 7 an einem v ∈ Z mit konstantem D(v). Aus der Untergrenze ρ_v ≥ q + rk B_x|_{N_v} folgt nur B_z ⊆ J₀ (bei q = 6), kein Widerspruch.
  3. Drei Scheiben und Ausnahmegerade: Die Paare (ρ_V, k_V) = (7,7), (6,6) und (6,7) lassen sich mit den Zählungen allein nicht ausschließen.
  4. KZ ohne Konstanz: Ohne konstanten Zweikern fehlen die Injektivität der vollen Rückkehr (FR) und die Scheibeninjektivität (§4.4 des Berichts). Die Bilanz greift dann nicht.
- **Was man daraus lernt:** Der Rest hängt an einem Mechanismus, der ρ⁺ = ρ + e, also GL, auch für ρ = 7 mit bewegtem G_z auswertet, oder an einer Untergrenze für dim G^c über 4. Es lohnt sich zu prüfen, ob eine Familie mit dim G^c = g − 1, B_c ⊆ J₀ und ρ⁺ = 8 realisierbar ist. Dazu wäre eine kleine Suche über GF(2) möglich, nach Abschnitt 5 des Protokolls.
- **Runde und Datum:** außerhalb der Stufen, 2026-12-16.
