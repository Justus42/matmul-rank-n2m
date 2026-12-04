Außerhalb der Stufen, ungeprüft, kein Status.

# C32 · m=11: Komponentenbudget im Nullüberschuss

## 0. Lesestand und Ergebnis

**hergeleitet (Prosa)** — Die reinen Zählfilter lassen nicht nur die ungeteilte Komponente übrig. Es gibt genau neun Komponentenverteilungen nach den unten explizit angegebenen skalaren Tests, drei ungeteilte und sechs geteilte. Die Liste ist eine vollständige Zahlenrestliste, keine Liste realisierter Verfahren. Insbesondere ist die volle Matrixbijektivität (31.11) zusammen mit der gemeinsamen Eingaberelation mehr als eine Anzahlbedingung. Für eine geteilte Verteilung wird unten sogar ein Y-seitiges lineares Modell der Gruppenbasis und des Überlappungsfilters angegeben. Die vollständige Ω-/Relationsmatrix wird dadurch nicht realisiert. Gemäß Abbruchregel wird kein neuer Angriff auf diese Struktur unternommen.

**übernommen (Quelle)** — Main beim Abruf: `40fe36a0d6fa34a48a6fd6f11d60e2c2a89c5ecc` (Stand nach dem bezeichneten Merge). Gelesen: `chatgpt-31-m11-nullueberschuss.md` (C31), insbesondere §§1.1–1.4 und 2.1–2.5; `chatgpt-30-m11-rohsteigungen.md` (C30), §§2.2–2.4; `chatgpt-29-m11-zweites-tupel.md` (C29), (29.14)–(29.16), §4 und die in C30/C31 ausgeschriebenen Rangidentitäten; `erkundung/astra-lage-8/m10-fall1.md` (A8); `erkundung/steigung-150-31/uebergabe-chatgpt.md` §7. C-Dateien relativ zu `erkundung/steigung-150-31/quadratisch/`. Die ausgeschlossenen Dateien wurden nicht aufgerufen. Derselbe Rahmen SC, FE, $2\ne0$. Kein Lean, keine Repository-Änderung. Die kleine Aufzählung verwendet nur die Python-Standardbibliothek.

## 1. Teil 1: exakte Zählfilter auf einer Komponente

### 1.1 Einzelkomponente und globale Zahlen

**übernommen (Quelle)** — C30 (30.15)–(30.22), C31 (31.4),(31.7),(31.11)–(31.14): Im Nullüberschuss $t=8,\epsilon_C=0$ sind alle Gruppen gesättigt, $k_\theta=\dim E_\theta\ge1$, $N_\theta=3k_\theta$. Die a-Fasern zerfallen nach den Steigungskomponenten. Setze $I_{\mathcal C}=\sum_{\theta\in\mathcal C}E_\theta$, $m=m_{\mathcal C}=\dim I_{\mathcal C}$ und $K=K_{\mathcal C}=\sum_{\theta\in\mathcal C}k_\theta$ (in §§1–3 bezeichnet m die Teilbreite, nicht immer elf). Es gilt $I_*=\bigoplus I_{\mathcal C}$, $\dim W^0_{\mathcal C}=3K/2$ und $\dim V_{\mathcal C}=2m-K$. Der Ω-Werteraum hat exakt Dimension $a_{\mathcal C}=\dim\Gamma^0 W^0_{\mathcal C}=3m-3K/2$. Die Kompression liefert eine Länge höchstens $3m+3K/2$.

**hergeleitet (Prosa)** — Die notwendige Einzelkomponentenzählung lautet damit

$$K\in 2\mathbb Z_{>0},\qquad m\le K<2m,\qquad a_{\mathcal C}=3m-\tfrac32 K>0.\tag{32.1}$$

**hergeleitet (Prosa)** — Die strenge Ungleichung ersetzt das zunächst nur schwache $K\le2m$. Bei Gleichheit wäre $V_{\mathcal C}=0$, also nach (31.13) auch $\Gamma^0W^0_{\mathcal C}=0$, entgegen der Injektivität von $\Gamma^0$ auf jedem nichtleeren Faserblock (C29 (29.7), C30 (30.18)). Ebenso folgt sie aus dem Teilmengenfilter unten. Aus der allgemeinen S2-Schranke (Übergabe §7, auch C31 §1.4) erhält man

$$3m+\tfrac32K\ge\left\lceil\frac{150m}{31}\right\rceil\quad\Longleftrightarrow\quad38m\le31K.\tag{32.2}$$

