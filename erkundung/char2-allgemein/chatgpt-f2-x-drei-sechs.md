Außerhalb der Stufen, ungeprüft, kein Status.

# x.3, Teil VI: Hüllenpreis, Normalenpreis und nahezu injektiver Keilquotient

Lesestand: `cebf5572227c1b715e5573611b2efee00aa05411` auf main von Justus42/matmul-rank-n2m, erster Main-Commit mit dem Auftrag (erster Elter enthält die Datei nicht; Blob des Auftrags `4f7f90f8f3afd4f903ddf449de179c2a21ed4cad`). Nur gelesen. Keine Änderung am Repo.

## Tafel

| Satz / Ergebnis | Voraussetzungen | Geltungsbereich | Offene Teile |
|---|---|---|---|
| PH: dim S_U ≤ 3u_U−3h+min(⌊(3h−u_U)/2⌋,⌊D_N^U/3⌋) | rein erzeugtes binäres Bild U, voller Koeffizientenspann N | [H] beliebige Breite und beliebig viele Kanäle | keine |
| NKern: bei D_N≤6 ist Ann(A∧U) von höchstens zwei Rang-eins-Karten erzeugt | PH, Normalenquotienten der reinen Gruppen | [H] H6 mit zwei Y, NK; auch andere Zweireferenzlagen mit derselben Schranke | ohne D_N≤6 nur PH |
| H6-Kompression: h∈{5,6}; n≤2; h=5 erzwingt gemeinsamen Koeffizienten γ | u=0, W=X, k_H=12, β=25, (IH_m) und NK | [H], alle nichtbinären H6-Lagen unter diesen Eingängen, nicht nur ρ′=1 | h=6: n=1 und n=2; h=5: weitere Kerne |
| H6-Schnitt: bei h=6 ist a≥3k₂−1; 17 korrigierte Ω-Keile haben Rang 17 oder 16 | zusätzlich Direktheit B^E, K4 für alle Ω | [H] sämtliche h=6-Lagen | tatsächliche Auswahl der 17 Spalten |
| DK + T_hat: 54/5 kleine Normalformen bei h=5, k₂=1/2 unter a≤1/3 | n=1 und zusätzlicher Summenschnitt a≤1 bzw. 3, **nicht** allein Lemma S | [H/N] bedingter Teil; Normalen- und Zielrang gemeinsam geprüft, nicht vollständiger Brent-Lift | alle fünf k₂=2-Formen und 54 k₂=1-Formen in der Lockerung |
| h=5, k₂=0 | n=1, DK, alle Einzeilenkerne | [N] 548 normalisierte Kern-/Ankerlagen nach den lokalen Filtern | nichtleer |
| VP mit gewählter reiner Paarhülle: χ=2 bei voller Punktrelation, exakter Verlustpreis | PR⁺, unabhängige Paarbasis, Projektion mit erhaltener Keillabelbasis | [H] auch andere Breiten, kein Register | gemeinsamer Rangverlust der 19 konkreten Nichtpaarglieder |
| Gesamtziel | H6, (0,1,1), π′=2, θ=2 | **nicht vollständig entschieden** | §7; kein vollständiges Faktormodell |

[H] = hergeleitet, [N] = nachgerechnet, [Ü] = übernommen, [V] = vermutet. Alle neuen Herleitungen und Rechnungen benötigen noch unabhängige Gegenlese. Insbesondere wird kein Rangwert R₂(14) als Eingang benutzt. Die neue Kompression ist nicht nur eine Wiederholung eines alten Zeilenfilters. Die entscheidende noch fehlende Information ist der Summenschnitt a, nicht nur der Auswertungskern k₂.

## 1. Rahmen

[Ü] Notation aus Teil V §§1–2,5,8, dem Defektkern-Bericht (DK, VR, VP) und der Opus-Kette zu H6. A=F₂³, X=F₂¹⁴. R ist ein Produktraum des hypothetischen 69ers mit τ(A⊗X)⊂R, Π(R)=V von Dimension 27. B=⊕B_c (reine Pfade) und B^E=ΣB_c⊂E=A⊗X sind direkt, β=25. Paarspann P_a hat Dimension 50, Π(P_a)=B und P_a∩τ(E)=τ(B^E). 17 Ω und zwei Y bilden die Ergänzung. D=V/B hat Dimension zwei; die beiden Y bilden dessen Basis. W=Σ_{c,P}W′_{c,P}=X: sonst β≤f(W), und bei dim W≤13 liefert Lemma S höchstens 24 (für Komplementbreite eins Rang 6). Alle gesättigten reinen Rechte sind ausgerichtet.

F=F₂(z), dim_F M=4. ℰ:X→A_F⊗M hat generischen Rang 12 (u=0 in der Rahmenbrücke). U=ℰ(X), K₂=ker₂ℰ, k₂=dim K₂≤2, u_U=14−k₂. N ist der binäre Koeffizientenspann der drei Koordinaten von U, h=dim N. F N=M. Für jeden P≠0 sei M_P={μ:P⊗μ∈U}. Weil W=X,

    U=Σ_P P⊗M_P,       N=Σ_P M_P.

