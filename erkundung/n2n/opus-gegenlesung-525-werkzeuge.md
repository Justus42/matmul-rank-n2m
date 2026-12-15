Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „⟨5,2,5⟩ bei Länge 38: Dualspalt, konstante Hüllen und Produktwachstum“

## 0. Urteil

**Urteil: trägt.** In `erkundung/n2n/chatgpt-525-werkzeuge.md` habe ich keine Lücke gefunden, die einen der 28 Profilausschlüsse kippt. Die Restliste der 19 Profile und die beiden Bilanztabellen in §0 des Berichts stimmen. Ich habe sie aus den Profilintervallen unabhängig neu abgeleitet (§5 unten). Jede Ausschlussregel des Programms entspricht einer Aussage, die im Text hergeleitet ist. Die Herleitungen habe ich Schritt für Schritt nachgerechnet. Sie gelten über jedem Körper und brauchen nirgends eine Division durch 2.

**hergeleitet.** Gefunden habe ich eine Lücke in einer Nebenaussage. Sie betrifft keinen Ausschluss:
- **L1 (§3.4, ID 75):** Der Satz „bei V mit l = 6, Δ = 1 fällt der Unterfall γ = 1 (ID 75)“ ist nur für **nichtkonstantes** R_z hergeleitet. Der Fall „R_z konstant, Δ = γ = 1, H^∨ stabil“ bleibt offen. Reparatur in §2.4. Die Verzweigungsbedingung für ID 75 bei Δ = 1 lautet dann: γ = 0, oder γ = 1 mit H^∨ stabil (und damit R_z konstant). ID 75 bleibt in der Restliste, wie im Bericht. Die Zählung 28/19 ändert sich nicht.

Dazu kommen drei Präzisierungen ohne Folgen für die Schlüsse (§6).

**hergeleitet.** Für die Zählung tragen nur vier Regeln. 15 der 28 Ausschlüsse hängen allein an §3.3 mit (KON-F), nämlich alle T-Profile mit Schlupf υ = 0. Elf hängen zusätzlich an den Dualspalt-eins-Schlüssen aus §§3.4–3.6. Zwei hängen am V-Filter in §2.3. (BLOCK5), (SHELL5), (W5) und §4 liefern nur Verzweigungsbedingungen bzw. den Ausschluss des abstrakten Modells (Ex). In die Zählung gehen sie nicht ein.

