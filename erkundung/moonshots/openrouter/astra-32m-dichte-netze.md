> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.3-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 18.12.2026, 20:33
> - Batch: Auftrag openrouter:batch-1797621605-PRrlIGryj3HJ5W3AnS0B, abgegeben 18.12.2026, 20:20, fertig 18.12.2026, 20:24
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 26.136 · Ausgabe 19.738 (davon Denken 8.845) · gesamt 45.874
> - Kosten laut OpenRouter: 0,50 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

# Die Grenze \(54/11\) für Dreiecksatome mit Umleitungen und Sternbasen

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Für die unten definierte Klasse von Dreieckskernen mit beliebig gekoppelten Umleitungen gilt \(11r\ge54m\).** Die Umleitungen müssen nicht paarweise organisiert sein. | hergeleitet, §§1–5 | Unabhängige Gegenlesung der allgemeinen Klassenabgrenzung und der Dimensionsrechnung. |
| Bei einer Vervollständigung durch eine Ausgabebasis und ohne zusätzliche rechte Einschränkungen gilt \(m\ge 11T/2\), wobei \(T\) die Zahl der unabhängigen Atomgewichte ist. | hergeleitet, §5 | Keiner innerhalb der angegebenen Klasse. |
| Die Schranke kommt nicht aus der Anzahl der Punkte oder Geraden des Netzes, sondern aus einer Kapazität von höchstens vier unabhängigen Normalenbedingungen je zusätzlicher Sterndimension. | hergeleitet, §4 | Keiner innerhalb der angegebenen Klasse. |
| **Für den F108-Typ ist die Kegelschnitt-Kodimension wesentlich größer als bislang vermutet: Unter den in §6 angegebenen Voraussetzungen gilt \(\tau=m\), also beim 486er \(\tau=99\), nicht \(18\).** | hergeleitet relativ zu den Strukturdaten aus Anhang 3, §§6–7 | Unabhängiger Abgleich mit der konkreten Definition `F108` und direkte Kontrolle der Geradengewichte. |
| Eine Verkürzung auf \(481/98\) verlangt eine Änderung der Inzidenzstruktur. Eine bloße Neuverteilung der Umleitungspaare auf einem dichteren Netz genügt nicht. | hergeleitet, §8 | Konstruktion eines Kerns außerhalb der Klasse. |
| Eine exakte Konstruktion unter \(54/11\). | offen | Keine solche Konstruktion in diesem Bericht. |

**hergeleitet.** Ich verfolge die angebotene Alternative. Das Hindernis liegt bereits vor der Berechnung der Kegelschnitt-Kodimension: in der linearen Unabhängigkeit der Ausgabebedingungen eines vervollständigbaren Kerns.

**hergeleitet.** Der wesentliche Unterschied zum früheren Bericht besteht darin, dass ich jetzt die Umleitungen und die Sternbasen ausdrücklich in die Rechnung einbeziehe. Insbesondere setze ich nicht voraus, dass der rechte Auswertungsraum eine Summe von dreiecksgetragenen Teilräumen ist.

---

## 1. Das aus dem 486er rekonstruierbare Kernmodell

### 1.1 Kernterme und Sterne

**übernommen (Quelle: Anhang 3, §1 und JavaScript-Funktion `assemble`).** Ein Kernterm \(i\) verwendet drei kollineare, paarweise verschiedene projektive Punkte mit Vertretern

\[
g_i,\qquad h_i,\qquad g_i+h_i.
\]

Seine beiden Eingabefaktoren haben die Koeffizientenmatrizen

\[
A_i=(g_i,h_i),
\qquad
B_i=
\begin{pmatrix}
\rho_i\\
s_i
\end{pmatrix}.
\]

Bei den drei Farben des Kerns treten als rechte Eckenauswertungen die Formen

\[
s_i,\qquad -\rho_i,\qquad \rho_i-s_i
\]

auf.

**hergeleitet.** Ich bezeichne die drei Sternindizes des Terms mit \(v_0(i),v_1(i),v_2(i)\) und schreibe

\[
z_{i,v_0}=s_i,\qquad
z_{i,v_1}=-\rho_i,\qquad
z_{i,v_2}=\rho_i-s_i.
\]

Damit gilt immer

\[
\boxed{\sum_{v\ni i}z_{iv}=0.}
\tag{1}
\]

**hergeleitet.** Ein Sternindex ist zunächst ein kombinatorischer Index mit einem projektiven Punkt \(p_v\) und einer Farbe. Verschiedene Sternindizes dürfen denselben geometrischen Punkt besitzen. Die drei Punkte innerhalb eines Kernterms müssen dagegen verschieden sein.

**hergeleitet.** Sei \(n\) die Anzahl der Kernterme. Für einen Stern \(v\) mit Inzidenzmenge \(I_v\) setze

\[
J_v=\operatorname{span}\{z_{iv}:i\in I_v\},
\qquad
j_v=\dim J_v,
\qquad
j=\sum_v j_v.
\]

Eine Sternbasis benötigt je Basisrichtung zwei Produkte. Die Termzahl der betrachteten Bauart lautet daher

\[
\boxed{r=n+2j.}
\tag{2}
\]

### 1.2 Die notwendige Ausgabebedingung

**übernommen (Quelle: Anhang 3, §1, Test `(A1)`).** Beim 486er werden die Kernmatrizen \(g_i\otimes\rho_i\) zusammen mit den Sternbasismatrizen \(p_v\otimes d\), \(d\in J_v\), auf vollen Ausgaberang geprüft.

**hergeleitet.** Für die folgende Rechnung benötige ich nur die Spannbedingung

\[
\boxed{
\operatorname{span}\{g_i\otimes\rho_i:1\le i\le n\}
+
\sum_v p_v\otimes J_v
=
K^3\otimes (K^m)^*.
}
\tag{3}
\]

Insbesondere

\[
n+j\ge3m.
\]

Ich führe den nichtnegativen Überschuss

\[
\boxed{\sigma=n+j-3m\ge0}
\tag{4}
\]

ein.

**hergeleitet.** Bei einer tatsächlichen Ausgabebasis ist \(\sigma=0\). Im Folgenden lasse ich zunächst auch \(\sigma>0\) zu.

---

## 2. Die intrinsischen Atomgewichte

### 2.1 Gewichte aus den Sternrelationen