[Ü] IH_m wie Teil I: R₂(j)≥5j für 3≤j<m, die Werte 6,11 für j=1,2. Lemma S: dim(V∩(A⊗K)^3)≤2dim K−1 bei 1≤dim K≤m−3. NK aus Teil V §5 liefert für mindestens fünf aktive Ω D_N=Σd_n≤6, d_n≤n(P₁)+n(P₂). κ≤12 in den hiesigen Resten (bei ρ′=0 ebenfalls nach OBU; für ρ′=1 OUNb). ρ′=Σ_c dim ker(⊕_P W′_{c,P}→B_c)≤1. PR⁺ (Teil V §2) liefert im Fall ρ′=1 den affinen Punktträger w_P=d+J(P), d≠0 in K₂, ℰ(w_P)=P⊗α mit α≠0. Damit k₂≥1. r, t, κ, k, j bezeichnen bei ρ′=1 die Inaktivmaße aus Teil V §6, nicht Rang R oder h. (IH_m), DK, NK und PR⁺ sind Eingänge, nicht neu formalisiert. Die Zahlen von IV, V und Defektkern sind nicht fremd gegengelesen; der NR-Bericht ist gegengelesen, die Fall-I-Grenze hängt stellenweise noch an OGL Lemma K. Ich nutze keine Ausschlüsse aus jenem Lemma K für die neuen Herleitungen.

## 2. Ansatz 1: ein Hüllenpreis aus einem einzigen dualen Raum

[H] Satz PH. Für ein beliebiges rein erzeugtes U⊂A⊗N wie oben seien

    S_U=Σ_P P⊗P⊗M_P,
    V_U=Σ_P (P∧A)⊗M_P ⊂ Λ²A⊗N,
    b_U=dim S_U, v=dim V_U,
    L=Ann U, ell=3h−u_U,
    T=Ann V_U, l=dim T=3h−v.

Identifiziere Λ²A mit A* durch die Volumenform. Dann ist T der Raum der Karten Z:N→A mit Z(M_P)⊂⟨P⟩ für alle P. Der Keiloperator auf A⊗U hat Bild V_U und enthält S_U in seinem Kern. Daher b_U≤3u_U−v.

**Erste Schranke.** Wähle eine Basis μ_i von N aus der Vereinigung der M_P und je einen P_i mit μ_i∈M_{P_i}. Jede Karte Z∈T ist durch die Bits Z(μ_i)=z_iP_i bestimmt. T injiziert in F₂^h. Wähle l Informationskoordinaten, in denen eine Basis Z_j von T die Einheitsmatrix hat. Für jedes a∈A liegt a×Z_j in L; denn auf P⊗μ ist die Paarung P·(a×Z_j(μ))=0. An der j-ten Informationskoordinate ergeben diese Formen den Zweierraum P_j^⊥, an allen anderen Informationskoordinaten null. Somit ell≥2l. Das liefert bereits

    b_U ≤ 2u_U−ceil((3h−u_U)/2).

**Zweite Schranke.** Definiere W_n^U=Σ_{P:n(P)=1}P⊗M_P, d_n^U=codim_U W_n^U. Der Rückzug über ℰ bettet Ann_U(W_n^U) in den tatsächlichen Normalenraum Z_n ein, also d_n^U≤d_n. Fixiere n. Für jedes j mit n(P_j)=0 wähle ein f∈A* mit f(P_j)=1. Die quadratische Form q(P)=f(P)²+n(P)f(P) verschwindet an allen Punkten mit n(P)=1. Wähle eine bilineare Form Q mit Q(P,P)=q(P) (die Diagonal- und Mischmonome liefern eine solche). Die lineare Funktion P⊗μ↦Q(P,Z_j(μ)) auf A⊗N verschwindet auf W_n^U und hat an den ausgewählten P_i⊗μ_i die Werte 0 für i≠j und 1 für i=j. Deshalb

    d_n^U ≥ #{j:n(P_j)=0},     D_N^U=Σ_n d_n^U ≥ 3l.

Zusammen ergibt dies PH in der Tafel. Kein F-Rang, kein besonderer Keiltyp und kein kleinerer Matrixmultiplikationsrang in dieser Herleitung.

[H] Satz NKern (Form des Normalenkerns). Ist D_N≤6, so gilt l≤2, und T wird von Rang-eins-Karten erzeugt. Zum zweiten Teil nehme Z∈T. Falls an drei verschiedenen Punkten P_i jeweils ein μ_i∈M_{P_i} mit Z(μ_i)=P_i existiert, verwende wieder die Formen q(P)=(1+n(P))f(P) und werte auf diesen drei reinen Tensoren aus. Für jede Normale ist der Rang mindestens die Anzahl der drei Punkte in ker n, außer wenn alle drei dort liegen; dann Rang zwei (die drei Werte einer linearen Form in einer Ebene summieren sich zu null). Die Summe ist mindestens 9−1=8. Widerspruch. Somit hat Z höchstens zwei nichtnullige Trägerpunkte. Bei zwei verschiedenen Punkten projiziere seine Werte auf die beiden unabhängigen Bildgeraden; die beiden resultierenden Karten gehören selbst zu T, weil ihre Wirkung auf jeder M_P entweder Z oder null ist. Bei einem Punkt ist die Karte bereits Rang eins. 

