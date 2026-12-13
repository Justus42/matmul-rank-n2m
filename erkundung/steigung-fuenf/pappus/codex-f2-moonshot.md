Außerhalb der Stufen, ungeprüft, kein Status.

# Fano über F₂ – Farbkosten und ein Q11-Block

**gerechnet (Programm)** — Kein Treffer mit $16r<79m$. Das Gerüst aus §5.3 von [chatgpt-f2-schranke.md](chatgpt-f2-schranke.md) trägt einen Block mit $m=16$, $r=79$. [Das JSON](3x2x16-r79-gf2-codex.json) dient als Gleichheitskontrolle. Alle sieben Geraden kommen vor. Die drei dünnen Geraden tragen die drei verschiedenen Richtungen von $\mathbb F_2^2$. Damit liegt dieser Kern außerhalb von 𝔎*.

**hergeleitet (Prosa)** — Mit der endlichen Rechnung in §3 folgt für $e=2$ bereits aus B1 und der Erzeugung in B2 die Schranke $D\ge20$. Sie erfasst insbesondere beide vorgeschlagenen Gerüste bei beliebigen Vielfachheiten. Die Reduktion in §2 schließt im fächererzeugten Rahmen mit $x=\sigma=0$ auch beliebig viele lokale Zusatzrelationen ein. Für beliebiges $e$ gibt §4 eine Rangungleichung für den Fall, dass zwei Orte ausschließlich dieselbe Farbe tragen.

**offen** — Die Frage für allgemeine bilineare Verfahren bleibt offen. Schon für $e=4$ gibt es hier nur einen Teilausschluss und eine heuristische Suche. Insbesondere folgt keine allgemeine untere Schranke für den Tensor-Rang von $\langle3,2,15\rangle$.

## 1. Von Termen zu Räumen

**übernommen (Quelle)** — Lesestand `main` bei `451bf5a26aa605eae98880a96819730e75476452`. Notation und Voraussetzungen aus [Fable, Satz 7](claude/fable-dichte.md), [dualem Kriterium §2](claude/fable-dichte-bloecke-codes.md), [Schranke §§1–5](chatgpt-f2-schranke.md) und [Lesenotiz §§5, 6, 25](begleitchat-lesenotiz-fable-dichte-bloecke.md). Ausgangspunkte sind [Antigravity zu ℓ = 14](antigravity-fano-sat-f2-l14.md), der [bisherige 79er](3x2x16-r79-gf2.json) und der Umgang mit zusammenfallenden Orten in [codex-gf3-moonshot.md](codex-gf3-moonshot.md).

**übernommen (Quelle)** — Schreibe $E=\mathbb F_2^e$, $H=(\mathbb F_2^3)^*$. Ein Term $t$ hat eine Gewichtsspalte $a_t$, eine Normale $n_t$ und eine Bijektion der Farben A,B,C auf die drei Punkte seiner Geraden. $W_n$ bezeichnet den Spann der Gewichte auf der Geraden und $V_c$ den am gefärbten Punkt $c=(y,X)$. Setze $G_t=a_t\otimes n_t$ und $D=\sum_c\dim V_c$. B1 verlangt $\langle G_t:t\ni c\rangle=V_c\otimes y^\perp$. Von B2 verwenden wir $\operatorname{rk}G=3e$ und $\ker G=\sum_c\mathrm{Dep}_c$, wobei $\mathrm{Dep}_c$ aus den Abhängigkeiten im Stern von $c$ besteht. Die Direktheit brauchen wir für den Ausschluss nicht.

**hergeleitet (Prosa)** — Bilde $F=\bigoplus_c V_c\otimes y^\perp$. Für jeden Term identifiziere die drei lokalen Kopien von $G_t$ durch zwei Differenzen AB und AC. Ihr gemeinsamer Spann über alle Terme sei $J$. Die Addition $F\to E\otimes H$ ist surjektiv und tötet $J$. Unter B1 ist $F/J$ auch der Termraum modulo $\sum_c\mathrm{Dep}_c$. Denn zunächst kann man je Stern die formalen Termkopien modulo den lokalen Abhängigkeiten nehmen und danach die Kopien identifizieren, oder diese Schritte vertauschen. Die zur Erzeugung in B2 fehlende Dimension lässt sich somit auf zwei Wegen berechnen.

