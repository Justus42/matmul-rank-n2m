# Nachrechnung der Antwort von GPT 6.2 Sol zum Restfall für ⟨3,2,8⟩

30.11.2026, Chat außerhalb des Projekts, im Auftrag von Justus. Gegenstand: `erkundung/astra-erweiterung-4/openrouter/antwort-sol.md` (Commit `6c3ca8a`). Diese Datei setzt keinen Status und ist keine Prüfung nach Abschnitt 5 des Protokolls. Nachrechnen von Hand ersetzt keinen Lean-Beweis. Alles hier ist ungeprüfte Prosa.

## Was Sol behauptet

Für m = 8, r = 39 gibt es kein Verfahren mit (SC), (SN2), (FE). Sol benutzt aus dem Lean-Bestand die Restfälle (Glied 2), dim K″ = dim K′ + dim J³_0 (Glied 3), (K1), (K2), (K3), (T5) bis (T8), (T10). Satz 1, Satz 2, Stufenlemma, (A) und (B) benutzt Sol nach eigener Angabe nicht; an ihre Stelle treten zwei Rechnungen aus der Identität (1) unten.

## Von mir Schritt für Schritt nachgerechnet, ohne Fehler zu finden

1. **dim D = e.** D := {(u, s) ∈ K′ × K′ : (b_0·u − s)|_Y = 0}. Die Abbildung (u, s) ↦ (b_0·u − s)|_Y ist surjektiv auf K^Y: ihr Bild enthält K′|_Y und (b_i·J)|_Y (weil a_i·J ⊆ K′ und b_i = a_i·b_0 auf Y), also nach (T6) alles. Damit dim D = 2·dim K′ − |Y| = e.
2. **F_λ(h) ∈ D** für h ∈ D_N, λ ≠ 0, ℓ = λ_1a_1 + λ_2a_2, c = λ_1c_1 + λ_2c_2: u = π(ℓh) − ℓπ(h) + ch = κ(ℓh) + (ch − ℓκ(h)) ∈ K′ und s = b_0π(ℓh) − (Σλ_ib_i)π(h) ∈ K′ nach (T5); b_0u − s = c·(π(h) + b_0h) verschwindet auf Y.
3. **Identität (1):** c²v = c·u_λ(v) + ℓ·G F_λ(v) − G F_λ(ℓv) für v ∈ V_0. Ausmultipliziert, stimmt.
4. **c ist injektiv auf D_N:** (ℓh, −λ_1h, −λ_2h) ist eine Syzygie mit Θ-Bild −ch; aus ch = 0 folgt nach (T7) h = 0. Ebenso c².
5. **Gleichheit in (K2) bei |Y| = 28:** jede Y-Faser hat |T_ξ| = 2d_ξ, M_ξ ∩ b_0M_ξ = 0, b_0 injektiv auf M_ξ. Daraus D = U × U mit U = K′ ∩ K^Ω, dim U = 1 (aus K^Ω = U ⊕ Θ(J³_0), 11 = 1 + 10).
6. **D_N = V_0 + a_1V_0 + a_2V_0** (Wahl von v mit kleinstem letzten Trägerindex, (SN2), 2 + 3 − 1 = 4) und **D_N³ → J³_0 surjektiv** (Kern ≅ V_0, 12 − 2 = 10).
7. **Jede Ω-Faser hat ein Element, der Erzeuger x von U ist auf ganz Ω ungleich 0:** Θ(J³_0)|_T = V_0|_T auf jeder Ω-Faser T; aus (1) und D = U² folgt V_0|_T ⊆ U|_T; also K^T = U|_T.
8. **Wechsel der Basis im Zeilenraum,** sodass b_0(z) für z ∈ Ω paarweise verschieden ist: Das Polynom ist nicht null (sonst α_z = α_{z′}, also gleiche Faser). (SC), (SN2), (FE), die Ränge, die Fasern und alle Dimensionen des Restfalls bleiben erhalten (K′ ↦ γ⁻¹K′, K″ ↦ γ⁻²K″, D_N ↦ γD_N, V_0 ↦ γ²V_0). Das ist die Stelle mit den meisten Einzelbehauptungen; ich habe jede nachgerechnet.
9. **Büschel:** F_i(h) = (R_i(h)x, S_i(h)x); an jedem z ∈ Ω liegt (b_0(z)R − S)(h) auf der Geraden durch (c_1(z), c_2(z)). Elf verschiedene Werte, Minoren vom Grad ≤ 2, also rk(XR − S) ≤ 1 identisch, rk R ≤ 1, rk S ≤ 1, und gemeinsame Bildgerade oder gemeinsame Linearform.
10. **Schluss:** Im ersten Fall F_λ = 0 auf D_N für ein λ ≠ 0, aus (1) V_0 = 0. Im zweiten Fall 0 ≠ v ∈ V_0 ∩ ker f, λ ≠ 0 mit f(ℓv) = 0, aus (1) v = 0. Beides widerspricht dim V_0 = 2.
11. **Fall 2a** (|Y| = 30, D = 0): π(h) = −b_0h auf Ω für h ∈ D_N; für Syzygien in D_N³ folgt Θ = 0, nach (T7) ist D_N³ → J injektiv, 9 > 8.
12. **|Y| = 29** (dim D = 1): entweder G(D) = 0, dann aus (1) dim V_0 ≤ 1; oder es gibt z ∈ Ω mit G ≠ 0 dort, dann λ mit c(z) = 0, F_λ = 0 auf D_N, V_0 = 0.

## Vorbehalte

- Ich habe von Hand gerechnet, nicht mit einem Programm und nicht in Lean. In diesem Projekt hatten Prosa-Beweise wiederholt Lücken, die erst Lean zeigte.
- Die Gegenproben in Sols Antwort (Frage 3) sind schwach: Sie sagen nur, dass bei den Vergleichsverfahren V_0 = 0 ist. Eine Rechnung an bekannten Verfahren (Identität (1), dim D = e) habe ich nicht gemacht.
- Die obere Schranke 40 für ⟨3,2,8⟩ ist in diesem Repo weder als Verfahren abgelegt noch in Lean.
- Kein Mensch vom Fach hat etwas davon gelesen.
