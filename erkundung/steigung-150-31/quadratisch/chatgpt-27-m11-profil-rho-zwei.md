Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: Ausschluss des bewegten Profils (1,1,0,1,2)

## 0. Fehlerkontrolle und Lesestand

**hergeleitet (Prosa)** — In den für diesen Auftrag benötigten Rechnungen aus C24 §2, C25 §2 und C26 §1 sowie in den verwendeten Block- und Rangidentitäten von SOL2 finde ich keinen weiteren algebraischen Fehler. Insbesondere stimmen der Normierungsfaktor in (25.18), die Vorzeichen in (25.22)–(25.27) und die Konstanz des Eingabekerns in (26.1)–(26.2). Die Aussage (25.26) wird in §3.1 unten nochmals unabhängig aus den Blockidentitäten hergeleitet. Dies ist keine vollständige unabhängige Kontrolle aller früheren Ausschlüsse in SOL2 oder der anderen Profile. Die Differentiation wird nur auf tatsächlich in J liegenden Vektoren in Eingabekoordinaten angewandt. Die beiden bewegten Richtungen werden nicht als konstant behandelt.

**übernommen (Quelle)** — Lesestand main: `75de9e849772ba2b8dc7079e30719f0bf6085efd` (Merge PR 451). Gelesen: `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md` (C24), `chatgpt-25-m11-bewegte-restprofile.md` (C25), `chatgpt-26-m11-zweite-relation.md` (C26), jeweils im selben C-Verzeichnis, sowie `erkundung/sol-m11-zwei/herleitung.md` (SOL2). Ergänzend: `erkundung/sol-m11/herleitung.md` (SOL1), Gemeinsame Blockrechnung (1)–(8), und `erkundung/steigung-150-31/uebergabe-chatgpt.md` (Übergabe), §§1.1, 2.2, 5.4. Die übrigen Bausteine werden in der in diesen Dateien ausgeschriebenen Form übernommen. Die ausgeschlossenen Dateien und Verzeichnisse wurden nicht aufgerufen. Derselbe generische Scherrahmen SC, FE, $2\ne0$ über $F=F_0(z)$, mit dem bezüglich z konstanten generischen Richtungsparameter T in $F_0$. Keine Änderung des Repositories, kein Rahmenwechsel, kein Lean.

**hergeleitet (Prosa)** — Ergebnis: (a) liefert den stärkeren Kettenabschluss $m_0^2k+v_0\in HP_1$, aber keine unmittelbar unabhängige dritte Relationsspalte. Bei (b) ist das gesamte Bild $Q(\ker u)$ bereits die bekannte Gerade $Fg_\delta$. (c) führt dagegen zum vollständigen Widerspruch: Der Y-Träger von $v_0$ liegt wegen $b_d\ne0$ auf einer einzigen festen Y-Faser; deren durch den Quotienten erzwungenes $m_0$-Niveau identifiziert ihren Punkt mit $P_*$. Das ergibt $t_\delta=d_*$, entgegen (25.26). Die beiden anderen bewegten Restprofile werden nicht untersucht.