$$
g=\ell-3e-\dim\sum_c\mathrm{Dep}_c
  =2D-3e-\dim J.
$$

**hergeleitet (Prosa)** — Für feste $W,V$ füge bei jeder der 42 Permutationen auf den sieben Geraden alle von null verschiedenen Gewichte aus $W_n\cap V_{c_A}\cap V_{c_B}\cap V_{c_C}$ hinzu. Die Räume bleiben für jede ursprünglich realisierbare Belegung gleich. B1 bleibt erhalten, $J$ kann nur wachsen und bleibt im Kern der Addition. Ein ursprüngliches $g=0$ bleibt also null. Mehrfachkopien desselben Terms erzeugen in $J$ dieselben Zeilen, Nullgewichte nur Nullzeilen. So genügt ein Test der maximalen Termmenge. Ein Bestehen allein garantiert weder die richtige Termzahl noch Direktheit.

**hergeleitet (Prosa)** — Auch die Abbildung $E\to E/K$ erhält B1 und die hier verwendete B2, falls $K$ von Termgewichten aufgespannt wird. B1 folgt durch Abbilden. Für B2 wird $F/J\simeq E\otimes H$ durch den zusätzlichen Quotienten genau um den Raum $\sum_c(V_c\cap K)\otimes y^\perp$ verkleinert. Dieser Raum ist $K\otimes H$, denn jedes erzeugende Gewicht kommt an drei verschiedenen Orten vor und schon zwei verschiedene Ebenen $y^\perp$ spannen $H$. Dabei ist das neue $J$ das Bild des alten.

