Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: die Defektebene π′ = 2

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Gegenstand: Profil 13.3, Länge 64, g = 0, θ ≥ 1, π′ = 2. Repo nur gelesen. Keine Arbeit an π′ ≥ 3 oder anderen Breiten als Zielformaten; die Breiten 1–4 kommen ausschließlich als Quotienten vor.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Alle vier Elferzeilen mit j = 13 fallen. | hergeleitet und nachgerechnet | Die drei b = 0 durch eine Fano-Rechtecksperre, die b = 1 durch den gemeinsam gerechneten Viererschnitt. |
| Ein reiner saturierter Schnitt mit j = 10, 11 oder 12 fällt bei κ₀ ≤ 10. | hergeleitet und nachgerechnet | Volle Aufzählung geeigneter Zweiebenen in rechter Quotientenbreite 3, 2 bzw. 1. |
| Bei κ₀ = 10 bleiben sechs Zeilen, alle j = 13, e = 0, b = 0; bei κ₀ = 9 bleiben 14, davon eine mit b = 1. | nachgerechnet aus hergeleiteten Filtern | Vollständige numerische Restliste im ZIP; keine Existenzbehauptung. |
| π′ = 2 insgesamt | keine Entscheidung hergeleitet | Kein 64er gefunden; keine Untergrenze κ₀ ≥ 1 aus den neuen Filtern. |

## 1. Übernommene Eingänge und gemeinsamer Quotiententest

**Übernommen.** `fable-beweisarchitektur-m13.md` §§3–6 und `opus-gegenlesung-produktspann.md`: Der Produktspann ist das Urbild eines Pfadraums V unter Π, der Kern τ(A⊗X) hat Dimension 39. In binären Koordinaten mit linken Zeilen p,q und rechten Zeilen x,y ist der Pfad
$$
\Pi((p,q)\otimes(x,y))=(p\otimes x,\;q\otimes y,\;(p+q)\otimes(x+y)).
$$
Hier X = F₂¹³, A = F₂³. V hat Dimension 25, der von reinen Pfaden in V erzeugte Paarraum ist B = ⊕ B_c von Dimension β = 23. `chatgpt-straffe-kette-13-3.md` §§2.1–2.5 liefert κ₀ ≤ 11, die inaktiven Ω-Rahmen, die unabhängigen Kreuze modulo B^E = Σ B_c in A⊗X (die Summanden sind direkt) und die Profilbudgets. `chatgpt-13-3-kappa-zehn.md` §6 liefert die vier j = 13-Zeilen und den Ausschluss der vier Elferzeilen mit j = 12. Dort auch: Mindestens 15 Ω-Stellen, somit bei κ₀ Inaktiven mindestens 15−κ₀ aktive Ω, höchstens drei aktive Y, und insgesamt 18−κ₀ aktive Stellen. Keiner dieser Projekteingänge wird hier erneut formal verifiziert.

**Übernommen.** Lemma S in `a10-a12/fable-beweisarchitektur.md` §3, eingesetzt wie in `chatgpt-straffe-kette-13-3.md` §2.2: f_j = 2j−1 als Obergrenze für den Pfad-Schnitt, zusätzlich f₁₁ = 20, f₁₂ = 22; f₀ = 0. Die in den Quotienten verwendeten binären Ränge bei rechter Breite 1,2,3,4 sind 6,11,15,20. In `chatgpt-13-3-pi-eins.md` §§1 und 5 stehen f₁ = 1, die direkten rechten Punktpaare innerhalb einer Farbe und die binäre Punktkapazität 2/3/7 bei Breitenlücke 0/1/≥2.

**Hergeleitet.** Hat ein rechter Schnitt S der Breite j bereits f_j unabhängige **reine** Pfade, so ist der ganze Schnitt von V rein und die Projektion identifiziert keine der drei Nichtnullklassen von V/B. Auch jedes Paar (linke Matrix, Defektklasse) bleibt ablesbar: ein aktiv projiziertes Produkt kann nicht null werden. In der ursprünglichen maximal inaktiven Basis sind diese Paare verschieden. Andernfalls wäre die Summe zweier betreffender Produkte wieder ein Rang-eins-Produkt mit gleicher linker Matrix und Pfad in B, also im Spann der inaktiven Basisprodukte. Damit wäre die Ausgangsbasis abhängig. Ω- und Y-Typ bleiben unter der rechten Projektion erhalten.

