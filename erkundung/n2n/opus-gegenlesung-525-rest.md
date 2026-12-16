Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der drei letzten Zustände bei ⟨5,2,5⟩, Länge 38 (Opus)

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-525-rest.md`. Gegenstand: `erkundung/n2n/antigravity-rest-525.md` (im Folgenden „der Bericht“, Paragraphen §n beziehen sich auf ihn, wenn nichts anderes dasteht).

## 0. Lesestand, Gelesenes, Urteile

**übernommen (Git).** Lesestand ist der erste Commit auf der First-Parent-Linie von `main`, der die Auftragsdatei enthält: `055002d9fd771b790a2c4777b0d676444c10bfd7` (Merge #1378). Angelegt wurde die Datei im eingemergten Commit `85ea29581e8faac6f8f76b480835a43cb64539cb`. Mein Zweig zweigt von `055002d` ab.

**übernommen (Gelesenes).** `CLAUDE.md`; die Auftragsdatei; `versuche/README.md` und `versuche/V-S0-astra-block.md` (eine Datei zu 71, 75 oder 82 gibt es dort nicht); der Bericht vollständig; `erkundung/n2n/chatgpt-525-rest-v.md` vollständig; `erkundung/n2n/codex-astra-werkzeug-s0.md` vollständig; `erkundung/n2n/opus-gegenlesung-525-rest-tv.md` §5 (Restliste); `erkundung/n2n/antigravity-gegenlesung-astra-s0.md` §0 und die Gliederung von §1; `erkundung/radar/fable-schur-stabilitaet.md` §3.3 und §5.2. Die älteren Eingänge der Kette (Werkzeuge, Sternprofile, T-Bericht) habe ich nicht erneut gelesen. Ihre Aussagen übernehme ich so, wie der Bericht und `chatgpt-525-rest-v.md` sie zitieren. Keine Subagenten, keine Fremdmodell-Anfragen, keine Literatur an der Quelle gelesen.

**Urteile je Zustand (hergeleitet, soweit nicht anders gesagt).**

| Zustand | Urteil | Kurzbegründung |
|---|---|---|
| 75 | **trägt** | Alle Schritte nachgerechnet. Lemma B1 braucht keine Separabilität (§1.3). Kleine Glättung in Schritt 2 (R5), keine Lücke. |
| 82, κ = 2 | **trägt** | Die Alternative (A)/(B′) folgt sauber aus t_H = 5. Der schiefe Fall und die (1,1)-Kompression ohne gemeinsamen Kern haben rk H_C ≥ 6 und kommen bei h = 20 gar nicht vor (§3.2). Die Programme bestätigen das über GF(2) und GF(3). |
| 71 | **trägt mit Reparatur** | Schritte 1–3 tragen. In Schritt 4 gibt es einen Vorzeichenfehler in (⋆), der folgenlos bleibt (R1). Die F-Rationalität von Γ und die Birationalität von t ↦ w(t) brauchen eine genauere Begründung (R2, R7). Schritt 5 trägt nach meiner Lesung. Die Spezialisierung in Charakteristik 2 braucht einen Zusatz (R3). Drei Bausteine stammen aus der Literatur und sind nicht an der Quelle gelesen (L1–L3 in §4.6). |

**hergeleitet (Gesamtbild).** Relativ zur Ausschlusskette (`opus-gegenlesung-525-rest-tv.md` §5, `codex-astra-werkzeug-s0.md` mit seiner Lesung, `chatgpt-525-rest-v.md` mit C23, CONE und den drei Büscheln) und relativ zu den Literaturbausteinen L1–L3 bleibt nach meiner Lesung kein Zustand offen, in keiner Charakteristik (Tabelle §6). Daraus folgt R(⟨5,2,5⟩) ≥ 39 relativ zu diesen Eingängen. Das ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

**offen.** Eine zweite Lesung von §4 (71) halte ich für sinnvoll, aber nicht für zwingend. Lohnend wären die Schritte, die an Literatur hängen: L1 (Klassifikation der Flächen minimalen Grades), L2 (Erzeugung des Ideals einer glatten rationalen Quintik in Grad ≤ 4) und L3 (Spezialisierung, generische Integrität), dazu R3. Siehe §4.6.

---

## 1. Gemeinsame Grundlagen (Bericht §1)

### 1.1 Selbstdualität X ↔ Y (§1.1)

**hergeleitet.** Die vier Identitäten für (b, a, −τW) habe ich nachgerechnet. Sie stimmen, weil das koordinatenweise Produkt kommutativ ist und die beiden gemischten Identitäten die Rollen tauschen. Wichtig ist dabei: Die transponierte Zerlegung ist wieder eine Zerlegung der Länge 38. Nach der übernommenen Kette liegt sie deshalb in einem der drei Restzustände, und wegen l ∈ {5, 6, 8} liegt sie im selben Zustand. Damit sind alle Aussagen der Kette auch für die rechte Seite verfügbar. Das gilt auch für die rechte Fassung von C23 und CONE und für die Strukturaussagen zu 71 mit vertauschten Rollen. **trägt.**

### 1.2 Lemma A und Korollar A (§1.2)

**hergeleitet (Beweis von Lemma A).** Den Induktionsbeweis habe ich Zeile für Zeile nachvollzogen.
- Der Induktionsanfang n = 2 ist richtig (Gradargument in x₂).
- Die Zerlegung dim(S₁·W) = Σ_e dim V_e ist die Dimensionsformel der x_n-Gradfiltrierung.
- Die Einbettung S₁^{(n−1)}·U_e ⊆ V_e für e ∈ E stimmt, denn ℓp hat x_n-Grad ≤ e und Leitkoeffizient ℓ·lc_e(p).
- Ebenso stimmt U_{e_m} ⊆ V_{e_m+1}, denn x_n·p hat Leitkoeffizient lc_{e_m}(p).
- Die benutzten Indizes E ∪ {e_m+1} sind paarweise verschieden.

Für d − e = 0 gilt u_e ≤ 1 und dim S₁^{(n−1)}·U_e = n − 1 = f(n−1, 1). Der Grenzfall ist also gedeckt. Monotonie von f in k′ wird nicht gebraucht: Das Lemma auf einen Unterraum W′ ⊆ W anzuwenden genügt. Keine Charakteristikvoraussetzung. **trägt.**

**hergeleitet (Tabellenwerte, Programm §5 Teil 1).** Die Rekursion ergibt f(3,2) = 5, f(3,3) = 6, f(4,2) = 7, f(4,3) = 9, ebenso f(3,4) = 7 und f(4,4) = 10, wie im Bericht. Die Werte f(3,2), f(3,3), f(4,2), f(4,3) sind scharf: W = ⟨x₁², x₁x₂⟩, W = S₁ (n = 3), W = x₁·⟨x₁, x₂⟩ und W = ⟨x₁, x₂, x₃⟩ (n = 4) erreichen sie. Eine vollständige Aufzählung über GF(2) (n = 3, d ≤ 2, k′ ≤ 4; n = 4, d = 1; n = 4, d = 2, k′ = 2) und über GF(3) (n = 3, d = 2, k′ = 2; n = 4, d = 1) findet keinen Unterraum unter der Schranke. Für n = 4, d = 2, k′ = 3 über GF(2) und n = 3, d = 2, k′ = 3 über GF(3) gab es nur Stichproben, ebenfalls ohne Unterschreitung.

**hergeleitet (Korollar A).** Ich habe vier Punkte nachgerechnet:
- g = (g₁, …, g₅) sind die vorzeichenbehafteten 4×4-Minoren einer 4×5-Teilmatrix vom Rang 4 über K(x). Sie liegen in S₄ über K und sind nicht alle null. Aus L₀g ≡ 0 und ker L = ker L₀ über K(x) folgt Lg ≡ 0.
- Der Annullator von K_bild sind die Relationen Σ y_j g_j = 0 im Polynomring. Dafür braucht man, dass K unendlich ist. Daraus folgt dim W_g = k′.
- Der Annullator von N besteht aus den Koeffizienten (c_ij) mit Σ c_ij x_i g_j = 0. Also ist dim N = dim(S₁·W_g).
- Weder Körpererweiterung noch Charakteristik spielen eine Rolle.

**trägt.**

### 1.3 Lemma B1 und B2 (§1.3)

**hergeleitet (B1, Frage nach Separabilität).** Separabilität braucht das Lemma **nirgends**. Ich gehe die drei Stellen durch.
1. *Wahl von q₁, q₂.* Die Gaußabbildung q ↦ T_qZ₁ ist auf dem glatten Ort in jeder Charakteristik ein Morphismus. Die Bedingung q₂ ∈ T_{q₁}Z₁ ist also abgeschlossen. Sie ist echt, weil Z₁ eine irreduzible Fläche ist und keine Ebene: Dann gilt Z₁ ⊄ T_qZ₁ für jedes q. Auch eine entartete (in Charakteristik p etwa konstante) Gaußabbildung stört nicht. Benutzt wird nur Z₁ ≠ T_qZ₁, nicht die Variation der Tangentialebenen.
2. *Wahl von W₀.* Aus q_j ∉ T_{q_i}Z₁ folgt ⟨q₁,q₂⟩ ∩ T̂_{q_i} = ⟨q_i⟩. Das Bild von T̂_{q_i} im dreidimensionalen Quotienten hat also Dimension 2, ist also eine Gerade ℓ_i. Ein Punkt außerhalb ℓ₁ ∪ ℓ₂ liefert W₀ mit W₀ ∩ T̂_{q_i} = ⟨q_i⟩. Das ist reine lineare Algebra.
3. *ker dp₁ = 0 und Dominanz.* Der Tangentialraum von 𝒥 liegt in {(Ẇ, q̇₁, q̇₂) : q̇_i ∈ T_{q_i}Z₁, linearisierte Inzidenz}. Für Ẇ = 0 erzwingt die Inzidenz q̇_i ∈ T_{q_i}ℙ(W₀). Also gilt ker dp₁ ⊆ ⊕_i (T_{q_i}Z₁ ∩ T_{q_i}ℙ(W₀)) = 0. Daraus folgt, dass die Faser von p₁ durch (W₀, q₁, q₂) dort den Zariski-Tangentialraum 0 hat, also nulldimensional ist. Nach dem Faserdimensionssatz ist dann dim p₁(𝒥) = dim 𝒥 = 6 = dim Gr(3,5). Das gilt in jeder Charakteristik. Separabilität wäre nur für die Umkehrung nötig („dominant ⇒ generisch étale“), und die wird nicht benutzt.

Ergebnis: In Charakteristik 2 ist B1 gesichert. **trägt.** **hergeleitet (Nebenbemerkung).** Ein zweiter, ebenfalls charakteristikfreier Weg: Die Ebenen, die Z₁ in einem glatten Punkt nicht transversal treffen, bilden eine Familie der Dimension ≤ 2 + 3 = 5 < 6. Die Ebenen durch Sing Z₁ bilden ebenfalls eine echte Teilmenge. Eine generische Ebene trifft Z₁ also in deg Z₁ verschiedenen Punkten. Bei genau einem Punkt ist deg Z₁ = 1.

**hergeleitet (B2).** Die Inzidenz I_L ist ein ℙ¹-Bündel über Σ₂′, also irreduzibel von Dimension ≥ 5. Das Bild U₁ ist irreduzibel. Eine Gerade in U₁ durch einen glatten Punkt q liegt im eingebetteten Tangentialraum. Das gilt charakteristikfrei, denn die Gerade ist dort tangential. Die Faser über q bettet sich in ℙ(T_qU₁/q) ein. Aus 5 − dim U₁ ≤ dim U₁ − 1 folgt dim U₁ ≥ 3. Bei dim U₁ = 3 ist die Faser eine zweidimensionale abgeschlossene Teilmenge von ℙ², also ganz ℙ². Damit gilt T_qU₁ ⊆ U₁, also U₁ = T_qU₁. **trägt.**

### 1.4 Lemma C (§1.4)

**hergeleitet.** Lemma C ist die rechte Fassung von CONE für p = 4 (übernommen aus `chatgpt-525-rest-v.md` §2.2, gegengelesen in `opus-gegenlesung-525-rest-tv.md`). Die Dreizeilenbegründung für ≥ 10 wendet Astras Rechtecklemma auf den konstanten Oberraum R′ an. Das ist zulässig, weil R′ ⊗ F den Spann der eingeschränkten Originalzeilen enthält („durch Inklusion“, Astra §2.2). Gebraucht wird ohnehin nur die übernommene Schranke ≥ 11 bzw. ≥ 10. **trägt.**

---

## 2. Zustand 75 (Bericht §2): trägt

**hergeleitet (Schritt 1).**
- *Aus rk H_C ≤ 2 folgt dim span{λ₂, λ₃, λ₄} = 1.* Sind zwei der λ_i unabhängig, so treffen die Kantenvariablen F² × 0 und eine dritte unabhängige Richtung. Das gilt auch in Charakteristik 2, denn es kommen nur Vorzeichen ±1 vor. Bei λ_i = c_iβ ist die Koeffizientenmatrix [[c₃,c₄,0],[−c₂,0,c₄],[0,−c₂,−c₃]] alternierend vom Rang 2. Das Programm (§5 Teil 2a) bestätigt die Äquivalenz „rk H_C = 2 ⇔ Spann eindimensional, sonst 3“ vollständig über GF(2) und GF(3) mit Y = k³.
- *Der Erzeuger von R_{v,x₁} hat Rang 1.* R_{v,x₁} ist dual zu P/(B + q_{x₁}B) = L/I. Sein Erzeuger φ erfüllt φ(x_i, ·) = λ_i = c_iβ. Also ist φ = α ⊗ β.
- *Fortsetzung auf ganz X_{F̄}^5.* Die 18×18-Minoren von H verschwinden auf einer nichtleeren offenen Teilmenge von X_k^5. Diese Menge ist Zariski-dicht in X_{F̄}^5: Ein Polynom über F̄, das auf k^{25} verschwindet, zerfällt nach einer k-Basis seiner Koeffizienten in Polynome über k, die alle verschwinden. Die Formel „Projektionsrang = 15 + rk H_C“ braucht nur die Injektivität von f₁. Diese gilt auf Ω^⊥.

**trägt.**

**hergeleitet (Schritt 2).** Über jedem W ∈ Ω^⊥ besteht die Faser von 𝓘 aus genau einem Punkt. p₁(𝓘₀) ist abgeschlossen und dicht, also ganz Gr. Damit ist #(Z₁ ∩ ℙ(W)) = 1 für W ∈ Ω^⊥. *(R5, Glättung.)* Für dim Z₁ = 2 genügt das Folgende: Z₁ trifft jede Ebene ℙ(W), und eine Menge der Dimension ≤ 1 wird von einer generischen Ebene in ℙ⁴ verfehlt. Zusammen mit dim Z₁ ≤ 2 folgt dim Z₁ = 2. Nach B1 ist Z₁ = ℙ(V₃). Zur F-Rationalität: Die Punkte [α_W] = ℙ(W) ∩ ℙ(V₃) für F-rationale W ∈ Ω^⊥ sind F-rational und dicht in ℙ(V₃), denn W ↦ W ∩ V₃ ist auf einer offenen Menge ein surjektiver Morphismus. **trägt.**

**hergeleitet (Schritt 3).**
- *dim M ≤ 5.* Das folgt aus dem Rechtecklemma auf V₃^⊥ ⊗ Y (2×5, ≥ 6).
- *Generische rechte Faser genau eindimensional.* Für generisches α ∈ V₃ gibt es ein W ∈ Ω^⊥ mit W ∩ V₃ = Fα. Jedes β mit α ⊗ β ∈ R_z liegt dann im eindimensionalen R_z ∩ (W ⊗ Y*).
- *Korollar A* mit K = F und n_V = 3. K_bild ist F-rational, denn es ist der Spann der Werte der g_j über F.
- *Die drei Fälle.* Bei k′ = 1 entsteht auf 5×4 ein Verlust 3, also 8 < 9. Bei k′ = 2 bleibt auf 5×3 ein Rang ≥ 8, also ist dim(R_z ∩ X* ⊗ K_bild) ≤ 3 < 5. Bei k′ ≥ 3 ist 6 > 5.

Alle drei Fälle stimmen. **trägt.**

**Urteil 75: trägt** (relativ zu den Eingängen ρ = 5, h = 17, SN und Astras Rechtecklemma).

---

## 3. Zustand 82, κ = 2 (Bericht §3): trägt

### 3.1 Die Herleitung der Alternative

**hergeleitet (Schritt 1).**
- *t_H = 5.* Das ist übernommen: b₀ = 2κ + ⌈(q−κ)/2⌉ = 5 ≤ t_H ≤ h − 15 = 5.
- *Rang von π₃₄ ∘ H_C.* rk C₂′ = 2 für generisches x₂ ist κ = 2. C′_x hängt nur von x modulo ⟨v, x₁⟩ ab, denn f_v = 0 und f₁ ↦ 0 in Q. Der Rang von π₃₄ ∘ H_C ist 4 + rk(μ₄, −μ₃). Bei unabhängigen μ₃, μ₄ wäre er 6 > 5. Also ist π₃₄ auf im H_C injektiv, und ker(π₃₄ ∘ H_C) = ker H_C.
- *Folgerung 1* (ker C₂′ ⊆ ker C₃′ ∩ ker C₄′, R_W ⊆ W ⊗ K_W) ist richtig.
- *Folgerung 2.* Der Basiswechsel x₄ ↦ x₄ − c·x₃ ändert C₄′ zu C₄′ − c·C₃′. *(R6, Glättung.)* Statt „erhält“ besser: Die ganze Rechnung läuft in der neuen Basis wörtlich noch einmal, denn sie benutzt nur rk C₂′ = 2 und rk H_C = 5, und beide sind basisunabhängig.
- *Testvektor.* (Aw₀, −Bw₀, w₀) liegt im Kern. Daraus folgen [A,B]w₀ = 0 und λ₀(Aw₀) = 0, also Aw₀ = αw₀ und ABw₀ = αBw₀.
- *Die beiden Fälle.* Gilt Bw₀ ∈ kw₀, so annullieren q₂ und q₃ die drei Bilder von w₀, und es folgt (A). Sonst ist A = α·id, also C₄′ = αC₂′, und es folgt (B′).
- *Ausdehnung auf alle W.* Die beiden Bedingungen sind Bilder abgeschlossener projektiver Inzidenzen, also abgeschlossen. Sie überdecken eine dichte offene Menge der irreduziblen Gr(3,5). Also gilt eine von ihnen überall.

**trägt.**

### 3.2 Abdeckung: Ist der schiefe Fall enthalten?

**hergeleitet.** Die Alternative (A)/(B′) deckt alle Fälle ab, denn sie ist eine Folgerung, keine Fallliste. Jede Familie (C₂′, C₃′, C₄′) mit rk C₂′ = 2, ∑ im C_i′ = Q und rk H_C = 5 hat nach Folgerung 1 den gemeinsamen Kern ker C₂′ der Kodimension 2. Fable zählt die Auswertungen R_W → Y* als Raum von Abbildungen Q* → Y* vom Rang ≤ 2. In dieser Sprache ist das genau Fables Fall 1, die (0,2)-Kompression: alle Bilder in Π = K_W. Fables drei Fälle ordnen sich so ein:

| Fable §5.2 (vermutet, aus S17) | Lage unter rk H_C = 5 | Einordnung |
|---|---|---|
| 1. (0,2)-Kompression | wird erzwungen (Folgerung 1) | Rahmen für (A) und (B′) |
| 2. (1,1)-Kompression, R′ ⊂ X* ⊗ Fβ, dim R′ = 2 | innerhalb von Fall 1 genau (A) | (A) |
| 2′. (1,1)-Kompression **ohne** gemeinsamen Kern der Kodimension 2 | kommt nicht vor: rk H_C ≥ 6 | durch h = 20 ausgeschlossen |
| 3. schiefer Fall (Typ ⋀² k³) | kommt nicht vor: rk H_C = 9, in Charakteristik 2 rk H_C = 8 | durch h = 20 ausgeschlossen |
| (B′) (Sterne linear abhängig, A = α·id) | innerhalb von Fall 1 | (B′) |

**hergeleitet (Programm §5 Teil 2b).**
- Vollständige Aufzählung über GF(2) mit Y = GF(2)³ und über GF(3) mit Y = GF(3)², C₂′ jeweils in Normalform vom Rang 2, Bilder spannen Q. Von 258 048 bzw. 524 880 Familien haben 720 bzw. 28 512 den Rang rk H_C ≤ 5. Alle diese haben ker C₂′ ⊆ ker C₃′ ∩ ker C₄′, und alle erfüllen (A) oder (B′). Keine Ausnahme.
- Der schiefe Fall C_i′(u) = e_i × u hat Sterne vom Rang 2 und rk H_C = 8 über GF(2) bzw. 9 über GF(3) und GF(101).
- Für die (1,1)-Kompression ohne gemeinsamen Kodimension-2-Kern ergeben 1378 bis 3000 Stichproben über GF(2), GF(3) und GF(101) min rk H_C = 6.

Fables Fall 2′ und Fall 3 fehlen also nicht: Sie sind mit t_H = 5 unverträglich. Der Bericht braucht die Klassifikation S17 nicht. Seine Herleitung ist elementar und gilt über jedem Körper.

### 3.3 Ausschluss von (A) und (B′)

**hergeleitet (Schritt 2, Fall (A)).**
- *Unterfall d_S ≥ 1.* dim L(λ) ≥ 2 gilt auf ganz S = π₂(𝓘₀), denn für jeden Punkt von 𝓘₀ ist dim(W ∩ L(λ)) ≥ 2. Zwei nichtproportionale λ₁, λ₂ ∈ S geben einen Verlust ≥ 4 auf der rechten Dreierscheibe, also 9 < 10 gegen C23 (rechte Fassung, §1.1).
- *Unterfall d_S = 0.* Hier sind die Faserdimensionen 2 (ℓ = 2) und 4 (ℓ = 3) richtig. Also ℓ ≥ 4, und der Verlust auf ker λ₀ (5×4) ist 4. Das widerspricht Lemma C.

**trägt.**

**hergeleitet (Schritt 3, Fall (B′)).**
- Σ₂ ist abgeschlossen. Eine Komponente Σ₂′ mit dim Σ₂′ + 2 ≥ 6 existiert, weil Gr(3,5) irreduzibel ist.
- Für jedes α ∈ P gilt F(α) ≠ 0: 2 + 3 − 4 ≥ 1.
- U₁ ist abgeschlossen, und jeder Punkt liegt auf einer Geraden der Familie. Nach Lemma B2 enthält U₁ eine Hyperebene ℙ(H₄).
- *dim F(α) ≥ 2 generisch ist unmöglich.* Halbstetigkeit gibt dim F(α) ≥ 2 für alle α ∈ H₄. Dann folgt Verlust 4 auf P^⊥ ⊗ Y (3×5), also 9 < 10.
- *Korollar A mit n_V = 4.* Bei k′ = 1 widerspricht Lemma C. Bei k′ = 2 ist 7 > 3, gegen C23 rechts. Bei k′ ≥ 3 ist 9 > 8, gegen SN auf 1×5.

Alles nachgerechnet. **trägt.**

**Urteil 82 (κ = 2): trägt** (relativ zu t_H = 5 aus `chatgpt-525-rest-v.md` §3.1, C23, CONE und Konstanz von R bei Δ = 0).

---

## 4. Zustand 71 (Bericht §4): trägt mit Reparatur

### 4.1 Schritt 1 (R^c, R^+)

**hergeleitet.** Die Kernaussagen stimmen.
- *Exakte Dimension.* dim R^c ≥ 8, denn der Funktionalraum von T liegt in R^c (übernommen, Astra §3.2). dim R^c ≤ 8, denn sonst entstünde R^+ aus R^c und den drei Koeffizienten einer einzigen Ergänzungszeile. Dann wäre dim R^+ ≤ 12, gegen CONE (p = 5). Die Inklusion R^+ ⊆ R^c + ⟨Koeffizienten⟩ habe ich nachgerechnet: Aus s(z) ∈ V ⊗ k(z) für einen konstanten Raum V folgt, dass jeder Koeffizient von s in V liegt.
- *Basis aus konstanten Produktpunkten.* Der Funktionalraum von T liegt im Spann der Produkte beidseits statischer Gruppen, also konstanter Rang-1-Produktpunkte p ⊗ w. Wegen dim T = 8 = dim R^c wird R^c von solchen Punkten erzeugt. Man wählt acht unabhängige.
- *Die p_i sind paarweise verschieden (Frage des Auftrags).* Zwei unabhängige Rang-1-Elemente p ⊗ w₁, p ⊗ w₂ ∈ R_z mit demselben F-rationalen linken Faktor geben auf ker p ⊗ Y (4×5) Rang ≤ 8 < 9. Das gilt für beliebige Rang-1-Elemente, nicht nur für Produktzeilen. Je drei der p_i sind unabhängig (3×5-Argument, Astra §3.2). Also sind p₁, …, p₈ acht paarweise verschiedene konstante Punkte. Sie hängen nicht von z ab, auch nicht nach Spezialisierung.
- *(R4, Glättung.)* Der Unterpunkt „d_I = 1“ ist nach dem Vorstehenden überflüssig.

**trägt.**

### 4.2 Schritt 2 (Γ_z rein eindimensional, Grad ≤ 5)

**hergeleitet.**
- *Die Büschel.* Die Gleichung (p₀T_i* + p₁S_i*)w = p_iw ist genau die Bedingung p ⊗ w ∈ R_z = P*. Beide Richtungen sind im Bericht richtig begründet. Die drei Büschel M_i(p₀,p₁) kommutieren paarweise für jedes (p₀:p₁), denn [T_i + wS_i, T_j + wS_j] = [T_i,T_j] + w([T_i,S_j] + [S_i,T_j]) + w²[S_i,S_j] = 0. Das widerspricht nicht dem Vorbehalt in `chatgpt-525-rest-v.md` §3.3: Die sechs Matrizen kommutieren nicht, die Büschel bei festem w aber schon.
- *Γ_z ist rein eindimensional (Frage des Auftrags): ja.* Bei festem (1:t₀) sind die Punkte von Γ_z genau die gemeinsamen Eigenwerttripel (p₂,p₃,p₄) der drei kommutierenden Matrizen, und es gibt höchstens 5. Jedes gemeinsame Eigenwerttripel ist ein Diagonaltripel jeder simultanen Triangulierung (an der letzten nichtverschwindenden Koordinate eines gemeinsamen Eigenvektors abgelesen). Umgekehrt ist bei kommutierenden Matrizen jedes Diagonaltripel ein gemeinsames Eigenwerttripel, denn der zugehörige gemeinsame verallgemeinerte Eigenraum ist ≠ 0 und invariant. Die Zweige t̃ ↦ [1 : t : d_{2,r} : d_{3,r} : d_{4,r}] liegen also in Γ_z. Wegen der Eigentlichkeit der Fahnenvarietät liegt jeder Punkt von Γ_z über t₀ auf dem Abschluss eines Zweigs. Der Fall p₀ = 0 geht über s = p₀/p₁ ebenso. Isolierte Punkte gibt es nicht.
- *Gradschranke ≤ 5 (Frage des Auftrags): hält.* {p₁ = t₀p₀} ist die Hyperebene (x₁ − t₀x₀)^⊥. Bei generischen x₀, x₁ ist das eine generische Hyperebene. Γ_z ist intrinsisch, also hängt es nicht von der Basis ab. Eine generische Hyperebene trifft eine reduzierte Kurve in deg verschiedenen Punkten, in jeder Charakteristik. Die Hyperebenen, die in einem glatten Punkt tangential sind oder einen singulären Punkt treffen, bilden eine echte abgeschlossene Teilmenge des dualen Raums. Also ist Σ deg Γ_j ≤ 5.

**trägt.**

### 4.3 Schritt 3 (Hauptkomponente, p_a ≤ 1)

**hergeleitet.**
- *Mindestens 25 F-rationale Punkte.* Das liefert Astra §2.1 zusammen mit „verschiedene Produktpunkte haben verschiedene linke Faktoren“ (§4.1).
- *Höchstens 2 Produktpunkte auf einer Geraden, 4 in einer Ebene, 6 in einer Hyperebene.* Alle drei Schranken stimmen. Der Siebenpunkteschluss ist Astras Schluss mit L der Dimension 4 statt 3. Aus dim(L + TL) ≤ 7 − dim B′ ≤ 4 folgt TL = L. Ein T-invarianter Unterraum bei paarweise verschiedenen t_r ist koordinatengetragen, und damit hätte eine Zeile a_r = 0. Hat eine entartete Komponente ihre Hyperebene nicht über F, so spannen ihre F-rationalen Produktpunkte einen F-rationalen Raum. Dann greift die Ebenen- oder Hyperebenenschranke.
- *Maximalzählung ohne nichtentartete Komponente.* Ich komme auf höchstens 10 (zum Beispiel 3 + 2: 6 + 4; 2 + 2 + 1: 4 + 4 + 2) < 25. Also gibt es eine eindeutige nichtentartete Komponente vom Grad d ∈ {4, 5}. Bei d = 4 liegen ≥ 23 Produktpunkte auf ihr.
- *p_a ≤ 1.* Ein generischer Hyperebenenschnitt einer nichtentarteten integralen Kurve spannt die Hyperebene auf. Das folgt charakteristikfrei aus H⁰(I_Γ(1)) = 0 und H¹(I_Γ) = 0. Die fünf Punkte stellen fünf unabhängige Bedingungen an Quadriken. Die Quadriken des Berichts habe ich nachgerechnet. Mit 0 → S_{m−1} → S_m → (S/HS)_m → 0 und dem Hilbertpolynom 5m + 1 − p_a folgt p_a ≤ 1.

**trägt.**

### 4.4 Schritt 4 (d = 4 oder p_a = 0)

**hergeleitet (Fallaufteilung).** Die Fälle sind vollständig. Wenn eine Seite d = 4 oder (d = 5, p_a = 0) hat, greift 4a oder 4b. Sonst gilt auf beiden Seiten (5, 1), und das ist Schritt 5. Hat eine Seite (5, 1) und die andere d′ = 4, so ist die erste rational (birational zur Normalquartik). Dieser Fall wird über die Symmetrie in 4a erfasst.

**hergeleitet (4a).**
- *Der Schluss auf dem 3×3-Rechteck.* U = f·F[t]_{≤2} ⊆ X und V = g·F[t]_{≤2} ⊆ Y. U·V = fg·F[t]_{≤4} hat Dimension 5 < 6. Das stimmt, sobald (i) Γ ≅ ℙ¹_F über F gilt und (ii) R_z = span{p(t) ⊗ w(t)}.
- *(R2) F-Rationalität von Γ.*
  - *Normalquartik.* Ihr Ideal wird von Quadriken erzeugt (charakteristikfrei). Eine Quadrik durch ≥ 9 Punkte von Γ enthält Γ, denn 2·4 = 8. Also ist I(Γ)₂ der Lösungsraum eines F-linearen Systems und hat eine F-Basis. Γ ist damit als geometrisch reduzierte Kurve über F definiert.
  - *Glatte rationale Quintik.* Hier gilt dasselbe in jedem Grad m ≤ 4 (5m ≤ 20 < 25). Es genügt also, dass I(Γ) in Grad ≤ 4 erzeugt ist (L2: Regularität ≤ d − n + 2 = 3 nach Gruson–Lazarsfeld–Peskine, aus dem Gedächtnis, nicht nachgelesen). Der Bericht skizziert stattdessen ein Argument über die Projektion auf eine (1,3)-Kurve. Diese Skizze habe ich nicht vollständig nachgerechnet.
  - *Isomorphie mit ℙ¹_F.* Mit einem F-Punkt folgt Γ ≅ ℙ¹_F charakteristikfrei.
  - *Warum das zählt.* Ohne F-Rationalität wären U, V nur über einer rein inseparablen Erweiterung definiert, und dort ist das Rechtecklemma nicht verfügbar.
- *(R7) Birationalität von t ↦ w(t).* Die Begründung „wegen der X ↔ Y-Symmetrie“ ist richtig, aber zu knapp. Gebraucht wird, dass auch die Umkehrung [w] ↦ [p] über die generisch eindimensionale linke Faser durch Minoren rational ist. Dann sind beide Abbildungen zueinander invers. Bloße Injektivität auf Punkten genügt in Charakteristik p nicht, denn Frobenius ist injektiv, aber nicht birational.
- *(R7) Der Unterfall (4,5).* Die Behauptung „dim(F[t]_{≤4}·Y) = 9 nur für Y = h·F[t]_{≤4}“ ist richtig. Der Bericht begründet sie nicht. Ein kurzer Beweis: Die Kette Y ⊊ F[t]_{≤1}Y ⊊ … ⊊ F[t]_{≤4}Y wächst in jedem Schritt um mindestens 1. Bei Endwert 9 wächst sie also genau um 1, insbesondere ist dim(Y + tY) = 6. Für Y₁ = {y ∈ Y : ty ∈ Y} gilt dann dim Y₁ = 4 und Y = Y₁ + tY₁. Iteriert ergibt das Y = h·F[t]_{≤4}.

Mit R2 und R7 **trägt 4a.**

**hergeleitet (4b, Hankelfall).**
- *Aufbau.* R_z = H₉ ⊕ F(a* ⊗ b*) stimmt. Mindestens 21 gemeinsame Punkte spannen H₉. Der Koszulrang ist an der Monombasis ≤ h = 15, denn der Rang ist unterhalbstetig und M(t^r, ·) ist injektiv.
- *(R1) Vorzeichenfehler in (⋆).* Mit ℓ_i = (L_i, c_i) ∈ ker Hᵀ gilt ℓ_i ∘ f_j = ℓ_j ∘ f_i und ℓ_i(f_j(t^k)) = c_iα_jβ_k + L_i(t^{j+k}) außerhalb [r, r+4] bzw. c_iα_jβ_k − c_iβ_{j+k−r} innerhalb. (⋆) gilt in der angegebenen Form nur, wenn man **außerhalb** Φ_i(t^m) := −L_i(t^m) setzt, nicht +L_i. Mit +L_i kehrt sich das Vorzeichen um, sobald beide Exponenten außerhalb liegen, und gemischte Fälle passen gar nicht. Da L_i ein beliebiges Funktional ist, ist das eine Umbenennung. Die anschließende Fallarbeit benutzt nur (⋆) und Φ_i = c_iβ_{m−r} innerhalb, bleibt also gültig.
- *Fallarbeit r = 0, 1, 2.* Sie stimmt. Insbesondere sind die Zeilenproportionalitäten von H_b und die Reduktion über t ↦ 1/t richtig.
- *Rang 12 von H^poly.* Der Bericht begründet ihn knapp. Programm §5 Teil 3: Der Rang ist 12 für r = 0, 1, 2 über GF(2), GF(3) und GF(101).
- *Unabhängige Bestätigung des Endergebnisses (Programm §5 Teil 3).* Über GF(2) und GF(3) habe ich alle α, β ≠ 0 mit det H_b ≠ 0 aufgezählt (496 bzw. 39 204 Paare). An der vom Bericht gewählten Monombasis gilt dort stets rk H ≥ 16, ebenso an jeder zulässigen Monombasis. Mit Zufallsbasen über GF(10007) ist der generische Rang in allen Stichproben 16. Das gilt auch bei det H_b = 0, der Fall (4,4) ist also sogar ohne den Hankel-Schluss leer (vermutet, nur Stichprobe).

**trägt (mit R1).**

### 4.5 Schritt 5 (d = 5, p_a = 1)

**hergeleitet (Auftakt, Spezialisierung).**
- *(R3) Definitionskörper in Charakteristik 2.* E_z = Γ_z ist über F̄ gegeben. In Charakteristik p muss die reduzierte Kurve nicht über F selbst definiert sein, wohl aber über einer endlichen rein inseparablen Erweiterung F′ = k(z^{1/q}). F′ ist wieder ein rationaler Funktionenkörper über k. Man spezialisiert in z′ = z^{1/q} statt in z. Da Frobenius auf k bijektiv ist, durchläuft z₀ = z₀′^q ganz k. Die Schritte 5.1–5.5 laufen wörtlich weiter.
- *Spezialisierung.* Dass E_{z₀} für generisches z₀ integral, nichtentartet, vom Grad 5 und mit p_a = 1 ist, folgt aus generischer Flachheit und der Offenheit geometrischer Integrität in eigentlichen flachen Familien (L3, EGA IV 12.2.4, aus dem Gedächtnis).

**hergeleitet (5.1).** Existiert eine aktive Zeile, so ist ihr linker Büschel bewegt (übernommen). Ist E konstant, liegt die Gerade ℙ(S_t) in E, gegen Irreduzibilität. Also ist z₀ ↦ [E_{z₀}] nicht konstant, und generische Fasern sind verschieden. **trägt.**

**hergeleitet (5.2, Zählung h⁰ = 2).**
- *Die Quintikarten.* Eine integrale Kurve mit p_a = 1 ist glatt elliptisch oder rational mit genau einem Punkt mit δ = 1. Das ist ein Knoten oder eine gewöhnliche Spitze k[[t², t³]], auch in Charakteristik 2.
- *Die drei Rechnungen* (glatt; Knoten/Spitze mit glatten p_i; ein p_i im singulären Punkt) stimmen. Die Verklebung lautet genauer Q(a)R(a) = c·Q(b)R(b) mit einer Konstanten c ≠ 0. Sie bleibt nichttrivial (R mit R(a) = 1, R(b) = 0). Bei der Spitze funktioniert R = t − a auch in Charakteristik 2.
- *Sind p₁, …, p₈ paarweise verschieden (Frage des Auftrags)?* Ja, siehe §4.1.
- *Folgerung.* Der Kern der Einschränkung I₂(E_{z₂}) → H⁰(E_{z₁}, O(2) ⊗ I_{p}) ist I₂(E_{z₁}) ∩ I₂(E_{z₂}) und hat Dimension ≥ 3.

**trägt.**

**hergeleitet (5.3, Fläche S₀).**
- *Kein gemeinsamer Linearfaktor.* Q₁ und Q₂ haben keinen. Sonst läge E in V(m₁, m₂), einem Kodimension-2-Linearraum, oder es wäre Q₁ ∝ Q₂.
- *Eine einzige nichtentartete Komponente.* V(Q₁,Q₂) ist ein vollständiger Durchschnitt vom Grad 4. Nichtentartete Flächen in ℙ⁴ haben Grad ≥ 3, also gibt es genau eine nichtentartete Komponente S₀. Sie enthält beide Kurven.
- *deg S₀ = 4 ist unmöglich.* Dann wäre S₀ = V(Q₁,Q₂) reduziert und irreduzibel (CM, generisch reduziert). Es folgten I(S₀)₂ = ⟨Q₁,Q₂⟩ und S₀ · V(Q₃) vom Grad 8 < 10.
- *Also deg S₀ = 3.* Die Klassifikation glatter kubischer Rollfläche S(1,2) ≅ 𝔽₁ oder Kegel S(0,3) ist L1. Der Bericht gibt nur eine Skizze (Projektion aus einem Punkt), keinen Beweis. **übernommen (L1, aus dem Gedächtnis, nicht an der Quelle gelesen).** Die Klassifikation der Varietäten minimalen Grades (Del Pezzo, Bertini; Eisenbud–Harris 1987; Xambó 1981) gilt nach meiner Kenntnis über jedem algebraisch abgeschlossenen Körper, ohne Einschränkung an die Charakteristik.

**hergeleitet (5.4, Eindeutigkeit von S₀; Fragen des Auftrags).**
- *Klassenrechnung auf 𝔽₁.* Mit E ∼ aC₀ + bF, H = C₀ + 2F und K = −2C₀ − 3F ist E·H = a + b. Weiter E·(E + K) = −3a² + 11a − 10 = −(3a − 5)(a − 2). Also a = 2, b = 3 und E² = 8. Adjunktion für effektive Divisoren auf glatten Flächen gilt charakteristikfrei.
- *Transversalität.* E_{z₁} ≠ E_{z₂} sind irreduzibel, haben also keine gemeinsame Komponente. Bei E_{z₁}·E_{z₂} = 8 und acht verschiedenen gemeinsamen Punkten ist jede lokale Schnittzahl 1. Die p_i sind daher glatte Punkte beider Kurven, und es gibt keine weiteren Schnittpunkte. Transversalität muss nicht vorausgesetzt werden, sie folgt aus der Zählung.
- *Die acht Punkte bestimmen die Fläche (Frage nach der Scrollfamilie).* Eine elliptische Normalquintik liegt tatsächlich auf einer Einparameterfamilie kubischer Rollflächen, eine je Geradenbündel L vom Grad 2 (je g¹₂). Auf der Rollfläche zu L hat E die Klasse 2H − F mit F|_E = L. Die Zählung oben erzwingt aber L ≅ O_E(2)(−p₁ − … − p₈). Das wählt aus der Familie genau eine Fläche aus. Die Einschränkung H⁰(𝔽₁, O(F)) → H⁰(E, L) ist ein Isomorphismus, denn O(F − E) = O(−2C₀ − 2F) hat keine Schnitte. Die Leitgeraden sind also genau die Spannen der Divisoren des vollständigen Büschels |L|, das wegen h⁰ = 2 genau dieses g¹₂ ist. Damit ist S₀ durch E_{z₁} und die p_i bestimmt.
- *Kegelfall.* Auf 𝔽₃ ist b = 5 und m = 5 − 3a ≥ 0 mit a ≥ 1, also a = 1 und m = 2. Der Scheitel ist der singuläre Punkt von E_{z₁}, und S₀ ist der Kegel über der Projektion. Auch das ist durch z₁ bestimmt. Probe: Ẽ ∼ C₀ + 5F hat p_a(Ẽ) = 0, und mit δ = 1 im Scheitel folgt p_a(E) = 1. Das ist konsistent.
- *Übergang von generischem z₂ zu einer festen Fläche: folgt.* Bei festem z₁ gibt es höchstens zwei Kandidaten. Für jeden Kandidaten S ist {z₂ : E_{z₂} ⊆ S} abgeschlossen in der Parameterkurve. Zwei abgeschlossene Mengen, die eine dichte Menge überdecken, enthalten eine irreduzible Kurve ganz in einer von beiden.

**trägt** (relativ zu L1).

**hergeleitet (5.5, Abschluss).**
- *Geraden auf den Flächen.* Auf 𝔽₁ ⊂ ℙ⁴ sind die Geraden C₀ und die Fasern, und jede Faser trifft C₀. Auf dem Kegel geht jede Gerade durch den Scheitel.
- *Statische Zeilen auf U.* Jede bewegte Zeile hat ℙ(S_t) ⊆ S₀, also S_t ∩ U^⊥ ≠ 0, also dim S_t|_U ≤ 1. Die Koeffizientenrechnung C_t|_U ⊗ B_t = α_{t,1}(q_t ⊗ B_t) ∈ R′ stimmt in beiden Fällen α_{t,0} ≠ 0 und α_{t,0} = 0, ohne Division durch 2.
- *Widerspruch.* Aus W(CB) = I folgt (R′)^⊥ = 0, also dim R^+ ≥ 5·dim U ∈ {15, 20} > 14.

**trägt.**

### 4.6 Urteil 71 und was eine zweite Lesung prüfen sollte

**hergeleitet.** 71 trägt mit den Reparaturen R1 (Vorzeichen in (⋆)), R2 (F-Rationalität von Γ), R3 (Spezialisierung über k(z^{1/q})) und R7 (Birationalität von w, Lemma zu F[t]_{≤4}·Y). Keine dieser Reparaturen verändert den Weg.

**übernommen, nicht an der Quelle gelesen.** Drei Bausteine stehen außerhalb meiner Nachrechnung:
- **L1:** Flächen minimalen Grades in ℙ⁴ sind über jedem algebraisch abgeschlossenen Körper 𝔽₁ = S(1,2) oder der Kegel S(0,3). Gebraucht in 5.3.
- **L2:** Das Ideal einer glatten rationalen Quintik in ℙ⁴ wird in Grad ≤ 4 erzeugt. Gebraucht nur für die F-Rationalität in 4a, Fall d = 5, p_a = 0.
- **L3:** Generische Flachheit und Offenheit geometrischer Integrität. Gebraucht für die Spezialisierung in Schritt 5.

**offen.** Meine Lesung reicht für ein Urteil über §4. Wenn der Begleitchat eine zweite Lesung vergibt, sollte sie sich auf L1–L3 an der Quelle konzentrieren, dazu auf R3 (Spezialisierung in Charakteristik 2) und 5.4 (Scrollfamilie und Kegelfall). Schritte 1–3 und 4b sind durch Rechnung und Programm gut abgesichert.

---

## 5. Programme

**hergeleitet.** Ein Skript, Python 3 ohne Pakete; als `pruef.py` speichern und mit `python3 -I pruef.py` aufrufen, Laufzeit unter fünf Minuten (ein Rechenblock). Es prüft nur lineare Algebra über kleinen Primkörpern und keine Geometrie. Die Aufzählungen sind Kontrollen, keine Beweise. Die Beweise sind die Herleitungen oben.

```python
"""Kontrollrechnungen zur Gegenlesung von antigravity-rest-525.md (Teile 1-3). Python 3, keine Pakete."""
import itertools, random
from functools import lru_cache

