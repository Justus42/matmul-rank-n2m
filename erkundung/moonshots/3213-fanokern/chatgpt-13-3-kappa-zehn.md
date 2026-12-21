Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: die zwei letzten Zehnerzeilen bei π′ = 1

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: `main`, Commit `e7b79f9c683b9969c8a6d131e4e6e43570992902`. Nur Breite 13, Länge 64 und Profil 13.3. Kein Eingriff ins Repo.


| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Beide Zehnerzeilen ausgeschlossen; damit fällt der Zweig $\pi'=1$ von 13.3 unter den übernommenen Eingängen. | Hergeleitet und vollständig nachgerechnet. | $\kappa_0=10$, $j=13$, $b=0$, $eta=(7,8,9)$, $R_7\cap R_8=0$; beide $r=(7,8,8)$ und $r=(7,8,9)$. |
| Vier der acht Randzeilen von $\pi'=2$ ausgeschlossen. | Hergeleitet; Einerquotient separat nachgerechnet. | $\kappa_0=11$, $j=12$. Die vier Zeilen mit $j=13$ und kleinere $\kappa_0$ bleiben. |
| Kein 64er. | Nachgerechnet, in den geprüften Zeilen. | Kein Ausschluss von 13.3 insgesamt. |

## 1. Eingänge und Notation

**Übernommen.** `chatgpt-13-3-pi-eins-rest.md` §§1 und 6 (Zehnerzeilen, Querdefizite), `chatgpt-13-3-pi-eins.md` §§1, 4–6 (Rahmen, Punktlemma, dichter Dreierschnitt), `fable-beweisarchitektur-m13.md` §§3 und 6 (Produktspann, Lemma S, maximale Paarbasis). Der Beweis setzt diese Eingänge voraus; die Gegenlesung und die Lean-Eingänge werden nicht ersetzt.

**Übernommen.** Schreibe $A=\mathbf F_2^3, X=\mathbf F_2^{13}$. Die drei Farben heißen hier 7, 8, 9. Ihre reinen Tensoren spannen $B_c\subseteq A\otimes X$ mit Dimensionen $7,8,9$; die Summe in $A\otimes X$ ist direkt. $W_c\subseteq X$ sind die rechten Spanne der Breiten $7,8,8$. Kanal 7 hat keinen Defekt. Die zehn inaktiven Ω-Stellen haben binäre Rahmen $p_{7t},p_{8t},p_{9t}$ mit $p_{9t}=p_{7t}+p_{8t}$ und die entsprechende rechte Summenregel. Ihre zehn Kreuzklassen sind modulo der Summe der Paarfarben unabhängig. Im Quotienten $X/W_9$ projizieren $B_7,B_8$ injektiv und direkt und füllen $A\otimes(X/W_9)$ vollständig.

**Übernommen.** Die sechs aktiven linken Matrizen sind genau das Rechteck ${p,p+T}\times Q$ der Farbwerte $8,9$, wobei $T\ne0$ und $Q$ drei Fano-Punkte enthält. Mindestens eine Matrix hat Nullfarbe 7; daher schneidet $Q$ das Paar ${p,p+T}$. Die achte Farbkomponente des Defekts hat einen Vertreter $p\otimes x$, wobei $x\ne0$ im Achter-Punktblock zu $T$ liegt. Die neunte Farbkomponente entsteht auf einem rechten Zweierraum $K$, den die drei Beiträge zur einzigen rechten Neunerrelation erzeugen. Das dichte $K+\langle x\rangle$ liefert einen reinen 50er auf Breite 10, aber kein automatisch abspaltbares 14er-Verfahren.

## 2. Der gemeinsame Fünferquotient

**Hergeleitet.** Setze $Z=\mathbf F_2^{10}$, mit einer Koordinate pro inaktivem Rahmen. Die lokalen rechten Relationsräume $R_c\subset Z$ sind direkte Summen über linke Punkte. Für 7 und 8 haben sie Dimension 3 und 2. Da $R_7\cap R_8=0$, ist $Z/(R_7+R_8)$ fünfdimensional. Dieser Raum ist der tatsächliche Quotient $X/W_9$: Die zehn rechten Werte der Farben 7 und 8 werden dort jeweils gleich; sie erzeugen den Quotienten, und beide Relationsräume verschwinden. Der kanonische Pfeil ist wegen der gleichen Dimension ein Isomorphismus. Das gilt in beiden Zeilen, auch wenn der Neunerraum in der universellen Beschreibung eine zusätzliche Quotientenlinie braucht.

