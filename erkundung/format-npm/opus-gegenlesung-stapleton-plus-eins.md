Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Stapleton + 1“ für ⟨n,p,m⟩ (Claude Code, Opus 5.5)

## 0. Lesestand und Abgrenzung

- Lesestand: `d2e70971c11513ec07bc262a7d7973d13e0d8031` auf `main`, der erste Commit, der `erkundung/format-npm/auftrag-opus-gegenlesung-stapleton-plus-eins.md` enthält. Der Gegenstand `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` ist dort unverändert enthalten.
- Gelesen: `CLAUDE.md`, der Auftrag, der Bericht vollständig, dazu zum Werkzeugvergleich `erkundung/n2n/chatgpt-moonshot-4210.md` §3 (und §4 zur Einordnung), `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§2–4 und `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §2.
- Bewusst nicht gelesen: `begleitchat-lesenotiz-stapleton-plus-eins.md` und der Literaturwache-Auftrag im selben Ordner. Ich wollte nicht an ein fremdes Urteil gebunden lesen. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht geöffnet. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- Nicht Gegenstand: §9 (F+), die Literaturlage in §1 und Neuheitsfragen. §8 habe ich nur arithmetisch nachgerechnet.
- Ein Rechenblock von unter zehn Minuten, siehe §6. Nichts davon liegt im Repo.

## 1. Gesamturteil

Ich habe jeden Schritt der Kette §3 → §4 → §5 → §6 → §7 nachgerechnet, der für (S+1) gebraucht wird. In den Prüfpunkten 1 bis 5 des Auftrags (= §10, Punkte 1 bis 4 des Berichts) habe ich **keine Lücke gefunden**, die den Schluss bricht. Jede Ungleichung folgt aus den vorher hergeleiteten Aussagen. Die Fallunterscheidungen in §6 und §7 sind vollständig. Eine ganzzahlige Abzählung der Profile bestätigt das (§6 unten). Die Mehrschnitt-Inklusion (5) habe ich an vier Lille-Verfahren nachgerechnet. Sie hielt jedes Mal, auch in Fällen mit j > 0.

Die Annahmen n ≥ 4, p ≥ 3, m ≥ 4 und (p−1)m ≥ n−1 gehen an genau drei Stellen ein: b ≥ d in (1), d ≥ 3 und a ≥ 2 in C ≥ 0 sowie in der Fallliste, und s ≥ 2 in (10).

Was ich gefunden habe, sind Darstellungsmängel: knappe Stellen, an denen ein späterer Prüfer einen Satz ergänzen sollte. Sie stehen je Prüfpunkt als „Präzisierung“ und sind keine Lücken. Dieses Urteil ist eine einzelne Gegenlesung. Es ersetzt keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

## 2. Prüfpunkt 1: (SN), Sternbudget (2), Mittelung

**(SN) nach Körpererweiterung und mit a inneren Richtungen.** Der Schluss trägt.

- Für M ≠ 0 über einer Erweiterung L ⊇ F gibt es eine Zeile P' über L mit P'M ≠ 0. Für den Träger S von β(M) folgt: Die Formen α_t(·P'), t ∈ S, spannen X*_L. Sonst wäre x(P'M) = 0 für ein x ≠ 0.
- Ein maximaler Minor der zugehörigen n×|S|-Matrix ist ein homogenes Polynom vom Grad n in den p Zeilenkoordinaten mit Koeffizienten in K. Er ist an der Stelle P' ungleich null, also nicht das Nullpolynom.
- Dehomogenisieren bei der ersten Koordinate gibt ein Polynom ungleich null in a Variablen. An (z₁,…,z_a) ausgewertet ist es ungleich null, weil die z_i über K algebraisch unabhängig sind. Weil der Minor über K definiert ist, gilt das für jedes L.
- Die Anwendung auf M = Σ v_i y_iᵀ ist zulässig: Die v_i sind linear unabhängig, also ist M ≠ 0 für η ≠ 0.
- Dass jedes α_t(xP₀) als Form in x nicht null ist, folgt ebenso aus der linearen Unabhängigkeit von 1, z₁, …, z_a über K. Damit ist u koordinatenweise ≠ 0 wählbar.