Unter zwei Y-Referenzen mit d_n≤n(P₁)+n(P₂) folgt mehr: Jede Rang-eins-Karte Z=P⊗ζ in T liefert einen nichtnulligen Quotientenwert ζ auf U mit Träger P, also d_n≥1 für alle drei n mit n(P)=0. Daher müssen P₁,P₂ verschieden sein und P außerhalb ⟨P₁,P₂⟩ liegen. Bei l=2 können zwei unabhängige Rang-eins-Karten als Basis gewählt werden. Sie können weder denselben P haben (d_n≥2 für die drei betreffenden n, einschließlich einer mit i_n≤1), noch dieselbe Koeffizientenform ζ (sonst wäre ζ auf jedem M_P null). Folglich sind beide Koeffizientenformen unabhängig. Für die zwei Trägerpunkte P,Q muss P+Q=P₁+P₂ gelten: der gemeinsame Normalenwert hat d_n≥2, folglich n(P₁)=n(P₂)=1, und die Schnittgerade der beiden Ebenen ⟨P,Q⟩ und ⟨P₁,P₂⟩ ist die Gerade durch P₁+P₂. Die unabhängigen Beiträge liefern genau sechs Normalendimensionen, d_n=1_{n(P)=0}+1_{n(Q)=0}. NK schränkt dann die aktiven Ω auf höchstens acht ein (also κ≥9).

[N] `pureprice.py`: alle 2.825 Unterräume von F₂⁶, davon 1.044 rein erzeugt mit vollem Zweier-Koeffizientenspann; PH, ell≥2l und D_N^U≥3l stimmen. Negativprobe ohne reine Erzeugung: U=⟨e₁⊗μ₁+e₂⊗μ₂⟩. u_U=1,h=2,b_U=0, der vermeintliche allgemeine PH-Deckel ist −1. Die Voraussetzung ist echt.

## 3. Anwendung: der Summenschnitt muss erhalten bleiben

[H] **Wichtige Trennung.** Setze

    a=dim(B^E∩(A⊗K₂)),   f_B=Σ_c dim(B_c∩(A⊗K₂)).

Es gilt f_B≤f(K₂) (Lemma S), aber zunächst nur a≤3k₂. Insbesondere darf man NICHT a≤f(K₂) setzen. Gegenprobe: K=⟨d⟩, B₀=⟨P⊗x⟩, B₁=⟨P⊗(x+d)⟩, x,d unabhängig. Beide Einzelschnitte sind null, ihre direkte Summe hat den Schnitt ⟨P⊗d⟩. `pureprice.py` reproduziert dies. Das Beispiel ist kein 69er; es zeigt ausschließlich die falsche Übertragung von Lemma S auf B^E.

Das Bild von B^E liegt in S_U (mit der Einbettung ℰ_E=id⊗ℰ), sein Rang beträgt genau 25−a. Aus PH und NKern folgt

    25−a ≤ b_U ≤ 3(14−k₂)−3h+l,
    0≤a≤3k₂, 0≤l≤2,

also 25≤42−3h+l und h≤6. Dieser Schluss gilt unabhängig von ρ′, j und dem Inaktivcode.

[H] **Keilwachstum.** Nenne G den binären Spann der sämtlichen Koeffizienten der beiden gewichteten Y-Keile (im Raum M); n=dim G, r_F=dim_F FG, C=ε₀G+ε₁G, c=dim₂C. Weil die zwei sichtbaren Keile einer Y-Referenz denselben gewichteten Keil tragen und ε₀+ε₁+ε₂=0, gilt C⊂N: jede sichtbare skalierte Keilkomponente ist aus den Koordinaten tatsächlicher ℰ-Rechter durch binäre Kreuzoperationen gewonnen. F C=F G, daher h≥c+4−r_F.

Es gilt die **stärkere Wachstumsformel** c≥n+r_F. Begründung: skaliere G und C gemeinsam und setze z′=ε₁/ε₀ transzendent. Die Zuwächse dim(G+z′G+…+z′^iG)−dim(G+…+z′^{i−1}G) sind monoton fallend, da Multiplikation mit z′ eine Surjektion zwischen den aufeinanderfolgenden Quotienten induziert. Andererseits enthalten diese Spanne die i+1 Monomvielfachen von r_F F-unabhängigen Elementen aus G, also mindestens (i+1)r_F binäre Dimensionen. Folglich ist der erste Zuwachs c−n mindestens r_F.

