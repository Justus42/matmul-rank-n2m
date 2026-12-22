Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: gemeinsame Ausgabeschnitte und Relationsträger bei π′=4

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsamer Keil-/Ausgabefilter: Die für zwei Rechtsquotienten notwendigen Ausgaberänge müssen mit denselben Ω-Schlüsseln und denselben Paketsummen gleichzeitig erreichbar sein. | hergeleitet | alle 71 Eingangszeilen |
| Bei κ₀=8, j=13, r=(7,7,7) sind die drei Endpunktrelationsgeraden unabhängig; insbesondere ist der gemeinsame Schnitt W₀∩W₁∩W₂ null. | hergeleitet | gesamte einzige Breitensignatur dieser Zeile |
| Für dieselbe Zeile fallen 101 abhängige Trägerzählungen; von 4.293 unabhängigen Trägerzählungen bleiben 1.229 nach den aggregierten Rechtsschnitten und dem Fano-Punkttest. | nachgerechnet | Trägerzählungen bis auf Permutation der acht inaktiven Stellen; keine Brent-Realisierungen |
| Bei κ₀=8, j=13, r=(6,7,8) schneiden sich der zweidimensionale und der eindimensionale Relationsraum trivial. Von 3971 unabhängigen Trägerzählungen bleiben höchstens 1403; die 303 abhängigen fallen. | hergeleitet, nachgerechnet | einzige Breitensignatur, mit erlaubten Doppelzählungen durch die Basiswahl im zweidimensionalen Relationsraum |
| Sieben-Slot-Modell mit einer Zusatzrichtung, kombiniert mit dem zweiten rohen Quotienten: Eine konkrete gemeinsame Achter-Schlüsselmenge bei r=(6,7,8) fällt vollständig; 34.560 endliche 7-Slot-/Relationsdatensätze, 0 lineare Ergänzungen. | hergeleitet, nachgerechnet | festgelegte acht Schlüssel und festgelegtes Paar der Zusatzrichtung, siehe §5.4 |
| Kleine Rechtsschnitte entfernen acht weitere Breitensignaturen. Das gesamte Register bleibt bei 71 numerischen Zeilen, nun mit 3.955 statt 3.963 Breitensignaturen und 11.811 statt 11.969 Einträgen nichtnulliger Keilmodellnamen. | nachgerechnet | die ursprünglichen 73 Zeilen ohne die zwei bereits im D'Ambrosio-Bericht entfernten Zeilen |
| Kein 64er gefunden; π′=4 nicht vollständig ausgeschlossen. | Ergebnis der angegebenen Rechnungen | Keine Aussage zu π′=3 oder anderen Zielbreiten |

## 1. Eingänge und Gegenstand

**Übernommen.** Auftrag `erkundung/moonshots/3213-fanokern/auftrag-chatgpt-13-3-pi-vier-rest.md` auf main, insbesondere die Abbruchgrenze und das Eingangsregister `chatgpt-13-3-pi-vier-theta-zwei/ref/rest.jsonl` (Blob b16a6b11728b80e70c59c5075d3dda1ac1a85d04). Alle folgenden relativen Berichtspfade ohne anderes Präfix liegen in `erkundung/moonshots/3213-fanokern/`.

Die benutzten Rahmen- und Zähleingänge sind:
- `chatgpt-13-3-pi-drei.md` §§1–3, 6 und `gegenlesung-13-3-pi-drei-kern.md`;
- `gegenlesung-paarzahl.md` §§3.4,4 sowie `chatgpt-13-3-pi-vier.md` §§1–5;
- `chatgpt-13-3-pi-vier-theta-zwei.md` §§1–6, insbesondere die gemeinsame Keilabbildung, die Konditionen für binäre und nichtbinäre Modelle, Kontraktionsbilder und die Rangpreise;
- `chatgpt-13-3-dambrosio-transfer.md` §§2–7 (daraus die zwei bereits entfernten Zeilen).
- Für die rechte Schnittfunktion $f_j$ und die Untergrenze $59$ bei Restbreite zwölf: Lemma S in `erkundung/a10-a12/fable-beweisarchitektur.md` §3, die Rangliste in Fables m13-Bericht §0, `erkundung/stand.yml` (r-3212, B-036). Die notwendige Schranke $f_j\le 2j-1$ für $j>0$, insbesondere $f_1=1$ und $f_3=5$, wird hier wie im pi-drei-Bericht verwendet (für $j=11,12$ stehen dort sogar kleinere Schranken).

Die Eingänge werden in dieser Notiz nicht neu abgesichert. Kein Repo-Eingriff.

**Übernommen, Notation.** $A=\mathbb F_2^3, X=\mathbb F_2^{13}, E=A\otimes X$. Ein Produkt $(p,q)\otimes(x,y)$ besitzt drei Rohpfade
$$\Pi=(p\otimes x,q\otimes y,(p+q)\otimes(x+y)).$$
Der Ausgabekern $\tau(E)$ hat beide Kreuzblöcke gleich, die drei Rohpfade null. Im betrachteten Zweig ist $\dim V=25$, $\dim B=21$, $B=\bigoplus_c B_c$ der reine Pfadraum. Setze $\beta_c=\dim B_c, W_c$ seinen rechten Spann, $w_c=\dim W_c$. Es gibt 21 Paarpfade (42 Produkte), zwei Dreierpakete (sechs Produkte) und 16 Ω. Der Spann $B^E=\sum_c B_c\subset E$ der Paardifferenzen hat Dimension 21, weil die 42 Paarprodukte Bestandteil einer unabhängigen Produktbasis sind. Die Paketpunkte heißen $P_1,P_2$. Die zwei nichtnulligen Paketklassen pro Farbe sind unabhängig, $T=\mathbb F_2^2$, und jeder Farbdefekt hat Form $(t_0,t_1,t_0+t_1)\in T^3$. Die $16-\kappa_0$ aktiven Ω besitzen verschiedene Schlüssel $(p,q,t_0,t_1)$ (Maximalwahl von $\kappa_0$). Die $\kappa_0$ inaktiven Ω haben Label null.

$J$ bezeichnet in dieser Notiz den rechten Spann **aller inaktiven Endpunkte**, $j=\dim J$; $D_{\rm in}$ ist der Rang ihrer drei reinen Pfadspannen (JSON-Feld D). Dies ist kein Defektraum.

## 2. Gemeinsamer Ausgaberaum für die beiden Quotiententests