*Präzisierung:* x₀ ist im Allgemeinen nicht konstant wählbar, wenn K endlich ist. Das schadet nicht: (9) wird nur für konstante x, x' angesetzt, und u wird nirgends abgeleitet. Ein Satz dazu im Bericht wäre gut.

**(1).**

- ρ ≥ d: Wähle d Koordinaten, auf die B surjektiv projiziert. Ein x ≠ 0 mit A_x = 0 auf diesen Koordinaten existiert, denn es sind d = n−1 lineare Bedingungen an x ∈ Fⁿ. Dann gilt dim(B + q_x B) ≥ b + d.
- k ≤ ρ + (d−1)δ: Auf U' ist der gemeinsame Kern aller f_i null. Auf N gilt f₁ = 0. Also bettet N in (Σ_{i≥2} f_i(N))^{d−1} ein.
- Dass x₁ nicht in F·x₀ liegt, folgt aus F_{x₀} = 0 und ρ ≥ 3.

**Sternlemma und Mittelung (§4.1).** Der Schluss trägt.

- Zum Basisvektor w mit Index σ(w) = i und einem späteren Index j gehört der Generator G_{w,j}. Er trägt ±w im Block j und f_j(c_w) im Block i, sonst nur Nullen.
- Angenommen, eine Linearkombination mit nicht lauter Nullkoeffizienten verschwindet. Sei j* der in der Ordnung letzte Index, der als zweiter Index mit Koeffizient ≠ 0 vorkommt. Im Block j* tragen dann nur die G_{w,j*} bei: Ein G_{w',j'} mit σ(w') = j* hätte j' später als j* und damit Koeffizient 0. Die w sind verschiedene Basisvektoren, also sind alle Koeffizienten zu j* null. Das ist ein Widerspruch.
- Die Mittelung über die t! Ordnungen gibt im Mittel (t−1)/2 spätere Indizes je Basisvektor. Also erreicht eine Ordnung mindestens (t−1)L/2. Dafür wird nirgends durch eine Körperzahl geteilt, die Aussage gilt in jeder Charakteristik.
- Die Orientierung der Paare (i<j in natürlicher Ordnung gegen die gewählte Ordnung) ändert nur Vorzeichen.

**(2).**

- Das Sternbild hat genau die Dimension (d−1)ρ + δ. Die Projektion auf die Blöcke 2..d hat das Bild I^{d−1}. Auf ihrem Kern (alle c_i ∈ N) liegt im ersten Block Σ f_i(N).
- Sei Π die Projektion auf die Blöcke 2..d modulo I. Dann ist Π∘H die alternierende Augmentation der f̄₂, …, f̄_d. Ihr Summenbild ist (Σ im f_i)/I und hat die Dimension l − ρ = q. Das Lemma gibt rk(ΠH) ≥ (d−2)q/2.
- Der Stern liegt in im H ∩ ker Π. Also ist h ≥ dim(im H ∩ ker Π) + rk(ΠH).
- Für d = 3 ist rk(ΠH) = rk(f̄₂, f̄₃) = t, und q ≤ rk f̄₂ + rk f̄₃ ≤ 2t.

*Präzisierung:* Die Zeile „h ≥ dim(im H ∩ ker Π) + rk(ΠH)“ sollte im Bericht ausdrücklich stehen. Sie ist der eigentliche Additionsschritt.

## 3. Prüfpunkt 2: (5), (6) und B_*

**(5).** Der Schluss trägt.

- Gemischte Brent-Identitäten: Wegen e_iᵀ v_k = δ_{ik} für i ≥ 1 gilt Ŵ(C_{i,v} B_η) = (v e_iᵀ)(Σ_k v_k y_kᵀ) = v ⊗ y_i. Wegen P₀e₀ = 1 gilt Ŵ(q_v D_y) = (vP₀)(e₀yᵀ) = v ⊗ y. Beides gilt für jede der a Richtungen i getrennt. Genau dafür braucht man die a Familien C_{i,·}.
- Damit liegt κ_ν in 𝒦. Weiter gilt Σ_ν (q_{x_ν}/q_v) κ_ν = −Σ_ν q_{x_ν} D_{y_{νi}}, weil Σ q_{x_ν} B_{η_ν} = 0 ist. Das Bild dieses Ausdrucks unter Ŵ ist −ζ_i.
- Aus 𝒦 = q_v𝒦/q_v ⊂ 𝒜𝒦/q_v folgt Ŵ⁻¹(π_i ker M) ⊂ 𝒜𝒦/q_v. Das orthogonale Komplement von 𝒜𝒦/q_v ist q_v D^∨.
- Die zulässigen v bilden eine nichtleere Zariski-offene Menge, und v ↦ q_v d ist linear. Also erzeugen diese v den ganzen Raum 𝒜D^∨ = G.
- G ⊂ 𝒦^⊥ gilt wegen ⟨ad, k⟩ = ⟨d, ak⟩. Ŵ* bildet (X⊗Y)* bijektiv auf 𝒦^⊥ ab, denn W ist surjektiv und diag(u) invertierbar.
- R annulliert jede Projektion π_i ker M. Daraus folgt R^{⊕a} ⊂ (ker M)^⊥ = row M.

**(3), (4), (6).**

- (3): dim 𝒜𝒦 ≤ (b + l) + (dl − h) + n(m + e − l) = b + n(m+e) − h. Dabei benutzt der Schritt 𝒜P/P die d Erzeuger q_{x_1}, …, q_{x_d}. Der Kern enthält im H wegen Kommutativität. Unabhängigkeit von der Wahl der Lifts folgt aus 𝒜B ⊂ P.
- (4): j ≥ dim D^∨ = r − dim 𝒜𝒦 ≥ m − de + h.
- B_* = b + l − aj ist die Kodimension von R^{⊕a} in row M. Es gilt dim row M = rk M = dim P = b + l, weil M auf P surjektiv ist. B_* ≥ 0 folgt aus (5).
- (6) ist dann reine Umformung: am + l ≥ a(m − de + h).

Keine Lücke. Nachrechnung an echten Verfahren in §6.

## 4. Prüfpunkt 3: (7) und (8)

- Für j ≤ n+m−2 = m+d−1 schneiden j Hyperebenen die Segre-Varietät der Dimension n+m−2 in P(X⊗Y) über F̄. Nach dem projektiven Dimensionssatz ist der Schnitt nicht leer, und jede Komponente Z hat Dimension ≥ n+m−2−j.
- Die Abbildung (x, y, t) ↦ x ⊗ y ⊗ t von P(X)×P(Y)×P^{a−1} nach P(X⊗Y⊗F^a) = P(X⊗U) ist die Segre-Einbettung, also eine abgeschlossene Einbettung. Das Bild V von Z×P^{a−1} ist irreduzibel und hat Dimension ≥ n+m+a−3−j.
- Ein (φ₁, …, φ_a) ∈ R^{⊕a} ergibt auf x⊗(t₁y, …, t_a y) den Wert Σ t_i φ_i(x⊗y) = 0.
- Ergänze R^{⊕a} durch B_* Formen zu einer Basis von row M. Eine gemeinsame Nullstelle aller Formen von row M auf V wäre ein Punkt x⊗η mit x ≠ 0, η ≠ 0 in ker M ⊗ F̄, also q_x B_η = 0. Das schließt (SN) über F̄ aus.
- Wieder nach dem Dimensionssatz folgt B_* ≥ dim V + 1. Damit gilt (7). Gebraucht wird nur die Nichtleere des Schnitts, keine generische Gleichheitsannahme. Über F̄ wird nichts abgeleitet.
- Der Zweig j ≥ m+d: Aus B_* ≥ 0 folgt l ≥ a(j − m) ≥ ad.
- (8) folgt durch Einsetzen der unteren Schranke (4) für j in j + B_* = am + l − (a−1)j.

Keine Lücke.

## 5. Prüfpunkt 4: (9), Quadrikeninjektivität, (10), (11)

**(9).** Ich habe die Ableitung für ein festes i mit konstanten x, x' nachgerechnet.

- Es gilt ∂_i B_{E_η x} = B_{(∂_i E_η)x} − D_{π_i E_η x} wegen ∂_i v_k = −δ_{ik} e₀. Außerdem ∂_i A_x = (α_t(x e_iᵀ))_t.
- Nach Multiplikation mit A_{x'} und Anwendung von W verschwindet der B-Term. Es bleiben W(A_{x'} D_y) = x'⊗y und W((∂_i A_x) B_{E_η x'}) = x ⊗ π_i E_η x'. Dabei wird μ_η A_{x'} = B_{E_η x'} benutzt.
- Damit gilt (9). Bilinearität erweitert die Gleichung auf alle x, x' ∈ X. Abgeleitet wird nur in F = K(z₁, …, z_a) mit der K-linearen Derivation ∂_i. Das ist in jeder Charakteristik zulässig.

**Gewichtete Quadrikeninjektivität.**

- Für Q = Σ_{j≤k} T_{jk} x_j x_k und S = T + Tᵀ ergibt (9) die Gleichung Σ_{j,k} S_{jk} x_j ⊗ π_i E x_k = 0 für jedes i. Zusammengenommen gilt Σ_k S_{jk} E x_k = 0 für jedes j.
- Weil E injektiv ist, folgt S = 0. In Charakteristik ≠ 2 folgt daraus T = 0.
- In Charakteristik 2 bleibt Σ T_{jj} x_j². Diese Form ist auf X* additiv und quadratisch homogen. Sie verschwindet auf den aktiven Formen, und diese spannen X*, weil x ↦ μ_η A_x = B_{E_η x} injektiv ist. Also verschwindet sie überall, und es folgt T_{jj} = 0.

**§5.2 und (10).**

- Durch Kreuzmultiplizieren erhält man μ_η(A_{x₁}A_{x₂'} − A_{x₂}A_{x₁'}) = 0. Die Injektivität liefert x₁x₂' = x₂x₁' in Sym X.
- Sym X ist faktoriell. Aus der linearen Unabhängigkeit von x₁ und x₂ folgt x_j' = λx_j für beide j mit demselben λ ≠ 0. Dann ist B_{η−λη'} A_{x₁} = 0, und (SN) gibt η = λη'.
- Die Verkürzung auf s−2 Koordinaten trägt. 𝒜B(D_R) projiziert surjektiv, weil B(D_R) darin liegt und 1 ∈ 𝒜 ist. 𝒜B(D') liegt im Projektionskern und ist gleich B(E_η X + E_{η'} X), hat also Dimension ≥ 2n−1.
- Für s = 2 ist die Koordinatenmenge leer. Dieser Fall ist eingeschlossen.

