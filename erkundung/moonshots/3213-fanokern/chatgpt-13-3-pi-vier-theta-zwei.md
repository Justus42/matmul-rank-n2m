Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: gemeinsamer Keilraum bei π′=4, θ=2

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der gemeinsame Annullator-Schluss trägt für einen **gemeinsamen binären Normalenpunkt** der gesamten Keilabbildung, nicht für die einzelnen Labels getrennt. | hergeleitet | zweipaketiger Fall |
| Ist σ=0 und sind alle β_c≤8, so gibt es höchstens sechs verschiedene aktive Ω-Schlüssel. Nötig sind mindestens acht. | hergeleitet, nachgerechnet | sämtliche solchen Breitensignaturen |
| Bei σ≠0 kann der gemeinsame binäre Koeffizientenspann der beiden Keile nur Dimension ≤2 haben; insbesondere gibt es mindestens zwei binäre H-Abbildungen. | hergeleitet, vollständig nachgerechnet im gemeinsamen Kontraktionsmodell | alle 73 Zeilen |
| Für das Kontraktionsbild mit Rang h gilt 2h+max(⌈(12−h)/2⌉,⌈(j−1)/3⌉)≤17. | hergeleitet | insbesondere h≤6 bei j≥11 |
| Die zwei engsten Zeilen mit β=w=(5,8,8) erzwingen genau drei binäre H-Abbildungen und einen linearen beweglichen H-Generator. | hergeleitet, nachgerechnet | (κ₀,j,r)=(8,12,(4,8,8)) bzw. (8,13,(5,8,8)) |
| 73 Basiszeilen verbleiben; 3.965 statt 5.402 Breitensignaturen. Acht Zeilen sind vollständig auf nichtnullige Keile reduziert. | nachgerechnet | Restregister, kein Ausschluss des ganzen π′=4 |

## 1. Übernommene Eingänge und Notation

**Übernommen.** `chatgpt-13-3-pi-vier.md` §§1–3 und §5, dazu die 73 Zeilen in dessen `ref/rest.jsonl`. Die Normalform aus `chatgpt-13-3-pi-drei.md` §§2–3 stützt sich auf die Gegenlesung `gegenlesung-13-3-pi-drei-kern.md` und die präzisierte Paarzahl `gegenlesung-paarzahl.md` §4. Für die normalisierungsfreie Auswertung siehe dort die in P4 und §5 bezeichneten Eingänge. Der Außengeradensatz des jüngeren pi-vier-Berichts und dessen Querbudget werden hier übernommen, nicht erneut vollständig geprüft.

A=F₂³, X=F₂¹³, F=F₂(z), M=H_v* von F-Dimension vier. Generische Auswertung ℰ:X_F→A_F⊗M surjektiv. V hat Rang 25, B=⊕₀² B_c Rang 21; B^E=Σ_c B_c in A⊗X ist der entsprechende auf den Ausgabekern gehobene reine Spann. Die 21 Graphpaare liefern 42 Basisprodukte; die zwei Dreierpakete liefern sechs Y; es gibt 16 Ω, davon κ₀≤8 inaktiv. B^E hat Dimension 21, denn eine lineare Abhängigkeit der Paardifferenzen wäre eine Abhängigkeit der Produkte. Die beiden Paketsummen sind zwei weitere davon unabhängige Ausgabetensoren (disjunkte nichtleere Summen der Basisprodukte).

P₁,P₂ sind die Paketpunkte. T=F₂² mit Einheitslabels e₁,e₂. Bei θ=2 sind alle drei F_c:T→D_c/B_c bijektiv. Ein realisierter Pfad hat die Labels (t₀,t₁,t₂) mit t₂=t₀+t₁. Die beiden Paketwerte in Farbe c haben linke Punkte P_i und rechte Werte r_{i,c}. Bei κ₀ maximal können keine zwei aktiven Ω dieselbe linke Matrix und dasselbe Labeltupel besitzen: Ihre Differenz wäre ein inaktives einfaches Produkt (Eingang pi-vier §§4–5). Die 16−κ₀ aktiven Schlüssel sind also verschieden.

