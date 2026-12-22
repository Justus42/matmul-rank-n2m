Außerhalb der Stufen, ungeprüft, kein Status.

# Rest von 13.3: Klassenraum, starre Farben und die Farbquotienten-Ungleichung

**Autor:** Claude Code (Fable). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-fable-13-3-rest.md` (Auftragsnummer `fable-13-3-rest`).

**Lesestand:** `907e6a5` (Merge von Pull Request #1909), der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-13-3-rest/` selbst gerechnet. *übernommen (Quelle)*: aus der genannten Datei, nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean-Lauf.

---

## Kurzantwort

**Die Frage ist nicht entschieden.** Es bleibt 64 ≤ R_F₂(⟨3,2,13⟩) ≤ 65. Ich habe π′ = 4 nicht ausgeschlossen, und **keine der 71 Zeilen fällt**. Einen 64er habe ich nicht gesucht.

Was ich liefere, hängt nicht an κ₀ und greift deshalb in allen Zeilen gleich:

1. **Klassenraum** (§1). Die Y-Produkte berechnen genau den Raum E_Y = B^E ⊕ ⟨P₁⊗s₁, P₂⊗s₂⟩ der Dimension 23. Die 16 Ω der Basis, aktive wie inaktive, sind eine Basis von Q = E/E_Y. Für die Klasse eines aktiven Ω gibt es eine geschlossene Formel, in jeder der drei Farben.
2. **Farbspannsatz** (§2). Für jede Farbe c erzeugt der rechte Spann Ŵ_c der Farbhülle D_c den ganzen Ausgaberaum modulo E_Y. Der Überschuss e_c = 3ŵ_c − β_c − 16 ist nicht negativ. Das ist Dots Querbudget in anderer Gestalt. Neu ist, was bei e_c = 0 folgt.
3. **Starre Farben** (§3). Eine Farbe mit β_c = 5 hat sieben rechts unabhängige Hüllenvektoren, keine fremden Label-Vertreter, und jeder ihrer Hüllenvektoren trägt Ω-Produkte auf mindestens zwei Fano-Geraden. Das gilt bei jedem κ₀.
4. **Farbquotienten-Ungleichung** (§4, Satz U). Für jeden binären Produktspann und jede Reihenfolge (a, b, c) der Farben gilt 3(m − ŵ_c) − dim 𝔊_b ≤ ū_a + Δ_a. Bei β_a = 5 ist Δ_a = 0, und es folgt **2ŵ_c + β_b ≥ 24**. Satz U ist an sieben bekannten Verfahren und 280 künstlichen Spannen mit zwei Paketen nachgerechnet; bei Hopcroft–Kerr für m = 8 gilt Gleichheit.
5. **Anwendung** (§5). Die Signatur β = (5, 5, 11) mit Breite 9 in der großen Farbe ist leer, in jeder Farbreihenfolge und in jeder Zeile. Im Register sind das **164 von 3 955 Breitensignaturen** und 3 von 70 Klassen (β, w). Bis auf die Farbreihenfolge bleiben **14 Klassen**. Für β = (5, 5, 11) gilt außerdem κ₀ ≥ 4 − 2M, mit M der Zahl reiner Vektoren der beiden Fünferfarben an den Paketpunkten.
6. **Gleichheitsfall** (§4.3). Bei β = (5, 8, 8) mit ŵ = 8 in einer Achterfarbe und bei β = (5, 6, 10) mit ŵ = 9 in der Zehnerfarbe gilt in Satz U Gleichheit. Dann zerfällt das Bild einer ganzen Farbhülle in Slots „Gerade ⊗ Vektor“. Dots Acht-Slot-Bild am Achterrand ist davon der Fall κ₀ = 8; die Normalform hier gilt bei jedem κ₀.
7. **Weitere Werkzeuge** (§6): Einsetzen auf der linken Seite über Hopcroft–Kerr (dim V_P ≤ 5, dim V_L ≤ 12), eine Schranke für Relationen unter den Ω in der Farbhülle, eine Alternierungsbedingung für binäre H-Abbildungen.

Der Rest ist in §7 in sieben Schritte zerlegt. Was nicht trägt, steht in `versuche/V-F133-rest.md`.

---

## 0. Bezeichnungen und Eingänge

**Übernommen (`chatgpt-13-3-pi-drei.md` §§1–2, `chatgpt-13-3-pi-vier.md` §1, `gegenlesung-paarzahl.md`, `gegenlesung-13-3-pi-drei-kern.md`, `gegenlesung-13-3-pi-vier-werkzeuge.md`).**

