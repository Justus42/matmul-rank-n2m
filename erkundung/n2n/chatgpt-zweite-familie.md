Außerhalb der Stufen, ungeprüft, kein Status.

# Zweite Familie: explizite Ergänzung des Polynommodells bei Grad 1

## 0. Ergebnis

**hergeleitet.** **Ja, im Einstiegsfall des Auftrags.** Das abgeschnittene Polynommodell mit Polynomgrad $D=1$ lässt sich zu einem echten generischen Schnitt mit allen vier Brent-Gleichungen ergänzen. Unten steht eine explizite Zerlegung über $\mathbb Q$ mit 15 Produkten für $n=m=3$. Dieselbe Formel liefert mit vier statt drei Richtungen unmittelbar auch den zweiten vorgeschlagenen Einstiegsfall $n=m=4$, $r=26$, und dort **genau das gesuchte Modellprofil** $(\rho,l,h,s)=(3,6,8,1)$, $\delta=0$. Das ist eine Ergänzung des Polynommodells nach der üblichen diagonalen Normierung, nicht nur eine Lösung reduzierter Identitäten.

**hergeleitet.** Die ursprünglichen Pencils sind wirklich linear in der generischen Variablen $z$; der ursprüngliche Ausgabefaktor $W$ ist konstant. Die beiden gemischten Familien liefern für sämtliche $x,y$ exakt $xy^T$ bzw. $-xy^T$. Ihre Injektivität auf $X\otimes Y$ modulo dem Ausgabekern folgt daher direkt. Der normierte erste Produktraum ist in beiden Fällen sogar der gesamte Ausgabekern, und er ist genau der Auswertungsraum der Polynome vom Grad höchstens 2 an den angegebenen Punkten.

**hergeleitet.** Eine exakte Kontrolle über $\mathbb Q$ ergibt 36/36 bestandene Basispaar-Tests für $n=3$ und 64/64 für $n=4$ (Code und unveränderte Ausgabe in §6). Der algebraische Beweis in §3 ist davon unabhängig.

**offen.** Dies bestätigt die Verträglichkeit der vollständigen zweiten Familie mit einem echten Polynommodell bei Grad 1. Es beweist **nicht**, dass die asymptotische Polynombarriere bei wachsendem Grad echt ist. Insbesondere wurde das Modell $n=4$, Polynomgrad 2, $m=10$, $r=62$ nicht ergänzt. Auch die spezielle einvariable Dreifaser-Konstruktion aus der n6-Datei wird hier nicht repariert. Keine neue Ranguntergrenze, kein Neuheitsanspruch für die zugrunde liegende Rechenformel, keine Lean-Formalisation. Gemäß der Abbruchregel endet der Angriff mit der expliziten Ergänzung; die zweite kleine Instanz ist nur eine Spezialisierung derselben Formel.

## 1. Lesestand und Eingänge

