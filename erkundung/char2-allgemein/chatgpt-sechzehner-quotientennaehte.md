Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: Quotientennähte auf 22 Restgeraden und ein dualer Normalenpreis

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Außerhalb der Stufen. Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), main, nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean ausstehend.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz Q: Rechts-Einlinienquotient mit Produktkern genau drei Zielrichtungen und höchstens einem neuen gesättigten Labelgenerator kann den Sechzehnersatz nicht verletzen | H/N | beliebig viele unabhängig binär geeichte 79er-Kopien; beliebige Rekonstruktion innerhalb des vollständigen projizierten Produktspanns |
| Satz P4: alle Einlinienquotienten mit vierdimensionalem Produktkern stabil | H/N | beliebig viele solcher Kopien, auch kopienübergreifende Rechtsgeraden |
| Satz Q2: 65.513 von 65.535 möglichen binären Rechts-Einlinienquotienten eines 79ers vollständig geprüft; nur 22 Restgeraden | H/N | Zielrank 74 bei m=15, **beliebige** neue Wahl der Produkte innerhalb des projizierten Produktspanns, nicht nur alte Produktbasis |
| Satz NM: normaler Momentraum von Λ injektiv, sofern höchstens eine Y-Klasse Defekt hat, sonst exakter Obstruktionspreis | H/N | alle Breiten, unabhängige Produkte; allgemeine σ₃-Lagen |
| Satz YN: gemeinsamer Normalenmoment im vierfachen Ω/Y-Schnitt bis auf expliziten Fehler | H/N | alle Breiten und Defektprofile |
| Duale quadratische Ausgabeform; polarer Transport auf C; echte Gegenprobe gegen allgemeine Normaleninjektivität | H/N | alle gültigen maskierten Λ-Kanäle; Gegenprobe m=4,r=48, kein Minimalverfahren |
| Allgemeiner Sechzehnersatz | V | bleibt offen |

Im Vergleich zum vorigen Bericht: Die dortige Einlinien-Erweiterung betraf den Produktspann bei *unveränderter* Rechtsbreite. Hier wird die Rechtsbreite selbst um eins gesenkt. Das ist der eigentliche aggressive Konstruktionsversuch Richtung 74er. Die große Mehrheit der Rechtsgeraden fällt nicht durch Brute Force, sondern durch ein Output-Dichteargument. Der Normalenpreis NM/YN ist dagegen ein Baustein für den allgemeinen Untergrenzenbeweis, nicht auf 79er zugeschnitten.

## 1. Faktorisierter Rechtsquotient [H]

Alle Rechnungen zunächst über F₂. Schreibe E=F₂³⊗X, X=F₂^m, R=Spann der A⊗B-Produkte im Raum F₂⁶⊗(X⊕X), T⊂R der Brent-Zielspann τ(E). Ausgang: der 79er oder eine direkte Summe von Kopien, mit den im Produktspannbericht zugelassenen unabhängigen binären Links- und invertierbaren Rechts-Eichungen. Der Ausgangsproduktspann ist vollständig nach den 63 A-Labels gesättigt; seine Produktbasis ist direkt nach Labels; die Ausgabefaktoren C_a sind je Label unabhängig (Z0 aus Runde IX). Der Output-Dichtebeleg Z2 (Runde IX, im Prüfer wiedergegeben) gilt auch für Summen von Blöcken:

    s(H)=Σ_a dim(C_a∩H) ≤ dim H für dim H≤2,
    s(H)≤dim H+1 für dim H=3,4.

Wähle eine nichtnullige Rechtsgerade Kv, bilde den Quotienten X/Kv. Der Quotientenproduktspann heißt R̄. Er enthält die Zielscheiben T̄ der kleineren Multiplikation. Die Frage ist, ob T̄ schon durch weniger Produkte innerhalb von R̄ erzeugt werden kann, auch wenn diese nicht Projektionen der ursprünglichen Produkte sind.

### 1.1 Nur ein fester 12-Koordinatenraum hängt an der Rechtsgeraden

Definiere den skalaren Musterraum

    K(v)={w∈F₂¹² : w⊗v∈R}.