**Gleichheitsfall und (11).**

- Bei k = 2d−1 ist 𝒜B(D_R) = B. Wegen E_η x₀ = η ist dann U = D_R + Σ_{i,η} E_η x_i. Daraus folgt der gemeinsame Spann der G_i.
- (11) folgt aus F_i(E_η x_j) = q_{x_i} q_{x_j} B_η mod B.

Keine Lücke.

## 6. Prüfpunkt 5: §6 und §7

**§6, die ganzzahlige Reduktion.**

- C = a(d−2)/2 − 1 ≥ 0 für d ≥ 3 und a ≥ 2. Mit l = ρ + q gilt (12). Aus ρ ≥ d folgt e ≥ d − 1 − 1/a, also e = d−1. Das gilt auch für negative e, eine minimale Länge wird nicht gebraucht.
- Es gilt a(d−1) − 1 − d = (a−1)(d−1) − 2. Das ist > 0 genau außerhalb von (d, a) = (3, 2). Dort erzwingt (12) ρ = d und dann (13).
- Der q-Koeffizient 1 − (a−1)(d−2)/2 ist ≤ 0 genau für (a−1)(d−2) ≥ 2, also außerhalb von (3, 2).
- Für C(a−1) ≤ 1 mit d ≥ 3, a ≥ 2, (d, a) ≠ (3, 2) habe ich die Liste nachgerechnet. (4, 2) und (3, 3) ergeben je 1. (5, 2), (4, 3), (3, 4) ergeben 2, 4, 3. Größere Werte wachsen monoton.
- In beiden Restfällen folgt δ = 0, k ≤ d, s ≥ am − d ≥ 2 und damit ein Widerspruch zu (10).

