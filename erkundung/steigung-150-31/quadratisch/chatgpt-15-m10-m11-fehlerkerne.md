Außerhalb der Stufen, ungeprüft, kein Status.

# m=10, Fall 2: Ausschluss von ε=1; Übertragung auf m=11

## 0. hergeleitet (Prosa) – Stand und Prüfgrenze

Gelesen am main-Stand `9b2f8c38182b15cf64fa872834b960985acf4b0e`: chatgpt-14 und die beiden Lesungen pruefung-m16-m10-restfaelle.md / pruefung-m16-abschluss.md. In den hier verwendeten Herleitungen finde ich keinen Fehler. Die in der älteren Lesung ausdrücklich nicht nachgerechnete kubische Identität B3 wird hier nicht vorausgesetzt. Ein gemeinsamer generischer Scherrahmen (SC, FE, 2≠0), λ=(1,T) mit bezüglich z konstantem T. Alle weiteren Richtungen dienen nur als Linearkombinationen der vorhandenen Koordinaten; insbesondere keine neue Normierungszeile. FB wird nicht zusätzlich vorausgesetzt.

Ergebnis: Bei m=10, Fall 2, t_λ=1 entfällt ε=1 vollständig. Bei ε=2 sind weitere Zweige ausgeschlossen; ein vollständiger Abschluss gelingt nicht. Bei m=11 entfällt im ersten d=1-Tupel t_all=0; keines der drei Tupel wird insgesamt ausgeschlossen.

## A1. hergeleitet (Prosa) – Ein Rang-eins-Lemma auf der Kette h₀P₁

Wir benutzen zunächst nur n=4, s=1, H=h₀P₁⊕Fh′, dim E≤2, und die folgende Voraussetzung auf H selbst:

```text
rk(u_λ|H)=1,
u_λ(x)=α(x)p,   u_μ(x)=α(x)q,
p≠0, α≠0,
C=ker α=ker(u₁,u₂)|H, dim C=3.
```

Hier sind λ,μ unabhängig; q darf null sein. Das ist genau die Faktorisierung im Rang-eins-Fall. Das Lemma benötigt NICHT h*=0 und NICHT H_λ=H. In A ist beides gegeben; in B1 nicht.

### A1.1 hergeleitet (Prosa) – Gemeinsamer zweiter Fehler und q_Y

Für x∈C liefert die gleichzeitige Ableitung der beiden ursprünglichen Koordinatenrelationen einen Vektor ẋ_*∈H mit 2w_i(x)=−u_i(ẋ_*). Erst anschließend werden die Richtungen λ,μ kombiniert. D2* ergibt auf Ω:

```text
w_λ(x)=−c_λ ψ(x),   w_μ(x)=−c_μ ψ(x),
w_λ(C)⊆Fp,   ψ(C)⊆F(p/c_λ)  (wenn ψ(C)≠0).
```

Die Division erfolgt nur auf Ω; p ist in diesem letzten Fall auf Ω unterstützt. Wäre ψ(C)=0, hätte der Q17-Zeuge auf K₂(C) nur die Y-Komponente von Rang höchstens q_Y≤dim E≤2. Aber C∩h₀P₁ hat Dimension mindestens zwei. Zwei unabhängige Elemente h₀f,h₀g erzeugen die lineare Relation g(h₀f)−f(h₀g)=0 und durch Multiplikation mit P₁ drei unabhängige formale quadratische Relationen. Also 3≤dim K₂(C)≤2, unmöglich.

Damit dim ψ(C)=1, w_λ(C)=Fp und p∈U. Die gemeinsame Ableitung und D2* ergeben weiter

```text
q=(c_μ/c_λ)p,   q∈U,
ψ(C)=F(p/c_λ).
```

Insbesondere verschwinden sämtliche ersten Fehler auf H auf Y. In A folgt wegen h*=0 zusätzlich q_Y=0 aus Q20; für die unten benutzten speziellen Relationen genügt auch h*>0. Ihre Zeilenkontraktionen liegen nämlich ausdrücklich im Koszul-Bild.

