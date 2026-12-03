Außerhalb der Stufen, ungeprüft, kein Status.

# m = 10, Fall 1: drei Graphhaushalte, Inzidenzen und konstantes Suchsystem

## 0. übernommen (Quelle) – Lesestellen und gemeinsamer Rahmen

Main beim Abruf: `bb65a32a4a054a45f7c8ab3e108d557f87bae0ca`. Gelesen wurden C16 (`chatgpt-16-m10-kubische-relation-y-transfer.md`) §§1–4.1, C17 (`chatgpt-17-m10-inzidenzen-richtungsabschluss.md`) §§3–6, C18 (`chatgpt-18-m10-korrektur-fehlerzweige-graph.md`) Teil B, die drei Lesungen `pruefung-m10-y-transfer.md`, `pruefung-m10-inzidenzen.md`, `pruefung-m10-korrektur.md`, ferner C6 (`chatgpt-6-m10.md`) §3 und C17 §2 für die Lagen von j* und den Richtungsabschluss. Antigravity: `antigravity-char2-rang-neun.md`, Teil 1, am Kopf `69963bedf82bbf95ff6b6873f548b61dfdcf7b5b` (PR 431); `pruefung-char2-geradentraeger.md` am Kopf `8a668a4ebdb5e4e9bfa114449d67e12f21167215` (PR 432). Beide PRs waren beim Abruf gemergt. Die numerische Orientierung in Antigravity Teil 2 wird nicht als allgemeines Argument benutzt.

Durchgehend derselbe generische Scherrahmen mit SC, FE, 2≠0, F=F₀(z), wie C17 §0/§4.1. Die Rohzeilen heißen A_i,B_i, D_z=A₀+zB₀, a=(A+zB)/D_z, b=B/D_z; q_z=q−zp_β, π(q_zξ)=p_βξ. Formale Variablen s,t' in homogenen Polynomen sind unabhängig von z; t ohne Strich ist der Ranghaushalt. Alle Produkte von Koordinatenvektoren sind punktweise. Keine Änderung der Normierung oder des Rahmens.

Aus C6 §3, C16 §§2–3.2 und C17 §2/§6 werden die folgenden Daten übernommen:

```
r=49, k=19, dim J=10, dim H=3, s=0,
S=K′, dim K″=30, D=U=0, |Y|=38, |Ω|=11, Z=F^Ω,
J=HP₁⊕Fj*, dim HP₁=9, dim HP₂=18, dim HP₃=29,
K₃(H)=Fκ₀, H_{K′}=J,
W=K′|Y, F^Y=W⊕βW, β=b₀|Y,
β²w=S₀w+βTw, T,S₀ blockdiagonal, T invertierbar (C18 B1).
```

In der konstanten Eingabebasis von C17 §4.1 sind h_l|Ω=D_z u_l, u_ω=(u_1(ω),u_2(ω),u_3(ω))≠0, die beiden Linearformen ℓ,ℓ′ in Λ sowie die beiden H-wertigen Quadriken F₂,F′₂ konstant. Es gilt κ₀=ℓ′F₂−ℓF′₂ (bis Skalar). Die Rohgeraden sind L_ω=⟨A^ω,B^ω⟩, n_ω=A^ω×B^ω. Für jede gilt (C17 (17.5))

```
F_{2,u_ω}|L_ω=ℓ|L_ω·G_ω,
F′_{2,u_ω}|L_ω=ℓ′|L_ω·G_ω,
G_ω(A^ω)=q*, G_ω(B^ω)=−p*.
```

Hier q*,p* die Rohwerte zu j*. Die elf Θ-Zeilen, nach Skalierung, bestehen aus den neun Einträgen u_ω⊗n_ω (bis einheitlicher Vorzeichen-/Spaltenpermutation) und den zwei Einträgen

```
1/2(ℓ(B)G_ω(A)−ℓ(A)G_ω(B)),
1/2(ℓ′(B)G_ω(A)−ℓ′(A)G_ω(B)).
```

Sie sind unabhängig. Die Gruppen I_L gleichgerichteter Ω-Stellen erfüllen |I_L|≤dim D_L≤3, und bei κ₀|L≠0 sogar ≤2 (C17 (17.6)); rk_H κ₀∈{2,3}, grad gcd der Komponenten ≤1, ein möglicher gemeinsamer linearer Faktor liegt nicht in Λ (C17 (17.7)). Die genannten Aussagen von C17 §4 werden hier als Voraussetzungen benutzt; die Lesung `pruefung-m10-inzidenzen.md` hat sie nicht im Einzelnen nachgerechnet.

V=span(q|Ω,p_β|Ω), dim V=t. Die rohe Paarabbildung (f_i)↦(Σ A_i f_i,Σ B_i f_i) ist auf V³ surjektiv, Kernrang 3t−22 (C16 (16.7),(16.8), C17 §4.2). Drei Haushalte:

| t | dim G⁰ | rk ρ | dim ker Paarabbildung | dim C_J |
|---|---:|---:|---:|---:|
|9|19|9|5|19|
|8|19|9|2|18|
|8|18|8|2|18|

G⁰ ist der konstante gute Rohraum, C_J der Rohspann der drei J-Koeffizientenmatrizen (C17 (17.8)–(17.11)). In 1a ist j*∈HP₂, ℓ=X₀ wählbar und P*=V(ℓ,ℓ′) im Unendlichen; in 1b ist j*∉HP₂, ℓ=X₁−α₁X₀, ℓ′=X₂−α₂X₀ wählbar, P*=(1,α₁,α₂) (C6 §3, C16 §4). Die jeweiligen zusätzlichen Bedingungen werden unten beibehalten.

### 0.1. hergeleitet (Prosa) – Präzisierungen vor den neuen Rechnungen

Die Zählung aus Antigravity §§1.1–1.4 lässt sich nicht durch bloßen Austausch von 17 gegen 19 und zehn gegen elf übertragen. Sie benutzt die spezielle quadratische Frobeniusrelation, die eindeutige Ausrichtung auf höchstens eine Gerade und zehn paarweise verschiedene Geraden. Hier gibt es keine quadratische H-Relation, und eine Gerade kann mehrere Ω-Stellen tragen. Auch d_P≤2 gilt nicht allgemein. Dies ist ein Unterschied der Voraussetzungen, kein Einwand gegen die Zählung im dortigen Fall.

Zwei Notations-/Geltungspräzisierungen: Der dünne Kernfilter in C17 §3.3 lautet |I_*|≤3t−22 bei imρ=V, also für t=9 **fünf**, nicht zwei; bei t=8 und rkρ=9 lautet die bisherige Schranke fünf. Die Dimensionszahl fünf bzw. zwei ist die des Urbildraums {v: n_i v∈V für i=0,1,2}, nicht die eines gemeinsamen Nullkerns der Multiplikatoren auf V. C17 §5.2 ist in diesem wörtlichen Sinn zu korrigieren. Die eigentliche Rechnung (16.8) bleibt davon unberührt.

In den für die folgenden neuen Rechnungen benötigten Identitäten finde ich keinen weiteren algebraischen Fehler. Insbesondere ergibt die Skalierung der Graphzeilen mit D_z auf Ω aus (17.1), mit h_l=D_z u_l, exakt M₀+zM₁+z²M₂, M₁+2zM₂, −M₂ aus C18 B2. Die Rank-aussage (18.12) benötigt nur, dass HP₂|Y Kodimension eins in W besitzt und T invertierbar ist; (18.13) zusätzlich C_J=W⁰. Diese beiden Aussagen werden nicht als Rangzahl neun für Γ interpretiert.

## 1. hergeleitet (Prosa) – Haushalt t=9

### 1.1. hergeleitet (Prosa) – Schärfere Konkurrenzschranke aus der Ergänzungsrelation

Fixiere einen projektiven Punkt P≠P*. Wähle eine der beiden Linearformen, nötigenfalls nach konstantem Wechsel der Basis von Λ, mit ℓ(P)≠0. Für u∈F₀³ setze die lineare Form

