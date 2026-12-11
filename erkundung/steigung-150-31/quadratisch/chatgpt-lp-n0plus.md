Außerhalb der Stufen, ungeprüft, kein Status.

# ChatGPT: N0+ in den LP-Systemen für 2 ≠ 0 und Charakteristik 2

**übernommen (Quelle)** — Antwort von ChatGPT im Abo auf `auftrag-chatgpt-lp-n0plus.md` vom 11.12.2026. Justus hat sie als Datei in den Begleitchat gegeben; sie ist unverändert bis auf die erste Zeile, die hier durch diesen Kopf ersetzt ist.

---

# N0+ in den LP-Systemen für 2 ≠ 0 und Charakteristik 2

**gerechnet (Programm)** — Bei $2\ne0$ hebt N0+ die Steigung von $606/125$ auf **$1722/355=4{,}850704225\ldots$**. A1 und (1)/(7a) ändern dieses Optimum nicht. In Charakteristik 2 ergibt die Rechnung mit RET-v weiterhin $354/73$; A1* liefert keinen zusätzlichen Gewinn. Ohne RET-v beträgt das Optimum mit N0+ und A1* dagegen $1110/229$.

## Lesebasis und Abgrenzung

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Pfadpräfix `erkundung/steigung-150-31/quadratisch/`. Die folgenden Blob-IDs identifizieren die gelesenen Dateien; ein gemeinsamer Commit-Hash wurde nicht ermittelt.

| Datei | Blob-ID |
|---|---|
| [auftrag-chatgpt-lp-n0plus.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/quadratisch/auftrag-chatgpt-lp-n0plus.md) | `c65cf7ee9e70a80d4c1221288cbb9e5dcddbb63e` |
| [chatgpt-paarraumzeile.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md) (PZ) | `5db9321325a70a703fa28c711fd7350858b31285` |
| [claude/fable-gegenlesung-n0plus.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/quadratisch/claude/fable-gegenlesung-n0plus.md) | Gegenlesung §1–2 und Randbefunde; Hash nicht protokolliert |
| [claude/fable-gegenlesung-strata.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/quadratisch/claude/fable-gegenlesung-strata.md) | `f2313f8ff0c5f3720028199273bac575910399d3` |
| [chatgpt-grenzanalyse-steigung.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md) (GA) | `b17c4d415471db8a9a59327f01eabd33f6cbe950` |

**übernommen (Quelle)** — N0+ lautet $2s+B+R+2a''_S\le3D_S+3\nu$. Fables Gegenlesung bestätigt den neuen Disjunktheitsschritt unter den bisherigen Eingängen. Die Zeile RET-v lautet $\delta_T+B+2EE\le n+4v+q_Y+4R+2\nu$. Sie steht in PZ, aber nicht in GA; Fable konnte ihre Herleitung und Charakteristikfreiheit aus der Lesebasis nicht prüfen. Deswegen werden die GA-Systeme ohne RET-v und die Vergleichssysteme mit RET-v getrennt gerechnet. Die Vergleichsbasis $354/73$ gehört zur zweiten Variante.

**übernommen (Quelle)** — Normierung $m=1$, $x=5r-24m$, $d_Y=d-d_\Omega$, `h=h*`, `aS=a''_S`, `dT=delta_T`, `tl=t_lambda`. Alle LP-Dimensionsvariablen sind nichtnegativ. Die Rechnung übernimmt GA §1.1–1.4, einschließlich der expliziten gewichteten Zeilen und redundanten Projektionen. Für odd gilt $\delta_T=0$ und $\sigma\le\epsilon-\nu$; C7 und C9 sind im two-System enthalten. N0 bleibt neben N0+ stehen. In der zweiten odd-Variante werden A1, FP6a=(1), (7a) und die drei direkten t_lambda-Kappen aus §1.5 eingesetzt. Die Kappen werden ausdrücklich ausgewiesen; die zusätzliche Kontrolle mit dem gesamten eindeutig übersetzbaren §1.5-Block ergibt ebenfalls dasselbe Optimum. Für two werden auch die charakteristikfreien t_lambda-Zeilen separat mitgerechnet, weil „charakteristikfreie Zeilen“ auch §1.5 einschließen kann; dies ändert das Ergebnis nicht.

**übernommen (Quelle)** — In Codekonvention `LHS <= b`, mit $m=1$:

- A1: $2v+19d-24d_\Omega+19e+6h^*+2\nu-10x\le-3$.
- FP6a=(1): $6n-L-12d_\Omega-12t_\lambda-h^*+2\nu\le0$.
- (7a): $10g+15d-12d_\Omega+15e+4h^*+2\nu-8x-12t_\lambda\le-3$.
- A1*: $2v+7d-12d_\Omega+19e+6h^*+2\nu-10x-\delta_T\le-3$.

**offen** — Keine neuen Zeilen hergeleitet: Die zusätzlichen Zeilen gegenüber GA Anhang A sind Übersetzungen der dort explizit aufgeführten Tabellenzeilen. Hilfsgrößen, die nicht Teil des skalaren LP sind, werden wie in GA projiziert oder nicht eingesetzt. Konkret: $\dim D_H$ in $\delta_T\le\dim D_H$ ist nicht eigenständig begrenzt; die blockabhängige FP3-Kappe ist nicht gemeinsam linear; die A4-Kappe mit $\dim(F^\Omega/M^\infty)$ hat ohne weitere Information keine nichttriviale skalare Projektion (Hilfsdimension darf null sein). Ebenso keine eigenständige Einschränkung aus $a_b\le a_U+g$, aus den bloßen Definitionen von Zwischenräumen oder aus einer nicht separat gekappten Hilfsgröße. Die alten gemeinsamen Fehlerraumzeilen sind laut GA von $s\le3g+6d$ dominiert. Q23/Q25 werden gemäß GA durch $3\Delta_H+\chi=n+5v-L$ projiziert. Kein G1, keine Stratum- oder Subkegelannahme aus §1.6, keine hypothetische Zeile (9). Die Zertifikate betreffen rationale Relaxationen, nicht die Realisierbarkeit eines Brent-Profils. Keine Repo-Änderung, kein Lean.