**Hergeleitet.** Der Vorausfilter prüft, dass die zwanzig projizierten Endpunkttensoren der Farben 7 und 8 zusammen Rang 15 haben. Nenne ihre rechten Punktspannen $E_a$ (Farbe 7) und $F_a$ (Farbe 8). Es gilt $\bar x\ne0$: Sonst verschwindet $T\otimes x\ne0$ aus $B_8$ beim Schnitt nach $W_9$, im Widerspruch zur Injektivität. Für jede aktive Ω-Position $(P,q)$ im Rechteck liegt der Achter-Rechtswert in $x+U_{8,P}$, der Neuner-Rechtswert in $W_9$ und der Siebener-Rechtswert in $U_{7,P+q}$. Die rechte Summenregel liefert folglich
$$
\bar x\in E_{P+q}+F_P\qquad$P\ne q$.
$$
Für $P=q$ entfällt die Bedingung, da der Siebener-Pfad null ist. Für mindestens drei verschiedene $q$ müssen beide Zeilen des Rechtecks dieselbe $\bar x$ zulassen, und wenigstens eines dieser $q$ muss $p$ oder $p+T$ sein. Dies ist ein gemeinsamer Test in fünf Dimensionen, kein paarweises Anpassen der rechten Quotienten.

## 3. Warum die Rahmenaufzählung vollständig ist

**Hergeleitet.** Ein Ω-Rahmen ist eine der 42 geordneten Tripel $a,b,a+b$ mit $a,b\ne0$, $a\ne b$. Anstatt alle Multimengen auf einmal zu listen, werden die Lasten der sieben Fano-Geraden bis auf $\mathrm{GL}(3,2)$ erzeugt und die Lasten einer Geraden auf ihre sechs Rahmen verteilt. Innerhalb einer Last nimmt der Test nur das lexikographische Extremum unter dem Laststabilisator. Für eine Punkt-Farb-Gruppe mit $n$ Stellen und $n_L$ Stellen auf der Geraden $L$ ist der lokale Relationsrang höchstens $\min(\lfloor n/2\rfloor,n-\max_L n_L)$. Denn die Kreuzklassen injizieren modulo dem linken Punkt in einen Raum der Dimension $2(n-\dim R_{c,P})$; eine Relation auf nur einer Geraden gibt dort Null, da alle anderen linken Punkte dieser Geraden modulo dem festen Punkt gleich sind. Der Code erzeugt alle lokalen binären RREF-Räume mit diesen Budgets und prüft das Verbot von Geradenträgern für **jedes** Nichtnullwort.

**Hergeleitet.** Für eine Fano-Gerade $L$ kontrahiere links mit ihrer Normalen und projiziere rechts nach dem Spann der außerhalb $L$ sichtbaren Endpunkte, einschließlich eines etwaigen zusätzlichen Neunerpaares. Alle Paare und inaktiven Terme verschwinden: Bei einem Rahmen außerhalb $L$ liefern die zwei sichtbaren Endpunkte den rechten Spann des Rahmens. Auf dem Rest der rechten Breite $h$ bleibt Rang mindestens $2h$ durch Abflachung am 2h-dimensionalen rechten Eingang; andererseits liegt der Produktspann im Urbild einer höchstens eindimensionalen Pfadklasse, also hat er Dimension höchstens $h+1$. Somit $h\le1$. In der formalen Rechnung auf den $2n_L$ Variablen der Rahmen auf $L$ kann das zusätzliche Paar (erste Zeile) oder der freie Rechtsquotient (zweite Zeile) diese Breite um höchstens eins senken. Notwendig sind deshalb mindestens $2n_L-2$ eingeschränkte lokale Relationen. Mit höchstens sieben lokalen Relationen folgt $n_L\le4$. Bei der Geraden durch $p,p+T$ ist sogar $h=0$: Alle überlebenden aktiven linken Skalare haben dort Nullfarbe 8 und damit dieselbe linke Richtung, die keinen rechten Eingang der Breite $2h>0$ vollständig bedienen kann.

**Hergeleitet.** Innerhalb gleicher Rahmen sind Elementartransvektionen gemeinsame Basiswechsel an beiden rechten Werten. Verglichen wird nur mit einem einzelnen solchen Nachbarn; das Minimum jeder vollen Bahn bleibt sicher erhalten. Keine Auswahl nach Zufall.

## 4. Vollständigkeit des Lifts und Produktspanntest

