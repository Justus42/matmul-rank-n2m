Außerhalb der Stufen, ungeprüft, kein Status.

# m=10, Fall 2 – Ausschluss der letzten beiden Fehlerzweige

## 0. hergeleitet (Prosa) – Stand, Prüfung und Ergebnis

Gelesen: main bei `01433d3aea5ca0387ecd2c58b513c49a13abaccf`, insbesondere `chatgpt-20-m10-fester-block-y-transfer.md` (C20) und `pruefung-m10-fester-block.md`. Die nicht nachgerechneten Aussagen (20.7), E|Y ⊆ I, (20.8) und §3.4 werden unten kontrolliert. Ich finde darin keinen weiteren Fehler. Eine Präzisierung: Die Konstanz der Relationslinie ist hinreichend für den Y-Transfer; eine allgemeine Umkehrung wird nicht benötigt. Der neue Ausschluss zeigt die Unverträglichkeit der gesamten Haushalte, nicht einen allgemeinen Satz I_P=0 für d=1.

**Ergebnis:** Beide letzten Zweige (ν,ω)=(1,0),(2,0) entfallen. Der Hebel ist eine korrigierte Ableitungsformel für die z-abhängige Richtung μ, verbunden mit zwei linearen Identitäten auf dem bewegten Ausnahmeblock und einer Quotientenrechnung. Unter den übernommenen früheren Ausschlüssen entfällt damit Fall 2 bei m=10 insgesamt. Fall 1 wird nicht mit ausgeschlossen.

Ein gemeinsamer generischer Scherrahmen SC, FE, 2≠0; F=F₀(z), mit gegebenenfalls konstant erweitertem Körper und dem bereits generischen, bezüglich z konstanten Richtungsparameter λ. Insbesondere trennt ℓ=a_λ die verschiedenen konstanten Y-Punkte. Keine Umnormierung, kein Rahmenwechsel. C18 usw. bezeichnen die entsprechenden ChatGPT-Dateien.

Übernommene Daten:

```
H=h₀P₁ ⊕ Fh′, V₀=Fh₀, dim H=4, dim J=10,
S=K′, dim K′=19, dim Z=11, dim K″=31,
h*=e=g=0, d=d_Ω=d_C=R=1, d_Y=0,
dim HP₁=8, dim HP₂=13,
E=E_λ=u_λ(H), dim E=2, L₀=Fv₀⊂E,
t_λ=t_all=1, q_Y=ν, C=ker u_λ|H=ker(u₁,u₂)|H,
dim C=2, u_μ=A u_λ, im A⊆L₀,
D_E=(m₀−ℓ A)|E : E→E,
ω=0, ν∈{1,2}, FP5 Grad 1.
```

Hier ist m₀=a_μ, ℓ=a_λ, M=K″∩F^Ω, N=U⊕Z, P die Projektion modulo K″, B(x)=P(b₀x) auf K′, Ξ die Abbildung aus T7. Das lineare A:E→L₀ ist nicht die Rohmatrix des ersten Faktors. Schreibe G=E∩U (dim G=2−ν). Die ψ- und D2*-Identitäten gelten wie zuvor. Um Symbolkonflikte mit den Rohmatrizen zu vermeiden, werden die beiden Richtungsskalare der Ableitung unten α_d, β_d genannt.

## 1. hergeleitet (Prosa) – Nachrechnung des lokalen Transfers

### 1.1 hergeleitet (Prosa) – (20.7) und E|Y ⊆ I

W=K′|Y, β=b₀|Y. Da d_Y=0, gilt K″|Y=W; daher A_i^Y W⊆W und F^Y=W+βW (T8). Auf Y sind die a-Punkte konstant im Scherparameter. Die Faserräume W_P zerfallen direkt, ebenso I_P={w∈W_P:βw∈W_P}. Setze D_z=A₀^roh+zB₀^roh, W⁰=D_zW; dies ist der konstante Rohraum (C17 §5.1). Dann W_P=D_z^{-1}W_P⁰ und β=B₀^roh/D_z. Somit punktweise, einschließlich Nullstellen von B₀^roh:

```
w∈I_P ⇔ D_z w∈W_P⁰, B₀^roh w∈W_P⁰
       ⇔ A₀^roh w∈W_P⁰, B₀^roh w∈W_P⁰.
```

