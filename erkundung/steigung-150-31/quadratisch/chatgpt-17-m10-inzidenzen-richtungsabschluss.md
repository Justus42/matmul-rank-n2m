Außerhalb der Stufen, ungeprüft, kein Status.

# m = 10, Fall 1: Richtungsabschluss, Geradeninzidenzen und kubische Restrelation

## 0. hergeleitet (Prosa) – Stand, Nachrechnung und Ergebnis

Gelesen: `main` bei `db4a2ba37bef9d778e44450a8696ef4975cba0af` (nach PR 421), insbesondere chatgpt-16 und pruefung-m10-y-transfer, sowie die unten angegebenen früheren Bausteine. Bei der Nachrechnung von (16.5), (16.2), §4 und §4.1 finde ich keinen Fehler. Die Übertragung des charakteristik-2-spezifischen Schlusses T_p≠0 wäre dagegen falsch, wie schon chatgpt-16 festhält. Auch wird hier keine generelle Schranke dim W_p≤2 aus dem anderen charakteristik-2-Fall übernommen.

Ergebnis: Ein t=8-Haushalt (dim H_{K′}=11) entfällt. Bei t=9 und den beiden verbleibenden t=8-Haushalten erhält man weitere notwendige Bedingungen: mindestens drei aktive Y-Punkte je guter Ω-Zeile, konkrete Eigenwertbedingungen bei genau drei Punkten, eine konstante Rohraumstruktur und im nicht vollständig guten Zweig ein gemeinsames Off-Line-Trägermuster. Die einzige kubische Relation hat H-Koeffizientenrang mindestens zwei und gemeinsamen Polynomteiler vom Grad höchstens eins. Ein vollständiger Ausschluss gelingt noch nicht.

Ein gemeinsamer generischer Scherrahmen mit SC, FE, 2≠0. F=F₀(z), nach der bereits zulässigen konstanten Körpererweiterung. λ=(1,T_dir) ist bezüglich z konstant und generisch; T_dir ist nicht der Graphoperator T. Homogene Polynome in X₀,X₁,X₂ werden bei a=(1,a₁,a₂) ausgewertet. P_j bezeichnet ihren formalen Raum vom Grad j (äquivalent affin Grad≤j). Alle Koordinatenprodukte sind punktweise. Keine Umnormierung des Verfahrens. Die vorgegebenen Defektzahlen werden nicht neu enumeriert.

Daten: dim J=10, dim K′=dim S=19, dim H=3, dim Z=|Ω|=11, |Y|=38, U=D=0, K″=K′⊕F^Ω. dim HP₁=9, dim HP₂=18, dim HP₃=29, K₃(H)=Fκ₀. J=HP₁⊕Fj*. E=u(J³₀)=0 und Q(J³₀)=0. V=J|Ω+π(J)|Ω, t=dim V∈{8,9}. Γ:W→F^Ω ist der Graph von K′ über W=K′|Y. Aᵢ=aᵢ|Y, β=b₀|Y. Die Quelle für diese Daten ist chatgpt-6 §3, chatgpt-13 B1–B3, chatgpt-16 §§1–3 und die beiden Lesungen.

## 1. hergeleitet (Prosa) – vollständige Nachrechnung von (16.5)

Wegen D=0, U=0 und |Y|=2k gilt F^Y=W⊕βW; W ist Aᵢ-invariant (K1). Definiere S₀,T:W→W eindeutig durch

```
β²w=S₀w+βTw.
```

Da Aᵢ mit β kommutiert und beide Summanden stabilisiert, vertauschen S₀,T mit Aᵢ. Insbesondere erhalten sie jeden a-Faserblock W_p. Auf j∈J gilt mit κ(j)=π(j)−b₀j∈K′:

```
β²j_Y=(b₀π(j))_Y−βκ(j)_Y,
S₀(j_Y)=(b₀π(j))_Y,   T(j_Y)=−κ(j)_Y.
```

Setze a₀=A₀^Y=1, c₀=0. (A₀^Y ist hier die normierte Multiplikation auf Y; die Rohzeile A₀ weiter unten ist etwas anderes.) Für h∈H gilt π(aⱼh)|Ω=−bⱼh|Ω für j=0,1,2, einschließlich π(h)=−b₀h auf Ω (D2*, u_i=w_i=0, N3). Da aⱼh∈J und aᵢaⱼh∈S, liefert der Graph zunächst Γ(AᵢAⱼh_Y)=aᵢaⱼh|Ω.

Für alle i=0,1,2 und jedes x∈J ist

```
aᵢκ(x)−cᵢx=aᵢπ(x)−bᵢx ∈ K′.
```

Sein Y-Wert ist Aᵢκ(x)_Y, da cᵢ|Y=0. Auf x=aⱼh angewandt folgt

```
Γ(T AᵢAⱼh_Y)
 =−Γ(Aᵢκ(aⱼh)_Y)
 =−(aᵢκ(aⱼh)−cᵢaⱼh)|Ω
 =(aᵢbⱼ+b₀aᵢaⱼ+cᵢaⱼ)h|Ω
 =(2b₀aᵢaⱼ+aᵢcⱼ+cᵢaⱼ)h|Ω.
```

Für S₀ verwenden wir bᵢπ(aⱼh)∈K′. Dessen Y-Wert ist Aᵢ(b₀π(aⱼh))_Y, sein Ω-Wert ist −bᵢbⱼh|Ω. Daher

```
Γ(S₀ AᵢAⱼh_Y)=−bᵢbⱼh|Ω.
```

Diese Rechnungen sind auch für i=0 oder j=0 zulässig: Die erste Brent-Identität wird bei i=0 zu κ(x)∈K′; die vierte wird zu b₀π(x)∈K′. Insbesondere für i=j=0 erhält man Γ(Th_Y)=2b₀h|Ω und Γ(S₀h_Y)=−b₀²h|Ω. Für i=0,j>0 ergeben sich (2b₀aⱼ+cⱼ)h bzw. −b₀bⱼh. Damit sind alle sechs Monome erfasst. Linearität ergibt für jedes homogene f∈P₂:

```
Γ(f(A)h_Y)=f(a)h|Ω,
Γ(Tf(A)h_Y)=(2b₀f(a)+D_cf(a))h|Ω,
Γ(S₀f(A)h_Y)=−f(b)h|Ω.                    (17.1)
```

