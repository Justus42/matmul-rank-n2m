Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-lambda-rho3.md` (A₉, u_Ω = 7, dim D = 1, ρ = 3, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (kurz LR). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-lambda-rho3.md`. Kürzel wie in LR (Pfade relativ zu `erkundung/char2-allgemein/`): OR = `claude/opus-gegenlesung-a9-rho3.md`, FP = `claude/chatgpt-a9-f12-pol.md`, G = `claude/chatgpt-gegenlesung-fable-a9-hebel.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`, RE = `claude/chatgpt-a9-rho3-ersatz.md`.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. §1: G §2 ohne ρ; Reduktion auf K₄ und K₅ ohne Matching | trägt | Keine Korrektur. G §2 benutzt nur die drei Markierungen auf Λ (DQ-Tabelle, Zeile „nichtdefekt“, ρ-frei), Frobeniusinjektivität und kubische Unisolvenz. FP1 bis FP4 und FP8 habe ich Schritt für Schritt nachgerechnet; keiner benutzt ρ. Übernommen und nicht nachgeprüft bleibt der FE-Eingang [a_L] kein Y-Punkt, auf dem FL ruht. |
| 2. LR3 und §2.1 | trägt | Ergänzen: „kein Knoten ist Ziel“ folgt, weil sonst drei Knoten auf der Kantengeraden lägen. Die Kostenschranke braucht j_Z ≤ dim X_Z, das folgt aus der Richtungsverschiedenheit. 10 + 8 = 18 > 17 ist richtig. §2.1 benutzt ρ nicht. |
| 3. §2.2: Markierungen in K, LR4 bis LR6 | trägt | Ergänzen, als fehlender Satz für LR6: W₁⊗W₁ ∩ W₂⊗W₂ = (W₁∩W₂)⊗(W₁∩W₂). Daraus folgt Γ²(ker n_L) ∩ Γ²(ker n_H) = F·Q_L². Dass v_L^H in U_L liegt, folgt, weil A_{n_H}^{−1} auf jedem Block als Skalar wirkt. Die Inversion ist wesentlich: Mit A_{n_H} statt A_{n_H}^{−1} entsteht nur bei H ∥ L ein reiner Tensor (Gegenkontrolle im Rechenblock). |
| 4. LR7 | trägt | Keine Korrektur. dim W_H = 8, weil tr(Q²⊗g) = ⟨Q^[2], g⟩ auf dem neundimensionalen Raum nicht verschwindet. X_H ⊆ W_H, span(v^H) ⊆ X_K, K ∩ H = ∅, also 6 + d_H ≤ 8. |
| 5. LR8, LR9 | trägt | Keine Korrektur. Die drei Q_L sind verschieden, weil der gemeinsame Endknoten in K und daher nicht auf H liegt. Die projizierten Blöcke auf H liegen auf der Quartiklinie, weil ν_H ∈ (P^[2])^⊥ für P ∈ H. Q_L im Unendlichen und Q_L als Y-Punkt sind abgedeckt. Dass K₂(γ_A) ≠ 0 und dass h_H(γ_A) ein reiner Tensor ist, wird nicht gebraucht, nur die letzte Richtung ν_H. |
| 6. LR10 und Restfälle | trägt | Ergänzen: Der Schluss ist ρ-frei. Er ersetzt den 𝒞-Schritt von FP §1.3 für jedes ρ, nicht nur für ρ = 3. Bei ρ = 3 bleiben genau die (r, t, e) mit r ≤ 7, t ≥ 1, e ≤ 2 und r + t + e = 10, das sind 24 Tripel. Mit t = 1 bleibt nur (7, 1, 2). Weitere Einschränkungen werden hier nicht hergeleitet. |
| Rechenblock | keine Abweichung | LR6, LR7 und die Quartikaussage aus LR9 an zufälligen K₄-Spielkonfigurationen über GF(4) und GF(8), mit Q_L im Unendlichen und mit Q_L als Blockpunkt auf H. Dazu zwei Gegenkontrollen (Anhang). |

**hergeleitet (Prosa)** — Gesamturteil: Ich habe in LR keinen Schlussfehler gefunden. Alle sechs Kontrollpunkte tragen, im übernommenen Rahmen (SC/FE, FL, EI, DQ C7 bis C13, FP1 bis FP8). Zwei kleine Begründungen ergänze ich: die Schnittformel für LR6 und die Kostenungleichung bei LR3. Bemerkenswert ist, dass der neue K₄-Ausschluss ρ nicht benutzt. Er braucht nur eine defekte Gerade H mit K ∩ H = ∅. Das passt zu FP9, das bei ρ ≤ 2 dieselben Graphen auf anderem Weg ausschließt, und ist kein Widerspruch. Die übernommenen Eingänge prüfe ich nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `12427c02a3bb950898e6a27afcee25a3041e22a9`. Gelesen: `CLAUDE.md`, Auftrag, LR ganz (Blob `dd41799f`), OR Übersicht und §5 (Blob `412e16f5`), FP §§0–2.3 (Blob `ab06708c`), G §1 und §2 (Blob `b952bf60`), DQ §0, §2, §3 bis (C19) (Blob `d4f2451e`), RE §§0–2.2 (Blob `9ce2f048`). G §1 und DQ §0 habe ich wegen FL, EI und der Begriffe zusätzlich gelesen. FP §3 habe ich nicht gelesen, weil LR es nicht benutzt. Nicht geöffnet: AS, DQ §5.1, gesperrte Dateien.

