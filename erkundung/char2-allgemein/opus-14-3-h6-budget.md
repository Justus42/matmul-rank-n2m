Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei θ ≥ 2 im Profil 14.3, nichtbinärer Teil: Budgetzeilen und Länge

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-budget.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-budget/`. Gescheiterte Ansätze: `versuche/V-OH6BU-h6-budget.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- H6 = `chatgpt-14-3-h6.md`
- A = `chatgpt-14-3-h5-nichtbinaer.md` (Punktdirektheit, C = D + z′D, KMC, UC1, UC2, UC3)
- OGH5 = `opus-gegenlesung-h5-kette.md`
- SAT = `chatgpt-14-3-h5-saettigung.md` (Sättigungslemma S*)
- UNG = `chatgpt-14-3-h5-ungesaettigt.md` (Slotcode)
- OTZ = `opus-14-3-h6-theta-zwei.md` (Zeilengenerator, Lückensumme)
- OHR = `opus-14-3-h6-rest.md` (`gen.py`, skalarer Filter)
- ONB = `opus-14-3-h6-nichtbinaer.md` (Maskenregister, Vorbericht)

## 1. Ergebnis

| Teil | Ergebnis | Art |
|---|---|---|
| Lemma A (§3.1) | Die gesättigten Gruppen W′_{c,p} = {x : p⊗x ∈ B_c} sind ausgerichtet: ℰ(x) = p⊗α_x. Damit ist die erste Vermutung aus ONB §4.2 hergeleitet. | [H] |
| Lemma B (§3.2) | **β_c − w_c ≥ 2ρ′_c in jeder Farbe, für alle k ≤ 4.** Damit ist die zweite Vermutung aus ONB §4.2 hergeleitet. κ₀ ≤ 12, 14, 15 für ρ′ = 0, 1, 2 gilt ohne Vermutung. P1 und P2 gelten farbweise bei Lücke ≤ 1, für alle drei Tupel. | [H], [N] |
| S* für H6 (§4) | Bei ρ′ = 0 und κ₀ = 12 ist die Lage gesättigt, j ∈ {13, 14} und s_* ≤ 1. Bei u = 0 mit gleichem Y-Punkt folgt mit dem Slotcode s_* = 0: Die zwölf Inaktiven erzeugen alle 25 reinen Gruppenrichtungen. Einen Widerspruch gibt das allein nicht. | [H] |
| Budget × Masken (§5) | Die Budgetzeilen von `gen.py` geben je Labeltyp Punktkapazitäten und die Mindestzahl der Aktiven. Daraus entstehen die zulässigen Schlüsselauswahlen. Mit ihnen werden UC1, UC2, UC3 und C ⊂ N bei n = 1 geprüft, dazu KMC bei n ≥ 2, auch mit den gemischten Termen der Auswahl in V_vis. | [H], [N] |
| u = 0 | **Muster (2,4,0) fällt in allen 126 n = 1-Masken.** Muster (1,4,1) fällt in den 36 Masken mit gleichem Y-Punkt und δ ∈ {112, 121, 211}. Keine ganze Maske fällt neu, alle 465 n = 2-Masken bleiben. | [N] |
| u = 1 | Die Budgetkapazität schließt 2286 Masken mit n ≥ 2 aus, die das alte Register behielt, **darunter alle 126 mit n = 4**. Bei n = 1 fällt keine Maske. (2,4,0) fällt in allen 3888 n = 1-Masken, die übrigen Muster teilweise. | [N] |
| u = 2 | **456 n = 1-Masken fallen ganz** (Budgetkapazität): 216 bei θ = 2, 240 bei θ = 3, keine bei θ = 4. Dazu 15 786 Masken mit n ≥ 2, **darunter alle 468 mit θ = 2 und n = 2**. (2,4,0) fällt überall, (1,4,1) und (4,3,1) teilweise. | [N] |
| Gesamturteil | **Kein Tupel, kein Labeltyp und keine Lage ist ganz ausgeschlossen.** Das Restregister ist kleiner: Je Maske fallen Muster (k, v, dim U_C). Die genaue Stelle steht in §6, die Hängestelle in §7. | [H], [N] |

