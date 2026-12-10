Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-sieben-zwei-defekte.md` (A₉, u_Ω = 7, dim D = 1, ρ = 3, Charakteristik 2, Tripel (7, 3, 0))

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (kurz SZD). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-sieben-zwei-defekte.md`. Kürzel wie in SZD (Pfade relativ zu `erkundung/char2-allgemein/`): LR = `claude/chatgpt-a9-lambda-rho3.md`, OL = `claude/opus-gegenlesung-a9-lambda-rho3.md`, RE = `claude/chatgpt-a9-rho3-ersatz.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`. SZ und AS habe ich nicht gelesen. Wo SZD sie benutzt, sage ich das.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. §1.1: W_H = ker π_{n_H}, Bild von A_{n_H}, Rang d_H, Zuordnung Blockpunkt → Λ-Gerade, Unabhängigkeit, SD2 | trägt | Ergänzen: V∞ ∩ X_{außerhalb H} = ⟨k, w_L : L ∉ D_H⟩. Also ist W_H = W_H⁰ ⊕ F·A_{n_H}^{−1}k, und das erklärt 8 = 7 + 1. Die injektive Zuordnung braucht zwei Eingänge: Auf H liegen nur Einerblöcke (DQ-Tabelle, ρ = 3), und es gibt keine Ausnahmegerade (e = 0). Für SD2 zweiter Sorte braucht man die Schnittformel aus OL §3. |
| 2. §1.2: dim J = 2, SD3, Koordinatenfunktionale, Kerne für p_H = 5, 6, 7 | trägt | Keine Korrektur. Explizite Kernzeilen bei p = 6 in §2 unten. Die Lagrange-Formel bei p = 7 stimmt mit dem Faktor a_L. Ohne a_L ist sie falsch (Gegenprobe). Ergänzen: Der Projektionskern auf W_H⁰ ist genau W_H⁰ ∩ U_H, weil U_H = Γ²(ker n_H)⊗Fν_H in V liegt. |
| 3. §1.3: SD4 (auch an gemeinsamen Schnittblöcken), SD5, zweimal p = 7, p = 6 mit p = 7, dreimal p = 6 | trägt | Ergänzen: SD4 ist eine Aussage über die Einheitsrelation c^H allein. Sie verbietet nur Markierungen von L auf (H′ ∪ H″) ∖ H. Den Schnittblock H ∩ H′ lässt sie zu. Im Quadrikschluss liegen auch n_H und n_{H′} unter den zehn Normalen. Das macht acht Normalen auf einer nichtnulligen Quadrik, und kubische Unisolvenz erlaubt höchstens sieben. |
| 4. §1.4: \|S\| = 4, 3, 2 und SD6 | trägt | Keine Korrektur. Zwei Ungleichheiten muss man ausdrücklich nennen: die beiden Doppelpunkte eines Fünfertyps sind verschieden, und deshalb sind die beiden Markierungspunkte im Fall \|S\| = 3 verschieden. Reichweite: Der Ausschluss leerer Defektgeraden gilt hier nur im Tripel (7, 3, 0). |
| 5. §2: SD7, SD8, kleinster offener Kostentyp, fehlender Satz | trägt; der fehlende Satz ist richtig verortet, aber zu eng gefasst | SD8 braucht einen Satz, den SZD nur mit „explizite Lifts“ andeutet: π₀Φ_L(x, y) = (x + y)·λ_L(y a_L + b_L)⊗ν_L für jede Ω-Gerade. Das ist eine Charakteristik-2-Identität. Daraus folgt Φ_L(α, α) ∈ V∞. ψ̃_L wird in SZD nicht definiert. Es ist der kubische Faktor in Φ_L(x, x) = ψ̃_L(x)·w_L mit ψ̃_L ∝ ∏(x + τ_{L,P}). Der fehlende Satz sollte lauten: „Typ SD6 hat im Tripel (7, 3, 0) keine Realisierung.“ Ob der Widerspruch auf K entsteht, ist eine Vermutung über den Ort und gehört nicht in den Satz. |
| Rechenblock | keine Abweichung | SD2, SD3 und die Kerne für p = 5, 6, 7, die Lagrange-Formel, der reine Paarvektor aus SD7, die duale Quadrik, die Schranke für acht Punkte auf einer Konik und die π₀-Identität für SD8. Über GF(4), GF(8) und GF(16), mit fünf Gegenproben (Anhang). |

**hergeleitet (Prosa)** — Gesamturteil: In SZD habe ich keinen Schlussfehler gefunden. Die Reduktion von (7, 3, 0) auf den Typ SD6 trägt im übernommenen Rahmen (SC/FE, FL, EI, DQ C7 bis C13, LR10, RE1 bis RE3). Dazu gehört der Ausschluss jeder leeren Defektgeraden in diesem Tripel. An drei Stellen ist SZD knapper als nötig, und ich ergänze sie: der Zusatzvektor A^{−1}k in W_H, die Reichweite von SD4 und die π₀-Identität hinter SD8. Die Lagrange-Formel stimmt einschließlich ihrer Skalare. §2 ist richtig als Reduktion mit offenem Rest gekennzeichnet. SD7 und SD8 tragen. Den fehlenden Satz würde ich als Nichtexistenzsatz für den Typ SD6 formulieren, ohne die Festlegung „auf K“.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `976530bd28bada9e374092db65321124f5204f4f`. Gelesen: `CLAUDE.md`, der Auftrag, SZD ganz (Blob `d13a057f`), LR ganz (Blob `dd41799f`), OL Übersicht und §§3–6 und der Kopf des Anhangs (Blob `e2528595`), RE §§0–3 (Blob `9ce2f048`), DQ §§2–5 (Blob `d4f2451e`). Von OL habe ich wegen des Zusammenhangs auch die Kopfzeilen und §§0–2 gesehen. Von RE habe ich auch §0 gelesen, wegen der Bezeichnungen. Nicht geöffnet: SZ, AS, FP, G, gesperrte Dateien, `pruefvermerke/`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben. Die Eingänge, die SZD aus SZ übernimmt (SZ2, Notation), und aus AS (|K| ≥ 6) habe ich nicht an der Quelle nachgelesen.

**hergeleitet (Prosa)** — Kein Subagent, kein Fremdmodell. Ein Rechenblock, Laufzeit unter drei Sekunden. Außer `CLAUDE.md` und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, insbesondere kein Projektgedächtnis und kein Prüfvermerk.

## 1. Kontrollpunkt 1: §1.1

**hergeleitet (Prosa)** — W_H = ker(π_{n_H}|_V). Liegt v ∈ V im Kern, so liegt der erste Faktor in ker n_H, wegen der Symmetrie auch der zweite. Also gilt v ∈ (ker n_H ⊗ ker n_H ⊗ F³) ∩ (Γ²F³ ⊗ F³) = Γ²(ker n_H) ⊗ F³. Die Umkehrung ist klar. dim W_H = 8 nach OL §4.

**hergeleitet (Prosa)** — Bild und Kern von A_{n_H} auf W_H. Für v ∈ W_H gilt π₀A_n v = π_n v = 0, also A_n v ∈ V∞. A_n tötet X_H, also liegt A_n v in X_{P∉H}. Surjektiv auf V∞ ∩ X_{P∉H}: Zu y in diesem Schnitt setzt man v = Σ_{P∉H} n(P)^{−1} y_P. Dann ist v ∈ V, und π_n v = π₀y = 0. Der Kern ist X_H, denn n_H(P) ≠ 0 außerhalb H. Also 8 = d_H + dim(V∞ ∩ X_{P∉H}). Weil V∞ ∩ X_{P∉H} der Kern der Blockprojektion V∞ → X_H ist, hat diese Projektion Rang d_H, ist also surjektiv. SZD hat das richtig.

