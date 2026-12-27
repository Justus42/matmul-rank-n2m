Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, gesättigte Lage bei u = 0: Brent-Test der Breite null mit Labels

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-saettigt.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-saettigt/`. Gescheiterte Teilansätze: `versuche/V-OH6ST-h6-saettigt.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- H6 = `chatgpt-14-3-h6.md`
- SAT = `chatgpt-14-3-h5-saettigung.md` (Sättigungslemma, Brent-Test auf Breite eins und zwei)
- OBU = `opus-14-3-h6-budget.md` (S* für H6, Restregister des Vorberichts)
- AGS = `antigravity-saettigungsstarre.md`, gegengelesen in `erkundung/moonshots/opus-gegenlesung-starre-astra.md`

## 1. Ergebnis

| Teil | Ergebnis | Art |
|---|---|---|
| Inaktivmodelle (§3) | In der gesättigten Lage (ρ′ = 0, κ₀ = 12, s_* = 0, also j = 14 und b = 25) sind die zwölf inaktiven Ω bis auf Isomorphie durch ihre orientierten Geraden und die lokalen Relationscodes L_{c,p} bestimmt. Es gilt X = F₂²⁴/K mit K = (L₀,0) + (0,L₁) + diag(L₂). Die vollständige Aufzählung ergibt **37 396 Modelle** bis auf GL₃(F₂) × S₃. In allen ist β_c = w_c in jeder Farbe. | [H], [N] |
| Brent-Bedingung (§4) | Satz 1: Gilt τ(E) ⊂ Produktspann, so bilden die fünf Vektoren e_j = q_j⊗(x_j + y_j) + Σ_k t_{jk} ψ(Y_k) der aktiven Ω eine Basis des fünfdimensionalen Raums Q = E/(B^E + C_in). Dabei erfüllt jedes Aktive die Labelgleichungen (L). | [H] |
| Entscheidungsverfahren (§4.4) | Exakter Test, ob es gemeinsame Y-Rechte u gibt, bei denen die Aktiven Q aufspannen können, mit beliebigen Schlüsseln und Labels. Er ist eine Lockerung: Schlüssel dürfen sich wiederholen, Masken und Budgets werden nicht benutzt. | [H] |
| **u = 0, gleicher Y-Punkt, ρ′ = 0, κ₀ = 12** | **Ausgeschlossen.** Alle 37 396 Modelle × 7 Y-Punkte × 6 Nullfarbentypen = 1 570 632 Fälle verwerfen den Test, kein Fund, kein Abbruch. | [H], [N] |
| u = 0, verschiedene Y-Punkte, ρ′ = 0, κ₀ = 12, s_* = 0 | Ausgeschlossen: Alle 37 396 Modelle × 21 Punktpaare × 9 Nullfarbentypen = 7 067 844 Fälle verwerfen den Test, kein Fund, kein Abbruch (§5.2). | [H], [N] |
| Restregister (§7) | Gesättigt bleibt nur u = 0, verschiedene Y-Punkte, s_* = 1 (j = 13, b = 24). Satz 1 gilt dort wörtlich, die Modellaufzählung fehlt. Unverändert wie in OBU §6 sind κ₀ ≤ 11, κ₀ = 12 mit ρ′ ≥ 1 sowie u = 1 und u = 2. | [H] |

Die gesättigte Lage des Auftrags (ρ′ = 0, κ₀ = 12, s_* = 0, u = 0, gleicher Y-Punkt) ist damit ausgeschlossen, und zwar in jeder Maske und jedem Muster (k, v, dim U_C). Der Test benutzt keine Koeffizientendaten von ℰ. Er beruht nur auf den Inaktivmodellen, der Brent-Bedingung und den Labelgleichungen. Das Restregister bei u = 0 mit gleichem Y-Punkt ist das Register aus OBU §6.1 ohne die gesättigte Lage, also mit κ₀ ≤ 11 oder ρ′ ≥ 1.

## 2. Rahmen und Eingänge