**Rechnung:** Ich habe alle ganzzahligen Profile (e, ρ, δ, l, h, j, k, t) abgezählt, die (1), (2), (4), (6), (7), (8) und (10) erfüllen. Die Grenzen dabei: l ≤ m + e, denn P ⊂ 𝒦. Für d = 3 zusätzlich (S_t), q ≤ 2t und t ≤ ρ − 1 bei δ ≥ 1. Abgezählt wurde für n = 4..7, p = 3..6, m = 4..8 mit (p−1)m ≥ n−1.

- Profile bleiben nur bei n = 4, p = 3 übrig.
- Es sind genau (e, ρ, δ, q, k, t) = (2, 3, 1, 3, 5, 2) und (2, 3, 1, 4, 5, 2). Für m = 4 bleibt nur q = 3, weil l ≤ 6 ist.
- Das stimmt mit (14) und §7.2 überein. Die Fälle q = 3 und q = 4 schließt §7 strukturell aus, nicht durch Zählen.

**§7.**

- (12) mit C = 0 gibt 3ρ + 2δ ≤ 12. Mit (1), s ≥ 3 und (10) folgt (14).
- Büschel:
  - f₁ + z·f ist F_x für x = x₁ + z(λx₂ + μx₃). Weil ρ das Maximum über alle x ∈ X ist, hat jede solche Kombination Rang ≤ 3.
  - Die Entwicklung (1 + zA)⁻¹ = 1 − zA + z²A² − … gibt bei z³ den Koeffizienten C_f A_f B_f.
  - (B₂, B₃): N → T² ist injektiv und dim N = 2, also ist die Abbildung bijektiv. Damit sind die beiden Funktionale unabhängig, und jedes B_f ≠ 0 hat Bild T. Es folgt C_f(T) = 0 für alle f.
  - Wegen D_f = 0 ist f̄_i = [C_i 0]. Also gilt t = rk(C₂; C₃) ≤ 2 und q ≤ 2t.