**Übernommen.** Lemma S, insbesondere f₁=1: Der Schnitt von V auf eine rechte Linie in allen drei Farben hat Rang höchstens eins. Der Normalenpreis aus pi-drei §3.3, gegengelesen in §5 der Kerngegenlesung, gilt bei farbweise ausgerichteter Auswertung: voller Normalenrang zwölf, allgemeiner Farbpreis sechs; eine volle Fano-Relation liefert den Preis 6+⌈9/2⌉=11. Das Querbudget lautet für β_c=dim B_c und w_c=dim Rechtsspann B_c:
```
μ_c = max(0,16+β_c−3w_c).
```
Jeder der beiden Querkanäle der Farbe c muss mindestens μ_c Richtungen aus aktiven Ω bekommen; die reine und die Paket-Y-Beiträge sind in der Konstante bereits abgezogen (pi-vier §3). Für zwei Paketwerte modulo W_c gibt es die fünf Möglichkeiten 0,1,2,3,4 (beide null; nur der erste; nur der zweite; gleich und nichtnull; unabhängig). Verwendet werden weiterhin die mit ihnen gekoppelten Bitlabels und Querkanäle, nicht unabhängig gewählte Farbsummen.

## 2. Die lineare Keilabbildung und der zulässige Annullatorschluss

**Hergeleitet.** Opus' Vorschlag für die lineare Abbildung stimmt. Die Keilabbildungen w_c töten B_c. Weil (a,a,0), (a,0,a), (0,a,a) im Defektraum realisiert sind, folgt für jedes a∈T
```
λ₀w₀F₀(a) = λ₁w₁F₁(a) = λ₂w₂F₂(a) = σ(a).
```
Das ist eine einzige lineare Abbildung auf T, nicht zwei ungekoppelte Keilrichtungen. Wir identifizieren Λ²A mit A* durch die binäre Volumenform. An einer Stelle mit linkem Farbpunkt ℓ_c und Label t_c gilt ℓ_c∧σ(t_c)=0. Jedoch können bei verschiedenen nichtnulligen a die binären Annullatorgeraden verschieden sein. Alle aktiven Ω gemeinsam auf *eine* Gerade zu legen, ist ohne Zusatzschluss falsch.

**Hergeleitet (gemeinsamer Normalenpunkt).** Angenommen, es gibt ein binäres f≠0 mit σ(T)⊂Λ²(ker f)⊗M. Zeige σ=0, auch wenn ein Paket mit σ_i=0 außerhalb der Ebene L=ker f liegt.

Füge zu den reinen Pfaden für diese Rechnung die einzelnen Farbvertreter der Nullkeil-Pakete hinzu. Ihre Rechten sind jeweils bei ℰ am gleichen äußeren Punkt ausgerichtet. Die äußeren Rechten dieser vergrößerten Menge spannen X: Nach Einschränkung der äußeren Linken durch f sind alle nichtnulligen Keilpakete getötet (ihre Punkte liegen in L); nur die reinen und die Nullkeil-Paketpfade bleiben in den Farbprojektionen. Fehlte ein rechter Richtungsraum, verschwänden bei einem Funktional darauf alle drei farbweisen Produkte nach äußerer Einschränkung, somit der ganze eingeschränkte Produktspann. Das widerspricht der vollständigen Ausgabe auf einer Außenzeile (P4 der Kerngegenlesung).

Setze M_f=fℰ(X), U=ℰ(X) als binären Raum. Für jeden ausgerichteten äußeren Generator P⊗r gilt (1⊗fℰ)(P⊗r)=ℰ(r). Da die äußeren Rechten X spannen, liegt U in A⊗M_f und dim₂ U≤13.

Projiziere rechts mit fℰ. Bei einem Ω mit einem nichtnulligen Keillabel sind mindestens zwei Keillabels nichtnull (ihre Summe ist null). Beide linke Punkte liegen in L, somit die ganze linke Ebene. Durch Kontraktion der Keile mit f verschwinden die beiden rechten Farbwerte in dieser Projektion, und der dritte verschwindet durch Addition. Hat ein Ω überall Nullkeil, so ist es ausgerichtet: ℰ(ρ_c)=ℓ_c⊗α mit demselben α in den drei Farben. Liegt es außerhalb L, hat einer seiner rechten projizierten Farbwerte Null und die anderen sind gleich. Die beiden äußeren Diagonaltensoren liegen in U, und damit auch die beiden Kreuzwerte (Addition der äußeren Punkte); liegt es innen, verschwindet es. Die Y liefern ebenfalls nur Kreuzwerte in U, da sie entweder innen verschwinden oder links wie rechts am selben Fano-Punkt ausgerichtet sind. Somit hat jedes Produkt seinen projizierten Kreuzblock in U. Der Ausgabekern τ liefert dort ganz A⊗M_f. Also 3 dim₂ M_f≤13. Wegen generischer Surjektivität ist dim₂ M_f≥4, mithin genau vier. Eine binäre Basis von M_f ist eine F-Basis von M; ℰ ist in diesen Koordinaten binär.

