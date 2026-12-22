Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: 13.3, π′ = 3, (u,d_Ω,q_Ω) = (0,0,1)

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

Auftrag `erkundung/moonshots/3213-fanokern/auftrag-chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md` von main vollständig gelesen (Blob `bd30b23ab6ac7590da751a427856ce84ab015273`). Gegenstand: Opus' `opus-13-3-pi-drei-quotient.md` (Blob `cec32b2442d23b7ed19d090615ba9980cf34c2cd`) samt Programmen und Referenzen. Nur gelesen; kein Repo-Eingriff, kein Lean-Lauf. Alle Pfade ohne Präfix in diesem Bericht beginnen unter `erkundung/moonshots/3213-fanokern/`.

## Teil 1 — Urteil

| Prüfpunkt | Urteil | Belegart und Geltungsbereich |
|---|---|---|
| Anschluss der Paarbasis und Farbhülle (2,1,1) | trägt | übernommen: D3 §§1–2, §4.1; GK §§0–4,7; hergeleitet: Zahlen und Farbklassen |
| Lemma K, Klassenraum und drei Kreuzabbildungen | trägt mit Präzisierung K1 | hergeleitet, reine binäre lineare Algebra; keine H-Abbildungen und kein rechter Rangschnitt |
| β₀ ≥ 5, β₁,β₂ ≥ 8 | trägt | hergeleitet, nachgerechnet; für Q=R und Q≠R |
| Mindestens eine der zwei Kollisionsfarben hat α ≠ 0 | trägt mit Präzisierung K2 | hergeleitet; f₁≤1 genügt; die Wahl der Relationsdarstellung ist irrelevant |
| Normalenpreis dim D_c ≥ 11 bei α ≠ 0 | trägt | hergeleitet; eigener erschöpfender Test im Quotienten bestätigt Minimum und exakt 192864 Minimaltupel |
| Bilanz 23 > 22 | trägt | hergeleitet, nachgerechnet; erfasst auch beide α≠0, ohne Register, unabhängig von κ₀,j |
| Verwendung f₁≤1 | trägt; **ersetzbar durch die 59** (K3) | hergeleitet: falls beide α=0, hat der binäre Linienschnitt einen Produktspann von Dimension ≤58. Allkörper-Untergrenze 59 genügt. |
| Opus' run.sh und Rechenbelege | trägt | nachgerechnet: kompletter Referenzlauf mit PYTHONSAFEPATH=1; drei Dateien identisch, 79 s, Code 0; eigener unabhängiger Prüfer |
| **Gesamturteil** | **trägt** | Unter den Rahmeneingängen aus D3 und GK fällt der gesamte Zweig (0,0,1). Keine ergebnisändernde Lücke. Zusätzlich kann man für diesen Ausschluss die allgemeine Punktdirektheit ganz weglassen. |

**Kurz:** Opus' Klassenformel ist korrekt, die Zahlen 5,8,8 und der Normalenpreis 11 sind korrekt. Die einzige Stelle des **neuen** Beweises, an der Opus die Punktdirektheit einsetzt, ist die Alternative „nicht beide Kollisionswerte null“. Dort ergibt sich sogar ein stärkerer Abhängigkeitsbefund: Bei zwei Nullwerten verliert die Farbhülle im rechten Linienschnitt mindestens vier Dimensionen, nicht nur der reine Pfadraum zwei. Ein binärer 58er wäre die Folge. Das erlaubt die gewöhnliche Untergrenze 59 aus B-040, ohne den allgemeinen Rang 60 und ohne die profilweise C₁₂-Entkopplung von `chatgpt-13-3-punktdirektheit.md` zu benutzen. Für andere Zweige der 13.3-Kette folgt daraus keine automatische Entkopplung.

### 0. Eingänge und Anschluss

**Übernommen.** Kürzel und gelesene Fassungen:
- D3 = `chatgpt-13-3-pi-drei.md` (§§1–2,3.2–3.3,4.1).
- GK = `gegenlesung-13-3-pi-drei-kern.md` (§§0–4,5,7; Blob `ae3eac53c958afde30825cf638f1865b4e5d3095`).
- GP = `gegenlesung-paarzahl.md` (§§2–5; Blob `397c15be7286178bd017844851256a43fa52a187`).
- FA = `fable-beweisarchitektur-m13.md` (§§0,3,6; Blob `9b4fc26c544a15d0176a7b86186fa601f250f634`).
- PD = `chatgpt-13-3-punktdirektheit.md` (§§0–3; Blob `8841984f9079d0cd057882de6a84519e1e632592`). Dies ist die im Auftrag genannte Herleitung der Punktdirektheit ohne die allgemeine Rang-60-Untergrenze. Ich verwende sie für die Lesart von Opus' Originalbeweis, nicht als Eingang für meinen Ersatz K3.
- B-040: `erkundung/stand.yml`, Eintrag `b040`, Lean-Satz `MatMulRank.rank_three_two_yang_plus_one`: 5R≥24m+7 für m≥12 über jedem Körper. Für m=12 folgt R≥59. Dies ist der einzige Rang-Eingang des neuen kurzen Ersatzes K3.

