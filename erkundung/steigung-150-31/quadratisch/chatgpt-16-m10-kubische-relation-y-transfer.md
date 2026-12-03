Außerhalb der Stufen, ungeprüft, kein Status.

# m = 10, Fall 1: kubische Restrelation und Transfer über Y

## 0. hergeleitet (Prosa) – Stand und Ergebnis

Gelesen: main bei `554639989cbccf128c2c179f7bf36cd7375900cc` (nach PR 420), insbesondere chatgpt-6 §3, chatgpt-13 B1–B3, gemini-15 Schritte 2.1, 2.3, 3 und die zugehörige Lesung. In der bisher nicht gegengelesenen Identität B3 finde ich keinen Fehler. Eine notwendige Präzisierung beim Transfer aus Charakteristik 2: Dort sind π(j)+b₀j und κ(j)=π(j)−b₀j gleich; bei 2≠0 darf man nur κ(j) ohne Weiteres als Element von K′ verwenden. Auch die char-2-Folgerung T_p≠0 aus der Injektivität des Quadrierens ist nicht übertragbar.

Ergebnis: B3 lässt sich vollständig herleiten. Der Transfer über Y gilt für beliebigen Polynomgrad, nicht nur für Grad drei. Die neue notwendige Rangschranke lautet

```text
8 ≤ dim(J|Ω + π(J)|Ω) ≤ 9.
```

Bei Rang neun ist K′_good=K′ und H_{K′}=J. Bei Rang acht gibt es noch einen möglichen Dimensionsverlust. Kein vollständiger Ausschluss.

Ein gemeinsamer generischer Scherrahmen mit SC, FE, 2≠0; F der Funktionenkörper. a₀=1, c₀=0, cᵢ=bᵢ−aᵢb₀. Alle Produkte werden punktweise ausgewertet. Polynomgrade sind bei Bedarf homogenisiert mit X₀; das zusätzliche X in Abschnitt 1 ist eine unabhängige formale Variable. Die vorgegebenen Dimensionen werden übernommen, nicht neu enumeriert.

## 1. hergeleitet (Prosa) – vollständige Polarisierung (B3)

Schreibe ℓ=Σᵢ lᵢ Xᵢ und F₂=Σᵢⱼ XᵢXⱼ hᵢⱼ mit hᵢⱼ=hⱼᵢ∈H; F₂ ist hier das im Auftrag mit F bezeichnete Polynom mit Vektorkoeffizienten. Die symmetrische Darstellung ist wegen 2≠0 zulässig und wegen der Injektivität von H⊗P₂ eindeutig. Es gelte ℓ(a)j*=F₂(a). Setze yᵢ=Σⱼ aⱼhᵢⱼ∈J und jᵢ=lᵢj*−yᵢ. Dann liegt j=(jᵢ) in J³₀.

Da D=0, verschwinden u(j)=Σ aᵢπ(jᵢ)−Θ(j) und Q(j)=Σ bᵢπ(jᵢ). Auf Ω gilt π(aⱼh)=−bⱼh für h∈H (N3; auch direkt aus D2*, u_i=0 und ψ=0). Daher gilt auf Ω:

```text
π(yᵢ) = −Σⱼ bⱼhᵢⱼ,
ℓ(a)π(j*) + Σᵢⱼ aᵢbⱼhᵢⱼ
  = ℓ(b)j* − Σᵢⱼ bᵢaⱼhᵢⱼ,
ℓ(b)π(j*) + Σᵢⱼ bᵢbⱼhᵢⱼ = 0.
```

Wegen der Symmetrie sind das exakt die beiden Identitäten

```text
ℓ(b)j* − ℓ(a)π(j*) = 2Σᵢⱼ aᵢbⱼhᵢⱼ,
−ℓ(b)π(j*) = F₂(b).
```

Zusammen mit der ursprünglichen Relation sind dies die Koeffizienten von X⁰, X¹, X² in