## 1. Charakteristik ungleich zwei

**gerechnet (Programm)** — Ohne §1.5 und ohne RET-v: $x=18/71$, $r/m=1722/355$. Die alte Vergleichsbasis wurde im selben Modell ohne N0+ exakt als $606/125$ reproduziert. Der Gewinn ist $24/8875\approx0{,}002704225$.

Ein Primalprofil, in Einheiten $m/355$ (nicht aufgeführte Variablen null):

| Variable | Zähler | Variable | Zähler |
|---|---:|---|---:|
| x | 90 | g | 24 |
| d | 33 | n | 216 |
| s | 216 | t | 36 |
| B | 180 | eps | 90 |
| sig | 90 | kap | 108 |
| u | 114 | dO | 33 |
| q | 57 | us | 90 |
| DS | 204 | L | 216 |
| p | 57 | aU | 33 |

Mit A1 und FP6a/(7a) kommt `tl=57/355` hinzu; das übrige Profil bleibt unverändert. Alle drei Zusatzzeilen sind aktiv, aber das Optimum steigt nicht. Dasselbe gilt, wenn RET-v hinzugefügt wird (in odd bereits redundant) oder wenn auch die übrigen eindeutig übersetzbaren unbedingten §1.5-Zeilen mitgerechnet werden.

**gerechnet (Programm)** — Dualzertifikat für das erste odd-System: Multiplikatornenner 852, Zielfunktionskoeffizient $852x$, rechte Seite 216. Die Gleichungsgewichte sind `DIM1:105, DIM2:34, n=s+v:50, ell0:-48, ell:-132, dT=0:-10`. Die zu subtrahierenden Ungleichungen sowie der nichtnegative Rest stehen vollständig im ersten Ausgabeblock. Damit gilt aus genau diesem Zertifikat $852x\ge216+228v+1632e+588h^*+120a''_S+132\ell$. Die drei größten Ungleichungsmultiplikatoren (normalisiert auf die Zielfunktion x) sind `q-g-d:30/71`, `DS-u-d-q:11/71`, `N0+:5/71`.

**gerechnet (Programm)** — Dualzertifikat für das zweite odd-System (A1 und (1)/(7a)): Nenner 426, RHS 108; Gleichungsgewichte `DIM1:100, DIM2:17, n=s+v:25, ell0:-5, ell:-33, dT=0:-5`. Der nichtnegative Rest lautet $138v+816e+299h^*+60a''_S+33\ell$. Die drei größten Ungleichungsmultiplikatoren sind `dO-d:171/142`, `q-g-d:30/71`, `DS-u-d-q:15/71`. Vollständige Gewichte und sämtliche aktiven Zeilen: Ausgabeblock 2. Unterschiedliche optimale Duale sind möglich; die Rangfolge ist die des ausgegebenen Zertifikats, keine kanonische Eigenschaft der LPs.

## 2. Charakteristik zwei

**gerechnet (Programm)** — Ohne RET-v: $x=54/229$, $r/m=1110/229$. A1* ist am ausgegebenen Optimum aktiv, aber sein Hinzufügen ändert den bereits mit N0+ erhaltenen Wert nicht. Ein Primalprofil in Einheiten $m/229$:

| Variable | Zähler | Variable | Zähler |
|---|---:|---|---:|
| x | 54 | g | 24 |
| d | 15 | n | 144 |
| s | 144 | t | 36 |
| B | 108 | eps | 54 |
| sig | 54 | dT | 72 |
| kap | 36 | u | 78 |
| dO | 15 | q | 39 |
| us | 54 | DS | 132 |
| L | 144 | p | 39 |
| aU | 15 | | |

Alle anderen Größen null; mit den charakteristikfreien §1.5-Kappen wird `tl=39/229` gewählt. Das ganzzahlige Dual des Hauptlaufs (A1*, ohne RET-v) hat Nenner 16488 und RHS 3888; der nichtnegative Rest ist $3440v+31680e+10400h^*+840\nu+2160a''_S$. Die drei größten Ungleichungsgewichte sind `dO-d:125/229`, `q-g-d:90/229`, `us+nu-d-q:45/229`, wobei `DS-u-us-ell0` mit dem dritten Wert gleichauf liegt. Der dritte Ausgabeblock enthält die vollständige Liste aller aktiven Zeilen sowie sämtliche Gewichte.

**gerechnet (Programm)** — Mit RET-v: $x=18/73$, $r/m=354/73$. Das LP ohne A1* reproduziert genau dieselbe Steigung. Ein Primalprofil mit A1*, in Einheiten $m/219$ (Ausgabeblock 6):

| Variable | Zähler | Variable | Zähler |
|---|---:|---|---:|
| x | 54 | v | 4 |
| g | 16 | d | 17 |
| n | 132 | s | 128 |
| t | 36 | B | 92 |
| eps | 50 | sig | 42 |
| nu | 8 | dT | 80 |
| kap | 20 | u | 58 |
| dO | 17 | q | 33 |
| us | 42 | ell0 | 8 |
| DS | 108 | L | 152 |
| qY | 8 | p | 33 |
| aU | 9 | ell | 8 |