Die 12 Koordinaten ordnen sich als 6×2-Matrix. Er enthält stets den festen dreidimensionalen Zielmusterraum T₀, erzeugt von den drei skalaren τ_{e_i}. Alle nichtnulligen Elemente von T₀ haben Rang2 als Links-Rechts-Matrix. Schreibe d=dim K(v); dann dim R̄=r−d.

Für ein Linkslabel a≠0 sei π_a die Projektion F₂⁶→F₂⁶/<a>. Im zehn-dimensionalen Musterraum der Quotienten-Linkskoordinaten setze

    U_a(v)={w∈F₂¹⁰ : w⊗v∈(π_a⊗id)(R)}.

Er enthält π_a K(v), insbesondere π_a T₀ von Dimension3. Der Schritt von alten projizierten Labelprodukten zu **vollständig gesättigten** projizierten Labelprodukten hat Zusatzdimension

    e_a = dim U_a(v)−dim π_a K(v).

Begründung: Ein Element des gesättigten projizierten Labels besitzt einen Vertreter r∈R, dessen π_a-Bild ein Muster w⊗v ist. Dasselbe Element besitzt schon einen Vertreter im alten Labelraum genau dann, wenn dieses Muster durch ein Element des Schnittes R∩(F₂⁶⊗F₂²⊗Kv) beseitigt werden kann. Dieser Schnitt entspricht K(v). Die Zuordnung modulo K(v) liefert genau den angegebenen isomorphen Quotienten. Die Anzahl verlorener alter Labeldimensionen ist k_a=dim(K(v)∩(a⊗F₂²)), also dim π_aK(v)=d−k_a.

Insbesondere für d=3 gilt K(v)=T₀, k_a=0. Dann bleiben alle alten Labeldimensionen erhalten und die Zahl zusätzlicher gesättigter Labelgeneratoren ist

    g(v)=Σ_a (dim U_a(v)−3).

### 1.2 Alle Ausnahmegeraden in kleinen Musterkernen

Für jedes a ist π_a T₀ dreidimensional. Wähle die 127 nichtnulligen Quotientenmuster w modulo π_aT₀. Für jedes der 63·127=8001 Muster bestimme den linearen Raum

    X_{a,w}={v∈X : w⊗v∈(π_a⊗id)(R)}.

Das ist eine gewöhnliche Kernrechnung mit m Spalten. Außerhalb der Vereinigung dieser Kerne gilt bei d=3 automatisch g(v)=0. Innerhalb der Vereinigung bestimmt die Menge der an v zutreffenden Muster je Label den ganzen Raum U_a(v)/π_aT₀. Das Verfahren ist vollständig und durch lineare Muster, nicht durch Versuch von Feldvektoren, begründet.

Die Methode passt besonders für direkte Summen: bei v=(v_i) und unabhängigen binären Eichungen in den Blöcken gilt

    K(v)=∩_{i:v_i≠0} K_i(v_i),
    U_a(v)=∩_{i:v_i≠0} U_{a,i}(v_i).

Es handelt sich um Schnitte in den festen Räumen der Dimension12 bzw.10, mit der entsprechenden binären Eichung der Muster. Gerade die kopienübergreifenden Geraden benötigen daher keine neue rechtsbreitenabhängige Suche.

## 2. Satz Q: d=3 und g≤1 [H]

Wegen d=3 ist der Kern der Projektion R→R̄ genau τ(F₂³⊗Kv). Keine einzige alte Labeldimension geht verloren. Die Zielscheiben von R̄ sind T/T_v mit T_v=τ(F₂³⊗Kv). Wähle die zusätzlichen g gesättigten Labelgeneratoren und drücke sie in den alten projizierten Produkten aus. Jede mögliche lineare Zielhebung ins direkte Produktparameterregister setzt sich aus

- einer Hebung s:T/T_v→T (d.h. einer beliebigen Komplementwahl zu T_v),
- und einer Abbildung W:T/T_v→F₂^g entlang der g zusätzlichen Parameterrelationen

zusammen. Das folgt wie EX aus der eindeutigen alten Produktbasis und dem exakt dreidimensionalen alten Projektionskern. Die neue Zielkoeffizientenmatrix am Label a besteht aus den alten C_a-Zeilen, eingeschränkt auf die gewählte Sektion s und mit den W-Zeilen korrigiert, sowie neuen W-Zeilen an diesem Label. Die Summe der Labelränge ist genau die Länge nach innerlabelweisem Zusammenfassen.

