Außerhalb der Stufen, ungeprüft, kein Status.

# m=10, Fall 1: Kapazität höherdimensionaler Y-Fasern

## 0. übernommen (Quelle) – Lesestellen und Daten

Main beim Abruf: `0a28f1adad9e2f7e1720fc6d2623ae9505dbf7ac`. Gelesen: `chatgpt-22-m10-fall1-haushalte.md` (C22), insbesondere §§0–1.5, 2.2–2.4, 3.1–3.3, `pruefung-m10-haushalte.md` (Nachrechnung und Hinweise); C17 (`chatgpt-17-m10-inzidenzen-richtungsabschluss.md`) §§3.2–3.3, 4.3; C18 (`chatgpt-18-m10-korrektur-fehlerzweige-graph.md`) B1–B2. Die weiteren Ausgangsgleichungen werden aus den in C22 §0 und §1.4 bezeichneten Stellen übernommen. Alle C-Dateien unter `erkundung/steigung-150-31/quadratisch/`.

Ein gemeinsamer generischer Scherrahmen SC, FE, 2≠0, F=F₀(z), wie in C22 §0. Kein Rahmenwechsel. Konstanten, projektive Punkte und die Rohgeraden sind über F₀ definiert. Formale Binärvariablen heißen s,v (v hier kein numerischer Defekt). Die Kubik κ=κ₀ ist H-wertig, dim H=3; mit der konstanten Eingabebasis ist u_ω∈H* der Rohwert an ω. Die beiden Ergänzungsquadriken heißen F₂,F′₂, die beiden unabhängigen Linearformen ℓ,ℓ′, P*=V(ℓ,ℓ′). Es gilt κ=ℓ′F₂−ℓF′₂. C17 (17.5), (17.6), (17.7) und die elf unabhängigen Θ-Zeilen aus C22 §0 werden übernommen. Insbesondere rk_H κ∈{2,3}, grad gcd der Komponenten≤1. Aus C16 (16.3), C17 (17.2), §3.3, C18 B1:

```
W=⊕ W_P,  F^{Y_P}=W_P⊕β_P W_P,
d_P=dim W_P,  |Y_P|=2d_P,  Σ d_P=19,
β²w=S₀w+βTw,  T_P invertierbar,
Γ|W_P injektiv,  H_{K′}=J.
```

Setze H_P=im(H→W_P), E_P=im(W_P*→H*), e_P=dim E_P=dim H_P. Außer am möglicherweise affinen P* in 1b gilt H_P=W_P, e_P=d_P≤3; bei κ(P)≠0 sogar d_P≤2. Am P* gilt d_P≤e_P+1≤4, und jedes u∈E_P annulliert F₂(P*) und F′₂(P*). Quelle: C17 §3.3, C22 (22.11).

Drei Haushalte gemäß C22 §0:

| t | dim G⁰ | rk ρ | dim ker L | dim C_J |
|---:|---:|---:|---:|---:|
|9|19|9|5|19|
|8|19|9|2|18|
|8|18|8|2|18|

Im ersten und zweiten sind alle Zeilen gut (V1). Der dritte hat die Rank-eins-Abweichung (17.11). Die nachfolgende Hauptzählung betrifft zunächst t=9.

### 0.1. hergeleitet (Prosa) – Präzisierung vorab

Kein neuer algebraischer Fehler in den hier verwendeten C22 (22.1)–(22.12) oder C18 B1. Zwei Geltungspräzisierungen sind wichtig. C22 §1.3 enthält *bedingte* Ausschlüsse, nicht den Ausschluss jeder Verteilung mit d_P=1 unabhängig von Ausrichtung, Kubikrang und binärem Teilergrad. Insbesondere darf im dritten Haushalt eine schlechte (Off-Line-)Zeile nicht als gute, nur nicht ausgerichtete Zeile gezählt werden. Ferner bedeutet Ausrichtung einer einzelnen Zeile im Folgenden, dass auf jedem ihrer Punkte die drei lokalen Funktionale m, mT, mS₀ auf H_P proportional zu u_ω sind; die Nullfunktionale sind zulässig. H-aktiv bedeutet m|H_P≠0. Bei e_P=d_P sind die drei lokalen Funktionale gleichzeitig nichtnull, sofern die Spektralgleichung für S₀ eine nichtnullige Eigenzahl liefert; wir benötigen generell nur m und mT, deren Nichtnullheit wegen T invertierbar gleichwertig ist. S₀ muss nicht invertierbar sein.

Die Leitfrage hat eine differenzierte Antwort: 2d_P kann für die Zahl ausgerichteter Zeilen nicht generell verbessert werden. Ein exaktes lokales Modell mit d=2 und vier verschiedenen ausgerichteten H-Richtungen wird in §1.5 angegeben. Es erfüllt die lokalen Spektral- und Momentbedingungen, ist aber keine vollständige Realisierung der elf Ω-Stellen. Die tatsächlich stärkeren Filter sind die kubische Differentialbedingung und die Zahl bzw. Vielfachheit gemeinsamer Spektralpaare. Sie führen zu neuen globalen bedingten Ausschlüssen und einer expliziten Dimensionsrestliste.

## 1. Haushalt t=9: lokale Schranken

### 1.1. hergeleitet (Prosa) – (22.3) auch am Basispunkt und eine zusätzliche lineare Bedingung

Zunächst verbessere ich die geometrische Schranke ohne Spektralannahme. Bezeichne I_L={ω:L_ω=L}, U_L=span(u_ω:ω∈I_L), wie C22 §1.1. Bei P≠P* ist die Θ-Zeile auf den Geraden durch P eine feste lineare Funktion von u⊗n (C22 (22.1)). Dasselbe gilt auch am Basispunkt P*. Dazu wähle für eine Gerade durch P* einen zweiten Vektor R und schreibe A=aP*+bR, B=cP*+dR. Dann n=A×B=(ad−bc)P*×R. Für u∈D_L gilt F₂,u|L=ℓG, F′₂,u|L=ℓ′G (C17 (17.5)); wegen ℓ(P*)=ℓ′(P*)=0 folgt F₂,u(P*)=F′₂,u(P*)=0. Die Zusatzspalte der Θ-Zeile ist nach C17 §4.2/C22 §0:

```
2 Θ_extra = ℓ(B)G(A)−ℓ(A)G(B)
          = (ad−bc)ℓ(R)G(P*)
          = (ad−bc) dF₂,u(P*)(R).
```

Für die zweite Zusatzspalte gilt derselbe Ausdruck mit F′₂. Die Richtungsableitung ist auf F₀³/F₀P* wohldefiniert, denn dF₂,u(P*)(P*)=2F₂,u(P*)=0. Der lineare Isomorphismus R mod P* ↦ P*×R identifiziert den Quotienten mit P*^⊥. Beide Zusatzspalten sind somit auch hier feste lineare Funktionale auf u⊗n, für alle zulässigen u. Folglich gilt für jeden affinen Y-Punkt, einschließlich P*, und jeden Unterraum E⊆E_P:

```
Σ_{L∋P} dim(U_L∩E) ≤ 2 dim E.                   (23.1)
```

