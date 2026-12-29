Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1: k = 0 in Fall I und Fall II

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-fall-zwei.md` (Auftragsnummer `opus-14-3-h6-fall-zwei`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-fall-zwei/`. Gescheiterter Ansatz: `versuche/V-OH6FZ-h6-fall-zwei.md`.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Jeder Ausschluss gilt relativ zu den Eingängen in §2.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- ORA = `opus-14-3-h6-r-alpha.md` (mein Vorbericht: Satz M, Lemma F, Restregister mit 86 Zeilen, `ralpha.py`)
- OGL = `opus-14-3-h6-gleichheit.md` (Lemma E, Lemma K, Satz Q)
- ORR = `opus-14-3-h6-rho-eins-rest.md` (Lemma Z, Lemma G, Fallliste)
- OST = `opus-14-3-h6-saettigt.md` (Satz 1, Stufe A, Brent-Test `brent.cpp`)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 und 2)
- AGG = `antigravity-gegenlesung-h6-opus.md` (Gegenlesung des u = 0-Strangs)

**Nicht gegengelesen** sind ORA, OGL §7 (Lemma K), ORR und OST. AGG hat Lemma E und Lemma G gelesen („trägt“ bzw. „trägt mit Präzisierung“), Lemma K nicht ausdrücklich. Wo ein Schluss an Lemma K hängt, steht es dabei.

## 1. Ergebnis

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| **Lemma P** (§3.1) | In Fall I gilt κ₀ ≥ 3r − 3k − 1 + 2 dim L_c + 3 dim(L_{c′} ∩ L_{c″}), c die Relationsfarbe. Beweis: Zählung von K4 im Raum A⊗X_c der Farbe-c-Werte. | [H] | K4, OGL Lemma K (1), (3), ORR Lemma G |
| **k = 0, Fall I: drei Zeilen geschlossen** (§3.2) | (6, 0, 3, I, 9) und (7, 0, 3, I, 11) durch Lemma P (κ₀ < 8). (9, 0, 3, I, 14) durch Lemma F (i) mit k = 0 (dim L_c ≤ −1). | [H] | wie oben, Lemma F (i): AGU Hilfssatz 1 |
| k = 0, Fall I: vier Zeilen offen (§3.3, §4) | (8, 0, 3, I, 12), (8, 0, 3, I, 13), (9, 0, 3, I, 13), (10, 0, 2, I, 13): Es gibt Inaktivmodelle, die alle Prüfungen des Inaktivmodells bestehen. Das Inaktivmodell allein schließt also nicht aus. | [N] | – |
| Brent-Test mit Slot bei j = 13 (§4) | Für (9, 0, 3, I, 13) und (10, 0, 2, I, 13) liegt der Slotteil fest: eine Slotrichtung z außerhalb von X_in. Der volle Brent-Test (OST Satz 1, verallgemeinert) schließt **jedes Modell der Stichproben** aus (231 bzw. 77 Modelle, je 373 527 Instanzen). Keine vollständige Aufzählung, **kein Ausschluss**. | [N] Stichprobe, [V] alle Modelle | OGL Lemma E, OST Satz 1 |
| **Lemma Z₂** (§5.1) | Fall II, j = 13, slackS = 0: Alle w_P liegen in X_in. Genau ein Punkt P₁ hat w_{P₁} ∉ W^in. Es gibt genau eine Slotrichtung außerhalb von X_in. Ersatz für r_α: (r_β, 0) ∈ K_loc für β(P₁) = 0, w_{P₁} = Θ(r_{α₁}, 0) für α₁(P₁) = 1. | [H] | OGL Lemma E (1), (2), (5), Fall II mit e = 0 |
| **(12, 1, 1, II, 13) ausgeschlossen** (§5.2) | Über alle Träger m = 9, …, 12 gibt es kein Inaktivmodell zu Lemma Z₂. Jede Wahl der Mengen S_P mit (r_β, 0) ∈ K_loc hat w_P ≠ 0 an höchstens vier Punkten außer P₁, gegen Hilfssatz 2. Auch ohne Hilfssatz 1. | [H], [N] | Lemma Z₂, Hilfssatz 2, Satz D, Stufe A, ORR Lemma G |
| Übrige Fall-II-Zeilen mit bestandenem Satz Q (§5.3) | (10, 0, 2, II, 12), (11, 1, 1, II, 12), (11, 1, 2, II, 12) bleiben offen. Bei j = 12 gilt Lemma Z₂ (1) nicht ohne Weiteres. | [H] | – |
| **Restregister** (§6) | **82** statt 86 offene Zeilen. k = 0, Fall I: 4 offen (vorher 7). Fall II: 78 offen (vorher 79). | [N] | wie oben |

## 2. Eingänge

Rahmen wie in ORA §2, OGL §2 und ORR §2: u = 0, ρ′ = 1, A = F₂³, X = F₂¹⁴, dim G′ = 26, Kern von G′ → B gleich ⟨w⟩. Die Punktrelation liegt in einer Farbe c. [Ü]