def rank_mod(rows, p):
    """Rank of a list of integer row vectors over GF(p)."""
    M = [[x % p for x in r] for r in rows]
    if not M: return 0
    ncols = len(M[0]); r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r

def transpose(A): return [list(x) for x in zip(*A)]

# ---------- Teil 1: Lemma A ----------
@lru_cache(None)
def f(n, k):
    if n == 2: return k + 1
    best = None
    def comps(k):
        if k == 0: yield (); return
        for u in range(1, k + 1):
            for rest in comps(k - u): yield (u,) + rest
    for c in comps(k):
        v = sum(f(n - 1, u) for u in c) + c[-1]
        best = v if best is None or v < best else best
    return best

print("Teil 1: f(n,k)")
for n in (2, 3, 4):
    print(" n=%d:" % n, [f(n, k) for k in range(1, 6)])

def monomials(n, d):
    return [m for m in itertools.product(range(d + 1), repeat=n) if sum(m) == d]

def mult_dim(W, n, d, p):
    """dim S_1 * W, W list of coefficient vectors over monomials(n,d)."""
    mons = monomials(n, d); mons1 = monomials(n, d + 1); idx = {m: i for i, m in enumerate(mons1)}
    rows = []
    for w in W:
        for v in range(n):
            r = [0] * len(mons1)
            for c, m in zip(w, mons):
                if c:
                    mm = list(m); mm[v] += 1; r[idx[tuple(mm)]] += c
            rows.append(r)
    return rank_mod(rows, p)