Die Unabhängigkeit der Θ-Zeilen erlaubt wie in C22 (22.3) lineare Kombinationen innerhalb einer Geradengruppe; die Einschränkung auf U_L∩E ist legitim. Am P* ist zusätzlich die Anzahl sämtlicher Ω-Stellen auf Geraden durch P* höchstens 2(3−rk[F₂(P*),F′₂(P*)]), weil alle ihre u die beiden Quadrikwerte annullieren. Insbesondere höchstens sechs, statt der alten acht. Für E=E_P gilt diese Rechnung auch wenn H_P≠W_P.

Nun sei P=(1,p₁,p₂) beliebig und n=(−p₁ n₁−p₂ n₂,n₁,n₂) eine Geradennormale durch P. Aus κ_u|L=0 folgt durch Ableitung in der Tangentenrichtung (0,n₂,−n₁):

```
 u(κ(P))=0,
 n₂ u(∂₁κ(P))−n₁ u(∂₂κ(P))=0.                   (23.2)
```

Die erste Gleichung gilt für alle u∈E_P schon aus der globalen Kubikrelation. Die zweite ist ein einziges lineares Funktional auf E⊗P^⊥. In einer Basis e₁*,…,e_r* von E, r=dim E, ist seine Zeile in der Koordinatenanordnung (u₁n₁,…,u_r n₁,u₁n₂,…,u_r n₂) ausdrücklich

```
[ −e₁*(∂₂κ(P)) … −e_r*(∂₂κ(P)) |
    e₁*(∂₁κ(P)) …  e_r*(∂₁κ(P)) ].
```

Setze δ_P(E)=1, wenn diese Zeile nichtnull ist, sonst 0. Zusammen mit der in (23.1) hergeleiteten Injektivität der Θ-Zeilen ergibt dies

```
Σ_{L∋P} dim(U_L∩E) ≤ 2r−δ_P(E).                 (23.3)
```

Das gilt auch für E als Unterraum eines gemeinsamen Eigenraums im nächsten Abschnitt. An P* ist δ_P(E_P)=0, denn dκ(P*)=dℓ′·F₂(P*)−dℓ·F′₂(P*). Das ist kein Verlust der neuen Erweiterung (23.1), sondern eine Eigenschaft des Basispunkts.

Insbesondere: bei d=e=2 sind höchstens drei ausgerichtete Zeilen möglich, wenn δ_P(E_P)=1; vier verlangen δ_P(E_P)=0. Bei d=e=3 sind es fünf bzw. sechs. Bei κ(P)≠0 und d=2 ist E_P=ann κ(P); damit liegen sogar alle u von Geraden durch P in E_P, auch die nicht ausgerichteten. Vier H-aktive Zeilen verlangen dort also ebenfalls δ=0, das heißt beide ersten Ableitungen von κ sind proportional zu κ(P). Bei κ(P)=0 und e=2 muss man für nicht ausgerichtete Zeilen den größeren Raum H* verwenden: (23.3) gilt nicht ohne u∈E für die Schranke drei/vier. Bei e=3 ist jeder u in E_P. Diese Unterscheidung ist wesentlich.

Fundstellen der Ausgangsidentitäten: C17 (17.5), §4.2; C22 (22.1)–(22.3), §0; C17 §3.3. (23.1) am P* und (23.3) sind neue Rechnungen.

### 1.2. hergeleitet (Prosa) – Lokaler Rohraum Q_P und gemeinsame Eigenräume

Verwende die Basismatrix G_P und die Diagonalen D_A,D_B aus C22 (22.9),(22.10). Zur Erinnerung: die 2d×2d-Matrix [D_A G_P,D_B G_P] ist invertierbar. Der Kernraum der Vektorquadriken

```
Q_P=ker [D_B²G_P, −D_AD_BG_P, D_A²G_P]
```

hat Dimension d: die lineare Auswertungsmatrix [−D_BG_P,D_AG_P] an den 2d Punkten [−B₀,j:A₀,j] ist invertierbar. Multiplikation der linearen Vektorformen mit einer gemeinsamen Linearform, die an keiner der endlich vielen Stellen verschwindet, liefert Rang 2d für die quadratische Matrix. Eine konstante Körpererweiterung ändert den Rang nicht. Ist eine Vektorquadrik aus Q_P bei (1,z) null, teilt v−zs jede Komponente. Nach Division bleiben die linearen Nullbedingungen erhalten, da A₀,j+zB₀,j≠0. Die lineare Matrix erzwingt null. Damit ist die Auswertung Q_P⊗F→F^d bei (1,z) ein Isomorphismus. Dies wiederholt die wesentliche Rechnung aus C22 §1.4.

Schreibe X_H(s,v)=C₀,H s²+C₁,H sv+C₂,H v² (d×3). In den Koordinaten des rohen G_P sind die drei Matrizen auf H bei (1,z):

```
              X_H(z) = C₀,H+zC₁,H+z²C₂,H
              T X_H(z) = C₁,H+2zC₂,H
              S₀ X_H(z) = −C₂,H.                  (23.4)
```

Hier sind T,S₀ in der Basis D_z^{-1}G_P dargestellt. Denn T(j_Y)=−κ(j)_Y, S₀(j_Y)=(b₀π(j))_Y (C16 §2.1). Für den rohen J-Lift D_z(q−zp_β) ist die z-Ableitung B₀(q−zp_β)−D_z p_β=−D_z κ; der höchste Koeffizient ist −B₀p_β. Das liefert (23.4) einschließlich der Mischkoeffizienten; keine Ableitung einer bloßen Nullgleichung in positiver Charakteristik.

Für eine lokale Rohzeile m=m⁰_{ω,P} ist punktweise Ausrichtung auf u=u_ω genau die Rang-eins-Bedingung

```
[ m C₀,H ]       [ a ]
[ m C₁,H ]   =   [ b ] u ,   m X_H(s,v)=f(s,v) u,
[ m C₂,H ]       [ c ]       f=a s²+b sv+c v².       (23.5)
```

Dies folgt durch die invertierbare Dreieckstransformation in (23.4). Bei m H-aktiv ist f≠0. Wenn e=d, ist X_H(1,z):H→F^d surjektiv; aus (23.4),(23.5) folgt

```
mT=t_f m,  mS₀=s_f m,
t_f=(b+2cz)/(a+bz+cz²),  s_f=−c/(a+bz+cz²).      (23.6)
```

T invertierbar erzwingt t_f≠0 im Funktionenkörper. Der gemeinsame Linkseigenraum ist nicht notwendig eindimensional. Genau diese Möglichkeit fehlt im eindimensionalen Antigravity-Zählargument.

Die direkte Summe W_P⊕βW_P gibt die Matrix der β-Multiplikation

```
B_P = [ 0   S₀ ]
      [ I    T ] .
```

Für r unabhängige gemeinsame Linkseigenvektoren mit Paar (t_f,s_f) liefert die Zeilenabbildung (w,v)↦(M w,M v), rk M=r, einen Quotienten mit Matrix

```
[ 0    s_f I_r ]
[ I_r  t_f I_r ].
```