**hergeleitet (Prosa)** — Ergänzung, die SZD nicht ausspricht: k liegt in V∞ ∩ X_{P∉H}, denn K ∩ H = ∅. Mit dem nächsten Absatz folgt V∞ ∩ X_{P∉H} = ⟨k⟩ ⊕ ⟨w_L : L ∉ D_H⟩, Dimension 1 + (7 − d_H). Folglich W_H = W_H⁰ ⊕ F·A_{n_H}^{−1}k. Das erklärt, warum W_H⁰ in dem achtdimensionalen W_H genau Kodimension eins hat. U_H schneidet W_H⁰ in Dimension zwei, und die dritte Richtung von U_H geht auf k.

**hergeleitet (Prosa)** — Zuordnung Blockpunkt → Λ-Gerade. Dafür braucht man zwei Eingänge. (a) Auf einer defekten Geraden liegen bei ρ = 3 nur Einerblöcke. Das folgt aus der DQ-Tabelle (m_L = 0), denn nach (C9) ist ein Zweierblock immer markiert. (b) Im Tripel (7, 3, 0) gibt es keine Ausnahmegerade, und defekte Geraden sind unmarkiert. Also stammt jede Markierung eines Blocks auf H von einer Λ-Geraden. Ein Einerblock trägt höchstens eine Markierung. **Charakteristik 2:** Verschiedene Normalen haben nicht proportionale Quadrate, auch über nicht perfekten Körpern (OL §1). Jedes w_L hat genau an seinen drei Markierungen nichtnullige Komponenten (FL/EI). Weil die Projektion auf X_H surjektiv ist und k dort verschwindet, hat jeder Blockpunkt P ∈ H ein w_L mit (w_L)_P ≠ 0. Also ist er von genau einer Λ-Geraden markiert. Eine Λ-Gerade trifft H nur einmal, also ist die Zuordnung injektiv und |D_H| = d_H.

**hergeleitet (Prosa)** — Unabhängigkeit der sieben u_{H,L}. Für L ∉ D_H meidet w_L die Gerade H, also ist A^{−1}w_L definiert. Es gilt π_{n_H}(A^{−1}w_L) = π₀w_L = 0, also liegt der Vektor in W_H. Angenommen Σβ_L u_{H,L} = 0. Anwenden von A_n gibt Σ_{L∉D_H} β_L w_L = 0. Daraus folgt β_L = 0 für L ∉ D_H, und dann auch für die Basisvektoren von X_H. SZD hat das richtig.

**hergeleitet (Prosa)** — SD2. Erste Sorte: (w_L)_P ist ein nichtnulliges Vielfaches von P²⊗ν_L mit P = L ∩ H. Zweite Sorte: A^{−1} wirkt auf jedem Markierungsblock von L als Skalar. Also bleibt u_{H,L} in U_L = Γ²(ker n_L)⊗Fν_L und liegt zugleich in Γ²(ker n_H)⊗F³. Mit der Schnittformel Γ²(ker n_L) ∩ Γ²(ker n_H) = F·Q² (OL §3, fehlender Satz zu LR6) folgt u_{H,L} ∈ F^×Q_{H,L}²⊗ν_L. Dass die Markierungen nicht in K liegen müssen, stört nicht: LR4 bis LR6 brauchen nur, dass die Markierungen H meiden. Höchstens zwei u an einem Punkt: Q²⊗(Q^[2])^⊥ hat Dimension zwei, und **Charakteristik 2:** ν_L annihiliert Q^[2], weil ⟨ν_L, Q^[2]⟩ = n_L(Q)² = 0. **Urteil:** trägt.

## 2. Kontrollpunkt 2: §1.2

**hergeleitet (Prosa)** — dim J = 2. D⁺ + W ⊆ V∞, und D⁺ + W enthält k und W, ist also ganz V∞. Damit dim J = 3 + 7 − 8 = 2. S ∩ D_H = ∅: Ein Element von J ⊆ X_K verschwindet auf H. Am Blockpunkt P ∈ H trägt nur das markierende w_L bei, und dessen Komponente ist nicht null. Also ist sein Koeffizient null.

**hergeleitet (Prosa)** — SD3. A_{n_H} ist auf U_H injektiv, denn U_H ∩ X_H = 0 nach (C13) mit ρ = 3. Sein Bild ist D⁺. Hinrichtung: Zu j = Σ_{L∉D_H} c_L w_L ∈ J und seinem Urbild u ∈ U_H setze u′ = Σ c_L u_{H,L} ∈ W_H⁰. Dann gilt A_n(u − u′) = 0, also u − u′ ∈ X_H ⊆ W_H⁰. Rückrichtung: A_n(U_H ∩ W_H⁰) ⊆ D⁺ ∩ ⟨w_L : L ∉ D_H⟩ ⊆ J. Damit U_H ∩ W_H⁰ ≅ J. Ergänzung zur Kernbeschreibung: U_H = Γ²(ker n_H)⊗Fν_H liegt in V, denn tr(Q²⊗ν_H) = n_H(Q)² = 0 (**Charakteristik 2**, Frobenius). Deshalb ist der Kern der Projektion des letzten Faktors modulo Fν_H auf W_H⁰ genau U_H ∩ W_H⁰. Diese Projektion bildet W_H in einen fünfdimensionalen Raum ab (8 − 3). Die Spalten sind die Quartikrichtungen an den p_H Punkten (DQ C10). Sie sind unabhängig, solange es höchstens fünf verschiedene Punkte sind. Der Rang ist 7 − 2 = 5, also p_H ≥ 5. Weil an jedem Punkt höchstens zwei u liegen, gilt p_H ∈ {5, 6, 7}.

**hergeleitet (Prosa)** — Lesart der Koordinaten. Für ein Kernelement u = Σβ_L u_{H,L} gilt A_n u = Σ_{L∉D_H} β_L w_L. Für L ∉ D_H ist β_L also die J-Koordinate. Für L ∈ D_H ist β_L der Koeffizient von u im Block L ∩ H, denn nur die erste Sorte hat dort eine Komponente. SZD hat das richtig, und die Unterscheidung wird in §1.3 und §1.4 tatsächlich gebraucht.