**hergeleitet (Prosa)** — Die Äquivalenz benutzt die Ganzzahligkeit der linken Länge; nach Multiplikation mit 62 ist sie $186m+93K\ge300m$, also $93K\ge114m$. Mit (32.1) folgt $\lfloor K/2\rfloor+1\le m\le\lfloor31K/38\rfloor$. Insbesondere ist K=2 unmöglich: Für $m=1$ würde der Graphrang verschwinden, für $m=2$ betrüge die komprimierte Länge 9 statt mindestens 10. Die kleinste Komponente ist somit (m,K)=(3,4). Es gibt höchstens drei Komponenten.

**hergeleitet (Prosa)** — Global setze $M=\sum_{\mathcal C}m_{\mathcal C}=\dim I_*$. Die Eingaben des Auftrags liefern

$$\sum K_{\mathcal C}=14,\qquad 7\le M\le11,\qquad \sum a_{\mathcal C}=3M-21\le12.\tag{32.3}$$

**hergeleitet (Prosa)** — Der letzte Ausdruck ist zugleich der gesamte Graphrang, weil die Ω-Werteräume nach (31.7) direkt sind und die Komponenten alle Y-Fasern umfassen. Es gibt außerdem die bereits in C30 §2.4 ausgeschriebene Ranggleichheit: Mit $j_\Omega=\dim J|\Omega$ gilt $3j_\Omega=\operatorname{rk}\Gamma^0+12$. Zusammen mit (30.22) folgt $j_\Omega=M-3$. Da $J\subseteq K'$ und $\dim K'|\Omega=\operatorname{rk}\Gamma^0$, erhält man den rein dimensionalen Zusatz

$$M-3\le 3M-21,\qquad\boxed{9\le M\le11}.\tag{32.4}$$

**hergeleitet (Prosa)** — Das ist keine neue Strukturannahme. M=8, K=14 wäre nach (32.1)–(32.3) noch möglich, verlangte aber $j_\Omega=5$ in einem dreidimensionalen Graphbild. Diese eine Zahlenverteilung entfällt. Bei M=9 bleibt die Gleichheitslage $J|\Omega=K'|\Omega$ (beide Dimension sechs). Ein weitergehender Schluss aus der Invarianz dieser Gleichheitslage wäre ein Strukturargument, das hier nicht verfolgt wird.

### 1.2 Alle Gruppenteilmengen: Rang- und Kapazitätsfilter

**übernommen (Quelle)** — C30 (30.13)–(30.20): Für jede Gruppe θ, jeden Punkt P und jede nichtleere Teilmenge S von Gruppen einer Komponente setze $n_{\theta P}=|Y_\theta\cap Y_P|$, $K_S=\sum_{\theta\in S}k_\theta$, $e_S=\dim\sum_{\theta\in S}E_\theta$, $n_{S,P}=\sum_{\theta\in S}n_{\theta P}$. Es gelten $\sum_Pn_{\theta P}=3k_\theta$, $\sum_\theta n_{\theta P}=2d_P$ und

$$\begin{aligned}
0\le n_{\theta P}&\le\min(k_\theta,d_P),\qquad \sum_{P\in L}n_{\theta P}\le2k_\theta\quad\text{für jede Gerade }L,\\
b_{S,P}&=\min(d_P,\lfloor n_{S,P}/2\rfloor,n_{S,P}-\max_{\theta\in S}n_{\theta P}),\\
3(K_S-e_S)&\le\sum_P b_{S,P}-\max_P b_{S,P}.
\end{aligned}\tag{32.5}$$

**hergeleitet (Prosa)** — Die letzte Bedingung muss für alle Teilmengen gelten, nicht nur für ganze Komponenten. Bei positiver linker Seite ist der abgezogene Maximalterm mindestens eins. Ferner $\sum_P b_{S,P}\le\lfloor3K_S/2\rfloor$. Daraus folgt $2e_S>K_S$ für jede nichtleere S: Bei K_S gerade widerspricht Gleichheit dem Abzug eins, bei K_S ungerade folgt die strenge Ungleichung aus Ganzzahligkeit und der Schranke. Ist die linke Seite null, gilt sie ohnehin. Mit der Injektivität der rechten Gruppenkerne (C30 (30.2),(30.5)) kommt die konkrete Bedingung hinzu, dass $\sum_\theta(-v_\theta,s_\theta)\otimes e_\theta=0$ für $e_\theta\in E_\theta$ nur die Nulllösung besitzt. Insbesondere können drei verschiedene E-Räume keine gemeinsame Nichtnulllinie besitzen (drei Zweiervektoren wären abhängig). Die Rangungleichung für die ganze Teilmenge allein ersetzt diesen gewichteten Injektivitätstest nicht.