**Hergeleitet.** Im rechten Quotienten sei C das Bild von B. Zu jeder nichtnullen Klasse z im Pfadquotienten modulo C sammle ich:
1. die **Menge** linker Matrizen, für die ein Produkt in z liegt;
2. alle Rang-eins-Tensoren dieser Klasse.
Eine Ebene hat genau die Klassen u,v,u+v. Zähle die Mengen **über diese drei Klassen gemeinsam**, einmal pro Paar aus linker Matrix und Klasse. Dann spanne die Tensoren aller drei Klassen zusammen mit den inaktiven Tensoren auf. Wenn von den drei Klassen weniger als zwei durch Produkte verfügbar sind, kann die Ebene nicht erzeugt werden. Daher reicht es vollständig, über Paare verfügbarer Klassen zu laufen; der dritte Vektor wird nicht unabhängig gewählt. Die verlangte Rangzahl ist 3(13−j)+25−f_j. Diese Rechnung ist ein Ausschlussfilter, keine Suche nach Ausgaben.

## 2. Die drei Elferzeilen mit einer Punkt-Tensorrelation

**Übernommen.** Aus dem Elferbudget: (r,e) ist eines von ((6,7,10),(0,0,1)), ((6,8,9),(0,0,1)), ((7,7,9),(0,0,1)), jeweils b=0 und j=13. Allgemein gilt für die inaktiven Rahmen k=κ₀, k ≤ 3w_c−r_c und w_c ≤ r_c für die **rechten** Farbbreiten w_c. Zwei Farbspannen erzeugen den gesamten Inaktivenrechtsraum X′, weil die drei Rechte eines Rahmens zu null summieren.

**Hergeleitet.** Nenne die beiden anderen Farben 1 und 2. Eine Punkt-Tensorrelation in der Ausnahmefarbe 3 hat die Form Σ_P P⊗v_P = 0. Mindestens sechs verschiedene v_P sind nichtnull: Fables Lemma H (`a10-a12/fable-beweisarchitektur.md` §4) schreibt v_P = L(P)+v₀, und L muss wegen der trivialen paarweisen rechten Punktschnitte injektiv sein. Schreib v_P als Summe der Endpunktrechte an P mit Koeffizienten γ_t. Farblich bezeichne einen Rahmen mit (a_t,b_t,a_t+b_t) und seine Rechte mit (x_t,y_t,x_t+y_t). Die Relation liefert
$$
T=\sum_t\gamma_t(a_t+b_t)\otimes x_t =\sum_t\gamma_t(a_t+b_t)\otimes y_t.
$$
T ist nichtnull: modulo B^E ist die linke Summe die nichttriviale γ-Summe der unabhängigen Kreuze. T liegt in A⊗(W₁∩W₂). Komplementäre W₁ und W₂ fallen sofort, insbesondere (6,7,10).

**Hergeleitet.** Wenn dim(W₁∩W₂) = 1 und w_i = r_i für i=1,2, schreibe T = P₀⊗z. Die rechten Punktblöcke sind in beiden gewöhnlichen Farben direkt: Die Summe ihrer Dimensionen ist r_i, und sie erzeugen w_i=r_i. Jede Punktkomponente der Gleichung für T hat daher links die Richtung P₀. Ein markierter Rahmen kann in keiner gewöhnlichen Farbe am Punkt P₀ sitzen. Sonst wäre die dazugehörige Teilsumme von T bereits in der betreffenden reinen Farbe, obwohl sie modulo B^E eine nichtleere Summe der unabhängigen Kreuze ist.

