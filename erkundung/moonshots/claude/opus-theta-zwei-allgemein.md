Außerhalb der Stufen, ungeprüft, kein Status.

# Ein Werkzeug für θ ≥ 2: exakte Mehrebenen-Kontraktion und Keilquotient

- **Auftrag:** `erkundung/moonshots/auftrag-opus-theta-zwei-allgemein.md` (opus-theta-zwei-allgemein).
- **Autor:** Claude Code, eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Lesestand:** `main` bei `bff7ec3286929870dc73ddd4bffdc3caab6aa98a` (Merge von #2095).
- **Gegenstand:** Gesucht war ein Werkzeug, das mehrere θ ≥ 2-Zweige zugleich trifft (H4 außen, H5 bei θ = 2, 3, H6 bei θ ≥ 2). Ich gebe zwei Sätze ohne m und ohne Profilzahlen: die exakte Kontraktion für beliebig viele Ebenen (Satz KM) und den Keilquotientensatz (Satz Q). Danach wende ich sie auf die drei Zweige an. **Keiner der drei Zweige wird dadurch ausgeschlossen.** Die Werkzeuge beweisen und verschärfen die Rahmenungleichungen, die Dot in H4 und H5 rechnet, und sie setzen die offene Kopplung an eine benennbare Stelle (§6).

**Kennzeichnung.** Jede Aussage trägt eine Marke. Eine Marke am Anfang eines Absatzes, einer Liste oder einer Tafel gilt für das Ganze, bis eine andere kommt.
- **[H] hergeleitet:** in diesem Text von Hand hergeleitet.
- **[Ü] übernommen:** steht so in der genannten Quelle, hier nicht neu abgesichert.
- **[N] nachgerechnet:** mit dem Ordner `opus-theta-zwei-allgemein/` (eigener Code, §7).
- **[V] vermutet:** nicht belegt.

Kurznamen der Quellen (Pfade unter `erkundung/`):
- SK = `moonshots/claude/opus-satz-k-d-allgemein.md` (Satz K, Lemmata K1, K2);
- H4 = `char2-allgemein/chatgpt-14-3-h4.md`; GL-H4 = `char2-allgemein/opus-gegenlesung-dot-h4.md`;
- H5 = `char2-allgemein/chatgpt-14-3-h5.md`; GL-H5θ = `char2-allgemein/opus-gegenlesung-dot-h5-theta-eins.md`;
- H6 = `char2-allgemein/chatgpt-14-3-h6.md`;
- PD = `moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md`; GL-PS = `moonshots/3213-fanokern/opus-gegenlesung-produktspann.md`;
- KA = `moonshots/claude/opus-kartierung-allgemein.md`.

---

## 0. Ergebnis in Kürze

| Nr. | Aussage | Marke | Abschnitt |
|---|---|---|---|
| 1 | **Keilvektor-Lemma.** Zu jedem Ω-Produkt b (p, q unabhängig) gibt es genau ein N_b ∈ A_F ⊗ M mit W_c(b) = ℓ_c ∧ N_b für alle drei Farben. Dann gilt ℰ(x) = N_b/λ₀ + p⊗ν_b und ℰ(y) = N_b/λ₁ + q⊗ν_b mit einem gemeinsamen ν_b ∈ M. | H, N | 2.1 |
| 2 | **Satz KM (exakte Mehrebenen-Kontraktion).** Für jedes binäre f ≠ 0 und jedes Ω gilt Z(b) = f(p) ℰ(y) + ε₀ i_f(W₁(b)) + ε_{c} N_b. Dabei ist c die Farbe mit ℓ_c = Ebene(b) ∩ ker f; liegt b ganz in ker f, fällt der letzte Summand weg. Für Y-Produkte liegt Z(b) − ε₀ i_f(W₁(b)) in U. Keine Ebenenbedingung, kein m. | H, N | 2.2 |
| 3 | **Punktform des Defekts.** ε_c N_b = ℰ(ρ_c) + ℓ_c ⊗ ν_b. Modulo U ist der Defekt also ein reiner Tensor P ⊗ ν_b mit dem Punkt P = Ebene(b) ∩ ker f. | H, N | 2.2 |
| 4 | **Mehrebenen-Einschluss.** A ⊗ M_f ⊆ U + Δ_f mit Δ_f = Spann{ε_c N_b}. Ist ker f die einzige Ebene nicht ausgerichteter Ω, so ist Δ_f = 0. Das ist die Inklusion aus Satz K (A). Allgemein folgt Dots Rangtest 3h ≤ m − dim K₂ + rank Z\*. | H | 2.3 |
| 5 | **Satz Q (Keilquotient).** Sei M_σ der F-Spann der M-Anteile aller Keilwerte und r_σ = dim_F M_σ. Modulo M_σ ist ℰ binär und in allen Farben ausgerichtet. Also ist Ū = A ⊗ M̄_bin mit h̄ = a − r_σ, und π(M_f) = M̄_bin für **jedes** f. | H | 3 |
| 6 | **Folgerungen aus Q:** ℰ ist binär genau dann, wenn r_σ = 0. Es gilt m − dim K₂ = 3(a − r_σ) + d_σ und h_f = a − r_σ + c_f mit c_f = dim₂(M_f ∩ M_σ). Dots Unterschranke h ≥ 4 + d′ − r′ ist der Spezialfall c_f ≥ d′, r_σ = r′. Der Rangtest braucht nur die Keilkoordinaten: 3c_f ≤ d_σ + δ_f. | H | 3.3 |
| 7 | **Grad-eins-Normalform.** Ein Element α₀ + zα₁ von H_v mit binären α_i ist dasselbe wie ein binäres Tripel (α₀, α₁, α₀+α₁), Farbe c ausgerichtet für α_c, mit Σ_c ℓ_c ∧ α_{c+1}(ρ_c) = 0 je Produkt. | H | 4 |
| 8 | **Anwendung.** H4 außen: nicht getroffen. H5 bei θ = 2, 3: nicht getroffen. H6 bei θ ≥ 2: nicht getroffen; dort liefert KM erstmals die fehlende Mehrebenen-Form, aber kein Register. Gründe in §5. | H | 5 |
| 9 | **Hängestelle.** Offen bleibt nur die Lage von U_σ = U ∩ (A_F ⊗ M_σ) zum Defektspann Δ_f. Ihre Dimension ist durch m festgelegt. Weder (R1) noch (KW) sehen U_σ direkt. | H | 6 |

---

## 1. Rahmen

**[Ü]** (SK §1; PD §3; GL-PS Teil 1; H4 §1; H5 §1. Die Definitionen hängen nicht an m.)
- A = F₂³, X = F₂^m, E = A ⊗ X. Ein Produkt ist b = (p, q) ⊗ (x, y). Die linken Werte sind ℓ = (p, q, p+q), die rechten ρ = (x, y, x+y). Ω heißt p, q unabhängig; Y heißt p = q, p = 0 oder q = 0.
- R wird von einer Menge 𝔅 von Rang-eins-Produkten erzeugt, und es gilt **(R1)** τ(E) ⊆ R.
- F = F₂(z). Die Gewichte sind λ = (1+z, z+z², z), und ε_c = 1/λ_c erfüllt ε₀ + ε₁ + ε₂ = 0. Für allgemeines (s, t) gilt alles ebenso. Die λ_c sind über F₂ unabhängig.
- **Universelle Lage.** H_v = {φ ∈ Hom_F(X_F, A_F) : Σ_c λ_c ℓ_c ∧ φ(ρ_c) = 0 für jedes b ∈ 𝔅}, M = H_v\*, a = dim_F M, ℰ(x)(φ) = φ(x). U = ℰ(X), K₂ = ker ℰ ∩ X, k_H = F-Rang von U. Im Profil 14.3 ist a = 4.
- Keilwerte: W_c(b) = λ_c ℓ_c ∧ ℰ(ρ_c) ∈ Λ²A_F ⊗ M. Es gilt Σ_c W_c(b) = 0. Unter **(KW)** hängen sie nur vom Label ab: W_c(b) = σ(τ_c(t(b))).
- Für binäres f ∈ A\* ∖ 0: φ_f = (f ⊗ id) ∘ ℰ, M_f = φ_f(X), h_f = dim₂ M_f. i_f(a∧b ⊗ μ) = f(a) b⊗μ + f(b) a⊗μ. Kreuzwert: Z(b) = q ⊗ φ_f(x), linear auf R. Es gilt Z(τ(a⊗x)) = a ⊗ φ_f(x) **(Z1)**.

**[H]** Ich brauche (KW) in §2 und §3 nicht. Beide Sätze gelten für die tatsächlichen Keilwerte W_c(b). (KW) braucht man erst, um Δ_f durch Labels zu beschreiben (§2.3).

---

## 2. Werkzeug 1: exakte Kontraktion für beliebig viele Ebenen

### 2.1 Keilvektor-Lemma

**Lemma KV [H].** Sei b ein Ω. Die Lösungen (ℰx, ℰy) ∈ (A_F ⊗ M)² von Σ_c λ_c ℓ_c ∧ ℰ(ρ_c) = 0 sind genau

  ℰ(x) = N/λ₀ + p ⊗ ν,  ℰ(y) = N/λ₁ + q ⊗ ν,  N ∈ A_F ⊗ M, ν ∈ M,

mit eindeutigem (N, ν). Dabei ist W_c(b) = ℓ_c ∧ N für alle c, und λ_c ℰ(ρ_c) = N + λ_c ℓ_c ⊗ ν.

*Herleitung.*
- *Eindeutigkeit von N.* Aus p ∧ N = q ∧ N = 0 folgt N ∈ (p⊗M) ∩ (q⊗M) = 0.
- *Die Parameter lösen.* Es gilt λ_c ℓ_c ∧ ℰ(ρ_c) = ℓ_c ∧ N + λ_c ℓ_c ∧ ℓ_c ⊗ ν = ℓ_c ∧ N für c = 0, 1. Für c = 2 ist λ₂ ℰ(x+y) = λ₂(1/λ₀ + 1/λ₁) N + λ₂(p+q) ⊗ ν = N + λ₂(p+q) ⊗ ν, weil 1/λ₀ + 1/λ₁ = 1/λ₂. Die Summe der drei Keile ist (p + q + (p+q)) ∧ N = 0.
- *Jede Lösung ist so.* Koordinatenweise in M genügt dim M = 1. Dort hat das System sechs Unbekannte und drei Gleichungen in Λ²A_F ≅ F³. Die Parameterabbildung (N, ν) ↦ (ℰx, ℰy) ist injektiv: Aus N/λ₀ + pν = 0 und N/λ₁ + qν = 0 folgt N ∈ ⟨p⟩ ∩ ⟨q⟩ = 0 und dann ν = 0. Ihr Bild hat also Dimension vier. Die Gleichungen haben mindestens Rang zwei: Für ℰy = 0 lautet die Summe (λ₀p + λ₂(p+q)) ∧ ℰx, und w = λ₀p + λ₂(p+q) ist nicht null, also durchläuft w ∧ ℰx einen zweidimensionalen Raum. Also hat der Lösungsraum Dimension 6 − 2 = 4, und die Parameter treffen ihn ganz. ∎

**[N]** Für alle 254 Werte z ∈ GF(256) ∖ {0, 1} und alle 42 geordneten Paare unabhängiger Fano-Punkte hat der Lösungsraum Dimension vier. Er stimmt mit dem Bild der Parameter überein, und W_c = ℓ_c ∧ N gilt auf einer Basis (10 668 Räume, `km_proben.py`).

### 2.2 Satz KM

**Satz KM [H].** Es gelte nur die Keilsummengleichung je Produkt (sie gilt in der universellen Lage). Sei f ∈ A\* ∖ 0 binär.
1. *Ω.* Mit N_b, ν_b aus Lemma KV ist

  Z(b) = f(p) ℰ(y) + ε₀ i_f(W₁(b)) + (f(p) ε₁ + f(q) ε₀) N_b.

  Liegt die Ebene ⟨p, q⟩ in ker f, so ist der Koeffizient null. Sonst gibt es genau eine Farbe c mit f(ℓ_c) = 0, und der Koeffizient ist ε_c. Dann gilt die **Punktform**

  ε_c N_b = ℰ(ρ_c) + ℓ_c ⊗ ν_b,  ℓ_c = ⟨p, q⟩ ∩ ker f.

2. *Y.* Für p = q = P und für p = 0, q = P gilt Z(b) − ε₀ i_f(W₁(b)) = f(P) ℰ(x) ∈ U. Für q = 0 sind beide Seiten null.

*Herleitung.*
- *Ω.* Es ist W₁ = q ∧ N, also ε₀ i_f(W₁) = ε₀ (f(q) N + q ⊗ f(N)), mit f(N) := (f⊗id)(N). Aus Lemma KV folgt φ_f(x) = ε₀ f(N) + f(p) ν, also Z(b) = ε₀ q ⊗ f(N) + f(p) q ⊗ ν. Weiter ist f(p) ℰ(y) = f(p) ε₁ N + f(p) q ⊗ ν. Die Differenz Z − f(p)ℰ(y) − ε₀ i_f(W₁) ist f(p) ε₁ N + f(q) ε₀ N (Charakteristik zwei).
- *Koeffizient.* (f(p), f(q)) = (1, 0) gibt ε₁, und f(ℓ₁) = f(q) = 0. (0, 1) gibt ε₀, und f(ℓ₀) = 0. (1, 1) gibt ε₀ + ε₁ = ε₂, und f(ℓ₂) = f(p+q) = 0.
- *Punktform.* Aus λ_c ℰ(ρ_c) = N + λ_c ℓ_c ⊗ ν (Lemma KV) folgt ε_c N = ℰ(ρ_c) + ℓ_c ⊗ ν.
- *Y, p = q = P.* Die Farbe 2 hat ℓ₂ = 0, also W₀ = W₁. Dann ist ε₀ i_f(W₁) = ε₀ i_f(W₀) = f(P) ℰ(x) + P ⊗ φ_f(x) = f(P) ℰ(x) + Z(b).
- *Y, p = 0, q = P.* Aus W₁ = W₂ folgt P ∧ (λ₁ ℰy + λ₂ ℰ(x+y)) = 0. Mit λ₁ + λ₂ = λ₁λ₂/λ₀ ist das P ∧ (ℰx + (λ₁/λ₀) ℰy) = 0, also ℰx + (λ₁/λ₀) ℰy = P ⊗ κ. Kontraktion mit f gibt φ_f(x) + (λ₁/λ₀) φ_f(y) = f(P) κ. Dann ist Z(b) + ε₀ i_f(W₁) = P ⊗ φ_f(x) + (λ₁/λ₀)(f(P) ℰy + P ⊗ φ_f(y)) = f(P) P ⊗ κ + (λ₁/λ₀) f(P) ℰy = f(P) ℰ(x).
- *Y, q = 0.* Z(b) = 0 und ℓ₁ = 0, also W₁ = 0. ∎

**[N]** Auf einer Basis jedes Lösungsraums gilt die Ω-Identität für alle 254 Werte z, alle 42 Lagen und alle sieben f (298 704 Fälle), ebenso die Punktform. Die Y-Identität gilt in allen 149 352 Fällen. **Gegenprobe:** Mit vertauschten Gewichten (f(q) ε₁ + f(p) ε₀) scheitert die Identität in 128 016 Fällen. Sie wird also erkannt.

**Bemerkung [H].** SK Lemma K1 (ausgerichtet: N_b = 0) und Lemma K2 (alle linken Werte in L = ker f: Koeffizient null) sind die beiden Randfälle von Satz KM. Der Satz ersetzt die Fallunterscheidung in H4 §4 (4.1)–(4.2) durch eine Formel. Den Labelsummanden ε₀ i_f(W₁) zieht Dot in H4 §4 als S₁ ab; das ist dieselbe Korrektur.

### 2.3 Mehrebenen-Einschluss

**Folgerung KM.1 [H].** Sei Δ_f der F₂-Spann der Vektoren ε_{c(b)} N_b über alle nicht ausgerichteten Ω in 𝔅 mit ⟨p, q⟩ ⊄ ker f. Dann gilt

  A ⊗ M_f ⊆ U + Δ_f,  und modulo U ist Δ_f ≡ Spann{P_f(b) ⊗ ν_b}, P_f(b) = ⟨p,q⟩ ∩ ker f.

*Herleitung.* Nach Satz KM ist Z(b) ≡ ε₀ i_f(W₁(b)) + δ_f(b) mod U für jedes b ∈ 𝔅, mit δ_f(b) ∈ Δ_f oder null. Beide Seiten sind linear in b, wenn man ε₀ i_f ∘ W₁ als lineare Funktion von Π(r) liest. W₁ ist linear in der Farbkomponente 1 von Π(r). Für r ∈ τ(E) ist Π(r) = 0, also W₁(r) = 0. Mit (Z1) folgt a ⊗ φ_f(x) ∈ U + Δ_f. ∎

**[H]** Zwei Lesarten:
- Liegen alle nicht ausgerichteten Ω in einer Ebene L und ist ker f = L, so ist Δ_f = 0. Das ist A ⊗ M_f ⊆ U aus SK (A). Die Gegeninklusion (Außenspann) braucht dort zusätzlich die Ausrichtung außerhalb L.
- Allgemein folgt 3h_f ≤ dim₂ U + dim₂((U + Δ_f)/U) = m − dim K₂ + δ_f. Das ist Dots Rangtest „rank Z\* ≥ 3h − 14“ (H4 §4, Ansatz 1) in m-freier Form. Unter (KW) ist N_b durch die Anordnung (ℓ₀, ℓ₁) und die Keilwerte W₀, W₁ bestimmt, also durch Lage und Label. Δ_f wird darum von endlich vielen labelbestimmten Vektoren erzeugt. Das rechnet Dot in `keil.py` mit `projected`.
- **Neu gegenüber H4:** Der Defekt ist exakt, nicht nur eine Oberschranke. Modulo U ist er ein reiner Tensor mit dem Punkt Ebene(b) ∩ ker f. Zwei nicht ausgerichtete Ebenen L₁ ≠ L₂ geben für ker f = L₁ nur Defekte am einen Punkt L₁ ∩ L₂.

---

## 3. Werkzeug 2: der Keilquotient

### 3.1 Aussage

Sei M_σ ⊆ M der kleinste F-Teilraum mit W_c(b) ∈ Λ²A_F ⊗ M_σ für alle b ∈ 𝔅 und alle c. Setze r_σ = dim_F M_σ, M̄ = M/M_σ, π: M → M̄ und ℰ̄ = (id ⊗ π) ∘ ℰ, Ū = ℰ̄(X).

**Satz Q [H].** In der universellen Lage gilt unter (R1):
1. ℰ̄ ist binär: Es gibt eine F₂-Form M̄₀ von M̄ mit Ū ⊆ A ⊗ M̄₀.
2. Jedes Produkt aus 𝔅 ist für ℰ̄ in allen Farben ausgerichtet.
3. Ū = A ⊗ M̄_bin mit M̄_bin = Σ_f π(M_f), und h̄ := dim₂ M̄_bin = a − r_σ.
4. **π(M_f) = M̄_bin für jedes binäre f ≠ 0.** Insbesondere ist h_f = (a − r_σ) + c_f mit c_f := dim₂(M_f ∩ M_σ).

*Herleitung.*
- *Dualität.* M_σ^⊥ ⊆ M\* = H_v besteht aus den φ mit λ_c ℓ_c ∧ φ(ρ_c) = 0 für alle b, c. Das sind genau die farbweise ausgerichteten φ, also H_al = {φ : ℓ_c ∧ φ(ρ_c) = 0 für alle b ∈ 𝔅, alle c}. Jedes solche φ liegt in H_v, weil seine Keile null sind. Also gilt H_al = M_σ^⊥ und dim_F H_al = a − r_σ.
- *Binär (1).* H_al ist Lösungsraum eines linearen Systems mit Koeffizienten in F₂ (die λ fallen weg). Also hat H_al eine Basis ψ₁, …, ψ_k aus binären Abbildungen X → A, mit k = a − r_σ. Es ist M̄ = H_al\* und ℰ̄(x) = Σ_j ψ_j(x) ⊗ ψ_j\*. Mit M̄₀ = Spann₂{ψ_j\*} ist Ū ⊆ A ⊗ M̄₀.
- *Ausgerichtet (2).* ℓ_c ∧ ℰ̄(ρ_c) = ε_c (id ⊗ π)(W_c(b)) = 0, weil W_c(b) ∈ Λ²A_F ⊗ M_σ. Für ℓ_c ≠ 0 ist der Kern von ℓ_c ∧ · auf A_F ⊗ M̄ gleich ℓ_c ⊗ M̄.
- *(3).* SK Teil C braucht nur (R1) und die Ausrichtung aller b ∈ 𝔅 für die betrachtete Abbildung. ℰ̄ ist F₂-linear X → A_F ⊗ M̄, also gilt Ū = A ⊗ M̄_bin. M̄_bin liegt in M̄₀, also ist dim₂ M̄_bin = dim_F(F·M̄_bin). Wäre F·M̄_bin ≠ M̄, so gäbe es ψ ∈ H_al ∖ 0 mit f(ψ(x)) = 0 für alle f und x, also ψ = 0. Damit ist h̄ = a − r_σ.
- *(4).* (f ⊗ id)(Ū) = (f ⊗ id)(A ⊗ M̄_bin) = M̄_bin, und (f ⊗ id) ∘ ℰ̄ = π ∘ φ_f. Also π(M_f) = M̄_bin. Der Kern von π auf M_f ist M_f ∩ M_σ. ∎

### 3.2 Binarität und Keilrang

**Folgerung Q.1 [H].** In der universellen Lage gilt: ℰ binär ⟺ r_σ = 0 ⟺ alle Keilwerte sind null. Zudem ist jedes binäre Element von H_v ausgerichtet, also H_bin = H_al ∩ Hom(X, A) und dim₂ H_bin = a − r_σ.
- „⇐“: Bei r_σ = 0 ist H_v = H_al, und das hat eine binäre Basis.
- „⇒“: Hat H_v eine binäre F-Basis, so ist jedes Basiselement φ binär. Aus Σ_c λ_c ℓ_c ∧ φ(ρ_c) = 0 mit binären ℓ_c ∧ φ(ρ_c) folgt koordinatenweise jedes ℓ_c ∧ φ(ρ_c) = 0, weil die λ_c über F₂ unabhängig sind. Also H_v = H_al.
- Das ist SK Teil B mit Umkehrung. Damit ist auch das Keilrang-Lemma bewiesen, das ich in den Vorüberlegungen benutzt habe: dim H_bin ≥ a − r_σ, hier sogar mit Gleichheit.

**Folgerung Q.2 (Zahlen) [H].** Sei U_σ = U ∩ (A_F ⊗ M_σ) = ℰ(X_σ) mit X_σ = ker ℰ̄, d_σ = dim₂ U_σ und s_σ = dim_F(F·U ∩ A_F ⊗ M_σ). Dann gilt

  m − dim K₂ = 3(a − r_σ) + d_σ,  k_H = 3(a − r_σ) + s_σ,  0 ≤ s_σ ≤ 3r_σ.

Folglich gilt h_f ≥ a − r_σ für jedes f, mit Gleichheit genau bei M_f ∩ M_σ = 0. Bei binärem ℰ ist r_σ = 0 und c_f = 0 (Q.1). Ein Wert h_f > a − r_σ verlangt also Elemente von M_f in der Keilkoordinate. Beispiel aus SK §2.5: μ und zμ in M_f.

### 3.3 Q und KM zusammen

**Folgerung Q.3 (Rangtest in Keilkoordinaten) [H].** Für jedes f gilt

  A ⊗ (M_f ∩ M_σ) ⊆ U_σ + Δ_f,  also 3c_f ≤ d_σ + δ_f^σ,  δ_f^σ = dim₂((U_σ + Δ_f)/U_σ).

*Herleitung.* N_b liegt in A_F ⊗ M_σ: Wendet man π an, so gilt ℓ_c ∧ π(N_b) = π(W_c(b)) = 0 für c = 0, 1, also π(N_b) ∈ (p ⊗ M̄) ∩ (q ⊗ M̄) = 0. Also ist Δ_f ⊆ A_F ⊗ M_σ. Schneidet man KM.1 mit A_F ⊗ M_σ, so folgt (U + Δ_f) ∩ (A_F ⊗ M_σ) = U_σ + Δ_f. ∎

**[H]** Mit Q.2 ist 3h_f = 3(a − r_σ) + 3c_f ≤ m − dim K₂ + δ_f^σ. Das ist wieder Dots Test, jetzt aber mit drei Präzisierungen:
- Der binäre Anteil von ℰ trägt nichts zum Defekt bei.
- Die Unterschranke h ≥ 4 + d′ − r′ aus H4 §4 ist der Fall a = 4, c_f ≥ d′, r_σ = r′. Satz Q gibt sie als Gleichung h_f = 4 − r_σ + c_f und ohne die Annahme F·M_f = M.
- Die Normalform π(M_f) = M̄_bin gilt für alle sieben f zugleich. Das ist die gesuchte Kopplung über die Ebenen hinweg, aber nur außerhalb der Keilkoordinate.

---

## 4. Grad-eins-Normalform der Keilkoordinate

**[H]** Schreibe ein φ ∈ H_v mit Koeffizienten in F₂[z] als φ = Σ_i z^i α_i mit binären α_i: X → A. Die Bedingung je Produkt zerfällt nach Potenzen von z. Mit A_i^c := ℓ_c ∧ α_i(ρ_c) und λ₀ = 1+z, λ₁ = z+z², λ₂ = z gilt für Grad eins (φ = α₀ + zα₁):
- z⁰: A_0^0 = 0;
- z³: A_1^1 = 0;
- z¹ und z² zusammen: A_0^2 = A_1^2 und A_1^0 + A_0^1 + A_0^2 = 0.

Mit α₂ := α₀ + α₁ heißt das: α_c ist in Farbe c ausgerichtet, und Σ_c ℓ_c ∧ α_{c+1}(ρ_c) = 0 je Produkt (Indizes mod 3). Der Keil ist W_c(φ) = z(1+z) β_c mit β_c = ℓ_c ∧ α_{c+1}(ρ_c).

**[Ü]** (Forney, minimale Polynombasen, IEEE Trans. Autom. Control 1975; Standard.) Der Modul H_v ∩ F₂[z]^n ist frei vom Rang a und hat eine minimale Basis mit der Eigenschaft der vorhersagbaren Grade.

**[H]** Mit Q.1 hat er genau a − r_σ Basiselemente vom Grad null. Nichtbinär heißt also: Es gibt ein Basiselement vom Grad d ≥ 1, und die Keilkoordinate ist ein Polynom in z mit binären Koeffizientenabbildungen. Ob Grad eins genügt, weiß ich nicht.

**[V]** Bei r_σ = 1 und Grad eins ließe sich der Defekt Δ_f ganz durch die binären Tripel ausdrücken. Das wäre ein Weg, U_σ zu bestimmen (§6).

---

## 5. Anwendung auf die drei Zweige

**[Ü]** Ausgangslage aus den Quellen:
- H4 außen (θ = 2): Nach H4 §8 bleiben 2 108 binäre und 1 040 nichtbinäre Masken in `chatgpt-14-3-h4/ref/rest.jsonl`. Der γ-Typ ist only1, only2 oder equal (also r′ = 1), und h ≤ 6.
- H5 bei θ = 2: Es bleiben 6 540 nichtbinäre Masken (`nonbin-1`, `nonbin-2`) mit h ∈ {5, 6}. Bei u = 1 und θ = 2, 3 sind es 26 670 Zeilen in `uone-nonbin.jsonl` (H5 §§5–6).
- H6 bei θ ≥ 2: H6 §7 nennt neun Labeltypen und lokale Keilmodelle ohne gemeinsame Normale, ohne ℰ-Modell und ohne Masken.

**H4 außen: nicht getroffen [H].**
- *Binäre Masken:* r_σ = 0. Satz Q fällt hier mit SK Teil C zusammen und gibt nichts Neues.
- *Nichtbinäre Masken:* Dots Filter ist schon der Test aus Q.3 (Unterschranke 4 + d′ − r′, Oberschranke (14 + rank Z\*)/3).
- Q präzisiert nur: h = 3 + c_f bei r_σ = 1. h ≥ 5 verlangt zwei F₂-unabhängige Vielfache von μ in M_f.
- Eine Maske fällt dadurch nur weg, wenn Dots Z\* Anteile außerhalb der Keilkoordinate mitzählt. **[V]** In `keil.py` scheint Z\* im formalen Raum der γ-Werte zu liegen, also schon in A ⊗ M_σ. Dann fällt keine Maske weg. Ich habe die Masken nicht neu gerechnet, weil die Kontraktion dort dieselbe ist (Bemerkung in §2.2).
- Ein Restregister gegenüber `rest.jsonl` entsteht nicht.

**H5 bei θ = 2, 3: nicht getroffen [H].**
- Dieselbe Lage: Die Rangbedingung in H5 §5 ist der Z\*-Test.
- Q gibt zusätzlich: h = 5 oder 6 bei r_σ = 1 verlangt c_f = 2 oder 3. Bei r_σ = 2 verlangt es c_f = 3 oder 4.
- Mit m − dim K₂ = 3(4 − r_σ) + d_σ folgt bei m = 14 und K₂ = 0: d_σ = 5 (r_σ = 1) oder 8 (r_σ = 2).
- Q.3 verlangt 3c_f ≤ d_σ + δ_f^σ. Das sind 6 ≤ 5 + δ oder 9 ≤ 5 + δ (r_σ = 1), also δ ≥ 1 oder δ ≥ 4.
- Ohne Kenntnis von Δ_f relativ zu U_σ schließt das nichts aus. Die Register bleiben unverändert.

**H6 bei θ ≥ 2: nicht getroffen [H].**
- H6 §7 fragt nach einer „labelkorrigierten Kontraktion für mehrere Ebenen und 3h − 14“. Satz KM ist genau diese Kontraktion, mit exaktem Defekt und Punktform. Q.3 ist die zugehörige Ungleichung, für jedes f und ohne gemeinsame Normale.
- Damit ist die Form der Kopplung geliefert. Für einen Ausschluss braucht man in jedem der neun Typen δ_f^σ < 3c_f − d_σ, und dafür ein Modell der Keilwerte mit ihren Anordnungen. H6 hat keine Masken.
- Eine Aufzählung habe ich nicht gebaut. Mit dem verfügbaren Wissen ist δ_f^σ nicht klein zu erzwingen: Δ_f wird von bis zu 42 Anordnungen je Label erzeugt.
- Ergebnis: nicht getroffen. Der Typenzweig ist auf die Frage „δ_f^σ gegen 3c_f − d_σ“ zurückgeführt, ohne Register.

---

## 6. Hängestelle

**[H]** Nach Satz Q ist alles außerhalb der Keilkoordinate bestimmt: Ū = A ⊗ M̄_bin, h̄ = a − r_σ, gleich für alle Ebenen. Offen ist nur die Keilkoordinate:
- ℰ|_{X_σ}: X_σ → A_F ⊗ M_σ mit dim₂ X_σ = dim K₂ + d_σ und d_σ = m − dim K₂ − 3(a − r_σ). Die Zahl d_σ ist durch m festgelegt.
- Satz KM liefert A ⊗ (M_f ∩ M_σ) ⊆ U_σ + Δ_f mit labelbestimmtem Δ_f.
- **Was fehlt, ist die Lage von U_σ zu Δ_f.** (R1) sieht X_σ nicht direkt, weil die rechten Werte der Produkte nicht in X_σ liegen müssen. (KW) legt nur Δ_f fest, nicht U_σ.
- Ein Ausschluss bräuchte entweder U_σ ∩ (A ⊗ C) = 0 für geeignete binär erzeugte C ⊆ M_σ oder eine Schranke δ_f^σ ≤ 3c_f − d_σ − 1.
- Der natürliche Wiedereinstieg ist §4. Bei r_σ = 1 ist die Keilkoordinate ein Polynom Σ z^i α_i(x) mit binären α_i. Bei Grad eins sind α₀, α₁, α₀ + α₁ farbweise ausgerichtete binäre Abbildungen, und dann wären U_σ und Δ_f beide durch dieselben Tripel ausgedrückt. **[V]** Dort könnte ein Zählargument wie SK Teil C greifen.

**Abbruchregel [H].** Drei Ansätze, einen Ausschluss zu erzwingen, trugen nicht (Summe über f, saubere Ebenen, Punktform mit Dimensionszählung). Sie liegen mit Gründen in `versuche/V-TZ-theta-zwei-kopplung.md`.

---

## 7. Nachrechnung

**[N]** Ordner `opus-theta-zwei-allgemein/`:
- `km_proben.py`: Standardbibliothek, Arithmetik in GF(256) (Polynom 0x11B, Erzeuger 3). Abschnitt 1 prüft Lemma KV, Abschnitt 2 Satz KM für Ω und Y samt Punktform. Abschnitt 3 ist die verfälschte Gegenprobe mit vertauschten Gewichten; sie muss scheitern.
- `referenz.txt`: erwartete Ausgabe.
- `run.sh`: POSIX-sh. Setzt PIP_TARGET, PIP_PREFIX und PYTHONPATH zurück und ruft `python3 -I` auf. Rückgabecode 0 genau dann, wenn alle Prüfungen bestehen, die Gegenprobe erkannt wird und die Ausgabe gleich `referenz.txt` ist.
- Laufzeit etwa sechs Sekunden auf einem Kern; geprüft auch mit gesetztem PIP_TARGET.

Nicht nachgerechnet: Satz Q und die Folgerungen in §3 (reine Lineare Algebra und SK Teil C), §4 und die Anwendungen in §5.

---

## 8. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Anfang), Kopf und Ende von `STATUS.md` und `LOG.md`, der Auftrag, SK, H4 mit `keil.py`, `explore.py`, `trans.py`, GL-H5θ, H5 §§1, 5, 6, H6, KA §6, PD §3, GL-PS Teil 1, `chatgpt-13-3-pi-zwei-schluss.md` §3, das Verzeichnis `versuche/`.
- Das Projektgedächtnis enthielt nichts zu diesem Auftrag.
- Verbrauch: eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit unter einer Minute.