**hergeleitet (Prosa)** — Für S={θ,φ} ist die linke Seite $3\dim(E_\theta\cap E_\phi)$, rechts steht die Summe der lokalen Minima abzüglich ihres Maximums. Deshalb darf sogar kein Nichtnullraum $E_\theta$ in einem anderen $E_\phi$ enthalten sein: Die Summe der Minima ist höchstens $3k_\theta$, ein positiver Schnitt verlangt einen positiven Maximalterm. Das schließt jede Zweiergruppe aus gleichen Linien aus und verallgemeinert die ausdrücklich in C30 (30.20) genannte Gleichheitsobstruktion. Es ist aber keine paarweise Disjunktheit aller E-Räume hergeleitet.

### 1.3 Was die Gruppenbasis zusätzlich quantitativ erzwingt

**hergeleitet (Prosa)** — Auf jeder Faser hat die lokale Wurzel-Auswertung in (31.11) die invertierbare Matrix mit Zeilen $[s_\theta G_y\mid v_\theta G_y]$. Die Zeilen zu einer festen Steigung müssen daher schon als Zeilen $G_y$ unabhängig sein: Sie besitzen denselben Zweierfaktor $(s_\theta,v_\theta)$. Somit hat die Restriktion $W_P^0\to F^{Y_\theta\cap Y_P}$ Rang exakt $n_{\theta P}$. Über die Komponente summiert ist die Restriktion auf die θ-Gruppe surjektiv von Rang $3k_\theta$. Die quadratische Matrix X(θ) auf $I_{\mathcal C}$ besitzt Kern genau $E_\theta$ (C30 §1.2); ihr Bild ist auf der Komponente getragen (C31 §2.3) und verschwindet auf der θ-Gruppe. Damit folgt der zusätzliche reine Rangfilter

$$m-k_\theta\le\dim W^0_{\mathcal C}-3k_\theta=\tfrac32K-3k_\theta,
\qquad\boxed{k_\theta\le\left\lfloor\frac{3K/2-m}{2}\right\rfloor}.\tag{32.6}$$

**hergeleitet (Prosa)** — Zusammen mit $m>K/2$ gilt insbesondere $k_\theta<K/2$. Somit hat jede Komponente mindestens drei Gruppen. Die Fasergröße erfüllt $d_P\le a_{\mathcal C}$ nach der lokalen Graphinjektivität und (31.13); die Summation in (32.5) mit S gleich der ganzen Komponente liefert genau dieselbe Schranke $\max d_P\le3m-3K/2$. Diese Zählung verwendet keine Annahme über eine vollständig gute Zeile. Die zusätzliche Obergrenze (29.8) von C29 bleibt daneben gültig; ohne die Auswertungen $\mathscr R(P)$ kann sie nicht als genauere gruppenabhängige Zahl ersetzt werden.

**hergeleitet (Prosa)** — Für eine Gruppe θ besteht der Block von $\mathrm{ev}\,\mathcal B$ aus den $3k_\theta$ Zeilen $P_y\otimes r_y$ mit $r_y$ einem Funktional auf $E_\theta$, bis auf nichtnullige Faktoren (C31 §2.2; C30 §2.2). Die Zeilen müssen eine Basis sein. Insbesondere gelten (32.5), der volle Rang $3k_\theta$ und die Nichtkollinearität. Bei $k_\theta=1$ ist jede Gruppe auf genau drei verschiedenen nichtkollinearen Punkten. Die vier Gruppen des Typs (m,K)=(3,4) müssen alle k=1 haben, weil (32.6) dort höchstens eins liefert. Bei den übrigen Typen sind größere k nicht grundsätzlich ausgeschlossen.

**offen** — Die Zahlen $(m,K,k_\theta)$ bestimmen weder $e_S$ noch die Verteilung $n_{\theta P}$ noch den Rang der gekoppelten lokalen Polynommatrix. Ein wörtlicher Test der vollen Bijektivität von $\mathcal B$ und ihrer Herkunft aus X benötigt diese zusätzlichen Daten. Insbesondere müssen die dividierten Spalten $D_\theta(s,v)(sL_{\theta,0}+vL_{\theta,1})$ auf jeder Faser dieselben linearen Eingaberelationen erfüllen wie die $E_\theta$: Für jede Relation $\sum e_\theta=0$ muss ihre Summe identisch null sein. Das ist die in C31 §1.2 ausgenutzte Bedingung und nicht eine weitere Summenungleichung. Eine Aufzählung bloßer k-Werte darf sie nicht als automatisch erfüllt behandeln. Im Folgenden wird deshalb die vollständige Liste für die *Zählbedingungen* ermittelt, mit expliziter Prüfung aller Teilmengen und separatem Hinweis auf diesen Matrixrest.

## 2. Ausgeführte Aufzählung