- (E1) **Lemma S** mit f_j = 2j − 1 (j ≤ 11), f₁₂ = 22, f₁₃ = 24, f₁₄ = 27. [Ü]
- (E2) **ORR Lemma G** (1)–(3): Σ_c dim L_c = 2κ₀ − j + k − e, b′_in = j + κ₀ − k + e, dim B_in = b′_in − [Fall I], e ≥ r in Fall I, e ≥ 0 in Fall II. Dazu die Fallliste und das Restregister von ORA (`opus-14-3-h6-r-alpha/ref/register.txt`, 86 offene Zeilen). [Ü]
- (E3) **OGL Lemma E** bei slackS = 0: e = e_min (r in Fall I, 0 in Fall II), dim K/K_loc = e, Σ dim Ŝ ≤ s_B + [Fall II] mit s_B = 25 − f_j, Σ Ŝ = Q̄, in Fall I W′_{c,P} ∩ X_in = W^in_{c,P}. [Ü; AGG (7): „trägt“]
- (E4) **OGL Lemma K** in Fall I: (r_α, 0) ∈ K; die Klassen [(r_α, 0)] spannen in K/K_loc einen r-dimensionalen Raum; bei e = r ist K = K_loc ⊕ ⟨(r_α, 0)⟩. [Ü, eigener Vorbericht, nicht gegengelesen]
- (E5) **AGU Hilfssatz 1:** dim G′_c ≥ 10 für die Relationsfarbe c. **AGU Hilfssatz 2:** w_P ≠ 0 an mindestens sechs Punkten, für jede reine Punktrelation. [Ü; OGA (a): „trägt mit Präzisierung“]
- (E6) **Satz D** und **Stufe A** (OST §3, unverändert in ORA): Träger von M bei k = 1, m ≥ 9, mit Σ_c n_c ≤ Tot. Für Tot ≤ 13 sind das die Träger von OST bei m = 9, 10, 11 und `opus-14-3-h6-r-alpha/ref/A12_13.txt` bei m = 12. [Ü; der Vergleich mit OST ist in ORA §4.4 nachgerechnet]
- (E7) **K4** (die κ₀ Kreuzklassen q_i⊗a_i sind modulo B_in^E unabhängig), **f₁ ≤ 1**, kein Nullwert eines Inaktiven, Direktheit von B^E. [Ü, H6 §1, OST Satz 1]
- (E8) **OST Satz 1** ohne Sättigung (OGL (E2)): E = B^E + C_in + ⟨e_1, …, e_{17−κ₀}⟩, e_j = q_j⊗(x_j + y_j) + Σ_k t_{jk} ψ(Y_k), mit der Y-Tabelle von OST §4.2. Dazu die Lockerung von OST §4.4: Der Test ist für die Lockerung exakt. [Ü; den Beweis hat OGL §2 gelesen]

**Was die Ausschlüsse wirklich benutzen.**
- Lemma P: K4, Lemma K (1), (3) und Lemma G. Sonst nichts. Insbesondere keine Slots, kein f₁, keine Direktheit.
- (9, 0, 3, I, 14): nur Lemma F (i), also Hilfssatz 1 und Lemma G.
- (12, 1, 1, II, 13): Lemma E (1), (2), (5), Hilfssatz 2, Satz D und Stufe A. Hilfssatz 1 dient nur als Filter; ohne ihn ist das Ergebnis gleich (§5.2). Die Prüfungen K4, f₁, Direktheit und die Relationszählung erreicht kein Kandidat (§5.2). Lemma K und Satz 1 gehen nicht ein.

## 3. k = 0 in Fall I

### 3.1 Lemma P

**[H] Lemma P.** Sei eine Lage in Fall I mit Relationsfarbe c, und seien c′, c″ die beiden anderen Farben. Dann gilt

  κ₀ ≥ 3r − 3k − 1 + 2 dim L_c + 3 dim(L_{c′} ∩ L_{c″}).

*Beweis.* Durch Vertauschen der Farben sei c = 0. Setze I = L₁ ∩ L₂ und X₀ = ⟨a_1, …, a_{κ₀}⟩ ⊂ X_in (die Farbe-0-Werte).

1. Sei N = {x ∈ F₂^{κ₀} : (x, 0) ∈ K}. Dann ist dim X₀ = κ₀ − dim N.
2. N enthält L₀, I und alle r_α. Denn (l₀, 0) ∈ K_loc, für l ∈ I ist (l, 0) = (l, l) + (0, l) ∈ K_loc, und (r_α, 0) ∈ K nach Lemma K (1).
3. dim(L₀ + I) = dim L₀ + dim I − k, weil L₀ ∩ I = L₀ ∩ L₁ ∩ L₂ = ker T. Es ist (L₀ + I, 0) ⊂ K_loc. Nach Lemma K (3) spannen die Klassen der (r_α, 0) in K/K_loc einen r-dimensionalen Raum. Also ist dim N ≥ dim L₀ + dim I − k + r und

   dim X₀ ≤ κ₀ − dim L₀ − dim I + k − r.

