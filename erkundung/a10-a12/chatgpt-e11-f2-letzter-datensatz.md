Außerhalb der Stufen, ungeprüft, kein Status.

# E₁₁ über F₂: Ausschluss des letzten Datensatzes durch drei binäre Rechtsformen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen, kein Lean. Lesestand [main, 264112d](https://github.com/Justus42/matmul-rank-n2m/tree/264112d4ff7bf371d080c851a8f620767ec22ada).

| Ergebnis | Belegart | Reichweite |
|---|---|---|
| Die lineare H-Relation kann nicht Rang drei haben. | hergeleitet | Fano-Quadriken und die erste Fehlersyzygie, §§2–3 |
| Bei Rang zwei entstehen drei unabhängige **binäre** Rechtsformen auf disjunkten Y-Punktpaaren. | hergeleitet | Der Übergang benutzt sowohl q- als auch p-Zeilen, §4 |
| Keine der zulässigen \(\langle2,2,3\rangle\)-Projektionen enthält alle Zielscheiben. | hergeleitet / nachgerechnet | Analytisch: höchstens zwei Richtungen für drei Ziele. Exakter Test aller 216 Tripel, §5 und Anhang |
| Der letzte E₁₁-Datensatz ist leer. | hergeleitet, bedingt auf §1 | Keine Geradenbelegung überlebt. Kein Schluss zu C₁₂ |
| Mit der übernommenen Profilreduktion und dem A₁₁-Ausschluss folgt \(R_{\mathbb F_2}(\langle3,2,11\rangle)=55\). | hergeleitet aus übernommenen Eingängen | Die Obergrenze 55 wird aus B-043 übernommen; keine neue Formalisierung |

**Hebel.** Die einzige lineare H-Relation liefert durch Quadrieren der **Außenkoordinaten** genau die auf Ω getragene Gerade \(U\). Die erste Fehlersyzygie zwingt deren Erzeuger in einen Rang-zwei-Fall. Dieser Fall liefert drei rechte Datenrichtungen. Auf ihnen haben alle verbleibenden Produkte eine so enge binäre Form, dass der projizierte Brent-Tensor nicht mehr aufgespannt werden kann. Die vier bis sechs Faktoren auf Astras Annullatorgerade müssen daher nicht einzeln aufgezählt werden; der Momenttest für diese Gerade wird im folgenden Ausschluss **nicht** benutzt.

## 1. Übernommene Eingänge und Notation

