Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der beiden ⟨5,2,5⟩-Restberichte (T und V)

## 0. Urteil

**Bericht T (`erkundung/n2n/chatgpt-525-rest-t.md`): trägt.** Bei keinem der sechs Prüfpunkte aus §5 des Berichts habe ich eine Lücke gefunden. Das gilt auch für (CR), (RK1) und (CF). Die sieben Profilausschlüsse 06, 07, 35, 48, 49, 50 und 64 folgen aus Aussagen, die im Text hergeleitet sind. Dasselbe gilt für den Wegfall von Δ = 1 bei 63 und von c = 1 bei 21 und 63. Die Reduktion von ID 21 auf (INS) braucht keine Ableitung über einer inseparablen Erweiterung. In Charakteristik ≠ 2 fällt ID 21 also ganz.

**Bericht V (`erkundung/n2n/chatgpt-525-rest-v.md`): trägt.** Auch bei den sieben Prüfpunkten aus §5 dieses Berichts habe ich keine Lücke gefunden. (C23) und (CONE) gelten für jeden konstanten Raum, der die eingeschränkten Originalzeilen enthält. Die drei Koeffiziententensoren eines aktiven Index sind in jeder Charakteristik unabhängig. Die rechte Fassung von (CONE=) gilt auch in Charakteristik 2, sogar ohne die gemischte Identität W(AJ) = −I gesondert heranzuziehen (Präzisierung V-P1). Bei ID 75 schließt der Bericht genau die Lücke L1 aus meiner Gegenlesung `opus-gegenlesung-525-werkzeuge.md` §2.4: Den stabilen Zweig schließt (CONE) aus, den nichtstabilen die dort reparierte (G5)-Aussage. ID 76 und 79 fallen.

**hergeleitet.** Nötig waren nur Präzisierungen ohne Folgen für die Schlüsse (§4). Beide Zählprogramme liefen unverändert. Ihre Ausgaben stimmen zeichengleich mit den Textblöcken der Berichte überein. Ein eigenes, unabhängig geschriebenes Zählprogramm ergibt dieselbe Restliste (§3). Sie steht in §5. In Charakteristik ≠ 2 bleiben **neun** Profile, nämlich 10, 52, 63, 71, 75, 78, 80, 81 und 82. In Charakteristik 2 kommt **ID 21** hinzu, also **zehn** Profile. Gezählt nach Zuständen (ID, Δ, γ, η₁, η₂) sind es 24 bzw. 27.

