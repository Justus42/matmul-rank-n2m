Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: gemeinsamer Quotientenausschluss von Lift und Rangabfall

## 0. Lesestand, Fehlerkontrolle und Ergebnis

**hergeleitet (Prosa)** — In den für diese Rechnung verwendeten Eingängen von C24–C27 und SOL2 finde ich keinen weiteren algebraischen Fehler. Insbesondere wird (25.10) unten erneut hergeleitet, und die Blockformel SOL1 (4) wird nur auf dem Ausnahmeblock angewandt. Die entscheidende Unterscheidung ist diejenige zwischen dem tatsächlichen Träger eines Vektors und dem Träger seiner Quotientenklasse. Aus der Eigenlage der Quotientenklasse darf im Allgemeinen nicht auf die Eigenlage des Vektors geschlossen werden. Der Schluss in C27 §3 ist davon nicht betroffen, da dort vorab die Einfaserigkeit des tatsächlichen Y-Trägers hergeleitet wurde. Eine solche Einfaserigkeit wird hier nicht angenommen.

**übernommen (Quelle)** — Main beim Abruf: `1e51805f92167d66d05040f35b9ec7cd632d1fa9`. Gelesen: `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md` (C24), `chatgpt-25-m11-bewegte-restprofile.md` (C25), `chatgpt-26-m11-zweite-relation.md` (C26), `chatgpt-27-m11-profil-rho-zwei.md` (C27) im selben Verzeichnis, sowie `erkundung/sol-m11-zwei/herleitung.md` (SOL2). Die Inhalte von C24–C26 und SOL2 sind identisch mit denen am zuvor gelesenen Main-Commit `75de9e849772ba2b8dc7079e30719f0bf6085efd`; ebenso SOL1 und die Übergabe. Ergänzend benutzt: `erkundung/sol-m11/herleitung.md` (SOL1), Gemeinsame Blockrechnung (1)–(5), und `erkundung/steigung-150-31/uebergabe-chatgpt.md` (Übergabe), §1.1 T7/T17/K1, §2.2 D2*. Die ausgeschlossenen Dateien und Verzeichnisse wurden nicht aufgerufen. Keine Änderung des Repositories, kein Rahmenwechsel, kein Lean. Es handelt sich nicht um eine vollständige unabhängige Kontrolle aller früheren Ausschlüsse.

**hergeleitet (Prosa)** — Ergebnis: Die beiden Profile $(1,1,1,1,1)$ und $(1,1,1,1,2)$ entfallen vollständig. Ein gemeinsamer Quotientenschluss erfasst beide Werte von $\rho$ und beide Lift-/Rangabfallalternativen. Der Schluss verlangt weder die quadratische Zeugenbedingung bei $\rho=2$ noch $q_Y=1$. Anders als in C27 muss hier die Quotientenprojektion sowohl der Y-Komponente selbst als auch ihrer Multiplikation mit $b_0$ betrachtet werden. Das liefert die bisher fehlende Kopplung.

## 1. Gemeinsame Eingänge und Lokalisierung der beiden Projektionen

### 1.1 Notation

**übernommen (Quelle)** — Es gilt das Tupel $(v,g,d,e,h_*,n,s)=(4,0,1,0,0,4,0)$ bei $m=11,r=54$, im gemeinsamen generischen Scherrahmen SC, FE, $2\ne0$. Bezeichnungen aus SOL2, „Rahmen und Richtungsabschlüsse“, „Positiver Projektionsrang“, „Bewegte Rohnormale“ und „Verbleibende Zweige“: $K'=S=JP_1$, $K''=K'P_1=K'+M$, $\dim K'=21$, $\dim K''=34$, $\dim J=11$, $\dim H=4$. Sei $P:F^r\to F^r/K''$ die Quotientenprojektion, $B(x)=P(b_0x)$ für $x\in K'$, $L=\ker B=Fv_0$, $U=K'\cap F^\Omega$, $M=K''\cap F^\Omega$, $N=U\oplus Z$. Es gilt $\dim M/N=1$, $\Xi(M)=L$, $\ker\Xi=K'\oplus Z$. Mit $\Xi(\eta)=v_0$ für $\eta\in M$ ist $\zeta=P(\ell\eta)\ne0$. Es gelten $L\cap J=L\cap U=0$, $\Xi(b_0v_0)=v_0$, $c_\lambda v_0\in M$ (SOL1 (1)–(5), SOL2, C24 (24.2)).

