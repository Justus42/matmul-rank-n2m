Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Grad 2, Veronese-Bedingung (V) und Normierung

## 0. Rahmen, Lesestand und Gesamturteil

**übernommen (Quelle: Auftrag, lokale Repo-Prüfung).** Repository `Justus42/matmul-rank-n2m` (nur lesend, keine Repo-Änderung). Geforderter Lesestand `94f2cd53563aeedeefaab9ba98aee732ef00bae9` (lokaler HEAD `75b223ce23413858b5ab33270f286ee5dce3044c` stimmt auf beiden gelesenen Dateien bytegenau mit diesem Commit überein). Gelesen wurden ausschließlich:

- `erkundung/fable-grundfragen.md`, §3.6 (Zeilen 207–237),
- `erkundung/n2n/chatgpt-grad-zwei.md`, §1 (Zeilen 24–51) sowie §3.1 und §3.2 (Zeilen 70–149).

**hergeleitet (Rahmeneinhaltung).** Nicht gelesen wurden §2 sowie §§3.3 bis 6 von `chatgpt-grad-zwei.md` und alle übrigen Abschnitte von `fable-grundfragen.md`; es erfolgte keine Rechnersuche und keine Änderung im Repository.

**hergeleitet.** Gesamturteil zur Leitfrage (Tragen die Bedingung (V) und die Normierung, auf denen Satz 2 und (Q4) stehen?): Ja.

- Punkt 1 (Äquivalenz von Fables Modellbedingung §3.6 und (V) in §1, auch in Charakteristik 2): **trägt mit Reparatur.**
- Punkt 2 (Herleitung von (N4) aus (B4) nach diagonaler Normierung und E(f) ∈ 𝒦): **trägt.**
- Punkt 3 (𝒲Θ = −id auf L in Satz 2 und k = 2 in (Q4)): **trägt.**

---

## 1. Punkt 1: Äquivalenz von Fables Modellbedingung (§3.6) und (V) (§1), auch in Charakteristik 2

**Urteil: trägt mit Reparatur.**

**übernommen (Quelle: `fable-grundfragen.md` §3.6, `chatgpt-grad-zwei.md` §1).** Für Grad 2 (D = 2, n = 4, m = 10, e = 2, r = 62) verlangt Fables Modell über F = K(z): (i) Punkte P₁, …, P_r ∈ F³, sodass nach diagonaler Normierung mit koordinatenweise nichtnull Vektoren u, v ∈ (F×)^r und Basisidentifikationen α: X → 𝒫₁, β: Y → 𝒫₂ gilt a_t(x) = u_t · (α(x))(P_t) und b_t(y) = v_t · (β(y))(P_t) für alle t = 1, …, r; (ii) auf P₁, …, P_r verschwindet kein Polynom vom Grad ≤ 3 außer null, also ist ev: 𝒫₃ → F^r injektiv (dim P = 20); (iii) der Ausgabekern 𝒦 (in der Rolle von ker W bzw. nach Normierung ker 𝒲) hat Dimension 2m + e = 22 und enthält ev(𝒫₃). Demgegenüber formuliert §1 (V) mit a_t ≠ 0, b_t ≠ 0 für alle t: Es gibt eine invertierbare F-lineare Abbildung J(z): Sym² X → Y und für jedes t ein μ_t(z) ∈ F× mit