Damit h≥4+n. Bei einem nichtnulligen Keil also h≥5, n≤2. Wenn h=5, dann n=1, r_F=1, c=2. Bei n=2 muss h=6 gelten; zwingend c=n+r_F, also genau c=3,r_F=1 (zwei F-abhängige binäre Richtungen) oder c=4,r_F=2 (F-unabhängig). Der Ausschluss n≥3 ist damit strukturell statt über das Maskenregister von ONB gewonnen. Eine gemeinsame Keilebene fällt nach dem übernommenen Ebenensatz K(A,B); bei n=1 müssen folglich beide Y nichtnullige Keile mit verschiedenen binären Normalen haben. Normierung siehe §5.

[H] **Satz NK6, genaue Hängestelle für h=6.** In diesem Fall gilt

    ell=4+k₂,   l∈{1,2},   a≥1+3k₂−l,
    3k₂−a≤l−1.

Denn PH liefert 25−a≤24−3k₂+l; bei l=0 unerfüllbar. Die Tafel gibt die vollständige ganzzahlige Schnittgrenze:

| k₂ | l | a mindestens | a höchstens | verlorene Kreuzklassen höchstens |
|---:|---:|---:|---:|---:|
|0|1|0|0|0|
|0|2|0|0|0|
|1|1|3|3|0|
|1|2|2|3|1|
|2|1|6|6|0|
|2|2|5|6|1|

Bei l=1 ist B^E_U=S_U=ker(A⊗U→V_U) (aus der Dimensionsgleichheit). Bei l=2 und a=3k₂−1 ebenfalls; bei a=3k₂ bleibt höchstens eine Richtung. 

[Ü/H] OST Satz 1′ (opus-14-3-h6-u-null-rest.md §4.2), K4 für alle Ω: E=B^E⊕⟨17 korrigierte Kreuzklassen e_i⟩, e_i=q_i⊗(x_i+y_i)+Σ_j label_{ij}ψ(Y_j), bei Inaktiven label=0. Das wird als Eingang genutzt, nicht erneut aus einem Register erzeugt. Der projizierte Quotient E/B^E→(A⊗U)/ℰ_E(B^E) hat Kernrang exakt 3k₂−a. Daher müssen im h=6-Fall die 17 **gemeinsam** gewählten Kreuzklassen im Auswertungsbild Rang mindestens 16 besitzen. Noch besser: wende unmittelbar den ungewichteten Keiloperator A⊗U→Λ²A⊗N an. Er tötet ℰ_E(B^E); die 17 resultierenden Keilspalten spannen V_U auf und haben exakt Rang 18−l (17 bzw. 16). Bei l=1 also volle Unabhängigkeit, bei l=2 genau eine Relation. Inaktive Spalten sind (q_i∧p_i)⊗ν_i für ν_i∈M_{p_i}∩M_{q_i}. Aktive Spalten kommen aus denselben gewichteten Keilen und den **gleichen** zwei Referenzrechten. Das ist eine endlichdimensionale Hülle von höchstens 18 Keilkoordinaten, ohne den physischen Rechtsraum nachzubauen.

Folgerung für ρ′=1: k₂≥1 (PR⁺), also muss h=6 sehr große gemischte Kerne in B^E liefern: a≥2 bei k₂=1, a≥5 bei k₂=2; letztere Bedingung ist stärker als die bloße F-Abhängigkeit der Keile. Bei l=2 zusätzlich κ≥9, und r≤12−κ+k aus ORR. Bei l=1 müssen bei allen n die Punktträgerbedingungen aus §2 erfüllt sein. Dies trifft die alten r=2/3-Reste gemeinsam, entscheidet sie aber nicht.

## 4. Ansatz 2: VP mit den tatsächlich gehobenen Relationen

[H] VR/VP lassen sich unverändert mit einer **gewählten** rang-eins-erzeugenden Fasersumme (nicht notwendig den maximalen Fasern von R) herleiten. Die Summenabbildung der gewählten Fasern ist surjektiv auf R. Für eine Quotientierung π gilt wie in Defektkern §2:

    η=dim R_K−dim S_K=s_Q−r_Q−χ=b+p,
    r_R≥r_Q+R₂(dim K)+p−b.
    Somit s_Q≥2r_Q+R₂(dim K)−r_R+χ.

Dabei S_K ist jetzt die Summe der Kerne der gewählten Fasern, nicht notwendig aller Rang-eins-Elemente von R_K. Jede fehlende reine Zielklasse kann mit zwei Produkten ergänzt werden; das ist der Grund für VP mit dieser Wahl.

Wähle die beiden Paarkopien *aller* gesättigten reinen Punktgruppen und die 19 Nichtpaarglieder. Die Fasern haben zusammen Dimension 2(β+ρ′)+19: innerhalb eines linken Typs kommen die beiden reinen Farben über unabhängige innere Rechtsrichtungen; die übrigen 19 sind modulo P_a unabhängig. Da dim R=69, hat ihre Relationensumme Rang 2ρ′. Bei ρ′=1 sind es genau die beiden Kopien von Σ_P P⊗w_P=0; die beiden Kopien haben disjunkte linke Typmengen. Für π=ℰ bleiben beide wegen α≠0 nichtnullig, daher **χ=2ρ′** exakt (nicht nur ≥2).