**hergeleitet.** Die Atomgewichte müssen für die Schranke nicht als zusätzliche Eingabedaten vorgegeben werden. Sie lassen sich aus den rechten Eckenauswertungen rekonstruieren.

Für jeden Stern definiere den Relationsraum

\[
D_v=
\left\{
(a_i)_{i\in I_v}:
\sum_{i\in I_v}a_i z_{iv}=0
\right\}.
\]

Dann ist

\[
\dim D_v=|I_v|-j_v.
\]

Wegen der drei Ecken jedes Kernterms folgt

\[
\sum_v\dim D_v=3n-j.
\tag{5}
\]

**hergeleitet.** Betrachte den Raum der global kompatiblen Sternrelationen

\[
D=
\left\{
a\in K^n:
a|_{I_v}\in D_v\text{ für sämtliche }v
\right\}.
\]

Setze

\[
T=\dim D.
\]

Nach Wahl einer Basis von \(D\) besitzt jeder Kernterm einen Gewichtsvektor

\[
w_i\in K^T,
\]

nämlich die Koordinaten der Auswertungsfunktion \(a\mapsto a_i\) auf \(D\).

**hergeleitet.** Für jeden Stern gilt damit die vektorwertige Relation

\[
\boxed{
\sum_{i\in I_v} w_i z_{iv}=0.
}
\tag{6}
\]

Die lokale Gewichtsdimension sei

\[
q_v=\dim\operatorname{span}\{w_i:i\in I_v\}.
\]

Da die Gewichtsrelationen im lokalen Relationsraum enthalten sind,

\[
q_v\le\dim D_v.
\tag{7}
\]

### 2.2 Die Breite des rechten Lösungsraums

**hergeleitet.** Für einen Stern sei \(S_v\subseteq K^{I_v}\) der Raum aller möglichen simultanen Auswertungswerte seiner Eckenauswertungen. Dann gilt

\[
S_v=D_v^\perp,\qquad \dim S_v=j_v.
\]

Betrachte die Summenabbildung

\[
\begin{aligned}
\partial:\bigoplus_v S_v&\longrightarrow K^n,\\
(x_{iv})&\longmapsto
\left(\sum_{v\ni i}x_{iv}\right)_i.
\end{aligned}
\]

Der Kern der dualen Abbildung besteht genau aus den global kompatiblen Relationen \(D\). Also

\[
\operatorname{rk}\partial=n-T.
\]

Folglich hat der Raum

\[
\mathcal S=\ker\partial
\]

die Dimension

\[
\boxed{\dim\mathcal S=j-n+T.}
\tag{8}
\]

**hergeleitet.** Die tatsächlichen rechten Spalten bilden wegen (1) einen Unterraum \(Z\subseteq\mathcal S\). Seine Dimension ist \(m\): Eine gemeinsame Nullrichtung aller rechten Eckenauswertungen wäre nach (3) auch eine gemeinsame Nullrichtung sämtlicher Ausgabematrizen.

Definiere daher

\[
\boxed{h=j-n+T-m\ge0.}
\tag{9}
\]

Damit

\[
j=m+n-T+h.
\tag{10}
\]

**hergeleitet.** Der Parameter \(h\) misst hier die zusätzlichen Einschränkungen der rechten Spalten gegenüber dem durch sämtliche lokalen Sternrelationen und die Termgleichungen (1) zugelassenen Raum.

### 2.3 Die Einsparung als Identität

**hergeleitet.** Aus (2), (4) und (10) folgen die beiden Darstellungen

\[
r=6m-n+2\sigma
\tag{11}
\]

und

\[
r=3n+2m-2T+2h.
\tag{12}
\]

Durch Eliminieren von \(n\) erhält man mit \(k=5m-r\)

\[
\boxed{T=2k+h+3\sigma.}
\tag{13}
\]

**hergeleitet.** Insbesondere liefert eine Vervollständigung mit \(\sigma=h=0\) exakt ein eingespartes Produkt je zwei unabhängige Atomgewichte. Das ist eine Identität des Kernmodells, keine Kegelschnittabschätzung.

---

## 3. Eine zusätzliche notwendige Bedingung: Unabhängigkeit der Normalenbedingungen

**hergeleitet.** Für jeden Kernterm sei \(L_i\) seine projektive Gerade und

\[
\lambda_i\in(K^3)^*\setminus\{0\}
\]

eine Normalenform, also

\[
\lambda_i(g_i)=\lambda_i(h_i)=0.
\]

Die folgende Abbildung ist der zentrale zusätzliche Rangtest.

### 3.1 Definition des Normalenoperators

**hergeleitet.** Jeder Term besitzt einen zweidimensionalen Raum

\[
E_i=
\left\{
(c_{iv})_{v\ni i}:
\sum_{v\ni i}c_{iv}=0
\right\}.
\]

Setze \(E=\bigoplus_i E_i\), also \(\dim E=2n\).

Definiere

\[
\begin{aligned}
\Lambda:E&\longrightarrow
\bigoplus_v\big((K^3)^*\otimes D_v^*\big),\\
(c_{iv})&\longmapsto
\left(
a\mapsto
\sum_{i\in I_v}c_{iv}a_i\lambda_i
\right)_v.
\end{aligned}
\tag{14}
\]

**hergeleitet.** Für einen Stern, dessen sämtliche Relationen bereits von seinen Gewichten erzeugt werden, ist sein Beitrag einfach

\[
\sum_{i\in I_v}c_{iv}\lambda_i\otimes w_i.
\]

Für die allgemeine Rechnung bleiben zunächst sämtliche lokalen Relationen erhalten.

### 3.2 Untere Rangschranke aus der Ausgabebedingung

**hergeleitet.** Es gilt

\[
\boxed{\operatorname{rk}\Lambda\ge2n-3h.}
\tag{15}
\]

**hergeleitet.** Sei dazu \(c\in\ker\Lambda\). Bilde die vektorwertigen Eckenauswertungen

\[
x_{iv}=c_{iv}\lambda_i.
\]

Die Definition von \(\Lambda\) bedeutet, dass an jedem Stern jede der drei Koordinaten von \(x\) in \(S_v\) liegt. Wegen \(c\in E\) verschwinden außerdem die drei Koordinatensummen an jedem Term. Daher

\[
x\in(K^3)^*\otimes\mathcal S.
\]

**hergeleitet.** Angenommen, sogar

\[
x\in(K^3)^*\otimes Z.
\]