- A = F₂³, X = F₂¹³, E = A ⊗ X. Ein Produkt (p, q) ⊗ (x, y) hat links die Farbwerte ℓ₀ = p, ℓ₁ = q, ℓ₂ = p + q und rechts ρ₀ = x, ρ₁ = y, ρ₂ = x + y. Sein Pfad ist Π = (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)) ∈ E³. Der Kern von Π ist τ(E). Ω heißt: p, q unabhängig. Die drei Punkte ℓ₀, ℓ₁, ℓ₂ eines Ω bilden eine Fano-Gerade.
- V ⊆ E³ ist der Pfadraum, dim V = 25. R = Π⁻¹(V) hat Dimension 64 und wird von Rang-eins-Tensoren aufgespannt. B = ⊕ B_c ist der Spann der reinen Pfade, β_c = dim B_c. D_c ist die Projektion von V auf die Farbe c.
- Offen ist π′ = 4 mit (u, d_Ω, q_Ω) = (0, 1, 1) und θ = 2. Dort ist β = 21, und R hat eine Basis aus 42 Paarprodukten, sechs Paket-Y und 16 Ω.
- Die beiden Pakete sitzen an Punkten P₁, P₂ (gleich oder verschieden) und haben rechte Werte r_{ic}. Die drei Y des Pakets i sind (P_i, P_i) ⊗ (r_{i0}, r_{i1}), (P_i, 0) ⊗ (r_{i0}, r_{i0} + r_{i2}) und (0, P_i) ⊗ (r_{i1} + r_{i2}, r_{i1}). Ihre Summe ist τ(P_i ⊗ s_i) mit s_i = r_{i0} + r_{i1} + r_{i2}.
- T = F₂² mit e₁, e₂. Für jede Farbe ist D_c = B_c ⊕ ⟨P₁ ⊗ r_{1c}, P₂ ⊗ r_{2c}⟩, und das **Label** λ_c: D_c → T hat den Kern B_c. Es ist V = {v ∈ D₀ × D₁ × D₂ : Σ_c λ_c(v_c) = 0}. Ein Ω hat Labels (t₀, t₁, t₂) mit Summe null. Es ist **inaktiv**, wenn alle drei verschwinden. κ₀ ≤ 8 ist die Zahl der inaktiven Ω einer Basis mit möglichst vielen davon.
- B^E = B₀ + B₁ + B₂ ⊆ E ist direkt und hat Dimension 21. Die beiden P_i ⊗ s_i sind davon unabhängig.
- Lemma S: dim(V ∩ (A ⊗ U′)³) ≤ 2j − 1 für U′ ⊆ X der Dimension j ≥ 1, mit 20 und 22 bei j = 11, 12. Lemma H: Σ_P P ⊗ v_P = 0 über die sieben Punkte gilt genau für v_P = x(P) + x₀ mit linearem x.
- Das Restregister `chatgpt-13-3-pi-vier-rest/ref/rest-general.jsonl`: 71 Zeilen, je Zeile eine Liste von Breitensignaturen (inaktive Breiten, β_c, w_c, Maske, Modelle).

**Übernommen (Hopcroft und Kerr 1971, wie in `chatgpt-13-3-pi-vier.md` §1 zitiert).** R_F₂(⟨2,2,n⟩) = ⌈7n/2⌉. Nur §6.1 braucht das.

**Eigene Bezeichnungen.**

- W_{P,c} = {r : P ⊗ r ∈ B_c} und Ŵ_{P,c} = {r : P ⊗ r ∈ D_c}. Ein Vektor aus Ŵ_{P,c} mit Label t ≠ 0 heißt **Vertreter** von t am Punkt P in der Farbe c. Er heißt **fremd**, wenn P kein Paketpunkt mit passendem Label ist.
- W_c = Σ_P W_{P,c} mit w_c = dim W_c, und Ŵ_c = Σ_P Ŵ_{P,c} = W_c + ⟨r_{1c}, r_{2c}⟩ mit ŵ_c = dim Ŵ_c = w_c + t_c, 0 ≤ t_c ≤ 2. Ŵ_c ist der rechte Spann von D_c.
- S = ⟨P₁ ⊗ s₁, P₂ ⊗ s₂⟩ und E_Y = B^E ⊕ S, dim E_Y = 23. Q = E/E_Y, dim Q = 16.

## 1. Der Klassenraum

**Satz 1 (hergeleitet).**

1. Die 48 Y-Produkte der Basis spannen einen Raum 𝒴 auf mit Π(𝒴) = V und 𝒴 ∩ τ(E) = τ(E_Y).
2. Für jedes Rang-eins-Ω ω = (p, q) ⊗ (x, y) in R mit Labels (t₀, t₁, t₂) ist ω ≡ τ(n) modulo 𝒴, und zwar mit jedem der drei Vertreter
   - n⁽⁰⁾ = q ⊗ x + Σ_i t_{1,i} P_i ⊗ r_{i0} ∈ A ⊗ Ŵ₀,
   - n⁽¹⁾ = p ⊗ y + Σ_i t_{0,i} P_i ⊗ r_{i1} ∈ A ⊗ Ŵ₁,
   - n⁽²⁾ = q ⊗ (x + y) + Σ_i t_{1,i} P_i ⊗ r_{i2} ∈ A ⊗ Ŵ₂.
   Die drei unterscheiden sich um Elemente von E_Y.
3. Die Klassen der 16 Ω der Basis sind eine Basis von Q.