**Hergeleitet.** Korrigiert man ein inaktives Ω mit reinen Paarpartnern, erhält man modulo $B^E$ den Ausgabewert $q\otimes x$. Er liegt in jedem der Räume
$$C_c=A\otimes W_c+B^E.$$
Für Farbe 0 ist dies unmittelbar; für Farbe 1 benutzen wir
$$q\otimes x+p\otimes y=p\otimes x+q\otimes y+(p+q)\otimes(x+y)\in B^E,$$
und für Farbe 2 benutzen wir $q\otimes x=q\otimes(x+y)+q\otimes y$ mit $q\otimes y\in B^E$. Die inaktiven Ausgabewerte bilden zusammen mit $B^E$ einen Raum $K$ von Dimension $21+\kappa_0$. Dies folgt aus der Unabhängigkeit der ursprünglichen Produkte: die Korrekturen gehören zum Spann der reinen Paare, und die korrigierten Ω haben Label null und Rohpfad null. Also muss der Quotient
$$Q=E/K,\qquad \dim Q=18-\kappa_0$$
durch exakt $2+(16-\kappa_0)$ Ausgabestellen (Paketsummen, aktive Ω) aufgespannt werden. Diese Ausgabestellen sind in $Q$ folglich unabhängig.

**Hergeleitet.** Für jede Farbe sei $Q_c=E/C_c$. Der Quotient $Q\twoheadrightarrow Q_c$ hat Bilddimension wenigstens
$$d_c=\max(0,18+\beta_c-3w_c).$$
Denn $B_c\subset A\otimes W_c$ kostet im Bild der reinen 21 Dimensionen bereits $\beta_c$.

Für zwei Farben $c,e$ enthält $W_c+W_e$ den ganzen inaktiven Rechtsspann $J$, da der dritte rechte Endpunkt eines Ω die Summe der beiden anderen ist. Schreibe $b_{ce}=\max(j,w_c,w_e)$. Der gesamte reine Rechtsspann ist $X$ (äußerer Rechtsspann aus pi-vier §2). Außerhalb $W_c+W_e$ lassen sich deshalb mindestens $13-\dim(W_c+W_e)$ reine Rechte mit unabhängigen Restklassen wählen. Ihre reinen Tensoren sind ebenfalls unabhängig modulo $A\otimes(W_c+W_e)$. Daher gilt
$$\dim(C_c+C_e)\ge 13+2b_{ce},$$
und der **gemeinsame** Bildrang auf $Q_c\oplus Q_e$ ist mindestens
$$d_{ce}=d_c+d_e-\max(0,26-2b_{ce}). \tag{1}$$
Insbesondere wird der Beitrag der Paketsummen nur einmal für den gemeinsamen Rang verfügbar, nicht separat frei in zwei Quotienten.

**Hergeleitet (gleiche Ausgabespalte in allen drei Farben).** Schreibe die Paketrechten $a_{ic}\in X$ und die Paketsumme $m_i=P_i\otimes(a_{i0}+a_{i1}+a_{i2})$. Wähle die beiden festen Paketpartner zur Korrektur von $t_0,t_1$ wie im D'Ambrosio-Bericht. Dann hat ein aktives Ω nach Wegrechnen aller Rohpfade die Ausgabespalte
$$Z=q\otimes x+\sum_i t_{1i}P_i\otimes(a_{i1}+a_{i2})\pmod {B^E}.$$
Die Rohgleichungen liefern folgende *dieselbe* Spalte in den drei Quotienten:
$$
\begin{array}{ll}
Q_0:&q\otimes x+\sum_i t_{1i}P_i\otimes a_{i0}+\sum_i t_{1i}m_i,\\
Q_1:&p\otimes y+\sum_i t_{0i}P_i\otimes a_{i1}+\sum_i t_{0i}m_i,\\
Q_2:&q\otimes(x+y)+\sum_i t_{1i}P_i\otimes a_{i2}.
\end{array} \tag{2}
$$
In $Q_c$ wird die entsprechende rechte Farbe eines Ω durch ihre Rohgleichung modulo $W_c$ bestimmt: $\ell_c\otimes\rho_c=\sum_i t_{ci}P_i\otimes\bar a_{ic}$. Sie ist ein einfacher Tensor, daher hat ihr rechter Faktor eindeutige Koordinaten im Spann der zwei transversalen Paketrechten. Die fünf Typen (0,0), (1,0), (0,1), (1,1), (1,2) aus dem Vorgängerbericht genügen unverändert.

Bilde nun in jedem Farbquotienten einen **formalen** Koordinatenraum für $A\otimes\langle\bar a_{1c},\bar a_{2c}\rangle$ (höchstens sechs Dimensionen) plus die beiden Paketsummen. Der wirkliche Farbquotient ist ein lineares Bild dieses formalen Bereichs, soweit die Ausgabestellen betroffen sind. Für jedes Paar von Farben werden die beiden $m_i$ als **zwei gemeinsame Spalten** in den direkten formalen Koordinatenraum eingesetzt. Die Ω-Spalten entstehen aus (2). Ihr gemeinsamer formaler Rang muss mindestens (1) sein. Dies gilt ebenso für die tatsächlich gewählte Teilmenge von $16-\kappa_0$ Schlüsseln, nicht nur für den großzügig erlaubten Schlüsselvorrat. Zusätzlich gilt der einzelne Koeffizientenrang mindestens $d_c-2$.

**Nachgerechnet.** `newfilter.py` verwendet dieselben binären Keil- und transversalen Modelle wie `contract_filter.py` des Eingangsberichts, und erhält aus jedem Modell die gemeinsam zulässigen Schlüssel. Es zählt sie nicht nur einzeln, sondern prüft (2) für die beiden Querkanäle und (1) für alle drei Farbpaare, zusammen mit den alten Normalen- und Querbudgets. Positiv bedeutet nur, dass die notwendige Bedingung am großzügigen Vorrat nicht verletzt ist. Es entfallen 60 Einträge von nichtnulligen Keilmodellnamen; keine ganze Breitensignatur und keine ganze numerische Zeile.

## 3. Ein allgemeiner Trägerschnitt für inaktive Ω

**Hergeleitet (Aggregationslemma).** Betrachte $k$ inaktive Produkte mit rechten Paaren $(x_i,y_i)$, dritten Endpunkten $z_i=x_i+y_i$. Bezeichne durch $\mathcal R_c\subset\mathbb F_2^k$ den Relationsraum der rechten Endpunkte in Farbe $c$. Wenn wir eine Menge von Indizes mit **derselben linken Matrix** $(p_i,q_i)$ zusammenfassen, ist die Summe der Produkte weiterhin ein einfacher Tensor mit dieser linken Matrix. Seine drei Pfade liegen in $B_c$.