Sei H₀ die Annullatorfläche der Sektion (Dimension3), H₁ der Zeilenspann von W in (T/T_v)*, eingebettet in T*, h₁=dim H₁. Die beiden Räume sind direkt. Setze H=H₀⊕H₁. Modulo H₁ gehen pro Label höchstens dim(C_a∩H) alte Rangrichtungen verloren. Die zusätzlichen Zeilen haben in Summe mindestens Rang h₁. Damit

    r̄ ≥ r−s(H)+h₁.                                  (Q)

Für g≤1 ist h₁≤1, dim H≤4, also Z2: s(H)≤dim H+1=4+h₁. Folglich r̄≥r−4. Bei beliebig vielen 79er-Kopien der Breite16n ist die neue Breite16n−1 und die ganzzahlige Sechzehner-Schranke genau79n−4. Die Behauptung gilt für alle möglichen Zielhebungen, nicht nur für eine Auswahl unabhängiger alter Produkte.

**Praktische Mehrkopien-Folgerung:** Hat die Rechtsgerade einen bestimmten nichtnulligen Blockanteil mit d=3 und g≤1, so muss der gesamte Schnitt ebenfalls d=3,g≤1 haben. Denn die obigen Musterraum-Schnitte können g nicht vergrößern. Auch ein großer quer durch beliebig viele Blöcke laufender Quotient ist damit erfasst.

## 3. Satz P4: d=4, beliebig viele Kopien [H/N]

Der vollständige skalare Rangtest am 79er liefert d=3 oder4, niemals größer. Es gibt genau 81 der 65.535 binären Rechtsgeraden mit d=4. Für alle diese gilt nach exakter Sättigung:

- K(v) hat genau zwei nichtnullige Rang-eins-Muster, an zwei verschiedenen Labels.
- Ihr Spann U₀ besitzt Dimension2; U₀∩T₀ besitzt Dimension1.
- U_a(v)=π_aK(v) für alle 63 Labels, d.h. kein neuer Labelgenerator entsteht.

Die beiden Rang-eins-Muster bilden eine skalare Rang-zwei-Zielscheibe τ_{P}; sie haben dieselbe äußere Punktrichtung P und verschiedene nichtnullige innere Farben, jeweils mit dualen rechten inneren Vektoren. Die möglichen K(v) sind somit unter binärer Eichung in den 21 Modellen (sieben Punkte, drei ungeordnete innere Basenmodi). Das wird unabhängig als Musterrechnung geprüft.

Für eine gemischte Rechtsgerade mit d=4 müssen sämtliche nichtnulligen Blockanteile im d=4-Fall liegen; ihre vierdimensionalen K_i müssen identisch sein. Daher sind auch ihre beiden Rang-eins-Muster identisch. U_a(v) ist wieder exakt π_aK(v) nach Schnittbildung. Folglich gibt es in R genau zwei unabhängige Rang-eins-Generatoren, die sich bei der Projektion verlieren, und keine zusätzliche Sättigung. Man kann die alte Produktbasis je Label so umbasieren, dass die beiden Nullgeneratoren explizit Basisvektoren sind. Die Output-Labelräume C_a bleiben dabei unverändert, und die Z2-Dichte gilt weiterhin. Nach Entfernung dieser Nullgeneratoren verbleiben insgesamt r−2 Parameterzeilen. Ihre Ausgabefunktionale annihilieren die eine Zielgerade T_v∩U₀; denn deren Darstellung verwendet nur die entfernten zwei Basisvektoren.

Der Projektionskern K(v) wird von T_v und U₀ erzeugt (Dimension3+2−1=4). Die verbleibende Zielhebungsfreiheit hat deshalb nur noch zwei Zielrichtungen im Quotienten T/(T_v∩U₀), keine zusätzliche Generatorrichtung. Jede Sektion ist von einem annihilierenden zweidimensionalen Raum H′ von Ausgabelinearfaktoren bestimmt (eingebettet in T*). Die Verlustsumme beim Einschränken ist höchstens s(H′)≤2, da die je Label verbliebenen Ausgaberäume Unterräume der alten C_a sind. Also ist jede Länge mindestens r−2−2=r−4. Damit fällt nicht nur jede der 81 einzelnen Geraden, sondern die gesamte p4-Kopienklasse.

