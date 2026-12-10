Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-zwei-defekte-eine-ausnahme.md` (A₉, u_Ω = 7, dim D = 1, ρ = 3, Charakteristik 2, Tripel (7, 2, 1))

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` (kurz ZA). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md`. Kürzel wie in ZA (Pfade relativ zu `erkundung/char2-allgemein/`): GS = `claude/chatgpt-gegenlesung-a9-sd6.md`, SZD = `claude/chatgpt-a9-sieben-zwei-defekte.md`, OS = `claude/opus-gegenlesung-a9-sieben-zwei-defekte.md`, RE = `claude/chatgpt-a9-rho3-ersatz.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`. CC, SZ, LR und AS habe ich nicht gelesen. Wo ZA sie benutzt, sage ich das.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. §1.1: ZA1, Deckung der H-Blöcke durch die w_L auch bei einem Schnittblock mit E, ZA2, Unabhängigkeit der sieben u_{H,L} | trägt | Keine Korrektur. Schärfer als in ZA: E markiert überhaupt keinen Block auf H, nicht nur „nicht anstelle“ einer Λ-Markierung. Die Deckung braucht nur V∞ = Fk ⊕ W (LR10, übernommen), K ∩ H = ∅ und die Einerblöcke auf H, nicht e = 0. |
| 2. §1.2: ZA3, Kerntypen, Aktivitätsfilter, ZA4 | trägt | Keine Korrektur. Die Surjektivität in ZA3 braucht X_H ⊆ W_H⁰, also die Deckung aus Punkt 1. Der Filter SD4 bleibt gültig, weil c_E = 0 ist und E auf H nicht markiert. |
| 3. §1.3: X_E = W_E, Isomorphismus V∞ → X_E, b = 4, K₄ plus Blattkante, Skalarität an den Knoten, gemeinsame Wurzel α | trägt | Keine Korrektur. Ergänzen: Aus ZA5 folgt sofort, dass jede Defektgerade nur Blöcke in {Z, H ∩ E} hat, also d_H ≤ 2. ZA6 benutzt GS2 (FE, übernommen). |
| 4. §1.4: ZA7, ZA8 über die injektive E-Projektion, Hilfssatz über drei Paarzeilen | trägt | Zwei Sätze fehlen im Text und sind leicht zu ergänzen: (i) Ein Doppelpunkt Q auf H liegt nie auf E. Deshalb haben die Geraden aus I verschiedene E-Markierungen, und keine ist Q. (ii) Φ_H(β) ∈ V∞ gilt auch für die defekte H (π₀-Identität aus OS §5). Für den Hilfssatz übernehme ich die Form (q_L, p_L) = λ_L(a_L, b_L) ⊗ ν_L aus ZA. Die Quelle dieser Form steht nicht auf meiner Leseliste. |
| 5. §1.5 bis §1.8: kein Doppelpaar zweier K₄-Kanten, nur (6, 6), ZA9, ZA10, Fall mit L₀ an Z, Richtungsargumente an A, B, C, D | trägt | Keine Korrektur. Ergänzen: In §1.5 enthält jede der drei Paarungen disjunkter K₄-Kanten genau eine Kante an A. Der Schluss c_{L₀} = 0 gilt deshalb für alle drei. In §1.7 ist das U_H-Urbild von v genau der Paarvektor, ohne Anteil in X_H. ZA10 hängt an der inversen Blockmultiplikation (Gegenprobe im Rechenblock). |
| 6. §2: Reichweite für r ≤ 6 | im Wesentlichen richtig eingegrenzt | Zwei Eingänge müssen für r ≤ 6 eigens belegt werden. LR10 (k, w_L unabhängig) habe ich nur für r = 7 gesehen (SZD §0). Die Injektivität von R → F^{Ω∖Λ} braucht die Unabhängigkeit der r Λ-Paarzeilen. Bei ZA8 für r ≤ 6 müssen alle äußeren Geraden außer H den Koeffizienten null haben. |
| Rechenblock | keine Abweichung | ZA2 (auch bei Fernpunkt Q), ZA9, ZA10, ν_H = a²ν_L + b²ν_M, Hilfssatz auch für konkurrente Tripel, Graphzählung zu ZA5, Mengenlemma zu ZA6. Über GF(4), GF(8), GF(16), mit sieben Gegenproben (Anhang). |

**hergeleitet (Prosa)** — Gesamturteil: In ZA habe ich keinen Schlussfehler gefunden. Im übernommenen Rahmen (SC/FE, FL/EI, DQ C7 bis C13, LR10 bei r = 7, RE1 bis RE3, RE8, GS2, die Kerntypen aus SZD §1.2 und der Quadrikschluss aus SZD §1.3, beide in OS gegengelesen, die π₀-Identität aus OS §5) trägt der Ausschluss von (7, 2, 1) in der Reihenfolge §1.1 bis §1.8. Der neue Kern ist §1.3: Weil die Ausnahmegerade E acht Dimensionen kostet, ist die Projektion V∞ → X_E ein Isomorphismus. Das zwingt die Λ-Geraden außerhalb E in die starre Gestalt K₄ plus Blattkante. Diese Gestalt und die injektive E-Projektion ersetzen die Fünferkonkurrenz und den Typ SD6 aus SZD. Mit den Ergänzungen aus der Tabelle ist die Herleitung im übernommenen Rahmen vollständig. Ob damit, wie der Auftrag sagt, der ganze Fall r = 7 erledigt ist, hängt an den übrigen Tripeln mit sieben Λ-Geraden. Die habe ich nicht nachgelesen.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `91ffe0e6ea05936375635a04e108c8150adaa1ff`. Gelesen: `CLAUDE.md`, der Auftrag (Blob `1b2c20d5`), ZA ganz (Blob `bffbc6aa`), GS ganz (`442adcde`), SZD ganz (`d13a057f`), OS Übersicht, §1 und §5 (`5d53e03e`), RE §§1–3 (`9ce2f048`), DQ §§2–5 (`d4f2451e`). Von OS habe ich zusätzlich §0 gesehen, weil er zwischen Übersicht und §1 steht. Von OS, RE und DQ habe ich mir die Überschriftenlisten anzeigen lassen, um die Abschnitte zu finden. Außerdem sah ich die Dateinamen im Ordner `claude/`. Nicht geöffnet: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, CC, SZ, LR, AS.

**hergeleitet (Prosa)** — Kein Subagent, kein Fremdmodell. Ein Rechenblock, Laufzeit unter zwei Sekunden. Außer `CLAUDE.md` und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, insbesondere kein Projektgedächtnis und kein Prüfvermerk.

## 1. Kontrollpunkt 1: §1.1

**hergeleitet (Prosa)** — ZA1. W_H = ker(π_{n_H}|_V) mit dim W_H = 8 hat OS §1 schon nachgerechnet. X_H ⊆ W_H, weil jeder Block auf H die Form P² ⊗ g mit n_H(P) = 0 hat. Für v ∈ W_H gilt π₀A_n v = π_n v = 0, und A_n tötet X_H. Surjektiv auf V∞ ∩ X_{P∉H}: Zu y in diesem Schnitt ist v = Σ_{P∉H} n_H(P)^{−1} y_P in V, und π_n v = π₀ y = 0. Der Kern ist X_H. Nichts davon hängt davon ab, ob H defekt ist, ob E existiert oder wie groß r ist. ZA1 gilt also auch für E selbst. **Urteil:** trägt.

**hergeleitet (Prosa)** — Deckung bei einem Schnittblock mit E. Sei P ein Block auf der defekten H. Bei ρ = 3 ist er ein Einerblock (DQ-Tabelle, m_H = 0, und nach C9 ist jeder Zweierblock für jede Gerade durch ihn markiert). Die Projektion V∞ → X_H ist surjektiv, k verschwindet auf H, und V∞ = Fk ⊕ W. Also gibt es ein w_L mit (w_L)_P ≠ 0, und L markiert P. Ein Einerblock trägt höchstens eine Markierung. **Charakteristik 2:** Aus n^[2] = c·m^[2] folgt c = (n_j/m_j)², also n ∝ m, auch über nicht perfekten Körpern. Daraus folgt mehr, als ZA schreibt: Weder E noch eine andere äußere Gerade kann irgendeinen Block auf H markieren, denn sonst trüge der Einerblock zwei Markierungen. Bei P = H ∩ E ist die E-Komponente von X_P damit die Λ-Richtung P² ⊗ ν_L. Eine unmarkierte Pfadkomponente von E dort, wie ZA sie zulässt, ändert an der Basisprojektion nichts. Die Lücke, die OS (Übersicht, Punkt 1) mit „e = 0“ bezeichnet hat, ist damit geschlossen. Benutzt werden nur LR10 bei r = 7, K ∩ H = ∅ und die Einerblöcke auf H.

**hergeleitet (Prosa)** — Unabhängigkeit der sieben u_{H,L}. Die Zuordnung Block → markierende Λ-Gerade ist bijektiv auf D_H, weil jede Λ-Gerade H nur einmal trifft. Für L ∉ D_H verschwindet w_L auf H: Trifft L die Gerade H in einem Block, so markiert ihn ein anderes L′, und L markiert ihn nicht. A_{n_H} bildet die zweite Sorte auf die unabhängigen w_L ab und tötet die erste, die eine Basis von X_H ist. **Urteil:** trägt.

**hergeleitet (Prosa)** — ZA2. Zweite Sorte: A_{n_H}^{−1} wirkt auf jedem Markierungsblock von L als Skalar. Also bleibt u_{H,L} in U_L = Γ²(ker n_L) ⊗ Fν_L. Wegen π_{n_H}u = π₀w_L = 0 liegt es zugleich in Γ²(ker n_H) ⊗ F³. Für Unterräume gilt (U ⊗ U) ∩ (U′ ⊗ U′) = (U ∩ U′) ⊗ (U ∩ U′). Mit U ∩ U′ = FQ folgt u ∈ F^× Q² ⊗ ν_L, und u ≠ 0, weil A_n u = w_L. Liegt Q im Unendlichen (Q₀ = 0), ändert sich nichts. Höchstens zwei u an einem Punkt: Q² ⊗ (Q^[2])^⊥ hat Dimension zwei. **Charakteristik 2:** ⟨ν_L, Q^[2]⟩ = n_L(Q)² = 0. Rechenblock (A): ZA2 an 265 bis 289 Zufallsfällen je Körper, davon 72 bis 86 mit Fernpunkt Q, ohne Abweichung. Gegenproben: Vorwärtsmultiplikation mit A_{n_H} liefert bei affinem Q nie einen reinen Tensor. Bei Fernpunkt Q liefert sie immer einen, weil H dann parallel zu L ist und n_H auf den affinen Punkten von L konstant. Ein Vektor w ohne π₀w = 0 liefert nur selten einen reinen Tensor. **Urteil:** trägt.

## 2. Kontrollpunkt 2: §1.2

**hergeleitet (Prosa)** — dim J = 2 folgt aus k ∈ D⁺, k ∉ W und dim D⁺ + dim W = 10 = dim V∞ + 2. S ∩ D_H = ∅, weil D⁺ ⊆ X_K auf H verschwindet und jeder Block auf H genau eine markierende w-Spalte hat. ZA3: A_n ist auf U_H injektiv mit Bild D⁺ (DQ C13, ρ = 3). Das Bild von U_H ∩ W_H⁰ liegt in D⁺ ∩ ⟨w_L : L ∉ D_H⟩ ⊆ J. Ist umgekehrt j = Σ_{L∉D_H} c_L w_L ∈ J und u ∈ U_H mit A_n u = j, dann liegt u − Σ c_L u_{H,L} in ker A_n ∩ W_H = X_H. Hier braucht man X_H ⊆ W_H⁰, also die Deckung aus Punkt 1. Damit u ∈ W_H⁰. **Charakteristik 2:** U_H ⊆ V, denn die Diagonale von Q ⊗ R + R ⊗ Q ist 2Q_iR_i = 0. **Urteil:** trägt.

**übernommen (Quelle)** — Die Kerntypen für p_H = 5, 6, 7 und die Lagrangeformel hat OS (Übersicht, Punkt 2) gegengelesen und nachgerechnet. Sie betreffen nur die sieben Spalten aus ZA2. Eine achte Spalte für E kommt nicht vor, weil E auf H nicht markiert (Punkt 1). ZA durfte sie also unverändert übernehmen.

**hergeleitet (Prosa)** — SD1 für c^H mit c_{H′} = c_E = 0. RE1 an einem Block P ∉ K ∪ H gibt C_P = 0, an P ∈ H gibt sie C_P = F_{H,P}z_{H,P}, an P ∈ K gibt sie C_P = (d + s_H F_{H,P}/n_H(P))k_P. Dazu benutzt man, dass der Anteil von z_H außerhalb H gleich s_H A_{n_H}^{−1}k ist, also auf K getragen. **Charakteristik 2:** Das Umstellen erfolgt mit Plus. Aktivitätsfilter: Ein nichtnulliger Kernkoeffizient an einem Block P ∈ H heißt pr_P(U_H) ≠ 0. Weil U_H von z_H, Tz_H, Nz_H erzeugt wird und M blocktreu ist, folgt z_{H,P} ≠ 0, und der einzige Λ-Partner an P ist aktiv. An P′ ∈ H′ ∖ H gilt C_{P′} = 0, und dort trägt nur der eine markierende Λ-Partner bei. E trägt wegen c_E = 0 nichts bei. ZA4 folgt wie SD5, auch wenn H₁ ∩ H₂ kein Block ist; dann ist D_H leer. **Urteil:** trägt.

## 3. Kontrollpunkt 3: §1.3

**hergeleitet (Prosa)** — X_E = W_E: E ist nichtdefekt und außergewöhnlich, also d_E = 8 (DQ-Tabelle), und X_E ⊆ W_E mit dim W_E = 8. Aus ZA1 für E folgt V∞ ∩ X_{P∉E} = 0. Die Projektion V∞ → X_E ist injektiv, beide Räume haben Dimension acht, also ist sie ein Isomorphismus. Insbesondere hat jedes w_L eine nichtnullige E-Komponente. Weil w_L genau an seinen drei Markierungen getragen ist und L die Gerade E nur einmal trifft, markiert L genau einmal auf E und zweimal außerhalb. Nebenbei folgt K ∩ E ≠ ∅. ZA benutzt das nicht. **Urteil:** trägt.

**hergeleitet (Prosa)** — Graphzählung. Außerhalb E liegen Blöcke der Gesamtdimension 17 − 8 = 9. Die 14 Außenmarkierungen sind Endpunkte von sieben Kanten. Der Graph ist einfach, denn zwei Punkte bestimmen eine Gerade, und er hat keine Schleifen. Grad ≤ 1 an Einerblöcken (Punkt 1). Grad ≤ 4 an Zweierblöcken, weil höchstens vier Ω-Geraden durch einen Punkt gehen (kubische Unisolvenz). Also 14 ≤ (9 − 2b) + 4b, d. h. b ≥ 3, und 2b ≤ 9. Bei b = 3 gibt es höchstens drei Kanten zwischen Zweierblöcken und höchstens drei an den drei Einerblöcken, zusammen sechs. Bei b = 4 bleibt genau ein Einerblock Z, und sieben Kanten erzwingen K₄ plus eine Kante von Z zu einem Knoten A. Rechenblock (D) bestätigt das durch vollständige Aufzählung: Bei b = 3 gibt es keinen Graphen mit sieben Kanten. Bei b = 4 gibt es vier, alle vom Typ K₄ plus Blattkante. Keine drei Knoten sind kollinear, sonst fielen zwei Λ-Geraden zusammen. **Urteil:** trägt.

**hergeleitet (Prosa)** — Ergänzung, die ZA nicht ausspricht, aber in §1.5 und §1.8 implizit benutzt. Auf einer Defektgeraden liegen nur Einerblöcke, und außerhalb E ist Z der einzige Einerblock. Also liegen alle Blöcke von H in {Z, H ∩ E}, und d_H ≤ 2. Daraus folgt auch D_H ⊆ {L₀, die Λ-Gerade mit Markierung H ∩ E}.

**hergeleitet (Prosa)** — ZA6. An jedem Knoten P markieren mindestens drei Λ-Geraden, mit paarweise verschiedenen Richtungen P² ⊗ ν_L. Nach GS2 (übernommen, FE) ist jede davon Eigenrichtung von M_P(x) mit monischem Eigenpolynom r_{L,P}, dessen Wurzeln die beiden anderen Markierungsparameter von L sind. Ein Endomorphismus eines zweidimensionalen Raums mit drei verschiedenen Eigenlinien ist skalar. Also M_P(x) = r_P(x)I, und r_P hat zwei verschiedene endliche Wurzeln. Für die Kante PQ mit E-Markierung R ist r_P = (x + τ_Q)(x + τ_R) und r_Q = (x + τ_P)(x + τ_R). Sie sind verschieden und haben genau τ_R gemeinsam. Die vier Wurzelmengen sind paarweise verschiedene Zweiermengen, die sich paarweise in genau einem Element schneiden. Ohne gemeinsames Element wären es höchstens die drei Seiten eines Dreiecks. Rechenblock (E) bestätigt das für eine Grundmenge mit sechs Elementen. Also gibt es α mit r_P = (x + α)(x + γ_P), die γ_P sind paarweise verschieden und ≠ α. Der eindeutige gemeinsame Wert ist τ_{PQ,R} = α, und damit τ_{PQ,Q} = γ_P und τ_{PQ,P} = γ_Q. Am Knoten A gibt r_A = r_{L₀,A}, dass {τ_{L₀,Z}, τ_{L₀,E∩L₀}} = {α, γ_A}. **Charakteristik 2:** Linearfaktoren mit Plus. Die Parameter liegen alle auf derselben x-Geraden, weil M(x) für alle Geraden derselbe Operator ist. **Urteil:** trägt.

## 4. Kontrollpunkt 4: §1.4

**hergeleitet (Prosa)** — ZA7. Am Doppelpunkt Q mit Spalten L, M ist die Paarrelation β_L u_{H,L} + β_M u_{H,M} nicht null und liegt in Q² ⊗ ⟨ν_L, ν_M⟩. Sie liegt im Projektionskern, also in Q² ⊗ (⟨ν_L, ν_M⟩ ∩ Fν_H) = F·Q² ⊗ ν_H. Nach ZA3 liegt ihr A_n-Bild in J, und es ist ein Vielfaches von K₂(β) mit [βa_H + b_H] = Q. β ist endlich, weil K₂(1:0) = k ∉ W. Höchstens eine der beiden Spalten ist von erster Sorte, denn ein Einerblock trägt nur eine Markierung. Also ist I nicht leer und K₂(β) = Σ_{L∈I} β_L w_L mit allen β_L ≠ 0. **Urteil:** trägt.

**hergeleitet (Prosa)** — Fehlender Satz (i) zu ZA8: **Ein Doppelpunkt Q auf einer Defektgeraden liegt nicht auf E.** Beweisskizze: Liegt Q auf E, so ist L ∩ E = M ∩ E = Q. Jede Λ-Gerade markiert genau ihren Schnittpunkt mit E (Punkt 3). Also markieren L und M beide Q. Q liegt aber auf H und ist dort ein Einerblock. Widerspruch. Folglich haben die Geraden aus I verschiedene E-Markierungen, und keine davon ist Q. ZA spricht das in §1.5 und §1.8 aus, aber nicht in §1.4, wo ZA8 es braucht.

**hergeleitet (Prosa)** — Fehlender Satz (ii) zu ZA8: Φ_H(β) ∈ V∞ auch für die defekte H. Das liefert die π₀-Identität π₀Φ_L(x, y) = (x + y)·λ_L(y a_L + b_L) ⊗ ν_L aus OS §5. OS hat sie für jede Ω-Gerade hergeleitet, auch für defekte mit Blöcken außerhalb L, mit der einheitlichen Formel F_{L,P}(x) = 1 + (x + b₀)(P_i + a_i)/c_i. **Charakteristik 2:** Auf der Diagonalen ist x + x = 0. ZA zitiert OS §5 nur für FL. Die Ausweitung auf H sollte dort stehen.

**hergeleitet (Prosa)** — ZA8 selbst. h_H(β) ist ein nichtnulliges Vielfaches des Paarvektors. Seine Blöcke liegen an den drei Markierungen jeder Geraden aus I und eventuell am Block Q. Am Block Q ist F_{H,Q}(β) = 0, weil τ_{H,Q} = β. Sonst wird blockweise mit Skalaren multipliziert. An der E-Markierung R_L von L ∈ I ist Φ_H(β)_R = f_L(w_L)_R für einen Skalar f_L. Nach (i) treffen sich keine zwei davon. Dann hat Φ_H(β) − Σ_{L∈I} f_L w_L ∈ V∞ die E-Projektion null, ist also null. RE2 auf der Diagonalen für c^H lautet Σ_{L∈Λ} c_L ψ̃_L(β) w_L + Φ_H(β) = d(β)K₂(β), denn c_{H′} = c_E = 0. Rechts steht ein Vektor in ⟨w_L : L ∈ I⟩. Koeffizientenvergleich in der Basis (w_L) ergibt ZA8. Bemerkenswert und richtig: Anders als SD8 braucht ZA8 keine eindimensionale Fernrichtung, und I darf zwei Elemente haben. **Urteil:** trägt mit (i) und (ii).

**hergeleitet (Prosa)** — Hilfssatz. Seien drei Paarzeilen v_i ⊗ ν_i, v_i = λ_i(a_i, b_i) ∈ F⁶. Bei Rang drei der ν_i ist die Aussage klar. **Charakteristik 2:** Je zwei ν_i sind nicht proportional (Frobenius). Rang eins ist daher unmöglich. Bei Rang zwei gibt es μ mit Σ μ_i ν_i = 0 und allen μ_i ≠ 0. Aus Σ c_i v_i ⊗ ν_i = 0 folgt für jedes Funktional φ auf F⁶, dass (c_i φ(v_i))_i ∈ Fμ. Hat die Relation weniger als drei aktive Koeffizienten, so folgt sofort c = 0. Andernfalls ist c_i v_i = μ_i T für einen festen Vektor T, und die Rahmen (a_i, b_i) sind proportional, die Geraden gleich. Der Schluss ist korrekt. **übernommen (Quelle)** — Die Form (q_L, p_L) = λ_L(a_L, b_L) ⊗ ν_L der Paarzeilen und die Tatsache, dass jede Relation aus R eine Relation dieser Zeilen ist (RE7, „Auf ihren x-Koeffizienten B anwenden“), übernehme ich. Die Definition der Paarzeilen steht in keiner Datei meiner Leseliste. Rechenblock (C): Drei Paarzeilen verschiedener Geraden sind in allen Zufallsfällen unabhängig, auch für konkurrente Tripel, bei denen die ν_i Rang zwei haben. Gegenprobe: Bei konkurrenten Tripeln mit gemeinsamem Rahmenpunkt a = Q sind die bloßen q-Zeilen Q ⊗ ν_i stets abhängig, die vollen Paarzeilen desselben Tripels nie. Der Hilfssatz braucht also wirklich die Paarzeilen, wie ZA sagt. **Urteil:** trägt.

## 5. Kontrollpunkt 5: §1.5 bis §1.8

**hergeleitet (Prosa)** — §1.5. H enthält keinen Knoten (nur Einerblöcke). Zwei K₄-Kanten mit gemeinsamem Knoten schneiden sich in diesem Knoten. Ein Doppelpaar aus K₄-Kanten besteht also aus disjunkten Kanten. Ihr Schnittpunkt liegt nicht auf E (Satz (i)) und ist kein Knoten, also von beiden unmarkiert. Für I = {AB, CD} ist K₂(β)_P an jedem Knoten genau ein Summand ≠ 0. Mit M_P(β) = (β + α)(β + γ_P)I folgt β ∉ {α, γ_A, …, γ_D}, alle vier Knoten liegen in K, und k_P zeigt in Richtung der Paarkante. Keine K₄-Kante hat β als Parameter. Nach ZA8 sind höchstens AB, CD und L₀ aktiv. Am Knoten A ist C_A = c_AB F z_{AB,A} + c_{L₀} F z_{L₀,A} ∈ F[x]k_A, denn c_AC = c_AD = 0. Die L₀-Richtung ist von k_A ∝ e_{AB,A} unabhängig, also c_{L₀} = 0. Ergänzung: Jede der drei Paarungen {AB, CD}, {AC, BD}, {AD, BC} enthält genau eine Kante an A. Der Schluss gilt deshalb für alle drei Paarungen wörtlich, nicht nur „etwa“ für die erste. Mit H bleiben höchstens drei aktive Paarzeilen, ein Widerspruch zum Hilfssatz (c_H = 1). Bei p_H = 5 liegen zwei Doppelpunkte vor, und L₀ trifft H nur einmal. Eines der beiden Paare besteht also aus zwei K₄-Kanten. **Urteil:** trägt.

**hergeleitet (Prosa)** — §1.6. Mit p_{H_j} ≥ 6 für beide j gilt ZA4. Auf S stimmen die Kernkoordinaten beider H mit den J-Koordinaten überein, denn S ∩ D_H = ∅. (6, 7): Beim Sechsertyp liegen mindestens vier der fünf proportionalen einfachen Koordinaten in S, denn |Λ ∖ S| ≤ 1. Beim Siebenertyp sind je zwei unabhängig. (7, 7): Hier übernehme ich den Quadrikschluss aus SZD §1.3 in der Fassung von OS (Übersicht, Punkt 3). Die Normalen von H₁, H₂ und mindestens sechs aus S, zusammen acht der zehn, liegen auf einer nichtnulligen Quadrik. Das gibt drei unabhängige Kubiken durch acht Normalen, gegen die kubische Unisolvenz. Eine dritte Defektgerade wird nicht gebraucht. (6, 6): Das Muster auf S ist eines von zwei Mustern: fünf proportionale und eine weitere Koordinate, oder vier proportionale und zwei weitere, die untereinander nicht proportional sind. Beide Muster sind an J ablesbar. Also haben beide H dasselbe Doppelpaar {L, M}, und Q := L ∩ M liegt auf beiden, Q = H₁ ∩ H₂. **Urteil:** trägt.

**hergeleitet (Prosa)** — §1.7. Beide Paargeraden seien auf H unmarkiert. Die Vektoren in J mit Träger in {L, M} bilden eine Gerade. In jedem Sechserkern ist sie das Bild der Paarrelation, weil die einfachen Koordinaten nur auf der Paarrelation zugleich verschwinden. v ist also für H₁ und H₂ derselbe. Ergänzung: Das U_H-Urbild von v ist genau der Paarvektor c_L u_{H,L} + c_M u_{H,M}, ohne Anteil in X_H. Denn die Paarrelation liegt selbst in U_H, und A_n ist auf U_H injektiv. Für die Markierungen P von L gilt n_H(P) = b·n_M(P) ≠ 0, weil P ≠ Q. Also u_{H,L} = b^{−1}A_{n_M}^{−1}w_L = b^{−1}η_L Q² ⊗ ν_L. Dabei ist η_L durch ZA2 mit M an Stelle von H festgelegt, unabhängig von H. **Charakteristik 2:** ν_H = (a n_L + b n_M)^[2] = a²ν_L + b²ν_M. Der Richtungsvergleich gibt (c_Lη_L/b) : (c_Mη_M/a) = a² : b², also c_Lη_L/(c_Mη_M) = a/b. Rechenblock (B): ZA9 als Formel und ZA10 als Äquivalenz stimmen in allen Fällen. Für jedes Datum gibt es genau ein (a : b) mit ab ≠ 0 und u_H ∈ F Q² ⊗ ν_H. Gegenproben: ν_H = aν_L + bν_M gilt nur für a = 1. Die Verhältnisse (a/b)² und b/a weichen ab, außer wenn c_Lη_L/(c_Mη_M) = 1 (**Charakteristik 2:** dort fallen a/b = 1, (a/b)² = 1 und b/a = 1 zusammen). Vorwärtsmultiplikation mit A_{n_H} liefert bei affinem Q nie einen Treffer. Bei Fernpunkt Q liefert sie die andere Bedingung (a/b)³ = const. Die ist über GF(8) immer lösbar, über GF(4) und GF(16) nur für Kuben, mit dann drei Lösungen. Das bestätigt die Bemerkung in ZA, dass gerade die inverse Blockmultiplikation entscheidet. Ein Nebenfall in ZA ist sogar leer: Markiert der Einzelindex aus D_H den Block H₁ ∩ H₂ = Q, so lägen an Q drei Spalten. **Urteil:** trägt.

**hergeleitet (Prosa)** — §1.8. Eine Paargerade markiert Q. Q liegt nicht auf E (Satz (i)) und ist kein Knoten. Außerhalb E sind die Knoten und Z die einzigen Blöcke. Also Q = Z, und die markierende Paargerade ist L₀. Die andere ist eine K₄-Kante durch Z, aber nicht durch A, sonst wäre sie L₀. Sie heiße BC. I = {BC}, K₂(β) ∈ F^× w_BC. Die Z-Komponente des Paarvektors ist β_{L₀}(w_{L₀})_Z ≠ 0, also z_{H,Z} ≠ 0. SD1 an Z: c_{L₀}F_{L₀,Z}z_{L₀,Z} = F_{H,Z}z_{H,Z}, beide z in derselben Linie. Gleichheit der ganzen Linearfaktoren gibt τ_{L₀,Z} = τ_{H,Z} = β. Nach ZA6 ist β ∈ {α, γ_A}. Die Komponenten von K₂(β) an B, C sind ≠ 0, also β ∉ {α, γ_B, γ_C}, und β = γ_A. Nach ZA8 sind von den K₄-Kanten neben BC nur AB, AC, AD möglich, die Kanten mit Parameter γ_A. Bei B: BD ist inaktiv (Parameter γ_B, γ_D, α), k_B ∝ e_{BC,B}, also c_AB = 0. Entsprechend c_AC = 0 bei C. Bei D: K₂(β)_D = 0 und M_D(β) = (γ_A + α)(γ_A + γ_D)I ≠ 0, also k_D = 0 und D ∉ K. D liegt nicht auf H, also C_D = 0. Mit c_BD = c_CD = 0 folgt c_AD = 0. Es bleiben BC, L₀ und H, ein Widerspruch zum Hilfssatz. **Urteil:** trägt.

## 6. Kontrollpunkt 6: §2

**hergeleitet (Prosa)** — Richtig eingegrenzt: ZA1, die Surjektivität V∞ → X_H und der Isomorphismus V∞ → X_E bei d_E = 8 hängen nicht von r ab. Ebenso die Aussage „jede vorhandene Λ-Gerade markiert genau einmal auf E“. ZA5 folgt bei r ≤ 6 nicht mehr, wie ZA sagt: Bei r = 6 genügt schon 12 ≤ 9 + 2b, also b ≥ 2, und der Graph ist nicht mehr festgelegt. max(0, r − 5) ≤ dim J ≤ 2 folgt aus dim D⁺ + dim W − dim V∞ und k ∉ W. Die Injektivität U_H ∩ W_H⁰ → J gilt ohne Deckung. Für Gleichheit braucht man die Deckung aller H-Blöcke durch Λ-Markierungen, wie ZA sagt. dim(U_H ∩ W_H⁰) = r − min(5, p_H) folgt aus DQ C10. ZA7 braucht nur die Paarrelation, k ∉ W und A_n|_{U_H} injektiv, gilt also. Der Hilfssatz hängt nicht von r ab. ZA9 und ZA10 gelten für zwei unmarkierte Doppelpaare mit demselben J-Bild, wie ZA einschränkt, und zwar aus demselben Grund wie in §1.7.

**offen** — Zwei Eingänge sind für r ≤ 6 nicht belegt. (a) LR10, also die Unabhängigkeit von k und den r Vektoren w_L, kenne ich nur aus SZD §0 und GS §0, und dort nur für r = 7. ZA schreibt „Für die vorhandenen unabhängigen w_L (LR10)“. Ob LR10 das für r ≤ 6 liefert, habe ich nicht nachgelesen. (b) Die Injektivität von R → F^{Ω∖Λ} ist gleichwertig zur Unabhängigkeit der r Λ-Paarzeilen. ZA nennt dafür keine Quelle.

**hergeleitet (Prosa)** — Präzisierung zu ZA8 bei r ≤ 6: Bei r ≤ 6 gibt es mindestens vier äußere Geraden. ZA8 braucht eine Relation, in der alle äußeren Geraden außer H den Koeffizienten null haben, nicht nur E und H′. Sonst kommen weitere Φ-Terme ohne w-Darstellung hinzu. ZA verlangt „eine Defekt-Einheitsrelation“, und das ist genau diese Bedingung. Sie sollte ausdrücklich so stehen. Ebenso braucht SD4 bei r ≤ 6, dass der betreffende Block auf H überhaupt einen Λ-Partner hat. Die Bemerkung zu GS1 bis GS6 deckt sich mit GS §2. **Urteil:** im Wesentlichen richtig eingegrenzt, mit den Vorbehalten (a) und (b).

## 7. Rechenblock

**hergeleitet (Prosa)** — Ein Python-Skript ohne Fremdbibliotheken, eigene Arithmetik in GF(2^m) für m = 2, 3, 4. Tensoren in Γ²F³ ⊗ F³ werden als 27 Einträge gespeichert. Nachgerechnet wird lineare Algebra an Zufallsdaten und Kombinatorik durch vollständige Aufzählung. Operatoren T, N und die SC/FE-Struktur werden nicht modelliert, und keine Relation c wird realisiert. Laufzeit unter zwei Sekunden, Startwert 20261209. Läufe mit den Startwerten 1, 2, 3 und 7 ergaben dieselben Befunde. Ergebnisse:

- (A) ZA2: in allen Fällen ein nichtnulliges Vielfaches von Q² ⊗ ν_L, auch bei Fernpunkt Q. π₀w = 0, π_{n_H}u = 0.
- (B) ZA9, ZA10, ν_H = a²ν_L + b²ν_M: in allen Fällen. Genau ein (a : b) je Datum.
- (C) Hilfssatz: drei Paarzeilen in allen Fällen unabhängig, auch bei ν vom Rang zwei.
- (D) ZA5: b ≤ 2 scheitert an der Kapazität, b = 3 hat keinen Graphen mit sieben Kanten, b = 4 hat vier, alle K₄ plus Blattkante.
- (E) ZA6: keine vier paarweise verschiedenen, paarweise schneidenden Zweiermengen ohne gemeinsames Element in einer Grundmenge mit sechs Elementen.
- Gegenproben (alle wie erwartet): Vorwärts-A_n bei ZA2 und ZA10, w ohne π₀w = 0, ν_H ohne Quadrate, Exponenten (a/b)² und b/a in ZA10, bloße q-Zeilen im Hilfssatz, Dreiecke ohne gemeinsames Element (20 Stück).

**offen** — Der Rechenblock prüft nur die linearen Bausteine ZA2, ZA9, ZA10 und den Hilfssatz sowie die beiden kombinatorischen Lemmata. ZA3, ZA7, ZA8 und die Schlüsse in §1.5 bis §1.8 hängen an T, N, an den Liftidentitäten und an der Relation c^H. Diese habe ich nur in Prosa kontrolliert.

## Anhang: Code und Rohausgabe

```python
# Checks for the counter-reading of chatgpt-a9-zwei-defekte-eine-ausnahme.md (characteristic 2).
# Linear algebra and combinatorics only: no operators T, N, no SC/FE structure, no relation is realised.
#  (A) ZA2: A_{n_H}^{-1} w_L is a nonzero multiple of Q^2 (x) nu_L, Q = L cap H (also Q at infinity).
#  (B) ZA9/ZA10: for H through Q = L cap M with n_H = a n_L + b n_M the inverse-transported pair
#      vector equals (c_L eta_L / b) Q^2 nu_L + (c_M eta_M / a) Q^2 nu_M; it lies in F Q^2 nu_H
#      for exactly one (a:b), namely a/b = c_L eta_L / (c_M eta_M); nu_H = a^2 nu_L + b^2 nu_M.
#  (C) Hilfssatz: pair rows lambda (a, b) (x) nu of three distinct lines are independent,
#      also for concurrent triples (nu of rank two).
#  (D) ZA5: a simple graph with 7 edges on the blocks outside E (dimension 9, degree <= 1 at
#      one-blocks, <= 4 at two-blocks) exists only for b = 4 and is K4 plus one pendant edge.
#  (E) ZA6: four distinct pairwise intersecting 2-sets have a common element.
# Controls: forward A_n instead of A_n^{-1}, w without pi_0 = 0, wrong exponents in ZA10,
# nu_H = a nu_L + b nu_M, q-rows a (x) nu alone, three 2-sets forming a triangle.
import itertools, random, sys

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
        assert a != 0
        return self.exp[(self.q - 1) - self.log[a]]
    def div(self, a, b): return self.mul(a, self.inv(b))
    def rnz(self): return random.randrange(1, self.q)
    def r(self): return random.randrange(self.q)