```text
ℓ(a+Xb)(j*−Xπ(j*)) = F₂(a+Xb)       auf Ω.   (16.1)
```

Für ℓ′ und F′₂ folgt dasselbe. Elimination des gemeinsamen Faktors j*−Xπ(j*) liefert ohne Division

```text
κ₀(a+Xb)=0,
κ₀ ∼ ℓ′F₂−ℓF′₂.
```

Da κ₀ homogen vom Grad drei ist, verschwindet das an jeder Ω-Stelle aus seinen H-Koeffizienten gebildete skalare kubische Polynom auf der Ebene span(a,b). Es ist also null oder durch die Linearform dieser Ebene teilbar. Dies gilt auch über endlichen Ausgangskörpern, weil X formal ist. Auf Y gilt b=b₀a, sodass κ₀(a+Xb)=(1+Xb₀)³κ₀(a)=0 ebenfalls gilt. Die einzelne Identität (16.1) wird dagegen nicht auf Y behauptet.

Zusatz für die lokale Auswertung: Setze v*=π(j*)+b₀j*, D_cF₂=Σᵢ cᵢ∂ᵢF₂(a). Aus (16.1) und b=b₀a+c erhält man auf Ω

```text
D_cF₂ = ℓ(c)j* − ℓ(a)v*,
F₂(c) = −ℓ(c)v*.                            (16.2)
```

Ebenso für ℓ′. Die Formeln vermeiden die Division durch ℓ(a), auch an ihren Nullstellen.

Fundstellen: chatgpt-13 B1–B3; chatgpt-6 §3; Übergabe §1.1, §2.2 (D2*, u,Q); K52/N3.

## 2. hergeleitet (Prosa) – Transfer beliebigen Grades über Y

Setze W=K′|Y, β=b₀|Y und Aᵢ=aᵢ|Y als Multiplikatoren. U=0 liefert die Graphdarstellung mit Γ:W→F^Ω und dim W=19. Da K″=K′⊕F^Ω und K″ unter aᵢ invariant ist (d=0, K1), stabilisieren Aᵢ den Raum W.

D=0 bedeutet: Sind x,y∈W mit βx=y, so x=y=0 (eindeutige Lifts nach K′). Insbesondere ist β auf W injektiv und W∩βW=0. Wegen |Y|=38 folgt

```text
F^Y = W ⊕ βW.                              (16.3)
```

Dies erfordert keine Konstanz von β auf den a-Fasern. Im Gegenteil wäre eine solche Konstanz auf einer Faser mit nichtnulligem W-Anteil unmöglich.

Seien j_l∈J und f_l beliebige Polynome, und es gelte Σ f_l(A)j_{l,Y}=0. Definiere κ(j)=π(j)−b₀j∈K′. Dann

```text
x = Σ f_l(A)κ(j_l)_Y ∈ W,
  = Σ f_l(A)π(j_l)_Y,
βx = Σ f_l(A)(b₀π(j_l))_Y ∈ W.
```

Die letzte Inklusion benutzt die vierte Brent-Gruppe und die A-Invarianz von W. Aus (16.3) folgt x=0. Somit:

```text
Σ f_l(A)j_{l,Y}=0 ⇒ Σ f_l(A)π(j_l)_Y=0.      (16.4)
```

Das ist charakteristikfrei und gilt für alle Grade. Insbesondere überträgt sich die Relation κ₀ auf die π-Bilder von H. Auf Ω gilt π(h)=−b₀h für h∈H, sodass jede globale Polynomrelation auf H auch global auf π(H) gilt. Präziser: Auf dem von H durch alle a-Polynome erzeugten Raum ist h↦π(h) daher zu einem wohldefinierten Modulhomomorphismus in den Umgebungsraum fortsetzbar. Das behauptet nicht, dass sein Bild wieder in diesem Raum liegt.

### 2.1 hergeleitet (Prosa) – zwei blockdiagonale Operatoren und Graphformeln