Dann wäre \(x\) die Auswertung eines linearen Funktionals auf dem Ausgaberaum. Auf jedem Sternbasisvektor verschwindet dieses Funktional, denn für jeden inzidenten Term gilt

\[
x_{iv}(p_v)=c_{iv}\lambda_i(p_v)=0.
\]

Ebenso verschwindet es auf \(g_i\otimes\rho_i\), da \(\rho_i=-z_{i,v_1}\) und \(\lambda_i(g_i)=0\).

Nach (3) muss das Funktional null sein. Somit ist \(x=0\) und folglich \(c=0\).

**hergeleitet.** Wir erhalten also eine Injektion

\[
\ker\Lambda
\hookrightarrow
(K^3)^*\otimes(\mathcal S/Z).
\]

Der Zielraum hat Dimension \(3h\). Daraus folgt (15).

**hergeleitet.** Besonders wichtig ist der Fall \(h=0\):

\[
\boxed{\operatorname{rk}\Lambda=2n.}
\tag{16}
\]

Dann müssen sämtliche zwei Normalenbedingungen jedes einzelnen Kernterms gemeinsam unabhängig sein.

---

## 4. Die geometrische Kapazität der Dreiecksatome

### 4.1 Die betrachtete Klasse

**hergeleitet.** Ich formuliere die Voraussetzungen ausdrücklich, damit die Reichweite des Hindernisses überprüfbar bleibt.

Ich zerlege die Sterne in alte Sterne \(O\) und zusätzliche Umleitungssterne \(N\). In einer Basis der intrinsischen Atomgewichte aus §2 gelte:

1. **Dreiecksatom.** Zu jedem Atom \(t\in\{1,\ldots,T\}\) gehören genau sechs alte Sterne \(P_t\). Sie liegen auf drei nicht konkurrenten Geraden, auf jeder drei Punkte. Die sechs Punkte bestehen aus den drei Dreiecksecken und je einem weiteren Punkt auf jeder Seite.

2. **Reine Terme.** Die drei Seiten jedes Atoms treten als Kernterme mit Gewicht \(e_t\) auf.

3. **Alte Gewichtsunterstützung.** Ist \((w_i)_t\ne0\), so gehört jeder alte Stern des Terms zu \(P_t\).

4. **Umleitungsbauart.** Jeder nicht reine Kernterm besitzt zwei alte Sterne und einen zusätzlichen Stern. Die beiden alten Sterne sind verschieden.

5. **Farben.** Die drei Sterne eines Terms haben verschiedene Farben, und die Farbe eines Sterns ist unabhängig vom inzidenten Term.

**hergeleitet.** Ich benötige außerdem die folgende Nichtentartungsbedingung: Eine benutzte Gerade, die drei Punkte von \(P_t\) enthält, ist eine der drei Atomseiten. Für das Neun-Punkte-Netz folgt diese Bedingung aus der später beschriebenen Inzidenzstruktur.

**hergeleitet.** Die Voraussetzungen verlangen ausdrücklich nicht:

- genau zwei Terme je Umleitungsstern;
- eindimensionale Umleitungsgewichte;
- genau zwei Atome im Träger eines Umleitungsgewichts;
- verschiedene geometrische Punkte für verschiedene Umleitungssterne;
- ein Netz mit neun Punkten;
- ein festes Verhältnis von Umleitungen zu Atomen.

**hergeleitet.** Damit enthält die Klasse auch Kopplungen, bei denen ein zusätzlicher Stern zahlreiche Atome mit beliebigen linearen Gewichten gleichzeitig verbindet.

### 4.2 Die Kosten der alten Sterne

**hergeleitet.** Für einen alten Stern \(v\) enthält sein Gewichtsraum sämtliche \(e_t\) mit \(v\in P_t\), weil die reinen Seiten des Atoms vorhanden sind. Weitere Gewichtskomponenten sind nach Voraussetzung 3 ausgeschlossen.

Daher

\[
q_v=\#\{t:v\in P_t\}.
\]

Summieren über alle alten Sterne ergibt

\[
\boxed{\sum_{v\in O}q_v=6T.}
\tag{17}
\]

**hergeleitet.** Für die zusätzlichen Sterne setze ich

\[
d=\sum_{v\in N}q_v.
\]

Der Überschuss der tatsächlichen lokalen Relationsräume gegenüber den Gewichtsrelationen sei

\[
b=\sum_v(\dim D_v-q_v)\ge0.
\]

Nach (5) und (17) gilt die exakte Gleichung

\[
\boxed{3n-j=6T+d+b.}
\tag{18}
\]

### 4.3 Geometrisches Lemma für einen Umleitungsstern

**hergeleitet.** Fixiere ein Atom \(t\). Bezeichne seine drei zusätzlichen Seitenpunkte mit \(A,B,C\), seine drei Eckpunkte mit \(X,Y,Z\).

Die Geraden durch zwei seiner sechs Punkte sind von nur zwei Arten:

- die drei Atomseiten;
- die drei Verbindungsgeraden \(AB,BC,CA\).

Denn jedes Punktpaar mit mindestens einem Eckpunkt liegt auf einer Atomseite.

**hergeleitet.** Sei jetzt \(p\) der geometrische Punkt eines Umleitungssterns. Für eine Umleitung mit Gewichtskomponente \(t\) muss die betreffende Gerade durch \(p\) und zwei verschiedene alte Punkte aus \(P_t\) gehen, die beide von \(p\) verschieden sind.

Dafür kommen höchstens zwei verschiedene Geraden infrage.

**hergeleitet.** Die Fallunterscheidung lautet:

- Liegt \(p\) außerhalb der sechs Punkte, kann es auf höchstens einer Atomseite und höchstens einer der drei Verbindungsgeraden liegen. Zwei Atomseiten schneiden sich in einem Eckpunkt; zwei Verbindungsgeraden schneiden sich in einem der drei Seitenpunkte.
- Ist \(p\) ein Eckpunkt, kommen höchstens die beiden dort zusammentreffenden Atomseiten infrage. Keine Verbindungsgerade zweier zusätzlicher Seitenpunkte geht durch diesen Eckpunkt.
- Ist \(p\) ein zusätzlicher Seitenpunkt, können die beiden Verbindungsgeraden durch diesen Punkt nicht benutzt werden, weil ihnen dann der zweite von \(p\) verschiedene alte Punkt fehlt.

Die Nichtentartungsbedingung verhindert dabei eine zusätzliche benutzte Gerade durch alle drei Seitenpunkte.

