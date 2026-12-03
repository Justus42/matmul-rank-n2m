Außerhalb der Stufen, ungeprüft, kein Status.

# m=10, Fall 2: Ausschluss des festen Blocks und lokaler Y-Transfer

## 0. hergeleitet (Prosa) – Stand, Prüfung und Ergebnis

Gelesen: main `8a779b434859e2ea6288412761f29e253e6ed24d` nach PR 428, `chatgpt-19-m10-ausnahmeblock-kopplung.md` (C19), `pruefung-m10-kopplung.md`, C8 FP3–FP5, C2 Q17, C4 K35 und Übergabe L4. Die Korrekturen von C18 bleiben in Kraft. In den erneut untersuchten Rechnungen (19.12), §1.2 und §4.2 finde ich keinen weiteren Fehler; die Rechnungen aus §3 werden unten separat nachvollzogen. Der frühere Rückzug der unbedingten Nichtnullheitsbehauptung über [b₀v₀] bleibt richtig.

Ergebnis: Beide ω=1-Zweige entfallen. Der feste FP5-Block ist sogar ohne Faktorisierung für g=0,d=d_Ω=1,R=1,t_λ>0,s>0 unmöglich. Die beiden ω=0-Zweige bleiben offen; sie benötigen einen bewegten Block und eine konkret lokalisierte Überlappung auf Y. Die Übertragung der quadratischen Relation ist nicht hergeleitet.

Ein gemeinsamer generischer Scherrahmen (SC, FE, 2≠0); F=F₀(z), mit konstantem generischen Richtungsparameter. Keine Umnormierung, kein Rahmenwechsel. Die Wahl eines konstanten Repräsentanten der Nullrichtung im festen Block ist nur die Skalierung einer Richtung im selben Rahmen. Daten aus C18 (18.1)–(18.9) und C19 (19.1)–(19.7):

```
H=h₀P₁⊕Fh′, V₀=Fh₀, dim H=4, dim J=10,
S=K′, dim K′=19, dim Z=11, dim K″=31,
h*=e=g=0, d=d_Ω=d_C=R=1, d_Y=0,
dim HP₁=8, dim HP₂=13,
E=E_λ=u_λ(H), dim E=2, L₀=Fv₀⊂E,
t_λ=t_all=1, q_Y=ν, C=ker u_λ|H=ker(u₁,u₂)|H,
dim C=2, u_μ=A u_λ, im A⊆L₀.
```

Schreibe ℓ=a_λ, m₀=a_μ, M=K″∩F^Ω, N=U⊕Z, W_err=w_λ(C), ω=dim W_err. P bezeichnet Projektion modulo K″, B(x)=P(b₀x). Ξ ist durch T7 definiert. ψ(h)=(π(h)+b₀h)|Ω, H_e=ker ψ. Alle Ω-Produkte werden durch null auf Y fortgesetzt.

## 1. hergeleitet (Prosa) – (19.12) und bewegter Block

Im FP5-Grad-eins-Fall ist der primitive linke Nullvektor n(z)=n₀+zn₁ mit unabhängigen konstanten n₀,n₁. Für jede Rohspalte A_ω+zB_ω auf B* gelten n₀·A_ω=0, n₁·B_ω=0, n₀·B_ω+n₁·A_ω=0. Wäre n·B_ω=0, lägen A_ω und B_ω im gemeinsamen eindimensionalen Kern von n₀,n₁; Widerspruch zu Rang zwei. Weil n·a=0, c=b−b₀a, b=B_roh/D_z, ist n·c=n·B_roh/D_z überall auf B* nichtnull. Der Nullvektor ist proportional zu (−t*,μ₁,μ₂); somit ist auch c_μ überall auf B* nichtnull. Im Grad-null-Fall annulliert ein konstanter n sowohl A_roh als auch B_roh, also c_μ|B*=0. Das Kriterium aus C19 §1.2 hält.

Aus a′=c und c′=−2b₀c sowie n·a=0 folgt durch einmalige und zweimalige Ableitung:

```
n₁·a+n·c=0,
2n₁·c−2b₀ n·c=0.
```

Damit b₀=(n₁·c)/(n·c) auf B*. Da c₀=0 und λ,μ unabhängig sind, ist n₁·c eine Linearkombination von c_λ und c_μ; n·c ist ein nichtnulliges skalares Vielfaches von c_μ. Also

