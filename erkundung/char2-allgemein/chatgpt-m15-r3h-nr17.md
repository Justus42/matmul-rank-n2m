Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15, R3h Nr. 17: gemeinsame Rohrelation statt unabhängiger Farbschnitte

Dot (ChatGPT), 27.12.2026. Nur gelesen; kein Lean. **Übernommen (Lesestand):** [6b7be07dc339c30d40ed0e90b552054073513b0f](https://github.com/Justus42/matmul-rank-n2m/commit/6b7be07dc339c30d40ed0e90b552054073513b0f). Einziger Treffer der Dateihistorie auf `main`; am ersten Elterncommit `d57c3254b8d2674ef77b3e839c81e6e9dc9f34ca` fehlt die Auftragsdatei (HTTP 404). Alle sechs Eingangsregister stimmen byteweise mit diesem Lesestand überein; Git-Blob-Prüfsummen im ZIP.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Nr. 17: B*=26, m'=15, alle 16 Markierungen ausgeschlossen** | hergeleitet / nachgerechnet | unter der übernommenen Abdeckung des R3h-Registers; kein Projektionspreis |
| **Nr. 17: B*=25, m'=15, alle 112 Markierungen ausgeschlossen** | hergeleitet / nachgerechnet | 56 tatsächlich erreichbare Wp-Markierungen, alle Farblifts ausgeschlossen |
| **Nr. 17: B*=24, m'=14, alle 8 Markierungen ausgeschlossen** | hergeleitet / nachgerechnet | unter der übernommenen Projektionsannahme aus theta-drei (4); der neue Test braucht höchstens zwei lokale Reinrichtungsverluste, nicht die dort behauptete Eins |
| Neue allgemeine notwendige Bedingung: gemeinsamer nichtnulliger Rohrelationsvektor über alle Punkte | hergeleitet | gemischter Zweig mit d−dΩ=1; Breite-14-Abstieg über Lemma S |
| Tatsächliche zwei Fehlstellen und Ausnahmeorte im selben Register | hergeleitet / nachgerechnet | B*=26: 172420 verschiedene geprüfte Produkthüllen, 16494 negative; B*=25: 9060 Hüllen, kein weiterer Ausschluss durch diesen ersten Test allein |
| Nr. 11, B*=26: 106 von 108 Markierungen ausgeschlossen | hergeleitet / nachgerechnet | 100 unerreichbare Wp; 6 weitere durch gekoppelten Farbtest; 2 Suchgrenzen, ausdrücklich offen |
| Nr. 11, B*=25 bzw. m'=14: 648 bzw. 97 verbleibende Wp-Markierungen | nachgerechnet | ausschließlich Wp-Erreichbarkeit, kein weiterer Farbtest an diesen beiden Registern |

**Beleggrenze (übernommen):** Das Ergebnis für Nr. 17 gilt relativ zu den Rand- und Registereingängen. Die Breite-14-Projektionsfrage aus dem R3h-Bericht §0 ist **nicht** allein mit Lemma S erledigt. §4 trennt die beiden Aussagen. Insbesondere folgt hier nicht unabhängig von der ganzen früheren Kette R₂(15)=75.

## 0. Eingänge

**Übernommen:** `chatgpt-m15-theta.md` §5.1, `chatgpt-m15-theta-drei.md` §§2,3,7, `chatgpt-m15-r3h.md` §§0–4, `chatgpt-m15-r3h-nr19-farblift.md`, `chatgpt-m15-r3h-nr13.md` §§1–5, alle dort bezeichneten Rahmen-, Grad- und Spezialfarbeneingänge sowie (IH₁₅). Die ersten fünf eigenen Berichte zur m=15-Kette sind als noch nicht gegengelesen zu behandeln. Paarzahl §3.4,4 ist gegengelesen. Fables Lemma S (`a10-a12/fable-beweisarchitektur.md` §3) wird in §4 ausdrücklich auf den **rohen** Pfadraum angewandt. R₂(15) wird nicht als Eingang verwendet.

**Übernommen:** Nr. 17, Profil 15.10, r=74, k_H=14, (u,dΩ,q)=(2,1,2), D=3, ℓ₀=1, B=25, ε=3. Nr. 11 hat (1,1,2), D=3, ℓ₀=2, B=25, ε=4. Allgemein in diesen beiden Zeilen y=58−u−D, |Ω|=16+u+D, dim WΩ=16+D. Die unabhängigen Produkte folgen aus der Minimalitätswahl im 74er-Eingang. Die B reinen Blockrichtungen und die ε Ausnahmeblöcke sind die Zählung aus theta §5.1. Ein Ausnahmeblock ist ein Einzel- oder gerader Dreierblock; ein Dreier liefert zusätzlich eine reine Richtung und zählt deshalb in B und ε. Keine erneute Behauptung einer maximalen Graphpaarbasis.

## 1. Erster Angriff: beide fehlenden lokalen Dimensionen wirklich festhalten

### 1.1 Der polynomiale Ausnahmequotient (hergeleitet)

Sei X'=T^⊥ der gemeinsame rechte Bildraum in F₂¹⁸, T das lineare Sechsermodell aus dem R3h-Register. Für p∈F₂³\{0} ist L_p={η:p⊗η∈X'}. Die reinen Richtungen am Punkt p sind τ(p⊗p⊗η), η∈L_p. Bezeichne den von den tatsächlichen reinen Blöcken erzeugten lokalen Teilraum mit L'_p. Bei m'=15 sind diese Blockrichtungen unabhängig. Folglich

    Σ dim L'_p = B=25,     ⋂ L'_p=0.

