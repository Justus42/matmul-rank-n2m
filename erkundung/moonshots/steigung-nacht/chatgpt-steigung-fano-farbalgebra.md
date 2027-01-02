Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff IX: Die Fano-Farbalgebra ist simultan diagonalisierbar

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand des vorausgehenden Steigungsangriffs: [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an Nachtberichte VI und VIII; Repo nur lesend. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Kein Lean-Lauf, Gegenlese offen, keine Statussetzung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Fano-Farbstarrheit:** Bei vollem Normalenrang und direkter projizierter Farbzerlegung verschwinden alle gemeinsamen Koeffizienten H_*; die sieben Ausnahmeanteile zerfallen in insgesamt 42 fest markierte Fano-Moden. | H/N | Beliebige Breite; rein lineare Aussage |
| Die bislang erforderliche Zusatzannahme „ausgerichtete Farbbasen“ aus VI ist damit eine Folgerung, keine Annahme mehr. | H | Wie oben |
| **Der gesamte straffe Rest D_R=0 mit k>0 ist unmöglich**, nicht bloß sein Gleichheitsrand m=11k. | H | Binär, straff |
| Robuste Version: a = dim H_* ≤ 403275 Δ, für den projizierten Farbdefekt Δ. Nach Entfernen eines Unterraums von O(Δ) existiert dieselbe 42-Moden-Normalform. | H/N | Beliebige Breite, auch ohne Straffheit |
| Der nichtlokale Rest erfüllt d_nl≤a. Insbesondere bei Δ=0 ist der Rest rein lokal, z≤d, m≥10κ+3e. | H | Beliebige Fehlerlage |
| In minimaler straffer Gegenbreite α<5 mit Δ=0 gilt zusätzlich n≤126d. | H/Ü | Einsetzlemma aus V; keine neue globale Steigung |
| **Auch der transponierte Pfadmodul endet immer nach Grad 2.** | H/N | Jedes binäre Verfahren ⟨3,2,m⟩ |
| Sein Grad 2 bei D_R=0 ist exakt der symmetrische Quadrat-Raum der gemeinsamen Transporter; allgemein begrenzt ein gemeinsamer Radikalraum die exotischen Formen. | H/N | Ohne Straffheit |
| Eine echte binäre ⟨3,2,6⟩-Darstellung mit 46 Produkten hat n=0, aber transponierten Grad 2 der Dimension 1. | N | Gegenprobe zur unbedingten Faktorisation; nicht minimal |
| Keine neue unbedingte Steigungszahl. | Grenze | Nachtwert bleibt 4317539/882847; exakte Steigung offen |

**Urteil zuerst.** Der in VIII isolierte straffe Nullrest ist jetzt durch einen algebraischen Satz erledigt. Die entscheidende neue Idee ist, alle Farbprojektionen als Funktionen auf dem Fano-Raum zu interpolieren. Volle Normalenspannung macht daraus sechs paarweise kommutierende Idempotente. Ihre gleichzeitigen Eigenräume sind genau die geometrisch markierten Ausnahme-Moden, deren ausgerichtete Annahme wir bisher nur gesondert behandelt hatten. Das ist keine neue Liste kleiner Paletten. Die quantitative Version gibt erstmals auch einen positiven linearen Mindestpreis für den nichtverschwindenden Gesamtdefekt, allerdings mit sehr grober Konstante. Daneben habe ich den transponierten Hilbertmodul weitergeführt und einen echten Brent-Gegenzeugen zu einer plausiblen, aber zu starken Verallgemeinerung konstruiert.

## 1. Abstrakte Fano-Farbanordnung [H]

Alle Rechnungen über F₂. V=F₂³, H ein endlichdimensionaler Koeffizientenraum, n_H=dim H. Die sieben Punkte P und sieben Normalen v sind die nichtnulligen binären Dreiervektoren; L_v={P≠0:v·P=0}. Eine Stelle t hat Normale v_t, Koeffizient h_t∈H und eine geordnete Dreiermarkierung P_{t,1},P_{t,2},P_{t,3} der Punkte von L_{v_t}. Zusätzlich dürfen an einzelnen Punkten weitere farbmarkierte Koeffizienten (Y-Pfade) vorkommen. Sei H_{P,c} der Spann der Koeffizienten am Punkt P in Farbe c, H_P=Σ_c H_{P,c}, und

    S_c=Σ_P P²⊗H_{P,c} ⊂ Sym²(V)⊗H,
    P²=P⊗P (symmetrische 3×3-Matrizen),
    span(v_t⊗h_t)=V⊗H.                              (N)

Das ist der volle Normalenrang aus VIII. Der Spann Σ_c S_c ist der volle 6n_H-Raum, schon aus den Ω-Stellen: Ein annihilierendes Funktional verschwindet auf der Polarform der jeweiligen Ω-Geraden bei h_t. Nach (N) verschwindet die gesamte Wechselkomponente. Danach bleibt eine lineare Abbildung F:H→V*, mit F(h_t) parallel v_t, da F(h_t) auf L_{v_t} verschwindet. Aus (N) folgt V⊗im F im Raum symmetrischer Matrizen, also F=0.

Die sieben P² besitzen genau die eine Relation Σ_P P²=0. Daraus

    a=dim H_*, H_*=∩_P H_P;
    Σ_P dim H_P−a=6 n_H.

Damit sind die H_P^⊥ gemeinsam direkt, denn ihre Dimensionssumme ist n_H−a. Wähle eine Sektion

    H=H_*⊕E, E=⊕_Q E_Q,
    H_P=H_*⊕⊕_{Q≠P} E_Q.                            (S)

Die E_Q sind die sieben fehlenden Punktsektoren. Diese Zerlegung folgt ohne Farbannahme.

Definiere den projizierten Farbdefekt

    Δ=Σ_c dim S_c−6 n_H≥0.

Zunächst Δ=0. Dann H_P=⊕_c H_{P,c}; außerdem H_*=⊕_c H_{*,c}, H_{*,c}=∩_P H_{P,c}. Denn zerlege die Relation Σ P²⊗h für h∈H_* nach Farben. Wegen direkter S_c verschwindet jede Farbkomponente. Die einzige P²-Relation erzwingt identische Koeffizienten an allen sieben Punkten in jeder Farbe.

Tatsächlich braucht die folgende Starrheit nur direkte Punkt-Farbräume, eine feste gemeinsame Farbzerlegung von H_* und (N),(S). Nenne π_P^c die Punkt-Farbprojektion. Sie wirkt auf H_* unabhängig von P. Auf E=H/H_* induziert sie eine Projektion π_P^c auf dem Unterraum E_{≠P}. Die tatsächliche Markierung besagt

    π_P^c h_t = [P=P_{t,c}] h_t,  P∈L_{v_t}.        (F)

In den nächsten Abschnitten verwenden wir für die induzierten Projektionen auf E dieselbe Notation.

## 2. Interpolation der Farbalgebra [H]

### 2.1 Sechs globale Operatoren

Fixiere Q und Farbe c. Auf den sechs Punkten P≠Q ist π_P^c|E_Q eine lineare Abbildung nach E. Die vier Linien L_v, die Q nicht enthalten, haben Normalen v·Q=1; jeder der sechs Punkte liegt auf genau zwei dieser Linien. Die vier Liniensummen

    A_v = Σ_{P∈L_v} π_P^c|E_Q − I_{E_Q→E}

haben daher Summe null. Die vier Normalen haben ebenfalls Summe null und spannen V. Folglich ist A_v eindeutig als B_Q^c(v) mit einer linearen Abbildung in v darstellbar. Auf einer tatsächlichen Ω-Stelle ergibt (F) nach Summation über ihre drei Punkte und Projektion nach E

    Σ_{Q:v_t·Q=1} B_Q^c(v_t) h_{t,Q}=0.

Für Q mit v_t·Q=0 verschwindet der entsprechende Ausnahmeanteil. Die linke Seite ist also eine lineare Abbildung auf v_t⊗h_{t,E}. Voller Normalenrang (N), projiziert nach E, erzwingt B_Q^c=0 für jedes Q.

Nun haben die sechs Werte π_P^c|E_Q−I auf den vier Linien Nichtnullpunkt-Q die Liniensummen null. Der Kern dieser sechs-zu-vier-Inzidenz ist exakt der Raum linearer Punktfunktionen P↦L(P): Die sechs Punkte sind die sechs Kanten eines K₄, die vier Liniensummen dessen Knoteninzidenz, Rang 3 über F₂. Die linearen Punktfunktionen haben Dimension 3 und liegen im Kern.

Durch Zusammensetzen der sieben Spaltensektoren erhalten wir somit

    π_P^c = I+L_c(P) auf E_{≠P},                     (I)
    L_c:V→End(E) linear.

Da die drei Farbprojektionen Summe I haben, folgt Σ_c L_c(P)=0 auf E_{≠P}. Für jedes E_Q spannen die sechs P≠Q den ganzen Raum V; daher Σ_c L_c(P)=0 überall. Es genügen sechs globale Operatoren L_{c,i}=L_c(e_i), c=1,2 und i=1,2,3.

### 2.2 Alle sechs Operatoren kommutieren und sind idempotent

1. Für jede Farbe c ist [L_c(P),L_c(Q)] eine alternierende bilineare Funktion in P,Q (in Charakteristik zwei ist der Kommutator AB+BA). Auf h_{t,E} verschwindet sie, sobald P,Q auf L_{v_t} unabhängig liegen: (F),(I) geben gemeinsame Eigenvektoren. Die Kreuzprodukte P×Q sind v_t. Wegen (N) verschwinden die drei Koeffizienten-Kommutatoren identisch. Also kommutieren die drei L_{c,i} in jeder Farbe, auch in der dritten Farbe L_3=L_1+L_2.

2. Aus der Idempotenz π_P^c auf E_{≠P} folgt dort L_c(P)^2+L_c(P)=0. Wegen Schritt 1 ist dieser Ausdruck linear in P. Für jedes E_Q spannen die sechs P≠Q den ganzen V; daher sind alle L_{c,i} idempotent auf E.

3. Entwickle die kommutierenden Operatoren der dritten Farbe. Daraus folgen für i≠j

    [L_{1,i},L_{2,j}]+[L_{1,j},L_{2,i}]=0.

Damit ist [L_1(P),L_2(P)] linear in P. Auf E_{≠P} verschwindet sie wegen Orthogonalität der Punkt-Farbprojektionen. Wieder spannen sechs Punkte V, daher verschwinden auch alle Diagonalkommutatoren [L_{1,i},L_{2,i}].

4. Somit ist [L_1(P),L_2(Q)] eine alternierende bilineare Funktion von P,Q. Auf den Ω-Eigenvektoren verschwindet sie für P,Q∈L_{v_t}. Mit (N) verschwinden die übrigen gemischten Kommutatoren.

Alle sechs Operatoren sind also gemeinsam über F₂ diagonalisierbar. Der elementare Beweis ist die wiederholte Zerlegung nach Kern und Bild eines Idempotenten, die von allen anderen kommutierenden Operatoren erhalten werden.

### 2.3 Die 42 gemeinsamen Eigenmoden

Ein gemeinsamer Eigenraum ist durch zwei lineare Formen ℓ1,ℓ2∈V* beschrieben; die dritte lautet ℓ3=ℓ1+ℓ2. Auf E_Q sind für jeden P≠Q die Projektionen I+L_c(P) paarweise orthogonal. Deshalb kann eine nichtnullige Eigenkomponente eines Vektors aus E_Q nicht gleichzeitig ℓ1(P)=ℓ2(P)=0 für P≠Q haben. Das Paar (ℓ1,ℓ2) muss unabhängig sein und gemeinsamen Kern F₂Q besitzen.

Die Eigenkomponenten von E_Q liegen also genau in den sechs Eigenmoden mit diesem missing point Q. Da E die direkte Summe der E_Q ist, ist jedes E_Q selbst Summe dieser Eigenräume. Über alle sieben Q gibt es 42 mögliche Moden, keine zusätzlichen. Auf den sechs Punkten P≠Q ist die Farbe einer Mode die eindeutige c mit ℓ_c(P)=0. Jede der vier Linien nicht durch Q ist bunt. An einer Ω-Stelle können nur Moden gleichzeitig auftreten, die auf ihrer Linie dieselbe Dreiermarkierung besitzen.

Damit ist die in VI noch angenommene simultane Ausrichtung **hergeleitet**, einschließlich der Möglichkeit verschiedener ursprünglich nicht ausgerichteter Farbbasen und Mischungen zwischen den Ausnahmeanteilen.

### 2.4 Die gemeinsame Farbe verschwindet

Es bleibt, die Sektionen zurück in H zu betrachten. Für eine Mode E_ℓ⊂E_Q und P≠Q gibt es eine eindeutige Scherung s_{P,ℓ}:E_ℓ→H_* mit e+s_{P,ℓ}(e)∈H_{P,c_ℓ(P)} (nimm die richtige Farbprojektion von e). Zerlege H_* nach den fest markierten gemeinsamen Farben, r_d die Projektion auf Farbe d.

Fixiere d und die beiden anderen Farben j,j'. Auf einer Ω-Stelle mit Koeffizient h_t=h_{*,t}+Σ_ℓ e_{t,ℓ} müssen an den beiden Punkten der Farben j und j' die gemeinsamen d-Anteile nach Rücknahme der Scherungen null sein. Daher

    r_d h_{*,t} = Σ_ℓ r_d s_{P_{v_t,j}(ℓ),ℓ}(e_{t,ℓ})
                = Σ_ℓ r_d s_{P_{v_t,j'}(ℓ),ℓ}(e_{t,ℓ}).

Hier P_{v,j}(ℓ) ist der Punkt der Farbe j der Mode auf L_v. Für eine feste Mode sind dies auf den vier Normalen v·Q=1 jeweils zwei mögliche Punkte, jeder zweimal. Die beiden Scherfunktionen sind daher jeweils linear in v auf diesen vier Normalen darstellbar (Summe null). Ihre Differenz verschwindet auf allen v_t⊗h_{t,E}; (N) erzwingt die Gleichheit für jede Mode separat. Die beiden Zweierpartitionen der vier Normalen für j und j' sind verschieden, ihre gemeinsame Verfeinerung hat vier Zellen. Deshalb sind beide Funktionen konstant (jede gleich der anderen und jede auf zwei verschiedenen Paaren konstant).

Für jede gemeinsame Farbe d ist also r_d h_{*,t} eine feste lineare Funktion der Ausnahme-Koeffizienten, unabhängig von Normale und Rahmen. Sämtliche h_t liegen in einem einzigen Graphen E→H_*. Sie können H nicht aufspannen, sofern H_*≠0. Das widerspricht (N).

**Satz FA (Fano-Algebra).** Unter (N), (S), direkten Punkt-Farbspannen und fest direkt zerlegter gemeinsamer Farbe gilt a=0, und die 42-Moden-Normalform ist vollständig. Insbesondere gilt dies bei Δ=0. Kein Rückgriff auf eine endliche Breite.

## 3. Anwendung auf den binären Pfadmodul [H/Ü]

Die Notation ist jetzt die aus VIII: X=F₂^m; V₀ der gesamte Pfadspann; κ=2m−dim V₀; H der Koeffizientenraum der maximalen gemeinsamen Transporter (dualer Grad 2 mit Dimension n); e=n−3κ≥0; X→V⊗H surjektiv, Kern Z, z=m−3n; D_R=V₀∩(V⊗Z), d=2z−κ; D_loc,d_loc,d_nl=d−d_loc wie dort; U der Z-Koeffizientenspann von D_R.

Die Projektion V₀→Sym²(V)⊗H ist nach VIII surjektiv. Ihre drei Farbbilder sind die S_c aus §1. Für den ursprünglichen Farbüberlapp ξ=Σ dim D_c−dim V₀ gilt genau

    Δ=d+ξ−Σ_c dim(D_c∩(V⊗Z)) ≤ d+ξ.

Bei Straffheit im Sinn des Wörterbuchs (mit unabhängigen A⊗B-Produkten) gilt ξ=0 (Ü, Fables Pfad-Wörterbuch und die Projektorrechnung in V), κ=k=5m−r. Im Rest D_R=0 ist dann Δ=0, also a=0 nach FA. VIII liefert aber a≥z−dim U und U=0. Folglich z=0 und κ=2z−d=0.

**Korollar D0.** Kein straffes binäres Verfahren mit k>0 und D_R=0. Dies schließt auch alle nichtausgerichteten Farbzerlegungen. Die frühere Schwelle m=11k war nur eine bedingte Zwischenrechnung für einen jetzt vollständig ausgeschlossenen Rest.

### 3.1 Nichtlokale Reste stammen nur aus der gemeinsamen Relation

Sei X_P={x:P⊗x∈V₀}, bzw. für diesen Beweis der Spann der tatsächlichen rechten Pfadwerte bei P. Der lokale Kernel Z_P ist wie in VIII gegeben; tatsächliche Vertreter der Punktspanne bilden auf H_P surjektiv ab. Die sieben P²⊗H_P besitzen als gemeinsame Relationen genau die Kopien desselben h∈H_* an allen sieben Punkten. Jede D_R-Relation lässt sich somit zunächst bis auf lokale Kerne P⊗Z_P auf eine dieser gemeinsamen Relationen zurückführen. Dies zeigt

    d_nl≤a.                                         (D)

Bei Δ=0 gilt a=0, d_nl=0 und aus VIII z≤dim U≤d. Da d=2z−κ, folgt z≥κ. Somit m=9κ+3e+z≥10κ+3e, ohne Straffheit. (Das ist nicht die gewünschte allgemeine 11- oder 16-Schranke.)

### 3.2 Preis jeder 42-Mode in minimaler Gegenbreite

Zusätzlich straff und minimal gegen eine Schranke R≥αm mit α<5. Nutze das in V übernommene Fable-Einsetzlemma

    Σ_c dim(D_c∩(V⊗X')) ≤ (α−3) dim X'

für echte Unterbreiten X'⊂X; δ=0 in Straffheit. Für X'=X folgt im gegebenen speziellen Anwendungsfall dasselbe Verbot aus r−3m=dim V₀, wenn die ganze Breite 3 wäre.

Bei Δ=0 sei F eine der 42 Moden. Für jeden der sechs P≠Q wähle linear rechte Pfadvertreter x_P(h)∈X_{P,c_ℓ(P)} für h∈F. In einer Sektion schreiben wir x_P(h)=P⊗h+f_P(h). Quotientiere Z nach U. Wie in VIII ergibt sich aus lokaler Integrabilität auf Ω, vollem Normalenrang und a=0, dass f_P mod U eine lineare Punktfunktion ist: die vier Liniensummen haben gerade Parität und ihr linearer Normalenparameter verschwindet nach (N). Für alle h∈F kann daher die Sektion so geändert werden, dass f_P(h)∈U gilt.

Die vier Liniensummen der sechs f_P liegen in U und haben Summe null. Ihr gemeinsamer Kernel hat Kodimension höchstens 3 dim U in F. Gibt es h≠0 im Kernel, sind die sechs x_P(h) die Werte einer linearen Abbildung V→X. Diese hat Rang 3, denn ihr projizierter Teil lautet P⊗h. In ihrer Breite X' liegen je zwei unabhängige Pfadtensoren jeder Farbe (die beiden Punkte der Farbe sind verschieden). Damit ist die Summe der drei Schnittränge mindestens 6=2 dim X'. Für α<5 widerspricht das dem Einsetzlemma.

Also dim F≤3 dim U. Mit 42 Moden folgt

    n≤126 dim U≤126d               (Δ=0, straff, minimale Gegenbreite).

Die Konstante ist sehr grob. Allgemein kann Δ positiv sein, wie schon der echte 79er zeigt (Δ=1), und das ist keine globale Ausschließung.

## 4. Defektrobuste Farbalgebra [H/N]

Hier keine Annahme Δ=0. Ziel ist eine asymptotische Version der Starrheit, nicht ein Katalog für kleine Kanäle.

### 4.1 Punktfehler und gemeinsame Farben

Setze b_P=Σ_c dim H_{P,c}−dim H_P, a_c=dim H_{*,c}, A_c=H_{*,c}, w=a−dim Σ_c A_c. Aus der einzigen Relation der P² erhält man exakt

    Δ=Σ_P b_P+a−Σ_c a_c.

Schreibe b_*=Σ a_c−dim Σ A_c. Da b_*≤b_P für jedes P, gilt

    Σ_P b_P≤7Δ/6, w≤Δ.

Wähle direkte Teilräume J_c⊂A_c, deren Summe Σ A_c ist, und H_*=(⊕J_c)⊕W, dim W=w.

Für jeden Punkt P gibt es zunächst direkte Teilräume B_{P,c}⊂H_{P,c}, welche J_c enthalten und H_P gemeinsam direkt aufspannen (Basisergänzung). Die zugehörigen Projektionen π_P^c weichen auf einem Vektor aus der ursprünglich markierten Farbe nur in einem Fehlerraum F_P der Dimension ≤3b_P von der Sollfarbe ab: nimm den Spann der drei Komponenten des Relationenkerns der Summenabbildung ⊕H_{P,c}→H_P. Seine Komponentenspannen haben jeweils Dimension ≤b_P.

Nun mache die Projektionen auch auf W zu festen gemeinsamen Projektionen: K_P=Σ_c π_P^c W hat Dimension ≤3w, enthält W und ist unter den alten Projektionen invariant. Zerlege K_P neu, lasse alle J_c∩K_P in ihrer Farbe, ordne W zu Farbe 1, und ergänze beliebig. W schneidet Σ J_c trivial. Außerhalb K_P wähle einen alten farbinvarianten Komplementraum, der die übrigen J_c enthält (je Farbe separat möglich). Dies ändert die Projektionen nur mit Bild in K_P. Die neuen π_P^c sind exakt orthogonale Projektionen auf H_P, erhalten H_* und wirken dort unabhängig von P.

Sei F=Σ_P(F_P+K_P). Dann

    dim F≤3Σ b_P+21w≤25Δ.

Für jede tatsächliche Ω-Markierung gelten ihre alten Eigenvektorbeziehungen modulo F. Damit ist der gesamte Farbfehler in einem einzigen Raum gebündelt.

### 4.2 Reparatur der globalen Operatoren

Gehe nach E=H/H_*, Fehlerraum Fbar. Wiederhole die Interpolation aus §2.1 jetzt modulo Fbar: die vier Liniensummen minus I haben gerade Parität, und (N) erzwingt, dass ihr linearer Normalenparameter Bild in Fbar hat. Die K₄-Interpolation gibt L_c(P) modulo Fbar. Wähle beliebige lineare Lifts der sechs Koeffizientenoperatoren L_{c,i} (c=1,2); setze L_3=L_1+L_2.

Für P≠Q gilt auf E_Q π_P^c=I+L_c(P) modulo Fbar. Auf Ω sind dieselben Operatoren für P auf der Geraden skalare Eigenoperatoren modulo Fbar. Setze

    B=Fbar+Σ_{c=1,2,i} L_{c,i}(Fbar), dim B≤7 dim Fbar.

Genau die vier Schritte aus §2.2 gelten nun modulo B:

- Auf Ω haben die Kommutatoren Bild in B (einmalige Anwendung eines der Operatoren auf Fbar ist ausreichend); Vollheit (N) überträgt die alternierenden Identitäten auf die Koeffizienten.
- Auf E_{≠P} hat L_c(P)^2+L_c(P) Bild in B, denn I+π_P^c bildet E_{≠P} in sich ab; die zweimalige Näherung addiert nur Fehler in Fbar bzw. L_c(P)Fbar. Die bereits kontrollierten Kommutatoren entfernen die quadratischen Mischkoeffizienten modulo B. Sechs Punkte spannen V, also haben alle Koeffizientenidempotenzfehler Bild in B.
- Die dritte Farbe ergibt wieder die gemischte symmetrische Kommutatoridentität modulo B. Die Paarorthogonalität auf E_{≠P} gibt die Diagonal-Kommutatoren modulo B. Die gemischten Kommutatoren sind damit alternierend modulo B, und (N) kontrolliert den Rest.

Somit haben alle sechs Idempotenz- und alle 15 Kommutatorfehler Bild in B.

Schließe B unter den sechs Operatoren. Dazu genügt der Spann K der **64 geordneten quadratfreien Wörter** in ihnen, angewendet auf B (einschließlich leeres Wort). Begründung: jedes Wort kann durch Vertauschen benachbarter Operatoren in Ordnung gebracht und jede Wiederholung durch Idempotenz entfernt werden, bis auf Summanden eines kürzeren Wortes angewendet auf B. Induktion über Wortlänge und Unordnung. Folglich ist K invariant, mit

    dim K≤64 dim B≤11200Δ.

Auf E/K sind alle sechs Operatoren echte kommutierende Idempotente. Jedes E_Q projiziert auf genau die Eigenmoden mit Kern Q, weil für P≠Q die (I+L_c(P)) modulo K orthogonal sind. Insbesondere sind die Bilder der sieben E_Q direkt, und damit K=⊕(K∩E_Q).

### 4.3 Rückkehr zur gemeinsamen Farbe

Heb K mit der gewählten Sektion E⊂H zurück. Alter Punktfarbprojektor π_P^c sendet K∩E_{≠P} nach K modulo H_* (Invarianz und Fbar⊂K). Entferne in H_* zusätzlich die gemeinsamen Komponenten von F und der Bilder π_P^c(K∩E_{≠P}). Nur zwei Farben sind nötig, weil die dritte aus der Summe I folgt. Da K nach den E_Q zerfällt, gilt Σ_P dim(K∩E_{≠P})=6 dim K. Der neue gemeinsame Fehlerraum hat deshalb Dimension ≤25Δ+12 dim K. Schließe ihn unter den drei festen gemeinsamen Farbprojektionen (maximal Faktor 3) zu U_*.

Im Quotienten H/(K⊕U_*) bleiben die Punktprojektionen orthogonal, erhalten die gemeinsame Farbe, und alle wirklichen Markierungen stimmen exakt (F verschwindet). Die Normalentensoren spannen den Quotienten nach (N). Die sieben Ausnahmeanteile sind weiterhin direkt. Satz FA in seiner abstrakten Form (§1) erzwingt die verbleibende gemeinsame Farbe auf null. Folglich

    a≤dim U_*≤3(25+12·11200)Δ=403275 Δ.             (FA-def)

Zugleich verschwindet nach Eliminieren höchstens (11200+403275)Δ Koeffizientendimensionen der gesamte nichtausgerichtete Rest. Das ist eine explizite, breitenunabhängige Stabilitätsaussage; die Konstante ist absichtlich nicht als scharf behauptet.

Aus a≥z−dim U≥κ/2−5d/2 (VIII) und Δ≤d+ξ folgt

    κ ≤ 806555 d + 806550 ξ.

Für straffes k>0 ergibt sich d≥k/806555, also nicht bloß d≥1. Dieser Mindestanteil ist noch kein neuer globaler Steigungspreis; insbesondere kann ein größerer nichtlokaler Rest die alte Preisformel VIII verschlechtern statt verbessern. Eine wesentlich feinere Kombination mit e_D, ξ und dem Auffaltungsdefekt ist erforderlich.

[N] colour_rigidity.py setzt die Konstruktion der Projektoren, die sechs globalen Operatoren, den invarianten Abschluss, die Eigenmoden und den gemeinsamen Farbquotienten über F₂ tatsächlich um. Beim echten 79er gilt Δ=1, a=0, Abschlussdimension 1; beim Gadget86 Δ=14, a=1; bei nichtminimal121 n=0. Vier gemischte 12-Kanal-Anordnungen mit zufällig geänderter gemeinsamer Basis fallen exakt unter FA. Sechs weitere Modelle mit großen Farbdefekten bestätigen den Reparaturtest. Diese Rechnungen sind Stichproben, nicht die Herleitung des allgemeinen Satzes.

Wichtiges Gegenmodell zur scheinbar noch einfacheren Forderung: Direkte Punkt-Farbräume allein reichen nicht, wenn H_* keine feste Farbzerlegung hat. Im 2-dimensionalen abstrakten Modell des Prüfers sind alle Punktdefekte b_P=0, Normalenrang6, aber a=2 und Δ=2; es gibt keine gemeinsame Farbdirektivität. Kein Brent-Verfahren daraus behauptet. Das Modell zeigt exakt, warum §2.1–2.4 die gemeinsame Projektion zuerst sauber abtrennen müssen.

## 5. Der transponierte Pfadmodul [H/N]

Diesen zweiten Angriff habe ich mit demselben binären Pfadwerkzeug durchgeführt, aber er betrifft eine andere Kopplung. Der Pfadraum wird transponiert, sodass X der Variablenraum und V der Koeffizientenraum ist. Nach SQ aus VIII wirken sämtliche Quadrate auch hier durch null. Der duale Grad j besteht aus alternierenden j-Linearformen X^j→V*, die für jeden Pfad P⊗x die Bedingung P·T(x,x₂,...,x_j)=0 erfüllen.

### 5.1 Auch der transponierte Grad 3 ist stets null

Sei T im dualen Grad 3. Für drei Ω-Stellen s,t,u und P∈L_s,Q∈L_t,R∈L_u annihiliert T(R_s(P),R_t(Q),R_u(R)) die drei Punkte P,Q,R.

- Sind die drei Normalen nicht alle gleich, spannen die unabhängigen Punkttripel das gesamte L_s⊗L_t⊗L_u. Exakte skalare Rechnung: unter allen 84 ungeordneten Normalentripeln gibt es 77 mit nicht allen gleich; in jedem Fall Rang 8, kein Rest. line_tables.py überprüft sämtliche 27 nichtnulligen Punkttripel je Normalentripel. Umordnung der Ebenen ändert den Tensor-Rang nicht. T verschwindet daher auf den drei rechten Ebenen im ganzen Tensorprodukt.
- Sind alle drei Normalen gleich v, dann ist jedes Tripelbild parallel v: sobald zwei Punktlabels verschieden sind, annihiliert es deren ganze Ebene; bei P=Q=R ersetze den ersten Punkt durch die Summe der beiden anderen nichtnulligen Punkte derselben Ebene und nutze Linearität.

Fixiere jetzt zwei beliebige Ω-Endpunktargumente. Die lineare Abbildung x↦T(x,args) annihiliert in der Paarung V⊗X alle Pfade, und nach den beiden Fällen auch alle Klassenvertreter p_t⊗R_t(q_t): im ersten Fall ist das Bild null, im zweiten parallel v_t, also senkrecht zu p_t. Die Klassen zusammen mit den Pfaden spannen V⊗X (Brent-Klassenlemma, VIII). Daher ist diese Abbildung null. Wiederhole mit einem festgehaltenen Ω-Endpunktargument und einem beliebigen anderen Argument; sämtliche Klassen verschwinden jetzt nach dem ersten Schritt. Wiederholen mit beiden Argumenten beliebig ergibt T=0.

**Satz T3.** Für jedes binäre 3×2×m-Verfahren gilt M'_j=0 für j≥3, auch nach Transposition der äußeren Dimensionen, ohne Minimalität oder Straffheit. (Die Grade werden von Grad 0 erzeugt, also genügt Grad 3.) Der transponierte Hilbertwert lautet exakt (3,m+κ,h'_2,0,...).

### 5.2 Ein gemeinsames Radikal sämtlicher transponierter Quadriken

Sei nun T im dualen transponierten Grad 2. Zu jeder Ω-Stelle s gibt es eine eindeutig bestimmte lineare Abbildung G_s:X→V mit

    T(R_s(P),y)=P×G_s(y), P∈L_s.

Existenz: die beiden Werte für unabhängige p,q sind senkrecht zu p bzw. q; aus p+q folgt p·T(R_s(q),y)=q·T(R_s(p),y). Das sind genau die drei unabhängigen Dimensionen des Bildes G↦(p×G,q×G), und diese Abbildung ist injektiv.

Für jeden Punktpfad Q⊗x gilt zusätzlich Q·T(R_s(P),x)=0 für alle P∈L_s. Äquivalent:

    G_s(x) ∥ Q, wenn Q∉L_s;
    G_s(x) ∈ L_s, wenn Q∈L_s.                       (L)

Das ist eine lokalisierte Transporterbedingung. Sie gilt für alle x mit Q⊗x∈V₀, nicht nur für einzelne Pfadgeneratoren. Man darf daraus jedoch im Allgemeinen nicht G_s∈H folgern; §5.4 gibt dazu echte Gegenproben.

Sei H_*^0 der gemeinsame Koeffizienten-Unterraum aus VIII §4.2 (Kodimension höchstens d_nl in H_*), auf dem die residuale gemeinsame Relation durch lokale Vertreter exakt auf null gebracht wird. Für h∈H_*^0 gibt es für sämtliche sieben Punkte P echte Vertreter x_P(h)∈X_P mit

    x_P(h)=P⊗h+c_h+L_h P.

Fixiere s. Die Abbildung P↦G_s(x_P(h)) hat affine Form A P+b mit b=G_s(c_h). Auf den vier Punkten P außerhalb L_s ist sie nach (L) jeweils ein skalares Vielfaches von P. Die Summe dieser vier affinen Werte ist null. Da die vier Punkte nur die eine Relation haben, sind die vier Skalare gleich. Auf der Ebene L_s ist folglich A=λ I (Differenzen der äußeren Punkte spannen sie auf). Ihre nichtnulligen Punkte liefern G_s(x_P(h))=λP+b∈L_s, daher b∈L_s.

Das bedeutet für alle s und h∈H_*^0

    v_s·G_s(c_h)=0.

Nun ist die Klassenpaarung von T(c_h,−) gerade p_s·T(R_s(q_s),c_h)=v_s·G_s(c_h), und alle Pfadpaarungen sind null. Klassenlemma: T(c_h,y)=0 für alle y. Dies gilt für jedes T. Ebenso liegt jedes z∈Z_P∩Z_Q, P≠Q, im Radikal aller T: für festes s ist nach (L) G_s(z) entweder in L_s (einer der Punkte innen), oder parallel zwei verschiedenen Punkten außerhalb, also null. Wieder dieselbe Klassenpaarung.

Sei Z_0⊂Z das gemeinsame Radikal sämtlicher T, geschnitten mit Z. Daraus

    c(H_*^0)+Σ_{P≠Q}(Z_P∩Z_Q) ⊂ Z_0.

Hier c bezeichnet die gewählten tatsächlichen linearen Konstantenvertreter auf H_*^0. Im Quotienten Z/U stimmen sie mit der surjektiven Konstantenabbildung aus VIII überein, bis auf höchstens d_nl fehlende Dimensionen. Somit

    z_1=dim Z/Z_0 ≤ dim U+d_nl ≤ d_loc+4 d_nl.      (Rad)

### 5.3 Exakte Faktorisation modulo Radikal

Sei zunächst T eine der transponierten Formen, die Z vollständig annihiliert. Dann faktorisiert sie auf V⊗H. Auch G_s faktorisiert dort, weil ihre beiden Kreuzprodukte auf Z null sind. Für jedes h∈H_Q (Punkt-Koeffizientenspan), liegen P⊗h mit P=Q in den projizierten Pfadwerten. Allgemeiner für h in einem Ausnahmeanteil E_Q sind alle sechs Punkte P≠Q verfügbar; für h∈H_* sämtliche sieben.

Fixiere h in einem solchen Sektor und die lineare Abbildung A:P↦G_s(P⊗h). Auf den verfügbaren Punkten außerhalb L_s gilt A P∥P, auf den inneren Punkten A P∈L_s. Wenn alle vier äußeren Punkte verfügbar sind, zwingt ihre einzige Relation dieselbe skalare Wirkung auf allen, und sie spannen V. Andernfalls liegt der einzige fehlende Punkt außerhalb L_s: alle drei inneren Punkte sind verfügbar, also n_s·A proportional n_s. Die übrigen drei äußeren Punkte sind unabhängig und ihre Skalare damit gleich. Wieder A=λI. Auf jedem Sektor, also auf ganz H, ist G_s damit ein gemeinsamer Transporter.

Daraus folgt, dass T eine gewöhnliche symmetrische Kombination der Kreuzprodukte gemeinsamer Transporter ist. Hier der genaue zweite Schritt, damit keine Faktorisation stillschweigend vorausgesetzt ist: Die Ω-Endpunkte spannen V⊗H (aus dem vollen Sym²-Bild). Für festes g∈H ist auf einem solchen Endpunkt T(P⊗h_s,Q⊗g)=λ_s(g) P×Q. Durch Linearität und die Injektivität des Kreuzmatrizencodes kann daher für beliebiges x∈V⊗H die Abbildung Q↦T(x,Q⊗g) als Q↦F_g(x)×Q mit eindeutigem linearen F_g geschrieben werden. F_g wertet auf allen Ω-Endpunkten parallel zum jeweiligen P aus. Schon die Ω-Punktspannen bilden nach (N) den vollen Sym²-Raum; sie haben dieselbe gemeinsame-plus-sieben-Ausnahmestruktur aus §1. Auf jedem Koeffizientensektor besitzt die lineare Abbildung P↦F_g(P⊗h) sechs oder sieben Eigenpunkte. Eine lineare Abbildung in V mit sechs Eigenpunkten ist skalar (etwa drei unabhängige Eigenpunkte wählen; die Summen zweier, soweit vorhanden, erzwingen Gleichheit, und höchstens eine Summe fehlt). Damit F_g(P⊗h)=b(h,g) P mit bilinearer Skalarform b. Symmetrie von T erzwingt b(h,g)=b(g,h) (P,Q unabhängig wählen). Umgekehrt liefert jede symmetrische b eine gültige transponierte Form; Unabhängigkeit aus dem vollen Zeilenspann der Transporter.

Der Unterraum aller T, die Z annihilieren, hat also **exakt Dimension n(n+1)/2**. Insbesondere D_R=0 ⇒ Z_0=Z nach (Rad), und es gibt keine zusätzlichen Quadriken.

Allgemein werden sämtliche T auf X/Z_0 definiert. Ihre Residualteile sind durch die Werte auf z_1 unabhängigen Residualvektoren und den 3n Hauptvektoren bestimmt, zuzüglich alternierender Residualpaare. Jedes dieser Wertepaare hat höchstens drei Koordinaten. Somit

    n(n+1)/2 ≤ h'_2 ≤ n(n+1)/2 + 9 n z_1 + 3 binom(z_1,2).

Dies identifiziert den gesamten möglichen zusätzlichen transponierten Grad 2 als einen quantitativ von d_loc,d_nl abhängigen Rest. Es verlangt noch nicht, dass die transponierte Form in jedem echten binären Verfahren von den Transportern erzeugt wird.

### 5.4 Warum der letzte Zusatz im allgemeinen Fall falsch wäre [N]

Ich habe nach einer wirklichen Gegenprobe gesucht, nicht bloß einer abstrakten Matrixanordnung. Ausgangspunkt ist ein Raum aus drei alternierenden 6×6-Matrizen T_i über F₂, als Bitmasken der oberen Dreieckseinträge in lexikographischer Paarreihenfolge

    (713,10238,7971).

Für jedes p,q∈F₂³, nicht beide null, bestimme sämtliche linearen Paare (x,y)∈F₂⁶×F₂⁶ mit

    T_p x=0, T_q y=0, T_{p+q}(x+y)=0,
    T_p=Σ_i p_i T_i.

Jedes liefert einen zulässigen Produktgenerator A=(p,q), B=(y,x), der genau alle drei Pfadbedingungen der Quadrik erfüllt. Für festes A genügt eine Basis der zulässigen linearen (x,y)-Paare. Ihr gesamter Produktspann hat Rang 54. **Alle 18 Zielscheiben des tatsächlichen Matrixmultiplikationstensors liegen darin**, linear rekonstruiert. Wähle eine unabhängige Produktbasis und bestimme die Ausgaben aus dieser linearen Inklusion; streiche Nullausgaben.

transpose_lift9.py konstruiert daraus deterministisch eine Darstellung mit 46 Produkten, und prüft sämtliche Brent-Koeffizienten. Ergebnis des unabhängigen Hilberttests:

    m=6, r=46, n=0, transponiert H=(3,6,1,0).

Die zusätzliche transponierte Quadrik ist daher echt und nicht aus einem einzigen gemeinsamen Transporter erzeugt. Das Verfahren ist nicht rangminimal, nicht straff; keinerlei neue Obergrenze für ⟨3,2,6⟩. Es widerlegt die unbedingte Faktorisation allein aus den Brent-Gleichungen.

Weitere Gegenprobe: Für den echten 79er, den nichtminimalen 121er und Gadget86 liefert der lokalisierte Transportertest jeweils keine zusätzliche Richtung. Fügt man dem echten 79er jedoch ein exakt wegkürzendes, gleiches Produktpaar mit linker Normale 4 hinzu (deterministische rechte Faktoren im Prüfer), bleiben zwei zusätzliche lokalisierte Transporter übrig, die keine gemeinsamen sind. Das bestätigt, dass (L) nicht allgemein durch die stärkere Pfadbedingung ersetzt werden darf.

## 6. Was sich ergibt

- Der Nullrest der ersten gemeinsamen Transporterroute ist jetzt vollständig ausgeschlossen. Der Beweis über sechs kommutierende Idempotente ist breit unabhängig und sollte erheblich besser formalisierbar sein als eine Enumeration nichtausgerichteter Farbzerlegungen. Das ist der Hauptfortschritt.
- Die Restdimension wird nun sowohl von der Farbseite (FA-def, D) als auch von der transponierten Quadriken-Seite (Rad) kontrolliert. Die quantitativen Konstanten bzw. unteren Preise sind jedoch noch weit von dem entfernt, was für einen Sprung zu 54/11 oder 79/16 erforderlich wäre.
- Der nächste Angriff muss die tatsächlichen Fehlerkanäle in den sechs Operatorrelationen bzw. die Residual-Kerne und die gemeinsame Projektorfehlermatrix bepreisen. Die exakte allgemeine Steigung ist weiter offen. Die oben beschriebenen Gegenproben verbieten eine unbedingte Identifikation aller transponierten Quadriken mit gemeinsamen Transportern.

## 7. Reproduktion

ZIP mit vollständigen Python-Standardbibliotheks-Checks: line_tables.py (77 unabhängige Dreiebenenfälle, alle 28 Zweiebenenfälle), colour_rigidity.py (Operatorinterpolation und Reparatur mit exakten F₂-Rängen; echte Verfahren und abstrakte Gegenproben), hilbert_transpose.py (Brent und Hilbertwerte), transpose_lift9.py (echte 46er-Darstellung) und local_transporter.py (wirklicher lokaler Gegenzeuge). POSIX run.sh vergleicht SHA256SUMS und deterministische Referenzausgabe, läuft auch mit PYTHONSAFEPATH=1. Kein Repo geändert.