Wähle $g$ disjunkte nichtleere solche Indexgruppen (Einzelindizes sind erlaubt), und sei $G\le\mathbb F_2^k$ der Spann ihrer Indikatorvektoren. Setze $t_c=\dim(G\cap\mathcal R_c)$ und $t=\sum_c t_c$. Die rechten Endpunkte der aggregierten Stellen spannen in den drei Farben jeweils Dimension $g-t_c$. Somit liegen in $V$ über dem gemeinsamen rechten Spann mindestens $3g-t$ Pfaddimensionen.

Sind die $t$ induzierten Beziehungen in den zwei formalen rechten Koordinaten der $g$ Gruppen unabhängig, so ist dessen rechte Breite höchstens $2g-t$. Aus $f_j\le 2j-1$ folgt notwendig
$$\boxed{g\ge t+1}.\tag{3}$$
Die Unabhängigkeit der formalen Beziehungen wird in den beiden folgenden Fällen ausdrücklich begründet. Wenn ein aggregiertes Produkt einen Nullendpunkt hat, ist (3) weiterhin gültig: Wir zählen die tatsächlichen Endpunktränge, nicht drei Nichtnullterme pro Gruppe.

**Hergeleitet (Punktzerfall der Relation).** Stimmen rechter Rang und Tensor-Rang einer Farbgruppe überein, wähle eine Basis aus rechten Endpunkten. Die zugehörigen einfachen Farbpfade sind dann ebenfalls eine Basis. Jeder weitere einfache Farbpfad kann nur Rechte im Spann jener Basisvektoren desselben linken Punktes haben: Vergleich der rechten Koordinaten in der Basis erzwingt Gleichheit des linken Punktes bei jedem nichtnulligen Koeffizienten. Also zerfällt der rechte Relationsraum direkt nach den linken Punkten. Insbesondere liegt eine eindimensionale Relation ganz an einem Punkt.

### 3.1 Achterrand $j=13,r=(7,7,7)$

**Übernommen.** In der einzigen Breitensignatur gilt $\beta=w=r=(7,7,7)$; alle reinen Pfade stammen von den acht inaktiven Ω. Alle Paare $W_c+W_e=X$.

**Hergeleitet.** Die drei rechten Relationsräume sind Geraden. Ihre Nichtnullvektoren seien $a,b,d\in\mathbb F_2^8$. Alle haben mindestens zwei Stellen. Es gibt keinen gemeinsamen Nichtnullvektor: Wenn eine Relation gleichzeitig auf $x_i,y_i,z_i$ gilt, dann liegen die p- und q-Punkte auf ihrem Träger konstant, wegen des vorigen Punktzerfalls (eindimensionaler Relationsraum je Farbe). Die Summe entsprechender Ω-Produkte wäre null, gegen die Unabhängigkeit der Basisprodukte. Damit sind die acht rechten Paare unabhängig; sie bilden eine Basis des achtendimensionalen Raums
$$\mathcal Z=\{(x,y):x\in W_0,\ y\in W_1,\ x+y\in W_2\}.$$
Insbesondere sind $a,b,d$ paarweise verschieden.

Die formalen Beziehungen aus (3) sind in diesem Fall stets unabhängig: Ein linearer Zusammenhang zwischen Beziehungen in der ersten, zweiten und dritten Koordinate würde in beiden Koordinaten dieselbe Relation verlangen; da die drei Relationsgeraden verschieden sind, ist dies ausgeschlossen.

**Hergeleitet (ganzer gemeinsamer Schnitt entfällt).** Wären die drei Relationsgeraden abhängig, dann $d=a+b$. Zerlege den Träger in die drei disjunkten Teilmengen
$$U=\operatorname{supp}(a)\cap\operatorname{supp}(b),\quad
V=\operatorname{supp}(a)\setminus U,\quad
W=\operatorname{supp}(b)\setminus U.$$
Auf jedem dieser Teile ist die linke Matrix fest, da dort jeweils zwei Farb-Punkte festliegen. Ist einer der Teile leer, ist eine der drei Relationen bereits eine einzelne aggregierte Gruppe. Das verletzt (3), alternativ: Der entsprechende aggregierte Ω hat einen Nullendpunkt und zwei gleiche Nichtnullrechte in zwei reinen Farben; dies verletzt $f_1=1$. Hier ist der Nichtnullwert gesichert, da die rechten Paare unabhängig sind.

Sind alle drei Teile nichtleer, aggregiere sie. Die drei Relationsvektoren liegen dann im Spann der drei Teilindikatoren, also $g=t=3$. Die sechs reinen Pfaddimensionen lägen über höchstens drei rechten Dimensionen, gegen $f_3=5$. Dies ist der direkte kleine Schnitt in der Gleichheitslage, nicht eine numerische Heuristik.

Die Abhängigkeit $d=a+b$ ist äquivalent zu einem gemeinsamen Nichtnullschnitt $W_0\cap W_1\cap W_2$. Tatsächlich repräsentieren die drei Relationsgeraden in $\mathcal Z$ die Paare $(0,r_{12}), (r_{02},0), (r_{01},r_{01})$, wobei $r_{ce}\ne0$ die jeweiligen eindimensionalen rechten Schnitte erzeugt; ihre Summe ist null genau dann, wenn $r_{12}=r_{02}=r_{01}$. Folglich **muss der gemeinsame Schnitt null sein**.

**Nachgerechnet (unabhängiger Trägerrest).** Für die drei binären Relationen $a,b,d$ zähle die Anzahlen der inaktiven Indizes mit jedem der acht möglichen Mitgliedschaftsmuster $(a_i,b_i,d_i)$. Dabei wird nur die Permutation der acht Stellen ausgenutzt. `support777.py` zählt alle schwachen Kompositionen von acht in acht Teile und filtert Nichtnullvektoren mit mindestens zwei Indizes, paarweise verschiedene Relationsvektoren und deren Rang. Für jede Teilmenge von Relationsträgern aggregiert es die Stellen eines vollen Mitgliedschaftsmusters mit mindestens zwei gesetzten Bits (dort ist die linke Matrix eindeutig). Die Einzelmitgliedschaften bleiben einzeln. (3) entfernt alle 101 abhängigen Trägerzählungen und 1188 von 4293 unabhängigen.