Nicht aufgeführte Variablen null. A1* besitzt sogar Schlupf $24/219=8/73$. Das Dualzertifikat hat Nenner 73, RHS 18, Rest $140e+55h^*+5a''_S$. Die Gleichungsgewichte sind `DIM1:25, DIM2:6, n=s+v:20, ell0:-15`. Die vollständige Liste der subtrahierten Ungleichungen ist in Ausgabeblock 6 enthalten; die drei größten Multiplikatoren sind `q-g-d:30/73`, `Q19:20/73`, `dO-d:15/73`, mit Gleichstand beim dritten Platz (`DS-u-us-ell0`, `eO-EE`). A1* hat Dualgewicht null. Auch die Variante mit charakteristikfreien §1.5-Kappen bleibt bei $354/73$.

**offen** — RET-v bleibt ein übernommener Eingang mit der von Fable markierten offenen Fundstelle. Ohne ihn beansprucht diese Rechnung ausdrücklich nicht $354/73$ in Charakteristik 2. Das odd-Ergebnis hängt nicht an RET-v.

## 3. Rechenprüfung

**gerechnet (Programm)** — HiGHS liefert nur die Kandidaten für den aktiven Träger. Primal- und Dualvektor werden durch rationale Gauß-Jordan-Elimination rekonstruiert. Für $Gz=H$, $Mz\le b$, $z\ge0$ und $c=e_x$ prüft das Programm exakt $Gz=H$, $b-Mz\ge0$, $z\ge0$ sowie $G^T\lambda-M^Ty+w=c$, $y,w\ge0$ und $H^T\lambda-b^Ty=c^Tz$. Für die ganzzahligen Zertifikate werden alle Multiplikatoren mit ihrem gemeinsamen Nenner D multipliziert. Die Ausgabe `tight` nennt alle aktiven Ungleichungen, `zero` die aktiven Nichtnegativitätsbedingungen; sämtliche Gleichungen sind immer aktiv. `top3` ordnet die Ungleichungen nach Dualgewicht (bei Gleichstand Reihenfolge im Programm). Alle berechneten LPs bestehen die exakten Prüfungen.

## Anhang A — Vollständiger ausgeführter Python-Code