4. Die Farbe-0-Tensoren P⊗v (v ∈ W^in_{0,P}) liegen in A⊗X₀. Ihr Spann B₀^in hat die Dimension b′₀ − 1 = κ₀ − dim L₀ − 1: In Fall I liegt w in G′_in ∩ G′₀, und der Kern von G′ → B ist ⟨w⟩ (Lemma G (2)).
5. Die Kreuzklasse q_i⊗a_i liegt in A⊗X₀. Nach K4 sind die κ₀ Kreuzklassen modulo B_in^E unabhängig, also auch modulo B₀^in ⊂ B_in^E. Damit ist

   κ₀ + κ₀ − dim L₀ − 1 ≤ dim A⊗X₀ = 3 dim X₀ ≤ 3(κ₀ − dim L₀ − dim I + k − r).

   Umgestellt ist das die Behauptung. ∎

*Zur Farbsymmetrie:* Modulo B_in^E ist q_i⊗a_i ≡ r_i⊗a_i ≡ q_i⊗(a_i + b_i) ≡ p_i⊗(a_i + b_i) ≡ p_i⊗b_i, weil p_i⊗a_i, q_i⊗b_i, r_i⊗(a_i + b_i) in B_in liegen und r_i = p_i + q_i. Die Kreuzklasse lässt sich also mit dem Wert jeder Farbe schreiben, und der Beweis geht für jede Relationsfarbe gleich. **[H]**

**[H] Bemerkung.** Lemma P braucht slackS = 0 nicht, auch nicht e = r. Es braucht nur Lemma K (1) und (3), die in Fall I immer gelten. Bei k = 1 ist die Schranke schwach (κ₀ ≥ 3r − 4). Bei k = 0, r = 3 lautet sie κ₀ ≥ 8 + 2 dim L_c + 3 dim(L_{c′} ∩ L_{c″}).

### 3.2 Die geschlossenen Zeilen

**[H]** Lemma F (i) aus ORA §4.3 gilt mit derselben Rechnung für jedes k: Mit b′_in = j + κ₀ − k + e ist dim G′_c ≤ κ₀ − dim L_c + 26 − b′_in, und Hilfssatz 1 gibt

  dim L_c ≤ 16 − j + k − e,   e ≥ r in Fall I.

Die sieben offenen Zeilen mit k = 0 in Fall I (ORA §5):

| Zeile | Tot | slackS | Lemma F (i): dim L_c ≤ | Lemma P: κ₀ ≥ | jetzt |
|---|---:|---:|---:|---:|---|
| (6, 0, 3, I, 9) | 0 | 0 | 4 | 8 | **geschlossen (Lemma P)** |
| (7, 0, 3, I, 11) | 0 | 1 | 2 | 8 | **geschlossen (Lemma P)** |
| (9, 0, 3, I, 14) | 1 | 2 | −1 | 8 | **geschlossen (Lemma F (i))** |
| (8, 0, 3, I, 12) | 1 | 0 | 1 | 8 + 2 dim L_c + 3 dim I | offen; Lemma P erzwingt L_c = 0, I = 0 und Gleichheit |
| (8, 0, 3, I, 13) | 0 | 1 | 0 | 8 | offen; Gleichheit in Lemma P |
| (9, 0, 3, I, 13) | 2 | 0 | 0 | 8 + 3 dim I | offen; Lemma P erzwingt I = 0 |
| (10, 0, 2, I, 13) | 5 | 0 | 1 | 5 + 2 dim L_c + 3 dim I | offen |

**[N]** Gegenprobe (`ref/lemma_p_samples.txt`): Bei (6, 0, 3, I, 9) und (7, 0, 3, I, 11) findet `kzero.py` mit 300 Versuchen kein Modell. Ohne K4 (`NOK4=1`, verfälschte Bedingung) findet es 13 bzw. 51 Modelle. Ausgeschlossen wird also durch K4, wie Lemma P sagt.

### 3.3 Die vier offenen Zeilen: Inaktivmodelle gibt es

**[H] Das Inaktivmodell bei k = 0.** Satz M aus ORA §4.2 gilt bei k = 0 mit derselben Begründung, nur ohne M:
- κ₀ Geraden;
- lokale Codes ohne Gewicht-1-Wort mit Σ_c dim L_c = Tot und L₀ ∩ L₁ ∩ L₂ = 0;
- Relationsfarbe c mit mindestens sechs Inaktivgruppen und dim L_c ≤ 16 − j − r;
- Mengen S_P;
- K = K_loc ⊕ ⟨(r_α, 0)⟩ mit dim K/K_loc = r.

