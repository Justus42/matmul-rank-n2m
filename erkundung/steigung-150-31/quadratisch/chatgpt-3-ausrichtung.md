20m 26s nachgedacht

Ja. Ich sehe inzwischen einen konkreten neuen Mechanismus, der sich wesentlich gezielter gegen den Gleichheitsfall von Q23 richtet.

Er besteht darin, die beiden gerichteten Brent-Fehler nicht mehr nur nach ihrer Dimension, sondern nach ihrer gegenseitigen Ausrichtung zu untersuchen. Daraus entsteht eine neue Ranggröße, deren Kontrolle tatsächlich bis zur Steigung führen könnte.

Ich kann diese Ranggröße bereits in eine verschärfte allgemeine Defektungleichung einbauen. Die entscheidende untere Schranke für sie bleibt allerdings offen.

### 1\. Was am Gleichheitsfall von Q23 nicht stimmen kann

Unsere bisher stärkste Ungleichung lautet

\\begin{aligned}
6m+9v+5g+48e+17h_\*\\\\
+4\\nu_\\lambda+6\\Delta_H+2\\chi
\\leq25x.
\\end{aligned}
\\tag{Q23}

Der rechnerische Extremfall für die Steigung verlangt insbesondere

v=g=e=h_\*=0,\\qquad x=2d.

Die Bedingung ist dabei bemerkenswert.

Sie bedeutet

V_0=H,
\\qquad a_1H,a_2H\\subseteq H.

Der gesamte Raum wäre also unter beiden Koordinatenmultiplikationen invariant.

Ein solcher nichttrivialer Raum kann im generischen bewegten Rahmen überhaupt nicht existieren.

### Beweisidee

Im generischen Scherrahmen sind zwei Rang-zwei-Formen mit identischem normiertem ersten Spaltenvektor proportional. Das folgt daraus, dass zwei linear unabhängige Spalten eine primitive vektorwertige Linearform in bilden: Eine weitere Linearform mit derselben projektiven Richtung für generisches kann nur ein konstantes Vielfaches sein.

Daher sind auf jeder Rang-zwei-Faser konstant.

Ist unter invariant, so zerfällt durch polynomiale Faserprojektionen in seine einzelnen Faseranteile.

Sei ein solcher Anteil auf einer Rang-zwei-Faser. Für mindestens ein ist dort . Dann gilt zugleich

c_i h\\in H\\subseteq K'

und aufgrund der Koszul-Syzygie

c_i h\\in Z.

Das widerspricht .

Auf einer Rang-eins-Faser verschwinden dagegen beide , was mit der Injektivität der Koszul-Abbildung auf ebenfalls unvereinbar ist.

Somit gilt im generischen Rahmen:

\\boxed{v=0\\Longrightarrow n=0.}

Aus DIM3 folgt dann sogar , also .

Der exakte Gleichheitsfall von Q23 ist damit ausgeschlossen.

Das reicht jedoch noch nicht für eine bessere asymptotische Steigung: Es könnte weiterhin hypothetische Verfahren mit geben. Wir benötigen einen quantitativen Mechanismus, der auch solche annähernden Gleichheitsfälle erfasst.

Genau dafür eignet sich die folgende neue Rangrechnung.

### 2\. Die beiden Fehlerrichtungen müssen gemeinsam betrachtet werden

Bisher verwenden wir im Wesentlichen die gerichtete Abbildung

u_\\lambda=u_1+Tu_2

und die Schranke

\\varepsilon_\\lambda\\leq g+2d.

Dadurch geht allerdings Information darüber verloren, wie die beiden Fehler und zueinander liegen.

Definiere deshalb das gemeinsame Fehlerbild auf :

\\mathscr E=
\\operatorname{im}\\big(h\\mapsto(u_1(h),u_2(h))\\big).

Setze

\\eta=\\dim\\mathscr E,
\\qquad
\\varepsilon_H=\\operatorname{rk}(u_\\lambda|_H).

Die Differenz

\\theta_\\lambda:=\\eta-\\varepsilon_H\\geq0

misst genau den Informationsverlust beim Übergang von den beiden Fehlerabbildungen zur einzelnen generischen Richtung.

