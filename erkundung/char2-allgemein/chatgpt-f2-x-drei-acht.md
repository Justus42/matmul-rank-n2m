Außerhalb der Stufen, ungeprüft, kein Status.

# x.3, Teil VIII – Labelkorrektur im Quadratquotienten und Farbeigentum am Fünferkern

Lesestand: `d759c3b89c3b82d0179e6780ff6f11626d16e2d4` auf main von Justus42/matmul-rank-n2m, erster Main-Commit mit `erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-acht.md` (Blob c1487b5bd61f551635af1405992f1358e2e62cfc). Auftragsdatei vollständig gelesen. Nur lesend, keine Repo-Änderung. R₂(14) ist kein Eingang.

## Tafel – Ergebnis zuerst

| Satz | Voraussetzungen | Geltungsbereich / Ergebnis | Offene Teile |
|---|---|---|---|
| **LQ8:** Die farbweisen labelkorrigierten Pfade eines Ω müssen im reinen Quadratspann liegen, nicht bloß im Keilkern. Ihre Klassen modulo diesem Spann sind unabhängig von der Wahl der rechten Vertreter. | KV, feste gemeinsame Referenzkeile, ausgerichtete reine Gruppen | [H] beliebige Breite und Kanalzahl; besonders wirksam bei ungesättigtem Keilkern | tatsächliches Farbeigentum innerhalb des Quadratspanns |
| **CQ8:** Die korrigierten Kreuzklassen müssen den Quotienten nach Quadratspann und maximalem Inaktivspann erzeugen. | LQ8, Satz 1′ von OST | [H] gemeinsamer Quotient, beliebige Breite | Auswahl echter Inaktiver, statt aller maximal möglichen |
| **Neue große-a-Formen k₂=2 sind leer.** | VI, VII, (IHₘ), LQ8/CQ8 | [N/H] 20/20 Formen (darunter die 18 nach VII noch offenen); 14 fallen durch Labelkapazität, 6 durch Kreuzrang | keine dieser neuen Formen |
| **Neue große-a-Formen k₂=1:** nur 24 statt 2.479 | dieselben Eingänge | [N/H] 2.311 fallen durch Labelkapazität, 144 durch Kreuzrang; 24 haben b_U=23, l=0, δ=1, s_L=4, D_N^U=2; nur gleiche Nullfarben und verschiedene Y-Punkte; D_N≤2 im gemeinsamen Normalenabschluss | a=2 oder 3; echte Farb- und Inaktivwahl |
| **Alte Formen:** 54/5 weiterhin möglich in der Lockerung; k₂=0 von 548 auf 152 Formen | LQ8, CQ8, alter T_hat, OUNa bei ρ′=0,κ=12 | [N] 217+172 der 548 fallen schon durch LQ8/CQ8; weitere 7 nur durch geerbte κ=12-Grenze; die 152 bestehen bei Bedarf ≥6 im gemeinsamen Normalenabschluss | keine vollständige Faktorliste |
| **Graphlemma G8:** Ein zusammenhängender, nach Löschung jedes einzelnen Knotens noch zusammenhängender Zweifarb-Inzidenzgraph verbietet eine zweite gemeinsame Codewortdimension bei höchstens einem zusätzlichen lokalen Wort. | M-Träger mit Gruppensummen, höchstens eine lokale Zusatzdimension | [H] breitenunabhängig; keine Rechtsvektorwahl, keine Spaltenaufzählung | bei zwei oder mehr zusätzlichen Worten nicht behauptet |
| **Alle drei Opus-Restzeilen fallen**: (10,1,2,II,11), (11,1,2,II,12), (11,1,2,II,13), t=2,e=0 | Opus-Rahmen, K4, PR⁺, SP, Kostengrenze | [H/N] eigene vollständige Trägeraufzählung; 132 Klassen, 2.748 Knotenlöschungen, alle verbunden. G8 widerspricht SP. Stärker: für r≤2, Fall II, w≤11, Tot≤11, sofern ein nichtnulliges M existiert | nicht der k=0- oder allgemeine r=3-Zweig |
| **E8: Exakte Summenschnitt-Rekonstruktion** aus sieben farbgetrennten Punktfaserfamilien | Direktheit der Farben, volle reine Erzeugung | [H] a=Σ_P t_P+j₀−ρ′; j₀ gemeinsame Koeffizientenschnittdimension. Die physische Hebung ist ein linearer Relationshomomorphismus in A⊗K₂. Exakte gemeinsame Normalenrekonstruktion eingeschlossen | Wahl der Farbfaserunterräume, tatsächliche Label- und Kreuzbasis |
| Gesamt H6, h=5,n=1 | alle oben ausgewiesenen Eingänge | **nicht vollständig entschieden** | 235 markierte Kern-/Ankerformen in der Lockerung (24+54+5+152), mit den in §7 präzisierten Zusatzbedingungen; keine 235 Faktormodelle |