```
G^P_u(X) = [dF_{2,u}(P)(X) − F_{2,u}(P) ℓ(X)/ℓ(P)] / ℓ(P).
                                                        (22.1)
```

Dabei ist dF(P)(X) die gewöhnliche formale Differentialform der homogenen Quadrik. Für jede Gerade L durch P und u∈D_L gilt F_{2,u}|L=ℓ G, also auf der zweidimensionalen Vektorebene von L:

```
dF_{2,u}(P)(X) = ℓ(P)G(X)+G(P)ℓ(X),
G(P)=F_{2,u}(P)/ℓ(P).
```

Damit stimmt (22.1) auf L mit G überein. Dies benötigt keine globale Teilbarkeit von F₂. Schreibe G^P_u=g₀X₀+g₁X₁+g₂X₂. Die Zusatzspalte der Θ-Zeile lautet dann, mit ℓ=Σ l_iX_i,

```
1/2 Σ_{i<j}(l_j g_i−l_i g_j)(A_i B_j−A_j B_i).
```

Für ℓ′ gilt derselbe Ausdruck mit l′ statt l und derselben Form G^P_u. Beide Einträge sind daher fest lineare Funktionale auf u⊗n, abhängig von P, aber unabhängig von der einzelnen Geraden durch P. Die ganze elfspaltige Zeile ist das Bild von u⊗n unter einer einzigen linearen Abbildung (für festes P).

Da n(P)=0, liegen die Tensoren in F₀³⊗P^⊥, Dimension sechs. Die volle Unabhängigkeit der elf Θ-Zeilen liefert:

```
Σ_{L∋P}|I_L| ≤ 6                 für P≠P*.
Σ_{L∋P}|I_L| ≤ 4                 falls κ₀(P)≠0.        (22.2)
```

Für die zweite Zeile: u_ω(κ₀(P))=0 für jede solche Zeile, weil κ₀,u auf L verschwindet. Die erste Komponente liegt daher in einem zweidimensionalen Unterraum. Am Basispunkt P* wird nur die alte Schranke acht aus C17 §4.2 benutzt. In 1a gibt es keinen affinen Y-Ausnahme-Punkt P*; in 1b kann einer vorkommen.

Noch genauer: E_P⊆H* sei der duale Bildraum der Projektion H→W_P, dim E_P=dim H_P. Für U_L=span(u_ω:ω∈I_L) gilt dim U_L=|I_L|, nach der Gruppenschranke in C17 §4.2. Ein Wechsel innerhalb jeder Gruppe ersetzt die unabhängigen Θ-Zeilen durch beliebige Basen ihres Gruppenraums (Normale n innerhalb der Gruppe fixiert, die nichtnulligen Skalierungen entfernt). Diejenigen Linearkombinationen mit u∈U_L∩E_P sind für verschiedene L weiterhin unabhängig. Aus (22.1) folgt daher:

```
Σ_{L∋P} dim(U_L∩E_P) ≤ 2 dim E_P       (P≠P*).        (22.3)
```

Insbesondere kann eine eindimensionale Faser, deren H-Projektion nichtnull ist, auf höchstens zwei Ω-Zeilen mit proportionaler H-Auswertung ausgerichtet sein, sofern P≠P*. Anders als in Antigravity §1.1 folgt nicht »höchstens eine«. Die Aussage gilt für alle drei Haushalte, nicht nur bei V1.

Fundstellen: C17 §4.1–4.2, (17.5),(17.6); C16 §1. Der Differentialausdruck (22.1) und seine beiden Rangfolgen sind neue Rechnungen.

### 1.2. hergeleitet (Prosa) – Lokaler Ersatz für die Vandermonde-Dichotomie

Es gelten die drei Graphzeilen (C17 (17.1)) und die gute Trägerbedingung auf allen elf Stellen (C17 §5.2). Fixiere eine gute Zeile ω. Schreibe die affinen Punkte der Geraden als P=a+τ_P c, c=(c₁,c₂), τ_P verschieden. Die formale Linearform t_L auf der affinen Ebene wähle mit t_L(a)=0, t_L(c)=1; homogenisiert ist sie eine Linearform in X₀,X₁,X₂. Für m=Γ_ω, mT, mS₀ ergeben die Monome X₀², X₀t_L, t_L² die folgenden drei Zeilen auf h∈H:

```
                 X₀²       X₀t_L       t_L²
m                 h_ω          0           0
mT            2b₀ h_ω        h_ω          0
mS₀          −b₀² h_ω      −b₀ h_ω      −h_ω .         (22.4)
```

Der 3×3-Koeffizientenblock ohne h_ω hat Determinante −1. Deshalb sind die drei lokalen Funktionale unabhängig und annihilieren die Auswertung von H₀⊗P₂, H₀=ker u_ω (h_ω=D_z u_ω(h)). Dies zeigt außerdem den Drei-Punkte-Filter aus (17.3) durch reine Rangrechnung.

Ist L nicht durch P*, so ist W_L=⊕_{P∈L∩P_Y}W_P von HP₂|L erzeugt: W wird durch JP₁ erzeugt, und jede Linearform auf L ist eine Kombination der Einschränkungen ℓ,ℓ′; deshalb lässt sich jedes j*P₁-Produkt auf L mit F₂,F′₂ ersetzen. Die Auswertung des H⊗P₂ faktorisiert auf L über die binären Quadriken. Es folgt

```
dim W_L ≤ 9 (P*∉L),   dim W_L≤10 (P*∈L).           (22.5)
```

Im zweiten Fall genügt die globale Kodimension eins von HP₂|Y in W. Die Schranken sind unabhängig von der Anzahl der Punkte mit d_P=1. Für die Gruppe I_L mit m_L=|I_L| sind die 3m_L Graphfunktionale unabhängig: (22.4) liefert nach invertierbarer Kombination genau u_ω⊗die drei binären Auswertungsfunktionale; die u_ω sind auf derselben Geraden unabhängig. Sie annihilieren die Auswertung von (ann U_L)⊗P₂. Damit gilt

```
3m_L + rk ev_{L,2}(ann U_L) ≤ dim W_L.               (22.6)
```

Für P*∉L ist auch dim W_L/Σ_{P∈L} (ann U_L)_P ≤3m_L, durch Faktorisierung der surjektiven Auswertung über H/(ann U_L). Dieser Quotient hat Dimension Σ_{P∈L} dim(E_P∩U_L), weil H_P=W_P außerhalb P*. Bei m_L=1 und vollständiger lokaler Ausrichtung hat man also exakt drei ausgerichtete Quotientendimensionen, nicht notwendig drei eindimensionale Fasern.

Nun schreibe bei einer einzelnen guten Zeile mit κ₀|L vom H-Koeffizientenrang zwei:

```
κ₀|L = h_1 R+h_2 S,
H₀=⟨h_1,h_2⟩,
R=G r, S=G s, gcd(r,s)=1,
g=deg G∈{0,1,2}, deg r=deg s=3−g.
```

R,S sind binäre Kubiken, und h_1,h_2∈H₀, weil u_ω die Restriktion von κ₀ annulliert. An einem Y-Punkt P mit G(P)≠0 erzwingt die kubische Relation R(P)h_{1,P}+S(P)h_{2,P}=0. Da r,s teilerfremd sind, existiert v_P∈W_P mit

```
h_{1,P}=s(P)v_P,  h_{2,P}=−r(P)v_P.
```

Dies ist eine Aussage über die H-Projektion, kein neuer Graphlift. Für eines der drei Graphfunktionale m^#=m,mT,mS₀ sei δ_P=m^#_P(v_P). Alle sechs Momentgleichungen Σ f(P)m^#_P(h_{i,P})=0 für f∈P₂(L), i=1,2, gelten nach (22.4). Multipliziere Testformen vom Grad 2−g mit G. Dadurch fallen die höchstens g Nullstellen von G heraus. Auf den übrigen Punkten gilt

```
Σ G(P) δ_P r(P) F(P)=0,
Σ G(P) δ_P s(P) F(P)=0     für F∈P_{2−g}(L).
```