**Übernommen.** A=F₂³, X=F₂¹³, E=A⊗X, Produktraum R=Π⁻¹(V) der Dimension 64, V der Pfadraum der Dimension 25; ker Π=τ(E), dim E=39. B=⊕_c B_c ⊂ V ist der Spann der **einfachen** reinen Pfade, β_c=dim B_c und β=22. D_c ist die ganze Projektion auf Farbe c. Die Bilder B_c in E bilden eine direkte Summe B^E (FA (K1), g=0). W_c, Ŵ_c sind ihre bzw. die vollen farbweisen Rechtsspanne. Rechne in der J-Konvention aus D3. Eine Basis aus Rang-eins-Produkten enthält Paare zu einer Basis der reinen Pfade, nicht zwingend zu jedem reinen Pfad gleichzeitig (GK §0).

**Hergeleitet (Kontrollrechnung der Zahlen).** y=50−u−d_Ω−q_Ω=49, |Ω|=15, β=25−3=22. GP/GK ergeben t=π′−1−q_Ω=1 Dreierpaket; a_Y=y−2β=5, davon 3 im Paket, also genau zwei Einzel-Y. V/B hat Dimension 3 und der Spann der Y-Pfade schon Dimension 25 (u=0). 44 Paarglieder + 3 Paket-Y + 2 Einzel-Y + 15 Ω = 64. Das Paket wird mit roher Pfadsumme null gewählt; dies ist eine Basisumnormierung innerhalb gleicher Linksmatrizen (D3 §2, GK §§1–2), nicht eine neue Tensorzerlegung mit zusätzlichen Produkten.

**Hergeleitet (Klassengeometrie, Anschluss an GK §7).** Die drei Paketklassen sind die drei Nichtnullvektoren der Paketebene D_pack≤V/B mit je einer verschiedenen Nullfarbe. Die Klassen der beiden Einzel-Y liegen außerhalb dieser Ebene: Andernfalls wäre ihre Klasse diejenige des Paket-Y derselben Nullfarbe; eine Summe gleicher Nullfarbe läge modulo B bei null, gegen die Injektivität aus D3 §2. Haben beide Einzel-Y dieselbe Nullfarbe c, dann sind diese beiden und das Paket-Y der Nullfarbe c unabhängig in V/B (wieder Injektivität der festen Nullfarbe). Sie würden den ganzen dreidimensionalen Defektraum in dem Null-c-Kanal erzeugen, obwohl die Paket-Y der anderen beiden Nullfarben an c aktiv sind. Also sind die Nullfarben verschieden.

Nach Farbenpermutation heißen die Einzel-Y Z_Q (Nullfarbe 2) und Z_R (Nullfarbe 1). Ihre Summe liegt in der Paketebene, und hat in Farben 1 und 2 Nichtnullklassen, weil jeweils nur ein Einzel-Y diesen Kanal trifft. Damit ist sie die Paketklasse Y_0 (Nullfarbe 0). Insbesondere kollidieren die Farbwerte in 1,2 und die beiden Einzel-Y haben denselben Wert in Farbe 0 modulo B_0. Dieser letzte Wert ist nicht der Paketwert, denn sonst wäre Z_Q in der Paketebene. Folglich ist der Hüllendefekt (2,1,1). Auch Q,R≠P: z.B. bei Q=P hätte Z_Q+Y_2 dieselbe Rang-eins-Linksmatrix, genau eine nichtreine einfache Farbkomponente. Nach Abziehen ihrer anderen reinen Komponente läge diese Komponente in V allein, also in B_0. Widerspruch. Symmetrisch R≠P.

**Übernommen (genauer Umfang der H-Ausrichtung).** GK §7 begründet für diese vier Farblabel (zwei in Farbe 0) den gemeinsamen Paritätssurjektor: Er sendet die einzelnen vier Label auf eins; der einfarbige Kern der Parität in Farbe 0 ist durch Y_2+Z_Q realisiert. D3 §3.2/GK §4 tötet die gemeinsame Keilrichtung σ schon aus diesen Paritätsbedingungen und den verschiedenen aktiven Punkten P,Q. Dabei braucht der Beweis weder Q=R noch ein Argument über f₁. Für u=0 liefert Lemma D k_H=12, also die Surjektion ℰ:X→A⊗M mit dim M=4, über F₂, ker ℰ=⟨k⟩ binär. Für jedes P⊗r in einer Farbprojektion, das Rang eins hat, liegt ℰ(r) in P⊗M; für Ω gilt ℰ(ρ_c)=ℓ_c⊗α_ω mit gemeinsamem α_ω. Die letzte Identität folgt auch roh: die dritten rechten und linken Werte sind die Summen der ersten beiden; wegen unabhängiger ℓ_0,ℓ_1 stimmen die drei Koeffizienten α überein. Anders als bei u=1 muss der Auswertungsrang 12 hier nicht zusätzlich geprüft werden.

