Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: der nichtbinäre Teil von Lemma B

20. Dezember 2026 · OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Fall | Ergebnis | Belegart |
|---|---|---|
| Eingänge zu Lemma B | Die Rang-eins-Faktorisierung und die Aussagen über \(K_{uw}\) folgen aus E1–E4. Die rohen Signaturen lassen sich direkt aus Brent gewinnen. | übernommen / hergeleitet |
| \(e=1,r=2\), in Nr. 3, 4 und 6 | Genau fünf binäre Stiftbahnen. Zwei davon, \((1,10)\) und \((10,19)\) in der unten erklärten Kodierung, fallen **in allen drei Resten**. Drei Bahnen bleiben. | hergeleitet / nachgerechnet |
| \(e=0,r=2\) oder \(3\), in Nr. 3, 4 und 6 | Der universelle Relationstest liefert für keine der sieben Zweiebenen und nicht für den vollen Quadrikraum einen Ausschluss. Mindestens vier inaktive Stellen, ohne eine bei \(d\) isolierte Rechtsform mindestens fünf. | hergeleitet / nachgerechnet |
| Quadratische Annullatoren bei \(e=0\) | Genau die drei ausgezeichneten binären Richtungen der rohen U-Ebene werden durch ein Produkt zweier Geraden **durch \(d\)** annulliert. Nach Körpererweiterung gilt die Aussage nicht für jedes Element von \(U\). | hergeleitet |