**hergeleitet (Prosa)** — Kein Subagent, kein Fremdmodell, ein Rechenblock von wenigen Sekunden. Außer `CLAUDE.md` wurde mir kein Projektgedächtnis und kein Prüfvermerk eingeblendet.

## 1. Kontrollpunkt 1: §1

**hergeleitet (Prosa)** — G §2 benutzt: (a) jede L ∈ Λ hat genau drei Markierungen, und alle drei Blockkomponenten von ω_L sind nichtnullig (G §1, Lagrange-Darstellung mit b₀ ≠ β_j). Das folgt aus der Zeile „nichtdefekt, regulär: m_L = 3“ der DQ-Tabelle, und diese folgt aus (C10) mit dim(U_L ∩ X_L) = 3. Dafür reicht A_{n_L}z_L = 0, ρ wird nicht gebraucht. (b) Je zwei Beiträge an einem Punkt sind richtungsverschieden. (c) Höchstens vier Geraden gehen durch einen Punkt. (d) Die Zählung 3s ≤ Σ binom(j_P, 2) ≤ binom(s, 2) mit j_P ∈ {3, 4}. Keiner dieser Schritte berührt K₂, k oder ρ. **Charakteristik 2:** Bei (b) wird benutzt: Aus n_L^[2] = c·n_H^[2] folgt, dass c ein Quadrat d² ist (Quotient zweier Quadrate an einer Koordinate mit n_{H,i} ≠ 0), also (n_L + d·n_H)^[2] = 0 und n_L = d·n_H. Das gilt auch über nicht perfekten Körpern.

**hergeleitet (Prosa)** — FP1 bis FP4 habe ich nachgerechnet. Eine Paarrelation c liefert Σc_L v_L, Σc_L ẑ_L ∈ D = Fk, also Σc_LΨ_L = ℓK₂ mit deg ℓ ≤ 1. Mit FL folgt FP1. Bei unabhängigen w_L ergibt der x³-Koeffizient Σc_L w_L = A·k mit A ≠ 0. Daraus folgt K₂ ∈ span(w_L)[x]. Der Koeffizientenvergleich gibt c_Lψ̃_L = A(x+β₀)g_L, also ist β₀ eine Nullstelle jedes ψ̃_L. Das ist FP2. FP3 folgt blockweise aus EI. Am Ziel heben sich die Faktoren auf, an einem Nebenziel bleibt (τ+β₀)(x+σ). FP4: Die Grade der Knoten sind 3 oder 4, es gibt höchstens ⌊2s/3⌋ Knoten. Für s = 6 bleibt nur K₄, für s = 7 nichts, für s = 8 nur die Gradfolge (4,3,3,3,3). Dort fehlt jedem Grad-drei-Knoten genau eine Kante, also ein Matching aus zwei Kanten. Keiner dieser Schritte benutzt ρ.

**hergeleitet (Prosa)** — FP8 (abhängige w_L, s = 7, 8): Minimalität gibt Rang s − 1 der Paare, also auch der w_L modulo Fk. Bei Abhängigkeit liegt k nicht im Spann, also ℓ = 0. Der Kern ist eindimensional, daraus folgt ψ̃_L = p_* für alle L. Die Zählung 3A + 4B = 3s, 3A + 6B ≤ binom(s, 2) gibt B = 0. Jeder Punkt hat dann genau drei Richtungen, ist ein Zweierblock und hat skalare Operatoren. Also hat er auf allen drei Geraden denselben Parameter, und 3 ∤ s ergibt den Widerspruch. Auch hier kommt ρ nicht vor. **Urteil:** trägt. Die Reduktion auf K₄ (s = 6) und K₅ ohne zwei disjunkte Kanten (s = 8) mit unabhängigen Fernvektoren gilt bei ρ = 3.

**übernommen (Quelle)** — FL selbst ruht auf dem FE-Eingang [a_L] kein Y-Punkt (G §1 verweist auf DQ §5.1). Diesen Eingang habe ich nicht gelesen. LR, FP und RE übernehmen ihn als Rahmen.

## 2. Kontrollpunkt 2: LR3 und §2.1

**hergeleitet (Prosa)** — Keine drei Knoten sind kollinear. In beiden Graphen gibt es unter je drei Knoten mindestens zwei Kanten. Im K₅ ohne {BC, DE} enthält das Tripel {B, C, X} die Kanten BX und CX. Zwei verschiedene Kanten sind verschiedene Geraden aus S. Wäre ein Knoten R Ziel der Kante PQ, lägen P, Q, R auf der Kantengeraden. Also ist kein Ziel ein Knoten. An einem Ziel Z tragen in k = Σu_L w_L daher nur Zielinzidenzen bei. Geraden aus S, die Z unmarkiert enthalten, haben dort keine Komponente. Zwei Kanten mit demselben Ziel haben disjunkte Endpunkte, sonst stimmten die Geraden überein. Also j_Z ≤ 2. Eine oder zwei nichtnullige, richtungsverschiedene Komponenten geben k_Z ≠ 0. Das ist LR3.

**hergeleitet (Prosa)** — Kosten: Die j_Z Richtungen Z²⊗ν_L liegen in X_Z und sind unabhängig, also dim X_Z ≥ j_Z. Summiert ergibt sich Σ_Z dim X_Z ≥ Σ_Z j_Z = s, denn jede Gerade hat genau ein Ziel. Die Zielblöcke sind von den Knotenblöcken verschieden, und jeder Knoten ist ein Zweierblock. Beim K₅ ohne Matching: 2·5 + 8 = 18 > 17 = dim V. **Urteil:** trägt. Der Schluss benutzt weder ρ noch K₂(β₀) noch den Status des Grad-vier-Knotens. Beim K₄ gibt dieselbe Rechnung nur 8 + 6 = 14 ≤ 17. Deshalb ist dort ein anderer Schluss nötig.