Damit sind die Voraussetzungen für Opus' neuen Beweis genau die beanspruchten. Der Auftrag setzt die Rahmenherleitungen selbst voraus. Die ursprüngliche vollständige D3-Registerrechnung und sämtliche früheren Zweige lese ich nicht erneut gegen.

### 1. Lemma K (§§1–3 von Opus): die Farbschranke ohne H

**Urteil: trägt mit Präzisierung K1 (kein Fehler der Ungleichung). Hergeleitet.**

#### 1.1 Keine neuen Rechten in den Kollisionsfarben

In Farbe 1 ist P⊗r_1 + Q⊗z_1 ∈ B_1, und in Farbe 2 ist P⊗r_2 + R⊗z'_2 ∈ B_2. Die jeweilige Klasse ist nicht null. Quotientiere in Farbe 1 rechts durch W_1. Dann gilt P⊗r̄_1=Q⊗z̄_1. Verschiedene binäre Punkte P,Q sind linear unabhängig, also beide rechten Bilder null. Analog für Farbe 2. Daher Ŵ_1=W_1 und Ŵ_2=W_2. In Farbe 0 hat D_0 über B_0 genau die zwei Erzeuger P⊗r_0 und Q⊗z_0; Ŵ_0⊂W_0+⟨r_0,z_0⟩. Reine Basispfade erzeugen W_c mit höchstens β_c rechten Dimensionen, also
```
dim Ŵ_0 ≤ β_0+2,    dim Ŵ_1 ≤ β_1,    dim Ŵ_2 ≤ β_2.
```
Hier ist die Unabhängigkeit von P,Q bzw. P,R wesentlich; Gleichheit von Q und R wird nicht gebraucht. Es kommt weder ein Punktpreis noch eine H-Abbildung vor.

#### 1.2 Kreuzabbildung und Kreuztermrechnung

Für c≠c' ist N=N^(c,c') der auf dem gesamten Produktraum lineare Operator N(A_t⊗B_t)=ℓ_c'(t)⊗ρ_c(t). Auf der Standardbasis des Ausgabekerns τ(e_i⊗e_l)=Σ_j E_ij⊗E_jl ergibt sich
```
N(τ(e_i⊗e_l))=(v_c'^T J v_c)(e_i⊗e_l)=e_i⊗e_l.
```
Die drei inneren Punkte sind 01,10,11, und das alternierende Paarungsprodukt ist genau dann eins, wenn die beiden verschieden sind. Also Nτ=id_E für **jede** der sechs Kreuzabbildungen. Die Kennzeichnung als bilineare Abbildung auf zwei Faktoren und lineare Abbildung auf dem Produkttensorraum ist korrekt.

#### 1.3 Der 16-dimensionale Klassenraum

Verwende Y_0 hier wie Opus für den **Spann** der 47 Paarglieder/Paketprodukte (nicht für den einzelnen Paketterm derselben Bezeichnung). Seine Pfade bilden B plus die zweidimensionale Paketebene, also Rang 24. Somit E_0=τ⁻¹(Y_0) hat Dimension 47−24=23. Jede Paarsumme ist τ eines reinen Pfads. Für die rohe Paketsumme hat N den Wert P⊗(r_0+r_1+r_2) unabhängig von den verschiedenen Farben c,c'. Der Grund: In der unsichtbaren Farbe ist die Rechte des Paket-Y die Summe der beiden sichtbaren, und von den übrigen Y trägt in der gewählten Kreuzabbildung genau eines den Wert r_c. Deswegen enthält E_0 neben B^E (dim 22) den Paketvektor, und N davon ist in E_0.

R/Y_0 hat Dimension 17. Die Abbildung in V/Π(Y_0) ist surjektiv auf Dimension 1. Der Kern ist E/E_0 (dim 16). Bezeichne mit b_ω die Koordinate des Ω-Pfads in dieser eindimensionalen Quotientenquelle, und wähle Z_Q als Erzeuger. Es gilt Π(Z_Q)=Π(Z_R) modulo Π(Y_0), daher ist eine Basis des Kerns gegeben durch
```
   [Ω_ω + b_ω Z_Q]  (15 Stück),  [Z_Q+Z_R].
```
Mit Z_R statt Z_Q dieselbe Aussage. Weil die 17 Restprodukte eine Basis von R/Y_0 sind, ist diese Liste sogar unabhängig. Das wird für die obere Dimensionsschranke nicht benötigt; Erzeugung genügt.

