Außerhalb der Stufen, ungeprüft, kein Status.

# astra-verdrehung · Die binäre Hülle der Transporter

| Aussage für die sechs Profile | Belegart |
|---|---|
| In jeder Produktbasis gilt $a\ge2$, auch bei Verdrehung. | hergeleitet §§1–3 |
| Bei $a=2$ ist die Verdrehung zwingend. Für die kleinste binäre Hülle $T$ der Transporter gilt $j=\dim T-n\le3$ und $n-n_0\le2j$. | hergeleitet §§2–4 |
| Bei $a=2,h^*=0$ gilt sogar $j=1$. Es bleibt eine Rang-eins-Richtung oder eine symmetrische Matrixfamilie. | hergeleitet §3 |
| Ohne Verdrehung bleibt nur Profil 15.10 mit $(a,u)=(3,2)$ oder $a=4$, $2\le u\le4$. | hergeleitet §4 |
| Ohne Verdrehung ist jeder Gruppendefekt eine gemeinsame Belegung aller sieben Punkte. Eine Schranke mit einem Zusatzterm gilt auch bei Verdrehung. | hergeleitet §5 |
| (V-h) für die ganze Klasse und der Ausschluss jeder Verdrehung darin | vermutet, offen |

[Auftrag](auftrag-astra-verdrehung.md), Stand von main e61678f. Rein lineare Argumente, keine Suchrechnung, keine Fremdmodelle. Keine Ränge für 10 bis 15, keine Fallanalysen dieser Breiten und keine Breiteninduktion als Eingang.

## 1. Räume und Eingänge

**Übernommen.** Notation nach [AZ §§1,5,6](astra-sechzehner-zwei.md) und [Gegenlesung Teil 1](opus-gegenlesung-sechzehner-zwei.md). Über $\mathbf F_2$ seien $A=\mathbf F_2^3$, $X=\mathbf F_2^m$. Die Stellen haben linke Spalten $p,q$ und rechte Zeilen $v^T,u_i^T$ (unten schreiben wir $u_i,v_i$). Die drei Farbpaare sind $(p,u_i),(q,v_i),(p+q,u_i+v_i)$, bezeichnet mit $(P_c,U_c)$. Der Pfad ist $(P_c\otimes U_c)_c$. Die Pfade spannen $V$, diejenigen mit abhängigem $p,q$ (Y) spannen $W$, die übrigen Stellen bilden Ω. Es gilt $\dim V=2m-k$, $u=\dim V-\dim W$. Die Produkte sind unabhängig. Für $K=\mathbf F_2(s)$ setzen wir
$$
 D_s=\langle (p+s q)\otimes(u_i+s v_i)\rangle,\qquad S_s=D_s^\perp.
$$
Bei $g=0$ gilt $\dim S_s=m+k$. Der binäre Spann $L$ der Ausgabematrizen auf Ω enthält nach Skalarerweiterung $S_s$, mit $a=\dim L-\dim S_s$. Der Transporterraum $M_s$ besteht aus den Matrizen $G:X_K\to A_K$ mit $G(u_i+s v_i)\in K(p+s q)$ an allen Stellen. Die Kreuzprodukte $[w]_\times G$ spannen $B_s=\mathrm{Kos}(s)\subseteq S_s$ von Dimension $3n$, $n=\dim M_s$, $h^*=m+k-3n$. Konstantenraum $M_0$ bedeutet hier Erfüllung aller drei Farbbedingungen, keine Spezialisierung bei null. Seine Dimension ist $n_0$.

**Übernommen.** Aus [Kopplungspreis §§2,4](../char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md), AZ §6 und dem allgemeinen [Quadrikpreis (G3)](../char2-allgemein/chatgpt-f2-architektur.md), [Gegenlesung Punkt 2](../char2-allgemein/opus-gegenlesung-f2-architektur.md), benutzen wir bei $k=1,g=0,d+e\le2$
$$
 u\le a=d_\Omega+q_{\rm Om}\le2d,\qquad
 \rho=3n-k_H\le1,\qquad \rho>0\Rightarrow \rho<a .