**hergeleitet (Prosa)** — Kerne. Schreibe e_Q für die Quartikrichtung am Punkt Q und proj(u_{H,L}) = c_L e_{Q_L} mit c_L ≠ 0.
- p = 5: Die fünf e_Q sind unabhängig. Kern: β = 0 an den drei einfachen Punkten, und an jedem Doppelpunkt {a, b} gilt β_a c_a + β_b c_b = 0. Das sind zwei Paarrelationen und vier nichtnullige Koordinaten, proportional innerhalb eines Paares und unabhängig zwischen den Paaren.
- p = 6 (Doppelpunkt Q₀ mit {a, b}, einfache Punkte Q₁ bis Q₅): Es gibt genau eine Relation Σ_{i=0}^5 μ_i e_{Q_i} = 0, und alle μ_i ≠ 0, weil je fünf unabhängig sind. Kernbasis: v₁ mit β_a = c_b, β_b = c_a, sonst null; v₂ mit β_a = μ₀/c_a, β_{L_i} = μ_i/c_{L_i}, β_b = 0. Die Zeilen sind dann a ↦ (c_b, μ₀/c_a), b ↦ (c_a, 0) und L_i ↦ (0, μ_i/c_{L_i}). Alle sieben sind nicht null. Die fünf einfachen sind proportional zu (0, 1). a und b sind untereinander und von (0, 1) projektiv verschieden. So steht es auch in SZD.
- p = 7: Mit dem affinen Parameter t gilt proj(u_L) = a_L E·(1, t_L, …, t_L⁴) mit einem festen injektiven E. Für jedes g ∈ F[t]_{≤1} und f ∈ F[t]_{≤4} ist Σ_L g(t_L)f(t_L)/∏_{L′≠L}(t_L − t_{L′}) der Koeffizient von t⁶ im Lagrange-Interpolanten von gf auf sieben Knoten. Er ist null, weil deg gf ≤ 5. Also liegen die Spalten (g(t_L)/(a_L∏))_L im Kern. g = 1 und g = t geben zwei unabhängige Spalten. Der Kern hat Dimension zwei, also ist das eine Basis. **Charakteristik 2:** t_L − t_{L′} = t_L + t_{L′}. Die Zeilen sind ∝ (1, t_L), also eine projektive Koordinate auf H, und paarweise verschieden. Einen Parameter ohne Fernpunkt unter den sieben gibt es über GF(8) schon ohne Erweiterung (neun Punkte auf H). Über GF(4) hat H nur fünf Punkte, dort ist p_H = 5 erzwungen.

**Urteil:** trägt. Im Rechenblock gelten alle drei Kernmuster und die Lagrange-Formel. Lässt man a_L weg, ist das Ergebnis in keinem Fall ein Kernvektor (§6).

## 3. Kontrollpunkt 3: §1.3

**hergeleitet (Prosa)** — SD4. Sei L ∈ D_H, P = L ∩ H und β_L ≠ 0. Wäre z_{H,P} = 0, dann wären wegen Blocktreue auch (Tz_H)_P und (Nz_H)_P null. Dann verschwände die P-Komponente von ganz U_H = ⟨z_H, Tz_H, Nz_H⟩, insbesondere β_L(w_L)_P. Also z_{H,P} ≠ 0. RE1 für c^H am Block P (k_P = 0, und L ist die einzige Markierung) gibt c^H_L F_{L,P}(x) z_{L,P} = F_{H,P}(x) z_{H,P} ≠ 0. Also c^H_L ≠ 0. Ist P′ eine Markierung von L auf H′ ∖ H, dann liegt P′ nicht in K, nicht auf H, und ist ein Einerblock mit L als einziger Markierung. SD1 verlangt dort C_{P′}(c^H) = 0, die linke Seite ist aber c^H_L F_{L,P′} z_{L,P′} ≠ 0. Widerspruch.

**hergeleitet (Prosa)** — Reichweite von SD4, als Ergänzung. SD4 spricht nur über die Einheitsrelation c^H. Verboten sind nur Markierungen von L auf (H′ ∪ H″) ∖ H. Liegt P selbst auf H ∩ H′, ist das erlaubt, und L gehört dann zu D_H und zu D_{H′}. An Markierungen von L außerhalb K und außerhalb der Defektvereinigung sagt SD4 nichts, denn an einem Zweierblock können sich dort mehrere aktive Beiträge aufheben. In SZD wird SD4 nur in dieser Reichweite benutzt.

**hergeleitet (Prosa)** — SD5. Bei p_H ≥ 6 sind alle sieben β-Koordinaten nicht null. Für L ∉ D_H ist β_L die J-Koordinate, also L ∈ S. Wegen S ∩ D_H = ∅ folgt D_H = Λ ∖ S. Wenn zwei Geraden H, H′ diesen Typ haben, ist D_H = D_{H′}. Jedes L darin ist für H aktiv, also liegt seine Markierung auf H′ am Punkt L ∩ H, und das ist H ∩ H′. Dort sitzt ein Einerblock, also |D_H| ≤ 1 und |S| ≥ 6.

**hergeleitet (Prosa)** — Zweimal p = 7. Die J-Koordinatenfunktionale φ_L ∈ J* für L ∈ S hängen nicht von H ab. Über A_{n_H} ist der Kern von H mit J identifiziert. Nach §2 gilt [φ_L] = ψ_H(Q_{H,L}) mit einem projektiven Isomorphismus ψ_H: H → ℙ(J*), und ebenso für H′. Also bildet σ = ψ_{H′}^{−1}ψ_H jedes Q_{H,L} auf Q_{H′,L} ab, für mindestens sechs L. Setze q(n) = det[σ̂(n_H × n), n_{H′} × n], mit σ̂ linear und Koordinaten in ker n_{H′}. q ist eine quadratische Form in n. Sie verschwindet bei n_H, bei n_{H′} und bei den Normalen von S. q ist nicht das Nullpolynom: Sonst wären die beiden Rang-zwei-Abbildungen überall proportional, also proportional, und ihre Kerne Fn_H und Fn_{H′} wären gleich. SZD gibt dafür einen richtigen Beweis. n_H und n_{H′} gehören zu den zehn Normalen. Also liegen mindestens acht der zehn Normalen auf einer nichtnulligen Quadrik. Die Kubiken q·ℓ bilden einen dreidimensionalen Raum, der an diesen acht Punkten verschwindet. Bei unabhängigen Auswertungen hat dieser Raum aber nur Dimension 10 − 8 = 2. Widerspruch. Das Argument ist polynomial und gilt auch über dem algebraischen Abschluss.

**hergeleitet (Prosa)** — p = 6 mit p = 7: Nach SD5 ist |S| ≥ 6 und |D_H| ≤ 1. Mindestens vier der fünf einfachen Indizes des Sechsertyps liegen in S, und ihre φ sind dort proportional. Beim Siebenertyp sind alle φ auf S paarweise verschieden. Widerspruch. Dreimal p = 6: D_H = Λ ∖ S ist für alle drei gleich, mit höchstens einem Element. Die Proportionalitätsklassen der φ_L auf S hängen nur von J ab. Ist D_H = ∅, ist das Paar das Komplement der Fünferklasse. Ist D_H = {m} und m einfach, dann sind die Klassen auf S 4 + 1 + 1, und das Paar sind die beiden Einzelnen. Liegt m im Paar, dann sind die Klassen 5 + 1, und das Paar ist {Einzelner, m}. Welcher Fall vorliegt, hängt nur von J ab, ist also für alle drei H derselbe. Also ist das Paar {a, b} für alle drei gleich. L_a ∩ L_b liegt dann auf H₁, H₂ und H₃. Das wären fünf Ω-Geraden durch einen Punkt, gegen die Unisolvenz (DQ §2). **Urteil:** trägt.

## 4. Kontrollpunkt 4: §1.4

**hergeleitet (Prosa)** — Allgemeiner Teil. Ein Fünfertyp hat genau vier nichtnullige β. Wegen S ∩ D_H = ∅ und weil β_L = φ_L für L ∉ D_H, gilt S ⊆ {β ≠ 0}, also |S| ≤ 4. Mit SD5 hat höchstens eine Gerade p ≥ 6, also sind mindestens zwei Fünfertypen. Jedes Kernpaar trifft S: Läge ein Paar ganz in D_H, hätte die Abbildung Kern → J, β ↦ (β_L)_{L∉D_H}, Rang höchstens eins. Sie ist aber nach SD3 ein Isomorphismus auf einen zweidimensionalen Raum. Ein Paarglied außerhalb S hat β ≠ 0, liegt also in D_H. Die Einteilung von S in zwei Klassen ist durch J festgelegt.