## 2. Rahmen

**[Ü]** (H6 §1, ONB §2.) r = 69, A = F₂³, X = F₂¹⁴, β = 25, D = V/B ≅ F₂², π′ = 2. Tupel (u, dΩ, qΩ) = (0,1,1), (1,1,1), (2,1,1) mit |Ω| = 17, 18, 19. ℰ: X → A_F ⊗ M, F = F₂(z), k = dim ker ℰ ≤ 2 + u. U = ℰ(X), N = Σ_f f(U) binär. Labeltypen K = (K₀, K₁, K₂), Referenzen, Masken S der Dimension n, erlaubte Schlüssel (p, q; d) und Normalen N_b wie in ONB §3. Die Programme `sol.py`, `masks.py`, `kmc.py`, `uc1.py` sind unverändert aus `opus-14-3-h6-nichtbinaer/src/` übernommen.

**[Ü]** (A §4, ONB §5.3.) Bei n = 1 ist C = ⟨γ, z′γ⟩, d = 2 und V_vis = C. Also gilt C ⊂ N (C₀ = C ∩ N ⊇ V_vis). KMC verlangt v ≥ 4 − r_max = 3 und dim U_C = 14 − k − 3v. Ein Muster (k, v, dim U_C) bezeichnet eine Wahl von k und v.

**[Ü]** (A §4.1.) UC1: A⊗f(U_C) ⊂ U_C + Δ_f. UC2: a⊗f(L p) + f(p) L(a) ∈ U_C + Δ_f für alle f, a, p. S_L ist der Lösungsraum von UC2 in Hom(A, A⊗C). UC3: Für jeden aktiven Schlüssel gibt es L ∈ S_L und ν ∈ C mit [ε₀N_b] = L(p) + [p⊗ν] und [ε₁N_b] = L(q) + [q⊗ν] modulo U_C. Die F-Rang-Bedingung rank_F U_C ≥ 3 − u bei v = 3 stammt aus ONB §5.2 (generischer Rang ≥ 12 − u nach H6 §1).

## 3. Punktrelationen

### 3.1 Lemma A: Ausrichtung der gesättigten Gruppen

**[Ü]** (A §2, OGH5 (a).) Die gewählten reinen Gruppen sind ausgerichtet: Für w ∈ W_{c,r} gilt ℰ(w) = r⊗α_w.

**[H] Lemma A.** Sei p⊗x ∈ B_c. Dann gilt ℰ(x) = p⊗α_x für ein α_x ∈ M.

*Beweis.* Schreibe p⊗x = Σ_r r⊗w_r mit w_r ∈ W_{c,r}. Wende id⊗ℰ an: p⊗ℰ(x) = Σ_r r⊗r⊗α_r. Kontrahiere den ersten Faktor mit einer Form f mit f(p) = 0. Das gibt 0 = Σ_{f(r)=1} r⊗α_r. Die vier Punkte mit f(r) = 1 bilden eine affine Ebene. Ihre einzige lineare Relation ist die Summe aller vier. Also sind die α_r auf dieser Ebene gleich. Die drei Formen mit f(p) = 0 haben Ebenen, die jeden Punkt r ≠ p treffen und sich paarweise schneiden. Also gilt α_r = α für alle r ≠ p. Kontrahiere nun mit einer Form f mit f(p) = 1. Die übrigen drei Punkte ihrer Ebene summieren sich zu p. Es folgt ℰ(x) = p⊗α_p + p⊗α = p⊗(α_p + α). ∎

**[H]** Folge: Für eine Relation Σ_p p⊗w_p = 0 mit w_p ∈ W′_{c,p} gilt ℰ(w_p) = p⊗α_p. Anwenden von id⊗ℰ gibt Σ_p p⊗p⊗α_p = 0. Die sieben Tensoren p⊗p haben nur die Relation „Summe aller“. Also ist α_p = α für alle p, mit einem gemeinsamen α. Die erste [V] in ONB §4.2 ist damit hergeleitet.