**hergeleitet (Prosa)** — Die Typenliste wird aus (32.1),(32.2) durch Schleifen über gerade K und positive m gebildet. Da K mindestens vier ist, genügen ein, zwei oder drei Komponenten; Kombinationen mit Wiederholung erfassen jede ungeordnete Verteilung genau einmal. Die globale Bedingung (32.4) streicht M=8. Die Spalte A in der Ausgabe ist $\sum a_{\mathcal C}$.

**hergeleitet (Prosa)** — Um die allseitigen *skalaren* Gruppenfilter nicht nur auf der ganzen Komponente zu testen, wählen wir für jeden Typ K verschiedene Eingabelinien in allgemeiner linearer Lage in Dimension m über $\mathbb Q$. Konkret $e_i=(1,x_i,\ldots,x_i^{m-1})^t$ mit verschiedenen positiven rationalen x_i, $k_i=1$, Steigungen $[1:x_i^m]$. Dann $e_S=\min(m,|S|)$, und die gewichteten rechten Kerne sind unabhängig: Bis auf Vorzeichen liefert die Stapelmatrix der beiden Zweierblöcke die Vandermonde-Zeilen der Grade 0 bis $2m-1$, Rang K. Alle Teilmengen erfüllen somit auch den gewichteten Injektivitätstest. Für die Zählung der Punkte nimmt man einen K-Zyklus und die K/2 gegenüberliegenden Kanten als Matching. Zwei disjunkte Zykluskanten werden zu einem vierstelligen Punkt zusammengefasst; alle anderen Punkte sind zweistellig. Dadurch bleibt die Komponente zusammenhängend, jede Gruppe hat genau drei Punkte, und $d_P\in\{1,2\}$. Die Punkte kann man für den Geraden-Zähltest auf die rationale Momentkurve $(1,x,x^2)$ mit verschiedenen x setzen: Jede Dreierdeterminante ist eine nichtnullige Vandermonde-Determinante. Damit trifft keine Gerade mehr als zwei Punkte. Das ist eine Zählkonfiguration und insbesondere nicht der in C31 ausgeschlossene Spezialfall ausschließlich eindimensionaler Fasern.

**hergeleitet (Prosa)** — Für diese Inzidenzen ist $b_{S,P}=\lfloor n_{S,P}/2\rfloor$, weil alle n_{θP} eins oder null sind. Die Schleife über die nichtleeren Bitmasken kontrolliert (32.5) tatsächlich für jede Teilmenge. Zusätzlich werden die lokalen Kapazitäten, die Summen und (32.6) getestet. Der Grund, weshalb man bei der komponentenweisen Prüfung stehen bleiben darf: Für eine Teilmenge über mehrere Komponenten addieren sich die linken Seiten und die Summen der b; der Maximalterm des gesamten Systems ist höchstens die Summe der Maximalterme der Einzelkomponenten. Diese Prüfung ist exakt für die skalaren Tests, aber kein Test der gemeinsamen X-Polynomspalten. Gerade für eine allgemeine Lage der Eingabelinien können solche Spalten scheitern, wenn eine zweistellige Faser zu viele unabhängige Eingaberelationen sieht. Dieses Problem wird nicht durch die Ausgabe `Zaehltest=True` ausgeschlossen.

**hergeleitet (Prosa)** — Ausgeführter Befehl: `python /mnt/data/c32_zaehlung.py`. Vollständiger Quellcode (Standardbibliothek):