**[Ü]** (H6 §1, OBU §2.) r = 69, A = F₂³, X = F₂¹⁴, E = A⊗X, β = 25, dim V = 27, D = V/B ≅ F₂², π′ = 2. Tupel u = 0: (u, dΩ, qΩ) = (0,1,1), |Ω| = 17, zwei aktive Y, dim D_Y = π′ − u = 2. Die Produkte sind 2β = 50 Paarprodukte, die zwei Y und die 17 Ω, zusammen 69. B = ⊕_c B_c mit B_c = ⊕_p p⊗W_{c,p}, B^E = Σ_c B_c ist direkt in E. Lemma S, K4 (die Kreuzklassen q_i⊗x_i der Inaktiven sind modulo B^E unabhängig, kein rechter Wert ist null), Satz D (die gruppennullige Relation hat Gewicht ≥ 9 und trifft mindestens sechs Fano-Geraden, SAT §2.1), f₁ ≤ 1 (zwei verschiedene Farb-Punkt-Gruppen haben keinen gemeinsamen Nichtnullwert, SAT §2.2 Schritt 3).

**[Ü]** (OBU §4.) Bei ρ′ = 0 und κ₀ = 12 ist die Lage gesättigt: Die Summenabbildung s: G = ⊕_{c,p} W_{c,p} → X hat den Kern J der Dimension 11. T: F₂¹² → J, e_i ↦ g_i ist surjektiv mit dim ker T = 1, und j ∈ {13, 14}. Bei u = 0 mit gleichem Y-Punkt gilt s_* = 0, j = 14, b = 25. Die zwölf Inaktiven erzeugen dann alle reinen Gruppenrichtungen, also W_{c,p} = W^in_{c,p}.

**[Ü]** (SAT §1, §3.) Ein Produkt mit linken Komponenten (p, q) und rechten (x, y) ist der Vektor [p⊗x, p⊗y, q⊗x, q⊗y] ∈ E⁴. Seine Farbklassen sind Π = (p⊗x, q⊗y, (p+q)⊗(x+y)). Π ist linear auf E⁴ mit Π(w) = (w₁, w₄, w₁+w₂+w₃+w₄) und ker Π = τ(E), τ(t) = [0, t, t, 0]. Der Produktspann muss τ(E) enthalten (Brent-Spanntest, SAT §3). Ein inaktives Ω an (p, q, p+q) hat rechte Werte x, y, x+y in den drei reinen Gruppen (0, p), (1, q), (2, p+q). Die Farbsymmetrie S₃ wirkt zusammen mit GL₃(F₂) auf die orientierten Dreier (SAT §2.1).

**[Ü]** (H6 §1, SAT §3.) Ein Y ist ein Produkt mit genau einer verschwindenden linken Farbkomponente (Nullfarbe n). Am Y-Punkt P hat es die Gestalt (P,P; a,b) für n = 2, (0,P; a,b) für n = 0 und (P,0; a,b) für n = 1. Ein Ω hat drei nichtnullige linke Farbkomponenten (Schlüssel (p, q; d), OBU §2). Seine Klasse in D ist sein Label t ∈ F₂², geschrieben in der Basis [Y₁], [Y₂] (dim D_Y = 2). Inaktiv heißt t = 0. Bei κ₀ = 12 gibt es genau fünf aktive Ω.

## 3. Die Inaktivmodelle

### 3.1 Struktur

**[H]** Für jede Farb-Punkt-Gruppe (c, p) sei L_{c,p} ⊂ F₂^{Mitglieder} der Raum der linearen Relationen zwischen den Farbe-c-Rechten der Inaktiven in dieser Gruppe, L_c = ⊕_p L_{c,p} ⊂ F₂¹². Dann gilt dim L_{c,p} = n_{c,p} − dim W_{c,p}, also Σ_c dim L_c = 36 − 25 = 11.

**[H]** Sei F = F₂²⁴ mit Formalrechten a_i, b_i und Φ: F → X, a_i ↦ x_i, b_i ↦ y_i. Φ ist surjektiv (j = 14), also dim ker Φ = 10. Es gilt ker Φ = (L₀,0) + (0,L₁) + diag(L₂). Dabei steht (λ,0) für Σλ_i a_i und diag(λ) für Σλ_i(a_i + b_i).

