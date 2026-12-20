Außerhalb der Stufen, kein Status.

# Fester Fano-Rand: Die Normalzeilen-Lücke und der Stand ab 28 Innentermen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, kein Lean. Lesestand: [main, b1b36de](https://github.com/Justus42/matmul-rank-n2m/tree/b1b36de77deba5c95cedc782a730528954c78b4b).

| Gegenstand | Ergebnis | Belegart und Reichweite |
|---|---|---|
| \(N_j(A_H,u)=0\) aus exakter Außenspaltung und vollem Brent auf \(U^*\) | **Falsch.** In einem vollständigen binären 15-Term-Verfahren für \(\langle3,2,3\rangle\) überlappen und tilgen sich die Normalzeilen zweier Außengruppen. Eine Rang-eins-Scheibe der Gruppe liest sowohl Normalzeile als auch inneren Ausgang. | hergeleitet / gerechnet; betrifft den lokalen Schluss aus Rand-25 §3, nicht einen hypothetischen 64er für Breite 13 |
| δ<10 | ausgeschlossen; **höchstens 28 Innenterme** | übernommener Shitov-Schnitt und gerechnete Bilanz |
| δ=10 (28 innen) | nur \((g,t,e)=(10,5,0)\), \(U^*=U\); nicht ausgeschlossen | gerechnet; neue notwendige Gruppenbedingungen in §4 |
| δ=11 (27 innen) | nur \((g,t,e)=(11,4,0),(11,5,0)\), \(U^*=U\); nicht ausgeschlossen | gerechnet; exakt gespaltenes Außen-Teilmodell für \(t=4\), aber keine passende Ergänzung für dieses Modell |
| δ=12 (26 innen) | nur \((g,t,e)=(12,3,0),(12,4,0),(12,5,1),(12,6,1)\); nicht ausgeschlossen | gerechnet; Außen-Teilmodelle für \(t=3,4\), für beide ist die gezeigte Ergänzung mit 26 Produkten unmöglich |
| „höchstens 25“ und abhängige Schlüsse von Rand-25 §4 | nicht wiederhergestellt | offen; weder die dortige Normalzeilen-Zählung noch der Transfer auf Zweigruppenkopplungen wird hier benutzt |

**Kurzbefund.** Man kann das Normalzeilen-Problem nicht durch ein allgemeines Rangargument für die Gruppenscheiben lösen. Das scheitert selbst in einem vollständigen Verfahren, das die Shitov-Schranke im inneren Quotienten **exakt trifft**. Für Breite 13 bleiben daher die drei Randlängen offen. Die Teilmodelle unterstreichen, was ein nächster Ausschluss benutzen muss: nicht bloß die Außenspaltung und die Fehlerfreiheit auf \(U^*\), sondern zusätzlich die geringe Rangzahl des **ganzen** inneren Resttensors oder weitere Eingänge aus den ungesättigten Profilen.

## 1. Reparierte e-Schranke und exakte Resttabelle