`support777_more.py` fixiert anschließend die drei Punkte der Relationen bis auf GL₃: alle gleich, je einer der drei Gleichheitstypen, drei verschiedene kollineare oder drei unabhängige Punkte. Es prüft die möglichen linken Matrizen der Muster und die weiteren Aggregationen bei gleichem festgelegtem linken Paar. Von den 3105 verbleibenden Trägerzählungen haben 1876 keinen passenden Punkttyp. **1229 Trägerzählungen** behalten mindestens einen der sechs Punkttypen (2168 Träger/Punkt-Typ-Paare). `support777_exact.py` wiederholt für diese die Auswahl der tatsächlich vorkommenden linken Matrixtypen in den Mitgliedschaftsgruppen; es entfernt keine weitere Trägerzählung. Nur der Support und die linke Matrixgeometrie wurden damit untersucht; die rohen Paket-Rechten kommen noch nicht vor.

### 3.2 Achterrand $j=13,r=(6,7,8)$

**Übernommen.** $\beta=w=r=(6,7,8)$; es gibt genau eine Breitensignatur. Da die inaktiven Endpunkte die drei rechten Spannen erzeugen, ist $W_0+W_1=X$ und wegen der Breiten $X=W_0\oplus W_1$. Die acht Endpunkte in Farbe 2 sind unabhängig; damit auch die acht inaktiven rechten Paare $(x_i,y_i)$.

**Hergeleitet.** $\mathcal R_0$ hat Dimension zwei, $\mathcal R_1$ Dimension eins, $\mathcal R_2=0$. Der Schnitt $\mathcal R_0\cap\mathcal R_1$ ist trivial. Sonst zerlege einen gemeinsamen Nichtnullvektor nach den linken p-Punkten; dies ist aufgrund des Punktzerfalls eine direkte Zerlegung in Relationen in Farbe 0. Der q-Punkt auf dem ganzen Träger ist konstant, weil die Relation in Farbe 1 eindimensional ist. Nimm einen nichtleeren Teil. Die Summe der $x_i$ dort ist null, die der $y_i$ jedoch nicht, weil die $z_i$ unabhängig sind. Also entstünden zwei reine Farbpfade über derselben Nichtnullrechten $\sum y_i=\sum z_i$, gegen $f_1=1$.

Wähle eine Basis $a,b$ von $\mathcal R_0$, die in den Punktzerfall passt, und den Nichtnullvektor $d$ von $\mathcal R_1$. Die drei sind unabhängig. Für einen mit (3) getesteten Gruppenspann sind die formalen Relationen in Farbe 0 und 1 unabhängig (verschiedene rechte Koordinaten). Die beiden Relationen in Farbe 0 können an demselben Punkt oder an zwei verschiedenen Punkten liegen; im zweiten Fall sind ihre Träger disjunkt.

**Nachgerechnet.** `support678.py` zählt Mitgliedschaftsmuster der drei gewählten Basisvektoren wie oben, mit allen drei Nichtnullrelationen $a,b,a+b$ der ersten Farbe und der Relation $d$ der zweiten. Es entfallen schon analytisch die 303 abhängigen Trägerzählungen. Von 3971 unabhängigen Trägerzählungen bleiben höchstens 1403 mit einem der sechs Punkt-Typen. Die aggregierten Schnitte wurden zunächst mit den eindeutig bestimmten linken Matrizen und sonst Einzelindizes gerechnet. Für 607 nach dieser Rechnung noch zugelassene Träger/Punkt-Typ-Paare mit höchstens 1000 möglichen Auswahlen tatsächlich vorkommender linker Matrixtypen wurde auch diese Aufzählung ausgeführt. 1293 Paare wurden bei größerer Auswahl bewusst **ohne diesen zusätzlichen Test** behalten. Dies ist ein oberes Restregister für Trägerformen, kein Volltest der 1403 Formen. Durch die Wahl von $a,b$ kann dieselbe Geometrie in mehreren Zählungen vorkommen; die Zahlen sind keine Isomorphieklassenzahlen.

## 4. Kleine Rechtsquotienten über alle Zeilen

### 4.1 Ein allgemeiner kleiner Schnitt über einem binären Körper

**Hergeleitet.** Wählt man die 21 reinen Paar-Rechten (einen pro Paarpfad, ggf. mit Wiederholungen) und wertet sie mit allen Funktionalen auf $X$ aus, erhält man einen binären linearen Code der Länge 21 und Dimension 13. Die Dimension ist 13, da der gesamte reine Rechtsspann $X$ ist. Dieser Code besitzt ein Nichtnullwort mit Gewicht höchstens vier.

Elementarer Nachweis: Hätte er Mindestabstand $d\ge5$, punktiere auf dem Träger eines Minimalworts. Der Kern der Punktierung ist genau dessen Gerade (ein anderes von null verschiedenes Wort mit Träger darin hätte dasselbe Gewicht und wäre binär dasselbe Wort). Der Restcode hat Dimension zwölf und Länge $n=21-d\le16$. Jedes Nichtnullwort des Restcodes hat Gewicht mindestens $d-\lfloor d/2\rfloor\ge3$, indem man für einen Lift entweder ihn oder seine Summe mit dem Minimalwort wählt. Die Kugeln vom Radius eins müssen disjunkt sein; notwendig $2^{12}(1+n)\le2^n$. Schon bei $n=16$ ist dies falsch, erst recht bei kleinerem $n$ (bei $n<12$ scheitert bereits die Dimension). Widerspruch.

Es gibt also stets einen Rechtsquotienten der Breite eins, auf dem die Summe der drei reinen Farbränge höchstens vier ist. **Auch wenn der Quotient ein inaktives Ω nicht rechts tötet**, liegt dessen projiziertes Produkt bereits im projizierten Paarspann: Die beiden binären rechten Koordinaten haben, falls nicht beide null, genau zwei nichtnullige Farbwerte. Bei $x'=0,y'=1$ beispielsweise ist das Produkt die Summe der Paarpartner $(q,q)\otimes(0,1)$ und $(p+q,0)\otimes(0,1)$. Die zwei anderen Fälle folgen durch Farbwechsel. Damit muss jede solche Einerprojektion den ganzen Zielausgaberaum mit den projizierten Paaren, zwei Paketen und denselben aktiven Schlüsseln erzeugen.

**Hergeleitet.** Wenn $j\le12$ hat man einen weiteren gezielten Schnitt: Wähle eine Hyperebene $H_0$ durch $J$ und $12-j$ zusätzliche reine Rechte, unabhängig modulo $J$. Solche Rechte gibt es wegen des vollen reinen Rechtsspanns. Außer den $D_{\rm in}$ inaktiven Pfaddimensionen verschwinden damit mindestens $12-j$ weitere reine Dimensionen. Die Summe der reinen Ränge im Einerquotienten ist höchstens
$$21-D_{\rm in}-(12-j)=9+j-D_{\rm in}.\tag{4}$$
In der straffen Zeile $j=12,D_{\rm in}=20$ ist es genau eine reine Richtung. Bei beiden Paketpunkten und dieser reinen Richtung muss der äußere Spann drei sein: Sonst finden auch die nichtnull projizierten Ω nur linke Punkte in dieser Ebene, da die Rohgleichungen alle nichtnulligen Farbkomponenten dort haben und ein nichtverschwindender Ω-Binärrechtswert zwei sichtbare Farben hat. Die vollständige Ausgabe wäre nicht erreichbar. Daher sind die Paketpunkte verschieden und die eine reine Richtung liegt außerhalb ihrer Ebene.

