Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Astra-Berichts zu den Resten von ⟨4,2,8⟩ und ⟨4,2,9⟩

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-astra-rest-4m.md`.

**Lesestand.** Der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält, ist `1a0915d8b174fdba6fbefde914a3112af0662684` (Merge #1335). Angelegt wurde die Datei in `aac6039`. Ich habe an diesem Stand gelesen, und der Arbeitszweig ist von ihm abgezweigt.

**Gegenstand.**
- `codex-astra-rest-4m.md`, im Folgenden **[A]**;
- die Programme unter `codex-astra-rest-4m/`.

**Gelesen.**
- `CLAUDE.md` und der Auftrag; zum Vergleich auch der Auftrag an Codex;
- die Eingänge, soweit [A] sie benutzt:
  - A8-2 (`chatgpt-4m-paket-a8-2.md`) §§0–5;
  - `antigravity-rest-4m-m8.md` §§1 und 4 (**[M8]**);
  - `antigravity-rest-4m-m8-rho6.md` §§0–3 (**[R6]**);
  - `antigravity-rest-4m-m8-konstant.md` §§1 und 3 (**[K]**);
  - `opus-rest-4m-m9.md` §§1.3, 2, 3 und 5.5;
  - `opus-rest-4m-runde2.md` und `opus-rest-4m-runde3.md` vollständig;
  - die Kreuzgegenlesungen `opus-gegenlesung-antigravity-rest-4m.md` und `antigravity-gegenlesung-opus-rest-4m.md`;
  - Stellen in A8-1 (Q10, Y_*) und in der Familie (RH).

Die zweite Lesung durch Antigravity habe ich nicht gelesen. `STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.

Notation wie in [A] §1. Konstante Räume identifiziere ich mit ihrer Skalarerweiterung. M(x,y) ist der Zeilenvektor (a_t(x)b_t(y))_t, und „auf allen Zeilen“ heißt: für jedes t.

## 0. Gesamturteil

**Urteil: trägt mit Reparatur.** Die neuen Schlüsse in §§2, 3 und 5 von [A] halten nach meiner Nachrechnung in jeder Charakteristik. Eine Lücke gibt es in §4.1, dem Zähllemma, im Fall des eindimensionalen Kerns. Ein Zwischensatz dort ist falsch: dass alle Basispunkte mit q_j ≠ 0 auf der Geraden durch p_{j0} und q_{j0} liegen. Die Schranke g ≤ 2d selbst stimmt aber. Ich repariere den Beweis durch eine Fallunterscheidung (§4.3). Damit hält auch §4.2.

Danach sind nach meiner Lesung alle sieben Zustände des Codex-Auftrags geschlossen, relativ zu den Eingängen. Im Sinn des Auftrags wäre damit R(⟨4,2,m⟩) ≥ 6m + 3 auch für m = 8 und m = 9 hergeleitet, ebenfalls relativ zu den Eingängen. Das ist eine Gegenlesung in Prosa. Den Status setzt sie nicht.

| Prüfpunkt | Gegenstand | Urteil | erste Lücke |
|---|---|---|---|
| 1 | §2.1, Lemma zur bewegten Zusatzzeile | trägt | keine; Symmetrie, λ_t, (2), gemeinsames Q und (3) ausgeschrieben |
| 2 | §2.2, Voraussetzungen in den vier Fällen | trägt | keine; bei q = 4 reicht dim D^c(v) = 3, Gleichheit mit N_v wird nicht gebraucht |
| 3 | §3, m = 9 | trägt | keine; Siebenerminor ausgeschrieben |
| 4 | §4.1, Zähllemma | trägt mit Reparatur | Zwischensatz über die Basispunkte bei Kerndimension 1 falsch; Schranke g ≤ 2d mit Fallunterscheidung hergeleitet |
| 5 | §4.2 | trägt | keine (nutzt die Reparatur aus 4) |
| 6 | §5, konstantes Profil | trägt | keine |
| 7 | Programme | laufen, Ausgabe stimmt | testen nur Teilschritte, siehe §7 |

## 1. Prüfpunkt 1: §2.1, Lemma zur bewegten Zusatzzeile

**Urteil: trägt.**

**Voraussetzungen**, wie ich sie lese und wie der Beweis sie braucht:
- stabiler Zweig γ = 0, also R_z = R^c ⊕ F(a⊗b) mit einer Originalzeile a⊗b;
- a = A + zC mit A, C unabhängig, S = ⟨A, C⟩; das ist dim S = 2;
- v ∈ Z ⊆ S^⊥ konstant, also a(v) = 0;
- T = D^c(v) konstant, dim T = 3, mit eindeutiger konstanter Rückkehr E : X⊗T → Y bezüglich R^c, also r(x,y) = r(v,E_x y) für r ∈ R^c, y ∈ T;
- β = b|_T = B + zJ mit unabhängigen B, J ∈ T*;
- D(v) = T ∩ ker b = ker β, Dimension 2 = s;
- der Paarrang von (v,x) ist m − s für generisches x.

Die Eindeutigkeit von E gilt, weil {r(v,−) : r ∈ R^c} = {r(v,−) : r ∈ R_z} = Y*. Die erste Gleichheit gilt, weil G_z an v verschwindet. Die zweite folgt aus SN.

### 1.1 Symmetrie, auch an Zeilen mit a_t(v) = 0

**hergeleitet (nachgerechnet).** Sei y ∈ D(v). Auf D(v) stimmt die echte Rückkehr mit E überein, denn sie erfüllt die R^c-Gleichungen, und diese bestimmen die Rückkehr eindeutig.