**übernommen (Quelle: Git).** Lesestand: `752652ebeb7362cd9ef817a5c72131653e7d8a9d` (Merge #1290). Das ist der erste Commit auf der First-Parent-Kette von `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-525-rest-tv.md` enthält. Angelegt wurde die Auftragsdatei zusammen mit beiden Berichten im eingemergten Commit `b44f054ea0e4a9b4e8b1094cf205abab0fe38690`. Bis zum Kopf von `main` beim Lesen haben sich die drei Dateien nicht verändert. Gelesen habe ich:
- `CLAUDE.md` (Regeln 3, 5, 6, 9, 11) und die Auftragsdatei;
- beide Berichte vollständig;
- `erkundung/n2n/chatgpt-525-werkzeuge.md` §§0–5, für (B4), (SN), (DS5/SB5), (N5), §3.1 (ROOT5, FR5, SV5, ROOT+, STR5, RK+), (KON-F), (Z3-525), Punktklassen, (CS5), (G5), (PAIR), (PAIR+), (DELTA+), (H-STR), (H6), (W5), (W_c), (PW5), (SHELL5);
- `erkundung/n2n/chatgpt-moonshot-525.md` §§2–5, für (MP3), (S3), (HC), (Kappa);
- `erkundung/n2n/chatgpt-525-r38-sternprofile.md` §1, für die Normalform und die Reichweite von (SN): Sie gilt am generischen inneren Punkt, auch über dem algebraischen Abschluss von F;
- meine eigene Gegenlesung `erkundung/n2n/opus-gegenlesung-525-werkzeuge.md`, insbesondere §2.4 (L1).

Die Eingänge aus 525-Werkzeuge §3, die dort gegengelesen sind, übernehme ich. Die Literatur (Yang, Mirandola–Zémor) habe ich nicht neu gelesen. Kein Lean, kein Fremdmodell. Ein Rechenblock mit Python 3: drei Programme, jeder Lauf unter einer Sekunde. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status. R_K(⟨5,2,5⟩) ≥ 39 beanspruchen weder die Berichte noch diese Lesung.

**Notation.** Wie in den Berichten: F = k(z), k algebraisch abgeschlossen, X = Y = F⁵, a_t = A_t + zC_t, b_t = B_t + zJ_t, Anker v (konstant, generisch), u = a(v), q_x = a(x)/u, A = q_X ∋ 1, B = b(Y), P = AB, 𝒦 = ker Ŵ (Dimension 13), L = P/B (Dimension l), f_x(y) = [q_x b(y)] ∈ L, R_z = span{a_t ⊗ b_t} (Dimension 5 + l), R^c = konstanter Anteil, R^+ = kleinste konstante Hülle.

## 1. Bericht T

### 1.1 Prüfpunkt T1: (PQS) und (PR), auch für bewegte S_y und in Charakteristik 2 (§2.1)

**Erste Lücke: keine.**

**hergeleitet.** S_y ist der Kern von X → L, x ↦ f_x(y). Für 0 ≠ y ∈ N_{x_1} ist f_v = 0 und f_{x_1}(y) = 0. Das Bild ist also span{f_2(y), f_3(y), f_4(y)} = Σ_i f_i(N_{x_1}), weil N_{x_1} eine Gerade ist. Seine Dimension ist δ, also dim S_y = 5 − δ. E_y ist injektiv: Aus E_y x = 0 folgt a(x)b(y) = 0, nach (SN) also x = 0.

**hergeleitet ((PR) nachgerechnet).** Sei s_i(z) eine F-Basis von S_y und E_i = E_y s_i. Ableiten von b(E_i) = μ_y a(s_i) ergibt

ḃ(E_i) + b(E_i′) = μ_y′ a(s_i) + μ_y ȧ(s_i) + μ_y a(s_i′).

Multipliziere mit a(s_j) und wende W an. Der Term W(a(s_j) b(E_i′)) verschwindet nach W(ab) = 0. Wegen μ_y a(s_j) = b(E_j) gilt W(μ_y a(s_i′) a(s_j)) = W(a(s_i′) b(E_j)) = 0. Weiter ist W(a(s_j) ḃ(E_i)) = −s_j ⊗ E_i und W(μ_y ȧ(s_i) a(s_j)) = W(ȧ(s_i) b(E_j)) = s_i ⊗ E_j. Das ergibt (PR), auch für i = j. Benutzt werden nur (B4) als F-bilineare Identitäten und die Leibnizregel d/dz[a_t(s)] = ȧ_t(s) + a_t(s′). Das gilt für rationale s.

**hergeleitet (Injektivität).** Liegt Q_0 im Kern, so ist μ_{y,t} Q_0(a_t) = 0 für jedes t. Ist μ_{y,t} = 0 in F, so auch μ_{y,t}′ = 0. Also ist μ_y′ Q_0(a) = 0. (PR) gibt Σ_{i,j} M_ij s_i ⊗ E_j = 0 mit M = Q_0 + Q_0^T. Da die s_i ⊗ E_j unabhängig sind, folgt M = 0. In Charakteristik 2 bleibt ψ(λ) = Σ Q_ii λ(s_i)² auf S_y^*. Diese Form ist additiv und erfüllt ψ(cλ) = c²ψ(λ). Sie verschwindet auf den Formen a_t|_{S_y} mit μ_{y,t} ≠ 0, und diese spannen S_y^*: Annullieren sie alle ein x ∈ S_y, so ist a(x)b(y) = 0, also x = 0. Daher verschwindet ψ überall, und jedes Q_ii ist null. (PQS4) und der Ausschluss von 06 und 07 (δ = 1, l = 4, dim P = 9) folgen.

**hergeleitet (Reichweite).** Über einer separablen algebraischen Erweiterung F′ von F setzt sich d/dz eindeutig fort. (B4) gilt dort F′-bilinear. (SN) gilt nach Sternprofile §1 über dem algebraischen Abschluss, also auch über F′. Damit trägt (PQS) über F′, wie §3.5 es braucht.

### 1.2 Prüfpunkt T2: (SL5), Sylvester-Schluss und Irreduzibilität (§2.2)

**Erste Lücke: keine.**

**hergeleitet.** Die Identifikation Y ≅ 𝒮 ⊆ V^* ⊗ L ist injektiv wegen D = 0. Der Sterntensor von y ∈ N_x hat das Bild Σ f_i(N_x), also Rang δ = 1. Daher ist er rein, p_x ⊗ d_x mit p_x(x) = 0.

**hergeleitet.** Auswertung an generischem w bildet U_C in C′ ab, denn f_w(Σ c_j y_j) = Σ c_j p_{x_j}(w) d_{x_j}. Wählt man endlich viele x_j mit p_{x_j}(w) ≠ 0, deren d_{x_j} den Raum C′ aufspannen, wird die Abbildung surjektiv. Ihr Kern ist U_C ∩ N_w = N_w. Also dim U_C = c + 1. Derselbe Kernschluss gibt 𝒮 ∩ (V^* ⊗ C′) = U_C.

**hergeleitet (Irreduzibilität).** Die Familie x ↦ N_x ist rational durch Minoren gegeben, auf einer offenen Teilmenge des affinen Raums. Läge jede Kernlinie in einer der Koordinatenhyperebenen {λ_j = 0} einer reinen Basis, so läge die ganze Familie in einer einzigen davon. Dann spannte sie U_C nicht auf. Also gibt es einen Kerntensor p ⊗ d = Σ λ_j p_j ⊗ d_j mit allen λ_j ≠ 0.

**hergeleitet (Sylvester).** In Matrixform ist p ⊗ d = 𝐏 Λ 𝐃^T mit 𝐏 = [p_0, …, p_c] und 𝐃 = [d_0, …, d_c]. Die d_j spannen C′, weil die Auswertung an w von U_C auf C′ surjektiv ist. Also gilt rk 𝐃 = c, und Sylvester gibt 1 ≥ r + c − (c + 1). Damit ist r ≤ 2. Wäre r = 1, so wäre jedes p_x proportional zu einem festen p mit p(x) = 0 für generisches x, also p = 0. Die linke Spannweite von U_C ist intrinsisch, gleich span{p_j} für jede reine Basis. A_0^X ist ihr dreidimensionaler Annulator und enthält v. (W5) mit A′ = A_0 und B′ = b(U_C) gibt c + 3 ≤ 5. Die generischen Quotientensterne Y/U_C → L/C′ sind injektiv: Aus f_x(y) ∈ C′ = f_x(U_C) folgt y ∈ U_C + N_x = U_C.

### 1.3 Prüfpunkt T3: (CR) und der Schritt von (PAIR+) zur konstanten Rechteckrückkehr (§§2.3–2.4)

**Erste Lücke: keine.**

**hergeleitet ((CR)).** Koordinatenweise gilt a_t|_S ⊗ b_t|_U = u_t (b_t ∘ E) als Polynom in z mit Koeffizienten in (S ⊗ U)^*_k. Seien beide eingeschränkten Pencils projektiv bewegt. Ist u_t = A_t(v) + zC_t(v) konstant, so hat die linke Seite den nichtnullen z²-Koeffizienten C_t|_S ⊗ J_t|_U, die rechte Seite höchstens Grad eins. Sonst hat u_t eine Nullstelle z_0 ∈ k. Dort ist die linke Seite a_t(z_0)|_S ⊗ b_t(z_0)|_U ≠ 0, die rechte null. Also ist ein Faktor statisch oder null. Die drei Koeffizienten der Zeile liegen in im E^*. Den gemischten Koeffizienten habe ich in allen sechs Fällen nachgerechnet: links oder rechts statisch, jeweils mit α = 0, β = 0 oder αβ ≠ 0. Er ist immer ein Vielfaches eines Zeilenkoeffizienten, liegt also ebenfalls in im E^*. W(CB) = I auf ker E ⊆ S ⊗ U gibt ker E = 0. Die Voraussetzung v ∈ S wird dabei nicht gebraucht.

**hergeleitet (§2.4).** Hier lag der Schwerpunkt. Die Schritte im Einzelnen:
- (PAIR), (PAIR+), (DELTA+) und (H-STR) mit l^+ ≤ 12 sind Eingänge aus 525-Werkzeuge §3.5, die ich dort gegengelesen habe. Sie geben δ^+ = 1 für T1 bei Δ = 1.
- Für ein generisches konstantes Paar (v, w) ist 𝓛_z ∩ (⟨v, w⟩ ⊗ Y) = (R^c|_{Paar})^⊥ ein über k definierter Raum. Also ist N_w = {y : ∃y′, w ⊗ y − v ⊗ y′ ∈ 𝓛_z} konstant.
- Für konstantes y ∈ N_w ist S_y^+ = {x : ∃y′, x ⊗ y − v ⊗ y′ ∈ 𝓛^+} über k definiert. Es ist S_y^+ ⊆ S_y, und dim S_y^+ = 5 − δ^+ = 4 = dim S_y. Für das generische Paar ist der δ^+-Wert der Konfiguration der generische.
- E_y^+ ist über k definiert und eindeutig, weil M^+(v, −) nach (SN) injektiv ist. Es projiziert auf E_y.
- Konstante generische w liegen in jeder nichtleeren F-Zariski-offenen Menge, denn ein Polynom über F, das auf einer k-offenen Menge verschwindet, ist nach Nennerbeseitigung und Koeffizientenvergleich in z null. Aus demselben Grund spannen die konstanten Kernlinien U_C auf. U_C hat also eine konstante Basis y_1, …, y_{c+1}.
- ∩ S_{y_i} ist der Annulator von span{p_{w_i}} = V_0^*, also A_0^X, und konstant.
- E(x, Σ c_i y_i) = Σ c_i E_{y_i} x ist konstant und erfüllt (CR-id). Die Quelle hat Dimension 3(c + 1) ≥ 6.

Der Schluss benutzt nur dim U_C ≥ 2, also c ≥ 1. Er unterstellt nirgends Konstanz von R_z.

**hergeleitet (§2.5).** Bei γ = 0 ist D^∨ stabil, also dim R^c ≥ dim D^∨ = 3 + l. Ein linearer Funktional, der R^c und die Koeffizienten zweier ergänzender Zeilen annulliert, annulliert jede Originalzeile als F-Kombination. Daher gilt l^+ + 5 ≤ 3(5 + l) − 2(3 + l), also l^+ ≤ l + 4 ≤ 12. Gibt es ein konstantes Paar mit Rang 9, so tragen (PAIR) und (PAIR+) wie in 525-Werkzeuge §3.5, ebenso (DELTA+), (H-STR) mit δ^+ = 1 und §2.4. Die notwendige Bedingung „jede konstante Paarrestriktion von R^c hat Dimension ≤ 8“ stimmt. Ein Ausschluss wird daraus zu Recht nicht gezählt.

### 1.4 Prüfpunkt (RK1) und gemeinsame Zeile (§3.1)

**Erste Lücke: keine.**

**hergeleitet.** Das Rang-eins-Lemma gilt über jedem Körper. Seien u_1 ⊗ φ_1 und u_2 ⊗ φ_2 mit unabhängigen u_i; dann sind φ_1 und φ_2 proportional, sonst hätte die Summe Rang 2. Jedes weitere Glied teilt deren Zeile. Bei q ≥ 2 ist ein gemeinsames Bild ausgeschlossen, weil Σ_x im f_x = L. Im Fall q = 1, e = 1 bilden Kante 23 mit unabhängigen C_2, C_3 auf F² und Kante 24 mit C_2 ≠ 0 auf die dritte Komponente ab. Das gibt t = 3 > q + e = 2. Also gibt es auch dort eine gemeinsame Zeile.

**hergeleitet ((RK1)).** Für x, s ∈ S_y gilt q_x b(E_y s) = q_x q_s b(y) = q_s b(E_y x). Projektion nach Q gibt χ(x)φ(E_y s) = χ(s)φ(E_y x). Ist φ ∘ E_y = 0 oder χ(S_y) = 0, dann liegt jeder Q-Anteil von f_x(E_y s) bei null. Alle q_x b(E_y s) liegen dann in B + q_{x_1}B, einem Raum der Dimension 9. Nach (PQS4) spannen u · q_x b(E_y s) = μ_y a(s) a(x) aber zehn Dimensionen. Ist dim χ(S_y) ≥ 2, erzwingt die Identität φ ∘ E_y = 0.

**hergeleitet (Folgerungen).** Bei q ≥ 3 ist dim χ(S_y) ≥ q − 1 ≥ 2, ein Widerspruch. (Kappa) erzwingt κ = 1 bei 48 (q = 3, e = 0) und bei 49 (q = 3, e = 1). Bei q = 2 gilt ker χ ⊆ S_y für jede generische Kernlinie, also ker χ ⊆ ∩ S_y = A_0^X. Beide Räume haben Dimension 3, sind also gleich. Dann annulliert φ ∘ b^{-1} den Raum A_0 b(U_C), der bei c = 2 gleich B ist. Also ist φ = 0, ein Widerspruch. Das schließt bei ID 35 den Zweig c = 2 aus.

### 1.5 Prüfpunkt T4: (PW5′), (DM5′) und die Schnittgleichheit für E_1 (§§3.2–3.3)

**Erste Lücke: keine.**

**hergeleitet ((PW5′)).** Die beiden Rangabbildungen haben Kerne (E_0 : M) bzw. (M𝒦)^⊥. Ihre Bilder sind unter der gekreuzten Paarung orthogonal, weil ⟨q_1 e, q_2 n⟩ = ⟨q_2 e, q_1 n⟩ (Multiplikationen sind selbstadjungiert). Die gekreuzte Paarung ist auch in Charakteristik 2 perfekt. Zur Schranke z_M ≤ 1 + 2c_*: Der Kern von f_1 ist eine Gerade, deshalb hat das Urbild von E_0/B unter f_1 höchstens 1 + c_* Dimensionen.

**hergeleitet ((DM5′)).** Es gilt d_M = dim D^∨ + dim(A𝒦/M𝒦) mit dim D^∨ = 5 + l − Δ. Θ bildet L ⊕ L ⊕ 0 ⊕ 0 auf MP/P ab. Daher ist AP/MP ein Quotient von L²/π_34(im H). Die zweite Stufe ist ein Quotient von (A/M) ⊗ (𝒦/P). Für r_34: Die Kanten 13 und 23 treffen in π_34 nur Komponente 3, mit Bild I_1 + I_2 der Dimension 4 + κ. Ebenso treffen 14 und 24 nur Komponente 4. Kante 34 liefert modulo (I_1 + I_2)² den gestapelten Rang von (f̄_4, −f̄_3). Diese Bilder spannen L/(I_1 + I_2) der Dimension q − κ.

**hergeleitet (§3.3).** H ist basisfrei die Abbildung Λ²V ⊗ Y → V ⊗ L, e_i ∧ e_j ⊗ y ↦ e_i ⊗ f_{e_j}(y) − e_j ⊗ f_{e_i}(y). Θ faktorisiert ebenfalls über V ⊗ L. Die Aussage V ⊗ C ⊆ im H ist daher basisunabhängig. Sie folgt in der Basis mit x_3, x_4 ∈ A_0^X und gibt C ⊆ E_0/B. Unter d_M ≤ 14 erzwingt (PW5′) für jedes generische Paar c_* = 1, d_M = 14 und z_M = 3. Weiter gilt Z_x ∩ B = b(U_C), wegen der Injektivität auf Y/U_C, und dim Z_x ≤ 3. Für generische Paare ist dim(Z_x ∩ Z_w) = 3, also Z_x = Z_w. Bei festem x und w auf einer offenen Menge gibt Linearität AZ_x ⊆ E_0, also Z_x = E_1. Aus B + E_1 = E_0 (Dimensionen 5 + 3 − 2) folgt E_0/E_1 ≅ Y/U_C. (COMP4), die Schranke 3 − τ, E_2 ≤ 1 und At_0 = Ft_0 habe ich Schritt für Schritt nachgerechnet. Sie stimmen.

### 1.6 Prüfpunkt T5: (SLQ), Korrekturterm und Injektivität von α (§3.4)

**Erste Lücke: keine.**

**hergeleitet.** Es gilt a(x)t_0 = uλ(x)t_0 und Ŵ(t_0) = 0, also W(a(x)t_0) = 0 für alle x. Auf dem Träger von t_0 ist a_t(x) = u_tλ(x). Ableiten für konstantes x gibt ȧ_t(x) = u_t′λ(x) + u_tλ(x)′. Wegen W(ut_0) = 0 folgt W(ȧ(x)t_0) = λ(x)T_0. Ableiten der Rückkehridentität b(Ex) = μa(x) − ℓ(x)t_0, Multiplikation mit a(s) und Anwenden von W ergibt mit W(a(s)t_0′) = −λ(s)T_0:

W(μ′a(x)a(s)) = −s ⊗ Ex − x ⊗ Es − [ℓ(s)λ(x) + ℓ(x)λ(s)]T_0.

Dabei verschwinden W(a(s)b((Ex)′)) und W(a(s)t_0)ℓ(x)′. Beide Seiten sind F-bilinear, die Fortsetzung von konstanten auf alle x, s ist also zulässig (Präzisierung T-P3).

**hergeleitet (α).** Liegt Q_0 im Kern, so gilt (id ⊗ E)(Q_0 + Q_0^T) = −α(Q_0)T_0. Sei α(Q_0) = 0.
- Charakteristik ≠ 2: Die symmetrische Matrix M = Q_0 + Q_0^T liegt in X ⊗ ker E und, nach Symmetrie, in ker E ⊗ X, also in ker E ⊗ ker E. Damit ist Q_0 ein Vielfaches von x_0², mit x_0 ∈ ker E. Es gilt ℓ(x_0) ≠ 0 nach (SN) und λ(x_0) ≠ 0, weil ker E ∩ ker λ = 0. Also ist μa(x_0)² = ℓ(x_0)λ(x_0)ut_0 ≠ 0, und Q_0 = 0.
- Charakteristik 2: M ist alternierend mit Bild in ker E, hat also Rang höchstens 1, und ein alternierender Rang ist gerade. Damit ist M = 0. Die Frobenius-Diagonalquadrik verschwindet auf den Formen a_t mit μ_t ≠ 0, die X^* aufspannen. Also ist sie null.

Der Kern hat damit höchstens Dimension 1. Der Spann der Produkte hat mindestens 14 Dimensionen, mehr als dim P ≤ 13. (CF) folgt aus §3.3 und §3.4 zusammen.

**hergeleitet (Zahlen).** Die Anwendungen von (CF) habe ich nachgerechnet:
- ID 21: q = 1, κ = 1, r_34 ≥ 10, d_M ≤ 14.
- ID 35: q = 2, κ = 1, r_34 ≥ 11, d_M ≤ 14.
- ID 63 bei Δ = 2: q = 4, e = 1, (Kappa) erzwingt κ = 2, r_34 ≥ 13, d_M ≤ 14.

### 1.7 Prüfpunkt T6: ID 21 und (INS) (§3.5)

**Erste Lücke: keine.**

**hergeleitet.** Die gemeinsame Zeile gilt nach §3.1 (q = 1, e = 1). Wäre χ auf A_0^X null, so hätte man wie bei ID 35 den Widerspruch φ = 0, weil A_0 b(U_C) = B bei c = 2. Also gibt es s_* mit χ(s_*) ≠ 0. Dann folgt (Psi) aus (RK1). Die Minoren der 2×3-Familie sF_1 + tF_2 haben Koeffizienten in F. Ihr größter gemeinsamer Teiler ändert sich bei Körpererweiterung nicht. Nach dem Kürzen hat m(s, t) daher keine gemeinsame Nullstelle über F̄. Es gilt d = 2, weil die Kernlinien den dreidimensionalen Raum U_C aufspannen. m(s_0, t_0) liegt an jedem Parameter im Kern, weil die Kernidentität polynomial gilt. Der zugehörige Sterntensor hat Rang 1, also ist dim S = 4 und A_0^X ⊆ S.

**hergeleitet.** Sei p(s_0, t_0) = 0 über einer separablen Erweiterung F′. (PQS) und (RK1) gelten über F′ (§1.1). Mit s_* ∈ S_{y_0} folgt φ(E_{y_0}x) = ψ(y_0)χ(x) = 0, also φ ∘ E_{y_0} = 0, gegen (RK1). Zur Fallunterscheidung von p = αs² + βst + γt²:
- Charakteristik ≠ 2: Es gibt eine Nullstelle in F(√Diskriminante) oder eine rationale.
- Charakteristik 2 mit β ≠ 0: Das Polynom ist separabel.
- Charakteristik 2 mit β = 0 und γ/α ∈ F² ∪ {0, ∞}: Es gibt eine rationale Nullstelle.

Es bleibt genau (INS). In k(z) mit char k = 2 ist z kein Quadrat. d/dz lässt sich nicht nach F(√z) fortsetzen, denn d(w²) = 0 ≠ 1 = dz/dz. Der Bericht beansprucht hier zu Recht nichts.

## 2. Bericht V

### 2.1 Prüfpunkt V1: (C23) für beliebige konstante Oberräume (§2.1)

**Erste Lücke: keine.**

**hergeleitet.** §3.1 von 525-Werkzeuge braucht von R′ nur zwei Dinge: R′ ist über k definiert, und R′ enthält die eingeschränkten Originalzeilen. Der Anker v wird generisch in der Scheibe V gewählt, nicht in X. Dafür nötig sind (SN) für jedes v ≠ 0 (Injektivität von M′(v, −)), C_t(v) ≠ 0 für die endlich vielen aktiven t (C_t|_V ≠ 0, weil g_t ≠ 0) und die Trennung der Pencilebenen. Das alles sind nichtleere offene Bedingungen auf V_k. Die Quotientenspannung kommt aus W(CB) = I, angewandt auf ζ ∈ 𝓛′ ⊆ V ⊗ Y ⊆ X ⊗ Y, mit (C_t ⊗ B_t)(ζ) = (C_t|_V ⊗ B_t)(ζ).

**hergeleitet.**
- p = 2, l′ ≤ 2: (ROOT5) mit dim(R′ ∩ V^* ⊗ D′_*) ≥ r_0 ≥ d gibt 5 − l′ ≤ d ≤ r_0 ≤ l′. Also l′ ≥ 3, ein Widerspruch.
- p = 3, l′ ≤ 4: Es ist dim 𝓛′ ≥ 6 > 5 ≥ d. (STR5) gibt d ≥ 4, (ROOT+) gibt r_0 ≥ 5 > l′. Ein Widerspruch.
- Ist 𝓛′ = 0, ist die Aussage trivial.

### 2.2 Prüfpunkt V2: (CONE), (CONE=) und die rechte Fassung (§2.2)

**Erste Lücke: keine.**

**hergeleitet.** Ein aktiver Index hat beide Pencils projektiv bewegt (525-Werkzeuge §3.1). Also gilt dim S_t = dim T_t = 2. In den Basen (A, C) und (B, J) sind die drei Koeffizienten die Matrizen e_11, e_22 und e_12 + e_21. Sie sind in jeder Charakteristik unabhängig. Z = S_t^⊥ ist konstant mit Dimension p − 2, und R′|_{Z⊗Y} ist ein konstanter Oberraum der dort eingeschränkten Zeilen. Der Kern der Restriktion ist R′ ∩ (S_t ⊗ Y^*) ⊇ U_t. Mit (C23) auf Z folgt (CONE). Bei p = 5 und dim R′ = 13 sind beide Ungleichungen in 13 ≥ 10 + 3 scharf. Das ist (CONE=).

**hergeleitet (rechte Fassung, Charakteristik 2).** Der mittlere Koeffizient A_t ⊗ J_t + C_t ⊗ B_t liegt in R′. Also gilt A_t ⊗ J_t ≡ −C_t ⊗ B_t modulo R′, auch nach jeder Restriktion auf X ⊗ W mit konstantem W ⊆ Y. Die rechten gemischten Klassen sind daher bis aufs Vorzeichen die linken, und rechts-aktiv heißt dasselbe wie links-aktiv. Die rechte Quotientenspannung folgt so schon aus W(CB) = I. Der rechte Wurzelbeweis ist das Spiegelbild des linken, mit Nullstelle z_t von b_t(w) und d_t ↔ p_t. Er benutzt (SN) symmetrisch. Es wird nirgends durch 2 geteilt. Auch R′ ∩ (X^* ⊗ T_t) = U_t stimmt.

### 2.3 Prüfpunkt V3: IDs 75 und 78 und die Reparatur L1 (§2.3)

**Erste Lücke: keine.**

**hergeleitet (75).** Meine Reparatur in `opus-gegenlesung-525-werkzeuge.md` §2.4 lautete: Bei Δ = 1 gilt γ = 0, oder γ = 1 mit stabilem H^∨, und dann ist R_z konstant. Der Bericht schließt den zweiten Fall so aus: Stabiles H^∨ gibt R_z = R^c konstant mit Dimension 11 < 13, gegen (CONE). Das ist genau die fehlende Stelle. Den nichtstabilen Fall übernimmt der Bericht aus meiner Reparatur. Dort gelten die A_*-Zerlegung, RP links und (G5) ohne Nichtkonstanz von R_z. Sie geben g ≥ 2 und l_Z ≥ 5, also l ≥ 7 > 6. Damit fällt bei 75 der Zweig Δ = γ = 1 ganz.

Im Restzweig Δ = 1, γ = 0 gilt dim R^c = 10, weil R_z nichtkonstant ist (sonst Dimension 11 < 13). Weiter ist R^+ = R^c + Koeff(r_t) mit Dimension ≤ 13, nach (CONE) gleich 13. Unabhängigkeit modulo R^c erzwingt Rang zwei bei beiden Pencils. Auf S_t^⊥ gilt Rang 10, und R^c ist dort injektiv. Das folgt aus 13 ≥ 10 + 3 ohne jede Aktivitätsannahme. Der Bericht verzichtet zu Recht auf „aktiv relativ zu R^+“.

**hergeleitet (78).** Stabiles H^∨ gibt Dimension 12 < 13, das ist ausgeschlossen. Im nichtstabilen Fall gilt R_z = R^c + (R_z ∩ S_F ⊗ Y^*) (CS5 bei γ = 1, siehe meine Gegenlesung §2.2). Die Restriktion auf S^⊥ ⊗ Y ist deshalb konstant und hat höchstens 12 − 2 = 10 Dimensionen. Bei dim S = 1 widerspricht das (CONE) mit p = 4. Bei dim S = 2 gilt auf der Dreierscheibe Gleichheit 10. Ein Ausschluss wird nicht beansprucht, und das Programm behält γ ∈ {0, 1}. Das ist richtig.

**hergeleitet (71).** Bei Δ = γ = 2 gibt (SHELL5) R_Z^+ = R_Z auf einer Dreierscheibe. Mit (C23) ist dim R_Z = 10.

### 2.4 Prüfpunkt V4: (STATIC38) (§2.4)

**Erste Lücke: keine.**

**hergeleitet.** Auf einer statischen Klasse gilt a_t = α_t(z)p_I. Nach (F5) ist dann φ = p_I ⊗ ψ mit ψ ∈ span{b_t : t ∈ I}. Daraus folgt d_I ≤ dim B|_I. Wegen H_I^∨ ⊥ B|_I in F^I gilt außerdem |I| ≥ d_I + dim B|_I. Aktive Indizes liegen außerhalb statischer Klassen. Die g_t spannen einen Quotienten der Dimension 25 − 13 = 12. Mit 26 + 12 = 38 werden alle Ungleichungen scharf. Zwei aktive Indizes mit gleicher linker Ebene hätten nach (CONE=) U_t = U_s. Die rechten Kontraktionen von U_t spannen T_t, also wäre T_t = T_s. Dann lägen g_t und g_s im höchstens eindimensionalen Bild von S ⊗ T modulo R_z, gegen die Basiseigenschaft. Zu d_I + d_J ≤ 3: Normierte Punkte verschiedener Klassen sind nicht proportional, denn p(x_0) = 1. Die Dreierscheibe {p_I, p_J}^⊥ verliert d_I + d_J Dimensionen. Zusammen mit (C23) gibt das die Schranke.

### 2.5 Prüfpunkt V5: KNF auf der Dreierscheibe (§2.5)

**Erste Lücke: keine.**

**hergeleitet.** D′_* annulliert jede generische Kernlinie (Beweis von SV5), also auch Y_N. Auf V ⊗ Y_N verschwindet V^* ⊗ D′_*, deshalb surjiziert R′ auf (V ⊗ Y_N)^*. Das Bild liegt in M′(v, Y) + C̃_N, daher 3a ≤ 5 + c_N. Angenommen, die Bilder der beiden Ergänzungssterne auf Y_N bilden eine direkte Summe. Dann ist ker(f_1 + f_2)|_{Y_N} = N_1 ∩ N_2 = 0, gegen die generische Kerndimension 1. Also gilt c_N ≤ 2a − 3, a = 2 und c_N = 1. Bei δ_Z = 1 gibt (STR5) zusammen mit (SV5) d = 3, und (ROOT5) zusammen mit (ROOT+) gibt r_0 = 4. K9 wird nicht übertragen. Das ist richtig so.

### 2.6 Prüfpunkt V6: (C-STAR) und (C-PW) (§§3.1–3.2)

**Erste Lücke: keine.**

**hergeleitet ((C-STAR)).** π_234 bildet die Sternkanten 12, 13 und 14 genau auf I³ ab, weil f_1 bijektiv auf I ist. Die Kanten 23, 24 und 34 liefern modulo I³ genau H_C. Der Projektionsrang ist also exakt 15 + t. In ker Θ (Dimension h + η_1) liegen im H und E_0/B ⊕ 0³. Der zweite Raum liegt im Kern von π_234. Daher gilt dim ker Θ ≥ (15 + t) + c. Sättigung wird nicht gebraucht.

**hergeleitet (t = 3).** Seien C_i′ = v_i ⊗ λ_0 und s_ij = λ_0(u_ij), unabhängig wählbar. H_C(s) ist V_0, angewandt auf die Zeilen der alternierenden 3×3-Matrix σ, mit Komponente i gleich Σ_j σ_ij v_j. Liegt s im Kern, so liegen alle Zeilen von σ in ker V_0, und dieser Raum hat Dimension ≤ 1. Ein nichtnulles alternierendes σ hat aber Rang ≥ 2, auch mit Nulldiagonale in Charakteristik 2. Also ist t = 3. Die Werte κ und t je ID habe ich nachgerechnet:
- 78: κ = 1, t = 3.
- 80: κ = 1, t = 3.
- 81: κ = 1, t = 3.
- 82: κ = 1 und t = 3, oder κ = 2 und t = 5.
- 75: κ = 1, t = 2.
- 71: κ = 0, t = 0.

**hergeleitet ((C-PW)).** Die Herleitung ist dieselbe wie (PW5′) und (DM5′) in T, mit ρ = 5. Weil f_1 injektiv ist, gilt z_M ≤ 2c, also c ≤ d_M − 14. Dazu kommt r_34 ≥ 10 + b_0. Das ergibt c ≤ 2 + q − Δ − b_0. Bei c = 0 ist E_1 = 0, weil f_1 injektiv ist.

**hergeleitet (§3.3).** Die Zerlegung AP = B ⊕ q_1B ⊕ q_1²B bei 71 ist eindeutig. Multiplikation mit q_1² ist auf B injektiv, denn aus a_t²b_t = 0 folgt a_tb_t = 0. Der Koeffizientenvergleich gibt die drei Kommutatorrelationen. Eine gemeinsame Eigenlinie beansprucht der Bericht zu Recht nicht.

### 2.7 Prüfpunkt V7: Restzählung

**Erste Lücke: keine.** Siehe §3. Wegen λ = 0 und η_2 ≤ 5λ gilt η_2 = 0 bei l = 8. Alle offenen γ-Werte bleiben erhalten, außer γ = 1 bei 75. c = 0 gilt in 71, 75, 78, bei 80 mit Δ = 2 und bei 82 mit κ = 2. Ich habe die c-Grenzen der Tabelle in §0 einzeln nachgerechnet. Sie stimmen.

## 3. Zählprogramme und Regelabgleich

**hergeleitet.** Ich habe beide Programme aus den Berichten extrahiert und unverändert mit `python3 -I` ausgeführt. `diff` gegen die Textblöcke der Berichte zeigt keine Unterschiede. Ein drittes Programm habe ich unabhängig geschrieben. Es geht von den 19 Profilen samt Δ-Werten aus der Tabelle in 525-Werkzeuge §0 aus und wendet die Regeln in meiner eigenen Kodierung an: (Kappa) für κ, b_0 und r_34 neu ausgerechnet, η-Aufteilungen mit Kapazität. Es ergibt dieselben verbleibenden Zweige in beiden Charakteristiken. Insgesamt sind das 24 (char ≠ 2) bzw. 27 (char 2) Zustände. Die c-Schranken aus (C-STAR) und (C-PW) entfernen in V **keinen** Zustand. Alle 23 − 16 = 7 entfallenen V-Zustände gehen auf (CONE) und die Reparatur bei 75 zurück.

**hergeleitet. Regel → Aussage (T).**

| Programmregel | Aussage im Text | betroffene IDs | trägt |
|---|---|---|---|
| δ = 1, l = 4 | (PQS4), §2.1 | 06, 07 ganz | ja |
| δ = 1, Δ = 1 | (CR) mit (PAIR+), (DELTA+), (H-STR), §2.4 | 50, 64 ganz; Δ = 1 von 48, 49, 63 | ja |
| δ = 1, κ = 1, q ≥ 3 | (RK1), §3.1 | 48, 49 ganz | ja |
| δ = 1, κ = 1, q = 2, c = 2 | (RK1) mit (SL5), §3.1 | 35, Zweig c = 2 | ja |
| δ = 1, c = 1, q > 0, d_M-Schranke ≤ 14 | (CF) = §3.3 mit (SLQ) | 21, 35, 63 (jeweils c = 1) | ja |
| ID 21, char ≠ 2 | §3.5, Reduktion auf (INS) | 21, Zweig c = 2 | ja |
| γ ≤ 1 bei l = 4, Δ = 2 | (SHELL5), alter Eingang | 10 | ja (Eingang) |

**hergeleitet. Regel → Aussage (V).**

| Programmregel | Aussage im Text | betroffene IDs | trägt |
|---|---|---|---|
| η_2 ≤ 5(8 − l) | Definition von η_2 | Zustandszahl 23 | ja |
| Δ = 0 bei l < 8 | (CONE): R_z konstant ⇒ dim ≥ 13 | 76, 79 ganz; Δ = 0 von 75, 78 | ja |
| 75, Δ = γ = 1 | (CONE) (stabil) und reparierte (G5) (nichtstabil) | 75 | ja |
| t = 3 bei q ≥ 2, κ = 1 | §3.1, alternierender Dreieroperator | 78, 80, 81, 82 | ja |
| c_max = min(C-STAR, C-PW) ≥ 0 | §§3.1–3.2 | keine Zustandsentfernung | ja |

Zu den Gesamtzahlen in §0 von T („zwölf, davon elf in char ≠ 2, ohne neue V-Ausschlüsse“) und in §0 von V („17 der vorher 19“): Jede gilt nur für ihren eigenen Bericht. Zusammen sind es **zehn** bzw. **neun** Profile.

## 4. Präzisierungen

**T-P1 (§2.1, Reichweite von (SN)).** Bei (PQS) über einer separablen Erweiterung F′ (§3.5) wird (SN) über F′ benutzt. Der Bericht sagt nur „gilt auch nach Körpererweiterung“. Die Quelle ist `chatgpt-525-r38-sternprofile.md` §1: (SN) gilt über dem algebraischen Abschluss von F. Dieser Satz sollte als Eingang genannt werden.

**T-P2 (§3.3, „sogar τ ≥ κ“).** Die Nebenbemerkung stimmt, wird aber nicht gebraucht. Begründung: Nach (MP3) gilt Z_i = 0, also liegt d_x in Σ f_i(N_x) ⊆ im f_x. Damit ist C ⊆ I und im g_1 = I/C. Modulo im g_1 sind die g_j die projizierten Sterne auf Y/U_C, und ihr gestapelter Rang ist mindestens κ.

**T-P3 (§3.4, Konstanz von s).** Die Gleichung W(a(s)t_0′) = −λ(s)T_0 wird im Text nur für konstantes s begründet. Vor der F-bilinearen Fortsetzung sollten daher x und s beide konstant sein. Die Formel gilt übrigens auch für rationale s, weil der Zusatzterm a_t(s′) beim Ableiten von a_t(s) = u_tλ(s) wieder unter W verschwindet.

**T-P4 (§2.4, gemeinsamer Hüllenkern).** „Die Hülle hat gemeinsamen Sternkern null, da sie auf den echten Raum surjiziert“: Kurz begründet ist D^+ ⊆ D = 0. Für §2.4 wird der Satz nicht gebraucht.

**V-P1 (§2.2, rechte Fassung von (CONE=)).** Einfacher als über W(AJ) = −I: Wegen A_t ⊗ J_t + C_t ⊗ B_t ∈ R′ sind rechte und linke gemischte Klassen bis aufs Vorzeichen gleich. Damit stimmen rechts- und linksaktive Indizes überein. Rechte Quotientenspannung und rechte Aktivität folgen dann ohne weitere Brent-Identität. Das ist auch in Charakteristik 2 vorzeichenfrei.

**V-P2 (§3.2, C-PW im Programm).** Die Regel `cmax >= 0` entfernt keinen Zustand. Sie wirkt nur als Strukturbedingung (c-Grenze). Das sollte im Text stehen, damit die Zahl 16 nicht dieser Regel zugeschrieben wird.

**V-P3 (§2.4, d_I ≤ 5).** Die Schranke folgt aus d_I ≤ dim B|_I ≤ 5. Der Bericht setzt sie voraus.

**offen.** §2.5 in T (konstante Paare von R^c bei γ = 0) und die Kommutatorrelationen für 71 in V liefern nur notwendige Bedingungen. Sie werden zu Recht nicht gezählt. Einen eigenen T2-Hebel für 10 und 52 gibt es weiterhin nicht.

## 5. Gemeinsame Restliste

**hergeleitet.** Die Liste gilt relativ zu allen Filtern bis einschließlich beider Restberichte. „Jeder Körper“ heißt: Charakteristik beliebig. Die Spalte c ist für T die Dimension des Spanns der Kernbildgeraden aus (SL5) und für V die Konduktordimension dim(P : A) − 5. Beide Größen sind verschieden. Der T-Bericht nennt die zweite c_*.

| ID | Gruppe | (ρ, l, h, δ) | Δ | γ | (η_1, η_2) | Zusatzbedingung | Körperbedingung |
|---:|:---|:---|---:|:---|:---|:---|:---|
| 10 | T2 | (4,4,14,2) | 2 | 0, 1 | (0,0) | κ = 0 | jeder Körper |
| 21 | T1 | (4,5,15,1) | 2 | 0, 1, 2 | (0,0) | c = 2, κ = 1, (INS) | nur char 2 |
| 52 | T2 | (4,7,17,2) | 2 | 0, 1, 2 | (0,0) | κ = 1 | jeder Körper |
| 63 | T1 | (4,8,18,1) | 2 | 0, 1, 2 | (0,0) | c = 2, κ = 2; bei γ = 0 jede konstante Paarrestriktion von R^c mit Dimension ≤ 8 | jeder Körper |
| 71 | V | (5,5,15,0) | 2 | 0, 1, 2 | (0,0) | κ = t = 0, Konduktor c = 0 | jeder Körper |
| 75 | V | (5,6,17,0) | 1 | 0 | (0,0) | κ = 1, t = 2, c = 0, dim R^+ = 13 | jeder Körper |
| 78 | V | (5,7,18,0) | 1 | 0, 1 | (0,0) | κ = 1, t = 3, c = 0; R_z nichtkonstant | jeder Körper |
| 80 | V | (5,8,18,0) | 0 | 0 | (2,0) | κ = 1, t = 3, c ≤ 2, (STATIC38) | jeder Körper |
| 80 | V | (5,8,18,0) | 1 | 0, 1 | (1,0) | κ = 1, t = 3, c ≤ 1 | jeder Körper |
| 80 | V | (5,8,18,0) | 2 | 0, 1, 2 | (0,0) | κ = 1, t = 3, c = 0 | jeder Körper |
| 81 | V | (5,8,19,0) | 0 | 0 | (1,0) | κ = 1, t = 3, c ≤ 2, (STATIC38) | jeder Körper |
| 81 | V | (5,8,19,0) | 1 | 0, 1 | (0,0) | κ = 1, t = 3, c ≤ 1 | jeder Körper |
| 82 | V | (5,8,20,0) | 0 | 0 | (0,0) | (STATIC38); κ = 1, t = 3, c ≤ 2 oder κ = 2, t = 5, c = 0 | jeder Körper |

**hergeleitet.** In Charakteristik ≠ 2 bleiben neun IDs mit 24 Zuständen (ID, Δ, γ, η_1, η_2). In Charakteristik 2 sind es zehn IDs mit 27 Zuständen. Ausgeschlossen relativ zur Liste der 19 sind 06, 07, 35, 48, 49, 50, 64, 76 und 79 über jedem Körper, dazu 21 in Charakteristik ≠ 2.
