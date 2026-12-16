Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Antigravity-Restberichte zu ⟨4,2,8⟩, Länge 50

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-antigravity-rest-4m.md`.

**Lesestand.** Der erste Commit auf `main`, der die Auftragsdatei enthält, ist `f8db69def40595d0142252c205b93a6deceeb069`. An diesem Stand habe ich alle Quellen gelesen, und der Arbeitszweig ist von ihm abgezweigt.

**Gegenstand.**
- `antigravity-rest-4m-m8.md` (im Folgenden **[M8]**)
- `antigravity-rest-4m-m8-rho6.md` (**[R6]**)
- `antigravity-rest-4m-m8-konstant.md` (**[K]**), nur für die Restliste

Die Nummern Nr. 1 bis 9 folgen dem Auftrag an Antigravity. Nr. 3 ist A8-2 Nr. 8, Nr. 4 ist A8-2 Nr. 12, Nr. 5 bis 9 sind A8-2 Nr. 14 bis 18.

**Schon geprüft, hier nur verwiesen:**
- (SPEC-t): `opus-rest-4m-runde2.md` §2, einschließlich Teil (2) für jede Ebene;
- Ausschluss von (7,9,15,0,1) aus [K] §2: `opus-rest-4m-runde3.md` §2.

**Eingänge, nicht neu geprüft:**
- A8-2 (`chatgpt-4m-paket-a8-2.md`) §§3, 5, 6, 7 mit CS-Z, DC, FR8, VAR, VZ, Trägerbilanz, EXT, RP, HH/HR/HROOT, QZ, P7; gegengelesen in `opus-gegenlesung-4m-m8.md`;
- CDIM (A9-1 §4.1; gegengelesen in `opus-gegenlesung-4m-m9.md` §2.1);
- SV und STR aus `chatgpt-4210-gesaettigt.md` §2.3;
- aus meinen eigenen Berichten:
  - SJ und PR (`opus-rest-4m-runde2.md` §3, von Antigravity in [R6] §1 nachgerechnet);
  - X*⊗J₀ ⊆ R^c bei (6,10,15,1,s), q = 5 (ebenda §5.3).

## 0. Gesamturteil

**Urteil: trägt.** In keinem der fünf Prüfpunkte finde ich eine Lücke, die einen behaupteten Ausschluss kippt. Fünf Stellen sind knapper oder ungenauer formuliert, als die Rechnung es verlangt. Ich habe sie ausgeschrieben, und sie halten (§1.3, §2.2, §3.3, §3.4, §4.3). Hinzu kommen Unschärfen in der Darstellung ohne Folgen (§6).

Damit gilt nach meiner Lesung, jeweils relativ zu den Eingängen:

- (5,7,12,1,1) fällt ganz. (5,5,10,0,3) fällt ganz. (7,9,15,0,1) fällt ganz (schon gelesen).
- Bei (6,8,13,0,2), (6,9,14,0,2) und (6,10,15,0,2) fällt γ = 1 ganz.
- Bei allen fünf Profilen mit ρ = 6 fällt q = 6, bei (6,10,15,0,2) auch q = 4.
- Bei (6,10,15,1,0) fällt e = 1. Bei e = 2 gilt ρ⁺ = 8.
- Bei (6,8,13,0,2), q = 5, γ = 0 fällt e = 1; es gilt X*⊗β_S ⊆ R^c.

Zusammen mit meinen eigenen Restberichten bleiben bei m = 8 **sechs Zustände** offen (Tabelle §7): ein konstanter und fünf mit Δ = 1. Daraus folgt nicht R(⟨4,2,8⟩) ≥ 51.

| Prüfpunkt | Gegenstand | Urteil | erste Lücke |
|---|---|---|---|
| 1 | [M8] §1: Lemma 2 (TR8, Q20-hull), Rangvoraussetzung; Lemma 3 (Q-Komm-2) | trägt | keine; lokale VAR-Fassung ausgeschrieben (§1.3) |
| 2 | [M8] §3: Nr. 3 und Nr. 4 | trägt | keine |
| 3 | [M8] §4: q = 6, γ = 1, q = 4 bei Nr. 7, Restlagen | trägt | Begründung von e = 2 bei Nr. 7 unvollständig, repariert (§3.3) |
| 4 | [R6] §2, §3.1, §3.4 | trägt | „δ⁺ ≥ 1“ und die SV-Übertragung knapp, ausgeschrieben (§4.1, §4.3) |
| 5 | Arithmetik, Restlisten | stimmt | zwei veraltete Restlisten-Einträge in [M8] §6 (§5) |

## 1. Prüfpunkt 1: [M8] §1, Lemma 2 und Lemma 3

**Urteil: trägt.**

### 1.1 Lemma 2(a), Ankertransport

**hergeleitet (nachgerechnet).** Der Beweis ist die m = 8-Fassung von A9-2 §5.2. Die Schritte:

1. **Wahl von x₀.** Die Rangbedingung rk F^v_x ≥ ρ ist ein nichtverschwindender Minor, also ein Polynom in x über F = k(z). Ein von null verschiedenes Polynom aus k(z)[x] hat einen Punkt x₀ ∈ k⁴ mit Wert ≠ 0: Man nimmt einen z-Koeffizienten, der nicht null ist. Dasselbe gilt für ∏ a_t(x). Also gibt es ein konstantes x₀ mit rk F^v_{x₀} = ρ und a_t(x₀) ≠ 0 für alle t. Größer als ρ kann der Paarrang nirgends sein, denn ρ ist sein generischer Wert.
2. **Kern.** rk F^{x₀}_v = rk F^v_{x₀} = ρ folgt aus dim p(v,Y) = dim p(x₀,Y) = 8 (SN). Also ist dim ker F^{x₀}_v = 8 − ρ = s, wegen j = 0. Es gilt D(x₀) ⊆ ker F^{x₀}_v und dim D(x₀) ≥ s; die zweite Aussage folgt aus Halbstetigkeit und gilt an jeder Richtung (A8-2 §3.1). Also ist ker F^{x₀}_v = D(x₀).
3. **Bild von D′.** Aus p(x₀,y) = p(v, E^v_{x₀}y) folgt E^v_{x₀}(D′) ⊆ D(x₀). Wegen SN ist die Abbildung injektiv, und C ist konstant.
4. **Zeilengleichung.** Es gilt b_t(E^{x₀}_c u) = b_t(E^v_y u) auf allen Zeilen mit a_t(v) ≠ 0. Diese Zeilen sind auf Y gemeinsam injektiv (SN an v), also gilt die Gleichung in Y.

Division durch a_t(v) kommt nur auf Zeilen mit a_t(v) ≠ 0 vor. Der Schritt gilt also auch, wenn am Scheibenanker v Zeilen verschwinden.

### 1.2 Lemma 2(b), Q20-hull

**hergeleitet (nachgerechnet).**

- **E ist Isomorphismus.** FR8 macht E^{x₀} : X⊗C → Y injektiv. Wegen 4·2 = 8 ist E ein Isomorphismus.
- **Symmetrie.** Es gilt a_t(x)b_t(E_c x′) = a_t(x)a_t(x′)b_t(c)/a_t(x₀); dafür braucht man a_t(x₀) ≠ 0 auf allen Zeilen.
- **Polare Identität.** Ich habe sie aus B4 nachgerechnet:

  W(μ̇_y a(x)a(x′)) = −(x⊗E_y x′ + x′⊗E_y x).

  Man differenziert b(E_y x′) = μ_y a(x′) und setzt W(ȧb) = I und W(aḃ) = −I ein. Der Faktor stimmt; in [K] §2 fehlte er (`opus-rest-4m-runde3.md` §2).
- **Konstante Relation.** Ist eine konstante Relation in (R⁺)^⊥, so liegt sie in ℒ_z für jedes z. Auf bewegten Zeilen ist μ konstant: a_t hat zwei unabhängige Koeffizienten, und b_t∘E_y ist ein linearer Pencil. Auf statischen Zeilen teilt man durch u_t² und differenziert. Danach folgen y_{ij} = 0 für i < j und 2y_{ii} = 0.
- **Charakteristik 2.**
  - In Sym²X wird Σ α_i e_i² zu (Σ √α_i e_i)². Die Zeilenbedingung wird zu γ_t(c₁)a_t(w₁)² + γ_t(c₂)a_t(w₂)² = 0. Weil der Frobenius auf F injektiv ist, sind a_t(w₁) und a_t(w₂) bei γ_t ≠ 0 über k proportional.
  - Daraus folgt (C_t∧A_t)(w₁,w₂) = 0. Ist eines der γ_t(c_i) null, wird das Funktional auf (w₁∧w₂)⊗c₁ ebenfalls null.
  - Statische Zeilen geben auf dem Λ²-Bild null. Die Rechnung dazu: C_t = u̇_t p_t und B_t(E_y x) = β_t(y)p_t(x).
  - WEDGE gilt, weil aus W(CB) = I folgt, dass die C_t⊗B_t den Dualraum jedes Teilraums von X⊗Y aufspannen. Λ²X → X⊗X ist in jeder Charakteristik injektiv.

  Der abhängige Fall w_i = α_i w läuft genauso.

Ergebnis: Sym²X_k⊗C_k → (R⁺)* ist injektiv, also dim R⁺ ≥ 20. Der Beweis stimmt Zeile für Zeile mit A9-2 §5.3 überein und hängt nicht von m ab, außer über „E ist Isomorphismus“; dieser Teil wird für die Schranke nicht gebraucht.

### 1.3 Die Rangvoraussetzung rk F^v_x = ρ

Lemma 2(a) braucht an der Scheibenrichtung v den lokalen Paarrang ρ_v := max_x rk F^v_x = ρ. [M8] beruft sich auf ein „lokales VAR“. A8-2 formuliert VAR mit dem globalen ρ. Ich schreibe die lokale Fassung aus.

**Lemma (lokales VAR), hergeleitet.** Sei v ∈ Z \ 0 konstant, w ∈ Z unabhängig. Dann gilt für jedes x

dim{ r(x,−)|_{N_v} : r ∈ G_z } ≤ ρ_v − q.

**Beweis.** Setze L_v = P̄/p(v,Y). F^v_w : Y → L_v hat Rang q und Kern N_v. In Blockform zu Y = Y′ ⊕ N_v und L_v = im F^v_w ⊕ L′ ist F^v_w = diag(I_q, 0). Für jedes x hat F^v_w + εF^v_x über F(ε) den Rang ≥ q + rk(N₂₂). Das ist der Rang des Schur-Komplements εN₂₂ − ε²N₂₁(I + εN₁₁)^{-1}N₁₂, abgelesen am Leitterm in ε. Dabei ist N₂₂ : N_v → L_v / im F^v_w = P̄/p(Z,Y) der Block y ↦ p(x,y) mod p(Z,Y). Weil G_z genau der Annullator von p(Z,Y) in R_z ist, ist rk N₂₂ = dim{r(x,−)|_{N_v}}. Der Rang von F^v_{w+εx} ist ≤ ρ_v. □

Die Rechnung braucht keine Division durch 2.

**Anwendungen.**

- **Nr. 4 (q = 4, ρ = 5).** Wäre ρ_v = 4, so verschwände G_z auf X⊗N_v. Die Ergänzungszeile a_*⊗b_* liegt in G_z, weil a_* ∈ S. Kontraktion an einem x mit a_*(x) ≠ 0 gibt b_*(z)|_{N_v} = 0. Das widerspricht dem Rang 2 von (B_*, J_*) auf N_v. Also ist ρ_v = 5 = ρ. **trägt.**
- **Nr. 5–7, q = 6.** Es gilt ρ_v ≥ rk F^v_w = 6 = ρ. **trägt.**
- **Nr. 5–7, q = 5.** Wäre ρ_v ≤ 5 für generisches, also für jedes v ∈ Z, so gälte B_z|_{N_v} = 0 für alle v, also B_z ⊆ (N_v+N_w)^⊥ = J₀. Dann ist D(v) = D^c(v) ∩ B_z^⊥ = D^c(v) konstant, mit dim D(v) = 2 nach FR8 und s = 2. Das ist der Fall „p_* = 0 mit konstantem D(v)“ aus A8-2 §7.1. Dort gilt AZ: Zeilen mit a_t|_Z = 0 haben b_t ∈ B_z ⊆ J₀, und die Scheibenrückkehr bleibt in Y₀. QZ verlangt dann 13 ≥ 14. **trägt.**
- **Nr. 5–7, q = 4.** Wäre ρ_v ≤ 5 für alle v, so wäre der VAR-Rang auf N_v höchstens 1. Das Rang-eins-Lemma aus A8-2 §6.1 gilt hier wörtlich, denn bei q = 4 ist Y = N_v ⊕ N_w. Es gibt dim H_v ≤ 2 und dim(B_z|_{N_v}) ≤ 1, also b_* ≤ 2. Bei g ≥ 5 (Nr. 6, 7) ist b_* ≥ ⌈g/2⌉ = 3, ein Widerspruch. Bei g = 4 (Nr. 5) ist b_* = 2 und G_z = S⊗B_z. B_z ist dann konstant: bei γ = 1 nach RP; bei γ = 0, weil dim G^c = 3 > 2 und der Schnitt an zwei Transzendenten sonst höchstens eindimensional ist. Damit wäre R_z konstant, gegen HH. **trägt.**

In allen drei Fällen ist {v : ρ_v = ρ} offen und nicht leer in Z, enthält also konstante Punkte.

### 1.4 Lemma 3 (Q-Komm-2)

**hergeleitet (nachgerechnet).**

- **Q_D surjektiv.** Weil E ein Isomorphismus ist, durchläuft E_c x′ ganz Y. Also gilt Q_D(Sym²X⊗C) = p(X⊗Y) = P̄ mit dim 18, und dim K_Q = 2.
- **Kern von Θ.** Der Koszul-Komplex Λ²X⊗S₁ → X⊗S₂ → S₃ → 0 ist über ℤ exakt, also in jeder Charakteristik. Daher wird ker Θ (dim 80 − 40 = 40) von den Tauschrelationen erzeugt.
- **𝒞 = (id⊗Q_D)(ker Θ).** Jedes Element von Y hat die Form E(M) mit M ∈ X⊗C. Die Erzeuger x⊗p(x′,y) − x′⊗p(x,y) von 𝒞 sind dann genau die Bilder der Tauschrelationen. Also ist dim 𝒞 = 40 − dim(ker Θ ∩ X⊗K_Q).
- **CDIM.** Es gilt dim 𝒞 = 3m + h = 39 ohne Konstanz von R_z. Das ist ein Eingang, gegengelesen in `opus-gegenlesung-4m-m9.md` §2.1. Also ist der Schnitt eindimensional.
- **Syzygie.** Ein Element des Schnitts gibt L₁q₁ + L₂q₂ = 0 in Sym³X⊗C. Sym•X⊗C ist ein freier Modul vom Rang 2 über dem faktoriellen Ring F[T₁,…,T₄]. Daraus folgen L₁, L₂ unabhängig und q₁ = L₂N, q₂ = −L₁N mit N ∈ X⊗C \ 0. Dann ist Q_D(L₂N) = p(L₂, E(N)) = 0 mit E(N) ≠ 0, gegen SN.

Gegenüber A9-2 §7.2, Fall d = 18, fehlt bei m = 8 der äußere Anteil. Dafür erzwingt die Gleichheit dim 𝒞 = 39 die Syzygie, statt sie nur zu beschränken. Das Lemma braucht weder Stabilität noch eine Schranke an e. **trägt.**

## 2. Prüfpunkt 2: [M8] §3, Nr. 3 und Nr. 4

**Urteil: trägt.**

### 2.1 Nr. 3, (5,7,12,1,1)

**hergeleitet.** Aus SPEC-t(1) folgt t = 1: Es gilt 2 ≤ 2t und 12 ≥ 11 + t. Die Restlage aus A8-2 §6.2 ist q = 5, g = 2, b_* = 2 (B_z = J₀).

SPEC-t(2) gilt für jede Ebene (Verweis oben). An der speziellen Ebene W = S_Z gibt es also K ∈ Gr(1, Y*_{F̄}) mit dim(R_{z,F̄} ∩ S_Z⊗K) ≥ 2 = dim(S_Z⊗K). Daraus folgt S_Z⊗K ⊆ G_{z,F̄}, und wegen g = 2 ist G_{z,F̄} = S_Z⊗K. Also ist b_* = 1.

Das widerspricht unmittelbar der Restlage b_* = 2. Den Ausschluss von b_* = 1 rechnet [M8] noch einmal nach, über die konstante Gerade G^c bei γ = 0 und über RP bei γ = 1; er stimmt mit A8-2 §6.2 überein. In meiner Runde 2 hatte ich SPEC-t an speziellen Ebenen nicht benutzt, weil K dort nicht eindeutig ist. Hier ist das unschädlich: Im Fall g = 2t ist K = B_{z,F̄} eindeutig bestimmt. **Nr. 3 fällt.**

### 2.2 Nr. 4, (5,5,10,0,3)

**hergeleitet.** Restlage aus A8-2 §6.3: q = 4, γ = 0, g = 1, e = 2, D^c(v) = N_v, und (B_*, J_*) hat auf N_v den Rang 2.

- **D′.** D′ := N_v ∩ ker B_* ∩ ker J_* hat Dimension ≥ 2. Die konstante Rückkehr E^c gilt auf D′ auch für R_z. Die einzige nichtkonstante Zeile r_* = a_*⊗b_* annulliert x⊗y − v⊗E^c_y x, denn b_*(y) = 0 und a_*(v) = 0 (a_* ∈ S, v ∈ Z = S^⊥). Das steht in [M8] nur implizit; ich habe es ergänzt.
- **Transport.** Es ist j = 8 − 3 − 5 = 0, und die Rangvoraussetzung gilt (§1.3). Lemma 2(a) liefert x₀ und C, Lemma 2(b) dim R⁺ ≥ 20.
- **Widerspruch.** Im stabilen Zweig gilt e ≤ 2 (A8-2 §5.1), also dim R⁺ = 8 + 5 + 2 = 15 < 20.

**Nr. 4 fällt.** Der Weg über einen generischen Anker umgeht genau das AZ-Hindernis, an dem A8-2 §6.3 abgebrochen hatte: Am Anker x₀ verschwindet keine Zeile.

## 3. Prüfpunkt 3: [M8] §4, Nr. 5 bis 9

**Urteil: trägt.** Zur Notation: Nach A8-2 §7.1 ist bei Nr. 5–7 dim S = 2 und S = S_Z.

### 3.1 Ausschluss von q = 6

- **Nr. 5 (g = 2 = 2t).** Wie §2.1: b_* = 1, und B_z ist konstant (G^c ist eine Gerade, bzw. RP). Dann ist R_z konstant, gegen HH. **trägt.**
- **Nr. 6, γ = 0.** VZ gibt ein konstantes D(v) = N_v der Dimension 2, und ρ_v = 6. Lemma 2 gibt dim R⁺ ≥ 20, aber dim R⁺ ≤ 8 + 9 + 2 = 19. **trägt.**
- **Nr. 6, γ = 1.** SPEC-t(2) an W = S gibt G_{z,F̄} ⊆ S⊗K mit dim K = 2, also b_* ≤ 2. RP macht B_z konstant, also ist R⁺ ⊆ R^c + S⊗B_z. Die Hüllenschranke e ≤ 2b_* − g habe ich nachgerechnet: Es gilt R^c ∩ G_z ⊆ R^c ∩ S⊗B_z, also e ≤ 2b_* − g. Hier ist e ≤ 1 und dim R⁺ ≤ 18 < 20. **trägt.** VZ allein gäbe nur b_* ≤ 4 und e ≤ 5; SPEC-t an der speziellen Ebene ist hier nötig.
- **Nr. 7.** VZ und Lemma 2(a) geben x₀ und C, Lemma 3 gibt den Widerspruch. **trägt**, in beiden γ.
- **Nr. 8 und 9 (g = 4 = 2t).** SPEC-t(3) gibt G_z = S_Z⊗B_z mit b_* = 2. Die drei Konstanzfälle:
  - γ = 0: dim G^c = 3 > 2·dim(B_z ∩ B_w);
  - γ = 1, dim S = 2: RP;
  - γ = 1, dim S = 1: G_z = G^c + R_I nach dem modularen Gesetz, denn R_I ⊆ S⊗Y* ⊆ S_Z⊗Y*. Kontraktion an x ∈ S^⊥ \ Z gibt ganz B_z, und das ist die Kontraktion des konstanten G^c.

  **trägt.** Das ist die m = 8-Fassung von A9-2 §6.2.

### 3.2 Ausschluss von γ = 1 (Nr. 5, 6, 7) und von q = 4 (Nr. 7)

**hergeleitet.** Bei γ = 1 ist B_z nach RP konstant, also D(v) konstant mit dim 2 (DC, FR8, s = 2), und die Rückkehr ist konstant. Mit §1.3 ist Lemma 2(a) anwendbar. Ich habe jeden Zweig nachgerechnet; die Schranke ist e ≤ 2b_* − g:

| Nr. | q | g | b_* zulässig | ausgeschlossen durch | dim R⁺ ≤ |
|---|---|---|---|---|---|
| 5 | 5 | 3 | 2, 3 (4 fällt nach A8-2) | Q20-hull | 17 bzw. 19 |
| 5 | 4 | 4 | 3 (2: R_z konstant; 4: A8-2) | Q20-hull | 18 |
| 6 | 5 | 4 | 3 (2: R_z konstant; 4: A8-2) | Q20-hull | 19 |
| 6 | 4 | 5 | 3 (4: A8-2) | Q20-hull | 18 |
| 7 | 5 | 5 | alle | Lemma 3 | — |

**Nr. 7, q = 4.** A8-2 §7.1 lässt nur b_* = 3 mit konstantem B_z übrig. Dann ist G_z ⊆ S_Z⊗B_z mit dim 6 = g, also G_z = S_Z⊗B_z konstant und R_z konstant, gegen HH. **trägt.** Das ist eine reine Dimensionszählung, die A8-2 übersehen hatte.

### 3.3 Die Restlagen bei γ = 0, q ∈ {4,5}

**hergeleitet, mit einer Ergänzung.** Für jedes konstante v ∈ Z mit ρ_v = 6 ist D′(v) := D^c(v) ∩ ker B_* ∩ ker J_* höchstens eindimensional. Grund: Sonst gibt Lemma 2(a) mit Q20-hull (Nr. 5: dim R⁺ ≤ 18; Nr. 6: ≤ 19) bzw. mit Lemma 3 (Nr. 7) einen Widerspruch. Daraus folgt dim D^c(v) = 3 mit Rang 2 von (B_*, J_*) auf D^c(v):

- bei dim D^c(v) = 2 wäre D(v) = D^c(v) = D′(v);
- bei dim D^c(v) = 4 wäre dim D′(v) ≥ 2.

Dabei gilt D^c(v) ⊆ (B^c)^⊥. Das sagt [M8] nicht ausdrücklich; die Begründung: Für r ∈ G^c ist r(v,−) = 0, also r(x,y) = 0 für y ∈ D^c(v).

Bei q = 5 ist D^c(v) = N_v, also B^c|_{N_v} = 0 für generisches v und B^c ⊆ J₀. Die einzelnen Folgerungen:

- **Nr. 5, q = 5.** G^c = S⊗β_S mit β_S ∈ J₀. Die Projektion von G_z modulo S⊗J₀ ist eindimensional, aufgespannt von a_*⊗b̄_*. SPEC-t gibt S⊗β_S ⊆ G_{z,F̄}; also ist β̄_S = 0 und S⊗β_S ⊆ G_z ∩ S⊗J₀ = G^c. Gleiche Dimension 2. **trägt.**
- **Nr. 6, q = 4.** dim(B^c|_{N_v}) ≤ 1. Bei B^c|_{N_v} = 0 wäre B^c = 0, gegen dim G^c = 4. Also ist dim B^c = 2 und G^c = S⊗B^c. Die Produktform B^c = Z*⊗T^c folgt aus dem klassischen Satz: Ein zweidimensionaler Raum von Matrizen mit Rang ≤ 1 hat einen gemeinsamen Zeilen- oder Spaltenraum. Der zweite Fall machte β₁ und β₂ abhängig. **trägt.**
- **Nr. 7, q = 5.** dim G^c = 4 = dim(S⊗J₀), also G^c = S⊗J₀ und b_* = 3.

  **Erste Lücke in Prüfpunkt 3 (Darstellung):** Die Begründung von e = 2 in [M8] („bei e = 1 … b_*(z) statisch modulo J₀, also D(v) konstant“) ist unvollständig. **Reparatur:** Es gilt R^c ∩ (S⊗Y*) = G^c = S⊗J₀. Modulo S⊗J₀ liegen die drei Koeffizienten A_*⊗B̄_*, A_*⊗J̄_* + C_*⊗B̄_* und C_*⊗J̄_* in S⊗Y₀*. Weil A_*, C_* eine Basis von S sind, sind die drei Koeffizienten genau dann unabhängig, wenn B̄_*, J̄_* ∈ Y₀* unabhängig sind; das folgt aus dem Rang 2 auf N_v. Also ist e = 2. Die Aussage stimmt.

„Rang 2 auf jedem N_v“ in [M8] heißt richtig: für jedes v mit ρ_v = 6, insbesondere für generisches v.

### 3.4 Nr. 8 und 9 bei q ∈ {4,5}

[M8] §4, Ansatz 2, behauptet keinen Ausschluss. Er ist durch `opus-rest-4m-runde2.md` §5.3 überholt: q = 4 fällt dort, und bei q = 5 ist K_Π = J₀ für generische Π, also X*⊗J₀ ⊆ R^c. Die Rechnung „dim J(T) = 4, 8 > 5“ in [M8] stimmt, trägt aber nichts.

## 4. Prüfpunkt 4: [R6] §2, §3.1, §3.4

**Urteil: trägt.**

### 4.1 Das Hilfslemma §2 (HROOT, WS, SV, STR auf H = J^⊥)

**hergeleitet (nachgerechnet).**

- **(1).** Aus X*⊗J ⊆ R⁺ folgt ℒ⁺ ⊆ X⊗H. Es gilt dim ℒ⁺ = 32 − (8 + l + e) = 24 − l − e.
- **(2).** Es gilt p⁺(X⊗H) ∩ p⁺(v,Y) = p⁺(v,H): Aus ξ − v⊗y ∈ ℒ⁺ ⊆ X⊗H folgt y ∈ H. Also ist L⁺_H der Sternraum von p⁺_H. Der Beweis von PR liefert dann eine Gleichheit, nicht nur eine Ungleichung: ρ⁺ = r + ρ⁺_H. Mit HR folgt ρ_H ≤ ρ⁺_H ≤ ρ_H + e.
- **(3) HROOT.** Ist d̄_t = 0, so liegt d_t in J. Dann ist C_t⊗d_t ∈ R⁺ und g⁺_t = 0. Also ist d̄_t ≠ 0.
- **(3) WS.** Die Formen p_t⊗d_t annullieren die Rückkehrrelation, also N⁺_x ⊆ T̄. Die direkte Summe v⊗T̄ ⊕ x_i⊗N⁺_{x_i} liegt in p⁺_H^{-1}(p⁺_H(v,H)) ∩ X⊗T̄, und dieser Raum hat Dimension ≤ 8 − r, weil p⁺_H auf X⊗T̄ injektiv ist. Das ergibt 3(8 − r − ρ⁺_H) ≤ d̄.
- **SV, ausgeschrieben.** [R6] sagt nur „exakt wie SV“. Ich habe die Übertragung geprüft. Die Formen d̄_t annullieren D⁺, denn D⁺ ⊆ N⁺_x ⊆ T̄. Ebenso annullieren sie den Kern von f⁺₁ + T f⁺_i über F(T), denn alle p_t(x₁ + T x_i) ≠ 0. Der konstante und der lineare Koeffizient in T zeigen, dass J̄⁺ einen Raum der Dimension j⁺_H + δ⁺_H in U⁺ = H/D⁺ annulliert. Also gilt d̄ ≤ dim U⁺ − j⁺_H − δ⁺_H = ρ⁺_H − δ⁺_H.
- **Dimension und STR.** Es gilt dim ℒ⁺ = 4d̄ − dim(R⁺_H ∩ X*⊗J̄⁺) ≤ 3d̄. Gleichheit ist unmöglich: Die Gruppierung nach Wurzelgeraden aus STR gibt dann dim ℒ⁺ ≤ d̄. Die Gruppierung braucht nur die generische Wahl von v (verschiedene Pencilebenen haben verschiedene Wurzelgeraden), und die ist in [R6] verlangt.

### 4.2 §3.1: (6,8,13,0,2), q = 5, γ = 0

1. **X*⊗β_S ⊆ R^c, hergeleitet.**
   - Die Inzidenz ℐ ⊆ Gr(2,X*_{F̄}) × ℙ(J₀) ist abgeschlossen.
   - SJ liefert Punkte über allen generischen konstanten Π. Diese liegen dicht, weil k unendlich ist. Also ist π₁ surjektiv.
   - Die Faserzählung 4 ≤ 1 + dim Gr(2, L(β)) erzwingt dim L(β₀) = 4.
   - Einschränkung auf S⊗Y*: Es gilt G_{z,F̄} ∩ S⊗J₀ = G^c, denn b_*(z) ∉ J₀. Also ist β₀ ∈ F̄β_S.

   Das ist dieselbe Dichotomie wie BT in `opus-rest-4m-runde3.md` §3.1, hier für dim J₀ = 2 und Geraden. **trägt.**
2. **[A₂, A₃] = 0 auf H/D, hergeleitet.**
   - D ⊆ H, weil ℒ ⊆ X⊗H gilt.
   - f₁|_H hat Rang 5 = dim L_H (Gleichheitsfall von PR) und Kern ⊇ D, mit dim H − 5 = 2 = s. Also ist f₁ : H/D → L_H bijektiv.
   - Der Koszul-Kern liegt in (H/D)³, weil die Projektion auf (Y/H)³ injektiv ist. Also gilt rk = 13 − 3 = 10 und dim ker = 5.
   - Der Kern besteht aus den Tripeln (u, A₂u, A₃u) mit [A₂,A₃]u = 0.

   **trägt.**
3. **e = 2, hergeleitet.** Es gilt R^c_H ∩ S⊗H* = 0 nach dem modularen Gesetz, mit G^c = S⊗β_S ⊆ X*⊗β_S. B̄_*, J̄_* sind in H* = Y*/kβ_S unabhängig. Grund: β_S ∈ J₀ verschwindet auf N_v, und (B_*, J_*)|_{N_v} hat Rang 2 (§3.3). Weil A_*, C_* unabhängig sind, sind die drei Koeffizienten unabhängig. Es folgt dim R⁺ = 15 + 3 = 18 und e = 2. **trägt.** Teil 1 wird dafür nicht gebraucht, nur G^c = S⊗β_S.

### 4.3 §3.4: (6,10,15,1,0), q = 5

**Ansatz 1, hergeleitet.** Eingang ist X*⊗J₀ ⊆ R^c aus meiner Runde 2. Mit r = 2, H = Y₀ und ρ₀ = 4 gilt:

- s⁺ = 0, denn D⁺ ⊆ D = 0: Hüllenrückkehr impliziert Rückkehr, weil ℒ⁺ ⊆ ℒ_z.
- ρ⁺_{Y₀} ≥ 5 aus 3(6 − ρ⁺) ≤ ρ⁺.
- **„δ⁺ ≥ 1“, ausgeschrieben.** Bei ρ⁺_{Y₀} = 5 ist der Kern N von f⁺₁ auf U⁺ = Y₀ eindimensional. Wäre δ⁺ = 0, so annullierten f⁺₂ und f⁺₃ den Raum N. Dann läge N im vollen Hüllenrückkehrkern D⁺ = 0, ein Widerspruch. Also d̄ ≤ 4, 3d̄ ≤ 12 und e ≥ 3.

Bei e = 1 ist ρ⁺ ≤ 5, also fällt e = 1. Bei e = 2 bleibt nur ρ⁺_{Y₀} = 6, also ρ⁺ = 8. Mein Programm (§5) findet bei e = 1 keine zulässige Zeile und bei e = 2 genau

(ρ⁺_{Y₀}, s⁺, δ⁺, d̄) ∈ {(6,0,0,5), (6,0,0,6), (6,0,1,5)}.

**trägt.**

**Folgerung, hergeleitet (neu, klein).** Im stabilen Zweig von (6,10,15,1,0) ist dim S = 2. Bei dim S = 1 wäre der linke Pencil der Ergänzungszeile statisch, und dann gilt e ≤ 1 (A8-2 §5.1). Das fällt nach diesem Ansatz. Bei γ = 1, dim S = 2 und b_* = 3 gilt e ≤ 1; auch das fällt. Es bleibt b_* ≥ 4.

**Ansatz 2 (Koszul-Struktur auf Y₀), hergeleitet (nachgerechnet).**

- **h_{Y₀} = 9.** Die Projektion auf ((X/Fv)⊗(Y/Y₀))³ ist auf (Y/Y₀)³ injektiv; das gilt auch in Charakteristik 2. Also ist h_{Y₀} = 15 − 6 = 9.
- **ker f₁.** ker f₁ ⊆ Y₀, weil f₁ modulo L_{Y₀} auf Y/Y₀ injektiv ist. Also ist N₁ = ker f₁ und δ = dim(B₂(N₁) + B₃(N₁)) = 1.
- **Koszul-Bilanz.** Kos(0,Y₀,Y₀) hat Dimension 2·4 + 1 = 9 = h_{Y₀}. Daraus folgt (A₃f₂ − A₂f₃)(Y₀) ⊆ Fe₀.
- **λ₂, λ₃ unabhängig.** Ein gemeinsamer Kernvektor läge in ⋂ ker f_i = D = 0.
- **Folgerungen.** Es gelten A_i e₀ ∈ Fe₀ und [A₂,A₃](V₄) ⊆ Fe₀.

**Kleine Unschärfe:** „N_x ⊂ W₃ für alle x“ gilt nur für die x, an denen F_x|_{Y₀} den Rang 4 hat, also für generisches x. Die Begründung, warum die Übertragung von [K] §2 scheitert (§3.4.5), ist eine Einschätzung, kein Schluss.

**[R6] §3.5 (nicht beauftragt, nur Arithmetik).** Bei e = 1 ergibt mein Programm genau (5,1,0,5), wie behauptet. Die Klammerbemerkung „B5 auf einem äußeren Vektor ergäbe nur ≥ 25 ≤ 30“ kann ich nicht nachvollziehen. Sie wird nicht benutzt. Die Basiswahl x₃′ = x₃ − cx₂ ist zulässig: (A₃f₂ − A₂f₃) ist in (x₂, x₃) alternierend, ändert sich also nur um die Determinante, und der Koszul-Rang ist unter GL(X/Fv) invariant. Die Richtung x₃″ = x₃′ − μ₃x₁ ist danach speziell, wie [R6] sagt.

## 5. Prüfpunkt 5: Arithmetik und Restlisten

**gerechnet.** Ein kurzes Python-Programm (nur im Arbeitsverzeichnis, nicht im Repo; Kern unten) hat geprüft:

1. j, t (aus l − ρ ≤ 2t, h ≥ 2ρ + δ + t), g(q) = l − q und dim J₀ = 2q − 8 für Nr. 3–9. Alle Werte in [M8] und [R6] stimmen; bei (6,10,15,0,2) ist t ∈ {2,3}.
2. Für Nr. 5–7 alle Paare (q, b_*) mit ⌈g/2⌉ ≤ b_* ≤ 4, die Schranke e ≤ 2b_* − g und dim R⁺ ≤ 8 + l + e. Alle Zahlen in [M8] §4 stimmen (19, 18, 18, 19, 18, 18).
3. HROOT-H in allen drei Lagen, mit der Nebenbedingung „δ⁺ = 0 erzwingt j⁺ = 0“:
   - §3.1 (r = 1, e = 2): ρ⁺_H ∈ {6,7}, d̄ ∈ {5,6,7};
   - §3.4: e = 1 leer, e = 2 wie in §4.3;
   - §3.5 (e = 1): nur (5,1,0,5).
4. Lemma 3: 20 − 18 = 2, 80 − 40 = 40, 24 + 15 = 39, 40 − 39 = 1. Dazu §3.4: 15 − 6 = 9 = 2·4 + 1. Und §3.1: 13 − 3 = 10, 15 − 10 = 5.

```python
def t_range(rho,l,h,d): return [t for t in range(9) if l-rho<=2*t and h>=2*rho+d+t]
def hroot(r,l,e,lo,hi,smax):
    H=8-r; out=[]
    for rp in range(lo,hi+1):
        for sp in range(smax+1):
            jp=H-sp-rp
            if jp<0: continue
            for dp in range(H+1):
                if dp==0 and jp>0: continue
                for db in range(H+1):
                    if 3*(H-rp)<=db<=rp-dp and 24-l-e<3*db: out.append((rp,sp,dp,db))
    return out