```
b₀=b(z)+d(z)c_λ/c_μ auf B*.                  (19.12)
```

Nur n und a wurden differenziert, nicht die Richtung μ.

Für (0,1) gilt E⊆U und A≠0 nach (19.4). Nach (19.6) ist b₀v₀∈M\N. Wegen (19.3) und B(E)≠0 ist die Restriktion von E auf B* injektiv: Ein e mit e|B*=0 hätte B(e)=0, läge also in L₀, dessen Nichtnullvektoren B* treffen. Wähle e∈E mit Ae=v₀. Aus (m₀−ℓA)E⊆E und m₀|B*=t* folgt ℓv₀|B*∈E|B*. Wegen des Trägerlemmas (19.3) sind v₀|B*,ℓv₀|B* unabhängig; sie spannen E|B*⊂N_B* auf.

Für 0≠w∈W_err folgt aus (18.5) im bewegten Block Aw=k₀v₀ mit k₀≠0 und w|B*=k₀(c_λ/c_μ)v₀|B*. (w|B* ist nichtnull, und c_μ/c_λ nirgends null.) Falls W_err=L₀, ist c_λ/c_μ auf supp(v₀|B*) konstant. Andernfalls bilden v₀,w auf B* eine Basis. Schreibe ℓv₀=r v₀+s w auf B*, s≠0; auf supp(v₀|B*) gilt c_λ/c_μ=(ℓ−r)/(s k₀). In beiden Fällen ist b₀ nach (19.12) dort affin in ℓ. Damit b₀v₀|B*∈N_B*. Die übrigen Blöcke sind invariant, also b₀v₀∈N, entgegen (19.6). Der Ausschluss des bewegten Blocks bei (0,1) hält.

Auch C19 §4.2 hält: Bei (1,1) ist W_err=E∩U eine Gerade, die von A und m₀−ℓA stabilisiert wird. Für w≠0 darauf gilt Aw=f₀w und (m₀−f₀ℓ−t)w=0. Falls W_err≠L₀, ist f₀=0 und B(w)≠0, also trifft w B*. Falls W_err=L₀, trifft w nach (19.3) B* und der Annullator hat Richtung μ, also wieder f₀=0. Aus (18.5) folgt c_μw=0. Daher ist FP5 Grad 1 unmöglich. In beiden ω=1-Zweigen bleibt nur der feste Block, der nun ausgeschlossen wird.

Fundstellen: C8 FP3–FP5; C18 (18.1), (18.5); C19 (19.3),(19.4),(19.6), §1.2, §4.1–4.2; Übergabe L4.

## 2. hergeleitet (Prosa) – Ausschluss des festen Blocks

### 2.1 hergeleitet (Prosa) – u_μ(H)=0, sogar ohne Faktorisierung

Es gelten Ξ(M)=L₀, ker(Ξ|M)=N und die nachgerechnete Identität (19.1):

```
Ξ(b₀x)=x−γ(x)v₀,
P(c_λx)=γ(x)ζ, ζ≠0, x∈S.
```

Außerdem P(c_μS)=0: Für x=Σ a_i j_i liefert T17 P(c_μ a_i j_i)=P(m₀ c_i j_i)=0, da c_i j_i∈M und m₀ M⊆M. Der Summand i=0 verschwindet ebenfalls. Für h∈H_μ gilt aus der gerichteten Projektionsidentität (P2/T13 bzw. Astra (4c)) B(u_μ(h))=±P(c_μκ(h))=0, da κ(h)∈K′=S. Das Vorzeichen spielt nur für diesen Nullschluss keine Rolle. L2 liefert u_μ(h)∈S. Somit

```
u_μ(H_μ)⊆L₀.                                (20.1)
```

Die Rechnung (19.5) ist ohne Faktorisierung gültig: Mit e=u_λ(h), f=u_μ(h),

```
Q₃(h)−m₀w_λ(h)+ℓw_μ(h)=c_μ e−c_λ f∈K″.
```

Also P(c_λu_μ(h))=0. Mit (19.1) folgt

```
Ξ(b₀u_μ(h))=u_μ(h)   für h∈H.              (20.2)
```

Für einen festen Block B* gilt c_μ|B*=0. D2* liefert

