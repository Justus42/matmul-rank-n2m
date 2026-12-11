Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: Schärfere Paarraumzeile am Extremalprofil

**hergeleitet (Prosa)** — Ich erhalte eine charakteristikfreie Verschärfung der bisherigen Paarraum-Ungleichung N0. Der Ansatz besteht darin, einen bereits im oberen Dimensionsbudget enthaltenen Unterraum abzuziehen, der aufgrund der Brent-Direktsumme vom zu zählenden Bild disjunkt ist.

Die neue Zeile lautet:

$$\boxed{2s+B+R+2a''_S\le 3D_S+3\nu.}$$

Gegenüber N0 entfällt auf der rechten Seite der Summand $u_S$. Am Extremalprofil von $63/13$ wird die neue Zeile um $3m/13$ verletzt.

**übernommen (Quelle)** — Gelesener Stand: [`7e956e62ad20ce8eb0f7b5add3ccae6609f7dade`](https://github.com/Justus42/matmul-rank-n2m/commit/7e956e62ad20ce8eb0f7b5add3ccae6609f7dade), Zweig `main`. Die Extremalprofildatei aus PR #951 liegt bereits auf diesem Stand vor.

## 1. Teilfrage: Welche Zeile angreifen?

**übernommen (Quelle)** — Am Extremalprofil gilt, in Einheiten von $d=3m/26$,

$$\begin{aligned}
g=d_Y=\nu=R=a''_S&=0,\\
d_\Omega=q&=d,\\
u=u_S&=2d,\\
D_S=B&=4d,\\
s=n&=5d.
\end{aligned}$$

**hergeleitet (Prosa)** — Ich wähle den Paarraum, also die erste der drei vorgeschlagenen Ansatzstellen. Allerdings ist nicht dessen nominelle Dimension das eigentliche Problem, sondern die vollständige Ausschöpfung dieser Dimension im Beweis von N0.

Denn bei $\ell_0=0$ gilt bereits die exakte Paarraumidentität

$$\mathscr D_S=U_S\times U.$$

Die Dimension $D_S=4d$ wäre unter diesen Profilannahmen also zwingend. Der entscheidende Verlust liegt eine Stufe später: bei der Verwendung des Delta-Bildes für die Abrechnung der quadratischen Multiplikate.

Dort werden zwei Räume gemeinsam gezählt, obwohl ihre Disjunktheit aus der Brent-Zerlegung folgt.

## 2. Teilfrage: Charakteristikfreie Verschärfung

### 2.1 Eingänge

**übernommen (Quelle)** — Aus [`chatgpt-ecke-deltaA-vier.md`, §5.1–5.3](https://github.com/Justus42/matmul-rank-n2m/blob/7e956e62ad20ce8eb0f7b5add3ccae6609f7dade/erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md):

$$\mathcal M=\delta(\mathscr D_S),\qquad\dim\mathcal M=D_S-a''_S,$$

$$\zeta=D_S-B-R\ge0.$$

Der dortige Beweis konstruiert den Raum

$$X=\mathcal M+a_1\mathcal M+c_1U_S$$

und zeigt in Gleichung (16):

$$\dim(X+c_2U_S)\le 2(D_S-a''_S)+u_S+\zeta+\nu.$$

Aus der Liftidentität folgt in Gleichung (18):

$$c_1^2W+c_1c_2W\subseteq X+c_2U_S+c_1V_3+c_2V_3,$$

wobei $\dim V_3\le\nu$.

Bezeichne den rechten Raum mit $\mathcal Q$. Damit gilt

$$\dim\mathcal Q\le 2(D_S-a''_S)+u_S+\zeta+3\nu.\tag{1}$$

Die bisherige Herleitung von N0 verwendet lediglich, dass der links enthaltene Raum Dimension $2s$ besitzt.

### 2.2 Der zusätzliche Dimensionsabzug

**hergeleitet (Prosa)** — Nach der charakteristikfreien Brent-Direktsumme T7 und der kombinierten $c$-Injektivität gilt

$$Z_H=c_1H+c_2H\subseteq Z,\qquad Z\cap K'=0.$$

Weil $U_S\subseteq K'$, folgt insbesondere

$$(c_1W+c_2W)\cap U_S=0.$$

Sämtliche beteiligten Vektoren sind auf $\Omega$ getragen. Multiplikation mit $c_1$ ist dort aufgrund der Wahl einer guten Richtung injektiv. Daher

$$\boxed{(c_1^2W+c_1c_2W)\cap c_1U_S=0.}\tag{2}$$

Nun enthält $\mathcal Q$ nach seiner Konstruktion nicht nur den ersten Raum aus (2), sondern ausdrücklich auch $c_1U_S$, denn dieser ist bereits Summand von $X$.

Somit enthält $\mathcal Q$ die direkte Summe

$$(c_1^2W+c_1c_2W)\oplus c_1U_S.$$

Ihre Dimension ist $2s+u_S$. Zusammen mit (1) ergibt das

$$2s+u_S\le 2(D_S-a''_S)+u_S+\zeta+3\nu.$$

Der Summand $u_S$ kürzt sich heraus. Nach Einsetzen von $\zeta=D_S-B-R$ folgt die neue Paarraumzeile:

$$\boxed{2s+B+R+2a''_S\le3D_S+3\nu.}\tag{N0+}$$

Der gesamte zusätzliche Beweisschritt besteht aus der Disjunktheit (2). Es wird weder durch das Körperelement 2 dividiert noch eine Symmetrisierung verwendet.

### 2.3 Verletzung des Extremalprofils

Am bisherigen Extremalpunkt ergibt sich:

| | In Einheiten von $d$ |
|---|---:|
| Linke Seite von N0+ | $14d$ |
| Rechte Seite von N0+ | $12d$ |
| Verletzung | $2d$ |

Die benötigte Paarraumkapazität beträgt $14d$, N0+ erlaubt nur $12d$. Die fehlende Kapazität ist $2d=3m/13$.

Es handelt sich damit um einen homogenen, in $m$ skalierenden Schnitt und nicht bloß um einen Ausschluss des exakten Gleichheitsfalls.

### 2.4 Neue Steigung

**hergeleitet (Prosa)** — Die LP-Rechnung mit N0+ liefert folgende Werte. Für die Rechnung habe ich sämtliche Zeilen aus GA §1.5 vorsichtshalber weggelassen, um keine ungeprüften Antigravity-Eingänge zu verwenden.

Neue charakteristikfreie Ranguntergrenze: **$354/73\approx4{,}849315$**, ein Zugewinn von rund $0{,}003161$ gegenüber $63/13$.

| Schranke | Wert |
|---|---:|
| Bisherige charakteristikfreie Schranke | $63/13$ |
| Bisherige Schranke bei $2\ne0$ | $606/125$ |
| Neue charakteristikfreie Schranke | **$354/73$** |

| LP-System | Alte Steigung | Mit N0+ |
|---|---:|---:|
| CERT | $63/13$ | $1692/349$ |
| FULL ohne GA §1.5 | $63/13$ | **$354/73$** |

Die Rechnung enthält eine exakte rationale Prüfung der primalen und dualen Zertifikate. Der alte Wert für FULL ohne GA §1.5 folgt auch daraus, dass CERT enthalten ist und der bisherige FULL-Optimalpunkt zulässig bleibt; dafür wurde kein separater Lauf ausgeführt.

### 2.5 Ganzzahliges Dualzertifikat

**hergeleitet (Prosa)** — Verwende folgende Gleichungen mit den angegebenen Gewichten:

| Gleichung | Gewicht |
|---|---:|
| DIM1 | 25 |
| DIM2 | 6 |
| $n-s-v=0$ | 20 |
| $\ell_0-g-d_\Omega-q+u=0$ | −15 |

Subtrahiere die folgenden Ungleichungen in der Konvention LHS ≤ 0:

| Zeile | Gewicht |
|---|---:|
| EE-2R | 5 |
| B+R-eps-sig | 20 |
| nu+sig-g-2d | 20 |
| dO-d | 15 |
| q-g-d | 50 |
| us+nu-d-q | 25 |
| DS-u-d-q | 10 |
| R-aS | 5 |
| qY-ell0 | 10 |
| L-n-5v | 5 |
| eO-EE | 15 |
| LPQ | 5 |
| RET-v | 5 |
| **N0+** | **5** |
| eps-nu-us | 20 |
| DS-u-us-ell0 | 5 |

Als nichtnegativer Rest verbleibt

$$140e+55h^*+5a''_S.$$

Damit folgt sogar die gewichtete Schranke

$$\boxed{73x\ge18m+140e+55h^*+5a''_S.}$$

Mit $x=5r-24m$ ergibt sich

$$\boxed{73r\ge354m+28e+11h^*+a''_S.}$$

Insbesondere folgt unter den Eingängen der bisherigen Kette:

$$\boxed{R_K(\langle3,2,m\rangle)\ge\left\lceil\frac{354m}{73}\right\rceil.}$$

## Abbruch und verbleibende Prüfung

**offen** — Die neue Disjunktheitsrechnung benötigt eine unabhängige Gegenlesung im gemeinsamen bewegten Rahmen. Die bisherige Kette einschließlich RET-v wurde als Eingang übernommen, nicht vollständig neu bewiesen. Eine Verschärfung der nominellen Dimension $D_S$ selbst behaupte ich nicht; verschärft wurde ihre Verwendung in N0.

Keine Repo-Änderung, kein Lean, keine Verwendung der gesperrten Antigravity-Datei.

**Bemerkenswert für die weitere Forschung:** Der neue charakteristikfreie Wert übertrifft sogar die bisherige Schranke $606/125$ für Charakteristik ungleich zwei. Dafür genügt ein einziger zusätzlicher Dimensionsabzug im bestehenden Paarraumbeweis.

Hier endet der Auftrag.

## Anhang A: Vollständiger Python-Code

Der Code aus der ursprünglichen Antwort ist unverändert eingebettet.

```python
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from sympy import Matrix, Rational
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
def solve(A):
 c=row(x=1); G=Matrix([r for _,r,_ in E]); h=Matrix([b for _,_,b in E]); M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A]); cc=Matrix(c)
 z=linprog(c,A_ub=M.tolist(),b_ub=list(b),A_eq=G.tolist(),b_eq=list(h),bounds=(0,None),method='highs'); assert z.success
 p=Matrix([Rational(str(i)).limit_denominator(10**6) for i in z.x]); assert min(p)>=0 and min(b-M*p)>=0 and G*p==h
 cols=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
 weights=list(z.eqlin.marginals)+list(-z.ineqlin.marginals)+list(z.lower.marginals)
 inds=[i for i,w in enumerate(weights) if abs(w)>1e-8]; a,params=cols[:,inds].gauss_jordan_solve(cc); assert not params
 w=[Rational(0)]*cols.cols
 for i,j in zip(inds,a):w[i]=j
 lam=Matrix(w[:len(E)]); y=Matrix(w[len(E):len(E)+len(A)]); rest=Matrix(w[len(E)+len(A):]); assert min(y)>=0 and min(rest)>=0 and G.T*lam-M.T*y+rest==cc and (h.T*lam-b.T*y)[0]==p[0]
 from sympy import ilcm
 den=ilcm(*[i.q for i in w]); print('x=',p[0], 'r/m=',(24+p[0])/5,'den=',den); print('primal', {k:str(t) for k,t in zip(V,p) if t}); print('eq', {k:int(den*t) for (k,_,_),t in zip(E,lam) if t});print('le', {k:int(den*t) for (k,_,_),t in zip(A,y) if t});print('rest',{k:int(den*t) for k,t in zip(V,rest) if t})
solve(A[:-1]);solve(A)
# Remaining characteristic-free rows of the published FULL table.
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
# No §1.5 rows used here.
print('FULL without section 1.5:');solve(A)

```

## Anhang B: Unveränderte Rohausgabe

```text
x= 3/13 r/m= 63/13 den= 416
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26'}
eq {'DIM1': 160, 'DIM2': 32, 'n=s+v': 120, 'ell0': -60}
le {'EE-2R': 35, 'B+R-eps-sig': 130, 'eps-g-2d': 130, 'nu+sig-g-2d': 130, 'dO-d': 60, 'q-g-d': 140, 'us+nu-d-q': 20, 'DS-u-d-q': 60, 'R-aS': 40, 'N0': 20, 'qY-ell0': 60, 'L-n-5v': 30, 'eO-EE': 95, 'LPQ': 30, 'RET-v': 30}
rest {'v': 10, 'g': 20, 'e': 800, 'h': 320, 'nu': 30, 'eO': 5}
x= 84/349 r/m= 1692/349 den= 349
primal {'x': '84/349', 'v': '54/349', 'd': '15/349', 'n': '174/349', 's': '120/349', 'B': '30/349', 'eps': '30/349', 'nu': '30/349', 'dT': '420/349', 'u': '30/349', 'dO': '15/349', 'q': '15/349', 'DS': '60/349', 'L': '444/349'}
eq {'DIM1': 125, 'DIM2': 28, 'n=s+v': 100, 'ell0': -50, 'ell': -10}
le {'EE-2R': 25, 'B+R-eps-sig': 105, 'eps-g-2d': 105, 'nu+sig-g-2d': 110, 'dO-d': 50, 'q-g-d': 120, 'DS-u-d-q': 60, 'R-aS': 25, 'qY-ell0': 50, 'L-n-5v': 25, 'eO-EE': 75, 'LPQ': 25, 'RET-v': 25, 'N0-new': 20}
rest {'g': 10, 'e': 670, 'h': 265, 'sig': 5, 'ell': 10, 'aS': 15}
FULL without section 1.5:
x= 18/73 r/m= 354/73 den= 73
primal {'x': '18/73', 'v': '4/219', 'g': '16/219', 'd': '17/219', 'n': '44/73', 's': '128/219', 't': '12/73', 'B': '92/219', 'eps': '50/219', 'sig': '14/73', 'nu': '8/219', 'dT': '80/219', 'kap': '20/219', 'u': '58/219', 'dO': '17/219', 'q': '11/73', 'us': '14/73', 'ell0': '8/219', 'ell': '8/219', 'DS': '36/73', 'qY': '8/219', 'L': '152/219', 'p': '25/219', 'aU': '17/219'}
eq {'DIM1': 25, 'DIM2': 6, 'n=s+v': 20, 'ell0': -15}
le {'EE-2R': 5, 'B+R-eps-sig': 20, 'nu+sig-g-2d': 20, 'dO-d': 15, 'q-g-d': 50, 'us+nu-d-q': 25, 'DS-u-d-q': 10, 'R-aS': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'RET-v': 5, 'N0-new': 5, 'eps-nu-us': 20, 'DS-u-us-ell0': 5}
rest {'e': 140, 'h': 55, 'aS': 5}

```