## 3. Kontrollpunkt 3: §2.2

**hergeleitet (Prosa)** — k_P ≠ 0 an jedem K₄-Knoten: An P liegen genau drei Kanten, P ist auf keiner von ihnen Ziel. Mit u_Q = a′_{PQ}(w_{PQ})_P gilt k_P = Σu_Q. FP3 an P gibt mit τ_{PQ,P} = γ_Q und σ_{PQ,P} = γ_P die Relation Σ(γ_Q+β₀)u_Q = 0. Drei paarweise richtungsverschiedene Vektoren in Dimension zwei haben einen eindimensionalen Relationsraum. (1,1,1) und (γ_Q+β₀) sind nicht proportional, weil die drei Nachbarn paarweise benachbart sind und daher paarweise verschiedene γ haben. Also k_P ≠ 0. Mit LR3 liegen alle 4 + 6 Markierungen in K, und w_L ∈ X_K für alle sechs L. Zusätzlich gilt K = Knoten ∪ Ziele.

**hergeleitet (Prosa)** — LR4: K ∩ H = ∅ (DQ C13), also ist A_{n_H} auf X_K invertierbar, und auf X_P wirkt es als Skalar n_H(P). Deshalb ist v_L^H = Σ_j c_j n_H(P_j)^{−1} P_j²⊗ν_L, wenn w_L = Σ_j c_j P_j²⊗ν_L. Insbesondere liegt v_L^H in U_L = Γ²(ker n_L)⊗Fν_L, in X_K und in V. Die sechs v_L^H sind unabhängig.

**hergeleitet (Prosa)** — LR5: Auf V gilt π₀A_n = π_n, denn jedes Element von X_P ist eine Summe von P⊗P⊗g mit P₀ = 1, und es gilt π₀(n(P)P⊗P⊗g) = n(P)P⊗g = π_n(P⊗P⊗g). π₀w_L = 0 gilt, weil ω_L = λF_L²⊗ν_L mit F_L = b₀a + b und F_{L,0} = 0. **Charakteristik 2:** b₀·1 + b₀ = 0. Also π_{n_H}v_L^H = 0. Mit der Symmetrie der ersten zwei Faktoren folgt v_L^H ∈ (ker n_H ⊗ ker n_H ⊗ F³).

**hergeleitet (Prosa)** — LR6, fehlender Satz: Für Unterräume W₁, W₂ gilt W₁⊗W₁ ∩ W₂⊗W₂ = (W₁∩W₂)⊗(W₁∩W₂). Man wählt dazu eine Basis von W₁ + W₂, die Basen von W₁∩W₂, W₁ und W₂ fortsetzt, und liest die Koeffizienten ab. Mit W₁ = ker n_L, W₂ = ker n_H, W₁∩W₂ = FQ_L folgt v_L^H ∈ FQ_L⊗Q_L⊗ν_L, nichtnullig. Das ist LR6. Q_L darf Q_{L,0} = 0 haben. **Charakteristik 2:** Γ² ist hier der Raum der symmetrischen Tensoren. Er wird von den Quadraten P⊗P erzeugt, denn (e₁+e₂)⊗(e₁+e₂) − e₁⊗e₁ − e₂⊗e₂ = e₁⊗e₂ + e₂⊗e₁. Drei verschiedene projektive Punkte geben eine Basis (Vandermonde).

**hergeleitet (Prosa)** — Einordnung: LR6 ist eine Partialbruch-Identität auf L. Sei Σc_j P_j² = F_L² mit affinen P_j und F_L im Unendlichen. Dann ist Σc_j ℓ(P_j)^{−1}P_j² für jede Linearform ℓ, die auf den P_j nicht verschwindet, ein Vielfaches des Quadrats der Nullstelle von ℓ auf L. Die Inversion ist wesentlich. Σc_j ℓ(P_j)P_j² ist im Rechenblock nur bei H ∥ L rein, dann ist Q_L = F_L. **Urteil:** trägt.

## 4. Kontrollpunkt 4: LR7

**hergeleitet (Prosa)** — Γ²(ker n_H)⊗F³ hat Dimension 3·3 = 9. Auf diesem Raum ist tr(Q²⊗g) = Σ_i Q_i²g_i = ⟨Q^[2], g⟩. Für Q ∈ ker n_H, Q ≠ 0, ist Q^[2] ≠ 0, also gibt es g mit tr ≠ 0. tr hat dort Rang eins, also dim W_H = 8. X_P = P²⊗G_P mit P ∈ H liegt in Γ²(ker n_H)⊗F³ und in V, also X_H ⊆ W_H. span(v^H) ⊆ X_K und X_K ∩ X_H = 0 wegen der inneren direkten Blocksumme und K ∩ H = ∅. Folglich 6 + d_H ≤ 8. **Urteil:** trägt. LR7 gilt für jede defekte Gerade H, sobald eine K₄-Relation existiert. Es benutzt weder Regularität noch Unmarkiertheit von H.

## 5. Kontrollpunkt 5: LR8 und LR9