Fundstellen: chatgpt-3, R1; Übergabe, L4/D2*; chatgpt-2, Q17/Q20; chatgpt-14 §1. Die drei formalen Vielfachen einer nichtnulligen linearen Relation sind unabhängig im Polynomring.

### A1.2 hergeleitet (Prosa) – Unabhängige p,q sind unmöglich

Sei ℓ=a_λ, m₀=a_μ (m₀ ist hier ein Multiplikator, nicht die Formatbreite). Die Kommutatoridentität auf h₀∈V₀ lautet

```text
α(h₀)(m₀p−ℓq) = α(m₀h₀)p−α(ℓh₀)q.                 (A15.1)
```

Sind p,q unabhängig, folgt aus α(h₀)=0, dass h₀P₁⊆C, also C=h₀P₁. Dann dim CP₂=10 (K35) und dim K₂(C)=8. Wegen E=Fp+Fq⊆U gilt q_Y=0; der Q17-Zeuge faktorisiert auf C durch Sym₃(ψ(C)), Dimension 6. Widerspruch.

Also α(h₀)≠0. Setze β=α(ℓh₀)/α(h₀), γ=α(m₀h₀)/α(h₀), f=ℓ−β, g=m₀−γ und

```text
x=h₀f, y=h₀g ∈ C,
gp=fq.
```

Auf I=supp(p) setze F₁=c_μ/c_λ, sodass q=F₁p. F₁ ist auf I nicht konstant. Aus der Identität für ψ(a_i h₀) folgt

```text
ψ(x)=f ψ(h₀)−c_λ h₀+α(h₀)p,
ψ(y)=g ψ(h₀)−c_μ h₀+α(h₀)q.
```

Auf I folgt ψ(y)=F₁ψ(x), weil g=F₁f dort. Beide Vektoren liegen in der Geraden F(p/c_λ); wegen des nichtkonstanten F₁ müssen beide null sein. Außerhalb I verschwinden sie ohnehin. Also liegen die unabhängigen x,y in C∩H_e. Die quadratische Relation X₀(gx−fy)=0 (homogene Schreibweise) besitzt verschwindende Q17-Zeilenfehler. Ihre Zeilenkontraktion ist ein Koszul-Tripel auf h₀, daher verschwindet auch ihr Y-Fehler. Widerspruch zu Q17.

Fundstellen: chatgpt-10 §1–2 (ψ- und Kommutatoridentität), chatgpt-6 §4.1 (K35), chatgpt-13 A0 (Zeilenfehler), Q17.

### A1.3 hergeleitet (Prosa) – Proportionale p,q sind ebenfalls unmöglich

Ersetze μ nur als formale Richtung so, dass q=0 (kein Rahmenwechsel). Dann gilt c_μ=0 auf I und u_μ(H)=0. Aus (A15.1) folgt bei α(h₀)=0 auch α(m₀h₀)=0. Die ψ-Identität auf h₀ gibt

```text
c_μ h₀=m₀ψ(h₀)−ψ(m₀h₀)   auf Ω.
```

Die rechte Seite ist auf I unterstützt, die linke verschwindet dort. Somit c_μ h₀=0 global, entgegen Θ-Injektivität auf den zwei Koszul-Kopien von H (Übergabe L6).

Also α(h₀)≠0. Nun ergibt (A15.1) m₀p=t p mit t=α(m₀h₀)/α(h₀). Sei L=m₀−t, x=h₀L∈C. K35a liefert x≠0. Auf I gilt L=c_μ=0; aus ψ(x)=Lψ(h₀)−c_μh₀ und ψ(x)∈F(p/c_λ) folgt ψ(x)=0. Wähle y=h₀g∈C∩h₀P₁ unabhängig von x. Betrachte die formale quadratische Relation

```text
M = y L² − x Lg.
```

Sie ist nichtnull. Der Q17-Zeilenfehler des ersten Terms verschwindet wegen Lψ(y)=0, der zweite wegen ψ(x)=0. Schreiben l und g_vec die Koeffizientenvektoren der Linearformen, ist die Zeilenkontraktion des symmetrischen M exakt

```text
j = (x/2) (g(a) l − L(a) g_vec).
```