def subspaces_min(n, d, k, p, limit=None, rng=None):
    """minimum of dim S_1 W over k-dim W in S_d (exhaustive over spanning k-tuples in RREF, or random)."""
    N = len(monomials(n, d)); best = None; cnt = 0
    vecs = [v for v in itertools.product(range(p), repeat=N) if any(v)]
    if limit is None:
        it = itertools.combinations(vecs, k)
    else:
        it = (rng.sample(vecs, k) for _ in range(limit))
    for W in it:
        if rank_mod(list(W), p) < k: continue
        cnt += 1
        v = mult_dim(W, n, d, p)
        best = v if best is None or v < best else best
    return best, cnt

rng = random.Random(1)
for (n, d, k, p, lim) in [(3,1,2,2,None),(3,1,3,2,None),(3,2,2,2,None),(3,2,3,2,None),(3,2,4,2,None),
                          (4,1,2,2,None),(4,1,3,2,None),(4,2,2,2,None),(4,2,3,2,20000),
                          (3,2,2,3,None),(3,2,3,3,30000),(4,1,2,3,None),(4,1,3,3,None)]:
    b, c = subspaces_min(n, d, k, p, lim, rng)
    print(" GF(%d) n=%d d=%d k'=%d: min dim S1*W = %s (f=%d) ueber %d Basistupel%s" %
          (p, n, d, k, b, f(n, k), c, "" if lim is None else " (Stichprobe)"))