**hergeleitet (Prosa)** — LR8: Aus LR1 und LR2 ist der Faktor der Kante PQ gleich (x+γ_P)(x+γ_Q). Bei x = γ_A verschwinden genau die drei Kanten durch A. Die Faktoren der Dreieckskanten sind nichtnullig, weil die vier γ paarweise verschieden sind (K₄, LR2). Dass die Summe nicht null ist, wird später nicht gebraucht.

**hergeleitet (Prosa)** — LR9: Aus A_{n_H}z_H = s_H k und [A_{n_H}, M(x)] = 0 folgt A_{n_H}h_H(x) = s_H K₂(x). Für P ∉ H ist n_H(P) ≠ 0, also h_{H,P} = s_H K_{2,P}/n_H(P). Für P ∉ K ist K_{2,P} = M_P k_P = 0. Also h_H(γ_A) = h^in + s_H(A_{n_H}|_{X_K})^{−1}K₂(γ_A), und mit LR8 und LR6 folgt LR9 mit b_L ≠ 0. Die drei Q_L des Dreiecks BCD sind verschieden. Zwei Dreieckskanten, etwa BC und CD, schneiden sich nur in C. Fiele Q_BC = Q_CD, wäre das C, aber C ∈ K und K ∩ H = ∅.

**hergeleitet (Prosa)** — Quartikprojektion: Die linke Seite λ_H(γ_A a_H + b_H)²⊗ν_H verschwindet modulo Fν_H. Für jeden projektiven Punkt P von H gilt ⟨ν_H, P^[2]⟩ = n_H(P)² = 0. **Charakteristik 2:** Das ist die Frobeniusidentität (Σn_iP_i)² = Σn_i²P_i². Also ν_H ∈ (P^[2])^⊥, und das Bild von P²⊗(P^[2])^⊥ modulo Fν_H ist eine Linie, die Quartik-Auswertungsrichtung bei P (DQ C10). Dorthin fallen die projizierten X_P mit P ∈ H und ebenso die Terme b_L Q_L²⊗ν_L, denn ⟨ν_L, Q_L^[2]⟩ = n_L(Q_L)² = 0. Der Term ist nach der Projektion nichtnullig, weil ν_L ∉ Fν_H. Nach LR7 gibt es höchstens zwei Blockpunkte auf H, insgesamt also höchstens fünf verschiedene Punkte. Deren Richtungen sind unabhängig (DQ C10, auch im Unendlichen). Mindestens ein Q_L ist kein Blockpunkt, und dort steht ein einzelner nichtnulliger Beitrag. Widerspruch.

**hergeleitet (Prosa)** — Sonderfälle: Liegt Q_L im Unendlichen, ist es kein Blockpunkt. Der Beitrag bleibt, und die Interpolation gilt auch am Fernpunkt. Fällt Q_L mit einem Blockpunkt zusammen, werden die Beiträge dort zusammengefasst und können sich aufheben. Bei höchstens zwei Blockpunkten bleibt aber ein Q_L frei. Bei d_H = 0 ist der Schluss trivial. Ohne LR7 bricht der Schluss: Bei sechs Punkten sind die Quartikrichtungen abhängig, und der Rechenblock findet dann stets Lösungen mit allen b_L ≠ 0. LR7 ist also echt nötig. **Urteil:** trägt.

## 6. Kontrollpunkt 6: LR10 und Restfälle

**hergeleitet (Prosa)** — r ≥ 8: Acht Λ-Paare in dem siebendimensionalen U′ sind abhängig. Man wählt eine Relation mit minimalem Träger S, |S| ≤ 8. Nach §1 sind die w_L unabhängig: für s ≤ 6 nach G §2, für s = 7, 8 nach FP8, das Minimalität braucht. Nach FP4 ist der Graph K₄ oder K₅ ohne Matching, und beide sind ausgeschlossen. Also r ≤ 7. Bei r ≤ 7 hat eine minimale Relation in R ∩ F^Λ höchstens sieben Elemente, wäre also ein K₄. Also R ∩ F^Λ = 0. Daraus folgt: Die Λ-Paare sind unabhängig, die w_L sind modulo Fk unabhängig (über Bv_L = (0, q_L, p_L)), R → F^{Ω∖Λ} ist injektiv, und bei r = 7 (t + e = 3) ist es ein Isomorphismus.

**hergeleitet (Prosa)** — Restfälle bei ρ = 3. Eingänge: t ≥ 1 (DQ §3), defekte Ausnahmegeraden sind unmöglich (DQ-Tabelle), nichtdefekte Ausnahmegeraden gibt es höchstens zwei (24 − 6 > 17), r ≤ 7 (LR10). Es bleiben genau die Tripel

- e = 0: (r, 10 − r, 0) für r = 0, …, 7, also t ≥ 3;
- e = 1: (r, 9 − r, 1) für r = 0, …, 7, also t ≥ 2;
- e = 2: (r, 8 − r, 2) für r = 0, …, 7, also t ≥ 1.

Das sind 24 Tripel. Weggefallen sind genau (9,1,0), (8,1,1) und (8,2,0). Mit t = 1 bleibt nur (7,1,2), wie OR §5 vorhergesagt hat. Weitere Schranken an t oder r habe ich nicht hergeleitet. AS (|K| ≥ 6) habe ich nicht gelesen.