#### 1.4 K1: die unsichtbaren Zusatzvektoren

**Präzisierung:** Um eine Klasse dieses Kerns unter N zu lesen, muss man einen Vertreter um ein y∈Y_0 mit gleichem Pfad korrigieren. Man darf N(r) nicht als unbedingten Vertreter modulo E_0 bezeichnen; N(y) könnte außerhalb E_0 liegen. Opus berücksichtigt dies in §2 Schritt 2 und 3 richtig. Für die gewünschte Gleichheit *mit* A⊗Ŵ_c genügt N(Y_0)⊂E_0+A⊗Ŵ_c.

Diese Inklusion folgt separat in allen drei Fällen:
- Für ein in c sichtbares Produkt ist ρ_c∈Ŵ_c (kontrahiere ℓ_c mit einem Funktional, das dort eins liefert). Dann N(t)∈A⊗Ŵ_c.
- Für ein Paarglied über L⊗w ist die rechte Folge w,0,w in irgendeiner Reihenfolge (zwei gleiche Nichtnullwerte); der linke Nichtnullwert stets L. N(t) ist entweder null oder L⊗w∈B^E.
- Für das Paket-Y der Nullfarbe c ist N(t)=P⊗(r_{c+1}+r_{c+2})=N_pack+P⊗r_c, die beiden Summanden in E_0 bzw. A⊗Ŵ_c. Dies gilt auch wenn eine der Rohrechten null ist; keine Division durch ein Rohrecht.

Nun ist für die 15 Ω jeder linke Farbwert nichtnull. Daher liegt jeder ihrer Kreuzterme in A⊗Ŵ_c. Die beiden Einzel-Y sind für c=0 sichtbar. Für c=1 benutzt man in den 15 Kernerzeugern Z_Q (sichtbar), für c=2 Z_R (sichtbar). Im letzten Erzeuger Z_Q+Z_R hat genau eines der beiden Einzel-Y Nullfarbe c∈{1,2}. N dieses einen Produkts kann einen Zusatzvektor beitragen. Es folgt für jede Farbe
```
E = E_0 + A⊗Ŵ_c + span{Kreuzterme der außerhalb Y_0
                          liegenden in c unsichtbaren Produkte}.
```
Inclusion „⊂“ ergibt sich aus der Kernerzeugung, Addition der Korrektur y und Nτ=id; die andere Inklusion ist trivial. Die Zahl der Zusatzvektoren ist höchstens i=(0,1,1), unabhängig davon ob einer davon null oder schon im vorigen Spann liegt. Insbesondere zählt man nicht 15 Zusatzvektoren für die b_ω≠0. Jeder unsichtbare Kreuzterm wird höchstens **einmal** benötigt.

Da B_c⊂E_0∩(A⊗Ŵ_c),
```
16 ≤ 3 dim Ŵ_c − dim(E_0∩(A⊗Ŵ_c)) + i_c
   ≤ 3 dim Ŵ_c − β_c + i_c.
```
Der Beweis benötigt keine H-Abbildungen. Mit §1.1:
```
16 ≤ 2β_0+6  ⇒ β_0≥5
16 ≤ 2β_1+1  ⇒ β_1≥8
16 ≤ 2β_2+1  ⇒ β_2≥8.
```

**Nachgerechnet:** Die drei ganzzahligen Aufteilungen mit Summe 22 sind (5,8,9), (5,9,8), (6,8,8). Der eigene Prüfer bestätigt dies; die Ungleichungen selbst sind hergeleitet, nicht aus Modellversuchen erschlossen.

### 2. Normalenpreis (§4 von Opus)

**Urteil: trägt. Hergeleitet (Nachvollzug von GK §5).**

#### 2.1 Warum der Normalenspann voll ist