### 3.2 Lemma B: Jede Punktrelation kostet zwei

Sei R der Raum der Punktrelationen der gesättigten Gruppen in Farbe c, ρ = dim R = ρ′_c. Nach §3.1 gibt es eine lineare Abbildung α: R → M. Setze a = rank α, R₀ = ker α, r₀ = dim R₀, K = ker ℰ.

**[H]** Seien T ⊂ A⊗X der Spann der Punkttensoren p⊗w_p aller Relationen und Z ⊂ X der Spann ihrer Werte. Dann gilt β_c − w_c ≥ dim T − dim Z.

*Beweis.* Für jede Summe Σ_p p⊗V_p gilt dim ≥ dim Σ_p V_p. Grund: Fügt man p⊗V_p zu einem Raum B′ mit Rechtsspann W′ hinzu, so liegt p⊗x ∈ B′ nur für x ∈ W′. Die Dimension wächst also um mindestens dim(W′ + V_p) − dim W′. Wende das auf das Bild von B_c in A⊗(X/Z) an. Dessen Dimension ist höchstens β_c − dim T, denn T ⊂ B_c ∩ (A⊗Z). Sein Rechtsspann hat die Dimension w_c − dim Z. ∎

**[H]** dim T = 6a + dim(T ∩ A⊗K). Denn id⊗ℰ bildet T auf den Spann der p⊗p⊗α(r) ab, also auf (Spann der p⊗p) ⊗ α(R), und das hat die Dimension 6a. Ebenso gilt dim Z ≤ 3a + dim(Z ∩ K) ≤ 3a + k. Jede einzelne Relation hat höchstens vier unabhängige Werte (sieben Werte, drei Relationen), also gilt auch dim Z ≤ 4ρ.

**[H]** Drei Fälle:

- **r₀ = 0:** dim T ≥ 6ρ und dim Z ≤ 4ρ. Also β_c − w_c ≥ 2ρ.
- **r₀ = 1:** Die Kernrelation ist eine affine Karte mit J vom Rang 3. Ihre Punkttensoren übersteigen ihren Rechtsrang um mindestens 2 (ONB §4.1, [N] dort über alle 40 320 Karten bei k = 4). Der Rechtsrang ist mindestens 3, der Tensorrang also mindestens 5. Ist a = 0, so ist die Lücke ≥ 2 = 2ρ. Ist a ≥ 1, so gilt dim T ≥ 6a + 5 und dim Z ≤ 3a + 4. Die Lücke ist ≥ 3a + 1 ≥ 2a + 2 = 2ρ.
- **r₀ ≥ 2: unmöglich bei k ≤ 4.** Zwei unabhängige Kernrelationen sind affine Karten p ↦ d + Jp nach K. Ihre Werte sind ungleich null nur an verschiedenen Stellen (f₁ ≤ 1, Lemma S). Ihre Punkttensoren liegen in B_c ∩ (A⊗K), haben also nach Lemma S höchstens den Rang f_k = 2k − 1.

**[N]** (`src/rel2.py`.) Aufgezählt werden alle Kernrelationen mit paarweise verschiedenen Nichtnullwerten:

| k | Relationen | Paare mit f₁ ≤ 1 | kleinster Rang der Punkttensoren minus f_k |
|---|---|---|---|
| 1 | 0 | 0 | – |
| 2 | 0 | 0 | – |
| 3 | 1344 | 0 | – |
| 4 | 40320 | 48 | 2 |

Also gibt es kein zulässiges Paar, oder der Rang übersteigt f_k. In beiden Fällen ist r₀ ≥ 2 unmöglich.

**[Ü]** Lemma S wird hier in der Form benutzt, in der H5 §1 es anwendet: als Schranke für die reinen Tensoren mit Rechtsteil in einem j-dimensionalen Raum (f(W) dort). Die Punkttensoren gesättigter Gruppen liegen in B_c. Die Schranke gilt also für sie. Sollte Lemma S nur für gewählte Gruppen formuliert sein, ist das die Stelle, an der Lemma B nachzuprüfen ist.