**hergeleitet.** Somit gilt:

\[
\boxed{
\text{Je festem Paar }(v,t)
\text{ werden höchstens zwei verschiedene Umleitungsgeraden benutzt.}
}
\tag{19}
\]

Das ist die geometrische Stelle, an der die Dreiecksbauart in die Schranke eingeht.

### 4.4 Mehrdimensionale Umleitungsgewichte helfen nicht über die Kapazität hinaus

**hergeleitet.** Fixiere einen zusätzlichen Stern \(v\). Für jede dort benutzte Gerade \(L\) sei

\[
W_{v,L}=
\operatorname{span}\{w_i:
i\text{ benutzt }v\text{ auf }L\},
\]

und

\[
W_v=\sum_L W_{v,L},\qquad \dim W_v=q_v.
\]

Wähle \(q_v\) Atomkoordinaten, deren gemeinsame Projektion auf \(W_v\) injektiv ist. Solche Koordinaten erhält man durch eine Pivotwahl.

**hergeleitet.** Für jeden Teilraum \(W_{v,L}\) ist diese Projektion ebenfalls injektiv. Daher ist seine Dimension höchstens die Anzahl der gewählten Pivotkoordinaten, die auf \(W_{v,L}\) nicht identisch null sind.

Nach (19) wird jede Pivotkoordinate auf höchstens zwei verschiedenen Geraden benutzt. Also

\[
\boxed{
\sum_L\dim W_{v,L}\le2q_v.
}
\tag{20}
\]

**hergeleitet.** Diese Ungleichung ist der Grund, warum eine mehrdimensionale Kopplung am selben Umleitungsstern die Dichte nicht automatisch verbessert. Ein Gewichtsraum der Dimension zwei darf mehr verschiedene Geraden tragen als ein eindimensionaler, aber nicht mehr als doppelt so viele unabhängige Geradengewichte.

### 4.5 Obere Rangschranke für den Normalenoperator

**hergeleitet.** Ersetze in (14) zunächst die vollständigen lokalen Relationsräume durch die von den Gewichten erzeugten Relationsräume. Den entsprechenden Operator bezeichne ich mit \(\Lambda_w\).

Die drei reinen Terme eines Atoms liefern zusammen höchstens sechs Dimensionen. Bezeichne ihren gesamten Bildraum mit \(P\). Dann

\[
\dim P\le6T.
\tag{21}
\]

**hergeleitet.** Betrachte alle Umleitungen an einem festen zusätzlichen Stern \(v\) auf einer festen Geraden \(L\). Modulo \(P\) hängt ihr gemeinsamer Beitrag von höchstens zwei Vektoren aus \(W_{v,L}\) ab.

Der Grund dafür ist:

- Alle zugehörigen Normalen sind proportional.
- Die drei Koeffizienten \(c_{iv}\) eines Terms haben Summe null.
- Für jede Atomkomponente liegt entweder ein festes Paar alter Punkte vor oder eine Atomseite. Im zweiten Fall lassen sich Unterschiede in der Wahl der alten Punkte durch den reinen Seitenterm beseitigen.

Damit ist der Bildbeitrag dieser Gruppe modulo \(P\) höchstens

\[
2\dim W_{v,L}.
\]

**hergeleitet.** Mit (20) und (21) folgt

\[
\operatorname{rk}\Lambda_w
\le
6T+2\sum_{v\in N}\sum_L\dim W_{v,L}
\le6T+4d.
\tag{22}
\]

**hergeleitet.** Die zusätzlichen lokalen Relationsdimensionen, die in \(b\) gezählt werden, ergänzen im Ziel des Normalenoperators höchstens drei Dimensionen je Relation. Also

\[
\boxed{\operatorname{rk}\Lambda\le6T+4d+3b.}
\tag{23}
\]

**hergeleitet.** Zusammen mit (15) entsteht die entscheidende Kapazitätsschranke

\[
\boxed{2n\le6T+4d+3b+3h.}
\tag{24}
\]

**hergeleitet.** Im Fall vollständiger Gewichtsräume und vollständiger rechter Spalten, also \(b=h=0\), lautet sie besonders einfach:

\[
\boxed{n\le3T+2d.}
\tag{25}
\]

**hergeleitet.** Anders formuliert: Nach den drei reinen Termen pro Atom kann eine zusätzliche Sterndimension höchstens zwei weitere unabhängige Kernterme tragen. Eine beliebig komplizierte Mischung von Atomgewichten ändert daran nichts.

---

## 5. Eliminieren der Hilfsdimensionen: die Grenze \(54/11\)

### 5.1 Der Fall ohne Schlupf

**hergeleitet.** Zunächst seien

\[
\sigma=h=b=0.
\]

Dann liefern (10) und (18)

\[
m=2n-5T-d.
\tag{26}
\]

Aus der Ausgabebasisbedingung und (10) folgt außerdem

\[
n=m+\frac T2.
\tag{27}
\]

Einsetzen in (26) ergibt

\[
d=m-4T.
\tag{28}
\]

**hergeleitet.** Die Kapazitätsschranke (25) verlangt somit

\[
m+\frac T2
\le
3T+2(m-4T).
\]

Nach Umstellen:

\[
\boxed{m\ge\frac{11}{2}T.}
\tag{29}
\]

**hergeleitet.** Wegen (13) gilt in diesem Fall \(T=2k\). Folglich

\[
m\ge11k.
\]

Das ist äquivalent zu

\[
\boxed{r\ge\frac{54}{11}m.}
\tag{30}
\]

**hergeleitet.** Die minimale Spaltenzahl von \(5{,}5\) je Atom ist damit keine Besonderheit der Größe des Neun-Punkte-Netzes. Sie folgt aus dem Zusammenspiel von sechs alten Sterndimensionen je Atom, zwei unabhängigen Normalenbedingungen je Kernterm und der geometrischen Kapazität der Umleitungen.

### 5.2 Die allgemeine Rechnung mit Überschüssen

**hergeleitet.** Die zusätzlichen Parameter \(\sigma,h,b\) ermöglichen keine Verbesserung der Steigung.

Aus (10) und (18) folgt

\[
d=2n-5T-m-h-b.
\tag{31}
\]

Einsetzen in (24) liefert

\[
\begin{aligned}
2n
&\le6T+4(2n-5T-m-h-b)+3b+3h\\
&=8n-14T-4m-h-b.
\end{aligned}
\]

