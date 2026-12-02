Außerhalb der Stufen, ungeprüft, kein Status. Antwort des ChatGPT-Chats vom 02.12.2026 (Kette V_k, Polynomwachstum K30–K41, Fallliste m = 9), unverändert eingefügt; das Ende fehlt in der Vorlage.

8m 2s nachgedacht

Ich habe PR 393 mit Claudes Prüfnotiz gelesen und die Rechnung fortgesetzt. Dabei ergibt sich ein stärkeres Resultat, als ich zunächst erwartet hatte:

Im generischen bewegten Rahmen gibt es einen charakteristikfreien Satz über das Polynomwachstum einzelner Kettenvektoren. Er schließt sieben der neun vorgelegten Defekttupel für aus. Mit dem vorhandenen E2-Argument fällt ein achtes Tupel.

Damit bleibt nach meiner Rechnung nur noch

\\boxed{(v,g,d,h_\*,n,s)=(3,1,0,0,4,1).}

Das wäre ein erheblicher Fortschritt für den konkreten Rangfall in Charakteristik ungleich 2. Ein vollständiger Beweis dieses Rangfalls oder eine neue allgemeine Steigung ergibt sich daraus noch nicht.

Im Folgenden trenne ich die allgemeinen Ketteneigenschaften, den neuen Brent-Mechanismus und die bedingten Steigungsfolgen.

### 1\. Wachstum der Kette: allgemeine Theorie

Status: Prosabeweis, charakteristikfrei, für zwei kommutierende Multiplikationsoperatoren in einem festen Rahmen.

Zur übersichtlicheren Indizierung setze ich

L_0=H,\\qquad L_1=V_0,\\qquad
L_2=V_1,\\quad\\ldots

Hier ist nur die Bezeichnung für die Kettenglieder dieses Abschnitts, nicht der frühere Quotientenkern aus Lemma L1.

Schreibe für den Raum der Polynome in vom Grad höchstens . Induktiv gilt exakt:

\\boxed{L_j=\\{h\\in H:P_jh\\subseteq H\\}.}
\\tag{K30}

Definiere die Schichtdimensionen

b_j=\\dim(L_j/L_{j+1}).

Dann gilt und, da die Kette bei null endet,

n=\\sum_{j\\geq0}b_j.

### 1.1 Die gesuchte obere Wachstumsschranke

Für jedes betrachten wir die Abbildung

h\\longmapsto
\\big(a_1^{j-i}a_2^ih\\bmod L_1\\big)_{i=0}^{j}

von nach .

Ihr Kern ist genau : Alle Multiplikationen bis Grad liegen ohnehin in ; die zusätzlichen Bedingungen fordern genau die Multiplikationen vom Grad .

Somit ist die induzierte Abbildung auf dem Quotienten injektiv und es folgt

\\boxed{b_j\\leq(j+1)v.}
\\tag{K31}

In deiner ursprünglichen Indizierung lautet das:

\\boxed{
\\dim(V_k/V_{k+1})\\leq(k+2)v.
}

Die von dir vermutete Abschätzung ist also tatsächlich richtig.

Allgemeiner gilt für :

\\boxed{b_j\\leq(j-i+1)b_i.}
\\tag{K32}

Man kann deshalb nicht nur die erste, sondern auch jede spätere schmale Schicht als Ausgangspunkt für die Kontrolle aller nachfolgenden Schichten verwenden.

### 1.2 Verbindung zur Hilbert-Funktionstheorie

Die Quotienten tragen zwei wohldefinierte Multiplikationsabbildungen in den jeweils vorherigen Quotienten. Die gemeinsame Abbildung ist injektiv.

Dualisiert erhält man einen endlichdimensionalen graduierten Modul über

K\[X_1,X_2\],

der von seinen Erzeugern im Grad null erzeugt wird. Seine Hilbert-Funktion ist genau die Folge .

Das ist eine präzise Antwort auf Geminis vorgeschlagenen Methodentransfer: Wir haben hier tatsächlich einen natürlichen graduierten Modul, nicht bloß eine Analogie zur Hilbert-Funktionstheorie.

Allerdings sind die allgemeinen Hilbert-Funktionsschranken noch nicht stark genug, um die Gesamtdimension durch ein konstantes Vielfaches von zu kontrollieren. Dafür benötigen wir zusätzliche Brent-Struktur.