D_cf(a)=Σ cᵢ∂ᵢf(a). Wegen Homogenität ist 2b₀f(a)+D_cf(a) gerade der Koeffizient von X in f(a+Xb). Die dritte Zeile ist das Negative des X²-Koeffizienten. Also kontrollieren die drei Graphzeilen zusammen die vollständige quadratische Restriktion auf span(a,b), nicht nur den Wert und die erste Ableitung.

Fundstellen: chatgpt-16 §2.1, (16.3)–(16.5); pruefung-m10-y-transfer, Hinweise; Übergabe §1.1, D2*, K1; gemini-15 Schritt 3.

## 2. hergeleitet (Prosa) – H_{K′}=J auch bei t=8

Dieser Abschluss benutzt h*=2 ausdrücklich nicht als Koszul-Sättigung auf H³. Schreibe D_ℓ(L)={x∈L:ℓ(a)x∈L}, ℓ=X₁+T_dir X₂. Es genügt eine generische Richtung. Alle Polynome in den folgenden Teilbarkeitsargumenten werden zunächst formal behandelt; auf H⊗P₂ ist die Auswertung injektiv.

### 2.1 hergeleitet (Prosa) – Fall 1a, j*∈HP₂

Schreibe j*=Q₀(a), Q₀∈H⊗P₂ eindeutig und Q₀ mod X₀≠0, weil j*∉HP₁. Die zweidimensionale Λ enthält X₀. Deshalb liegt die generische ℓ nicht in Λ: Andernfalls enthielte Λ alle drei unabhängigen Linearformen X₀,X₁,X₂.

Ist x=G(a)+b j*∈D_ℓ(J), G∈H⊗P₁, so muss b=0 gelten, weil ℓG∈HP₂, J⊆HP₂, aber ℓj*∉HP₂. Dann ergibt sich formal

```
ℓG=X₀G₁+q Q₀
```

mit G₁∈H⊗P₁. Reduktion modulo X₀ zeigt: q≠0 würde die feste nichtnullige binäre quadratische Komponentenfamilie Q₀ mod X₀ durch die generische Linearform X₁+T_dir X₂ teilbar machen. Das ist unmöglich (Einsetzen X₁=−T_dir X₂ in eine nichtnullige Komponente). Also q=0, X₀|G, x∈H.

### 2.2 hergeleitet (Prosa) – Fall 1b, j*∉HP₂

Hier ist J∩HP₂=HP₁. Schreibe wie chatgpt-6 §3

```
(aᵢ−αᵢ)j*=Fᵢ(a),   Fᵢ∈H⊗P₂, i=1,2.
```

Für x=G(a)+b j*∈D_ℓ(J) folgt nach Abzug der j*-Komponente im Quotienten K′/HP₂:

```
ℓG+b(F₁+T_dir F₂) ∈ X₀(H⊗P₁).
```

Falls b=0, folgt wieder X₀|G. Falls b≠0, muss die binäre quadratische Familie F̄₁+T_dir F̄₂ durch X₁+T_dir X₂ teilbar sein (Querstrich bedeutet Reduktion mod X₀). Einsetzen von (X₁,X₂)=(−T_dir,1) ergibt wegen der Transzendenz

```
X₂F̄₁=X₁F̄₂,
F̄₁=X₁Ḡ₀, F̄₂=X₂Ḡ₀
```

für Ḡ₀∈H⊗P₁ in den beiden binären Variablen. Hebe Ḡ₀ zu G₀∈H⊗P₁. Dann liegt Fᵢ−(Xᵢ−αᵢX₀)G₀ in X₀(H⊗P₁). Folglich liegt

```
x₀=j*−G₀(a) ∈ J,
(aᵢ−αᵢ)x₀ ∈ HP₁ ⊆ J   (i=1,2).
```

Damit x₀∈H, obwohl x₀ nicht in HP₁ liegt. Widerspruch. Also b=0 und x∈H.

### 2.3 hergeleitet (Prosa) – Koszul-Abschluss auf K′

Beide Fälle ergeben D_ℓ(J)=H generisch. Wegen e=0 und S=K′ hat die Koszul-Abbildung auf J³ Rang 3m−n=27, gleich 3k−dim K″=57−30=27; ihr Bild ist der gesamte lineare Syzygienraum auf K′. Für x∈D_ℓ(K′) schreibe (−ℓx,x,0) in der formalen Basis (1,ℓ,ℓ_⊥) als solches Koszul-Bild. Dann x=y±ℓ_⊥w mit y,w∈J und ℓw∈J. Wegen D_ℓ(J)=H gilt w∈H, also x∈J. Die umgekehrte Inklusion ist klar. Somit

```
D_ℓ(K′)=J generisch,
H_{K′}={x∈K′: a₁x,a₂x∈K′}=J.             (17.2)
```

Insbesondere entfällt der bisherige t=8-Unterfall dim H_{K′}=11. Die stärkere Aussage für sämtliche speziellen Richtungen wird nicht beansprucht. Fundstellen: chatgpt-6 §3, Fall 1a/1b; chatgpt-13 B1; chatgpt-14 §3 (Koszul-Abschluss bei e=0); chatgpt-16 §3.1. Die beiden Teilbarkeitsargumente oben ersetzen hier die fehlende h*=0-Voraussetzung.

## 3. hergeleitet (Prosa) – Inzidenzen aus allen drei Graphgleichungen

Für ω∈Ω sei L_ω die projektive Gerade span(a^ω,b^ω); affin ist sie durch c₂(ω)(X₁−a₁(ω))−c₁(ω)(X₂−a₂(ω))=0 gegeben. Die lineare Form der Geraden ist nichtnull. Der Graph zerfällt über die A-Fasern W=⊕_p W_p, Γ_ω=Σ_p m_{ω,p}, mit m_{ω,p}:W_p→F. Bezeichne den aktiven Träger der Zeile mit P_ω={p:m_{ω,p}≠0}. Im vollständig guten Zweig (V1) gilt P_ω⊆L_ω. Die folgende Rechnung gilt für jede ω mit h_ω≠0 für mindestens ein h∈H; dass dies hier jede ω ist, folgt in §4.2.

### 3.1 hergeleitet (Prosa) – mindestens drei Punkte und eine allgemeine Konikenbedingung

Sei f∈P₂ homogen und verschwinde auf allen Punkten in P_ω, auf denen h_p≠0. Wegen der Blockdiagonalität von S₀,T verschwinden dann die drei linken Seiten von (17.1) an ω. Da h_ω≠0, folgt