# ---------- Teil 2: Koszul-Rest H_C bei 75 und 82 ----------
def HC_rank(C2, C3, C4, p):
    """C_i: matrices q x n (Y=GF(p)^n -> Q=GF(p)^q). H_C: Y^3 -> Q^3, rank over GF(p)."""
    q = len(C2); n = len(C2[0]); Z = [[0]*n for _ in range(q)]
    neg = lambda A: [[-x for x in r] for r in A]
    blocks = [[C3, C4, Z], [neg(C2), Z, C4], [Z, neg(C2), neg(C3)]]   # rows: components 2,3,4; cols: u23,u24,u34
    rows = []
    for br in blocks:
        for i in range(q):
            rows.append(sum((B[i] for B in br), []))
    return rank_mod(rows, p)

def mats(q, n, p):
    for v in itertools.product(range(p), repeat=q*n):
        yield [list(v[i*n:(i+1)*n]) for i in range(q)]

print("Teil 2a: ID 75 (q=1): rk H_C = 2 genau bei dim span(l2,l3,l4)=1, 3 bei >=2")
for p in (2, 3):
    bad = 0; tot = 0
    for l2, l3, l4 in itertools.product(list(mats(1, 3, p)), repeat=3):
        sp = rank_mod([l2[0], l3[0], l4[0]], p)
        if sp == 0: continue
        tot += 1; r = HC_rank(l2, l3, l4, p)
        if r != (2 if sp == 1 else 3): bad += 1
    print("  GF(%d), Y=GF(%d)^3: %d Tripel, Abweichungen: %d" % (p, p, tot, bad))