Da B_P ähnlich einer Diagonalmatrix mit den 2d Werten β_j ist, ist auch jeder Quotient diagonalisierbar. Der 2×2-Faktor ist nicht skalar (unterer linker Eintrag 1). Folglich besitzt X²−t_f X−s_f zwei verschiedene Wurzeln β_i,β_j unter den β-Werten der Faser, jeweils mit Vielfachheit mindestens r in B_P. Verschiedene Spektralpaare haben unabhängige gemeinsame Linkseigenräume: eine generische Kombination T+ξ S₀ trennt die endlich vielen verschiedenen Paare und ihre Eigenräume. Für jedes rohe Steigungspaar α=[A₀:B₀] ist daher die Summe der Dimensionen der Eigenräume, deren Spektralpaare α enthalten, höchstens die Vielfachheit von α unter den 2d rohen Zeilen. Die Steigungen sind genau die Gleichheitsklassen der rationalen β-Werte, weil B₀/(A₀+zB₀) als rationale Funktion die projektive Klasse bestimmt.

Auch der Zusammenhang mit (23.5) ist exakt: f ist bis Skalar das Produkt der beiden rohen Linearformen D_i(s,v)D_j(s,v), D_i=A₀,i s+B₀,i v. Denn g=D_iD_j hat g′(1,z)/g(1,z)=β_i+β_j=t_f und seinen v²-Koeffizienten geteilt durch g(1,z) gleich β_iβ_j=−s_f. Falls dieser Koeffizient nichtnull ist, folgt aus der zweiten Gleichung unmittelbar f∼g. Falls er null ist, sind f und g linear in z; g ist nicht konstant, weil die beiden rohen Steigungen verschieden sind. Die erste Gleichung liefert dann durch Koeffizientenvergleich f∼g. Keine Konstanzbehauptung aus Ableitung allein. Insbesondere sind verschiedene ungeordnete rohe Steigungspaare genau verschiedene mögliche gemeinsame Spektralpaare.

Fundstellen: C22 (22.9)–(22.12), §2.2; C16 (16.5), §2.1; C17 (17.4); C18 (18.10). Die Rang-eins-Form, die Vielfachheitsschranke und die Identifikation des Binärpolynoms sind hier ausgeführt.

### 1.3. hergeleitet (Prosa) – Zeilenzahl und Klassenkapazität sind verschiedene Größen

Für e=d ordne die ausgerichteten H-aktiven Zeilen auf P nach ihren gemeinsamen Spektralpaaren. Sei R_j der Raum der zugehörigen lokalen Linkseigenvektoren, r_j=dim R_j; E_j sei sein Bild in H* unter X_H(1,z). Diese Räume E_j sind unabhängig und dim E_j=r_j, Σ r_j≤d. Wegen (23.5) sind sie in der konstanten H-Basis als Spannen der u-Richtungen konstant (es genügt für die Schranken auch, über F zu arbeiten).

Die lokale Zahl der Zeilen der Gruppe j ist höchstens 2r_j−δ_P(E_j), nach (23.3). Für die Zahl k_j verschiedener projektiver H-Klassen gilt die schärfere Unterscheidung

```
r_j=1: k_j≤1, aber bis zu zwei Zeilen;
r_j≥2: k_j≤2r_j−δ_P(E_j).                        (23.7)
```

Für r_j=1 können unterschiedliche Zeilen auf unterschiedlichen Geraden liegen und trotzdem dieselbe H-Klasse besitzen. Diese beiden Zeilen zählen in der späteren Klassen-Doppelzählung nur einmal am Punkt. Für r_j≥2 kann es mehrere nichtproportionale Linkseigenvektoren desselben Spektralpaars geben. Die lokal zulässigen Maxima sind somit:

| d=e | Aufteilung der Dimensionen der belegten Eigenräume (volle Belegung) | verschiedene Klassen höchstens | ausgerichtete Zeilen höchstens |
|---:|---|---:|---:|
|1|1|1|2−δ₁|
|2|1+1|2|4−δ₁−δ₂|
|2|2|4−δ₁|4−δ₁|
|3|1+1+1|3|6−Σδ_j|
|3|2+1|5−δ₂dim|6−δ₂dim−δ₁dim|
|3|3|6−δ₁|6−δ₁|

Bei Teilbelegung lässt man die unbelegten Dimensionen weg. Zusätzlich gilt immer die globale Schranke (23.3) für E_P, auch wenn man nur eine Teilmenge dieser Zeilen zählt. So verlangt d=2 mit vier *verschiedenen Klassen* zwingend einen gemeinsamen Eigenraum der Dimension zwei und δ=0; bei d=2 und vier Zeilen, aber nur zwei Klassen, können auch zwei einfache Paare vorkommen. Für r=2 muss es zwei rohe Steigungen mit jeweils mindestens zweifacher Vielfachheit geben. Da |Y_P|=4, sind diese Vielfachheiten dann genau (2,2). Für r=3,d=3 sind sie genau (3,3). Für d=3, Aufteilung 2+1, muss die 6er-Liste mindestens die zwei doppelt belegten Steigungen des mehrfachen Paars enthalten; die übrigen zwei Zeilen liefern das einfache Paar, mit eventueller Wiederverwendung einer Steigung. Die Vielfachheitsschranke aus §1.2 entscheidet die konkreten Listen.

Wenn sämtliche aktiven Ω-Zeilen auf einem H-erzeugten Block vollständig ausgerichtet sind, spannen sie W_P* wegen Γ|W_P injektiv auf (C17 §3.3). Dann sind Σr_j=d, T,S₀ auf diesem Block simultan diagonalisierbar, und die Vielfachheitsbedingungen für alle Steigungen sind exakt Gleichheiten, weil die entsprechenden Quotientendimensionen zusammen 2d ergeben. Diese Aussage über eine gemeinsame Eigenbasis wird nicht für einen nur teilweise ausgerichteten Block verwendet. Bei e<d am P* ist aus (23.5) lediglich die Rang-eins-Bedingung auf H_P gesichert, nicht die Eigenvektorbeziehung auf ganz W_P. Dort bleiben (23.1),(23.3) und die späteren Klassenkapazitäten gültig.

Ein Block mit genau drei aktiven Punkten je Zeile erfüllt zusätzlich (17.4): Das Paar am jeweiligen Punkt sind die beiden rohen Steigungen, die den beiden *anderen* Punkten dieser Ω-Geraden zugeordnet sind. Der Beweis über (23.5) ist unmittelbar: Die drei quadratischen Lagrangeformen bilden auf L_ω eine Basis; der Koeffizientenvergleich isoliert m X_H=f_{L,P}(sA+vB)u. Die beiden Linearfaktoren von f_{L,P}|L sind die Nullformen der anderen beiden Punkte. Deren Werte auf A,B liefern genau die zwei Faktoren von f. Damit muss eine mehrdimensionale gemeinsame Eigenwertgruppe auf sämtlichen ihr zugeordneten Dreipunktgeraden dasselbe ungeordnete Paar dieser rohen Steigungen benutzen. Daraus allein folgt nicht Gleichheit der Geraden: A,B sind für verschiedene Ω-Stellen unterschiedliche Rohbasen.

Fundstellen: C17 (17.4), §3.3; C22 (22.4),(22.12); C18 (18.10); (23.3)–(23.6).

### 1.4. hergeleitet (Prosa) – Weiterer lokaler Rangfilter aus ρ (t=9)