Zusatzprüfung der 21 skalaren Modelle: Bei gemischten **verschiedenen** p4-Mustern ist d=3. Für zwei verschiedene Modelle ergeben die 210 Paarlagen die Verteilung g=0 (21), g=1 (126), g=2 (63). Weitere Blockanteile können g nur absenken. Damit ist eine breite Mischklasse ebenfalls durch Q gesperrt; für g=2 bleibt der allgemeine Mehrkopienfall offen.

## 4. Q2: sämtliche g=2-Geraden des Einzel-79ers [H/N]

Hier ist ein neues Ausgabedichtefenster nötig, nicht ein größerer einfacher Positionskatalog.

### 4.1 Z5: Output-Dichte bis Dimension5

Über F₂ gilt für den 79er und auch seine direkten Kopiensummen

    **s(H)≤7 bei dim H≤5.**

Herleitung aus Z2 und der Dreier-Direktheit der C_a: Angenommen, acht per Label unabhängig ausgewählte Ausgabereihen liegen in einem 5-Raum. Ihr Relationsraum enthält eine dreidimensionale binäre Untergruppe. Jeder ihrer nichtnulligen Koeffizientenvektoren hat Gewicht mindestens4 (wegen der Dreier-Direktheit und der innerhalb der Labels unabhängigen Auswahl). Jede zweidimensionale Untergruppe hat Trägergröße mindestens7: andernfalls hätten die höchstens sechs auf ihrem Träger ausgewählten Reihen Rang höchstens vier und verletzten Z2 (bei kleinerem Träger sogar die kleineren Z2-Fenster). Nun besitzen die sieben nichtnulligen Elemente der dreidimensionalen Untergruppe Gewichtssumme höchstens4·8=32, da auf jeder der acht Koordinaten entweder genau vier der sieben Elemente oder keines nichtnullig sind. Also gibt es mindestens drei Gewicht-4-Elemente. Zwei davon haben wegen der obigen Trägervorschrift Schnitt höchstens eins; ihr Summengewicht ist somit mindestens6. Drei Gewicht-4-Elemente sind deswegen unabhängig, ihre Trägervereinigung hat aber mindestens9 Elemente. Widerspruch. Das beweist Z5. Für direkte Summen alternativ auch per Dimensionsfiltration wie Z2. Die Schlussfolgerung benutzt hier wesentlich F₂, nicht beliebige Körpererweiterungen.

### 4.2 Vollständige kleine Liste dichter fünfdimensionaler Ausgaberäume

Falls in Q bei g=2 eine Verbesserung auf 74 möglich wäre, muss h₁=2 gelten (sonst Q). Dann dim H=5 und s(H)≥7, also nach Z5 exakt7. Alle solche H des Einzel-79ers werden wie folgt erzeugt. Wähle sieben per Label unabhängige Reihen im Raum; sie besitzen genau zwei unabhängige Relationen, deren Träger zusammen alle sieben Positionen trifft, da Trägergröße mindestens7. Ihre drei nichtnulligen Gewichtszahlen summieren sich deshalb zu14, jede ist mindestens4. Genau die Typen (4,4,6) und (4,5,5) bleiben.

- Typ (4,4,6): zwei Viererrelationen treffen sich in genau einer ausgewählten Reihe.
- Typ (4,5,5): drei disjunkte Teilmengen von Größen 2,2,3 haben denselben Vektorsummenwert.

Alle Viererrelationen entstehen aus den gleichen Summen zweier verschiedener Labelpaare (höchstens zwei Darstellungen pro Summenwert, nach IX geprüft). Den zweiten Typ findet man ebenfalls über Paarsummen, ergänzt um einen dritten Vektor; eine Dreiergruppe aus nur einem Label wäre mit der Dreier-Direktheit unverträglich, daher werden die benötigten gemischten Paare nicht ausgelassen. Bei jeder Auswahl wird die Unabhängigkeit innerhalb jedes Labels überprüft. Es ergeben sich 145 verschiedene dichte 5-Räume. Dies ist eine vollständige Liste für die erforderliche Gleichheitslage, nicht die Liste aller 5-Räume in F₂⁴⁸.

