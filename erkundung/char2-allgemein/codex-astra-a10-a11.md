Außerhalb der Stufen, ungeprüft, kein Status.

# A10/A11 – Koszul-Fehler und bewegte Geraden für ⟨3,2,m⟩

**Übernommen.** [Auftrag](auftrag-codex-astra-a10-a11.md), Lesestand
[`c64660e298b3ef6657e45deb999ccf94e1ebbc64`](https://github.com/Justus42/matmul-rank-n2m/commit/c64660e298b3ef6657e45deb999ccf94e1ebbc64).
Das ist der erste Commit auf `main` mit dem Auftrag (`git log --first-parent`). Die Datei selbst kam im Seitenzweig mit 711fe915ffac9721f1ba1d16fde33ee52e06d905 hinzu.
Die Angaben „hergeleitet“ beziehen sich durchgehend auf Prosa zur Gegenlesung.

**Hergeleitet.** Bei $m=10$ fällt das Restprofil B₁₀ in Charakteristik zwei. Die drei ersten Koszul-Fehler erzwingen zwei unabhängige lineare Relationen zwischen höchstens zwei Vektoren in $S$. Die Polynomdarstellung erlaubt höchstens eine. In A₁₀ fällt der ganze Frobeniuszweig mit Geradenlage. Außerdem hat jeder reine Träger genau drei Punkte, auch im gemischten Zweig und bei $2\ne0$.

**Offen.** Für $m=10$ bleiben A₁₀ mit $L=18$ und in Charakteristik zwei die echte Nichtinzidenz bei $L=17$. Für $m=11$ übertragen sich Teile des B-Arguments. §8 fasst Rest und Aufwand zusammen. Keine der beiden angestrebten Ranggleichheiten folgt aus diesem Bericht.

## 1. Gemeinsame Eingänge für B₁₀ und B₁₁

**Übernommen** aus [Restprofile](chatgpt-restprofile-9-11.md) §§0, 3, 5, 6.1 und [Gram-Rechnung](chatgpt-b10-b11-deltaA-zwei-gram.md) §§1–3. Wir arbeiten im skalierten bewegten Rahmen in Charakteristik zwei und dürfen für die lineare Algebra zum algebraischen Abschluss $F$ übergehen. Die Stellen haben linke Spalten $a=(1,a_1,a_2)^t,b=(b_0,b_1,b_2)^t$. Auf $\Omega$ sind sie unabhängig, auf $Y$ gilt $b=b_0a$. Wir schreiben $n=a\times b$, $c_i=b_i+a_i b_0$. Produkte von Stellenvektoren sind koordinatenweise. Es gelten

* $J=\operatorname{im}Q,\ \pi(Q\xi)=p\xi,\ H=\{x\in J:a_i x\in J,\ i=1,2\}$ und $W=\{x\in H:a_i x\in H,\ i=1,2\}$ mit $\dim H=4,\ \dim W=1$.
* $S=JP_1=K'=\ker\Gamma,\ C=SP_1,\ \dim S=2m-1,\ \dim C=3m+1$. Dabei bezeichnet $P_1$ die Auswertung der Linearformen an $a$.
* $J^3_0=\{j\in J^3:a^tj=0\}$. Die Abbildung $\Theta(j)=b^tj$ ist darauf injektiv und ihr Bild schneidet $S$ nur in null. Für $j\in J^3_0$ liegt das Paar
  $$
  (a^t\pi(j)+b^tj,\ b^t\pi(j))
  $$
  in $\mathscr D=\{(f,w)\in S^2:w|_Y=b_0 f|_Y\}$. Hier wirkt $\pi$ komponentenweise.
* Sei $U=S\cap F^\Omega,\ u=\dim U$, mit Nullfortsetzung. Der Raum $\mathcal L=\operatorname{pr}_1\mathscr D$ enthält $U$ und hat Dimension höchstens zwei. Tatsächlich hat er nach (15)–(17) der Restprofile Dimension $u+\ell_0=d_\Omega+q\le 2$. Die zweite Komponente eines Paars ist bei gegebener erster genau bis auf $U$ bestimmt.
* Nach FE sind bei gleichem $a$ auf $\Omega$ auch die $b$ gleich. Die $a$-Punkte von $Y$ und $\Omega$ sind getrennt (generischer Scherparameter, konstante bzw. nichtkonstante projektive Punkte).

**Hergeleitet.** Fixiere $0\ne h\in W$ und $I=\{\omega\in\Omega:h_\omega\ne0\}$. Wir brauchen zwei Rangtests.
Erstens ist $(x_i)\mapsto\sum n_i x_i$ auf $H^3$ die Verkettung von $x\mapsto a\times x$ mit $\Theta$. Der Kern von $x\mapsto a\times x$ besteht genau aus $a W$. Auf $(hP_1)^3$ ist das ein eindimensionaler Kern, denn $hP_1$ hat nach K35a Dimension drei. Damit gilt

$$
 \operatorname{rk}\big(n_\omega\otimes a_\omega\big)_{\omega\in I}=8. \tag{1}
$$

Zweitens ist $(x,y)\mapsto c_1x+c_2y$ auf $H^2$ injektiv, ebenfalls durch $\Theta$. Insbesondere kann $I$ nicht durch eine Gerade der $a$-Punkte und eine einzige projektive Normale auf dem Rest überdeckt sein. Sonst gäbe es eine nichtnullige Linearform $D$ und $(s,t)\ne0$ mit $(s c_1+t c_2)D(a)h=0$, da $n=(a_1c_2+a_2c_1,c_2,c_1)^t$. Das widerspricht $0\ne D(a)h\in H$. Wir nennen diese Folgerung im Weiteren (2).

## 2. Drei Fehler auf einmal

**Hergeleitet.** Setze für $x\in H$
$$
 \psi(x)=(\pi(x)+b_0x)|_\Omega,\qquad
 F(x)=a\times\pi(ax)+n x,\qquad G(x)=b\times\pi(ax).
 \tag{3}
$$
Im Folgenden steht $F(x)$ für den Fehlervektor, $F$ ohne Argument für den Körper. Die Paare $(F_i(x),G_i(x))$ liegen in $\mathscr D$. Man setze dazu die drei Koszul-Tripel $(a\times e_i)x$ in §1 ein. Es gelten
$$
 (a+zb)^t(F(x)+zG(x))=0,\qquad
 \sum_{i=0}^2 F_i(a_i h)=0. \tag{4}
$$
Hier ist $z$ eine **neue** formale Variable. Die erste Identität folgt aus dem Kreuzprodukt und $a,b\perp n$. In der zweiten fallen die Einträge von $\pi(a_i a_j h)$ paarweise weg und $a^tn=0$. Für die beiden gerichteten Komponenten gilt auf $\Omega$, mit $i=1,2$ und $j=3-i$,
$$
 \begin{split}
 F_j(x)&=\pi(a_i x)+a_i\pi(x)+c_i x,\\
 G_j(x)+b_0 F_j(x)&=c_i\psi(x),\\
 \psi(a_i h)&=a_i\psi(h)+F_j(h)+c_i h.
 \end{split} \tag{5}
$$
Insbesondere kann eine Stelle, an der beide Abbildungen $F,G$ auf ganz $H$ verschwinden, nicht in $I$ liegen.

**Hergeleitet – lokale Folgerung.** Betrachte eine Teilmenge von $\Omega$, auf der die Abbildungen $(F_\omega,G_\omega):H\to F^3\oplus F^3$ bis auf einen gemeinsamen Stellenfaktor gleich $(M,N)$ sind. Die Stellenfaktoren seien nichtnull. Auf dem Schnitt mit $I$ gibt es **höchstens eine projektive Normale**.

* Bei Rang mindestens zwei von $M+zN$ über $F(z)$ ist die linke Kernlinie durch (4) fest. Alle $a+zb$ spannen dieselbe Linie über $F(z)$, also sind die $a$ durch Spezialisierung der Keilgleichungen bei null gleich, ebenso die $b$ nach FE.
* Bei Rang höchstens eins und gemeinsamem eindimensionalem Bildraum $Ff$ (auch wenn einer der Operatoren null ist) folgt aus (4) $a^tf=b^tf=0$. Der Fall zweier Nulloperatoren ist durch (5) erledigt.
* Sonst gilt $M=f\varphi,\ N=g\varphi$ mit unabhängigen $f,g$ und einem Funktional $\varphi$ auf $H$. Denn zwei Rang-eins-Matrizen mit unabhängigen Bildvektoren und unabhängigen Funktionalen hätten Summe vom Rang zwei. Setze $v=(\varphi(a_i h))_{i=0}^2$. Nach (4) ist $f^tv=0$. Nach (5) ist an der betrachteten Stelle $\psi$ ein Vielfaches von $\varphi$, weil eines der $c_i$ nicht null ist. Deshalb ist dort $\pi(ah)=\lambda v+b_0 a h$ mit einem Stellenskalar $\lambda$. Nun gilt
  $$
   n h=F(h)+\lambda a\times v.
  $$
  Sowohl $a$ als auch $v$ liegen in $f^\perp$, also liegt $a\times v$ in $Ff$, auch wenn die beiden Vektoren abhängig sind. Damit ist $n$ auf dem Schnitt mit $I$ proportional zu $f$.

## 3. Ein gemeinsamer Kern und der Fall $u=1$

**Hergeleitet.** Für $x\in\ker F$ gilt $\pi(ax)=a\pi(x)+c x$ mit $c=b+b_0a$. Also
$$
 G(x)=n\psi(x)\in U^3. \tag{6}
$$
Ist $u=0$, folgt $\psi(x)=0$. Für $u=1,2$ setzen wir in diesem Absatz voraus, dass **kein** Nichtnullvektor von $U$ auf einer Geraden der $a$-Punkte getragen ist. Hätte (6) Komponentenrang eins, wäre $n$ auf dem Träger von $\psi(x)$ projektiv konstant und jede nichtnullige Komponente auf der zugehörigen Geraden getragen. Bei Komponentenrang zwei ist $u=2,\ \mathcal L=U,\ \mathscr D=U^2$. Die drei Komponenten spannen $U$, also liegen alle Normalen auf $\operatorname{supp}U$ in einer festen Vektorebene. Außerhalb dieses Trägers verschwinden $F,G$, mithin $I\subseteq\operatorname{supp}U$. Das gäbe in (1) Rang höchstens sechs. Somit gilt in allen genannten Fällen
$$
 \ker F\subseteq\ker\psi,\qquad \operatorname{rk}(F:H\to\mathcal L^3)\ge2. \tag{7}
$$
Für die Rangbehauptung würden andernfalls zwei unabhängige Elemente $L(a)h,M(a)h$ von $hP_1$ im Kern liegen. Das Tripel
$j_i=L_i M(a)h+M_i L(a)h$ ist eine nichtnullige Syzygie mit Komponenten im Kern. Aus (5) folgt $\psi(a_i j_i)=c_i j_i$ auf $\Omega$, auch für $i=0$ mit $c_0=0$. Summieren liefert $0=\Theta(j)$, unmöglich. Dabei benutzen wir $\psi$ auf ganz $J$ mit derselben Definition.

**Hergeleitet – $u=1$.** Sei $U=Fv$. Bei $\mathcal L=U$ sind alle Paare Vielfache von $v$ in beiden Komponenten, also greift §2 auf ganz $I$. Andernfalls ergänze durch $(f,w)\in\mathscr D$ mit $f\notin U$. Für drei feste Abbildungen $D,E,B:H\to F^3$ gilt
$$
 F(x)=fD(x)+vE(x),\qquad G(x)=wD(x)+vB(x). \tag{8}
$$
Außerhalb des Trägers von $v$ gilt $(a+zb)^t(f+zw)D=0$. Bei $D\ne0$ müssen $a,b$ an jeder dortigen Stelle von $I$ denselben festen Nichtnullvektor im Bild von $D$ annullieren. Bei $D=0$ gibt es dort keine Stelle von $I$. Nach (2) kann $v$ daher nicht auf einer Geraden getragen sein.

Nun gilt (7). Die Abbildung $D$ hat Rang mindestens zwei. Denn für $x\in\ker D$ folgt $v a^tE(x)=0$, also $E(x)=0$, da $v$ keinen linearen Annullator hat. Damit ist $\ker D\subseteq\ker F$. Insbesondere liegt ganz $I$ auf dem Träger von $v$, denn $a,b$ auf $\Omega$ können nicht beide einen zweidimensionalen Bildraum annullieren.

Da $f\notin U$, gibt es auf $Y$ eine Stelle mit $f\ne0$. Dort annihiliert $a^t$ das Bild von $D$, also hat $D$ genau Rang zwei. Wähle $x_1,x_2$ mit unabhängigen $D(x_i)$. In einer neuen projektiven Ebene mit Koordinaten $[T:S:Z]$ betrachte
$$
 M_i=T D(x_i)+S E(x_i)+Z B(x_i),\qquad Q=M_1\times M_2.
$$
Die drei Komponenten von $Q$ verschwinden in $[1:0:0]$ nicht gleichzeitig. Jeder Stelle von $I$ entspricht die Gerade $T=(f S+w Z)/v$. Auf ihr ist $Sa+Zb$ orthogonal zu beiden Spalten. Stellen mit derselben Parametergeraden haben nach (8) und §2 dieselbe projektive Normale.

Wenn die Quadriken einen gemeinsamen Faktor haben, wähle den homogenen ggT. Eine Parametergerade, die ihn teilt, liefert höchstens eine Normale. Für jede andere Parametergerade muss der restliche Vektor auf ihr proportional zu $Sa+Zb$ sein. Ein konstanter Rest ist unmöglich, ein linearer Rest hat dort wegen der Teilerfremdheit der Komponenten von $Sa+Zb$ einen **konstanten** Proportionalitätsfaktor. Bei quadratischem ggT gibt es also höchstens zwei Normalen. Bei linearem ggT liegen für alle nichtausgenommenen Geraden die $a$-Punkte im Spann der $T$- und $S$-Koeffizienten des linearen Rests. Das widerspricht (2) zusammen mit der höchstens einen ausgenommenen Geraden.

Sei nun der ggT eins. Die gemeinsame Nullmenge besteht aus höchstens drei Punkten. Dazu sind die drei Quadriken linear unabhängig. Andernfalls wäre ein konstanter Vektor im Spann von $M_1,M_2$ über dem Funktionenkörper. Nach Projektion längs dieses Vektors hätten die zwei Spalten eine identisch verschwindende Zweierdeterminante. Die beiden verbleibenden Minoren hätten dann einen gemeinsamen Faktor, wie man auch direkt aus $M_i^t Q=0$ sieht. In Koordinaten mit $Q_3=0$ wären $Q_1,Q_2$ teilerfremde Quadriken, also müssten die ersten beiden Komponenten beider $M_i$ null sein. Das ist unmöglich. Drei kollineare Nullpunkte würden einen gemeinsamen Linearfaktor erzwingen. Vier Punkte ohne drei kollineare stellen vier unabhängige Bedingungen an Quadriken (zu jedem Punkt ein Geradenpaar durch die drei anderen, das ihn meidet). Für drei unabhängige Quadriken ist dafür kein Platz.

Auf jeder Parametergeraden ist nun $Q$ ein nichtnulliges lineares Vielfaches von $Sa+Zb$, hat also einen gemeinsamen Nullpunkt auf ihr. In einem solchen Punkt kann die Spaltenmatrix nicht Rang null haben, sonst wäre ihr Kreuzprodukt auf der Geraden ein fester Vektor mal einem Quadrat. Bei Rang eins gibt es eine konstante nichttriviale Spaltenkombination, die im Nullpunkt verschwindet. Auf jeder durch ihn gehenden Parametergeraden ist sie ein fester Vektor mal einer Linearform, also ist dieser Vektor proportional zu $n$. Die Richtung kann von der Geraden abhängen. Die Normalen dieses Büschels liegen in einem Vektorraum der Dimension höchstens zwei, dem Bild der Spaltenkombination als linearer Abbildung der drei Parameter.

**Hergeleitet für B₁₁.** Damit bleiben allenfalls drei Büschel. Für B₁₀ brauchen wir nur die schon vor der Büschelrechnung erhaltene notwendige Bedingung
$$
 \dim\ker[\mathcal L^3\xrightarrow{a^t} C]\ge2. \tag{9}
$$
Sie folgt aus (4), (7).

## 4. Die Fälle $u=0,2$

**Hergeleitet für $u=0$.** Für B₁₀ genügt (7) bereits, denn mit (4) ergibt es wieder (9). Für B₁₁ verwenden wir den übernommenen Gram-Abschluss wie folgt. Der Rang der gerichteten Paare auf $H$ ist mindestens zwei. Dazu ist der gemeinsame Kern von $F$ nach (6) in $\ker\psi$ enthalten. Für eine gute Richtung ist das Paar auf $H$ genau dann null, wenn sowohl der gerichtete erste Fehler als auch $\psi$ null sind. Wäre der generische Paarrang höchstens eins, so wäre entweder $\psi=0$ oder der generische Paarkern gleich $\ker\psi$ von Kodimension eins. Die zweite Möglichkeit widerspricht (7) durch Wahl zweier unabhängiger guter Richtungen, denn aus $F_1=F_2=0$ folgt nach (4) auch $F_0=0$. Die erste widerspricht bereits (6) der Restprofile, weil die drei linearen Koszul-Relationen von $hP_1$ dann in einen höchstens eindimensionalen Raum injizieren müssten. Somit ist die erste Projektion des gerichteten Paarbilds ganz $\mathcal L$ von Dimension zwei. Dies ist genau die Sättigung für [Gram-Rechnung](chatgpt-b10-b11-deltaA-zwei-gram.md) §§3–5. Dort fallen die beiden Möglichkeiten $(B,R)=(2,0),(1,1)$. Hier ist $B=\dim\psi(H)$ und $R\le1$ der Rang des gerichteten Fehlers auf $\ker\psi$. Die Herleitung der Sättigung hier braucht keine Enumeration.

**Hergeleitet für $u=2$.** Wähle eine Basis von $U$, bezeichne deren Werte an einer Stelle mit $t=(t_0,t_1)$. Dann gibt es in $t$ homogene lineare Matrizen $M(t),N(t):H\to F^3$ mit $F_\omega=M(t),G_\omega=N(t)$. Auf $I$ ist $t\ne0$. Wäre ein Nichtnullvektor von $U$ auf einer Geraden getragen, hätten außerhalb dieser Geraden alle Stellen von $I$ denselben projektiven Parameter. Nach §2 wäre die Normale dort fest, entgegen (2). Also gilt (7), damit auch (9).

Für B₁₁ leiten wir hier zusätzlich einen Widerspruch zu (1) her. Wähle $x_1,x_2\in H$ mit unabhängigen Fehlertripeln $F(x_i)$. Dann sind $M(t)x_1,M(t)x_2$ für **jedes** projektive $t$ unabhängig. Sonst hätte eine nichtnullige Kombination der Tripel alle drei Komponenten in derselben Geraden von $U$, dem Kern der Auswertung bei $t$. Das gäbe nach (4) einen Geradenträger in $U$.

Auf $\operatorname{supp}U$ bestimmt daher $t$ den Punkt $a$, nach FE auch $b$. Nach (5) bestimmen die Fehlerwerte zuerst $\psi$ auf $H$, dann $h$ an der Stelle. Bei Skalierung von $t$ skalieren diese Werte mit demselben Faktor. Die Matrix aus den neun Spalten $n_i a_j h$ und den zwei Basisspalten von $U$ hat Rang zehn nach (1) und $\operatorname{im}\Theta\cap U=0$. Ihre Zeilen zu demselben projektiven $t$ sind proportional. Es gibt somit mindestens zehn verschiedene Parameter.

Setze mit binären Variablen $S,Z$
$$
 Q(t;S,Z)=\big((S M(t)+Z N(t))x_1\big)\times
           \big((S M(t)+Z N(t))x_2\big).
$$
Diese drei Formen vom Bigrad $(2,2)$ sind bei $S=1,Z=0$ nie gleichzeitig null. Bei jedem tatsächlichen projektiven $t$ auf $\operatorname{supp}U$ sind sie nach (4) ein gemeinsames lineares Vielfaches des Vektors $Sa+Zb$. Dabei wird im binären Polynomring gekürzt, weil die Komponenten von $Sa+Zb$ keinen gemeinsamen Faktor haben.

Für zwei beliebige konstante Linearkombinationen der drei Komponenten ist die binäre Resultante bezüglich $S,Z$ homogen vom Grad acht in $t$ (Sylvesterdeterminante mit vier Zeilen). Sie verschwindet an mindestens zehn Punkten, also identisch. Folglich besitzen die drei Quadriken über dem Funktionenkörper in $t$ einen gemeinsamen Faktor positiven Binärgrades. Andernfalls könnte man zunächst eine nichtnullige Kombination wählen, dann eine zweite, die an keiner ihrer höchstens zwei geometrischen Nullstellen verschwindet. Schon konstante Koeffizienten genügen, da der Konstantenkörper unendlich ist. Das widerspräche der Resultantenidentität.

Nach dem Lemma von Gauß dürfen wir den gemeinsamen Faktor im Polynomring herausziehen, bihomogen, da die Komponenten bihomogen sind. Binärgrad zwei ist ausgeschlossen, da bei einem tatsächlichen Parameter die Vektorrichtung mit $[S:Z]$ variiert. Der verbleibende Vektor ist also
$$
 S A(t)+Z B(t),\qquad \deg_t A=\deg_t B\le 2
$$
(mit gemeinsamem homogenem Grad der Einträge). Bei jeder tatsächlichen Spezialisierung bleibt der herausgezogene Faktor nichtnull als Polynom, denn $Q(t;1,0)\ne0$. Der Rest stimmt deshalb bis auf gemeinsamen Skalar mit $Sa+Zb$ überein. Somit sind die Zeilen in (1) bis auf Skalar Auswertungen von
$$
 (A(t)\times B(t))\otimes A(t).
$$
Binäre Formen vom Grad höchstens sechs bei festem homogenen Grad haben Dimension höchstens sieben. Das widerspricht (1).

## 5. Der kurze Abschluss für B₁₀

**Hergeleitet.** Hier lässt sich (9) unmittelbar ausschließen, auch ohne die Büschel und die Resultante. Schreibe $H=hP_1\oplus Fh'$, $J=HP_1\oplus G_0$. Nach [Restprofile §6.1](chatgpt-restprofile-9-11.md) gilt $k=\dim HP_1\in\{8,9\}$. Mit $\mathcal P_i$ für formale ternäre Formen vom Grad $i$ betrachte
$$
 M_j=\mathcal P_j h\oplus\mathcal P_{j-1}h'
       \oplus(\mathcal P_{j-2}\otimes G_0),\qquad j=2,3,4.
$$
Diese Räume werten surjektiv nach $J,S,C$ der Dimensionen $10,19,31$ aus.

| $k$ | $\dim G_0$ | $\dim M_2$ | $\dim M_3$ | $\dim M_4$ |
|---|---:|---:|---:|---:|
| 9 | 1 | 10 | 19 | 31 |
| 8 | 2 | 11 | 22 | 37 |

Bei $k=8$ erzeugen die Vielfachen der einzigen Relation $Lh'=Qh$ in Grad zwei sämtliche Kerne bis Grad vier, denn die Vielfachen haben Dimension $1,3,6$. Dabei sind $L,Q$ teilerfremd. Sonst wäre $h'-(Q/L)h\in J$ ein Nichtnullvektor mit linearem Annullator, entgegen K35a. Wir können daher die drei Quotienten miteinander verträglich in einen freien Polynommodul einbetten, indem wir $h,h'$ auf $L,Q$ in derselben Komponente schicken und die $G_0$-Kanäle separat lassen. Tatsächlich erzeugt $(-Q,L)$ alle Syzygien dieser beiden teilerfremden Formen. Bei $k=9$ ist die Präsentation bereits frei. Die Einbettung betrifft nur die angeführten Grade und die Multiplikationen dazwischen.

In einem freien Polynommodul lassen zwei konstant unabhängige Vektoren höchstens eine unabhängige Relation mit linearen Koeffizienten zu. In einer solchen nichttrivialen Relation sind die Koeffizienten unabhängig, sonst entstünde nach Kürzen eine konstante Relation. Jede zweite Relation hat durch Elimination verschwindende Zweierdeterminante mit der ersten, ist also wegen Teilerfremdheit ein konstantes Vielfaches. Auf eine Basis von $\mathcal L\subset S$ angewandt ergibt das den Widerspruch zu (9). Bei Dimension kleiner zwei gibt es gar keine Relation.

**Hergeleitet für B₁₁.** Hier kommt in Grad drei eine weitere Relation hinzu. Genauer sind die Kerndimensionen in den Graden $2,3,4$ nun $0,1,3$ bei $k=9$ bzw. $1,4,9$ bei $k=8$. Nach der Identifikation von $h,h'$ mit $L,Q$ bei $k=8$ bzw. in der ursprünglichen freien Darstellung bei $k=9$ bleibt in Grad drei genau eine Relation $R$, in Grad vier genau der Raum ihrer linearen Vielfachen (jeweils nach Abzug der alten Vielfachen, die Multiplikation im freien Modul ist injektiv für einen festen Nichtnullvektor).

Es verbleibt $u=1$. Nimm $f,v,x_i$ aus §3 und formale Vertreter $\tilde f,\tilde v$ im so erhaltenen Modul. Setze $\alpha_i(X)=X^tD(x_i),\ \beta_i(X)=X^t E(x_i)$. Nach (4) ist
$$
 \alpha_i\tilde f+\beta_i\tilde v=\lambda_i R
$$
für Linearformen $\lambda_i$. Die Determinante $C_2=\alpha_1\beta_2+\alpha_2\beta_1$ ist nicht null. Sonst wäre $\beta_i=c\alpha_i$ mit demselben Skalar, da die $\alpha_i$ unabhängig sind. Dann wäre $f+cv$ auf einem einzelnen Punkt getragen, dem gemeinsamen Nullpunkt der $\alpha_i$ auf $Y$. Das allein wäre noch kein Widerspruch. Aber $E=cD$ auf ganz $H$, weil $\ker D\subseteq\ker E$. Auf $\Omega$ gilt dann $f=cv$, da der genannte Punkt ein $Y$-Punkt ist. Also ist dort $F=0$. Nach (4) annihilieren sowohl $a$ als auch $b$ das Bild von $G_\omega$. Da $G_\omega=w_\omega D+v_\omega B$, ist auf $\operatorname{supp}v$ die Matrix $B+(w_\omega/v_\omega)D$ vom Rang höchstens eins. Wegen $\operatorname{rk}D=2$ gibt es einen Zweierminor mit nichtnulligem quadratischem Leitkoeffizienten. Er gibt höchstens zwei Quotientenwerte. Nach §2 sind damit auf $I$ höchstens zwei Normalen möglich.

Durch Elimination folgt $C_2\tilde v=\lambda R$ mit einer Quadrik $\lambda$. Folglich muss der ggT der Einträge von $R$ ein Vielfaches von $C_2$ sein. Denn in der gekürzten Darstellung $\tilde v=(\lambda/C_2)R$ ist ein konstanter Nenner wegen $v\ne0$ unmöglich und ein linearer wegen des fehlenden Geradenträgers von $v$. Bei $k=9$ ist ein gemeinsamer quadratischer Faktor ausgeschlossen. Die Ergänzungseinträge sind linear, und nach Division der übrigen Einträge bliebe ein nichtnulliges Element von $hP_1+Fh'\subseteq H$, das von einer Quadrik annulliert wird, entgegen K35a. Bei $k=8$ sind die Ergänzungseinträge ebenfalls linear, müssen also null sein. Übrig bleibt in der gemeinsamen Komponente eine Quartik $C_2 Q_2$. Somit ist die neue Relation rein, $\dim HP_2=12$, und die Quartik zerfällt. Aus (4) folgt außerdem $C_2(a)v=0$.

**Offen für B₁₁.** Der Rest hat $u=1,\ k=8,\ \dim HP_2=12$. Die drei möglichen Büschel aus §3 und die Faktorisierung der Quartik sind notwendige Bedingungen. Die Spaltenrechnung allein ergibt keine feste Normale je Büschel, siehe [Versuchsnotiz](../../versuche/V-A10-A11-parameterbueschel.md).

## 6. A₁₀ – reine Träger und die direkte Summe

**Übernommen** aus [A-Familie](chatgpt-a-familie-9-11.md) (AF), §§1–3. Hier beginnen wir mit neuen Bezeichnungen. $A=F^3,\ W=(A\otimes F^3)\oplus F$ sind die beiden Zeilenräume. Der geometrische Raum $\mathcal V\subset A\otimes W$ hat Dimension 19. Es gibt elf $\Omega$-Stellen mit $a,b$ unabhängig, $h_\omega\ne0$, $q=(a\otimes h_\omega,x),\ p=(-b\otimes h_\omega,y)$. Auf der Rohgeraden $L_\omega=\mathbb P\langle a,b\rangle$ setze $G_\omega(sa+tb)=sx-ty$. Der Pfad
$$
 \zeta_\omega(v)=v\otimes(v\otimes h_\omega,G_\omega(v)),\qquad v=sa+tb,
$$
hat die drei Koeffizienten $z_\omega=a\otimes q,\ Tz_\omega,\ Nz_\omega$. $T,N$ erhalten jeden Block in der **direkten** Summe
$$
 \mathcal V=\bigoplus_P X_P,\qquad
 X_P\subseteq\{P\otimes(P\otimes h,x)\},\qquad \sum_P d_P=19,\quad d_P=\dim X_P.
$$
$P$ läuft über die verschiedenen $Y$-Punkte. Die $Y$-Zeilen $z_t$ an $P$ spannen $X_P$. Die Auswertungen von Linearformen auf $\mathcal V$ an allen $z_t$ bilden $S$. Die Klassen $[b\otimes q]$ sind eine Basis von $(A\otimes W)/\mathcal V$. Die Projektionen von $z_\omega$ und der beiden anderen Pfadkoeffizienten liegen nur auf dem Träger $S_\omega=\{P:z_{\omega,P}\ne0\}$, mit $z_{\omega,P}=\operatorname{pr}_P z_\omega$.

**Hergeleitet, beide Charakteristikklassen und beide $L=\dim HP_2$.** Ein reiner Träger im Sinn der [Chart-Landkarte](chatgpt-a10-chart-landkarte.md) §1.2 hat **genau drei** Punkte. In der Tat liegen alle seine Nichtnullanteile $z_{\omega,P}$ auf den Geraden $F\zeta_\omega(P)$. Diese Vektoren gehören zum höchstens dreidimensionalen Koeffizientenspann des gemeinsamen binären quadratischen Pfades. Als Nichtnullvektoren verschiedener Summanden sind sie unabhängig. Andererseits projizieren die Pfadkoeffizienten nach Kontraktion mit einem Funktional, das $h_\omega$ auf eins schickt, auf
$$
 a\otimes a,\quad a\otimes b+b\otimes a,\quad b\otimes b.
$$
Diese drei sind unabhängig, jeder Block liefert nur eine Richtung $P\otimes P$. Also hat jeder Träger mindestens drei Punkte. Bei genau drei liegen diese auf der Rohgeraden (Kontraktion mit deren Normalen), und die drei $\zeta_\omega(P)$ bilden die Interpolationsbasis des Pfadspanns. Genauer liegt bei der Entwicklung des Pfades im Spann der drei Punktquadrate sein $H$-Teil an jedem Punkt in Richtung $h_\omega$. Für die Ergänzung folgt die Übereinstimmung bei $L=18$ wie in [Pilot §1.1](chatgpt-a10-pilot.md) durch die beiden gemischten Gleichungen und am möglichen Basispunkt durch Subtraktion. Im Fall $L=17$ ist der Sonderfall einer ganzen Rohgeraden im Kern der einzigen Ergänzungsform gesondert zu behandeln.

Damit entfällt insbesondere der in der Chart-Landkarte §4.1 priorisierte **reine** Viererträger. Die Freiheit bei der skalaren Interpolation an vier Punkten in [Dreipunkt-Kern §1.3](chatgpt-a10-dreipunkt-kern.md) überlebt die direkte Summe nicht. Das Argument benutzt die volle Ergänzung in $\zeta$.

## 7. A₁₀ mit $L=17$ – Ausschluss bei Geradenlage

**Hergeleitet.** Wir nehmen in diesem Abschnitt nur an, dass $S_\omega\subset L_\omega$ für alle elf Stellen. Der Beweis gilt auch bei eindimensionalem Operatordefekt, sofern die Geradenlage gilt.

### 7.1 Eingänge und lokale Konsequenzen

**Übernommen** aus AF §§2, 6 und [Globale Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) §3, (Q12). In Charakteristik zwei gilt $h_\omega\sim n_\omega^{[2]}$ mit $n_\omega=a\times b$. Die Kubikauswertung an den elf Normalen hat Rang zehn. Die beiden Gleichungen am Punkt $P$ sind
$$
 P^{[2]}\cdot h=0,\qquad F_2(P)\cdot h=\ell(P)x
$$
mit einer Vektorquadrik $F_2$ und einer nichtnulligen Linearform $\ell$. Auf jeder Rohgeraden gelten sie für den ganzen Pfad. Es gibt keinen Nichtnullvektor von $S$, dessen $a$-Träger auf einer Geraden liegt. Für den letzten Eingang genügt AF (6). Die beiden Relationsspalten bleiben modulo jeder Geradengleichung rational unabhängig. Nur bei $\ell=0$ als gewählter Geraden ist dies zu erläutern. Dort wäre eine Proportionalität der beiden Vektorquadriken konstant, da die eingeschränkte Frobeniusspalte primitiv ist. Nach Subtraktion wäre die gemischte Relation durch $\ell$ teilbar, entgegen K35a auf dem verbleibenden Element von $J$ mit nichtnulligem Ergänzungskoeffizienten. Eine von einer Linearform annullierte Auswertung in Grad zwei hätte in Grad drei nach AF (6) eine Darstellung durch lineare Vielfache der Spalten. Reduktion modulo der Linearform und anschließendes Kürzen ergeben die Nullauswertung.

**Hergeleitet.** Schreibe $L_0=\{\ell=0\}$. Es gelten die folgenden Regeln.

1. $d_P\le3$. Für jede Gerade $E$ durch $P$ spannen bereits die $z_{\omega,P}$ mit $L_\omega\ne E$ den Block. Sonst liefert ein auf den anderen Blöcken null fortgesetztes Funktional eine nichtnullige Auswertung in $S$ mit Träger auf $E$. Hier geht die Geradenlage ein. Insbesondere braucht jeder Block mindestens zwei verschiedene markierende Geraden, und nach Weglassen einer davon noch mindestens $d_P$ Stellen.
2. Wir sagen, eine Stelle oder ihre Rohgerade markiere $P$, wenn $z_{\omega,P}\ne0$. Es gibt mindestens zehn verschiedene Rohgeraden nach dem Kubikrang. Nur $L_0$ kann doppelt vorkommen. Auf jeder anderen Geraden ist bei festem $h_\omega$ die Linearform $G_\omega$ durch die binäre Identität eindeutig. Für denselben Pfad bis auf Skalierung wären die Klassen $[b\otimes q]$ proportional, da $[v\otimes(w\otimes h_\omega,G_\omega(w))]$ auf dem Geradenraum alternierend ist (Diagonalwert null). Bei doppeltem $L_0$ sind also nach Angleichung von $h_\omega$ die beiden $G_\omega$ verschieden.
3. Es gibt einen mindestens zweidimensionalen Raum gemeinsamer Relationen
   $$
    \sum_\omega r_\omega t_{\omega,P}z_{\omega,P}=0\quad\text{für jedes }P,\qquad
    t_{\omega,P}\ne0\quad(P\in S_\omega). \tag{10}
   $$
   Das ist die Trägerrelation Z7, hier direkt für beide Defekthaushalte. Normiere $P_0=a_0=1$ und schreibe $P=a+t_{\omega,P}(b-b_0a)$ auf dem Träger. FE gibt $P\ne a$. Für die erste Kontraktion $\pi_0:\mathcal V\to W$ gilt $\pi_i=\pi_0 A_i$, wobei $A_i$ blockweise mit $P_i$ multipliziert. Die Vektoren $\sum_P t_{\omega,P}z_{\omega,P}$ liegen in $\ker\pi_0$, denn $\pi_i z_\omega=a_i\pi_0 z_\omega$ und eines der $b_i-b_0a_i$ ist nicht null. Dieser Kern hat Dimension neun nach AF ($q$-Rang zehn). Elf Vektoren liefern (10).

### 7.2 Projektion auf die neun rechten Produktkoordinaten

**Hergeleitet.** Bezeichne das Weglassen der Ergänzung durch $\rho$. Für eine Gerade $E$ sei $X_E=\bigoplus_{P\in E}X_P$, $d_E=\dim X_E$. Wir nennen eine Rohgerade in diesem Abschnitt eine Ausnahme, wenn bei mindestens einer ihrer Stellen ein Pfadkoeffizient an einem Block nach $\rho$ eine Komponente quer zu $h_\omega$ hat. Dann gilt
$$
 \dim\rho X_E\ge8. \tag{11}
$$

In Koordinaten $P=(r,s,0)$ auf $E$, mit entsprechend dual transformierter Frobeniusbasis, ist $h_\omega\sim(0,0,1)$. Modulo dieser Richtung liegt der letzte Faktor im Spann von $(s^2,r^2)$. Die Vektoren $P^{\otimes2}\otimes(s^2,r^2)$ haben an $j$ verschiedenen Punkten Rang $\min(j,5)$, denn ihre Einträge sind die fünf binären Quartikmonome bis auf Wiederholung. Eine nichttriviale Aufhebung der Queranteile eines Pfadkoeffizienten braucht somit wenigstens sechs Punkte und kostet Rang fünf. Dazu kommen die drei unabhängigen Pfadkoeffizienten im Kern der Querprojektion. Das ist die Projektion der A₉-Rechnung aus [Starrheitssatz §0](claude/chatgpt-a9-globaler-starrheitssatz.md) mit einem zusätzlichen Kanal.

Bei einer Nichtausnahme sind alle projizierten Blockanteile Vielfache von $P^{\otimes2}\otimes h_\omega$, eventuell null. Auf $E\ne L_0$ sind die vollen Anteile dann rein. Die Ergänzung ist außer bei $E\cap L_0$ eindeutig, und am verbleibenden Punkt folgt sie durch Subtraktion, weil die Ergänzung des Pfades eine lineare Funktion des Punktquadrates ist (Kontraktion mit einer Fortsetzung von $G_\omega$). Also hat jede solche Stelle genau drei Trägerpunkte. Auf $L_0$ brauchen wir diese Folgerung zunächst nicht.

Außerhalb der Vereinigung aller Ausnahmen hat jeder Block Dimension mindestens zwei. Eine eindimensionale Richtung könnte nach Regel 1 nur durch verschiedene Geraden gemeinsam getragen werden. Deren nichtnullige $H$-Richtungen sind verschieden, und ein rein ergänzender Anteil kann nur von $L_0$ kommen.

### 7.3 Höchstens eine Ausnahme

**Hergeleitet.** Drei verschiedene Ausnahmen sind unmöglich. Bei drei konkurrenten Geraden ist die Summe ihrer Blockdimensionen nach Abzug der Überzählung mindestens $24-2d_P$ am gemeinsamen Punkt. Bei $d_P\le2$ ist dies zu viel, bei $d_P=3$ verliert jede Gerade durch $\rho$ mindestens eine Dimension, also ist die Untergrenze sogar $27-6$. Dasselbe Argument ohne Abzug gilt, wenn der Schnittpunkt kein Blockpunkt ist.

Bei einem Dreieck wähle die drei Koordinatengeraden. Die drei projizierten Räume haben zusammen Dimension mindestens $24-6=18$. Denn in jeder Relation der drei Summanden müssen zuerst die gemischten Einträge der jeweiligen Koordinatenpaare verschwinden. Je Eckpunkt bleibt nur eine Aufhebung zweier Diagonaleinträge mit letztem Faktor in der zweidimensionalen Frobeniusebene dieses Eckpunkts. Aber $\rho\mathcal V$ hat Dimension 17, da in den 18 symmetrischen Koordinaten die reine Frobeniusrelation gilt und die gemischte Bedingung über die Ergänzung erfüllbar ist.

Bei genau zwei Ausnahmen kostet ihre Vereinigung mindestens 14 Blockdimensionen (bei Schnittblock der Dimension drei sogar $9+9-3$). Es bleiben höchstens zwei Blockpunkte außerhalb. Jede der neun übrigen Stellen braucht mindestens einen davon, da sie mindestens drei Punkte trägt. Neun Normalen auf höchstens zwei dualen Geraden haben Kubikrang höchstens sieben (das Produkt der Geradengleichungen mal alle Linearformen verschwindet). Mit den beiden übrigen wäre der Rang höchstens neun. Hier ist ein Detail zu beachten, wenn eine Ausnahme doppelt belegt ist. Dies kann nur $L_0$ sein. Auf $L_0$ mit einer dortigen Rohstelle gilt $F_2(P)\cdot n_0^{[2]}=0$ identisch, wobei $n_0$ die Normale von $L_0$ ist. Eine Querrichtung ist daher nur an Punkten möglich, an denen $F_2(P)$ proportional zu $P^{[2]}$ ist. Auf der binären Geraden ist dies die Nullbedingung einer nichtnulligen Quartik (Zweierdeterminante in den beiden verbleibenden Koordinaten, Nichtnulligkeit nach §7.1). Es gibt höchstens vier solche Punkte, entgegen den sechs aus (11). Also ist $L_0$ nie eine Ausnahme.

### 7.4 Eine Gerade mit mindestens acht Blockdimensionen

**Hergeleitet.** Wähle als $E$ die einzige Ausnahme, falls es eine gibt. Gibt es keine, betrachten wir hier den Fall einer Rohgeraden $E=L_0$ mit $d_E\ge8$. In beiden Fällen liegen außerhalb von $E$ höchstens fünf Blockpunkte. Jede andere Rohgerade braucht mindestens zwei davon. Mindestens neun verschiedene Geraden verbrauchen also jeweils ein anderes Paar der höchstens zehn Paare. Somit sind es genau fünf Außenpunkte. Keine dieser Geraden kann drei Außenpunkte tragen, denn dann würden mindestens $3+8=11$ Paare benötigt. Alle haben einen Dreipunktträger mit zwei Außenpunkten und einem Punkt auf $E$. Auch bei doppelter Belegung ist das Außenpaar durch die Gerade bestimmt.

Bei drei Punkten haben die drei $H$-Projektionen von $z_{\omega,P}$ alle nichtnulligen letzten Faktor proportional zu $h_\omega$. Denn die drei Punktquadrate sind unabhängig und der Pfad hat in der Projektion Rang drei. Würde ein Leitanteil nach $\rho$ verschwinden, so könnte er nur rein ergänzend sein. Für den Leitkoeffizienten konkret sind aber die drei Interpolationsgewichte bei $a$ alle nichtnull, da $a$ nach FE kein Blockpunkt ist. Dies gilt auch auf $L_0$.

An einem Punkt von $E$ können höchstens zwei andere verschiedene Rohgeraden markieren, da ihre Außenpaare disjunkt sein müssen. Ist $E$ einfach belegt, wähle in (10) eine Nichtnullrelation, die diese Stelle auslässt. Wegen der Unabhängigkeit der beiden verschiedenen $H$-Richtungen an jedem Schnittpunkt können nur noch Koeffizienten zu einer etwaigen Doppelbelegung von $L_0$ übrig sein. Die beiden Pfade dort haben dieselben drei Trägerpunkte.

Eine Relation nur zwischen den beiden Stellen in (10) macht ihre Leitanteile an allen drei Punkten proportional. Blocktreue von $T,N$ macht dann auch ihre ganzen projizierten Pfadkoeffizienten an jedem Punkt proportional mit demselben lokalen Faktor. Nach Weglassen der Ergänzung sind diese drei Koeffizienten die Koeffizienten der Lagrange-Quadrik des jeweiligen Punktes im jeweiligen Rahmen. Damit stimmen für jeden Punkt die beiden übrigen Parameterwurzeln als ungeordnetes Paar überein. Durch Schneiden zweier solcher Paare stimmen alle drei Parameterpunkte einzeln überein. Die beiden projektiven Rahmen sind daher gleich. Nach Angleichung der Rahmen und der $h_\omega$ sind die lokalen Faktoren sämtlich eins, denn die projizierten $H$-Pfade sind gleich und nichtnullig. Summieren ergibt identische Pfade, entgegen Regel 2.

Bei doppelt belegtem $E=L_0$ gilt dagegen an jedem seiner Blockpunkte $d_P\le2$ nach Regel 1 und der Außenpaarzählung. Insbesondere ist $\rho$ dort injektiv, da der Block von den anderen markierenden Geraden mit unabhängigen $H$-Richtungen aufgespannt wird. Es gibt höchstens vier Blockpunkte auf $E$, denn außen werden mindestens zehn Dimensionen benötigt und auf $E$ hat jeder Punkt Dimension mindestens zwei. In $X_E$ hat also der Unterraum mit $H$-Projektionen blockweise in Richtung $n_0^{[2]}$ Dimension höchstens vier. Die beiden ganzen Pfade darin spannen aber mindestens fünf Dimensionen. Nach Projektion liefern sie dieselben drei unabhängigen Koeffizienten in gemeinsamen binären Koordinaten, und ihre Differenz $P\otimes(0,(G_1-G_2)(P))$ spannt die zwei reinen Ergänzungsrichtungen entlang $E$. Widerspruch.

### 7.5 Der letzte Fall bei Geradenlage

**Hergeleitet.** Nun gibt es keine Ausnahme mehr und auch $L_0$ trägt, falls es vorkommt, höchstens drei Blockpunkte, denn $d_{L_0}<8$ und jeder Punkt kostet mindestens zwei Dimensionen. Alle Träger sind Dreiermengen. Es gibt höchstens neun Blockpunkte und wegen mindestens zehn verschiedener Dreiermengen mit paarweise höchstens einem gemeinsamen Punkt mindestens neun ($\binom82<30$). Folglich gibt es acht Zweierblöcke und einen Dreierblock.

Eine doppelte Rohgerade ist unmöglich. Bei unterschiedlichen Trägermengen auf ihr wäre die Vereinigung mindestens vierpunktig. Bei gleichen Trägern enthält die Summe der drei Blöcke wie in §7.4 einen zweidimensionalen reinen Ergänzungsraum. Wegen der Unabhängigkeit der drei Punktquadrate ist der Kern von $\rho$ auf dieser Summe die direkte Summe der lokalen Kerne. Mindestens zwei der drei Blöcke müssten einen Kern haben. Nach Regel 1 spannen aber an jedem solchen Punkt schon die anderen Geraden den Block, und ihre $H$-Richtungen sind paarweise unabhängig. Ein lokaler Kern braucht daher einen Dreierblock. Davon gibt es nur einen.

Die elf verschiedenen Dreiermengen verbrauchen 33 von 36 Punktpaaren. Jeder Punkt liegt auf höchstens vier der Mengen, der Dreierblock nach Regel 1 auf genau vier. Die vier Leitanteile spannen ihn, also ist ihr lokaler Relationsraum eindimensional. In (10) gibt es daher eine nichtnullige Relation, die alle vier Stellen auslässt. Jede markierte Stelle ihres Nichtnullträgers braucht an **jedem** ihrer drei Punkte mindestens zwei weitere Stellen dieses Trägers, denn zwei verschiedene Richtungen sind dort unabhängig. Die sechs weiteren Stellen sind verschieden. Es bleiben genau sieben Stellen, jede trifft jede andere an einem markierten Punkt. Jeder benutzte Punkt hat Multiplizität genau drei, sonst würden mehr als sechs Partner benötigt. Das ergibt sieben Punkte, und alle $\binom72=21$ Paare darauf sind verbraucht. Jede der vier ausgelassenen Mengen müsste nun beide übrigen Punkte enthalten. Sie dürften aber kein Paar teilen. Das schließt die Geradenlage aus.

**Hergeleitet – Reichweite.** In A₁₀ mit $L=17$ bleibt somit allenfalls eine echte Nichtinzidenz. Nach [Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) §§1–3 und [A₁₀ ungerade](chatgpt-a10-ungerade.md) (19) gilt $A_{n_\omega}z_\omega\in D_{\rm op}$ charakteristikfrei, mit $\dim D_{\rm op}=9-u_\Omega$ und $3u_\Omega\ge22$ im generischen Rahmen. Eine Nichtinzidenz verlangt also $u_\Omega=8,\ \dim D_{\rm op}=1$. Der Ausschluss in §7.1–7.5 selbst hängt von dieser letzten Dimensionsrechnung nicht ab.

## 8. Ein Teilfall bei $L=18$ und Lagekarte

### 8.1 Übertragung auf zwei gemischte Relationen

**Hergeleitet.** Auch bei $L=18$ ist in beiden Charakteristikklassen die Geradenlage unter den folgenden Zusatzannahmen ausgeschlossen.

* Die elf $h_\omega$ sind projektiv paarweise verschieden.
* Die beiden Ergänzungsformen $\ell_1,\ell_2$ haben gemeinsamen Nullpunkt $P_*$. Auf keiner Rohgeraden hat $\kappa=\ell_2 F_1-\ell_1 F_2$ eine gemeinsame Nullstelle seiner drei Komponenten, auch nicht über dem algebraischen Abschluss. Die Einschränkungen der Komponenten auf jede Rohgerade spannen einen zweidimensionalen Raum.

**Hergeleitet aus den übernommenen Eingängen** AF (8), (13), (29) und [Operatorstarrheit II §3](claude/chatgpt-globale-operatorstarrheit.md). Die Rohgeraden meiden dann $P_*$, und alle $h_\omega$ auf einer solchen Geraden gehören zum konstanten Kern der eingeschränkten Kubiken. Also sind die Geraden verschieden. Jeder Punktblock wird von mindestens einer Stelle markiert, denn andernfalls ergäbe ein Blockfunktional einen auf einem Punkt getragenen Vektor von $S$. Damit ist jeder Blockpunkt regulär und $d_P\le2$. Es gibt keinen Geradenträger in $S$, weil ein gemeinsamer Linearfaktor von $\kappa$ jede Rohgerade in einer gemeinsamen Nullstelle träfe. Die Regeln über das Weglassen einer Geraden und (10) gelten wieder, direkt mit den Beweisen aus §7.1.

**Hergeleitet.** Für eine Ausnahme im Sinn von §7.2 kostet die Querprojektion nun sechs Dimensionen. Tatsächlich liegen die beiden Querkoordinaten am Punkt $P$ bis auf einen Faktor in Richtung $(c_2(P),-c_1(P))$ für die zwei nach Basiswahl verbleibenden teilerfremden binären Kubiken. Ihre quadratischen Vielfachen spannen alle sechs binären Quintiken, weil es keine Syzygie mit quadratischen Koeffizienten gibt. Die Aufhebung einer nichttrivialen Querkomponente erfordert mindestens sieben Punkte. Wie in (11) folgt $d_E\ge9$. Auf allen anderen Geraden sind die Pfade rein und haben genau drei Trägerpunkte. Außerhalb der Ausnahmen hat jeder Block Dimension zwei, da verschiedene markierende Geraden dort verschiedene Richtungen geben und jede einzelne weggelassen werden kann.

Drei Ausnahmen würden mindestens $27-3\cdot2=21$ Dimensionen kosten. Bei zwei Ausnahmen bliebe höchstens ein Außenpunkt, durch den alle neun übrigen Geraden gehen müssten. Dort könnten höchstens vier Stellen markieren. Denn an einem regulären Punkt $P$ ist die Ergänzung linear durch $h$ bestimmt, und die unabhängigen Quotientenklassen der durchlaufenden Geraden kommen aus $(A/FP)\otimes\ker\kappa(P)$ der Dimension vier, wie in [Dreipunkt-Kern §1.1](chatgpt-a10-dreipunkt-kern.md). Bei einer Ausnahme bleiben höchstens fünf Außenpunkte, also greift §7.4 mit zehn verschiedenen Außenpaaren und paarweise verschiedenen $h$. Ohne Ausnahme wäre 19 eine Summe von Zweien.

Insbesondere bleibt im gemischten Fall mit Geradenlage mindestens eine der folgenden Abweichungen erforderlich. Zwei $h$-Richtungen stimmen überein, eine Rohgerade trifft die gemeinsame Nullmenge der Kubiken oder der Spann der eingeschränkten Kubiken hat Dimension höchstens eins. Dass der Spann höchstens zwei ist, folgt stets aus der binären Identität und $h_\omega\ne0$.

### 8.2 Was bleibt

**Übernommen.** Die Ausgangsliste ist [Restprofile §10](chatgpt-restprofile-9-11.md) einschließlich der dort gesondert bezeichneten älteren Ausschlüsse bei $2\ne0$. Für A₉ siehe [Paket O](../steigung-150-31/lean/paket-a9-o/bericht-a9-o.md). Die oberen Schranken 50 und 55 sowie die Einordnung von Yang + 1 übernehme ich aus dem Auftrag.

| Profil | Hergeleitet in diesem Bericht | Offen nach diesen Schritten |
|---|---|---|
| B₁₀ in Charakteristik zwei | §§1–5 schließen alle $u$ aus, ohne Hilfstupelzählung | kein Zweig unter den Eingängen |
| A₁₀, $L=17$, nur Charakteristik zwei | §7 schließt die gesamte Geradenlage aus | $u_\Omega=8$ mit echter Nichtinzidenz |
| A₁₀, $L=18$, alle Körper | §6 beseitigt größere reine Träger, §8.1 einen Teil der unreinen und reinen Konfigurationen | Ausnahmen aus §8.1 und echte Nichtinzidenz, soweit die älteren Chart-Ausschlüsse nicht greifen |
| B₁₁ in Charakteristik zwei | §§3–5 beschränken den Rest auf $u=1,k=8,\dim HP_2=12$ mit zerfallender Quartik | Verträglichkeit der Parametergeraden mit dieser Quartik und den tatsächlichen $Y$-Daten |

**Offen.** Für $m=11$ bleiben außerdem A₁₁ und E₁₁, in Charakteristik zwei auch C₁₁, jeweils mit den Einschränkungen des [Auftrags](auftrag-codex-astra-a10-a11.md). Der A-Zweig hat zwei Ergänzungskoordinaten und zwölf Stellen bei 21 Blockdimensionen. Insbesondere erzwingt die Unabhängigkeit von $p,q$ allein kein $h_\omega\ne0$ mehr. Die Kostenrechnung aus §7 ist nicht unverändert anwendbar. Bei E₁₁ fehlt das $h$ in $W$ aus (1), bei C₁₁ fehlen $g=0$ und damit unsere Schranke zwei für $\dim\mathcal L$.

**Vermutet – Aufwand.** Für $m=10$ schätze ich drei bis fünf weitere Angriffsrunden, mit erheblicher Unsicherheit und ohne Garantie eines Abschlusses. Eine Runde würde ich der Nichtinzidenz im Frobeniuszweig widmen. Dort kann die gemeinsame Defektgerade an vielen Punkten eine der beiden lokalen Richtungen ersetzen, sodass die untere Schranke zwei für die Blockdimension außerhalb der Ausnahmen fehlt. Für den gemischten Zweig würde ich zunächst den Rang der Querprojektion bei gemeinsamen Nullstellen und die Doppelbelegungen getrennt behandeln, dann die Kopplung mit dem Defekt. Für $m=11$ rechne ich mit mindestens drei zusätzlichen Runden, solange kein gemeinsamer Ansatz für die übrigen Profile vorliegt. Gegenlesung und Lean-Übertragung sind in diesen Schätzungen nicht enthalten.

### 8.3 Rechenkontrolle und Grenzen

**Hergeleitet, endliche Kontrollen.** Das Skript läuft im Ordner dieses Berichts mit Python 3.

```sh
python3 codex-astra-a10-a11/check.py
```

Das [Skript](codex-astra-a10-a11/check.py) kontrolliert (4), (5) lokal über dem Zweierkörper (512 Belegungen, zusätzlich 4096 für die Spur), die vier Dimensionstabellen aus §5 und den letzten kombinatorischen Schritt von §7.5. Für diesen Schritt fixiert es eine aktive Dreiermenge auf neun Punkten. An jedem ihrer Punkte wählt es zwei disjunkte Paare unter den sechs anderen Punkten, ohne Paarwiederholung. Nach dem Mindestgrad drei an jedem benutzten Punkt bleiben 90 beschriftete Belegungen. Keine lässt sich auch nur durch zwei paarverträgliche Dreiermengen ergänzen. Das prüft einzelne Rechnungen. Der allgemeine Körperschluss steht in der Prosa. Keine Suche nach vollständigen Verfahren, kein Lean-Lauf, keine unabhängige Gegenlesung, keine Fremdmodelle oder Subagenten.