In den vier offenen Zeilen ist e = r: bei slackS = 0 nach Lemma E, bei (8, 0, 3, I, 13) weil Tot = 2κ₀ − j − e ≥ 0 nur e = r zulässt. (Bei (9, 0, 3, I, 14) wäre auch e = 4 möglich; die Zeile ist schon durch Lemma F (i) mit e ≥ r geschlossen.)

**[N]** `src/kzero.py` zieht solche Modelle zufällig. Für r = 2 gibt es eine gezielte Variante (`MODE=target`): Sie legt r_{α₀} in L₁ ∩ L₂, damit dim K/K_loc = 2 wird. Geprüft wird wie in `ralpha.py`: Nullwert, lokale Relationen, genau eine Punktrelation (in Farbe 0), Direktheit, K4, f₁, Hilfssatz 2.

| Zeile | Versuche | Modelle | Datei |
|---|---:|---:|---|
| (8, 0, 3, I, 12) | 300 | 7 | `ref/models_8_0_3_12.txt` |
| (8, 0, 3, I, 13) | 300 | 10 | `ref/models_8_0_3_13.txt` |
| (9, 0, 3, I, 13) | 4 000 | 231 | `ref/models_9_0_3.txt` |
| (10, 0, 2, I, 13) | `MODE=target`, Läufe mit Zeitgrenze (Vorgänger von `kzero.py`) und 3 Mio. Versuche | 77 | `ref/models_10_0_2.txt` |

**[H] Von Hand bei (8, 0, 3, I, 13).** Hier ist L = 0, K = ⟨(r_α, 0)⟩ und X_in = F₂⁸/⟨r_α⟩ ⊕ F₂⁸. Lemma P gilt mit Gleichheit, also ist S_P die ganze Gruppe (0, P). Dann sind die Farbe-0-Relation, die Direktheit und f₁ von selbst erfüllt. K4 ist gleichwertig damit, dass die acht Tensoren n_i⊗p_i (n_i die Normale der Geraden ℓ_i) eine Basis von sl(A) bilden: Der Schnitt von ⊕_i ⟨p_i, q_i⟩⊗e_i mit A⊗⟨r_α⟩ ist {M ∈ End A : M p_i ∈ ℓ_i für alle i}, und er muss ⟨id⟩ sein. Solche Geradenmengen gibt es.

**Folgerung.** Für k = 0 in Fall I schließt das Inaktivmodell allein keine der vier Zeilen. Das ist der gescheiterte Ansatz `versuche/V-OH6FZ-h6-fall-zwei.md`.

## 4. Der volle Brent-Test bei j = 13 (k = 0, Fall I)

**[H] Der Slotteil.** In (9, 0, 3, I, 13) und (10, 0, 2, I, 13) gilt slackS = 0 und j = 13. Nach Lemma E (2), (4) ist dann s_B = 25 − f₁₃ = 1 und 26 − b′_in = 1. Es gibt also genau eine Slotrichtung z, in einer Gruppe (c*, P*), mit z ∉ X_in, und X = X_in ⊕ ⟨z⟩. Durch eine Basiswahl in X, die X_in festhält, ist der Slotwert z selbst.
- Hilfssatz 1 (dim G′₀ = κ₀ − dim L₀ + [c* = 0] ≥ 10) erzwingt c* = 0 bei (9, 0, 3, I, 13).
- Bei (10, 0, 2, I, 13) erzwingt er c* = 0, wenn dim L₀ = 1 ist.

Damit ist B vollständig bestimmt: B_c = B_c^in + [c = c*] P*⊗z.

**[H] Der Test.** Nach (E8) erzeugen die e_j den Raum Q = E/(B^E + C_in) der Dimension 17 − κ₀ (8 bzw. 7). OSTs Lockerung (jedes Aktive darf jeden Schlüssel tragen, gemeinsame Y-Rechte u ∈ X⁴) entscheidet das exakt über den Flachverband (OST §4.4). Das Programm `src/brent_n.cpp` ist `brent.cpp` mit drei Änderungen:
- beliebig viele Inaktive;
- dim Q bis 8;
- ein schwächeres Ziel ist für Gegenproben zulässig.

**[N]** Auf den gesättigten Modellen von OST (m = 9) gibt `brent_n` byteweise dieselbe Ausgabe wie `brent.cpp`: ein Y-Punkt, zwei Y-Punkte und Ziel 3 (`run.sh`).

**[N] Ergebnis auf den Stichproben** (`ref/brent_*.txt`). Gerechnet wurde jedes Modell, jede zulässige Slotlage (c*, P*), beide Y-Punktarten und alle Nullfarben:

| Zeile | Modelle | Instanzen | `sup` | `excl` | bestanden |
|---|---:|---:|---:|---:|---:|
| (9, 0, 3, I, 13) | 231 | 373 527 | 301 707 | 71 820 | **0** |
| (10, 0, 2, I, 13) | 77 | 373 527 | 283 131 | 90 396 | **0** |