### 4.3 Kleiner linearer Test pro Kandidat

Sei J=T_v, Z_v=J^⊥ im Zieldual und H ein dichter 5-Raum. H muss auf J Rang3 besitzen; H∩Z_v = H₁ hat dann Dimension2. Wähle eine Basis von H₁; die beiden neuen Generatorzeilen W₁,W₂ sind ein geordnetes Paar unabhängiger Vektoren in H₁ (sechs Möglichkeiten). Eine Komplementwahl H₀⊂H wird durch drei Vektoren h_i mit h_i|_J=e_i^* beschrieben; alle weiteren Möglichkeiten erhält man durch Addieren jeweils zweier H₁-Basiskoeffizienten. Also sechs binäre Parameter.

Für jedes Label a und jede Basiszeile α∈C_a∩H berechne die alte Labelbasis-Koordinatenliste und die beiden Korrekturkoeffizienten d_{a,i}(α) aus der Darstellung der neuen Generatoren in den alten projizierten Produkten. Der alte Zielkoeffizient nach Sektion und Korrektur ist

    α + Σ_j α(τ_{e_j⊗v}) h_j + Σ_i d_{a,i}(α) W_i ∈ H₁.

Bei equality in Q muss dieser Vektor im Spann derjenigen zusätzlichen W_i liegen, die am **selben** Label a eingeführt wurden. Denn die Rangprojektion modulo H₁ zählt d_a−dim(C_a∩H), und jede weitere H₁-Dimension oberhalb der neuen Generatorzeilen würde die Untergrenze r−7+2=74 überschreiten. Umgekehrt, wenn alle diese Bedingungen halten, liefert die entsprechende Hebung genau74 Produkte nach Labelrangminimierung. Es handelt sich somit um eine genaue Entscheidung des Gleichheitsrests, durch lineare Gleichungen in sechs Unbekannten, keine Stichprobe.

Die vollständige Rechnung sämtlicher 759 g=2-Geraden liefert 185.832 unvereinbare lineare Systeme; zusätzlich 79.083 Fälle (Gerade, H) mit Restriktionsrang unter drei. Kein Kandidat. Damit fällt auch dieser gesamte Einlinienbereich des Einzel-79ers.

### 4.4 Rechenstand der gesamten Einlinienfamilie [N]

| Produktkern / neue Sättigung | Zahl Geraden | Ergebnis |
|---|---:|---|
| d=3,g=0 | 62.969 | ausgeschlossen durch Q |
| d=3,g=1 | 1.704 | ausgeschlossen durch Q |
| d=3,g=2 | 759 | ausgeschlossen durch Z5 und genaue lineare Kandidatenprüfung |
| d=3,g=3 | 12 | offen |
| d=3,g=4 | 10 | offen |
| d=4 | 81 | ausgeschlossen durch P4; auch je vollständige 2-Kanal-Optimierung liefert 75 |

Summe: **65.513 von 65.535 Geraden** innerhalb dieses Konstruktionsmodells. Die 22 offenen Geraden besitzen die folgende Binärmaskenkodierung im unveränderten s0.json-Rechtskoordinatensystem:

- g=3: 10,106,1674,1770,2179,2275,3587,3683,5120,5888,54272,55040.
- g=4: 18,62,4480,9216,31744,33283,42499,42513,52099,55811.

Der größte neu zulässige Parameterraum hat Dimension d+g=7. Auf allen 22 Geraden ist ein heuristischer Koordinatenwechsel mit 100 Neustarts pro Gerade gelaufen. Ergebnis: drei 75er aus g=3, sonst 76er; kein 74er gefunden. Das ist ausdrücklich keine Vollständigkeitsentscheidung. Anders als bei g=2 sind H-Räume der Dimension6,7 mit größerer Dichte möglich. Die nächste endliche Entscheidung kann auf diesen 22 Resten ansetzen (affine Nebenprogrammatik für die gemeinsamen 6/7 Parameterkanäle). Auch wenn sie alle fielen, blieben allgemeine Rank-74-Verfahren außerhalb dieser Quotientenklasse offen.

## 5. NM und YN: Neue allgemeine Normalenpreise [H]