*Beweis.* (1) Die Paare liefern B, die Pakete je zwei Dimensionen von V/B, zusammen 25. Der Kern von Π auf 𝒴 hat also Dimension 48 − 25 = 23 und enthält τ(B^E) (Paardifferenzen) und τ(S) (Paketsummen). (2) Schreibe ω als Viertupel (p⊗x, p⊗y, q⊗x, q⊗y). Ziehe für jedes i das Paket-Y mit linker Matrix (P_i, 0) ab, wenn t_{0,i} = 1, und das mit (0, P_i), wenn t_{1,i} = 1. Der Rest hat einen Pfad in B. Ziehe für dessen drei reine Komponenten je einen Paarpartner ab. Was bleibt, liegt im Kern von Π und ist τ(N) mit N = q ⊗ x + Σ_i t_{1,i} P_i ⊗ (r_{i1} + r_{i2}) + b₁, b₁ ∈ B₁. Modulo P_i ⊗ s_i ist r_{i1} + r_{i2} ≡ r_{i0}. Das gibt n⁽⁰⁾. Die anderen beiden folgen aus q ⊗ y ≡ Σ t_{1,i} P_i ⊗ r_{i1} und (p + q) ⊗ (x + y) ≡ Σ (t_{0,i} + t_{1,i}) P_i ⊗ r_{i2} modulo B^E. (3) R/𝒴 hat Dimension 16 mit den Ω als Basis, und τ(E)/τ(E_Y) bettet sich nach (1) ein und hat ebenfalls Dimension 16. ∎

**Nachgerechnet (`lauf2.py`).** In 280 Produktspannen mit zwei Paketen (bekannte Verfahren plus zwei Pakete, Paketwerte so gewählt, dass aktive Ω entstehen) erfüllt jedes Rang-eins-Ω die Formel in allen drei Farben; darunter sind 514 aktive. An den sieben bekannten Verfahren (θ = 0, keine Labels) gilt sie ebenfalls (`lauf1.py`).

**Was das sagt.** Jeder Schluss, der eine Zeile leeren soll, muss zeigen, dass 16 solche Klassen nicht unabhängig sein können. Aktive und inaktive Ω stehen dabei in einer einzigen Bilanz. In dieser Form kommt κ₀ nicht vor.

## 2. Der Farbspannsatz

**Satz 2 (hergeleitet).** Für jede Farbe c ist E = A ⊗ Ŵ_c + E_Y. Mit

  e_c := 3ŵ_c − β_c − 16

ist e_c = dim((A ⊗ Ŵ_c) ∩ E_Y) − β_c ≥ 0. Die 16 Vertreter n⁽ᶜ⁾ der Basis-Ω sind in (A ⊗ Ŵ_c)/B_c linear unabhängig, und sie spannen dort einen Teilraum der Kodimension e_c auf.

*Beweis.* Nach Satz 1 hat jede Klasse einen Vertreter in A ⊗ Ŵ_c, und die Klassen erzeugen Q. Der Schnitt (A ⊗ Ŵ_c) ∩ E_Y enthält B_c. Die Dimensionsformel gibt 39 = 3ŵ_c + 23 − dim((A ⊗ Ŵ_c) ∩ E_Y). ∎

**Einordnung.** Mit ŵ_c = w_c + t_c ist e_c ≥ 0 dasselbe wie Dots Querbudget 16 + β_c − 3w_c ≤ 3t_c (`chatgpt-13-3-pi-vier.md` §3). Eine Farbe mit e_c = 0 nenne ich **straff**. Straff sind genau (β_c, ŵ_c) = (5, 7), (8, 8) und (11, 9). Die möglichen Werte je Klasse listet `lauf3.py` (§5).

**Nachgerechnet.** E = A ⊗ Ŵ_c + E_Y gilt in allen sieben Verfahren und allen 280 künstlichen Spannen für alle drei Farben.

## 3. Starre Farben

**Satz 3 (hergeleitet).** Es sei β_a = 5. Dann gilt:

- **(R1)** w_a = 5, t_a = 2, ŵ_a = 7 und e_a = 0. Die fünf Tensoren einer reinen Basis von B_a und die beiden P_i ⊗ r_{ia} haben zusammen sieben unabhängige rechte Vektoren. Ich nenne sie die Hüllenvektoren der Farbe a.
- **(R2)** Ŵ_a = ⊕_P Ŵ_{P,a}, und Ŵ_{P,a} wird von den Basisvektoren aufgespannt, die am Punkt P sitzen. Insbesondere gibt es in der Farbe a **keinen fremden Vertreter**: Ein Ω mit t_a ≠ 0 hat ℓ_a an einem Paketpunkt.
- **(R3)** Die 16 Vertreter n⁽ᵃ⁾ sind eine Basis von (A ⊗ Ŵ_a)/B_a.
- **(R4) Gradsatz.** Für jeden Punkt P spannen die Tensoren ℓ′_ω ⊗ ρ_a(ω), ω ein Basis-Ω mit ℓ_a(ω) = P und ℓ′_ω ein anderer Punkt seiner Geraden, den Raum (A/P) ⊗ Ŵ_{P,a} auf. Insbesondere liegen an P mindestens 2 dim Ŵ_{P,a} Basis-Ω, auf mindestens zwei Geraden durch P. Summiert sind das 14 von 16.

*Beweis.* (R1) e_a ≥ 0 verlangt ŵ_a ≥ 7, und ŵ_a ≤ w_a + 2 ≤ 7. (R2) Ist P ⊗ x = Σ_k c_k P_k ⊗ r_k mit unabhängigen r_k, so zeigt die Koordinate zu r_k: c_k P_k ist ein Vielfaches von P. (R3) ist Satz 2 mit e_a = 0; der Raum hat Dimension 21 − 5 = 16. (R4) Nach (R2) zerfällt A ⊗ Ŵ_a in die Blöcke A ⊗ Ŵ_{P,a}. Der Vertreter n⁽ᵃ⁾ eines Ω liegt bis auf Vielfache der P_i ⊗ r_{ia} im Block seines Punktes ℓ_a, und P_i ⊗ r_{ia} ∈ P_i ⊗ Ŵ_{P_i,a}. Die Projektion von (R3) auf den Block P modulo P ⊗ Ŵ_{P,a} gibt die Behauptung. ∎