**übernommen (Quelle)** — Im Profil $t_\lambda=1$ gilt $E=\langle p,v_0\rangle\subseteq K'$, $B(p)=b\zeta\ne0$ und $B(v_0)=0$. Die dritte Koszul-Familie und ihre Projektion liefern nach SOL2, „Verbleibende Zweige“, und C24 (24.13) die Kopplung

$$ (m_0-\sigma)p=(\ell+\tau_0)v_0,\qquad \sigma=t_*-1/b. \tag{28.1} $$

**übernommen (Quelle)** — Hier sind $\ell=a_\lambda$ mit bezüglich $z$ konstanter generischer Richtung $\lambda=(1,T)$ und $m_0=a_\mu$. Auf dem Ausnahmeblock $B_*$ ist $m_0=t_*$. Die primitive Rohnormale $(-t_*,\mu_1,\mu_2)=n^{(0)}+zn^{(1)}$ besitzt im bewegten Fall zwei unabhängige konstante Koeffizienten; ihre räumlichen Teile sind unabhängig. Es gilt $\mu'=\alpha_d\mu+\beta_d\lambda$, $\beta_d\ne0$. Ihr gemeinsamer konstanter affiner Punkt ist $P_*$ mit $\mu(P_*)=t_*$, $\ell_*=\lambda(P_*)$. Auf $B_*$ gilt die Blockidentität aus SOL1 (4), auch C26 §0 und C27 §3.1:

$$ b_0(\ell-\ell_*)=\alpha_d(\ell-\ell_*)-c_\lambda. \tag{28.2} $$

**hergeleitet (Prosa)** — Zur Erinnerung an die Herkunft von $c_\lambda v_0\in M$: SOL2, „Positiver Projektionsrang“, gibt $P(c_\mu x)=0$ für $x\in K'=S$. Die dritte Fehleridentität in SOL1, „Projektion in der Nullrichtung“, gibt $c_\mu u_\lambda(h)-c_\lambda u_\mu(h)\in K''$. Wähle $\varphi(h)=1$, so dass $u_\mu(h)=v_0$. Dann $P(c_\lambda v_0)=0$; da $c_\lambda$ auf Y verschwindet, liegt $c_\lambda v_0\in K''\cap F^\Omega=M$. Diese Inklusion betrifft den ganzen Vektor und wird später ohne eine Annahme über $v_0|_\Omega$ selbst verwendet.

### 1.2 Projektion der Omega-Blöcke

**übernommen (Quelle)** — Nach SOL1, „Gemeinsame Blockrechnung“, zerfallen $M,N$ nach den Stabilisatorblöcken auf $\Omega$. Auf jedem $B\ne B_*$ gilt $M_B=N_B$ und Invarianz unter den Fasermultiplikatoren $a_i,b_i,b_0,c_i$; auf $B_*$ wirkt $m_0$ skalar. Die Richtung $\mu$ stabilisiert M. (C25 (25.10), C27 §3.3; SOL2, „Positiver Projektionsrang“.)