- §7.2: 2(7 + t) ≤ 15 + q zusammen mit q ≤ 2t gibt t = ⌈q/2⌉. Im Zweig j ≤ m+3 muss ⌊q/2⌋ ≥ 2 sein. Es bleiben q ∈ {3, 4} mit t = 2.
- §7.3 (q = 4): Beide C_i haben Rang 2, die Bilder sind disjunkt, und ker f̄₂ = ker f̄₃ = T ⊕ N = M₀.
  - Aus (11) mit i = 1 modulo I folgt G₁ ⊂ M₀.
  - Aus f̄₂G₃ = f̄₃G₂ und den disjunkten Bildern folgen G₂, G₃ ⊂ M₀.
  - Das ergibt dim ≤ 3 < 5, ein Widerspruch.
- §7.4 (q = 3):
  - Ein linearer Raum von Matrizen vom Rang ≤ 1 hat eine gemeinsame Bildgerade oder einen gemeinsamen Kern der Kodimension 1. Der erste Fall gibt q ≤ 1, der zweite t ≤ 1. Also hat das generische C_f Rang 2, und sein Kern ist T.
  - **Dritter Schur-Koeffizient:** Aus C_f A_f B_f = 0 und im B_f = T folgt A_f T ⊂ ker C_f = T auf einer nichtleeren offenen Menge von (λ, μ). Die Bedingung A_f T ⊂ T ist linear in (λ, μ). Sie gilt also für alle (λ, μ), insbesondere für A₂ und A₃.
  - Daraus folgt f_i(M₀) ⊂ T und f₁⁻¹(T) = M₀. Mit G₁ ⊂ M₀ und f₁G_i = f_iG₁ ⊂ T folgt G_i ⊂ M₀ für alle i. Das ist ein Widerspruch zum Spann der Dimension 5.