**übernommen (Quelle: Auftrag und GitHub-Mergediff).** Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`c82731a157f38786590065798ab6004dde9364ab`](https://github.com/Justus42/matmul-rank-n2m/commit/c82731a157f38786590065798ab6004dde9364ab), Merge von PR #1189. Der Commitdiff führt die Auftragsdatei als neu hinzu (`@@ -0,0 +1,15 @@`); damit ist dies der verlangte erste Lesestand auf main. Nur gelesen; keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

**übernommen (Quelle: alle folgenden Dateien an diesem Commit).** Gelesen und benutzt:

- [`erkundung/n2n/auftrag-chatgpt-zweite-familie.md`](https://github.com/Justus42/matmul-rank-n2m/blob/c82731a157f38786590065798ab6004dde9364ab/erkundung/n2n/auftrag-chatgpt-zweite-familie.md), vollständig.
- [`erkundung/fable-grundfragen.md`](https://github.com/Justus42/matmul-rank-n2m/blob/c82731a157f38786590065798ab6004dde9364ab/erkundung/fable-grundfragen.md), §§3.6–3.7, §9 Punkt 4, zusätzlich §§2–3.5 zur Buchführung.
- [`erkundung/n2n/chatgpt-n6-steigung-ueber-jedem-koerper.md`](https://github.com/Justus42/matmul-rank-n2m/blob/c82731a157f38786590065798ab6004dde9364ab/erkundung/n2n/chatgpt-n6-steigung-ueber-jedem-koerper.md), §§2, 5, 6.
- [`erkundung/n2n/chatgpt-n4-beweisfassung.md`](https://github.com/Justus42/matmul-rank-n2m/blob/c82731a157f38786590065798ab6004dde9364ab/erkundung/n2n/chatgpt-n4-beweisfassung.md), §§2 und 3.1 (Normalform, SN, Stern, Gleichungen (8)).

**übernommen (Quelle: Fable §3.6 und n6 §2).** Das Modell bei Polynomgrad 1 hat $X=Y=F^n$, $F=K(z)$; nach Normierung sollen $a(X)$ und $b(Y)$ derselbe Auswertungsraum der affinen linearen Polynome in $n-1$ Variablen sein. Die Punktliste muss unisolvent bis Grad 2 sein, d.h. kein nichtnull Polynom vom Grad höchstens 2 darf auf sämtlichen Punkten verschwinden. Der Ausgabekern muss die quadratischen Auswertungen enthalten. Gesucht werden insbesondere die beiden gemischten Identitäten, nicht nur deren reduzierte Folgerungen.

## 2. Explizite Daten: ein einheitliches Schema für die zwei kleinen Fälle

**hergeleitet.** Arbeite zunächst über $K=\mathbb Q$, $F=\mathbb Q(z)$, mit $n=m=3$. Alle Formeln gelten unverändert auch für $n=m=4$; die Indexmenge ist jeweils $1,\ldots,n$. Setze $c_i=i-1$, $f_i(t)=1+c_i t$, $h(t)=t$, $\Delta_{ij}=c_j-c_i$ für $i<j$. Der Buchstabe $h(t)$ bezeichnet in §§2–3 ein lineares Polynom, nicht den Sternrang. Für ein lineares Polynom $f(t)=f_0+f_1t$ und einen Vektor $u\in K^n$ definiere die linearen Formen

$$L_f(u;A)=\sum_k u_k(f_0 A_{k1}+f_1 A_{k2}),\qquad
R_f(u;B)=\sum_k u_k(-f_1 B_{1k}+f_0 B_{2k}).$$

Hier ist $A\in K^{n\times2}$, $B\in K^{2\times n}$. Schreibe $T(f,g;u)=L_f(u;A)R_g(u;B)$. Die Vorzeichen entsprechen der inneren Zeile $p=(1,z)$ und Spalte $v=(-z,1)^T$.

**hergeleitet.** Die folgende Liste spezifiziert sämtliche ursprünglichen Eingabefaktoren $\alpha_t,\beta_t$. Mit $e_i$ als Standardbasisvektor verwende pro $i$ zwei Produkte

$$P_i=T(f_i,h;e_i),\qquad Q_i=T(h,f_i;e_i),$$

und pro $i<j$ drei Produkte

$$\begin{aligned}
E_{ij}&=T(f_i,f_j;e_i+e_j),\\
F_{ij}&=T(f_j,f_i;e_i+e_j),\\
M_{ij}&=\big(L_{f_i}(e_i;A)+L_{f_j}(e_j;A)\big)
         \big(R_{f_i}(e_i;B)+R_{f_j}(e_j;B)\big).
\end{aligned}$$

Damit ist $r=2n+3\binom n2$: 15 für $n=3$, 26 für $n=4$. Die Koordinatenreihenfolge ist $P_1,Q_1,\ldots,P_n,Q_n$, danach die Tripel $E_{ij},F_{ij},M_{ij}$ in lexikographischer Paarreihenfolge.

**hergeleitet.** Der konstante Ausgabefaktor $W:K^r\to K^{n\times n}$ ist durch die folgenden linearen Ausgaberegeln vollständig bestimmt. Für einen beliebigen Koordinatenvektor, dessen Koordinaten wie die Produkte heißen, setze

$$\boxed{\begin{aligned}
W(\cdot)_{ii}&=Q_i-P_i,\\
W(\cdot)_{ij}&=\frac{F_{ij}-M_{ij}}{\Delta_{ij}}-Q_i+P_j\qquad(i<j),\\
W(\cdot)_{ji}&=\frac{M_{ij}-E_{ij}}{\Delta_{ij}}+P_i-Q_j\qquad(i<j).
\end{aligned}}\tag{W}$$

Dies sind insbesondere genaue Daten für jedes einzelne $O_t=W(e_t)$ der Zerlegung, ohne eine noch zu lösende Gleichung. Für $n=3$ sind die Nenner $\Delta_{12}=1,\Delta_{13}=2,\Delta_{23}=1$; für $n=4$ kommen die Differenzen zu $c_4=3$ hinzu.

## 3. Algebraischer Nachweis der vollständigen Brent-Gleichungen

**hergeleitet.** Schreibe $Z=AB$. Für beliebige lineare Polynome $f,g$ gilt durch Ausmultiplizieren

$$T(g,f;u)-T(f,g;u)=(f_0g_1-f_1g_0)\,u^TZ u.\tag{1}$$

Tatsächlich verschwinden in der Differenz beide gemischten inneren Terme, während die Koeffizienten von $(u^TA_{\cdot1})(B_{1\cdot}u)$ und $(u^TA_{\cdot2})(B_{2\cdot}u)$ beide der Determinante $f_0g_1-f_1g_0$ entsprechen. Insbesondere

$$Q_i-P_i=Z_{ii},\qquad
F_{ij}-E_{ij}=\Delta_{ij}(Z_{ii}+Z_{ij}+Z_{ji}+Z_{jj}).\tag{2}$$

**hergeleitet.** Um die orientierten Einträge zu trennen, expandiere $M_{ij}-E_{ij}$. Der Term mit äußerer Zeile $i$ und Spalte $j$ hebt sich exakt weg. Der Term mit Zeile $j$ und Spalte $i$ ist $\Delta_{ij}Z_{ji}$, nach derselben Determinantenrechnung wie in (1), jetzt mit verschiedenen äußeren Vektoren. Die beiden Diagonalreste ergeben sich aus $f_j-f_i=\Delta_{ij}h$:

$$\begin{aligned}
L_{f_i}(e_i)\,[R_{f_i}(e_i)-R_{f_j}(e_i)]&=-\Delta_{ij}P_i,\\
[L_{f_j}(e_j)-L_{f_i}(e_j)]\,R_{f_j}(e_j)&=\Delta_{ij}Q_j.
\end{aligned}$$

Folglich

$$M_{ij}-E_{ij}=\Delta_{ij}(Z_{ji}-P_i+Q_j).\tag{3}$$

Aus (2) und (3) folgt zunächst die untere Dreiecksregel von (W), dann die obere durch Subtraktion von der symmetrischen Summe. Die Diagonalregel ist bereits (2). Somit gilt $W((\alpha_t(A)\beta_t(B))_t)=AB$ für beliebige Eingabematrizen. Der Nachweis benutzt keine Annahme über $z$ und keine Stichprobe.

**hergeleitet.** Setze nun $X=Y=F^n$ und benutze die ursprünglichen, nicht nachträglich differenzierten Pencils

$$a(x)=\big(\alpha_t(xp)\big)_t,\quad \dot a(x)=\big(\alpha_t(xp_1)\big)_t,\quad
b(y)=\big(\beta_t(vy^T)\big)_t,\quad \dot b(y)=\big(\beta_t(v_1 y^T)\big)_t,$$

mit $p=(1,z)$, $p_1=(0,1)$, $v=(-z,1)^T$, $v_1=(-1,0)^T$. Es gilt $\partial_z p=p_1$, $\partial_z v=v_1$, und $pv=p_1v_1=0$, $p_1v=1$, $pv_1=-1$. Für konstante Argumente sind $\dot a,\dot b$ also die tatsächlichen Ableitungen der jeweiligen linearen Pencils. Wegen der bereits bewiesenen Matrixmultiplikationsidentität gelten **sämtliche vier** Gleichungen:

$$\boxed{\begin{aligned}
W(a(x)\odot b(y))&=0,\\
W(\dot a(x)\odot b(y))&=xy^T,\\
W(a(x)\odot\dot b(y))&=-xy^T,\\
W(\dot a(x)\odot\dot b(y))&=0.
\end{aligned}}\tag{B4}$$

Hier ist $W$ derselbe konstante Faktor (W). Die gemischten Identitäten gelten $F$-bilinear für alle $x,y$, nicht nur für eine Richtung. Der induzierte Operator $X\otimes Y\to F^r/\ker W$ aus der zweiten Zeile ist, nach Identifikation des Quotienten durch $W$, die Identität; aus der dritten ist er minus die Identität. Insbesondere haben beide gemischten Familien Rang $n^2$ modulo $\ker W$. Auch die volle rechte Koeffizientenabbildung $(y,y')\mapsto b(y)+\dot b(y')$ ist injektiv: sie ist die ursprüngliche rechte Koeffizientenabbildung in den unabhängigen inneren Richtungen $v,v_1$; deren Injektivität folgt aus der bewiesenen Matrixmultiplikation. Dasselbe gilt links.

**hergeleitet.** Falls die stärkere Wahl der zweiten generischen inneren Richtung aus n6 §2 gewünscht wird, erweitere zusätzlich zu $K(w,z)$, ersetze $p,p_1,v,v_1$ durch $(1+zw,z),(w,1),(-z,1+zw)^T,(-1,w)^T$. Alle vier inneren Skalarprodukte bleiben unverändert. Die tatsächlichen Pencils entstehen durch Substitution $f(z)=f_0+zf_1\mapsto f_0(1+zw)+zf_1$ für sämtliche beteiligten $f$; ihre Ableitungen sind $f_0w+f_1$. Alle folgenden Projektivitäts- und Unisolvenzaussagen bleiben gültig. Insbesondere kann man auch beide normierenden ersten Richtungsvektoren koordinatenweise nichtnull wählen. Die Hauptdarstellung bleibt zur Nachrechenbarkeit bei $w=0$.

## 4. Abgleich mit Fables Polynommodell (nicht bloß Profilgleichheit)

**hergeleitet.** Die Projektivität der beiden ersten Familien ist das Konstruktionsprinzip. Setze $f(z)$ bzw. $h(z)$ in die linearen Polynome ein. Dann ergibt sich unmittelbar aus der Definition der Faktoren die vollständige Tabelle:

| Koordinate | $a(x)_t$ | $b(y)_t$ |
|---|---|---|
| $P_i$ | $f_i(z)x_i$ | $h(z)y_i$ |
| $Q_i$ | $h(z)x_i$ | $f_i(z)y_i$ |
| $E_{ij}$ | $f_i(z)(x_i+x_j)$ | $f_j(z)(y_i+y_j)$ |
| $F_{ij}$ | $f_j(z)(x_i+x_j)$ | $f_i(z)(y_i+y_j)$ |
| $M_{ij}$ | $f_i(z)x_i+f_j(z)x_j$ | $f_i(z)y_i+f_j(z)y_j$ |

Die Ableitungsfamilien in der ursprünglichen Koordinatenwahl erhält man aus dieser Tabelle durch Ersetzen jedes $f_i(z)$ durch $c_i$ und $h(z)$ durch 1; nur die Koeffizienten, nicht $x,y$, werden differenziert. Zusammen mit (W) ist dies eine zweite, direkte Spezifikation der gesuchten Daten.

**hergeleitet.** Sei $x_0=y_0=(1,\ldots,1)^T$, $u=a(x_0)$, $v_0=b(y_0)$. (Das Symbol $v_0$ hier ist ein Produktkoordinatenvektor, keine innere Spalte.) Beide sind koordinatenweise invertierbar über $\mathbb Q(z)$: an den statischen Zeilen sind ihre Werte $f_i(z)$, $h(z)$, $2f_i(z)$ oder $2f_j(z)$; an den bewegten Zeilen sind sie $f_i(z)+f_j(z)$. Es gilt für jedes $x$ nach Identifikation $X=Y$ komponentenweise

$$a(x)\oslash u=b(x)\oslash v_0.$$ 

Wähle die gemeinsame konstante Basis $(x_0,e_2,\ldots,e_n)$ in $X,Y$. Die normierten projektiven Zeilen haben erste Koordinate 1. Die Punkte in $F^{n-1}$ sind explizit:

$$P_t=\left(\frac{q_t(e_2)}{q_t(x_0)},\ldots,\frac{q_t(e_n)}{q_t(x_0)}\right),$$

wobei die lineare Form $q_t$ aus folgender Liste stammt:

- $P_i,Q_i$: $q_t=e_i^*$;
- $E_{ij},F_{ij}$: $q_t=e_i^*+e_j^*$;
- $M_{ij}$: $q_t=f_i(z)e_i^*+f_j(z)e_j^*$.

Hier ist $e_i^*$ die $i$-te Koordinatenform. Die Bezeichnung $P_t$ für den Auswertungspunkt ist von den Produkten $P_i$ durch den Kontext unterschieden. Damit sind $\bar a=a\oslash u$ und $\bar b=b\oslash v_0$ genau die Auswertungen der affinen linearen Polynome $\mathcal P_1$ an dieser Punktliste. Zwei statische Produkte am selben projektiven Punkt sind beabsichtigt. Fables Definition verlangt Unisolvenz, nicht paarweise verschiedene Punkte; für eine zusätzlich verlangte Verschiedenheit aller $r$ Punkte wäre dies kein Zeugnis.

**hergeleitet.** Die Punktliste ist unisolvent bis Grad 2. Ein homogenes quadratisches Polynom in $n$ Variablen, das an allen projektiven Zeilen verschwindet, verschwindet insbesondere an $e_i^*$ und $e_i^*+e_j^*$. Die erste Gruppe zwingt alle Koeffizienten der Quadrate auf null, die zweite dann jeden Koeffizienten eines gemischten Monoms auf null. Homogenisierung bezüglich der ersten Koordinate in der gewählten Basis überträgt dies auf Polynome vom Grad höchstens 2 in $n-1$ Variablen. Die normierte Produktspanne ist daher $\operatorname{ev}(\mathcal P_2)$ von Dimension $\binom{n+1}{2}$.

**hergeleitet.** Die Normierung ist eine invertierbare diagonale Koordinatenänderung der vollständigen Daten. Setze

$$\bar W=W\circ\operatorname{diag}(u\odot v_0),\qquad
\bar c=\dot a\oslash u,\qquad \bar d=\dot b\oslash v_0.$$

Dann erfüllen $(\bar a,\bar c,\bar b,\bar d,\bar W)$ die vier Gleichungen (B4) exakt, durch Kürzung der beiden Skalierungsvektoren. In der Schreibweise von n6 §2.2 ist $A_i=\operatorname{diag}(\bar a(x_i))$ und $C_i=\operatorname{diag}(\bar c(x_i))$; mit $\bar b,\bar d,\bar W$ gelten also auch dessen vier diagonale Gleichungen. Die Surjektivität von $W$ folgt aus der gemischten Gleichung; folglich

$$\dim\ker\bar W=r-n^2=\binom{n+1}{2}.$$

Da $\bar W$ alle ersten Produkte annihiliert, und diese schon genau diese Dimension haben, ist

$$\boxed{\ker\bar W=\operatorname{ev}(\mathcal P_2).}$$

Das ist Fables Polynommodell bei $D=1$ mit vollständigem Ausgabekern, nicht nur eine Rangtabelle. Nach der doppelten Normierung ist $\bar W$ im Allgemeinen nicht konstant in $z$; $\bar c,\bar d$ sind die **mitnormierten ursprünglichen Ableitungsfamilien**, nicht die Ableitungen von $\bar a,\bar b$. Der echte konstante Ausgabefaktor und die echten linearen Pencils sind in §§2–3 angegeben. Würde man verlangen, dass die bereits auf 1 normierten ersten Zeilen unmittelbar als konstante Pencils differenziert werden, wäre dies eine andere Forderung und würde echte diagonale Normierungen generell ausschließen. Diese Unterscheidung ist wesentlich.

## 5. Sternprofil und Bedeutung der Ergänzung

**hergeleitet.** In der folgenden Profilrechnung wird $D$ wie im Projekt für den gemeinsamen Kern benutzt, der Polynomgrad bleibt 1. Nach der Normierung ist $J=\operatorname{ev}(\mathcal P_1)$ und $Q=\ker\bar W/J$ ist der Raum $S_2$ der homogenen Quadriken in $k=n-1$ Variablen. Unisolvenz erlaubt, sämtliche folgenden Rechnungen als Polynomrechnungen vorzunehmen. Die $F_i$ (in der Rolle der Sternoperatoren, nicht der gleichnamigen Produkte aus §2) sind Multiplikation mit der jeweiligen Variablen modulo $\mathcal P_1$. Auf den linearen homogenen Teilen des rechten Raums ist Multiplikation mit jeder nichtnull homogenen linearen Form injektiv. Deshalb $\rho=k$, der gemeinsame Kern besteht aus den Konstanten, $s=1$, und $\delta=0$. Der Gesamtbildraum der $F_i$ ist $S_2$, daher $l=\binom{k+1}{2}$. Die Rückkehr des konstanten Polynoms 1 füllt ganz $Y$, während kein nichtnull linearer homogener Teil gemeinsam zurückkehrt; also $p_*=k$ und $D_1=0$.

**hergeleitet.** Für $n=3$ ist die alternierende Augmentation auf dem linearen homogenen Teil $v\mapsto(F_2v,-F_1v)$ injektiv, also $h=2$. Für $n=4$ schreibe die drei Variablen als $T_1,T_2,T_3$. Nach Abspaltung der Konstanten ist die Augmentation auf drei linearen homogenen Polynomen $p,q,r$ die Abbildung

$$(p,q,r)\mapsto (T_2p+T_3q,-T_1p+T_3r,-T_1q-T_2r).$$

Aus der ersten Nullgleichung und der Teilerfremdheit von $T_2,T_3$ folgt $p=\xi T_3$, $q=-\xi T_2$ mit $\xi\in F$. Die zweite liefert $r=\xi T_1$; die dritte gilt dann identisch. Der Kern hat genau Dimension 1 im 9-dimensionalen Definitionsraum. Also $h=8$.

**hergeleitet.** Die vollständige Bilanz lautet (mit $e=r-(n+2)m$, $\lambda=m+e-l$ und $\upsilon=(n-1)e-(h-l)$):

| $n=m$ | $r$ | $e$ | $\rho$ | $l$ | $h$ | $s$ | $\delta$ | $\lambda$ | $\upsilon$ | $p_*$ | $\dim D_1$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 15 | 0 | 2 | 3 | 2 | 1 | 0 | 0 | 1 | 2 | 0 |
| 4 | 26 | 2 | 3 | 6 | 8 | 1 | 0 | 0 | 4 | 3 | 0 |

Insbesondere stimmt die zweite Zeile exakt mit dem von Fable gesuchten, vom bekannten `4x2x4-r26-s001` verschiedenen Modellprofil überein. Das ist eine Aussage über das Profil dieser expliziten Zerlegung, nicht über die Neuheit der Zerlegung oder des Formats.

**hergeleitet.** Warum die vorherige Dreifaser-Konstruktion und diese Ergänzung verschieden sind: In jener gilt $C_i=C A_i$, so dass die gemischten Ausgaben bei einer Rückkehr auf $x_0$ kollabieren. Hier haben die bewegten Zeilen $M_{ij}$ ein $z$-abhängiges projektives Verhältnis zwischen den linken Koeffizienten $f_i,f_j$. Es gilt $f_i f_j'-f_i' f_j=\Delta_{ij}\ne0$. Diese Zeilen trennen die Orientierung der zwei Ausgabeeinträge, wie (3) zeigt. Die statischen Zeilen liefern die symmetrischen Korrekturen (1)–(2). Gerade dadurch lässt sich die volle gemischte Injektivität mit dem symmetrischen ersten Produktraum vereinbaren.

**offen.** Der Schritt von Grad 1 auf Grad 2 ist nicht durch diese Formel erledigt. Im Modell mit $n=4,m=10,r=62$ ist der erste Produktraum $\mathcal P_3$ von Dimension 20, der Ausgabekern hat Dimension 22; die beiden gemischten Räume müssen Rang 40 haben. Ein Zeugnis dafür liegt hier nicht vor. Ferner hat die kleine Ergänzung weder einen wachsenden Anteil $\lambda/m$ noch lange Rückkehrketten. Sie widerlegt keine der vorgeschlagenen uniformen Wachstumsbedingungen (RW), keine mögliche asymptotische Kopplungsschranke und keine n6-Brücke. Sie zeigt lediglich, dass die vollständigen vier Brent-Gleichungen das Polynommodell nicht generell schon auf der ersten nichttrivialen Gradstufe verbieten. Ob sie bei höherem Grad die fehlende Bedingung tragen, ist weiter offen.

## 6. Exakte, reproduzierbare Kontrolle

**hergeleitet.** Zusätzlich zum symbolischen Beweis wurden die ursprünglichen Tensoridentitäten über $\mathbb Q$ an allen Paaren von Eingabebasismatrizen geprüft. Der folgende tatsächlich ausgeführte Python-Code benutzt nur `fractions.Fraction`, keine Gleitkommazahlen und keine Suche. Die linearen Eingabefaktoren werden mit Indexreihenfolge `(äußerer Index, innerer Index)` abgelegt; Ausgabe in Zeilenreihenfolge. Jede Gleichung wird in allen $n^2$ Ausgabekoordinaten verglichen. Da die Identität bilinear ist, genügt dieser vollständige Basispaar-Test auch zur Bestätigung aller (B4) nach Körpererweiterung.

```python
from fractions import Fraction as F

def check(n):
    # flatten left and right as (outer index, inner index)
    terms=[]
    def add(a,b,w): terms.append((a,b,w))
    def row(u,f,right=False):
        c=(-f[1],f[0]) if right else f
        return [v*t for v in u for t in c]
    def unit(i): return [int(k==i) for k in range(n)]
    def static(u,f,g,w): add(row(u,f),row(u,g,True),w)
    ls=[(1,i) for i in range(n)]; h=(0,1)
    for i in range(n):
        wp=[0]*(n*n); wq=wp.copy()
        wp[i*n+i]=-1; wq[i*n+i]=1
        for j in range(n):
            if i!=j:
                wp[j*n+i]=1; wq[i*n+j]=-1
        static(unit(i),ls[i],h,wp)
        static(unit(i),h,ls[i],wq)
    for i in range(n):
        for j in range(i+1,n):
            d=F(1,j-i); u=[x+y for x,y in zip(unit(i),unit(j))]
            we=[0]*(n*n); wf=we.copy(); wm=we.copy()
            we[j*n+i]=-d; wf[i*n+j]=d
            wm[j*n+i]=d; wm[i*n+j]=-d
            static(u,ls[i],ls[j],we)
            static(u,ls[j],ls[i],wf)
            a=[x+y for x,y in zip(row(unit(i),ls[i]),row(unit(j),ls[j]))]
            b=[x+y for x,y in zip(row(unit(i),ls[i],True),row(unit(j),ls[j],True))]
            add(a,b,wm)
    tests=0
    for p in range(2*n):
        for q in range(2*n):
            actual=[sum(a[p]*b[q]*w[k] for a,b,w in terms) for k in range(n*n)]
            expected=[int(p%2==q%2 and k==(p//2)*n+q//2) for k in range(n*n)]
            assert actual==expected,(n,p,q,actual,expected)
            tests+=1
    print(f'n={n}: r={len(terms)}, {tests}/{tests} Basispaar-Tests exakt bestanden.')
for n in (3,4): check(n)
```

**hergeleitet.** Unveränderte Standardausgabe:

```text
n=3: r=15, 36/36 Basispaar-Tests exakt bestanden.
n=4: r=26, 64/64 Basispaar-Tests exakt bestanden.
```

## 7. Abbruch und Übergabe

**hergeleitet.** Abbruchgrund: ausdrückliche Ergänzung des kleinen Polynommodells, mit vollständig angegebenen Eingabe- und Ausgabefaktoren und symbolischem Nachweis. Die Grad-1-Barriere ist also echt in dem präzisen Sinn, dass das Modell nach Normierung ein tatsächlicher generischer Schnitt sein kann. Eine Gegenlesung sollte zuerst die Orientierung in (3) und die Ausgaberegel (W), dann den diagonalen Normierungsabgleich in §4 und schließlich die Sternrangrechnung in §5 prüfen. Die algebraische Identität und der Abgleich der normierten Räume sind getrennte Prüfschritte.

**offen.** Weitergehende Arbeit am Grad-2-Modell wäre ein eigener Auftrag. Die Daten hier dürfen nicht als Nachweis der großen asymptotischen Barriere oder als neues Statusresultat verwendet werden. Keine unabhängige Gegenlesung, keine Lean-Prüfung und kein Literaturabgleich zur Neuheit wurden im Rahmen dieses Auftrags vorgenommen.