Das letzte System ist konstant, also (20.7). Es wird keine bloße Ableitung-null-Aussage als Konstanznachweis benutzt. Die surjektive Paarabbildung (w,v)↦βw−v hat Kern {(w,βw):w∈I}; daher dim I=p−2u, u=dim U. Faserweise dim I_P=2d_P−|Y_P|, d_P=dim W_P.

Für e=u(j)∈E gilt (b₀e−Q(j))|Y=0 und Q(j)∈K′. Folglich e|Y∈I. Insbesondere dim I≥ν. Für eine beliebige Polynomrelation auf J|Y liegt der Transferfehler auf π(J)|Y in I, da κ(j)=π(j)−b₀j∈K′, b₀π(j)∈K′ und W unter den A_i^Y invariant ist. Das ist der Transfer modulo I, nicht die Nullbehauptung.

### 1.2 hergeleitet (Prosa) – (20.8)

Bei ω=0 ist C ein zweidimensionaler konstanter Eingaberaum (C19 §3.1): Für h=q_zξ∈C und a_i h=q_zη_i verschwinden alle drei Taylorwerte des quadratischen R_i(X)=A₀(X)q_Xη_i−A_i(X)q_Xξ. Mit 2≠0 ist dies das konstante Koeffizientensystem. Die Projektion auf ξ ist injektiv und liefert eine konstante Basis ξ₁,ξ₂. Auf Ω gilt h=D_z h̃ mit h̃ konstant und π(h)=−b₀h.

Sei x₁F₁(a)+x₂F₂(a)=0 die einzige quadratische Relation in dieser Basis, x_i=q_zξ_i. Auf einer Y-Faser P setze r_P=(F₁(P),F₂(P))^t, Q_P=[qξ₁,qξ₂]|Y_P und P_P=[p_βξ₁,p_βξ₂]|Y_P. Dann

```
(Q_P−zP_P)r_P=0,
χ_P=P_P r_P∈I_P.
```

Falls χ_P≠0, hat das Büschel generisch Rang eins: Rang zwei gäbe r_P=0, Rang null Q_P=P_P=0. Die Koeffizientenmatrizen haben jeweils Rang eins (alle 2×2-Minoren sind null; die Nullmatrix würde ebenfalls χ_P=0 erzwingen). Schreibe Q_P=v a^t, P_P=w b^t. Bei unabhängigen v,w und unabhängigen a,b wäre der generische Rang zwei. Proportionale a,b ergäben einen konstanten Kern mit P_P r_P=0. Also sind v,w proportional, und nach Absorbieren des Faktors gilt (20.8):

```
Q_P=v_P a_P^t, P_P=v_P b_P^t,
a_P,b_P unabhängig, 0≠v_P∈I_P konstant.
```

Aus χ_P≠0 und der Konstanz von I_P folgt die letzte Inklusion. Die Kernrichtung von a_P^t−z b_P^t ist eine nichtkonstante projektive Möbiusfunktion von z. Dies ist eine notwendige lokale Bedingung, keine Behauptung, dass I_P allein einen rein auf Y_P getragenen K′-Vektor liefert.

### 1.3 hergeleitet (Prosa) – Noch engere lokale Daten und die Lift-Grenze

Aus C18 (18.9) und ω=0 folgt dim K₂(C)=1. In der dortigen Basis x=h₀f, y=h′+h₀g₁ lautet die einzige Relation 𝓡=yLf−x R₂, R₂=Q+Lg₁, h′L=h₀Q, f∤R₂. (g₁ ist hier eine Linearform, nicht der Defekt g.) Wenn L(P)=Q(P)=0, verschwinden beide Relationskoeffizienten an P, auch nach Wechsel zur konstanten Basis. Dann χ_P=0. Auf jeder tatsächlichen Obstruktionsfaser ist also (L(P),Q(P))≠(0,0). Die Schnittgleichung zeigt dort dim H|Y_P≤1; die Einschränkung von C ist nichtnull, somit sogar gleich eins. Da S=JP₁=K′ und alle a_i auf P skalar wirken, ist W_P=J|Y_P. Wegen dim J/HP₁=2 folgt

```
1≤d_P≤3,  1≤i_P:=dim I_P≤d_P,
|Y_P|=2d_P−i_P.
```

Die lokal nicht durch diese Dimensionsbedingungen ausgeschlossenen Zahlen sind (d_P,|Y_P|,i_P)=(1,1,1),(2,2,2),(2,3,1),(3,3,3),(3,4,2),(3,5,1). Dies sind keine realisierten Verfahren. Bei d_P=1 kann etwa abstrakt W_P=F, Q_P=(1,0), P_P=(0,1) gelten; dieses lokale Modell erfüllt die Überlappungs- und Büschelgleichungen, aber nicht notwendigerweise eine globale Brent-Hebung. Daher folgt der Ausschluss nicht allein aus den lokalen Zahlen.