Das ist eine Linearkombination der drei Koszul-Familien auf x∈H. Da sämtliche u_i(H) auf Ω unterstützt sind, verschwindet u(j)|Y. Q17 liefert erneut den Widerspruch. Das Argument benötigt somit weder globale q_Y=0 noch FB.

Zusammenfassung (A15.2): Bei n=4,s=1,dim E≤2 ist ein gemeinsames erstes Fehlerfunktional α von Rang eins auf H unmöglich. Voraussetzung sind der gemeinsame generische Rahmen, L4 und Q17. Insbesondere entfällt bei m=10 wegen chatgpt-14 §4 der gesamte Zweig ε=1.

## A2. hergeleitet (Prosa) – m=10, ε=2: verbleibende Sättigungen

Aus A1 und t_λ=1 folgt

```text
ε=2, E_λ=u_λ(H)=E, dim E=2,
L₀⊂E, t_all=1, q_Y=ν,
u_μ=A u_λ, im A⊆L₀, C=ker(u_λ|H), dim C=2.
```

Die gemeinsame Ableitung liefert auf W=W_λ=w_λ(C) die Multiplikatoridentität A(w)=(c_μ/c_λ)w. Ferner gilt (m₀−ℓ A)E⊆E, wobei ℓ A(e) koordinatenweise gemeint ist. Anders als bei m=16 muss W nicht gleich E sein. Deshalb darf man A nicht ohne weitere Voraussetzung auf ganz E als diagonalen Multiplikator behandeln.

Exakt gilt aus D2*, L4/L5 und dem Kern von B auf E:

```text
0≤ν≤2, 0≤ω=dim W≤2−ν,
ψ(C)=−W/c_λ, dim(C∩H_e)=2−ω,
b_e+r_e=2+ω, r_e∈{0,1},
E_e⊆L₀,
6(4−b_e) ≤ dim H_eP₂ + ν + 3 dim E_e,
dim K₂(C) ≤ ν + 6ω.
```

Die letzte Schranke kommt direkt aus Q17 auf C, da alle u_i(C)=0. Für r_e=0 gilt E_e=0; für r_e=1 gilt dim E_e=1. Die Zahlen dim HP₂∈{13,16} folgen aus Q14 bei h*=0 (chatgpt-6 §4.3). Bei C⊆h₀P₁ hat dim CP₂=9, also dim K₂(C)=3. Insbesondere ist für ω=0 zwingend dim(C∩h₀P₁)=1 (3>ν). Bei ν=ω=0 ist sogar dim HP₂=13 unmöglich: Eine Basis von C besteht dann aus h₀f und h′+h₀g. Die einzige lineare Schnittrelation h′L=h₀Q erzeugt die quadratische Relation (h′+h₀g)Lf−(h₀f)(Q+Lg)=0. Dies widerspricht K₂(C)=0. Also dim HP₂=16.

Fundstellen: chatgpt-13 A1/A2; chatgpt-14 §4; chatgpt-6 §4.2–4.4; Q17/Q18; L4/L5; Astra (3)/(4c).

### A2.1 hergeleitet (Prosa) – Richtungsabschluss für die speziellen Annullatoren

Bei dim HP₁=9 gilt D_β(H)=V₀ für jede nichttriviale Richtung β, wie in chatgpt-10 §2. Daher gilt D_β(K′)=J für jede dieser Richtungen (h*=e=0). Somit kann KEIN nichtnulliger Vektor aus K′ durch eine affine Linearform mit nichtverschwindendem linearem Teil annulliert werden: Er läge in D_β(K′)=J, entgegen K35a.

Bei dim HP₁=8 gibt es genau eine (bis Skalar) formale Schnittrelation h′L=h₀Q, L∈P₁, Q∈P₂. Falls D_β(H) größer als V₀ ist, liefert ein Vektor mit nichtnulligem h′-Koeffizienten eine Relation (a_β−t)h′∈h₀P₂. Daher muss die Richtung β parallel zum linearen Teil von L sein. Falls L konstant ist, gibt es gar keine Ausnahme. Außerdem ist dim D_β(H)/V₀≤1, weil der h′-Koeffizient auf diesem Quotienten injektiv ist. Die Koszul-Sättigung liefert für eine komplementäre Richtung β⊥