**hergeleitet (Prosa)** — ρ-Unabhängigkeit: §2.1 und §§2.2–2.4 benutzen ρ nirgends. Gebraucht werden nur eine defekte Gerade (t ≥ 1) und K ∩ H = ∅. Damit liefert LR einen zweiten Ausschluss der beiden Graphen auch für ρ ≤ 2, neben FP §1.3. Das ist eine Konsistenzprobe und keine Ausweitung: FP9 gilt dort schon.

**offen** — Bei r ≤ 7 bleiben die gemischten Relationen mit Trägern außerhalb Λ (Kompensation auf K, RE §3) unberührt, wie LR §3 selbst sagt. LR10 behauptet keinen Gesamtausschluss von ρ = 3 und ich auch nicht.

**Urteil:** trägt. LR §3 nennt nur die drei weggefallenen Tripel. Die Liste der verbleibenden Tripel ergänze ich hier.

## 7. Rechenblock

**hergeleitet (Prosa)** — Spielkonfiguration pro Lauf über GF(4) (t² + t + 1) und GF(8) (t³ + t + 1), je zwei Seeds, je 200 Versuche. Gewählt werden vier affine Knoten ohne drei kollineare, die sechs Kantengeraden und auf jeder ein zufälliges Ziel, das kein Knoten ist. Ziele dürfen zusammenfallen, wenn die Kanten disjunkt sind. Dazu der Fernvektor w_L = F_L²⊗ν_L, zerlegt auf den drei Markierungen, und eine affine Gerade H, die K meidet. In jedem dritten Versuch wird H parallel zu einer Kante gewählt, um Q_L im Unendlichen zu erzwingen. Operatoren T, N, Blöcke außerhalb und die Relation selbst werden nicht nachgebildet. Geprüft wird nur die lineare Algebra:
- `pure`, `pin`: v_L^H ist proportional zu Q_L²⊗ν_L mit Q_L = n_L × n_H, und π_{n_H}v_L^H = 0 (LR5, LR6). Ebenso π₀w_L = 0, tr w_L = 0 und alle drei Lagrange-Koeffizienten sind nicht null (Assertions).
- `indep6`, `vrank6`: Die sechs w_L und die sechs v_L^H sind unabhängig.
- `dimWH8`, `inWH`: dim W_H = 8, und alle v_L^H liegen in W_H (LR7).
- `distinct`, `lr9`: Für jedes A sind die drei Q_L des Dreiecks verschieden. Für 0, 1 oder 2 Blockpunkte auf H (zufälliges G_P ⊆ (P^[2])^⊥ der Dimension 1 oder 2, mit Vorliebe auf affinen Q_L) verschwindet jede Lösung (b, x) von Σb_L proj(v_L^H) + proj(x) = 0 an allen Q_L, die keine Blockpunkte sind.
- `inf`: Zahl der Q_L im Unendlichen. `coinc`: Zahl der Blockpunkte, die auf ein Q_L fallen.
- Quartik: Für zufällige H sind die projizierten Richtungen an fünf verschiedenen Punkten (einschließlich Fernpunkt) unabhängig. Über GF(4) hat H genau fünf Punkte. Sechs Punkte über GF(8) sind stets abhängig.
- Gegenkontrolle 1 (`ctrl`): Drei zusätzliche Blockpunkte auf H (sechs Punkte, LR7 verletzt) geben über GF(8) in allen Fällen Lösungen mit allen b_L ≠ 0. Über GF(4) gibt es keine sechs Punkte.
- Gegenkontrolle 2 (`lr_ctrl.py`): A_{n_H}w_L statt A_{n_H}^{−1}w_L ist bei nicht parallelem H nie rein (0 von 52 über GF(4), 0 von 163 über GF(8)).

**hergeleitet (Prosa)** — Ergebnis: In allen 112 (GF(4)) und 400 (GF(8)) vollständigen Läufen gelten alle Prüfungen. Über GF(4) scheiterten viele Versuche an der Wahl von H (`noH`), weil H zehn von 16 affinen Punkten meiden muss. Keine Abweichung. Der Rechenblock ersetzt die Prosa nicht. Er bildet keine SC/FE-Struktur nach und realisiert keine K₄-Relation.

## Anhang: Code und Rohausgabe

`lr_check.py`:

```python
# Checks for the counter-reading of chatgpt-a9-lambda-rho3.md (characteristic 2).
# (LR6) pure tensor form of the transported far vectors, (LR7) dim W_H = 8 and
# directness, (LR9) quartic independence modulo F nu_H, on random K4 toy
# configurations over GF(4) and GF(8). No operators T, N are modelled.
import random, itertools, sys

class GF:
    def __init__(self, m, poly):
        self.m, self.q, self.poly = m, 1 << m, poly
        self.exp = [0] * (2 * self.q); self.log = [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x; self.log[x] = i
            x <<= 1
            if x & self.q: x ^= poly
        for i in range(self.q - 1, 2 * self.q): self.exp[i] = self.exp[i - (self.q - 1)]
    def mul(self, a, b):
        if a == 0 or b == 0: return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        assert a; return self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)]

def rank(F, rows):
    M = [list(r) for r in rows]; r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = F.inv(M[r][c])
        M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[r])]
        r += 1
    return r

def kernel(F, cols, n):
    # vectors b (len n) with sum b_i cols[i] = 0; cols: list of n vectors
    rows = [list(x) for x in zip(*cols)]  # matrix with columns = cols
    M = [r[:] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = F.inv(M[r][c])
        M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = M[i][fc]
        basis.append(v)
    return basis

def cross(F, u, v):
    m = F.mul
    return (m(u[1], v[2]) ^ m(u[2], v[1]), m(u[2], v[0]) ^ m(u[0], v[2]), m(u[0], v[1]) ^ m(u[1], v[0]))
def dot(F, u, v):
    s = 0
    for a, b in zip(u, v): s ^= F.mul(a, b)
    return s
def sq(F, u): return tuple(F.mul(a, a) for a in u)
def t3(F, a, b, c):  # a (x) b (x) c as 27-vector
    return [F.mul(F.mul(a[i], b[j]), c[k]) for i in range(3) for j in range(3) for k in range(3)]
def add(u, v): return [x ^ y for x, y in zip(u, v)]
def scal(F, s, u): return [F.mul(s, x) for x in u]
def proportional(F, u, v):
    return rank(F, [u, v]) <= 1 and any(u) and any(v)
def normalize(F, p):
    for x in p:
        if x: iv = F.inv(x); return tuple(F.mul(iv, y) for y in p)
def tr(F, t):  # diagonal contraction sum_i t_iii
    return t[0] ^ t[13] ^ t[26]
def pi0(F, t):  # contraction of first factor with e_0^*
    return t[0:9]
def pin(F, n, t):
    out = [0] * 9
    for i in range(3):
        for jk in range(9): out[jk] ^= F.mul(n[i], t[9 * i + jk])
    return out

def affine_points(F): return [(1, x, y) for x in range(F.q) for y in range(F.q)]
def on(F, n, P): return dot(F, n, P) == 0

def trial(F, rng, parallel):
    pts = affine_points(F)
    while True:
        nodes = rng.sample(pts, 4)
        if all(dot(F, cross(F, a, b), c) for a, b, c in itertools.combinations(nodes, 3)): break
    edges = list(itertools.combinations(range(4), 2))
    lines = {}
    for (i, j) in edges:
        n = cross(F, nodes[i], nodes[j])
        cand = [P for P in pts if on(F, n, P) and P not in nodes]
        Z = rng.choice(cand)
        lines[(i, j)] = (normalize(F, n), Z)
    K = set(nodes) | {lines[e][1] for e in edges}
    # targets: at most two per point, and the two edges must be disjoint
    tg = {}
    for e in edges: tg.setdefault(lines[e][1], []).append(e)
    for Z, es in tg.items():
        if len(es) > 2 or (len(es) == 2 and set(es[0]) & set(es[1])): return None
    # far vectors w_L = F_L^2 (x) nu_L decomposed on the three marked points
    W = {}
    for e in edges:
        n, Z = lines[e]; i, j = e
        marked = [nodes[i], nodes[j], Z]
        FL = (0, n[2], n[1]); nu = sq(F, n)
        assert on(F, n, FL)
        target = t3(F, FL, FL, (1, 0, 0))[::3]  # FL (x) FL as 9-vector
        cols = [t3(F, P, P, (1, 0, 0))[::3] for P in marked]
        kb = kernel(F, cols + [target], 4)
        assert len(kb) == 1 and kb[0][3]
        c = scal(F, F.inv(kb[0][3]), kb[0][:3])
        assert all(c), "Lagrange coefficients of the far vector must be nonzero"
        w = [0] * 27
        for cj, P in zip(c, marked): w = add(w, scal(F, cj, t3(F, P, P, nu)))
        assert w == t3(F, FL, FL, nu)
        assert not any(pi0(F, w)), "far vector must lie in V_infinity"
        assert tr(F, w) == 0
        W[e] = (c, marked, nu, n)
    wvecs = [t3(F, (0, W[e][3][2], W[e][3][1]), (0, W[e][3][2], W[e][3][1]), W[e][2]) for e in edges]
    indep6 = rank(F, wvecs) == 6
    # defective line H avoiding K, not the line at infinity
    for _ in range(400):
        if parallel:
            e = rng.choice(edges); nL = lines[e][0]
            c0 = rng.randrange(F.q)
            if c0 == nL[0]: continue
            nH = (c0, nL[1], nL[2])
        else:
            nH = tuple(rng.randrange(F.q) for _ in range(3))
            if nH[1] == 0 and nH[2] == 0: continue
        if any(on(F, nH, P) for P in K): continue
        if any(proportional(F, list(nH), list(lines[e][0])) for e in edges): continue
        break
    else:
        return "noH"
    nH = normalize(F, nH)
    # LR4-LR6
    V6 = {}
    pure_ok = True; pin_ok = True; inf_seen = 0
    for e in edges:
        c, marked, nu, n = W[e]
        v = [0] * 27
        for cj, P in zip(c, marked): v = add(v, scal(F, F.mul(cj, F.inv(dot(F, nH, P))), t3(F, P, P, nu)))
        Q = cross(F, n, nH)
        if Q[0] == 0: inf_seen += 1
        pure_ok &= proportional(F, v, t3(F, Q, Q, nu))
        pin_ok &= not any(pin(F, nH, v))
        V6[e] = (v, Q, nu)
    vrank = rank(F, [V6[e][0] for e in edges])
    # LR7: W_H
    kb = kernel(F, [[x] for x in nH], 3)  # basis of ker n_H
    e1, e2 = kb
    sym = [t3(F, e1, e1, (1, 0, 0))[::3], t3(F, e2, e2, (1, 0, 0))[::3],
           add(t3(F, e1, e2, (1, 0, 0))[::3], t3(F, e2, e1, (1, 0, 0))[::3])]
    big = []
    for s9 in sym:
        for k in range(3):
            v = [0] * 27
            for ij in range(9): v[3 * ij + k] = s9[ij]
            big.append(v)
    # intersect span(big) with ker tr
    trv = [tr(F, b) for b in big]
    kk = kernel(F, [[x] for x in trv], 9)
    WH = []
    for coeffs in kk:
        v = [0] * 27
        for a, b in zip(coeffs, big): v = add(v, scal(F, a, b))
        WH.append(v)
    dimWH = rank(F, WH)
    inWH = all(rank(F, WH + [V6[e][0]]) == dimWH for e in edges)
    # LR9: quartic projection modulo F nu_H on the triangle opposite each node
    nuH = sq(F, nH)
    # projection F^3 -> F^3 / F nuH : a 2x3 matrix with kernel F nuH
    pk = kernel(F, [[x] for x in nuH], 3)  # vectors orthogonal to nuH in the dot sense
    # use the functionals given by pk rows: g -> (pk0.g, pk1.g) has kernel F nuH? need ker = F nuH:
    # choose two functionals annihilating nuH
    def proj(t):
        out = []
        for ij in range(9):
            g = t[3 * ij: 3 * ij + 3]
            out += [dot(F, f, g) for f in pk]
        return out
    Hpts = [P for P in pts if on(F, nH, P)]
    lr9_ok = True; distinct_ok = True; ctrl_hits = 0; ctrl_tot = 0; coinc = 0
    for A in range(4):
        tri = [e for e in edges if A not in e]
        Qs = [normalize(F, V6[e][1]) for e in tri]
        distinct_ok &= len(set(Qs)) == 3
        qvecs = [proj(V6[e][0]) for e in tri]
        for nblock in range(0, 3):
            for _rep in range(3):
                # block points on H: random, preferring coincidences with affine Q_L
                affQ = [Q for Q in Qs if Q[0] == 1]
                pool = list(set(Hpts))
                bp = []
                while len(bp) < nblock:
                    P = rng.choice(affQ + pool) if affQ and rng.random() < 0.5 else rng.choice(pool)
                    if P not in bp: bp.append(P)
                coinc += sum(1 for P in bp if P in Qs)
                Xcols = []
                for P in bp:
                    perp = kernel(F, [[x] for x in sq(F, P)], 3)  # (P^[2])^perp, dim 2
                    d = rng.choice([1, 2])
                    if d == 2: G = perp
                    else:
                        a, b = rng.randrange(F.q), rng.randrange(F.q)
                        if a == 0 and b == 0: a = 1
                        G = [add(scal(F, a, perp[0]), scal(F, b, perp[1]))]
                    for g in G: Xcols.append(proj(t3(F, P, P, g)))
                kern = kernel(F, qvecs + Xcols, 3 + len(Xcols))
                for kv in kern:
                    for idx, Q in enumerate(Qs):
                        if Q not in bp and kv[idx] != 0: lr9_ok = False
        # control: three extra block points on H (six points), LR7 violated
        for _rep in range(3):
            others = [P for P in Hpts if P not in Qs]
            if len(others) < 3: break
            bp = rng.sample(others, 3); ctrl_tot += 1
            Xcols = []
            for P in bp:
                perp = kernel(F, [[x] for x in sq(F, P)], 3)
                for g in perp: Xcols.append(proj(t3(F, P, P, g)))
            kern = kernel(F, qvecs + Xcols, 3 + len(Xcols))
            if any(all(kv[i] for i in range(3)) for kv in kern) or \
               rank(F, [kv[:3] for kv in kern] or [[0, 0, 0]]) == 3:
                ctrl_hits += 1
    return dict(indep6=indep6, pure=pure_ok, pin=pin_ok, vrank=vrank, dimWH=dimWH, inWH=inWH,
                lr9=lr9_ok, distinct=distinct_ok, inf=inf_seen, coinc=coinc,
                ctrl=(ctrl_hits, ctrl_tot))

def quartic_check(F, rng, trials):
    # up to five distinct points of a line (incl. infinity) give independent projected directions
    bad5 = 0; tot5 = 0; dep6 = 0; tot6 = 0
    for _ in range(trials):
        while True:
            nH = tuple(rng.randrange(F.q) for _ in range(3))
            if nH[1] or nH[2]: break
        nH = normalize(F, nH)
        kb = kernel(F, [[x] for x in nH], 3)
        allp = set()
        for a in range(F.q):
            for b in range(F.q):
                if a or b: allp.add(normalize(F, add(scal(F, a, kb[0]), scal(F, b, kb[1]))))
        allp = sorted(allp)
        nuH = sq(F, nH); pk = kernel(F, [[x] for x in nuH], 3)
        def dirv(P):
            perp = kernel(F, [[x] for x in sq(F, P)], 3)
            vs = []
            for g in perp:
                t = t3(F, P, P, g); out = []
                for ij in range(9): out += [dot(F, f, t[3 * ij:3 * ij + 3]) for f in pk]
                vs.append(out)
            assert rank(F, vs) == 1
            return next(v for v in vs if any(v))
        D = {P: dirv(P) for P in allp}
        for S in itertools.combinations(allp, min(5, len(allp))):
            tot5 += 1; bad5 += rank(F, [D[P] for P in S]) != len(S)
        if len(allp) >= 6:
            for S in list(itertools.combinations(allp, 6))[:20]:
                tot6 += 1; dep6 += rank(F, [D[P] for P in S]) < 6
    return bad5, tot5, dep6, tot6

if __name__ == "__main__":
    for (m, poly, name) in [(2, 0b111, "GF(4)"), (3, 0b1011, "GF(8)")]:
        F = GF(m, poly)
        for seed in (1, 2):
            rng = random.Random(1000 * m + seed)
            stats = dict(runs=0, none=0, noH=0, indep6=0, pure=0, pin=0, vrank6=0, dimWH8=0,
                         inWH=0, lr9=0, distinct=0, inf=0, coinc=0, ctrl_hits=0, ctrl_tot=0)
            for it in range(200):
                parallel = (it % 3 == 0)
                res = trial(F, rng, parallel)
                if res is None: stats["none"] += 1; continue
                if res == "noH": stats["noH"] += 1; continue
                stats["runs"] += 1
                stats["indep6"] += res["indep6"]; stats["pure"] += res["pure"]; stats["pin"] += res["pin"]
                stats["vrank6"] += res["vrank"] == 6; stats["dimWH8"] += res["dimWH"] == 8
                stats["inWH"] += res["inWH"]; stats["lr9"] += res["lr9"]; stats["distinct"] += res["distinct"]
                stats["inf"] += res["inf"]; stats["coinc"] += res["coinc"]
                stats["ctrl_hits"] += res["ctrl"][0]; stats["ctrl_tot"] += res["ctrl"][1]
            print(name, "seed", seed, stats)
            print(name, "seed", seed, "quartic (bad5, tot5, dep6, tot6):", quartic_check(F, rng, 15))
```

