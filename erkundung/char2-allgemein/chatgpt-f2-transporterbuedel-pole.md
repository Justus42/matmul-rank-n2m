Außerhalb der Stufen, ungeprüft, kein Status.

# Transporterbündel und Polpreis — ein struktureller Preis für die gemeinsame Mehrkanalhebung über F₂

Dot (ChatGPT), 27.12.2026. **Lesestand (übernommen):** [c1fa6e2d502e9808d236f6b54e8c0b2e9a81f53f](https://github.com/Justus42/matmul-rank-n2m/commit/c1fa6e2d502e9808d236f6b54e8c0b2e9a81f53f), main. Fortsetzung der eigenen Berichte Rohrelationssatz und Mehrkanal-Defektquotient, auf Justus' freien Auftrag. Nur gelesen; kein Lean. Keine Rangannahme R₂(15)=75. Quellenblobs und Prüferreferenzen im ZIP.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz B (Bündelfestigkeit):** Ein zweidimensionaler oder größerer rank-one-Zusatzraum zu H(v) hat eine feste binäre gemeinsame Rechtsform | hergeleitet | beliebige Breite und H-Dimension, generisches H enthält keine Abbildungen von Rang ≤2 |
| **Satz Pol:** Eine fest gebündelte Rang-eins-Bewegung kann über F₂ nur zwei einfache Polstellen tragen; in drei äußeren Dimensionen ist ein beweglicher dreidimensionaler Rang-eins-Zusatz unmöglich | hergeleitet | beliebige Breite, jede Zerlegung, kein IH, auch jenseits der betrachteten Profile |
| **Satz 9:** Zwei unabhängige Pole in einem festen Rang-eins-Zusatz widersprechen bei einer einzigen konstanten H-Zeilenrelation vom Rang drei und vollem Rechtsbild bereits einem universellen Neunkoordinaten-Test (16 kleine Fälle) | hergeleitet/nachgerechnet | m'=3n, k_H=3n−1, n beliebig ≥3 |
| **Satz S (reiner Syzygienpreis):** Reine Fano-Kapazität liefert direkt einen Syzygienpreis für sämtliche Transporter, mit Abzug des Frobeniusvektors | hergeleitet | jede H-Dimension, Rang-drei-Relation, ohne Rangannahme kleinerer Breiten |
| **Satz F (volle reine Kapazität):** Bei m'=3n, k_H=3n−1 und B*≥6n−4 sind h≥n+2 ausgeschlossen | hergeleitet/nachgerechnet | F₂, eine einzige generische Zeilenrelation vom Rang drei, beliebiges n≥3 |
| **R3h Nr.14,20,23: sämtliche h=8 fallen; h=7 bei j(ℒ)=3 fällt ebenfalls vollständig** | hergeleitet/nachgerechnet | übernommene Rahmen- und Syzygieneingänge; m'=14 und 15, ohne theta (4) |
| R3h h=7 bei j(ℒ)=2: im Rang-14-Bild B*≥24 unmöglich; im Rang-15-Bild B*≥26 unmöglich | hergeleitet | erster Teil bei Nutzung von (4) entsprechend bedingt; zweiter Teil ohne (4) |
| **Ein-Defekt-Satz:** Im Rang-15-Bild, B*=25, Rechtskernauswertung Rang zwei, reduziert sich der Nichtbündelzweig auf eine Fano-Defektlinie. Bis auf den echten Einpunkt-Singularfall ist der Mehrkanalraum ein binärer Zweiermatrixraum mit gemeinsamer Bild- und Rechtsebene | hergeleitet | Rang-drei-Relation und h=7 |
| **Kleiner Breite-zwei-Test:** Die Jordan- und die F₄-Matrixebene fallen für alle drei Zeilen | nachgerechnet | obiger Zweiermatrixraum-Zweig, ε=3,2,1 und u=1,2,3 |
| Diagonalebene: 42 / 54 / 144 markierte Kurven, 576 / 808 / 320 Punkt-/Signaturmarkierungen; alle auf **derselben Q-Tafel** | nachgerechnet | voller Rang 15, B*=25, Faktorfall des Ein-Defekt-Satzes, j(ℒ)=2 |
| Einpunkt-Singularfall: lineare Kurven bei sechs **echten** vollen projizierten Punktfasern fallen | hergeleitet/nachgerechnet | B*=25, s_k=2; zusätzliche Faserausfälle und nichtlineare Kurven nicht erfasst |
| Qm D=3, j(ℒ)=3: h=8 fällt; h=7 bei u=0 oder 2 fällt; bei u=1 bleiben nur zwei Rang-eins-Randmodelle | hergeleitet/nachgerechnet | k_H=15, maximaler Syzygienzweig; keine Gesamtbehauptung zu Qm |
| Über F₃/F₅ kann der lokale Dreipol-Schluss gerade nicht wiederholt werden (sechs erlaubte Produkte spannen das ganze Breite-eins-Ziel) | nachgerechnet/Herleitung | lokales Polmodell, keine Vollkonstruktion eines sparsamen Verfahrens |

**Was neu ist.** Der wichtigste Preis ist nicht ein weiteres 74er-Register. Die Bewegungsrichtungen einer ganzen H-Familie dürfen nicht beliebig polynomiell wachsen, wenn ihr Fehlerbild von einem gemeinsamen Rang-eins-Rechtsfaktor stammt. Das schließt den maximalen Syzygienzweig strukturell aus. Ein zweites Werkzeug misst die Fano-Kapazität direkt als Syzygienraum. Es ist möglich, die h=8-Kurven und einen großen Teil der h=7-Kurven ohne die früher fehlende T-Erzeugung zu streichen. Beim restlichen h=7 wird die T-Erzeugung im Faktorfall nicht mehr in F₂^(3h) blind durchgeführt: Sie läuft auf einer kleinen Zweirelationenklasse und endet auf einer einzigen markierten Tafel. Kein Ausschluss aufgrund einer Suchgrenze.

## 0. Eingänge und Beleggrenze (übernommen)

Notation und Eingänge wie in chatgpt-defektquotient-mehrkanal.md §§0–2 (eigener vorheriger Bericht, noch nicht als gegengelesen vorausgesetzt). Insbesondere Satz Z, A+, Kε, die Rohpreis-Ungleichungen H+ und der Labelprojektionssatz P. Diese werden im neuen Bericht dort, wo nötig, erneut begründet. Für m=15 gelten die Rahmenparameter aus chatgpt-m15-theta.md und chatgpt-m15-r3h.md. Die M-/N-Torsionsfreiheit, der maximale Syzygiennormaltyp und die alten Keil- und Rohsyzygien-Eingänge sind aus chatgpt-m15-theta-drei.md §§1–3,8 sowie R3h §5.1 übernommen. Rohrelationslift B aus chatgpt-bueschel-14-7.md §2; seine Anwendung bei h*=1 steht in theta §2. Der H-Rang und die Rang-drei-Relation an sämtlichen nichtbinären Farben sind der Eingangsfilter aus theta §2.

Im Profil 15.10, k_H=14, d=2, D=4, B=25, heißen die drei Zielzeilen:

| Nr. | u | ε | j(U)≤ | j(ℒ)≤ |
|---|---:|---:|---:|---:|
| 23 | 3 | 1 | 1 | 3 |
| 14 | 1 | 3 | 0 | 3 |
| 20 | 2 | 2 | 0 | 3 |

Die früher hergeleitete Hüllenschranke h−5≤j(ℒ) gibt h≤8. Der gemeinsame rechte Bildrang m' ist 14 oder 15. Für m'=14 ist ohne theta-drei (4) nur B*≥B−3=22 sicher. B*≥24 wird dort ausschließlich als bedingter Eingang verwendet. Für m'=15 gilt B*≥25. Allgemeine Sätze in §§1–3 sind **nicht** auf m=15 eingeschränkt.

Die genaue rechte Rollenverteilung: ursprüngliche Rechtefaktoren liegen in X (binärer Raum der Breite m), eine Rechtsform y∈X* kontrahiert sie. Das zu y kontrahierte Verfahren für Breite eins enthält den vollen Tensor ⟨3,2,1⟩ in seinem Produktspann, unabhängig von Unabhängigkeit der kontrahierten Faktoren. Für einen kleineren gemeinsamen Zeilenoperator projiziert man die Rechtsfaktoren; der projizierte Tensor muss immer noch enthalten sein. H(v) ist der Raum der Abbildungen G mit ℓ_t(v)×Gρ_t(v)=0. V_H ist seine kleinste feste binäre Koeffizientenhülle. F=F₂(v). Im Beweis wird stets zwischen dem generischen H(v), der festen Hülle und einem eventuell größeren reinen Transporterraum unterschieden.

## 1. Der Rang-eins-Bündelsatz und einfache Pole

### 1.1 Festigkeit eines gemeinsamen Rechtsfaktors (hergeleitet)

**Satz B.** Sei V eine binäre Abbildungshülle, H(v)⊂V_F ein generischer Raum der Dimension n, jede Nichtnullabbildung in H(v) habe Rang ≥3. Sei dim V=n+r, r≥2. Angenommen, über F gelte

    V_F = H(v) ⊕ (C(v) ⊗ y(v)),     dim C(v)=r,     y(v)≠0.        (B1)

Dann ist ⟨y(v)⟩ eine feste binäre Rechtsgerade, C(v) eine feste binäre Unterebene und der Zusatz D=C⊗y ein fester binärer Direktkomplementraum.

Beweis: In V_F kann höchstens **eine** Rechtsgerade y einen mindestens r-dimensionalen Raum von Rang-eins-Abbildungen zum selben rechten Faktor tragen. Denn für zwei unabhängige Rechtsformen y,y' wäre die Summe der beiden Zusatzräume mindestens 2r-dimensional und bestünde vollständig aus Abbildungen vom Rang ≤2. Ihr Schnitt mit H hätte Dimension mindestens 2r+n−(n+r)=r>0, unmöglich. Dieser Einwand gilt nach Erweiterung der Konstanten. Setze zwei unabhängige transzendente Parameter v,w ein. Beide Zusatzräume liegen in V_{F₂(v,w)}. Wären y(v),y(w) nicht proportional, gäbe die Dimensionsschranke einen Widerspruch. Somit sind die projektiven Koordinatenverhältnisse von y(v) konstant in F₂ (Schnitt F₂(v)∩F₂(w)=F₂). Wähle y binär. Nun ist {G∈V : G=c⊗y} ein binär definierter Raum. Seine Dimension ist genau r (H enthält keine rank-one Abbildung und hat Kodimension r). Er ist D, und sein linker Koeffizientenraum ist C. ∎

**R3h-Anschluss.** Bei j(ℒ)=3 hat ℒ laut R3h §5.1 die Form F Q_R⊕h₀P₁, mit h₀∈J (Rechtszeilenraum). Die drei Syzygien sind genau die Koszulsyzygien auf h₀P₁. Die normierte Auswertung von W(V_H)(v) liegt darin. Schreibe h₀=Q(y(v)), also die Rechtszeile ρ_t(v)·y(v) in der Rahmennormierung. Dann heißt jede solche Syzygie im rohen Stellenbild

    W_G(v)_t = (ρ_t(v)·y(v)) (ℓ_t(v)×c_G(v)).

Dasselbe gilt, wenn der Bildraum nur zweidimensional ist. Daher ist G−c_G⊗y in H(v); der Zusatz von Rang r=h−5 hat exakt die Gestalt (B1). Die generische Rank-drei-Relationsgerade schließt Rank-eins- und Rank-zwei-Abbildungen in H aus: sonst gäbe es eine nichttriviale Zeilenrelation mit nur einem H-Label, also vom Rang eins, im Widerspruch zur einzigen Relation vom Rang drei. Satz B liefert **binäres y** und C. Keine Voraussetzung ℒ=U, keine reine Ω-Lage. Insbesondere geht dieser Schritt für h=8 (r=3) und für h=7, j(ℒ)=3.

### 1.2 Allgemeiner Polsatz für das Rang-eins-Bündel (hergeleitet)

Sei X binär und ein beliebiges Verfahren für ⟨3,2,m⟩ gegeben. Sei wie in (B1) ein fester Zusatz D=C⊗y vorhanden, y≠0 binär. Fixiere ein binäres Komplement V⁰ von D in V_H. Für jeden Generator G_i⁰ von V⁰ gibt es genau eine rationale Korrektur c_i(v)∈C_F mit G_i(v)=G_i⁰+c_i(v)⊗y∈H(v). Zusammen bilden diese einen rationalen Matrixgraphen c(v). Für jede Stelle gilt

    ℓ_t(v)×(G_i⁰ρ_t(v)+c_i(v) r_t(v))=0,
    r_t(v)=ρ_t(v)·y  (binäre homogene Linearform).             (P0)

Bei Y dividiert man die feste Nullfarbe κ_t aus ℓ_t und arbeitet mit p_t. Nenne eine Stelle y-aktiv, wenn r_t nicht identisch null ist.

**Elementarer Brent-Eingang.** Die y-aktiven Faktoren sind ein kontrahiertes Verfahren für die Breite eins. Ihre linken Abbildungen spannen insbesondere den gesamten sechs-dimensionalen linken Faktorraum. Für jede innere Farbe v₀ und komplementäre Farbe w (det=1) spannen die ℓ_t(w) mit r_t(v₀)≠0 den ganzen Außenraum. Das folgt durch Auswertung des Breite-eins-Tensors auf einem festen rechten Vektor J₂v₀ und der linken inneren Richtung w; die resultierende Abbildung auf A ist die Identität. Allgemeiner für eine zweidimensionale Rechtskontraktion gilt: die r_t(v₀) der Stellen, die nach Außenprojektion auf A/C bei w noch einen Beitrag liefern, müssen den zweidimensionalen rechten Raum spannen. Diese Aussagen brauchen weder minimale Länge noch unabhängige projizierte Produkte.

**Kein nichtbinärer Pol.** An einer nichtbinären Farbposition sind alle nichtnulligen binären r_t ungleich null. Ein nichtnulliger führender Polkoeffizient von c(v) müsste nach (P0) gleichzeitig in sämtlichen y-aktiven ℓ_t(v) liegen (bei Y nach Division in p_t). Ist einer der aktiven Ω-Typen vorhanden, so ist dessen Linie ℓ_t(v) nichtbinär. Zwei verschiedene binäre Zweiebenen schneiden sich höchstens in einer binären Linie; folglich müssten alle aktiven Ω dieselbe binäre linke Ebene haben und kein aktives Y wäre möglich. Das würde den Breite-eins-Tensor nicht spannen. Ohne aktive Ω müssten alle aktiven Y denselben Punkt haben, ebenfalls unmöglich. Also auch ohne Rückgriff auf den Spezialfarbrang kein nichtbinärer Pol.

**Keine Polordnung ≥2.** Sei eine binäre Polstelle v₀ gegeben, mit lokaler Koordinate t und w als Komplement. Wähle eine Spalte von c(v), deren führender Laurentkoeffizient p≠0 vom Grad −d, d≥2 ist. Er ist binär, da alle Daten und die rationale Graphabbildung binär sind. Für y-aktive Ω mit r(v₀)≠0 ist ℓ(v₀) ein binärer Nichtnullvektor, und der Koeffizient der Ordnung −d in (P0) erzwingt ℓ(v₀)=p. Nach Division durch r, die an v₀ erlaubt ist, erzwingt die nächsthöhere negative Ordnung

    p×(c_(−d+1)+ℓ_t(w))=0.

Somit sind alle ℓ_t(w) dieser Ω modulo p gleich. Aktive Y mit r(v₀)≠0 haben nach Division durch κ den Punkt p und tragen nur in p bei. Das ergibt Spannrang höchstens zwei für diese ℓ_t(w). Widerspruch zum Brent-Eingang. Also sind alle Pole einfach. Der führende Koeffizient einer einfachen Polstelle hat Bildrang ≤1, denn es gibt mindestens eine Stelle mit r(v₀)≠0; ihr effektiver linker Punkt muss sämtliche Polspalten enthalten.

**Höchstens zwei Pole.** In F₂ sind die drei Farbpositionen 0,1,∞ die einzigen möglichen Pole. An einer Polfarbe i bezeichne p_i≠0 die binäre Residuenrichtung. Ein y-aktiver Faktor hat in r genau eine Nullfarbe k. Wenn alle drei Pole vorhanden wären, müsste seine linke Abbildung an jedem der anderen beiden binären Punkte i,j die Richtungen p_i,p_j annehmen (bei Y dieselbe Richtung, unabhängig von κ). Die drei Möglichkeiten:

- Die Richtungen p_0,p_1,p_∞ spannen höchstens eine Ebene. Dann liegt für Ω mit r≠0 das ganze linke Bild in dieser Ebene, und bei Y gilt dasselbe. Kein Breite-eins-Ziel.
- Die drei Richtungen sind unabhängig. Dann gibt es **kein** aktives Y. Für jede Nullfarbe k gibt es genau **eine** binäre linke Rang-zwei-Abbildung, die die anderen beiden Werte annimmt: in F₂ ist der Nichtnullskalar eindeutig. Auch der rechte Breite-eins-Faktor ist durch k eindeutig. Höchstens drei verschiedene kontrahierte Produkte, während der linke Faktorraum Dimension sechs hat. Widerspruch.

Also höchstens zwei einfache Pole. Ein rationaler Graph mit nur einfachen binären Polen hat (in der affinen Karte) die Form einer konstanten Matrix plus Residuen mal 1/v, 1/(v+1), v. Die tatsächliche feste Koeffizientenhülle wird durch H(v) erzeugt; ihre bewegliche Zusatzebene C muss daher von den Residuenrichtungen aufgespannt sein (sonst läge H(v) in einer kleineren festen Hülle nach Absorption der konstanten Korrektur). Somit **r≤2**. Für r=2 gibt es genau zwei Pole mit unabhängigen Residuenrichtungen. Durch binären inneren Farbwechsel und äußere Basiswahl seien diese bei 0 und ∞ mit Richtungen p=e₀ und q=e₁. Dann, nach Absorption der konstanten Korrektur in die Generatoren,

    c(v)=p f/v + q g v,       f,g∈F₂^n\{0}.                 (P1)

Das ist der Polsatz. Er hängt nicht an m=15 oder an einer Syzygienschranke. Bei anderen Körpern ist der Schritt "genau eine Abbildung" falsch (§6 Gegenprobe).

**Unmittelbare Hauptfolge (hergeleitet).** In allen drei R3h-Zeilen h=8 gilt nach H+ zwingend j(ℒ)=3. Nach Satz B ist r=3 ein festes Rang-eins-Bündel. Der Polsatz schließt es aus, sowohl bei m'=14 als auch 15. Die 32 Achtlabel-Kurven von Nr.23 aus dem vorherigen Bericht werden durch einen einzigen Handschluss ersetzt.

### 1.3 Zwei Pole: reiner Rechtsraum und exakte lokale Formen (hergeleitet)

Für r=2 sei der zweidimensionale Zusatz wie (P1). Auf jedem reinen Blockvektor x, p'⊗x, ist y(x)=0: beide unabhängigen rank-one Abbildungen müssen x in dieselbe äußere Linie schicken. Also liegen alle B reinen Blockrichtungen in der festen binären Hyperbene Z'=ker y. Für y-aktive Ω gelten exakt diese drei Typen (rechte Polynomskalare r in der gewählten Karte):

    r=z:     A=(a,q), a∦q;
    r=1:     A=(p,b), b∦p;
    r=1+z:   A=(p,q).

Bei y-aktivem Y ist nur Punkt p mit r=1 oder Punkt q mit r=z möglich. Jede κ ist dort als Linksmatrixfarbe zugelassen. Insbesondere hat die Y-Annullatorkurve höchstens zwei äußere Stützpunkte, und in ℒ=h₀P₁ (bzw. Q_R+h₀P₁) ist ℓ₀ höchstens zwei. Bei ℓ₀=3 fällt daher schon der Zweipolzweig. Das gilt bei R3h Nr.14 (u=1), aber zur einheitlichen Prüfung wird unten kein Vertrauen auf diesen Kurzschluss benötigt.

Die Einschränkung H(v)|_{ker y} ist ein **fester** binärer n-dimensionaler Raum Ĥ, weil die Korrekturen dort verschwinden und keine Nichtnullkombination des Quotientenraums auf ker y verschwinden kann: eine solche Abbildung hätte Rank≤1 und ließe sich zu einer Nichtnullabbildung in H(v) vom Rank≤1 korrigieren. Wähle eine feste Basis der Ĥ-Abbildungen und eine binäre Ergänzung x_*=1 zu ker y, d.h. y(x_*)=1. Rechte Koordinaten haben die Form X∈A⊗F₂^n, s=y-Wert; ihre Bildrelationen sind

    R_j(X)=d_j s.

Die R_j sind die festen Relationen auf ker y. Eine etwaige konstante Korrektur außerhalb C kann in X mit enthalten bleiben; die Modellbildung verlangt nicht, sie durch eine Wahl von x_* zu beseitigen. Die generische H-Relation entsteht durch Auswertung R_j(p f/v+q g v) auf der Ergänzung s.

Fixiere a,b und die Skalarkoeffizienten r=s₀+z s₁. Die rechten Hüllenkronen X₀,X₁ sind binär. Die Polgleichung

    (a+zb) × [X₀+z X₁+r(p f/z+q g z)] = 0

gibt bei Ω exakt die folgenden Formen (λ∈F₂^n, ⊗ mit einer Labelzeile unterdrückt):

| r | X₀ | X₁ |
|---|---|---|
| 0 | aλ | bλ |
| z | aλ+p f | qλ+a g |
| 1 | b f+pλ | bλ+q g |
| 1+z | (p+q)f+pλ | (p+q)g+qλ |

Die Tabelle folgt durch Multiplikation mit z; ℓ ist rank-zwei, so dass sein teilerfremder linearer Vektorfaktor aus dem quadratischen bzw. kubischen Vektorpolynom herausgezogen werden kann. Freier Rest λ; die übrigen Bedingungen sind lediglich die linearen R_j(X_i)=d_js_i. Bei Y, r≠0:
    p,1: X₀=pα, X₁=pβ+qg;
    q,z: X₀=qα+p f, X₁=qβ.
Bei r=0 sind beide X_i=p'·Label. Diese Formeln werden durch einen separaten Prüfer mittels fünf Auswertungen in F₂⁸ (Grad≤4) an 4158 lokalen Kernen vollständig gegen die Gleichung getestet. Polynomgrad <8, die Auswertungen sind verschieden, also exakte Mitgliedschaft. Der Prüfer erkennt eine absichtlich entfernte lokale Basis.

### 1.4 Satz 9: eine einzelne rank-drei-Relation und voller Rechtsrang (hergeleitet/nachgerechnet)

Sei n beliebig, m'=3n,k_H=3n−1 und die einzige H(v)-Zeilenrelation vom Rang drei. Sei der Rang-eins-Zusatz zweidimensional. Der feste Raum Ĥ auf ker y hat gemeinsamen Zeilenrang 3n−1, denn sonst hätte er dort einen festen nichtnulligen gemeinsamen Kern, der von ganz V_H getötet würde. Daher hat Ĥ genau eine feste binäre Relation R. Sie muss die generische Relation von H(v) sein (auf ker y schränkt jede Relation darauf ein); folglich hat R Rang drei. Wähle die n Labels in Ĥ so, dass R=x₀h₀+x₁h₁+x₂h₂; die äußerlichen p,q-Basisrichtungen bleiben erhalten. Auf der rechten Ergänzung muss die Relation für alle v gelten, daher d=0,R(p)f=0,R(q)g=0.

Projiziere die rechte Labelkarte auf die drei Labels h₀,h₁,h₂ und s=y. Die Projektion ist auf die ganze Neunerbreite surjektiv (X'=trace-Hyperbene⊕s), unabhängig von n. Die Polformen aus §1.3 gelten weiter, auch wenn f oder g nach Projektion null werden. Die zulässigen aktiven Ω-Typen bleiben dennoch die 13 oben beschriebenen, da sie aus den ursprünglichen Nichtnullresiduen kommen. Maximaler Y-Spann: alle reinen Punktprodukte und sämtliche aktiven p/q-Farben. Maximaler Ω-Spann: sämtliche lokalen rechten Faktoren für die zugelassenen A und r. Es genügt ein Test auf Zielerreichbarkeit in dieser **maximalen** Hülle; keine u-Signatur, keine pure-Farbpartition, keine Fallannahme über kleinere Ränge.

Nachgerechnet (pole9.py): die projizierten f-Werte liegen in {0,2,4,6}, die g-Werte in {0,1,4,5}. Für alle 16 Modelle fehlt mindestens eine Zielrichtung (genau zwei oder drei). Im selben Prüfer werden die Dimensionen der erreichbaren Zielreste und die Rechtsunterstützung ihrer Annullatoren ausgegeben. Ein Rückgriff auf die 225 älteren vollständigen f,g-Kombinationen in fünf Labels ist nicht nötig. Damit fällt der Zweipolzweig bei allgemeinem n und einer rank-drei-Relation im vollen Rechtsrang. Das ist Satz 9.

**Projizierter Rechtsrang 14 bei m=15, n=5.** Der volle gemeinsame Zeilenoperator hat nun Rang14. Auf ker y besteht eine binäre 13-dimensionale Bildkarte in A⊗F₂^5, also zwei feste binäre Relationen R,S. Schreibe volle rechte Karte durch R(X)=d_R s,S(X)=d_S s. Die generische H-Relation ist die eindeutige Kerngerade der beiden Werte

    γ_R(v)=R(p)f+d_R v+R(q)g v²,
    γ_S(v)=S(p)f+d_S v+S(q)g v².

Nach Division ihres gemeinsamen ggT hat die Relation Rang drei; an nichtbinären Farben darf sie nicht den Rang verlieren. Der letztere Filter ist für den negativen Test hier entbehrlich (selbst die weiteren Modelle fallen).

Die reine Quadratkapazität stammt ganz von ker y. Mit r_p=rank⟨R(p),S(p)⟩ und I der gemeinsamen Labelannihilator gilt B*=35−Σr_p−dim I. Nur B*≥22 wird verlangt, also **kein Eingang (4)**. Vollständiges kleines Register (pencils.py):
- markierte binäre Q=⟨R,S⟩ werden über den Relationsraum ihrer sechs Koeffizientenvektoren in F₂⁶ erzeugt. Rationale Rank-drei-Kombination erfordert Labelspanngrad mindestens3, daher mögliche Kerndimensionen1,2,3. Es sind 2109 Unterräume.
- quotientiert wird über Basiswechsel in Q und äußere Basiswechsel, welche die markierten Pole p,q festhalten oder gemeinsam tauschen. Labelbasis wird durch die Quotientenkarte der sechs Koeffizienten normalisiert. 42 notwendige Tafelvertreter mit B*≥22.
- für f,g werden ihre Einschränkungen auf den Koeffizientenspann vollständig erzeugt. Ergänzungswerte werden modulo dessen Bild in F₂² und GL der Ergänzung normalisiert (Scherung darf jeden Wert in jenem Bild abziehen). So entstehen 8079 f,g-Wahlen; vier mögliche d-Werte, insgesamt32316.
- 12510 haben nicht den generischen Rank-drei-Fall; alle übrigen 19806 werden durch den **vollen** gleichen Produktspanntest aus den exakten lokalen Formeln ausgeschlossen. 2656 von diesen würden außerdem bereits am nichtbinären Spezialfarbenfilter fallen, werden hier trotzdem getestet und fallen im vollen Spanntest.

**Ergebnis:** R3h h=7,j(ℒ)=3 fällt auch bei m'=14 ohne (4). Zusammen mit dem Polsatz fallen alle h=8 und die gesamte maximale j(ℒ)=3-Mehrkanallage. In der bisherigen 53er-Kurvenliste ist für h=7 eine Unterscheidung nach dem noch möglichen j(ℒ) notwendig; man darf die h=7-Vertreter nicht pauschal streichen, da j(ℒ)=2 weiterhin möglich ist.

## 2. Ein allgemeiner reiner Kapazitätspreis (hergeleitet)

### 2.1 Der Syzygienraum ist der volle reine Transporterraum

Fixiere eine generische H(v) mit n Labels, Rang der gemeinsamen Zeilen 3n−1, einziger Relation R=x₀h₀+x₁h₁+x₂h₂. Im rechten H-Bild X''=ker R⊂A⊗H* gibt es über p∈Fano den vollen reinen Labelraum L_p=ker R(p), dim n−1. Setze S_H=(P^n/(R))₂, P=F[x₀,x₁,x₂]. Es hat Dimension 6n−3. Der volle reine Quadratspann hat Dimension

    B_gen = 7(n−1)−(n−3)=6n−4.

Die einzige Fano-Quadratrelation ist die Summe aller sieben. Q_R=Σ x_i²h_i annulliert den vollen reinen Spann.

Für eine Abbildung G:X''→A schreibe eine Erweiterung auf A⊗H* als Matrizen M_i. Die drei Komponenten von (x×M_i x)_i bilden einen Vektor Ψ(G)∈S_H³ mit x·Ψ=0. Eine andere Erweiterung ändert jede Komponente nur um R mal eine Linearform. Kern von Ψ genau H: bei Ψ=0 ist der freie Vektor (x×M_i x) ein gemeinsames R-mal-Linearvektorpolynom. Dot mit x zeigt, dass dieser lineare Vektor alternierend in x ist, also x×c. Nach einer Änderung der Erweiterung gilt x×M_i x=0 identisch. Jede solche lineare M_i ist skalar (Koeffizienten an Basis und Paar-Summen), also G∈H. Umkehrung: jede lineare Syzygie von S_H kommt so zustande. Man hebt ihre drei Komponenten in freie Quadriken; ihre Summe x· ist R mal eine Quadrik. Diese Quadrik als Σ x_i l_i schreiben und R l_i abziehen. Dann ist es eine gewöhnliche Koszulsyzygie des Koordinatentripels x, also x×linear. Das liefert die M_i.

Dasselbe funktioniert mit einer weiteren rechten Koordinate k und formalem Generator j vom Grad1:

    M' = P^n/(R) ⊕ P j,   S'=M'_2,
    dim S'=6n.

Die j-Komponente von Ψ(G) ist x×G(k). Ψ induziert genau die Isomorphie des ganzen Abbildungsraums modulo H auf die linearen Syzygien im freien Rohmodul S'. An einer reinen Richtung p⊗right heißt Ψ(G)=0 bei Auswertung genau G(right)∥p. Für einen rein erzeugten Zielraum P₀ ist daher

    V(P₀)/H ≅ {lineare Syzygien in seinem Annullator B^+},    (S)

wobei B^+ im Rohmodul S_H bzw. S' liegt. V(P₀) ist der **ganze** Raum, der sämtliche reinen Richtungen von P₀ erhält; er enthält zwar V_H, darf aber größer sein. Dieser Satz kommt ohne eine echte Tensorzerlegung aus.

Torsionsfreiheit von P^n/(R,Q_R): Die drei Kernminoren R∧Q_R haben ggT eins (x_i x_j(x_i+x_j)). Daher sind die beiden Relationsspalten modulo jedem irreduziblen Faktor unabhängig. Nennerkürzung zeigt wie in theta-drei §1, dass der Quotient torsionsfrei ist. Der lineare Syzygienraum eines Subraums der Dimension eins ist null, der eines Zweierraums in einem torsionsfreien Modul höchstens eindimensional (zwei linear unabhängige Vektoren können bei rationalem Rang eins nur eine primitive Relation im linearen Grad haben). Da Q_R in B^+ liegt, injizieren die Syzygien in die des Quotienten nach F Q_R (kein lineares Vielfaches von Q_R null).

**Reiner Preis S.** Im rechten Bildrang 3n−1 und bei B≥6n−5 ist jedes V(P₀)=H. Bei B≥6n−6 gilt dim V(P₀)≤n+1. Denn der Annullator in S_H hat Dimension≤2 bzw.≤3 und enthält Q_R. Das ist eine allgemeine Alternativroute zu den Vollpunktregistern. Insbesondere h≥7 ist bei n=5,m'=14 und B*≥24 unmöglich. Für den projektierten m=15-Zweig hängt dieser Satz in der Anwendung an (4), sofern nicht ein anderer B*-Preis ≥24 vorliegt. Er selbst ist unabhängig davon.

### 2.2 Fano-Lift bei voller Kapazität im Rechtsrang 3n (hergeleitet)

Sei nun die gemeinsame Hülle rechts injektiv in ein Bild X' der Dimension 3n, H(v) hat rechts Rang3n−1. Die generische Labelprojektion auf die H-Labels hat eindimensionalen Kern Fk. Nach dem vorigen Satz P bleibt die gemeinsame Labelintersection bei dieser Projektion erhalten; der maximale reine Quadratspann verliert genau die Summe der lokalen Verluste (höchstens eins). Falls der Kern einen reinen binären Punktträger enthält, liegen alle Werte G(k) in dessen einer äußeren Linie. Sei projected P'' der Quadratspann der Bilder der vollständigen reinen V_H-Fasern. Diejenigen G in V_H,F, die k töten, bilden einen Transporterraum V' von P''. Ist B''≥6n−5, liefert S V'=H. Somit injiziert V_H/H unter G↦G(k), und bei h−n≥2 ist der Auswertungsrang mindestens zwei. Dann liegt k in keinem reinen binären Punktträger, also kein reiner Projektionsverlust.

Angenommen B*≥6n−4. Dann ist B''=B*=6n−4, die volle generische pure Kapazität. Die folgenden gewöhnlichen (nicht quadratischen) Fano-Relationen sind hier wichtig.

Schreibe die vollen H-Labelräume als core p^⊥⊕U, dim U=n−3. Seien die projizierten echten reinen Fasern L'_p von Gesamtdefizit D gegenüber diesen vollen Räumen. Ihre gemeinsame Intersection hat Dimension n−3−k_U, wobei k_U der Rang aller Defizitfunktionale auf dem gemeinsamen U ist. Dann B''=6n−4−D+k_U. Volle Kapazität bedeutet D=k_U. Wähle die auf U unabhängigen Defizitfunktionale als Koordinaten. Ein fester Label-Scherwechsel (core nach U) entfernt ihre core-Komponenten, da jede Defizitkoordinate auf U unabhängig ist. Damit ist das System aufgeteilt in:
- die sieben vollen core-Ebenen p^⊥ in F³;
- für jede freie U-Koordinate eine Kopie des binären Fano-Punktsystems mit höchstens einem fehlenden Punkt.

Die gewöhnlichen Relationen in jeder dieser Komponenten werden von Fano-Geraden erzeugt, **selbst wenn man eine beliebige einzelne Fano-Gerade verbietet**. Im core sind es die sieben Tripelrelationen, mit gemeinsamem Normalenvektor der betreffenden Geraden. Ihre einzige Relation ist die Summe aller sieben (an jedem Punkt liegen die drei Normalen in einer binären Ebene und haben genau die eine Summenrelation; Zusammenhang erzwingt gleiche Koeffizienten). Ihr Rang6 ist der ganze Kern: Eingabedimension14, Bildrang8 (sechs Offdiagonalen und zwei Diagonalunterschiede im trace-null-Raum erzeugt). Für eine U-Koordinate ist der Fano-Relationsrang4, bei einem fehlenden Punkt 3; die vier Geraden ohne den fehlenden Punkt spannen Rang3 und haben genau eine Summenrelation. Das wird zusätzlich exakt in audit.py kontrolliert. Der gewöhnliche reine Rechtsspann ist in jeder Komponente voll, also ganz X''.

Für eine solche Gerade kann die Summe ihrer echten Rechtslifte nur ein Vielfaches von k sein. Falls das Vielfache nicht null ist, müssen sämtliche G(k) in der binären Ebene dieser Fano-Geraden liegen; dies folgt durch Anwenden sämtlicher G auf die Summe der drei p-reinen Vektoren. Bei Auswertungsrang≥2 kann damit höchstens eine Fano-Gerade eine solche Relation tragen. Die übrigen Geraden erzeugen aber alle Relationen. Folglich heben sämtliche gewöhnlichen Relationen null. Es gibt eine gemeinsame F-lineare Sektion X''→X', in welcher sämtliche reinen Rechtsfasern liegen. Jede Abbildung G aus V_H erhält auf dieser Sektion die projizierten reinen Fasern. Nach Satz S (volle Kapazität) ist ihre Einschränkung eine der H-Abbildungen. Also V_H,F=H(v)⊕C(v)⊗y(v), wobei y die Sektion annulliert und C der Auswertungsraum auf k ist.

Nach Satz B ist y binär. Satz Pol schließt Auswertungsrang3 aus. Bei Rang2 fällt Satz 9, weil der volle gemeinsame Rechtsrang 3n und die einzige rank-drei-Relation genau dessen Voraussetzungen sind.

**Satz F (volle reine Kapazität):** Bei voller gemeinsamer Rechtsbreite 3n, generischer Zeilenrelation vom Rang drei und B*≥6n−4 ist h−n≤1. Dieser Satz gilt ohne IH, ohne d/e/U-Budgets und für beliebiges n≥3. Er erklärt, warum eine beinahe volle Fano-Kapazität starke Einschränkungen an die Bewegung hat. In R3h mit n=5 ergibt das **B*≥26 ist bei h=7 (oder mehr) auch unabhängig von j(ℒ) unmöglich**. Insbesondere bleibt im vollen Rechtsrang 15 und h≥7 nur B*=25.

## 3. Ein Defekt statt voller Kapazität (hergeleitet)

Nun X' von Dimension 15 (n=5), B*=25, h=7 und j(ℒ)=2. Die generische Labelprojektion hat Kern k von Dimension eins. Die Auswertung V_H/H → A auf k hat Rang s_k.

- s_k=0: Dann würde ganz V_H den nichtnulligen Kernvektor k töten, entgegen der injektiven gemeinsamen Bildkarte X'.
- s_k=1: Der Kern der Auswertung hat Dimension 6. Nach S muss gerade B''=24 und also ein reiner Projektionsverlust eins vorliegen. Dieser Fall bleibt offen; insbesondere wird k nicht einfach als eine beliebige binäre Rechteform gewählt.
- s_k=2: Kein reiner Projektionsverlust, B''=25. Sei C die zweidimensionale Bildauswertung und l deren Normalenform (zunächst über F). Wir bearbeiten diesen Fall.

### 3.1 Zwei Syzygien und die fehlende dritte

Im Labelmodul S_H ist der Annullator der projizierten reinen Quadrate genau ⟨Q_R,F⟩ mit F≠0 mod Q_R. Im Rohmodul S' ist der Annullator fünf-dimensional. Da der ursprüngliche Quadratspann ohne Dimensionsverlust projiziert, kann man drei weitere Erzeuger L_i=x_i j+Q_i wählen, welche die ganze jP₁-Komponente abbilden. Die Syzygien projizieren injektiv in die Koszulsyzygien der jP₁-Komponente: eine Syzygie im Kern wäre eine lineare Relation zwischen Q_R,F im torsionsfreien Quotienten. Das ist unmöglich (mod Q_R ist F nicht null). Der volle reine Transporter V(P) hat daher Dimension höchstens 8.

Falls diese Dimension 8 ist, heben sämtliche drei j-Koszulsyzygien. Schreibe
```
x_i L_j + x_j L_i = a_ij Q_R + b_ij F.
```
Die zyklischen Identitäten und rationale Unabhängigkeit von Q_R,F im Modul liefern x_i a_jk+x_j a_ki+x_k a_ij=0, entsprechend für b. Das gewöhnliche Koszullemma im linearen Grad gibt a_ij=x_i α_j+x_j α_i mit Konstanten α_j. Subtraktion der entsprechenden konstanten Vielfachen von Q_R,F macht die drei linken Ausdrücke zu null. Koszulheben modulo R (die auftretenden quadratischen Koeffizienten von R erfüllen wiederum die zyklische Identität) gibt L_i=x_i w im Rohmodul, w linear in den konstanten Rechtslabels und mit nichtnulliger j-Komponente. Also V(P)=H(v)⊕A⊗y. Dieser volle Transporter ist fest binär, weil er von sämtlichen reinen binären Paarblockrichtungen definiert wird. Satz B liefert das feste y. Auch wenn V_H echt kleiner ist, graphieren alle H(v) über diesem Komplement; Pol liefert höchstens zwei bewegliche Richtungen. Bei zwei Richtungen gilt wieder Satz 9. Also muss V(P)=V_H, dim=7 sein.

Wähle die äußere Basis über F so, dass l=x₂. Genau zwei Syzygien heben, entsprechend
```
x₁ L₂+x₂ L₁ = a Q_R+b F,
x₀ L₂+x₂ L₀ = a'Q_R+b'F.
```
Multiplikation mit x₀ bzw. x₁ und Addition zeigt, dass modulo l die rechte Seite null ist. Wenn R,Q_R,F dort rational unabhängig wären, wären die beiden resultierenden Koeffizienten durch l teilbar; Kürzung würde gerade die dritte Syzygie liefern. Folglich ist F modulo l rational von R,Q_R abhängig.

### 3.2 Der mögliche Ort des Defekts

Betrachte die **maximalen projizierten reinen Fasern**, also die in den generischen Labelräumen von R(p) und F(p) ausgeschnittenen Räume. Ihre Quadratprodukte spannen genau P''. Bezeichne mit D die Zahl der Fano-Punkte, an denen F(p) eine neue Bedingung auf R(p)^⊥ setzt. Auf U=F^(n−3) bezeichne k_U den Rang der entsprechenden Bedingungen. Die Quadratspannformel liefert D−k_U=1, also D≤3. Die U-Komponenten der sieben Auswertungen von F summieren sich zu null (jede homogene quadratische Form hat gerade Fano-Summe). Bei D=2 oder 3 ist daher an jedem der D Punkte die neue U-Komponente nicht null.

Aus der rationalen Abhängigkeit modulo l folgt, dass die beiden U-Komponenten der Quadrik F durch l teilbar sind. Bei D=2 ist eine nichtnullige solche Quadrik auf genau zwei binären Punkten getragen. Als Produkt zweier Linearformen hat sie fünf binäre Nullpunkte. Eine nichtbinäre Gerade enthält höchstens einen binären Punkt; also müssen beide Faktoren binär sein. Bei D=3 sind die beiden U-Quadriken unabhängig, mit gemeinsamer Nullmenge aus vier Punkten. Schreiben wir sie l L₀ und l L₁, bleiben außerhalb l höchstens ein gemeinsamer binärer Nullpunkt. Auch hier ist l binär. Auf den drei Punkten der Geraden l ist keine neue Einschränkung aktiv.

Nach einem binären Basiswechsel auf l=x₂ gilt dort R=(x₀,x₁,0), Q_R=(x₀²,x₁²,0). Der Spezialwert bei den drei binären Punkten erlaubt nur F=R·linear+c Q_R modulo l. Dies folgt durch Koeffizientenvergleich: die Randmonome in den falschen Komponenten verschwinden; die Gleichheit der beiden Komponenten bei (1,1) liefert die letzte lineare Gleichung. Daher F=l h modulo R,Q_R, mit h linear.

Bei D=1 sind beide U-Auswertungen null und damit die Quadriken selbst null (Auswertung homogener Quadriken auf sieben Punkten ist injektiv). Im core sei G=F·(R×Q_R). An den sechs nichtaktiven binären Punkten hat G mindestens eine doppelte Nullstelle: R×Q_R verschwindet dort, seine Ableitung hat Bild in p^⊥, und F(p)∥p. Am aktiven Punkt ist die Nullstelle einfach, weil die Ableitung von R×Q_R genau p^⊥ trifft. Die vier binären Geraden, die nicht durch diesen Punkt p₀ gehen, haben je drei doppelte Nullstellen; ihre Restriktion eines Quintiks ist identisch null. Sie teilen also G, und es bleibt genau ein linearer Faktor L durch p₀. Da l teilt G, gibt es zwei Möglichkeiten:
1. l ist eine der vier binären Geraden ohne p₀. Dann folgt wieder F=l h mod R,Q_R.
2. l=L durch p₀. Das ist der echte Einpunkt-Singularfall, unten getrennt behandelt.

Für einen Faktorfall F=l h kann l auch aus einem anderen Grund nur binär sein. Denn eine nichttriviale zweite lineare Zeilenrelation h≠λR vermindert den maximalen reinen Quadratspann 26 auf höchstens 23. Wenn die Koeffizienten von h außerhalb des core Rang d≥1 haben, ist an höchstens 2^(3−d)−1 binären Punkten h(p)∥R(p); der Verlust der gemeinsamen Intersection beträgt höchstens bzw. genau d für die vollen neuen Fasern. Der Nettopreis ist mindestens 7−(2^(3−d)−1)−d≥3. Wenn h nur im core liegt, ist die nichts skalare lineare Abbildung durch höchstens vier binäre Eigenpunkte gekennzeichnet (Eigenräume zerlegen sich in echte Unterräume; maximal Ebene+Gerade). Wieder ist der Preis mindestens drei. Eine nichtbinäre Gerade l würde die zweite Relation an höchstens einem binären Punkt aufheben, könnte also höchstens einen Produktgrad zurückgewinnen. B*=25 wäre unmöglich.

### 3.3 Vom Faktor zur binären Zweiermatrixebene

Arbeite im torsionsfreien Modul M'/PQ_R. Aus den zwei Gleichungen in §3.1 folgt, weil F=l h, dass x₀L₂ und x₁L₂ modulo l verschwinden. Hier ist die Kürzung zulässig: R,Q_R sind auf der Ebene l=x₂ rational unabhängig; die eindeutigen rationalen Koeffizienten einer Darstellung von L₂ in ihrem Spann haben sowohl mit x₀ als auch mit x₁ multipliziert polynomialen Wert und daher selbst keinen Nenner. Also L₂=l w, und Kürzung im torsionsfreien Modul liefert
```
L₁=x₁ w+b h,   L₀=x₀ w+b' h   (mod Q_R).
```
Setzt man dies in die beiden linearen Syzygien zurück, bekommt man, in Abbildungssprache,
```
e₀⊗y_w + c⊗y_h,     e₁⊗y_w + c'⊗y_h,    c,c'∈C=ker l.
```
Dabei ist etwa c aus den beiden x₀,x₁-Koeffizienten von b gebildet; der x₂-Anteil hebt sich auf. Eine mögliche restliche Syzygie nur auf Q_R ist null. Beide Abbildungen haben Bild in C, und die gemeinsamen rechten Formen spannen höchstens zwei Dimensionen.

Ist dieser Rechtsspann eindimensional, liegt wieder das feste Bündel vor und Satz 9 schließt es aus. Andernfalls ist V_H∩Hom(X',C) genau zweidimensional: Es enthält die zwei gezeigten Vertreter, schneidet H null, und V_H/H hat Dimension zwei. Weil l binär ist, ist dieser Raum D binär; sein gemeinsamer Zeilenspann ist ebenfalls binär. Wir erhalten eine feste 2×2-Matrixebene mit vollem gemeinsamen Zeilen- und Spaltenraum. Die sämtlichen lokalen Ränge ihrer drei Nichtnullmatrizen sind, bis auf GL₂×GL₂, genau (1,1,2), (1,2,2), (2,2,2). Der vollständige 2×2-Test in plane2.py bestätigt das (Orbitgrößen 18,9,2). Die konkrete binäre Repräsentantenwahl ist (1,8), (1,6), (6,11), Matrixbits zeilenweise.

### 3.4 Polpreis auch für eine feste Matrixebene (hergeleitet)

Schreibe H(v) als Graph über D. Die geerbte Rank-drei-Bedingung an allen nichtbinären Farben schließt dort einen Pol aus: der führende Graphkoeffizient im H(v₀)-Grenzraum liegt in D, dessen Abbildungen Rang≤2 haben. Sei an einer binären Farbe der führende Korrekturkoeffizient J∈D nicht null und die Polordnung ≥2. Bei allen Ω mit Jρ_t(v₀)≠0 liegen der linke Wert an v₀ und aus der nächsten negativen Ordnung auch sein Komplementwert in C; für Y gilt nach Division durch κ dasselbe. Projiziert man den Breite-zwei-Tensor auf A/C und evaluiert ihn an den beiden gewählten inneren Richtungen, sieht man also nur Rechtewerte in ker J. Diese spannen nicht die volle Zweierbreite. Ein Widerspruch. Die Pole sind einfach. Ihre Residuenräume liegen in D, spannen D, und die Summe ihrer Ränge als Abbildungen vom Labelraum nach D ist höchstens die geerbte minimale Indexsumme (lokaler Plückergrad einer Graphmatrix mit einfachem Pol = Rang des Residuums; Summe über alle Polstellen). Das ergibt Budget 2 für Nr.14/20 und 3 für Nr.23.

Der Breite-zwei-Volltest plane2.py projiziert die gesamte Zerlegung auf die zwei festen Rechtsformen. Er enumeriert die drei binären Polfarben und alle Residuenunterräume von D mit obiger Summe, schneidet die erlaubten Rechtspaare an jeder linken Binärmatrix und prüft den vollständigen Breite-zwei-Produktspann, nicht bloß eine Flattening-Schätzung. plane2_lift.py koppelt zusätzlich die ε Blockausnahmen, den gemeinsamen u-dimensionalen rohen Y-Quotienten und den Rang der Y-Kanäle. Für einen Dreier lautet die rohe Form an einer Farbe (a,b),(a+b+d,d),(a,d); die gemeinsame reine Rechtsrichtung ist b+d. Das Programm bildet den Blockspann über der reinen Basis und prüft das gemeinsame Budget. Weder ein abgekoppelter Farbtest noch eine Schranke für R₂(⟨3,2,11⟩) wird vorausgesetzt.

| Zeile | Polmuster nach lokalem Zieltest | nach gemeinsamem Blocktest | Typ |
|---|---:|---:|---|
| 14 | 10 | 4 | nur diagonal |
| 20 | 10 | 4 | nur diagonal |
| 23 | 16 | 10 | nur diagonal |

**Nachgerechnet:** Die Jordan- und die F₄-Ebene fallen in allen drei Zeilen. Das ist eine weitere allgemeine Modellreduktion, keine Eliminierung der ganzen Zeile.

## 4. Diagonalrest und gemeinsamer Lift (hergeleitet/nachgerechnet)

Im Diagonalfall D=⟨p⊗y₁,q⊗y₂⟩. Auf ker(y₁,y₂) hat der feste H-Bar-Raum 13 rechte Bildkoordinaten, also zwei binäre Labelrelationen R,S. Generisch gibt es eine einzige rank-drei-Relation am gesamten rechten Bild. Im gemeinsamen Kern kann der reine Quadratspann aufgrund der zweiten Relation höchstens 23 sein (§3.2); außerhalb des Kerns kommt je eine reine Richtung an p und q hinzu. B*=25 erzwingt beide Zugaben und B₀=23. Das ist die exakte, hier viel stärkere Kapazitätsgleichheit.

Der allgemeine Pencil-Test pencils.py erzeugt Paare aus sechs linearen Labelkoeffizienten modulo GL₂ der Relationen und äußeren Farbwechseln, mit markierten zwei Polpunkten. Er quotiert die gemeinsame Labelbasis über die 2-dimensionalen Relationsmarkierungen. Insgesamt 2109 Tafeln, B₀-Histogramm 19:1,20:21,21:34,22:27,23:15. Es genügen für den Diagonalrest **15** Tafeln. Die graphischen Residuen sind durch zwei bzw. drei binäre Labelzeilen beschrieben. Die mit den zwei Erweiterungskoordinaten beschriftete 2×2-Relationsmatrix muss über F Rank eins haben (nicht null, beide Spalten nicht identisch null). Ihr Determinantenpolynom muss identisch verschwinden; die resultierende primitive Relation muss Rank drei haben an jeder nichtbinären Farbe. Diese Tests sind in diag_register.py exakt polynomial.

| Preis | alle markierten Modelle | generischer Rank | Spezialfarbfilter | vollständiger lokaler Produktspann | gemeinsamer Quotient/ξ |
|---|---:|---:|---:|---:|---:|
| 2 | 57344 | 1637 | 1637 | 160 | 160 |
| 3 | 1256136 | 29400 | 28576 | 595 | 386 |

Zum letzten Schritt: diag_lift.py erzeugt für jede erlaubte binäre Linksmatrix alle Rechtspaare, welche die Polidentitäten **identisch als Polynom** erfüllen. Der durch diese Produkte erzeugte Raum muss den ganzen Brent-Zielraum enthalten. diag_coupled.py projiziert anschließend auf den gemeinsamen Rohquotienten des reinen Ziels, einschließlich des ungekürzten Δξ-Kanals. Es wird nicht je Farbe ein eigener Defektquotient gewählt. Die zulässigen Markierungen tragen einen gemeinsamen Quotientenrang ≤u. Von den 160 bleiben 54 mit Rang≤1 und 98 mit Rang≤2; die 386 weiteren sind nur für u=3 relevant.

Schließlich ist der Y-Test schärfer, wenn die ε Ausnahmen nicht nur ein abstraktes Rangbudget haben. Im Fall j(ℒ)=2 muss der wirkliche Nichtfrobenius-Anteil von ℒ von seinen beiden Syzygien getragen werden: in einem torsionsfreien Modul haben zwei linear unabhängige Elemente höchstens eine lineare Syzygie. Die ε Y-Ausnahmezeilen müssen daher den dortigen Auswertungsrang ε erreichen; gemeinsame Punkte des Dreierblocks zählen zusammen mit ihrer w-Markierung, nicht als unabhängige Zeilen. diag_y.py koppelt die wirklichen ε unabhängigen Ausnahmen mit dem Rohquotienten und verlangt zugleich Rank des Y-Kanals ≥r−j(U). Das liefert exakt:

| u | Eingabemodelle | Modelle mit Markierung | Markierungen | Kappungen |
|---|---:|---:|---:|---:|
| 1 | 54 | 42 | 576 | 0 |
| 2 | 98 | 54 | 808 | 0 |
| 3 | 546 | 144 | 320 | 0 |

Alle überlebenden Modelle liegen auf **derselben** binären Zweirelationstafel (Index 2 in der Registerwahl), R=[1,1,0], S=[2,4,8] in der Binärbitkodierung der fünf Labelkoordinaten. Die sieben maximalen P-Faserdimensionen sind [4,4,4,4,3,3,4]; gemeinsame Intersection Dimension eins. Genau eine zusätzliche lokale reine Einschränkung wird gebraucht. Die vollständigen Modelle und zugehörigen gemeinsamen Quotient-/Punktmarkierungen stehen in ref/diag-y1.jsonl bis diag-y3.jsonl. Dies sind **keine Faktorlisten**; die letzte gleichzeitige Wahl der farbmarkierten Ω und der echten reinen Produkte bleibt offen. Der zusätzliche überlappende Normalenpreis (diag_price.py, Referenzlogs) streicht in dieser Relaxation keine weiteren Markierungen; daher wird er nicht als Fortschritt gezählt.

## 5. Einpunkt-Singularfall: ein zweiter kleiner Modelltyp (hergeleitet/nachgerechnet, eingeschränkter Eingang)

Hier l=L durch p₀ in §3.2. Die maximalen projizierten Fasern an den sechs übrigen Punkten sind voll. Für den folgenden Satz verlange ich ausdrücklich, dass **auch die sechs echten projizierten reinen Punktfasern voll sind**. Ist l nichtbinär, ist das automatisch der Fall: die sechs Punkte liegen außerhalb C. Für einen reinen symmetrischen Zielvektor p²⊗η in der Projektion kann der Lift in der Rohdarstellung nur dann eine nichtreine Korrektur tragen, wenn das Bild C in der Ebene der betreffenden Auswertung liegt. Konkret in der ersten Gleichung der Syzygieauswertung: p×G(x)+u×c=0 für alle c∈C; Skalarprodukt mit p erzwingt u∥p, falls p∉C. Also liegt die Liftkoordinate selbst auf dem reinen Punkt. Bei binärem l können die beiden anderen Punkte von C aber echte zusätzliche Defizite haben. Diesen Fall lasse ich ausdrücklich offen, und verwende die folgenden Resultate nicht dafür.

Die vier gewöhnlichen Fano-Geraden ohne p₀ erzeugen alle gewöhnlichen Relationen auf den sechs vollen Fasern (core und jede U-Koordinate, wie in §2.2); da C p₀ enthält, kann keine dieser Geraden nichtnullig in k heben. Damit liegen alle sechs Fasern in einer gemeinsamen Sektion X''→X'. Ihr Rechtsspann ist ganz X''. Für die beiden U-Koordinaten ergibt die binäre Siebenpunkt-Summenrelation auch am fehlenden Punkt den echten reinen Lift (der aus den sechs anderen Punkten zusammengesetzte quadratische Zielvektor liegt im Zielspann). Die dortige echte Faser hat also Dimension drei: U plus die verbliebene core-Richtung, gemäß B*=25.

Die Einschränkung aller G∈V_H auf die Sektion liegt in einem Raum W von Dimension sechs, der die sechs vollen Fasern erhält. Diese Dimension folgt direkt aus den linearen Punktbedingungen; W/H hat Dimension eins, und der Zusatz G_* hat am fehlenden Punkt Mod-p₀-Rang zwei auf der vollen generischen Punktfaser. (Die fünf H-Labelspalten sind die Koordinatenabbildungen; G_* entsteht durch Lösen der sechs Punktbedingungen.) Nicht alle Einschränkungen können in H liegen, sonst wäre V_H ein Rank-eins-Bündel und Satz 9 griffe. Also ist der Kern der Einschränkung eine rank-one Richtung c⊗y. Hier muss c∥p₀ sein: sonst könnte die reine Faser p₀ keine k-Korrektur tragen, und wegen des Rang-zwei-Defekts von G_* wäre ihre Dimension höchstens zwei. Da V_H∩Hom(X',⟨p₀⟩) genau eindimensional ist, ist y fest binär.

Die sechs-dimensionalen eingeschränkten Räume sind über F₂(v) äquivalent zu W und können binär so normalisiert werden. Zur Deszendenz: spezialisiere eine über F₂(v) invertierbare Links-/Rechts-/Labelbasis in einer hinreichend großen endlichen Erweiterung; bei Restriktion der Skalare entstehen gleiche direkte Summen von endlich vielen Kopien der beiden binären Darstellungen des Dreipfeil-Köchers. Krull–Schmidt-Kürzung eliminiert diesen gemeinsamen Faktor. Dies ist ein rein linearer Isomorphieschritt, keine geometrische Annahme. Der Rang der Projektion von W auf A/⟨p₀⟩ ist 12; die Ergänzung kann deshalb in den außerhalb p₀ liegenden Zeilen annulliert werden. Die restliche Korrektur wird vom rank-one Kern absorbiert. In komprimierten Matrixbits erhält man so den festen gemeinsamen T-Raum
```
T=(65793,98342,86656,524288,64,8192)
```
mit sieben Labels; die sechs Zahlen sind eine Basis des binären Annullators in A*⊗F₂⁷ (drei aufeinanderfolgende Siebenbitblöcke). Die 6-Label-Vorform wird mit exceptional_t.py direkt aus den Punktbedingungen rekonstruiert. Er hat die sieben maximalen reinen Faserdimensionen [4,4,4,3,4,4,4], B*=25. Der rechte Zielraum hat Dimension 45 im vollen Außen-/Rechtsbild.

**Endtest unter dem zusätzlichen linearen Kurveneingang:** Die Annullator-2-Ebene der H-Kurve lässt sich in diesem T durch zwei lineare Markierungen beschreiben, falls ihr konstanter Kern null ist und die Minimalindizes (1,1) sind. Die Rechnung behandelt genau diesen Teil (bei u=1,2 nach den jeweiligen Gradbudgets; bei u=3 nur der lineare Teil). exceptional.cpp normiert die letzten Labelkoeffizienten auf Rank eins oder zwei, verlangt primitive erste Kurve, schreibt die generische Kofaktor-Relation und die Spurbedingung exakt in F₂[z], sowie die Bedingung ohne konstanten Kern. exceptional_aut.py findet die 19-dimensionale Endomorphismenalgebra des T, 6144 invertierbare Elemente und 10 Erzeuger. exceptional_orbit.cpp reduziert die 762624 normalisierten Markierungen durch deren Wirkung und den binären Basiswechsel der Relationsmarkierung; 1257984 Elemente im Orbitabschluss, 1012 Vertreter. Davon 64 mit konstantem Relationsgrad, 300 Grad eins, 552 Grad zwei, 96 Grad drei. Die ersten 64 sind wegen der geerbten konstanten Relationsfreiheit nicht zugelassen (theta-drei §2: die Zeilenformen des konstanten Kerns sind unabhängig). Der separat erneut getestete α-Eingang ohne sechstes Label führt weder im linearen noch im quadratischen Fall zu einer rank-drei-Relation (exceptional_omitted.cpp: 0/0). Der unabhängige Zielraumtest in exceptional_lift.py liefert 237 Modelle (117 Grad eins,120 Grad zwei); 630 direkte lokale GF256-Prüfungen bestätigen den polynomialen Filter. Die folgende Tabelle enthält die erneute gemeinsame Roh-/ξ- und Ausnahmemarkierung:

| u | geprüfte Kurven | W-Auswahlen | verworfene Unabhängigkeit | Signaturen | verbleibende Modelle |
|---|---:|---:|---:|---:|---:|
| 1 | 117 | 191511 | 165966 | 128454 | 0 |
| 2 | 237 | 69234 | 48222 | 4170690 | 0 |
| 3 | 237 | 5931 | 2844 | 19223904 | 0 |

Die implementierte Sicherheitskappung wird in keiner Zeile erreicht. Diese Aussage betrifft ausschließlich die sämtliche sechs echten vollen Punktfasern besitzenden Einpunktmodelle mit linearem Annullator. Bei binärem l durch p₀ mit zusätzlichen echten Fasereinschränkungen, oder nichtlinearer Annullatorkurve, ist die Reduktion nicht vollständig. Insbesondere wäre es falsch, diesen Zweig allein aufgrund der maximalen Faserdimensionen als leer zu melden.

## 6. Ein weiterer Anschluss an Qm und Körpergrenze

### 6.1 Qm mit maximalem linearem Syzygienraum (hergeleitet/nachgerechnet)

Bei k_H=15 hat das entsprechende Modul die Präsentation P^5/(Q) mit primitiver H-Quadrik Q, Polarrang drei (theta §1.2; übernommen). Nehme D=3 und j(ℒ)=3. In der torsionsfreien Präsentation ist dann ℒ=h₀P₁: Der Gleichheitsfall des linearen Syzygienpreises (derselbe Koszul-Gleichheitsfall wie R3h §5.1) liefert drei quadratische Vertreter F_i, deren paarweise Koszulsyzygien modulo Q null sind. Im freien Modul also x_i F_j+x_j F_i=c_ij Q mit c_ij linear. Die zyklische Summe ergibt x_i c_jk+x_j c_ki+x_k c_ij=0, somit c_ij=x_i α_j+x_j α_i für Konstanten α_i. Ersetze F_i durch F_i+α_i Q. Dann sind die Koszulgleichungen exakt null; Teilerfremdheit der Koordinaten x_i liefert F_i=x_i h₀ mit einer linearen Rechtsform h₀. Dies vermeidet einen unzulässigen Grad-null-Hebungsschluss nur aus Torsionsfreiheit. Der gleiche rohe H+-Lift gibt Satz B. Folglich h=8 unmöglich; bei h=7 sind zwei einfache Pole erzwungen. Auf ker y hat Ĥ rechte Bilddimension 14 (sonst gäbe es einen gemeinsamen Kern), mit einer festen binären Relation R vom Rang eins, zwei oder drei. Auf der Ergänzung gilt R(X)=ds. Damit die generische H-Bilddimension 15 ist, muss γ_R(v)=R(p)f+d v+R(q)g v² nicht identisch null sein.

Die einzige aktive Y-Rechtsform an p ist r=1, diejenige an q ist r=z. Die Y-Auswertung der drei h₀P₁-Generatoren kann deshalb höchstens zwei unabhängige äußere Punktwerte haben. Bei u=0 ist ℓ₀=3, unmöglich. Bei u=1,2 wird der Quotient des rohen Breite-eins-Spanns auf y exakt mit der ℓ₀=3−u großen Y-Auswertung gekoppelt. one_relation.py erzeugt die markierten Relationen und sämtliche erforderlichen lokalen Faktoren; 34 Modelle erfüllen den maximalen Zielraumtest, alle mit k_H=15. qm_pilot.py koppelt die wirklichen Y-Unterräume je aktivem Punkt und die U-Signaturen der Ω. Bei u=2 fallen alle 9344 Markierungen; bei u=1 bleiben aus 3192 genau 34 (32 mit Rang R drei, 2 Rang eins). In allen 34 sind die beiden Y-Punktunterräume voll.

Für Rang R drei gibt es noch den folgenden Quadrikschritt. Auf ker y sind die maximalen reinen Quadratfasern durch R gegeben und ihr Spann B*=26. Die Y-Zielintersection ist in diesem maximalen reinen Spann enthalten: Nach der y-Kontraktion gibt es an jedem aktiven Punkt nur eine einzige mögliche nichtnullige rechte innere Form. Die zwei inneren linken Koeffizienten eines Y-Produkts müssen dann in der Y-Zielintersection getrennt summiert null sein (ein nichtnulliger antisymmetrischer innerer 2×2-Tensor hätte Rank zwei). Beide Punkte p,q sind unabhängig. Die entsprechenden Kombinationen der Rechtslifte werden rein, da zwei lokale Y-Rechtswerte mit demselben Punkt und demselben r sich nur in reinen Labelrichtungen unterscheiden (§1.3). Somit ist P₀⊆P*. Nach der Bilanz in antigravity-m15-qm.md §1.1 gilt dim P₀=29−D=26; also Gleichheit.

Nun setze v=(1,z), w=(0,1). Kontrahiere die rechte innere Richtung in einem binären Zielvektor mit v, die linke mit w. Für Y ist ℓ_t(w) proportional zum effektiven Punkt ℓ_t(v) nach Division durch κ_t. Der resultierende äußere/rechte Zielvektor liegt somit im generischen Pfadspann, auf dem Q verschwindet. Die volle generisch invertierbare H-Karte auf X projiziert P* auf dieselbe reine Hyperbene R (Korrekturen verschwinden auf ker y). Der Annullator des 26-dimensionalen reinen Spanns in Sym² A*⊗H ist RP₁+FQ_R. Dessen gemischte Koeffizienten haben stets Rank≤2: Q_R ist rein diagonal, und die gemischten Koeffizienten von R·l sind die alternierende 3×3-Matrix zur Linearform l. Also hätte Q Polarrang≤2 statt drei. Das schließt die 32 Rang-drei-Modelle aus. qm_polar.py kontrolliert den Rang der gesamten vierdimensionalen Quadriktafel unabhängig: 2 Vektoren mit Polarrang 0, 14 mit Rang 2. Es bleiben die beiden Rang-eins-Modelle (R=[1,1,0], d=1, (f,g)=(2,1) oder (1,2)), sowie alle Qm-Zweige niedrigerer Syzygiendimension. Das ist keine Gesamtbehauptung zu einer Qm-Zeile.

### 6.2 Was körperunabhängig ist

Satz B (bis auf das jeweilige Konstantenfeld), die einfachen Polordnungen unter der angegebenen Brent- und Rangbedingung, die syzygische Identifikation S und der Ansatz der reinen Kapazität verwenden hauptsächlich lineare Algebra über Polynomringen. Die binäre Fano-Kapazitätsformel und insbesondere der Ausschluss von drei Polen mittels eindeutiger rechter/ linker Faktorpaarung sind **spezifisch für F₂**. Der Test field_probe.py illustriert die präzise Grenze: Das lokale Modell mit drei unabhängigen Pole-Richtungen besitzt über F₂ genau drei Produkttypen, Produktspann 3 und mit Ziel zusammen Rank5. Über F₃ (12 Typen) und F₅ (48 Typen) spannen die zulässigen Typen bereits den ganzen Breite-eins-Zielraum (Rank6); sechs explizite Produkte genügen. Das sind keine vollständigen kleinen Verfahren in den höheren Körpern, aber ein exaktes Gegenmodell zur Übertragung des lokalen binären Dreipolarguments.

## 7. Restregister, Priorität und Reproduktion

| Rest | fehlender Schritt |
|---|---|
| R3h Nr.14/20/23, h≤6 | hier nicht neu bearbeitet; vorheriges Mehrkanalregister gilt weiter |
| h=7,j(ℒ)=2,m'=14 | ohne (4) die Kapazitäten 22,23; Satz S allein liefert dort keinen Widerspruch |
| h=7,j(ℒ)=2,m'=15,B*=25, s_k=1 | reine Verlustlinie exakt heben; dort B''=24 und ein weiterer Transporter im projizierten Raum |
| h=7,j(ℒ)=2,m'=15,B*=25,s_k=2, Faktorfall | nur Diagonalebene, eine einzige Q-Tafel und die in §4 vollständig gelisteten Markierungen; tatsächliche Ω-/Y-Produkte im selben Quotienten realisieren oder ausschließen |
| echter Einpunkt-Singularfall | lineare Kurve bei sechs echten vollen Punktfasern fällt (§5); übrig: zusätzliche echte Faserdefizite auf der binären Defektlinie, sowie nichtlineare Annullatorkurve |
| Qm, D=3,j(ℒ)=3 | zwei Rang-eins-Modelle bei u=1, h=7; h≤6 und kleinere Syzygiendimension nicht damit behandelt |

**Vermutet (nächster Angriff, kein Eingang):** Die stärkste allgemeine Erweiterung wäre ein Preis für den exakt einen fehlenden reinen Quadratgrad in Satz F, auch wenn der Bildrang der Kernauswertung eins ist. Dann bliebe ein kleiner, körperunabhängig definierbarer Typ von Abbildungsräumen statt tausender einzelner Kurven. Bei Rang zwei ist die Diagonal-Tafel sehr spezifisch; der letzte gemeinsame Farbquotient könnte dort auf einen strukturellen gewöhnlichen Fano-Relationspreis zurückgeführt werden. Für andere Breiten sind B, Pol, 9 und S/F unmittelbar neue Werkzeuge; gerade der Maximalsyzygienfall sollte überall zuerst auf Bündel und Pole geprüft werden, bevor ein T-Register erzeugt wird.

**Reproduzierbarkeit (nachgerechnet).** Das ZIP enthält POSIX-run.sh als Gesamtstart (Python 3, C++17, maximal zwei Prozesse); run-main.sh, run-exceptional.sh und run-audits.sh lassen sich auch separat ausführen. Die Registerläufe vergleichen die vollständigen kanonisch sortierten JSONL-Register per SHA256 oder die exakten Referenzen. Getrennte vollständige Wiederholungen mit PYTHONSAFEPATH=1: Hauptlauf 429.895 Sekunden, Einpunktlauf 533.274 Sekunden, Zusatzaudits 2.574 Sekunden, jeweils Rückgabecode 0 und Referenzvergleich. Der gemeinsame POSIX-Start ruft diese drei unverändert nacheinander auf (zusammen etwa 16 Minuten). Die Referenzen sind einschließlich überlebender Modelle enthalten. Der Prüfer für die lokalen Gleichungen verwendet unabhängige GF256-Auswertungen; die bewusst entfernte lokale Basis wird in independent.py und audit.py erkannt. field_probe.py dient zusätzlich als echte Gegenprobe gegen die Verallgemeinerung des Dreipolarguments. Kein numerisches Toleranzkriterium. In keinem der endlichen Tests der Tafel wurde die Sicherheitskappung erreicht. Es handelt sich nicht um eine Lean-Abnahme und nicht um einen Ausschluss des gesamten 74ers.

**Was sich ergibt.** (1) Die strukturelle Neuheit ist der feste Rank-eins-Zusatz mit höchstens zwei Polen, der beliebig viele Labeldimensionen auf neun rechte Koordinaten zurückführt. (2) Die reine Fano-Kapazität ist eine Syzygienzahl des ganzen Transporterraums; volle Kapazität erzwingt im vollen rechten Bild fast schon Konstanz. (3) Der bisher unbeschränkte Mehrkanalzweig wird im Ein-Defekt-Faktorfall auf eine binäre 2×2-Matrixebene reduziert; die verbleibenden Fälle sind konkreter und zugleich breitenübergreifend formuliert. Der vollständige m=15-Ausschluss ist weiterhin offen.