$$
Hier ist $k_H$ der Rang der $3n$ Zeilen einer Transporterbasis. Tatsächlich sind ihre Auswertungen auf $u_i+s v_i$ die drei Koordinaten von $(p+s q)\gamma_i$ je Transporter. Das ist nach derselben Normierung wie in AZ §5 genau $HP_1$, und die rechten Werte spannen nach Brent. Die in einem älteren Auftrag genannte Gleichheit $\rho=0$ wird nicht vorausgesetzt. Bei $h^*=0$ wäre sie wegen $3n=m+1$ unmöglich. Die Profilparameter übernehmen wir aus [OV §0](claude/opus-vh-ersparnis-eins.md). Die vier Profile mit $d=1$ haben $a\le2$, die beiden mit $d=2$ haben $a\le4$.

## 2. Der Rang der Kreuzprodukte modulo den Syzygien

**Hergeleitet.** $S_s$ enthält auch nach beliebiger Körpererweiterung keine Matrix $w\otimes\xi$ vom Rang eins. Sonst wäre an jeder Stelle entweder $w\cdot(p+s q)=0$ oder $\xi(u_i+s v_i)=0$. Direkt über einer Erweiterung muss man dabei die Abhängigkeit von $s$ beachten. Fixiere die beiden Teilmengen der Stellen. Die auf der ersten liegenden linken Vektoren spannen einen echten Teilraum, die auf der zweiten liegenden rechten ebenfalls. Um daraus einen Widerspruch zu gewinnen, benutzen wir zwei **unabhängige** Farben. Der linke Rangverlust bleibt bei $s$, der rechte gilt durch Umbenennung auch bei $t$. Wähle entsprechende nichtverschwindende Annullatoren über $\mathbf F_2(s,t)$. Die Brent-Kontraktion gibt dann null auf der Stellenseite und $(s+t)w\otimes\xi$ auf der Zielseite ($w,sw$ links und $t\xi,\xi$ rechts). Das ist unmöglich. Insbesondere hat jeder nichtverschwindende Transporter Rang drei. Bei Rang zwei wähle $w$ im Bild, bei Rang eins außerhalb, dann hätte $[w]_\times G$ Rang eins.

**Hergeleitet.** Sei $T$ der kleinste binäre Matrixraum mit $M_s\subseteq T_K$. Man erhält ihn durch Ausmultiplizieren der Nenner einer Basis und Spannen sämtlicher Koeffizienten. Denn jede binäre annullierende Gleichung gilt koeffizientenweise. Daher $[A]_\times T\subseteq L$. Setze $j=\dim T-n$. Es gilt $j=0$ genau bei $n=n_0$, denn die binären Elemente von $M_s$ erfüllen durch Koeffizientenvergleich genau die drei Farbbedingungen. Allgemein gilt
$$
 n-n_0\le2j.
$$
Für diese Aussage wähle auf $T$ aus den Gleichungen $(p+s q)\times G(u_i+s v_i)=0$ genau $j$ unabhängige Zeilen über $K$. Ihre höchstens $3j$ binären Koeffizientenzeilen schneiden genau $M_0$ aus. Daher $n+j-n_0\le3j$.

**Hergeleitet (Kernlemma).** Für $G\in T_K\setminus M_s$ betrachte
$$
 C_G:A_K\to L_K/B_s,\quad w\mapsto [w]_\times G\bmod B_s .
$$
Alles Folgende gilt auch über dem algebraischen Abschluss von $K$. Schreibe $G_i$ für eine Basis von $M_s$. Ist $w\ne0$ im Kern, gilt
$$
 [w]_\times G=\sum_i [v_i]_\times G_i,\qquad
 \sum_i(w\times v_i)^T G_i=0.
$$
Bei $\rho=0$ sind alle $v_i$ Vielfache von $w$. Bei $\rho=1$ gilt dasselbe, außer wenn $w$ senkrecht auf allen Koeffizientenvektoren $r_i$ der einzigen Relation $\sum r_i^T G_i=0$ steht. Diese $r_i$ spannen mindestens eine Ebene, sonst hätte ein nichtverschwindender Transporter einen linken Kern. Es gibt also höchstens eine projektive Ausnahmerichtung.