**Übernommen (Quelle).** [Opus Punkt 6 / Anhang A](https://github.com/Justus42/matmul-rank-n2m/blob/b1b36de77deba5c95cedc782a730528954c78b4b/erkundung/moonshots/3213-fanokern/opus-gegenlesung-fanokette.md) und [Rand-25 §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/b1b36de77deba5c95cedc782a730528954c78b4b/erkundung/moonshots/3213-fanokern/chatgpt-3213-fester-rand-25.md): \(26+\delta\) Außenterme, \(r=38-\delta\) Innenterme. \(G\) ist der Spann der inneren Zeilen der Außenausgaben, \(g=\dim G\le\delta\). Sei \(U=\{u:H\otimes u\subset G\}\), \(t=\dim U\le\lfloor g/2\rfloor\). Der projizierte innere Tensor hat Rang mindestens
\[
  R_0=\left\lceil(91-3g-t)/2\right\rceil .
\]

**Übernommen (Quelle) / hergeleitet.** Setze \(e=r-R_0\). Die Dimension \(\rho\) des Spanns der auf \(F^2\otimes U\) eingeschränkten inneren rechten Faktoren erfüllt **\(\rho\le r-R_{\rm quot}\le e\)**. Wähle \(\rho\) Faktoren mit unabhängigen Einschränkungen und ein Komplement zu \(F^2\otimes U\) in ihrem gemeinsamen Kern. Restriktion auf dieses Komplement verändert den Quotiententensor nicht und löscht \(\rho\) Terme. Das ist Substitution, **keine** Aussage über Relationen der bereits eingeschränkten Produkte. Schneidet man die beiden Zeilenkomponenten von \(\rho\) erzeugenden Formen aus \(U\) aus, erhält man \(U^*\subseteq U\) mit \(\dim U^*\ge t-2e\). Auf \(F^2\otimes U^*\) leisten die Außenterme die ganze Multiplikation.

**Gerechnet.** Die vollständige Tabelle für δ=10,11,12 lautet:

| δ | Innen | g | t | e | \(\dim U^*\) mindestens |
|---:|---:|---:|---:|---:|---:|
| 10 | 28 | 10 | 5 | 0 | 5 |
| 11 | 27 | 11 | 4 | 0 | 4 |
| 11 | 27 | 11 | 5 | 0 | 5 |
| 12 | 26 | 12 | 3 | 0 | 3 |
| 12 | 26 | 12 | 4 | 0 | 4 |
| 12 | 26 | 12 | 5 | 1 | 3 |
| 12 | 26 | 12 | 6 | 1 | 4 |

In allen sieben Zeilen ist \(g=\delta\). Der Fall \(g<\delta\) ist für diese δ also schon numerisch leer. Bei \(e=0\) verschwinden alle inneren \(\beta_t\) auf beiden Kopien von \(U\); bei \(e=1\) haben ihre Einschränkungen **gemeinsam Rang höchstens eins**, was stärker ist als allein die Existenz eines \(U^*\). Für δ<10 ist die Bilanz leer.

## 2. Vollständiges Gegenmodell zum lokalen Rangargument

**Hergeleitet / gerechnet.** Verwende drei Spalten \(x_1,x_2,x_3\) und \(u=x_1+x_2+x_3\). Die Rohaufspaltung ist \(R_i=F x_i\) und \(Y_j=\bigoplus_{i\ne j}R_i\). Die drei binären Richtungen sind \(\xi_1=(1,0),\xi_2=(0,1),\xi_3=(1,1)\). Die Außenzahlen je Gruppe sind 3, 3, 2. Der Normalzeilenschnitt hat Rang sechs und die rechten Räume spalten exakt. Die inneren Ausgabeprojektionen der Außengruppen sind \(F(e_1\otimes u),F(e_2\otimes u),0\), also \(g=\delta=2\), \(G=H\otimes U\), \(t=1\). Die sieben inneren Terme werden im Anhang aus ihrem angegebenen Produktraum durch lineare Algebra gewonnen; sie verschwinden auf \(F^2\otimes U\). Für Breite drei gibt die analoge Shitov-Rechnung \(2r\ge7\cdot3-3\cdot2-1=14\), also trifft das Verfahren auch dort den Quotientenrand mit \(r=7\) und \(U^*=U\).

Der entscheidende Zeuge ist \(A_H\) mit erster Zeile \((1,1)\), zweiter Zeile null, und \(B=\xi_2\otimes u\). Gruppe 1 liefert \(e_1\otimes u\) **plus die Normalzeile \(x_2\)**. Die anderen Gruppen liefern zusammen \(x_2\) als Normalzeile und keinen inneren Beitrag. Erst in der **Summe** verschwindet die Normalzeile. Die drei Gruppenausgaben der Gruppe 1 sind
\[
  e_1\otimes u+x_2^N,\qquad
  e_1\otimes u+x_3^N,\qquad
  e_1\otimes u.
\]
Das zum dritten Produkt duale Funktional nimmt sowohl auf \(e_1\otimes u\) als auch auf \(x_2^N\) den Wert eins an. Seine Scheibe ist genau ein Rang-eins-Produkt und sie ist auf dem Schnitt mit \(A_N=0,\ B\in F^2\otimes U\) nicht null: Nimm etwa \(B=\xi_2\otimes u\) und die erste linke Zeile \((0,1)\). Das widerlegt auch die gemischte Variante „jede Rang-eins-Scheibe hat auf diesem Schnitt keinen inneren Beitrag“. Der Anhang vergleicht alle Koeffizienten des vollständigen kleinen Verfahrens.

**Geltungsgrenze.** Das Beispiel widerlegt keinen spezialisierten Ausschluss bei \(m=13,\delta\le12\). Es widerlegt die **allgemeine lokale Schlussregel** in §3, und zwar nicht nur mit willkürlich gewählten Normalmatrizen, sondern bei echten binären Rang-eins-Termen, unabhängigen Gruppenausgaben und einer gültigen inneren Ergänzung.

## 3. Außen-Teilmodelle bei Breite 13 und die fehlende Ergänzung

**Gerechnet.** Der Anhang baut aus einem zweiten Dreispaltenmodell und zusätzlichen Normalspalten drei Teilmodelle mit \((\delta,g,t)=(11,11,4),(12,12,3),(12,12,4)\). In ihnen sind:
* die rechten Gruppenträger direkt, die Ausgaben innerhalb jeder Gruppe linear unabhängig und die inneren Ausgabeträger der Gruppen direkt;
* sämtliche Außenprodukte unabhängig, \(U\) genau der Raum der ganzen durch \(G\) erfassten Spalten und \(g=\delta\);
* die Brent-Gleichungen auf dem **vollen Normalzeilenschnitt**, sowie für **alle** linken Eingaben auf \(F^2\otimes U\), exakt erfüllt.

Das sind keine 64er und auch keine globalen Zeugen für einen offenen Zweig. Sie zeigen, dass diese Außenbedingungen bei den angegebenen Breiten nicht leer sind, selbst mit \(U^*=U\) und auch wenn man die gewöhnliche Ausgabeflachung des inneren Resttensors testet.

**Hergeleitet / gerechnet.** Der Resttensor nach Subtraktion der Außenprodukte hat in allen drei Teilmodellen Ausgabeflachungsrang 26. Dennoch lässt sich keines davon mit dem verlangten inneren Budget ergänzen. Dazu betrachte man seinen Raum \(S_{\rm in}\) der links-rechts Ausgabescheiben auf einem rechten Komplement zu \(F^2\otimes U\). In den 38er-Außenmodellen gibt es nur 26 Plätze; dann müsste der 26-dimensionale Raum selbst von Rang-eins-Produkten aufgespannt sein. Die in ihm liegenden Rang-eins-Produkte spannen aber nur Dimension 8 bzw. 14. Im 37er-Außenmodell gibt es 27 Plätze; dann kommt höchstens **eine** Nichtnullnebenklasse modulo \(S_{\rm in}\) hinzu. Für jede feste binäre Linksform tragen die Produkte in derselben Nebenklasse höchstens eine Dimension zum bestehenden Rang-eins-Spann von \(S_{\rm in}\) bei: Differenzen zweier solcher Produkte haben dieselbe Linksform und liegen wieder in \(S_{\rm in}\). Von Dimension 14 aus wären schon zum Erreichen von 26 mindestens zwölf verschiedene Linksrichtungen in dieser einen Nichtnullnebenklasse nötig. Die linearen Nebenklassenbilder der 15 Linksrichtungen haben aber **keinen** gemeinsamen Nichtnullpunkt für irgendeine Zwölferauswahl. Der Prüfer testet den Schnitt über lineare Annullatoren, nicht durch eine heuristische Suche.

**Offen.** Damit fallen die drei angegebenen **Modelle**, nicht die Zeilen der Tabelle in §1. Für 28/36 und für 27/37 mit \(t=5\) liefere ich kein entsprechendes Außen-Teilmodell. Für \(t=5,6\) bei 26/38 ist insbesondere der vollständige Rang-eins-Restriktionsfilter \(\rho\le1\) nicht durch einen Test ersetzt, der nur \(U^*\) anschaut.

## 4. Neue gesicherte Einschränkung für alle exakt gespaltenen Fälle

**Hergeleitet.** Schreibe \(s=\dim U^*\), \(K_i=U^*\cap\ker p_i\), \(k_i=\dim K_i\), \(d_i=\dim Y_i=13-\dim R_i\). Dann gilt
\[
    H\otimes K_i\subseteq G_i,\qquad
    \sum_i k_i\le s,\qquad d_i\ge3k_i .
\]
Hier ist die letzte Schranke eine **Normalzeilenrechnung**, keine Weglassung der Normalzeile.

Für \(u\in K_i\) und die beiden anderen Gruppen \(j,k\): Addiere die beiden rechten Eingaben \(\xi_j\otimes u\) und \(\xi_k\otimes u\). In den Gruppen \(j,k\) kommen bei beiden Eingaben genau dieselben Gruppenanteile an, also löschen sie sich. Gruppe \(i\) erhält \(\xi_i\otimes u\) in ihrem rechten Träger. Da Brent auf \(U^*\) voll gilt, rechnet diese Gruppe auf \(K_i\) daher allein \(A\xi_i\otimes u\), **mit** der richtigen Normalzeile. Das gibt \(H\otimes K_i\subseteq G_i\). Die \(G_i\) sind direkt, also auch die \(K_i\).

Sei \(J_i\) die Menge der Gruppenterme, deren rechte Auswertung auf \(K_i\) in ihrem Gruppenträger nicht identisch null ist. Gruppenausgaben sind unabhängig. Für \(A\xi_i=0\) folgt aus der vorigen Identität \(\alpha_t(A)=0\) für jedes \(t\in J_i\). Die reinen Ausgaben \(H\otimes K_i\) sowie die Normalzeilen \(K_i\) haben in der Ausgabebasis der Gruppe nur Koordinaten auf \(J_i\), denn beide werden in der vorigen Identität erreicht. Wähle nun \(A_N=0,\ A_H\xi_i=0,\ A_H\xi_j=v\). Die Gruppenausgabe zum Anteil \(p_j(u)\) hat inneren Teil \(v\otimes u\); ihre Koordinaten auf \(J_i\) sind null. Subtrahiert man den reinen inneren Teil (der im Gruppenausgaberaum liegt), bleibt eine reine Normalzeilenausgabe, also ein Vektor in \(Y_i\). Ihre Koordinaten auf \(J_i\) kompensieren genau die von \(v\otimes u\). Folglich enthält die Projektion des Normalraums \(Y_i\) auf \(J_i\) nicht nur die \(k_i\) voneinander unabhängigen Normalrichtungen aus \(K_i\), sondern auch die davon unabhängigen \(2k_i\) inneren Richtungen. Damit \(d_i\ge3k_i\).

**Folge.** Bei \(s=5\) braucht mindestens zwei der fünf Dimensionen nach Vielfachheiten einen nichttrivialen Projektionskern: \(\sum_i k_i\ge 3s-13=2\). Keine \(R_i\) kann null sein: Sonst wäre \(k_i=5\), jedoch \(d_i\le13<15\). Diese Filter gelten für 28/36 und für den 27/37-Unterfall \(t=5\). Sie leeren diese Zeilen nicht.

## 5. Präziser nächster Test und Abbruch

**Offen.** Die Gruppenscheibenreparatur in ihrer ursprünglichen Form ist durch das kleine Gegenmodell nicht zu retten. Ein spezialisierter Ausschluss muss zeigen, dass für die gesicherte 28er-Tabelle kein Außenmodell mit einem **ergänzbaren** Resttensor vorkommt. Besonders konkret sind δ=10 und δ=11 mit \(t=5\): \(G,\ U\), die drei \(R_i\), die Kerne \(K_i\) und \(\rho=0\) liefern einen exakten Resttensor auf einem Spaltenkomplement, dessen Binärrang 28 bzw. 27 nicht überschreiten darf. Bei δ=12 mit \(e=1\) ist zusätzlich die Rang-eins-Schranke der gemeinsamen rechten Restrestriktion auf \(F^2\otimes U\) beizubehalten. Die abhängig von §3 gezogenen Schlüsse von Rand-25 §4 bleiben außerhalb dieser Neufassung; aus dem separaten Rang-eins-Hilfsargument ohne Normalüberlappung folgt hier kein Ausschluss.

**Hergeleitet.** Für eine spätere endliche Suche sind die Normalzeilen bei festen rechten Gruppen und \(G_j\)-Ausgaben linear behandelbar. Schreibe \(B_j:Y_j\to F^{d_j+g_j}\) für den rechten Gruppenblock und \(C_j^H\) für die innere Ausgabe. Es gilt \(\ker C_j^H=\operatorname{im}B_j\). Wähle einen Linksinversen \(L_j\) von \(B_j\). Dann ist jeder zulässige Normalblock von Form \(C_j^N=\iota_jL_j+M_jC_j^H\), wobei \(\iota_j:Y_j\hookrightarrow Y\). Auf den Gruppenanteilen von \(\xi_i\otimes U^*\) ist \(C_j^H D_j(A_H)B_j\) bereits durch die innere Brent-Ausgabe vorgegeben. Infolgedessen sind die Gleichungen zur Normaltilgung dort linear in den verbleibenden linken Koeffizienten **und** in \(M_j\): Im formal gemischten Term steht der bereits festgelegte innere Wert. Ein vollständiger Ausschluss aus diesem System und dem anschließenden Rest-Rangtest ist hier nicht erfolgt.

## Anhang: ausgeführter Python-Prüfer

Die Einzeldatei prüft dieselben Rechnungen. Bitmasken repräsentieren binäre Koeffizienten, mit jeweils drei, bzw. dreizehn, aufeinanderfolgenden Bits je Daten- oder Ausgabezeile. Die Rest-Rangtests schließen eine Ergänzung der drei konkreten \(m=13\)-Modelle mit ihrem jeweiligen Restbudget aus.

```python
from itertools import product
from dataclasses import dataclass

def parity(x): return x.bit_count() & 1
def dot(x,y): return parity(x&y)

def rk(vectors):
    basis={}
    for x in vectors:
        while x:
            k=x.bit_length()-1
            if k not in basis:
                basis[k]=x
                break
            x^=basis[k]
    return len(basis)

@dataclass(frozen=True)
class Term:
    j: int
    left: int        # six left coefficients, successive row pairs
    right: int       # two rows, m bits per row
    out: int         # three output rows, m bits per row

def beta(j,b,m):
    xi=j+1
    return (b if xi&1 else 0) | (b<<m if xi&2 else 0)

def right(j,b,R,m):
    ans=0
    for i in range(3):
        part=b&R[i]
        if part:
            assert j!=i
            k=3-i-j
            lam=next(v for v in (1,2,3) if dot(v,j+1) and not dot(v,k+1))
            ans|=beta(lam-1,part,m)
    return ans

def brent(A,B,m):
    mask=(1<<m)-1
    b0,b1=B&mask,B>>m
    out=0
    for i in range(3):
        q=(b0 if (A>>(2*i))&1 else 0)^(b1 if (A>>(2*i+1))&1 else 0)
        out|=q<<(i*m)
    return out

def evaluate(L,A,B,group=None):
    out=0
    for t in L:
        if (group is None or group==t.j) and dot(t.left,A) and dot(t.right,B):
            out^=t.out
    return out

def group_product(t,m):
    return sum(t.right<<(i*2*m) for i in range(6) if (t.left>>i)&1)

# Local table: (group, H mask of left form, right column-word, H output family, normal word).
# H family -1 = no H output. The other values label output rows 0 and 1.
TABLE=[
    (0,1,2,0,2),(0,0,4,0,4),(0,3,6,0,0),
    (1,8,1,1,2),(1,0,4,1,7),(1,12,5,1,3),
    (2,9,3,-1,2),(2,12,1,-1,3),
]

def gadget(m,off):
    L=[]
    for j,l,b,h,n in TABLE:
        H=0 if h<0 else 7<<(off+h*m)
        L.append(Term(j,l|((j+1)<<4),right(j,b<<off,[1<<(off+i) for i in range(3)],m),H|(n<<(off+2*m))))
    return L

def construct(m,k,extra):
    # k separate copies. Unused columns all assigned to R_2.
    # extras: all extra H directions lie in outer row 0 only.
    L=[];R=[0]*3
    for s in range(k):
        L+=gadget(m,3*s)
        for j in range(3):R[j]|=1<<(3*s+j)
    off=3*k
    if extra: assert off<m
    for col in range(off,m):
        R[2]|=1<<col
        for j in (0,1):
            # One selected normal slot gets extra independent H products.
            e0=(1<<col)<<(2*m)
            X=[1<<i for i in extra[4*j:4*j+4]] if col==off else []
            L.append(Term(j,(j+1)<<4,right(j,1<<col,R,m),e0^sum(X)))
            for l,x in enumerate(X):
                L.append(Term(j,((j+1)<<4)|(1<<l),right(j,1<<col,R,m),x))
    return L,R,[7<<(3*s) for s in range(k)]

def verify(m,k,extra,expected):
    L,R,U=construct(m,k,extra)
    M=(1<<m)-1
    g=rk(t.out&((1<<(2*m))-1) for t in L)
    # Construct G already equals H tensor U + the extra row-0 directions.
    GU=U+[1<<i for i in extra]
    assert rk(GU)==len(GU)
    assert g==2*k+len(extra)
    t=k
    assert (len(L),g,t)==expected
    assert g==len(L)-2*m
    assert rk([z.right for z in L])==2*m
    assert rk([group_product(z,m) for z in L])==len(L)
    assert sum(rk(z.out&((1<<(2*m))-1) for z in L if z.j==j) for j in range(3))==g
    for j in range(3):
        J=[x for x in L if x.j==j]
        assert rk(z.out for z in J)==len(J)
        assert rk(z.right for z in J)==m-R[j].bit_count()
        for z in J:
            assert z.left>>4==j+1
            # R_j contributes no right coefficient in group j.
            assert z.right & (R[j]|(R[j]<<m))==0
    for l in range(6):
        A=1<<l
        if l>=4:
            for b in range(2*m):
                B=1<<b
                assert evaluate(L,A,B)==brent(A,B,m)
        for u in U:
            for B in (u,u<<m):
                assert evaluate(L,A,B)==brent(A,B,m)
    return L,R,U

def constructZ(m,k,extra):
    L=[];R=[0]*3
    bb=[[1,2,3,6,7],[2,6],[1]]
    top=[(25,30),(),()];AA=[[21,20,29,4],[0,0,0,2],[1,1,1,1]]
    NN=[[0,3,5,0,4],[6,4],[1]]
    for s in range(k):
        sh=3*s; Rloc=[0,1<<sh,6<<sh]
        R=[x|y for x,y in zip(R,Rloc)]
        for j in range(3):
          for t,b in enumerate(bb[j]):
            a=sum(1<<l for l in range(4) if AA[j][l]>>t&1)|((j+1)<<4)
            C=sum((3<<sh)<<(slot*m) for slot,v in enumerate(top[j]) if v>>t&1)|NN[j][t]<<(sh+2*m)
            L.append(Term(j,a,right(j,b<<sh,Rloc,m),C))
    off=3*k
    if extra: assert off<m
    for col in range(off,m):
        R[2]|=1<<col
        for j in (0,1):
            e0=(1<<col)<<(2*m)
            X=[1<<i for i in extra[4*j:4*j+4]] if col==off else []
            L.append(Term(j,(j+1)<<4,right(j,1<<col,R,m),e0^sum(X)))
            for l,x in enumerate(X): L.append(Term(j,((j+1)<<4)|(1<<l),right(j,1<<col,R,m),x))
    return L,R,[3<<(3*s) for s in range(k)]


def output_rank(m,L):
    return rk(brent(1<<l,1<<b,m)^evaluate(L,1<<l,1<<b)
              for l in range(4) for b in range(2*m))

def full_three():
    m=3; O,R,U=construct(m,1,[])
    verify(m,1,[],(8,2,1))
    # (left mask, right mask) in H and Y/<111>, using complement e0,e1.
    pairs=[(2,10),(3,2),(4,5),(5,3),(6,6),(10,12),(12,4)]
    products=[sum(b<<(4*i) for i in range(4) if (a>>i)&1) for a,b in pairs]
    combo={0:0}
    for i,w in enumerate(products):
        combo.update({v^w:c^(1<<i) for v,c in list(combo.items())})
    assert len(combo)==128
    Q=[]
    for z in range(9):
        word=0
        for i,k in product(range(4),range(4)):
            b=1<<((k//2)*3+(k%2))
            v=brent(1<<i,b,3)^evaluate(O,1<<i,b)
            word|=((v>>z)&1)<<(4*i+k)
        Q.append(combo[word])
    I=[]
    for j,(a,b) in enumerate(pairs):
        beta3=0
        for row in range(2):
            lo=(b>>(2*row))&3
            extension=lo | (parity(lo)<<2)
            beta3|=extension<<(3*row)
        out=sum(((q>>j)&1)<<z for z,q in enumerate(Q))
        I.append(Term(-1,a,beta3,out))
    assert len(I+O)==15
    for i,k in product(range(6),repeat=2):
        assert evaluate(I+O,1<<i,1<<k)==brent(1<<i,1<<k,3)
    assert rk([group_product(z,m) for z in O+I])==15
    # j=0, i=1 in zero-based notation; the normal contributions cancel globally.
    assert evaluate(O,3,beta(1,7,3),group=0)==7|(2<<6)
    assert (evaluate(O,3,beta(1,7,3),group=1)^evaluate(O,3,beta(1,7,3),group=2))==2<<6
    # The third product of group 0 is a rank-one slice with nonzero H-part.
    C0=[z.out for z in O if z.j==0]
    assert len(C0)==3 and rk(C0)==3
    coords={0:0}
    for i,v in enumerate(C0):
        coords.update({w^v:c^(1<<i) for w,c in list(coords.items())})
    assert coords[7]&4 and coords[2<<6]&4
    assert dot(O[2].right,beta(1,7,3)) and dot(O[2].left,2)
    print("m=3 full rank-15 decomposition; mixed normal contributions cancel.")

def arithmetic():
    for delta in (10,11,12):
        keep=[]
        for g in range(delta+1):
            for t in range(g//2+1):
                r=38-delta
                R=(92-3*g-t)//2
                if R<=r: keep.append((g,t,r-R,t-2*(r-R)))
        print("delta",delta,"(g,t,e,s_min)",keep)
    full_three()
    for k,extra,expected in [(4,[1,2,4],(37,11,4)),
                              (3,[1,2,4,5,7,8],(38,12,3)),
                              (4,[1,2,4,5],(38,12,4))]:
        original=globals()["construct"]
        globals()["construct"]=constructZ
        L,R,U=verify(13,k,extra,expected)
        globals()["construct"]=original
        print("m=13 partial",expected,"residual output rank",output_rank(13,L))


def lin_kernel(vs):
    base={}
    ker=[]
    for i,x in enumerate(vs):
        v=x;w=1<<i
        while v:
            k=v.bit_length()-1
            if k not in base:base[k]=(v,w);break
            y,z=base[k];v^=y;w^=z
        if not v:ker.append(w)
    return ker
from itertools import combinations

def row_span(m,k,extra,r):
    L,R,U=constructZ(m,k,extra)
    M=[]
    W=[]
    for b in range(m):
        v=1<<b
        if rk(U+W+[v])>len(U+W):W.append(v)
    e=2*len(W)
    for o in range(3*m):
        x=0
        for a,b in product(range(4),range(e)):
            B=W[b%len(W)]<<(m*(b//len(W)))
            c=brent(1<<a,B,m)^evaluate(L,1<<a,B)
            x|=((c>>o)&1)<<(e*a+b)
        M.append(x)
    S={}
    for v in M:
        while v:
            i=v.bit_length()-1
            if i not in S: S[i]=v;break
            v^=S[i]
    def rem(v):
        for i,x in sorted(S.items(),reverse=True):
            if (v>>i)&1:v^=x
        return v
    rankone=lambda a,b: sum(b<<(i*e) for i in range(4) if (a>>i)&1)
    groups=[[rankone(a,b) for b in lin_kernel([rem(rankone(a,1<<i)) for i in range(e)])] for a in range(1,16)]
    inside=rk(v for grp in groups for v in grp)
    print("S",len(S),"rank1 span in S",inside)
    if r==len(S):
        assert inside<r
    else:
        assert r==len(S)+1
        # A nonzero coset adds at most one independent vector per left direction.
        # If S has dimension 26 and its internal rank-one span has rank 14,
        # at least 12 left directions are needed even to reach S's dimension.
        active=len(S)-inside
        free=[j for j in range(e*4) if j not in S]
        masks=[]
        for a in range(1,16):
            vals=[rem(rankone(a,1<<i)) for i in range(e)]
            par=[sum(((v>>j)&1)<<i for i,v in enumerate(vals)) for j in free]
            masks.append(lin_kernel(par))
        assert all(rk(v for i in inds for v in masks[i])==len(free)
                   for inds in combinations(range(15),active))
        print("no nonzero coset shared by",active,"left directions")

if __name__=="__main__":
    arithmetic()
    row_span(13,4,[1,2,4],27)
    row_span(13,3,[1,2,4,5,7,8],26)
    row_span(13,4,[1,2,4,5],26)
```
