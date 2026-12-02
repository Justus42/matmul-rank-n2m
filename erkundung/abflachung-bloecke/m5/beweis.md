Außerhalb der Stufen, ungeprüft, kein Status.

# Fünf Spalten über jedem Körper

**bewiesen in Prosa · Satz.** Sei $K$ ein Körper, $V=K^3$ und $U=K^5$. Für $t,u=1,\ldots,\ell$ seien $A_u:K^2\to V$, $B_u:U\to K^2$ und $C_t:V\to U$ mit $B_u C_t A_u=\delta_{tu}I_2$. Dann gilt $\ell\le5$. Die Rechnung über endlichen Körpern steht in [rechnung.md](rechnung.md) und wird für den Beweis nicht gebraucht.

## 1. Inzidenzen und Rangschranken

**bewiesen in Prosa · Notation.** Es genügt, sechs Tripel auszuschließen, da jede Teilfamilie die Blockgleichungen erbt. Die Diagonalgleichung erzwingt Rang zwei für $A_u$ und $B_u$ sowie Rang mindestens zwei für $C_u$. Setze $P_u=\operatorname{im}A_u=\ker n_u$ für eine Nichtnullform $n_u\in V^*$, $W_u=\ker B_u$ und $Q_u=W_u^\perp\subset U^*$. Für $u\ne t$ gilt $C_t(P_u)\subset W_u$. Dual ist $C_t^*(Q_u)\subset K n_u$. Die Abbildung
$Q_u\xrightarrow{C_u^*}V^*\to V^*/K n_u$ ist ein Isomorphismus, denn sie ist dual zum Eigenblock auf $P_u$ nach Wahl der beiden Basen. Insbesondere sind die $Q_u$ paarweise verschieden. Ein gemeinsamer Nichtnullvektor dreier $Q_i,Q_j,Q_k$ hätte unter $C_i^*$ ein Bild außerhalb $K n_i$ und zugleich in $K n_j\cap K n_k$. Damit wären $K n_j$ und $K n_k$ gleich. Anwenden von $C_j^*$ ergäbe auch $K n_i=K n_k$ und damit einen Widerspruch.