Die beiden binären Produktraummatrizen haben je 3−g Spalten. Ihr gemeinsamer Kern ist null: rF+sF′=0 erzwingt r|F′, aber deg F′=2−g<deg r=3−g. Also spannen ihre 6−2g unabhängigen Spalten den ganzen Raum der binären Formen vom Grad 5−2g. In der affinen Koordinate τ wird die Gleichung zur Vandermonde-Matrix

```
[ 1       … 1       ]
[ τ_1     … τ_N     ]
[ ⋮         ⋮       ] · (G(P_j)δ_j)_j = 0.
[ τ_1^(5−2g) … τ_N^(5−2g) ]
```

Für N≤6−2g nichtnullige Einträge ist der erste quadratische N×N-Minor das Produkt ∏_{i<j}(τ_j−τ_i)≠0. Falls alle δ auf Nichtnullstellen von G verschwinden, verschwinden auch sämtliche m^#(h_{i,P}) auf den verbleibenden höchstens zwei Punkten, durch die ursprünglichen Momente der Grade 0,1,2. Folglich:

```
Entweder m^# annulliert H₀ auf jedem einzelnen Punkt,
oder mindestens 7−2g verschiedene Nichtnullstellen von G
tragen einen nichtnulligen δ.                        (22.7)
```

Die Aussage gilt separat für alle drei m^#. Für g=0 hat die Auswertungsmatrix von H₀⊗P₂ auf mindestens sieben solchen Punkten Rang sechs: die sechs Polynomzeilen rP₂,sP₂ bilden die gesamte binäre Formengruppe vom Grad fünf; die Auswertung auf sechs verschiedenen Punkten ist invertierbar und v_P≠0. Zusammen mit (22.4) ergibt sich sogar

```
g=0 und nicht vollständig punktweise ausgerichtet ⇒ dim W_L≥9.
                                                        (22.8)
```

Für g=1,2 ergibt derselbe Unterminor Rang mindestens 6−2g, also dim W_L≥9−2g. Bei κ₀|L vom Koeffizientenrang eins, κ₀|L=hR, ist h_P=0 außer an höchstens drei Punkten (Nullstellen der nichtnulligen binären Kubik). Die drei Momente trennen diese Punkte und erzwingen m^#_P(h_P)=0 auf allen Punkten. Das kontrolliert aber nur eine der beiden Richtungen von H₀. Bei κ₀|L=0 gibt es diese Zusatzinformation überhaupt nicht. Dies erklärt präzise, warum die Antigravity-Dichotomie nicht allgemein denselben Zahlenwert hat.

Fundstellen für die Ausgangsgleichungen: C17 (17.1),(17.3),(17.5),(17.6), §3.3; C16 §1 und §4.1; Antigravity §§1.2–1.3. Die Determinante in (22.4), die binäre Produktraumrechnung und (22.5)–(22.8) sind neue Herleitungen.

### 1.3. hergeleitet (Prosa) – Was die Doppelzählung tatsächlich ausschließt

Nenne eine gute Zeile vollständig ausgerichtet, wenn m_P, m_P T_P und m_P S_{0,P} auf jedem Punkt die Projektion von H₀=ker u_ω annullieren. Ein H-aktiver Punkt ist hier einer, an dem m_P auf H_P nichtnull ist. Bei d_P=1 und H_P≠0 ist seine duale H-Auswertung dann proportional zu u_ω. Da T_P,S_{0,P} Skalare sind, haben alle drei Zeilen auf H denselben lokalen Träger. Die Matrix (22.4) verlangt wenigstens drei H-aktive Punkte. Eine Faser mit H_P=0 trägt zu diesen Gleichungen nichts bei, selbst wenn m_P auf j* nichtnull ist (wichtig in 1b).

**Bedingter Ausschluss A:** Sind alle d_P=1, rk_H κ₀=3 und alle elf Zeilen vollständig ausgerichtet, so entsteht ein Widerspruch. Für jede projektive Klasse [u] gilt κ₀,u≠0. Ihre Ω-Geraden sind Faktoren derselben nichtnulligen skalaren Kubik und somit höchstens drei verschiedene Geraden. Zwei Zeilen derselben Klasse auf derselben Geraden wären nach C17 §4.2 abhängig, also kommen je Klasse m≤3 Zeilen vor. Ihre jeweils mindestens drei H-aktiven Punkte haben wegen der höchstens einen Schnittstelle zweier verschiedener Geraden eine Vereinigung der Größe mindestens

```
3m−binom(m,2) = 3,5,6   für m=1,2,3, also ≥2m.
```

Verschiedene Klassen können keinen H-aktiven Punkt teilen, da d_P=1. Somit sind mindestens 2·11=22 Y-Punkte nötig, aber Σd_P=19. Das gilt auch bei mehrfach vorkommenden Ω-Geraden mit verschiedenen H-Auswertungen; die Klassen, nicht die bloße Geradenanzahl, werden gezählt. In 1b gilt es auch mit einem eindimensionalen Ausnahmeblock am P*, weil nur H-aktive Punkte gezählt werden.

**Bedingter Ausschluss B:** Sind alle d_P=1, rk_H κ₀=3 und hat jede nicht vollständig ausgerichtete Zeile eine binäre Restriktion vom Rang zwei mit g=0, dann entsteht ebenfalls ein Widerspruch. Nach (22.8) besitzt jede solche Gerade wenigstens neun Y-Punkte, und nach (17.6) trägt sie nur eine Ω-Zeile (Rang der Restriktion zwei ⇒ dim D_L≤1). Drei verschiedene solche Geraden benötigen mindestens 3·9−3=24 Punkte. Also gibt es höchstens zwei nicht ausgerichtete Zeilen. Bei null oder einer verbleiben mindestens zehn vollständig ausgerichtete Zeilen, die schon mindestens zwanzig Punkte brauchen (A). Bei zwei liegt die Vereinigung der beiden Geraden auf mindestens 2·9−1=17 Y-Punkten. Jede der neun übrigen Zeilen besitzt eine von beiden verschiedene Gerade, und benötigt mindestens drei H-aktive Punkte; somit wenigstens einen Punkt außerhalb der Vereinigung. Dort stehen höchstens zwei Punkte zur Verfügung. Jeder kann höchstens zwei ausgerichtete Zeilen tragen, nach (22.3); der eventuell affine Basispunkt P* kann höchstens drei tragen, da die Klasse [u] höchstens drei Zeilen hat. Also gibt es dort höchstens fünf statt mindestens neun notwendiger Inzidenzen. Widerspruch.

**Zusatz bei Koeffizientenrang zwei:** Sind alle d_P=1 und alle Zeilen vollständig ausgerichtet und gibt es keinen H-aktiven Y-Punkt P*, dann entsteht ebenfalls ein Widerspruch. Es gibt genau eine projektive Klasse [u] mit κ₀,u=0. Ihre Zeilen liegen in einem Raum von Θ-Zeilenrang höchstens 3+2=5 (neun Koszul-Einträge auf u⊗F³, zwei Zusatzspalten). Bei m≤3 gilt die alte Vereinigungsabschätzung ≥2m. Bei m=4 oder 5 gilt aus (22.3) die Kapazität zwei je Punkt und damit mindestens ceil(3m/2) Punkte für diese Klasse. Für die anderen 11−m Zeilen gelten jeweils mindestens zwei Punkte pro Zeile. Insgesamt sind daher mindestens

```
m=4: 6+2·7=20,   m=5: 8+2·6=20
```

Punkte nötig. Für m≤3 sind es mindestens 22. In 1a gibt es keinen affinen P*. In 1b mit H-aktivem P* gilt die Kapazität zwei dort nicht; diese Variante wird nicht mit diesem Argument ausgeschlossen.

Die genannten bedingten Ausschlüsse sind neu. Sie verbieten nicht alle höherdimensionalen Faserhaushalte. Um die Grenze reiner Kapazitäts-/Paarzählung zu lokalisieren, habe ich über ganzen Zahlen nach elf 3-elementigen Blöcken auf zehn Punkten gesucht, mit Paaren höchstens einmal, Graden≤4 auf neun Punkten und Grad≤2 auf dem zehnten. Eine ausgeführte kombinatorische Suche (Python, Standardbibliothek, kein Feldmodell) liefert:

```
(2,4,6), (5,7,10), (1,3,9), (6,8,9), (3,5,8),
(1,2,10), (1,4,7), (2,7,8), (4,5,9), (3,6,7), (1,5,6).
Punktgrade: (4,3,3,3,4,4,4,3,3,2); 33 verschiedene Paare.
```

Setzt man d₁=…=d₉=2,d₁₀=1, so ist Σd_P=19, jedes Paar ist höchstens einmal benutzt, jeder Block hat drei Punkte, und die Kapazitäten 2d_P aus (22.3) werden eingehalten. Das ist ausschließlich ein Beispiel für die skalaren Inzidenzzahlen, keine Behauptung einer projektiven Realisierung, keiner H-Auswertungen und keiner Graphzeilen. Insbesondere demonstriert es, warum die stärkeren Kapazitäts-/Paarungleichungen ohne die eigentlichen Rang- und Spektralgleichungen nicht genügen.

Fundstellen für die Methode: Antigravity §1.4; C17 §4.2 und §3.3. Die Beispielblöcke sind ein hier ausgeführter Ganzzahltest.

### 1.4. hergeleitet (Prosa) – Kleines konstantes Modell für die Spektral- und Graphgleichungen

Die verbleibende Suche kann ohne z-abhängige unbekannte Matrizen T,S₀ aufgesetzt werden. Für jede Y-Faser P mit d=d_P wähle eine konstante 2d×d-Basismatrix G_P des Rohraums W_P⁰. Bezeichne die Diagonalmatrizen der beiden skalaren Rohzeilen A₀,B₀ auf dieser Faser mit D_A,D_B (nicht die normalisierten Multiplikatoren A_i^Y). Jede Zeile hat (A₀,B₀)≠(0,0). Die direkte Summe verlangt

```
det [D_A G_P, D_B G_P] ≠ 0.                          (22.9)
```

Denn nach Zeilenskalierung ist die direkte Paarabbildung genau [(D_A+zD_B)G_P,D_B G_P]; Subtraktion z-mal der letzten Spalten ergibt (22.9). Diese Rechnung erfasst auch Nullstellen von B₀. Siehe C18 B1, (18.10).

Definiere den konstanten Raum der Vektorquadriken in den Koordinaten der Basis G_P

```
Q_P = ker [D_B² G_P, −D_A D_B G_P, D_A² G_P]
       ⊆ F₀^(3d).                                   (22.10)
```

Für (X₀,X₁,X₂) in dieser Matrixnotation (hier drei d-Spaltenvektoren, keine projektiven Koordinaten) heißt das, dass die j-te Zeile von G_P(X₀ s²+X₁ st′+X₂ t′²) durch A₀,j s+B₀,j t′ teilbar ist. Tatsächlich genügt Substitution (s,t′)=(−B₀,j,A₀,j). Die Matrix (22.10) hat Rang 2d: Die Auswertungsmatrix der linearen Vektorformen an diesen 2d Stellen ist [−D_B G_P,D_A G_P], invertierbar nach (22.9). Multipliziert man alle linearen Formen mit einer gemeinsamen Linearform, die an keiner der endlich vielen Stellen verschwindet, erhält man eine 2d-dimensionale Bildmenge der quadratischen Auswertung. Eine dafür nötige konstante Körpererweiterung ändert den Matrizenrang nicht. Also dim Q_P=d.

Die Auswertung Q_P⊗F→F^d bei (1,z) ist ein Isomorphismus. Ein Kernelement wäre komponentenweise durch t′−zs teilbar; nach Division bleibt eine lineare Vektorform, die weiterhin die 2d Zeilenbedingungen erfüllt, weil A₀,j+zB₀,j≠0. Die invertierbare lineare Matrix erzwingt null. Damit ist die Auswertung injektiv, und beide Dimensionen sind d.

Für die zehn konstanten J-Eingabekoordinaten (h_l,a₁h_l,a₂h_l, l=1,2,3; j*) sei nun

```
X_P(s,t′)=C_{0,P}s²+C_{1,P}st′+C_{2,P}t′²,
C_{i,P} ∈ F₀^(d_P×10),
[D_B²G_P,−D_AD_BG_P,D_A²G_P] · [C_0;C_1;C_2]_P=0.
```

Diese sind die Roh-J-Spalten auf Y in der gewählten Basis: G_P X_P(s,t′)=(sA₀+t′B₀)(s q−t′p_β)|Y_P. Durch die lokale Auswertung ist ihr generischer Rang auf der Faser d_P, weil S=JP₁ und a auf der Faser skalar wirkt. Äquivalent hat die 3d×10-Matrix der Koeffizienten Rang d_P. Für die Eingabespalten e_{li}, e_* erhält man die konstanten Gleichungen

```
X_P(e_{li}) = P_i X_P(e_{l0})    (i=0,1,2, P₀=1),
ℓ(P) X_P(e_*)  = Σ_l F_{2,l}(P) X_P(e_{l0}),
ℓ′(P) X_P(e_*) = Σ_l F′_{2,l}(P) X_P(e_{l0}).         (22.11)
```

Auf Ω sind für dieselben Eingabekoordinaten die Rohwerte q_{li}=u_l A_i, p_{li}=−u_l B_i. Für j* bestimmt (17.5) die beiden Werte q*,p*. Das folgt aus h_l=D_z u_l und a_i h_l=(A_i+zB_i)u_l, durch Koeffizientenvergleich. Definiere die 1×10-Rohzeile für jedes i:

```
F_{ω,i}(s,t′)=(s A_i^ω+t′ B_i^ω)(s q_ω−t′ p_ω).
```

Sei Γ⁰_P die 11×d_P-Matrix der Rohgraphabbildung auf dem Faserblock, ihre ω-Zeile m⁰_{ω,P}. Dann lautet eine gemeinsame konstante Gleichung für alle drei Graphkomponenten und alle J-Produkte:

```
Σ_P P_i m⁰_{ω,P} C_{0,P} = A_i^ω q_ω,
Σ_P P_i m⁰_{ω,P} C_{1,P} = B_i^ω q_ω−A_i^ω p_ω,
Σ_P P_i m⁰_{ω,P} C_{2,P} = −B_i^ω p_ω,
                                i=0,1,2, ω=1,…,11. (22.12)
```

Begründung: Der rohe Lift von a_i j ist (A_i+zB_i)(q−zp_β); auf Y_P ist er P_i·X_P(1,z). Die Graphgleichung in jedem Koeffizienten ist genau (22.12). Die rohe dritte Brent-Gruppe a_iπ(j)−b_i j ist das Negative der z-Ableitung dieses Polynoms, die vierte b_iπ(j) das Negative seines höchsten Koeffizienten. Also kodiert (22.12) auch diese beiden Gruppen ohne zusätzliche Operatorvariablen. Für j=a_j h_l ergibt (22.12) gerade die drei Matrizen M₀,M₁,M₂ (C18 B2), inklusive der Mischterme mit i=0 oder j=0. Hier wird weder ΓT auf Γ ohne Begründung reduziert noch eine Rangzahl für Γ gesetzt.

Zur Einordnung des Rangs: Staple die C_{j,P} über alle P zur Matrix C_j der Größe 19×10, und Γ⁰=[Γ⁰_P]_P. Dann gilt t=9 ⇒ rk[C₀,C₁,C₂]=19. Also folgt aus i=0 von (22.12)

```
rΓ = rk Γ⁰ = rk [A₀ q, B₀q−A₀p, −B₀p]|Ω.
```

