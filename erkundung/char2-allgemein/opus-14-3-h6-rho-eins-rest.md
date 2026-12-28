Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1: Lagen mit Gruppenrelation und ungesättigte Lagen

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-rho-eins-rest.md` (Auftragsnummer `opus-14-3-h6-rho-eins-rest`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-rho-eins-rest/`. Gescheiterte Ansätze: `versuche/V-OH6RER-h6-rho-eins-rest.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OPR = `opus-14-3-h6-punktrelation.md` (Lemma L, Zerlegung §3.4)
- OPRR = `opus-14-3-h6-punktrelation-rest.md` (Lemma T, Satz 2, Satz 3, Lemma M)
- OUNb = `opus-14-3-h6-u-null-gesaettigt-b.md` (Rahmen §2, Lemma S mit den Werten f_j, Ausschluss κ₀ ∈ {13, 14})
- OUR = `opus-14-3-h6-u-null-rest.md` und OHS = `opus-14-3-h6-saettigt.md` (Struktur von K, Sättigung)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 und 2)

**Keiner dieser Berichte ist gegengelesen.** OPRR ist mein eigener Vorbericht. Jeder Schluss hier hängt an ihnen. Was woran hängt, steht in der Spalte „hängt an“ von §1 und in §2.

## 1. Ergebnis

Die Lagen mit ρ′ = 1 bei u = 0 sind **nicht alle geschlossen**. Geschlossen ist ein großer Teil; das Restregister ist kleiner und nach Fällen (κ₀, k, r, Fall, j) genau angegeben (§9). Neu ist eine Kennzahl r ∈ {0, 1, 2, 3} jeder Lage (Lemma Z). Sie misst, wie weit die Punktrelation außerhalb von Im T liegt.

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| Angepasste Fassung von Satz 2 (§3) | Bei κ₀ = 12 heißt ker T ≠ 0 schon k = 1, rank T = 11, also **ungesättigt**. Dann fehlen beide Stützen von Satz 2: die Gleichung Σ_c dim L_c = 24 − j und die Zerlegung (E6). Eine Fassung „Satz 2 mit anderem Budget“ gibt es nicht. Ersatz: Lemma Z und Lemma G. | [H] | OUNb §2, Satz D |
| **Lemma Z** (§4) | Ersatz für (E6) ohne Sättigung: Spalten c̄_i ∈ A/V_r mit allen Eigenschaften von (E6) modulo V_r, dim V_r = r ≤ 12 − rank T. Bei r = 0 ist das (E6) selbst, auch ungesättigt. | [H] | OPR §2 (Punktrelation in einer Farbe) |
| **Lemma T′** (§5) | Lemma T modulo einem Teilraum W, in Geradenform: Injektivität ⇔ Σ_L dim V̄_L − dim ∩_L V̄_L = 2 dim Ū. | [H], [N] | – |
| **Lemma G** (§6) | Σ_c dim L_c ≤ 2κ₀ − j + k − e und j + rank T + e − [Fall I] ≤ f_j, mit e ≥ r in Fall I. Daraus eine Schranke Tot(κ₀, k, r, Fall, j) für die Spaltenkosten, höchstens 14. Dazu die Kapazität 2 dim L_{c,Q} ≤ n_{c,Q}. | [H] | Lemma S (OUNb §2), Satz D, OPR Lemma L |
| **Satz 4** (§7) | Jede Lage mit K4 liefert eine Spaltenkonfiguration modulo V_r mit (DI′), (R′), (K) zu N = κ₀ und (G) zu Tot. | [H] | Lemma Z, T′, G; OPR Lemma L; AGU Hilfssatz 2 |
| **Satz 5** (§8) | Vollständige Aufzählung für r = 0, 1, 2, mit der Verteilung aller Konfigurationen nach Gesamtkosten und Kapazität. | [N] | Satz 4 |
| **r = 0** | **ausgeschlossen** außer in drei Fällen (κ₀, k, j) = (12, 1, 11), (12, 1, 12), (11, 1, 10). In allen dreien gilt **Gleichheit in Lemma S** (dim B_in = f_j). Ausgeschlossen sind damit insbesondere jede Lage mit k = 0 und r = 0, also die gesättigte Lage κ₀ = 12, ker T = 0 (noch einmal, mit anderen Bedingungen als Satz 3 von OPRR), und jede Lage mit κ₀ ≤ 10 und r = 0. | [H], [N] | Satz 4, Satz 5 |
| **r = 1** | **ausgeschlossen** bei k = 0 (also bei κ₀ ≤ 8 und bei κ₀ = 9, 10, 11 ohne Gruppenrelation). Offen bei k = 1: κ₀ = 9, 10, 11, 12, mit den j aus §9. | [H], [N] | wie oben |
| **r = 2** | ausgeschlossen nur bei κ₀ ≤ 5. Offen bei κ₀ = 6 bis 11 (§9). | [H], [N] | wie oben |
| **r = 3** | nicht untersucht: Modulo V₃ = A tragen die Spalten nichts. Offen, wo Lemma G nicht schon schließt (rank T ≤ 9). | [H] | – |

**Genaue Stellen** (§9): (a) Bei r = 0 bleiben nur die Fälle mit Gleichheit in Lemma S. Gesucht ist die Struktur der Gleichheitsfälle von Lemma S. (b) Bei r ≥ 1 geht die Klasse R_α mit α ∉ ker r̄ in die Abstraktion nicht ein. Gesucht ist eine Aussage, die diese Klasse mit den Inaktiven verbindet.

## 2. Rahmen und Eingänge

**[Ü]** (OUNb §2, OPR §2, OHS §3.1.) A = F₂³, Punkte sind die sieben Vektoren ≠ 0. X = F₂¹⁴. G′ = ⊕_{c,P} W′_{c,P} hat die Dimension 25 + ρ′ = 26, s: G′ → X ist die Summe, J′ = ker s hat die Dimension 12. Der Kern der Abbildung G′ → B (P⊗-Einbettung) hat die Dimension ρ′ = 1. Jedes der κ₀ Inaktiven i hat eine orientierte Gerade ℓ_i = {p_i, q_i, r_i}, r_i = p_i + q_i, und trägt die Werte a_i in (0, p_i), b_i in (1, q_i), a_i + b_i in (2, r_i). g_i ∈ J′ ist das Element mit diesen drei Werten, T: F₂^{κ₀} → J′, e_i ↦ g_i, k = dim ker T. W^in_{c,P} ⊂ W′_{c,P} ist der Spann der Inaktivwerte, G′_in = ⊕ W^in_{c,P}, b′_in = dim G′_in, X_in = s(G′_in), j = dim X_in, B_in = Σ_{c,P} P⊗W^in_{c,P}. L_{c,P} ⊂ F₂^{(c,P)} ist der Relationsraum der Werte der Inaktiven in (c, P), L_c = ⊕_P L_{c,P}, n_{c,P} die Zahl der Inaktiven in (c, P). Gesättigt heißt rank T = 12.

Die Punktrelation liegt in einer Farbe, durch Farbsymmetrie in Farbe 0: w = (w_P)_P ∈ G′₀ = ⊕_P W′_{0,P}, Σ_P P⊗w_P = 0, und w erzeugt den Kern von G′ → B (OPR §2). Sonderpunkte sind die P mit L_{0,P} ≠ 0.

Eingänge (alle nicht gegengelesen):

- (E1′) **OPR Lemma L**: Gilt K4, so ist jedes D_{c,Q} auf (A/Q)⊗L_{c,Q} injektiv. OPR §5 merkt an, dass der Beweis nur Λ ∈ A⊗K braucht und ohne Sättigung gilt. Den Beweis habe ich für OPRR nachvollzogen; die Stelle „ohne Sättigung“ übernehme ich. [Ü]
- (E2′) **AGU Hilfssatz 2**: w_P ≠ 0 an mindestens sechs Punkten. Gilt für jede reine Punktrelation. [Ü]
- (E3′) **Lemma S** (OUNb §2, AGU §2): Die reinen Tensoren mit Rechtsteil in einem j-dimensionalen Raum spannen höchstens f_j Dimensionen, f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27. [Ü]
- (E4′) **Satz D**: ker T hat Mindestgewicht 9. [Ü] Daraus [H]: Bei κ₀ ≤ 13 ist k ≤ 1 (drei Wörter a, b, a + b vom Gewicht ≥ 9 bräuchten 2|supp a ∪ supp b| ≥ 27), und k = 1 nur bei κ₀ ≥ 9.
- (E5′) **κ₀ ≤ 12** bei u = 0, ρ′ = 1 (OUNb §4 schließt κ₀ ∈ {13, 14} aus). [Ü]

Nicht gebraucht werden: Sättigung, ker T = 0, Lemma R, Hilfssatz 1 von AGU, die Zeilen aus OUR und die Bedingung (C0) aus OPRR.

## 3. Angepasste Fassung von Satz 2 bei ker T ≠ 0

**[H]** Satz 2 (OPRR §3.3) stützt sich auf zwei Dinge: (E1) Σ_c dim L_c = 24 − j (aus Sättigung und ker T = 0) und (E6) die Zerlegung der Punktrelation (aus der Sättigung). Bei κ₀ = 12 und ker T ≠ 0 ist nach (E4′) k = 1 und rank T = 11 < 12 = dim J′. Die Lage ist **ungesättigt**. Gesättigte Lagen mit ker T ≠ 0 gibt es nur bei κ₀ ∈ {13, 14}, und die sind ausgeschlossen (E5′).

Meine Vermutung in OPRR §6 („Satz 2 braucht ker T = 0 nur für (B)“) war also zu eng: Bei ker T ≠ 0 fehlt auch (E6). Die folgenden Abschnitte ersetzen (E6) durch Lemma Z (Spalten modulo V_r) und (B) durch Lemma G (eine Schranke für die Summe über alle drei Farben).

## 4. Lemma Z: Spalten ohne Sättigung

Für α ∈ A* sei R_α ∈ G′₀ das Element mit den Komponenten α(P)·w_P.

**[H] Lemma Z.**

1. R_α ∈ J′ ∩ G′₀, und α ↦ R_α ist linear.
2. T^{-1}(G′₀) = L₁ ∩ L₂ =: I.
3. Sei r̄: A* → J′/Im T, α ↦ R_α + Im T, r = rank r̄ und V_r = {v ∈ A : α(v) = 0 für alle α ∈ ker r̄}, dim V_r = r. Dann ist r ≤ 12 − rank T.
4. Es gibt Spalten c̄_i ∈ A/V_r und Teilmengen S_P ⊂ (0, P) (S_P = ∅ für P ∈ V_r) mit
   - ι := Σ_i c̄_i⊗e_i ∈ (A/V_r)⊗I,
   - Λ₀ := Σ_i (c̄_i + p̄_i·[i ∈ S])⊗e_i ∈ (A/V_r)⊗L₀,
   - w_P = Σ_{i∈S_P} a_i für P ∉ V_r, insbesondere w_P ∈ W^in_{0,P}.
5. Ist L_{0,P} = 0 und P ∉ V_r, so ist c̄_i = P̄·[i ∈ S_P] für alle i in (0, P).
6. Ist P ∉ V_r und w_P ≠ 0, so hat (0, P) ein Mitglied i mit c̄_i ≠ 0.
7. Bei r = 0 ist das genau die Zerlegung (E6) aus OPR §3.4, ohne Sättigung.

*Beweis.* (1) Wendet man α⊗id auf Σ_P P⊗w_P = 0 an, folgt Σ_P α(P) w_P = 0 in X, also s(R_α) = 0. (2) T(x) hat in (1, Q) die Komponente Σ_{i∈(1,Q)} x_i b_i. Sie ist null genau für x|_{(1,Q)} ∈ L_{1,Q}. Ebenso Farbe 2. (3) J′/Im T hat die Dimension 12 − rank T. (4) Für α ∈ ker r̄ ist R_α ∈ Im T ∩ G′₀, also R_α = T(ι_α) mit ι_α ∈ I nach (2). Auf einer Basis von ker r̄ gewählt und linear fortgesetzt, ist α ↦ ι_α linear. Also ist ι ∈ (ker r̄)*⊗I, und (ker r̄)* = A/V_r. Die Farbe-0-Komponente von T(ι_α) = R_α in (0, P) lautet

    Σ_{i∈(0,P)} α(c̄_i)·a_i = α(P)·w_P     für alle α ∈ ker r̄.      (Z)

Für P ∉ V_r gibt es α ∈ ker r̄ mit α(P) = 1. Dann liegt w_P im Spann der a_i, also in W^in_{0,P}. Wähle S_P mit w_P = Σ_{i∈S_P} a_i. Dann sagt (Z): Σ_{i∈(0,P)} (α(c̄_i) + α(P)[i ∈ S_P]) a_i = 0, also (α(c̄′_i))_i ∈ L_{0,P}. Für P ∈ V_r ist α(P) = 0 auf ker r̄, und (Z) gibt dasselbe mit S_P = ∅. (5) Ist L_{0,P} = 0, so ist α(c̄_i) + α(P)[i ∈ S_P] = 0 für alle α ∈ ker r̄ = (A/V_r)*. (6) Mit α(P) = 1 ist die linke Seite von (Z) gleich w_P ≠ 0, also α(c̄_i) ≠ 0 für ein i. (7) V₀ = 0. ∎

**[H] Fall I und Fall II.** Fall I: w ∈ G′_in (alle w_P ∈ W^in_{0,P}). Fall II: sonst. In Fall II liegt ein P mit w_P ∉ W^in_{0,P} nach (4) in V_r, also ist r ≥ 1. In einer gesättigten Lage ist Im T = J′, also r = 0 und Fall I. Bei r = 0 gilt immer Fall I (R_α ∈ Im T ⊂ G′_in).

## 5. Lemma T′: Injektivität modulo W in Geradenform

Sei W ⊂ A ein Teilraum, (c, Q) eine Gruppe, ihre Mitglieder i mit Spalten c̄_i ∈ A/W und Formen n_i (Kern ℓ_i ∋ Q). Ū = ⟨c̄_i⟩, C = {(α(c̄_i))_i : α ∈ (A/W)*}. Für jede der drei Geraden L durch Q sei V̄_L = ⟨c̄_i : ℓ_i = L⟩ und n_L ihre Form.

**[H] Lemma T′.** D_{c,Q} ist auf (A/Q)⊗C genau dann injektiv, wenn Σ_L dim V̄_L − dim(V̄_{L₁} ∩ V̄_{L₂} ∩ V̄_{L₃}) = 2 dim Ū. Gleichwertig: Die Tensoren c_i⊗n_i (c_i ein Urbild in A) spannen zusammen mit W⊗Q^⊥ den Raum U⊗Q^⊥ auf, U = Urbild von Ū.

*Beweis.* Wie Lemma T (OPRR §3.1): C ≅ Ū*, (A/Q)⊗C ≅ Hom(Ū, A/Q), D(h) = (n̄_i(h(c̄_i)))_i. Injektiv heißt: Die Funktionale spannen Hom(Ū, A/Q)* ≅ Ū⊗Q^⊥ auf. Ihr Spann ist Σ_L V̄_L⊗n_L. Mit n_{L₃} = n_{L₁} + n_{L₂} ist die Abbildung ⊕_L V̄_L → Ū⊗Q^⊥, (v₁, v₂, v₃) ↦ (v₁ + v₃)⊗n_{L₁} + (v₂ + v₃)⊗n_{L₂}, und ihr Kern ist {(v, v, v) : v ∈ ∩_L V̄_L}. Also hat der Spann die Dimension Σ dim V̄_L − dim ∩ V̄_L, und dim Ū⊗Q^⊥ = 2 dim Ū. Die zweite Form: Ū⊗Q^⊥ = (U⊗Q^⊥)/(W⊗Q^⊥). ∎

Der Spann Σ_L V̄_L⊗n_L wächst mit den V̄_L. Ein Test, der mit größeren V̄_L scheitert, scheitert auch mit kleineren.

**[N]** `verify.py di W 1 2000` für W = 0, ⟨Punkt⟩, Ebene: Auf allen Gruppen mit höchstens drei Mitgliedern und Zufallsgruppen (je 18 263 Gruppen) stimmen drei Tests überein: eine Probe über alle 512 linearen Abbildungen g: A → A mit g(W) = 0 (g(c_i) ∈ ℓ_i für alle i und g(c_i) ∉ ⟨Q⟩ für ein i heißt nicht injektiv), der Tensorrang und die Geradenform. W = 0: 1 091 injektiv, 17 172 nicht; W = ⟨Punkt⟩: 3 294 und 14 969; W = Ebene: 9 285 und 8 978. Keine Abweichung.

## 6. Lemma G: Schranken für Σ_c dim L_c

**[H] Lemma G.** Bei u = 0, ρ′ = 1, κ₀ ≤ 12 sei e = dim (J′ ∩ G′_in)/Im T. Dann gilt:

1. Σ_c dim L_c = 3κ₀ − b′_in = 2κ₀ − j + k − e.
2. dim B_in = b′_in − 1 in Fall I und dim B_in = b′_in in Fall II. Mit Lemma S: j + rank T + e − [Fall I] ≤ f_j.
3. In Fall I ist e ≥ r. In Fall II ist e ≥ 0 (und r ≥ 1).
4. (Kapazität, mit K4) 2 dim L_{c,Q} ≤ n_{c,Q} für jede Gruppe, Σ_Q n_{c,Q} = κ₀.

*Beweis.* (1) dim L_{c,P} = n_{c,P} − dim W^in_{c,P}, summiert 3κ₀ − b′_in. s: G′_in → X_in ist surjektiv mit Kern J′ ∩ G′_in ⊃ Im T, also b′_in = j + rank T + e, und rank T = κ₀ − k. (2) B_in ist das Bild von G′_in unter G′ → B. Der Kern dieser Abbildung ist ⟨w⟩. In Fall I liegt w in G′_in, in Fall II nicht. B_in besteht aus reinen Tensoren mit Rechtsteil in X_in, nach Lemma S ist dim B_in ≤ f_j. (3) In Fall I liegen alle R_α in J′ ∩ G′_in, und ihre Klassen modulo Im T spannen einen r-dimensionalen Raum. (4) Lemma L: D_{c,Q} ist auf (A/Q)⊗L_{c,Q} (Dimension 2 dim L_{c,Q}) injektiv und bildet nach F₂^{n_{c,Q}} ab. ∎

**Fallschranke.** Für einen Fall (κ₀, k, r, Fall, j) mit k ≤ 1 (k = 1 nur bei κ₀ ≥ 9), r ≤ 12 − rank T und j zulässig nach (2) mit dem kleinsten e aus (3) ist

    Σ_c dim L_c ≤ Tot := 2κ₀ − j + k − e_min,     e_min = r in Fall I, 0 in Fall II.

`src/cases.py` zählt alle Fälle auf (Spalte `slackS` = f_j minus die linke Seite von (2), also null bei Gleichheit in Lemma S). Die größten Werte:

| Fall | Tot |
|---|---:|
| κ₀ = 12, k = 1, r = 0, j = 11 | 14 |
| κ₀ = 12, k = 1, r = 0, j = 12 | 13 |
| κ₀ = 11, k = 1, r = 0, j = 10 | 13 |
| κ₀ = 12, k = 1, r = 1, Fall II, j = 13 | 12 |
| κ₀ = 11, k = 1, r ∈ {1, 2}, Fall II, j = 11 | 12 |
| κ₀ = 12, k = 0 (gesättigt), r = 0 | 11 (j = 13) |

Fälle mit Tot < 0 sind durch Lemma G allein ausgeschlossen. Die Zeile κ₀ = 12, k = 0 gibt 24 − 13 = 11, wie (B) in OPRR für die drei Farben zusammen.

## 7. Satz 4: Spaltenkonfigurationen modulo W

Eine **Spaltenkonfiguration modulo W** zu (N, relmin, Tot) besteht aus Spannräumen U₀[P], U₁[Q], U₂[R] (Teilräume von A, die W enthalten) und der maximalen Typmenge 𝒯_max: alle (p, q, c̄, c̄′) mit Gerade {p, q, p + q}, c̄ ∈ U₁[q] ∩ U₂[p + q] (modulo W), c̄′ ∈ U₀[p] ∩ {c̄, c̄ + p̄}, (c̄, c̄′) ≠ (0, 0). Mit T₀[x] = U₀[x] + ⟨x⟩ sind die Geradenräume von 𝒯_max für die Gerade L = {X, a, b}:

- Farbe 1, Gruppe X: V_L = U₁[X] ∩ U₂[b] ∩ T₀[a] + U₁[X] ∩ U₂[a] ∩ T₀[b];
- Farbe 2, Gruppe X: V_L = U₂[X] ∩ U₁[b] ∩ T₀[a] + U₂[X] ∩ U₁[a] ∩ T₀[b];
- Farbe 0, Gruppe X: V_L = U₀[X] ∩ (U₁[a] ∩ U₂[b] + ⟨X⟩) + U₀[X] ∩ (U₁[b] ∩ U₂[a] + ⟨X⟩).

Bedingungen (dim̄ = Dimension modulo W):

- **(DI′)** In jeder Gruppe aller drei Farben: Σ_L V_L + W = U und Lemma T′.
- **(R′)** |W − 0| + #{P ∉ W : es gibt eine Gerade {P, q, r} mit U₁[q] ∩ U₂[r] ∩ T₀[P] ⊄ W} ≥ relmin.
- **(K)** Σ_Q 2 dim̄ U₁[Q] ≤ N, Σ_R 2 dim̄ U₂[R] ≤ N, Σ_P 2 dim̄ U₀[P] + max(0, relmin − |W − 0| − #{Relationspunkte P ∉ W mit U₀[P] ≠ W}) ≤ N.
- **(G)** Σ dim̄ U₀ + Σ dim̄ U₁ + Σ dim̄ U₂ ≤ Tot.

**[H] Satz 4.** Erfüllt eine Lage bei u = 0, ρ′ = 1 die Bedingung K4, und liegt sie im Fall (κ₀, k, r, Fall, j), so sind die Spannräume ihrer Spalten (U₁[Q] = Urbild von ⟨c̄_i : i ∈ (1, Q)⟩, ebenso U₂, und U₀[P] = Urbild von ⟨c̄′_i : i ∈ (0, P)⟩) eine Spaltenkonfiguration modulo V_r zu (κ₀, 6, Tot).

*Beweis.* Die Typen der Inaktiven liegen in 𝒯_max ihrer Spannräume, und 𝒯_max hat dieselben Spannräume (wie Lemma M in OPRR). (DI′): Der Spaltencode von ι in (1, Q) liegt in L_{1,Q} (Lemma Z (4)), Lemma L gibt Injektivität auf (A/Q)⊗L_{1,Q}, also auf dem Teilraum; Lemma T′. Mehr Typen bei gleichem Spann vergrößern die V_L und erhalten die Injektivität. Farbe 2 ebenso, Farbe 0 mit Λ₀. (R′): Hilfssatz 2 gibt sechs Punkte mit w_P ≠ 0. Punkte in V_r zählen ohne Prüfung. Für P ∉ V_r gibt Lemma Z (6) ein Mitglied i von (0, P) mit c̄_i ≠ 0. Sein Typ liegt in 𝒯_max, also c̄_i ∈ U₁[q_i] ∩ U₂[r_i] ∩ T₀[P] und c̄_i ∉ W. (K): Lemma G (4) mit dim̄ U_{c,Q} ≤ dim L_{c,Q}. In Farbe 0 hat jeder Relationspunkt ein Mitglied, und eine Gruppe mit U₀[P] ≠ W hat schon 2 dim̄ U₀[P] Mitglieder. (G): dim̄ U_{c,Q} ≤ dim L_{c,Q} (der Spaltencode liegt in L_{c,Q} und hat die Dimension dim̄ U_{c,Q}) und die Fallschranke. ∎

Gegenüber Satz 2 aus OPRR zählen die Sonderpunkte nicht mehr frei als Relationspunkte (jeder Punkt außerhalb von W braucht ein Mitglied mit Spalte ≠ 0), die Fallliste und (C0) fallen weg, und (K), (G) ersetzen (B).

## 8. Satz 5: Die Aufzählung

**[N]** `src/csp.cpp`. Verfahren:

1. Alle Zuweisungen U₀ mit Σ 2 dim̄ U₀[P] ≤ N, bis auf den Stabilisator von W in GL₃(F₂) (kleinster Code der Bahn). Bei W = 0, N = 12: 4 029 936 Zuweisungen in 24 927 Bahnen.
2. Je Bahn ein Suchbaum über die 14 Unbekannten U₁[Q], U₂[R] (Wertebereiche: die Teilräume ⊃ W). Nach jedem Schritt wird gefiltert: (DI′) in Farbe 1 und 2 für jeden Wert der eigenen Gruppe mit den oberen Schranken (Summe des Wertebereichs) der übrigen Unbekannten, (DI′) in Farbe 0, (R′) und (K) Farbe 0 mit den oberen Schranken, (K) Farbe 1, 2 und (G) mit den kleinsten Dimensionen.
3. Am Blatt die exakte Prüfung aller Bedingungen. Ausgabe: Zahl der Konfigurationen und ihre Verteilung nach Gesamtkosten t und größter Kapazitätsnutzung c = max(2 Σ dim̄ U₁, 2 Σ dim̄ U₂, Farbe-0-Zahl aus (K)).

**[H] Vollständigkeit.** Jede Filterregel ist monoton: Die V_L aller Gruppen wachsen mit den Spannräumen der anderen Unbekannten (§7), der Spann Σ_L V̄_L⊗n_L also auch (Bemerkung nach Lemma T′), und Σ V_L + W = U wird mit größeren V_L nur leichter. Die Zahl der Relationspunkte in (R′) wächst, die Farbe-0-Zahl in (K) fällt mit ihr. Die Kosten in (K) und (G) sind mit den kleinsten Dimensionen am kleinsten. Ein Wert, der mit den oberen Schranken scheitert, scheitert mit jeder Wahl. Die Bahnenreduktion ist zulässig, weil der Stabilisator von W Punkte, Geraden, Teilräume und Dimensionen modulo W erhält. Konfigurationen zu kleinerem (N, Tot) sind genau die Konfigurationen zu größerem (N, Tot) mit c ≤ N und t ≤ Tot; die Verteilung gibt also alle Fälle auf einmal.

**[N]** Läufe (Referenzen in `ref/`):

| r | W | Lauf | Konfigurationen | Verteilung (t, c): Anzahl |
|---:|---|---|---:|---|
| 0 | 0 | `csp 1 12 6 total=14`, vier Viertel | 14 102 | (13, 11): 2 240; (14, 10): 256; (14, 11): 7 188; (14, 12): 4 418 |
| 1 | ⟨Punkt⟩ | `csp 3 12 6 total=12` | 17 218 | kleinste Gesamtkosten t = 10 (228, c = 8) |
| 2 | Ebene | `csp 15 11 6 total=12` | 14 559 | kleinste Gesamtkosten t = 5 (24, c = 6) |

Bei r = 0 hat jede Konfiguration Gesamtkosten 13 oder 14. Ein Viertel der W = 0-Bahnen braucht etwa 19 Minuten auf einem Kern (rund 470 Mio. Knoten).

**[N]+[H] Satz 5.** `cases.py` liest die drei Verteilungen und gibt für jeden Fall (κ₀, k, r, Fall, j) mit r ≤ 2 und Tot ≥ 0 die Zahl der Konfigurationen mit t ≤ Tot und c ≤ κ₀ (`ref/cases.txt`). Mit Satz 4 folgt: **Ein Fall ohne Konfiguration kommt unter K4 nicht vor.** Das sind alle Fälle außer den 56 Zeilen mit Konfigurationen (3 mit r = 0, 13 mit r = 1, 40 mit r = 2) und den Fällen mit r = 3 (§9).

## 9. Restregister und Hängestellen

**[N]** Offene Fälle bei u = 0, ρ′ = 1 (aus `ref/cases.txt`; Tot nach Lemma G, N = κ₀, „Konf.“ = Zahl der Konfigurationen):

| κ₀ | k | r | Fall | j | Tot | slackS | Konf. |
|---:|---:|---:|---|---:|---:|---:|---:|
| 12 | 1 | 0 | I | 11 | 14 | 0 | 14 102 |
| 12 | 1 | 0 | I | 12 | 13 | 0 | 2 240 |
| 11 | 1 | 0 | I | 10 | 13 | 0 | 2 240 |
| 12 | 1 | 1 | I | 13 | 11 | 0 | 2 852 |
| 12 | 1 | 1 | I | 14 | 10 | 2 | 228 |
| 12 | 1 | 1 | II | 13 | 12 | 0 | 17 218 |
| 12 | 1 | 1 | II | 14 | 11 | 2 | 2 852 |
| 11 | 1 | 1 | I | 11, 12 | 11, 10 | 0, 0 | 2 852, 228 |
| 11 | 1 | 1 | II | 11, 12, 13 | 12, 11, 10 | 0, 0, 1 | 15 784, 2 852, 228 |
| 10 | 1 | 1 | I | 10 | 10 | 0 | 228 |
| 10 | 1 | 1 | II | 10, 11 | 11, 10 | 0, 1 | 2 852, 228 |
| 9 | 1 | 1 | II | 9 | 10 | 0 | 228 |
| 6 bis 11 | 0, 1 | 2 | I, II | 40 Zeilen in `ref/cases.txt` | | | |
| ≤ 10 (rank T ≤ 9) | 0, 1 | 3 | I, II | nicht gesucht | | | |

**Ausgeschlossen** (Satz 4, Satz 5, relativ zu den Eingängen):

- jede Lage mit r = 0 außer den drei Zeilen oben, insbesondere alle mit k = 0 (darunter die gesättigte Lage κ₀ = 12, ker T = 0) und alle mit κ₀ ≤ 10;
- jede Lage mit r = 1 und k = 0;
- jede Lage mit r = 2 und κ₀ ≤ 5;
- die Fälle mit Tot < 0 (Lemma G allein).

**[H] Hängestelle (a): Gleichheit in Lemma S.** Alle offenen Fälle mit r = 0 haben slackS = 0, also dim B_in = f_j: B_in ist ein extremaler Raum reiner Tensoren (j = 10, 11 mit f_j = 2j − 1, j = 12 mit f₁₂ = 22). Wäre bekannt, dass Gleichheit in Lemma S eine Struktur erzwingt, die mit einer Punktrelation in B_in unverträglich ist, fiele r = 0 ganz. Die Herleitung von f_j (`opus-14-3-kappa.md`, AGU §2) habe ich nicht gelesen. Auch die meisten offenen Fälle mit r = 1 haben slackS = 0.

**[H] Hängestelle (b): die Klassen R_α mit α ∉ ker r̄.** Für r ≥ 1 sieht die Abstraktion nur die Spalten modulo V_r. Bei r = 0 trägt ein Relationsmitglied außerhalb der Sondergruppen in seinen Gruppen der Farben 1 und 2 nur den Tensor P⊗n, der auf der Projektion π verschwindet (Lemma Ü). Modulo V_r fallen Richtungen weg, und Hebungen können Defekte tragen. Gesucht ist eine Aussage über R_{α₀} (α₀ ∉ ker r̄): in Fall I ein Element von K außerhalb von K_loc = (L₀,0) + (0,L₁) + diag(L₂), in Fall II ein Slotanteil von w an einem Punkt von V_r.

**[H] Hängestelle (c): r = 3.** Modulo V₃ = A tragen die Spalten nichts. Hier hilft nur ein Argument, das nicht über Spalten läuft.

**[V]** Ich vermute, dass die Fälle mit r = 0 an (a) hängen und nicht an der Abstraktion: Die Konfigurationen erreichen bei W = 0 nur Gesamtkosten 13 und 14, also genau die Fälle, in denen Lemma S mit Gleichheit gilt.

## 10. Grenzen

- **Kein Beweis von Hand** für Satz 5. Er ist eine vollständige Aufzählung. Die Vollständigkeit hängt an Lemma T′, der Monotonie in §8 und an der Bahnenreduktion.
- **Eingänge.** Die Ausschlüsse hängen an Lemma L (OPR), Hilfssatz 2 (AGU), Lemma S mit den Werten f_j (OUNb, AGU, `opus-14-3-kappa.md`), Satz D, dem Ausschluss κ₀ ∈ {13, 14} (OUNb §4) und an der Lage der Punktrelation in einer Farbe (OPR §2). Keiner dieser Berichte ist gegengelesen.
- **Abbruchregel.** Für r ≥ 1 habe ich einen Ansatz (Spalten modulo V_r mit verschärfter Fallschranke) zu Ende geführt. Er schließt r = 1 bei k = 0 und sonst nur Randfälle. Für die Hängestellen (a) bis (c) habe ich keinen weiteren Ansatz begonnen.
- **Bedingungen, die die Suche nicht nutzt:** Hilfssatz 1 von AGU (dim G′₀ ≥ 10, also dim L₀ ≤ κ₀ − 10 + s₀ mit s₀ Slots in Farbe 0), die Einzelwerte von e und der Slotzahl, und in Fall II die Lage des Slotanteils. Eine Farbe-0-Schranke aus Hilfssatz 1 hilft bei den offenen Fällen (12, 1, 11) und (11, 1, 10) nicht: Dort ist κ₀ − 10 + s ≥ κ₀/2 (s = 26 − b′_in = 4 bzw. 6), und D₀ ≤ κ₀/2 folgt schon aus (K). Bei (12, 1, 12) (s = 3, Schranke 5) habe ich sie nicht geprüft.

## 11. Reproduktion und Gegenproben

**[N]** `sh run.sh` im Programmordner. Benötigt einen C++-Compiler (g++, C++17), python3 (nur Standardbibliothek, Aufruf mit `-I -B`), cmp, grep, sed, awk, sha256sum. Höchstens zwei Prozesse laufen gleichzeitig. Geschrieben wird nur in ein Verzeichnis von `mktemp -d`.

1. Lemma T′: `verify.py di` für W = 0, ⟨Punkt⟩, Ebene; drei Tests ohne Abweichung; gegen `ref/di1.txt`, `ref/di3.txt`, `ref/di15.txt`.
2. Zweite Umsetzung: `csp.cpp` und `gensearch.cpp` (explizite Typlisten, Tensorrang je Gruppe, eigene Suchreihenfolge) geben dieselbe Zahl von Konfigurationen: `1 6 3` (224), `15 6 6 total=5` (24), `3 8 5 total=8` (116), `15 8 6` (3 756), `3 6 6` (0).
3. Volle Läufe r = 1 und r = 2 mit Verteilung, gegen `ref/r1.txt`, `ref/r2.txt`; die Verteilung summiert sich zur Gesamtzahl.
4. r = 0, Teile 3/200 und 8/200 (beide mit Konfigurationen), gegen `ref/sample_p3.txt`, `ref/sample_p8.txt`. `verify.py surv` prüft je die 20 ausgegebenen Konfigurationen mit eigener Typliste und der Probe über alle linearen Abbildungen: alle erfüllen die Bedingungen mit Tot = 14. **Verfälschte Bedingung:** mit Tot = 12 erfüllt keine sie.
5. `cases.py` aus den Referenzvierteln von r = 0 und den neu gerechneten Läufen r = 1, 2, gegen `ref/cases.txt`.
6. **Verfälschte Bedingungen:** Teil 0/200 bei W = 0 hat mit allen Bedingungen keine Konfiguration. Ohne (G) hat er 4 194 (`ref/caps0.txt`); `verify.py` bestätigt die ersten 30 ohne (G) und verwirft alle mit Tot = 14. Mit relmin = 5 statt 6 hat er 732 (`ref/rel5.txt`).
7. Eine verfälschte Referenz (Gesamtzahl in `ref/r1.txt` um eins geändert) wird abgelehnt.
8. `SHA256SUMS` über Quellen und Referenzen.

Der volle Lauf r = 0: `FULL=a sh run.sh` und `FULL=b sh run.sh` (je zwei Viertel auf zwei Kernen), gegen `ref/w0_p0.txt` bis `ref/w0_p3.txt`.

**[N]** Probeläufe auf je zwei Kernen (`taskset`): `sh run.sh` Rückgabecode 0, alle Prüfungen bestanden, 153 Sekunden Wandzeit. `FULL=a sh run.sh` Rückgabecode 0, 1 016 Sekunden. `FULL=b sh run.sh` Rückgabecode 0, 962 Sekunden.

## 12. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/README.md`, `versuche/V-OH6PR-h6-punktrelation.md`, `versuche/V-OH6PRR-h6-punktrelation-rest.md`, die Liste von `versuche/`, OPRR ganz (mein Vorbericht, mit `colsearch.py` und `run.sh`), OPR, OHS, OUNb, OUR (mit `ref/rows_u0.txt`), aus AGU die Hilfssätze 1 bis 3, aus `opus-14-3-h6-budget.md` die Lemmata A und B, den Kopf von `opus-14-3-h6-ungesaettigt.md`. `PROTOKOLL.md` nur den Kopf. `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: etwa fünf Kernstunden. Davon etwa 3,7 auf drei volle Läufe der Suche bei W = 0 (der erste ohne Verteilung, der zweite mit Verteilung, der dritte als Probe von `FULL=a` und `FULL=b`), etwa eine halbe auf die langsamen Vorläufer (`versuche/`, Ansatz 4), der Rest auf die Läufe bei r = 1, 2, die Stichproben, die Gegenproben und `run.sh`. Jeder Rechenblock lag unter 30 Minuten.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