Die direkte Summe (16.3) definiert Operatoren S₀,T:W→W durch

```text
β²w = S₀w + βTw.
```

Wegen der Kommutativität der punktweisen Multiplikatoren und der Eindeutigkeit der Zerlegung kommutieren S₀ und T mit beiden Aᵢ. Sie erhalten also die gemeinsamen a-Faserblöcke W_p. Für j∈J folgt aus b₀π(j)=b₀κ(j)+b₀²j:

```text
S₀(j_Y) = (b₀π(j))_Y,
T(j_Y)  = −κ(j)_Y.
```

Das ist die richtige Vorzeichenfassung von Geminis Schritt 3 bei 2≠0. Für ein homogenes quadratisches f∈P₂ und h∈H ergeben sich aus N3 und den Brent-Gruppen die Graphformeln

```text
Γ(f(A)h_Y)    = f(a)h|Ω,
Γ(T f(A)h_Y)  = (2b₀ f(a)+D_c f(a))h|Ω,
Γ(S₀ f(A)h_Y) = −f(b)h|Ω.                   (16.5)
```

Hier bedeutet f(A) die Auswertung bei (1,A₁,A₂). Zur Kontrolle reicht die Auswertung auf f=XᵢXⱼ: Für T benutze aᵢκ(aⱼh)−cᵢaⱼh∈K′; dessen Ω-Wert ist −(aᵢbⱼ+b₀aᵢaⱼ+cᵢaⱼ)h. Für S₀ benutze bᵢπ(aⱼh)∈K′, dessen Y-Wert Aᵢ(b₀π(aⱼh))_Y und dessen Ω-Wert −bᵢbⱼh ist. Der erste Ausdruck wird wegen T=−κ negiert. Die Formeln gelten einschließlich i=0 oder j=0.

Diese Operatoren sind auf ganz W definiert, auch wenn HP₂ nur 18 der 19 Dimensionen erzeugt. Eine Aussage T_p≠0 folgt in 2≠0 nicht aus Geminis Quadrierargument: z.B. β mit den zwei verschiedenen Werten t und −t und W_p=F(1,1) liefert W_p⊕βW_p=F², aber T_p=0. Das ist nur ein lokales Gegenbeispiel zur Übertragung dieser Zusatzbehauptung.

Fundstellen: gemini-15 Schritt 3 und Lesung; Übergabe §1.1 (Brent-Gruppen, K1), D1; chatgpt-6 §3 (N3, Graph).

## 3. hergeleitet (Prosa) – ρ und ein zweiseitiges Rangbudget

Schreibe Dᵢ(x)=Γ(Aᵢx_Y)−aᵢx_Ω für x∈K′. Setze

```text
K′_good = {x∈K′ : ∃ t∈F^Ω, Dᵢ(x)=cᵢt (i=1,2)},
ρ(x)=t,
H_{K′}={x∈K′: a₁x,a₂x∈K′}.
```

Wegen (c₁,c₂)≠(0,0) an jeder Ω-Stelle ist t eindeutig. Der Kern von ρ ist H_{K′}. J⊆H_{K′}. Die Brent-Gruppen liefern mit dieser Vorzeichenkonvention

```text
ρ(κ(j)) = −j|Ω,
ρ(b₀π(j)) = π(j)|Ω.
```

Denn aᵢκ(j)−cᵢj∈K′ und aᵢb₀π(j)+cᵢπ(j)∈K′. Mit V=J|Ω+π(J)|Ω, t=dim V folgt

```text
10+t ≤ dim H_{K′}+t ≤ dim K′_good ≤ 19.      (16.6)
```

Damit reproduziert der Transfer K47. Das allein macht K47 nicht zur Gleichung.

### 3.1 hergeleitet (Prosa) – untere Schranke acht ohne weiteren Strukturansatz

Betrachte die lineare Abbildung