*Beweis.* „⊇“ ist klar. Die Abbildung L₀ ⊕ L₁ ⊕ L₂ → F, (λ₀,λ₁,λ₂) ↦ (λ₀ + λ₂, λ₁ + λ₂) hat den Kern {(λ,λ,λ) : λ ∈ L₀ ∩ L₁ ∩ L₂}. Ein λ liegt genau dann in allen drei L_c, wenn Σλ_i g_i = 0 in G gilt, also λ ∈ ker T. Nach §2 ist dim ker T = 1, mit Erzeuger M. Die Summe hat also die Dimension 11 − 1 = 10 = dim ker Φ. ∎

**[H]** Folgerungen:

- Ein Modell (zwölf orientierte Geraden und die Codes L_c) bestimmt X und alle Inaktivdaten bis auf GL(X).
- M liegt in jedem L_c. Seine Einschränkung auf eine getroffene Gruppe ist ein Wort von L_{c,p} vom Gewicht ≥ 2, sonst wäre ein rechter Wert null (K4).
- Die Gruppenwörter von M in verschiedenen Gruppen einer Farbe sind unabhängig. Also gilt Σ_c n_c ≤ 11, wobei n_c die Zahl der Punkte von Farbe c im Träger von M ist. Ist Σ_c n_c = 10, so gibt es genau ein weiteres lokales Wort. Ist die Summe 11, gibt es keines.
- n_c ≥ 3: Bei n_c = 2 läge jede Trägergerade durch einen von zwei Punkten, also gäbe es höchstens fünf Geraden, gegen Satz D.

### 3.2 Aufzählung

**[N]** (`src/stage_a.cpp`.) Stufe A zählt die Träger von M mit Gewicht m = 9, …, 12 auf. Bedingungen: jede getroffene Gruppe mindestens zweimal, mindestens sechs Geraden, n_c ≥ 3, Σ n_c ≤ 11 und roher K4 wie in SAT §2.1. Roher K4 heißt: Die Kreuztensoren sind im Formalraum des Trägers modulo den Gruppensummen von M unabhängig modulo den Endpunkttensoren. Er ist notwendig, denn der wirkliche Rechtsraum ist ein Quotient davon. Kanonisiert wird unter GL₃(F₂) × S₃.

| m | Blätter | roher K4 | Klassen |
|---:|---:|---:|---:|
| 9 | 71 736 | 168 | 1 |
| 10 | 375 228 | 2 268 | 4 |
| 11 | 1 439 172 | 15 372 | 21 |
| 12 | 4 426 191 | 72 093 | 87 |

**[N]** Alle 113 Träger haben Σ n_c ∈ {10, 11}. Der Fall Σ n_c = 9 (zwei Zusatzwörter) kommt also nicht vor. `stage_bc.py` zählt ihn mit (`sum_n`), die Zählung ist null.

Die Zahlen 1, 4, 21 für m = 9, 10, 11 stimmen mit der Spalte „volle Träger bis zusätzlich Farbe/GL“ in SAT §2.1 überein. Dort ist dieselbe Trägerbedingung für elf Inaktive aufgezählt, die Träger hängen von der Zahl der Inaktiven nicht ab.

**[N]** (`src/stage_bc.py`, `src/model.py`.) Stufe B/C ergänzt jeden Träger um 12 − m orientierte Geraden mit Wiederholung, modulo Stabilisator. Bei Σ n_c = 10 wird jedes zulässige weitere lokale Wort durchlaufen. Geprüft werden dim X = 14, kein Nullwert, B^E direkt (Dimension 25), K4 (Rang 12) und f₁.

| m | Kandidaten | K4 verletzt | Modelle |
|---:|---:|---:|---:|
| 9 | 31 444 | 14 208 | 17 236 |
| 10 | 25 860 | 11 229 | 14 631 |
| 11 | 8 765 | 3 884 | 4 881 |
| 12 | 1 174 | 526 | 648 |
| Summe | 67 243 | 29 847 | 37 396 |

Alle Ausfälle kommen von K4. Kein Kandidat verletzt dim X = 14, die Direktheit oder f₁.

**[N]** (`src/betas.py`.) In allen 37 396 Modellen ist β_c − w_c = 0 in jeder Farbe. Die sortierten β sind (8,8,9) in 29 898 und (7,9,9) in 7 498 Modellen. Das passt zu AGS, Fall (B): k = 0, b_c = v_c, β_c = w_c. Benutzt wird es nicht.

