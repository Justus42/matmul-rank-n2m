Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: ⟨3,3,m⟩ ≥ 6m + 3 ab m = 28 (`chatgpt-333-schwelle.md`)

Leser: Claude Code (Opus 5.5). Lesestand: `main` bei c23566ff8e118a09ce1f4fb8cc34daa267fdaa81. [Auftrag](auftrag-opus-gegenlesung-333-schwelle.md). Gelesen: der Gegenstand ganz; aus den Eingängen nach Bedarf `fable-333-plus-eins.md` §§1, 3, 5, 6, `fable-delta-positiv.md` §§6.1–6.2, `chatgpt-333-delta-eins-ausschluss.md` ganz, `chatgpt-mehrschnitt-delta-eins.md` §§1–3, dazu eine Zeile von `chatgpt-333-plus-zwei-machbarkeit.md` (dünne Rückkehr). Keine Fremdmodelle, keine Subagenten, ein Rechenblock (Python, unter einer Minute). Ich habe nichts repariert.

## Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| 1 | Übertragung auf n = p = 3, §§1–2 | trägt |
| 2 | Δ = 0: m ≤ 2 + 3t ≤ 17 | trägt |
| 3 | Δ = 1, Schranke (1) | trägt |
| 4 | Schranke (2) aus der Hüllenfassung von Lemma B | trägt (relativ zum Eingang Fable §6.2) |
| 5 | Schranke (3): zH annulliert J_I, u + dim J_I ≤ m + 1 | trägt |
| 6 | Neue Inklusion V_K*⊗U* ⊆ span β_i, h_I ≤ 2k, dim J_I ≥ 2⌈h_I/2⌉, (4) | trägt |
| 7 | Schwellen und Zusammensetzung | trägt mit Lücke: Die Schwelle 19 bei t = 2 folgt nicht aus der angezeigten Ungleichung (die gibt erst m ≥ 21). Für m = 19 braucht man den Paritätsterm, für m = 20 die ganzzahlige Rundung. Beides steht nicht im Text. Meine Kontrollrechnung bestätigt die Schwelle 19. Die Gesamtschwelle 28 hängt nur am Fall t = 3, und der ist im Text ganzzahlig vorgerechnet. |

Gesamtbild (hergeleitet, relativ zu den Eingängen): Ich habe keinen Fehler gefunden, der die Aussage R_K(⟨3,3,m⟩) ≥ 6m + 3 für m ≥ 28 berührt. Die Lücke in Punkt 7 betrifft nur eine Zwischenschwelle.

## Punkt 1: Übertragung auf n = p = 3

**hergeleitet.** Restbudget: Nach Fable §1 ist rk M = 2m + l. Der Zeilenraum R enthält S′⊗T* mit dim S′ = j, weil W* injektiv ist. Der Rest hat also genau den Rang 2m + l − 2j = t₁. Das ist das B_* aus (MM), wo rk R = 2j + B_* gesetzt ist. Fables (Bil) lautet g + 2ε₁ + 2ε₂ + t₁ = 4e mit ε₂ = j − d. In der Schreibweise des Gegenstands ist d = dim L, also ε₂ = Δ, und bei e = 2 ergibt sich g + 2ε₁ + 2Δ + t = 8. Das passt.

**hergeleitet.** Schranke an j: Aus t = 2m + l − 2j und l ≤ m + 2 folgt j = (2m + l − t)/2 ≤ (3m + 2 − t)/2. Das stimmt. Zusätzlich gilt l ≡ t (mod 2). Der Gegenstand benutzt das nicht. Es verschärft die Schranke höchstens um ½ und ist in meiner Kontrollrechnung (Punkt 7) berücksichtigt.

**hergeleitet.** Normierung: Fable rechnet mit dem rohen W und mit J = u⊙b(U), q_x = a(x)/u. Der Gegenstand rechnet in der S1-Form mit Ŵ = W₀ diag(u₀). Die beiden Fassungen unterscheiden sich um eine invertierbare Diagonale. Diese vertauscht mit der Multiplikation durch 𝒜 und erhält Träger und Dimensionen. Also sind L, G, j, Δ, die Blockzerlegung und h_I in beiden Fassungen dieselben Größen.

