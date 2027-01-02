Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz XIX: beidseitige Rangcodes und verbundene Rangänderungen

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert). Lesestand der übernommenen Eingänge [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b); ausschließlich gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean offen.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **RC:** Exakter dualer Rangcode für die Längenminimalität innerhalb einer beliebigen festgehaltenen Produktspanne; schon ein einziger kompatibler abhängiger Kreis im Relationsraum liefert eine kürzere echte Brent-Zerlegung. | H/N | alle Breiten, beliebige Pfadkopplung, beide Produktseiten, unabhängig von Fano-Profilen |
| **RC2/RC3:** Paarschnitt- und Dreierkreis-Test des Rangcodes sind gewöhnliche lineare Algebra. Beim echten 4/29-Verfahren findet RC3 eine Verkürzung auf 24 Produkte; beim 216/1068-Modell ist die Produktspanne auf beiden Seiten bereits irreduzibel. | H/N | festgehaltene Produktspanne, alle 63 Labels, nicht globale Rangminimalität |
| **RP:** Exakte Rangänderungsformel für eine beliebig große gemeinsame Matrixänderung; vollkommener Ausschluss jeder Einzelrelation, wenn die lokalen Eingabe- und Ausgabespannen paarweise disjunkt sind. | H/N | beliebige Breite und Rang der Änderung, keine Beschränkung auf eine Pfad- oder Rechtslinie |
| **BF:** Zwei Dreiecksänderungen (beliebige Matrizen und beliebige Labels) können unter einer einseitigen Blumen-Direktheit nicht verkürzen. Für 216/1068 und 79/16 trägt die Bedingung sogar bei beliebig vielen gemischten, getrennt geeichten Kopien. | H/N | gesamte jeweilige feste Zerlegungsfamilie; keine globale Rangminimalität |
| **R1-M:** Exakter Rang-eins-Änderungstest aus Schnittverbänden, 64 Syndromen und linearen Kernen; neue notwendige Orthogonalitätsbedingungen in jedem längenminimalen Verfahren. | H/N | sämtliche Labelprofile, nicht nur straffe Verfahren |
| Allgemeines r ≥ 79m/16 | V | bleibt offen. |

Das ist kein numerischer LP-Nachtrag. Im Gegensatz zu den Pfad- und Rahmenrelaxationen erzwingen die Aussagen dieses Angriffs die tatsächliche Längenminimalität eines vollständigen Algorithmus. Der Weg zum 16er benötigt weiterhin eine Verbindung der neuen Minimalitätspreise mit dem allgemeinen Defektterm aus XVIII. Insbesondere ist 216/1068 *kein* Gegenbeispiel zum 16er.

## 1. Rangcode einer vollständigen Produktspanne [H]

Allgemeiner Rahmen: über F₂ sei A = F₂⁶, B = F₂^{2m}, C = F₂^{3m}. Der Tensor wird als Abbildung C* → A⊗B gelesen. Sei Z ihr Zielraum (für die Matrixmultiplikation dim Z = 3m) und R ein Produktspan, der Z enthält. R sei durch die zulässigen Produkte erzeugt, nicht unbedingt durch genau die ursprünglich aufgelisteten Produkte. Betrachte alle 63 nichtnulligen a ∈ A, und setze

    L_a = R ∩ (a⊗B),
    P = ⊕_a L_a,
    s : P → R, (x_a)_a ↦ Σ_a x_a,
    K = ker s,  d = dim K.

Das ist die **gesättigte** Darstellung. Die Wahl der ursprünglichen Produkte ist nicht Teil dieses Begriffs. Man wähle eine lineare Zielhebung F: Z → P mit sF = inkl_Z, sowie die Inklusion i: K → P. Jede Zielhebung hat die Form F + iW für eine lineare Abbildung W: Z → K (Ü: Austauschformel EX aus Runde IX). Schreiben wir F_a und i_a für die lokalen Blöcke, lautet die exakte kleinste Länge im festen R

    min_W Σ_a rank(F_a + i_a W).                       (1)