Das ist (18.13), und aus T invertierbar und der Kodimension eins von HP₂|Y folgt (18.12) mit dem expliziten 11×18-Block M₁+2zM₂. Beide werden in der Restliste als Rangtests eingesetzt. Die lokale Basisrechnung (22.10) liefert zusätzlich, dass die H-Auswertungsräume E_P in der konstanten Eingabebasis wirklich konstant sind: Sie sind der Zeilenraum der 3d×3-Koeffizientenmatrix von X_P auf e_{l0}; Auswertung bei (1,z) ist auf Q_P ein Isomorphismus. Dies rechtfertigt den Gebrauch von E_P in (22.3) auch über dem konstanten Feld.

Fundstellen für Ausgangsdaten: C16 §2.1, (16.5); C17 §4.1/§5.1, (17.1),(17.9); C18 B1/B2; Übergabe §1.1 (Brent-Gruppen). (22.9)–(22.12) sind eine neue konstante Fassung derselben Kopplung.

### 1.5. offen – verbleibende endliche Suchliste für t=9

Ein allgemeiner Ausschluss folgt aus §1.1–1.4 nicht. Die folgenden Unbekannten und Bedingungen reichen aus, die hier benutzten notwendigen Graph-, Rang- und Kubikbedingungen ohne redundante T,S₀-Variablen zu durchsuchen. Ein Treffer der notwendigen Liste ist nicht automatisch ein Verfahren, und ein erschöpfender Lauf über einem festen endlichen Körper würde nicht alle Körper ausschließen.

1. Elf Rohpaare A^ω,B^ω∈F₀³ mit Rang zwei, A₀^ω,B₀^ω nicht beide null; elf u_ω∈F₀³\{0}. Normale n=A×B, gegebenenfalls gruppiert. Zwei unabhängige Linearformen ℓ,ℓ′, zwei H-wertige Quadriken F₂,F′₂, κ₀=ℓ′F₂−ℓF′₂≠0. Für jede ω die zwei binären Koeffizientenidentitäten (17.5) (drei Koeffizienten je Identität) mit G_ω(sA+t′B)=s q*−t′p*. Die elf Θ-Zeilen aus §0 haben Determinante≠0. (17.7) und (22.2) sind schnelle Vorfilter.
2. V als Spaltenraum in F₀^11 von [q,p], rk=9. Mit B_V einer 11×9-Basismatrix von V muss die 22×27-Matrix

```
[ diag(A₀)B_V  diag(A₁)B_V  diag(A₂)B_V ]
[ diag(B₀)B_V  diag(B₁)B_V  diag(B₂)B_V ]
```

Rang 22 haben. Kernrang fünf. Die Vorzeichen entsprechen der rohen Paarabbildung; die normierte Fassung ist durch invertierbare Zeilenoperationen äquivalent.

3. Y-Punkte P=(1,p₁,p₂) verschieden, Σd_P=19, d_P≥1, je 2d_P rohe Paare (A₀,B₀) und G_P aus (22.9); C_{i,P} aus (22.10),(22.11), rk[C_{0,P};C_{1,P};C_{2,P}]=d_P. Keine Rang-zwei-Stelle hat projektiv dieselbe generische a-Faser wie eine Y-Stelle (FE); gleiche Ω-a-Fasern müssen die FE-Gleichheit erfüllen.

4. Γ⁰_P mit rk=d_P, m⁰_{ω,P}=0 falls n_ω(P)≠0; (22.12). Global rk[C₀,C₁,C₂]=19; R₀,R₁ aus (17.8) mit im(R₀),im(R₁)⊆V, rk(R₀+zR₁)=9. Der dünne Kernfilter fünf, (22.3)–(22.8), Spektralbedingung (17.4), (18.12),(18.13) sind daraus oder aus den übrigen notwendigen Bedingungen abgeleitete Filter; sie brauchen keine zusätzlichen Unbekannten.

5. Auswertungskontrollen: Rekonstruiere q,p auf Y durch Division jeder Zeile von G_P X_P(s,t′) durch D_j(s,t′)=A₀,j s+B₀,j t′, Ergebnis s q−t′p. Auf Ω sind q,p aus Nr. 1 definiert. Über F₀(z) setze h_l=q_z e_{l0}. Es müssen gelten rk(q_z)=10, rk(h_lP₁)=9, rk(h_lP₂)=18, rk(h_lP₃)=29, mit κ₀ als einziger Kubikrelation. Prüfe dim(H_{K′})=10 bzw. die vorgegebene J-Struktur, dim H=3, s=0 am gemeinsamen z. Das kann durch lineare Schnittmatrix erfolgen: für einen Raum L mit Basismatrix E ist der Kern von [P_L a₁E; P_L a₂E] der gemeinsame Abschluss, wobei P_L eine Quotientenmatrix modulo L ist. K′ ist der Rohgraph über W⁰, nach Multiplikation mit D_z^{-1}; die Dimension von K″=K′P₁ muss 30 sein. Optional als direkter voller Brent-Filter: mit B_{K′}^0 einer 49×19-Rohgraphbasis muss [B_{K′}^0, B₀ q_z, B₁ q_z, B₂ q_z] (49×49) invertierbar sein; hier bedeuten B_i die diagonalen Rohmultiplikatoren. T7 verlangt genau diese Determinante. Alle rationalen Rangbedingungen lassen sich durch Minorpolynome in z statt durch eine einzelne Spezialisierung auswerten.

Speziallagen: 1a setze ℓ=X₀ und F₂=Q₀; j* muss in HP₂\HP₁ liegen, dim HP₃|Y=19, (16.2) liefert v*=−D_cQ₀(a)≠0, Q₀(c)=0. 1b setze ℓ_i=X_i−α_i X₀, verlange j*∉HP₂; am P* darf d_P≤4 gelten, sonst d_P≤3 und bei κ₀(P)≠0 sogar d_P≤2 (C17 §3.3). Die beiden Gleichungen aus C16 (16.2) sowie dim HP₃|Y∈{18,19} (bei 18 A-Invarianz mit Eigenpunkt P*) bleiben in Kraft. In 1a ist P* nicht affin, alle Blöcke H-erzeugt. Die Unterscheidung ist in (22.11) ohne Division erfasst, also auch bei ℓ(P)=ℓ′(P)=0.

Der kleinste hier nicht eliminierte gekoppelte Test ist die Existenz der Matrizen in Nr. 3–4 zu den Ω-Daten Nr. 1–2 und den Rängen in Nr. 5. Keine zusätzliche Anzahlgleichung allein erzwingt den Widerspruch. Insbesondere bleibt offen, ob die mehrfachen bzw. höherdimensionalen Faserblöcke die lokalen Moment- und Spektralgleichungen gleichzeitig erfüllen können.

## 2. hergeleitet (Prosa) – Haushalt t=8, vollständig gut

### 2.1. übernommen (Quelle) – Ausgangsgleichungen dieses Haushalts

C17 §5.3, (17.9),(17.10): G⁰=W⁰, dim C_J=18, imρ hat Dimension 9 und enthält das konstante V der Dimension 8. Es gibt ein nichtnulliges konstantes Funktional φ auf W⁰ mit kerφ=C_J. Modulo V gilt

```
R₀ = u₀ φ,    R₁ = u₁ φ,
(u₀,u₁) nicht beide null in F₀^Ω/V.                  (17.10)
```

Alle Zeilen sind gut, daher gelten die lokalen Rechnungen aus §1.1–1.3 auch hier. P_φ={P:φ_P≠0} hat mindestens drei verschiedene Punkte und ist bei genau drei Punkten kollinear (C17 §5.4). Der alte dünne Kernfilter |I_*|≤5 gilt, weil imρ/V eindimensional ist. Die Auswertungskontrollen und die Fallunterscheidung 1a/1b sind dieselben wie in §1.5, mit den Rängen dieses Haushalts.

### 2.2. hergeleitet (Prosa) – Koeffizientenkopplung von R₀,R₁ mit C_J

Für die rohe Spaltenmatrix X(z)=C₀+zC₁+z²C₂ aus (22.11) gilt (R₀+zR₁)X(z)=0, weil ρ(J)=0. Außerdem ist der rohe κ-Lift −X′(z), und der rohe b₀π-Lift −C₂. Aus C16 §3, ρ(κ(j))=−j_Ω, ρ(b₀π(j))=π(j)_Ω, folgt