**hergeleitet (Prosa)** — Die stärkere Aussage $M_B=F^B$ für $B\ne B_*$ aus C25 (25.10) folgt so: T17 mit der nullten Komponente gibt $c_\lambda J\subseteq M$. Nach Restriktion ist daher $c_\lambda|_B J|_B\subseteq M_B$. Da $c_\lambda$ wegen der generischen Wahl von $\lambda$ auf jeder $\Omega$-Stelle nichtnull ist, ist seine Einschränkung ein invertierbarer Diagonalmultiplikator. Ihre Wirkung auf dem invarianten Raum $M_B$ ist injektiv und damit surjektiv. Also $J|_B\subseteq M_B$. Invarianz unter $a_i,b_i$ gibt $K'|_B=(JP_1)|_B\subseteq M_B$ und $\Theta(J^3)|_B\subseteq M_B$. T7, $F^r=K'\oplus\Theta(J^3)$, liefert nach Restriktion $F^B=M_B$. Insbesondere verschwindet unter P jeder Vektor mit Träger in $\Omega\setminus B_*$:

$$ P(F^{\Omega\setminus B_*})=0,\qquad P(F^\Omega)=P(F^{B_*}). \tag{28.3} $$

**hergeleitet (Prosa)** — Wie in C24 §1.1 gilt $m_0 K'\subseteq K''$ und $m_0M\subseteq M$, also stabilisiert $m_0$ wegen $K''=K'+M$ den gesamten Raum $K''$. Sein induzierter Operator $\bar m_0$ erfüllt $\bar m_0P(x)=P(m_0x)$ für jeden $x\in F^r$. Der diagonale Ausgangsoperator erfüllt das Polynom $\prod_{t\in\operatorname{Wert}(m_0)}(X-t)$ mit paarweise verschiedenen Linearfaktoren. Daher ist auch $\bar m_0$ diagonaliserbar über F. Setze $V_*=\ker(\bar m_0-t_*I)$. Wegen (28.3) und $m_0|_{B_*}=t_*$ folgt nochmals (25.10):

$$ P(F^\Omega)\subseteq V_*. \tag{28.4} $$

**hergeleitet (Prosa)** — Insbesondere liegt $\zeta$ in $V_*$, denn $\ell\eta$ ist auf $\Omega$ getragen. Folglich $B(p)=b\zeta\in V_*$ und $B(v_0)=0\in V_*$. Für die folgenden Schlüsse braucht weder $\ell$ noch $b_0$ einen globalen Quotientenoperator zu induzieren.

### 1.3 Welche Y-Niveaus können zur Quotientenklasse beitragen?

**hergeleitet (Prosa)** — Für einen Vektor $x\in F^r$ bezeichne $x_\Omega$ und $x_Y$ seine jeweiligen, außerhalb des Indexbereichs durch null fortgesetzten Restriktionen; $x=x_\Omega+x_Y$. Für einen Y-Faserpunkt $Q$ bezeichne $x_Q$ den ebenso fortgesetzten Anteil auf $Y_Q$. Keiner dieser Anteile wird als Element von $K'$ vorausgesetzt. Auf Y sind die affinen $a$-Faserpunkte in den ursprünglichen Koordinaten bezüglich z konstant: Die beiden Rohspalten an jeder Rang-eins-Stelle sind proportional, also sind die Verhältnisse $(A_i+zB_i)/(A_0+zB_0)$ konstant. Dies ist der Eingang von C25 (25.13) und C27 (27.17).

**hergeleitet (Prosa)** — Auf jeder Y-Faser $Y_Q$ wirkt der Multiplikator $m_0$ als $\mu(Q)$. Somit sind sowohl $P(x_Q)$ als auch $P(b_0 x_Q)$, falls nichtnull, Eigenvektoren zu $\mu(Q)$. Hier wird nur die Quotientenwirkung von $m_0$ benutzt; $b_0$ ist ein punktweiser Multiplikator vor der Projektion:

$$ \bar m_0 P(x_Q)=\mu(Q)P(x_Q),\qquad \bar m_0 P(b_0x_Q)=\mu(Q)P(b_0x_Q). \tag{28.5} $$