**übernommen (Quelle: Git).** Lesestand: `66140beed5d49a68f95030e8590d5709e0000337` („Ablage 525 und Laenge 63, Auftrag Gegenlesung“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-525-werkzeuge.md` enthält. Er hat diese Datei und den Bericht zusammen angelegt. Bis zum heutigen Kopf von `main` (`957f692`, Merge #1284) hat sich der Bericht nicht verändert. Gelesen habe ich:
- `CLAUDE.md` und die Auftragsdatei;
- `erkundung/n2n/chatgpt-525-werkzeuge.md`, vollständig;
- `erkundung/n2n/chatgpt-525-r38-sternprofile.md` §§1–3, für die Normalform, die 82 Profile und die IDs;
- `erkundung/n2n/chatgpt-moonshot-525.md` §§2–6, für (S3), (HC), (Kappa), (Tann) und (Ex);
- `erkundung/n2n/chatgpt-4210-gesaettigt.md` §2, für (ROOT), (FR), (SV), (DIM) und (STR) in der 4210-Fassung;
- `erkundung/n2n/chatgpt-4210-schlupf-eins.md` §§3.1–3.4, für die Dualklassifikation, (CS), (VAR), (Z3) und (FR-lokal);
- `erkundung/n2n/opus-kette-4210-63.md` §§0–1, `erkundung/n2n/opus-gegenlesung-4210-rest6.md` §0 (als Formvorlage).

Den Kneser-Satz von Mirandola–Zémor habe ich nicht neu gelesen. Ich übernehme ihn wie in den 4210-Gegenlesungen. Er wird nur in §5 des Berichts (BLOCK5) gebraucht, und der Ausschluss bei Δ = γ = 2 hängt nicht an ihm (§4.2 unten).

Kein Lean, kein Fremdmodell. Ein Rechenblock mit Python 3, zwei Läufe unter einer Sekunde. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status. R_K(⟨5,2,5⟩) ≥ 39 wird weder vom Bericht noch hier behauptet.

**Notation.** Wie im Bericht: F = k(z) mit algebraisch abgeschlossenem k, X = Y = F⁵, q_x = a(x)/u, A = q_X ∋ 1, B = b(Y), P = AB, 𝒦 = ker Ŵ (dim 13), L = P/B (dim l), R_z = span{a_t(z) ⊗ b_t(z)} (dim 5 + l), H^∨ = row(MŴ), D^∨ = (A𝒦)^⊥, Δ = dim H^∨ − dim D^∨, γ = dim AD^∨ − dim D^∨. R^c ist der konstante gemeinsame Anteil von R_z, R^+ seine kleinste konstante Hülle.

## 1. Prüfpunkt 1: Wurzelargument auf konstanter Scheibe (§§3.1–3.2)

**Erste Lücke: keine.**

### 1.1 Spann der g_t und aktive Indizes

**hergeleitet.** (B4) mit der Kodierung p = (1, z), v = (−z, 1)ᵀ nachgerechnet: (xp)(vyᵀ) = 0, ȧb ergibt xyᵀ, aḃ ergibt −xyᵀ, ȧḃ ergibt 0. Mit ȧ_t = C_t und b_t = B_t + zJ_t liefert der z⁰-Koeffizient von W(ȧb) = I genau W(CB) = I, der z¹-Koeffizient W(CJ) = 0. Also gilt ζ = Σ_t (C_t ⊗ B_t)(ζ) O_t für jedes ζ ∈ X ⊗ Y. Für ζ ∈ 𝓛' = (R')^⊥ ⊆ V ⊗ Y ist (C_t ⊗ B_t)(ζ) = g_t(ζ) wohldefiniert. Annullieren alle g_t das ζ, so ist ζ = 0. Die g_t spannen also (𝓛')^*. Das gilt für jeden konstanten Raum R', der die eingeschränkten Zeilen enthält, also für die Restriktion und für die Hülle.

**hergeleitet.** Die drei Koeffizienten einer Zeile liegen einzeln in R'. Bei R' = R_z|_{V⊗Y} konstant folgt das, weil ein polynomialer Vektor in einem konstanten Raum (über F erweitert) alle Koeffizienten darin hat. Bei der Hülle gilt es per Definition. Die Hülle ist gleich dem konstanten Spann aller Zeilenkoeffizienten, wie der Bericht sagt. Statische linke Restriktion a_t|_V = (α + zβ)p: Die drei Koeffizienten sind αp⊗B, αp⊗J + βp⊗B und βp⊗J. In jedem der Fälle α = 0, β = 0 oder αβ ≠ 0 folgt C_t|_V ⊗ B_t = βp⊗B ∈ R', also g_t = 0. Statische rechte Zeile b_t = μ(z)q: Dann liegen A_t|_V⊗q und C_t|_V⊗q in R', und B_t ist ein Vielfaches von q, also g_t = 0. Aktive Indizes haben also beide Pencils projektiv bewegt.

### 1.2 Wurzelauswertung, (ROOT5) und (FR5)

**hergeleitet.** Für aktives t ist C_t|_V ≠ 0. Ein generisches v ∈ V hat also C_t(v) ≠ 0 für alle aktiven t, und z_t ∈ k ist definiert. p_t ≠ 0, weil A_t|_V und C_t|_V unabhängig sind. d_t ≠ 0, weil B_t und J_t unabhängig sind. p_t ⊗ d_t ist die Auswertung des polynomialen Vektors a_t|_V ⊗ b_t an z_t, liegt also in R' und wegen p_t(v) = 0 in R'_0. Aus C_t⊗J_t ∈ R' folgt g_t = C_t|_V ⊗ d_t mod R'. Es wird keine normierte Zeile an einem Pol ausgewertet.

**hergeleitet.** (ROOT5) ist reine Dimensionszählung: dim(V⊗Y)^* = 5p, dim R' = 5 + l', und (V⊗Y)^* = R' + V^*⊗D'_*. Die Inklusion D'_* ⊆ D'(v)^⊥ gilt, weil das Bild des dualen Sterns r ↦ r(x,−) auf R'_0 der Annulator von ker f_x ist und (p_t⊗d_t)(x,−) = p_t(x)d_t mit p_t(x) ≠ 0 für generisches x. (FR5): Auf V⊗D'(v) verschwindet V^*⊗D'_*, also surjiziert R' auf (V⊗D'(v))^*, also 𝓛' ∩ (V⊗D'(v)) = 0. Ist Σ E_{y_i}x_i = 0, so ist M'(Σ x_i⊗y_i) = M'(v, Σ E_{y_i}x_i) = 0, also Σ x_i⊗y_i = 0. Die Injektivität von M'(v,−) folgt aus (SN). Für die Hülle ist 𝓛' kleiner als der echte Kern, die Injektivität gilt erst recht.

### 1.3 (SV5)

**hergeleitet.** Der Beweis ist der aus `chatgpt-4210-gesaettigt.md` §2.3, jetzt auf Y/D'(v) und mit p − 1 Ergänzungsrichtungen. Der Rang von f_1 + Tf_i über F(T) ist ρ', weil der obere linke Block invertierbar ist und ρ' das Maximum über alle Richtungen ist, auch über Körpererweiterungen. Daraus folgt der Nullblock unten rechts. Die Formen in D'_* annullieren den Graphen (−TB'_in + O(T²), n). Der T⁰-Koeffizient gibt die Annullierung von N, der T¹-Koeffizient die von B'_i(N). Die Voraussetzung ist p_t(x_1 + Tx_i) ≠ 0, und das gilt als Polynom in T, sobald p_t(x_1) ≠ 0. Wegen des Nullblocks ist δ' = dim Σ_i B'_i(N), also d ≤ (ρ' + dim N) − dim N − δ' = ρ' − δ'.

**hergeleitet (Reichweite).** (SV5) gilt für jede Wahl (v, x_1, x_2, …) mit generischem v (Wurzelbedingungen), maximalrangigem x_1 und p_t(x_1) ≠ 0. Mit dem δ' **dieser** Wahl. Das ist für (DELTA+) wichtig (§2.3).

### 1.4 (ROOT+), Gruppierung nach Wurzelgeraden, gleichzeitig generisches v

**hergeleitet.** Annahme r_0 = d. Dann bilden die p_i⊗d_i zu einer Basis d_1, …, d_d aus den d_t eine Basis von T'_0. Aus p_t ⊗ Σα_i d_i = Σ c_i p_i⊗d_i und der Unabhängigkeit der d_i folgt α_i p_t = c_i p_i, also p_t ∝ p_i, wo α_i ≠ 0. Die Wurzelgerade von t ist ℓ_t ∩ v^⊥ mit ℓ_t = ⟨A_t|_V, C_t|_V⟩. Sie ist eindimensional, weil C_t(v) ≠ 0. Für zwei verschiedene Ebenen ℓ ≠ ℓ' ist ℓ ∩ ℓ' entweder null (dann sind die Wurzelgeraden verschieden) oder eine Gerade λ. Dann sind die Wurzelgeraden genau dann gleich, wenn λ ⊆ v^⊥. Das schließt man aus, indem man v außerhalb endlich vieler Hyperebenen wählt. Gleiche Wurzelgerade heißt also gleiche Ebene. Jedes aktive d_t liegt im Teilraum D_ℓ seiner Ebene, D'_* = ⊕_ℓ D_ℓ, p_ℓ ⊗ D_ℓ ⊆ R', und g_t liegt im Bild von ℓ⊗D_ℓ = p_ℓ⊗D_ℓ + c⊗D_ℓ modulo R'. Dieses Bild hat Dimension höchstens dim D_ℓ. Summe: dim 𝓛' ≤ d. Das widerspricht der Voraussetzung.

**hergeleitet.** Die Wahl von v unterliegt endlich vielen nichtleeren Zariski-offenen Bedingungen auf V_k: C_t(v) ≠ 0, Trennung der Ebenen, generische Sternzahlen, und in §3.5 zusätzlich die Bedingungen von (PAIR). Da k unendlich ist, sind sie gleichzeitig erfüllbar. Die aktiven Indizes und die Ebenen hängen nur von R' ab, nicht von v. Keine der Bedingungen ist zirkulär.

### 1.5 (STR5), (RK+), (KON-F), (Z3-525)

**hergeleitet.** (STR5): T'_0 ⊆ R' ∩ (V^*⊗D'_*), also ist die Dimension des Schnitts mindestens r_0 ≥ d (Kontraktion mit generischem x). Daraus 5(p−1) − l' ≤ (p−1)d. Bei Gleichheit wäre r_0 = d und dim 𝓛' = (p−1)d. Für p ≥ 3 und d > 0 ist das größer als d, und (ROOT+) widerspricht. d = 0 widerspricht dim 𝓛' > 0. (RK+): dim R'_0 = l', weil R' auf (v⊗Y)^* surjiziert. Die Kontraktion von T'_0 trifft genau D'_*, die übrigen l' − r_0 Dimensionen erhöhen den Rang um höchstens so viel.

**hergeleitet.** (KON-F): Für T ist 20 − l ≥ 12 und 4(ρ − δ) ≤ 12, Widerspruch zu (STR5). Für V mit l = 5: dim 𝓛' = 15 > 5 ≥ d, (ROOT+) gibt r_0 ≥ d + 1, (RK+) gibt 5 = ρ ≤ l − 1 = 4. Widerspruch. Der δ-Wert von R_z bei generischem Anker ist der Profilwert, weil die Profilgrößen ebenfalls generisch gewählt sind (§1 des Berichts).

**hergeleitet.** (Z3-525): Bei l_Z ≤ 4 ist dim 𝓛' ≥ 6 > 5 ≥ d. (STR5) gibt 2d > 6, also d ≥ 4, und (ROOT+) gibt r_0 ≥ 5 > l_Z ≥ r_0. Widerspruch. Für ρ_Z: (FR5) gibt 3s_Z ≤ 5, also s_Z ≤ 1. Mit zwei Ergänzungssternen und gemeinsamem Kern null auf Y/D_Z ist f_2 injektiv auf N, und f_2(N) ⊆ im f_1 wegen des Nullblocks. Also δ_Z = 5 − s_Z − ρ_Z. Bei ρ_Z ≤ 3 ist d ≤ 2ρ_Z − 5 + s_Z ≤ 2 und l_Z ≤ 2ρ_Z ≤ 6, also 4 ≤ 10 − l_Z < 2d ≤ 4. Widerspruch. Für die Gleichheit ρ_Z = 4 in T braucht man ρ_Z ≤ ρ. Das gilt, weil der restringierte Produktraum ein Teilraum von P ist und die Paarrangfunktion (v, x) ↦ dim(M(v,Y) + M(x,Y)) halbstetig ist: Ihr Maximum über alle Paare, auch über spezielle Anker in Z, ist der generische Wert 5 + ρ.

## 2. Prüfpunkt 2: Punktklassen, Dualklassifikation und Hüllenschluss (§§3.3–3.6)

**Erste Lücke: L1, nur in der Nebenaussage zu ID 75 (§2.4). Alle in der Zählung benutzten Schlüsse tragen.**

### 2.1 Punktklassen und Δ = 0 (§3.3)

**hergeleitet.** (F5): Ŵ(c_x b(y)) = W(ȧ(x)b(y)) = x⊗y, Ŵ(q_x ḃ(y)) = −x⊗y, Ŵ(P) = 0. Das ist dimensionsunabhängig und wörtlich die 4210-Fassung. Ebenso das Punktklassenlemma (bewegte Klasse ⇒ konstanter Proportionalitätsfaktor ⇒ c_x klassenkonstant ⇒ Paarung null) und der Zweitschnittvergleich (φ_w W auf der statischen Klasse getragen, (ȧb)(ζ) dort null, also φ_w(ζ) = 0, dann Koeffizientenvergleich in z). Bei Δ = 0 ist H^∨ = D^∨ und AD^∨ ⊆ H^∨ = D^∨, also stabil. Die Interpolation in einem generischen Element von A braucht nur, dass F unendlich ist. Es folgt R_z = R^c, und (KON-F) schließt T und V mit l = 5 aus.

### 2.2 Dualklassifikation bei Δ = 1 (§3.4)

**hergeleitet.** Fall γ = 0: D^∨ stabil, zerfällt nach statischen Klassen, dim R^c ≥ dim D^∨ = 4 + l. Bei nichtkonstantem R_z gilt Gleichheit, und eine Originalzeile ergänzt. (CS5) stimmt.

**hergeleitet.** Fall γ = 1: Aus b(ad) = a(bd) folgt ℓ_a(d)[be] = ℓ_b(d)[ae] modulo H^∨. Ein a mit [ae] ≠ 0 existiert genau dann, wenn H^∨ nicht stabil ist, denn AH^∨ = H^∨ + Ae. Dann ist ℓ_a ≠ 0, sonst wären alle ℓ_b null und γ = 0. Alle ℓ_b sind Vielfache c_b ℓ_a, b ↦ c_b ist linear mit c_a = 1, also ist A_* = ker c eine Hyperebene der Dimension **vier**, und 1 ∈ A_* wegen ℓ_1 = 0. A_* erhält D^∨ und AD^∨ = H^∨. Beide zerfallen nach den Fasern gleicher A_*-Werte (Interpolation in der von A_* erzeugten Algebra). Genau eine Faser I_* wächst. Die übrigen sind A-stabil, denn A D_I = e_I A D^∨ ⊆ e_I H^∨ = H_I = D_I, wobei der Faserindikator e_I in der von A_* erzeugten Algebra liegt. Mit A_* = q_{X_*}, dim X_* = 4, x_0 ∈ X_*, sind die Punkte der Ausnahmefaser auf X_* festgelegt und liegen in einer affinen Geraden in X^*, die wegen p(x_0) = 1 nicht durch null geht. Ihr Spann hat Dimension höchstens zwei. Dimension eins gäbe A-Stabilität der Faser. Aus D_I = 0 folgte H_I = AD_I = 0, also dim H_I ≥ 2.

**hergeleitet (RP links, beliebige Dimension).** Ich habe den Beweis für beliebige linke Dimension selbst geführt:
- S_I = V_{I,z} ∩ X_k^*, f_1, …, f_m Zeilen, deren Klassen modulo S_F eine Basis bilden.
- Führende Koeffizienten unabhängig modulo S: Sonst wäre Σc_i f_i bis auf ein Element von S_F konstant. Diese Konstante läge in V_{I,z} ∩ X_k^* = S, also Σc_i f_i ∈ S_F. Widerspruch.
- Werte an jedem z_0 ∈ k unabhängig modulo S: Sonst wäre Σc_i f_i ≡ (z − z_0)Σc_iC_i modulo S_F, also Σc_iC_i ∈ V_{I,z} konstant, also in S. Widerspruch.
- Polfreiheit der Koeffizienten α_i(z) jeder weiteren Zeile, dann Konstanz aus Grad ≤ 1. Das braucht k algebraisch abgeschlossen, keine Separabilität.
- T mit f_i∘T = C_i und s_j∘T = 0 für eine Basis s_j von S existiert, weil {f_i, s_j} über F unabhängig ist. Für a_t = Σα_i f_i + s(z) mit s(z) ∈ S⊗k[z] ist ȧ_t − a_t∘T = ṡ ∈ S. In (F5) verschwindet ⟨h^∨, q_{Tx}b(y)⟩ wegen h^∨ ⊥ P (q_{Tx}b(y) ∈ P, da P ein F-Raum ist). Der Rest hängt von x nur über ṡ_t(x) ab, verschwindet also auf S^⊥.

Damit gilt (CS5) mit S = S_{I_*}, und dim(R_z ∩ S_F⊗Y^*) ≥ dim H_{I_*} ≥ 2 schließt S = 0 aus.

### 2.3 (G5), (PAIR), (PAIR+), (DELTA+), (H-STR), (H6)

**hergeleitet.** (G5): Z ⊆ S^⊥ ist eine konstante Dreierscheibe. Der S-Anteil verschwindet auf Z, also ist R_Z = R^c|_{Z⊗Y} konstant. G_z ist der Kern der Restriktion, g = l − l_Z. Bei γ = 1 liegt der Ausnahmeanteil in G_z, also g ≥ 2. Zusammen mit (Z3-525): Δ = 1, R_z nichtkonstant ⇒ l ≥ 6, und bei γ = 1 sogar l ≥ 7.

**hergeleitet.** (PAIR): R^c|_Z = R_Z hat Sternrang ρ_Z = 4, also gibt es ein konstantes Paar in Z mit Restriktionsdimension 9. Die Restriktionsdimension eines festen konstanten Raums ist halbstetig im Paar, also ist sie für generische konstante Paare in X mindestens 9. Höchstens 9 ist sie, weil R^c ⊆ R_z und die Paarrestriktion von R_z die Dimension 5 + (Sternrang) ≤ 9 hat. Gleichheit der Dimension und R^c|_F ⊆ R_z|_F geben (PAIR). (PAIR+): Die Restriktion jeder Originalzeile auf das Paar ist ein polynomialer Vektor in einem konstanten Raum, also liegen ihre Koeffizienten darin. Damit R^+|_{Paar} ⊆ R^c|_{Paar} ⊆ R^+|_{Paar}. Der maximale Paarrang von R^+ ist der generische Wert, also ρ^+ = 4.

**hergeleitet. (DELTA+), Kernübereinstimmung.** Das war der Hauptpunkt des Auftrags. Mit 𝓛^+ = (R^+)^⊥ ⊆ 𝓛_z ist P^+ = (X⊗Y)/𝓛^+ → P surjektiv. N^+ ⊆ N ist klar. Umgekehrt: Für y ∈ N gibt es y' mit w⊗y − v⊗y' ∈ 𝓛_z. Dieser Tensor liegt in ⟨v,w⟩⊗Y, und dort ist 𝓛_z ∩ (⟨v,w⟩⊗Y) = (R_z|_{Paar})^⊥ = (R^+|_{Paar})^⊥ = 𝓛^+ ∩ (⟨v,w⟩⊗Y) nach (PAIR+). Also y ∈ N^+. **N^+ = N als Teilräume von Y, nicht nur gleich dimensional.** Die Surjektion P^+/M^+(v,Y) → P/M(v,Y) bildet f_i^+(n) auf f_i(n) ab, also überdeckt Σ f_i^+(N) den Raum Σ f_i(N), und δ^+ ≥ δ. Dabei muss (v, w, x_2, x_3, x_4) gleichzeitig generisch für das Profil (δ ist der generische Wert), für (PAIR) und für die Wurzelbedingungen der Hülle gewählt werden. Das geht (§1.4). Falls die Hülle einen gemeinsamen Kern D^+ ≠ 0 hätte: D^+ ⊆ N^+ = N ist eindimensional, und f_i^+(D^+) = 0. Dann wäre δ^+ = 0 < δ. Also ist D^+ = 0, und (SV5) läuft auf ganz Y.

**hergeleitet.** (H-STR): (STR5) für R^+ mit p = 5 braucht dim 𝓛^+ = 20 − l^+ > 0. Das liefern die Obergrenzen l^+ ≤ l + 2 bzw. l^+ ≤ l + 4 ≤ 12. Sie sind ohne (H-STR) hergeleitet. Fall γ = 0: R^+ = R^c + Koeffizientenspann der Ergänzungszeile. Das gilt, weil jede andere Zeile r_s = c + α r_t mit c ∈ R^c_F ist, r_s polynomial, und r_s damit Koeffizienten in R^c + Koeff(r_t) hat. Also l^+ ≤ l + 2.

**hergeleitet. (H6).**
- R^+|_Z = R_Z, weil die Zeilenrestriktionen in einem konstanten Raum liegen.
- Für y ∈ N_v ist E_y auf ⟨v,w⟩ durch E_y v = y und M'(w,y) = M'(v,E_y w) definiert. Die Gleichung M'(x,E_y w) = M'(w,E_y x) für x ∈ ⟨v,w⟩ folgt hier schon aus Linearität (Präzisierung P2). E_y w ∈ N_w ist ungleich null nach (SN).
- (FR5) auf dem konstanten Paar (p = 2) macht ⟨v,w⟩⊗N_v → Y injektiv. Also N_v ∩ E_{N_v}(w) = 0, und aus Dimensionsgründen E_{N_v}(w) = N_w und N_v ⊕ N_w.
- T_{w+tx} hat Rang ≤ 4, weil ρ^+ = 4 das Maximum über **alle** Paare ist, auch für den in X speziellen Anker v ∈ Z. (VAR) mit Schlupf null gibt T_x(ker T_w) ⊆ im T_w = N_v^⊥.
- G^+ ⊆ ker T_w ∩ ker T_v. Vertauschung gibt N_w^⊥. Also dim{r(x,−) : r ∈ G^+} ≤ 3 und dim G^+ ≤ 6.

Für δ ≥ 2 verlangt (H-STR) l^+ > 12. Widerspruch zu l^+ ≤ 12.

### 2.4 L1: ID 75 bei Δ = γ = 1 und konstantem R_z

**hergeleitet (Lücke).** §3.4 setzt am Anfang „R_z nichtkonstant“ voraus. Der Satz „außerdem bei V mit l = 6, Δ = 1 der Unterfall γ = 1 (ID 75)“ und die Programmzeile `if gap == 1 and l == 6: gammas.remove(1)` lassen diese Voraussetzung fallen. Für V mit l = 6 schließt (KON-F) konstantes R_z nicht aus. Zu prüfen bleibt also R_z konstant, Δ = γ = 1.

**hergeleitet (Reparatur, teilweise).** Ist H^∨ dabei **nicht** stabil, trägt der Schluss weiterhin. Die A_*-Zerlegung, RP links und (G5) brauchen die Nichtkonstanz nicht. Sie liefern dim(R_z ∩ S_F⊗Y^*) ≥ 2, Z ⊆ S^⊥, g ≥ 2 und mit (Z3-525) l ≥ 7. Ist H^∨ stabil (dann ist R_z = R^c konstant), finde ich im Bericht kein Argument gegen γ = 1. (BLOCK5) gibt hier nichts, weil die Blöcke Punktklassen mit k_I = 1 sind. Richtige Fassung: „Bei ID 75 und Δ = 1 gilt γ = 0, oder γ = 1 mit stabilem H^∨ und konstantem R_z.“ Der Fall „R_z konstant“ ist für V mit l ≥ 6 nach §3.6 ohnehin offen. Die Lücke ändert keinen Ausschluss und keine Zeile der Restliste.

### 2.5 Folgerung §3.6

**hergeleitet.** In T fällt Δ = 1 für δ ≥ 2 (γ = 0: l^+ ≤ 10 < 13; γ = 1: (H6)) und für l ≤ 6 (γ = 0: l^+ ≤ 8, verlangt sind mindestens 9; γ = 1: (G5)). Konstantes R_z fällt in T nach (KON-F). In V fällt Δ = 1 bei l = 5 nach (KON-F) und (G5). Die Zusatzbedingung für dim S = 1 (Hyperebene S^⊥, l^+ ≤ l_H + 3 ≤ l + 1, also fällt T1 mit l = 7 und γ = 1) habe ich nachgerechnet. Sie stimmt. Der Rang 4 auf einem Paar in S^⊥ kommt aus (Z3-525) auf einer Dreierscheibe in S^⊥. Sie ist im Bericht zu Recht nicht als Ausschluss gezählt.

## 3. Prüfpunkt 3: Bilanz, V-Filter und (Ex) (§2, §4.1)

**Erste Lücke: keine.**

**hergeleitet. (DS5/SB5).** Θ: L⁴ → AP/P ist wohldefiniert (q_{x_i}B ⊆ AB = P) und surjektiv (A = span(1, q_{x_1}, …, q_{x_4}), 1·P ⊆ P). ΘH = 0 rechnet sich mit (H4) direkt nach: Σ_i q_i(Σ_{j>i} q_j b(v_ij) − Σ_{j<i} q_j b(v_ji)) = 0. Der Typ U⁶ → L⁴ ist genau der, für den diese Rechnung gilt. (H4) stimmt mit H(C)_i = Σ_j F_j(c_ij) für alternierendes C aus `chatgpt-525-r38-sternprofile.md` §1 überein, nach Multiplikation mit u. dim A𝒦 = (5+l) + (4l−h−η_1) + (5(8−l)−η_2) = 45 − h − η, Δ = 5 + l − 38 + dim A𝒦 = 12 + l − h − η. (N5) ist die Nennerrechnung aus 4210, Wort für Wort dimensionsunabhängig: Die Klammer liegt in 𝒦, die rechte Seite hat Ausgabe −ζ, also ker(MŴ) ⊆ q_v^{-1}A𝒦, und dualisiert q_vD^∨ ⊆ H^∨. υ = 12 + l − h ≥ 0 ist Yangs h − l ≤ 12.

**hergeleitet. V-Filter (§2.3).** Für ρ = 5 ist f_1 injektiv. Der Stern 12, 13, 14 hat Bild der Dimension 15 (Komponenten 2–4 durchlaufen I³ bijektiv, Komponente 1 ist dadurch festgelegt). Die Projektion π auf die Komponenten 2–4 modulo I tötet den Stern, also h ≥ 15 + t mit t = rk H_C. Die Schranke t ≥ 2κ + ⌈(q−κ)/2⌉ stimmt, mit q = dim L/I = dim Σ im C'_i, weil L von den Sternbildern aufgespannt wird. Der Basiswechsel in x_2, x_3, x_4 ändert den Rang nicht. Bei h = l + 10 ist t ≤ q. q = 1 gibt t ≥ 2, q = 2 gibt t ≥ 3. Also fallen IDs 74 = (5,6,16,0) und 77 = (5,7,17,0) für jede Defektaufteilung. Bei h = l + 11 und bei q = 3 entsteht kein Widerspruch, wie der Bericht sagt.

**hergeleitet. (W5) und (Ex).** Die Induktion trägt: Man wählt eine Koordinate t mit (ab)_t ≠ 0 für ein Produkt. A'' = {a ∈ A' : a_t = 0} ist dann eine echte, nichtnull Hyperebene (dim A' ≥ 2). A''B' ⊆ ker ev_t, ab ∉ ker ev_t. Der Induktionsanfang ist (SN), angewandt auf a = a(x)/u. In (Ex) gilt f_i(P_0) = 0 für i = 2, 3, 4, also q_{x_i}b(P_0) ⊆ B, ebenso 1·b(P_0) ⊆ B. A' = ⟨1, q_2, q_3, q_4⟩ hat Dimension 4, weil x_0, x_2, x_3, x_4 unabhängig sind. (W5) verlangt dim A'B' ≥ 6 > 5 = dim B. Das trifft das abstrakte Modell in allen drei T-Gruppen. Der Bericht beansprucht zu Recht keinen Profilausschluss daraus.

## 4. Prüfpunkt 4: (BLOCK5), (SHELL5), Δ = γ = 2 bei l = 4 (§5)

**Erste Lücke: keine.**

### 4.1 (BLOCK5)

**hergeleitet.** Der Stabilisator von T ist eine unitäre Unteralgebra des Koordinatenrings. Sie ist die Algebra der auf ihren Gleichheitsklassen konstanten Funktionen. Die Indikatoren erhält man über jedem Körper als Produkte (s − s_J)/(s_I − s_J). Der Träger von T ist gleich dem von D^∨, wegen 1 ∈ A und T = AD^∨. Ein Stabilisator von T_I, fortgesetzt durch 1 auf den anderen Blöcken, stabilisiert T, ist also auf I konstant. Kneser auf jedem Block mit D_I ≠ 0 und Summation mit Σ dim D_I ≥ dim D^∨ ergibt (BLOCK5).

### 4.2 (SHELL5) und der Zweig Δ = γ = 2

**hergeleitet.**
- Nichtkonstante Blöcke: RP links (§2.2) gibt Träger in S_I, dim S_I ≤ k_I − 1, und Z_0 = ∩ S_I^⊥ annulliert sie.
- Konstante Blöcke: Die Bedingung ev_I(w) ∈ k·ev_I(v) ist linear in w, hat Kodimension höchstens k_I − 1 und erzwingt a_t|_Z = a_t(v)·λ_I und ȧ_t|_Z = ȧ_t(v)·λ_I mit einer konstanten Form λ_I, die nicht von t ∈ I abhängt. Daraus folgt (ȧ_t⊗b_t)(ζ) = 0 für ζ ∈ ker M_z ∩ (Z⊗Y) auf dem Block. Das gilt auch, wenn a_t(v) = 0 als Polynom ist. Der Zweitschnittvergleich liefert dann den konstanten Anteil.
- Die Δ − γ Ergänzungszeilen kosten je eine Bedingung. Insgesamt ist die Kodimension höchstens Σ(k_I − 1) + (Δ − γ) ≤ Δ.
- Hüllenwachstum: R_Z = C_F + span{r_j(z)} mit konstantem C. Jedes abhängige r_j hat seine Koeffizienten in C + Koeff(Basiszeilen), nach dem gleichen Polynomargument wie in §2.3. Also dim R_Z^+ − dim R_Z ≤ d_Z ≤ Δ − γ.

**hergeleitet.** Bei Δ = γ = 2 ist dim Z ≥ 3 und R_Z konstant. Jede Dreierscheibe darin hat konstante Restriktion. (Z3-525) gibt l_{Z'} ≥ 5. Andererseits ist l_{Z'} ≤ l = 4, weil die Restriktion die Dimension nicht erhöht. Der Zweig fällt für IDs 06, 07 und 10. Er braucht von Kneser nur die Ungleichung Σ(k_I − 1) ≤ γ. Falls man Kneser nicht übernehmen will, fällt dieser Verzweigungsschluss weg, die Zählung nicht.

## 5. Zählprogramm und Regelabgleich (§6)

**hergeleitet.** Das Programm aus §6 lief unverändert mit `python3 -I` in 0,06 s. Die Ausgabe stimmt zeichengleich mit dem Textblock in §6 überein (`diff` ohne Unterschied). Die IDs stimmen mit der Tabelle in `chatgpt-525-r38-sternprofile.md` §2 überein. Insbesondere sind 74 = (5,6,16,0), 77 = (5,7,17,0) und 55 = (4,7,18,3).

**hergeleitet.** Unabhängig davon habe ich die 82 Profile aus den Intervallen in `chatgpt-525-r38-sternprofile.md` §1 neu erzeugt, den alten Filter aus `chatgpt-moonshot-525.md` §5 angewandt und je Dualspaltwert vermerkt, welche Regel ihn tötet. Ergebnis: dieselben 47, dieselben 28 ausgeschlossenen, dieselben 19 mit denselben verbleibenden Δ-Werten wie in der Tabelle in §0 des Berichts. Die Gruppen- und Schlupfbilanzen stimmen (T1 9, T2 2, V 8; Schlupf 0/1/2/3: 3/5/9/2).

**hergeleitet. Regel → Aussage.**

| Programmregel | Aussage im Text | betroffene IDs | trägt |
|---|---|---|---|
| ρ = 5, l − ρ ∈ {1,2}, h = l + 10: alle Δ fallen | §2.3, (S3)/(HC)-Analogon | 74, 77 | ja |
| Δ = 0 fällt bei ρ = 4 oder l = 5 | §3.3 (Δ = 0 ⇒ H^∨ stabil ⇒ R_z = R^c) mit (KON-F) | allein: 9, 12, 14, 23, 26, 28, 37, 40, 42, 51, 54, 56, 65, 68, 73 | ja |
| Δ = 1 fällt bei ρ = 4 und δ ≥ 2 | (KON-F); §3.5 (H-STR) mit l^+ ≤ l + 2 (γ = 0) bzw. (H6) (γ = 1) | 11, 13, 25, 39, 53, 55, 67 | ja |
| Δ = 1 fällt bei ρ = 4 und l ≤ 6 | (KON-F); γ = 0: (H-STR) mit l^+ ≤ l + 2 ≤ 8; γ = 1: (G5) mit (Z3-525) | 8, 22, 36 | ja |
| Δ = 1 fällt bei ρ = 5 und l = 5 | (KON-F); (G5) mit (Z3-525) | 72 | ja |
| γ = 2 entfernt bei Δ = 2, l = 4 | §5, (SHELL5) mit (Z3-525) | 06, 07, 10 (keine Zählung) | ja |
| γ = 1 entfernt bei Δ = 1, l = 6 | §3.4, (G5) | 75 (keine Zählung) | nur für nichtkonstantes R_z oder nichtstabiles H^∨, siehe L1 |

Nach den Regeln für Δ ≤ 1 fallen alle Profile mit υ ≤ 1 außer den T1-Profilen mit l ∈ {7, 8} und den V-Profilen mit l ≥ 6. Das ist genau, was die Programmlogik und die Tabelle in §0 zeigen.

## 6. Präzisierungen

**P1 (§3.4, Wortlaut).** „Daher ist jedes nichtkonstante Profil mit Δ = 1, l ≤ 5 unmöglich; bei γ = 1 sogar jedes mit l ≤ 6.“ Der zweite Teil gilt auch bei konstantem R_z, solange H^∨ nicht stabil ist (§2.4). Diese Fassung ist etwas stärker und sollte so stehen.

**P2 (§3.5, (H6)).** Die Kommutativitätsgleichung M'(x, E_y w) = M'(w, E_y x) für x ∈ ⟨v,w⟩ folgt schon aus Linearität: Für x = v ist sie die Definition von E_y w, für x = w ist sie trivial. Der Umweg über die polynomialen Produkte und das Kürzen von a_t(v) ist richtig, aber entbehrlich.

**P3 (§3.5, (DELTA+)).** Dass die Hülle keinen gemeinsamen Kern hat (D^+ = 0), steht im Bericht nicht ausdrücklich. Es folgt aus δ^+ ≥ δ ≥ 1 und D^+ ⊆ N^+ = N (§2.3). Ohne diesen Satz bliebe offen, ob (SV5) für die Hülle auf Y oder auf Y/D^+ gerechnet wird. Für die Ungleichung d ≤ ρ^+ − δ^+ spielt das keine Rolle, für die Lesbarkeit schon.

**offen.** §§4.2–4.4 des Berichts ((DM5), (PW5), (C5), K9) habe ich nur daraufhin gelesen, ob sie in die Zählung eingehen. Sie tun es nicht. Die Herleitung in §4.4, zweiter Absatz (A²b ⊆ E_0 bei dim E_0 = 6 ist unmöglich), habe ich nachgerechnet: dim(Ab ∩ B) ≥ 4, (W5) gibt dim A(Ab ∩ B) ≥ 8 > 6. Sie stimmt. Die übrigen Teile von §4 habe ich nicht geprüft.