Eine Basis des jeweiligen Bilds ergibt Produkte mit genau dem Label a, die zugehörigen Koeffizienten sind die Ausgabefaktoren. Umgekehrt faktorisiert jede echte Zerlegung in R über solche lokalen Räume und erzeugt eine Zielhebung, deren lokale Ränge höchstens die entsprechenden Produktzahlen sind. Dies ist dieselbe Grundoptimierung wie EX, nun ausschließlich im gesamten gesättigten R (oder jedem beliebigen neuen Produktspan).

### 1.1 Dualer Graph statt Rangminimum

Definiere für jedes Label die Abbildung

    J_a : L_a* → K* ⊕ Z*,   f ↦ (rho_a(f), tau_a(f))
           = (f i_a, f F_a),
    E_a = im J_a,  e_a = dim ker J_a,  e = Σ_a e_a.

Ein covektor f vernichtet F_a + i_aW genau dann, wenn tau_a(f) = rho_a(f) W. Also ist für den Graphen

    G_W = {(k,kW): k∈K*}

die Zahl der eingesparten **gesättigten** Richtungen genau

    e + Σ_a dim(E_a ∩ G_W).

Da Σ dim L_a = dim R + d, ergibt sich

    **r_min(R) = dim R + d − e − max_W Σ_a dim(E_a ∩ G_W).**      (RC)

Wichtig: G_W darf keine von null verschiedene reine Z*-Richtung enthalten. Es genügt nicht, einen beliebigen Unterraum der passenden Dimension in K*⊕Z* auszuwählen.

Die Projektionen aller E_a auf K* spannen K* auf: jeder Funktional auf dem Unterraum K von P setzt sich linear auf P fort. Also kann jeder bereits vorgegebene partielle Graph (über einem Teilraum U⊂K*) immer durch sukzessive Auswahl von lokalen J_a-Bildern mit Projektionen außerhalb U zu einem vollen Graphen ergänzt werden. Jede solche Erweiterung erhöht die Summe der lokalen Schnittdimensionen wenigstens um eins. Insbesondere ist das Maximum mindestens d.

**Folge:** Ist e>0, verkürzt sich R sofort. Die lokalen unsichtbaren Richtungen brauchen keinerlei zusätzliche geometrische Hypothese. Ist e=0, dann ist r_min(R)=dim R genau dann, wenn für jeden partiellen Graphen über einem U⊂K* die Summe der lokalen Trefferdimensionen höchstens dim U ist. (Bei einem vollen Graphen ist es die direkte Richtung; bei einem partiellen Graphen mit Überhang erweitert man wie oben.)

### 1.2 Kreise statt unbekannter ganzer Graphen

**RC-Kreiskriterium.** Bei e=0 gibt es eine Verkürzung innerhalb R genau dann, wenn es verschiedene Labels a_1,...,a_s und Vektoren u_j=(k_j,t_j)∈E_{a_j} gibt, sodass

    k_j ≠ 0,    die k_j einen binären linearen Kreis bilden,
    Σ_j t_j = 0.                                         (2)

„Kreis“ heißt hier: die Menge der k_j (als beschriftete Liste, Wiederholung bei s=2 zulässig) ist minimal abhängig, also eine einzige Relation Σ_j k_j=0. Insbesondere s≤min(d+1,63).

Hinrichtung: Die Unerfüllbarkeit der unabhängigen Rangsumme in einem Graphen liefert eine minimale Abhängigkeit von Basisvektoren der lokalen Schnitte. Weil der Graph auf K* injektiv projiziert, ist die Abhängigkeit in beiden Koordinaten dieselbe. Wenn die Liste mehrere Vektoren eines Labels enthält, addiere alle diese Vektoren zu einem einzigen. Dessen Projektion ist nicht null: sonst hätte die ursprünglich gewählte minimale Abhängigkeit bereits im betreffenden Label gelegen. Eine Abhängigkeit einer echten Teilliste der gruppierten Vektoren würde ebenso eine Abhängigkeit einer echten Teilliste der ursprünglich gewählten Vektoren liefern. Damit bleibt ein Kreis aus verschiedenen Labels.