### 2\. Die erste neue Kopplung mit dem Defekt

Wir können das Wachstum wesentlich genauer mit unserer bisherigen quadratischen Theorie verbinden.

Erinnere dich an die Definition

\\rho_H=\\dim\\ker(H^3\\longrightarrow J),
\\qquad
\\Delta_H=\\rho_H-2s.

Daraus folgt exakt

\\dim HP_1=n+2v-\\Delta_H.

Betrachte nun die beiden Abbildungen

M_i:H/V_0\\longrightarrow J/H,
\\qquad
\[h\]\\longmapsto\[a_i h\].

Sie sind wohldefiniert, und ihre Bilder spannen gemeinsam den Raum auf.

Für gilt wegen der Kommutativität

M_1(\[a_2h\])=M_2(\[a_1h\]).

Damit liegt das Bild der injektiven Quotientenabbildung

V_0/V_1\\longrightarrow(H/V_0)^2

im Kern der Abbildung

(x,y)\\longmapsto M_1(y)-M_2(x).

Dieser Kern hat exakt die Dimension

2v-\\dim(HP_1/H)=\\Delta_H.

Wir erhalten also:

\\boxed{
\\dim(V_0/V_1)\\leq\\Delta_H.
}
\\tag{K33}

Mit K32 folgt sogar für alle :

\\boxed{
\\dim(V_k/V_{k+1})\\leq(k+1)\\Delta_H.
}
\\tag{K34}

Das ist eine direkte Verbindung zwischen der neuen Kette und Q23. Der bislang eher abstrakte Term kontrolliert den gesamten weiteren Verlauf der Kette nach dem ersten Schritt.

Bezeichnen wir mit den größten Index mit , erhalten wir beispielsweise

n\\leq v+\\frac{L(L+1)}2\\Delta_H.

Insbesondere erzwingt , dass . Andernfalls wäre ein nichttrivialer invarianter Unterraum.

Status: vollständiger Prosabeweis; keine Annahme über die Charakteristik und keine bewegte Rahmenwahl für K33–K34 erforderlich, abgesehen von der bereits vorausgesetzten Endlichkeit der Kette für die letzte Folgerung.

### 3\. Der neue Brent-Mechanismus: Polynomrelationen auf dem Träger

Hier liegt der aus meiner Sicht wichtigste Fortschritt dieser Untersuchung.

### Satz über das Polynomwachstum

Arbeite im generischen bewegten Rahmen über , gegebenenfalls nach einer konstanten Körper- und Basiserweiterung. Es gilt

a_i=\\frac{A_i+zB_i}{A_0+zB_0},
\\qquad
\\partial_z a_i=c_i.

Sei nichtnull und .

Dann gilt:

\\boxed{
hP_{D-1}\\subseteq J
\\quad\\Longrightarrow\\quad
\\dim hP_D=\\binom{D+2}{2}.
}
\\tag{K35}

Mit anderen Worten: Sobald ein Vektor genügend tief in der Multiplikationskette liegt, sind sämtliche Monome bis zum entsprechenden Grad auf seinem Träger linear unabhängig.

Bemerkenswert ist, dass dieser Satz auch in Charakteristik 2 gilt.

### Beweis

Angenommen, es existiert eine nichttriviale Polynomrelation vom Grad höchstens :

hF_0(1,a_1,a_2)=0,

wobei ein nichtnulles homogenes Polynom in drei Variablen ist.

Wähle unter allen solchen Relationen eine von minimalem positivem Grad .

Setze

j_i=h\\,\\frac{\\partial F_0}{\\partial X_i}(1,a_1,a_2).

Wegen liegen sämtliche in .

Die homogene Euler-Identität liefert

\\sum_i a_i j_i
=q\\,hF_0(1,a_1,a_2)=0.

Also ist .

Nun differenzieren wir die ursprüngliche Relation nach dem Scherparameter . Dabei dürfen auch die Koeffizienten von von abhängen.

Auf jeder Stelle im Träger von gilt

\\frac{d}{dz}F_0(1,a_1,a_2)=0.

Bezeichne die reine Koeffizientenableitung des Polynoms mit . Wegen folgt