```python
from itertools import combinations_with_replacement

def ceil150(m):
    return (150*m+30)//31

def types():
    return [(m,K) for K in range(2,15,2) for m in range(1,12)
            if m <= K < 2*m and 3*m+3*K//2 >= ceil150(m)]

def decomps(T):
    for n in range(1,4): # K>=4, total K=14
        for row in combinations_with_replacement(T,n):
            M=sum(m for m,K in row)
            A=sum(3*m-3*K//2 for m,K in row)
            if sum(K for m,K in row)==14 and 7<=M<=11 and A<=12:
                yield row,M,A

def count_test(m,K):
    # all k_i=1, generic input-line subset ranks min(m,|S|)
    edges=[(i,(i+1)%K) for i in range(K)]
    edges += [(i,i+K//2) for i in range(K//2)]
    # merge two disjoint cycle edges, to avoid the excluded all-d=1 case
    points=[(0,1,2,3)]+[p for i,p in enumerate(edges) if i not in (0,2)]
    assert all(len(set(p))==len(p) and len(p) in (2,4) for p in points)
    assert all(sum(i in p for p in points)==3 for i in range(K))
    assert sum(len(p)//2 for p in points)==3*K//2
    assert max(len(p)//2 for p in points)<=3*m-3*K//2
    assert 1<=min(m-1,(3*K//2-m)//2,(K-1)//2)
    # (30.19) for every nonempty subset of groups
    for mask in range(1,1<<K):
        s=mask.bit_count()
        b=[sum((mask>>i)&1 for i in p)//2 for p in points]
        if 3*(s-min(s,m))>sum(b)-max(b):
            return False
    return True

T=types()
print('Typen (m,K):',T)
rows=list(decomps(T))
print('Vor globaler Graphranggrenze:',len(rows))
for row,M,A in rows:
    if M<9:
        print('entfaellt:',row,'M=',M,'A=',A)
print('Nach globaler Graphranggrenze:')
for row,M,A in rows:
    if M>=9:
        print(row,'M=',M,'A=',A,'Zaehltest=',all(count_test(m,K) for m,K in row))
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
Typen (m,K): [(3, 4), (4, 6), (5, 8), (6, 8), (6, 10), (7, 10), (8, 10), (7, 12), (8, 12), (9, 12), (8, 14), (9, 14), (10, 14), (11, 14)]
Vor globaler Graphranggrenze: 10
entfaellt: ((8, 14),) M= 8 A= 3
Nach globaler Graphranggrenze:
((9, 14),) M= 9 A= 6 Zaehltest= True
((10, 14),) M= 10 A= 9 Zaehltest= True
((11, 14),) M= 11 A= 12 Zaehltest= True
((3, 4), (6, 10)) M= 9 A= 6 Zaehltest= True
((3, 4), (7, 10)) M= 10 A= 9 Zaehltest= True
((3, 4), (8, 10)) M= 11 A= 12 Zaehltest= True
((4, 6), (5, 8)) M= 9 A= 6 Zaehltest= True
((4, 6), (6, 8)) M= 10 A= 9 Zaehltest= True
((3, 4), (3, 4), (4, 6)) M= 10 A= 9 Zaehltest= True
```

**hergeleitet (Prosa)** — Alle neun Verteilungen erfüllen (32.1)–(32.4), und für jede existiert nach der ausgeführten Rechnung eine Inzidenz-/Rangzahlkonfiguration, welche (32.5)–(32.6) erfüllt. Insbesondere ist die gewünschte Folgerung „nur K=14“ kein Schluss aus diesen skalaren Filtern. Bei jeder Verteilung müssen die einzelnen Räume und der Graph noch die linearen Identitäten von C31 und die gemischte Matrix von C29 gleichzeitig erfüllen. Die folgende kurze Gegenrechnung zeigt zusätzlich, dass die geteilte Lage nicht schon an der Y-seitigen Gruppenbasis scheitern muss.

## 3. Ein genauer Y-seitiger Test für eine geteilte Verteilung

**hergeleitet (Prosa)** — Zur Trennung zwischen Zahlen und Matrixbedingungen betrachte die Verteilung $(3,4)+(3,4)+(4,6)$. Die folgende Konstruktion betrifft allein die in (31.11) vorkommende Gruppenbasis, den gemeinsamen Eingaberaum und die Y-seitigen Überlappungen. Sie benutzt rationale Zahlen und ist kein Ω-Modell. Für den Typ (3,4) wähle vier Gruppen mit Steigungen $\theta_i=[1:i]$, Eingabelinien die Bilder der vier Koordinatenvektoren in $\mathbb Q^4/D$, $D=F(1,1,1,1)$. Ein Punkt enthält alle vier Gruppen (d=2); die vier weiteren Punkte sind die vier Kanten eines 4-Zyklus (d=1). Jede Gruppe trifft genau drei Punkte. Für (4,6) wähle sechs Gruppen, $D=\langle(1,1,1,0,0,0),(0,0,0,1,1,1)\rangle\subset\mathbb Q^6$, Eingabelinien in $\mathbb Q^6/D$. Ein Punkt enthält alle sechs Gruppen (d=3); die übrigen sechs Punkte sind die Kanten der beiden Dreiecke auf den disjunkten Dreiermengen. Auch hier trifft jede Gruppe genau drei Punkte; die zentrale Faser verbindet die Gruppen. Steigungen können über die Komponenten hinweg verschieden gewählt werden (z.B. disjunkte positive ganzzahlige Intervalle). Alle Punkte werden verschieden und ohne drei kollineare gewählt.

