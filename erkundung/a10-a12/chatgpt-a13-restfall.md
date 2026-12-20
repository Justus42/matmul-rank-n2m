Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₃ über F₂: der Restfall \((10,7,8),(1,0,0),b=1\)

20. Dezember 2026 · OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Schritt | Ergebnis | Belegart |
|---|---|---|
| 1. Träger der einzigen Relation | Nach Zusammenfassen gleicher Rahmen höchstens elf markierte Stellen. Von Opus' 208 Rahmenmengen bleiben nach dem universellen Klassentest 58 mit höchstens elf Stellen. | hergeleitet / nachgerechnet |
| 1. Rechte Quotienten der markierten Stellen | Der endliche Test lässt nur \(N=9,10,11\) zu. Nach der rechten Paarsummenbilanz bleiben fünf Rahmenmengen, alle mit \(N=9\), \(w_T=9\) und lokalen Dimensionen \((6,5,6)\). | hergeleitet / nachgerechnet |
| 2. Ergänzung auf 14 Stellen | Im rechten Quotienten müssten die fünf unmarkierten Stellen vier Klassenrichtungen erzeugen. Ihre Klassen hängen aber nur von einem binären Zweierparameter ab und haben somit höchstens drei verschiedene Nichtnullwerte. | hergeleitet |
| Konsequenz | Keine abstrakten Restdaten dieses Typs. Mit den jeweiligen Eingängen aus Opus folgt der Ausschluss von A₁₃ und der beiden gesättigten Profile \(k=39\) des binären \(\langle3,2,13\rangle\); die ungesättigten Profile werden nicht erfasst. | hergeleitet aus übernommenen Eingängen |