Somit

\[
\boxed{6n\ge14T+4m+h+b.}
\tag{32}
\]

**hergeleitet.** Mit (12) ergibt das

\[
\begin{aligned}
7r
&=21n+14m-14T+14h\\
&\ge15n+18m+15h+b.
\end{aligned}
\tag{33}
\]

Nach (11) gilt

\[
n=6m-r+2\sigma.
\]

Daher

\[
7r
\ge
15(6m-r+2\sigma)+18m+15h+b.
\]

Also

\[
\boxed{
22r\ge108m+30\sigma+15h+b.
}
\tag{34}
\]

**hergeleitet.** Insbesondere folgt der angekündigte Satz.

> **hergeleitet — Hindernis für Dreiecksatome mit Umleitungen.**  
> Für jeden Kern, der die Bedingungen aus §§1 und 4.1 mit den intrinsischen Atomgewichten aus §2 erfüllt, gilt
> \[
> \boxed{11r\ge54m.}
> \]
> Die Anzahl der Atome, der alten Sterne, der zusätzlichen Sterne und der benutzten Geraden ist beliebig. Auch die Gewichtsdimensionen an den zusätzlichen Sternen sind beliebig.

**hergeleitet.** Eine Gleichheit bei \(54/11\) verlangt notwendig

\[
\sigma=h=b=0,
\]

zusammen mit der Ausschöpfung der Normalenkapazität in (22).

### 5.3 Die scharfe Parameterfamilie

**hergeleitet.** Für Gleichheit sind alle Größen durch \(T\) festgelegt:

\[
\begin{array}{c|c}
\text{Größe}&\text{notwendiger Wert}\\
\hline
\text{Breite }m&11T/2\\
\text{Kernterme }n&6T\\
\text{reine Kernterme}&3T\\
\text{umgeleitete Kernterme}&3T\\
\text{zusätzliche Gewichtsdimension }d&3T/2\\
\text{Sternbasisdimension }j&21T/2\\
\text{Produkte }r&27T\\
\text{Einsparung }k&T/2
\end{array}
\]

**hergeleitet.** Insbesondere ist der Quotient von umgeleiteten Kerntermen zu zusätzlicher Gewichtsdimension im Gleichheitsfall exakt zwei. Die Organisation in Umleitungspaaren trifft somit eine durch die Normalenbedingungen vorgegebene Kapazität.

**übernommen (Quelle: Anhänge 1 und 3).** Die dort angegebenen Größen des F108-Kerns entsprechen dieser Parameterfamilie für \(T=18\).

**hergeleitet.** Das erklärt die dortige Termzählung strukturell, ohne die bereits durchgeführten Rangtests zu wiederholen.

---

## 6. Was die Kegelschnitt-Kodimension bei dieser Bauart tatsächlich misst

**hergeleitet.** Die bisherige Interpretation der nicht lokalisierbaren Dimension muss für diese Kernbauart korrigiert werden. Die geometrischen Dreiecksatome der Gewichtsrelationen sind nicht ohne Weiteres dreiecksgetragene Teilräume des rechten Auswertungsraums.

### 6.1 Eine notwendige Bedingung für kegelschnittlokale Auswertungen

**hergeleitet.** Arbeite wie in Anhang 2 über \(F=K(t)\). Für einen Kernterm ist die linke ausgewertete Richtung

\[
d_i=g_i+th_i
\]

und die rechte Auswertungsform

\[
v_i=s_i-t\rho_i.
\]

Die Ergänzungsprodukte eines Sterns haben die feste linke projektive Richtung \(p_v\). Ihre rechten Auswertungsformen erzeugen, bis auf nichtverschwindende Skalare aus \(F\), den gesamten Raum \(J_v\).

**hergeleitet.** Sei \(u\in F^m\) eine rechte Auswertungsrichtung, deren vollständige Produktauswertung auf einem Kegelschnitt \(Q\) getragen ist.

Ist \(p_v\notin Q\), so verschwinden sämtliche Sternauswertungen \(J_v(u)\). Insbesondere

\[
z_{iv}(u)=0
\]

für alle dort inzidenten Kerne.

**hergeleitet.** Betrachte nun einen aktiven Kernterm, also einen Term mit

\[
(\rho_i(u),s_i(u))\ne(0,0).
\]

Wegen (1) sind mindestens zwei seiner drei Eckenauswertungen nicht null. Die entsprechenden beiden Eckpunkte liegen auf \(Q\).

Es gibt zwei Fälle:

- **Alle drei Eckenauswertungen sind nicht null.** Dann enthält \(Q\) drei verschiedene Punkte auf \(L_i\).
- **Genau zwei Eckenauswertungen sind nicht null.** Dann gilt eine der Gleichungen
  \[
  s_i(u)=0,\qquad \rho_i(u)=0,\qquad s_i(u)=\rho_i(u).
  \]
  In jedem dieser Fälle ist \(s_i(u)-t\rho_i(u)\ne0\). Also liegt auch der bewegliche Punkt \([d_i]\) auf \(Q\). Dieser ist von den drei Eckpunkten verschieden.

**hergeleitet.** In beiden Fällen hat die Einschränkung des quadratischen Polynoms von \(Q\) auf \(L_i\) mindestens drei verschiedene Nullstellen. Daher verschwindet sie identisch.

Somit

\[
\boxed{
i\text{ aktiv}\quad\Longrightarrow\quad L_i\subseteq Q.
}
\tag{35}
\]

**hergeleitet.** Ein nicht verschwindender Kegelschnitt enthält höchstens zwei verschiedene Geraden. Jeder kegelschnittlokale rechte Auswertungsvektor ist deshalb in dieser Bauart auf Kerntermen von höchstens zwei geometrischen Geraden aktiv.

**hergeleitet.** Damit entfällt für diese Kernklasse die Notwendigkeit, sämtliche irreduziblen Kegelschnitte gesondert zu durchsuchen. Es genügen die tatsächlich benutzten Geradenpaare, sofern die Sternbasen vollständig vorhanden sind.

### 6.2 Unabhängige Gewichte auf jeder Geraden schließen lokale Auswertungen aus

**hergeleitet.** Eine hinreichende Bedingung für \(\tau=m\) lautet:

\[
\boxed{
\text{Für jede benutzte Gerade }L
\text{ sind die }w_i,\ L_i=L,\text{ linear unabhängig.}
}
\tag{36}
\]