In jeder gewöhnlichen Kernrichtung folgt $G\equiv w\otimes\xi\pmod {M_s}$ mit $\xi\ne0$. Dann liegt $w^\perp\otimes\xi$ in $L_K$ und trifft $S_s$ nur in null. Insbesondere haben $C_G$ und seine Projektion nach $L_K/S_s$ beide Rang zwei. Damit hat $C_G$ immer Rang mindestens zwei, denn ein größerer Kern als eine Gerade enthielte eine gewöhnliche Richtung.

**Hergeleitet.** Bei $a\le1$ gilt $\rho=0$ und $\dim L_K/B_s=a+h^*\le2$. Jedes zusätzliche $G$ hätte also eine gewöhnliche Kernrichtung, entgegen $a\le1$. Damit wäre $n=n_0$, was AZ §5 wegen $6n\ge2m>2m-1$ ausschließt. Das ergibt $a\ge2$ ohne Bedingung an $b,\lambda,\tau,e_{\rm tot}$.

## 3. Die Grenze a = 2

**Hergeleitet.** Bei $a=2$ und $h^*\rho=0$ hat jede nichttriviale Klasse $G$ modulo $M_s$ nach Projektion von $C_G$ auf $L_K/S_s$ Rang zwei. Für $h^*=0$ folgt das unmittelbar. Für $h^*=1$ und $\rho=0$ folgt es aus dem Kernlemma bei Rang zwei und durch Dimensionsverlust höchstens eins bei Rang drei. Für $h^*=1,\rho=1$ müssen wir die Ausnahmerichtung separat behandeln. Diesen Fall grenzen wir unten ab.

**Hergeleitet.** Ein linearer Raum von $2\times3$-Matrizen über einem algebraisch abgeschlossenen Körper, dessen nichtverschwindende Elemente Rang zwei haben, hat Dimension höchstens zwei. Sonst identifiziert die erste Zeile einen dreidimensionalen Teilraum mit dem Zeilenraum und die zweite Zeile hätte als Endomorphismus einen Eigenvektor. Also $j\le2$ bei $h^*\rho=0$.

Im übrigen Fall können schlechte Klassen (Rang unter zwei nach Projektion) nur im Kern $D$ der Auswertung $G\mapsto C_G(w_0)$ an der Ausnahmerichtung liegen. Ohne solche Richtung gilt wieder $j\le2$. Im Raum $D$ hat der Teil mit $w_0\times v_i=0$ für alle $i$ Kodimension höchstens eins, da die Relation eindeutig und die Darstellung in $B_s$ eindeutig ist. Dieser Teil besteht aus Korrekturen $w_0\otimes\xi$ modulo $M_s$. Seine Dimension ist höchstens eins, denn die Projektionen auf $L_K/S_s$ geben auf $A/Kw_0$ einen Raum invertierbarer Zweiermatrizen samt null (Eigenvektorargument). Wähle im gesamten Klassenraum einen Unterraum der Kodimension höchstens eins, der $D$ genau in diesem guten Teil trifft, durch Fortsetzung einer Linearform. Das vorige Zeilenargument gibt $j\le3$.

**Hergeleitet für $h^*=0$.** Alle Klassen haben Rang zwei modulo $B_s=S_s$. Zwei unabhängige Klassen können nicht dieselbe Kerngerade haben (wieder das Zweierargument). Bei $j\ge2$ wähle daher zwei unabhängige Klassen mit gewöhnlichen Kernrichtungen $w,w'$ über dem algebraischen Abschluss. Sie haben Vertreter $w\otimes\xi,w'\otimes\xi'$. Auch eine Linearkombination mit beiden Koeffizienten ungleich null hat gewöhnliche Richtung, bis auf höchstens einen projektiven Parameter. Ihr Rang-eins-Vertreter kann sich von der Kombination um einen Transporter vom Rang drei unterscheiden. Um diesen Schritt zu umgehen, betrachten wir den **ganzen** Raum $T$.