```python
from sympy import Matrix, Rational as Q, ilcm
from scipy.optimize import linprog
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell'.split()
def row(**kw):
    assert set(kw)<=set(V),kw
    return [Q(kw.get(k,0)) for k in V]
def model(char, section=False, n0plus=True, ret=False, a1star=False, full15=False):
    E=[]; A=[]
    def eq(name,b=0,**kw): E.append((name,row(**kw),Q(b)))
    def le(name,b=0,**kw): A.append((name,row(**kw),Q(b)))
    eq('DIM1',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
    eq('DIM2',3,s=5,x=8,g=-10,d=-15,e=-15,h=-5)
    eq('n=s+v',n=1,s=-1,v=-1)
    eq('ell0',ell0=1,g=-1,dO=-1,q=-1,u=1)
    eq('ell',ell=1,g=-1,d=-1,q=-1,u=1)
    le('s-t-B',s=1,t=-1,B=-1)
    le('2t-B-EE',t=2,B=-1,EE=-1)
    le('2t-B-2nu',t=2,B=-1,nu=-2)
    le('2t-B-2R',t=2,B=-1,R=-2)
    le('EE-d',EE=1,d=-1)
    le('EE-2R',EE=1,R=-2)
    le('R-EE',R=1,EE=-1)
    le('B+R-eps-sig',B=1,R=1,eps=-1,sig=-1)
    le('eps-g-2d',eps=1,g=-1,d=-2)
    le('nu+sig-g-2d',nu=1,sig=1,g=-1,d=-2)
    le('nu-eps',nu=1,eps=-1)
    le('t-s',t=1,s=-1)
    le('t+B-n',t=1,B=1,n=-1)
    le('B+R-n',B=1,R=1,n=-1)
    le('R-eps',R=1,eps=-1)
    le('R43',s=1,t=-1,kap=-3,nu=-4)
    le('kap-B',kap=1,B=-1)
    le('B-2t-kap',B=1,t=-2,kap=-1)
    le('kap+2t-B-EE',kap=1,t=2,B=-1,EE=-1)
    le('s-3g-6d',s=1,g=-3,d=-6)
    le('s-2pair',s=1,eps=-2,sig=-2)
    le('dO-d',dO=1,d=-1)
    le('q-g-d',q=1,g=-1,d=-1)
    le('us-u',us=1,u=-1)
    le('u-us-g',u=1,us=-1,g=-1)
    le('us+nu-d-q',us=1,nu=1,d=-1,q=-1)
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
    le('DS-u-d-q',DS=1,u=-1,d=-1,q=-1)
    le('u+us+qY-DS',u=1,us=1,qY=1,DS=-1)
    le('R-aS',R=1,aS=-1)
    le('aS-d',aS=1,d=-1)
    le('N0',s=2,B=1,R=1,aS=2,DS=-3,us=-1,nu=-3)
    le('nu-qY',nu=1,qY=-1)
    le('qY-ell0',qY=1,ell0=-1)
    le('Q20',qY=1,nu=-4,h=-1)
    le('Q24',qY=1,nu=-2,v=-1,h=-1)
    le('L-n-5v',L=1,n=-1,v=-5)
    le('n-L',n=1,L=-1)
    le('n-m',b=0,n=-2,x=-3,g=5,d=5,e=5)
    le('L-dimS',L=1,n=-3,x=-2,g=4,d=3,e=3)
    le('eO-EE',eO=1,EE=-1)
    le('eta-eO',eta=1,eO=-1)
    le('eta-2nu',eta=1,nu=-2)
    le('EE-eO-2nu',EE=1,eO=-1,nu=-2)
    le('2t-B-eO',t=2,B=-1,eO=-1)
    le('LPQ',n=6,B=-6,L=-1,qY=-1,eO=-3,dT=-1)
    le('new-kernel',n=6,B=-9,L=-1,h=-1,eta=-3,s=1)
    le('dT-h-v-B',dT=1,h=-1,v=-1,B=-1)
    le('dT-2v-B',dT=1,v=-2,B=-1)
    le('dT-2N',dT=1,n=-2,B=2)
    le('dT-2(N-t)-B',dT=1,n=-2,B=1,t=2)
    # Additional explicit rows of GA tables 1.1--1.4, including redundant ones.
    le('Q19',B=1,R=1,nu=1,g=-2,d=-4)
    le('R43-proj1',s=1,B=-3,EE=-3,t=5,nu=-4)
    le('R43-proj2',s=1,t=-1,B=-3,nu=-4)
    le('GR6s',s=6,B=-8,EE=-3,nu=-4)
    le('GR3s',s=3,g=-8,d=-16,nu=2,R=1)
    le('C1',-18,v=35,g=15,e=160,h=65,nu=20,R=10,x=-83)
    le('u+nu-budget',u=1,nu=1,g=-1,dO=-1,q=-1)
    le('pair-DeltaA',eps=1,sig=1,u=-2,ell0=-1)
    le('eps-Lspace',eps=1,us=-1,ell0=-1)
    le('DS-lower-nu',u=1,us=1,nu=1,DS=-1)
    le('DS-upper',DS=1,g=-1,us=-1,dO=-1,q=-1)
    le('zeta>=0',B=1,R=1,DS=-1)
    le('EV20',s=2,B=1,R=3,g=-3,us=-4,dO=-3,q=-3,nu=-3)
    le('N1',s=2,B=1,R=3,g=-3,us=-4,d=-3,q=-3,nu=-3)
    le('N0-DeltaA',s=2,B=1,R=3,u=-7,ell0=-3,nu=-3)
    le('N2',-15,v=28,e=131,h=53,R=13,x=-68)
    le('P18-dual',-27,v=50,e=235,h=95,R=25,nu=20,x=-122)
    le('Q21',-6,v=9,g=5,e=48,h=17,nu=4,x=-25,dT=-2)
    # 2n <= rho_J = 3 - dim S, expressed with DIM3 (m=1).
    le('2n-rhoJ',6,n=10,x=1,g=-5)
    if char=='odd':
        eq('dT=0',dT=1)
        le('sig-eps+nu',sig=1,eps=-1,nu=1)
        # Q23/Q25 after 3 Delta_H + chi = n + 5v - L.
        le('Q23-proj',-6,v=19,g=5,e=48,h=17,nu=4,x=-25,n=2,L=-2)
        le('Q25-proj',-6,v=17,g=5,e=48,h=17,nu=8,x=-25,n=2,L=-2)
    else:
        le('C7',-6,v=11,g=5,e=56,h=19,nu=6,R=2,x=-29)
        le('C9',-78,v=125,g=65,e=720,h=245,nu=60,x=-373)
    if section or full15:
        le('tl-dO-g',tl=1,dO=-1,g=-1)
        le('tl-q',tl=1,q=-1)
        le('eps-dO-tl',eps=1,dO=-1,tl=-1)
    if section:
        assert char=='odd'
        le('A1',-3,v=2,d=19,dO=-24,e=19,h=6,nu=2,x=-10)
        le('FP6a=(1)',n=6,L=-1,dO=-12,tl=-12,h=-1,nu=2)
        le('7a',-3,g=10,d=15,dO=-12,e=15,h=4,nu=2,x=-8,tl=-12)
    if full15 and char=='odd':
        le('p-tl',p=1,tl=-1)
        le('global-pair',eps=1,sig=1,qY=1,dO=-2,q=-2)
        le('FPall',n=6,L=-1,dO=-12,q=-12,qY=5)
        le('FP6a-full',n=6,L=-1,dO=-12,tl=-12,h=-1,nu=2)
        le('FP6b',n=6,L=-1,dO=-12,tl=-6,p=-6,h=-1,nu=-4)
        le('FP7',n=6,L=-1,dO=-12,tl=-10,p=-2,h=-1)
        le('7b',-9,g=35,e=30,nu=10,x=-19,d=30,dO=-60,tl=-60,h=-5)
        le('8',-39,g=135,e=180,h=35,nu=30,x=-99,d=180,dO=-180,tl=-180)
        le('Lverl-proj',-6,v=9,g=5,e=48,h=17,nu=4,x=-25,d=48,dO=-48)
    if n0plus: le('N0+',s=2,B=1,R=1,aS=2,DS=-3,nu=-3)
    if ret: le('RET-v',dT=1,n=-1,B=1,v=-4,qY=-1,R=-4,EE=2,nu=-2)
    if a1star: le('A1*',-3,v=2,d=7,dO=-12,e=19,h=6,nu=2,x=-10,dT=-1)
    return E,A

def solve(label,**kw):
    E,A=model(**kw); c=Matrix(row(x=1)); G=Matrix([r for _,r,_ in E]); H=Matrix([b for _,_,b in E]); M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A])
    f=linprog(list(c),A_ub=M.tolist(),b_ub=list(b),A_eq=G.tolist(),b_eq=list(H),bounds=(0,None),method='highs')
    assert f.success,f.message
    J=[i for i,w in enumerate(f.x) if abs(w)>1e-8]; I=[i for i,w in enumerate(f.ineqlin.residual) if abs(w)<1e-8]
    K=G.col_join(M[I,:]); bb=H.col_join(b[I,:]); sol,pars=K[:,J].gauss_jordan_solve(bb); assert not pars
    z=Matrix.zeros(len(V),1)
    for i,w in zip(J,sol): z[i]=w
    assert G*z==H and all(w>=0 for w in z) and all(w>=0 for w in b-M*z)
    C=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
    weights=list(f.eqlin.marginals)+list(-f.ineqlin.marginals)+list(f.lower.marginals)
    J=[i for i,w in enumerate(weights) if abs(w)>1e-8]; sol,pars=C[:,J].gauss_jordan_solve(c); assert not pars
    w=Matrix.zeros(C.cols,1)
    for i,a in zip(J,sol): w[i]=a
    lam=w[:len(E),0]; y=w[len(E):len(E)+len(A),0]; rest=w[len(E)+len(A):,0]
    assert all(a>=0 for a in y) and all(a>=0 for a in rest) and C*w==c
    val=(c.T*z)[0]; assert (H.T*lam-b.T*y)[0]==val
    D=ilcm(*[a.q for a in w],1)
    print(label,'rows=',len(E),len(A),'x=',val,'r/m=',(24+val)/5)
    print('primal', {k:str(a) for k,a in zip(V,z) if a})
    print('tight', [name for (name,_,_),a in zip(A,b-M*z) if not a])
    print('zero', [k for k,a in zip(V,z) if not a])
    print('dual denominator',D,'eq',{name:int(a*D) for (name,_,_),a in zip(E,lam) if a},'subtract',{name:int(a*D) for (name,_,_),a in zip(A,y) if a},'nonneg',{k:int(a*D) for k,a in zip(V,rest) if a})
    print('dual rhs',int(D*val),'top3',[(name,str(a),int(D*a)) for name,a in sorted(zip([n for n,_,_ in A],y),key=lambda p:-p[1])[:3]])
    print('exact primal and dual OK')
    return val
if __name__=='__main__':
    for ret in [False,True]:
        for char,section,star in [('odd',False,False),('odd',True,False),('two',False,True)]:
            solve(f'{char} section={section} A1*={star} RET={ret}',char=char,section=section,a1star=star,ret=ret)
    solve('odd old strict',char='odd',n0plus=False)
    solve('odd old full15',char='odd',n0plus=False,full15=True)
    solve('odd N0+ full15',char='odd',full15=True)
    solve('two N0+ without A1* RET',char='two',ret=True)
    solve('two N0+ without A1* no RET',char='two')
    solve('two N0+ A1* full15 all rows no RET',char='two',a1star=True,full15=True)
    solve('two N0+ A1* full15 all rows RET',char='two',a1star=True,full15=True,ret=True)
    solve('two old strict',char='two',n0plus=False)
```