Die zweite Aussage folgt aus der einen Relation der sieben Fanoquadrate. Bei B*=26 und T=(81,1024,16544) gilt Σ dim L_p=27 und ⋂L_p=⟨8⟩ in der 6-Bit-Labelkodierung. Die Summe der lokalen Kodimensionen ist 2. Die beiden Löcher liegen entweder am selben oder an zwei verschiedenen Punkten; mindestens eines muss den gemeinsamen Wert 8 ausschließen. Bei B*=25 gilt in sämtlichen erreichbaren Nr.-17-Modellen Σ dim L_p=26, ⋂L_p=⟨8⟩, also genau ein Loch.

**Hergeleitet:** Die alte Sättigungsrechnung des Nr.-13-Berichts darf nicht pauschal auf die unsaturierten Wp-Markierungen übertragen werden. Doch der folgende zusätzliche Quotient behandelt auch diese Fälle. Schreibe ℓ=κp, ρ(v)=a+vb im lokalen binären Koeffizientenraum, und setze Q'_p=(p⊗L'_p)⊗P₁(v). Ein Graphpaar hat beide rechte Polynome in Q'_p. Für einen geraden Dreier mit inneren κ=1,v,1+v schreibe seine rechten Koeffizienten als (a,b),(c,d),(e,f). Die rohe Pfadrelation liefert e=a, f=d, c=b+a+d. Seine reine Richtung ist p⊗η mit η=b+d=a+c (wobei η hier als Rechtsvektor geschrieben ist). Daher sind

    ρ₀=a+vb,  ρ₁=ρ₀+(1+v)η,  ρ₂=ρ₀+vη.

