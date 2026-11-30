# S10-01: Das Lemma über V_0 und die Ungleichung für den Überschuss, Schritt für Schritt

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Nichts hier hat einen Status über „behauptet“. Die Schritte unten habe ich in diesem Auftrag von Hand nachgerechnet und mit einem Programm an Beispielen nachgerechnet; das ist keine Prüfung nach Abschnitt 5 des Protokolls. Es entsteht kein Lean, keine Datei unter `lean/` wird geändert, es wurde kein Lean gebaut.

- Auftrag: S10-01, Stufe 10, Runde 1, Frage 1 (Teil der Niederschrift). Rolle: Niederschrift für einen Prüfer.
- Grundlage: `main` bei `feca2b7`. Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 10) und die Gliederung; `STATUS.md`; `LOG.md` ab dem Eintrag vom 29.11.2026 „Fremdmodell-Anfrage außerhalb der Stufen“; `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu V_0, zum Überschuss e oder zur Größe η); `lean/prosa/s8_familie_bauplan.md` Abschnitte 1.1 bis 1.3; `lean/prosa/s5_327_kette.md` Abschnitte 1, K-6 und K-21 bis K-26; `erkundung/astra-erweiterung/lemma-zur-pruefung.md`, `erkundung/astra-erweiterung/openrouter/antwort.md` und `antwort-2.md`, `erkundung/astra-erweiterung/auftrag-2.md`. Die Lean-Dateien aus Abschnitt 7.
- Nicht gelesen: `erkundung/gemini-frage/` (der Wortlaut von (A), (B) und (C) stand im Auftrag, die Beweise in den beiden Dateien unter `erkundung/astra-erweiterung/openrouter/`), `archiv/`, `pruefvermerke/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ein Einzeleintrag (`yang-n3-prosa`); benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell. Ein Programm: `erkundung/s10-01/gegenprobe.py`, Ausgabe `erkundung/s10-01/gegenprobe-ausgabe.txt` (etwa 20 Sekunden).

**Kennzeichen:** **[L]** aus einer Lean-Datei auf `main` bei `feca2b7` abgelesen (nur gelesen, nicht gebaut); **[H]** in diesem Auftrag von Hand nachgerechnet; **[R]** mit dem Programm an Beispielen nachgerechnet.

**Herkunft der Gedanken.** Lemma (A) und sein Beweis in vier Schritten stammen aus `erkundung/astra-erweiterung/openrouter/antwort.md` (Abschnitt 3) mit der Schranke 3e; die Schranke 2e und die Umformung von Schritt 3 stammen aus `erkundung/astra-erweiterung/openrouter/antwort-2.md` (Abschnitt 3); die Ungleichung (B) und ihr Zählbeweis aus `antwort-2.md` (Abschnitt 1). Die Zusätze A-Z1 und A-Z2 (Abschnitt 2.3), die Aufteilung in Einzelschritte und alle Lean-Zuordnungen sind von mir.

---

## 0. Ergebnis in Kürze

- **Lemma (A), n = 3:** Jeder Schritt der Niederschrift in Abschnitt 2 folgt aus dem, was dort angegeben ist; ich habe keine Stelle gefunden, die nicht folgt. Gebraucht wird nur (SC). Es folgt sogar mehr: dim V_1 ≤ 2e für den größeren Raum V_1 = {v ∈ J : a_1·v ∈ J, a_1²·v ∈ J} (Zusatz A-Z1).
- **Ungleichung (B), n = 3:** Jeder Schritt in Abschnitt 3 folgt; gebraucht werden (SC) und (FE).
- **Allgemeines n ≥ 3:** Beide Beweise gelten wörtlich mit 3 → n, also mit e = Σ_t rk α_t − 2nm, δ = dim K″ − nm und den Räumen aus Abschnitt 5. Kein Schritt braucht eine andere Zahl außer 3m → nm und 6m → 2nm, keiner bleibt offen.
- **Lean:** Die Grundlagen (Brent-Gruppen, (D), (C′), K^r = K″ + b_0·K′, Faserzerlegung eines 𝒜-Moduls) liegen für n = 3 und allgemeines m, r vor. Die eigentlichen Schritte beider Beweise und die Begriffe e, δ (als Zahl), η, M = 𝒜·K′ **fehlen** in Lean. Für n ≥ 4 fehlt fast alles.
- **Gegenprobe:** 240 Rechnungen an den vier gespeicherten Verfahren und an daraus gebauten längeren Verfahren, kein Verstoß. Bei den gespeicherten Verfahren selbst ist überall e = 0 und V_0 = 0; die Gegenprobe hat dort wenig Biss (Abschnitt 6.2).

---

## 1. Lage und Bezeichnungen (n = 3)

### 1.1 Verfahren

K ist ein beliebiger Körper, m ≥ 1, r ≥ 0. Ein **Verfahren der Länge r für ⟨3,2,m⟩ über K** besteht aus Linearformen α_t auf K^{3×2}, Linearformen β_t auf K^{2×m} und Matrizen C_t ∈ K^{3×m} (t = 1, …, r) mit AB = Σ_t α_t(A)·β_t(B)·C_t für alle A, B. Gleichwertig sind die **Brent-Gleichungen** Σ_t α_t(e_{ij})·β_t(e_{kl})·C_t = e_{ij}·e_{kl} für Matrixeinheiten (rechts e_{il} ∈ K^{3×m}, falls j = k, sonst 0). Die **Koeffizientenmatrix** von α_t ist (α_t(e_{ij}))_{ij} ∈ K^{3×2}; ihr Rang heißt **rk α_t**.

Vektoren in K^r werden punktweise multipliziert: (x·y)(t) = x(t)·y(t). Für einen Unterraum X ⊆ K^r und x ∈ K^r ist x·X = {x·v : v ∈ X} und x^{-1}X := {v ∈ K^r : x·v ∈ X}.

### 1.2 Die Bedingungen

- **(SC)** α_t(e_00) = 1 für alle t.
- **(FE)** Sind t ≠ t′ und ξ(t) = ξ(t′) (siehe 1.4), dann ist α_t = α_{t′}, oder rk α_t = rk α_{t′} = 1.
- (SN2) kommt in keinem Schritt unten vor.

### 1.3 Vektoren und Räume