**hergeleitet.** Sei nämlich \(u\) nur auf zwei Geraden \(L,M\) aktiv. An jedem Stern \(v\) auf \(L\), dessen geometrischer Punkt nicht \(L\cap M\) ist, reduziert sich (6) auf

\[
\sum_{\substack{i\in I_v\\ L_i=L}}
w_i z_{iv}(u)=0.
\]

Wegen (36) verschwinden sämtliche darin auftretenden Eckenauswertungen einzeln.

Dasselbe gilt auf \(M\).

**hergeleitet.** Ein Kernterm besitzt drei verschiedene Eckpunkte. Höchstens einer davon ist der Schnittpunkt \(L\cap M\). Die beiden anderen Eckenauswertungen verschwinden bereits. Wegen (1) verschwindet auch die dritte.

Damit sind alle Kernterme inaktiv und folglich \(u=0\).

**hergeleitet.** Zusammen mit (35) ergibt sich

\[
\boxed{U_{\mathrm{lok}}=0,\qquad \tau=m.}
\tag{37}
\]

Das Argument lässt mehrere Sternindizes am geometrischen Schnittpunkt zu.

### 6.3 Warum die Geradengewichte beim ausgeschöpften Dreieckskern unabhängig sind

**hergeleitet.** Unter den Voraussetzungen aus §4.1 mit \(h=b=0\) folgt (36) bereits aus dem Normalenoperator.

Angenommen, auf einer Geraden \(L\) gäbe es eine nichttriviale Abhängigkeit

\[
\sum_{i:L_i=L}a_iw_i=0.
\tag{38}
\]

**hergeleitet.** Wähle die Normalen aller dieser Terme gleich. Für jeden umgeleiteten Term der Relation setze den Koeffizienten am zusätzlichen Stern gleich null und an den beiden alten Sternen gleich \(a_i,-a_i\), mit einer konsistenten Orientierung der beiden alten Punkte.

Die Orientierung lässt sich hier auch über eine generische affine Koordinate \(\xi\) auf \(L\) formulieren: Für alte Punkte \(P_i,Q_i\) wähle die beiden Koeffizienten

\[
\frac{a_i}{\xi(P_i)-\xi(Q_i)},
\qquad
-\frac{a_i}{\xi(P_i)-\xi(Q_i)}.
\tag{39}
\]

Damit sind ihre Summe null und ihr erstes \(\xi\)-Moment gleich \(a_i\).

**hergeleitet.** Betrachte eine einzelne Atomkoordinate \(t\).

- Ist \(L\) keine Seite dieses Atoms, so liegen auf \(L\) höchstens zwei seiner alten Punkte. Der Gesamtbeitrag der umgeleiteten Terme hat dort nach (38) sowohl Summe null als auch erstes Moment null. Er verschwindet deshalb vollständig.
- Ist \(L\) eine Seite des Atoms, so liegt der Gesamtbeitrag auf ihren drei alten Punkten und hat Summe null. Er kann durch die beiden freien Koeffizienten des reinen Seitenterms vollständig aufgehoben werden.

Die zusätzlichen Sterne erhielten ohnehin nur Nullkoeffizienten.

**hergeleitet.** Somit entsteht ein Element von \(\ker\Lambda_w\). Sobald in (38) ein umgeleiteter Term mit \(a_i\ne0\) auftritt, ist dieses Element nicht null.

Eine Abhängigkeit ausschließlich unter den reinen Termen ist ausgeschlossen, da auf einer Geraden pro Atom höchstens ein reiner Term liegt und die reinen Gewichte verschiedene Basisvektoren sind.

**hergeleitet.** Wegen \(b=0\) gilt \(\Lambda_w=\Lambda\) bis auf die Wahl der lokalen Koordinaten. Wegen \(h=0\) ist \(\Lambda\) nach (16) injektiv. Das widerspricht der angenommenen Abhängigkeit.

Damit folgt (36).

**hergeleitet.** Die Konsequenz lautet:

> Für einen Dreieckskern der betrachteten Bauart mit vollständigen lokalen Gewichtsräumen, vollständigem rechtem Lösungsraum und voller Ausgabespannbedingung gilt
> \[
> \boxed{\tau=m.}
> \tag{40}
> \]

---

## 7. Anwendung auf den F108-Typ und Abgleich mit dem früheren Bericht

### 7.1 Zuordnung der Strukturparameter

**übernommen (Quelle: Anhang 3, `assemble`).** Das alte Netz hat drei Farbklassen mit je drei Punkten. Die Netzgeraden besitzen die Form

\[
(A_i,B_j,C_{i+j}),
\qquad i,j\in\mathbb Z/3\mathbb Z,
\]

bis auf die dort verwendete Indizierung.

Ein Atom wird durch das Auslassen eines Punktes jeder Farbe beschrieben. Seine reinen Terme sind die Netzgeraden, die keinen der drei ausgelassenen Punkte enthalten.

**hergeleitet.** Wenn das ausgelassene Tripel keine Netzgerade ist, bleiben genau drei solche reinen Geraden. Diese schneiden sich paarweise in drei verschiedenen alten Punkten. Zusammen benutzen sie sechs alte Punkte: zwei jeder Farbe.

Zur Kontrolle der Inzidenz genügt nach Umindizierung das Beispiel mit verbleibenden Farbkoordinaten \(\{0,1\}\) und der Additionstabelle modulo drei. Die drei reinen Geraden sind dann

\[
(A_0,B_0,C_0),\quad
(A_0,B_1,C_1),\quad
(A_1,B_0,C_1).
\]

Ihre Eckpunkte sind \(A_0,B_0,C_1\), ihre zusätzlichen Seitenpunkte \(C_0,B_1,A_1\).

**hergeleitet.** Jede andere Netzgerade enthält höchstens zwei Punkte dieser sechs alten Punkte. Damit gilt die Nichtentartungsbedingung aus §4.1 für die benutzten Netzgeraden unabhängig von zusätzlichen, nicht als Netzgeraden benutzten geometrischen Kollinearitäten.

**übernommen (Quelle: Anhang 3, §1 und Prüfer).** Der Kern hat 18 Atomgewichte, 27 zusätzliche Sternindizes, 108 Kernterme und Sternbasisdimension 189. Die Umleitungen ersetzen jeweils eine Ecke eines Netzterms durch den betreffenden zusätzlichen Stern.