### 4.2 Gemeinsamer endlicher Test im Einerquotienten

**Hergeleitet.** Bei (4) gleich eins normiere $P=1,Q=2,R=4$ im Fano-Raum und probiere jede mögliche Nullfarbe der zusätzlichen reinen Richtung (inaktiver Rang $r_c$, ganze $\beta_c=r_c+1$ für diese Farbe, unverändert sonst). Pro Einerbild sind sechs Paket-Rechtsbits zu wählen. Für einen aktiven Schlüssel werden alle vier rechten Paare $(x',y')$ in den drei Rohgleichungen geprüft. Die ursprüngliche Schlüsselwahl muss dieselben Quer-/Normalen- und gemeinsamen Rangbedingungen aus §2 erfüllen, und im Nichtnullfall dieselben Kontraktionsbedingungen aus pi-vier-theta-zwei §4. Sie muss im Einerbild die volle Ausgabe enthalten und Produktrang mindestens sechs aufspannen.

Bei der straffen Achterzeile kann zusätzlich mit der Untergrenze 59 in Breite zwölf gearbeitet werden. Gruppiere die ursprünglichen Produkte nach gleicher Linker. Die Summe $G$ der projizierten Gruppenränge erlaubt $64-G$ einfache Schnittgeneratoren durch Reihenoperationen innerhalb der Gruppen. Wähle aus den projizierten Gruppenbasen eine Relationsbasis der Dimension $G-r_{\rm proj}$. Jede gehobene Relation ist ein Tensor von Rang höchstens dem Rang der tragenden linken Matrizen (ggf. muss er in so viele einfache Tensoren zerlegt werden). Ein minimales Gewichts-Basisverfahren im binären Relationsraum liefert also eine obere Länge für den Resttensor. Beträgt diese höchstens 58, widerspricht dies dem Eingang 59. Die tatsächliche gehobene Relation kann kleineren Rang haben; benutzt wird ausschließlich die großzügige Obergrenze. Das Programm spart die Aufzählung, wenn schon die Zahl der Relationsvektoren mit Gewicht mindestens zwei zeigt, dass dieser Test keinen Ausschluss liefern kann.

**Nachgerechnet.** `tightone.py` kombiniert den Einer-Test mit den Nichtnullkeilen und dem gemeinsamen Paarquotientenrang aus §2. Für die drei straffen j=12-Achterzeilen verbleiben:
- (5,7,8): fünf von sieben Breitensignaturen;
- (6,6,8): drei von fünf;
- (6,7,7): drei von fünf.

Die erhaltenen Nichtnullmodelle dieser drei Zeilen sind weiter eingeschränkt; die genaue Modellliste steht in der beigefügten JSONL-Datei. `tightgeneral.py` wendet den Ein-Richtungs-Schnitt auf den Siebenerrand mit $j=12,D_{\rm in}=20,r=(6,7,7)$ an: drei statt fünf Breitensignaturen. Für andere kleine $\kappa_0$ wurde in diesem Lauf der gemeinsame Schlüsseltest §2 verwendet, nicht jeder mögliche mehrreine Einerquotient.

`code4.py` benutzt den neuen Code-Schnitt aus §4.1 für die vier noch vorhandenen j=13-Zeilen (die inaktiven Ω werden dort nicht als zusätzliche neue Spalten gezählt). Es probiert die reinen Subräume bis zur Summe der Ränge vier, mit Symmetrie des Stabilisators der Paketpunkte. Bei mehreren möglichen projizierten Rechten pro Schlüssel wird deren ganzer Spann als großzügige Obermenge erlaubt. Auf diesem Niveau fällt keine weitere Breitensignatur. Der Code-Schnitt ist unabhängig von der Wahl des inaktiven Rechtsspanns und steht für weitere Angriffe zur Verfügung.

## 5. Der Sieben-Slot-Test bei (6,7,8)

### 5.1 Die eine tatsächlich nötige Zusatzrichtung

**Hergeleitet.** Wir verwenden die straffe Lage von §3.2. Projektion auf $X/W_0\cong W_1$ hat Breite sieben. Die acht Farb-1-Endpunkte erzeugen $W_1$; ihre eindeutige Relation liegt an einem festen linken Punkt $R_*$. Entferne einen Index aus dem Relationsträger und verwende die übrigen sieben rechten Endpunkte als Koordinatenbasis. Im Slot $i$ haben die zwei reinen Pfade aus den inaktiven Ω die Punkte $R_i,S_i$ (Farben 1,2), mit $R_i\ne S_i$. Die Farbe 0 verschwindet. Die entfernte Farbe-1-Richtung erzeugt keinen weiteren Tensor, weil ihr Trägerpunkt konstant $R_*$ ist. In Farbe 2 bleibt genau eine eventuell zusätzliche reine Richtung
$$T_*\otimes\sum_i b_i e_i,$$
wobei $b_i\in\mathbb F_2$, $b_i=1$ nur bei $R_i=R_*$, und $(R_*,T_*)$ unabhängige Punkte sind. Dies ist nicht das ältere Modell aus acht vollständig freien Slots.

Sei $n_i$ die binäre Normale auf $\langle R_i,S_i\rangle$. Nach Wegrechnen der zwei reinen Slot-Richtungen bleibt pro Slot ein Ausgabebit. Die Zusatzrichtung gibt die gemeinsame Ausgabespalte $w=(b_i n_i(T_*))_i$. Sie darf nicht pro Ω und Slot unabhängig neu gewählt werden. Ein Schlüssel $(p,q,t_0,t_1)$ hat im Slot nun die Rohgleichungen
$$
\begin{aligned}
p x &= \sum_k t_{0k}P_k a_{k0},\\
q y &= \sum_k t_{1k}P_k a_{k1}+\lambda R_i,\\
(p+q)(x+y)&=\sum_k(t_{0k}+t_{1k})P_k a_{k2}+\mu S_i+\epsilon\,b_iT_*.
\end{aligned}
$$
Für jeden Schlüssel ist $\epsilon$ ein einziges, globales Bit. $\lambda,\mu$ dürfen slotweise variieren. Die Paketrechten in den Slots bestehen aus sechs Bits.