1. **E_x y liegt in D(x).** Sei x generisch, insbesondere a_t(x) ≠ 0 für alle t. Der Kern von y′ ↦ M(v,y′) mod M(x,Y) hat die Dimension m − (m − s) = s. Er enthält D(x), und es gilt dim D(x) ≥ s. Also ist er gleich D(x). Wegen M(v,E_x y) = M(x,y) ∈ M(x,Y) liegt E_x y darin.
2. **Rückkehr an x.** E_x y hat also eine echte Rückkehr E^x_w(E_x y) am Anker x. Auf jeder Zeile mit a_t(v) ≠ 0 gilt

   b_t(E^x_w E_x y) = a_t(w)b_t(E_x y)/a_t(x) = a_t(w)a_t(x)b_t(y)/(a_t(x)a_t(v)) = b_t(E_w y).

   Die b_t mit a_t(v) ≠ 0 trennen Y. Wäre nämlich y′ ≠ 0 mit b_t(y′) = 0 für alle diese t, so wäre M(v,y′) = 0 auf allen Zeilen, gegen SN. Also gilt E^x_w E_x y = E_w y in Y.
3. **Alle Zeilen.** Damit gilt M(w,E_x y) = M(x,E^x_w E_x y) = M(x,E_w y) auf **allen** Zeilen, auch dort, wo a_t(v) = 0 ist. Die Zeilen mit a_t(v) = 0 gehen nirgends in eine Division ein, sie werden über die Trennung durch die anderen Zeilen erledigt.
4. **Alle x.** Die Differenz ist bilinear in (w,x) und verschwindet für generisches x, also für alle x.

**Ausdehnung auf T, hergeleitet.** Für r ∈ R^c und konstante w, x ist y ↦ r(w,E_x y) − r(x,E_w y) eine konstante Form auf T. Sie verschwindet auf ker β = D(v), denn w⊗E_x y − x⊗E_w y liegt dort in ker M. Eine Form, die auf der F-Hyperebene ker β verschwindet, liegt in Fβ. Ein konstantes Element φ = c(B + zJ) verlangt c ∈ k und cz ∈ k, weil B, J unabhängig sind. Also ist c = 0. Somit ist r(w,E_x y) für alle y ∈ T symmetrisch in (w,x). Mit F-Koeffizienten gilt das für ganz R^c_F.

### 1.2 Konstante Vielfache λ_t und Wλ = 0

**hergeleitet (nachgerechnet).** Setze Φ(r)(x⊗y) := r(x,y) − r(v,E_x y) auf X⊗T. Φ ist k-linear und tötet R^c. Wegen a(v) = 0 gilt Φ(a⊗b) = a⊗β. Dessen Koeffizienten sind

A⊗B,  A⊗J + C⊗B,  C⊗J.

Sie sind unabhängig, weil A, C und B, J es sind. Also sind die drei Koeffizienten von a⊗b modulo R^c unabhängig (insbesondere e = 2), und a⊗b ∉ R^c_F.

Jede Originalzeile schreibt sich als a_t⊗b_t = r_c + λ_t(z)·a⊗b mit r_c ∈ R^c_F und λ_t ∈ F. Daraus folgt Φ(a_t⊗b_t) = λ_t(z)(P₀ + zP₁ + z²P₂), wobei P_i die drei unabhängigen Koeffizienten von a⊗β sind. Die linke Seite ist ein Polynom vom Grad ≤ 2 mit konstanten Koeffizienten. In einer Basis, die P₀, P₁, P₂ fortsetzt, sind λ_t, zλ_t und z²λ_t Polynome vom Grad ≤ 2. Also ist λ_t ∈ k.

Aus W(ab) = Σ_t (a_t⊗b_t) ⊗ w_t = 0 folgt modulo R^c die Gleichung (a⊗b mod R^c) ⊗ Σ_t λ_t w_t = 0, also **Wλ = Σ λ_t w_t = 0**.

### 1.3 Die Zeilenform (1) und die Zerlegung (2)

**hergeleitet (nachgerechnet).** Auswerten von Φ an a_t⊗b_t gibt mit u = a_t(v)

a_t⊗β_t − u·(b_t E) = λ·a⊗β   (1)

als Form auf X⊗T. Dabei ist (b_t E)(x⊗y) = b_t(E_x y).

- **λ = 0.** Dann gilt a_t(x)β_t(y) = u·b_t(E_x y) für alle x und alle y ∈ T. Das ist die Zeilengleichung aus FR, jetzt auf ganz T. Für konstantes ξ = Σ x_i⊗y_i ∈ N = ker E gilt (C_t⊗B_t)(ξ) = 0, und zwar in drei Fällen:
  - u ≡ 0: Dann ist β_t = 0, also B_t(y_i) = 0.
  - Linke Zeile statisch, a_t = u_t(z)p_t: Dann ist p_t(x)B_t(y) = p_t(v)B_t(E_x y), also (C_t⊗B_t)(ξ) ∝ p_t(v)·B_t(Eξ) = 0.
  - Linke Zeile bewegt und u ≠ 0: Dann ist μ = β_t(y)/u konstant. Das sieht man, indem man x mit a_t(x) = 1 und a_t(x) = z einsetzt. Es folgt B_t = μu₀ und J_t(E_x y) = μ(y)C_t(x), also (C_t⊗B_t)(ξ) = u₀·Σμ(y_i)C_t(x_i) = u₀·J_t(Eξ) = 0.
