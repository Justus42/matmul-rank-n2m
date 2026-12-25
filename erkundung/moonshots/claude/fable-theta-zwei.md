Außerhalb der Stufen, ungeprüft, kein Status.

# θ ≥ 2 bei ⟨3,2,14⟩ über F₂: Gradform, Normalensatz, Keilpunkt und das Maximalmodell

- **Auftrag:** `erkundung/moonshots/auftrag-fable-theta-zwei.md` (fable-theta-zwei).
- **Autor:** Claude Code, eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Lesestand:** `main` bei `be55542277203e91c1c8edfd4057ab6f5998a803` (Merge von #2097).
- **Gegenstand:** die θ ≥ 2-Zweige von Profil 14.3 (H4 außen, H5 bei θ = 2, 3, H6 bei θ ≥ 2) und Opus' Hängestelle aus `opus-theta-zwei-allgemein.md` §6.

**Ergebnis in einem Satz.** Kein θ ≥ 2-Zweig ist ausgeschlossen. Ich zeige, woran es hängt: Die Brent-Bedingung (R1) zusammen mit der universellen Lage, a = 4, k_H = 12, K₂ = 0 und m = 14 lässt ein nichtbinäres ℰ zu, sobald man die Länge des Verfahrens freigibt. Das belegt ein ausgerechnetes Modell (Satz M). Ein Ausschluss muss also die Länge 69 selbst benutzen, das heißt dim V = 27 oder die Induktionsannahme. Dazu liefere ich vier neue Werkzeuge ohne m (Sätze G, N, E, Lemma S1) und eines, das dim V sieht (Satz P).

**Kennzeichnung.** Eine Marke am Anfang eines Absatzes, einer Liste oder einer Tafel gilt für das Ganze, bis eine andere kommt.
- **[H] hergeleitet:** in diesem Text von Hand hergeleitet.
- **[Ü] übernommen:** steht so in der genannten Quelle, hier nicht neu abgesichert.
- **[N] nachgerechnet:** mit dem Ordner `fable-theta-zwei/` (eigener Code, §9).
- **[V] vermutet:** nicht belegt.

Kurznamen der Quellen (Pfade unter `erkundung/`):
- TZ = `moonshots/claude/opus-theta-zwei-allgemein.md` (Lemma KV, Sätze KM und Q);
- SK = `moonshots/claude/opus-satz-k-d-allgemein.md` (Satz K, Satz D);
- H4 = `char2-allgemein/chatgpt-14-3-h4.md`; H5 = `char2-allgemein/chatgpt-14-3-h5.md`; H6 = `char2-allgemein/chatgpt-14-3-h6.md`;
- VH = `moonshots/claude/opus-vh-ersparnis-eins.md` (Zeuge `zeuge-verdreht.json`);
- KA = `moonshots/claude/opus-kartierung-allgemein.md`.

---

## 0. Ergebnis in Kürze

| Nr. | Aussage | Marke | Abschnitt |
|---|---|---|---|
| 1 | **Satz G (Gradform).** Die polynomialen Lösungen bilden einen freien graduierten Modul mit Graden d₁, …, d_a. Mit N = ⊕ F₂[s,t]_{d_i} gilt U ⊆ A ⊗ N. Jedes Ω hat die Normalform ℰ(x) = p ⊗ ν + t·Ñ, ℰ(y) = q ⊗ ν + s·Ñ mit ν ∈ N und Ñ einen Grad tiefer. Bei Graden ≤ 1 ist alles binär: N = N₀ ⊕ N₁ ⊗ ⟨s,t⟩. | H, N; Freiheit Ü | 2 |
| 2 | **Satz N (Normalensatz ohne Binarität).** a ∧ ℰ(x) = Σ_{b ∈ Ω} γ_b (p_b ∧ q_b) ⊗ ν_b. Also spannen die Normalen der Ω den Raum A ∧ U, und es gilt \|Ω\| ≥ dim(A ∧ U) = 3h_bin − dim Z(U). | H, N | 3 |
| 3 | **Satz E (Äquivarianz).** U = A ⊗ M_bin gilt genau dann, wenn U unter End(A) stabil ist, und genau dann, wenn alle Defekte Δ_f in U liegen. Gilt es, so ist ℰ bei m ≤ 14 binär. Es gilt für jeden Spann, der ein Verfahren mit binärem ℰ enthält. | H; am Zeugen N | 4 |
| 4 | **Lemma S1 (Keilpunkt).** Für einen Erzeuger vom Grad eins sind alle Keilwerte st(s+t) mal ein binärer Bivektor. Bei θ ≤ 2 liegen sie in a₀ ∧ A für einen binären Punkt a₀. Bei r_σ = 1 ist a₀ eindeutig, jede nicht ausgerichtete Komponente liegt auf einer Geraden durch a₀, und der Keilvektor ist a₀ oder liegt auf der Geraden des Produkts. | H, N | 5 |
| 5 | **Satz P (Normalenpreis mit Keilpunkt).** 2m − 1 + θ − Σκ_c ≥ dim(U + a₀ ⊗ N₁J\*) + dim(A ∧ U) − ω_L − 2n₁. Im Typ (3,1) bei m = 14 bleibt Schlupf eins. Am Zeugen gilt Gleichheit. | H; Gleichheit N | 6 |
| 6 | **Satz M (Maximalmodell).** Für den Typ (3,1) ist jede der 32 256 Hyperebenen U_η ⊂ A ⊗ F₂⁵ mit nichtnulligem N₁-Teil selbstverträglich: Die normalförmigen Produkte in U_η spannen einen Raum, der τ(A ⊗ U_η) enthält. Dessen H_v hat genau drei Erzeuger vom Grad null und einen vom Grad eins. Dasselbe gilt für 31 296 Hyperebenen, wenn man zusätzlich den Keilpunkt vorschreibt. | N (vollständig über alle 32 767 η) | 7 |
| 7 | **Folgerung.** (R1), die Ausrichtungsgleichungen, a = 4, k_H = 12, K₂ = 0, m = 14 und die Keilpunkt-Starrheit schließen ein nichtbinäres ℰ nicht aus. Jeder Schluss, der nur diese Eingänge benutzt, ist wirkungslos. Dazu gehören Satz KM, Satz Q, der Z\*-Rangtest und jede Kontraktion der Brent-Gleichungen. | H aus 6 | 7.4 |
| 8 | **Anwendung.** H4 außen, H5 bei θ = 2, 3 und H6 bei θ ≥ 2: nicht ausgeschlossen. Neu sind je Zweig der Normalenfilter aus Satz N und im Fall r_σ = 1 der Keilpunkt. | H | 8 |

---

## 1. Rahmen

**[Ü]** (SK §1, TZ §1.) A = F₂³, X = F₂^m, E = A ⊗ X. Ein Produkt ist b = (p, q) ⊗ (x, y) mit den vier Blöcken p⊗x, p⊗y, q⊗x, q⊗y. R wird von der Produktmenge 𝔅 erzeugt, und **(R1)** sagt τ(E) ⊆ R. Für e ∈ E sei γ(e) ∈ F₂^𝔅 ein Koeffizientenvektor mit τ(e) = Σ_b γ_b(e) b. Blockweise heißt das

  Σ γ_b p_b ⊗ x_b = 0, Σ γ_b q_b ⊗ y_b = 0, Σ γ_b p_b ⊗ y_b = Σ γ_b q_b ⊗ x_b = e. **(BR)**

Ω heißt p, q unabhängig; Y heißt p = q = P, (p, q) = (P, 0) oder (0, P). F = F₂(z), H_v, M = H_v\*, a = dim_F M, ℰ, U = ℰ(X), K₂, k_H, M_f = (f ⊗ id)(U), Keilwerte W_c(b), (KW) mit dem Labelraum T der Dimension θ, M_σ und r_σ wie in TZ §1 und §3.

**[H]** Ich schreibe M_bin = Σ_f M_f für den binären Spann aller Koordinaten und h_bin = dim₂ M_bin. Als F₂-Räume ist A_F ⊗_F M = A ⊗_{F₂} M, also U ⊆ A ⊗ M_bin.

**[H]** Die Bedingung an φ ∈ H_v lautet Σ_c λ_c ℓ_c ∧ φ(ρ_c) = (p + zq) ∧ φ(x + zy) = 0. In der universellen Lage gibt es also zu jedem Produkt genau ein ν_b mit

  ℰ(x_b) + z ℰ(y_b) = (p_b + z q_b) ⊗ ν_b. **(✱)**

Ich rechne homogen mit (s, t) statt (1, z). Die drei Farben sind die Punkte (1:0), (0:1), (1:1). Es ist κ = (t, s, s+t) mit κ₀ + κ₁ + κ₂ = 0 und λ_c κ_c = st(s+t).

**[Ü]** Zahlen von 14.3: a = 4, k_H ≥ 12 − u, dim V = 27, \|Ω\| = 17 bei H4, 17 + u bei H5, 16 bis 19 bei H6 (H4 §1, H5 §1, H6 §1).

---

## 2. Satz G: Gradform

### 2.1 Der graduierte Lösungsmodul

**[H]** Für d ≥ 0 sei H_d der F₂-Raum der Formen φ = Σ_{i+j=d} sⁱtʲ α_{ij} mit binären α_{ij}: X → A und (sp + tq) ∧ φ(sx + ty) = 0 für jedes Produkt. Koeffizientenweise ist das ein lineares System über F₂. ⊕_d H_d ist ein graduierter F₂[s,t]-Modul. Er ist gesättigt: Ist l·φ ∈ H_{d+e} für eine Form l ≠ 0, so ist φ ∈ H_d, denn die Bedingung ist linear über dem Integritätsring F₂[s,t].

**[Ü]** (Standard; Forney 1975 für eine Variable, für zwei Variablen: ein reflexiver graduierter Modul über F₂[s,t] ist frei.) ⊕_d H_d ist frei vom Rang a mit homogenen Erzeugern φ₁, …, φ_a der Grade d₁ ≤ … ≤ d_a, und dim H_d = Σ_i max(0, d − d_i + 1).

**[Ü]** (TZ Folgerung Q.1.) Genau a − r_σ Erzeuger haben den Grad null. ℰ ist genau dann binär, wenn alle d_i = 0 sind.

**[H]** Setze N^{(k)} = ⊕_i F₂[s,t]_{d_i + k}, N = N^{(0)} und D = Σ d_i. Dann ist dim₂ N = a + D, und in der Erzeugerbasis ist ℰ(x) = (φ_i(x))_i ∈ A ⊗ N. Also

  **M_bin ⊆ N, U ⊆ A ⊗ N, h_f ≤ h_bin ≤ a + D.**

Ist F·M_bin = M (zum Beispiel bei k_H ≥ 3a − 2), so gilt: ℰ nichtbinär ⟺ h_bin ≥ a + 1. Denn bei h_bin = a ist M_bin eine F₂-Form von M.

### 2.2 Normalform eines Produkts

**Satz G2 [H].** Sei b ein Ω. Dann gibt es eindeutige ν_b ∈ N und Ñ_b ∈ A ⊗ N^{(−1)} mit

  ℰ(x) = p ⊗ ν_b + t·Ñ_b,  ℰ(y) = q ⊗ ν_b + s·Ñ_b,  ℰ(x+y) = (p+q) ⊗ ν_b + (s+t)·Ñ_b.

Die Keilwerte sind W_c(b) = st(s+t) · ℓ_c ∧ Ñ_b. Für ein Y am Punkt P liegt s ℰ(x) + t ℰ(y) in P ⊗ N^{(1)}.

*Herleitung.*
- Nach (✱) ist s ℰ(x) + t ℰ(y) = (sp + tq) ⊗ ν mit einem rationalen ν. Mit f(p) = 1, f(q) = 0 folgt s·ν = s·fℰ(x) + t·fℰ(y), also hat ν höchstens einen Pol bei s = 0. Mit g(p) = 0, g(q) = 1 folgt ebenso höchstens ein Pol bei t = 0. Also ist ν polynomial vom Grad der Koordinate, ν ∈ N.
- Aus s(ℰ(x) + p⊗ν) = t(ℰ(y) + q⊗ν) folgt, dass t den Vektor ℰ(x) + p⊗ν teilt. Setze Ñ = (ℰ(x) + p⊗ν)/t. Dann ist ℰ(y) + q⊗ν = s·Ñ.
- Keile: λ₀ p ∧ ℰ(x) = s(s+t)·t·p ∧ Ñ, und ebenso für die beiden anderen Farben.
- Y: sp + tq ist dort l·P mit l ∈ {s, t, s+t}. ∎

**[H]** Das ist Lemma KV aus TZ mit N_b = st(s+t)·Ñ_b. Neu ist die Gradaussage: ν_b und Ñ_b sind Schnitte, Ñ_b einen Grad tiefer. Komponenten vom Grad null haben Ñ = 0. Dort ist das Produkt ausgerichtet (Satz Q).

### 2.3 Grade höchstens eins: alles ist binär

**[H]** Haben alle Erzeuger Grad ≤ 1, n₀ vom Grad null und n₁ vom Grad eins, so ist

  N = N₀ ⊕ N₁ ⊗ J\*,  J\* = ⟨s, t⟩,  dim N₀ = n₀, dim N₁ = n₁, h = dim N = n₀ + 2n₁,

und Ñ_b ∈ A ⊗ N₁ ist binär. Ich nenne (n₀, n₁) den **Typ**. Ein Erzeuger φ = sα + tβ gibt die Koordinaten α (bei s) und β (bei t). Die Normalformen lauten dann vollständig:

- Ω: x = p ⊗ ν + Ñ ⊗ t, y = q ⊗ ν + Ñ ⊗ s mit ν ∈ N, Ñ ∈ A ⊗ N₁.
- Y an P (alle drei Formen): x = P ⊗ ν_x + m ⊗ t, y = P ⊗ ν_y + m ⊗ s mit ν_x, ν_y ∈ N, m ∈ A ⊗ N₁.

**[N]** Für die Typen (0,1), (1,1), (3,1), (2,2), (0,4) und alle 63 Lagen (p, q) ≠ (0, 0) ist die Parameterfamilie genau der Lösungsraum der Ausrichtungsgleichungen (`pruefung.py` §1). **Gegenprobe:** Mit vertauschtem Keilanteil (Ñ ⊗ s bei x, Ñ ⊗ t bei y) verletzt die Familie die Gleichungen; das wird in allen fünf Typen erkannt.

**[H]** Damit ist ein nichtbinärer Zweig vom Grad ≤ 1 ein **binäres** Problem: X/K₂ liegt als Teilraum U in A ⊗ F₂^h mit h = a + n₁ > a, und jedes Produkt hat eine der beiden Formen. Bei a = 4 und m = 14 ist U echt kleiner als A ⊗ N, weil 3h ≥ 15 > 14 ist. Opus' Grad-eins-Tripel (TZ §4) sind der Fall n₁ = 1 mit α₀ = α, α₁ = β, α₂ = α + β.

---

## 3. Satz N: Normalensatz ohne Binarität

**Satz N [H].** In der universellen Lage gilt für alle a ∈ A, x ∈ X mit γ = γ(a ⊗ x):

  **a ∧ ℰ(x) = Σ_{b ∈ Ω} γ_b · (p_b ∧ q_b) ⊗ ν_b.**

Die Y-Produkte tragen nichts bei. Folglich ist A ∧ U der F₂-Spann der **Normalen** (p_b ∧ q_b) ⊗ ν_b, b ∈ Ω, und \|Ω\| ≥ dim₂(A ∧ U).

*Herleitung.* Setze Λ_b = s ℰ(x_b) + t ℰ(y_b). Aus (BR) folgt nach id ⊗ ℰ und Keil: Σ γ_b p_b ∧ Λ_b = t · a ∧ ℰ(x), denn der Block (p, x) summiert zu null und der Block (p, y) zu a ⊗ ℰ(x). Für ein Ω ist p ∧ Λ_b = p ∧ (sp + tq) ⊗ ν_b = t (p ∧ q) ⊗ ν_b. Für ein Y an P ist Λ_b ∈ P ⊗ N^{(1)} und p ∈ {0, P}, also p ∧ Λ_b = 0. Division durch t gibt die Formel. ∎

**[H]** Der Satz braucht weder Binarität noch Grade; über F gilt er mit ν_b ∈ M. Im binären Fall ist er der bekannte Normalenspann (KA N). Neu ist, dass ν_b auch im nichtbinären Fall in dem binären Raum N liegt und dass die Zählung dann gegen 3h_bin statt gegen 3a läuft.

**Folgerung N.1 (Dimension) [H].** Sei Z(U) = {ζ ∈ Hom(M_bin, A) : (id ⊗ ζ)(u) ∈ A ⊗ A ist symmetrisch für alle u ∈ U}. Dann ist

  dim(A ∧ U) = 3h_bin − dim Z(U),  und für jeden Punkt a ist (A ∧ U)(a) = Σ_{f(a)=0} M_f.

*Herleitung.* Λ²A ⊗ M_bin ist dual zu A ⊗ M_bin\* = Hom(M_bin, A). Für ζ und u = Σ b_j ⊗ n_j ist ζ(a ∧ u) = det(a, Σ_j ζ(n_j) ∧ b_j). Das verschwindet für alle a genau dann, wenn Σ_j ζ(n_j) ∧ b_j = 0 ist, also (id ⊗ ζ)(u) symmetrisch. Die Auswertung an a rechnet man in einer Basis mit a = a₁ nach: (a_j ∧ u)(a₁) ist die Koordinate f_i(u) mit {i} = {2,3} ∖ {j}. ∎

**Folgerung N.2 (Normalenfilter) [H].** In jedem nichtbinären Zweig mit F·M_bin = M gilt

  **\|Ω\| ≥ 3h_bin − dim Z(U),  h_bin ≥ a + 1.**

- Für eine Hyperebene U ⊂ A ⊗ N ist Z(U) = 0, denn der Kern von ∧ ∘ (id ⊗ ζ) hat Kodimension ≥ 2. Im Typ (3,1) mit K₂ = 0 sind also 15 der Normalen unabhängig. Bei \|Ω\| = 17 ist das kein Widerspruch.
- Bei h_bin = 6 und \|Ω\| = 17 muss Z(U) ≠ 0 sein: Es gibt ζ ≠ 0 mit (id ⊗ ζ) ∘ ℰ symmetrisch. Bei h_bin = 7 braucht man dim Z(U) ≥ 4, bei h_bin = 8 mindestens 7.

**[N]** An vier vorhandenen Verfahren (Zeuge aus VH mit Graden (0, 1, 1); 84er und 79er aus `steigung-fuenf/pappus/`; Hopcroft–Kerr 35) hat jedes Produkt die Normalform, die Normalen der Ω spannen A ∧ U, und dim(A ∧ U) = 3h − dim Z(U) (`pruefung.py` §4).

---

## 4. Satz E: wann U = A ⊗ M_bin ist

**Satz E [H].** Gleichwertig sind:
1. U = A ⊗ M_bin;
2. (g ⊗ id)(U) ⊆ U für jedes g ∈ End(A);
3. i_f(A ∧ U) ⊆ U für jedes binäre f, das heißt nach Satz KM: Jeder Defekt Δ_f liegt in U;
4. zu jedem g ∈ End(A) gibt es ĝ ∈ End(X/K₂) mit φ ∘ ĝ = g ∘ φ für alle φ ∈ H_v.

*Herleitung.* 1 ⇒ 2 ist klar. 2 ⇒ 1: U ist ein End(A)-Untermodul von A ⊗ M_bin, also U = A ⊗ M′, und M′ enthält jedes M_f. 2 ⇔ 3: Für g = a ⊗ f ist (g ⊗ id)(u) = a ⊗ f(u) = i_f(a ∧ u) + f(a)·u. 2 ⇔ 4: ℰ ist auf X/K₂ injektiv. ∎

**Folgerung E.1 [H].** Gilt 1 und ist m − dim K₂ ≤ 3a + 2 und k_H ≥ 3a − 2, so ist h_bin = a, ℰ ist binär und alle Keilwerte sind null (SK Teil B). Bei 14.3 wäre das der ganze nichtbinäre Zweig.

**Folgerung E.2 [H].** Enthält R den Produktspann R′ eines Verfahrens mit binärem ℰ′, so gilt 1 für R. Denn H_v(R) ⊆ H_v(R′), also ist ℰ die Verkettung von ℰ′ mit einer F-linearen Abbildung M′ → M, und U ist das Bild von A ⊗ M′_bin (SK Teil C für R′).

**[N]** Der Zeuge aus VH (⟨3,2,17⟩, Länge 85) hat einen Erzeuger vom Grad null und zwei vom Grad eins, h_bin = 5 und U = A ⊗ N mit dim U = 15. Er fällt unter E.2, weil er aus dem 84er durch Spalten eines Produkts entsteht. Er ist deshalb kein Beleg dafür, dass 1 allgemein gilt.

**Warum 1 nicht aus (R1) folgt [H].** Rechnet man η(a ⊗ f ℰ(x)) für ein η ∈ U^⊥ einmal direkt und einmal über (BR) und die Normalformen, so kommt beide Male dasselbe heraus. Die Y-Produkte liefern genau den Term, der die Differenz ausgleicht. Lässt man die Y-Terme weg, so scheint η = 0 zu folgen; mit ihnen ist die Gleichung eine Identität. Opus fand dieselbe Tautologie bei den verdrehten Transportern (VH §8, Weg 2). Satz M zeigt, dass das kein Mangel der Rechnung ist: Aussage 1 folgt aus (R1) und der Ausrichtung nicht.

---

## 5. Lemma S1: der Keilpunkt

**Lemma S1 [H].** Sei φ = sα + tβ ein Element von H₁.
1. Für jedes Produkt und jede Farbe ist W_c(b)(φ) = st(s+t)·w_c(b) mit einem binären w_c(b) ∈ Λ²A. Bei einem Ω ist w_c(b) = ℓ_c ∧ ñ_b mit ñ_b = Ñ_b(φ) ∈ A, bei einem Y an P ist w_c(b) = P ∧ m_b oder null.
2. Unter (KW) spannen die w_c(b) einen binären Raum der Dimension ≤ θ. Ist θ ≤ 2, so gibt es einen binären Punkt a₀ mit w_c(b) ∈ a₀ ∧ A für alle b, c. Er ist eindeutig, wenn der Raum die Dimension zwei hat.
3. Dann gilt für jedes Ω: ñ_b ∈ ⟨a₀⟩, falls a₀ nicht auf der Geraden ⟨p, q⟩ liegt, und ñ_b ∈ ⟨p, q⟩ sonst. Für jedes Y an P gilt m_b ∈ ⟨P, a₀⟩, und m_b ist frei bei P = a₀. Jede Komponente mit w_c(b) ≠ 0 liegt an einem Punkt der Geraden durch a₀, die w_c(b) bestimmt.
4. Ist r_σ = 1 mit einem Erzeuger vom Grad eins, θ ≤ 2, m ≤ 14 und k_H ≥ 10, und ist ℰ nicht binär, so hat der Raum aus 2 die Dimension genau zwei.

*Herleitung.*
- *1.* Für Ω ist das Satz G2. Für Y folgt es aus der Normalform in §2.3: P ∧ α(x) = 0 und P ∧ β(x) = P ∧ m, entsprechend für y und x + y.
- *2.* Nach (KW) ist W_c(b) = σ(τ_c(t(b))) mit F₂-linearem σ auf T. Zweidimensionale Teilräume von Λ²A ≅ A\* sind genau die Räume a₀ ∧ A.
- *3.* p ∧ ñ ∈ a₀ ∧ A heißt a₀ ∧ p ∧ ñ = 0, also ñ ∈ ⟨a₀, p⟩ für p ≠ a₀. Dasselbe mit q. Der Schnitt ist ⟨a₀⟩ oder ⟨p, q⟩.
- *4.* Hätte der Raum Dimension ≤ 1, so wäre σ(T) ⊆ Λ²L ⊗ M für eine binäre Ebene L. Das ist (KN). Satz K gibt dann U = A ⊗ M_f, 3h ≤ 14 und Binarität (SK K0, Teil A, Teil B). ∎

**[N]** Die Aussage 3 ist für alle sieben a₀ und alle Lagen durch Aufzählen aller ñ und m bestätigt (`pruefung.py` §2). Am Zeugen ist der Koeffizientenraum der Keilwerte zweidimensional und der Keilpunkt eindeutig (§4 des Programms).

**[H]** Im Fall von Punkt 4 gibt es also zwei Sorten nicht ausgerichteter Ω:
- *Punkttyp:* Die Gerade des Ω meidet a₀, die drei linken Werte liegen auf den drei Geraden durch a₀, und ñ_b = a₀.
- *Geradentyp:* Das Ω liegt in einer Geraden durch a₀, zwei Farben tragen dasselbe Label, die dritte ist keilfrei, und ñ_b ist der linke Wert der keilfreien Farbe.

Das verschärft „δ_f(b) = 0 genau dann, wenn die Ebene von b in ker f liegt“ aus `versuche/V-TZ-theta-zwei-kopplung.md` (Ansatz 2): Für jedes f mit f(a₀) = 0 liegen die Defekte der Punkttyp-Ω in a₀ ⊗ J\*, also in einem festen zweidimensionalen Raum.

---

## 6. Satz P: Normalenpreis mit Keilpunkt

**Voraussetzungen.**
- Typ (n₀, n₁) mit Graden ≤ 1.
- (KP) Es gibt einen binären Punkt a₀, sodass jede Farbkomponente ℓ ⊗ ρ jedes Produkts ℰ(ρ) = ℓ ⊗ ν + Ñ′ ⊗ κ_c mit ℓ ∧ Ñ′ ∈ (a₀ ∧ A) ⊗ N₁ erfüllt. Bei n₁ = 1 und θ ≤ 2 gilt das nach Lemma S1.
- (X′) Die Rechten der Komponenten, die ausgerichtet sind oder nicht an a₀ liegen, spannen X. Das gilt, wenn die reinen Rechten X spannen (bei H5 und H6 hergeleitet; **[Ü]** H5 §1, H6 §1).

Bezeichnungen: U_c = (id ⊗ ℰ)(D_c) ⊆ A ⊗ A ⊗ N, 𝒰 = U₀ + U₁ + U₂, κ_c = dim(D_c ∩ A ⊗ K₂), 𝔗 = A ⊗ a₀ ⊗ N₁J\* (Dimension 6n₁), S = Spann der sieben P ⊗ P, ω_L = Zahl der Ω auf Geraden durch a₀ mit Ñ_b ∉ a₀ ⊗ N₁.

**Satz P [H].** Unter diesen Voraussetzungen gilt

  dim 𝒰 ≥ dim(U + a₀ ⊗ N₁J\*) + dim(A ∧ U) − ω_L − 2n₁ + dim(𝒰 ∩ 𝔗),

und wegen Σ_c dim D_c = dim V + θ:

  **dim V + θ − Σ_c κ_c ≥ dim(U + a₀ ⊗ N₁J\*) + dim(A ∧ U) − ω_L − 2n₁.**

*Herleitung.* Sei κ: A ⊗ A ⊗ N → Λ²A ⊗ N der Keil der beiden A-Faktoren, mit Kern S ⊗ N, und δ: S ⊗ N → A ⊗ N die Abbildung P ⊗ P ⊗ n ↦ P ⊗ n, mit Kern Alt ⊗ N ≅ Λ²A ⊗ N.
- κ(𝒰 + 𝔗) = (a₀ ∧ A) ⊗ N₁J\*, Dimension 4n₁. Denn κ(𝒰) liegt nach (KP) darin, und κ(𝔗) ist der ganze Raum.
- Für eine Komponente an ℓ ≠ a₀ ist Ñ′ ∈ ⟨ℓ, a₀⟩ ⊗ N₁, also ℰ(ρ) = ℓ ⊗ ν′ + a₀ ⊗ n″κ_c und ℓ ⊗ ℓ ⊗ ν′ ∈ 𝒰 + 𝔗. Mit a₀ ⊗ a₀ ⊗ N₁J\* ⊆ 𝔗 ∩ S ⊗ N und (X′) enthält δ((𝒰 + 𝔗) ∩ S ⊗ N) den Raum U + a₀ ⊗ N₁J\*.
- Für jedes Ω liegt p ⊗ ℰ(y) + q ⊗ ℰ(x) = (p⊗q + q⊗p) ⊗ ν_b + p ⊗ Ñ_b ⊗ s + q ⊗ Ñ_b ⊗ t in 𝒰. Ist Ñ_b ∈ a₀ ⊗ N₁, so liegt der Rest in 𝔗, also die Normale in (𝒰 + 𝔗) ∩ Alt ⊗ N. Nach Satz N spannen alle Normalen A ∧ U. Ohne die ω_L Ausnahmen bleiben mindestens dim(A ∧ U) − ω_L Dimensionen.
- Zusammen: dim(𝒰 + 𝔗) ≥ 4n₁ + dim(U + a₀ ⊗ N₁J\*) + dim(A ∧ U) − ω_L, und dim 𝒰 = dim(𝒰 + 𝔗) − 6n₁ + dim(𝒰 ∩ 𝔗). ∎

**[H]** Für n₁ = 0 ist das Σ u_c ≥ 6a, der Normalensatz A\* (KA N). Der Satz sieht dim V, also die Länge.

**Typ (3,1) bei 14.3 [H].** Mit K₂ = 0 ist U eine Hyperebene, κ_c = 0, dim(A ∧ U) = 15, und U + a₀ ⊗ J\* = A ⊗ N, sobald a₀ ⊗ J\* ⊄ U ist. Dann lautet der Satz 27 + θ ≥ 28 − ω_L. Bei θ = 2 bleibt Schlupf 1 + ω_L. Im Fall ω_L = 0 folgt daraus eine starke Strukturaussage:

  𝒰 + 𝔗 = S ⊗ N + 𝔗,  dim 𝒰 ∈ {28, 29},  dim(𝒰 ∩ 𝔗) ≤ 1.

Die drei Farbhüllen überlappen sich also in höchstens einer Dimension. Im binären Fall bei H4 sind es bis zu fünf.

**[N]** Am Zeugen gilt die Sättigung 𝒰 + 𝔗 = S ⊗ N + 𝔗 mit Dimension 38. **Gegenprobe:** Mit jedem der sechs falschen Keilpunkte scheitert sie (`pruefung.py` §4).

**[V]** In dieser fast direkten Lage könnte ein Punktpreis nach dem Muster von Satz B (KA B) greifen. Im binären Fall gibt Direktheit \|Ω\| ≤ 2 min_c u_c. Ich habe den Punktpreis für die getwistete Normalform nicht hergeleitet.

---

## 7. Satz M: das Maximalmodell

### 7.1 Definition

**[H]** Fixiere einen Typ (n₀, n₁) und N = N₀ ⊕ N₁ ⊗ J\*. Für einen Teilraum U ⊆ A ⊗ N sei R_max(U) der Spann aller Produkte (p, q) ⊗ (x, y) in Normalform (§2.3) mit x, y ∈ U. U heißt **selbstverträglich**, wenn τ(A ⊗ U) ⊆ R_max(U) ist.

- Jedes Verfahren vom Typ (n₀, n₁) hat nach Satz G2 seine Produkte in R_max(U) für U = ℰ(X). Mit (R1) ist U selbstverträglich.
- Die Summe zweier selbstverträglicher Teilräume ist selbstverträglich. In jedem Teilraum C gibt es daher einen größten selbstverträglichen Teilraum U_∞(C). Man erhält ihn durch Iteration von C ↦ {w ∈ C : τ(A ⊗ w) ⊆ R_max(C)}.
- Ist U selbstverträglich, so ist R_max(U) ein von Rang-eins-Produkten erzeugter Raum mit (R1) für X = U, also der Produktspann eines (langen) Verfahrens für ⟨3,2,dim U⟩.

**[H]** Für U = A ⊗ N ist mit ω_JJ = e₁⊗e₂ + e₂⊗e₁ und ω = e₁⊗t + e₂⊗s

  R_max(A ⊗ N) = S ⊗ (J⊗J) ⊗ N + (A⊗A) ⊗ (ω_JJ ⊗ N + J ⊗ ω ⊗ N₁),  dim = 24h + 3(n₀ + 4n₁).

Die Y-Produkte erzeugen S ⊗ J⊗J ⊗ N und (A⊗A) ⊗ J ⊗ ω ⊗ N₁. Die Ω liefern modulo dessen (p ⊗ q) ⊗ ω_JJ ⊗ ν.

**[N]** Die Dimension stimmt für die Typen (3,0), (3,1), (2,2), (1,3), (0,4): 81, 141, 174, 207, 240. **Gegenprobe:** Ohne Y-Produkte ist A ⊗ N nicht selbstverträglich (U_∞ hat Dimension 6 statt 15).

### 7.2 Typ (3,1), alle Hyperebenen

**Satz M [N].** Sei N = F₂³ ⊕ J\* (h = 5) und U_η = ker η für η ∈ (A ⊗ N)\* ∖ 0. Schreibe η = η₀ + η₁ mit η₁ dem Anteil auf A ⊗ J\*.
1. U_η ist genau dann selbstverträglich, wenn η₁ ≠ 0 ist. Das sind 32 256 der 32 767 Hyperebenen. Für η₁ = 0 hat U_∞ die Dimension 6, 9 oder 12.
2. Für selbstverträgliches U_η hat R_max(U_η) die Dimension 128 (10 584 Fälle) oder 129 (21 672 Fälle). H_v(R_max(U_η)) hat genau drei Erzeuger vom Grad null und einen vom Grad eins, keinen vom Grad zwei. Das ist an zwölf Hyperebenen geprüft, gleichmäßig aus der Liste der selbstverträglichen gezogen, nicht an allen.
3. **Verfeinert:** Schränkt man die Produkte zusätzlich auf den Keilpunkt a₀ ein (Lemma S1, Punkt 3), so bleiben 31 296 Hyperebenen selbstverträglich, darunter alle 24 576 mit η(a₀ ⊗ J\*) ≠ 0. R_max(U_η) hat dann die Dimension 126 oder 127. Auch dort hat H_v an zwölf geprüften Hyperebenen genau den Typ (3,1).

Vollständige Tafeln nach (Rang η, Rang η₀, Rang η₁) stehen in `referenz.txt`.

**[H]** Für η₁ ≠ 0 ist das Modell eine universelle Lage mit den Zahlen von 14.3:
- m = dim U_η = 14, K₂ = 0, a = 4 (Punkt 2).
- k_H = 12: Eine F-Relation zwischen den zwölf Koordinaten (ψ_j, α + zβ) auf U_η ⊗ F wäre ein F-Vielfaches von η. Der Vergleich der s- und t-Anteile gäbe z·η^s = η^t mit binären η^s, η^t, also η₁ = 0.
- h_bin = 5, ℰ ist nichtbinär und r_σ = 1. Es ist h_f = 5 für jedes f, außer wenn η = f ⊗ μ vom Rang eins ist; dann ist h_f = 4 für dieses eine f.
- Punkt 1 passt zu Satz Q: η₁ = 0 wäre eine Relation zwischen den binären ausgerichteten Koordinaten, und die verbietet Ū = A ⊗ M̄_bin.

### 7.3 Andere Kodimensionen und Typen (Stichproben)

**[N]** Zufällige Teilräume mit festem Startwert; Zahl der selbstverträglichen unter den gezogenen:

| Typ | dim U | Maximalmodell | verfeinert (gemeinsamer Keilpunkt) |
|---|---:|---:|---:|
| (3,1) | 13 | 135 von 150 | 129 von 150 |
| (3,1) | 12 | 117 von 150 | 2 von 150 |
| (2,2) | 14 | 38 von 40 | 21 von 40 |
| (2,2) | 13 | 37 von 40 | 0 von 40 |
| (2,2) | 12 | 4 von 40 | 0 von 40 |

Wo ein Teilraum selbstverträglich ist, hat H_v des Modells genau den Typ. Die Nullen in der rechten Spalte sind Stichproben, keine Ausschlüsse. **[V]** Sie deuten an, dass Typ (2,2) mit gemeinsamem Keilpunkt und K₂ ≠ 0 leer sein könnte und Typ (3,1) mit dim K₂ = 2 sehr eng ist. Eine vollständige Aufzählung der Teilräume der Kodimension ≥ 2 bis auf Symmetrie habe ich nicht gebaut.

### 7.4 Was daraus folgt

**[H]**
1. **Brent plus Ausrichtung entscheiden nichts.** Das Modell erfüllt (R1), die universelle Lage mit a = 4, k_H = 12, K₂ = 0 und m = 14, und in der verfeinerten Fassung die Keilpunkt-Starrheit. Jede Folgerung allein aus diesen Eingängen gilt im Modell. Dazu gehören Lemma KV, Satz KM mit der Punktform, Satz Q, die Rangtests „rank Z\* ≥ 3h − 14“ aus H4 §8 und H5 §5 in ihrer m-freien Form, Satz K Teil A, die Sätze G, N, E und Lemma S1. Keine davon kann U = A ⊗ M_bin erzwingen.
2. **Was dem Modell fehlt, ist die Länge.** R_max(U_η) hat Dimension 128 oder 129 statt 69, sein Pfadraum Dimension 86 oder 87 statt 27, und θ ist entsprechend groß. Ein Ausschluss muss einen Eingang benutzen, der dim R sieht:
   - die Labelstruktur mit dim V = 27 und kleinem θ (Satz P, die Klassen- und Schlüsselzählungen der Quellen);
   - \|Ω\| (Satz N.2);
   - (IH_14) über Lemma S, (K4), Satz D.
3. **Die Frage wird endlich und binär.** Für den Typ (3,1) lautet sie: Gibt es zu einer Hyperebene U_η ⊂ A ⊗ F₂⁵ mit η₁ ≠ 0 eine Menge von 69 Produkten in Normalform mit x, y ∈ U_η, deren Spann τ(A ⊗ U_η) enthält? Entsprechend für die anderen Typen und für K₂ ≠ 0. Das ist ein eingeschränktes Rangproblem für ⟨3,2,14⟩ über F₂.
4. **Opus' Hängestelle (TZ §6) ist damit genau lokalisiert.** U_σ ist im Typ (3,1) das Bild von X_σ in A ⊗ J\* mit d_σ = 5, also selbst eine Hyperebene von A ⊗ J\*, und ihre Lage zu Δ_f ist durch η₁ beschrieben. Jede Lage mit η₁ ≠ 0 kommt im Modell vor. Die „Lage von U_σ zu Δ_f“ ist also aus (R1) und (KW) nicht bestimmbar.

**[Ü]** Im Bestand liegt eine Datei `steigung-fuenf/pappus/3x2x14-r69-gf4-m7.json`. Dem Namen nach ist das ein Verfahren der Länge 69 für ⟨3,2,14⟩ über F₄; ich habe es nicht nachgerechnet. **[H]** Trifft das zu, so muss jeder Ausschluss über F₂ etwas benutzen, das über F₄ nicht gilt: drei statt fünf Farben, die Fano-Ebene oder die Induktionsannahme über F₂.

---

## 8. Anwendung auf die drei Zweige

**[H]** Kein Zweig wird ausgeschlossen. Je Zweig, was die Werkzeuge sagen:

**H4 außen (θ = 2, \|Ω\| = 17, u = 0).**
- Nichtbinär heißt h_bin ≥ 5. Der Normalenfilter verlangt 17 ≥ 3h_bin − dim Z(U). Bei h_bin = 5 ist das erfüllt. Bei h_bin ≥ 6 braucht man Z(U) ≠ 0, bei h_bin = 7 mindestens dim Z(U) = 4.
- **[Ü]** Nach H4 §8 sind die kontrahierten γ-Typen der verbleibenden 1 040 Masken only1, only2 oder equal, also (d′, r′) = (2, 1). **[H]** In der Gradform ist das M_f ∩ M_σ ⊇ J\*·γ̃ mit einem γ̃ vom Grad null in N^{(−1)}, also ein Erzeuger vom Grad eins in der f-Kontraktion. Das passt zum Typ (3,1), erzwingt ihn aber nicht, weil H4 nur Ebenen durch die Paketpunkte kontrahiert.
- Im Typ (3,1): Lemma S1 gibt den Keilpunkt a₀. Mit den Paketpunkten P₁ ≠ P₂ liegt a₀ nicht auf der Geraden P₁P₂ oder ist einer der beiden Punkte. Satz P lässt Schlupf 1 + ω_L. Satz M zeigt, dass ohne die Länge nichts folgt.
- Die binären 2 108 Masken (r_σ = 0) berührt dieser Bericht nicht.

**H5 bei θ = 2 (u = 0) und θ = 2, 3 (u = 1).**
- Bei θ = 2 gelten dieselben Aussagen wie bei H4; \|Ω\| = 17 oder 18.
- Bei θ = 3 kann der Raum der Keilwerte dreidimensional sein. Dann gibt es keinen Keilpunkt, und Lemma S1 und Satz P greifen nicht. Satz N gilt unverändert.

**H6 bei θ ≥ 2 (\|Ω\| = 16 bis 19).**
- Satz KM war die gesuchte Mehrebenen-Kontraktion (TZ §5). Satz M zeigt, dass sie zusammen mit den lokalen Keilmodellen aus H6 §7 nicht ausreichen kann.
- Verwertbar ist der Normalenfilter \|Ω\| ≥ 3h_bin − dim Z(U): Bei \|Ω\| = 16 und h_bin = 6 braucht man dim Z(U) ≥ 2.

**Nicht abgedeckt [H].** Erzeuger vom Grad ≥ 2 (dort ist N nicht mehr N₀ ⊕ N₁ ⊗ J\*, die Sätze G2, N und E gelten, Lemma S1, Satz P und das Modell sind nicht ausgeführt); die Typen (1,3) und (0,4) im Modell; die binären Masken der drei Zweige.

---

## 9. Hängestelle und nächster Schritt

**[H]** Die Hängestelle ist die Länge. Genauer: Es fehlt eine Aussage, die im Maximalmodell falsch ist und in jedem Verfahren der Länge 69 gilt. Drei Ansätze, sie zu finden, trugen nicht (`versuche/V-FTZ-theta-zwei-laenge.md`): der Beweis von U = A ⊗ M_bin über Kontraktionen, Lemma S auf X_σ (dort stehen 25 gegen 24, aber der Schnitt R ∩ A² ⊗ X_σ² muss nicht von Produkten erzeugt sein), und Satz P allein (Schlupf eins).

**[V]** Zwei Wege sehe ich:
1. **Punktpreis in der Gradform.** Satz P erzwingt im Typ (3,1) fast direkte Farbhüllen. Ein Satz B für Produkte der Form x = p ⊗ ν + a₀ ⊗ t, y = q ⊗ ν + a₀ ⊗ s würde \|Ω\| = 17 gegen die Hüllendimensionen stellen. Weil alles binär in A ⊗ F₂⁵ liegt, lassen sich die Werkzeuge der binären Kette (Normalen- und Punktpreis, K-Masken, Satz D) ohne Körpererweiterung übertragen.
2. **Vollständige Aufzählung der Teilräume.** Für K₂ ≠ 0 und für Typ (2,2) fallen im verfeinerten Modell fast alle Stichproben. Eine Aufzählung bis auf GL₃(F₂) × Aut(N) × S₃ könnte diese Unterfälle ganz schließen. Für Typ (3,1) mit K₂ = 0 hilft sie nicht (Satz M).

---

## 10. Nachrechnung

**[N]** Ordner `fable-theta-zwei/`, nur Python-Standardbibliothek:
- `f2.py`: lineare Algebra über F₂ mit ganzen Zahlen als Bitvektoren.
- `grad.py`: die Räume H_d und die Erzeugergrade eines Verfahrens (zweite Differenzen von dim H_d).
- `modell.py`: das Maximalmodell, R_max(U), U_∞, die verfeinerte Fassung mit Keilpunkt und zwei verfälschte Fassungen.
- `pruefung.py`: §1 Normalform gegen den Lösungsraum, §2 Keilpunkt, §3 Modell (Dimensionsformel, alle 32 767 Hyperebenen für beide Fassungen, H_v an zwölf Hyperebenen je Fassung, Stichproben), §4 vier vorhandene Verfahren.
- `referenz.txt`: erwartete Ausgabe.
- `run.sh`: POSIX-sh, löscht PIP_TARGET, PIP_PREFIX, PYTHONPATH, ruft `python3 -I` auf und vergleicht mit `referenz.txt`. Rückgabecode 0 genau dann, wenn alles besteht.

**Gegenproben (absichtlich verfälscht):** vertauschter Keilanteil in der Normalform (fünf Typen), Modell ohne Y-Produkte, falscher Keilpunkt am Zeugen. Alle drei werden erkannt; das Programm verlangt das.

Laufzeit rund zwei Minuten auf einem Kern. Eingabedaten aus dem Repo: `moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json`, `steigung-fuenf/pappus/3x2x17-r84-gf2.json`, `steigung-fuenf/pappus/3x2x16-r79-gf2.json`, `verfahren/3x2x7-r35-hk71.json`.

**Nicht nachgerechnet:** die Freiheit des graduierten Moduls für Grade ≥ 2 (übernommen), Satz E, Satz P jenseits der Gleichheit am Zeugen, die Aussage k_H = 12 für das Modell, und alles in §8.

---

## 11. Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, Kopf und Gliederung von `PROTOKOLL.md`, der Auftrag, TZ und `versuche/V-TZ-theta-zwei-kopplung.md` ganz, SK ganz, KA ganz, H4, H5, H6 ganz, Kopf von `fable-sechzehner-eins.md` und VH (Tafel und §5 in Auszügen), `chatgpt-steigung-39-8.md` §1, die Dateinamen in `versuche/`. `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
- **Eigener Code:** Die Programme im Ordner habe ich selbst geschrieben. `keil.py`, `pencil.py` und Opus' `km_proben.py` habe ich weder gelesen noch benutzt.
- **Projektgedächtnis:** Es war nichts zu diesem Auftrag eingeblendet. Ich habe nichts hineingeschrieben.
- **Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit insgesamt unter 20 Minuten, der Prüflauf rund zwei Minuten.