```
(R₀+zR₁)(C₁+2zC₂)=q_Ω−zp_Ω,
(R₀+zR₁)C₂=−p_Ω.
```

Vergleich der Koeffizienten liefert den ganzen Block

```
       [ C₀     C₁      C₂ ]
R₀       0      q_Ω    −p_Ω
R₁     −q_Ω     p_Ω      0 .                         (22.13)
```

Der Ausdruck für R₁C₀ folgt aus der z-Koeffizientengleichung von (R₀+zR₁)X(z)=0, R₁C₁=p_Ω ebenso aus dessen z²-Koeffizienten. Kein Schluss aus einer Ableitung-null-Aussage allein. In jeder guten Zeile erhält man zusätzlich, direkt aus (17.8), für P auf L_ω die beiden Skalare θ,η:

```
R₀|_{W⁰_P,ω}=θ_{ωP} m⁰_{ωP},
R₁|_{W⁰_P,ω}=η_{ωP} m⁰_{ωP},
P=θ_{ωP} B^ω−η_{ωP} A^ω,
B₀^ω θ_{ωP}−A₀^ω η_{ωP}=1.
```

Die letzten beiden Gleichungen sind dieselbe 2×2-Lösung auf der zweidimensionalen Ebene (C17 (17.8)). Insbesondere Γ⁰=diag(B₀)R₀−diag(A₀)R₁ auf dem guten Raum; diese Identität gilt auch auf dem codim-1-guten Raum in §3. Die Form (22.13) ist ein weiterer expliziter Rangtest für die gekoppelte Matrix, nicht nur für ihre Projektion.

### 2.3. hergeleitet (Prosa) – Verschärfter dünner Kernfilter auf φ-Blöcken

Sei C_V eine konstante 3×11-Matrix mit Kern V, also Rang drei. Setze u_i=C_V R_i(w_*) für ein w_* mit φ(w_*)=1; dann ist (17.10) äquivalent zu

```
C_V R_i|_{W⁰_P} = u_i φ_P  für i=0,1.                (22.14)
```

Für einen Block P mit φ_P≠0 sei I_P sein aktiver Ω-Zeilenträger. Die gemeinsame nichtnullige Quotientensumme Ū=span(u₀,u₁) ist in C_V F^{I_P} enthalten. Also lautet ein notwendiger Test für alle P∈P_φ:

```
rk [C_V|_{I_P}, u₀,u₁] = rk C_V|_{I_P}.
```

Der Test betrifft dieselben u₀,u₁ auf mindestens drei Blöcken, nicht drei getrennte Vektoren.

Sei jetzt |I_P|=d_P, also Γ⁰_P:W⁰_P→F^{I_P} ein Isomorphismus (C17 §3.3). Für λ_P=φ_P(Γ⁰_P)^−1, ein nichtnulliges Funktional auf F^{I_P}, folgt

```
V enthält diag(θ) kerλ_P + diag(η) kerλ_P.           (22.15)
```

Wähle die generische Kombination D=diag(θ+zη). D ist invertierbar, da die Koeffizientenpaare nirgends beide null sind. Die erste Teilmenge D kerλ_P hat Dimension d_P−1. Die zweite Teilmenge diag(η) kerλ_P liegt genau dann darin, wenn λ_P diag(η/(θ+zη)) ein Vielfaches von λ_P ist. Koeffizientenvergleich auf den Nichtnullkoordinaten von λ_P zeigt: Dies ist genau dann der Fall, wenn sämtliche dortigen projektiven Paare (θ_{ωP}:η_{ωP}) gleich sind. Sonst liefert (22.15) den ganzen Koordinatenraum F^{I_P}⊆V. Der Beweis über F₀(z) liefert wegen der Konstanz von V auch dieselbe Inklusion über F₀.

Damit gibt es zwei Arten dünner Blöcke mit voller Koordinateninklusion in V: φ_P=0 (die alte Rechnung) und φ_P≠0 mit mindestens zwei verschiedenen Paaren auf supp λ_P (die neue Rechnung). Die Vereinigung aller ihrer aktiven Zeilen hat höchstens zwei Stellen, nicht fünf: Für jede Stelle in der Vereinigung liegt e_ω in V und der Parameter q=e_ω gehört zum Kernraum {q:n_i q∈V}; diese Parameter sind unabhängig und der Kern hat Dimension zwei. Die übrigen dünnen Blöcke besitzen höchstens eine fehlende Dimension in V auf ihrem Zeilenträger, wie in C17 §3.3.

Spezialfall d_P=1, φ_P≠0 und |I_P|=1: C_V e_ω darf nicht null sein; sonst wären u₀=u₁=0 in (22.14). Außerdem sind u₀,u₁ proportional, mit projektivem Verhältnis θ:η. Zwei solche φ-tragenden dünnen Blöcke können nicht auf derselben Ω-Zeile aktiv sein: Die beiden Punkte auf dieser Geraden hätten nach der 2×2-Identität P=θB−ηA unterschiedliche projektive Paare, obwohl (22.14) das gemeinsame Paar erzwingt. Das ist ein weiterer endlicher Inzidenzfilter.

Fundstellen für die Ausgangsgleichungen: C17 §§3.3,5.1,5.3, (17.8)–(17.10); C16 (16.8). (22.13)–(22.15) sind die neuen Koeffizienten- und Unterraumrechnungen.

### 2.4. hergeleitet (Prosa) – Genau drei Punkte des φ-Trägers

Die folgende Rechnung gilt für beide t=8-Haushalte. Sei P_φ={P₁,P₂,P₃}, kollinear auf L_φ. Schreibe φ_j=φ_{P_j}. Wähle eine nichtnullige Zeile λ=(λ₁,λ₂,λ₃) im Kern der 2×3-Momentmatrix mit Zeilen (1,1,1),(τ₁,τ₂,τ₃), wobei τ_j eine affine Koordinate auf L_φ ist. Der Kern hat Dimension eins, und jedes λ_j ist nichtnull (die 2×2-Minoren τ_k−τ_l sind nichtnull). Weil φ C_i=0 für i=0,1,2 und die J-Spalten e_{li} die linearen Produkte der H-Spalten sind, gilt für jedes h∈H und jeden Koeffizienten der Rohquadrik:

```
Σ_j φ_j X_j(h)=0,
Σ_j τ_j φ_j X_j(h)=0.
```

Also existiert eine H-Zeilenquadrik v(s,t′) mit

```
φ_j X_j|_H = λ_j v(s,t′)   (j=1,2,3).               (22.16)
```

v ist nicht das Nullpolynom. Andernfalls würden alle φ_j die H-Spalten in der konstanten lokalen Q_j-Beschreibung annullieren. Auf jedem der mindestens zwei Punkte ungleich P* ist H_P=W_P (C17 §3.3); der Auswertungsisomorphismus aus (22.10) würde φ_j=0 ergeben.

Für die j*-Spalte setze g_j(s,t′)=φ_j X_j(e_*)/λ_j. Die Gleichung φ X(e_*)=0 liefert Σ λ_j g_j=0. Die Werte (g_j)_j sind daher genau die Werte einer binären Linearform G_v auf L_φ (für jeden Koeffizienten in s,t′). Multipliziert man (22.11) mit φ_j/λ_j, folgt an allen drei Punkten F_{2,v}(P_j)=ℓ(P_j)G_v(P_j) und ebenso mit Strich. Die Differenzen sind binäre Quadriken mit drei verschiedenen Nullstellen. Ihr 3×3-Vandermonde-Determinant ∏(τ_k−τ_j) ist nichtnull, also sind sie identisch null. Daraus folgt die neue Schnittbedingung

```
E_φ := span der drei Koeffizientenzeilen von v,
0≠E_φ ⊆ D_{L_φ} ∩ E_{P₁} ∩ E_{P₂} ∩ E_{P₃}.       (22.17)
```