**Hergeleitet.** In der universellen Rechtsform auf 20 Variablen werden die lokalen 7-, 8- und 9-Relationen als $(r,0),(0,r),(r,r)$ eingebaut. Ihre Unabhängigkeit folgt hier schon aus $R_7\cap R_8=0$. Die drei rechten Neuner-Punktgruppen der besonderen Einrelation sind die einzigen Träger. Bei $r=(7,8,8)$ hat die universelle Form Breite 13; die zusätzlichen Möglichkeiten sind genau $c\otimes(i+j)$, mit $i,j\ne0$ aus zwei verschiedenen alten Neuner-Punktgruppen $a,b$, und $c\notin\{a,b}$. Ein Anteil in der alten Gruppe $c$ lässt sich durch Hinzufügen eines alten reinen Paares am gleichen Punkt abziehen. Bei $r=(7,8,9)$ hat die universelle Form Breite 14; die freie Quotientenlinie wird durch $i+j+k$ mit nichtnullen Beiträgen in drei verschiedenen Neuner-Punktgruppen erzeugt. Wenn die Gerade eine tatsächliche Konfiguration liftet, ist dies einer der getesteten Vektoren. Die Raw-Tests verwerfen nur Rangverluste, die sich durch eine Projektion nicht reparieren lassen, oder die in der ersten Zeile auch nach Hinzufügen eines einzigen Paares unmöglich sind.

**Hergeleitet.** Die Vorlage des Neunerdefekts auf $K$ kann auf seinen drei Nichtnullrichtungen bestimmt werden. In der formalen Summe der Neuner-Punktblöcke ist der volle Kern der rechten Abbildung eindimensional, mit einem Erzeuger auf drei Punktblöcken. Daher gibt es auf $K$ keine weiteren reinen Pfade außer dem Spann der drei Relationsteile: Die Urbilder von $K$ sind genau deren formaler Rechts-Spann. Außerdem enthält bei jedem Punkt $q$ der gewählte Punktblock $U_{9,q}$ **alle** rechten Werte eines reinen Tensoranteils mit linkem Punkt $q$. Wäre ein weiterer solcher Wert nur nach Hinzufügen eines Terms $a\otimes(i,j,k)$ in der formalen Summe möglich, müsste im Fall $a\notin\langle q\rangle$ jeder der drei Trägerpunkte entweder $a$ oder $a+q$ sein (ein Träger $q$ selbst wäre ebenfalls unmöglich). Drei verschiedene Träger schließen das aus. Für $a\in\langle q\rangle$ lässt sich der Term schon in der rechten Koordinate wegheben. Damit ist der Volltest für jede aktive Ω-Position genau
$$
x+k_q\in U_{7,P+q}+U_{8,P}+U_{9,q}.
$$
Die verschiedenen Vertretungen der Defektklasse auf $K$ werden als Nebenklassen der drei reinen Neunervektoren berechnet; jede lokal verbleibende Wahl ändert $k_q$ nur um einen rechten Vektor des Blocks zu $q$. Für Y-Positionen gibt es keine dritte Bedingung: Ihre beiden nichtnullen Pfadkomponenten lassen sich unabhängig wählen. Ein Null-Rechtswert einer inaktiven Ω-Stelle würde ihre Kreuzklasse zu null machen (bei $\rho_8=0$ direkt, bei $\rho_7=0$ über $z_8+z_9$, bei $\rho_9=0$ über $z_7$), daher werden solche Rahmen ausgeschlossen.

**Hergeleitet.** Erst nach allen Filtern wird der Pfadraum $V=B\oplus\langle w\rangle$ aufgebaut. Für jede der 63 linken Matrizen wird der lineare Raum der rechten Faktoren mit Pfad in $V$ exakt bestimmt. Die so entstehenden Rang-eins-Tensoren werden aufgespannt. Nur Dimension 64 kann ein Verfahren ergeben, denn $\Pi^{-1}(V)$ hat genau diese Dimension und enthält alle 39 Brent-Scheiben. In diesem Fall müsste aus der berechneten Basis noch die Faktorliste mit Ausgaben gewonnen und gegen alle Brent-Koeffizienten geprüft werden.

## 5. Auswertung der beiden Zeilen

**Nachgerechnet.** Vollständiger Lauf in beiden Zeilen: 96 Bahnen von Geradenlasten, davon je 56 nach $n_L\le4$. Die nachstehende Zahl „Rahmen“ zählt die Verteilungen innerhalb dieser Lasten vor dem Laststabilisator, nicht Isomorphieklassen. Die Zwischenzahlen können denselben Algebra-Datensatz unter verschiedenen Budgets zählen.

