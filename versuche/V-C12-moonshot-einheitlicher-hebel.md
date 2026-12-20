# V-C12-moonshot-einheitlicher-hebel: Ein Argument für alle offenen C₁₂-Reste

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-opus-moonshot-c12.md`):** mehrere oder alle offenen Reste von C₁₂ über F₂ mit einem gemeinsamen Argument ausschließen. Außerhalb der Stufen.
- **Ansatz 1 (hergeleitet):** Fables Modell (vier Kopien von ⟨3,2,3⟩ mit symmetrischen Stellen, `fable-beweisarchitektur.md` §8) und Lemma D.
  - **Woran er scheitert:** Das Modell braucht k_H = m und erreicht nur die drei (12,23)-Reste. Binär wird es genau dann, wenn H über F₂ definiert ist. Das ist der Fall r = 1 von Ansatz 2, den Dots §5 ohnehin schließt.
  - Lemma D gibt für C₁₂ nur u ≥ 1 bei k_H = 11. Das ist bekannt.
- **Ansatz 2 (hergeleitet):** Astras binäre Wahl als Lemma über den festen Raum 𝒟. Er trägt teilweise, Ergebnis im Bericht `erkundung/a10-a12/opus-moonshot-c12.md` §3.
  - **Woran er scheitert:** Der Fall „H nicht binär“ (r = 2, 3) lässt sich nicht schließen. Bei e = 0 trägt jedes Element von U auf zwei Geraden durch einen binären Punkt. Das erlaubt nur quadratische Annullatoren, und für die fehlt ein Verbot.
  - Für ℓ₀ > 0 (Reste Nr. 1, 2, 7, 8) gibt es keinen binären Raum 𝒟.
- **Falle (hergeleitet):**
  - Aus Brent mit a₀ = 1 folgt δ(h)_i ∈ S + Z₄ für δ(h) = p(h) − bh. Damit liegt Θ(r) in S + Z₄, also in Z₄. Das sieht nach einem Widerspruch für jede lineare H-Relation aus.
  - Es ist aber keiner: Wegen a₀ = 1 gilt stets r = a × (0, h₂, h₁) ∈ a × H³. Bei der formalen Rechnung darf man die Komponente r_k = h_k nicht als X_k ⊗ h_k lesen, sondern muss sie als X₀ ⊗ h_k lesen.
  - Wer den Θ-Schluss verallgemeinern will, braucht Θ(r) = 0, nicht Θ(r) ∈ Z₄.
- **Was man daraus lernt:**
  - Die Hebel für u = 2 laufen alle über die Binarität von H.
  - Ein Ausschluss des nichtbinären Falls bräuchte eine neue Kopplung, etwa ein Annullatorverbot zweiten Grades für U oder eine Bedingung, die die globalen Formen Λ, M mit den zwölf Normalenspalten verbindet.
- **Runde und Datum:** opus-moonshot-c12, 20.12.2026.