**[H] Folgerungen.**

- β_c − w_c ≥ 2ρ′_c für alle Farben und alle u. Mit Σ_c ⌊(β_c − w_c)/2⌋ ≤ 2 auf allen Zeilen (OTZ, [N] dort) folgt ρ′ ≤ 2 und mit Satz D und Griesmer κ₀ ≤ 12, 14, 15 für ρ′ = 0, 1, 2 (ONB §4.3).
- In jeder Farbe mit Lücke ≤ 1 ist ρ′_c = 0. Dort sind gesättigte und gewählte Gruppen gleich, P1 und P2 gelten (OGH5 P1, P2), für k ≤ 4, also für alle drei Tupel.

## 4. Sättigung S* in H6

**[H]** Sei ρ′ = 0, also β_c − w_c ≤ 1 in jeder Farbe. Dann ist G = ⊕_{c,p} W_{c,p} 25-dimensional, s: G → X die Summenabbildung, W = X, J = ker s und dim J = 11. Jedes inaktive Ω gibt ein Tupel g_i ∈ J (SAT §1, [Ü]). T: F₂^{κ₀} → J, e_i ↦ g_i. Nach Satz D hat ker T Mindestgewicht 9. Ein zweidimensionaler Code mit Mindestgewicht 9 braucht Länge ≥ 9 + 5 = 14. Für κ₀ ≤ 13 gilt also dim ker T ≤ 1. Nach §3.2 ist κ₀ ≤ 12.

**[H] κ₀ = 12 (gesättigt).** Es folgt dim ker T = 1 und T surjektiv, also J ⊂ G_in. Wie in SAT (1) folgt b − j = 11, mit b = dim G_in und j = dim s(G_in). Lemma S verlangt b ≤ f_j: j ≤ 11 gibt 2j − 1 < j + 11, j = 12 gibt f₁₂ = 22 < 23. Also j ∈ {13, 14}, b ∈ {24, 25} und s_* = 25 − b ∈ {1, 0}.

**[H] Slotcode.** Wie in UNG (S) gilt dim R_* = s_* − (14 − j) = 11 − t mit t = dim(J ∩ G_in). Im gesättigten Fall ist R_* = 0. Jeder Slot hat dann eine Nullspalte, also ein Einzelslotwort. Bei u = 0 mit gleichem Y-Punkt gibt es keine Einzelslots (OHR §4, [Ü]). Dort folgt s_* = 0, j = 14 und b = 25: Die zwölf Inaktiven erzeugen alle reinen Gruppenrichtungen. Bei κ₀ ≤ 11 gilt t ≥ κ₀ − 1 und s_* ≤ 3·(2^{11−t} − 1) (UNG §2 mit ω = 3).

**[H]** Ein Widerspruch folgt daraus nicht. In H5 kam der Ausschluss erst aus einem Brent-Test auf Breite eins oder zwei mit voller Orientierungsaufzählung (SAT §2). Diesen Schritt habe ich für H6 nicht gemacht.

**[H]** Dots Einzelgruppenpreis (`chatgpt-14-3-h4-rest.md` §2) ist bei u = 0 mit gleichem Y-Punkt gegenstandslos: Er kostet einen Einzelslot, und den gibt es dort nicht.

## 5. Budgetzeilen und Masken

### 5.1 Kapazität

**[H]** (`src/budget.py`.) Die Zeilen von `gen.py` (OHR, [Ü]: Lemma S, (Q), Σ w_c ≥ 14, transversale Kerne Q_c) werden je Labeltyp aufgezählt. Jede Zeile gibt:

- je Farbe c und lokale Klasse λ ∈ D/K_c eine Punktkapazität: 1, wenn λ transversal ist (λ ∉ Q_c), sonst 2, 3, 7 bei Lücke 0, 1, ≥ 2 (H6 §1, [Ü]);
- κ₀max nach Satz D und Griesmer mit Δ = 11 + ρ′ und ρ′ ≤ Σ_c ⌊(β_c − w_c)/2⌋ (§3.2).

Eine Auswahl wählt je Farbe und Klasse eine Punktmenge innerhalb der Kapazität. Die Y-Referenzen belegen ihren Punkt in jeder sichtbaren Farbe. Ein Schlüssel (p, q; d) ist nutzbar, wenn seine drei Punkte in den Mengen seiner Klassen liegen. Eine Auswahl braucht mindestens |Ω| − κ₀max Aktive, höchstens zwei je linker Matrix.

**[H]** Ein Test, der monoton in den Schlüsseln ist, wird nur auf den inklusionsmaximalen Auswahlen geführt. Jede wirkliche Lage hat ihre aktiven Schlüssel in einer solchen Auswahl.

### 5.2 Tests

- **T1 (Kapazität):** Gibt es überhaupt eine Auswahl?
- **T2 (UC1 mit Auswahl):** UC1 mit Δ_f aus der Auswahl statt aus allen erlaubten Schlüsseln.
- **T3 (UC1 bis UC3 und C ⊂ N mit Auswahl, n = 1):** je Muster und U_C:
  1. UC1;
  2. S_L aus UC2;
  3. Schlüssel, die UC3 nicht erfüllen, werden gestrichen, danach wird alles neu berechnet (größter Fixpunkt);
  4. danach muss die Auswahl noch genug Aktive haben, die Referenzen enthalten und UC1 erfüllen;
  5. schließlich C ⊂ N.

  **[H]** Für C ⊂ N gilt: Der C-Teil von N ist Σ_f f(U_C) + Γ, mit Γ gespannt von f(Lp) für f(p) = 0 und von f(Lp) + f′(Lp′) für f(p) = f′(p′) = 1. Denn N = Σ_f f(U), und U ist U_C plus die Lifts p⊗ν̄ + c_p mit [c_p] = L(p). Mit L aus ganz S_L ist das eine obere Schranke. C ⊂ N verlangt, dass sie ganz C ist.

  **[H]** Jeder Schritt ist eine Lockerung: S_L wächst mit Δ_f, also enthält der Fixpunkt jede selbstverträgliche Aktivmenge der Auswahl.
- **T4 (n ≥ 2):** KMC-Kurztest mit Δ aus der Auswahl. In einer zweiten Fassung enthält V_vis zusätzlich die gemischten Terme f(ε₀N_b) + g(ε₁N_b) mit f(p) = g(q) jedes ausgewählten Schlüssels (A §4). Diese Fassung ist nicht monoton und prüft jede Auswahl einzeln.

  **[H]** Sind an einer linken Matrix alle drei Labels nutzbar, so geben zwei davon dasselbe V_vis und Δ wie alle drei, denn N_b ist linear in d. Die volle Auswahl steht also für eine zulässige Aktivmenge.

## 6. Ergebnis je Lage

### 6.1 u = 0

**[N]** (`ref/t1.u0.txt`, `ref/t3.u0.txt`, `ref/t4.u0.txt`.)

- **T1:** Bei u = 0 stimmt die Budgetkapazität Maske für Maske mit dem Kapazitätsfilter von ONB überein. Alle 126 n = 1-Masken haben eine Auswahl, bei n = 2 fallen 90 Masken wie in ONB.
- **T2:** Keine n = 1-Maske fällt, alle sechs Muster bleiben.
- **T3:**
  - (2,4,0) fällt in allen 126 Masken.
  - (1,4,1) fällt in 36 Masken: gleicher Y-Punkt (Punkt 1 für beide Y), δ ∈ {112, 121, 211}, je 12 Masken.
  - (0,3,5), (0,4,2), (1,3,4), (2,3,3) bleiben in allen 126 Masken.
- **T4:** Alle 465 n = 2-Masken bestehen, auch mit den gemischten Termen.

