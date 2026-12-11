Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot 1: Globale Sättigungsstabilität über den Hasse-Paarraum

**Lesestand:** `Justus42/matmul-rank-n2m`, `main` @ [`ba4ed5fa9ba423ec9af3775d05f84b25a4863de9`](https://github.com/Justus42/matmul-rank-n2m/tree/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9), 11.12.2026. Selbst gewählter Angriff aus der vorangegangenen Moonshot-Strategie. Keine Repo-Änderung, kein Lean. Keine neue externe Literaturrecherche. Ein Durchgang, mit quantitativer Abbruchregel: Eine bloße Verschiebung des LP-Primalpunktes ist kein Steigungsgewinn.

## Kurzurteil

**hergeleitet (Prosa)** — Ein gemeinsamer linearer Quotientenoperator auf dem ersten Brent-Fehler folgt aus der zweiten Hasse-Ableitung der unskalierten quadratischen Syzygie. Damit liegt das vollständige Paarbild in einem kleineren Graphenraum. Die neue charakteristikfreie notwendige Zeile lautet, mit den bisherigen LP-Bezeichnungen,

$$\boxed{2s+2\dim EE\le 2D_S-2u+3u_S+2\nu.}\tag{H1}$$

Ferner folgen zwei Paar-Rangzeilen (H2) unten. Die neue Abrechnung benutzt die vollständige bewegte Brent-Syzygie und nicht eine hypothetische U-Invarianz.

**gerechnet (Programm)** — H1 verletzt den in der N0+-Datei angegebenen Primalpunkt um $14m/219$. Aber das LP besitzt mit allen drei neuen Zeilen weiterhin exakt den Wert $354/73$. Ein anderer optimaler Zahlenhaushalt wird gefunden. Das ist kein tatsächliches Brent-Verfahren.

**offen** — Die Steigung 4,9 ist nicht erreicht. Die nächsten fehlenden Kopplungen liegen bei der gemeinsamen Abrechnung zweier Quotientenbilder in einem $u-u_S$-dimensionalen Raum. Selbst eine konkret angegebene hypothetische Halbierung dieser Kosten würde im untersuchten LP nur $878/181$ liefern. Damit ist der bloße weitere lokale Abzug als eigenständiger Moonshot für 4,9 nicht ausreichend. Die Hasse-Graphenidentität ist der weiterverwendbare Strukturgewinn.

## 0. Quellen und Konventionen

**übernommen (Quelle)** — Die Beweisbausteine stammen aus:

- [`erkundung/steigung-150-31/uebergabe-chatgpt.md`](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/uebergabe-chatgpt.md), besonders §§2.2, 5 (globale Brent-Paare und Ableitung der unskalierten Nullrelation).
- [`erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md), §0 (RP, Rahmen, Liftidentität, T7, Fehlermaße).
- [`erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md), §§4–5 (EV, Paarraum, N0, insbesondere (7), (10)–(18)).
- [`erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md`](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md), N0+ und Anhang A (LP-Basis).
- [`erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md`](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md), §0–1 (Bezeichnungen und skalare Zeilen).
- [`erkundung/steigung-150-31/quadratisch/pruefung-fable-n0plus-strata.md`](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/pruefung-fable-n0plus-strata.md), Gegenlesung von N0+.

Die Eingänge werden übernommen, nicht erneut aus Lean verifiziert. Die Suche nach verwandten Stichworten im Repo ergab keine Treffer, ist aber keine Neuheitsprüfung. Insbesondere wird nicht beansprucht, dass die hier gefundene Hasse-Graphenfassung nirgends in den früheren Erkundungen enthalten ist.

$F=F_0(z)$ ist der bewegte Rahmen nach zulässiger Konstantenkörpererweiterung. Rohkoeffizienten $A_i,B_i$ wirken diagonal, $E_i(z)=A_i+zB_i$, $D=E_0(z)$ invertierbar. $Q_z=q-zp$, $J=\operatorname{im}Q_z$, $\pi(Q_z\xi)=p\xi$. Die Rohabbildungen $p,q$ sind nicht mit den gleichnamigen skalaren LP-Größen zu verwechseln. $a_i=D^{-1}E_i$, $b_i=D^{-1}B_i$, $c_i=b_i-a_ib_0$. Produkte sind koordinatenweise. $C_{\rm raw}=\ker W_{\rm out}$ ist konstant; $K'=D^{-1}C_{\rm raw}$, $S=JP_1\subset K'$. $U=K'\cap F^\Omega$, $U_S=S\cap U$, $u=\dim U$, $u_S=\dim U_S$; $j_*=u-u_S\ge0$. $H,W,n,s,\psi,E,EE,\nu,R,B$ wie in RP und EV. Die Dimensionszahl des Raums $EE$ schreibe ich im Code weiterhin `EE`.

## 1. Gemeinsamer Hasse-Graph

**hergeleitet (Prosa)** — Betrachte die unskalierte, quadratische Polynommatrix

$$P(z): (F^m)^3\to F^r,\qquad P(z)\xi=\sum_{i=0}^2 E_i(z)Q_z\xi_i.$$

Es gilt $\operatorname{im}P(z)=DS=:S_{\rm raw}\subset C_{\rm raw}$. Für $j=(j_i)\in J^3_0$ wähle $\xi_i$ mit $j_i=Q_z\xi_i$. Dann $P(z)\xi=0$. Mit den globalen Paaren $f=u_B(j)$ und $w=w_B(j)$ liefert der Koeffizientenvergleich

$$P^{[1]}(z)\xi=-Df,\qquad P^{[2]}(z)\xi=-Dw.\tag{1}$$

Hier bedeutet $[k]$ die $k$-te Hasse-Ableitung, d.h. den Koeffizienten von $t^k$ in der formalen Entwicklung bei $z+t$. Für rationale Funktionen ist diese wohldefiniert; sie benötigt keine Division durch $2$.

Kontrolle von (1): $P^{[1]}\xi=\sum_i(B_i Q_z-E_i p)\xi_i=D(\Theta(j)-\sum_i a_i\pi(j_i))$. Der quadratische Koeffizient ist $-\sum_iB_i p\xi_i=-Dw$. Die Vorzeichen entsprechen der Definition des globalen Paars in der Übergabe §2.2; gerichtete Paare sind dessen Negative.

Aus der Hasse-Produktregel für die Nullrelation folgt

$$P\xi^{[1]}=Df,\qquad P\xi^{[2]}+P^{[1]}\xi^{[1]}=Dw.\tag{2}$$

Definiere nun den Quotientenoperator

$$G:S\longrightarrow K'/S,\qquad G(f)=D^{-1}(Df)' + S.\tag{3}$$

Er ist wohldefiniert, weil $Df$ in dem konstanten Raum $C_{\rm raw}$ liegt und die gewöhnliche formale Ableitung diesen Raum erhält. Er ist **F-linear**: Die Leibniz-Zusatzgröße beim Ableiten von $\lambda Df$ ist $\lambda' Df\in S_{\rm raw}$ und verschwindet im Quotienten. Die Ableitung selbst auf Vektoren wird dabei nicht als F-linear behauptet.

Aus (2) und der Ableitung von $Df=P\xi^{[1]}$ folgt modulo $S_{\rm raw}$:

$$Dw\equiv P^{[1]}\xi^{[1]}\equiv (Df)'\pmod{S_{\rm raw}}.$$

Damit für alle globalen und alle gerichteten Brent-Paare im selben Rahmen:

$$\boxed{w+S=G(f).}\tag{HG}$$

**hergeleitet (Prosa)** — Insbesondere $w_B(\ker u_B)\subset S$. Das ist die globale Quotientenfassung, ohne Division durch zwei und ohne Beschränkung auf eine Richtung. Diese Folgerung allein ist nicht der beanspruchte neue Ranggewinn; dieser entsteht in §2–3 durch Verwendung des ganzen Graphen.

Weil $D'=B_0$ (hier der Strich eine Ableitung von $D$, nicht die unten definierte Raumdimension) gilt auch $G(f)=f'+b_0f+S$. Für $\delta(f,w)=b_0 f-w$ folgt daher

$$\delta(f,w)+f'\in S.\tag{4}$$

## 2. Kleinere Paarraumdimension

**hergeleitet (Prosa)** — Der alte Paarraum ist

$$\mathscr D_S=\{(f,w)\in S\times K':w_Y=b_0 f_Y\},\quad D_S=\dim\mathscr D_S.$$

Setze

$$\widetilde{\mathscr D}=\{(f,w)\in\mathscr D_S:w+S=G(f)\},\qquad \widetilde D=\dim\widetilde{\mathscr D}.$$

Die lineare Abbildung $\mathscr D_S\to K'/S$, $(f,w)\mapsto w+S-G(f)$, hat Bild, das die Projektion von $U$ enthält (wähle $(0,w)$). Also

$$\boxed{\widetilde D\le D_S-j_*.}\tag{5}$$

Setze $\widetilde M=\delta(\widetilde{\mathscr D})\subset F^\Omega$, $\widetilde a=\dim\ker(\delta|_{\widetilde{\mathscr D}})$. Dann $\dim\widetilde M=\widetilde D-\widetilde a$. HG und EV (7) liefern $c_i\mathcal B\subset\widetilde M$ für $\mathcal B=\psi(H)$. Für $h\in E=\ker(\psi|_H)$ liegen die gerichteten Paare im Delta-Kern. Ihr gemeinsamer Spann hat Dimension $\dim EE$, weil ein Delta-Kernpaar durch seine erste Komponente eindeutig bestimmt ist. Somit $\widetilde a\ge\dim EE$.

Die gemeinsame Bilddimension enthält mindestens $B$ (eine gute Richtung $c_i$ ist auf $\Omega$ invertierbar). Auch das gesamte gerichtete Paarbild auf $H_\lambda$ liegt in $\widetilde{\mathscr D}$. Daraus folgen:

$$\boxed{B+\dim EE\le D_S-u+u_S,\qquad \epsilon+\sigma\le D_S-u+u_S.}\tag{H2}$$

**hergeleitet (Prosa)** — Zusätzliche Struktur: Für $f\in U_S$ gilt $D^{-1}(Df)'\in U$ wegen des konstanten Rohträgers $\Omega$ und des konstanten Rohkerns. Daher $G(U_S)\subset (U+S)/S$, also $\operatorname{rk}(G|_{U_S})\le j_*$. Jedes $f\in U_S$ besitzt ein Graphenpaar $(f,w)$ mit $w\in U$. Überdies $(0,w)\in\widetilde{\mathscr D}$ für $w\in U_S$. Durch (4) ergibt sich die exakte Identität auf dem Ω-getragenen Paarteil:

$$\delta\bigl(\widetilde{\mathscr D}\cap(U_S\times U)\bigr)=U_S+\partial U_S.\tag{6}$$

Die rechte Seite bezeichnet die F-lineare Hülle von $U_S$ und den komponentenweisen Ableitungen seiner Elemente. Zum Nachweis: Jede solche Delta-Komponente liegt in $-f'+U_S$, und für jedes $f\in U_S$ existiert die eben konstruierte Hebung. Zudem ist $U_S$ selbst im Delta-Bild. Wenn $\ell_0=0$, ist dies der ganze Graphen-Delta-Raum. In Charakteristik 2 ist dann $\widetilde M$ unter der gewöhnlichen Ableitung abgeschlossen ($\partial^2=0$ auf $F_0(z)$). Das ist eine qualitative Folge, kein zusätzlicher LP-Schnitt.

## 3. Neue notwendige Dimensionszeile

**hergeleitet (Prosa)** — Anders als in EV §5.2 wird die gemischte Koszul-Identität zunächst gar nicht benötigt. Verwende nur die beiden Liftgleichungen (17) auf $W$ aus EV, mit $a_1 W\subset H$:

$$\begin{aligned}
c_1^2 h&=a_1c_1\psi(h)+c_1u_1(h)|_\Omega-c_1\psi(a_1h),\\
c_1c_2 h&=a_1c_2\psi(h)+c_2u_1(h)|_\Omega-c_2\psi(a_1h).
\end{aligned}$$

Alle vier $c_i\psi$-Bilder liegen in $\widetilde M$; die Y-Projektion von $u_1(H)$ hat Rang höchstens $\nu$, und ihr Kern liegt in $U_S$. Somit gibt es wie in EV einen Raum $V_3\subset F^\Omega$ mit $\dim V_3\le\nu$, sodass

$$c_1^2W+c_1c_2W\subset \widetilde M+a_1\widetilde M+c_1U_S+c_2U_S+c_1V_3+c_2V_3=:\mathcal Q_H.$$

Die rechte Seite hat Dimension höchstens $2(\widetilde D-\widetilde a)+2u_S+2\nu$. T7 und die c-Paar-Injektivität ergeben, genau wie in N0+,

$$(c_1^2W+c_1c_2W)\cap c_1U_S=0,\qquad \dim(c_1^2W+c_1c_2W)=2s.$$

Da $\mathcal Q_H$ beide Räume enthält, folgt $2s+u_S\le\dim\mathcal Q_H$. Einsetzen ergibt

$$2s+2\widetilde a\le2\widetilde D+u_S+2\nu.$$

Mit (5) und $\widetilde a\ge\dim EE$ erhalten wir H1:

$$\boxed{2s+2\dim EE\le2D_S-2u+3u_S+2\nu.}$$

Keine Minimalitätsannahme, keine Division durch das Körperelement 2. Die gute Richtungswahl ist genau die aus EV §5.1. Die neue Abrechnung benutzt nicht den problematischen Übergang von Ratio-Sättigung zu U-Invarianz.

## 4. Exakter LP-Test und Abbruch

**gerechnet (Programm)** — Anhang A reproduziert den gesamten Anhang-A-LP der N0+-Datei (FULL ohne GA §1.5) mit unveränderten Zeilen, dann H1, dann H1 und H2. HiGHS liefert Primalvorschlag und Dualstütze; sämtliche primalen und dualen Identitäten, Vorzeichen und die Gleichheit der Werte werden mit SymPy rational geprüft. Es handelt sich nicht um einen reinen Float-Nachweis.

| Modell | x/m | r/m |
|---|---:|---:|
| N0+ Basis | 18/73 | 354/73 |
| plus H1 | 18/73 | 354/73 |
| plus H1 und H2 | 18/73 | 354/73 |

Der alte ausgegebene Primalpunkt (Einheiten m=219) hat $2s=256$, $D_S=108$, $u=58$, $u_S=42$, $\nu=8$, $EE=0$. H1 erlaubt rechts $216-116+126+16=242$. Die Verletzung ist also 14.

Der neue LP-Primalpunkt wird ganzzahlig bei m=73:

| Größe | Wert |
|---|---:|
| m,r,x | 73,354,18 |
| g,d,d_Ω | 6,6,6 |
| n,s | 45,45 |
| t,B | 9,36 |
| ε,σ | 18,18 |
| δ_T,κ | 9,18 |
| u,u_S,q,D_S | 24,18,12,42 |
| L,p,a_U | 45,12,6 |
| alle anderen LP-Variablen | 0 |

H1 hat Gleichheit: $90=84-48+54$. Beide H2-Zeilen haben Gleichheit: $36=42-24+18$. Auch N0+ ist gesättigt ($90+36=126$). Der Zahlenhaushalt ist kein Brent-Zeuge; insbesondere ist $v=0$ bei $s>0$ als exaktes endliches Profil durch die bekannte Wachstumsbedingung unzulässig. Das ist aber ein affiner Ausschluss und ergibt hier keine homogene Steigungsverbesserung.

**offen** — Das ursprünglich gewählte Ziel (eine strukturelle Kopplung, die den asymptotischen Wert hebt) ist nicht erreicht. Anders als bei N0+ darf die Verletzung des ersten Primalpunkts nicht als Steigungsgewinn ausgegeben werden.

## 5. Kleinste konkret isolierte Restkopplung

**hergeleitet (Prosa)** — Die Graphenfassung eröffnet eine verfeinerte Version des gemischten Koszul-Schritts EV (14), aber die Kosten schließen noch nicht. Setze $\zeta_H=\widetilde D-(B+R)$, $r_G=\operatorname{rk}(G|_{U_S})\le j_*$. Im Unterraum $U_{00}=\ker(G|_{U_S})$ ist $(f,0)$ ein zulässiges Graphenpaar. Der Schnitt mit dem gerichteten Paarbild auf H kostet höchstens $\zeta_H$, der Y-Kern der zweiten Richtung höchstens $\nu$. Damit erhält man wie EV einen Unterraum $V_2\subset U_S$ von Kodimension höchstens $r_G+\zeta_H+\nu$ und Hebungen $h_f$. Schreibe $g_f=u_2(h_f)$, $w_f=w_2(h_f)$, $m_f=a_1g_f-a_2f\in U_S$.

Die gemischte Koszul-Identität lautet weiter

$$\delta(m_f,w_B)=c_2 f-c_1g_f+b_0m_f-a_1w_f.$$

Sei $X_H=\widetilde M+a_1\widetilde M+c_1U_S$. Da $b_0U_S\subset\widetilde M+U$ (Graphenhebung aus §2), $w_f\in U$ und $U_S\subset\widetilde M$, bleibt nach Projektion modulo $X_H$ nur das gemeinsame Korrekturbild

$$K:V_2\to F^\Omega/X_H,\qquad f\mapsto[b_0m_f-a_1w_f].\tag{7}$$

Beide Einzelkorrekturen faktorisieren durch Räume der Dimension höchstens $j_*$. Sicher folgt nur $\operatorname{rk}K\le2j_*$. Die fehlende **gemeinsame** Identität wäre beispielsweise $\operatorname{rk}K\le j_*$. Das ist nicht aus HG allein hergeleitet.

**offen (hypothetischer Test)** — Unter dieser zusätzlichen Annahme folgt durch denselben Quotientenabzug wie N0+:

$$2s+B+R+2\widetilde a\le3\widetilde D+r_G+j_*+3\nu\le3D_S-j_*+3\nu.$$

Insbesondere die hypothetische LP-Zeile

$$2s+B+R+2\dim EE\le3D_S-u+u_S+3\nu.\tag{H3?}$$

**gerechnet (Programm)** — H3? würde den Wert auf $878/181\approx4.850829$ anheben. Der Primalpunkt und das ganzzahlige Dual stehen im Anhang. Dieser Wert ist ausdrücklich **nicht hergeleitet**, da die gemeinsame Korrekturrangschranke fehlt. Selbst wenn die Korrekturen vollständig in einem gemeinsamen Budget landen, ist der quantitative Gewinn in diesem Modell noch weit von 4,9 entfernt.

## 6. Schluss und Empfehlung

**hergeleitet (Prosa)** — Der neue Hebel ist nicht die nächste isolierte Dimensionszeile, sondern der lineare Hasse-Graph HG für sämtliche globalen und gerichteten Brent-Paare. Er macht einen Teil des bewegten Rahmens zu einer konkreten Differential-Quotientenstruktur und ergibt in der Null-Y-Schicht die Ableitungshülle (6). Das ist ein möglicher Anschluss an den Operator-/Syzygien-Moonshot.

**offen** — Für 4,9 brauchen wir eine deutlich stärkere globale Folgerung als H1–H3?. Eine weitere bloße lokale Optimierung der Paarraumzeile ist nach diesem Durchgang nicht prioritär. Der natürliche nächste unabhängige Auftrag wäre: Prüfe HG und (6) im gemeinsamen SC/FE-Rahmen, und untersuche dann, ob die Ableitungshülle gemeinsam mit T7 und der Liftidentität eine in m skalierende Starrheit erzwingt. Keine Invarianz unter den a_i voraussetzen. In Charakteristik 2 ist die Differentialinvarianz von (6) bei ℓ₀=0 ein präziser Startpunkt, nicht bereits ein Starrheitssatz.

Hier endet der Durchgang. Kein neuer unbedingter Steigungswert, kein Lean, keine numerische Brent-Suche. Die drei Hasse-Ungleichungen sind neue Prosa unter den genannten Eingängen und benötigen eine unabhängige Gegenlesung.

## Anhang A — Ausgeführter Python-Code

```python
from fractions import Fraction as Q
from scipy.optimize import linprog
from sympy import Matrix, Rational, ilcm
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 ell DS aS qY L eO eta tl p aU'.split()
def row(**kw): return [kw.get(k,0) for k in V]
E=[]; A=[]
def eq(name,b=0,**kw):E.append((name,row(**kw),b))
def le(name,b=0,**kw):A.append((name,row(**kw),b))
eq('DIM1',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
eq('DIM2',3,x=8,g=-10,d=-15,e=-15,h=-5,s=5)
eq('n=s+v',n=1,s=-1,v=-1)
eq('ell0',ell0=1,g=-1,dO=-1,q=-1,u=1)
eq('ell',ell=1,g=-1,d=-1,q=-1,u=1)
le('EE-2R',EE=1,R=-2)
le('B+R-eps-sig',B=1,R=1,eps=-1,sig=-1)
le('eps-g-2d',eps=1,g=-1,d=-2)
le('nu+sig-g-2d',nu=1,sig=1,g=-1,d=-2)
le('dO-d',dO=1,d=-1)
le('q-g-d',q=1,g=-1,d=-1)
le('us+nu-d-q',us=1,nu=1,d=-1,q=-1)
le('DS-u-d-q',DS=1,u=-1,d=-1,q=-1)
le('R-aS',R=1,aS=-1)
le('N0',s=2,B=1,R=1,aS=2,DS=-3,us=-1,nu=-3)
le('qY-ell0',qY=1,ell0=-1)
le('L-n-5v',L=1,n=-1,v=-5)
le('eO-EE',eO=1,EE=-1)
le('LPQ',n=6,B=-6,dT=-1,L=-1,qY=-1,eO=-3)
le('RET-v',dT=1,n=-1,B=1,v=-4,qY=-1,R=-4,EE=2,nu=-2)
le('N0-new',s=2,B=1,R=1,aS=2,DS=-3,nu=-3)
le('s-t-B',s=1,t=-1,B=-1)
le('2t-B-EE',t=2,B=-1,EE=-1)
le('2t-B-2nu',t=2,B=-1,nu=-2)
le('2t-B-2R',t=2,B=-1,R=-2)
le('EE-d',EE=1,d=-1)
le('R-EE',R=1,EE=-1)
le('nu-eps',nu=1,eps=-1)
le('t-s',t=1,s=-1)
le('t+B-n',t=1,B=1,n=-1)
le('B+R-n',B=1,R=1,n=-1)
le('R-eps',R=1,eps=-1)
le('R43',s=1,t=-1,nu=-4,kap=-3)
le('kap-B',kap=1,B=-1)
le('B-2t-kap',B=1,t=-2,kap=-1)
le('kap+2t-B-EE',kap=1,t=2,B=-1,EE=-1)
le('s-3g-6d',s=1,g=-3,d=-6)
le('s-2pair',s=1,eps=-2,sig=-2)
le('us-u',us=1,u=-1)
le('u-us-g',u=1,us=-1,g=-1)
le('sig-us',sig=1,us=-1)
le('eps-nu-us',eps=1,nu=-1,us=-1)
le('sig-d-p',sig=1,d=-1,p=-1)
le('sig-dO-p',sig=1,dO=-1,p=-1)
le('p-q',p=1,q=-1)
le('p-sig',p=1,sig=-1)
le('aU-dO',aU=1,dO=-1)
le('aU-us',aU=1,us=-1)
le('d-aU-ell',d=1,aU=-1,ell=-1)
le('p+aU-us',p=1,aU=1,us=-1)
le('sig-p-aU',sig=1,p=-1,aU=-1)
le('eps+sig-DS',eps=1,sig=1,DS=-1)
le('DS-u-us-ell0',DS=1,u=-1,us=-1,ell0=-1)
le('u+us+qY-DS',u=1,us=1,qY=1,DS=-1)
le('aS-d',aS=1,d=-1)
le('nu-qY',nu=1,qY=-1)
le('Q20',qY=1,h=-1,nu=-4)
le('Q24',qY=1,v=-1,h=-1,nu=-2)
le('n-L',n=1,L=-1)
le('n-m',x=-3,g=5,d=5,e=5,n=-2)
le('L-dimS',x=-2,g=4,d=3,e=3,n=-3,L=1)
le('eta-eO',eta=1,eO=-1)
le('eta-2nu',eta=1,nu=-2)
le('EE-eO-2nu',EE=1,eO=-1,nu=-2)
le('2t-B-eO',t=2,B=-1,eO=-1)
le('new-kernel',h=-1,n=6,s=1,B=-9,L=-1,eta=-3)
le('dT-h-v-B',dT=1,h=-1,v=-1,B=-1)
le('dT-2v-B',dT=1,v=-2,B=-1)
le('dT-2N',dT=1,n=-2,B=2)
le('dT-2(N-t)-B',dT=1,n=-2,t=2,B=1)
def solve(label):
 c=row(x=1); G=Matrix([r for _,r,_ in E]); h=Matrix([b for _,_,b in E]); M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A]); cc=Matrix(c)
 z=linprog(c,A_ub=M.tolist(),b_ub=list(b),A_eq=G.tolist(),b_eq=list(h),bounds=(0,None),method='highs'); assert z.success
 p=Matrix([Rational(str(i)).limit_denominator(10**6) for i in z.x]); assert min(p)>=0 and min(b-M*p)>=0 and G*p==h
 cols=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
 weights=list(z.eqlin.marginals)+list(-z.ineqlin.marginals)+list(z.lower.marginals)
 inds=[i for i,w in enumerate(weights) if abs(w)>1e-8]; a,params=cols[:,inds].gauss_jordan_solve(cc); assert not params
 w=[Rational(0)]*cols.cols
 for i,j in zip(inds,a):w[i]=j
 lam=Matrix(w[:len(E)]); y=Matrix(w[len(E):len(E)+len(A)]); rest=Matrix(w[len(E)+len(A):]); assert min(y)>=0 and min(rest)>=0 and G.T*lam-M.T*y+rest==cc and (h.T*lam-b.T*y)[0]==p[0]
 den=ilcm(*[i.q for i in w]); print(label,'x=',p[0], 'r/m=',(24+p[0])/5,'den=',den); print('primal', {k:str(t) for k,t in zip(V,p) if t}); print('eq', {k:int(den*t) for (k,_,_),t in zip(E,lam) if t});print('le', {k:int(den*t) for (k,_,_),t in zip(A,y) if t});print('rest',{k:int(den*t) for k,t in zip(V,rest) if t})
 return p
p=solve('BASE')
le('Hasse-pair',s=2,EE=2,DS=-2,u=2,us=-3,nu=-2)
print('Hasse violation at BASE:',(Matrix([A[-1][1]])*p)[0])
solve('HASSE')
# Stronger pair rank for all directed and global pairs: kernel EE, delta image at least B
le('Hasse-rank',B=1,EE=1,DS=-1,u=1,us=-1)
# The whole directional pair on H_lambda lies in smaller pair space.
le('Hasse-dir',eps=1,sig=1,DS=-1,u=1,us=-1)
solve('HASSE + rank + dir')
# Hypothetical: rank of the combined two correction images <= u-us.
# This is NOT a derived row and is only a target-sensitivity calculation.
le('Hasse-conditional',s=2,B=1,R=1,EE=2,DS=-3,u=1,us=-1,nu=-3)
solve('CONDITIONAL correction rank <= u-us')

```

## Anhang B — Unveränderte Rohausgabe

```text
BASE x= 18/73 r/m= 354/73 den= 73
primal {'x': '18/73', 'v': '4/219', 'g': '16/219', 'd': '17/219', 'n': '44/73', 's': '128/219', 't': '12/73', 'B': '92/219', 'eps': '50/219', 'sig': '14/73', 'nu': '8/219', 'dT': '80/219', 'kap': '20/219', 'u': '58/219', 'dO': '17/219', 'q': '11/73', 'us': '14/73', 'ell0': '8/219', 'ell': '8/219', 'DS': '36/73', 'qY': '8/219', 'L': '152/219', 'p': '25/219', 'aU': '17/219'}
eq {'DIM1': 25, 'DIM2': 6, 'n=s+v': 20, 'ell0': -15}
le {'EE-2R': 5, 'B+R-eps-sig': 20, 'nu+sig-g-2d': 20, 'dO-d': 15, 'q-g-d': 50, 'us+nu-d-q': 25, 'DS-u-d-q': 10, 'R-aS': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'RET-v': 5, 'N0-new': 5, 'eps-nu-us': 20, 'DS-u-us-ell0': 5}
rest {'e': 140, 'h': 55, 'aS': 5}
Hasse violation at BASE: 14/219
HASSE x= 18/73 r/m= 354/73 den= 657
primal {'x': '18/73', 'g': '6/73', 'd': '6/73', 'n': '45/73', 's': '45/73', 't': '9/73', 'B': '36/73', 'eps': '18/73', 'sig': '18/73', 'dT': '9/73', 'kap': '18/73', 'u': '24/73', 'dO': '6/73', 'q': '12/73', 'us': '18/73', 'DS': '42/73', 'L': '45/73', 'p': '12/73', 'aU': '6/73'}
eq {'DIM1': 225, 'DIM2': 54, 'n=s+v': 160, 'ell0': -135}
le {'EE-2R': 20, 'B+R-eps-sig': 155, 'eps-g-2d': 155, 'dO-d': 135, 'q-g-d': 475, 'us+nu-d-q': 245, 'DS-u-d-q': 95, 'qY-ell0': 75, 'L-n-5v': 40, 'eO-EE': 120, 'LPQ': 40, 'RET-v': 40, 'N0-new': 45, 'sig-us': 155, 'DS-u-us-ell0': 60, 'Q24': 5, 'Hasse-pair': 10}
rest {'v': 20, 'e': 1260, 'h': 490, 'aS': 90}
HASSE + rank + dir x= 18/73 r/m= 354/73 den= 73
primal {'x': '18/73', 'g': '6/73', 'd': '6/73', 'n': '45/73', 's': '45/73', 't': '9/73', 'B': '36/73', 'eps': '18/73', 'sig': '18/73', 'dT': '9/73', 'kap': '18/73', 'u': '24/73', 'dO': '6/73', 'q': '12/73', 'us': '18/73', 'DS': '42/73', 'L': '45/73', 'p': '12/73', 'aU': '6/73'}
eq {'DIM1': 25, 'DIM2': 6, 'n=s+v': 16, 'ell0': -15}
le {'B+R-eps-sig': 15, 'eps-g-2d': 15, 'nu+sig-g-2d': 15, 'dO-d': 15, 'q-g-d': 40, 'us+nu-d-q': 14, 'DS-u-d-q': 11, 'L-n-5v': 4, 'eO-EE': 12, 'LPQ': 4, 'RET-v': 4, 'N0-new': 5, 'DS-u-us-ell0': 15, 'u+us+qY-DS': 7, 'Q24': 1, 'Hasse-pair': 2}
rest {'v': 4, 'e': 140, 'h': 54, 'R': 4, 'aS': 10}
CONDITIONAL correction rank <= u-us x= 46/181 r/m= 878/181 den= 1086
primal {'x': '46/181', 'g': '12/181', 'd': '17/181', 'n': '110/181', 's': '110/181', 't': '30/181', 'B': '80/181', 'eps': '46/181', 'sig': '34/181', 'nu': '10/181', 'dT': '60/181', 'kap': '20/181', 'u': '48/181', 'dO': '17/181', 'q': '29/181', 'us': '36/181', 'ell0': '10/181', 'ell': '10/181', 'DS': '94/181', 'qY': '10/181', 'L': '110/181', 'p': '17/181', 'aU': '17/181'}
eq {'DIM1': 350, 'DIM2': 92, 'n=s+v': 90, 'ell0': -230}
le {'dO-d': 230, 'q-g-d': 1040, 'us+nu-d-q': 515, 'DS-u-d-q': 295, 'qY-ell0': 40, 'L-n-5v': 25, 'eO-EE': 75, 'LPQ': 25, 'RET-v': 15, 'DS-u-us-ell0': 190, 'dT-2N': 10, 'Hasse-pair': 70, 'Hasse-conditional': 115}
rest {'v': 255, 'e': 2080, 'h': 810, 'R': 55, 'EE': 325}

```
