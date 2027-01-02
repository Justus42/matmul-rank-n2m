Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff VI: F₈-Zyklen, gemeinsame Restkoeffizienten und Farbklebung

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Repo nur lesend, Referenz [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an Nachtberichte IV (Zweitrahmen) und V (straffe Projektion). H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Kein Lean-Lauf, keine Statussetzung, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Zwei verschiedene F₈-Frobeniuszyklen kontrollieren den gemeinsamen Endpunktmomentraum; neuer Preis (Z2), keine Beschränkung der Kanalzahl. | H/N | Minimale Gegenbreite zur Steigung α<5, beliebiges ε |
| Zwei Rahmen desselben Zyklus können außerhalb Λ höchstens 2ε/(5,5−α) gemeinsame Dimensionen haben. | H/N | Dieselbe Lage; bei Straffheit keine gemeinsame Dimension außerhalb Λ |
| Die Dreifachverklebung ist genau ein reeller (hier binärer) Spurkern. Ihr 6-Koeffizienten-Seed hat Rang 11, jeder echte Quotient kostet mindestens zwei je Dimension. | H/N | Beliebige Rahmenbreite; konkrete Gegenprobe zum unbedingten Preis 2j |
| Restgraph mit D=0: Alle nichttrivialen Erweiterungskanäle kommen aus **gemeinsam an allen sieben Punkten auftretenden Koeffizienten**. Vollständige Normalform (G0), (G1). | H | Straff, gemeinsamer erster Rahmen, D=0 |
| Beim Restgraphen D=0 sind ausgerichtete Farbzerlegungen der Ausnahmeanteile unmöglich. Dies erklärt den Fehlschlag eines Konstruktionspiloten (nicht nur gescheiterte Zufallssuche). | H/N | D=0, beliebige Breite und Restdimension, Zusatzannahme der gleichzeitigen Basis |
| Im D=0-Rest: **m ≥ 17k−6λ** und **m ≥ 7z+6a** (z=k/2, a=dim gemeinsamer Koeffizientenraum, λ=dimΛ). Insbesondere m≥11k, falls λ≤k oder a≥5z/2. | H | Straff, D=0; zweite Schranke mit minimaler Gegenbreite |
| Keine neue unbedingte Steigungszahl. | Grenze | Nachtwert bleibt 541341/110693, Gegenlese offen |

**Urteil zuerst.** Ich habe die Nacht nicht mit einer weiteren Dezimalstelle der alten LP fortgesetzt. Die neue Struktur betrifft die gleichzeitige Gültigkeit mehrerer bewegter Rahmen und den physisch gekoppelten Restgraphen. Letzterer hat jetzt eine Erscheinungsform, die zwischen echten gemeinsamen Koeffizienten und sieben Ausnahmeanteilen unterscheidet. Bei D=0 reichen bloße Linienintegrabilität und voller Normalenrang ausdrücklich NICHT, um ihn global zu spalten; es gibt ein genaues abstraktes Gegenmodell. Die Farbkopplung ist wesentlich. Die neuen Schranken sind noch nicht die gesuchte allgemeine Körpertrennung.

## 1. F₈ und zwei Frobeniuszyklen [H]

Notation aus V: r=5m−k, Ω linke Rang-zwei-Stellen, ε=r+|Ω|−6m, U_B der duale Ω-Kern (Dimension u_B), Λ der gemeinsame Kern aller Punkt-Farb-Summen, λ=dim Λ. Für u∈U_B setze

    w_{P,c}(u)=Σ_{t∈Ω : P_{t,c}=P} u_t R_t(P).
    W = im(u ↦ (w_{P,c})_{P,c}), dim W = u_B−λ.

W ist ein binärer Raum. Je Farbe gilt Σ_P w_{P,c}=0, weil u∈ker Γ_B. Bezeichne den skalaren 6-dimensionalen Nullsummenraum auf den sieben Fano-Punkten mit Q. Also W⊂(Q⊗X)^3. Außerdem w_{P,c}∈G_{P,c}, dem rechten Punkt-Farb-Spann aus Fables Wörterbuch ([Quelle W1–W3, §3](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/fable-beweisarchitektur.md)).

Wähle v∈F₈³ mit binär unabhängigen Koordinaten; a(P)=v·P identifiziert die sieben Punkte mit F₈*. Die skalaren Funktionen a^j, 1≤j≤6, bilden eine Basis von Q über F₈. Fanos Hamming-Lemma (Ü) und das exakte gemischte Momentkriterium aus V (H dort) besagen:

    im(F_v) ⊂ W ∩ (S_v ⊗ X)^3,
    S_v = span(a,a²,a³,a⁵) = a·Aff(P).
    dim im(F_v) ≥ max(0,2k−λ).

Hier F_v=d_v T_v aus IV; im straffen Fall ist der erste Einschluss eine Gleichheit (V, (EM)). Außerhalb der Straffheit ist nur der Einschluss nötig. Jeder v mit Moore-unabhängigen Koordinaten ist zulässig für IV (gegebenenfalls den inneren Basiswechsel über einer Erweiterung nehmen). Unter v→v² bzw. v⁴ ergeben sich:

    S_1 = span(a,a²,a³,a⁵),
    S_2 = span(a²,a³,a⁴,a⁶),
    S_4 = span(a⁴,a⁵,a⁶,a).

Die drei komplementären Zweierblöcke sind B_1=span(a⁴,a⁶), B_2=span(a,a⁵), B_4=span(a²,a³). Sie zerlegen Q direkt. Sei e_i die jeweilige Blockprojektion mit Kern S_i. Schreibe t'=dim W und

    d_C = Σ_i dim e_i W − t' ≥ 0     (ein Frobeniuszyklus C).

Da dim e_i W=t'−dim(W∩ker e_i), gilt

    d_C ≤ 2u_B+λ−6k.                         (Z1)

Sei W_C^0 die Summe W∩(B_i⊗X)^3. Dann ist W_C^0 genau der Teil von W, dessen drei Blockprojektionen wieder in W liegen. Es gilt codim_W W_C^0≤2 d_C: im direkten Raum W^+=Σ e_iW hat W Kodimension d_C; jedes e_iW∩W verliert also höchstens d_C. Summation liefert dim W_C^0≥(t'+d_C)−3d_C.

### 1.1 Zwei Zyklen genügen [N/H]

Modulo Multiplikation von v mit einem nichtnulligen Feldskalar gibt es 24 Moore-Rahmen, aufgeteilt in acht Frobeniuszyklen. Der Prüfer projectors.py berechnet auf Q alle zugehörigen Projektionen exakt, in einem festen Koordinatenmodell mit den ersten sechs Werten (der siebte ist deren Summe).

Für jedes der 28 Paare verschiedener Zyklen gilt:

- Für sechs der sieben Punkte P spannen die sechs Zeilenfunktionale w ↦ (e_i w)(P) den 5-dimensionalen Annullator von h_P=1+δ_P in Q*.
- Am siebten Punkt ist ihr Rang 3.

Die Annullation von h_P ist auch von Hand klar: für a(P)=a₀ haben die zwei Fourierkomponenten eines Blocks dort beide Wert 1, ihre Summe ist null. Rang 5 bzw. 3 ist nachgerechnet über F₈ (alle 28 Paare, kein Suchlimit). Für den Satz genügt sogar ein einziges Paar, z.B. v=(1,2,4) und v'=(1,2,5) in F₂[x]/(x³+x+1).

Wähle zwei Zyklen C,C', setze W₀=W_C^0∩W_C'^0. Dann

    dim W₀ ≥ t'−2(d_C+d_C').

Dieser Unterraum ist durch Frobeniusabstieg binär definiert. Für w∈W₀ liegen e_iw wieder in W; an jedem der sechs guten Punkte P gehören alle ihre Werte zu G_{P,c}. Daraus folgt für jede Farbe c und alle Q,R≠P:

    w_{Q,c}+w_{R,c} ∈ G_{P,c}.

Denn δ_Q+δ_R als Auswertungsfunktional auf Q annihiliert h_P und ist somit eine Kombination der sechs Zeilenfunktionale. Für jedes Paar Q,R bleiben mindestens vier gute P übrig. Vier verschiedene Fano-Punkte spannen V=F₂³ (eine Gerade enthält nur drei). Also gilt

    V⊗(w_{Q,c}+w_{R,c}) ⊂ D_c.

Wegen Σ_P w_{P,c}=0 und sieben ungerade, spannen alle Differenzen sämtliche Werte: w_{P,c}=Σ_{Q≠P}(w_{P,c}+w_{Q,c}). Nennt man X_c' den gemeinsamen binären Koeffizientenspann aller Werte der Farbe c aus W₀, folgt

    V⊗X_c' ⊂ D_c,  dim W₀ ≤ 6 Σ_c dim X_c'.

Verwende Fables Einsetzlemma in einer kleinsten Gegenbreite zur Schranke R≥αm, α<5: für jeden binären U'⊂X mit j=dim U' gilt nach Nachtbericht V

    Σ_c dim(D_c∩(V⊗U')) ≤ (α−3)j+ε,
    bei ε=0 strikt für j>0.                 (DI)

Setze U'=Σ X_c'. Dann 3Σ dim X_c'≤(α−3)j+ε und wegen α−3>0, j≤Σ dim X_c':

    Σ dim X_c' ≤ ε/(6−α).

Daher die breitenunabhängige Preisformel

    u_B−λ ≤ 2(d_C+d_C')+6ε/(6−α),
    **7u_B+5λ ≥ 24k−6ε/(6−α)**.            (Z2)

Sie ist algebraisch anders als der ZR-Preis aus IV: sie benutzt den zweiten Rahmen an 6 konkreten Stellen gleichzeitig und keine gemeinsame erste Transporterfamilie. Bei ε=0 ist W₀=0; insbesondere sind zwei voll gesättigte Zyklen (d_C=d_C'=0) nur bei W=0 möglich.

## 2. Zwei- und Dreierverklebung über F₈ [H/N]

### 2.1 Paarpreis

Die Schnitte zweier S-Räume desselben Zyklus sind die Zweierblöcke, z.B. span(a²,a³). Für ein Element dieses Schnittes gilt je Farbe

    w_{P,c}=a(P)² x_c+a(P)³ y_c, x_c,y_c∈F₈⊗X.

Die drei binären Komponenten der beiden Koeffizienten bilden insgesamt sechs Vektoren aus X. Betrachte zunächst die universellen sechs unabhängigen Koeffizienten. Ihr Saatraum D_seed⊂V⊗F₂⁶ entsteht aus allen P⊗Tr(γ(a²x+a³y)), γ∈F₈. Sein Rang ist 15; sein Annullator hat Dimension 3 und ist ein Rangmetrikraum mit allen Nichtnullmatrizen vom Rang 3. Analytisch: ein Annullator ist ein Paar F₂-linearer Abbildungen f,g:F₈→F₈ mit a² f(a)+a³ g(a)=0. Also f(a)=a g(a); der linearisierte Polynomansatz g=b a+c a²+d a⁴ erzwingt c=d=0, f=b a². Das gibt die behaupteten drei Dimensionen bzw. Rang 3.

Für einen beliebigen Quotienten der sechs Koeffizienten (Dimension j) hat der Saatraum die folgenden Minimalränge, vollständig nachgerechnet über sämtliche 2825 Teilräume von F₂⁶:

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Paar-Saatrang | 0 | 3 | 6 | 8 | 11 | 14 | 15 |

Insbesondere mindestens 5j/2. Die Tabelle gilt auch für die beiden Konjugate. Auf einen beliebigen Raum solcher Paarrelationen ist der Preis additiv nach führenden Koeffizientenslots übertragbar: wähle eine F₈-Basis des Raums, führe für jedes Basiselement sechs formale binäre Koeffizienten ein. Der physische Koeffizientenraum entsteht als Quotient dieses direkten Summenraums. Filtere den Quotientenkern nach den Sechser-Slots. In jedem führenden Slot liegt der Kern des Bildes in V⊗K_i, wo K_i der führende Teilraum des Koeffizientenkerns ist. Damit ist der Gesamtrang des Saatbildes mindestens die Summe der tabellierten Quotientenränge ≥ (5/2)j. Dasselbe Argument wird unten für die zweite Saat benutzt.

Für jede Farbe c sei j_c die Dimension aller in ihren Paarrelationen auftretenden binären Koeffizienten (die drei Farben dürfen sich überlappen). Dann enthält D_c in V⊗X'_c mindestens 5j_c/2 Dimensionen. Die Dimension b des gemeinsamen Paarraums in W ist höchstens 2Σj_c, denn die Punktwerte je Farbe sind durch zwei F₈-Koeffizienten in X'_c eindeutig bestimmt. Aus (DI) folgt

    (5,5−α)Σ j_c ≤ ε,
    **b≤2ε/(5,5−α)**.                      (P8)

Insbesondere sind in einer straffen minimalen Gegenbreite die drei F_v/Λ eines Zyklus paarweise disjunkt. Das ersetzt keine Dreierdirektheit; hier ist eine wirkliche neue Trennung zwischen den beiden Problemen.

### 2.2 Der genau verbleibende zyklische Spurkern

Seien U_i=W∩(S_i⊗X)^3 für einen Zyklus. Sie sind Frobeniuskonjugate. Der Kern der Additionsabbildung U_1⊕U_2⊕U_4→W ist definiert über F₂, wobei Frobenius die drei Komponenten zyklisch permutiert. Seine Dimension b_tr über F₈ ist gleich der binären Dimension seiner Fixpunkte. Die Fixpunkte sind genau die Tripel (w,w²,w⁴) mit Tr(w)=0 (Frobenius nur auf Koeffizienten und Punktwerte). Das ist der elementare Galoisabstieg für Vektorräume; b_tr ist also die Dimension eines binären Spurkerns, nicht die F₈-Dimension eines Schnittes.

Für w∈U_1 mit Tr(w)=0 erhält man je Farbe

    w_P = a x + a² x^[2] + a³ y + a⁵ y^[4].

Denn die beiden Frobeniusbahnen der Exponenten auf Q sind {1,2,4} und {3,6,5}; in S_1 fehlen a⁴ und a⁶. Die Nullspur erzwingt jeweils die konjugierten Koeffizientenpaare. Die entsprechende Saat hat Rang 11 und folgende Quotientenminima (wieder 2825 Teilräume):

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spur-Saatrang | 0 | 2 | 4 | 6 | 8 | 10 | 11 |

**Gegenprobe:** Der volle 6-Koeffizienten-Kanal hat Rang 11<12. Eine unbedingte Behauptung, alle zyklischen Verklebungen kosteten zwei je Dimension, ist falsch. Der Saatraum wurde unabhängig von jedem Brent-Verfahren berechnet.

Im straffen minimalen Gegenbeispiel muss jedes nichtnullige Spur-Element in einer aktiven Farbe alle sechs unabhängigen Koeffizienten haben, denn jeder echte Quotient würde (DI) verletzen. Daher ist auf dem binären Spurraum je Farbe die Abbildung auf eine beliebige einzelne der sechs Koeffizienten injektiv (auf dem Farb-Bildraum, nicht notwendig auf dem Gesamtraum).

Sei Z_H der gemeinsame Nullraum der maximalen binären Transporter G:X→V auf Ω (mit G R_t(P)=P h_t für jedes P auf der betreffenden Ω-Geraden). Diese Familie enthält nach Körpererweiterung die gemeinsamen Transporter aus IV. Für ein Spur-Element gilt wie in V

    G(w_P/a)=λ_G P,    Gx=0.

Weil G binär, ist auch Gx^[2]=0. Die linearen Funktionen a,a²,a⁴ bilden eine Basis aller linearen Punktfunktionen; der Vektor der drei Punktkoordinaten P hat in jeder dieser Basisrichtungen einen nichtnulligen Koeffizienten. Im Ausdruck G(w/a)=Gx + aGx² + a²Gy + a⁴Gy⁴ fehlt die a-Richtung. Folglich λ_G=0 und Gy=0. Alle sechs binären Koeffizienten liegen in Z_H.

Mit z_H=dim Z_H erhält man für den straffen Fall:

    b_tr ≤ Σ j_c,   (11/6)Σ j_c ≤ (α−3)z_H,
    **b_tr ≤ (6/11)(α−3)z_H**.              (S8)

Der erste Schluss nutzt die Injektivität je Farbe, der zweite denselben führenden Slotfilter wie §2.1 mit 11j/6 statt 5j/2. Insbesondere b_tr=0 für z_H≤5. Da dim U_i≥2k−λ, folgt nun

    **u_B+2λ+b_tr ≥ 6k**.                   (G8)

Die neue Information ist der explizite Spurkern im festen binären Restzeilenraum. Ein allgemeines Verschwinden gilt nach den Saatrechnungen gerade nicht automatisch.

## 3. Ein genauer Restgraph bei D=0 [H]

Nun **zusätzliche Voraussetzungen**, keine Behauptung für alle Verfahren: Das Verfahren ist straff und die erste gemeinsame Transporterfamilie hat binäre Form, Dimension n, mit surjektiver Koeffizientenabbildung

    X → V⊗H,    R_t(P) ↦ P⊗h_t,
    dim H=n,    Z=Kern, z=m−3n.

Weiter voller Normalenrang span(n_t⊗h_t)=V⊗H und für alle Pfadgeneratoren (auch Y) liegt ihr Bild in Sym²(V)⊗H. Das ist die straffe gemeinsame Lage aus IV/V und Fables Wörterbuch; die folgende Reduktion benötigt nur die ausdrücklich formulierten Eigenschaften. Für die Zählungen sei k>0. In den früheren Rahmenprofilen gilt n≥3k.

Die Ω-Endpunkttensoren P²⊗h_t spannen bereits ganz Sym²(V)⊗H. Beweis: ein annihilierendes Funktional verschwindet auf der Polarform jeder Geraden bei h_t. Der volle Normalenrang lässt seine gesamte Wechselkomponente verschwinden. Danach verbleibt eine lineare Abbildung F:H→V* mit F(h_t) parallel n_t (da sie auf den beiden Endpunkten verschwindet). Aus vollem Normalenrang folgt, dass V⊗im F im Raum symmetrischer Matrizen liegen müsste. Das geht nur für F=0.

Sei

    D=V₀∩(V⊗Z),  dim D=2m−k−6n=2z−k.

In dieser Runde untersuche ich **D=0**, also k=2z. Wähle eine lineare Sektion X=(V⊗H)⊕Z. Dann ist V₀ der Graph genau einer Abbildung

    φ:Sym²(V)⊗H → V⊗Z.

### 3.1 Gemeinsame und sieben außergewöhnliche Koeffizientensektoren

H_{P,c} sei der Spann der h_t mit Endpunkt P und Farbe c; H_P=Σ_c H_{P,c}. Da V₀→Sym²(V)⊗H bijektiv und D₁,D₂,D₃ direkt sind, ist H_P=⊕_c H_{P,c}. Die sieben P² besitzen genau die eine Relation Σ_P P²=0. Voller Spann liefert somit

    Σ_P dim H_P − dim ∩_P H_P = 6n.

Mit H_* = ∩ H_P sind die sieben annihilierenden Defekträume H_P^⊥ direkt (ihre Dimensionssumme ist n−dim H_*). Es gibt deshalb eine gemeinsame Zerlegung

    H=H_* ⊕ ⊕_{P≠0} H^{(P)},
    H_Q=H_* ⊕ ⊕_{P≠Q} H^{(P)}.

Außerdem

    H_* = ⊕_c H_{*,c},   H_{*,c}=∩_P H_{P,c}.

Denn für h∈H_* zerlegt sich Σ P²⊗h=0 in den drei direkten Farbspannen. In jeder Farbe müssen alle sieben Koeffizienten gleich sein (einzige Relation). Das erzwingt eine gemeinsame Farbzerlegung von h.

Schreibe h=h_*+Σ h_P. Für h∈H_Q gilt eindeutig φ(Q²⊗h)=Q⊗f_Q(h) mit f_Q(h)∈Z, weil die Ω-Endpunktwerte im Graphen liegen. Für eine Ω-Stelle mit Normale n' gilt H^{(P)}-Anteil h_P=0 für P auf n'^⊥. In der gewählten Sektion ist f_Q(h_t) der Restanteil von R_t(Q). Auf der Gerade n'^⊥ ist er linear in Q (echte rechte R_t sind linear), also ist die Summe der drei f-Werte null.

### 3.2 Die Restkokette reduziert sich auf den gemeinsamen Sektor

Auf H_* ist f_Q für alle sieben Q definiert und Σ Q⊗f_Q=0. Fanos Hamming-Lemma gibt f_Q(h)=c(h)+L_h Q mit eindeutigem konstanten Teil c:H_*→Z.

Auf H^{(P)} gibt es sechs Werte f_Q (Q≠P). Modulo einer linearen Punktfunktion sind sie genau durch die vier Liniensummen auf den Linien nicht durch P bestimmt. Diese vier Liniensummen haben Summe null: jeder der sechs Punkte liegt auf genau zwei solchen Linien. Umgekehrt ist der Liniensummenkern genau der 3-dimensionale Raum linearer Punktfunktionen (kleine vollständige Fano-Rechnung, residual.py; auch der K₄-Inzidenzrang liefert 3). Die vier Normalen n' mit n'·P=1 haben Summe null und spannen V. Daher ist jede dieser Liniensummenformen eindeutig darstellbar als n'·v_P(h_P), mit linearer Abbildung v_P:H^{(P)}→V⊗Z.

Lokale Linearität auf Ω liefert exakt

    **c(h_*) + n_t·Σ_P v_P(h_P) = 0**      (G0)

für jede Stelle t. Σ v_P wird durch c und die W_n eindeutig bestimmt: W_n=span der h_t mit Normale n, und der volle Spann n⊗W_n impliziert, dass eine lineare Abbildung H→V⊗Z mit Nullpaarung auf diesen Tensoren identisch null ist.

Insbesondere c=0 ⇒ alle v_P=0 ⇒ φ ist eine globale lineare Sektionsänderung (f_Q auf allen Sektoren linear in Q). Das ist nicht bloß ein lokaler Test. Allgemeiner gilt **im c=Z**: projiziere Z auf Z/im c, dann verschwinden dort alle Koketten modulo einer Sektionsänderung. In einer entsprechenden Sektion haben sämtliche Ω-Rechtswerte keinen Restanteil in diesem Quotienten. Ihre Klassen könnten dann nicht E/V₀ erzeugen, weil V₀ dort ebenfalls keinen Restanteil besitzt. Die Klassenbasis (straff) erzwingt den fehlenden Rest auf null.

Sei a=dim H_*, a_d=dim H_{*,d}. In einer minimalen Gegenbreite ist c auf jedem H_{*,d} injektiv. Sonst liefert ein h≠0 in seinem Kern eine 3-dimensionale rechte Unterbreite U' (die lineare Sektion auf V⊗h), auf der allein D_d alle sechs P²⊗h enthält. Einsetzen streicht mindestens 3·3+6=15 Produkte, also entsteht eine kleinere Gegenbreite zur Schranke α<5. Folglich

    z ≤ a ≤ 3z,  a_d ≤ z.

**Nicht** behauptet ist die Injektivität von c auf ganz H_*; Bilder verschiedener Farben können sich schneiden.

### 3.3 Echte Farbmarkierung gibt sogar eine kanonische Restgauge

Sei r_d die Projektion H→H_{*,d} entlang der Zerlegung, π_{Q,j}:H_Q→H_{Q,j} die Punkt-Farb-Projektion. Setze c_d=c|H_{*,d}. Für jede exceptional-Komponente H^{(P)} und jedes Farbenpaar (d,j) hat die Liniensumme

    Σ_{Q∈L} c_d r_d π_{Q,j}(h_P),     L nicht durch P,

wieder gerade Parität über die vier Linien und ist deswegen n·s_P^{d,j}(h_P). Für eine Ω-Stelle gilt Σ_{Q∈L_t} π_{Q,j}(h_t)=h_t (die Farbe j kommt genau einmal vor). Auf H_* wirkt π_{Q,j} als gemeinsame Projektion. Daraus

    n_t·Σ_P s_P^{d,j}(h_P) = [d≠j] c_d(h_{*,d}).

Voller Normalenrang erzwingt s^{d,d}=0 und die Gleichheit der beiden s^{d,j} für j≠d. Nenne diese v_d; durch (G0) und Eindeutigkeit ist Σ_d v_d=Σ_P v_P.

Wähle je d eine feste andere Farbe j(d)≠d. Definiere auf den zulässigen H_Q die alternative Kokette

    f'_Q(h)=Σ_d c_d(r_d h) + Σ_d c_d(r_d π_{Q,j(d)} h).

Sie hat auf H_* denselben konstanten Teil wie f_Q und auf jedem H^{(P)} dieselben vier Liniensummen (v_P). Daher unterscheiden f und f' sich durch eine einzige globale lineare Sektionsänderung V⊗H→Z. In dieser Gauge gilt auf jeder Ω-Stelle:

    **Rest R_t(P_{t,c}) = Σ_{d:j(d)≠c} c_d(h_{*,d})**.      (G1)

Wesentlich: Der Rest hängt hier nicht mehr von der Fano-Punktlage ab, nur von Farbe und den gemeinsamen Koeffizienten. Man darf j(d) frei unter den beiden anderen Farben wählen. Das ist eine allgemeine strukturelle Kopplung, keine Klassifikation kleiner Restpaletten.

## 4. Konsequenzen und exakte Resthürde für D=0 [H]

### 4.1 Die drei Rahmen sind im Restgraph direkt

Bei D=0 ist die Punkt-Spannabbildung G_{P,c}→H_{P,c} injektiv (ein nichtnulliger Rest allein gäbe P⊗Z∩V₀≠0). Für w∈W∩(S_v⊗X)^3 liefert die affine Hamming-Form w_P/(v·P)=x₀+XP die Transporteridentität aus V: G_h x₀=0, G_h X=λ_c(h)I. Daher ist in der gemeinsamen Koeffizientenprojektion der Punktwert genau

    w_{P,c} ↦ P⊗((v·P) λ_c),   λ_c∈H_{*,c}⊗F₈.

Kein Zusatz über kleine z nötig. Für drei linear unabhängige v sind ihre im(v)-Punktwertfelder direkt, da die drei linearen Funktionen v·P unabhängig sind und die Projektionsabbildung auf jedem Punktspann injektiv ist. Somit ist bei D=0 insbesondere der zyklische Spurkern null, auch wenn z groß ist. Aus §2:

    u_B+2λ≥6k.

Die straffe Auffaltung (V, F) gibt 3u_B≤|Ω|=m+k. Kombiniert:

    **m≥17k−6λ**.                          (R1)

Ferner λ≤|Ω|−3n=z+k=3z, weil Λ jede normale Transporterpaarung annihiliert (IV). Falls m<11k, muss nach (R1) **k<λ≤3k/2** gelten. Insbesondere der D=0-Bereich mit λ≤k liegt auf bzw. oberhalb der zur Körpertrennung wichtigen Schranke m=11k; das ist noch keine strikte Trennung bei Gleichheit.

### 4.2 Preis großer gemeinsamer Farbraumanteile

In Sym²(V)⊗H seien Π_c die drei Farburprojektionen. Identifiziere n⊗h mit der alternierenden Matrix (p qᵀ+q pᵀ)⊗h. Sie ist die Summe der drei P_c²⊗h. Auf einer Ω-Stelle ist daher

    diag Π_c(n_t⊗h_t) = P_{t,c}⊗h_t.

Auf alternierenden Tensoren mit Koeffizienten in H_* wirken Π_c als I⊗π_c und behalten Alternation, haben also Diagonale null. Die gemeinsame lineare Abbildung zu den beiden ersten Endpunkten hat folglich Rang höchstens 3(n−a). Das ist gerade eine Rangobergrenze der Projektion des rechten Ω-Faktor-Spanns nach F₂²⊗(V⊗H).

In Gauge (G1) hat der verbleibende Rest der rechten Ω-Faktoren Rang höchstens Σ_d dim im c_d = a: je d sitzt sein Anteil in nur einer festen inneren Richtung (die Farbe j(d) ist dort null). Somit

    rank span(B_t:t∈Ω) ≤ 3n−2a,
    u_B ≥ (3n+3z)−(3n−2a)=3z+2a.

Vergleich mit 3u_B≤3n+3z liefert n≥2z+2a und

    **m ≥ 7z+6a**.                         (R2)

Also ist der D=0-Bereich mit a≥5z/2 ebenfalls bei m≥11k (k=2z). Für m<11k muss z≤a<5z/2 sein. Wieder: außerhalb D=0 bzw. ohne die genannten Rahmeneingänge ist das keine globale Steigungsaussage.

### 4.3 Warum der einfachste Konstruktions- und Beweisversuch nicht mehr nötig ist

Nenne die Ausnahmeanteile **ausgerichtet**, wenn es für jedes H^{(P)} eine einzige Basis gibt, sodass an allen sechs Punkten Q≠P die Farbzerlegung durch Zuweisung der jeweiligen Basisvektoren zu den drei Farben entsteht, bis auf Scherungen in H_* (Basisvektor e wird bei Q durch e+s_Q(e) vertreten, s_Q(e)∈H_*). Gemeinsame H_{*,d} bleiben dabei ihre fest markierte Farbe. Die Zuweisung darf von Q und e abhängen.

**Satz.** Voller Normalenrang und ein nichtnulliger gemeinsamer Sektor sind in einer ausgerichteten Lage unvereinbar.

Beweis. Fixiere einen Ausnahmebasisvektor e aus H^{(P)}. Eine Stelle t mit nichtnulligem e-Koeffizienten muss auf einer der vier Linien nicht durch P liegen und die drei Punktfarben von e auf dieser Linie müssen sämtlich verschieden sein. Voller Normalenrang (projiziert auf den e-Koeffizienten) fordert mindestens drei solche Linien. Die vier Linien sind die vier Knoten von K₄, die sechs Punkte ihre Kanten. Ist an drei Knoten jede der drei Kantenfarben einmal vertreten, gilt das auch am vierten: je Farbe ist seine Anzahl 3−2·(Anzahl gleichfarbiger Innenkanten), also positiv ungerade; drei Farben summieren zu drei. Jede Farbe ist damit eine Paarung gegenüberliegender Kanten.

Fixiere jetzt eine gemeinsame Farbe d. Auf einer Ω-Stelle müssen an den beiden Punkten der anderen Farben j,j' die H_{*,d}-Komponenten von h_t nach der Scherzerlegung verschwinden. Sie stimmen also mit den jeweiligen Summen der Scherkomponenten r_d s_Q(e) über die aktiven Ausnahmebasisvektoren überein. Ihre Differenz ist null. Für einen festen e ist jede dieser beiden Scherfunktionen auf den vier Linien konstant auf dem jeweiligen gegenüberliegenden Kantenpaar (je zwei Normalen), also als Funktion der vier Normalen linear darstellbar: jede solche Funktion hat gerade Parität. Ihre Differenz ist ebenfalls linear und verschwindet nach Summation über die e-Koeffizienten auf allen n_t⊗h_t. Voller Normalenrang erzwingt die jeweilige Differenzfunktion schon für jeden einzelnen e null. Weil die zwei Kantenpaarungen verschieden sind, sind die beiden Scherfunktionen dadurch auf allen vier Normalen konstant und gleich. Damit ist h_{*,d} auf jeder Ω-Stelle eine feste lineare Funktion der Ausnahme-Koeffizienten, unabhängig von Normale und Rahmen. Das gilt für alle d. Die h_t liegen also in einem einzigen Graphen H_exc→H_*, der H nicht aufspannt, Widerspruch.

Bei D=0 und k>0 ist im c=Z≠0, also H_*≠0. Folglich fällt die ganze ausgerichtete Klasse, für jedes n,z. Das schließt nicht den allgemeinen Restgraphen: die Farbzerlegungen auf denselben Ausnahmeanteilen können verschiedene, nicht simultan ausgerichtete Teilraumbasen besitzen und sogar zwischen verschiedenen Ausnahmeanteilen mischen.

[N] Die K₄-Rechnung prüft alle 3⁶ Färbungen für jede der sieben fehlenden Punktlagen. In jedem Fall gibt es keine Lage mit genau drei bunten Linien, aber sechs Lagen mit vier. Separater Konstruktionspilot (nur heuristisch, nicht als Vollbeleg verwendet) für n=7,8,9,10,z=1 mit einer gemeinsamen Farbe und ausgerichteten Ausnahmebasen fand bei 200 Startlagen je n und 1000 Veränderungen je Start keine vollständige Klassenbasis (bei n=9 maximal 24 statt30, bei n=10 maximal27 statt33). Der Satz erklärt, warum eine Fortsetzung dieses Piloten sinnlos wäre.

## 5. Prüfsteine und Grenze

- [N] Beide Frobeniuszyklen: vollständige 28-Paare-Tafel und Nullsummenidentität; ein einzelner Zyklus hat nur Rang 3 statt5 in allen sieben Auswertungszeilen (explizite negative Kontrolle).
- [N] Saat-Quotienten: zwei unabhängige vollständige Tafeln über je 2825 Teilräume. Die Spur-Saat zeigt ausdrücklich, warum der Preis 2j nicht global übertragen werden darf.
- [N] Der lokale Linienintegrabilitätstest ohne Farbspaltung hat ein Gegenmodell: für skalaren Rest Z=F₂ besitzt der Quotient Hom(Sym²V,V)/globale Sektionen Dimension15. Die sieben linearen lokalen Zwangsräume haben jeweils Rang7; ihre Annullatoren K_n im 15-dimensionalen Raum bilden ein abstraktes Koeffizientenmodell mit span(n⊗K_n) vom vollen Rang45. Also folgt aus voller Normalenspannung und lokaler Integrabilität allein nicht die globale Sektion. Der reine lineare Normalenkonduktor zu diesen sieben lokalen Zwangsräumen ist sogar null. residual.py liefert das exakte Modell.
- [N] Auch das Fortlassen nur der Farbdirektivität ist gefährlich: im universellen Graphenparameter (ein gemeinsamer konstanter Kanal plus sieben Dreier-Ausnahmekanäle, 22 Dimensionen) mit (G0) haben die normal markierten Tensoren Rang66 und ihre Lifts um die Restklasse Rang69. Alle Orientierungen der Klasse stimmen auf den lokalen Integrabilitätskernen überein. Die Restklasse kann also tatsächlich drei zusätzliche Dimensionen erzeugen. Das ist ein abstraktes Modell, **kein** Brent-Verfahren. class_model.py.
- [N] Echter binärer 79er: m=16,r=79,|Ω|=17,u_B=λ=2, W=0, alle 24 F₈-Momentkerne Dimension2. Der nichtminimale 121er (gleiche Breite16) hat u_B=9, λ=0, alle 24 unmittelbaren Momentkerne null. Vollständiger Brent-Check; ein beschädigter Ausgangsfaktor wird verworfen. Der 79er hat z=1,k=1, also D nicht null; er ist keine Gegenprobe zu den D=0-Spezialsätzen.
- [N] Eine weitere gezielte skalare Abkürzung aus Nachtbericht II wurde verworfen: alle 3^13 relativen F₄-Diagonalskalierungen von H=M^⊥ (Rang5) relativ zu Q (Rang6) wurden exakt geprüft. Minimaler Vereinigungsrang ist 9 (126 Skalierungen), nicht ≤7, das für den direkten Relationskernpreis ≤t benötigt wäre. Der kleine Prüfer qhdiag.c mit generiertem Datenkopf ist beigefügt. Keine Aussage über beliebige Erweiterungskörper-Diagonalen.

**Was sich ergibt.** (1) Die F₈-Kopplung ist jetzt eine endliche, über beliebige Breite tragende Zweizyklen- und Spurkernstruktur. (2) Die erste Restgauge ist im schärfsten straffen Rest überraschend starr: gemeinsamer Sektor, sieben Ausnahmeanteile und ausschließlich farbabhängige Restkoeffizienten. Für einen D=0-Gegenzeugen gegen m≥11k wären gleichzeitig k<λ≤3k/2, z≤a<5z/2 und nicht ausgerichtete Farbzerlegungen nötig. (3) Der wirkliche nächste Hebel ist eine quantitative Version dieser Restgauge auch bei D≠0 bzw. ein gemeinsamer Diagonalisierungsersatz für die Ausnahmeanteile; die bisherigen lokalen Normaleneingänge allein genügen, wie die Gegenmodelle zeigen, nicht. Kein Schluss auf 79/16, 54/11 oder allgemeinen strikten Körperabstand.

## 6. Reproduktion

ZIP mit denselben kleinen Prüfungen, POSIX run.sh; Python-Standardbibliothek und C-Compiler für den F₄-Test. Keine Zeitangaben in der Referenz; SHA256SUMS. Kein Repo geschrieben und kein Lean ausgeführt.