## 4. Der Brent-Test der Breite null

### 4.1 Paarprodukte und Inaktive

**[H]** Setze σ₀(T) = [T,T,0,0], σ₁(T) = [0,0,T,T], σ₂(T) = [0,T,0,0]. Dann gilt Π(σ_c(T)) = T in Farbe c und 0 sonst. Die beiden Paarprodukte eines reinen Pfads p⊗w in Farbe c (SAT §3, Tabelle) sind σ_c(p⊗w) und σ_c(p⊗w) + τ(p⊗w). Ihr Spann über alle reinen Basispfade ist σ(B) ⊕ τ(B^E) mit σ(B) = ⊕_c σ_c(B_c).

**[H]** Setze ψ(w) = w₃ + w₄. Dann gilt ψ∘σ_c = 0, ψ∘τ = id und für ein Produkt ψ(p,q;x,y) = q⊗(x+y). Ein Vektor w ∈ Π⁻¹(B) ist w = σ-Anteil + τ(ψ(w)).

**[H]** Ein inaktives Ω hat Π(Ω) ∈ B, also Ω ≡ τ(q_i⊗(x_i+y_i)) modulo σ(B). Es ist q_i⊗y_i ∈ B₁, also q_i⊗(x_i+y_i) ≡ q_i⊗x_i modulo B^E. Paare und Inaktive spannen also σ(B) ⊕ τ(B^E + C_in) mit C_in = ⟨q_i⊗x_i⟩. Nach K4 und Direktheit ist dim(B^E + C_in) = 25 + 12 = 37, also dim Q = 42 − 37 = 5 für Q = E/(B^E + C_in).

### 4.2 Y und Labelgleichungen

**[H]** Ein Y mit Nullfarbe n am Punkt P hat die Farbrechte u_c (c ≠ n) und ψ(Y):

| n | Produkt | Farbe 0 | Farbe 1 | Farbe 2 | ψ(Y) |
|---|---|---|---|---|---|
| 2 | (P,P; a,b) | P⊗a | P⊗b | – | P⊗(a+b) |
| 0 | (0,P; a,b) | – | P⊗b | P⊗(a+b) | P⊗(a+b) |
| 1 | (P,0; a,b) | P⊗a | – | P⊗(a+b) | 0 |

**[H] Labelgleichungen (L).** Ein aktives Ω mit Schlüssel (p, q; t), t = (t₁, t₂) ≠ 0, Rechten (x, y), Farblinks ℓ = (p, q, p+q) und Farbrechten v = (x, y, x+y) erfüllt in jeder Farbe c

    ℓ_c⊗v_c + Σ_k t_k P_k⊗u_{k,c} ∈ B_c,

wobei P_k der Punkt von Y_k ist und u_{k,c} = 0 in der Nullfarbe von Y_k. Das ist die Aussage Π(Ω) + Σ_k t_k Π(Y_k) ∈ B, farbweise gelesen. Sie ist dieselbe Gleichung wie (3) in SAT §3, aber ohne Quotienten und mit den wirklichen Y-Rechten. Alle Gleichungen sind homogen linear in (x, y, u).

### 4.3 Satz 1

**[H] Satz 1.** Sei die Lage gesättigt mit s_* = 0 und u = 0, die Y-Punkte gleich oder verschieden. Gilt τ(E) ⊂ P (P der Produktspann), so bilden die fünf Vektoren

    e_j = q_j⊗(x_j + y_j) + Σ_k t_{jk} ψ(Y_k)   (j = 1, …, 5, die aktiven Ω)

modulo B^E + C_in eine Basis von Q.

*Beweis.* Nach (L) liegt Ω_j + Σ_k t_{jk} Y_k in Π⁻¹(B) = σ(B) ⊕ τ(E). Sein τ-Anteil ist ψ(Ω_j + Σ_k t_{jk} Y_k) = e_j. Also ist Ω_j ∈ σ(B) + τ(e_j) + ⟨Y₁, Y₂⟩, und mit §4.1 folgt

    P = σ(B) + τ(B^E + C_in) + ⟨τ(e_1), …, τ(e_5)⟩ + ⟨Y₁, Y₂⟩.