**hergeleitet (Prosa)** — An einem zweistelligen Punkt sei der Rohraum $W_P^0$ durch $(1,1)^t$ erzeugt. Am vierstelligen Punkt nehme die beiden Spalten $1,\lambda^2$ mit $\lambda=(i)$. Die Paarmatrix $[G,\operatorname{diag}(\lambda)G]$ hat, bis auf Spaltenreihenfolge, die Vandermonde-Spalten $1,\lambda,\lambda^2,\lambda^3$, also vollen Rang. Am sechsstelligen Punkt seien die drei Spalten die beiden Indikatoren der Dreiermengen und $\lambda^2$. Die Paarmatrix ist ebenfalls invertierbar: Die vier Spalten aus den Indikatoren und ihren λ-Multiplikationen geben auf jeder Dreiermenge die linearen Polynome. Modulo diesen vier Spalten haben $\lambda^2,\lambda^3$ je einen Restkoeffizienten pro Dreiermenge. Deren Zweiermatrix ist, nach Wahl von $\lambda^2$ als Restbasis, $\begin{pmatrix}1&\sum_{i\in T_1}\lambda_i\\1&\sum_{i\in T_2}\lambda_i\end{pmatrix}$; für $1,2,3,4,5,6$ ist die Determinante $15-6=9\ne0$ über Q. Also ist die lokale Wurzelmatrix der Gruppenbasis invertierbar. Die lokalen W-Räume enthalten die jeweilige Restriktion von D. Umgekehrt erzwingen die Paarpunkte genau die Konstantheit längs des Zyklus bzw. längs jedes Dreiecks; der gemeinsame Raum der Relationen ist daher D.

**hergeleitet (Prosa)** — Zur exakten Kompatibilität der X-Spalten verwende an einem Punkt mit lokaler Indexmenge A die invertierbare Matrix $E=[G,\operatorname{diag}(\lambda)G]$. Sei $Z_i(s,v)=s z_{i,0}+v z_{i,1}$ die Vektorform, deren gestapelte Koeffizientenspalte $E^{-1}\mathbf e_i$ ist. Setze $D_i=v-\lambda_i s$, $X_i=D_i Z_i$ (an nichtgetroffenen Punkten X_i=0). Wie in C31 §2.4 liegt jede Spalte im lokalen Quadrikraum. Der Kern der quadratischen Koeffizientenmatrix ist genau der Spaltenraum G: Aus $\sum_i a_i X_i=0$ folgt am höchsten Koeffizienten $Z_1 a=0$, also $a=G u$. Umgekehrt gilt für $a=G u$ wegen der Definition von E $Z_0a=u,Z_1a=0,Z_0\operatorname{diag}(\lambda)a=0,Z_1\operatorname{diag}(\lambda)a=u$, so dass alle drei Koeffizienten von $\sum a_iD_iZ_i$ null sind. Der globale Kern ist folglich D und die Spalten steigen zum gemeinsamen Eingaberaum ab. Die generische Auswertung der lokalen Quadriken ist nach (29.14) injektiv. Die Wurzel-Auswertung der dividierten Spalten ist genau die jeweilige Koordinatenspalte. Somit ist (31.11) wirklich bijektiv: Auf jeder Steigungsgruppe entsteht die invertierbare Dreipunktmatrix (drei nichtkollineare Punkte). Dies ist stärker als die bloße Dimensionsgleichheit von Quelle und Ziel.

**hergeleitet (Prosa)** — Die Überlappungsrechnung lässt sich hier auch ohne allgemeine Lage ausführen. In der Viererkomponente ist $K_S-e_S$ genau eins für die ganze Gruppe und sonst null; bei der ganzen Gruppe ist die rechte Seite von (30.19) $6-2=4\ge3$. In der Sechserkomponente ist $K_S-e_S$ die Zahl der vollständig enthaltenen Dreiermengen. Eine solche Dreiermenge allein gibt rechts $3+1-1=3$; beide zusammen ergeben $9-3=6$. Hinzufügen von Gruppen kann die rechte Seite nicht verringern, da Summe minus Maximum komponentenweise monoton ist. Damit gelten alle Teilmengenfilter, auch über die drei Komponenten hinweg. Die gewichtete Kerneingabe ist direkt: D enthält nur die jeweils konstanten Tupel der Zyklen-/Dreiermengen, und eine nichtnullige solche Konstante kann nach Multiplikation mit paarweise verschiedenen λ nicht wieder konstant sein.