**hergeleitet.** Zwei Schnitte: Mit v = (s₁, s₂, 1)ᵀ und p_i = (1, z_i, −s₁ − s₂z_i) gilt p_i v = 0. Die beiden p_i sind unabhängig, und jedes ist für sich generisch, denn z_i und −s₁ − s₂z_i sind algebraisch unabhängig über K. Der feste Vektor v liegt in beiden Kernen. Auswertung des Zeilenraumbilds in ((E⊗Y)*/D)⊗(ker p_i)* bei diesem v gibt je Schnitt einen Spann der Dimension ≤ t, zusammen ≤ 2t. Bei dim E = 2 und dim V* = 3 hat jede Abbildung A_i : V* → E* einen konstanten Kernvektor κ_i, und κ_i(v) ≠ 0 für generische s. Daher lässt sich p₀ mit p₀v = 1 für jedes Produkt in v^⊥ = span(p₁, p₂) verschieben, ohne A_i(p₀) zu ändern. Brent bei (p₀, v) erzeugt Q. Also 2m = dim(E⊗Y)* ≤ dim D + 2t. Der Schritt braucht nur dim V* > dim E, also 3 > 2, und kein n ≥ 4. Er trägt.

## Punkt 2: Δ = 0

**hergeleitet.** Bei Δ = 0 ist G = L und 𝒜L = L. Lemma A (Fable §5.1) gibt S₀ über K mit Wᵀ(S₀⊗F) = L = G, also S′ = S₀⊗F. Beide transportierten Kopien sind derselbe konstante Raum. Darum gilt dim D ≤ dim S′ = j und 2m ≤ j + 2t. Mit j ≤ (3m + 2 − t)/2 folgt 4m ≤ 3m + 2 + 3t, also m ≤ 2 + 3t. Bei g ≥ 3 und Δ = 0 gibt die Bilanz t = 8 − g − 2ε₁ ≤ 5, also m ≤ 17. Die Kontrollrechnung mit der Parität von l liefert dieselbe Zahl 17 (bei t = 5). Trägt.

## Punkt 3: Δ = 1, Schranke (1)

**übernommen (`chatgpt-333-delta-eins-ausschluss.md` §2, `chatgpt-mehrschnitt-delta-eins.md` §1).** Es gibt genau einen Ausnahmeblock I mit d_I = 2. Auf jedem gewöhnlichen Block ist G_ν = H_ν⊗F, also konstant. Der gewöhnliche Anteil von S′ ist konstant und hat die Dimension j − b.

**hergeleitet.** In D liegt der gewöhnliche Anteil einmal, weil er in beiden Kopien derselbe konstante Raum ist. Er trägt also höchstens j − b bei. Die zwei transportierten Kopien von S′_I tragen je höchstens b bei. Das ergibt dim D ≤ j + b und mit Punkt 1 die Ungleichung 2m ≤ j + b + 2t, also (1): b ≥ 2m − j − 2t. Konstanz von G_I und eine Ebene im Annullator von I werden nicht gebraucht, wie der Gegenstand sagt. Bei n = 3 hat der Annullator E_I nur die Dimension ≥ n − d_I = 1, eine solche Ebene gäbe es also im Allgemeinen nicht. Trägt.

## Punkt 4: Schranke (2)

**übernommen (Fable `fable-delta-positiv.md` §6.2; `chatgpt-333-delta-eins-ausschluss.md` §§2–3).** Die Hüllenfassung lautet: Ist S₀ über K und S′ ⊆ S₀⊗F mit S′⊗T* ⊆ R, so gilt 3m − dim S₀ ≤ 8t′ + ⌊m/3⌋ mit t′ = rk M − 2 dim S′.