b_t(J(z)(x x')) = μ_t(z) · a_t(x) · a_t(x')   für alle x, x' ∈ X.   (V)

**hergeleitet (Präzisierung von Sym² X in jeder Charakteristik, insbesondere Charakteristik 2).** Definiere Sym² X als Quotienten (X ⊗ X) / span{x ⊗ x' − x' ⊗ x : x, x' ∈ X}, also als homogenen Teil vom Grad 2 des Polynomrings über einer Basis (e₀, e₁, e₂, e₃) von X. Die 10 Elemente {e_i e_j : 0 ≤ i ≤ j ≤ 3} bilden eine Basis von Sym² X. Die kanonische Abbildung (x, x') ↦ x x' aus X × X nach Sym² X ist symmetrisch bilinear und universell für alle symmetrischen bilinearen Abbildungen auf X über jedem Körper F, auch in Charakteristik 2, ohne jeden Faktor 1/2. Schreibt man x = Σ_i ξ_i e_i und x' = Σ_j ξ'_j e_j, so gilt

x x' = Σ_{i=0}^3 ξ_i ξ'_i · e_i² + Σ_{0 ≤ i < j ≤ 3} (ξ_i ξ'_j + ξ_j ξ'_i) · (e_i e_j)

und zugleich

a_t(x) · a_t(x') = Σ_{i=0}^3 ξ_i ξ'_i · a_t(e_i)² + Σ_{0 ≤ i < j ≤ 3} (ξ_i ξ'_j + ξ_j ξ'_i) · a_t(e_i) a_t(e_j).

Daher ist (V) in jeder Charakteristik (einschließlich Charakteristik 2) äquivalent zu den 10 Basisgleichungen b_t(J(z)(e_i e_j)) = μ_t(z) · a_t(e_i) · a_t(e_j) für 0 ≤ i ≤ j ≤ 3. Entscheidend für Charakteristik 2 ist, dass (V) bilinear in zwei Argumenten (x, x') gestellt wird: Eine bloße Quadratbedingung b_t(J(x²)) = μ_t a_t(x)² würde in Charakteristik 2 versagen, weil dort (x + x')² − x² − (x')² = 0 gilt und die Elemente x² nur den 4-dimensionalen Unterraum span{e₀², e₁², e₂², e₃²} aufspannen, sodass die sechs gemischten Basiswerte b_t(J(e_i e_j)) (i < j) unbestimmt blieben.

**hergeleitet (Hinrichtung: Fables Auswertungsstruktur (i) ⇒ (V), auch in Charakteristik 2).** Gegeben seien u, v ∈ (F×)^r, lineare Isomorphismen α: X → 𝒫₁, β: Y → 𝒫₂ und Punkte P₁, …, P_r ∈ F³ mit a_t(x) = u_t · (α(x))(P_t) und b_t(y) = v_t · (β(y))(P_t). Dann sind alle a_t und b_t nichtnull, denn a_t(α⁻¹(1)) = u_t ≠ 0 und b_t(β⁻¹(1)) = v_t ≠ 0. Die Polynommultiplikation (g, g') ↦ g · g' von 𝒫₁ × 𝒫₁ nach 𝒫₂ ist symmetrisch bilinear und induziert nach der universellen Eigenschaft eine eindeutige lineare Abbildung m_𝒫: Sym² 𝒫₁ → 𝒫₂ mit m_𝒫(g g') = g · g'. Auf der Basis {1², 1·T₁, 1·T₂, 1·T₃, T₁², T₁T₂, T₁T₃, T₂², T₂T₃, T₃²} von Sym² 𝒫₁ bildet m_𝒫 bijektiv auf die Monombasis {1, T₁, T₂, T₃, T₁², T₁T₂, T₁T₃, T₂², T₂T₃, T₃²} von 𝒫₂ ab; m_𝒫 ist also in jeder Charakteristik (auch Charakteristik 2) ein Isomorphismus. Ebenso ist Sym² α: Sym² X → Sym² 𝒫₁, x x' ↦ α(x) α(x'), ein Isomorphismus mit Inverser Sym²(α⁻¹). Setze

J := β⁻¹ ∘ m_𝒫 ∘ Sym² α : Sym² X → Y.

Dann ist J ein F-linearer Isomorphismus (der insbesondere jeden von z abhängenden Basiswechsel α(z) auf X absorbiert, sodass X in konstanten Koordinaten bleiben kann). Für alle x, x' ∈ X und jedes t gilt β(J(x x')) = m_𝒫(α(x) α(x')) = α(x) · α(x') und daher

b_t(J(x x')) = v_t · (α(x) · α(x'))(P_t) = v_t · (α(x))(P_t) · (α(x'))(P_t) = (v_t / u_t²) · a_t(x) · a_t(x').

Mit μ_t := v_t / u_t² ∈ F× gilt (V) für jedes t und alle x, x' ∈ X in jeder Charakteristik.

**hergeleitet (Rückrichtung: (V) ⇒ Fables Auswertungsstruktur (i), auch in Charakteristik 2).** Gegeben seien (V) mit invertierbarem J: Sym² X → Y, μ_t ∈ F× und a_t ≠ 0 für alle t = 1, …, r (woraus b_t ≠ 0 automatisch folgt, denn für a_t(x) ≠ 0 ist b_t(J(x²)) = μ_t a_t(x)² ≠ 0). Da jedes a_t nichtnull ist, ist H_t := ker(a_t) eine echte Hyperebene in X. Weil der Grundkörper F = K(z) unendlich ist (für jeden Körper K, auch K = F₂), verschwindet das nichttriviale Polynom Π_{t=1}^r a_t(x) nicht identisch auf X ≅ F⁴; es existiert daher ein x₀ ∈ X mit u_t := a_t(x₀) ≠ 0 für alle t = 1, …, r. Ergänze x₀ zu einer Basis (x₀, x₁, x₂, x₃) von X über F und setze:

- α: X → 𝒫₁ mit α(x₀) = 1 und α(x_i) = T_i (i = 1, 2, 3),
- y₀ := J(x₀²) und v_t := b_t(y₀) = μ_t a_t(x₀)² = μ_t u_t² ≠ 0 für alle t,
- P_t := (q_{1,t}, q_{2,t}, q_{3,t}) ∈ F³ mit q_{i,t} := a_t(x_i) / u_t (i = 1, 2, 3),
- β⁻¹: 𝒫₂ → Y als F-linearen Isomorphismus mit β⁻¹(f) := J(f^hom(x₀, x₁, x₂, x₃)), also β⁻¹(1) = J(x₀²), β⁻¹(T_i) = J(x₀ x_i) und β⁻¹(T_i T_j) = J(x_i x_j) für 1 ≤ i ≤ j ≤ 3 (wohldefiniert und bijektiv in jeder Charakteristik, auch Charakteristik 2).

Für jedes x = ξ₀ x₀ + Σ_{i=1}^3 ξ_i x_i ∈ X folgt unmittelbar

u_t⁻¹ · a_t(x) = ξ₀ + Σ_{i=1}^3 ξ_i · (a_t(x_i) / u_t) = ξ₀ + Σ_{i=1}^3 ξ_i q_{i,t} = (α(x))(P_t).

Auf der Monombasis von 𝒫₂ ergibt (V):

- v_t⁻¹ · b_t(β⁻¹(1)) = v_t⁻¹ · b_t(J(x₀²)) = v_t⁻¹ · (μ_t u_t²) = 1 = 1(P_t),
- v_t⁻¹ · b_t(β⁻¹(T_i)) = (μ_t u_t²)⁻¹ · μ_t a_t(x₀) a_t(x_i) = a_t(x_i) / u_t = q_{i,t} = T_i(P_t),
- v_t⁻¹ · b_t(β⁻¹(T_i T_j)) = (μ_t u_t²)⁻¹ · μ_t a_t(x_i) a_t(x_j) = q_{i,t} q_{j,t} = (T_i T_j)(P_t)   (1 ≤ i ≤ j ≤ 3).

Durch Linearität gilt v_t⁻¹ · b_t(β⁻¹(f)) = f(P_t) für alle f ∈ 𝒫₂ und alle t, ohne Division durch 2, also auch in Charakteristik 2.

**hergeleitet (Stelle der nötigen Reparatur und Ausschreibung der Reparatur).** Die Behauptung in §1, „die Modellbedingung“ aus Fable §3.6 sei äquivalent zu (V), greift in der Rückrichtung zu kurz, weil (V) exakt nur zum Auswertungsteil (i) äquivalent ist, nicht aber zu den beiden übrigen Bestandteilen (ii) und (iii) von Fables Modell:

1. *Fehlende Nichtverschwindungsbedingung im Grad ≤ 3 (Teil (ii)):* (V) allein erzwingt nicht, dass kein Polynom vom Grad ≤ 3 außer null auf P₁, …, P_r verschwindet. Gegenbeispiel: a_t(x₀) = 1, a_t(x_i) = 0 (i = 1, 2, 3), J = id, μ_t = 1, b_t(e₀²) = 1, alle übrigen Komponenten null; dann sind a_t, b_t ≠ 0 und (V) gilt, aber P_t = (0, 0, 0) für alle t und dim ev(𝒫₃) = 1 statt 20. Selbst zusammen mit (B4) erzwingt die zweite Gleichung W(ȧ(x) ⊙ b(y)) = x ⊗ y nur die Injektivität von b, also dim ev(𝒫₂) = 10 (Nichtverschwindung im Grad ≤ 2), nicht aber dim ev(𝒫₃) = 20 (Punkte auf einer irreduziblen kubischen Fläche C = 0 können dim ev(𝒫₂) = 10 und (V) erfüllen, während ev(C) = 0 gilt).
2. *Implizite Nutzung der Unendlichkeit von F = K(z):* Für die Rückrichtung muss explizit benutzt werden, dass F = K(z) unendlich ist, um ein gemeinsames x₀ ∈ X mit a_t(x₀) ≠ 0 für alle t zu erhalten. Über einem endlichen Körper F gilt dieser Schritt im Allgemeinen nicht; über F = K(z) mit kleinem K (etwa K = F₂) darf x₀ von z abhängen und liegt nicht notwendig in X_K.
3. *Kernbedingung (Teil (iii)):* dim 𝒦 = 22 und ev(𝒫₃) ⊆ 𝒦 sind nicht Inhalt von (V), sondern kommen im Rahmen von §1 aus (B4) (Surjektivität von W liefert dim ker W = 22, und W(a(x) ⊙ b(y)) = 0 liefert nach Normierung ev(𝒫₃) ⊆ ker 𝒲).

**hergeleitet (Ausgeschriebene Reparatur).** Ersetze die Äquivalenzbehauptung in §1 durch: Über dem unendlichen Körper F = K(z) (in jeder Charakteristik, einschließlich Charakteristik 2) und unter (B4) ist Fables Modellbedingung aus §3.6 genau dann erfüllt, wenn (a) alle a_t ≠ 0 sind, (b) Bedingung (V) für eine invertierbare F-lineare Abbildung J(z): Sym² X → Y und Skalare μ_t(z) ∈ F× gilt, und (c) die kubische Veronese-Auswertung Sym³ X → F^r, x x' x'' ↦ (a_t(x) a_t(x') a_t(x''))_t, injektiv ist (Rang 20 hat). Beweis der Äquivalenz von (c) zu Fables Nichtverschwindungsbedingung im Grad ≤ 3: Für jede Wahl von x₀ mit u_t = a_t(x₀) ≠ 0 und jedes p ∈ 𝒫₃ gilt für die kubische Homogenisierung p^hom ∈ S₃(Z₀, Z₁, Z₂, Z₃) die Identität p^hom(a_t(x₀), a_t(x₁), a_t(x₂), a_t(x₃)) = u_t³ · p(P_t) in jeder Charakteristik; da u_t ≠ 0 für alle t ist, verschwindet p auf P₁, …, P_r genau dann, wenn p^hom auf allen [a_t] verschwindet.

**hergeleitet (Auswirkung auf Satz 2 und (Q4)).** Die Lücke in der Rückrichtung beschädigt Satz 2 und (Q4) nicht: Diese leiten notwendige Bedingungen an Fables Modell ab und benutzen daher nur die Hinrichtung (Fable §3.6 ⇒ (V), dim P = 20 und Kernbedingung), die ohne jede Einschränkung gilt; zudem führt §1 im vorangehenden Absatz (Zeile 44) die Bedingung „P = ev(𝒫₃) ist 20-dimensional“ bereits ausdrücklich mit.

---

## 2. Punkt 2: Herleitung von (N4) aus (B4) und E(f) ∈ 𝒦

**Urteil: trägt.**

**übernommen (Quelle: `chatgpt-grad-zwei.md` §1 und §3.1).** Über F = K(z) gelten die vier Gleichungen (B4):

- W(a(x) ⊙ b(y)) = 0,
- W(ȧ(x) ⊙ b(y)) = x ⊗ y,
- W(a(x) ⊙ ḃ(y)) = −x ⊗ y,
- W(ȧ(x) ⊙ ḃ(y)) = 0

für alle x ∈ X und y ∈ Y. Mit x₀ ∈ X (u = a(x₀) koordinatenweise nichtnull), Basis (x₀, x₁, x₂, x₃) von X (identifiziert mit (1, T₁, T₂, T₃) in 𝒫₁), y₀ = J(x₀²) und v = b(y₀) koordinatenweise nichtnull werden definiert:

- q_i := a(x_i) ⊘ u (also q₀ = 1 und q_i = ev(T_i) für i = 1, 2, 3),
- b_f := b(J(f^hom)) ⊘ v = ev(f) für f ∈ 𝒫₂,
- c_i := ȧ(x_i) ⊘ u für i = 0, 1, 2, 3,
- d_f := ḃ(J(f^hom)) ⊘ v für f ∈ 𝒫₂,
- E(f) := d_f + c₀ ⊙ b_f für f ∈ 𝒫₂.

**hergeleitet (Wohldefiniertheit der Normierung und von 𝒲).** Nach Punkt 1 ist u_t ≠ 0 für alle t, und aus (V) folgt v_t = b_t(J(x₀²)) = μ_t u_t² ≠ 0 für alle t; somit ist u ⊙ v ∈ (F×)^r koordinatenweise nichtnull, und die diagonale Multiplikation D_{u⊙v}: F^r → F^r, w ↦ (u ⊙ v) ⊙ w, ist ein F-linearer Isomorphismus. Ebenso ist ι_Y: 𝒫₂ → Y_F, f ↦ J(f^hom), ein F-linearer Isomorphismus (auch in Charakteristik 2). Der normierte Ausgabefaktor ist explizit die F-lineare Abbildung

𝒲: F^r → X_F ⊗_F 𝒫₂,   𝒲(w) := (id_{X_F} ⊗ ι_Y⁻¹)(W((u ⊙ v) ⊙ w)).

Da sowohl D_{u⊙v} als auch id_{X_F} ⊗ ι_Y⁻¹ Isomorphismen über F sind, hat 𝒲 denselben Rang 40 und dieselbe Kerndimension wie W, also dim 𝒦 = dim ker 𝒲 = dim ker W = 62 − 40 = 22.

**hergeleitet (Prüfung der z-Abhängigkeit von x_i und J(z)).** Die ursprünglichen Abbildungen a, ȧ: X → F^r und b, ḃ: Y → F^r sowie W: F^r → X ⊗ Y sind F-linear auf X_F bzw. Y_F fortgesetzt; insbesondere bezeichnen ȧ(x_i) und ḃ(ι_Y(f)) die Auswertungen der F-linearen Fortsetzungen der ursprünglichen Ableitungsabbildungen und nicht die z-Ableitungen der normierten Familien (wie §3.1 ausdrücklich klarstellt). Daher gelten alle vier Gleichungen (B4) durch F-Bilinearität in (x, y) unverändert auch dann, wenn x_i ∈ X_F und ι_Y(f) = J(z)(f^hom) ∈ Y_F von z abhängen.

**hergeleitet (Prüfung aller vier Gleichungen (N4)).** Nach Definition der Division ⊘ gilt a(x_i) = u ⊙ q_i, ȧ(x_i) = u ⊙ c_i, b(ι_Y(f)) = v ⊙ b_f und ḃ(ι_Y(f)) = v ⊙ d_f. Wegen der Kommutativität und Assoziativität des Hadamard-Produkts gilt (u ⊙ v) ⊙ (p ⊙ q) = (u ⊙ p) ⊙ (v ⊙ q) für alle p, q ∈ F^r. Einsetzen in 𝒲 und Anwenden der vier Gleichungen (B4) liefert:

1. 𝒲(q_i ⊙ b_f) = (id ⊗ ι_Y⁻¹)(W((u ⊙ q_i) ⊙ (v ⊙ b_f))) = (id ⊗ ι_Y⁻¹)(W(a(x_i) ⊙ b(ι_Y(f)))) = (id ⊗ ι_Y⁻¹)(0) = 0.
2. 𝒲(c_i ⊙ b_f) = (id ⊗ ι_Y⁻¹)(W((u ⊙ c_i) ⊙ (v ⊙ b_f))) = (id ⊗ ι_Y⁻¹)(W(ȧ(x_i) ⊙ b(ι_Y(f)))) = (id ⊗ ι_Y⁻¹)(x_i ⊗ ι_Y(f)) = x_i ⊗ f.
3. 𝒲(q_i ⊙ d_f) = (id ⊗ ι_Y⁻¹)(W((u ⊙ q_i) ⊙ (v ⊙ d_f))) = (id ⊗ ι_Y⁻¹)(W(a(x_i) ⊙ ḃ(ι_Y(f)))) = (id ⊗ ι_Y⁻¹)(−x_i ⊗ ι_Y(f)) = −x_i ⊗ f.
4. 𝒲(c_i ⊙ d_f) = (id ⊗ ι_Y⁻¹)(W((u ⊙ c_i) ⊙ (v ⊙ d_f))) = (id ⊗ ι_Y⁻¹)(W(ȧ(x_i) ⊙ ḃ(ι_Y(f)))) = (id ⊗ ι_Y⁻¹)(0) = 0.

Alle vier Gleichungen (N4) folgen exakt aus (B4), in jeder Charakteristik (in Charakteristik 2 mit −x_i ⊗ f = x_i ⊗ f). Insbesondere liefert die erste Gleichung zusammen mit 𝒫₁ · 𝒫₂ = 𝒫₃ und ev(T_i · f) = q_i ⊙ b_f die Inklusion P = ev(𝒫₃) ⊆ ker 𝒲 = 𝒦.

**hergeleitet (Prüfung von E(f) ∈ 𝒦).** Die Abbildung f ↦ E(f) = d_f + c₀ ⊙ b_f ist F-linear in f ∈ 𝒫₂, weil b_f und d_f F-linear in f sind. Da q₀ = (1, …, 1) das neutrale Element für das Hadamard-Produkt ⊙ auf F^r ist, gilt d_f = q₀ ⊙ d_f. Mit der zweiten und dritten Gleichung von (N4) für i = 0 folgt

𝒲(E(f)) = 𝒲(d_f + c₀ ⊙ b_f) = 𝒲(q₀ ⊙ d_f) + 𝒲(c₀ ⊙ b_f) = (−x₀ ⊗ f) + (x₀ ⊗ f) = 0.

Das gilt in jeder Charakteristik (auch in Charakteristik 2, wo x₀ ⊗ f + x₀ ⊗ f = 0). Also liegt E(f) für jedes f ∈ 𝒫₂ im Kern 𝒦 = ker 𝒲.

---

## 3. Punkt 3: Satz 2 (𝒲Θ = −id auf L) und k = 2 in (Q4)

**Urteil: trägt.**

**übernommen (Quelle: `chatgpt-grad-zwei.md` §3.1 und §3.2).** Betrachtet werden M: X ⊗ 𝒫₂ → 𝒫₃, x ⊗ f ↦ x f (unter X = 𝒫₁ mit x₀ = 1, x_i = T_i), L := ker M, die Abbildung Θ: L → F^r mit Θ(Σ_{i=0}^3 x_i ⊗ f_i) = Σ_{i=0}^3 q_i ⊙ E(f_i), der Raum K₀ := P + E(𝒫₂) ⊆ 𝒦 und k := dim(K₀ / P). Zu prüfen sind 𝒲Θ = −id_L (Satz 2) sowie der Schluss auf k = 2 in (Q4) aus dim(𝒫₄ / 𝒫₃) = 15 und dim(𝒦 / P) = 2.

**hergeleitet (Beweisprüfung zu Satz 2).** Jedes Monom vom Grad ≤ 3 in T₁, T₂, T₃ zerfällt als Produkt eines Monoms vom Grad ≤ 1 und eines Monoms vom Grad ≤ 2 (für Grad ≤ 2 als 1 · m, für Grad 3 als T_i · m'). Daher ist M surjektiv. Mit dim(X ⊗ 𝒫₂) = 4 · 10 = 40 und dim 𝒫₃ = C(6, 3) = 20 ergibt die Dimensionsformel dim L = 40 − 20 = 20. Da (x₀, x₁, x₂, x₃) eine Basis von X ist, besitzt jedes τ ∈ L ⊆ X ⊗ 𝒫₂ eine eindeutige Darstellung τ = Σ_{i=0}^3 x_i ⊗ f_i mit f_i ∈ 𝒫₂; Θ ist somit wohldefiniert und F-linear, mit Bild in A ⊙ E(𝒫₂) ⊆ A ⊙ K₀ ⊆ A ⊙ 𝒦 (wobei A = span{q₀, q₁, q₂, q₃} = ev(𝒫₁)).

**hergeleitet (Rechnung 𝒲Θ = −id_L).** Für τ = Σ_{i=0}^3 x_i ⊗ f_i ∈ L = ker M gilt M(τ) = f₀ + T₁ f₁ + T₂ f₂ + T₃ f₃ = 0 in 𝒫₃. Da die Auswertung ev: 𝒫₃ → F^r an den Punkten P₁, …, P_r ein Ringhomomorphismus bezüglich der komponentenweisen Multiplikation ⊙ ist, folgt

Σ_{i=0}^3 q_i ⊙ b_{f_i} = Σ_{i=0}^3 ev(α(x_i)) ⊙ ev(f_i) = ev(M(τ)) = ev(0) = 0   in F^r.

Einsetzen von E(f_i) = d_{f_i} + c₀ ⊙ b_{f_i} ergibt bereits vor Anwendung von 𝒲:

Θ(τ) = Σ_{i=0}^3 q_i ⊙ d_{f_i} + c₀ ⊙ (Σ_{i=0}^3 q_i ⊙ b_{f_i}) = Σ_{i=0}^3 q_i ⊙ d_{f_i}.

Anwendung von 𝒲 und der dritten Gleichung von (N4) liefert

𝒲(Θ(τ)) = Σ_{i=0}^3 𝒲(q_i ⊙ d_{f_i}) = −Σ_{i=0}^3 x_i ⊗ f_i = −τ.

Also gilt 𝒲Θ = −id_L auf L in jeder Charakteristik (in Charakteristik 2 ist −id_L = id_L). Insbesondere gilt L = 𝒲(Θ(L)) ⊆ 𝒲(A ⊙ K₀) und damit dim 𝒲(A ⊙ K₀) ≥ dim L = 20. Bemerkenswerterweise verwendet Satz 2 weder die vierte Gleichung von (N4) noch die Injektivität von ev auf 𝒫₃ (dim P = 20).

**hergeleitet (Beweisprüfung zu (Q4) und k = 2).** Nach Punkt 2 gilt P ⊆ K₀ = P + E(𝒫₂) ⊆ 𝒦. Mit dim 𝒦 = 22 und dim P = 20 (aus Fables Nichtverschwindungsbedingung im Grad ≤ 3) ist dim(𝒦 / P) = 2, also 0 ≤ k = dim(K₀ / P) ≤ 2. Weiter gilt für A = ev(𝒫₁) und P = ev(𝒫₃):

A ⊙ P = ev(𝒫₁) ⊙ ev(𝒫₃) = ev(𝒫₁ · 𝒫₃) = ev(𝒫₄) =: P₄,

weil jedes Monom vom Grad ≤ 4 in drei Variablen ein Produkt eines Monoms vom Grad ≤ 1 mit einem Monom vom Grad ≤ 3 ist. Der Quotient 𝒫₄ / 𝒫₃ ist isomorph zum Raum S₄ der homogenen Polynome vom Grad 4 in drei Variablen und hat Dimension C(4 + 3 − 1, 3 − 1) = C(6, 2) = 15 (entsprechend dim 𝒫₄ − dim 𝒫₃ = C(7, 3) − C(6, 3) = 35 − 20 = 15). Da ev: 𝒫₄ → P₄ surjektiv ist und 𝒫₃ auf P abbildet, induziert ev eine Surjektion 𝒫₄ / 𝒫₃ → P₄ / P, sodass dim(P₄ / P) ≤ 15. Weil P ⊆ 𝒦 = ker 𝒲 gilt, faktorisiert die Einschränkung 𝒲|_{P₄} über P₄ / P, also folgt

dim 𝒲(P₄) ≤ dim(P₄ / P) ≤ 15.

Wähle nun g₁, …, g_k ∈ K₀, deren Klassen modulo P eine Basis von K₀ / P bilden, sodass K₀ = P ⊕ span{g₁, …, g_k}. Mit A = span{q₀, q₁, q₂, q₃} erhält man

A ⊙ K₀ = (A ⊙ P) + span{q₀ ⊙ g_j : 1 ≤ j ≤ k} + span{q_i ⊙ g_j : 1 ≤ i ≤ 3, 1 ≤ j ≤ k}.

Da q₀ = 1 ist, gilt q₀ ⊙ g_j = g_j ∈ K₀ ⊆ 𝒦 = ker 𝒲, also 𝒲(q₀ ⊙ g_j) = 0 für alle j. Anwendung von 𝒲 ergibt daher exakt

𝒲(A ⊙ K₀) = 𝒲(P₄) + span{𝒲(q_i ⊙ g_j) : 1 ≤ i ≤ 3, 1 ≤ j ≤ k}.

Der zweite Summand wird von 3k Vektoren erzeugt, hat also Dimension höchstens 3k. Zusammen mit Satz 2 (dim 𝒲(A ⊙ K₀) ≥ dim L = 20) folgt die Ungleichungskette

20 ≤ dim 𝒲(A ⊙ K₀) ≤ dim 𝒲(P₄) + 3k ≤ 15 + 3k.   (Q4)

Aus 20 ≤ 15 + 3k folgt 3k ≥ 5 und wegen der Ganzzahligkeit von k also k ≥ 2. Zusammen mit k ≤ dim(𝒦 / P) = 2 ergibt sich zwingend k = 2. Folglich gilt K₀ = P + E(𝒫₂) = 𝒦, und die Abbildung f ↦ E(f) mod P hat Rang genau 2. Alle Schlüsse gelten unverändert auch in Charakteristik 2.

**hergeleitet (Kontrolle der unmittelbaren Folgerungen in §3.2).** Auch die in §3.2 direkt aus (Q4) und k = 2 gezogenen Folgerungen (Q4+) und (Qsym) sind rechnerisch konsistent: Mit k = 2 liefert (Q4) sofort 14 ≤ dim 𝒲(P₄) ≤ 15, daraus 34 ≤ dim P₄ ≤ 35, dim((𝒦 ∩ P₄) / P) = dim P₄ − dim 𝒲(P₄) − 20 ≤ 35 − 14 − 20 = 1 sowie 20 ≤ dim 𝒲(A ⊙ 𝒦) ≤ 15 + 6 = 21; da L = ker M ⊆ 𝒲(A ⊙ 𝒦) Dimension 20 hat, folgt rk(M ∘ 𝒲|_{A ⊙ 𝒦}) ≤ 21 − 20 = 1.
