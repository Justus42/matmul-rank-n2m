Außerhalb der Stufen, ungeprüft, kein Status.

# astra-sechzehner-zwei · Lemma S und die Kosten konstanter Transporter

| Aussage | Belegart |
|---|---|
| Aus Länge $5m-1$ folgt $m\ge16$. | vermutet, hier nur Teilergebnisse |
| V1′, V1 und V2 mit positiver Ersparnis und Lemma S sind **widerlegt**. Ein gemeinsamer Zeuge hat $m=176,r=879,g=0$ und sogar $f(U)\le2\dim U-1$ für jedes $U\ne0$. | nachgerechnet und hergeleitet §§2–4 |
| Auf dem Fehlerträger der ersten Relation ist der Fehlerrang zwei, der Rechtsspann vierdimensional und $f=7$. Die zweite Relation hat ein von null verschiedenes binäres $N$ in jedem generischen Pfadraum. | nachgerechnet und hergeleitet §§3–4 |
| Bezeichnet $n_0$ die Dimension der farbunabhängigen Transporter, so gilt $6n_0>2m-k\Rightarrow u\ge2,\ a+g\ge3$. | hergeleitet §5 |
| Bei $k=1,g=0,h^*\le1,a\le2$ gilt unter V1 die Schranke $b\le a+h^*-1$. Insbesondere erzwingen **$a\le1,b\ge2$ schon $h^*\ge2$** bei $k=1,g=0$. | hergeleitet §6 |
| Bei $g=0,\theta\ge2,a\le1$ bleibt nur $\theta=2,u=a=1$. In den genannten Profilen mit $d=1$ kommt dieser Weg nur bei vollem $k_H=3n=m$ in C₁₂ oder 15.9 in Betracht. | hergeleitet §6 aus DIM und Kopplungspreis |

Lesestand [Auftrag](auftrag-astra-sechzehner-zwei.md) auf `main` bei `88aeb71`. Keine Ränge oder Fallanalysen für 10 bis 15 als Eingänge. Keine Fremdmodelle. Der Zeuge beantwortet die Frage nach den Zusatzannahmen aus [Opus, Teil 2](opus-gegenlesung-starre-astra.md). Er liegt weit oberhalb der gesuchten kleinsten Breite und hat $a=10$. Die positive Aussage in §6 betrifft kleinere Werte von $a$.

## 1. Notation und lineare Grundlagen

**Übernommen** aus dem [ersten Bericht](astra-sechzehner.md) und [Opus](claude/opus-vh-ersparnis-eins.md) ist die Notation. Wir arbeiten über F₂, bei generischer Farbe über $K=\mathbf F_2(s)$. Setze $A=\mathbf F_2^3, X=\mathbf F_2^m, E=A\otimes X$. Eine Stelle hat linke Spalten $p,q$ und rechte Zeilen $v^T,u^T$. Die Buchstaben $u,q$ ohne Stellenbezug bezeichnen weiter unten Dimensionen. Die Farbpunkte und rechten Werte sind

$$
(P_c,U_c)_{c=1}^3=((p,u),(q,v),(p+q,u+v)).
$$

Der Pfad $z=(P_c\otimes U_c)_c$ liegt in $E^3$. Sei $V$ der Spann der Pfade, $D_c$ sein jeweiliges Projektionsbild, $V_0=\sum D_c$, $\theta=\sum\dim D_c-\dim V$. Für $U\le X$ schreibe $V[U]=V\cap(A\otimes U)^3$, $f(U)=\dim V[U]$. Das Bild von $V$ mit Gewichten $1+s,s+s^2,s$ ist $D(s)$, der Spann der $(p+s q)\otimes(u+s v)$. Setze $g=\dim V-\dim D(s)$, $S(s)=D(s)^\perp$. Die Stellen mit unabhängigem $p,q$ bilden Ω, die übrigen Y. Die Produkte seien unabhängig und bilden ein Verfahren der Länge $r=5m-k$.

**Hergeleitet.** Auf dem Raum der vier Produktblöcke hat die Pfadabbildung als Kern genau die Blockdiagonalen $(N,N)$ mit zwei gleichen Diagonalblöcken und verschwindenden Nebendiagonalen. Alle diese Ziele liegen nach Brent im Produktspann. Daher ist $\dim V=2m-k$. Jede Pfadrelation $x$ hat als Ziel