**Hilfssatz K (hergeleitet; gilt für jede Farbe c).** Hat das Label e_i in der Farbe c einen fremden Vertreter an einem Punkt R ≠ P_i, also R ⊗ ρ ≡ P_i ⊗ r_{ic} modulo B_c, so liegt r_{ic} in W_c. Denn nach Lemma H ist v_Q = x(Q) + x₀, mit reinen v_Q an den fünf übrigen Punkten. Eine Gerade, die R und P_i meidet, gibt x₀ ∈ W_c. Eine zweite Gerade durch P_i, die R meidet, gibt x(P_i) ∈ W_c. Jede solche Kollision senkt also t_c. Bei P₁ = P₂ gilt dasselbe für jedes Label t ≠ 0: Dann liegt t₁ r_{1c} + t₂ r_{2c} in W_c.

## 4. Die Farbquotienten-Ungleichung

### 4.1 Der Satz

Der Satz gilt für jeden binären Produktspann, nicht nur für den hypothetischen 64er. Es sei also m beliebig, V ein Pfadraum, für den R = Π⁻¹(V) von Rang-eins-Tensoren aufgespannt wird, und D_c, Ŵ_{P,c}, Ŵ_c wie oben. Für eine Reihenfolge (a, b, c) der drei Farben sei

- Z_c = X/Ŵ_c mit z_c = m − ŵ_c, und ι: X → Z_c die Projektion,
- 𝔊_b = (id ⊗ ι)(D_b) ⊆ A ⊗ Z_c, ebenso 𝔊_a,
- ū_a = dim ι(Ŵ_a) ≤ z_c,
- Δ_a = Σ_P (2 dim Ŵ_{P,a} − rk_P), wobei rk_P die Dimension des Spanns der Tensoren ℓ_b(ω) ⊗ ρ_a(ω) in (A/P) ⊗ Ŵ_{P,a} ist, über alle Rang-eins-Ω ω in R mit ℓ_a(ω) = P.

**Satz U (hergeleitet).** 3 z_c − dim 𝔊_b ≤ ū_a + Δ_a.

*Beweis.*

1. **𝔊_a + 𝔊_b = A ⊗ Z_c.** In der Farbhülle R̂ = Π⁻¹(D₀ × D₁ × D₂) liegt jedes Y-Produkt von R im Spann der Hüllenpaare, und dessen Schnitt mit τ(E) ist τ(D₀ + D₁ + D₂). Jedes Ω von R ist modulo der Hüllenpaare gleich τ(ℓ_b ⊗ ρ_c). Weil τ(E) ⊆ R von Rang-eins-Tensoren erzeugt wird, ist E = D₀ + D₁ + D₂ + A ⊗ Ŵ_c, und D_c ⊆ A ⊗ Ŵ_c.
2. **Jedes Ω verschwindet im Quotienten.** Für ein Ω ist ρ_a + ρ_b = ρ_c ∈ Ŵ_c, also ι(ρ_a) = ι(ρ_b). Wegen ℓ_b ⊗ ρ_b ∈ D_b liegt ℓ_b ⊗ ι(ρ_a) in 𝔊_b.
3. Es sei κ: A ⊗ Z_c → 𝔔 = (A ⊗ Z_c)/𝔊_b. Nach Schritt 1 ist 𝔔 = κ(𝔊_a) ⊆ κ(A ⊗ ι(Ŵ_a)), und dim 𝔔 = 3z_c − dim 𝔊_b.
4. **Blockweise.** Für jeden Punkt P ist A ⊗ Ŵ_{P,a} = P ⊗ Ŵ_{P,a} + ⟨ℓ_b(ω) ⊗ ρ_a(ω)⟩ + C_P mit dim C_P = 2 dim Ŵ_{P,a} − rk_P. Mit G_P = ι(Ŵ_{P,a}) und Schritt 2 folgt κ(A ⊗ G_P) ⊆ κ(P ⊗ G_P) + κ((id ⊗ ι) C_P).
5. **Kette.** Ordne die Punkte P₁′, …, P₇′ und setze U_k = G_{P₁′} + … + G_{P_k′}. Der Zuwachs von κ(A ⊗ U_k) gegenüber κ(A ⊗ U_{k−1}) ist höchstens dim U_k − dim U_{k−1} + dim C_{P_k′}, denn κ(P_k′ ⊗ (G_{P_k′} ∩ U_{k−1})) liegt schon in κ(A ⊗ U_{k−1}). Summiert: dim κ(A ⊗ ι(Ŵ_a)) ≤ ū_a + Δ_a. ∎

**Bemerkung (hergeleitet).** Derselbe Beweis läuft mit K_c, dem Spann der Werte ρ_c aller Ω, an Stelle von Ŵ_c. Dann ist 3(m − dim K_c) − dim(𝔊_b + 𝔊_c) ≤ ū_a + Δ_a, alle Bilder in X/K_c genommen.

**Nachgerechnet (`lauf1.py`, `lauf2.py`).** Satz U und die Variante gelten für alle sechs Reihenfolgen in den sieben bekannten binären Verfahren (m = 5, 8, 13, 13, 16, 17, 18) und in 280 künstlichen Spannen mit zwei Paketen. Drei Beispiele aus `lauf.txt`:

| Verfahren | (a, b, c) | 3z_c − dim 𝔊_b | ū_a + Δ_a | Schlupf |
|---|---|---:|---:|---:|
| Hopcroft–Kerr, m = 8 | (0, 2, 1) | 12 − 8 = 4 | 4 + 0 | 0 |
| 65er, m = 13 | (0, 2, 1) | 18 − 12 = 6 | 6 + 1 | 1 |
| 79er, m = 16 | (2, 0, 1) | 15 − 10 = 5 | 5 + 1 | 1 |

Bei Hopcroft–Kerr für m = 8 sind die Farben 0 und 1 straff (β = w = 4, acht Ω), Δ ist null, und die Ungleichung ist scharf. Für Farben mit Ŵ_a = ⊕_P Ŵ_{P,a} ist Δ_a höchstens der Überschuss der Farbe (Assert); in den sieben Verfahren ist es ihm gleich.

### 4.2 Die Folgerung für den 64er

**Satz 4 (hergeleitet).** Im Zweig π′ = 4, θ = 2 sei β_a = 5, und b, c seien die beiden anderen Farben. Dann ist

  **2ŵ_c + β_b ≥ 24.**

*Beweis.* Nach (R4) ist rk_P = 2 dim Ŵ_{P,a} schon mit den Basis-Ω, also Δ_a = 0. Mit ū_a ≤ z_c = 13 − ŵ_c und dim 𝔊_b ≤ dim D_b = β_b + 2 gibt Satz U 3(13 − ŵ_c) − (β_b + 2) ≤ 13 − ŵ_c. ∎

Für eine rechts direkte Farbe mit Überschuss (β_a = 6, w_a = 6, t_a = 2, e_a = 2) gilt entsprechend 2ŵ_c + β_b + e_a ≥ 24, weil dann Δ_a ≤ e_a ist.

### 4.3 Der Gleichheitsfall: Slots bei jedem κ₀

**Hergeleitet.** Gilt in Satz 4 Gleichheit, so sind alle Abschätzungen scharf: D_b bettet sich in A ⊗ Z_c ein, es ist ι(Ŵ_a) = Z_c, und für jeden Punkt P ist κ(A ⊗ G_P) = κ(P ⊗ G_P) (das gilt schon wegen Δ_a = 0). Sitzt an jedem Punkt höchstens ein Hüllenvektor der Farbe a, so heißt das: Für jeden Hüllenvektor u von a mit ζ = ι(u) ≠ 0 enthält 𝔊_b einen Raum L ⊗ ζ mit einer Ebene L ⊆ A. Wählt man z_c Hüllenvektoren, deren Bilder ζ₁, …, ζ_z eine Basis von Z_c sind, so ist

  𝔊_b = ⊕_j L_j ⊗ ζ_j, dim 𝔊_b = 2 z_c.

Jedes Basis-Ω, dessen a-Wert u_j ist, hat ℓ_b in L_j. Das ist eine Zerlegung in Slots, und sie gilt für jedes κ₀.

Gleichheit tritt in zwei Klassen auf:

- β = (5, 8, 8) mit ŵ = 8 in einer Achterfarbe c: z_c = 5, die andere Achterfarbe zerfällt in fünf Slots. Sind beide Achterfarben bei ŵ = 8, gilt das in beiden Richtungen.
- β = (5, 6, 10) mit ŵ = 9 in der Zehnerfarbe: z_c = 4, die Sechserfarbe zerfällt in vier Slots.

**Einordnung.** Dots Acht-Slot-Bilanz (`chatgpt-13-3-dambrosio-transfer.md` §3) quotientiert nach der Fünferfarbe und gewinnt ihre Slots aus acht inaktiven Ω. Sie braucht κ₀ = 8. Hier wird nach einer Achterfarbe quotientiert, und die Slots kommen aus dem Gradsatz der Fünferfarbe. Die inaktiven Ω gehen nicht ein.

## 5. Anwendung auf das Register

### 5.1 Die Klasse β = (5, 5, 11)

**Hergeleitet.** Es seien die Farben 0 und 1 die Fünferfarben, Farbe 2 die Elferfarbe.

- **t₂ = 0.** Nach (R4) für Farbe 0 liegen an P_i Basis-Ω mit t₀ ≠ 0 auf mindestens zwei Geraden. Nach (R2) für Farbe 1 ist dort t₁ = 0, außer auf der Geraden P₁P₂ (bei P₁ = P₂ immer). Auf einer anderen Geraden ist also t₂ = t₀ ≠ 0 an einem Punkt ≠ P_i: ein fremder Vertreter in Farbe 2. Das gilt für beide Pakete (bei P₁ = P₂ für zwei unabhängige Labels). Nach Hilfssatz K liegen r_{12}, r_{22} in W₂. Also ŵ₂ = w₂.
- **w₂ ≥ 10.** Satz 4 mit a = 0, b = 1, c = 2: 2w₂ + 5 ≥ 24.

Die Signaturen mit β = (5, 5, 11) und w = 9 in der Elferfarbe sind also leer, in jeder Farbreihenfolge.