**Hergeleitet (Rechteckregel).** Innerhalb gleichfarbiger identischer Rahmen kann ein gemeinsamer binärer Stellenbasiswechsel γ auf eine markierte Stelle beschränken; er erhält die Endpunktspannen und die Kreuzunabhängigkeit. Für ein gewöhnliches Farbfeld am Punkt a≠P₀ normiere P₀=1 und a=2. Die andere gewöhnliche Farbe hat als Wert weder 1 noch 2, also ist sie in {3,4,5,6,7}. Für jedes Funktional, das P₀ tötet, muss die Teilsumme der markierten Rechte mit Gewicht f(a+b) null sein. Eine solche nichtleere Relation darf nicht ganz auf einer Fano-Geraden sitzen: Modulo a hätten die anderen linken Punktwerte derselben Geraden dieselbe Klasse und die Kreuzsumme verschwände. Für die Funktionswerte f(a+b) heißt das: Die Belegung von 4 ist mit 5 gekoppelt, und 6 mit 7. Nachprüfung per Tabelle: Für a=2 sind die zugehörigen Ausnahmefarben in dieser Reihenfolge 6,7,4,5; die beiden Paare haben jeweils gleiches Bild modulo ⟨1⟩. Eine einzelne Stelle der Paare ist durch das Funktional, das den anderen Paarwert modulo ⟨1⟩ tötet, eine verbotene Relation auf nur einer Geraden. b=3 (Ausnahmefarbe 1) ist frei.

Somit gilt für jeden markierten Rahmen mit Ausnahmefarbe ≠P₀: Das Addieren von P₀ an den zweiten gewöhnlichen Punkt liefert wieder einen markierten Rahmen. Nach Vertauschen der beiden gewöhnlichen Farben gilt dasselbe für den ersten Punkt. Diese Rahmen kommen in vollständigen Rechtecken zu vier Stellen vor; jedes trägt höchstens zwei verschiedene Ausnahmefarben. Da mindestens fünf der sechs benötigten Ausnahmefarben von P₀ verschieden sind, braucht es mindestens drei Rechtecke und damit mindestens zwölf markierte Stellen. Widerspruch bei κ₀≤11.

**Hergeleitet / nachgerechnet.** In den beiden übrigen Elferzeilen sind die gewöhnlichen Rangsummen jeweils 14. Bei j=13 ist der Schnitt höchstens eindimensional; bei Gleichheit haben beide w_i=r_i. Also fallen auch (6,8,9) und (7,7,9). `marks.py` kontrolliert den lokalen Rechteckfilter unabhängig über alle markierten Teilmengen im normierten Fall, auch ohne Budget für die Zahl der lokalen Relationen.

## 3. Die vierte Elferzeile: (r,e,b) = ((7,8,8),0,1)

**Übernommen.** `chatgpt-straffe-kette-13-3.md` §§2.3–2.4: Der nichttriviale Relationskern hat hier genau neun markierte Stellen. Der rechte markierte Spann hat Breite 9, der reine Endpunktrang ist 17 = f₉. Der Beweis dieses Rahmenschritts benutzt e=0, b=1, j=13, D=23 und die Rahmenbudgets, nicht π′=1. Aus ihm wird **kein** früherer Defekttest übernommen.

**Hergeleitet.** Im Viererquotienten bleiben sechs reine Pfade. Sie werden genau von den sechs projizierten Endpunkten der zwei unmarkierten Rahmen erzeugt: Im Elferbudget ist Σr=23=β, also gab es keine weiteren reinen Erzeuger. Die vier rechten Werte der beiden Rahmen spannen die ganze Restbreite vier und bilden eine Basis. Normiere sie auf (1,2) und (4,8); normiere links den ersten Rahmen auf (1,2,3). Der zweite Rahmen läuft vollständig über die 42 geordneten binären Fano-Rahmen. Verlangt sind mindestens sieben aktive Paare, darunter vier Ω, und Rang 3·4+25−17 = 20.

**Nachgerechnet.** `quot4.cpp`: 42 Rahmen, 3.853.874.253 Ebenen mit mindestens zwei verfügbaren Klassen, davon 37.590 mit hinreichend Paaren und hinreichend Ω. Ranghistogramm: 12.366 mit Rang 16 und 25.224 mit Rang 17. **Kein Rang 20.** Die drei Klassen werden pro Ebene gemeinsam gerechnet; es gibt keine voneinander unabhängig gewählten Aktivitätsmuster.

**Unabhängige Kontrolle der Reduktion / nachgerechnet.** `blocks.py`: Jede der beiden rechten Zweierhälften des Viererschnitts enthält drei reine Pfade. Wäre der Viererschnitt von Rang 20, dürfte er in keiner Hälfte mehr als drei Pfaddimensionen tragen: Abtrennen der Hälfte lässt mindestens Rang 11 und kostet 6 plus den Pfad-Schnitt. Also bleiben die Defektklassen schon in der Projektion auf die jeweils andere Hälfte getrennt. Im normierten Zweierblock wurde keine Ebene mit Rang 11 und mindestens sieben aktiven Paaren, darunter vier Ω, gefunden. Dieser kürzere Test ergibt ebenfalls den Ausschluss, ohne den großen Zähler zu benutzen.