**hergeleitet (Prosa)** — Auch die lokale Injektivität des Y-Ausgabekerns lässt sich in diesem Modell kontrollieren. Wähle die drei Ausgabespalten je Gruppe als duale Punktbasis auf den drei getroffenen Punkten, jeweils tensoriert mit der Eingabelinie (die Wurzelwerte in der obigen Normierung sind eins). Dann hat die ganze Y-Ausgabe die Spanne $F^3\otimes I_{\mathcal C}$ und Kern vom Rang $3(K-m)$. Für eine Relation in D und einen linken Vektor x hat ihr Ausgabekernvektor auf P die Koordinaten $P(x)$ mal die Restriktion der Relation; er gehört daher zu $W_P^0$. Solche Vektoren erzeugen den gesamten Y-Ausgabekern, also ist dieser in W^0 enthalten. Auf einem Paarpunkt sind die zwei Eingabelinien unabhängig, also ist die Y-Ausgabe dort injektiv. Am zentralen Punkt würde ein Kernvektor wegen der konstanten Relationen verlangen, dass die mit den Stellenkoeffizienten multiplizierten dualen Punktvektoren innerhalb der jeweiligen Vierer- bzw. Dreiermenge übereinstimmen. Diese dualen Vektoren sind nicht proportional: Sie annullieren jeweils die beiden anderen Punkte des betreffenden Gruppenträgers, und die Paare dieser anderen Punkte sind verschieden; es sind keine drei Punkte kollinear. Also ist auch hier die Restriktion injektiv. Man kann den Y-Ausgabekern als Kern eines Graphoperators wählen, dessen Bild je Komponente Dimension $3m-3K/2=3$ hat und dessen Einschränkung auf jede Faser injektiv ist. Die drei Bilder werden in einem abstrakten zwölfdimensionalen Raum direkt gewählt. Das erfüllt die entsprechenden Y-seitigen Ränge und Überlappungen, nicht aber beanspruchtermaßen eine rohe Paarmatrix auf Ω.

**offen** — Somit gibt es für die Verteilung $(3,4),(3,4),(4,6)$ eine tatsächliche Y-seitige Gruppenbasis mit kompatiblen Eingaberelationen und den genannten Überlappungen; die Zahlenrestliste ist nicht bloß ein Artefakt einer unmöglichen Gruppenbasis in jedem geteilten Fall. Die entscheidende noch fehlende Struktur ist die volle diagonale Ω-Kopplung (31.12), zusammen mit (29.3)–(29.16). Insbesondere wird kein vollständiges Modell des Tupels behauptet, und für die übrigen acht Zahlenverteilungen wird hier keine vollständige Matrixfeasibilität beansprucht. Eine exakte Entscheidung ihrer Matrixbedingungen wäre mehr als die verlangte Zählung. Gemäß Abbruchregel keine weiteren Strukturherleitungen.

## 4. Teil 2: m=10, Fall 1

**übernommen (Quelle)** — A8 liefert bei m=10,r=49 $|Y|=38$, $|\Omega|=11$, $t=8$ oder9, und die volle direkte Summe der rechten Gruppenkerne mit $\sum k_\theta=20-t$. Der Überschuss beträgt $38-3(20-t)$, also zwei bei t=8 bzw. fünf bei t=9. Die volle Paarabbildung auf V^3 ist surjektiv und besitzt Kern der Dimension $3t-22$ (die C16-Rangrechnung wird in C30 und C29 §2.1 entsprechend benutzt). Der Y-Graph hat Dimension 19, U=0. [A8; C31 §§1.3,2.2–2.3; C29 §2.1 und C30 §1.1, entsprechend den m=10-Zahlen.]

**hergeleitet (Prosa)** — Die Kompression mittels Auswahl unabhängiger Ω-Koordinaten aus C31 §1.3 ist für eine abgeschlossene **gesättigte** Komponente weiterhin zulässig: Alle ihre Y-Ausgaben liegen in $F^3\otimes I_{\mathcal C}$; die rechte Eingabe hat auf anderen Y-Komponenten keinen Träger, wie in C31 §2.3 aus der lokalen Wurzel-Auswertung folgt. Dieser Trägerschluss selbst braucht keine globale Sättigung. Die Gruppenbasis ist auf dieser vollständig gesättigten Komponente bijektiv. Die volle Paarabbildung ist nun allerdings nicht injektiv. Setze $\nu_{\mathcal C}=\dim\ker(\mathcal L_{\rm roh}|_{V_{\mathcal C}^3})$. Die Gleichung (31.12) auf dieser Komponente liefert

$$2a_{\mathcal C}=3(2m_{\mathcal C}-K_{\mathcal C})-\nu_{\mathcal C},\qquad
r_{\mathcal C}^{\rm kompr}=3K_{\mathcal C}+a_{\mathcal C}=3m_{\mathcal C}+\tfrac32K_{\mathcal C}-\tfrac12\nu_{\mathcal C}.\tag{32.7}$$

**hergeleitet (Prosa)** — Dies ist eine Länge, die mit der Koordinatenkompression erreicht oder durch Weglassen von Nulltermen noch unterschritten werden kann; keine Aussage über den minimalen Tensorrang. Der Korrekturterm ist nichtnegativ und höchstens $3t-22$ in der jeweiligen Komponente. Die Formel (31.14) ohne Korrektur ist deshalb hier allenfalls eine obere Schranke für gesättigte Komponenten, nicht die exakte Kompressionszahl. Für nichtgesättigte Gruppen folgt (30.15) nicht, und die Ausgabespalten können außerhalb des betreffenden Eingaberaumes liegen.

