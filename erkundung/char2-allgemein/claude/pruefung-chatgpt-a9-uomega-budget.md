Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-uomega-budget.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz; zum Abgleich der Konvention in (14A) `chatgpt-a10-ungerade.md` Baustein (ii). Kein Lean, kein Rechnerlauf. Der Bericht ist von ChatGPT (Stand `a79e43a`); eine Gegenlesung sollte ein Nicht-OpenAI-Modell machen.

## Was der Bericht liefert

**übernommen (Quelle)** —
- **§1.1:** S^(1) = J, neu hergeleitet aus der einen Diagonalrelation R = (X₀², X₁², X₂²) und dim C = 27: Der Kern der kubischen Auswertung hat Dimension drei und ist {ℓR}; Reduktion modulo X₀ und Teilbarkeit durch X₁ geben f ∈ HP₁.
- **§1.2:** Gleichheit u_Ω = 8 − dim D statt der Schranke der Brücke. Grund: Die w_{ω,i} spannen V_∞ (Dualität mit §1.1), und B(V_∞) = 0 × U′.
- **§1.3–§1.4:** Spektrale Schnittrechnung wie A10 (10)–(13) ohne einfache Eigenwerte und ohne dim D = 1. Ergebnis Σ_β δ_β = 18 − u_Ω.
- **§1.5:** Brent mit rechter Eingabe (χ; βχ) gibt m_β ≥ 3δ_β.
- **§2:** Σ m_β = |Y| = 34, also 34 ≥ 3(18 − u_Ω) und **u_Ω ≥ 7**. Der Markierungsausschluss D ≠ 0 geht nicht ein. Nimmt man ihn (bedingt, aus DQ) hinzu, folgt u_Ω = 7 und dim D = 1.

## Was ich nachgerechnet habe

**hergeleitet (Prosa)** —
- §1.1: Komponentenweise modulo X₀ ist X₁F̄⁽¹⁾ = ℓ̄X₁² und X₁F̄⁽²⁾ = ℓ̄X₂², also X₁ | ℓ̄ und F̄₂ = cR̄. Mit a₀ = 1 gilt dann f = Auswertung von X₀L₁ ∈ J. Der Schritt braucht, dass die f_i eine Basis von H bilden, und zwar in denselben Koordinaten wie die X_i (Brücke §2.2 (iii)).
- §1.2: Bz = (q, b₀q + p, b₀p) in Charakteristik 2, damit Bv = (0, q, p) und Bẑ = (q, p, 0). dim B(V_∞) = 8 − dim D, weil D ⊆ V_∞.
- §1.3: π₀M(x,y)(xv + yẑ) = x²yq + xy(xq + yp) + y²xp = 0 in Charakteristik 2. Ebenso dim(V_∞ ∩ im M_β) = (17 − m_β) − (9 − δ_β). Die Gleichung M_β z = 0 auf den Y-Paaren ist die Eigenwertgleichung der Begleitmatrix.
- §1.4: π₀M_β z_t = (β + γ)(βq_t + p_t) für b₀,t = γ. Die Abbildung der Y-Paare auf (q_t, p_t) ist surjektiv auf W₀². Die direkte Summe der 𝒜_β folgt durch Auswertung auf Π_γ.
- §2: Für u_Ω ≥ 7 genügen (12A) und (14A). Die Gleichheit (13A) braucht man nur für die Schlupfformel 3u_Ω − 20.
- §1.5: Die Konvention „rechter Faktor = χ(p_t + βq_t)“ ist dieselbe wie in A10 Baustein (ii). Sie ist von dort übernommen und von mir nicht gegen den Lean-Algorithmusbegriff abgeglichen.

## Abhängigkeiten und offene Punkte

**offen** —
- Alles steht unter dem Rahmen der Brücke §§2.1–2.5. Besonders gilt das für §2.2 (ii) (f = λn^[2], `witness_kernel_diag`), die Fable als wichtigste unbestätigte Stelle nennt, und für die Zahlen aus §2.1 (dim K′ = 17, |Y| = 34, |Ω| = 10, U = 0).
- Gegen den Satzkopf abzugleichen: die Konvention für den rechten Faktor in (14A) und die Gültigkeit der Brent-Identität „im bewegten Rahmen“ (Koordinatenwechsel mit P₀ = 1).
- Damit ist der offene Punkt „Ausschluss u_Ω ≤ 6“ in Prosa bedingt erledigt. Mit D ≠ 0 bleibt der Zweig u_Ω = 7, dim D = 1, also der bisherige Spezialzweig (VN6, die Tripel mit e = 1 und e = 0, RS7, Rest von MH4, übrige (5,4,1)-Klassen).
- Vorschlag: enge Gegenlesung durch Gemini Neon in der App, nur §1.1 und §1.5.

## Nachtrag: Gegenlesung durch Gemini 4 Neon

**übernommen (Quelle)** — `neon-gegenlesung-a9-uomega-budget.md`: §1.1 trägt, komponentenweise ausgeschrieben, ohne Annahme über die Charakteristik oder einen unendlichen Körper. §1.5 trägt unter der Voraussetzung, dass die Brent-Identität im verwendeten Rahmen gilt. Bei vertauschter Zeilenkonvention nimmt man (βχ; χ), und der Schluss bleibt gleich.

**offen** — Neon hat den Bericht ohne Lean-Dateien gelesen. Damit hat Neon die Frage nach der Konvention des rechten Faktors nur bis auf Vertauschung der Zeilen erledigt; die Vertauschung schadet nicht. Offen bleibt, ob die Brent-Identität für den bewegten Algorithmus gilt (`Moves`, `lean/YangBounds/SlopeFrame.lean:49`). Offen bleiben auch die Eingänge der Brücke §2.1 und §2.2 (ii). Beides geht als Nachschlageauftrag an Codex: `auftrag-codex-a9-rahmen-lean.md`.