```
r(h)=b₀u_μ(h)−w_μ(h)=c_μ(π(h)+b₀h).
```

Wegen u_μ(h)∈L₀ gilt b₀u_μ(h)∈K″; w_μ(h)∈K′. Die rechte Seite ist auf Ω getragen, also r(h)∈M. Sie verschwindet auf B*. Alle anderen Blöcke haben M_B=N_B; aus FP3/FP4 und der Zerlegung M=⊕M_B folgt r(h)∈N. Deshalb ist Ξ(r(h))=0. Andererseits gilt wegen Ξ(K′)=0 und (20.2) Ξ(r(h))=u_μ(h). Folglich

```
u_μ(H)=0.                                    (20.3)
```

Im m=10-Haushalt ist u_λ(H)=E, also A=0. Insbesondere entfällt (0,1) bereits wegen (19.4). Die Rechnung benutzt nicht b₀v₀∈N als Voraussetzung und gilt auch wenn v₀ nicht auf Ω getragen ist. In (1,1) bleibt A=0 zunächst möglich.

### 2.2 hergeleitet (Prosa) – Konstante Richtung und w_μ(H)=0

Im festen Block gibt es einen nichtnulligen konstanten linken Annullator n=(n₀,n₁,n₂) der Rohmatrix. Da a₀=1, kann (n₁,n₂) nicht null sein. Wähle μ=(n₁,n₂) konstant; m₀|B*=−n₀=t*. Dies ist dieselbe Nullrichtung T_μ=0 wie vorher, bis auf einen nichtnulligen Skalar. Es findet kein Rahmenwechsel statt.

Da μ konstant bezüglich z ist, darf L4 für die Richtung μ auf H_μ angewandt werden, auch wenn H_μ größer ist als H. (20.1) und (20.3) ergeben

```
w_μ(H)⊆u_μ(H_μ)∩U⊆L₀∩U.                 (20.4)
```

Genau hier ist der feste Block wichtig: Für eine z-abhängige Richtung dürfte man die gerichtete Ableitung nicht in dieser Form übernehmen. Es ist auch nicht nötig, H_μ=H zu behaupten.

Aus D2* und (20.3) folgt w_μ(h)=−c_μψ(h), also w_μ(h)|B*=0. Wenn L₀∩U=0, ist w_μ(h)=0 schon nach (20.4). Andernfalls L₀⊆U; nach dem Trägerlemma (19.3) hat jeder Nichtnullvektor von L₀ nichtnullige Restriktion auf B*. Folglich wieder w_μ(h)=0. Somit

```
u_μ(H)=w_μ(H)=0, c_μψ(H)=0.                  (20.5)
```

### 2.3 hergeleitet (Prosa) – Widerspruch auf der Kette

Sei 0≠h₀∈V₀, also h₀,m₀h₀∈H. Die Identität aus C10 §1 (direkt aus der Definition von u_μ) lautet auf Ω

```
ψ(m₀h₀)=m₀ψ(h₀)−c_μh₀+u_μ(h₀)|Ω.
```

Wegen (20.5) und Kommutativität der Multiplikatoren ergibt Multiplikation mit c_μ die Gleichung c_μ²h₀=0. Punktweise folgt c_μh₀=0; auf Y gilt dies ohnehin. Das ist Θ(−m₀h₀,μ₁h₀,μ₂h₀)=0 auf einem nichtnulligen Tripel aus J³₀, entgegen T7.

Damit ist der feste FP5-Block in diesem Haushalt ausgeschlossen. Zusammen mit §1 entfallen beide ω=1-Zweige. Der Schluss gilt allgemeiner für g=0, d=d_Ω=1, R=1, t_λ>0 und s>0, sofern SC, FE, 2≠0 und der hier benutzte gemeinsame generische Rahmen gelten. Weder h*=0 noch e=0 noch die Faktorisierung noch eine Bedingung an ω wurde für §2 benötigt. (19.1) und (19.3) gelten unter genau diesen g,d,R-Voraussetzungen; der Trägerbeweis benötigt nur v₀∈U, nicht v₀∈E. Die festen Blockbedingungen sind auf demselben Block und derselben Richtung zu benutzen.

