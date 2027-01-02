Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff XIV: Zweifarben-Projektordefekt, reduziertes Ω-Pencil und erzwungener Farbnullraum

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar).
Lesestand wie I–XIII: [main 1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Nur gelesen, keine Änderung, kein Lean, unabhängige Gegenlese offen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Stärkerer Zweifarbenpreis:** 2τ_N≤ε, 2dim(Z_φ∩Z_ψ)≤D−u, insbesondere D≥2q. | H/N | Jedes binäre Verfahren mit unabhängigen Produkten, feste F₄-Farbe |
| Setze Δ=D−2q. **Der gesamte Auffaltungsdefekt ist bis auf 2Δ Dimensionen in den beiden Ω-Farbräumen enthalten.** Bis auf 28Δ Dimensionen ist er sogar normalgruppenlokal, unabhängig von m. | H/N | Beliebige Fehlerlage; bei Δ=0 vollständig lokale Zerlegung |
| **Reduziertes lineares Ω-Pencil:** Y wird durch eine feste Quotientenbildung beseitigt; die echten Ω-Kerne bei nichtbinären Farben sind exakt seine Kerne. | H/N | Jede Breite; die binären Fasern sind ausdrücklich Relaxationen |
| Bei Δ=0 haben die bewegten Ω-Kerne nur Minimalindizes 0 und 1. Für Δ≥0 gibt es einen Unterpencil dieses Typs, dessen generischer Rang höchstens Δ unter dem echten liegt. | H/N | Keine katalogabhängige Minimalindexannahme |
| **Generischer Preis** q_gen≤2(D−u)+σ₃/2+Δ, genauer mit Abzug lokaler Farbnullräume. | H/N | Ohne Annahme ξ=h_Y=0. Berechnung mit drei binären Auswertungen, nicht vier generischen Einzelpreisen. |
| **m+(19/236)σ₃≥(3772/413)k.** Bei σ₃=0 folgt 3772R≥18447m, Rate ≈4,890509014. Am bisherigen Nachtgleichheitsrand erfordert dies σ₃/k≥121501/3215142≈0,03779024. | H/N mit Rahmenlemmata Ü | Beliebige binäre Breite, neue quantitative Zeile. Keine unbedingte neue Steigung. |
| Der bisherige unbedingte Wert 4317539/882847 bleibt bestehen. | Grenze | Exakte Steigung und Körpertrennung weiter offen. |

**Urteil zuerst.** Der bislang getrennte Ω-Pencildefekt und der rechte Auffaltungsdefekt sind eng gekoppelt. Gerade am kritischen Rand D=2q besteht der *gesamte* Defekt der 6m-Auffaltung aus lokalen Rechtsrelationen auf einzelnen Fano-Normalen. Gleichzeitig zwingen die beiden konjugierten nichtbinären Farben die echten bewegten Ω-Kerne auf Grad 0 oder 1 nach Beseitigung der Y-Variablen. Diese Aussage widerspricht nicht den hochgradigen Gegenproben aus XIII: dort ist Δ groß. Die neue generische Abschätzung schließt den bisherigen Nachtgleichheitsrand **mit σ₃=0** aus. Ein allgemeines Verfahren ist dadurch noch nicht ausgeschlossen; der Farbraumdefekt σ₃ muss jetzt ausdrücklich bezahlt werden.

## 1. Auffaltung und zwei perfekte Paarungen [Ü/H]

Bezeichnungen wie XIII und V. A_t=(p_t,q_t), Ω_t hat Normalenvektor n_t=p_t×q_t. Ω bezeichnet die Rang-zwei-Stellen, Y die Rang-eins-Stellen, r=5m−k. E ist der 3m-dimensionale Zielmatrixraum, T=C*E sein Koeffizientenbild. Wir setzen voraus, dass die A⊗B-Produkte unabhängig sind (insbesondere bei einem Minimalverfahren). Die Farbpfadtupel haben Raum V_path, dim v=r−3m, und Projektionen D_c. V_Y ist der Spann der Y-Pfadtupel.

Wie V §2: Die 6m-Auffaltung liefert U V=I, wobei U hier die Auffaltungsmatrix und nicht der bisherige Ausgabekern bezeichnet. Auf Ω hat U zwei Spalten p_t⊗B_t,q_t⊗B_t, auf Y eine Spalte P_t⊗B_t mit A_t=P_t c_tᵀ. Der Koordinatenraum der Auffaltung hat Dimension r+|Ω|. Definiere

    K_B=ker U, K_C=ker Vᵀ, ε=dim K_B=dim K_C=r+|Ω|−6m.

Die gewöhnliche Koordinatenpaarung zwischen K_B und K_C ist nichtentartet: F^{r+|Ω|}=ker U ⊕ im V; ker Vᵀ ist der Annullator von im V. Insbesondere kostet ein gemeinsamer Annullator in K_B genau die Dimension des zugehörigen Unterraums in K_C.

Schreibe U_C=ker Γ_C∩F^Ω (dim u), also den binären Ausgabekern nur auf Ω. Dieser ist T⊥∩F^Ω. Der Raum U_C² sitzt in K_C mit den zwei Ω-Koordinaten und Y=0, da Vᵀ die beiden inneren Zeilensummen von C auswertet. Daher ist der Annullator von U_C² in K_B genau ε−2u=D−u dimensional. Benutze wie XII/XIII

    ε=D+u, t_Y=dim T_Y=v−D, dim V_Y=v−u,
    |Y|=2v−ε, h_Y=d−d_Ω.

Diese Identitäten gelten im gemeinsamen Rahmen; D,u,h_Y sind von der nichtbinären inneren Farbe unabhängig (h_Y=t_Y−dim L_Y aus XII).

## 2. Der neue Zweifarbenpreis [H]

Setze K_N={z∈F₂^Ω: Σ z_t n_t⊗B_t=0}, τ_N=dim K_N, wie XIII. Für jede nichtbinäre innere Farbe α=(s,t) ist das Ω-Projektionsbild Z_α des echten Ausgabekerns W_α ein Unterraum von (K_N)_F. Hier W_α={w:(s p_i+t q_i)w∈T für i=1,2,3}. Dies ist XIII §3.

### 2.1. Normale Syzygien

Für einen beliebigen Teilraum Z⊂K_N definiere

    S_i(z)=(q_i z,p_i z) auf Ω, 0 auf Y,
    S(Z)=Σ_i S_i(Z)⊂K_B.

Denn U S_i(z)=Σ (p_t q_{t,i}+q_t p_{t,i})⊗B_t z_t=Σ(n_t×e_i)⊗B_t z_t=0. Der Kern der Abbildung Z³→S(Z) besteht genau aus Tripeln (n_1 f,n_2 f,n_3 f) mit f⊂Ω und n_i f∈Z. Punktweise folgt dies aus dem eindimensionalen Kern der Kreuzbildung mit n_t≠0. Wähle eine Linearkombination d der n_i, überall auf Ω nichtnull (nach Erweiterung). Multiplikation mit d identifiziert den skalaren Kern injektiv mit einem Unterraum von Z. Damit gilt

    dim S(Z)=3 dim Z−c(Z), 0≤c(Z)≤dim Z,
    **dim S(Z)≥2 dim Z.**                              (S)

Speziell Z=K_N liefert **2τ_N≤ε**.

### 2.2. Perfekte Paarung zweier Farben

Da α_i w∈T, gilt für jedes z∈Z_α und a∈U_C:

    Σ (s p_i+t q_i) z a=0.

Somit annihiliert S(Z_α) den Unterraum U_C^α={(t a,s a):a∈U_C} von K_C (Y=0). Setze φ=(1,ω), ψ=(1,ω²), ω²+ω+1=0. Beide Ω-Ränge sind =q. Die beiden U_C^φ,U_C^ψ sind direkt und summieren sich zu U_C². Es folgen

    2q ≤ dim S(Z_φ) ≤ ε−u=D,
    dim(S(Z_φ)∩S(Z_ψ)) ≤ ε−2u=D−u.

Für I=Z_φ∩Z_ψ gilt S(I)⊂S(Z_φ)∩S(Z_ψ). Nach (S):

    **2 dim I≤D−u,    τ_N≥2q−(D−u)/2.**             (S2)

Dies ist schärfer als die reine Y-Quotientenabschätzung Q2 aus XIII. Zusammen wieder D≥2q; insbesondere ist Δ=D−2q nichtnegativ. Die beiden Syzygienräume summieren sich zu einem Raum der Dimension mindestens 4q−(D−u)=ε−2Δ. Daher

    **codim_{K_B}(S(Z_φ)+S(Z_ψ))≤2Δ.**               (SR)

Das ist ein echter Zusammenhang zwischen den beiden Defekten. Weil S(Z) auf Ω unterstützt ist, hat die Projektion K_B→F^Y Rang höchstens 2Δ. Der Quadratlift aus V §3.1 darf folglich die dort benutzte ε für den Y-Fehler durch min(ε,2Δ) ersetzen: die Y-Zeilen von E_flat=I−VU bilden den Y-Projektionsrang seines Bildes K_B. Der alternative Fehler 2σ₁ aus der Klassenabbildung bleibt bestehen.

## 3. Normalgruppenlokalisierung, robust und exakt [H]

Für Z=Z_φ oder Z_ψ setze h=dim S(Z)−2q=q−c(Z). Aus §2 folgt 0≤h≤Δ. Wähle d wie §2.1 und eine weitere Linearkombination f der n_i, so dass R=f/d als Stellenmultiplikator die sieben Normalengruppen durch verschiedene, nichtnullige Eigenwerte unterscheidet. Dies ist über einer unendlichen Erweiterung möglich, weil die sieben binären Normalen projektiv verschieden sind. Der Raum d{z:n_i z∈Z für alle i} hat Kodimension h in Z und sein R-Bild liegt in Z.

Somit dim(Z∩R^{-1}Z)≥q−h. Beim Schnitt der sieben Räume R^{-j}Z (j=0,…,6) verliert jeder weitere Schritt höchstens h Dimensionen: R^{j−1} identifiziert den bisherigen Schnitt mit einem Unterraum von Z, und die nächste Bedingung ist Mitgliedschaft in R^{-1}Z. Der resultierende Raum Z_loc hat Dimension ≥q−6h. Er ist R-invariant (Anwendung seines annihilierenden Polynoms vom Grad ≤7 zeigt die siebte Folgepotenzbedingung). Seine Eigenraumzerlegung liefert **eine direkte Summe von auf einzelnen Normalengruppen unterstützten Unterräumen von Z**. Der Dimensionspreis gilt unabhängig von m.

Für diesen lokalisierten Raum gilt dim S(Z_loc)=2dim Z_loc, denn auf jedem Normalentyp n hat n×(–) Rang 2. Also kann beim Übergang von S(Z) zu S(Z_loc) höchstens (2q+h)−2(q−6h)=13h verloren gehen. Mit (SR):

    **codim_{K_B} K_B^loc ≤ 2Δ+13h_φ+13h_ψ ≤28Δ.** (NL)

Hier K_B^loc die direkte Summe der lokalen Ω-Normalkerngruppen. Auf Ω_n ist der 2D-Linksspann L_n=n⊥ gleich, und die Koordinaten (ξ_t,η_t) werden pointwise invertierbar in L_n-Koordinaten transformiert. Dementsprechend:

    K_B^loc ≅ ⊕_n (L_n ⊗ R_n),
    R_n=ker(Γ_B|F^{Ω_n}),  dim K_B^loc=2 Σ_n dim R_n.

Ferner ⊕R_n⊂K_N. Wegen 2τ_N≤ε folgt τ_N−Σ_n dimR_n≤14Δ.

**Exakte Konsequenz Δ=0.** K_B ist gerade diese direkte Summe, ohne Y- und ohne normalübergreifenden Defekt. K_N=⊕R_n, dim K_N=ε/2. Die rekonstruierte 6m-Auffaltung hat somit nur gruppeninterne Rechtsrelationen. Dieses Resultat verwendet nicht die arithmetischen Hilfsannahmen ξ=σ₃=h_Y=0. Eine minimale Zerlegung könnte solche lokalen Redundanzen dennoch enthalten; ein lokaler Rangsenkungssatz hierfür ist nicht hergeleitet.

## 4. Das reduzierte Ω-Pencil [H]

Die W-Bedingung besteht aus drei Zielraumtests. Auf Y hat α_i(s,t)=λ_{c_t}(s,t)P_{t,i}, λ_{c_t}∈{s,t,s+t}. Für eine nichtbinäre Farbe sind alle λ ungleich null. Man kann Y daher durch die invertierbare Substitution y_t=λ_{c_t} w_t entfernen:

    (s p_i z+t q_i z)+P_i y ∈T  (i=1,2,3),  z=w|Ω.

Sei Q=(F^r/T)^3 / {(P_i y)_i : y∈F^Y}. Diese Quotientenbildung ist binär und von s,t unabhängig. Die beiden linearen Abbildungen A:z↦[(p_i z)_i] und B:z↦[(q_i z)_i] nach Q liefern

    **Z(s,t)=ker(s A+t B)**                            (PZ)

bei jeder nichtbinären Farbe. Auf K_N beschränkt liefert dasselbe Pencil alle solchen echten Z; bei den drei binären Punkten ist es dagegen eine Relaxation, da dort ein λ verschwindet. Dieser Unterschied ist wichtig.

### 4.1. Zwei Fasern liefern einen Grad-1-Unterpencil

Im K_N über F₄ sei J=Z_φ+Z_ψ und I ihr Schnitt. Aus (S2) und 2τ_N≤ε:

    codim_{K_N} J ≤ ε/2−2q+(D−u)/2 = Δ.

Wähle direkte Ergänzungen X_φ,X_ψ von I in beiden Fasern. Auf I sind A und B null. Auf X_φ gilt A=ω B, auf X_ψ A=ω²B; B ist auf beiden Ergänzungen injektiv, da sonst ein Element zu I gehörte.

Für generisches (s,t) ist jede Lösung in J von konstanten Richtungen aus I und den linearen Richtungen

    z(s,t)=(sω²+t)x+(sω+t)y,    x∈X_φ,y∈X_ψ, Bx=By

erzeugt. Dies folgt unmittelbar durch Einsetzen bzw. durch Division durch die beiden nichtnulligen linearen Faktoren. Man braucht keine allgemeine Kronecker-Klassifikation. Bei Δ=0 gilt J=K_N, also besitzen die generischen Ω-Kanäle nur die Minimalindizes 0 oder 1. Im allgemeinen Fall hat dieser explizite Unterpencil generisch höchstens Δ Dimensionen weniger als das gesamte echte Z. Die Spezialisierung bei φ bzw. ψ kann zusätzliche Torsionskanäle tragen. Das vollständige W-Pencil ist wegen der Y-Nenner im allgemeinen größergradig, auch wenn dieses reduzierte Z nur Grade ≤1 hat.

### 4.2. Globale Pfadlast an den drei binären Punkten

Sei σ_{3,c}=dim ker(V_path→D_c)−|Y_c|, σ₃ ihre Summe; Y_c ist die Klasse mit Pfad c=0. Die Y_c-Pfadtupel sind unabhängig (W2 aus Fables Wörterbuch). Für eine binäre Auswertung des reduzierten Pencils gilt:

    Π_Ω(Z(s,t)) mod V_Y ⊂ (V^{(c)}+V_Y)/V_Y

mit c der passenden binären Farbe (p,q,p+q). Denn die reduzierte Bedingung s p_i z+t q_i z+P_i y∈T impliziert nach dem diagonal betrachteten Pfadmoment für die Farbe c, dass der c-te Pfadwert von z+y in D_c verschwindet. Innerhalb Y multipliziert P_i den c-ten äußeren Punkt genau wie sich selbst; auf der inaktiven Klasse ist dieser Pfad ohnehin null. Binäre Quadrate P_i²=P_i liefern die behauptete Nullsumme. Der Raum rechts hat Dimension höchstens σ_{3,c}.

Bilde die Matrix, deren Spalten die globalen Pfadprojektionen Π_Ω(z) mod V_Y der konstanten und linearen Kanäle aus §4.1 sind. Diese sind Polynome vom Grad ≤1; homogenisiere die konstanten durch Multiplikation mit s, was generisch den Rang nicht ändert. An den drei binären Projektivpunkten ist der Rang höchstens σ_{3,c}. Hat die Matrix generischen Rang b, wähle einen nichtnulligen b×b-Minor. Er ist homogen vom Grad b. Bei einem Punkt mit Rang b−j verschwindet der Minor mindestens bis Ordnung j (konstante Zeilen-/Spaltenoperationen, anschließend j Nullzeilen am Punkt). Die drei verschiedenen Nullstellen können insgesamt höchstens Grad b verbrauchen. Also ist die Summe der drei Spezialränge mindestens 2b. Somit

    **b≤σ₃/2.**                                      (3P)

Die Pfadprojektion des gesamten generischen Z modulo V_Y hat daher Rang höchstens σ₃/2+Δ.

### 4.3. Ω-Preis für Pfade innerhalb V_Y

Setze D_Y=Σ_c D_{Y,c}, mit D_{Y,c}=proj_c(V_Y). Für einen echten W-Wert mit Pfadtupel in V_Y, wähle einen Y-gestützten Vektor mit gleichem Tupel. Deren Differenz liegt in T; der zugehörige Zielmatrixwert liegt in D_Y. Denn sowohl der gemischte Block eines Y-gestützten Vektors als auch der gemischte Block des Kubikgraphen mit Pfadtupel in V_Y liegen in D_Y (Graphform XIII §2). Somit liegt seine Ω-Projektion im Bild von C*D_Y projiziert auf Ω; sein Rang ist ≤dim D_Y−t_Y, da die gesamte Y-Zielmatrixfamilie im Pfadspann D_Y liegt.

Für jede Farbe sei ρ_c^Y=dim(V_Y∩V^{(c)})−|Y_c|≥0. Direkt:

    Σ_c dim D_{Y,c} = 3(v−u)−|Y|−Σρ_c^Y
                    = v−u+(D−u)−Σρ_c^Y.

Also dim D_Y−t_Y≤2(D−u)−Σρ_c^Y. Die actualen globalen Quotienten an den binären Punkten haben Rang ≤σ_{3,c}−ρ_c^Y. Wendet man (3P) mit diesen schärferen Rängen an, ergibt sich

    q_gen≤2(D−u) + σ₃/2 + Δ − (3/2)Σρ_c^Y.         (GP)

Insbesondere gilt die angekündigte einfachere Fassung ohne Abzüge. Sie benutzt nicht σ₃=ξ=h_Y=0. Wenn σ₃=0 und Δ=0, ist die zuvor vermutete Nullheit der echten generischen globalen Pfadtupelprojektion damit hergeleitet. F₄-Spezialwerte können weiterhin solche Richtungen tragen.

## 5. Einbau in die Steigungskette [H/Ü/N]

Verwende jetzt einen **generischen** inneren Rahmen zusätzlich zum F₄-Rahmen. Bezeichne den generischen Wert g_gen+d_gen durch h_gen (wie XIII), und die beiden dortigen Relationsränge durch ρ_gen,K_gen. Die drei allgemeinen Zeilen, aus dem [Quadrikpreis §§2–4](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md), lauten nach Weglassen nichtnegativer Zusätze:

    K_gen≥19k+6h_gen−2m,
    ρ_gen≥9k+3h_gen−m,
    K_gen≤13D+23u−36ρ_gen.

Die letzte Zeile ist Q1′ dort; benutzt die gültige generische NS-/Normalenabschätzung. Somit

    38m≥343k+114h_gen−13D−23u.

Aus XII: h_gen=D+h_Y−q_gen. Aus GP, h_Y≥0 und Δ=D−2q (q ist hier wieder der F₄-Wert) folgt

    h_gen≥D−2(D−u)−σ₃/2−Δ.

Einsetzen und Verdoppeln ergibt die neue gemischte Rahmenzeile

    **76m−686k−410u+482D−456q+57σ₃≥0.**             (MX)

Wichtig: Die generischen Größen werden **nicht** mit den F₄-Spezialwerten gleichgesetzt. MX ist eine Verbindung zwischen beiden Rahmen. Die übrigen Zeilen sind die 16 gültigen Zeilen von Nachtbericht VII §4 (übernommene Rahmenlemmata plus F₄-Normal- und Singer-Preis). Das rationale Zertifikat in certificate.py addiert folgende nichtnegative Vielfache (Bezeichner aus VII):

    I1:323/2478, I2:261/413, A:1/21, R0:87/413, E1:87/413,
    Dcap:98/59, qcap:60/59, g:323/2478, e:158/59, mu:1/7,
    delta:29/5782, F4v:87/5782, Vcap:29/413, F4exact:29/5782,
    MX:1/708.

Alle Zwischenparameter löschen sich. Übrig bleibt exakt

    **m + (19/236)σ₃ ≥ (3772/413)k.**

Bei σ₃=0 wäre die Rate 18447/3772 ≈4,890509014. Sie ist nicht unbedingter Nachtwert! Für den bisherigen unbedingten unteren Rand m/k=882847/96696 (VII) fordert dies jetzt σ₃/k≥121501/3215142. Damit fällt der Nullfall des Farbnullraumdefekts unabhängig von den übrigen Hilfsdefekten. Der allgemeine arithmetische Rand lässt allerdings positive σ₃ dieser Größe zu, daher **kein unbedingter neuer Zahlenwert**.

## 6. Nachrechnung und Gegenproben [N]

defect.py rekonstruiert bei 79 und den fünf vollständigen, unabhängigen Brent-Beispielen aus XIII die 6m-Auffaltung, K_B, K_N, U_C, beide F₄-Fasern des reduzierten Pencils, deren Syzygien, sämtliche Y-Kernelränge und die drei binären Farbnullräume. Alle Brent-Koeffizienten und die unabhängigen Produkte werden bei der Rekonstruktion geprüft. Der generische Z-Rang wird exakt über polynomial-lineare Nullraumfaltungen auf K_N ermittelt; für ein lineares Pencil mit τ Spalten sind die Minimalindizes ≤τ (alternativ die standardmäßige Nullraum-Minimalbasisrechnung). Für die kleinen getesteten τ ≤5 wird bis mindestens Grad τ+1 gerechnet. Die Tabellen beginnen wie folgt:

| m,r | ε | D,u | q_F4,q_gen | τ_N,dim K_B^loc | σ₃ | Rang Y-Proj K_B | Δ |
|---|---:|---|---|---|---:|---:|---:|
|16,79|0|0,0|0,0|0,0|0|0|0|
|28,194|64|32,32|1,0|2,0|27|58|30|
|10,80|58|29,29|1,1|2,0|24|42|27|
|24,177|90|45,45|1,1|3,0|50|50|43|
|60,417|144|72,72|1,1|4,0|62|132|70|
|102,696|204|102,102|1,1|5,0|86|189|100|

Diese Gegenproben sind absichtlich nichtminimal. Sie bestätigen, dass der Lokalisierungspreis Δ entscheidend ist; der Grad4-Kanal ist gerade **kein** Gegenbeispiel zur Zweifarben-Struktur bei Δ=0.

pencil_examples.py kontrolliert darüber hinaus unabhängig:
- Ein abstraktes F₂-Pencil mit einem konstanten, einem Grad-1- und einem irreduziblen quadratischen Torsionsblock. Die F₄-Fasern spannen die ganze Domäne, q_F4=3, q_gen=2. Die Nullraumfolge ist exakt 1,3,5,7,9,11.
- Fügt man einen Grad3-Block hinzu, haben die beiden F₄-Fasern gemeinsame Kodimension 2; ein Grad3-Kanal überlebt. Damit ist eine allgemeine Grad-1-Behauptung ohne den Spann-Eingang falsch.
- Das Dreipunkt-Minderargument ist scharf an diag(s,t), Ränge 1,1,2.
- Zwei Mutationen des exakten rationalen Zertifikats werden abgelehnt.

## 7. Was sich ergibt

1. **Die alte schwierige Ecke ist kein abstrakter freier Defektraum mehr.** Bei D=2q muss der gesamte Auffaltungsdefekt normalgruppenlokal sein. Das ist eine sehr konkrete Bedingung an die wirklichen B_Faktoren, die sich für alle Minimalverfahren und beliebige Breite erörtern lässt. Nähe zum Rand kostet höchstens 28Δ Dimensionen.
2. Der allgemeine nächste Hebel ist nun σ₃. Die generische Zweifarbenrechnung zwingt an der alten Nachtgrenze mindestens 0,03779024k echten zusätzlichen Farbnullraum. Seine drei Komponenten sind direkt über die 6m-Auffaltung und Y-Nullräume zugänglich. Ein minimalitätsbedingter Preis für σ₃ oder ein Beweis, dass lokale Rechtsrelationen bei Δ≈0 diese Farbnullräume nicht tragen können, würde den Rand weiter verschärfen.
3. Der Spezialisierungsfehler ist sauber abgegrenzt. Am extremen Rand kann das reduzierte Z-Pencil nur Grad0/1 haben, doch F₄ kann isolierte Zusatzrichtungen tragen. Keine Ersetzung generischer Defekte durch Spezialwerte. Die neue Zeile bleibt unterhalb des Zieles der Körpertrennung, der bisherige unbedingte Wert bleibt unverändert.

Prüfer: POSIX run.sh, SHA256SUMS, Referenzausgabe ohne Zeiten. Die Mathematik ist in jedem Schritt hergeleitet; die Einzelbeispiele und das lineare Zertifikat werden exakt nachgerechnet. Kein Lean-Lauf, keine unabhängige Gegenlese, keine Repo-Änderung.