| $r$ | Rahmen | Lokale Dimensionsbudgets | Rang 15 in $X/W_9$ | Nach Rechtecktest | Nach vollständigen lokalen Kernen | Nach Raw-Prüfung | Passende Lifts |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(7,8,8)$ | 156.636.711 | 78.194.805 | 391.455.905 | 803 | 4.374 | 1.406 | 0 |
| $(7,8,9)$ | 156.636.711 | 44.750.486 | 458.212.660 | 595 | 1.424 | 532 | 0 |

**Hergeleitet aus der Rechnung.** Der Fünferquotient allein schließt die Zeilen nicht aus. Er lässt 803 bzw. 595 Einträge für die Siebener/Achterkerne übrig. Erst die gemeinsame Rechnung mit dem Neuner-Zweierkern, dem Geradenquotienten und den Ω-Gleichungen lässt keine kompatible Erweiterung passieren. Das ist ein Ausschluss **vor** einer Suche nach Brent-Ausgaben. Es bleibt keine Zehnerzeile bei $\pi'=1$. Zusammen mit den übernommenen Ausschlüssen in `chatgpt-13-3-pi-eins-rest.md` §§2–5 und `chatgpt-13-3-pi-eins.md` §§2 und 5 fällt der ganze Ein-Defekt-Zweig von 13.3. Kein 64er.
## 6. Erster Übertrag auf π′ = 2

**Übernommen.** `chatgpt-straffe-kette-13-3.md` §2.5 und `chatgpt-straffe-kette-13-3/ausgabe/budgets.txt`: Bei $\kappa_0=11$ gibt es acht numerische Eingangszeilen. Vier haben $j=12$ und jeweils $\sum r_c=22$:
\[
(r,e,b)=((6,6,10),(0,0,1),0),\quad ((6,7,9),(0,0,1),0),
\quad ((6,8,8),0,1),\quad ((7,7,8),0,1).
\]
Hier steht $e=0$ für $(0,0,0)$. Nach Fables Identität $r=6m-|\Omega|+\sigma/2$ und der Straffheitsbrücke in `fable-beweisarchitektur-m13.md` §§0 und 4 braucht $\theta>0$ bei Länge 64 mindestens 15 Ω-Stellen: Genau 14 machten $\sigma=0$ und den Pfadraum rein. Bei 11 inaktiven Ω-Stellen sind also unter den sieben aktiven mindestens vier Ω.

**Hergeleitet (die vier Zwölferzeilen).** Der Inaktivenrechtsraum der Breite 12 trägt alle 22 bekannten reinen Pfade. Er saturiert $f_{12}=22$ (Lemma S). Im Einerquotienten ist deshalb der Produktspannrang 6, der Pfadraum hat Dimension 3, sein Bild des früheren Paarraums ist eine reine Linie und die beiden Defektdimensionen bleiben erhalten. Sieben aktive Produkte ergeben sieben **verschiedene Paare aus linker Matrix und Nichtnulldefekt**: Gleiche Paare würden oben zum selben inaktiven Raum modulo dessen Spann gehören, da sich die beiden Produkte mit gleicher linker Matrix und gleicher Defektklasse zu einem inaktiven Rang-eins-Tensor addieren. Die Projektion erhält die linke Matrix und identifiziert keine Defektklassen.

Auf rechter Breite eins hat jeder nichtnullige Pfad höchstens zwei belegte Farben. Ein zweifarbiger Pfad bestimmt den linken und rechten Faktor eindeutig; ein einfarbiger Pfad liefert genau zwei Möglichkeiten, beide Y. Außerhalb der Paarlinie sind sechs Pfadvektoren verfügbar. Sieben aktive Paare bei höchstens drei Y erfordern daher einen doppelt verwendeten einfarbigen Pfad und die Verwendung **aller** sechs Nichtnullpfade außerhalb der Paarlinie. Damit sind alle Vektoren des 3-Raums höchstens zweifarbig. Wähle die reine Paarlinie $b$, den zusätzlich benutzten einfarbigen Pfad $u$ und einen Ergänzungsvektor $v$. Haben $b,u$ verschiedene Farben und hätte $v$ eine dritte, kann man durch unabhängiges Addieren von $b$ und $u$ alle drei Komponenten zugleich nichtnull machen. Haben $b,u$ dieselbe Farbe, kann man bei zwei weiteren Farben in $v$ durch eine Addition in $\langle b,u\rangle$ ebenfalls alle drei Komponenten nichtnull machen. Also ist der gesamte Pfadraum auf höchstens zwei Farben getragen.