**hergeleitet (Prosa)** — |S| = 4: Beide Paare liegen ganz in S, also sind alle vier Indizes unmarkiert. Die Doppelpunkte X₁ = L_a ∩ L_b und X₂ = L_c ∩ L_d sind verschieden, weil ein Fünfertyp zwei verschiedene Doppelpunkte hat. Zwei Fünfertypen gingen beide durch X₁ und X₂, wären also gleich. |S| = 3: Klassen 2 + 1. Ein Paar ist {a, b} ⊆ S, das andere {L, m_j} mit L ∈ S und m_j ∈ D_{H_j}. Drei Fünfertypen durch L_a ∩ L_b wären fünf Geraden durch einen Punkt. Also gibt es genau zwei Fünfertypen und ein H′ mit p ≥ 6 und D_{H′} = Λ ∖ S. Weil m_j aktiv ist und m_j ∈ D_{H′}, liegt nach SD4 der Punkt P_j = m_j ∩ H_j auf H′. Außerdem ist P_j der zweite Doppelpunkt, also P_j ∈ L. Ergänzung: P₁ ≠ P₂. Sonst lägen H₁ und H₂ beide auf P₁ und auf L_a ∩ L_b, und diese beiden Punkte sind verschieden (zwei Doppelpunkte desselben Fünfertyps). Also schneiden sich H′ und L in zwei Punkten, Widerspruch. |S| = 2: J = ⟨w_{L₁}, w_{L₂}⟩, und jedes Paar ist {L_i, m_{ij}} mit m_{ij} ∈ D_{H_j}. Gäbe es H′ mit p ≥ 6, dann wäre D_{H′} = Λ ∖ S. Für einen Fünfertyp H lägen beide Partner m₁, m₂ in D_{H′}, nach SD4 also ihre zwei verschiedenen Punkte auf H′ und auf H. Dann H = H′. Also haben alle drei den Typ p = 5. Das ist SD6.

**hergeleitet (Prosa)** — Reichweite. SD6 schließt jede leere Defektgerade aus (d_{H_j} ≥ 2), aber nur im Tripel (7, 3, 0). Die Herleitung benutzt e = 0, r = 7 (V∞ = Fk ⊕ W nach LR10), drei Einheitsrelationen und das Verschwinden der jeweils anderen beiden Defektkoeffizienten (R → F^{Ω∖Λ} ist ein Isomorphismus). Für (7, 2, 1) und andere Tripel ist damit nichts gesagt, und SZD beansprucht das auch nicht. **Urteil:** trägt.

## 5. Kontrollpunkt 5: §2

**hergeleitet (Prosa)** — SD7. Der Paarkern zum i-ten Paar ist β_{L_i}u_{H,L_i} + β_m u_{H,m}, beide Glieder in Q²⊗(Q^[2])^⊥ mit Q = Q_{ij}. Er liegt im Kern der Projektion, also in Q²⊗(⟨ν_{L_i}, ν_m⟩ ∩ Fν_H) = F·Q²⊗ν_H. Das ist ein reiner Tensor (im Rechenblock immer so). Es gilt A_n(λ_H(x a_H + y b_H)²⊗ν_H) = s_H K₂(x, y). Weil ρ = 3 ist, ist K₂ eine injektive Veronese-Abbildung ℙ¹ → ℙ(D⁺). Deshalb gehört zu [w_{L_i}] ein einziger Parameter α_i, auf allen drei H_j derselbe. α_i ist endlich, weil K₂(1:0) = k ∉ J. Außerdem α₁ ≠ α₂. Der k-Koeffizient von K₂ in Fk ⊕ W ist ein monisches Quadrat mit den Nullstellen α₁ ≠ α₂, also (x + α₁)(x + α₂) (**Charakteristik 2:** Plus). Am Block Q_{ij} gibt SD1 c_m F_{m,Q}(x) z_{m,Q} = F_{H_j,Q}(x) z_{H_j,Q}, beide z nicht null in derselben Blocklinie. Also gilt τ_{m,Q} = τ_{H_j,Q} = α_i. SD7 trägt.

**hergeleitet (Prosa)** — SD8 und der fehlende Satz hinter „explizite Lifts“. Setze Φ_L(x, y) = Σ_P F_{L,P}(x) h_{L,P}(y) wie in RE2, mit F_{L,P}(x) = 1 + (x + b₀)(P_i + a_i)/c_i. Auf L ist das (x + τ)/(τ + b₀). Diese affine Formel gilt also einheitlich für alle Blöcke, und das ist im Rechenblock nachgerechnet. Für jede Blockzerlegung h(y) = Σ_P P²⊗g_P(y) gilt π₀(P²⊗g) = P⊗g und Σ_P P_i P⊗g_P = π_{e_i}h. Daraus folgt

  π₀Φ_L(x, y) = π₀h_L(y) + (x + b₀)c_i^{−1}(π_{e_i} + a_iπ₀)h_L(y).

Mit h_L(y) = λ(y a + b)²⊗ν ist π₀h_L = (y + b₀)λ(y a + b)⊗ν und π_{e_i}h_L = (y a_i + b_i)λ(y a + b)⊗ν. Die Klammer wird (y + b₀) + (x + b₀)(y a_i + b_i + a_i y + a_i b₀)/c_i = (y + b₀) + (x + b₀). **Charakteristik 2:** a_i y + a_i y = 0 und b₀ + b₀ = 0. Also

  π₀Φ_L(x, y) = (x + y)·λ_L(y a_L + b_L)⊗ν_L,

für jede Ω-Gerade, auch für eine defekte mit Blöcken außerhalb L. Daher Φ_L(α, α) ∈ V∞. Für L ∈ Λ liegt Φ_L(α, α) außerdem im Spann der drei markierten Linien, und dessen Schnitt mit V∞ ist F·w_L. So entsteht Φ_L(x, x) = ψ̃_L(x)·w_L mit einem kubischen ψ̃_L. Es verschwindet an den drei Markierungsparametern τ_{L,P}, weil h_L(τ_P) in X_P liegt und F_{L,P}(τ_P) = 0. Es ist nicht null, weil F_{L,P}(b₀) = 1 für alle P und Φ_L(b₀, b₀) = ω_L ≠ 0. Also ψ̃_L ∝ ∏_P(x + τ_{L,P}). SZD benutzt ψ̃_L, ohne es zu definieren. Mit dieser Definition trägt SD8: Bei x = y = α_i ist Φ_{H_j}(α_i, α_i) am Block Q_{ij} null und hat sonst nur Blöcke an den Markierungen von L_i. Es liegt also in F·w_{L_i}. Koeffizientenvergleich in RE2 nach den unabhängigen w_L gibt c^j_L ψ̃_L(α_i) = 0 für L ≠ L_i.

**hergeleitet (Prosa)** — Kostentyp. Die drei Q_{ij} zu festem i sind nicht alle gleich, sonst gingen H₁, H₂, H₃, L_i und der Partner durch einen Punkt. Verschiedene Punkte haben verschiedene Partner, nach SD4, auch über i hinweg. Die beiden i-Gruppen sind disjunkt. Das ergibt vier oder fünf Partner und den genannten Vierpartnertyp. Diese Zählung stimmt. Dass die Kosten 17 nicht übersteigen, benutzt nur |K| ≥ 6 aus AS. AS habe ich nicht gelesen.