*Präzisierungen:*
- In §7.3 steht „C₂G₃ = C₃G₂“. Gemeint ist f̄₂G₃ = f̄₃G₂, also die Fortsetzung durch null auf N. So steht es dort auch.
- In §7.4 sollte der Rang-eins-Schluss ausdrücklich den Fall abdecken, dass C₂ oder C₃ null ist oder beide proportional sind. Dieser Fall ist trivial, weil er q ≤ 2 bzw. t ≤ 1 gäbe.

Keine Lücke.

## 7. Rechnung (Rechenblock, unter zehn Minuten)

Ich habe Verfahren aus dem Lille-Katalog für ⟨3,4,4;38⟩, ⟨3,4,5;47⟩ und ⟨4,4,4;48⟩ in jeder zyklischen Orientierung genommen. Je Verfahren habe ich zuerst die Trilinearform Tr(ABC) bestätigt. Gerechnet wurde über F_P mit P = 2³¹−1 und zufälligen Werten für z₁, …, z_a als Ersatz für die transzendenten Variablen. Berechnet wurden 𝒦, P, l, ρ, h, 𝒜𝒦, D^∨, G, j, R und row M.

- Ergebnisse:
  - ⟨4,3,4⟩: j = 4, B_* = 14.
  - ⟨5,3,4⟩: j = 3.
  - ⟨4,4,4⟩: j = 8, B_* = 8.
  - ⟨3,4,4⟩: j = 2.
  - ⟨3,4,5⟩: j = 1.
- (5) gilt in allen acht Fällen: Jedes φ ∈ R, in jeden der a Slots gesetzt, liegt in row M.
- (3), (4), (6), (7) bzw. l ≥ ad und ρ ≥ d gelten ebenfalls.
- Die Verfahren liegen weit über der Schranke. Die Rechnung prüft also die Identitäten, nicht den Gleichheitsfall.
- (9) habe ich nur von Hand nachgerechnet.

Die Lille-Dateien und die Skripte liegen nur im Scratchpad der Sitzung.

## 8. Nebenbefunde

- §8: Alle Tabellenwerte habe ich nachgerechnet. Für 454 und 565 ist die Orientierung ⟨4,4,5⟩ bzw. ⟨5,5,6⟩ die günstige. ⟨5,4,4⟩ gäbe nur 36. Die Folgerungen in §0 für ⟨n,3,m⟩ und ⟨n,n,m⟩ (also NMN) erfüllen die Voraussetzungen.
- Empfehlung für eine spätere Prüfung nach Abschnitt 5: Die Kette ist kurz und in sich geschlossen. Sie eignet sich für eine Lean-Fassung in drei Teilen:
  - lineare Algebra: (1), (2), (3)–(6) und das Sternlemma;
  - die geometrische Aussage (7), die den projektiven Dimensionssatz braucht und in Mathlib vermutlich die größte Hürde ist;
  - Rückkehr und Quadriken: (9), (10) und §7.