Wähle die ausgelassene Farbe. Alle zweifarbigen Produkte haben dieselbe rechte Richtung (diejenige mit Nullauswertung in dieser Farbe). Quotientiere den rechten **Eingangsformraum** nach dieser Richtung. Die drei Multiplikationsscheiben bleiben dort links dreidimensional: Ihre übrig bleibende innere Linkskomponente ist für jede der drei Ausgabereihen dieselbe nichtnullige innere Auswertung. Nur einfarbige Produkte können sie spannen; also müssen deren linke Fano-Punkte $A$ erzeugen. Folglich spannen mindestens drei unabhängige einfarbige Pfade den ganzen dreidimensionalen Pfadraum. Ein so zerlegter Raum mit höchstens zwei Farben hat höchstens $(2^1-1)(2^2-1)=3$ zweifarbige Pfade; jeder davon trägt höchstens ein Ω-Produkt. Das widerspricht den mindestens vier aktiven Ω. Alle vier $j=12$-Zeilen fallen.

**Hergeleitet (Geradenquotient für die vier Dreizehnerzeilen).** Die Dimensionsrechnung aus §3 benutzt auf der Restbreite $h$ nun höchstens zwei Defektpfade. Sie gibt $2h\le h+2$, also $h\le2$. Für die vier $j=13$-Zeilen ist die universelle Rechtsform schon von Breite 13 ($(D,b)=(24,0)$ oder $(23,1)$, $D=13+11-b$), und es gibt kein zusätzliches reines Paar außerhalb des inaktiven Spanns. So bleiben die gleichen lokalen Geradenfilter $2n_L-2\le\sum_{c,P}\min(d_{c,P},n_{c,P,L})$ anwendbar, sofern $d_{c,P}$ als wirklicher lokaler Rechtskern gerechnet wird. Nicht übertragbar ist die eine universelle Achter-Rechtsrichtung: Zwei Defektrichtungen können unterschiedliche Farben und rechte Vertreter haben. Hier müssen alle drei Nichtnullklassen derselben Defektebene gemeinsam getestet werden. Die vier $j=13$-Zeilen und der Bereich $\kappa_0\le10$ sind damit nicht entschieden.

**Nachgerechnet (unabhängiger kleiner Kontrollweg).** `pi2.py` zählt alle 10.795 binären Zweiebenen modulo der fixierten reinen Linie im Einerquotienten. 57 Urbilder werden tatsächlich von Rang-eins-Tensoren aufgespannt. Ihre Anzahlen möglicher aktiver Paare $(\text{linke Matrix},\text{Defektklasse})$ sind $(0,12)$ in einem, $(3,4)$ in 24 und $(3,6)$ in 32 Räumen, in der Reihenfolge (Ω, Y). Mit höchstens drei Y tragen sie also höchstens sechs aktive Paare. Das bestätigt den Ausschluss der vier Zwölferzeilen ohne einen Suchansatz im ursprünglichen 64er.

**Übernommen, nicht weiter entschieden.** Die vier anderen Zeilen bei $\pi'=2,\kappa_0=11$ sind bei $j=13$: $((6,7,10),(0,0,1),b=0)$, $((6,8,9),(0,0,1),b=0)$, $((7,7,9),(0,0,1),b=0)$ und $((7,8,8),(0,0,0),b=1)$, jeweils $(r,e,b)$. Für kleinere $\kappa_0$ wurde hier kein Volltest gerechnet.

## Reproduktion

**Nachgerechnet.** Das ZIP enthält `kappa.cpp`, `decode.py`, `pi2.py`, `run.sh` und die Referenzausgaben. C++17 (GCC oder Clang mit `unsigned __int128`) und Python 3 genügen. Die vollständigen Zeilenprotokolle der beiden Fälle wurden nach Bahnnummer zusammengeführt; doppelt gerechnete Bahnen liefern identische Einzelzeilen. `run.sh` erzeugt diese Protokolle neu, prüft gegebenenfalls ausgegebene Produkte vollständig gegen Brent, führt den Einerquotienten-Kontrolltest aus und vergleicht die Ausgaben am Ende per `diff`. Den Vergleich mit dem gelieferten Skript habe ich zusätzlich an Bahn 55 in beiden Zeilen ausgeführt. Die breite Rechnung ist je nach CPU länger; `JOBS` steuert die Parallelität. `FIRST=55 LAST=55 JOBS=1 ./run.sh` prüft die kurze Einzelbahn samt Kontrollrechnung. Keine Zufallsfilter und kein Solver.