**hergeleitet (Prosa)** — Die ungeteilte m=10-Komponente, welche alle Y-Stellen enthält, ist zwingend nicht vollständig gesättigt: 38 ist nicht durch drei teilbar. Ihre Gruppenbasis hat Quelle der Dimension 36 bzw.33, Ziel $W^0\oplus W^0$ der Dimension38. Die Lücke beträgt exakt zwei bzw. fünf. Damit fehlt der entscheidende Surjektivitätsschritt in (31.12)–(31.13); zusätzlich fehlen die gesättigte Ausgabespanne auf den überschüssigen Gruppen und die Injektivität der Paarabbildung. Aus A8 folgt zwar die volle rechte Kernzerlegung, aber nicht diese stärkeren Eigenschaften. Für die ungeteilte Komponente ist daher weder (31.14) noch (32.7) als Gleichheit verfügbar. Falls ihr Eingaberaum die gesamten zehn Dimensionen umfasst, ist der Ω-Werteraum durch T7 und $Z=F^\Omega$ bereits elfdimensional, und die gewöhnliche Koordinatenkompression lässt die Länge $38+11=49$ unverändert. Ohne diese volle Eingabedimension folgt auch dieser konkrete Rang für die eingeschränkte Eingabe nicht automatisch. Kein zusätzlicher m=10-Ausschluss.

## 5. Status und Quellen

**übernommen (Quelle)** — C31 §§1.2–1.4 (31.4),(31.7), §§2.1–2.3 (31.8)–(31.14), §2.4 (31.15)–(31.17); C30 §§1.2–1.3 (rechte Gruppenkerne), §§2.2–2.4 (30.15)–(30.22), insbesondere $3j_\Omega=\operatorname{rk}\Gamma^0+12$; C29 (29.7),(29.8),(29.14)–(29.16), §4 (t=8, volle Paarmatrix); A8 vollständig, besonders die rechte Kerndimension und der positive Überschuss; Übergabe §7 (S2 und allgemeine Ranguntergrenze). Lesestand in §0. Kein Lean, keine Repository-Änderung, keine vollständige Feldsuche.

**offen** — Die neun folgenden Zeilen sind die vollständige ungeordnete Restliste der tatsächlich ausgeführten Zähltests. Alle haben mindestens ein passendes Gruppenzahlenprofil (Abschnitt 2); eine geteilte Zeile hat zusätzlich das Y-seitige Modell aus §3. Die Spalte „Nächster Test“ benennt die noch fehlende Struktur und keine weitere durchgeführte Herleitung. Die fünf allgemeinen Ranghaushalte aus C29 §4 werden durch diese Zählung nicht getrennt. Es wird hier aufgehört, weil der nächste Schritt gerade ein neues Strukturargument erfordert.

| Marke | Komponenten (m,K) | M | Ω-Dimensionen je Komponente | Kompressionslängen | Nächster Test |
|---|---|---:|---|---|---|
| offen | (9,14) | 9 | 6 | 48 | Gleichheitslage $J|\Omega=K'|\Omega$ (32.4) mit der Modul-/FE-Struktur koppeln. |
| offen | (10,14) | 10 | 9 | 51 | Gemeinsame X-Relationen und volle Ω-Kopplung bei drei fehlenden Graphdimensionen. |
| offen | (11,14) | 11 | 12 | 54 | Kompression erreicht die S2-Aufrundung; die ungeteilte gemischte Matrix muss einen neuen Widerspruch liefern. |
| offen | (3,4)+(6,10) | 9 | 3,3 | 15,33 | Gleichheitslage aus (32.4), zusätzlich (31.12) für den Ω-Block der Rangzahl drei bei K=10. |
| offen | (3,4)+(7,10) | 10 | 3,6 | 15,36 | Gemeinsame Gruppenrelationen der K=10-Komponente und deren Ω-Bild in (31.12). |
| offen | (3,4)+(8,10) | 11 | 3,9 | 15,39 | Beide Teilverfahren erreichen ihre S2-Aufrundung; direkte Ω-Kopplung bei vollem I_* müsste zusätzliche Information liefern. |
| offen | (4,6)+(5,8) | 9 | 3,3 | 21,27 | Gleichheitslage aus (32.4), zusätzlich (31.12) für K=8 bei Ω-Rang drei. |
| offen | (4,6)+(6,8) | 10 | 3,6 | 21,30 | Komponente (6,8) erreicht die S2-Aufrundung; Kopplung der beiden Ω-Bilder fehlt. |
| offen | (3,4)+(3,4)+(4,6) | 10 | 3,3,3 | 15,15,21 | Y-seitige Gruppenbasis in §3 möglich; volle rohe Ω-Paarmatrix und gemischte Relationsmatrix fehlen. |