```
f(a^ω)=0,
2b₀(ω)f(a^ω)+D_cf(a^ω)=0,
f(b^ω)=0.
```

Die drei Gleichungen besagen, dass f auf der ganzen Geraden L_ω identisch null ist, also deren Linearform als Faktor hat. Damit gilt die notwendige Bedingung

```
Jede Konik, die auf dem aktiven h-Träger der ω-Zeile verschwindet,
muss die Gerade L_ω enthalten.                       (17.3)
```

Bei (V1) trennt eine affine Koordinate x auf L_ω die Punkte (wähle i mit cᵢ(ω)≠0). Bei höchstens zwei aktiven Punkten kann man eine nichtnullige quadratische Form auf dieser Geraden mit diesen Punkten als Nullstellen wählen, z.B. homogenisierte Produkte von x−x(p), und zu einer ebenen Konik fortsetzen. Sie widerspricht (17.3). Folglich liegen mindestens drei verschiedene aktive Y-Punkte auf jeder L_ω. Für jedes einzelne h mit h_ω≠0 müssen mindestens drei davon h_p≠0 haben.

Der Unterschied zu gemini-15 Schritt 4A ist wesentlich: Die erste Ableitung allein könnte bei zwei Punkten und 2≠0 verschwinden. Hier schließt die dritte Graphgleichung den verbleibenden quadratischen Koeffizienten aus. Keine Annahme T_p≠0.

Ohne (V1) gilt immerhin (17.3). Hat ein aktiver Träger höchstens vier Punkte und höchstens zwei davon auf L_ω, kann man sie mit zwei Geraden überdecken, von denen keine L_ω ist (die höchstens zwei Punkte auf L_ω möglichst mit Off-Line-Punkten paaren). Das ergibt einen Widerspruch. Bei genau fünf Punkten und höchstens zwei auf L_ω gibt es eine nichtnullige Konik durch alle fünf. Wegen (17.3) enthält sie L_ω; alle Off-Line-Punkte liegen also auf einer zweiten Geraden L′. Bei höchstens einem On-Line-Punkt könnte man L′ mit einer anderen Geraden kombinieren, die diesen Punkt enthält. Daher sind in diesem Fall exakt zwei On-Line- und drei kollineare Off-Line-Punkte nötig; keiner der beiden On-Line-Punkte darf auf L′ liegen (sonst dieselbe alternative Konik). Diese Bedingungen betreffen auch den aktiven Träger jedes h mit h_ω≠0.

### 3.2 hergeleitet (Prosa) – scharfe Gleichungen bei genau drei aktiven Punkten auf L_ω

Sei P_ω={p₁,p₂,p₃}⊆L_ω. Wähle die drei homogenen quadratischen Lagrange-Formen f_j auf dieser Geraden (Wert 1 bei p_j, 0 bei den anderen beiden, mit X₀=1 auf den Y-Punkten), und beliebige quadratische Fortsetzungen. Dann gilt für jedes h∈H:

```
m_{ω,p_j}(h_{p_j})=f_j(a^ω)h_ω,
m_{ω,p_j}(T_{p_j}h_{p_j})=(2b₀ f_j(a^ω)+D_cf_j(a^ω))h_ω,
m_{ω,p_j}(S₀,p_j h_{p_j})=−f_j(b^ω)h_ω.                (17.4)
```

FE schließt die Gleichheit eines Y-Punktes mit a^ω aus. Also ist f_j(a^ω)≠0. Wenn H_{p_j} (hier: Projektion von H_Y auf W_{p_j}) den ganzen Block erzeugt, ist m_{ω,p_j} ein gemeinsamer Linkseigenvektor von T_{p_j},S₀,p_j mit Eigenwerten

```
t_j=(2b₀ f_j(a^ω)+D_cf_j(a^ω))/f_j(a^ω),
s_j=−f_j(b^ω)/f_j(a^ω).
```

Die Multiplikation β auf W_p⊕βW_p hat bezüglich dieser Zerlegung die Blockmatrix [[0,S₀,p],[I,T_p]]. Der von dem gemeinsamen Linkseigenvektor definierte zweidimensionale Quotient besitzt daher charakteristisches Polynom X²−t_j X−s_j. Schreibe die Lagrange-Form auf L_ω als Produkt l_k l_l der beiden Linearformen, die an den anderen Punkten verschwinden, mal einer Konstanten. Dann sind die beiden Wurzeln genau

```
l_k(b^ω)/l_k(a^ω),   l_l(b^ω)/l_l(a^ω).
```

Sie sind verschieden, weil l_k,l_l auf span(a^ω,b^ω) unabhängig sind. Beide müssen folglich unter den β-Werten der Y-Faser p_j auftreten (Eigenwerte eines Quotienten sind Eigenwerte des Gesamtoperators). Für dim W_p=1 sind es exakt deren zwei β-Werte. Bei mehreren Ω-Zeilen mit genau drei aktiven Punkten an derselben Faser muss dieser Spektralfilter gleichzeitig gelten.

### 3.3 hergeleitet (Prosa) – Faserdimensionen und ein Filter aus dem exakten Kern von L

Aus F^Y=W⊕βW und Blockdiagonalität folgt F^{Y_p}=W_p⊕β_p W_p, also |Y_p|=2d_p mit d_p=dim W_p, Σ_p d_p=19. Die β-Werte auf einem nichtleeren Block können nicht sämtlich gleich sein. Schreibe P* für den eindeutigen projektiven Schnittpunkt von ℓ=0 und ℓ′=0, einer Basis von Λ. Weil W=JP₁|Y und Aᵢ auf W_p als Skalar wirken, gilt

```
W_p=H_p+F j*_p.
```

Für p≠P* liefern die beiden Relationen aus Λ bereits j*_p∈H_p. Somit d_p=dim H_p≤3; wenn der Vektor der drei kubischen Komponenten κ₀(p) nichtnull ist, sogar d_p≤2. Am eventuell affinen P* gilt d_p≤4, und dort müssen auch die beiden F₂(p*),F′₂(p*) als Relationen auf H_p verschwinden. In Fall 1a liegt P* im Unendlichen, also gibt es keinen solchen Y-Ausnahmeblock. Im Fall 1b ist P*=(α₁,α₂). Diese Schranken ersetzen die für den anderen charakteristik-2-Fall benutzte globale d_p≤2-Annahme.