Für jedes Paket sind jetzt die Keilwerte in allen drei Farben binär. Verschiedene λ_c können nicht dieselben nichtnulligen binären Koeffizienten durch Skalierung ergeben. Also σ=0. Das widerlegt insbesondere jede nichtnullige Keilabbildung, deren ganzer Bildraum nur **einen gemeinsamen binären Normalenpunkt** hat. Es ist nicht erforderlich, dass alle Nullkeil-Ω in derselben linken Ebene liegen.

**Hergeleitet.** Bei σ=0 ist der generische Lösungsraum einfach die Skalarkörpererweiterung der binär definierten farbweisen Lösungsmenge. ℰ kann binär gewählt werden; ihr Rechtskern K ist eine binäre Gerade. Auch das folgt wie in pi-drei §3.2 aus der farbweisen Gleichungsbeschreibung und k_H=12.

## 3. Vollständiger Ausschluss des Binärzweigs bei max β_c≤8

**Hergeleitet.** In diesem Abschnitt sei σ=0. Ein einfacher Vertreter eines Labels t an einem Punkt R führt in seiner Farbe zu einer rohen Fano-Relation: Addiere die ein oder zwei ursprünglichen Paketwerte des Labels, den neuen Vertreter sowie eine Korrektur aus B_c. Sammle an jedem äußeren Punkt die rechten Werte (auch die puren Korrekturen). Nach binärer ℰ ergeben die sieben Komponenten R²⊗α_R eine Summenrelation; alle α_R sind gleich. Für α≠0 wäre die ganze sechs-dimensionale symmetrische Richtung enthalten; der Normalenpreis 11 aus §1 gilt unverändert, auch bei drei beteiligten Punkten statt zwei. Aber dim D_c=β_c+2≤10. Es bleibt nur α=0. Alle gesammelten Nichtnull-Rechten liegen dann auf K.

**Hergeleitet.** Der Außengeradensatz des Vorgängerberichts verlangt einen aktiven Ω außerhalb einer Ebene durch beide Paketpunkte. Er hat zwei äußere linke Punkte, und mindestens einer davon trägt ein Nichtnulllabel. Nehmen wir zuerst P₁≠P₂. Schreibe
```
P(t)=t₁P₁+t₂P₂.
```
Bei einer äußeren einfachen Komponente sind die beteiligten Punkte (ein oder zwei Paketpunkte und der äußere Punkt R) unabhängig. Jeder nichtreine gesammelte Rechtswert ist K. Die Relation braucht einen zusätzlichen puren K-Pfad am Punkt S=P(t)+R außerhalb der Paketebene. Aus f₁=1 folgt, dass dieser pure K-Pfad weltweit eindeutig ist, sowohl in Farbe c* als auch im Punkt S. Insbesondere können alle äußeren Nichtnullkomponenten nur in c* liegen.

Die genaue Liste der erlaubten einfachen Punkte ist nun:

- e_i stets am ursprünglichen P_i; abweichend nur in Farbe c* an P_i+S. Dort muss das i-te Paketlabel einen Vertreter P_i⊗k modulo B_c besitzen (k der Nichtnullvektor von K).
- e₁+e₂ im Inneren nur an P₁+P₂; dort müssen **beide** einzelnen Paketlabels einen Vertreter über K besitzen. Im Äußeren nur in c* an P₁+P₂+S, wiederum mit beiden über K.
- Bei e₁+e₂ an P₁ oder P₂ würden nach Sammeln zwei unabhängige Punkte der Paketebene mit nichtreinen Rechtswerten K verbleiben. Der einzig zusätzliche pure K-Punkt S liegt außerhalb und kann diese Relation nicht schließen. Daher keine solche Position.

Diese Aussagen brauchen keine Annahme über die Eindeutigkeit der rohen Korrektur: Für jede gewählte Korrektur fallen dieselben α=0-Rechnungen an.