```text
L : V³ → F^Ω ⊕ F^Ω,
(f₀,f₁,f₂) ↦ (Σ aᵢfᵢ, Σ bᵢfᵢ).
```

Für jedes z₀∈Z=F^Ω gibt es j∈J³₀ mit Θ(j)=z₀ (T7). Wegen u(j)=Q(j)=0 gilt

```text
L(j|Ω)       = (0,z₀),
L(π(j)|Ω)    = (z₀,0).
```

Also ist L surjektiv. Wegen |Ω|=11 folgt

```text
3t ≥ 22 ⇒ t≥8.                              (16.7)
```

Dies benutzt den gesamten Syzygienraum, nicht nur Kos(H). Zusammen mit (16.6) ergibt sich t∈{8,9}. Es bleiben exakt folgende Möglichkeiten für die drei Dimensionszahlen (notwendige, nicht realisierte Haushalte):

| t | dim H_{K′} | dim K′_good | rk ρ |
|---|---:|---:|---:|
| 9 | 10 | 19 | 9 |
| 8 | 10 | 18 | 8 |
| 8 | 10 | 19 | 9 |
| 8 | 11 | 19 | 8 |

Insbesondere H_{K′}=J im Fall t=9. Bei t=8 kann K′_good nur dann von K′ verschieden sein, wenn dim H_{K′}=10 und K′_good Kodimension eins hat. Eine analoge Anwendung auf die beiden Einzelbilder gibt dim J|Ω≥6 und dim π(J)|Ω≥6: Auf (J|Ω)³ hat L im ersten Ausgang Rang dim S|Ω≥dim J|Ω und im Kern dieses Ausgangs das volle zweite Ausgangsbild. Auf (π(J)|Ω)³ gilt die analoge Rechnung mit vertauschten Ausgängen, wobei eine generische Linearkombination der bᵢ auf Ω nirgends null ist.

### 3.2 hergeleitet (Prosa) – exakter Kern und Geraden-Trägerbedingung

Mit Δ=a₁c₂−a₂c₁ ist der punktweise Kern von (a,b) auf Ω die Gerade (Δ,−c₂,c₁). Daher gilt exakt

```text
 dim{q∈F^Ω : Δq,c₂q,c₁q∈V} = 3t−22 ∈ {2,5}. (16.8)
```

Dies ist eine zusätzliche konkrete Bedingung an das Ω-Modell. Für t=8 muss insbesondere dieser gemeinsame Multiplikationskern Dimension zwei haben.

Für ω∈Ω setze L_ω(X₁,X₂)=c₂(ω)(X₁−a₁(ω))−c₁(ω)(X₂−a₂(ω)). Für x∈K′ gilt

```text
Γ(L_ω(A)x_Y)_ω = c₂(ω)D₁(x)_ω−c₁(ω)D₂(x)_ω.
```

Somit ist K′_good=K′ genau Geminis (V1): Die ω-Zeile von Γ ist auf den Y-Fasern der Geraden L_ω=0 getragen. Bei t=9 und in zwei der drei t=8-Haushalte folgt also (V1); im dritten bleibt genau eine fehlende Dimension. Die Operatoren S₀,T aus (16.5) sind bereits blockdiagonal. Die entsprechenden Inzidenzbedingungen sind jetzt auch bei 2≠0 verfügbar, wobei Geminis spezifische char-2-Nichtnullheitsargumente nicht ungeprüft übernommen werden dürfen.

Fundstellen: gemini-15 Schritt 2.1/2.3; chatgpt-6 K47; Übergabe T7, u,Q; chatgpt-13 B3. (16.7)–(16.8) sind die hier hergeleiteten Ergänzungen.

## 4. hergeleitet (Prosa) – die zwei Lagen von j*

Sei Q₀ das eindeutige H-wertige quadratische Polynom, falls j*∈HP₂. In Fall 1a kann ℓ=X₀ und F₂=Q₀ gewählt werden (homogene Notation). Aus (16.2) folgt auf Ω