Fundstellen: C19 (19.1)–(19.3),(19.5); C8 FP3–FP5; Übergabe §1.1 T7,T17,K1, §2.2 D2*, P2/L2/L4; Astra (2),(3),(4c); C10 §1. Die neuen Schritte sind (20.2)–(20.5).

## 3. hergeleitet (Prosa) – ω=0: Nachrechnung und lokale Ersatzzerlegung auf Y

### 3.1 hergeleitet (Prosa) – Der verbleibende Relationskern

Für ω=0, ν∈{1,2} gilt C⊆H_e und dim K₂(C)=1 nach (18.9). Die Normalform ist

```
x=h₀f, y=h′+h₀g, R₂=Q+Lg,
yL=h₀R₂, f∤R₂,
𝓡=yLf−xR₂.
```

Bei C⊆h₀P₁ wäre dim K₂(C)=3>ν. Die Rechnung (18.9) liefert daher exakt die angegebene Relation; sie ist nichtnull. Auf C verschwinden u_i,w_i,ψ. Für die symmetrische Matrix (x_ij) von 𝓡 setze j_i=Σ a_j x_ij. Q17 liefert die Injektivität des Zeugen (Ω-Zeilen, u(j)|Y). Die Ω-Zeilen sind null, also ist u(j)|Y≠0. Wegen π(a_i x)=a_iπ(x)−c_i x und c_i|Y=0 gilt

```
χ_Y=(Lf)(a)π(y)|Y−R₂(a)π(x)|Y=u(j)|Y≠0.    (19.9)
```

Auf Ω ist diese π-Polynomrelation null (π(C)|Ω=−b₀ C|Ω). Für jedes x=q_z ξ∈C und seine Fortsetzungen a_i x=q_z η_i verschwinden die drei Taylorkoeffizienten von A₀(X)q_Xη_i−A_i(X)q_Xξ, wegen u_i=w_i=0 und 2≠0. Damit ist das gemeinsame System ein konstantes lineares System in (ξ,η₁,η₂). Die Projektion auf ξ ist injektiv und liefert eine konstante Eingabebasis von C. Das bedeutet NICHT, dass die Relationslinie konstant ist. Eine konstante Relation in dieser Eingabebasis würde auf Y wegen der konstanten a-Punkte und q_z=q−zp_β durch Koeffizientenvergleich auf π(C)|Y übertragen; (19.9) schließt dies gerade aus. Eine Ableitung-null-Aussage allein wäre in positiver Charakteristik kein Konstanznachweis.

### 3.2 hergeleitet (Prosa) – Exakte lokale Ersatzformel

Setze W=K′|Y, β=b₀|Y, A_i^Y=a_i|Y. Da d_Y=0 ist K″|Y=W. Folglich A_i^Y W⊆W, und T8 nach Einschränkung auf Y liefert F^Y=W+βW. Die direkte Summe aus C16 (16.3) wird hier nicht vorausgesetzt. Definiere

```
I={w∈W:βw∈W}.
```

Die surjektive Paarabbildung W⊕W→F^Y, (w,v)↦βw−v, hat Kern {(w,βw):w∈I}. Mit u=dim U und p=2k−|Y| folgt

```
dim I=2dim W−|Y|=p−2u.
```

Hier ist auch eine eventuelle Nichtinjektivität von β auf W berücksichtigt; I ist nicht einfach W∩βW. W zerfällt nach den konstanten Y-a-Fasern P in W_P; β kommutiert mit ihren Indikatoren. Also zerfällt I ebenso in I_P={w∈W_P:βw∈W_P}. Faserweise gilt exakt

```
F^{Y_P}=W_P+βW_P,
dim I_P=2dim W_P−|Y_P|.                     (20.6)
```

Ist I_P=0, ist die betreffende Summe direkt und β auf W_P injektiv. Das ist die lokale Ersatzbedingung für C16 (16.3). Aus d=1 folgt nicht schon I_P=0; p und u sind hier nicht durch die gegebenen Zahlen festgelegt. Tatsächlich E|Y⊆I, weil jedes e∈E aus dem ersten Brent-Fehler stammt und einen zweiten Partner Q∈K′ mit (b₀e−Q)|Y=0 besitzt. Also dim I≥ν.