## 4. Kleinere κ₀: saturierte Schnitte und der Relationskern

**Hergeleitet.** Bei κ₀≤10 brauchen die projizierten Daten mindestens acht aktive Paare und mindestens fünf Ω. Wenn der reine Inaktivenspann einen Schnitt mit j=10,11,12 saturiert, sind Restbreiten 3,2,1, Dimensionen von C sind 4,3,1 und erforderliche Produktspannränge sind 15,11,6. Der Test aus §1 gilt auf jedem solchen Schnitt, nicht nur auf dem ganzen Inaktivenrechtsraum.

**Nachgerechnet.** `cuts1.py`, `cuts2.py`, `cuts3.cpp`: Kein passender Rang. In Breite 1 passiert bereits kein Paar-/Ω-Muster mit dim C=1. In Breite 2 passieren 5.324, maximaler Rang 10. In Breite 3 passieren zusammen 75.801, maximaler Rang 13. Die Aufzählung beginnt mit reinen Generatoren, weil die Projektion reiner Generatoren rein oder null ist. Bei Breite 2 werden alle erzeugten Räume modulo GL(A), GL(X) und Farbpermutation gerechnet. Bei Breite 3 reicht es, den größten Farbblock per elementaren Zeilen- und Spaltenadditionen zu normieren und die restlichen Farbblöcke unnormiert zu probieren. Ausgeschieden sind vorher rechte Linien mit Pfad-Schnitt im reinen Raum >2 (Breite 2) bzw. >1 (Breite 3): Beim Abtrennen einer Linie muss mindestens der binäre Rang 6 bzw. 11 übrig bleiben. Es wird keine Isomorphiezahl für alle Kandidaten in Breite 3 beansprucht.

**Hergeleitet.** Für κ₀≤10 implizieren die übernommenen Budgets
$$
b\ge\kappa_0-D+j,\qquad 7b\le3\kappa_0-D,\qquad 6b\le2\kappa_0-j,\qquad r_c\ge\lceil\kappa_0/2\rceil.
$$
Hier D=Σ(r_c+e_c). Sie geben b≤1: b≥2 liefert j≤2κ₀−12; zusammen mit 3j−κ₀≥3⌈κ₀/2⌉ bleibt bei κ₀≤10 nicht einmal κ₀=10,j=8 möglich. Bei b>0 gilt r_c+e_c≤κ₀−3, daher e_c=0. Denn Fables Lemma P (`a10-a12/fable-beweisarchitektur.md` §4, die Beweisschritte benötigen hier nur die trivialen Punktschnitte) liefert bei e_c>0 rechte Breitenlücke mindestens zwei, somit 2r_c−κ₀≥6; dies ist mit r_c≤κ₀−4 unvereinbar. Satz 2 aus demselben Bericht (§5, markierte Relation) greift mit e=0 und S1 und erzwingt wenigstens neun markierte Stellen. Also κ₀=9 oder 10 in b=1.

**Nachgerechnet.** `marked10.cpp` und `marked10.py` adaptieren den markierten Rahmentest aus `chatgpt-straffe-kette-13-3`. Es bleibt für N=9 nur Breite 9 und markierter Rang 17, für N=10 nur Breite 10 und Rang 19. Zur Abdeckung: Die getroffene Geradenmenge hat mindestens sechs Geraden, jede markierte Punkt-Farb-Gruppe hat mindestens zwei Stellen, und die Gruppenzahl ist höchstens N+1 (Fables Lemma R3). Für κ₀=9 bzw. 10 erzwingt die arithmetische Summe für die beiden größten Farben mindestens (6,5) bzw. (7,6). Zahl der markierten Gruppen je Farbe ≤κ₀−r_c und mindestens drei. Daher genügt als erste Farbe ein kollinearer oder ein nichtkollinearer Dreier, als zweite höchstens vier Gruppen, als dritte höchstens fünf. Das formale Rechtsmodell quotientiert nach den Gruppensummen; jeder tatsächliche rechte Spann ist ein weiterer Quotient. Breite mindestens N folgt wieder aus Lemma R3. Der Rechner prüft die tatsächliche Kreuzunabhängigkeit und überprüft die Punktdirektheit. Nur die beiden markierten Breiten oben bleiben.