Dieser Filter betrifft die tatsächlichen Zeilen und nicht nur Klassen. Im vollständig guten Haushalt ist R_i|_{W⁰_P,ω}=θ_{ωP}m⁰_{ωP} bzw. η_{ωP}m⁰_{ωP} mit P=θ B−η A, B₀θ−A₀η=1 (C17 (17.8), C22 §2.2). Bei t=9 liegen im R₀ und im R₁ in V (C17 §5.2). Ist ein H-erzeugter Block ganz ausgerichtet, kann man wegen der direkten Eigenraumzerlegung der dualen Räume auf den zu einer Spektralgruppe j dualen Teilraum von W_P einschränken. Dessen Bild ist auf der zugehörigen Zeilenmenge I_j getragen. Für die Matrix M_j der Zeilen in diesem Teilraum, rk M_j=r_j, gilt daher

```
im [diag(θ) M_j, diag(η) M_j] ⊆ V ∩ F^{I_j}.      (23.8)
```

Ist der Zeilenrang gleich |I_j|, enthält V den gesamten Koordinatenraum F^{I_j}. Alle so entstehenden Koordinatenvektoren liefern nach C16 (16.8) unabhängige Kernparameter q=e_ω. Die Vereinigung solcher I_j hat bei t=9 höchstens fünf Elemente. Für r_j=1, |I_j|=2 bedeutet der volle Rang θ₁η₂−θ₂η₁≠0 (beide m-Zeilen nichtnull). Für r_j=2, |I_j|=4 ist die Testmatrix explizit

```
[ θ₁ a₁  θ₁ b₁  η₁ a₁  η₁ b₁ ]
[ θ₂ a₂  θ₂ b₂  η₂ a₂  η₂ b₂ ]
[ θ₃ a₃  θ₃ b₃  η₃ a₃  η₃ b₃ ]
[ θ₄ a₄  θ₄ b₄  η₄ a₄  η₄ b₄ ] .
```

Mit [ij]=a_i b_j−a_j b_i ist ihre Determinante

```
[12][34](θ₁θ₂η₃η₄+θ₃θ₄η₁η₂)
−[13][24](θ₁θ₃η₂η₄+θ₂θ₄η₁η₃)
+[14][23](θ₁θ₄η₂η₃+θ₂θ₃η₁η₄).
```

Ein voller Viererblock verbraucht bei Nichtnullheit also vier der fünf möglichen Koordinatenstellen; mehrere solche Blöcke müssen stark überlappen oder die Determinante muss null sein. Das ist eine Ausweitung des dünnen Filters von C17 §3.3 auf einzelne Spektralgruppen. Sie gilt nur wenn der Teilraum tatsächlich keine anderen (nicht ausgerichteten) Zeilen trägt; bei Teilbelegung ist das gesondert sicherzustellen. Die Determinante ist nicht allgemein nichtnull: Im Beispiel §1.5 sind θ=0,η=−1 für alle vier Zeilen am Zentralpunkt, und der Rang ist zwei. Keine Unterstellung generischer unabhängiger Rohbasen.

Fundstellen: C17 (17.8), §5.2; C22 §2.2; C16 (16.8).

### 1.5. hergeleitet (Prosa) – Exaktes lokales Viererbeispiel (und Sechserbeispiel)

Das folgende Beispiel beantwortet die Leitfrage im Sinn der lokalen Gleichungen. Es ist über Q konstruiert, daher ein Beispiel in Charakteristik ≠2; es beansprucht nicht, ein vollständiger Haushalt oder eine Brent-Zerlegung zu sein. P=(1,0,0), d_P=2. Wähle

```
G = [ I₂ ] , D_A=I₄, D_B=diag(1,1,2,2).
    [ I₂ ]
[D_A G,D_B G] = [ I₂ I₂ ; I₂ 2I₂ ], det=1.
[D_B²G,−D_AD_BG,D_A²G] =
[1 0 −1  0  1 0]
[0 1  0 −1  0 1]
[4 0 −2  0  1 0]
[0 4  0 −2  0 1].
```

Die letzte Matrix hat Rang 4. Ihr Kern ist die zweidimensionale Gruppe f₀(s,v)·F₀² mit f₀=(s+v)(s+2v). Setze X_H=f₀ [1 0 0;0 1 0] und X(e*)=0. Dann

```
T_P = (3+4z)/((1+z)(1+2z)) I₂,
S₀,P= −2/((1+z)(1+2z)) I₂.
```

Dies ist genau das mehrfache Spektralpaar (1/(1+z),2/(1+2z)), T_P invertierbar am generischen z. Vier verschiedene Ω-Geraden seien für r=1,2,3,4 gegeben durch

```
A=(1,0,0), B_r=(0,1,r), L_r: X₂=r X₁,
n_r=(0,−r,1), u_r=(r²,−1,0), m⁰_{r,P}=(r²,−1).
```

Alle vier H-Richtungen sind verschieden, m⁰ X_H=f₀u_r. Die vier Θ-Zeilen haben schon im Koszul-Teil Rang vier: Wähle die Spalten −u₂n₂,u₂n₁,u₁n₂,−u₁n₁. Die Zwischenmatrix ist

```
[1 1  1  1]
[1 2  4  8]
[1 3  9 27]
[1 4 16 64],   det=12.
```

Eine passende H-wertige Kubik und Ergänzungsquadriken (nur lokale Daten, Lage 1a) sind

```
ℓ=X₀, ℓ′=X₁,
F₂=(0,0,X₁²), F′₂=(−X₁²,−X₂²,−X₀²),
κ=(X₀X₁², X₀X₂², X₁³+X₀³).
```

Koeffizientenrang drei, gcd=1, P*=(0,0,1) im Unendlichen, κ(P)=(0,0,1), beide ersten Ableitungen auf E_P=span(e₁*,e₂*) null. Auf L_r verschwinden F₂,u_r und F′₂,u_r identisch; daher erfüllt G_ω=0 (17.5), q*=p*=0 an diesen vier Stellen. Die lokale Kubikbedingung hält.

Man kann auf jeder der vier Geraden die gesamten drei Momentzeilen erfüllen, nicht nur den Zentralblock: Wähle zwei weitere Y-Punkte P_{r,1}=(1,−1,−r), P_{r,2}=(1,−1/2,−r/2). Die drei binären Lagrangequadriken bei v/s=0,−1,−1/2 sind

```
f₀=(s+v)(s+2v), f₁=v(s+2v), f₂=−4v(s+v).
```

Ihre 3×3-Wertematrix ist I₃. An P_{r,1} wähle d=1, G=(1,1)^t, die zwei rohen Linearformen v und s+2v; an P_{r,2} die Formen v und s+v. Die jeweilige Paarmatrix ist [0 1;1 2] bzw. [0 1;1 1], Determinante −1. Q_P ist eindimensional; wähle X_H=f₁u_r bzw. f₂u_r (in Basis G), X(e*)=0 und lokale Graphzeile m=1. Alle nicht bezeichneten Zeilen sind auf diesen Punkten null. Die drei Graphkoeffizienten ergeben für jede homogene Quadrik f und jeden h∈H:

```
Σ_{j=0}² f(P_{r,j}) f_j(s,v) u_r(h)
       = f(sA+vB_r) u_r(h),                       (23.9)
```