def kernel_basis(A, p):
    """basis of kernel of matrix A (rows) over GF(p)"""
    n = len(A[0]); M = [[x % p for x in r] for r in A]; piv = []; r = 0
    for c in range(n):
        pr = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][c], p-2, p); M[r] = [x*inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                fct = M[i][c]; M[i] = [(a - fct*b) % p for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fc in free:
        v = [0]*n; v[fc] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][fc]) % p
        basis.append(v)
    return basis

def matvec(A, v, p): return [sum(a*b for a, b in zip(r, v)) % p for r in A]

def alt_A(C, p, n):
    """(A): exists lambda in Y* with dim{phi in Q*: phi o C_i in k*lambda for all i} >= 2.
       Equivalent: exists hyperplane H=ker(lambda) of Y with dim(sum_i C_i(H)) <= 1."""
    for lam in itertools.product(range(p), repeat=n):
        if not any(lam): continue
        if next(x for x in lam if x) != 1: continue
        H = kernel_basis([list(lam)], p)
        imgs = [matvec(Ci, h, p) for Ci in C for h in H]
        if rank_mod(imgs, p) <= 1: return True
    return False

def alt_B(C, p, n):
    """(B'): some nontrivial combination sum c_i C_i = 0 and common kernel of codim <= 2."""
    common = rank_mod([r for Ci in C for r in Ci], p)
    if common > 2: return False
    for c in itertools.product(range(p), repeat=3):
        if not any(c): continue
        S = [[sum(c[i]*C[i][a][b] for i in range(3)) % p for b in range(n)] for a in range(len(C[0]))]
        if not any(any(r) for r in S): return True
    return False