`sup` heißt, dass schon der Spann aller Schlüssel über alle u kleiner als Q ist. **[N] Verfälschte Bedingung:** Mit Ziel 3 statt 7 bestehen bei (10, 0, 2, I, 13) Instanzen (`run.sh`, jede zwanzigste Zeile, ein Y-Punkt: 26 Funde). Der Test kann also bestehen.

**[V]** Ich vermute, dass der volle Brent-Test jedes Inaktivmodell von (9, 0, 3, I, 13) und (10, 0, 2, I, 13) ausschließt. Das wäre ein Ausschluss beider Zeilen. Eine vollständige Aufzählung habe ich nicht: Ohne Träger von M gibt es bei κ₀ = 9, 10 grob 10⁷ Geradenmengen bis auf Symmetrie, dazu Codes und Mengen S. **Aus der Stichprobe folgt kein Ausschluss.**

**Nicht gerechnet:**
- (8, 0, 3, I, 12): Hier ist j = 12, und es gibt drei Slotrichtungen mit d = 2. Der Slotteil hat einen X_in-Anteil, der nicht festliegt.
- (8, 0, 3, I, 13): Hier ist slackS = 1, Lemma E gilt nicht, und ein Slot kann in X_in liegen.

## 5. Fall II

### 5.1 Lemma Z₂: Ersatz für r_α bei j = 13

**[H] Lemma Z₂.** Sei eine Lage in Fall II mit j = 13 und slackS = 0, Relationsfarbe c. Dann gilt:

1. w_P ∈ X_in für alle P.
2. Es gibt genau einen Punkt P₁ mit w_{P₁} ∉ W^in_{c,P₁}. Es ist W′_{c,P₁} ∩ X_in = W^in_{c,P₁} ⊕ ⟨w_{P₁}⟩, und W′_g ∩ X_in = W^in_g für jede andere Gruppe g.
3. Es gibt genau eine Slotrichtung z ∉ X_in, in einer Gruppe (c*, P*), und X = X_in ⊕ ⟨z⟩.
4. **(Ersatz für r_α)** Für P ≠ P₁ sei S_P ⊂ (c, P) mit w_P = Θ(1_{S_P}) in den Farbe-c-Koordinaten. Für α ∈ A* sei r_α = Σ_{P ≠ P₁} α(P)·1_{S_P}, in die Farbe-c-Koordinaten von F₂^{2κ₀} gesetzt (bei c = 0 also (r_α, 0)). Dann gilt:
   - r_β ∈ K = K_loc für die drei β mit β(P₁) = 0;
   - w_{P₁} = Θ(r_{α₁}) für jedes α₁ mit α₁(P₁) = 1.
5. r = 1 und V₁ = ⟨P₁⟩.
6. w_P ≠ 0 an mindestens fünf Punkten P ≠ P₁ (Hilfssatz 2), und dim L_c ≤ 4 (Hilfssatz 1).

*Beweis.*
- Bei slackS = 0 in Fall II ist e = 0, also K = K_loc (Lemma E (1), (5)). Dazu b′_in = f₁₃ = 24, also dim G′/G′_in = 2, und s_B = 1. Lemma E (2) gibt Σ dim Ŝ ≤ s_B + 1 = 2 und Σ Ŝ = Q̄ = X/X_in. Q̄ hat die Dimension 1.
- (1) Modulo X_in gilt Σ_P P⊗w̄_P = 0 in A⊗Q̄ mit w̄_P ∈ Ŝ_{c,P} ⊂ ⟨z̄⟩. Sei Z = {P : w̄_P ≠ 0}. Dann ist (Σ_{P∈Z} P)⊗z̄ = 0, also Σ_{P∈Z} P = 0. Das heißt Z = ∅ oder |Z| ≥ 3, denn ein oder zwei verschiedene Punkte haben nie die Summe 0. |Z| ≥ 3 verlangt Σ dim Ŝ ≥ 3 > 2. Also ist Z = ∅.
- (2), (3) In Fall II ist w ∉ G′_in, also w_{P₁} ∉ W^in_{c,P₁} für ein P₁. Nach (1) ist w_{P₁} ∈ W′_{c,P₁} ∩ X_in. Es gilt

  2 = Σ_g (dim W′_g − dim W^in_g) = Σ_g (dim(W′_g ∩ X_in) − dim W^in_g) + Σ_g dim Ŝ_g.

  Die zweite Summe ist ≥ 1, weil Σ Ŝ = Q̄ ≠ 0 ist. Die erste Summe ist ≥ 1 an (c, P₁). Also sind beide gleich 1. Das gibt (2) und (3).