**bewiesen in Prosa · äußeres Produkt.** Sei $(x_t,y_t)$ die Spaltenbasis von $A_t$. Setze
$$
S_t(f)=f(x_t)C_t y_t-f(y_t)C_t x_t\qquad(f\in V^*),
\qquad S=\langle S_t:1\le t\le\ell\rangle,\quad d=\dim S.
$$
Jedes $S_t$ hat Rang zwei und Kern $K n_t$, da $C_t$ auf $P_t$ injektiv ist. Für alle $t,u$ gilt $B_u S_t(n_u)=0$. Für $t=u$ folgt dies aus $n_u(x_u)=n_u(y_u)=0$. Für $t\ne u$ hat $B_u C_t$ die Form $\beta_{ut} n_u$ mit $\beta_{ut}\in K^2$, da es auf $P_u$ verschwindet. Die beiden Terme heben sich dann auf. Somit annihiliert $S$ die Summe der $Q_u\otimes K n_u$ unter der Paarung $(b\otimes f,s)\mapsto b(s(f))$. Die Summe ist direkt. Unter
$$
b\otimes f\longmapsto (C_t^*b\wedge f)_t
$$
hat das Bild von $Q_u\otimes K n_u$ ausschließlich die $u$-te Komponente und dort Dimension zwei, da $C_u^*$ modulo $K n_u$ auf $Q_u$ ein Isomorphismus ist. Aus der Dimension dieser direkten Summe im $3m$-dimensionalen Raum folgt $d\le3m-2\ell$. Dies ist die Rangrechnung aus dem [vorigen Bericht](../antwort.md#ein-allgemeiner-rangtest-und-die-wirkung-der-rang-eins-summanden).

**bewiesen in Prosa · quadratische Auswertungen.** Für jedes $u$ ist $s\mapsto B_u s$ auf $S$ als lineare Abbildung $L_u$ nach $\operatorname{Hom}(V^*/K n_u,K^2)$ definiert. Wähle eine Basis im Quotienten, und setze $D_u(s)=\det L_u(s)$. Auf $S_u$ gilt $D_u(S_u)\ne0$, weil $S_u$ den Quotienten isomorph auf $C_u(P_u)$ abbildet und dort $B_u$ ein Isomorphismus ist. Auf jedem fremden $S_t$ gilt $D_u(S_t)=0$, weil $B_u C_t$ Rang höchstens eins hat. Die Evaluationsmatrix $(D_u(S_t))_{u,t}$ ist also invertierbar. Der Raum der homogenen quadratischen Polynome auf $S$ hat Dimension $\binom{d+1}{2}$. Folglich gilt $\ell\le\binom{d+1}{2}$. Dieselbe Auswertung auf jedem Unterraum $H\subset S$ zeigt, dass dieser höchstens $\binom{\dim H+1}{2}$ der Vektoren $S_t$ enthält. Das Argument benutzt formale quadratische Polynome und gilt in Charakteristik zwei. Für $m=5$ und $\ell=6$ folgt $d=3$. Insbesondere liegen höchstens drei der $S_t$ in einem zweidimensionalen Unterraum und höchstens einer in einem eindimensionalen.

## 2. Rang drei

**bewiesen in Prosa · Reduktion auf einen zweidimensionalen Raum.** Hätte $C_t$ Rang drei, wäre $N=\ker C_t^*\subset U^*$ zweidimensional. Für jeden der fünf fremden Indizes $u$ trifft $Q_u$ den Raum $N$ in mindestens einer Geraden, denn $C_t^*(Q_u)\subset K n_u$. Wähle eine Gerade $p_u\subset Q_u\cap N$. Für die fünf fremden Indizes $v$ seien $F_v=C_v^*|_N$. Diese Abbildungen erfüllen
$$
F_v(p_u)\subset K n_u\quad(u\ne v),\qquad F_v(p_v)\not\subset K n_v .
$$
Die zweite Aussage folgt aus dem Eigenblock. Drei der $p_u$ können wegen der Eigenschaft der $Q_u$ aus Abschnitt 1 nicht zusammenfallen. Bei $p_i=p_j$ sind $K n_i$ und $K n_j$ verschieden, wie $F_i$ zeigt. Jede Abbildung $F_v$ für $v\notin\{i,j\}$ muss die gemeinsame Gerade dann töten.

**bewiesen in Prosa · wiederholte Geraden.** Gibt es zwei Wiederholungspaare, muss $F_v$ für den verbleibenden Index zwei verschiedene Geraden in $N$ töten. Das widerspricht der Eigenbedingung. Gibt es genau ein Wiederholungspaar mit gemeinsamer Gerade $p$, dann hat $F_v$ für jeden der drei Einzelindizes Rang eins und Kern $p$. Für jeden solchen $v$ müssen also die beiden anderen Einzelindizes dieselbe Normalengerade haben, die von $K n_v$ verschieden ist. Die Bedingungen für zwei verschiedene Einzelindizes widersprechen sich.

**bewiesen in Prosa · fünf verschiedene Geraden.** Seien nun die $p_u$ paarweise verschieden. Drei gleiche Normalengeraden sind unmöglich. Die Abbildung $F_v$ für einen der drei Indizes hätte schon auf den zwei anderen Geraden Bild in dieser gemeinsamen Normalengeraden. Die beiden Geraden spannen $N$ auf, im Widerspruch zur Eigenbedingung. Rang eins für ein $F_v$ würde aber mindestens drei gleiche fremde Normalengeraden erzeugen. Von vier fremden Geraden kann nämlich höchstens eine im Kern liegen. Also haben alle $F_v$ Rang zwei. Die Normalengeraden sind paarweise verschieden, denn für zwei Indizes kann man $F_v$ mit einem dritten Index anwenden. Zwei Abbildungen $F_v,F_w$ stimmen auf den drei verbleibenden Geraden projektiv überein. Sie haben dieselbe Bildebene, da diese bereits durch zwei der drei gemeinsamen Normalengeraden aufgespannt wird. In Dimension zwei bestimmen drei verschiedene Geraden und ihre Bilder einen projektiven Isomorphismus eindeutig. Konkret fixiert $F_w^{-1}F_v$ drei Geraden. Eine Basis aus zwei dieser Geraden diagonalisiert die Abbildung, und die dritte Gerade erzwingt gleich große Diagonaleinträge. Somit sind die Abbildungen proportional. Dann bildet auch $F_v$ die Gerade $p_v$ in $K n_v$ ab, wie es $F_w$ tut. Der Widerspruch schließt Rang drei aus.

## 3. Rang zwei

**bewiesen in Prosa · Pfeile.** Nun haben alle $C_t$ Rang zwei. Schreibe $E_t=\operatorname{im}C_t=C_t(P_t)$ und $K k_t=\ker C_t$. Es gilt $E_t\cap W_t=0$ und $n_t(k_t)\ne0$. Einen Pfeil $t\to u$ für $t\ne u$ gibt es genau dann, wenn $n_u(k_t)\ne0$. In diesem Fall ist $C_t(P_u)=E_t$, also $E_t\subset W_u$ und $L_u(S_t)=0$.

**bewiesen in Prosa · höchstens ein eingehender Pfeil.** Liefen zwei Pfeile nach $u$, enthielte $\ker L_u$ zwei verschiedene $S_t,S_v$, die nach Abschnitt 1 linear unabhängig sind. Wegen $\dim S=3$ und $D_u(S_u)\ne0$ hätte $L_u$ Rang eins, mit einer invertierbaren Matrix als Erzeuger seines Bildes. Die Determinante auf dieser Bildgeraden verschwindet nur bei null. Alle fünf fremden $S_t$ lägen deshalb im zweidimensionalen Kern von $L_u$. Dort dürfen nach Abschnitt 1 höchstens drei liegen.

**bewiesen in Prosa · drei wechselseitige Paare.** Die Matrix $M=(n_u(k_t))_{u,t}$ hat Rang höchstens drei, da sie über $V$ faktorisiert. Ihre Diagonale ist überall ungleich null. Weil der Eingangsgrad höchstens eins ist, sind die gerichteten Zyklen paarweise knotendisjunkt. Entfernt man einen Knoten pro Zyklus, bleibt ein azyklischer Graph. Die zugehörige Hauptuntermatrix ist in topologischer Ordnung dreieckig und invertierbar. Sind es $c$ Zyklen, folgt $6-c\le\operatorname{rk}M\le3$. Also gibt es drei Zweierzyklen, die alle Knoten belegen. Jeder Knoten hat dort schon einen eingehenden Pfeil. Die Matrix ist somit, nach Umordnung, blockdiagonal mit drei $2\times2$-Blöcken. Jeder Block hat Rang eins, da alle drei nicht null sind und der Gesamtrang höchstens drei ist.

**bewiesen in Prosa · Lage der Kerne und Ebenen.** Sowohl die $n_u$ als auch die $k_t$ spannen ihren dreidimensionalen Raum auf, da $\operatorname{rk}M=3$. Die Auswertungen auf allen $k_t$ bestimmen daher jede Form $n_u$, und die Auswertungen aller $n_u$ bestimmen jeden Vektor $k_t$. Die proportionalen Zeilen und Spalten eines Zweierblocks zeigen folglich, dass innerhalb eines Paars die Normalengeraden gleich sind und die Kerngeraden gleich sind. Nenne die Paare $a,b,c$, ihre Ebenen $P_a,P_b,P_c$ und ihre Kerngeraden $K k_a,K k_b,K k_c$. Zwischen verschiedenen Paaren sind die Auswertungen null und innerhalb jedes Paars sind sie ungleich null. Also bilden $k_a,k_b,k_c$ eine Basis und beispielsweise $P_a=\langle k_b,k_c\rangle$.

**bewiesen in Prosa · Widerspruch aus den Bildebenen.** Für die beiden Indizes $i,j$ eines Paars gilt $P_i=P_j$. Dann ist $(B_i,B_j):U\to K^2\oplus K^2$ surjektiv. Auf $C_i(P_i)$ liefert es die erste Komponente isomorph und die zweite null, und auf $C_j(P_j)$ umgekehrt. Der gemeinsame Kern $W_i\cap W_j$ ist folglich eine Gerade. Nenne diese Geraden $H_a,H_b,H_c$ für die drei Paare. Für jeden Index $t$ des Paars $a$ liegt $C_t(P_b)$ in $H_b$ und $C_t(P_c)$ in $H_c$. Beide Bilder sind Geraden und verschieden. In der Basis $k_a,k_b,k_c$ sind es die Bilder von $K k_c$ und $K k_b$, und $C_t$ ist auf deren Spann $P_a$ injektiv. Daher ist $E_t=H_b+H_c$ für beide Indizes des Paars $a$. Die Pfeile innerhalb des Paars legen das Bild des jeweils anderen in $W_t$, obwohl $E_t\cap W_t=0$. Das ist der gesuchte Widerspruch. Damit gilt $\ell\le5$.

## 4. Projektion und größere Dimensionen

**bewiesen in Prosa · Quotient längs einer gemeinsamen Geraden.** Liegt eine Gerade $H\subset U$ in allen $W_u$ einer Indexmenge, so steigen diese $B_u$ zu surjektiven Abbildungen $\bar B_u$ auf $U/H$ ab. Mit $\bar C_t=\pi C_t$ gilt für die beibehaltenen Indizes $\bar B_u\bar C_t A_u=B_u C_t A_u$. Umgekehrt ist $H\subset W_u$ notwendig, wenn das ursprüngliche $B_u$ durch $\pi$ faktorisiert. Bei fünf Spalten könnte eine hypothetische Sechserfamilie daher keinen gemeinsamen Nichtnullvektor in fünf der sechs $W_u$ haben. Sonst ergäben sich fünf Blöcke bei vier Spalten, im Widerspruch zum [Inzidenzbeweis für $m=4$](../antwort.md#vier-spalten-über-jedem-körper).

**bewiesen in Prosa · allgemeine Schranke.** Die äußere Produktrechnung und die quadratischen Auswertungen gelten für jedes $m$ und jede Rangverteilung. Sie liefern
$$
2\ell+\left\lceil\frac{\sqrt{1+8\ell}-1}{2}\right\rceil\le 3m .
$$
Die Ungleichungen erfassen für $m=6$ und $\ell=7$ noch den Fall $d=4$.

**Lücke · Rang drei ab sechs Spalten.** Der Raum $N=\ker C_t^*$ hat nun Dimension $m-3$. Bereits bei Dimension drei erzwingen die Bedingungen an die $F_v$ keinen Widerspruch. Wähle für sechs Indizes die drei Basisgeraden eines dreidimensionalen $N$, jede zweimal, und je Wiederholungspaar zwei verschiedene Normalengeraden. Für $v$ bilde $F_v$ den Basisvektor seines Paars in die Normalengerade des Partners ab, mit einem Nichtnullbild. Die beiden anderen Basisvektoren werden getötet. Das erfüllt alle Bedingungen an die $F_v$ aus Abschnitt 2. Dieses Beispiel betrifft die reduzierte Aufgabe.

**Lücke · Pfeilgraph und Induktion ab sechs Spalten.** Bei $d=4$ kann ein Rang-eins-$L_u$ sechs fremde $S_t$ im dreidimensionalen Kern haben, ohne die Schranke $\binom{3+1}{2}=6$ zu verletzen. Schon zwei unabhängige $S_t$ im Kern erzwingen auch keinen Rang eins mehr. Die Schranken dieses Beweises liefern daher weder die Eingangsgradschranke noch die drei Zweierzyklen. Für einen Induktionsschritt per Quotient wäre eine gemeinsame Gerade in genügend vielen $W_u$ zu erzwingen. Die Quotientenrechnung gibt dafür nur das Kriterium. Ein allgemeiner Schluss $\ell\le m$ bleibt offen.