def dot(F, u, v):
    s = 0
    for a, b in zip(u, v): s ^= F.mul(a, b)
    return s

def cross(F, u, v):  # characteristic 2: no signs
    return [F.mul(u[1], v[2]) ^ F.mul(u[2], v[1]),
            F.mul(u[2], v[0]) ^ F.mul(u[0], v[2]),
            F.mul(u[0], v[1]) ^ F.mul(u[1], v[0])]

def frob(F, v): return [F.mul(a, a) for a in v]
def scal(F, c, v): return [F.mul(c, a) for a in v]
def add(u, v): return [a ^ b for a, b in zip(u, v)]

def rank(F, rows):
    M = [list(r) for r in rows]
    rk, ncol = 0, (len(M[0]) if M else 0)
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = F.inv(M[rk][c])
        M[rk] = [F.mul(iv, a) for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [a ^ F.mul(f, b) for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def nullvec3(F, P1, P2, P3):
    # omega with sum omega_i P_i = 0 for three pairwise independent vectors in a plane
    w3 = 1
    # solve omega1 P1 + omega2 P2 = P3 (char 2: minus = plus)
    for o1 in range(F.q):
        for o2 in range(F.q):
            if add(scal(F, o1, P1), scal(F, o2, P2)) == P3: return [o1, o2, w3]
    return None

def sq_tensor(F, P, g, c=1):
    # c * P (x) P (x) g, flattened (27 entries)
    return [F.mul(c, F.mul(F.mul(P[i], P[j]), g[k])) for i in range(3) for j in range(3) for k in range(3)]

def proportional(F, u, v):
    return rank(F, [u, v]) <= 1

def ratio(F, u, v):
    # u = r v, v != 0
    for a, b in zip(u, v):
        if b: return F.div(a, b)

def affine_points_on(F, n, avoid=()):
    pts = []
    for x in range(F.q):
        for y in range(F.q):
            P = [1, x, y]
            if dot(F, n, P) == 0 and all(dot(F, m, P) != 0 for m in avoid): pts.append(P)
    return pts

def rand_normal(F, through=None):
    while True:
        n = [F.r() for _ in range(3)]
        if (n[1] or n[2]) and (through is None or dot(F, n, through) == 0): return n

def far_vector(F, n, pts):
    om = nullvec3(F, *pts)
    nu = frob(F, n)
    w = [0] * 27
    for o, P in zip(om, pts): w = add(w, sq_tensor(F, P, nu, o))
    return w, om, nu

def transport(F, nH, om, pts, nu, inverse=True):
    u = [0] * 27
    for o, P in zip(om, pts):
        s = dot(F, nH, P)
        u = add(u, sq_tensor(F, P, nu, F.mul(o, F.inv(s) if inverse else s)))
    return u

stats = {}
def bump(k, ok):
    a = stats.setdefault(k, [0, 0]); a[0] += 1; a[1] += int(ok)

def check_A(F, trials):
    for t in range(trials):
        nL = rand_normal(F); nH = rand_normal(F)
        if t % 4 == 0:  # force Q at infinity: parallel lines
            nH = [F.r(), nL[1], nL[2]]
        if proportional(F, nL, nH): continue
        pts = affine_points_on(F, nL, avoid=[nH])
        if len(pts) < 3: continue
        pts = random.sample(pts, 3)
        w, om, nu = far_vector(F, nL, pts)
        Q = cross(F, nL, nH)
        # pi_0 w = sum omega_i P_i (x) nu = 0, trace = 0
        pi0 = [0, 0, 0]
        for o, P in zip(om, pts): pi0 = add(pi0, scal(F, o, P))
        bump('A0 pi_0 w = 0', pi0 == [0, 0, 0])
        u = transport(F, nH, om, pts, nu)
        QQ = sq_tensor(F, Q, nu)
        bump('A1 ZA2 inverse: u in F^x Q^2 nu_L' + (' (Q far)' if Q[0] == 0 else ''),
             any(u) and proportional(F, u, QQ))
        # pi_{n_H} u = 0
        piH = [0] * 9
        for o, P in zip(om, pts):
            s = F.mul(o, F.inv(dot(F, nH, P)))
            c = F.mul(s, dot(F, nH, P))
            for i in range(3):
                for k in range(3): piH[3 * i + k] ^= F.mul(c, F.mul(P[i], nu[k]))
        bump('A2 pi_{n_H} u = 0', not any(piH))
        # controls
        uf = transport(F, nH, om, pts, nu, inverse=False)
        bump('A3 control forward A_n: pure Q^2 nu_L' + (' (Q far: expected always)' if Q[0] == 0 else ' (Q affine: expected rarely)'), proportional(F, uf, QQ))
        omr = [F.rnz() for _ in range(3)]
        ur = transport(F, nH, omr, pts, nu)
        bump('A4 control random omega: pure Q^2 nu_L (expected rarely)', proportional(F, ur, QQ))

def check_B(F, trials):
    for t in range(trials):
        Q = [F.r() for _ in range(3)]
        if not any(Q): continue
        if t % 3 == 0: Q[0] = 0
        if not any(Q): continue
        nL = rand_normal(F, Q); nM = rand_normal(F, Q)
        if proportional(F, nL, nM): continue
        pL = [P for P in affine_points_on(F, nL) if dot(F, nM, P) != 0]
        pM = [P for P in affine_points_on(F, nM) if dot(F, nL, P) != 0]
        if len(pL) < 3 or len(pM) < 3: continue
        pL = random.sample(pL, 3); pM = random.sample(pM, 3)
        wL, oL, nuL = far_vector(F, nL, pL)
        wM, oM, nuM = far_vector(F, nM, pM)
        QL = sq_tensor(F, Q, nuL); QM = sq_tensor(F, Q, nuM)
        etaL = ratio(F, transport(F, nM, oL, pL, nuL), QL)
        etaM = ratio(F, transport(F, nL, oM, pM, nuM), QM)
        cL, cM = F.rnz(), F.rnz()
        lhs = F.div(F.mul(cL, etaL), F.mul(cM, etaM))
        hits, wrong_sq, wrong_inv, fwd_hits = [], 0, 0, 0
        for a in range(1, F.q):
            b = 1
            nH = add(scal(F, a, nL), scal(F, b, nM))
            nuH = frob(F, nH)
            bump('B0 nu_H = a^2 nu_L + b^2 nu_M', nuH == add(scal(F, F.mul(a, a), nuL), scal(F, F.mul(b, b), nuM)))
            bump('B0c control nu_H = a nu_L + b nu_M (expected rarely)',
                 nuH == add(scal(F, a, nuL), scal(F, b, nuM)))
            uH = add(scal(F, cL, transport(F, nH, oL, pL, nuL)), scal(F, cM, transport(F, nH, oM, pM, nuM)))
            za9 = add(scal(F, F.div(F.mul(cL, etaL), b), QL), scal(F, F.div(F.mul(cM, etaM), a), QM))
            bump('B1 ZA9 formula', uH == za9)
            inUH = proportional(F, uH, sq_tensor(F, Q, nuH))
            if inUH: hits.append(a)
            bump('B2 ZA10: u_H in F Q^2 nu_H  <=>  a/b = c_L eta_L/(c_M eta_M)', inUH == (lhs == F.div(a, b)))
            if inUH != (lhs == F.mul(F.div(a, b), F.div(a, b))): wrong_sq += 1
            if inUH != (lhs == F.div(b, a)): wrong_inv += 1
            uf = add(scal(F, cL, transport(F, nH, oL, pL, nuL, False)), scal(F, cM, transport(F, nH, oM, pM, nuM, False)))
            if proportional(F, uf, sq_tensor(F, Q, nuH)): fwd_hits += 1
        bump('B3 exactly one (a:b) with ab != 0', len(hits) == 1)
        bump('B4 control ratio (a/b)^2 disagrees somewhere (expected often)', wrong_sq > 0)
        bump('B5 control ratio b/a disagrees somewhere (expected often)', wrong_inv > 0)
        bump('B6 control forward A_n: some (a:b) gives F Q^2 nu_H' + (' (Q far: needs a cube, see text)' if Q[0] == 0 else ' (Q affine: expected rarely)'), fwd_hits > 0)
        if Q[0] == 0: bump('B7 Q far, forward A_n: number of hits in {0, 1, 3}', fwd_hits in (0, 1, 3))

def pair_row(F, a, b, lam):
    n = cross(F, a, b); nu = frob(F, n)
    return [F.mul(lam, F.mul(x, y)) for x in a + b for y in nu], n

def rand_frame(F, through=None):
    while True:
        a = [F.r() for _ in range(3)]; b = [F.r() for _ in range(3)]
        if through is not None:
            a = through[:] if random.random() < 0.5 else a
            # force the line to contain `through`
            n = cross(F, a, b)
            if not any(n): continue
            if dot(F, n, through) != 0: continue
        n = cross(F, a, b)
        if any(n): return a, b

def check_C(F, trials):
    for t in range(trials):
        conc = (t % 2 == 0)
        Q = None
        if conc:
            Q = [F.r() for _ in range(3)]
            if not any(Q): continue
        fr = [rand_frame(F, Q) for _ in range(3)]
        rows, ns = [], []
        for a, b in fr:
            r, n = pair_row(F, a, b, F.rnz()); rows.append(r); ns.append(n)
        if any(proportional(F, ns[i], ns[j]) for i in range(3) for j in range(i + 1, 3)): continue
        tag = 'concurrent (nu rank 2)' if conc else 'random'
        if conc: bump('C0 concurrent: rank of nu equals 2', rank(F, [frob(F, n) for n in ns]) == 2)
        bump('C1 Hilfssatz, three pair rows independent, ' + tag, rank(F, rows) == 3)
    # control: q-rows a (x) nu alone, with common frame point a = Q on three concurrent lines
    for t in range(trials // 2):
        Q = [F.r() for _ in range(3)]
        if not any(Q): continue
        ns, qrows, prow = [], [], []
        while len(ns) < 3:
            b = [F.r() for _ in range(3)]
            n = cross(F, Q, b)
            if not any(n) or any(proportional(F, n, m) for m in ns): continue
            ns.append(n); nu = frob(F, n)
            qrows.append([F.mul(x, y) for x in Q for y in nu])
            prow.append(pair_row(F, Q, b, 1)[0])
        bump('C2 control q-rows with common a: dependent (expected always)', rank(F, qrows) < 3)
        bump('C3 same triple, pair rows independent', rank(F, prow) == 3)

def check_D():
    res = {}
    for b in range(0, 5):
        n1 = 9 - 2 * b
        verts = ['2'] * b + ['1'] * n1
        V = len(verts)
        cap = sum(4 if v == '2' else 1 for v in verts)
        if cap < 14:
            res[b] = 'capacity %d < 14' % cap; continue
        # edges among 2-blocks, and 2-block to 1-block (1-1 edges use two capacity-1 vertices; include them)
        edges = [(i, j) for i in range(V) for j in range(i + 1, V)]
        found, k4p = 0, 0
        # enumerate edge sets of size 7 respecting degree bounds, with symmetry reduction: 1-blocks are interchangeable
        def rec(start, chosen, deg):
            nonlocal found, k4p
            if len(chosen) == 7:
                found += 1
                two = [e for e in chosen if verts[e[0]] == '2' and verts[e[1]] == '2']
                if b == 4 and len(two) == 6: k4p += 1
                return
            for idx in range(start, len(edges)):
                i, j = edges[idx]
                if deg[i] < (4 if verts[i] == '2' else 1) and deg[j] < (4 if verts[j] == '2' else 1):
                    deg[i] += 1; deg[j] += 1
                    rec(idx + 1, chosen + [edges[idx]], deg)
                    deg[i] -= 1; deg[j] -= 1
        rec(0, [], [0] * V)
        res[b] = 'graphs with 7 edges: %d, of type K4 + pendant: %d' % (found, k4p)
    return res

def check_E(N=6):
    sets = [frozenset(s) for s in itertools.combinations(range(N), 2)]
    bad = 0; tri = 0
    for fam in itertools.combinations(sets, 4):
        if all(len(x & y) == 1 for x, y in itertools.combinations(fam, 2)):
            if not frozenset.intersection(*fam): bad += 1
    for fam in itertools.combinations(sets, 3):
        if all(len(x & y) == 1 for x, y in itertools.combinations(fam, 2)) and not frozenset.intersection(*fam): tri += 1
    return bad, tri

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 20261209)
    for m in (2, 3, 4):
        F = GF(m)
        check_A(F, 300); check_B(F, 120); check_C(F, 300)
        print('GF(%d)' % F.q)
        for k in sorted(stats): print('  %-78s %5d / %5d' % (k, stats[k][1], stats[k][0]))
        stats.clear()
    print('(D) ZA5 graph count:')
    for b, s in check_D().items(): print('  b = %d: %s' % (b, s))
    bad, tri = check_E()
    print('(E) ZA6: four distinct pairwise intersecting 2-sets of {0..5} without common element: %d' % bad)
    print('    control: three such 2-sets without common element (triangles): %d' % tri)
```

Rohausgabe von `python3 -I za_check.py` (Startwert 20261209):

```
GF(4)
  A0 pi_0 w = 0                                                                    265 /   265
  A1 ZA2 inverse: u in F^x Q^2 nu_L                                                184 /   184
  A1 ZA2 inverse: u in F^x Q^2 nu_L (Q far)                                         81 /    81
  A2 pi_{n_H} u = 0                                                                265 /   265
  A3 control forward A_n: pure Q^2 nu_L (Q affine: expected rarely)                  0 /   184
  A3 control forward A_n: pure Q^2 nu_L (Q far: expected always)                    81 /    81
  A4 control random omega: pure Q^2 nu_L (expected rarely)                          23 /   265
  B0 nu_H = a^2 nu_L + b^2 nu_M                                                    261 /   261
  B0c control nu_H = a nu_L + b nu_M (expected rarely)                              87 /   261
  B1 ZA9 formula                                                                   261 /   261
  B2 ZA10: u_H in F Q^2 nu_H  <=>  a/b = c_L eta_L/(c_M eta_M)                     261 /   261
  B3 exactly one (a:b) with ab != 0                                                 87 /    87
  B4 control ratio (a/b)^2 disagrees somewhere (expected often)                     62 /    87
  B5 control ratio b/a disagrees somewhere (expected often)                         62 /    87
  B6 control forward A_n: some (a:b) gives F Q^2 nu_H (Q affine: expected rarely)     0 /    46
  B6 control forward A_n: some (a:b) gives F Q^2 nu_H (Q far: needs a cube, see text)    10 /    41
  B7 Q far, forward A_n: number of hits in {0, 1, 3}                                41 /    41
  C0 concurrent: rank of nu equals 2                                                58 /    58
  C1 Hilfssatz, three pair rows independent, concurrent (nu rank 2)                 58 /    58
  C1 Hilfssatz, three pair rows independent, random                                127 /   127
  C2 control q-rows with common a: dependent (expected always)                     148 /   148
  C3 same triple, pair rows independent                                            148 /   148
GF(8)
  A0 pi_0 w = 0                                                                    289 /   289
  A1 ZA2 inverse: u in F^x Q^2 nu_L                                                203 /   203
  A1 ZA2 inverse: u in F^x Q^2 nu_L (Q far)                                         86 /    86
  A2 pi_{n_H} u = 0                                                                289 /   289
  A3 control forward A_n: pure Q^2 nu_L (Q affine: expected rarely)                  0 /   203
  A3 control forward A_n: pure Q^2 nu_L (Q far: expected always)                    86 /    86
  A4 control random omega: pure Q^2 nu_L (expected rarely)                          10 /   289
  B0 nu_H = a^2 nu_L + b^2 nu_M                                                    742 /   742
  B0c control nu_H = a nu_L + b nu_M (expected rarely)                             106 /   742
  B1 ZA9 formula                                                                   742 /   742
  B2 ZA10: u_H in F Q^2 nu_H  <=>  a/b = c_L eta_L/(c_M eta_M)                     742 /   742
  B3 exactly one (a:b) with ab != 0                                                106 /   106
  B4 control ratio (a/b)^2 disagrees somewhere (expected often)                     88 /   106
  B5 control ratio b/a disagrees somewhere (expected often)                         88 /   106
  B6 control forward A_n: some (a:b) gives F Q^2 nu_H (Q affine: expected rarely)     0 /    60
  B6 control forward A_n: some (a:b) gives F Q^2 nu_H (Q far: needs a cube, see text)    46 /    46
  B7 Q far, forward A_n: number of hits in {0, 1, 3}                                46 /    46
  C0 concurrent: rank of nu equals 2                                               100 /   100
  C1 Hilfssatz, three pair rows independent, concurrent (nu rank 2)                100 /   100
  C1 Hilfssatz, three pair rows independent, random                                144 /   144
  C2 control q-rows with common a: dependent (expected always)                     150 /   150
  C3 same triple, pair rows independent                                            150 /   150
GF(16)
  A0 pi_0 w = 0                                                                    289 /   289
  A1 ZA2 inverse: u in F^x Q^2 nu_L                                                217 /   217
  A1 ZA2 inverse: u in F^x Q^2 nu_L (Q far)                                         72 /    72
  A2 pi_{n_H} u = 0                                                                289 /   289
  A3 control forward A_n: pure Q^2 nu_L (Q affine: expected rarely)                  0 /   217
  A3 control forward A_n: pure Q^2 nu_L (Q far: expected always)                    72 /    72
  A4 control random omega: pure Q^2 nu_L (expected rarely)                           1 /   289
  B0 nu_H = a^2 nu_L + b^2 nu_M                                                   1650 /  1650
  B0c control nu_H = a nu_L + b nu_M (expected rarely)                             110 /  1650
  B1 ZA9 formula                                                                  1650 /  1650
  B2 ZA10: u_H in F Q^2 nu_H  <=>  a/b = c_L eta_L/(c_M eta_M)                    1650 /  1650
  B3 exactly one (a:b) with ab != 0                                                110 /   110
  B4 control ratio (a/b)^2 disagrees somewhere (expected often)                    108 /   110
  B5 control ratio b/a disagrees somewhere (expected often)                        108 /   110
  B6 control forward A_n: some (a:b) gives F Q^2 nu_H (Q affine: expected rarely)     0 /    68
  B6 control forward A_n: some (a:b) gives F Q^2 nu_H (Q far: needs a cube, see text)    11 /    42
  B7 Q far, forward A_n: number of hits in {0, 1, 3}                                42 /    42
  C0 concurrent: rank of nu equals 2                                               124 /   124
  C1 Hilfssatz, three pair rows independent, concurrent (nu rank 2)                124 /   124
  C1 Hilfssatz, three pair rows independent, random                                150 /   150
  C2 control q-rows with common a: dependent (expected always)                     150 /   150
  C3 same triple, pair rows independent                                            150 /   150
(D) ZA5 graph count:
  b = 0: capacity 9 < 14
  b = 1: capacity 11 < 14
  b = 2: capacity 13 < 14
  b = 3: graphs with 7 edges: 0, of type K4 + pendant: 0
  b = 4: graphs with 7 edges: 4, of type K4 + pendant: 4
(E) ZA6: four distinct pairwise intersecting 2-sets of {0..5} without common element: 0
    control: three such 2-sets without common element (triangles): 20
```