**hergeleitet (Prosa)** — Für zwei konstante Punkte $Q_1,Q_2$ gilt: Aus $\mu(Q_1)=\mu(Q_2)$ folgt für $\Delta=Q_1-Q_2$ die Gleichung $\mu\cdot\Delta=0$. Differentiation mit konstantem $\Delta$ liefert $\mu'\cdot\Delta=0$. Das Zweiersystem hat Matrix

$$ \begin{pmatrix}\mu_1&\mu_2\\ \alpha_d\mu_1+\beta_d\lambda_1&\alpha_d\mu_2+\beta_d\lambda_2\end{pmatrix},\qquad \det=\beta_d(\mu_1\lambda_2-\mu_2\lambda_1)\ne0. \tag{28.6} $$

**hergeleitet (Prosa)** — Somit $Q_1=Q_2$. Insbesondere haben die verschiedenen konstanten Y-Faserpunkte paarweise verschiedene $m_0$-Niveaus im Funktionenkörper. Der einzige mögliche Y-Punkt mit $m_0$-Niveau $t_*$ ist $P_*$, da $\mu(P_*)=t_*$ und $P_*$ konstant ist. Dies ist genau der geometrische Schritt von C27 (27.19)–(27.20), hier auf alle Y-Fasern angewandt. Bezeichne mit $Y_*$ die Y-Faser zu $P_*$, falls diese existiert; sonst sei $Y_*=\varnothing$ und $x_{P_*}=0$.

**hergeleitet (Prosa)** — Nun sei $x\in K'$ mit $B(x)\in V_*$. Dies gilt insbesondere für $p,v_0$ und ihre Linearkombinationen. Aus $P(x)=0$ und (28.4) folgt

$$ P(x_Y)=-P(x_\Omega)\in V_*.$$

**hergeleitet (Prosa)** — Unabhängig davon folgt aus der Definition von B und (28.4)

$$ P(b_0x_Y)=B(x)-P(b_0x_\Omega)\in V_*.$$

**hergeleitet (Prosa)** — In beiden Gleichungen zerfällt die linke Seite als Summe der jeweiligen Klassen aus (28.5) über die Y-Fasern. Die verschiedenen Eigenräume von $\bar m_0$ bilden eine direkte Summe. Wegen (28.6) kann jede Faser $Q\ne P_*$ nur die Nullklasse beitragen. Es folgt das doppelte Lokalisierungslemma:

$$ \boxed{\begin{aligned}P(x_Q)&=0,& P(b_0x_Q)&=0 &&(Q\ne P_*),\\ P(x_Y)&=P(x_{P_*}),& P(b_0x_Y)&=P(b_0x_{P_*}).\end{aligned}} \tag{28.7} $$

**hergeleitet (Prosa)** — Diese Aussage antwortet präzise auf die Frage nach den $m_0$-Niveaus der Y-Fasern im Träger von $v_0$ und p: Nur auf der Faser zu $P_*$ dürfen ihre beiden Quotientenklassen nichtnull sein. Der tatsächliche Y-Träger darf zunächst auch andere Fasern treffen; auf jeder solchen Faser liegen aber $x_Q$ und $b_0x_Q$ in $K''$. Es wäre unzulässig, aus (28.7) allein die Einfaserigkeit des tatsächlichen Trägers abzuleiten. Insbesondere wird kein Schluss aus einer verschwindenden Ableitung auf konstante Funktionen benötigt.

**hergeleitet (Prosa)** — Ausgeschrieben für die beiden Fehlervektoren ergibt sich auf der Ebene der Klassen

$$\begin{aligned}
 P((v_0)_\Omega)&=-P((v_0)_{P_*}),& P(b_0(v_0)_\Omega)&=-P(b_0(v_0)_{P_*}),\\
 P(p_\Omega)&=-P(p_{P_*}),& P(b_0p_\Omega)&=b\zeta-P(b_0p_{P_*}).
\end{aligned}\tag{28.8}$$