```text
v* = −D_cQ₀(a),    Q₀(c)=0.
```

Außerdem ist v*≠0: Die Syzygie j=(j*−y₀,−y₁,−y₂) aus chatgpt-6 §3 ist nichtnull (sonst j*=y₀∈HP₁), und v*=2Θ(j) auf Ω. Aus der Θ-Injektivität folgt die Behauptung. Diese beiden Bedingungen sind mit der zweiten Relation in Λ und (16.2) gemeinsam zu erfüllen.

In Fall 1b kann man ℓ=X₁−α₁X₀, ℓ′=X₂−α₂X₀ wählen. Dann lauten die Bedingungen auf Ω für i=1,2:

```text
D_c F_i = c_i j* − (a_i−α_i)v*,
F_i(c)  = −c_i v*.
```

Auf Y wird jede der beiden Ausgangsrelationen auch auf π(j*) und π(H) übertragen (16.4). Die allgemeine Polarisierung in §1 gilt in beiden Fällen.

Zusatz zur einzigen kubischen Relation: κ₀ kann durch keine nichtnullige Linearform L∈Λ teilbar sein. Ergänze L zu einer Basis (L,L′) von Λ. Dann κ₀∼L′F_L−LF_{L′}. Teilbarkeit durch L erzwingt wegen der Teilerfremdheit L|F_L (komponentenweise). Somit F_L=L G mit G∈H⊗P₁, und L(a)(j*−G(a))=0 widerspricht K35a, weil j*−G(a)∈J\{0}. Dies ist eine zusätzliche Einschränkung an die formale kubische Relation, nicht nur an ihre Auswertung auf Ω.

### 4.1 hergeleitet (Prosa) – kubischer Relationsraum auf Y

B1–B2 aus chatgpt-13 geben dim HP₃=29 und dim K₃(H)=1. Da HP₂|Y Dimension18 hat, gilt

```text
 dim HP₃|Y ∈ {18,19},
 dim K_{3,Y}(H) ∈ {12,11}.
```

In Fall 1a ist S=HP₂+j*P₁⊆HP₃; daher tritt nur dim HP₃|Y=19 auf. In Fall 1b ist die kleinere Dimension nur möglich, wenn HP₂|Y bereits ein A-Modul ist: Gleichheit HP₃|Y=HP₂|Y ist genau seine Stabilität unter A₁,A₂. Dann ist W/(HP₂|Y) eindimensional, und die beiden Aᵢ wirken dort mit Eigenwerten αᵢ, weil die Klasse von j* eine Basis ist und (aᵢ−αᵢ)j*∈HP₂ gilt.

Sämtliche 11 bzw. 12 kubischen Y-Relationen übertragen sich nach (16.4) auf π(H)|Y und damit auf T(H|Y), S₀(H|Y) (die Operatoren kommutieren mit Aᵢ). Die einzige globale kubische Relation erfüllt zusätzlich die Ebenenteilbarkeit aus §1. Für einen allgemeinen zusätzlichen Y-Kernvektor gilt diese globale Ebenenteilbarkeit nicht automatisch: sein Ω-Wert kann nichtnull sein.

Fundstellen: chatgpt-6 §3, Fall 1a/1b; chatgpt-13 B1–B3; chatgpt-4 K35a; (16.1)–(16.5).

## 5. offen – verbleibende Konfiguration und nächster Hebel

Die Daten des Auftrags bleiben in Kraft. Zusätzlich gelten die vier Ranghaushalte in §3.1, der exakte Kern (16.8), die polarisierte kubische Relation, die Grad-drei-Kerne auf Y aus §4.1 sowie die blockdiagonalen Graphformeln (16.5). Eine notwendige Schranke t≥10 folgt daraus bislang nicht. Auch t=9 (also Gleichheit in K47) ist nicht erzwungen. Keine der verbleibenden Zahlenkonfigurationen ist als echtes Verfahren konstruiert.