```text
D_β(J)⊆H+a_(β⊥)D_β(H),
D_β(K′)⊆J+a_(β⊥)D_β(J).
```

Da a_(β⊥)V₀⊆H und a_(β⊥)H⊆J, folgt dim D_β(K′)/J≤1. Insbesondere hat jeder Eigenraum von a_β in K′ Dimension höchstens eins (K35a auf J). Diese Aussagen beziehen sich ausschließlich auf denselben Rahmen.

### A2.2 hergeleitet (Prosa) – Zweige mit W=E oder W=E∩U

Ist ν=0,ω=2, gilt W=E. Dann greifen die simultane Diagonalisierung und die Annullatorrechnung aus chatgpt-14 §1 genau wie bei m=16. Eine gemeinsame Eigenbasis e₁,e₂ erfüllt

```text
A e_j=f_j e_j,
(m₀−f_j ℓ−t_j)e_j=0.
```

Da die e_j∈K′ liegen, ist dim HP₁=9 nach A2.1 unmöglich. Bei dim HP₁=8 müssen beide Annullatorrichtungen m₀−f_jℓ parallel zur einzigen Ausnahmerichtung sein. Also f₁=f₂. Wegen rk A≤1 und dim E=2 folgt f₁=f₂=0, A=0. Die Ausnahmerichtung ist μ; t₁≠t₂, sonst läge ein zweidimensionaler Eigenraum in K′, entgegen A2.1. Der gesättigte Zweig verlangt daher

```text
dim HP₁=8, dim HP₂=13,
u_μ=0, c_μψ(C)=0,
E=W=Fe₁⊕Fe₂, m₀e_j=t_j e_j, t₁≠t₂.
```

Außerdem u_λ(h₀)≠0: Andernfalls lägen h₀ und m₀h₀ im gemeinsamen Kern, und die ψ-Identität ergäbe c_μh₀=0 (auf supp ψ(C) verschwindet c_μ, außerhalb verschwinden beide ψ-Werte), Widerspruch zu Θ. Von den beiden Eigenlinien kann nur die auf dem ℓ₀-Niveau des Ausnahmeblocks nichttriviales B-Bild besitzen: Außerhalb dieses Blocks stabilisiert b₀ den betreffenden M-Block (FP3). Somit ist die andere Eigenlinie L₀.

Ist ν=1,ω=1, gilt W=E∩U. Auf W ist A tatsächlich der Multiplikator f, insbesondere A(W)⊆E∩U=W. Ebenso ist (m₀−ℓ f)W⊆E∩U=W. Daher entsteht bereits auf W ein nichttrivialer linearer Annullator. Wieder ist dim HP₁=9 ausgeschlossen; bei dim HP₁=8 ist seine Richtung die oben bestimmte spezielle Richtung. Bei ω=1,ν=0 darf man diese Stabilität nicht behaupten (W ist dann kleiner als E∩U).

Fundstellen: chatgpt-14 §1 (Multiplikatoren); chatgpt-10 §2 und chatgpt-6 §4.2 (Schnitt und Koszul-Sättigung); FP3/FP4.

## A3. offen – Exakte verbliebene Rangzweige und nächstes Ziel

Alle folgenden Zweige haben ε=2, E=E_λ, t_λ=t_all=1, q_Y=ν, die notwendige Faktorisierung und die Gleichungen/Unterraumforderungen aus A2. Die Tabelle gibt notwendige Rangmöglichkeiten, keine konstruierten Verfahren und keine Behauptung ihrer Realisierbarkeit.

| ν | ω | zusätzliche Einschränkung |
|---:|---:|---|
| 0 | 0 | dim HP₂=16; K₂(C)=0 |
| 0 | 1 | W ist eine echte Gerade in E; A muss nicht ganz E diagonal stabilisieren |
| 0 | 2 | nur die spezielle Konfiguration aus A2.2, dim HP₂=13, A=0 |
| 1 | 0 | C⊆H_e; dim(C∩h₀P₁)=1 |
| 1 | 1 | dim HP₂=13; W mit Annullator in der speziellen Richtung |
| 2 | 0 | C⊆H_e; dim(C∩h₀P₁)=1 |