- **λ ≠ 0, u ≡ 0.** Dann gilt a_t⊗β_t = λ·a⊗β, und beide Seiten haben Rang eins. Also ist a_t = c(z)a, und c ist konstant, weil A, C unabhängig sind und a_t linear ist. Es folgt C_t⊗B_t = λ·C⊗B auf X⊗T.
- **λ ≠ 0, u ≢ 0.** Homogenisiere (1) in (z : w) auf Grad 2 und setze die Nullstelle (z₀ : w₀) ∈ ℙ¹(k) von u ein. Auch u konstant ist erlaubt, dann ist die Nullstelle der Punkt ∞. An dieser Stelle gilt a_t(z₀)⊗β_t(z₀) = λ·a(z₀)⊗β(z₀) ≠ 0. Also ist a_t(z₀) = c·a(z₀) mit c ∈ k^×, und β_t(z₀) = (λ/c)β(z₀). Die linearen Pencils a_t − ca und β_t − (λ/c)β verschwinden dort, sind also u-Vielfache: a_t = ca + uQ_t und β_t = (λ/c)β + u d_t, mit konstanten Q_t, d_t. Einsetzen in (1) gibt

  u·b_tE = λ·a⊗β + u(c·a⊗d_t + (λ/c)Q_t⊗β) + u²·Q_t⊗d_t − λ·a⊗β,

  also b_tE = a_t⊗d_t + (λ/c)Q_t⊗β. Das ist (2).

### 1.4 Alle Q_t sind gleich

**hergeleitet (nachgerechnet).** Für eine Form r setze S_r(w,x,y) := r(w,E_x y) − r(x,E_w y), mit y ∈ T. Nach 1.1 gilt S_r = 0 auf R^c_F. Wegen a_t⊗b_t − λ·a⊗b ∈ R^c_F folgt

S_{a_t⊗b_t} = λ·S_{a⊗b} = λ·a∧(bE).

Mit (2) und a_t∧a_t = 0 ist S_{a_t⊗b_t} = (λ/c)(a_t∧Q_t)⊗β = λ(a∧Q_t)⊗β, denn a_t∧Q_t = c·a∧Q_t. Also gilt a∧(bE) = (a∧Q_t)⊗β für jedes t vom dritten Typ. Die linke Seite hängt nicht von t ab, und β ≠ 0. Es folgt a∧(Q_t − Q_{t′}) = 0, also Q_t − Q_{t′} ∈ F·a. Ein konstantes Element von F(A + zC) ist null. **trägt.**

### 1.5 (3) und dim ker E ≤ 2

**hergeleitet (nachgerechnet).** Auf N = ker E (konstant) verschwindet b_tE. Für den dritten Typ ist dessen z-Koeffizient C_t⊗d_t + (λ/c)Q⊗J auf N null. Mit C_t = cC + u₁Q und B_t|_T = (λ/c)B + u₀d_t gilt

C_t⊗B_t = λ·C⊗B + c u₀·C⊗d_t + (λ/c)u₁·Q⊗B + u₀u₁·Q⊗d_t.

Die z-Bedingung, mit u₀ multipliziert, ersetzt c u₀·C⊗d_t + u₀u₁·Q⊗d_t auf N durch −u₀(λ/c)Q⊗J. Daraus folgt (3):

C_t⊗B_t − λ·C⊗B = (λ/c)·Q⊗(u₁B − u₀J) auf N.

Für die beiden anderen Typen ist die linke Seite auf N null. Setzt man das in W(CB) = I ein, eingeschränkt auf N, so fällt der Term (C⊗B)|_N ⊗ Wλ weg. Es bleibt für jedes ξ ∈ N

ξ = (Q⊗B)(ξ)·w′ − (Q⊗J)(ξ)·w″

mit festen w′, w″ ∈ X⊗Y. Also ist ξ ↦ ((Q⊗B)(ξ), (Q⊗J)(ξ)) auf N injektiv, und dim N ≤ 2. Dividiert wird nur durch c ∈ k^×, nie durch 2. Das gilt also **auch in Charakteristik 2**. Gibt es keine Zeile vom dritten Typ, ist Q = 0 und N = 0.

## 2. Prüfpunkt 2: §2.2, die vier Fälle mit m = 8, s = 2

**Urteil: trägt.**

**übernommen und mit den Gegenlesungen abgeglichen.** Die vier Fälle (l,q) = (8,5), (9,4), (9,5), (10,5) mit γ = 0 sind genau die Restlage aus `opus-gegenlesung-antigravity-rest-4m.md` §7, Nr. 5–7. Bei Nr. 5 ist q = 4 nach SJ gefallen.

- **dim S = 2:** A8-2 §7.1 (QZ auf einer Dreierscheibe), übernommen in [M8] §4.
- **Paarrang 6 = m − s:** Die Menge {v ∈ Z : ρ_v = 6} ist offen und nicht leer, auch bei q = 4 (Gegenlesung §1.3, lokales VAR). Man wählt v konstant darin.
- **dim T = 3 und B, J unabhängig auf T.** Gegenlesung §3.3: Für jedes konstante v mit ρ_v = 6 ist D′(v) = D^c(v) ∩ ker B_* ∩ ker J_* höchstens eindimensional. Sonst widersprechen TR8 mit Q20-hull (Nr. 5, 6) bzw. TR8 mit Q-Komm-2 (Nr. 7). Wäre dim D^c(v) = 2, so wäre D(v) = D′(v). Wäre dim D^c(v) = 4 (nur bei q = 4 möglich), so wäre dim D′(v) ≥ 2. Also ist dim T = 3, und (B_*, J_*)|_T hat Rang 2. Genau das ist „β = B + zJ mit B, J unabhängig“.
- **D(v) = T ∩ ker b:** DC und D^c(v) ⊆ (B^c)^⊥ (Gegenlesung §3.3).

**q = 4.** D^c(v) ist dort ein dreidimensionaler echter Teilraum von N_v (dim 4). Das **reicht**: Das Lemma braucht T = D^c(v) mit dim T = 3 und konstanter Rückkehr E auf ganz X⊗T. Beides gilt nach Definition von D^c(v) und nach der Eindeutigkeit aus §1. T = N_v wird nirgends benutzt.

