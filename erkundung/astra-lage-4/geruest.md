Außerhalb der Stufen, ungeprüft, kein Status.

# Transfer über die Fasern von Y

## hergeleitet (Prosa) – Räume und Voraussetzungen

Wir arbeiten über dem Körper F des gewählten Scherrahmens. Produkte in Fʳ sind koordinatenweise. Es gilt a = (1,a₁,a₂), b = (b₀,b₁,b₂), c = b − b₀a. Auf Y ist c = 0, auf Ω ist an jeder Stelle mindestens eines von c₁,c₂ ungleich null. Pⱼ ist der Raum der **formalen** homogenen Polynome vom Grad j in drei Variablen. Auswertung bei X₀ = 1 schließt die kleineren affinen Grade ein. J ist der Eingaberaum, K′ der Ausgabekern, S = JP₁, K″ = K′P₁ und H = {h ∈ J mit a₁h,a₂h ∈ J}. Zu jeder Eingabe liefert π die andere Koeffizientenzeile.

| Fall | Charakteristik | dim J, dim H, dim K′ | Anzahl Y, Anzahl Ω | dim HP₁, dim HP₂ |
|---|---|---|---|---|
| ⟨3,2,9⟩, A | 2 = 0 | 9, 3, 17 | 34, 10 | 9, 17 |
| m = 10, Fall eins | 2 ≠ 0 | 10, 3, 19 | 38, 11 | 9, 18 |
| m = 11, Tupel (3,0,0,0,3,3,0) | 2 ≠ 0 | 11, 3, 21 | 42, 12 | 9, 18 |

In allen drei Zeilen gelten S = K′, e = d = p = 0, Z = Θ(ker σ) = F^Ω, K″ = K′ ⊕ F^Ω und u = Q = 0 auf ker σ. Hier wirken σ(j) = Σ aᵢjᵢ und Θ(j) = Σ bᵢjᵢ auf J³. Für h ∈ H gilt auf Ω auch π(aᵢh) = −bᵢh einschließlich i = 0 (N3). Dies sind Eingaben aus demselben Rahmen. Bei m = 11 ergibt sich p = 0 aus T8 und FE. Es gilt F^Ω ⊆ K″ und L₀ = ker(x ↦ b₀x mod K″) = 0. Für ein Paar in D liegt somit der erste Partner in L₀, der zweite in U = K′ ∩ F^Ω ⊆ L₀.

Fundstellen relativ zu `erkundung/steigung-150-31/` sind `uebergabe-chatgpt.md` §§1.1–1.2, D2*, T7/T8, K1, D1. Die übrigen kurzen Dateinamen stehen unter `quadratisch/`. Für die Fallwerte siehe `gemini-13-char2-m9-fallA.md` Schritte 2a, 2c, `chatgpt-6-m10.md` §3/K47, `chatgpt-13-m16-m10-restfaelle.md` B1–B4 und `chatgpt-16-m10-kubische-relation-y-transfer.md` §6.

## hergeleitet (Prosa) – Direkte Summe und Transfer

Setze W = K′|Y, Aᵢ = aᵢ|Y, β = b₀|Y und k = dim K′. Der Kern der Abbildung K′ ⊕ K′ → F^Y, (x,y) ↦ y|Y + βx|Y, ist bis zum Vorzeichen eines Partners D. Aus p = 0 und |Y| = 2k folgt Bijektivität. Damit hat jedes w ∈ W einen eindeutigen Lift (w,Γw) ∈ K′, und F^Y = W ⊕ βW mit injektivem β auf W. Nach K1 stabilisieren die aᵢ bei d = 0 den Raum K″. Also ist W = K″|Y unter Aᵢ invariant. Die Projektoren auf gemeinsame a-Fasern sind Polynome in den Aᵢ. Für einen Punkt P multipliziere für jeden anderen Punkt Q einen linearen Faktor, der bei P eins und bei Q null ist. Es folgt W = ⊕ W_P und F^(Y_P) = W_P ⊕ βW_P.