**hergeleitet (Prosa)** — Der neue Schritt gegenüber C27 ist die gleichzeitige Verwendung der ersten und zweiten Spalte von (28.8). C27 benötigt nur die $b_0$-Spalte; hier wird die unmultiplizierte Spalte zum Entfernen eines Terms aus SOL1 (4) entscheidend.

## 2. Gemeinsamer Widerspruch ohne Relationsrangannahme

**hergeleitet (Prosa)** — Setze den Skalar $k_*=b(\ell_*+\tau_0)$ und bilde

$$G=p-k_*v_0\in E\subseteq K'. \tag{28.9}$$

**hergeleitet (Prosa)** — Wegen $B(p)=b\zeta$ und $B(v_0)=0$ gilt $B(G)=b\zeta\ne0$. Auf der Y-Faser zu $P_*$ ist $m_0=t_*$, $\ell=\ell_*$. Die Kopplung (28.1) liefert dort mit $t_*-\sigma=1/b$ die punktweise Gleichung

$$ p_{P_*}=b(\ell_*+\tau_0)(v_0)_{P_*}=k_*(v_0)_{P_*}. \tag{28.10} $$

**hergeleitet (Prosa)** — Also $G_{P_*}=0$, auch wenn die Faser nicht existiert. Das Lokalisierungslemma (28.7) für G gibt nun gleichzeitig

$$ P(G_Y)=0,\qquad P(b_0G_Y)=0. \tag{28.11} $$

**hergeleitet (Prosa)** — Aus $G\in K'$ und der ersten Gleichung (28.11) folgt $P(G_\Omega)=-P(G_Y)=0$. Aus der zweiten folgt hingegen

$$ P(b_0 G_\Omega)=B(G)=b\zeta\ne0. \tag{28.12} $$

**hergeleitet (Prosa)** — Die gleiche Kopplung (28.1) auf $B_*$ gibt, da auch dort $m_0=t_*$,

$$ p|_{B_*}=b(\ell+\tau_0)v_0|_{B_*},\qquad G|_{B_*}=b(\ell-\ell_*)v_0|_{B_*}. \tag{28.13} $$

**hergeleitet (Prosa)** — Multiplikation mit $b_0$ und Anwendung von (28.2) liefern auf dem Ausnahmeblock exakt

$$\begin{aligned}
 (b_0G)|_{B_*}&=b\,[\alpha_d(\ell-\ell_*)-c_\lambda]v_0|_{B_*}\\
 &=\alpha_d G|_{B_*}-b(c_\lambda v_0)|_{B_*}.
\end{aligned}\tag{28.14}$$

**hergeleitet (Prosa)** — Es wird nicht angenommen, dass diese punktweise Identität auf den übrigen Blöcken gilt. Der Vektor $b_0G_\Omega-\alpha_d G_\Omega+b c_\lambda v_0$ verschwindet auf $B_*$ durch (28.14) und auf Y, weil die ersten beiden Terme auf $\Omega$ getragen sind und $c_\lambda|_Y=0$. Er ist also auf $\Omega\setminus B_*$ getragen und hat nach (28.3) verschwindende Projektion. Folglich

$$\begin{aligned}
 P(b_0G_\Omega)&=\alpha_d P(G_\Omega)-bP(c_\lambda v_0)\\
 &=0-0=0.
\end{aligned}\tag{28.15}$$

**hergeleitet (Prosa)** — Die letzte Gleichheit benutzt genau $P(G_\Omega)=0$ aus (28.11) und $c_\lambda v_0\in M$ aus §1.1. Damit widerspricht (28.15) der Nichtnullheit in (28.12). Zusammengefasst:

$$ \boxed{0\ne b\zeta=B(G)=P(b_0G_\Omega)=0.} \tag{28.16} $$