Wenn die Keilabbildung der beiden Klassen nach Projektion injektiv bleibt (insbesondere bei n=1 und zwei verschiedenen nichtnulligen Normalen), sei k_sum=Σ dim(W′_{c,P}∩K₂), ρ_Q die Summe der reinen Punktrelationsränge in den projizierten Farben, und loss der zusätzliche Dimensionsverlust der 19 Nichtpaarglieder innerhalb der einzelnen projizierten linken Fasern. Es gilt

    s_Q=2(25+ρ′−k_sum)+19−loss,
    r_Q=3u_U+25+ρ′−k_sum−ρ_Q+2,
    ρ_Q=ρ′+f_B−k_sum.

Die erste Gleichung benutzt die Direktheit der beiden inneren Rechtsrichtungen je linker Form. Die zweite folgt aus τ(A⊗U)⊂R_Q, den projizierten reinen Pfaden und den zwei erhaltenen Labelrichtungen. Die dritte folgt durch Vergleich der Summe der projizierten Gruppendimensionen mit dem Bildrang der reinen Farben, d.h. 25−f_B.

Einsetzen, mit r_R=69 und χ=2ρ′, ergibt

    loss ≤ 2ρ_Q − (R₂(k₂)+6u_U−84+2ρ′).       (VP6)

Bei ρ′=1, k₂=1: 2ρ_Q−loss≥2, bei ρ′=1, k₂=2: ≥1. Insbesondere bei k₂=1,f_B=0 ist ρ_Q≤1, also loss=0 und ρ_Q=1. Auch wenn f_B=1 und k_sum=0, beträgt loss höchstens zwei. Hier darf der gemischte Schnitt a **nicht** anstelle f_B eingesetzt werden. Dies ist der Rangtest für die tatsächlichen 19 Nichtpaarglieder, nicht für die Gesamtheit aller erlaubten Schlüssel.

[N] Positivprobe am ursprünglichen 79er (m=16), vollständiger unabhängiger Brent-Test auf 192 Koeffizientenvektoren, Rang 79, binärer Transporterraum Dimension 5, U Dimension 15, h=5, v=15, b_U=30, D_N^U=0. Skalare Auswertung auf eine H-Richtung: Quotientenbreite 3, r_Q=15, s_Q=16, χ=0, dim S_K=63, b=1,p=0, η=1. VR und VP stimmen, VP mit IH=65 ist scharf. Das ist erneut die Gegenprobe gegen direkte Rangabspaltung b=0. Der 79er hat nicht die H6-Eingänge; er prüft die allgemeinen Identitäten.

## 5. Ansatz 3: DK und T_hat in den kleinsten h=5-Kernen

[H] Bei h=5 folgt n=1; C=⟨ε₀γ,ε₁γ⟩. Verschiedene binäre Normalen der beiden Y lassen sich als 1,2 schreiben (Bitnotation), Nullfarben als (0,0) oder (0,1), Y-Punkte als (2,1),(2,4),(4,1),(4,4). Begründung: die beiden Normalen sind unabhängig, ihr Stabilisator vertauscht die übrigen beiden Punkte in jeder Ebene; Farbwechsel und entsprechender ε-Basiswechsel normieren die Nullfarben. Die Normalenbedingungen und die gemeinsame Rekonstruktion des Keilvektors N_b für jeden Schlüssel werden ohne F-Abhängigkeitshülle getestet. DK: L=Ann U injiziert durch Restriktion nach (A⊗C)* und freie Koeffizientendimensionen können abgetrennt werden. Das ist ein Bildraumquotient, keine Abspaltung von Produktfaktoren.

### 5.1 Bedingter Niedrigschnitt a≤1 (k₂=1) bzw. a≤3 (k₂=2)

Dies ist eine **zusätzliche** Voraussetzung. Es ist möglich, dass sie für echte H6 folgt; Lemma S allein reicht dafür nicht (§3).

[H] Für k₂=1, ell=2, b_U≥24, gibt es eine Rang-eins-Basis von L. Folgende kurze Klassifikation ersetzt eine Aufzählung aller Zweiräume in 15 Dimensionen. Schreibe s_L für die Dimension des Spanns aller Koeffizientenformen der Zeilen von L und l_P=dim eval_P L. Die einzige Relation der sieben Fanoquadrate ist deren Gesamtsumme; folglich

    b_U = 6h−Σ l_P+s_L.

Denn dim M_P=h−l_P, die Relation hat den gemeinsamen Koeffizientenkern der Dimension h−s_L. Bei ell=2 sei n_i die Anzahl der P mit l_P=i. Dann b_U≥24 äquivalent zu s_L+2n₀+n₁≥8. Außerdem gilt

    3n₀+n₁=Σ_{Z∈L∖0}(2^{3−rank Z}−1).