$$
 N(x)=\sum x_i p_i\otimes v_i=\sum x_i q_i\otimes u_i,
 \qquad x_i=\langle C_i,N(x)\rangle
$$

mit den Ausgabematrizen $C_i$, wegen Eindeutigkeit der Darstellung. Insbesondere sind die Pfade jeder Teilfamilie mit festem fehlendem Farbpunkt $P_c=0$ unabhängig. Ihre Produkte können keine von null verschiedene Blockdiagonale erzeugen, da der innere linke Faktor fest ist.

**Übernommen (Definitionen).** Die Gruppenrelationen $x\in\Lambda$ tragen auf Ω und erfüllen $\sum_{i:P_c(i)=P} x_i U_c(i)=0$ für jedes $c,P$. Sie sind Pfadrelationen. Setze $b=\dim\Lambda$. Ein Transporter $G:X_K\to A_K$ erfüllt $G(u+s v)=\gamma_i(p+s q)$ stellenweise. Die Matrizen $[w]_\times G$ mit $[w]_\times y=w\times y$ spannen den Raum $\mathrm{Kos}(s)\subset S(s)$ der Kodimension $h^*$. V1′ verlangt verschwindende Gruppensummen von $x_i\gamma_i$, V1 verschwindende Paarung von $N(\Lambda)$ mit Kos, also $\tau=0$, V2 den Schnitt $N(\Lambda_K)\cap D(s)=0$, also $\lambda=0$.

## 2. Bauplan des Verfahrens

**Übernommen** sind ausschließlich die Eingabeformen des [binären 79ers](../steigung-fuenf/pappus/3x2x16-r79-gf2.json) für den Grundblock. Die Ausgaben des neuen Verfahrens werden aus den Eingabeformen vollständig neu ermittelt.