**Schluss, hergeleitet.** Es gilt dim ker(E : X⊗T → Y) ≥ 12 − 8 = 4 > 2. Das widerspricht §2.1 in allen vier Fällen.

## 3. Prüfpunkt 3: §3, (7,11,16,0,2) bei m = 9, q = 6

**Urteil: trägt.**

**Blockargument, hergeleitet (nachgerechnet).** Die Lagen sind:
- (a) γ = 1, dim S = 1, X*⊗J₀ ⊆ R⁺, dim J₀ = 3;
- (b) X*⊗K ⊆ R^c, dim K = 2.

Für J′ = J₀ bzw. K setze H = J′^⊥ mit dim H = 6 bzw. 7.
- Ein konstanter Tensor in ker M wird von einem k-Raum annulliert, der R_z enthält, also auch von R⁺.
- Ist x⊗y − v⊗E_x y so eine Relation, mit x, v unabhängig, so geben die Formen α⊗κ (κ ∈ J′) mit α(x) = 1, α(v) = 0 und umgekehrt κ(y) = 0 und κ(E_x y) = 0. Mit Linearität und E_v = id liegt die ganze Rückkehr in H.
- Ein konstanter voller Zweikern an v hat nach DC eine konstante Rückkehr, die nach FR injektiv ist. Das verlangt 8 ≤ dim H ≤ 7, ein Widerspruch.

**dim S = 1, hergeleitet.** Nach CS ist R_z|_{V⊗Y} = R^c|_{V⊗Y} für V = S^⊥ (dim 3). Also sind der Scheibenkern D_V(v) und seine Rückkehr für konstantes v ∈ Z ⊆ V konstant; die Eindeutigkeit folgt aus SN. Die Scheibenrelationen sind konstante Elemente von ker M, also liegt das Bild in H. FR auf V ist die erste Ungleichung von RH (Familie §3.4), hier mit konstantem R_V. Sie gibt 3d ≤ dim H ≤ 7, also d ≤ 2. Wegen D(v) ⊆ D_V(v) und dim D(v) ≥ 2 ist D(v) = D_V(v) ein konstanter Zweikern, ein Widerspruch. Das schließt (a) und den Teil dim S = 1 von (b), in beiden γ.

**dim S = 2, γ = 1:** RP macht B_z konstant, also ist D(v) = D^c(v) ∩ B_z^⊥ konstant. Widerspruch wie oben.

**dim S = 2, γ = 0:** D(v) = T ∩ ker b ist nicht konstant. Also ist dim T = 3 = dim N_v, und b|_T hat Rang 2. Das gilt für jedes konstante v ∈ Z \ 0.

**Anstieg des Paarrangs, hergeleitet (ausgeschrieben).** Setze R_v := {r ∈ R_z : r(v,−) = 0}, mit dim R_v = l = 11.
1. Die Kontraktion r ↦ r(w,−) an einem w ∈ Z, das von v unabhängig ist, hat Rang q = 6, Bild N_v^⊥ und Kern R_z ∩ (Z^⊥⊗Y*) = G_z mit dim 5.
2. Wähle r₁, …, r₆ ∈ R_v mit unabhängigen Bildern s_i = r_i(w,−) und setze u_i = r_i(x,−). Die Zusatzzeile a⊗b liegt in G_z, und ihr Bild an x ist c := a(x)·b. Dieses liegt nicht in N_v^⊥, weil b|_{N_v} ≠ 0 und a(x) ≠ 0 für generisches x.
3. An w + τx bilden die Vektoren s_i + τu_i und τc einen 7×9-Block. Ein 7er-Minor ist τ·det(s_i + τu_i, c), sein Term niedrigster Ordnung τ·det(s_i, c) ist ≠ 0.
4. Also ist ρ_v ≥ 7. Andererseits enthält der Paarkern D(v) mit dim ≥ 2, also ist ρ_v ≤ 7. Damit gilt ρ_v = 7 = m − s.

§2.1 gibt dann 3 = 12 − 9 ≤ dim ker E ≤ 2. **trägt.** Der Block X*⊗K wird nur beim Ausschluss konstanter Zweikerne gebraucht, KZ gar nicht.

## 4. Prüfpunkt 4: §4.1, Zähllemma

**Urteil: trägt mit Reparatur.**

### 4.1 Geometrie

**hergeleitet (nachgerechnet).** Für generisches v ist L ∩ v^⊥ für jede der endlich vielen Ebenen eine Gerade. Verschiedene Ebenen schneiden sich höchstens in einer Geraden, und v^⊥ vermeidet diese. Daher geben verschiedene Ebenen verschiedene Punkte, und gleiche Punkte gehören zur selben Ebene.

Seien L₁, L₂, L₃ verschieden, mit L₁ + L₂ + L₃ = X*. Zu zeigen ist, dass die Punkte für generisches v nicht kollinear sind.
- **L₁ ∩ L₂ ≠ 0.** Dann ist U = L₁ + L₂ ein Dreiraum, und es gilt ⟨p₁,p₂⟩ = U ∩ v^⊥. Weiter ist L₃ ∩ U = ⟨m⟩ eindimensional. p₃ ∈ U verlangt m ∈ v^⊥, und das ist nicht generisch.
- **Alle Paare komplementär.** Für ein Paar (p₁, p₂) ∈ ℙ(L₁) × ℙ(L₂) gibt es v mit v^⊥ ⊇ ⟨p₁,p₂⟩ =: W. Ist W ∩ L₃ = 0, so ist p₃ ∉ W für **jedes** solche v. W ∩ L₃ = 0 heißt: Die Bilder von p₁, p₂ in X*/L₃ sind unabhängig. Beide Bilder von L₁, L₂ sind ≠ 0 und spannen X*/L₃ auf, also ist das generisch erfüllt.