- (4) Wende β⊗id auf Σ_P P⊗w_P = 0 an. Für β(P₁) = 0 folgt Θ(r_β) = Σ_P β(P) w_P = 0, also r_β ∈ K. Für α₁(P₁) = 1 folgt Θ(r_{α₁}) + w_{P₁} = 0.
- (5) Für β(P₁) = 0 hat R_β nur Komponenten in W^in. Wie in OGL Lemma K (2) ist dann R_β ∈ Im T ⟺ r_β ∈ K_loc, und das gilt nach (4). Für α(P₁) = 1 hat R_α an P₁ die Komponente w_{P₁} ∉ W^in, also R_α ∉ G′_in ⊃ Im T. Damit ist ker r̄ = P₁^⊥.
  (5) benutzt das Argument von OGL Lemma K (2) (nicht gegengelesen). Die Rechnung in §5.2 braucht (5) nicht.
- (6) Hilfssatz 2 gibt sechs Punkte mit w_P ≠ 0, höchstens einer davon ist P₁. Hilfssatz 1 gibt dim G′_c = κ₀ − dim L_c + 1 + [c* = c] ≥ 10, also dim L_c ≤ κ₀ − 8 = 4 bei κ₀ = 12. ∎

**[H] Bemerkung.** (4) ist das Gegenstück zu OGL Lemma K in Fall II. An die Stelle von K = K_loc ⊕ ⟨r_α⟩ tritt hier ein Teil von K_loc: Die zwei unabhängigen Bedingungen r_β ∈ K_loc sind lineare Bedingungen an die Mengen S_P mit Werten in einem 13-dimensionalen Raum. Das ist sehr eng.

Im Restregister hat nur die Zeile (12, 1, 1, II, 13) Fall II, j = 13 und slackS = 0. Für sie gilt k = 1, Tot = 12, und Lemma Z₂ (5) passt zu r = 1.

### 5.2 (12, 1, 1, II, 13)

**[N] Programm** `src/fall2.py`. Es läuft wie `ralpha.py` über die Träger aus Stufe A (m = 9, …, 12), ihre Ergänzungen auf κ₀ = 12 und die Codes mit Tot = 12. Weiter läuft es über jede Relationsfarbe c (mindestens fünf Inaktivgruppen, n_c(M) ≤ 4) und jedes P₁. Dann:
- Die Unbekannten sind die S_P modulo L_{c,P}, P ≠ P₁. Als Basis dient je Gruppe ein Komplement der Pivotstellen von L_{c,P}.
- Die Bedingung r_β ∈ K_loc für eine Basis β₁, β₂ von P₁^⊥ ist linear. Ihr Lösungsraum wird als Kern berechnet und ganz durchlaufen. Kerne mit mehr als 14 Dimensionen würden als `bigker` gezählt; das kam nicht vor.
- Dann folgen Hilfssatz 2 (w_P ≠ 0 an ≥ 5 Punkten außer P₁) und s₁ := Θ(r_{α₁}) ∉ W^in_{c,P₁}.
- Danach kommen die Prüfungen des Inaktivmodells mit s₁ als zusätzlichem Wert in (c, P₁): Nullwert, lokale Relationen, genau eine Punktrelation (in Farbe c), Direktheit, K4, f₁.

**[N] Ergebnis** (`ref/fall2_9_10.err`, `ref/fall2_11_12.err`):

| m | Kandidaten (Codes) | Wahlen (c, P₁) | Lösungen mit < 5 Punkten w_P ≠ 0 | danach geprüft | **Modelle** |
|---:|---:|---:|---:|---:|---:|
| 9 | 113 512 | 1 076 719 | 1 088 767 | 0 | **0** |
| 10 | 98 606 | 864 899 | 873 707 | 0 | **0** |
| 11 | 23 856 | 172 375 | 174 391 | 0 | **0** |
| 12 | 0 (`nocolour` bei allen 90 Trägern) | – | – | – | **0** |

Jede Lösung der linearen Bedingung hat w_P ≠ 0 an höchstens vier Punkten außer P₁.

**[H]+[N] Folgerung.** **(12, 1, 1, II, 13) ist ausgeschlossen**, relativ zu Lemma E (1), (2), (5), Hilfssatz 2, Satz D, Stufe A und Lemma G. Hilfssatz 1 braucht der Ausschluss nicht (Lauf ohne ihn, unten). K4, f₁, die Direktheit und Lemma K gehen nicht ein.

**[H] Vollständigkeit.**
- Jede Lage liefert nach Lemma Z₂ einen Träger, eine Ergänzung, Codes, eine Relationsfarbe, einen Punkt P₁ und Mengen S_P im Kern. Die Aufzählung von Trägern, Ergänzungen und Codes ist die von ORA §4.2, also bis auf den Stabilisator.
- Die Relationsfarbe und P₁ laufen über alle Werte.
- S_P ist nur modulo L_{c,P} bestimmt. Ein anderer Vertreter ändert r_β um ein Element von K_loc und w_P nicht.
- Der Filter n_c(M) ≤ 4 folgt aus n_c(M) ≤ dim L_c ≤ 4. Der Filter „mindestens fünf Gruppen“ folgt aus Lemma Z₂ (6).