Zerlege eindeutig β²w = S₀w + βTw. Beide Operatoren vertauschen mit den Aᵢ, da diese die Zerlegung erhalten und mit β vertauschen. Für j ∈ J liegen κ(j) = π(j) − b₀j und b₀π(j) in K′. Koeffizientenvergleich gibt

```text
S₀ j_Y = (b₀π(j))_Y,     T j_Y = −κ(j)_Y,     π(j)_Y = βj_Y − Tj_Y.
```

Der Transfer in **jedem Grad** folgt in einer Zeile. Für Polynome fⱼ ist Σ fⱼ(A)π(j)_Y = (β−T)Σ fⱼ(A)j_Y, wobei β−T von W nach F^Y wirkt. Für globale Relationen auf H liefert N3 den Transfer auf Ω zusätzlich.

In Charakteristik zwei ist Tj_Y = (π(j)+b₀j)_Y. Ferner ist T_P ≠ 0 auf jeder nichtleeren Faser. Bei T_P = 0 stabilisiert β² den Block. Auf seinem endlichen Spektrum ist β ein Interpolationspolynom in β², da Quadrieren injektiv ist. Somit stabilisiert auch β den Block, im Widerspruch zur direkten Summe. Bei 2 ≠ 0 können entgegengesetzte Eigenwerte dasselbe Quadrat haben.

Fundstellen sind `chatgpt-16-m10-kubische-relation-y-transfer.md` (16.3)–(16.5) und `gemini-15-char2-m9-v1-v2.md` Schritte 3a/b.

## hergeleitet (Prosa) – Koeffizienten am Graphen

Für h ∈ H und f ∈ P₂ gilt auf Ω die folgende Identität in der formalen Variablen s.

```text
Γ(f(A)h_Y) + s Γ(Tf(A)h_Y) − s² Γ(S₀f(A)h_Y) = h_Ω f(a+s b).
```

Für f = XᵢXⱼ liftet aᵢaⱼh den konstanten Term. Setze x = aⱼh. Der Lift von AᵢTx_Y ist −aᵢκ(x)+cᵢx nach der Brent-Gruppe aᵢπ(x)−bᵢx ∈ K′. Auf Ω ergibt das (aᵢbⱼ+bᵢaⱼ)h. Der Lift von AᵢS₀x_Y ist bᵢπ(x), auf Ω gleich −bᵢbⱼh. Damit sind auch Quadrate und i = 0 erfasst. Der mittlere Koeffizient ist (2b₀f(a)+D_c f(a))h_Ω mit D_c = Σ cᵢ∂ᵢ. In Charakteristik zwei bleibt D_c f. Der höchste Koeffizient bleibt auch dort verfügbar.

Fundstellen sind `chatgpt-17-m10-inzidenzen-richtungsabschluss.md` (17.1) und `gemini-16-char2-m9-v1-restfall.md` Schritt 3.2(2).

## hergeleitet (Prosa) – Gute Lifte und Geradenträger

Schreibe Dᵢ(x) = Γ(Aᵢx_Y)−aᵢx_Ω. Gut heißt Dᵢ(x) = cᵢtₓ für beide i. Dies definiert den Unterraum G = K′_good und die lineare Abbildung ρ(x) = tₓ. Eindeutigkeit folgt zeilenweise aus c ≠ 0. Der Kern ist H_K′ = {x ∈ K′ mit a₁x,a₂x ∈ K′} ⊇ J. Aus aᵢκ(j)−cᵢj, aᵢb₀π(j)+cᵢπ(j) ∈ K′ folgt ρ(κ(j)) = −j_Ω, ρ(b₀π(j)) = π(j)_Ω.

Setze V = J|Ω + π(J)|Ω, t = dim V und B = H_K′ + κ(J) + b₀π(J). Dann B ⊆ G, ρ(B) = V und dim B = dim H_K′ + t. Die Obstruktion ist zeilenweise

