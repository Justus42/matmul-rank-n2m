Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: zwei bewegte Restprofile

## 0. Fehlerkontrolle und Lesestand

**hergeleitet (Prosa)** — In den hier nachgerechneten Teilen von C24 und SOL2 finde ich keinen algebraischen Fehler. Insbesondere fehlt in (24.5) kein Faktor: Die rohe Taylorableitung liefert auf beiden Seiten denselben Faktor $D_z=A_0+zB_0$, der sich koordinatenweise kürzt. Die Rechnung dazu steht in §2.1. Die kubische Kernbeschreibung von SOL2 ist für den folgenden Gebrauch gültig: Ihre formalen Relationen sind in den beiden angegebenen Graden genau die Vielfachen der linearen Relationsspalten. Unabhängigkeit modulo einer Linearform bedeutet dabei ausdrücklich nicht Unabhängigkeit an einem einzelnen Punkt. Eine solche stärkere Folgerung wird nicht übernommen.

**übernommen (Quelle)** — Lesestand main: `9a04695825ea3234f801b37ccdcbf660c39c7bec`. Gelesen: `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md` (C24), `erkundung/sol-m11-zwei/herleitung.md` (SOL2), `erkundung/sol-m11/herleitung.md` (SOL1). Ergänzend die für die Rechenschritte benötigten Stellen in `erkundung/steigung-150-31/uebergabe-chatgpt.md` (§1.1, §2.2, L2, L4), `quadratisch/chatgpt-2-606-125.md` (C2, Q17/Q20) und `quadratisch/chatgpt-4-kette.md` (C4, K35a als in SOL2 verwendeter Baustein), relativ zu `erkundung/steigung-150-31/`. C21 §3 wird über die identische, in SOL1 (6) und L4 ausgeschriebene Taylorrechnung benutzt. Die vom Auftrag ausgeschlossenen Dateien und Verzeichnisse wurden nicht aufgerufen. Alle Rechnungen erfolgen im gemeinsamen Rahmen SC, FE, $2\ne0$, $F=F_0(z)$ mit dem generischen, bezüglich $z$ konstanten Richtungsparameter $\lambda=(1,T)$ (gegebenenfalls ist $T$ in $F_0$ enthalten). Kein Rahmenwechsel, keine Repository-Änderung, kein Lean.

**hergeleitet (Prosa)** — Ergebnis vorweg: Der Zweig $(1,1,0,1,1)$ entfällt durch eine zweite lineare Relation auf $H$, welche aus der Ableitung seiner einzigen gerichteten Relation entsteht. Im analogen Zweig $\rho=2$ erhält man die zweite Relationsspalte und ihren Q17-Zeugen explizit. Für $t_\lambda=1$ bleiben beide Werte von $\rho$ offen; der Lift erzwingt einen tatsächlichen Y-Faserpunkt, und die echte Rangabfallobstruktion erhält eine gemeinsame Normalform mit einer zwingend bewegten Schnittstelle.