**Hergeleitet.** Bei N=κ₀ ist j damit bereits fest. Bei κ₀=10,N=9 ist noch ein Rahmen vorhanden, der die Breite um höchstens zwei erhöhen kann. Das schließt j=12. Alle verbleibenden κ₀=10,b=1-Zeilen haben j=10 und Σr=19 und fallen durch den Dreierschnitt. Bei κ₀=9 bleibt nur j=9, r=(5,6,6), e=0, b=1. Der dazu entstehende Viererschnitt hat sechs reine Pfade, aber **keine** bewiesene Zweierblockzerlegung wie in §3; ihn gleichzusetzen wäre ein zusätzlicher unbewiesener Schritt.

## 5. Sonstige numerische Filter und genauer Rest

**Hergeleitet.** Die Tabelle `zwischen.tsv` setzt zusätzlich zu §4 die übernommenen Bedingungen aus `chatgpt-straffe-kette-13-3.md` §2.2 ein: Σr≤min(23,3j−κ₀,f_j), k≤3w_c−r_c und w_c≤r_c. Die beiden gewöhnlichen Breiten bei genau einer Ausnahmefarbe passieren außerdem §2. Wenn (2r_c−κ₀)/3 unter zwei liegt, ist e_c=0, bei Defekt zwei e_c≤1; stets e_c≤κ₀−r_c. Für κ₀≤10 reicht diese Version, da bei Defekt >2 zwingend r_c=κ₀ und e_c=0. Die reine Farbhülle B erzeugt rechts ganz X: Andernfalls projiziert sie zu null in Breite h>0, wo maximal 3h+2 Produkte spannen könnten. Das widerspricht dem binären Rang in Breite h≤12. Darum muss der noch nicht von den Inaktiven erreichte Rechtsraum der Breite 13−j von den 23−Σr restlichen reinen Generatoren abgedeckt werden.

**Hergeleitet (Übertrag des Auswertungsfilters).** Der Schritt aus `chatgpt-straffe-kette-13-3.md` §2.2 benötigt bei e>0 den Rang k_H≥11, nicht selbst β=24. Hier liefert Fables Lemma D (`a10-a12/fable-beweisarchitektur.md` §8) weiterhin k_H≥12−u. Wenn u≤1, hat der Auswertungskern Dimension höchstens zwei. Eine Punkt-Tensorrelation hat nach Lemma H auf den sieben Punkten affine Form, ihre Auswertung ist P⊗α, denn die Summe auf jeder Fano-Geraden liegt in deren Ebene, und die gemeinsame affine Translation liegt damit im Schnitt aller Ebenen. Die Parallelität zwingt einen gemeinsamen α. Dieser ist nicht null (L hat Rang drei), also sind alle sieben Beiträge nichtnull. Der Auswertungsurraum zu A⊗⟨α⟩ hat Breite höchstens fünf. Da κ₀≤10, sind unter sieben Punktgruppen mindestens vier eindimensional. Drei dieser Gruppen liefern in den beiden anderen Farben zusammen mindestens vier weitere reine Dimensionen über demselben Rechtsraum; in der Ausnahmefarbe liegen schon sechs. Genauer: Wenn in beiden anderen Farben mindestens zwei Punkte auftreten, liefern sie je zwei; wenn eine konstant ist, liefert die andere drei, unabhängig nach Auswertung auf den drei unabhängigen P⊗P. Das widerspricht f₅=9. Damit verlangt e>0 hier u=2. Nach den übernommenen Profilformeln aus `chatgpt-straffe-kette-13-3.md` §2.1 folgt d_Ω=q_Ω=1, |Ω|=18 und keine aktive Y-Stelle.