```text
Φ(x)_ω = (c₂D₁−c₁D₂)_ω = Γ_ω(ℓ_ω(A)x_Y),
ℓ_ω(X) = c₂X₁−c₁X₂−ΔX₀,     Δ = a₁c₂−a₂c₁  (Koeffizienten an ω).
```

Ihr Kern ist G. Multiplikation mit ℓ_ω(A) hat als Bild genau die Summe der Blöcke außerhalb der Geraden L_ω = P(span(a^ω,b^ω)). Folglich sind äquivalent:

- (V1), jede Graphzeile ist auf den Fasern ihrer Geraden getragen.
- G = K′, oder gleichwertig dim im ρ = k − dim H_K′.
- Die induzierte Abbildung K′/B → F^Ω ist null, oder gleichwertig dim(G/B) = k − dim H_K′ − t.

Gleichheit dim H_K′ + t = k genügt für (V1). Die Äquivalenzen berücksichtigen auch einen echten Unterraum V ⊊ im ρ.

Fundstellen sind `gemini-15-char2-m9-v1-v2.md` Schritte 2.1, 2.3, `gemini-16-char2-m9-v1-restfall.md` Schritt 2.2 und `chatgpt-16-m10-kubische-relation-y-transfer.md` (16.6)–(16.8).

## hergeleitet (Prosa) – Wann der Kern genau der Eingaberaum ist

Die Koszul-Abbildung (u,v,w) ↦ (a₁w−a₂v,a₂u−w,v−a₁u) auf J³ hat Kern (h,a₁h,a₂h), h ∈ H. Ihr Bild füllt bei e = 0 den Syzygienraum von K′, da beide Dimensionen 3m−dim H = 3k−dim K″ übereinstimmen. Für eine Richtung ℓ schreibe D_ℓ(E) = {x ∈ E mit ℓx ∈ E}. In der Basis 1,ℓ,ℓ⊥ liefert ein Koszul-Lift von (−ℓx,x,0) die Inklusion D_ℓ(K′) ⊆ J + ℓ⊥ D_ℓ(J). Also genügt **eine** Richtung mit D_ℓ(J) = H. Auch die Ranggleichheit m+t = k genügt direkt, ohne Koszul-Argument.

- Bei m = 10 liefert die generische Richtung den Abschluss auf J. Ist j⋆ ∈ HP₂, liegt ℓj⋆ für generisches ℓ außerhalb von HP₂ (die Ebene Λ enthält X₀). Der j⋆-Anteil von x ∈ D_ℓ(J) fällt weg. Modulo X₀ könnte eine zusätzliche Klasse nur auftreten, wenn eine feste nichtverschwindende quadratische Komponente den generischen Faktor X₁+t′X₂ besäße. Ist j⋆ ∉ HP₂, würde ein zusätzlicher Richtungsvektor mit j⋆-Anteil die Teilbarkeit von F̄₁+t′F̄₂ durch X₁+t′X₂ erzwingen. Einsetzen von (−t′,1) liefert F̄ᵢ = XᵢḠ, also j⋆−G(a) ∈ H außerhalb HP₁. Ohne j⋆-Anteil folgt direkt X₀ | G₁ aus X₀ | ℓG₁ für den linearen Vertreter. Somit H_K′ = J in allen drei Haushalten. Bei h⋆ = 2 ist das Koszul-Bild auf H³ zu klein für einen unmittelbaren Sättigungsschluss.
- Im Fall A bei m = 9 ist h⋆ = 1. Hier benutzt man beide Koszul-Lifte zu x ∈ H_K′. Sie geben x = a₂u₀−u₂ = w₁−a₁w₀, a₁u₀ ∈ J, und (−u₂−w₁,w₀,u₀) ∈ ker σ. Modulo Koszul auf H³ wird dieser Raum von (h₀,a₁h₁₁,a₂h₂₂) erzeugt (der zweite Eintrag schließt ein Koszul-Bild wegen K₁(H) = 0 aus). Die dritte Komponente liefert u₀ = αa₂h₂₂ + q₁ − a₁q₀ mit q₀,q₁ ∈ H. Aus a₁u₀ ∈ HP₁ ergibt sich eine quadratische Relation mit XY-Koeffizient −αh₂₂, Y²-Koeffizient null und X²-Koeffizient q₀. In der einzigen Relation R = h₀X₀² + h₁₁X₁² + h₂₂X₂² ist h₂₂ ≠ 0. Also ist der Multiplikator von R null und α = q₀ = 0. Damit x = a₂q₁−u₂ ∈ J. Der Vergleich selbst braucht nur die Form von R, deren Herleitung benutzt Charakteristik zwei.
- Bei m = 11 folgt H_K′ = J für t = 10 aus der Ranggleichheit. Für t = 8,9 liefert e = 0 den Lift, aber der Abschluss D_ℓ(J) = H ist hier offen. Der Ergänzungsraum J/HP₁ hat Dimension zwei.