Die Überlappungsräume haben sogar eine konstante Beschreibung. Schreibe W⁰=D_z W für den konstanten Rohraum auf Y, D_z=A₀^roh+zB₀^roh, und β=B₀^roh/D_z. Auf Y sind die a-Punkte konstant, da die Rohspalten proportional sind. Daher sind W_P⁰ konstant. Für einen Vektor w auf Y_P gilt

```
w∈I_P ⇔ D_z w∈W_P⁰ und B₀^roh w∈W_P⁰
       ⇔ A₀^roh w∈W_P⁰ und B₀^roh w∈W_P⁰. (20.7)
```

Dies ist die Skalenerweiterung eines konstanten linearen Systems, auch bei Nullstellen von B₀^roh. Die normierte Überlappung I_P ist daher im gegebenen Scherparameter konstant. Ihre Dimension und die Zerlegung (20.6) sind exakte notwendige Daten, ohne einen neuen Rahmen einzuführen.

### 3.3 hergeleitet (Prosa) – Lokalisierung des fehlenden Relationstransfers

Für jede Polynomrelation Σ f_i(A^Y)j_{i,Y}=0 mit j_i∈J liegt χ=Σ f_i(A^Y)π(j_i)_Y in I: Wegen κ(j_i)∈K′ fällt der βj_i-Anteil heraus und χ∈W; wegen b₀π(j_i)∈K′ und A^Y-Invarianz liegt βχ∈W. Dies überträgt C16 (16.4) exakt modulo I, nicht als Nullgleichung. Insbesondere χ_Y aus (19.9) hat auf jeder Faser mit I_P=0 den Wert null. Ein Verbot dieser Überlappung auf den relevanten Faserträgern würde also genügen.

Eine genauere notwendige Bedingung kommt aus der konstanten Eingabebasis von C. Wähle x₁=q_z ξ₁, x₂=q_z ξ₂ mit konstanten ξ_i. Schreibe die einzige quadratische Relation darin als x₁F₁(a)+x₂F₂(a)=0. F₁,F₂ sind formale Quadriken mit eventuell z-abhängigen Koeffizienten. Auf einer Y-Faser P setze die konstanten Matrizen

```
Q_P=[qξ₁,qξ₂]|Y_P,  P_P=[p_βξ₁,p_βξ₂]|Y_P,
r_P=(F₁(P),F₂(P))^t.
```

Dann (Q_P−zP_P)r_P=0, χ_P=P_P r_P∈I_P. Wenn χ_P≠0, muss der generische Rang des Büschels Q_P−zP_P genau eins sein: Rang zwei erzwingt r_P=0, Rang null Q_P=P_P=0. Sein Kern darf nicht konstant sein (sonst P_P r_P=0). Ein Rang-eins-Büschel mit zwei Spalten und nichtkonstantem Kern hat einen konstanten eindimensionalen gemeinsamen Bildraum. Denn beide Koeffizientenmatrizen haben Rang höchstens eins; schreibe Q_P=v a^t, P_P=w b^t. Bei unabhängigen v,w und unabhängigen a,b wäre der generische Rang zwei; bei proportionalen a,b wäre der Kern konstant. Somit kann man schreiben

```
Q_P=v_P a_P^t, P_P=v_P b_P^t,
a_P,b_P∈F₀² unabhängig, 0≠v_P∈I_P.        (20.8)
```

Die letzte Inklusion folgt aus χ_P≠0 und χ_P∈I_P, sowie (20.7). Auf dieser Faser ist die Relationsrichtung der Werte F₁(P),F₂(P) genau der bewegte Kern von a_P^t−z b_P^t, also projektiv eine nichtkonstante Möbiusfunktion von z. Es ist mindestens eine Faser dieser Art nötig. Jede kostet eine Dimension des direkten Summenraums I, also gibt es höchstens p−2u Fasern, auf denen der konkrete χ_Y nichtnull ist. Die Aussage gilt für die in konstanter Eingabebasis gewählte Relation; die Normierung der Relation ändert diese Bedingungen nicht.

Dies ist eine schärfere lokale Restbedingung als bloß I≠0. Insbesondere würde genügen, auf jeder Y-Faser mit einem Rang-eins-C-Büschel und bewegtem Kern die Direktheit I_P=0 (oder das Verschwinden von r_P) zu zeigen. Aus (20.6)–(20.8) allein erhalte ich das nicht. Eine lokale Direktheit für alle Faserträger von C ohne Zusatznachweis wäre unzulässig. Das ist keine Gegenrealisierung eines Brent-Verfahrens, sondern die präzise verbleibende Transferobstruktion.