- **κ₀ ≥ 4 − 2M.** M_c sei die Zahl der reinen Basisvektoren der Farbe c an den Paketpunkten, und M = M₀ + M₁. Nach (R4) für Farbe 1 haben mindestens 2(5 − M₁) Basis-Ω ihren Punkt ℓ₁ außerhalb der Paketpunkte, alle mit t₁ = 0. Nach (R4) für Farbe 0 liegen mindestens 2(5 − M₀) Basis-Ω mit ℓ₀ außerhalb der Paketpunkte, also höchstens 6 + 2M₀ an ihnen; nur diese können t₀ ≠ 0 haben. Mindestens 4 − 2M Basis-Ω haben also t₀ = t₁ = 0 und sind inaktiv.

### 5.2 Zählung

**Nachgerechnet (`lauf3.py`).** Eingabe ist `chatgpt-13-3-pi-vier-rest/ref/rest-general.jsonl`.

| | vorher | nachher |
|---|---:|---:|
| Zeilen | 71 | 71 |
| Breitensignaturen | 3 955 | 3 791 |
| Klassen (β, w) | 70 | 67 |

Gestrichen nach κ₀:

```
κ₀         0  1  2   3   4   5   6  7  8
gestrichen 3  3  6  16  31  61  44  0  0
```

Das neue Register liegt in `fable-13-3-rest/rest-nach-farbquotient.jsonl`. Es ist das alte ohne die gestrichenen Signaturen.

**Bis auf die Farbreihenfolge bleiben 14 Klassen.** Spalten: (β_c, w_c) je Farbe; dahinter die möglichen t_c und der Überschuss e_c dazu.

| Nr. | Farbe 1 | Farbe 2 | Farbe 3 |
|---:|---|---|---|
| 1 | (5,5): t = 2, e = 0 | (5,5): t = 2, e = 0 | (11,10): t = 0, e = 3 |
| 2 | (5,5): 2, 0 | (5,5): 2, 0 | (11,11): t = 0, e = 6 |
| 3 | (5,5): 2, 0 | (6,6): 2, 2 | (10,9): t = 0, e = 1 |
| 4 | (5,5): 2, 0 | (6,6): 2, 2 | (10,10): t = 0, e = 4 |
| 5 | (5,5): 2, 0 | (7,6): 2, 1 | (9,9): t ∈ {0,1,2}, e ∈ {2,5,8} |
| 6 | (5,5): 2, 0 | (7,7): t ∈ {1,2}, e ∈ {1,4} | (9,8): t ∈ {1,2}, e ∈ {2,5} |
| 7 | (5,5): 2, 0 | (7,7): {1,2}, {1,4} | (9,9): {0,1,2}, {2,5,8} |
| 8 | (5,5): 2, 0 | (8,6): 2, 0 | (8,8): {0,1,2}, {0,3,6} |
| 9 | (5,5): 2, 0 | (8,7): {1,2}, {0,3} | (8,8): {0,1,2}, {0,3,6} |
| 10 | (5,5): 2, 0 | (8,8): {0,1,2}, {0,3,6} | (8,8): {0,1,2}, {0,3,6} |
| 11 | (6,6): 2, 2 | (6,6): 2, 2 | (9,9): {0,1,2}, {2,5,8} |
| 12 | (6,6): 2, 2 | (7,6): 2, 1 | (8,8): {0,1,2}, {0,3,6} |
| 13 | (6,6): 2, 2 | (7,7): {1,2}, {1,4} | (8,8): {0,1,2}, {0,3,6} |
| 14 | (7,7): {1,2}, {1,4} | (7,7): {1,2}, {1,4} | (7,7): {1,2}, {1,4} |

In den Zeilen 1 bis 4 ist t = 0 in der großen Farbe hergeleitet (§5.1; die Sechserfarbe hat ŵ = β + 2, ist also rechts direkt, und (R2) gilt für sie ebenso). Sonst gibt die Spalte nur die Werte an, die das Querbudget zulässt.

**Was die Tabelle zeigt (hergeleitet).** Zehn der 14 Klassen haben eine starre Fünferfarbe. In ihnen gelten (R1)–(R4) und Satz 4 bei jedem κ₀. Satz 4 ist in ihnen aber erfüllt, mit Gleichheit in den Klassen 3 und 8 bis 10 bei kleinstem ŵ. Eine Zeile des Registers fällt erst, wenn alle ihre Klassen fallen. In der Zeile κ₀ = 0 stehen zehn der 14 (Nr. 1 bis 7, 10, 11 und 14).

## 6. Weitere Werkzeuge

### 6.1 Einsetzen auf der linken Seite

**Hergeleitet.** Projiziert man A auf A/⟨P⟩, so hat der Kern auf R die Dimension 13 + dim V_P mit V_P = V ∩ (P ⊗ X)³. Das Bild ist ein Produktspann für ⟨2,2,13⟩. Für eine Fano-Gerade L und A → A/L entsprechend mit ⟨1,2,13⟩. Also:

- **dim V_P ≤ 64 − 13 − 46 = 5** für jeden Punkt P,
- **dim V_L ≤ 64 − 26 − 26 = 12** für jede Gerade L, mit V_L = V ∩ (L ⊗ X)³,
- gemischt mit einem rechten Raum U′ der Dimension j: dim(V ∩ (P ⊗ X + A ⊗ U′)³) ≤ 5 + ⌊3j/2⌋ und dim(V ∩ (L ⊗ X + A ⊗ U′)³) ≤ 12 + j.

