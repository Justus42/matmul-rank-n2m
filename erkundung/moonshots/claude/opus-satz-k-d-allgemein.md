Außerhalb der Stufen, ungeprüft, kein Status.

# Ebenensatz K und Relationscodesatz D für allgemeines m

- **Auftrag:** `erkundung/moonshots/auftrag-opus-satz-k-d-allgemein.md` (opus-satz-k-d-allgemein).
- **Autor:** Claude Code, eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Lesestand:** `main` bei `f5110604d6a8fa3b46ae86dc14c3d7e7a11871e8` (Merge von #2089).
- **Gegenstand:** die Hebel H1 und H2 aus `opus-kartierung-allgemein.md` §6. Satz K und Satz D stehen hier ohne die Zahlen von m = 14, mit vollständigen Voraussetzungen und einer Herleitung, die ohne die Profilberichte lesbar sein soll. Dazu kommen die Instanzen bei m = 13, 14 und 15 und eine eigene Nachrechnung der Fano-Tafel. Neue Profilfälle bearbeite ich nicht.

**Kennzeichnung.** Jede Aussage trägt eine Marke. Eine Marke am Anfang eines Absatzes, einer Liste oder einer Tafel gilt für das Ganze, bis eine andere kommt.
- **[H] hergeleitet:** in diesem Text von Hand hergeleitet.
- **[Ü] übernommen:** steht so in der genannten Quelle, hier nicht neu abgesichert.
- **[N] nachgerechnet:** mit dem Ordner `opus-satz-k-d-allgemein/` (eigener Code, §5).
- **[V] vermutet:** nicht belegt.

Kurznamen der Quellen (Pfade unter `erkundung/`):
- H4 = `char2-allgemein/chatgpt-14-3-h4.md`; GL-H4 = `char2-allgemein/opus-gegenlesung-dot-h4.md` (Präzisierungen Q1–Q3);
- H5 = `char2-allgemein/chatgpt-14-3-h5.md`; H5θ = `char2-allgemein/chatgpt-14-3-h5-theta-eins.md`;
- PD = `moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md`; PV = `…/chatgpt-13-3-pi-vier.md`; TZ = `…/chatgpt-13-3-pi-vier-theta-zwei.md`;
- N3 = `…/chatgpt-13-3-pi-drei-nebentupel.md`; P111 = `…/chatgpt-13-3-pi-drei-eins-eins-eins.md`;
- FM13 = `…/fable-beweisarchitektur-m13.md`; FA10 = `a10-a12/fable-beweisarchitektur.md`;
- NOR = `char2-allgemein/opus-14-3-normalen.md`; TK = `moonshots/claude/opus-sechzehner-theta-karte.md`; KA = `moonshots/claude/opus-kartierung-allgemein.md`.

---

## 0. Ergebnis in Kürze

| Nr. | Aussage | Marke | Abschnitt |
|---|---|---|---|
| 1 | **Satz K, Teil A.** Haben alle Produkte mit nichtnullem Keil ihre linken Werte in einer binären Ebene L = ker f, dann gilt U = ℰ(X) = A ⊗ M_f. Also 3h = m − dim K₂ mit K₂ = ker ℰ ∩ X, insbesondere 3h ≤ m. Außerdem ist k_H durch drei teilbar. | H | 2 |
| 2 | Teil A braucht die Basiszusammensetzung aus GL-H4 Q2 (Paarglieder, Paket-Y, Ω) nicht. Es genügt eine beliebige Erzeugendenmenge aus Rang-eins-Produkten. Der Grund ist eine Fallunterscheidung über alle Rang-eins-Formen. | H | 2.3 |
| 3 | **Teil B.** Ist ℰ binär und sind λ₀, λ₁, λ₂ über F₂ unabhängig, so verschwinden alle Keile auf realisierten Labels. Daraus folgt Q1. | H | 2.2 |
| 4 | **Teil C.** Sind alle Produkte ausgerichtet, so gilt U = A ⊗ M_bin. Deshalb ist der Rang von U durch drei teilbar, und ein ausgerichtetes Bild der Kodimension eins oder zwei ist unmöglich. Das ist stärker als N3 §4.1. | H, N | 2.2, 5.3 |
| 5 | **Folgerung K.4 (θ = 1).** Aus k_H ≥ 3a − 2 und m − dim K₂ ≤ 3a + 2 folgen Keilnull und Binarität. Die Annahme von H5 §2, jeder aktive Defekt habe zwei Paritätseinsen, wird nicht gebraucht. | H | 2.2 |
| 6 | **Bei m = 15 (a = 4) trägt K.4 nicht ohne Zusatz:** Teil A lässt h = 5 zu, genau wenn K₂ = 0. Dann versagt der λ-Schluss. Das zeige ich an einem expliziten Beispiel (μ und zμ in M_f). | H | 2.5, 4.3 |
| 7 | **Satz D** (Mindestgewicht ≥ 9) braucht nur (K4), nicht f₁ ≤ 1. Nichtnullige Rechte folgen aus (K4). Satz D ist frei von m und von ℰ. | H, N | 3 |
| 8 | **Dimension:** dim C ≥ κ₀ − Δ mit Δ = β + ρ − dim(W₀ + W₁ + W₂). Hier ist ρ die Dimension der reinen Punktrelationen. Griesmer gibt κ₀ ≤ Δ + b\*(Δ), geschlossen bis Δ = 14 (Tafel in §3.6). | H, N | 3.4, 3.6 |
| 9 | **Reiner Relationspreis allgemein:** ρ_c ≤ ⌊(β_c − w_c)/2⌋ + ρ_c^K. Dabei ist ρ_c^K die Dimension der Relationen über K₂. Unter f₁ ≤ 1 ist ρ_c^K = 0 für dim K₂ ≤ 2. **Bei dim K₂ = 3 nicht:** f₁ und f_j ≤ 2j − 1 lassen eine Kernrelation mit sechs Stellen zu. | H, N | 3.5, 3.7 |
| 10 | Eigene Fano-Tafel: alle 117 GL₃(F₂)-Klassen von Linienmultimengen der Größe 1 bis 8. Die Zählungen der Quelle (6, 12, 12, 474; Ränge 6, 7, 7, 7) werden genau getroffen. Der Formaltest allein schließt auch alle Multimengen mit weniger als sechs Geraden aus. Gegenprobe ohne Gruppengleichungen: Der Ausschluss scheitert in allen 51 Klassen, darunter 0012345 mit Rang sieben. | N | 5 |

---

## 1. Rahmen und Bezeichnungen

**[Ü]** (PD §1, H4 §1, H5 §1, FM13 §6.1, dort mit m = 13 oder 14; die Definitionen hängen nicht an m.)
- A = F₂³ mit den sieben Fano-Punkten, X = F₂^m, E = A ⊗ X.
- Ein Produkt ist b = (p, q) ⊗ (x, y) mit p, q ∈ A und x, y ∈ X. Seine Blöcke sind p⊗x, p⊗y, q⊗x, q⊗y. Sein Pfad ist Π(b) = (p⊗x, q⊗y, (p+q)⊗(x+y)).
- Die linken Werte sind ℓ = (ℓ₀, ℓ₁, ℓ₂) = (p, q, p+q), die rechten ρ = (x, y, x+y).
- Für a ∈ A, x ∈ X hat τ(a⊗x) die Diagonalblöcke null und beide Kreuzblöcke a⊗x. Es ist τ(E) = ker Π.
- R ist der Produktspann des Verfahrens. Er wird von einer Menge 𝔅 von Rang-eins-Produkten erzeugt (eine Basis oder irgendeine Erzeugendenmenge). Es gilt **(R1)** τ(E) ⊆ R, das ist die Brent-Bedingung in Spannform. V = Π(R).
- W_{c,P} = {w : P⊗w ∈ V_c rein} heißt Punktrechte. B_c = Σ_P P⊗W_{c,P} ist der reine Teil, β_c = dim B_c, β = Σβ_c. W_c = Σ_P W_{c,P} und w_c = dim W_c. B^E = Σ_c B_c ⊆ E.
- D = V/B ist der Defektraum. Das **Label** eines Produkts ist t(b) = [Π(b)] ∈ D; es ist linear auf R. Inaktiv heißt t(b) = 0, also jede Farbkomponente in B_c.
- F ⊇ F₂ ist ein Körper (in den Quellen F₂(z)). M ist ein F-Raum der Dimension a. ℰ: X → A_F ⊗ M ist F₂-linear mit F-Rang k_H. U = ℰ(X) ist ein F₂-Teilraum, K₂ = ker ℰ ∩ X. Es gilt dim_{F₂} U = m − dim K₂.
- Für f ∈ A\* ∖ 0 sei φ_f = (f ⊗ id)∘ℰ: X → M, M_f = φ_f(X) (binär), h = dim_{F₂} M_f.
- Eine Farbkomponente ℓ⊗ρ heißt **ausgerichtet**, wenn ℓ = 0 oder ℰ(ρ) ∈ ℓ ⊗ M. Reine Komponenten sind ausgerichtet (**[Ü]**, PD §3.2).

**Keilform [Ü]** (PV §2, TZ §2, H4 §1, H5 §2). Die Keilabbildung w_c(a⊗x) = a ∧ ℰ(x) ist linear auf E und tötet B_c. Mit den Gewichten λ = (s(s+t), t(s+t), st) am generischen inneren Punkt gilt für jede Farbkomponente eines Produkts λ_c ℓ_c ∧ ℰ(ρ_c) = σ(t_c). Ich schreibe das mit ε_c = 1/λ_c abstrakt:

**(KW)** Es gibt einen F₂-Raum T, lineare Abbildungen τ_c: D → T mit τ₀ + τ₁ + τ₂ = 0, die jeweils über die Farbprojektion D → V_c/B_c faktorisieren, eine lineare Abbildung σ: T → Λ²A_F ⊗ M und ε₀, ε₁, ε₂ ∈ F^× mit ε₀ + ε₁ + ε₂ = 0. Für jedes b ∈ 𝔅 und jede Farbe c gilt dann

  ℓ_c ∧ ℰ(ρ_c) = ε_c σ(τ_c(t(b))).

**[H, N]** Für λ = (s(s+t), t(s+t), st) ist Σ_c 1/λ_c = (t + s + (s+t))/(st(s+t)) = 0. Nachgerechnet für alle 64 770 Paare (s, t) über GF(256) (`satz_k_proben.py` §1). Die λ_c sind als Polynome s² + st, st + t², st über F₂ unabhängig (**[H]**).

Beispiele für (KW) **[Ü]**:
- *θ = 2* (H4, TZ): T = D_c/B_c für alle c (dort ein gemeinsames T = F₂²), τ_c ist die Farbklasse.
- *θ = 1* (PD §3.2, H5 §2): T = F₂, τ_c ist die Parität, σ ein einzelner Vektor.

Bei inaktivem b besagt (KW) gerade die Ausrichtung.

---

## 2. Satz K (Ebenensatz)

### 2.1 Voraussetzungen

Neben (R1) und (KW) nenne ich die Ebenenbedingung in zwei Formen:
- **(KL)** Es gibt eine binäre Ebene L = ker f ⊂ A mit folgender Eigenschaft: Jedes b ∈ 𝔅 ist ausgerichtet in allen drei Farben, oder alle seine nichtnullen linken Werte liegen in L.
- **(KN)** *Gemeinsamer binärer Normalenpunkt:* σ(T) ⊆ Λ²L ⊗ M.

**Lemma K0 [H].** (KN) impliziert (KL).

*Herleitung.*
- Sei b ∈ 𝔅 mit Labels t_c = τ_c(t(b)). Wegen Σ_c σ(t_c) = σ(0) = 0 sind entweder alle σ(t_c) null (dann ist b nach (KW) ausgerichtet) oder mindestens zwei.
- Ist σ(t_c) = (P∧Q)⊗γ ≠ 0 mit L = ⟨P, Q⟩, so folgt aus ℓ_c ∧ ℓ_c ∧ ℰ(ρ_c) = 0, dass ℓ_c ∧ σ(t_c) = 0. Damit liegt ℓ_c in L, denn R ∧ P ∧ Q = 0 genau für R ∈ L.
- Eine nullige Komponente hat τ_c = 0, weil τ_c über die Farbprojektion faktorisiert. Also liegen zwei nichtnulle linke Werte in L.
- Bei einem Ω liegt dann auch der dritte als Summe in L. Bei einer Y-Form (p = q, p = 0 oder q = 0) sind die nichtnullen linken Werte gleich. ∎

**Lemma K0′ [H].** Bei θ = 1 (T = F₂, σ ≠ 0) folgt (KN) aus der Bedingung

**(P2)** Unter den aktiven Komponenten der Parität eins kommen zwei verschiedene linke Punkte P ≠ Q vor.

*Herleitung.* Jeder solche Punkt R erfüllt R ∧ σ = 0, also σ ∈ (R∧A) ⊗ M. Es gilt (P∧A) ∩ (Q∧A) = ⟨P∧Q⟩, also σ ∈ Λ²⟨P, Q⟩ ⊗ M. ∎

### 2.2 Aussage

**Satz K [H].** Es gelten (R1) und (KW).

**(A) Ebenenteil.** Gilt (KL) mit L = ker f, so ist

  U = A ⊗ M_f,  also 3h = m − dim K₂ ≤ m  und  k_H = 3·dim_F(F·M_f).

Außerdem spannen die Rechten der ausgerichteten Komponenten an Punkten außerhalb L den Raum X. Bei (KL) in der strengen Form („alle aktiven Produkte in L“) sind das die reinen äußeren Rechten.

**(B) Keilnull bei binärem ℰ.** Es gebe eine F₂-Form M₀ ⊂ M (eine F₂-Basis von M₀ ist F-Basis von M) mit U ⊆ A ⊗ M₀. Sind λ₀, λ₁, λ₂ über F₂ unabhängig, so ist σ ∘ τ_c = 0 für jede Farbe c. Folglich ist jede Farbkomponente jedes Elements von R ausgerichtet, auch jeder nichtreine einfache Vertreter.

**(C) Ausgerichteter Fall.** Ist jedes b ∈ 𝔅 in allen Farben ausgerichtet (etwa nach (B)), so gilt (A) für jede Ebene L. Folglich sind alle M_f gleich, M_f = M_bin := Σ_f M_f, und

  U = A ⊗ M_bin,  dim_{F₂} U = 3 dim M_bin,  k_H = 3 dim_F(F·M_bin).

Ein ausgerichtetes Bild hat also nie die Kodimension eins oder zwei in A ⊗ M₀. Ist k_H ≥ 3a − 2 und ℰ binär bezüglich M₀, so ist U = A ⊗ M₀, k_H = 3a und dim K₂ = m − 3a.

**Folgerung K.4 (Binarität bei θ = 1) [H].** Es gelte (KW) mit T = F₂, dazu (P2), k_H ≥ 3a − 2 und

  **(Bm)** m − dim K₂ ≤ 3a + 2  (zum Beispiel m ≤ 3a + 2).

Dann ist σ = 0, ℰ ist binär, U = A ⊗ M₀ und k_H = 3a.

*Herleitung von K.4 aus A, B, C.*
1. Angenommen σ ≠ 0. Nach K0′ und K0 gilt (KL). Nach (A) ist U = A ⊗ M_f und k_H = 3 dim_F(F·M_f) ≥ 3a − 2, also dim_F(F·M_f) = a.
2. Aus 3h = m − dim K₂ ≤ 3a + 2 folgt h ≤ a ≤ h. Eine binäre Basis von M_f ist also F-Basis von M, und ℰ ist binär bezüglich M₀ = M_f.
3. Nach (B) ist σ ∘ τ_c = 0. Das widerspricht σ ≠ 0, denn Komponenten der Parität eins kommen vor.
4. Also σ = 0. Jedes Produkt ist ausgerichtet, und (C) gibt U = A ⊗ M_bin mit k_H = 3 dim_F(F·M_bin) ≥ 3a − 2, also dim_F = a.
5. Mit (Bm) wie in Schritt 2 ist dim M_bin = a, ℰ binär bezüglich M_bin, und k_H = 3a. ∎

### 2.3 Herleitung von (A), (B), (C)

Der **Kreuzwert** eines Elements r von A² ⊗ X² ist Z(r) = (id_A ⊗ φ_f)(Block (q, x) von r). Z ist F₂-linear. Für ein Produkt ist Z(b) = q ⊗ φ_f(x). Es gilt Z(τ(a⊗x)) = a ⊗ φ_f(x), also

  **(Z1)** Z(τ(E)) = A ⊗ M_f.

Sei g = i_f ∘ σ: T → A_F ⊗ M. Dabei ist i_f die Kontraktion Λ²A ⊗ M → A ⊗ M mit i_f(a∧b ⊗ μ) = f(a) b⊗μ + f(b) a⊗μ.

**Lemma K1 (ausgerichtete Produkte) [H].** Ist b in allen drei Farben ausgerichtet, so liegt Z(b) in U.

*Herleitung (alle Rang-eins-Formen):*
- *q = 0:* Z(b) = 0.
- *p = 0 ≠ q:* Die Komponenten q⊗y und q⊗(x+y) sind ausgerichtet, also ℰ(x) = ℰ(x+y) + ℰ(y) = q⊗μ. Dann Z(b) = f(q) q⊗μ = f(q) ℰ(x).
- *p = q ≠ 0:* ℰ(x) = p⊗α₀, also Z(b) = f(p) ℰ(x).
- *p ≠ q, beide ≠ 0 (Ω):* Aus ℰ(x) = p⊗α₀, ℰ(y) = q⊗α₁, ℰ(x+y) = (p+q)⊗α₂ folgt p⊗(α₀+α₂) + q⊗(α₁+α₂) = 0, also ein gemeinsames α. Dann Z(b) = f(p) q⊗α = f(p) ℰ(y).

In allen Fällen ist Z(b) ∈ {0, ℰ(x), ℰ(y)} ⊆ U. ∎

**Lemma K2 (Labellinearität) [H].** Liegen alle nichtnullen linken Werte von b in L, so gilt

  Z(b) = ε₀ g(t₁),  t_c = τ_c(t(b)).

*Herleitung.*
- Kontraktion der Gleichung aus (KW) mit f gibt (Charakteristik zwei)

  ℓ_c ⊗ a_c = f(ℓ_c) ℰ(ρ_c) + ε_c g(t_c),  a_c = φ_f(ρ_c).

  Für ℓ_c ∈ L entfällt der erste Summand.
- *Ω (p, q unabhängig in L):* Aus p⊗a₀ = ε₀ g(t₀) folgt g(t₀) = p⊗s₀ mit s₀ = a₀/ε₀. Ebenso g(t₁) = q⊗s₁ mit s₁ = a₁/ε₁. Farbe 2 gibt (p+q)⊗(ε₀s₀ + ε₁s₁) = ε₂(p⊗s₀ + q⊗s₁), wegen t₂ = t₀ + t₁. Der Koeffizient bei p liefert (ε₀ + ε₂)s₀ = ε₁s₁, also ε₁s₀ = ε₁s₁ und s₀ = s₁. Damit Z(b) = q⊗a₀ = ε₀ q⊗s₁ = ε₀ g(t₁).
- *p = q = P ∈ L:* t₂ = 0, also t₀ = t₁. Dann Z(b) = P⊗a₀ = ε₀ g(t₀) = ε₀ g(t₁).
- *p = 0, q = Q ∈ L:* t₀ = 0 und t₁ = t₂. Mit φ_f(x) = a₁ + a₂ ist Z(b) = (ε₁ + ε₂) g(t₁) = ε₀ g(t₁).
- *q = 0:* Z(b) = 0 und t₁ = 0. ∎

**[N]** Die Identität ist über GF(16) für alle ε₀ ≠ ε₁ (ε₂ = ε₀ + ε₁), alle Lagen in L und alle Lösungen (a₀, a₁) geprüft: 20 160 Ω-Lösungen und 10 080 Y-Fälle (`satz_k_proben.py` §2). dim M = 1 genügt, weil die Gleichungen koordinatenweise in M gelten.

**Herleitung von (A) [H].**
- *A ⊗ M_f ⊆ U.* Nach (KL) erfüllt jedes b ∈ 𝔅 eines der beiden Lemmata. Ein ausgerichtetes b hat σ(t_c) = 0 für alle c, also ε₀g(t₁) = 0. Damit gilt **Z(b) ≡ ε₀ g(τ₁(t(b))) mod U für alle b ∈ 𝔅**, und durch Linearität für alle r ∈ R. Für r ∈ τ(E) ist t(r) = [Π r] = 0, also Z(r) ∈ U. Mit (Z1) folgt A ⊗ M_f ⊆ U.
- *Außenspann.* Sei W_out der Spann der Rechten ρ aller ausgerichteten Komponenten ℓ⊗ρ von Produkten aus 𝔅 mit ℓ ∉ L. Angenommen, W_out ≠ X. Wähle g ∈ X\* ∖ 0 mit g(W_out) = 0 und setze Ψ(r) = (f ⊗ g)(Block (q, x) von r), linear.
  - Liegen alle linken Werte von b in L, so ist f(q) = 0.
  - Sonst ist b ausgerichtet. Bei p ∉ L ist x ∈ W_out. Bei p ∈ L und q ∉ L liegen q und p+q außerhalb L, also y, x+y ∈ W_out und damit x ∈ W_out. Bei q ∈ L ist f(q) = 0.
  - Also verschwindet Ψ auf 𝔅 und damit auf R. Aber Ψ(τ(a⊗x)) = f(a)g(x) ist nicht identisch null. Widerspruch zu (R1). Also W_out = X.
- *U ⊆ A ⊗ M_f.* Für eine erzeugende Rechte ρ ∈ W_out ist ℰ(ρ) = ℓ⊗α mit f(ℓ) = 1, also α = φ_f(ρ) und ℰ(ρ) ∈ A ⊗ M_f. Also U = ℰ(W_out) ⊆ A ⊗ M_f.
- *Zahlen.* dim_{F₂}(A ⊗ M_f) = 3h und dim_{F₂} U = m − dim K₂. Der F-Spann von U ist A_F ⊗ F·M_f mit F-Dimension k_H. ∎

**Herleitung von (B) [H].**
- (KW) gilt durch Linearität für jedes r ∈ R: w_c(Π_c r) = ε_c σ(τ_c(t(r))). Da Π(R) = V, gilt das für jedes v ∈ V.
- w_c(v_c) liegt in Λ²A ⊗ M₀, denn ℰ(X) ⊆ A ⊗ M₀. Setze v′_c = ε_c σ(τ_c[v]). Diese Vektoren sind binär, und wegen Σ_c τ_c = 0 gilt Σ_c λ_c v′_c = Σ_c σ(τ_c[v]) = 0.
- In einer F₂-Basis von Λ²A ⊗ M₀ (sie ist F-Basis) heißt das koordinatenweise Σ λ_c·(0 oder 1) = 0. Die F₂-Unabhängigkeit der λ_c erzwingt v′_c = 0. ∎

**Herleitung von (C) [H].**
- Ausgerichtete Produkte erfüllen (KL) für jede Ebene, also gilt (A) für jedes f. Aus A ⊗ M_f = U = A ⊗ M_{f′} folgt M_f = M_{f′}.
- Die Kodimension von U = A ⊗ M_bin in A ⊗ M₀ ist 3(a − dim M_bin), ein Vielfaches von drei.
- Aus k_H = 3 dim_F(F·M_bin) ≥ 3a − 2 folgt F·M_bin = M. Mit M_bin ⊆ M₀ folgt M_bin = M₀. ∎

**[N]** `satz_k_proben.py` §3 prüft Teil C an kleinen Beispielen ohne den obigen Text:
- alle binären ℰ für (a, m) = (1, 1…3) und (2, 1…2), dazu Stichproben bei (1, 4), (2, 3), (3, 2), (3, 3) und drei surjektive ℰ bei a = 2;
- jedes Mal, wenn die ausgerichteten Produkte τ(E) erzeugen, ist ℰ(X) = A ⊗ M_bin; die beobachteten Ränge sind 0, 3, 6;
- Bilder der Kodimension eins (a = 2, m = 5 und m = 6) und zwei (a = 2, m = 4) erfüllen die Voraussetzung nicht.

### 2.4 Wie Q1–Q3 eingearbeitet sind

**[H]**, zu den Präzisierungen aus GL-H4:
- **Q1** (σ = 0 richtet nichtreine einfache Vertreter aus): Das ist Teil (B). Bei h = a ist ℰ nach (A) binär, und (B) gibt σ∘τ = 0 für alle Komponenten, nicht nur für reine.
- **Q2** (drei übernommene Zutaten von H4 §4):
  - (i) Die Basiszusammensetzung mit (K3) wird nicht gebraucht. Lemma K1 deckt jede Rang-eins-Form ab, Paarglieder und inaktive Y eingeschlossen. 𝔅 darf irgendeine Erzeugendenmenge von R sein.
  - (ii) Die Linearität des Labels ist t(r) = [Π r]. Sie wird im Schritt „r ∈ τ(E) ⇒ t(r) = 0“ benutzt.
  - (iii) Die Keilgleichung für jede Farbkomponente ist (KW).
- **Q3** (K5 entbehrlich): Das steht bei Satz D (§3.6). Die Griesmer-Folgerung ist für jedes Δ als geschlossene Tafel ausgeschrieben.

### 2.5 Wo die Folgerung an m hängt

**[H]** Teil A, B und C enthalten m nur in der Gleichung 3h = m − dim K₂. K.4 braucht h = a, und das sichert (Bm): m − dim K₂ ≤ 3a + 2.
- Bei a = 4 gilt das für m ≤ 14 ohne weitere Kenntnis.
- Bei m = 15 erlaubt (A) die Werte h = 4 (dim K₂ = 3) und h = 5 (K₂ = 0).

**Beispiel, dass der λ-Schluss bei h = a + 1 versagt [H].** Sei M_f binär fünfdimensional mit F-Relation ι(e₂) = z·ι(e₁), also μ₂ = zμ₁. Sei ε = (1, z, 1+z) und σ = ω ⊗ μ₁ mit ω ∈ Λ²L. Dann sind
- ε₀σ = ι(ω⊗e₁),
- ε₁σ = ω ⊗ zμ₁ = ι(ω⊗e₂),
- ε₂σ = ι(ω⊗(e₁ + e₂))

alle binär, und ihre Summe ist null. Die Koordinaten sind nicht eindeutig, und (B) greift nicht. Der Ausschluss von σ ≠ 0 bei m = 15 braucht also eine zusätzliche Eingabe, etwa K₂ ≠ 0. Ohne sie bleibt genau der Fall σ ≠ 0, K₂ = 0, h = 5, ε_cγ ∈ M_f in mindestens zwei Farben (σ = (P∧Q)⊗γ).

---

## 3. Satz D (Relationscode)

### 3.1 Voraussetzungen

**[Ü]** (H5 §3, H4 §6, FM13 §6.1.) Gegeben sind κ₀ inaktive Ω, j = 1, …, κ₀. Ihre linken Werte (p_j, q_j, p_j + q_j) sind die drei Punkte einer Fano-Geraden N_j. Ihre Komponenten ℓ_{j,c} ⊗ ρ_{j,c} liegen in B_c. Die Klasse des Ω ist β_j = [p_j ⊗ y_j] mod B^E. Sie ist gleich [q_j ⊗ x_j], weil p⊗y + q⊗x = (p+q)⊗(x+y) + p⊗x + q⊗y ∈ B^E.

**(K4)** Die Klassen β₁, …, β_{κ₀} sind in E/B^E linear unabhängig. **[Ü]** FM13 §6.1 leitet das aus der Bijektivität der Relationsabbildung auf E her. Der Schluss enthält m nicht.

Der **gruppennullige Code** C ⊆ F₂^{κ₀} besteht aus den Teilmengen T, für die an jedem Punkt P und in jeder Farbe c die Summe der ρ_{j,c} mit j ∈ T und ℓ_{j,c} = P null ist.

### 3.2 Aussage

**Satz D [H, N].** Unter (K4) hat jedes Wort T ≠ 0 von C mindestens neun Elemente.

Weder ℰ noch Binarität, m, f₁ ≤ 1 oder eine Direktheit gehen ein. Gebraucht werden nur die Fano-Ebene und (K4).

### 3.3 Herleitung

**Schritt 0: (K4) erzwingt nichtnullige Rechte [H].** Ist ein ρ_{j,c} = 0, so ist β_j = 0:
- bei x = 0 wegen β_j = [q⊗x];
- bei y = 0 wegen β_j = [p⊗y];
- bei x = y wegen β_j = [p⊗x] und p⊗x ∈ B^E.

β_j = 0 widerspricht (K4). Die Quellen leiten dasselbe aus f₁ ≤ 1 her (H5 §3 Punkt 3; GL-H4 1.6). Das ist entbehrlich. Folglich hat keine Gruppe von T genau ein Element **(G)**.

**Schritt 1 [H, wie H5 §3.1, GL-H4 1.6].** Für jede Gerade N sei R_N = Σ_{j∈T, N_j=N} R_j, wobei R_j: ⟨N⟩ → X linear ist mit R_j(ℓ_{j,c}) = ρ_{j,c}.
- Die Form (a, b) ↦ [a ⊗ R_N(b)] mod B^E ist alternierend, denn a ⊗ R_j(a) ∈ B_c. Ihr Wert ist Σ_{j: N_j=N} β_j.
- Hat R_N eine Nullstelle auf N ∖ 0, so ist dieser Wert null, gegen (K4).

**Schritt 2 [H].**
- Die Gruppengleichungen am Punkt P geben Σ_{N∋P} R_N(P) = 0. Also liegt kein Punkt auf genau einer getroffenen Geraden.
- **[N]** Unter den 127 nichtleeren Geradenmengen haben genau 15 diese Eigenschaft: die sieben Büschelkomplemente (vier Geraden), die sieben Sechsermengen und die ganze Ebene.
- Im Viererfall verkleben die R_N zu einem linearen R: A → X (**[N]**: an jedem Büschel genau acht verträgliche Skalarkarten, alle linear).
- Es gilt Σ_{P≠0} P⊗R(P) = 0 (**[N]** für alle 512 linearen R). Also ist auch v⊗R(v) in B^E, und [a⊗R(b)] ist auf ganz A alternierend.
- Die vier Normalen summieren zu null (**[N]**). Die Klassensumme ist null, gegen (K4). Also trifft T mindestens sechs Geraden.

**Schritt 3: endlicher Formaltest [H, N].**
- Jedes Vorkommen i einer Linienmultimenge der Größe n erhält formale Rechte x_i, y_i und eine von sechs Orientierungen.
- Q = F₂^{2n}/(Gruppensummen).
- In A ⊗ Q werden die n Kreuztensoren ℓ_{i,0} ⊗ ρ_{i,1} modulo des Spanns der 3n Endpunkttensoren gerechnet. Ist ihr Rang kleiner als n, so liegt eine nichtleere Summe von Kreuztensoren im Endpunktspann.
- Jede wirkliche Belegung ist ein linearer Lift. Also wäre eine nichtleere Summe der β_j null, gegen (K4).
- **[N]** Für alle Linienmultimengen bis n = 8 und alle Orientierungen ohne Einzelgruppe ist der Rang kleiner als n (Tafel in §5.1). Damit ist das Mindestgewicht ≥ 9. ∎

**Nebenbefund [N].** Der Formaltest schließt auch alle 47 Klassen mit weniger als sechs verschiedenen Geraden aus, die (G) bestehen. Für Gewicht ≤ 8 sind die Schritte 1 und 2 also logisch entbehrlich. Sie verkleinern nur die Tafel.

### 3.4 Dimensionsschranke

**[H]** Sei Θ: F₂^{κ₀} → ⊕_{c,P} W_{c,P} die Abbildung T ↦ (Σ_{j∈T, ℓ_{j,c}=P} ρ_{j,c})_{c,P}. Dann ist C = ker Θ. Das Bild liegt im Kern der Summenabbildung ⊕_{c,P} W_{c,P} → X, denn die drei Rechten eines Ω summieren zu null. Also

  **dim C ≥ κ₀ − Δ,  Δ = Σ_{c,P} dim W_{c,P} − dim(W₀ + W₁ + W₂).**

Die Abbildung ⊕_P P⊗W_{c,P} → B_c ist surjektiv. Ihr Kern ist der Raum Rel_c der reinen Punktrelationen Σ_P P⊗w_P = 0, mit ρ_c = dim Rel_c. Daher Σ_P dim W_{c,P} = β_c + ρ_c und

  **Δ = β + ρ − w_Σ,  ρ = Σ_c ρ_c,  w_Σ = dim(W₀ + W₁ + W₂) ≤ m.**

In der Schreibweise der Quellen ist w_Σ = m (bei 14 in H5 §1 hergeleitet). Mit ρ_c ≤ 1 in den H Farben, in denen eine volle Relation möglich ist, und ρ_c = 0 sonst, ergibt sich Δ ≤ β + H − m. Bei m = 14, β = 24 ist das Δ ≤ 10 + H, wie in H5 §3.1.

### 3.5 Reiner Relationspreis allgemein

**Lemma P [H].** Sei Σ_P P⊗w_P = 0 eine reine Punktrelation der Farbe c.
1. Alle α_P mit ℰ(w_P) = P⊗α_P sind gleich, = α.
   - Nach id ⊗ ℰ steht Σ P⊗P⊗α_P = 0.
   - Die sieben P⊗P haben über jedem Körper nur die eine Relation „alle sieben“. Das sieht man koordinatenweise in M.
   - Ist α ≠ 0, so ist die Relation **voll**: alle sieben w_P ≠ 0.
   - Binarität wird nicht gebraucht.
2. Ist α ≠ 0 und A ⊗ ⟨α⟩ ⊆ U, so ist w_P = J(P) + k\* mit J: A → X linear und k\* ∈ K₂. Die sieben Rechten spannen also höchstens vier Dimensionen.
   - Wähle J₀ linear mit ℰ(J₀(P)) = P⊗α. Dann erfüllen k_P = w_P − J₀(P) ∈ K₂ die Gleichung Σ P⊗k_P = 0.
   - Deren Lösungsraum hat die Dimension 7 dim K₂ − 3 dim K₂ = 4 dim K₂. Die Einschränkungen affiner Karten A → K₂ füllen ihn aus (**[N]** für dim K₂ = 1, 2, 3: 2^{4 dim K₂} Lösungen, alle affin).
   - A ⊗ ⟨α⟩ ⊆ U gilt automatisch, wenn U = A ⊗ N ist (Satz K, Teil A oder C), denn P⊗α ∈ U erzwingt α ∈ N.
3. **Preis:** Hat das Bild von Rel_c → M die Dimension d, so gilt w_c ≤ β_c − 2d.
   - Die 7d Tensoren haben Bilder P⊗P⊗α^{(i)}, die 6d Dimensionen spannen. Ihre Rechten spannen höchstens 4d.
   - Ergänze 6d unabhängige davon durch reine Tensoren zu einer Basis von B_c. Jeder neue Tensor erhöht den Rechtsspann um höchstens eins.

Also

  **ρ_c ≤ ⌊(β_c − w_c)/2⌋ + ρ_c^K,  ρ_c^K = dim(Rel_c ∩ (A ⊗ K₂)).**

H5θ §2 ist der Fall d = 1, ρ_c^K = 0: „β_c − w_c ≥ 2“. Bei β_c = w_c ist ρ_c = 0 ohne weitere Annahme (GL-H4 1.6, Punktdirektheit).

### 3.6 Griesmer-Folgerung

**[Ü]** Die Griesmer-Schranke (Literatur): Ein binärer Code der Dimension b und des Mindestgewichts d hat die Länge ≥ g(b, d) = Σ_{j<b} ⌈d/2^j⌉.

**[H, N]** Mit dim C ≥ κ₀ − Δ und d = 9 ist κ₀ zulässig genau dann, wenn κ₀ ≤ Δ oder κ₀ ≥ g(κ₀ − Δ, 9). Die Werte sind g(b, 9) − b = 8, 12, 14, 15, 15, … für b = 1, 2, 3, 4, …. Also

| Δ | 0–7 | 8–11 | 12–13 | 14 | ≥ 15 |
|---|---|---|---|---|---|
| κ₀ höchstens | Δ | Δ + 1 | Δ + 2 | 17 | keine Schranke |

Ohne Rückgriff auf K5. Zum Vergleich mit Mindestgewicht 7 (H4 §6): Δ = 9 gibt dort 11, hier 10; ab Δ = 10 gibt d = 7 keine Schranke mehr (**[N]**, `fano_tafel.py` §4). Die Quellwerte H = 0, 1, 2 ⇒ κ₀ ≤ 11, 12, 14 (H5 §3.1) sind die Spalten Δ = 10, 11, 12.

**Bei den x.3-Profilen [Ü, H].**
- NOR §10 übernimmt dim V = 2m − 1, also β = 2m − 1 − π′.
- Mit w_Σ = m ist Δ = m − 1 − π′ + ρ.
- Die Zahl der aktiven Ω ist mindestens |Ω| − κ₀.

### 3.7 Kernrelationen und dim K₂

**[H]** Ist α = 0, so liegen alle w_P in K₂. Nach f₁ ≤ 1 (höchstens ein reiner Pfad über jeder Geraden ⟨k⟩) sind die nichtnullen w_P paarweise verschieden.
- Bei dim K₂ ≤ 2 gibt es höchstens drei, und Koeffizientenvergleich erzwingt gleiche Punkte. Also ρ_c^K = 0 (wie H5θ §2).
- **[N]** Bei dim K₂ = 1, 2: keine solche Relation (`fano_tafel.py` §5).
- **[N]** Bei dim K₂ = 3: 1 344 Relationen mit verschiedenen Werten. 1 176 davon halten zusätzlich innerhalb der Farbe die Schranken f_j ≤ 2j − 1 aus Lemma S ein. Ein Beispiel mit sechs Stellen (Punkt: k als Bitvektor): {2: 1, 3: 2, 4: 4, 5: 7, 6: 6, 7: 5}.
- **[H]** f₁ ≤ 1 und Lemma S allein schließen eine Kernrelation bei dim K₂ = 3 also nicht aus. Bei m = 15 braucht der Schritt „α₀ = 0 ist unmöglich“ eine weitere Eingabe.

---

## 4. Instanzen bei m = 13, 14, 15

**Gemeinsame Daten [Ü].**
- Bei 13.3, 14.3, 15.3 ist a = 4 (generische H-Dimension vier).
- k_H ≥ 12 − u (H5 §1). In den Tupellisten von TK §2.3 ist k_H = 12.
- dim V = 2m − 1 und |Ω| = m + 1 + s (NOR §10).
- (Bm) bei a = 4 heißt m − dim K₂ ≤ 14.
- „Reine Instanz“ heißt: Der Einzelschluss ist der allgemeine Satz mit eingesetzten Parametern. Fallspezifisch ist höchstens die Herleitung der Voraussetzung, etwa von (P2) aus den Paketformen.

### 4.1 m = 13

| Einzelschluss | Fundstelle | Satzteil | Parameter | Art | Bemerkung |
|---|---|---|---|---|---|
| θ = 1 ⇒ σ = 0, ℰ binär, k_H = 12 (π′ = 5) | PD §3.2 | K0′ + A + B, dann C | m = 13, a = 4, (P2) aus zwei Paketpunkten | reine Instanz | PD geht über X/K und „binäre Außenkoordinaten“; dasselbe wie A mit 3h ≤ 13 |
| dasselbe bei π′ = 4 mit siebter Y; π′ = 3, (0,0,1) | PD §4, §4.1 | K.4 | wie oben | reine Instanz | (P2) jeweils aus den Paketformen |
| Paketgerade verlassen, Fall h = 5 | PV §2 | A | 3h ≤ 13 − dim K₂ | **reine Instanz, kürzer** | A gibt h ≤ 4 sofort; PVs Umweg über „Ausgabeklasse höchstens eins“ und κ₀ ≤ 8 entfällt |
| Paketgerade verlassen, Fall h = 4 | PV §2 | B (σ = 0), dann ⟨2,2,9⟩ ≤ 30 | – | Instanz + fallspezifisch | der Widerspruch über Hopcroft–Kerr ist kein Teil von K |
| gemeinsamer Normalenpunkt ⇒ σ = 0 (θ = 2) | TZ §2 | K0 + A + B | (KN) | reine Instanz | TZ nimmt Nullkeil-Pakete außerhalb L ausdrücklich mit; das ist (KL) in der weiten Form |
| gemeinsamer Normalenpunkt bei k_H ≥ 11 | N3 §4 | A + B | k_H ≥ 3a − 2 = 10 | reine Instanz | – |
| Rangdefekt eins ausgeschlossen | N3 §4.1 | C | – | Instanz, **C ist stärker** (Kodimension ∈ 3ℤ) | – |
| Konstantenrang neun (Rang acht ausgeschlossen, dim M = 3) | P111 §2 | C | a = 3 | reine Instanz | 8 ∉ 3ℤ |
| κ₀-Schranken (π′ = 1 … 4) | PD, FM13 K5, κ₀-Tafeln | D | Δ = 12 − π′ + ρ | **keine bisherige Instanz** | D gäbe bei ρ = 0, w_Σ = 13 die Werte κ₀ ≤ 12, 11, 10, 9 für π′ = 1, 2, 3, 4 (§3.6). Das ist schwächer als die 13.3-Kette (κ₀ ≤ 8 bei π′ = 4, ≤ 9 bei π′ = 3). Offen: w_Σ = 13 ist bei 13 nicht allgemein hergeleitet. dim K₂ = 1, also ρ^K = 0. |

### 4.2 m = 14

| Einzelschluss | Fundstelle | Satzteil | Parameter | Art | Bemerkung |
|---|---|---|---|---|---|
| h = 5, 6 ausgeschlossen, alle aktiven Ω in L | H4 §4 | A | 3h = 14 − dim K₂ ≤ 14 | reine Instanz | mit A sogar h = 4 und dim K₂ = 2 |
| äußere reine Rechten spannen X | H4 §2 (Innenfall) | A, Außenspann | – | reine Instanz | H4 behauptet das auch bei aktiven Ω außerhalb L; das deckt A nicht ab und ist hier nicht geprüft |
| h = 4 ⇒ ℰ binär, σ = 0 | H4 §1 | A + B | – | reine Instanz | Q1 ist B |
| θ = 1 erzwingt binäres ℰ vom Rang 12 | H5 §2 | K.4 | (P2): u = 0 durch P ≠ Q, u = 1 durch die Zusatz-Ω | reine Instanz | „jeder aktive Defekt hat zwei Paritätseinsen“ ist entbehrlich (K0) |
| Rang 11 bei u = 1 ausgeschlossen | H5 §2 (Übertrag N3 §4.1) | C | – | reine Instanz | im Zweig σ ≠ 0 gibt schon A k_H ∈ 3ℤ |
| θ = 2, 3: gemeinsamer Normalenpunkt ⇒ Keilnull | H5 §5, §6 | K0 + A + B | (KN) | reine Instanz | die Register danach sind fallspezifisch |
| Mindestgewicht 7, κ₀ ≤ 11 bei β = w | H4 §6 | D + Griesmer | Δ = 9 (β = 23, ρ = 0) | Instanz, **D schärfer**: κ₀ ≤ 10 | mindestens sieben statt sechs aktive Ω (\|Ω\| = 17) |
| Satz D | H5 §3 | D | – | ist der Satz | f₁ ist entbehrlich (§3.3 Schritt 0) |
| dim C ≥ κ₀ − (10 + H); H = 0, 1, 2 ⇒ 11, 12, 14 | H5 §3.1 | D, §3.4, §3.6 | Δ = 10 + ρ | reine Instanz | – |
| β_c − w_c ≥ 2 bei voller reiner Relation; κ₀ ≤ 11 ohne K5 | H5θ §2 | Lemma P, §3.6 | d = 1, ρ^K = 0 (dim K₂ = 2) | reine Instanz | – |
| K5 entbehrlich (Q3) | GL-H4 1.6 | §3.6 | Δ = 9 | reine Instanz | – |
| H6: κ₀ ≤ 12 bzw. 14 | GL-H4 V3 | D | Δ = 11, 12 | Instanz | für das in kappa §3 nötige κ₀ ≤ 11 nicht genug [Ü] |

### 4.3 m = 15

| Werkzeug | Bei 15 erfüllt? | Folge |
|---|---|---|
| Teil A | ja, sofern (KL) gilt | 3h = 15 − dim K₂, also h ∈ {4, 5} |
| (Bm) für K.4 | **nicht erfüllt** ohne K₂ ≠ 0: 15 − dim K₂ ≤ 14 heißt dim K₂ ≥ 1 | Der Ausschluss von σ ≠ 0 bei θ = 1 bleibt im Fall K₂ = 0, h = 5 offen (§2.5, Beispiel μ, zμ). |
| (P2) bei 15.3 | nicht hergeleitet; zu 15.3 mit θ ≥ 1 gibt es keine Prosa (TK T9) | – |
| Teil B, C | ja, wenn ℰ binär ist | Im Zweig σ = 0 gibt C k_H ∈ 3ℤ, mit k_H ≥ 10 also k_H = 12. Binarität bei σ = 0 liefern die Quellen über die Skalarerweiterung von H (PD §3.2, TZ §2, übernommen, ohne m). Dann dim K₂ = 3, passend zu „ker ℰ ≥ 3“ (TK §4.3). |
| Satz D | ja: (K4) ohne m [Ü]; f₁ wird nicht gebraucht (bei 15 ohnehin direkt aus Lemma S, TK T9) | Mindestgewicht ≥ 9 |
| Dimension, w_Σ = 15 | nicht hergeleitet (bei 14 in H5 §1 über Lemma S und eine Rechnung bei Breite eins) | Δ = 14 − π′ + ρ mit w_Σ = 15, sonst größer |
| ρ^K = 0 | **nicht erfüllt**: dim K₂ = 3, Kernrelationen sind mit f₁ und f_j ≤ 2j − 1 verträglich (§3.7) | ρ_c ≤ ⌊(β_c − w_c)/2⌋ + ρ_c^K, ohne Schranke für ρ_c^K aus den vorhandenen Eingängen |
| Griesmer | ja | bei π′ = 3, ρ = 0: Δ = 11, κ₀ ≤ 12; bei π′ = 1: Δ = 13, κ₀ ≤ 15 |
| Satz C (KA §2.4) | nicht Gegenstand; an dim K = 2 gebunden [Ü] | – |

**[H]** Bei 15 tragen also Satz D (Gewicht) und Satz K Teil A unverändert. Die Folgerung K.4 und die Dimensionsschranke von D brauchen je eine neue Eingabe:
- K₂ ≠ 0 im Zweig σ ≠ 0;
- eine Schranke für Kernrelationen bei dim K₂ = 3;
- w_Σ = 15.

---

## 5. Nachrechnung

**[N]** Ordner `erkundung/moonshots/claude/opus-satz-k-d-allgemein/`:
- `run.sh` (POSIX sh) ruft `fano_tafel.py` und `satz_k_proben.py` mit `python3 -I` auf und vergleicht die Ausgabe mit `referenz.txt`.
- Nur Standardbibliothek, kein pip, `PIP_TARGET` wird gelöscht.
- Lauf: rund 20 s auf einem Kern, Rückgabecode 0.
- Den Code habe ich selbst geschrieben. Dots `relation.py` habe ich weder gelesen noch benutzt.

### 5.1 Fano-Tafel (`fano_tafel.py` §2)

Linien lexikographisch ab 0 nummeriert wie bei H5: 0 = {1,2,3}, 1 = {1,4,5}, 2 = {1,6,7}, 3 = {2,4,6}, 4 = {2,5,7}, 5 = {3,4,7}, 6 = {3,5,6}. Klassen unter allen 168 Elementen von GL₃(F₂), Vertreter lexikographisch minimal. Klassen je Größe: 1, 2, 4, 7, 11, 19, 29, 44 (zusammen 117). „sortiert“ zählt Orientierungen, die bei gleichen Linien nicht fallen, „geordnet“ alle.

Vergleich mit H5 §3 (Spalten der Quelle: Orientierungen ohne Einzelgruppe, größter Kreuzrang):

| n | Multimenge | sortiert | geordnet | größter Kreuzrang | Quelle |
|---:|---|---:|---:|---:|---|
| 6 | 012345 | 0 | 0 | – | 0, – |
| 7 | 0012345 | 6 | 12 | 6 | 6, 6 |
| 7 | 0123456 | 0 | 0 | – | 0, – |
| 8 | 00012345 | 12 | 36 | 7 | 12, 7 |
| 8 | 00112345 | 12 | 24 | 7 | 12, 7 |
| 8 | 00113456 | 474 | 960 | 7 | 474, 7 |
| 8 | 00123456 | 0 | 0 | – | 0, – |

Alle Werte stimmen. Sie decken sich auch mit FA10 §5 (6, 12, 474, 12 bestehen (G)), wo der Ausschluss über Fables (S) statt über (K4) läuft.

Darüber hinaus hat jede der 51 Klassen mit einer Orientierung ohne Einzelgruppe den größten Kreuzrang n − 1 oder weniger, auch die 47 Klassen mit weniger als sechs Geraden (volle Liste in `referenz.txt`).

### 5.2 Gegenproben (`fano_tafel.py` §3)

- **(a) Verfälscht, ohne Gruppengleichungen:** In allen 51 zulässigen Klassen erreicht eine Orientierung den Kreuzrang n. Der Ausschluss scheitert also, wie verlangt. Zeuge für 0012345: Orientierungen (0, 2, 0, 4, 0, 4, 5), Rang sieben. Das Programm verlangt dieses Scheitern ausdrücklich, sonst endet es mit Fehler.
- **(b) Gruppengleichungen behalten, Einzelgruppen erlaubt (also (G) und f₁ weggelassen):** bis Gewicht 6, 273 042 sortierte Orientierungen, keine mit Rang n. Das passt zu Schritt 0: Eine Einzelgruppe setzt formal ein ρ = 0, und dann liegt der Kreuztensor schon im Endpunktspann.

### 5.3 Satz K (`satz_k_proben.py`)

- §1: Σ 1/λ_c = 0 über GF(256); F₂-Unabhängigkeit der λ_c.
- §2: Labelidentität Z = ε₀ g(t₁) über GF(16), alle Formen.
- §3: Teil C an allen binären ℰ kleiner Größe, an Stichproben (fester Startwert) und an drei surjektiven ℰ mit a = 2. Dazu Kodimension eins und zwei als Negativkontrolle.

Was nicht nachgerechnet ist: Teil A als Ganzes an einem Modell mit echten Labels. Die Herleitung in §2.3 ist kurz und vollständig linear-algebraisch. Die beiden Schlüsselstellen (K1 für ausgerichtete Produkte, K2 für die Labels) sind einzeln geprüft: K1 über Teil C, K2 über §2.

---

## 6. Stellen, an denen eine Quelle nicht trägt oder mehr annimmt als nötig

**[H]** Ich habe keinen falschen Schluss in den gelesenen Abschnitten gefunden. Diese Stellen sind zu vermerken:

1. **H5θ §2, „Für α₀ = 0 ist eine reine Punktrelation ohnehin unmöglich“** (und H5 §3.1, Nullrelationsschluss): trägt nur bei dim K₂ ≤ 2, also bei 13 und 14. Bei 15 mit dim K₂ = 3 trägt der Schritt nicht (§3.7, Beispiel mit sechs Stellen).
2. **H5 §2, Binarität:** Der Schluss h = 4 aus 3h ≤ 14 braucht m ≤ 14 (§2.5). Bei 15 gilt er nicht ohne K₂ ≠ 0. H5 §2 selbst ist auf 14 beschränkt und dort richtig. KA §2.4 („bei 15 gäbe er h ≤ 5“) sagt das schon.
3. **H5 §3 und H4 §6, Eingang f₁ ≤ 1 bei Satz D:** entbehrlich. (K4) allein gibt nichtnullige Rechte (§3.3 Schritt 0).
4. **H5 §2, „Ein einfach realisierter aktiver Defekt hat genau zwei Paritätseinsen“:** für die Binarität entbehrlich. Aktive Produkte mit lauter Paritätsnullen sind ausgerichtet und fallen unter Lemma K1 (§2.1, K0).
5. **GL-H4 Q2 (i), Basiszusammensetzung:** entbehrlich (§2.4).
6. **N3 §4.1, Kodimension eins:** trägt. Teil C gibt mehr: Jede Kodimension ist durch drei teilbar.
7. **PV §2, Fall h = 5:** Der Schluss trägt, ist aber durch Teil A überholt. A braucht dafür weder κ₀ ≤ 8 noch die Zerlegung nach den γ_i.
8. **H4 §2, „äußere reine Rechten spannen X sogar wenn aktive Ω außerhalb L vorkommen“:** Das deckt Teil A nicht ab. A beweist den Außenspann nur unter (KL). Den Außenfall habe ich nicht geprüft; er ist nicht Gegenstand des Auftrags.
9. **H5θ §2, „Der Kern dieser linearen Gleichung hat Dimension 14 − 6 = 8“:** Die Zahl stimmt. Allgemein ist sie 4 dim K₂ (7 dim K₂ − 3 dim K₂), nicht m − 6. Bei dim K₂ = 2 fällt beides zusammen.

---

## 7. Zur Formalisierung

**[V]** Vermutungen zum Lean-Aufwand, nicht belegt:
- Teil A ist eine Fallunterscheidung über fünf Rang-eins-Formen, die Kontraktionsformel und zwei lineare Abschlüsse. Die Basiszusammensetzung entfällt. Das sollte kürzer sein als eine Formalisierung entlang H4 §4.
- Teil C folgt aus A ohne neue Rechnung.
- Für Satz D genügen nach §3.3 der Schritt 0 und der Formaltest über die 117 Klassen. Die geometrischen Schritte 1 und 2 sind für Gewicht ≤ 8 entbehrlich. Ob die GL₃-Reduktion oder die Schritte 1 und 2 in Lean billiger sind, habe ich nicht geschätzt.

---

## 8. Gelesen, Offenlegung, Verbrauch

- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, die Gliederung von `PROTOKOLL.md`, Kopf von `STATUS.md`, Ende von `LOG.md`;
  - KA ganz;
  - H4 §§1, 2, 4–7; GL-H4 Kopf, 1.5, 1.6, Teil 2;
  - H5 §§1–5; H5θ §§1–4.2;
  - PD §§1, 3, 4; PV §2; TZ §2; N3 §4; P111 Kopf und §1;
  - FM13 §6.1; FA10 §5; NOR §1, §10; TK §2.2–2.3 und Stellen zu 15.3;
  - die Dateinamen in `versuche/`: kein Eintrag zu K oder D.
- **Offenlegung:** Das Projektgedächtnis enthielt nichts zu diesem Auftrag. Ich habe nichts hineingeschrieben.
- **Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit unter einer Minute je Lauf.