**[N] Gegenproben** (`run.sh`):
1. **Positivkontrolle** (`control_f2.py`): sieben Inaktive, je eines an jedem Punkt in Farbe 0, K = ⟨r_β : β(P₁) = 0⟩, s₁ = Θ(r_{α₁}). Die Relationszählung findet genau eine Punktrelation, in Farbe 0 (`[1, 0, 0]`). Ohne s₁ findet sie keine. (Das Beispiel verletzt K4, die Ausgabe von `evaluate` ist `K4`. Es prüft nur die Relationszählung.)
2. **Verfälschte Bedingung (a):** nur ein β mit β(P₁) = 0 verlangt (`NA=1`), Teil 1/10 bei m = 9. Dann gibt es 760 421 Lösungen statt 104 121 (Zahl der Kernelemente im Lauf (b)). Auch sie haben alle w_P ≠ 0 an weniger als fünf Punkten.
3. **Verfälschte Bedingung (b):** Hilfssatz 2 weggelassen (`WMIN=0`). Dann hat jede Lösung s₁ = 0, also w_{P₁} ∈ W^in, gegen Fall II. Das zeigt: Schon die lineare Bedingung lässt fast nur triviale Relationen zu.

**[N] Ohne Hilfssatz 1** (`CAP=12`, `ref/fall2_nocap.err`, Aufruf in `README.md`): Auch dann gibt es kein Modell. Es sind 297 778 Kandidaten und 2 834 244 Wahlen (c, P₁), und jede Lösung scheitert an Hilfssatz 2. Der Ausschluss braucht Hilfssatz 1 also nicht.

### 5.3 Die übrigen Fall-II-Zeilen mit bestandenem Satz Q

**[H]** (10, 0, 2, II, 12), (11, 1, 1, II, 12), (11, 1, 2, II, 12) haben j = 12, also dim Q̄ = 2 und Σ dim Ŝ ≤ s_B + 1 = 4. Der Schluss von Lemma Z₂ (1) bricht dort: Eine Relation modulo X_in mit drei Punkten auf einer Geraden und gleichem Wert x̄ ∈ Q̄ braucht nur drei Slotdimensionen. Es bleiben zwei Fälle:
- **w̄ = 0:** Dann liegen alle w_P in X_in. Bis zu zwei Punkte P₁, P₂ haben w_P ∉ W^in, und Lemma Z₂ (4) gilt sinngemäß mit P₁^⊥ ∩ P₂^⊥. Das wäre mit `fall2.py` rechenbar (für k = 1).
- **w̄ ≠ 0:** Dann liegt ein x̄ ≠ 0 in drei Slotgruppen derselben Farbe. Ein Aufstiegsargument wie OGL Lemma A fehlt bei j = 12.

Gerechnet habe ich beides nicht.

## 6. Neues Restregister

**[N]** `src/register.py` liest das Register von ORA und die Läufe von §5.2. Ausgabe `ref/register.txt`. Geschlossen werden vier Zeilen:

| κ₀ | k | r | Fall | j | Tot | slackS | jetzt |
|---:|---:|---:|---|---:|---:|---:|---|
| 6 | 0 | 3 | I | 9 | 0 | 0 | Lemma P (κ₀ = 6 < 8) |
| 7 | 0 | 3 | I | 11 | 0 | 1 | Lemma P (κ₀ = 7 < 8) |
| 9 | 0 | 3 | I | 14 | 1 | 2 | Lemma F (i) mit k = 0 (dim L_c ≤ −1) |
| **12** | **1** | **1** | **II** | **13** | 12 | 0 | **Lemma Z₂ und `fall2.py`** |

Offen bleiben **82 Zeilen**: 5 mit r = 1, 26 mit r = 2, 51 mit r = 3. Nach Art:

| Art | offene Zeilen |
|---|---:|
| k = 1, Fall I | 0 |
| k = 1, Fall II | 28 |
| k = 0, Fall I | 4 |
| k = 0, Fall II | 50 |

**Bestehende j = 12/13-Konfigurationen** (slackS = 0, Satz Q besteht): Von den sieben offenen Zeilen aus ORA §5 fällt (12, 1, 1, II, 13). Offen bleiben sechs:
- k = 0, Fall I: (8, 0, 3, I, 12), (9, 0, 3, I, 13), (10, 0, 2, I, 13);
- Fall II: (10, 0, 2, II, 12), (11, 1, 1, II, 12), (11, 1, 2, II, 12).

## 7. Genaue Stellen