Außerdem ist Γ|W_p injektiv: Falls Γ(w)=0 für w∈W_p, hat der Lift x∈K′ Unterstützung auf Y_p, und aᵢx=pᵢx∈K′. Nach (17.2) ist x∈J. Ein nichtnulliger solcher x hätte einen linearen Annullator, entgegen K35a. Folglich hat jede Faser mindestens d_p aktive Ω-Zeilen.

Setze M=L aus (16.8), also die Ω-Paarabbildung auf V³. Ihr Kern hat exakt k_L=3t−22, also 2 bzw. 5 Dimensionen. Für jeden Faserblock, der vollständig gut ist und auf genau d_p Ω-Zeilen aktiv ist, gilt: Γ(W_p)=F^{I_p}, wobei I_p der aktive Ω-Träger ist. Auf diesen Zeilen ist ρ(w)=((pᵢ−aᵢ)/cᵢ)Γ(w) (wähle ein nichtnulliges cᵢ je Zeile); der Faktor ist wegen FE nichtnull. Also F^{I_p}⊆im ρ. Sei I_* die Vereinigung solcher I_p. Im Zweig imρ=V folgt F^{I_*}⊆V. Jeder einzelne Koordinatenvektor e_ω mit ω∈I_* liefert unabhängig einen Kernvektor von M, weil seine drei Minorenprodukte wieder in V liegen. Daher |I_*|≤k_L. Im Zweig dim(imρ/V)=1 gilt stattdessen dim(V∩F^{I_*})≥|I_*|−1. Die drei Bedingungen Δq,c₂q,c₁q∈V auf q∈F^{I_*} kosten höchstens je eine Dimension; somit |I_*|−3≤k_L. Dies ist ein konkreter Filter für die dünn besetzten Faserblöcke.

Fundstellen: (17.1), (17.2); chatgpt-16 (16.6)–(16.8); gemini-15 Schritt 4A; chatgpt-4 K35a; FE. Die Spektral- und Kernfilter sind hier aus diesen Identitäten abgeleitet.

## 4. hergeleitet (Prosa) – Konstanz, kubische Ebenenteilbarkeit und Θ-Rang

### 4.1 hergeleitet (Prosa) – konstante Rohkoeffizienten ohne Rahmenwechsel

Bezeichne die Rohzeilen mit A_i,B_i, D_z=A₀+zB₀, q_z=q−zp_β (p_β ist die feste Koeffizientenabbildung), und K′=D_z^{-1}C mit C dem konstanten Roh-Ausgabekern. In diesem Abschnitt ist A_i die Rohzeile, nicht die Y-Multiplikation A_i^Y. Für eine Syzygie j_i=q_z ξ_i betrachte wie in L4 das Polynom R(X;ξ)=Σ(A_i+XB_i)(q−Xp_β)ξ_i. Aus R(z)=R′(z)=R″(z)=0 (u=Q=0, 2≠0) folgt R(X;ξ)=0 identisch. Folglich ist der Syzygienraum in Eingabekoeffizienten der erweiterte Kern der drei konstanten Koeffizientenmatrizen. Für H betrachtet man die beiden gerichteten Relationen gleichzeitig; auch der gemeinsame Lösungsraum und seine Projektion auf ξ sind konstant. Wegen der Injektivität von q_z und der Eindeutigkeit der Fortsetzungen kann man daher eine Basis h₁,h₂,h₃=q_z ξ₁,₂,₃ mit konstanten ξ wählen, und auch a_i h_l=q_z η_il mit konstanten η_il.

Die neun Eingabekoeffizienten von HP₁ sind unabhängig. Ergänze sie durch konstantes ξ*, also j*=q_z ξ*. Die Projektion des konstanten Syzygienraums auf die drei j*-Koeffizienten hat Kern der Dimension 9 (Syzygien von HP₁³, dessen Auswertung Rang18 hat). Ihr Bild ist genau Λ und hat Dimension2. Folglich lassen sich eine Basis ℓ,ℓ′ von Λ und die zugehörigen Koeffizienten von F₂,F′₂ relativ zur konstanten Eingabebasis von H konstant wählen. Damit ist auch κ₀ relativ zu dieser Basis konstant. Dies ist eine Basiswahl in den Eingabe- und Relationsräumen, kein Wechsel des Scherrahmens.

Auf Ω gilt wegen N3 für h=q_z ξ mit konstantem ξ:

```
π(h)=p_β ξ=−b₀h,
A₀p_β ξ=−B₀qξ,
h(z)|Ω=D_z · h̃,  mit konstantem h̃∈F₀^Ω.
```

Für die letzte Aussage genügt koordinatenweise die Teilbarkeit des linearen Polynoms qξ−zp_βξ durch die nichtnullige Zeile D_z (auch wenn A₀ an einer Stelle null ist). V ist ebenfalls konstant, nämlich im(q|Ω)+im(p_β|Ω). Die projektiven Ω-Geraden sind die festen Roh-Ebenen span(A^ω,B^ω); die Y-Punkte sind konstant. Die normalisierte Minorenzeile ist D_z^{-2} mal der rohe Normalenvektor n_ω=A^ω×B^ω. Θ-Injektivität auf den neun Koszul-Syzygien von H ergibt daher die Unabhängigkeit der neun Vektoren n_{ω,i} h̃_l(ω), i=0,1,2, l=1,2,3, als Funktionen auf Ω. Auf jeder Teilmenge von Ω mit N Stellen besitzt diese Matrix Rang mindestens N−2, da zwei zusätzliche Syzygien-Spalten sie zur invertierbaren 11×11-Θ-Matrix ergänzen.

Fundstellen: Übergabe L4 (Polynom R und Koeffizienten), T7; chatgpt-6 §3; chatgpt-16 §1; chatgpt-13 B1. Kein Rückgriff auf eine Ableitungs-Konstanzbehauptung in positiver Charakteristik; die Konstanz folgt hier aus den drei Koeffizientenidentitäten.

### 4.2 hergeleitet (Prosa) – Polarisation je Rohgerade und Gruppenrang

Die Rechnung (16.1)–(16.2) ist korrekt. In Rohkoordinaten schreibe j*=q*−zp* (p*=p_βξ*, nicht der projektive Punkt P*). Auf jeder Ω-Stelle ω gibt es mit u_ω=(h̃₁(ω),h̃₂(ω),h̃₃(ω)) die beiden homogenen Identitäten in unabhängigen Variablen s,t:

```
ℓ(sA+tB)(s q*−t p*) = F_{2,u_ω}(sA+tB),
ℓ′(sA+tB)(s q*−t p*) = F′_{2,u_ω}(sA+tB).           (17.5)
```