Sei τ(t) ∈ P, geschrieben als Summe aus diesen Teilen mit Koeffizienten μ₁, μ₂ bei Y₁, Y₂. Π modulo B gibt 0 = μ₁[Y₁] + μ₂[Y₂] in D. Da [Y₁], [Y₂] eine Basis von D sind (dim D_Y = 2, §2), folgt μ = 0. Anwenden von ψ gibt t ∈ B^E + C_in + ⟨e_j⟩. Ist τ(E) ⊂ P, so erzeugen also die e_j den Raum Q. Fünf Erzeuger eines fünfdimensionalen Raums sind eine Basis. ∎

**[H]** Für den Ausschluss braucht man nur „e_j erzeugen Q“. Der Satz benutzt weder ℰ noch Masken oder Budgets.

### 4.4 Lockerung und Entscheidungsverfahren

Die Unbekannten sind die Y-Rechte u = (a₁, b₁, a₂, b₂) ∈ X⁴ (56 Bit) und je Aktivem (x_j, y_j).

**[H] Lockerung.** Zu einem Schlüssel κ = (p, q; t) und u sei E_κ(u) die Menge der e(x, y, u) über alle Lösungen (x, y) von (L) bei diesem u. Diese Menge ist leer oder affin: E_κ(u) = f_κ(u) + M_κ für u ∈ U_κ. Dabei ist G_κ = {(u, e)} ein linearer Teilraum von F₂⁵⁶ × Q, U_κ seine Projektion auf u, M_κ die Faser über u = 0 und f_κ linear auf U_κ modulo M_κ. Erlaubt man jedem der fünf Aktiven einen beliebigen Schlüssel, auch wiederholt, und einen beliebigen Punkt seiner Menge, so ist die Bedingung von Satz 1 erfüllbar genau dann, wenn es ein u gibt mit

    S(u) := Σ_{κ : u ∈ U_κ} span E_κ(u) = Q.

Denn eine Basis von Q aus der Vereinigung der E_κ(u) liefert fünf Aktive, und umgekehrt liegen fünf erzeugende e_j in S(u). Gibt es kein solches u, ist die Lage ausgeschlossen. Wiederholte Schlüssel und Label 3 bei beiden Y sind zugelassen. Es wird nicht verlangt, dass jedes Y referenziert ist, dass die Schlüssel zu einer Maske gehören oder dass die Y nicht null sind.

**[H] Verfahren.** Für u ≠ 0 sei I(u) = {κ : u ∈ U_κ}. Die Mengen {u : I(u) ⊇ I} = ∩_{κ∈I} U_κ sind die Flachstellen des Arrangements der U_κ.

1. **Spann-Vortest:** Ist Σ_κ (M_κ + f_κ(U_κ)) ≠ Q, so ist S(u) ≠ Q für alle u (Ergebnis `sup`).
2. **u = 0:** S(0) = Σ_κ M_κ. Ist das Q, ist das Ergebnis ein Fund (`FOUND_U0`). Das kam nicht vor.
3. **Flachverband:** Ausgehend von den U_κ werden alle Schnitte F ∩ U_κ gebildet, entdoppelt nach reduzierter Stufenform. Zu jeder Flachstelle F mit I = {κ : F ⊂ U_κ} wird geprüft:
   - **Potenzialschranke:** Pot(F) = Σ_{κ∈I} (M_κ + f_κ(F)) + Σ_{κ∉I, F∩U_κ≠0} (M_κ + f_κ(F ∩ U_κ)). Für jedes u ∈ F \ {0} gilt S(u) ⊂ Pot(F). Ist dim Pot(F) < 5, werden F und alle Unterflachstellen übergangen.
   - **Bildtest:** Für u ∈ F ist S(u) ⊃ M_I + span{f_κ(u) : κ ∈ I}. Das Bild von F unter u ↦ (f_κ(u) mod M_I)_{κ∈I} ist ein linearer Raum. Es wird vollständig durchlaufen (Dimension ≤ 24, sonst Abbruch `bigimg`). Gesucht ist ein Element, dessen Einträge zusammen mit M_I den Raum Q erzeugen.
