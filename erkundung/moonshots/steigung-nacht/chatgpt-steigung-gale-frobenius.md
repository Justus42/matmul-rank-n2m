Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff X: Gale-Dualität, Fano-Frobenius und ein neuer Preis für Punktrelationen

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand des Nachtangriffs [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Repo nur lesend. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Kein Lean-Lauf, keine Statussetzung, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Gale-Frobenius-Satz:** Der cokernige Modul der Ω-Geradenauswertung hat bei unabhängigen Klassen ab Grad 3 konstanten Hilbertwert, exakt die Summe der lokalen Punktrelationsdimensionen. | H/N | Beliebig breite binäre Verfahren |
| Grad 2 ist exakt lokaler Punktrelationsrang plus gemeinsame Punktdimension und höchstens Klassendefekt. Bei unabhängigen Klassen und fehlendem gemeinsamen Punktraum ist jeder quadratische Gale-Relationskanal rein punktlokal. | H/N | Auch ohne Straffheit |
| **Neuer allgemeiner Syzygienpreis** e≥δ−a+g₂+σ₁−τ, wobei δ gesamter Ω-Punktrelationsüberschuss, a gemeinsamer rechter Punktraum, g₂ neue quadratische Geradensyzygien, τ≤σ_Ω≤σ₁. | H/N | Keine Annahme einer festen Breite |
| In minimaler straffer Gegenbreite gilt a=0, also e≥δ+g₂. Insbesondere kostet der bislang freie affine β-Relationsrang mindestens ebenso viel im linearen Syzygienraum. | H/Ü | Minimale Gegenbreite α<5, straff |
| **m≥10k+2e+2l+s+g₂** im straffen minimalen Fall (l fehlende Ω-Breite, s fehlender Ω-Pfadspann). Bei e≥k/2 bereits m≥11k. Beim 79er ist die neue Zeile scharf: 16=10+4+2. | H/N/Ü | Nicht unbedingte Körpertrennung |
| In nichtstraffen minimalen Gegenbreiten gilt eine analoge Preiszeile mit κ, θ und ξ; ihre sichere Einsetzung verbessert den Nacht-LP-Wert derzeit nicht. | H/Ü/N | Allgemeine Fehlerlage |
| Weitere Gegenproben: echte 77er-Darstellung mit drei verdrillten Transportern, aber nur acht unabhängigen Zeilen; echter Paarergänzungszeuge mit innerem minimalem Pencil-Index 2. | N | Nicht minimal; widerlegen zu einfache universelle Abkürzungen |
| Keine neue unbedingte Steigungszahl. | Grenze | Nachtwert bleibt 4317539/882847; exakte Steigung offen |

**Urteil zuerst.** Ich habe die dualen Pfadrelationen diesmal als Modul auf den sieben Fano-Geraden betrachtet. Ein Frobenius-Trick isoliert die verschwindende Kubik jeder einzelnen Geraden. Das ergibt eine exakte Hilbertformel, keinen weiteren kleinen Fallkatalog. Daraus folgt der bisher fehlende Zusammenhang zwischen dem affinen Punktrelationspreis β und den echten linearen Syzygien e. Er verbessert die straffe Schranke einschließlich der nicht punktdirekten Fälle. Die allgemeine nichtstraffe Lücke ist groß genug, dass noch keine bessere Dezimalstelle der unbedingten Steigung beansprucht wird.

## 1. Die Gale-Geradenauswertung [H]

Notation aus VIII/IX. V=F₂³, X=F₂^m, Ω die Stellen linken Rangs zwei, o=|Ω|. Die beiden linken Spalten p_t,q_t sind unabhängig. L_t=span(p_t,q_t), v_t=p_t×q_t. Die linearen rechten Auswertungen auf L_t heißen R_t(p_t)=x_t, R_t(q_t)=y_t (mit dem Farbjoker J wie im Fable-Wörterbuch). Rechtsrang zwei ist zunächst nicht nötig.

Setze

    W=span(x_t,y_t:t∈Ω), w=dim W, l=m−w;
    D_Ω=span(P⊗R_t(P): t∈Ω, P∈L_t), d_Ω^path=dim D_Ω;
    W_P=span(R_t(P): P∈L_t), w_P=dim W_P;
    a=dim ∩_P W_P, δ=Σ_P w_P−d_Ω^path.

Das Symbol d_Ω^path ist ein Pfadrang, NICHT Fables Profilparameter d_Ω. Schreibe im Folgenden kurz d_p für d_Ω^path. Der lokale Punktrelationsrang ist

    L_0=Σ_P (|{t:P∈L_t}|−w_P) =3o−Σ_P w_P.

Die sieben P spannen V; D_Ω=Σ_P P⊗W_P. δ ist die Kerndimension dieser Summenabbildung, also die gesamte nichtpunktlokale Pfadrelation auf Ω. Es wird nicht angenommen, dass die sieben Punktspannen direkt sind.

Klassenabbildung speziell auf Ω:

    C_Ω:F₂^Ω→(V⊗W)/D_Ω, e_t↦[p_t⊗y_t]=[q_t⊗x_t].
    σ_Ω=dim ker C_Ω.

Die tatsächlichen Klassen modulo V₀ haben Defekt σ₁≥σ_Ω, und nach Brent spannen sie E/V₀. Unabhängige Klassen (*nicht* Unabhängigkeit von sämtlichen rechten Zeilen) bedeuten σ_Ω=0. In Straffheit σ₁=0.

Sei S=F₂[v₁,v₂,v₃], S_j die homogenen Polynome vom Grad j. Eine lineare Form auf W mit polynomialen Koeffizienten F(v)∈W*⊗S_j kann auf sämtlichen Ω-Geraden ausgewertet werden:

    A_j:W*⊗S_j → ⊕_{t∈Ω} S_{j+1}(L_t),
        F↦(F(P)·R_t(P))_t.                         (A)

Die Zielfunktionen sind echte homogene Polynome auf der jeweiligen 2-dimensionalen Ebene, nicht nur ihre drei binären Auswertungen. Setze K_j=ker A_j, G_j=coker A_j. Diese entstehen als Grade von S-Moduln, da die Abbildung S-linear ist.

Warum Gale: Bezeichne R:F₂^{2o}→W, die beiden formalen Koordinaten pro Stelle gehen in x_t,y_t; sein Kern hat Dimension b=2o−w. Das duale Quotientensystem erzeugt b formale Variablenzeilen X'_t,Y'_t∈(ker R)*. Wähle auf L_t die Koordinaten ^p_t,^q_t (p-Koordinate, q-Koordinate), fortgesetzt auf V, und die Normalenform v_t. Die Modulkomponente ⊕ S_{j+1}(L_t) entspricht für jede Stelle zwei Generatoren e_{t,1}, e_{t,2} im Grad0 mit Relationen

    v_t e_{t,1}=v_t e_{t,2}=0,
    ^q_t e_{t,1}+^p_t e_{t,2}=0.

Map e_{t,1}↦^p_t, e_{t,2}↦^q_t. Auf der Ebene sind die beiden unabhängigen linearen Koordinaten teilerfremd; die einzige Syzygie ihres Ideals ist die soeben angegebene. Das erklärt die Gale-Dualität: G ist das durch diese Relationen präsentierte Modul auf den dualen Zeilen X'_t,Y'_t. Dieses Modul hat im Allgemeinen NICHT dieselbe Hilbertfunktion wie der bloß aus den Normalrelationen v_t⊗X'_t, v_t⊗Y'_t gebildete Modul. Bei unabhängigen Klassen sind die dritten Relationen bereits aus den Normalrelationen ableitbar (folgt auch aus dem Klassendual in §2).

## 2. Frobenius isoliert die verschwindende Kubik jeder Geraden [H]

### 2.1 Auswertung an den sieben Punkten

Auf einer binären Zweiebene hat das nichtnullige homogene Polynom

    p q(p+q)

genau die drei binären projektiven Punkte als Nullstellen (p,q hier die beiden Koordinaten). Jedes homogene Polynom, das dort verschwindet, ist durch dieses Produkt teilbar. Für Grad d+1≥2 ist die Auswertung an den drei Punkten surjektiv (die drei quadratischen reinen/mischten Monome haben unabhängige Auswertungen).

Definition E_{j,P}: am Punkt P besteht der lokale Zielraum aus einem Skalar pro Stelle t mit P∈L_t. Die Projektion der Eingangsrelationen aus (A) hat dort den Spann der Auswertungen x*↦(x*(R_t(P)))_t von Rang w_P. Über alle sieben Punkte ist der Rang der gemeinsamen Evaluationsabbildung

    rank Σ_P P^[j]⊗W_P,

wobei P^[j] sämtliche Monomwerte vom Grad j bezeichnet. 

- j=1: Rang d_p.
- j=2: sieben quadratische Punktvektoren spannen einen Sechserraum mit einziger Relation Σ P^[2]=0. Daher Rang Σ w_P−a.
- j≥3: die sieben Punktvektoren sind unabhängig. Für j=3 enthält der Monomraum als Auswertungen die Funktionen P_i, P_iP_k, P₁P₂P₃. Die sieben nichtkonstanten quadratfreien Monome sind auf den sieben nichtnulligen binären Punkten unabhängig (zeta-Matrix nach Trägermengen). Für höhere j kann jedes dieser Monome durch Wiederholen einer vorhandenen Variablen auf homogenen Grad j gebracht werden, ohne seine binären Werte zu ändern.

Somit gilt für die punktweise cokernige Dimension j=2 genau L_0+a, für j≥3 L_0. Für j=1 ist die Auswertung je Gerade sogar ein Isomorphismus; \dim G₁=3o−d_p.

Es bleibt zu kontrollieren, wie viele Polynome innerhalb des Geraden-Zielraums an allen Punkten verschwinden, ohne aus der Eingangsabbildung zu stammen.

### 2.2 Klassen-Dualisierung

Sei λ∈(ker C_Ω)^⊥. Wähle F_λ:W→V* als Klassenfunktional, das die Pfade D_Ω annihiliert und auf p_t⊗y_t genau λ_t ergibt. Dies existiert aus der Definition des dualen Bildes von C_Ω.

Auf L_t×R_t(L_t) ist die resultierende Paarung

    P·F_λ(R_t(Q)) = λ_t det_t(P,Q),

wobei det_t(p_t,q_t)=1. Denn die drei diagonalen Pfadwerte verschwinden, und die zwei gemischten Werte sind gleich der Klasse λ_t. Dies gilt bilinear auch bei Körpererweiterung.

Jetzt die entscheidende neue Rechnung: Wähle als quadratische Eingangsform

    F(v)(x) = v^[Frob2] · F_λ(x),
    v^[Frob2]=(v₁²,v₂²,v₃²).

Auf L_t schreibt sich P=sp_t+tq_t. Da p_t,q_t binär sind, ist P^[Frob2]=s²p_t+t²q_t und daher

    A₂(F)_t = λ_t det_t(P^[Frob2],P)
            = λ_t s t(s+t).                        (FG)

Das ist die verschwindende Kubik auf genau den drei Fano-Punkten der Geraden. Kein zusätzliches Koeffizienten-Matching. Die λ-Liste läuft einen Raum von Rang o−σ_Ω durch. Bei unabhängigen Klassen kann also jede einzelne Kubik ohne jede Störung der anderen Geraden isoliert werden.

Für beliebige Grade j≥2 multipliziere diese Formen mit (S_{j-2}). Jedes Polynom vom Grad j−2 auf einer gegebenen L_t besitzt eine globale Fortsetzung. Wähle o−σ_Ω Pivotstellen der λ-Auswertung. Zu jeder solchen Stelle gibt es eine λ, die auf ihr 1, auf allen anderen Pivotstellen 0 ist. Durch Multiplikation eliminieren wir daher sämtliche verschwindenden Polynome an den Pivotstellen, wobei nur die höchstens σ_Ω übrigen Geraden beeinflusst werden. Ihre jeweiligen Räume verschwindender Polynome haben Dimension j−1.

### 2.3 Exakte Hilbertformel

Zusammen mit §2.1 folgt:

    dim G₀ = 2o−w,
    dim G₁ = 3o−d_p,
    dim G₂ = L_0+a+τ,   0≤τ≤σ_Ω≤σ₁,                (HG)
    dim G_j ∈ [L_0,L_0+(j−1)σ_Ω] für j≥3.

Bei σ_Ω=0 gilt ab Grad3 exakt G_j von Dimension L_0; im Grad2 genau L_0+a. Der ganze Gale-Relationsraum im dualen Grad j≥3 identifiziert sich dann mit der direkten Summe der lokalen rechten Relationräume an den sieben Punkten, im Grad2 ebenfalls falls a=0.

Geometrisch [H, optionale Lesart]: Nach Garbifizierung ist G bei unabhängigen Klassen ein reduzierter Wolkenkratzer-Modul an den sieben Fano-Punkten, mit lokalen Dimensionen |I_P|−w_P. Die explizite Frobeniuskubik begründet hier gerade **Reduziertheit**, nicht nur Trägerdimension null. Das ist erheblich stärker als eine generische Kroneckerzählung; die Hilbertformeln wurden oben elementar und ohne Garbentheorie hergeleitet.

## 3. Quadratische Syzygien der Geradenauswertung liefern einen neuen Preis [H]

Sei n_Ω die Dimension der auf W definierten gemeinsamen Transporter G:W→V, die auf sämtlichen Ω-Pfaden G R_t(P)∥P erfüllen. Ein homogener linearer Abschnitt des Auswertungskerns K₁ ist genau ein Funktional auf V⊗W, das D_Ω annihiliert. Also

    dim K₁=3w−d_p.

Multipliziere K₁ mit den drei Variablen zu K₂. Der Kern dieser linearen Multiplikation besteht aus den Tripeln F_i∈K₁ mit Σ v_i F_i(v)=0. Deren Koeffizientenmatrix ist alternierend (nullige Diagonale, gleiche Nebendiagonalen). Das ist exakt die Form F_i(v)(x)=e_i·(v×Gx). Weil die drei F_i auf allen Ω-Geraden die diagonalen Pfadwerte annihilieren, gilt P×G R_t(P)=0. Umgekehrt liefert jeder solche Transporter ein Tripel. Dimension dieses Syzygienkerns ist also n_Ω, ohne Bewegungsrahmen.

Sei g₂ die Dimension des Quotienten K₂/(S₁K₁), die Zahl neuer quadratischer Geradenkern-Generatoren. Wegen der Größe der Zielfunktion je Gerade und (HG):

    dim K₂ = 6w−4o + dim G₂
           = 6w−o−Σ w_P + a+τ.
    g₂ = dim K₂−3 dim K₁+n_Ω ≥0.

Somit die exakte Identität

    n_Ω = 3w+o−2d_p+δ−a−τ+g₂.                    (K2)

Das ist ein zusätzlicher, anders gebauter Hilbertpreis. Insbesondere kann eine große nichtpunktlokale Relation δ nicht kostenlos sein.

### 3.1 Übergang zu allen Pfaden (inklusive Y)

Sei n die Dimension des maximalen gemeinsamen Transporterraums aus VIII, κ=2m−dim V₀, e=n−3κ≥0. Die Transporter auf W haben 3l freie Zeilenkoordinaten bei Erweiterung nach X. Wähle eine Basisergänzung von D_Ω nach V₀ aus tatsächlichen Pfadgeneratoren; jeder zusätzliche Rang-eins-Pfadtensor verlangt höchstens zwei unabhängige lineare Bedingungen P×Gx=0. Daher

    n≥n_Ω+3l−2(dim V₀−d_p).

Mit o=m+κ+σ₁ und (K2) ergibt sich

    **e≥δ−a+g₂+σ₁−τ.**                          (GP)

Dies gilt für jedes binäre Verfahren; weder Straffheit noch Minimalität ist hier als Hilfseingang nötig. σ₁−τ ist nichtnegativ. In der tatsächlichen Minimalitätsargumentation können δ und a weiter bepreist werden.

[N] Prüfer gale_formula.py: tatsächlicher 79er (δ,a,σ_Ω,τ,g₂)=(0,0,0,0,2), e=2; beim wegkürzenden Gadget86 (1,0,8,6,2), e=5, hier Gleichheit in GP; der kontraintuitive nichtminimale 46er aus Nachtangriff IX hat (0,0,6,6,0), e=0. Alle Brent-Koeffizienten nachgelaufen. Gale-Hilbertwerte des 79ers: (18,20,20,20,20,20), bei zwei echten Blöcken verdoppelt. Für nichtstraffe Gegenproben sind die Werte gemäß (HG) nicht konstant, und der Defekt darf nicht verschwiegen werden.

## 4. Minimalität und die gemeinsame Punktdimension [H/Ü]

Benutze hier das Fable-Einsetzlemma aus Nachtbericht V: Für eine minimale Gegenbreite gegen R≥αm mit 3<α<5 gilt für jeden rechten Unterraum U' der Dimension j

    Σ_c dim(D_c∩(V⊗U')) ≤ (α−3)j + θ,
    θ=Σ_c dim D_c−dim Pfadtupelraum=ε−σ₃.

Zur Herleitung der Fehlerkonstante: Die Pfadtupelspanne liegt mit Kodimension θ in D₁×D₂×D₃. Ihre Schnittdimension mit (V⊗U')³ ist mindestens Σ dim(D_c∩V⊗U')−θ. Durch Quotientieren der rechten Breite gehen 3j Zielscheiben und zusätzlich diese Schnittdimension verloren (aus dem Produktspann eine Basis projizierter Produkte wählen; projizierte Zielscheiben im Kern des Pfadtupeloperators können durch echte Zielscheiben bereits im Spann subtrahiert werden). Die Gegenbreitenminimalität liefert die Zeile. Für U'=X folgt dieselbe Zeile direkt aus r<αm und dim Pfadtupelraum=r−3m. Kein zusätzlicher Einsetzsatz für nichtdirekte Farben vorausgesetzt.

Setze ξ=Σ dim D_c−dim V₀, wie in IX. Sei A=∩_P W_P, dim A=a; hier stammen die W_P aus Ω. Für h∈A wähle linear an jedem P eine Farbzerlegung

    h=Σ_c h_{P,c}, h_{P,c}∈W_{P,c}
    
mit W_{P,c} dem Spann der tatsächlichen Ω-Pfadwerte an diesem Punkt in dieser Farbe. Derartige lineare Sektionen existieren aus der Summenabbildung. Für jede der drei Koordinatenfunktionen P_i gilt

    Σ_P P_i P⊗h =0
    (denn Σ P_i P_j=0 über den sieben binären Punkten).

Also sind die Tupel ((Σ_P P_i P⊗h_{P,c})_c) in der gemeinsamen Farbrelationsfläche der Dimension ξ. Schneide A auf den gemeinsamen Kern dieser drei linearen Abbildungen; kostet höchstens 3ξ Dimensionen. Für jedes h im verbleibenden A^0 und jede Farbe c ist (P↦P_i h_{P,c}) somit eine Fano-Hamming-Relation (Σ P⊗Wert=0). Bekannt und direkt nachrechenbar ist, dass dieser Relationsraum die affine Form x₀+L P hat (Dimension4 pro Koeffizient: konstante Funktion und drei Koordinaten, siehe F5/2 in I). 

Die Funktion P_i h_{P,c} verschwindet für alle drei nichtnulligen Punkte der Ebene P_i=0. Eine affine Funktion, die an diesen drei Punkten null ist, hat dort auch Konstantenteil null (Summation der drei Werte); ihr linearer Anteil verschwindet auf der Ebene. Sie ist also genau P_i mal einem konstanten Vektor. Für die drei i müssen die Konstanten übereinstimmen, weil es Punkte mit je zwei Einsen gibt. Damit ist h_{P,c} für sämtliche sieben nichtnulligen P konstant in P, auf A^0. Schreibe die Farbbilder als A_c^0.

Sei U'=Σ_c A_c^0. Jede Farbe enthält V⊗A_c^0, und Σ_c A_c^0 enthält A^0. Die Einsetzzeile gibt

    3Σ dim A_c^0 ≤ (α−3)dim U'+θ
                 ≤ (α−3)Σ dim A_c^0+θ.

Also dim A^0≤Σ dim A_c^0≤θ/(6−α), und insgesamt

    **a≤3ξ+θ/(6−α).**                            (A0)

Besonders bei Straffheit ξ=θ=0 gilt a=0 (die gemeinsame Punktdimension verschwindet). In (GP) folgt dann **e≥δ+g₂**. Der nichtpunktlokale Pfadrelationsüberschuss kostet tatsächlich neue lineare Syzygien; der bisher freie β-Abzug aus IV ist damit kontrollierbar.

## 5. Einsetzen in die lineare Ω-Relationsschranke [H/Ü]

Die folgende Herleitung macht den Anschluss an Nachtbericht IV vollständig und lässt auch nichtstraffe Verfahren zu. Sei S_ext=⊕_{P,c} W_{P,c}, α₀:S_ext→D_Ω die Summenabbildung der Pfadtensoren P⊗x, β₀:S_ext→W die Summation der rechten x. Letztere ist surjektiv. Definiere

    β=dim β₀(ker α₀), 
    δ_col = Σ_{P,c} dim W_{P,c}−d_p.

Dann β≤δ_col. Es bestehen die ursprünglichen Punkt/Farb-Überlappungen ξ. Für jeden P sei R_P der Relationenkern der Summenabbildung ⊕_c W_{P,c}→W_P. Jeder P⊗R_P liegt im globalen Farbrelationskern der Dimension ξ. Daher

    δ_col−δ = Σ_P dim R_P ≤ (7/3) ξ.

Begründung des Faktors 7/3: wähle eine gemeinsame Basis für den Koeffizientenspann Σ R_P und je Punkt eine Echelonbasis. Für jede führende Koeffizientenkoordinate i ist die Zahl der zugehörigen Punkte höchstens 2^{r_i}−1≤7r_i/3, wobei r_i der Rang dieser Punkte in V ist. Tensoren verschiedener führender Koordinaten lassen sich unabhängig wählen, somit Σ r_i≤ξ.

Die Ω-Pfadtupel vor Tensorabbildung liegen in ker β₀, da R_t(p)+R_t(q)+R_t(p+q)=0. Folglich hat der Spann ihrer Summenbilder Rang höchstens

    dim α₀(ker β₀)=d_p−w+β.

Die Summenprojektion vom gesamten Pfadtupelspann hat Kernel höchstens ξ, deshalb hat der Ω-Pfadtupelspann Rang höchstens d_p−w+β+ξ.

Sei U_full der Raum echter Verfahrensrelationen auf Ω (Pfadtupel null). Aus der Zählung folgt

    dim U_full ≥ o−d_p+w−β−ξ.

Zusätzlich V₀+V⊗W=E, weil sämtliche Klassen aus Ω diese Quotienten erzeugen. Schreibe 

    s=dim(V₀∩(V⊗W))−d_p=dim V₀−3l−d_p≥0.

Damit

    dim U_full ≥ 2κ+σ₁+2l+s−β−ξ.

Jede solche Relation z hat nach dem binären Wörterbuch dieselben zwei gemischten Tensorwerte, also Σ z_t (p_t⊗R_t(q_t)+q_t⊗R_t(p_t))=0. Anwenden eines gemeinsamen Transporters auf die rechte Koordinate zeigt, dass sie zu sämtlichen drei normalen Transportermultiplikaten orthogonal ist. Deren gemeinsamer Rang ist nach VIII genau 3n. Folglich

    o≥3n+dim U_full,
    **m≥10κ+3e+2l+s−β−ξ.**                        (Pgen)

Dies ist IVs Punktrelationsschranke mit tatsächlicher maximaler gemeinsamer Transporterfamilie, allgemeinem κ und explizitem Farbfehler, nicht bloß ein straffes Profil.

Nun GP: δ≤e+a−g₂−σ₁+τ. Daher β≤δ+(7/3)ξ≤e+a−g₂−σ₁+τ+(7/3)ξ. Einsetzen ergibt

    **m≥10κ+2e+2l+s+g₂+σ₁−τ−a−(10/3)ξ.**       (PGP)

Insbesondere im straffen minimalen Fall κ=k, ξ=σ₁=τ=0 und a=0 nach A0:

    **m≥10k+2e+2l+s+g₂.**                       (Pstraff)

Beim 79er sind l=s=δ=0, e=g₂=2 und k=1; die Zeile lautet 16≥16 exakt. Das ist eine neue, typenfreie und von u_B unabhängige Herleitung dieses beobachteten Randes. Bei e≥k/2 (oder schon 2e+2l+s+g₂≥k) folgt m≥11k. Die bisherige Zeile m≥10k+3e−β aus IV hatte darin einen unkontrollierten β-Abzug. Im Rest e<k/2 kann der neue quadratische Preis g₂ helfen, aber seine ausreichend große untere Schranke ist noch offen.

Noch eine genaue Verschärfung in dieser Lage: Weil die drei D_c direkt sind, zerfällt δ exakt in die drei Ω-Punktrelationsränge. Die gesamte affine Hamming-Relation jeder Farbe projiziert injektiv auf ihren konstanten Anteil, sofern die Gegenbreite minimal ist: hat sie x₀=0, so gilt nach dem in V ausgeführten linearen Hamming-Dichtelemma mindestens 2 dim des Koeffizientenspanns an rechtlicher Unterbreite in D_c, unmöglich für α<5, θ=0. Die drei konstanten Bilder können sich schneiden, daher β≤δ. Das ist mit dem neuen e≥δ+g₂ verträglich, ohne zusätzliche Überlappungsannahme.

### 5.1 Nichtstraffe Lage und tatsächliche Grenze

Aus A0 und PGP folgt konservativ

    m≥10κ+2e+2l+s+g₂+σ₁−τ−(19/3)ξ−θ/(6−α).

Mit κ=k−θ+ξ ist dies

    m≥10k+2e+2l+s+g₂+σ₁−τ+(11/3)ξ
          −(10+1/(6−α)) θ.

Wird der Farbkopplungsdefekt θ sehr klein, gewinnt man auch außerhalb der Straffheit. Beim bisherigen allgemeinen LP ist θ aber nicht genügend eingeschränkt. Die Definitionen aus Fable [Randtyp §2](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/claude/fable-randtyp-steigung.md) und [Kopplungspreis §4](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md) geben

    ε=o−m−k=D+u,
    |Ω|=m+k+g+u+d_Ω+q, D=g+d_Ω+q,
    θ=ε−σ₃.

Hier ist d_Ω **der Profildefekt**, nicht der Pfadrang d_p aus diesem Text. Insbesondere wäre es falsch, ε≤d zu setzen; d_Ω≤d ist die tatsächliche übernommene Schranke. κ≥k−ε, nicht allgemein κ≥k. An der VII-Ecke ist ε/k≈0,2513. Mit θ=ε kann die Zeile PGP den alten unbedingten LP-Rand nicht ausschließen. Eine neue allgemeine bessere Steigungszahl wird deshalb nicht behauptet.

## 6. Zwei weitere Prüfsteine gegen plausible Abkürzungen [N]

Diese Tests sind nicht Teil der Herleitung GP, sondern verhindern zwei falsche Wege zur Erhöhung von κ oder n.

### 6.1 Innerer bewegter quadratischer Pencil: Index 2 kommt tatsächlich vor

Der unnormierte innere Pencil ist die Abbildung

    S(s,t): E*→F₂^r,
    N↦((s p_t+t q_t)^T N(s x_t+t y_t))_t.

Sein gemeinsamer Kernel ist V₀^⊥. Im generischen Rahmen ist der zusätzliche Kern über dem Funktionenkörper von Dimension (k+g−κ = sigma₁−ε+g); die Schranke für diese bewegte Dimension ist neben dem physischen Restdefekt eine zentrale Hürde. 

Ich habe die homogenen polynomialen Kerne bis Grad5 exakt bestimmt, durch Koeffizientenfaltung der drei quadratischen Koeffizientenoperatoren. Nach Abzug der konstanten Kernel-Kopien sind die sukzessiven Dimensionszuwächse die Anzahlen der bewegten minimalen Indizes bis zum jeweiligen Grad (alternativ kann man nur die Zuwächse betrachten, ohne Terminologie der Matrixpencils).

Beim 79er, Gadget86 und dem 46er aus IX ist die bewegte Dimension null. Beim nichtminimalen 121er gibt es neun Index-1-Kanäle. Die plausible allgemeine Behauptung, alle bewegten Kanäle hätten Index höchstens1, hält aber nicht: Ergänze den 79er um je zwei identische Produkte der folgenden vier Bitmasken-Tripel in der Konvention des Prüfers:

    (8,3725225662,1), (55,733556941,1),
    (40,1213497573,1), (9,900969141,1).

Diese acht Produkte heben sich paarweise auf, alle Brent-Koeffizienten stimmen. Die bewegten Kerndimensionen bei Grad0,1,2,3 sind 0,4,9,14 (Zuwächse 0,4,5,5); damit gibt es einen neuen Kanal im Index2. Bei Minimalverfahren sagt das noch nichts. Eine universelle Begrenzung auf lineare Pencilkerne ist jedoch kein nutzbarer Satz.

### 6.2 Zweifarbige „verdrillte“ Transporter können Zeilenrelationen haben

Betrachte den binären Raum der G:X→V mit

    (p+ωq)×G(x+ωy)=0, ω²+ω+1=0,

an sämtlichen Stellen. Weil G binär ist, gilt auch die konjugierte Gleichung. Auf Ω bedeutet das (G R_t) ist in der gegebenen Rahmenbasis eine F4-Multiplikation, nicht zwingend binär scalar: (Gx=p h+q g, Gy=p g+q(h+g)). Auf Y sind die nichtnulligen Pfadwerte wieder parallel zum linken Punkt. Für g=0 erhalten wir die echten gemeinsamen Transporter.

Bei den bekannten 79ern ist die erweiterte Dimension genau5, keine Twist-Richtung; auch das Gadget86 hat keine zusätzlichen verdrillten Transporter. Es wäre attraktiv, für den gesamten verdrillten Raum h_tw allgemein voll unabhängige 3h_tw Zeilen zu erhalten. Das stimmt aber nicht.

Ich habe eine tatsächliche binäre Darstellung der Breite8 mit 77 Produkten konstruiert: wähle drei lineare Abbildungen G mit Bitmasken

    (11430838,3243688,5578607)

und für jedes linke Paar p,q alle linearen rechten Paarlösungen der beiden konjugierten Twistgleichungen. Die Produkte spannen alle 24 wirklichen Zielscheiben auf; unabhängige Produktbasis und Ausgabefaktoren linear rekonstruieren, Nullausgaben streichen. In twist_counter.json liegt die erhaltene Darstellung, vollständiger Brent-Test in twist.py; zusätzlich reproduziert der Prüfer die Produktbasis-Konstruktion direkt aus den drei Masken. Ergebnis: h_tw=3, echter gemeinsamer Raum n=0, Zeilenspann8 statt9. Kein Minimalverfahren und keine Rangverbesserung. Damit darf die 3n-Zeileninjektion des echten Hilbertmoduls nicht einfach auf den verdrillten Raum übertragen werden.

## 7. Was sich ergibt

- Die Frobenius-Gale-Formel eliminiert sämtliche versteckten quadratischen Relationskanäle bei unabhängigen Klassen und fehlendem gemeinsamen Punktraum. Sie liefert den festen Preis e≥δ+g₂ für die bislang nicht kontrollierten affinen Punktrelationen. Diese Aussage dürfte wesentlich schlanker in Lean sein als zusätzliche Fano-Fallkataloge.
- Der nächste quantitative Hebel in der straffen Route ist eine **untere Schranke für g₂** bzw. eine direkte Analyse des Geradenkernmoduls K. Die Zeile m≥10k+2e+2l+s+g₂ ist bereits beim 79er scharf. Sie beweist weder, dass diese Ecklage bei allen Breiten zwingend ist, noch die unbedingte Körpertrennung.
- Außerhalb der Straffheit bleiben θ, κ−k und die residuale Kubikdimension τ zu koppeln. Die beiden neuen echten Gegenproben verhindern, dass man dies einfach über eine universelle Index-1-Aussage oder volle Zeilenunabhängigkeit sämtlicher verdrillter Transporter löst.

## 8. Reproduktion

ZIP mit Python-Standardbibliothek, POSIX run.sh, SHA256SUMS, deterministischen Referenzausgaben. gale_tail.py überprüft sämtliche Grade0–5, genuine 79er, direkten Doppelblock, nichtminimale und verdrillte Gegenproben; gale_formula.py berechnet σ_Ω,τ,g₂ und GP aus exakten Rängen, auch bei nichtminimalen Beispielen. moving_pencil10.py und twist.py reproduzieren die beiden weiteren Gegenproben samt tatsächlichem Brent-Test. Keine Repo-Änderung, kein Lean-Lauf.

