Außerhalb der Stufen, ungeprüft, kein Status.

# Grad 2: Zwei Ergänzungsversuche und eine notwendige Quartik- und Mischrangbedingung

## 0. Ergebnis zuerst

**hergeleitet.** Keine Zerlegung von ⟨4,2,10⟩ mit 62 Produkten gefunden. Die direkte Veronese-Fortsetzung der Grad-1-Konstruktion mit einer von der generischen inneren Variablen unabhängigen Identifikation des rechten Raums mit dem Raum der Quadriken ist unmöglich. Dies ist ein Widerspruch zur vollen gemischten Brent-Injektivität, kein bloßer Nichtfund in einer Suche.

**hergeleitet.** Für eine beliebige Ergänzung des Grad-2-Modells (auch mit einem bewegten rechten Basiswechsel) ergibt sich außerdem eine notwendige Bedingung, die in Fables erster Familie allein nicht enthalten ist. Schreibe $P=\operatorname{ev}(\mathcal P_3)$, $\mathcal K=\ker\mathcal W$, $A=\operatorname{ev}(\mathcal P_1)$ nach der üblichen doppelten diagonalen Normierung. Sei $M:X\otimes Y\to\mathcal P_3$ die gewöhnliche Polynommultiplikation, $L=\ker M$ (Dimension 20). Die Ausgabe wird in $X\otimes Y$ identifiziert. Dann muss gelten:

$$\boxed{L\subseteq\mathcal W(A\odot\mathcal K),\qquad 20\le\dim\mathcal W(A\odot\mathcal K)\le21.}$$

Daraus folgen, mit $P_4=\operatorname{ev}(\mathcal P_4)$:

- $\dim P_4\ge34$: höchstens eine unabhängige Quartikrelation auf der Punktliste; Unisolvenz bis Grad 3 allein reicht nicht.
- $14\le\dim\mathcal W(P_4)\le15$ und $\dim(\mathcal K\cap P_4)\le21$. Der Kern darf nicht vollständig im Quartikraum liegen.
- Beide zusätzlichen Dimensionen von $\mathcal K/P$ müssen bereits durch die gemischte Summe für **eine einzige** normierende linke Richtung erzeugt werden. Dies gilt für jede koordinatenweise nichtverschwindende normierende Richtung, nicht nur für eine speziell gewählte.
- Der konstante Raum der drei Nullkoeffizienten einer echten linearen Brent-Pencil muss exakt Dimension 22 haben; der gemischte Koeffizient muss ihn direkt zu Dimension 62 ergänzen (§5).

**hergeleitet.** Die Bedingung schließt beispielsweise eine bis Grad 3 unisolvente Punktliste auf einem abgeschnittenen 4×4×4-Gitter aus, selbst wenn man an einem einzelnen Schnitt die zweite Familie frei wählen dürfte. Es handelt sich also um eine echte zusätzliche Restriktion der zweiten Familie auf Fables Modellklasse, nicht lediglich um die schon bekannte Tatsache, dass das Modell ursprünglich kein $W$ hat.

**offen.** Diese Restriktionen schließen **nicht** jede Grad-2-Punktliste aus. Insbesondere ergibt sich aus der neuen Zählung kein Widerspruch im Fall eines Quartikraums der Dimension 35 mit zwei geeigneten zusätzlichen Kerndimensionen. Der bewegte Identifikationsisomorphismus bleibt das zentrale Hindernis. Gemäß der Abbruchregel nach den zwei unten beschriebenen Ansätzen kein dritter Angriff, keine unstrukturierte Computersuche, keine Folgerung für den Tensorrang dieses oder anderer Formate. Kein Anspruch auf die endgültige fehlende Bedingung aus Fables §3.7.

## 1. Lesestand, Notation und Eingänge