**Hergeleitet (K-Paketpreis).** Kein einzelnes Paketlabel e_i kann in zwei verschiedenen Farben einen Vertreter P_i⊗k modulo B_c besitzen. Andernfalls wäre das Labeltupel mit e_i in diesen zwei Farben und null in der dritten, nach Abziehen der puren Korrekturen, ein weiterer Pfad über K. Er ist nichtrein, da das Labeltupel nichtnull ist, und damit vom schon vorhandenen puren K-Pfad unabhängig. Widerspruch zu f₁=1.

**Hergeleitet (Schlüsselzählung).** Eine aktive Ω mit zweimal demselben Nichtnulllabel t braucht zwei verschiedene linke Punkte. Daher muss genau einer der beiden Punkte nach außen verschoben sein; er liegt in c*. Für e₁ oder e₂ gibt es jeweils höchstens zwei solche Schlüssel, weil die andere aktive Farbe eine der beiden übrigen ist und alle linken Punkte durch t und S festliegen. Bei e₁+e₂ ist ein solcher Schlüssel unmöglich: Der verschobene und der unverschobene Vertreter bräuchten beide einzelnen K-Paketlabels in zwei Farben. Das verletzt den K-Paketpreis.

Bei drei verschiedenen Nichtnulllabels muss wegen der Summe der Linkspunkte die Zahl der Außenverschiebungen gerade sein. Nur c* kann eine haben, also gibt es keine. Damit liegt e₁+e₂ entweder in c* oder in einer anderen Farbe. Letzteres ist unmöglich: Es verlangt beide K-Paketlabels dort, während mindestens eine äußere Komponente in c* mindestens eines derselben Labels über K verlangt. Folglich liegt e₁+e₂ in c*, und e₁,e₂ in den beiden anderen Farben. Es gibt höchstens zwei solche Schlüssel. Insgesamt also höchstens 2+2+2=6 statt mindestens 8. Das schließt die ganze Form aus.

**Hergeleitet.** Bei P₁=P₂=P hat jedes der drei Labels schon einen einfachen Vertreter am Punkt P. Jede Realisierung an einem anderen Punkt R ist eine billige Zweipunkt-Kollision und braucht den eindeutigen puren K-Punkt S=P+R. Somit kommen aktive Nichtnullkomponenten nur an P oder P+S vor, und jede aktive Ω-Ebene liegt in deren Ebene. Das widerspricht dem übernommenen Außengeradensatz. Auch der Fall gleicher Paketpunkte fällt.

**Nachgerechnet.** `universal.py` reproduziert die Schlüsselzählung für verschiedene Punkte unabhängig: P₁=1, P₂=2, S=4 per GL₃-Normierung, alle drei Farben für c*, alle disjunkten K-Paketträger mit mindestens einem K-Paket in c*. Es gibt 21 Zählmodelle; 18 erlauben höchstens zwei und drei erlauben sechs aktive Schlüssel. Bei gleichem P ist der Außengeradensatz direkter. Damit entfällt der gesamte Binärzweig für **jede** bisherige Breitensignatur mit max β_c≤8, nicht bloß eine Stichprobe am Achterrand.

## 4. Nichtnullige Kontraktion: das gemeinsame Modell

**Hergeleitet.** Wähle eine binäre Ebene L=ker f durch beide Paketpunkte. Durch §2 muss mindestens eine
```
i_f σ_i = P_i⊗γ_i
```
nichtnull sein. (Die Kontraktion tötet gerade Λ²L.) Weil beide Paketpunkte in L liegen, spannen die äußeren puren Rechten X (P4). Daher liegt wieder U=ℰ(X) in A⊗M_f und (1⊗fℰ)(B^E)=U, wobei h=dim₂ M_f und dim₂ U≤13. Die sechs skalaren Werte
```
a_ic = γ_i/λ_c
```
liegen in M_f: Sie sind fℰ(r_{i,c}). Für jedes i summieren sich die drei zu null. Wir verwenden dafür nach gemeinsamem Skalieren (γ_i,zγ_i,(1+z)γ_i), z=s/t. Sei D_f ihr binärer Spann, d'=dim₂ D_f und r'=dim_F⟨D_f⟩. Dann h≥4+d'−r'. Der Quotient C=(A⊗M_f)/U hat Rang q_C≥3h−13≥3(d'−r')−1. Auf dem Ausgabekern τ ist der projizierte Kreuzblock surjektiv auf C.