4. Ist I(u) leer, so ist S(u) = 0. Sonst liegt u in seiner eigenen Flachstelle F = ∩_{κ∈I(u)} U_κ, und dort ist S(u) = M_{I(u)} + span{f_κ(u)}. Diese Flachstelle wird entweder erreicht und geprüft, oder ein Vorfahr mit u ∈ Vorfahr wird durch die Potenzialschranke übergangen. In beiden Fällen ist S(u) ≠ Q, wenn kein Fund gemeldet wird. Das Verfahren ist also exakt für die Lockerung.

**[H] Symmetrie.** Die Vertauschung Y₁ ↔ Y₂ (mit den Punkten und Nullfarben) vertauscht die Labels 1 und 2. Bei gleichem Punkt genügen daher die Nullfarbentypen (0,0), (1,1), (2,2), (0,1), (0,2), (1,2), bei verschiedenen Punkten P < Q alle neun. Die Modelle sind nur bis GL₃ × S₃ aufgezählt. Der Test läuft aber über alle Punkte, alle Nullfarben und alle 42 × 3 Schlüssel, und die Brent-Bedingung ist unter beiden Gruppen invariant (dieselbe Reduktion wie in SAT §2.1).

## 5. Ergebnisse der Rechnung

### 5.1 Gleicher Y-Punkt

**[N]** (`src/brent.cpp`, Modus 0, `ref/e0.summary.txt`.) Alle 37 396 Modelle, P = 1, …, 7, sechs Nullfarbentypen:

| m | Fälle | `sup` | Flachtest `excl` |
|---:|---:|---:|---:|
| 9 | 723 912 | 579 336 | 144 576 |
| 10 | 614 502 | 492 246 | 122 256 |
| 11 | 205 002 | 161 214 | 43 788 |
| 12 | 27 216 | 20 484 | 6 732 |
| Summe | 1 570 632 | 1 253 280 | 317 352 |

**Kein Fall liefert einen Fund**, keiner bricht ab (`toomany`, `bigimg`, `toolong` kommen nicht vor). Die Flachtests besuchen zusammen 54 071 787 Flachstellen (17 487 160 bei gleichen Nullfarben, 36 584 627 bei verschiedenen).

**[N]** Nebenbefund: Ob der Spann-Vortest greift, hängt in jedem der 261 772 Paare (Modell, P) nicht vom Nullfarbentyp ab. In 4 725 Modellen greift er an allen sieben Punkten. In den übrigen überleben 1 bis 4 Punkte den Vortest (15 850, 15 084, 74, 1 663 Modelle).

**[H]+[N] Folgerung.** Die gesättigte Lage ρ′ = 0, κ₀ = 12, s_* = 0, u = 0 mit gleichem Y-Punkt ist ausgeschlossen.

### 5.2 Verschiedene Y-Punkte, s_* = 0

**[N]** (`src/brent.cpp`, Modus 1.) Dieselben 37 396 Modelle sind auch die Inaktivmodelle bei verschiedenen Y-Punkten, wenn s_* = 0 ist (§3 benutzt den Y-Punkt nicht). Getestet sind alle 21 Paare P < Q und alle neun Nullfarbentypen, zusammen 7 067 844 Fälle, `ref/e1.summary.txt`:

| m | Fälle | `sup` | Flachtest `excl` |
|---:|---:|---:|---:|
| 9 | 3 257 604 | 1 170 072 | 2 087 532 |
| 10 | 2 765 259 | 994 383 | 1 770 876 |
| 11 | 922 509 | 319 896 | 602 613 |
| 12 | 122 472 | 39 285 | 83 187 |
| Summe | 7 067 844 | 2 523 636 | 4 544 208 |

**Kein Fall liefert einen Fund**, keiner bricht ab. Besucht werden 373 625 312 Flachstellen.

**[H]+[N] Folgerung.** Auch die gesättigte Lage ρ′ = 0, κ₀ = 12, s_* = 0, u = 0 mit verschiedenen Y-Punkten ist ausgeschlossen. Ob s_* = 0 bei verschiedenen Y-Punkten vorkommt, ist dafür gleichgültig. Der Volllauf gehört nicht zum Standardlauf von `run.sh` (zu lang), sondern zu `FULL=1`. Im Standardlauf wird die Stichprobe der Modelle mit laufender Nummer ≡ 0 mod 100 (374 Modelle, 70 686 Fälle) gegen `ref/e1.sample.summary.txt` geprüft.