**hergeleitet.** Bei der dort beschriebenen Gewichtsunterstützung tragen die alten Sterne zusammen mindestens

\[
6\cdot18=108
\]

lokale Relationsdimensionen. Jeder der 27 zusätzlichen Sterne trägt mindestens eine weitere.

**gerechnet.** Die gesamte lokale Relationsdimension beträgt nach (5)

\[
3\cdot108-189=135
=
108+27.
\]

**hergeleitet.** Es bleibt daher keine weitere lokale Relationsdimension übrig. Insbesondere \(b=0\), sofern die alten Sterngewichte genau die aus den reinen Atomtermen und die Umleitungsgewichte die im Prüfer beschriebenen sind.

**hergeleitet.** Die globalen Gewichtsfreiheiten sind dann genau die 18 Atomgewichte: Die reinen Terme verbinden die sechs alten Sterne jedes Atoms, sodass eine kompatible Relation auf diesen Sternen dieselbe Atomkoordinate verwenden muss. Jeder umgeleitete Term ist bereits durch seine beiden alten Sterne festgelegt. Eine zusätzliche unabhängige globale Freiheit an einem Umleitungsstern bleibt nicht.

**gerechnet.** Mit diesen intrinsischen Gewichten ergibt (9)

\[
h=189-108+18-99=0.
\]

### 7.2 Die Konsequenz für \(\tau\)

**hergeleitet.** Unter dieser Zuordnung greifen die §§6.1–6.3. Für die vollständige Sternbasisvervollständigung folgt

\[
\boxed{\tau=99.}
\tag{41}
\]

**übernommen (Quelle: Aufgabenstellung, Gegenlesung und Anhang 3).** Der quadratische Wachstumstest ergibt für diesen Algorithmus eine zweite Differenz von 18. Der bereits durchgeführte Test auf allen 36 Paaren der neun Netzgeraden fand modulo 1009 keinen nichttrivialen darauf getragenen rechten Auswertungsvektor.

**hergeleitet.** Der Geradenpaartest ist nach §6.1 für diese Bauart nicht nur ein Teiltest einer größeren Kegelschnittaufzählung. Er erfasst sämtliche möglichen Träger kegelschnittlokaler Auswertungen.

**hergeleitet.** Die beiden Größen des früheren Berichts verhalten sich damit hier wie

\[
\underbrace{2k}_{18}
=
\underbrace{\dim H_2-2\dim H_1+\dim H_0}_{18}
<
\underbrace{\tau}_{99}.
\tag{42}
\]

**offen.** Die konkrete Definition `F108` ist in den Anhängen nicht als vollständige Tabelle enthalten; der JavaScript-Prüfer liest sie aus der externen Lean-Datei. Deshalb ist der strukturelle Abgleich der einzelnen umgeleiteten Gewichte mit den sechs alten Sternen jedes beteiligten Atoms separat zu kontrollieren. Ich habe die fehlende Datei nicht eingelesen und keinen neuen Programmlauf ausgeführt.

### 7.3 Konsequenz für die Dreiecksschranke des früheren Berichts

**übernommen (Quelle: Anhang 2, §4).** Die dortige Abschätzung durch die dreifachen Seitenraumschnitte setzt eine Darstellung des rechten Auswertungsraums als

\[
U=D_0+\sum_t D_t
\]

mit \(D_0\subseteq U_{\mathrm{lok}}\) und jeweils auf drei Geraden getragenen \(D_t\) voraus.

**hergeleitet.** Diese Voraussetzung darf beim F108-Typ nicht aus der bloßen Existenz seiner 18 Dreiecksatome geschlossen werden. Die Atome des Kerns leben zunächst im Raum der Gewichtseinschränkungen und nicht als 18 eindimensionale Erzeuger des rechten Auswertungsraums modulo Kegelschnittlokalität.

**hergeleitet.** Insbesondere kann bei (41) keine Darstellung der früheren Art mit nur 18 Dreiecken und \(c_t\le1\) vorliegen. Sie würde

\[
99=\tau\le18
\]

erzwingen.

**hergeleitet.** Damit ist die Suche nach einer Erhöhung von \(\tau\) ausgehend vom F108-Typ nicht die richtige lokale Optimierungsaufgabe. Diese Dimension ist dort bereits maximal. Die knappe Ressource ist vielmehr der Rang des Normalenoperators relativ zu den Kosten der Sternrelationen.

---

## 8. Welcher Umbau die Schranke überhaupt verlassen kann

### 8.1 Dichtere Netze

**hergeleitet.** Die Zahl der alten Punkte und die Zahl der geometrischen Netzgeraden kommen in (34) nicht vor.

Eine Hesse-Konfiguration, eine duale Hesse-Konfiguration oder eine größere endliche projektive Ebene kann daher die Schranke nicht allein dadurch verlassen, dass mehr Dreiecksatome dieselben alten Punkte benutzen.

**hergeleitet.** Solange die sechs alten Sterndimensionen pro Atom und die in §4.1 beschriebene Umleitungsbauart erhalten bleiben, gilt weiterhin

\[
11r\ge54m.
\]

Auch eine beliebige Iteration solcher Netze bleibt erfasst, sofern ihre intrinsischen Gewichte wieder die angegebene Struktur besitzen.

### 8.2 Zwei gemeinsame Richtungen pro Dreieck

**hergeleitet.** Eine Verdopplung eines Atomgewichts zu einem zweidimensionalen Gewichtsraum erhöht die Zahl der intrinsischen Atomkoordinaten. Sie erhöht zugleich die erforderlichen alten Gewichtsrelationen entsprechend (17).

Die Pivotabschätzung (20) gilt für diese höherdimensionalen Räume unverändert.

**hergeleitet.** Ein Vorteil entstünde erst, wenn mehrere unabhängige Atomkoordinaten gemeinsam weniger als sechs alte lokale Relationsdimensionen pro Koordinate benötigen oder eine zusätzliche Sterndimension mehr als vier unabhängige Normalenbedingungen tragen kann.

Das ist eine präzisere Anforderung als das bloße Auftreten eines zweidimensionalen dreifachen Seitenraumschnitts.

### 8.3 Neun Einsparungen auf 98 Spalten

**gerechnet.** Bei

\[
(m,r,k)=(98,481,9)
\]

ist

\[
108m-22r
=
108\cdot98-22\cdot481
=2.
\]