**übernommen (Quelle)** — Notation und Daten aus SOL2, „Rahmen und Richtungsabschlüsse“, „Positiver Projektionsrang“, „Bewegte Rohnormale“ und „Verbleibende Zweige“, sowie C24 §0, C25 §0: $K'=S=JP_1$, $\dim K'=21$, $\dim K''=34$, $\dim J=11$, $\dim H=4$, $s=e=h_*=0$, $\rho=2$, $\dim HP_1=10$, $\dim HP_2=18$, $\dim Z=12$, $d=d_\Omega=R=1$. Es gelten $L=Fv_0=\ker(B|_{K'})$, $P:F^r\to F^r/K''$, $B(x)=P(b_0x)$ auf $K'$, $U=K'\cap F^\Omega$, $M=K''\cap F^\Omega$, $N=U\oplus Z$, $K''=K'+M$, $\dim M/N=1$, $\Xi(M)=L$, $\ker\Xi=K'\oplus Z$. Ferner $L\cap J=L\cap U=0$, $\Xi(b_0v_0)=v_0$, $c_\lambda v_0\in M$. Mit $\Xi(\eta)=v_0$ für $\eta\in M$ setze $\zeta=P(\ell\eta)\ne0$. Für $y\in K''$ gilt $\Xi(y)=qv_0\Rightarrow P(\ell y)=q\zeta$ (SOL1 (1)–(5); C24 (24.1)–(24.2)). Auf $B_*$ ist $m_0=a_\mu=t_*$, und $m_0M\subseteq M$. Auf den anderen Blöcken ist $M_B=N_B$ unter den Fasermultiplikatoren invariant.

**übernommen (Quelle)** — Die Rohnormale $n(z)=n^{(0)}+zn^{(1)}=(-t_*,\mu_1,\mu_2)$ ist echt bewegt. In $\mu'=\alpha_d\mu+\beta_d\lambda$ gilt $\beta_d\ne0$. Der gemeinsame affine Nullpunkt $P_*$ der beiden konstanten Normalen erfüllt $\mu(P_*)=t_*$ für den gesamten Scherparameter. Es ist $\ell_*=\lambda(P_*)$. Auf $B_*$ gelten $c_\mu\ne0$ und $b_0(\ell-\ell_*)=\alpha_d(\ell-\ell_*)-c_\lambda$. Fundstelle: SOL1, „Projektion in der Nullrichtung“, (3)–(4).

**übernommen (Quelle)** — Im aktuellen Profil gilt $u_\delta(H)=0$, $u_\mu|_H=\varphi v_0$, $E=\langle v_0,d_\delta v_0\rangle$ mit $d_\delta=a_\delta$, $B(d_\delta v_0)\ne0$. Die Richtungen $\delta,\mu$ sind unabhängig. Der gemeinsame Kern $C=\ker\varphi=H_e$ hat Dimension drei; $\psi(C)=0$ und sämtliche gerichteten ersten und zweiten Fehler auf C sind null. Nach C26 (26.1)–(26.2) ist seine Eingabebasis bezüglich z konstant. Für $h\in H$ mit $\varphi(h)=1$ gibt es nach C25 (25.19)–(25.20) einen Vektor $k\in D_{d_\delta}(H)\setminus\{0\}$ mit $h^d=\nabla h=y+m_0k$, $y\in H$, $a_k=\varphi(k)\ne0$ und

$$j_2=m_0^2 k+v_0\in J.$$

**übernommen (Quelle)** — Weiter seien $\delta'=a_d\delta+b_d\mu$, $s_\delta=\varphi(d_\delta k)/a_k$, $t_\delta=s_\delta+b_d/a_k$, $x=(d_\delta-s_\delta)k\in C\setminus\{0\}$ und $g_\delta=(d_\delta-t_\delta)v_0$. C25 (25.20), (25.24)–(25.25) liefern

$$E\cap U=Fg_\delta,\quad B(g_\delta)\ne0,\quad q_Y=1,\quad w_\delta(h')=\tfrac{a_k}{2}\varphi(h')g_\delta\quad(h'\in H),$$

$$e_{\mathcal R}=a_k^2 b_d(d_\delta-s_\delta)v_0,\quad e_{\mathcal R}|_Y=a_k b_d^2 v_0|_Y\ne0,\quad e_{\mathcal R}|_\Omega\in Z.$$

**hergeleitet (Prosa)** — Insbesondere ist $b_d\ne0$ und $t_\delta-s_\delta\ne0$. Damit ist die tatsächliche Nullrichtung $\delta$ echt bewegt in der präzisen Form, dass $\delta,\delta'$ über F unabhängig sind. In der Basis $(\delta,\mu)$ haben sie die Koeffizientenspalten $(1,0)^t$ und $(a_d,b_d)^t$; die Determinante beträgt $b_d\ne0$. Hier ist keine Umkehrung „Ableitung null ⇒ konstant“ erforderlich, auch nicht in positiver Charakteristik.

## 1. Hebel (a): Ableitung der zweiten linearen Relationsspalte

### 1.1 Vereinfachung der Basis

**übernommen (Quelle)** — Die Ableitung $\nabla(q_z\xi)=q_z\dot\xi$ auf J erfüllt die Leibnizregel und $\nabla C\subseteq C$ (C26 §1). Für eine formale Linearform A mit möglicherweise bewegten Koeffizienten und $v\in H$ gilt nach C26 (26.3), C25 (25.2):

$$\nabla(A(a)v)=A(a)\nabla v+\dot A(a)v+u_A(v).$$

**hergeleitet (Prosa)** — Zur Verkürzung der Zwischenrechnung setze $a=a_k$, $b=b_d$, $s_1=s_\delta$, $t_1=t_\delta$, $D_1=X_\delta-s_1X_0$ und $D_1(a)=d_\delta-s_1$ (dieser formale Name $D_1$ ist nur in §1 lokal und bezeichnet nicht den früheren Paarraum). In $\nabla k=a m_0k+y_1$, $y_1\in H$, zerlege $y_1=\chi k+c$ mit $c\in C$ und $\chi=\varphi(y_1)/a$. Die Bezeichnung $a$ für den Skalar in §1 ist nicht der Auswertungsvektor; in $D_1(a)$ und in $\operatorname{ev}$ bleibt die übliche Polynomauswertung gemeint. Definiere ferner

$$w_1=a x+b k,\qquad l_1=a_d s_1-s_1',\qquad c_1=\nabla x-(\chi+a_d)x\in C.$$

**hergeleitet (Prosa)** — Die in C25 (25.21),(25.22) erhaltene Basis der linearen Relationen auf H kann durch Subtraktion von $(\chi+a_d)r_1$ aus $r_2$ ersetzt werden. Die expliziten Zwischenformen sind

$$r_1=D_1k-X_0x,$$
$$r_2=(\chi+a_d)D_1k+D_1c+X_\mu w_1+l_1X_0k-X_0\nabla x,$$
$$\widetilde r_2=r_2-(\chi+a_d)r_1=D_1c+X_\mu w_1+l_1X_0k-X_0c_1.\tag{27.1}$$

**hergeleitet (Prosa)** — Der Vektor $w_1$ liegt in H, und $\varphi(w_1)=ab\ne0$. Die Koeffizientenableitung von $D_1$ in den ursprünglichen festen Variablen ist

$$\dot D_1=a_d X_\delta+b X_\mu-s_1'X_0=a_d D_1+bX_\mu+l_1X_0.\tag{27.2}$$

**hergeleitet (Prosa)** — Der Ableitungsterm von $w_1$ ist vollständig bestimmbar bis auf einen Vektor in H:

$$\begin{aligned}
\nabla w_1&=a'x+a\nabla x+b'k+b\nabla k\\
&=ab m_0k+w_H,\\
w_H&=a'x+a\nabla x+b'k+b y_1\in H.
\end{aligned}\tag{27.3}$$

### 1.2 Ableitung und der neue Kettenabschluss

**hergeleitet (Prosa)** — Wende nun $\nabla$ auf die Nullauswertung von $\widetilde r_2$ an. Alle Ausgangssummanden liegen in J. Auf $c\in C$ ist der erste Fehler null, und auf $w_1\in H$ gilt $u_\mu(w_1)=abv_0$. Also lauten die vier Beiträge exakt

$$\begin{aligned}
\nabla(D_1(a)c)&=D_1(a)\nabla c+\dot D_1(a)c,\\
\nabla(m_0 w_1)&=m_0\nabla w_1+a_{\mu'}w_1+u_\mu(w_1)\\
&=ab(m_0^2k+v_0)+m_0w_H+a_{\mu'}w_1,\\
\nabla(l_1 k)&=l_1'k+l_1 a m_0k+l_1y_1,\\
\nabla(-c_1)&=-\nabla c_1.
\end{aligned}\tag{27.4}$$

**hergeleitet (Prosa)** — Die H-Anteile der beiden letzten Ableitungen bleiben dank $\nabla C\subseteq C$ in H. Setze formal

$$R_* = D_1\nabla c+\dot D_1 c+X_\mu w_H+X_{\mu'}w_1+l_1 a X_\mu k+l_1'X_0 k+l_1 X_0y_1-X_0\nabla c_1.$$

**hergeleitet (Prosa)** — Dann liegt $R_*$ in $H\otimes\mathcal P_1$ und die abgeleitete Nullgleichung ist

$$0=ab j_2+\operatorname{ev}(R_*).\tag{27.5}$$

**hergeleitet (Prosa)** — Weil $ab\ne0$, folgt die neue Verschärfung der Kettengleichung:

$$\boxed{m_0^2k+v_0=j_2\in HP_1.}\tag{27.6}$$

**hergeleitet (Prosa)** — In der Ergänzung $J=HP_1\oplus G$, $\dim G=1$ aus SOL2, „Rahmen und Richtungsabschlüsse“, muss also die G-Komponente von $j_2$ verschwinden. Dagegen ist die Zugehörigkeit $m_0^2k\in HP_1$ nicht hergeleitet (sie wäre wegen $v_0\notin J$ sogar unmöglich). Es wird insbesondere keine Anwendung von $\nabla$ auf den einzeln möglicherweise nicht in J liegenden Vektor $m_0^2k$ vorgenommen.

### 1.3 Warum daraus noch keine dritte unabhängige Relation folgt

**hergeleitet (Prosa)** — Wähle einen formalen linearen Vertreter $Q_{j_2}\in H\otimes\mathcal P_1$ des Vektors $j_2$. Die neue Relationsspalte lautet $r_3=abQ_{j_2}+R_*$. Ist $\rho=2$, muss sie in $\langle r_1,\widetilde r_2\rangle$ liegen. Aber (27.5) liefert bereits den zulässigen Vertreter $Q_{j_2}=-R_*/(ab)$. Mit dieser Wahl verschwindet $r_3$ formal. Jeder andere Vertreter unterscheidet sich um eine lineare Relation auf H. Somit erzeugt diese direkte Ableitung ohne zusätzliche Kontrolle des Vertreters keinen unabhängigen dritten Relationsvektor. Der störende Term ist exakt $abj_2$; er ist nicht nullgesetzt und nicht durch einen H-Vektor ersetzt worden.

**offen** — Für Hebel (a) allein fehlt ein Widerspruch zwischen (27.6) beziehungsweise dem expliziten Vertreter aus (27.5) und einer unabhängig hergeleiteten Einschränkung an $j_2=m_0^2k+v_0$. Beispielsweise würde $j_2\notin HP_1$ genügen. Die reine Ableitungsrechnung gibt diesen Widerspruch nicht. Deshalb folgt wie im Auftrag vorgesehen Hebel (b).

## 2. Hebel (b): zweiter Fehler eines Tripels im Kern des ersten Fehlers

### 2.1 Der ganze Kern, nicht nur ein einzelner Zeuge

**übernommen (Quelle)** — Wegen $h_*=s=0$ erzeugen die drei Koszul-Familien auf H den gesamten Syzygienraum $J^3_0$, und $\dim J^3_0=12=3\dim H$. Fundstellen: SOL2, „Rahmen und Richtungsabschlüsse“, und Übergabe §1.1. Die Familien können in den Richtungen $\delta,\mu$ gewählt werden; das ist lediglich eine Schreibweise der formalen Koordinaten im selben Rahmen. Definiere

$$\begin{aligned}
s_\delta(v)&=(-d_\delta v,\delta_1v,\delta_2v),\\
s_\mu(v)&=(-m_0v,\mu_1v,\mu_2v),\\
s_{\delta,\mu}(v)&=(0,\mu_1d_\delta v-\delta_1m_0v,\mu_2d_\delta v-\delta_2m_0v).
\end{aligned}$$

**hergeleitet (Prosa)** — Alle drei sind Syzygien, und die summierte lineare Abbildung $H^3\to J^3_0$ ist surjektiv und wegen der gleichen Dimensionen injektiv. Nach den in SOL2 ausgeschriebenen Koszul-Fehlerformeln (auch Übergabe §2.2; C26 (26.13)) ergeben sich für $v\in H$

$$u(s_\delta(v))=0,\quad u(s_\mu(v))=-\varphi(v)v_0,\quad u(s_{\delta,\mu}(v))=-d_\delta\varphi(v)v_0.\tag{27.7}$$

**hergeleitet (Prosa)** — Wegen der Unabhängigkeit von $v_0,d_\delta v_0$ (erstes B-Bild null, zweites nichtnull) hat somit jedes Tripel im Kern von u eindeutig die Form

$$s=s_\delta(v_1)+s_\mu(v_2)+s_{\delta,\mu}(v_3),\qquad v_1\in H,\ v_2,v_3\in C.\tag{27.8}$$

**hergeleitet (Prosa)** — Insbesondere ist $\dim\ker(u|_{J^3_0})=4+3+3=10$. Der gesamte Kern ist hier lokalisiert, nicht nur ein Teilraum. Für $v\in C$ verschwinden beide gerichteten Fehler und beide gerichteten zweiten Fehler nach C26 §1. Direktes Ausmultiplizieren mit der Definition von Q in Übergabe §2.2 liefert

$$Q(s_\delta(v))=-w_\delta(v),\qquad Q(s_\mu(v))=-w_\mu(v),$$

$$Q(s_{\delta,\mu}(v))=m_0w_\delta(v)-d_\delta w_\mu(v)+c_\mu u_\delta(v)-c_\delta u_\mu(v).\tag{27.9}$$

**hergeleitet (Prosa)** — Die zweite Gleichung in (27.9) für die dritte Familie ist dieselbe Ausmultiplikation wie C19 (19.5), in SOL1, „Projektion in der Nullrichtung“, ausgeschrieben. Auf C ist sie null. Für $s$ aus (27.8) bleibt daher genau

$$Q(s)=-w_\delta(v_1)=-\frac{a_k}{2}\varphi(v_1)g_\delta.\tag{27.10}$$

**hergeleitet (Prosa)** — Es folgt die exakte globale Fehlerbildgleichung

$$\boxed{Q(\ker u)=Fg_\delta=E\cap U.}\tag{27.11}$$

**hergeleitet (Prosa)** — Damit ist die Inklusion aus L4 für den gesamten Syzygienraum hier ausgeschöpft. Ein bloßer Nachweis $u(s)=0$ liefert keinen zweiten Fehler außerhalb der bekannten Geraden. Das gilt auch für Linearkombinationen der Tripel, deren Koeffizienten sich im Scherparameter bewegen.

### 2.2 Konkretes Tripel und direkte L4-Kontrolle

**hergeleitet (Prosa)** — Wähle $s=s_\delta(k)$. Dies ist als Tripel gerade die Nullrelation $r_1$ aus (25.21): ihr nullter Koeffizient ist $-s_\delta k-x=-d_\delta k$. Nach (27.7) ist $u(s)=0$ und nach (27.10)

$$Q(s)=-\tfrac{a_k^2}{2}g_\delta\ne0.\tag{27.12}$$

**hergeleitet (Prosa)** — Die direkte Kontrolle über die Tripelableitung bestätigt insbesondere alle Bewegungsfaktoren. Da $u_\delta(k)=0$, liefert (25.2) nach Differentiation der Komponenten von s

$$\nabla s=s_\delta(\nabla k)+s_{\delta'}(k).$$

**hergeleitet (Prosa)** — Dabei ist $\nabla k=a_km_0k+y_1\in H_\delta$, denn $k,d_\delta k\in H$ und deshalb $m_0k,m_0d_\delta k\in J$. Nach der Produktidentität in C24 (24.7) beziehungsweise C25 §2.2,

$$u_\delta(m_0k)=\varphi(d_\delta k)v_0-a_k d_\delta v_0=-a_k(d_\delta-s_\delta)v_0.$$

**hergeleitet (Prosa)** — Somit gilt unter Einschluss des bewegten Richtungsanteils

$$\begin{aligned}
u(\nabla s)&=-u_\delta(\nabla k)-u_{\delta'}(k)\\
&=a_k^2(d_\delta-s_\delta)v_0-a_k b_d v_0\\
&=a_k^2(d_\delta-t_\delta)v_0=a_k^2g_\delta.
\end{aligned}$$

**hergeleitet (Prosa)** — L4 für Tripel (Übergabe §5.4) ergibt $2Q(s)=-u(\nabla s)$ und reproduziert genau (27.12). Insbesondere darf der Term $-a_kb_dv_0$ hier nicht weggelassen werden; andernfalls erhielte man den falschen Schluss $(d_\delta-s_\delta)v_0\in U$, im Widerspruch zum Y-Zeugen. Die vollständige Rechnung ist mit (24.8) verträglich.

**offen** — Für Hebel (b) allein fehlt eine zusätzliche Rechnung, die den Koeffizienten eines zweiten Fehlers in (27.10) mit einer anderen Brent- oder Projektionsbedingung in Konflikt bringt (etwa $B(Q(s_\delta(k)))=0$). Die reine L4-Bildinklusion ist durch (27.11) ausgeschöpft. Deshalb folgt wie vorgegeben Hebel (c).

## 3. Hebel (c): Quotientenoperator und die einzige Y-Faser

### 3.1 Kontrolle der Nichtnullprojektion aus (25.26)

**hergeleitet (Prosa)** — Schreibe $v=v_0|_\Omega$ und $y=v_0|_Y$, jeweils durch null auf den übrigen Koordinaten fortgesetzt, also $v_0=v+y$. Diese beiden Vektoren werden nicht als Elemente von K' vorausgesetzt. Deshalb wird auf ihnen P und nicht die nur auf K' definierte Abbildung B angewandt. Es ist $y\ne0$ wegen $L\cap U=0$; außerdem ist $g_\delta=(d_\delta-t_\delta)v$ auf Ω getragen. Der Q17-Zeuge (25.25) ergibt $ (d_\delta-s_\delta)v\in Z$. Zusammen mit $g_\delta\in U$ folgt

$$(t_\delta-s_\delta)v=(d_\delta-s_\delta)v-g_\delta\in U\oplus Z=N.$$

**hergeleitet (Prosa)** — Da $t_\delta-s_\delta=b_d/a_k\ne0$, erhält man $v\in N\subseteq M$ (auch $d_\delta v\in N$). Diese Rechnung verwendet die Nichtnullheit von $b_d$ aus dem expliziten Q17-Zeugen und nicht eine hypothetische Invarianz von ganz N unter $d_\delta$.

**hergeleitet (Prosa)** — Schreibe $\delta=d_\lambda\lambda+d_\mu\mu$ mit $d_\lambda\ne0$. Setze $d_*=d_\delta(P_*)=d_\lambda\ell_*+d_\mu t_*$. Da $b_0v_0\in K''$ und $\Xi(b_0v_0)=v_0$, liefert SOL1 (1)

$$P(\ell b_0v_0)=\zeta\ne0.$$

**hergeleitet (Prosa)** — Der Multiplikator $m_0$ stabilisiert K'' (C24 §1.1). Folglich $P(m_0b_0v_0)=0$ und $P(b_0v_0)=0$. Daher

$$\begin{aligned}
B(g_\delta)&=P(b_0(d_\delta-t_\delta)v_0)\\
&=d_\lambda P(\ell b_0v_0)+d_\mu P(m_0b_0v_0)-t_\delta P(b_0v_0)\\
&=d_\lambda\zeta\ne0.
\end{aligned}\tag{27.13}$$

**hergeleitet (Prosa)** — Auf $B_*$ ist $d_\delta-d_*=d_\lambda(\ell-\ell_*)$. SOL1 (4) liefert dort die exakte Zwischenrechnung

$$b_0(d_\delta-d_*)=\alpha_d(d_\delta-d_*)-d_\lambda c_\lambda,$$

$$\begin{aligned}
b_0g_\delta&=b_0(d_\delta-d_*)v+(d_*-t_\delta)b_0v\\
&=\alpha_d g_\delta+(d_*-t_\delta)(b_0-\alpha_d)v-d_\lambda c_\lambda v.
\end{aligned}\tag{27.14}$$

**hergeleitet (Prosa)** — Auf dem Ausnahmeblock liegen die Einschränkungen von $g_\delta,v,c_\lambda v$ in $M_{B_*}$: $g_\delta\in U$, $v\in N$, und $c_\lambda v=c_\lambda v_0\in M$ (die c-Produkte verschwinden auf Y). Außerhalb des Ausnahmeblocks sind die Räume $M_B$ unter den Fasermultiplikatoren invariant. Deshalb verschwinden dort die projizierten Beiträge aller Vektoren in (27.14), auch wenn die punktweise Gleichung selbst nur auf $B_*$ gebraucht wird. Projektion von (27.14) und Vergleich mit (27.13) ergibt erneut (25.26):

$$\boxed{d_\lambda\zeta=(d_*-t_\delta)P(b_0v)\ne0.}\tag{27.15}$$

**hergeleitet (Prosa)** — Insbesondere gelten gleichzeitig $d_*\ne t_\delta$ und $P(b_0v)\ne0$. Der letzte Vektor liegt in $P(F^\Omega)$. Der Beweis dieses Abschnitts nimmt weder den Ausschluss noch die später hergeleitete Lage der Y-Faser vorweg.

### 3.2 Neue Beobachtung: der Y-Träger ist genau eine Faser

**hergeleitet (Prosa)** — Sei $\mathcal Y_0$ die Menge der a-Faserpunkte auf Y, deren Faser den Träger von $v_0|_Y$ trifft. Sie ist nichtleer. Die Punkte auf Y sind in den ursprünglichen affinen Koordinaten $a_1,a_2$ konstant im Scherparameter: An einer Rang-eins-Stelle sind die beiden Rohspalten proportional, und die Verhältnisse $(A_i+zB_i)/(A_0+zB_0)$ sind dort konstant. Dies ist auch die in C25 (25.13) verwendete Eigenschaft. Die Trägermenge ist über dem Funktionenkörper F zu verstehen, nicht nach Spezialisierung von z; ein nichtnulliger Eintrag kann in F gekürzt werden.

**hergeleitet (Prosa)** — Aus $g_\delta\in U$ folgt $(d_\delta-t_\delta)y=0$. Daher gilt für jeden Punkt $P_Y\in\mathcal Y_0$ die Identität $\delta(P_Y)=t_\delta$. Seien $P_1,P_2\in\mathcal Y_0$, und schreibe $\Delta=P_1-P_2$ in den ursprünglichen beiden affinen Koordinaten. Dann

$$\delta\cdot\Delta=0,\qquad \delta'\cdot\Delta=0,$$

**hergeleitet (Prosa)** — wobei die zweite Identität durch z-Ableitung der ersten folgt, da $\Delta$ konstant ist. Mit $\delta'=a_d\delta+b_d\mu$ liefert dies die vollständige Matrixgleichung

$$\begin{pmatrix}\delta_1&\delta_2\\ a_d\delta_1+b_d\mu_1&a_d\delta_2+b_d\mu_2\end{pmatrix}\binom{\Delta_1}{\Delta_2}=0,\qquad \det=b_d(\delta_1\mu_2-\delta_2\mu_1)\ne0.\tag{27.16}$$

**hergeleitet (Prosa)** — Somit $\Delta=0$. Die Menge $\mathcal Y_0$ besteht aus genau einem Punkt, den ich mit $P_Y$ bezeichne. Es gilt

$$\boxed{0\ne y\in F^{Y_{P_Y}},\quad P_Y\text{ konstant in }z,\quad t_\delta=\delta(P_Y).}\tag{27.17}$$

**hergeleitet (Prosa)** — Dies verschärft die bisherige bloße Niveaugerade in (24.8). Die Richtung $\delta$ kann sich bewegen; gerade deshalb kann diese Niveaugerade nicht dauerhaft zwei verschiedene konstante Y-Punkte enthalten. Keine Charakteristik-null-Annahme ist erforderlich: Es wurde nur eine Identität mit konstantem Differenzvektor differenziert, und die Determinante ist im Funktionenkörper nichtnull.

### 3.3 Eigenwert der Y-Komponente

**übernommen (Quelle)** — Nach C24 (24.1) stabilisiert der diagonale Multiplikator $m_0$ den Raum K'', also induziert er einen diagonaliserbaren Operator $\bar m_0$ auf $F^r/K''$ mit $\bar m_0 P(f)=P(m_0f)$ für alle $f\in F^r$. C25 (25.10) ergibt die Inklusion $P(F^\Omega)\subseteq\ker(\bar m_0-t_*I)$. Zur Erinnerung: Auf jedem Block $B\ne B_*$ gilt $M_B=F^B$, weil $c_\lambda J\subseteq M$ (T17), der auf B invertierbare faserkonstante Multiplikator $c_\lambda$ den Raum $M_B$ stabilisiert und T7 durch Restriktion $F^B=K'|_B+\Theta(J^3)|_B$ liefert. Auf $B_*$ wirkt $m_0$ als der Skalar $t_*$. Damit ist (25.10) unabhängig von der reinen Liftlage des anderen Profils; es gilt auch hier. Fundstellen: C25 §1.3 (25.10), SOL1, Gemeinsame Blockrechnung, Übergabe §1.1 (T7,T17).

**hergeleitet (Prosa)** — Setze $\xi_\Omega=P(b_0v)$ und $\xi_Y=P(b_0y)$. Wegen $B(v_0)=0$ und $v_0=v+y$ gilt

$$\xi_Y=-\xi_\Omega\ne0.\tag{27.18}$$

**hergeleitet (Prosa)** — Die Nichtnullheit stammt exakt aus (27.15). Weil $b_0v$ auf Ω getragen ist, liefert (25.10) $\bar m_0\xi_\Omega=t_*\xi_\Omega$. Folglich $\bar m_0\xi_Y=t_*\xi_Y$. Andererseits ist $b_0y$ nach (27.17) auf der einzigen Y-Faser $Y_{P_Y}$ getragen. Dort ist $m_0=\mu(P_Y)$, also

$$\bar m_0\xi_Y=P(m_0b_0y)=\mu(P_Y)\xi_Y.$$

**hergeleitet (Prosa)** — Da $\xi_Y\ne0$, müssen die beiden Eigenwerte gleich sein:

$$\boxed{\mu(P_Y)=t_*.}\tag{27.19}$$

**hergeleitet (Prosa)** — Der Schritt verlangt nicht $y\in K'$ oder $b_0y\in K''$; letztere Zugehörigkeit ist wegen (27.18) sogar ausgeschlossen. Es wird nur die Quotientenprojektion P mit $m_0$ vertauscht. Eine entsprechende Vertauschung mit $\ell$ oder $b_0$ findet nicht statt. Die volle Diagonalisierbarkeit aus (24.1) wäre für diesen Schritt stärker als nötig; die wohldefinierte Quotientenwirkung und die t_*-Eigenlage reichen aus.

### 3.4 Identifikation des Punktes und Widerspruch

**hergeleitet (Prosa)** — Nach SOL1 (3)–(4) gilt für den konstanten affinen Schnittpunkt $P_*$ der Rohnormalen $\mu(P_*)=t_*$. Nach (27.19) ist daher $\mu\cdot(P_Y-P_*)=0$. Beide Punkte sind konstant in den ursprünglichen a-Koordinaten. Differentiere wiederum diese Identität; dann ist auch $\mu'\cdot(P_Y-P_*)=0$. Die beiden Zeilen sind unabhängig: Aus $\mu'=\alpha_d\mu+\beta_d\lambda$ mit $\beta_d\ne0$ ergibt sich

$$\det\begin{pmatrix}\mu_1&\mu_2\\ \mu_1'&\mu_2'\end{pmatrix}=\beta_d(\mu_1\lambda_2-\mu_2\lambda_1)\ne0.$$

**hergeleitet (Prosa)** — Also folgt durch Lösen des homogenen Zweiersystems

$$\boxed{P_Y=P_*}.\tag{27.20}$$

**hergeleitet (Prosa)** — Äquivalent: Die konstante homogene Spalte $(1,P_Y)$ liegt im Kern von $n^{(0)}+zn^{(1)}$; weil sie konstant ist, liegt sie im gemeinsamen Kern beider konstanten Normalen. Deren einziger gemeinsamer affiner Punkt ist $P_*$. Damit ist die Identifikation auch durch Koeffizientenvergleich möglich, ohne einen Schluss von verschwindenden Ableitungen auf konstante Funktionen zu benutzen.

**hergeleitet (Prosa)** — Aus (27.17) und (27.20) folgt schließlich

$$t_\delta=\delta(P_Y)=\delta(P_*)=d_*.$$

**hergeleitet (Prosa)** — Einsetzen in (27.15) ergibt

$$0\ne d_\lambda\zeta=(d_*-t_\delta)P(b_0v)=0,$$

**hergeleitet (Prosa)** — Widerspruch. **Das gesamte bewegte Profil $(1,1,0,1,2)$ ist ausgeschlossen.** Der neue Schluss benötigt weder $b_0(v_0|_\Omega)\in M$ noch $b_d=0$ als zusätzliche Annahme. Vielmehr erzwingt die vorhandene Nichtnullprojektion zusammen mit der bewegten Nullrichtung genau die bisher fehlende Gleichheit $t_\delta=d_*$. Die aus (a) neu erhaltene Bedingung (27.6) und die in (b) vollständig bestimmte zweite Fehlergerade sind für den Widerspruch nicht erforderlich. Der Auftrag endet nach dem tragenden Hebel (c).

## 4. Status und Quellen

**hergeleitet (Prosa)** — Unter den übernommenen Herleitungen der vorangehenden Dateien fällt das letzte bewegte Profil mit $t_\lambda=0$ und $\rho=2$. Der wesentliche neue Schritt ist (27.16)–(27.20). Für die Gegenlesung empfiehlt sich insbesondere die Kombination von $P(b_0v)\ne0$ und $B(v_0)=0$ in (27.18): Dort kann die Y-Komponente nicht einfach verworfen werden, sondern ihre nichtnullige Quotientenklasse bestimmt das Niveau der einzigen Y-Faser. Gerade der fehlende Nachweis einer globalen Invarianz unter $b_0$ wird nicht benötigt. Der frühere Ausschluss für $\rho=1$ bleibt unverändert. Kein Anspruch auf einen vollständigen Ausschluss des Tupels; die Profile $(1,1,1,1,1)$ und $(1,1,1,1,2)$ mit bewegter Rohnormale sind außerhalb des Auftrags. Kein weiterer Hebel nach (c) untersucht.

**übernommen (Quelle)** — Quellen am in §0 genannten Main-SHA, jeweils mit den benutzten Abschnitten: C24 `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md`, §1.1 (24.1)–(24.2), §2 (24.5)–(24.12); C25 `erkundung/steigung-150-31/quadratisch/chatgpt-25-m11-bewegte-restprofile.md`, §1.1 (25.1)–(25.2), §1.3 (25.10)–(25.13), §§2.1–2.4 (25.18)–(25.27); C26 `erkundung/steigung-150-31/quadratisch/chatgpt-26-m11-zweite-relation.md`, §1 (26.1)–(26.2), §2 (26.3), §3 (26.13); SOL2 `erkundung/sol-m11-zwei/herleitung.md`, „Rahmen und Richtungsabschlüsse“, „Positiver Projektionsrang“, „Bewegte Rohnormale“, „Verbleibende Zweige“; SOL1 `erkundung/sol-m11/herleitung.md`, „Gemeinsame Blockrechnung“, (1)–(8); Übergabe `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §1.1 (T7/T17/K1), §2.2 (D2*, Definitionen u,Q), §5.4 (L4 für Tripel und feste Richtungen). Q17 wird in der Fassung SOL2, „Verbleibende Zweige“, mit der expliziten Auswertung C24 (24.10), C25 (25.24)–(25.25) benutzt. Die ausgeschlossenen Dateien wurden nicht aufgerufen. Keine Repository-Änderung, kein Rahmenwechsel, kein Lean.

| Marke | Hebel | Ergebnis und Grenze |
|---|---|---|
| **hergeleitet (Prosa)** | (a) Ableitung von r₂ | (27.4)–(27.6): $m_0^2k+v_0\in HP_1$. Keine unmittelbar dritte unabhängige Relation, da der Vertreter von $j_2$ den Term $R_*$ aufnehmen kann. |
| **hergeleitet (Prosa)** | (b) Tripel im Kern von u | (27.7)–(27.12): $Q(\ker u)=Fg_\delta=E\cap U$. L4 allein liefert keine weitere Fehlerdimension. |
| **hergeleitet (Prosa)** | (c) Quotientenoperator | **Ausgeschlossen:** (27.15) erzwingt eine nichtnullige Y-Quotientenklasse; (27.16)–(27.20) identifizieren die einzige Y-Faser mit $P_*$. Also $t_\delta=d_*$, Widerspruch zu (27.15). |
