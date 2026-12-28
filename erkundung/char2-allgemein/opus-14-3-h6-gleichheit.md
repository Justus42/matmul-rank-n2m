Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1: Gleichheit in Lemma S und die Klassen R_α

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-gleichheit.md` (Auftragsnummer `opus-14-3-h6-gleichheit`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-gleichheit/`. Gescheiterte Ansätze: `versuche/V-OH6GL-h6-gleichheit.md`.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Jeder Ausschluss gilt relativ zu den Eingängen in §2.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- ORR = `opus-14-3-h6-rho-eins-rest.md` (mein Vorbericht: Lemma Z, Lemma G, Fallliste `ref/cases.txt`, Restregister §9)
- OST = `opus-14-3-h6-saettigt.md` (Satz 1, Brent-Test, ψ, Y-Tabelle §4)
- OUNb = `opus-14-3-h6-u-null-gesaettigt-b.md` (Rahmen, κ₀ ≤ 12)
- AG2 = `antigravity-14-3-h6-u-eins-zwei-rest.md` (Satz 3, r_α-Konstruktion)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md`
- OGA = `opus-gegenlesung-h6-antigravity.md` (Gegenlesung von AGU bis AGE)
- FBA = `erkundung/a10-a12/fable-beweisarchitektur.md` §3 (Lemma S, Beweis)
- OK = `opus-14-3-kappa.md` (E6: Werte f_j)

**Nicht gegengelesen** sind ORR, OST, OUNb und AG2 (AG2 Satz 3 ist in OGA §2.3 gegengelesen, aber OGA selbst nicht). Wo ein Schluss an ihnen hängt, steht es dabei.

## 1. Ergebnis

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| Folgerungen aus Gleichheit in Lemma S (§3) | V ∩ (A⊗X_in)³ = B_in. Im Quotienten Q̄ = X/X_in: dim φ(B) = 25 − f_j, die Y-Referenzen sind modulo φ(B) unabhängig, und Lemma S wird zu Schranken f_{j+d′} − f_j für dim(φ(V) ∩ (A⊗Q′)³). Dazu e = e_min, also K = K_loc genau bei e = 0. | [H] | Lemma S (FBA, OK), ORR Lemma G |
| **Satz Q: Brent-Test modulo X_in** (§4) | Jede Lage mit Gleichheit in Lemma S liefert eine Slotkonfiguration in A⊗Q̄ mit zwei Y-Rechten, für die die Bilder ē = q⊗(x̄+ȳ) + Σ t_k ψ̄(Y_k) aller Lösungen von (L) modulo X_in den Raum (A⊗Q̄)/φ_E(B^E) aufspannen. Der Test hängt nur an j, nicht an κ₀, k, r oder Fall, und braucht weder Spalten noch K4. | [H] | OST Satz 1 (Beweis ohne Sättigung), Lemma S |
| **j = 11** (§5) | **Keine** der 426 Slotkonfigurationen (Bahnen unter GL₃ × GL(Q̄), Fall I und II) besteht. Bestes Ergebnis: Spann 4 von 5. | [N] | Satz Q |
| j = 12, j = 13 (§5) | Test besteht: 65 von 129 bzw. 3 von 3 Slotkonfigurationen. Kein Ausschluss. | [N] | Satz Q |
| j = 10 (§5.3) | Nicht gerechnet: zu groß für diese Suche. Neu: Lemma A (Aufstieg) verbietet einen Punkt von Q̄ in zwei Slotgruppen. | [H], [N] | Satz Q, Ergebnis j = 11 |
| **(a) r = 0** | **(12, 1, 11) ausgeschlossen.** Offen bleiben (12, 1, 12) und (11, 1, 10). | [H], [N] | wie oben, dazu ORR §9 |
| **(b) r ≥ 1** | Ausgeschlossen alle Zeilen mit slackS = 0 und j = 11: (11,1,1,I), (11,1,1,II), (9,0,2,I), (10,0,2,II), (10,1,2,I), (11,1,2,II). AG2s r_α-Konstruktion trägt für (b) nicht (§7). Neu: In Fall I mit slackS = 0 ist K = K_loc ⊕ ⟨(r_α, 0)⟩, also gilt dim K/K_loc = r (§7). | [H], [N] | wie oben |
| **(c) r = 3** | Satz Q ist ein Werkzeug ohne Spaltenabstraktion. Ausgeschlossen sind die Zeilen (8,0,3,I,11) und (9,1,3,I,11). | [H], [N] | wie oben |
| Lücke in AGU Satz 2 (2), (3) bei u = 0 (OGA §1.4) | Mein Strang hängt nicht daran (§2). | [H] | – |

**Neues Restregister:** 111 statt 120 offene Zeilen (`ref/register.txt`, §6): 2 mit r = 0, 11 mit r = 1, 36 mit r = 2, 62 mit r = 3.

**Genaue Stellen:**
- (12, 1, 12): 53 Slotkonfigurationen in Fall I bestehen Satz Q (65 mit Fall II).
- (11, 1, 10): Satz Q ist nicht gerechnet (d = 4).
- Für alle offenen Zeilen mit slackS = 0 und j ≤ 10 ist Satz Q ebenfalls nicht gerechnet.

## 2. Rahmen und Eingänge

**[Ü]** (ORR §2, OUNb §2, OST §§2, 4.) Es gilt u = 0, ρ′ = 1, r = 69, A = F₂³, X = F₂¹⁴, E = A⊗X und β = 25. V = B ⊕ D hat die Dimension 27, D = V/B wird von den Klassen der beiden aktiven Y (Referenzen) aufgespannt, und |Ω| = 17.
- G′ = ⊕_{c,P} W′_{c,P} hat die Dimension 26, und G′ → B ist surjektiv mit Kern ρ′ = 1.
- B_c wird von reinen Pfaden P⊗w erzeugt.
- Die reinen Rechten spannen X auf (pure-width). Das folgt auch direkt aus Lemma S: Liegen alle W′_{c,P} in einer Hyperebene U, so ist dim V ∩ (A⊗U)³ ≥ 25 > f₁₃.
- X_in, j, b′_in, G′_in, B_in, L_c, T, k, e, Fall I/II und slackS sind wie in ORR §2 und §6 definiert.

Eingänge:
- (E1) **Lemma S** (FBA §3, hergeleitet dort; Werte nach OK E6 mit (IH₁₄)): dim V ∩ (A⊗U)³ ≤ f_{dim U}, f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27. [Ü]
- (E2) **Satz 1 aus OST §4.3**, ohne die Basisaussage: Mit τ(E) ⊂ P (Brent-Bedingung) gilt E = B^E + C_in + ⟨e_1, …, e_{17−κ₀}⟩. Dabei ist e_j = q_j⊗(x_j + y_j) + Σ_k t_{jk} ψ(Y_k), ψ und die Y-Tabelle stehen in OST §4.2, und C_in = ⟨q_i⊗x_i⟩ ⊂ A⊗X_in. [Ü]
  - Den Beweis habe ich gelesen [H]. Er braucht nur Folgendes: Π⁻¹(B) = σ(B) ⊕ τ(E); Paarprodukte und Inaktive spannen σ(B) ⊕ τ(B^E + C_in); [Y₁], [Y₂] sind eine Basis von D.
  - Sättigung, ker T = 0 und K4 braucht er für die Erzeugung nicht. K4 braucht nur die Basisaussage.
  - Die Kodierung habe ich nachgeprüft: Π(w) = (w₁, w₄, w₁+w₂+w₃+w₄), ψ(w) = w₃ + w₄, τ(a⊗x) = (0, a⊗x, a⊗x, 0). Damit stimmt die Tabelle von OST §4.2 für alle drei Nullfarben.
- (E3) **ORR Lemma G (1), (2)** und die Fallliste `ref/cases.txt` von ORR. [Ü, eigener Vorbericht, nicht gegengelesen]

**[H] Lücke in AGU Satz 2 (2), (3) (OGA §1.4).** Sie betrifft ρ′ = 2 bei κ₀ = 14, 15. Mein Strang benutzt bei ρ′ = 1 die Schranke κ₀ ≤ 12 aus OUNb §4 (über AGU Satz 2 (1), dort korrigiert) und die Werte f_j aus Lemma S mit (IH₁₄). Satz 2 (2), (3) geht nirgends ein, auch nicht in ORR. Satz Q (§4) braucht nicht einmal κ₀ ≤ 12.

## 3. Folgerungen aus Gleichheit in Lemma S

**[H] Herkunft von f_j.** Der Beweis von Lemma S (FBA §3) zeigt: Der Spann der auf X/U eingeschränkten Produkte hat die Dimension r − 3j − dim V ∩ (A⊗U)³. Er enthält ein Verfahren für ⟨3,2,14−j⟩. Gleichheit dim V ∩ (A⊗U)³ = f_j heißt also, dass der eingeschränkte Produktspann genau die Dimension R(⟨3,2,14−j⟩) hat (5(14−j), bzw. 11 bei j = 12). Eine Klassifikation solcher optimalen Spanne steht nicht zur Verfügung. Ich benutze nur die Zahl.

**[H] Lemma E.** Liegt eine Lage im Fall (κ₀, k, r, Fall, j) mit slackS = 0, so gilt:

1. e = e_min und dim B_in = f_j, also **V ∩ (A⊗X_in)³ = B_in**.
2. Sei Q̄ = X/X_in (Dimension d = 14 − j), φ: V → (A⊗Q̄)³ die Projektion, Ŝ_{c,P} das Bild von W′_{c,P} in Q̄ und φ_E: E → A⊗Q̄. Dann gilt:
   - φ(B_c) = Σ_P P⊗Ŝ_{c,P} und dim φ(B) = 25 − f_j =: s_B;
   - Σ_{c,P} dim Ŝ_{c,P} ≤ s_B in Fall I und ≤ s_B + 1 in Fall II;
   - Σ Ŝ_{c,P} = Q̄;
   - φ(V) = φ(B) ⊕ ⟨φ(Y₁), φ(Y₂)⟩ hat die Dimension 27 − f_j.
3. Für jeden Teilraum Q′ ⊂ Q̄ gilt dim(φ(V) ∩ (A⊗Q′)³) ≤ f_{j + dim Q′} − f_j.
4. In Fall I ist W′_{c,P} ∩ X_in = W^in_{c,P} für alle Gruppen, und Σ_P P⊗Ŝ_{c,P} ist in jeder Farbe direkt.
5. dim K/K_loc = e. Dabei ist K = ker(Θ: F₂^{2κ₀} → X_in, (x, y) ↦ Σ x_i a_i + Σ y_i b_i) und K_loc = (L₀,0) + (0,L₁) + diag(L₂).

*Beweis.*
- (1) Nach ORR Lemma G (2) ist dim B_in = j + rank T + e − [Fall I] ≤ f_j. slackS = 0 heißt Gleichheit bei e = e_min, also e = e_min und dim B_in = f_j. Lemma S gibt dim V ∩ (A⊗X_in)³ ≤ f_j, und B_in liegt darin.
- (2) B_c wird von reinen Pfaden erzeugt, also ist φ(B_c) = Σ_P P⊗Ŝ_{c,P}. Wegen B ∩ (A⊗X_in)³ ⊂ B_in ⊂ B ist dim φ(B) = 25 − f_j. Es gilt Σ dim Ŝ = Σ (dim W′ − dim W′ ∩ X_in) ≤ Σ (dim W′ − dim W^in) = 26 − b′_in, mit b′_in = f_j + 1 in Fall I und = f_j in Fall II. Σ Ŝ = Q̄ folgt aus pure-width. Der Kern von φ|_V ist B_in nach (1), also dim φ(V) = 27 − f_j. Wegen V = B + ⟨Y₁, Y₂⟩ sind die φ(Y_k) modulo φ(B) unabhängig.
- (3) Sei U das Urbild von Q′. Dann gilt V ∩ (A⊗U)³ = φ|_V⁻¹((A⊗Q′)³), die Dimension ist f_j + dim(φ(V) ∩ (A⊗Q′)³), und Lemma S gibt ≤ f_{j + dim Q′}.
- (4) In Fall I ist 26 − b′_in = s_B, also gilt in der Kette von (2) überall Gleichheit.
- (5) Θ ist surjektiv, also dim K = 2κ₀ − j. Die Summenabbildung ⊕_c L_c → K_loc, (l₀, l₁, l₂) ↦ (l₀ + l₂, l₁ + l₂), hat den Kern {(l, l, l) : l ∈ L₀ ∩ L₁ ∩ L₂ = ker T}. Mit ORR Lemma G (1) folgt dim K_loc = 2κ₀ − j + k − e − k. ∎

**[H] Folgerung für r = 0.** In den drei offenen Fällen (12,1,11), (12,1,12) und (11,1,10) ist e = 0, also **K = K_loc**: Jede lineare Relation zwischen den Inaktivwerten ist eine Summe lokaler Relationen. In (12,1,11) und (11,1,10) ist außerdem 3j = f_j + κ₀ (33 = 21 + 12, 30 = 19 + 11). Mit K4 und der Direktheit von B^E (H6 §1, [Ü]) folgt **A⊗X_in = B_in^E ⊕ C_in**: Die Kreuzklassen der Inaktiven ergänzen B_in genau zu A⊗X_in. Benutzt wird das unten nicht.

## 4. Satz Q: Brent-Test modulo X_in

**[H] Satz Q.** Eine Lage im Fall (κ₀, k, r, Fall, j) mit slackS = 0 liefert:
- Slotgruppen Ŝ_{c,P} ⊂ Q̄ wie in Lemma E (2), (3);
- zwei Y-Referenzen mit Punkt P_k, Nullfarbe n_k und Rechten (ā_k, b̄_k) ∈ Q̄², sodass Lemma E (2), (3) für φ(V) gilt;
- die Bedingung **(BR)**: Die Menge aller ē = q⊗(x̄ + ȳ) + t₁ψ̄(Y₁) + t₂ψ̄(Y₂) spannt (A⊗Q̄)/φ_E(B^E) auf. Dabei laufen (p, q, t) über alle Schlüssel und (x̄, ȳ) ∈ Q̄² über alle Lösungen von (L) modulo X_in: ℓ_c⊗v̄_c + Σ_k t_k (Y_k)_c ∈ φ(B_c) für c = 0, 1, 2.

*Beweis.* Die Slotgruppen und Lemma E sind §3. Die Bilder der wirklichen Y-Rechte erfüllen (2) und (3), weil diese für φ(V) gelten. Nach (E2) gilt E = B^E + C_in + ⟨e_j⟩. Die Abbildung φ_E bildet C_in ⊂ A⊗X_in auf 0 und B^E auf φ_E(B^E) ab. Also spannen die φ_E(e_j) den Raum A⊗Q̄ modulo φ_E(B^E) auf. Jedes aktive Ω erfüllt (L) (OST §4.2), also auch (L) modulo X_in, und φ_E(e_j) ist von der Form ē. ∎

**[H] Was Satz Q nicht braucht.** Er braucht weder κ₀, k, r noch den Fall, außer über s_B und die Schranke für Σ dim Ŝ. Er braucht keine Spalten, kein K4, keinen Hilfssatz 2 und keine Gruppenkapazitäten. Er gilt also für jede Zeile der Fallliste mit slackS = 0, auch für r = 3.

**[H] Bemerkung (für eine spätere Handrechnung; das Programm benutzt sie nicht).** Aus (L) in den Farben 0 und 2 folgt modulo φ_E(B^E)

  ē ≡ p⊗ȳ + Σ_k t_k ψ′_k,  ψ′_k = P_k⊗b̄_k bei n_k ∈ {1, 2},  ψ′_k = 0 bei n_k = 0,

und (L) in Farbe 1 lautet q⊗ȳ + Σ_k t_k [n_k ≠ 1] P_k⊗b̄_k ∈ φ(B₁). Die ā_k gehen nur über die Lösbarkeit von x̄ ein.

**Relaxierung im Programm.** Wie in OST §4.4 darf jedes Aktive jeden Schlüssel tragen, auch wiederholt. Die Zahl der Aktiven wird nicht benutzt. Verlangt wird ein gemeinsames ū = (ā₁, b̄₁, ā₂, b̄₂) mit S(ū) := Σ_{κ: ū ∈ U_κ} span E_κ(ū) = (A⊗Q̄)/φ_E(B^E). Die Lösungsmenge von (L) zu einem Schlüssel ist ein linearer Raum G_κ in (x̄, ȳ, ū). Für ū ∈ U_κ ist E_κ(ū) = e(s_κ(ū)) + e(M_κ). Das Programm rechnet G_κ einmal je Schlüssel und Form und läuft dann über alle ū. Ausschluss heißt: Für keine Slotkonfiguration, keine Form der beiden Y und kein ū gelten (BR), die Unabhängigkeit und Lemma E (3) zugleich.

## 5. Rechnung

### 5.1 Verfahren

**[N]** `src/quot.cpp`, Aufruf `quot d extra`:
- d = 14 − j;
- extra = 1 lässt Σ dim Ŝ = s_B + 1 zu (Fall II), extra = 0 nur Fall I.

Ablauf:
1. Alle Zuweisungen (c, P) ↦ Ŝ_{c,P} mit Σ dim Ŝ ≤ s_B + extra, dim φ(B) = s_B, höchstens extra Abhängigkeiten, Σ Ŝ = Q̄ und Lemma E (3) für φ(B) allein. Das ist monoton, also ein zulässiger Schnitt in der Tiefensuche.
2. Bahnenreduktion unter GL₃(F₂) × GL(Q̄) bei d ≤ 3, unter GL₃(F₂) bei d = 4. Erlaubt, weil das Problem unter Basiswechseln von A und von X invariant ist (die Wechsel von X lassen X_in fest).
3. Je Slotkonfiguration alle 441 geordneten Formen (P₁, n₁, P₂, n₂) und alle ū ∈ Q̄⁴. (BR) wird zuerst geprüft, dann die Unabhängigkeit und Lemma E (3).

**[H] Vollständigkeit.** Jede Lage liefert nach Satz Q eine Slotkonfiguration, eine Form und ein ū, die alle Prüfungen bestehen. Die Bahnenreduktion ist zulässig. Der Schnitt in Schritt 1 benutzt Lemma E (3) nur für den Teilraum φ(B) ⊂ φ(V), also eine notwendige Bedingung.

### 5.2 Ergebnisse

**[N]** (Referenzen in `ref/`, Wandzeit auf zwei Kernen):

| j | d | s_B | Slotkonfigurationen (Bahnen) | bestehen | bester Spann / Ziel | Zeit |
|---:|---:|---:|---:|---:|---|---|
| 13 | 1 | 1 | 3 | 3 | – | < 1 s |
| 12 | 2 | 3 | 129 (Fall I allein: 111) | 65 (Fall I: 53) | 3/3 bei 65, 2/3 bei 45, 2/4 bei 19 | 11 s |
| **11** | **3** | **4** | **426** (5 362 560 rohe Zuweisungen) | **0** | **4/5 bei 3, 3/5 bei 351, 2/5 bei 66, 2/6 bei 6** | 4 min 25 s |

Bei j = 11 bleibt der Spann also immer mindestens eine Dimension unter dem Ziel.

Fall II bringt bei j = 11 keine weiteren Zuweisungen: Die Zahl der rohen Zuweisungen ist mit und ohne extra gleich [N]. Der Grund [H]: Eine Relation Σ_P P⊗v_P = 0 in einer Farbe von A⊗Q̄ hat nach Lemma H (FBA) die Form v_P = d + J(P).
- Bei rank J ≤ 2 kommt ein Wert ≠ 0 an zwei Punkten vor. Das verbietet Lemma E (3) wegen f₁₂ − f₁₁ = 1.
- Bei rank J = 3 sind mindestens sechs Werte ≠ 0. Das widerspricht Σ dim Ŝ ≤ 5.

**[H]+[N] Folgerung.** Jede Zeile der Fallliste mit slackS = 0 und j = 11 ist ausgeschlossen. Das sind neun Zeilen (`ref/register.txt`):

| κ₀ | k | r | Fall | j | vorher (ORR) |
|---:|---:|---:|---|---:|---|
| 12 | 1 | 0 | I | 11 | 14 102 Spaltenkonfigurationen |
| 11 | 1 | 1 | I | 11 | 2 852 |
| 11 | 1 | 1 | II | 11 | 15 784 |
| 9 | 0 | 2 | I | 11 | 24 |
| 10 | 0 | 2 | II | 11 | 1 346 |
| 10 | 1 | 2 | I | 11 | 404 |
| 11 | 1 | 2 | II | 11 | 14 559 |
| 8 | 0 | 3 | I | 11 | nicht gesucht |
| 9 | 1 | 3 | I | 11 | nicht gesucht |

### 5.3 j = 10 und Lemma A

**[H] Lemma A (Aufstieg).** Sei die Lage im Fall j = 10 mit slackS = 0. Liegt ein x̄ ≠ 0 in zwei verschiedenen Slotgruppen, so ist die Lage ausgeschlossen.

*Beweis.* Sei U = X_in + ⟨x⟩ (Dimension 11) und m ≥ 2 die Zahl der Slotgruppen g mit x̄ ∈ Ŝ_g.
- In jeder dieser Gruppen ist dim(W′_g ∩ U) ≥ dim(W′_g ∩ X_in) + 1 ≥ dim W^in_g + 1. Also gilt Σ_g dim(W′_g ∩ U) ≥ b′_in + m.
- Der Kern von ⊕_g (W′_g ∩ U) → B liegt in ⟨w⟩ (die Punktrelation).
  - Fall I: b′_in = f₁₀ + 1 = 20. Die Dimension des Bildes ist ≥ 20 + m − 1 ≥ 21.
  - Fall II (b′_in = 19), w nicht in ⊕_g (W′_g ∩ U): Die Abbildung ist injektiv, das Bild hat die Dimension ≥ 19 + m ≥ 21.
  - Fall II, w in ⊕_g (W′_g ∩ X_in): Wegen w ∉ G′_in ist Σ_g dim(W′_g ∩ X_in) ≥ b′_in + 1. Das Bild hat die Dimension ≥ 20 + m − 1 ≥ 21.
  - Fall II, w in ⊕_g (W′_g ∩ U), aber nicht in ⊕_g (W′_g ∩ X_in): Die Relation Σ_P P⊗w̄_P = 0 in Farbe 0 ist nicht trivial, und ihre Werte liegen in ⟨x̄⟩. Die Punkte mit w̄_P = x̄ summieren sich zu null, also sind es mindestens drei, und m ≥ 3. Das Bild hat die Dimension ≥ 19 + m − 1 ≥ 21.
- In allen Fällen ist dim(B ∩ (A⊗U)³) ≥ 21 = f₁₁. Mit Lemma S gilt Gleichheit, und V ∩ (A⊗U)³ = B ∩ (A⊗U)³ ⊂ B.
- Damit gelten alle Aussagen von Lemma E (2), (3) mit U statt X_in:
  - C_in ⊂ A⊗U;
  - dim φ_U(B) = 25 − 21 = 4;
  - die Y sind modulo φ_U(B) unabhängig;
  - Σ dim Ŝ^U = 26 − Σ_g dim(W′_g ∩ U) ≤ 26 − 21 = 5, also höchstens eine Abhängigkeit;
  - Lemma S an allen U′ ⊃ U.
- Auch Satz Q gilt mit U statt X_in, denn sein Beweis braucht von X_in nur C_in ⊂ A⊗X_in und diese Aussagen.
- Die Rechnung für j = 11 mit extra = 1 schließt das aus. ∎

**[N] Größe der Suche bei j = 10.** Mit Lemma A (Option `line1`: jeder Punkt von Q̄ in höchstens einer Slotgruppe) hat die Aufzählung nach 2 Minuten 4,2 Mio. rohe Zuweisungen und 372 820 GL₃-Bahnen erreicht, ohne fertig zu werden. Bei d = 4 ist der ū-Raum 2¹⁶ statt 2¹² groß, je Slotkonfiguration also grob 30 s statt 1 s. Das liegt weit über dem Rahmen. **Bei j = 10 ist Satz Q nicht entschieden.**

### 5.4 Gegenproben

**[N]** Alle in `run.sh`:
1. **Zweite Umsetzung** `src/verify.py`. Sie rechnet Spanne als explizite Mengen, löst (L) durch Probieren aller (x̄, ȳ) ∈ Q̄², prüft Lemma E (3) durch Abzählen der Elemente von φ(V) in (A⊗Q′)³ und schreibt die Y-Tabelle getrennt aus OST §4.2 ab.
   - Sie bestätigt alle 65 bestehenden Konfigurationen bei d = 2 und alle 3 bei d = 1.
   - Für drei Slotkonfigurationen bei d = 1 (alle 441 Formen) und zwei bei d = 2 (jede zwanzigste Form und alle Formen mit Treffern) stimmen die Zahlen der ū, die (BR), die Unabhängigkeit und (LS) bestehen, mit `quot.cpp` überein.
2. **Bahnenreduktion:** Bei d = 2 nur mit GL₃ gerechnet: 654 Bahnen, 306 bestehen. `verify.py sym` prüft, dass Bestehen auf den GL₃ × GL(Q̄)-Bahnen konstant ist und genau die 65 Bahnen des vollen Laufs trifft.
3. **Verfälschte Bedingung:** (BR) mit einer Dimension Luft (`slack=1`). Dann bestehen drei Slotkonfigurationen bei j = 11, darunter Nr. 44. `verify.py` findet für deren Y-Rechte den Spann 4 von 5. Mit der echten Bedingung fällt Nr. 44.
4. **Kontrolle:** Ohne (BR) (`nobr`) bestehen im ersten Vierzigstel der j = 11-Bahnen 11 Konfigurationen. Lemma E und die Unabhängigkeit allein schließen also nicht aus.
5. Eine verfälschte Referenz wird abgelehnt. `SHA256SUMS` über Quellen und Referenzen.

## 6. Neues Restregister

**[N]** `src/register.py` liest die Fallliste von ORR und die Ergebnisse von §5. Ausgabe in `ref/register.txt`. Offen bleiben 111 Zeilen:

| r | offene Zeilen | slackS = 0, j ∈ {12, 13}: Satz Q besteht | slackS = 0, j ≤ 10: Satz Q nicht gerechnet | slackS > 0: keine Gleichheit |
|---:|---:|---:|---:|---:|
| 0 | 2 | 1: (12,1,I,12) | 1: (11,1,I,10) | 0 |
| 1 | 11 | 4 | 3 | 4 |
| 2 | 36 | 5 | 7 | 24 |
| 3 | 62 | 4 | 13 | 45 |

Die Aufteilung je Zeile steht in der Spalte `new` von `ref/register.txt`.

**[H] Hängestelle (a), nach diesem Bericht:**
- **(12, 1, 12):** Lemma E gilt mit d = 2, s_B = 3, Ziel der Dimension 3 oder 4. Fall I hat 111 Slotbahnen. 53 davon haben eine Y-Form und ū mit (BR). Satz Q reicht hier nicht. Ein Ausschluss braucht Information aus A⊗X_in, etwa die Punktrelation in B_in, K = K_loc oder den Q_in-Anteil von Q (dim Q_in = 5 − dim Ziel). Die sieht der Quotient nicht.
- **(11, 1, 10):** Lemma E gilt mit d = 4, s_B = 6. Nach Lemma A liegt jeder Punkt von Q̄ in höchstens einer Slotgruppe. Hier ist Satz Q zählerisch straff wie bei j = 11 (Ziel 12 − dim φ_E(B^E), 6 Aktive), aber nicht gerechnet. **[V]** Ich vermute, dass Satz Q hier ebenso leer ausfällt wie bei j = 11. Eine Suchgrenze habe ich nicht als Ausschluss gewertet.

## 7. Teil (b): die Klassen R_α und AG2s r_α-Konstruktion

**[H] Lemma K.** Sei die Punktrelation in Fall I, also w_P = Σ_{i∈S_P} a_i für alle P (ORR Lemma Z). Für α ∈ A* sei r_α = Σ_P α(P) 1_{S_P} ∈ F₂^{κ₀}. Dann gilt:
1. (r_α, 0) ∈ K.
2. (r_α, 0) ∈ K_loc ⟺ R_α ∈ Im T ⟺ α ∈ ker r̄.
3. Die Klassen [(r_α, 0)] spannen in K/K_loc einen r-dimensionalen Raum auf. In Fall I mit slackS = 0 ist e = r, also **K = K_loc ⊕ ⟨(r_α, 0) : α ∈ A*⟩**: Außer den lokalen Relationen und den r_α gibt es keine Relationen zwischen den Inaktivwerten.

*Beweis.*
- (1) Θ(r_α, 0) = Σ_P α(P) w_P = 0.
- (2), „⟹“: Aus (r_α, 0) = (l₀ + l₂, l₁ + l₂) folgt l := l₁ = l₂ ∈ L₁ ∩ L₂ und r_α + l ∈ L₀. T(l) ist in den Farben 1 und 2 null und in (0, P) gleich Σ_{i∈(0,P)} (r_α)_i a_i = α(P) w_P. Also ist T(l) = R_α.
- (2), „⟸“: Ist R_α = T(l), so liegt l in L₁ ∩ L₂ (Farben 1 und 2), und r_α + l liegt in L₀ (Farbe 0). Dann ist (r_α, 0) = (r_α + l, 0) + (l, l) + (0, l) ∈ K_loc.
- (3) folgt aus (2) und Lemma E (5). ∎

**[H] Warum AG2s Konstruktion (OGA §7 Punkt 1) für (b) nicht trägt.**
- AG2 Satz 3 Schritt 4 braucht ker Φ = K_loc, also e = 0 (Lemma E (5)).
- In Fall I gilt e ≥ r. Bei r ≥ 1 ist also nie K = K_loc. Die r_α sind dort gerade die nichtlokalen Relationen (Lemma K).
- In Fall II kann e = 0 sein, aber r_α ist dort nicht definiert: An einem Punkt P ∈ V_r mit w_P ∉ W^in_{0,P} ist w_P keine Summe von Inaktivwerten.
- Bei r = 0 ist K = K_loc (§3). AG2s Schritt gibt dort aber genau ORR Lemma Z (4), (5) zurück, also nichts Neues.
- Der Vorschlag in OGA, damit „die Fälle r = 0 mit j = 14“ zu erledigen, geht ins Leere: Im Restregister von ORR gibt es keine offene Zeile mit r = 0 und j = 14.

**Genaue Stelle (b) nach diesem Bericht:**
- Offen sind die Zeilen mit r ≥ 1 und j ∈ {12, 13} oder j ≤ 10 (slackS = 0) sowie alle Zeilen mit slackS > 0.
- Für Fall I mit slackS = 0 ist die Lage der Relationen genau bekannt (Lemma K). Ein Ausschluss müsste die r_α mit den Spalten verbinden. Das heißt: die Klassen R_{α₀}, α₀ ∉ ker r̄, in Gruppen der Farben 1 und 2 lesen, die die Abstraktion modulo V_r nicht sieht.
- Für Zeilen mit slackS > 0 gibt es keine Gleichheit, und Satz Q greift nicht.

## 8. Grenzen

- **Satz Q bei j = 11 ist eine vollständige Aufzählung, kein Beweis von Hand.** Die Vollständigkeit hängt an Lemma E, Satz Q, der Bahnenreduktion und der Kodierung der Y-Tabelle und von ψ. Die zweite Umsetzung prüft die Kodierung an d = 1, 2 und an der verfälschten Konfiguration Nr. 44 bei d = 3. Bei d = 3 rechnet sie nur Stichproben nach.
- **Eingänge:** Satz 1 aus OST (Beweis gelesen, Bericht nicht gegengelesen), Lemma S mit den Werten f_j, die Fallliste von ORR (nicht gegengelesen), die Brent-Bedingung τ(E) ⊂ P (OTZ, OST) und pure-width. Satz Q braucht K4, Lemma L und Hilfssatz 2 nicht. Die Fallliste selbst hängt an Lemma G, und Lemma G an Satz D (ORR §2).
- **Abbruchregel:**
  - (a): Drei Ansätze. AG2 bei r = 0 ohne Ergebnis (§7), der Quotiententest (Erfolg bei j = 11), Lemma A für j = 10 (Suche zu groß).
  - (b): Ein Ansatz (Satz Q) mit Teilerfolg, dazu die Prüfung des Vorschlags aus OGA (negativ, Lemma K als Ersatz).
  - (c): nur über Satz Q.

## 9. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt g++ (C++17), python3 (nur Standardbibliothek, Aufruf mit `-I -B`), cmp, sed, awk und sha256sum. Höchstens zwei Prozesse laufen gleichzeitig. Geschrieben wird nur in ein Verzeichnis von `mktemp -d`. Ablauf:

1. d = 1, 2 gegen `ref/d1.txt`, `ref/d2.txt`.
2. d = 3 in zwei Hälften gegen `ref/d3_p0.txt`, `ref/d3_p1.txt`, keine bestehende Konfiguration.
3. und 4. Zweite Umsetzung (§5.4, 1).
5. Bahnenreduktion (§5.4, 2).
6. Verfälschte Bedingung (§5.4, 3), gegen `ref/slack1_rep44.txt`.
7. Kontrolle ohne (BR).
8. Restregister gegen `ref/register.txt`.
9. Verfälschte Referenz.
10. `SHA256SUMS`.

**[N]** Probelauf unter `sh` (dash) mit `taskset -c 0,1`: Rückgabecode 0, alle Prüfungen bestanden, 7 min 33 s Wandzeit.

## 10. Offenlegung und Verbrauch

- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, `versuche/V-OH6RER-h6-rho-eins-rest.md`, `versuche/README.md`;
  - ORR ganz (mit `cases.py`, `run.sh`, `ref/cases.txt`), OGA ganz;
  - aus AG2 §§1–3, aus AGU §2 die Eingangsliste, aus OUNb die Treffer zu Lemma S;
  - OK §§1–3 (E6 und die Herleitung von f_j);
  - aus FBA §3 Lemma S mit Beweis, aus der Fable-Architektur zu m = 13 §0;
  - OST §§3–4 (Satz 1, ψ, Y-Tabelle).
  - `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
- **Projektgedächtnis:** nichts geschrieben. Eingeblendet wurde nichts.
- **Verbrauch:** Keine Subagenten, keine Fremdmodelle.
- **Rechenzeit:** etwa 1,5 Kernstunden.
  - Drei volle Läufe bei d = 3 (je etwa 9 Kernminuten, Hälften parallel): erster Lauf, Referenzlauf, Lauf mit `slack=1`.
  - Ein Probelauf von `run.sh`.
  - Abgebrochene Größenschätzungen bei d = 4 (zweimal bis 10 bzw. 2 Minuten).
  - Kleine Läufe und Python-Gegenproben.
  - Jeder Rechenblock lag unter 30 Minuten.
