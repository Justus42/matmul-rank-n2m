Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6PR: Vermutung P (Punktrelation im In-Teil verletzt K4) im nichtbinären H6 bei u = 0

- **Ziel:** Vermutung P aus `opus-14-3-h6-u-null-gesaettigt-b.md` §5.2 herleiten oder durch ein Gegenbeispiel entkräften. Damit sollte ρ′ = 1 bei u = 0 fallen, vor allem κ₀ = 12 ohne Gruppenrelation.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-punktrelation.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-punktrelation.md` und der gleichnamige Ordner.
- **Was trägt (Bericht §§3–5):**
  - Lemma L: Das lokale K4-Kriterium ist auch mit Punktrelation notwendig.
  - Lemma W: K4 als Schnitt dreier Bildräume Im D_c.
  - Lemma Ü (Überdeckung durch Defektträger) und Satz 1. Damit fällt κ₀ = 12, wenn alle Defektträger in einer Sondergruppe liegen und ihre Spalten auf einer Geraden durch deren Punkt, also insbesondere bei dim L_{c_ρ} = 1.
- **Idee und Scheitern:**
  1. **Endomorphismen von A auf T_rel** ((g⊗1)T_rel liegt in A⊗K; liegt es auch in S und hat Kreuzanteil, ist K4 verletzt).
     - Grund: Die Bedingung g(p) ∈ ℓ_p für alle Punkte der Relation lässt bei Gruppen mit Mitgliedern auf zwei Geraden nur g = id zu. In den 114 Kandidaten von OUNb bei s = 0, m = 9 erklärt g·T + R den K4-Defekt in keinem Fall. T ist dort das Relationselement, das allerdings farbübergreifend ist (siehe unten).
  2. **Dimensionszählung** über gruppenweise Verdrehungen h_{c,P} ∈ Hom(A, A/P) der Spaltenfamilien (jede Lösung der Gleichungen n_i(h₀ c_i) = n_i(h₁ c_i) = n_i(h₂ c_i) gibt ein Element von V).
     - Grund: Die Schranke ist dim V ≥ 2 Σ rank − 2κ₀′, mit Σ rank ≤ Σ_c dim L_c ≤ 11 und κ₀′ bis zu 12. Sie wird negativ.
  3. **Dualität** (V^⊥ = Σ_c (Im D_c)^⊥ über lineare Abbildungen Θ: W_{c,P} → P^⊥).
     - Grund: Damit lässt sich ein vorhandenes Element von V nicht widerlegen. Es fehlt ein Argument, dass ein zweites existiert.
  4. **Zufallssuche nach Gegenbeispielen** (Spaltenfamilien mit Reparatur, Sondergruppen vorgegeben).
     - Grund: Die Erzeuger treffen fast nur Lagen mit Nullwert, f₁-Verstoß oder verletztem lokalem Kriterium. Eine echte Punktrelation kam nie vor. Ohne gezielteren Erzeuger sagt die Suche nichts.
- **Was man daraus lernt:**
  - Die 28 045 „Relations“-Kandidaten aus OUNb §4.3 sind keine Belege für P. Die 2 286 nachgerechneten (s = 0, m = 9 und 10; s = 1, m = 9) haben alle eine farbübergreifende Relation (B^E nicht direkt), keine Punktrelation. `stage_bc13.py` zählt nur die Gesamtzahl der Relationen.
  - Der Hebel ist die Lage der Defektträger: Relationspunkte ohne Sondergruppe brauchen Defektträger mit gleichem Farbe-1- und Farbe-2-Punkt.
- **Wiedereinstieg:**
  - κ₀ = 12, j = 14, Fälle (B) und (C) des Berichts (§5.1): endliche Aufzählung über Defektträger und Relations-Inaktive mit Lemma L in allen Gruppen und dem Budget Σ_{c,Q} rank ≤ Σ_c dim L_c. `twolines.py` gibt die erreichbaren Punkte.
  - Für ρ′ = 0, κ₀ = 11 hilft nichts davon, weil es keine Relation als Hebel gibt.
- **Runde und Datum:** außerhalb der Stufen, 27.12.2026.