**Hergeleitet / nachgerechnet (konservative Kapazitätsrechnung).** `capacity.py` unterscheidet die lokalen Inaktivbreiten w_c von den Breiten w_c^B der ganzen reinen Farbhülle mit Rängen β_c. Es probiert alle β_c≥r_c und w_c≤w_c^B≤w_c+β_c−r_c. Auf den drei Nichtnullklassen prüft es je Farbe die Nichtnullmasken der linearen Pfadabbildung modulo B_c und ihrer weiteren Projektion nach rechts modulo W_c^B. Jede solche Maske ist leer, ein Zweiersatz oder der Dreiersatz; ihr Rang ist 0,1,2. Der Querpreis aus `chatgpt-13-3-pi-eins.md` §2 verallgemeinert sich zu
$$
y_c\ge\max(0,\;16+\beta_c-3w_c^B-3t_c),
$$
wobei t_c der Rang der weiter projizierten Abbildung und y_c die Zahl aktiver Y mit Nullfarbe c ist. Denn alle nichtnullen transversen Werte, die durch aktive Produkte auftreten, haben rechte Faktoren im Spann von höchstens t_c Richtungen (wähle eine Basis aus auftretenden Werten). Der entsprechende Beitrag hat höchstens Rang 3t_c. Nur Y mit Nullfarbe c können darüber hinaus beitragen; der Paarraum kostet höchstens 23−β_c Dimensionen. Pro auftretender Klasse sind mindestens zwei Farben modulo B_c aktiv, sonst wäre der Pfad des Produkts schon rein modulo B. In einer transversen Farbe ist der linke Punkt fix; sonst gilt die übernommene Punktkapazität 2/3/7. Zwei Punktwerte bestimmen die linke Matrix. Bei Y müssen diese identisch sein, und die dritte Farbe ist null. Die Rechnung kombiniert diese Obergrenzen über alle drei Klassen und erlaubt im Zweifel zu viele Konfigurationen. Sie sagt nichts über die Realisierbarkeit eines Überlebenden.

**Nachgerechnet.** Der engste noch nicht entschiedene Zehnerrand ist genau j=13, e=0, b=0. Er umfasst diese sechs Rangtripel (Anzahl der nach Kapazität noch zulässigen geordneten rechten Breitentripel):
$$
(5,8,10):3,\quad(5,9,9):4,\quad(6,7,10):3,\quad (6,8,9):5,\quad(7,7,9):7,\quad(7,8,8):12.
$$
Dort ist D=23 und der universelle rohe Quotient hat exakt rechte Breite 2·10−(30−23)=13, da b=0. Es bleibt kein weiterer rechter Kern frei. Offen ist die Wahl der Rahmen und der örtlichen Kerne und danach die gemeinsame Zweiebenenprüfung in Breite 13. Sie lässt sich bei festem B in lineare Schnitte übersetzen: Für die zugeordneten linken Matrizen der drei Klassen seien F₁,F₂,F₃ die Schnitte ihrer jeweiligen Pfadbilder modulo B. Gesucht sind u∈F₁ und v∈F₂ mit u+v∈F₃, unabhängig, zusammen mit dem vollen Spannrang. Dieser Volltest wurde für die sechs Zehnerzeilen nicht durchgeführt.

**Nachgerechnet.** Anzahl numerischer Zeilen nach Kapazitätsrechnung für κ₀=0,1,…,10: 1,1,2,4,8,13,22,26,26,14,6. Die kleinste noch nicht ausgeschlossene numerische Zeile ist κ₀=0,j=0,r=e=0,b=0. Das ist keine Realisierung und keine Aussage, dass das Ausbleiben einer Untergrenze intrinsisch ist. `rest.jsonl` enthält alle 123 Zeilen; je Zeile k,j,r,e,b, anschließend für jede überlebende Inaktivbreite die zugehörigen Möglichkeiten (β,w^B). Insbesondere liegt der gesamte kleine positive Relationskern noch in genau der Neunerzeile aus §4. Keine Folgerung für das ganze Profil oder für den binären Rang 64 gegenüber 65.

## 6. Reproduktion

**Nachgerechnet.** ZIP: C++17 und Python 3, keine Zusatzpakete, kein Solver. `./run.sh` kompiliert in einem temporären Verzeichnis, zählt neu und vergleicht **alle** Ausgaben einschließlich der numerischen Restlisten am Ende mit `referenz/` per `diff -r`. Der Vierer-Elfertest braucht allein ungefähr 100 Sekunden auf einem Kern; der volle Lauf mit Endvergleich gemessen 2 min 21 s auf derselben Maschine. `quot4.py` liefert die gemeinsamen elementaren Bitoperationen für Python; der breite Vierer-Elfertest im ZIP benutzt die C++-Fassung. `marked10.cpp` und `marked10.py` sind von den oben genannten Rahmenskripten abgeleitet. Keine Repo-Änderung.