**hergeleitet (Prosa)** — Der Ausschluss gilt für beide vorgelegten Profile, unabhängig von $\rho$ und $q_Y$, und benötigt weder $p,v_0\in J$ noch $v_0|_\Omega\in M$, noch die Konstanz der Eingabebasis C. Tatsächlich wird lediglich die Projektion von $G_\Omega$ auf null gebracht, nicht diejenige von $p_\Omega$ oder $(v_0)_\Omega$ einzeln. Der Hebel umgeht damit genau die bisher offene Blockinvarianzfrage. Insbesondere ist der Rückschluss $P(b_0G_\Omega)=0$ nicht aus einer angenommenen Invarianz von $K''$ unter $b_0$ erfolgt, sondern aus (28.14), (28.3) und $P(c_\lambda v_0)=0$.

## 3. Einordnung der beiden Alternativen bei rho=1

### 3.1 Reiner Lift

**übernommen (Quelle)** — C25 §1.3 (25.9)–(25.13), C26 §2.1: Im reinen Lift gibt es $j\in J\setminus\{0\}$ mit $p=(\ell+\tau_0)j$, $v_0=(m_0-\sigma)j$. Der Punkt $P_c=(1,-\tau_0,\sigma)$ (in den Koordinaten $X_0,X_\lambda,X_\mu$) ist dann ein tatsächlicher konstanter Y-Faserpunkt, verschieden von $P_*$, weil $m_0(P_c)=\sigma\ne t_*$. Die Y-Quotientenklasse von $b_0j$ ist auf $P_c$ nichtnull. C26 §3.3 gibt zusätzliche Rohgeradenbedingungen.

**hergeleitet (Prosa)** — Hier ist zwischen der Klasse von $b_0j$ und den Fehlerklassen zu unterscheiden: $B(j)$ ist ein $\sigma$-Eigenvektor und darf eine nichtnullige Klasse an $P_c$ haben, während die beiden Klassen von p und $v_0$ in (28.7) nur an $P_*$ nichtnull sein dürfen. Auf $Y_{P_c}$ verschwinden p und $v_0$ im reinen Lift ohnehin, weil beide Liftfaktoren dort null sind. Das ist zunächst kein Widerspruch zu (25.13). Die erforderliche weitere Kopplung entsteht durch G aus (28.9): Am Punkt $P_*$ verschwindet G, und auf $B_*$ hat es die Form (28.13). Deshalb folgt (28.16), unabhängig vom Verhalten des Lifts am Punkt $P_c$. Auch die Unterfälle $f(P_c)=0$ und $f(P_c)\ne0$ aus C26 §2.1 sind damit ausgeschlossen; keine weitere Ableitung der Relationsspalte wird gebraucht.

**hergeleitet (Prosa)** — Ergebnis reiner Lift, $\rho=1$: ausgeschlossen durch (28.9)–(28.16). Weder $P_c=P_*$ noch $B(j)=0$ wird fälschlich als Zwischenziel behauptet.

### 3.2 Echter Rangabfall

**übernommen (Quelle)** — C25 §1.2 (25.4)–(25.8), C26 §2.2 und (26.17): Die Rangabfallalternative besitzt $P_c'\ne0$ und (unter $\rho=1$) $q_Y=1$. Es gibt unabhängige $x,y\in H$ und einen Nichtnullskalar $a_c$ mit $p=(\ell+\tau_0)j+a_c x$, $v_0=(m_0-\sigma)j+a_c y$. Nach C24 (24.19) liegt bei $q_Y=1$ der tatsächliche Y-Träger von $v_0$ auf einer Geraden durch $P_c$.

**hergeleitet (Prosa)** — Schreibe $p_Y=k_Y(v_0)_Y$, wie in (24.19). Dann gilt auf dem tatsächlichen Y-Träger von $v_0$

$$ k_Y(m_0-\sigma)=\ell+\tau_0. \tag{28.17} $$

