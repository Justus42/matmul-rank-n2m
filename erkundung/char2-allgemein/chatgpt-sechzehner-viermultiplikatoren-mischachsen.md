Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz XVII: drei Multiplikatoren, echter Mischachsen-Gegenzeuge und Spurpreis

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Eingänge aus den vorigen Lieferungen am Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b); ausschließlich lesend. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean ausstehend.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **V4-Vermutung in der starken Form rank(aΛ+bΛ+a²Λ+b²Λ)=4b ist widerlegt.** Ein echter straffer, punktdirekter, unabhängig-klassiger **216/1068** hat b=24, Rang 95 statt 96. Zweiter echter Zeuge: 354/1767, Rang 143 statt 144. | H/N | Vollständige binäre Brent-Verfahren, alle Faktoren nichtnull, positive Ersparnis. Kein Rangrekord, kein Gegenbeispiel zur 16. |
| **Satz M3:** rank(aΛ+bΛ+a²Λ) und rank(aΛ+bΛ+b²Λ) ≥ 3b−4σ₁. Für zwei gleichfarbige Frobenius-Multiplikatoren gilt ≥2b−σ₁; alle anderen Paare ≥2b−3σ₁. | H/N | beliebige Breite und alle Fehlerlagen. F₈-Gewichte, σ₁ Klassenredundanz. |
| **Satz M4-K:** Bei durchgehend derselben Zentralfarbe ODER derselben ausgelassenen Normalen sind alle vier Multiplikatoren auf beliebig vielen fest gerichteten K4-Sektoren direkt. | H/N | bei Klassenunabhängigkeit, für alle Relationsdimensionen. Verschiedene Normalen und zentrale Farben zugleich sind die wirkliche Mischhürde. |
| **Satz TK-M:** Für einen reinen Farbteil des echten Spurdefekts aus XVI mit injektivem Spurwert von Rang t_c, gilt m+2σ₁≥2b+5t_c. | H/N/Ü | echte B- und Y-/Klassen-Kopplung; unabhängig von Breite. Keine Behauptung, T sei null. |
| Stabilität des 216ers für Rechtsquotienten der Dimension 1 oder 2 | H/N | ganzer projizierter Produktspann, beliebige Neuwahl einer Basis daraus; kein Schnitt erhält die Ersparnis k=12, also erst recht keine Verbesserung der Rate 79/16. |
| Allgemeiner Sechzehnersatz | V | weiter offen. |

Das wichtigste neue Ergebnis ist ein echter, vollständig rekonstruierter Mischachsen-Gegenzeuge zur alten Vier-Multiplikatoren-Abkürzung aus Nachtbericht IV §4. Er ist absichtlich kein behaupteter minimaler Algorithmus, hat aber keinerlei Klassen-, Pfad- oder Punktdefekt und positive Ersparnis. Man darf deshalb die vollen vier Ränge nicht einfach aus den sauberen 79er-Bedingungen ableiten. Zugleich lässt sich ein echter Dreierpreis universell sichern. Damit ist die offene Stelle zwischen den beiden bewegten Rahmen wesentlich genauer eingegrenzt.

## 1. Gewichtete Gruppenlisten und Klassenbescheinigung [H/Ü]

Neubezeichnungen nur in diesem Bericht: über K=F₈ mit ω³=ω+1 sei v=(1,ω,ω²). Für einen binären Ω-Rahmen e=(p,q,r=p+q) seien a=v·p,b_e=v·q. Im Folgenden schreibe ich im Multiplikator `b_e` kurz `bvar`, um ihn vom Dimensionsrang b=dimΛ zu trennen. Alle a,bvar,a+bvar sind nichtnullig. Mit m₁=a, m₂=bvar, m₃=a², m₄=bvar² sind die vier Spalten genau diejenigen aus V4 nach Multiplikation mit dem überall auf Ω invertierbaren d_v. Λ ist voller Punkt-Farb-Gruppenraum wie XVI, C_cl der Kern des Ω-Klassenoperators in E/V₀, dim C_cl=σ₁.

Gesucht ist zunächst der Relationsraum

    R_I = { (λ_i)∈Λ_K^I : Σ_{i∈I} m_i λ_i=0 }.