Für die Rangtripel (2,2,2),(2,2,3),(2,3,3),(3,3,3) erhält man s_L≤4,4,5,6 und die rechte Summe 3,2,1,0, also jeweils <8. Bei genau einer Rang-eins-Zeile und den Tripeln (1,3,3),(1,2,3) gilt ebenso s_L+3n₀+n₁≤7. Bei (1,2,2) gilt s_L≤3, Summe=5. Gleichheit würde s_L=3,n₀=0 benötigen. Dann ist die Koeffizientenform der Rang-eins-Zeile unabhängig vom Zweierraum der anderen; damit die Summe Rang zwei hat, muss die linke Form der Rang-eins-Zeile im linken Zweierraum liegen. Es gibt also einen gemeinsamen nichtnulligen Nullpunkt, n₀≥1. Widerspruch. Übrig Rang-eins-Basis: entweder gleicher Koeffizient (Punktträger, b_U=25) oder unabhängige Koeffizienten (zwei Ebenen, b_U=24).

[H] Für k₂=2, ell=3, b_U≥22, PH liefert l≥1 und ell≥2l liefert l=1. NKern gibt T=⟨P⊗ζ⟩. Daher L enthält den Punktblock P^⊥⊗ζ. Sei Z die dritte Zeile, r_Z Rang ihrer Koeffizienten mod ζ, e=1 falls die projizierte Zeile an P nichtnull ist, e′=1 falls Z(P)≠0. Ein direktes Abzählen ergibt Σ l_P=6+8−2^(3−r_Z)−e+e′ und s_L=1+r_Z. Damit

    b_U=17+2^(3−r_Z)+r_Z+e−e′.

r_Z=0 wäre der gesamte Block A*⊗ζ, widerspricht vollem N; r_Z≥2 liefert höchstens 21. Also r_Z=1,e=e′. Nach Addition der beiden Punktzeilen und gegebenenfalls dem Ersatz der neuen Koeffizientenform η durch η+ζ wird die dritte Zeile Rang eins. Somit Punkt plus Ebene auf unabhängigen Koeffizienten, b_U=22.

[H] Normalform: jeder Koeffizient ζ der Rang-eins-Blöcke hat nichtnullige Restriktion auf C, da L→(A⊗C)* injektiv. Bei zwei unabhängigen Koeffizienten mit verschiedenen Restriktionen kann die äußere Basis so ergänzt werden, dass beide auf C liegen (d=2); bei gleicher Restriktion bleibt eine zusätzliche Koordinate (d=3). Bei einer einzigen Form d=2. Die restlichen 5−d Koordinaten sind frei und fallen aus dem Kerntest. Die Normierung ist vollständig für diese Struktur, nicht notwendig ohne Duplikate modulo allen Symmetrien.

[N] `model.py` zählt 322 Zweizeilen- und 350 Dreizeilenkerne, jeweils mit Farb-/Ankerlagen. Für jeden: reine Erzeugung, voller Koeffizientenspann, S_U, maximal zwei unabhängige Klassen je linker Ω-Matrix, beide Y realisierbar, gemeinsame Zielrauminklusion und KM auf dem Kern. 54 bzw. 5 bleiben. `pointbudget.py` bildet die wirklichen Minimalnormalenräume Ann_U(W_n^U) (freie Tensorblöcke tragen null bei). Alle 59 genügen der lokalen Schranke i_n.

### 5.2 Gemeinsamer dualer Abschluss, nicht unabhängige Normalenquotienten

[H/N] `join.py`/ `joint.py`: In jedem Normalenblock mit Dimension d_n wird eine Injektion der bekannten Minimalnormalenformen gewählt und mit den lokalen Y-Rechten und Ω-Klassen abgeglichen. Der alte Normalenrelationsabschluss C (Code aus Teil V / Defektkern) erhält die bekannten gemeinsamen Relationen als Startwerte. Dann baue ich einen einzigen Quotienten formal aus U_core⊕(⊕X_n). T_hat enthält nicht nur die Normalenrelationen, sondern alle Identifikationen der bekannten Formen aus U_core*. Jeder Schlüssel bzw. jedes Y hat zwei affine rechte Liftfasern. Für jedes Paar zulässiger Fasern enthält sein Produktsummenspann den Basisvertreter und die beiden linearen Differenzspannen. Für reine Paare und Inaktive werden dieselben Normalenmasken benutzt.