Lesestand: f482f214ac33b90758afe2fe71d0405ec11336cf. Quellen: [Opus §§1.6–1.7, 4](https://github.com/Justus42/matmul-rank-n2m/blob/f482f214ac33b90758afe2fe71d0405ec11336cf/erkundung/a10-a12/opus-moonshot-a13-f2.md), [Astra §§3–5](https://github.com/Justus42/matmul-rank-n2m/blob/f482f214ac33b90758afe2fe71d0405ec11336cf/erkundung/a10-a12/codex-astra-a11-a12-f2.md), [Fable §§4–5](https://github.com/Justus42/matmul-rank-n2m/blob/f482f214ac33b90758afe2fe71d0405ec11336cf/erkundung/a10-a12/fable-beweisarchitektur.md), [208 Rahmenmengen](https://github.com/Justus42/matmul-rank-n2m/blob/f482f214ac33b90758afe2fe71d0405ec11336cf/versuche/V-A13-b1-rahmentest.md). Keine Repo-Änderung.

## Eingänge und Notation

**Übernommen.** \(A=\mathbb F_2^3,\ W=\mathbb F_2^{13},\ V\le A\otimes W\) mit \(\dim V=25\). Die 14 Stellen \(t\) tragen jeweils eine Fano-Gerade mit den drei verschieden gefärbten Punkten \(P_{t,c}\) und rechten Werten \(u_{t,c}\), wobei \(\sum_c u_{t,c}=0\). Die Endpunkttensoren liegen in \(V\); die Klassen \(z_t=[P_{t,1}\otimes u_{t,0}]\) bilden eine Basis von \((A\otimes W)/V\). In jeder Farbe kann man die Klasse mit dem rechten Wert dieser Farbe und einem anderen Punkt derselben Geraden darstellen. Schreibe
\[
 D_{Pc}=\langle u_{t,c}:P_{t,c}=P\rangle,\quad
 W_c=\sum_P D_{Pc},\quad T_c=\sum_P P\otimes D_{Pc}.
\]
Die \(T_c\) sind direkt; ihre Dimensionen \(r=(10,7,8)\) ergeben \(V=T_0\oplus T_1\oplus T_2\). Die Dimensionen der \(W_c\) sind \((8,7,8)\), ihre Summe ist \(W\) (\(l=0\)); \(\sum_P\dim D_{Pc}=(11,7,8)_c\). In jeder einzelnen Farbe schneiden sich verschiedene Punkträume trivial (terminaler Fall des Abstiegs). Die einzige nichttriviale Relation \(\Lambda=\langle\mathbf1_T\rangle\) der Stellen in die äußere Summe der \(D_{Pc}\) trifft mindestens sechs Geraden und genau drei Farbe-0-Punkte \(H\); an jedem dieser drei Punkte ist der lokale Stellenkern eindimensional. Der Buchstabe \(T\) ohne Farbindex bezeichnet den Stellensupport. Alle Zwischengrößen mit Hochindex \(T\) benutzen nur diese Stellen.

**Hergeleitet.** Aus \(r_1=w_1=7=\sum_P\dim D_{P1}\) folgt \(W_1=\bigoplus_P D_{P1}\). Außerdem \(V\cap(A\otimes W_1)=T_1\): Die Klassen haben Vertreter über \(W_1\), also hat der Schnitt Dimension \(21-14=7\). Und **jedes** Paar verschiedener Farben spannt rechts ganz \(W\), weil der dritte Wert jeder Stelle die Summe der anderen beiden ist.

## Ansatz 1: Den markierten Stellensupport exakt reduzieren

**Hergeleitet.** In jedem Rahmen mit markierten Stellen führt ein invertibler binärer Wechsel der Stellenbasis die dortigen Relationskoeffizienten auf genau einen markierten Eintrag zurück. Das behält alle Gruppenräume und die Klassenbasis bei; eine transformierte Stelle kann an keinem Endpunkt rechts null sein, sonst wäre ihre Klasse null. Also arbeitet der Test ohne Verlust mit einer **Menge** verschiedener markierter Rahmen, obwohl unmarkierte Stellen weiterhin Wiederholungen tragen dürfen. Setze \(N=|T|\). Keine markierte Gruppe hat nur eine Stelle: Ihr Wert müsste dann null sein. Die drei markierten Gruppen der Farbe 0 haben jeweils Rang „Stellenzahl minus eins“.

**Hergeleitet, mit Fables Lemma H.** Die eindimensionale Tensorrelation in Farbe 0 ist eine von null verschiedene Familie \((v_P)_P\) mit \(v_P\in D_{P0}\), \(\sum_P P\otimes v_P=0\). Daher \(v_P=x(P)+x_0\) mit linearem \(x\) (Lemma H). \(x\) ist injektiv: Hätte es ein nichtnulles \(a\) im Kern, wären die Werte an den drei Paaren \(\{P,P+a\}\) außerhalb \(0,a\) gleich. Wegen der trivialen Punktraumschnitte müssten alle sechs Werte null sein. Eine nichttriviale affine Abbildung kann auf den sieben Fano-Punkten nicht sechsmal null sein (ein nichtnuller skalarer Bestandteil hat dort mindestens drei Einsen). Somit ist höchstens ein \(v_P\) null. **Mindestens drei** der sechs oder sieben benötigten Punkte liegen außerhalb \(H\); jeder braucht eine unmarkierte Stelle der Farbe 0. Das gibt \(N\le11\). Es zeigt auch, dass auf den markierten Gruppen keine Farbe-0-Tensorrelation vorkommt; in den Farben 1 und 2 gab es schon keine.

**Hergeleitet.** Schreibe \(D^T=\sum_{P,c}\dim D^T_{Pc}\) und \(w_T=\dim W^T\). Die markierten Endpunkttensoren haben zusammen Dimension \(D^T\) (Punktdirektheit auf \(T\) und Farbdirektheit). Da die markierten Klassen unabhängig sind und über \(W^T\) dargestellt werden, gilt \(N\le3w_T-D^T\). Die markierten Stellenvektoren in der äußeren Punktsumme haben Rang \(N-1\); sie liegen im Kern der Summation nach \(W^T\). Also \(N-1\le D^T-w_T\), damit \(w_T\ge N\) und \(D^T\ge2N-1\). Jeder der \(S\) getroffenen Punkte-Farb-Gruppen hat eine Summenrelation; \(D^T\le3N-S\). Der verwendete Opus-Vorfilter \(S\le N+2\) ist damit sicher (sogar \(S\le N+1\) wäre nötig).

### Universeller rechter Raum und endlicher Test

**Hergeleitet.** Pro markierter Stelle werden zwei formale binäre Erzeuger angelegt; ihr dritter Endpunkt ist die Summe. Quotientiere nach den Summen der Endpunkte in jeder getroffenen Gruppe. Jeder reale markierte rechte Raum ist ein Quotient dieses universellen Raums. Sind Klassen schon modulo den **universellen** Endpunkttensoren abhängig, bleiben sie es in jedem rechten Quotienten und erst recht modulo \(V\). Bei den Rahmenmengen, die diesen Test bestehen, hat der universelle rechte Raum Dimension \(N\) oder \(N+1\) (nachgerechnet). Wegen \(w_T\ge N\) braucht man also nur den Nullkern und im zweiten Fall jeden eindimensionalen Kern zu testen. Über \(\mathbb F_2\) repräsentiert je ein Nichtnullvektor einen solchen Kern.

**Hergeleitet.** Der Prüfer fordert bei jedem Quotienten ausschließlich notwendige Bedingungen: Rang der Klasse modulo Endpunkttensoren \(N\), Rang der Endpunkttensoren \(D^T\), lokale Klassenzahl höchstens zweimal Endpunktrang, exakt eine lokale Relation je Farbe-0-Gruppe, rechte Direktheit in Farbe 1 sowie die globalen Farbbudgets. Insbesondere braucht er **keinen** Punktschnitt zwischen verschiedenen Farben und kein neues Abstiegslemma. Die Symmetriereduktion betrifft nur \(H\): eine kollineare bzw. nichtkollineare Dreiermenge, repräsentiert durch \(\{1,2,3\}\) bzw. \(\{1,2,4\}\) mit XOR-Beschriftung. Die übrigen Rahmenmengen werden unquotientiert gezählt.

**Nachgerechnet.** Die 125+83 Opus-Treffer reproduzieren sich. Die Schranke \(N\le11\) nimmt 25+57 davon heraus, der universelle Klassentest weitere 44+24. Die 56+2 verbleibenden Rahmenmengen gehen in den rechten Quotiententest. Schreibe \(d_T=(\sum_P\dim D^T_{Pc})_c\) und \(w^T=(\dim W_c^T)_c\). Der Test ergibt:

| \(N\) | \(w_T\) | \(d_T\) | \(w^T\) | Zahl Rahmen/Kern-Paare |
|---:|---:|---|---|---:|
| 9 | 9 | (6,5,6) | (6,5,6) | 5 |
| 9 | 9 | (6,6,5) | (6,6,5) | 5 |
| 10 | 10 | (7,6,6) | (7,6,6) | 36 |
| 11 | 11 | (8,7,7) | (7,7,7) | 576 |
| 11 | 11 | (8,7,7) | (8,7,6) | 336 |
| 11 | 11 | (8,7,7) | (8,7,7) | 11040 |
| 11 | 12 | (8,7,7) | (8,7,7) | 12 |

**Hergeleitet.** Aus \(W=W_0+W_1\) folgt
\[
 13\le w_T + (8-w^T_0)+(7-w^T_1).
\]
In allen Zeilen außer der ersten ist die rechte Seite höchstens 12. Damit sind sämtliche möglichen Ergänzungen auf die erste Zeile reduziert. Die fünf Fälle sind vier mit kollinearem \(H\) und einer mit nichtkollinearem \(H\). Die gezählten Quotienten sind nur notwendige Teilmodelle, keine ergänzten Verfahren.

## Ansatz 2: Drei Zweierflächen und vier benötigte Ausgabeklassen

**Hergeleitet.** Setze \(U=W^T\) im übrig gebliebenen Neunerfall. Es ist \(\dim U=9\), und \(W/U\) hat Dimension vier. Sei \(\overline W_c\) das Bild von \(W_c\) in \(W/U\). Jede \(\overline W_c\) hat Dimension höchstens zwei, denn \(w^T=(6,5,6)\). Da jedes Paar \(W_c,W_{c'}\) ganz \(W\) spannt, sind die drei \(\overline W_c\) Zweierflächen und jedes Paar ist komplementär. Insbesondere ist \(\overline W_2\) in \(\overline W_0\oplus\overline W_1\) der Graph einer Isomorphie. Nach Identifikation der beiden Zweierflächen mit demselben \(L=\mathbb F_2^2\) haben die drei rechten Werte **jeder** Stelle im Quotienten die Form
\[
 (\lambda,0),\qquad (0,\lambda),\qquad (\lambda,\lambda)
 \qquad(\lambda\in L).
\]
Das folgt aus der graphförmigen Lage und aus \(u_{t,2}=u_{t,0}+u_{t,1}\).

**Hergeleitet.** Die Bilddimension von \(A\otimes W_1^T\) im Klassenraum beträgt genau zehn. In der Tat ist \(W_1^T=\bigoplus_P D^T_{P1}\) von Dimension fünf und
\[
 T_1\cap (A\otimes W_1^T)=\bigoplus_P P\otimes D^T_{P1}.
\]
Die Gleichheit folgt durch getrennte Projektion auf die direkten rechten Summanden \(D_{P1}\). Wegen \(V\cap(A\otimes W_1)=T_1\) bleiben \(3\cdot5-5=10\) Klassendimensionen. Somit ist \(\dim(V\cap(A\otimes U))\le27-10=17\). Die markierten Endpunkttensoren liefern bereits \(6+5+6=17\) Dimensionen darin. Also
\[
 V\cap(A\otimes U)=T_0^T\oplus T_1^T\oplus T_2^T,\qquad
 \dim\overline V=25-17=8.
\]
Insbesondere haben \(\overline T_1,\overline T_2\) je Rang zwei (\(7-5\) bzw. \(8-6\)) und ihren jeweiligen **ganzen** zweidimensionalen rechten Spann \(\overline W_1,\overline W_2\).

**Hergeleitet.** In einem Rang-zwei-Raum aus Endpunkttensoren mit zweidimensionalem rechtem Spann kann derselbe Nichtnull-Rechtswert nur an **einem** Fano-Punkt auftreten. Stünde er an zwei verschiedenen Punkten, wären die beiden Tensoren unabhängig und würden den Rang-zwei-Raum mit einer einzigen rechten Richtung aufspannen. Widerspruch. Das gilt im Quotienten in Farben 1 und 2. Folglich bestimmt jedes \(\lambda\ne0\) in diesen beiden Farben die jeweiligen Punkte \(P_1,P_2\); damit ist auch \(P_0=P_1+P_2\) bestimmt. Für die Klasse genügt bereits die Festlegung von \(P_1\) und dem Wert der Farbe 0. Alle Stellen mit demselben \(\lambda\) liefern daher dieselbe Klasse in \((A\otimes(W/U))/\overline V\); für \(\lambda=0\) ist sie null. Es gibt höchstens drei verschiedene Nichtnullklassen. Andererseits ist dieser Quotientenraum \(12-8=4\)-dimensional. Die 14 ursprünglichen Klassen müssen auf einen Spann dieses Raums abbilden, da die Quotientenabbildung surjektiv ist. **\(4>3\)** schließt die Ergänzung aus.

**Hergeleitet.** Der letzte Schritt ist für alle fünf Rahmen/Kern-Paare derselbe und braucht keine Aufzählung der fünf unmarkierten Stellen. Für A₁₃ gilt die Folgerung auf den Eingängen des Abstiegs; für die gesättigten binären 64er-Profile auf dem direkten Kerneingang aus Opus §4. Der Ausschluss allein liefert nicht \(R_{\mathbb F_2}(\langle3,2,13\rangle)=65\).

## Anhang: Programm und Ausgabe

**Nachgerechnet.** Den folgenden Block als a13verify.py speichern und mit Python 3.10+ ausführen. Standardbibliothek; kein Solver und keine Eingabedateien.



```python
from itertools import permutations, combinations
from collections import Counter

def reduce(B, v):
    for i in sorted(B, reverse=True):
        if (v >> i) & 1:
            v ^= B[i]
    return v

def add(B, v):
    v = reduce(B, v)
    if v:
        B[v.bit_length()-1] = v
    return bool(v)

def basis(vals):
    B = {}
    for v in vals:
        add(B,v)
    return B

def xs(vals):
    v = 0
    for z in vals:
        v ^= z
    return v

def ten(p,v,n):
    return xs(v << (j*n) for j in range(3) if (p>>j)&1)

def tensor_data(F, V, n):
    B = basis(ten(p,V[t][c],n) for t,f in enumerate(F)
              for c,p in enumerate(f))
    d = len(B)
    nc = sum(add(B,ten(f[1],V[t][0],n)) for t,f in enumerate(F))
    return d,nc

lines = sorted({tuple(sorted((p,q,p^q)))
                for p,q in combinations(range(1,8),2)})
frames = [p for L in lines for p in permutations(L)]
counts, profiles = Counter(), Counter()
for H in [(1,2,3),(1,2,4)]:
    cand = [f for f in frames if f[0] in H]
    assert len(cand) == 18
    for N in range(6,15):
        for F in combinations(cand,N):
            if len({tuple(sorted(f)) for f in F}) < 6:
                continue
            G = {}
            for t,f in enumerate(F):
                for c,p in enumerate(f):
                    G.setdefault((c,p),[]).append(t)
            S = tuple(sum(c==i for c,p in G) for i in range(3))
            if min(map(len,G.values()))<2 or S[0]!=3 or S[2]>6 or sum(S)>N+2:
                continue
            counts[H,'Opus'] += 1
            if N>11:
                counts[H,'N>11'] += 1
                continue
            raw = lambda t,c: (1,2,3)[c] << (2*t)
            Q = basis(xs(raw(t,c) for t in g) for (c,p),g in G.items())
            coords = [i for i in range(2*N) if i not in Q]
            n = len(coords)
            def dense(v):
                v = reduce(Q,v)
                return sum(((v>>j)&1)<<i for i,j in enumerate(coords))
            V = [tuple(dense(raw(t,c)) for c in range(3)) for t in range(N)]
            if tensor_data(F,V,n)[1]!=N:
                counts[H,'universelle Klasse'] += 1
                continue
            if n<N:
                counts[H,'n<N'] += 1
                continue
            assert n in (N,N+1), (H,N,S,n)
            counts[H,'Rahmen im Quotiententest'] += 1
            for u in range(1<<n) if n==N+1 else [0]:
                mask = 1 << (u.bit_length()-1) if u else 0
                R = [tuple(v^u if v&mask else v for v in x) for x in V]
                dims = {(c,p):len(basis(R[t][c] for t in g))
                        for (c,p),g in G.items()}
                if any(2*dims[gp]<len(g) for gp,g in G.items()):
                    continue
                if any(dims[c,p]!=len(g)-1 for (c,p),g in G.items() if c==0):
                    continue
                d = tuple(sum(x for (c,p),x in dims.items() if c==i)
                          for i in range(3))
                w = tuple(len(basis(x[c] for x in R)) for c in range(3))
                if d[1]!=w[1] or any(d[i]>(11,7,8)[i] for i in range(3)):
                    continue
                if any(w[i]+14-N<(8,7,8)[i] for i in range(3)):
                    continue
                if tensor_data(F,R,n)!=(sum(d),N):
                    continue
                W = n-bool(u)
                profiles[H,N,W,d,w] += 1

for key,k in sorted(counts.items()):
    print(*key,k)
for (h,N,W,d,w),k in sorted(profiles.items()):
    print(h,N,W,d,w,k)

assert sum(k for (h,key),k in counts.items() if key=='Opus')==208
assert set(N for h,N,W,d,w in profiles)=={9,10,11}
last = 0
for (h,N,W,d,w),k in profiles.items():
    if W + (8-w[0]) + (7-w[1]) < 13:
        continue
    assert (N,W,d,w)==(9,9,(6,5,6),(6,5,6))
    last += k
assert last==5
print("Quotient branch:", last)
```

Ausgabe:

```text
(1, 2, 3) N>11 25
(1, 2, 3) Opus 125
(1, 2, 3) Rahmen im Quotiententest 56
(1, 2, 3) universelle Klasse 44
(1, 2, 4) N>11 57
(1, 2, 4) Opus 83
(1, 2, 4) Rahmen im Quotiententest 2
(1, 2, 4) universelle Klasse 24
(1, 2, 3) 9 9 (6, 5, 6) (6, 5, 6) 4
(1, 2, 3) 9 9 (6, 6, 5) (6, 6, 5) 4
(1, 2, 3) 10 10 (7, 6, 6) (7, 6, 6) 36
(1, 2, 3) 11 11 (8, 7, 7) (7, 7, 7) 576
(1, 2, 3) 11 11 (8, 7, 7) (8, 7, 6) 336
(1, 2, 3) 11 11 (8, 7, 7) (8, 7, 7) 11040
(1, 2, 3) 11 12 (8, 7, 7) (8, 7, 7) 12
(1, 2, 4) 9 9 (6, 5, 6) (6, 5, 6) 1
(1, 2, 4) 9 9 (6, 6, 5) (6, 6, 5) 1
Quotient branch: 5
```