Jetzt kein Kopienmodell. Sei ein beliebiges binäres Verfahren mit unabhängigen A⊗B-Produkten gegeben. Bezeichnungen wie im letzten Bericht: Ω, Y_c, Λ (volle Punkt-Farb-Gruppenrelationen), b=dimΛ, σ₃,c, V_path, und H_{P,c}(λ)=Σ_{t∈(P,c)} λ_t x_{t,d} für d≠c. Die beiden möglichen d ergeben denselben Wert. Für λ∈Λ definiere

    ℳ(λ)=Σ_{t∈Ω} λ_t n_t⊗B_t ∈ F₂³⊗(X⊕X),  n_t=P_{t,0}×P_{t,1}.

### 5.1 Identität und Verlustpreis NM

Aus den Gruppenrelationen (sum_{t:P_{t,c}=P}lambda_t x_{t,c}=0) folgt zunächst (sum_P H_{P,c}=0). Für zwei verschiedene Farben gilt (beispielsweise c=1,2):

    H_{P,1}+H_{P,2} = Σ_{t:n_t·P=1} λ_t x_{t,0}.

Denn unter n_t·P=0 ist P einer der drei Rahmenpunkte; der Gruppenanteil für Farbe0 verschwindet, die übrigen sind die beiden linken Summanden. Die Summe aller λ_t x_{t,0} verschwindet ebenfalls. Analog für die anderen Farbpaarungen. Insbesondere

    ℳ(λ)=0 genau dann, wenn H_{P,c}(λ) für jedes P von c unabhängig ist.

Sei W=ker(ℳ|Λ), w=dim W. Schreibe H_P für das gemeinsame Bild von W am Punkt P, t_P=dim H_P, J=Σ_P H_P, j=dim J, t_sum=Σ_P t_P.

Beim Einzelmaskenlift an (P,c) aus Runde VII ist die Y-Ergänzungshürde eine Abbildung in V^(c)/V_{Y_c}, Dimension σ₃,c. Deshalb besitzt der wirkliche Zielwertteil, der aus W an dieser Box ergänzt werden kann, Dimension mindestens t_P−σ₃,c. Alle drei dabei erhaltenen Zielwerträume am **selben P** sind in direkter Summe, weil die Ω-Boxträger verschiedenfarbig am selben P disjunkt sind (jeder Ω-Rahmen hat P höchstens einmal) und die drei Y-Klassen ebenfalls disjunkt sind. Die Zielkoeffizienten sind eindeutig. Alle liegen aber in P⊗H_P, Dimension t_P. Also

    3t_P−σ₃ ≤ t_P,   t_P ≤ floor(σ₃/2).
    t_P ≤ σ₃,c+σ₃,d für jedes c≠d.

Setze (u=min(lfloorsigma_3/2floor,min_{c
e d}(sigma_{3,c}+sigma_{3,d}))). Die Abbildung λ↦(H_P(λ))_P ist injektiv auf W, weil der tatsächliche Ω-only-Zielwert (N(λ)=Σ_P P⊗H_P(λ)) schon injektiv ist. Die Werte summieren sich rechts zu null. Daher w≤t_sum−j. Andererseits w≤3j, da der Zielwert in V⊗J liegt. Also (4w/3≤t_sum≤7u). Damit

    **dim ker ℳ|Λ ≤ floor(21u/4) ≤ floor(21σ₃/8).**       (NM)

Das schließt insbesondere bei σ₃≤1 jede Normalenmoment-Nullrelation aus; ebenso falls höchstens eine Y-Klasse Defekt hat, selbst bei beliebigem Betrag dieses Defekts. Der Beleg verwendet die tatsächlichen C-Koeffizienten und nicht nur die abstrakte Gruppenanordnung. Ein Rang-109-Datensatz mit σ₃=1 erfüllt genau diesen Fall.

### 5.2 YN: gemeinsamer Y/Ω-Normalenraum

Für jede Y-Klasse c, mit gemeinsamem nichtnulligen linkem Punkt P_t und gesamtem rechten B-Faktor, definiere

    E_c = Σ_{t∈Y_c} P_t^⊥⊗K B_t ⊂ V⊗(X⊕X).

Es gibt kanonische lineare Erweiterungen E'_c⊇E_c mit dim E'_c−dim E_c≤3σ₃,c:

Ein Pfadtupel in V^(c) hat die c-Komponente null. Die anderen zwei Farbspuren werden so linear umgerechnet, dass für einen tatsächlichen Y_c-Term das Bild P_t⊗B_t entsteht. Mit der B-Reihenfolge (y,x) lauten diese Abbildungen für c=0,1,2 auf (d₀,d₁,d₂) entsprechend (d₁,d₁+d₂), (d₀+d₂,d₀), (d₁,d₀). Dann wende alle drei linearen Kreuzprodukte mit den drei Standardbasisvektoren auf die P-Koordinate an. Der Spann der Bilder von V^(c) ist E′_c; auf V_{Y_c} ergeben sich genau E_c. Der dimensionsmäßige Zusatz ist höchstens 3σ₃,c.

Für jede λ-Boxmaske (P,c) liegt ihre Pfadauswertung in V^(c). Wende dieselbe Umrechnung und **Kreuzprodukt mit P** an. An jedem Ω-Term dieser Box ergibt dies genau n_t⊗B_t: P×P_d=P×P_f=n_t in Charakteristik2, und die beiden rechten Werte summieren sich zum dritten. Summe über alle Boxen in Farbe c liefert ℳ(λ). Daher gilt ohne irgendeine individuelle Ergänzbarkeit

    **ℳ(Λ)⊂E'_0∩E'_1∩E'_2,**
    **dim((ℳ(Λ)+E_c)/E_c)≤3σ₃,c.**                       (YN)

Insbesondere besitzt der wahre Vierfachschnitt der drei Y-Normalenräume mit dem Ω-Normalenmomentraum Dimension mindestens b−floor(21u/4)−3σ₃. Die Aussage kann im allgemeinen Angriff als konkreter Test an den Y- und Ω-Rechtswerten benutzt werden. Sie ist keine neue unbedingte Steigungszahl.

## 6. Dualquadratik und Polarisierung [H/N]

Für jede λ∈Λ kann jedes H_{P,c}(λ) (mit H_{0,c}=0) auf F₂³ als vektorwertiges Polynom dargestellt werden. Seine kubische Koeffizientenrichtung ist null, da Σ_P H=0. Der tatsächlich dargestellte Ω-only-Zielwert N(λ) = Σ_P P⊗H_{P,c} bestimmt die drei gemeinsamen quadratischen Koeffizienten: der Koeffizient von P_iP_j (i≠j) ist diejenige Rechtszeile von N, deren Index nicht i oder j ist. Also ergibt sich die genaue Form

    H_{P,c}=L_c P + Σ_{i<j} P_iP_j · N_{k(i,j)}.

Die Differenzen L_c−L_d sind die linearen M_{cd} aus Abschnitt 5. Für λ, bei der sämtliche Einzelmasken tatsächlich durch Y_c ergänzt werden können, kann man die **echten Ausgabefaktoren** polarisieren. Der Raum solcher λ hat Kodimension höchstens6σ₃ in Λ: je Farbe summieren sich die sieben Maskenobstruktionen zu null (λ selbst ist relationserzeugend), es genügen also sechs pro Farbe.

Für eine Ausgabe C_t∈V*⊗X* definiere Φ_λ(C_t) als 3×2-Matrix mit Spalten die alternierenden Kreuzvektoren der 3×3-Matrizen C_t(M₀₁+M₀₂), C_tM₀₂. Konkret ist der dritte Eintrag des Kreuzvektors (C_1·M_2+C_2·M_1) etc. Für t∈Ω folgt aus dem wahren Zielkoeffizienten (lambda_t mathbf1_{P=P_{t,c}}) beim Einzelmaskenlift durch Polarisierung:

    Φ_λ(C_t)=λ_t A_t.

Denn die Summe zweier Punktindikatoren auf verschiedenen nichtnulligen Punkten p,q ist ((1+n·P)(ell·P)), n=p×q, und ℓ(p)=ℓ(q)=1. Ihr Polarvektor ist p+q. Bei t∈Y_c sind die beiden anderen Farbsummen identisch null; damit hat Φ_λ(C_t) die gleiche innere Rang-eins-Richtung wie A_t, d.h. A_t=P_tψ_t^T, Φ_λ(C_t)=D_{t,λ}ψ_t^T. Die äußere Richtung D_{t,λ} muss **nicht** P_t sein.