**offen** — Zum fehlenden Satz. SZD verortet ihn richtig: Der Typ SD6 ist der einzige Rest von (7, 3, 0), und schon der Vierpartnertyp mit d_H = 2 ist nicht ausgeschlossen. Ich würde den Satz so fassen: **Im Tripel (7, 3, 0) bei ρ = 3 gibt es keine Daten vom Typ SD6**, also keine zwei Λ-Geraden L₁, L₂ mit J = ⟨w_{L₁}, w_{L₂}⟩, p_{H_j} = 5 für alle j und Partnern wie in SD7/SD8. Die Formulierung in SZD, die Kompensation sei „auf K“ nicht realisierbar, legt schon fest, wo der Widerspruch entstehen soll. Er kann aber auch an Zweierblöcken außerhalb K ∪ ⋃H_j entstehen, wo SD1 C_P = 0 verlangt. Dort trägt die zweite Markierung jedes Partners, die mit Parameter α_{3−i}, die nach SD4 nicht auf einer Defektgeraden liegt. Das Gleichungssystem aus SZD §2 deckt alle Blöcke ab und reicht als Rahmen. Ich würde drei Zeilen ausdrücklich hinzunehmen: τ_{m,Q_{ij}} = α_i, den k-Koeffizienten (x + α₁)(x + α₂) und die Aktivität des Partners am Schnittblock H₁ ∩ H₂ in beiden Relationen c¹ und c². Die Ergänzung c^j_L ψ̃_L(α_i) = 0 ist eine Folgerung aus SD1, also redundant, aber unschädlich. **Urteil:** SD7 und SD8 tragen. Der fehlende Satz ist richtig verortet. Sein Wortlaut sollte die Ortsfestlegung „auf K“ nicht enthalten.

## 6. Rechenblock

**hergeleitet (Prosa)** — Lineare Algebra über GF(4) (t² + t + 1), GF(8) (t³ + t + 1) und GF(16) (t⁴ + t + 1), fünf Läufe mit festen Seeds. T, N, K₂ und keine Relation werden nachgebildet. Je Versuch: eine Gerade H, sieben Geraden L durch p Punkte von H nach dem Muster p = 5, 6, 7 (Gegenprobe p = 4). Erste Sorte: Q²⊗ν_L an einem affinen Q, höchstens eine pro Punkt. Zweite Sorte: ein Fernvektor w_L mit drei affinen Markierungen außerhalb H, dann u = A_{n_H}^{−1}w_L. Ergebnis:
- SD2: u zweiter Sorte ∝ Q²⊗ν_L in 3275 von 3275 Fällen. π₀w_L = 0, tr w_L = 0, u ∈ W_H und rang = 7 per Assertion.
- SD3 und Rang: (p, dim(U_H ∩ W_H⁰), Projektionsrang, Kerndimension) ist immer (5, 2, 5, 2), (6, 2, 5, 2) oder (7, 2, 5, 2). Gegenprobe p = 4: immer (4, 3, 4, 3). Genau dann ist also dim = 2, wenn p ≥ 5. Jeder Kernvektor liegt in U_H.
- Kernmuster: p = 5 in 217 von 217, p = 6 in 132 von 132, p = 7 in 137 von 137 Fällen. Über GF(4) kommen p = 6, 7 nicht vor (fünf Punkte auf H). Bei p = 6 waren in vier von 136 Spielkonfigurationen die sieben u abhängig. Im echten Rahmen ist das durch die Unabhängigkeit der w_L ausgeschlossen. Diese Fälle wurden verworfen und gezählt.
- Lagrange (p = 7): Die vorhergesagten Spalten (1, t_L)/(a_L∏) liegen in 137 von 137 Fällen im Kern. Gegenprobe ohne a_L: 0 von 137, und in allen diesen Fällen waren die a_L nicht alle gleich.
- SD7-Eingang: Der Paarkernvektor ist in 434 von 434 Fällen ∝ Q²⊗ν_H.
- Duale Quadrik: Für 141 zufällige H, H′ und Projektivitäten ist q nicht null und verschwindet bei n_H und n_{H′}. Acht Punkte auf q = 0 haben auf Kubiken immer Rang ≤ 7 (beobachtet 6 und 7). Gegenprobe mit acht zufälligen Punkten: Rang 8 kommt vor.
- π₀-Identität: π₀Φ_L(x, y) = (x + y)λ(y a + b)⊗ν für alle x, y in 83 von 83 Läufen. Φ_L(x, x) ∝ w_L, mit Nullstellen genau an den τ_j. Gegenprobe F ≡ 1: π₀ ≠ 0 für y ≠ b₀, in 83 von 83 Läufen.
- Gegenprobe A statt A^{−1} (wie OL): rein in 0 von 2605 Fällen mit affinem Q, aber in 670 von 670 Fällen mit Q im Unendlichen. Das entspricht dem Befund in OL (rein nur bei H ∥ L).

**hergeleitet (Prosa)** — Keine Abweichung von SZD. Der Rechenblock ersetzt die Prosa nicht. Er bildet keine SC/FE-Struktur nach und realisiert keinen Typ SD6.

## Anhang: Code und Rohausgabe

Python 3.13, nur Standardbibliothek. Aufruf `python3 sd_check.py`, Laufzeit etwa 2,7 s.

