Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff VIII: Ein quadratisch abgeschnittener Hilbertmodul des binären Verfahrens

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Repo nur lesend, Referenz [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an Nachtbericht VI (Restgraph) und die beiden Rahmen IV/V. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet. Kein Lean-Lauf, keine Statussetzung, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle Quadrate annihilieren den linearen Präsentationsmodul** der binären Pfadspannen, auch ohne Straffheit. | H/N | Jedes binäre Verfahren ⟨N,2,m⟩ |
| Für N=3 ist der Modul ab Grad 3 null, mit Hilbertfunktion (m,m+κ,n); Grad 2 ist exakt der maximale gemeinsame Transporterraum. | H/N | Jedes binäre Verfahren, inklusive nichtminimaler |
| Voller Normalenrang 3n und voller gemeinsamer Zeilenspann 3n für diese maximalen Transporter, ohne bewegten Rahmen. | H/N | Dieselbe Lage |
| **Restpreis:** m≥11κ−d_loc−10d_nl+3e_D, besonders m≥(67κ+e_D)/7. | H/N | Beliebige Fehlerlage, κ=2m−dim V₀; Restdimensionen unten |
| Bei rein lokalem Rest d_nl=0 gilt m≥10κ+e_D; bei D=0 sogar **m≥11κ**. | H/N | Keine Annahme der Punktdirektheit, keine Farb-Ausrichtung |
| Im straffen Fall κ=k. Damit ist der gesamte D=0-Fall jetzt bei m≥11k, ohne die Hilfsannahmen λ≤k oder a≥5z/2 aus VI. | H | Straff; bei Gleichheit noch keine strikte Körpertrennung |
| Gleichheit D=0,m=11k: sieben zweidimensionale Θ-Planes, präziser diagonaler Normalenrelationsraum. | H/N | Strenger Gleichheitsrest |
| Keine neue unbedingte Steigungszahl in r. | Grenze | Nachtwert bleibt 4317539/882847, Gegenlese offen |

**Urteil zuerst.** Ich habe die untere Schranke diesmal neu strukturiert, statt am alten F₄-LP weiterzurechnen. Der Pfadraum besitzt in Charakteristik zwei einen quadratisch abgeschnittenen Präsentationsmodul. Das gilt auch bei Defekten und hat kurze Beweise. Der früher offene D=0-Rest aus VI fällt jetzt unabhängig von der Farb-Ausrichtung bis zur wichtigen Schwelle m=11k. Die neue Restformel gilt auch außerhalb der Straffheit. Sie ist noch keine vollständige allgemeine Steigungsschranke: κ kann kleiner als k sein und der nichtlokale Rest kostet erhebliche Dimension. Genau diese beiden Größen sind nun sauber getrennt.

## 1. Vom Pfadraum zum linearen Modul [Ü/H]

Sei V=F₂^N (zuerst beliebiges N), X=F₂^m. Die beiden Spalten des linken Faktors an Stelle t sind p_t,q_t∈V, die zugehörigen umgetauschten rechten Zeilen x_t,y_t∈X. Die drei Pfadwerte sind

    p_t⊗x_t, q_t⊗y_t, (p_t+q_t)⊗(x_t+y_t).

R_t bezeichnet auf einer Ω-Geraden die lineare Abbildung p_t↦x_t, q_t↦y_t. Ω sind Stellen mit linkem Rang2; Rang1-Stellen heißen Y. Sei V₀⊂V⊗X der Spann aller Pfadwerte, nicht der Pfadtupelraum. Fables Klassenlemma W3 (Ü, [Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/fable-beweisarchitektur.md)) gilt mit V beliebiger Außendimension: modulo V₀ erzeugen die Ω-Klassen

    c_t=[p_t⊗y_t]=[q_t⊗x_t].

Die Klassenform folgt aus den drei Pfadwerten. Surjektivität folgt aus Brent: wenn ein Funktional auf V⊗X alle Pfade und alle Ω-Klassen annihiliert, annihiliert es auch die gemischten Pfadprodukte (Y-Stellen liefern dort nur Pfadkombinationen), und Brent lässt es verschwinden. Dafür ist weder Minimalität noch Straffheit nötig.

Definiere den graduierten S(V)-Modul

    M = (S(V)⊗X)/(S(V)·V₀),

mit den Elementen von V als Grad-1-Variablen. M₀=X, M₁=(V⊗X)/V₀. Jede Klasse c_t wird durch p_t und q_t annihiliert: p_t c_t=p_t q_t x_t=0 (p_t x_t∈V₀), analog q_t c_t=0. Also wird M_{>=1} von Grad-1-Elementen mit zweidimensionalen linearen Annullatoren erzeugt. In Straffheit sind diese c_t sogar eine Basis von M₁.

## 2. Quadrate sind null, auch ohne Straffheit [H]

Ein lineares Funktional auf M₂ ist eine Abbildung x↦T_x mit symmetrischen Bilinearformen T_x auf V, linear in x. Die Grad-1-Relationen besagen

    T_{R(P)} P = 0

für sämtliche nichtnulligen Pfadendpunkte P (und ihre tatsächlichen rechten Werte). Bei einem Ω-Term p,q,x,y gilt insbesondere

    T_x p=0, T_y q=0, T_{x+y}(p+q)=0.
    Deshalb T_x q=T_y p.

Aus der Symmetrie folgt

    p^T T_y p = p^T T_x q = q^T T_x p = 0.

Setze d_T:X→V* als Diagonalabbildung (in der ursprünglichen binären Basis). Für jeden binären Vektor P gilt P·d_T(x)=P^T T_x P. Somit annihiliert d_T jeden Pfadwert und, nach der letzten Gleichung, ebenso jeden Klassenvertreter p⊗y auf Ω. Da beide gemeinsam ganz V⊗X aufspannen, ist d_T=0.

**Satz SQ.** Sämtliche Quadrate v² (v∈V) wirken auf M₀ durch null, daher auf dem ganzen Modul durch null. Der Präsentationsmodul ist ein Modul über der (in Charakteristik zwei kommutativen) Außenalgebra S(V)/(x_i²).

Dies gilt für beliebiges N. Keine Annahme über Anzahlen von Ω, unabhängige Produkte, gemeinsame Transporter oder Y-Normalisierung. Der Beweis benutzt echte Brent-Klassen und dass die linken Punktvektoren binär sind, nicht eine analytische Interpretation des Tensorranges.

## 3. Äußere Dimension drei: der vollständige Hilbertmodul [H]

Von hier an V=F₂³. Bezeichne

    κ=2m−dim V₀,   dim M₁=m+κ.
    n=dim M₂.

Wegen SQ sind alle T_x alternierende 3×3-Matrizen. Identifiziere sie mit dem Kreuzprodukt durch G(x)∈V. Die Pfadbedingungen sind genau

    G R(P) ∈ F₂ P auf allen nichtnulligen Pfaden;
    G R_t(P)=P h_t für jedes P auf einer Ω-Geraden, mit gemeinsamem h_t.

Die zweite Eigenschaft folgt aus der ersten: die rechte Abbildung ist linear und p,q unabhängig, sodass eine lineare Abbildung mit den drei Eigenrichtungen p,q,p+q auf der Ebene einen gemeinsamen Skalar haben muss. Damit ist M₂* genau der **maximale gemeinsame binäre Transporterraum H**. Es ist nicht erforderlich, ihn aus einem bewegten generischen Raum zurückzugewinnen.

Grad≥3 verschwindet: jede Klasse c_t wird von p_t,q_t getötet; in der Außenalgebra bleiben modulo diesen beiden Richtungen nur eine lineare Variable und ihr Quadrat null. Da die Klassen M_{>=1} erzeugen, M_d=0 für d≥3.

Somit gilt für jeden binären 3×2×m-Tensoralgorithmus die exakte Hilbertfunktion

    **H_M(z)=m+(m+κ)z+n z²**.               (H)

### 3.1 Zwei exakte Injektionen ohne bewegten Rahmen

Identifiziere einen Transporter mit seiner Ω-Skalarfolge h=(h_t). Diese Darstellung ist injektiv: die Abbildung P⊗x↦P×Gx annihiliert V₀ und liefert auf den Ω-Klassen n_t h_t, n_t=p_t×q_t. Falls h_t=0 für alle t, verschwindet sie auf ganz V⊗X, also G=0.

Sei Σ_i n_i h_i=0 eine Relation dreier Transporterfolgen. Dann verschwindet das Funktional P⊗x↦Σ_i e_i·(P×G_i x) auf V₀ und allen Klassen. Folglich ist die Matrix mit Zeilen G_i(x) symmetrisch. An einem Ω-Term ist mit x=R_t(p), y=R_t(q) diese Matrix ein Tensor h_vec⊗p bzw. h_vec⊗q. Symmetrie erzwingt h_vec parallel p und q, also null. Injektivität der Skalarfolgen gibt

    **dim Σ n_i H = 3n**                  (N).

Auch der gemeinsame Zeilenspann aller G hat Rang 3n. Denn eine Relation Σ_i e_i·G_i=0 ergibt auf p,q den Vektor h_vec parallel n_t. Daraus n_i h_j+n_j h_i=0; (N) erzwingt alle G_i=0.

Setze nun die surjektive gemeinsame Abbildung

    X → V⊗H*,    R_t(P) ↦ P⊗h_t,
    Z=Kern, z=m−3n.

Sie bildet sämtliche Pfadgeneratoren in Sym²(V)⊗H* ab. Die Ω-Endpunkte erzeugen dort bereits den ganzen Raum: ein annihilierendes Funktional verschwindet auf den Polarformen der Ω-Geraden bei h_t. Nach (N) ist die gesamte Wechselkomponente null. Die verbleibende lineare Abbildung auf H* muss bei h_t jeweils parallel n_t sein; voller Normalenspann würde dann V⊗im F im Raum symmetrischer Matrizen einschließen, was nur im Nullfall möglich ist.

### 3.2 Die fehlende Beweisgröße ist exakt ein linearer Syzygienraum

Setze E=(V⊗V₀)∩(Λ²V⊗X): alternierende 3×3-Matrizen mit Zeilen in V₀ (char2: nullige Diagonale, symmetrische Nebendiagonale). Dies ist genau der Kern der linearen Grad-2-Multiplikation V⊗V₀→Sym²(V)⊗X. Mit e=dim E folgt aus dem Hilbertwert:

    n = 6m−(3 dim V₀−e) = **3κ+e**.       (S)

Im straffen Fall κ=k und dies identifiziert den früheren e-Parameter mit gewöhnlichen linearen Syzygien, ohne Rahmenkoordinaten.

Ferner wirkt M₁→M₂ unter Multiplikation mit v∈V auf Klasse c_t als (v·n_t) h_t; durch (N) spannt die kombinierte Abbildung rank3n. Der Grad-1-Sockel hat daher exakt m+κ−3n=z+κ Dimensionen. In der Matlisdualen Gradinversion N=M* (in Grade0,1,2) erzeugt H in Grad0 einen Untermodul mit Hilbertfunktion (n,3n,3n): die 3n Zeilen in Grad2 sind die alternierenden Kreuzkomponenten der G, unabhängig nach §3.1. Dieser Untermodul besteht aus n Kopien der bei Grad3 abgeschnittenen Außenalgebra. Der Quotient hat Hilbertfunktion (0,z+κ,z). Damit gibt es eine exakte kurze Restbeschreibung; keine Behauptung, dass diese Erweiterung spaltet.

## 4. Restgraph bei beliebigem Defekt [H]

Schreibe D_R=V₀∩(V⊗Z), d=dim D_R. Aus dem vollen Sym²-Bild und (S):

    d = dim V₀−6n = 2z−κ.

Wähle eine Sektion X=(V⊗H*)⊕Z. Dann ist V₀ der Graph modulo D_R einer Abbildung

    φ:Sym²(V)⊗H* → (V⊗Z)/D_R.

Hier werden **alle** Pfade verwendet, auch diejenigen an Y. Für P≠0 sei H_P der Spann der Koeffizienten von Pfadwerten am Punkt P. Die sieben P² besitzen genau die eine Relation Σ P²=0. Da ihr Koeffizientenspann Sym²(V)⊗H* voll ist, gelten wie in VI

    H*=H_* ⊕ ⊕_P H^{(P)},   H_Q=H_*⊕⊕_{P≠Q} H^{(P)},
    H_*=∩H_P, a=dim H_*.

Keine Annahme, dass die Farbspannen nach Projektion noch direkt sind. Der Raum H^{(P)} ist der Ausnahmesektor, der genau am Punkt P fehlt.

Setze

    Z_P={z∈Z:P⊗z∈D_R},
    D_loc=Σ_P P⊗Z_P, d_loc=dim D_loc,
    d_nl=d−d_loc,
    U=gemeinsamer Z-Koeffizientenspann von D_R.

Dann

    dim U ≤ d_loc+3 d_nl.                 (U)

Denn D_loc wird von Rang-eins-Tensoren erzeugt, also braucht sein Z-Spann höchstens d_loc Dimensionen; jeder weitere Basistensor von D_R bringt höchstens drei Z-Koeffizienten.

### 4.1 Größe des gemeinsamen Sektors

Quotientiere Z nach U. Nun ist der Pfadspanngraph ohne Restdefektraum in V⊗(Z/U). Dennoch spannen die Ω-Klassen den Quotienten nach dem neuen Graphen auf, weil sie das schon vor der Projektion taten. Die Restkokettenrechnung aus VI (G0) benötigt ausschließlich diesen Klassenspann, keine Klassenunabhängigkeit:

Für h∈H_* gilt φ(P²h)=P f_P(h) im Quotienten, und Σ_P P f_P=0. Also f_P über dem binären Fano-Code affin, mit konstantem Anteil c(h)∈Z/U. Für h∈H^{(P)} sind sechs Werte definiert; die vier Liniensummen der Linien nicht durch P haben gerade Parität und sind eindeutig n·v_P(h). Auf jeder Ω-Stelle zwingt die lineare rechte Auswertung die Liniensumme auf null:

    c(h_*)+n_t·Σ v_P(h_P)=0.

Wegen (N) bestimmt c die lineare Abbildung Σ v_P eindeutig. Falls ein lineares Funktional auf Z/U das Bild von c annihiliert, verschwinden nach seiner Anwendung alle v_P; der gesamte Graph in dieser Richtung wäre eine globale Sektionsänderung. Dann könnten in passend geänderter Sektion sämtliche Ω-Rechtswerte in dieser Richtung keinen Restanteil haben und ihre Klassen den Quotienten nicht aufspannen. Also ist c:H_*→Z/U surjektiv. Damit

    **a≥z−dim U≥z−d_loc−3d_nl**.           (C)

### 4.2 Gemeinsame Koeffizienten liefern echte lineare Syzygien

Dies ist der neue zentrale Schritt. Arbeite wieder in Z, nicht nur im Quotienten. Für h∈H_* wähle lineare Vertreter f_P(h)∈Z mit φ(P²h)=P⊗f_P(h) modulo D_R. Dann

    d(h)=Σ_P P⊗f_P(h)∈D_R.

Änderungen f_P um Z_P ändern d(h) nur modulo D_loc. Es gibt also einen Unterraum H_*^0⊂H_* von Kodimension höchstens d_nl, auf dem d(h) durch solche Änderungen auf null gesetzt werden kann. Für h∈H_*^0 gilt die affine Hamming-Form f_P(h)=c_h+L_h P bereits in Z.

Konstruiere nun explizit eine alternierende Syzygienmatrix in V⊗V⊗X: Ihr projizierter H*-Teil ist der vollständig alternierende Dreiertensor ε_{ijl} h (in char2 sämtliche Vorzeichen gleich). In Zeile i stehen somit, mit {i,j,l}={1,2,3}, die Sym²-Komponente (e_j⊗e_l+e_l⊗e_j)h. Der verlangte Rest dieser Zeile modulo D_R ist aufgrund der Hamming-Form

    e_j⊗L_h(e_l)+e_l⊗L_h(e_j).

Der konstante Teil c_h verschwindet in der Polarform. Wähle diese Restzeile als wirklichen Vertreter. Die daraus zusammengesetzte 3×3-Matrix in V⊗V⊗Z ist alternierend: jede Diagonalposition ist null und die Nebendiagonalposition (i,j) ist genau L_h(e_l), symmetrisch zu (j,i). Jede Zeile des gesamten Tensors liegt deshalb tatsächlich in V₀, der Tensor ist in E.

Die Projektion von E auf den H*-Teil identifiziert diesen Teil mit einem Element von H*: die ersten beiden Außenindizes sind alternierend, die letzten beiden symmetrisch; in Dimension drei ist dies genau ein vollständig alternierender Dreiertensor (Wiederholungen null, die sechs Permutationen gleich). Der Kern der Projektion ist der residuale Syzygienraum

    E_D = (V⊗D_R) ∩ (Λ²V⊗Z),  e_D=dim E_D.

Die konstruierte Abbildung H_*^0 liefert im Bild mindestens a−d_nl Dimensionen. Damit

    **e≥a−d_nl+e_D≥z−d_loc−4d_nl+e_D**. (E)

Das ist der fehlende Transfer in VI: c bestimmt nicht nur die Restgauge, sondern liefert Syzygien. Der Beweis benötigt keine simultane Farb-Ausrichtung und keine Annahme λ≤k.

### 4.3 Die Preisformel

Aus m=3n+z=9κ+3e+z, d=2z−κ und (E):

    **m≥11κ−d_loc−10d_nl+3e_D**.          (R)

Wegen n≥3κ folgt d≤2m−19κ, daraus allgemein

    m≥11κ−10d+3e_D ≥201κ−20m+3e_D,
    **m≥(67κ+e_D)/7**.

Im lokalen Fall d_nl=0 gilt stärker

    m≥11κ−d+3e_D ⇒ **m≥10κ+e_D**.

Im D=0-Fall schließt (E) insbesondere e≥z ein. Daher

    **D=0 ⇒ m≥11κ**.

Für eine straffe Darstellung gilt κ=k. Also liegt jetzt der **gesamte straffe D=0-Bereich** bei m≥11k (nicht nur die in VI bedingt erfassten Fälle). Allgemein straff ist mindestens m≥67k/7, folglich R/m≥328/67≈4,89552; bei rein lokalem Rest R/m≥4,9. Diese Werte betreffen ausdrücklich die straffe Klasse, nicht die unbedingte F₂-Steigung.

Im allgemeinen Verfahren ist κ mit k nicht zu verwechseln: bei unabhängigen Produkten, Ω-Anzahl o und ε=r+o−6m, σ1=o−codim V₀ (IV/V), gilt κ=k+ε−σ1. Somit kann κ kleiner als k sein. Das ist neben d_nl die verbleibende große Hürde zur allgemeinen Steigung.

## 5. Der neue Gleichheitsrest D=0, m=11k (straff) [H/N]

Jetzt seien D=0, κ=k>0, m=11k. Dann z=k/2, n=7z, e=z. Aus (C),(E) folgt a=z; die affine Konstantenabbildung c:H_*→Z ist bijektiv. Die Projektion der linearen Syzygien auf H* ist genau H_*. Die sieben Ausnahmeanteile haben zusammen 6z Dimensionen.

Es gibt eine **explizite Restobstruktion**

    Θ:H*→(V⊗V⊗Z)/(Λ²V⊗Z),

indem man in die residuale Matrix Zeile i die Polarform φ_h(e_j⊗e_l+e_l⊗e_j) mit komplementären Indizes einsetzt und modulo alternierenden Matrizen nimmt. Θ hat Kern H_* und induziert einen Isomorphismus von H_exc=⊕H^{(P)} auf den 6z-dimensionalen Symmetriequotienten.

Auf einer einzelnen Ausnahme H^{(P)} hängt Θ nur vom Dreierparameter v_P(h) der vier Liniensummen ab, wie in VI. Kleine skalare Rechnung (equality_probe.py): Die Abbildung aus den drei v-Koordinaten hat Rang2 und Kern die Gerade F₂ P. Ihre Bilder J_P⊂F₂⁶ sind sieben paarweise disjunkte 2-Räume. Das bedeutet bei Gleichheit insbesondere dim H^{(P)}≤2z; der gesamte Ausnahmeanteil ist durch seine Bilder in den J_P⊗Z identifiziert.

Für jede Normale n' sei W_{n'} der Spann der Ω-Koeffizienten h_t auf dieser Normale. Wie in VI sind h_t dort unabhängig: die Restklasse eines festen n',h ist linear in h und unabhängig von der Orientierung; eine Abhängigkeit gäbe eine Abhängigkeit der Klassenbasis. Folglich hat der Normalenrelationsraum

    K_N = { (α_n)∈⊕_n W_n : Σ n⊗α_n=0 }