```

**Restlisten.**

- [M8] §6 ist in zwei Zeilen überholt:
  - Nr. 1 fällt nach [K] §2.
  - Bei Nr. 5, 8 und 9 fällt q = 4 nach meiner Runde 2.

  [R6] §5 hat beides übernommen und ist richtig.
- [M8] §6 nennt bei Nr. 5 „q ∈ {4,5}“; mit SJ bleibt nur q = 5.
- Der Rest der Tabellen stimmt mit meiner Lesung überein.

## 6. Unschärfen in der Darstellung (keine Lücken)

| Ort | Unschärfe | Folge |
|---|---|---|
| [M8] Lemma 2 | Der Name `TR8` ist in A8-2 §3.1 schon für die Trägerbilanz vergeben. | Verwechslungsgefahr; besser `TRANS8` |
| [M8] §3 Nr. 4 | Dass E^c auf D′ auch für R_z die Rückkehr ist, steht nur implizit. | keine (§2.2) |
| [M8] §4 Vorbemerkung | „lokales VAR“ mit ρ_v statt ρ wird nicht hergeleitet. | keine (§1.3) |
| [M8] §4 Nr. 7 | e = 2 unvollständig begründet; „jedes N_v“ statt „generisches“. | keine (§3.3) |
| [M8] §0 | „Nr. 1 offen“ ist durch [K] überholt. | keine |
| [R6] §2 | SV und STR nur durch Verweis. | keine (§4.1) |
| [R6] §3.4 | „für alle x“ statt „generisches x“. | keine |

## 7. Zustände bei m = 8, die nach meiner Lesung offen bleiben

Einbezogen sind die Antigravity-Berichte und meine eigenen Berichte `opus-rest-4m-runde2.md` und `opus-rest-4m-runde3.md`.

| Nr. | Profil (ρ,l,h,δ,s) | Δ | offen | Struktur |
|---|---|---|---|---|
| 2 | (7,10,16,0,1) | 0 | ganz | R konstant, d ∈ {5,6,7}, n_M = 14, t = 2; WZ: 14 ≤ Σ f(p_i) (Runde 3 §4); Konstant-R-Modell aus [K] §3 (nicht gelesen) |
| 5 | (6,8,13,0,2) | 1 | q = 5, γ = 0 | G^c = S⊗β_S, X*⊗β_S ⊆ R^c; [A₂,A₃] = 0 auf H/D (dim 5); e = 2; D^c(v) = N_v, (B_*,J_*) Rang 2 auf N_v; ρ⁺_H ∈ {6,7} |
| 6 | (6,9,14,0,2) | 1 | q ∈ {4,5}, γ = 0 | dim D^c(v) = 3; q = 4: G^c = S⊗B^c, B^c = Z*⊗T^c; q = 5: B^c ⊆ J₀; t = 2, Teilkern eindimensional |
| 7 | (6,10,15,0,2) | 1 | q = 5, γ = 0 | G^c = S⊗J₀, b_* = 3, e = 2, dim R⁺ = 20, t = 3, D^c(v) = N_v |
| 8 | (6,10,15,1,0) | 1 | q = 5 | X*⊗J₀ ⊆ R^c; e ≠ 1; bei e = 2 (ganz γ = 0) ρ⁺ = 8; γ = 0 ⇒ dim S = 2; γ = 1, dim S = 2 ⇒ b_* ≥ 4; Koszul-Struktur [R6] §3.4 |
| 9 | (6,10,15,1,1) | 1 | q = 5 | X*⊗J₀ ⊆ R^c; bei e = 1: ρ⁺_{Y₀} = 5, d̄ = 5, D⁺ = D; λ₂, λ₃ abhängig |

Nach meiner Lesung geschlossen, relativ zu den Eingängen: Nr. 1 (7,9,15,0,1), Nr. 3 (5,7,12,1,1) und Nr. 4 (5,5,10,0,3).

## Verbrauch

Ein Rechenblock von unter einer Minute (Python-Arithmetik, oben). Keine Subagenten, keine Fremdmodell-Anfragen.

Gelesen:
- `CLAUDE.md` und der Auftrag;
- die drei Antigravity-Berichte, mit Ausnahme des Rests von [K] §2 und von [K] §3;
- meine Berichte `opus-rest-4m-runde2.md`, `opus-rest-4m-runde3.md` und `opus-gegenlesung-4m-m8.md` §§0, 4 und Prüfpunkt 10;
- A8-2 §§2–7, A9-2 §§5, 7 und `chatgpt-4210-gesaettigt.md` §2.3.

`STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.