| Zeichen | Bedeutung |
|---|---|
| a_i, b_i (i = 0, 1, 2) | a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}); unter (SC) ist a_0 = 1 (Vektor aus Einsen) |
| p_k, q_k (k = 1, …, m) | p_k(t) = β_t(e_{0k}), q_k(t) = β_t(e_{1k}) |
| c_i (i = 1, 2) | c_i = b_i − a_i·b_0 |
| W | W : K^r → K^{3×m}, W(v) = Σ_t v(t)·C_t |
| **K′** | ker W; p := dim K′ |
| **J** | span{q_1, …, q_m} |
| U | {x ∈ K^{2×m} : Zeile 0 von x ist null} |
| f_i (i = 0, 1, 2) | f_i(x)(t) = α_t(e_{i0})·β_t(x) für x ∈ K^{2×m} |
| N | {x ∈ U : f_1(x) ∈ J und f_2(x) ∈ J} (Yangs ker H) |
| **Ŝ** | {x ∈ N : f_1(x) ∈ f_0(N) und f_2(x) ∈ f_0(N)} |
| **D_N** | f_0(N) |
| **V_0** | f_0(Ŝ) |
| π, κ | π : J → K^r linear mit π(q_k) = p_k (wohldefiniert, weil die q_k unabhängig sind, G3); κ(j) := π(j) − b_0·j |
| **Y**, Ω | Y = {t : rk α_t = 1}, Ω = {t : rk α_t = 2} |
| **e** | Σ_t rk α_t − 6m (der Überschuss) |
| **K″** | K′ + a_1·K′ + a_2·K′ |
| **δ** (Zahl) | dim K″ − 3m |
| 𝒜 | Polynomring K[x_1, x_2]; f ∈ 𝒜 wirkt auf K^r durch (f·v)(t) = f(a_1(t), a_2(t))·v(t) |
| 𝒜-Modul | Unterraum X ⊆ K^r mit a_1·X ⊆ X und a_2·X ⊆ X |
| **M** | 𝒜·K′, der kleinste 𝒜-Modul, der K′ enthält (= Σ_{d ≥ 0} Σ_{i+j=d} a_1^i a_2^j·K′) |
| **η** | dim M − dim K″ (≥ 0, weil K″ ⊆ M) |
| ξ(t), T_ξ, Π | ξ(t) = (a_1(t), a_2(t)) ∈ K²; Π = Menge der verschiedenen ξ(t); Faser T_ξ = {t : ξ(t) = ξ} |
| χ_ξ | ein Polynom in 𝒜 mit χ_ξ(ξ) = 1 und χ_ξ(ξ′) = 0 für ξ′ ∈ Π, ξ′ ≠ ξ (G7) |
| K^X | {v ∈ K^r : v(t) = 0 für t ∉ X} für X ⊆ {1, …, r} |
| J³_0, Θ | J³_0 = {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1·j_1 + a_2·j_2 = 0}; Θ(j_0, j_1, j_2) = b_0·j_0 + b_1·j_1 + b_2·j_2 |

### 1.4 Grundtatsachen G1 bis G7

In G1 bis G7 ist das Verfahren eines der Länge r für ⟨3,2,m⟩ über K mit (SC); m, r beliebig.

**G1 (Ränge).** a_0 = 1. Jedes rk α_t ist 1 oder 2, und rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0.
*Beweis [H].* a_0(t) = α_t(e_00) = 1. Die Koeffizientenmatrix hat die Spalten (1, a_1(t), a_2(t))ᵀ und (b_0(t), b_1(t), b_2(t))ᵀ; die erste ist ≠ 0, also Rang 1 oder 2. Rang 1 genau dann, wenn die zweite Spalte b_0(t) mal die erste ist, also b_i(t) = a_i(t)·b_0(t) für i = 1, 2, also c_1(t) = c_2(t) = 0. ∎

**G2 (Brent in Vektoren).** Für alle i ∈ {0,1,2}, k: W(a_i·q_k) = 0, W(b_i·p_k) = 0, W(a_i·p_k) = W(b_i·q_k) = e_{ik} ∈ K^{3×m}.
*Beweis [H].* Brent-Gleichungen mit e_{i0}e_{1k} = 0, e_{i1}e_{0k} = 0, e_{i0}e_{0k} = e_{ik}, e_{i1}e_{1k} = e_{ik}; links steht jeweils W des punktweisen Produkts. ∎

**G3 (J, K′ und (D)).** (i) Die q_k sind linear unabhängig, dim J = m. (ii) W ist surjektiv, p = dim K′ = r − 3m. (iii) J ⊆ K′ und a_i·J ⊆ K′ (i = 0, 1, 2). (iv) **(D)** K′ + span{b_i·q_k : i, k} = K^r. (v) Sind j_0, j_1, j_2 ∈ J und b_0·j_0 + b_1·j_1 + b_2·j_2 ∈ K′, dann j_0 = j_1 = j_2 = 0.
*Beweis [H].* (v) Schreibe j_i = Σ_k y_{ik}·q_k. Nach G2 ist W(Σ_i b_i·j_i) = Σ y_{ik}·e_{ik}; ist das 0, dann alle y_{ik} = 0. (i) folgt aus (v) mit j_1 = j_2 = 0. (ii) Die e_{ik} = W(b_i·q_k) liegen im Bild, Rangsatz. (iii) W(a_i·q_k) = 0 und a_0 = 1. (iv) Für v ∈ K^r ist v − Σ_{i,k} W(v)_{ik}·b_i·q_k ∈ K′. ∎

**G4 (Folgerungen für j ∈ J).** Für j ∈ J und i ∈ {0,1,2}: b_i·π(j) ∈ K′; a_i·π(j) − b_i·j ∈ K′; κ(j) ∈ K′; und **(C′)** c_i·j − a_i·κ(j) ∈ K′ für i = 1, 2.
*Beweis [H].* Lineare Fortsetzung von G2 (j = Σ y_k q_k, π(j) = Σ y_k p_k). Mit i = 0, a_0 = 1: π(j) − b_0·j = κ(j) ∈ K′. Für i = 1, 2 ist b_i = c_i + a_i·b_0, also a_i·π(j) − b_i·j = a_i·κ(j) − c_i·j. ∎

**G5 (D_N und V_0 in J-Form).** f_0 ist auf U injektiv mit f_0(U) = J, f_i(x) = a_i·f_0(x), und
 D_N = J ∩ a_1^{-1}J ∩ a_2^{-1}J, V_0 = D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N.
*Beweis [H].* Unter (SC) ist f_0(x)(t) = β_t(x); für x ∈ U mit Zeile 1 gleich y ist das Σ_k y_k q_k(t). Injektiv nach G3 (i). f_i(x)(t) = a_i(t)·β_t(x). Die beiden Gleichungen sind die Definitionen von N und Ŝ, mit f_0 übertragen. ∎