Reine Paare und inaktive Ω geben dort null: Bei inaktiven Ω sind die Farben alle ausgerichtet; bei einer äußeren Ebene hat eine projizierte Rechte Null, die anderen sind gleich, und die anderen beiden Diagonaltensoren sind in U. Das liefert durch Addition auch die beiden Kreuzwerte in U.

**Hergeleitet (gemeinsamer exakter Schlüssel).** Schreibe a_c=fℰ(ρ_c) für die Rechte eines Produkts und
```
G_c = Σ_i t_{c,i} P_i ⊗ a_ic .
```
Aus der Kontraktion der Keilgleichung folgt
```
ℓ_c⊗a_c = f(ℓ_c)ℰ(ρ_c) + G_c .
```
Mod U ist somit jeder Diagonalblock durch G_c vertreten. Ist ℓ_c innen (f(ℓ_c)=0), gilt die Gleichheit sogar roh; sie bestimmt a_c eindeutig, sofern G_c bei ℓ_c ausgerichtet ist. Eine innere Ω-Ebene liefert drei so bestimmte Werte, die sich zu null summieren müssen. Eine äußere Ω-Ebene hat genau einen inneren Punkt; sein a_c ist bekannt. Dies reicht für den projizierten Kreuzwert Z=ℓ₁⊗a₀ modulo U:

| innere Farbe | Vertreter von Z in A⊗D_f |
|---|---|
| 0 | ℓ₁⊗a₀ |
| 1 | G₀+G₁+G₂+ℓ₀⊗a₁ |
| 2 | G₁+ℓ₁⊗a₂ |

Bei ganz innerer Ebene ist Z direkt bestimmt. Die Tabelle folgt aus a₂=a₀+a₁, ℓ₂=ℓ₀+ℓ₁. Für die sechs Paket-Y sind alle drei a_c bekannt, auch der Wert der unsichtbaren Farbe (Addition der anderen beiden). Wichtig ist: Kein unbekannter äußerer Rohrechtswert wird hier als null gesetzt; er wird nur modulo U durch die Diagonalgleichung eliminiert.

**Hergeleitet (endlicher Rangtest).** Wir benutzen zwei notwendige Bedingungen:

1. Für jede der acht binären Linearkombinationen der drei Diagonalblöcke muss der Spann der Vektoren Z+Σ η_c G_c in A⊗D_f mindestens q_min=3(d'−r')−1 haben. Denn auf τ verschwinden die Diagonalblöcke und der Kreuzblock surjiziert auf C.
2. Stärker: Beseitige die **vier echten Labelkoordinaten** (t₀,t₁). Auf einer Ausgabekombination verschwinden sie, unabhängig von etwaigen zusätzlichen Verlusten nach Projektion. Bilde den Spann der Paare ((t₀,t₁),Z) aller zulässigen aktiven Ω und Paket-Y. Der Rang seines Schnitts mit Labelnull, also Rang des gemeinsamen Spanns minus Labelrang, muss ebenfalls ≥q_min sein. Die inaktiven und die reinen Beiträge verschwinden sowohl im Label als auch modulo U.

Damit werden die drei Farben gleichzeitig geprüft; eine unabhängige Wahl der Keilkomponenten oder der Labelnullräume ist nicht gestattet.

## 5. Endlichkeit und eine allgemeine neue H-Schranke

**Hergeleitet.** Normiere P₁=1, P₂=2 (verschieden) bzw. P₂=1 (gleich), f=4 im binären Koordinatensystem. Die beiden Keile als Normalenvektoren haben die Gestalt
```
σ₁ = (0, γ₁, δ₁)
σ₂ = (γ₂, 0, δ₂)    bei verschiedenen Punkten,
σ₂ = (0, γ₂, δ₂)    bei gleichen Punkten.
```
Alle gemeinsamen Bedingungen ℓ_c·σ(t_c)=0 verwenden nur binäre Linearkombinationen dieser Koeffizienten. Für γ₁,γ₂ gibt es die folgenden vollständigen Typen:

- nur einer nichtnull oder beide gleich (d',r')=(2,1);
- F-unabhängig (4,2);
- F-proportional, verschieden und nichtnull: überlappen sich die zwei binären Ebenen γ_i⟨1,z⟩ nicht, so (4,1); überlappen sie sich, so (3,1). Im zweiten Fall ist ihr Verhältnis einer der sechs Werte z, z+1, 1/z, 1/(z+1), z/(z+1), (z+1)/z. Diese Liste folgt aus einem gemeinsamen Nichtnullvektor, also einem Quotienten aus {1,z,z+1}. Im ersten Fall sind die vier Rohwerte binär unabhängig, sodass eine symbolische Viererbasis genügt.

Für δ₁,δ₂ sind nur ihre binären Relationen modulo G=⟨γ₁,γ₂⟩₂ relevant. Beide in G; einer außen und der andere in G; beide in derselben Außennebenklasse (Differenz in G); oder zwei unabhängige Außennebenklassen. Normiere zusätzliche Richtungen auf 4,8. Dadurch werden höchstens 29 Paare bei dim₂ G=2 geprüft. Die Wahl der Symbole 4,8 ist eine Vektorraum-Normierung und verlangt **keine** zusätzliche F-Unabhängigkeit. Bei gleichen Paketpunkten werden außerdem die anderen zwei Annullatorfunktionale geprüft: γ,δ,γ+δ können nicht beide Komponenten null haben, nach §2. Der gemeinsame binäre Normalenpunkt wird ebenfalls entfernt.

**Nachgerechnet.** Der universelle Test erlaubt zunächst jeden der 15 Nichtnull-Labelvektoren an jeder der 42 Ω-Linksformen, sofern die obigen Normalengleichungen, die Kontraktionskompatibilität und die beiden Rangbedingungen aus §4 erfüllt sind. Für sämtliche δ-Typen und γ-Modelle wird das erschöpfend geprüft. Der Transversaltyp 0 in diesem universellen Lauf bedeutet: Es werden noch keine Einschränkungen aus den transversalen Rechtswerten verwendet. Die Zahl der möglichen Typen ist in `ref/universal.txt` nach (gleich/verschieden, γ-Modell) aufgeschlüsselt. In keinem verbleibenden Typ hat der binäre Spann von (γ₁,γ₂,δ₁,δ₂) mehr als zwei Dimensionen.

**Hergeleitet aus dem endlichen Test.** Der F-Koeffizientenspann N_σ≤M aller sechs Keilkomponenten hat Dimension ≤2. Sein Annullator im generischen vierdimensionalen H-Raum besteht gerade aus den farbweise ausgerichteten H-Abbildungen. Diese farbweisen Bedingungen sind binär. Daher ist der Raum ihrer binären Lösungen bereits mindestens zweidimensional. Der nichtbinäre Fall besitzt höchstens zwei bewegliche H-Generatoren; bei F-Rang eins von N_σ gibt es genau drei binäre und einen beweglichen. Dies ist ein gemeinsamer Schluss aus **beiden** Paketen, nicht das Anwenden des alten eindimensionalen Annullatorsatzes auf die drei Labels einzeln.

## 6. Ein weiterer gemeinsamer Rangpreis aus den inaktiven Endpunkten

**Hergeleitet.** Auf dem Ausgaberaum A⊗X benutzen wir zugleich
```
Ψ(n⊗x)=n∧ℰ(x) ∈ Λ²A_F⊗M,
χ(n⊗x)=[n⊗fℰ(x)] ∈ C .
```
χ ist binär; für die gemeinsame Dimensionsrechnung erweitere seine Skalare nach F. Beide Abbildungen töten die 21 Paardifferenzen und die zwei Paket-Dreiersummen: letztere haben den rechten Wert Σ_c r_ic; der Keil verschwindet, weil Σ_c1/λ_c=0, und auch die f-Kontraktion ist null. Diese 23 Ausgaberichtungen sind unabhängig. Der gemeinsame Rang ist somit höchstens 39−23=16.

Setze K_f=ker(fℰ)∩X, W=ℰ(K_f⊗F)⊂L_F⊗M, w=dim_F W. Wegen Surjektivität von ℰ und seinem eindimensionalen F-Kern gilt w≥12−h. Ferner sei N_W≤M der gesamte Koeffizientenspann von W. In einer Basis L=(P,Q) und einer äußeren Ergänzung N zerfällt Ψ(A⊗K_f) in N∧L mit Rang w sowie Λ²L⊗N_W mit Rang dim N_W. Daher dim Ψ(A⊗K_f)=w+dim N_W und dim N_W≥⌈w/2⌉.

