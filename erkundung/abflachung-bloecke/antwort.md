Außerhalb der Stufen, ungeprüft, kein Status.

# Blockorthogonalität der Abflachung

**bewiesen in Prosa · eigene Herleitung, ungeprüft.** Für $m=4$ ergibt das Inzidenzargument unten $\ell\le4$ über jedem Körper. Für $m=5$ über $\mathbb F_2$ erreicht die vollständige Suche 240 verträgliche Bahnen der Länge fünf und keine der Länge sechs. Die vier HK-Verfahren erfüllen die vollständige Blockidentität einschließlich aller Rang-eins-Blöcke.

**Lücke.** Für beliebiges $m$ bleibt $\ell\le m$ offen. Ein Versuch mit äußeren Produkten macht den fehlenden Rang sichtbar. Die dafür naheliegende Unabhängigkeit scheitert bereits an drei expliziten Summanden eines HK-Verfahrens. Alle Herleitungen und Rechnungen dieser Notiz sind ungeprüft. „Bewiesen in Prosa“ bezeichnet im Folgenden einen ausgeführten Schluss.

## A. Tensoridentität und exakte Rechnung

**bewiesen in Prosa · Konvention.** Schreibe $A_t=u_t$ ($3\times2$), $B_t=v_t$ ($2\times m$) und $G_t=w_t$ ($3\times m$) für die drei JSON-Matrizen. Der Koeffizient des Eingabemonoms mit Indizes $(i,a),(b,k)$ im Ausgabeeintrag $(h,s)$ muss $\delta_{ih}\delta_{ab}\delta_{ks}$ sein. Das Skript summiert dafür $A_t[i,a]B_t[b,k]G_t[h,s]$. In der Blockgleichung dieses Berichts ist also **$C_t=G_t^{\mathsf T}:K^3\to K^m$**. Diese Transposition erklärt den Unterschied zur Konvention mit einer $3\times m$-Ausgabematrix. [Ausgangspunkt, Richtung 2](../astra-lage/antwort.md) · [Frühere Konvention, Z. 29–55](../defektklassifikation/brent-kopplung/chatgpt-antwort-2.md#L29-L55).

**bewiesen in Prosa · alle Blockgrößen.** Faktorisiere $A_t=X_tY_t$ mit innerer Dimension $\rho_t=\operatorname{rk} A_t$. Für Rang zwei wähle $X_t=A_t,\ Y_t=I_2$, für Rang eins eine primitive ganzzahlige Spalte $X_t$ und die zugehörige Koeffizientenzeile $Y_t$. Die Zeile von $L$ hat Index $(i,b,k)$, die Spalte von $R$ Index $(a,h,s)$. Setze

$$
L[(i,b,k),(t,z)]=X_t[i,z]B_t[b,k],\qquad
R[(t,z),(a,h,s)]=Y_t[z,a]G_t[h,s].
$$

**bewiesen in Prosa · Produkt.** Summation über $t,z$ ergibt die Koeffizientenidentität $LR=\Pi$. Die Eins der Zeile $(i,b,k)$ steht in Spalte $(b,i,k)$. Nach dieser Umordnung hat der $(t,u)$-Block von $R\Pi^{-1}L$ die Form $Y_tB_uC_tX_u$ der Größe $\rho_t\times\rho_u$. Ist $N=\sum_t\rho_t=6m$, sind $L$ und $R$ quadratisch und der Block ist auf der Diagonalen $I_{\rho_t}$, sonst die rechteckige Nullmatrix. Das Skript berechnet beide Produkte unabhängig vom Invertierbarkeitsschluss.

**bewiesen in Prosa · endliche Rechnung.** In jedem der vier angegebenen JSON-Verfahren stimmen die Koeffizienten, das Produkt $LR$ und alle Einträge von $R\Pi^{-1}L$ über $\mathbb Z$. Die mittleren vier Tabellenspalten zählen geordnete Blöcke nach $(\rho_t,\rho_u)$. Die letzte Spalte zählt die tatsächlich verglichenen Skalare im Rückprodukt. [Skript](hk_bloecke.py) · [Ausgabe](hk_bloecke_ausgabe.txt) · [Frühere Zählung von $N$](../astra-lage/abflachung_p_ausgabe.txt).

| $m$ | $r$ | $N$ | $(1,1)$ | $(1,2)$ | $(2,1)$ | $(2,2)$ | Skalare |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 25 | 30 | 400 | 100 | 100 | 25 | 900 |
| 6 | 30 | 36 | 576 | 144 | 144 | 36 | 1296 |
| 7 | 35 | 42 | 784 | 196 | 196 | 49 | 1764 |
| 8 | 40 | 48 | 1024 | 256 | 256 | 64 | 2304 |

### Suche nach einem zusätzlichen Rang-zwei-Block

**bewiesen in Prosa · Suchraum.** Es genügen geordnete Paare von Ebenen $P_u=\operatorname{im}A_u\subset K^3$ und $Q_u=\operatorname{row}B_u\subset(K^m)^*$. Bei festgelegten Basen verlangen wir $B_u C_t A_u=0$ für $u\ne t$ und einen invertierbaren Eigenblock $M_t=B_t C_t A_t$. Der Basiswechsel $A_t\gets A_t M_t^{-1}$ normiert den Eigenblock und erhält alle fremden Nullen. Die Unbekannten $C_t$ sind voneinander unabhängig. Ein unlösbarer Anfang kann durch weitere Paare keine Lösung bekommen.

**bewiesen in Prosa · Lösungstest.** Jedes fremde Paar liefert vier homogene lineare Gleichungen in den $3m$ Einträgen von $C_t$. Reduktion der vier eigenen Funktionale modulo diesen Gleichungen liefert ihr Bild auf dem Lösungskern: Die Spalten der Restmatrix spannen alle möglichen Eigenblöcke auf (im Skript in transponierter Reihenfolge). Das Bild enthält einen invertierbaren Block, sobald eine Spalte invertible Matrix ist oder die Determinanten-Polarform auf zwei Spalten ungleich null ist. Dies ist notwendig und hinreichend: Sind alle Einzelwerte null, liefert eine nichtverschwindende Polarisierung eine Summe mit nichtverschwindender Determinante. Verschwinden auch alle Paarwerte, verschwindet die quadratische Form auf dem ganzen Spann. Das Argument gilt auch über $\mathbb F_2$.

**bewiesen in Prosa · Bahnenzählung.** Beide allgemeinen linearen Gruppen wirken auf ihren Ebenen, Skalare trivial. Ein erster Repräsentant ist auf beiden Seiten die Ebene der ersten beiden Koordinatenvektoren. Bei jeder Fortsetzung zählt das Skript die Bahnen unter dem Stabilisator der **geordneten** bisherigen Ebenenfolge auf jeder Seite. Das Produkt der beiden Bahnenlisten liefert genau einen Vertreter je Fortsetzungsbahn. Die Gruppen werden durch einen Koordinatenzyklus und eine Transvektion erzeugt, ergänzt in ungerader Charakteristik durch Skalierung einer Koordinate mit dem primitiven Element 2. Konjugation und Kommutatoren liefern alle elementaren Transvektionen. Zum Berechnen der Stabilisatoren verwendet das Skript Transversalen und Schreier-Erzeuger auf den projektiven Punkten. Beim Kürzen der Erzeugerliste fixiert ein vollständig reduzierter Rest einen projektiven Rahmen und ist damit die Identität. Indexpermutationen werden nicht herausgerechnet.

**bewiesen in Prosa · Suchergebnis.** Jede Zelle gibt *verträgliche / getestete* Bahnen der jeweiligen Stufe an. Getestet wurden alle Fortsetzungen verträglicher Eltern. Alle drei Läufe erreichten die Zielstufe innerhalb von 30 Minuten. Je Lauf wurde bei $\ell=m$ zusätzlich ein Zeuge durch explizites Lösen für $C_t$, Normieren der Eigenblöcke und erneutes Multiplizieren sämtlicher Blöcke bestätigt. [Skript](blocksuche.py) · [Vier Spalten über dem Dreierkörper](suche_m4_f3.txt) · [Fünf Spalten über dem Zweierkörper](suche_m5_f2.txt) · [Vier Spalten über dem Fünferkörper](suche_m4_f5.txt).

| $(m,q)$ | $\ell=1$ | $\ell=2$ | $\ell=3$ | $\ell=4$ | $\ell=5$ | $\ell=6$ |
|---|---:|---:|---:|---:|---:|---:|
| $(4,3)$ | 1/1 | 3/6 | 8/68 | 3/959 | 0/1404 | – |
| $(5,2)$ | 1/1 | 3/6 | 25/90 | 437/3735 | 240/297598 | 0/260400 |
| $(4,5)$ | 1/1 | 3/6 | 8/68 | 3/1225 | 0/3534 | – |

**bewiesen in Prosa · Umfang der Rechnung.** Eine größere verträgliche Folge hätte einen verträglichen Anfang der Länge $m+1$. Die Null auf der Zielstufe erfasst daher auch größere Längen über demselben Körper bei demselben $m$. Die Aufrufe im Verzeichnis dieser Notiz sind

```sh
python3 -I -B hk_bloecke.py > hk_bloecke_ausgabe.txt
python3 -I -B blocksuche.py 4 3 > suche_m4_f3.txt
python3 -I -B blocksuche.py 5 2 > suche_m5_f2.txt
python3 -I -B blocksuche.py 4 5 > suche_m4_f5.txt
```

## B. Körperunabhängiger Beweisversuch

**bewiesen in Prosa · Voraussetzungen.** Im Folgenden werden zunächst nur Rang-zwei-Tripel und ihre Blockgleichungen benutzt. Sei $W_u=\ker B_u$, also $Q_u=W_u^\perp$, und sei $n_u$ eine Nichtnullform mit $P_u=\ker n_u$. Für $u\ne t$ gilt $C_t(P_u)\subset W_u$. Auf $P_t$ ist $B_t C_t$ invertierbar als Abbildung nach $K^2$.

**bewiesen in Prosa · zwei und drei Spalten.** Bei $m=2$ ist $W_u=0$. Ein fremder Block würde eine ganze Ebene in $\ker C_t$ legen, obwohl $C_t$ auf $P_t$ injektiv ist. Also $\ell\le1$. Bei $m=3$ und mindestens zwei Blöcken bildet $C_t$ jede fremde Ebene in eine Gerade ab, hat also Rang genau zwei. Ein Erzeuger $k_t$ seines Kerns liegt in allen fremden Ebenen und außerhalb von $P_t$. Die Matrix $(n_u(k_t))_{u,t}$ ist diagonal mit nichtverschwindender Diagonale und faktorisiert über $K^3$. Daher $\ell\le3$.

### Vier Spalten über jedem Körper

**bewiesen in Prosa · gemeinsamer Zeilenvektor.** Die $Q_u$ sind paarweise verschieden. Auf $Q_t$ ist $C_t^{\mathsf T}$ nach Reduktion modulo $K n_t$ ein Isomorphismus, auf jedem fremden $Q_u$ hat es Bild in $K n_u$. Ein Nichtnullvektor in $Q_i\cap Q_j\cap Q_k$ wäre unter $C_i^{\mathsf T}$ von null verschieden und läge in $K n_j\cap K n_k$, also $K n_j=K n_k$. Anwenden von $C_j^{\mathsf T}$ ergäbe ebenso $K n_i=K n_k$. Das widerspricht der Injektivität modulo $K n_i$. Folglich haben drei verschiedene $Q$ keinen gemeinsamen Nichtnullvektor. Diese Beobachtung gilt für jedes $m$.

**bewiesen in Prosa · Rang von $C_t$.** Angenommen, bei $m=4$ gäbe es fünf Blöcke. Es genügt, genau diese fünf zu betrachten. Alle $W_u$ sind verschiedene Ebenen. Hätte $C_t$ Rang drei, so wäre für jedes $u\ne t$ die Ebene $C_t(P_u)=W_u$ im dreidimensionalen Bild von $C_t$ enthalten. Dessen Annullator läge in allen vier fremden $Q_u$. Also hat jedes $C_t$ Rang zwei. Setze $E_t=\operatorname{im} C_t$ und $K k_t=\ker C_t$. Es gilt $E_t\cap W_t=0$ und $n_t(k_t)\ne0$.

**bewiesen in Prosa · mögliche Nebendiagonale.** Zeichne für $u\ne t$ einen Pfeil $t\to u$, falls $n_u(k_t)\ne0$. Dann ist $C_t(P_u)=E_t=W_u$. Weil die $W_u$ verschieden sind, geht von $t$ höchstens ein Pfeil aus. Bei einem Pfeil ist $W_t$ der einzige zu $W_u$ disjunkte andere Raum: Für $v\notin\{t,u\}$ enthält $P_v$ die Kerngerade und $C_t(P_v)$ ist eine Gerade in $W_v\cap E_t$. Hier und unten bedeutet disjunkt, dass der Schnitt der Nullraum ist.

**bewiesen in Prosa · ein wechselseitiges Paar ist nötig.** Der Rang von $(n_u(k_t))$ ist höchstens drei. In einem azyklischen Pfeilgraphen wäre diese Matrix nach topologischer Umordnung dreieckig mit fünf nichtverschwindenden Diagonaleinträgen. Es gibt also einen gerichteten Zyklus. Nach $t\to u$ kann ein Folgepfeil von $u$ nur nach $t$ gehen, denn sein Ziel muss zu $W_u$ disjunkt sein. Nummeriere ein wechselseitiges Paar mit $1,2$. Dann $K^4=W_1\oplus W_2$.

**bewiesen in Prosa · Widerspruch.** Jedes $W_j$ für $j=3,4,5$ trifft beide Ebenen des Paars in Geraden und ist die Summe dieser beiden Geraden. Für zwei solche Indizes $j,k$ müssen ihre Schnittgeraden in $W_1$ verschieden sein. Sonst hätte $W_2+W_j+W_k$ Dimension drei und sein Annullator läge in drei verschiedenen $Q$. Dasselbe gilt in $W_2$. Also sind $W_3,W_4,W_5$ paarweise disjunkt. Jeder dieser drei Räume hat mindestens zwei disjunkte Nachbarn und kann somit kein Pfeilziel sein. Von ihm kann auch kein Pfeil nach $1$ oder $2$ gehen, da er beide trifft. Die Matrix $(n_u(k_t))$ enthält daher neben dem Zweierblock drei isolierte nichtverschwindende Diagonaleinträge. Ihr Rang ist mindestens $1+3=4$. Das widerspricht der Faktorisierung über $K^3$ und gibt **$\ell\le4$**.

**Lücke · Übergang zu $m=5$.** Dann hat $W_u$ bereits Dimension drei. Ein injektives $C_t$ legt nur die Ebene $C_t(P_u)$ in $W_u$. Die Gleichheit mit $W_u$, aus der die gemeinsame Annullatorgerade und später die eindeutige Pfeilrichtung folgten, fällt weg. Die Suche für $m=5$ über $\mathbb F_2$ entscheidet diesen Schritt über Erweiterungskörpern nicht.

### Ein allgemeiner Rangtest und die Wirkung der Rang-eins-Summanden

**bewiesen in Prosa · äußeres Produkt.** Setze $V=K^3$. Betrachte die lineare Abbildung
$$
\Phi:(K^m)^*\otimes V^*\longrightarrow (\Lambda^2 V^*)^\ell,\qquad
b\otimes f\longmapsto (C_t^{\mathsf T}b\wedge f)_t .
$$
Für $b\in Q_u,\ f=n_u$ ist jede fremde Komponente null. Die eigene Komponente durchläuft $V^*\wedge n_u$. Das Bild enthält somit die direkte Summe dieser zweidimensionalen Räume. Schreibe $x_u,y_u$ für die Spalten von $A_u$. Im Quotienten nach dieser Summe liest man die $u$-te Restkoordinate durch Auswerten der Zweiform auf $(x_u,y_u)$ ab. Das resultierende Funktional auf dem Definitionsraum wird bis aufs Vorzeichen dargestellt durch
$$
s_u=x_u\otimes C_u y_u-y_u\otimes C_u x_u .
$$
Damit ist $2\ell+\dim\langle s_1,\ldots,s_\ell\rangle=\operatorname{rk}\Phi\le3m$. Die Rechnung verwendet keine Division und gilt auch in Charakteristik zwei.

**Lücke · Stelle des Rangverlusts.** Lineare Unabhängigkeit der $s_u$ würde $\ell\le m$ liefern. Sie ist selbst mit den Rang-eins-Summanden eines vollständigen Verfahrens falsch. Bei $m=6$ hat der Spann über $\mathbb Q$ Dimension vier bei sechs Blöcken. Mit den ab eins gezählten JSON-Produktnummern gilt $-s_7+s_{12}-s_{15}=0$. Bei $m=8$ ist der Rang sieben. Das Skript kontrolliert die ausgegebenen Nullrelationen koordinatenweise. Diese Relationen widerlegen den Unabhängigkeitsschritt. In beiden Verfahren gilt $\ell=m$. [Genaue Relationen](hk_bloecke_ausgabe.txt).

**bewiesen in Prosa · notwendige Bedingung für die Ergänzung.** Fixiere nun eine mögliche Wahl der Rang-zwei-Tripel und setze $S=\langle C_t:\rho_t=2\rangle\subset\operatorname{Hom}(V,K^m)$. Die Eigenblöcke zeigen $\dim S=\ell$. Unter der Paarung $\langle x\otimes b,C\rangle=b(Cx)$ ist $S^\perp\subset V\otimes(K^m)^*$. Für einen ergänzenden Rang-eins-Term mit $X_s=x$ fordert der gemischte Block $B_s C_t x=0$ für jedes dieser $t$. Beide Zeilen $b$ von $B_s$ müssen also in $(Sx)^\perp$ liegen. Bei $p=0$ bilden alle Spalten von $L$ eine Basis. Die $6m-2\ell$ Rang-eins-Spalten liegen im gemeinsamen Kern der $2\ell$ unabhängigen Rang-zwei-Zeilen von $R\Pi^{-1}$. In der Anordnung nach dem mittleren Index ist dieser Kern $S^\perp\oplus S^\perp$. Die Rang-eins-Spalten bilden nach Dimensionsvergleich eine Basis des Kerns. Projektion auf eine Komponente ergibt die zusätzliche notwendige Bedingung
$$
 S^\perp=\operatorname{span}\{x\otimes b:\ x\in V,\ b\in(Sx)^\perp\},
 \qquad \dim S^\perp=3m-\ell .
$$
Bleibt dieser Spann zu klein, ist eine Ergänzung der vorliegenden Tripel unmöglich. Bei den vier HK-Verfahren spannen schon die Matrizen aus den tatsächlichen Rang-eins-Spalten über $\mathbb Q$ Räume der Dimensionen 10, 12, 14 und 16 auf. [Rechnung](hk_bloecke_ausgabe.txt).

**Lücke · Reichweite des Ergänzungstests.** Die Bedingung benutzt die gemischten Blöcke mit Rang-zwei-Zeile und die Vollständigkeit von $L$. Für eine Ergänzung müssen außerdem die umgekehrten gemischten Blöcke $Y_s B_u C_s A_u=0$ sowie sämtliche Rang-eins-gegen-Rang-eins-Gleichungen gelten. Aus der Spannbedingung allein folgt bislang kein Widerspruch für $\ell=m+1$.

**bewiesen in Prosa · bedingtes Korollar.** Ohne Nullsummanden zählt bei $p=0$ jeder Term einmal zur Länge $r$, jeder Rang-zwei-Term ein weiteres Mal zu $N$. Also $r+\ell=N=6m$. In jedem Fall, für den $\ell\le m$ gilt, folgt $r\ge5m$. Nullsummanden lassen sich vorher entfernen. **Lücke.** Für beliebige Körper und beliebiges $m$ fehlt der allgemeine Ausschluss des zusätzlichen Blocks.