**G6 (Überschuss).** e = 2p − |Y|.
*Beweis [H].* Nach G1 ist Σ_t rk α_t = |Y| + 2(r − |Y|) = 2r − |Y|, und 2p = 2r − 6m nach G3 (ii). ∎

**G7 (Fasern eines 𝒜-Moduls).** Zu jedem ξ ∈ Π gibt es χ_ξ ∈ 𝒜 wie in 1.3; χ_ξ·v ist der Vektor, der auf T_ξ gleich v und sonst 0 ist. Ist X ein 𝒜-Modul und X_ξ := χ_ξ·X, dann ist X_ξ = X ∩ K^{T_ξ} und X = ⊕_{ξ∈Π} X_ξ, also dim X = Σ_ξ dim X_ξ.
*Beweis [H].* Für ξ′ ≠ ξ in Π wähle eine Koordinate s mit ξ_s ≠ ξ′_s; χ_ξ := Π_{ξ′≠ξ} (x_s − ξ′_s)/(ξ_s − ξ′_s). Weil X ein 𝒜-Modul ist, ist χ_ξ·X ⊆ X ∩ K^{T_ξ}; umgekehrt ist v = χ_ξ·v für v ∈ K^{T_ξ}. v = Σ_ξ χ_ξ·v, und die Träger sind disjunkt. ∎

---

## 2. Lemma (A) für n = 3

### 2.1 Wortlaut

**Lemma (A).** Sei K ein Körper, m ≥ 1, r ≥ 0, und sei ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC) gegeben. Dann gilt

  **dim V_0 ≤ 2e**, mit V_0 = f_0(Ŝ) und e = Σ_t rk α_t − 6m.

(SN2) und (FE) werden nicht vorausgesetzt. Aus 2e ≤ 3e folgt auch die schwächere Fassung dim V_0 ≤ 3e.

### 2.2 Beweis in Schritten

Abkürzungen: a := a_1, b := b_0, c := c_1. Es ist b_1 = a·b + c. Setze **D_1 := J ∩ a^{-1}J** = {h ∈ J : a·h ∈ J}. Nach G5 ist D_N ⊆ D_1.

**A1.** Sei Ψ : K′ × K′ → K^Y, Ψ(u, s) := (b·u − s)|_Y (Einschränkung auf die Koordinaten in Y). Ψ ist surjektiv.
*Folgt aus:* G3 (iii), (iv), G1. *Rechnung [H]:* Das Bild enthält (−s)|_Y für alle s ∈ K′, also K′|_Y. Für j ∈ J und i ∈ {0,1,2} ist a_i·j ∈ K′ (G3 (iii)); also enthält das Bild (b·a_i·j)|_Y. Auf Y ist c_1 = c_2 = 0 (G1), also b_i = a_i·b dort, also (b_i·j)|_Y = (b·a_i·j)|_Y (für i = 0 wegen a_0 = 1 ohnehin). Also enthält das Bild (K′ + Σ_i b_i·J)|_Y = (K^r)|_Y = K^Y nach (D).

**A2.** D := ker Ψ = {(u, s) ∈ K′ × K′ : (b·u − s)|_Y = 0} hat **dim D = e**.
*Folgt aus:* A1, Rangsatz, G6. dim D = 2p − |Y| = e. (Insbesondere ist e ≥ 0.)

**A3.** Für h ∈ D_1 sei
  u(h) := π(a·h) − a·π(h) + c·h,  s(h) := b·π(a·h) − b_1·π(h).
Beide sind wohldefiniert (h ∈ J und a·h ∈ J, also ist π auf beide anwendbar) und linear in h.
*Folgt aus:* Definition von D_1 und π.

**A4.** Für h ∈ D_1 ist u(h) ∈ K′ und s(h) ∈ K′.
*Folgt aus:* G4. *Rechnung [H]:* π(a·h) = κ(a·h) + b·a·h und a·π(h) = a·κ(h) + a·b·h, also
  u(h) = κ(a·h) + (c·h − a·κ(h)).
κ(a·h) ∈ K′ nach G4 (weil a·h ∈ J), c·h − a·κ(h) ∈ K′ nach (C′) (weil h ∈ J). s(h) = b_0·π(a·h) − b_1·π(h) ∈ K′, weil b_0·π(j) und b_1·π(j) für j ∈ J in K′ liegen (G4).

**A5.** Sei G : K′ × K′ → K^r, G(u, s) := b·u − s. Für h ∈ D_1 gilt
  **G(u(h), s(h)) = c·(π(h) + b·h)**,
und daher F(h) := (u(h), s(h)) ∈ D. F : D_1 → D ist linear.
*Folgt aus:* A3, A4, b_1 = a·b + c, G1. *Rechnung [H]:* b·u(h) − s(h) = b·π(a·h) − a·b·π(h) + b·c·h − b·π(a·h) + b_1·π(h) = (b_1 − a·b)·π(h) + b·c·h = c·π(h) + c·b·h. Auf Y ist c = c_1 = 0 (G1), also verschwindet G(F(h)) auf Y.

**A6.** Für v ∈ V_0 liegen v und a·v in D_1, und
  **c²·v = c·u(v) + a·G(F(v)) − G(F(a·v))**.
*Folgt aus:* G5 (V_0 ⊆ D_N, a·V_0 ⊆ D_N ⊆ D_1), A5. *Rechnung [H]:*
 c·u(v) = c·π(a·v) − a·c·π(v) + c²·v,
 a·G(F(v)) = a·c·π(v) + a·b·c·v,
 G(F(a·v)) = c·π(a·v) + b·c·a·v.
Summe der ersten beiden minus der dritten: c²·v.

**A7.** Setze Λ : D → K^r, Λ(u, s) := c·u + a·G(u, s). Dann ist c²·v = Λ(F(v)) − G(F(a·v)) ∈ Λ(D) + G(D) für v ∈ V_0, also
  **c²·V_0 ⊆ Λ(D) + G(D)** und dim(c²·V_0) ≤ 2·dim D = 2e.
*Folgt aus:* A6, A2. Λ und G sind linear auf D.

**A8.** Für h ∈ D_1 mit c·h = 0 ist h = 0.
*Folgt aus:* G3 (v). *Rechnung [H]:* b_0·(a·h) + b_1·(−h) + b_2·0 = (a·b − b_1)·h = −c·h = 0 ∈ K′, mit a·h, −h, 0 ∈ J. Nach G3 (v) ist −h = 0. (Gleichwertig: (a·h, −h, 0) ∈ J³_0 und Θ(a·h, −h, 0) = −c·h; Θ ist auf J³_0 injektiv.)