```python
# Checks for the counter-reading of chatgpt-a9-sieben-zwei-defekte.md (characteristic 2).
# Linear algebra only: no operators T, N, no SC/FE structure, no relation is realised.
#  (A) SD2: transported far vectors A_{n_H}^{-1} w_L are pure tensors Q_L^2 (x) nu_L.
#  (B) SD3 / 1.2: seven directions u_L in W_H, dim(U_H cap W_H^0) = 7 - min(5, p),
#      kernel patterns for p = 5, 6, 7, Lagrange formula for p = 7, pure pair vector (SD7).
#  (C) 1.3: dual quadric through n_H, n_H' is nonzero; 8 points on a conic impose
#      at most 7 conditions on ternary cubics.
#  (D) SD8 input: pi_0 Phi_L(x, y) = (x + y) lambda (y a + b) (x) nu_L, Phi_L(x, x) in F w_L
#      with cubic factor prod (x + tau_j).
# Controls: p = 4 pattern, Lagrange without a_L, A instead of A^{-1}, F == 1, random 8 points.
import random, itertools, sys

MOD = {2: 0b111, 3: 0b1011, 4: 0b10011}

class GF:
    def __init__(self, m):
        self.m, self.q, self.mod = m, 1 << m, MOD[m]
        self.exp, self.log = [0] * (2 * self.q), [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x; self.log[x] = i
            x <<= 1
            if x & self.q: x ^= self.mod
        for i in range(self.q - 1, 2 * self.q): self.exp[i] = self.exp[i - (self.q - 1)]
    def mul(self, a, b):
        if a == 0 or b == 0: return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        assert a
        return self.exp[(self.q - 1) - self.log[a]]
    def rnz(self): return random.randrange(1, self.q)
    def r(self): return random.randrange(self.q)

def dot(F, u, v):
    s = 0
    for a, b in zip(u, v): s ^= F.mul(a, b)
    return s

def scal(F, c, v): return [F.mul(c, x) for x in v]
def add(u, v): return [a ^ b for a, b in zip(u, v)]

def rref(F, rows):
    M = [list(r) for r in rows]; piv = []; rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        iv = F.inv(M[rk][c]); M[rk] = scal(F, iv, M[rk])
        for i in range(len(M)):
            if i != rk and M[i][c]: M[i] = add(M[i], scal(F, M[i][c], M[rk]))
        piv.append(c); rk += 1
    return M[:rk], piv

def rank(F, rows): return len(rref(F, rows)[0]) if rows else 0

def nullspace_cols(F, cols):
    # vectors beta with sum beta_j cols[j] = 0
    n = len(cols); m = len(cols[0])
    rows = [[cols[j][i] for j in range(n)] for i in range(m)]
    R, piv = rref(F, rows)
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for r, pc in zip(R, piv): v[pc] = r[f]  # char 2: minus = plus
        basis.append(v)
    return basis

def cross(F, u, v):
    return [F.mul(u[1], v[2]) ^ F.mul(u[2], v[1]),
            F.mul(u[2], v[0]) ^ F.mul(u[0], v[2]),
            F.mul(u[0], v[1]) ^ F.mul(u[1], v[0])]

def frob(F, v): return [F.mul(x, x) for x in v]

def tens(F, P, g):  # P (x) P (x) g as 27-vector
    return [F.mul(F.mul(P[i], P[j]), g[k]) for i in range(3) for j in range(3) for k in range(3)]

def tr(F, T):
    s = 0
    for i in range(3): s ^= T[9 * i + 3 * i + i]
    return s

def contr_first(F, n, T):  # pi_n: contract first factor with n -> 9-vector
    return [dot(F, n, [T[9 * i + 3 * j + k] for i in range(3)]) for j in range(3) for k in range(3)]

def kerbasis(F, n):  # basis of ker n in F^3
    return nullspace_cols(F, [[n[0]], [n[1]], [n[2]]])

def proj_pts(F):
    pts = []
    for a in range(F.q):
        for b in range(F.q): pts.append([1, a, b])
    for b in range(F.q): pts.append([0, 1, b])
    pts.append([0, 0, 1])
    return pts

def normalize(F, v):
    for x in v:
        if x: return scal(F, F.inv(x), v)
    return v

def points_on(F, n):
    return [P for P in proj_pts(F) if dot(F, n, P) == 0]

def prop(F, u, v):  # u, v nonzero and proportional
    return rank(F, [u, v]) == 1 and any(u) and any(v)

def aff(F, P):  # normalise to P0 = 1 (None if at infinity)
    return None if P[0] == 0 else scal(F, F.inv(P[0]), P)

# ---------------------------------------------------------------- (A) + (B)
PATTERNS = {5: [2, 2, 1, 1, 1], 6: [2, 1, 1, 1, 1, 1], 7: [1] * 7, 4: [2, 2, 2, 1]}

def trial_B(F, p, stats):
    nH = [F.r() for _ in range(3)]
    if not any(nH): return
    nuH = frob(F, nH)
    Hpts = points_on(F, nH)
    mult = PATTERNS[p]
    if len(Hpts) < len(mult): stats['skip'] += 1; return
    # for p = 7 keep one spare point for the parameter at infinity
    if p == 7 and len(Hpts) < 8: stats['skip'] += 1; return
    random.shuffle(Hpts)
    Qs = Hpts[:len(mult)]
    lines = []  # (Q, nL, marked)
    used_normals = [normalize(F, nH)]
    for Q, mu in zip(Qs, mult):
        Qa = aff(F, Q)
        can_mark = Qa is not None
        marked_here = False
        for _ in range(mu):
            for _try in range(200):
                kb = kerbasis(F, Q)
                nL = add(scal(F, F.r(), kb[0]), scal(F, F.r(), kb[1]))
                if not any(nL): continue
                nn = normalize(F, nL)
                if nn in used_normals: continue
                break
            else:
                stats['skip'] += 1; return
            used_normals.append(nn)
            mark = can_mark and not marked_here and random.random() < 0.5
            if mark: marked_here = True
            lines.append((Q, nL, mark))
    us, info = [], []
    for Q, nL, mark in lines:
        nu = frob(F, nL)
        if mark:  # first sort: actual block direction at the affine point Q
            Qa = aff(F, Q)
            u = scal(F, F.rnz(), tens(F, Qa, nu))
            w = None
        else:     # second sort: A_{n_H}^{-1} w_L with three affine markings off H
            Lpts = [aff(F, P) for P in points_on(F, nL)]
            Lpts = [P for P in Lpts if P is not None and dot(F, nH, P) != 0]
            if len(Lpts) < 3: stats['skip'] += 1; return
            Ps = random.sample(Lpts, 3)
            c = nullspace_cols(F, Ps)
            assert len(c) == 1 and all(c[0])
            c = scal(F, F.rnz(), c[0])
            w = [0] * 27
            for cj, Pj in zip(c, Ps): w = add(w, scal(F, cj, tens(F, Pj, nu)))
            assert contr_first(F, [1, 0, 0], w) == [0] * 9 and tr(F, w) == 0
            u = [0] * 27; uA = [0] * 27
            for cj, Pj in zip(c, Ps):
                u = add(u, scal(F, F.mul(cj, F.inv(dot(F, nH, Pj))), tens(F, Pj, nu)))
                uA = add(uA, scal(F, F.mul(cj, dot(F, nH, Pj)), tens(F, Pj, nu)))
            Qn = normalize(F, Q)
            stats['SD2'] += prop(F, u, tens(F, Qn, nu)); stats['SD2n'] += 1
            key = 'ctrlA_aff' if Q[0] else 'ctrlA_inf'
            stats[key] = stats.get(key, 0) + prop(F, uA, tens(F, Qn, nu))
            stats[key + 'n'] = stats.get(key + 'n', 0) + 1
        assert contr_first(F, nH, u) == [0] * 9 and tr(F, u) == 0  # u in W_H
        us.append(u); info.append((Q, nL, mark))
    if rank(F, us) < 7:  # toy geometry degenerate; in the real setting excluded by independence of the w_L
        stats['dep%d' % p] = stats.get('dep%d' % p, 0) + 1; return
    kb = kerbasis(F, nH)
    A0, B0 = kb
    UH = [tens(F, A0, nuH), tens(F, B0, nuH), tens(F, add(A0, B0), nuH)]
    assert rank(F, UH) == 3
    inter = 10 - rank(F, us + UH)
    # projection of last factor modulo F nu_H
    piv = next(i for i in range(3) if nuH[i])
    others = [i for i in range(3) if i != piv]
    def proj(T):
        out = []
        for i in range(3):
            for j in range(3):
                blk = T[9 * i + 3 * j: 9 * i + 3 * j + 3]
                # kill nu_H component: blk - (blk[piv]/nuH[piv]) nuH
                f = F.mul(blk[piv], F.inv(nuH[piv]))
                red = add(blk, scal(F, f, nuH))
                out += [red[o] for o in others]
        return out
    pc = [proj(u) for u in us]
    prk = rank(F, pc)
    ker = nullspace_cols(F, pc)
    stats['dims'].add((p, inter, prk, len(ker)))
    # kernel vectors lie in U_H
    for beta in ker:
        v = [0] * 27
        for b, u in zip(beta, us): v = add(v, scal(F, b, u))
        assert rank(F, UH + [v]) == 3
    if p == 4:
        return
    assert len(ker) == 2 and inter == 2
    rows = [[ker[0][L], ker[1][L]] for L in range(7)]
    nz = [any(r) for r in rows]
    # group indices by point
    groups = {}
    for L, (Q, nL, mark) in enumerate(info):
        groups.setdefault(tuple(normalize(F, Q)), []).append(L)
    doubles = [g for g in groups.values() if len(g) == 2]
    singles = [g[0] for g in groups.values() if len(g) == 1]
    ok = True
    if p == 5:
        ok &= all(not nz[L] for L in singles)
        ok &= all(nz[L] for g in doubles for L in g)
        ok &= all(prop(F, rows[g[0]], rows[g[1]]) for g in doubles)
        ok &= rank(F, [rows[doubles[0][0]], rows[doubles[1][0]]]) == 2
        # SD7 input: each pair kernel vector is a pure tensor Q^2 (x) nu_H
        for g in doubles:
            Q = normalize(F, info[g[0]][0])
            # combination restricted to the pair that lies in the kernel
            sub = nullspace_cols(F, [pc[g[0]], pc[g[1]]])
            assert len(sub) == 1
            v = add(scal(F, sub[0][0], us[g[0]]), scal(F, sub[0][1], us[g[1]]))
            stats['pure'] += prop(F, v, tens(F, Q, nuH)); stats['puren'] += 1
    elif p == 6:
        ok &= all(nz)
        ok &= all(prop(F, rows[singles[0]], rows[L]) for L in singles)
        a, b = doubles[0]
        ok &= not prop(F, rows[a], rows[b])
        ok &= not prop(F, rows[a], rows[singles[0]]) and not prop(F, rows[b], rows[singles[0]])
    elif p == 7:
        ok &= all(nz)
        ok &= all(not prop(F, rows[i], rows[j]) for i, j in itertools.combinations(range(7), 2))
        # Lagrange formula. Parameter: Q(t) = A + t B with B a point of H not among the seven.
        spare = [P for P in points_on(F, nH) if tuple(normalize(F, P)) not in groups]
        Bp = spare[0]
        Ap = next(P for P in points_on(F, nH) if rank(F, [P, Bp]) == 2)
        # quartic evaluation direction e(t) from a fixed choice g(t) perp Q(t)^[2]
        for _ in range(50):
            rr = [F.r() for _ in range(3)]
            ts, avals, okg = [], [], True
            for L, (Q, nL, mark) in enumerate(info):
                # Q ~ Ap + t Bp, solve t
                sol = nullspace_cols(F, [Ap, Bp, Q])
                s0, s1, s2 = sol[0]
                t = F.mul(s1, F.inv(s0))
                Qt = add(Ap, scal(F, t, Bp))
                g = cross(F, frob(F, Qt), rr)
                e = proj(tens(F, Qt, g))
                if not any(e): okg = False; break
                # a_L with proj(u_L) = a_L e(t_L)
                i0 = next(i for i in range(len(e)) if e[i])
                aL = F.mul(pc[L][i0], F.inv(e[i0]))
                assert scal(F, aL, e) == pc[L]
                ts.append(t); avals.append(aL)
            if okg: break
        pred, pred_noa = [], []
        for L in range(7):
            pr = 1
            for M in range(7):
                if M != L: pr = F.mul(pr, ts[L] ^ ts[M])
            f = F.inv(F.mul(avals[L], pr)); f0 = F.inv(pr)
            pred.append([f, F.mul(f, ts[L])]); pred_noa.append([f0, F.mul(f0, ts[L])])
        def in_kernel(R):
            for col in range(2):
                v = [0] * len(pc[0])
                for L in range(7): v = add(v, scal(F, R[L][col], pc[L]))
                if any(v): return False
            return rank(F, R) == 2
        stats['lag'] += in_kernel(pred); stats['lagn'] += 1
        stats['ctrlLag'] += in_kernel(pred_noa); stats['ctrlLagn'] += 1
        stats['avar'] += len(set(avals)) > 1
    stats['pattern%d' % p] += ok; stats['pattern%dn' % p] += 1

# ---------------------------------------------------------------- (C)
def cubic_monos(F, n):
    x, y, z = n
    out = []
    for a in range(4):
        for b in range(4 - a):
            c = 3 - a - b
            v = 1
            for base, e in ((x, a), (y, b), (z, c)):
                for _ in range(e): v = F.mul(v, base)
            out.append(v)
    return out

def quad_monos(F, n):
    x, y, z = n
    return [F.mul(x, x), F.mul(y, y), F.mul(z, z), F.mul(x, y), F.mul(x, z), F.mul(y, z)]

def trial_C(F, stats):
    nH = [F.r() for _ in range(3)]; nH2 = [F.r() for _ in range(3)]
    if not any(nH) or not any(nH2) or rank(F, [nH, nH2]) < 2: return
    k1, k2 = kerbasis(F, nH), kerbasis(F, nH2)
    S = [[F.r() for _ in range(2)] for _ in range(2)]
    if F.mul(S[0][0], S[1][1]) == F.mul(S[0][1], S[1][0]): return
    # coordinates in ker n_H' : solve
    def coords2(v):
        sol = nullspace_cols(F, [k2[0], k2[1], v])
        assert len(sol) == 1 and sol[0][2]
        iv = F.inv(sol[0][2])
        return [F.mul(sol[0][0], iv), F.mul(sol[0][1], iv)]
    def coords1(v):
        sol = nullspace_cols(F, [k1[0], k1[1], v])
        iv = F.inv(sol[0][2])
        return [F.mul(sol[0][0], iv), F.mul(sol[0][1], iv)]
    def qval(n):
        p1 = cross(F, nH, n); p2 = cross(F, nH2, n)
        if not any(p1) or not any(p2): return 0
        c1 = coords1(p1)
        img = [F.mul(S[0][0], c1[0]) ^ F.mul(S[0][1], c1[1]), F.mul(S[1][0], c1[0]) ^ F.mul(S[1][1], c1[1])]
        c2 = coords2(p2)
        return F.mul(img[0], c2[1]) ^ F.mul(img[1], c2[0])
    # interpolate the quadratic form from all points of P^2 (values at representatives)
    pts = proj_pts(F)
    rows = [quad_monos(F, P) + [qval(P)] for P in pts]
    # find coefficients q with quad_monos . q = value
    sol = nullspace_cols(F, [[r[i] for r in rows] for i in range(7)])
    sol = [s for s in sol if s[6]]
    assert sol, 'not a quadratic form'
    coef = scal(F, F.inv(sol[0][6]), sol[0])[:6]
    stats['qnz'] += any(coef); stats['qn'] += 1
    stats['qzero'] += (qval(nH) == 0 and qval(nH2) == 0)
    zeros = [P for P in pts if dot(F, quad_monos(F, P), coef) == 0]
    if len(zeros) >= 8:
        sel = random.sample(zeros, 8)
        rk = rank(F, [cubic_monos(F, P) for P in sel])
        stats['conic8'].add(rk)
        rnd = random.sample(pts, 8)
        stats['rand8'].add(rank(F, [cubic_monos(F, P) for P in rnd]))

# ---------------------------------------------------------------- (D)
def trial_D(F, stats):
    a = [1, F.r(), F.r()]; b = [F.r(), F.r(), F.r()]
    if rank(F, [a, b]) < 2: return
    b0 = b[0]
    nL = cross(F, a, b); nu = frob(F, nL); lam = F.rnz()
    taus = []
    cand = [t for t in range(F.q) if t != b0]
    if len(cand) < 3: return
    taus = random.sample(cand, 3)
    Ps = [scal(F, F.inv(t ^ b0), add(scal(F, t, a), b)) for t in taus]
    i = next((i for i in (1, 2) if b[i] ^ F.mul(a[i], b0)), None)
    if i is None: return
    ci = b[i] ^ F.mul(a[i], b0)
    def Fpoly(P, x):  # 1 + (x + b0)(P_i + a_i)/c_i
        return 1 ^ F.mul(x ^ b0, F.mul(P[i] ^ a[i], F.inv(ci)))
    for P, t in zip(Ps, taus):  # agrees with (x + tau)/(tau + b0) on L
        for x in range(F.q):
            assert Fpoly(P, x) == F.mul(x ^ t, F.inv(t ^ b0))
    def hblocks(y):  # Lagrange decomposition of lam (y a + b)^2 (x) nu over the three markings
        v = add(scal(F, y, a), b)
        tot = scal(F, lam, tens(F, v, nu))
        cols = [tens(F, P, nu) for P in Ps]
        sol = nullspace_cols(F, cols + [tot])
        s = sol[0]; iv = F.inv(s[3])
        return [scal(F, F.mul(s[j], iv), cols[j]) for j in range(3)], tot
    okp, okw, okc = True, True, True
    w = None
    for x in range(F.q):
        for y in range(F.q):
            hb, tot = hblocks(y)
            Phi = [0] * 27; Phi1 = [0] * 27
            for P, hP in zip(Ps, hb):
                Phi = add(Phi, scal(F, Fpoly(P, x), hP)); Phi1 = add(Phi1, hP)
            v = add(scal(F, y, a), b)
            lhs = contr_first(F, [1, 0, 0], Phi)
            rhs = scal(F, F.mul(x ^ y, lam), [F.mul(v[j], nu[k]) for j in range(3) for k in range(3)])
            okp &= lhs == rhs
            if x == y:
                psi_zero = any(x == t for t in taus)
                okw &= (not any(Phi)) == psi_zero
                okw &= lhs == [0] * 9
                if any(Phi):
                    if w is None: w = Phi
                    okw &= prop(F, w, Phi)
                if y != b0:  # control F == 1: pi_0 does not vanish
                    okc &= contr_first(F, [1, 0, 0], Phi1) != [0] * 9
    stats['pi0'] += okp; stats['psi'] += okw; stats['ctrlF1'] += okc; stats['Dn'] += 1

def main():
    out = {}
    for m, seeds in ((2, (1, 2)), (3, (1, 2)), (4, (1,))):
        F = GF(m)
        for seed in seeds:
            random.seed(1000 * m + seed)
            stats = {k: 0 for k in ['skip', 'SD2', 'SD2n', 'pure', 'puren', 'lag', 'lagn',
                                    'ctrlLag', 'ctrlLagn', 'avar', 'qnz', 'qn', 'qzero', 'pi0', 'psi',
                                    'ctrlF1', 'Dn'] + ['pattern%d' % p for p in (5, 6, 7)] +
                     ['pattern%dn' % p for p in (5, 6, 7)]}
            stats['dims'] = set(); stats['conic8'] = set(); stats['rand8'] = set()
            for p in (5, 6, 7, 4):
                for _ in range(60 if m < 4 else 30): trial_B(F, p, stats)
            for _ in range(40 if m < 4 else 15): trial_C(F, stats)
            for _ in range(20 if m < 4 else 5): trial_D(F, stats)
            print('GF(%d) seed %d:' % (F.q, seed))
            for k in sorted(stats):
                v = stats[k]
                print('   %-10s %s' % (k, sorted(v) if isinstance(v, set) else v))
            sys.stdout.flush()

main()
```