**[N]** Diagnose (`run.sh` und Einzelläufe von `t3.py`):

| Variante | (2,4,0) fällt in | (1,4,1) fällt in |
|---|---|---|
| T3 wie oben | 126 | 36 |
| ohne C ⊂ N (`--no-gamma`) | 126 | 36 |
| ohne UC3 (`--no-uc3`) | 60 | 0 |
| alle erlaubten Schlüssel, Bedarf null (`--all-keys`) | 84 | 0 |

UC3 trägt also beide Ausschlüsse allein. Die Auswahl aus den Budgetzeilen ist für (1,4,1) und für 42 der 126 Ausschlüsse von (2,4,0) nötig.

**[H]** Das Restregister bei u = 0 ist damit: 126 n = 1-Masken mit den Mustern (0,3,5), (0,4,2), (1,3,4), (2,3,3) und in 90 von ihnen zusätzlich (1,4,1), dazu 465 n = 2-Masken (KMC mit Auswahl).

### 6.2 u = 1 und u = 2

**[N]** (`ref/t1.u1.txt`, `ref/t3.u1.txt`, `ref/t3.u2.txt`, `ref/t4.u1.txt`, `ref/t4.u2.txt`.) „alt“ ist die Zahl der Überlebenden in ONB §6.1, „neu“ die Zahl nach T1 bis T4.

| u | θ | n = 1 alt → neu | n = 2 | n = 3 | n = 4 | n = 5 |
|---|---|---|---|---|---|---|
| 0 | 2 | 126 → 126 | 465 → 465 | – | – | – |
| 1 | 2 | 1404 → 1404 | 2394 → 2178 | – | – | – |
| 1 | 3 | 2484 → 2484 | 13 086 → 12 276 | 1836 → 702 | **126 → 0** | – |
| 2 | 2 | 612 → 396 | **468 → 0** | – | – | – |
| 2 | 3 | 2292 → 2052 | 7830 → 7074 | 549 → 477 | – | – |
| 2 | 4 | 1988 → 1988 | 18 054 → 13 314 | 9655 → 2013 | 2331 → 297 | 85 → 11 |

**[N]** Alle neuen Ausschlüsse ganzer Masken kommen aus T1, der Budgetkapazität:

- n = 1 bei u = 2: Die 456 Masken haben keine zulässige Auswahl. Eine eigene Zählung der Auswahlen allein ergab dieselben 72 Masken je δ ∈ {112, 121, 211} bei θ = 2 und 80 je δ ∈ {122, 212, 221} bei θ = 3. Dieser Lauf ist nicht Teil von `run.sh`.
- n ≥ 2: In `t4` gilt für jede Maske des alten Registers, dass sie den KMC-Test mit Auswahl, auch mit gemischten Termen, genau dann besteht, wenn sie eine Auswahl hat. KMC mit Auswahl schließt also nichts zusätzlich aus.

**[H]** Diese Ausschlüsse hängen an drei Eingängen: den Zeilen von `gen.py` (OHR), der Punktkapazität (H6 §1) und κ₀max über Lemma B. In ONB stand statt Lemma B die pauschale Schwelle |Ω| − 15.

**[N]** Muster bei n = 1 (Masken des alten Registers, in denen das Muster besteht):

| u | θ | Masken | (0,3,5) | (0,4,2) | (1,3,4) | (1,4,1) | (2,3,3) | (2,4,0) | (3,3,2) | (4,3,1) |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 2 | 126 | 126 | 126 | 126 | 90 | 126 | 0 | – | – |
| 1 | 2 | 1404 | 1404 | 1188 | 1404 | 1044 | 1260 | 0 | 1188 | – |
| 1 | 3 | 2484 | 2484 | 1188 | 2268 | 720 | 2268 | 0 | 1188 | – |
| 2 | 2 | 612 | 396 | 396 | 396 | 348 | 396 | 0 | 396 | 348 |
| 2 | 3 | 2292 | 2052 | 528 | 1536 | 384 | 1428 | 0 | 528 | 384 |
| 2 | 4 | 1988 | 1988 | 660 | 1796 | 120 | 1668 | 0 | 660 | 120 |