**A9.** Multiplikation mit c² ist auf V_0 injektiv, also **dim V_0 = dim(c²·V_0) ≤ 2e**.
*Folgt aus:* A8, A7. *Rechnung [H]:* Ist c²·v = 0, dann c(t)²·v(t) = 0 für alle t; in einem Körper folgt c(t)·v(t) = 0, also c·v = 0, also v = 0 nach A8 (v ∈ V_0 ⊆ D_1). ∎

### 2.3 Zusätze (von mir, mit demselben Beweis)

**A-Z1.** Sei V_1 := {v ∈ J : a_1·v ∈ J, a_1²·v ∈ J} = D_1 ∩ a_1^{-1}D_1. Unter (SC) ist **dim V_1 ≤ 2e**. Es ist V_0 ⊆ V_1 (G5), also ist das Lemma (A) ein Sonderfall.
*Grund [H]:* A6 braucht von v nur v ∈ D_1 und a·v ∈ D_1, A9 nur v ∈ D_1. Beides gilt für v ∈ V_1.

**A-Z2.** Dasselbe gilt mit (a_2, c_2) an Stelle von (a_1, c_1), und allgemeiner für ℓ := λ_1·a_1 + λ_2·a_2, c_ℓ := λ_1·c_1 + λ_2·c_2, b_ℓ := λ_1·b_1 + λ_2·b_2 = ℓ·b_0 + c_ℓ mit (λ_1, λ_2) ≠ (0, 0): dim{v ∈ J : ℓ·v ∈ J, ℓ²·v ∈ J} ≤ 2e.
*Grund [H]:* In A3 bis A6 steht b_ℓ für b_1; A4 benutzt G4 und (C′) linear kombiniert; A5 benutzt nur b_ℓ = ℓ·b + c_ℓ und c_ℓ = 0 auf Y. In A8 ist b_0·(ℓ·h) − λ_1·b_1·h − λ_2·b_2·h = −c_ℓ·h; aus c_ℓ·h = 0 folgt nach G3 (v) λ_1·h = λ_2·h = 0, also h = 0.

Die Zusätze werden für (A) und (B) nicht gebraucht.

### 2.4 Lean-Gegenstücke zu Lemma (A)

Alle Lean-Namen mit Datei unter `lean/YangBounds/`. Die Sätze gelten in Lean nur für `BilinearAlgorithm K 3 2 m r` (n = 3), aber für beliebige m, r. Wortlaut gekürzt auf den benutzten Teil, wörtlich aus der Datei.

| Schritt | Lean-Gegenstück |
|---|---|
| G1 | `FamBasics.lean`, `Fam.scaled_basics_gen`, Teile 4 und 5: `(∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧ (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0)`; `a_0 = 1`: `Fam.basics_aVec_zero` (`aVec alg 0 = 1`) |
| G2 | `S4BedingterAusschluss.lean`, `W_bq` (`Wmap alg (bVec alg i * qVec alg k) = unitMatrix i k`); die übrigen drei Gleichungen stecken in `FamBrent.lean`, `Fam.brent_groups_gen`, Teile 1 bis 3: `aVec alg i * qVec alg k ∈ Kprime alg`, `bVec alg i * pVec alg k ∈ Kprime alg`, `aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg` |
| G3 (i) | `S8KppAnwendung.lean`, `S8.qVec_linearIndependent` (`LinearIndependent K (qVec alg)`, ohne (SC)) und `S8.finrank_Jspace` (`finrank K (Jspace alg) = m`) |
| G3 (ii) | `K327Decomp.lean`, `K327.decomp_W_surjective` (`Function.Surjective (Wmap alg)`) und `K327.decomp_finrank_Kprime` (`finrank K (Kprime alg) + 3 * m = r`), beide für allgemeines m, r |
| G3 (iii) | `Fam.brent_groups_gen`, Teil 6: `Jspace alg ≤ Kprime alg`; `S4BedingterAusschluss.lean`, `aVec_mul_mem_Kprime` (`aVec alg i * j ∈ Kprime alg` für `j ∈ Jspace alg`) |
| G3 (iv) | `Fam.brent_groups_gen`, Teil 5: `Kprime alg ⊔ Submodule.span K (Set.range fun ik : Fin 3 × Fin m => bVec alg ik.1 * qVec alg ik.2) = ⊤`; ebenso `K327.decomp_Kprime_sup_span` |
| G3 (v) | `K327Decomp.lean`, `K327.decomp_W_Theta_eq_zero`: `(hj : ∀ i, j i ∈ Jspace alg) (h : Wmap alg (∑ i, bVec alg i * j i) = 0) : j = 0`; dazu `Fam.brent_groups_gen`, Teil 4 (lineare Unabhängigkeit der Klassen `(Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)`) |
| G4 | `Fam.brent_groups_gen`, Teile 7 bis 10: `∀ y, kappa alg y ∈ Kprime alg`; `bVec alg i * piv alg y ∈ Kprime alg`; `aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg`; `∀ i ≠ 0, cVec alg i * jv alg y - aVec alg i * kappa alg y ∈ Kprime alg` |
| G5 | `FamBasics.lean`, `Fam.spaces_gen`, Teile 4 und 5: `(YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = f0N alg` und `(YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) = V0 alg`; Injektivität: Teil 6 (`finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p`); `f_i = a_i·f_0`: `Fam.basics_phi_eq'` |
| G6 | **fehlt** (keine Lean-Aussage über Σ_t rk α_t oder über e) |
| A1 | **fehlt** (die Zutaten G1, G3 (iii), (iv) liegen vor; die Surjektivität von Ψ nicht) |
| A2 | **fehlt** (D ist in Lean nicht definiert) |
| A3 | **fehlt** (u(h), s(h) nicht definiert; siehe Abweichung 4 in Abschnitt 4 zu π, κ in Koordinaten) |
| A4 | **fehlt** als Aussage; die beiden Zutaten sind `Fam.brent_groups_gen`, Teile 7, 8 und 10 (Zeile G4) |
| A5 | **fehlt** (reine Rechnung; `cVec` ist `bVec alg i - aVec alg i * bVec alg 0`, `S4BedingterAusschluss.lean`) |
| A6 | **fehlt** (reine Rechnung); V_0 ⊆ D_N und a_i·V_0 ⊆ D_N: `FamV0.lean`, `Fam.famV0_V0_le_f0N` (`V0 alg ≤ f0N alg`) und `Fam.famV0_subP1_le` (`subP1 alg (V0 alg) ≤ f0N alg`) |
| A7 | **fehlt** |
| A8 | **fehlt** als Aussage; Zutat G3 (v) (`K327.decomp_W_Theta_eq_zero`). Die Fassung über J³_0: `FamBrent.lean`, `Fam.decomp_gen`, Teile 3 und 4: `∀ j ∈ J30 alg, Theta alg j = cVec alg 1 * j 1 + cVec alg 2 * j 2` und `Set.InjOn (Theta alg) (J30 alg)` |
| A9 | **fehlt** |
| Lemma (A) | **fehlt** |
| A-Z1, A-Z2 | **fehlt** |