Für ein beliebiges λ-Tupel daraus ist sein Zustandsvektor x_t=(λ_{i,t}) auf jedem Rahmen in der festen Skalarfläche E_e=ker[(m_i(e))_i]⊆K^I. Die 42 Rahmen kennt man vollständig. Die wirklichen rechten Werte erfüllen für jede Box B=(P,c) sämtliche Gruppengleichungen `Σ_{t∈B} x_t⊗x_{t,c}=0`.

Wähle nun beliebige lineare g_B:K^I→V_K, welche auf jedem aktuell zulässigen E_e der Rahmenorientierung die Normalenkompatibilität erfüllen:

    n·(g_{p,0}+g_{r,2})=n·(g_{q,1}+g_{r,2})=0 auf E_e.

Schreibe dort eindeutig `g_{p,0}+g_{r,2}=αp+γr`, `g_{q,1}+g_{r,2}=βq+γ'r`. Die Klassenkoeffizientenliste κ_t=(γ+γ')(x_t) liegt in C_cl: Summe der mit den g_B gewichteten Gruppengleichungen ist null, pro Rahmen ist sie modulo V₀ genau κ_t mal seine Ω-Klasse. Dies ist die bereits hergeleitete Normalklassenrechnung aus ND, hier auf **Multiplikatoren-Zustände** angewandt. Die g_B sind globale lineare Formen, daher gilt die Aussage auch simultan für eine beliebig große linear parametrisierte Familie von λ-Tupeln. Keine kleine Breitenannahme.

Bei σ₁=0 muss κ_t=0 einzeln gelten. Man kann E_e daher durch den Schnitt aller solchen Klassenkoeffizientennullräume ersetzen. Wird ein E_e kleiner, werden die Normalbedingungen an die g_B schwächer; dann wiederholt man den Test. In einer Runde, in der der Raum der Klassenfunktionale auf den gesamten direkten E_e-Skalarzuständen Rang d hat, kostet der Nullschnitt auf einem beliebigen realen R_I höchstens d·σ₁ Dimensionen: wähle eine Basis d solcher Skalarfunktionale; jedes bildet den aktuellen R_I linear in den tatsächlichen Klassenkern ab (σ₁). Auf dem Schnitt gelten sämtliche Funktionsgleichungen, also der neue E_e-Zustand. Das ist der allgemeine Rangpreis. Die Begründung benötigt nicht, dass die Klassenfehler in Λ liegen.

## 2. Die exakten Skalarzertifikate [H/N]

Der Prüfer `certificate.py` führt ausschließlich exakte GF(8)-Elimination aus. Bei einem I mit r=|I| hat die Variable g_B 21·3r Koordinaten. Für jede Rahmenbasis von E_e schreiben wir zwei Zeilen für die normalen Gleichungen und eine Klassenzeile. Letztere ist

    ℓ₀·g_{p,0} + ℓ₁·g_{q,1} + (ℓ₀+ℓ₁)·g_{r,2},

wobei ℓ₀·p=0,ℓ₀·r=1 und ℓ₁·q=0,ℓ₁·r=1 gewählt werden. Sie ist also genau γ+γ'. Quotientiere die Klassenzeilen nach dem Spann der normalen Zeilen. Der Rang der reduzierten Zeilen ist der oben bezeichnete d. Der Kern ihrer linearen Abbildung auf jeder einzelnen E_e-Basis gibt die neuen zulässigen E_e. Das zertifiziert sämtliche Rahmenzustände (lineare Basis genügt); keine vermutete Zuordnung von Fallnamen oder Orbit-Repräsentanten.

| Multiplikatoren | Summe der E_e-Dimensionen pro Schritt | Ränge d | Ergebnis bei unabhängigen Klassen |
|---|---|---|---|
| a,bvar |42 → 0|3|direkt|
| a,a² |42 → 0|1|direkt|
| a,bvar² |42 → 0|3|direkt|
| bvar,a² |42 → 0|3|direkt|
| bvar,bvar² |42 → 0|1|direkt|
| a²,bvar² |42 → 0|3|direkt|
| a,bvar,a² |84 → 42 → 0|1,3|direkt|
| a,bvar,bvar² |84 → 42 → 0|1,3|direkt|
| a,a²,bvar² bzw. bvar,a²,bvar² |84 → 84|0|Test entscheidet nicht|
| alle vier |126 → 126|0|Test entscheidet nicht|

**Satz M3 [H/N].** Aus §1 und Tabelle folgt direkt

    rank_K(aΛ+bvarΛ+a²Λ) ≥ 3b−4σ₁,
    rank_K(aΛ+bvarΛ+bvar²Λ) ≥ 3b−4σ₁,
    rank_K(aΛ+a²Λ), rank_K(bvarΛ+bvar²Λ) ≥ 2b−σ₁,
    rank_K(m_iΛ+m_jΛ) ≥ 2b−3σ₁ (übrige Paare).

Dies sind Untergrenzen, bei negativen rechten Seiten bedeutungslos. Die allgemeinen ⟨3,2,m⟩-Bedingungen gehen nur über tatsächliche binäre Rahmen, die echten Gruppengleichungen und den Klassenoperator ein. Der Beleg für die vier Multiplikatoren ist bewusst nicht aus den Dreierzeilen ergänzt worden; §§4–5 zeigen den Gegenzeugen.

## 3. Fest gerichtete K4-Sektoren und wirkliche Mischhürde [H/N]

Für nichtnulligen binären Vektor v_s und zentrale Farbe c definiere K4(v_s,c) als die zwölf Rahmen, in denen `v_s·P_c=0`, `v_s·P_d=1` für beide anderen Farben. Bezeichne Λ_{v_s,c} die auf diesen Rahmen unterstützten Gruppenrelationen. Diese Klasse ist genau die Sektorform aus Runde XV AX★, sofern die Achsen exakt getrennt sind; hier braucht man AX★ aber nicht als Voraussetzung, denn man kann jeden solchen Sektor als Teilraum von Λ betrachten.

Bei einer Relation zwischen den Multiplikatorbildern vieler Sektoren führe getrennte Zustandskoordinaten pro Sektor. Auf jedem Rahmen sind alle Koordinaten der inkompatiblen Sektoren null; **eine** Vier-Multiplikatoren-Gleichung über die Summe der Sektoren. Die vorherige Bescheinigung wirkt unverändert, weil jede einzelne Sektor-Koeffizientenliste eine echte Gruppenrelation ist. Die Skalarzustände werden nicht komponentenweise künstlich auf null gesetzt. 

Der Prüfer erhält:

- Alle sieben Richtungen bei fester zentraler Farbe (jede der drei Farben separat): 294 Zustandsdimensionen → 210 → 0; Klassenfunktionalränge 2 und 88. 
- Alle drei zentralen Farben bei festgehaltener Richtung (jede der sieben Richtungen separat): 108 → 0; Klassenfunktionalrang 9.

**Satz M4-K [H/N].** Bei σ₁=0 sind die 4 Multiplikatorbilder **über alle Sektoren einer festen Zentralfarbe** direkt, ebenso über alle Sektoren einer festen Richtung. Es wird keine vorherige Direktheit der Sektoren vorausgesetzt: die vollständige Nullsetzung sagt sogar, dass jede einzelne der vier gewichteten Sektor-Koeffizientenlisten verschwindet. Mit Klassendefekt sind dieselben Untergrenzen mit den Verlusten 90σ₁ bzw. 9σ₁ gültig (für die Summe der Dimensionen der jeweiligen Sektor-Domänen); bei gemischten Richtungen und Farben nicht. Die sehr groben Fehlerkoeffizienten sind nicht als nahe zur 16 behauptet.

Die Mischung (v_s,c)=(4,0),(2,1) liefert dagegen 76→76 Skalarzustandsdimensionen (Rang der Klassenfunktionale 0), ebenso der Dreiermix mit (3,2) keine weitere Nullsetzung. Das ist zunächst nur eine Relaxation. Im nächsten Abschnitt wird daraus ein echtes vollständiges Verfahren konstruiert.

## 4. Ein echter 216er und ein zweiter 354er [H/N]

Die Konstruktion ist deterministisch, keine Optimierungsheuristik. Der Leser braucht weder die großen Rohdaten noch einen MATLAB-Solver.

### 4.1 Sektor-Viermultizustände über F₂

Wähle die beiden Sektoren (4,0),(2,1). Pro Sektor und pro einer der vier Multiplikator-Koeffizientenlisten verwende drei binäre Koordinaten (= ein F₈-Wert); zusammen 24 Koordinaten. Pro Rahmen e lasse nur kompatible Sektorvariablen zu und stelle über F₈ die eine Gleichung

    a(λ_{0,0}+λ_{1,0}) + bvar(λ_{0,1}+λ_{1,1})
    + a²(λ_{0,2}+λ_{1,2}) + bvar²(λ_{0,3}+λ_{1,3}) = 0.

Nimm eine binäre Basis dieser Zustandsfläche (3 Gleichungen über F₂) und jeweils eine Ω-Stelle pro Basisvektor. Insgesamt 228 Ω-Stellen. Die 24 ausgewiesenen binären Listen sind gerade die Koordinatenfunktionen auf den Stellen. Die vier F₈-Listen λ_j werden durch Addition der zwei Sektor-Werte zurückgewonnen. Sie erfüllen stellengenau die behauptete nichttriviale Vier-Multiplikatoren-Relation. 

### 4.2 Universeller rechter Raum und tatsächliche Klassen

Jede Stelle erhalte zwei freie rechte Endpunktvariablen x_t,y_t; der dritte ist ihre Summe. Quotientiere die 456-dimensionalen freien Rechtskoordinaten nach sämtlichen durch die 24 Koordinatenlisten vorgegebenen **echten** Punkt-Farb-Gruppengleichungen. Eine Nullraumbasis liefert die konkreten rechten Bitvektoren. Dieser Quotient ist eindeutig bis auf Basiswahl. 

Exakte Daten: m=216, o=228, b=24 (kein weiterer Gruppenrang), S=264, Punktdefekt ΔΩ=0. Die drei Farbpfadspannen sind direkt, Dimensionen 144,144,132; also dimV₀=420. Der Klassenrang ist genau o=228. Weil `420+228=3·216`, sind alle Klassen unabhängig und vollständig; keine Lücke der universellen Konstruktion. (Bei der Dreisektorvariante ergeben sich m=354, o=357, b=36, S=396, ΔΩ=0, die Farbspannen 225,225,225; dort fehlt zunächst eine 30-dimensionale Klassenkomplementfläche.)

### 4.3 Vervollständigung und eigenständige Brent-Rechnung

Die Vervollständigung ist dieselbe algebraische Pfadkonstruktion wie in den Linksblock-Zeugen, wird hier vollständig neu ausgeführt. Ergänze gegebenenfalls außerhalb des direkten Spanns von Pfaden und Klassen einzelne Punktgeneratoren, bis dieser Spann den ganzen äußeren Tensorraum erzeugt (beim zweiten Modell 30, beim ersten keine). Wähle je Farbe eine Basis aus ihren wirklichen Punktgeneratoren. Zu jedem solchen Generator gibt es für die zwei nichtfehlenden Y-Orientierungen die passenden reinen Rang-1-Produkte, deren Pfade ausschließlich den gegebenen Farbpunktgenerator in einer Komponente liefern. Füge sie an die Ω-Produkte an, wähle inkrementell eine unabhängige Produktbasis und schreibe jede der 3m normalen Brent-Zielscheiben eindeutig in dieser Basis. Diese Koeffizienten sind die **Ausgabefaktoren C**. Prüfe den vollständigen Multiplikationstensor, den Produktspann und alle Klassen. Der Prüfer erzeugt beide Datensätze von Grund auf; keine fremde behauptete Liste und kein künstlicher Nullausgabe-Anhang. 

| Modell | m | r | k=5m−r | o | dimΛ | rank vier Multiplikatoren | Soll bei Unabhängigkeit |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zwei Mischsektoren |216|1068|12|228|24|**95**|96|
| Drei Mischsektoren |354|1767|3|357|36|**143**|144|

Beide Verfahren sind straff (r=6m−o), punktdirekt, unabhängig-klassig und alle drei Faktoren jedes Produkts sind nichtnull. Der vollständige Brent-Test und Produktunabhängigkeit werden nachgerechnet. Das 216er hat außerdem K′-Dimension24, zwei Achsen von Dimension12 (in der Explorationsrechnung getrennt ausgewertet); die vier Multiplikatoren scheitern nicht an linken Büschelblöcken, sondern an gemischten echten K4-Sektoren. Alle erzeugten Koordinatenrelationen werden unabhängig im tatsächlichen Λ nachgeprüft, die 4-Mult-Relation über F₈ termweise. Beide haben eine eindimensionale Vierfach-Relationsfläche über F₈. Im ersten Modell (separat gerechnet) q_B=33 und Rang der vier Q_B-Multiplikatoren 131 statt132.

**Konsequenz:** Die in Nacht IV §4 naheliegende Vierfach-Unabhängigkeit darf selbst nach Klassenunabhängigkeit, Straffheit, Punktdirektheit, Achsenstarrheit und positiver Ersparnis nicht verlangt werden. Durch direkte Summen solcher Verfahren vervielfachen sich die Rangdefekte; auch eine absolute konstante Fehlergrenze ist falsch. Der 216/1068 hat Rate 4,94444… (gleiche Rate wie 18/89), nicht unter 79/16. Der gleiche Warnhinweis gilt für die 354/1767-Rate. Kein Minimalitätsnachweis und kein Rangrekord behauptet. Ein auf Minimalität gestützter Vierfachpreis ist weiterhin denkbar.

## 5. Exakter Test der ersten Rechtsquotienten am 216er [H/N]

Ein naheliegender Angriff wäre, den 216er durch kleine rechte Schnitte zu verbessern. Er hat nur 24 Einheiten Spielraum `m−16k`. Der gesamte Pfadtupelraum des straffen Verfahrens ist `D_0×D_1×D_2` (hier D_c sind die drei Farbspannen, nicht die unfarbige Summe). Für einen rechten Quotienten X/U bleibt dies das Produkt der drei projizierten Spannen. Die Dimension des projizierten Produktspanns ist daher exakt

    r'(U)=3(m−j)+Σ_c dim D_c − d(U),
    d(U)=Σ_c dim(D_c∩(V⊗U)),   j=dimU.

Der Zielraum im projizierten Produktspann hat weiterhin Rang3(m−j); die Formel folgt direkt aus dem Kern der Pfadabbildung. Aus diesem Produktspann kann ein Verfahren der Länge r'(U) ausgewählt werden, nicht jedoch automatisch ein kürzeres Verfahren. Die Ersparnis dieser Rangobergrenze ist `k'(U)=k+d(U)−2j`. Für j=1,2 wäre daher jedenfalls d(U)≥2j nötig, um k=12 zu erhalten.

**Einlinien:** Bestimme für jede der 21 Boxen den gesättigten Raum `{x:P⊗x∈D_c}` direkt aus dem Annullator des tatsächlichen D_c. Alle 210 paarweisen Schnitte sind trivial. Für eine rechte Linie ist d(U)≤1. Dies ist eine Prüfung des vollen Pfadspanns, nicht nur der einzelnen ursprünglichen Endpunkte.

**Zweilinien:** Parametrisiere U durch zwei geordnete unabhängige Vektoren x,y. Für jede Farbe und jeden der 63 nichtnulligen Tensorlabels M=(p,q)∈F₂³×F₂³ ist

    L_{M,c}={(x,y):p⊗x+q⊗y∈D_c}

in F₂^{2m} ein linearer Raum. Er wird exakt durch den Annullator von D_c berechnet. Für feste unabhängige x,y ist d(U) die Summe der drei Dimensionen der erfüllten Label-Unterräume; also Summe von drei gewöhnlichen Rängen in Dimension6. Weil ein rechter Einzelstrahl höchstens eine farbige Rangrichtung trägt, kann d≥4 nicht allein aus Rang-1-Tensoren bestehen: U enthält nur drei nichtnullige Rechte; gibt es in den Label-Unterräumen insgesamt mindestens vier unabhängige Tensoren, ist mindestens einer von Rang2. (Andernfalls enthält jede Farbe nur Rang-1-Tensoren; jeder nichtnullige solche Tensor hat einen der drei rechten Werte, und wegen des Einlinienresultats gibt es höchstens drei insgesamt.) 

Nach geeignetem Wechsel der Basis x,y entspricht einer der Rang-2-Tensoren einem der sieben festen, unabhängig gewählten Basen seiner äußeren Ebene in V; damit genügen sieben Startlabels pro Farbe. Innerhalb des zugehörigen L-Raums wird das Schnittgitter exakt verfolgt. In jedem Knoten werden alle Labelbedingungen ermittelt, welche bereits auf dem ganzen Knoten gelten. Ist deren Rangsumme kleiner als die Zielzahl, muss bei einem möglichen Zeugen noch mindestens eine außerhalb ihres jeweiligen Farbspanns liegende Labelbedingung gelten. Schneide nach jeder dieser Bedingungen, kanonisiere und eliminiere Wiederholungen. Knoten ohne unabhängiges x,y können verworfen werden: wenn weder ein Basisvektor noch die Summe zweier Basisvektoren unabhängig ist, liegen alle Basisvektoren entweder in derselben der drei Abhängigkeitsflächen x=0, y=0, x=y, oder die gemischten Typen verwenden denselben von null verschiedenen Vektor. In beiden Fällen enthält der gesamte Knoten kein unabhängiges Paar.

Rechnung: 189 Hilfsräume, 43 tatsächlich besuchte verschiedene Knoten mit Rang-2-Startbedingung und unabhängigem Paar. Von diesen haben 8 abgeschlossene Labelrangsumme 1, 35 Labelrangsumme 2. Das gesamte Schnittgitter ist leer gelaufen (kein Knotenlimit erreicht); damit insbesondere **kein U der Dimension2 mit d(U)≥4**. Es ist möglich, dass ein reiner Rang-1-Labelknoten d=3 hat; eine obere Schranke d≤2 für *alle* U wird nicht beansprucht. Ergo k'(U)<k für sämtliche 1- und 2-dimensionalen rechten Schnitte. Das schließt diese konkreten kleinsten Quotientenschritte des Mischmodells ab, nicht größere U, Wechsel der Produktpalette oder allgemeine Algorithmen.

## 6. Aktiver reiner Spurteil in der Vier-Multiplikatoren-Brücke [H/Ü/N]

Nun zurück zu Runde XVI, nicht auf den Punktdirektheits-Gegenzeugen beschränkt. Sei D⊂D_N ein Raum echter Normaldefekte, die nur in **einer** Farbe c leben; also `d_{P,c}=A(d)+L_d P`, alle anderen Boxen null, weil es reine Punktrelationen sind. Vorausgesetzt sei injektiver Spurwert h_*:D→H (Dimension t_c). Nach NL3 ist h_{P,c}=h_* konstant. Sei ν_i(d) die reale Hebung aus NL1. Dann

    Σ_t ν_i(d)_t x_{t,c'} = Σ_P P_i d_{P,c'} =0

für jede Farbe c', weil die Fano-Summen der Monome von Grad1 und2 null sind. **Diese ganzen drei Hebungen liegen daher im wirklichen Q_B=ker der Ω-B-Faktorliste.** Dies stärkt NL1 in der reinen Farbunterklasse. Nach NL4 haben sie gemeinsam modulo Λ Rang3t_c: die Normalenmomentabbildung liefert e_i⊗h_*(d) und ist auf der direkten Summe injektiv. Setze `Q_c^*=Λ+Σ_i im ν_i|D`, Dimension b+3t_c.

Für die beiden Multiplikatoren a_c=v·P_c und a_c² betrachte eine Relation `a_c λ=a_c² μ` in Q_c^*. Modulo Λ sind λ,μ durch ihre Spurkoeffizienten γ_λ,γ_μ∈K³⊗T_c beschrieben. Aus der eigenen farbigen Gruppensumme (`a_c(P)` ist dort konstant) und Anwendung des Transporters folgt für alle P

    P·γ_λ = (v·P) (P·γ_μ).

Vergleich der sechs unabhängigen linearen und quadratischen Punktmonome zeigt, dass γ_μ=v⊗s und γ_λ=v^[2]⊗s für ein s∈T_c gelten: die drei gemischten Koeffizienten sind null, d.h. v_iγ_{μ,j}=v_jγ_{μ,i}; die Diagonalkoeffizienten liefern γ_λ. Der Prüfer kontrolliert im Skalarfall alle 512 γ_μ, genau acht Lösungen. Damit ist die Projektion des Relationskerns auf die Leiterkoeffizienten höchstens t_c-dimensional. Auf ihrem Nullkern sind beide λ,μ in Λ; der gleichfarbige Paarpreis aus M3 verliert höchstens σ₁. Folglich

    **rank(a_c Q_c^*+a_c² Q_c^*) ≥ 2b+5t_c−σ₁.**     (TK-M)

Nacht IV V4 (Ü) beschränkt den Rang aller vier Multiplikatorbilder von Q_B durch `m+σ₁` (die gemeinsame Multiplikation mit d_v^{-1} ändert den Rang nicht). Die beiden Bilder oben liegen darin, auch für c=2, denn dann sind a_c=a+bvar und a_c²=a²+bvar². Also

    **m+2σ₁ ≥ 2b+5t_c.**                            (Spur-V4)

Das ist eine wirkliche Kopplung des Spuranteils mit dem transponierten Rahmen, nach Anwendung des exakten Gruppenpreis- bzw. Leiterbausteins. Bei σ₂=0 zerfällt der gesamte mögliche Punktdefekt in reine Farbdefekte. Der aktive Teil D_N muss nicht automatisch unter dieser Zerlegung abgeschlossen sein; TK-M wird deshalb ausdrücklich nur auf wirkliche reine Farbunterräume mit injektiver Spur angewandt. Im 11k-Gleichheitsrest von XVI gilt e_N=t=ΔΩ und damit diese Reinheitszerlegung für D_N selbst, aber die neue Abschätzung ist dort noch nicht stark genug. Es wird nicht behauptet, dass alle aktiven Defekte reine Farbdefekte sind.

## 7. Genaue Hürde und nächster Angriff [V]

- Die Vier-Multiplikatoren-Route besitzt einen neuen, echten Gegenzeugen, und zwar gerade am früher vermeintlich günstigsten punktdirekten Achsenzweig. Eine unbedingte Behauptung `rank 4Λ=4b` ist damit nicht mehr zulässig. Der allgemeine Dreierpreis und der volle einfarbige/einrichtungige Viererpreis bleiben tragfähig (Klassen-Fehlerkosten genau angegeben).
- Der Mischachsengegenzeuge hat bei nur 24 Spielraumeinheiten zur Zielschranke einen überraschend dichten Produktspann. Seine direkten 1-/2-dimensionalen Rechtsquotienten bringen nichts. Ein größeres gemeinsames Reduktionsmodul oder eine ernsthafte Änderung des rechten/ausgabeseitigen Produktspanns wäre der konstruktive Weg. Eine umfassende Aufzählung aller rechten U ist bei m216 ausgeschlossen; als nächster Pilot bieten sich rank-3- und höherdimensionale Schnitte über ein strukturelles Zertifikat an, nicht reine Einzelvektor-Heuristik.
- Für die Untergrenze braucht man anstatt Vierfachunabhängigkeit einen **quantitativen Mischachsenpreis**. Ein gemeinsamer Spuranteil t≥1 muss für echte reine Defekte im zweiten B-Rahmen mindestens 5t_c Einheiten kosten, aber `m+2σ₁≥2b+5t_c` allein reicht bei weitem nicht für 16. Noch ungeklärt sind die gemeinsamen C-seitigen Klassenbilder der an unterschiedlichen Richtungen und Farben gleichzeitig aktiven Pencils, insbesondere solche mit vier Multiplikatoren. Endgültiges Ziel bleibt m≥16k bzw. eine tatsächliche bessere Konstruktion.

Quellen: Fable [binäres Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehner-Satz](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md); eigener Nachtbericht IV V4, Runde XV AX★, Runde XVI NL/TK+, die frühere Linksblock-Vervollständigung. Die vierfachen Gegenzeugen und die Dreier-/Sektorbescheinigungen sind neue eigene Rechnungen. Kein Lean-Lauf, keine fremde Gegenlese, kein Repo-Eingriff. Ende des Berichts.