Die Abbildung $A\otimes T\to L$ durch Kreuzmultiplikation hat Kern der Dimension $3j-2$, weil bereits eine zusätzliche Klasse das ganze zweidimensionale Restbild liefert. Für jede gewöhnliche Richtung enthält dieser Kern $w\otimes(w\otimes\xi)$. Auf einer projektiven Geraden von Klassen wäre die Kerngerade des zugehörigen Zweier-Zeilenbüschels durch die drei Minoren parametrisiert. Wir geben im Folgenden einen direkten Dimensionsbeweis für den Ausschluss einer solchen Geraden.

Beschränke $T_K$ auf die Summe von $M_s$ mit den zwei Zusatzrichtungen. Dann hat der Kreuzkern Dimension vier. Die drei quadratischen Minoren des Büschels sind linear unabhängig. Andernfalls lägen alle Kerngeraden in einer festen Ebene, und die Einschränkung auf diese Ebene wäre ein Büschel von Zweiermatrizen konstanten Ranges eins. Zwei unabhängige Matrizen vom Rang eins mit Summe vom Rang eins haben einen gemeinsamen Bild- oder Zeilenfaktor. Eine gemeinsame Kernrichtung ist ausgeschlossen. Bei gemeinsamem Bild würde die verbleibende dritte Spalte modulo dieses Bildes für einen Parameter verschwinden, ebenfalls unmöglich. Die Kerngeraden bilden also nach Basiswechsel den Kegelschnitt $(1,t,t^2)$. Die Quadrate $ww^T$ spannen schon nach Weglassen endlich vieler Parameter Dimension fünf (Potenzen null bis vier). Fünf unabhängige solche Quadrate bleiben nach Tensorieren mit jeweils einem nichtverschwindenden $\xi$ unabhängig. Das widerspricht der Kerndimension vier. Also $j=1$ nach AZ §5.

**Hergeleitet (Dichotomie).** Der Kreuzkern auf $A\otimes T$ ist jetzt eine binäre Gerade. Gibt es eine Rang-eins-Matrix $w\otimes\xi$ in $T$ über dem algebraischen Abschluss, so erzeugt $w\otimes w\otimes\xi$ diesen Kern. Damit ist die Matrix projektiv eindeutig und binär normierbar (ein nichtverschwindender Schnitt des binären Erzeugers). Andernfalls ist die Kerngerade durch einen Tensor vom Rang drei bezüglich $A\mid T$ erzeugt. Denn bei Rang eins wäre die Matrix schon von Rang höchstens eins, und bei Rang zwei hätte man nach Basiswechsel $e_1\times G_1+e_2\times G_2=0$. Beide Matrizen hätten dritte Zeile null. Ihr Spann schneidet die Hyperebene $M_s$ nichttrivial, entgegen §2. Bei Rang drei ergeben die drei unabhängigen Matrizen $G_i$ des Kernerzeugers für jedes $x$ eine symmetrische Matrix $Z(x)$ mit Spalten $G_i x$, direkt durch die drei Kreuzgleichungen.

Schneide $M_s$ mit dem Spann dieser drei Matrizen. Die Koeffizienten bilden eine Ebene $b^\perp$ (alle drei wären gegen die Koszul-Unabhängigkeit). Mit $l=p+s q$ gilt somit $Z(u_i+s v_i)b^\perp\subseteq Kl$. Für $l,b$ unabhängig folgt
$$
 Z(u_i+s v_i)\in\langle ll^T,bb^T\rangle .
$$
Denn die symmetrische Bilinearform verschwindet auf $l^\perp\times b^\perp$, was in Koordinaten mit den beiden Kovektoren als ersten Basisformen genau diese zwei Diagonaleinträge lässt. Für proportionale Richtungen wird diese Folgerung nicht benutzt. Ob solche symmetrischen Familien mit Brent vereinbar sind, bleibt offen.

## 4. Breite eins mit zusätzlichem linken Quotienten

**Übernommen aus AZ §5.** Bei $6n_0>2m-k$ gibt es eine binäre Linearform $\xi\ne0$ auf $X$, die an jeder Y-Stelle den rechten Wert der fehlenden Farbe annulliert. Es gilt $u\ge2$. Ferner $|Y|=2\dim W-a+u$ bei $g=0$, und die Stellen mit jeweils derselben fehlenden Farbe sind pfadunabhängig.

