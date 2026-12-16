Außerhalb der Stufen, ungeprüft, kein Status.

# Drittlesung zu Stapleton + 2

**Lesestand.** Der Auftrag liegt auf der First-Parent-Linie von main erstmals in [75dfb4956546d5ff0d2066aec5c630a3f1fa94a6](https://github.com/Justus42/matmul-rank-n2m/commit/75dfb4956546d5ff0d2066aec5c630a3f1fa94a6). Die Lesung verwendet den Auftrag, CLAUDE.md, §2.1 des Entwurfs, die im Auftrag gegebenen Vorarbeiten S1 und S2 sowie das arXiv-Original. Die Leseausschlüsse wurden eingehalten. [Auftrag](auftrag-sol-drittlesung-stapleton-plus-zwei.md) · [Entwurf](antigravity-stapleton-potential.md)

| Frage | Urteil der Lesung |
| --- | --- |
| 1. (KD) und der elementare Streifen | **Trägt mit Reparatur.** Das Lemma trägt. In §2.1.3 Punkt 1 braucht die Fallrechnung Ergänzungen bei $d=5$ und beim elementaren Ausschluss für $d=4$. |
| 2. (K-DG), Schlupf und Reichweite | **Trägt mit Reparatur.** Satzanwendung, Blöcke, Schlupfschranke und beide Formeln für $m_0$ tragen. Für die formulierte Reichweite sind die Zweigwahl bei $d=4$ und die Anwendung der S2-Filter bei $a>d$ zu begründen. |
| 3. $\langle4,4,5\rangle$ | **Trägt.** Die Orientierung $(n,p,m)=(4,4,5)$ erzwingt den Zweig $l<ad$. Die Schlupfrechnung bei $d=3$ und der Büschelschluss greifen bereits bei $m=5$. |

**Übernommen.** Aus S1 verwende ich die SN-Normalform, die Dualinklusion (5), die Dimensionsschranken (1), (2), (4), (7), (10), (11) und die Untergrenze (S+1). Aus S2 verwende ich (12+), (DG), (Q-out) und die stärkeren bereits behandelten Streifen. Insbesondere gelten hier $d=n-1$, $a=p-1$, $l=d+u+q$, $k\le d+u+(d-1)\delta$, $s=am-k$, $j=m+w$ und $B_*=l-aw$. Durch (S+1) genügt es, die Länge $r=(n+p)m+d$ auszuschließen. Bei dieser Länge ist $\sigma_w=w-(h-d^2)\ge\Delta\ge0$. [S1](chatgpt-stapleton-plus-eins.md) · [S2](chatgpt-stapleton-plus-zwei.md)

## 1. (KD)

**Hergeleitet, Eigenräume.** Auf $S=\operatorname{supp}D^\vee$ gruppiere ich die Koordinaten nach gleichen linearen Formen $x\mapsto(q_x)_t$. Für eine Klasse $S_\nu$ und jede andere Klasse $S_\mu$ gibt es ein $x$ mit verschiedenen Werten $c_\nu,c_\mu$. Der Operator $(\operatorname{diag}(q_x)-c_\mu\operatorname{Id})/(c_\nu-c_\mu)$ hat auf den beiden Klassen die Werte $1,0$. Das Produkt dieser Operatoren über alle $\mu\ne\nu$ ist die Projektion auf $S_\nu$. Bei $\Delta=0$ ist $D^\vee$ unter allen Faktoren invariant, also zerfällt es als direkte Summe der entsprechenden gemeinsamen Eigenräume. Die Konstruktion braucht über einem beliebigen Körper nur paarweise trennende Auswertungen. Jede Klasse hat eine von null verschiedene Auswertungsform $\tilde\ell_\nu$, weil $q_{x_0}=1$. Für $v$ aus dem Eigenraum ergibt die Brent-Identität
$$
((\widehat W^*)^{-1}v)(x\otimes y)
=\tilde\ell_\nu(x)\sum_{t\in S_\nu}v_t(D_y)_t.
$$
Für $v\ne0$ ist dies ein Rang-eins-Funktional, da $\widehat W^*$ injektiv ist. Jeder Block hat positives Gewicht $j_\nu=\dim(D^\vee\cap F^{S_\nu})$.

**Hergeleitet, Segre-Inzidenz.** Allgemeiner seien für ausgewählte Blöcke $C$ die Summe der Kodimensionen ihrer Verschwindungsräume in $X$ und $J$ die Summe der Blockdimensionen. Bei $C\le d$ und $J>w$ hat der projektivierte Schnitt der Verschwindungsräume über $\overline F$ Dimension mindestens $d-C$. Für jedes $[x]$ darin fallen $J$ der $j$ Gleichungen von $T(x)y=0$ weg. Der Kern hat Dimension mindestens $m-j+J=J-w$. Über der offenen Menge mit konstantem Rang hat das projektive Bündel mit Fasern $\mathbb P((\ker T(x))^{\oplus a})$ Dimension mindestens $d-C+a(J-w)-1$. Sein Abschluss liegt via Segre in der projektiven Menge zerlegbarer Tensoren, auf der $R^{\oplus a}$ verschwindet. Die $B_*$ Ergänzungsformen haben dort nach (SN) über $\overline F$ keinen gemeinsamen Nullpunkt. Der projektive Dimensionssatz gibt
$$
B_*\ge d-C+a(J-w),\qquad l\ge d-C+aJ.
$$

Bei $(KD)$ hat jede Klasse Kodimension $1$. Bei höchstens $d$ Klassen wähle ich alle $M$ Klassen. Dann ist $J=j>w$ und $l\ge d-M+aj\ge d+(a-1)j$. Bei mehr als $d$ Klassen wähle ich $d$ Klassen. Dann ist $J\ge d>w$ und $l\ge ad$. Das ergibt unter den Voraussetzungen des Lemmas $l\ge\min(ad,d+(a-1)j)$.

**Hergeleitet, Rand des Streifens.** Die kleinste zulässige Wahl ist $a=\lfloor d/2\rfloor+1$. Größere $a\le d$ sind durch S2 §4 abgedeckt. Für $d\ge5$ ergibt (12+) wie in S2 $u+q\le5$ und damit $l\le d+5<ad$. Der durch (DG) gewonnene Filter (P+ mit Schlupf) lautet
$$
\delta+(d-2)u+\tfrac{d-4}{2}q+\sigma_w\le D,\qquad D=d-a+1.
$$

- **Gerades $d\ge6$.** Hier ist $D=d/2<d-2$, also $u=0$. Dann ist $s\ge a(d+1)-[d+(d-1)D]=d+1$. Nach (Q-out) gilt
  $$
  2d+(d-1)d/2\ \le\ k+l\ \le\ 2d+(d-1)\delta+q\ \le\ 2d+(d-1)D.
  $$
  Da $(d-1)(d-4)/2>1$, erzwingt Gleichheit $q=\sigma_w=0$, $\delta=d/2$ und $k=d+(d-1)d/2$. Der Stern und (G+) geben zusammen $w=-d/2$ und $h=d^2-d/2$. Damit ist $\Delta=0$, $l=d$ und $j=m-d/2\ge d/2+1$. Beide Terme in (KD) sind größer als $d$.
- **Ungerades $d\ge5$.** Hier ist $a=D=(d+1)/2$. Für $d\ge7$ folgt $u=0$ aus $d-2>D$. Die in §2.1.3 Punkt 1 ausgelassene Ausnahme ist $d=5$, wo $d-2=D=3$. Falls dort $u=1$, erzwingt der Filter $\delta=q=\sigma_w=0$, also $k=6$ und $s\ge12$. Das widerspricht (10), das $k\ge9$ verlangt. Mit $u=0$ gilt $s\ge a(d+1)-[d+(d-1)D]=1$. (Q-out) liefert $\delta+q/(d-1)\ge d/2$. Bei $\sigma_w\ge1$ gibt der Filter dagegen $\delta+(d-4)q/2\le(d-1)/2$, was wegen $(d-4)/2\ge1/(d-1)$ unmöglich ist. Bei $\sigma_w=0$ gilt $\Delta=0$, und der Stern liefert $j\ge1+\delta+(d-2)q/2\ge1+d/2$, ganzzahlig also $j\ge(d+3)/2$. Damit ist $d+(a-1)j\ge d+8>l$ und zugleich $ad>l$, im Widerspruch zu (KD).

**Hergeleitet, $d=4$, $a=3$.** Der Verweis von §2.1.3 Punkt 1 auf Punkt 2 verwendet dort die Kneser-Schlupfschranke. Der elementare Ersatz ist wie folgt. Aus $8u+3\delta+2q\le16$ würde bei $l\ge12$ bereits $u=\delta=0$, $q=8$ folgen. Das ergäbe $k=4$, $s\ge11$ und widerspräche (10). Somit $l\le11$. (P+ mit Schlupf) ergibt $2u+\delta+\sigma_w\le2$, also $k\le4+u+3\delta\le10$ und $s\ge5$. Jetzt liefert (10) $k\ge7$, erzwingt $u=0$ und lässt $(\delta,\sigma_w)=(1,1),(1,0),(2,0)$ übrig. Bei $(1,1)$ ist $k=7$. (Q-out) verlangt $q\ge3$, der Stern gibt $w\ge q-2$ und (7) liefert $4+q\ge6+2w\ge2q+2$, also $q\le2$. Bei $\sigma_w=0$ gilt $\Delta=0$. Der Stern gibt $j\ge1+\delta+q$ und somit $4+2j>4+q=l$. Auch $ad=12>l$, im Widerspruch zu (KD).

## 2. (K-DG)

**Übernommen, Wortlaut.** Mirandola–Zémor, arXiv:1501.06419v2, S. 7, Theorem 3.3:

> Let $S,T\subseteq K^n$ be non-zero $K$-vector spaces. Then
> $$\dim ST\ge\dim S+\dim T-\dim\operatorname{St}(ST).$$

Abschnitt 2.2 setzt einen beliebigen Körper $K$ an. Der Produktraum ist der lineare Spann der koordinatenweisen Produkte. Abschnitt 2.3 definiert $\operatorname{St}(V)=\{x\in K^n:xV\subseteq V\}$. Der Schluss des Originalbeweises auf S. 9 behandelt den endlichen Grundkörper über $K(t)$ mit Lemma 2.9. In der Anwendung ist der Grundkörper des Satzes $F=K(z_1,\dots,z_a)$ und die Koordinatenzahl die Länge des jeweiligen Blocks. Beide Faktoren $\mathcal A_\nu,D_\nu$ sind von null verschieden. Sie haben sogar vollen Träger, da $\mathcal A_\nu$ die Blockeins enthält und der Block im Träger von $D^\vee$ liegt. [Original, §§2.2–3](https://arxiv.org/pdf/1501.06419v2)

**Hergeleitet, Blockzerlegung und Budget.** Auf $S=\operatorname{supp}D^\vee=\operatorname{supp}G$ ist der Stabilisator von $G=\mathcal A D^\vee$ eine unitale Unteralgebra von $F^S$. Die disjunkten Projektoren aus Lemma 2.7 partitionieren $S$, denn ihr Spann enthält $1_S$. Ihre Bilder sind die nichttrivialen Summanden $G_\nu=1_{I_\nu}G=\mathcal A_\nu D_\nu$. Ein lokaler Stabilisator erweitert sich durch null zum Stabilisator von $G$. Daher besteht er auf $I_\nu$ genau aus den Vielfachen der Blockeins. Satz 3.3 liefert $e_\nu:=\dim\mathcal A_\nu-1\le\dim G_\nu-\dim D_\nu$. Da die Projektionen zusammen $D^\vee$ injektiv abbilden, folgt $\sum_\nu e_\nu\le\Delta$.

Der Kern von $x\mapsto q_x|_{I_\nu}$ hat Kodimension $1+e_\nu$. Die Brent-Identität zeigt, dass alle Funktionale aus $G_\nu$ unter der Identifikation via $\widehat W^*$ dort auf $x\otimes Y$ verschwinden. Bei Gesamtkodimension höchstens $d$ liefert die Inzidenzrechnung mit allen $M$ Blöcken $l\ge d-M-\Delta+aj\ge d-\Delta+(a-1)j$. Sonst sei $r$ die längste Anfangsauswahl von Blöcken mit Kodimensionssumme höchstens $d$. Jeder Block kostet höchstens $1+\Delta\le d$. Der nächste Block überschreitet $d$, also $r+1+\sum_{i\le r+1}e_i\ge d+1$ und $r\ge d-\Delta$. Die gewählten Blöcke haben Gesamtgewicht mindestens $r>w$ und liefern $l\ge a(d-\Delta)$. Damit trägt das Minimum in (K-DG).

**Hergeleitet, Schlupf.** Angenommen $\sigma_w<d-l/a$. Dann gilt $0\le\Delta\le\sigma_w\le d-1$, $w\le l/a<d-\sigma_w$ und $l<a(d-\sigma_w)$. Für $d\ge4$, $a\ge2$, $m\ge d+1$ liefert der Stern
$$
j\ge1+(d-1)u+\delta+\tfrac{d-2}{2}q+\sigma_w.
$$
Daher ist $j\ge1$ und
$$
d-\sigma_w+(a-1)j-l
\ge(a-1)+(a-2)\sigma_w+[(a-1)(d-1)-1]u+(a-1)\delta+
[(a-1)\tfrac{d-2}{2}-1]q>0.
$$
Die Koeffizienten sind nichtnegativ und $a-1\ge1$. Somit sind beide Terme von (K-DG), auch mit $\sigma_w$ anstelle von $\Delta$, strikt größer als $l$. Es folgt $\sigma_w\ge d-l/a$.

**Hergeleitet, Reichweite.** In §2.1.2 und §2.1.3 Punkt 2 wird (G+) auch für $a>d$ benötigt, während S2 §2.3 seine Rechnung für $2\le a\le d$ formuliert. Die Rechnung erweitert sich direkt. Aus Stern und $\sigma_w\ge0$ folgt $w\ge-d$. Bei $w=-d$ wären $u=\delta=q=0$, also $k=d$ und $s=am-d\ge2$, im Widerspruch zu (10). Bei $l<ad$ ist folglich $1-d\le w\le d-1$. Für $w\le0$ erfüllt $v=1-w$ die Voraussetzungen von (DG) und liefert $l\ge d+a-1+w$. Für $w\ge0$ ergibt $v=1$ sogar $l\ge d+(a-1)(w+1)$. Daraus folgen (P+ mit Schlupf) und mit der Schlupfschranke
$$
\delta+(d-2-1/a)u+((d-4)/2-1/a)q\le d/a-a+1.
\tag{K-P+}
$$

Für $d=4,a=3$ muss in §2.1.3 Punkt 2 vor der ersten Anwendung von (10) im Zweig $l\ge12$ aus (12+) erst $k=4$ und damit $s\ge11$ ermittelt werden. Für die zweite Anwendung im Zweig $l<12$ liefert (P+ mit Schlupf) zuerst $k\le10$, also $s\ge5$. Beide Übergänge stehen in §1 dieser Lesung. Für $d=4,a\ge4$ ergibt (12+) $u+q\le\lfloor4(a+1)/(a-1)\rfloor\le6$, also $l\le10<4a$. Dann gibt (P+ mit Schlupf) $\sigma_w\le5-a\le1$, während die Kneser-Kette $\sigma_w\ge4-10/a\ge3/2$ verlangt. Dieser Teilfall fehlt in der Fallliste von Punkt 2.

Für $d\ge5,a\ge3$ gilt $6C-d(a+1)>0$ mit $C=a(d-2)/2-1$. Damit ist $u+q\le5$ und $l<ad$. Für $d<a(a-1)$ ist die rechte Seite von (K-P+) negativ und links sind alle Beiträge nichtnegativ. Für $d\ge a(a-1)$ erzwingt (K-P+) $u=0$ und $\delta\le\lfloor d/a-a+1\rfloor$. Wenn $a=2,d\ge7$, gilt ebenso $u+q\le5$ aus $6C-3d>0$. Bei $a=2,d=6$ wäre im Zweig $l\ge12$ wegen $9u+2\delta+3q\le18$ nur $u=\delta=0,q=6$ möglich, also $k=6$ und $s\ge8$, im Widerspruch zu (10). Für $a=2,d\ge6$ ist somit (K-P+) anwendbar und erzwingt $u=0$, $\delta\le\lfloor d/2\rfloor-1$.

In beiden Bereichen mit $u=0$ stellt die jeweilige Schwelle $am>d+(d-1)\lfloor d/a-a+1\rfloor\ge k$ sicher. Damit gilt $s>0$. Für $d\ge6$ in diesen Fällen ist $(d-1)((d-4)/2-1/a)\ge1$. (K-P+) liefert deshalb
$$
k+l\le2d+(d-1)\delta+q
\le2d+(d-1)(d/a-a+1)<Q_n-1,
$$
im Widerspruch zu (Q-out).

**Hergeleitet, Schwellen.** Für $a\ge3$ ist der kleinste ganzzahlige Wert mit $m\ge n$ und $am>d+(d-1)\max(0,\lfloor d/a-a+1\rfloor)$ genau das Maximum aus Punkt 2. Liegt $d<a(a-1)$, greift der direkte Widerspruch und das Maximum liefert $m_0=n$. Aus $n\le2p^2-6p+6$ folgt $d\le2a(a-1)+1$ und damit $\lfloor d/a-a+1\rfloor\le a-1$. Dann ist $d+(d-1)(a-1)<an$, also ebenfalls $m_0=n$. Bei $p=4$, $d\le14$ ist der ganzzahlige Term höchstens $2$, was $n\le15$ einschließt. Für $a=2$, $d\ge6$ ergibt die strikte Ungleichung $m_0=\lfloor[d+(d-1)(\lfloor d/2\rfloor-1)]/2\rfloor+1$. Sie impliziert $m_0\ge n$, da der Zähler mindestens $3d-2$ ist.

**Hergeleitet, Rechenprobe.** Das folgende Python-Programm vergleicht die Formel in drei Fällen mit einer Suche nach dem ersten $m\ge n$, für das jede aus (K-P+) erlaubte Schranke für $k$ kleiner als $am$ ist. Für diese Fälle wurde $u=0$ bereits hergeleitet und $q\le5$ gilt.

~~~python
from fractions import Fraction

for n, p in ((15, 4), (16, 4), (7, 3)):
    d, a = n - 1, p - 1
    delta_max = max(0, d // a - a + 1)
    k_max = d + (d - 1) * delta_max
    formula = max(n, k_max // a + 1)
    rhs = Fraction(d, a) - a + 1
    q_cost = Fraction(d - 4, 2) - Fraction(1, a)
    caps = [d + (d - 1) * delta for delta in range(d + 1)
            for q in range(6) if delta + q_cost * q <= rhs]
    scanned = next(m for m in range(n, n + max(caps) + 1)
                   if all(a * m > cap for cap in caps))
    assert max(caps) == k_max and scanned == formula
    print(n, p, delta_max, k_max, formula, scanned)
~~~

| $(n,p)$ | $\delta_{\max}$ | $k_{\max}$ | $m_0$ Formel | $m_0$ Suche |
| --- | ---: | ---: | ---: | ---: |
| $(15,4)$ | 2 | 40 | 15 | 15 |
| $(16,4)$ | 3 | 57 | 20 | 20 |
| $(7,3)$ | 2 | 16 | 9 | 9 |

**Offen in dieser Lesung** bleibt, ob sich die Schwellen für weitere Formate senken lassen. Die Rechnung bestimmt die Schwelle für den hier verwendeten Ausschluss über $s>0$.

## 3. $\langle4,4,5\rangle$

**Hergeleitet, Orientierung und Schlupf.** Bei $(n,p,m)=(4,4,5)$ ist $d=a=3$, $e=3$ und die auszuschließende Länge $r=43$. Hier erzwingt $l\le m+e=8<ad=9$ den Zweig $w\le2$. Aus $5u+3\delta+q/2\le12$ folgt $u+2\delta\le8$, also $k\le11$ und $s\ge4$. Damit gilt $k\ge5$ nach (10). Der Stern liefert
$$
j\ge 2+2u+\delta+\lceil q/2\rceil+\sigma_w,\qquad
3-\sigma_w+2j-l\ge4+3u+2\delta+\sigma_w+2\lceil q/2\rceil-q>0.
$$
Bei $\sigma_w<3-l/3$ wäre $0\le\Delta\le\sigma_w\le2$, $w\le l/3<3-\sigma_w$ und auch $l<3(3-\sigma_w)$. Also widersprächen beide Terme von (K-DG) dem angenommenen $l$. Das ist die eigene Schlupfrechnung bei $d=3$ in §2.1.3 Punkt 4. Sie gibt $\sigma_w\ge\lceil3-l/3\rceil\ge1$.

**Hergeleitet, Profil.** Bei $w\le-1$ müsste $2u+\delta+\lceil q/2\rceil+\sigma_w\le2$ gelten. Mit $k\ge5$ bliebe nur $(u,\delta,q,\sigma_w)=(0,1,0,1)$, das bei $l=3$ die Schlupfschranke verletzt. Also $w\ge0$. Aus (7) folgt $l\ge5+2w$. Die folgende Tabelle setzt $q=l-3-u$ und $k\ge5$ ein. Die Obergrenze für $2u+\delta+\lceil q/2\rceil$ entsteht aus dem Stern mit dem größten zulässigen $w$ und dem kleinsten zulässigen $\sigma_w$.

| $l$ | $w$ höchstens | $\sigma_w$ mindestens | Obergrenze | Kleinster Wert bei $k\ge5$ |
| --- | ---: | ---: | ---: | ---: |
| 5 | 0 | 2 | 1 | 2 |
| 6 | 0 | 1 | 2 | 3 |
| 7 | 1 | 1 | 3 | 3 |
| 8 | 1 | 1 | 3 | 4 |

Bei $l=7$ ist Gleichheit nur für $u=0$, $\delta=1$, $q=4$, $w=\sigma_w=1$ möglich. Es folgen $\rho=3$, $k=5$, $s=10$ und $h=9$.

**Übernommen und angewandt, Büschelschluss.** Hier sind die Voraussetzungen des in S1 §7.1 und §7.3 benutzten Büschels erfüllt. Es gibt drei Abbildungen $f_i$ mit maximalem Büschelrang $3$, $\dim\ker f_1=2$, $\delta=1$ und $q=4$. Der Schur-Schritt aus §7.1 ergibt die Gerade $T$ in der dreidimensionalen Ergänzung von $N=\ker f_1$. Beide Restabbildungen $C_2,C_3$ verschwinden auf $T$. Ihre Bildsumme hat Dimension $4$, also haben beide Rang $2$ und disjunkte Bilder. Nach Fortsetzung durch null auf $N$ haben beide Kern $M_0=T\oplus N$. Die Gleichheit $k=2d-1$ bei $s\ge2$ gibt aus S1 (10) und dem anschließenden Gleichheitsfall den gemeinsamen Spann der Rückkehrbilder in $U'$. Aus (11) modulo $I=\operatorname{im}f_1$ folgt $C_2G_1=C_3G_1=0$ und $C_2G_3=C_3G_2=0$. Somit liegen alle Rückkehrbilder in $M_0$, dessen Dimension $3$ kleiner als $\dim U'=5$ ist. Das schließt die Länge $43$ aus und liefert zusammen mit (S+1) die Untergrenze $44$ bei $m=5$ über jedem Körper. [S1, §§5.2 und 7](chatgpt-stapleton-plus-eins.md)