Dabei b_e=2+ω−r_e, 0≤r_e≤1, und die Q18-Schranke aus A2 gilt in jeder Zeile. Beispielsweise verlangt bei ω=0,r_e=1,dim HP₂=13 der Q18-Haushalt 18≤13+ν+3, also ν=2. Die übrigen strukturellen Bedingungen (insbesondere der Ausnahmeblock) sind nicht durch die Tabelle ersetzt.

Ein hinreichendes, jetzt isoliertes Rangziel lautet: Im Rang-eins-Ausnahmeblock dieses Tupels erzwingt die Faktorisierung u_μ=A u_λ bei t_λ=1 bereits rk(u_λ|H)≤1. A15.2 würde dann den Ausschluss abschließen. Alternativ sind die sechs notwendigen Zweige einzeln zu widerlegen. Die m=16-Zeugenzählung allein genügt nicht: dim C=2, während bei m=16 dim C=5 den Widerspruch 12≤10 lieferte. Hier ist selbst bei ω=2 die untere Schranke 12−dim CP₂ mit dem Zeugenrang 10 verträglich. Ein allgemeines t_W=0 wäre hier ebenfalls noch kein vollständiger Ausschluss.

## B1. hergeleitet (Prosa) – m=11, g=0, h*=1, n=4, s=1

K52 (Astra (4a)) schließt d_Ω=0 aus, denn 24>21. D1a schließt R=2 aus. R=0 liefert t_all=0 und R=1 liefert dim E≤2 wie chatgpt-13 A1; bei t_all=0 gilt sogar dim E≤1. K48 und das Schnittlemma gelten unverändert, also dim HP₁∈{8,9}, dim HP₂≤16 (Q14 ist wegen h*=1 nicht zwingend exakt ohne χ). R3 liefert D_ℓ(H)=V₀ generisch. Aber die Koszul-Abbildung H³→J³₀ hat jetzt Kodimension eins: 3n−s=11, dim Z=12. Deshalb gilt nur

```text
H⊆H_λ=D_ℓ(J), dim(H_λ/H)≤1,
J⊆D_ℓ(K′), dim(D_ℓ(K′)/J)≤1.
```

Für die erste Schranke bildet man (−ℓx,x,0) in den Koszul-Quotienten ab; der Kern ist H. Die zweite folgt durch die volle Koszul-Sättigung auf J³ (e=0) und D_ℓ(K′)⊆J+a_(λ⊥)D_ℓ(J). (A-K) ist deshalb nicht automatisch ein Widerspruch.

Setze ε_H=rk(u_λ|H). ε_H=0 ist unmöglich: Dann verschwinden beide u_i(H) generisch, die gemeinsame Ableitung liefert w_i(H)=0, also H_e=H. Q18 würde 24≤16+q_Y≤18 liefern.

**Ausschluss t_all=0:** Hier E ist eine Gerade. Also ε_H=1. Bei Faktorisierung greift A15.2 ohne h*=0. Bei Nichtfaktorisierung sind die beiden Fehlerfunktionale unabhängig und (A-K), direkt über die dritte Koszul-Familie, liefert v₀P₁⊆E=Fv₀. Der Träger I von v₀ liegt damit in einer einzigen a-Faser. Für jede generische Richtung λ gilt auf C_λ=ker(u_λ|H) nach L4/D2* ψ(C_λ)⊆F(v₀/c_λ) auf Ω. Falls v₀ nicht auf Ω unterstützt ist, gilt E_λ∩U=0, also ω=0 und nach L5 b_e+r_e≤1. Bei b_e=0 widerspricht Q18 der Abschätzung 24≤16+1+3; bei b_e=1,r_e=0 ergibt Q18 18≤16+1. Andernfalls sind die ψ(C_λ) auf I unterstützt. Zwei generische, unabhängige Richtungen haben verschiedene Kernhyperräume, deren Summe H ist. Also ist ψ(H) auf I unterstützt. Die ψ-Identität auf h₀ und u_i(H)⊆Fv₀ zeigen supp(h₀|Ω)⊆I. FE macht die c_i auf I konstant, sodass c₁h₀,c₂h₀ abhängig sind, entgegen Θ-Injektivität (L6). Widerspruch auch hier. Keine FB-Annahme.