Ein konkreter nächster Angriff wäre, in den beiden Fällen für j* die Relation κ₀ und ihre Teilbarkeit auf jeder Ω-Ebene mit (16.5) und (16.8) zu koppeln. Gesucht ist ein Ausschluss sowohl von t=8 (Kern von L exakt zweidimensional) als auch von t=9 (vollständige Geraden-Trägerbedingung, H_{K′}=J, Kern von L exakt fünfdimensional). Die kleinste gemeinsame fehlende Rangbehauptung bleibt t≥10; für den t=9-Zweig allein genügt ein Widerspruch aus (V1), den beiden blockdiagonalen Operatoren und der einzigen kubischen Relation. Eine Schlussfolgerung aus der bloßen Existenz von S₀,T oder aus einer lokal möglichen Ω-Konfiguration wäre nicht ausreichend.

## 6. hergeleitet (Prosa) – Übertragung auf m=11 (kurz)

Für das d=g=e=0-Tupel mit n=3,s=0 gilt r=54, k=21, dim Z=3m−k=12, dim K″=33. FE und d=0 ergeben F^Ω⊆K″; T8 gibt ker B=L₀=0. Für (u,w)∈D gilt b₀u−w∈F^Ω⊆K″, also u=0, und U⊆L₀=0 liefert w=0. Damit p=0 und D1 ergibt |Y|=2k=42, |Ω|=12, Z=F^Ω. Der gesamte Transfer (16.3)–(16.8) funktioniert, mit der modifizierten Rangschranke

```text
8 ≤ dim(J|Ω+π(J)|Ω) ≤ 10,
 dim H_{K′}+dim(J|Ω+π(J)|Ω) ≤ 21.
```

Bei t=10 ist wieder K′_good=K′ und H_{K′}=J. Nicht übertragen werden kann die Einzigkeit der kubischen Relation: J/HP₁ hat Dimension2, S/HP₂ Dimension3; chatgpt-13 B4 erklärt, warum daraus nicht unmittelbar zwei unabhängige lineare Relationen für denselben Ergänzungsvektor folgen. Die Polarisierung gilt für jede konkret verfügbare solche Relation. Kein Ausschluss dieses Tupels.

## 7. offen – Status und Quellen

Hergeleitet (Prosa): vollständige Identität B3, charakteristikfreier Y-Transfer in beliebigem Grad, zwei blockdiagonale Operatoren samt Graphformeln, ρ-Schranke und die neue untere Ranggrenze acht, exakter Kern der Ω-Paarabbildung, fallabhängige Bedingungen für die einzige kubische Relation. Offen: Ausschluss der verbleibenden Ranghaushalte und des m=11-Tupels. Keine Neuheitsbehauptung, keine Repo-Änderung, kein Lean, keine erneute Enumeration; kein numerischer Tensorversuch. Die Herleitungen benötigen unabhängiges Gegenlesen.

Quellen am [Commit 5546399](https://github.com/Justus42/matmul-rank-n2m/tree/554639989cbccf128c2c179f7bf36cd7375900cc), alle Pfade relativ zu `erkundung/steigung-150-31/`:

- `quadratisch/chatgpt-6-m10.md`, §3, K47, Fall 1a/1b.
- `quadratisch/chatgpt-13-m16-m10-restfaelle.md`, B1–B4.
- `quadratisch/gemini-15-char2-m9-v1-v2.md`, Schritte 2.1, 2.3, 3, 4A.
- `quadratisch/pruefung-char2-m9-v1-v2.md`, Lesung.
- `quadratisch/chatgpt-4-kette.md`, K35a.
- `quadratisch/chatgpt-7-k52.md`, K52; Faserinklusion bei d=0.
- `uebergabe-chatgpt.md`, §1.1–1.2 (T7, T8, K1, D1), §2.2 (D2*, u,Q), L1/L4.