**hergeleitet.** Einsetzen. Die Hülle S₀ ist die direkte Summe der gewöhnlichen H_ν und des konstanten Raums H₀ zu I. Ihre Dimension ist (j − b) + h_I = j + u. Es gilt S′ ⊆ S₀⊗F, denn G_I ⊆ H: Für f ∈ L und κ ∈ 𝒦 ist ⟨q_x f, κ⟩ = ⟨f, q_x κ⟩ = 0, also G ⊆ 𝒦^⊥. Außerdem ist t′ = 2m + l − 2j = t. Es folgt 3m − j − u ≤ 8t + ⌊m/3⌋, und das ist (2). Die Dimension h_I der konstanten Fassung stimmt mit dim H überein: Es ist im Ŵ* ∩ F^I = diag(u₀)(im W₀* ∩ F^I), und die rechte Seite ist die Skalarerweiterung von im W₀* ∩ K^I. Trägt, relativ zum Eingang.

## Punkt 5: Schranke (3)

**hergeleitet.** J_I = pr_I J. Für h ∈ H gilt H ⊥ 𝒦 ⊇ P ⊇ J. Weil h auf I getragen ist, folgt h ⊥ J_I in F^I. Zu zH: Auf I ist z = q_x|_I + c mit einem x ∈ X und c ∈ F. Setze z̃ = q_x + c·1 ∈ 𝒜 (es ist 1 ∈ 𝒜). Für h ∈ H und j′ ∈ J ist ⟨zh, j′⟩ = ⟨h, z̃⊙j′⟩ = 0, denn z̃⊙j′ ∈ 𝒜J = P ⊆ 𝒦. Also liegt H + zH im Annullator von J_I in F^I, und dim J_I + dim(H + zH) ≤ |I|.

**hergeleitet.** Weil z koordinatenweise ungleich null ist, ist H ∩ zH = z(z^{−1}H ∩ H) und hat dieselbe Dimension b − 1 wie H ∩ z^{−1}H. Diese Dimension ist übernommen (Δ=1-Ausschluss §4: L ∩ F^I = H ∩ z^{−1}H, Sättigung §2). Daraus folgt dim(H + zH) = 2h_I − b + 1.

**hergeleitet.** Für die obere Schranke an |I|: Die Auswertung X → 𝒜|_I hat den Rang 2 bei dim X = 3, also gibt es ein x ≠ 0 mit q_x|_I = 0. Dann ist q_xJ ⊆ 𝒦 ∩ ker pr_I, und nach (SN) hat q_xJ die Dimension 2m. Die Projektion pr_I(𝒦) hat also den Rang höchstens m + 2, und dieser Rang ist |I| − h_I. Zusammen folgt dim J_I + 2h_I − b + 1 ≤ h_I + m + 2, also u + dim J_I ≤ m + 1. Trägt.

## Punkt 6: Neue Inklusion (Kern)

**hergeleitet (H₀ und gemeinsamer Annullator).** H₀ = {φ : φ(C_i) = 0 für alle i ∉ I} = (W₀*)^{−1}(K^I). W₀* ist injektiv, also hat H₀ die Dimension dim(im W₀* ∩ K^I) = h_I. Sei x ∈ X_F mit α_i(xp) = 0 für alle i ∈ I; das ist die Nullrichtung aus Punkt 5. Wähle v₀ mit pv₀ = 1, setze A = xp und B = v₀yᵀ. Dann ist AB = x⊗y. Brent liefert φ(x⊗y) = Σ_i φ(C_i) α_i(xp) β_i(v₀yᵀ). Für φ ∈ H₀ verschwindet jeder Summand: außerhalb von I der Faktor φ(C_i), auf I der Faktor α_i(xp). Der gemeinsame Annullator E_I ⊆ X_K ist ein Durchschnitt von Kernen konstanter Formen, also über K definiert. Nach Skalarerweiterung enthält er x ≠ 0, also ist dim_K E_I ≥ 1. Das ist dasselbe Argument wie in (MM) §1. Trägt.

**hergeleitet (h_I ≤ 2k).** Nach Definition von U* ist jedes φ ∈ H₀ eine Bilinearform in X_K*⊗U*. Ist e ∈ E_I ungleich null, so gilt φ(e, ·) = 0. Also H₀ ⊆ e^⊥⊗U*, und dieser Raum hat die Dimension 2k. Daraus folgt h_I ≤ 2k. Trägt.

