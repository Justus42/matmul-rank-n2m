Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung ⟨4,2,9⟩ bei Länge 56: Pakete A9-1 bis A9-4

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4m-m9.md`.
Lesestand: `5488d21fc60b0dedbcfeb5ee8aee66ba79b81daa` („Ablage Pakete A9-2, A8-1, A8-2, A10-Hilfstensoren; Gegenlesungsauftraege je m“). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Abgezweigt habe ich vom Kopf `3ec4ac6` (Merge #1316). Zwischen beiden Commits hat sich unter `erkundung/n2n/` nichts geändert.

Gegenstand: `chatgpt-4m-paket-a9-1.md` bis `chatgpt-4m-paket-a9-4.md` (im Folgenden A9-1 bis A9-4), dazu die Restliste `opus-restlisten-4m-klein.md` §4.2.

## 0. Gesamturteil

**Gesamturteil: trägt.** Keiner der neun Prüfpunkte hat eine Lücke, die einen Schluss kippt. Eine Reparatur ist nicht nötig. Drei Stellen sind in den Berichten knapper formuliert, als die Rechnung es verlangt. Ich habe sie ausgeschrieben, und sie halten (§1.2 Gleichheitsfall von WS1, §2.1 CDIM, §5.2 VAR9). Dazu kommt eine formale Kleinigkeit (§9.3).

Relativ zu den Eingängen in §10 gilt nach meiner Lesung: Von den 38 Restprofilen bei m = 9 fallen 33 ganz. Bei fünf Profilen bleiben Zustände Δ = 1 offen, genau die Restliste in A9-2 §8 (Tabelle in §11). Eine Untergrenze R_K(⟨4,2,9⟩) ≥ 57 folgt daraus nicht.

| Prüfpunkt | Gegenstand | Urteil | Erste Lücke |
|---|---|---|---|
| 1 | A9-1 §3: Wurzel-Starrheit WS1–WS3 | trägt | keine |
| 2 | A9-1 §4: Q20 ohne Sättigung, CDIM, C40, rk 𝓑 = h − 13 ≥ 5 | trägt | keine |
| 3 | A9-2 §4.3: Rang eins auf N_v, Konstanz über G^c | trägt | keine |
| 4 | A9-2 §5: HULL, Transport, Q20-hull | trägt | keine |
| 5 | A9-2 §6: Rang-eins-Scheibenlemma, G6, Zweig γ = 1 mit dim S ≤ 1 | trägt | keine |
| 6 | A9-2 §7.2: Qrange, C*, d = 18, 19, 20 | trägt | keine |
| 7 | A9-3: kurze Ketten, K7, SL mit c′ = 2 | trägt | keine |
| 8 | A9-4 §5 BR2, §6.2–6.3 Teilkern mit P7 | trägt | keine |
| 9 | Zahlen und Abdeckung, Restliste A9-2 §8 | trägt | keine; alle Zahlen stimmen |

Notation wie in den Berichten: X = F⁴, Y = F⁹, F = k(z), k algebraisch abgeschlossen. p(x, y) ist die Klasse von x ⊗ y in P̄ = (X ⊗ Y)/ker M, R_z = (ker M)^⊥, dim P̄ = 9 + l.

## 1. Prüfpunkt 1: Wurzel-Starrheit (A9-1 §3)

### 1.1 Die Inklusion NT und die Injektivität auf X ⊗ T

**hergeleitet.** Δ = 0 heißt, R ist konstant. Für einen aktiven Index t sind z_t = −A_t(v)/C_t(v) ∈ k, p_t = a_t(z_t) und d_t = b_t(z_t) konstant. Wegen R konstant liegen die drei Koeffizienten von a_t ⊗ b_t einzeln in R (4210 gesättigt (PEN)). Also gilt p_t ⊗ d_t ∈ R und p_t(v) = 0.

Sei N_x = {y : p(x, y) ∈ p(v, Y)}, also der volle Kern von F_x auf Y. Für y ∈ N_x gibt es y′ mit x ⊗ y − v ⊗ y′ ∈ ker M = R^⊥. Anwenden von p_t ⊗ d_t ergibt p_t(x) d_t(y) = p_t(v) d_t(y′) = 0. Für generisches x ist jedes p_t(x) ≠ 0, also gilt d_t(y) = 0. Damit N_x ⊆ T = J_*^⊥. Das ist dieselbe Aussage wie in 4210 gesättigt §2.2 („B_* ⊆ im F_x^*“), nur in Y statt in U gelesen.

Injektivität: Ein ζ ∈ ker M ∩ (X ⊗ T) wird von R und von X^* ⊗ J_* annulliert. ROOT sagt, dass beide zusammen den ganzen Dualraum aufspannen (die g_t spannen (ker M)^*, 4210 gesättigt §2.3). Also ist ζ = 0. Das ist Injektivität auf dem ganzen Tensorraum X ⊗ T, nicht nur auf reinen Tensoren.

### 1.2 WS1 und der Gleichheitsfall

**hergeleitet.** Sei K_T = {ξ ∈ X ⊗ T : p(ξ) ∈ p(v, Y)}. Weil p auf X ⊗ T injektiv ist, gilt dim K_T ≤ dim p(v, Y) = m. Die direkte Summe v ⊗ T ⊕ ⨁ x_i ⊗ N_{x_i} liegt in K_T. Sie ist direkt, weil v, x_1, …, x_{n−1} eine Basis sind. Die generische Dimension von N_x ist c = s + j = m − ρ, denn D ⊆ N_x und f_x hat auf U = Y/D den Rang ρ. Das gibt dim T + (n − 1)c ≤ m.

Gleichheitsfall, ausgeschrieben: Dann ist K_T gleich der Summe. Sei x = α_0 v + Σ α_i x_i mit allen α_i ≠ 0. Für y ∈ N_x liegt x ⊗ y in K_T, und die x_i-Komponente α_i y muss in N_{x_i} liegen. Also N_x ⊆ N_{x_i}, und weil beide Dimension c haben, sind sie gleich. Alle generischen N_x stimmen also überein. Weil F_x linear in x ist und die zulässigen x den Raum X aufspannen, annulliert jedes F_x diesen gemeinsamen Raum. Er liegt also im gemeinsamen Kern D. Umgekehrt ist D ⊆ N_x. Somit ist s = c = m − ρ, also j = 0 und δ = 0. Der Schluss verwechselt die vollen Kerne in Y nicht mit Kernen auf U. Der Normierungsvektor v ist für alle N_x derselbe.

WS2 folgt mit dim T = m − d. WS3 folgt zusammen mit SV (d ≤ ρ − δ, 4210 gesättigt §2.3). In der Form 4ρ ≥ 3m + δ + 1_{j>0} ist WS3 als Zahlenfilter brauchbar, **aber nur bei konstantem R**, also im Zustand Δ = 0 oder nach einem eigenen Konstanzschluss. A9-1 §5 sagt das selbst.

### 1.3 Anwendung

**gerechnet.** Nr. 4 und 5 haben ρ = 7, δ = 1, l = 11. Die strikte Schranke 16 < 3d ≤ 3·6 erzwingt d = 6 und dim T = 3. Dann ist 3 + 3·2 = 9 = m, also gilt Gleichheit und s = 2. Das widerspricht s = 0 bzw. 1. Direkt mit WS3: 28 ≥ 27 + 1 + 1 ist falsch. Bei Nr. 1–3 und 6 (δ = 0, j = 0) ist WS3 erfüllt (28 ≥ 27). Diese Profile brauchen also wirklich §4.

**Urteil: trägt.** Keine Lücke.

## 2. Prüfpunkt 2: Q20, Kommutationsraum und Klein-Quadrik (A9-1 §4)

### 2.1 CDIM ohne Sättigung

**hergeleitet.** Der Bericht gibt die Kontrolle nur knapp an. Ausgeschrieben: Sei 𝒞_v der Spann der Relationen zu den Paaren (v, x_i). Die x_i-Komponente einer solchen Relation ist −p(v, y), und dieser Ausdruck ist nach SN injektiv in y. Also gilt dim 𝒞_v = 3m. Sei π : X ⊗ P̄ → L³ die Projektion auf die drei x_i-Komponenten modulo p(v, Y). Es gilt π(𝒞_v) = 0. Das Bild der Paarrelationen (x_i, x_j) unter π ist das Bild von (y_12, y_13, y_23) ↦ (f_2 y_12 + f_3 y_13, −f_1 y_12 + f_3 y_23, −f_1 y_13 − f_2 y_23). Das ist genau H mit v_1 = y_12, v_2 = y_13, v_3 = y_23, also dim π(𝒞) = h.

Es bleibt zu zeigen, dass 𝒞 ∩ ker π = 𝒞_v ist. Es gilt ker π = v ⊗ P̄ + Σ x_i ⊗ p(v, Y) = v ⊗ P̄ + 𝒞_v, denn modulo 𝒞_v ist x_i ⊗ p(v, y) ≡ v ⊗ p(x_i, y). Also ist 𝒞 ∩ ker π = 𝒞_v + (𝒞 ∩ v ⊗ P̄). Die Multiplikation μ(x ⊗ [ξ]) = q_x · M(ξ)/a(v) ist wohldefiniert, weil a(v) koordinatenweise invertierbar ist. Sie annulliert jede Kommutation und ist auf v ⊗ P̄ injektiv, denn q_v = 1. Also ist 𝒞 ∩ v ⊗ P̄ = 0, und dim 𝒞 = 3m + h.

Der Schluss benutzt weder Konstanz von R noch Sättigung. Er gilt deshalb auch in A9-2 §7.2 bei bewegtem R_z.

### 2.2 Q20 bei konstantem R ohne Sättigung

**hergeleitet.** Der Beweis in 4210 gesättigt §3.1 braucht vier Dinge. Erstens die freie konstante Rückkehr E (FR). Zweitens die Konstanz der Gewichte μ_{y,t} an bewegten Zeilen. Diese folgt aus der Rückkehrgleichung und den linearen Pencils, mit Argumenten, an denen a_t die Werte 1 und z annimmt. Drittens die polare Identität W(μ̇_y a(x)a(x′)) = −x ⊗ E_y x′ − x′ ⊗ E_y x. Ich habe sie aus B4 nachgerechnet: b(E_y x) = μ_y a(x) differenzieren, mit a(x′) multiplizieren, W(ab) = 0, W(ȧb) = I, W(aḃ) = −I. Sie braucht nur a(x₀) invertierbar und E_y konstant. Viertens WEDGE. Keiner dieser Schritte benutzt η₁ = 0 oder m = 10. Das Profil Nr. 6 mit η₁ = 1 ist also gedeckt.

Charakteristik 2: Nach dem Polarschritt bleibt Σ e_i² ⊗ y_ii. Über k ist das w₁² ⊗ d₁ + w₂² ⊗ d₂, weil der Frobenius additiv ist. Auf einer bewegten Zeile gilt γ_t(d₁) f² + γ_t(d₂) g² = 0 mit f = a_t(w₁), g = a_t(w₂). Dann sind f und g linear abhängig, und zwar in jedem Teilfall: beide γ ≠ 0, nur eines ≠ 0, beide null. Also ist (C_t ∧ A_t)(w₁, w₂) = 0. Das ist genau die 2×2-Determinante der Koeffizienten. Die Einschränkung von g_t auf das Bild von Λ²X ⊗ D ist (C_t ∧ A_t) ⊗ γ_t (GAM). An statischen Zeilen ist sie null, denn dort ist B_t(E_y x) proportional zu p_t(x). Der Fall abhängiger w_i geht ebenso. WEDGE gilt auch in Charakteristik 2.

### 2.3 C40, BEXT und BUD

**hergeleitet.** Für l = 11 ist dim P̄ = 20, und Q_D ist ein Isomorphismus Sym²X ⊗ D → P̄. 𝒞_* ist das Bild von {x ⊗ x′w ⊗ d − x′ ⊗ xw ⊗ d}. Dieser Spann ist der Kern von Θ : X ⊗ Sym²X → Sym³X (tensoriert mit D), denn der Koszul-Komplex Λ²X ⊗ S₁ → X ⊗ S₂ → S₃ → 0 ist über jedem Körper exakt. Also gilt dim 𝒞_* = 2·(40 − 20) = 40. Aus Y = Y_* ⊕ F y_e folgt 𝒞 = 𝒞_* + 𝒞_e und Θ(𝒞) = im 𝓑. Es gilt ker(Θ|_𝒞) = 𝒞 ∩ ker Θ = 𝒞_*, weil 𝒞_* = ker Θ ⊆ 𝒞. Damit dim 𝒞 = 40 + rk 𝓑, und mit CDIM folgt rk 𝓑 = h − 13.

### 2.4 Kein zerlegbarer Kernvektor, Klein-Quadrik

**hergeleitet.** Angenommen x Q(x′) = x′ Q(x) mit unabhängigen x, x′. Der Modul Sym^•X ⊗ D ist frei vom Rang 2. In jeder D-Komponente teilt x das Produkt x′Q_k(x), also Q_k(x). Damit Q(x) = xL und Q(x′) = x′L mit L ∈ X ⊗ D. Mit y_* = E(L) gilt p(x, y_e) = Q_D(xL) = p(x, y_*). Das widerspricht SN für das echte Paar (x, y_e − y_*), denn y_e − y_* ≠ 0.

Die Plücker-Relation p₁₂p₃₄ − p₁₃p₂₄ + p₁₄p₂₃ = 0 beschreibt die zerlegbaren Bivektoren in jeder Charakteristik. Auf einer projektiven Geraden hat sie über k eine Nullstelle, auch wenn sie dort identisch verschwindet, ein Quadrat oder ein Monom ist. Also ist dim ker 𝓑 ≤ 1 und rk 𝓑 ≥ 5. Daraus folgt h ≥ 18, im Widerspruch zu h = 17 (Nr. 3) und h = 16 (Nr. 6). Nr. 1 und 2 fallen schon an 9 + l ≥ 20.

**Urteil: trägt.** Keine Lücke.

## 3. Prüfpunkt 3: A9-2 §4.3

**hergeleitet.** Für alle v ∈ Z gilt D(v) = D^c(v) ∩ B_z^⊥ ⊆ N_v (DC9, unten in §5.1 nachgerechnet) und dim D(v) ≥ s = 3 (Halbstetigkeit). Weil dim N_v = 4 ist, hat der Raum der Einschränkungen B_z|_{N_v} höchstens Dimension 1.

Im stabilen Zweig ist R_z = R^c + F r_* mit r_* ∈ S ⊗ Y^* ⊆ S_Z ⊗ Y^*. Das Modulgesetz gibt G_z = G^c + F r_*, also dim G^c ≥ g − 1. Bei g ≥ 4 ist dim G^c ≥ 3 > 2 = dim(S_Z ⊗ J₀). Also gilt B_c ⊄ J₀, und B_c|_{N_v} ≠ 0 für ein v, denn N_v und N_w spannen Y₀ auf. Wegen B_c ⊆ B_z ist dann B_z|_{N_v} = B_c|_{N_v}, und D(v) = D^c(v) ∩ B_c^⊥ ist konstant. Die volle Rückkehr auf D(v) ist E^c (DC9). FR-konstant gibt 12 ≤ 9.

Nr. 5 (g = 5) und Nr. 7 (g = 4) fallen damit im Zweig γ = 0. Bei Nr. 6 (g = 3) greift der Schluss nicht, und der Bericht sagt das auch.

Die Vorstufen habe ich mitgelesen. Bei q = 6 ist dim N_v = 3 = s, also D(v) = N_v (Nullverlust). Bei dim S ≤ 1 ist die Dreierscheibe in S^⊥ wählbar, ihr Kern hat Dimension ≤ 3 und ist gleich D(v). Die Rückkehr ist auch dort E^c, weil R_z = R^c + R_S mit R_S(v, ·) = 0 für jedes v ∈ S^⊥. Bei γ = 1 und dim S = 2 ist B_z = B_c + J_c konstant (RP). Beide Inklusionen gelten, weil die ursprünglichen Produktzeilen des Blocks in G_z liegen.

**Urteil: trägt.** Keine Lücke.

## 4. Prüfpunkt 4: A9-2 §5 (Nr. 6)

### 4.1 HULL

**hergeleitet.** Im stabilen Zweig ist R_z ⊆ (R^c + span{A_*⊗B_*, A_*⊗J_* + C_*⊗B_*, C_*⊗J_*}) ⊗ F. Für den Ausschluss braucht man nicht den kleinsten konstanten Raum R^+ mit R_z ⊆ R^+ ⊗ F. Es genügt dieser explizite Raum R^♯ mit dim R^♯ ≤ (9 + l − 1) + 3 = 19. Denn der Beweis von Q20-hull (unten) gilt für jeden konstanten Raum, dessen Skalarerweiterung R_z enthält. Die Gleichung dim R^c = 9 + l − 1 stammt aus CS-Z im stabilen Zweig (Eingang).

### 4.2 Zwei konstante Kerne am speziellen Anker (§5.1)

**hergeleitet.** D^c(v) ⊆ B_c^⊥ gilt automatisch. Für r ∈ G^c ist r(v, ·) = 0, also r(x, y) = 0 für y ∈ D^c(v). Darum ist D(v) = D^c(v) ∩ ker b_*(z) richtig. Wäre dim D^c(v) = 3, so wäre D(v) = D^c(v) konstant, und es gälte 12 ≤ 9. Also ist D^c(v) = N_v. Der Raum D′ = N_v ∩ ker B_* ∩ ker J_* hat Dimension ≥ 2, liegt für jedes z in D(v) und trägt die konstante Rückkehr E^c. FR-konstant gibt dim D′ ≤ 2.

### 4.3 Transport (§5.2), nur bei j = 0

**hergeleitet.** Für y ∈ D′ ist p(v, E^v_y x) = p(x, y) ∈ p(x, Y), also E^v_y x ∈ ker F_v^x. Der Paarrang ist symmetrisch, denn dim(p(v,Y) + p(x,Y)) = 9 + Rang. Bei Paarrang ρ und j = 0 ist dim ker F_v^x = 9 − ρ = s. Dieser Kern enthält D(x), und dim D(x) ≥ s. Also ist ker F_v^x = D(x).

Die Identität TR habe ich koordinatenweise nachgerechnet. An Koordinaten mit a_t(v) ≠ 0 gilt a_t(x) b_t(E^x_{y″} u) = a_t(u) a_t(x) b_t(y)/a_t(v). Man kürzt a_t(x) ≠ 0. Die Zeilen b_t mit a_t(v) ≠ 0 trennen Y, sonst wäre M(v ⊗ w) = 0. An Koordinaten mit a_t(v) = 0 wird nicht dividiert. Die Konstanz der transportierten Rückkehr folgt also ohne Konstanz von R_z.

Anwendbarkeit: Der lokale VAR9-Schluss (§5.2 unten) liefert ein x mit Paarrang 6 = ρ. Sonst wäre B_z|_{N_v} = 0, D(v) = D^c(v) konstant, und es gälte 12 ≤ 9.

Eine Präzisierung zum Wortlaut „Nun ist der Anker x generisch“: x ist nur aus einer nichtleeren offenen Menge konstanter Vektoren gewählt. Q20-hull braucht davon nur zweierlei: a_t(x) ≠ 0 für alle t und eine konstante, freie Rückkehr auf C ⊆ D(x). Auch die polare Identität braucht nur a(x) invertierbar (§2.2). Das genügt.

### 4.4 Q20-hull

**hergeleitet.** Sei ξ ≠ 0 konstant in Sym²X ⊗ C und von R^♯ auf dem konstanten Lift λ(ξ) annulliert. Dann annulliert R_z ⊆ R^♯ ⊗ F den Lift, also ist Q(ξ) = 0 mit konstantem ξ. Die Argumente aus §2.2 laufen mit dem Anker x₀ und der konstanten Rückkehr E auf C, und sie geben ξ = 0. Die Konstanz von ker Q wird dabei nicht benutzt, nur die Konstanz der Relation. Also ist Sym²X_k ⊗ C_k → (R^♯)^* injektiv, und es folgt 20 ≤ dim R^♯ ≤ 19. Nr. 6 fällt.

**Urteil: trägt.** Keine Lücke.

## 5. Prüfpunkt 5: A9-2 §6

### 5.1 DC9 und VAR9 (Vorstufen)

**hergeleitet (DC9).** Die Kontraktion von R_z an v ist nach SN surjektiv auf Y^*. Weil G_z(v, ·) = 0, ist sie gleich der Kontraktion von R^c. Die Bedingung „p(x, y) ∈ p(v, Y)“ zerfällt in die R^c-Bedingung mit eindeutigem y′ = E^c_y x und in die Bedingung r(x, y) = 0 für r ∈ G_z. Also gilt D(v) = D^c(v) ∩ B_z^⊥, und auf D(v) ist E^v = E^c. Weil R_z|_{Z⊗Y} = R^c|_{Z⊗Y}, liegt D^c(v) in N_v.

### 5.2 VAR9 nachgerechnet

**hergeleitet.** Der Bericht begründet VAR9 nur knapp. Ausgeschrieben: R_{v,0} = {r ∈ R_z : r(v, ·) = 0} hat Dimension l. Die Kontraktion κ_x : R_{v,0} → Y^* hat den Rang des Paarsterns (v, x). Für w ∈ Z ist der Rang q und der Kern G_z. Das Bild Im_w hat das Annullat {y : p(w, y) ∈ p(v, Y)} = N_v. Zerlege R_{v,0} = K ⊕ G_z. Dann ist der Rang von κ_w + τκ_x mindestens q plus der Rang des Blocks β : G_z → Y^*/Im_w ≅ N_v^*, r ↦ r(x, ·)|_{N_v}. Das ist der niedrigste Term des Schurkomplements. Also rk β ≤ ρ_v − q, wobei ρ_v der größte Paarrang an v ist. Daraus folgt VAR9 (ρ_v ≤ ρ) und der lokale Spezialfall (ρ_v ≤ q ⇒ B_z|_{N_v} = 0). Charakteristik spielt keine Rolle.

### 5.3 Rang-eins-Befund und G6

**hergeleitet.** Für H ⊆ S_Z ⊗ Q^* mit Kontraktionen vom Rang ≤ 1 gilt: Sind die beiden Basisauswertungen φ₁t₁ und φ₂t₂ mit unabhängigen t_i und nichtnullen φ_i, so müssen φ₁ und φ₂ proportional sein. Sonst hätte die Summe Rang 2. Dann ist dim H ≤ 1. Andernfalls liegt H in S_Z ⊗ T. Das gilt in jeder Charakteristik.

Es ist dim C₀ ≥ g − 2 = 3. Wäre dim G_v ≤ 1 generisch, so wäre dim C₀ ≤ 2. Also ist generisch G_v = S_Z ⊗ T_v. Für generische unabhängige konstante v, w mit T_v ≠ T_w wäre die Einschränkung von C₀ auf N_{v+w} injektiv, weil S_Z ⊗ T_v ∩ S_Z ⊗ T_w = 0. Das widerspricht dim ≤ 2 an v + w. VAR9 gilt an jedem v, nicht nur generisch. Also ist T_v = T, G_z ⊆ S_Z ⊗ J(T) und dim J(T) = 1 + 2 = 3. Bei g = 5, 6 folgt B_z = J(T), und bei g = 6 ist G_z = S_Z ⊗ B_z.

### 5.4 Die drei Zweige bei l = 11 (§6.2)

**hergeleitet.** γ = 0: G^c ⊆ S_Z ⊗ J(T_z) ist eine algebraische Identität in z. Bei T_z ≠ T_w folgt G^c ⊆ S_Z ⊗ J₀, also 5 ≤ 2. Also ist T_z konstant. γ = 1, dim S = 2: Hier ist B_z konstant nach RP. γ = 1, dim S ≤ 1: Es gilt G_z = G^c + R_S mit R_S ⊆ S ⊗ Y^*. Für konstantes x ∈ S^⊥ \ Z ist R_S(x, ·) = 0, also ist die Kontraktion von G_z an x gleich der von G^c und konstant. Wegen G_z = S_Z ⊗ B_z und x ∉ Z = S_Z^⊥ ist diese Kontraktion ganz B_z. Ein solches x gibt es, denn dim S^⊥ ≥ 3 > 2. In allen Zweigen ist R_z = R^c + G_z konstant, und SV verlangt 16 < 15.

Die offenen Reste in §6.3 (l = 10 mit q = 5; q = 6 überall) sind ehrlich als offen ausgewiesen. Der Teilkerntest RK+ streicht nichts. Die t-Werte stimmen: (6,10,15,1,2) hat t = 2, e = 0, und 7 ≥ 7 ist erfüllt; bei l = 11 ist t = 3, e = 1 und s − e ≤ 1.

**Urteil: trägt.** Keine Lücke.

## 6. Prüfpunkt 6: A9-2 §7.2 (Nr. 12, q = 7, γ = 0)

**hergeleitet (Qrange).** Der Rang d von Q_D über F ist die Dimension von R_z eingeschränkt auf V = λ(Sym²X ⊗ C). Im stabilen Zweig ist R_z|_V = L_c + F r_*|_V. Der konstante Raum R^♯|_V hat nach Q20-hull Dimension 20 und höchstens dim L_c + 3. Gilt d = dim L_c + 1, so folgt 20 ≤ d + 2. Gilt d = dim L_c, so liegen alle Koeffizienten von r_*|_V in L_c, und d = 20. Also ist 18 ≤ d ≤ 20.

**hergeleitet (C*).** Für y = E_c w gilt p(x′, y) = Q_D(x′w ⊗ c). Also ist 𝒞_* = (1 ⊗ Q_D)(ker Θ) und dim 𝒞_* = 40 − dim(ker Θ ∩ X ⊗ K_Q). Die Abbildung U_e ist surjektiv, weil P̄ = P_D + p(X, y_e). Für x ∧ x′ ↦ x ⊗ U_e(x′) − x′ ⊗ U_e(x) mit Rang e₀ = 20 − d habe ich den Rang in einer an ker U_e angepassten Basis gezählt: (4 − e₀)e₀ + e₀(e₀ − 1)/2 = 6 − (4 − e₀)(3 − e₀)/2. Das gibt 5, 3, 0 für e₀ = 2, 1, 0.

**d = 18.** Eine lineare Syzygie ℓ₁Q₁ + ℓ₂Q₂ = 0 hat unabhängige ℓ_i. Kürzen gibt Q₁ = ℓ₂L und Q₂ = −ℓ₁L. Jede weitere Syzygie ist ein Vielfaches, denn ℓ₁′ℓ₂ = ℓ₂′ℓ₁ und die ℓ_i sind teilerfremd. Also ist dim 𝒞_* ≥ 39 und dim 𝒞 ≥ 39 + 5 = 44 > 43.

**d = 19.** Die Abbildung X ⊗ K_Q → V₃ ist injektiv, also dim 𝒞_* = 40. Wegen dim 𝒞 = 43 = 40 + 3 ist 𝒞 ∩ (X ⊗ P_D) = 𝒞_*. Die Dreifachidentität gibt x₁ℓ₂₃ − x₂ℓ₁₃ + x₃ℓ₁₂ = 0. Nach dem Koszul-Komplex für die reguläre Folge x₁, x₂, x₃ in Grad 1 gilt ℓ_ij = x_i c_j − x_j c_i. Ich habe die Koeffizienten α = c₃, β = −c₂, γ = c₁ gegen die drei Koszul-Syzygien abgeglichen. Es wird nicht durch 2 geteilt. Danach Q′_i = x_i L, und es folgt p(x_i, y_e − y_*) = 0, gegen SN.

**d = 20.** Wie in §2.4, mit dim 𝒞 ≥ 45 > 43. SN gilt nach Erweiterung von F zum algebraischen Abschluss als Voraussetzung, und der Kürzungsschluss braucht keinen abgeschlossenen Körper.

**hergeleitet.** CDIM gilt bei bewegtem R_z (§2.1). Die drei Endwidersprüche brauchen keine Stabilität, nur d ≥ 18. Im Zweig γ = 1 fehlt diese Untergrenze, und der Bericht weist den Rest q = 7, γ = 1, d ≤ 17 korrekt als offen aus.

**Urteil: trägt.** Keine Lücke.

## 7. Prüfpunkt 7: A9-3

### 7.1 Sättigung, DM9, PW9, UP9

**gerechnet.** Bei allen zwölf Profilen ist l > 5ρ − 18 (Vergleichswerte −3, 2, 7). Damit gilt Δ = 2 und η₁ = η₂ = 0. Die Listen „ε: q“ und die γ-Werte stimmen mit PZ+ überein. R3 ist bei Nr. 1–6, 10, 11 scharf: ⌈(l − ρ)/2⌉ = l − 2ρ + 3. Das gibt d_M = 15 + ρ, und PW9 und UP9 erzwingen c = 1. Daraus folgen dim E₀ = 10, dim E₁ = n = 11 − ρ und dim(E₁ ∩ B) = n − 1 = s + dim U_C, und zwar sowohl bei j = 2 (dim U_C = 3) als auch im Geradenzweig (dim U_C = 2). Die Tabelle in §4.1 stimmt in allen Einträgen.

PW9 habe ich nachgerechnet. Die Kreuzpaarung J × J′ ist perfekt. Die Bilder von E₀ → J² und 𝒩 → J′² sind orthogonal. Ihre Kerne haben die Dimensionen z_M und d_M, wobei (𝒩 : M₃) ⊆ 𝒩 gilt, weil 1 ∈ M₃.

Randfall Nr. 1: d_pair = 0, I₁ = L, AP/M₃P = 0, d_M = 56 − 38 = 18. Es wird nirgends durch d_pair geteilt.

### 7.2 Kurze Ketten

**hergeleitet.** W2 setzt d = dim E_{i+1} ≥ 2 voraus. In jedem Gebrauch ist diese Untergrenze vorher aus KQ gesichert. Bei Gleichheit in W2 gelten AE_{i+1} = E_i und dim(E_{i+1} ∩ B) = d − 1.

Die Rang-eins-Alternative bei 2 → 2: Die g_{j,i} haben gemeinsamen Kern null. Ihre Bilder spannen AE_{i−1}/E_{i−1} auf, und das hat Dimension 2. Für i = 2 folgt das aus dim A(E₁ ∩ B) ≥ n + 2, für i = 3 bei Nr. 1 aus AE₂ = E₁. Also gibt es eine injektive Richtung. KQ darf nach Basiswechsel mit dieser Richtung angewandt werden, denn S_i hängt nur von A ab. Der Bericht sagt den Basiswechsel nicht ausdrücklich, er ist aber zulässig.

Die Ketten 10 → 8 → 6 → 4 → 2, 10 → 7 → 5 → 3 und 10 → 6 → 4 → 2 sind erzwungen. Das jeweils letzte W2 steht bei Nr. 1 und Nr. 5 im Grenzfall d = 2.

### 7.3 Reichweite von K7

**hergeleitet.** Der Beweis in §4.3 trägt. Ist dim(A|_S)² ≤ 6, so hat der Stabilisator nach Kneser Dimension ≥ 2. Die Blöcke sind die Atome des Stabilisators, und darauf ist der blockinterne Stabilisator skalar. Daraus folgt dim T_I ≥ 2 dim A|_I − 1. Ein Block mit dim T_I ≥ 2 liefert in bT_I ⊆ E₀ einen B-Vektor auf I, und ein a ≠ 0 mit a|_I = 0 tötet ihn. Ebenso für zwei eindimensionale Blöcke.

K7 braucht nur B ⊆ E₀ mit Kodimension 1 und A²b ⊆ E₀. Das ist bei allen sechs Kettenprofilen und in den Geradenzweigen erfüllt (c = 1). Der externe Eingang ist der lineare Kneser-Satz (Mirandola–Zémor, Thm. 3.3). Ihn habe ich nicht neu geprüft.

Die Endschritte: Bei Nr. 1 gilt A²b ⊆ AE₃ = E₂ mit Dimension 6. Bei Nr. 5 gilt A²b ⊆ AE₂ = E₁ mit Dimension 6. Bei Nr. 3 ist A²b = E₁, und mit dem Koordinatenschluss im zweidimensionalen E₃ ∩ B entsteht ein Widerspruch.

### 7.4 SL mit c′ = 2

**hergeleitet.** Es gilt dim U′ = ρ − c′ und dim L′/I′₁ = l − ρ. Die beiden gestapelten Bilder spannen L′/I′₁ auf, und die Paarverluste sind gleich. Also gilt rk T ≥ ⌈(l − ρ)/2⌉ = dim U′ (2, 3, 3), und T ist injektiv. Ein Kerntupel von H′ hat nach der zweiten und dritten Gleichung modulo I′₁ die Komponente v₃ ∈ ker T = 0. Dann sind v₁ = v₂ = 0 nach Injektivität von f′₁. Das gilt auch bei dim U′ = 2. H′ ist wohldefiniert, weil U_C = U ∩ (V^* ⊗ C′) und damit f_x(U_C) ⊆ C′ für alle x. Es folgen p_* ≤ 3 < 5 und P5 mit s = 4, 3, 3.

Der Geradenzweig c′ = 1 ist ebenfalls in Ordnung. Mit x₃ = w₀ erzeugt H auf U_C³ ganz C³ ((c,0,0), (0,−c,0), (0,0,−c)), obwohl dim U_C = 2. Die Inklusion C³ ⊆ ker θ ist basisunabhängig, weil ein Basiswechsel auf L³ komponentenweise wirkt.

**Urteil: trägt.** Keine Lücke. Die Spalte t in §2 ist eindeutig, wenn man (C+) mitnimmt. Für Nr. 7–9 und 12 ließe (S_t) allein auch kleinere t zu. Für den Ausschluss spielt t keine Rolle.

## 8. Prüfpunkt 8: A9-4 §5 und §6

### 8.1 BR2 bei j = 2

**hergeleitet.** Aus der Blockform gelten D_i = 0 und C′_iB′_i = 0 (Koeffizienten τ und τ² des formalen Schurkomplements). Es ist T = B′₂(N) + B′₃(N) mit dim 2 = δ, und (B′₂, B′₃) ist auf N injektiv. Haben beide Blöcke Rang ≤ 1, so sind die Bildgeraden verschieden, weil sie T aufspannen. Auch die Kerngeraden sind verschieden, sonst gäbe es einen gemeinsamen Kern. Dann ist B′₂ + B′₃ ein Isomorphismus N → T. Rang 2 ist eine offene Bedingung an αB′₂ + βB′₃. Zwei generische unabhängige Ergänzungsrichtungen y₂, y₃ haben also beide Rang-2-Blöcke. Daraus folgen T ⊆ ker C′_{y_i}, rk C′_{y_i} ≤ ρ − 2 und L₀ = C′_{y₂}(I) + C′_{y₃}(I). Es ergibt sich l − ρ ≤ 2(ρ − 2), verletzt mit 5 ≤ 4 (Nr. 7) und 6 ≤ 4 (Nr. 8).

Der Schluss braucht weder Sättigung noch s noch Δ. Er braucht δ = 2, wie der Bericht sagt. Die Restlisten-Schranke T10 gilt damit auch bei δ = 2 und j = 2. Das Profil (4,9,13,2,2) hat j = 3 und war schon durch T10 gestrichen.

### 8.2 Teilkern mit P7 (Nr. 9)

**gerechnet.** Bei (6,11,15,0,3) folgt aus ZB t = 3 (5 ≤ 2t und 15 ≥ 12 + t), dazu dim M_* = 3 und dim 𝓡 = 6 − 5 = 1. Die Abbildung T² → L/I ist surjektiv, weil die Bilder von c₂ und c₃ den Raum L/I aufspannen.

**hergeleitet.** Aus f₂G₁ = f₁G₂ und f₃G₁ = f₁G₃ folgt modulo I, dass G₁(D) ⊆ M_*. Aus f₃G₂ = f₂G₃ folgt c₃g₂ = c₂g₃. Die Abbildung D → 𝓡 hat Rang ≤ 1, ihr Kern D′ hat Dimension ≥ 2. Für y ∈ D′ liegen E_y x₀ = y ∈ D und E_y x_i für i = 1, 2, 3 in π^{-1}(M_*), einem Raum der Dimension 3 + 3 = 6. Also gilt dim Ab(D′) ≤ 6, gegen P7. P7 gilt laut 4215 und ihrer Gegenlesung für jeden zweidimensionalen Teilraum von D. Δ, γ und η kommen nicht vor, daher fallen beide Zustände Δ = 1 und Δ = 2.

Die allgemeine Form RK+ in §6.3 ist richtig hergeleitet: Der Rang ist ≤ 2t − q₀, und es gilt dim π^{-1}(M_*) = s + k_U − t = m − t. Bei m = 9 wird RK+ nur in A9-2 §6.3 angewandt und streicht dort nichts.

**Urteil: trägt.** Keine Lücke.

## 9. Prüfpunkt 9: Zahlen, Abdeckung, Restliste

### 9.1 Abdeckung

**gerechnet.** Ich habe `restlisten.py` (nur gelesen, über `residue(9)` und `classify`) im Arbeitsverzeichnis aufgerufen. Es liefert 39 Profile nach FR/SV. Eines davon, (4,9,13,2,2), ist durch die Bildebenenrangschranke gestrichen. Es bleiben 38. Die Vereinigung der vier Paketlisten ist genau diese Menge, ohne Doppelungen außer (7,11,16,0,2).

Die Zustände: 36 Profile haben genau einen Wert Δ. Zwei haben zwei Werte. (7,11,16,0,2) hat Δ ∈ {0, 1}: Δ = 0 in A9-1 Nr. 6, Δ = 1 in A9-2 Nr. 12. (6,11,15,0,3) hat Δ ∈ {1, 2}: beide in A9-4 Nr. 9, ohne Δ-Abhängigkeit. Die Abdeckungslücke, die A9-1 §6 meldet, ist durch die Ergänzung von A9-2 geschlossen.

Bei den υ = 1-Profilen in A9-2 fällt Δ = 0 durch FR oder SV. Bei den υ = 2-Profilen in A9-3 und A9-4 Nr. 1–8 schließt l > 5ρ − 18 Δ ≤ 1 aus.

### 9.2 Zahlen der übrigen Zeilen

**gerechnet.** Ich habe nachgerechnet und in Übereinstimmung gefunden:

- A9-2 §2: j, λ, q-Bereiche aus PZ9.
- A9-2 §§3–4: g = 5, 3, 4 bei q = 5 für Nr. 5–7; dim N_v und dim J₀.
- A9-2 Nr. 1–4: Nullverlust 16 ≤ 9; VZ mit g = 2 = 2 dim J₀; SV 20 < 12; FR 12 ≤ 9.
- A9-3 §2 und §4.1: alle Einträge.
- A9-4 §2.1: ε und q.
- A9-4 §§3–4: dim L₀, rk C′, dim U_C, U′, L′, d_M = 16 + ρ, die DM-Zwischenwerte, c = 2, dim E₁ = 13 − ρ, dim(E₁ ∩ B) = 11 − ρ.
- A9-4 Blocklemma: Kodimension 2 und dim E₁ ≥ 3.

### 9.3 Restliste A9-2 §8

**hergeleitet.** Die Restliste in A9-2 §8 stimmt mit der Tabelle in A9-2 §2 und mit meiner Lesung überein (§11). Formale Kleinigkeit: In A9-4 §1 ist der Auftragsblob auf 38 Zeichen verkürzt (`…bacbfb6de` statt `…bacbfbfb6de` wie in A9-1). Am Inhalt ändert das nichts.

**Urteil: trägt.**

## 10. Eingänge

**übernommen, nicht neu geprüft:**

- `n4_rank_ge_six` (Untergrenze 6m + 2, Lean in der Erkundung), Normalform, SN, B4.
- Familie: ZB, SB, PZ+, Lemma 2, P5, BLOCK; Gegenlesung `opus-gegenlesung-familie-4m.md`.
- 4210 gesättigt: PEN, ROOT, SV, STR (Striktheit), Q20-Beweisgerüst; 4210 Schlupf eins §2.1: FR-V, ROOT-V ohne volle Sättigung.
- 4212/4213/4214: KL, R3, SAT, KQ, W, W2, K7, SL, RP, CS-Z, Blocklemma, mit ihren Gegenlesungen.
- 4211 §4.1 (VZ): Gegenlesung `opus-gegenlesung-4211.md`, Prüfpunkt 2, keine Lücke. Damit ist der offene Punkt der Restliste (§1.2, „4211 nicht gegengelesen“) am Lesestand erledigt.
- 4215 und Beweisfassung: QS, I1, P7, P-sub, polare Identität (R). Die polare Identität habe ich zusätzlich aus B4 nachgerechnet (§2.2).
- Linearer Kneser-Satz (Mirandola–Zémor), externer Eingang.

**Bausteine aus den m = 8-Paketen (Eingang nach Auftrag), Verwendung in A9-2:**

| Baustein | Quelle | Verwendung | trägt ein Ausschluss daran? |
|---|---|---|---|
| CS-Z bei Δ = 1 ohne gesättigte Budgets, beide γ | A8-3 §6.1 | §3.1: Zerlegung R_z = R^c + G_z mit ε = 0, stabiler Zweig R_z = R^c + F r_*, dim R^c = 9 + l − 1 | ja: alle Ausschlüsse in A9-2 Nr. 3–11 und Nr. 12 bei q = 7 |
| VAR/VZ | A8-3 §6.1 (dort aus 4211) | §3.2 VAR9, lokaler Spezialfall; VZ bei q = ρ | ja: Nr. 3, 4 (VZ), Nr. 6 (lokales VAR9 vor dem Transport), Nr. 10, 11 (Rang eins bei q = 5), Nr. 12 (D(v) = N_v bei q = 7). VAR9 habe ich in §5.2 nachgerechnet. |
| Teilkernfilter RK+ | A8-4 §5 (und A9-4 §6.3) | §6.3 bei Nr. 8–11 | nein, er streicht nichts |

A9-2 benutzt außerdem A9-1 §4 (konstantes R_z bei Nr. 12, Prüfpunkt 2) und A9-4 §6 (Prüfpunkt 8). Beide liegen in dieser Gegenlesung.

## 11. Offene Zustände nach meiner Lesung

Alle offenen Zustände haben υ = 1, Δ = 1, η₁ = η₂ = 0. q ist der Sternrang der konstanten Zweierscheibe mit ε = 0. Die Zeilen sind notwendige Bedingungen, keine Realisierbarkeitsbehauptung.

| Profil (ρ,l,h,δ,s) | j | offen | was vorliegt |
|---|---:|---|---|
| (6,10,15,1,1) | 2 | q = 5, 6; γ = 0, 1 | q = 5: G_z ⊆ S_Z ⊗ J(T), B_z = J(T), dim 3, G_z Hyperebene; q = 6: B_z ⊆ J₀, dim J₀ = 3, g = 4 |
| (6,10,15,1,2) | 1 | q = 5, 6; γ = 0, 1 | wie oben; RK+ mit t = 2 nur scharf (7 ≥ 7) |
| (6,11,16,1,1) | 2 | q = 6; γ = 0, 1 | G_z ⊆ S_Z ⊗ J₀, Dimension 5 in 6 |
| (6,11,16,1,2) | 1 | q = 6; γ = 0, 1 | wie oben; t = 3, e = 1 |
| (7,11,16,0,2) | 0 | q = 5, 6 (γ = 0, 1); q = 7 nur γ = 1 | q = 7: konstanter Kern C = D(x₀) der Dimension 2 an einem transportierten Anker; offen ist nur d = rk Q_D ≤ 17 |

Geschlossen nach meiner Lesung: alle sechs Zustände von A9-1, A9-2 Nr. 1–7 ganz, Nr. 10–11 bei q = 5, Nr. 12 bei q = 7 mit γ = 0, alle zwölf Profile von A9-3, alle neun von A9-4 (Nr. 9 in beiden Zuständen).

## Verbrauch

Ein Rechenblock, unter 30 Minuten. Keine Subagenten, keine Fremdmodell-Anfragen.

Gelesen habe ich:

- `CLAUDE.md`, den Auftrag, die vier Paketberichte vollständig;
- `opus-restlisten-4m-klein.md` §§0–6;
- `chatgpt-4210-gesaettigt.md` §§2.2–3.3;
- `chatgpt-familie-4m-einheitlich.md`, die Stelle zu PZ+;
- `chatgpt-4m-paket-a8-3.md` §6.1;
- die Inhaltsübersicht von `chatgpt-4m-paket-a8-4.md`;
- das Urteil von `opus-gegenlesung-4211.md`;
- die Programme `restlisten.py` und `zaehlung.py`, nur gelesen und importiert.

Die Zahlenkontrollen liefen in einem Arbeitsskript außerhalb des Repos. Prüfvermerke, `STATUS.md`, `LOG.md` und Begleitchat-Lesenotizen habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.
