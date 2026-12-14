Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,5⟩: Ausschluss der fünf Sternprofile mit zweidimensionalem gemeinsamem Kern

**[hergeleitet] Ergebnis.** Für eine hypothetische Zerlegung von $\langle4,2,5\rangle$ der Länge 31 sind die fünf Profile 5-1, 5-2, 5-3, 5-4a und 5-5 unmöglich, und zwar über jedem Körper, einschließlich Charakteristik 2. Der Beweis ist für alle fünf Profile derselbe. Er benutzt nach Feststellung des gemeinsamen zweidimensionalen Kerns weder $l$ noch $h$ noch eine Gleichheit im Sternbudget. Die Abbruchregel greift nicht. Die drei ausdrücklich ausgenommenen Profile 5-4b, 5-6b und 5-7 werden nicht bearbeitet. Eine Ranguntergrenze von 32 insgesamt wird hier nicht behauptet.

## 1. Lesestand und genaue Eingänge

**[übernommen]** Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Lesestand [`6281e97c39cbc4664ff6947604cc98e2c0007408`](https://github.com/Justus42/matmul-rank-n2m/commit/6281e97c39cbc4664ff6947604cc98e2c0007408), gelesen am 14.12.2026. Maßgeblich sind:

- [`erkundung/chatgpt-425-sternprofile.md`](https://github.com/Justus42/matmul-rank-n2m/blob/6281e97c39cbc4664ff6947604cc98e2c0007408/erkundung/chatgpt-425-sternprofile.md), §§2–3 und 6 (Profildefinitionen und die fünf Zweikernprofile).
- [`erkundung/n2n/chatgpt-rechteck-dreierkette.md`](https://github.com/Justus42/matmul-rank-n2m/blob/6281e97c39cbc4664ff6947604cc98e2c0007408/erkundung/n2n/chatgpt-rechteck-dreierkette.md), §§1.1–3.4 (generische Normalisierung, (S_y), (R), Kettenlemma und Schluss (14)).

**[übernommen]** Yangs Satz 2 (arXiv:2609.14393v3, wie in den beiden Repo-Dateien zitiert) liefert die Untergrenze 31. Für die fünf gefragten Profile wird dessen Beweis nicht erneut benötigt. Insbesondere wird keine erneute externe Literaturprüfung vorgenommen.

**[hergeleitet]** Die eigentliche Aussage, die nachstehend bewiesen wird, ist stärker als die bloße Fallliste: In der generischen Normalform eines echten Verfahrens für $\langle4,2,5\rangle$ kann der gemeinsame Kern $D$ nicht Dimension mindestens zwei haben. Die Länge 31 ist für diesen bedingten Widerspruch nicht wesentlich. Sie legt nur den Kontext der fünf Profile fest.

## 2. Schritt 1: Kontrolle der Voraussetzungen

### 2.1 Echte Brent-Identität und starke Normalisierung

**[hergeleitet]** Angenommen, über einem beliebigen Körper $K$ existiert die hypothetische Zerlegung

$$
AB=\sum_{t=1}^{31}\alpha_t(A)\beta_t(B)C_t.
$$

Nach Yangs Untergrenze kann kein Term einen identisch verschwindenden Faktor besitzen. Arbeite über $F=K(z)$ mit $z$ transzendent, $X=F^4$, $Y=F^5$, $p=(1,z)$ und $v=(-z,1)^T$. Die ursprünglichen Faktoren bleiben konstant über $K$. Definiere

$$
a(x)_t=\alpha_t(xp),\qquad b(y)_t=\beta_t(vy^T),\qquad W(c)=\sum_t c_t C_t,
\qquad \Psi(x,y)=a(x)\odot b(y).
$$

Hier bezeichnet $\odot$ das koordinatenweise Produkt. Für alle inneren Zeilen $q$ und Spalten $w$ gilt durch die echte Zerlegungsidentität

$$
W\big((\alpha_t(xq)\beta_t(wy^T))_t\big)=(qw)xy^T.\tag{B}
$$

Insbesondere $W\Psi=0$, da $pv=0$. Diese Identität ist stärker als ein bloßes abstraktes Rangprofil der $F_i$.

**[hergeleitet]** Kontrolle von (SN) aus der Rechteckdatei §1.1, ohne Dimensionsannahme $n\ge5$: Sei $0\ne B\in F^{2\times5}$ und $I=\{t:\beta_t(B)\ne0\}$. Wähle eine Zeile $q\in F^{1\times2}$ mit $qB\ne0$. Ist $\alpha_t(xq)=0$ für alle $t\in I$, dann folgt aus der Zerlegungsidentität $x(qB)=0$, mithin $x=0$. Also besitzt die Matrix der Abbildung $x\mapsto(\alpha_t(xq))_{t\in I}$ einen nichtverschwindenden maximalen Minor. Vor Einsetzen von $q$ ist dieser Minor ein homogenes Polynom in den beiden inneren Zeilenkoordinaten, mit Koeffizienten in $K$, und nicht identisch null. Seine Auswertung bei $(1,z)$ ist nicht null: Die Homogenität macht die Dehomogenisierung injektiv auf Polynomen festen Grades, und $z$ ist transzendent. Somit ist dieselbe Abbildung auch bei $p=(1,z)$ injektiv. Multiplikation mit den Nichtnullkoeffizienten $\beta_t(B)$ auf $I$ erhält die Injektivität. Setze jetzt $B=vy^T$ für $y\ne0$; es folgt

$$
\boxed{\Psi(x,y)=0,\ y\ne0\ \Longrightarrow\ x=0.}\tag{SN}
$$

**[hergeleitet]** Damit sind $a,b$ injektiv, und bei festem $x\ne0$ ist $y\mapsto\Psi(x,y)$ ebenfalls injektiv. Jede einzelne Linearform $a_t$ ist ungleich null: Ihr identisches Verschwinden über $F$ würde beide ursprünglichen linken Koeffizientenspalten von $\alpha_t$ zum Verschwinden bringen, wegen der Transzendenz von $z$. Wähle deshalb über dem unendlichen Körper $F$ ein $x_0\in X$, für das alle $a(x_0)_t\ne0$, und ergänze es zu einer Basis $(x_0,x_1,x_2,x_3)$. Hierfür ist weder ein algebraischer Abschluss noch Charakteristik ungleich 2 nötig. Falls für die Profilbeschreibung zusätzlich algebraisch abgeschlossen gearbeitet wird, können die Rangdaten über einer Erweiterung von $F$ gelesen werden; für den generischen Beweis genügt die Normalform über $F$ selbst. Bei festem $x_0$ und festem Basisrahmen ändern die Ränge der Matrizen und die gemeinsame Kerndimension sich durch Skalarerweiterung nicht. Es werden keine Ableitungen auf einem algebraischen Abschluss benötigt.

### 2.2 Welche Rolle spielt $n\ge5$?

**[übernommen]** Mit $f_i(y)=\Psi(x_i,y)$, $J=f_0(Y)$, $Q=\ker W/J$ und $F_i=f_i\bmod J$ ($i=1,2,3$) lauten die Profilgrößen wie in der Sternprofildatei: $l=\operatorname{rk}L$, $h=\operatorname{rk}H$, $\rho$ maximaler Richtungsrang. Nach Wahl einer maximalrangigen ersten Richtung ist $I=\operatorname{im}F_1$, $N=\ker F_1$, und

$$
\delta=\dim(F_2(N)+F_3(N)),\qquad D=\bigcap_{i=1}^3\ker F_i\subseteq Y.
$$

Die entsprechende alte Kernnotation in $J$ ist über $f_0$ isomorph. Aus (SN) ist $\dim J=5$; bei Länge 31 gilt $\dim\ker W=11$ und $\dim Q=6$, weil die Ausgabematrizen den 20-dimensionalen Ausgaberaum spannen.

**[hergeleitet]** Die einzige entscheidende Verwendung von $n\ge5$ in der Rechteckdatei ist §1.3: Dort ist in

$$
0\ge(n-3)(\rho-(n-1))+\delta+\tfrac{n-5}{2}(l-\rho)
$$

der letzte Koeffizient nichtnegativ, so dass $\rho=n-1$ und $\delta=0$ erzwungen werden. Bei $n=4$ ist er negativ. Man darf also die Gleichheit nicht aus der Ungleichung übernehmen. Für jedes der fünf gefragten Profile liegen aber separat $\rho=3$ und $\delta=0$ vor. Folglich $F_2(N)=F_3(N)=0$ und daher

$$
D=N,\qquad \dim D=5-3=2=m-n+1.\tag{5'}
$$

Damit ist genau die benötigte Folgerung von §1.3 verfügbar. Weder $h-l=3$ noch $l=\rho$ noch die Gleichheit einer Sternprojektion wird im späteren Beweis gebraucht. Insbesondere dürfen auch die Profile mit $h-l<3$ in denselben Beweis eingesetzt werden.

### 2.3 Eingangstabelle der Dreierkette

**[hergeleitet]** Die folgende Tabelle fasst die Kontrolle für alle fünf Fälle gemeinsam zusammen. Die vollständigen Beweise der Eingänge und des Widerspruchs folgen in §3.

| Schritt der Rechteckdatei | Wirkliche Voraussetzung | Bei $n=4,m=5$ und $\dim D=2$ |
|---|---|---|
| §1.1, (SN) | Echte Brent-Identität, generische innere Zeile | Ja, §2.1 |
| §1.3, (5) | $\rho=n-1,\delta=0$; in der allgemeinen Herleitung $n\ge5$ | Ja, direkt aus jedem Profil, (5') |
| §2, (S_y) | Gemeinsamer Kern, $f_0$ injektiv, (SN) | Ja, $E_y:F^4\hookrightarrow F^5$ für $y\ne0$ |
| §2, (7) | Koordinatenweise gemeinsame Multiplikation | Ja; nur Inklusion nötig |
| §3.2, (9)–(10) | $s=m-n+1\ge2$ | Ja, $s=2$, keine Verkürzungskoordinaten, $\dim\mathcal B'=5$ |
| §3.2, (11) | Gemeinsame Trägerwahl, (SN), Produktinklusion | Ja, $\dim\mathcal C=4$, $\dim(\mathcal C+M\mathcal C)\le5$ |
| §3.2, (12) | Unabhängige Kernvektoren, (SN) | Ja, kein Eigenvektor in $\mathcal C$ |
| §3.3, Kettenlemma | $n\ge3$, (11), (12), diagonales $M$ | Ja, $\dim\mathcal C_1\ge3$, $\dim\mathcal C_2\ge2$ |
| §3.1, (R) | Ursprüngliche konstante Faktoren, (S_y), formale Ableitung | Ja, ohne Surjektivität von $E_y$ |
| §3.4, (14) | Unabhängige Dreierkette und injektives $E_y$ | Ja, Auswertung mit dualer Linearform |

**[hergeleitet]** Kein Eingang fehlt. Insbesondere wird keine starke Normalisierung aus einem bloßen linearen Modell der Rangprofile behauptet; (SN) wurde für ein echtes Verfahren bewiesen. Die erste Abbruchbedingung ist somit nicht erfüllt.

## 3. Schritt 2: Ein gemeinsamer Beweis für alle fünf Profile

### 3.1 Injektive Familie (S_y) und Verkürzung mit leerer Koordinatenmenge

**[hergeleitet]** Für jedes $y\in D$ gilt $f_i(y)\in J$ für $i=1,2,3$ und ohnehin $f_0(y)\in J$. Wegen der Basis $(x_0,x_1,x_2,x_3)$ folgt $\Psi(X,y)\subseteq J$. Setze

$$
E_y:X\to Y,\qquad E_yx=f_0^{-1}(\Psi(x,y)).
$$

Dies ist wohldefiniert und linear, da $f_0:Y\to J$ nach (SN) ein Isomorphismus auf sein Bild ist. Für $y\ne0$ ist $E_y$ injektiv, wiederum nach (SN). Die Identität $a(x_0)\odot b(E_yx)=a(x)\odot b(y)$ liefert mit $\mu_y=b(y)\oslash a(x_0)$

$$
\boxed{b(E_yx)=\mu_y\odot a(x).}\tag{S_y}
$$

Hier bezeichnet $\oslash$ koordinatenweise Division. $E_y$ ist eine $5\times4$-Matrix über $F$, nicht notwendigerweise surjektiv (hier sogar niemals surjektiv); einzelne Koordinaten von $\mu_y$ dürfen null sein.

**[hergeleitet]** Definiere die Auswertungsräume

$$
\mathcal A=\{a(x)\oslash a(x_0):x\in X\},\qquad
\mathcal B=b(Y),\qquad \mathcal N=b(D).
$$

Dann $\dim\mathcal A=4$, $\dim\mathcal B=5$, $\dim\mathcal N=2$, $1\in\mathcal A$. Aus (S_y) folgt, dass der Spann der Produkte $\mathcal A\odot\mathcal N$ in $\mathcal B$ liegt. Für die Verkürzung der Rechteckdatei ist $s-2=0$, also $Z=\varnothing$, $D'=D$ und $\mathcal B'=\mathcal B$. Insbesondere

$$
\boxed{\dim D'=2,\qquad \dim\mathcal B'=5=n+1,\qquad
\mathcal A\odot b(D')\subseteq\mathcal B'.}\tag{9'–10'}
$$

Hier braucht man weder die zusätzliche Gleichheit $\mathcal A\odot\mathcal N=\mathcal B$ aus §2 der Rechteckdatei noch einen Vergleich des gesamten Quadrikenraums mit $\ker W$.

### 3.2 Enger Paarraum und Eigenvektorausschluss

**[hergeleitet]** Sei $S_*=\bigcup_{y\in D}\operatorname{supp} b(y)$. Da $F$ unendlich ist, kann ein $y_0\in D$ so gewählt werden, dass $b(y_0)_t\ne0$ auf ganz $S_*$: Man vermeidet die endlich vielen echten Hyperebenen, die von den auf $D$ nicht identisch verschwindenden Koordinatenformen definiert werden. Ergänze $y_0$ durch $y_1$ zu einer Basis von $D$. Außerhalb $S_*$ verschwinden beide Auswertungsvektoren. Setze

$$
\mathcal C=\mathcal A|_{S_*},\qquad
M=\operatorname{diag}\left(\frac{b(y_1)_t}{b(y_0)_t}:t\in S_*\right).
$$

Die Abbildung $X\to\mathcal C$, $x\mapsto(a(x)\oslash a(x_0))|_{S_*}$ ist injektiv: Ein Element des Kerns würde $a(x)\odot b(y_0)=0$ auf allen 31 Koordinaten erfüllen. Nach (SN) wäre $x=0$. Also $\dim\mathcal C=4$.

**[hergeleitet]** Die beiden Produkträume $\mathcal A\odot b(y_0)$ und $\mathcal A\odot b(y_1)$ liegen in $\mathcal B'$. Beschränkung auf $S_*$ und koordinatenweise Division durch $b(y_0)|_{S_*}$ führen sie in $\mathcal C$ bzw. $M\mathcal C$ über. Damit

$$
\boxed{\dim(\mathcal C+M\mathcal C)\le5.}\tag{11'}
$$

**[hergeleitet]** Für jedes $\lambda\in F$ besitzt $\mathcal C$ keinen nichtnull Vektor mit $Mc=\lambda c$. Denn schreibe $c=(a(x)\oslash a(x_0))|_{S_*}$. Aus $Mc=\lambda c$ folgt auf $S_*$

$$
a(x)\odot b(y_1-\lambda y_0)=0.
$$

Außerhalb $S_*$ gilt dies automatisch. Wegen der Unabhängigkeit von $y_0,y_1$ ist $y_1-\lambda y_0\ne0$, und (SN) erzwingt $x=0$, mithin $c=0$. Dies ist exakt (12) der Rechteckdatei; auch der Eigenwert $0$ ist abgedeckt. Es ist nicht erforderlich, dass alle Diagonaleinträge von $M$ verschieden oder ungleich null sind.

### 3.3 Das Kettenlemma bei Dimension vier

**[hergeleitet]** Definiere

$$
\mathcal C_1=\{c\in\mathcal C:Mc\in\mathcal C\},\qquad
\mathcal C_2=\{c\in\mathcal C_1:Mc\in\mathcal C_1\}.
$$

Die Abbildung $\mathcal C\to(\mathcal C+M\mathcal C)/\mathcal C$, $c\mapsto Mc\bmod\mathcal C$, hat nach (11') Rang höchstens eins; ihr Kern ist $\mathcal C_1$. Also $\dim\mathcal C_1\ge3$. Auf $\mathcal C_1$ ist die Abbildung $c\mapsto Mc\bmod\mathcal C_1$ nach $\mathcal C/\mathcal C_1$ wohldefiniert und vom Rang höchstens eins. Ihr Kern ist $\mathcal C_2$. Somit

$$
\dim\mathcal C_2\ge2>0.
$$

**[hergeleitet]** Wähle $0\ne c\in\mathcal C_2$. Dann sind $c,Mc,M^2c\in\mathcal C$. Wären diese abhängig, so gäbe es ein kleinstes $k\in\{1,2\}$ mit $M^kc\in\langle c,\ldots,M^{k-1}c\rangle$. Der nichtnull Raum $V=\langle c,\ldots,M^{k-1}c\rangle\subseteq\mathcal C$ wäre $M$-invariant. Da $M$ diagonal über $F$ ist, hat jeder solche Raum einen Eigenvektor über $F$: Für jeden verschiedenen Diagonaleigenwert $\lambda$ ist die Projektion auf seinen Eigenraum das Polynom

$$
P_\lambda(M)=\prod_{\nu\ne\lambda}\frac{M-\nu I}{\lambda-\nu},
$$

wobei das Produkt nur über die anderen verschiedenen Eigenwerte läuft. Es erhält $V$, und mindestens eine solche Projektion eines Nichtnullvektors aus $V$ ist nicht null. Das widerspricht (12). Die Divisionen sind ausschließlich durch Differenzen verschiedener Körperelemente; auch in Charakteristik 2 sind sie zulässig. Also sind $c,Mc,M^2c$ unabhängig.

**[hergeleitet]** Bezeichne ihre Urbilder unter dem Isomorphismus $X\to\mathcal C$ mit $\xi_0,\xi_1,\xi_2$. Sie sind unabhängig. Für jedes $t\in S_*$ gilt aus der diagonalen Kette

$$
\frac{a(\xi_0)_t}{a(x_0)_t}\frac{a(\xi_2)_t}{a(x_0)_t}
=\left(\frac{a(\xi_1)_t}{a(x_0)_t}\right)^2.
$$

Also gilt die konkrete Quadrikenrelation

$$
q_t=a(\xi_0)_t a(\xi_2)_t-a(\xi_1)_t^2=0\quad(t\in S_*).\tag{13}
$$

Sie ist als Polynom auf $X^*$ nicht identisch null, weil die drei $\xi_i$ unabhängig sind. Ihr Verschwinden wird nur auf $S_*$ behauptet.

### 3.4 Rückkehridentität (R) aus den ursprünglichen Brent-Ausgaben

**[hergeleitet]** Setze $E=E_{y_0}$ und $\mu=\mu_{y_0}$. Schreibe $\partial=d/dz$ auf $F$, und definiere die linearen Abbildungen

$$
\dot a(x)_t=\alpha_t(x\partial p),\qquad \dot b(y)_t=\beta_t((\partial v)y^T).
$$

Aus $pv=0$, $(\partial p)v=1$ und $p(\partial v)=-1$ sowie (B) folgt für beliebige Argumente $x\in X,y\in Y$

$$
W(a(x)\odot b(y))=0,\quad
W(\dot a(x)\odot b(y))=xy^T,\quad
W(a(x)\odot\dot b(y))=-xy^T.\tag{8}
$$

Die Punkte über $a,b$ bezeichnen hier Ableitungen der Abbildungsmatrizen, nicht der übergebenen Argumente. Alle ursprünglichen $\alpha_t,\beta_t,C_t$ sind konstant; die Normalformbasis muss nicht konstant sein und wird nicht als konstant differenziert.

**[hergeleitet]** Differenziere (S_y) für das fest gewählte $y_0$ und einen konstanten Vektor $x\in K^4$:

$$
\dot b(Ex)+b((\partial E)x)=(\partial\mu)\odot a(x)+\mu\odot\dot a(x).
$$

$E$ und $\mu$ bestehen aus rationalen Funktionen in $z$, also existieren diese Ableitungen auch in positiver Charakteristik. Multipliziere mit $a(x')$ und wende $W$ an. Der erste linke Term ist nach (8) $-x'(Ex)^T$, der zweite ist null. Der letzte rechte Term ist, wegen $\mu\odot a(x')=b(Ex')$, gleich $x(Ex')^T$. Daher

$$
\boxed{W((\partial\mu)\odot a(x)\odot a(x'))=-x'(Ex)^T-x(Ex')^T.}\tag{R}
$$

Die Identität ist $F$-bilinear in $x,x'$. Ihre Herleitung für konstante Standardbasisvektoren genügt also zur Gültigkeit für alle $x,x'\in F^4$. Insbesondere werden die später eingesetzten $\xi_i$ nicht erneut differenziert. Die Ableitung wird nicht auf den Körper der Profilzahlen außerhalb von $F$ ausgedehnt.

### 3.5 Schluss (14), einschließlich Charakteristik 2

**[hergeleitet]** Auf $S_*$ gilt (13). Außerhalb $S_*$ ist $\mu_t=0$ als Element von $F$, also $\partial\mu_t=0$. Damit gilt auf allen Produktkoordinaten $(\partial\mu)\odot q=0$. Durch (R) folgt

$$
\begin{aligned}
0 &= W\big((\partial\mu)\odot[a(\xi_0)\odot a(\xi_2)-a(\xi_1)\odot a(\xi_1)]\big)\\
  &= -\xi_2(E\xi_0)^T-\xi_0(E\xi_2)^T+2\xi_1(E\xi_1)^T.
\end{aligned}\tag{14}
$$

Wähle $\ell\in X^*$ mit $\ell(\xi_0)=1$ und $\ell(\xi_1)=\ell(\xi_2)=0$, möglich wegen der Unabhängigkeit. Linksmultiplikation von (14) mit $\ell$ liefert

$$
0=-(E\xi_2)^T.
$$

Wegen der Injektivität von $E$ folgt $\xi_2=0$, im Widerspruch zur Dreierkette. Damit ist der Beweis abgeschlossen.

**[hergeleitet]** In Charakteristik 2 verschwindet in (14) lediglich der Term mit Koeffizient 2; die duale Linearform liefert unverändert $E\xi_2=0$. Das Vorzeichen $-1=1$ ist eine Einheit. Die starke Normalisierung, Trägerwahl, Kettenkonstruktion, Spektralprojektion und formale Ableitung benutzten nirgends eine Division durch 2 oder einen Satz mit Voraussetzung Charakteristik ungleich 2. Der bedingte Ausschluss ist damit tatsächlich charakteristikfrei, nicht nur eine Vermutung über die Übertragbarkeit.

## 4. Fallbilanz

**[hergeleitet]** In allen fünf Zeilen der folgenden Tabelle ist $D$ über (5') zweidimensional. Deshalb gilt für jede dieselbe Kette (S_y), (9'–10'), (11'), (12), (13), (R), (14). Die Zahlen $l,h$ dienen nur der Zuordnung zur alten Profilliste.

| Profil | $(\rho,l,h,\delta)$ | $\dim D$ | $h-l$ | Char. $\ne2$ | Char. $2$ |
|---|---|---:|---:|---|---|
| 5-1 | $(3,3,6,0)$ | 2 | 3 | ausgeschlossen | ausgeschlossen |
| 5-2 | $(3,4,7,0)$ | 2 | 3 | ausgeschlossen | ausgeschlossen |
| 5-3 | $(3,5,7,0)$ | 2 | 2 | ausgeschlossen | ausgeschlossen |
| 5-4a | $(3,5,8,0)$ | 2 | 3 | ausgeschlossen | ausgeschlossen |
| 5-5 | $(3,6,8,0)$ | 2 | 2 | ausgeschlossen | ausgeschlossen |

**[hergeleitet]** Präzise für spätere Übernahme: Aus einem echten 31er in einem der fünf angegebenen generischen Profile folgt ein Widerspruch. Allgemeiner darf bei $\langle4,2,5\rangle$ in dieser Normalform kein gemeinsamer Kern der Dimension mindestens zwei vorkommen: Bei größerer Dimension könnte man einfach einen beliebigen zweidimensionalen Teilraum wählen und denselben Beweis ab §3.1 anwenden. Für diese stärkere bedingte Form benötigt man keine weitere Profilauswertung.

**[offen]** Die übrigen Profile sind auftragsgemäß nicht behandelt. Es folgt hieraus noch nicht $R_K(\langle4,2,5\rangle)\ge32$. Es wird auch keine neue Aussage über das 32er-Verfahren oder dessen Körperreichweite gemacht. Für den neuen Ausschluss bleibt eine unabhängige Gegenlese, insbesondere von (SN) und (R) in der generischen Normalform, erwünscht. Keine Lean-Formalisierung und kein Statuswechsel.

**[hergeleitet]** Arbeitsumfang: ein gemeinsamer symbolischer Beweis, ausschließlich lesender Repo-Zugriff, keine Repo-Änderung, keine Verfahrenssuche, keine numerische Enumeration. Die Wahl der Darstellungsreihenfolge (R nach der Kettenkonstruktion) dient nur der Lesbarkeit; inhaltlich wird dieselbe Identität wie in der Rechteckdatei benutzt.