**hergeleitet.** Die gewünschte Konstruktion verfehlt die allgemeine Schranke (34) bereits um zwei Dimensionseinheiten, selbst wenn sämtliche Überschüsse verschwinden.

**gerechnet.** Für \(\sigma=h=b=0\) müsste ein solcher Kern besitzen:

\[
\begin{array}{c|r}
\text{Größe}&\text{Zielwert}\\
\hline
T&18\\
n&107\\
j&187\\
d&26\\
\text{reine Kernterme}&54\\
\text{übrige Kernterme}&53
\end{array}
\]

**hergeleitet.** Die 26 zusätzlichen Gewichtsdimensionen können nach (25) aber höchstens

\[
2d=52
\]

weitere Kernterme tragen. Benötigt werden 53.

\[
\boxed{
\text{Dem Ziel }481/98
\text{ fehlt genau eine weitere unabhängige Kerntermkapazität.}
}
\tag{43}
\]

Das ist ein Hindernis bereits vor jeder Wahl der Sternbasen und vor jeder Produktraumoptimierung.

### 8.4 Ein quantitativ bestimmter Ausweg: Terme mit mehreren zusätzlichen Sternen

**hergeleitet.** Erweitere versuchsweise die Klasse um \(B\) Ausnahme-Kernterme, die nicht aus zwei alten Sternen und einem zusätzlichen Stern bestehen, aber die übrige Gewichts- und Sternrechnung unverändert lassen.

Jeder solche Term kann zum Normalenrang höchstens zwei weitere Dimensionen beitragen. Statt (24) erhält man daher als notwendige Bedingung

\[
2n\le6T+4d+3b+3h+2B.
\]

Dieselbe Eliminierung wie in §5 liefert

\[
\boxed{
22r\ge108m+30\sigma+15h+b-2B.
}
\tag{44}
\]

**hergeleitet.** Insbesondere

\[
\boxed{
B\ge
\left\lceil
\frac{108m-22r+30\sigma+15h+b}{2}
\right\rceil.
}
\tag{45}
\]

**gerechnet.** Im günstigsten Fall \(\sigma=h=b=0\) ergibt sich:

| Ziel | Erforderliche Zahl \(B\) von Ausnahme-Termen |
|---|---:|
| \(481/98\) | mindestens 1 |
| \(485/99\) | mindestens 11 |
| \(122/25\) | mindestens 8 |
| \(103/21\) | mindestens 1 |

**hergeleitet.** Der kleinste strukturelle Ausweg für das Ziel \(481/98\) ist damit ein Kern mit 54 reinen Termen, höchstens 52 gewöhnlichen Umleitungen auf 26 zusätzlichen Gewichtsdimensionen und mindestens einem Term eines neuen Inzidenztyps.

Ein naheliegender neuer Typ wäre ein Term mit einem alten und zwei zusätzlichen Sternen. Dieser Typ unterliegt nicht unmittelbar der Zwei-Geraden-Zählung (19), weil ihm das zweite alte Inzidenzdatum fehlt.

**offen.** Ob ein einziger solcher Ausnahme-Term die fehlenden zwei Normalenbedingungen tatsächlich liefern kann, ohne zugleich die nötigen lokalen Relationsdimensionen zu erhöhen, ist nicht geklärt. Insbesondere folgt aus (45) keine positive Vervollständigungsaussage.

---

## 9. Abbruchpunkt

**hergeleitet.** Das gesuchte Hindernis für die bekannte Dreiecks- und Umleitungsbauart ist

\[
\boxed{
\begin{aligned}
\text{sechs alte Sterndimensionen je Atom}&:\quad
\sum_{v\in O}q_v=6T,\\[2mm]
\text{Normalenkapazität der Umleitungen}&:\quad
\operatorname{rk}\Lambda_w\le6T+4d,\\[2mm]
\text{notwendiger Normalenrang}&:\quad
\operatorname{rk}\Lambda\ge2n-3h.
\end{aligned}
}
\]

Zusammen mit der Termzählung und der Ausgabespannbedingung ergibt dies

\[
\boxed{22r\ge108m+30\sigma+15h+b.}
\]

**hergeleitet.** Die Bauart kann folglich nicht durch dichtere Netze, größere Gewichtsräume an denselben Umleitungen oder eine bloße Umverteilung der Umleitungspaare unter \(54/11\) gelangen.

**hergeleitet.** Eine neue Bauart muss mindestens eine der folgenden Stellen verändern:

1. **Weniger als sechs alte Relationsdimensionen je unabhängiger Atomkoordinate.**
2. **Mehr als vier unabhängige Normalenbedingungen je zusätzlicher Gewichtsdimension.**
3. **Kernterme mit einer anderen Inzidenzstruktur**, insbesondere mit mehreren zusätzlichen Sternen.
4. **Eine andere Vervollständigung als zwei Produkte je Sternbasisrichtung.**

**hergeleitet.** Für das nächstliegende Ziel \(481/98\) ist die zweite beziehungsweise dritte Möglichkeit quantitativ besonders eng bestimmt: Es fehlen genau zwei unabhängige Normalenbedingungen, also die Kapazität eines einzigen zusätzlichen Kernterms.

**offen.** Eine allgemeine untere Schranke \(R_K(m)\ge54m/11\) folgt daraus nicht. Der Rangtest (25) aus dem früheren Bericht bleibt für Konstruktionen außerhalb dieser Klasse notwendig. Eine neue positive Konstruktion, auf die dieser Rangtest zusätzlich anzuwenden wäre, liegt hier nicht vor.

**hergeleitet.** Damit ist der alternative Abbruchpunkt erreicht.

---

## Nachrechnung (Begleitchat)

**gerechnet.** Die Gleichheitsfamilie aus §5.3 bei T = 18 stimmt mit den Zahlen des 486ers überein: m = 99, n = 108, j = 189, d = 27, r = n + 2j = 486, k = 9. Die Gleichungen (10), (18) und (25) gehen auf: j = 99 + 108 − 18, 3n − j = 135 = 6T + d, n = 108 = 3T + 2d. Ebenso stimmen 108 · 98 − 22 · 481 = 2 in §8.3 und T = 2k in (13). Astras strukturelle Vorhersage τ = 99 (§7.2) deckt sich mit Dots unabhängiger Vollerhebung (`chatgpt-tau-unterseite.md`, nachgerechnet). Die Klassenabgrenzung §4.1 und die Kapazitätsschranke (22) sind nicht gegengelesen.