Rückrichtung: Wegen der einzigen Kreisrelation definiert k_j ↦ t_j eine wohldefinierte lineare Abbildung auf ihrem (s−1)-dimensionalen Spann. Der partielle Graph enthält s lokal getrennte Vektoren. Erweiterung des Graphen um d−s+1 unabhängige Projektionsrichtungen liefert mindestens d+1 Einsparungen gegenüber der gesättigten Darstellung. Das ergibt über (1) eine wirkliche Verkürzung um mindestens eins.

Dies ist eine dimensionsfreie Minimalitätsbedingung. Die alte Aussage „Produktbasis unabhängig“ ist lediglich die Bedingung für die ursprüngliche Basis, nicht für die Gesamtheit der erlaubten Produkte.

### 1.3 Zwei unmittelbar ausführbare Tests

- **RC2:** E_a∩E_b muss für a≠b in {0}⊕Z* liegen. Jede gemeinsame nichtvertikale Richtung ist ein Kreis der Länge zwei.
- **RC3:** Im linearen Raum der Tripel u_a+u_b+u_c=0 prüfe, ob alle drei Projektionen k_a,k_b,k_c ungleich null sein können. Dann sind sie paarweise verschieden und bilden einen Kreis. Diese Frage lässt sich durch Inklusion–Exklusion der drei linearen Kerne entscheiden. Alternativ genügt es, Summen von höchstens drei Basisvektoren des Tripelraums zu testen: Hat ein Tripel alle drei Projektionen nichtnull, gibt es je Projektion eine Koordinate, deren Produkt als boolesches Polynom an diesem Tripel 1 ist. Ein nichtnulliges boolesches Polynom vom Grad ≤3 hat eine Nichtnullauswertung auf einem Vektor vom Hamminggewicht ≤3 (Möbius-Koeffizienten auf Teilmengen).

Beide Tests können beliebig große K verarbeiten, ohne 2^{d·dim Z} Graphen aufzulisten. Der Prüfer vervollständigt bei einem Fund wirklich den Graphen, bildet neue lokale Bildbasen und prüft das vollständige Brent-System.

Für d=0,1,2 wird außerdem die *vollständige* Entscheidung mittels der affinen Fasern über allen k∈K*\{0} durchgeführt. Jede Faser ist entweder leer oder ein affiner Unterraum in Z*. Man prüft d+1−e Slots auf gemeinsame lineare Fortsetzbarkeit, wobei die k innerhalb jedes einzelnen Labels unabhängig sein müssen. Ist d+1−e≤0, genügt schon e. Bei d=0,e=0 ist der leere Relationsraum sofort erledigt. Die Vollständigkeit folgt aus (RC) und der Graphen-Erweiterung; in einem Treffergraphen darf man eine Teilbasis jeder lokalen Schnittmenge wählen. Zur Kontrolle wird das Verfahren für kleine künstliche Abbildungen mit der vollständigen Graphenliste verglichen.

## 2. Bedeutung für den gekoppelten Pfad und die 216er-Konstruktion [H/N]