Ein weiteres exaktes Bindeglied an die echten C-Faktoren ist

    Σ_{t∈Y_c}(P_t×D_{t,λ})⊗B_t = ℳ(λ)    für jedes c.

Begründung: Wende Φ_λ an die Ausgabeseite der Brent-Gleichung an, und bilde das äußere Kreuzprodukt der beiden linksseitigen V-Punkte. Für jeden Zielbasisvektor wird die Summe Σ_i e_i×(e_i×z)=0, weshalb die kontrahierte Zielseite verschwindet. Mit den beiden gleichen inneren Indizes fallen Ω-Terme weg; dadurch sind die drei Y-Summen gleich. Mit verschiedenen inneren Indizes liefert Ω genau ℳ(λ), und gerade eine Y-Klasse hat beide inneren Koordinaten ungleich null. Das bestimmt die gemeinsame Summe. Die bitgenaue Prüfung verifiziert dies für alle gültigen Basis-Kanäle auf den nachstehenden Kontrollalgorithmen.

Diese Form macht deutlich, warum man mit einer pauschalen dualen Außen-Ausrichtung der Y-Terme nicht weiterkommt. Sie erlaubt vielmehr, die ungerichteten Y-Normalenanteile gezielt aus den tatsächlichen C-Faktoren zu berechnen.

## 7. Kontrollen und Grenze [N/V]

| m/r | b | Rang ℳ | σ₃ | gültige volle Polar-Kanäle |
|---|---:|---:|---:|---:|
|16/79|2|2|0|2|
|17/84|2|2|0|2|
|18/89|2|2|0|2|
|22/109|3|3|1|2|
|16/81 (nichtminimal)|2|2|0|2|
|4/48 (alter DH-Zeuge)|1|1|66|0|
|4/48 (neuer Zeuge)|1|0|66|0|

Der neue Zeuge ist ein unabhängiger vollständiger Brent-Algorithmus, nicht bloß eine Relaxation. Wähle für jeden der 42 binären Ω-Rahmen zwei formale Rechtsvariablen, setze die Einsliste als Gruppenrelation und fordere zusätzlich alle sechs normalen gewichteten Rechtssummen null. Das lineare universelle Rechtsquotientenmodell besitzt Breite58 und 42 unabhängige Produkte. Eine Projektion auf Breite4 (Saat235) erhält diese Unabhängigkeit; ergänze sechs Produkte und bestimme alle C-Faktoren über den vollständigen Zielspann. Damit ist die allgemeine, defektfreie Behauptung „ℳ|Λ ist immer injektiv“ widerlegt. Der σ₃-Preis darf nicht ohne weiteren Eingang entfernt werden. Kein Gegenbeispiel zur 16er-Schranke, denn das Beispiel ist weit außerhalb der minimalen Länge.

Die nächstliegende Konstruktionsfrage sind die 22 genauen Restgeraden der 79er-Quotientenfamilie. Die allgemeine Beweisfrage lautet dagegen, aus den vierfachen Normalenräumen (YN), der wirklichen Ausgabe-Polarisierung und der Minimalität einen stärkeren preisbaren Klassen-/Punktdefekt zu erhalten. Noch kein Schluss auf einen allgemeinen Sechzehnersatz und keine neue unbedingte Steigungszahl.

## 8. Prüfer [N]

Standardbibliothek Python3. POSIX-run.sh setzt seinen eigenen Modulpfad (auch bei PYTHONSAFEPATH=1), prüft SHA256SUMS, erzeugt die Referenzausgabe neu und vergleicht bytegenau ohne Zeiten. Die genaue lineare Entscheidung sämtlicher 759 g2-Geraden ist im verpflichtenden Lauf; die 22 verbleibenden Geraden werden nur heuristisch getestet (deutlich gekennzeichnet). Der separate Bau normal_counter.py ist zur Rekonstruktion des neuen Brent-Gegenzeugen enthalten. Referenzdaten der vorherigen Lieferungen unverändert. Kein Repo-Eingriff, keine Einreichung, kein Lean-Lauf. Ende des Berichts.