Die E_P sind nach §1.4 konstant. Die Inklusion in D_{L_φ} ist durch die beiden binären Quadrikidentitäten gegeben; sie gilt auch wenn einer der Punkte P* ist, denn es wurde durch keine ℓ(P_j) dividiert. Insbesondere besitzt E_φ Dimension eins, wenn mindestens einer der drei Blöcke eindimensional ist. Ferner C_J≠HP₂^0 am generischen z (HP₂^0 bezeichnet hier den rohen Lift, nicht eine behauptete Konstanz): Wähle eine Quadrik f auf L_φ, deren drei Werte nicht im Bild der linearen Auswertung liegen. Dann Σ λ_j f(P_j)≠0, also φ auf der rohen Auswertung von fH nicht identisch null. Damit schließt (22.16) die zusätzliche Variante φ(HP₂^0)=0 bei genau drei Trägerpunkten aus.

Diese Bedingung ist im vollständig guten t=8-Haushalt mit (22.14) auf denselben drei Blöcken zu verbinden. Insbesondere kann man bei einer Suche mit drei φ-Punkten zuerst L_φ und E_φ wählen und die lokalen H-Zeilenräume aus (22.17) einschränken, statt die drei Funktionale unabhängig zu suchen.

Fundstellen: C17 §5.1–5.4, (17.9)–(17.11), §3.3, (17.5); (22.10),(22.11). Die gemeinsame Zeilenquadrik und der Schnitt (22.17) sind neu.

### 2.5. offen – verbleibende Suchliste

Der vollständig gute t=8-Haushalt fällt nicht allgemein. Er erfüllt alle konstanten Grundgleichungen (22.9)–(22.12) und die Ω-Daten aus §1.5, jetzt mit rk V=8, roher Paarmatrix 22×24 von Rang22, rk[C₀,C₁,C₂]=18. Der Rangtest (18.12) gilt weiterhin, da T invertierbar und HP₂|Y Kodimension eins in W; (18.13) ist hier durch die beidseitige Schranke

```
rk[A₀ q,B₀q−A₀p,−B₀p]|Ω ≤ rΓ
                            ≤ rk[A₀q,B₀q−A₀p,−B₀p]|Ω+1
```

zu ersetzen. Denn Γ⁰(C_J) ist gerade der rohe Koeffizientenbildraum der rechten i=0-Seiten aus (22.12), und C_J hat Kodimension eins. Die beiden Ränge müssen nicht gleich sein.

Zusätzliche kleinste Suchdaten: φ≠0 mit φ[C₀,C₁,C₂]=0, zwei Quotientenvektoren u₀,u₁ nicht beide null, (22.14), rk(R₀+zR₁)=9, (22.13). (22.15) und (22.17) sind Filter, keine weiteren unbekannten Graphoperatoren. In 1a liegt P* im Unendlichen, also gilt (22.2)–(22.3) auf allen Y-Fasern und der Schnitt (22.17) ohne affine Ausnahme. In 1b kann P* auf dem φ-Träger liegen; an diesem Punkt bleibt d_P≤4 und H_P eventuell echt in W_P, daher darf φ_P nicht schon aus seiner H-Einschränkung identifiziert werden. Die Gleichungen (22.16),(22.17) bleiben dagegen gültig. Offen ist die Unverträglichkeit der konstanten Hyperebene mit den gesamten Graph- und Ranggleichungen, auch für den kollinearen Dreipunktfall.

## 3. hergeleitet (Prosa) – Haushalt t=8, genau eine fehlende good-Dimension

### 3.1. übernommen (Quelle) – Obstruktionsform

C17 §5.4, (17.11): G⁰=C_J=kerφ mit dim=18, imρ=V (Dimension acht). Es gibt einen nichtnulligen konstanten Vektor d∈F₀^Ω und φ≠0, so dass

```
n_ω(P) m⁰_{ω,P}=d_ω φ_P.                            (17.11)
```

Die Zeilen mit d_ω=0 sind gut; jede Zeile mit d_ω≠0 heißt hier schlechte Zeile (nicht zu verwechseln mit der nicht ausgerichteten guten Zeile in §1.2). Jede schlechte Gerade verfehlt alle Punkte von P_φ. Auf P_φ ist m⁰_{ω,P}=d_ω φ_P/n_ω(P); auf den anderen Punkten außerhalb L_ω ist m⁰=0. Auf der Geraden selbst bleibt m⁰ frei. Die Konikenbedingung (17.3) gilt für jede Zeile, die gute Vandermonde-Dichotomie aus §1.2 nur für gute Zeilen. Der alte dünne Kernfilter für vollständig gute Blöcke beträgt zwei.

### 3.2. hergeleitet (Prosa) – Rang auf einem φ-Block

Für P∈P_φ sind sämtliche schlechten Zeilen der lokalen Γ⁰-Matrix Vielfache desselben φ_P. Daher liegt der d_P−1-dimensionale Raum kerφ_P unter Γ⁰_P ausschließlich in den Koordinaten der guten Zeilen. Γ⁰_P ist injektiv nach C17 §3.3, also sind mindestens d_P−1 gute aktive Zeilen auf kerφ_P nötig (bei d_P=1 ist dies leer). Nenne ihren Träger I_P^0. Falls |I_P^0|=d_P−1, ist die Einschränkung von Γ⁰_P auf kerφ_P eine Isomorphie auf F^{I_P^0}. Dieser Raum liegt in G⁰ auf der Eingabeseite (φ verschwindet), und auf den betreffenden guten Zeilen ist der ρ-Faktor θ+zη nichtnull. Auf den schlechten Zeilen verschwindet ρ für diese Eingaben ebenfalls: Sowohl m⁰(w) als auch m⁰(A_i^Y w) verschwinden dort, weil A_i^Y auf P skalar wirkt. Folglich

```
F^{I_P^0} ⊆ imρ=V.
```

Die Vereinigung aller solchen I_P^0 und aller alten dünnen Träger auf vollständig guten Blöcken hat daher höchstens zwei Ω-Stellen (derselbe unabhängige Parameter q=e_ω im Paarabbildungskern). Ein φ-Block der Dimension zwei, der auf kerφ_P nur eine gute Zeile trifft, verbraucht also bereits eine dieser beiden Stellen. Das verschärft den Filter aus C17 §3.3 auf echte Teilräume der schlechten Blöcke. Es bedeutet nicht, dass alle φ-Blöcke dünn sein müssen.

### 3.3. hergeleitet (Prosa) – Virtueller Schnittpunkt bei drei kollinearen φ-Punkten

Sei P_φ genau die Dreiergruppe auf L_φ aus §2.4. Die gemeinsame Zeilenquadrik v(s,t′) und der Schnitt (22.17) gelten weiterhin. Für eine schlechte Zeile ω ist L_ω von L_φ verschieden und trifft keinen P_j. Setze X_ω=L_φ∩L_ω, als projektiven Punkt (gegebenenfalls im Unendlichen). Der folgende lineare Funktional auf binären Quadriken von L_φ ist explizit:

```
ℱ_ω(f)=Σ_{j=1}^3 λ_j f(P_j)/n_ω(P_j).
```

Er annulliert den zweidimensionalen Raum n_ω|L_φ·P₁(L_φ), weil Σ λ_j g(P_j)=0 für jede Linearform g. Er ist nichtnull: eine quadratische Lagrangeform, die einen der drei Punkte isoliert, liefert λ_j/n_ω(P_j)≠0. Deshalb ist er ein nichtnulliges Vielfaches der Auswertung am projektiven Schnittpunkt X_ω. Dies gilt auch bei parallelen affinen Geraden: homogen sind die Quadriken, die am Schnittpunkt verschwinden, genau die Vielfachen seiner linearen Nullform auf L_φ. Schreibe ℱ_ω(f)=k_ω f(X_ω), k_ω≠0, mit einem festen homogenen Repräsentanten X_ω.

Für die rohe Graphzeile auf H⊗P₂ ergibt (17.11),(22.12),(22.16) nun die vollständige Koeffizientengleichung

```
Σ_{P∈L_ω} f(P) m⁰_{ω,P} X_P|_H(s,t′)
       + d_ω k_ω f(X_ω) v(s,t′)
   = u_ω f(sA^ω+t′B^ω).                             (22.18)
```