P_{r,0}=P. Explizit sind die sechs Auswertungen von X_i X_j auf den drei Punkten auf einer Geraden (Zeilen: Punkte, Spalten X₀²,X₀X₁,X₀X₂,X₁²,X₁X₂,X₂²)

```
[1  0    0    0    0      0   ]
[1 −1   −r    1    r      r²  ]
[1 −1/2 −r/2  1/4  r/4    r²/4].
```

Multiplikation mit (f₀,f₁,f₂) liefert genau (s²,sv,rsv,v²,rv²,r²v²). Also gelten (22.4),(22.12) für HP₁-Spalten und sämtliche Koeffizienten; j*-Spalten null erfüllen die entsprechenden lokalen Gleichungen. FE: generisch ist a(ω)=(1,z,rz) keiner dieser konstanten Y-Punkte, und die vier a(ω) sind verschieden. Die zwei anderen Punkte einer Zeile liefern am Zentralpunkt gerade die beiden vorgeschriebenen Steigungen; (17.4) folgt auch durch direkte Einsetzung. Die lokale Graphmatrix am Zentralblock hat Rang zwei. Die Einspeisung ist nicht auf zwei Klassen beschränkt. Dieses Modell zeigt insbesondere, dass vier verschiedene ausgerichtete Zeilen auf vier verschiedenen Geraden mit d=2 aus den lokalen Block-, Moment-, Polaritäts- und Spektralbedingungen **nicht** ausgeschlossen werden können.

Analog ist bei d=3 der Wert sechs ausgerichtete Zeilen lokal erreichbar: G=[I₃;I₃], D_A=I₆, D_B=diag(1,1,1,2,2,2), X_H=f₀ I₃; die Paarmatrix hat Determinante 1, die quadratische Matrix Rang 6, dim Q_P=3. Wähle r=1,…,6, L_r=X₂−rX₁, u_r=e_i* für r=2i−1,2i (i=1,2,3). Die sechs Koszul-Zeilen haben den Minor diag([−1 1;−2 1],[−3 1;−4 1],[−5 1;−6 1]) mit Determinante 1. Wähle

```
κ=(X₀ L₁L₂, (X₀+X₁)L₃L₄, X₁ L₅L₆),
F₂=(0,L₃L₄,L₅L₆), F′₂=(−L₁L₂,−L₃L₄,0).
```

Dann ℓ=X₀, ℓ′=X₁, κ=ℓ′F₂−ℓF′₂, gcd=1, Rang drei; κ(P)=0 und dκ(P)=0. (17.5) gilt auf den sechs bezeichneten Geraden mit G_ω=0. Die anderen Punkte, Rohfaserformen und (23.9) sind dieselben wie oben für r=1,…,6. Das ergibt sechs ausgerichtete Zeilen, allerdings nur drei verschiedene Klassen. Es ist kein Beispiel für sechs verschiedene Klassen. Beide Konstruktionen sind auf die genannten Zeilen und ihre Punkte beschränkt. Insbesondere werden die restlichen Θ-Zeilen, die globalen Ränge t, C_J, HP₂ und HP₃ und das volle Paarabbildungssystem nicht als erfüllt behauptet.

Die Zwischenmatrizen, Determinanten, Ränge, Lagrangewerte und alle sechs Polynomkoeffizienten von (23.9) für r=1,…,4 wurden mit exakter rationaler SymPy-Arithmetik im aktuellen Lauf berechnet. Ergebnisse: det Paarmatrix=1, rk quadratische Matrix=4, dim Q=2, Lagrange-Wertematrix I₃, Θ-Minor=12; für d=3 det=1, rk=6, Θ-Minor=1. Die Rechnungen sind auch in den obigen Matrizen direkt nachvollziehbar. Kein Feldstichprobenlauf und kein vollständiges Brent-Modell.

## 2. Übertragung der bedingten Ausschlüsse auf die Faserverteilungen

### 2.1. hergeleitet (Prosa) – Schärfere Klassen-Doppelzählung, für beide Kubikränge

Sei eine gute Zeile vollständig ausgerichtet. Sie besitzt mindestens drei H-aktive Punkte. Hier genügt sogar die erste Momentzeile: Für h mit h_ω≠0 wären bei höchstens zwei H-aktiven Punkten die auf L_ω verschwindenden Testfaktoren t_L−τ_P multipliziert zu einer Quadrik, deren Wert bei a(ω) nichtnull ist (FE, τ_P≠0). Dies widerspräche der ersten Zeile von (22.4). Es ist deshalb auch am Ausnahmeblock P* nicht nötig, eine Nichtnullheit von mT aus der von m|H_P abzuleiten.

Für rk_H κ=3 trägt eine Klasse [u] höchstens drei Ω-Zeilen auf verschiedenen Geraden, weil κ_u eine nichtnullige Kubik mit diesen linearen Faktoren ist und zwei proportionale u auf derselben Geraden abhängige Θ-Zeilen gäben (C22 §1.3, C17 §4.2). Für rk_H κ=2 bleibt genau eine Klasse [u] mit κ_u=0. Auch für diese gilt die Schranke drei, nicht fünf: Aus ℓ′F₂,u=ℓF′₂,u folgt im Polynomring wegen gcd(ℓ,ℓ′)=1

```
F₂,u=ℓG_u, F′₂,u=ℓ′G_u mit einer globalen Linearform G_u.
```

Somit ist G_ω die Einschränkung derselben globalen Form auf jede der Geraden dieser Klasse (mindestens eine von ℓ,ℓ′ ist auf jeder Gerade nicht identisch null). Die beiden Zusatzspalten der Θ-Zeilen sind dann feste lineare Funktionale von n, für festes u, siehe C17 §4.2. Der ganze Θ-Zeilenraum dieser Klasse ist das lineare Bild eines höchstens dreidimensionalen Normalenraums. Also höchstens drei Zeilen, auch für die Nullklasse. Dies ist eine neue Verbesserung gegenüber dem Zusatz in C22 §1.3.

Zähle nun die vollständig ausgerichteten guten Zeilen nach Klassen: a Klassen mit einer Zeile, b mit zwei, c mit drei; G=a+2b+3c bezeichnet ihre Gesamtzahl. (G hier eine Anzahl, nicht die Basismatrix.) Ihre jeweiligen H-aktiven Punktvereinigungen haben mindestens 3,5,6 Punkte, da je zwei verschiedene Geraden höchstens einen Punkt teilen. Sei k_P die Zahl der verschiedenen Klassen, die am Punkt P H-aktiv sind. Dann gilt

```
Σ k_P ≥ 3a+5b+6c = 2G+a+b.                      (23.10)
```