Fundstellen sind `chatgpt-14-m16-abschluss-m10-kopplung.md` §3, `chatgpt-17-m10-inzidenzen-richtungsabschluss.md` §§2, 7, `gemini-16-char2-m9-v1-restfall.md` §§1.1–1.2 und `chatgpt-13-m16-m10-restfaelle.md` B4.

## hergeleitet (Prosa) – Koniken und Rang

Fixiere h_ω ≠ 0. Verschwindet f ∈ P₂ auf allen Fasern P, auf denen sowohl Γ_{ω,P} ≠ 0 als auch h_P ≠ 0 gilt, so verschwinden alle drei Graphkoeffizienten. Damit ist f(sa^ω+t′b^ω) das formale Nullpolynom. Die Geradengleichung teilt f, auch über einem endlichen Körper. Liegen alle aktiven Punkte auf L_ω, müssen mindestens drei verschiedene Punkte mit h_P ≠ 0 vorkommen. Sonst liefert das Produkt zweier Linearformen durch die höchstens zwei Punkte eine Konik mit nichtverschwindender Restriktion auf L_ω. Im Fall A ist an jeder Stelle ein h_ω ≠ 0 durch λ(Δ²,c₂²,c₁²) gegeben, bei m = 10 durch (17.5) und Z = F^Ω, bei m = 11 auf mindestens neun Stellen durch die neun unabhängigen Koszul-Spalten.

Die Paarabbildung auf V³, f ↦ (Σ aᵢfᵢ, Σ bᵢfᵢ)|Ω, trifft für jede Syzygie j die Paare (0,Θj) und (Θj,0) mittels j_Ω und π(j)_Ω. Also ist sie surjektiv auf (F^Ω)². Das liefert zugleich

```text
ceil(2|Ω|/3) ≤ t ≤ k − dim H_K′ ≤ k−m.
```

Die Intervalle sind [7,8], [8,9], [8,10] in Tabellenreihenfolge. Der Raum der q ∈ F^Ω mit Δq,c₁q,c₂q ∈ V hat genau Dimension 3t−2|Ω|, denn der punktweise Kern wird durch (Δ,−c₂,c₁) parametrisiert. Für Fall A gilt sogar dim J|Ω ≥ 7. Auf J₀ = ker(J → F^Ω) ist die Auswertung J₀³ → J₀P₁ injektiv nach T7. Das Bild liegt im höchstens achtdimensionalen Kern von Γ, also dim J₀ ≤ 2.

Fundstellen sind `chatgpt-17-m10-inzidenzen-richtungsabschluss.md` §§3.1, 4.2, 7, `chatgpt-16-m10-kubische-relation-y-transfer.md` §§3.1–3.2 und `gemini-16-char2-m9-v1-restfall.md` §3.1.