**übernommen (Quelle: Auftrag, GitHub-Mergediff).** Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`1c22d31704cb1df7ef8efb4aabf45ac9ae0ee877`](https://github.com/Justus42/matmul-rank-n2m/commit/1c22d31704cb1df7ef8efb4aabf45ac9ae0ee877), Merge von PR #1190. Die Auftragsdatei wird in diesem Diff neu angelegt (`@@ -0,0 +1,16 @@`), also der geforderte erste Lesestand auf main. Nur gelesen; keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

**übernommen (Quelle: Dateien am genannten Lesestand).** Gelesen:

- [Auftrag `erkundung/n2n/auftrag-chatgpt-grad-zwei.md`](https://github.com/Justus42/matmul-rank-n2m/blob/1c22d31704cb1df7ef8efb4aabf45ac9ae0ee877/erkundung/n2n/auftrag-chatgpt-grad-zwei.md), vollständig.
- [`erkundung/n2n/chatgpt-zweite-familie.md`](https://github.com/Justus42/matmul-rank-n2m/blob/1c22d31704cb1df7ef8efb4aabf45ac9ae0ee877/erkundung/n2n/chatgpt-zweite-familie.md), vollständig; insbesondere §§2–4 für die bewegten Grad-1-Zeilen und die diagonale Normierung.
- [`erkundung/n2n/begleitchat-lesenotiz-zweite-familie.md`](https://github.com/Justus42/matmul-rank-n2m/blob/1c22d31704cb1df7ef8efb4aabf45ac9ae0ee877/erkundung/n2n/begleitchat-lesenotiz-zweite-familie.md), vollständig.
- [`erkundung/fable-grundfragen.md`](https://github.com/Justus42/matmul-rank-n2m/blob/1c22d31704cb1df7ef8efb4aabf45ac9ae0ee877/erkundung/fable-grundfragen.md), §3.6.

**übernommen (Quelle: Grad-1-Bericht §§3–4, Fable §3.6).** Für Grad 2 sind $n=4,m=10,r=62$. Über $F=K(z)$ werden die ursprünglichen, bezüglich $z$ linearen Pencils als $a(x)$ und $b(y)$ geschrieben, ihre tatsächlichen Ableitungsfamilien als $\dot a(x)$ und $\dot b(y)$; $W$ ist konstant über $K$. Es gelten

$$\begin{aligned}
W(a(x)\odot b(y))&=0,\\
W(\dot a(x)\odot b(y))&=x\otimes y,\\
W(a(x)\odot\dot b(y))&=-x\otimes y,\\
W(\dot a(x)\odot\dot b(y))&=0.
\end{aligned}\tag{B4}$$

Insbesondere ist $W$ surjektiv und $\dim\ker W=22$. Fables Modell verlangt nach diagonaler Normierung und Basisidentifikation die gemeinsamen Auswertungsräume $\mathcal P_1,\mathcal P_2$ in drei Variablen; $P=\operatorname{ev}(\mathcal P_3)$ ist 20-dimensional. Sein Sternprofil lautet $(\rho,l,h,s)=(6,10,15,4)$, $\delta=0$, $\lambda=2$. $\mathcal P_j$ bezeichnet stets den Raum der Polynome vom Grad höchstens $j$. $S_j$ bezeichnet die homogenen Formen vom Grad $j$ in drei Variablen. Der gemeinsame Kern des Sterns wird hier nicht mit dem Ausgabekern $\mathcal K$ verwechselt.

**hergeleitet.** In homogenen Koordinaten ist die Modellbedingung äquivalent dazu, dass die rechte projektive Zeile in der durch eine gemeinsame Identifikation $J(z):\operatorname{Sym}^2 X\to Y$ gegebenen Koordinatisierung die quadratische Veronese-Auswertung der linken projektiven Zeile ist. Präziser: Für jede Produktkoordinate $t$ existiert $\mu_t(z)\ne0$ mit

$$ b_t(J(z)(xx'))=\mu_t(z)a_t(x)a_t(x')\qquad(x,x'\in X).\tag{V}$$

Dabei steht $xx'$ für das Produkt im symmetrischen Polynomraum, nicht für einen normierten symmetrischen Tensor mit Faktoren $1/2$. Dies gilt auch in Charakteristik 2. Die Homogenisierung erfolgt mit der normierenden linken Form als erster Koordinate. Ein bewegter linker Basiswechsel kann in $J(z)$ absorbiert werden; $X$ darf in ursprünglichen konstanten Koordinaten bleiben. Alle $a_t,b_t$ sind nichtnull, wie für das Modell mit invertierbaren diagonalen Normierungsvektoren verlangt. $J(z)$ darf eine beliebige invertierbare rationale Matrix über $F$ sein. Die Zusatzannahme $J(z)=J_0$ konstant ist **nicht** Teil von Fables Modell und wird ausschließlich im ersten Ansatz gemacht.

## 2. Ansatz 1: direkte Veronese-Hebung der bewegten Grad-1-Zeilen

**übernommen (Quelle: Grad-1-Bericht §§2–4).** Bei Grad 1 war die bewegte Zeile $f_i(z)e_i^*+f_j(z)e_j^*$ zugleich die linke und (bis auf Skalierung) rechte projektive Zeile. Beide ursprünglichen Pencils konnten daher linear sein. Statische Zeilen und eine bewegte Zeile trennten die symmetrischen und die orientierten Ausgaben.

**hergeleitet. Lemma 1 (keine direkte quadratische Hebung mit festem Rahmen).** Eine Ergänzung von (V) mit $J(z)=J_0$ über dem Konstantenkörper ist unmöglich, und zwar bei jeder Punktliste des verlangten Grad-2-Modells und in jeder Charakteristik.

**hergeleitet. Beweis.** Angenommen, eine linke Zeile ist echt projektiv bewegt. Ihre beiden konstanten Koeffizientenformen sind dann unabhängig; mittels eines konstanten Basiswechsels und gegebenenfalls einer Umbenennung der Basisvektoren hat sie zwei Koordinaten $1,z$ und die übrigen null. Ihre quadratische Veronese-Zeile enthält damit die drei Koordinaten $1,z,z^2$. Ist $J_0$ konstant, müsste die entsprechende ursprüngliche rechte Zeile nach einem konstanten Basiswechsel und einer einzigen gemeinsamen rationalen Skalierung diese drei Koordinaten besitzen. Das ist mit einer linearen Pencil unvereinbar: Drei Funktionen $\mu,\mu z,\mu z^2$ mit $\mu\ne0$ sind über dem Konstantenkörper linear unabhängig, wohingegen der Raum der Polynome vom Grad höchstens 1 nur Dimension 2 hat. Dieses Argument benutzt weder Division durch 2 noch die Ableitung eines Quadrats. Eine projektiv bewegte linke Zeile ist also unmöglich.

**hergeleitet.** Folglich sind in jeder Koordinate die zwei linken Koeffizientenformen proportional. Es gibt einen Diagonalvektor $c\in F^r$ mit $\dot a(x)=c\odot a(x)$ für alle $x$. Dann faktorisiert die gemischte Produktfamilie über den ersten Produktraum:

$$\operatorname{span}_{x,y}\{\dot a(x)\odot b(y)\}=c\odot\operatorname{span}_{x,y}\{a(x)\odot b(y)\}.$$

Der Raum rechts hat Dimension höchstens 20; die zweite Gleichung von (B4) verlangt aber Rang 40 nach Anwendung von $W$. Widerspruch. □

**hergeleitet.** Die genaue nicht erfüllbare Bedingung der direkten Fortsetzung ist also $W(\dot a(x)\odot b(y))=x\otimes y$ auf dem gesamten $X\otimes Y$. Ein bloßes quadratisches Ersetzen der rechten Grad-1-Zeile kann diese Gleichung nicht erfüllen: Entweder ist die rechte Pencil nicht linear, oder alle linken Zeilen sind projektiv statisch und die Mischrangdimension fällt auf höchstens 20.

**offen.** Der Beweis darf nicht auf bewegte $J(z)$ übertragen werden. Eine $z$-abhängige Koordinatisierung der rechten Quadriken kann prinzipiell die quadratische Bewegung einzelner Zeilen mit einer ursprünglichen linearen Pencil verträglich machen. Damit endet Ansatz 1; kein Ausschluss des allgemeinen Modells.

## 3. Ansatz 2: die gemischten Syzygien als Ausgangsbedingung am Ausgabekern

### 3.1 Normierung und eine Einbettung des gesamten Syzygienraums

**hergeleitet.** Hier werden zunächst nur drei der vier Gleichungen (B4) an einem Schnitt benutzt; wir setzen keine konstante Identifikation und keine explizite Form für die zweite Familie voraus. Wähle $x_0$ als normierende Richtung mit koordinatenweise nichtnull $u=a(x_0)$ und den rechten Vektor $y_0=J(x_0^2)$ mit koordinatenweise nichtnull $v=b(y_0)$. Nach Multiplikation der Produktkoordinaten mit $u\odot v$ und Identifikation der Ausgabe über $J$ schreiben wir $\mathcal W$ für den normierten Ausgabefaktor. Dieser muss nicht konstant bezüglich $z$ sein. Identifiziere $X=\mathcal P_1$ mit der Basis $(1,T_1,T_2,T_3)$, $x_0=1$, und $Y=\mathcal P_2$. Sei $q_i=\operatorname{ev}(T_i)$ ($i=1,2,3$), $q_0=1$.

**hergeleitet.** Schreibe $b_f=\operatorname{ev}(f)$ für $f\in\mathcal P_2$, $c_i=\dot a(x_i)\oslash u$ und $d_f=\dot b(J(f^{\mathrm{hom}}))\oslash v$ für die mitnormierten ursprünglichen Ableitungsdaten (hier ist $f^{\mathrm{hom}}$ die Homogenisierung in den gewählten linken Koordinaten). Insbesondere sind dies nicht die Ableitungen der normierten Familien. Die vier Gleichungen lauten jetzt

$$\begin{aligned}
\mathcal W(q_i\odot b_f)&=0,&\mathcal W(c_i\odot b_f)&=x_i\otimes f,\\
\mathcal W(q_i\odot d_f)&=-x_i\otimes f,&\mathcal W(c_i\odot d_f)&=0.
\end{aligned}\tag{N4}$$

In der folgenden Rechnung wird das Symbol $\odot$ bei Produkten der Koordinatenvektoren unterdrückt. $\mathcal K=\ker\mathcal W$ enthält $P=\operatorname{ev}(\mathcal P_3)$, und $\dim\mathcal K/P=2$. Definiere die lineare gemischte Summe

$$E(f)=d_f+c_0 b_f\in\mathcal K.\tag{E}$$

Das folgt aus den gemischten Gleichungen für $x_0$, weil $q_0=1$.

**hergeleitet. Satz 2 (vollständige Syzygieneinbettung).** Sei

$$M:X\otimes\mathcal P_2\longrightarrow\mathcal P_3,\quad x\otimes f\longmapsto xf,$$

und $L=\ker M$. Dann enthält $\mathcal W(A\odot\mathcal K)$ den gesamten Raum $L$. Genauer: Die lineare Abbildung

$$\Theta:L\to F^r,\qquad \sum_{i=0}^3x_i\otimes f_i\longmapsto\sum_{i=0}^3q_i E(f_i)$$

erfüllt $\mathcal W\Theta=-\operatorname{id}_L$.

**hergeleitet. Beweis.** Polynommultiplikation $M$ ist surjektiv (jedes Monom vom Grad höchstens 3 zerfällt als Produkt vom Grad höchstens 1 und höchstens 2), also $\dim L=4\cdot10-20=20$. Für ein Element von $L$ gilt $\sum_i q_i b_{f_i}=0$ komponentenweise. Mit (E) und (N4) folgt

$$\begin{aligned}
\mathcal W\left(\sum_i q_i E(f_i)\right)
&=\sum_i \mathcal W(q_i d_{f_i})+\mathcal W\left(c_0\sum_i q_i b_{f_i}\right)\\
&=-\sum_i x_i\otimes f_i.
\end{aligned}$$

Jede der 20 unabhängigen Produktsyzygien wird durch die gemischten Gleichungen in eine unabhängige Ausgaberichtung zurückgewonnen. □

**hergeleitet.** Die Aussage gilt auch für jeden Zwischenraum $K_0$ mit $P+E(Y)\subseteq K_0\subseteq\mathcal K$, indem man $\mathcal K$ im Ziel von $\Theta$ durch $K_0$ ersetzt. Genau dies wird im nächsten Schritt benutzt. Weder die vierte Nullgleichung noch die tatsächliche Ableitbarkeit war für Satz 2 erforderlich. Somit gilt die Hürde sogar für eine statische Ergänzung von (N4).

### 3.2 Quartikbudget und die zwei unvermeidlichen Zusatzrichtungen

**hergeleitet.** Wähle $K_0=P+E(Y)$ und $k=\dim K_0/P\le2$. Dann gilt

$$A\odot P=P_4=\operatorname{ev}(\mathcal P_4),\qquad\dim P_4/P\le15,$$

weil der neue homogene Grad 4 in drei Variablen genau $\binom{6}{2}=15$ Monome hat. Seien $g_1,\ldots,g_k$ Ergänzungsvektoren von $P$ zu $K_0$. Produkte mit $q_0=1$ liegen bereits im Ausgabekern. Folglich ist

$$\mathcal W(A\odot K_0)=\mathcal W(P_4)+\operatorname{span}\{\mathcal W(q_i g_j):1\le i\le3,1\le j\le k\}.$$

Satz 2 liefert die notwendige Ungleichung

$$\boxed{20\le\dim\mathcal W(P_4)+3k\le15+3k.}\tag{Q4}$$

Weil $k\le2$, muss $k=2$ gelten (mit nur einer Zusatzdimension wäre die rechte Seite höchstens 18). Somit $P+E(Y)=\mathcal K$, und $f\mapsto E(f)\bmod P$ hat Rang genau 2. Dies ist eine neue Bedingung an die **gemischte Summe** in (E), nicht an die einzelnen Sternoperatoren.

**hergeleitet.** Daraus ergeben sich die weiteren notwendigen Bedingungen

$$\begin{aligned}
14&\le\dim\mathcal W(P_4)\le15,\\
34&\le\dim P_4\le35,\\
0&\le\dim(\mathcal K\cap P_4)/P\le1,\\
20&\le\dim\mathcal W(A\odot\mathcal K)\le21.
\end{aligned}\tag{Q4+}$$

Für die dritte Zeile benutzt man $\dim(\mathcal K\cap P_4)=\dim P_4-\dim\mathcal W(P_4)\le35-14=21$. Wenn $\dim P_4=34$, gilt sogar $\mathcal K\cap P_4=P$. Ist $\dim P_4=35$, kann höchstens eine der zwei zusätzlichen Kerndimensionen quartisch sein. Insbesondere scheitert jeder Ansatz $\mathcal K\subseteq P_4$ (dann wäre der Quartikbildrang höchstens 13). Auch jede Punktliste mit mindestens zwei unabhängigen Relationen vom Grad höchstens 4 scheitert, unabhängig von der Wahl der beiden zusätzlichen Nullrichtungen.

**hergeleitet.** Die sechs Vektoren $\mathcal W(q_i g_j)$ müssen modulo $\mathcal W(P_4)$ mindestens fünf Dimensionen erzeugen. Falls zwei unabhängige lineare Relationen zwischen den sechs Produkten $q_i g_j$ modulo $P_4+\mathcal K$ existieren, ist eine Ergänzung ausgeschlossen: Der Mischrang 20 wäre mit höchstens $15+4=19$ nicht erreichbar. Falls $\dim\mathcal W(P_4)=14$, sind sogar alle sechs Klassen unabhängig. Die Multiplikation mit $A$ induziert deshalb eine besonders straffe Abbildung

$$\bigl(A/F1\bigr)\otimes(\mathcal K/P)\longrightarrow F^r/(P_4+\mathcal K),$$

deren Rang mindestens 5 sein muss. Sie ist wohldefiniert, weil $A P\subset P_4$ und $1\cdot\mathcal K\subset\mathcal K$. Dies ist eine direkt an einem Kandidatenraum ohne Kenntnis der gemischten Ausgabe nachprüfbare Hürde.

**hergeleitet.** Noch eine outputseitige Formulierung: Da $L\subseteq\mathcal W(A\odot\mathcal K)$ und $\dim L=20$, hat

$$\boxed{\operatorname{rk}\bigl(M\circ\mathcal W\vert_{A\odot\mathcal K}\bigr)\le1.}\tag{Qsym}$$

Alle 20 antisymmetrischen bzw. produktsyzygetischen Ausgaberichtungen müssen erscheinen; nach Weiterabbildung auf den kubischen Polynomraum bleibt dagegen höchstens eine weitere Dimension. $M$ ist hier die volle Polynommultiplikation, nicht bloß eine Symmetrisierung zweier Indizes.

### 3.3 Konkrete ausgeschlossene Klasse von Punktlisten

**hergeleitet.** Über $\mathbb Q$ (oder einem Körper mit vier verschiedenen Skalaren) betrachte das Gitter $\{0,1,2,3\}^3$, über $\mathbb Q$ mit den zwei Punkten $(3,3,3)$ und $(3,3,2)$ entfernt, sodass genau 62 Punkte verbleiben. Der Raum $\mathcal P_3$ wertet injektiv aus: Die 20 Punkte mit nichtnegativen ganzzahligen Koordinaten und Koordinatensumme höchstens 3 liegen sämtlich in der Liste. Für diese Punkte bilden die Newton-Produkte

$$N_{abc}(T)=\prod_{i=0}^{a-1}(T_1-i)\prod_{j=0}^{b-1}(T_2-j)\prod_{k=0}^{c-1}(T_3-k),\qquad a+b+c\le3,$$

eine Dreiecksmatrix bei Ordnung nach Gesamtsumme, mit Nichtnull-Diagonale $a!b!c!$ über $\mathbb Q$. Damit ist die Unisolvenz bis Grad 3 exakt bewiesen. Andererseits verschwinden auf allen 62 Punkten die drei unabhängigen Quartiken $\prod_{j=0}^3(T_i-j)$, $i=1,2,3$. Also $\dim P_4\le32$. Das verletzt (Q4+) bereits unabhängig von $W$ und unabhängig von einer konstanten oder bewegten Basis. Hier ist keine exakte Rangberechnung per Software nötig.

**hergeleitet.** Dieses Beispiel ist eine Illustration der Reichweite von (Q4), keine Behauptung, dass Fable gerade diese Punkte gewählt hat. Fables Definition lässt auch bis Grad 4 unisolvente Punktlisten zu; solche werden durch die reine Quartikzählung nicht ausgeschlossen. Für Punktlisten auf einem beliebigen Paar unabhängiger Quartiken gilt derselbe Ausschluss, sofern die übrige Modellbedingung erfüllt ist.

### 3.4 Zusätzlicher Test auf die Bewegungsstruktur echter Pencils

**hergeleitet.** Bei einem echten generischen Schnitt kann man $x_0,x_1,x_2,x_3$ als konstante linke Basis wählen. Es gilt $c_i=\partial_z q_i+c_0 q_i$, auch wenn die rechte Identifikation bewegt ist. Für eine Produktsyzygie $\sum_i x_i\otimes f_i\in L$ ergibt die zweite gemischte Gleichung

$$\sum_i x_i\otimes f_i=\mathcal W\left(\sum_i (\partial_z q_i)b_{f_i}\right),\tag{Vel}$$

weil der Term mit $c_0$ verschwindet. Bei identischen projektiven Punkten (Gleichheit über $K(z)$) sind auch die normierten Ableitungen identisch; solche Koordinaten bilden eine Punktklasse. Definiere für jede Klasse $p$ die aggregierte Ausgabespalte $w_p=\mathcal W(\mathbf1_p)$, wobei $\mathbf1_p$ der Indikatorvektor der Klasse ist. Auf der rechten Seite von (Vel) treten nur diese aggregierten Spalten auf. Statische Punktklassen tragen nichts bei. Deshalb müssen die Spalten der projektiv bewegten Punktklassen gemeinsam mindestens Rang 20 haben und insbesondere mindestens 20 solche Klassen existieren. Eine bloße Vervielfachung derselben bewegten Zeile hilft nicht.

**hergeleitet.** Man kann sogar jede gemeinsame infinitesimale projektive Bewegung abziehen: Für eine lineare Abbildung $G:X\to X$ setze

$$v_i^G(p)=q_{Gx_i}(p)-q_i(p)q_{Gx_0}(p),\qquad q_x=\operatorname{ev}(x).$$

Für $\sum_i x_i\otimes f_i\in L$ ist $\sum_i v_i^G b_{f_i}=\sum_i q_{Gx_i}b_{f_i}\in P$ und wird von $\mathcal W$ annihiliert. Also gilt (Vel) unverändert mit $\partial_z q_i-v_i^G$ statt $\partial_z q_i$. Für jedes $G$ müssen mindestens 20 Punktklassen von dieser gemeinsamen Bewegung abweichen; ihre aggregierten Ausgabespalten müssen $L$ im Spann enthalten. Dieser Test schließt auch einen bewegten Punktansatz aus, dessen gesamte Bewegung nur aus einer gemeinsamen projektiven Koordinatentransformation besteht. Das ist stärker als die Feststellung, dass alle Punkte statisch sein dürfen oder nicht: Die echte Bewegung muss relativ sein. Es handelt sich um eine weitere notwendige Bedingung desselben zweiten Ansatzes, nicht um eine Suche nach neuen Formaten.

## 4. Wo Ansatz 2 endet

**hergeleitet.** Für jede invertierbare normierende linke Richtung gilt der Beweis der §§3.1–3.2 nach entsprechender Homogenisierung und diagonaler Normierung. Insbesondere muss die gemischte Summe für diese Richtung beide zusätzlichen Kerndimensionen erzeugen. Bei echten Pencils ist sie die mitnormierte Ableitung des ursprünglichen Produktvektors $a(x_0)b(y)$ bei festem Argument (nicht die Ableitung des normierten Vektors und nicht die Ableitung einer bewegten rechten Basis).

**offen.** Das noch mögliche Budget ist sehr eng, aber nicht leer: $\dim\mathcal W(P_4)=14$ oder 15 und weitere sechs Produktklassen mit Rang 6 oder mindestens 5 können die verlangten 20 Richtungen zahlen. Die Ungleichung $20\le15+6=21$ ist gerade kein Widerspruch. Auch mindestens 20 bewegte Punktklassen sind bei 62 Koordinaten zähltheoretisch möglich. Es wurde weder ein zulässiger Punkt- und Kernkandidat konstruiert, der alle diese Bedingungen erfüllt, noch bewiesen, dass dies unmöglich ist. Die volle vierte Gleichung in (N4) und die Linearität beider ursprünglichen Pencils bei gemeinsam bewegtem $J(z)$ sind nicht durch diese Bedingungen ersetzt. Sie bleiben zusätzliche Prüflasten.

**offen.** Der verbleibende mathematische Punkt ist damit konkret: Kann ein bewegtes Veronese-Modell (V) mit $\dim P=20$ einen Ausgabekern erzeugen, dessen zwei zusätzlichen Richtungen über $A/F1$ fünf oder sechs neue Ausgaberichtungen erzeugen, während zugleich (Qsym), (Vel), die zweite Nullfamilie und die konstanten Koeffizientenbedingungen aus §5 gelten? Die vorliegende Rechnung reicht nicht, um dies zu entscheiden. Insbesondere ist der Grad-2-Fall nicht als echte asymptotische Barriere bestätigt.

## 5. Exakter linearer Ergänzungstest für einen strukturierten Pencil-Kandidaten

**hergeleitet.** Zur Übergabe ein notwendiger und hinreichender Test, sobald die ursprünglichen Pencils tatsächlich gewählt sind. Schreibe über $K$ in konstanten Basen

$$a(z)=a^{(0)}+z a^{(1)},\qquad b(z)=b^{(0)}+z b^{(1)}.$$

Setze für $i,j\in\{0,1\}$ die linearen Produktmatrizen $B_{ij}:X\otimes Y\to K^{62}$ durch $B_{ij}(x\otimes y)=a^{(i)}(x)\odot b^{(j)}(y)$. Dabei ist der ursprüngliche rechte Eingabefaktor in der inneren Zeilenreihenfolge $(-b^{(1)},b^{(0)})$, entsprechend $v=(-z,1)^T$. Definiere die Nullkoeffizientenmatrix und den gemischten Block

$$N=[B_{00}\mid B_{01}+B_{10}\mid B_{11}],\qquad G=B_{10}.$$

(B4) für alle $z$ ist genau äquivalent zu

$$WN=0,\qquad WG=I_{40}.\tag{Coef}$$

Denn die Nullfamilie $a(z)b(z)$ hat die drei Koeffizienten in $N$, die zweite Nullfamilie ist $B_{11}$, und die gemischten Familien reduzieren sich zu $G$ bzw. $-G$ nach Anwendung von $W$. In Charakteristik 2 gelten die gleichen Formeln mit $-1=1$. Ein solches konstantes $W$ existiert genau dann, wenn

$$\operatorname{rk}[N\mid G]-\operatorname{rk}N=40.\tag{Exact}$$

Notwendigkeit folgt durch Anwenden von $W$ auf eine Relation. Hinreichend: Die 40 Spalten von $G$ sind unabhängig modulo $\operatorname{im}N$; sende sie in ihrer Reihenfolge auf die 40 Ausgabebasisvektoren, sende $\operatorname{im}N$ auf null und erweitere linear. Dies ist eine exakte Rangprüfung über dem Ausgangskörper, keine Zufallsprüfung und keine numerische Toleranz.

**hergeleitet.** Im verlangten Grad-2-Modell ist (Exact) sogar nur mit $\operatorname{rk}N=22$ möglich. Beweis: Nach Körpererweiterung und derselben diagonalen Normierung wie zuvor enthält $\operatorname{im}N$ den gesamten ersten Produktraum $P$ (alle ersten Produkte sind Auswertungen der Pencilkoeffizienten). Es enthält ebenfalls $E(f)$ für jedes $f$, da der unnormierte Vektor $a(x_0)\dot b(y)+\dot a(x_0)b(y)$ die Ableitung der ersten Produktpencil bei konstanten Argumenten ist und daher in der Koeffizientenspanne liegt. Die Argumente dürfen nach dieser bilinearen Identität über $F$ gewählt werden. Aus §3.2 folgt $P+E(Y)=\mathcal K$. Somit ist der normierte Nullkoeffizientenraum bereits ganz $\mathcal K$, und Ränge ändern sich bei der Körpererweiterung nicht. Also muss die exakte Prüfung liefern

$$\boxed{\operatorname{rk}N=22,\qquad\operatorname{rk}[N\mid G]=62.}\tag{Exact62}$$

Bei dieser Gleichheit ist $W$ eindeutig bestimmt. Zur Überprüfung eines Kandidaten kann man 22 unabhängige Spalten von $N$ auswählen, diese mit den 40 Spalten von $G$ zur quadratischen Matrix $S$ ergänzen und $W=[0_{40\times22}\mid I_{40}]S^{-1}$ setzen. Danach müssen zusätzlich alle 8·20=160 Basispaar-Tests der ursprünglichen Matrixmultiplikation exakt bestanden werden, wie im Auftrag verlangt, und der Abgleich der tatsächlichen normierten ersten Produktfamilie mit dem Grad-2-Modell muss separat erfolgen.

**offen.** Es gibt hier keine konkrete Wahl von 62 ursprünglichen Faktoren, die (Exact62) besteht. Insbesondere wird kein $W$ als fertige Zerlegung ausgegeben. Die lineare Prüfung ist als exakt definierter Kandidatenfilter übergeben, nicht als ausgeführter Fund. Die Beweise in §§2–5 sind symbolisch und benötigen keine numerische Suche; für die Gitterillustration wurden die Ränge durch Dreiecks- und Dimensionsargumente bewiesen. Keine Software-Rohausgabe als Nachweis eines Verfahrens, da kein Verfahren gefunden wurde.

## 6. Abbruch und Gegenlesung

**hergeleitet.** Zwei Ansätze bearbeitet: (1) direkte Fortsetzung mit konstantem Veronese-Rahmen, mit Widerspruch zur zweiten Brent-Gleichung; (2) allgemeine gemischte Syzygien und Quartikbudget mit beliebigem bewegtem Rahmen, mit den notwendigen Bedingungen (Q4), (Q4+), (Qsym), (Vel), (Exact62), aber ohne allgemeinen Widerspruch. Abbruch nach den zwei Ansätzen. Der erste widerspricht nicht der Grad-1-Ergänzung: Dort ist die Veronese-Abbildung linear, und der entscheidende Schritt mit den drei unabhängigen Funktionen $1,z,z^2$ entfällt.

**offen.** Empfohlene Gegenlesung: zuerst die Normalisierung in §3.1 und die Syzygienidentität; dann die Quartikdimension und den Übergang von $P+E(Y)$ zu $\mathcal K$; zuletzt die relative Bewegungsbedingung und die konstanten Nullkoeffizienten. Besonders wichtig ist, den Ausschluss einer festen Identifikation nicht mit einem Ausschluss aller bewegten Identifikationen zu verwechseln. Keine unabhängige Gegenlesung, keine Lean-Formalisation und kein Neuheitsabgleich vorgenommen. Keine neue Ranguntergrenze, keine Änderung des Projektstatus.