Mit π_P = Σ_c dim W_{P,c} ist dim V_P ≥ π_P + 2 für einen Paketpunkt, also π_P ≤ 3 dort, und π_P ≤ 1 bei P₁ = P₂.

Das projizierte Verfahren hat θ′_P = 2 − rk_P, wobei rk_P die Dimension des Spanns der Labels am Punkt P ist. Die Zählidentität r ≥ 2nm − |Ω| + θ für ⟨n,2,m⟩ (drei Farbschnitte, jeder mit Überschuss mindestens dim D_c) gibt für die Basis-Ω:

  **Zahl der Ω auf den vier Geraden, die P meiden, ≥ 3 + Σ_c dim Ŵ_{P,c} − 2 rk_P.**

**Nachgerechnet (`lauf1.py`).** In den sieben Verfahren gelten die Schranken dim V_P ≤ r − m − ⌈7m/2⌉ und dim V_L ≤ r − 4m, und sie werden angenommen: beim 65er dim V_P = 6 = 65 − 13 − 46 und dim V_L = 13.

**Grenze.** Die Summe der sieben Punktschranken ist 35, gebraucht werden 25. Für sich schließt das nichts aus. Die Schranken sind punktweise; das Register kennt nur Farbsummen.

### 6.2 Relationen unter den Ω in der Farbhülle

**Hergeleitet.** In der Farbhülle sind alle 16 Ω inaktiv. Es sei φ̂: F₂^Ω → ⊕_{P,c} Ŵ_{P,c} die Abbildung auf die drei rechten Werte, Λ̂ ihr Kern und ν̂ = Σ_{P,c} dim Ŵ_{P,c} − 27 die Dimension der Punktrelationen unter den Hüllentensoren (fremde Vertreter und reine Fano-Relationen). Das Bild liegt im Kern der Summation nach X und der Labelsumme nach T; beide zusammen sind surjektiv. Also

  **dim Λ̂ ≥ 4 − ν̂.**

Ein T ∈ Λ̂ ist eine Menge von Ω, deren Produktsumme τ(N_T) ist: eine Ausgabe, die ohne Y-Produkt entsteht. Wenige fremde Vertreter erzwingen also solche Relationen. Eine Mindestgröße wie im straffen Fall (neun Stellen, `erkundung/a10-a12/fable-beweisarchitektur.md` Satz 2) habe ich dafür nicht; siehe `versuche/`.

### 6.3 Alternierungsbedingung

**Hergeleitet.** Es sei φ: X → A binär, nicht null, mit φ(Ŵ_{P,c}) ⊆ ⟨P⟩ für alle P, c. (Solche Abbildungen sind die farbweise ausgerichteten H-Abbildungen. Nach `chatgpt-13-3-pi-vier-theta-zwei.md` §5 gibt es mindestens zwei unabhängige, und wegen k_H = 12 ist jede surjektiv; beides übernommen.) Projiziert man rechts mit φ, so entsteht ein Verfahren für ⟨3,2,3⟩, dessen Produkte alle symmetrisch sind: Ω werden w ⊗ w, Y werden (P ⊗ u) ⊗ (P ⊗ u′). Der projizierte Spann ist unter der Vertauschung s der beiden Faktoren stabil. (1 + s) tötet die Ω und bildet ein Y am Punkt P auf P² ⊗ J mal die Summe seiner Pfadwerte ab; auf τ(N) gibt es τ(N + Nᵀ). Also müssen die Y allein alle alternierenden Matrizen liefern. Mit S_P = {s : P ⊗ s ∈ E_Y} heißt das:

  **Höchstens ein Fano-Punkt P hat φ(S_P) = 0.**

Allgemeiner, mit dem Raum M₂ aller solchen φ und N_P = Bild von S_P in M₂*: für jede Gerade L ist M₂* = ⋂_{P∈L} N_P + ⋂_{P∉L} N_P.

**Nachgerechnet.** Im 65er (drei solche Abbildungen) und in den Verfahren für m = 16, 17, 18 (je fünf) hat jede nichttriviale Kombination höchstens einen toten Punkt, und einer kommt vor.

## 7. Was bleibt, in Schritten

**Hergeleitet.** Der Rest von π′ = 4 sind die 14 Klassen aus §5.2. Eine Klasse zu leeren, wirkt in allen Zeilen zugleich. Die Schritte sind einzeln vergebbar.