[H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Die neuen Aussagen sind nicht unabhängig gegengelesen. VI und VII sind Eingänge, nicht neu als Ganzes geprüft (deren Gegenlesung läuft separat). Die Graphargumentation ist von VI und VII unabhängig, hängt aber an ORR/V und den kompakten Eingängen des Inzidenzberichts. Kein Lean-Lauf.

**Hauptgewinn:** Der ungesättigte Keilkern ist kein freies Zusatzbudget für unbekannte Produkte. Gerade die fehlenden quadratischen Richtungen können vor jeder Wahl physischer Rechten aus den echten farbweisen Labelgleichungen abgelesen werden. Daneben erledigt ein knappes Graphlemma die drei Opus-Reste: Es braucht dort weder die 112 Zeile×Klasse-Lagen mit physischem Lift noch einen neuen Brent-Volllauf. Der ursprünglich gewünschte allgemeine Fünferraumabschluss steht noch nicht.

## 1. Rahmen und Eingänge

[Ü] Kurzbezeichnungen (unter `erkundung/char2-allgemein/`): V = `chatgpt-f2-x-drei-fuenf.md`, VI = `chatgpt-f2-x-drei-sechs.md`, VII = `chatgpt-f2-x-drei-sieben.md`, DK = `chatgpt-f2-dualer-defektkern.md`, OST = `opus-14-3-h6-u-null-rest.md`, OHS = `opus-14-3-h6-saettigt.md`, ORR = `opus-14-3-h6-rho-eins-rest.md`, OPR = `opus-14-3-h6-punktrelation.md`, I = `opus-14-3-h6-codewort-inzidenz.md`. GV = Gegenlesung zu V. Die vorläufigen Ausschlüsse aus ORR/Opus werden nicht pauschal als neue eigene Aussagen gezählt.

[Ü] A=F₂³, X=F₂¹⁴, E=A⊗X, R Produktraum des hypothetischen 69ers. Die reine Farbhülle B_c ist von den gesättigten reinen Gruppen W′_{c,P} erzeugt, Summe B^E direkt, dim B^E=25. Die zwei Y-Referenzen bilden die Labelbasis, 17 Ω ergänzen die Paare und Y. K4 bzw. OST Satz 1′ liefern

    E = B^E ⊕ ⟨e_i : i=1,…,17⟩,
    e_i = q_i⊗(x_i+y_i) + Σ_j t_ij ψ(Y_j).

κ ist die Zahl Inaktiver, mindestens fünf Ω aktiv. Hier wird weiterhin die an den maximalen Paar-/Inaktivspann angepasste Wahl verwendet, in der für einen festen linken Rahmen (p,q) höchstens zwei unabhängige aktive Labelwerte vorkommen. Eine Wiederholung bzw. eine Abhängigkeit der Labelwerte kann durch Summe gleicher linker Produkte in die inaktive Faser gelegt werden; die Kapazitätsgrenze betrifft diese angepasste Wahl, nicht eine beliebig markierte Faktorliste. Sie ist wie in VII/K4 ein Eingang. Bei ρ′=0 gilt nach OUNa κ≤11 (die Lage κ=12 fällt dort eigens); für die erste gemeinsame Lockerung beider ρ′-Lagen benutze ich nur κ≤12. Bei ρ′=1 gelten die Fall-I-Grenze (mit ihren gesonderten Eingängen), PR⁺, SP, und r≤12−κ+k für den Inaktivcodeparameter k, nicht k₂.

[Ü] VI/VII: universelle Transporterauswertung ℰ:X→A_F⊗M über F=F₂(z), generischer Rang 12, K₂=ker₂ ℰ, k₂≤2. Bild U=ℰ(X), voller binärer Koeffizientenspann N. Reine Erzeugung U=Σ_P P⊗M_P, M_P={μ:P⊗μ∈U}. h=dim N=5, n=1 (VII schließt h6 unter seinen Eingängen aus). Gemeinsames C=⟨ε₀γ,ε₁γ⟩ (dim 2), normiert zu den ersten beiden Koeffizientenkoordinaten, die beiden binären Y-Keilnormalen 1,2; ε₀, ε₁, ε₂ in Bitnotation 1,2,3. L=Ann U, ell=1+k₂. l=dim Ann V_U mit V_U dem Keilbild, δ der Defekt zwischen vollem Keilkern und S_U:

    S_U = Σ_P P⊗P⊗M_P,
    b_U = dim S_U = 27−3k₂+l−δ,
    a = dim(B^E ∩ (A⊗K₂)),
    g = b_U−(25−a) ≥ 0.

Insbesondere b_U≥25−a. D_N≤6 und d_f≤f(P₁)+f(P₂) aus V NK. N7/Q7 und SP7 aus VII werden mit ihren Voraussetzungen übernommen. Im Folgenden wird S_U stets als **Bildraum** in A⊗U behandelt, nie als eine wirkliche farbmarkierte Paarbasis.

## 2. Ansatz 1: Die wirklichen Labelgleichungen im Quadratquotienten

### 2.1 Satz LQ8

[H] Allgemeiner Rahmen: beliebige Breite, feste gemeinsame Referenzprodukte und ihre Keilwerte; alle gesättigten reinen Gruppen ausgerichtet. Für Ω mit linkem Rahmen (p,q), p,q unabhängig, setze p_c=(p,q,p+q)_c, u_c=(ℰx,ℰy,ℰ(x+y))_c. Für Referenz i schreibe P_{ic} für den betreffenden linken Wert (null in der Nullfarbe) und b_{ic} für die ausgewerte Rechte. Die wirkliche Labelgleichung lautet in Farbe c (OHS §4.2 (L)):

    g_c = p_c ⊗ u_c + Σ_i t_i P_ic ⊗ b_ic ∈ (id⊗ℰ)B_c ⊂ S_U.        (LQ8)

Die letzte Inklusion folgt aus der Ausrichtung der reinen Gruppen; sie gilt auch bei einer Punktrelation (ρ′=1). Es ist wesentlich, dass drei getrennte Farbgleichungen gelten, nicht nur die gewichtete Summe oder das gemeinsame Keilverschwinden.

**Unabhängigkeit von den Vertretern.** Bei festem Ω-Rahmen und festen Labelkeilen sind nach KV die Rechten von der Form p⊗ν+ε₀N_b, q⊗ν+ε₁N_b. Zwei mögliche Wahlen unterscheiden sich also um p⊗μ, q⊗μ mit μ∈M_p∩M_q. Ihre drei Pfaddifferenzen sind P⊗P⊗μ, also Elemente von S_U. Bei jeder Y-Referenz und fester sichtbarer linker Richtung sind zwei mögliche Rechte mit demselben Keil um P_i⊗ζ verschieden, ζ∈M_{P_i}; folglich verschiebt sich auch der Referenzpfad nur um einen Summanden von S_U. Allgemein folgt dieselbe Aussage ohne die Ein-Kanal-Normierung, sofern der ganze Keilwert in jeder sichtbaren Farbe fest ist: Differenzen mit Keilnull sind ausgerichtet. In der Nullfarbe ist der Pfad null, unabhängig von der nicht sichtbaren Rechten.

Deshalb hängt jede der drei Klassen [g_c] in (A⊗U)/S_U nur von einem einzigen Repräsentanten der beiden Ω-Rechten und einem beliebigen Repräsentanten je gemeinsamer Referenz ab. Ist eine Klasse nichtnull, ist der Schlüssel unmöglich, gleichgültig wie freie Koeffizienten oder physische K₂-Anteile gewählt werden. Die notwendige Maske ist

    M_LQ = { (p,q;t) : passende KV-Rechte existieren und g_c ∈ S_U für alle c }.

**Der Fehler in der älteren Lockerung, nicht in deren Negativschlüssen:** Der ganze Ker Keil ist bei δ>0 größer als S_U. Keilnull impliziert die obigen drei Bedingungen nicht. Ein maximaler Produktspann aus allen einzeln keilverträglichen Schlüsseln kann deshalb das Ziel enthalten und doch aus Schlüsseln bestehen, die gar keine reinen Farbkorrektur besitzen. Genau diesen zu großen Raum verkleinert LQ8. Die bisherigen Negativschlüsse aus der größeren Hülle bleiben notwendig; deren positive Zeugen waren ohnehin als Lockerung gekennzeichnet.

### 2.2 Satz CQ8 – die Kreuzklassen nach derselben Korrektur

[H] Setze

    I_max = Σ_{p≠q} q ⊗ (p⊗(M_p∩M_q)) ⊂ A⊗U.

Bei einem Inaktiven ist ε-Keil null, die Rechten sind p⊗ν und q⊗ν (und (p+q)⊗ν), ν∈M_p∩M_q. Seine ψ-Kreuzklasse q⊗(x+y) unterscheidet sich von q⊗x nur um das reine Quadrat q⊗q⊗ν. Seine Bildklasse liegt daher in S_U+I_max.

Das projizierte korrigierte e_b eines aktiven Schlüssels ist modulo S_U+I_max unabhängig von seiner ν-Wahl: die Änderung q⊗(p+q)⊗μ liegt dort. Auch die Y-Änderungen sind reine Quadrate (ψ(Y)=q⊗(x+y)). Daher berechnet man einen einzigen Vertreter e_b für jeden Schlüssel aus M_LQ. Satz 1′ von OST verlangt

    A⊗U = S_U + I_max + ⟨e_b : b∈M_LQ⟩.                          (CQ8)

Denn der physische gemeinsame Kreuzraum erzeugt zusammen mit B^E ganz E und ℰ ist auf U surjektiv. Dies ist ein gemeinsamer Rangtest, nicht drei unabhängige Normalenrechnungen. Ist die Dimension rechts zu klein, kann keine physische Auswahl sie vergrößern. Auch muss die Kapazität von M_LQ mindestens die benötigte aktive Zahl erreichen. Der Schritt löscht keine freie Koeffizientendimension unbemerkt: im Programm wird jeder alte komprimierte DK-Kern auf die vollen fünf Koeffizienten ergänzt. Alternativ sind freie Koeffizientenblöcke neutral für diesen Quotienten (ihre neun Tensorrichtungen liegen bereits in S_U+I_max).

[H] LQ8 und CQ8 sind zwei Stufen desselben Tests. Sie sind nicht hinreichend: S_U steht allen Farben als Lockerung zur Verfügung, I_max enthält alle möglichen Inaktiven, und nicht eine konkret ausgewählte Menge von κ Ω. Bei δ=0 ist der erste Schritt bereits durch Keilnull erfüllt; gerade deshalb darf man die alte gesättigte Form nicht allein damit für unmöglich erklären.

### 2.3 Rechnung an allen Kernfamilien

[N] `h5prepare.py`/`h5.cpp`/`pencil.py` aus VII erzeugen wieder sämtliche 2.499 neuen markierten Kern-/Ankerformen, mit generischer F-Rangprüfung. `model.py`/`pointbudget.py` erzeugen die alten 54/5; `h5injective.py` die 548 Einzeilenkerne, jeweils aus dem dualen Hebungsraum und nicht aus einem Breiten-Profilregister. Diese Programmbestandteile sind aus den eigenen Teilen VI/VII übernommen und neu ausgeführt. `slot.py` bildet die neue Maske und prüft CQ8 in sämtlichen Fällen.

| Familie | Eingang | Kapazität <5 | CQ8-Rang zu klein nach Kapazität | bleibt zunächst |
|---|---:|---:|---:|---:|
| k₂=1, b_U<24 | 2.479 | 2.311 | 144 | 24 |
| k₂=2, b_U<22 | 20 | 14 | 6 | 0 |
| k₂=1, b_U≥24 | 54 | 0 | 0 | 54 |
| k₂=2, b_U≥22 | 5 | 0 | 0 | 5 |
| k₂=0 | 548 | 217 | 172 | 159 |

Die 20 in der zweiten Zeile enthalten auch die beiden bereits im VII-Normalenabschluss fallenden Fälle; mithin fallen **alle 18** dort noch offenen. Die 24 großen k₂=1-Formen liegen sämtlich in der ehemaligen 448er-Unterklasse (l,δ,s_L,D_N^U,b_U)=(0,1,4,2,23). Keine der b_U=22-Formen besteht. Nullfarben gleich (0,0), verschiedene Y-Punkte. 16 haben neue Kapazität 6 und 8 Kapazität 7, gegenüber den alten Maxima bis 18. Sie haben in der vollständigen U-Hülle dim I_max=34, dim(S_U+I_max)=34, dim(A⊗U)=39, also noch genau fünf zu erzeugende Richtungen. Die vollständigen 24 Zeilen stehen in `ref/slot.txt`. `orbits.py` fasst diese 24 unter einem ausdrücklich kleinen Symmetrie-Untergruppe (vier linke Transformationen, die beide Normalen einzeln fixieren; 96 Basiswechsel im Viererkern, die C punktweise fixieren) zu zwölf Klassen zusammen; es ist keine Klassifikation unter sämtlichen Symmetrien behauptet.

[N] Bei k₂=0 ist ρ′=0 wegen PR⁺. Von den 159 verbleibenden Formen haben 7 Kapazität genau 5 und erfordern κ=12; dieser Fall fällt nach OST/OUNa bei ρ′=0. Die 152 übrigen bestehen mit mindestens sechs Aktiven auch im gemeinsamen Normalenabschluss (siehe §3). Dieser zusätzliche Ausschluss von 7 ist geerbt, nicht LQ8 allein.

[N] Unabhängige Kontrolle `audit.py`: Transponierte Tensorindexierung, frühere `local_terms`-Erzeuger statt `make`, Mitgliedschaft über Ann(S_U), alle möglichen KV-Vertreter je Schlüssel in der Stichprobe. 127 neue k₂=1-, alle 20 neuen k₂=2-, alle 54+5 alten und 96 injektive Formen (fest gesäte Stichprobe, Vertreter sämtlicher neuer Aggregatklassen). Maske und Kreuzrang stimmen. Gegenprobe: Wenn man als Bedingung nur den Keil und den alten maximalen Produktraum nimmt, bestehen unter anderem die b_U=22-Formen mit (d,c,p₁,p₂;L)=(5,0,2,4;1120,4369), (…;1136,24713), (…;1122,4369) mit Kapa 16 vor LQ8, danach 3, 3 bzw. 1. Dies ist eine absichtlich gelockerte Prüfung, kein Faktorgegenbeispiel.

## 3. Gemeinsamer Normalenabschluss nach LQ8

[H/N] `normalcheck.py` wendet den gemeinsamen T_hat aus VI/VII auf die **verkleinerte** Schlüsselmaske M_LQ an. Normalenunbekannte und die Kernrechte leben weiter in einem Quotienten. Die alten minimalen Normalenräume Ann_U(W_f^U) sind Eingänge der Injektion; alle d_f^U≤d_f≤i_f und Σd_f≤6 werden mit SP7 und der genauen Lücke g geprüft. Für jedes a gilt

    e_f = dim res_{K₂} Z_f ≥ max(0, d_f−d_f^U−g),
    rank Σ_f f⊗res_{K₂} Z_f ≤ 3k₂−a.

Bei 3k₂−a=0 sind alle Zusatzrestriktionen null, bei 3k₂−a=1 gibt es höchstens eine nichtnullige Richtung an genau einer Normalen. Bei größerer Grenze benutze ich nur notwendige Dimensionsschranken. Die neuen Schlüssel werden schon vor den Abschlussiterationen herausgefiltert; die maximalen pure/inaktive Liftfasern bleiben zugelassen. Die Prüfung ist dieselbe monotone Lockerung wie VI §5.2, keine Enumeration von physischen Rechten. Freie Koeffizientendimensionen werden im Normalen-Kernabschluss wie dort gelockert, nicht zusätzlich festgesetzt.

[N] Bei allen 24 neuen Formen, a=2 und3, jedem Bedarf ≥5 bis zur jeweils möglichen Kapazität 6/7, ist D_N höchstens **2**. Die Normalenminimumsumme ist schon 2; ein höherer Wert besteht nicht. Damit fällt der Pilot nach I §5 (Δ_M≥11, D_N≥4 bei t=2) in diesen neuen Formen sogar ohne die neue Spaltenherleitung in §5. Die 54/5 alten Formen bleiben über ein zulässiges a und Bedarf ≥5 bestehen. `ref/normnew.txt` und `ref/normold.txt` geben die Obergrenzen/Beispiele für die dort einzeln gerechneten Bedarfe (5,6,7, Kapazitätsgrenze; Zwischenwerte lassen sich nur monoton abschätzen). Bei k₂=0 wird nur nach irgendeiner Normalensignatur bei Bedarf ≥6 gesucht, angefangen bei der kleinsten: alle 152 mit LQ-Kapazität ≥6 bestehen; die 7 mit Kapazität 5 nicht. `normzero.txt` gibt dort **keine Maximalwerte** aus, sondern die erste bestehende Signatur; die Zahl 152 ist gerade eine Lockerung.

[H] Weitere Konsequenz für die 24: κ≥10. Im Fall II, ρ′=1, r≤12−κ+k, k∈{0,1}. Für κ≥11 bleibt r≤2; r=1 fällt nach V, r=2,k=1 nach §5 unten, r=2,k=0 ist dann unmöglich. Fall I bleibt nur unter den geerbten Fall-I-Ausschlüssen draußen (r=0 liegt in Fall I). Daher haben die 16 Formen mit Kapazität 6 nur ρ′=0. Bei κ=10, r=3 wäre k=1. In diesem Fall gilt nach Lemma S und ORR Tot=21−j−e, j≥10+e bei j≤11 (bei j≥12 ist j+e≥12 ohnehin). Wenn e≥1, ist Tot≤9; die Inzidenzaufzählung unten verlangt Kosten≥10. Also e=0, t=3. Der Preis mit den tatsächlichen M-Gruppenworten (I §5, oder direkt V MB mit dem induzierten Kern) ist für jedes r,t:

    D_N ≥ 7m−4β−7k + Δ_M +4−2^(3−t).

Hier wird Δ_M=3·Kosten−Σ_n rk pr_n K_M verwendet und jede weitere lokale bzw. nichtlokale Richtung höchstens dreimal bzw. siebenmal bepreist. Es ist nicht erforderlich, dass r=2, wohl aber der volle Punktträger und Fall II. Bei t=3 und k=1 liefert Δ_M≥11 damit D_N≥5, gegen 2. Für die 8 Formen mit Kapazität 7 ist bei ρ′=1 also nur (κ,k,r)=(10,0,2) zu behalten, zusätzlich Fall II. Bei ρ′=0 bleiben die κ=10/11-Lagen im großen-a-Fünferraum erhalten. Diese Folgerung benutzt die angegebenen geerbten r-/Fall-I-Ausschlüsse, nicht eine neue vollständige Inaktivklassifikation.

## 4. Ansatz 2: E8, tatsächliches Farbeigentum und exakter Hebungspreis

### 4.1 Punktfasern und die fehlenden Quadratrichtungen

[H] Das folgende ist die gewünschte Rekonstruktion des Summenschnitts, ohne getrennte Farbschnitte mit Summenschnitten zu verwechseln. Sie gilt für beliebige k₂, sofern die gewählten reinen Räume tatsächlich ausgerichtet sind und die Farben in E direkt sind.

Für jeden Punkt P setze

    V_P = Σ_c W′_{c,P} (direkt am selben P),
    K_{cP} = W′_{c,P}∩K₂,
    M_{cP} = {μ∈M_P : P⊗μ ∈ ℰ(W′_{c,P})},
    Ω_P = Σ_c M_{cP},
    t_P = dim(V_P∩K₂),
    j₀ = dim ∩_P Ω_P,
    j_* = dim ∩_P M_P = h−s_L.

Die Direktheit bei festem P folgt aus der Farb-Direktheit in E. Beachte: Ω_P ist ein Koeffizientenraum, nicht die Zahl der Produkte. Schreibe k_P=Σ_c dim K_{cP} und o_P=Σ_c dim M_{cP}−dim Ω_P. Dann gilt **genau**

    t_P = k_P+o_P ≤ k₂.                                             (E8a)

Das ist der gemeinsame Preis am selben Punkt für in verschiedenen Farben beanspruchte Bildrichtungen. Der Beweis ist Rang-Nullität der Summe V_P→Ω_P, da die physischen Farbrechte am selben P direkt sind.

Die einzige binäre Relation zwischen den sieben Quadraten P⊗P ist ihre Gesamtsumme. Folglich ist der Relationsraum der Abbildung ⊕_P Ω_P→S_U exakt der gemeinsame Schnitt ∩_P Ω_P, über das Diagonalwort gleicher Koeffizienten. Insbesondere

    rank (id⊗ℰ) B^E = Σ_P dim Ω_P − j₀,
    Σ_P dim V_P = β+ρ′.

Daraus folgt die gesuchte, **exakte** Gleichung:

    a = Σ_P t_P + j₀ − ρ′ = Σ_P(k_P+o_P)+j₀−ρ′.                    (E8b)

Ferner zahlt die fehlende Quadratdimension g genau den nicht belegten Punktfaserraum abzüglich der gemeinsam verlorenen Relation. Definiere b_P=dim M_P−dim Ω_P, dann

    Σ_P b_P = g + j_* − j₀.                                        (E8c)

Das folgt durch Subtraktion der beiden Quadrat-Rangformeln (maximale bzw. wirkliche Slotfamilie). Diese Gleichung begrenzt die Unterraumwahl **vor** der Farbaufteilung. Sie ist keine Annahme der vollständigen Belegung der maximalen Slots.

[H] Bei k₂≤2 und den H6-Eingängen kann keine nichttriviale physische Punktrelation allein aus den V_P∩K₂ entstehen: bei ρ′=0 ist dies unmittelbar, bei ρ′=1 hat die einzige Relation nach PR⁺ nichtnulliges Bild P⊗α an jedem Punkt. Daher sind die Räume P⊗(V_P∩K₂) direkt im gemeinsamen A⊗K₂ und Σt_P≤3k₂, nicht nur getrennt t_P≤k₂. Bei k₂=1 entsprechen die Punkte mit t_P=1 somit einer linear unabhängigen Punktmenge. Dies ist strenger als die Summenschnittschranke ohne Eigentumsinformation und erklärt den noch fehlenden physischen Hebungspreis.

### 4.2 Exakte lineare Hebung der gewählten Farben

[H] Wähle eine beliebige Sektion U→X, so dass X=U⊕K₂. Ist die wahre Farbwahl gegeben, so lässt sich jeder reine Gruppenslot eindeutig durch seine Koordinaten

    (M_{cP}, K_{cP}, ξ_{cP}: M_{cP} → K₂/K_{cP})

beschreiben. Die ξ sind binär linear. Die W′ sind genau die Urbilder der Graphen von ξ in X_P=(P⊗M_P)⊕K₂. Umgekehrt erzeugt jede solche Wahl reale Unterräume. Bei einem festen P dürfen die K_{cP} sich nicht schneiden. Die Abbildung des lokalen Überschneidungsraums ker(⊕_c M_{cP}→Ω_P) durch Σξ in K₂/Σ K_{cP} muss injektiv sein; das ist genau die Direktheit der physischen Rechte am selben P. Dies ist der algebraische Eigentumstest hinter (E8a).

Für die globale Rekonstruktion setze

    G_M = ⊕_{c,P} M_{cP},
    R_M = ker(G_M → S_U, (μ_cP) ↦ Σ P⊗P⊗μ_cP),
    S_K^0 = Σ_{c,P} P⊗K_{cP} ⊂ A⊗K₂.

Wähle beliebige lineare Vertreter ξ̃_{cP}:M_{cP}→K₂ der ξ. Dann ist

    Λ : R_M → (A⊗K₂)/S_K^0,
    Λ(μ) = [Σ_{c,P} P⊗ξ̃_{cP}(μ_cP)]

wohldefiniert (Wechsel des Vertreters ist in S_K^0). Durch Heben einer Relation im Bild folgt

    B^E∩(A⊗K₂) = Urbild(im Λ) in A⊗K₂ / S_K^0,
    a = dim S_K^0 + rank Λ,                                         (E8d)
    ρ_total = Σ dim K_{cP} − dim S_K^0 + dim ker Λ.

Die letzte Gleichung ist die Dimension des wirklichen Relationsraums der physischen Punktfaser-Summe; unter Farbdirektheit ist sie ρ′. Genauer: Projektion des physischen Relationsraums in R_M hat Bild ker Λ, und sein Kern besteht exakt aus den Relationen der P⊗K_{cP}. Dieselbe Rechnung mit nur einer Farbe gibt die einzelnen physischen Farbschnitte und damit f_B. Die gesamte Relationenmenge muss im Fall ρ′=1 von PR⁺ bestimmt sein (genau eine Relation, vollständig in einer Farbe); bloß die Dimension reicht für Farbdirektheit nicht. Auch die Sättigung der W′ in jedem B_c ist zu kontrollieren, nicht vorausgesetzt durch willkürliche Graphen.

Dies ist eine lineare Rangbedingung in den ξ (nach Wahl der kleinen M_{cP},K_{cP}), nicht eine Liste von Rechten in ursprünglicher Breite. Man kann dazu die sieben Punktquotienten benutzen: R_M ist eine Erweiterung von ⊕_P ker(⊕_c M_{cP}→Ω_P) durch den j₀-dimensionalen Diagonalraum. Gerade der zweite Summand fehlt bei einer Rechnung, die alle Punktkollisionen einzeln testet.

### 4.3 Gemeinsame Normalen aus derselben Hebung

[H] Für Normale f setze H_f={(c,P):f(P)=1}. Der wirkliche W_f=(f⊗id)B^E ist die Rechtssumme der betreffenden physischen Gruppen. Definiere R_f als Kern der Summenabbildung ⊕_{H_f}M_{cP}→U, μ↦Σ P⊗μ, und K_f^0=Σ_{H_f}K_{cP}. Dann ist

    W_f∩K₂ = Urbild(im Λ_f) in K₂/K_f^0,
    Λ_f(μ)=[Σ_{H_f} ξ̃_{cP}(μ_cP)].

Insbesondere e_f=k₂−dim(W_f∩K₂), und dim W_f = rank der zugehörigen Bildsumme + dim(W_f∩K₂). Dies rekonstruiert sämtliche e_f und d_f **aus denselben sieben Familien**, nicht aus unabhängigen möglichen Normalen. Bei k₂=1 und t_P=1 im Außenbereich von f ist e_f=0. Liegen zwei unabhängige solche Punkte vor, kann höchstens die eindeutige Normale ihrer Ebene überhaupt e_f≠0 haben; bei drei unabhängigen Punkten keine. Das ist die explizite Verfeinerung von SP7 für diese kleine Kernbreite.

[H] Für heutige Rechnungen wurde die volle Farbwahl noch nicht durchlaufen. Eine zusätzliche notwendige, kleine Farbprüfung ist jedoch möglich: Quotientiere die Slotkoeffizienten nach J_*=∩ M_P; dann wird jede S_U-Richtung auf den sieben Punkten modulo J_* eindeutig dekodiert. Bei einem g_c eines gültigen aktiven Schlüssels sind die Koeffizienten außerhalb seines eigenen P und der sichtbaren Y-Anker unabhängig von den freien Ω-/Y-Rechten; diese "festen" Bilder müssen im entsprechenden M_{cP}/J_* vertreten sein. Wenn für eine aktive Teilmenge die dadurch erzwungenen Bilder F_{cP} in M_P/J_* stehen, gilt notwendig

    Σ_c dim F_{cP} − dim Σ_c F_{cP} ≤ k₂+j_*.

Denn die physischen W′_{c,P} sind dort direkt und der Kern der Projektion des entsprechenden X_P auf M_P/J_* hat höchstens k₂+j_* Dimensionen. `ownership.py` testet diese Schranke auf allen Schlüsselteilmengen mit mindestens fünf, höchstens zwölf, höchstens zwei je Rahmen und voller CQ8-Rangforderung. Sie streicht keine weitere Kernform. Das ist eine bewusste Lockerung, nicht eine Behauptung, dass die festen F_{cP} tatsächlich gleichzeitig gehoben wurden. Im konkreten nächsten Schritt sollte E8d zusammen mit den vollständigen (nicht nur außerhalb der Anker festen) Farbpfaden verwendet werden.

### 4.4 Gegenproben und konkrete Restbudgets

[N] `pointlift.py` rekonstruiert die 79er-Farbgruppen aus der Pfadhülle, prüft alle 192 Brent-Koeffizientenvektoren der eigenen übernommenen Pappus79-Datei, und berechnet die Punktfaserpreise unabhängig von der direkten Schnittrechnung. Für den echten 79er: β=31, Farben (11,11,9), k₂=1, a=1,f_B=0, ρ′=0,j₀=0. Der gesamte Preis kommt nur vom Überschneidungsrecht am Punkt 5 (Farbdimensionen 0,4,2, Bild ebenso, aber die beiden Bildräume überlappen um eins). Also ist der gemischte Punktpreis bereits in einem wirklichen 79er nötig; eine Regel "Summe der einzelnen Farbschnitte ist a" ist widerlegt. Das kleine Siebenermodell aus VII liefert a=2,f_B=0, ausschließlich über zwei gemischte Punktfaserpreise. Zusätzlich 1.136 direktfarbige kleine reine Modelle (fest gesät) mit vollständiger exakter Schnittrechnung: E8b trägt, auch zwei Lagen mit ρ=1. Kein Anspruch auf echte kleine Matrixmultiplikationsalgorithmen bei diesen Toys.

[H] Konkret bei den 24 neuen Formen ist j_*=1. Mit a=2 oder3, b_U=23 gilt g=a−2. Das gesamte Defizit der maximalen Punktfaserfamilie ist höchstens zwei, und bei ρ′=1 muss j₀=1 sein, wegen PR⁺ (der gemeinsame α liegt in der Relationsfarbe an allen sieben Punkten).

| a | ρ′ | j₀ | Σ b_P | Σ t_P | zusätzliche Struktur |
|---:|---:|---:|---:|---:|---|
| 2 | 0 | 0 | 1 | 2 | zwei unabhängige gemischte/single-slot Kernpunkte |
| 2 | 0 | 1 | 0 | 1 | eine Punkt-Kernrichtung und ein globaler Diagonallift |
| 2 | 1 | 1 | 0 | 2 | zweier unabhängiger Punktkern; α in einer Farbe überall |
| 3 | 0 | 0 | 2 | 3 | drei unabhängige Punkt-Kernrichtungen |
| 3 | 0 | 1 | 1 | 2 | zwei Punkt-Kernrichtungen und ergänzende globale Diagonalrichtung |
| 3 | 1 | 1 | 1 | 3 | drei unabhängige Punkte, e_f=0 für alle f |

Dies ist eine vollständige notwendige Reststruktur für die neuen großen-a-Formen (nicht hinreichend). Die Punktfamilien Ω_P sind bis auf insgesamt höchstens zwei fehlende Dimensionen bekannt; bei j₀=1 muss der einzige gemeinsame Koeffizient erhalten bleiben. Die genaue Grenze der vollständigen Ersetzung der großen-a-Liste liegt jetzt allein in den Farbaufschlüsselungen M_{cP}, den ξ und den 17 gemeinsamen Kreuzklassen, nicht mehr in der Klassifikation der dualen Kernräume.

Für die alten 54/5 Formen und die injektiven Formen gelten E8a–d unverändert. Bei k₂=0 sind die M_{cP} am selben Punkt direkt, alle t_P=0, j₀=ρ′=0; Σb_P=g+j_* ist nach der Tafeldimension fest. Bei allen 235 Restformen gibt es somit einen kleinen, exakt bezeichneten Farb-/Hebungsrest. Dies ist stärker als die bloße Auswahl maximaler M_P, aber die vollständige Enumeration dieser Familien wurde nicht ausgeführt.

## 5. Ansatz 3: Der Inaktivcode ohne Rechtsvektorwahl

### 5.1 Graphlemma G8

[H] Sei I der Träger eines gemeinsamen nichtnulligen lokalen Codeworts M∈L₀∩L₁∩L₂. Im binären Fall ist M das Einswort auf I und null außerhalb I. Jeder getroffene Gruppenpunkt (c,P) besitzt das lokale Wort M|(c,P); diese sind in einer Farbe wegen disjunkter Träger unabhängig. Schreibe C_c für den aus genau diesen M-Gruppenworten erzeugten Code, Kosten=Σ_c dim C_c. Für zwei Farben a,b bilde den bipartiten Multigraphen G_ab mit Knoten den getroffenen Gruppenpunkten in den beiden Farben und einer Kante je Trägermitglied i∈I. Mehrfachkanten sind zugelassen.

**G8.** Angenommen, G_ab bleibt nach Entfernen jedes einzelnen Knotens samt inzidenten Kanten zusammenhängend, mit wenigstens zwei verbliebenen Knoten. Gelte C_c⊂L_c mit Σ_c (dim L_c−dim C_c)≤1. Dann L_a∩L_b=⟨M⟩.

*Herleitung.* Sind beide Codes gleich ihren C_a,C_b, so ist jedes gemeinsame Wort auf I in jeder der beiden Gruppeneinteilungen konstant. Die Werte propagieren genau über G_ab. Wegen Zusammenhang sind sämtliche Kantenwerte gleich. Außerhalb I ist das Wort null, also ist es in ⟨M⟩.

Ist eine zusätzliche Dimension vorhanden, so betrifft sie genau eine lokale Gruppe einer Farbe (weil die lokalen Gruppen-Codes direkt summiert werden). Liegt sie nicht in a oder b, ändert sich nichts. Sonst sei a die geänderte Farbe und v der geänderte Gruppenpunkt. Der unveränderte Code C_b erzwingt weiterhin null außerhalb I; innerhalb I ist das gemeinsame Wort in allen unmodifizierten Gruppen konstant. Liegt v außerhalb des Trägers, bleibt der ganze Graph unverändert. Liegt v im Träger, propagiere entlang G_ab−v. Jeder übrige Knoten erhält denselben Wert. Selbst die gelöschten Kanten, die v trafen, haben am anderen Endpunkt diesen Wert. Damit sind alle Kantenwerte gleich, und das gemeinsame Wort ist wieder 0 oder M. Beide Wörter sind tatsächlich in beiden Codes, da die M-Gruppenworte enthalten sind. ∎

G8 benutzt weder die Breite noch die genauen Werte der Zusatzrichtung. Insbesondere braucht man bei höchstens einem zusätzlichen lokalen Wort **nicht** die Wahlen dieses Wortes und seiner Spalten zu rechnen.

### 5.2 Anschluss an SP: eine kleine allgemeine Sperre

[Ü/H] In ORR Lemma Z und V §2.1: Im Fall II, r≤2, gibt es eine nichtnullige Normale η, die V_r annulliert. Bei Betrachtung nur dieser Skalar-Komponente stehen Spaltenwörter v∈L₁∩L₂ und v′∈L₀ mit

    v′_i = v_i + η(p_i)s_i.

Für jeden Punkt P mit η(P)=1 gilt P∉V_r, also Σ_{i∈(0,P)} s_i a_i=w_P. PR⁺ (α≠0) liefert die **eine gemeinsame** skalare Auswertung λ auf die ν_i mit λ orthogonal zu jedem lokalen Relationscode und

    ⟨λ, s|_{(0,P)}⟩ = 1    für alle P mit η(P)=1.                    (SP)

Diese Aussage benutzt keine physische Rekonstruktion des M-Trägers; sie benutzt aber PR⁺/KV sowie ORR's wirkliche Spaltenrelation.

[H] Gelten die Eingänge von G8 für G_12, dann v∈⟨M⟩. Somit ist v|(0,P) für jeden Punkt entweder null oder das gesamte M-Gruppenwort in C₀. Auch v′|(0,P)∈L_{0,P}. Für η(P)=1 folgt

    ⟨λ,s|(0,P)⟩ = ⟨λ,v′|(0,P)+v|(0,P)⟩ = 0,

gegen SP=1. Das widerspricht schon an einem einzigen Außenpunkt der Normalen. Bei r=2 gibt es vier solche Punkte. **G8 zusammen mit SP schließt den gesamten Fall II bei r≤2 unter diesem gemeinsamen Träger- und Budgeteingang.** Die Forderungen an die fehlende Menge M₀ innerhalb V_r braucht dieses Argument nicht. Der Schluss gilt für jedes t, jedes e und jede Zahl zusätzlicher Inaktiver, sofern sie im lokalen Kostenbudget höchstens eine Zusatzdimension erlauben. Die ursprüngliche r=2-Rechnung mit einzelnen Spalten erst zu verfeinern würde diesen gemeinsamen Grund überdecken.

### 5.3 Vollständige kleine Trägerrechnung, unabhängig von Opus' Programm

[Ü] I §2 liefert Gewicht w=9…11, mindestens zwei Einträge je getroffene Gruppe (kein Nullwert), rohes K4 auf den M-Zeilen. Die Budgetgrenze der drei Zeilen ist Tot=Σdim L_c=10,11,10. Aus Tot−Kosten≥0 folgt Kosten≤11; bei tatsächlichem e=0 gilt die Gleichheit aus ORR. I §3 hat 132 Klassen unter GL₃ bei festen Farben.

[N/H] Eigene Erzeugung `supports.cpp` unabhängig von Opus' C++-Implementierung:

1. Erzeuge alle Tripel nichtleerer Punktmengen in den drei Farben (auch Einpunktmengen) mit Summe der Größen≤11, und markiere sämtliche GL₃(F₂)-Bahnpartner. Die erste lexikographische Maske ist der Vertreter. Alle 168 linearen Automorphismen werden direkt aus geordneten Dreierbasen erzeugt.
2. Für jeden Vertreter sind die 42 möglichen orientierten Fano-Rahmen auf diejenigen beschränkt, deren drei Punkte in den drei Mengen liegen. Durchlaufe ihre Multiplizitäten von 0 bis zum Restgewicht, für w=9,10,11. In der Rekursion darf höchstens das Restgewicht zur Auffüllung fehlender Gruppentreffer benötigt werden; Gruppen, für die kein zulässiger Rahmen mehr verfügbar ist, werden verworfen. Prüfe je getroffenem Punkt mindestens zwei Mitglieder. In einem ersten Lauf verwende ich I's Bedingung C3 (mindestens zwei Geraden pro getroffener Gruppe), im zweiten Lauf lasse ich sie völlig weg.
3. Im Formalraum F₂^{2w} erzeuge K_M aus den drei lokalen Gruppensummen (a-, b-, a+b-Koordinaten). Im Tensorraum A⊗F₂^{2w} wird der Rang von A⊗K_M plus den drei reinen Tensoren jedes Rahmens berechnet. Die w Kreuzklassen q_i⊗a_i müssen den Rang um w steigern. 128-Bit-Gauß, ohne körper- oder breitenabhängige Rechte.
4. Kanonisiere jede bestehende sortierte Typmultimenge unter GL₃. Die vollständige so gewonnene Menge wird zusätzlich in `graph.py` mit der kanonisierten Menge aus I's Referenzausgabe verglichen; diese Datei ist nur Eingabedatensatz zur unabhängigen Vergleichsprobe, nicht Grundlage des eigenen Aufzählers.

| Lauf | Punkttripelvertreter | Blätter | rohes K4 | kanonische Klassen |
|---|---:|---:|---:|---:|
| mit C3 | 10.377 | 11.996 | 1.554 | 132 |
| ohne C3 | 10.377 | 191.304 | 1.554 | 132 |
| absichtlich ohne K4, mit C3 | 10.377 | 11.996 | nicht geprüft | 1.619 |

Weil Einpunktmengen mitgeführt sind, unterscheidet sich die erste Spalte von der Opus-Tafel. Mit C3 stimmen die 11.996 Blätter und 1.554 positiven Blätter; ohne C3 kommen durch die allgemeinere Punktmengenerzeugung zusätzliche Blätter hinzu, die sämtlich an K4 scheitern. Die resultierenden 132 Typmultimengen sind modulo der ausdrücklich ausgeführten GL-Wirkung **exakt dieselben** wie bei Opus. Die vollständige unabhängige Liste steht in `ref/support-own.txt`.

Verteilung: (Gewicht,Kosten,Anzahl)=(9,10,6),(10,10,12),(10,11,6),(11,10,60),(11,11,48). Insbesondere Kosten≥10 für w≤11 unter diesen Eingängen und Kosten≤11.

[N] `graph.py`: für alle 132 Klassen, alle drei Farbpaare und jeden Knoten des jeweiligen Graphen direkte Erreichbarkeitsrechnung nach Knotenlöschung. **Alle 2.748** solcher Tests geben Zusammenhang. Mehrfachkanten bleiben Kanten. Die Graphannahme G8 gilt also unabhängig von der Farbe, in welcher die Punktrelation liegt.

[N] Gegenprobe: Wird K4 weggelassen, haben 687 der 1.619 Klassen wenigstens einen trennenden Knoten (bzw. der Löschtest scheitert). Die Grapheigenschaft ist nicht bloß eine Folge der Gewichts- oder Kostenobergrenze. Konkretes vierkanten-kleines Graphtoy: zwei parallele Kanten an je zwei Nachbarn desselben Knotens, C_a=⟨1111⟩, C_b=⟨0011,1100⟩. Fügt man an dem trennenden Knoten 0011 als zusätzliches lokales Wort hinzu, wächst die gemeinsame Dimension auf zwei. Das Toy ist keine zulässige H6-Faktorliste; es zeigt den Beitrag der Konnektivitätsvoraussetzung.

### 5.4 Die drei Restzeilen

| (κ,k,r,Fall,j) | t,e | Tot | Kostenspanne | Zusatzdimensionen | Ergebnis |
|---|---|---:|---:|---:|---|
| (10,1,2,II,11) | 2,0 | 10 | genau 10 | 0 | [H/N] G8+SP |
| (11,1,2,II,12) | 2,0 | 11 | 10 oder11 | ≤1 | [H/N] G8+SP |
| (11,1,2,II,13) | 2,0 | 10 | genau10 | 0 | [H/N] G8+SP |

Die drei Zeilen sind also relativ zu den Eingängen I/ORR/PR⁺/SP vollständig leer, auch wenn man nicht zuerst die 24 neuen Fünferkerne oder deren Normalendimensionen benutzt. Mit I's übrigen Zeilenausschlüssen fällt damit der ganze **k=1,r=2,Fall-II-Rest** der dortigen 13 Zeilen. Dies ist vom Fünferraum unabhängig, solange PR⁺/SP gelten. Die Inzidenzaufzählung wurde neu gerechnet; die gesamte vorausgehende Opus-Kette ist nicht als neu gegengelesen zu verstehen.

[N] Zusätzliche unabhängige Kleinrechnung `spalten.py`: Alle nach Gewicht/Kosten zulässigen Opus-Stützklassen (ohne seine Cover/SP-Auswahl) um die bis zu zwei fehlenden Inaktivtypen ergänzen, dann höchstens eine zusätzliche lokale Codewortdimension vollständig durchlaufen. Quotientiere ein Zusatzwort modulo dem bereits vorhandenen M-Gruppenwort, verbiete Gewichte eins. Stelle L₁∩L₂ und L₀∩L₁∩L₂ direkt mit Gauß her. In den drei Zeilen werden 264, 50.544 und 5.982 Codewahlen erreicht. Keine davon hat unter k=1 eine zweite Dimension in L₁∩L₂. Deshalb gelangt die Rechnung gar nicht erst zur Spalten-/λ-Suche. Sie bestätigt genau die strukturelle Verkürzung (G8); der Einzelvergleich kann für Lean entfallen. `pilot.py` war eine vorgelagerte Rechnung mit Maximalbildrängen der M-Träger in den alten 54/5 Formen (gemeinsame ν_i, Gruppenwortparitäten und projizierte Kreuz-/Rechtsränge); sie schloss dort keine zusätzliche ganze Kernform über die Normalenpreise hinaus. Ihre Referenz ist als Negativbefund beigelegt, nicht als weiterer Ausschluss. Die jetzt entscheidende Information ist das Fehlen eines zweiten gemeinsamen Codewortes, nicht erst dessen tatsächliche Rechtsspalte.

## 6. Was an den Versuchen allgemein ist

[H] Drei voneinander verschiedene Hebel:
1. LQ8/CQ8: Quotient Ker Keil / S_U nicht einfach vergessen. Die Labelkorrektur kann unmittelbar über die dualen Annullatoren von S_U getestet werden; es gibt einen einzigen Rangraum für alle korrigierten Kreuzklassen. Das Argument trägt auch bei mehr Referenzen und nicht gemeinsamem Keil, wenn die jeweiligen KV-Klassen fest sind. In der heutigen H6-Klasse fällt damit fast der gesamte bisher übersehene große-a-Bereich.
2. E8: Rechte werden in sieben Punktfasern und darin drei Farben aufgeteilt. Summe der Punkt-Kernpreise und ein diagonaler gemeinsamer Koeffizientenschnitt bestimmen a exakt; ein kleiner linearer Hebungshomomorphismus bestimmt den physischen Schnitt sowie alle Normalen zugleich. Die bisherigen unabhängigen d_f-Lockerungen können dadurch ersetzt werden. Die noch ausstehende Farbwahl ist tatsächlich nötig: schon der echte 79er verletzt a=f_B.
3. G8+SP: Ein einzelnes zusätzliches lokal unterstütztes Wort kann ein zweifarbig verbundenes Trägernetz ohne Schnittknoten nicht auftrennen. Damit kann man viele alte Spaltenenumerationen vermeiden, sobald man Kosten−Budget und einen Graphen aus dem Codewort kennt. Die zwei Voraussetzungen (K4 für die Trägerform, höchstens eine Zusatzdimension) sind wesentlich. Der Graphsatz lässt sich leicht als allgemeines Incidence-/Connectivity-Lemma in Lean formulieren. Der 132er-Prüfer ist eine kleine breitenfreie endliche Rechnung; kein 128-Millionen-Modell-Lauf.

[V] Für zwei oder mehr Zusatzdimensionen ist eine Erweiterung von G8 über Mehrknotenschnitte naheliegend. Man müsste dabei auch Kanten beachten, die zwischen zwei modifizierten Knoten liegen; eine bloße Aussage "höhere Knotenzusammenhangszahl genügt" ist ohne diese Prüfung nicht gerechtfertigt. Dies ist ein konkreter möglicher allgemeiner Hebel für andere k=1-Reste.

## 7. Rest und Schluss

[H] Relativ zur VI/VII-Kompression ist nur h=5,n=1 offen. Die drei oben genannten Zeilen sind davon kein verbleibender Teil mehr. Der verbleibende Rest lässt sich wie folgt ohne neues Breitenregister angeben:

| Kernfamilie | markierte Formen | genaue weitere Bedingung |
|---|---:|---|
| k₂=1, neue b_U=23 | 24 | a=2/3, δ=1, s_L=4, gleiche Nullfarben, D_N=2, Kapazität6/7; Kosten-/Punktkern-Tafel §4.4. Bei ρ′=1 nur Kapazität7, (κ,k,r)=(10,0,2), Fall II (unter den geerbten Fall-I- und r=1-Ausschlüssen); sonst ρ′=0 und κ=10/11 |
| k₂=2, neue b_U<22 | 0 | LQ8/CQ8 |
| k₂=1, alte b_U≥24 | 54 | a∈[25−b_U,3], mit a≥0, Normalengrenzen in ref/normold.txt; E8-Farbwahl + Kreuzbasis |
| k₂=2, alte b_U=22 | 5 | a=3…6; dieselben gemeinsamen Hebungsbedingungen, keine Klasse (k=1,r=2, Fall II) aus I |
| k₂=0 | 152 | a=0,ρ′=0, mindestens sechs aktive, Punktfaser-Defizit Σb_P=g+j_*; exakte Farbeigentumswahl ohne physischen K₂-Lift möglich |
| Summe der markierten Kern-/Ankerformen | 235 | keine Anzahl physischer Konfigurationen; alle benötigen noch tatsächliche W′-Eigentümer und die gemeinsame Ω-Auswahl |

Die alten Formen sind teilweise auch bei großem a zulässig; sie werden nicht künstlich wieder auf a≤1 bzw.3 beschränkt. Für alle 235 Formen ist folgende Strukturbedingung erforderlich: Wähle die Ω_P mit dem Defizit (E8c); zerlege sie als Summe der drei M_{cP} mit (E8a), wähle K_{cP} und ξ_{cP} mit den lokalen Direktheitsbedingungen, dem gemeinsamen Λ-Rang und exakt der geerbten Punktrelation/den Normalen aus §4. Verlange Saturation der Gruppen und die echten Labelgleichungen (LQ8 in der jeweiligen Farbe, nicht nur in S_U), sowie die unabhängige gemeinsame Kreuzbasis aus OST Satz 1′; Inaktive müssen aus denselben Gruppenslots stammen. Lemma S und VP6 sind bei den so erhaltenen tatsächlichen Räumen weiter zu prüfen. Für k₂=0 entfällt ξ vollständig, und der gemeinsamen Koeffizientenschnitt der sieben Ω_P muss null sein. Das ist der kleinste hier erreichte strukturierte Rest.

[V] Nächster Schritt: nicht noch einen großen inaktiven Rechte-Registerlauf aufsetzen. In der neuen 24er-Familie zuerst die fehlenden maximalen Punktfaser-Dimensionen (insgesamt 0,1,2) entscheiden, dann die Farbaufteilung im zugehörigen R_M und zuletzt die winzigen linear-algebraischen Λ-Lifts. Die Labelgleichung ist bereits fest im Quadratquotienten; die noch benötigten echten Farbkorrektur-Richtungen können über die gemeinsame lineare Relation R_M behandelt werden. Für den älteren injektiven Zweig sollte man den gleichen Defizitparameter Σb_P statt der 152 Kernmarkierungen isoliert benutzen. Das Hauptziel h=5,n=1 ist nicht vollständig erreicht; ich liefere daher den genauen Rest statt eine Vollständigkeit des Ausschlusses zu behaupten.

## 8. Reproduktion und Offenlegung

[N] Eigene Programme und deterministische Referenzen, vollständig erneut gerechnet. POSIX-`run.sh`, Standardbibliothek Python 3, C++17 (g++ mit 128-Bit-Integer), keine Bibliotheksinstallation, kein Netzwerk zum Lauf. Keine fremden Berichte oder CLAUDE.md im ZIP; Opus' reine 132er-Referenz-Typdatei dient nur der vergleichenden Prüfung, daneben steht die unabhängige Erzeugung. Eigene Eingangsgeneratoren und Routinen aus VI/VII mitgeliefert. 20 Referenzdateien byteidentisch im vollständigen Lauf (siehe verification.txt). Voller Lauf **PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh**, zwei freigegebene CPU-Kerne, 3 min 59,210 s, Rückgabecode 0. Die Referenzen enthalten keine Laufzeiten. SHA256SUMS dokumentiert den reproduzierbaren Paketstand.

Gegenproben: (i) weggelassenes LQ8, alte maximale Produkthülle lässt mindestens drei konkret genannte neue Modelle noch zu; (ii) weggelassenes K4, 687 Träger mit fehlender Knotenlösch-Konnektivität; (iii) Vierkantengraphtoy mit bewusst fehlender Voraussetzung G8; (iv) 79er mit Brent und exakt rekonstruiertem gemischtem Summenschnitt a=1,f_B=0; (v) Siebener-Farbtoy und 1.136 kleine direkte reine Modelle. Die neue Slotrechnung ist außerdem unabhängig an allen alten 54/5, k₂=2-neuen und ausgewählten übrigen Kernformen gegengeprüft. Der Nullbefund der vorgelagerten maximalen M-Kernrechnung ist beigelegt, nicht in der Schlusszählung als Ausschluss enthalten.

Gelesen: Auftrag, VI/VII, relevante Stücke von V, ORR, OST, OHS, das neue I vollständig einschließlich Belegarten und Abbruchstellen. Die noch nicht unabhängig gegengelesenen Eingangssätze wurden als solche beibehalten; kein Lean ausgeführt, keine Statussetzung in einem Repo. Alle mathematischen Schlüsse über H6 bleiben auf die genannten Eingänge beschränkt.