Für die ganze χ-Kernebene gilt roh
```
ker χ = A⊗K_f + B^E,
```
denn (1⊗fℰ)(B^E)=U. Ψ tötet B^E. Inaktive Ω werden nach Abzug ihrer drei reinen Paarpartner zu Ausgabeelementen im χ-Kern. Ihr Ψ-Wert ist bis zum gemeinsamen nichtnulligen inneren Determinantenfaktor der Normalentensor n_ω⊗α_ω der Normrechnung. Daher gehören sämtliche α_ω zu N_W. Ihre rechten Endpunkte spannen den Raum der Breite j, und deren ℰ-Bild liegt in A⊗N_W; somit j−1≤3 dim N_W.

Insgesamt folgt aus dem gemeinsamen Rang:
```
16 ≥ dim C + dim Ψ(ker χ)
   ≥ 3h−13 + (12−h) + max(⌈(12−h)/2⌉,⌈(j−1)/3⌉).
```
Oder 2h+max(⌈(12−h)/2⌉,⌈(j−1)/3⌉)≤17. In Verbindung mit h≥4+d'−r' entfernt der Prüfer insbesondere das Modell proportional4 bei j≥11. Dies ist ein Rangpreis der gemeinsamen rohen Ausgabe; die Normalen- und Kontraktionsbudgets werden nicht doppelt bezahlt.

## 7. Restregister und engste verbleibende Form

**Nachgerechnet.** `filter.py` übernimmt das Register und wendet §3 sowie die notwendigen Quer- und Normalenbedingungen an. Für letztere zählt es die höchstmöglichen Beiträge der aktiven Schlüssel außerhalb jedes binären Normalenunterraums S≤A*: mindestens 4(3−dim S) Normdimensionen sind nötig, κ₀ dürfen durch inaktive Stellen kommen, pro einzelner Normalenklasse höchstens vier. Der übernommene Querfilter testet beide Kreuzkanäle, alle Farbteilmengen und den nötigen Außen-Ω. `contract_filter.py` hält anschließend für jedes konkrete γ-δ-Modell alle Bedingungen der §§4–6 gemeinsam fest. Die ausgesuchten Schlüssel werden nicht als realisiert behauptet. Es genügt für den einzelnen Filter, dass ihre großzügig erlaubte Menge die Ranganforderungen noch nicht verletzt.

Die Anzahl Breitensignaturen sinkt von 5.402 auf 3.965. 2.390 gestatten noch σ=0 (aber nur dort, wo mindestens eine β_c≥9 ist), 2.534 gestatten noch σ≠0; Überschneidungen sind möglich. Acht der 73 Basiszeilen erlauben keinen Binärzweig mehr. Alle vollständigen 73 Zeilen bleiben in mindestens einer der beiden Formen. Das Register enthält pro Breitensignatur eine Keilmaske und die noch zugelassenen Kontraktionsmodelle: Bit 1 binär/verschiedene Punkte, 2 binär/gleiche Punkte, 4 nichtnulliger Keil/verschiedene Punkte, 8 nichtnulliger Keil/gleiche Punkte. Die Modellnamen only1, only2, equal, independent, proportional4, ratio* haben die in §5 angegebene Bedeutung.

Die im Parameter κ₀ kleinste Zeile bleibt κ₀=j=0, r=(0,0,0), b=D_in=0. Die engsten Zeilen am Achterrand (alle (u,dΩ,qΩ)=(0,1,1), e=0, b=0 und θ=2) sind:

| j | r | D_in | Breitensignaturen | davon noch σ=0 |
|---:|---|---:|---:|---:|
| 12 | (4,8,8) | 20 | 1 | 0 |
| 12 | (5,7,8) | 20 | 7 | 3 |
| 12 | (6,6,8) | 20 | 5 | 1 |
| 12 | (6,7,7) | 20 | 5 | 0 |
| 13 | (5,8,8) | 21 | 1 | 0 |
| 13 | (6,7,8) | 21 | 1 | 0 |
| 13 | (7,7,7) | 21 | 1 | 0 |