---

## 3. Ungleichung (B) für n = 3

### 3.1 Wortlaut

**Ungleichung (B).** Sei K ein Körper, m ≥ 1, r ≥ 0, und sei ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC) und (FE) gegeben. Mit δ = dim K″ − 3m, M = 𝒜·K′ und η = dim M − dim K″ gilt

  **e ≤ 2δ + 2η**, gleichwertig **2r − |Y| ≤ 2·dim M**.

(SN2) wird nicht vorausgesetzt.

### 3.2 Beweis in Schritten

**B1.** K^r = K″ + b_0·K′.
*Folgt aus:* (D), G3 (iii), G4 (C′). *Rechnung [H]:* Nach (D) ist K^r = K′ + Σ_{i=0}^{2} b_i·J. b_0·J ⊆ b_0·K′. Für i = 1, 2 und j ∈ J ist b_i·j = c_i·j + b_0·(a_i·j); c_i·j ∈ a_i·κ(j) + K′ ⊆ K″ nach (C′) und G4, a_i·j ∈ K′, also b_0·(a_i·j) ∈ b_0·K′. Mit K′ ⊆ K″ folgt die Gleichung.

**B2.** K″ ⊆ M, M ist ein 𝒜-Modul, also K^r = M + b_0·M.
*Folgt aus:* Definition von M, B1.

**B3.** Für ξ ∈ Π sei M_ξ := χ_ξ·M. Dann ist M_ξ = M ∩ K^{T_ξ}, M = ⊕_ξ M_ξ und dim M = Σ_ξ dim M_ξ.
*Folgt aus:* G7 mit X = M.

**B4.** Für jedes ξ ∈ Π ist K^{T_ξ} = M_ξ + b_0·M_ξ, also |T_ξ| ≤ 2·dim M_ξ.
*Folgt aus:* B2, B3. *Rechnung [H]:* Multiplikation mit χ_ξ: K^{T_ξ} = χ_ξ·K^r = χ_ξ·M + χ_ξ·b_0·M = M_ξ + b_0·(χ_ξ·M) = M_ξ + b_0·M_ξ (punktweise Produkte vertauschen). dim(b_0·M_ξ) ≤ dim M_ξ.

**B5.** Enthält T_ξ ein t ∈ Ω, dann ist α_{t′} = α_t für alle t′ ∈ T_ξ; insbesondere ist b_0 auf T_ξ konstant und T_ξ ⊆ Ω. Sonst ist T_ξ ⊆ Y.
*Folgt aus:* (FE), G1. *Rechnung [H]:* Für t′ ∈ T_ξ, t′ ≠ t, gibt (FE) α_{t′} = α_t oder rk α_t = rk α_{t′} = 1; das Zweite ist wegen rk α_t = 2 ausgeschlossen. Gleiche Formen haben gleiche b_0-Werte und gleichen Rang.

**B6.** Liegt T_ξ in Ω, dann ist |T_ξ| = dim M_ξ.
*Folgt aus:* B4, B5. *Rechnung [H]:* b_0 ist auf T_ξ gleich einer Zahl β, also b_0·M_ξ = β·M_ξ ⊆ M_ξ und K^{T_ξ} = M_ξ, also |T_ξ| = dim M_ξ.

**B7.** r − dim M ≤ |Y|/2.
*Folgt aus:* B3 bis B6. *Rechnung [H]:* Die Fasern zerlegen {1, …, r}, jede liegt in Y oder in Ω (B5). r − dim M = Σ_ξ (|T_ξ| − dim M_ξ). Für T_ξ ⊆ Ω ist der Summand 0 (B6), für T_ξ ⊆ Y ist er ≤ |T_ξ| − |T_ξ|/2 = |T_ξ|/2 (B4). Summe ≤ |Y|/2.

**B8.** e ≤ 2δ + 2η.
*Folgt aus:* B7, G6, G3 (ii). *Rechnung [H]:* e = 2p − |Y| = 2r − 6m − |Y| ≤ 2·dim M − 6m = 2(dim K″ − 3m) + 2(dim M − dim K″) = 2δ + 2η. ∎

### 3.3 Lean-Gegenstücke zu Ungleichung (B)

| Schritt | Lean-Gegenstück |
|---|---|
| B1 | `FamBrent.lean`, `Fam.decomp_gen`, Teil 1: `Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊤` |
| B2 | **fehlt** (M ist nicht definiert; `K327Defs.lean`, `K327.IsAModule` gibt den Begriff 𝒜-Modul: `∀ x ∈ M, aVec alg 1 * x ∈ M ∧ aVec alg 2 * x ∈ M`) |
| B3 | `K327Fibers.lean`, `K327.fiber_decomposition` (für jeden Unterraum `M` mit `hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M`), Teile 3 bis 5: `M.map (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) = M ⊓ KOn (fiberSet a₁ a₂ ξ)`, `M = (⨆ ξ : Fin 2 → K, M ⊓ KOn (fiberSet a₁ a₂ ξ))`, `iSupIndep (fun ξ : Fin 2 → K => M ⊓ KOn (fiberSet a₁ a₂ ξ))`; die Dimensionssumme in Teil 6 (`finrank K (M.map (onSet X)) = ∑ ξ ∈ X.image (pointOf a₁ a₂), finrank K ↥(M ⊓ KOn (fiberSet a₁ a₂ ξ))` für Vereinigungen X von Fasern). Interpolation: `K327Fibers.lean`, `K327.interpolation` |
| B4 | **fehlt** als allgemeine Aussage. Für die Gleichheitsfamilie mit M = K″ steht die Gleichung `(fiber alg ξ).card = 2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))` für Fasern in Y in `FamSatzG.lean`, `Fam.satzG_G0_G3_fam` (nur m = 5k + 2, r = 24k + 10, mit (SN2)) |
| B5 | **fehlt** als allgemeine Aussage. Für die Gleichheitsfamilie: `Fam.satzG_G0_G3_fam`, Teile 1 und 2 (`∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg)` und `∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' → alg.alpha t = alg.alpha t'`) |
| B6 | **fehlt** |
| B7 | **fehlt** |
| B8 | **fehlt** |
| Ungleichung (B) | **fehlt** |