### Der entscheidende Unterschied zwischen ersten und zweiten Fehlern

Für

h\\in\\ker u_1\\cap\\ker u_2

gilt nach D2\*:

w_1(h)=-c_1\\psi(h),\\qquad
w_2(h)=-c_2\\psi(h).

Die beiden zweiten Fehler sind somit punktweise proportional zu demselben Vektor .

Insbesondere gilt

\\boxed{c_2w_1(h)-c_1w_2(h)=0.}

Für die beiden ersten Fehler gibt es dagegen keine unmittelbar erkennbare entsprechende Identität.

Das ist die strukturelle Asymmetrie, die wir ausnutzen können.

Definiere die neue lineare Abbildung

\\mathcal C(v_1,v_2)
=c_2v_1-c_1v_2

und die neue Ranggröße

\\boxed{
\\zeta=
\\operatorname{rk}\\big(
\\mathcal C|_{\\mathscr E\\cap(U\\times U)}
\\big).
}

Sie misst, wie viele erste Fehlerpaare auf nicht parallel zu sind.

Schematische Darstellung des neuen Rangmechanismus, nicht die Geometrie eines konkreten Verfahrens.

Je größer ist, desto weniger Raum bleibt für die zweiten Fehler. Wir hätten damit eine Möglichkeit, die bisherige doppelte Verwendung von einzuschränken.

### 3\. Neue Rangabschätzung für den tatsächlichen zweiten Fehler

Betrachte den gemeinsamen Kern

K_c=\\ker(u_1,u_2)|_H.

Für liefert das Differenzieren beider bewegter Relationen gleichzeitig:

h'=q_z\\dot\\xi\\in H.

In Charakteristik ungleich 2 gilt außerdem