Also ist die abgeschlossene Bedingung „kollinear“ echt, und für generisches v sind die drei Punkte nicht kollinear. Liegen mindestens drei verschiedene Punkte auf einer Geraden, so liegen alle zugehörigen Ebenen in L₁ + L₂, und das ist ein Dreiraum. Ein Tripel mit komplementärem Paar kann nämlich nicht kollinear sein. **trägt.**

### 4.2 Kern null

**hergeleitet (nachgerechnet).** Normiere p_i(x) = 1 und wähle d₁, …, d_d als Basis aus der Liste. Sei Π der Spann der Produkte.
- Weil ev_x auf Π injektiv ist, folgt für jedes weitere i: p_i⊗d_i = Σ h_j p_j⊗d_j.
- Koeffizientenvergleich nach den d_j gibt h_j(p_i − p_j) = 0. Also liegt d_i im Spann D⁰_p der Basisvektoren am selben Punkt p.
- Alle Indizes an p haben dieselbe Ebene L_p, und p⊗D⁰_p liegt in P. Also tragen sie modulo P höchstens dim D⁰_p bei.
- Summiert ergibt das g ≤ d. **trägt.**

### 4.3 Kern eindimensional: die Lücke und die Reparatur

**Erste Lücke.** [A] schließt aus h_j(p_i − p_j) = λ_i q_j, dass „ebenso alle Basispunkte mit q_j ≠ 0“ auf der Geraden durch p_{j0} und q_{j0} liegen. Das folgt nicht.

**Gegenbeispiel zum Zwischensatz.** Sei d = 2 mit Basispunkten p₁, p₂ und einem weiteren Index am Punkt p₃ mit d₃ = d₁ + d₂, wobei p₁, p₂, p₃ nicht kollinear sind.
- Dann ist k₀ = (p₃ − p₁)⊗d₁ + (p₃ − p₂)⊗d₂ der Kernerzeuger, mit q₁ = p₃ − p₁ und q₂ = p₃ − p₂, beide ≠ 0.
- Die Gerade durch p₁ in Richtung q₁ enthält p₃, aber nicht p₂.
- Die Schranke stimmt hier trotzdem: Es gibt drei Beiträge, und 3 ≤ 4 = 2d.

**Reparatur (hergeleitet).** Sei K = ⟨k₀⟩ der Kern von ev_x auf Π, mit k₀ = Σ_j q_j⊗d_j und q_j(v) = q_j(x) = 0. Mit p(x) = 1 liegen die Punkte in einer affinen Ebene, und die q_j sind Richtungen.
1. **Eine Gleichung je Punkt.** Gilt p⊗δ ∈ Π mit δ = Σ h_j d_j, so folgt p⊗δ − Σ h_j p_j⊗d_j = t·k₀. Koeffizientenvergleich gibt

   h_j(p − p_j) = t·q_j  für alle j.

   - Ist t = 0, so liegt δ in D⁰_p.
   - Ist t ≠ 0, so gilt für jedes j ∈ J* := {j : q_j ≠ 0}: h_j ≠ 0, und p liegt auf der affinen Geraden ℓ_j = p_j + k·q_j, mit p ≠ p_j. Für j ∉ J* ist h_j ≠ 0 nur bei p_j = p. Also gilt δ ∈ D⁰_p + k·δ*_p, wobei δ*_p := Σ_{j∈J*} (h_j/t)d_j durch p festgelegt ist.

   Es folgt b_p := dim D_p ≤ dim D⁰_p + 1, und die Erhöhung um eins tritt nur an Punkten in ⋂_{j∈J*} ℓ_j auf.
2. **Fall (I): Die ℓ_j, j ∈ J*, sind nicht alle gleich.** Dann ist ihr Schnitt höchstens ein Punkt. Höchstens ein Punkt bekommt eine Dimension dazu, also g ≤ Σ_p b_p ≤ d + 1 ≤ 2d.
3. **Fall (II): Alle ℓ_j sind dieselbe Gerade ℓ.** Das schließt |J*| = 1 ein.
   - Alle p_j mit j ∈ J* liegen auf ℓ. Punkte außerhalb von ℓ haben D_p = D⁰_p und tragen zusammen höchstens d − b bei. Dabei ist b die Zahl der Basisvektoren an Punkten auf ℓ.
   - Punkte auf ℓ benutzen nur diese b Basisvektoren, denn δ*_p und D⁰_p liegen in ihrem Spann D_ℓ.
   - Gibt es auf ℓ höchstens zwei Punkte, tragen sie höchstens 2b bei.
   - Gibt es mindestens drei, so liegen ihre Ebenen nach 4.1 in einem Dreiraum U. Dann liegen die Klassen in U⊗D_ℓ, und P enthält die b unabhängigen Basisprodukte auf ℓ. Also ist der Beitrag höchstens 3b − b = 2b.

   Zusammen ist g ≤ d + b ≤ 2d.

Das ist genau die Zählung von [A], nur mit der fehlenden Fallunterscheidung (I)/(II). Gebraucht wird nur der Kern von ev_x auf Π, wie [A] anmerkt. **Mit dieser Reparatur trägt das Lemma**, in jeder Charakteristik.

**gerechnet (Zufallstest, kein Beweis).** Ein Python-Programm mit Konfigurationen über GF(101) hat das Lemma getestet; es steht nicht im Repo, Kern unten in §9.
- Ebenen teils in einem gemeinsamen Dreiraum, teils durch eine gemeinsame Gerade, teils zufällig.
- P ist der Produktspann, die d_i stammen aus einem kleinen Vorrat.
- Nur Fälle, in denen v die Generizitätsbedingungen aus 4.1 erfüllt.
- Ergebnis: 36 046 Versuche, keine Verletzung von g ≤ d (Kern 0) und g ≤ 2d (Kern 1). Beide Schranken werden angenommen.
- Ohne die Generizitätsfilter findet das Programm Verletzungen. Ein Beispiel: Zwei Ebenen schneiden sich in einer Geraden, die in v^⊥ liegt. Die Generizität von v ist also wesentlich, und [A] verlangt sie.