Hier bedeutet F_{2,u} die skalare quadratische Form mit den drei H-Koeffizienten durch u ausgewertet; die Rohzeilen und q*,p* werden an ω genommen. Dies folgt aus (16.1) durch Einsetzen a+Xb=(A+(z+X)B)/D_z, h=D_z h̃ und Homogenisierung. Für jede feste Ω-Gerade L definiere den linearen Raum

```
D_L={u∈F₀³: ∃ lineare Form G auf L,
     F_{2,u}|L=ℓ|L·G, F′_{2,u}|L=ℓ′|L·G}.
```

Mindestens eine der beiden Linearformen ist auf L nicht identisch null, also ist G eindeutig und linear in u. Folglich u_ω∈D_L und G(A)=q*, G(B)=−p*. Insbesondere ist u_ω≠0: Andernfalls wäre G=0, also auch q*=p*=0. Sämtliche Eingabevektoren von J würden an ω verschwinden (HP₁ und j*), entgegen Z=F^Ω. Damit gilt die Inzidenzbedingung §3 für jede der elf Ω-Stellen.

Die zwei zusätzlichen Syzygien können als j_i=l_i j*−Σ_j a_j h_ij und analog für ℓ′ gewählt werden. Aus der Symmetrie und u=0 folgt

```
D_z Θ(j) = (ℓ(B)q*+ℓ(A)p*)/2
         = (ℓ(B)G(A)−ℓ(A)G(B))/2.
```

Dies ist eine alternierende Bilinearform in A,B, linear in u für festes L; analog für ℓ′. Bezogen auf eine feste Basis der Roh-Ebene L skalieren diese beiden Spalten und die neun Koszul-Spalten je ω mit demselben von null verschiedenen Determinantenfaktor. Die elf Θ-Zeilen sind unabhängig. Deshalb gilt für die Gruppe I_L der Ω-Stellen mit derselben Geraden:

```
|I_L|≤dim D_L≤3.
Ist κ₀|L nicht identisch null als H-wertiges Polynom,
dann |I_L|≤2.                                     (17.6)
```

Denn D_L liegt im Kern der Restriktionsabbildung u↦κ_{0,u}|L, die dann nichtnull ist. Für eine beliebige projektive Stelle P dürfen höchstens acht Ω-Stellen Geraden durch P besitzen: Deren Normalen liegen in P^⊥ (Dimension2), die neun Koszul-Spalten besitzen auf diesen Zeilen daher Rang höchstens6 und die zwei weiteren Spalten erhöhen ihn höchstens auf8.

Zusatz aus (16.8): V|I_L=F^{I_L} für jede solche Gruppe. Denn auf I_L kann man durch einen konstanten formalen Basiswechsel der drei Eingabekomponenten (keine Umnormierung) die Rohzeilen A,B in eine feste zweidimensionale Ebene bringen. Die Einschränkung der surjektiven Ω-Paarabbildung benutzt dann nur zwei Kopien von V|I_L. Also 2 dim(V|I_L)≥2|I_L|. Zudem gilt Σ_L dim(V∩F^{I_L})≤3t−22: Jede solche Komponente liefert einen eigenen Kernvektor der Paarabbildung, indem man sie mit den drei konstanten Komponenten einer Normalen der Gruppe multipliziert (die rohe Paarabbildung hat denselben Kern wie die normierte). Die Gruppen sind disjunkt.

### 4.3 hergeleitet (Prosa) – κ₀ hat Koeffizientenrang≥2 und keinen gemeinsamen Teiler vom Grad≥2

Zunächst die nachgerechnete Nichtteilbarkeit aus chatgpt-16 §4: Kein L∈Λ\{0} teilt alle Komponenten von κ₀. Ergänzt man L zu einer Basis von Λ, folgt sonst L|F_L (komponentenweise) aus κ₀=L′F_L−LF_L′. Dann wäre L(a)(j*−G(a))=0 mit G∈H⊗P₁, ein Widerspruch zu K35a. Insbesondere ist kein gemeinsamer linearer Faktor von κ₀ eine Gerade durch P*.

Angenommen κ₀=h⊗P mit h≠0 und skalarer kubischer Form P. Θ-Injektivität auf den drei Koszul-Syzygien für h verlangt, dass die Normalen auf supp(h̃) mindestens drei unabhängige Richtungen spannen. P muss wegen (17.5) alle zugehörigen Geraden als Faktoren enthalten. Als kubisches Polynom ist es dann ein Produkt genau dreier Linearformen. Weil P(P*)=0 (κ₀ liegt im Ideal (ℓ,ℓ′)), geht eine dieser Geraden durch P*, entgegen der Nichtteilbarkeit. Damit ist Koeffizientenrang1 ausgeschlossen.

Sei nun ein gemeinsamer quadratischer Teiler G₂ vorhanden. Dann κ₀=G₂ R mit H-wertiger Linearform R. Ihr Koeffizientenrang r ist 2 oder3. Schreibe R=Σ_{j=1}^r h_j l_j mit h_j∈H und l_j∈P₁ jeweils unabhängig.

- Hat G₂ keinen linearen Faktor über F, dann muss jede Ω-Gerade, auf der (h̃₁,…,h̃_r) nicht vollständig verschwindet, durch die skalare Linearform R_u definiert werden. Der Normalenvektor ist dort proportional zu Σ u_j l_j. Die Zeilen u⊗n der Koszul-Matrix für diese r H-Vektoren liegen somit im linearen Bild von Sym²(F^r), Dimension≤r(r+1)/2<3r. Das widerspricht der Unabhängigkeit der 3r Koszul-Spalten.
- Hat G₂ lineare Faktoren, ist es ein Produkt zweier Linearformen (gegebenenfalls gleich). Keine liegt in Λ; also G₂(P*)≠0. Folglich R(P*)=0 und man kann R=ℓ′h−ℓh′ mit unabhängigen h,h′∈H schreiben (r=2). Aus κ₀=ℓ′F₂−ℓF′₂=G₂(ℓ′h−ℓh′) folgt durch Teilerfremdheit F₂=G₂h+ℓG und F′₂=G₂h′+ℓ′G mit G∈H⊗P₁. Auf jeder Ω-Geraden durch P* liefert (17.5) F_{2,u}(P*)=F′_{2,u}(P*)=0, also h̃=h̃′=0 dort. Auf jeder anderen Ω-Geraden außerhalb der beiden G₂-Faktoren muss, falls (h̃,h̃′)≠(0,0), deren lineare Form die nichtnullige Linearform R_u teilen und somit in Λ liegen. Das wäre wiederum eine Gerade durch P*. Daher sind beide Vektoren auf höchstens den zwei Faktorgeraden unterstützt. Ihre sechs Koszul-Spalten hätten Rang höchstens 2·2=4, Widerspruch.