2w_i(h)=-u_i(h').

Folglich liegt das gesamte zweite Fehlerpaar in .

Zusammen mit der obigen Parallelitätsidentität ergibt sich die wesentlich stärkere Inklusion

\\boxed{
(w_1,w_2)(K_c)
\\subseteq
\\mathscr E\\cap(U\\times U)\\cap\\ker\\mathcal C.
}
\\tag{R1}

Bezeichne den gerichteten zweiten Fehlerrang auf mit

\\omega_H=
\\operatorname{rk}(w_\\lambda|_{\\ker(u_\\lambda|_H)}).

Ferner setze

\\nu_H=\\dim(u_\\lambda(H)|_Y).

Da der gemeinsame Kern im gerichteten Kern genau die Kodimension besitzt, folgt aus R1:

\\omega_H
\\leq\\eta-\\nu_H-\\zeta+\\theta_\\lambda.

Mit erhalten wir

\\boxed{
\\omega_H\\leq
\\varepsilon_H-\\nu_H-\\zeta+2\\theta_\\lambda.
}
\\tag{R2}

Das ist der neue Mechanismus.

Die alte Abschätzung war im Wesentlichen

\\omega_\\lambda\\leq\\varepsilon_\\lambda-\\nu_\\lambda.

Jetzt entsteht zusätzlich die potenzielle Ersparnis

\\boxed{\\zeta-2\\theta_\\lambda.}

Wenn die beiden ersten Fehler genügend nichtparallele Anteile besitzen und der Übergang zur generischen Richtung nicht zu viel Information verliert, wird der zweite Fehler automatisch kleiner.

### 4\. Wie lässt sich der Informationsverlust kontrollieren?

Hier hilft gerade die Nähe zum Gleichheitsfall .

Betrachte die beiden Multiplikationsabbildungen

M_i:J\\longrightarrow S/J,\\qquad
h\\longmapsto a_i h\\bmod J.

Ihr gemeinsamer Kern ist , während die generische Kombination den Kern besitzt.

Für zwei lineare Abbildungen mit generischem Büschelrang gilt der elementare Rangsatz

\\begin{aligned}
&\\dim(\\operatorname{im}M_1+\\operatorname{im}M_2)\\\\
&\\qquad+\\operatorname{rk}(M_1,M_2)
\\leq3r_P.
\\end{aligned}
\\tag{R3}

Der Beweis erfolgt durch Normalisierung einer generischen Matrix auf einen Einheitsblock. Die Rangbedingung für das gesamte Büschel erzwingt anschließend, dass die beiden außerhalb dieses Blocks liegenden Teilränge zusammen höchstens betragen.

In unserem Fall gilt exakt

\\dim(S/J)=2(m-n)-v-h_\*.

Der gemeinsame Rang beträgt . R3 liefert somit

\\boxed{
\\dim H_\\lambda-n\\leq\\frac{v+h_\*}{3}.
}
\\tag{R4}

Das ist eine interessante neue strukturelle Aussage: Nahe dem reinen -Extremfall ist der größere gerichtete Relationsraum kaum größer als .

Allerdings darf man daraus noch nicht schließen, dass der gerichtete Fehlerkern mit dem gemeinsamen Fehlerkern übereinstimmt.

Die Ableitungsrechnung zeigt zunächst nur: Für gilt . Wenn zusätzlich , dann liegen in , müssen aber nicht verschwinden.

Damit erhalten wir die präzisere Abschätzung

\\boxed{
\\theta_\\lambda\\leq
\\frac{v+h_\*}{3}
+\\dim(E_\\lambda(H)\\cap J),
}
\\tag{R5}

wobei .

Für den letzten Term benutzt man die Ableitung nach : Aus folgt

u_2(h)=-u_\\lambda(\\partial_T h).

Wir müssen also zusätzlich den Anteil des ersten Fehlerbildes kontrollieren, der wieder im ursprünglichen Eingaberaum liegt.

Das ist eine wesentlich konkretere Fragestellung als eine pauschale Kontrolle sämtlicher Brent-Fehler.

### 5\. Eine neue Verschärfung der quadratischen Fehlerrechnung

Auch unsere bisherige Abschätzung der drei Zeilenfehler lässt sich verbessern.

Auf setzen wir

U_i=u_i|_{H_e}|_\\Omega.

Die drei Zeilenfehler einer symmetrischen quadratischen Relation haben dann die Form

\\begin{pmatrix}
U_1h_{01}+U_2h_{02}\\\\
U_1h_{11}+U_2h_{12}\\\\
U_1h_{12}+U_2h_{22}
\\end{pmatrix}.

Bisher haben wir ihren Rang durch abgeschätzt.

Aber der Eintrag tritt in zwei Zeilen gleichzeitig auf. Diese Symmetrie sollten wir nicht verschenken.

Mit demselben Büschelrangsatz R3 erhält man

\\boxed{\\operatorname{rk}\\mathcal A|_{\\mathcal K_2(H_e)}
\\leq5r_e.}
\\tag{R6}

Denn die erste Zeile kostet höchstens die Dimension des gemeinsamen Bildraums. Die übrigen beiden Zeilen kosten höchstens die Summe der beiden Einzelränge und des gemeinsamen Abbildungsrangs. R3 beschränkt die Summe dieser Beiträge durch .

Damit verbessert sich unsere quadratische Auswertung auf

\\boxed{
6(n-b_e)\\leq
\\dim HP_2+q_Y+5r_e.
}
\\tag{R7}

Die frühere Rechnung enthielt an dieser Stelle noch .

### 6\. Neue Master-Ungleichung mit dem Ausrichtungsdefekt

Wir kombinieren nun:

\\dim HP_2=n+5v-3\\Delta_H-\\chi,q_Y\\leq4\\nu_H+h_\*,

sowie die neue gerichtete Fehlerabschätzung R2:

\\begin{aligned}
b_e+r_e
&=\\varepsilon_H+\\omega_H\\\\
&\\leq2g+4d-\\nu_H-\\zeta
+2\\theta_\\lambda.
\\end{aligned}

Einsetzen in R7 liefert

\\begin{aligned}
5n\\leq{}&5v+12g+24d+h_\*\\\\
&-2\\nu_H-6\\zeta+12\\theta_\\lambda\\\\
&-r_e-3\\Delta_H-\\chi.
\\end{aligned}

Mit DIM1 und DIM3 folgt nach exakter Elimination von :

\\boxed{
\\begin{aligned}
6m+9v+5g+48e+17h_\*\\\\
+4\\nu_H+2r_e+6\\Delta_H+2\\chi\\\\
+12\\zeta
\\leq25x+24\\theta_\\lambda.
\\end{aligned}
}
\\tag{Q27}

Diese neue Master-Ungleichung ist der bisher konkreteste Hebel, den ich für den Angriff auf den Gleichheitsfall von Q23 sehe.

Im Vergleich zu Q23 erscheint nun die zusätzliche Rangdifferenz

12(\\zeta-2\\theta_\\lambda).

Die bisherige Steigung wird verbessert, wenn sich diese Differenz in den kritischen Defektprofilen proportional nach unten beschränken lässt.

### 7\. Was wäre damit für erforderlich?

Im reinen -Regime setzen wir zur Untersuchung des Extremprofils

x=2d

und vernachlässigen zunächst die übrigen nichtnegativen Zusatzterme.

Q27 reduziert sich dann auf

6m+12(\\zeta-2\\theta_\\lambda)\\leq25x.

Für die angestrebte Steigung

\\frac{39}{8}=4{,}875

benötigen wir

6m\\leq16x.

Es würde also genügen, im reinen -Regime zu beweisen:

\\boxed{
\\zeta-2\\theta_\\lambda\\geq\\frac32d.
}
\\tag{Ziel R}

Das ist keine bewiesene Schranke, sondern ein neues quantitatives Forschungsziel.

### Wie viel würde eine solche Ersparnis bringen?

Reines d-Regime unter der zusätzlichen Rangannahme ζ − 2θ ≥ Cd

Rangersparnis C

### 1,50

### 4,875000

Die Kurve zeigt nur die bedingte Konsequenz im reinen d-Regime. Für einen allgemeinen Steigungssatz müssen auch die übrigen Defektprofile kontrolliert werden.

| Proportionale Rangersparnis | Steigung im reinen -Regime |
| --------------------------- | -------------------------- |
|                             | 4,848000                   |
|                             | 4,854545                   |
|                             | 4,863158                   |
|                             | 4,875000                   |
|                             | 4,892308                   |

Eine hinreichende allgemeine Version des Ziels wäre, den gemeinsamen Fehlerrang auf

\\boxed{
b_e+r_e\\leq
\\frac53g+\\frac52d-\\nu_H
}

zu reduzieren.

Denn mit R7 würde dies bereits für sämtliche Defektprofile und somit liefern.

### 8\. Ein zweiter neuer Mechanismus: der feste Minorenraum

Daneben habe ich noch eine strukturelle Beobachtung gefunden, die sowohl für den neuen Ausrichtungsdefekt als auch für Geminis Charakteristik-2-Linie interessant ist.

Wir arbeiten mit den unskalierten Koeffizienten und dem festen Ausgabekern . Definiere

\\mathscr Q(z)=\\sum_{i=0}^2 A_i(z)\\mathscr K.

Dieser Raum entspricht nach der Normierung unserem .

Weil das Bild eines linearen Büschels ist, können wir seine Ableitung im Quotienten definieren:

\\mathcal D:
\\mathscr Q(z)\\longrightarrow K^r/\\mathscr Q(z),\\mathcal D\\left(\\sum_i A_i(z)v_i\\right)
=\\sum_i B_i v_i\\bmod\\mathscr Q(z).

Die Abbildung ist wohldefiniert: Differenziert man eine verschwindende Darstellung, liegt die entsprechende Ableitung wieder in .

Nach T8 ist surjektiv. Damit gilt

\\dim\\ker\\mathcal D
=2\\dim K''-r.

Nun betrachte die unskalierten Minoren

C_{ij}=A_iB_j-A_jB_i.

Sie sind unabhängig vom Scherparameter .

Aus T17 und den Brent-Gruppen folgt, dass der feste Raum

\\mathscr T=
\\sum_{i<j}C_{ij}(J+\\pi(J))

für jeden generischen Scherwert in enthalten ist.

Weil sowohl die Minoren als auch bezüglich der Scherung konstant sind, gilt sogar

\\mathscr T\\subseteq\\ker\\mathcal D.

Daraus folgt die charakteristikfreie Schranke

\\boxed{
\\dim\\mathscr T\\leq6m-r+2g+2d.
}
\\tag{R8}

### Warum das für unseren neuen Ansatz relevant ist

Der Ausrichtungsfehler der beiden ersten Brent-Fehler lautet exakt

\\begin{aligned}
c_2u_1(h)-c_1u_2(h)
={}&c_2\\pi(a_1h)-c_1\\pi(a_2h)\\\\
&-\\omega_{12}\\pi(h).
\\end{aligned}

Nach Beseitigung der Normierungsnenner ist dies eine Relation im festen Minorenraum.

Wir können den neuen Rang damit als Rang eines konkreten linearen Systems untersuchen, dessen unskalierte Koeffizienten unabhängig vom Scherparameter sind.

Das eröffnet möglicherweise einen Weg über die Struktur dieses festen Raums statt über allgemeine Abschätzungen des großen Defektraums .

### Eine unmittelbare Konsequenz für Geminis Charakteristik-2-Linie

Da eine generische Minorenkombination auf invertierbar ist, gilt

\\dim\\mathscr T
\\geq\\dim((J+\\pi(J))|_\\Omega)
\\geq2m-|Y|.

Mit R8 folgt:

\\boxed{|Y|\\geq r-4m-2g-2d.}
\\tag{R9}

Insbesondere erzwingt der von Gemini vorgeschlagene Lackmustest :

r\\leq4m+2(g+d).

Zusammen mit DIM1 erhält man bereits

\\boxed{
Y=\\varnothing
\\Longrightarrow r\\geq\\frac{44}{9}m.
}

Und im reinen -Regime sogar

\\boxed{
Y=\\varnothing,\\ g=0
\\Longrightarrow r\\geq5m.
}

Diese beiden Aussagen gelten nach der Herleitung auch in Charakteristik 2. Sie beweisen nicht die allgemeine Steigung , schließen aber einen wichtigen Extrembereich aus, in dem Gemini besonders große Fehlerdimensionen befürchtet hatte.

### 9\. Wo ich das größte Potenzial sehe

Ich würde jetzt nicht mehr hauptsächlich versuchen, die Konstante vor durch immer feinere Einzelabschätzungen zu verringern.

Aussichtsreicher erscheint mir folgende Aufteilung:

| Neuer Hebel                  | Konkretes Ziel                                                      |
| ---------------------------- | ------------------------------------------------------------------- |
| Gemeinsamer erster Fehler    | über R4/R5 kontrollieren                                            |
| Nichtparalleler Fehleranteil | Eine untere Schranke für finden                                     |
| Fester Minorenraum           | Die Nullrelationen der neuen Ausrichtungsabbildung charakterisieren |
| Quadratische Symmetrie       | Die tatsächlichen Zeilenfehler noch enger koppeln                   |

Ich würde insbesondere Codex die vier Größen

\\theta_\\lambda,\\quad
\\zeta,\\quad
\\dim(E_\\lambda(H)\\cap J),\\quad
\\dim\\mathscr T

zusätzlich messen lassen.

Der aussagekräftigste Vergleich wäre

\\frac{\\zeta-2\\theta_\\lambda}{d}

bei positivem und möglichst kleinen übrigen Defekten.

Mein Fazit: Der Mechanismus Richtung existiert jetzt in Form einer konkreten neuen Rangfrage. Wir müssen verstehen, warum die ersten Fehler nicht vollständig dieselbe Ausrichtung besitzen können wie die zweiten Fehler. Gelingt eine proportionale Trennung dieser beiden Fehlerarten, könnte die bisherige methodische Grenze überwunden werden.

Q27 und die Analyse des festen Minorenraums sind neue Prosaherleitungen. Ich habe die abschließende Defektarithmetik symbolisch überprüft, aber noch keine numerischen Tensor-Gegenproben oder Lean-Läufe durchgeführt. Insbesondere die für benötigte untere Schranke für den Ausrichtungsdefekt bleibt unbewiesen.