Dimension o−3n=3z. Fano-Hamming gibt α_n=x₀+X'n. Auf H^{(P)} verschwinden die drei α_n mit n·P=0, also ist

    α_{n,P}=(n·P) y_P.

Auf dem gemeinsamen Teil bleibt die affine Form. Summe von (G0) über alle sieben n erzwingt c(x₀)=0 (Summen der linearen und quadratischen Monomwerte sind null), somit x₀=0. Polarvergleich ergibt, dass Σ P⊗v_P(y_P) symmetrisch ist und sein Diagonalvektor c(X'n) bestimmt.

[N] Eine vollständige kleine Rechenprobe auf den formalen skalaren Parametern (ein affiner gemeinsamer Kanal, sieben Dreier-Ausnahmekanäle) zeigt: Für diese Normalenrelationen ist die Summe Σ Θ_P(v_P(y_P)) in dem 3-dimensionalen Diagonalraum des Symmetriequotienten. Ihr Rang ist 3, ebenso der Rang der summierten Restklasse; der gemeinsame Rang der beiden Abbildungen ist ebenfalls 3. Beide bestimmen sich also durch einen festen Isomorphismus. Die Rechnung ist komponentenweise auf beliebiges Z übertragbar. 

Daher ist bei D=0 und m=11k der Raum K_N vollständig parametrisiert: Nimm y=Σ y_P im 3z-dimensionalen Urbild des Diagonalraums unter Θ|H_exc; der gemeinsame lineare Anteil X'n wird dann eindeutig bestimmt. Die so entstehenden α_n müssen alle in den tatsächlichen W_n liegen. Injektivität und Dimensionsgleichheit liefern die volle Parametrisierung.

**Genaue Resthürde:** Diese 3z Normalenrelationen müssen mit den drei Farbbasen und ihren wirklichen Ω-Termrahmen zugleich verträglich sein. In VI wurde nur die ausgerichtete Farbzerlegung ausgeschlossen. Hier ist jetzt der fehlende gemeinsame Normalenrelationsraum festgelegt. Eine allgemeine Ausschließung auch dieser nichtausgerichteten Farbzerlegungen könnte eine **strikte** Schranke im D=0-Rest liefern. Das ist der nächste konkrete Angriff, noch kein Resultat.

## 6. Transposition und Gegenproben [H/N]

Satz SQ gilt auch nach Transposition des Formats in der äußeren Dimension: Die drei ursprünglichen Vektorkoordinaten bilden dann den Koeffizientenraum, die m rechten Koordinaten den Variablenraum. Auch dieser Modul ist ein Außenalgebramodul (ohne Behauptung einer generellen Grad-3-Nilpotenz für beliebige Außendimension). Sein dualer Grad2 besteht aus alternierenden Bilinearformen T:X×X→V* mit P·T(R(P),x)=0 auf allen Pfaden.

Es gibt dort mindestens n(n+1)/2 unabhängige Formen aus den gemeinsamen Transportern: T(x,y)=G_h(x)×G_h(y) und die polarisierten Formen für zwei verschiedene h. Die Pfadbedingungen sind wegen G_h R(P) parallel P klar; ihre Unabhängigkeit folgt aus dem vollen gemeinsamen Zeilenrang 3n. Für den 79er ist der transponierte Grad-2-Rang genau15=5·6/2, Grad3 null; auch für den echten 86er-Gadget bleibt er 15. Eine allgemeine Gleichheit oder allgemeines Verschwinden des transponierten Grads 3 habe ich nicht als Voraussetzung benutzt.

[N] hilbert_general2.py prüft die Module in Originaldimension drei vollständig über F₂, einschließlich jedes Quadrats, des gesamten Grads 3, der unabhängigen Transporterrechnung, Normalenrang, Zeilenrang, Syzygien, lokalen/nichtlokalen Rest und Preisformel. Prüfsteine:

| Verfahren | m | r | Ω | κ | n | e | z | d_loc | d_nl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| echter 79er | 16 | 79 | 17 | 1 | 5 | 2 | 1 | 1 | 0 |
| nichtminimaler 121er | 16 | 121 | 33 | −16 | 0 | 48 | 16 | 48 | 0 |
| 79er + Duplikatpaar | 16 | 81 | 19 | 1 | 5 | 2 | 1 | 1 | 0 |
| echter Gadget-86er | 16 | 86 | 24 | 0 | 5 | 5 | 1 | 2 | 0 |
| direkte Summe zweier 79er | 32 | 158 | 34 | 2 | 10 | 4 | 2 | 2 | 0 |

[N] Die besonders naheliegende Behauptung, eine volle Ω-Gewichtsrelation u würde schon durch ihren Klassenwert Σ u_t p_t⊗y_t direkt einen linearen Syzygienvektor liefern, ist falsch. Der echte 79er liefert für beide 9-Stellen-Relationen den Gegenbefund; kein Kreuzprodukt ihres Klassenwertes liegt in V₀. Die Syzygien haben Dimension2, aber ihr Klassenbild ist nicht dieses vorgegebene Bild von Λ. Der vollständige 42-Label-Test zeigt außerdem, dass kein nichtnulliger einheitlicher skalarer Rahmenmultiplikator für diesen direkten Λ→E-Ansatz existiert. Das erklärt, warum die vorangegangene Suche nach einem elementweisen Λ-Injektor kein Erfolg sein konnte. syzygy_bridge.py.

[N] Als kurze unabhängige Gegenkontrolle zur qualitativen Inzidenzidee: gleichzeitig überlappende L8-Pappus-Atome über F₃ aus verschiedenen vollständigen Netzen liefern bei kleinen dichten Stichproben zu viele Sternrelationen, also viel zu geringe Breite nach Quotient. Die 2808 L8-Supports in PG(2,3) (ein Projektivorbit mit globalen Farbpermutationen) gruppieren sich in 312 volle Neun-Zellen-Netze. Zwei verschiedene volle Netze teilen höchstens einen Term. Die heuristische dichte Auswahl und zufällige lineare Unterräume der Gewichtszeilen brachten keinen neuen oberen Wert. Das ist kein Ausschluss anderer Konstruktionsgeometrien. Die vorliegende Lieferung macht keine neue Konstruktionsbehauptung; ich vermeide eine große weitere Suche in derselben atomaren Overlay-Klasse.

## 7. Was sich ergibt

- Der Hilbertmodul ist ein neuer, rein binärer, allgemeiner Beweisrahmen. Er identifiziert Transporter, Normalenrang, Zeilenspann, den e-Parameter und die Scheitelformeln ohne generische Parameterauswahl. Er gilt auch an nichtminimalen Beispielen und unstraffen Rollen. Für Lean dürfte die kurze Injektion und Grad-2/3-Rechnung weit einfacher sein als viele separate bewegte Rahmenfälle.
- Der vollständige D=0-Bereich erreicht erstmals ohne die Zusatzannahmen aus VI den Schwellenwert m≥11k bei Straffheit. Für strikte Trennung muss die jetzt explizite Gleichheitslage des §5 fallen oder vom allgemeinen Verfahren quantitativ ferngehalten werden.
- Es bleiben zwei wesentliche allgemeine Hürden: der Unterschied κ−k und nichtlokale Restdimensionen d_nl. Die Formel (R) sagt konkret, welchen Preis man für diese beiden Dimensionen verbessern muss. Nächste Hebel: etwa ein Beweis, dass d_nl in einer minimalen Gegenbreite durch e_D oder den Projektordefekt bezahlt wird, oder eine verbesserte κ-Abschätzung. Keine exakte Gesamtsteigung.

## 8. Reproduktion

ZIP mit vollständigen Python-Standardbibliotheks-Checks, POSIX run.sh, deterministischer Referenz ohne Zeiten und SHA256SUMS. Kein Lean ausgeführt. Kein Repo geändert.