## 5. Prüfpunkt 5: §4.2, (6,10,15,1,s), s ∈ {0,1}

**Urteil: trägt** (mit der Reparatur aus §4.3).

1. **e ≤ 2, hergeleitet.** S_Z⊗J₀ ⊆ X*⊗J₀ ⊆ R^c liegt in G_z. Wegen dim G_z = 5 gilt also G_z = S_Z⊗J₀ + (eine Dimension), und R^c hat in R_z Kodimension 1. Die Originalzeilen spannen R_z auf, also liegt eine von ihnen nicht in R^c_F und ergänzt R^c. Ihre drei Koeffizienten zusammen mit R^c bilden einen k-Raum, der R_z enthält. Also ist e ≤ 2, unabhängig von γ und dim S.
2. **P = R⁺|_{X⊗H}, hergeleitet.** Hier ist H = J₀^⊥. Der Kern der Einschränkung X*⊗Y* → X*⊗H* ist X*⊗J₀ ⊆ R⁺, also gilt dim P = 18 + e − 8 = 10 + e. Nach SN ist die Kontraktion an v auf H* surjektiv, also dim P_v = 4 + e ≤ 6.
3. **g = 14 − e, hergeleitet.** Aus X*⊗J₀ ⊆ R⁺ folgt ℒ⁺ ⊆ X⊗H, und (X⊗H)*/P ≅ (ℒ⁺)* hat Dimension 32 − 18 − e = 14 − e. Wegen W(CB) = I spannen die C_t⊗B_t diesen Raum auf.
   - An aktiven Indizes sind beide Pencils bewegt: Sonst kürzt man den Skalar, und C_t⊗B_t|_H läge in P.
   - Es gilt p_t⊗d_t ∈ P, denn man setzt z_t ∈ k in die Koeffizienten aus R⁺ ein.
   - Weiter gilt C_t⊗B_t ≡ C_t⊗d_t, denn C_t⊗J_t ist ein Koeffizient in R⁺.
4. **Fälle d = 4, 5, 6, hergeleitet.** Der Produktspann Π liegt in P_v ∩ (X*⊗D), und ev_x bildet Π auf D ab. Also gilt dim Π ≥ d, d ≤ dim P_v ≤ 6 und g ≤ 4d − d = 3d. Mit g ≥ 12 folgt d ≥ 4.
   - d = 4: Gleichheit in g ≤ 3d, also dim(P ∩ X*⊗D) = 4 = dim Π. Damit ist ev_x auf Π injektiv, und §4.2 gibt g ≤ 4.
   - d = 5: dim Π ≤ 6, also ist der Kern höchstens eindimensional, und g ≤ 10.
   - d = 6: Der Kern ist null, und g ≤ 6.

   Jeder Fall widerspricht g ≥ 12.

s, δ und die Hüllenschranken aus [R6] §3.4–3.5 werden nicht gebraucht. Der Schluss nutzt nur q = 5, X*⊗J₀ ⊆ R^c (Runde 2 §5.3, von Antigravity gegengelesen) und l = 10.

## 6. Prüfpunkt 6: §5, (7,10,16,0,1)

**Urteil: trägt.**

1. **Eingänge.** dim R = 18, dim R_v = 10, dim R_{v,x} = 3, Q10 auf Y_* ≅ X (A8-1 §4), dim R₀ = 18 − 10 = 8. Aus SPEC-t (1) folgt t = 2 (3 ≤ 2t, 14 + t ≤ 16), und SPEC-t (2) an der generischen Ebene ⟨v,x⟩ gibt G ⊆ U⊗K_U mit dim K_U = 2 und U = ⟨v,x⟩^⊥, also dim U = 2.
2. **Faser, hergeleitet.** G ist eine Hyperebene im vierdimensionalen U⊗K_U, also gilt G = ker φ für eine Bilinearform φ auf U × K_U. Für p ∈ U ist die Faser in R gleich der Faser in G, denn p⊗β ∈ R ∩ (U⊗Y*) = G. Sie ist gleich ker φ(p,−) und hat Dimension ≥ 1. Ein generisches p liegt in einem generischen U, also ist die generische Faser mindestens eindimensional. Wäre sie zweidimensional, gäben zwei generische Punkte ⟨p₁,p₂⟩ = U vier Dimensionen in G. Also ist sie genau eindimensional.
3. **Grad ≤ 1, hergeleitet.** Auf ℙ(U) ist p ↦ ker φ(p,−) eine lineare Abbildung ℙ¹ → ℙ(K_U), oder konstant, wenn φ Rang 1 hat. Die globale rationale Abbildung f hat homogene Koordinaten vom Grad n ohne gemeinsamen Faktor. Ihr Basisort hat Kodimension ≥ 2 in ℙ³, und eine generische Gerade meidet ihn. Auf der Geraden hat f|_ℓ also Grad n und stimmt auf einer dichten Menge mit der Abbildung aus φ überein. Daraus folgt n ≤ 1.
4. **Alternative, hergeleitet.** Bei n = 0 ist die Faser konstant gleich kβ, und X*⊗β ⊆ R folgt durch Abschluss und Spann. Bei n = 1 ist f = ℙ(T) mit linearem T; Rang 1 wäre konstant, also r ≥ 2. Durch Abschluss gilt p⊗Tp ∈ R für alle p.
5. **dim P_T, hergeleitet.** Wähle eine Basis mit ker T = ⟨e_{r+1}, …⟩ und f_i = Te_i. P_T wird aufgespannt von:
   - e_i⊗f_i;
   - e_i⊗f_j + e_j⊗f_i für i < j ≤ r;
   - e_j⊗f_i für i ≤ r < j.

   Die Kreuzterme gewinnt man über (p + p′)⊗T(p + p′), auch in Charakteristik 2. Die Erzeuger haben disjunkte Träger, also ist dim P_T = r + C(r,2) + r(4 − r) = 4r − C(r,2).
