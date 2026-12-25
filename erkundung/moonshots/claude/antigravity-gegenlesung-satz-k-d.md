Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Ebenensatz K und Relationscodesatz D in allgemeiner Form

- **Auftrag:** `erkundung/moonshots/auftrag-antigravity-gegenlesung-satz-k-d.md` (`antigravity-gegenlesung-satz-k-d`).
- **Gegenstand:** `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` mit den Programmen in `erkundung/moonshots/claude/opus-satz-k-d-allgemein/`.
- **Lesestand:** `main` bei `50ed3ce` (Merge von #2092).
- **Kennzeichnung:** Jede Aussage trägt eine Marke (eine Marke zu Beginn eines Absatzes, einer Liste oder einer Tafel gilt bis zur nächsten):
  - **[H] hergeleitet:** in dieser Gegenlesung von Hand nachvollzogen oder hergeleitet.
  - **[N] nachgerechnet:** über `run.sh` im genannten Ordner oder per eigenem Python-Stichprobenlauf bestätigt.
  - **[Ü] übernommen:** aus der genannten Quelle zitiert, hier nicht neu hergeleitet.
  - **[V] vermutet:** nicht belegt (nur in Teil 2).
- **Statuswörter:** Es werden ausschließlich die fünf Statuswörter (`vermutet`, `behauptet`, `geprüft`, `widerlegt`, `aufgegeben`) verwendet; für die Einordnung der Abschnitte stehen die Auftragsbegriffe *trägt*, *trägt mit Präzisierung* und *Lücke*.

---

## Teil 1: Urteil

### Übersicht

| Punkt | Gegenstand | Urteil | Kernbemerkung | Marke |
|---|---|---|---|---|
| (a) | Satz K, Teil A (§2.3, mit K0, K0′, K1, K2) | **trägt** (mit zwei kleinen redaktionellen Hinweisen) | Fallunterscheidung über alle Rang-eins-Formen vollständig; Wegfall der Basiszusammensetzung aus GL-H4 Q2 (i) trägt vollständig. | H |
| (b) | Satz K, Teile B, C und Folgerung K.4 (§§2.2, 2.5, 4.3) | **trägt mit Präzisierung** | Teilbarkeit durch drei und Grenze bei m = 15 (h = 5 ⇔ K₂ = 0) tragen; K.4 nennt (R1) und die λ-Unabhängigkeit aus (B) nicht ausdrücklich — bei θ = 1 genügt jedoch die automatisch gegebene paarweise Verschiedenheit der λ_c. | H |
| (c) | Satz D (§3.3) | **trägt** | Schritt 0 folgt allein aus (K4) ohne f₁ ≤ 1; GL₃(F₂)-Bahnzählung (117 Klassen) und Formaltest sind vollständig. | H, N |
| (d) | Dimensionsschranke, Lemma P, Griesmer, Kernrelationen (§§3.4–3.7) | **trägt mit Präzisierung** | Δ = β + ρ − dim(W₀ + W₁ + W₂), Griesmer-Tafel und Sechserbeispiel bei dim K₂ = 3 tragen; drei kleine Präzisierungen in Lemma P (Charakteristik zwei, Unabhängigkeit von Satz K für A ⊗ ⟨α⟩ ⊆ U, Notation K₂⁷ statt A ⊗ K₂). | H, N |
| (e) | Kodierung (`fano_tafel.py`, `satz_k_proben.py`) | **trägt** | `run.sh` stimmt mit `referenz.txt` überein; unabhängige Stichproben bestätigen Bahnzahl, Formaltest, Zeugen und Sechserbeispiel. | N |

Eine mathematische Lücke habe ich in keinem der genannten Abschnitte gefunden.

---

### (a) Satz K, Teil A (§2.3)

**Urteil: trägt** (zwei kleine redaktionelle Präzisierungen unten).

**[H] Lemmata K0 und K0′ (§2.1).**
- In **Lemma K0** ist der Fall σ(t_c) ≠ 0 für eine Farbe c sauber: Aus (KW) folgt ℓ_c ∧ σ(t_c) = 0, und da Λ²L = ⟨P ∧ Q⟩ eindimensional ist, gilt ℓ_c ∈ L_F ∩ A = L. Für die übrigen Farben gilt: Wegen τ₀ + τ₁ + τ₂ = 0 sind entweder alle drei σ(t_c) null (dann sind wegen ε_c ∈ F^× alle drei Farben ausgerichtet) oder mindestens zwei ungleich null. Bei einer Farbe mit σ(t_{c'}) = 0 und zwei Farben c₁, c₂ mit σ(t_{c_i}) ≠ 0 folgt aus der Faktorisierung von τ_{c_i} über V_{c_i}/B_{c_i}, dass ℓ_{c₁} ≠ 0 und ℓ_{c₂} ≠ 0; beide liegen also in L, und damit liegt auch ℓ_{c'} = ℓ_{c₁} + ℓ_{c₂} in L (bei Ω als Summe, bei Y-Formen als Gleichheit oder Null).
- In **Lemma K0′** folgt aus R ∧ σ(1) = 0 in dim_F A_F = 3 koordinatenweise in M, dass σ(1) ∈ (R ∧ A_F) ⊗ M. Für zwei verschiedene Punkte P, Q ∈ A ∖ {0} sind P, Q auch über F unabhängig, und (P ∧ A_F) ∩ (Q ∧ A_F) = ⟨P ∧ Q⟩_F = Λ²L_F mit L = ⟨P, Q⟩.

**[H] Vollständigkeit der Fallunterscheidung in K1 und K2 (§2.3).**
Ein Rang-eins-Produkt hat die Gestalt b = (p, q) ⊗ (x, y) mit (p, q) ∈ A² und (x, y) ∈ X². Die vier Fälle in Lemma K1 und Lemma K2 partitionieren A² vollständig und gelten für beliebige (x, y) ∈ X² (einschließlich x = 0, y = 0, x = y):
1. q = 0 (umfasst (0, 0) und (p, 0)): in K1 gilt Z(b) = 0 ∈ U; in K2 gilt Z(b) = 0 und wegen ℓ₁ = 0 und der Faktorisierung von τ₁ über V₁/B₁ auch t₁ = 0, also ε₀g(t₁) = 0.
2. p = 0, q ≠ 0: In K1 liefern die ausgerichteten Komponenten q ⊗ y und q ⊗ (x + y) durch Addition ℰ(x) = q ⊗ μ, also Z(b) = q ⊗ f(q)μ = f(q)ℰ(x) ∈ {0, ℰ(x)} ⊆ U. In K2 ist ℓ₀ = 0 ⇒ t₀ = 0 ⇒ t₁ = t₂; mit φ_f(x) = a₁ + a₂ und ε₁ + ε₂ = ε₀ folgt Z(b) = Q ⊗ (a₁ + a₂) = (ε₁ + ε₂)g(t₁) = ε₀g(t₁).
3. p = q ≠ 0: In K1 ist ℰ(x) = p ⊗ α₀, also Z(b) = f(p)ℰ(x) ∈ {0, ℰ(x)} ⊆ U. In K2 ist ℓ₂ = 0 ⇒ t₂ = 0 ⇒ t₀ = t₁, also Z(b) = P ⊗ a₀ = ε₀g(t₀) = ε₀g(t₁).
4. p ≠ 0, q ≠ 0, p ≠ q (Ω): In K1 erzwingt die F-Unabhängigkeit von p, q aus ℰ(x) + ℰ(y) + ℰ(x + y) = 0 ein gemeinsames α, also Z(b) = q ⊗ f(p)α = f(p)ℰ(y) ∈ {0, ℰ(y)} ⊆ U. In K2 liefert die Kontraktionsformel i_f(ℓ_c ∧ ℰ(ρ_c)) = f(ℓ_c)ℰ(ρ_c) + ℓ_c ⊗ a_c für ℓ_c ∈ L die Gleichung ℓ_c ⊗ a_c = ε_c g(t_c). Mit g(t₀) = p ⊗ s₀, g(t₁) = q ⊗ s₁, t₂ = t₀ + t₁ und der p-Komponente von Farbe 2 folgt (ε₀ + ε₂)s₀ = ε₁s₁, also ε₁s₀ = ε₁s₁ und wegen ε₁ ∈ F^× schließlich s₀ = s₁, somit Z(b) = q ⊗ a₀ = ε₀(q ⊗ s₁) = ε₀g(t₁).

Liegt ein b ∈ 𝔅 im Überlappungsfall (zugleich ausgerichtet und alle nichtnullen linken Werte in L), stimmen K1 und K2 überein: Ausrichtung erzwingt wegen ε_c ≠ 0 sofort σ(t_c) = 0 für alle c, also ε₀g(t₁) = 0 und Z(b) = 0 ∈ U.

**[H] Wegfall der Basiszusammensetzung aus GL-H4 Q2 (i).**
Der Schluss trägt tatsächlich ohne die Basiszusammensetzung (Paarglieder, Paket-Y, Ω, (K3)) und für jede Erzeugendenmenge 𝔅 aus Rang-eins-Produkten. Entscheidend ist, dass Q2 (ii) (Linearität von t(r) = [Π(r)] auf ganz R) und Q2 (iii) ((KW) für jedes b ∈ 𝔅) als explizite Voraussetzungen eingehen:
- Für jedes b ∈ 𝔅 gilt Z(b) ≡ ε₀g(τ₁(t(b))) mod U (entweder nach K1 mit σ(t_c) = 0 oder nach K2).
- Da Z, τ₁, t und g alle F₂-linear sind (und die Multiplikation mit ε₀ ∈ F^× ebenfalls F₂-linear ist), überträgt sich die Kongruenz auf jede Linearkombination r ∈ R = span(𝔅), ohne dass die Darstellung von r in 𝔅 eindeutig sein müsste.
- Für r ∈ τ(E) ⊆ R (nach (R1)) ist Π(r) = 0, also t(r) = 0 und Z(r) ∈ U; mit Z(τ(E)) = A ⊗ M_f folgt A ⊗ M_f ⊆ U. (Die kanonische Abbildung A ⊗_{F₂} M_f → A_F ⊗_F M ist injektiv, da eine F₂-Basis von A auch eine F-Basis von A_F ist.)

**[H] Außenspann und Kennzahlen.**
Die Linearform Ψ(r) = (f ⊗ g)(Block (q, x) von r) verschwindet auf jedem b ∈ 𝔅 (bei linken Werten in L ist f(q) = 0; sonst ist b ausgerichtet, und falls q ∉ L, gilt entweder p ∉ L ⇒ x ∈ W_out oder p ∈ L ⇒ q, p + q ∉ L ⇒ y, x + y ∈ W_out ⇒ x ∈ W_out), also auf R, im Widerspruch zu Ψ(τ(a ⊗ x)) = f(a)g(x) ≠ 0 für geeignete a, x. Folglich W_out = X. Für jede erzeugende Rechte ρ ∈ W_out mit ℓ ∉ L ist f(ℓ) = 1 und ℰ(ρ) = ℓ ⊗ α, also α = φ_f(ρ) ∈ M_f und ℰ(ρ) ∈ A ⊗ M_f, daher U ⊆ A ⊗ M_f. Insgesamt U = A ⊗ M_f, somit 3h = dim_{F₂} U = m − dim K₂ ≤ m und k_H = dim_F(F · U) = dim_F(A_F ⊗_F (F · M_f)) = 3 dim_F(F · M_f). Bei (KL) in der strengen Form („alle aktiven Produkte in L“) hat jedes b ∈ 𝔅 mit einem ℓ_c ∉ L notwendigerweise t(b) = 0, sodass alle seine Komponenten in B_c liegen; die Erzeuger von W_out sind dann tatsächlich reine äußere Rechte.

**[H] Kleine redaktionelle Hinweise (keine Lücke).**
1. Doppelbelegung des Buchstabens g in §2.3: zuerst g = i_f ∘ σ, im Außenspann-Absatz g ∈ X^* ∖ {0}.
2. In §7 steht „fünf Rang-eins-Formen“; das entspricht der Aufspaltung von Fall 1 (q = 0) in (0, 0) und (p, 0).

---

### (b) Teile B, C und Folgerung K.4 (§§2.2, 2.5, 4.3)

**Urteil: trägt mit Präzisierung.**

**[H] Teil B (§§2.2, 2.3).**
Aus (KW) folgt per Linearität für jedes v = Π(r) ∈ V und jede Farbe c die Gleichung w_c(v_c) = ε_c σ(τ_c([v])). Bei U ⊆ A ⊗ M₀ (mit einer F₂-Form M₀ von M) liegen die Vektoren v'_c := w_c(v_c) in Λ²A ⊗ M₀, und mit λ_c = 1/ε_c gilt Σ_c λ_c v'_c = Σ_c σ(τ_c([v])) = σ(0) = 0. Da eine F₂-Basis von Λ²A ⊗ M₀ zugleich F-Basis von Λ²A_F ⊗_F M ist, erzwingt die F₂-Unabhängigkeit von λ₀, λ₁, λ₂ koordinatenweise v'_c = 0, also σ(τ_c([v])) = λ_c v'_c = 0 für alle v ∈ V. Wegen der Surjektivität von V → D folgt σ ∘ τ_c = 0 auf D.
- *Präzisierung 1 (Wortlaut in §2.2):* „jede Farbkomponente jedes Elements von R ausgerichtet“ ist leicht ungenau, da eine Komponente v_c ∈ V_c eines allgemeinen r ∈ R nicht notwendig einfach ist. Gemeint und hergeleitet ist: w_c(v_c) = 0 für jedes v ∈ V und jede Farbe c; für jeden einfachen Tensor ℓ ⊗ ρ ∈ V_c (insbesondere alle Farbkomponenten von Rang-eins-Produkten und alle nichtreinen einfachen Vertreter) bedeutet das Ausrichtung.

**[H] Teil C und Teilbarkeit durch drei (§§2.2, 2.3).**
Sind alle b ∈ 𝔅 in allen Farben ausgerichtet, so sind (KL) und (KW) (mit σ = 0) für jede binäre Ebene L = ker f (f ∈ A^* ∖ {0}) erfüllt. Teil A liefert U = A ⊗ M_f für jedes f. Durch Kontraktion mit einem α ∈ A^* ∖ {0} folgt aus A ⊗ M_f = A ⊗ M_{f'} sofort M_f = M_{f'}, also M_f = M_bin := Σ_f M_f und U = A ⊗ M_bin. Daher:
- dim_{F₂} U = 3 dim_{F₂} M_bin ist durch drei teilbar;
- k_H = 3 dim_F(F · M_bin) ist durch drei teilbar.
Ist ℰ zusätzlich binär bezüglich einer F₂-Form M₀, gilt M_f = (f ⊗ id)(U) ⊆ M₀ für alle f, also M_bin ⊆ M₀. Die Kodimension 3(a − dim_{F₂} M_bin) in A ⊗ M₀ ist durch drei teilbar, Kodimension eins oder zwei also unmöglich. Bei k_H ≥ 3a − 2 erzwingt 3 dim_F(F · M_bin) ≥ 3a − 2 die Gleichheit dim_F(F · M_bin) = a, damit dim_{F₂} M_bin ≥ a = dim_{F₂} M₀, also M_bin = M₀, U = A ⊗ M₀, k_H = 3a und dim K₂ = m − 3a.

**[H] Folgerung K.4 (§2.2).**
- *Präzisierung 2 (fehlende explizite Nennung zweier Voraussetzungen):* In der Formulierung von K.4 werden weder (R1) (aus Satz K vererbt) noch die F₂-Unabhängigkeit von λ₀, λ₁, λ₂ ausdrücklich genannt, obwohl Schritt 3 der Herleitung direkt auf Teil (B) verweist.
- *Zugleich eine Abschwächung für θ = 1:* Für T = F₂ ist die volle Dreier-Unabhängigkeit der λ_c gar **nicht** erforderlich! Aus τ₀ + τ₁ + τ₂ = 0 in F₂ folgt nämlich, dass für jedes v ∈ V höchstens zwei der drei Werte τ_c([v]) gleich eins sind. Die Summe Σ_c λ_c v'_c = 0 hat also höchstens zwei nichtnullige Terme. Aus ε₀ + ε₁ + ε₂ = 0 mit ε_c ∈ F^× folgt in Charakteristik zwei stets ε_i ≠ ε_j für i ≠ j, also auch λ_i ≠ λ_j (über jedem Körper F ⊇ F₂, selbst über F₄). Je zwei der λ_c sind damit automatisch F₂-linear unabhängig, sodass v'_c = 0 auch ohne Dreier-Unabhängigkeit folgt. (Bei dim T ≥ 2, etwa θ = 2, ist die Dreier-Unabhängigkeit dagegen echt nötig: über F₄ mit ε = (1, ω, ω²) ist λ₀ + λ₁ + λ₂ = 0.)
- Die restlichen Schritte von K.4 tragen vollständig: Aus k_H = 3 dim_F(F · M_f) ≥ 3a − 2 folgt dim_F(F · M_f) ≥ a; aus 3h = m − dim K₂ ≤ 3a + 2 folgt h ≤ a; zusammen a ≤ dim_F(F · M_f) ≤ h ≤ a, also ist eine F₂-Basis von M_f zugleich F-Basis von M. Im Zweig σ ≠ 0 liefert (P2) eine Komponente mit Parität eins, was σ ∘ τ_c = 0 widerspricht; im Zweig σ = 0 ergibt Teil C mit derselben Rechnung M_bin als F₂-Form, U = A ⊗ M_bin und k_H = 3a.

**[H] Grenze bei m = 15, a = 4 (§§2.5, 4.3).**
Die Aussage „Teil A lässt h = 5 zu, genau wenn K₂ = 0“ trägt:
- Unter (A) gilt 3h = 15 − dim K₂ ≤ 15, also h ≤ 5.
- Unter k_H ≥ 3a − 2 = 10 gilt 3 dim_F(F · M_f) ≥ 10, also dim_F(F · M_f) ≥ 4 und damit h ≥ 4.
- Folglich h ∈ {4, 5}, und h = 5 ⇔ 15 = 15 − dim K₂ ⇔ dim K₂ = 0 (sowie h = 4 ⇔ dim K₂ = 3). Eine Zusatzannahme K₂ ≠ 0 erzwingt also 15 − dim K₂ ≤ 14, sodass (Bm) greift (und unter (A) sogar dim K₂ = 3).
- Das Gegenbeispiel in §2.5 (M_f binär fünfdimensional mit μ₂ = zμ₁, ε = (1, z, 1 + z), σ = ω ⊗ μ₁) zeigt auch im Fall θ = 1 (T = F₂) sauber, dass der λ-Schluss versagt: Für jedes mögliche Paritätstripel aus {(1,1,0), (1,0,1), (0,1,1)} liegen beide nichtnullen Keilbilder in Λ²L ⊗ M_f (als ω ⊗ μ₁, ω ⊗ μ₂ bzw. ω ⊗ (μ₁ + μ₂)), und ihre λ_c-gewichtete Summe ist jeweils σ + σ = 0 (da λ₀μ₁ = μ₁, λ₁μ₂ = z⁻¹·zμ₁ = μ₁, λ₂(μ₁ + μ₂) = (1+z)⁻¹(1+z)μ₁ = μ₁).
- *Präzisierung 3 (§2.5, Schlusssatz):* Die Formulierung „ε_cγ ∈ M_f in mindestens zwei Farben“ lässt sich verschärfen: Da ε₀ + ε₁ + ε₂ = 0 und M_f ein F₂-Teilraum ist, liegt ε_cγ genau dann in mindestens zwei Farben in M_f, wenn es in **allen drei** Farben in M_f liegt.

---

### (c) Satz D (§3.3)

**Urteil: trägt.**

**[H] Schritt 0 ((K4) allein reicht für nichtnullige Rechte).**
Für jedes inaktive Ω mit linken Werten (p, q, p + q) und rechten Werten (x, y, x + y) gilt β_j = [p ⊗ y] = [q ⊗ x] mod B^E (wegen p ⊗ y + q ⊗ x = (p + q) ⊗ (x + y) + p ⊗ x + q ⊗ y ∈ B^E).
- x = 0 ⇒ β_j = [q ⊗ 0] = 0;
- y = 0 ⇒ β_j = [p ⊗ 0] = 0;
- x = y ⇒ β_j = [p ⊗ y] = [p ⊗ x] = 0, da p ⊗ x = ℓ_{j,0} ⊗ ρ_{j,0} ∈ B₀ ⊆ B^E.
Jeder dieser Fälle liefert β_j = 0 und widerspricht der linearen Unabhängigkeit (K4). Daher ist jedes ρ_{j,c} ≠ 0, und ein Wort T ∈ C kann keine einelementige Gruppe (P, c) enthalten. Die Zusatzannahme f₁ ≤ 1 wird an keiner Stelle gebraucht.

**[H] Schritte 1 und 2.**
- In Schritt 1 ist R_N: ⟨N⟩ → X wohl- und linear definiert (da ℓ_{j,0} + ℓ_{j,1} = ℓ_{j,2} und ρ_{j,0} + ρ_{j,1} = ρ_{j,2}). Die Form (a, b) ↦ [a ⊗ R_N(b)] mod B^E ist wegen a ⊗ R_j(a) ∈ B^E alternierend auf ⟨N⟩ und liefert auf jeder Basis von ⟨N⟩ die Klassensumme Σ_{j∈T, N_j=N} β_j. Ein Nullvektor a ∈ N ∖ {0} von R_N macht diese Summe null, gegen (K4) bei getroffener Gerade N.
- In Schritt 2 ergibt Summation der Gruppengleichungen am Punkt P über alle drei Farben Σ_{N∋P} R_N(P) = 0, sodass kein Punkt auf genau einer getroffenen Geraden liegt. Im Viererfall (Komplement eines Büschels durch v) liefern die drei Geraden {e₁, e₂, e₁ + e₂}, {e₁, e₂ + v, e₁ + e₂ + v}, {e₁ + v, e₂, e₁ + e₂ + v} mit d_x = R(x + v) + R(x) die beiden Gleichungen d_{e₁+e₂} = d_{e₂} und d_{e₁+e₂} = d_{e₁}, sodass R mit R(v) = d linear auf ganz A wird. Aus Σ_{P≠0} P_iP_k = 0 in F₂ folgt Σ_{P≠0} P ⊗ R(P) = 0, also v ⊗ R(v) ∈ B^E; die alternierende Form auf A ist linear in der Geradennormalen n (über die drei Basis-Zweiformen in F₂³), und Σ_{n(v)=1} n = 0 ergibt eine leere Klassensumme gegen (K4).

**[H, N] Vollständigkeit des Formaltests über die 117 GL₃(F₂)-Klassen.**
- Die Orbitzahlen der GL₃(F₂)-Wirkung auf Linienmultimengen der Größe eins bis acht wurden unabhängig mit dem Burnside-Lemma nachgerechnet: `{1: 1, 2: 2, 3: 4, 4: 7, 5: 11, 6: 19, 7: 29, 8: 44}`, Summe 117.
- Die Gruppengleichungen, die Orientierungen und der Kreuzrang in A ⊗ Q sind GL₃(F₂)-invariant (g ∈ GL₃(F₂) erhält die Farben, permutiert Punkte und Geraden bijektiv und wirkt als g ⊗ id_Q). Das Durchlaufen aller sechs Farbzuweisungen pro Geradenvorkommen (sortiert innerhalb gleicher Geraden, was nur einer Umnummerierung entspricht) erfasst alle Orientierungstypen vollständig.
- Die Abschneideregel in `orientations` (`singles > remaining[i][P]`) ist verlustfrei: Jedes verbleibende Vorkommen einer Geraden durch P weist P genau einer Farbe zu und kann daher höchstens eine Einer-Gruppe an P aufheben.
- Die Reduktion des Formaltests ist schlüssig: Liegt eine nichtleere Summe der Kreuztensoren ℓ_{i,0} ⊗ ρ_{i,1} in A ⊗ Q im Spann der 3n Endpunkttensoren, so liefert jede wirkliche Belegung als linearer Lift nach A ⊗ X = E (über das Faktorisieren durch Q dank der Gruppengleichungen) eine nichtleere Nullsumme der β_j in E/B^E, gegen (K4).
- Auch der Nebenbefund stimmt mit `referenz.txt` überein: von den 51 zulässigen Klassen haben genau vier mindestens sechs verschiedene Geraden (`0012345`, `00012345`, `00112345`, `00113456`); die übrigen 47 Klassen werden vom Formaltest allein ausgeschlossen.

---

### (d) Dimensionsschranke, reiner Relationspreis, Griesmer und Kernrelationen (§§3.4–3.7)

**Urteil: trägt mit Präzisierung.**

**[H] Dimensionsschranke (§3.4).**
Für jedes inaktive Ω_j liegt ℓ_{j,c} ⊗ ρ_{j,c} in B_c, also ρ_{j,c} ∈ W_{c, ℓ_{j,c}}. Die Abbildung Θ: F₂^{κ₀} → ⊕_{c,P} W_{c,P} ist wohldefiniert mit ker Θ = C. Wegen ρ_{j,0} + ρ_{j,1} + ρ_{j,2} = 0 liegt im Θ im Kern der Summenabbildung Σ: ⊕_{c,P} W_{c,P} → X, deren Bild W₀ + W₁ + W₂ ist. Daher dim C ≥ κ₀ − (Σ_{c,P} dim W_{c,P} − dim(W₀ + W₁ + W₂)). Die surjektive Abbildung ⊕_P P ⊗ W_{c,P} → B_c hat den Kern Rel_c der Dimension ρ_c, also Σ_P dim W_{c,P} = β_c + ρ_c. Summation über die drei Farben ergibt exakt **Δ = β + ρ − w_Σ** mit w_Σ = dim(W₀ + W₁ + W₂).

**[H] Lemma P (§3.5).**
Die Aussage und die Schranke ρ_c ≤ ⌊(β_c − w_c)/2⌋ + ρ_c^K tragen. Drei kleine Präzisierungen:
1. *Charakteristik zwei (Punkt 1):* „über jedem Körper“ sollte präziser lauten „über jedem Körper F ⊇ F₂“ (Charakteristik zwei). Über Körpern anderer Charakteristik gilt die Eindeutigkeit der Relation „alle sieben gleich“ nicht (z. B. ergibt der Diagonalterm E₁₁ dort c₁ + c₄ + c₅ + c₇ = 0 statt c₁ = c₇).
2. *A ⊗ ⟨α⟩ ⊆ U ohne Satz K (Punkt 2) und F₂-Dimension d (Punkt 3):* Für eine reine Relation mit α ≠ 0 folgt aus Punkt 1 bereits unmittelbar, dass für alle sieben P ≠ 0 gilt P ⊗ α = ℰ(w_P) ∈ U, also A ⊗ ⟨α⟩ ⊆ U ganz **ohne** Rückgriff auf Satz K (A) oder (C). Der Isomorphismus Aff(A, K₂) ≅ ker(K₂⁷ → A ⊗ K₂) gilt für jede Dimension von K₂ (Injektivität: T(P) + k^* = 0 für alle P ≠ 0 ⇒ k^* = T(e₁ + e₂) + T(e₁) + T(e₂) = 0 ⇒ T = 0; Dimensionsvergleich 4 dim K₂ = 7 dim K₂ − 3 dim K₂). In Punkt 3 ist d als **F₂-Dimension** des Bildes von Rel_c → M zu verstehen: für F₂-unabhängige α^{(1)}, …, α^{(d)} spannen die 7d Tensoren P ⊗ P ⊗ α^{(i)} nach Punkt 1 genau 6d F₂-Dimensionen (auch ohne Binarität). Da B_c von reinen Tensoren erzeugt wird, lässt sich eine 6d-elementige unabhängige Auswahl aus den 7d Tensoren (deren Rechte höchstens 4d Dimensionen aufspannen) durch reine Tensoren zu einer Basis von B_c ergänzen; die Rechten jeder solchen Basis spannen ganz W_c auf (Kontraktion von P ⊗ u mit einem α ∈ A^* mit α(P) = 1), also w_c ≤ 4d + (β_c − 6d) = β_c − 2d.
3. *Notation (Formel Zeile 285):* Rel_c liegt als Tupelraum in ⊕_P W_{c,P} ⊆ X⁷ (nicht in A ⊗ X); statt ρ_c^K = dim(Rel_c ∩ (A ⊗ K₂)) steht präziser ρ_c^K = dim(Rel_c ∩ K₂⁷) = dim ker(Rel_c → M).

**[H] Griesmer-Folgerung (§3.6).**
Die Werte g(b, 9) = Σ_{j<b} ⌈9/2^j⌉ sind 9, 14, 17, 19, 20, …, also g(b, 9) − b = 8, 12, 14, 15, 15, … (konstant 15 ab b = 4). Die Tabelle in §3.6 stimmt in jeder Spalte; da g(b, d) in b wächst, ist die Anwendung auf die Untergrenze b = κ₀ − Δ eines Codes mit dim C ≥ b zulässig (für b ≥ 1). Auch der x.3-Einschub (Δ = m − 1 − π′ + ρ bei β = 2m − 1 − π′ und w_Σ = m) stimmt.

**[H, N] Gegenbeispiel bei dim K₂ = 3 (§3.7).**
Das angegebene Beispiel `{2: 1, 3: 2, 4: 4, 5: 7, 6: 6, 7: 5}` trägt vollständig:
- *Relation:* Alle drei Koordinaten von Σ_P P ⊗ k_P in F₂³ verschwinden:
  - Bit 0 (P ∈ {3, 5, 7}): 2 ⊕ 7 ⊕ 5 = 0;
  - Bit 1 (P ∈ {2, 3, 6, 7}): 1 ⊕ 2 ⊕ 6 ⊕ 5 = 0;
  - Bit 2 (P ∈ {4, 5, 6, 7}): 4 ⊕ 7 ⊕ 6 ⊕ 5 = 0.
- *f₁ ≤ 1:* Die sechs Werte {1, 2, 4, 7, 6, 5} sind paarweise verschieden und nichtnull.
- *Affiner Ursprung und Zählung:* Es handelt sich um die affine Bijektion k_P = T(P) ⊕ k^* mit k^* = 3 und T(1) = 3, T(2) = 2, T(4) = 7 (sodass k₁ = T(1) ⊕ k^* = 0, daher sechs Stellen). Nach Lemma P Punkt 2 sind alle Lösungen in K₂⁷ affin; paarweise verschiedene Werte erzwingen eine Bijektion T ∈ GL₃(F₂), was 168 · 8 = 1344 Relationen ergibt. Die 168 linearen Fälle (k^* = 0) haben Trägergröße sieben und Tensorrang 6 > 5 = 2·3 − 1; die 168 · 7 = 1176 echt affinen Fälle (k^* ≠ 0) haben Trägergröße sechs und Tensorrang 5 = 2·3 − 1. Das erklärt die Zahlen in `referenz.txt` Zeile 110 exakt.
- *Lemma S:* Für j = 1 ist f₁ ≤ 1 erfüllt, für j = 2 gilt f₂ ≤ 3 automatisch (höchstens drei Vektoren in einem zweidimensionalen Unterraum W ⊆ K₂), und für j = 3 ist der Rang der sechs Tensoren gleich 5 ≤ 2·3 − 1. (Die Schranke wird in §3.7 ausdrücklich nur innerhalb einer Farbe kontrolliert.)

---

### (e) Kodierung (`fano_tafel.py` und `satz_k_proben.py`)

**Urteil: trägt.**

**[N] Gesamtlauf.**
`sh erkundung/moonshots/claude/opus-satz-k-d-allgemein/run.sh` lief sauber durch (Rückgabecode 0, Ausgabe byteidentisch zu `referenz.txt`).

**[H, N] Kontrollierte Stichproben.**
1. **`fano_tafel.py`, §2 (`gl3`, `GL_LINE`, `canonical`, `classes_up_to`, `cross_rank`, `orientations`):**
   - Die Kodierung des Quotienten A ⊗ (F₂^{2n}/G_grp) über das Hinzufügen von `g << (w * k)` (für jede Gruppensumme g und jedes k ∈ {0, 1, 2}) und der 3n Endpunkttensoren in `gen` ist exakt (Rechtsexaktheit des Tensorprodukts).
   - Die Bahnanzahlen `{1: 1, 2: 2, 3: 4, 4: 7, 5: 11, 6: 19, 7: 29, 8: 44}` (Summe 117) wurden unabhängig über das Burnside-Lemma bestätigt.
   - Ohne das rekursive Pruning (`orientations` erst am Blatt gefiltert) wurden die Klassen `00`, `0136`, `00136`, `001234` und `0012345` unabhängig nachgerechnet: Anzahlen (6, 6, 6, 48, 6) und maximale Kreuzränge (1, 3, 4, 4, 6) stimmen exakt mit `referenz.txt` überein.
   - Der Zeuge für `0012345` ohne Gruppengleichungen (Orientierungen `(0, 2, 0, 4, 0, 4, 5)`) ergab im unabhängigen Lauf ebenfalls Rang 7.
2. **`fano_tafel.py`, §5 (`lemma_s_ok`):**
   - Prüft für alle Unterräume W ⊆ K₂ die angegebene Einkanal-Bedingung `rank <= 2*j - 1`. Für das Beispiel `{2:1, 3:2, 4:4, 5:7, 6:6, 7:5}` wurden unabhängig Summe 0, Tensorrang 5 und die Schranke für sämtliche Unterräume W ⊆ F₂³ bestätigt.
3. **`satz_k_proben.py`, §§1–3 (Quelltextabgleich):**
   - §1 (`P256 = 0x11B`, alle 64 770 Paare (s, t) mit s ≠ t, Polynom-Unabhängigkeit über `[0b110, 0b011, 0b010]`) entspricht §1 des Berichts.
   - §2 (`P16 = 0b10011`, `L = [1, 2, 3]`, alle Ω-Lösungen und die nichttrivialen Y-Fälle `(P, P)` und `(0, P)`) entspricht Lemma K2; die Assertions prüfen `Z == scal(e0, G1)` bzw. `scal(e0, G)` sowie `s_0 = s_1` direkt.
   - §3 (`check_E`): `S[p]`, die Ausrichtungsprüfung aller Rang-eins-Produkte mit `(x ^ y) in Sset[p ^ q]`, die Einbettung von `tau(e_k ⊗ x_i)` und die Bestimmung von `M_bin` über die drei Koordinatenfunktionale stimmen mit Teil C überein. (Kleines Detail: `if len(basis) == full: break` in Zeile 216 verlässt nur die innerste `y`-Schleife; die Korrektheit bleibt unberührt.)

**Grenze der Stichprobe [H].** Es wurden nicht alle 51 zulässigen Klassen von `fano_tafel.py` unabhängig neu programmiert, und für `satz_k_proben.py` §3 wurde keine unabhängige Zweitimplementierung erstellt; dort stützt sich das Urteil auf den Quelltextabgleich und den nachgelaufenen `run.sh`-Lauf.

---

## Teil 2: Was sich ergibt

**[V]** Drei vermutete Punkte ohne ausgeführte Beweise:

1. **Verengte Zusatzbedingung für Folgerung K.4 bei m = 15 (a = 4, θ = 1).**
   Wie die Präzisierung zu §2.5 zeigt, erzwingt σ ≠ 0 im Restfall K₂ = 0, h = 5, dass ε_cγ in **allen drei** Farben in M_f liegt. Damit enthält M_f zwingend einen zweidimensionalen F₂-Unterraum ⟨ε₀γ, ε₁γ⟩ vom F-Rang eins mit dem festen Verhältnis ε₁/ε₀ (für λ = (s(s+t), t(s+t), st) also z = s/t). Als Zusatzeingabe für K.4 bei m = 15 käme daher neben K₂ ≠ 0 (etwa aus dem Profilrahmen) auch ein Argument in Betracht, das genau diese spezielle F-Relation in M_f ausschließt.
2. **Direkter Kostenpreis für Kernrelationen bei dim K₂ = 3.**
   Jede nichtnullige Kernrelation in Rel_c ∩ K₂⁷ unter f₁ ≤ 1 ist eine affine Bijektion T(P) + k^* (Träger sechs oder sieben), deren Rechte ganz K₂ (Dimension drei) aufspannen und deren Tensoren einen fünf- bzw. sechsdimensionalen Raum in B_c ∩ (A ⊗ K₂) erzeugen. Schon eine einzige solche Relation trägt also mindestens zwei Dimensionen zur Differenz β_c − w_c bei; das legt nahe, statt ρ_c^K = 0 eine verschärfte kombinierte Schranke für ⌊(β_c − w_c)/2⌋ + ρ_c^K (im Verbund mit Lemma S) zu suchen.
3. **Schlankere Lean-Voraussetzungen für K.4 und Satz D.**
   Da bei θ = 1 (T = F₂) die volle Dreier-Unabhängigkeit der λ_c entbehrlich ist und allein aus ε₀ + ε₁ + ε₂ = 0 mit ε_c ∈ F^× folgt, könnte Teil B in Lean einmal allgemein (mit F₂-unabhängigen λ_c) und einmal als kurze Spezialisierung für T = F₂ formuliert werden; K.4 hängt dann an keiner zusätzlichen Körperannahme über F ⊇ F₂. Bei Satz D könnte der Formaltest über die 51 zulässigen GL₃(F₂)-Klassen direkt gegen den Aufwand der Verklebe-Geometrie (Schritte 1 und 2) abgewogen werden.

---

## Gelesen, Offenlegung, Verbrauch

- **Gelesen:** `CLAUDE.md`, `erkundung/moonshots/auftrag-antigravity-gegenlesung-satz-k-d.md`, `PROTOKOLL.md` (Anfang), `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`, `opus-satz-k-d-allgemein/{run.sh,fano_tafel.py,satz_k_proben.py,referenz.txt}`; zum Abgleich der Zitate ausschnittweise `erkundung/char2-allgemein/{opus-gegenlesung-dot-h4.md,chatgpt-14-3-h4.md,chatgpt-14-3-h5.md,chatgpt-14-3-h5-theta-eins.md}` sowie `erkundung/moonshots/claude/opus-kartierung-allgemein.md`.
- **Offenlegung:** keine weiteren Informationen außerhalb des Repos eingeblendet.
- **Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen; `run.sh` und Python-Stichprobe jeweils deutlich unter einer Minute.
