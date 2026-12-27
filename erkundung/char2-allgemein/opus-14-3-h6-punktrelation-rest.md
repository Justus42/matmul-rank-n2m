Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1, κ₀ = 12: die Restfälle (B), (C) und j = 13

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-punktrelation-rest.md` (Auftragsnummer `opus-14-3-h6-punktrelation-rest`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-punktrelation-rest/`. Gescheiterte Ansätze: `versuche/V-OH6PRR-h6-punktrelation-rest.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OPR = `opus-14-3-h6-punktrelation.md` (Lemma L, Lemma Ü, Satz 1, Zerlegung der Punktrelation §3.4, Fälle (B) und (C))
- OUNb = `opus-14-3-h6-u-null-gesaettigt-b.md` (Lemma R, Lemma V, Lage κ₀ = 12)
- OUR = `opus-14-3-h6-u-null-rest.md` und OHS = `opus-14-3-h6-saettigt.md` (gesättigte Form von K)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 und 2)
- AGR = `antigravity-14-3-h6-u-eins-zwei-rest.md` (Satz 3, Fall A; Satz P)

**Keiner dieser Berichte ist gegengelesen.** Jeder Schluss hier hängt an ihnen. Welche Aussage woran hängt, steht in §2 und in der Spalte „hängt an“ von §1.

## 1. Ergebnis

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| Lemma T (§3.1) | D-Injektivität einer Gruppe auf dem von den Spalten erzeugten Code ist eine Rangbedingung: Die Tensoren c_j⊗n_j spannen U⊗Q^⊥ auf, Rang = 2 dim U. | [H], [N] | – |
| Satz 2 (§3.3) | Jede gesättigte Lage mit ρ′ = 1, κ₀ = 12, ker T = 0 und K4 liefert eine **Spaltenkonfiguration** mit den Bedingungen (DI), (C0), (B), (R). | [H] | OPR Lemma L und §3.4; OUNb Lemma R; AGU Hilfssätze 1 und 2; OUR/OHS (Sättigung) |
| Lemma M (§3.4) | Für feste Spannräume sind alle Bedingungen monoton in der Typmenge. Es genügt, die maximale Typmenge zu prüfen. | [H] | – |
| **Satz 3** (§4) | **Es gibt keine Spaltenkonfiguration**, für alle Fälle (j, dim L₀) ∈ {(14, 1), (14, 2), (13, 1), (13, 2), (13, 3)}. | [N] | Satz 2, Lemma M |
| **Fall (C), j = 14** | **ausgeschlossen**, alle 189 Geradenlagen | [H], [N] | Satz 2, Satz 3 |
| **Fall (B), j = 14** | **ausgeschlossen** | [H], [N] | Satz 2, Satz 3 |
| **j = 13** (dim L₀ = 2 wie (B), (C); dim L₀ = 3) | **ausgeschlossen** | [H], [N] | Satz 2, Satz 3 |
| **ρ′ = 1, κ₀ = 12 ohne Gruppenrelation bei u = 0** | **ausgeschlossen** (mit Satz 1 aus OPR und dim L₀ = 0 aus OPR §3.4, die Satz 3 beide noch einmal mitprüft). Bei u = 0 gilt damit: ρ′ = 1 ⇒ κ₀ ≤ 12, und κ₀ = 12 nur mit Gruppenrelation. | [H], [N] | wie Satz 2 |
| Reserve (§4.2) | Bei dim L₀ = 1 fällt alles schon ohne Budget und mit nur vier Relationspunkten. Bei dim L₀ = 2 fällt alles noch mit Budget 10 statt 8 und mit fünf statt sechs Relationspunkten. | [N] | – |
| Übertrag von AGR Fall A (§5) | **Teilweise.** ker Φ = K gilt auch bei κ₀ = 12. Schritt 4 überträgt sich zu dim(L₁ ∩ L₂) ≥ dim⟨Relationspunkte außerhalb der Sondergruppen⟩. Die Schritte mit dem Kernwort M (dim L₂ = n₂(M), e_c ≥ 2, Rohtest für n = (3, 3, 3)) haben bei ker T = 0 kein Gegenstück. Satz P betrifft die Budgetzeilen der Aktiven und wird hier nicht gebraucht. | [H] | AGR |

Ein Restregister bleibt für die Lage des Auftrags nicht. Die Lage ρ′ = 1, κ₀ = 12 **mit** Gruppenrelation (ker T ≠ 0 oder ungesättigt) und alle Lagen mit κ₀ ≤ 11 gehörten nicht zum Auftrag und sind unverändert (§6).

## 2. Rahmen und Eingänge

**[Ü]** (OPR §2, OUNb §§2–3, OHS §3.1.) A = F₂³, die Punkte sind die sieben Vektoren ≠ 0. Jedes der κ₀ = 12 Inaktiven i hat eine orientierte Gerade ℓ_i = {p_i, q_i, r_i}, r_i = p_i + q_i, und Formalrechte a_i, b_i. Es trägt den Wert a_i in der Gruppe (0, p_i), b_i in (1, q_i) und a_i + b_i in (2, r_i). n_i ∈ A* ist die Form mit Kern ℓ_i. L_{c,P} ⊂ F₂^{(c,P)} ist der Relationsraum der Farbe-c-Werte der Gruppe (c, P) (Kern nach W′_{c,P}, G′ ist die formale direkte Summe), L_c = ⊕_P L_{c,P}.

Eingänge (alle nicht gegengelesen):

- (E1) **Sättigung, ker T = 0** (OUR §4.3, OHS §3.1, OUNb §5.1): X_in = F₂^{24}/K mit K = (L₀,0) + (0,L₁) + diag(L₂). Wegen L₀ ∩ L₁ ∩ L₂ = ker T = 0 ist die Summe direkt, also Σ_c dim L_c = dim K = 24 − j.
- (E2) **j ∈ {13, 14}** (OUNb Lemma R mit Lemma S). Die Punktrelation liegt im In-Teil, K4 modulo B^E ist gleichwertig zu K4 modulo B_in.
- (E3) **AGU Hilfssatz 1**: In der Relationsfarbe c_ρ ist dim G′_{c_ρ} ≥ 10, also dim L_{c_ρ} ≤ 2 + s_{c_ρ} (OPR §2). Bei j = 14 ist dim L_{c_ρ} ≤ 2, bei j = 13 höchstens 3.
- (E4) **AGU Hilfssatz 2**: Die Punktrelation hat an mindestens sechs Punkten einen Wert w_P ≠ 0.
- (E5) **OPR Lemma L**: Gilt K4, so ist jedes D_{c,P} injektiv.
- (E6) **OPR §3.4**: Zerlegung T_rel = Λ₀^{(0)} + ι^{(1)} + ι^{(2)} mit Λ₀ ∈ A⊗L₀, ι ∈ A⊗(L₁ ∩ L₂), Spalten c_i = col_i(ι), col_i(Λ₀) = c_i + p_i·[i ∈ S]. In Gruppen (0, P) mit L_{0,P} = 0 ist c_i = P·[i ∈ S].

Durch die Farbsymmetrie sei c_ρ = 0. Lemma L und die Zerlegung habe ich nachvollzogen; die Kongruenz aus OPR §2 habe ich in zwei der sechs Fälle nachgerechnet.

## 3. Spaltenkonfigurationen

### 3.1 Lemma T: D-Injektivität als Rangbedingung

Sei (c, Q) eine Gruppe, ihre Mitglieder j mit Spalten c_j ∈ A (aus einem Element Λ ∈ A⊗L_{c,Q}), U = ⟨c_j⟩ und C = {(α(c_j))_j : α ∈ A*} ⊂ L_{c,Q} der von den Spalten erzeugte Code. Es ist dim C = dim U.

**[H] Lemma T.** D_{c,Q} ist auf (A/Q)⊗C genau dann injektiv, wenn die Tensoren c_j⊗n_j den Raum U⊗Q^⊥ ⊂ A⊗A* aufspannen, also Rang 2·dim U haben.

*Beweis.* C ≅ U* über α ↦ (α(c_j))_j. Also ist (A/Q)⊗C ≅ Hom(U, A/Q), und das Element zu h hat die Spalten h(c_j). Damit ist D(h) = (n̄_j(h(c_j)))_j, n̄_j die von n_j auf A/Q induzierte Form (n_j(Q) = 0). Injektiv heißt: Die Funktionale h ↦ n̄_j(h(c_j)) spannen den Dualraum von Hom(U, A/Q) auf. Unter Hom(U, A/Q)* ≅ U⊗(A/Q)* ≅ U⊗Q^⊥ ist dieses Funktional der Tensor c_j⊗n_j. dim U⊗Q^⊥ = 2 dim U. ∎

Folgerungen: (i) Mitglieder mit c_j = 0 sind belanglos. (ii) Mitglieder mit gleichem (c_j, ℓ_j) zählen einmal. (iii) Die Projektion π: U → A/Q ist ein Element h, auf dem alle Tensoren mit n_j(c_j) = 0 verschwinden. Das ist Lemma Ü aus OPR: Ist U ⊄ ⟨Q⟩, so braucht die Gruppe ein Mitglied mit n_j(c_j) = 1 (Defektträger).

**[N]** `verify.py di`: Auf allen Gruppen mit höchstens drei Mitgliedern und 20 000 Zufallsgruppen (36 268 Gruppen, 3 677 mit, 32 591 ohne Injektivität) stimmt der Rangtest mit einer Probe über alle 512 linearen Abbildungen A → A überein (Abbildung h mit h(c_j) ∈ ℓ_j für alle j und h(c_j) ∉ ⟨Q⟩ für ein j).

### 3.2 Kosten

**[H]** ι ∈ A⊗L₁, und L₁ = ⊕_Q L_{1,Q}. Also liegt ι eingeschränkt auf (1, Q) in A⊗L_{1,Q}, und der Spaltencode C_{1,Q} liegt in L_{1,Q}. Ebenso in Farbe 2. Mit U_{c,Q} = ⟨c_j : j ∈ (c, Q)⟩ gilt also dim L_{c,Q} ≥ dim U_{c,Q} und

    Σ_Q dim U_{1,Q} + Σ_R dim U_{2,R} ≤ dim L₁ + dim L₂ = 24 − j − dim L₀.      (B)

In Farbe 0 liegt Λ₀ eingeschränkt auf (0, P) in A⊗L_{0,P}. Mit U₀,P = ⟨c_j + P·[j ∈ S] : j ∈ (0, P)⟩ gilt dim U₀,P ≤ dim L_{0,P}.

### 3.3 Satz 2

Eine **Spaltenkonfiguration** zum Fall (j, D₀) besteht aus

- einer Menge Σ von Sonderpunkten mit Zahlen d_P ≥ 1, Σ_P d_P = D₀;
- einer Menge 𝒯 von **Typen** τ = (p, q, c, c′): Gerade ℓ = {p, q, p + q}, Spalte c ∈ A, Farbe-0-Spalte c′ ∈ A, mit c′ = c + p·s für ein s ∈ {0, 1}. Für p ∉ Σ ist c = p und c′ = 0 (Relationsmitglied außerhalb der Sondergruppen). Typen mit c = c′ = 0 werden weggelassen.

Bedingungen:

- **(DI)** Für jede Gruppe der Farben 1 und 2 und jede Sondergruppe (0, P) gilt Lemma T für die Typen der Gruppe (Spalte c in den Farben 1 und 2, c′ in Farbe 0).
- **(C0)** dim ⟨c′ : Typen mit p = P⟩ ≤ d_P für P ∈ Σ.
- **(B)** Σ_Q dim U_{1,Q} + Σ_R dim U_{2,R} ≤ 24 − j − D₀.
- **(R)** |Σ| + #{p ∉ Σ : es gibt einen Typ mit Punkt p} ≥ 6.

**[H] Satz 2.** Sei die Lage bei u = 0 gesättigt, ρ′ = 1, κ₀ = 12, ker T = 0, und es gelte K4. Dann ist die Menge der Typen der Inaktiven (mit Σ = Sonderpunkte, d_P = dim L_{0,P}, D₀ = dim L₀) eine Spaltenkonfiguration zum Fall (j, D₀), und (j, D₀) liegt in {(14, 0), (14, 1), (14, 2), (13, 0), …, (13, 3)}.

*Beweis.* Die Typen kommen aus (E6). Außerhalb der Sondergruppen ist c_i = p_i für i ∈ S und c_i = 0 sonst. (DI): Lemma L (E5) gibt Injektivität auf (A/Q)⊗L_{c,Q}, also auch auf dem Teilraum (A/Q)⊗C_{c,Q}; Lemma T. In Farbe 0 ebenso mit Λ₀. Mitglieder gleichen Typs geben gleiche Tensoren und gleiche Spalten, die Typmenge genügt also. (C0) und (B): §3.2 mit (E1). (R): Ein Punkt P ∉ Σ hat w_P = Σ_{i∈S_P} x_i, und w_P ≠ 0 genau dann, wenn S_P ≠ ∅ (L_{0,P} = 0); jedes i ∈ S_P gibt einen Typ mit Punkt P. Die Sonderpunkte werden ohne Prüfung mitgezählt. Mit (E4) folgt (R). Die Fälle: (E2) und (E3). ∎

Nicht benutzt werden: die Zahl der Inaktiven (zwölf), die Kapazität dim L_{c,Q} ≤ n_{c,Q}/2 der vollen Codes, die Injektivität auf den vollen Codes, Lemma W (Schnitt der Bildräume), f₁ und alles über die Aktiven. Satz 2 ist also eine Abschwächung.

### 3.4 Lemma M: maximale Typmenge

**[H] Lemma M.** Zu Spannräumen U₁ = (U_{1,Q})_Q, U₂ = (U_{2,R})_R, U₀ = (U₀,P)_{P∈Σ} sei 𝒯_max die Menge aller Typen (p, q, c, c′) mit c ∈ U_{1,q} ∩ U_{2,p+q} und (für p ∈ Σ) c′ ∈ U₀,p. Ist 𝒯 eine Spaltenkonfiguration und sind U* ihre tatsächlichen Spannräume, so ist 𝒯 ⊂ 𝒯_max(U*), die Spannräume von 𝒯_max(U*) sind genau U*, und 𝒯_max(U*) ist wieder eine Spaltenkonfiguration.

*Beweis.* 𝒯 ⊂ 𝒯_max(U*) nach Definition. Die Spalten von 𝒯_max(U*) liegen in U* und umfassen die von 𝒯, die Spannräume sind also gleich. Damit sind Kosten und (C0) gleich. (DI): Bei gleichem U kommen nur Tensoren hinzu, der Rang 2 dim U bleibt erreicht. (R): Es kommen nur Punkte hinzu. ∎

Also genügt es, alle Spannraumzuweisungen durchzugehen und jeweils 𝒯_max zu prüfen.

## 4. Die Aufzählung

### 4.1 Verfahren und Ergebnis

**[N]** `src/colsearch.py`. Je Fall (j, D₀):

1. Farbe-0-Daten (Σ, d, U₀) mit Σ d_P = D₀, dim U₀,P ≤ d_P, bis auf GL₃(F₂) (D₀ = 1: 3 Klassen, D₀ = 2: 22, D₀ = 3: 203).
2. Für jeden Punkt Q die Kandidaten für U_{1,Q} unter den 16 Teilräumen. Behalten wird U, wenn die optimistischen Typen (U₂ = A) genau U aufspannen und (DI) in (1, Q) erfüllen. Beides ist notwendig: Die optimistischen Typen umfassen die echten.
3. Zuweisungen U₁ mit Kosten₁ + dim(Σ_Q U_{1,Q}) ≤ 24 − j − D₀. Notwendig, denn Kosten₂ ≥ dim Σ_R U_{2,R} = dim⟨alle Spalten⟩ = dim Σ_Q U_{1,Q}. Danach (R) mit den optimistischen Typen.
4. Für jeden Punkt R die Kandidaten für U_{2,R} mit genau den Typen von 𝒯_max in (2, R), Spann = U und (DI). Zuweisungen mit (B).
5. Am Blatt: 𝒯_max, (DI) in Farbe 1 und in den Sondergruppen, (C0), (B) mit den tatsächlichen Spannräumen, (R).

Nach Lemma M und den Bemerkungen in 2.–4. wird keine Spaltenkonfiguration übergangen.

| Fall | Budget 24 − j − D₀ | Farbe-0-Klassen | Zuweisungen U₁ nach 3. | Blätter | **Spaltenkonfigurationen** |
|---|---:|---:|---:|---:|---:|
| j = 14, D₀ = 1 | 9 | 3 | 546 | 2 282 | **0** |
| j = 14, D₀ = 2 | 8 | 22 | 34 218 | 71 847 | **0** |
| j = 13, D₀ = 1 | 10 | 3 | 966 | 6 106 | **0** |
| j = 13, D₀ = 2 | 9 | 22 | 158 590 | 501 029 | **0** |
| j = 13, D₀ = 3 | 8 | 203 | 1 858 539 | 4 607 757 | **0** |

Bei D₀ = 0 gibt es keinen Sonderpunkt, und (DI) lässt in Farbe 1 nur U = 0 zu. Dann trägt kein Punkt eine Relation (ein Einzellauf `colsearch.py 14 0`, nicht in `run.sh`, meldet keine Zuweisung U₁). Das ist OPR §3.4.

**[H]+[N] Satz 3.** Unter den Eingängen (E1)–(E6) gibt es bei u = 0 keine gesättigte Lage mit ρ′ = 1, κ₀ = 12, ker T = 0 und K4. Insbesondere fallen die Fälle (B) und (C) aus OPR §5.1 bei j = 14, alle 189 Geradenlagen von (C) eingeschlossen, und alle Fälle bei j = 13.

Die Zeilen D₀ = 1 decken sich mit Satz 1 aus OPR und dienen als Kontrolle.

### 4.2 Reserve

**[N]** Mit verschärften oder gelockerten Bedingungen (`colsearch.py` mit `relmin=` und `budget+`, nicht in `run.sh`, Laufzeiten auf einem Kern):

| Fall | Abwandlung | Spaltenkonfigurationen |
|---|---|---:|
| j = 14, D₀ = 1 | (R) mit 4 statt 6 | 0 |
| j = 14, D₀ = 1 | (R) mit 3 statt 6 | 32 Blätter (gegen Satz 1 nicht im Widerspruch: zwei Punkte außerhalb von Σ) |
| j = 14, D₀ = 1 | Budget 21 (wirkungslos), (R) mit 0 | höchstens 2 Relationspunkte außerhalb von Σ |
| j = 14, D₀ = 2 | (R) mit 5 statt 6 | 0 |
| j = 14, D₀ = 2 | (R) mit 4 statt 6 | 92 Blätter |
| j = 14, D₀ = 2 | Budget 9 oder 10 statt 8 | 0 |

**[H]** Daraus: Bei D₀ = 1 braucht der Ausschluss das Budget nicht. Das passt zu Satz 1, der ebenfalls ohne Budget auskommt. Bei D₀ = 2 hat der Ausschluss zwei Einheiten Luft im Budget und eine in (R). Ob er dort ganz ohne Budget gilt, habe ich nicht zu Ende gerechnet (§7). Die Spalte `maxrel` der Referenzausgaben (größte Zahl von Relationspunkten außerhalb von Σ unter den Blättern, die (DI), (C0) und (B) erfüllen; gezählt nur in Zuweisungen, die die optimistische Relationszahl von Schritt 3 bestehen) ist in allen fünf Fällen höchstens 2.

### 4.3 Warum (B) und (C) jetzt fallen

**[H]** OPR hat nur das Element π von Hom(U, A/Q) benutzt (Lemma Ü). Lemma T verlangt die Injektivität auf allen 2 dim U Richtungen. In einer Gruppe vom Rang 2 braucht man also vier Mitglieder mit linear unabhängigen Tensoren, im Rang 3 sechs. Jedes Relationsmitglied außerhalb der Sondergruppen hat in den Farben 1 und 2 nur den Tensor p⊗n, der auf π verschwindet. Die Defektträger müssen also in jeder ihrer Gruppen mehrere Richtungen zugleich decken. In der Aufzählung reicht das mit (C0) und (B) für den Ausschluss. Einen Beweis von Hand habe ich nicht (§7).

## 5. Übertrag des Arguments aus AGR Fall A

**[H]** AGR §3 (Schritte 3–5) schließt bei ρ′ = 1, κ₀ = 13, j = 14 so: ker Φ = K, dim L_{c_ρ} = n_{c_ρ}(M) = 3, die Punktrelation gibt Vektoren v_α ∈ L₀ ∩ L₁ mit (v_α)_i = α(r_i) auf einer Menge S₂ von Einzelpunkten außerhalb von supp(M), daraus e_c = dim L_c − n_c(M) ≥ 2, also n = (3, 3, 3) und m ∈ {9, 10}, und der Rohtest für n = (3, 3, 3) scheitert.

Bei κ₀ = 12 und u = 0:

- **ker Φ = K** gilt (E1). AGR benutzt dafür nichts, was an κ₀ = 13 hängt.
- **Schritt 4** überträgt sich: Für α ∈ A* ist r_α = Σ_P α(P)·1_{S_P}, und (r_α, 0) ∈ K (in der Farbe-0-Konvention von OPR) gibt r_α = l₀ + ι_α mit ι_α ∈ L₁ ∩ L₂. Das ist ι aus (E6), ι_α = (α(c_i))_i. Außerhalb der Sondergruppen ist l₀ = 0, also (ι_α)_i = α(p_i) für i ∈ S. Daraus folgt dim(L₁ ∩ L₂) ≥ dim⟨p : p ∉ Σ Relationspunkt⟩. Bei |Σ| ≤ 2 sind das mindestens vier Punkte, also dim(L₁ ∩ L₂) = 3 oder mehr. Das ist Schritt 3 der Aufzählung (Kosten₂ ≥ dim⟨Spalten⟩).
- **Die Schritte mit M** haben kein Gegenstück: Es gibt kein Kernwort, also keine Wörter M|_{c,p} im Kern der Projektion, keine Schranke e_c ≥ 2 und keine Gleichung dim L₂ = n₂(M). Aus der Dimension allein folgt nichts: dim L₁ + dim L₂ = 24 − j − D₀ ≥ 8 ≥ 3 + 3.
- **Schritt 5** (Rohtest über alle n = (3, 3, 3)-Träger) hat kein Gegenstück, weil es keinen Träger gibt.
- **Satz P** ((P-a)–(P-e)) spricht über die Budgetzeilen der aktiven Ω (Q_c, t_c, gap_c). Er sagt nichts über die Inaktivmodelle und wird hier nicht gebraucht.
- **u = 0:** Die Schritte 3–5 benutzen u nicht. AGR merkt das selbst an (Nebenbefund am Ende von §3). Bei u = 0 ist κ₀ = 13 aber schon durch OUNb §4 ausgeschlossen.

Ergebnis: Der Übertrag trägt genau den Teil, den OPR §3.4 schon als Spalten c_i hatte. Für den Ausschluss braucht es zusätzlich die volle Injektivität (Lemma T) in allen Gruppen und das Budget.

## 6. Restregister bei u = 0 (nichtbinäres H6)

| Lage | Stand | Art |
|---|---|---|
| ρ′ = 0, κ₀ = 12 | ausgeschlossen (OHS §5, OUR §3) | [Ü] |
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation | offen, gesättigt (OUNb §3.4) | [Ü] |
| ρ′ = 0, κ₀ ≤ 11 mit Gruppenrelation, κ₀ ≤ 10 ohne | offen, ungesättigt | [Ü] |
| ρ′ = 1, κ₀ ∈ {13, 14} | ausgeschlossen (OUNa, OUNb §4) | [Ü] |
| **ρ′ = 1, κ₀ = 12 ohne Gruppenrelation** | **ausgeschlossen (Satz 3)**, j = 13 und j = 14, beide Y-Lagen | [H], [N] |
| ρ′ = 1, κ₀ = 12 mit Gruppenrelation, κ₀ ≤ 11 | offen, ungesättigt (unverändert) | [Ü] |
| ρ′ ≥ 2 | kommt bei u = 0 nicht vor (OUR §4.1) | [Ü] |

**[V]** Satz 2 braucht ker T = 0 nur für (B) über Σ_c dim L_c = 24 − j. Bei ker T ≠ 0 ist K kleiner als die Summe; ob eine angepasste Fassung die ungesättigten Lagen mit ρ′ = 1 trägt, habe ich nicht untersucht. Bei ungesättigten Lagen fehlt die Zerlegung (E6) (OPR §5.3).

## 7. Grenzen und Hängestellen

- **Kein Beweis von Hand.** Satz 3 ist eine vollständige Aufzählung, kein Strukturargument. Gesucht wäre ein Satz der Form „Unter (DI) und (C0) tragen höchstens |Σ| + 2 Punkte eine Relation“. Für D₀ = 1 ist das Satz 1 (OPR). Für D₀ = 2 zeigt die Rechnung höchstens drei Punkte außerhalb von Σ bei Budget 8 (§4.2, (R) mit 5 gibt 0); ein Lauf ohne Budget (`colsearch.py 14 2 relmin=0 budget+13`) kam in 28 Minuten nicht zu Ende und wurde abgebrochen.
- **Eingänge.** Der Ausschluss hängt an (E1)–(E6) und damit an AGU, OUNb, OUR/OHS und OPR, die alle nicht gegengelesen sind. Hilfssatz 2 (E4) wird nur in (R) gebraucht, Hilfssatz 1 (E3) nur für die Fallliste D₀ ≤ 2 + s₀.
- **Programm.** Die Vollständigkeit der Aufzählung hängt an Lemma M und an den Schnitten in Schritt 2–4 (§4.1). Gegenproben in §8.

## 8. Reproduktion und Gegenproben

**[N]** `sh run.sh` im Programmordner. Benötigt python3 (nur Standardbibliothek), cmp, grep und sed, kein pip, keinen Compiler. `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python läuft mit `-I -B`. Höchstens zwei Jobs laufen gleichzeitig. Geschrieben wird nur in `OUT` (Vorgabe `mktemp -d`). Der Fall j = 13, D₀ = 3 läuft in zwei Hälften (`part=0/2`, `part=1/2`) auf den zwei Kernen.