6. **Feste Gerade, hergeleitet.** Hier ist dim P = 14 und dim P_v = 7. Eine Form aus R, die auf ⟨v,x⟩⊗H verschwindet, wird durch Abzug aus X*⊗β zu einem Element von G. Dabei gilt U⊗β ⊆ G, also dim P_{v,x} = 3 − 2 = 1. Es folgt d ≤ dim ev_x(P_v) = 6 und g = 28 − 14 = 14 ≤ 2d = 12. Das ist der Widerspruch **12 < 14**.
7. **Skalar auf Y_*, hergeleitet.** Weil p⊗Tp auf X⊗Y_* symmetrisch ist, gilt (Tp)|_{Y_*} ∈ k·p. Eine lineare Abbildung, die jeden Vektor auf ein Vielfaches abbildet, ist ein Skalar.
8. **Skalar 0, hergeleitet.** Dann ist P_T ⊆ R₀ (dim 8), also r = 2. Weiter gilt U ∩ ker T = 0, also hat span{p⊗Tp : p ∈ U} die Dimension 3 und ist gleich G.
   - Die Einschränkung P_T → (⟨v,x⟩⊗Y)* hat den Kern G, also ein vierdimensionales Bild, nämlich ganz ⟨v,x⟩*⊗im T.
   - Jede Form aus R, die auf ⟨v,x⟩⊗H mit H = (im T)^⊥ verschwindet, wird nach Abzug aus P_T zu einem Element von G ⊆ P_T. Also liegt sie in P_T, und P_T verschwindet auf X⊗H. Damit ist P_{v,x} = 0.
   - Es folgt g ≤ d ≤ 6. Andererseits gilt dim P ≤ 18 − 7, also g ≥ 13. Widerspruch **13 > 6**. Dass die C_t⊗B_t|_H den Raum (X⊗H)*/P aufspannen, folgt aus (X⊗H)*/P ≅ (ℒ ∩ X⊗H)*.
9. **Skalar ≠ 0, hergeleitet.** T ist injektiv, also gilt Y* = im T ⊕ Y_*^⊥ und R = P_T ⊕ R₀. P_T trägt die zehn symmetrischen Dimensionen bei, und G ⊆ P_T gibt (R₀)_{v,x} = 0.
   - Zerlege d_i = α_i Tp_i + d_i′ mit d_i′ ∈ Y_*^⊥ und p_i⊗d_i′ ∈ R₀.
   - Die ersten Anteile liegen in X*⊗im T. Der Raum hat Dimension 16 und enthält P_T (dim 10), also tragen sie höchstens 6 bei.
   - Die zweiten Anteile tragen nach §4.2 mit P = R₀ höchstens 4 bei.

   Zusammen gibt das **10 < 14**.

**gerechnet (Kontrolle am Modell).** Ich habe das Konstant-R-Modell aus [K] §3.1 über GF(10007) nachgebaut: X = ⟨1, drei zufällige Polynome vom Grad ≤ 5⟩, mit komponentenweiser Multiplikation. Ergebnis:
- dim R = 18, und die generische Faser ist eindimensional;
- der Raum der T mit P_T ⊆ R ist eindimensional, und T hat Rang 2 mit Bild im y₀-Teil, also Skalar 0;
- es gibt kein festes β;
- es gilt p⊗Tp ∈ R, dim P = 11 und P_{v,x} = 0.

Das Modell liegt also genau im Fall „Skalar 0“ von 8. Dort scheitert es nur an den Wurzelklassen, weil g ≥ 13 Zeilen fehlen. Das passt zu [A] und zu Antigravitys Bemerkung, das Modell trage keine 14 bewegten Zeilen. Ein Beweis ist das nicht.

## 7. Prüfpunkt 7: Programme

**gerechnet.** Ich habe `python3 rows.py` und `python3 sections.py` (Python 3, mit `-I`) im Ordner `codex-astra-rest-4m/` ausgeführt. Die Ausgabe stimmt Zeichen für Zeichen mit `ausgabe.txt` überein. Laufzeit unter einer Sekunde.

**Was `rows.py` testet.**
- Modell: drei linke Koordinaten (v zuerst) und zwei rechte, a = x₁ + z x₂, β = (1, z) und λ = 1.
- Es zählt alle Zeilen über GF(2) und GF(3) auf, deren linker Pencil keine Vielfachheit von u = a_t(v) ist und die an der Nullstelle von u die Bedingung a_t(z₀)⊗β_t(z₀) = a(z₀)⊗β(z₀) erfüllen.
- Für diese bestimmt es c, Q_t und d_t aus den Formeln von (2). Es prüft, dass β_t − β/c durch u teilbar ist und dass die Differenz in (3) gleich u₀·(C_t⊗d_t + Q_t⊗J/c) ist, also ein Vielfaches des z-Koeffizienten.

Das ist ein Test der Ausmultiplikation in §1.5, die ich auch von Hand nachgerechnet habe. E kommt im Programm nicht vor, ebenso wenig die Symmetrie, die Gleichheit der Q_t, Wλ = 0 und B4. Die Zahlen 48 und 1296 haben keine Bedeutung für den Beweis. Die letzte Zusicherung, p² − 1 Richtungen, ist trivial.

