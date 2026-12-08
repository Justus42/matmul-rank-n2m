Außerhalb der Stufen, ungeprüft, kein Status.

# Konik-Rahmen auf direkten Summen exakter Blockkerne

**offen — Urteil (drei Sätze):** Die Existenzlokalisierung in Teilfrage 1 bleibt offen; aus der direkten Zerlegung der zulässigen Räume folgt nicht die direkte Zerlegung einer biorthogonalen Basis. **hergeleitet (Prosa)** — Der Projektionsschluss scheitert bereits bei zwei Spaltengruppen der Breite eins (auch bei zwei nichtleeren Kernen der Breite zwei): sogar (KR) kann nach Projektion seine Direktheit verlieren, obwohl global ein vollständiger Rahmen vorliegt. **offen** — Es fehlt das unten formulierte rangbudgettreue Diagonalreparaturlemma; der kleine Zeuge widerlegt nur die ungeänderte Projektion, nicht die Existenz eines anderen lokalen Rahmens, und daher wird Teilfrage 2 nicht begonnen.

**übernommen (Quelle) — Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`544b3acd847605425cf63697067ee1ade77dbd91`](https://github.com/Justus42/matmul-rank-n2m/commit/544b3acd847605425cf63697067ee1ade77dbd91), Merge PR #780. Auftrag: `erkundung/steigung-fuenf/auftrag-chatgpt-rahmen-lokalisierung.md`.

## 1. Was bei einer echten Blocksumme tatsächlich zerfällt

**übernommen (Quelle)** — Fable §1.1–1.5 und die Gegenlesung §1–2: Für einen exakten Kern ist $X=S^\perp$, $S=\operatorname{span}(C_t)$, $d=\dim X=3m-\ell$. Ein Konik-Rahmen besteht aus $2d$ Spalten und ihren dualen Zeilen in den vorgeschriebenen Faktorformen. Claude Code, `claudecode-kern-24-f4.md` §1, gibt die äquivalente Fassung (U) sowie die Zerlegung der Eins nach Etiketten $(x,y)$ an. Diese Fassungen werden im Folgenden für eine **echte** direkte Summe benutzt.

**hergeleitet (Prosa)** — Sei $H=K^2$ und $D_i=K^{3\times m_i}$ der Matrizenraum der Spaltengruppe $i=1,2$. Die Kernmatrizen sind durch Nullen außerhalb der jeweiligen Spaltengruppe eingebettet. Schreibe $S_i,X_i,W_{i,y}$ für die lokalen Räume. Da die Paarung durch Spur die disjunkten Spaltengruppen getrennt paart, gilt

$$X=X_1\oplus X_2,\qquad W_y=W_{1,y}\oplus W_{2,y},\qquad V=H\otimes X=V_1\oplus V_2,$$

$$V_i=H\otimes X_i,\qquad d_i=3m_i-\ell_i,\qquad n_i=2d_i,\qquad n=n_1+n_2.$$

Dabei ist für jeden festen projektiven Punkt $[x]\in\mathbb P^2(K)$

$$E_{i,x}=\{b\in K^{m_i}:xb^T\in X_i\},\qquad P_{i,x}=H\otimes(xE_{i,x}^T)\subset V_i.$$

Die Produktspalten zum selben $x$ auf der Summe bilden also $P_x=P_{1,x}\oplus P_{2,x}$. Für $[y]\in\mathbb P^1(K)$ und $\kappa_y=y\otimes\mathrm{id}$ definiere

$$Z_{i,y}=\kappa_y^{-1}(W_{i,y})\subset V_i,\qquad R_{i,y}=Z_{i,y}^{\perp}=y\otimes W_{i,y}^{\perp}\subset V_i^*.$$

In der letzten Formel ist der Annullator von $W_{i,y}$ in $X_i^*$ gemeint. Es gilt $Z_y=Z_{1,y}\oplus Z_{2,y}$ und $R_y=R_{1,y}\oplus R_{2,y}$. Diese Gleichheiten sind charakteristikfrei, insbesondere auch in Charakteristik 2 gültig, und brauchen keine Untergrenze an $|K|$.

**hergeleitet (Prosa)** — Damit zerfallen auch die **unfiltrierten** Spalten- und Zeilenspanntests: $\sum_x P_x=(\sum_xP_{1,x})\oplus(\sum_xP_{2,x})$, entsprechend für $R_y$. Ein globaler Rahmen erzwingt die vollen lokalen Spanns. Umgekehrt ergeben zwei lokale Rahmen durch Nullauffüllung einen globalen Rahmen: gemischte Paarungen zwischen verschiedenen Gruppen sind dann null und die lokalen bleiben unverändert. Die Anzahl ist genau $n_1+n_2$. Dies zeigt nur eine Richtung der gesuchten Äquivalenz.

## 2. Die exakte Stelle der Kopplung

**hergeleitet (Prosa)** — Sei $(c_s,d_s)_{s=1}^n$ ein globaler Rahmen mit $c_s\in P_{x_s}$, $d_s\in R_{y_s}$ und $d_s(c_t)=\delta_{st}$. Bezeichne mit $C_i:K^n\to V_i$ die Matrix der projizierten Spalten $c_{s,i}$ und mit $D_i:V_i\to K^n$ die Matrix der eingeschränkten Zeilen $d_{s,i}$. (Diese großen Buchstaben bezeichnen hier Rahmenmatrizen, nicht die einzelnen Kernfaktoren.)

Aus der globalen Biorthogonalität und Vollständigkeit folgt exakt

$$C_iD_i=I_{V_i},\qquad C_iD_j=0\quad(i\ne j),$$

sowie

$$Q_1+Q_2=I_n,\qquad Q_i=D_iC_i,\qquad Q_i^2=Q_i,\qquad Q_1Q_2=Q_2Q_1=0,\qquad \operatorname{rk}Q_i=n_i.\tag{L1}$$

Die beiden $Q_i$ sind die lokalen Projektoren in **Rahmenkoordinaten**. Die Matrixeinträge sind $(Q_i)_{st}=d_{s,i}(c_{t,i})$. Jede projizierte Spalte bleibt in $P_{i,x_s}$, jede eingeschränkte Zeile in $R_{i,y_s}$; aber die Paarungsmatrix ist $Q_i$, nicht die Eins. Die außerdiagonalen Paarungen der beiden Gruppen können einander aufheben. Das gilt auch bei $2=0$, dann ist Aufhebung gleich Addition gleicher Beiträge.

**hergeleitet (Prosa)** — Der vorhandene Rahmen ist genau dann schon lokal (bis auf Umnummerierung), wenn $Q_1$ in den Rahmenkoordinaten diagonal ist. Ist $Q_1$ diagonal, sind seine Diagonaleinträge wegen Idempotenz 0 oder 1. Jeder Standardbasisvektor von $K^n$ ist dann Eigenvektor eines der beiden Projektoren; seine Bildspalte $c_s$ liegt ganz im entsprechenden $V_i$. Aus der dualen Basis folgt dieselbe Lokalität der Zeile $d_s$. Umgekehrt liefern lokale Paare sofort diagonale Projektoren. Es gibt in (L1) jedoch keinen algebraischen Grund, warum $Q_1$ diagonal sein müsste.

**hergeleitet (Prosa)** — Ein Basiswechsel $T\in GL_n(K)$ auf den Rahmenindizes diagonalisiert $Q_1$ ohne Weiteres. Er ersetzt aber zugleich die Spaltenmatrix $C$ durch $CT$ und die Zeilenmatrix $D$ durch $T^{-1}D$. Die Spalten dürfen nur dann weiter verwendet werden, wenn jede neue Spalte wieder ein gemeinsames $x$ für beide $H$-Komponenten hat; die Zeilen nur dann, wenn jede neue Zeile wieder ein gemeinsames $y$ besitzt und $W_y$ annulliert. Eine Mischung innerhalb desselben $(x,y)$-Etiketts ist erlaubt, eine allgemeine Mischung über verschiedene Etiketten nicht. Genau hier ist der gewöhnliche Basiswechsel kein Lokalisierungsargument.

**hergeleitet (Prosa)** — Auch die Auswahl eines invertierbaren lokalen Minors reicht nicht. Aus $C_iD_i=I_{V_i}$ folgt mit Cauchy–Binet, dass es eine Indexmenge $J_i$ von Größe $n_i$ gibt, für die $C_i[:,J_i]$ und $D_i[J_i,:]$ beide invertierbar sind. Man kann sogar die beiden Mengen komplementär wählen: Entwickelt man $\det C$ nach seinen ersten $n_1$ Zeilen, gibt es $J$ mit beiden komplementären Spaltenminoren von $C$ ungleich null; die komplementären Minorenidentitäten für $D=C^{-1}$ liefern die entsprechenden Zeilenminoren von $D$. Aber die lokale Paarung auf $J_i$ ist $(Q_i)_{J_i,J_i}$, im Allgemeinen nicht diagonal. Die Korrektur mit ihrer inversen Matrix mischt Zeilen aus unterschiedlichen $R_{i,y}$; ebenso kann eine Korrektur der Spalten die $P_{i,x}$ verlassen. Der Minorschluss erledigt daher den linearen Teil, nicht die Rahmenbedingung. Keine dieser Aussagen braucht eine Annahme an die Charakteristik oder die Körpergröße.

### 2.1 Was (KR) nach Projektion verliert

**hergeleitet (Prosa)** — Schreibe $U_y=\operatorname{span}\{c_s:y_s=y\}$ mit normierten projektiven Repräsentanten. Die volle Bedingung (U) lautet

$$V=\bigoplus_y U_y,\qquad Z_y\subseteq\bigoplus_{z\ne y}U_z,$$

und jedes $U_y$ ist von Spalten aus den $P_x$ aufgespannt. Projiziert man auf $V_i$ mit $\pi_i$, so erhält man zwar

$$V_i=\sum_y\pi_iU_y,\qquad Z_{i,y}\subseteq\sum_{z\ne y}\pi_iU_z,$$

und alle projizierten Erzeuger sind weiter rein. Direktheit ist jedoch nicht gesichert. Ohne Direktheit sind die projizierten Gruppen keine lokalen (U)-Gruppen. Aus (KR) folgt ebenso nur

$$X_i=\pi_i^X X_y+\pi_i^X G_y,\qquad W_{i,y}\subseteq\pi_i^X X_y,$$

nicht die Direktheit dieser Summe und nicht die lokalen Paarungen. Die Projektionsabbildung auf $X_i$ heißt hier $\pi_i^X$. Dies ist der Informationsverlust an der y-Kontraktion. Der kleinste Zeuge unten erfüllt die volle Biorthogonalität, nicht bloß die Dimensionsungleichungen.

### 2.2 Wo ein gruppenübergreifender Term einen Rangpreis verbergen kann

**hergeleitet (Prosa)** — Schreibe $c_s=(c_{s,1},c_{s,2})$ und $d_s=(d_{s,1},d_{s,2})$. Ein globales Paar hat den Projektor

$$c_sd_s=\begin{pmatrix}c_{s,1}d_{s,1}&c_{s,1}d_{s,2}\\c_{s,2}d_{s,1}&c_{s,2}d_{s,2}\end{pmatrix}.$$

Alle vier Blöcke können Rang eins besitzen, obwohl die Gesamtmatrix Rang eins hat. Sind sowohl Spalten- als auch Zeilenanteil in beiden Gruppen nichtnull, kostet allein die diagonale Beschränkung desselben Projektors zwei lokale Ränge statt eines globalen. Die Kreuzblöcke verschwinden erst in der **Summe über die Paare**, nicht je Paar. Ein Term, dessen $\beta$ ausschließlich in Gruppe 1 und dessen $\gamma$ ausschließlich in Gruppe 2 liegt, kann dagegen gar kein Rahmenelement sein: $d_s(c_s)=0$ widerspricht (iii). Beide Träger müssen sich in mindestens einer Gruppe mit nichtverschwindender Paarung treffen. Die Möglichkeit einer Kostenersparnis liegt deshalb im mehrfach nutzbaren Diagonalanteil eines gemischten Paars, nicht in einem isolierten, rein außerdiagonalen Paar. Ob sich daraus eine tatsächliche Ersparnis gegenüber allen lokalen Rahmen ergibt, bleibt offen.

## 3. Kleinster konkreter Projektionsfehler (ohne Suche)

**hergeleitet (Prosa) — Körpergröße:** Wähle $a\in K\setminus\{0,1\}$ (möglich bereits bei $|K|\ge3$, also insbesondere unter der Auftragshypothese). Setze $m_1=m_2=1$, $\ell_1=\ell_2=0$. Das sind leere exakte Blockkerne; $X_i=K^3$ und $W_{i,y}=0$. Zwei positive Spaltengruppen können keine kleinere Breite haben. Sei $x=e_1\in K^3$, $u=x$ in der ersten Gruppe und $v=x$ in der zweiten. Mit $u^*,v^*$ seien die entsprechenden Koordinatenfunktionale auf $X=X_1\oplus X_2$ bezeichnet, durch null auf den übrigen Koordinaten ergänzt.

Definiere zwei Zeilenfunktionale und ihre dualen Vektoren auf $Ku\oplus Kv$ durch

$$\lambda=u^*+v^*,\quad \mu=u^*+av^*,\qquad p=\frac{au-v}{a-1},\quad q=\frac{-u+v}{a-1}.$$

Es gilt $\lambda(p)=\mu(q)=1$, $\lambda(q)=\mu(p)=0$. Beide Projektionen sowohl von $p$ als auch von $q$ sind ungleich null. Sei $(h_1,h_2)$ die Standardbasis von $H$ und $(y_1,y_2)$ die Dualbasis. Auf $H\otimes(Ku\oplus Kv)$ ersetze vier Standardpaare durch folgende vier Paare:

| Spalte $c_s$ | Dualzeile $d_s$ | $y$-Etikett |
|---|---|---|
| $h_1\otimes p$ | $y_1\otimes\lambda$ | $y_1$ |
| $h_2\otimes p$ | $y_2\otimes\lambda$ | $y_2$ |
| $h_1\otimes q$ | $(y_1+y_2)\otimes\mu$ | $y_1+y_2$ |
| $(h_2-h_1)\otimes q$ | $y_2\otimes\mu$ | $y_2$ |

**hergeleitet (Prosa)** — Alle vier Spalten haben denselben zulässigen $x$-Punkt, weil $p$ und $q$ ausschließlich in der Richtung $x$ beider Gruppen liegen. Alle Zeilen erfüllen (ii) wegen $W_y=0$. Die ersten beiden Paare sind dual auf der $p$-Komponente und die letzten beiden auf der $q$-Komponente; die Kreuzpaarungen verschwinden wegen der Dualität von $(p,q)$ und $(\lambda,\mu)$. Ergänze mit den unveränderten Standardpaaren auf den übrigen Koordinaten. Damit liegt ein vollständiger Konik-Rahmen der Blocksumme vor, nicht nur ein abstraktes Projektorenmodell.

**hergeleitet (Prosa)** — Für $y=y_1$ enthält $G_y$ den Vektor $p$, während $X_y$ den Vektor $q$ enthält (Kontraktion der dritten Spalte). Global sind $G_y$ und $X_y$ direkt nach (KR). Nach Projektion auf **jede** Gruppe gilt aber

$$0\ne K\pi_i^X(p)=K\pi_i^X(q)\subseteq \pi_i^XG_y\cap\pi_i^XX_y.$$

Auch (iii) geht bei Projektion verloren: Die erste Zeile am dritten Vektor hat global den Wert $\lambda(q)=0$. Ihre beiden lokalen Beiträge sind $-1/(a-1)$ und $1/(a-1)$, beide ungleich null. Der Projektor des dritten Paars hat zwei nichtverschwindende diagonale Blöcke vom Rang eins, insgesamt aber Rang eins. Dieser Zeuge zeigt gleichzeitig den Fehler im KR-Projektionsschluss, den Fehler der ungeänderten Biorthogonalitätsprojektion und den möglichen doppelten Rangpreis beim Wegwerfen der Kreuzblöcke.

**hergeleitet (Prosa) — Charakteristik 2:** Das Beispiel funktioniert unverändert über $\mathbb F_4$ (wähle $a\in\mathbb F_4\setminus\mathbb F_2$). Die Minuszeichen werden dort zu Pluszeichen; die beiden nichtnull lokalen Kreuzpaarungen heben sich weiterhin auf. Es gibt keine Division durch 2.

**hergeleitet (Prosa)** — Falls unter einem Blockkern ausdrücklich ein **nichtleerer** Kern verstanden wird, ist die minimale positive Breite zwei, da $B_t C_t A_t=I_2$ Rang 2 von $B_t$ erzwingt. Derselbe Projektionsfehler ist auch für $(m_1,\ell_1)=(m_2,\ell_2)=(2,1)$ realisierbar: Verwende in jeder Gruppe $A=[e_1\ e_2]$, $B=I_2$, $C=[I_2\ 0]$. Dies ist ein exakter Einblockkern. Ein lokaler Rahmen existiert: auf den ersten beiden Zeilen verwende die Sieben-Produkt-Identität für die Multiplikation von zwei $2\times2$-Matrizen $\left(\begin{smallmatrix}a_0&b_0\\c_0&d_0\end{smallmatrix}\right)$ und $\left(\begin{smallmatrix}e&f\\g&h\end{smallmatrix}\right)$ mit Produkten

$$\begin{aligned}
P_1&=(a_0+d_0)(e+h),&P_2&=(c_0+d_0)e,&P_3&=a_0(f-h),\\
P_4&=d_0(g-e),&P_5&=(a_0+b_0)h,&P_6&=(c_0-a_0)(e+f),\\
P_7&=(b_0-d_0)(g+h).
\end{aligned}$$

Die Ausgabe ist $\left(\begin{smallmatrix}P_1+P_4-P_5+P_7&P_3+P_5\\P_2+P_4&P_1-P_2+P_3+P_6\end{smallmatrix}\right)$. Nur $P_1$ hat Rang zwei im ersten Faktor und genau den genannten Kernblock. Die dritte Zeile wird mit vier gewöhnlichen Einzelprodukten ergänzt. Somit ist $r=11$, $\ell=1$, $r+\ell=12=6m$, und Fable (1.4) liefert den lokalen Rahmen. Auf der freien dritten Zeile sind die gewöhnlichen Koordinatenpaare enthalten und alle $W_{i,y}$ liegen in den ersten beiden Zeilen. Dort kann man die obigen vier Paare mit $x=e_3$ anstelle von $e_1$ und je einem festen Spaltenindex der beiden Gruppen einsetzen; der Rest bleibt unverändert. Die Funktionale $\lambda,\mu$ verschwinden auf allen $W_y$. Somit tritt derselbe Projektionsfehler bei nichtleeren exakten Kernen auf. Auch diese Identität und der Einbau sind charakteristikfrei.

**offen — Reichweite des Zeugen:** In beiden Varianten existieren bereits lokale Rahmen (die ursprünglichen Koordinatenpaare beziehungsweise die genannten lokalen Verfahren). Daher ist dies ausdrücklich **kein** Gegenbeispiel zur Existenzlokalisierung oder zur Möglichkeit einer Neuwahl aller Paare. Es ist ein Gegenbeispiel zur Zwischenbehauptung, die lokale Projektion erhalte (KR) beziehungsweise (iii). Die tatsächliche kleinste Breite eines Gegenbeispiels zur Existenzlokalisierung ist nicht bekannt. Sie kann nicht aus diesem Zeugen abgelesen werden.

## 4. Der genau fehlende Satz: rangbudgettreue Diagonalreparatur

**hergeleitet (Prosa)** — Die Formulierung benutzt nicht den leeren Projektorspanntest aus V-C1, sondern behält die Rangkosten jedes Etiketts. Für jedes $(x,y)$ fasse alle Paare dieses Etiketts in

$$M_{xy}=\sum_{s:(x_s,y_s)=(x,y)}c_sd_s\in P_x\otimes R_y\subset\operatorname{End}(V)$$

zusammen. Über einem unendlichen Körper werden nur endlich viele Etiketten benutzt. Da die Paare global biorthogonal sind, hat $M_{xy}$ Rang gleich der Zahl der Paare des Etiketts; insbesondere

$$\sum_{x,y}M_{xy}=I_V,\qquad \sum_{x,y}\operatorname{rk}M_{xy}=n_1+n_2.\tag{L2}$$

Umgekehrt: Gilt (L2) für Matrizen in diesen Tensorprodukträumen, faktorisiere jede in so viele Rang-eins-Tensoren wie ihr Rang. Die Faktoren können in $P_x$ beziehungsweise $R_y$ gewählt werden, da Bild und Zeilenraum dort liegen. Alle Faktoren zusammen ergeben eine quadratische Zerlegung $CD=I_V$ von Länge $n_1+n_2$. Damit ist auch $DC=I$, und die Faktoren bilden einen Rahmen. Diese Umkehrung benötigt keine weiteren Gleichungen und gilt über jedem Körper.

**hergeleitet (Prosa)** — Schreibe $M_{xy}^{ij}=\pi_i M_{xy}|_{V_j}\in P_{i,x}\otimes R_{j,y}$. Dann sind die Summen der Diagonalblöcke die lokalen Einsen und die Summen der außerdiagonalen Blöcke null. Eine hinreichende, aber im obigen Beispiel für den vorhandenen Rahmen nicht erzwungene Bedingung wäre

$$\sum_{x,y}\bigl(\operatorname{rk} M_{xy}^{11}+\operatorname{rk} M_{xy}^{22}\bigr)\le n_1+n_2.\tag{L3}$$

Denn jede der lokalen Summen hat Rang $n_i$, also muss die entsprechende Summe der Ränge mindestens $n_i$ sein. Bei (L3) herrscht in beiden Gleichheit; die soeben angegebene Faktorisierung ergibt lokale Rahmen. Beim kleinen Zeugen hat bereits das dritte Paar ein Etikett mit Rang eins und zwei diagonalen Rängen eins. Für den Fehlschluss genügt die strikte Gesamtkostenlücke der gemischten Vierergruppe: die drei Etiketten $y_1,y_1+y_2,y_2$ haben global Ränge $1,1,2$ und in jeder Gruppe lokale Ränge $1,1,1$, denn beim letzten Etikett ist der Zeilenfaktor dort proportional zu $y_2$ auf einer eindimensionalen $X$-Richtung. Somit betragen die lokalen Rangkosten dieser vier Paare sechs statt vier. Die übrigen Standardpaare haben disjunkte Koordinaten und können diesen Mehrpreis nicht kompensieren.

**offen — Fehlendes Lemma (LR):** Seien $P_{i,x}$ und $R_{i,y}$ aus zwei **exakten Blockkernen** wie in §1 konstruiert (nicht aus beliebigen Unterraumfamilien). Angenommen, es existieren $M_{xy}\in(P_{1,x}\oplus P_{2,x})\otimes(R_{1,y}\oplus R_{2,y})$ mit (L2). Dann existieren, gegebenenfalls mit anderen Etiketten, lokale Matrizen $N_{i,xy}\in P_{i,x}\otimes R_{i,y}$ mit

$$\sum_{x,y}N_{i,xy}=I_{V_i}\quad(i=1,2),\qquad \sum_{i,x,y}\operatorname{rk}N_{i,xy}\le n_1+n_2.\tag{LR}$$

Gefordert ist also eine **Reparatur** der projizierten Diagonalblöcke, nicht die falsche Behauptung (L3) für den Ausgangsrahmen. Die außerdiagonalen Blöcke mit Gesamtsumme null müssen ohne zusätzlichen Rangpreis entfernbar sein. Erlaubt ist eine globale Neuverteilung der Etiketten; eine Forderung nach unveränderten Etikettenzahlen wäre stärker als Teilfrage 1 und wird nicht vorausgesetzt.

**hergeleitet (Prosa)** — (LR) ist in der gegebenen Situation genau äquivalent zur Existenzlokalisierung: aus (LR) folgt die lokale Ranggleichheit und damit die Faktorisierung in lokale Rahmen, umgekehrt setzt man aus lokalen Rahmen die entsprechenden $N_{i,xy}$ zusammen. Die Formulierung zeigt konkret, welcher Schluss zusätzlich zur Additivität der linearen Spanns fehlt. Sie behauptet keine allgemeine Rangadditivität. Es ist gerade der spezielle Ursprung der Räume $P_{i,x}$ und $R_{i,y}$ aus den exakten Blockgleichungen, der eine Herleitung von (LR) leisten müsste; ihn durch beliebige Unterraumfamilien oder bloße Dimensionszahlen zu ersetzen wäre unbegründet.

**hergeleitet (Prosa) — Endliches System, falls $K$ endlich:** Für einen fixierten Kern und vorgegebenes $n_i$ lässt sich die fehlende Reparatur ohne inverse Matrizen formulieren. Wähle für jedes $i,x,y$ eine nichtnegative ganze Zahl $k_{i,xy}$ mit $\sum_{x,y}k_{i,xy}=n_i$. In festen Basen von $P_{i,x}$ und $R_{i,y}$ seien $A_{i,xy}$ und $B_{i,xy}$ unbekannte Koordinatenmatrizen mit $k_{i,xy}$ Spalten beziehungsweise Zeilen. Mit den festen Inklusionsmatrizen $L_{i,x}$ und $T_{i,y}$ lautet das System

$$\sum_{x,y} L_{i,x} A_{i,xy} B_{i,xy} T_{i,y}=I_{n_i}\qquad(i=1,2).\tag{L4}$$

Hier hat $L_{i,x}$ Größe $n_i\times\dim P_{i,x}$, $T_{i,y}$ Größe $\dim R_{i,y}\times n_i$. Die Rangkosten sind durch die $k_{i,xy}$ nach oben beschränkt, und die Eins erzwingt den Gesamtpreis $n_i$. Eine Lösung ist deshalb genau ein lokaler Rahmen in der Etikettform. Für (LR) müsste die Lösbarkeit dieser beiden lokalen Systeme aus der Lösbarkeit des analogen globalen Systems folgen. Das ist die fehlende Implikation, nicht ein neuer Rechenauftrag. Es wurde keine Instanz davon berechnet.

**offen** — Der kleinste Projektionsfehler aus §3 widerlegt die naive hinreichende Bedingung (L3) für beliebige vorgelegte Rahmen, aber nicht (LR). Es liegt weder eine Herleitung von (LR) aus den besonderen Blockgleichungen noch ein echter Gegenzeuge gegen (LR) vor. Eine Aussage, die nur die linearen Spanns, Projektorsummen oder die Konik-Dimensionen benutzt, beseitigt das demonstrierte Hindernis nicht.

## 5. Abbruch und Lesebasis

**übernommen (Quelle)** — V-C1 (B) erklärt, weshalb der lineare Projektortest bei vollen Summenräumen leer ist. Die Rangsumme in (L2)/(LR) darf deshalb nicht fallengelassen werden. V-Z2 dokumentiert das Scheitern stärkerer Transversalitäts- und Schnittargumente; kein Ansatz dieser Datei wird hier erneut begonnen. Aus `claudecode-kern-24-f4.md` §1, §2 und §6 wird nur die Rahmensprache, insbesondere (U), und die Problemstellung des Übergangs von lokalen Spanns zu lokaler Biorthogonalität übernommen, kein neues numerisches Ergebnis.

**offen — Abbruchregel:** Teilfrage 1 schließt nicht. Teilfrage 2 (Anwendung auf den angebauten Kern $m=24,\ell=25$) bleibt vollständig unbearbeitet. Insbesondere wäre selbst ein Satz für **echte** direkte Summen noch nicht ohne Zusatzlemma ein Satz über einen Kern mit nicht zerfallendem Rest. Keine Folgerung für die Ergänzbarkeit dieses Kerns oder für $K_0$ wird gezogen.

**übernommen (Quelle) — Leseliste:** Am festgehaltenen Commit wurden der Auftrag, `CLAUDE.md`, `versuche/V-C1-kompression-zusammenlegen.md`, `versuche/V-Z2-kappe-zwei-v.md`, `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (§0, §1, §3, §4), `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md` und `erkundung/steigung-fuenf/claudecode-kern-24-f4.md` (§1, §2, §6) als Lesebasis verwendet. Letztere Datei wurde technisch zur Abschnittsabgrenzung vollständig abgerufen, nur die freigegebenen Abschnitte wurden ausgewertet; beim ersten Fable-Zeilenabruf waren auch die ersten Zeilen von §2 enthalten, sie wurden hier nicht als mathematische Grundlage benutzt. Die optionale Datei `claudecode-kern-24.md` wurde nicht benötigt. Keine gesperrte Datei geöffnet, keine weiteren Quellen, keine Programme, keine Enumeration, keine Repo-Änderung. Automatisch eingeblendete Zusammenfassungen älterer Projektgespräche waren sichtbar, wurden aber nicht als zusätzliche mathematische Lesebasis verwendet.