Wie im D'Ambrosio-Bericht erhält man nach Korrektur der Rohpfade die beiden Paketspalten $m_k=n_i(P_k)(a_{k0}+a_{k1}+a_{k2})$ und die aktive Ausgabespalte
$$z=n_i(q)x+\sum_k t_{1k}n_i(P_k)(a_{k1}+a_{k2}).\tag{5}$$
Die Zusatzrichtung kann in der Ausgabe durch die Spalte $w$ abgezogen werden. Die ganze Sieben-Slot-Matrix $(m_1,m_2,w,z_1,\ldots,z_8)$ muss Rang sieben haben. Inaktive Ω liefern nach Korrektur modulo den reinen Ausgaben nichts, denn im Quotienten ist $x=0$.

### 5.2 Die gemeinsame Rangbilanz wird jetzt straff

**Hergeleitet.** Bei r=(6,7,8) sind die minimalen Quotientenränge $d_0=6,d_1=4$. Da $W_0+W_1=X$, hat das gemeinsame Bild nach (1) mindestens Rang zehn, genau die Dimension des ganzen Restquotienten $Q$. Das setzt auch den Rang von $w$ auf eins fest: Wäre $w=0$, so wäre der erste Quotient mindestens sieben-, der zweite mindestens vierdimensional, also das gemeinsame Bild mindestens elfdimensional. Unmöglich.

Damit muss die Sieben-Slot-Matrix mit **demselben** Schlüsselvorrat und **demselben** Paketausgaberaum an die formale Koordinatenmatrix des zweiten Quotienten gekoppelt werden. Hänge deren formale Zeilen an (5) an, und setze die Zusatzspalte $w$ in diesen formalen Zeilen null. Die so entstehende Matrix hat elf Spalten und muss Rang elf haben: modulo $w$ muss ihr Rang mindestens zehn erreichen. Dies ist die tatsächlich gemeinsam bezahlte Rangforderung, nicht zwei sequentiell unabhängige Kapazitätstests.

Aus Rang sieben in den Slots folgt ebenso die alte Merkmalsbilanz $7\le 3\dim F_0+2+1$ (hier zwei Paketspalten und eine Zusatzspalte). Also $\dim F_0=2$, und die erste Rohgleichung erzwingt dieselbe Reduktion der Schlüssel wie in D'Ambrosio §5. Die beiden Paketrechtsbits in erster Farbe können nicht stets proportional sein.

**Nachgerechnet.** `slot7.py` erzeugt zu einem gegebenen Keil-/Transversalmodell alle erlaubten Schlüssel. Zu einem festen Zusatzpaar $(R_*,T_*)$ werden alle $R_i,S_i,b_i$ und sechs Paketbits eingesetzt. Zwei Slots mit gleichen **Ausgabezeilen und Kompatibilitätsmasken** sind für den großzügigen Rangtest austauschbar; nötig sind sieben unabhängige Zeilen. Der gemeinsame zweite Quotient aus (2) und (5) wird bei jeder Erweiterung des Schlüsselsatzes mitgeführt (Rang elf als Vollziel). Für die gewählte Paketpunktlage verschieden verbleiben vor dem Slot-Test 44 unterschiedliche (Schlüsselvorrat, Transversaltyp)-Paare; exakte Symmetrieprüfung reduziert 42 auf 15 mögliche Zusatzpaare. Der Suchlauf hält bei einem lokalen Rangmodell an. **Es bleibt ein solches Modell**, d.h. die beiden bisherigen Werkzeuge allein schließen die Zeile nicht aus.

### 5.3 Der zweite, rohe Lift ist endlich

**Hergeleitet.** Für einen fest gewählten Achter-Schlüsselsatz können wir diese Ausnahmeachse nun exakt an die übrige Breite koppeln. Schreibe die sieben Slots als $y_i=e_i$ in $W_1$; der achte Endpunkt ist $y_8=\sum b_i e_i$. Dann sind die unbekannten Farbe-0-Endpunkte $x_i$ genau die Bilder der acht Einheitsvektoren im Quotienten $\mathbb F_2^8/\mathcal R_0$ der Breite sechs. Der Relationsträger $\mathcal R_0$ ist zweidimensional und spaltet nach $p_i=R_i+S_i$. Alle solcher Räume können erzeugt werden, indem man zwei unabhängige monochromatische Trägervektoren wählt, die weder selbst noch in ihrer Summe ein Einheitsvektor sind. Die übriggebliebenen Farbe-2-Endpunkte sind $x_i+y_i$.

Das liefert $X=W_0\oplus W_1$ und alle drei reinen Räume exakt. Zu verlangen sind ihre Ränge (6,7,8), der reine Geradenschnitt $f_1=1$ und der Rang 29 des Spanns von reinen Paardifferenzen und acht korrigierten inaktiven Ausgaben. Für feste solche Daten ist der Rest ein **einziges lineares System**:
- Die sechs Paketrechte haben in $W_1$ bereits festgelegte Bits; ihre noch fehlenden $W_0$-Koordinaten bilden 36 gemeinsame Variablen.
- Für jeden Schlüssel wird die Rohgleichung modulo dem konkreten $B_0\oplus B_1\oplus B_2$ gelöst. Dies ist eine lineare Abbildung von $X^2$ in den Pfadraum; ihre Bildbedingungen ergeben lineare Gleichungen an dieselben 36 Variablen.
- Die transversalen Null- und Gleichheitsbedingungen werden ebenfalls linear eingesetzt. Forderungen nach Nichtnullheit/Unabhängigkeit können zunächst ausgelassen werden (größerer Lösungsraum). Ebenso wird die zuvor ausgewählte $\epsilon$-Realisierung im zweiten Lift nicht erzwungen, sondern jede rohe Realisierung zugelassen.
- Bei Konsistenz ist die Ausgabespalte für einen Schlüssel modulo dem Raum $K$ aus §2 unabhängig von der Wahl der Rechtslösung. Ihre Differenz ist eine inaktive einfache Stelle mit gleicher linker Matrix; deren Ausgabe muss wegen Maximalität von $\kappa_0$ in $K$ liegen, sonst kann die Basis mehr aktive gegen inaktive Stellen austauschen. Dies lässt sich für jeden benutzten Schlüssel durch die ganze lineare Kernbasis kontrollieren. Die zwei Paket- und acht aktiven Ausgaben müssen im zehn-dimensionalen $E/K$ Rang zehn haben.

Die konkrete Realisierung des inaktiven Raums und die gemeinsamen rohen Rechte sind hier der wesentliche Zusatz, den das Slotmodell allein auslässt.