**Hergeleitet (Bauidee).** In einer direkten Summe auf getrennten rechten Koordinaten bringen elf solche Blöcke elf Produkte Ersparnis. Zwei neue Gruppenrelationen auf acht und vier Stellen bringen höchstens sieben und drei neue Pfaddimensionen. Ihre Ziele liegen bereits im alten Produktspann. Man kann daher versuchen, für jede Relation ein altes Produkt auszutauschen. Der Gewinn gegenüber dem [alten Zeugen](astra-sechzehner.md#4-schärfe-und-gegenbeispiel-nachgerechnet-und-hergeleitet) liegt in der Wahl der rechten Werte. Die erste Relation bekommt eine zusätzliche rechte Dimension. Konkret kann man die acht linken Rahmen festhalten, für die beiden rechten Werte jeder Stelle zunächst formale Basisvektoren nehmen und die Gruppensummen ausquotientieren. Dann wählt man eine vierdimensionale Projektion, auf der die alten Transporterwerte noch faktorisieren. Die Tafel X gibt eine solche Wahl explizit an, die Gleichungen dazu stehen in §3.1. Die Einbettung beider Relationen über viele Blöcke lässt sich so wählen, dass eine einzige lineare Abbildung auf zwei Kopien von $X$ auf dem gesamten Pfadraum injektiv bleibt.

**Nachgerechnet.** Der [Prüfer](astra-sechzehner-zwei/check.py) ist zugleich die genaue Konstruktionsvorschrift. Die Blöcke stehen in Dateireihenfolge, der erste in den niedrigsten 16 Bits. Entfernt werden Stelle 5 in Block 1 und Stelle 15 in Block 2, jeweils ab eins. Es folgen die acht Zeilen X und die vier Zeilen Y der Konstantentafeln im Programm. Beide Tafeln bestehen aus Ω-Stellen. Die sieben unabhängigen Vektoren $r_1,\ldots,r_7$ stehen zeilenweise in `LIFTS`. Die Zahlen für die Punkte lesen wir mit niedrigstem Bit zuerst, also $1=e_1,2=e_2,4=e_3$. Die rechten Masken zählen bei X auf $r_1,\ldots,r_4$, bei Y auf $r_5,r_6,r_7$.

**Nachgerechnet.** Alle 879 Produkte sind unabhängig. Für jedes der 528 Einheitsziele ermittelt `brent` den Koeffizientenvektor durch binäre Elimination und multipliziert ihn mit den ursprünglichen Produkten zurück. Jede Stelle wird verwendet. Es gilt

$$
 \dim V=351,\quad (\dim D_c)_c=(128,126,105),\quad
 \theta=8,\quad \dim V_0=357,\quad |\Omega|=197.
$$

**Nachgerechnet und hergeleitet.** Bei $s^2=s+1$ erreicht die Auswertung Rang 351 über F₄. Für den binären Rangtest verdoppelt der Prüfer jede Spalte $d+s e$ um ihr Vielfaches $e+s(d+e)$. Ein entsprechender voller Minor bleibt generisch ungleich null, also $g=0$.

## 3. Die beiden Relationen

### 3.1 Fehlerrang zwei

**Nachgerechnet.** Sei $x$ die Summe der acht neuen X-Stellen in der Koeffizientenbasis. Alle Gruppensummen der rechten Werte sind null. Es gilt $N(x)=3\otimes r_4$. Die drei Zeilen der Matrix $G_0$ sind als Bitmasken $100,96,36$ auf dem ersten Block gegeben, die von $G_1$ ebenso auf dem zweiten Block, sonst null. Für $G=G_0+sG_1$ prüft das Programm sämtliche Koeffizienten von $(p+s q)\times G(u+s v)=0$ an jeder Stelle. Auf den acht Zeilen gelten mit $E_i=Gv_i+\gamma_i q_i$

$$
 (\gamma_i)=(1,1,1,1,s,s,s,s),\qquad
 (E_i)=(4,5,6,7,1,1,1,1),\qquad G r_4=s e_1.
$$

**Hergeleitet.** In Farbe zwei bei Punkt 4 ist die Gewichtssumme $1+s+s=1$. Ferner gilt
$$
 \langle [e_3]_\times G,N(x)\rangle
   =(e_1+e_2)\cdot(e_3\times s e_1)=s.
$$
Damit scheitern V1′ und V1. Alle acht Fehler sind ungleich null. Die $(p_i+t q_i)\times E_i$ liegen in $e_1^\perp$ und haben schon bei $t=0$ Rang zwei (Zeilen 1 und 3). Also ist der Fehlerrang auch generisch zwei. Der Rechtsspann $U_x$ hat Dimension vier, die acht Pfade Rang sieben (nachgerechnet). Mit §4 folgt **$f(U_x)=7$**. Das trifft auch die lokale Frage für den Fehlerträger innerhalb einer Relation.

### 3.2 Eine allgemeine Quelle für V2-Verluste

**Hergeleitet.** Betrachte vier Ω-Stellen mit
$$
 p=P+iD,\quad q=Q+jD,\quad u=U+iR,\quad v=W+jR,
 \qquad i,j\in\mathbf F_2.
$$
Die Gruppen paaren sich nach $i,j,i+j$, denn auch die rechten Werte hängen jeweils nur von diesem Bit ab. Die Summe $y$ aller vier Stellen hat $N(y)=D\otimes R$. Der generische Pfad hat die Gestalt
$$
 Z(t)=(P+sQ+tD)\otimes(U+sW+tR),\qquad t=i+s j.
$$
Damit ist $s(Z(1)+Z(0))+Z(s)+Z(0)=(s+s^2)D\otimes R$. Sobald $D,R\ne0$, ist V2 verletzt. Dies ist ein binärer Kernvektor.

**Nachgerechnet.** Die vier Y-Zeilen haben genau diese Form mit $(P,Q,D)=(2,1,7)$ und $(U,W,R)=(r_5,r_6,r_7)$. Der Prüfer testet zusätzlich die Gruppengleichungen und $N(y)=7\otimes r_7$.

## 4. Ein Zertifikat für alle rechten Teilräume

**Hergeleitet.** Lies ein Pfadtripel als neun Zeilen in $X$, in Farbfolge und innerhalb einer Farbe von oben nach unten, ab eins. Verwende
$$
 T(z)=(z_1+z_2+z_9,\ z_1+z_3+z_6).
$$
Ist $T|_V$ injektiv, gilt $f(U)\le2\dim U$ simultan für alle $U$, weil $T(V[U])\subseteq U^2$. Bei Gleichheit muss das Bild ganz $U^2$ sein. Starte mit $W_0=X$ und setze
$$
 W_{i+1}=\{y:(y,0),(0,y)\in T(V[W_i])\}.
$$
Jeder Gleichheitsraum ist induktiv in jedem $W_i$ enthalten. Zum Rechnen genügt es, die beiden Komponenten sämtlicher Annullatoren von $T(V[W_i])$ zusammen aufzuspannen. Das ist genau $W_{i+1}^\perp$.

**Nachgerechnet.** `subspaces` verwendet die Masken 259 und 37. Der Rang ist 351 und die Dimensionen der $W_i$ sind
$$
 176,174,162,113,44,8,0.
$$
**Hergeleitet.** Damit gilt $f(U)\le2\dim U-1$ für alle $U\ne0$, sogar nach Körpererweiterung, da alle verwendeten linearen Bilder und Kerne mit Skalarerweiterung verträglich sind. Das Argument erfasst auch Teilräume ohne Basis aus Gruppenwerten.

## 5. Der Preis konstanter Transporter

**Hergeleitet.** Setze $L=\langle C_i:i\in\Omega\rangle$, $a=\dim L-\dim S(s)$, $W=\langle z_i:i\in Y\rangle$ und $u=\dim V-\dim W$. Die Einschränkung der Pfadrelationen auf Ω hat Kodimension $u$ in den Ω-Koeffizienten, da genau der Pfad modulo $W$ verschwinden muss. Nach §1 ist ihr Rang $\dim L$. Damit

$$
 |\Omega|=m+k+g+a+u,\qquad
 2\dim W-|Y|=a+g-u.
$$

Für jede Farbe spannen die Y-Stellen mit fehlendem Punkt dieser Farbe einen Teilraum des entsprechenden Projektionskerns auf $W$, nach §1 mit Dimension gleich ihrer Anzahl. Für die drei Projektionen $\pi_c$ folgt

$$
 |Y|\le 3\dim W-\sum_c\dim\pi_c W\le 2\dim W.
$$

Also $u\le a+g$. Bei Gleichheit ist $W$ das Produkt seiner drei Projektionen. Dieselbe erste Ungleichung mit $V$ statt $W$ liefert $\theta\le g+a+u$.

**Übernommen.** Für den Raum aller Transporter der Dimension $n$ gilt $\dim\mathrm{Kos}=3n$ nach [Lemma F](../a10-a12/opus-binaerer-schritt-m10-12.md) und DIM (Defekt $s$ des Rahmens gleich null, hier ist $s$ die Farbvariable). Insbesondere sind die drei Kreuzmultiplikationen auf einer Basis gemeinsam unabhängig. Wir benutzen im Folgenden nur diese Unabhängigkeit. Zur Zuordnung an den Rahmen kann man die generischen linken Vektoren $p+s q$ durch eine gemeinsame äußere Basiswahl und stellenweise Skalierung auf erste Koordinate eins normieren. Die drei Zeilen von $G$ liefern dann auf den entsprechend gegenskalierten rechten Werten genau $h,a_1 h,a_2 h$ des Rahmens. Die rechten Werte spannen $X_K$ nach Brent, also ist diese Zuordnung injektiv und aus der Definition von $H$ auch surjektiv. Die Kreuzmultiplikationen sind die drei alternierenden Zeilenkombinationen. Die Buchstaben $H$ und $a_i$ beziehen sich hier auf den Rahmen, unten bezeichnen wir den Koeffizientenraum separat mit $H_0$.

**Hergeleitet.** Sei $G_1,\ldots,G_{n_0}$ eine binäre Basis der konstanten Transporter, also der Lösungen von $P_c\times G_j U_c=0$ für alle drei Farben und alle Stellen. Auf Ω ist dann $G_j u=\eta_j p,\ G_j v=\eta_j q$ mit demselben Faktor, wegen der dritten Farbe. Auf Y gehen beide rechten Werte in die Richtung des einzigen nichtverschwindenden Punktes. Setze $H_0=\mathbf F_2^{n_0}$ und fasse diese Matrizen zu $F:X\to A\otimes H_0$ zusammen. Auf Ω bezeichne $\eta=(\eta_j)_j$ den stellenabhängigen Faktor.

**Schritt 1.** Die Vektoren $(p\times q)\otimes\eta$ auf Ω spannen $A\otimes H_0$. Denn ein Annullator mit Komponenten $w_j$ gäbe $Z=\sum_j[w_j]_\times G_j$ mit $\langle Z,p\otimes v\rangle=0$ auf Ω und wegen der gemeinsamen Richtung auch auf Y. Die Zielidentität aus §1 für sämtliche Pfadrelationen gibt $Z=0$, die Unabhängigkeit oben dann $w_j=0$.

**Schritt 2.** Bilde auf $V$ die Summe der drei Kanäle. Die Stelle liefert $p\otimes v+q\otimes u$. Auf dieses Bild wenden wir rechts $F$ an. Es entstehen symmetrische Matrizen mit Koeffizienten in $H_0$. Schon die Ω-Stellen erzeugen nach Schritt 1 alle symmetrischen Matrizen mit verschwindender Diagonale, denn sie geben $(p q^T+q p^T)\otimes\eta$. Der Raum hat Dimension $3n_0$. Für Y mit fehlender Farbe $c$ ist die Kanalsumme $P\otimes U_c$ mit dem gemeinsamen Punkt $P$ der beiden übrigen Farben. Wegen $F U_c=P\otimes h$ hat ihr Bild Diagonale $P\otimes h=F U_c$ (binäre Punkte).

Somit hat der Spann der $F U_c$ aus den fehlenden Y-Farben Dimension höchstens $2m-k-3n_0$. Bei **$6n_0>2m-k$** existiert eine von null verschiedene Linearform auf $A\otimes H_0$, die alle diese Werte tötet. Schreibe sie als $P\otimes h\mapsto P\cdot B h$ mit $B:H_0\to A$ und nenne ihre Verkettung mit $F$ nun $\xi:X\to\mathbf F_2$.

**Schritt 3.** Wenden wir rechts $\xi$ auf die Kanalsumme an, verschwindet ganz $W$. Auf Ω erhalten wir

$$
 p(q\cdot B\eta)+q(p\cdot B\eta)=(p\times q)\times B\eta .
$$

Nach Schritt 1 spannen diese Bilder den Raum aller Linearkombinationen von $z\times B h$ mit beliebigem $z,h$. Er hat Dimension mindestens zwei, da $B\ne0$. Das zeigt zugleich $\xi\ne0$ und $u\ge2$.

Wäre $a+g\le2$, so wäre $u=a+g=2$ und $W$ ein Produkt. Dann verschwindet unter $\xi$ jeder seiner Kanäle einzeln, denn die Kanalsumme verschwindet auch auf den einzelnen Komponenten in $W$. Der projizierte Pfadraum hätte Dimension höchstens zwei. Andererseits projiziert $\xi\ne0$ das Verfahren auf Breite eins. Die projizierten Produkte spannen die drei Zielrichtungen und haben somit Spann-Dimension höchstens $3+2=5$. Das ist unmöglich, weil die sechs linken Eingabekoordinaten der Matrix-Vektor-Multiplikation alle benötigt werden (die Abbildung von der linken Matrix auf die lineare Abbildung des rechten Vektors ist injektiv). Damit

$$
 \boxed{6n_0>2m-k\quad\Longrightarrow\quad u\ge2,\qquad a+g\ge3.}
$$

Der Schritt verwendet keine Breiteninduktion und keinen Rangwert jenseits der elementaren Matrix-Vektor-Schranke.

## 6. Folgerung für die Gruppenpaarung

**Übernommen** aus [dem ersten Bericht §§1–3](astra-sechzehner.md), [gegengelesen in Teil 1B](opus-gegenlesung-starre-astra.md), sind $S(s)\subseteq L_K$ und V1′ samt V1 für $a\le1$ (über $\Delta\le a$). Die dortige Injektivität von $\Lambda\to L^*$ über $N$ folgt auch sofort aus §1, da die Koeffizienten außerhalb Ω null sind.

**Hergeleitet.** Unter V1 liegt Kos im Annullator von $N(\Lambda)$ innerhalb von $L_K$. Also

$$
 b\le a+h^*.
$$

Bei Gleichheit ist **Kos selbst über F₂ definiert**, weil er der ganze binäre Annullator nach Skalarerweiterung ist. Jede binäre Matrix darin liegt in $S(s)$ und annulliert durch Koeffizientenvergleich alle drei Kanäle jeder Stelle. Das gilt dann auch für die $K$-Linearkombinationen, insbesondere für alle $[w]_\times G$. Also erfüllt jeder Transporter sämtliche konstanten Gleichungen $P_c\times G U_c=0$. Das lineare System ist binär, folglich $n_0=n$.

Bei $k=1,g=0,h^*\le1$ ist $3n=m+1-h^*\ge m$, somit $6n>2m-1$. Gleichheit in der Schranke für $b$ erfordert nach §5 also $a\ge3$. Für $a\le2$ und V1 folgt daher

$$
 \boxed{b\le a+h^*-1.}
$$

Für $a\le1$ ist V1 verfügbar. Dann gilt in den Fällen $h^*\le1$ sogar $b\le h^*$. Der zuvor offene Fall $a=\Delta=1,b=2,h^*=1$ aus [V-AS](../../versuche/V-AS-astra-sechzehner.md) entfällt damit bei $k=1,g=0$. Auch $h^*=0,b\ge1$ entfällt bei $a\le1$. Wir brauchen dafür keine Konstanz der einzelnen Kernvektoren der Paarung.

**Übernommen und hergeleitet (Einordnung der Basisfrage).** Im [Rahmen des Kopplungspreises](../char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md) ist $u$ die Dimension des auf Ω getragenen Teils von $K'=\ker\Gamma$. Das ist derselbe Wert, da $\dim L=|\Omega|-u$. Für den dortigen Raum $C=K'P_1$ sind $q$ die Kodimension von $C\cap K^\Omega$ in $K^\Omega$ und $d_\Omega=\dim(C\cap K^\Omega)-u-(m+k+g)$. Einsetzen ergibt $a=d_\Omega+q$. Nach (K+) gilt bei $g=0$ und $\rho_H=3n-k_H>0$ strikt $\rho_H<a$. Also erzwingt $a\le1$ schon $k_H=3n\le m$.

Bei $g=0,\theta\ge2,a\le1$ erzwingt §5 außerdem $\theta=2,u=a=1$. Für $d=1$ bleiben als notwendige Tupel $(u,d_\Omega,q)$ nur $(1,1,0)$ und $(1,0,1)$. In den [Profilbezeichnungen des Auftrags](claude/opus-vh-ersparnis-eins.md#0-schreibweise-und-eingänge) haben E₁₁ und 14.7 jeweils $3n=m+1$, also lässt **keine** solche Basis dort $a\le1$ zu. Bei C₁₂ und 15.9 ist $3n=m$, dort braucht es $k_H=m$ und zusätzlich $b\le1$. Dies sind notwendige Bedingungen. Die Existenz einer solchen Basis ist damit offen. Aus den Profilen selbst wird kein Ausschluss übernommen.

**Hergeleitet (Grenze).** Der Zeuge hat $u=10,a=10$ nach §5 und den Rängen des Prüfers. Er schließt einen allgemeinen Schluss aus der strengen Teilraumschranke auf V1 oder V2 aus. Er ist auch kein Minimalverfahren, denn die elf getrennten Blöcke reichen bereits mit 869 Produkten. Für $m<16$ schließt die übernommene Schranke $9r\ge44m$ bereits jede Verkürzung von $5m-1$ aus. Es fehlt insbesondere eine Schranke gegen $b\le1$ bei kleinem $a$ und gegen die beweglichen Koszul-Räume bei größerem $a$. Auch die Fälle mit $h^*\ge2$ sind für das Breitenziel zu behandeln. Siehe [Versuchseintrag](../../versuche/V-ASZ-astra-sechzehner-zwei.md).

## 7. Nachrechnung und Lean

**Nachgerechnet.** Vom Repo aus genügt

    sh erkundung/moonshots/astra-sechzehner-zwei/run.sh

Python ab 3.10, nur Standardbibliothek, ein Prozess, hier unter einer Sekunde. Eine Gegenprobe streicht die erste Stelle aus der Relation, die andere verdoppelt die erste Zeile der Kontraktion anstelle der zweiten. Der Prüfer fordert beide Zurückweisungen und vergleicht seine Ausgabe vor der Ausgabe auf stdout byteweise mit [reference.txt](astra-sechzehner-zwei/reference.txt). Er benutzt dafür keine abschaltbaren Python-Assertions.

**Vermutet (Lean).** Die Viererrelation, die Dimensionszählung für $W$ und die Induktion über die Gleichheitsräume sollten mit Matrixrechnung und Rang-Nullität kurz sein. Mehr Arbeit erfordern der Übergang vom binären Annullator zu allen generischen Transportern und die Anbindung der Diagonalabbildung an den bewegten Rahmen. Für das große Beispiel wären kleine nachprüfbare Eliminationszertifikate zweckmäßig, insbesondere für die 528 Ziele und die sukzessiven Annullatoren.
