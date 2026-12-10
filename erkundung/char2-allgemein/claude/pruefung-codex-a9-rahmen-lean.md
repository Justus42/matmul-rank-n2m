Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `codex-a9-rahmen-lean.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Antwort ganz (GPT 6.2 Sol in Codex, Stand `fc9849a`, von Justus hochgeladen, unverändert abgelegt; die Tabellen stehen als Tabulatortext). Stichprobe von fünf Fundstellen per Suche im Repo (`exists_moving_frame`, `mem_D0`, `brent`, `usp_le_g`, `frame_b0`), alle an der genannten Zeile. Kein Lean-Lauf.

## Was die Antwort liefert

**übernommen (Quelle)** —
- **Rahmen:** `exists_moving_frame` braucht nur `Scaled alg`. Das A₉-Profil liefert `nine_short_scaled_caseA` (Paket 11, im Erkundungsbereich) mit zusätzlich `FiberProp alg`. Den Ausgangsalgorithmus bereitet `frame_b0` vor, bedingt auf `[Infinite K]` und `h0` (keine linke Linearform null).
- **Brücke §2.1:** dim K′ = 17, S = K′, |Y| = 34, |Ω| = 10, U = 0, K″ = K′ ⊕ F^Ω sind mit Lean-Satzköpfen belegt, die Hypothesen gegen die Instanz abgeglichen.
- **Brücke §2.2 (ii):** `witness_kernel_diag` ist anwendbar; alle Hypothesen sind abgedeckt. Beide quadratischen Nullrelationen sind belegt: Σ a_i² f_i = 0 (`mem_DE`, `diagEval_apply`) und Σ b_i² f_i = 0 auf Ω (`w_omega` mit `zero_d_brentQ`).
- **(14A):** p_t gehört zu Zeile 0, q_t zu Zeile 1, also ist der rechte Faktor χ(p_t + βq_t), wie im Spektralbudget. Die Brent-Identität gilt für jeden `BilinearAlgorithm` (Feld `correct`, Satz `brent`), also auch für M bei beliebigen Eingaben. Damit ist die Voraussetzung aus der Neon-Gegenlesung zu §1.5 belegt.
- **Ohne Lean-Beleg:** die Basis a_i h_l von J (§2.2 (i)) und die punktweise Form f(ω) = λ_ω n_ω^[2].

## Einordnung

**hergeleitet (Prosa)** — Die punktweise Form ist nach den beiden belegten Nullrelationen ein kurzer Prosaschritt. An einer Ω-Stelle steht f(ω) ∈ F³ senkrecht auf a^[2] und b^[2]. Diese beiden Vektoren sind unabhängig, weil a, b dort Rang zwei haben und der Frobenius in Charakteristik 2 Unabhängigkeit erhält (`frobenius_linearIndependent`). Das orthogonale Komplement ist also eindimensional. Es enthält (a × b)^[2] = a^[2] × b^[2], weil Quadrieren ein Ringhomomorphismus ist. Also ist f(ω) = λ_ω n_ω^[2]. Offen bleibt nur, ob Rang zwei auf Ω in Lean schon so vorliegt.

**offen** —
- Die Basis a_i h_l von J ist die einzige echte Lücke: Lean liefert a_i h ∈ J und dim J = 9, aber nicht die Unabhängigkeit der neun Produkte. Prosa dafür liegt in Brücke §2.2 (i). Fable und Codex haben sie nicht gegen Lean abgleichen können.
- `frame_b0` verlangt einen unendlichen Grundkörper und h0. Der Übergang zu `RatFunc k` und der Wegfall von Nullsummanden sind Standard, aber in dieser Antwort nicht als Lean-Kette ausgeschrieben.
- Das Profil steht in einer Lean-Datei im Erkundungsbereich (Paket 11), nicht im Hauptbaum.