## B1. offen – Was beim ersten Tupel verbleibt

Damit zwingend d_Ω=1,R=1,t_all=1,dim E≤2, Ausnahmeblock FP3–FP5. Wenn ε_H=1, ist Faktorisierung ausgeschlossen (A15.2). Bei Nichtfaktorisierung kann das gerichtete Bild auf H nicht außerhalb L₀ liegen: Eine unabhängige u_μ-Abbildung in L₀ würde den generischen Rang auf H auf zwei erhöhen. Also u_λ(H)=L₀, E=v₀P₁ mit dim E=2. Der Träger von v₀ liegt auf einer Geraden, nicht zwingend einer einzigen Faser. Falls t_λ=0, gilt E_λ=L₀ und ε=1. Dann muss v₀∈U gelten: andernfalls ω=0, b_e+r_e≤1; bei b_e=0 ist 24≤16+2+3 unmöglich, und bei b_e=1,r_e=0 ergibt Q18 18≤15+2, da ein dreidimensionaler H_e mindestens zwei unabhängige Elemente aus h₀P₁ enthält und somit dim H_eP₂≤15 (chatgpt-6 §4.4). In diesem Fall folgt E⊆U,q_Y=0. Bei t_λ=1 kann das zusätzliche gerichtete Bild aus H_λ/H stammen, und dieser Schluss auf v₀∈U ist nicht hergeleitet. Der Abschluss v₀∈J fehlt gerade um die eine Koszul-Dimension. Beide t_λ-Werte bleiben offen.

Bei ε_H=2 gilt E=u_λ(H)=E_λ, t_λ=1, q_Y=ν. Faktorisiert u_μ, greifen die Q17-Schranken auf C aus A2 mit ω_H=rk(w_λ|ker(u_λ|H)) statt ω; ohne Faktorisierung ergibt (A-K) wieder E=v₀P₁ und dim D_ℓ(K′)/J≤1, aber keinen Ausschluss. Der spezielle Richtungsabschluss aus A2.1 wird hier nicht behauptet.

Fundstellen: D1a, Astra (4a)/(4c), chatgpt-13 A1/A2, chatgpt-6 §4.1–4.2, R3, L4/L6, Q17/Q18.

## B2. hergeleitet (Prosa) – m=11, g=1, h*=0, n=5,s=2

D1a, D1d und K33/K36 geben d_Ω=1,R=1,t_all>0,t_λ≥1. Wegen g=1 ist t_λ≤2; die P1/P2-Rechnung kostet eine gemeinsame projizierte Dimension von S und höchstens zwei weitere von den beiden Bildern c_i(K′/S). Also

```text
dim B(E)≤3, dim E≤4,
ε≤1+t_λ≤3,
q_Y≤min(4ν,4−ε+ν),
ε≥2.
```

Die letzte Aussage folgt aus dem Bedarf 5s+3Δ_H≥16 und dem Budget ≤12ε (h*=0). Für die stabilisierende Richtung gilt nur dim B(u_μ(H))≤1, daher rk u_μ|H≤2. Weder die Bildgerade L₀ noch dim E≤2 dürfen aus A übertragen werden.

Es gibt dennoch einen vollständigen generischen Richtungsabschluss. Schreibe V₀=Fh₁+Fh₂. Wachstumslemma II und n=5 geben H=V₀P₁. Beide h_iP₁ haben Dimension drei und ihr Schnitt Dimension eins; also h₁f=h₂g≠0 für unabhängige Linearformen f,g (K35a schließt Proportionalität aus). Für jeden Schnitt h₁A=h₂B mit A,B∈P₂ folgt h₁(gA−fB)=0. K35 Grad 3 gilt auf h₁, da h₁P₂⊆J; folglich gA=fB formal, A=fR,B=gR mit R∈P₁. Der Schnitt hat exakt Dimension drei. Somit

```text
dim HP₁=dim V₀P₂=9,
Δ_H=2, ρ_H=6, dim HP₂=14.
```