h\\dot F_0(1,a_1,a_2)+c_1j_1+c_2j_2=0.

Auf dem Syzygienraum gilt

\\Theta(j)=c_1j_1+c_2j_2.

Somit

\\Theta(j)=-h\\dot F_0(1,a_1,a_2).

Die rechte Seite liegt in . Die linke Seite liegt in .

Wegen folgt

\\Theta(j)=0.

Die Injektivität von erzwingt für alle .

Damit verschwinden sämtliche partiellen Ableitungen von auf dem Träger von .

Ist eine dieser partiellen Ableitungen ein nichtnulles Polynom, haben wir eine Relation kleineren Grades. Das widerspricht der Minimalität von .

### Behandlung positiver Charakteristik

Es bleibt der Fall, dass alle partiellen Ableitungen bereits als Polynome identisch null sind.

In Charakteristik bedeutet das, dass sämtliche Exponenten durch teilbar sind. Über einer geeigneten algebraischen Körpererweiterung ist dann

F_0=G^p

für ein nichtnulles Polynom vom Grad .

Aus auf dem Träger folgt dort auch .

Eine lineare Abhängigkeit der ausgewerteten Monome über einem Erweiterungskörper besteht aber genau dann, wenn bereits über dem Ausgangskörper eine solche Abhängigkeit besteht. Das folgt unmittelbar aus der Invarianz des Matrixrangs unter Körpererweiterung.

Also erhalten wir wiederum eine Relation kleineren Grades, im Widerspruch zur Minimalität.

Wichtig zum Rahmen: Wir differenzieren ausschließlich im generischen bewegten Rahmen. Die abschließende algebraische Erweiterung zum Ziehen von -ten Wurzeln wird erst nach der Ableitungsrechnung benutzt. Es ist nicht erforderlich, die Derivation auf einen inseparablen Erweiterungskörper fortzusetzen.

Status: neuer vollständiger Prosabeweis, noch unabhängig zu auditieren. Verwendet die vorhandenen Brent-Bausteine T7 und , jedoch keine Division durch zwei, kein FE, FB, SN2 und keine Annahme .

### 4\. Konsequenzen für Wachstum und Länge der Kette

### 4.1 Tiefe Kettenglieder erzwingen quadratisches Polynomwachstum

Ist in , dann gilt

hP_j\\subseteq H,\\qquad
hP_{j+1}\\subseteq J,\\qquad
hP_{j+2}\\subseteq S.

Mit K35 folgt daher

\\boxed{
\\begin{aligned}
n&\\geq\\binom{j+2}{2},\\\\
m&\\geq\\binom{j+3}{2},\\\\
\\dim S&\\geq\\binom{j+4}{2}.
\\end{aligned}}
\\tag{K36}

Das ist deutlich stärker als die bloße Aussage, dass die Kette irgendwann bei null endet.

### Mindestdimensionen bei einem nichttrivialen Kettenglied

● Monome in H● zusätzliche Monome in J● zusätzliche Monome in S

| Nichttriviales Kettenglied | mindestens | mindestens | mindestens |
| -------------------------- | ---------- | ---------- | ---------- |
|                            | 1          | 3          | 6          |
|                            | 3          | 6          | 10         |
|                            | 6          | 10         | 15         |
|                            | 10         | 15         | 21         |
|                            | 15         | 21         | 28         |

Insbesondere gilt:

\\boxed{m\\leq9\\Longrightarrow V_1=0.}
\\tag{K37}

Das ist bereits für den neuen konkreten Rangfall entscheidend.

### 4.2 Schranken durch die Faseranzahl

Sei die Zahl verschiedener Wertepaare .

In einem unendlichen Körper kann man eine lineare Kombination wählen, die alle verschiedenen Fasern trennt.

Die Faserprojektionen lassen sich dann durch Polynome in vom Grad höchstens ausdrücken.

Wegen der Abwesenheit nichttrivialer invarianter Unterräume folgt zunächst

L_{N_{\\rm Fas}-1}=0.

K35 verbessert diese lineare Längenkontrolle: Für muss die Zahl der Fasern im Träger eines Kettenvektors bereits mindestens

\\binom{j+4}{2}

betragen.