Ein Lift von v_P nach K′ hat nur auf Y die gewünschte Unterstützung. Der Ω-Anteil modulo U ist im Allgemeinen nicht null. Tatsächlich würde ein nichtnulliger Lift mit reinem Y_P-Träger unter jeder a-Richtung ein Eigenvektor sein. Nach dem generischen Richtungsabschluss D_λ(K′)=J und K35a wäre das unmöglich. Die Graphabbildung W_P→F^Ω/U ist also auf W_P injektiv; die lokale Projektion nach Y liefert gerade keinen solchen Lift. Der unten geführte Widerspruch benötigt keine unbegründete Beseitigung des Ω-Anteils.

### 1.4 hergeleitet (Prosa) – Der globale Zeuge, Nachrechnung §3.4

Für die symmetrische Darstellung von 𝓡 sei j_i=Σ a_l h_il die Zeilenkontraktion. Auf C verschwinden u_i,w_i,ψ, also die drei Ω-Zeilen von Q17. Daher gilt für e_R=u(j)∈E:

```
e_R|Y=χ_Y≠0,
e_R|Ω=−2Θ(j)|Ω∈Z.                          (21.1)
```

Die zweite Aussage folgt aus π(a_i h)=−b_i h auf Ω für h∈C, oder direkt Q2. Auf Y gilt π(a_i h)=a_iπ(h), also ist die erste Aussage exakt (19.9). Insbesondere im Zweig ν=1 gilt

```
E=F e_R+G,   E|Ω⊆N.                         (21.2)
```

Denn G=E∩U ist eine Gerade, e_R|Y≠0 und U⊂N. Die Nichtnullheit von χ_Y ist auch der Grund, weshalb die Relationslinie in der konstanten Eingabebasis nicht konstant sein kann.

C20 §3.4 hält: Bei ν=2,r_e=1 erzwingt Q18 H_eP₂=HP₂, dim K₂(H_e)=5 und Q17 einen Isomorphismus auf (L₀|Ω)^3⊕E|Y. Nach (19.7) ist A=0. Mit x=h₀f, z₁=h₀k, y wie dort und u_λ(z₁)=v₀ ist fF+kG₁+R₂R₁=0 die formale Relationsgleichung. Der Kern auf (F,G₁) hat Dimension drei; R₂∈(f,k) würde drei freie Dimensionen von R₁ und somit Kernrang sechs liefern. Also R₂∉(f,k), R₁∈span(f,k); der G₁-Projektionsraum ist fP₁+F R₂. Die Ω-Zeilen werden durch (1/2)∂_{X_λ}G₁ bestimmt. Falls ∂_{X_λ}f=0, hat die Ableitung auf fP₁ Rang höchstens eins, mit R₂ höchstens zwei; das widerspricht dem Rang drei. Bei ∂_{X_λ}f≠0 ist die Ableitung auf fP₁ invertierbar, da die Faktoren ∂f und 2∂f nicht null sind. Die zwei unabhängigen Relationen mit Ω-Zeilenfehler null müssen zwei unabhängige Y-Fehler liefern. Der neue Ausschluss unten beseitigt den ganzen ν=2-Zweig einschließlich dieser Sättigungsvariante, ohne einen zusätzlichen Widerspruch in (19.11) zu postulieren.

Fundstellen: C20 §3.1–3.4; C19 (19.8)–(19.11); C18 (18.7)–(18.9), A1.2; C17 §4.1/5.1; C16 (16.3)/(16.4); C2 Q17/Q18; Übergabe T7/T8, D2*, L4.

## 2. hergeleitet (Prosa) – Zwei Identitäten auf dem bewegten Block

Wähle die Richtung μ als räumlichen Teil des primitiven linken Nullvektors n(z)=n₀+zn₁ des FP5-Grad-eins-Blocks B* (C8 FP5). Schreibe n(z)=(-t*,μ₁,μ₂). Dies ist nur die Skalierung derselben stabilisierenden Richtung, kein Rahmenwechsel. Die Größen t*,μ sind affin in z mit konstanten Rohkoeffizienten. Auf B* gilt m₀=t*. Weil n₀,n₁ unabhängig und alle Stellen Rang zwei haben, gilt c_μ≠0 auf jeder Stelle von B* (C19 §1.2/C20 §1).