Ein gemeinsamer Teiler vom Grad3 würde Koeffizientenrang1 bedeuten und ist bereits ausgeschlossen. Somit:

```
rk_H κ₀ ∈ {2,3},
grad gcd(κ₀-Komponenten) ≤1;
ein möglicher gemeinsamer linearer Faktor liegt nicht in Λ.   (17.7)
```

Zusammen mit (17.6) gibt es mindestens sechs verschiedene Ω-Geraden ohne gemeinsamen linearen Faktor. Mit einem solchen Faktor sind mindestens fünf nötig (höchstens eine Gruppe Größe3, alle anderen Größe≤2). Diese Angaben sind notwendige, keine bereits ausgeschlossenen Inzidenzkonfigurationen.

Zusatz bei einem gemeinsamen Faktor L: Dies ist ein weiterer konkreter Filter. Wähle nur für die formalen Polynome die Basis X=ℓ,Y=ℓ′,Z=L; sie ist unabhängig, weil L∉Λ. Schreibe nach Abzug eines gemeinsamen linearen G wie oben F₂=L G₁, F′₂=L G₂′ mit G₁=Xa+Yb+Zc, G₂′=Xd+Ye+Zf (a,b,c,d,e,f∈H). Die Subtraktion bedeutet j* durch j*−G(a) zu ersetzen, keine Rahmenänderung. Der Rest nach dem Faktor L ist R₂=−X²d+Y²b+XY(a−e)+YZc−XZf. Auf jeder Ω-Geraden n=(n_x,n_y,n_z)≠L gilt R_{2,u}|n=0. Falls n_z≠0, ist R_{2,u}=n·(u₁X+u₂Y), weil R₂(P*)=0. Koeffizientenvergleich liefert

```
d_u n_z−f_u n_x=0,
b_u n_z−c_u n_y=0,
(a−e)_u n_z−c_u n_x+f_u n_y=0.
```

Bei n_z=0 folgen c_u=f_u=0 aus F₂(P*)=F′₂(P*)=0; dieselben drei Gleichungen gelten also auch dort. Dies sind drei lineare Funktionale auf der 9-dimensionalen Koszul-Zeilenstruktur u⊗n, die außerhalb der Faktorgerade verschwinden. Wegen des vollen Koszul-Ranges9 muss ihre gemeinsame Rangzahl auf den Zeilen der Faktorgerade angenommen werden. Dort ist n=(0,0,1) bis Skalar, so dass der Rang der drei formalen Funktionale höchstens dim span(d,b,a−e) und höchstens |I_L| sein muss. Insbesondere erzwingen drei unabhängige Funktionale genau drei Ω-Stellen auf L. Die beiden zusätzlichen Θ-Syzygien (mit dem so ergänzten j*) verschwinden auf dieser Gruppe, denn (17.5) gibt q*=p*=0 dort. Das ist noch kein Widerspruch, aber ein engerer Gleichungsfilter für einen gemeinsamen Faktor.

Fundstellen: chatgpt-16 §1, §4, chatgpt-13 B1–B3; Übergabe T7, L4; chatgpt-4 K35a. Die Gruppen- und Teilbarkeitsargumente benötigen keine Aussage über die Invarianz eines Defekts unter Umnormierung.

## 5. hergeleitet (Prosa) – die zwei t=8-Unterfälle und der t=9-Haushalt

### 5.1 hergeleitet (Prosa) – konstante Rohraumstruktur

Sei W⁰=C|Y mit konstantem Rohgraphen Γ⁰:W⁰→F₀^Ω, K′=D_z^{-1}C. Auf Y sind die a-Punkte p unabhängig von z. Die Multiplikation mit D_z identifiziert W mit W⁰⊗F. Der gute Raum G⁰ (Lift von K′_good in Rohkoordinaten auf Y) ist konstant: Seine Bedingungen sind Γ⁰(n_ω(A^Y)w)_ω=0 mit den konstanten Rohnormalen n_ω und den konstanten Y-Fasermultiplikationen A^Y. Dies ist genau (16.8)/(V1) auf dem betreffenden Unterraum; keine Normalisierungsänderung.

Auch ρ besitzt auf G⁰ ein konstantes lineares Büschel. Für w∈G⁰ (Rohkoordinate) wähle je ω ein i mit Δ_{0i}=A₀Bᵢ−AᵢB₀≠0. Dann

```
ρ(D_z^{-1}w)_ω = [D_z Γ⁰(Aᵢ^Y w)_ω−(Aᵢ+zBᵢ)Γ⁰(w)_ω]/Δ_{0i}
                = ((R₀+zR₁)w)_ω.                         (17.8)
```

Hier bezeichnet D_z^{-1}w den entsprechenden K′-Lift. Die beiden konstanten Matrizen R₀,R₁ sind auf G⁰ definiert. Auf einem vollständig guten Faserblock p ist das ausdrücklich der zeilenweise Faktor θ_{ωp}+zη_{ωp}, mal Γ⁰(w), mit

```
θ_{ωp}=(pᵢA₀−Aᵢ)/Δ_{0i}, η_{ωp}=(pᵢB₀−Bᵢ)/Δ_{0i},
B₀θ_{ωp}−A₀η_{ωp}=1,  p=θ_{ωp}B−η_{ωp}A  auf aktiven Zeilen.
```

Setze C_J als konstanten Rohspann der Y-Einschränkungen der drei Koeffizientenmatrizen A₀q, B₀q−A₀p_β, B₀p_β. Für jede konstante Eingabekoordinate ξ ist x(z)=D_z q_z ξ die rohe J-Spalte. Dann sind x(z), −x′(z), B₀p_βξ die Rohspalten von j, κ(j), b₀π(j); ihre Spanne auf Y ist bei festem generischem z gerade C_J⊗F (dreieckiger invertierbarer Koeffizientenwechsel). Nach (16.6) liegt C_J in G⁰ und ρ(C_J)=V. Nach (17.2) ist der Kern auf C_J genau der rohe J-Raum der Dimension10. Also

```
dim C_J=10+t.                                      (17.9)
```