Schritte:

1. `verify.py di 1 20000`: Lemma T gegen die Probe über alle linearen Abbildungen, gegen `ref/di.txt`, keine Abweichung.
2. `colsearch.py` für die fünf Fälle von §4.1, gegen `ref/c14_1.txt`, `ref/c14_2.txt`, `ref/c13_1.txt`, `ref/c13_2.txt`, `ref/c13_3a.txt`, `ref/c13_3b.txt`. Jede Ausgabe muss `survivors=0` melden und darf keine Typzeile enthalten.
3. Verfälschte Bedingungen, die Konfigurationen liefern müssen:
   - (a) j = 14, D₀ = 1, (R) mit 3 statt 6: 32 Blätter (`ref/f14_1.txt`).
   - (b) j = 14, D₀ = 2, (R) mit 4 statt 6: 92 Blätter (`ref/f14_2.txt`).
   
   `verify.py surv` prüft jede ausgegebene Typmenge noch einmal mit der Probe über alle linearen Abbildungen und einer eigenen Spannraumrechnung: Alle erfüllen die verfälschten Bedingungen, keine die echten (R mit 6). Damit ist gezeigt, dass die Suche Konfigurationen findet, wenn es welche gibt, und dass der Ausschluss an (R) hängt.
4. Eine verfälschte Referenz (`survivors=0` → `survivors=1`) wird von `cmp` abgelehnt.

Der Prüfer vergleicht seine Ausgaben selbst mit `ref/`. Die SHA-256 der Referenzen stehen in `ref/SHA256SUMS`.

**[N]** Probelauf `taskset -c 0,1 sh run.sh`: Rückgabecode 0, alle Prüfungen bestanden, 423 Sekunden Wandzeit (13 Minuten Prozessorzeit).

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/V-OH6PR-h6-punktrelation.md`, `versuche/README.md`, die Liste von `versuche/`, OPR ganz (mit `twolines.py`, `run.sh`, `README.md` seines Ordners), AGR ganz, OUNb §§1–5.2, aus AGU die Stellen zu Hilfssatz 1 und 2. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: etwa 1,7 Kernstunden. Davon entfallen etwa 28 Minuten auf einen abgebrochenen Lauf ohne Budget bei dim L₀ = 2 (§7), etwa 25 Minuten auf zwei Läufe von j = 13, dim L₀ = 3 (einer davon vor einer Beschleunigung abgebrochen), etwa 26 Minuten auf zwei volle Läufe von `run.sh` und der Rest auf Einzelläufe und die Abwandlungen von §4.2. Jeder Rechenblock lag unter 30 Minuten.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