**übernommen (Quelle)** — Notation wie C24 §0, SOL2, „Rahmen und Richtungsabschlüsse“ und „Bewegte Rohnormale“: $K'=S=JP_1$, $\dim K'=21$, $\dim K''=34$, $\dim J=11$, $\dim H=4$, $V_0=0$, $h_*=e=0$, $\dim Z=12$, $d=d_\Omega=1$, $R=1$. $P$ ist die Quotientenprojektion modulo $K''$, $B(x)=P(b_0x)$, $L=Fv_0=\ker(B|_{K'})$, $U=K'\cap F^\Omega$, $M=K''\cap F^\Omega$, $N=U\oplus Z$. $K''=K'+M$, $\dim M/N=1$, $\Xi(M)=L$, $\ker\Xi=K'\oplus Z$. $m_0=a_\mu$ stabilisiert $M$ und ist auf dem Ausnahmeblock $B_*$ gleich $t_*$. $\ell=a_\lambda$. Mit $\Xi(\eta)=v_0$, $\eta\in M$, ist $\zeta=P(\ell\eta)\ne0$ und $B(E)=F\zeta$. Es gelten $L\cap J=0$ (C24 (24.2)), $L\cap U=0$, $\Xi(b_0v_0)=v_0$, $c_\lambda v_0\in M$, $\dim E=2$, $H_e=C=\ker\varphi$ mit $\dim C=3$. Die Eingabebasis von $C$ kann konstant gewählt werden. Der Quotientenoperator $\bar m_0$ ist diagonaliserbar und wirkt auf $F\zeta$ als $t_*$ (C24 (24.1), SOL1 (1)–(8)).

**übernommen (Quelle)** — Die Präsentation aus SOL2, „Rahmen und Richtungsabschlüsse“: $J=HP_1\oplus G$, $\dim G=\rho-1$, $\dim HP_1=12-\rho$, $\dim HP_2=24-3\rho$. Die formalen Räume $(H\otimes\mathcal P_2)\oplus(G\otimes\mathcal P_1)$ und $(H\otimes\mathcal P_3)\oplus(G\otimes\mathcal P_2)$ werten nach $K'$ bzw. $K''$ aus. Ihre Kerne werden eindeutig durch $\sum_{i=1}^{\rho} A_i r_i$ erzeugt, mit $A_i$ vom Grad eins bzw. zwei und ohne G-Komponente; $r_i$ sind die vierkomponentigen linearen Relationsspalten auf $H$. Für $\rho=1,2$ gilt $D_\ell(K')=J$, $H_\lambda=H$. Es gibt keine lineare Relation auf $C$; bei $\rho=1$ ist $\mathcal K_2(C)=0$, bei $\rho=2$ hat dieser Raum Dimension eins. Sein Q17-Zeuge hat nichtnulligen Y-Wert und Ω-Wert in $Z$ (SOL2, „Verbleibende Zweige“).

## 1. Profil (1,1,1,1,ρ), zuerst ρ=1

### 1.1 Ableitung als Hilfsoperator in Eingabekoordinaten

**hergeleitet (Prosa)** — Für $x=q_z\xi\in J$, $q_z=q-zp_\beta$, definiere $\nabla x=q_z\dot\xi$ (der Punkt bedeutet totale Ableitung der Eingabekoeffizienten nach $z$). Dieser Operator ist nicht $F$-linear; er erfüllt $\nabla(fx)=f\nabla x+\dot f x$. Die Wahl der konstanten Eingabebasis von $C$ impliziert $\nabla C\subseteq C$. Wähle $h\in H$ mit $\varphi(h)=1$ und setze $h^d=\nabla h$. Für jedes $x\in H$ gilt daher exakt

$$\nabla x=\varphi(x)h^d+x_H,\qquad x_H\in H.\tag{25.1}$$

**hergeleitet (Prosa)** — Für eine eventuell bewegte Linearform $a_\gamma-s$ und $x,(a_\gamma-s)x\in J$ ist die Produktregel (hier bezeichnet $a_{\gamma'}$ nur den Beitrag aus der Bewegung der Richtung)

$$\nabla((a_\gamma-s)x)=(a_\gamma-s)\nabla x+(a_{\gamma'}-s')x+u_\gamma(x).\tag{25.2}$$

Zur Rechnung verwende $x'=\nabla x-\pi(x)$, $a_\gamma'=c_\gamma+a_{\gamma'}$, sowie die Definition $u_\gamma(x)=\pi(a_\gamma x)-a_\gamma\pi(x)+c_\gamma x$. Die beiden $\pi$-Terme und $c_\gamma x$ kombinieren sich genau zu $u_\gamma(x)$; die Ableitung des Skalars $s$ liefert $-s'x$. Die Produktregel setzt nur $x\in H_\gamma$ voraus, nicht $\nabla x\in H$. Fundstellen: Übergabe §2.2 D2*, L4; SOL1 (6); SOL2, „Bewegte Rohnormale“.

**übernommen (Quelle)** — In diesem Profil gilt $u_\lambda|_H=\varphi p$, $u_\mu|_H=\varphi v_0$, $B(p)=b\zeta\ne0$, $\sigma=t_*-1/b$, $p,v_0\notin J$, $E=\langle p,v_0\rangle$. Setze die formalen Linearformen $D=X_\mu-\sigma X_0$, $F_L=X_\lambda+\tau_0X_0$; ihre Auswertung wird ebenso geschrieben. Sie haben den affinen Schnittpunkt $P_c=(1,-\tau_0,\sigma)$ in den Koordinaten $(X_0,X_\lambda,X_\mu)$; $Dp=F_L v_0$. Es gilt $\ell h^d+p\in J$, $m_0h^d+v_0\in J$. Für formale Vertreter $Q_p,Q_v$ gilt (C24 (24.13)–(24.15))

$$D Q_p-F_L Q_v=\sum_{i=1}^\rho A_i r_i,\qquad A_i\in\mathcal P_2.\tag{25.3}$$

### 1.2 Rangabfall bei ρ=1: genaue Normalform statt eines pauschalen Verbots

**hergeleitet (Prosa)** — Ist $r_1(P_c)=0$, liegen alle vier Komponenten von $r_1$ in der zweidimensionalen Linearformspanne $\langle D,F_L\rangle$. Also existieren $x,y\in H$ mit

$$r_1=D x-F_L y,\qquad D(a)x=F_L(a)y.\tag{25.4}$$

Hier bedeutet die erste Gleichung eine formale Relationsspalte, die zweite ihre Nullauswertung. $x,y$ sind nichtnullig und unabhängig: Sonst würde eine nichtnullige Linearform einen Nichtnullvektor von $H\subseteq J$ annullieren, entgegen K35a. Insbesondere ist $\varphi(x)$ oder $\varphi(y)$ nichtnullig, weil es keine lineare Relation auf $C$ gibt. Der Punktabfall ist mit der Primitivität einer einzigen Relationsspalte zunächst verträglich; zwei unabhängige Linearformen können sich in einem Punkt schneiden, ohne einen gemeinsamen Linearfaktor zu besitzen.

**hergeleitet (Prosa)** — Setze $a_c=A_1(P_c)$ (das ist ein Skalar, nicht der Koordinatenvektor $a$). Weil $X_0(P_c)=1$, lässt sich $A_1=a_c X_0^2+D U_1+F_L V_1$ mit $U_1,V_1\in\mathcal P_1$ schreiben. Einsetzen in (25.3) und (25.4) liefert die folgende Zwischenrechnung:

$$D(Q_p-U_1r_1-a_c X_0^2x)=F_L(Q_v+V_1r_1-a_c X_0^2y).$$

Da $D,F_L$ teilerfremd sind, ergibt komponentenweise Division einen gemeinsamen Vertreter in $(H\otimes\mathcal P_1)\oplus G$. Nach Auswertung erhält man

$$p=F_L(a)j+a_c x,\qquad v_0=D(a)j+a_c y,\qquad j\in J.\tag{25.5}$$

Für $\rho=1$ ist $G=0$, also $j\in HP_1$ ohnehin. Bei $a_c=0$ ist dies der reine Lift aus C24 (24.16). Bei $a_c\ne0$ muss man die Korrekturvektoren behalten; eine Division durch $D$ oder $F_L$ ohne diese Terme ist nicht zulässig. Da $p,v_0\notin J$, ist $j\ne0$.

**hergeleitet (Prosa)** — Aus (25.5) und den beiden Eingabeableitungen folgt selbst im Rangabfallzweig

$$\ell(h^d+j)\in J,\qquad m_0(h^d+j)\in J,\qquad h^d+j\in H.\tag{25.6}$$

Denn die Korrekturen $a_c x,a_c y,\tau_0 j,-\sigma j$ gehören sämtlich zu $J$. Die Unabhängigkeit von $\lambda,\mu$ liefert den gemeinsamen Abschluss. Damit kann (25.1) geschrieben werden als $\nabla x=-\varphi(x)j+\widetilde x_H$ für $x\in H$.

**hergeleitet (Prosa)** — Der echte Rangabfall ($a_c\ne0$) besitzt eine zusätzliche Differentialbedingung. Schreibe $P_c$ jetzt in den ursprünglichen affinen Koordinaten $(a_1,a_2)$, so dass $\lambda(P_c)=-\tau_0$ und $\mu(P_c)=\sigma$. Differenziere die Nullrelation $Dx-F_Ly=0$ mit (25.2) und benutze $\nabla x=-\varphi(x)j+x_H^\circ$, $\nabla y=-\varphi(y)j+y_H^\circ$. Die $j$-Terme heben sich mit den ersten Fehlern $\varphi(x)v_0,\varphi(y)p$ auf. Übrig bleibt die formale lineare Relation

$$D x_H^\circ-F_L y_H^\circ+(X_{\mu'}-\sigma'X_0)x-\tau_0' X_0y+a_c X_0(\varphi(x)y-\varphi(y)x).\tag{25.7}$$

Dabei ist $X_{\mu'}$ die Linearform in den ursprünglichen räumlichen Variablen; keine Ableitung der formalen Variablen selbst. Bei $\rho=1$ ist (25.7) ein Vielfaches von $r_1$ und verschwindet daher formal am Punkt $P_c$. Die Unabhängigkeit von $x,y$ liefert

$$\mu(P_c')=-a_c\varphi(y),\qquad \lambda(P_c')=-a_c\varphi(x).\tag{25.8}$$

Die Vorzeichen folgen aus $\sigma'=\mu'(P_c)+\mu(P_c')$ und $\tau_0'=-\lambda(P_c')$. Insbesondere ist $P_c'\ne0$ im echten Rangabfallzweig, auch in positiver Charakteristik (kein Rückschluss aus Ableitung null auf Konstanz nötig).

**offen** — Für $\rho=1$ schließt die kubische Kernbeschreibung den Punktabfall allein nicht aus. Die genaue Restform ist (25.4)–(25.8) mit $a_c\ne0$ und $p,v_0\notin J$. Es genügte beispielsweise, aus den Block-/Brent-Bedingungen $P_c'=0$ herzuleiten; das würde den echten Rangabfall beseitigen. Ein solcher Schluss ist hier nicht verfügbar. Bei $\rho=1$ existiert kein Q17-Zeuge auf $C$, der zusätzlich benutzt werden könnte.

### 1.3 Reiner Lift: Quotientenoperator und tatsächlicher Y-Faserpunkt (beide ρ)

**hergeleitet (Prosa)** — Betrachte zunächst $p=F_L(a)j$, $v_0=D(a)j$ mit $j\in J\setminus\{0\}$. Da $L\cap J=0$, gilt $B(j)\ne0$. Der Multiplikator $m_0$ stabilisiert $K''$ nach C24 §1.1. Also

$$(\bar m_0-\sigma)B(j)=B(v_0)=0,\qquad \bar m_0 B(p)=t_*B(p),\qquad \sigma\ne t_* .\tag{25.9}$$

Das sind zwei verschiedene Quotienteneigenlagen, aber noch kein Widerspruch. Insbesondere ist $\ell$ kein globaler Quotientenoperator. $j,m_0j,\ell j$ liegen in $K'$ (weil $j\in J$), aber $m_0j$ und $\ell j$ liegen nicht in $J$: Andernfalls lägen $v_0$ bzw. $p$ in $J$. Auch $h^d+j\in H$ gilt nach (25.6).

**hergeleitet (Prosa)** — Es gibt eine nützliche Lokalisierung, die nicht voraussetzt, dass $b_0$ den ganzen Raum $K''$ stabilisiert. Auf jedem Stabilisatorblock $B\ne B_*$ (hier bezeichnet $B$ im Index einen Block) gilt sogar $M_B=F^B$. Denn für jedes $j_1\in J$ liegt $c_\lambda j_1\in M$ nach T17. Außerhalb $B_*$ ist $M_B=N_B$ unter den Faserfunktionen invariant, also unter $c_\lambda$. Der Multiplikator $c_\lambda$ ist dort invertierbar und sein inverses Bild bleibt in $M_B$: Die Einschränkung eines invertierbaren diagonalen Operators auf einen invarianten endlichdimensionalen Raum ist injektiv und somit surjektiv. Damit $j_1|_B\in M_B$. Wegen der Invarianz unter $a_i,b_i$ gilt dasselbe für $K'=JP_1$ und für $\Theta(J^3)$. T7, $F^r=K'\oplus\Theta(J^3)$, erzwingt durch Restriktion $F^B=M_B$. Folglich

$$P(F^\Omega)=P(F^{B_*}),\qquad (\bar m_0-t_*)P(F^\Omega)=0.\tag{25.10}$$

Fundstellen der benutzten Eingänge: SOL1, „Gemeinsame Blockrechnung“, insbesondere Quotienten und Kopplung; SOL2, „Positiver Projektionsrang“; Übergabe §1.1, T7, T17.

**hergeleitet (Prosa)** — Setze $W=K'|_Y$, $\beta=b_0|_Y$. Weil $K''=K'+M$ und $M$ auf Ω getragen ist, gilt $K''|_Y=W$ und $W$ ist unter $a_1|_Y,a_2|_Y$ invariant. T8 liefert $F^Y=W+\beta W$ (keine Direktheit behauptet). Restriktion definiert die surjektive lineare Abbildung

$$\mathcal Q_Y:F^r/K''\longrightarrow F^Y/W,\quad [x]\longmapsto[x|_Y],\quad \ker\mathcal Q_Y=P(F^\Omega).\tag{25.11}$$

Die Kernformel folgt, weil man bei $x|_Y\in W$ einen Lift aus $K'$ abziehen kann. Aus (25.9),(25.10) folgt $\mathcal Q_Y B(j)\ne0$, da $\sigma\ne t_*$. Auf Y sind $p,v_0$ erste Fehler, und D2* liefert $\beta p|_Y,\beta v_0|_Y\in W$. Im Y-Quotienten darf man $F_L(a),D(a)$ anwenden, da $W$ unter den a-Multiplikatoren invariant ist. Somit

$$F_L(a^Y)[\beta j|_Y]=D(a^Y)[\beta j|_Y]=0,\quad [\beta j|_Y]\ne0.\tag{25.12}$$

**hergeleitet (Prosa)** — Die a-Faserzerlegung von $F^Y/W$ zeigt jetzt, dass $[\beta j|_Y]$ ausschließlich auf der gemeinsamen Nullfaser von $D,F_L$ liegt. Deshalb ist $P_c$ tatsächlich ein Y-Faserpunkt; er ist in den ursprünglichen a-Koordinaten bezüglich $z$ konstant (Rang-eins-Stellen haben konstante a-Punkte im Scherrahmen). Außerdem

$$j|_{Y_{P_c}}\ne0,\qquad \beta_{P_c}j|_{Y_{P_c}}\notin W_{P_c},\qquad P_c\ne P_* .\tag{25.13}$$

Der letzte Punkt folgt aus $m_0(P_c)=\sigma\ne t_*=m_0(P_*)$. Dies beantwortet die Eigenvektorfrage genauer als (24.16): Der $\sigma$-Eigenanteil kann nicht allein aus Ω kommen; er braucht eine echte Y-Faser außerhalb des Ausnahmegeradenniveaus. Der Beweis benutzt weder die d=0-Direktheit noch eine globale Stabilisierung von $K''$ durch $\ell$.

**hergeleitet (Prosa)** — Auch die gemeinsame Fehlerkernbedingung ist mit dem Lift enger gekoppelt. Sei $r=\sum_{i=0}^2 X_i h_i$ irgendeine lineare Relation auf $H$ in den formalen Koordinaten $(X_0,X_\lambda,X_\mu)$ und $f=\varphi(r)=\sum f_iX_i$. Durch Anwenden von (25.2) auf die Nullauswertung erhält man, mit einem Zusatzterm in $HP_1$ aus der bewegten Richtung $\mu$,

$$f(a)h^d+f_\lambda p+f_\mu v_0\in HP_1.\tag{25.14}$$

Hier wurden die übrigen Ableitungsteile von $h_i$ nach (25.1) in $HP_1$ gesammelt. Setze (25.5) ein (auch mit $a_c=0$): Die Summe ist $f(a)(h^d+j)-f(P_c)j+a_c(f_\lambda x+f_\mu y)$. Wegen (25.6) folgt $f(P_c)j\in HP_1$. Bei $\rho=1$ ist $j\in HP_1$ ohnehin, bei $\rho=2$ folgt es aus (24.18) für mindestens eine Relationsspalte. Somit liegt $j$ in beiden Fällen in $HP_1$; auch im echten Rangabfall, sobald die unten erläuterte Normalform (25.5) vorliegt.

**offen** — Der reine Lift ist nicht ausgeschlossen. Er verlangt nun einen festen Y-Faserpunkt $P_c$, den Vektor $j\in HP_1\setminus\{0\}$ mit (25.9),(25.12),(25.13), und $h^d+j\in H$. Dass $j$ am Punkt $P_c$ außerhalb des lokalen Überlappungsraums $\{w\in W_{P_c}:\beta_{P_c}w\in W_{P_c}\}$ liegt, ist mit der ersten Fehlerbedingung auf dieser Faser zunächst verträglich, denn dort verschwinden $p$ und $v_0$. Es fehlt eine lokale Aussage, die gerade diesen Nichtüberlappungsvektor aus $HP_1$ unter (25.6) und den Brent-Gruppen verbietet; alternativ würde $B(j)\in P(F^\Omega)$ sofort (25.9),(25.10) widersprechen. Keine dieser stärkeren Inklusionen folgt aus den bisher benutzten Gleichungen.

### 1.4 ρ=2: Rangabfall und Q17-Zeuge

**übernommen (Quelle)** — C24 (24.17),(24.18): Für die beiden Relationsspalten $r_1,r_2$ und ihre Projektionen $f=\varphi(r_1)$, $g=\varphi(r_2)$ gilt $(f(P_c),g(P_c))\ne(0,0)$. Der Zeuge ist

$$e_{\mathcal R}=[f(P_c)g_\lambda-g(P_c)f_\lambda]p+[f(P_c)g_\mu-g(P_c)f_\mu]v_0,$$

mit $e_{\mathcal R}|_Y\ne0$, $e_{\mathcal R}|_\Omega\in Z$. Die Konstanz der Eingabebasis von $C$ ist SOL2, „Verbleibende Zweige“, entnommen.

**hergeleitet (Prosa)** — Bei Rang zwei am Punkt $P_c$ führt (25.3) wie in C24 (24.16) zum reinen Lift; §1.3 gilt einschließlich $j\in HP_1$. Bei Rangabfall kann der Rang nicht null sein, sonst wären $f(P_c)=g(P_c)=0$. Wähle die Relationsbasis so, dass $r_1(P_c)=0$ und $g(P_c)\ne0$; dann ist $r_2(P_c)\ne0$. In (25.3) muss $A_2(P_c)=0$ gelten. Für beide quadratischen Koeffizienten schreibe $A_i=A_i(P_c)X_0^2+D U_i+F_L V_i$. Wie in §1.2 gilt $r_1=D x-F_L y$ mit unabhängigen $x,y\in H$ und

$$D(Q_p-\sum_i U_i r_i-a_c X_0^2x)=F_L(Q_v+\sum_i V_i r_i-a_c X_0^2y),\quad a_c=A_1(P_c).$$

Dies ergibt exakt (25.5),(25.6), jetzt auch für $\rho=2$; (25.14) mit $g(P_c)\ne0$ ergibt $j\in HP_1$. Ist $a_c=0$, liegt wiederum der reine Lift vor, selbst wenn die Relationsmatrix am Punkt abfällt.

**hergeleitet (Prosa)** — Im echten Rangabfall ist $f=\varphi(x)D-\varphi(y)F_L$, insbesondere $f(P_c)=0$. Der Q17-Zeuge vereinfacht sich zu

$$e_{\mathcal R}=g(P_c)\bigl(\varphi(y)p-\varphi(x)v_0\bigr)=g(P_c)\bigl[-f(a)j+a_c k_c\bigr],\quad k_c=\varphi(y)x-\varphi(x)y\in C\setminus\{0\}.\tag{25.15}$$

Aus (25.4) folgen zusätzlich $Dk_c=-f(a)y$ und $F_Lk_c=-f(a)x$. Die erste Gleichheit in (25.15) folgt durch Einsetzen von $f_\lambda=-\varphi(y)$, $f_\mu=\varphi(x)$ in (24.17). Die zweite benutzt (25.5). Es muss insbesondere die Ω-Restriktion von $-f(a)j+a_c k_c$ in $Z$ liegen, bei nichtnulligem Y-Wert. Dies ist eine neue konkrete Form des Zeugen, keine Aussage, dass $k_c$ auf Ω oder Y unterstützt wäre.

**hergeleitet (Prosa)** — (25.7) ist auch bei $\rho=2$ eine lineare Relation. Ihr Wert an $P_c$ ist ein Vielfaches von $r_2(P_c)$. Wäre $P_c'=0$, so wäre dieser Wert $a_c(\varphi(x)y-\varphi(y)x)\in C$. Da $\varphi(r_2(P_c))=g(P_c)\ne0$, müsste er null sein. Für $a_c\ne0$ widerspricht dies $k_c\ne0$. Folglich gilt im echten Rangabfall auch bei $\rho=2$

$$P_c'\ne0.\tag{25.16}$$

Insbesondere kann $P_c$ dann kein Y-Faserpunkt sein, weil die Y-Faserpunkte in den ursprünglichen Koordinaten konstant sind. Dies trennt den echten Rangabfall geometrisch vom reinen Lift (§1.3). Bei $\rho=1$ liefert (25.8) dieselbe Trennung.

**hergeleitet (Prosa)** — Für den Rangabfall kann man noch die Y-Quotientengleichungen angeben. Mit $\overline w=[\beta w|_Y]\in F^Y/W$ für $w\in K'$ gilt aus D2* und (25.5)

$$F_L(a^Y)\overline j=-a_c\overline x,\qquad D(a^Y)\overline j=-a_c\overline y.\tag{25.17}$$

Im echten Rangabfall verschwindet auf keiner Y-Faser sowohl $D$ als auch $F_L$, wegen (25.16). Somit legen (25.17) auf jeder Faser $\overline j$ durch mindestens eine der beiden Gleichungen fest. Der reine Lift würde $\overline j\ne0$ nur an $P_c$ verlangen; im echten Rangabfall gilt dies gerade nicht. Der Zeuge (25.15) gehört auf Y zum Überlappungsraum, weil er in $E$ liegt und D2* für die ersten Fehler einen Partner in $K'$ liefert. Seine Ω-Restriktion in $Z$ bleibt als unabhängige Bedingung erhalten.

**offen** — Bei $\rho=2$ ist weder der reine Lift noch die echte Rangabfallkonfiguration ausgeschlossen. Für den letzteren genügte die Unvereinbarkeit von (25.4),(25.5),(25.6),(25.15),(25.16),(25.17) mit der kubischen Kernbeschreibung und $\Xi(b_0v_0)=v_0$. Eine hinreichende kleinere Aussage wäre wiederum $P_c'=0$; der Q17-Zeuge (25.15) liefert dies bisher nicht. Es wäre unzulässig, $f(P_c)\ne0$ für jede nichtnullige Relationskombination aus (24.18) abzuleiten: Gerade die Kombination $r_1$ hat $f(P_c)=0$.

## 2. Profil (1,1,0,1,ρ), v₀ nicht in J

### 2.1 Normierungsfaktor: vollständige Rechnung

**hergeleitet (Prosa)** — Schreibe $h=q_z\xi$, $a_i h=q_z\eta_i$ für die ursprünglichen beiden Koordinatenrichtungen. Die formalen Polynome sind $R_i(X;\xi,\eta_i)=A_0(X)q_X\eta_i-A_i(X)q_X\xi$, $D_z=A_0(z)$ punktweise. Bei eingefrorenen Eingabekoeffizienten gilt nach L4 $R_i(z)=0$, $R_i'(z)=-D_z u_i(h)$, $R_i''(z)=-2D_z w_i(h)$. Totale Ableitung der ersten Gleichung ergibt

$$0=R_i'(z;\xi,\eta_i)+R_i(z;\dot\xi,\dot\eta_i),\qquad R_i(z;\dot\xi,\dot\eta_i)=D_z u_i(h).$$

Andererseits ist $R_i(z;\dot\xi,\dot\eta_i)=D_z(q_z\dot\eta_i-a_i q_z\dot\xi)$, da $A_i(z)=D_z a_i$. Nach Kürzung von $D_z$, das im gemeinsamen generischen Rahmen auf jeder Stelle nichtnull ist, bleibt exakt

$$q_z\dot\eta_i-a_i h^d=u_i(h),\qquad h^d=q_z\dot\xi.\tag{25.18}$$

Der Faktor zwischen der normalisierten Differenz und dem ersten Fehler ist also **1** (der rohe Faktor ist $D_z$). Insbesondere darf keine zusätzliche Multiplikation mit $D_z$ in (24.5)–(24.9) eingeführt werden. Fundstellen: Übergabe L4; SOL1 (6), SOL2, „Bewegte Rohnormale“; C24 §2.2–2.3.

### 2.2 Erneute Fassung der Kettengleichungen

**übernommen (Quelle)** — C24 §2, (24.5)–(24.9): Die tatsächliche Nullrichtung $\delta$ ist zu $\mu$ unabhängig, $u_\delta(H)=0$, $u_\mu|_H=\varphi v_0$, $E=\langle v_0,d_\delta v_0\rangle$, $d_\delta=a_\delta$, $B(d_\delta v_0)\ne0$. $v_0\notin J$ nach (24.2). Schreibe $\delta'=a_d\delta+b_d\mu$, $\varphi(h)=1$, $h^d=\nabla h$. Die normalisierte Ableitung (25.18) liefert $d_\delta h^d\in J$, $m_0h^d+v_0\in J$. Koszul-Sättigung gibt $h^d=y+m_0k$ mit $y\in H$, $k\in D_{d_\delta}(H)\setminus\{0\}$ und

$$m_0^2 k+v_0\in J.\tag{25.19}$$

Es gilt $\dim D_{d_\delta}(H)=1$, $w_\delta(h)\ne0$ und $a_k:=\varphi(k)\ne0$. Mit $s_\delta=\varphi(d_\delta k)/a_k$ und $t_\delta=s_\delta+b_d/a_k$ folgt

$$2w_\delta(h)=a_k(d_\delta-t_\delta)v_0,$$
$$g_\delta=(d_\delta-t_\delta)v_0\in U,\quad B(g_\delta)=B(d_\delta v_0)\ne0,\quad E\cap U=Fg_\delta,\quad q_Y=1,$$
$$c_\delta^2k=-\frac{a_k^2}{2}(d_\delta-s_\delta)(d_\delta-t_\delta)v_0.\tag{25.20}$$

**hergeleitet (Prosa)** — Zur Kontrolle der zweiten Ableitung in (25.20): $u_\delta(h)=0$ liefert $2w_\delta(h)+u_{\delta'}(h)=-u_\delta(h^d)$. Die Produktrechnung auf $m_0 k$ ist zulässig, weil $k,d_\delta k\in H$, somit beide $m_0 k,m_0d_\delta k\in J$. Direktes Ausmultiplizieren liefert $u_\delta(m_0 k)=\varphi(d_\delta k)v_0-a_kd_\delta v_0$. Daher stimmt die erste Gleichung von (25.20). Die Nichtnullheit von $w_\delta(h)$ folgt wie in C24: Wäre es null, wäre $c_\delta\psi(H)=0$, und die Produktidentität auf $D_{d_\delta}(H)$ ergäbe $c_\delta^2k=0$, im Widerspruch zur Θ-Injektivität. Also $a_k\ne0$, denn bei $a_k=0$ läge $2w_\delta(h)$ in $L\cap U=0$. Da $d_\delta k,k\in H$, gilt $c_\delta k=(d_\delta-s_\delta)a_k\psi(h)$; Multiplikation mit $c_\delta$ und $c_\delta\psi(h)=-w_\delta(h)$ ergibt die letzte Gleichung. Damit sind die in der neuen Rechnung verwendeten Faktoren und Vorzeichen festgelegt.

### 2.3 ρ=1: zweite lineare Relation, Widerspruch

**hergeleitet (Prosa)** — Definiere $x=(d_\delta-s_\delta)k$. Es gilt $x\in C$, da $\varphi(x)=0$, und $x\ne0$ nach K35a (nichtnullige Richtung $\delta$, $k\in J\setminus\{0\}$). Wegen $a_k\ne0$ sind $k$ und $x$ unabhängig. Die erste formale lineare Relation auf $H$, in den Koordinaten $(X_0,X_\delta,X_\mu)$, lautet

$$r_1=(X_\delta-s_\delta X_0)k-X_0x.\tag{25.21}$$

**hergeleitet (Prosa)** — Nach (25.1) und $h^d=y+m_0k$ gilt $\nabla k=a_k m_0 k+y_1$ mit $y_1\in H$. Wegen der konstanten Eingabebasis von $C$ liegt $\nabla x\in C$. Wende nun (25.2) auf $x=(d_\delta-s_\delta)k$ an. Da $u_\delta(k)=0$ und $a_{\delta'}=a_d d_\delta+b_d m_0$, erhält man

$$\begin{aligned}
\nabla x&=(d_\delta-s_\delta)(a_k m_0k+y_1)+(a_d d_\delta+b_d m_0-s_\delta')k\\
&=(d_\delta-s_\delta)y_1+m_0(a_k x+b_d k)+(a_d d_\delta-s_\delta')k.
\end{aligned}$$

Dies ist genau die Nullauswertung der folgenden zweiten linearen Relationsspalte:

$$r_2=(X_\delta-s_\delta X_0)y_1+X_\mu(a_k x+b_d k)+(a_d X_\delta-s_\delta'X_0)k-X_0\nabla x.\tag{25.22}$$

**hergeleitet (Prosa)** — Die Spalten (25.21),(25.22) sind unabhängig über $F$. Denn der $X_\mu$-Koeffizient von $r_1$ ist null, der von $r_2$ ist $a_k x+b_d k\ne0$: Anwendung von $\varphi$ auf eine hypothetische Nullgleichung ergäbe $b_d a_k=0$, also $b_d=0$ und anschließend $x=0$, Widerspruch. Hier ist $a_k$ der Nichtnullskalar aus (25.20), nicht der Multiplikator $a_i$. Damit besitzt der lineare Relationsraum auf $H$ mindestens zwei Dimensionen.

**hergeleitet (Prosa)** — **Ausschluss $(1,1,0,1,1)$.** Die vorgegebene Dimension $\rho=1$ widerspricht (25.21),(25.22). Die Rechnung benutzt (25.19) in genau dem Sinne, dass der von der Ableitung gelieferte Kettenvektor $k$ existiert und $a_k\ne0$ durch (25.20) festgelegt ist; sie braucht keine zusätzliche Behauptung über $m_0^2k$ in $J$. Die Konstanz des C-Eingaberaums ist unverzichtbar für $\nabla x\in C$. Es wird weder vorausgesetzt, dass $\delta$ konstant ist, noch wird eine L4-Bildinklusion für diese möglicherweise bewegte Richtung angewandt. Die Ableitung wird ausschließlich in Eingabekoordinaten ausgeführt und (25.2) enthält den Richtungsbewegungsterm.

### 2.4 ρ=2: beide Relationsspalten und der Q17-Zeuge sind festgelegt

**hergeleitet (Prosa)** — Für $\rho=2$ bilden (25.21),(25.22) eine Basis des ganzen linearen Relationsraums. Setze $f=\varphi(r_1)$, $g=\varphi(r_2)$ und $a_k=\varphi(k)$. Da $\varphi(x)=\varphi(\nabla x)=0$, ergeben sich die projizierten Formen explizit:

$$f=a_k(X_\delta-s_\delta X_0),$$
$$g=(\varphi(y_1)+a_d a_k)(X_\delta-s_\delta X_0)+a_k\bigl[b_d X_\mu+(a_d s_\delta-s_\delta')X_0\bigr].\tag{25.23}$$

Sie müssen unabhängig sein, da keine lineare Relation auf $C$ existiert. Die einzige quadratische Relation auf $C$ ist bis Skalar $\mathcal R=g r_1-f r_2$. Für die Q17-Rechnung aus C24 (24.10),(24.11) sind $u_\delta(h)=0$, $u_\mu(h)=v_0$ zu verwenden. Der entsprechende Koeffizient von $v_0$ ist $f(a)g_\mu-g(a)f_\mu=a_k^2 b_d(d_\delta-s_\delta)$. Somit erhält man die genaue Formel

$$e_{\mathcal R}=a_k^2 b_d(d_\delta-s_\delta)v_0.\tag{25.24}$$

Das Vorzeichen entspricht der Wahl $\mathcal R=g r_1-f r_2$ wie in C24 (24.10); ein anderer Generator der Relationslinie ändert den Zeugen nur um einen Nichtnullskalar.

**hergeleitet (Prosa)** — Q17 und $v_0|_Y\ne0$ erzwingen $b_d\ne0$. Da $d_\delta=t_\delta$ auf dem Y-Träger von $v_0$ und $t_\delta-s_\delta=b_d/a_k$, erhält man sogar

$$e_{\mathcal R}|_Y=a_k b_d^2 v_0|_Y\ne0,\qquad (d_\delta-s_\delta)v_0|_\Omega\in Z.\tag{25.25}$$

Die tatsächliche Nullrichtung ist damit echt bewegt (der Koeffizient ihrer Ableitung in der unabhängigen Richtung $\mu$ ist nichtnull). Außerdem spannen $g_\delta\in U$ und $e_{\mathcal R}$ den Raum $E$, so dass $v_0|_\Omega\in N$. Dies reproduziert den Zeugenfilter C24 §2.4, jetzt ohne freie Minoren $A,D$ der beiden Relationsbilder.

**hergeleitet (Prosa)** — Die alte Projektionsobstruktion lässt sich nun normieren. Schreibe $\delta=d_\lambda\lambda+d_\mu\mu$, $d_\lambda\ne0$, $d_*=d_\lambda\ell_*+d_\mu t_*=a_\delta(P_*)$. Da $b_0v_0\in K''$ und $\Xi(b_0v_0)=v_0$, ergibt SOL1 (1) $P(\ell b_0 v_0)=\zeta$, und $P(m_0b_0v_0)=0$. Deshalb

$$B(g_\delta)=B(d_\delta v_0)=d_\lambda\zeta.$$

Auf $B_*$ gilt nach SOL1 (4) die Identität

$$b_0g_\delta=\alpha_d g_\delta+(d_*-t_\delta)(b_0-\alpha_d)v_0-d_\lambda c_\lambda v_0.$$

Bei Einschränkung auf Ω sind $g_\delta\in U$, $v_0|_\Omega\in N$ und $c_\lambda v_0\in M$ bekannt. Außerhalb $B_*$ kann man die dort in $M_B=N_B$ liegenden Vektoren mit den Faserfunktionen multiplizieren. Projektion der obigen Identität liefert deshalb (C24 (24.12) in dieser Normierung)

$$d_\lambda\zeta=(d_*-t_\delta)P(b_0(v_0|_\Omega))\ne0.\tag{25.26}$$

Somit $d_*\ne t_\delta$; der Nichtnullanteil von $P(b_0(v_0|_\Omega))$ ist vollständig bestimmt. Daraus folgt nicht $B(v_0)\ne0$: Die Y-Komponente kann diese Klasse aufheben. $v_0|_\Omega$ ist nicht als Element von $K'$ bekannt.

**hergeleitet (Prosa)** — Der Ω-Anteil des Zeugen liefert einen weiteren N-Filter. Aus $v_0|_\Omega\in N$ und (25.25) folgt $d_\delta(v_0|_\Omega)\in N$; da $m_0$ auf $B_*$ skalar wirkt und auf den anderen Blöcken $N_B=M_B$ invariant ist, gilt $m_0(v_0|_\Omega)\in N$. Also $\ell(v_0|_\Omega)\in N$. Insbesondere ist der noch zu kontrollierende Ω-Vektor $v_0|_\Omega$ nicht beliebig in $N$: Er bleibt auch nach einer Multiplikation mit der generischen Richtung in $N$, obwohl $b_0(v_0|_\Omega)$ nach (25.26) nicht in $M$ liegt. Eine Invarianz von ganz $N$ unter $\ell$ folgt daraus nicht. Zudem liefert (25.20),(25.25)

$$c_\delta^2 k=-\frac{1}{2b_d}(d_\delta-t_\delta)e_{\mathcal R}\in M.\tag{25.27}$$

Der letzte Schluss gilt, weil die linke Seite auf Ω getragen ist, $e_{\mathcal R}|_\Omega\in Z$ und $a_i Z\subseteq M$ nach K1. Die rechte Seite verschwindet auf Y, da $e_{\mathcal R}|_Y$ proportional zu $v_0|_Y$ ist. Damit ist die Verträglichkeit der Kettengleichung mit dem neuen Zeugen an dieser Stelle tatsächlich nachvollzogen, nicht einfach als Widerspruch ausgegeben.

**offen** — Für $\rho=2$ liefern die beiden Relationsspalten keinen Dimensionswiderspruch mehr. In diesem Fall ist die genaue Restkonfiguration (25.19)–(25.27) mit $v_0\notin J$, $a_k b_d\ne0$, $d_*\ne t_\delta$, $L\cap U=0$ und $\Xi(b_0v_0)=v_0$. Es genügte nun zum Beispiel, aus (25.19)–(25.25) für den speziellen Ω-Vektor $v=v_0|_\Omega$ die Inklusion $v\in N,\ \ell v\in N\Rightarrow b_0v\in M$ herzuleiten. Dies wäre eine **zusätzliche Aussage über diesen Vektor**, kein bereits vorhandener Satz über beliebige Vektoren von $N$. Alternativ genügte $b_d=0$ aus einer weiteren Eingabe- oder Blockidentität. Beide Möglichkeiten bleiben offen; (25.26) ist vielmehr eine explizite Gegenanforderung an jede solche Herleitung.

## 3. Status und Quellen

**hergeleitet (Prosa)** — Der neue Ausschluss betrifft ausschließlich das bewegte Profil mit $t_\lambda=0,\rho=1$. Der Normierungsfaktor in C24 ist korrekt; die entscheidende zusätzliche Verwendung der Ableitung ist (25.22). Bei $t_\lambda=0,\rho=2$ ist nun die gesamte Basis der linearen Relationen und der Y-Zeuge in der speziellen Kette festgelegt. Bei $t_\lambda=1$ sind sowohl der reine Lift als auch der echte Rangabfall enger gefasst. Der reine Lift zwingt einen festen tatsächlichen Y-Faserpunkt mit einer nichtnulligen Y-Quotientenklasse; ein echter Rangabfall mit Korrekturskalar $a_c\ne0$ zwingt dagegen $P_c'\ne0$. Für beide Lagen gilt $h^d+j\in H$ und $j\in HP_1$. Die drei verbleibenden Fälle sind nicht als realisierbare Verfahren dargestellt.

**übernommen (Quelle)** — Quellen am Main-SHA aus §0: C24 `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md`, §§0–3, insbesondere (24.1),(24.2),(24.5)–(24.19); SOL2 `erkundung/sol-m11-zwei/herleitung.md`, „Rahmen und Richtungsabschlüsse“, „Positiver Projektionsrang“, „Bewegte Rohnormale“, „Verbleibende Zweige“; SOL1 `erkundung/sol-m11/herleitung.md`, „Gemeinsame Blockrechnung“, (1)–(8); Übergabe `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §1.1 T7/T8/T17/K1, §2.2 D2*, §§5.2–5.4 L2/L4; C2 `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md`, §1 Q17 und §3 Q20; C4 K35a und C21 §3 als ausdrücklich in SOL2/SOL1 zitierte Ausgangsbausteine. Keine ausgeschlossenen Dateiarten als Quelle benutzt.

**offen** — Unabhängig gegenzulesen sind besonders (25.2), (25.7)–(25.8), (25.10)–(25.14) und der neue Ausschluss durch (25.21)–(25.22), außerdem (25.23)–(25.27). Die vorgegebenen restlichen SOL2-Profile und die benutzten vorangehenden Ausschlüsse wurden nicht neu enumeriert. Kein vollständiger Ausschluss des Tupels beansprucht.

| Marke | Profil (R,t_all,t_λ,ε_H,ρ) | Ergebnis und kleinste fehlende Aussage |
|---|---|---|
| **offen** | (1,1,1,1,1) | Reiner Lift: fester Y-Punkt und Nichtüberlappungsvektor (25.9)–(25.14) auszuschließen. Echter Rangabfall: (25.4)–(25.8), insbesondere bewegtes $P_c$; es genügte dort $P_c'=0$. |
| **offen** | (1,1,1,1,2) | Dieselbe Liftlage; beim echten Rangabfall zusätzlich der konkrete Zeuge (25.15) und (25.16),(25.17). Unverträglichkeit der beiden Alternativen mit Q17 und Blockkopplung fehlt. |
| **hergeleitet (Prosa)** | (1,1,0,1,1) | Ausgeschlossen: (25.21),(25.22) sind zwei unabhängige lineare Relationen auf $H$, entgegen $\rho=1$. |
| **offen** | (1,1,0,1,2) | Einzige spezielle Kette, vollständige Relationsbasis (25.21),(25.22) und Zeuge (25.24)–(25.27); es genügte $b_0(v_0|_\Omega)\in M$ oder $b_d=0$ unter diesen Bedingungen. |