**Was `sections.py` testet.**
- Für alle 6545 Tripel verschiedener Ebenen in GF(2)⁴ bildet es die Schnittvektoren L ∩ v^⊥ als Linearform in v. Mit Basis a, b ist das Σ_i v_i(b_i a + a_i b).
- Es sammelt die Koeffizienten aller 3×3-Minoren als Polynome dritten Grades, ohne x² = x zu reduzieren. Damit prüft es das identische Verschwinden über dem algebraischen Abschluss.
- Es vergleicht das mit der Existenz eines gemeinsamen Dreiraums.

Das ist ein korrekter Test der Geometrie in §4.1, aber nur in Charakteristik 2 und nur für GF(2)-rationale Ebenen. Die lineare Rechnung des Zähllemmas und damit die Lücke aus §4.3 testet kein Programm.

## 8. Verwendung der Eingänge

**hergeleitet (Abgleich).** [A] verwendet die Eingänge so, wie sie in den gegengelesenen Berichten stehen. Einzelheiten:
- **§2.2:** Die Fälle stimmen mit `opus-gegenlesung-antigravity-rest-4m.md` §7, Nr. 5–7, überein, einschließlich „nur q = 5“ bei Nr. 5. [M8] §4 nennt bei Nr. 5 noch q ∈ {4,5}; [A] übernimmt richtig die verengte Liste. dim D^c(v) = 3 mit Rang 2 steht dort in §3.3 für jedes v mit ρ_v = 6, und die Existenz eines solchen v in §1.3.
- **§3:** Die Lagen (a), (b) stammen aus `opus-rest-4m-runde3.md` §§3, 7, in der Fassung, die nach Antigravitys Reparatur von BT gilt („mindestens eins“). Bei (a) lässt [A] den Zusatz γ = 1 und e ≥ 3 weg. Das ist unschädlich, denn der Schluss bei dim S = 1 braucht beides nicht.
- **§4.2:** Gebraucht wird nur X*⊗J₀ ⊆ R^c bei q = 5 aus `opus-rest-4m-runde2.md` §5.3 (Antigravity-Gegenlesung Prüfpunkt 5: trägt). q = 4 (Runde 2) und q = 6 ([M8], Opus-Gegenlesung §3.1) sind dort schon geschlossen. Die Verweise auf [R6] §§3.4–3.5 sind Kontext, nicht Eingang.
- **§5:** SPEC-t aus [M8] Lemma 1, in Runde 2 §2 nachgerechnet, und Q10 aus A8-1 §4. Die Zahl „n_M = 14“ und WZ aus der Restlage werden nicht benutzt, das Modell aus [K] §3.1 ebenfalls nicht.
- **§1, Erinnerung an FR:** Sie entspricht FR8 in A8-2 §3.1, einschließlich der am Anker verschwindenden Zeilen. Die Scheibenfassung in §3 ist die erste Ungleichung von RH (Familie §3.4).

Eine Abweichung, die einen Schluss berührt, habe ich nicht gefunden.

## 9. Rechnen

Zwei Rechenblöcke in Python 3, nur im Arbeitsverzeichnis, nicht im Repo:
- das Konstant-R-Modell (§6), unter einer Minute;
- der Zufallstest des Zähllemmas (§4.3), unter zehn Minuten.

Kern des Zähllemma-Tests (Hilfsfunktionen `rank`, `kron` modulo 101):

```python
# planes L=[A,C]; p = C(v)*A - A(v)*C in L, p(v)=0; skip non-generic v:
#   distinct planes <-> non-proportional points; 3 collinear points -> planes in a 3-space
prods = [kron(p, d) for L, p, d in idx]          # P := span of products
Pi = rank(prods, 4*hd); d = rank([d for *_, d in idx], hd)
ker = Pi - d                                       # kernel of ev_x on the product span
cls = [kron(comb(L), d) for L, p, d in idx]        # c_i (x) d_i, c_i random in L_i
g = rank(prods + cls, 4*hd) - Pi
# check: ker == 0 -> g <= d ;  ker == 1 -> g <= 2d
```

Kern der Modellkontrolle: R ist das Spaltenbild der 32×18-Matrix der Produktauswertung. Die Faser ist {β : p⊗β ∈ R}. T löst das lineare System „e_a⊗Te_c + e_c⊗Te_a ∈ R für alle a ≤ c“.

## 10. Zustände, die nach meiner Lesung offen bleiben

Relativ zu den Eingängen und mit der Reparatur aus §4.3 bleibt keiner der sieben Zustände offen.

| m | Profil (ρ,l,h,δ,s) | Zustand | nach meiner Lesung | durch |
|---|---|---|---|---|
| 9 | (7,11,16,0,2) | q = 6, Lagen (a), (b) | geschlossen | [A] §3 mit §2.1 |
| 8 | (7,10,16,0,1) | Δ = 0, R konstant | geschlossen | [A] §5 mit §4.1 (repariert) |
| 8 | (6,8,13,0,2) | q = 5, γ = 0 | geschlossen | [A] §2 |
| 8 | (6,9,14,0,2) | q = 4, 5, γ = 0 | geschlossen | [A] §2 |
| 8 | (6,10,15,0,2) | q = 5, γ = 0 | geschlossen | [A] §2 |
| 8 | (6,10,15,1,0) | q = 5 | geschlossen | [A] §4.2 mit §4.1 (repariert) |
| 8 | (6,10,15,1,1) | q = 5 | geschlossen | [A] §4.2 mit §4.1 (repariert) |

**Offen** bleibt die Prüfung der Eingänge selbst, soweit sie noch nicht gegengelesen sind. Dazu gehört die Vollständigkeit der Profil- und Zustandslisten aus den Paketen A8 und A9, die [A] und diese Lesung übernehmen.

## Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke, zusammen unter fünfzehn Minuten.