print("Teil 2b: ID 82 (q=3), C2' in Normalform Rang 2, Bilder spannen Q")
for (p, n) in [(2, 3), (3, 2)]:
    C2 = [[1 if (i == j) else 0 for j in range(n)] for i in range(3)]
    C2[2] = [0]*n
    if n > 2:
        for r in C2: r[2:] = [0]*(n-2)
    stats = dict(tot=0, low=0, kerfail=0, altfail=0, A=0, B=0)
    for C3 in mats(3, n, p):
        for C4 in mats(3, n, p):
            if rank_mod(transpose(C2) + transpose(C3) + transpose(C4), p) < 3: continue   # images span Q
            stats['tot'] += 1
            if HC_rank(C2, C3, C4, p) > 5: continue
            stats['low'] += 1
            K = kernel_basis(C2, p)
            if any(any(matvec(Ci, k, p)) for Ci in (C3, C4) for k in K): stats['kerfail'] += 1
            a = alt_A([C2, C3, C4], p, n); b = alt_B([C2, C3, C4], p, n)
            stats['A'] += a; stats['B'] += b
            if not (a or b): stats['altfail'] += 1
    print("  GF(%d), Y=GF(%d)^%d:" % (p, p, n), stats)

# skew-symmetric 3x3 family: C_i(u) = e_i x u on Y = k^3 (plus zero columns)
def cross_mat(i, p):
    e = [0, 0, 0]; e[i] = 1
    # matrix of u -> e x u
    M = [[0]*3 for _ in range(3)]
    for j in range(3):
        u = [0, 0, 0]; u[j] = 1
        w = [e[1]*u[2]-e[2]*u[1], e[2]*u[0]-e[0]*u[2], e[0]*u[1]-e[1]*u[0]]
        for a in range(3): M[a][j] = w[a] % p
    return M