- **k = 0, Fall I:**
  - **Ansatz 1** (Zählung aus K4, Lemma P, Lemma F (i) mit k = 0) schließt drei Zeilen.
  - **Ansatz 2** (das Inaktivmodell allein, wie bei (12, 1, 12)) scheitert. In allen vier übrigen Zeilen gibt es Inaktivmodelle (§3.3).
  - **Ansatz 3** (der volle Brent-Test mit dem Slot) schließt bei j = 13 jedes Modell der Stichproben aus. Die vollständige Aufzählung fehlt.
  - Die Hängestelle ist die fehlende Aufzählung der Geradenmengen ohne Träger von M. Gebraucht würde eine Aussage, die die κ₀ Geraden bei k = 0 einschränkt, etwa aus der Gleichheit in Lemma P (bei (8, 0, 3, I, 12), (8, 0, 3, I, 13): die n_i⊗p_i bilden eine Basis von sl(A)).
  - Bei (8, 0, 3, I, 12) und (8, 0, 3, I, 13) fehlt außerdem der Slotteil.
- **Fall II:** Lemma Z₂ ersetzt r_α bei j = 13 und schließt (12, 1, 1, II, 13). Bei j = 12 fehlt ein Ersatz für Lemma Z₂ (1), also eine Aussage, die einen Wert x̄ ≠ 0 in drei Slotgruppen verbietet (§5.3).
- **[V] Nebenbeobachtung:** Bei Lemma Z₂ scheitert jede Wahl schon an der linearen Bedingung zusammen mit Hilfssatz 2. Das spricht dafür, dass die Unterfälle mit w̄ = 0 bei j = 12 ebenso schnell fallen. Geprüft habe ich das nicht.

## 8. Grenzen

- **Die Ausschlüsse** in §3.2 sind Handbeweise. §5.2 ist eine vollständige Aufzählung, kein Beweis von Hand. Ihre Vollständigkeit hängt an Lemma Z₂, an Stufe A und an der Kodierung von Trägern und Codes aus ORA (`ralpha.py`, unverändert benutzt).
- **Stichproben** (§3.3, §4) zeigen, dass es Modelle gibt, und dass der Brent-Test die gezogenen Modelle ausschließt. Sie schließen nichts aus.
- **Lemma K** (OGL §7) ist nicht gegengelesen. Lemma P und die Modelle von §3.3 hängen daran, §5 nicht.
- **brent_n** ist eine Verallgemeinerung von OSTs `brent.cpp`. Auf OSTs Modellen gibt es dieselbe Ausgabe. Eine unabhängige zweite Umsetzung für dim Q = 7, 8 habe ich nicht.
- **Abbruchregel:** Bei k = 0 in Fall I drei Ansätze (§7). Der erste trug für drei Zeilen, der zweite scheiterte, der dritte blieb bei einer Stichprobe stehen. Danach bin ich zu Fall II gegangen. Dort trug der erste Ansatz (Lemma Z₂) für die Zeile mit j = 13. Für j = 12 habe ich keinen Ansatz begonnen.

## 9. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt g++, python3 (nur Standardbibliothek, Aufruf mit `-I -B`), cmp, awk, sed, sort, uniq und sha256sum. Höchstens zwei Prozesse laufen gleichzeitig. Geschrieben wird nur in ein Verzeichnis von `mktemp -d`. Gelesen werden:
- aus `../opus-14-3-h6-saettigt/` die Träger, `stage_bc.py` und `brent.cpp`;
- aus `../opus-14-3-h6-r-alpha/` die Datei `ref/A12_13.txt`, das Register und `ralpha.py`, `common.py`.

Ablauf:
1. `SHA256SUMS`.
2. Regression `brent_n` gegen `brent.cpp`.
3. `fall2.py` über alle Träger, zwei verfälschte Bedingungen, Positivkontrolle.
4. Die Stichproben von §3, Prüfung der gespeicherten Modelle, Lemma P mit und ohne K4.
5. Brent-Test auf den Stichproben, verfälschtes Ziel.
6. Restregister, verfälschte Referenz.

**[N]** Probelauf unter `sh` (dash) mit `taskset -c 0,1`: Rückgabecode 0, alle 22 Prüfungen bestanden, 414 s Wandzeit.

## 10. Offenlegung und Verbrauch

- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, `versuche/V-OH6RA-h6-r-alpha.md`, `versuche/README.md`;
  - ORA ganz mit `ralpha.py`, `README.md` und `run.sh`, OGL ganz, ORR ganz;
  - aus AGU Hilfssatz 1 bis 3, Satz 2 und die Q_z-Zerlegung (§3.3), aus OST §4 mit `brent.cpp`, `model.py` und `run.sh`.
  - `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
- **Projektgedächtnis:** nichts geschrieben. Eingeblendet wurde nichts.
- **Verbrauch:** keine Subagenten, keine Fremdmodelle.
- **Rechenzeit:** etwa 1,5 Kernstunden: Stichproben (zusammen etwa 25 Kernminuten), Brent-Test auf den Stichproben (zweimal etwa 4 Kernminuten), `fall2.py` (zweimal etwa 3 Kernminuten, dazu 1 Kernminute ohne Hilfssatz 1) und zwei Probeläufe von `run.sh` (je etwa 6 Minuten Wandzeit auf zwei Kernen). Jeder Rechenblock lag unter 30 Minuten.