**Nachgerechnet, genauer nächster Prüfstein.** Bei den zwei Zeilen j=12,r=(4,8,8) und j=13,r=(5,8,8) bleibt dieselbe einzige ganze Breitensignatur β=w=(5,8,8), bei verschiedenen Paketpunkten. Das einzig zulässige Kontraktionsmodell ist equal: γ₁=γ₂≠0. Der Querbedarf im ersten Kanal beträgt sechs, verlangt also Transversaltyp 4 in Farbe null. `universal.py` prüft zusätzlich sämtliche Typen in den anderen beiden Farben und alle δ-Modelle unter diesem Bedarf. Selbst der großzügigere Test (ohne die weiteren Querbudgets) lässt nur 36 Tupel zu; δ₁,δ₂ sind jeweils binäre Vielfache von γ. Mindestens eine der beiden übrigen Farben hat Transversaltyp null. Die zulässigen neun Typtripel stehen in der Referenzausgabe. Folglich hat N_σ genau F-Rang eins.

**Hergeleitet (beweglicher Generator dieser zwei Zeilen).** Wir können den einzigen beweglichen H-Generator als φ₀+zφ₁ mit zwei **binären** Abbildungen φ₀,φ₁ wählen. Dazu normiere ihn so, dass seine Auswertung auf γ eins ist. Alle sechs ungewichteten Paketkeile lauten nun in einer binären Normalkoordinate (1,z,1+z) mal feste binäre Normalenvektoren; die puren Keile sind null. Fasse diese Rohkeilwerte zusammen als Bild eines binären linearen Systems L:Hom₂(X,A)→(Λ² A)⁶ plus die puren Bedingungen. Der Bildvektor des generischen Generators ist A₀+zA₁ mit binären A_i. Weil das Bild von L über F die Skalarkörpererweiterung seines binären Bildes ist, liegen beide A_i einzeln im binären Bild. Wähle binäre Urbilder φ_i. Ihre Kombination hat die verlangten Keile; sie unterscheidet sich vom Ausgangsgenerator nur um eine farbweise Nullkeil-H-Abbildung. Diese bilden einen binären Raum der Dimension drei (§5). Der generische H-Raum ist somit die F-Spanne der drei konstanten Abbildungen und φ₀+zφ₁. Auf dem gemeinsamen Kern der drei Konstanten (binäre Dimension vier) muss dieses 3×4-Bündel generisch Rang drei haben.

Hier ist der fehlende nächste Schritt besonders klar: Es muss entschieden werden, ob ein solches binäres Bündel mit den **tatsächlich selben** reinen Endpunkten (in der j=13-Zeile spannen die Inaktiven X ganz, ihre hohen Farbspannen sind je acht-dimensional) und den acht aktiven Brent-Produkten verträglich ist. Die jetzigen Tests verwenden deren gemeinsamen Keil- und Ausgabespann, lösen aber noch nicht die vollständigen Gleichungen der rohen rechten Vertreter. Es liegt kein binärer 64er und kein vollständiger Ausschluss von π′=4 vor.

**Geltungsbereich des Transfers.** Der gemeinsame-Normalenpunkt-Schluss funktioniert bei π′=3 mit L=0 ebenfalls, sofern alle weiteren Defektgeneratoren in derselben Keilbild-Bedingung erfasst sind und die Auswertung surjektiv ist; die allgemeine π′=3-Lage mit zusätzlichen Y/Ω wurde hier nicht bearbeitet.

## Reproduktion

**Nachgerechnet.** Der ZIP-Anhang enthält den übernommenen 73-Zeilen-Eingang `input.jsonl`, die unabhängigen endlichen Tests, beide neu erzeugten Restregister und alle Referenztexte. `run.sh` führt `universal.py`, den ersten Filter, den gemeinsamen Kontraktionsfilter und die Zusammenfassung aus und vergleicht **alle sechs Ausgaben einschließlich der zwei vollständigen JSONL-Dateien byteweise**. Nur Python 3 (Standardbibliothek) und Bash werden benötigt. Alle Dimensionen und Schlüsselzählungen werden mit binärer Ganzzahlarithmetik berechnet; die endliche Typenliste der rationalen Verhältnisse ist in §5 hergeleitet. Keine Zufallsfilter, keine MILP-Negative. Voller Prüflauf mit PYTHONSAFEPATH=1: 16,725 Sekunden, Exitcode 0, sämtliche Referenzvergleiche stimmen.

Keine Repo-Änderung, kein Lean-Bau, keine Fremdmodell-Anfragen. Kein anderer π′-Fall und keine andere Breite untersucht.