Denn auf den drei Off-Line-Punkten ist die rohe Graphzeile d_ω φ_j/n_ω(P_j); der gesamte Off-Line-Beitrag ist d_ωℱ_ω(f) v. Somit ersetzt die Rank-eins-Form diese drei Punkte in allen Graphkoeffizienten exakt durch einen virtuellen Punkt auf L_ω. Alle anderen Off-Line-Punkte tragen null bei.

Auf der rechten Seite besitzt die Abbildung von binären Quadriken zu den drei Koeffizienten (in s,t′) Rang drei, weil A,B unabhängig sind und u_ω≠0. Deshalb müssen mindestens drei verschiedene effektive Punkte auf L_ω auftreten. Insbesondere sind wenigstens zwei tatsächliche On-Line-Punkte mit nichtnulligem m⁰ X_P|_H nötig. Bei genau zwei müssen sie von X_ω verschieden sein. Wähle die binäre quadratische Lagrangeform f_X, die an den zwei tatsächlichen Punkten null und an X_ω eins ist. Aus (22.18) folgt

```
d_ω k_ω v(s,t′)=u_ω f_X(sA^ω+t′B^ω).               (22.19)
```

Damit hat E_φ Dimension eins und ist genau F u_ω. Insbesondere gilt:

- Falls dim E_φ≥2, braucht jede schlechte Zeile mindestens drei tatsächliche On-Line-H-aktive Punkte, zusätzlich zu den drei Off-Line-Punkten.
- Falls rk_H κ₀=3, können höchstens zwei schlechte Zeilen nur zwei tatsächliche On-Line-H-aktive Punkte besitzen. Denn ihre u_ω sind nach (22.19) proportional zu demselben Generator v_0 von E_φ. Die nichtnullige skalare Kubik κ₀,v0 enthält L_φ als Faktor (v_0∈D_{L_φ}) und jede dieser schlechten Geraden als weiteren Faktor. Grad drei erlaubt höchstens zwei weitere verschiedene Geraden. Auf derselben Geraden können keine zwei proportionalen u_ω auftreten (C17 §4.2).

Bei rk_H κ₀=2 und κ₀,v0=0 gilt der letzte Faktorfilter nicht, wohl aber die Rang-eins-Bedingung (22.19). In 1b kann der Ausnahme-Punkt P* selbst auf L_φ oder L_ω liegen; die Gleichung (22.18) benutzt nur H-Spalten und bleibt bei H_P=0 gültig (ein solcher Block zählt dann nicht als tatsächlicher H-aktiver Punkt). Die neue Rechnung verschärft C17 §5.4, das zwei On-Line-Punkte außerhalb L_φ verlangt, auf eine genaue Polynomkopplung der drei Off-Line-Punkte. Sie liefert noch keinen Ausschluss für beliebige P_φ.

Fundstellen: C17 (17.1),(17.3),(17.11), §§4.2,5.4; (22.16),(22.17), (22.12). Die Funktionalrechnung und die virtuellen Punktgleichungen (22.18),(22.19) sind neu.

### 3.4. offen – verbleibende Suchliste

Für den dritten Haushalt verwende dieselben konstanten Grundvariablen und Rangtests wie §1.5, mit t=8, rk[C₀,C₁,C₂]=18. Ersetze die gute Trägerbedingung in Nr. 4 durch (17.11) mit denselben d,φ für alle Zeilen/Blöcke, φ[C₀,C₁,C₂]=0. Konstruiere R₀,R₁ aus (17.8) nur auf kerφ: Für jede ω wähle i mit A₀B_i−A_iB₀≠0 und setze für w∈kerφ

```
R₀(w)_ω=[A₀ Γ⁰(A_i^Y w)_ω−A_i Γ⁰(w)_ω]/(A₀B_i−A_iB₀),
R₁(w)_ω=[B₀ Γ⁰(A_i^Y w)_ω−B_i Γ⁰(w)_ω]/(A₀B_i−A_iB₀).
```

Diese Formel ist aus (17.8) übernommen. Die Quotientenbedingung (17.11) stellt sicher, dass der zweite Koordinatenkommutator dieselbe ρ-Zeile definiert; die gute Raumdimension 18 wird also durch die nichtnullige Obstruktion d⊗φ festgelegt. Verlange im(R₀),im(R₁)⊆V und rk(R₀+zR₁)=8, außerdem (22.13) auf den C_i-Spalten. Die erweiterte dünne Schranke aus §3.2, der Schnitt (22.17) und (22.18),(22.19) bei genau drei φ-Punkten sind zusätzliche schnelle Filter. Bei vier oder mehr φ-Punkten bleibt der allgemeine Off-Line-Beitrag für fH die Zeile Σ_{P∈P_φ} d_ω f(P) φ_P X_P|_H/n_ω(P), also ein konkreter, nicht mehr frei wählbarer Teil der Koeffizientenmatrix (22.12). Die globale Konikenbedingung (17.3) gilt, aber der Drei-Punkte-Filter für tatsächliche On-Line-Fasern darf auf schlechte Zeilen nicht pauschal angewandt werden.

In 1a sind alle Y-Blöcke H-erzeugt und P* liegt im Unendlichen; in 1b ist die j*-Spalte am eventuell vorhandenen P* zusätzlich zu berücksichtigen. In beiden Lagen bleiben die quadratische Injektivität, die einzige globale Kubikrelation und die beiden polarisierten Ergänzungsrelationen aus Nr. 1/5 des Suchsystems in Kraft. Auch hier reicht die lokale Rank-eins-Form nicht zum vollständigen Ausschluss. Keine der verbleibenden Gleichungslisten ist als tatsächliches Brent-Verfahren realisiert worden.

## 4. offen – Status und Quellen

Alle drei allgemeinen Haushalte bleiben offen. Neu sind die Konkurrenzschranken sechs/vier sowie (22.3), die von der binären GCD-Struktur abhängige Vandermonde-Dichotomie und die bedingten Ausschlüsse bei eindimensionalen Fasern. Der vollständig gute t=8-Haushalt besitzt verschärfte Koordinatenraumfilter, der nicht vollständig gute t=8-Haushalt zusätzlich einen exakten virtuellen Schnittpunkt für den kollinearen Dreipunktträger. Das konstante Suchsystem (22.9)–(22.12) mit den drei jeweiligen Graph-/Quotientenbedingungen ersetzt die rationalen Operatorunbekannten durch kleine Koeffizientenmatrizen. Die Ganzzahl-Gegenprobe zeigt nur die Grenze der reinen Kapazitätszählung, nicht die Existenz einer Lösung dieser Gleichungen. Ein endlicher Feldlauf zur gesamten Liste wurde nicht ausgeführt. Es folgt hier keine Ranguntergrenze 50 für m=10; Fall 1 ist noch nicht abgeschlossen. Keine Repository-Änderung, kein Lean, kein Rahmenwechsel, keine Neuheitsbehauptung.

Quellen (alle C-Dateien und Lesungen unter `erkundung/steigung-150-31/quadratisch/`; Lesestände in §0):

- `chatgpt-6-m10.md`, §3, insbesondere Fall 1a/1b und K47.
- `chatgpt-16-m10-kubische-relation-y-transfer.md`, §§1–4.1, (16.1)–(16.8).
- `chatgpt-17-m10-inzidenzen-richtungsabschluss.md`, §§2–6, (17.1)–(17.11).
- `chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, Teil B1/B2, (18.10)–(18.13).
- `pruefung-m10-y-transfer.md`, `pruefung-m10-inzidenzen.md`, `pruefung-m10-korrektur.md`, jeweils Nachrechnung und Hinweise.
- `antigravity-char2-rang-neun.md`, Teil 1, §§1.1–1.5; `pruefung-char2-geradentraeger.md`, Nachrechnung und Hinweise; konkrete Köpfe in §0.
- `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §1.1 (Brent-Gruppen, T7, T8, K1), L4, für die in C16/C17/C18 verwendeten Rohidentitäten.