**Übernommen (Quelle).** [Astra §§1, 4, 6, 7](https://github.com/Justus42/matmul-rank-n2m/blob/264112d4ff7bf371d080c851a8f620767ec22ada/erkundung/a10-a12/codex-astra-e11-c12-f2.md), [Restprofile §§0,3](https://github.com/Justus42/matmul-rank-n2m/blob/264112d4ff7bf371d080c851a8f620767ec22ada/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md) und [Opus §1](https://github.com/Justus42/matmul-rank-n2m/blob/264112d4ff7bf371d080c851a8f620767ec22ada/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md). Der geprüfte Gegenstand dieser Notiz ist ausschließlich der von Astra verbleibende Datensatz
\[
  (k_H,L,u,d_\Omega,q_\Omega)=(11,21,1,1,1).
\]
Im bewegten Rahmen über \(F\supset\mathbb F_2\) sind \(J=HP_1\) der Raum der rechten q-Auswertungen, \(\dim J=11,\dim H=4,\ S=HP_2=\ker\Gamma,\ \dim S=21,\ C=HP_3,\dim C=34\), ferner \(U=S\cap F^\Omega,\dim U=1\). Es gibt 15 Ω- und 39 Y-Stellen. Auf Y gilt \(b=b_0a\), auf Ω sind \(a,b\) unabhängig. \(S_Y=C_Y\) ist wegen \(d_\Omega=1\) unter den a-Multiplikatoren invariant; \(\dim S_Y=20\) und \(S_Y+b_0S_Y=F^Y\). \(P_i\) steht für ausgewertete homogene Formen vom Grad \(i\); bei Aussagen über formale Relationen verwende ich den Polynomring vor Auswertung. K35a besagt, dass kein nichtnulliger Vektor aus \(J\) durch eine nichtnullige lineare Form in \(a\) annulliert wird. Die Abbildung \(\Theta:(j_i)\mapsto\sum b_i j_i\) ist auf \(\{(j_i)\in J^3:\sum a_i j_i=0\}\) injektiv.

Für \(h\in H\) schreibe \(p(h)=(\pi(a_i h))_i\), wobei \(\pi\) die gleichen rechten Daten an den p- statt an den q-Zeilen auswertet. Von Astra §3 übernehme ich die Brent-Identitäten für die Tripel
\[
   u(h)=a\times p(h)+(a\times b)h,\qquad
   w(h)=b\times p(h).
\]
Ihre Komponenten liegen in \(S\), und \(w(h)_Y=b_0u(h)_Y\). Hier ist \(u(h)\) ein Tripel, nicht die Dimensionszahl \(u\). Die Terme sind ursprünglich über \(\mathbb F_2\); die erste innere Richtung \(v\) ist generisch, und die zugehörige q-Zeile kommt aus der inneren Richtung \(J_2v\) bis auf einen gemeinsamen Skalar, \(J_2\) die Vertauschungsmatrix. Äußere Koordinaten werden, wo nötig, auf die ursprüngliche binäre Basis zurückgezogen. Die Normalisierung der ersten Linksspalte verwendet die stellenweisen nichtnulligen \(\lambda_t\).

**Hergeleitet.** Für eine feste H-Basis sei \(D_P\subset F^4\) der Spann der H-Auswertungszeilen des Y-Punkts \(P\), auch mit \(D_P=0\) an einem unbesetzten Punkt. Die kubischen Auswertungen an den sieben Fano-Punkten sind unabhängig; die quadratischen haben genau die Relation „Summe aller sieben“. Das folgt aus den quadratfreien Monomen (im quadratischen Grad genau die drei Einzel- und drei Paarmonome), bzw. ist im Anhang gerechnet. Die Skalierung der Projektivrepräsentanten ändert die einzelnen Zeilenspanne nicht. Damit geben \(C_Y=S_Y\) und \(\dim S_Y=20\)
\[
 \sum_P\dim D_P=20,\qquad \bigcap_P D_P=0 .
\]

## 2. Die Ω-Gerade ist eine Fano-Quadrik

**Hergeleitet.** Sei \(R\) die einzige formale lineare Relation auf den vier H-Koordinaten (\(12-\dim HP_1=1\)). Schreibe sie als Spalte linearer Formen. \(R\) hat Rang mindestens zwei, sonst wäre eine nichtnullige H-Kombination durch eine Linearform annulliert. Die formalen Kerne in Grad zwei und drei sind genau die linearen bzw. quadratischen Vielfachen von \(R\): Diese Räume haben die nötigen Dimensionen \(24-21=3\) und \(40-34=6\). Insbesondere hat auch \(S\) keinen nichtnulligen Vektor mit einem linearen Annullator: Für einen solchen mit quadratischem Vertreter \(T\) wäre \(D T=B R\) mit linearer Form \(D\ne0\). Modulo \(D\) ist \(R\) nicht null, also ist \(B\) durch \(D\) teilbar, womit \(T\) schon eine Relation ist.

Der H-Auswertungsraum \(D_P\) liegt in \(A_P=R(P)^\perp\). Der gemeinsame Raum \(F_0=(\operatorname{im}R)^\perp\) liegt in allen \(A_P\) und schneidet \(\bigcap D_P=0\) trivial. Die Abbildung \(F_0\to\bigoplus_P A_P/D_P\) ist folglich injektiv.
* Hat \(R\) Rang drei, ist das Gesamtbudget der \(A_P\) 21, mit genau einer fehlenden Dimension. Diese wird von \(F_0\) (Dimension eins) ausgeschöpft.
* Hat \(R\) Rang zwei, braucht man mindestens zwei fehlende Dimensionen. Das geht nur, wenn der projektive Nullpunkt von \(R\) ein Fano-Punkt ist: sonst beträgt das Budget wieder 21. Mit binärem Nullpunkt beträgt es 22 und \(F_0\) hat Dimension zwei.

In beiden Fällen gilt deshalb \(A_P=D_P+F_0\) an jedem Punkt. Bei Rang zwei lässt sich \(R\) in einer H-Basis als \((X,Y,0,0)^T\) schreiben, mit **binären** unabhängigen Linearformen \(X,Y\) (ein Basiswechsel der Linearformen durch den binären Nullpunkt). Bei Rang drei kann man entsprechend \(R=(X,Y,Z,0)^T\) mit drei binären Koordinaten schreiben.

**Hergeleitet.** Sei \(\mathcal Q=R(\mathbf X^{[2]})\) die formale quadratische Spalte in diesen Koordinaten. Auf jedem binären Repräsentanten \(P\) gilt \(\mathcal Q(P)=R(P)\); ihr ausgewerteter Vektor verschwindet also auf Y. Formal ist \(\mathcal Q\) kein lineares Vielfaches von \(R\), schon die ersten zwei Komponenten \(X^2,Y^2\) hätten verschiedene Multiplikatoren. Somit ist ihre Auswertung ein nichtnulliger Erzeuger \(U_0\) der Geraden \(U\).

## 3. Die erste Fehlersyzygie erzwingt Rang zwei und eine binäre Gerade

**Hergeleitet.** Die erste Projektion des Paarraums
\[
  \mathcal L=\{f\in S:b_0 f_Y\in S_Y\}
\]
hat Dimension zwei: Ihr Kern auf Y ist \(U\), und das Bild auf Y hat Dimension \(2\cdot20-39=1\). Da \(S_Y\) unter a invariant ist und die Multiplikatoren mit \(b_0\) kommutieren, ist auch \(\mathcal L_Y\) invariant. Seine eine Dimension sitzt daher an einem einzigen Y-Punkt \(P_0\).

Es gibt ein nichtnulliges \(u(h)\). Andernfalls hätten alle \(w(h)\) Komponenten in \(U\), mit \(a\cdot w(h)=b\cdot u(h)=0\), und wären wegen des Annullatorverbots null. Auf Ω würden die beiden Kreuzproduktgleichungen \(p(h)=bh\) erzwingen. Anwendung von \(\pi\) auf die nichtnullige lineare H-Relation ergäbe dann eine nichtnullige Syzygie im Kern von \(\Theta\): Auf Ω folgt die verschwindende b-Summe aus \(p(h)=bh\), auf Y aus \(b=b_0a\). Das geht nicht.

Für ein nichtnulliges erstes Tripel gilt \(a\cdot u(h)=0\). Seine Komponenten müssen \(\mathcal L\) aufspannen; Rang eins wäre wieder ein linearer Annullator. Wähle \(f\in\mathcal L\setminus U\) und seinen quadratischen Vertreter \(\mathcal F\). Die Syzygie liefert unabhängige Linearformen \(D,E\) mit
\[
 D(a)U_0+E(a)f=0,\qquad
 D\mathcal Q+E\mathcal F=B R
\]
für eine formale Quadrik \(B\). Außenprodukt mit \(R\) zeigt \(E\mid(R\wedge\mathcal Q)\) komponentenweise. Bei Rang drei ist dies unmöglich: Die drei Komponenten \(XY(X+Y),XZ(X+Z),YZ(Y+Z)\) haben keinen gemeinsamen linearen Faktor. Bei Rang zwei ist die einzige möglicherweise nichtnullige Komponente \(XY(X+Y)\). Nach binärem Koordinatenwechsel und Skalierung von \(f\) sei also \(E=X\).

**Hergeleitet.** Jetzt ist
\[
 \mathcal Q=Y R+X(X+Y)e_1 ,
 \qquad f=D(a)(X+Y)(a)\,h_1,
 \qquad U_0=X(a)(X+Y)(a)\,h_1 .
\]
Die Formel für \(f\) folgt aus der vorigen Relation, da \(R\bmod X\ne0\); ein Vielfaches von \(R\) ändert den ausgewerteten Vektor nicht. Daraus folgt \(X(P_0)=0,\ Y(P_0)\ne0\). Jede weitere erste Fehlersyzygie \(D'(a)U_0+E'(a)f=0\) liefert formal \((D'X+E'D)(X+Y)e_1\) als Vielfaches von \(R\). Die zweite Komponente erzwingt, dass dieses Vielfache null ist. Also \(D'X+E'D=0\); wegen der Unabhängigkeit von \(D,X\) ist \((D',E')\) ein skalares Vielfaches von \((D,X)\). Damit gilt auf Y:
* außerhalb \(P_0\): jedes \(u(h)\) ist null, also \(p(h)\) parallel zu \(a\);
* an \(P_0\): jedes \(u(h)\) ist proportional zum Koeffizientenvektor der Form \(X\) (oder null). Da \(u(h)=a\times p(h)\) dort senkrecht zu \(p(h)\) ist und \(X(P_0)=0\), gilt stets \(X(p(h))=0\).

Dies benutzt nicht die eigenständige Dimensionsaussage über die ersten Fehler aus Astra §6.

## 4. Drei Rechtsformen werden gleichzeitig binär

**Hergeleitet.** Bezeichne mit \(T_h\) die lineare Abbildung auf dem Raum der rechten Zeilen, die q-Zeilen auf \(a h\) auswertet. Ihre drei Komponenten sind die Rechtsformen aus \(a_i h\in J\). Auf p-Zeilen sind ihre Werte daher gerade \(p(h)\). Schreibe \(T_1,T_2\) für die ersten beiden H-Basisrichtungen, und definiere die rechten Datenformen
\[
   j=(X+Y)T_1,\qquad
   k=(X+Y)T_2,\qquad
   i=XT_1=YT_2 .
\]
Die Gleichheit ist die lineare Relation \(R\) auf ganz \(J\). Auf den q-Auswertungen gilt
\[
 X(a)j(q_t)=Y(a)k(q_t)=(X+Y)(a)i(q_t)=(U_0)_t .
\]

Für Y gilt folgende Tabelle, jeweils **für beide rechten Zeilen**:
| möglich nichtnullige Form | zugehörige Y-Punkte (binäre Repräsentanten) | Begründung |
|---|---|---|
| \(j\) | \(X=0,Y=1\) | \(T_1,T_2\) sind bei q immer, bei p außerhalb \(P_0\) parallel zu \(a\). Die Definition und \(XT_1=YT_2\) geben die Nullwerte. |
| \(k\) | \(Y=0,X=1\) | Ebenso; zusätzlich gilt an \(P_0\) für p sowohl \(X T_2(p)=0\) als auch \(Y T_2(p)=X T_1(p)=0\). |
| \(i\) | \(X=Y=1\) | Ebenso; an \(P_0\) gilt \(X T_1(p)=0\). |

Jede der drei Formen ist auf ihrer bezeichneten Y-Paarmenge nichtnull: \(A_P=D_P+F_0\) impliziert, dass die Projektion von \(D_P\) auf die ersten zwei H-Koordinaten den vollen eindimensionalen Annullator von \((X(P),Y(P))\) trifft. Wegen der disjunkten Stützen sind die drei Formen unabhängig.

Für \(j\) betrachte den Raum aller rechten Datenformen, die beide **ursprünglichen binären** rechten Zeilen außerhalb seines Y-Paares annullieren. Er ist über \(\mathbb F_2\) definiert. Auf der generischen q-Zeile erzeugt jede solche Form einen Vektor \(z\in J\), und \(X(a)z\in U\). Weil \(J\) die Rechtsformen injektiv abbildet und K35a gilt, hat dieser Raum Dimension höchstens eins. Er enthält \(j\); also ist \(j\) ein skalares Vielfaches einer festen binären Form. Analog mit \(Y\) für \(k\) und \(X+Y\) für \(i\). **Die drei Skalare müssen nicht übereinstimmen.** Genau deshalb lässt der Resttest drei verschiedene quadratische Polynome zu.

## 5. Kleine Projektion, kein überlebender Produktraum

**Hergeleitet.** Restriktiere links auf die zwei äußeren Koordinaten \(X,Y\) (äquivalent: die zugehörigen Eingaberichtungen), rechts auf die drei eben gefundenen unabhängigen binären Datenrichtungen; projiziere die Ausgabe passend. Das Ziel ist das volle \(\langle2,2,3\rangle\). Für eine Zeile schreibe \(x(v),y(v)\) für die linken binären inneren Linearformen; \(J(v),K(v),I(v)\) sind die rechten binären Werte an \(J_2v\) für die drei gewählten Datenrichtungen. Die Stelle ist aktiv, wenn \(U_0\) dort nicht null ist. Nach Rücknahme der gemeinsamen Normalisierung gilt stellenweise:
\[
  (xJ,\ yK,\ (x+y)I)=
  \begin{cases}
    (F_1,F_2,F_3) & \text{aktiv},\\
    (0,0,0) & \text{sonst}.
  \end{cases}
\]
Dabei sind die \(F_i\) je ein festes nichtnulliges binäres Produkt zweier Linearformen. Begründung: In ursprünglichen Koordinaten ist der Ausgabekern binär; bezüglich des bewegten Rahmens ist er mit \(\lambda_t\) stellenweise zurückzuskalieren (gemeinsame Basistransformationen ändern den Kern nicht). Also ist die zurückskalierte Ω-Gerade \(U\) eine über \(\mathbb F_2\) definierte Gerade. Jeder der drei Produktevektoren liegt in dieser Gerade nach Körpererweiterung, unabhängig von den drei Rechtsformskalaren und dem gemeinsamen Skalar der q-Richtung. Seine Koordinaten sind binäre Polynome vom Grad zwei; da der feste binäre Erzeuger an seinen Trägerkoordinaten jeweils eins ist, müssen die Polynome dort alle gleich sein. Die drei Produktevektoren haben denselben Träger. Gleichheit bei generischem \(v\) ist Polynomgleichheit.

**Hergeleitet.** Nach dem Zusammenhang mit \(h_1,h_2\) können inaktive, nichtnullige projizierte Produkte nur die folgenden drei Formen haben: \(x=0\) mit rechter Spalte \(J\) allein; \(y=0\) mit Spalte \(K\) allein; \(x=y\) mit Spalte \(I\) allein. Bei \(x,y,x+y\ne0\) zwingt die Inaktivität beide H-Auswertungen null, dann ist die rechte Zeile der Projektion null. Bei \(x=y=0\) sind alle drei rechten Werte ebenfalls null. Diese Schlüsse gelten vor Spezialisierung, weil \(I=XT_1=YT_2,\ J=(X+Y)T_1,\ K=(X+Y)T_2\).

Quotientiere den Raum der links-rechts Koeffizienten nach dem Spann der drei inaktiven Rechtecke. Er hat Dimension zwölf: in jeder der drei Daten-Spalten werden genau vier Koeffizientenrichtungen entfernt. Im Quotienten bleiben drei unabhängige Zielrichtungen: Ausgabe \(X,J\), Ausgabe \(Y,K\) und Ausgabe \(X,I\). Jeweils ist der innere Koeffizient die nichtnullige \(2\times2\)-Identität; keine dieser drei Richtungen liegt im zugehörigen inaktiven Linienrechteck, und die rechten Daten-Spalten sind disjunkt.

**Hergeleitet.** Aktiv bedeutet, dass \(x,y,x+y\) eine Permutation der drei nichtnulligen binären Linearformen sind. Jede der drei Positionen erlaubt durch \(F_1,F_2,F_3\) höchstens zwei der drei Formen als Teiler. Es gibt höchstens zwei zulässige Permutationen: Hat eine Position nur eine Wahl, bleiben höchstens zwei; haben alle zwei, gibt es je Position eine verbotene Form. Sind alle Verbote gleich, geht keine Permutation; bei zwei gleichen müssen diese zwei Positionen die beiden übrigen Formen verwenden; bei drei verschiedenen bleiben die zwei fixpunktfreien Permutationen. Für jede zulässige Permutation sind \(J=F_1/x,\ K=F_2/y,\ I=F_3/(x+y)\) eindeutig. Damit erzeugen die aktiven Produkte im Quotienten höchstens zwei Dimensionen, die drei Zielrichtungen aber mindestens drei. Das ist der Widerspruch.

**Nachgerechnet.** Der Anhängeskript prüft alle \(6^3=216\) Tripel splitbarer nichtnulliger Binärquadriken. Es lässt sämtliche inaktiven Produkte gleichzeitig zu. Die Rangbilanz:

| aktive Produkttypen | Spannrang | zusätzliche Zielrichtungen | Tripel |
|---:|---:|---:|---:|
| 0 | 12 | 3 | 87 |
| 1 | 13 | 3 | 96 |
| 2 | 14 | 2 | 33 |

Kein Tripel überlebt. Der Widerspruch benutzt weder die Anzahl der Stellen auf der Annullatorgeraden noch eine Annahme der Einfachbelegung.

## 6. Folgerung und Prüfstellen

**Hergeleitet.** Unter den in §1 genannten Rahmen- und Restdateneingängen fällt E₁₁ über F₂ vollständig. Die Rank-55-Folgerung benutzt zusätzlich den übernommenen Ausschluss A₁₁ und die Schranke \(R\le55\) aus B-043 ([Bestandsaufnahme](https://github.com/Justus42/matmul-rank-n2m/blob/264112d4ff7bf371d080c851a8f620767ec22ada/erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md)). C₁₂ wurde nicht bearbeitet.

Für die Gegenlesung sind die entscheidenden Übergänge (1) \(R(\mathbf X^{[2]})\) erzeugt **genau** \(U\); (2) die erste Fehlersyzygie erzwingt den binären Faktor \(X\) und die p-Zeilen-Nullstellen am Fehlerpunkt; (3) beide ursprünglichen rechten Zeilen außerhalb jedes Punktepaares werden annulliert, wodurch die drei Rechtsformen einzeln binär sind, und (4) die Normierung wird zurückgenommen, **ohne** die drei Skalare gleichzusetzen. Der Prüfer testet den letzten endlichen Schritt, nicht diese Prosa.

## Anhang: ausgeführter Python-Prüfer

```python
from itertools import product
def mult(x,y): return (y if x&1 else 0)^((y<<1) if x&2 else 0)
def rank(vs):
 B={}
 for v in vs:
  while v:
   i=v.bit_length()-1
   if i not in B:B[i]=v;break
   v^=B[i]
 return len(B)
def term(X,Y,J,K,I):
 a=X|Y<<2
 b=((J>>1)|((K>>1)<<1)|((I>>1)<<2))|(((J&1)|((K&1)<<1)|((I&1)<<2))<<3)
 return sum(b<<(6*i) for i in range(4) if (a>>i)&1)
targets=[(1<<(6*2*h+d))|(1<<(6*(2*h+1)+3+d)) for h,d in product(range(2),range(3))]
from collections import Counter
cnt=Counter();hits=[]
quads=sorted({mult(x,y) for x,y in product(range(1,4),repeat=2)})
inactive=[term(X,Y,J,K,I) for b in range(1,4) for a in range(1,4) for X,Y,J,K,I in [(0,a,b,0,0),(a,0,0,b,0),(a,a,0,0,b)]]
assert quads==[1,2,3,4,5,6]
assert rank(inactive)==12 and rank(inactive+targets)==15
for F,G,H in product(quads,repeat=3):
    active=[(X,Y,J,K,I) for X,Y,J,K,I in product(range(1,4),repeat=5) if X!=Y and (mult(X,J),mult(Y,K),mult(X^Y,I))==(F,G,H)]
    assert len(active)<=2
    rows=inactive+[term(*w) for w in active]
    r=rank(rows);r2=rank(rows+targets);cnt[(len(active),r,r2-r)]+=1
    if r==r2:hits.append(((F,G,H),active))
print("patterns",sorted(cnt.items()))
assert sum(cnt.values())==216 and not hits
print("surviving projected product spans:",len(hits))

# Quadratic/cubic scalar evaluation on the seven Fano points.
def monomials(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def row(p,mons):
    return sum(1<<j for j,es in enumerate(mons)
               if all(e==0 or (p>>i)&1 for i,e in enumerate(es)))
qrows=[row(p,monomials(2)) for p in range(1,8)]
crows=[row(p,monomials(3)) for p in range(1,8)]
from functools import reduce
from operator import xor
assert rank(qrows)==6 and reduce(xor,qrows)==0 and rank(crows)==7
print("Fano evaluations: degrees 2 and 3 have ranks",rank(qrows),rank(crows))
```