### 5.4 Der vollständig gezählte feste Schlüsselrest

**Nachgerechnet.** Als nichttriviale Negativkontrolle und als ausgeschlossener Teilfall dient der folgende im gemeinsam gekoppelten Sieben-Slot-Test tatsächlich zugelassene Achter-Schlüsselvorrat. Verschiedene Punkte $P=1,Q=2$, Transversaltyp (4,3,0) in der Reihenfolge aus pi-vier-theta-zwei §1; nichtnulliger Kontraktionstyp equal, die beiden zusätzlichen Normalkoeffizienten null. Zusatzpaar $R_*=1,T_*=2$. Fano-Punkte sind als Drei-Bit-Werte, Labels $t_0,t_1$ als Zwei-Bit-Werte angegeben. Die Schlüssel sind:

| p | q | t₀ | t₁ |
|--:|--:|--:|--:|
| 7 | 3 | 0 | 3 |
| 2 | 3 | 2 | 3 |
| 1 | 5 | 1 | 0 |
| 2 | 6 | 2 | 0 |
| 4 | 2 | 0 | 2 |
| 5 | 1 | 0 | 1 |
| 6 | 2 | 0 | 2 |
| 1 | 3 | 1 | 3 |

Die konkrete Zuordnung zu den alten Kontraktions-, Quer- und gemeinsamen Rangbedingungen der gewählten acht Schlüssel wird im Prüfer noch einmal nachgerechnet. Das ist also nicht bloß ein Schlüsselvorrat, dessen gemeinsam ausgewählte Teilmenge schon am ursprünglichen Querfilter scheitert.

`fullpicked.py` erzeugt für **diese feste achtgliedrige Menge und dieses feste Zusatzpaar** alle 51 physischen Slottypen, ohne verschiedene linke Paare zu identifizieren. Für jede der 256 möglichen globalen Zusatzbitwahlen wird die Menge kompatibler Slots gebildet. Gleiche Masken dürfen zusammengefasst werden. Es werden sämtliche Siebenmengen unabhängiger Ausgabezeilen mit gemeinsamer Rang-11-Bilanz aufgezählt (sowie die notwendige Nichtnullheit derjenigen Paketlabel, deren Rechte laut Transversaltyp bereits in $W_1$ liegen).

`lift7.py` zählt dann für jede physische Siebenmenge alle zweidimensionalen Relationsräume von Farbe 0 auf, konstruiert die rohen reinen Pfade und löst den gemeinsamen Lift aus §5.3. Es verwendet ausschließlich Zweierpotenzen als Vektor-Bitkodierung und Gauß-Elimination; keine Solver-Aussage und kein Zufallsfilter. Der Prüfer relaxiert sogar einige der Paket- und Zusatzbitbedingungen, wie oben beschrieben.

Ausgabe:
- 51 physische Slottypen, 17 verschiedene Kompatibilitätsmasken, maximal 15 Typen in einer beim Rangtest überlebenden Maske;
- zwei Masken überleben gemeinsamen Rang sieben und elf;
- 384 verschiedene zulässige physische Siebenmengen;
- 11.520 Datensätze scheitern am reinen geometrischen Rang-/Geradenschnitt;
- 23.040 Datensätze scheitern bereits an der Konsistenz des gemeinsamen linearen Systems.

Es bleibt für diese **festgelegte Schlüsselmenge und Zusatzrichtung** keine Ergänzung. Das ist ein vollständiger lokaler Teilfall des j=13-(6,7,8)-Modells und eine konkrete Falsifikation des scheinbar passenden gemeinsamen Slot-/Keilbildes. Andere Achter-Schlüsselmengen oder andere Zusatzpaare sind dadurch nicht entfernt; die numerische Zeile bleibt.

## 6. Transfer nach unten: zwei Zusatzrichtungen, nicht zwei unabhängige Modelle

**Hergeleitet.** Bei (7,7,7), j=13, κ₀=8 projiziere auf $X/W_0$, Breite sechs. Die inaktiven Endpunkte der beiden übrigen Farben projizieren auf dieselben acht rechten Vektoren, aus denen sechs unabhängige Slotachsen gewählt werden können. Über jeder Achse gibt es zwei unabhängige reine Punkte $R_i,S_i$. Jede der beiden übrigen Farben hat gesamten reinen Rang sieben, also nach dieser Basiswahl höchstens **eine** wirksame weitere reine Richtung. Nicht zwei unabhängige Zusatzrichtungen pro Farbe, obwohl zwei inaktive Achsen ausgelassen wurden. Diese zusätzliche Richtung kann jeweils als einfach projizierter reiner Pfad gewählt werden, da die projizierten Räume durch solche Pfade erzeugt sind.

Insgesamt entstehen daher sechs Slots mit höchstens zwei Zusatzspalten (je eine pro Farbe). Die gemeinsame Rohgleichung wie §5.1 erhält je ein Zusatzbit pro Schlüssel und pro solcher Richtung. Der volle Ausgaberaum modulo den zwei gewöhnlichen reinen Punkten muss durch dieselben Paket-, Zusatz- und Ω-Spalten erzeugt werden. Der neue Trägerschluss §3.1 entfernt den gemeinsamen rechten Schnitt und legt die möglichen Relationsträger dieses Modells erheblich enger fest. Eine vollständige Aufzählung aller zugehörigen Zwei-Zusatz-Lifts wurde nicht ausgeführt.

Allgemein lässt sich für einen gewählten Farbquotienten eine Basis des Bildes der inaktiven Endpunkte auswählen, gegebenenfalls weiter auf deren Spann quotientieren. Auf diesen Achsen gibt es zwei reine Richtungen pro Slot. Jedes weitere einfache reine Erzeugnis der übrigen Farben erzeugt höchstens eine gemeinsame Zusatzspalte und ein zugehöriges Korrekturbit pro Schlüssel. Es ist aber wesentlich, diese Bits beim Heben gemeinsam mit den rohen Relationen wieder zu koppeln. Bloß getrennte Rangtests für die beiden Farben leisten das nicht, wie §5.4 zeigt.

**Vermutet (gezielter Fortsetzungshebel).** Der nächste vollständige Rechner sollte die Trägerzählungen vor die Slot-Erzeugung setzen, und aus ihnen die zulässigen Ausnahmeachsen und die linke Punktbelegung erzeugen. Danach sollten die zulässigen Achter-Schlüssel **als Teilmengen** unter dem gemeinsamen Rangtest und nicht nur anhand der Größe des Schlüsselvorrats aufgezählt werden; für jede positive Maske folgt unmittelbar das gemeinsame lineare System aus §5.3. Die hier vorgenommene vollständige Falsifikation einer tatsächlich in der gemeinsamen Slot-/Keilbilanz positiven Schlüsselmenge rechtfertigt diese engere Arbeitsrichtung. Sie ist noch keine vollständige Aufzählung der j=13-Zeile.