for p in (2, 3, 101):
    Cs = [cross_mat(i, p) for i in range(3)]
    # generic combination for C2 (rank 2), then the other two
    print("  schiefer Fall GF(%d): Raenge der Sterne" % p, [rank_mod(c, p) for c in Cs],
          " rk H_C =", HC_rank(Cs[0], Cs[1], Cs[2], p))

# (1,1)-compression without common codim-2 kernel: all C_i map hyperplane H into a line, images span Q
print("  (1,1)-Kompression ohne gemeinsamen Kodim-2-Kern, Stichprobe:")
rng = random.Random(7)
for p in (2, 3, 101):
    mn = 99; cnt = 0
    for _ in range(3000):
        n = 4
        Cs = []
        for i in range(3):
            # C maps e0,e1,e2 (hyperplane H) into line spanned by Q-basis vector e_0; e3 arbitrary
            M = [[0]*n for _ in range(3)]
            for j in range(3): M[0][j] = rng.randrange(p)
            for a in range(3): M[a][3] = rng.randrange(p)
            Cs.append(M)
        if rank_mod(transpose(Cs[0]) + transpose(Cs[1]) + transpose(Cs[2]), p) < 3: continue
        if rank_mod(Cs[0], p) != 2: continue
        common = rank_mod([r for C in Cs for r in C], p)
        if common <= 2: continue
        cnt += 1; mn = min(mn, HC_rank(Cs[0], Cs[1], Cs[2], p))
    print("   GF(%d): %d Faelle, min rk H_C = %d" % (p, cnt, mn))

def M(x, y, al, be, p):
    """x,y coefficient vectors in F[t]_{<=4}; returns (coeffs of x*y in F^9, a*(x) b*(y))."""
    out = [0]*10
    for i in range(5):
        if x[i]:
            for j in range(5):
                if y[j]: out[i+j] = (out[i+j] + x[i]*y[j]) % p
    out[9] = (sum(a*b for a, b in zip(al, x)) * sum(a*b for a, b in zip(be, y))) % p
    return out

def koszul_rank(basis, al, be, p, poly_only=False):
    """basis = [x0 (anchor), x1..x4]. rank of H: Y^6 -> (P/B)^4, computed as
       rank([H_full | B in every block]) - 4*dim B."""
    E = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    dim = 9 if poly_only else 10
    proj = (lambda v: v[:9]) if poly_only else (lambda v: v)
    Bv = [proj(M(basis[0], e, al, be, p)) for e in E]
    cols = []
    for blk in range(4):
        for b in Bv:
            c = [0]*(4*dim); c[blk*dim:(blk+1)*dim] = b; cols.append(c)
    rB = rank_mod(cols, p)
    for i, j in itertools.combinations(range(4), 2):
        for e in E:
            c = [0]*(4*dim)
            vi = proj(M(basis[1+j], e, al, be, p)); vj = proj(M(basis[1+i], e, al, be, p))
            c[i*dim:(i+1)*dim] = vi
            c[j*dim:(j+1)*dim] = [(-x) % p for x in vj]
            cols.append(c)
    return rank_mod(cols, p) - rB

def mono(i): v = [0]*5; v[i] = 1; return v
def mono_basis(r): return [mono(r)] + [mono(i) for i in range(5) if i != r]

def detHb(be, p):
    H = [[be[u+v] for v in range(3)] for u in range(3)]
    return rank_mod(H, p) == 3

def choose_r(al):
    for group in ((0, 4), (1, 3), (2,)):
        for r in group:
            if al[r]: return r

print("Teil 3: ID 71, (4,4)")
for r in (0, 1, 2):
    print("  Rang des Polynomteils H^poly an Monombasis, Anker t^%d:" % r,
          [koszul_rank(mono_basis(r), [0]*5, [0]*5, p, poly_only=True) for p in (2, 3, 101)])