Lesestand bbcc7c07a8973a2e3516e3e3f2cbbcd231df9d44. [Opus §§1 und 3](https://github.com/Justus42/matmul-rank-n2m/blob/bbcc7c07a8973a2e3516e3e3f2cbbcd231df9d44/erkundung/a10-a12/opus-moonshot-c12.md), [Helium §§4–5](https://github.com/Justus42/matmul-rank-n2m/blob/bbcc7c07a8973a2e3516e3e3f2cbbcd231df9d44/erkundung/a10-a12/antigravity-c12-reste.md), [Dots C₁₂ §§2–5](https://github.com/Justus42/matmul-rank-n2m/blob/bbcc7c07a8973a2e3516e3e3f2cbbcd231df9d44/erkundung/a10-a12/chatgpt-c12-f2-e11-hebel.md), [Astras Rückzug §1](https://github.com/Justus42/matmul-rank-n2m/blob/bbcc7c07a8973a2e3516e3e3f2cbbcd231df9d44/erkundung/a10-a12/codex-astra-e11-u2-luecke.md), [Opus' Pfadraumrechnung §1.4](https://github.com/Justus42/matmul-rank-n2m/blob/bbcc7c07a8973a2e3516e3e3f2cbbcd231df9d44/erkundung/a10-a12/opus-c12-resttest.md). Keine Repo-Änderung.

## 1. Was von Lemma B benutzt wird

**Übernommen.** E1–E4 des Moonshots, die fehlenden linearen Annullatoren von \(U\) in Nr. 3, 4 und 6 sowie K35a. Insbesondere \(W\) ist der binäre rechte Zeilenraum der Dimension zwölf, \(\mathcal D\) ein fester binärer Fünferraum von Abbildungen \(W\to\mathbb F_2^3\), \(\dim H=4\), \(u=2\). Die Rohspalten eines Terms sind \(a,b\) links und \(p,q\) rechts, mit \(p\) zur ersten und \(q\) zur zweiten linken Spalte passend. Im freien inneren Argument \(v=(s,t)\) schreibe \(A(v)=sa+tb,\ Q(v)=sq+tp\). Der Rohfehler ist \(G_T(v)=A(v)\times T(Q(v))\). Der bewegte Körper enthält das generische \(\zeta\); für \(v=(1,\zeta)\) ist die Nullraumgleichung der Fehleroperatoren genau \(H\), zurückgezogen bis auf invertierbare Außenwechsel und Stellenskalierungen. Auf \(\Omega\) haben \(a,b\) Rang zwei; auf \(Y\) liegen \(a,b,T(p),T(q)\) für jedes \(T\in\mathcal D\) auf der Punktlinie oder sind null. K35a besagt insbesondere: Ein nichtverschwindendes \(h\in H\subseteq J\) kann nicht durch eine nichtnullige Linearform in der bewegten linken Richtung annulliert werden.

**Hergeleitet.** Die gemeinsam ausgewerteten Fehlerspalten haben Rang eins. Ihre \(2\times2\)-Minoren sind binäre Polynome und verschwinden bei \((1,\zeta)\), also identisch. Im faktoriellen Ring \(\mathbb F_2[s,t]\) teilen alle Spalten denselben primitiven homogenen Vektor \(V_0\): Ist \(V_0\) primitiv und \(fV_0\) polynomial für einen Bruch \(f\), teilt jeder Nenner von \(f\) alle Einträge von \(V_0\), ist also eine Einheit. Die Faktoren \(c(T)\) sind binär-linear in \(T\). \(V_0(1,\zeta)\ne0\), und \(H=\ker(c_F(\,\cdot\,)(1,\zeta))\). Die beiden bewegten Fehler \(u(h),w(h)\) sind bei \(h\in H\) die **verbleibenden** Koeffizienten desselben Rohpolynoms nach invertierbarem innerem Wechsel und Rückskalierung. Ihr gemeinsamer Kern ist deshalb die Skalarerweiterung von \(K=\ker c\). Damit trägt der Teil von Lemma B, den der Test verwendet. Die geometrischen Eingänge E1–E4 werden hier nicht erneut hergeleitet.

**Hergeleitet.** Definiere \(U_{\rm roh}=\ker\Gamma_{\rm roh}\cap\mathbb F_2^\Omega\), mit der rohen Ausgabematrix. Dieser Raum hat Dimension zwei: \(\Gamma_{\rm roh}\) ist binär, und die nötige bewegte Skalierung ändert die Kerndimension auf \(\Omega\) nicht. Die drei Koeffizienten von \(G_T\) liegen komponentenweise in \(U_{\rm roh}\). Für \(s^2,t^2\) kreuzt man unpassende innere Koordinaten, die Brent zu null schickt. Im \(st\)-Koeffizienten werden zwei **gleiche** passende Zielbeiträge addiert, also null. Auf \(Y\) verschwinden alle diese Koeffizienten. Weil mindestens ein \(c(T)\ne0\) ist, gilt dies auch für jeden Vektor-Koeffizienten von \(V_0\): erst modulo \(U_{\rm roh}\) gehen, dann im Polynomring den nichtnullen Skalarfaktor kürzen.

Wählt man eine binäre Basis von \(U_{\rm roh}\), hat jede Stelle eine Signatur \(\sigma_t\in\mathbb F_2^2\), und \(V_{0,t}(v)=\sigma_{t,1}F_1(v)+\sigma_{t,2}F_2(v)\) für zwei feste Vektorformen. Sie sind über \(\mathbb F_2(s/t)\) unabhängig. Sonst hätte ein nichtnulliger generischer bewegter Fehler Komponentenrang eins und \(a_{\rm bew}\cdot (a_{\rm bew}\times j)=0\) würde einen Nichtnullvektor in \(U\) durch eine nichtnullige Linearform annullieren. Insbesondere ist bei \(\sigma_t=0\) der Rohfehler null. Im Test sind die zulässigen Rahmen pro Signatur eine Obermenge. Es muss nicht jede Signatur oder jeder zulässige Rahmen im Verfahren auftreten.

## 2. Ansatz e = 1: Aus den vier Rahmen wird ein Relationstest

### Rohform und binärer Relationsraum

**Hergeleitet.** Wähle eine binäre Basis \(K_1,K_2,K_3,T_s,T_t\) von \(\mathcal D\) mit \(c(T_s)=s,c(T_t)=t\). Für jede Stelle in \(\Omega\) existiert genau ein \(d_t\in\mathbb F_2^3\) mit \(V_{0,t}(v)=A(v)\times d_t\). Denn für unabhängige \(a,b\) hat der Raum linearer Vektorsyzygien zu \(sa+tb\) Dimension drei: In \(A(v)\cdot(sf+tg)=0\) sind die drei Bedingungen \(a\cdot f=b\cdot g=a\cdot g+b\cdot f=0\) unabhängig. Der injektive Kreuzproduktansatz füllt ihn aus. Damit gilt für jedes binäre \(T\in\mathcal D\)
\[
      T(Q(v))=\eta_t(T)\,A(v)+c(T)(v)d_t,                    \tag{1}
\]
wobei \(\eta_t(T)\) binär und linear in \(T\) ist. Dass ein linearer Vektor parallel zu \(A(v)\) nur ein *konstantes* Vielfaches ist, folgt aus der Primitivität von \(A(v)\) bei Rang zwei. Bei Nullsignatur ist \(d_t=0\). Bei vorgegebener Nichtnullsignatur mit \(V_\sigma=sf+tg\) sind genau die Tripel \((a,b,d)\) mit \(a\times d=f,\ b\times d=g\) möglich. Nachgerechnet sind es vier bei \(\operatorname{rk}(f,g)=2\) und sechs bei Rang eins (inverse Zählrichtung zu Opus' vier primitiven Formen pro Rahmen).

**Hergeleitet.** Sei \(\mathcal R\) der binäre Raum der **tatsächlichen** Koordinatenrelationen
\[
 R=(R_1,R_2,R_3)\in\mathcal D^3,\qquad
 \sum_i (R_i)_i=0\quad\text{als Linearform auf }W.
\]
Er hat Dimension mindestens \(15-12=3\). Notiere die Projektion eines \(R\) als \((L_s,L_t)\in(\mathbb F_2^3)^2\) mit \(c(R_i)=s(L_s)_i+t(L_t)_i\).

Für eine beliebige binäre Außenform \(X\) betrachte den rohen Stellenvektor
\[
 f_X(t)=\sum_i b_{t,i}\,X(R_i(Q(1,\zeta))).
\]
Auf \(Y\) ist er wegen Punktkollinearität und der Rechtsrelation null. Brent schickt ihn auf den Vektor mit den drei Ausgangszeilen \(X\circ R_i\): \(b\) und \(Q(1,\zeta)\) sind die passende zweite Spalte und rechte Zeile nach dem inneren Wechsel. Das gilt auch, wenn \(X\) an einzelnen Y-Punkten verschwindet; eine Zeilennormierung mit \(X\) ist **nicht** nötig. Folglich:
\[
 f_X\in U_{\rm roh}\otimes F \quad\Longrightarrow\quad
 X\circ R_i=0\quad\text{für alle }i.                         \tag{2}
\]
Die Projektion \(R\mapsto(L_s,L_t)\) ist injektiv. Für Projektionsnull gilt (1) ohne Defekt; Auswertung der Rechtsrelation an \(p\) liefert \(b\cdot\eta_t(R)=0\), deshalb ist \(f_X=0\) für jedes \(X\). Aus (2) folgt \(R=0\).

**Hergeleitet.** Für ein allgemeines \(R\) ergibt die Gesamtrelation an \(p\) \(b\cdot\eta_t(R)=L_t\cdot d_t\). Damit ist (2) zugänglich über die lokale Formel
\[
 f_X(t)=(L_t\cdot d_t)(X\cdot(a+\zeta b))
          +(X\cdot d_t)((L_s+\zeta L_t)\cdot b).             \tag{3}
\]
Sie ist auf Nullsignatur automatisch null. Ist sie als **Polynom in \(\zeta\)** auf allen zulässigen Rahmen jeder Nichtnullsignatur konstant, und addieren sich die drei Konstanten zu null, dann ist sie ein lineares Funktional der Signatur. Das ist hinreichend für (2), selbst wenn das Verfahren nur einen Teil der zugelassenen Rahmen benutzt.

Für \(X\ne0\) hat \(\mathcal D_X=\{T:X\circ T=0\}\) höchstens Dimension eins: Sein Schnitt mit \(H\) ist null nach K35a, und \(\mathcal D_F/H\) hat Dimension eins. Wenn der Test zu einem Paar irgendein solches \(X\) findet, muss also das Paar \((L_s,L_t)\) Rang höchstens eins haben. Spannen die gefundenen \(X\) sogar alle drei Außenrichtungen, muss das Paar null sein. **Nur diese beiden Regeln** werden im Programm benutzt. Es benötigt weder das Verbot zweier isolierter Formen noch einen Produktraumtest für vollständige Verfahren.

### Aufzählung und ihr genaues Ergebnis

**Nachgerechnet.** Kodierung \(f+8g\) für \(sf+tg\) mit \(f,g\) als 3-Bit-Vektoren. Die Enumeration verwendet \(\mathrm{GL}_3(\mathbb F_2)\) außen, \(\mathrm{GL}_2(\mathbb F_2)\) im inneren Argument und \(\mathrm{GL}_2(\mathbb F_2)\) in der Signatur. Die angegebenen Generatoren sind Vertauschungen und Transvektionen. Generisch rang-eins-Paare und gemeinsame lineare Faktoren werden gestrichen (ein gemeinsamer binärer Linearfaktor hat eine der drei binären Nullrichtungen). Es bleiben **3738 geordnete Paare in fünf Bahnen**. Pro Bahn testet das Programm alle 63 Nichtnullrelationen im projizierten Sechserraum mit (3), dann alle Drei- und Viererräume über eindeutige reduzierte Stufenformen. Die Spalten „Dim. 3“ und „Dim. 4“ zählen nach generischem Auswertungsrang \(R\mapsto L_s+\zeta L_t\), als \((\text{Rang}: \text{Anzahl})\). Minoren haben Grad höchstens drei; vier Auswertungen in \(\mathbb F_4\) reichen **exakt**, nicht als Stichprobe.

| Bahn | Ränge der drei Signaturformen | Ausgeschlossene Nichtnullpaare | Dim. 3 | Dim. 4 |
|---|---|---:|---|---|
| \((1,10)\) | 1,2,2 | 45 | keine | keine |
| \((1,16)\) | 1,1,2 | 0 | 2:147; 3:1248 | 2:7; 3:644 |
| \((1,20)\) | 1,2,2 | 0 | 2:147; 3:1248 | 2:7; 3:644 |
| \((10,19)\) | 2,2,2 | 51 | keine | keine |
| \((10,20)\) | 2,2,2 | 12 | 2:66; 3:204 | 2:4; 3:8 |

**Hergeleitet.** Die beiden leeren Bahnen fallen in **allen** drei Resten schon wegen \(\dim\mathcal R\ge3\). In Nr. 3 hat \(\mathcal R\) Dimension 3 und generischen Rang 3. In Nr. 4 und 6 hat sie Dimension 3 oder 4 und generischen Rang \(\dim\mathcal R-1\), denn der Auswertungskern enthält genau die eine lineare H-Relation. Damit sind bei Dimension 4 die Fälle vom Auswertungsrang 2 nicht relevant. Der Rest sind also die drei nichtleeren Bahnen mit den jeweiligen Zählspalten. Der Filter testet **nicht**, ob ein projizierter Relationsraum sich gemeinsam mit den tatsächlichen Y-Punkträumen und 17 realen Ω-Stellen realisieren lässt. Genau dort hängt diese Richtung.

## 3. Ansatz e = 0: Geradenstruktur und Grenze des Relationstests

**Hergeleitet.** Schreibe \(c(T)=c_0(T)s^2+c_1(T)st+c_2(T)t^2\). An jeder aktiven Stelle ist \(V_{0,t}=N_t=a\times b\), auf inaktiven Stellen null. Der konstante Bildraum der Fehlerkomponenten hat Rang zwei, weshalb die aktiven linken Geraden durch einen binären Punkt \(d\) gehen. Es kommen alle drei Geraden vor: Bei zwei verschiedenen Nichtnullsignaturen könnte ein Element von \(U\) auf nur einer Signaturklasse und damit auf nur einer Geraden getragen sein, entgegen dem linearen Annullatorverbot. Nach Basiswechsel sei \(d=(0,0,1)\); Signatur gleich Normale ist dann eine gültige Wahl. Setze \(\varepsilon=1\) auf den aktiven Stellen, 0 sonst. Koeffizientenvergleich gibt
\[
 T(q)=\eta_t(T)a+\varepsilon c_0(T)b,\qquad
 T(p)=\eta_t(T)b+\varepsilon\big(c_1(T)b+c_2(T)a\big).
\]
Dies verwendet nur \(G_T=c(T)\varepsilon N_t\); auf inaktiven Stellen ist es wieder die skalare Lösung.

**Hergeleitet / nachgerechnet.** Die Projektion der Koordinatenrelationen auf das \(c\)-Bild ist wie in §2 injektiv. Schreibe \(L_j=(c_j(R_i))_i\), \(A=a+\zeta b\). Für denselben Brent-Test (2) erhält man auf aktiven Stellen
\[
 f_X=(X\cdot A)(a\cdot L_2+b\cdot L_1)
       +\zeta(X\cdot a)(b\cdot L_2)
       +(X\cdot b)(b\cdot L_0+\zeta b\cdot L_1).
\]
Auf inaktiven Stellen ist \(f_X=0\). Die \(\zeta\)-Terme mit \(L_1\) heben sich auf. Der Test lässt alle sechs Rahmen auf jeder der drei Geraden durch \(d\) zu. Bei den sieben Zweiebenen des Quadrikraumes und beim vollen Raum schließt die Regel „Koeffizienten pro Signatur konstant und Summe null“ **kein** Nichtnull-Relationsprofil aus. Bei vier Eingängen findet sie überhaupt kein \(X\) für irgendein Nichtnullprofil, bei den vier anderen für je drei sehr spezielle Profile, ohne Widerspruch. Das lokalisiert die Hängestelle: Die Geradeninformation allein unterscheidet die sechs Rahmen auf einer Geraden nicht. Man darf nicht voraussetzen, dass deren Beiträge in einem hypothetischen Verfahren unabhängig gewählt werden können; umgekehrt erzwingen die universellen Bedingungen ihre Einschränkung noch nicht.

**Hergeleitet.** Eine zusätzliche globale Kapazität folgt ohne Aufzählung. Für \(T\in\mathcal D_F\) und \(j=T(q_{\rm bew})\) ist \(d\times j\) eine Syzygie in \(J^3\): \(d\cdot(a_{\rm bew}\times j)=0\). Auf aktiven Stellen liegen \(b_{\rm bew},j,d\) in derselben linken Ebene, also verschwindet \(\Theta(d\times j)\) dort; auf Y verschwindet es durch \(b_{\rm bew}\parallel a_{\rm bew}\). Damit ist \(\Theta(d\times j)\) auf den **inaktiven Ω-Stellen** getragen. Der Kern des Abbildungsschritts \(T\mapsto d\times j\) besteht aus den Abbildungen mit Bild in \(Fd\), weil die \(q\)-Zeilen den rechten Raum erzeugen. Diese schneiden \(H\) trivial (K35a) und haben daher Dimension \(z_d\le1\); ein solches binäres \(T=d f\) entspricht einer nur bei \(d\) getragenen Rechtsform auf Y. Durch die Injektivität von \(\Theta\) müssen also mindestens \(5-z_d\) inaktive Stellen vorhanden sein. Das ist eine Zählbedingung, kein Widerspruch bei 17 Stellen.

**Hergeleitet.** Präzisierung zu Opus §3.4: Die drei binären Nichtnullvektoren der rohen U-Ebene haben jeweils Träger auf zwei Geraden durch \(d\); ein generischer nichtbinärer Vektor hat Träger auf allen drei. Eine binäre homogene Form verschwindet an \(a+\zeta b\) mit binärem Rang-zwei-Rahmen genau dann, wenn sie die Gleichung seiner projektiven Geraden als Faktor hat (Transzendenz und homogene Einschränkung). Daher brauchen die ersten drei Richtungen binären Annullatorgrad **zwei**, und eine auf allen drei Geraden getragene Richtung Grad **mindestens drei**. Auch mit Koeffizienten in \(F\) kann ein Produkt von zwei Geraden **durch \(d\)** nicht alle drei Geraden abdecken: Eine generische linke Richtung ist nicht \(d\) und bestimmt zusammen mit \(d\) ihre eine Gerade. Das korrigiert die Formulierung „jedes Element“, ohne die drei quadratisch annullierten Richtungen zu beseitigen. Ein Verbot dieser drei Richtungen aus den vollständigen \(J,S,C,\Theta\)-Bedingungen folgt nicht.

## Anhang: Programm und Ausgabe

**Nachgerechnet.** Python 3.10+, Standardbibliothek; kein Solver, keine Eingabedateien.



```python
from itertools import product, permutations, combinations

def parity(x): return x.bit_count() & 1
def dot(x,y): return parity(x&y)
def cross(x,y):
    return sum((( (x>>((i+1)%3)&1)*(y>>((i+2)%3)&1)
                ^ (x>>((i+2)%3)&1)*(y>>((i+1)%3)&1))<<i) for i in range(3))
def pair(p):return (p&7,p>>3)
def pack(a,b):return a|(b<<3)
def mix(a,b):return (a^b,b)
def outer(x):
    return ( ((x&1)<<1) | ((x&2)>>1) | (x&4), (x^((x&1)<<1)),
             ((x&1) | ((x&2)<<1) | ((x&4)>>1)) )
def nbr(P):
    a,b=P
    yield b,a
    yield a^b,b
    u,v=pair(a); w,x=pair(b)
    yield pack(v,u),pack(x,w)
    yield pack(u^v,v),pack(w^x,x)
    oa,ob,oc,od=map(outer,(u,v,w,x))
    for j in range(3):
        yield pack(oa[j],ob[j]),pack(oc[j],od[j])
mt=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
iv=(0,1,3,2)
def rank(rows):
    B={}
    for x in rows:
        a=list(x)
        for j in range(len(a)):
            if not a[j]:continue
            if j in B:
                c=a[j]
                a=[d^mt[c][e] for d,e in zip(a,B[j])]
            else:
                B[j]=[mt[iv[a[j]]][e] for e in a]
                break
    return len(B)
def fv(p,z):
    a,b=pair(p)
    return tuple((a>>j&1)^mt[z][b>>j&1] for j in range(3))
local={}
for a,b in permutations(range(1,8),2):
    for d in range(1,8):
        local.setdefault(pack(cross(a,d),cross(b,d)),[]).append((a,b,d))
assert set(local)==set(range(1,64))
print("local triples", {k:sum(len(L)==k for L in local.values()) for k in set(map(len,local.values()))})
todo={(a,b) for a,b in permutations(range(1,64),2)}
result=[]
while todo:
    p=min(todo); orb={p}; stack=[p]
    while stack:
        for x in nbr(stack.pop()):
            if x not in orb:orb.add(x);stack.append(x)
    todo-=orb
    if max(rank([fv(p[0],z),fv(p[1],z)]) for z in range(4))<2:continue
    if any(not(fv(p[0],z)!= (0,0,0) or fv(p[1],z)!=(0,0,0)) for z in (0,1)) or all(not y for _,y in map(pair,p)):
        continue # common binary linear factor
    marks=tuple(sorted(1 if (not a or not b or a==b) else 2
                       for a,b in map(pair,(*p,p[0]^p[1]))))
    result.append((p,len(orb),marks))
def span(B):
    S={0}
    for b in B:S |= {b^s for s in S}
    return S
def spaces(n,k):
    # Unique RREF via canonical pivot tuple, pivot is largest nonzero bit.
    for piv in __import__('itertools').combinations(range(n),k):
        q=set(piv)
        opts=[[1<<p|sum(((m>>i)&1)<<k for i,k in enumerate(lo))
               for m in range(1<<len(lo))]
              for p in piv for lo in [[j for j in range(p) if j not in q]]]
        for rows in product(*opts):yield span(rows)-{0}
def signature_linear(B):
    return all(len(set(g))==1 for g in B) and (B[0][0]^B[1][0]^B[2][0])==0
def g1(P,n,x):
    ls,lt=pair(n)
    blocks=[]
    for F in (*P,P[0]^P[1]):
        block=[]
        for a,b,d in local[F]:
            bv=dot(b,ls); bw=dot(b,lt); xd=dot(x,d)
            v=dot(lt,d)
            block.append((v*dot(x,a)^xd*bv)|((v*dot(x,b)^xd*bw)<<1))
        blocks.append(block)
    return signature_linear(blocks)
norms=(1,2,3)
act={n:[(a,b) for a,b in permutations(range(1,8),2) if cross(a,b)==n] for n in norms}
def g0(cs,n,x):
    ls,lt=pair(n&63); ll=n>>6
    L=[(ls if cs[0]>>j&1 else 0)^(lt if cs[1]>>j&1 else 0)^(ll if len(cs)>2 and cs[2]>>j&1 else 0) for j in range(3)]
    L0,L1,L2=L
    blocks=[]
    for sig in norms:
        block=[]
        for a,b in act[sig]:
            xa,xb=dot(x,a),dot(x,b)
            L2a,L2b=dot(L2,a),dot(L2,b)
            block.append((xa*(L2a^dot(L1,b)) ^ xb*dot(L0,b)) |
                         ((xb*L2a ^ xa*L2b)<<1))
        blocks.append(block)
    return signature_linear(blocks)
def pair_rank(n,r):
    L=[(n>>(3*i))&7 for i in range(r)]
    return len(span(L)).bit_length()-1
def bad_pairs(r,test):
    bad=set()
    for n in range(1,1<<(3*r)):
        good=[x for x in range(1,8) if test(n,x)]
        if good and (pair_rank(n,r)>1 or len(span(good))==8):
            bad.add(n)
    return bad

def counts(k,bad):
    out={}
    for V in spaces(6,k):
        if V&bad:continue
        gr=max(rank([fv(n,z) for n in V]) for z in range(4))
        out[gr]=out.get(gr,0)+1
    return sorted(out.items())

for P,size,marks in result:
    bad=bad_pairs(2,lambda n,x:g1(P,n,x))
    print("e1",P,size,marks,"bad",len(bad),"dim3",counts(3,bad),"dim4",counts(4,bad))
assert len(result)==5 and sum(z[1] for z in result)==3738
for cs in [P[:2] for P in sorted({tuple(sorted((p,q,p^q)))
              for p,q in combinations(range(1,8),2)})]+[(1,2,4)]:
    bad=bad_pairs(len(cs),lambda n,x:g0(cs,n,x))
    print("e0",cs,"bad",len(bad),"any X",sum(any(g0(cs,n,x) for x in range(1,8)) for n in range(1,1<<(3*len(cs)))))
    assert not bad
```

Ausgabe:

```text
local triples {4: 42, 6: 21}
e1 (1, 10) 378 (1, 2, 2) bad 45 dim3 [] dim4 []
e1 (1, 16) 756 (1, 1, 2) bad 0 dim3 [(2, 147), (3, 1248)] dim4 [(2, 7), (3, 644)]
e1 (1, 20) 1512 (1, 2, 2) bad 0 dim3 [(2, 147), (3, 1248)] dim4 [(2, 7), (3, 644)]
e1 (10, 19) 84 (2, 2, 2) bad 51 dim3 [] dim4 []
e1 (10, 20) 1008 (2, 2, 2) bad 12 dim3 [(2, 66), (3, 204)] dim4 [(2, 4), (3, 8)]
e0 (1, 2) bad 0 any X 0
e0 (1, 4) bad 0 any X 0
e0 (1, 6) bad 0 any X 3
e0 (2, 4) bad 0 any X 0
e0 (2, 5) bad 0 any X 3
e0 (3, 4) bad 0 any X 3
e0 (3, 5) bad 0 any X 0
e0 (1, 2, 4) bad 0 any X 3
```