---

## 4. Begriffe: Lean-Gegenstück und Abweichungen

| Begriff | Lean-Gegenstück (Datei unter `lean/YangBounds/`) | Abweichung |
|---|---|---|
| Verfahren | `Basic.lean`, `BilinearAlgorithm K n l m r` (Felder `alpha`, `beta`, `coeff`, `correct : A * B = ∑ k, (alpha k A * beta k B) • coeff k`) | C_t heißt `coeff t` |
| rk α_t | `(coeffMat (alg.alpha t)).rank`, `K327Defs.lean` | – |
| (SC) | `K327Defs.lean`, `K327.Scaled`: `∀ t, alg.alpha t (unitMatrix 0 0) = 1` | nur n = 3 |
| (FE) | `K327Defs.lean`, `K327.FiberProp` | nur n = 3; Wortlaut wie 1.2 |
| a_i, b_i, p_k, q_k, c_i | `S4BedingterAusschluss.lean`: `aVec`, `bVec`, `pVec`, `qVec`, `cVec` | Indizes ab 0 (k = 0, …, m−1); `cVec alg 0 = 0` ist mit erklärt |
| W, K′ | `S4BedingterAusschluss.lean`: `Wmap`, `Kprime` (= `LinearMap.ker (Wmap alg)`) | – |
| J | `S4BedingterAusschluss.lean`, `Jspace` (= span `qVec`); daneben `YangN3Teil3.lean`, `YangN3Teil3.J` (= Bild von `φ alg 0`), gleich unter (SC) nach `Fam.basics_J_eq` | zwei Fassungen |
| U, f_i | `YangN3Teil3.lean`: `YangN3Teil3.f`, `YangN3Teil3.emb`, `YangN3Teil3.φ` (= `f` auf U, in Koordinaten y ∈ K^m) | U wird durch y ∈ K^m beschrieben (Zeile 1 = y) |
| N, Ŝ | `YangN3Teil3.lean`: `YangN3Teil3.N` (= `ker H`), `YangN3Teil3.Ssub` | Unterräume von K^m (Koordinaten), nicht von K^{2×m} |
| D_N = f_0(N) | `S8KppAnwendung.lean`, `S8.f0N`: `Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2))` | in J-Form (G5); Gleichheit mit dem Bild von N: `Fam.spaces_gen`, Teil 4 |
| V_0 = f_0(Ŝ) | `FamDefs.lean`, `Fam.V0`: `f0N alg ⊓ (f0N alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓ (f0N alg).comap (LinearMap.mulLeft K (aVec alg 2))` | in J-Form; Gleichheit mit dem Bild von Ŝ: `Fam.spaces_gen`, Teil 5 |
| D_1, V_1 | **fehlt** | – |
| π, κ | `K327Defs.lean`: `K327.piv alg y = ∑ k, y k • pVec alg k`, `K327.kappa alg y = piv alg y - bVec alg 0 * jv alg y`, `K327.jv alg y = ∑ k, y k • qVec alg k` | **Abweichung 4:** in Lean auf Koordinaten y ∈ K^m statt auf j ∈ J erklärt; für π(a·h) braucht man die Koordinaten von a·h, die Lean nicht bereitstellt. Außerdem gibt es `S8KppDimBound.lean`, `S8.kappa`, eine **andere** Abbildung gleichen Namens |
| Y, Ω | `K327Defs.lean`: `K327.Yset`, `K327.Om` | – |
| **e** | **fehlt** | **Abweichung 1:** In `lean/prosa/s5_327_kette.md`, K-23, und in den Lean-Dateien zu 3×2×7 (`K327CaseE2*`, `K327CaseE3*`) bezeichnet e eine **andere** Zahl, e = dim(w·P_2) − 3. Hier ist e = Σ_t rk α_t − 6m |
| K″ | `K327Defs.lean`, `K327.Kpp` (= `Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 2))`) | – |
| **δ** (Zahl) | **fehlt** | **Abweichung 2:** `FamDefs.lean`, `Fam.delta` ist eine **lineare Abbildung** (K^r)³ → (K^r)³, h ↦ (a_1h_0 + a_2h_1, −h_0 + a_2h_2, −h_1 − a_1h_2), nicht die Zahl dim K″ − 3m |
| 𝒜, f·v | `S4BedingterAusschluss.lean`, `ev a₁ a₂ P` (Auswertung eines `MvPolynomial (Fin 2) K` an den a-Punkten) | – |
| 𝒜-Modul | `K327Defs.lean`, `K327.IsAModule` | – |
| **M = 𝒜·K′** | **fehlt** | – |
| **η** | **fehlt** | – |
| ξ(t), T_ξ, χ_ξ | `K327Defs.lean`: `K327.aPoint`, `K327.fiber`, `K327.chi`; allgemein `pointOf`, `fiberSet`, `fiberInd` | `chi` ist der Indikatorvektor χ_ξ·1, nicht das Polynom |
| K^X | `K327Defs.lean`, `K327.KOn` | – |
| J³_0, Θ | `K327Defs.lean`: `K327.J30`, `K327.Theta` | – |
| D, F, G, Λ, u(h), s(h) | **fehlt** | **Abweichung 3:** In `erkundung/astra-erweiterung/openrouter/antwort.md` heißt s(h) „t(h)“; hier umbenannt, weil t der Index ist |

---

## 5. Allgemeines n ≥ 3

### 5.1 Bezeichnungen für ⟨n,2,m⟩

Ein Verfahren der Länge r für ⟨n,2,m⟩ besteht aus Linearformen α_t auf K^{n×2}, β_t auf K^{2×m} und C_t ∈ K^{n×m}. (SC) und (FE) lauten wörtlich wie in 1.2. Es ist i ∈ {0, …, n−1} statt {0, 1, 2}:

- a_i, b_i (i = 0, …, n−1), c_i = b_i − a_i·b_0 (i = 1, …, n−1), p_k, q_k, W : K^r → K^{n×m}, K′ = ker W, J = span{q_k} wie in 1.3.
- ξ(t) := (a_1(t), …, a_{n−1}(t)) ∈ K^{n−1}; 𝒜 := K[x_1, …, x_{n−1}], wirkt durch Auswertung an ξ(t).
- **K″_n** := K′ + a_1·K′ + … + a_{n−1}·K′; **M_n** := 𝒜·K′.
- **D_N^{(n)}** := {g ∈ J : a_i·g ∈ J für i = 1, …, n−1}; **V_0^{(n)}** := {g ∈ D_N^{(n)} : a_i·g ∈ D_N^{(n)} für i = 1, …, n−1}. (Mit f_0 übertragen sind das die Bilder von N^{(n)} := {x ∈ U : f_i(x) ∈ J für alle i ≥ 1} und Ŝ^{(n)} := {x ∈ N^{(n)} : f_i(x) ∈ f_0(N^{(n)}) für alle i ≥ 1}; für n = 3 sind das N und Ŝ aus 1.3. Ob diese Räume mit Objekten aus Yangs Beweis für n = 4 übereinstimmen, habe ich nicht untersucht.)
- **e_n** := Σ_t rk α_t − 2nm; **δ_n** := dim K″_n − nm; **η_n** := dim M_n − dim K″_n.

### 5.2 Die Aussagen im Wortlaut

**Lemma (A_n).** Sei K ein Körper, n ≥ 3, m ≥ 1, r ≥ 0, und sei ein Verfahren der Länge r für ⟨n,2,m⟩ über K mit (SC) gegeben. Dann gilt dim V_0^{(n)} ≤ 2·e_n. Stärker: dim{v ∈ J : a_1·v ∈ J, a_1²·v ∈ J} ≤ 2·e_n.

**Ungleichung (B_n).** Sei K ein Körper, n ≥ 3, m ≥ 1, r ≥ 0, und sei ein Verfahren der Länge r für ⟨n,2,m⟩ über K mit (SC) und (FE) gegeben. Dann gilt e_n ≤ 2·δ_n + 2·η_n, gleichwertig 2r − |Y| ≤ 2·dim M_n.

### 5.3 Was sich in jedem Schritt ändert

| Schritt | für allgemeines n |
|---|---|
| G1 | wörtlich mit „c_1(t) = … = c_{n−1}(t) = 0“ statt „c_1(t) = c_2(t) = 0“. Die erste Spalte (1, a_1(t), …, a_{n−1}(t))ᵀ ist ≠ 0 |
| G2 | wörtlich, i ∈ {0, …, n−1}, e_{ik} ∈ K^{n×m} |
| G3 | wörtlich bis auf die Zahl: (ii) dim K′ = r − **nm**; (iv) K′ + span{b_i·q_k : i < n, k} = K^r; (v) mit j_0, …, j_{n−1} |
| G4 | wörtlich, (C′) für i = 1, …, n−1 |
| G5 | wörtlich mit D_N^{(n)}, V_0^{(n)} |
| G6 | e_n = 2·dim K′ − |Y|; Rechnung mit 2r − 2nm statt 2r − 6m |
| G7 | wörtlich mit Punkten in K^{n−1}; χ_ξ wie dort über eine trennende Koordinate s ∈ {1, …, n−1} |
| A1 | wörtlich; auf Y ist b_i = a_i·b_0 für alle i < n (G1), (D) mit allen i < n |
| A2 | wörtlich: dim D = 2·dim K′ − |Y| = e_n |
| A3 bis A7 | **wörtlich**; sie benutzen nur a_1, b_0, b_1, c_1 |
| A8 | wörtlich mit G3 (v) für n Summanden (j_0 = a·h, j_1 = −h, alle übrigen 0) |
| A9 | wörtlich; V_0^{(n)} ⊆ D_1 |
| A-Z1, A-Z2 | wörtlich; in A-Z2 jede Linearkombination ℓ = Σ_{i≥1} λ_i·a_i mit λ ≠ 0 |
| B1 | wörtlich: K^r = K″_n + b_0·K′, mit (C′) für alle i = 1, …, n−1 |
| B2 bis B7 | wörtlich (𝒜 mit n−1 Variablen, Fasern über K^{n−1}) |
| B8 | e_n = 2r − 2nm − |Y| ≤ 2·dim M_n − 2nm = 2δ_n + 2η_n |

Kein Schritt braucht ein anderes Argument. Keiner bleibt offen. Die Zahlen ändern sich nur in G3 (ii), G6 und B8 (3m → nm, 6m → 2nm). Keiner der Schritte benutzt n ≥ 3 (die Rechnungen gehen auch für n = 2 durch; gefragt war n ≥ 3).

### 5.4 Lean für allgemeines n

Für n ≥ 4 **fehlt** jedes Gegenstück der Schritte G1 bis G7, A1 bis A9 und B1 bis B8. Die Sätze in `FamBasics.lean`, `FamBrent.lean`, `K327Decomp.lean`, `K327Fibers.lean`, `S8KppAnwendung.lean` sind nur für `BilinearAlgorithm K 3 2 m r` und für Punkte in `Fin 2 → K` formuliert. Für ⟨d+1, 2, m⟩ gibt es in `YangN4Haupt.lean` (Namensraum `YangBounds.YangN4Haupt`) nur Grundbegriffe: `avec`, `bvec`, `fv` (f_i), `W`, `SN1`, `SN2`, `φ`, `J`, `Kbar`, `Lq`, `Hq`. Ein Gegenstück zu (SC), (FE), a_i, b_i, c_i als Vektoren, K′, K″, D_N^{(n)}, V_0^{(n)}, e_n, δ_n, η_n, M_n und den Brent-Gruppen fehlt dort.

---

## 6. Antwort und Gegenprobe

### 6.1 Antwort auf die Frage „Gelten das Lemma und die Ungleichung, und gelten sie für ⟨n,2,m⟩ mit n ≥ 3?“

Nach der Niederschrift in den Abschnitten 2 und 3 folgt jeder Schritt; ich habe keine Stelle gefunden, an der ein Schritt nicht folgt, und kein Gegenbeispiel. Lemma (A) braucht nur (SC) und gilt in der Fassung dim V_0 ≤ 2e (sogar dim V_1 ≤ 2e, A-Z1); Ungleichung (B) braucht (SC) und (FE). Beide gelten nach Abschnitt 5 für ⟨n,2,m⟩ mit jedem n ≥ 3 in der Fassung (A_n), (B_n) aus 5.2, mit demselben Beweis; nur die Zahlen 3m und 6m werden zu nm und 2nm. Nichts davon hat einen Status über „behauptet“; in Lean liegen nur die Grundlagen für n = 3 vor (Abschnitte 2.4 und 3.3).