**hergeleitet (Prosa)** — Falls $(v_0)_{P_*}\ne0$, ergibt (28.17) dort $k_Y=b(\ell_*+\tau_0)=k_*$. Somit liegt dann schon die ganze Gerade $G=p-k_Yv_0$ auf $\Omega$, und die Projektionen aus (28.11) verschwinden unmittelbar. Falls $(v_0)_{P_*}=0$, gilt wegen der Proportionalität auch $p_{P_*}=0$; (28.7) liefert (28.11) ohne die Identifikation $k_Y=k_*$. In beiden Fällen folgt aus (28.13)–(28.16) derselbe Widerspruch. Die Information $P_c'\ne0$ wird nicht zu einer fiktiven Aussage über die Lage der konstanten Y-Punkte verstärkt: Eine bewegte Gerade durch $P_c$ kann zunächst durchaus durch $P_*$ gehen. Der Quotientenschluss beseitigt beide Möglichkeiten ohne eine solche Inzidenzannahme.

**hergeleitet (Prosa)** — Ergebnis echter Rangabfall, $\rho=1$: ausgeschlossen. Insbesondere muss der in C26 (26.20) festgehaltene zusätzliche Term $a_cf\psi(h)$ weder entfernt noch separat kontrolliert werden. Der neue Schluss verwendet ihn nicht.

## 4. Einordnung bei rho=2

### 4.1 Reiner Lift

**übernommen (Quelle)** — C25 §1.3 und §1.4: Der reine Lift bei $\rho=2$ erfüllt dieselben Bedingungen (25.9)–(25.13). Zusätzlich gibt es den Q17-Zeugen (24.17) mit nichtnulligem Y-Wert und $\Omega$-Wert in Z; (24.18) ist die zugehörige Nichtinzidenz der Relationsbilder. Je nach $q_Y$ gelten außerdem die Angaben nach (24.19).

**hergeleitet (Prosa)** — Die Herleitung von (28.7) hängt ausschließlich an der Eigenlage von $B(p),B(v_0)$ und $P(F^\Omega)$, nicht an der Dimension des linearen Relationsraums. Daher gilt sie auch in diesem Liftfall. An $P_c$ kann die Y-Quotientenklasse von $b_0j$ weiterhin nichtnull sein, ohne dasselbe für p oder $v_0$ zu erzwingen. Wiederum folgt (28.16) aus G, ohne Einschränkung an $q_Y$ und ohne Einsetzen des Q17-Zeugen. Somit entfällt der reine Lift auch bei $\rho=2$.

### 4.2 Echter Rangabfall

**übernommen (Quelle)** — C25 §1.4 (25.15)–(25.17): In der echten Rangabfallalternative bei $\rho=2$ ist $P_c'\ne0$; der Q17-Zeuge hat die dortige konkrete Form. Der Schluss $q_Y=1$ aus C26 (26.17) wurde dagegen ausdrücklich nur für $\rho=1$ hergeleitet und darf hier nicht ohne Zusatzargument übernommen werden.

**hergeleitet (Prosa)** — Falls $q_Y=1$, ist die Rechnung (28.17) samt den beiden Möglichkeiten für den Anteil an $P_*$ wörtlich verfügbar. Falls $q_Y=2$, gibt es im Allgemeinen kein $k_Y$ mit $p_Y=k_Y(v_0)_Y$. Das schadet nicht: (28.10) gilt durch die Kopplung dennoch auf der einzelnen Faser zu $P_*$, und (28.7) eliminiert die Quotientenklassen auf allen anderen Fasern. Es folgt (28.11) für denselben Skalar $k_*$ aus (28.9), ohne eine globale Proportionalitätsannahme. Auf $B_*$ bleiben (28.13)–(28.15) unverändert. Damit folgt (28.16) in beiden Fällen.

**hergeleitet (Prosa)** — Ergebnis echter Rangabfall, $\rho=2$: ausgeschlossen. Insbesondere braucht man weder einen weiteren Q17-Zeugen noch einen Nachweis von $E|_\Omega\subseteq N$ für $q_Y=2$. Der unter $\rho=1$ gewonnene zweite Fehler (26.16) wird hier nicht übertragen.