Bezeichne den aktuellen Quotienten X'=Ann T_hat, R'(T_hat) den so maximal erlaubten Produktspann, samt den zwei Labelkoordinaten. Notwendig ist τ(A⊗X'_wirklich)⊂R'(T_hat). Bilde die drei Karten x↦τ(a⊗x) mod R'(T_hat); addiere deren Dualzeilen zu T_hat. Jede neue Zeile verschwindet auf dem wirklichen X', also ist die Iteration monoton. Blockinjektion, Projektion auf U_core, Existenz der Y und Schlüsselkapazität werden bei jedem Schritt verlangt. Bei Stationarität prüft das Programm die Zielrauminklusion noch einmal direkt. Ein stationärer Punkt ist ein Modell dieser **Lockerung**. Er muss weder eine konkrete Faktorliste haben noch den tatsächlichen Inaktivcode, die Originaldimension oder PR⁺ besitzen.

[N] Vollständige kleine Tafel je erforderlicher aktiver Zahl (die Zahl der Kern-/Ankerformen ist nicht die Zahl der ursprünglichen Profile). Die Spalten Dmax bei 5,6,… sind Obergrenzen in der Lockerung, nicht wirkliche H6-Werte.

| k₂ | Form | Nullfarben | Anzahl | max. a_Ω | Dmax bei a_Ω=5,…,Kap |
|---:|---|---|---:|---:|---|
|1|Punkt|gleich|4|12|6,6,6,6,5,4,3,3|
|1|Punkt|verschieden|2|12|6,6,6,6,5,5,4,4|
|1|2 Ebenen|gleich|48|8|5,5,5,4|
|2|Punkt+Ebene, d=3|gleich|2|6|6,5|
|2|Punkt+Ebene, d=2|gleich|2|9|6,6,6,6,5|
|2|Punkt+Ebene, d=3|verschieden|1|5|6|

Alle 59 Formen bestehen bei Kapazität fünf. Jede Tabellenzeile kommt aus den gemeinsam gewählten Normalen und Zielrechten. `joint.txt` gibt für jeden Bedarf eine stationäre Zeugenform (Dimensionen, Annulatorzeilen und Rang), `aggregate.txt` die Tafel. Bei k₂=2, d=3, gleich-null, a_Ω=6 zwingt D_N≤5; die bekannten Minimalnormalen haben sogar D_N^U=5. Damit bei ρ′=1,r≥2 und a≤3 nur κ=11,k=1,r=2 in dieser Unterklasse. Bei verschiedener Nullfarbe fällt r≥2 (κ≥12). Bei d=2, k₂=2 bleiben κ≥8, r≤12−κ+k. Bei k₂=1, 2 Ebenen bleiben κ≥9, r≤12−κ+k. Zur r/t-Abdeckung muss MPreis mit dem wirklichen Δ und G′_in hinzugenommen werden; ich benutze ihn nicht als vollständigen Ausschluss. Der Rest bei kleinem a ist bedingt; bei größerem a trägt die Rangklassifikation nicht.

### 5.3 Unbedingter Fall h=5,k₂=0; sowie skalare VP-Gegenprobe

[N] `h5injective.py` prüft alle DK-Einzeilenkerne einschließlich außenliegender Formen (q≤3), ohne PR⁺. Alle L_C von Dimension eins, alle Unterräume des Hebungsspaltenquotienten G/I, jeweils die vier Ankerlagen. Nach S_U≥25, den lokalen Keil-, Ziel- und Minimalnormalentests bleiben 300 gleiche und 248 verschiedene Nullfarbenformen (Kapazitäten 9 bis 18, siehe Ausgabe). Somit keine Entscheidung dieses Falles. Hier ist ρ′=0 notwendig. Für k₂=1 mit a>1 bzw. k₂=2 mit a>3 wird die bedingte Tafel aus §5.1 nicht verwendet.

[N] `pointvp.py`: für die elf Punktträgerformen aus §5.1 projiziere auf den betreffenden eindimensionalen Punktkoeffizienten. Die sieben möglichen nichtleeren Farbmengen am Trägerpunkt, die zwei Y und die gleichzeitigen Ω-Schlüssel (höchstens zwei je Linksmatrix) werden getestet. Alle Inaktiven verschwinden in diesem Punktquotienten, weil ihre beiden verschiedenen Punkte nicht gleichzeitig zur einzigen sichtbaren Richtung gehören. Im Fall ρ′=1 verschwindet auch die rohe gehobene Relation, denn P⊗α∈U für alle P, also ist der Punktkoeffizient auf α null. Hier χ=0, und IH_13 liefert s_Q≥2r_Q−4. Der Test lässt Modelle. Beispiel k₂=2,d=3, L=(365,8,1), Nullfarben gleich, Anker (2,1): sechs aktive Schlüssel (3,4,3),(4,3,3),(4,5,2),(4,6,1),(5,4,2),(6,4,1) sowie die zwei reinen Farben 0,1 ergeben im Punktquotienten r_Q=8 und s_Q=12. Zielinklusion geprüft. Dies ist weder ein vollständiger H6 noch ein Gegenbeispiel zu VP; es zeigt die genaue Grenze der isolierten eindimensionalen Preisrechnung.

## 6. Prüfung der Vollständigkeit des Ansatzes

[H] Alle Schlüsse aus PH, NKern und NK6 gelten für beide Werte ρ′=0,1 **unter den ausgewiesenen Rahmenbedingungen**. Sie setzen weder die Ordnung r der Inaktiven noch eine konkrete Zeile voraus. Sie schließen alle größeren Koeffizientenspanne und alle n≥3 aus. Die bislang getrennten n=2-Fälle müssen jetzt gemeinsam in einem sechsdimensionalen Koeffizientenspann liegen und dieselbe beinahe injektive Keilspaltenbasis erfüllen. Damit ist der in V §8 bei getrennten Kanälen noch vorhandene Spielraum deutlich präziser, aber NICHT vollständig ausgeschlossen.

Case distinction: vollständig ausgerichtete (binäre) Lagen werden nicht erneut gerechnet (Opus OHR, binärer Teil). Eine nur gemeinsame nichtnullige Keilebene ist nach Satz K(A,B) bei m≤14 nicht möglich. Die in §5 geprüften Kerne beziehen sich auf n=1; bei n=2 werden bewusst keine Ein-Kanal-Kapazitätswerte übernommen. Insbesondere dürfen die 54/5 Modelle nicht als vollständiger H6-Rest gezählt werden. 
[Ü] Für ρ′=1 bleiben frühere Ausschlüsse von IV/V/Opus bestehen, je mit deren ausdrücklich genannten Eingängen (Fall I insbesondere nicht pauschal ohne OGL K). Für ρ′=0 ist κ=12 bereits in OUNa ausgeschlossen; die übrigen nichtbinären Lagen werden hier nicht als entschieden ausgegeben.

## 7. Rest und nächster Schritt

| Rest | notwendige Struktur | genauer fehlender Test |
|---|---|---|
| h=6, n=1 oder n=2, alle k₂ | l=1 oder2, a≥1+3k₂−l, s. §3; ein bzw. zwei Punktkanäle im gemeinsamen Keilannulator; bei l=2 κ≥9, D_N=6 und P+Q=P₁+P₂ | 17 korrigierte ungewichtete Keilspalten müssen gleichzeitig Rang 18−l haben; gemeinsame gewählte Y, tatsächliche Inaktivklasse und VP6-Verlust |
| h=5, n=1, k₂=0 | ρ′=0, 548 kleine Kern-/Ankerlagen | wirkliche freie Koeffizientenkanäle, gemeinsame Kreuzbasis |
| h=5, n=1, k₂=1/2, a≤1/3 | 54/5 Formen, §5.2, mit Kapazität und D_N je Bedarf; bei ρ′=1 r≤12−κ+k, alte r/t-Grenzen | gemeinsamer Punkt-/Inaktivcode und Rangverlust VP6, nicht nur τ-Inklusion |
| h=5, n=1, k₂=1/2, a>1/3 | zusätzlich a∈{2,3} bzw. {4,5,6}, ell=2/3; b_U≥25−a; DK-Einschränkung L→(A⊗C)* injektiv; NKern | Klassifikation der übrigen dualen Zeilen und gemischter Summenschnitt |

[H] Das ist eine Strukturbedingung, kein Register. Für ρ′=1, Fall II gilt weiter 1≤t≤r≤12−κ+k, k∈{0,1}, e≥r−t und MPreis D_N≥−2−7k+Δ+4−2^(3−t). Die neuen Dmax-Werte können mit diesen Ungleichungen verwendet werden, ohne j als Index aufzulisten. In den Fällen mit a>1 (k₂=1) bzw. a>3 (k₂=2) oder h=6 wäre es falsch, die Niedrigschnitt-Rechenreduktion aufzuzwingen. 

[V] Nächster Angriff: statt eines neuen H6-Zeilenregisters die tatsächlichen 17 Keilspalten in V_U wählen, mit deren einziger bzw. keiner Rohrelation. Die zwei Punktkanäle bei l=2 geben zwei gekuppelte Skalarquotienten in einer festen Zweierbreite; die fast injektive Kreuzbasis muss in *beiden zugleich* gelten. Wenn einer der Punktkanäle im Ausgabebasiswechsel verschwindet, ist dies eine der höchstens einen Verlustdimensionen aus NK6. Für h=5 ist der zusätzliche Summenschnitt a der entscheidende Parameter. Ein kurzer Satz, der a aus dem gemeinsamen T_hat und dem Farbdirektheitsmaß stärker begrenzt, würde viele der bisherigen lokalen Tests ablösen.

[V] Übertragung: PH/NKern/VP gelten unabhängig von m und der Zahl der Keilkanäle. Für u>0, π′=2 oder π′=3,4 ist die allgemeine Schranke D_N≤4(π′−u)+6u aus der Normalenrechnung zu benutzen, k_H kann kleiner sein und C⊂N muss neu geprüft werden. Keine dieser anderen Tupel wurde hier untersucht. 

## 8. Reproduktion

[N] Programme und Referenzen im ZIP. Python 3 Standardbibliothek, kein Netzwerk, keine fremden Berichte und kein Zeilenregister. `run.sh` verwendet POSIX sh, setzt nur für die eigenen Modulimporte den Paketpfad, berechnet alle Ausgaben erneut und vergleicht byteweise. Die 79er-Faktordatei ist aus dem bisherigen eigenen Prüfpaket übernommen (Brent neu geprüft). `core.py`, `ledger.py`, `duals.py`, `quotprice.py`, `closure.py`, `glue.py`, `normal.py` sind die eigenen bisherigen Routinen, neue Tests in den übrigen Dateien. Die Rechnungen sind keine Lean-Zertifikate. Gegenproben: fehlende reine Erzeugung, falsche Summenschnittübertragung, 79er mit b=1, konkreter Punkt-VP-Zeuge. Voller Lauf: `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh`, 73,765 s Wandzeit, Rückgabecode 0; alle sieben Referenzdateien identisch. Siehe LAUF.txt und verification.txt.
