Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,5⟩: Sternprofile und Grenze des gemeinsamen Kerns

## 0. Ergebnis und Abbruch

**[hergeleitet]** Bei hypothetischer Länge 31 lassen Yangs Gleichung (1) und die verschärfte Sternabschätzung einschließlich δ genau **neun ganzzahlige Profile** $(\rho,l,h,\delta)$ zu. Acht bleiben nach einer zusätzlichen, bereits aus S10-06 bekannten Koszul-Dimensionsbedingung übrig. In zwei Profilen ist ein gemeinsamer Kern nicht erzwungen:

- Fall 5-4: $(\rho,l,h,\delta)=(3,5,8,1)$, $\dim D\in\{0,1\}$.
- Fall 5-6: $(\rho,l,h,\delta)=(3,6,9,1)$, $\dim D\in\{0,1\}$.

**[hergeleitet]** Die Möglichkeit $\dim D=0$ ist nicht nur eine ungenaue Dimensionsabschätzung: Für beide Profile gibt es explizite Tripel linearer Abbildungen, die sämtliche verlangten Rangzahlen, den maximalen Richtungsrang und die Sternabschätzung exakt realisieren. Dieselben Rangzahlen lassen in diesen linearen Modellen auch $\dim D=1$ zu. Die Modelle sind **keine Matrixmultiplikationsverfahren** und keine Behauptung, dass entsprechende diagonale Brent-Daten existieren.

**[offen]** Der gemeinsame Kern ist somit aus den verlangten Bedingungen nicht in allen Fällen ableitbar. Ich lege „Schließt Schritt 1 nicht“ als Abbruch bei dieser fehlenden Kern-Erzwingung aus. Entsprechend endet der Auftrag mit Schritt 1; kein neuer Ausschluss in Schritt 2 wird beansprucht. Der erste problematische Zweig in der Reihenfolge von S10-06 ist 5-4 mit $(3,5,8,1)$ und $D=0$. Der alte Fall 5-7 hat dagegen sicher genau eine gemeinsame Kerndimension. Die Ranguntergrenze 32 ist hier nicht bewiesen.

## 1. Lesestand und Quellen