### 3.4 hergeleitet (Prosa) – Sättigungsrechnung bei ν=2,r_e=1

Die übrige Rechnung in C19 §3.2 lässt sich bestätigen. Bei ν=1,ω=0 gilt H_e=C,r_e=0. Bei ν=2,ω=0 und r_e=1 gilt nach (19.7) A=0, b₀v₀∈K′, Ξ(b₀v₀)=0, v₀∉J. Q18 erzwingt H_eP₂=HP₂, dim H_e=3, dim K₂(H_e)=5. Q17 bildet diesen Raum isomorph auf (L₀|Ω)^3⊕E|Y ab; insbesondere v₀|Ω≠0.

Wähle die Basis x=h₀f, z₁=h₀k, y von H_e mit u_λ(z₁)=v₀ und u_μ(z₁)=0. f,k sind unabhängige Linearformen. Der Schnitt h₀P₃∩yP₂=yLP₁ hat Dimension drei. Für eine quadratische Relation xF+z₁G+yG′=0 folgt G′=LR₁ und formal

```
fF+kG+R₂R₁=0.                              (19.10)
```

Der Kern der Abbildung (F,G)↦fF+kG hat Dimension drei. Wäre R₂∈(f,k), wären drei freie Dimensionen von R₁ möglich, also dim K₂(H_e)=6. Deshalb R₂∉(f,k); im Quotientenring nach (f,k) ist R₁ null, also R₁∈span(f,k). Damit ist der G-Projektionsraum fP₁+F R₂ von Dimension vier. Die Ω-Zeilen sind die Koeffizienten von (1/2)∂_{X_λ}G, multipliziert mit v₀|Ω. Wenn ∂_{X_λ}f=0, ist der Ableitungsrang auf fP₁ höchstens eins und mit R₂ höchstens zwei; das widerspricht dem Ω-Rang drei. Also ∂_{X_λ}f≠0. Die Ableitung auf fP₁ ist dann invertierbar (Faktor 2 auf Ff, Faktor ∂_{X_λ}f auf dem Quotienten, entsprechend skaliert). Die zwei unabhängigen Relationen mit Ω-Zeilenfehler null liefern zwei unabhängige Y-Fehler. Dies bestätigt (19.11), aber ergibt keinen Nullzwang auf I. Der zweite Zeuge stammt nicht notwendig aus K₂(C); man darf (20.8) nicht automatisch auf ihn anwenden.

Fundstellen: C19 §3, (19.8)–(19.11); C18 (18.7)–(18.9); C2 Q17/Q18; Übergabe T8, K1, D1, L4; C16 (16.3),(16.4); C17 §4.1/5.1. Die lokalen Formeln (20.6)–(20.8) sind hier hergeleitet.

## 4. offen – Restliste und kleinste fehlende Aussage

| (ν,ω) | Status | Verbleibende Bedingungen |
|---|---|---|
| (0,1) | entfällt | Grad 1 nach §1; Grad 0 nach §2 |
| (1,1) | entfällt | Grad 1 nach C19 §4.2/§1; Grad 0 nach §2 |
| (1,0) | offen | nur FP5 Grad 1; H_e=C,r_e=0; konstante Eingabebasis, einzige bewegte Relationslinie, χ_Y≠0 spannt E|Y; mindestens eine lokale Obstruktionsfaser (20.8) |
| (2,0) | offen | nur FP5 Grad 1; dieselbe Relationsbedingung und lokale Obstruktion; entweder r_e=0,H_e=C, oder r_e=1 mit (19.11), A=0 und voller Q17-Sättigung auf H_e |

Die bereits entfallenen Zeilen (0,0) und (0,2) werden nicht neu untersucht. Alle unveränderten Bedingungen aus C18/C19 gelten weiter. Insbesondere bleibt ν+ω≤2, b_e+r_e=2+ω, und im A⊆L₀. Der Ausschluss von Grad 0 aus §2 gilt auch in den beiden ω=0-Zweigen, deshalb bleiben ausschließlich bewegte Ausnahmeblöcke.