`lr_ctrl.py`:

```python
# Negative control for (LR6): multiplying by A_{n_H} instead of its inverse
# should in general NOT give a pure tensor Q^2 (x) nu_L.
import random, itertools
from lr_check import GF, cross, dot, sq, t3, add, scal, proportional, normalize, kernel, affine_points, on
for (m, poly, name) in [(2, 0b111, "GF(4)"), (3, 0b1011, "GF(8)")]:
    F = GF(m, poly); rng = random.Random(7 + m); pure_wrong = 0; tot = 0
    pts = affine_points(F)
    for _ in range(300):
        P1, P2 = rng.sample(pts, 2); n = normalize(F, cross(F, P1, P2))
        cand = [P for P in pts if on(F, n, P) and P not in (P1, P2)]
        Z = rng.choice(cand); marked = [P1, P2, Z]
        nH = tuple(rng.randrange(F.q) for _ in range(3))
        if (nH[1] == 0 and nH[2] == 0) or any(on(F, nH, P) for P in marked) or proportional(F, list(nH), list(n)): continue
        FL = (0, n[2], n[1]); nu = sq(F, n)
        cols = [t3(F, P, P, (1, 0, 0))[::3] for P in marked]
        kb = kernel(F, cols + [t3(F, FL, FL, (1, 0, 0))[::3]], 4)
        c = scal(F, F.inv(kb[0][3]), kb[0][:3])
        v = [0] * 27
        for cj, P in zip(c, marked): v = add(v, scal(F, F.mul(cj, dot(F, nH, P)), t3(F, P, P, nu)))
        Q = cross(F, n, nH); tot += 1
        par = Q[0] == 0
        pw = proportional(F, v, t3(F, Q, Q, nu))
        pure_wrong += pw and not par
        tot -= par
    print(name, "wrong direction A*w pure at L∩H, H not parallel to L:", pure_wrong, "of", tot)
```