Die letzte Formel folgt aus Q14 (h*=0). R3 auf H/V₀ gibt 3+4≤3r, also generisch D_ℓ(H)=V₀. h*=0 und e=0 liefern D_ℓ(J)=H und D_ℓ(K′)=J. Letzteres braucht g=0 nicht: Der Koszul-Rang auf J³ beträgt 3·11−5=28, gleich 3·21−35=28.

L5/Q18 und E_e⊆S∩L₀ geben b_e+r_e=ε+ω, r_e≤1 und b_e≥2, denn bei b_e≤1 ergäbe sich 24≤14+4+3=21. Auch 6(5−b_e)≤14+q_Y+3r_e bleibt gültig. Insbesondere bei ε=2,ω=0 müssen b_e=2,r_e=0 gelten. Dann erlaubt 18≤14+q_Y nur q_Y=4; aus q_Y≤4−2+ν folgt ν=2 und q_Y=4. Dieser Zweig ist durch die Rechnung also noch nicht ausgeschlossen.

## B2. offen – Projektion mit g=1

Es bleiben t_λ=1 mit ε=2 oder t_λ=2 mit ε∈{2,3}, die Rangbedingungen oben und der Ausnahmeblock. (A-K) ist nicht direkt anwendbar, weil u_μ(H) nicht notwendig in L₀ liegt. Selbst v₀P₁⊆E hätte mit dim E≤4 keinen Dimensionswiderspruch. Ein gemeinsamer Fehlerkern mit Faktorisierung kann gegebenenfalls durch Q17 untersucht werden, aber weder diese Faktorisierung noch die gleichzeitige Multiplikatorstabilität sind hier erzwungen. Der generische Richtungsabschluss ist dagegen verfügbar.

Fundstellen: D1a/D1b/D1d, FP4, Astra (4c), P1/P2/L1, chatgpt-5 Wachstumslemma II, K33/K35, Q14/Q18, R3, chatgpt-14 §3.

## B3. hergeleitet (Prosa) – m=11, g=0,h*=0,n=4,s=0

Wieder schließt Astra (4a) d_Ω=0 aus (24>21); D1a schließt R=2 aus. R=0 impliziert t_all=0, R=1 gibt dim E≤2 und bei t_all>0 den Ausnahmeblock. Für t_all=0 gilt dim E≤1. Da V₀=0, fehlt die Kette aus A15.2. Q14 liefert hier mit ρ=ρ_H

```text
dim HP₁=12−ρ, dim HP₂=24−3ρ,
1≤ρ≤5,
dim D_ℓ(H)≤1 generisch,
ρ≤2 ⇒ D_ℓ(H)=0 generisch.
```

Die Untergrenze für ρ folgt aus HP₂⊆S (dim S=21), die Obergrenze aus Wachstumslemma II (dim HP₁≥7). R3 auf H hat gemeinsamen Rang 4 und Bildsumme 8−ρ, also generischen Rang mindestens ceil((12−ρ)/3). Bei D_ℓ(H)=0 greifen h*=e=0 für den vollen Richtungsabschluss und H_λ=H; andernfalls ergibt die Koszul-Rechnung lediglich dim(H_λ/H)≤1 und dim(D_ℓ(K′)/J)≤1.

Es muss ε_H≥1 gelten, weil sonst die gemeinsame Ableitung ψ=0 und h*=0 q_Y=0 ergäbe, also 24≤21. Bei t_λ=0 gilt ε≤1 und 3ρ≤12, somit ρ≤4. Bei t_λ=1 und H_λ=H erzwingt chatgpt-14 §4 (dessen Faktorisierungsschluss nur den Richtungsabschluss und dim E≤2 benutzt) die Faktorisierung. Auf dem gemeinsamen Kern C gilt dann

```text
dim K₂(C) ≥ 6 dim C−dim CP₂,
dim K₂(C) ≤ q_Y+6 dim ψ(C).
```

Ist zusätzlich H_λ=H und die Faktorisierung gegeben, so gilt bei ε=1, E=E_λ und ω=1 auch q_Y=0; die Multiplikatorrechnung liefert dann einen linearen Annullator auf ψ(C), also Zeugenrang ≤5. In diesem Zweig folgt 18−dim HP₂≤5, somit ρ≤3. Anders als bei s=1 ist keine lineare Relation auf C durch einen Schnitt mit h₀P₁ erzwungen.