Da V konstant ist, bilden sowohl R₀ als auch R₁ den konstanten Raum C_J nach V ab (Koeffizientenvergleich in z). Diese Aussage ist auch bei 2≠0 und positiver Charakteristik gültig; kein Schluss aus formaler Ableitung allein.

### 5.2 hergeleitet (Prosa) – t=9

Hier G⁰=C_J=W⁰, R₀,R₁ bilden W⁰ nach V ab, kerρ=J. Alle elf Ω-Zeilen erfüllen (V1), den Drei-Punkte-Filter (17.3), gegebenenfalls (17.4), die Gruppenrestriktionen (17.6), die kubische Bedingung (17.7) und die Faserdimensions-/Kernfilter §3.3. Insbesondere hat der gemeinsame Kern von Δ,c₂,c₁ auf V exakt Dimension5, und die dünn besetzten Blöcke aus §3.3 dürfen zusammen höchstens fünf Ω-Stellen abdecken. Kein Widerspruch aus diesen Bedingungen allein hergeleitet.

### 5.3 hergeleitet (Prosa) – t=8, vollständig gut

Nach Ausschluss von dim H_{K′}=11 bleibt im vollständig guten Fall dim G⁰=19, rkρ=9, dim C_J=18. Alle Inzidenzbedingungen von §3–4 gelten weiterhin. Die Quotientenabbildung von ρ modulo V hat Rang1; wegen (17.8)–(17.9) gibt es ein konstantes nichtnulliges Funktional φ auf W⁰ mit kerφ=C_J und zwei konstante Vektoren u₀,u₁∈F₀^Ω/V, nicht beide null, so dass

```
(R₀+zR₁)w mod V = (u₀+zu₁)φ(w).                (17.10)
```

Insbesondere muss für jede Faser p mit φ|W⁰_p≠0 der gemeinsame nichtnullige Quotientenvektor u₀+zu₁ in der Projektion des Koordinatenraums der aktiven Ω-Geraden durch p nach F^Ω/V liegen. Der exakte Kern der Paarabbildung hat hier Dimension2; der Filter für die dünnen Blöcke lautet wegen der einen zusätzlichen ρ-Dimension |I_*|≤5.

### 5.4 hergeleitet (Prosa) – t=8, genau eine fehlende good-Dimension

Hier G⁰=C_J ist eine konstante Hyperebene, rkρ=8, imρ=V. Die Geradenabweichung hat Rang eins. Es gibt also konstante u∈F₀^Ω\{0}, φ∈(W⁰)^*\{0} mit kerφ=C_J, so dass

```
Γ⁰(n_ω(A^Y)w)_ω = u_ω φ(w)  für alle w∈W⁰.    (17.11)
```

Auf der Faser p lautet dies n_ω(p) m⁰_{ω,p}=u_ω φ_p. Damit sind alle Zeilen mit u_ω=0 vollständig gut. Jede Zeile mit u_ω≠0 hat denselben Off-Line-Träger P_φ={p:φ_p≠0}; kein Punkt von P_φ liegt auf irgendeiner dieser schlechten Geraden. Auf diesem Träger ist die Rohzeile exakt

```
m⁰_{ω,p}=u_ω φ_p/n_ω(p).
```

Außerhalb von P_φ verschwindet sie off-line. Die Anteile auf der Geraden selbst bleiben unbekannt. Für alle Zeilen gelten (17.3) und die dortigen Konikenfilter, für die guten zusätzlich der Drei-Punkte- und Spektralfilter. Bei vollständig guten Blöcken (insbesondere φ_p=0) gilt der dünne Kernfilter |I_*|≤2.

In beiden t=8-Zweigen muss P_φ mindestens drei verschiedene Punkte enthalten; bei genau drei sind sie kollinear. Dazu identifiziere φ_z(w)=φ(D_z w) auf W. Es annihiliert J_Y und damit H_Y P₁. Falls sein Faserträger aus höchstens zwei Punkten oder drei nichtkollinearen Punkten besteht, trennen affine Linearformen diese Punkte, so dass jedes φ_{z,p} auf H_p verschwinden muss. Damit annihiliert φ_z den gesamten A-Modul von H_Y. In Fall 1a erzeugt dieser Modul W. In Fall 1b genügt zusätzlich φ_z(j*_Y)=0, weil W=HP₂|Y⊕F j*_Y. In beiden Fällen wäre φ=0. Das ist unmöglich. Falls P_φ kollinear ist, braucht jede schlechte Zeile mindestens zwei aktive Punkte auf ihrer eigenen Geraden, die nicht auf der P_φ-Geraden liegen: Sonst könnte eine Konik als Produkt der P_φ-Geraden und einer anderen Geraden als L_ω den gesamten Träger annullieren, entgegen (17.3).

Fundstellen: chatgpt-16 (16.6)–(16.8); (17.2), (17.8), (17.9); gemini-15 Schritt 2.1; Übergabe §5.1 (Rohrahmen). Diese Rank-eins-Formen sind notwendige Gleichungen, keine konstruierte Realisierung.

## 6. offen – verbleibende Konfiguration, getrennte Bedingungen für 1a und 1b

Die drei noch nicht ausgeschlossenen Haushalte sind:

| t | dim H_{K′} | dim K′_good | rkρ | dim ker L | dim C_J |
|---|---:|---:|---:|---:|---:|
| 9 | 10 | 19 | 9 | 5 | 19 |
| 8 | 10 | 19 | 9 | 2 | 18 |
| 8 | 10 | 18 | 8 | 2 | 18 |

Zusätzlich zu den jeweiligen Gleichungen in §5 sind gleichzeitig zu erfüllen:

1. Konstant 11 Ω-Stellen, nichtnullige H-Koeffizienten u_ω, Geraden L_ω, voller Rang der elf Θ-Spalten (neun Koszul- plus zwei explizite Spalten aus §4.2). Gruppengrößen und Inzidenzränge (17.6), keine übermäßige Konkurrenzenzahl (>8 Stellen auf Geraden durch denselben Punkt), surjektive Einschränkung V|I_L.
2. Y-Fasern mit Σd_p=19, |Y_p|=2d_p, W_p=H_p außer möglicherweise bei P*, Blockgraphen und β-Spektren; (17.1), (17.3), gegebenenfalls (17.4), dünne Blockfilter §3.3.
3. V konstant als Spanne von q|Ω,p_β|Ω (insbesondere Aᵢ h̃_l,Bᵢ h̃_l und q*,p*). Die rohe Ω-Paarabbildung ist surjektiv und besitzt den exakten Kern nach (16.8). Nicht nur eine skalare Rangabschätzung, sondern die vollständige Gleichung mit den drei rohen Minoren ist zu erfüllen.
4. Zwei konstante unabhängige Linearformen ℓ,ℓ′, die quadratischen H-wertigen F₂,F′₂ und κ₀∼ℓ′F₂−ℓF′₂. Einzige globale kubische Relation, keine quadratische Relation auf H, (17.5), (17.7), Y-Transfer (16.4) in jedem Grad. Die Y-kubischen Relationskerne besitzen Dimension11 bzw.12 gemäß chatgpt-16 §4.1. Die vorgegebenen tatsächlichen Evaluationsränge sind mit diesen Gleichungen zu kontrollieren.
5. Fall 1a: ℓ=X₀, j*=Q₀(a)∈HP₂\HP₁, P* im Unendlichen, HP₃|Y=W. Auf Ω v*=π(j*)+b₀j*=−D_cQ₀(a)≠0 als Vektor und Q₀(c)=0. Die Nichtnullheit folgt aus v*=2Θ(j*−y₀,−y₁,−y₂) für die nichtnullige Syzygie aus chatgpt-6 §3. Fall 1b: ℓ_i=X_i−α_iX₀, D_cF_i=c_i j*−(a_i−α_i)v*, F_i(c)=−c_i v*; P*=(α₁,α₂). dim HP₃|Y=18 oder19, bei 18 ist HP₂|Y A-invariant und W/(HP₂|Y) hat Eigenpunkt P*. Dies sind die nachgerechneten Bedingungen aus chatgpt-16 §4/4.1; die Polarisierung (16.2) ergibt sie durch Koeffizientenvergleich b=b₀a+c.

Keiner dieser drei Haushalte ist hier als bilineares Verfahren realisiert. Insbesondere dürfen die guten Geradenbedingungen im dritten Zweig nur für die nach (17.11) guten Zeilen benutzt werden. Die ganze Inzidenzliste kann noch unverträglich sein; ein Schluss allein aus der Zahl elf oder aus den Mindestens-drei-Punkte-Bedingungen ist nicht hergeleitet.

Kleinste fehlende Aussage für einen vollständigen Ausschluss: Die in §4 beschriebene konstante kubische Ebenenrelation und der volle Θ-Rang sind mit der Graphkopplung (17.1) sowie den drei Alternativen (17.9)–(17.11) unverträglich. Als reine gemeinsame Rangzielgröße genügte t≥10, aber aus der bisherigen Kopplung folgt diese Untergrenze noch nicht. Für die beiden t=8-Zweige genügt zunächst der Ausschluss einer konstanten Hyperebene C_J, die alle drei rohen J-Koeffizientenräume enthält und genau die Form (17.10) oder (17.11) zulässt. Für t=9 ist der konkrete nächste Test die gleichzeitige Inzidenz-/Spektralkopplung von (17.4) und dem Gruppenrang (17.6), nicht eine erneute Anwendung der bereits gesättigten Schranke K47.

## 7. hergeleitet (Prosa) – m=11 (kurz)

Beim gegebenen d=g=e=0-Tupel gilt p=0, |Y|=42=2k, |Ω|=12, Z=F^Ω (chatgpt-16 §6). Die Graphformeln (17.1), die Konikenbedingung (17.3), die blockdiagonalen Operatoren, der Rohkonstanzschluss für die Syzygien und die affine ρ-Büschelform (17.8) übertragen sich. Mindestens neun Ω-Stellen besitzen ein nichtnulliges H-Bild (Rang der neun Koszul-Spalten); auf diesen gilt bei (V1) die Drei-Punkte-Folgerung. Der Paarabbildungskern besitzt exakt 3t−24∈{0,3,6}, t∈{8,9,10}. Für t=10 ist K′_good=K′ und H_{K′}=J bereits nach (16.6) zwingend, also gelten dort die guten Inzidenz- und dünnen Blockfilter. Nicht unmittelbar übertragbar sind (17.2) für die kleineren t, die Einzigkeit der kubischen Relation und die daraus abgeleiteten Gruppen-/Teilerbedingungen: J/HP₁ besitzt Dimension2 und S/HP₂ Dimension3 (chatgpt-13 B4). Deshalb wird hier kein m=11-Unterfall ausgeschlossen.

## 8. offen – Status und Quellen

Hergeleitet (Prosa): die erneute Rechnung von (16.5), beide generischen Richtungsabschlüsse für m=10, H_{K′}=J und damit der Ausschluss eines t=8-Unterfalls; Drei-Punkte-Folgerung mit S₀, Koniken-/Spektralfilter, Rohkonstanz und Gruppenrang, Koeffizientenrang≥2 und gemeinsamer Teilergrad≤1, konstante Hyperebene und die zwei Rank-eins-Formen für t=8. Offen: vollständiger Ausschluss der drei übrigen Haushalte, insbesondere ob die Inzidenz- und Graphgleichungen gleichzeitig realisierbar sind. Keine numerischen Tensorversuche, kein Lean, keine Repo-Änderung, keine Neuheitsbehauptung. Die Herleitungen benötigen unabhängiges Gegenlesen, besonders §2, §4.2/4.3 und §5.

Quellen am Commit `db4a2ba37bef9d778e44450a8696ef4975cba0af`, Pfade relativ zu `erkundung/steigung-150-31/`:

- `quadratisch/chatgpt-16-m10-kubische-relation-y-transfer.md`, (16.1)–(16.8), §§4,4.1,6.
- `quadratisch/pruefung-m10-y-transfer.md`, Lesung und Hinweise.
- `quadratisch/chatgpt-6-m10.md`, §3, K47, Fall 1a/1b.
- `quadratisch/chatgpt-13-m16-m10-restfaelle.md`, B1–B4.
- `quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md`, §3 (Koszul-Abschluss bei e=0).
- `quadratisch/chatgpt-4-kette.md`, K35a, K35.
- `quadratisch/gemini-15-char2-m9-v1-v2.md`, Schritte 2.1, 2.3, 3, 4A.
- `quadratisch/pruefung-char2-m9-v1-v2.md`, Lesung.
- `uebergabe-chatgpt.md`, §1.1/1.2 (T7, T8, K1, D1), §2.2 (D2*, u,Q), §5.1/5.4 (Rohrahmen, L4).