## 5. Status und Quellen

**hergeleitet (Prosa)** — Beide noch vorgelegten bewegten Profile mit $t_\lambda=1$ sind durch (28.16) ausgeschlossen. Zusammen mit den in SOL2 aufgestellten und in C24–C27 ausgeschlossenen übrigen Restzeilen verbleibt unter diesen Eingängen für das Tupel $(4,0,1,0,0,4,0)$ keine offene Tabellenzeile. Der neue Widerspruch ist unabhängig von der früheren Lift-/Rangabfallzerlegung und benötigt die Ableitungsrechnungen C25–C26 nicht. Die Hauptprüfung für die unabhängige Gegenlesung kann sich daher auf (28.3), (28.7) und (28.9)–(28.16) beschränken.

**offen** — Die vorliegende Rechnung ist keine neue vollständige Kontrolle der gesamten Rangfallklassifikation oder der früheren Ausschlüsse von SOL2, C24–C27. Sie trifft keine Aussage über die übrigen Tupel bei $m=11$ und keine endgültige Rangformel für $m=11$. Insbesondere bleibt die Aussage über das ganze Tupel von den übernommenen Eingängen und früheren Ausschlüssen abhängig. Der neue Ausschluss selbst hat keine weitere offene Teilbedingung innerhalb der beiden vorgelegten Profile.

**übernommen (Quelle)** — Quellen am in §0 genannten Main-SHA, jeweils mit den benutzten Abschnitten: C24 `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md`, §1.1 (24.1)–(24.2), §3 (24.13)–(24.19); C25 `erkundung/steigung-150-31/quadratisch/chatgpt-25-m11-bewegte-restprofile.md`, §§1.2–1.4 (25.4)–(25.17), insbesondere (25.10); C26 `erkundung/steigung-150-31/quadratisch/chatgpt-26-m11-zweite-relation.md`, §§2–3, insbesondere (26.17),(26.20); C27 `erkundung/steigung-150-31/quadratisch/chatgpt-27-m11-profil-rho-zwei.md`, §3, insbesondere (27.18)–(27.20); SOL2 `erkundung/sol-m11-zwei/herleitung.md`, „Rahmen und Richtungsabschlüsse“, „Positiver Projektionsrang“, „Bewegte Rohnormale“, „Verbleibende Zweige“; SOL1 `erkundung/sol-m11/herleitung.md`, „Gemeinsame Blockrechnung“, „Quotienten und Kopplung“, „Projektion in der Nullrichtung“, insbesondere (1)–(4) und die dritte Fehleridentität; Übergabe `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §1.1 T7/T17/K1 und §2.2 D2*. Keine ausgeschlossenen Dateien aufgerufen. Keine Repository-Änderung, kein Rahmenwechsel, kein Lean.

| Marke | Profil und Fall | Ergebnis |
|---|---|---|
| **hergeleitet (Prosa)** | (1,1,1,1,1), reiner Lift | Ausgeschlossen durch (28.7),(28.9)–(28.16); die $\sigma$-Eigenlage von $B(j)$ an $P_c$ bleibt vom Argument unberührt. |
| **hergeleitet (Prosa)** | (1,1,1,1,1), echter Rangabfall | Ausgeschlossen durch dieselben Gleichungen, mit der Einordnung (28.17); kein zusätzlicher Schluss aus $P_c'\ne0$ erforderlich. |
| **hergeleitet (Prosa)** | (1,1,1,1,2), reiner Lift | Ausgeschlossen durch (28.16), unabhängig von Q17 und $q_Y$. |
| **hergeleitet (Prosa)** | (1,1,1,1,2), echter Rangabfall | Ausgeschlossen durch (28.16), sowohl bei $q_Y=1$ als auch bei $q_Y=2$. |