**Kleinste gemeinsame fehlende Aussage:** Im bewegten Ausnahmeblock des vorliegenden Haushalts kann die einzige quadratische Relation auf dem konstanten Eingaberaum C auf keiner Y-Faser einen nichtnulligen Transferfehler χ_P besitzen. In der präzisierten Fassung genügt: Für die Faserbüschel (20.8) mit nichtnulligen Relationswerten sind die Überlappungsräume I_P mit dem gemeinsamen Bild Fv_P unverträglich. Dann χ_Y=0 entgegen Q17. Alternativ genügt die Konstanz der einzigen Relationslinie in der konstanten Eingabebasis. Ein globaler Satz F^Y=W⊕βW wäre wesentlich stärker als nötig; wegen E|Y⊆I und ν>0 wäre er bereits ein Ausschluss. Die lokale Ersatzformel liefert ihn nicht. Ich habe keinen vollständigen Ausschluss der beiden ω=0-Zweige.

## 5. hergeleitet (Prosa) – m=11 (kurz)

Für das g=0,s=1-Tupel (3,0,1,0,1,4,1) gilt im Zweig t_λ>0 nach FP4 d_Ω=R=1. (19.1),(19.3) gelten auf S=K′; der ganze feste-Block-Ausschluss §2 braucht weder h*=0 noch die Faktorisierung. Somit ist nur FP5 Grad 1 möglich. Der ω=1-Ausschluss im bewegten Block aus §1 braucht dagegen den konkreten m=10-Haushalt und ist nicht automatisch übertragbar. Für das g=0,s=0-Tupel (4,0,1,0,0,4,0) ergibt §2 bei t_λ>0 und festem Block noch u_μ(H)=w_μ(H)=0, aber die abschließende Kette fehlt. Beim g=1-Tupel (3,1,1,0,0,5,2) sind d_Ω=R=1 und P(c_μκ(H_μ))=0 nicht generell garantiert; (20.1) benötigt diese zusätzliche Projektionskontrolle, und der Kern auf S muss die Gerade S∩L₀ sein. Keine Übertragung ohne Nachweis. Die lokalen Formeln (20.6),(20.7) gelten stets bei d_Y=0, T8, konstantem Rohgraph und SC auf Y; (20.8) gilt für einen zweidimensionalen konstanten Eingaberaum mit bewegter lokaler Relation. Kein vollständiger Ausschluss eines m=11-Tupels.

## 6. offen – Status und Quellen

Hergeleitet (Prosa): erneute Rechnung (19.12), Kontrolle §1.2/§4.2 und (19.8)–(19.11); Ausschluss des festen Blocks durch (20.2)–(20.5); damit Ausschluss beider ω=1-Zweige. Für ω=0: exakte lokale Paarzerlegung, konstante Überlappungsräume und notwendige Rang-eins-Büschelform der nichtnulligen Y-Transferfehler. Zwei Zweige bleiben offen. Keine Neuheitsbehauptung, keine numerische Brent-Realisierung, kein Lean, keine Repository-Änderung. Besonders die Anwendung von L4 auf H_μ in §2.2 und die lokale Restbedingung (20.8) sollten gegengelesen werden.

Quellen am Commit `8a779b434859e2ea6288412761f29e253e6ed24d`, C-Dateien relativ zu `erkundung/steigung-150-31/quadratisch/`:

- `chatgpt-19-m10-ausnahmeblock-kopplung.md`, §1.2, (19.1)–(19.14), §§3–4.
- `pruefung-m10-kopplung.md`, Lesung und Hinweise.
- `chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, (18.1)–(18.9), A1.2.
- `chatgpt-8-rangschranke.md`, FP3–FP5, A.2.
- `chatgpt-10-m10-fall2-kopplung.md`, §1, ψ- und Kommutatoridentität.
- `chatgpt-2-606-125.md`, Q17/Q18; `chatgpt-4-kette.md`, K35/K35a.
- `chatgpt-16-m10-kubische-relation-y-transfer.md`, (16.3)/(16.4); `chatgpt-17-m10-inzidenzen-richtungsabschluss.md`, §§4.1/5.1.
- `erkundung/steigung-150-31/uebergabe-chatgpt.md`, T7,T8,T17,K1,D1,D2*,P2,L2,L4.
- `erkundung/astra-lage-3/antwort.md`, (2),(3),(4c).