### 6.2 Gegenprobe an Verfahren [R]

Programm `erkundung/s10-01/gegenprobe.py` (Python 3, nur Standardbibliothek, exakt über ℚ). Aufruf `python3 erkundung/s10-01/gegenprobe.py 12` (Startwert 20261130), Ausgabe `erkundung/s10-01/gegenprobe-ausgabe.txt`.

Vorgehen: Jedes Verfahren wird mit zufälligen invertierbaren S ∈ GL_n(ℚ), T ∈ GL_2(ℚ) (Einträge in [−3, 3] oder [−2, 2]) umgeformt (α′_t(A) = α_t(SAT), β′_t(B) = β_t(T^{-1}B), C′_t = S^{-1}C_t), so lange, bis alle α′_t(e_00) ≠ 0 sind, und dann skaliert; danach gilt (SC). Die Brent-Gleichungen werden vor und nach der Umformung nachgerechnet. Berechnet werden dim K′, |Y|, e, dim D_N, dim V_0, dim V_1, dim K″, δ, dim M, η, ob (FE) gilt, und die Zwischenschritte A2 (dim D = e), A4 und A5 (u, s ∈ K′, G(F(h)) = 0 auf Y, für eine Basis von V_1), A6 (die Gleichung für c²·v), A8 (c_1 auf D_1 injektiv).

Fälle (je 12 Umformungen, zusammen 240 Zeilen):

- die vier gespeicherten Verfahren `verfahren/3x2x5-r25-hk71.json`, `verfahren/3x2x6-r30-hk71.json`, `verfahren/3x2x7-r35-hk71.json`, `verfahren/4x2x4-r26-s001.json`;
- daraus längere Verfahren durch „Aufspalten“ (ein Produkt α_tβ_tC_t wird durch (α_t + γ)β_tC_t und (−γ)β_tC_t mit zufälligem γ ersetzt; 1 oder 3 Mal), damit e > 0;
- das Standardverfahren der Länge 2nm für ⟨3,2,2⟩, ⟨3,2,3⟩, ⟨4,2,2⟩, auch zweimal aufgespalten;
- ein Interpolationsverfahren der Länge 6m für ⟨3,2,m⟩, m = 1, 2, an den Stellen 0, …, 5 (Bauart nach `erkundung/astra-erweiterung/openrouter/antwort-2.md`, Abschnitt 1, mit P(X) = X(X−1)⋯(X−5) statt X⁶ − X − 1).

Ergebnis (Auszug; alle Werte unabhängig von der Umformung, außer wo angegeben):

| Verfahren | n | m | r | e | dim D_N | dim V_0 | dim V_1 | δ | η | 2δ + 2η |
|---|---|---|---|---|---|---|---|---|---|---|
| 3x2x5-r25-hk71 | 3 | 5 | 25 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3x2x6-r30-hk71 | 3 | 6 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3x2x7-r35-hk71 | 3 | 7 | 35 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 4x2x4-r26-s001 | 4 | 4 | 26 | 0 | 0 | 0 | 0 | 1 | 1 | 4 |
| 3x2x7-r35-hk71, 3 Mal aufgespalten | 3 | 7 | 38 | 8 | 0 | 0 | 0 | 5 | 0 | 10 |
| 4x2x4-r26-s001, 3 Mal aufgespalten | 4 | 4 | 29 | 8 | 0 | 0 | 0 | 6 | 1 | 14 |
| Interpolation, m = 1 | 3 | 1 | 6 | 6 | 0 | 0 | 0 oder 1 | 2 | 1 | 6 |
| Interpolation, m = 2 | 3 | 2 | 12 | 12 | 0 | 0 | 0 oder 2 | 4 | 2 | 12 |

- In allen 240 Zeilen: dim V_0 ≤ 2e, dim V_1 ≤ 2e, dim D = e, A4 bis A6 und A8 erfüllt, und e ≤ 2δ + 2η („violations=0“). (FE) gilt in 214 Zeilen; in den 26 Zeilen ohne (FE) gilt e ≤ 2δ + 2η trotzdem (das ist nur eine Beobachtung, (B) setzt (FE) voraus).
- Beim Interpolationsverfahren steht in (B) Gleichheit (6 = 2·2 + 2·1 und 12 = 2·4 + 2·2).
- **Grenze der Gegenprobe:** In keiner Zeile ist dim V_0 > 0, und bei allen gespeicherten Verfahren ist e = 0. Dort sagt das Lemma V_0 = 0 (und V_1 = 0) voraus, und das ist auch herausgekommen; einen Fall mit V_0 ≠ 0, an dem die Schranke 2e knapp wird, haben die Rechnungen nicht erzeugt. Die Zwischenschritte A4 bis A6 rechnet das Programm auf einer Basis von V_1 nach; das ist nur in den Interpolationsfällen mit dim V_1 > 0 nicht leer. A2 (dim D = e) und A8 (c_1 injektiv auf D_1) sind in jeder Zeile nachgerechnet.

---

## 7. Lean-Dateien, auf die sich die Niederschrift stützt

Alle auf `main` bei `feca2b7`, nur gelesen:

- `lean/YangBounds/Basic.lean`
- `lean/YangBounds/S4BedingterAusschluss.lean`
- `lean/YangBounds/YangN3Teil3.lean`
- `lean/YangBounds/K327Defs.lean`
- `lean/YangBounds/K327Decomp.lean`
- `lean/YangBounds/K327Fibers.lean`
- `lean/YangBounds/S8KppAnwendung.lean`
- `lean/YangBounds/FamDefs.lean`
- `lean/YangBounds/FamBasics.lean`
- `lean/YangBounds/FamBrent.lean`
- `lean/YangBounds/FamV0.lean`
- `lean/YangBounds/FamSatzG.lean`
- `lean/YangBounds/YangN4Haupt.lean` (nur für Abschnitt 5.4)

Zum Vergleich der Bezeichnungen erwähnt, nicht benutzt: `lean/YangBounds/S8KppDimBound.lean` (`S8.kappa`), die Dateien `lean/YangBounds/K327CaseE2*.lean` und `K327CaseE3*.lean` (anderes e).

## 8. Verbrauch

Ein Thread, keine Subagenten, kein Fremdmodell, kein Lean-Bau. Ein Rechenblock von etwa 20 Sekunden (`gegenprobe.py`), dazu kurze Probeläufe. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-rvd47o`.
