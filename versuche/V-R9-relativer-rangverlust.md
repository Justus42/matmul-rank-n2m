# V-R9: Relativer Rangverlust für die projizierte Rangschranke (9)

- Ziel: für ⟨3,2,m⟩ bei 2 ≠ 0 die Zeile (9) 4t_λ ≤ 4d_Y + d + 3g herleiten, mindestens aber eine lineare Form t_λ − d_Y ≤ c·d + β·g mit c < 1. Im reinen d-Stratum (g = d_Y = 0) heißt das t_λ ≤ c·d_Ω für wachsendes d_Ω. Gehört zu keiner Stufe; Auftrag `erkundung/steigung-150-31/auftrag-fable-rangschranke.md`.
- Idee: t_λ als Rang einer zweiten Fundamentalform schreiben. Mit ∇ = D⁻¹∂D ist K′ stabil, t_all = rk(ζ ↦ ∇ζ mod K″) auf Z, und im reinen Stratum t_λ = rk(T_λ∘C∘κ̄) entlang H_λ → S/J → V_d → W_d. Aus der Modulstruktur von ⊕ JP_k/JP_{k−1} über F[X₁,X₂], der Symmetrie T_iC_k = T_kC_i und weiteren Ableitungen sollte ein Faktor kleiner als eins folgen. Daneben: Test der Zeile an echten Verfahren aus Flip-Wanderungen ab HK(3,2,3).
- Woran es scheiterte:
  1. Wachstumsschranken für graduierte Moduln beschränken dim(X₁V + X₂V), nicht den Rang einer einzelnen Multiplikation X_λ auf V_d; X_λ kann dort injektiv sein.
  2. Die Symmetrie allein lässt vollen Rang zu: T₁ = id, T₂ = Σ, C₂ = Σ∘C₁ erfüllt sie mit invertierbarem T_λ.
  3. Weiteres Ableiten der Relationen ℓκ(h) ≡ c_λh (mod K′) und b₀c_λh ≡ c_λ∇h (mod K″) gibt nur diese Relationen zurück; höhere Ordnungen bringen neue Unbekannte.
  4. Die Büschelgröße κ_p zählt Minimalindizes; ein Zusammenhang mit d_Ω ergab sich nicht. Eine blockweise Fassung entlang der FP3-Blöcke bräuchte, dass deren Indikatoren den konstanten Raum T₀ stabilisieren.
  5. Schon der Kleinstfall d = d_Ω = 1, g = d_Y = 0 blieb offen. Er reduziert sich auf zwei Linearformen φ, ψ auf J mit ψ(j*) = 0 und der Frage, ob dann φ(j*) = 0 ist.
  6. In 18 000 abgetasteten Zuständen (m = 3, Längen 15 bis 19) ist H_λ = 0. Die Zeile wird dort nicht getestet. Das einzige bekannte Beispiel mit t_λ > 0 (m = 15, Länge 151) hat g = 64.
- Was man daraus lernt: Lineare Algebra auf den Graden 0 bis 2 des Moduls zusammen mit der Symmetrie reicht nicht für einen relativen Verlust. Eine Herleitung braucht eine Aussage über Relationen vom Grad 2, die nicht von linearen Syzygien kommen, oder eine Eingabe von außerhalb (Trägergeometrie auf Ω). Die Zielform t_λ ≤ c·τ ist kein zulässiger Ersatz: das Beispiel m = 15 hat t_λ = τ = 1. Für (9) mit Steigung 39/8 wird der Koeffizient 3/4 vor g gebraucht; mit Koeffizient eins endet das LP bei 243/50. Tests an bekannten kurzen Verfahren sind wie bei V-M3 und V-Q2 leer. Einzelheiten: `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md`.
- Runde und Datum: außerhalb der Stufen, 06.12.2026.