Rohausgabe:

```
GF(4) seed 1:
   Dn         19
   SD2        456
   SD2n       456
   avar       0
   conic8     [7]
   ctrlA_aff  0
   ctrlA_affn 323
   ctrlA_inf  133
   ctrlA_infn 133
   ctrlF1     19
   ctrlLag    0
   ctrlLagn   0
   dims       [(4, 3, 4, 3), (5, 2, 5, 2)]
   lag        0
   lagn       0
   pattern5   43
   pattern5n  43
   pattern6   0
   pattern6n  0
   pattern7   0
   pattern7n  0
   pi0        19
   psi        19
   pure       86
   puren      86
   qn         32
   qnz        32
   qzero      32
   rand8      [8]
   skip       154
GF(4) seed 2:
   Dn         20
   SD2        442
   SD2n       442
   avar       0
   conic8     [7]
   ctrlA_aff  0
   ctrlA_affn 321
   ctrlA_inf  121
   ctrlA_infn 121
   ctrlF1     20
   ctrlLag    0
   ctrlLagn   0
   dims       [(4, 3, 4, 3), (5, 2, 5, 2)]
   lag        0
   lagn       0
   pattern5   36
   pattern5n  36
   pattern6   0
   pattern6n  0
   pattern7   0
   pattern7n  0
   pi0        20
   psi        20
   pure       72
   puren      72
   qn         26
   qnz        26
   qzero      26
   rand8      [7, 8]
   skip       164
GF(8) seed 1:
   Dn         20
   SD2        945
   SD2n       945
   avar       54
   conic8     [6, 7]
   ctrlA_aff  0
   ctrlA_affn 758
   ctrlA_inf  187
   ctrlA_infn 187
   ctrlF1     20
   ctrlLag    0
   ctrlLagn   54
   dep6       1
   dims       [(4, 3, 4, 3), (5, 2, 5, 2), (6, 2, 5, 2), (7, 2, 5, 2)]
   lag        54
   lagn       54
   pattern5   57
   pattern5n  57
   pattern6   54
   pattern6n  54
   pattern7   54
   pattern7n  54
   pi0        20
   psi        20
   pure       114
   puren      114
   qn         35
   qnz        35
   qzero      35
   rand8      [7, 8]
   skip       20
GF(8) seed 2:
   Dn         19
   SD2        954
   SD2n       954
   avar       55
   conic8     [7]
   ctrlA_aff  0
   ctrlA_affn 780
   ctrlA_inf  174
   ctrlA_infn 174
   ctrlF1     19
   ctrlLag    0
   ctrlLagn   55
   dep6       2
   dims       [(4, 3, 4, 3), (5, 2, 5, 2), (6, 2, 5, 2), (7, 2, 5, 2)]
   lag        55
   lagn       55
   pattern5   51
   pattern5n  51
   pattern6   49
   pattern6n  49
   pattern7   55
   pattern7n  55
   pi0        19
   psi        19
   pure       102
   puren      102
   qn         33
   qnz        33
   qzero      33
   rand8      [7, 8]
   skip       25
GF(16) seed 1:
   Dn         5
   SD2        478
   SD2n       478
   avar       28
   conic8     [6, 7]
   ctrlA_aff  0
   ctrlA_affn 423
   ctrlA_inf  55
   ctrlA_infn 55
   ctrlF1     5
   ctrlLag    0
   ctrlLagn   28
   dep6       1
   dims       [(4, 3, 4, 3), (5, 2, 5, 2), (6, 2, 5, 2), (7, 2, 5, 2)]
   lag        28
   lagn       28
   pattern5   30
   pattern5n  30
   pattern6   29
   pattern6n  29
   pattern7   28
   pattern7n  28
   pi0        5
   psi        5
   pure       60
   puren      60
   qn         15
   qnz        15
   qzero      15
   rand8      [8]
   skip       2
```