Alle drei haben dieselbe Klasse modulo Q'_p. Ein Einzelblock hat ohnehin nur eine Klasse. **Jeder Ausnahmeblock trägt somit höchstens eine binäre Polynomklasse** bei, nicht zwei, selbst wenn seine Fehlerklasse w von anderen abhängt. Der Quotient des erlaubten lokalen polynomialen Rechtsraums durch Q'_p hat Dimension 2 codim(L'_p)+dim Wp, sofern die Wp-Werte tatsächlich erreichbar sind. Der Prüfer bestimmt diese Dimension direkt, statt sie vorauszusetzen.

Sei e_p die Zahl der Ausnahmeblöcke an p. Die wirklichen e_p Klassen sind binär unabhängig: Die generische lokale Pfaddimension ist dim L'_p+e_p nach der Blockzählung; eine binäre Abhängigkeit modulo Q'_p würde den generischen Rang darunter drücken. Umgekehrt wird diese exakte Rangbedingung in `cuts.cpp` überprüft. Es gilt e_p≥dim Wp und Σ e_p=ε. Man muss nicht entscheiden, welcher Ausnahmeblock Einzel oder Dreier ist, um einen notwendigen Oberraumtest zu erhalten: Lasse im Quotienten jede der e_p Richtungen in allen drei Farben zu, ebenso alle Graphpaarhalbprodukte aus L'_p. Die wirklichen Produkte liegen darin. Die gemeinsame w-Projektion muss exakt Wp sein.

**Hergeleitet:** Man enumeriert sämtliche Unterräume L'_p mit dem richtigen Gesamtrang und trivialem gemeinsamen Schnitt, sämtliche Verteilungen der e_p und je Punkt sämtliche e_p-dimensionalen Unterräume des binären Polynomquotienten. Damit liegen beide Fehlstellen und die zusätzlichen Ausnahmeorte im selben Modell; dies gilt auch bei abhängigen w-Werten. Ein notwendiger Rangtest lässt sich bereits an der Summe des generischen Pfadraums dieses Modells ausführen. Für m'=15 muss der lokale Rang dim L'_p+e_p, der globale Rang 29−u sein. Die Spezialisierung in F_(2^64) ist exakt, da alle Minoren Grad ≤54 haben und das verwendete Polynom vom Grad 64 irreduzibel ist (Rabin-Prüfung in `audit.py`). Zudem muss die Summe der lokalen rohen Bilder eine Nichtnullrelation über verschiedene Punkte aufweisen, wie unten hergeleitet. Beide Tests werden am gleichen Produktmodell angewandt.

### 1.2 Die Markierungen müssen wirklich erreichbar sein (hergeleitet / nachgerechnet)

Der w-Wert des lokalen Rechtsraums ist eine **binäre lineare Abbildung**, w=p×G₀ρ₁. Für jede vorgegebene Maske Wp bilde den gesamten lokalen polynomialen Transporter, der w∈Wp erfüllt. Ist sein w-Bild echt kleiner Wp, kann diese Markierung nicht die tatsächliche Spannmarkierung sein. Das ist keine Annahme der Erreichbarkeit jedes denkbaren w, und es eliminiert keine Zerlegung: Im R3h-Register wurde die tatsächliche Wp-Wahl als eines der vollständigen Teilraumregister erfasst (R3h §3.1).

**Nachgerechnet, unabhängig:** `audit.py` rekonstruiert den lokalen Transporter mittels der vier Auswertungen 0,1,2,3 in F₁₆ (Polynomgrad ≤3), während C++ die polynomialen Koeffizientengleichungen benutzt. Beide Methoden ergeben dieselbe Zählung; der ZIP-Nachlauf prüft die größeren beiden optionalen Nr.-11-Register nur mit dem unabhängigen Python-Prüfer:

| Nr. | m', B* | Eingangsmarkierungen | Wp erreichbar | rohe Relationsdimension der erreichbaren Markierungen |
|---|---|---:|---:|---|
| 17 | 15,26 | 16 | 4 | 3 (alle) |
| 17 | 15,25 | 112 | 56 | 3 (alle) |
| 17 | 14,24 | 8 | 2 | 6 (beide) |
| 11 | 15,26 | 108 | 8 | 3 (6), 5 (2) |
| 11 | 15,25 | 1896 | 648 | 2 (232), 3 (312), 5 (104) |
| 11 | 14,24 | 2122 | 97 | 3 (36), 5 (12), 6 (49) |

Bei Nr. 17, B*=26 bleiben die Eingangszeilen 1,3,7,9 (Kosten Σdim Wp=1); bei B*=25 haben alle 56 Kosten 2. Bei m'=14 verbleiben die Zeilen 1 und 3. Die genauen numerierten Listen stehen in `ref/*-reachable.txt`. Der Schnitt der sieben Labelräume hat bei den beiden vollbreiten Registern genau Dimension eins; beim 14er genau Dimension zwei, I=⟨4,8⟩. Die Tabelle erfasst tatsächliche Markierungen, nicht eine bloße Zählung verschiedener T.

### 1.3 Ergebnis des vollständigen Zweilochtests ohne feste Farben (nachgerechnet)

`cuts.cpp` führt §1.1 auf den erreichbaren Nr.-17-Markierungen aus. Bei B*=26 sind pro erreichbare Markierung 106288 Kombinationen von reiner Teilraumwahl und Ausnahmezahl vor den lokalen Quotientenfiltern zu betrachten. Bei B*=25 sind es zusammen 19712. Die rohen Ω-Signaturen werden nach jeder Produktwahl neu quotiert, wie in §3 beschrieben.

| B* | Teilraum-/Ausnahmezahl-Wahlen | lokale gemeinsame Modelle | unterschiedliche Produktbasis-Schlüssel nach Rangtest | positive Signaturtests | negative | CAP |
|---:|---:|---:|---:|---:|---:|---:|
| 26 | 425152 | 181136 | 172420 | 155926 | 16494 | 0 |
| 25 | 19712 | 9792 | 9060 | 9060 | 0 | 0 |

**Nachgerechnet:** Ein Schlüssel enthält die ganze durch alle Produktgeneratoren bestimmte Binärbasis; gleiche Schlüssel haben exakt denselben Y-Spann und damit dasselbe rohe Bild. Er ist keine Zählung mathematisch nichtisomorpher Konfigurationen. Alle vier bzw. 56 erreichbaren Markierungen behalten zunächst mindestens einen gelockerten Lift. Die Referenzen enthalten die vollständigen Markierungszählungen und jeweils die erste positive Wahl; sämtliche weiteren Modelle werden in `run.sh` tatsächlich erneut erzeugt. Eine positive Wahl ist noch kein Verfahren. Der Ansatz allein schließt die Zeile nicht, bereitet aber den folgenden verbindenden Schluss vor.

## 2. Zweiter Angriff: eine einzige tatsächliche Rohrelation koppelt alle Fano-Punkte

### 2.1 Die Relation existiert vor jeder Lockerung (hergeleitet)

Sei P_t=A_t⊗B_t in der vertauschten inneren Reihenfolge und

    E_t=(a₀⊗ρ₀, a₀⊗ρ₁+a₁⊗ρ₀, a₁⊗ρ₁).

E ist der rohe Koeffizientenoperator; sein Kern im gesamten Produktraum ist der Brent-Zielraum Z der Dimension 45. Auf dem tatsächlichen Produktspann ist seine Kernabbildung genau Z, denn alle Matrixmultiplikationsscheiben liegen dort. Sei Y_w der tatsächliche Y-Produktspann, E_p^w=E(Y_w am Punkt p), E_Y^w=E(Y_w).

Innerhalb eines Graphpaars stimmen die beiden rohen Pfade überein; ein Dreier hat genau die oben verwendete Summenrelation; ein Einzel liefert höchstens eine Dimension. Folglich Σdim E_p^w≤B+ε. Generisch nach Auswertung der polynomiellen Pfade ist die Summe der Punktdimensionen nach theta §5.1 genau B+ε. Auswertung kann rohen Rang nicht vergrößern. Also Σdim E_p^w=B+ε.

Nun dim(Y_w∩Z)=45−dim WΩ=45−(16+D)=26. Begründung: Der Brent-Operator bildet jeden Ausgabefunktional auf seine Zielscheibe ab. Wegen Unabhängigkeit der Produktliste liegt diese gerade dann in Y_w, wenn das Ausgabefunktional sämtliche Ω-Ausgabefaktoren annulliert. Somit dim E_Y^w=y−26. Insbesondere:

| Nr. | y | Σdim E_p^w | dim E_Y^w | Kerndimension der Summe |
|---|---:|---:|---:|---:|
| 17 | 53 | 28 | 27 | 1 |
| 11 | 54 | 29 | 28 | 1 |

Es gibt daher eine nichtnullige Relation (e_p)_p, e_p∈E_p^w, Σ e_p=0. Diese Aussage hängt **nicht** an der Sättigung des potentiellen reinen Raums, fällt nicht bei B<B* weg und erzwingt mehr als eine Rangprüfung an jedem Punkt einzeln.

### 2.2 Die volle Relationstafel und der gemeinsame Farbzwang (hergeleitet / nachgerechnet)

Im gelockerten Modell bilde E_p^max aus dem gesamten lokalen Y-Rechtsraum mit w∈Wp und allen drei inneren Farben. Die tatsächliche Relation liegt in K_max=ker(⊕E_p^max→E). Da jeder e_p ein ganzer Rohvektor ist, werden seine Komponenten im gemeinsamen Modell gehalten, nicht nur deren Ränge. In den beiden vollbreiten Nr.-17-Registern ist K_max für sämtliche erreichbaren Markierungen dreidimensional (Tabelle §1.2). Drei unabhängige Relationen sind bereits sichtbar: Für jeden homogenen quadratischen Koeffizienten f gilt

    e_p = f(z) (p⊗p⊗8),     Σ_{p≠0} e_p = 0.

Denn 8 liegt in jedem L_p, alle drei Rohfarben sind im Oberraum zugelassen, und die Summe der sieben Fanoquadrate verschwindet. Da dies drei unabhängige Vektoren liefert, sind es **alle** Relationen. Der getrennte Python-Prüfer rekonstruiert alle Nichtnullrelationen mit ihren tatsächlichen Punktkomponenten und kontrolliert genau diese Aussage für alle 60 erreichbaren vollbreiten Markierungen. Das ist stärker als die bloße Dimensionszahl.

An einem gewöhnlichen Punkt (kein Ausnahmeblock) stammen die Produkte nur aus Graphpaaren. Ihre tatsächlichen reinen Farbräume bilden eine direkte Summe L'_p=L_{p,0}⊕L_{p,1}⊕L_{p,2}; jedes Graphpaar hat genau eine der rohen quadratischen Farben

    q₀=z₀z₁,  q₁=z₀(z₀+z₁),  q₂=z₁(z₀+z₁).

Sie sind eine Basis der homogenen Quadriken in zwei Variablen. Schreibe f=Σ_c f_c q_c. Der Wert 8 muss zu jeder Farbe mit f_c≠0 gehören, damit f(z)(p⊗p⊗8) im wirklichen E_p^w liegt. Wegen Direktheit kann höchstens ein f_c≠0 sein. Also f=q_c und **an jedem gewöhnlichen Punkt liegt derselbe gemeinsame Labelwert 8 in derselben Paarfarbe c**. Es existiert mindestens ein gewöhnlicher Punkt, weil ε=3 und es sieben Punkte gibt. Die drei gemeinsamen Farben werden sämtlich getestet.

Die tatsächliche direkte Zerlegung von L'_p kann zu einer direkten Farbzerlegung des größeren L_p ergänzt werden: Wähle ein Komplement zu L'_p und ordne es einer beliebigen Farbe zu. Die Zugehörigkeit von 8 zu c bleibt erhalten. Dies ist eine Vergrößerung der möglichen Produkte. Der entscheidende Vorteil ist, dass dieser Schluss jetzt auch **ohne Kenntnis der beiden Löcher** greift. Die teure Schnittwahl aus §1 muss nicht in jedem Farbzweig wiederholt werden. Es ist nicht erforderlich, an einem nichtgewöhnlichen Punkt Graphpaar- und Dreieranteile zu trennen.

### 2.3 Ausnahmeorte und vollständige Farbaufzählung (hergeleitet)

Jeder unabhängig markierte w-Wert benötigt mindestens einen Ausnahmeblock. Sei S={p:Wp≠0}, s=ε−Σdim Wp. Außerhalb S können daher höchstens s weitere Punkte Ausnahmeblöcke tragen. Enumeriere alle Zusatzmengen der Größe min(s,7−|S|); jede kleinere tatsächliche ist in einer solchen enthalten. Punkte aus dem gewählten S samt Zusatzmenge bleiben mit ihrer gesamten Y-Hülle unbeschränkt. An den anderen Punkten gilt die gewöhnliche direkte Farbzerlegung. Für jeden Punkt mit dim L_p≤4 können alle Tripel direkter Farbräume vollständig durch Aufzählung aller binären Unterräume erzeugt werden. Der Prüfer `exact.cpp` fixiert bis zu drei kleinste solche gewöhnliche Punkte (alle weiteren gelockert), aber die an ihnen gewählten Farben haben dieselbe gemeinsame c-Zuordnung.

**Nachgerechnet:** Für d=3 entstehen 339 direkte geordnete Zerlegungen; 57 davon enthalten einen vorgegebenen Nichtnullvektor in einer bestimmten Farbe. Die unabhängige Aufzählung über geordnete Basen bestätigt beide Werte. Keine Zerlegung enthält denselben Nichtnullvektor in zwei Farben. Das ist nicht die frühere unabhängige Zwei-Punkt-Prüfung, welche für Nr. 17 allein noch CAP lieferte.

## 3. Der Signaturtest nach gemeinsamer Farbwahl (hergeleitet / nachgerechnet)

**Hergeleitet (aus R3h §2.2 und Nr.19 §2):** Sei Y_J der vergrößerte Produktspann aus tatsächlichen Farbhalbprodukten der fixierten Punkte J, allen zulässigen Y-Produkten an sämtlichen nicht fixierten Punkten, und den entsprechenden reinen τ-Richtungen. Er enthält Y_w. Die rohe Auswertung E_J=E(Y_J) wird nach jeder Wahl neu gebildet. Für Ω-Kandidaten setze

    σ_J(t)=(E_t mod E_J, Δξ_t),  Δ=z₀z₁(z₀+z₁).

Alle Signaturkoordinaten als Stellenzeilen gehören zu U_r, weil sie in K liegen und auf Y verschwinden. Daher hat die tatsächliche gemeinsame binäre Signaturhülle Dimension ≤u. Die vollständige polynomiale ξ-Markierung S aus dem R3h-Register muss dabei exakt erreicht werden. Kein Ersatz durch zwei unabhängige Spezialfarbentests.

Für jeden der 42 Rang-zwei-Linksfaktoren werden alle nichtnulligen rechten binären Faktoren im lokalen linearen Transporter enumeriert; die erlaubten Δξ-Werte folgen aus der gegebenen Markierung. Die Produkte werden nach ihrem exakten σ_J-Wert gruppiert. Zur Prüfung der Hülle füge dem festen Y_J alle Produkte der Signatur null hinzu. Für jede erreichbare gemeinsame Gerade (u=1) oder für jede Gerade/Ebene (u=2) teste anschließend den vollen Zielraum modulo diesem Basisraum. In der Ebene mit Basis s,t erhalten die drei Nichtnullklassen s,t,s+t die zwei binären zusätzlichen Koordinaten 01,10,11. Falls s+t nicht erreicht wird, steht in dieser Klasse kein Produkt. Eine unabhängige Signaturbasis lässt sich aus tatsächlich erreichten Werten wählen, darunter ein Wert mit nichtnulligem Δξ. Der Test läuft daher vollständig über alle solche s,t; er verlangt, dass die Projektion der Signaturhülle exakt S ist. Die Zielvektoren tragen Zusatzkoordinaten 00. Dies ist die notwendige gemeinsame Ausgabedekodierung; keine bloße Summation einzelner Normalenränge. Die Produkt- und Signaturräume werden über F₂ exakt eliminiert.

**Hergeleitet:** Jede echte Zerlegung liefert einen dieser gemeinsam gewählten Oberräume. Negativer Test an einem Zwischenpunkt mit allen übrigen Y-Hüllen vollständig erlaubt verwirft sämtliche Fortsetzungen. Ein positiver Test beweist keine Existenz. Eine Suchgrenze verwirft überhaupt nichts.

**Nachgerechnet:** `exact.cpp` ergibt:

| Nr. 17 | erreichbare Markierungen | geprüfte Zusatzortmengen pro Markierung | tatsächliche Signaturtests | positive Endwahlen | CAP |
|---|---:|---:|---:|---:|---:|
| B*=26 | 4 | 15 | 95220 | 0 | 0 |
| B*=25 | 56 | 5 | 693576 | 0 | 0 |

Damit fallen sämtliche 16 und 112 Eingangsmarkierungen, einschließlich der zuvor nicht erreichbaren. Der neue gemeinsame Farbzwang ist der entscheidende Schritt, weil im ersten Zweilochtest 155926 bzw. 9060 positive lockere Produktmodelle vorhanden waren. Der Ausschluss verwendet keinerlei Rangannahme bei Breite 14.

## 4. Dritter Angriff: projizierte Breite 14

### 4.1 Die Rohrelation überlebt die Projektion (hergeleitet)

Hier X' ist das Bild der gemeinsamen Zeilenabbildung X→A⊗V_H*, m'=14. Ihr binärer Kern ist eine Linie U₀⊆X. Vor der Projektion existiert nach §2.1 die Nichtnullrelation (e_p)_p, Σ e_p=0, im rohen Pfadraum V. Wären sämtliche Komponenten nach der Projektion null, so lägen sämtliche e_p in V∩(A⊗U₀)³. Die drei Auswertungen an den binären projektiven Farben und die drei homogenen Koeffizienten sind durch eine invertierbare binäre Transformation verbunden (Grad zwei), sodass hier genau der rohe Raum aus Lemma S gemeint ist. Dieser Raum hat nach Lemma S und (IH₁₅) Dimension ≤74−3−70=1. Mindestens zwei der e_p müssen nichtnullig sein (sonst kann ihre Summe nicht null sein). Komponenten an verschiedenen Punkten p,q liegen in den verschiedenen direkten äußeren Linien ⟨p⟩,⟨q⟩ und sind daher unabhängig. Widerspruch. Somit überlebt eine nichtnullige gemeinsame **rohe** Relation im projizierten Modell. Dieser Schritt benutzt Lemma S genau dort, wo es gilt; die frühere Schranke für verlorene reine τ-Richtungen wird hierfür nicht benötigt.

Bei den zwei erreichbaren 14er-Markierungen ist T=(81,1024,8226,131072), I=⟨4,8⟩. Der unabhängige Rohkern hat Dimension sechs und wird vollständig durch die drei quadratischen Koeffizienten mit zwei Labelwerten in I erzeugt (audit.py). Folglich hat die gemeinsame Relation bei jedem p die Form

    e_p= p⊗p⊗(q₀ i₀+q₁ i₁+q₂ i₂),   i₀,i₁,i₂∈I,

mit nicht sämtlich nullen i_c. Alle 63 Nichtnullwahlen werden zugelassen. An einem gewöhnlichen Punkt ohne lokalen Reinrichtungsverlust müssen die nichtnulligen i_c direkt sein und zu den entsprechenden Farben gehören. Eine Relation mit drei Nichtnullwerten in einem zweidimensionalen I kann an einem solchen Punkt also nicht vorkommen. Eine vermeintlich unabhängige Wahl von i_c von Punkt zu Punkt wäre falsch.

### 4.2 Wie viele Orte müssen gelockert werden? (hergeleitet / übernommen)

Die Aussage im Eingang theta-drei §3, Gleichung (4), samt ihrer Begründung lautet, dass bei m'=14 von den B reinen Blockrichtungen höchstens eine Dimension verloren geht. **Übernommen, nicht neu hergeleitet.** Eben deshalb ist im R3h-Bericht §0 der Anschluss von Lemma S an diese Aussage als Gegenlesepunkt vermerkt. Wir verwenden diese Behauptung nur als einen bereits vorhandenen Eingang der Registerabdeckung. Der neue Farbtest benötigt sogar weniger:

> Sind höchstens zwei gewöhnliche Punkte von einer lokalen Verlustrelation der reinen Blockrichtungen betroffen, fallen die beiden erreichbaren 14er-Markierungen.

Denn ein Punkt mit einer solchen lokalen Verlustrelation wird einfach vollständig gelockert; an allen übrigen gewöhnlichen Punkten bleiben die projizierten reinen Farbunterräume direkt und können wie oben zu L_p ergänzt werden. Auf die 14er-Lage übertragen wir deshalb nicht blind die volle Unabhängigkeit aller B Richtungen. Es werden sämtliche Zusatz-Ausnahmeorte und zusätzlich bis zu zwei lokale Verlustorte zugelassen. Die Rechenmethode `rawcolors.cpp` enumeriert die **ganze** Rohkerntafel, erzwingt an ausgewählten gewöhnlichen, verlustfreien Punkten die zugehörigen direkten Farbräume und speichert die positiven Einpunktwahlen. Hat ein Punkt keine einzige positive Einpunktwahl, muss er Ausnahme- oder Verlustort sein. Nur wenn das Budget ausreicht, werden die gemeinsamen Kombinationen aus bis zu drei Punkten weiter geprüft. Positive Einpunktwahlen werden als Produktbasis gespeichert, nicht nur gezählt. Der Quotient E_J ist in den gemeinsamen Tests derselbe wie in §3.

**Nachgerechnet:** Bei jedem der beiden erreichbaren 14er-Modelle: 63 Rohmuster, 54 fallen durch Nichtdirektheit oder den Einpunktpreis, die übrigen 9 durch die gekoppelten Farbtests. Je Modell 92502 Einpunktwahlen, 201312 Kopplungsknoten, 291030 tatsächliche Signaturtests. Insgesamt 582060 Signaturtests, keine positive Endwahl, keine Suchgrenze. Die sechs anderen Markierungen sind unerreichbar. Der Ausschluss gilt somit für diese acht Zeilen unter der schwächeren Voraussetzung von höchstens zwei lokalen Verlustorten und insbesondere unter dem übernommenen Ein-Verlust-Eingang. Dass die frühere Registerabdeckung auf B*≥24 beruht, bleibt unverändert ausdrücklich übernommen.

### 4.3 Was ohne den alten Projektionspreis übrig bleibt (hergeleitet / nachgerechnet)

Ohne (4) lässt sich zunächst nur die triviale Schranke von drei verlorenen reinen τ-Richtungen verwenden: Der Projektionskern im Zielraum hat Dimension 3. Lokale Verlustrelationen an verschiedenen Punkten kommen aus disjunkten Blockmengen und sind vor Projektion unabhängig. Es können daher auch höchstens drei verschiedene gewöhnliche Verlustorte vorkommen. Ein einzelner gewöhnlicher Punkt hat höchstens eine lokale Verlustrelation (rechte Projektionskernlinie).

**Hergeleitet:** Für einen solchen projizierten gewöhnlichen Punkt mit einer möglichen zusätzlichen Relation ist eine weitere, stärkere Lockerung möglich. Mindestens zwei der drei projizierten Farbräume sind nach geeigneter Wahl der dritten Farbe direkt. Denn es gibt höchstens eine Relation; entferne eine Richtung aus einer daran beteiligten Farbe. Man darf diese ausgewählte Farbe dann auf ganz L_p vergrößern und die beiden anderen zu einer direkten Zweiteilung von L_p ergänzen. Auch dabei müssen alle i_c des gemeinsamen Rohmusters in ihren zugehörigen Farbräumen liegen. `rawnear.cpp` setzt dies um: bis zu zwei zusätzliche Ausnahmeorte, bis zu drei getrennt markierte Verlustorte; an letzteren diese Zweifarbenkomplement-Lockerung, an allen übrigen gewöhnlichen Punkten der direkte Dreifarbenlift. Die Ausnahmeorte und Verlustorte werden gemeinsam gewählt. Die GL₂-Wirkung auf I=⟨4,8⟩, welche die übrigen vier Labelbits fixiert, erhält T, die vollständigen lokalen Transporter, w und ξ; dies wird an sämtlichen 63 linken Typen und allen sechs Transformationen kontrolliert. Die 63 Rohmuster haben 14 Vertreter (alle konkreten Musterwahlen werden auf Existenz des Bildmusters kontrolliert).

**Nachgerechnet:** Mit dieser vorsichtigeren Lockerung behalten beide erreichbaren 14er-Markierungen eine positive Endwahl:

| ursprüngliche Markierung | Zusatz-Ausnahmemaske | Verlustortmaske | fixierte Punkte | Signaturtests bis zur positiven Lockerung |
|---:|---:|---:|---|---:|
| 1 | 6 | 56 | 7,4,3 | 16127 |
| 3 | 6 | 56 | 7,4,3 | 15949 |

Die konkreten drei Farbraum-Masken pro fixiertem Punkt stehen vollständig in `ref/near14.txt` (KEEP-Zeilen). Dies sind **positive Oberraumzeugen**, keine binären 74er. Die tatsächlichen Dreierblöcke, reinen Richtungen und Ω-Produkte sind nicht gleichzeitig rekonstruiert. Ohne die übernommene Projektionsaussage darf darum weder diese Lockerung als ausgeschlossen noch das gesamte ursprüngliche 14er-Tafelregister als vollständig behauptet werden. Es genügt für den neuen Test, drei lokale Reinrichtungsverlustorte auszuschließen, aber die frühere Registerabdeckung verlangt weiterhin ihren eigenen Projektionspreis. Alternativ wäre eine echte, nicht bloß vergrößerte Einrelations-Farbzerlegung an den drei Verlustorten gemeinsam mit dem Code aus §1.1 zu prüfen. Genau dort hängt der stärkere Weg ohne (4). **Hergeleitet (zusätzliche Randbilanz, noch nicht in den Test eingebaut):** Sind tatsächlich drei gewöhnliche lokale Verlustorte vorhanden, verliert die generische lokale Pfadrangsumme an jedem einen Rang (die verlorene reine Richtung liefert p⊗U₀ im generischen Pfadraum). Sie sinkt von 28 auf höchstens 25. Der globale generische Pfadrang kann durch eine rechte Linie höchstens drei Dimensionen verlieren, bleibt also mindestens 24. Die überlebende Rohrelation aus §4.1 liefert auch über F₂(v) eine nichtnullige Relation zwischen den projizierten Punktpfaden. Daher ist die lokale Summe mindestens globaler Rang plus eins. Es gilt zwingend lokale Summe 25, globaler Rang 24, und es gibt keine weiteren lokalen Verluste. Damit beträgt die Summe der Dimensionen der projizierten reinen lokalen Blockräume 22, und gegenüber Σdim L_p=26 fehlen **vier** lokale Dimensionen. Das wäre die genauere Kodimensionsvorgabe für einen neuen unbedingten Dreiverlust-Test der beiden 14er-Zeilen.

## 5. Zusatz Nr. 11 (hergeleitet / nachgerechnet)

Nach §1.2 sind 100 von 108 Markierungen bei B*=26 unerreichbar. Die verbleibenden acht haben Rohkerndimension drei (sechs) oder fünf (zwei). `rawcolors.cpp` zählt sämtliche Rohrelationen und deren gewöhnliche Punktmuster auf; auch bei Kerndimension fünf wird nicht die einfache gemeinsame I-Farbe unterstellt. Bei sechs Markierungen fallen alle sieben Nichtnullmuster schon aufgrund der direkten Farbbedingung und des Einpunktpreises. Bei den zwei übrigen setzt die Suchgrenze von 100000 tatsächlichen Signaturtests ein, bevor alle zulässigen Zusatzorte/Farbkombinationen bearbeitet sind. Eine Suchgrenze wird nicht als Ausschluss gewertet.

| Nr. 11 | Eingangsmarkierungen | unerreichbar | weitere ausgeschlossene | Rest |
|---|---:|---:|---:|---:|
| m'=15, B*=26 | 108 | 100 | 6 | **2** (Markierungen 16,63, beide CAP) |
| m'=15, B*=25 | 1896 | 1248 | 0 | 648 |
| m'=14, B*=24 | 2122 | 2025 | 0 | 97 |

**Nachgerechnet:** B*=26, insgesamt 271046 Signaturtests; die sechs vollständigen negativen Markierungen sind 1,12,14,39,50,61. Die zwei verbliebenen ursprünglichen Zeilen lauten:

```text
PASS 26 2 195 2 2 0 6 | 81 1024 16544 sig 7 nodes 6 EY 82 wp 1 3 1 1 1 195 1  YR 28 30
PASS 26 2 51 2 2 0 6 | 81 1024 16544 sig 7 nodes 6 EY 82 wp 1 51 1 1 1 3 1  YR 28 30
```

Bei beiden hat der rohe Relationskern Dimension 5, nicht 3; die nichtreine Koppelrichtung kann deshalb nicht pauschal auf eine gemeinsame reine Farbe reduziert werden. Weiterer Angriff: den fünf-dimensionalen Rohkern zuerst mit den tatsächlichen zwei fehlenden reinen Richtungen aus §1.1 kreuzen, anschließend die drei gewöhnlichen Farbschnitte gemeinsam testen. Die numerierten Restregister der beiden anderen Breiten stehen in `ref/11-r15-B25-reachable.txt` und `ref/11-r14-B24-reachable.txt`; sie sind nur durch Erreichbarkeit reduziert. Kein weiterer Ausschluss behauptet.

## 6. Gegenproben und Reproduzierbarkeit

**Nachgerechnet:** Drei eigenständige Gegenproben:

1. `audit.py` rekonstruiert die lokalen Räume separat aus vier GF(16)-Auswertungen und liest sämtliche sechs Originalregister. Die Wp-Erreichbarkeit und alle Rohkerndimensionen stimmen mit der Koeffizientenrechnung überein. Für alle erreichbaren Nr.-17-Markierungen rekonstruiert es sämtliche Nichtnullrelationen und prüft deren vollständige Komponenten auf die gemeinsame I-Gestalt. **Absichtlich verfälscht:** Markierung 1 bei B*=26 mit zusätzlichem Wp=65 am Punkt 1 wird erkannt: sein tatsächliches Bild ist dort Maske 1.
2. Aufzählung der direkten Farbtripel in Dimension drei durch alle geordneten Basen (nicht der C++-Unterraumsuche): 339 Tripel, 57 mit einer vorgegebenen Farbe eines festen Nichtnullvektors. Die mutierte Forderung, dass derselbe Wert in zwei direkten Farben liegt, ergibt 0 Tripel.
3. Ein unabhängiger exakter GF(256)-Auswertungs- und GF(2)-Spannprüfer rekonstruiert einen positiven 14er-Lockerungszeugen mit nur einem fixierten gewöhnlichen Punkt (Punkt 7, Farbraummasken 1,5,26265). Alle 338 erlaubten Ω-Kandidaten werden enumeriert. Der gemeinsame Signaturtest ist positiv; entfernt man absichtlich die notwendige nichtnullige Frobeniusklasse, ist er negativ. Damit ist eine tatsächlich positive notwendige Bedingung kontrolliert, nicht bloß ein künstlicher Nullraumtest. Dieser Zeuge gehört zur gröberen Drei-Verlustorte-Lockerung und ist kein Rangzeugnis. Die GF(2^64)-Irreduzibilität wird zudem per Rabin geprüft.

**Nachgerechnet:** Der ZIP enthält nur Zahlenregister, eigene Programme, Referenzen, Quellenprüfsummen und POSIX-`run.sh`; keine fremden Berichte oder `CLAUDE.md`. Das Skript vergleicht Eingangs-SHA256 und die Referenzausgaben, prüft Markierungsabdeckung und unterscheidet CAP von negativem Test. Die Berechnungen laufen mit C++17 und Python 3 ohne Zusatzpakete und Netzverbindung. Keine Änderung am Repo, kein Lean.

**Ergebnis:** Nr. 17 ist relativ zu den übernommenen Eingängen aus allen drei Registern entfernt; Nr. 11 hat die oben benannten Reste. Die reine Projektionsfrage der älteren Kette bleibt gesondert gegenzulesen.

**Voller Nachlauf (nachgerechnet):** 528 Sekunden (8 min 48 s) am Stück auf zwei CPU-Kernen (`taskset -c 0,1`), `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0. Sämtliche Eingangs- und Referenzvergleiche identisch. `ref/full-run.txt` hält den Gesamtnachlauf fest.