Für G=11 ist die untere Schranke mindestens 23 (nicht bloß 22), für G=10 mindestens 21. Der Klassenpunkt wird über mehrere Zeilen derselben Klasse nur einmal gezählt. An H-erzeugten Blöcken mit nur einfachen gemeinsamen Spektralräumen (r_j=1) gilt nach (23.7) k_P≤d_P, unabhängig davon ob d_P=1,2 oder3. Der nicht H-erzeugte Ausnahmeblock P* kann einen Überschuss liefern, siehe unten. Daher fallen für 1a (und für 1b ohne nicht H-erzeugten Ausnahmeblock) beide Kubikränge bei vollständiger Ausrichtung und einfachen gemeinsamen Spektralräumen auf allen Blöcken: 23>19. Dies ist der direkte Ersatz für C22 Ausschluss A/Zusatz bei beliebiger Dimension. Schon lauter d_P=1 fällt auch in 1b mit H-aktivem P*, weil dort k_P≤1. Die Verbesserung des Nullklassenrangs und die Erweiterung von (23.1) auf P* beseitigen dabei die alte Ausnahmeklausel des Rang-zwei-Zusatzes.

Bei einem nicht H-erzeugten P* gilt e_P=d_P−1. k_P≤2e_P, bei e_P=1 sogar k_P≤1. Gegenüber d_P ist der höchstmögliche positive Überschuss dort d_P−2≤2 (d=2 liefert keinen, d=3 höchstens eins, d=4 höchstens zwei). Somit fällt bei G=11 auch 1b mit einem solchen Ausnahmeblock und sonst einfachen Spektralräumen, weil selbst 21<23. Bei G=10 kann ohne weitere Bedingungen ein 4er-Ausnahmeblock bis zu zwei Überschussklassen liefern; §2.3 verschärft dies.

Fundstellen: C22 (22.4), §1.3, C17 (17.5), §4.2, FE; (23.1),(23.7). Die Nullklassenrechnung und (23.10) sind neu.

### 2.2. hergeleitet (Prosa) – Teilerfreie Rang-zwei-Alternative (C22 Ausschluss B)

Bezeichne hier als B₀-Zeile eine gute, nicht vollständig ausgerichtete Zeile, deren binäre κ-Restriktion Koeffizientenrang zwei und binären gcd-Grad null besitzt. B₀ ist in diesem Absatz eine Typbezeichnung, keine Rohzeile. C22 (22.7),(22.8) liefern ≥7 verschiedene schlechte Punkte für mindestens eines der drei Graphfunktionale und dim W_L≥9. Weil die binären Kubiken keinen gemeinsamen Faktor haben, hat κ(P) an keinem projektiven Punkt von L den Wert null. Also P*∉L und d_P≤2 an jedem Y-Punkt der Geraden. Mit (22.5) folgt sogar

```
Σ_{P∈L} d_P=9,
(N₁(L),N₂(L))∈{(9,0),(7,1),(5,2)}.               (23.11)
```

Jede solche Gerade trägt nur eine Ω-Zeile (dim D_L≤1 aus C17 §4.2). Drei verschiedene solche Geraden benötigen Fasergewicht mindestens 3·9−3·2=21>19 (die Gewichte der paarweisen Schnitte sind höchstens zwei; Mehrfachschnitt macht die Untergrenze nur schwächer). Also gibt es höchstens zwei B₀-Zeilen, unabhängig von den Typen der übrigen Zeilen.

Nehme nun die Voraussetzung von C22 Ausschluss B an, nämlich *jede* nicht vollständig ausgerichtete Zeile ist eine B₀-Zeile. Bei genau zwei B₀-Zeilen besitzt ihre Vereinigung Fasergewicht ≥18−2=16; außerhalb bleiben höchstens drei Dimensionen. Die übrigen neun vollständig ausgerichteten Zeilen haben jeweils eine von den beiden B₀-Geraden verschiedene Gerade und mindestens drei H-aktive Punkte. Sie brauchen daher jeweils mindestens einen H-aktiven Punkt außerhalb der Vereinigung. Auf diesen Punkten ist die Zahl ausgerichteter Zeilen durch (23.1) höchstens 2e_P≤2d_P, einschließlich P*. Insgesamt höchstens 6 statt 9. Widerspruch. In dieser Alternative bleiben somit nur

```
B=0: alle elf ausgerichtet (G=11),
B=1: eine B₀-Zeile, zehn ausgerichtet (G=10).     (23.12)
```

Dies gilt für beide Kubikränge und beliebige d_P. Bei einfachen Spektralräumen und e=d auf allen Blöcken folgt auch bei B=1 der Widerspruch 21>19 aus (23.10); bei 1b mit e<d am P* reicht die folgende Verschärfung aus. Bei anderen nicht ausgerichteten Zeilentypen (binärer gcd-Grad 1 oder 2, Restriktionsrang 1 oder 0) ist die Voraussetzung dieser Folgerung nicht gegeben. Die Einzelbedingungen C22 (22.7),(22.8) bleiben gültig; insbesondere darf man dort nicht neun Gewichtseinheiten pro Gerade ansetzen.

### 2.3. hergeleitet (Prosa) – Flatness-Filter und exakte Ganzzahl-Restliste für (23.12)

Zur Verschärfung der maximalen Klassenkapazität unterscheide δ_P(E_P)=0 (im Folgenden flach) und δ_P(E_P)=1. Dies ist lediglich eine Abkürzung für das explizite Differentialfunktional (23.3), keine Behauptung über eine geometrische Singularität aller drei κ-Komponenten.

Bei einer flachen Faser gilt für jede dort auftretende Klasse u: κ_u(P)=0 und beide affinen ersten Ableitungen von κ_u an P verschwinden. Hat die Klasse drei vollständig ausgerichtete Zeilen und ist κ_u≠0, dann ist κ_u ein Produkt ihrer drei verschiedenen Geraden. Deshalb gehen mindestens zwei dieser Geraden durch P. Ihre beiden tatsächlichen Ω-Zeilen haben u∈E_P, auch wenn eine der beiden auf P nicht aktiv ist. Beide kosten je eine Dimension in der Summe (23.1). Das gilt für alle solchen Klassen gleichzeitig, weil innerhalb derselben Geradengruppe die tatsächlichen u-Zeilen unabhängig sind (C17 §4.2). Eine Nullklasse bei rk_H κ=2 ist von diesem Doppelverbrauch ausgenommen.

Setze S=a+b (die Anzahl der Klassen mit weniger als drei Zeilen). Für rk_H κ=3 setze q=S; für rk_H κ=2 setze q=S+1, falls c>0 und die Nullklasse unter den Dreierklassen sein könnte, andernfalls q=S. Diese optimistische Wahl q=S+1 bei c>0 liefert eine sichere obere Schranke, auch wenn die Nullklasse nicht wirklich dort liegt. Für einen flachen Punkt mit e=e_P gilt folglich

```
2 k_{P,3,nonzero}+k_{P,other} ≤ 2e,
k_{P,other}≤q,
k_P ≤ min(a+b+c, e+floor(min(q,2e)/2)).            (23.13)
```

Für nicht flache Punkte gilt k_P≤min(a+b+c,2e−1) aus (23.3); zusätzlich gilt immer die stärkere Spektralgruppenschranke (23.7) an H-erzeugten Blöcken. Insbesondere kann ein flacher d=2-Block mit vier verschiedenen Klassen nur dann vorkommen, wenn keine dieser vier Klassen eine nichtnullige Dreierklasse ist. So fällt z.B. die scheinbar knapp ausreichende Verteilung mit zwei 2er-Blöcken und sonst 1er-Blöcken bei G=11: Sie könnte 23 nur erreichen, wenn genau vier Klassen (3,3,3,2) vorhanden sind und beide 2er-Blöcke vier Klassen tragen; (23.13) verbietet das in beiden Kubikrängen, selbst wenn eine Dreierklasse die Nullklasse ist. Der nicht flache Block trägt höchstens drei Klassen.