Die Spalten nach Labeltyp δ stehen in den Zeilen `PAT` der Referenzdateien. **(2,4,0) fällt in allen Lagen.** Bei u = 0 heißt das: Die Lage k = 2 = 2 + u, h = 6, U_C = 0 aus ONB §6.2 ist ausgeschlossen.

**[N]** Die F-Rang-Bedingung bei v = 3 ändert in der Stichprobe von u = 1 (Masken mit laufender Nummer ≡ 0 mod 32) nichts (`run.sh`). Bei u = 2 ist sie leer, denn dim U_C ≥ 1 gibt schon F-Rang ≥ 1. Bei u = 0 fällt kein Muster mit v = 3.

**[H] Restregister.** Je Lage bleiben die Masken der Spalte „neu“. Bei n = 1 steht die Zahl der Masken je Labeltyp und Muster in den Zeilen `PAT` von `ref/t3.u*.txt`. Die Muster jeder einzelnen Maske gibt `t3.py` auf stderr aus, mit Labeltyp, Referenzlage und Keilwerten. Kein Labeltyp und kein Tupel ist leer: In jeder Zeile der Tabelle bleibt mindestens eine n = 1-Maske, und jeder Labeltyp hat n = 1-Masken in `ref/t3.u*.txt` mit `survive` > 0.

## 7. Hängestelle und Abbruch

Drei Ansätze, in jeder Lage dieselben, nach der Abbruchregel:

1. **Budgetkapazität (T1):** Bei u = 0 fällt nichts Neues. Bei u = 1 fallen Masken mit n ≥ 2, darunter die ganze Lage n = 4. Bei u = 2 fallen n = 1-Masken und die ganze Lage θ = 2, n = 2.
2. **UC1 mit Auswahl (T2, u = 0):** Weder eine Maske noch ein Muster fällt.
3. **UC2, UC3 und C ⊂ N mit Auswahl (T3), KMC mit gemischten Termen (T4):** Muster fallen, keine weitere ganze Maske.

Dazu kommt die Theorie aus §3 und §4. Sie schärft die Eingänge: Lemma B trägt κ₀max in T1. Einen eigenen Ausschluss gibt sie nicht. Bei u ≥ 1 gibt es Einzelslots (OHR §4), dort greift auch der Slotcode aus §4 nicht.

**Hängestelle [H].** In den übrigen Mustern lässt jede n = 1-Maske ein U_C zu, das UC1, UC2, UC3 und C ⊂ N mit einer Auswahl erfüllt. Diese Tests sind linear in U_C und S_L. Sie sehen weder t, g und s_* aus §4 noch die Orientierungen der Inaktiven. Die Brücke fehlt: eine Formel, die dim U_C oder das Muster (k, v) mit j, s_* und dem Slotcode verbindet. Für die gesättigte Lage bei u = 0 mit gleichem Y-Punkt (b = 25, alle Gruppen von zwölf Inaktiven erzeugt) wäre der nächste Schritt ein Brent-Test auf Breite eins oder zwei wie in SAT §2, mit den Budgetzeilen als Farbgrößen.

**Wiedereinstieg [V]:**

- Den Brent-Test aus SAT §2 auf die gesättigte Lage κ₀ = 12, s_* = 0 bei u = 0 mit gleichem Y-Punkt übertragen.
- Die Muster mit v = 3 (h = 5) über den F-Rang von U_C und die Zahl der Lifts mit der Länge verbinden.
- Antigravitys Zweifarbenlemmas (`antigravity-saettigungsstarre.md`, gegengelesen in `erkundung/moonshots/opus-gegenlesung-starre-astra.md`) und Dots Kern K₃,₂ (`chatgpt-14-3-h4-gruppencode.md` §2). Beide habe ich nicht gelesen.

## 8. Reproduktion