## B3. offen – Fehlende Kette

Beide R-Zweige 0 und 1 sind noch möglich nach diesen Abschätzungen; bei R=1,t_all>0 ist FP4/D1a verfügbar. (A-K) liefert nur bei Nichtfaktorisierung und ε_H=2 den gewohnten Schluss, der bei generischem Richtungsabschluss zum Widerspruch führt. Ohne diesen Abschluss (ρ≥3) bleibt eine mögliche zusätzliche Richtung in D_ℓ(K′)/J. Bei ε_H=1 gibt es hier kein Gegenstück zu A15.2 ohne weitere Struktur auf H. Die vorstehenden Bedingungen sind notwendige Einschränkungen, keine realisierten Profile.

Fundstellen: D1a/D1d, Q14/Q17/Q18, R3, chatgpt-5 Wachstumslemma II, chatgpt-14 §1/§4, Astra (4a).

## C. Skizze – Nächstes Ziel

Ich würde m=10, Fall 1 priorisieren: Die Fehler verschwinden vollständig, und genau eine kubische Relation bleibt (chatgpt-13 B1–B2). Das ist algebraisch enger als die jetzt sechs notwendigen Fehlerzweige in Fall 2. Insbesondere lohnt eine unabhängige Prüfung der noch nicht nachgerechneten B3-Identität sowie ihrer Verträglichkeit mit K47 und dem elf-dimensionalen Ω-Raum. Bei Fall 2 ist der gesättigte Zweig aus A2.2 der engste nächste Angriffspunkt, aber sein Ausschluss allein würde die übrigen fünf Rangzweige noch nicht erledigen. Die m=11-Tupel mit h*=1 bzw. g=1 verlieren jeweils einen entscheidenden Sättigungshebel; der d=0-Fall dort hat größere Ergänzungsräume als m=10, Fall 1. Das ist eine Einschätzung der Beweisstrategie, keine Aussage über die tatsächliche Lösbarkeit.

## Status – offen

Hergeleitet (Prosa): das Rang-eins-Lemma A15.2, damit der Ausschluss ε=1 bei m=10, Fall 2; die zusätzlichen Einschränkungen der Rang-zwei-Zweige; der Ausschluss t_all=0 beim ersten d=1-Tupel von m=11; der generische Richtungsabschluss und die exakten Produktraumdimensionen beim g=1-Tupel. Skizze: die Priorisierung in C. Offen: der vollständige Ausschluss von m=10, Fall 2 und sämtlicher m=11-Tupel. Die Rechnungen sind noch unabhängig gegenzulesen. Keine neue Enumeration, keine Repo-Änderung, keine Formalisierung.

## Quellen (Stand 9b2f8c38182b15cf64fa872834b960985acf4b0e)

Pfade relativ zu erkundung/steigung-150-31/, außer Astra:

- quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md, §1–4; quadratisch/pruefung-m16-abschluss.md, Lesung/Hinweise.
- quadratisch/chatgpt-13-m16-m10-restfaelle.md, A0–A5/B1–B3; quadratisch/pruefung-m16-m10-restfaelle.md, Lesung/Hinweise.
- quadratisch/chatgpt-12-d1-vier-luecken.md, D1a–D1e; quadratisch/chatgpt-8-rangschranke.md, FP3–FP5.
- quadratisch/chatgpt-10-m10-fall2-kopplung.md, §1–2; quadratisch/chatgpt-6-m10.md, §3–4/K47/K48.
- quadratisch/chatgpt-5-m9.md, Wachstumslemma II; quadratisch/chatgpt-4-kette.md, K33/K35/K36.
- quadratisch/chatgpt-3-ausrichtung.md, R1/R3; quadratisch/chatgpt-2-606-125.md, Q14/Q17–Q20.
- uebergabe-chatgpt.md, T7/T17/D2*/P1/P2/L1/L4/L5/L6.
- erkundung/astra-lage-3/antwort.md, (3), (4), (4a), (4c).