| Nr. | Aussage | Eingänge | Art |
|---|---|---|---|
| **S0** | Sätze 1 bis 4 und §5.1 tragen. | dieser Bericht; `struktur.py` | Gegenlesung. Prüfstellen: Schritt 1 und 4 im Beweis von Satz U; (R2) bei mehreren Basisvektoren an einem Punkt; t₂ = 0 in §5.1. |
| **S1** | Klassen 1 und 2 sind leer (β = (5,5,11), w = 10, 11). | (R1)–(R4) für zwei Farben; §5.1 | Endlicher Test. Jedes Basis-Ω ist ein Paar aus einem Hüllenvektor der Farbe 0 und einem der Farbe 1, je sieben. Jeder Hüllenvektor hat Grad mindestens zwei auf zwei Geraden, Summe 16. Aktiv sind nur Ω an den Paketpunkten. Aufzählen, dann Rangtest gegen die Elferfarbe. |
| **S2** | Die Gleichheitsfälle sind leer: Klasse 3, und Klassen 8 bis 10 mit ŵ = 8. | §4.3 | Endlicher Test in der Slot-Normalform. Bei (5,8,8) mit beiden Achterfarben bei ŵ = 8 liegen ℓ₁ und ℓ₂ jedes Ω an einem Hüllenvektor der Fünferfarbe in zwei verschiedenen Ebenen. Vermutet: Dann gibt es je Hüllenvektor nur zwei mögliche Rahmen, und zwei der 16 Ω haben den Wert null in der Fünferfarbe. |
| **S3** | Die Klassen mit Fünferfarbe und Schlupf sind leer (4 bis 7, und 8 bis 10 mit ŵ ≥ 9). | Satz U; Lemma S | Herleitung gesucht: eine zweite Ungleichung, die den Schlupf z_c − ū_a oder dim(D_b ∩ A ⊗ Ŵ_c) bezahlt. |
| **S4** | Die Klassen ohne Fünferfarbe sind leer (11 bis 14). | Satz U mit e_a = 2 (Sechserfarbe) | Bei (7,7,7) ist keine Farbe punktweise direkt. Dort braucht es einen anderen Zugang. |
| **S5** | Übertrag auf π′ = 3. | Satz U gilt für jeden Produktspann. | Zu klären: Klassenraum und Überschuss bei einem Paket und den Nebentupeln (0,0,1), (0,1,1), (1,1,1); welche Farben dort starr sind. |
| **S6** | Punktverteilungen im Register. | §6.1 | Das Register um die Punktzahlen π_P erweitern und die Schranken 5, 12 und die Ω-Zählung eintragen. |

**Reihenfolge.** S0 zuerst. S1 und S2 danach nebeneinander; sie sind endlich und am engsten. S3 und S4 brauchen einen Gedanken, keine Aufzählung.

**Was der Plan nicht leistet.** Er setzt auf den Ausschluss. Die Klasse (7,7,7) ist von keinem meiner Sätze berührt.

## 8. Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe (nachgerechnet).** `fable-13-3-rest/run.sh` ruft drei Programme auf und schreibt `lauf.txt` und `rest-nach-farbquotient.jsonl`. Python 3, nur Standardbibliothek, zusammen unter zehn Sekunden.

- `lin.py`: Rechnen über F₂, Konventionen, Laden.
- `struktur.py`: aus einem Pfadraum V allein die 63 Rechtsräume, die reinen Räume, die Farbhülle, E_Y, Klassenformel, Farbspann, Satz U mit Variante, Einsetzen links, Alternierung.
- `lauf1.py`: die sieben bekannten binären Verfahren.
- `lauf2.py`: je 40 künstliche Spanne mit zwei Paketen über jedem der sieben Verfahren.
- `lauf3.py`: Satz 4 auf dem Register.

**Rechenblöcke.** Sieben, jeder unter zehn Sekunden: ein Probelauf des Strukturmoduls, die drei Läufe einzeln, zwei Wiederholungen nach Ergänzungen, der Gesamtlauf. Dazu zwei kurze Auslesungen des Registers.

**Grenzen.**

- Kein Ausschluss von π′ = 4, keine Zeile geleert, kein Verfahren gesucht.
- Es gibt kein binäres Verfahren minimaler Länge mit θ > 0. Die Aussagen mit Labels sind an künstlichen Spannen der Länge r + 4 nachgerechnet. Satz 4 selbst (Δ_a = 0 aus β_a = 5) ist nur an seiner Herleitung zu prüfen; Satz U mit Δ_a = 0 tritt bei Hopcroft–Kerr für m = 8 auf.
- Die Normalform bei π′ = 4, Lemma S, Lemma H und der Rang von ⟨2,2,n⟩ sind übernommen.
- π′ = 3 habe ich nicht bearbeitet.

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, `versuche/README.md`, `versuche/V-M13-beweisarchitektur.md`, `versuche/V-BA-beweisarchitektur.md` (Anfang), die übrigen Dateien in `versuche/` nach Namen. Ganz: `begleitchat-lesenotiz.md`, `fable-beweisarchitektur-m13.md`, `chatgpt-straffe-kette-13-3.md`, `chatgpt-13-3-pi-drei.md`, `chatgpt-13-3-pi-vier.md`, `chatgpt-13-3-pi-vier-theta-zwei.md`, `chatgpt-13-3-dambrosio-transfer.md`. In Teilen: `chatgpt-13-3-pi-zwei-rest.md` (§§1–4), `erkundung/a10-a12/fable-beweisarchitektur.md` (§5), das Register. Nicht gelesen: `chatgpt-13-3-pi-vier-rest.md` und die Gegenlesungen außer über die Lesenotiz; `PROTOKOLL.md`, `STATUS.md`, `LOG.md` (der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md` und `versuche/`).

**Offenlegung.** Paare, Pakete, Labels, κ₀, Querbudget und Slots sind Dots Begriffe; Farbhülle und Lemma S stammen aus meinen früheren Berichten. Neu sind hier der Klassenraum mit der Formel in drei Farben, der Überschuss und die starren Farben mit dem Gradsatz, Satz U mit Folgerung und Gleichheitsfall, die drei Werkzeuge in §6 und die Zerlegung in 14 Klassen. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.

**Gescheiterte Ansätze.** `versuche/V-F133-rest.md`.
