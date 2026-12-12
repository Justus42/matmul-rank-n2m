> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 18:00
> - Batch: Auftrag claude:msgbatch_011jdDUaKJzDHkyo5hLk2oYJ, abgegeben 12.12.2026, 17:43, fertig 12.12.2026, 17:57
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 77.164 · Ausgabe 127.657 (davon Denken 118.787)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,86 US-$ (Eingabe 77.164 × 4 $/M, Ausgabe inkl. Denken 127.657 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Woher die eine Q-Relation kommt: Teilkern-Monotonie von x, Schnittbudget, Kollaps- und Keimlemma

## 0. Ergebnis in Kürze

- **Die Frage „erzwungen für ℓ ≤ 13?" beantworte ich nicht.** Ich liefere den Mechanismus der Relation in den beiden prüfbaren Fällen und vier Lemmata, die ihn zu exakten Bedingungen machen. Ein Hindernis für die ganze Klasse habe ich nicht.
- **hergeleitet:** x ist monoton unter Teilkernen: x(Ω′) ≤ x(Ω). Ein Block braucht also x(Ω′) = 0 für jede Teilmenge. (H) ist nur der Zählschatten davon und sieht zusammenfallende Gleichungen nicht.
- **hergeleitet:** In 𝔐 hat jeder Schnitt T ⊂ Ω ein Budget b(T) = 2(ρ(T) − |T|) − 3·rk(T). (H) heißt b(T) ≥ 0. Ein Block verlangt mehr: Der Teilkern Ω∖T hat genau b(T) Schlupfformen.
- **hergeleitet:** Kollapslemma. Ein Doppeltripel oder ein Termpaar mit zwei gemeinsamen Punkten erzeugt nach dem Schnitt lokale Schlupfformen. Übersteigen sie das Budget, ist x ≥ 1.
- **hergeleitet:** Keimlemma. Ein reiner Ein-Gewichts-Teilkern mit Budget 1 hat mindestens 8 Terme, bei 8 Termen auf 3 + 3 + 3 Punkten.
- **gerechnet (Hand):** Im ℓ = 12-Kern ist die Q-Relation die eindeutige Nichtfächer-Relation des Teilkerns {1, 2, 3, 4, 6}. Das ist der Träger der zweiten Gewichtszeile. Ich erhalte (6, 1, 6, 6, 5), das ist bis auf den Faktor 3 die gemeldete Relation (4, 3, 4, 4, 1). Ursache ist das Doppeltripel der Terme 3 und 6.
- **gerechnet (Hand):** Der ℓ = 14-Kern erfüllt alle neuen Bedingungen, zwei davon mit Gleichheit.
- **hergeleitet aus dem gemeldeten Profil:** Für die drei F₂-Orbits (Klassen 6, 4, 4, vier Doppeltripel) erzwingt das Kollapslemma x ≥ 1.
- **vermutet:** Die Stichprobe bei ℓ = 13 und 12 hat vor allem Kerne mit einer dominanten Richtung gezogen. Dann wäre „immer x = 1" ein Befund über die Bauart und kein Hinweis auf ein Hindernis. Test T6 entscheidet das.

Die Terme zähle ich wie in den JSON-Dateien ab 0.

## 1. x ist monoton

**hergeleitet** — Rel sei der Raum der Relationen zwischen den 4ℓ Erzeugern, Fan der Raum der D Fächerrelationen, x = dim Rel − D. Für Ω′ ⊂ Ω ist der Teilkern gegeben durch N′_c = {n ∈ N_c : Träger in Ω′}.

**Satz A.** x(Ω′) ≤ x(Ω).

- Wegen N′ ⊂ N ist jede Relation des Teilkerns eine Relation des ganzen Kerns.
- Eine Fächerkombination hat genau dann Träger in Ω′, wenn jedes n_c ihn hat. Also ist Fan ∩ K^{4ℓ′} = Fan′.
- Damit liegt Rel′/Fan′ injektiv in Rel/Fan. ∎

Mit s = Zahl der Schlupfformen und σ_f = 2ℓ − 2D + 3e gilt x = s − σ_f. Ein Block verlangt also **s(Ω′) = σ_f(Ω′) für jedes Ω′**. (H) ist nur σ_f(Ω′) ≥ 0.

**Flexform.** Rel/Fan ist der Raum der Familien Y_c ∈ N_c ⊗ K³/x_c, für die η_t(y_{t,c}) an den drei Ecken von t gleich ist, modulo M ⊗ K³.

- In 𝔐 ist Y_c eine Abbildung B_c: V_c → K³/x_c mit y_{t,c} = B_c·a_t.
- Der Q-Koeffizient der Relation am Term t ist der h-Koeffizient von y_{t,1} − y_{t,3} plus der g-Koeffizient von y_{t,3} − y_{t,2}.
- Lesart bei einem Gewicht: Durch jeden farbigen Punkt geht eine Raumgerade, und längs jedes Terms sind die drei Geraden komplanar. Trivial sind die Kegel. x zählt die übrigen Hebungen.

## 2. Schnittbudget und Kollaps in 𝔐

**hergeleitet** — Für T ⊂ Ω sei V_c^T der Spann der Spalten a_t mit t ∈ T ∩ Ω_c, und ρ(T) = Σ_c dim V_c^T.

**Satz B.** D(Ω∖T) = D − ρ(T), e(Ω∖T) = e − rk(T), und

σ_f(Ω∖T) = b(T) := 2(ρ(T) − |T|) − 3·rk(T).

- (H) ist gleichwertig mit b(T) ≥ 0 für alle T. Es gilt b(∅) = b(Ω) = 0.
- Ein Block hat s(Ω∖T) = b(T) für alle T.
- Grund: Ein Fächer β∘a an c hat Träger außerhalb T genau dann, wenn β auf V_c^T verschwindet.

**Satz C (Kollapslemma).** Sei T gegeben.

- **Tripel.** τ trage außerhalb T Terme mit unabhängigen Spalten, Spann W. Dann hat Ω∖T auf diesen Termen so viele Schlupfformen, wie es Familien (w_c)_{c∈τ} mit w_c ∈ W ∩ V_c^T und Summe null gibt.
- **Paar.** Für Punkte c, d verschiedener Farbe mit Γ = Γ_cd∖T ist der Verlust dim(W_Γ ∩ V_c^T ∩ V_d^T). Für T = ∅ ist das das Paarlemma.
- Verluste auf termdisjunkten Tripeln und Paaren addieren sich. Ihre Summe darf b(T) nicht übersteigen.
- Grund: Setze Σ_t λ_{t,c}·a_t = w_c. Die Punktbedingung in Ω∖T lautet β(w_c) = 0 für alle β, die V_c^T töten.

## 3. Der Fall e = 2: Richtungen

**hergeleitet** — Jeder Term hat eine Richtung [a_t] ∈ P¹. Sei k_α die Größe der Klasse α, p_α die Zahl der farbigen Punkte, die α tragen, und S_α das Komplement der Klasse. S_α ist ein Ein-Gewichts-Teilkern mit Budget b_α = 2(p_α − k_α) − 3.

- (H) gibt p_α ≥ k_α + 2. Das ist Antigravitys Bedingung p_w ≥ k_w + 2.
- **Es gibt mindestens drei Richtungen.** Bei zwei wäre p_a + p_b = D = ℓ + 3 < ℓ + 4.
- Mit n Richtungen und E = Σ über Rang-2-Punkte von (Richtungszahl − 2) gilt Σ_α b_α = 2E + 6 − 3n.
- **Kollaps für T = Klasse α:**
  - Ein Doppeltripel ohne α, an dem j Punkte α tragen, kostet max(0, j − 1).
  - Zwei Terme ohne α mit zwei gemeinsamen Punkten, die beide α tragen, kosten 1.
- **Klassenlemma.** Zwei Terme einer Klasse teilen höchstens einen Punkt. Daraus folgt p_min(k) = 3, 5, 6, 6, 8, 8, 9, 10 für k = 1, …, 8. Straff (p = k + 2) sind nur k = 1, 4, 6, 7, 8.
- Für je zwei Richtungen ist σ_f(S_α ∩ S_β) = b_α + b_β. Das ist Satz 8 des früheren Laufs in dieser Sprache.

**Satz D (Keimlemma).** Ein Ein-Gewichts-Teilkern heiße rein, wenn jeder seiner Punkte genau einen Fächer trägt. Ein reiner Teilkern mit Budget 1 und x = 0 hat mindestens 8 Terme. Bei 8 Termen liegen sie auf 3 + 3 + 3 Punkten.

*Beweis.* Er hat ℓ′ Terme auf ℓ′ + 1 Punkten. Jeder Punkt hat Grad ≥ 2 und zwei verschiedene Geraden. Jedes Termpaar mit zwei gemeinsamen Punkten gibt eine eigene Schlupfform. Erlaubt ist höchstens ein solches Paar und kein Doppeltripel.

- ℓ′ ≤ 4: Die Punktzahlen (2, 2, 1) erzwingen eine Farbe mit einem Punkt auf allen Termen. Dann hat ein Grad-2-Punkt nur eine Gerade.
- ℓ′ = 5, Punkte (2, 2, 2): Ein Grad-3-Punkt trägt drei der vier Kombinationen der beiden anderen Farben. Das sind zwei Paare.
- ℓ′ = 6: (3, 3, 1) scheitert wie oben. Bei (3, 2, 2) hat jeder der drei Grad-2-Punkte Diagonal- oder Gegendiagonaltyp. Zwei vom selben Typ geben zwei Paare.
- ℓ′ = 7, Punkte (3, 3, 2): Die Grad-3-Zeile enthält ein Paar mit gleichem dritten Punkt, die Grad-3-Spalte ebenso. Wäre es dasselbe Paar, wären die Tripel gleich.
- ℓ′ = 8: (4, 4, 1) und (4, 3, 2) scheitern auf dieselbe Art. Es bleibt (3, 3, 3). ∎

**Folge.** Ist α straff und tragen alle Rang-2-Punkte α, so ist k_α ≤ ℓ − 8. Bei ℓ = 13 wäre k_α ≤ 5, und k = 5 ist nie straff. Es bleiben k_α ∈ {1, 4}. Bei ℓ = 14 ist k_α = 6 erlaubt.

## 4. Prüfung an den beiden Kernen

### 4.1 ℓ = 12, GF(7), x = 1

**gerechnet (Hand)** — Farbe 1 hat die Punkte a₅ = (1,5,0), a₆ = (1,6,0), a₃ = (1,3,0) und P = (1,1,5). Farbe 2 hat b₄, b₁, b₂ = (0,1,β), Farbe 3 hat c₁, c₄, c₂ = (1,0,γ). Das ist ein Dreiecksnetz der Ordnung 3 mit einem Zusatzpunkt P.

| Richtung | Terme | k | p | Budget | lokaler Verlust |
|---|---|---:|---:|---:|---:|
| (1,0) | 0, 5, 7, 8, 9, 10, 11 | 7 | 9 | 1 | **2** |
| (0,1) | 1, 2, 4 | 3 | 6 | 3 | 2 |
| (1,6) | 3 | 1 | 3 | 1 | 0 |
| (1,5) | 6 | 1 | 3 | 1 | 0 |

- Die Terme 3 und 6 liegen auf demselben Tripel (a₆, b₄, c₄). Alle drei Punkte tragen die Richtung (1,0). Im Komplement S kollabiert das Paar und gibt zwei Schlupfformen bei Budget 1. Also ist x(S) ≥ 1.
- Das Keimlemma sagt dasselbe: S = {1, 2, 3, 4, 6} ist rein und hat 5 Terme.
- **Die Relation selbst.** Mit μ = (1, 1, 6, 1, 5) auf S ist ein nichttrivialer Flex:
  - z = 0 an a₆, b₄, c₁,
  - z = a₆ an b₁ und c₄,
  - z = (0,6,3) an P.
- Die Gleichheit der η-Werte habe ich an allen vier Geraden geprüft: η₁ = (3,6,1), η₂ = (6,3,1), η₃ = (3,3,1), η₄ = (6,6,1).
- Die Q-Koeffizienten nach §1 sind (6, 1, 6, 6, 5) an den Termen 1, 2, 3, 4, 6. Mal 3 ist das (4, 3, 4, 4, 1). **Das ist die gemeldete Relation (0,4,3,4,4,0,1,0,0,0,0,0).**
- Hier bilden die fünf Trägerterme für sich einen abhängigen Teilkern. Der Vorbehalt aus ChatGPTs §6 fällt in diesem Fall weg.

### 4.2 ℓ = 14, GF(7), x = 0

**gerechnet (Hand)** — Punkte: A = (1,0,0), B = (1,0,3), C = (0,0,1); Y₀ = (1,3,1), Y₁ = (1,1,1), Y₂ = (1,1,3), Y₃ = (0,1,0); Z₀ = (0,1,5), Z₁ = (1,3,3), Z₂ = (1,1,0). Doppeltripel sind 0/12, 3/13 und 5/11.

| Richtung | Terme | k | p | Budget | lokaler Verlust |
|---|---|---:|---:|---:|---:|
| (1,1) | 0, 13 | 2 | 5 | 3 | 0 |
| (1,2) | 1, 3, 4, 5, 8, 12 | 6 | 8 | 1 | 1 |
| (1,3) | 6, 7, 10, 11 | 4 | 8 | 5 | 5 |
| (1,5) | 2, 9 | 2 | 5 | 3 | 2 |

- Kein Budget ist überschritten. Die Summe 12 stimmt mit 2E + 6 − 3n überein (E = 9, n = 4).
- Die straffe Richtung (1,2) liegt auf jedem der drei Doppeltripel. Ihr Komplement enthält deshalb kein Doppeltripel.
- Dieses Komplement ist ein reiner Keim mit 8 Termen auf (A, B, C | Y₀, Y₃, Y₂ | Z₀, Z₁, Z₂). Es enthält genau ein Paar mit zwei gemeinsamen Punkten: die Terme 2 und 10 über B und Z₁. Das ist die Gleichheitslage im Keimlemma.
- **Vorhersage:** Die einzige Schlupfform von S₍₁,₂₎ lebt auf den Termen 2 und 10 an den Ecken B und Z₁. Die fünf Schlupfformen von S₍₁,₃₎ leben auf {0, 12}, {3, 13} und {4, 9}.

## 5. Zwei Folgerungen ohne Rechner

**hergeleitet aus dem gemeldeten Profil** — F₂, ℓ = 14. Die Klassen haben 6, 4, 4 Terme. Die beiden Viererklassen b, c liegen gemeinsam auf vier Doppeltripeln.

- (B1) verlangt an jedem Rang-2-Punkt zwei bc-Tripel auf verschiedenen Geraden. Also gibt es höchstens 6 Rang-2-Punkte.
- p_b ≥ 6 erzwingt genau 6. Jeder liegt auf genau zwei bc-Tripeln. Es bleiben 5 Rang-1-Punkte, alle mit Richtung a.
- Tragen E der sechs Punkte die Richtung a, so ist der Kollapsverlust in S_a mindestens 2E − 4. Das Budget ist 2E − 5.
- Also ist x ≥ 1 für jedes E. Die Relation liegt in den acht Termen der Doppeltripel.

**hergeleitet** — Neun Netzpunkte. Auf den neun Punkten und neun Tripeln eines Netzes der Ordnung 3 gibt es in 𝔐 mit e = 2 keinen Block bei ℓ = 13 und keinen bei ℓ = 12.

- ℓ = 13: Es gibt zwei Rang-1-Punkte. Doppeltripel meiden sie. Das lässt nur vier Doppeltripel zu, und die Rang-1-Punkte haben verschiedene Farben.
- Die fünf einfachen Tripel haben eine gemeinsame Richtung α, die alle neun Punkte tragen. Also ist k_α ≤ 7.
- Mindestens 9 − k_α Doppeltripel enthalten α nicht und kollabieren ganz. Der Verlust ist mindestens 2(9 − k_α), das Budget 2(9 − k_α) − 3.
- ℓ = 12 geht genauso, mit drei Rang-1-Punkten.

## 6. Antwort auf die drei Fragen

**Zu 1 (Hindernis).**

- **hergeleitet:** In den geprüften Fällen ist die Relation erzwungen, aber durch die Bauart: eine dominante straffe Richtung, deren Komplement ein Doppeltripel enthält oder weniger als 8 Terme hat.
- **vermutet:** Dasselbe gilt für den Großteil der rund 3000 Blöcke. Die Suche vereinigt Richtungen an Rang-1-Punkten und zieht in Lauf C „oft eine häufige gemeinsame Richtung".
- **offen:** Eine Schranke ℓ ≥ 14 für 𝔐 bei e = 2. Die Lemmata schließen sie nicht ein.
- **vermutet, schwach gestützt:** Bei ℓ = 14 braucht ein Block mindestens vier Richtungen. Über F₂ gibt es nur drei. Das würde den SAT-Befund ohne Fano-Geometrie erklären und zur Grenze „jeder Körper ≠ F₂" passen. Hergeleitet habe ich nur n ≥ 3.

**Zu 2 (Konstruktion).** Ein Block bei ℓ = 13 oder 12 muss in 𝔐 Folgendes erfüllen:

- Jede Richtung hat p_α ≥ p_min(k_α).
- Jede straffe Richtung, die alle Rang-2-Punkte trägt, hat höchstens ℓ − 8 Terme. Bei ℓ = 13 und 12 sind das 1 oder 4 Terme. Die Klassen 6 und 7 der Stichprobe sind dann ausgeschlossen.
- Jedes Doppeltripel enthält jede straffe Richtung, die an zwei oder drei seiner Punkte vorkommt. Bei Budget 1 ist genau ein einfacher Verlust frei.
- Der Block braucht mindestens zehn Punkte, wenn die Tripel aus einem Netz der Ordnung 3 stammen.
- Für alle Schnitte T gilt s(Ω∖T) = b(T).

Der 64er erfüllt das mit zwei Gleichheiten. Für ℓ = 13 habe ich kein Muster gefunden, das alles erfüllt. Ausgeschlossen habe ich es auch nicht.

**Zu 3 (e ≥ 4).**

- **hergeleitet:** Die Sätze A bis C gelten für jedes e. Satz D gilt für jeden reinen Ein-Gewichts-Teilkern, also für den Träger jedes Gewichts β mit Budget 1. Das Klassenlemma gilt für parallele Spalten. Das Hindernis hat dort dieselbe Form.
- **hergeleitet:** Neu bei e = 4 sind Schnitte vom Rang 2 und 3. Die Teilkerne Ω∖T haben dann zwei oder drei Gewichte, positives Budget und liegen nicht in 𝔐 (N′_c ⊋ M′|_c). Diese Zwischenstufe gibt es bei e = 2 nicht.
- **Einordnung:** ℓ/e ist 7 beim 64er, 6,75 bei (4, 27) und 6,5 bei (4, 26) wie bei (2, 13). Ein Schwellenwert zwischen 6,5 und 7 wäre bei e = 2 unsichtbar. (4, 27) ist deshalb das Ziel mit der besten Aussicht. (4, 26) ist so schwer wie (2, 13).
- **offen:** Ob (4, 27) erreichbar ist.

## 7. Endliche Tests für ChatGPT

- **T6, Kreise. Zuerst.** Für alle gespeicherten x = 1-Zeugen (329 + 26, die drei F₂-Orbits, die Zeugen des ersten Laufs):
  - je Richtung k, p, Budget, lokalen Verlust und x(S_α) ausgeben;
  - einen minimalen Teilkern mit x = 1 durch Streichen einzelner Terme bestimmen (nach Satz A exakt);
  - mit dem Q-Träger vergleichen.
  - Erwartung: Der Kreis enthält den Q-Träger. Beim ℓ = 12-Kern über GF(7) ist er {1, 2, 3, 4, 6}. Bei F₂ liegt er in den acht Doppeltripel-Termen.
  - Zählen, wie viele Zeugen alle Richtungsbudgets einhalten und trotzdem x = 1 haben. Das wäre ein zweiter Mechanismus.
- **T7, Vorhersagen am 64er.** Schlupfformen von S₍₁,₂₎ und S₍₁,₃₎ ausgeben und mit §4.2 vergleichen. Die Budgettabelle für alle zwölf 64er-Kerne erstellen.
- **T8, Suche mit Filter.** ℓ = 13 und 12 neu ziehen, mit p_min, Kollapsbudget und k_α ≤ ℓ − 8 als Vorfilter. Ausgeben, wie viele Kandidaten die Filter bestehen. Bestehen keine, war die alte Stichprobe einseitig.
- **T9, drei Richtungen.** Bei ℓ = 14 über GF(3), GF(4), GF(7) nur drei Richtungen zulassen. Erwartung: kein Block. Dazu die Richtungszahl aller gespeicherten 64er-Kerne ausgeben.
- **T10, e = 4.** Am 133er und 128er für alle von Spalten aufgespannten Flächen T (Rang 1, 2, 3) b(T) und s(Ω∖T) ausgeben. Erwartung: Gleichheit. Reine Gewichte mit Budget 1 haben Träger ≥ 8 auf 3 + 3 + 3 Punkten.

## 8. Lücken

- Alle Herleitungen sind Handarbeit. Gerechnet habe ich nur an den zwei beigelegten Kernen.
- Die F₂-Folgerung benutzt das gemeldete Profil. Die Zeugen selbst lagen mir nicht vor.
- Das Keimlemma gilt nur für reine Teilkerne mit Budget 1. Für Budget ≥ 3 und für Punkte mit zwei Fächern fehlt eine Schranke.
- Ob in jedem Block eine straffe, überall getragene Richtung vorkommt, weiß ich nicht. Ohne das folgt aus Satz D keine Schranke für ℓ.
- Die Vermutung zu den vier Richtungen ist nur durch den SAT-Befund und die Körpergrenze gestützt.
- Die Additivität der lokalen Verluste habe ich nur für termdisjunkte Träger begründet.
- Außerhalb von 𝔐 gilt nur Satz A. Die Neuheit habe ich nicht recherchiert.

**Steigung:** unverändert, 64/13 für jeden Körper ≠ F₂ (übernommen).
