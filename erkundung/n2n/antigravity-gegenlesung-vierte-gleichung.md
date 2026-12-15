Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Grad 2, vierte Gleichung (§4 und §5)

## 0. Rahmen, Lesestand und Gesamturteil

**übernommen (Quelle: Auftrag, Git-Historie auf `main`).** Repository `Justus42/matmul-rank-n2m`. Lesestand: Commit `c294ac58480b57bded08d663b6f4b9cbb174fa16` (Merge von PR #1201, erster Commit auf `main`, der `erkundung/n2n/auftrag-antigravity-gegenlesung-vierte-gleichung.md` und `erkundung/n2n/chatgpt-grad-zwei-vierte-gleichung.md` enthält). Gelesen wurden ausschließlich:

- `erkundung/n2n/chatgpt-grad-zwei-vierte-gleichung.md`, §1 (Zeilen 34–70), §4 (Zeilen 128–177), §5 (Zeilen 178–217) sowie aus §2 (Zeilen 71–99) allein die in §4 verwendete Definition H = J⁻¹ J',
- `erkundung/n2n/antigravity-gegenlesung-grad-zwei.md`, §1 (Zeilen 22–80, reparierte Fassung von (V)).

**hergeleitet (Rahmeneinhaltung).** Nicht gelesen wurden §0, §3 und §6 von `chatgpt-grad-zwei-vierte-gleichung.md`. Es wurde keine Rechnersuche durchgeführt und außer dieser Datei nichts im Repository geändert.

**hergeleitet.** Gesamturteil zur Leitfrage (Tragen die Quotientenidentitäten in §4 und die generische Umwahl in §5?): Ja.

- Punkt 1 (§4: Herleitung von (H4) aus der Hasse-Entwicklung von T(z + t), auch in Charakteristik 2 und bei bewegtem J(z), sowie Folgerung (Sy4)): **trägt.**
- Punkt 2 (§5: Gültigkeit von (Shift) für alle λ, Schluss auf dim(C^(λ) ⊙ Δ^(λ)) = 20 trotz Auswertung von Δ^(λ) mit J(z) statt J(w), sowie Folgerung dim(P ∩ (C^(λ) ⊙ Δ^(λ))) = 18): **trägt.**

---

## 1. Punkt 1 (§4): Hasse-Entwicklung von T(z + t), Gleichung (H4) und Syzygienidentität (Sy4)

**Urteil: trägt.**

**übernommen (Quelle: `chatgpt-grad-zwei-vierte-gleichung.md` §1, §2 für H, §4; `antigravity-gegenlesung-grad-zwei.md` §1).** Für n = 4, m = 10, r = 62 arbeitet man nach eventueller rein transzendenter Erweiterung des Konstantenkörpers K zu einem unendlichen Konstantenkörper K_c über F = K_c(z). Die ursprünglichen Pencils a(z): X → F⁶² und b(z): Y → F⁶² haben Grad ≤ 1 in z mit konstanten Ableitungen ȧ, ḃ und konstantem Ausgabefaktor W: F⁶² → X ⊗ Y. Es gilt die reparierte Veronese-Bedingung (V): alle a_t ≠ 0, ein invertierbarer F-linearer Isomorphismus J(z): Sym² X → Y und Skalare μ_t(z) ∈ F× mit b_t(z)(J(z)(x x')) = μ_t(z) · a_t(z)(x) · a_t(z)(x') für alle x, x' ∈ X sowie injektive kubische Veronese-Auswertung (dim P = 20). Weiter existiert eine bezüglich z konstante Basis (x₀, x₁, x₂, x₃) von X über K_c mit u = a(z)(x₀) ∈ (F×)⁶² und v = b(z)(J(z)(x₀²)) = μ u² ∈ (F×)⁶², es gelten alle vier Gleichungen (N4) für 𝒲 = (id ⊗ ι_Y⁻¹) ∘ W ∘ D_{uv} (wobei ι_Y(f) = J(z)(f^hom)), und es ist dim 𝒦 = 22, P = ev(𝒫₃) ⊆ 𝒦 = ker 𝒲, U = 𝒦 / P von Dimension 2, S_i(f) = c_i b_f + q_i d_f ∈ 𝒦, Γ_i(f) = [c_i d_f] ∈ U, H = J⁻¹ J' und H₂ = J⁻¹ J^{[2]} als Endomorphismen von Sym² X (bzw. dehomogenisiert auf 𝒫₂).

**hergeleitet (Wohldefiniertheit der konstanten Basis über K_c und von T(z) in jeder Charakteristik).** Die Existenz der konstanten Basis (x₀, x₁, x₂, x₃) ∈ K_c⁴ mit a_t(z)(x₀) ≠ 0 für alle t = 1, …, 62 ist korrekt: Da jedes a_t eine nichtverschwindende Linearform über F ist, ist das Produkt Π_{t=1}^{62} a_t(X₀, X₁, X₂, X₃) ein nichtnull Polynom in F[X₀, X₁, X₂, X₃] und kann daher nicht auf dem ganzen Gitter K_c⁴ mit unendlichem K_c ⊂ F verschwinden (Induktion nach der Variablenzahl). Im Quotienten Sym³ X = X^{⊗3} / S₃-Relationen (homogener Grad-3-Teil des Polynomrings über der konstanten Basis (x₀, x₁, x₂, x₃), Dimension 20, ohne Faktoren 1/2 oder 1/6) ist die Abbildung (x, x', x'') ↦ μ(z) ⊙ a(z)(x) ⊙ a(z)(x') ⊙ a(z)(x'') symmetrisch trilinear in jeder Charakteristik, insbesondere in Charakteristik 2 und 3. Sie induziert daher eine wohldefinierte F-lineare Abbildung T(z): Sym³ X → F⁶² mit T(z)(x_i x_j x_k) = μ(z) ⊙ a(z)(x_i) ⊙ a(z)(x_j) ⊙ a(z)(x_k). Auf jedem Basismonom f^hom = x_j x_k ∈ Sym² X liefert (V) komponentenweise

T(z)(x_i f^hom) = μ(z) ⊙ a(z)(x_i) ⊙ a(z)(x_j) ⊙ a(z)(x_k) = a(z)(x_i) ⊙ b(z)(J(z)(f^hom)).

Durch F-Linearität gilt dies für alle f ∈ 𝒫₂. Aus der ersten Gleichung von (B4) folgt W T(z) = 0 als rationale Matrixidentität über F = K_c(z). Mit D_{uv} = diag(u ⊙ v) gilt D_{uv}⁻¹ T(z)(x_i f^hom) = q_i ⊙ b_f, also D_{uv}⁻¹ im T(z) = P (Rang 20 nach kubischer Nichtverschwindung) und D_{uv}⁻¹ ker W = ker 𝒲 = 𝒦.

**hergeleitet (Hasse-Entwicklung über F[[t]] in jeder Charakteristik, einschließlich Charakteristik 2).** Sei t eine formale Unbestimmte über F = K_c(z). Für jede rationale Funktion r(z) = p(z) / q(z) ∈ F mit p, q ∈ K_c[z] und q ≠ 0 gilt q(z + t) = q(z) + t q^{[1]}(z) + … ∈ F[[t]]. Weil q(z) ≠ 0 im Körper F eine Einheit ist, ist q(z + t) im formalen Potenzreihenring F[[t]] invertierbar — ohne Division durch ganze Zahlen und ohne Separabilitätsannahme, also auch in Charakteristik 2. Die Zuordnung r(z) ↦ r(z + t) = r(z) + t r^{[1]}(z) + t² r^{[2]}(z) + … ist ein Ringhomomorphismus F → F[[t]], der alle Konstanten aus K_c festhält; dabei ist r^{[1]}(z) = r'(z) die gewöhnliche formale Ableitung und r^{[2]}(z) der zweite Hasse-Koeffizient (nicht r''/2). Da die Matrizen T(z), J(z), a(z), b(z) bezüglich konstanter K_c-Basen gebildet sind und W konstant über K ⊂ K_c ist, überträgt sich W T(z) = 0 auf W T(z + t) = Σ_{j≥0} t^j W T^{[j]}(z) = 0 in F[[t]]^{40×20}. Koeffizientenvergleich liefert W T^{[j]}(z) = 0 für alle j ≥ 0, also D_{uv}⁻¹ im T^{[j]}(z) ⊆ D_{uv}⁻¹ ker W = 𝒦. Somit sind die F-linearen Quotientenabbildungen σ(p) = [D_{uv}⁻¹ T^{[1]}(z)(p)] und τ(p) = [D_{uv}⁻¹ T^{[2]}(z)(p)] von Sym³ X nach U = 𝒦 / P wohldefiniert.

**hergeleitet (Exakte Nachrechnung von T^{[1]} und (H4) bei beliebig bewegtem J(z)).** Sei i ∈ {0, 1, 2, 3} und sei f^hom ein bezüglich z konstantes Basismonom von Sym² X. Da die ursprünglichen Pencils a(z), b(z) Grad ≤ 1 in z haben und x_i, f^hom konstant sind, brechen die Entwicklungen von a(z + t) und b(z + t) exakt nach dem linearen Term ab:

a(z + t)(x_i) = a(z)(x_i) + t ȧ(x_i),
b(z + t) = b(z) + t ḃ.

Für das beliebig bewegte, invertierbare J(z) lautet die formale Entwicklung

J(z + t)(f^hom) = J(z)(f^hom) + t J'(z)(f^hom) + t² J^{[2]}(z)(f^hom) + O(t³)
                = J(z)(f^hom) + t J(z)(H f^hom) + t² J(z)(H₂ f^hom) + O(t³),

mit H = J⁻¹ J' und H₂ = J⁻¹ J^{[2]} (ohne Annahme J' = 0 oder J^{[2]} = 0). Anwenden von b(z + t) = b(z) + t ḃ ergibt bis zur Ordnung t²:

b(z + t)(J(z + t)(f^hom))
  = b(z)(J f^hom)
  + t [ḃ(J f^hom) + b(z)(J H f^hom)]
  + t² [ḃ(J H f^hom) + b(z)(J H₂ f^hom)] + O(t³).

Komponentenweise Multiplikation ⊙ mit a(z + t)(x_i) = a(z)(x_i) + t ȧ(x_i) liefert die Hasse-Koeffizienten von T(z + t)(x_i f^hom):

- Koeffizient von t¹:
  T^{[1]}(z)(x_i f^hom) = ȧ(x_i) ⊙ b(J f^hom) + a(x_i) ⊙ ḃ(J f^hom) + a(x_i) ⊙ b(J H f^hom).
  Division durch u ⊙ v ergibt wegen a(x_i) ⊘ u = q_i, ȧ(x_i) ⊘ u = c_i, b(J g^hom) ⊘ v = b_g und ḃ(J g^hom) ⊘ v = d_g (für jedes g ∈ 𝒫₂ über F, insbesondere g = Hf):
  D_{uv}⁻¹ T^{[1]}(z)(x_i f^hom) = c_i ⊙ b_f + q_i ⊙ d_f + q_i ⊙ b_{Hf} = S_i(f) + q_i ⊙ b_{Hf}.
  Beide Seiten sind F-linear in f ∈ 𝒫₂ und stimmen auf den 10 konstanten Basismonomen überein, also gelten sie für alle f ∈ 𝒫₂. Da q_i ⊙ b_{Hf} = ev(α(x_i) · Hf) ∈ P liegt, folgt modulo P genau σ(x_i f^hom) = [S_i(f)] für alle f ∈ 𝒫₂ (insbesondere für f = Hg mit beliebigem g ∈ 𝒫₂).

- Koeffizient von t²:
  T^{[2]}(z)(x_i f^hom)
    = ȧ(x_i) ⊙ [ḃ(J f^hom) + b(J H f^hom)]
    + a(x_i) ⊙ [ḃ(J H f^hom) + b(J H₂ f^hom)]
    = ȧ(x_i) ⊙ ḃ(J f^hom) + [ȧ(x_i) ⊙ b(J H f^hom) + a(x_i) ⊙ ḃ(J H f^hom)] + a(x_i) ⊙ b(J H₂ f^hom).
  Division durch u ⊙ v ergibt exakt (H4):
  D_{uv}⁻¹ T^{[2]}(z)(x_i f^hom) = c_i ⊙ d_f + S_i(Hf) + q_i ⊙ b_{H₂ f}.   (H4)

**hergeleitet (F-lineare Fortsetzung und Charakteristikfreiheit).** Beide Seiten von (H4) sind F-linear in f ∈ 𝒫₂ (T^{[2]}(z) ist als Matrix über F definiert und differenziert nicht die Koeffizienten von f) und stimmen auf den konstanten Basismonomen überein, sodass (H4) für alle f ∈ 𝒫₂ gilt — in jeder Charakteristik (einschließlich Charakteristik 2, da nirgends durch 2 geteilt wird) und für jedes bewegte J(z).

**hergeleitet (Folgerung der Quotientenformel und von (Sy4)).** In (H4) liegen alle vier auftretenden Vektoren in 𝒦 = ker 𝒲: die linke Seite nach W T^{[2]} = 0, c_i ⊙ d_f nach der vierten Gleichung von (N4), S_i(Hf) nach den beiden gemischten Gleichungen von (N4) (𝒲(S_i(g)) = x_i ⊗ g − x_i ⊗ g = 0) und q_i ⊙ b_{H₂ f} ∈ P ⊆ 𝒦. Übergang zum Quotienten U = 𝒦 / P eliminiert q_i ⊙ b_{H₂ f} und liefert zusammen mit der F-linear erweiterten t¹-Identität [S_i(Hf)] = σ(x_i H f^hom):

τ(x_i f^hom) = Γ_i(f) + σ(x_i H f^hom),   also   Γ_i(f) = τ(x_i f^hom) − σ(x_i H f^hom).

Für eine beliebige Produktsyzygie ζ = Σ_{i=0}^3 x_i ⊗ f_i^hom ∈ ker M (mit Multiplikation M: X ⊗ Sym² X → Sym³ X, x_i ⊗ f^hom ↦ x_i f^hom) folgt durch Aufsummieren und Linearität von τ und σ:

[Σ_{i=0}^3 c_i ⊙ d_{f_i}] = Σ_{i=0}^3 Γ_i(f_i) = τ(Σ_{i=0}^3 x_i f_i^hom) − σ(Σ_{i=0}^3 x_i H f_i^hom) = τ(M(ζ)) − σ(M(id ⊗ H)ζ).

Wegen M(ζ) = 0 verschwindet τ(M(ζ)) = 0, und es bleibt exakt (Sy4):

[Σ_{i=0}^3 c_i ⊙ d_{f_i}] = −σ(M(id ⊗ H)ζ).   (Sy4)

Auch dies gilt charakteristikfrei, insbesondere in Charakteristik 2 (wo −σ = +σ).

---

## 2. Punkt 2 (§5): Gleichung (Shift), Dimension 20 bei Auswertung mit J(z) statt J(w) und Schnittdimension 18

**Urteil: trägt.**

**übernommen (Quelle: `chatgpt-grad-zwei-vierte-gleichung.md` §1 und §5).** Für einen Skalar λ (in F oder einer Körpererweiterung von F) werden c_i^(λ) = c_i + λ q_i (i = 0, 1, 2, 3) und d_f^(λ) = d_f + λ b_f (f ∈ 𝒫₂) sowie die Unterräume C^(λ) = span{c_i^(λ)} und Δ^(λ) = {d_f^(λ) : f ∈ 𝒫₂} definiert. Weiter wird eine von z unabhängige transzendente Variable w über F = K_c(z) adjungiert und λ = (w − z)⁻¹ gesetzt, sodass F(λ) = F(w) = K_c(z, w) gilt.

**hergeleitet (Prüfung von (Shift) für alle λ).** Ausmultiplizieren des komponentenweisen Produkts liefert für jeden Skalar λ (in F oder jeder Körpererweiterung von F, einschließlich λ = 0, in jeder Charakteristik):

c_i^(λ) ⊙ d_f^(λ) = (c_i + λ q_i) ⊙ (d_f + λ b_f) = c_i ⊙ d_f + λ (c_i ⊙ b_f + q_i ⊙ d_f) + λ² q_i ⊙ b_f = c_i ⊙ d_f + λ S_i(f) + λ² q_i ⊙ b_f.

Alle drei Summanden liegen in 𝒦 = ker 𝒲: c_i ⊙ d_f nach der vierten Gleichung von (N4), S_i(f) nach den beiden gemischten Gleichungen von (N4) (𝒲(S_i(f)) = x_i ⊗ f − x_i ⊗ f = 0) und q_i ⊙ b_f ∈ P ⊆ 𝒦 nach der ersten Gleichung von (N4). Folglich gilt (Shift) für alle λ und in jeder Charakteristik, einschließlich Charakteristik 2. Ebenso gilt (Shift0) für i = 0 modulo P: [c₀^(λ) ⊙ d_f^(λ)] = Γ₀(f) + λ Ē(f), da S₀(f) = E(f) und q₀ ⊙ b_f = b_f ∈ P.

**hergeleitet (Prüfung von (Span2) für transzendentes λ).** Da Ē: 𝒫₂ → U surjektiv auf den 2-dimensionalen Raum U = 𝒦 / P ist, gibt es f₁, f₂ ∈ 𝒫₂, deren Bilder Ē(f₁), Ē(f₂) eine Basis von U bilden. In dieser Basis hat das Paar (Γ₀(f₁) + λ Ē(f₁), Γ₀(f₂) + λ Ē(f₂)) die 2×2-Matrix A₀ + λ I₂ mit A₀ ∈ F^{2×2}, deren Determinante det(A₀ + λ I₂) = λ² + tr(A₀) λ + det(A₀) ∈ F[λ] den Leitkoeffizienten 1 ≠ 0 besitzt (in jeder Charakteristik, auch Charakteristik 2). Für über F transzendentes λ — insbesondere für λ = (w − z)⁻¹ — ist diese Determinante ungleich null in F(λ). Daher ist f ↦ [c₀^(λ) ⊙ d_f^(λ)] surjektiv auf U. Zusammen mit c₀^(λ) ⊙ Δ^(λ) ⊆ C^(λ) ⊙ Δ^(λ) ⊆ 𝒦 (aus (Shift)) folgt über F(w) exakt (Span2):

P + c₀^(λ) ⊙ Δ^(λ) = 𝒦 = P + (C^(λ) ⊙ Δ^(λ)).

**hergeleitet (Prüfung der Identifikation mit der Richtung w und des Wechsels von J(z) auf J(w)).** Da die ursprünglichen Pencils a(z) = a₀ + z ȧ und b(z) = b₀ + z ḃ Grad ≤ 1 in z mit konstanten Koeffizienten a₀, ȧ, b₀, ḃ über K ⊂ K_c haben, gilt für w und λ = (w − z)⁻¹ exakt:

ȧ + λ a(z) = ȧ + (a₀ + z ȧ) / (w − z) = (a₀ + w ȧ) / (w − z) = λ a(w),
ḃ + λ b(z) = ḃ + (b₀ + z ḃ) / (w − z) = (b₀ + w ḃ) / (w − z) = λ b(w).

(In der inneren Richtungsnotation aus §5 entspricht dies exakt p₁ + λ p(z) = (0, 1) + (w − z)⁻¹ (1, z) = λ (1, w) = λ p(w) und v₁ + λ v(z) = (−1, 0)^T + (w − z)⁻¹ (−z, 1)^T = λ (−w, 1)^T = λ v(w), in jeder Charakteristik einschließlich Charakteristik 2.) Nach Division durch die festen, bei z ausgewerteten Normierungsvektoren u = a(z)(x₀) und v = b(z)(J(z)(x₀²)) erhält man für alle i ∈ {0, 1, 2, 3} und alle f ∈ 𝒫₂:

c_i^(λ) = (ȧ(x_i) + λ a(z)(x_i)) ⊘ u = (λ a(w)(x_i)) ⊘ u,
d_f^(λ) = (ḃ(J(z) f^hom) + λ b(z)(J(z) f^hom)) ⊘ v = (λ b(w)(J(z) f^hom)) ⊘ v.

**hergeleitet (Übertragung von (V) und Rang 20 nach w).** Nun betrachtet man den K_c-Algebraisomorphismus Φ: K_c(z) → K_c(w) mit Φ(z) = w. Da die Koeffizienten von a, b und die Basis (x₀, x₁, x₂, x₃) in K_c liegen, bleiben sie unter Φ fest, während J(z) ↦ J(w), μ_t(z) ↦ μ_t(w) und T(z) ↦ T(w) abgebildet werden. Weil Φ ein Körperisomorphismus ist, bleiben alle rationalen Identitäten und Nichtverschwindungen erhalten:

- J(w): Sym² X_{K_c(w)} → Y_{K_c(w)} ist invertierbar (det J(w) = Φ(det J(z)) ≠ 0),
- μ_t(w) = Φ(μ_t(z)) ≠ 0 für alle t,
- (V) gilt bei w: b_t(w)(J(w)(x x')) = μ_t(w) · a_t(w)(x) · a_t(w)(x') für alle x, x' ∈ X_{F(w)},
- T(w): Sym³ X_{F(w)} → F(w)⁶² hat denselben Rang wie T(z), nämlich rk T(w) = rk T(z) = 20 (ein nichtverschwindender 20×20-Minor von T(z) wird unter Φ auf einen nichtverschwindenden 20×20-Minor von T(w) abgebildet, und die Skalarerweiterung K_c(w) ⊂ K_c(z, w) = F(w) erhält den Rang).

**hergeleitet (Unabhängigkeit von J(z) gegenüber J(w) und Dimension 20).** Entscheidend ist nun, weshalb die Weiterverwendung von J(z) statt J(w) in Δ^(λ) unschädlich ist: Sowohl J(z) als auch J(w) sind nach Skalarerweiterung invertierbare F(w)-lineare Isomorphismen Sym² X_{F(w)} → Y_{F(w)}. Daher durchläuft J(z)(f^hom) für f ∈ 𝒫₂(F(w)) exakt denselben Gesamtraum Y_{F(w)} wie J(w)(g^hom) für g ∈ 𝒫₂(F(w)). Ein Wechsel der Parametrisierung von J(z) auf J(w) ändert zwar die einzelne Zuordnung f ↦ d_f^(λ), aber nicht den Unterraum Δ^(λ) selbst:

Δ^(λ) = D_v⁻¹(λ · b(w)(J(z)(Sym² X_{F(w)}))) = D_v⁻¹(λ · b(w)(Y_{F(w)})) = D_v⁻¹(λ · b(w)(J(w)(Sym² X_{F(w)}))).

Da ebenso C^(λ) = D_u⁻¹(λ · a(w)(X_{F(w)})) gilt, folgt für den gesamten Produktspann:

C^(λ) ⊙ Δ^(λ)
  = span_{F(w)}{ (λ² / (u ⊙ v)) ⊙ a(w)(x) ⊙ b(w)(J(w)(x' x'')) : x, x', x'' ∈ X_{F(w)} }
  = D_{λ²/(uv)}(span_{F(w)}{ μ(w) ⊙ a(w)(x) ⊙ a(w)(x') ⊙ a(w)(x'') : x, x', x'' ∈ X_{F(w)} })
  = D_{λ²/(uv)}(im_{F(w)} T(w)).

Weil λ = (w − z)⁻¹ ≠ 0 und u, v ∈ (F×)⁶² ⊂ (F(w)×)⁶² koordinatenweise nichtnull sind, ist der Diagonalfaktor D_{λ²/(uv)}: F(w)⁶² → F(w)⁶² ein F(w)-linearer Isomorphismus. Folglich gilt exakt

dim_{F(w)}(C^(λ) ⊙ Δ^(λ)) = dim_{F(w)}(im_{F(w)} T(w)) = 20.

**hergeleitet (Folgerung der Schnittdimension 18).** Bei der Skalarerweiterung F ⊂ F(w) bleiben dim P = 20 und dim 𝒦 = 22 unverändert. Mit dim(C^(λ) ⊙ Δ^(λ)) = 20 und P + (C^(λ) ⊙ Δ^(λ)) = 𝒦 aus (Span2) ergibt die Dimensionsformel für Unterräume über F(w) unmittelbar

dim(P ∩ (C^(λ) ⊙ Δ^(λ))) = dim P + dim(C^(λ) ⊙ Δ^(λ)) − dim(P + (C^(λ) ⊙ Δ^(λ))) = 20 + 20 − 22 = 18.

Alle Schritte gelten in jeder Charakteristik, einschließlich Charakteristik 2.