Mit μ'=α_d μ+β_d λ (Ableitung nach z) erhält man aus (19.12) in genau dieser Normierung:

```
b₀ c_μ = α_d c_μ + β_d c_λ      auf B*.     (21.3)
```

Denn n·a=0 und a'=c, c'=-2b₀c liefern n₁·c=b₀ n·c; c₀=0 und n·c=c_μ. Wären die räumlichen Teile von n₀,n₁ abhängig, wäre μ' proportional μ, also β_d=0 und b₀=α_d auf ganz B*. Das widerspricht FP4 (b₀ nicht affin in a auf B*). Somit sind die räumlichen Teile unabhängig, β_d≠0. Insbesondere gibt es einen eindeutigen konstanten affinen Punkt P*=(1,P*_1,P*_2) mit n₀·P*=n₁·P*=0. Setze ℓ_*=a_λ(P*). Aus n₁·a+c_μ=0 und n₁·P*=0 folgt auf B*:

```
c_μ=−μ'·(a_sp−P*_sp)=−β_d(ℓ−ℓ_*).        (21.4)
```

Der α_d-Term verschwindet wegen m₀=t*=μ·P*_sp. Zusammen mit (21.3) folgt die besonders nützliche Form

```
b₀(ℓ−ℓ_*)=α_d(ℓ−ℓ_*)−c_λ       auf B*.   (21.5)
```

Keine Division durch ℓ−ℓ_* ist für (21.5) nötig; tatsächlich ist dieser Faktor auf B* nichtnull. P* ist ein konstanter projektiver Punkt mit X₀≠0, kein neu gewählter Normierungspunkt. Ein konstanter Y-Punkt P mit m₀(P)=t* ist notwendig P*, denn die Gleichung gilt über F₀(z) und setzt beide konstanten Koeffizienten null.

Fundstellen: C8 FP4/FP5; C19 (19.12); C20 §1. Neu sind die Unabhängigkeit der räumlichen Nullvektorkoeffizienten aus FP4 und (21.4)–(21.5).

## 3. hergeleitet (Prosa) – Korrigierte Ableitung für die bewegte Richtung μ

Die bisherige gerichtete L4-Formel darf nicht ohne Korrektur auf eine bewegte Richtung angewandt werden. Die folgende Rechnung liefert exakt den Zusatzterm. Sei h=q_zξ∈H mit u_μ(h)=0, und a_i h=q_zη_i (i=1,2). Für die ursprünglichen Richtungen seien

```
R_i(X;ξ,η_i)=A₀(X)q_Xη_i−A_i(X)q_Xξ.
```

Wie in L4 gilt R_i(z)=0, R_i'(z)=−D_z u_i(h), R_i''(z)=−2D_z w_i(h). Hier bezeichnet der Strich die Ableitung in X bei festgehaltenen Eingabekoeffizienten. Der Punkt bezeichnet die Ableitung der Eingabekoeffizienten nach z.

Differenziere zunächst Σ μ_i R_i(z)=0 insgesamt. Die μ'-Terme mit R_i(z) sind null. Der Beitrag Σ μ_i R_i'(z) ist wegen u_μ(h)=0 null. Somit Σ μ_i R_i(z;ξ̇,η̇_i)=0. Insbesondere h^d=q_z ξ̇∈H_μ, mit Fortsetzung q_z(Σ μ_i η̇_i)=m₀ h^d. Nun differenziere Σ μ_i R_i'(z)=0 insgesamt. Die drei Terme sind genau −D_z u_{μ'}(h), −2D_z w_μ(h), −D_z u_μ(h^d). Daraus folgt:

```
2 w_μ(h)+u_{μ'}(h) = −u_μ(h^d), h^d∈H_μ. (21.6)
```