**Hergeleitet.** Schreibe $W_c$ für die Projektionen von $W$. Dann
$$
 \sum_c\dim W_c-\dim W\le a-u
$$
durch Zählen der drei Projektionskerne wie in AZ. Nach Anwendung von $\xi$ rechts hat jeder Y-Pfad zwei gleiche Einträge und einen Nulleintrag. Sei $D\subseteq A$ der Spann der auftretenden Einträge. Die Summenabbildung auf dem Produkt der $W_c$ nach Anwendung von $\xi$ hat Bild $D$ und tötet $W$. Daher $\dim D\le a-u$.

Projiziere links weiter auf $A/D$ der Dimension $z$. Jede aktive Y-Stelle verschwindet als Produkt, weil ihre gemeinsame linke Richtung in $D$ liegt. Der projizierte Pfadspann hat Dimension höchstens $u$. Über dem binären Körper bestimmt jeder projizierte Nichtnullpfad das Produkt, sofern seine beiden aktiven Farbpositionen erkennbar sind. Vor dem linken Quotienten hat eine aktive Ω-Stelle genau zwei nichtverschwindende Pfadeinträge. Nach dem Quotienten kann einer davon verschwinden. Dann gibt es zwei mögliche Produkte zum selben Pfad. Diese Mehrdeutigkeit ist für den folgenden Schluss wesentlich.

**Hergeleitet, Fall $a=u=3$.** Hier ist $D=0$, die Mehrdeutigkeit entfällt. Es müssen mindestens sechs verschiedene Nichtnullpfade vorkommen, da die sechs linken Eingabekoordinaten der Breite eins benötigt werden. Der Pfadraum ist also dreidimensional. Jeder aktive Pfad liegt in genau einem der drei Kanalkerne. Kein Kanal ist identisch null, sonst hätten alle aktiven Produkte dieselbe rechte Richtung. Unter den sieben Nichtnullvektoren ist höchstens einer inaktiv. Für sechs aktive Vektoren braucht es mindestens zwei zweidimensionale Kerne (sonst höchstens $3+1+1$). Diese schneiden sich in einem inaktiven Nichtnullvektor. Jeder der beiden liefert daher höchstens zwei aktive Vektoren, der dritte muss ebenfalls eine Ebene sein. Die drei Kanalbilder sind Geraden. Dann gibt es höchstens drei verschiedene Pfade mit genau zwei aktiven Kanälen, ein Widerspruch.

**Hergeleitet, Fall $a=3,u=2$.** Es muss $\dim D=1$ gelten, sonst reichen drei Pfade nicht für sechs linke Koordinaten. Im zweidimensionalen linken Quotienten braucht man vier linke Koordinaten. Der Pfadraum hat Dimension zwei, da eine Gerade höchstens zwei Produkte erlaubt. Ein Nullpfad liefert kein Produkt (die beiden Farben mit rechtem Wert eins bestimmen die linke Matrix vollständig). Also muss mindestens ein Pfad mit nur einem Eintrag beide möglichen Produkte liefern. Tatsächlich braucht es mindestens zwei verschiedene Pfade mit nur einem Eintrag. Sonst müssten die beiden anderen Nichtnullpfade je zwei Einträge haben und auftreten. Sie summieren sich zum ersten, haben also dieselben zwei aktiven Positionen, weil verschiedene Zweierträger mindestens zwei Positionen in ihrer symmetrischen Differenz haben. Die Differenz ihrer Produkte hat dieselbe rechte Richtung, und ihr Pfad ist der erste. Damit ist diese Differenz eines der beiden schon gezählten Produkte zum ersten Pfad. Drei Produkte im Spann reichen nicht. Zwei verschiedene Einzeleinträge müssen zudem unabhängige Außenwerte besitzen, sonst liegen alle projizierten linken Spalten in einer Geraden.

