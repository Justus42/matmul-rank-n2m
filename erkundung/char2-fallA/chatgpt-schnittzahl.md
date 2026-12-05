Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von ChatGPT auf `auftrag-schnittzahl.md`, von Justus übergeben.

# Schnittzahl-Argument zu Fall A in Charakteristik 2

**übernommen (Quelle).** Repo `Justus42/matmul-rank-n2m`, gelesener Main-SHA `51fe9f9c0efc49feea680c69ac70ff77e1522bda`. Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/51fe9f9c0efc49feea680c69ac70ff77e1522bda/erkundung/char2-fallA/auftrag-schnittzahl.md), [Fable, Fall A](https://github.com/Justus42/matmul-rank-n2m/blob/51fe9f9c0efc49feea680c69ac70ff77e1522bda/erkundung/fable-char2/fable-char2-fallA-antwort.md), [C42](https://github.com/Justus42/matmul-rank-n2m/blob/51fe9f9c0efc49feea680c69ac70ff77e1522bda/erkundung/fable-char2/chatgpt-42-fallA-lesung.md), [Astra](https://github.com/Justus42/matmul-rank-n2m/blob/51fe9f9c0efc49feea680c69ac70ff77e1522bda/erkundung/astra-lage-10/openrouter/astra-char2-k52.md). Keine weiteren Projektdateien, kein Lean, keine Änderung am Repo. Die Inline-Formeln in der abgelegten C42-Fassung fehlen teilweise; die abgesetzten Formeln, insbesondere (16) und die korrigierte Basisforderung, sind vorhanden.

**hergeleitet (Prosa).** Ergebnis: Die Zahl neun ist aus der reinen Faserzählung nicht herzuleiten; sie setzt eine zusätzliche Schranke von mindestens 13 Fasern voraus. Die korrigierte Operatorform liefert tatsächlich gemeinsame Kerne, sogar linear unabhängige duale Faservektoren. Die virtuelle Porteous-Klasse ist null aus Dimensionsgründen und liefert keine obere Schranke für die Zahl der Paare. Eine konkrete Speziallage über GF(32) hat vollen Kubikenrang, Rang 10 an sämtlichen 32 affinen Parameterpunkten und 16 disjunkte Paare mit gemeinsamen Kernen der Dimension 3. Das widerlegt den bloßen Paarausschluss, nicht den Ausschluss von Fall A. Insbesondere fehlen in dieser Speziallage neun unabhängige Schnittzeugen über GF(32).

## 1. Herkunft der Neun

**übernommen (Quelle).** Fable §3 nimmt die direkte Zerlegung $\mathcal K=\bigoplus_P X_P$, $\dim\mathcal K=17$, $d_P=\dim X_P\in\{1,2\}$, die Invarianz der Fasern unter $L^*,N^*$ sowie die 34 Y-Summanden an. C42 §7 ersetzt die unzureichende Forderung nach verschiedenen projektiven Eigenlösungen durch die Basisforderung in $X_P\oplus X_P$. Die direkte Zerlegung wird wie im Auftrag vorausgesetzt, nicht anhand weiterer Dateien geprüft.

**hergeleitet (Prosa).** Setze $V=F^3\otimes F^3\otimes F^3$ und für einen Y-Summanden $x_t=a_P^{\otimes2}\otimes h_t$, $y_t=a_P^{\otimes2}\otimes g_t$, $b_t=b_0(t)$. Dann $w_t=(y_t,x_t,b_ty_t,b_tx_t)$, $\bar w_t=(y_t+b_tx_t,x_t,b_ty_t)$. Nach C42 ist unter (S) der projizierte Raum der Graph $(L^*x,x,N^*x)$ über $\mathcal K$. Folglich ist $y_t=L^*x_t+b_tx_t$ und $b_ty_t=N^*x_t$. Damit entspricht $w_t$ unter der injektiven Abbildung

\[
(x,z)\longmapsto(L^*x+z,x,N^*x,z)
\]

dem Paar $(x_t,b_tx_t)$. Die 34 Y-Summanden sind unter (S) unabhängig, folglich bilden die 34 Paare eine Basis von $\mathcal K\oplus\mathcal K$.

**hergeleitet (Prosa).** Da jedes Paar in $X_P\oplus X_P$ liegt und diese Räume eine direkte Summe bilden, hat jede Faser genau $2d_P$ Summanden; ihre Paare bilden eine lokale Basis. Für $d_P=1$ müssen die beiden $x_t$ ungleich null sein und die beiden $b_t$ verschieden sein. Für $d_P=2$ müssen die vier Paare unabhängig sein, nicht notwendig alle vier Parameterwerte verschieden. Das ist die Wirkung der Korrektur aus C42: Die Anzahl je Faser bleibt erhalten, die lokale Rangforderung ist strenger.

**hergeleitet (Prosa).** Schreibe $n_i=\#\{P:d_P=i\}$ und $p=n_1+n_2$. Dann

\[
n_1+2n_2=17,\qquad 2n_1+4n_2=34,
\qquad n_1=2p-17=17-2n_2.
\]

Die zweite Gleichung ist nur das Doppelte der ersten. Aus ihnen folgt $n_1\in\{1,3,5,7,9,11,13,15,17\}$, insbesondere nur $n_1\ge1$. Genau äquivalent sind $n_1\ge9$, $p\ge13$ und $n_2\le4$.

**übernommen (Quelle).** Fable §3 nennt in der Bemerkung über GF(2) und GF(4) ausdrücklich „mindestens 13“ verschiedene Y-Punkte; §5 nennt mindestens neun Paare. Die vorgelagerte Schranke $p\ge13$ wird dort nicht hergeleitet. Fable §7 verweist auf zusätzliche Eingänge, die von (N1)–(N6) nicht unmittelbar abgedeckt sind. Astras letzter Absatz betrifft die Lücke 18 gegen 17, nicht diese Faserzählung.

**hergeleitet (Prosa).** Die fehlende Fasergrenze ist auch nicht allein eine Konsequenz der Gestalt $X_P\subseteq a_P^{\otimes2}\otimes(a_P^{[2]})^\perp$ samt lokaler Basisforderung. Konkrete Gegenprobe über GF(32): Wähle die neun affinen Punkte $(u,v)$ gleich $(26,4),(7,14),(11,9),(24,9),(14,13),(18,17),(1,27),(14,12),(0,18)$. Setze $a_P=(1,u,v)$ und für die ersten acht Punkte $X_P$ gleich dem ganzen zweidimensionalen Raum, mit Basis $a_P^{\otimes2}\otimes(u^2,1,0)$ und $a_P^{\otimes2}\otimes(v^2,0,1)$; beim letzten Punkt verwende nur den ersten Vektor. Die unten dokumentierte Rechnung ergibt Rang 17 der 17 Vektoren. Also gilt die verlangte direkte Zerlegung mit $(n_1,n_2)=(1,8)$.

**hergeleitet (Prosa).** Wähle für den ersten Basisvektor jeder Faser die zwei Werte $b=0,1$, für den zweiten, falls vorhanden, $b=2,3$ (Feldelemente in binärer Kodierung, nicht ganze Zahlen im Primkörper). Auf jedem Basisvektor $x$ mit Werten $r,s$ definiere $L^*x=(r+s)x$, $N^*x=rsx$; setze $y=(L^*+bI)x$. Das erfüllt die lokalen Eigenprobleme, und die 34 Paare haben Rang 34 (Kontrollrechnung unten). Diese Y-Daten erfüllen die lokale (N6)-Gestalt, die korrigierte Basisforderung und die Graphbedingungen auf Y. Die Ω-Kopplung ist ausdrücklich nicht enthalten. Damit sind die neun nicht aus den genannten Zähl- und lokalen Basisbedingungen allein erzwingbar.

**offen.** Ob $p\ge13$ aus den vollständigen Ω-Gleichungen oder einem früheren, in der Leseliste nicht enthaltenen Resultat folgt, bleibt hier offen. Falls diese Schranke gesichert ist, bleibt die Neun nach C42 richtig. Ohne sie ist die Neun in den zugelassenen Quellen eine zusätzliche, nicht abgesicherte Eingabe. Nebenbefund: Auch die Behauptung über GF(4) lässt sich nicht allein mit 13 verschiedenen Punkten begründen, da die affine Ebene über GF(4) 16 Punkte besitzt.

## 2. Gleichwertigkeit und Informationsverlust

**hergeleitet (Prosa).** Für $\omega\in\Omega$ schreibe $a=a_\omega$, $b=b_\omega$, $n=a\times b$, $h=\lambda n^{[2]}$, $\lambda\ne0$. Definiere $A_\omega=a^{\otimes2}\otimes h$, $B_\omega=(a\otimes b+b\otimes a)\otimes h$, $C_\omega=b^{\otimes2}\otimes h$. Aus der Graphform von (S) folgen $B_\omega=L^*A_\omega$ und $C_\omega=N^*A_\omega$. Für homogene Koordinaten $e=[u:v]\in\mathbb P^1$ ergibt sich

\[
A_\omega(e)=(ua+vb)^{\otimes2}\otimes h
=(u^2I+uvL^*+v^2N^*)A_\omega.\tag{2.1}
\]

Dabei ist $M_e(s)_\omega=\langle s,A_\omega(e)\rangle$ für $s\in\mathcal K^*$. Der Faktor $\lambda$ lässt sich durch nichtverschwindende Zeilenskalierung entfernen.

**hergeleitet (Prosa).** Sei $P$ eine eindimensionale Faser mit den zwei verschiedenen Werten $r,s$ von $b_t$. Auf ihr wirken $L^*,N^*$ als Skalare $r+s,rs$: Das monische quadratische Eigenpolynom hat die beiden verschiedenen Nullstellen $r,s$. Wähle $\sigma_P\ne0$ in $\mathcal K^*$, das auf allen $X_Q$ für $Q\ne P$ verschwindet. Da alle Blöcke invariant sind, ist $\sigma_P$ ein gemeinsamer Eigenvektor der dualen Operatoren. Daher gilt komponentenweise

\[
M_{[u:v]}(\sigma_P)=(u+rv)(u+sv)\,M_{[1:0]}(\sigma_P).\tag{2.2}
\]

Die Kernpunkte der beiden Y-Alpha-Abbildungen sind $k=[r:1]$, $k'=[s:1]$. Also $k\ne k'$ und $0\ne\sigma_P\in\ker M_k\cap\ker M_{k'}$. Die verschiedenen $\sigma_P$ sind linear unabhängig: Eine Relation lässt sich jeweils an einem nichtverschwindenden Vektor aus genau einem $X_P$ auswerten. Dagegen sind die Paare verschiedener Fasern nicht notwendig verschieden oder disjunkt; verschiedene Fasern können dieselben beiden Parameterwerte haben. Eine Schnittzahl, die nur verschiedene Punkte des Entartungsorts zählt, müsste diese Mehrfachbelegung eigens berücksichtigen.

**hergeleitet (Prosa).** Unter Kubikenrang 10 ist die gesamte Koeffizientenauswertung $s\mapsto(\langle s,A_\omega\rangle,\langle s,B_\omega\rangle,\langle s,C_\omega\rangle)_\omega$ injektiv. Dazu zerlege $\mathcal K$ in den gemischten symmetrischen Teil $O$ (Dimension 9) und den Diagonalteil $D_0$ (spurfrei, Dimension 8). Die $B_\omega$ spannen $O$, denn in den drei Kreuzproduktkoordinaten ist ihre Matrix die Auswertung der neun Kubiken $n_i n_j^2$, bis auf die Faktoren $\lambda$. Diese neun Monome sind Teil der zehn unabhängigen Kubiken. Für den Diagonalteil genügt es, einen auf allen Diagonalprojektionen von $A_\omega,C_\omega$ verschwindenden Funktionalrepräsentanten zu betrachten. Er ist eine Matrix $T$ modulo Skalare, mit $a^{[2]}\cdot Tn^{[2]}=b^{[2]}\cdot Tn^{[2]}=0$. Da $a^{[2]},b^{[2]}$ die Ebene $(n^{[2]})^\perp$ aufspannen, ist jedes $n_\omega^{[2]}$ ein Eigenvektor von $T$. Die Komponenten von $z\wedge Tz$ sind Quadriken in $z$ und verschwinden an allen $n_\omega^{[2]}$. Der Kubikenrang impliziert vollen Quadrikenrang an $n_\omega$ (eine verschwindende Quadrik mit einer beliebigen nichtnull linearen Form multiplizieren); derselbe Rang gilt an $n_\omega^{[2]}$ durch Quadrieren der Minoren. Also sind die Quadriken $z\wedge Tz$ identisch null. Auswertung an den Basisvektoren und deren paarweisen Summen zeigt $T$ skalar. Folglich spannen die Diagonalprojektionen den ganzen Diagonalteil. Zusammen mit $O$ folgt die Injektivität, auch ohne perfekten Körper.

**hergeleitet (Prosa).** Insbesondere ist für jeden von null verschiedenen Schnittzeugen zu zwei verschiedenen Punkten der gesamte Vektor der zehn quadratischen Auswertungen nicht identisch null. Er hat die Gestalt $q(u,v)c$ mit einem nichtverschwindenden konstanten $c\in F^{10}$ und einer quadratischen Form $q$ mit genau diesen zwei projektiven Nullstellen. Anders gesagt: Im 17-dimensionalen Bild der gesamten Koeffizientenauswertung in $F^{10}\otimes H^0(\mathbb P^1,\mathcal O(2))$ sucht man nichtverschwindende Tensoren vom Rang eins mit quadratischem Faktor ohne Doppelnullstelle.

**hergeleitet (Prosa).** Das Schnittkriterium ist nur eine notwendige Teilbedingung. Es vergisst (i) die Unabhängigkeit der Schnittzeugen und ihre duale Zuordnung zu den einzelnen Y-Fasern, (ii) die Bedingungen an die zweidimensionalen Blöcke, (iii) die konkrete Form der primalen Räume $X_P$ und die vollständige Basis in $\mathcal K\oplus\mathcal K$, (iv) die Existenz einheitlicher Operatoren mit sämtlichen Ω-Gleichungen (2.1). Selbst die Existenz vieler unabhängiger Rang-eins-Tensoren würde diese restlichen Forderungen nicht automatisch rekonstruieren. Ein striktes Gegenbeispiel zur Gleichwertigkeit der bloßen Paarbedingung auch als Existenzbedingung auf Ω-Daten folgt in §4.3.

## 3. Entartungsort und Schnittzahl

**hergeleitet (Prosa).** Schreibe $W=H^0(\mathbb P^2,E(2))=\mathcal K^*$. Aus der Frobenius-gezogenen Euler-Sequenz folgt

\[
0\longrightarrow\mathcal O\xrightarrow{(X_0^2,X_1^2,X_2^2)}\mathcal O(2)^3\longrightarrow E(2)\longrightarrow0.
\]

Damit ist $W$ der Raum der Tripel quadratischer Formen modulo der von $(X_0^2,X_1^2,X_2^2)$ erzeugten konstanten Relation, Dimension $18-1=17$. Die Auswertung eines Repräsentanten $Q$ an der parametrisierten Geraden ist $n_\omega^{[2]}\cdot Q(ua_\omega+vb_\omega)$ (mit Faktor $\lambda_\omega$). Sie ist wohldefiniert modulo der Relation, weil $n_\omega\cdot(ua_\omega+vb_\omega)=0$. Diese Auswertungen ergeben die Bündelabbildung auf $\mathbb P^1$

\[
\mathscr M:W\otimes\mathcal O\longrightarrow\mathcal O(2)^{\oplus10}.
\]

**hergeleitet (Prosa).** Auf $B=\mathbb P^1\times\mathbb P^1$, mit Projektionen $p_1,p_2$, ist die gesuchte Abbildung

\[
\Phi:W\otimes\mathcal O_B\longrightarrow
\mathcal O_B(2,0)^{\oplus10}\oplus\mathcal O_B(0,2)^{\oplus10},\quad
\Phi_{(k,k')}=(M_k,M_{k'}).
\]

Der gesuchte Ort ist der Rangort $D=\{\mathrm{rk}\Phi\le16\}$, durch die 17er-Minoren definiert. Bei vollem Einzelrang 10 sind die Einzelkerne siebendimensional; die Zahl $7+7-17=-3$ ist eine Überbestimmtheitszahl, keine tatsächliche Vektorraumschnittdimension. Der erwartete Kodimensionswert des Rangorts ist $(17-16)(20-16)=4$, also größer als $\dim B=2$.

**hergeleitet (Prosa).** Mit $H_1,H_2$ als den beiden Hyper­ebenenklassen, $H_1^2=H_2^2=0$, ist die Chernklasse des virtuellen Ziel-minus-Quelle-Bündels

\[
c=(1+2H_1)^{10}(1+2H_2)^{10}
=1+20(H_1+H_2)+400H_1H_2.
\]

Die formale Porteous-Klasse wäre $c_4=0\in A^4(B)=0$. Es handelt sich um ganzzahlige Chowklassen; die Koeffizienten werden nicht modulo der Körpercharakteristik genommen. Die Formel für die tatsächliche Fundamentalklasse ist nicht anwendbar, da die erwartete Kodimension nicht erfüllt ist: Die gesamte Diagonale $k=k'$ liegt stets in $D$, da dort der Rang höchstens 10 ist. Null als virtuelle Klasse bedeutet hier weder Grad null eines tatsächlichen null­dimensionalen Orts noch Leere.

### 3.1 Abtrennung der Diagonale durch die Sekantenabbildung

**hergeleitet (Prosa).** Statt die Diagonale aus den Minoren rein formal herauszudividieren, parametrisiere effektive Divisoren vom Grad zwei auf $\mathbb P^1$. Ihr Raum ist $T=\mathrm{Sym}^2(\mathbb P^1)\simeq\mathbb P^2$ der binären quadratischen Formen $[q]$. Schreibe $U=H^0(\mathbb P^1,\mathcal O(2))$. Die universelle Auswertung an einem Grad-zwei-Divisor besitzt das Rang-zwei-Quotientenbündel

\[
0\longrightarrow\mathcal O_T(-1)\longrightarrow U\otimes\mathcal O_T\longrightarrow\mathscr Q\longrightarrow0.
\]

Denn eine quadratische Form verschwindet auf dem ganzen Divisor genau dann, wenn sie ein Vielfaches seiner Gleichung $q$ ist. Der Quotient erfasst bei einem Doppeltpunkt Wert und erste Jet-Bedingung statt zweier identischer Werte. Das gilt auch in Charakteristik 2.

**hergeleitet (Prosa).** Die gesamte Koeffizientenauswertung induziert $\Psi:W\otimes\mathcal O_T\to\mathscr Q^{\oplus10}$. Der Sekantenentartungsort $D_{\mathrm{sec}}=\{\mathrm{rk}\Psi\le16\}$ entspricht außerhalb der Doppelpunkte exakt den ungeordneten Paaren mit nichttrivialem gemeinsamen Kern. Für $H=c_1(\mathcal O_T(1))$ gilt

\[
c(\mathscr Q^{\oplus10})=(1-H)^{-10}=1+10H+55H^2,
\qquad c_4=0\in A^4(T)=0.
\]

Auch nach dieser sauberen Ersetzung der Diagonale bleibt die erwartete Kodimension 4 auf einer Fläche. Es gibt keine Porteous-Zahl, welche die Anzahl der isolierten Paare in Speziallage beschränkt. Unter der Abbildung $B\to T$ zieht $H$ auf $H_1+H_2$ zurück; auch dort ergibt sich nur die virtuelle Nullklasse. Dies behauptet keine Gleichheit des gesamten ursprünglichen Diagonalanteils mit dem Sekantenort über der Diagonale.

**hergeleitet (Prosa).** Alternativ ist der Sekantenort der Rangort der Abbildung $F^{10}\otimes\mathcal O_T(-1)\to (F^{10}\otimes U)/\operatorname{im}(W)$, deren Rang kleiner als 10 werden muss. Die Zielrangzahl ist wegen der Injektivität aus §2 gleich 13. Wieder ist die erwartete Kodimension $(10-9)(13-9)=4$. Diese Darstellung benötigt nur die Koeffizientenmatrix der zehn Geraden und ist für einen Rechner direkt zugänglich.

**offen.** Eine tatsächliche Klasse bzw. ein tatsächlicher Grad des residualen Orts ist ohne weitere Lageannahmen nicht festgelegt. §4 liefert zwei konkrete Datenlagen mit unterschiedlichen Dimensionen des Orts außerhalb der Diagonale. Es wird keine generische Leerheit vorausgesetzt und kein generischer Transversalitätsschluss als Ausschluss benutzt.

## 4. Entscheidung und konkrete Speziallage

### 4.1 Zehn Geraden mit sechzehn disjunkten Paaren und Einzelrang 10

**hergeleitet (Prosa).** Arbeite über $F=\mathrm{GF}(2)[\xi]/(\xi^5+\xi^2+1)$. Die Zahlen 0 bis 31 bezeichnen die binären Koeffizienten eines Polynoms in $\xi$. Das Polynom ist irreduzibel: Es hat keine Nullstelle in GF(2), und sein Rest modulo der einzigen irreduziblen quadratischen Form $X^2+X+1$ ist 1. Eine reduzible Form vom Grad fünf hat einen Faktor vom Grad höchstens zwei.

**hergeleitet (Prosa).** Wähle $n_\omega=(u_\omega,v_\omega,1)$ wie in der folgenden Tabelle und $\delta_\omega=0$ in den ersten fünf, $\delta_\omega=1$ in den übrigen fünf Zeilen. Definiere $L_\omega:n_\omega\cdot X=0$, $a_\omega=(1,\delta_\omega,u_\omega+\delta_\omega v_\omega)$, $b_\omega=(0,1,v_\omega)$, $h_\omega=n_\omega^{[2]}$. Dann ist $a_\omega\times b_\omega=n_\omega$, $a_{\omega,0}=1$, und (N6) auf Ω ist exakt erfüllt.

| $\omega$ | $u_\omega$ | $v_\omega$ | $\delta_\omega$ |
|---:|---:|---:|---:|
| 1 | 1 | 29 | 0 |
| 2 | 5 | 31 | 0 |
| 3 | 13 | 31 | 0 |
| 4 | 14 | 28 | 0 |
| 5 | 1 | 22 | 0 |
| 6 | 12 | 23 | 1 |
| 7 | 26 | 27 | 1 |
| 8 | 14 | 3 | 1 |
| 9 | 28 | 23 | 1 |
| 10 | 17 | 25 | 1 |

**hergeleitet (Prosa).** In der affinen Parameterkoordinate $z$ mit $e=[1:z]$ gilt

\[
a_\omega+zb_\omega=(1,z+\delta_\omega,u_\omega+(z+\delta_\omega)v_\omega).
\]

Die fünf Punkte der ersten Gruppe liegen auf $\ell_z:X_1+zX_0=0$, die der zweiten auf $\ell_{z+1}$. Beim Parameter $z+1$ vertauschen die Gruppen ihre beiden Trägergeraden. Daher verschwindet für jeden konstanten Vektor $c\in F^3$ das Tripel quadratischer Formen

\[
Q_{z,c}(X)=(X_1+zX_0)(X_1+(z+1)X_0)c\tag{4.1}
\]

an allen zehn Punkten zu beiden Parametern. Für $c\ne0$ ist seine Klasse in $W$ ungleich null: In keiner Komponente enthält die Form einen Term $X_2^2$; sie kann deshalb kein nichtnull konstantes Vielfaches der gesamten Euler-Relation sein. Somit liefert (4.1) einen dreidimensionalen Unterraum des gemeinsamen Kerns für jedes $z$, sogar über dem algebraischen Abschluss. Die Paare bilden mindestens die ganze Kurve $z'=z+1$ (Abschluss vom Typ $(1,1)$ in $B$); die zehn Geraden haben dabei nicht etwa gemeinsamen Schnittpunkt. Die Speziallage betrifft auch ihre Parametrisierungen, nicht bloß die unparametrisierten Geraden.

**hergeleitet (Prosa).** Die exakte Kontrollrechnung unten ergibt Kubikenrang 10; für alle 32 affinen $z$ ist $\mathrm{rk}M_z=10$, für alle 16 disjunkten Paare $\{z,z+1\}$ ist der gestapelte Rang 14 und somit die gemeinsame Kerndimension genau 3. Am Punkt $\infty$ ist der Einzelrang 8, wie auch aus der gemeinsamen Trägergeraden $X_0=0$ zu erwarten ist. Die Konstruktion erfüllt also die Einzelrang-10-Annahme an sämtlichen 32 für die 16 Paare verwendeten Punkten; sie behauptet nicht Einzelrang 10 an jedem projektiven Parameter. Außerdem hat das Paar $(0,2)$ Rang 17, weshalb der Entartungsort echt in der Fläche liegt.

**hergeleitet (Prosa).** Die Kubikenbedingung schließt diese Speziallage also nicht aus. Insbesondere kann aus den (N6)-Ω-Bedingungen, selbst zusammen mit Einzelrang 10 an den betrachteten Parametern, keine Schranke „weniger als neun verschiedene/disjunkte Paare“ folgen.

### 4.2 Grenze der Gegenprobe: Unabhängigkeit der Schnittzeugen

**hergeleitet (Prosa).** Die 16 Paare sind nicht gleichbedeutend mit neun unabhängigen eindimensionalen dualen Fasern. Über GF(32) sind nach der vollständigen Paarrechnung unten die einzigen verschiedenen Paare mit gemeinsamem Kern genau diese 16; keines der 32 Paare mit $\infty$ hat einen gemeinsamen Kern. Ihre Kerne werden wegen Rang 14 vollständig von (4.1) erzeugt. Nun ist

\[
(X_1+zX_0)(X_1+(z+1)X_0)=X_1^2+X_0X_1+(z^2+z)X_0^2.
\]

Alle diese Kerne zusammen spannen daher höchstens sechs Dimensionen (zwei quadratische Formen mal drei konstante Vektoren), tatsächlich genau sechs, da $z^2+z$ mindestens zwei Werte annimmt und die Quotientierung durch die Euler-Relation hier injektiv ist. Über GF(32) kann diese Speziallage also keine neun unabhängigen Schnittzeugen liefern. Die endliche Rechnung ist keine Klassifikation aller Paare über dem algebraischen Abschluss. Der Abschnitt widerlegt ausschließlich den Ausschluss anhand der nackten Paarzahl, nicht einen Ausschluss unter der vollen unabhängigen Faserforderung.

### 4.3 Noch einfachere Speziallage: Paarbedingung strikt schwächer als (S)

**hergeleitet (Prosa).** Verwende dieselben zehn Normalen, setze jedoch alle $\delta_\omega=0$. Dann haben die zehn Normalen unverändert Kubikenrang 10. Für jedes Parameterpaar liegen die beiden Punktsysteme auf zwei Geraden des gleichen Büschels. Der Abschnitt $Q=\ell_z\ell_{z'}c$ liefert für jedes Paar einen gemeinsamen Kern. Also ist $D$ in dieser Variante als Punktmenge die ganze Fläche, anders als in §4.1. Die Einzelränge sind hier allerdings höchstens 8 (und für $z=0$ laut Kontrolle genau 8). Die Rangschranke folgt auch daraus, dass auf $\ell_z$ der Abschnitt der Rang-zwei-Garbe $E(2)$ in $\mathcal O(2)\oplus\mathcal O(4)$ liegt, mit $3+5=8$ Abschnitten: Aus der Euler-Sequenz auf der Geraden ergeben sich $E|_{\ell_z}\simeq\mathcal O\oplus\mathcal O(2)$. Die Auswertungen faktorisieren durch diesen Restriktionsraum.

**hergeleitet (Prosa).** Für diese Ω-Daten ist eine Erweiterung zu (S) in der verlangten Graphform unmöglich: Die $A_\omega$ haben Rang höchstens 8, die $B_\omega$ dagegen wegen des vollen Kubikenrangs Rang genau 9, wie in §2 hergeleitet. Es kann kein linearer Operator $L^*$ mit $L^*A_\omega=B_\omega$ existieren. Diese Variante zeigt damit auch auf der Ebene der Existenz einer Erweiterung, dass das bloße gemeinsame-Kerne-Kriterium unter den (N6)-Ω-Bedingungen keine Gleichwertigkeit zu (S) ist. Die Variante §4.1 ist die stärkere Gegenprobe bezüglich voller Einzelränge an den gezählten Paaren.

### 4.4 Reproduzierbare Kontrolle

**hergeleitet (Prosa).** Das folgende Python-Skript verwendet ausschließlich exakte Körperarithmetik in GF(32). Die Zeilen für $M_z$ bestehen aus den 18 Koeffizienten $a_i a_j h_k$ mit $i\le j$; dies sind die Funktionale auf den 18 Koeffizienten eines Tripels quadratischer Formen. Weil jede Zeile die Euler-Relation annulliert, entspricht ihr Rang genau dem Rang auf $W$ der Dimension 17. Die neun Y-Punkte werden mit derselben Tensor-Kodierung geprüft. Kubiken werden als alle zehn Monome des Grades drei ausgewertet. Das Skript wurde tatsächlich ausgeführt, die vollständige Ausgabe folgt.

```python
# GF(32) = GF(2)[X]/(X^5+X^2+1); binary coefficients 0,...,31.
from collections import Counter
P=0b100101

def mul(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&32: a^=P
    return z

def power(a,k):
    z=1
    for _ in range(k): z=mul(z,a)
    return z

def rank(A):
    A=[list(row) for row in A]; r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None: continue
        A[r],A[k]=A[k],A[r]
        inv=power(A[r][j],30)
        A[r]=[mul(v,inv) for v in A[r]]
        for k in range(r+1,len(A)):
            c=A[k][j]
            if c: A[k]=[x^mul(c,y) for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A): break
    return r

def tensor(a,h):
    return [mul(mul(a[j],a[k]),h0)
            for j in range(3) for k in range(j,3) for h0 in h]

# Counting counterexample: eight 2D fibers + one 1D fiber.
pts=[(26,4),(7,14),(11,9),(24,9),(14,13),(18,17),(1,27),(14,12),(0,18)]
basis=[]; pairs=[]
for i,(u,v) in enumerate(pts):
    a=(1,u,v)
    hs=[(power(u,2),1,0),(power(v,2),0,1)]
    if i==8: hs=hs[:1]
    for j,h in enumerate(hs):
        x=tensor(a,h); basis.append(x)
        for b in (2*j,2*j+1):
            pairs.append(x+[mul(b,c) for c in x])
print('Counting example: rank X basis, rank Y pairs:',rank(basis),rank(pairs))

# Omega example: ten normals; first five delta=0, last five delta=1.
ns=[(1,29),(5,31),(13,31),(14,28),(1,22),(12,23),(26,27),(14,3),(28,23),(17,25)]
mon=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
C=[[mul(power(u,i),power(v,j)) for i,j,k in mon] for u,v in ns]

def mat(e,split=True):
    rows=[]
    for i,(u,v) in enumerate(ns):
        h=(power(u,2),power(v,2),1)
        if e is None: a=(0,1,v)
        else:
            z=e^(i//5 if split else 0)
            a=(1,z,u^mul(z,v))
        rows.append(tensor(a,h))
    return rows

print('Cubic rank:',rank(C))
print('Individual ranks, e=0,...,31:',[rank(mat(e)) for e in range(32)])
print('Rank at infinity:',rank(mat(None)))
print('e, e+1, stacked rank, common kernel dimension:')
for e in range(0,32,2):
    r=rank(mat(e)+mat(e^1)); print(e,e^1,r,17-r)
print('Rank for pair (0,2):',rank(mat(0)+mat(2)))
hist=Counter(rank(mat(e)+mat(f)) for e in range(32) for f in range(e+1,32))
print('Histogram finite unordered distinct pairs:',sorted(hist.items()))
print('Histogram pairs with infinity:',sorted(Counter(rank(mat(e)+mat(None)) for e in range(32)).items()))
print('All-pencil variant: rank M_0:',rank(mat(0,False)))
```

**hergeleitet (Prosa).** Vollständige Rohausgabe:

```text
Counting example: rank X basis, rank Y pairs: 17 34
Cubic rank: 10
Individual ranks, e=0,...,31: [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
Rank at infinity: 8
e, e+1, stacked rank, common kernel dimension:
0 1 14 3
2 3 14 3
4 5 14 3
6 7 14 3
8 9 14 3
10 11 14 3
12 13 14 3
14 15 14 3
16 17 14 3
18 19 14 3
20 21 14 3
22 23 14 3
24 25 14 3
26 27 14 3
28 29 14 3
30 31 14 3
Rank for pair (0,2): 17
Histogram finite unordered distinct pairs: [(14, 16), (17, 480)]
Histogram pairs with infinity: [(17, 32)]
All-pencil variant: rank M_0: 8
```

## 5. Genaue offene Stelle und nächster prüfbarer Ansatz

**offen.** Ein Ausschluss von Fall A ist nicht erreicht. Zuerst ist die zusätzliche Schranke $p\ge13$ aus dem vollen gekoppelten System nachzuliefern oder zu korrigieren. Selbst wenn sie gilt, muss man nicht die Anzahl der Punkte des Rangorts, sondern mindestens neun unabhängige, mit den primalen Y-Fasern kompatible Schnittzeugen ausschließen. In der Koeffizientendarstellung von §2 ist das die Frage nach unabhängigen Rang-eins-Tensoren mit quadratischen Faktoren ohne Doppelnullstelle im 17-dimensionalen Bild, zusammen mit den Faser- und Graphbedingungen. Eine obere Schranke von acht für deren mögliche unabhängige Anzahl unter den vollständigen (S)-Bedingungen würde genügen, falls die Neun abgesichert ist. Die bloßen Chernklassen geben diese Schranke nicht. Die konkrete Lage aus §4.1 zeigt, weshalb eine bloße Zählung der Paare nicht ausreicht und warum die Unabhängigkeit als nächste zusätzliche Bedingung untersucht werden muss. Weder eine allgemeine Schranke für unabhängige Zeugen unter (N6) noch eine solche für (S) ist hier hergeleitet.

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| 1. Herkunft der Neun | **hergeleitet (Prosa):** $n_1=2p-17$, C42 erhält die Summandenzahl, verschärft aber die Basisforderung. Zählung allein erlaubt $n_1=1$; konkrete Y-Gegenprobe. | **offen:** $p\ge13$ bzw. $n_2\le4$ aus vollständigen Eingängen. |
| 2. Gleichwertigkeit | **hergeleitet (Prosa):** (S) plus direkte Faserzerlegung impliziert unabhängige duale Schnittzeugen; die bloße Paarbedingung ist strikt schwächer. | **offen:** Rekonstruktion oder Ausschluss der kompatiblen Faser- und Operatorstruktur. |
| 3. Schnittzahl | **hergeleitet (Prosa):** Rangort 17→20, erwartete Kodimension 4, virtuelle Klasse $c_4=0$; Sekantenvariante auf $\mathbb P^2$ ebenso. Tatsächlicher Ort kann Überschussdimension haben. | **offen:** Zusätzliche Einschränkung der tatsächlichen Rangorte durch das gekoppelte System. |
| 4. Entscheidung | **hergeleitet (Prosa):** 16 disjunkte Paare bei Kubikenrang 10, Einzelrang 10 an allen 32 verwendeten Punkten, gemeinsame Kerndimension 3. | **offen:** Kein Beispiel für neun unabhängige kompatible Schnittzeugen und kein Ausschluss derselben; keine Entscheidung über Fall A. |