**[übernommen]** Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Lesestand [`439b0497efbb13701c83a06003889d68c1606f0e`](https://github.com/Justus42/matmul-rank-n2m/commit/439b0497efbb13701c83a06003889d68c1606f0e), Abruf am 14.12.2026. Maßgebliche Quellen:

- [chatgpt-rechteck-dreierkette.md](https://github.com/Justus42/matmul-rank-n2m/blob/439b0497efbb13701c83a06003889d68c1606f0e/erkundung/n2n/chatgpt-rechteck-dreierkette.md), insbesondere §§1.1–1.3, §§2–3: Normalisierung, Stern mit δ und Rückkehridentität.
- [s10-06-n4-laenge-6m1.md](https://github.com/Justus42/matmul-rank-n2m/blob/439b0497efbb13701c83a06003889d68c1606f0e/erkundung/s10-06-n4-laenge-6m1.md), §§2.3, 3.1–3.3, 5.2: alte sieben Fälle und zusätzliche Koszul-Bedingung.
- [chatgpt-425-uebergabe.md](https://github.com/Justus42/matmul-rank-n2m/blob/439b0497efbb13701c83a06003889d68c1606f0e/erkundung/chatgpt-425-uebergabe.md), §§2.1–2.3: tatsächlicher Bearbeitungsstand der alten Fälle.
- Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Satz 2, Lemmas 6–11, 13–15 und Gleichung (1).

**[hergeleitet]** Arbeitsumfang: nur lesender Repo-Zugriff, keine Repo-Änderung, keine Verfahrenssuche, kein Lean. Die Profilrechnung und die beiden linearen Gegenmodelle unten sind symbolische Rechnungen. Zielkörper ist Charakteristik ungleich 2; die hier verwendete Profilrechnung benötigt die Charakteristikannahme nicht. Der bestehende 32er ist nicht erneut untersucht worden.

## 2. Notation und notwendige Ungleichungen

**[übernommen]** Angenommen, eine Zerlegung mit $r=31$ existiert. Yangs Satz 2 gibt bereits $R_K(\langle4,2,5\rangle)\ge31$. Wir arbeiten nach der generischen Normalisierung der Dreierketten-Datei über $F=K(z)$; bei Bedarf kann zusätzlich skalarerweitert werden. Schreibe $U=F^5$, $J=f_0(U)$, $Q=\ker W/J$, $F_i=f_i\bmod J$ ($i=1,2,3$). Dann

$$
\dim J=5,\qquad \dim\ker W=11,\qquad \dim Q=6.
$$

**[übernommen]** Sei $L(u_1,u_2,u_3)=\sum_iF_i(u_i)$ und

$$
H(u,v,w)=(F_2u+F_3v,\ -F_1u+F_3w,\ -F_1v-F_2w).
$$

Setze $l=\operatorname{rk}L$, $h=\operatorname{rk}H$, $\rho=\max_{\gamma\in F^3}\operatorname{rk}(\sum_i\gamma_iF_i)$. Nach Basiswechsel sei $\operatorname{rk}F_1=\rho$. Definiere

$$
I=\operatorname{im}F_1,\quad N=\ker F_1,\quad
\delta=\dim(F_2(N)+F_3(N)),\quad D=\bigcap_{i=1}^3\ker F_i.
$$

**[hergeleitet]** Wichtig: $N$ bezeichnet hier nur den Kern einer maximalrangigen Richtung. Der gemeinsame Kern ist $D$. Das alte $D\subset J$ entspricht diesem $D\subset U$ unter $f_0$. Das hier verwendete δ ist nicht der alte Dimensionsüberschuss $\dim K''-20$.

**[hergeleitet]** Yangs (1) wird zu $15+h\le l+18$, also $h\le l+3$. Die Sternabschätzung in der Dreierketten-Datei wird bei $n=4$ zu

$$
h-l\ge\rho+\delta-\tfrac12(l-\rho),
\qquad 2h\ge3\rho+l+2\delta.\tag{S}
$$

**[hergeleitet]** Kurze direkte Kontrolle von (S): Der Stern $w=0$ hat Bilddimension $2\rho+\delta$, da seine Projektion auf die letzten zwei Komponenten Bild $I^2$ und Kern $(F_2(N)+F_3(N),0,0)$ hat. Projektion des gesamten $H$ auf die letzten zwei Komponenten modulo $I$ hat Bildrang $b=\operatorname{rk}(\bar F_3,-\bar F_2)$. Hier gilt $2b\ge l-\rho$, da beide Einzelbilder zusammen den Raum $\operatorname{im}L/I$ aufspannen. Der Stern verschwindet in dieser Projektion. Daher $h\ge2\rho+\delta+b\ge2\rho+\delta+(l-\rho)/2$. Das Argument unterscheidet die Summe der Bilder ausdrücklich vom Rang einer gestapelten Abbildung.

**[hergeleitet]** Mit Yang Lemma 14 gelten $3\le\rho\le5$ und $\rho\le l\le6$. Aus (S) und (1) folgt

$$
3\rho+2\delta\le l+6\le12.
$$

Somit $\rho\in\{3,4\}$. Für $\rho=3$ ist $l\in\{3,4,5,6\}$; für $\rho=4$ zwingend $l=6,\delta=0$. Für jedes feste $(\rho,l)$ ist

$$
\left\lceil\frac{3\rho+l+2\delta}{2}\right\rceil\le h\le l+3,
\qquad
0\le\delta\le\left\lfloor\frac{2h-3\rho-l}{2}\right\rfloor.
$$

Die übrigen numerischen Bedingungen aus S10-06 §3.1 entfernen aus dieser Liste kein Profil. Die genaue Dimension des gemeinsamen Kerns ist davon zu unterscheiden.

## 3. Profiltabelle

**[hergeleitet]** Vollständige Enumeration der ganzzahligen Ungleichungen (1), (S), $3\le\rho\le l\le6$, $\delta\ge0$. Die letzte Spalte ordnet die Profile den alten Fällen zu, ohne einen neuen Fallangriff vorzunehmen.

| Alter Fall | ρ | l | h | δ | dim N | dim D aus Stern/Kern | Zusatz / alter Stand |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 5-1 | 3 | 3 | 6 | 0 | 2 | 2 | früher nicht bearbeitet |
| 5-2 | 3 | 4 | 7 | 0 | 2 | 2 | früher nicht bearbeitet |
| 5-3 | 3 | 5 | 7 | 0 | 2 | 2 | früher nicht bearbeitet |
| 5-4a | 3 | 5 | 8 | 0 | 2 | 2 | früher nicht bearbeitet |
| **5-4b** | **3** | **5** | **8** | **1** | **2** | **0 oder 1** | erster nicht erzwungener gemeinsamer Kern; alter Fall nicht bearbeitet |
| 5-5 | 3 | 6 | 8 | 0 | 2 | 2 | früher nicht bearbeitet |
| 5-6a | 3 | 6 | 9 | 0 | 2 | 2 | unmöglich mit zusätzlicher Koszul-Bedingung (§5) |
| **5-6b** | **3** | **6** | **9** | **1** | **2** | **0 oder 1** | alter Transfer schließt D=1 unter seinen Eingängen aus; D=0 offen |
| 5-7 | 4 | 6 | 9 | 0 | 1 | 1 | alte Teilanalyse, Restfall offen |

**[hergeleitet]** Die Tabelle enthält neun Zahlenprofile, davon sechs mit $\delta=0,\rho=3$, zwei mit $\delta=1,\rho=3$ und eines mit $\rho=4$. Unter der zusätzlichen Koszul-Bedingung bleiben fünf Profile mit erzwungenem zweidimensionalem Kern, eines mit erzwungenem eindimensionalem Kern und zwei ohne erzwungenen nichttrivialen Kern. Diese Zählung ist keine Aussage über Realisierbarkeit durch echte Verfahren.

## 4. Warum δ=1 den gemeinsamen Kern nicht erzwingt

**[hergeleitet]** Es gilt exakt

$$
D=\ker\big(N\to Q\oplus Q,\ u\mapsto(F_2u,F_3u)\big).
$$

Für $\delta=0$ folgt $D=N$, also $\dim D=5-\rho$. Für $\delta=1$ liegen die beiden Bilder in derselben Geraden $T\subset Q$. Die gestapelte Abbildung landet aber in $T\oplus T$, einem zweidimensionalen Raum. Weil δ positiv ist, hat sie Rang 1 oder 2. Bei $\dim N=2$ folgt genau $\dim D\in\{0,1\}$. Insbesondere ist der Schluss $\dim D\ge\dim N-\delta$ falsch. Allgemein gilt nur $\dim D\ge\max(0,\dim N-2\delta)$.

**[hergeleitet]** Die folgende Konstruktion zeigt, dass selbst Kenntnis von $h$ und des maximalen Richtungsrangs diese Lücke auf der Ebene der abstrakten $F_i$ nicht schließt. Sie ist eine explizite lineare Rechnung, keine Suche. Wähle eine Basis $(e_1,e_2,e_3,u,v)$ von $U$ und $(p_1,p_2,p_3,q_1,q_2,q_3)$ von $Q$. Setze $F_1e_i=p_i$, $F_1u=F_1v=0$. Für beide Modelle sei $F_2u=p_1$, $F_3v=p_1$; ferner $F_2v=F_3u=F_2e_1=F_3e_1=0$. Die verbleibenden Bilder sind:

| Eingabe | F₂, Modell A | F₃, Modell A | F₂, Modell B | F₃, Modell B |
|---|---|---|---|---|
| e₂ | 0 | 0 | q₁ | q₂ |
| e₃ | q₁ | q₂ | q₂ | q₃ |

**[hergeleitet]** Für jede Richtung $\gamma$ liegen die Bilder von $e_1,u,v$ unter $\sum_i\gamma_iF_i$ in $Fp_1$. Die übrigen zwei Basisvektoren tragen höchstens zwei weitere Dimensionen bei. Folglich ist der Richtungsrang immer höchstens 3, und $F_1$ erreicht 3. In beiden Modellen gilt $N=\langle u,v\rangle$, $F_2(N)=F_3(N)=Fp_1$, $\delta=1$ und $D=0$. Die unabhängigen Funktionale auf $N$ sind unmittelbar sichtbar.

**[hergeleitet]** Modell A hat $l=5$, Modell B hat $l=6$. Der Stern $w=0$ hat in beiden Modellen Dimension $2\rho+\delta=7$. Für $w\in\langle e_1,u,v\rangle$ liegt $H(0,0,w)$ bereits im Stern: Die letzten zwei Komponenten sind Vielfache von $p_1$, die man mit Vielfachen von $e_1$ in den Stern-Eingaben erzeugt; deren erste Komponente ist null. Bei Modell A gilt das zusätzlich für $e_2$, da dessen beide Bilder null sind. Das Bild von $e_3$ liefert nach Projektion modulo $I$ genau eine unabhängige neue Richtung. Also $h_A=8$. In Modell B liefern $e_2,e_3$ die beiden modulo $I$ unabhängigen Tupel $(q_2,-q_1)$ und $(q_3,-q_2)$, also $h_B=9$. Mehr Richtungen können nicht entstehen, da die übrigen Beiträge schon im Stern liegen. Damit sind die Profile genau $(3,5,8,1)$ und $(3,6,9,1)$.

**[hergeleitet]** Ersetzt man in beiden Modellen einzig $F_3v=p_1$ durch $F_3v=0$, bleiben $\rho,l,h,\delta$ unverändert: Sternrang und die gerade berechneten Ergänzungsränge sind dieselben. Nun ist aber $D=Fv$. Somit unterscheiden die verlangten Rangdaten tatsächlich nicht zwischen Kerndimension 0 und 1. Diese Modelle funktionieren über jedem Körper.

**[offen]** Für einen Widerspruch zur Existenz eines echten 31ers müssten zusätzliche Eigenschaften benutzt werden, etwa die gemeinsame diagonale Darstellung der $F_i$ vor Quotientierung und die Brent-Ausgaben. Die linearen Modelle erfüllen diese nicht nachweislich und werden nicht als Gegenbeispiele zum gewünschten Rangsatz ausgegeben.

## 5. Zusatzabgleich mit der alten Fallanalyse

**[übernommen]** S10-06 §5.2 liefert für den gemeinsamen Kern, in der normierten $J$-Notation, die notwendige Bedingung

$$
3d+1\le 15-h\quad(d=\dim D>0).
\tag{K}
$$

**[hergeleitet]** Kontrolle: Schreibe die normierten diagonalen Multiplikatoren als $a_i$, so dass $a_iD\subseteq J$. Im Kern von $H$ liegen $D^3$ und die Koszul-Tupel $(a_3w,-a_2w,a_1w)$ für $w\in D$. Die Abbildung $w\mapsto(a_3w,-a_2w,a_1w)$ ist injektiv nach starker Normalisierung. Wären sämtliche Koszul-Tupel in $D^3$, wäre $D$ unter allen $a_i$ stabil. Ein nichtnull solcher Raum enthielte einen Eigenvektor eines diagonalen $a_i$ (Spektralprojektion), im Widerspruch zur starken Normalisierung der vier linken Richtungen. Also vergrößern die Koszul-Tupel den $3d$-dimensionalen Raum um mindestens eine Dimension. Da $\dim\ker H=15-h$, folgt (K).

**[hergeleitet]** Für 5-6a mit $h=9$ und $d=2$ ergibt (K) $7\le6$, ein Widerspruch. Dieses Zahlenprofil ist von (1) und (S) zugelassen, aber nicht mit der zusätzlichen alten diagonalen Bedingung vereinbar. Für 5-4b und 5-6b lässt (K) weiterhin $d=0$ oder $d=1$ zu. Es wäre falsch, daraus eine positive Kerndimension abzuleiten.

**[übernommen]** Die Übergabe §2.3 meldet 5-1 bis 5-5 als nicht bearbeitet. In 5-6 ist der Zweig $d=1$ nach der dortigen Transfernotiz unter deren Eingängen ausgeschlossen; dieser ältere Ausschluss wurde hier nicht unabhängig nachbewiesen. Der Zweig $d=0$ ist offen. Der alte Fall 5-7 besitzt $d=1$ und wurde umfangreich bearbeitet, ist jedoch nicht geschlossen: Die Übergabe schließt mindestens zwei Doppelknoten aus und beschränkt die gemeinsame Korrekturdimension auf höchstens eins; die verbleibenden Produkttests bleiben offen.

## 6. Abbruchentscheidung

**[hergeleitet]** Für die fünf verbliebenen Profile mit $d=2$ sind die Dimensionseingänge der rechteckigen Dreierkette vorhanden: $n=4$, $m=5$, $d=2$ würden nach deren Verkürzung $\dim\mathcal B'=5=n+1$ liefern. Für 5-7 ist nur $d=1$ erzwungen; diese Dimension reicht für den dortigen Zweikern-Einstieg nicht. Das ist lediglich eine Zuordnung der Eingänge, keine Durchführung von Schritt 2.

**[offen]** Der erste fehlende Eingang liegt schon in 5-4b, $(\rho,l,h,\delta,\dim D)=(3,5,8,1,0)$. Der gleiche Kernmangel tritt in 5-6b auf. Weil die Profilbedingungen diesen Mangel nicht beseitigen, endet die Erkundung nach Schritt 1 gemäß der konservativen Auslegung der Abbruchregel. Kein Quadrikenschluss oder Dreierketten-Ausschluss wird neu behauptet; insbesondere ist 5-7 nicht als geschlossen zu verbuchen. Es wurde kein Verfahren gesucht und nichts ins Repo geschrieben.