Die maximale Kettentiefe wächst damit höchstens in der Größenordnung der Quadratwurzel der Faseranzahl beziehungsweise der Dimension .

### 4.3 Schranken durch

Für und gilt zusätzlich

hP_{j-1}\\subseteq V_0.

Damit

s\\geq\\binom{j+1}{2}.

In Charakteristik ungleich 2 können wir den vorhandenen Satz L7,

s\\leq3g+6d,

hinzunehmen. Es folgt

\\boxed{j(j+1)\\leq6g+12d.}
\\tag{K38}

Damit ist die Kettentiefe auch durch beschränkt.

Offen bleibt eine von sämtlichen Dimensionen unabhängige Längenschranke. Die bisherigen Abschätzungen liefern sie noch nicht.

### 5\. Eine stärkere quantitative Invarianzschranke

Wir können aus K35 noch eine wichtige Konsequenz ziehen, ohne die ganze Kette auswerten zu müssen.

Satz:

\\boxed{
s>0\\Rightarrow v\\geq2,
\\qquad
s\\geq2\\Rightarrow v\\geq3.
}
\\tag{K39}

Die erste Aussage folgt sofort: Für besitzt Dimension drei und liegt in . Allgemeiner lässt sich durch das bekannte Stufenbasisargument zeigen, dass .

Für die zweite Aussage benötigen wir den neuen Polynomwachstumssatz.

Seien linear unabhängig. Ich behaupte:

\\dim(hP_1\\cap h'P_1)\\leq1.

Angenommen, der Schnitt besitzt zwei unabhängige Elemente. Dann gibt es lineare homogene Polynome mit

hf_1(a)=h'g_1(a),
\\qquad
hf_2(a)=h'g_2(a),

wobei und jeweils linear unabhängig sind.

Durch Elimination folgt

h(f_1g_2-f_2g_1)(a)=0.

Da , liefert K35 die Unabhängigkeit sämtlicher quadratischer Monome auf dem Träger von . Daher ist bereits als Polynom

f_1g_2-f_2g_1=0.

Die eindeutige Primfaktorzerlegung im Polynomring und die lineare Unabhängigkeit der Linearformen erzwingen eine gemeinsame skalare Proportionalität zwischen und .

Damit würde eine nichttriviale Linearform einen nichtnullen Vektor aus annullieren. Das ist wiederum nach K35 unmöglich.

Folglich gilt

\\dim(hP_1+h'P_1)\\geq5.

Wähle nun eine Stufenbasis von und wende das Argument auf ihre beiden letzten Basisvektoren an. Die davor liegenden Basisvektoren haben frühere Pivotpositionen und liefern daher mindestens zusätzliche unabhängige Vektoren.

Somit

\\dim(V_0P_1)\\geq s+3.

Wegen folgt , also .

Status: neuer Prosabeweis, charakteristikfrei im generischen bewegten Rahmen. K39 benötigt weder die quadratische Fehlerrechnung noch L7.

Für den konkreten Fall ist dieser Satz sehr wirksam. Asymptotisch bleibt er dagegen zunächst eine additive Verbesserung.

### 6\. Reicht eine Kontrolle für die Steigung ?

Hier ergibt sich eine wichtige strategische Einschränkung.

Mit DIM1, DIM3 und Q21 allein reicht keine nichttriviale Konstante aus, um zu erreichen.

Das lässt sich exakt ausrechnen.

Nehmen wir an, wir könnten universell beweisen:

n\\leq Cv.

Aus DIM3 folgt

3m\\leq3x+5Cv-5g-5d-5e.

Mit DIM1 erhalten wir nach Elimination von :

6m\\leq x+(10C+5)v-5g+5h_\*.
\\tag{I}

Daneben steht Q21:

6m\\leq25x-9v-5g-48e-17h_\*.
\\tag{II}

Wir bilden die gewichtete Kombination, in der verschwindet. Für sind die verbleibenden Defektbeiträge nichtpositiv.

Damit folgt exakt

\\boxed{
6m\\leq
\\left(25-\\frac{108}{5C+7}\\right)x.
}
\\tag{K40}

Die daraus resultierende allgemeine Steigung lautet

\\boxed{
c(C)=\\frac{24}{5}+
\\frac{6}{5\\left(25-\\frac{108}{5C+7}\\right)}.
}

Bedingte Steigung aus DIM1, DIM3, Q21 und n ≤ Cv

Konstante C

### 2,00

### 4,8643533

Ziel 44/9

4,888889

Selbst C = 1 erreicht in dieser Ungleichungskette lediglich 39/8.

| Angenommene Konstante | Resultierende Steigung |
| --------------------- | ---------------------- |
| 1                     |                        |
| 2                     |                        |
| 3                     |                        |
| 4                     |                        |
| 10                    |                        |

### Warum nicht erreichbar ist

Das reine -Profil bleibt bestehen:

g=d=e=h_\*=s=0,\\qquad n=v=x.

DIM3 erlaubt dort

x=\\frac38m.

Dieses Profil erfüllt für jedes . Es entspricht genau der Steigung .

Das ist natürlich kein echtes Verfahren. Es ist lediglich ein weiterhin zulässiges Profil der genannten Ungleichungen.

Daraus folgt aber eine klare Forschungsentscheidung:

Wir müssen sowohl das reine -Profil als auch das reine -Profil quantitativ kontrollieren.

Eine gewichtete Abschätzung

n\\leq Cv+C'(g+d+\\cdots)

beseitigt dieses Problem ebenfalls nicht. Sie ist im reinen -Profil nicht stärker.

Eine Konstante ohne zusätzliche Terme würde wegen bereits und damit direkt erzwingen. Es gibt also keine sinnvolle Zwischenkonstante, die in dieser Beweiskette genau liefert.

Status: exakte, bedingte Konsequenz der angegebenen Ungleichungen. Die rationale Arithmetik wurde zusätzlich mit Python geprüft.

### Warum die allgemeinen Kettenargumente allein kein absolutes liefern

Betrachte als abstraktes Modell Auswertungsräume von Polynomen in zwei Variablen auf hinreichend vielen verschiedenen Punkten:

J=P_{D+1},\\qquad H=P_D.

Wähle die Punkte so, dass die Auswertung bis zum erforderlichen Grad injektiv ist, auch nach Entfernung eines einzelnen Punktes.

Dann enthält keinen nichttrivialen invarianten Unterraum, und es gilt

V_0=P_{D-1},\\quad V_1=P_{D-2},\\ldots

sowie

n=\\binom{D+2}{2},\\qquad v=D+1.

Daher

\\frac nv=\\frac{D+2}{2}\\longrightarrow\\infty.

Das ist kein Gegenbeispiel zur gewünschten Schranke für echte Bilinearverfahren. Es zeigt jedoch, dass selbst gutes Polynomwachstum und das Fehlen invarianter Unterräume nicht genügen. Eine absolute quantitative Stabilitätsschranke muss weitere spezifische Brent-Bedingungen ausnutzen.

### 7\. Vollständige Auswertung der neun Fälle für

Hier ist der bisher greifbarste Ertrag der neuen Theorie.

Wir arbeiten mit im selben generischen bewegten Rahmen wie Q21. Dann gilt

x=4,\\qquad k=17,\\qquad e=0.

Die Ausgangsliste stammt aus deiner Nachricht und [Claudes Prüfnotiz in PR 393](https://github.com/Justus42/matmul-rank-n2m/pull/393?utm_source=chatgpt.com).

Ich habe sämtliche neun Tupel mit Python gegen DIM1 und DIM3 geprüft. Alle stimmen rechnerisch.

Q23 fordert

4\\nu_\\lambda+6\\Delta_H+2\\chi
\\leq100-(54+9v+5g+17h_\*).

Die rechte Seite ist das noch verfügbare Budget für die zusätzlichen Defekte.

Ausgangsliste

### 9

Nach K39

### 2

Nach E2

### 1

Vorläufige Prosaausschlüsse, noch nicht in Lean formalisiert.

| Nr. |               | Q23-Restbudget | Ergebnis           |
| --- | ------------- | -------------- | ------------------ |
| 1   | (1,0,1,1,4,3) | 20             | Ausgeschlossen:    |
| 2   | (1,1,1,0,5,4) | 32             | Ausgeschlossen:    |
| 3   | (1,2,0,1,5,4) | 10             | Ausgeschlossen:    |
| 4   | (1,3,0,0,6,5) | 22             | Ausgeschlossen:    |
| 5   | (2,0,1,0,4,2) | 28             | Ausgeschlossen:    |
| 6   | (2,1,0,1,4,2) | 6              | Ausgeschlossen:    |
| 7   | (2,2,0,0,5,3) | 18             | Ausgeschlossen:    |
| 8   | (3,0,0,1,3,0) | 2              | Ausgeschlossen: E2 |
| 9   | (3,1,0,0,4,1) | 14             | Noch offen         |

Für Nr. 8 verschwinden wegen sämtliche relevanten Brent-Fehler im generischen Rahmen. Somit ist , und E2 liefert

6n\\leq\\dim S.

Hier wäre aber

18\\leq17,

ein Widerspruch.

### Zusätzlicher unabhängiger Ausschluss von Nr. 7

Weil , gilt nach K37 .

K33 würde bei Nr. 7 daher

s=3\\leq\\Delta_H

erzwingen. Gleichzeitig folgt aus :

\\Delta_H\\leq2v-2=2.

Auch auf diesem Weg entsteht ein Widerspruch. Das bestätigt, dass die Kette nicht nur über K39, sondern auch direkt über ihre Kopplung an wirksam ist.

### 8\. Das letzte Tupel lässt sich weiter eingrenzen

Übrig bleibt

(v,g,d,h_\*,n,s)=(3,1,0,0,4,1).

Für diesen Fall können wir die bekannte Modulstruktur bei nutzen.

Hierfür wählen wir zusätzlich den generischen Rahmen mit FE, also reinen Fasern und konstanten normierten Rang-zwei-Formen auf jeder solchen Faser. Diese Eigenschaften gelten im generischen Scherrahmen. Die bereits verwendeten Defektgrößen dürfen dabei nicht aus einem anderen Rahmen übernommen werden.

### 8.1 Es muss gelten

Aus der bekannten Modulrechnung für folgt

g\\leq p\\leq2g.

Da , ist also .

Wäre , dann wäre , weil der gerichtete Brent-Fehler in dem eindimensionalen Raum liegt.

Wegen gilt zudem .

Somit besitzt mindestens Dimension drei. Q17–Q18 würden liefern

6\\dim H_e\\leq\\dim S+q_Y.

Da und , ergäbe sich

18\\leq17.

Also ist ausgeschlossen und

\\boxed{p=2.}

### 8.2 Der verbleibende Brent-Fehlerraum

Bei gilt

\\dim U=p-g=1,
\\qquad D=U\\times U.

Sämtliche ersten Brent-Fehler sind daher auf unterstützt. Insbesondere

q_Y=\\nu_\\lambda=0.

Wegen folgt aus Q18:

6\\dim H_e\\leq\\dim S=16.

Also .

Andererseits liefert L5 wegen

b_e\\leq2.

Damit steht exakt fest:

\\boxed{
b_e=2,\\qquad \\dim H_e=2,\\qquad r_e=0.
}

Der gerichtete Brent-Fehler auf besitzt Rang zwei. Folglich müssen wegen L3b und L4 der erste und der zweite gerichtete Fehler jeweils Rang eins besitzen.

### 8.3 Kontrolle von und

Aus folgt in Q14 unmittelbar .

Die exakte Formel

\\dim HP_1=n+2v-\\Delta_H
=10-\\Delta_H

und , , ergeben .

Q23 liefert andererseits

6\\Delta_H\\leq14.

Somit

\\boxed{\\Delta_H\\in\\{1,2\\}.}

Aus Q22 ergeben sich folgende zwei Möglichkeiten:

| Größe | Restfall I | Restfall II |
| ----- | ---------- | ----------- |
|       | 1          | 2           |
|       | 3          | 4           |
|       | 0          | 0           |
|       | 9          | 8           |
|       | 16         | 13          |
|       | 8          | 11          |
|       | 2          | 2           |
|       | 1          | 1           |
|       | 2          | 2           |
|       | 2          | 2           |
|       | 1          | 1           |
|       | 0          | 0           |

Wir müssen also nicht mehr neun sehr unterschiedliche Defektprofile untersuchen. Es verbleiben zwei eng verwandte strukturelle Fälle mit einem eindimensionalen Fehlerträger.

Status: Prosaherleitung aus den vorhandenen d=0-Modulidentitäten sowie Q14, Q17–Q18 und Q23. Q14 habe ich anhand der Zerlegung in symmetrische und schiefsymmetrische Matrizen erneut gegengehalten; eine unabhängige Prüfung und Formalisierung bleiben erforderlich.

### 9\. Kann Q27 den letzten Fall beseitigen?

Nicht allein.

Im letzten Tupel vereinfacht sich Q27 auf

86+6\\Delta_H+12\\zeta
\\leq100+24\\theta_\\lambda.

Für beziehungsweise lautet die erforderliche Zusatzkontrolle somit

\\begin{aligned}
12(\\zeta-2\\theta_\\lambda)&\\leq8,\\\\
12(\\zeta-2\\theta_\\lambda)&\\leq2.
\\end{aligned}

Da sämtliche beteiligten Ränge ganzzahlig sind, folgt in beiden Fällen

\\boxed{\\zeta\\leq2\\theta_\\lambda.}
\\tag{K41}

Insbesondere würde eine Komb
---

Nachtrag (vom Chat aus Bildschirmfotos abgeschrieben, Formeln in Textform; §11 fehlt weiterhin):

…Insbesondere würde eine Kombination θ_λ = 0, ζ ≥ 1 beide Restfälle ausschließen.

Aber bislang besitzen wir keinen Satz, der diese Kombination erzwingt. Die numerische Wahl θ_λ = ζ = 0 bleibt mit den genannten Ungleichungen verträglich.

Das bedeutet nicht, dass eine solche Tensorzerlegung existiert.

Status: bedingte exakte Auswertung von Q27. Der Ausschluss über K39 und E2 hängt nicht von Q27 ab. Ich würde Q27 erst nach dem gesonderten Audit seiner Beweiskette als weiteren gesicherten Baustein behandeln.

### 10. Mein Vorschlag für den unmittelbar nächsten Forschungsangriff

Ich würde den verbliebenen Rangfall jetzt vor einer weiteren allgemeinen Steigungsverbesserung priorisieren.

Die Situation ist außergewöhnlich konkret: d = 0, g = 1, p = 2, U = Kw, dim H = 4, dim H_e = 2, V₀ = Kh₀.

Wir wissen, dass h₀P₁ ⊆ H, dim h₀P₁ = 3. Also existiert genau ein zusätzlicher Basisvektor h′_*, sodass H = h₀P₁ ⊕ Kh′_*.

Zugleich liefert K35: dim h₀P₂ = 6, dim h₀P₃ = 10.

Diese beiden stark strukturierten Polynomräume müssen nun mit dem zweidimensionalen Brent-Fehlerraum Kw × Kw gekoppelt werden.

Ich würde insbesondere untersuchen, ob der zusätzliche vierte Vektor überhaupt mit sämtlichen Brent-Gleichungen vereinbar sein kann.

Das erscheint mir wesentlich überschaubarer als ein erneuter Angriff auf alle Defektprofile.

### Fazit (aus Bildschirmfoto abgeschrieben; §11 ist laut Justus eine Übergabe und fehlt hier)

Der neue Polynomwachstumssatz K35 ist für mich wesentlich wertvoller als eine weitere kleine Verbesserung von 606/125. Er nutzt die Beweglichkeit des Rahmens, um nicht nur Fehlerdimensionen, sondern auch die algebraischen Relationen auf den Trägern einzelner Vektoren zu kontrollieren.

Das ist ein wiederverwendbarer struktureller Mechanismus und genau die Art Fortschritt, die wir gesucht haben.

Der unmittelbare Prüfstein ist jetzt der letzte Rangfall bei m = 9. Wenn die neue Herleitung dem unabhängigen Audit standhält, ist dieser Fall deutlich näher an einer vollständigen Lösung als zuvor.

Prüfvorbehalt: Die neuen Aussagen K30–K39 sind Prosabeweise meiner Rechnung, K40 und K41 exakte bedingte Folgerungen. Die Fallarithmetik wurde tatsächlich mit Python ausgeführt. Es fehlen insbesondere der unabhängige Audit von K35 und K39, die Lean-Formalisierung und ein Ausschluss des letzten Restfalls. Ich habe keine [Neuheitsbehauptung.]