## 7. Restregister

**Nachgerechnet.** Das Eingangsregister mit 73 Zeilen enthält die zwei aus dem D'Ambrosio-Bericht bereits entfernten Zeilen (8,12,(4,8,8)) und (8,13,(5,8,8)). Der neue Prüfer entfernt sie programmgesteuert und verarbeitet alle 71 übrigen Zeilen. Die nachfolgenden Rang- und Schnittfilter reduzieren die Breitensignaturen und die Keilmodelle, jedoch keine ganze numerische Zeile. Die exakten noch vorhandenen Breitensignaturen einschließlich der Keilmasken und Modellnamen stehen in `ref/rest-general.jsonl`. Die beiden neuen Trägerreduktionen sind zusätzliche Bedingungen an die entsprechenden Zeilen; sie sind nicht als manuelles Streichen einer numerischen Zeile eingerechnet.

Die kleinste Zeile nach Anzahl inaktiver Ω bleibt $\kappa_0=j=0$, $r=(0,0,0)$, $D_{\rm in}=0$. Die fünf Achterrand-Zeilen bleiben ebenfalls, mit den oben angegebenen engeren Bedingungen. Im folgenden Anhang stehen **alle** 71 Zeilen in der tatsächlichen programmgenerierten Reihenfolge. Die Spalten sind κ₀, j, r, D_in, Zahl der Breitensignaturen, Keilmaske (1/2 binär mit verschiedenen/gleichen Paketpunkten, 4/8 nichtnulliger Keil mit verschiedenen/gleichen Punkten).


```text
row, signature, nonzero model names, binary point variants:
input (71, 3963, 11969, 3946)
coupled (71, 3963, 11909, 3946)
code4 (71, 3963, 11909, 3946)
final (71, 3955, 11811, 3946)
remaining per kappa: [(0, 1), (1, 1), (2, 2), (3, 4), (4, 8), (5, 13), (6, 20), (7, 17), (8, 5)]
8 13 6,7,8 21 1 12
8 13 7,7,7 21 1 12
8 12 5,7,8 20 5 5
8 12 6,6,8 20 3 5
8 12 6,7,7 20 3 4
7 13 6,7,7 20 3 12
7 13 7,7,7 21 1 12
7 12 5,7,7 19 10 15
7 12 6,6,7 19 10 15
7 12 6,7,7 20 3 4
7 11 4,7,7 18 10 15
7 11 5,6,7 18 24 15
7 11 6,6,6 18 22 15
7 10 4,6,7 17 24 15
7 10 5,5,7 17 38 15
7 10 5,6,6 17 43 15
7 9 4,5,7 16 38 15
7 9 4,6,6 16 41 15
7 9 5,5,6 16 64 15
7 8 4,4,7 15 38 15
7 8 4,5,6 15 58 15
7 8 5,5,5 15 85 15
6 12 6,6,6 18 16 15
6 11 5,6,6 17 31 15
6 11 6,6,6 18 22 15
6 10 4,6,6 16 31 15
6 10 5,5,6 16 63 15
6 10 5,6,6 17 47 15
6 9 3,6,6 15 31 15
6 9 4,5,6 15 63 15
6 9 4,6,6 16 45 15
6 9 5,5,5 15 112 15
6 9 5,5,6 16 80 15
6 8 3,5,6 14 63 15
6 8 3,6,6 15 45 15
6 8 4,4,6 14 66 15
6 8 4,5,5 14 98 15
6 8 4,5,6 15 73 15
6 8 5,5,5 15 112 15
6 7 3,4,6 13 66 15
6 7 3,5,5 13 98 15
6 7 4,4,5 13 84 15
5 10 5,5,5 15 64 15
5 9 4,5,5 14 64 15
5 9 5,5,5 15 100 15
5 8 3,5,5 13 64 15
5 8 4,4,5 13 76 15
5 8 4,5,5 14 100 15
5 8 5,5,5 15 100 15
5 7 3,4,5 12 76 15
5 7 3,5,5 13 88 15
5 7 4,4,4 12 100 15
5 7 4,4,5 13 100 15
5 6 3,3,5 11 76 15
5 6 3,4,4 11 88 15
4 8 4,4,4 12 64 15
4 7 3,4,4 11 64 15
4 7 4,4,4 12 100 15
4 6 2,4,4 10 64 15
4 6 3,3,4 10 76 15
4 6 3,4,4 11 88 15
4 5 2,3,4 9 76 15
4 5 3,3,3 9 64 15
3 6 3,3,3 9 58 15
3 5 2,3,3 8 58 15
3 5 3,3,3 9 88 15
3 4 2,2,3 7 68 15
2 4 2,2,2 6 58 15
2 3 1,2,2 5 58 15
1 2 1,1,1 3 58 15
0 0 0,0,0 0 46 15
```

## 8. Reproduktion

**Nachgerechnet.** Der ZIP-Anhang enthält das unveränderte 73-Zeilen-Eingangsregister, die übernommenen kleinen binären Filterfunktionen (aus pi-vier-theta-zwei), die neuen Programme und sämtliche Referenzausgaben. `run.sh` führt die Filter, die Trägerzählungen und den ganzen rohen Lift der festgelegten acht Schlüssel in einem temporären Verzeichnis aus; am Ende werden alle 14 Referenzdateien (einschließlich der vollständigen JSONL-Restregister) byteweise verglichen. Kein externes Python-Paket, kein C++-Compiler, kein MILP und keine fremde Modellanfrage. Das gespeicherte lokale Slotmodell wird als Eingangszeuge für den vollständigen Lift benutzt; seine Erzeugung kann unabhängig mit `run-search.sh` wiederholt werden. Die Konsistenz der ausgewählten acht Schlüssel mit den gemeinsamen Quer-/Kontraktions-/Paarquotienten-Bedingungen wird im Hauptlauf nochmals getestet.

Voller Hauptlauf am 22.12. mit `PYTHONSAFEPATH=1`: **44,942 Sekunden**, Exitcode **0**, Ausgabe „Alle 14 Referenzvergleiche stimmen.“ Die separat reproduzierte Zusatzsuche mit `run-search.sh` benötigte **9,704 Sekunden**, Exitcode **0**, Referenzausgabe gleich.

Keine Aussage über irgendeinen anderen π′-Fall; keine Untersuchung der Breiten 14 oder 15. Keine Repo-Änderung.