**hergeleitet (Inklusion mit rohen Faktoren).** Die Brent-Gleichung AB = Σ_i α_i(A)β_i(B)C_i gilt für alle A und B. Setze A = xp′ mit x ∈ X_K, p′ ∈ V_K*, und lasse B ∈ V_K⊗Y_K frei. Dann ist AB = x⊗(p′B). Anwenden von φ ∈ H₀ gibt φ(x, p′B) = Σ_{i∈I} φ(C_i) α_i(xp′) β_i(B). Links steht, als Linearform in B, der Tensor p′⊗φ(x, ·) ∈ V*⊗Y*. Rechts steht eine K-Linearkombination der rohen β_i mit i ∈ I. Die Koeffizienten φ(C_i)α_i(xp′) sind Skalare und hängen nicht von B ab. Es werden nur rohe Faktoren benutzt, keine Normierung. Lässt man p′, x und φ laufen, so folgt V_K*⊗U* ⊆ span_K{β_i : i ∈ I}. Die Inklusion trägt.

**hergeleitet (Einschränkung auf T⊗Y_F).** Nach Fable §1 ist b(η)_i = β_i(η) für η ∈ U = T⊗Y_F, und J entsteht daraus durch Multiplikation mit einer invertierbaren Diagonalen. Also ist dim J_I der Rang der Familie {β_i|_{T⊗Y_F} : i ∈ I}, das heißt die Dimension ihres Spanns in (T⊗Y_F)*. Nach Skalarerweiterung enthält span_F{β_i} den Raum V_F*⊗U_F*. Die Einschränkung (V⊗Y)_F* → (T⊗Y_F)* bildet V_F*⊗U_F* auf T*⊗U_F* ab, denn V* → T* ist surjektiv. Dieser Raum hat die Dimension 2k. Also dim J_I ≥ 2k, und weil 2k gerade ist und h_I ≤ 2k gilt, auch 2k ≥ 2⌈h_I/2⌉. Trägt.

**hergeleitet ((4)).** Mit h_I = b + u ist 2⌈(b+u)/2⌉ = b + u + ((b+u) mod 2). Eingesetzt in (3) ergibt das u + b + u + ((b+u) mod 2) ≤ m + 1, also (4). Trägt.

**hergeleitet (Plausibilitätsprobe, keine Prüfung).** (4) allein mit (2) gibt schon (2/3)m ≤ ½ + 7,5t, also bei t = 3 die Schranke m ≤ 34. Mit (1) wird daraus die Schwelle in §4. Ein innerer Widerspruch, der (4) schon bei kleinen Zerlegungen verbieten würde, ist mir nicht aufgefallen: Gebraucht werden nur b ≥ 2 und u ≥ 0, und (4) ist für kleine m erfüllbar.

## Punkt 7: Schwellen und Zusammensetzung

**hergeleitet (Rechnung).** Setzt man (1) und (2) in b + 2u ≤ m + 1 ein, so erhält man 8m − 3j − 18t − 2f ≤ m + 1, also 7m ≤ 3j + 18t + 2f + 1. Das ist auch dann zulässig, wenn eine der Untergrenzen negativ ist. Mit 3j ≤ (9m + 6 − 3t)/2 und f ≤ m/3 folgt (7 − 9/2 − 2/3)m = (11/6)m ≤ 4 + (33/2)t. Die Rechnung stimmt.

**hergeleitet (Auswertung der stetigen Ungleichung).** Die stetige Ungleichung gibt m ≤ 24/11, 123/11, 222/11, 321/11, also m ≤ 2, 11, 20, 29 für t = 0, 1, 2, 3. Daraus folgen „t ≤ 1 ab 12“ und „t = 3 ab 30“. **Die Aussage „bei t ≤ 2 ab m = 19“ folgt daraus nicht**, sondern erst ab m = 21. Das ist die Lücke dieses Punkts.

**hergeleitet (Kontrollrechnung, ganzzahlig).** Ich habe für 1 ≤ m < 120 und t ∈ {0, 1, 2, 3} durchsucht, ob ganze Zahlen l ≤ m + 2 mit l ≡ t (mod 2), j = (2m + l − t)/2, b ≥ max(2, 2m − j − 2t) und u ≥ max(0, 3m − j − 8t − ⌊m/3⌋) mit b + 2u + ((b+u) mod 2) ≤ m + 1 existieren. Das Skript liegt nicht im Repo. Ergebnis:

| t | übrig bei | ohne Paritätsterm übrig bei |
|---:|---|---|
| 0 | keinem m | keinem m |
| 1 | m ≤ 9 | m ≤ 10 |
| 2 | m ≤ 18 | m ≤ 19 |
| 3 | m ≤ 27 | m ≤ 28 |

Die Schwellen 12, 19 und 28 des Gegenstands stimmen also (12 sogar mit Spielraum). Bei t = 2 braucht m = 19 den Paritätsterm: Mit j = 28, b ≥ 6 und u ≥ 7 ist b + 2u = 20 = m + 1, und erst die ungerade Summe b + u = 13 schließt den Fall aus. m = 20 braucht nur die Rundung (j ≤ 30, b ≥ 6, u ≥ 8, b + 2u = 22 > 21). Bei t = 3 rechne ich die Zahlen im Text nach: m = 28 mit j ≤ 41, b ≥ 9, u ≥ 10 und Minimum 30 > 29; m = 29 mit j ≤ 43, b ≥ 9, u ≥ 11 und Minimum 31 > 30. Bei m = 27 bleibt etwa j = 40, b = 8, u = 8 mit 24 ≤ 28 übrig, wie der Text in seinem offenen Absatz sagt.

**hergeleitet (Monotonie).** b ↦ b + 2u + ((b+u) mod 2) wächst bei b → b + 1 um 0 oder 2, bei u → u + 1 um 1 oder 3. Die Funktion ist also in beiden Argumenten nicht fallend, und das Einsetzen der Untergrenzen ist zulässig. Die Untergrenzen fallen in j, also ist das größte zulässige j der ungünstigste Fall.

**hergeleitet (Belegungen bei Δ = 1).** Aus g + 2ε₁ + t = 6 mit g ≥ 3 folgen genau (6,0,0), (5,0,1), (4,0,2), (3,0,3), (4,1,0) und (3,1,1). Außer den drei Fenstern sind das (6,0,0), (4,1,0) und (3,1,1), alle mit t ≤ 1. Die Schranken (1), (2) und (4) hängen nur von t ab, nicht von g oder ε₁. Damit fallen alle Δ = 1-Belegungen ab m = 28; es gibt keine weitere.

**übernommen (Fable `fable-delta-positiv.md` §6.1; `chatgpt-333-plus-zwei-machbarkeit.md` Z. 34).** Δ = 2 mit g ≥ 3 läuft auf (4,0,0) und (3,0,1) hinaus, beide fallen nach (KS) ab m = 24. Die dünne Rückkehr g ≤ 2 fällt für m ≥ 7.

**hergeleitet (Vollständigkeit).** Ist Δ ≥ 3, so ist g ≤ 8 − 6 = 2, und das fällt unter die dünne Rückkehr. Bei g ≥ 3 bleiben Δ ∈ {0, 1, 2}. Länge unter 6m + 2 schließt Fable ab m = 7 aus (nach Streichen von Nullprodukten). Die Zusammensetzung aus g ≤ 2 (ab 7), Δ = 0 (ab 18), Δ = 2 (ab 24) und Δ = 1 (ab 28) deckt also jeden Fall ab. Sie ist vollständig, relativ zu den übernommenen Eingängen.

## Was offen bleibt

**offen.** Der Paritätsschritt bei t = 2, m = 19 und die Rundung bei m = 20 fehlen im Gegenstand. Am Ergebnis ändert das nichts. Nicht gegengelesen habe ich die Eingänge selbst: Lemma B in der Hüllenfassung, (KS), (SN), die Sättigung des Blockbudgets, die dünne Rückkehr. Für sie verweise ich auf die dort genannten Gegenlesungen. Zur Schärfe der Schwelle 28 sage ich nichts.

**Offenlegung.** Mir wurde nichts aus dem Projektgedächtnis eingeblendet, das Prüfurteile zu diesem Gegenstand enthielt.