Die folgenden reinen Ganzzahlfilter sind eine explizite Restbeschreibung, nicht die Klassifikation realisierbarer Geometrien. Sei N_d die Zahl der d-dimensionalen Fasern. Es gilt N₁+2N₂+3N₃+4N₄=19, N₄=0 in 1a, N₄∈{0,1} in 1b. Ein 4er-Block muss P* sein, e=3 und δ=0. Die optimistischen Klassenkapazitäten (ohne konkrete Eigenraumaufteilung, welche zusätzlich zu testen ist) lauten bei n_c=a+b+c:

```
cap₁=min(1,n_c),
cap_d=min(n_c,max(2d−1,d+floor(min(q,2d)/2))) für d=2,3,
cap₄=min(n_c,3+floor(min(q,6)/2)).                (23.14)
```

Am P* mit d≤3 kann die tatsächliche Kapazität kleiner sein (δ=0, e=d oder d−1); (23.14) ist auch dort eine sichere obere Schranke. Verlange

```
Σ N_d cap_d ≥ 3a+5b+6c,  a+2b+3c=G.              (23.15)
```

Bei G=10 zusätzlich (23.11), also ∃j∈{0,1,2}: N₂≥j, N₁≥9−2j. Aus (23.13) folgt ferner: Wenn bei G=10 alle H-erzeugten Blöcke nur einfache Paare haben, kann auch der 4er-Ausnahmeblock nicht retten. Denn dann muss der Überschuss am P* mindestens 2 sein; bei d=4 bedeutet das k_P≥6. Für G=10 und einen Gesamtüberschuss von höchstens 2 müsste 3a+5b+6c=21 sein, also (a,b,c)=(1,0,3) und insgesamt nur vier Klassen; sechs am P* sind unmöglich. Bei d≤3 ist der Überschuss am nicht H-erzeugten P* kleiner. Damit gilt der Ausschluss unter einfachen Paaren auch für 1b. Hier ist "einfach" auf jeden einzelnen H-erzeugten Block bezogen, keine globale Annahme verschiedener β-Werte zwischen verschiedenen Fasern.

## 3. offen – Verbleibende Dimensionsverteilungen und Typen bei t=9

### 3.1. hergeleitet (Prosa) – Ausgeführte Enumeration der notwendigen Ganzzahlbedingungen

Für (23.12) wurden sämtliche N₄,N₃,N₂ und sämtliche (a,b,c) mit a+2b+3c=G über ganzen Zahlen enumeriert. N₁ ist jeweils 19−4N₄−3N₃−2N₂. In der Tabelle stehen genau die N₂-Werte, die nach **diesem optimistischen Zählfilter** noch zulässig sind. Intervalle sind inklusive; — bedeutet leer. Die Tabelle enthält sowohl die Wahl von q für Rang drei als auch die maximal günstige Wahl für Rang zwei. Bei N₄=0 sind beide Lagen 1a und 1b erfasst; N₄=1 nur 1b. In 1b kann die konkrete Rolle von P* die Liste weiter reduzieren. Es werden keine Kandidaten außerhalb der angegebenen Dimensionen als ausgeschlossene vollständige Tensorverfahren ausgegeben, wenn die Voraussetzung (23.12) nicht gilt.

| N₄ | N₃ | G=11, rk κ=3 | G=11, rk κ=2 | G=10, beide Ränge |
|---:|---:|---|---|---|
|0|0|4–9|3–9|2–7|
|0|1|3–8|2–8|1–5|
|0|2|1–6|1–6|0–4|
|0|3|0–5|0–5|0–2|
|0|4|0–3|0–3|—|
|0|5|0–2|0–2|—|
|0|6|0|0|—|
|1|0|3–7|3–7|2–5|
|1|1|2–6|2–6|1–3|
|1|2|1–4|0–4|0–2|
|1|3|0–3|0–3|—|
|1|4|0–1|0–1|—|
|1|5|0|0|—|

Das ausgeführte Ganzzahlverfahren ist reproduzierbar:

```python
from itertools import product

def cap(d,q,ncls):
    if d == 1: return min(1,ncls)
    if d == 4: return min(ncls,3+min(q,6)//2)
    return min(ncls,max(2*d-1,d+min(q,2*d)//2))

for G,rank in product([11,10],[3,2]):
    for N4 in [0,1]:
        for N3 in range((19-4*N4)//3+1):
            surviving = []
            for N2 in range((19-4*N4-3*N3)//2+1):
                N1 = 19-4*N4-3*N3-2*N2
                if G == 10 and not any(N2>=j and N1>=9-2*j
                                       for j in range(3)):
                    continue
                for a,b,c in product(range(G+1),range(G//2+1),range(G//3+1)):
                    if a+2*b+3*c != G: continue
                    q = a+b+int(rank==2 and c>0)
                    C = sum(N*cap(d,q,a+b+c) for d,N in
                            enumerate([N1,N2,N3,N4],1))
                    if C >= 3*a+5*b+6*c:
                        surviving.append(N2)
                        break
            print(G,rank,N4,N3,surviving)
```

Beispiele der neuen Schranken: Bei nur 1er-/2er-Fasern und G=11 werden für Rang drei mindestens vier 2er-Fasern, für Rang zwei mindestens drei benötigt. Bei G=10 sind es mindestens zwei und höchstens sieben. Diese Maxima sind nur notwendige Budgetwerte; sie verlangen in jedem Fall ausreichend viele tatsächlich mehrdimensionale gemeinsame Eigenräume. Für jede konkrete Verteilung sind (23.7), (23.10), (23.13) und (23.8) gleichzeitig mit den tatsächlichen Klassengrößen einzusetzen. Insbesondere ersetzt ein großer d_P ohne mehrfaches gemeinsames Paar am H-erzeugten Punkt nicht die fehlenden Klassen.

### 3.2. offen – Verbleibende Typen außerhalb der Ganzzahl-Alternative

Die obige Tabelle ist keine vollständige Restliste aller geometrischen Lösungen; sie ist vollständig nur für die dort ausgeschriebenen skalaren Filter unter (23.12). Für allgemeine gute Zeilen bleiben folgende Typen:

- Vollständig ausgerichtete Zeilen: die Spektraltypen 1, 1+1, 2, 1+1+1, 2+1, 3 aus §1.3 bzw. der nicht H-erzeugte P*; ihre tatsächlichen Klassen müssen die lokalen Differentialsysteme und Rangtests erfüllen. Bei genau drei H-aktiven Punkten und keinen weiteren m-aktiven Punkten sind die Spektralpaare genau die beiden anderen Punktparameter (17.4). Die Unverträglichkeit der mehrfachen Paare mit der *gesamten* kubischen Relation bleibt offen.
- Gute nicht ausgerichtete Zeilen mit binärem Restriktionsrang zwei, gcd-Grad 0: höchstens zwei überhaupt, unter der reinen B-Alternative höchstens eine, mit (23.11).
- Gute nicht ausgerichtete Zeilen mit binärem Restriktionsrang zwei, gcd-Grad 1 bzw. 2: mindestens fünf bzw. drei Nichtnullstellen des gemeinsamen Teilers mit nichtnulligem δ in mindestens einer Momentzeile im Sinn von C22 (22.7). Die Gewichtsuntergrenzen aus C22 §1.2 sind 7 bzw. 5. Die schärfere lokale Ausrichtungskapazität betrifft hier nur die tatsächlich auf u ausgerichteten Punkte, nicht alle H-aktiven Punkte.
- Restriktionsrang eins oder null: Die drei Momente kontrollieren bei Rang eins die eine durch die binäre Kubik bestimmte Nullrichtung (C22 §1.2); bei Rang null fehlt dieser Filter. C17 (17.6),(17.7) bleiben bestehen. Diese Fälle sind nicht durch die obige Klassen-Doppelzählung abgeschlossen.

Für die gemischten Typen außerhalb (23.12) gibt es aus der hier ausgeführten Rechnung keine weitere allgemeine vollständige Enumeration der N_d. Die genaue notwendige Dimensionliste bleibt parametrisch N₄∈{0,1}, N₃=0,…,floor((19−4N₄)/3), N₂=0,…,floor((19−4N₄−3N₃)/2), N₁=19−4N₄−3N₃−2N₂, mit N₄ nur in 1b, d≤2 an κ(P)≠0, e=d außer ggf. P*, sowie den tatsächlichen Zeilentypbedingungen oben. Das ist eine Überapproximation, keine Behauptung, alle diese Verteilungen überlebten sämtliche früheren Filter. Die kleinste zusätzliche lokale Aussage für den vollständigen Ausrichtungszweig wäre ein Verbot mehrdimensionaler gemeinsamer Spektralräume in denjenigen Blöcken, die einen Überschuss an Klassen liefern, oder eine globale Schranke Σ(k_P−d_P)≤3 bei G=11 bzw. ≤1 bei G=10. Ein bloßes Verbot von vier Zeilen je 2er-Block ist nach dem lokalen Gegenmodell nicht aus den lokalen Gleichungen allein zu erwarten.

## 4. Die beiden t=8-Haushalte

### 4.1. hergeleitet (Prosa) – Vollständig guter Haushalt

Alle Rechnungen §§1.1–1.3 und §§2–3.1 beruhen auf den guten Graphzeilen, den konstanten Rohblöcken, der Θ-Unabhängigkeit und der Kubik, nicht auf t=9. Damit gelten die neuen bedingten Ausschlüsse und die Ganzzahltabelle unverändert auch für t=8, dim G⁰=19, rkρ=9. Hinzu kommen weiterhin C22 (22.13)–(22.17) mit der konstanten Hyperebene C_J=kerφ. Bei §1.4 gilt nun im(R_i)|kerφ⊆V (C22 (22.14)), nicht im(R_i)⊆V auf ganz W⁰. Falls ein Spektralteilraum in kerφ liegt, gilt (23.8) auf ihm und seine vollen Koordinatenbilder dürfen gemeinsam höchstens zwei Ω-Stellen verbrauchen (dim ker Paarabbildung=2). Insbesondere ein 4er-Support eines solchen Teilraums kann nicht vollen Rang haben. Ohne kerφ-Bedingung ist die alte zusätzliche Quotientendimension zu beachten; kein pauschaler Filter zwei für alle Teilräume. Die Hyperebenen und der gemeinsame Dreipunktträger aus C22 §§2.3–2.4 müssen mit den hier bestimmten Spektralräumen gekoppelt werden.

### 4.2. offen – Nicht vollständig guter Haushalt

Bei t=8,dim G⁰=18,rkρ=8 gilt C22 (17.11): Für schlechte Zeilen ist der Off-Line-Anteil d_ω φ_P/n_ω(P). Die geometrische Schranke (23.1)–(23.3) für auf P tatsächlich inzidente Ω-Zeilen ist charakteristisch unabhängig von V1. Auch die lokale Rang-eins-Form (23.5), sofern auf H tatsächlich vorhanden, und die Spektral-/Vielfachheitsschranke gelten blockweise. Doch die Drei-Punkte-Klassen-Doppelzählung benötigt gute Zeilen. Daher gilt (23.10) nur für die Teilmenge der guten vollständig ausgerichteten Zeilen, nicht notwendigerweise für elf bzw. zehn. Die Tabelle §3.1 wird nicht auf diesen Haushalt übertragen. Der Filter C22 §3.2 auf kerφ_P bleibt in Kraft; (23.8) kann auf einen vollständig gut getragenen, in kerφ liegenden Spektralteilraum angewandt werden, dann mit Koordinatenbudget zwei. Die virtuelle Punktgleichung C22 (22.18) ist eine weitere exakte Bedingung bei drei kollinearen φ-Punkten. Ein Ausschluss dieses Haushalts aus der neuen Faserspektralrechnung ist offen.

## Status und Quellen – offen

Die Rechnungen liefern die Erweiterung der Konkurrenzschranke auf P*, den Differentialfilter, eine genaue Spektral-/Vielfachheitsbedingung und einen Gegenbeleg gegen ein allgemeines lokales Verbot von vier ausgerichteten Zeilen an einem 2er-Block. Es folgt ein Ausschluss beliebiger Faserverteilungen mit einfachen gemeinsamen Eigenräumen unter den Ausrichtungsvoraussetzungen von C22 A/B, eine Beschränkung auf höchstens eine teilerfreie nicht ausgerichtete Zeile in der B-Alternative, und die explizite Ganzzahl-Restliste. Alle drei allgemeinen Haushalte bleiben offen. Insbesondere ist das lokale Gegenmodell keine Realisierung des vollständigen Graph- und Θ-Systems. Keine Aussage R(⟨3,2,10⟩)≥50 aus diesen Rechnungen. Keine Repo-Änderung, kein Rahmenwechsel, kein Lean. Keine vollständige Feldsuche. Die neuen Rechnungen (23.1) am P*, (23.3), (23.5)–(23.8), die Nullklasse und der Doppelverbrauch in (23.13) sind die zentralen Stellen für die unabhängige Gegenlesung.

Quellen (übernommene Stellen jeweils am Anfang der betreffenden Rechnung angegeben; alle am Main-SHA aus §0):

- `chatgpt-22-m10-fall1-haushalte.md`, §0, (22.1)–(22.12), §1.3, §§2.2–2.4, §§3.1–3.3.
- `pruefung-m10-haushalte.md`, Nachrechnung, nicht nachgerechnete Stellen, Hinweise.
- `chatgpt-17-m10-inzidenzen-richtungsabschluss.md`, (17.1)–(17.6), §3.2–3.3, §4.2–4.3, (17.8), §§5.2–5.4 (teilweise über C22).
- `chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, B1–B2, insbesondere (18.10)–(18.13).
- `chatgpt-16-m10-kubische-relation-y-transfer.md`, (16.3),(16.5),(16.8), §2.1 (über C22/C17/C18).
- `antigravity-char2-rang-neun.md`, §§1.1–1.4 (Methodenvergleich über C22 §0.1/§1.3; keine Übernahme der Frobeniusidentität).