Es wird keine Linearität von ξ↦ξ̇ behauptet. Auch h^d∈H wird nicht behauptet. (20.1) gilt für jede Richtung μ mit T_μ=0, unabhängig von ihrer Konstanz: P(c_μS)=0 aus T17; wegen g=0 ist κ(J)⊂S, und P2/L2 liefert u_μ(H_μ)⊆L₀. Da u_{μ'}(h)∈E und L₀⊂E, folgt aus (21.6) w_μ(h)∈E. D2* und u_μ(h)=0 geben w_μ(h)|Y=0, also w_μ(h)∈G. Anwenden von B liefert unter Benutzung μ'=α_d μ+β_d λ:

```
w_μ(h)∈G,
2 B(w_μ(h)) = −β_d B(u_λ(h))
                  für h∈ker(u_μ|H).        (21.7)
```

Das ist der benötigte Ersatz für L4 in der bewegten Nullrichtung. Die Korrektur β_d ist nichtnull nach §2.

Fundstellen: Übergabe L4 und R_i-Identitäten; C20 (20.1); C18 (18.1); (21.3)–(21.4).

## 4. hergeleitet (Prosa) – Quotientenrechnung und Ausschluss von (2,0)

### 4.1 hergeleitet (Prosa) – Wirkung von m₀ auf die Projektionsgeraden

Weil d_Y=0, gilt K″=K′+M. Daher m₀K″⊆K″: m₀K′⊆K″ nach Definition, m₀M⊆M nach FP4. Somit induziert m₀ einen wohldefinierten Operator auf F^r/K″. Nach (4a) ist B(E)=P(b₀Z). Außerhalb B* stabilisiert b₀ die M_B, Z⊂M; also liegt dieses Bild im Quotientenbild von F^{B*}. Auf diesem wirkt m₀ als Skalar t*. Ebenso gilt P(ℓK″)=P(ℓM)=Fζ (ζ≠0 aus (19.1)), und diese Gerade liegt im Bild von F^{B*}, weil die übrigen Blöcke invariant sind. Somit gilt auf beiden Projektionsgeraden m₀=t*.

Aus Ξ(M)=L₀, ker(Ξ|M)=N und ker Ξ=K′⊕Z folgt für w∈K″ die exakte Formel:

```
Ξ(w)=q v₀ ⇒ P(ℓw)=q ζ.                    (21.8)
```

Denn K″=K′+M, und ℓ annihiliert K′⊕Z modulo K″ (K1). Normierung von ζ wie in (19.1), nämlich ζ=P(ℓη) für Ξ(η)=v₀.

Falls A≠0, gilt aus (19.6) P(c_λv₀)=0, Ξ(b₀v₀)=v₀; b₀v₀∈K″ wegen v₀∈L₀. Insbesondere P(ℓ b₀v₀)=ζ. Schreibe Ae=α(e)v₀. Die dritte Koszul-Familie stabilisiert D_E=(m₀−ℓA)|E. Für e∈E gilt daher:

```
B(D_E e)=P(m₀ b₀e)−P(ℓb₀Ae)
        =t* B(e)−α(e)ζ.                    (21.9)
```

Bei A≠0 erzwingt die Formel ζ∈B(E); wegen dim B(E)=1 also B(E)=Fζ. Diese Identifikation der beiden Projektionsgeraden ist neu und braucht keine Gleichheit von E und W_err.

### 4.2 hergeleitet (Prosa) – Hilfswiderspruch auf der Linie L₀

Wenn A≠0 und h∈H mit u_λ(h)=v₀, u_μ(h)=w_μ(h)=0 existiert, dann ist dieser Haushalt unmöglich. Tatsächlich gibt D2* c_μψ(h)=0 und wegen c_μ≠0 auf B* auch ψ(h)|B*=0. Zugleich

```
r=c_λψ(h)=b₀v₀−w_λ(h)∈M,
Ξ(r)=v₀.                                   (21.10)
```

Die Inklusion in M folgt aus b₀v₀∈K″, w_λ(h)∈K′ und Ω-Träger der rechten D2*-Differenz. Ξ(r)=v₀ nach (19.6). Da r aber auf B* null ist, liegt r in N (alle anderen M_B=N_B), also Ξ(r)=0. Widerspruch.

### 4.3 hergeleitet (Prosa) – ν=2

Dann G=E∩U=0. Nach (21.7) gilt w_μ(h)=0 auf ker(u_μ|H) und wegen β_d≠0 auch B(u_λ(h))=0 dort. Mit der Surjektivität u_λ(H)=E und Faktorisierung ist u_λ(ker u_μ)=ker A. Somit ker A⊆L₀. Bei A=0 wäre ker A=E der Dimension zwei, unmöglich. Bei A≠0 ist ker A eine Gerade, also ker A=L₀. Wähle h∈H mit u_λ(h)=v₀. Dann u_μ(h)=0, w_μ(h)=0; §4.2 widerspricht. Damit ist der gesamte Zweig (ν,ω)=(2,0) ausgeschlossen, insbesondere r_e=1 (dort ohnehin A=0) und r_e=0.

Fundstellen: C19 (19.1)/(19.5)/(19.6), C20 (20.1); Astra (4a); C8 FP3/FP4; K1; (21.7)–(21.10).

## 5. hergeleitet (Prosa) – Ausschluss von (1,0)

Nun G=E∩U eine Gerade. Der Zeuge (21.1) erfüllt e_R|Y≠0 und e_R|Ω∈Z. Drei disjunkte Fälle sind zu behandeln.

### 5.1 hergeleitet (Prosa) – A=0

Aus (21.7) auf ganz H folgt B(G)≠0, weil β_d≠0 und B(u_λ(H))=B(E)≠0. E ist unter m₀ invariant, G ebenfalls (Ω-Träger). Der diagonale Multiplikator m₀ hat auf E eine Eigenbasis (Spektralprojektoren); jeder Eigenraum in K′ ist nach C18 A1.2 höchstens eindimensional. Also sind die Eigenwerte verschieden. G ist eine Eigenlinie, mit Eigenwert t*, weil B(G)≠0 und B(E) vom Quotientenoperator m₀ mit t* multipliziert wird. Die andere Eigenlinie hat Eigenwert t₁≠t* und B-Bild null, also ist sie L₀. (Hier wird gerade nicht E⊆U vorausgesetzt.)

Sei 0≠v₀∈L₀. Wegen (21.2) gilt v₀|Ω∈N. Außerdem verschwindet v₀ auf B*, da sein Eigenwert t₁≠t* ist. Daher c_λv₀∈M: auf B* null, auf allen übrigen Blöcken wirkt c_λ faserkonstant und stabilisiert M_B=N_B. Nach (19.1) folgt Ξ(b₀v₀)=v₀. Da v₀∈L₀, ist b₀v₀∈K″, und (21.8) liefert P(ℓ b₀v₀)=ζ≠0. Dieser Vektor hat unter dem Quotientenoperator m₀ Eigenwert t₁, weil m₀v₀=t₁v₀ und die Multiplikatoren kommutieren. Andererseits liegt er auf Fζ mit Eigenwert t*. Widerspruch. Also A=0 ausgeschlossen. Hier wird der globale Q17-Zeuge wesentlich benutzt, um E|Ω⊆N zu erhalten.

### 5.2 hergeleitet (Prosa) – A≠0 und G=L₀

Dann v₀∈U und b₀v₀∈M. Nach (19.5)/(19.6) gilt c_λv₀∈M (P(c_λv₀)=0 und Ω-Träger). Ebenso c_μv₀∈M aus P(c_μS)=0. Auf B* gilt nach (21.5):

```
ℓ b₀v₀ = ℓ_* b₀v₀ + α_d(ℓ−ℓ_*)v₀ − c_λv₀.
```

Alle Terme rechts liegen nach Einschränkung auf B* in M_B*: b₀v₀,v₀∈M, ℓ v₀∈M nach K1 (v₀∈K′), und c_λv₀∈M. Alternativ folgt die mittlere Inklusion direkt aus (21.4) und c_μv₀∈M. Auf den übrigen Blöcken liegt ℓ b₀v₀ in M_B, weil b₀v₀∈M und diese Blöcke invariant sind. Somit P(ℓ b₀v₀)=0, entgegen (21.8) und Ξ(b₀v₀)=v₀ aus (19.6). Dies schließt insbesondere die zuvor verbleibende nilpotente Alternative aus, ohne die Behauptung v₀∈J zu benötigen.

### 5.3 hergeleitet (Prosa) – A≠0 und G≠L₀

Hier ist B|G injektiv. Nach (21.9) gilt B(E)=Fζ. Wähle g₁∈G mit B(g₁)=ζ; g₁ ist kein Defektparameter. Dann E=Fv₀⊕Fg₁, v₀|Y≠0, g₁|Y=0. Schreibe A(g₁)=a_g v₀ und A(v₀)=α_v v₀.

**Unterfall a_g=0.** Wähle h∈H mit u_λ(h)=g₁. Dann u_μ(h)=0, und (21.7) gibt w_μ(h)∈G, B(w_μ(h))=−(β_d/2)ζ. Also w_μ(h)=−(β_d/2)g₁. Weil u_λ(h)=g₁ auf Ω getragen ist, liefert D2* w_λ(h)|Y=0, somit w_λ(h)∈U. Auf B* ergibt D2* mit c_μ≠0:

```
w_λ(h)=b₀ g₁+(c_λ/c_μ)w_μ(h)
       =b₀ g₁−(β_d/2)(c_λ/c_μ)g₁.
```

Nach (21.3) ist b₀=α_d+β_d c_λ/c_μ. Folglich gilt auf B*:

```
b₀g₁=2w_λ(h)−α_d g₁.                      (21.11)
```

Da g₁,w_λ(h)∈U⊂M, liegt b₀g₁|B* in M_B*. Auf den übrigen Blöcken stabilisiert b₀ M_B. Also b₀g₁∈M, im Widerspruch zu B(g₁)=ζ≠0. Dieser Unterfall entfällt.

**Unterfall a_g≠0.** Nach (21.9) hat D_E g₁ die Darstellung

```
D_E g₁=(t*−a_g)g₁+s_g v₀.
```

Auf Y gibt die Definition von D_E wegen g₁|Y=0: −a_g ℓ v₀|Y=s_g v₀|Y. Da ℓ die konstanten Y-Punkte trennt, ist v₀|Y auf genau einer Y-Faser P getragen und s_g=−a_g ℓ(P). Auf B* gilt m₀=t*; Einsetzen in dieselbe Gleichung ergibt

```
g₁=(ℓ−ℓ(P))v₀     auf B*.                  (21.12)
```

g₁ trifft B*, weil g₁∈U und B(g₁)≠0; daher ist auch v₀|B* nichtnull. Nochmals (21.9), nun für v₀, ergibt D_E v₀=t_v v₀−α_v g₁ mit einem Skalar t_v. Auf B* liefert (21.12):

```
(t*−α_vℓ)v₀=t_v v₀−α_v(ℓ−ℓ(P))v₀,
⇒ t_v=t*−α_v ℓ(P).
```

Auf Y, wo v₀ auf P nichtnull und g₁ null ist, liefert dieselbe D_E-Gleichung m₀(P)−α_vℓ(P)=t_v. Daher m₀(P)=t*. Nach §2 muss P=P* sein, weil Y-Punkte konstant sind und n₀,n₁ räumlich unabhängig sind. (Die Rechnung gilt auch bei α_v=0.)

Somit lautet (21.12) g₁=(ℓ−ℓ_*)v₀ auf B*. Die Identität (21.5) liefert dort

```
b₀g₁=α_d g₁−c_λ v₀.                       (21.13)
```

Wegen A≠0 gilt c_λv₀∈M nach (19.6) (auch wenn v₀ nicht in U liegt). Ferner g₁∈U⊂M. Also b₀g₁|B*∈M_B*. Außerhalb B* stabilisiert b₀ M_B. Damit b₀g₁∈M und B(g₁)=0, im Widerspruch zu B(g₁)=ζ≠0. Auch a_g≠0 entfällt.

Die drei Fälle §5.1–5.3 sind erschöpfend. Damit ist (1,0) ausgeschlossen. Der Beweis von §5.2/5.3 benutzt keinen weiteren Nachweis der Konstanz der einzigen Relationslinie; §5.1 benutzt stattdessen (21.1) und den Eigenraumabschluss aus C18.

Fundstellen: C18 A1.2, (18.1); C19 (19.1)/(19.5)–(19.7), C20 §3.1; C8 FP3/FP4; (21.1)–(21.9), (21.11)–(21.13).

## 6. hergeleitet (Prosa) – Restliste und Bedeutung für den Y-Transfer

| Restzweig | Ausschluss |
|---|---|
| (ν,ω)=(2,0) | §4.3: G=0 und bewegte Ableitung erzwingen entweder einen Rangwiderspruch oder ker A=L₀, dann (21.10). |
| (ν,ω)=(1,0), A=0 | §5.1: Q17-Zeuge (21.1), zwei Eigenlinien, Quotientenwirkung t*. |
| (ν,ω)=(1,0), A≠0, G=L₀ | §5.2: (21.5) und P(ℓ b₀v₀)=ζ widersprechen sich. |
| (ν,ω)=(1,0), A≠0, G≠L₀ | §5.3: a_g=0 führt zu (21.11), a_g≠0 zu (21.13), beide widersprechen B(g₁)≠0. |

Keine Zeile bleibt unter den übernommenen Daten offen. Die ursprüngliche kleinste fehlende Aussage (Verbot der lokalen Transferobstruktion) ist damit im konkreten Haushalt durch Widerspruch erledigt; es ist **kein** allgemeines Verbot von (20.8) für beliebige d=1-Profile oder ein unabhängiger allgemeiner Konstanzsatz für die Relationslinie. Die lokale Analyse §1 zeigt ausdrücklich, warum ein direkter Schluss auf einen reinen Y_P-Lift nicht gerechtfertigt ist.

Zusammen mit C18–C20 und den früheren t_λ=0-/ε=1-Ausschlüssen entfällt der vorgegebene Fall 2 (3,0,1,0,0,4,1) bei m=10 im gemeinsamen Rahmen (SC, FE, 2≠0). Für m=10, Fall 1, wird kein Abschluss beansprucht. Eine Neu-Enumeration ist nicht vorgenommen worden.

## 7. hergeleitet (Prosa) – m=11 (kurz)

Beim Tupel (3,0,1,0,1,4,1) mit t_λ>0 gelten die bewegten Blockidentitäten (21.3)–(21.5), der Ableitungsschritt (21.6) und u_μ(H_μ)⊆L₀ auch ohne h*=0. Die allgemeine Form von (19.5) liefert bei u_μ(H)≠0 die Nichtnullheit Ξ(b₀v₀)=v₀. Dann verbietet §5.2 bereits L₀⊆U unabhängig von der Faktorisierung. Unter den zusätzlichen Bildvoraussetzungen dim E=2, u_λ(H)=E und u_μ=A u_λ gelten auch der ν=2-Ausschluss und beide A≠0-Zweige bei ν=1: hierfür wurden h*=0 und die spezielle H-Normalform nicht gebraucht. Bei ν=1,A=0 verlangt §5.1 dagegen den Zeugen e_R mit e_R|Y≠0, e_R|Ω∈N und den eindimensionalen Eigenraumabschluss in K′. Beides darf für h*=1 nicht automatisch übernommen werden; ebenso ist u_λ(H)=E oder die Faktorisierung dort nicht generell gesichert. Deshalb kein vollständiger Ausschluss des m=11-Tupels.

## 8. offen – Prüfstatus und Quellen

Unter den übernommenen, teils bereits gegengelesenen Aussagen liefern die neuen Rechnungen einen vollständigen Ausschluss der beiden letzten m=10-Fall-2-Haushalte. Noch unabhängig zu prüfen sind insbesondere (21.4)/(21.5), der Korrekturterm in (21.6), die Quotientenwirkung (21.8)/(21.9) und die beiden Fälle (21.11)/(21.13). Kein Lean, keine numerische Brent-Realisierung, keine Repository-Änderung, keine Neuheitsbehauptung. Fall 1 bei m=10 sowie die genannten m=11-Übertragungsgrenzen bleiben offen.

Quellen am Commit `01433d3aea5ca0387ecd2c58b513c49a13abaccf` ([Repository-Stand](https://github.com/Justus42/matmul-rank-n2m/tree/01433d3aea5ca0387ecd2c58b513c49a13abaccf)). C-Dateien relativ zu `erkundung/steigung-150-31/quadratisch/`:

- `chatgpt-20-m10-fester-block-y-transfer.md`, §§1–3, (20.1), (20.6)–(20.8); `pruefung-m10-fester-block.md`, Hinweise.
- `chatgpt-19-m10-ausnahmeblock-kopplung.md`, (19.1)–(19.7), (19.8)–(19.12), §1.2; `pruefung-m10-kopplung.md`.
- `chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, A1.2, (18.1), (18.7)–(18.9); `pruefung-m10-korrektur.md`.
- `chatgpt-8-rangschranke.md`, FP3–FP5, A.2.
- `chatgpt-13-m16-m10-restfaelle.md`, A0–A2; `chatgpt-14-m16-abschluss-m10-kopplung.md`, §4; `chatgpt-15-m10-m11-fehlerkerne.md`, A1/A2, B1.
- `chatgpt-2-606-125.md`, Q17/Q18/Q20; `chatgpt-4-kette.md`, K35/K35a; `chatgpt-6-m10.md`, §4.2–4.3.
- `chatgpt-16-m10-kubische-relation-y-transfer.md`, (16.3)/(16.4); `chatgpt-17-m10-inzidenzen-richtungsabschluss.md`, §§4.1,5.1.
- `erkundung/steigung-150-31/uebergabe-chatgpt.md`, T7,T8,T17,K1,D1,D2*,P2,L2,L4; `erkundung/astra-lage-3/antwort.md`, (2),(3),(4a,c).