**hergeleitet (Prosa)** — Folglich gilt für beliebige verschiedene Geraden $W_n+W_{n'}=E$. Andernfalls ergänze ihren Summenraum mit Termgewichten bis zu einer Hyperebene und projiziere auf Dimension eins. Dann bleiben höchstens fünf Geraden. B1 verlangt für jeden benutzten Ort mindestens zwei Geraden, also mindestens vier Geraden insgesamt. Bei vier hat jede genau drei Doppelpunkte. Bei fünf hat jede genau einen Dreifachpunkt, was wegen $3\nmid5$ unmöglich ist. Im Viererfall gibt es nach Zusammenfassen der Terme je Gerade keine lokale Normalenrelation, aber eine globale, entgegen B2. Zusammenfassen ist hier surjektiv auf die geometrischen Relationen, da man auf jeder sichtbaren Geraden ein Gewicht eins wählen kann. Insbesondere spannen die drei Farbräume an jedem Ort zusammen $E$.

## 2. Reichweite bei lokalen Zusatzrelationen

**übernommen (Quelle)** — Im fächererzeugten Rahmen von Satz 7 sei $N_c$ der lokale Code, $M$ der Code der global verträglichen Wörter, $e=\dim M$ und $D_{\rm ges}=\sum\dim N_c$. Tilde bezeichnet lokal das Produkt mit den Auswertungen der Normalen und global die Verträglichkeit in diesen vergrößerten Codes. Bei $x=\sigma=0$ gelten $\dim\widetilde N_c=2\dim N_c$, $\dim\widetilde M=3e$, $D_{\rm ges}=\ell+3e/2$, $m=\ell-e/2$ und $r=6m-\ell$. Im Fall 𝔐 gilt $D=D_{\rm ges}$.

**hergeleitet (Prosa)** — Wie bei Antigravity §4 ersetze $N_c$ durch $N_c^0=M|_c$, mit den Spalten einer Erzeugermatrix von $M$ als Gewichten. Hier ist $D=\sum\dim N_c^0$. Jede weggelassene Basiszeile kostet lokal höchstens zwei Dimensionen im Produkt. Damit hat schon $\widetilde N_c^0$ Dimension $2\dim N_c^0$, also B1. Der Zeilenraum von $G$ liegt in $\widetilde M^0\subseteq\widetilde M$. Sein Rang ist $3e$, denn B1 liefert für jedes Termgewicht über seine drei Orte $a_t\otimes H$ im Spaltenspann. Also gilt Gleichheit der drei Räume. Orthogonalnehmen gibt die Erzeugung in B2, da die lokalen Orthogonalen von $\widetilde N_c^0$ gerade die $\mathrm{Dep}_c$ sind. Dies erfordert weder eine Schranke für $\Delta=D_{\rm ges}-D$ noch verschiedene Paare aus Tripel und Gewicht.

**hergeleitet (Prosa)** — Es gilt $m=D_{\rm ges}-2e$ und $r=5m-e/2$. Für die strikte Verbesserung ist also $D\le D_{\rm ges}<10e$ nötig. Bei $e=2$ müsste $D\le19$ sein, auch wenn $\ell$ kleiner als 15 ist.

## 3. Vollständige Raumrechnung bei e = 2

**hergeleitet (Prosa)** — [suche.py](codex-f2/suche.py) durchläuft zunächst $5^7$ Möglichkeiten für $W$, bis auf Basiswechsel von $H$ und $E$. Zum geometrischen Test ersetze alle Terme auf $n$ durch den Summanden $W_n$ mit Abbildung $a\mapsto a\otimes n$. Die Abbildung des Termraums auf $\bigoplus W_n$ ist surjektiv. Da $G$ die Verkettung mit der geometrischen Abbildung ist, gilt die Surjektivität auch auf den entsprechenden Kernen. B1 summiert sich je Ort zur ungefärbten Spannbedingung. Die drei lokalen Normalen summieren sich zu null, je zwei sind unabhängig. Der geometrische lokale Kern besteht daher genau aus einem dreifach gleichen Vektor des Dreifachschnitts. Die Summe dieser Kerne muss den geometrischen Kern erzeugen.

**hergeleitet (Prosa)** — Für jeden verbleibenden Typ durchläuft das Programm alle sieben lokalen Dimensionssummen von 2 bis 6 mit Gesamtwert höchstens 19. Es belegt die Orte nach wachsender Summe, bei Gleichstand nach Punktmaske, und sortiert nur am ersten Ort die drei Farbräume durch globale Farbpermutation. Pro Ort kommen alle Tripel aus den fünf Unterräumen mit Summe $E$ in Betracht. Jede Entscheidung entfernt unzulässige Terme. Ein Zweig entfällt, sobald eine Gerade ihren Rang oder ein belegter Stern B1 nicht mehr erreichen kann. Dazu muss jede auf dem Sollraum nichtverschwindende Linearform noch mindestens einen Term sehen. [fano.py](codex-f2/fano.py) prüft am Blatt die Ränge erneut direkt und berechnet $g$ auf beiden Wegen aus §1.

**gerechnet (Programm)** — Es bleiben fünf geometrische Typen. Die Tabelle zählt Belegungen nach der beschriebenen Teilreduktion, keine Isomorphieklassen. Die Spalten nennen jeweils die kleinste Lücke $g$. Ein Strich bedeutet, dass schon die lokalen Tests keine Belegung lassen. Auch für alle übrigen $D\le19$ blieben keine Belegungen.

| $W_1,\ldots,W_7$ mit $u,v,w$ den Richtungen und $E$ voll | Belegungen | $D=15$ | $D=17$ | $D=18$ | $D=19$ |
|---|---:|---:|---:|---:|---:|
| $0,E,E,E,E,E,E$ | 2532 | – | 4 | 2 | 1 |
| $u,v,E,w,E,E,E$ (Q11) | 178 | 2 | 4 | 4 | 2 |
| $u,v,E,E,E,E,E$ | 773 | – | – | 2 | 1 |
| $u,E,E,E,E,E,E$ | 256 | – | – | 2 | 1 |
| $E,E,E,E,E,E,E$ | 0 | – | – | – | – |

**gerechnet (Programm)** — Alle 3739 Belegungen verfehlen die Erzeugung. Bei den beiden Positivkontrollen bleibt $g=0$, beim bisherigen 79er vor und nach Erweiterung von 17 auf 24 Terme, beim Q11-Kern von 17 auf 20. Die Gewichtsbasis des bisherigen Kerns folgt dem Anhang B von `chatgpt-f2-schranke.md`.

## 4. Eine Rangungleichung ohne Beschränkung von e

**hergeleitet (Prosa)** — Angenommen, zwei verschiedene Orte tragen ausschließlich Farbe C. Ihre Verbindungsgerade $L$ fehlt. Nach §1 sind alle sechs übrigen Geraden voll. An den vier Orten außerhalb von $L$ könnte C nur auf der Geraden zum dritten Punkt von $L$ vorkommen, was B1 ausschließt. Also ist auch der dritte Ort auf $L$ rein C. Die sechs Geraden sind die Kanten eines $K_4$ auf den Außenpunkten $i$. Schreibe $A_i,B_i$ für ihre beiden Farbräume. Wir zeigen $\sum_i(\dim A_i+\dim B_i)\ge7e$.

**hergeleitet (Prosa)** — Sei $R_i\subseteq E$ der Spann der Gewichte der geometrischen Sternrelationen, die sich an $i$ aus farbigen Sternrelationen ergeben. Auf den drei Kanten ist der Koeffizient jeweils gleich. Eine Relation in Farbe A muss auf jeder Kante $ij$ am anderen Ende B verwenden. Somit

$$
R_i\subseteq
(A_i\cap\bigcap_{j\ne i}B_j)+(B_i\cap\bigcap_{j\ne i}A_j).
$$

**hergeleitet (Prosa)** — Die Abbildung $(x_i)_i\mapsto(x_i+x_j)_{ij}$ von $E^4$ in die sechs Kantenräume hat Kern die Diagonale und Bild im geometrischen Kern. Das Bild hat also Dimension $4e-e=3e$. Da die sechs Normalen Rang drei haben, hat der geometrische Kern dieselbe Dimension $6e-3e=3e$. B2 liefert dieses ganze Bild bereits aus $\bigoplus_i R_i$, weil auf $L$ keine geometrischen Relationen entstehen. Also ist $\bigoplus_i R_i$ zusammen mit der Diagonale ganz $E^4$. Insbesondere gilt für $h_i\in R_i^\perp$ mit $\sum h_i=0$ stets $h_i=0$ für alle $i$.

**hergeleitet (Prosa)** — Wähle $u_i\in A_i^\perp$, $v_i\in B_i^\perp$ mit $\sum u_i=\sum v_i=f$. Setze

$$
h_i=u_i+\sum_{j\ne i}v_j=v_i+\sum_{j\ne i}u_j.
$$

**hergeleitet (Prosa)** — Die beiden Darstellungen zeigen, dass $h_i$ auf beiden obigen Summanden verschwindet. Außerdem ist $\sum h_i=f+3f=0$. Daher gilt $u_i+v_i=f$ an allen vier Orten. Auf jeder Kante ist $u_i+v_j=u_j+v_i$ null auf $A_i\cap B_j$ und $A_j\cap B_i$. Diese Räume spannen zusammen $E$, weil die Kante voll ist. Somit $u_i=v_j$ für alle $i\ne j$. Alle acht Formen sind gleich und wegen $A_i+B_i=E$ null.

**hergeleitet (Prosa)** — Die Addition der acht Annihilatoren in $E^*$ ist also injektiv. Ihre Dimensionssumme ist höchstens $e$. Das gibt die behaupteten $7e$ und mit $L$ insgesamt $D\ge10e$. Die Rechnung lässt beliebige Überlappungen der beiden Farben an jedem Außenpunkt zu. Fehlt eine Gerade $L$ und tragen ihre drei Orte jeweils genau eine Farbe und zusammen alle drei Farben, verschwindet jedes $R_i$ schon deshalb, weil jede Farbe auf einer der drei Kanten gesperrt ist. Dieser Fall scheitert an B2.

## 5. Q11 bei Gleichheit und mit doppelter Dimension

**gerechnet (Programm)** — [bau.py](codex-f2/bau.py) enthält die 17 Tripel $(g,h,a)$ des Q11-Kerns, mit $g+h$ als dritter Ecke. Bei Punktmasken 1 bis 7 und Gewichtsrichtungen $u=1,v=2,w=3$ sind die Farbräume

| Farbe | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| A | 0 | 0 | $w$ | 0 | $E$ | $u$ | $E$ |
| B | $E$ | $u$ | $E$ | 0 | $w$ | 0 | $w$ |
| C | 0 | $w$ | 0 | $E$ | $u$ | $E$ | $u$ |

**hergeleitet (Prosa)** — Die maximalen 20 Terme enthalten auf drei geordneten Tripeln alle drei Gewichte. Streicht man dort jeweils $w=u+v$, bleiben alle Spannen und $J$ gleich. Dies erklärt den Schritt auf 17 Terme. Die drei dünnen Geraden schließen eine gemeinsame Koordinatenbasis schon für die $W_n$ allein aus.

**übernommen (Quelle)** — Die Konstruktion folgt [codex-gf3/bau.py](codex-gf3/bau.py) und [chatgpt-f108-zertifikat.md §3](chatgpt-f108-zertifikat.md). Man quotientiert die 34 formalen Zeilen $\rho_t,s_t$ nach den mit jeder Gewichtskoordinate summierten Eckzeilen $s_t,\rho_t,\rho_t+s_t$ je gefärbtem Punkt. Zu allen $g_t\otimes\rho_t$ kommen je Farbe unabhängige Eckzeilen mit dem zugehörigen Punkt als linkem Tensorfaktor. Die duale Basis liefert die Ausgaben, mit zwei Ergänzungsprodukten pro gewählter Eckzeile.

**gerechnet (Programm)** — Der Relationenrang ist 18, die Farbränge sind 11, 10, 10. Das ergibt $m=16$, eine invertierbare Basis der Größe 48 und $17+2\cdot31=79$ Produkte. Da die Farbränge genau $17-\sum_y\dim V_{y,X}$ sind, bleibt in keiner Farbe Platz für zusätzliche lokale Relationen. Der Raum der globalen Gewichte hat Dimension $20-18=2$.

**hergeleitet (Prosa)** — Für [doppelt.py](codex-f2/doppelt.py) seien $E=\mathbb F_2^2\oplus\mathbb F_2^2$ und $U_i$ die beiden Summanden und die Diagonale, in dieser Reihenfolge auf den dünnen Geraden mit Normalen $b_i=1,2,4$. Die übrigen Geraden sind voll. Setze $P_i=b_i$, $Q_i=7\mathbin{\mathrm{xor}}b_i$ als Punktmasken und $O=7$. Die volle Gerade $f_i$ durch $O,P_i$ enthält $Q_i$, die Gerade mit Normale 7 enthält alle $Q_i$. **Zusatzannahme** für diese Rechnung ist $\sum_X\dim V_{P_i,X}=4$ für jedes $i$.

**hergeleitet (Prosa)** — An $P_i$ treffen zwei komplementäre dünne Räume und eine volle Gerade zusammen. Je Farbe seien die Inzidenzräume dort $A,B,C$ in dieser Reihenfolge. B1 verlangt $\dim A+\dim B+\dim C=2\dim V$, denn der Dreifachschnitt ist null. Also $C=V=A\oplus B$. Die Zusatzannahme gibt auf jeder dünnen Geraden an beiden $P$-Orten direkte Farbsummen. Wähle aus den Termen eine Basis der dünnen Geraden. Die Farben an den beiden Orten bestimmen für jeden Basisvektor seine Permutation. Jeder weitere Term liegt in der gemeinsamen Zelle seiner beiden Farben, also im Spann der Basisvektoren derselben Permutation. Somit gibt es nur eine volle Permutation oder zwei verschiedene Permutationen mit je einer Richtung. Am dritten Ort $Q_i$ zerfallen die dünnen Gewichte ebenfalls farbdirekt. Auf der ersten dünnen Geraden darf eine Permutation durch Farbwechsel zur Identität und ein benutztes Richtungspaar durch gleichzeitigen Basiswechsel beider Summanden zum Standardpaar werden.

**hergeleitet (Prosa)** — Der geometrische Kern hat Dimension $22-12=10$. An den $P_i$ ist der Dreifachschnitt null, an den $Q_i$ jeweils $U_i$, an $O$ ganz $E$. Diese sieben Dimensionen summieren sich zu 10. B2 fordert also an jedem dieser Orte die volle Erzeugung des Dreifachschnitts durch farbige Relationen. Weil die dünnen Gewichte auf $Q_i$ farbdirekt sind, muss jede dünne Farbkomponente in beiden vollen Inzidenzen derselben Farbe liegen. B1 erzwingt dann, dass beide vollen Inzidenzen gleich dem jeweiligen Farbraum sind.

**hergeleitet (Prosa)** — Für die Aufzählung von $O$ beschränkt die Summe der beiden anderen Farben an $P_i$ die Inzidenz der Farbe $X$ auf $f_i$ nach oben. Am Ort $O$ muss die Summe der drei paarweisen Schnitte dieser oberen Räume den Farbraum enthalten. Denn für tatsächliche Inzidenzen $A,B,C$ mit Normalen $n,n',n+n'$ folgt aus B1 für $a\in A$ durch Darstellung von $a\otimes n'$ die Zerlegung $a\in(A\cap B)+(A\cap C)$, ebenso zyklisch. Außerdem müssen die Dreifachschnitte über die Farben ganz $E$ erzeugen. Bei festem $O$ liegt jede Farbe von $Q_i$ zwischen ihrer dünnen Komponente und der Summe der beiden zulässigen Farbschnitte an $P_i,O$. Das Programm läuft die Intervalle vollständig durch und kontrolliert die Inzidenzen sowie beide Rangformeln.

**gerechnet (Programm)** — Von $6\cdot96^2=55\,296$ Belegungen der dünnen Geraden bleiben nach den ersten Schranken 130. Die 66 nach allen Tests gezählten Belegungen haben ausnahmslos $(D,g)=(40,0)$. Keine Aussage zur Auswahl von 34 Termen für jede dieser Belegungen.

**gerechnet (Programm)** — [walk.cpp](codex-f2/walk.cpp) variiert zusätzlich alle 21 Punkträume in Dimension vier ohne Vorgabe der Geradenräume. Es fordert Summe $E$ an jedem Ort und verwendet für jede Permutation eine Basis des Schnitts der drei Farbräume. Minimiert wird $D$ mit einer Strafe für $2D-12-\dim J$. In 3000 Läufen ab vollen Räumen mit je 8000 Vorschlägen und gemeinsamem Startwert 44 war der kleinste Wert bei Strafe null $D=40$, zuerst in Lauf 33 bei Zählung ab null. Diese Suche ist nicht vollständig.

## 6. Reproduktion

**gerechnet (Programm)** — Ab `erkundung/steigung-fuenf/pappus/`, Python 3.12.14 ohne Zusatzpakete und g++ 14.2.0. Unterräume im Code sind Bitmasken einschließlich Nullvektor. Die beiden Aufzählungen dauerten zuletzt rund 16 und 6 Sekunden, die Heuristik rund 40 Sekunden. Alle Rechenblöcke einschließlich Vorläufen blieben unter 30 Minuten, die Gesamtrechnung deutlich unter der Halbzeitgrenze. Abbruch nach den Kontrollen ohne Aussicht auf eine strikte Verbesserung in den untersuchten Gerüsten.

```sh
timeout 300 python3 -B codex-f2/suche.py
timeout 300 python3 -B codex-f2/doppelt.py
g++ -std=c++17 -Wall -Wextra -O3 codex-f2/walk.cpp -o codex-f2/walk
timeout 300 ./codex-f2/walk
python3 -I codex-f2/bau.py
python3 -I begleitchat-pruefung-json.py 3x2x16-r79-gf2-codex.json 2
```

**gerechnet (Programm)** — Der erneute Bau ergab dieselbe SHA-256-Prüfsumme. Ausgabe von [begleitchat-pruefung-json.py](begleitchat-pruefung-json.py) für die Gleichheitskontrolle mit $p=2$.

```text
file 3x2x16-r79-gf2-codex.json sha256 41a7772bc1b1cf4f5d75cb891075117bad18e4971cd62f91e381142e16e2e428
n,k,m,r,p 3 2 16 79 2  zero terms 0
unit-pair checks 192 failed 0  random checks 200 failed 0
types [((1, 1), 62), ((2, 2), 17)]  Delta_A 0  Delta_B 0  5m - r = 1
```

**offen** — Für eine weitere Suche bei $e=4$ liefert §1 zusammen mit §3 einen notwendigen Test. Für jeden von Termgewichten aufgespannten zweidimensionalen Raum $K$ muss $D-\sum_c\dim(V_c\cap K)\ge20$ gelten. Bei $D\le39$ dürfen die Schnitte also zusammen höchstens 19 Dimensionen haben. Insbesondere bleiben Q11-Verdopplungen mit überlappenden Farben an den $P_i$ und allgemeine Anordnungen mit größeren Gewichtsräumen offen.