**[N]** `sh run.sh` im Ordner `opus-14-3-h6-budget/` endete mit Rückgabecode 0 nach 517 s Wandzeit auf zwei Kernen (`taskset -c 0,1`). Es braucht nur Python 3 mit der Standardbibliothek, `cmp`, `awk` und `grep`. Kein pip-Aufruf, `PIP_TARGET` und `PYTHONPATH` sind gelöscht, Python läuft mit `-I`, höchstens zwei Aufträge laufen gleichzeitig. Geprüft werden:

- `rel2.txt` (Lemma B), `t1.u0`, `t2.u0`, `t3.u0`, `t3.u0.res`, `t4.u0` byteweise gegen `ref/`;
- Stichproben von T3 bei u = 1 und u = 2 (Masken mit laufender Nummer ≡ 0 mod 32) gegen `ref/t3.u1.sample.txt` und `ref/t3.u2.sample.txt`;
- (2,4,0) besteht bei u = 0 in keiner Maske;
- die F-Rang-Bedingung ändert die Stichprobe bei u = 1 nicht.

Absichtlich verfälschte Gegenproben, die `run.sh` erkennen muss:

- (a) „Mit allen erlaubten Schlüsseln statt der Auswahl fällt (2,4,0) ebenso.“ Erkannt: (2,4,0) besteht dann in 42 Masken.
- (b) „C ⊂ N allein schließt (2,4,0) aus.“ Erkannt: Ohne UC3 besteht (2,4,0) in 66 Masken.
- (c) Eine Referenz, in der (2,4,0) besteht. Erkannt: Sie weicht von der Rechnung ab.

Die vollen Läufe bei u = 1 und u = 2 (`ref/t1.u1.txt`, `ref/t3.u1.txt`, `ref/t3.u2.txt`, `ref/t4.u1.txt`, `ref/t4.u2.txt`) brauchen mehrere Stunden auf zwei Kernen. `FULL=1 sh run.sh` startet sie in Teilen von je unter 30 Minuten und vergleicht sie mit `ref/`. Ich habe sie in Teilen gerechnet (T3 bei u = 1 in acht, bei u = 2 in sechzehn Teilen, T4 bei u = 2 in vier Teilen). Den Gesamtlauf mit `FULL=1` habe ich nicht am Stück ausgeführt.

Die SHA-256-Werte der Referenzen stehen in der README des Ordners. Der Prüfer vergleicht seine Ausgabe selbst mit `ref/`.

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Anfang), Ende von `STATUS.md` und `LOG.md`, der Auftrag, `versuche/V-OH6NB-h6-nichtbinaer.md`, `versuche/V-OH6R-h6-rest-nichtbinaer.md`, ONB, OHR, H6, A, OGH5 (Anfang), SAT §1, UNG §1 und §2, `chatgpt-14-3-h4-rest.md` §2, die Stelle zu Kernrelationen in `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`. Programme: `opus-14-3-h6-rest/src/gen.py`, `chatgpt-14-3-h6/arith.py`, die Programme von ONB.
- Nicht gelesen: `antigravity-saettigungsstarre.md`, dessen Gegenlesung und `chatgpt-14-3-h4-gruppencode.md`.
- Kein Fremdmodell, keine Subagenten, nichts ins Projektgedächtnis. Eingeblendet wurde mir nichts dergleichen.
- Neu geschrieben: `budget.py` (Zeilenlogik nach `gen.py`), `uc23.py`, `t3.py`, `t4.py`, `rel2.py`, `agg.py`, `t1.py`. Unverändert übernommen: `sol.py`, `masks.py`, `kmc.py`, `uc1.py` aus ONB.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit: jeder einzelne Lauf unter 30 Minuten, zusammen etwa neun Kernstunden auf vier Kernen. Ein Lauf von `t1.py 2` am Stück wurde nach 30 Minuten abgebrochen. Er ist durch T4 (n ≥ 2) und eine eigene Zählung der Auswahlen (n = 1, §6.2) ersetzt und nicht Teil der Referenzen.