## 6. Gegenproben

**[N]** (`run.sh` Schritt 5.) `src/brent_ref.py` ist eine unabhängige Python-Fassung. Sie baut das Gleichungssystem (L) zeilenweise mit den Annullatorformen von B_c, nimmt den Kern durch Zeilenstufenform und bildet den Flachverband mit Python-Ganzzahlen. Die C++-Fassung fügt dagegen Spalten in eine Pivottafel ein. Beide geben auf den Modellen 0, 20000, 32000, 37000 (gleicher Punkt) und 25000 (verschiedene Punkte) dieselben Ergebnisse. Vor dem Ausbau stimmten beide außerdem auf 14 zufälligen Modellen überein, mit je 42 Fällen und den Zielrängen 3, 4 und 5.

**[N] Verfälschte Gegenprobe (a).** Behauptung: „Auch das abgeschwächte Ziel, Spann drei statt fünf, wird nie erreicht.“ `run.sh` setzt das Ziel auf drei. Auf den Modellen 10000, 15000 und 30000 finden C++ und Python übereinstimmend Lösungen. Die Behauptung ist widerlegt. Der Test kann also Lösungen finden, und sein Ergebnis bei Rang fünf ist nicht leer wahr.

**[N] Verfälschte Gegenprobe (b).** Eine Referenz, in der ein Ausschluss durch einen Fund ersetzt ist, wird von `cmp` als abweichend erkannt.

**[N]** Bei Ziel vier verwerfen schon alle Stichprobenfälle, bei Ziel drei fast alle. Für das Ergebnis wird das nicht benutzt.

## 7. Restregister und genaue Stelle

**[H]** Nach diesem Bericht bleibt bei u = 0:

1. **ρ′ = 0, κ₀ = 12, verschiedene Y-Punkte, s_* = 1 (j = 13, b = 24).** Satz 1 gilt wörtlich. B^E enthält dann zusätzlich den fehlenden reinen Pfad p_*⊗z mit z ∉ X_in. Es bleibt dim Q = 42 − 25 − 12 = 5. Es fehlt die Modellaufzählung: Codes mit Σ_c dim L_c = 12 und X_in = F₂²⁴/K mit dim K = 11, dazu die Lage (c_*, p_*) des fehlenden Pfads (21 Möglichkeiten). Danach läuft derselbe Test. Ich habe das nicht gerechnet. Der Aufwand je Modell ist 21-mal der von §5.2, und die Zahl der Modelle steigt mit einem zweiten Zusatzwort.
2. **κ₀ ≤ 11** (ungesättigt), gleicher und verschiedener Y-Punkt: unverändert, mit den Mustern und Masken aus OBU §6.1. Hier ist X_in echt kleiner und die fehlenden reinen Richtungen sind nicht festgelegt. Der Test der Breite null greift nicht unmittelbar. Man bräuchte den Quotiententest auf Breite 14 − j wie in SAT §3, bei mehr als zwei fehlenden Richtungen.
3. **κ₀ = 12 mit ρ′ ≥ 1**, falls diese Lage vorkommt (Lemma B in OBU §3.2 lässt κ₀ ≤ 14 bei ρ′ = 1 zu): nicht gesättigt im Sinn von OBU §4, hier nicht behandelt.
4. **u = 1 und u = 2:** unverändert wie in OBU §6.2.

**[H] Hängestelle für Punkt 2.** Bei κ₀ ≤ 11 ist ker T mindestens zweidimensional, und die Inaktiven erzeugen J nicht mehr. Die Struktur aus §3.1 (eine einzige Relation M, X = F₂²⁴/K) fällt weg. Ohne sie gibt es keine vollständige Modellaufzählung.

## 8. Wiedereinstiege aus dem Auftrag