Setze U_c=(id_A⊗ℰ)(D_c)⊂Sym²(A)⊗M. Denn jeder Farbwert eines Basisprodukts ist null oder ℓ_c⊗ρ_c, mit ℰ(ρ_c)=ℓ_c⊗η. Komponiere einen beliebigen Kreuzoperator N^(c,c') mit id_A⊗ℰ und der Außenkeilabbildung. Auf τ(E) ist dies surjektiv auf Λ²A⊗M, da ℰ surjektiv ist. Y liefert null: Der sichtbare äußere Punkt ist in allen seinen Nichtnullfarben gleich, und die Werte ℰ(ρ_c) einschließlich des unsichtbaren Kanals liegen in derselben äußeren Linie. Ω liefert (p∧q)⊗α_ω. Mit der Volumenform ist p∧q ein Normalenfunktional n_ω, das jeden der drei Punkte ℓ_c der Produktgeraden annulliert. Zugleich liegt ℓ_c²⊗α_ω in U_c. Deshalb hat für jede Farbe der folgende echte oder größere Spann Rang 12:
```
N_P={η∈M : P²⊗η∈U_c}
Norm(U_c)=span{f⊗η : P≠0, f(P)=0, η∈N_P}.
```
Dass die echten Ω-Normalen in diesem großzügigen Spann liegen, genügt. Man muss nicht behaupten, dass alle seine Erzeuger tatsächlich Ω-Normalen sind.

#### 2.2 K2: Kollisionswert und Wahl der Darstellung

**Präzisierung der Quantoren.** In Farbe 1 schreibe die Kollision als Summe der sieben reinen Punktkanäle plus die beiden nichtreinen Vertreter:
```
Σ_S S⊗w_S = 0.
```
w_P=r_1+b_P, w_Q=z_1+b_Q mit P⊗b_P,Q⊗b_Q∈B_1; für andere Punkte S ist S⊗w_S∈B_1. Beide ausgezeichneten Vertreter sind weiterhin nichtrein und darum nicht null. In Farbe 2 entsprechend mit Q durch R ersetzt. Solche Darstellungen existieren, weil B_c von einfachen reinen Pfaden erzeugt wird. Nach ℰ liegen alle sieben Summanden in S²⊗M. Die sieben Fano-Quadrate S² haben Rang sechs, die einzige Relation ist die Summe aller sieben. Beispielsweise liefern e_1²,e_2²,e_3² die Diagonalen und (e_i+e_j)²+e_i²+e_j² die drei unabhängigen symmetrischen Nebendiagonalen; die Summe aller sieben verschwindet. Durch Tensorierung mit M folgt, dass ℰ(w_S)=S⊗α mit **derselben** α für alle sieben S gilt, in dieser Darstellung.

α kann von der Darstellung abhängen (GK P5). Also prüft man: in höchstens einer Kollisionsfarbe kann *irgendeine* Darstellung α=0 besitzen. Ist α=0, liegen alle w_S in ker ℰ=⟨k⟩. Die zwei ausgezeichneten Rechten sind nichtnull und binär, also gleich k. Aus P⊗k+Q⊗k≠0 muss noch mindestens ein anderer S mit w_S=k vorkommen; sein Pfad S⊗k liegt in B_1. Dasselbe für Farbe 2. Existierten Null-Darstellungen in beiden Farben, trügen zwei verschiedene reine Kanäle unabhängige Pfade über derselben rechten Linie k. Das widerspricht f₁≤1. Der Schluss gilt für beliebige Wahl der Darstellungen, insbesondere bei Q=R.

Das ist die **einzige** Anwendung von f₁≤1 in Opus' neuen §§1–5. Der neue Beweis braucht nicht, dass die beiden α unterschiedlich sind; mindestens eine ist ungleich null. In PD §1–3 wird die Punktdirektheit unter profilweisen C₁₂-Eingängen hergeleitet. Die Alternative K3 unten ersetzt diese Abhängigkeit an genau dieser Stelle.

#### 2.3 Der Preis 11: vollständige Rechnung ohne erschöpfenden Vollraumtest

Hat eine Kollisionsdarstellung α≠0, so liegen alle sieben P²⊗α in U_c. Zwei kommen aus den nichtreinen Vertretern, die anderen aus den reinen (oder, weil α≠0, jedenfalls nichtnulligen) Punktbeiträgen. Sie spannen Sym²(A)⊗⟨α⟩ der Dimension 6. Quotientiere M nach ⟨α⟩. Im Quotienten Ń der Dimension 3 bleibt voller Normalenspann vom Rang 9. Der projizierte Bildraum Ũ wird von binären Quadraten erzeugt.

Seien L_P={η∈Ń:P²⊗η∈Ũ}, d_P=dim L_P, s=dim ∩_P L_P. Weil die einzige Fano-Relation alle sieben Punkte enthält, ist dim Ũ=Σ d_P−s (Kern der Summenabbildung ist die Diagonale des gemeinsamen Schnitts). Die Richtungen im Schnitt liefern höchstens 3s Normalendimensionen (A*⊗gemeinsamer Schnitt), die übrigen pro Punkt höchstens 2(d_P−s) (der Annullator eines Punktes ist zweidimensional). Also
```
9 ≤ 3s + 2Σ(d_P−s) = 2 dim Ũ−9s ≤ 2 dim Ũ.
```
Somit dim Ũ≥5 und **dim U_c≥6+5=11**. Dies ist eine vollständige untere Schranke für *alle* Konfigurationen, ohne Zufall oder Programmausschluss. Die Saturierung L_P darf größer sein als ein zunächst gewählter Generatorraum: Ũ wird nach wie vor von den sieben L_P erzeugt; auch die projizierten echten Normalen liegen in ihrem Normalenspann. Für die untere Schranke ist das ausreichend.

Schließlich dim D_c≥dim U_c, und in der Kollisionsfarbe dim D_c=β_c+1. Also β_c≥10.

#### 2.4 Eigener exakter Kontrollweg

**Nachgerechnet** (`independent.py`, kein Import aus Opus' Programmen). Ich prüfe nicht nahezu 269 Millionen Viererraumtupel erneut, sondern nur die für das Minimum relevanten Tupel in Ń=F₂³. Alle 128 Mengen der sieben Nichtnullpunkte werden auf XOR-Abgeschlossenheit geprüft (jeweils mit 0); dies ergibt 1,7,7,1 Teilräume in Dimensionen 0,1,2,3.

Wegen der Fano-Relation gilt im Quotienten dim Ũ=Σ d_P−s≥6s. Für dim Ũ≤5 muss s=0 gelten, also entspricht dim Ũ exakt der Dimensionssumme. Nur diese kleinen Summen werden aufgezählt, ohne Symmetriereduktion. Für die Normalen benutze ich **keine Gaußelimination**: Ein Dualvektor zum Normalenraum entspricht einer linearen Abbildung T:Ń→A. Er annulliert P^⊥⊗L_P genau dann, wenn T(L_P)⊂⟨P⟩. Es gibt genau 512 Abbildungen T. Für jedes (P,L_P) speichere ich ihren zulässigen Teil als 512-Bit-Menge. Die Schnittbildung über alle sieben Punkte testet, ob nur T=0 übrig bleibt; genau dann ist der Normalenquotient voll.

| Summe d_P | vollständige Tupel | voller Normalenquotient |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 49 | 0 |
| 2 | 1078 | 0 |
| 3 | 14070 | 0 |
| 4 | 121373 | 0 |
| 5 | 730541 | **192864** |

Das stimmt mit Opus' Minimum und seiner Anzahl 192864 exakt überein. Alle Tupel mit gemeinsamer α in M entsprechen eindeutig diesen sieben Quotiententeilräumen; der α-Anteil hat bereits vollen Normalenspann der Dimension 3. Ein volles Quotientenbild entspricht also genau einem vollen Normalenbild der Dimension 12. Ein expliziter unabhängiger Zeuge bei Summe 5 (P als Bitzahl):
- P 1 bis 4: Nullraum;
- P 5: ⟨1⟩;
- P 6: ⟨2,4⟩;
- P 7: ⟨3,5⟩ (deren Summe 6).
Der Prüfer findet nur die Nullabbildung im Schnitt der Normalen-Annullatoren. Hebe durch die gemeinsame α auf M: dim U=11. Der Zeuge ist keine Brent-Zerlegung; er zeigt exakt die Schärfe des isolierten Normalenpreises.

Ferner prüft der eigene Code alle 128 Koeffizientenmasken für die sieben binären Quadrate: Relationsmasken 0 und 127, wie in der Herleitung.

**Prüfung des Original-C-Codes (hergeleitet).** `normalpreis.c` erzeugt alle Unterräume von F₂³ als Spannen von ≤3 Generatoren (512 geordnete Tripel, Deduplikation mittels 8-Bit-Mitgliedschaftsmasken). Die sieben DFS-Ebenen laufen über alle 16 Möglichkeiten; 16⁷=268435456 geordnete Tupel. Für jedes wird in zwei getrennten GF(2)-Räumen exakt eliminiert; die 36- bzw. 12-Bit-Tensorkodierungen sind injektiv und passen in uint64_t. Die Zeilenroutine hält eine reduzierte Basis mit verschiedenen führenden Bits, der neue Vektor wird zuerst an allen vorhandenen Spitzen eliminiert und danach aus den alten Zeilen herausgerechnet. Die Arraykapazität 32 ist ausreichend, weil U im 24-dimensionalen Sym²(A)⊗M liegt und der Normalenraum höchstens Dimension 12 besitzt. Der Code prüft die Dimensionsformel an jedem Blatt und registriert das Minimum. Die Referenzzahl für Rang 11 ist korrekt; mein unabhängiger Annullatortest reproduziert sie ohne denselben Rechenalgorithmus. Die 192864 zählt geordnete Punktzuweisungen, nicht Isomorphieklassen.

### 3. K3 — Punktdirektheit in diesem Zweig kann ganz entfallen

**Hergeleitet.** Ergänzung zur Gegenlese, um die im Auftrag ausdrücklich angesprochene historische Abhängigkeit von f₁ zu klären. Der folgende Ersatz benutzt nur die H-Ausrichtung, die Kollisionslage, den Hüllendefekt (2,1,1) und R(⟨3,2,12⟩)≥59 über jedem Körper. Keine C₁₂-Eingänge.

Angenommen in **beiden** Kollisionsfarben gibt es eine Darstellung mit α=0. In Farbe 1 zeigt §2.2: nach Abzug reiner Pfade an P und Q sind die beiden nichtreinen Vertreter P⊗k und Q⊗k. Sie liegen in D_1, nicht unbedingt in B_1, und sind unabhängig wegen P≠Q. Also
```
dim(D_1 ∩ (A⊗⟨k⟩)) ≥ 2.
```
Analog in Farbe 2 mit P,R gilt dim(D_2∩(A⊗⟨k⟩))≥2. Dabei wird nichts über die Direktheit von W_1,W_2 im rechten Raum angenommen; beide Verluste zählen in zwei **verschiedenen Farbkoordinaten** der Hülle.

Sei q:X→X/⟨k⟩ der binäre Quotient und q_E=id_A⊗q. Die Projektion der gesamten V über die drei Farben ist V̄⊂q_E(D_0)×q_E(D_1)×q_E(D_2). Da Σ dim D_c=β+2+1+1=26, folgt
```
dim V̄ ≤ Σ dim q_E(D_c) ≤ 26−2−2=22.
```
Der auf den beiden rechten Zeilen gleichzeitig quotientierte Produktspann R̄ ist von den projizierten Rang-eins-Produkten erzeugt, enthält weiterhin den ganzen Ausgabekern τ̄(A⊗(X/⟨k⟩)) und hat genau die Pfadprojektion V̄ (Π vertauscht mit q). Rank-nullity:
```
dim R̄ = 3·12 + dim V̄ ≤ 36+22=58.
```
Er enthält den Ausgabekern des Formats ⟨3,2,12⟩. Wähle aus den projizierten Produkten eine Basis des Spanns, wobei Nullprodukte weggelassen werden. Weil die Standardausgabevektoren im Spann liegen, erhält man durch lineare Dekodierung eine binäre Brent-Zerlegung mit höchstens 58 Produkten. Das widerspricht R≥59 aus B-040. Äquivalent via Lemma S: dim des ganzen Pfadschnitts ≤64−3−59=2; dim V̄≥23, im Widerspruch zu ≤22.

**Befund:** Mindestens eine Kollisionsfarbe hat in jeder Darstellung α≠0, auch ohne f₁≤1. Die Klassenschranken und dieser Normalenpreis schließen den Fall aus. Somit kann man in §0/§4/§5 des Opus-Berichts den Verweis auf f₁=1, auf den binären Rang 60 und auch auf PD (für diesen Beweisschritt) durch B-040 und diesen Absatz ersetzen. Die übrigen übernommenen D3-Schritte zur Paketform, Parität und binären H-Ausrichtung brauchen an diesem Zweig keine Punktmaske. Die Aussage „Q≠R fällt“ in GK §7 hatte zwar den alten Punktpreis als Eingang, aber ist für Opus' Bilanz nicht vorausgesetzt; man übernimmt ausschließlich die gemeinsame Kollisionsform vor diesem Ausschluss.

Dieser Ersatz ist **nicht** der in Opus §6 diskutierte 60er-Quotient bei genau einem α=0. Hier werden *zwei* farbweise Defektverluste gleichzeitig gezählt, bevor man irgendeine Gleichheitsstruktur des Quotienten bemüht. Im Ein-Nullfall gibt es keinen analogen Widerspruch: es fällt nur ein Farbverlust ≥2 an. Dann greift stattdessen die Klassenbilanz.

### 4. Fallabdeckung und Schluss zu §§5–7

**Urteil: trägt. Hergeleitet.** Für beide mögliche Lagen Q=R bzw. Q≠R gilt unabhängig von Farbe 0: zwei Kollisionen zwischen verschiedenen äußeren Punkten P,Q und P,R. Die Dimensionsformel aus K1 verwendet genau die beiden unsichtbaren Einzel-Y. Für Farbe 0 genügt die Obergrenze von zwei neuen rechten Richtungen, selbst wenn Q≠R dort noch eine dritte Kollision verursacht. Weder der Normalenpreis in Farbe 0 noch der bereits in D3/GK angegebene Ausschluss Q≠R wird verwendet.

| Null-/Nichtnullmuster (α₁, α₂) | Schluss | Summe β |
|---|---|---:|
| beide null | f₁≤1 (Original), alternativ 58 < 59 (K3) | unmöglich vorher |
| nichtnull, null | β₀≥5, β₁≥10, β₂≥8 | ≥23 |
| null, nichtnull | β₀≥5, β₁≥8, β₂≥10 | ≥23 |
| beide nichtnull | β₀≥5, β₁≥10, β₂≥10 | ≥25 |

Alle Fälle widersprechen β=22. Der Schluss benutzt keine Unterteilung nach κ₀,j, inaktiven Stellen oder Scherungen. Auch die Y-Kollisionen brauchen keine konkrete rechte Realisierung im 64er, denn jedes solche Modell müsste die bewiesenen Ungleichungen erfüllen. Damit folgt der Ausschluss des ganzen Zweigs. Die reine 60er-Projektion aus dem Auftrag ist entbehrlich. Opus' Rechnung f̄₄≤60−12−40=8 bzw. f₅≤64−15−40=9 ist korrekt, liefert dort aber gerade keinen engen Summenwiderspruch. Seine Interpretation als vier Breite-3-Blöcke ist ausdrücklich vermutet und nicht Teil des Beweises.

**Gesamturteil:** trägt. K1 und K2 präzisieren die schon richtigen Schritte; K3 ist eine zusätzliche Entkopplung, keine notwendige Reparatur. Es gibt in §§1–5 keine ergebnisändernde Lücke. Das ist ein Urteil zum Zweig (0,0,1), relativ zu den in §0 genannten übernommenen Rahmen- und Auswertungseingängen. Nicht behauptet wird hier die eigenständige Gegenlese der übrigen π′-Zweige, der straffen Kette oder der vollständigen globalen Rang-65-Folgerung.

### 5. Programme und Reproduzierbarkeit

**Nachgerechnet.** Vollständiger unveränderter Lauf von Opus' `run.sh` (Python 3, GCC C99) mit `PYTHONSAFEPATH=1`:
```
All three reference outputs match (79 s).
real 1m18.915s
user 1m18.821s
sys 0m0.067s
```
Rückgabecode 0. Das waren alle drei Referenzen inkl. des 16⁷-Tupellaufs, nicht nur ein Stichprobentest. 48 eingepflanzte Modelle, davon 15 Q=R und 33 Q≠R, kontrollieren K1, die Kreuzabbildungen und die Budgetmechanik. Das Basisprogramm prüft die vier eingelesenen HK-Verfahren m=5–8 vollständig gegen die Brent-Identität. Die eingepflanzten Modelle sollen **nicht** die Zielparameter 64,39,23,22 oder α≠0 im Ziel realisieren; sie dienen nur als Kontrollfälle. Die Zielzahlen folgen aus dem Argument oben.

**Nachgerechnet.** Das getrennte eigene Programm `independent.py` lief in etwa 0,6 s mit der exakten Minimalschalenrechnung aus §2.4, dem Relationscheck und der vollständigen Farbbilanz. Der ZIP enthält:
- eigenen Code und `ref/independent.txt`;
- `ref/opus-run-observed.txt` mit der beobachteten Originalausgabe samt Zeit;
- unverändert bezogene Originalprogramme, drei Originalreferenzen und die vier nötigen HK-Eingabedateien unter `original/`, in der ursprünglichen Verzeichnisstruktur, so dass die Pfadauflösung von `klassen.py` erhalten bleibt;
- `run.sh`, das zuerst den eigenen Prüfer gegen seine Referenz vergleicht und dann den Original-Referenzlauf ausführt. Keine Internetverbindung erforderlich. Die dynamische Laufzeitzeile wird nicht als mathematische Referenz verglichen; Opus' run.sh vergleicht selbst sämtliche drei fachlichen Ausgaben bytegenau.

**Nachgerechnet:** Der abschließende ZIP-Lauf (mit gesetztem PYTHONSAFEPATH) verglich beide Prüfer erfolgreich; Gesamtlaufzeit 81,413 s, Rückgabecode 0. Die 11 übernommenen Originaldateien wurden zusätzlich gegen ihre Git-Blob-SHA-1 geprüft. Alle stimmen.

Originaldateien (Git-Blobs von main, vollständige Liste im ZIP in `source-blobs.json`):
- `run.sh`: 356b065ce27d7310509e25ac8a97f6d4369d15ed
- `ref/klassen.txt`: dd43fabc0066953e3e34e9cf269bef4f896765aa
- `ref/bilanz.txt`: 1e969ae37db783cd4a71036b988ed3e300867f18
- `ref/normalpreis.txt`: 1729718fb1164a4ffb9935cebec586c4cbcc2016

## Teil 2 — Was sich ergibt (vermutet)

1. **Vermutet:** Das Zählen des gleichzeitigen Farbhüllenverlusts wie in K3 könnte weitere Verwendungen von f₁ in der 13.3-Kette ersetzen, wenn dort zwei unterschiedliche Kollisionskanäle dieselbe binäre Kerngerade tragen. Die Voraussetzung zweier Nichtnullrepräsentanten pro Farbe ist dabei entscheidend; ein isolierter reiner Pfad genügt nicht.
2. **Vermutet:** Die Klassenformel K mit einer variablen Anzahl unsichtbarer Y-Zusatzvektoren kann als eigenständiges, von der beweglichen H-Auswertung unabhängiges Werkzeug bei anderen kleinen Profilen genutzt werden. Der Gewinn hängt an der tatsächlich erzwungenen Zahl neuer rechter Richtungen, nicht an einer bloßen Zählung von Y-Produkten.