Rohausgabe:

```
GF(4) seed 1 {'runs': 59, 'none': 0, 'noH': 141, 'indep6': 59, 'pure': 59, 'pin': 59, 'vrank6': 59, 'dimWH8': 59, 'inWH': 59, 'lr9': 59, 'distinct': 59, 'inf': 89, 'coinc': 1306, 'ctrl_hits': 0, 'ctrl_tot': 0}
GF(4) seed 1 quartic (bad5, tot5, dep6, tot6): (0, 15, 0, 0)
GF(4) seed 2 {'runs': 53, 'none': 0, 'noH': 147, 'indep6': 53, 'pure': 53, 'pin': 53, 'vrank6': 53, 'dimWH8': 53, 'inWH': 53, 'lr9': 53, 'distinct': 53, 'inf': 87, 'coinc': 1149, 'ctrl_hits': 0, 'ctrl_tot': 0}
GF(4) seed 2 quartic (bad5, tot5, dep6, tot6): (0, 15, 0, 0)
GF(8) seed 1 {'runs': 200, 'none': 0, 'noH': 0, 'indep6': 200, 'pure': 200, 'pin': 200, 'vrank6': 200, 'dimWH8': 200, 'inWH': 200, 'lr9': 200, 'distinct': 200, 'inf': 191, 'coinc': 2772, 'ctrl_hits': 2400, 'ctrl_tot': 2400}
GF(8) seed 1 quartic (bad5, tot5, dep6, tot6): (0, 1890, 300, 300)
GF(8) seed 2 {'runs': 200, 'none': 0, 'noH': 0, 'indep6': 200, 'pure': 200, 'pin': 200, 'vrank6': 200, 'dimWH8': 200, 'inWH': 200, 'lr9': 200, 'distinct': 200, 'inf': 184, 'coinc': 2819, 'ctrl_hits': 2400, 'ctrl_tot': 2400}
GF(8) seed 2 quartic (bad5, tot5, dep6, tot6): (0, 1890, 300, 300)
GF(4) wrong direction A*w pure at L∩H, H not parallel to L: 0 of 52
GF(8) wrong direction A*w pure at L∩H, H not parallel to L: 0 of 163
```