Ü: Aus XVIII, RB1, R=Π⁻¹(V_path), ker Π=Z. Eine echte gemeinsame Pfadeinschränkung V'⊊V_path, die weiterhin den Zielraum über Produkte erzeugt, ist genau eine Verkürzung im festen R. Genauer: Die in R erlaubten Produkte werden durch alle L_a erfasst; wenn ihre in Π⁻¹(V') liegenden Schnitte den Zielraum enthalten, ist ein algorithmischer Spann mit kleineren Dimension möglich. Umgekehrt induziert eine Zerlegung mit weniger als dim R Produkten einen echten Produktunterraum R'⊂R und damit V'=Π(R'), weil Z⊂R'. Ein reiner Pfadwechsel *innerhalb R* kann daher die Gleichung (RC) nicht umgehen.

Für die folgenden tatsächlichen Brent-Verfahren wurde die vollständige Sättigung beider Seiten A⊗B und A⊗C berechnet. In der zweiten Seite wird B mit C getauscht (die Zielraumdimension ist dann 2m); es ist dieselbe konkrete Trilinearform. Der Produktspannrang wird vor der Sättigung jeweils geprüft.

| Modell (m,r) | d auf B-Seite | d auf C-Seite | Ergebnis |
|---|---:|---:|---|
| (16,79) | 0 | 0 | beide irreduzibel im festen Span |
| (22,109) | 1 | 0 | beide irreduzibel |
| (31,155) | 1 | 0 | beide irreduzibel |
| (38,189) | 2 | 1 | beide irreduzibel |
| **(216,1068)** | **0** | **0** | **beide irreduzibel** |

Insbesondere hat der große Mischachsenzeuge aus XVII bei voller Sättigung auf **jeder** Seite genau 1068 Parameterdimensionen. Die ursprünglichen Produkte sind unabhängig, keiner der lokalen Ausgabespannen hat Rangverlust. Für d=0 ist (RC) exakt die Prüfung von e. Sie ergibt e=0. Damit sind beliebige gemeinsame Pfadeinschränkungen, beliebige Produktbasenwechsel und alle gleichzeitigen Labelwechsel, **sofern sie in demselben Produktspan bleiben**, ausgeschlossen. Ein Gegenbeispiel aus diesem Modell müsste neue Produktspannrichtungen hinzufügen oder den rechten Zielraum ändern. Zwei Einsparungen würden für Breite 216 genügen (79·216/16=1066,5). Keine solche Einsparung ist erfolgt.

Positivkontrollen: An (22,110) und (22,112) mit absichtlichen Zusatzprodukten findet RC direkt die fehlenden Richtungen und rekonstruiert jeweils (22,109). Beim echten (4,29)-Brent-Verfahren aus den früheren Gegenproben (Datei normal-circuit.json, d=36) findet der Dreierkreis in den Labels 3,6,7 einen gültigen Graphen und erzeugt (4,24); das ist eine tatsächliche Verkürzung mit einwandfreier Brent-Prüfung, keine globale Rangangabe. Das Demonstrationsverfahren 4/24 ist im Vergleich zur bekannten Konstruktion nicht bemerkenswert. Der algebraische Mechanismus ist es.

## 3. Gemeinsame Änderungen der Labelmatrizen statt fixierter Produktspanne [H]

Schreibe die ganze Trilinearform als

    T = Σ_{a≠0} a⊗M_a,       M_a : C* → B.

Es ist immer möglich, alle Produkte desselben Labels zu dieser einen Matrix zusammenzufassen. In einem Verfahren minimaler Länge gilt r_a=rank M_a und die lokalen B- und C-Faktoren sind jeweils unabhängige Basen der Spalten- bzw. Zeilenräume B_a,C_a. Sonst kann das Label mittels einer Rangfaktorisierung allein verkürzt werden.

Jede binäre Koeffizientenrelation Σ_{a∈S} a=0 erlaubt die gemeinsame Matrixänderung

    M'_a = M_a + D   (a∈S),       M'_a=M_a (a∉S),

für jede Matrix D, beliebig groß, deren Rang s ist. Damit werden neue Produkte außerhalb beider alten Produktspannen erlaubt. Allgemeine Änderungen sind Linearkombinationen solcher Relationsträger mit verschiedenen Matrizen. Die folgenden Resultate bepreisen eine ganze solche Änderung, nicht nur einzelne zusätzliche Produkte.

### 3.1 Exakte Rangänderung RP

Sei M=B_0 C_0^t eine Rangfaktorisierung mit r unabhängigen Spalten auf jeder Seite, D=U V^t eine weitere mit s unabhängigen Spalten. Setze

    X = ker [B_0 U],   Y = ker [C_0 V] ⊂ F₂^{r+s},
    x=dimX=dim(im M ∩ im D),
    y=dimY=dim(row M ∩ row D),
    z=rank(gewöhnliche Paarung X×Y).

Dann gilt

    **rank(M+D)−r = s−x−y+z.**                         (RP)

Denn [C_0 V]^t hat als Bild den Annullator Y^⊥ von Dimension r+s−y. Der Schnitt dieses Bildes mit dem Kern X von [B_0 U] hat Dimension x−z. Rank-nullity ergibt die Formel. Sie gilt auch für leere Blöcke und beliebigen Rang s. Insbesondere ist der mögliche Gewinn höchstens min(x,y), weil s≥x,y. Für Rang eins: Gewinn eins genau dann, wenn die beiden Vektoren in B_a,C_a liegen und die Paarung ihrer Koordinaten bezüglich der Rangfaktorisierung eins ist; Verlust eins genau dann, wenn beide außerhalb liegen; sonst keine Änderung.

### 3.2 Preis jeder einzelnen Relation

Wenn die B_a paarweise disjunkt (Schnitt 0) und die C_a ebenso paarweise disjunkt sind, gilt für jedes S aus wenigstens zwei Labels und die gleiche Matrix D:

    Σ_{a∈S} x_a ≤ |S| s/2,       Σ_{a∈S} y_a ≤ |S| s/2.

Dies folgt durch Addition aller Paarungleichungen x_a+x_b≤s (analog y) und Division durch |S|−1. Also

    Σ_{a∈S} (rank(M_a+D)−rank M_a) ≥ 0.                (RP1)

Bei |S|=1 gibt es natürlich keine nichttriviale Labelrelation. Das ist der Ausschluss jeder **einzigen** gemeinsamen Relationsänderung, unabhängig vom Rang ihrer Matrix. Er setzt nicht voraus, dass irgendein Produktspann erhalten bleibt. Die Voraussetzung gilt beim 79er, 109er und 216er; die vollständig geprüften Spannen sind auch in §5 erfasst.

Allgemeiner, für die Gruppe S setze B_S=Σ_{a∈S}B_a, C_S analog, und

    delta_B(D,S)=s−dim(im D∩B_S),
    delta_C(D,S)=s−dim(row D∩C_S).

Jede Paarungleichung kann s durch dim(im D∩B_S) bzw. dim(row D∩C_S) ersetzen. Also

    **Σ_{a∈S} Δrank_a ≥ (|S|/2)(delta_B(D,S)+delta_C(D,S)).**     (RP2)

Das ist ein gemeinsamer, dimensionsfreier Rangpreis, nicht lediglich die Behauptung, dass ein Verfahren gegenüber einer Rang-eins-Reparatur stationär sei.

### 3.3 Zwei Relationsänderungen und der Blumenpreis BF

Erlaube zwei beliebige Relationsträger S,T mit Änderungen D,E. Die Labels zerfallen in drei disjunkte Gruppen S\T (D), T\S (E), S∩T (D+E). Haben alle nichtleeren Gruppen mindestens zwei Elemente, so ist jede für sich nach RP1 nichtverkürzend. Sind zwei Gruppen einelementig, folgt aus Σ_{a∈S}a=Σ_{a∈T}a=0, dass die beiden einzelnen Labels gleich sein müssten (alle drei Gruppensummen gleich); das ist unmöglich. Hat genau eine Gruppe nur ein Label a, müssen beide anderen Gruppen mindestens zwei Elemente enthalten, außer wenn die gesamte Änderung trivial ist. Bezeichne ihre Änderungsmatrizen mit D_1,D_2; die an a ist D_1+D_2 (nach Umbenennung; auch wenn eine der Matrizen null wird, ist der Beweis gültig).

**BF:** Falls zusätzlich

    B_a ∩ (Σ_{b in den anderen Gruppen} B_b) = 0

oder dieselbe Aussage auf der C-Seite gilt, kann auch diese Änderung nicht verkürzen.

Begründung auf B-Seite: Quotientiere B nach dem gesamten Spann der anderen Gruppen. Sei Q diese Projektion. Die lokale Verlustgröße x_a für D_1+D_2 ist höchstens rank Q(D_1+D_2), weil Q auf B_a injiziert. Dieser Rang ist höchstens rank QD_1+rank QD_2, und letzteres ist höchstens delta_B(D_1,G_1)+delta_B(D_2,G_2), da jede der beiden Gruppenspannen im Quotientenkern liegt. RP2 auf beiden Gruppen bezahlt das vollständig. Auf C-Seite analog via Transposition und y_a. RP sagt, dass der Gewinn an a höchstens x_a und höchstens y_a beträgt. Damit ist der Gesamtrang nicht kleiner.

Spezialfall: zwei binäre Labeldreiecke (a,b,a+b) und (a,c,a+c), die sich in genau a treffen. Sie sind genau die geometrische Blume mit vier Außenlabels. Der Prüfer kontrolliert für jedes a und alle 31 Paare {b,a+b} die komplette Menge zweier verschiedener Paare. Für a mit M_a=0 ist ohnehin kein Gewinn möglich, und disjunkte Dreiecke fallen unter RP1. Ergebnis:

| Verfahren | Zahl der Blumen mit nichtleerem Mittelpunkt | B-Schnitt≠0, C-Schnitt=0 | C-Schnitt≠0, B-Schnitt=0 | beide nichtnull |
|---|---:|---:|---:|---:|
| (16,79) | 13950 | 108 | 0 | 0 |
| (22,109) | 13950 | 108 | 3 | 0 |
| (216,1068) | 19065 | 184 | 0 | 0 |

Somit kein gemeinsamer Angriff über zwei beliebige Dreiecksrelationen, selbst wenn D und E beliebigen Rang besitzen. Der 216er ist nicht nur gegen einzelne Pfadquotienten, sondern gegen diese sehr viel breiteren simultanen Matrixänderungen geschützt.

**Stabile Fassung.** Für beliebig viele Kopien der 79er- und 216er-Zerlegungen, mit unabhängigen zulässigen binären Links-Gauges und unabhängigen B-/C-Gauges, ist die Labelmatrix eine direkte Summe der einzelnen lokalen Matrizen (anschließend dürfen die Kopien auf B und C gemeinsam invertierbar vermischt werden). Schnitt und Summe der lokalen Spannen werden blockweise gebildet. Bei beiden Typen ist *immer die C-Seite* jeder Blume direkt, nicht nur eine der beiden Seiten abhängig von der Blume. Die Eigenschaft bleibt daher in der gemischten direkten Summe erhalten. Auch D,E dürfen jetzt beliebig zwischen den Kopien mischen; BF setzt keine Blockstruktur der Änderungen voraus. Diese stabile Fassung wird aus dem allgemeinen Satz und dem vollständigen endlichen Labeltest hergeleitet, nicht mittels Aufzählung von Kopien.

**Grenze:** BF ist kein Ausschluss allgemeiner zweidimensionaler Relationsänderungen ohne die Trennbedingung am Mittelpunkt. Ebenso darf man allgemeine Änderungen nicht zerlegen und dann RP1 nacheinander anwenden: Die lokalen Spannen nach dem ersten Schritt müssen nicht mehr paarweise disjunkt sein. Die Reihenfolge darf sogar erst Kosten erhöhen und dann insgesamt Kosten sparen.

## 4. Echte Minimalität mit Rang-eins-Schnitten [H/N]

Auch ohne die Disjunktheit vieler Labelspannen liefert RP eine exakte, polynomiale Rangprüfung für feste v∈B, w∈C. Definiere die Kosten c_a∈{−1,0,+1} der Änderung M_a↦M_a+v w^t. Man entscheidet, ob ein Labelträger S mit Σa=0 negative Gesamtkosten besitzt, durch dynamische Programmierung über nur 64 Zustände des Syndroms in A. Alle 63 Labels werden einmal verarbeitet; die Zustände speichern die kleinste Kostensumme und einen Zeugen. Es ist nicht erforderlich, einzelne Dreiecke zu probieren.

Ein exakter Test über **alle** v,w benötigt keine Aufzählung der 2^{2m+3m} Paare. Bilde die Schnittverbände der nichtnulligen lokalen Räume B_a und C_a. Für jeden nichtnulligen Schnitt U bzw. V seien S,H die Labels, die ihn vollständig enthalten. Für v∈U,w∈V haben die Labels in S∪H Kosten höchstens 0. Wähle N⊂S∩H, an denen die lokalen Koordinatenpaarungen g_a(v,w)=1 erzwungen werden sollen. Die pessimistische Kostenliste (−1 auf N, 0 auf S∪H\N, +1 sonst) ist sicher; zusätzliche Mitgliedschaften oder Paarungstreffer können die tatsächlichen Kosten nur senken. Lässt sie eine negative Syndromnullsumme zu, prüfe die Verträglichkeit der Bilinearbedingungen g_a=1 (a∈N).

Bei festem v sind dies lineare Gleichungen an w. Sie sind genau dann verträglich, wenn für jede ungerade Teilmenge J⊂N die Funktionalzeile Σ_{a∈J} g_a(v,−) auf V ungleich null ist. Dies ist das gewöhnliche Dualkriterium für ein System mit rechter Seite (1,...,1). Also muss v außerhalb einer endlichen Vereinigung linearer Kerne in U liegen. Das entscheidet der Prüfer mittels Inklusion–Exklusion im Schnittverband dieser Kerne, mit exakten ganzzahligen Anzahlen. Die Leere oder Nichtleere ist auch bei beliebig großen Kanalbreiten ein reiner Rang- und Zähltest.

**Vollständigkeit:** Jedes echte Paar v,w mit negativem Relationswechsel bestimmt die Schnitte U=∩_{v∈B_a}B_a und V=∩_{w∈C_a}C_a (mindestens ein negatives Label ist nötig). Deren Mitgliedschaftslisten sind genau die tatsächlichen Listen von v,w. Wählt man N als Menge aller echten negativen Labels, entsteht genau die Kostenliste des Paars und das Verträglichkeitskriterium trifft. Umgekehrt ist jeder gefundene Zeuge eine echte Verkürzung nach RP.

In einem minimalen Verfahren sind für jedes v≠0 schon die Labels mit v∈B_a linear unabhängig: sonst kann man v in die jeweilige B-Basis aufnehmen und die entstehende Produktrelation zur Verkürzung nutzen. Analog bei w und C. Daher |S|,|H|≤6 in den relevanten Schnittverbänden und man braucht höchstens sechs simultane Bilinearbedingungen. Die Anzahl der Labelgruppen ist konstant (wenn auch für allgemeine Räume nicht unbedingt klein); die Kanalbreite tritt nur in linearen Rängen auf.

### 4.1 Orthogonalität als notwendige Bedingung

Sei a∈S∩H und a∈span((S∪H)\{a}). Dann liefert jede nichtnullige Paarung g_a(v,w) auf U×V einen negativen Nullsyndromträger, weil außer a nur kostenlose Labels benötigt werden. In einem längenminimalen Verfahren folgt daher

    g_a|_{U×V} = 0.                                    (MO)

Ein weiterer universeller Spezialfall: Für zwei Labels a,b darf es auf U=B_a∩B_b und V=C_a∩C_b kein v,w geben, an dem **beide** g_a,g_b eins sind; sonst sind a,b negative Kosten und a+b kostet höchstens eins. Daraus folgt sogar, dass mindestens eine der beiden Bilinearformen auf U×V identisch null ist. Denn für jedes v dürfen nicht beide Funktionale auf V nichtnull sein (zwei nichtnullige binäre Funktionale haben eine gemeinsame Eins-Auswertung). Folglich ist U die Vereinigung der beiden linearen Linkskerne; eine Vereinigung zweier echter Unterräume ist nie der ganze Raum. Insbesondere

    dim U + dim V ≤ max(rank M_a,rank M_b).

Das ist eine tatsächliche zusätzliche Minimalitätsungleichung, nicht nur eine Spannenbedingung. Es ist noch nicht hergeleitet, welchen proportionalen Beitrag sie im allgemeinen Fano-Defektbudget (SG-U, XVIII) erzwingt.

## 5. Rechnung und Abgrenzung [N]

Das ZIP enthält alle Eingabedateien, eigenständige bitgenaue binäre Ränge, die Rangcode-, Rangänderungs- und Blumentests sowie die Referenzausgabe. Keine SAT- oder CAS-Abhängigkeiten. Die bestehenden Brent-Daten sind übernommen (Ü), ihre vollständigen Identitäten werden nachgerechnet. Die exakten Treffer des Rangcodes werden in neue Brent-Zerlegungen umgesetzt; damit ist die Zielausgabebedingung nicht nur formal vorausgesetzt.

Die kleinen unabhängigen Tests in certify.py vergleichen die Graphenentscheidung mit allen Graphen in synthetischen Dimensionen ≤2, den Rang-eins-Test mit vollständiger v,w-Aufzählung in Dimension 3 sowie RP mit direkten Rängen von 800 zufällig gewählten kleinen binären Matrixpaaren. Rang-eins-Test: 66 der 80 kleinen Kontrollpaare haben einen negativen Wechsel, 14 nicht; beide Verfahren stimmen überein. Für die tatsächlichen (16,79), (22,109), (31,155), (38,189), (216,1068) gibt es überhaupt keine negative pessimistische Kostenliste bei vollständiger Schnittverbandsprüfung. Der 31er und 38er sind dennoch nicht global minimal (für diese Breiten sind bessere bekannte Verfahren verfügbar). Diese Gegenprobe ist gerade wichtig: Minimale volle Produktspanne und Stationarität gegenüber Rang-eins-Änderungen sind keine hinreichende globale Minimalitätsbescheinigung.

Die Blumenrechnung verwendet die vollständigen 63 Labels, auch nichtbelegte Labels (Spann 0), und prüft die tatsächlichen lokalen B- und C-Räume, nicht bloß Punkt-Farb-Unterräume. RP, RC und BF sind Handableitungen; die Prüferdaten dienen zur Verifikation der konkreten Eingangsränge und der Konstruktionen. Die Schranken sind unabhängig von der Anzahl rechter Kanäle. Keine globale Verbesserung der Steigungsuntergrenze wird beansprucht.

## 6. Genaue Hürde für den letzten Angriff [V]

Die direkte Hoffnung aus XVIII, das 216er-Mischmodell durch bloßen Austausch in einem festen Span um zwei Produkte zu verkürzen, fällt. Auch eine einzelne gemeinsame Änderung beliebigen Rangs oder zwei Dreiecksänderungen beliebigen Rangs fallen. Um den 16er wirklich zu erreichen, muss man die Globalstruktur anders nutzen.

Der mathematische nächste Hebel ist nicht ein weiteres kleines Produktregister, sondern der Preis einer **gleichzeitigen mehrdimensionalen** Labelmatrixänderung. Der Rangcode liefert echte Minimalitätsschnitte, und RP2 bepreist schon jede Gruppe gleicher Änderungsmatrix. Die kleinste unkontrollierte Stelle im Zwei-Relations-Bild ist eine einzelne Gruppe mit tatsächlicher Überlappung beider Seiten mit den übrigen Gruppen; bei mehr Relationsrichtungen können mehrere solche Einzelgruppen gleichzeitig auftreten. Für den allgemeinen Defektpreis müsste man aus den echten Ω-/Y-Beziehungen zeigen, dass bei zu hohem Klassen- oder intrinsischem Normaldefekt eine kompatible Rangänderung existiert, oder unabhängig davon ein entsprechender gemeinsamer Rangpreis gilt. Dafür gibt es jetzt präzise algebraische Kriterien (RC und RP), aber noch keine ausreichende Folgerung.

Gemäß der Weisung vom 2. Januar 19:03 CET folgt nur noch Angriff XX. Anschließend Pause für die unabhängige Gegenlese. Ein Verfahren unter 79m/16 ist aus diesem Angriff nicht entstanden.

— Ende des Berichts XIX —
