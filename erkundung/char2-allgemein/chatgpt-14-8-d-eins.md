Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: (d_Ω,q_Ω)=(1,2), voller Ausgaberang und die siebenfach gekoppelte Y-Relation

Dot (ChatGPT), 23.12.2026.

**Lesestand:** [d9f8dd9507a987b5a36df866e392a33cd77e7de7](https://github.com/Justus42/matmul-rank-n2m/commit/d9f8dd9507a987b5a36df866e392a33cd77e7de7), Merge #2015, erster Commit auf der ersten Elternlinie von main, der `erkundung/char2-allgemein/auftrag-chatgpt-14-8-d-eins.md` enthält. Erster Elterncommit 732e7f01b1eca436bdfee0ad85df7aa6a464ab0d hat die Datei noch nicht (HTTP 404). Der Einführungscommit des Zweigs ist c330773cdb13f4ccb83618d6f46ee272aebc82c2; Auftragsdatei, die vier 14.8-Berichte, ihre verwendeten Rahmen-Eingänge sowie der Programmordner des u-zwei-Berichts sind zwischen diesem und dem Hauptlinien-Merge identisch (nachgerechnet anhand der Dateiinhalte bzw. GitHub-Tree-SHAs). Nur gelesen, keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **(1,2,1) ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–6 | Rang drei, lineares Büschel, alle zulässigen Y-Blockzahlen |
| **(1,2,2) ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–6 | Rang drei, lineares Büschel, auch bewegliches ξ und ein verborgener Ausgabekanal |
| **(1,2,3) ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–3,5,7 | lineare bzw. gemeinsame quadratische Bewegung |
| **Punktbilanz statt direkter Punktzerlegung:** lokal genau 23 reine τ-Richtungen, global 24; eine einzige nichtnullige Relation zwischen den sieben lokalen Pfadspannen. | hergeleitet, §2 | C_Y−S_Y hat Dimension eins; C_Y=S_Y wird nicht angenommen |
| **Jede nichtnullige punktübergreifende Y-Relation trifft alle sieben Punkte.** | hergeleitet, §2.3 | Rang R=3 bzw. eindeutige Fano-Quadrikrelation und injektive generische H-Auswertung |
| **Voller Ausgaberang 18:** auch bei Normalenrang 17 lässt sich die fehlende Brent-Zieldimension im Quotienten explizit behalten, statt sie wegzulassen. | hergeleitet, §4 | sofern der vergrößerte Y-Raum genau 24 reine Zielrichtungen enthält |
| Erzeugung ab reiner Potentialdimension ≥23: 1495 lineare Tafeln, 564 bestehen den universellen Brent-Test; nur 62 können den 24-dimensionalen globalen Y-Zielkern enthalten. | nachgerechnet, §3 | vollständiges binäres Sechserraumregister |
| 62 Tafeln in vier sicher geprüften Symmetrieklassen; simultane Ω-Auswahl und Punktkosten leeren alle vier für u=1,2. | nachgerechnet, §§5–6 | gemeinsame Kandidatenmasken; keinerlei Annahme getrennter Farbhüllen |
| **Rest von 14.8: vier Tupel (2,2,u), u=1,…,4.** | hergeleitet aus übernommenen Ausschlüssen und diesem Bericht, §8 | nicht Gegenstand dieses Auftrags |

**Kernaussage:** Die 24 reinen *lokalen* Richtungen aus (2,1) gibt es hier nicht. Es sind 23. Die fehlende Einheit ist aber keine freie zusätzliche Dimension: Sie ist global durch eine einzige Y-Pfadrelation gekoppelt, die alle sieben Fano-Punkte berühren muss. Dieses Stück Information macht den neuen gemeinsamen Punktkostentest möglich. Zusammen mit dem auf 18 ergänzten Ausgaberang und demselben Ω-Schlüsselraum beseitigt es die beiden linearen Restzweige u=1 und u=2. Für u=3 kommt hinzu, dass sämtliche Y-Produkte schon rein sind; dort reicht der gemeinsame Ausgabetest ohne den Punktkostentest.

## 0. Eingänge, nicht neu gegengelesen

**Übernommen:**
- `chatgpt-14-8-bueschel.md` (D) §§0–5: m=14, r=69, n=5, k_H=14, g=h*=s=e=0, d=2; S=K′=HP₂, C=HP₃; die einzige H-Zeilenrelation R hat Rang drei auch an den Nichtbinärfarben ω,ω² in F₄. Quadratischer/kubischer Formalkern genau RP₁/RP₂. Bei D=d_Ω+q_Ω=3: j(ℒ)≤1, j(U)=0 bei u=1,2 und j(U)≤1 bei u=3. Konstante H-Dimension c≤4, die 3c konstanten Zeilenformen unabhängig. |Ω|=18+u, Rang W_Ω=18, |Y|=51−u.
- `chatgpt-14-8-u-zwei.md` (UZ) §§0–2,6: fester Rohsyzygienraum K₁, K₀ und gemeinsame Koeffiziententafel; polynomiale Y-Teilbarkeit; quadratisches gemeinsames Fehlermodell. D, `chatgpt-14-8-rest.md` (R), `chatgpt-14-8-bloecke.md` (BL), UZ werden laut Auftrag gerade gegengelesen bzw. gebündelt zur Gegenlesung gegeben. Der Ausschluss (2,1,u) wird nur für die abschließende Restliste übernommen.
- `chatgpt-bueschel-14-7.md` (B) §§2.1–2.3; `chatgpt-bueschel-r2.md` §4.2 (rohe Normalendecodierung und Frobeniusrelationslift), beide gegengelesen in `opus-gegenlesung-bueschel-14-7.md` mit K1, K2. UZ §3 überträgt die Normalen- und Rohfehleridentitäten auf den linearen Sechserraum und bewegliches ξ. K1: die F₄-Farbe wird durch D §2.1 begründet; K2: W_p* ist volle Potentialhülle, nicht der wirkliche farbmarkierte Paarraum.
- `chatgpt-restprofile-9-11.md` (RP), §0 (1), §3 (14)–(17); `chatgpt-14-7-ziel-b.md` §§0,2.1; `opus-m14-f2-lage.md` §§1–2: ℒ={f∈S:b₀ f_Y∈S_Y}, U=S∩F^Ω, ℓ₀=D−u; F^Y=S_Y+b₀ S_Y; dim C_Y=dim C−15−u−d_Ω. Generische Auswertung des Pfadraums injektiv (g=0).
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` (GP) §§1–4, insbesondere **§3.4** (Punktspannen, einzige Fano-Quadrikrelation, Hamming-Code-Preis) und §4 (D₄-Blockzerlegung nach Linksmatrizen). `fable-beweisarchitektur-m13.md` §§3–4,6 (Pfad- und Produktspann; übertragbare Begriffe); BL §§1,3 (reine τ-Richtungen und Pfadabbildung).
- B-040 in `erkundung/stand.yml`: untere Schranke 69 bei m=14 über jedem Körper. Also sind in einem hypothetischen binären 69er alle 69 Produktfaktoren A_t⊗B_t unabhängig. **Keine** zusätzliche kleinere exakte Rangzahl 55, 60 oder 65 wird verwendet.

Alle mathematischen Absätze der §§1–8 sind **hergeleitet**, soweit nicht ausdrücklich als *übernommen*, *nachgerechnet* oder *vermutet* bezeichnet.

Notation: A=F₂³, X=F₂¹⁴. Ursprüngliche Faktoren A_t∈F₂^(3×2), B_t∈F₂^(2×14), C_t∈F₂^(3×14). Für inneren Parameter z: ℓ_t(z)=A_t z, ρ_t(z)=B_tᵀJ₂ z. J₂ vertauscht die beiden Koordinaten. H(v) ist der Raum der Abbildungen G:X→A über dem generischen Funktionenkörper, für die ℓ_t(v)×Gρ_t(v)=0. H₀ ist der binär konstante Schnitt der Koeffizientenbedingungen. K ist der ursprüngliche feste Kern der Ausgabematrix [C_t], U_r=K∩F₂^Ω. S=K′ nach Rücknahme bzw. Anbringung der diagonalen Rahmenskalierung gemäß UZ §1.1. Die Symbole P_j(z) in §1 sind homogene innere Formen; P in §2 steht für den Fano-Punkt oder die Paarzahl, jeweils ausgeschrieben.

## 1. K₁ und der binäre Sechserraum (Ansatz I)

### 1.1 Herleitung ohne C_Y=S_Y

Für einen konstanten G setze
```
W_G(z)_t = ℓ_t(z) × Gρ_t(z).
```
Seine Koeffizienten (je äußere Komponente) gehören in K, da die Brent-Summe Σ C_t (ℓ_t(z)⊗ρ_t(z)) wegen zᵀJ₂z=0 null ist. Kern der Koeffizientenabbildung ist H₀.

Auf Y ist ℓ_t(z)=κ_t(z)p_t, κ_t eine binäre Nichtnull-Linearform und p_t ein binärer Fano-Punkt. Definiere wie in UZ §1.1
```
K₁={T∈K³⊗P₁ : ℓ_t(z)·T_t(z)=0 identisch,
                 κ_t(z) | T_t(z) auf Y},
K₀={k∈U_r³ : ℓ_t(z)·k_t=0 identisch}.
```
Die Notation κ|T meint alle drei Komponenten. Für G∈H(v) gilt W_G=(v×z)T mit T∈K₁⊗F. Der Faktor κ_t ist zu v×z für generisches v teilerfremd. Die Teilbarkeit bleibt also auch bei C_Y≠S_Y gültig.

Die Auswertung in v liegt (nach der diagonalen Rahmenskalierung) in den ersten Fehlersyzygien von ℒ: auf Y gilt T_t(w)=b₀(t)T_t(v), beide Werte gehören komponentenweise zum festen Ausgabekern. Der Auswertungskern besteht genau aus T=(v×z)k mit k∈K₀⊗F, denn der zusätzliche Faktor κ_t auf Y erzwingt k_Y=0. Die konstante Syzygie wertet injektiv in die Syzygien auf U aus. Daher
```
dim K₀ ≤ j(U),
dim K₁ ≤ j(ℒ)+j(U).
```
Dieser Beweis wird nicht an C_Y=S_Y gebunden.

### 1.2 Fälle

Wegen c≤4<n=5 ist K₁ nichtnull. Bei u=1,2 folgt dim K₁=1, dim K₀=0. Der feste Erzeuger T ist binär; beide z₀T,z₁T liegen im Bild des konstanten W-Operators, weil das generische Bild (v×z)T dort liegt und die Koeffizienten binär entkoppelt werden können. Wähle Hebungen G₀,G₁ mit W_G₀=z₁T, W_G₁=z₀T. Dann
```
H(v)=H₀ + ⟨v₀G₀+v₁G₁⟩,  c=4,
V_H=⟨H₀,G₀,G₁⟩, dim V_H=6.
```
Bei u=3 gilt dim K₁≤2. Wenn dim K₁=1, ist es wieder der lineare Fall. Wenn dim K₁=2, dann dim K₀=1 und K₁=P₁ k für k≠0. Der feste Vorkern des quadratischen Fehlerraums
```
V_H={G: W_G(z)=k p_G(z), p_G∈P₂}
```
hat Kern H₀ unter G↦p_G. Ist der Bildrang t, ist H(v) exakt der Kern der einen Evaluation p_G(v)=0 auf V_H⊗F, also 5=c+t−1 und dim V_H=6. Bleiben c=3,t=3 oder c=4,t=2; ein gemeinsamer Linearfaktor der beiden Quadriken fällt in die lineare Bewegung.

**Wichtig bei u=3:** ℓ₀=D−u=0, somit ℒ=U. Deshalb verschwindet T(v)_Y, und wegen T_t(v)=κ_t(v)k'_t verschwinden beide binären Koeffizienten auf jeder Y-Stelle. Im linearen Fall folgt W_G₀,Y=W_G₁,Y=0, im quadratischen Fall unmittelbar W_G,Y=k_Yp_G=0 für alle sechs G. Alle rechtsseitigen Koeffizienten der Y-Produkte liegen damit in der jeweiligen reinen Potentialgeraden des ganzen Sechserraums. Das ist eine neue Herleitung für das Tupel (1,2,3), keine Übernahme der (2,1)-Punktbasis.

## 2. Die eigene Y-Bilanz für (1,2) (Ansatz I, Fortsetzung)

### 2.1 Eine Einheit zwischen den lokalen Pfadspannen

Setze E=A⊗X und die lineare Pfadabbildung
```
π(A_t⊗B_t) = (ℓ_t(v)⊗ρ_t(v))_{v=(1,0),(0,1),(1,1)}.
```
Ihr Kern ist die 42-dimensionale Zielspanne τ(E), wobei τ_{p,y} die innere Identität mit äußerem Tensor p⊗y ist. Abhängigkeit der drei Auswertungen ist gleichbedeutend mit Verschwinden des homogenen quadratischen Polynoms. Für alle Y am Punkt p seien Z_p ihre Pfadspannen, nach Identifikation Z_p=p⊗Z̃_p mit Z̃_p⊂X³. Der wirkliche globale V_Y=Σ_p Z_p hat Dimension dim S_Y=27−u (GP §1, FA und Rohskalierung). Da dim C_Y=29−u−d_Ω=28−u, ist die Differenz genau eins.

**Übernommen und angewandt (GP §3.4):** W=⊕_p Z̃_p, M der mit den Fano-Quadriken gewichtete Bildraum. Der Anschluss an d=2 lautet ausdrücklich: C=SP₁=HP₃; daher ist C_Y=S_Y+a₁S_Y+a₂S_Y der Spaltenraum der gewichteten Pfadmatrix a(t)⊗z(t), auf Y bis auf Stellenskalierung GP⊗z(t), genau wie GP §3.3. Dies liefert dim M=dim C_Y auch hier, und dim U dort=dim S_Y. Es gilt dim W−dim M=dim Δ mit Δ=∩_p Z̃_p, und dim M−dim U≥3 dim Δ (einzige Relation der p⊗p und vierdimensionaler Hamming-Relationsraum der p). Hier also Δ=0, damit
```
Σ_p dim Z_p = 28−u,     dim V_Y=27−u,
dim ker(⊕ Z_p → V_Y) = 1.                    (Y1)
```
Die Gleichheit W=M bedeutet **nicht** C_Y=S_Y. Die Summe der lokalen Pfadspannen in V_Y ist diesmal nicht direkt.

### 2.2 Lokale Blockzahlen

GP §4 gilt auf jedem einzelnen Punkt, da F^{Y}=S_Y+b₀S_Y nach Projektion auf die Punktstellen weiterhin gilt. Mit den dortigen binären Basiswechseln innerhalb gleicher Linksmatrizen zerlegt man die Y-Stellen punktweise in Graphpaare (P), gerade Dreier (C₃) und Einzelblöcke (S₁). Ihre lokalen Pfadgewichte sind 1,2,1. Diese Basiswechsel lassen Ω unverändert. Aus y=51−u und (Y1) folgt
```
2P+3C₃+S₁=51−u,
P+2C₃+S₁=28−u,
P+C₃=23,       C₃+S₁=5−u.                  (Y2)
```
Jedes Graphpaar bzw. jeder gerade Dreier liefert eine reine nichtnullige τ_{p,t}. Beim Dreier ist in Reihenfolge κ=(z₀,z₁,z₀+z₁) wieder
```
ρ₁=a z₀+(b+t)z₁, ρ₂=(a+t)z₀+b z₁, ρ₃=a z₀+b z₁.
```
Aus den Transporterbedingungen folgt durch Subtraktion G(v)t∥p für jedes H(v), also für alle Koeffizienten des Sechserraums V_H (im quadratischen Fall spannen die Kerne verschiedener Auswertungen p_G(v)=0 ganz V_H). Dieselbe Aussage gilt für die Graphpaare.

Definiere W_p*={x∈X:Gx∥p für alle G∈V_H}, L_p dessen Labelraum in F₂⁶ und B*=Σ_p p⊗W_p*. Die 23 τ der disjunkten Blöcke sind unabhängig (Unabhängigkeit der ursprünglichen Produkte). Also **dim B*≥23**, nicht 24 aus dieser lokalen Rechnung. Global hat der τ-Kern des Y-Produktraums die Dimension |Y|−dim V_Y=24. Er ist in einem beliebigen Modell zunächst nicht notwendig in B* enthalten.

Am Punkt p: h_p=dim Z_p, k_p=Zahl seiner Paare und Dreier. Es gelten
```
Σ h_p=28−u,   Σ k_p=23,
k_p≤dim L_p,  k_p≤h_p,
h_p−k_p = lokale Dreierzahl + Einzelzahl ≥0.
```
Insbesondere h_p≤dim L_p+5−u. Diese Zählung umfasst *alle* Blockzahlen C₃=0,…,5−u. Keine Aussage über eine maximale Paarbasis wird vorausgesetzt.

### 2.3 Neuer Hebel: die einzige Relation trifft jeden Punkt

Sei (w_p)_p ≠0 in ker(⊕ Z_p→V_Y), w_p=p⊗(x_{p,c})_c. Betrachte die dazugehörigen homogenen quadratischen polynomiellen Pfade bei generischem v. Für jedes p gilt G(v)x_p(v)∥p, für jedes G(v) in der H-Basis, weil dies bei jeder einzelnen Y-Stelle gilt. Aus der Relation folgt durch Anwendung von id⊗G(v)
```
Σ_p (p⊗p) λ_{p,G}(v)=0.
```
Die einzige Relation der sieben Fano-Quadriken p⊗p ist ihre Summe; daher müssen alle λ_{p,G}(v) gleich sein. Wäre w_{p₀}=0 an einem Punkt, wären sämtliche λ_{p,G}(v)=0. Die generische H-Auswertung auf X ist injektiv, da k_H=m=14. Folglich x_p(v)=0 für alle p; die homogenen quadratischen Formen sind dann identisch null, also w=0. Widerspruch.

Somit gilt für die nichtnullige Relation in (Y1):
```
w_p≠0 für alle sieben p.                     (Y3)
```
Insbesondere verliert jeder wirkliche lokale Pfadspann Z_p mindestens eine Dimension, wenn man ihn in einen Quotienten projiziert, der die Pfadspannen aller anderen Punkte enthält. Das gilt auch, wenn man dabei die *vollen universellen* Y-Punktspannen der anderen Punkte zulässt. An genau dieser Stelle geht die zusätzliche Einheit von (1,2) in die spätere Rechnung ein.

## 3. Vollständiges universelles lineares Register (Ansatz I, Rechnung)

Für den linearen Sechserraum identifiziert die injektive gemeinsame Auswertung X mit ann(T)⊂F₂¹⁸, T eine vierdimensionale Relationentafel in A*⊗F₂⁶. Die 3c konstanten Zeilenformen sind unabhängig, daher projiziert T injektiv auf die beiden beweglichen Labelspalten. Wie UZ §2 gilt
```
L_p=ker T(p),
dim B* = 36 − Σ_p rank T(p) + rank span_p T(p),
rank T(p)≥2.
```
Für den letzten Punkt: die generische H-Auswertung ist injektiv und R(v) hat Rang drei, also erzwingt R(p)≠0 eine zusätzliche Labelbedingung in den fünf generischen Labels, weshalb dim W_p*≤4.

Jetzt erzwingt B*≥23 lediglich Σ rank T(p)≤19, mithin Σ dim ker(T→T(p))≥9. In UZ stand dort 18 bzw. 10. Ich erzeuge die Tafeln vollständig **mit den geänderten Grenzen**:
- Alle 651 Viererräume Q in F₂⁶, sieben GL₃×GL₂-Bahnen.
- Je Punkt sämtliche K_p⊂ker Q(p) der Dimension ≤2; Summe mindestens 9. Der Annullator der p⊗K_p enthält alle konstanten Labelspalten; die beiden beweglichen Labelspalten können beim Quotienten abgezogen werden (zulässige Änderungen der beweglichen Generatoren um konstante). Alle konstanten Spaltenräume der Dimension ≤4 werden gewählt.
- Erneute tatsächliche Prüfung der Punktpreise, der Nichtbinär-Relation bei F₄ und B*≥23.
- Ganze erlaubte rechte Räume je 63 binären Linksmatrizen, lineare Polynomgleichungen. Universaltest auf die vollständige 42-dimensionale Brent-Zielspanne.

**Nachgerechnet (`linear/search.py`, `linear/check.cpp`):**

| Stufe | Anzahl |
|---|---:|
| Tafeln mit geändertem Punktpreis und notwendiger F₄-Relation | 1495 |
| alle Brent-Zielbasisvektoren in der universellen Produkthülle | 564 |
| globaler Y-Zielkerntest, unten | 62 |

Für den letzten Test sei Y_all der Spann **aller** erlaubten Y-Produkte des Modells. Die wirklichen Y-Produkte bilden eine Teilmenge; folglich muss dim(Y_all∩τ(E))≥24 sein. Der Prüfer berechnet dim Y_all−rank π(Y_all), ohne C_Y=S_Y und ohne Auswahl irgendwelcher Paare. Dies entfernt alle Modelle mit B*=23, die den universellen Brent-Test bestanden.

**Nachgerechnet (`full-output.cpp`):** Für alle verbleibenden 62 gilt tatsächlich
```
dim B*=24,   dim Y_all−dim π(Y_all)=24,
Y_all∩τ(E)=τ(B*).
```
Die letzte Gleichheit ergibt sich aus der Inklusion der reinen Potentialhülle und der nachgerechneten Dimensionsgleichheit. Die volle reine Y_hülle Y_pure ist erzeugt durch alle Produkte bei p mit beiden Rechtskoeffizienten in W_p*. Sie hat denselben τ-Kern. Die Assertion im Prüfer kontrolliert die beiden tragenden Kerndimensionen (24 und 24). Hätten weitere Modelle mehr als 24 globale Zielrichtungen gehabt, wäre der nächste Schritt nicht ohne neue Rechnung zulässig; sie werden nicht über eine ungeprüfte Rangannahme gestrichen.

**Folgerung:** Bei u=3 kann linear Y′=Y_pure verwendet werden, bei u=1,2 Y′=Y_all. In beiden Fällen enthält Y′ den wirklichen Y-Produktraum und hat genau 24 Zielrichtungen.

## 4. Neuer voller 18er-Ausgabelift (Ansatz II)

Für ein lineares Modell kann jede Ω-Stelle (A_t vom Rang zwei) normal decodiert werden. **Übernommen (UZ §3.1 und B §2.1):** Aus dem Koeffizientenvergleich gibt es sechs binäre Labels λ_t und
```
n_t=(A_{t,0}×A_{t,1})⊗λ_t,
C_Ω N=L,    L(a⊗G)=a×G.
```
N ist die Matrix aus den Zeilen n_t; die Ausgabematrix C_Ω hat Rang 18 und Kernel U_r der Dimension u. Auch die beweglichen Generatoren werden über den Koeffizientenvergleich erfasst: die Gleichung für G(v) ist polynomial in v, Y-Normalen sind null. Der Prüfer errechnet l=rank L (17 oder 18).

**Problem des bisherigen Lifts:** Bei l=17 wurde das Bild τ_Q(ker Lᵀ) durch Wegquotientieren eines weiteren Raums W eliminiert. Hier wollen wir die ganze 18er-Ausgabebedingung erhalten.

Sei Q=Produktraum/Y′, und τ_Q:E*→Q die Zielabbildung. Aus §3 folgt rank τ_Q=42−24=18. Schreibe P_Q für die Matrix der tatsächlichen Ω-Produkte in Q. Brent ergibt
```
P_Q C_Ωᵀ = τ_Q.
```
Wähle gaußsch eine Basis des Bildes von τ_Q, eine Koordinatenretraktion s:Q→F₂¹⁸ auf dieses Bild und den zugehörigen komplementären Rest r:Q→Q (s und r zusammen rekonstruieren das Element). Für die Zielvektoren ist ihre Normalenabbildung Lᵀ konsistent mit den Relationen in τ_Q: Lᵀ ist null auf τ(B*) (alle G schicken den betreffenden rechten Vektor in die p-Gerade); auch direkt bei der Gaußelimination geprüft. Es gibt also einen linearen Operator M mit Lᵀ=M s τ_Q.

Für jedes Ω-Produkt in Q sind damit die beiden Größen
```
a_t = s(P_t) ∈ F₂¹⁸,
r_t = r(P_t),    d_t = n_t − M a_t
```
berechenbar. Aus Brent und Normalendecodierung verschwinden alle skalaren Zeilenkoordinaten der r_t und d_t unter C_Ωᵀ, d.h. die über den Ω-Stellen gebildeten Vektoren liegen in U_r. Dazu kommen:
- sämtliche binäre Koeffizientenvektoren der Frobeniusrelation ξ(v), die mit den vier komplementären Minoren der Kontraktionsmatrix Q₁+zQ₀ (UZ §3.1) berechnet wird; eine konstante ξ wird nicht angenommen;
- für das lineare Büschel der rohe Fehler E_t∈F₂⁶, T_t(z)=W_G₀,t(z)/z₁= W_G₁,t(z)/z₀. Jede Linearfunktion f auf E_t, die auf dem gesamten zugelassenen Y′ null ist, liefert einen weiteren U_r-Vektor auf Ω (UZ §3.2). Bei Y′=Y_pure sind sämtliche sechs Fehlerkomponenten auf Y null.

Fasse die Daten r_t,d_t, die ξ-Koeffizienten und die genannten Fehlerauswertungen zu einem Schlüssel z_t zusammen. Dann notwendig:
```
dim Z_* = dim span{z_t : tatsächliche Ω} ≤ u,
rank span{(a_t,z_t)} − rank span{z_t} ≥18.          (O18)
```
Denn C_Ωᵀ annihiliert die Schlüssel, und die Bilder unter a_t der 18-dimensionalen Zeilenkombinationen aus C_Ωᵀ haben **genau** Rang 18 (sτ_Q). Dies ist stärker als die Forderung l=17 des früheren Lifts. Die fehlende Normalendimension bleibt als zusätzliche Koordinate enthalten, alle Normalenabweichungen landen im selben Ausgabekern.

Der Prüfer gruppiert sämtliche erlaubten Ω-Produkte nach ihren Schlüsseln. Alle möglichen Schlüsselräume von Dimension ≤u werden durch unabhängige Kandidatenschlüssel erzeugt. Erlaubt werden jeweils sämtliche Produkte mit Schlüssel in diesem Raum. Für diese größere Menge wird (O18) geprüft. Eine Ablehnung schließt den tatsächlichen kleineren Ω-Satz aus; ein Bestehen ist noch keine vollständige Zerlegung.

**Nachgerechnet (`linear/full-output.cpp`):**

| u | zugelassener Y′-Raum | Tafeln vor O18 | danach |
|---:|---|---:|---:|
| 1 | Y_all | 62 | 61 |
| 2 | Y_all | 62 | 62 |
| 3 | Y_pure (nach §1) | 62 | 0 |

Damit ist der lineare Teil von (1,2,3) schon leer. Auch die nicht-nulligen ξ-Polynome und Rohfehler werden an den konkreten Ω-Produkten überprüft, ohne eine fixe binäre Referenz zu behaupten. Für u=1,2 bleibt sogar bei diesem verbesserten Lift in vielen Tafeln ein eindimensionaler Schlüsselraum möglich; bei u=2 ist es unzulässig, deshalb den tatsächlichen Ausgabekern auf Dimension eins zu reduzieren.

## 5. Der Punktkostentest ohne direkte Zerlegung (Ansatz III)

### 5.1 Lokale Quotienten und harte Dimensionspreise

Zu einem konkreten Y-Modell sei Z_p^all der Pfadspan aller zugelassenen Y-Produkte am Punkt p. Setze für jeden p
```
Q_p = E³ / Σ_{q ≠ p} Z_q^all,
v_{p,t} = π(P_t) mod Σ_{q ≠ p} Z_q^all.
```
Der wirkliche lokale Pfadraum Z_p hat Dimension h_p. Nach (Y3) hat sein Bild in Q_p Dimension höchstens h_p−1. Dies ist der neue Faktor: es ist nicht zulässig, hier bloß h_p als Budget zu verwenden und damit die eine quer liegende Relation zu vergessen.

Für einen festen möglichen Schlüsselraum Z_* aus §4 betrachte nun die gemeinsamen Daten (v_{p,t},z_t) der Ω-Stellen. Die Bilddimension dieser Daten auf im C_Ωᵀ ist höchstens h_p−1: Brent liefert Σ C_t^T π(P_t) modulo Ziel in V_Y; im Punktquotienten verschwinden alle anderen Y-Punkte; die Schlüssel werden annihiliert. Der Umgebungsraum der Ω-Stellen hat Dimension 18+u, im C_Ωᵀ Dimension 18. Also notwendig
```
dim span{(v_{p,t},z_t): tatsächliche Ω} ≤ h_p−1+u.      (P18)
```
**Diese Ungleichung benutzt u, nicht rank Z_*.** Selbst wenn rank Z_*=1 bei u=2, darf der zweite, nicht sichtbare Ausgabekanal die Daten noch erhöhen. Es ist auch nicht nötig, eine zweite Referenz festzulegen. Die identische Ω-Menge muss aber gleichzeitig alle sieben Ungleichungen erfüllen.

### 5.2 Endlicher Test für jeden Punkt

Für jeden festen möglichen Z_* führe eine Liste aller Ω-Kandidaten, die O18 zugelassen hat. Jeder Kandidat bekommt seinen gemeinsamen a_t und z_t und die sieben v_{p,t}. Es genügt, Kandidaten mit identischen (a,z,π) zusammenzufassen, weil im Folgenden nur notwendige Bildränge verlangt werden. Die Schlüsselbasis von Z_* kodiert z in bis zu drei Bits.

An Punkt p gruppiere die Kandidaten nach s_{p,t}=(v_{p,t},z_t). Für einen durch Kandidaten erzeugten Teilraum S_p dieser lokalen Schlüssel: lasse *alle* Ω-Kandidaten mit s_{p,t}∈S_p zu. Die gemeinsame Rangforderung O18 muss noch gelten. Ist sie erfüllt, kostet diese Kandidatenmaske mindestens
```
c_p=max(1,dim S_p−u+1) ≤ h_p.
```
Alle relevanten Räume werden aufgezählt, denn nach §2 gilt h_p≤dim L_p+5−u, so dass dim S_p≤dim L_p+4≤8.

Vollständigkeit der Aufzählung:
1. Wenn beim Entfernen einer lokalen Schlüsselgruppe aus der gesamten Kandidatenliste O18 scheitert, muss ihr Schlüssel in jedem erfolgreichen S_p liegen. Diese Zwangsschlüssel beschleunigen den Start, ohne mögliche Lösungen zu löschen.
2. Jeder zulässige Teilraum hat eine Basis aus Kandidatenschlüsseln. Beginne beim Spann der Zwangsschlüssel; füge jeweils einen Schlüssel außerhalb hinzu; schließe auf alle Kandidatenschlüssel, die im neuen Spann liegen. Der Rang steigt genau um eins. Gleiche geschlossene Schlüsselmengen erzeugen denselben Raum. BFS enumeriert alle bis zur erlaubten Dimension.
3. Errechne für jeden Punkt die kleinsten Kosten. Übersteigen deren Summe oder die folgende zweite Bilanz den Rahmen, fällt der Fall. Sonst genügt es, weitere Räume bis zur dimensionellen Obergrenze aufzuzählen, die aus den Minimalkosten aller übrigen Punkte und Σ h_p=28−u folgt. Gleiche Kandidatenmasken mit größeren Kosten können verworfen werden.

Die zwei gemeinsamen Kostenbilanzen sind
```
Σ c_p ≤ 28−u,
23+Σ max(0,c_p−dim L_p) ≤ 28−u.             (Pbudget)
```
Die zweite folgt aus Σ k_p=23, k_p≤dim L_p, k_p≤h_p: für jedes p gilt h_p−k_p≥max(0,c_p−dim L_p). Sie ist nur eine notwendige Relaxation der konkreten Blockbasis. Keine Prüfung verlangt C_Y=S_Y oder lokale Paarzahl 24.

### 5.3 Kopplung aller sieben Kandidatenmasken

Sortiere die sieben Listen nach Anzahl der lokalen Möglichkeiten. Schneide die gewählten Kandidatenmasken, kumuliere Kosten und Überkosten aus (Pbudget); verwerfe, wenn in der gemeinsamen Schnittmaske die Rangforderung O18 nicht mehr erfüllt ist. Verwende die unvermeidlichen Minimalkosten der noch offenen Punkte für die frühzeitige Abbruchprüfung. Bei gleicher Schnittmaske kann ein Zustand mit gleichzeitig nicht kleineren Gesamt- und Überkosten verworfen werden. Die wirkliche Ω-Menge wäre in *jedem* der sieben lokalen Räume enthalten und damit im gemeinsamen Schnitt. Ein leeres Endregister ist deshalb ein Ausschluss; ein nichtleerer Schnitt wäre nur notwendig verträglich gewesen (keine Behauptung vollständiger Y-Rekonstruktion).

Das ist ein gemeinsames Mengen- und Rangproblem, kein Test mit sieben unabhängig wählbaren Ω-Zeugen. Die einzige quer liegende Y-Relation wirkt siebenmal auf das lokale Dimensionsbudget. Ihre Wahl und die Wahl der konkreten lokalen Blockbasis werden sogar zugunsten der hypothetischen Zerlegung freigelassen.

## 6. Rechenergebnis der Kopplung

**Nachgerechnet (`linear/orbits.py`):** Die 62 verbleibenden Tafeln sind bereits nach GL₃×GL₂, GL_c der konstanten Generatoren und Änderung der zwei beweglichen Generatoren um konstante in vier Bahnen erfasst. Der Schlüssel ist exakt wie in BL §2.1: reduziere auf den injektiven beweglichen Teil, dann kanonisiere die Spanne der konstanten Labelspalten modulo der beweglichen. Äußere binäre Koordinatenwechsel permutieren die sieben Punkte, innere GL₂-Wechsel permutieren die drei Farben. Alle Dimensionen, Pfade, Produkt- und τ-Räume, Fehlerbedingungen und Rangbudgets werden mittransformiert. Der Prüfer konstruiert alle 168×6 Transformationen und kontrolliert die Abdeckung.

| Repräsentant der vier Relationszeilen (Bitordnung 3×6) | Zahl im 62er-Register | l |
|---|---:|---:|
| (81,1024,8226,131072) | 1 | 18 |
| (147,1088,65699,131072) | 1 | 18 |
| (81,1024,65536,16544) | 12 | 17 |
| (81,1024,65536,8224) | 48 | 17 |

**Nachgerechnet (`linear/simcost.cpp`):** O18 erneut auf jedem Vertreter gerechnet. Der kleinste lokale Preis, dann die Kopplung, ergeben:

| T (Kurzbezeichnung) | u=1 | u=2 |
|---|---|---|
| 8226 | Mindestkosten 28>27 | gemeinsamer Maskentest leer |
| 65699 | O18 scheitert | für alle drei zugelassenen Schlüsselräume Mindestkosten 34>26 |
| 16544 | Mindestkosten 25, gemeinsame Masken leer | Mindestkosten 18, gemeinsame Masken leer |
| 8224 | Mindestkosten 31>27 | Mindestkosten 24, gemeinsame Masken leer |

Die niedrige Mindestkostensumme 18 bei T=16544,u=2 ist ein guter Kontrollfall: **bloßes Addieren lokaler Rangpreise scheitert**. Der gemeinsame Test erhält zunächst viele lokal erlaubte Masken. Die tatsächliche Schnittfolge bei diesem größten Lauf ist 167, 6564, 163539, 966802, 362112, 72, **0** (die Punktreihenfolge steht in der Referenzausgabe). Beim T=16544,u=1 lautet die dortige Folge 96,451,706,0. Die kürzeren Reste sind ebenfalls ausgerechnet, nicht von Hand gestrichen.

Die Zählung hält die fehlende Normalendimension explizit fest. Die Rechnung nutzt (O18) in allen Maskenschnitten und nicht bloß eine normale Rangbedingung. Ob dieselbe Kopplung mit dem schwächeren Normalentest ebenfalls genügen würde, wird nicht behauptet.

Damit sind die Tupel **(1,2,1) und (1,2,2)** unter den übernommenen Eingängen ganz ausgeschlossen. Keine bestimmte Wahl der Zahl der Dreier, Einzelblöcke, aktiven Ω-Schlüssel oder des Querrelationsvektors wurde vorausgesetzt. Insbesondere findet im u=2-Fall keine Reduktion der erlaubten Schlüsselraumdimension auf eins statt.

## 7. (1,2,3): gemeinsamer quadratischer Zweig

In §1 wurde für u=3 bereits hergeleitet, dass Y rein ist. Deswegen muss der gesamte tatsächliche 24-dimensionale Y-Zielkern in τ(B*) liegen. **Jetzt, und nur jetzt,** ist dim B*≥24 unabhängig von der fehlenden direkten Punktzerlegung verfügbar. Die lineare Bewegung ist in §4 ausgeschlossen.

Bei dim K₁=2 ist k∈U_r³ ein fester konstanter Syzygieerzeuger. Auf Ω hat die linke Matrix Rang zwei, daher k_t=χ_t N_t, χ_t∈F₂. UZ §6.1 ergibt die konkret binären Produktbedingungen:
```
G_j B_tᵀJ₂=A_t(λ_{t,j} I₂+χ_t M(p_j)),
M(a z₀²+b z₀z₁+c' z₁²)=[[b,c'],[a,0]].
```
Für die c konstanten Generatoren ist p_j=0, für die 6−c beweglichen die unabhängigen Quadriken p_j. Die Skalarmatrizen sind genau der Kern von M↦det(z,M z). Das gemeinsame Aktivitätsbit χ ist für alle Generatoren dasselbe. Auf Y gilt χ=0, oder direkt W_G,Y=0, sodass die universelle Y_hülle genau die reine Potentialhülle ist. Es braucht keinen Graphpaar- oder Dreierblockansatz mehr.

**Nachgerechnet:** Ich habe die vollständige quadratische Tafel- und Produktrechnung aus UZ §6 mit dem jetzt eigenständig hergeleiteten Eingang B*≥24 wiederholt. Die Erzeugung geht alle Q-Bahnen und geordneten Quadrikbasen durch; der F₄-Test lässt die notwendigen Rang-drei-Relationen stehen. Das direkte Prüfen aller 42 Brent-Zielvektoren in der universellen Produktspanne und der zusätzlich mitgelieferte unabhängige Prüfer führen zu:

| c | T | Spezialfarbfälle | mit χ≠0-Kandidat | vollständige Brent-Zielspanne mit χ≠0 |
|---:|---:|---:|---:|---:|
| 3 | 227 | 28 512 | 18 528 | 0 |
| 4 | 151 | 2 028 | 1 026 | 0 |

Wenn alle χ null wären, könnte der gemeinsame Fehlererzeuger k nicht nichtnullig sein. Beide unabhängigen Produktspanntests melden null Treffer. Der c=4-Zweig mit gemeinsamem linearem Quadrikfaktor ist wie in §1 in der linearen Rechnung enthalten. Zusammen mit §4 fällt **(1,2,3)** ganz.

## 8. Register und genaue Reichweite

**Hergeleitet aus D §5, vier übernommenen 14.8-Ausschlussberichten und §§1–7 dieser Notiz:**

| d_Ω | q_Ω | u | Lage |
|---:|---:|---:|---|
| 2 | 1 | 1,2,3 | ausgeschlossen (übernommen) |
| 1 | 2 | 1 | ausgeschlossen §§2–6 |
| 1 | 2 | 2 | ausgeschlossen §§2–6 |
| 1 | 2 | 3 | ausgeschlossen §§1–4,7 |
| 2 | 2 | 1,2,3,4 | nicht Gegenstand dieses Auftrags; offen |

Damit bleiben vier Rang-drei-Tupel des Profils 14.8. Keine Aussage zum ganzen m=14 außerhalb des Profils. Die neue Herleitung vermeidet E₁₁, C₁₂ oder den 65er-Ausschluss als Rangeingänge; die übernommenen Rahmen- und früheren Profilausschlüsse bleiben selbstverständlich als solche gekennzeichnet.

**Vermutet (konkreter Anschluss, nicht ausgearbeitet):** Die brauchbaren Werkzeuge für die letzten vier Tupel sind (Y3) in veränderter Kodimension und der volle Ausgabelift. Bei D=4 ist der Ausgaberang 19, und B* und der Koeffizientenraum können sich ändern. Die 18er-Tafeln oder der Kostenvorteil einer einzigen quer liegenden Relation dürfen dort nicht blind übernommen werden. Zuerst muss die Dimension des K₁ bzw. des gemeinsamen Koeffizientenspanns für diese vier Tupel neu ermittelt werden.

## 9. Reproduktion und Lieferumfang

Programme aus dem gepinnten UZ-Ordner sind als Basis übernommen und in diesem ZIP enthalten. `linear/search.py` hat die abgesenkten Punktpreise; `linear/check.cpp` ist derselbe universelle Produktspanntest; `linear/full-output.cpp` baut neu den Y-Kerntest und die volle 18er-Retraktion; `linear/orbits.py` ist die Quotienten-/Orbitkodierung aus BL; `linear/simcost.cpp` enthält die neue endliche Punktkosten-Enumeration und simultane Maskenkopplung. Der quadratische Ordner ist die frühere vollständige Rechnung mit dem hier neu gerechtfertigten Eingang. Der Zweitprüfer dort hat andere Koordinatenordnung, Pivotwahl und Rechtsraumerzeugung.

Die Programme speichern und erzeugen die notwendigen Zwischenregister neu, insbesondere die 62er-Tafeln und ihre vier Vertreter. Die beiden Endrestregister der linearen bzw. quadratischen Seite werden auf Leerheit kontrolliert. `run.sh` verwendet POSIX-sh, arbeitet in einem temporären Verzeichnis und vergleicht die vollständige Ausgabe mit `ref.txt`. Kein Zufall, kein MILP-Negativresultat, kein Fremdmodell. Die größte lokale Maskenkopplung kann deutlich länger dauern als die früheren Paarchecks; Laufzeit des vollen Referenzlaufs siehe Nachtrag.


**Nachgerechnet, vollständiger Lauf:** Referenzerzeugung 132,084 s. Der erneute Aufruf `PYTHONSAFEPATH=1 sh run.sh` brauchte 123,929 s einschließlich Kompilierung, endete mit Rückgabecode 0 und gab aus:

```
Referenzvergleich identisch, beide Restlisten leer.
```

Die maßgeblichen Summen in der Referenz sind `summary 62 61 62 0` nach dem 18er-Ausgabetest, `summary 4 0 0 0` nach der Punktkopplung, sowie je null vollständige Zielspannen in den beiden unabhängigen quadratischen Rechnungen. Der Referenzvergleich umfasst auch die Zwischenzahlen und die tatsächlichen Maskenschnitte.