**Hergeleitet.** Ohne Verdrehung ist $3n\le m$. Denn eine Relation der konstanten Zeilen mit Koeffizienten $w_j$ gäbe an jeder Ω-Stelle $\sum\eta_j w_j$ senkrecht auf $p,q$, wobei $G_j u_i=\eta_j p,G_j v_i=\eta_j q$. Die bloße Senkrechtstellung reicht hier noch nicht. Da die Summe parallel zu $p\times q$ ist, hat sie Kreuzprodukt null mit dieser Normalen. Nach AZ §5 spannen $(p\times q)\otimes\eta$ den ganzen Tensorraum. Also verschwindet die lineare Abbildung $z\otimes h\mapsto z\times\sum h_j w_j$ identisch und alle $w_j$ sind null. Damit entfällt $h^*=0$ ohne Verdrehung. Aus AZ §5, $a\le2d$ und dem obigen Ausschluss von $(3,3)$ folgt die Tafel.

## 5. Gruppendefekt und Grenzen

**Hergeleitet.** Sei $F:X\to A\otimes H_0$ die Zusammenfassung der konstanten Transporter, $H_0=\mathbf F_2^{n_0}$. Das letzte Argument gilt für diese Teilfamilie ebenso (AZ §5). Somit $c_0=\dim\ker F=m-3n_0$. Für die [Ω-Gruppenräume aus OV §0](claude/opus-vh-ersparnis-eins.md) schreibe $F G_{P,c}=P\otimes H_{P,c}$, also Bild des rechten Gruppenraums unter $F$. Setze $t_c=\dim\bigcap_P H_{P,c}$ und $r_c=\dim\sum_P P\otimes G_{P,c}$. Dann
$$
 e_c\le t_c+4c_0,\qquad 6t_c\le r_c.
$$
Denn eine Relation $\sum P\otimes x_P=0$ wird auf $\sum PP^T\otimes h_P=0$ abgebildet. Die sieben Quadrate haben als einzige Relation ihre Gesamtsumme (die drei Einheitsvektoren und ihre drei Paarsummen geben eine Basis der symmetrischen Matrizen). Also sind alle $h_P$ gleich. Im Kern dieser Zuordnung liegen nur Relationen über $\ker F$, höchstens $(7-3)c_0$ Dimensionen. Die gemeinsamen Werte erzeugen im Bild des Farbspanns sechs Dimensionen je Basisvektor. Bei $c_0=0$ hebt sich jeder gemeinsame Wert eindeutig zu einer Relation, dann gilt $e_c=t_c$.

**Hergeleitet.** Unverdreht gilt in der Restklasse $m=3n$, also $c_0=0$ und $6e_{\rm tot}\le2m-1+\theta$ durch Summieren. Außerdem $6(e_{\rm tot}-\dim\sum_c\bigcap_P H_{P,c})\le\theta$, da die drei Farbspannen nach der Identifikation durch $F$ die entsprechenden symmetrischen Teilräume enthalten und die Summenabbildung auf dem Produkt der Farbspannen Kern der Dimension höchstens $\theta$ hat ($g=0$). Diese Schranken erzwingen die für OV R6 benötigte Grenze $2l+\sigma_3$ nicht. Bei Verdrehung bleibt zusätzlich der Kernterm. Der Ausschluss in §2 umgeht H-e vollständig für $a\le1$.

**Vermutet, offen.** Für E₁₁ und 14.7 bleiben die beiden Formen aus §3, für C₁₂ und 15.9 der Zweig $a=2,1\le j\le3$ (bei $\rho=0$ höchstens zwei). Für 14.8 und 15.10 gelten dieselben Einschränkungen bei $a=2$, darüber bleibt die Verdrehung offen. Auch der unverdrehte Rest aus §4 ist nicht ausgeschlossen. Kein Gegenbeispiel. [Versuchseintrag](../../versuche/V-AV-astra-verdrehung.md).

**Vermutet (Lean).** Die unabhängige Umbenennung der Farben lässt sich über nichtverschwindende Minoren und zwei Einbettungen in einen rationalen Funktionenkörper formulieren. Die Gruppenzählung und die sieben Quadrate sind elementare Rangrechnung. Aufwendiger erscheinen der Basiswechsel zum algebraischen Abschluss, das Büschel der Minoren und die Überführung des Rahmenrangs in die Zeilendarstellung von §1.