## Anhang B — Unveränderte Rohausgabe

```text
odd section=False A1*=False RET=False rows= 6 86 x= 18/71 r/m= 1722/355
primal {'x': '18/71', 'g': '24/355', 'd': '33/355', 'n': '216/355', 's': '216/355', 't': '36/355', 'B': '36/71', 'eps': '18/71', 'sig': '18/71', 'kap': '108/355', 'u': '114/355', 'dO': '33/355', 'q': '57/355', 'us': '18/71', 'DS': '204/355', 'L': '216/355', 'p': '57/355', 'aU': '33/355'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj', 'N0+']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'ell0', 'aS', 'qY', 'eO', 'eta', 'tl', 'ell']
dual denominator 852 eq {'DIM1': 105, 'DIM2': 34, 'n=s+v': 50, 'ell0': -48, 'ell': -132, 'dT=0': -10} subtract {'EE-2R': 30, 'dO-d': 48, 'q-g-d': 360, 'us+nu-d-q': 48, 'DS-u-us-ell0': 48, 'DS-u-d-q': 132, 'Q24': 10, 'L-n-5v': 48, 'eO-EE': 30, 'LPQ': 10, 'Q25-proj': 19, 'N0+': 60} nonneg {'v': 228, 'e': 1632, 'h': 588, 'aS': 120, 'ell': 132}
dual rhs 216 top3 [('q-g-d', '30/71', 360), ('DS-u-d-q', '11/71', 132), ('N0+', '5/71', 60)]
exact primal and dual OK
odd section=True A1*=False RET=False rows= 6 92 x= 18/71 r/m= 1722/355
primal {'x': '18/71', 'g': '24/355', 'd': '33/355', 'n': '216/355', 's': '216/355', 't': '36/355', 'B': '36/71', 'eps': '18/71', 'sig': '18/71', 'kap': '108/355', 'u': '114/355', 'dO': '33/355', 'q': '57/355', 'us': '18/71', 'DS': '204/355', 'L': '216/355', 'tl': '57/355', 'p': '57/355', 'aU': '33/355'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'A1', 'FP6a=(1)', '7a', 'N0+']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'ell0', 'aS', 'qY', 'eO', 'eta', 'ell']
dual denominator 426 eq {'DIM1': 100, 'DIM2': 17, 'n=s+v': 25, 'ell0': -5, 'ell': -33, 'dT=0': -5} subtract {'EE-2R': 15, 'dO-d': 513, 'q-g-d': 180, 'DS-u-us-ell0': 5, 'DS-u-d-q': 90, 'u+us+qY-DS': 5, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'u+nu-budget': 52, 'A1': 19, 'N0+': 30} nonneg {'v': 138, 'e': 816, 'h': 299, 'aS': 60, 'ell': 33}
dual rhs 108 top3 [('dO-d', '171/142', 513), ('q-g-d', '30/71', 180), ('DS-u-d-q', '15/71', 90)]
exact primal and dual OK
two section=False A1*=True RET=False rows= 5 86 x= 54/229 r/m= 1110/229
primal {'x': '54/229', 'g': '24/229', 'd': '15/229', 'n': '144/229', 's': '144/229', 't': '36/229', 'B': '108/229', 'eps': '54/229', 'sig': '54/229', 'dT': '72/229', 'kap': '36/229', 'u': '78/229', 'dO': '15/229', 'q': '39/229', 'us': '54/229', 'DS': '132/229', 'L': '144/229', 'p': '39/229', 'aU': '15/229'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'GR6s', 'GR3s', 'C1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'N0+', 'A1*']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'eta', 'tl', 'ell']
dual denominator 16488 eq {'DIM2': 1504, 'n=s+v': 2480, 'ell0': -3240} subtract {'EE-2R': 765, 'dO-d': 9000, 'q-g-d': 6480, 'us+nu-d-q': 3240, 'DS-u-us-ell0': 3240, 'dT-2N': 480, 'GR6s': 255, 'GR3s': 450, '2n-rhoJ': 344, 'N0+': 1080, 'A1*': 480} nonneg {'v': 3440, 'e': 31680, 'h': 10400, 'nu': 840, 'aS': 2160}
dual rhs 3888 top3 [('dO-d', '125/229', 9000), ('q-g-d', '90/229', 6480), ('us+nu-d-q', '45/229', 3240)]
exact primal and dual OK
odd section=False A1*=False RET=True rows= 6 87 x= 18/71 r/m= 1722/355
primal {'x': '18/71', 'g': '24/355', 'd': '33/355', 'n': '216/355', 's': '216/355', 't': '36/355', 'B': '36/71', 'eps': '18/71', 'sig': '18/71', 'kap': '108/355', 'u': '114/355', 'dO': '33/355', 'q': '57/355', 'us': '18/71', 'DS': '204/355', 'L': '216/355', 'p': '57/355', 'aU': '33/355'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj', 'N0+']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'ell0', 'aS', 'qY', 'eO', 'eta', 'tl', 'ell']
dual denominator 852 eq {'DIM1': 105, 'DIM2': 34, 'n=s+v': 50, 'ell0': -114, 'ell': -66, 'dT=0': -48} subtract {'EE-2R': 30, 'dO-d': 114, 'q-g-d': 360, 'us+nu-d-q': 104, 'DS-u-us-ell0': 104, 'DS-u-d-q': 76, 'qY-ell0': 10, 'L-n-5v': 10, 'eO-EE': 30, 'LPQ': 10, 'Q21': 19, 'N0+': 60} nonneg {'v': 276, 'e': 1632, 'h': 598, 'aS': 120, 'ell': 66}
dual rhs 216 top3 [('q-g-d', '30/71', 360), ('dO-d', '19/142', 114), ('us+nu-d-q', '26/213', 104)]
exact primal and dual OK
odd section=True A1*=False RET=True rows= 6 93 x= 18/71 r/m= 1722/355
primal {'x': '18/71', 'g': '24/355', 'd': '33/355', 'n': '216/355', 's': '216/355', 't': '36/355', 'B': '36/71', 'eps': '18/71', 'sig': '18/71', 'kap': '108/355', 'u': '114/355', 'dO': '33/355', 'q': '57/355', 'us': '18/71', 'DS': '204/355', 'L': '216/355', 'tl': '57/355', 'p': '57/355', 'aU': '33/355'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'A1', 'FP6a=(1)', '7a', 'N0+']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'ell0', 'aS', 'qY', 'eO', 'eta', 'ell']
dual denominator 852 eq {'DIM1': 105, 'DIM2': 34, 'n=s+v': 50, 'ell0': -114, 'ell': -66, 'dT=0': -48} subtract {'EE-2R': 30, 'dO-d': 114, 'q-g-d': 360, 'us+nu-d-q': 104, 'DS-u-us-ell0': 104, 'DS-u-d-q': 76, 'qY-ell0': 10, 'L-n-5v': 10, 'eO-EE': 30, 'LPQ': 10, 'Q21': 19, 'N0+': 60} nonneg {'v': 276, 'e': 1632, 'h': 598, 'aS': 120, 'ell': 66}
dual rhs 216 top3 [('q-g-d', '30/71', 360), ('dO-d', '19/142', 114), ('us+nu-d-q', '26/213', 104)]
exact primal and dual OK
two section=False A1*=True RET=True rows= 5 87 x= 18/73 r/m= 354/73
primal {'x': '18/73', 'v': '4/219', 'g': '16/219', 'd': '17/219', 'n': '44/73', 's': '128/219', 't': '12/73', 'B': '92/219', 'eps': '50/219', 'sig': '14/73', 'nu': '8/219', 'dT': '80/219', 'kap': '20/219', 'u': '58/219', 'dO': '17/219', 'q': '11/73', 'us': '14/73', 'ell0': '8/219', 'DS': '36/73', 'L': '152/219', 'qY': '8/219', 'p': '11/73', 'aU': '3/73', 'ell': '8/219'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'eO-EE', 'eta-eO', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'GR6s', 'GR3s', 'C1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'N0+', 'RET-v']
zero ['e', 'h', 'R', 'EE', 'aS', 'eO', 'eta', 'tl']
dual denominator 73 eq {'DIM1': 25, 'DIM2': 6, 'n=s+v': 20, 'ell0': -15} subtract {'EE-2R': 5, 'dO-d': 15, 'q-g-d': 30, 'us+nu-d-q': 5, 'DS-u-us-ell0': 15, 'DS-u-d-q': 10, 'u+us+qY-DS': 10, 'R-aS': 5, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'Q19': 20, 'N0+': 5, 'RET-v': 5} nonneg {'e': 140, 'h': 55, 'aS': 5}
dual rhs 18 top3 [('q-g-d', '30/73', 30), ('Q19', '20/73', 20), ('dO-d', '15/73', 15)]
exact primal and dual OK
odd old strict rows= 6 85 x= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'pair-DeltaA', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'zeta>=0', 'EV20', 'N1', 'N0-DeltaA', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj']
zero ['v', 'g', 'e', 'h', 'nu', 'dT', 'ell0', 'qY', 'eta', 'tl', 'ell']
dual denominator 25 eq {} subtract {'L-n-5v': 2, 'Q25-proj': 1} nonneg {'v': 7, 'g': 5, 'e': 48, 'h': 17, 'nu': 8}
dual rhs 6 top3 [('L-n-5v', '2/25', 2), ('Q25-proj', '1/25', 1), ('s-t-B', '0', 0)]
exact primal and dual OK
odd old full15 rows= 6 97 x= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'pair-DeltaA', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'zeta>=0', 'EV20', 'N1', 'N0-DeltaA', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'p-tl', 'global-pair', 'FPall', 'FP6a-full', 'FP6b', 'FP7', 'Lverl-proj']
zero ['v', 'g', 'e', 'h', 'nu', 'dT', 'ell0', 'qY', 'eta', 'ell']
dual denominator 25 eq {} subtract {'L-n-5v': 2, 'Q23-proj': 1} nonneg {'v': 9, 'g': 5, 'e': 48, 'h': 17, 'nu': 4}
dual rhs 6 top3 [('L-n-5v', '2/25', 2), ('Q23-proj', '1/25', 1), ('s-t-B', '0', 0)]
exact primal and dual OK
odd N0+ full15 rows= 6 98 x= 18/71 r/m= 1722/355
primal {'x': '18/71', 'g': '24/355', 'd': '33/355', 'n': '216/355', 's': '216/355', 't': '36/355', 'B': '36/71', 'eps': '18/71', 'sig': '18/71', 'kap': '108/355', 'u': '114/355', 'dO': '33/355', 'q': '57/355', 'us': '18/71', 'DS': '204/355', 'L': '216/355', 'tl': '57/355', 'p': '57/355', 'aU': '33/355'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'Q19', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'sig-eps+nu', 'Q23-proj', 'Q25-proj', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'p-tl', 'global-pair', 'FPall', 'FP6a-full', 'FP6b', 'FP7', 'Lverl-proj', 'N0+']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'ell0', 'aS', 'qY', 'eO', 'eta', 'ell']
dual denominator 852 eq {'DIM1': 105, 'DIM2': 34, 'n=s+v': 50, 'ell0': -10, 'ell': -66, 'dT=0': -48} subtract {'EE-2R': 30, 'dO-d': 114, 'q-g-d': 360, 'DS-u-d-q': 180, 'qY-ell0': 10, 'L-n-5v': 10, 'eO-EE': 30, 'LPQ': 10, 'u+nu-budget': 104, 'Q21': 19, 'N0+': 60} nonneg {'v': 276, 'e': 1632, 'h': 598, 'aS': 120, 'ell': 66}
dual rhs 216 top3 [('q-g-d', '30/71', 360), ('DS-u-d-q', '15/71', 180), ('dO-d', '19/142', 114)]
exact primal and dual OK
two N0+ without A1* RET rows= 5 86 x= 18/73 r/m= 354/73
primal {'x': '18/73', 'v': '8/803', 'g': '52/803', 'd': '69/803', 'n': '44/73', 's': '476/803', 't': '140/803', 'B': '344/803', 'eps': '190/803', 'sig': '14/73', 'nu': '36/803', 'dT': '280/803', 'kap': '64/803', 'u': '206/803', 'dO': '69/803', 'q': '11/73', 'us': '14/73', 'ell0': '36/803', 'DS': '36/73', 'L': '524/803', 'qY': '36/803', 'p': '11/73', 'aU': '3/73', 'ell': '36/803'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'eO-EE', 'eta-eO', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'N0+', 'RET-v']
zero ['e', 'h', 'R', 'EE', 'aS', 'eO', 'eta', 'tl']
dual denominator 73 eq {'DIM1': 25, 'DIM2': 6, 'n=s+v': 20, 'ell0': -15} subtract {'EE-2R': 5, 'dO-d': 15, 'q-g-d': 30, 'us+nu-d-q': 5, 'DS-u-us-ell0': 5, 'DS-u-d-q': 10, 'R-aS': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'Q19': 20, 'N0+': 5, 'RET-v': 5} nonneg {'e': 140, 'h': 55, 'aS': 5}
dual rhs 18 top3 [('q-g-d', '30/73', 30), ('Q19', '20/73', 20), ('dO-d', '15/73', 15)]
exact primal and dual OK
two N0+ without A1* no RET rows= 5 85 x= 54/229 r/m= 1110/229
primal {'x': '54/229', 'g': '24/229', 'd': '15/229', 'n': '144/229', 's': '144/229', 't': '36/229', 'B': '108/229', 'eps': '54/229', 'sig': '54/229', 'dT': '72/229', 'kap': '36/229', 'u': '78/229', 'dO': '15/229', 'q': '39/229', 'us': '54/229', 'DS': '132/229', 'L': '144/229', 'p': '39/229', 'aU': '15/229'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'GR6s', 'GR3s', 'C1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'N0+']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'eta', 'tl', 'ell']
dual denominator 1832 eq {'DIM1': 680, 'DIM2': 144, 'ell0': -160, 'ell': -200} subtract {'EE-2R': 45, 'dO-d': 160, 'q-g-d': 720, 'us+nu-d-q': 160, 'DS-u-us-ell0': 160, 'DS-u-d-q': 200, 'GR6s': 15, 'GR3s': 130, 'N0+': 120} nonneg {'v': 680, 'e': 3520, 'h': 1400, 'R': 160, 'aS': 240, 'ell': 200}
dual rhs 432 top3 [('q-g-d', '90/229', 720), ('DS-u-d-q', '25/229', 200), ('dO-d', '20/229', 160)]
exact primal and dual OK
two N0+ A1* full15 all rows no RET rows= 5 89 x= 54/229 r/m= 1110/229
primal {'x': '54/229', 'g': '24/229', 'd': '15/229', 'n': '144/229', 's': '144/229', 't': '36/229', 'B': '108/229', 'eps': '54/229', 'sig': '54/229', 'dT': '72/229', 'kap': '36/229', 'u': '78/229', 'dO': '15/229', 'q': '39/229', 'us': '54/229', 'DS': '132/229', 'L': '144/229', 'tl': '39/229', 'p': '39/229', 'aU': '15/229'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'GR6s', 'GR3s', 'C1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'Q21', '2n-rhoJ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'N0+', 'A1*']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'eta', 'ell']
dual denominator 1832 eq {'DIM1': 225, 'DIM2': 66, 'n=s+v': 90, 'ell0': -30, 'ell': -230} subtract {'EE-2R': 90, 'dO-d': 130, 'q-g-d': 720, 'DS-u-us-ell0': 30, 'DS-u-d-q': 360, 'u+us+qY-DS': 30, 'L-n-5v': 30, 'eO-EE': 90, 'LPQ': 30, 'dT-2N': 30, 'C1': 13, 'u+nu-budget': 100, 'N0+': 120} nonneg {'v': 620, 'e': 3520, 'h': 1400, 'R': 70, 'aS': 240, 'ell': 230}
dual rhs 432 top3 [('q-g-d', '90/229', 720), ('DS-u-d-q', '45/229', 360), ('dO-d', '65/916', 130)]
exact primal and dual OK
two N0+ A1* full15 all rows RET rows= 5 90 x= 18/73 r/m= 354/73
primal {'x': '18/73', 'v': '4/219', 'g': '16/219', 'd': '17/219', 'n': '44/73', 's': '128/219', 't': '12/73', 'B': '92/219', 'eps': '50/219', 'sig': '14/73', 'nu': '8/219', 'dT': '80/219', 'kap': '20/219', 'u': '58/219', 'dO': '17/219', 'q': '11/73', 'us': '14/73', 'ell0': '8/219', 'DS': '36/73', 'L': '152/219', 'qY': '8/219', 'tl': '11/73', 'p': '25/219', 'aU': '17/219', 'ell': '8/219'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'eO-EE', 'eta-eO', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'GR6s', 'GR3s', 'C1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'N0+', 'RET-v']
zero ['e', 'h', 'R', 'EE', 'aS', 'eO', 'eta']
dual denominator 73 eq {'DIM1': 25, 'DIM2': 6, 'n=s+v': 20, 'ell0': -15} subtract {'EE-2R': 5, 'dO-d': 15, 'q-g-d': 30, 'us+nu-d-q': 5, 'DS-u-us-ell0': 5, 'DS-u-d-q': 10, 'R-aS': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'Q19': 20, 'N0+': 5, 'RET-v': 5} nonneg {'e': 140, 'h': 55, 'aS': 5}
dual rhs 18 top3 [('q-g-d', '30/73', 30), ('Q19', '20/73', 20), ('dO-d', '15/73', 15)]
exact primal and dual OK
two old strict rows= 5 84 x= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'Q19', 'R43-proj1', 'GR6s', 'GR3s', 'C1', 'u+nu-budget', 'eps-Lspace', 'DS-lower-nu', 'DS-upper', 'EV20', 'N1', 'P18-dual', 'Q21', '2n-rhoJ']
zero ['v', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'eta', 'tl', 'ell']
dual denominator 4880 eq {'DIM1': 615, 'DIM2': 86, 'n=s+v': -260, 'ell': -540} subtract {'s-t-B': 275, 'EE-2R': 165, 'q-g-d': 1260, 'us+nu-d-q': 180, 'DS-u-d-q': 540, 'N0': 180, 'dT-2N': 130, 'R43-proj1': 55, 'P18-dual': 16, 'Q21': 65} nonneg {'v': 1740, 'e': 9400, 'h': 3670, 'R': 250, 'aS': 360, 'ell': 540}
dual rhs 1080 top3 [('q-g-d', '63/244', 1260), ('DS-u-d-q', '27/244', 540), ('s-t-B', '55/976', 275)]
exact primal and dual OK
```

## Abschlusstabelle

**gerechnet (Programm)** — Alte Steigung bei odd aus dem Kontrolllauf ohne N0+, bei two ohne RET-v aus dem entsprechenden alten GA-System bzw. dem Kontrolllauf mit N0+ ohne A1*. Der Wert $354/73$ ist die Vergleichsbasis aus PZ und wurde hier mit RET-v erneut exakt reproduziert.

| System | Alte Steigung | Neue Steigung |
|---|---:|---:|
| odd, GA §1.1–1.4, + N0+ | 606/125 | **1722/355** |
| odd, zusätzlich A1 und (1)/(7a) samt t_lambda-Kappen | 606/125 | **1722/355** |
| odd, zusätzlich gesamte eindeutig übersetzbare unbedingte §1.5-Zeilen | 606/125 | **1722/355** |
| two, GA ohne RET-v, + N0+ | 591/122 | **1110/229** |
| two, GA ohne RET-v, + N0+ + A1* | 1110/229 (mit N0+) | **1110/229** |
| two, GA mit RET-v, + N0+ + A1* | 354/73 (mit N0+) | **354/73** |