- **Brent-Test aus SAT §2–§3:** übertragen, als Breite null mit Labels (§4). In der gesättigten Lage mit s_* = 0 gibt es keinen Quotienten. Die Rolle des Spannrangs übernimmt Satz 1. **[H]**
- **Muster v = 3, F-Rang von U_C, Lifts mit Länge:** nicht benutzt. Der Ausschluss in §5 gilt für jedes Muster, denn der Test benutzt ℰ nicht.
- **AGS und Dots K₃,₂ (`chatgpt-14-3-h4-gruppencode.md` §2):** gelesen. AGS Fall (B) ist mit §3.2 verträglich (β_c = w_c in allen Modellen, [N]). K₃,₂ wird nicht gebraucht.
- **Dots Farbtransporter T_in (`chatgpt-14-3-h4-asym.md` §§2–4):** gelesen, nicht benutzt. In der gesättigten Lage ist jede Inaktivrechte in genau einer Gruppe je Farbe festgelegt, also ist eine Abbildung x ↦ (Farbpunkt)⊗ν auf den Gruppen sinnvoll. Ob sie auf ganz X wohldefiniert ist, habe ich nicht geprüft, weil der Brent-Test ohne sie auskommt. **[V]**

## 9. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt python3 (nur Standardbibliothek) und einen C++-Compiler (g++ oder `$CXX`), kein pip. `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python läuft mit `-I -B`. Rückgabecode 0, höchstens zwei Jobs gleichzeitig.

Schritte:

1. Stufe A (C++), Vergleich der Träger mit `ref/A9.txt` bis `ref/A12.txt`.
2. Stufe B/C (Python), Zählungen und SHA-256 der Modelldatei, Farbdaten.
3. Brent-Test bei gleichem Y-Punkt, alle Modelle, Zusammenfassung gegen `ref/e0.summary.txt`. Sie enthält die SHA-256 aller sortierten Ergebniszeilen.
4. Brent-Test bei verschiedenen Y-Punkten auf den Modellen mit laufender Nummer ≡ 0 mod 100.
5. Python-Referenz gegen C++.
6. Die verfälschten Gegenproben (a) und (b).

`FULL=1 sh run.sh` rechnet zusätzlich §5.2 für alle Modelle, in 32 Teilen mit je zwei Jobs, jeder Job deutlich unter 30 Minuten. Die Referenzen `e0.summary.txt` und `e1.summary.txt` stammen aus den Volläufen mit demselben Testcode, vor einer Änderung nur am Eingabeformat. Die Zeilen wurden über den Modellinhalt auf die neue Nummerierung umgeschrieben. `e0.summary.txt` hat der Probelauf von `run.sh` mit dem endgültigen Code vollständig reproduziert, samt SHA-256 aller Zeilen. Für `e1.summary.txt` stimmt die Stichprobe aus Schritt 4 überein, ebenfalls samt SHA-256. Den Pfad `FULL=1` als Ganzes habe ich nicht erneut laufen lassen. Der Prüfer vergleicht die Zusammenfassungen selbst mit `ref/`. Die SHA-256 der Referenzdateien stehen in der README.

**[N]** Probelauf von `sh run.sh` auf dieser Maschine mit höchstens zwei Jobs: Rückgabecode 0, alle Prüfungen bestanden, 1 133 Sekunden Wandzeit (etwa 19 Minuten), 33 Minuten Prozessorzeit.

## 10. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (§§1–5), `STATUS.md` (Kopf), `LOG.md` (Ende), der Auftrag, `versuche/V-OH6BU-h6-budget.md` und die Liste von `versuche/`, unter `erkundung/char2-allgemein/`: `opus-14-3-h6-budget.md`, `opus-14-3-h6-nichtbinaer.md`, `chatgpt-14-3-h6.md`, `chatgpt-14-3-h5-saettigung.md`, `antigravity-saettigungsstarre.md`, `chatgpt-14-3-h4-gruppencode.md` (§§1–3), `chatgpt-14-3-h4-asym.md`, `opus-14-3-h6-budget/src/budget.py`, `opus-14-3-h6-budget/src/sol.py` (Kopf), `opus-14-3-h6-budget/run.sh` und `README.md`; `erkundung/moonshots/opus-gegenlesung-starre-astra.md` (Kopf und Urteile).
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: Volllauf §5.1 etwa 13 Minuten auf vier Kernen, Volllauf §5.2 etwa 37 Minuten auf vier Kernen. Dazu kommen Aufzählung, Python-Proben und Gegenproben mit zusammen etwa zwei Stunden Kernzeit, und ein Probelauf von `run.sh`.
- Projektgedächtnis: nichts geschrieben.