for p in (2, 3):
    st = dict(tot=0, det_nz=0, viol_report_r=0, viol_all_r=0, rank_min_detnz=99)
    for al in itertools.product(range(p), repeat=5):
        if not any(al): continue
        for be in itertools.product(range(p), repeat=5):
            if not any(be): continue
            st['tot'] += 1
            if not detHb(be, p): continue
            st['det_nz'] += 1
            r0 = choose_r(al)
            rk = koszul_rank(mono_basis(r0), al, be, p)
            st['rank_min_detnz'] = min(st['rank_min_detnz'], rk)
            if rk <= 15: st['viol_report_r'] += 1
            if all(koszul_rank(mono_basis(r), al, be, p) <= 15 for r in range(5) if al[r]): st['viol_all_r'] += 1
    print("  GF(%d) vollstaendig:" % p, st)

rng = random.Random(3); p = 10007
res = {True: [], False: []}
for _ in range(60):
    al = [rng.randrange(p) for _ in range(5)]
    be = [rng.randrange(p) for _ in range(5)]
    if _ % 2:   # force det H_b = 0: choose be with a kernel vector g of H_b
        g = [rng.randrange(1, p) for _ in range(3)]
        # solve for be3, be4 so that rows 1,2 of H_b*g vanish (row0 free -> adjust be2)
        be[2] = (-(be[0]*g[0] + be[1]*g[1]) * pow(g[2], p-2, p)) % p
        be[3] = (-(be[1]*g[0] + be[2]*g[1]) * pow(g[2], p-2, p)) % p
        be[4] = (-(be[2]*g[0] + be[3]*g[1]) * pow(g[2], p-2, p)) % p
    basis = [[rng.randrange(p) for _ in range(5)] for _ in range(5)]
    res[detHb(be, p)].append(koszul_rank(basis, al, be, p))
print("  GF(10007), Zufallsbasis: generischer Rang h bei det H_b != 0:", sorted(set(res[True])),
      " bei det H_b = 0:", sorted(set(res[False])))
```

**hergeleitet.** Unveränderte Ausgabe des Laufs:

```text
Teil 1: f(n,k)
 n=2: [2, 3, 4, 5, 6]
 n=3: [3, 5, 6, 7, 8]
 n=4: [4, 7, 9, 10, 11]
 GF(2) n=3 d=1 k'=2: min dim S1*W = 5 (f=5) ueber 21 Basistupel
 GF(2) n=3 d=1 k'=3: min dim S1*W = 6 (f=6) ueber 28 Basistupel
 GF(2) n=3 d=2 k'=2: min dim S1*W = 5 (f=5) ueber 1953 Basistupel
 GF(2) n=3 d=2 k'=3: min dim S1*W = 6 (f=6) ueber 39060 Basistupel
 GF(2) n=3 d=2 k'=4: min dim S1*W = 8 (f=7) ueber 546840 Basistupel
 GF(2) n=4 d=1 k'=2: min dim S1*W = 7 (f=7) ueber 105 Basistupel
 GF(2) n=4 d=1 k'=3: min dim S1*W = 9 (f=9) ueber 420 Basistupel
 GF(2) n=4 d=2 k'=2: min dim S1*W = 7 (f=7) ueber 522753 Basistupel
 GF(2) n=4 d=2 k'=3: min dim S1*W = 10 (f=9) ueber 19979 Basistupel (Stichprobe)
 GF(3) n=3 d=2 k'=2: min dim S1*W = 5 (f=5) ueber 264264 Basistupel
 GF(3) n=3 d=2 k'=3: min dim S1*W = 6 (f=6) ueber 29694 Basistupel (Stichprobe)
 GF(3) n=4 d=1 k'=2: min dim S1*W = 7 (f=7) ueber 3120 Basistupel
 GF(3) n=4 d=1 k'=3: min dim S1*W = 9 (f=9) ueber 74880 Basistupel
Teil 2a: ID 75 (q=1): rk H_C = 2 genau bei dim span(l2,l3,l4)=1, 3 bei >=2
  GF(2), Y=GF(2)^3: 511 Tripel, Abweichungen: 0
  GF(3), Y=GF(3)^3: 19682 Tripel, Abweichungen: 0
Teil 2b: ID 82 (q=3), C2' in Normalform Rang 2, Bilder spannen Q
  GF(2), Y=GF(2)^3: {'tot': 258048, 'low': 720, 'kerfail': 0, 'altfail': 0, 'A': 576, 'B': 288}
  GF(3), Y=GF(3)^2: {'tot': 524880, 'low': 28512, 'kerfail': 0, 'altfail': 0, 'A': 23328, 'B': 7776}
  schiefer Fall GF(2): Raenge der Sterne [2, 2, 2]  rk H_C = 8
  schiefer Fall GF(3): Raenge der Sterne [2, 2, 2]  rk H_C = 9
  schiefer Fall GF(101): Raenge der Sterne [2, 2, 2]  rk H_C = 9
  (1,1)-Kompression ohne gemeinsamen Kodim-2-Kern, Stichprobe:
   GF(2): 1378 Faelle, min rk H_C = 6
   GF(3): 2304 Faelle, min rk H_C = 6
   GF(101): 3000 Faelle, min rk H_C = 6
Teil 3: ID 71, (4,4)
  Rang des Polynomteils H^poly an Monombasis, Anker t^0: [12, 12, 12]
  Rang des Polynomteils H^poly an Monombasis, Anker t^1: [12, 12, 12]
  Rang des Polynomteils H^poly an Monombasis, Anker t^2: [12, 12, 12]
  GF(2) vollstaendig: {'tot': 961, 'det_nz': 496, 'viol_report_r': 0, 'viol_all_r': 0, 'rank_min_detnz': 16}
  GF(3) vollstaendig: {'tot': 58564, 'det_nz': 39204, 'viol_report_r': 0, 'viol_all_r': 0, 'rank_min_detnz': 16}
  GF(10007), Zufallsbasis: generischer Rang h bei det H_b != 0: [16]  bei det H_b = 0: [16]
```

Lesehinweise.
- Teil 1: „Basistupel“ zählt geordnete, linear unabhängige Tupel, keine Unterräume. Die Minima betreffen dieselben Räume.
- Teil 2b: „low“ ist die Anzahl der Familien mit rk H_C ≤ 5. „kerfail“ und „altfail“ zählen Verletzungen von Folgerung 1 bzw. der Alternative. Beide sind 0. „A“ und „B“ zählen, wie oft (A) bzw. (B′) gilt, und können sich überlappen.
- Teil 3: „viol_report_r“ und „viol_all_r“ zählen Paare mit det H_b ≠ 0 und Koszulrang ≤ 15 an der Monombasis des Berichts bzw. an allen zulässigen Monombasen. Beide sind 0.

---

## 6. Tabelle der danach offenen Zustände

**hergeleitet (relativ zu den Eingängen der Kette und zu L1–L3).** Nach meiner Lesung fallen 71, 75 und 82 (κ = 2) in jeder Charakteristik. Die Ausschlüsse der Kette selbst habe ich nicht erneut nachgerechnet.

| Körperbedingung | danach offene Zustände | Bedingung |
|---|---|---|
| Charakteristik ≠ 2 | keine | relativ zur Kette; 71 zusätzlich relativ zu L1–L3 |
| Charakteristik 2 | keine | ebenso; dazu die Reparatur R3 (Spezialisierung über k(z^{1/q})) bei 71 |

**offen.** Sollte einer der Literaturbausteine L1–L3 in Charakteristik 2 nicht in der benutzten Form gelten, bliebe in Charakteristik 2 der Zustand 71 im Unterfall d = 5, p_a = 1 offen; L2 berührt nur den Unterfall d = 5, p_a = 0 in Schritt 4a. 75 und 82 hängen an keinem dieser Bausteine.

---

## 7. Verbrauch und Abgrenzung

Ein Rechenblock unter 30 Minuten. Keine Subagenten, keine Fremdmodell-Anfragen, keine Mails, Posts oder Einreichungen. Kein gescheiterter Ansatz, daher keine Datei unter `versuche/`. Geändert wurde nur diese Datei.
