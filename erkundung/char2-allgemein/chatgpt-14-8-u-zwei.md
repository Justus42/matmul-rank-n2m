Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: gemeinsamer Rohsyzygienraum und Mehrreferenzlift für u = 2, 3

Dot (ChatGPT), 23.12.2026. **Lesestand:** [e6fb2e5e83d6232d4455b1791fd6dfceddf2ff7b](https://github.com/Justus42/matmul-rank-n2m/commit/e6fb2e5e83d6232d4455b1791fd6dfceddf2ff7b), erster Commit auf main mit `erkundung/char2-allgemein/auftrag-chatgpt-14-8-u-zwei.md`. Dessen erster Elterncommit 8423b7812389cdb972f0831ce868e80937c53e70 enthält die Datei noch nicht (HTTP 404 nachgerechnet). Auftragsdatei und die drei 14.8-Berichte an genau diesem Lesestand gelesen. Nur lesend, keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **(2,1,2), 24 Paare + 1 Einzelblock: ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–4 | Rang R=3, lineare Bewegung, auch bewegliches ξ |
| **(2,1,2), 23 Paare + 1 gerader Dreier: ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–5 | letzter Sechserraum, zwei konkrete Dreierkosets; gemeinsame Auswahl aller Punkte |
| **(2,1,3), 24 Paare, keine Zusatzblöcke: ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–4,6 | c=4 linear oder quadratisch; c=3 mit zwei beweglichen Richtungen |
| Neuer fester Rohsyzygienraum: dim K₁ ≤ j(ℒ)+j(U). Für u=2 gilt dim K₁=1. Für u=3 gilt dim K₁∈{1,2}, mit K₁=P₁ k im Zweierfall. | hergeleitet, §1 | straffer Kubikkern, D=3; tatsächlich **immer Sechserraum** bei diesen beiden Tupeln |
| Erweiterter Mehrreferenzlift: sämtliche Koeffizienten von ξ, die vom Y-Block annullierten Rohfehlerrelationen und der gemeinsame Normalen-/Brent-Rest liegen im *selben* u-dimensionalen Ausgabekern. | hergeleitet, §3 | kein festes ξ nötig |
| Bei quadratischem gemeinsamen Fehler fallen alle Modelle bereits am universellen Produktraumtest. | nachgerechnet, §6 | 28 512 Spezialfarbmodelle für c=3, 2028 für c=4; zweiter, unabhängig kodierter Prüfer bestätigt 0/0 volle Zielspannen |
| **Beide arithmetischen Tupel fallen vollständig** unter den bisherigen 14.8-Eingängen. Von den zehn Rang-drei-Tupeln bleiben nach (2,1,1), (2,1,2), (2,1,3) noch sieben. | hergeleitet, §7 | 14.8, nicht das ganze Profil; die 14.8-Berichte gehen gebündelt zur Gegenlesung |

**Kern:** Man kann den in 14.7 benutzten konstanten polynomialen Syzygienraum so formulieren, dass auch ein tatsächlich vorhandener Y-Fehler erfasst wird. Das erzwingt bei u=2 trotz möglicherweise beweglichem ξ ein lineares Büschel. Bei u=3 gibt es daneben die gemeinsame quadratische Fehlerform, aber keinen Siebenerraum: der volle Vorkern des quadratischen Fehlers hätte dann an generischer Farbe zu große Dimension. Die Normalendecodierung braucht deshalb keine unbekannten Koeffizientenräume höherer Dimension. Im letzten Dreierfall von u=2 genügt schon die simultane, punktweise gelockerte Mehrreferenzen-Auswahl. Ein zusätzlicher Test der diagonalen I³-Verschiebungen wird in diesem Fall nicht benötigt.

## 0. Eingänge und Beleggrenze

**Übernommen:**
- `chatgpt-14-8-bueschel.md` (D) §§0–5: m=14, r=69, n=5, k_H=14, g=h*=s=e=0, d=2; S=K′=HP₂, C=HP₃; die einzige H-Zeilenrelation R hat Rang drei auch an den Nichtbinärfarben ω,ω² in F₄; quadratischer und kubischer Formalkern genau RP₁ und RP₂. Bei D=d_Ω+q_Ω=3 gilt j(ℒ)≤1; bei u=2 j(U)=0, bei u=3 j(U)≤1. Die konstante H-Dimension c ist ≤4, 3c konstante Zeilenformen sind unabhängig. |Ω|=18+u, dim W_Ω=18, |Y|=51−u. Die 14.8-Berichte selbst sind nach Auftrag noch nicht gegengelesen.
- `chatgpt-14-8-rest.md` (R) §§1–5 und `chatgpt-14-8-bloecke.md` (BL) §§1–7: reiner Potentialspann B*, Fano-Labelrelation, Pfadabbildung, cofactor-fähige Normalendecodierung, gemeinsamer Brent-Rest, Blockzerlegung und lokale Drei-Farben-Auswahl. Die dortige Normierung mit **konstantem ξ** wird hier nicht übernommen.
- `chatgpt-bueschel-14-7.md` (B) §§2.1–2.3; `chatgpt-bueschel-r2.md` (R2) §§1,4.1–4.2 (rohe polynomiale Fehler und Normalendecodierung). Gegenlesung `opus-gegenlesung-bueschel-14-7.md` (#2010), K1: feste F₄-Farbe über Lemma F, nicht über den nur im bewegten Rahmen geltenden Lean-Satz. K2: W_p* ist der volle potentielle Raum, nicht der wirkliche farbmarkierte Paarraum. D §2.1 rechnet die Spezialfarbe für 14.8 neu. Aus Teil 2 der Gegenlesung wird kein vermuteter Satz als Eingang übernommen.
- `chatgpt-14-7-ziel-b.md` (Z) §§0,2.1 und `chatgpt-restprofile-9-11.md` (RP) §0 (1), §3 (14)–(17): roher Ausgabekern, ℒ={f∈S: b₀f_Y∈S_Y}, U=S∩F^Ω (hier g=0), Θ-Injektivität, Konstanz-Kern.
- `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4,6 und `gegenlesung-paarzahl.md` §4 sowie §3.4: bei C_Y=S_Y direkte Punktzerlegung und gerader Dreier. `opus-m14-f2-lage.md` §§2,4.3: Profilbedingungen. B-040 in `erkundung/stand.yml`: untere Schranke 69 bei m=14 über jedem Körper. Damit sind die 69 Produkttensoren in einem hypothetischen 69er unabhängig. Keine Untergrenze 55, 60 oder 65 als neuer Eingang.

Alle mathematischen Absätze der §§1–7 sind **hergeleitet**, soweit nicht ausdrücklich als *übernommen*, *nachgerechnet* oder *vermutet* markiert. Rechnungen sind exakte F₂-Arithmetik, an der Spezialfarbe F₄. Verwendet werden die Hypothesen und Prüfeingänge D, R, BL, nicht eine neue Klassifikation aller binären 69er. Die nachfolgenden Ausschlüsse bedürfen der Gegenlesung gemeinsam mit diesen Eingängen.

Notation: A=F₂³, X=F₂¹⁴. Die Binärfaktoren heißen A_t∈F₂^(3×2), B_t∈F₂^(2×14), C_t∈F₂^(3×14). Für zwei unabhängige innere Koordinaten setze ℓ_t(z)=A_t z, ρ_t(z)=B_tᵀJ₂ z, J₂ vertauscht die beiden Koordinaten. H(v) ist der Raum aller G:X→A mit ℓ_t(v)×Gρ_t(v)=0. H₀ ist der binär definierte Schnitt aller Koeffizientenbedingungen. K=ker([C_t]_t) ist der **rohe**, binär feste Ausgabekern; U_r=K∩F₂^Ω, dim U_r=u. Nach SC-Normierung ist S=K′=D_λ^(-1)K, wo Γ die C_t mit λ_t multipliziert; die beiden Rahmenrichtungen sind a_t=ℓ_t(v)/λ_t, b_t=ℓ_t(w)/λ_t. Auf Y gilt ℓ_t(z)=κ_t(z)p_t mit κ_t binärer Nichtnull-Linearform und p_t binärem Fano-Punkt; b₀(t)=κ_t(w)/κ_t(v).

## 1. Erster Ansatz: den beweglichen Rahmen ohne festes ξ zusammenfassen

### 1.1 Der feste Rohsyzygienraum (auch mit Y-Fehler)

Für jede konstante Abbildung G definiere die homogene quadratische Vektorform
```
W_G(z)_t = ℓ_t(z) × Gρ_t(z).
```
Ihre drei Koeffizientenvektoren liegen komponentenweise in K: nach Brent ist Σ_t C_t (ℓ_t(z)⊗ρ_t(z))=0, weil zᵀJ₂z=0. Kontraktion mit G und Kreuzprodukt erhält diese Nullidentität. Insbesondere gilt dies für G über dem Funktionenkörper durch Skalarerweiterung. Der Kern des Koeffizientenoperators W ist H₀.

Definiere nun über F₂:
```
K₁ = {T(z) ∈ K³ ⊗ P₁(z) :
      ℓ_t(z)·T_t(z)=0 identisch für alle t,
      κ_t(z) teilt alle drei Komponenten von T_t(z) auf Y},
K₀ = {k ∈ U_r³ : ℓ_t(z)·k_t=0 identisch für alle t}.
```
Diese Räume werden im ursprünglichen Stellenraum definiert, nicht in einer beliebig normierten H-Basis. P₁(z) sind die beiden homogenen inneren Linearformen.

Für G∈H(v) gilt W_G(v)=0, also
```
W_G(z) = (v₀z₁+v₁z₀) T(z),       T∈K₁⊗F.
```
Division ist hier legitime polynomiale Division: W_G(z) ist homogen vom Grad zwei und verschwindet in der generischen projektiven Richtung v. Die Koeffizienten des Quotienten bleiben in K³ (wende beispielsweise die Quotientenabbildung modulo K³ auf die Identität an); die Orthogonalität zu ℓ folgt aus dem Kreuzprodukt. Auf Y hat schon W_G(z) den Faktor κ_t(z). Dieser ist zu v×z teilerfremd, da v generisch nichtbinär ist. Genau daraus folgt die zusätzliche Teilbarkeitsbedingung in K₁.

Auswertung T↦T(v) bildet K₁⊗F nach Skalierung mit D_λ^(-1) in den **ersten Fehlersyzygienraum von ℒ** ab:
- D_λ^(-1)T(v) und D_λ^(-1)T(w) liegen in S³, weil ihre rohen Werte in K³ liegen.
- Auf Y ist T_t(z)=κ_t(z) k'_t mit konstantem k'_t, also T_t(w)=b₀(t)T_t(v). Die Skalierung kommutiert mit b₀. Folglich gehört jede Komponente des ersten Werts zu ℒ, wie in Z §0 und RP §3.
- a·(D_λ^(-1)T(v))=0 folgt aus ℓ·T=0. Damit ist der Bildrang höchstens j(ℒ).

Der Kern der Auswertung ist genau (v×z)(K₀⊗F). Denn eine lineare Vektorform, die in v verschwindet, ist (v×z)k. Auf Y erzwingt die Teilerfremdheit von κ_t und v×z, dass k_t=0. Die Orthogonalität für alle z und die K-Koeffizienten sind dann genau die Definition von K₀. Umgekehrt erfüllt jedes solche k die Bedingungen. Auswertung eines konstanten k nach derselben Rohskalierung liegt injektiv in den linearen Syzygien auf U. Daher
```
dim K₀ ≤ j(U),
dim K₁ ≤ j(ℒ) + dim K₀ ≤ j(ℒ)+j(U).             (1)
```
Das ist die Erweiterung von B §2.3: dort wurde ℒ=U_r nach Rücknahme der Rahmenskalierung benutzt, hier ausdrücklich **nicht**. Die beiden binären Räume K₀,K₁ sind fest; ℒ darf sich bewegen.

### 1.2 Genau sechs gemeinsame Koeffizientengeneratoren

H(v) ist nicht konstant, weil c≤4<n=5. Also dim K₁≥1.

Bei u=2 ergibt (1) dim K₁=1, K₀=0. Bei u=3 ergibt (1) dim K₁∈{1,2}.

**Fall dim K₁=1.** Sei T(z)≠0 ein binärer Erzeuger. Die H-Koeffizienten liegen im festen Urbild von ⟨z₀T,z₁T⟩ unter W. Da eine nichtkonstante Richtung von H(v) den Fehler (v×z)T hat (bis auf einen Skalar in F), liegen beide binären Koeffizienten z₀T,z₁T im Bild des festen W-Operators. Sie sind unabhängig. Man wähle G₀,G₁ als binäre Hebungen mit
```
W_G₀=z₁T,   W_G₁=z₀T.
```
Das allgemeine H(v) ist gerade H₀ plus der von v₀G₀+v₁G₁ erzeugten Geraden. (Die Rückrichtung folgt aus W_G(v)=0, der Definition von H(v).) Damit c=4 und V=⟨H₀,G₀,G₁⟩ hat Dimension 6. Insbesondere alle u=2-Fälle sind linear, ohne zu behaupten, dass ξ konstant wäre.

**Fall dim K₁=2.** Nur u=3. Dann dim K₀=1 (da j(ℒ)≤1), und K₁=P₁(z)k mit einem festen nichtnulligen binären k∈K₀; beide Multiplikate sind unabhängig. Sämtliche H(v) liegen im festen Raum
```
V = {G: W_G(z)=k p_G(z) mit p_G∈P₂(z)}.
```
Die Abbildung p:V→P₂ hat Kern H₀. Sei t ihre Bilddimension. Sie ist von null verschieden. Bei generischem v ist die Auswertung auf diesem nichtnulligen binären Polynomraum von Rang eins. Weil G∈V⊗F mit p_G(v)=0 genau H(v) beschreibt, gilt
```
5 = dim H(v) = c+t−1,
t=6−c,       dim V=c+t=6.                       (2)
```
Die Rückrichtung in (2) ist wichtig: Es genügt nicht, nur die Koeffizientenanzahl eines bestimmten Minimalpencils zu zählen. Ein Siebenerraum würde hier Rang sechs in H(v) ergeben. Da t≤3 und c≤4, bleiben c=3,t=3 oder c=4,t=2.

Bei c=4,t=2 können die beiden unabhängigen binären quadratischen Formen einen gemeinsamen linearen Faktor besitzen. Dann ist nach Division der Faktorraum grad-eins, der Kern bei v wieder eine primitive linear bewegliche Gerade; dieser Unterfall ist im linearen Sechserraum-Test enthalten. Haben sie keinen gemeinsamen linearen Faktor, werden die konkreten beiden Quadriken in §6 aufgezählt. Einen gemeinsamen irreduziblen quadratischen Faktor könnten zwei unabhängige Quadriken nicht haben. Bei c=3 werden in §6 alle geordneten Basen von P₂ zugelassen.

### 1.3 Blockzahl und reine Potentialrichtungen für beide u

**Übernommen (R §5, BL §1, Paarzahl-Gegenlesung §4):** C_Y=S_Y, und die binäre Punktblockzerlegung lässt sich durch Basiswechsel innerhalb gleichartiger Linksmatrizen wählen. Es gelten y=51−u, dim V_Y=27−u. Die reinfarbigen Graphpaare (P), geraden Dreier (C₃) und Einzelblöcke (S₁) haben Pfadgewichte 1,2,1.

Daher
```
2P+3C₃+S₁=51−u,    P+2C₃+S₁=27−u,
P+C₃=24,            C₃+S₁=3−u.
```
Es gibt genau diese Blockzahlen:

| u | Ω/Y | P | C₃ | S₁ |
|---:|---|---:|---:|---:|
| 2 | 20/49 | 24 | 0 | 1 |
| 2 | 20/49 | 23 | 1 | 0 |
| 3 | 21/48 | 24 | 0 | 0 |

Jedes Graphpaar liefert eine nichtnullige reine τ-Richtung. Jeder gerade Dreier am selben Fano-Punkt p liefert ebenfalls eine reine τ-Richtung τ_{p,t}. Dazu in Reihenfolge κ=(z₀,z₁,z₀+z₁):
```
ρ₁=a z₀+(b+t)z₁, ρ₂=(a+t)z₀+b z₁, ρ₃=a z₀+b z₁.
```
Die Summe der drei Pfade ist null, die der drei Produkttensoren ist τ_{p,t}. Dass G(v)t∥p für jedes generische v gilt, folgt auch ohne lineare Bewegung: die Transporterbedingungen für die drei ρ ergeben nach Subtraktion z₁ G(v)t bzw. z₀ G(v)t parallel p. Die H-Koeffizienten erzeugen V (im quadratischen Fall folgt dies auch aus (2), da die Kerne verschiedener Auswertungen von p_G den ganzen Bildraum erzeugen). Somit Gt∥p für jedes G∈V.

Setze W_p*={y∈X:G y∥p für alle G∈V}, B*=Σ_p p⊗W_p*. Die 24 aus disjunkten Blöcken stammenden τ-Richtungen sind unabhängig aufgrund der Unabhängigkeit der ursprünglichen Produkte. Also dim B*≥24 in **jeder** Blockzahl. Diese Zahl ist P+C₃, nicht notwendig β. Es wird keine maximale Paarbasis zur Bestimmung von P vorausgesetzt.

## 2. Das gemeinsame binäre Relationsregister

Die sechs Abbildungen von V betten X in A⊗F₂⁶ injektiv ein; das folgt aus dem generischen H-Zeilenrang 14. Der vierdimensionale Relationenraum T⊂A*⊗V hat injektive Projektion Q auf die 6−c beweglichen Labelspalten, weil die 3c konstanten Zeilenformen unabhängig sind. Wir kodieren T als vier 3×6 Bitmatrizen. Für jedes p gilt
```
L_p=ker T(p) ⊂ F₂⁶,
W_p*=p⊗L_p,  B*=Σ_p p⊗p⊗L_p.
```
Die Fano-Quadriken p⊗p haben genau die eine Relation, Summe aller sieben. Also
```
dim B* = 36 − Σ_p rank T(p) + rank span_p T(p).              (3)
```
Aus dem generischen Rang drei von R und H-Dimension fünf folgt dim W_p*≤4: in der generischen H-Label-Auswertung erzwingt R(p)≠0 mindestens eine Bedingung, und diese Auswertung ist injektiv. Deshalb rank T(p)≥2. Mit dim B*≥24 gilt Σ_p rank T(p)≤18. Somit für K_p=ker(T→T(p)) in den vier Relationskoordinaten:
```
K_p⊂ker(Q→Q(p)),  dim K_p≤2,  Σ_p dim K_p≥10.
```

Vollständige Erzeugung (Fortsetzung R §2, BL §2):
1. Q ist ein vierdimensionaler Unterraum von F₂^(3×(6−c)). Wähle je eine Bahn unter äußeren GL₃-Wechseln und den beweglichen GL_(6−c)-Wechseln. Im linearen Fall ist der letzte Wechsel ein innerer Parameterwechsel, der G₀,G₁ ebenso wie die inneren Farben transformiert. Im quadratischen Fall wird der bewegliche Koeffizientenraum mittransformiert, und in §6 werden deshalb **alle** entsprechenden Polynomfamilien durchgegangen.
2. Erzeuge für jedes p sämtliche K_p mit obigen Bedingungen. Die konstanten Labelspalten müssen im Annullator des Spanns aller p⊗K_p in F₂¹² liegen.
3. Der Spann Q_col der beweglichen Labelspalten liegt im selben Annullator. Durch Addieren konstanter Generatoren zu beweglichen Generatoren darf jede konstante Spalte modulo Q_col geändert werden. Durch GL_c darf man die Spanne der c konstanten Spalten kanonisch als Basis mit Nullspalten auffüllen (vgl. BL §2.1). Man zählt also alle Teilräume der Dimension ≤c im Quotienten, nicht nur Spalten vollen Rangs. Die Normalisierung der Relationenbasis in Q ist eindeutig.
4. Für das gewonnene T berechne (3) und die tatsächlichen Punktkapazitäten erneut; an F₄ wird Rang drei der dort eindeutigen Relation geprüft. Für die spätere quadratische Form gilt die Spezialisierung für jede konkrete Wahl von p_G.

**Nachgerechnet (linear/search.py):** Alle 651 Viererräume Q in F₂⁶ zerfallen in sieben GL₃×GL₂-Bahnen der Größen 21,7,63,126,252,14,168. Im linearen Fall ist die Relation an (1,ω) der Kern der 3×4-Kontraktionsmatrix Q₁+ωQ₀; die Relation muss eindimensional sein und die volle 3×6-Koeffizientenmatrix Rang drei haben. Insgesamt 151 notwendige Tafeln T. Der universelle Produktraumtest aus R §2.3 (`linear/check.cpp`, wiederverwendet) entfernt 89, also genau 62 bleiben. Alle 62 haben dim B*=24 (erneut in den Liftrechnungen geprüft); der Test zählt alle 63 Nichtnull-Linksmatrizen und ihre erlaubten binären Rechtsräume.

Anders als bei u=1 dürfen wir Q nicht von vornherein eine feste projektive Außenrichtung für die bewegliche Relation aufzwingen. Die sieben Bahnen sind daher anstelle der früheren fünf Q'-Bahnen zu verwenden.

Die quadratische zusätzliche Rechnung steht in §6.

## 3. Zweiter Ansatz: Mehrreferenz-Normalen-/Brent-Lift

Sei zunächst c=4 mit G(v)=v₀G₀+v₁G₁. Die Normalendecodierung (B §2.1, R §3.1) ist hier unverändert. Für Ω hat A_t Rang zwei. Die konstanten η und die zwei Koeffizienten η₀,η₁ des proportionalen Werts von G(v) ergeben λ_t^V∈F₂⁶ und die Normalenzeile n_t=N_t⊗λ_t^V, N_t=A_{t,0}×A_{t,1}. Mit C_Ω als Matrix der tatsächlichen Ω-Ausgaben,
```
C_Ω N=L,    L(a⊗G)=a×G,    l=rank L≤18.
```
N ist die Matrix der n_t als Zeilen. Auf den 62 Tafeln ergibt der Prüfer zudem Rang des universellen Normalenzeilenspanns = l (17 oder 18); damit liegt jede tatsächliche Normalenzeile in im Lᵀ. Der folgende Kerntest verlangt diese Ranggleichheit nicht grundsätzlich, der implementierte lineare Test kontrolliert sie aber mit.

### 3.1 Bewegliches ξ als Koeffizientenvektor

Die Relation in T_F∩(A*⊗H(v)) ist eindeutig. Auf der affinen Karte v=(1,z) bilde man den polynomialen Kernerzeuger der 3×4-Matrix Q₁+zQ₀ aus ihren vier 3×3-Minoren (Vorzeichen entfallen). Kein nichtnulliger Nenner und keine Annahme konstanter Relation nötig; ein gemeinsamer Faktor ist erlaubt. Die Kerngerade ist generisch eindimensional. Die Kombination der vier T-Zeilen mit diesen Koeffizienten liefert R(z). Ihre beweglichen Spalten sind (P(z),zP(z)); die konstanten Spalten ergeben die entsprechenden polynomialen Normalenwerte.

Für jede erlaubte Ω-Zeile ist dann g_t(z)=R(z) auf den fünf generischen η-Werten ausgewertet. Das ist polynomial, da die bewegliche η linear homogen ist. B §2.1 ergibt A_tᵀg_t(z)=ξ_t(z)(z,1). Also ξ_t(z)=A_{t,1}·g_t(z) polynomial. Alle Koeffizienten des Vektors ξ(z) gehören einzeln zu U_r, weil ξ(z)∈U_r⊗F nach der rohen Frobeniusrelation gilt und U_r konstant binär ist. Der programmierte polynomial-binäre Koeffizientenvergleich prüft die andere Komponente A_{t,0}·g_t(z)=z ξ_t(z). Der Grad ist höchstens vier (eine konservative Obergrenze); die Kodierung reserviert fünf Bits.

### 3.2 Rohfehler als weitere Ausgaberelationen

Für jeden Produktkandidaten ist aus §1.2 der Fehler T_t(z) direkt linear in den Produktkoordinaten berechenbar:
```
T_t(z)=W_{G₀,t}(z)/z₁ = W_{G₁,t}(z)/z₀.
```
Schreibe E_t∈F₂⁶ für seine zwei 3-Komponenten-Koeffizienten. Für einen wirklichen Y-Block bilde E_Y=span{E_t:t∈Y}. Alle reinen Y-Produkte haben E_t=0. Wenn u=2, darf E_Y nicht null sein; sonst läge T in P₁ K₀, während K₀=0. Beim Einzelblock hat E_Y daher Rang eins. Beim geraden Dreier gilt T_{t_i}(z)=κ_i(z) k_i, und die Summe T_{t_1}+T_{t_2}+T_{t_3}=0, weil die Summe der Produkte eine τ-Scheibe ist. Wegen κ₃=κ₁+κ₂ folgt k₁=k₂=k₃≠0. Damit hat E_Y genau Rang zwei. Bei u=3 ist jeder Y-Block ein Graphpaar, E_Y=0.

Für jedes f∈E_Y^⊥ gilt (f(E_t))_t∈K, weil die Koeffizienten von T in K³ liegen; auf Y ist diese Relation null. Also gehören die f(E_t) beschreibenden Ω-Spalten zum gleichen U_r wie die Koeffizienten von ξ. Das ist eine zusätzliche Kopplung, die der vorige (2,1,1)-Lift nicht brauchte.

### 3.3 Der gemeinsame Rest als Matrix, nicht ein einzelner Referenzwert

Erlaube zunächst eine vergrößerte Y-Hülle Y′: die volle reine Hülle Y_pure (alle Produkte mit beiden ρ-Zeilen in W_p*) plus die Kosets des tatsächlich gewählten Zusatzblocks (null bei u=3). Im Produktquotienten Q_P modulo Y′ erfüllen tatsächliche Ω-Spalten P_t
```
τ_Q=P C_Ωᵀ,       Lᵀ=Nᵀ C_Ωᵀ.
```
Setze W=τ_Q(ker Lᵀ). Da rank C_Ω=18, dim W≤18−l. Im Quotienten um W ist τ_Q=F Lᵀ für einen linearen F auf im Lᵀ, mit beliebiger linearer Fortsetzung. Dann gilt
```
Z_t=P_t−F n_t mod (Y′+W),         Z C_Ωᵀ=0.
```
Jede skalare Koordinatenspalte der zeilenweise notierten Restdaten gehört zu U_r. F wird durch binäre Gaußelimination auf den 42 Zielbasisvektoren und deren Alt-Bildern konstruiert (R §3.2).

Fasse nun je Kandidat t die Daten zu einer Zeile zusammen:
```
z_t = (Z_t, alle ξ-Koeffizienten, (f(E_t))_{f in Basis E_Y^⊥}).
```
**Notwendig:** Die z_t der tatsächlichen Ω-Stellen spannen einen Raum Z_* der Dimension ≤u, und
```
rank span{(n_t,z_t)} − rank span{z_t} ≥ l.          (4)
```
Herleitung: Jede Zeilenkombination aus C_Ω annihiliert die z-Spalten, ihre Normalenbilder sind die Zeilen von L; diese spannen einen l-dimensionalen Raum. Das ist genau die Projektion des Kerns der z-Abbildung auf die Normalenkomponente. Damit gilt (4) unabhängig davon, ob die ξ-Koeffizienten allein U_r aufspannen.

Die vollständige endliche Suche über mögliche Z_* benötigt keine Aufzählung von Ausgabematrizen. Man gruppiert die Ω-Kandidaten nach ihren z-Werten. Ein möglicher Raum Z_* besitzt eine Basis aus höchstens u nichtnulligen Gruppenschlüsseln. Erzeuge sämtliche solche Basen, lasse alle Produkte mit z∈Z_* zu und prüfe (4) mit der wirklichen **gemeinsamen** Zeile (n,z) (nicht mit getrennten Rangmaxima der Normalen). Nullschlüssel und Gruppen mit n=0 werden ebenfalls behalten. Die zugelassene Menge kann größer als 18+u sein; das ist eine notwendige Testbedingung. Ein Fehlschlag ist endgültig für das Modell und den Block, Bestehen noch keine Brent-Zerlegung.

## 4. Ergebnis des gemeinsamen Tests mit den tatsächlichen Zusatzblöcken

Der Einzelblock wird aus den zulässigen Rechtsräumen sämtlicher 21 binärer Rang-eins-Linksmatrizen erzeugt. Dreier: sämtliche ρ₃ und sämtliche t≠0 aus W_p*; die beiden anderen ρ sind dann durch §1.3 festgelegt. Nichtnulligkeit aller drei Faktoren wird geprüft. Im Quotienten modulo Y_pure reichen die beiden Kosets des Dreierblocks. Addiert man reine Produkte, ändert sich E_t nicht. Die 24 reinen Richtungen werden in diesem Schritt noch als voller Raum B* zugelassen.

**Nachgerechnet (`linear/joint2.cpp`):** Die 62 universellen Modelle, alle drei Blockzahlen, exakte Berechnung der Normalen, der ξ-Polynome und der Rohfehlerwerte, Vergleich (4):

| Blockzahl | Modelle vor Test | Modelle nach Test |
|---|---:|---:|
| u=2, (P,C₃,S₁)=(24,0,1) | 62 | 0 |
| u=2, (23,1,0) | 62 | 1 |
| u=3, (24,0,0), lineare Bewegung | 62 | 0 |

Das Programm prüft sämtliche möglichen Z_* von Dimension ≤u, durch höchstens u erzeugende Gruppenschlüssel. Im Dreierrest bleibt lediglich T=(81,1024,8226,131072) in der Bitordnung (äußere Zeile, 6 Labels) des Prüfers. Der Berechnungsweg ist unabhängig von der Annahme eines primitiven oder konstanten ξ.

## 5. Der letzte Dreier: simultaner Fano-Label-Lift (dritter Ansatz für u=2)

Bei dem letzten T haben die Punktlabeldimensionen in der Reihenfolge p=1,…,7 den Wert (4,4,4,4,4,2,4), ihr gemeinsamer Labelschnittraum I Dimension zwei (Σ dim=26, dim B*=24). Der Normalenrang l ist 18. Die genaue erneute Bestimmung des Blocks und seiner Herkunft aus §1.3 ist notwendig; ein Quotientenkoset allein bestimmt nicht den Punkt.

**Nachgerechnet:** Nach dem groben gemeinsamen Test und dem Spezialfarb-Evaluationsbudget bleiben genau zwei Dreierkoseträume bei globaler Koset-Deduplikation. Die anschließende Rechnung führt die geordneten Rohkosets und ihre Punktattribution ausdrücklich mit: sechs zu prüfende Kombinationen aus Block und zweidimensionalem Schlüsselraum, alle am Punkt p=6 mit je 314 Ω-Kandidaten. Das sind Kandidaten, nicht gezählte Ω-Stellen eines Verfahrens. Die genaue Anzahl steht im vollständigen Referenzlauf.

### 5.1 Lokale Farbhüllen mit gemeinsamem Referenzsystem

Für einen Produkttensor P ist die binäre Pfadabbildung
```
π(P)=( A_t v⊗B_tᵀJ₂v )_{v=(1,0),(0,1),(1,1)}∈(A⊗X)³.
```
Ihr Kern ist der τ-Raum (BL §3.1). Für tatsächliches V_Y=π(span Y) gilt π(P_Ω) C_Ωᵀ=0 modulo V_Y. Wenn der tatsächliche z-Schlüsselraum Dimension zwei hat, spannen seine skalaren Spalten das ganze U_r. Also ist π(P_t) mod V_Y eine lineare Funktion des zweidimensionalen Schlüssels z_t. Anders als bei u=1 dürfen die drei Nichtnullklassen verschiedene Bildwerte tragen, aber der dritte ist die Summe der beiden anderen. Es reicht, zwei unabhängige Klassen als Referenzen zu wählen. Falls der tatsächliche Schlüsselraum kleiner wäre, hätte der vorherige Test den kleineren Raum als eigenen Fall zugelassen; im letzten Register bestehen keine solchen Fälle. Der Prüfer behandelt einen unerwarteten kleineren Schlüsselraum konservativ als nicht ausgeschlossenen Fall.

Wähle für jeden Punkt p drei lokale Reinpaar-Teilräume U_{p,0},U_{p,1},U_{p,2}⊂W_p*. Sie sind direkt in W_p*, weil die τ-Richtungen der einzelnen Paare und des Dreiers unabhängig sind. Am Dreierpunkt muss t zusätzlich unabhängig von ihren drei Summen sein. Im lokalen Pfadraum sind die zwei kanonischen Dreierpfade (a,0,w),(0,b,w). Alle tatsächlichen Dreierpfade mit demselben Punkt und denselben Kosets unterscheiden sich durch reine Verschiebungen (α,0,γ),(0,β,γ), α,β,γ∈W_p*, und t verschiebt sich um α+β+γ (BL §3.2, §4). Der Grund ist, dass die beiden einzelnen Produkttensoren im Quotienten modulo voller reiner Hülle denselben Koset besitzen; für dieselbe linke Rang-eins-Matrix ist ihre Differenz dann rein **an diesem Punkt**. Die Koeffizientenzählung geschieht daher mit der wirklichen Punktattribution, nicht nur mit dem globalen Kosetspan.

Für einen festen Punkt lassen wir die vollen reinen Pfadräume aller anderen Punkte und die dortigen kanonischen Dreierpfade im Quotienten verschwinden. Hierbei gehen alle möglichen reinen Verschiebungen an anderen Punkten automatisch im gelockerten Raum auf. Im verbleibenden Quotienten wählen wir die drei U-Räume und am Dreierpunkt die oben beschriebenen Verschiebungen. Danach muss es eine lineare Abbildung des gemeinsamen Schlüsselraums nach diesem **selben** lokalen Quotienten geben, die alle tatsächlichen Ω-Pfade modulo der gewählten Räume trifft. Die Werte der beiden unabhängigen Schlüssel können aus den Kandidaten gewählt werden (bei tatsächlichem Schlüsselrang zwei gibt es zwei solche Stellen); der Wert des dritten Schlüssels ist fest, der Nullschlüssel hat Bild null.

Für jede Entscheidung speichert der lokale Test genau die Menge der Kandidaten, welche die Abbildung erfüllen, mit dem Paarpreis dim U_{p,0}+dim U_{p,1}+dim U_{p,2}. Enthält keine solche Menge Zeilen (n,z) vom Rang 20=l+2, ist sie unmöglich. Die Voraussetzung Rang 20 folgt aus (4) und tatsächlichem Schlüsselrang zwei.

### 5.2 Alle sieben Entscheidungen gleichzeitig

Man darf nicht für jeden Punkt verschiedene Ω-Stellen als Zeugen benutzen. Deshalb schneiden wir die Kandidatenmasken der sieben lokalen Entscheidungen, behalten ihren gesamten Paarpreis und verwerfen jede Zwischenmaske mit Rang <20. Die Summe der Paarpreise muss genau 23 sein. Zusätzlich führen wir den Schnitt
```
I ∩ (U_{p,0}+U_{p,1}+U_{p,2}+⟨t⟩ am Dreierpunkt)
```
in Labelkoordinaten mit; der Schnitt über alle Punkte muss null sein, denn die einzige Fano-Quadrikrelation ist die gemeinsame Labelrichtung. Ohne diese Bedingung wären die 24 τ-Richtungen nicht unabhängig. In dieser letzten Stufe ist noch immer **keine** identische Wahl der globalen I³-Pfadverschiebung vorgeschrieben. Das ist eine notwendige Relaxation des vollen Fano-Label-Liftes (BL §7), nicht ein behaupteter exakter Hebungstest.

**Nachgerechnet (`linear/simul.cpp`):** Der Test rekonstruiert aus dem vorherigen Restregister sämtliche lokal zugehörigen Dreierpfade. Für beide verbleibenden Dreierkosets bestehen an *jedem einzelnen* Punkt lokale Modelle. Nach der Kopplung der Masken und des Paarpreises ist die gemeinsame Auswahl dagegen leer. Der Referenzlauf zeigt die Zahlen 4,17,72,12,0 in der Schnittfolge (die Punktreihenfolge steht in der Ausgabe; sie wird nach der Anzahl lokaler Möglichkeiten gewählt). Schon vor der eigentlichen globalen I³-Verschiebungswahl gibt es keine gemeinsame Maske. Gleichwertige Masken werden nur bei gleichem Preis und günstigerem Labelschnittraum dominiert; das vergrößert allenfalls die notwendige Auswahlmenge.

Damit fällt auch (P,C₃,S₁)=(23,1,0). **Das ganze Tupel (2,1,2) ist ausgeschlossen** unter den übernommenen Eingängen. Der Vergleich mit den einzeln passierenden Punktquotienten ist eine gezielte Negativkontrolle des zusätzlichen Kopplungsschritts.

## 6. Der quadratische gemeinsame Fehler bei u=3

Dieser Zweig ist nur bei dim K₁=2 aus §1.2 nötig; die linearen Fälle wurden in §4 erfasst. Es gibt keine zusätzlichen Y-Blöcke. Der gesamte Y-Produktspann liegt in Y_pure. c=3 oder c=4, V hat Dimension sechs.

### 6.1 Zulässige Ω-Produkte in gemeinsamen Koeffizientenkoordinaten

Der konstante Rohsyzygieerzeuger k∈K₀ verschwindet auf Y und annihiliert beide Spalten A_{t,0},A_{t,1} auf Ω. Da die Spalten dort unabhängig sind, gilt k_t=χ_t N_t, χ_t∈F₂. Für G∈V gilt
```
ℓ_t(z)×Gρ_t(z)=χ_t N_t p_G(z).
```
Daher liegt Gρ_t(z) in im A_t (sonst läge das Kreuzprodukt mit ℓ_t(z) nicht in der Normalengeraden); das gilt für alle z und damit für beide Spalten. Es gibt also eine 2×2-Matrix M_t(G) mit G B_tᵀJ₂=A_t M_t(G). Die Abbildung M↦det(z,M z) hat Kern genau die Skalarmatrizen und ist surjektiv auf P₂. Für p(z)=a z₀²+b z₀z₁+c' z₁² wähle die Sektion
```
M(p) = [[b,c'],[a,0]].
```
Für jede Ω-Stelle muss damit eine einzige χ_t und ein binärer Labelvektor λ_t∈F₂⁶ existieren, so dass für alle sechs G_j
```
G_j B_tᵀJ₂=A_t(λ_{t,j} I₂ + χ_t M(p_j)).
```
Für die c konstanten Generatoren ist p_j=0. Für die restlichen Generatoren sind die p_j unabhängig, t=6−c. Der gemeinsame χ_t ist entscheidend: sechs getrennte Aktivitätsbits würden die rohe Fehleridentität nicht abbilden.

Die erweiterte Normalendecodierung wäre ebenfalls verfügbar: für G∈H(v) ist M(p_G)v=μv, der gemeinsame Korrekturwert μχ_t verschwindet in der Normalensumme, weil Σ_t k_{t,i} C_t=0 (k_i∈U_r). Somit C_Ω N=L wieder mit n_t=N_t⊗λ_t; das übernimmt die lineare Fortsetzung von R2 §4.2 ohne dessen 17er-Budget. Die Koeffizienten von ξ sowie die drei k-Koordinaten könnten als gemeinsame Referenzlabels nach §3 benutzt werden. In diesem Zweig genügt aber schon der erste universelle Produktraumtest, also wird kein globaler Suchlauf über 21 Ω-Stellen benötigt.

### 6.2 Vollständige endliche Erzeugung

Für c=3 ist Q ein Viererraum in F₂⁹. Der notwendige Punktpreis vor Erzeugung der Konstanten ist Σ_p max(2,rank Q(p))≤18 (siehe §2). 

**Nachgerechnet (`quad/q3.cpp`, `quad/search3.py`):** Alle 3 309 747 Viererräume, davon 1 720 243 mit diesem Punktpreis. Diese verteilen sich in 145 disjunkte Bahnen unter GL₃×GL₃; der Prüfer löscht genau die gesamte Bahn jedes Repräsentanten und kontrolliert die Summe. Die anschließende T-Erzeugung nach §2, inklusive der Existenz mindestens einer F₄-Relation vom Rang drei, lässt 227 Tafeln. Erlaubt werden bei der Vorprüfung alle 14 projektiven F₄-Auswertungsvektoren mit binärem Spannrang zwei; dies umfasst jede Basis von P₂ am Punkt (1,ω). Danach werden **sämtliche** 168 geordneten unabhängigen Quadriktripel geprüft, damit keine mögliche Auswertungsrichtung durch den Q-Basiswechsel verloren geht.

**Nachgerechnet (`quad/search4.py`):** Für c=4 wird der Viererraum Q in F₂⁶ mit denselben sieben Bahnen wie in §2 erzeugt. Hier dürfen an F₄ **alle fünf** projektiven Auswertungsrichtungen der beiden Quadriken vorkommen, auch binäre. Insgesamt 151 Tafeln nach den notwendigen Kriterien. Die 42 geordneten unabhängigen Quadrikpaare enthalten 18 mit gemeinsamer Linearform (bereits linearer Fall), also bleiben 24 geordnete Paare ohne gemeinsamen linearen Faktor, und alle 24 werden getestet.

### 6.3 Universeller Produktraum statt Mehrreferenzen-Suche

Für jedes T und jede Polynomwahl p_j identifiziere X mit ann(T)⊂F₂¹⁸. An (1,ω) muss die Q-Kontraktion mit (p_j(1,ω)) Rang drei haben und ihre eindeutige Kerngerade eine H-Relation vom Rang drei liefern. Erst danach erzeuge alle zulässigen Ω-Produkte: 42 Rang-zwei-Linksmatrizen, je die 64 λ und beide χ; beide aus §6.1 berechneten Rechtszeilen müssen in ann(T) liegen. Erzeuge ihre gemeinsame binäre Produktspanne zusammen mit Y_pure. Eine tatsächliche Zerlegung kann darin nur enthalten sein, wenn **alle 42 Brent-Zielbasisvektoren** im Spann liegen. Zusätzlich muss es mindestens einen χ=1-Kandidaten geben, weil k≠0. (Dieses letztere Kriterium ist bereits in der Herleitung enthalten.)

**Nachgerechnet (`quad/quad.cpp`):**

| c | T | Quadrikparameterfälle | mit eindeutiger F₄-Relation Rang drei | davon mindestens ein χ=1-Kandidat | vollständige Brent-Zielspanne |
|---:|---:|---:|---:|---:|---:|
| 3 | 227 | 38 136 | 28 512 | 18 528 | 0 |
| 4 | 151 | 3 624 | 2 028 | 1 026 | 0 |

Unter den Fällen mit χ=1 liegen höchstens 36 bzw. 33 der 42 getesteten Zielbasisvektoren im universellen Spann. Die genaue Histogrammausgabe steht in der Referenz. Es ist nicht erforderlich, eine konkrete Ω-Ausgabe oder einen Farbblock zu wählen; dieser notwendige, stark vergrößerte Produktraum genügt bereits.

**Unabhängig nachgerechnet (`quad/independent.cpp`):** Der zweite Prüfer benutzt für alle 28 512 + 2028 Spezialfarb-Fälle eine andere Koordinatenordnung (label-major, rechte Zeilen in ρ-Reihenfolge statt B-Reihenfolge), reduzierte Gaußelimination mit *niedrigstem* Pivot, und erzeugt die siebenstelligen λ/χ-Räume als Kernel der linearen Gleichungen (statt alle 128 rechten Parameter durchzugehen). Die Sektion M(p) hat hier den oberen linken Koeffizienten null statt dem unteren rechten; beide unterscheiden sich nur in einem Skalarmultiplikator. Die beiden Anzahlen aktiver Fälle 18 528 / 1 026 stimmen genau, und erneut gibt es null vollständige Zielspannen. Die unabhängige Rechnung prüft die Produktraumentscheidung für die vollständige Spezialfarb-Eingangsliste, nicht eigenständig deren Herleitung aus den Profilbedingungen.

Hiermit fällt auch der quadratische Zweig von (2,1,3). Zusammen mit §4 fällt das **gesamte Tupel (2,1,3)**.

## 7. Restregister nach dieser Notiz

**Hergeleitet aus D §5, dem vorigen BL-Ausschluss und §§1–6 dieser Notiz:**

| d_Ω | q_Ω | u | Block-/Bewegungslage | Ergebnis |
|---:|---:|---:|---|---|
| 2 | 1 | 1 | 24/23/22 Graphpaare | ausgeschlossen in R+BL (übernommen) |
| 2 | 1 | 2 | 24 Graphpaare + Einzel | ausgeschlossen §4 |
| 2 | 1 | 2 | 23 Graphpaare + Dreier | ausgeschlossen §5 |
| 2 | 1 | 3 | 24 Graphpaare; lineare G | ausgeschlossen §4 |
| 2 | 1 | 3 | 24 Graphpaare; gemeinsame Quadriken | ausgeschlossen §6 |
| 1 | 2 | 1,2,3 | D=3 | nicht Gegenstand dieses Auftrags; offen |
| 2 | 2 | 1,2,3,4 | D=4 | nicht Gegenstand dieses Auftrags; offen |

Damit bleiben sieben Rang-drei-Hilfstupel, die drei mit (d_Ω,q_Ω)=(1,2) und die vier mit (2,2). Die bereits erfolgte Reduktion der maximalen Paarbasis auf β≤24 ist übernommen; alle Möglichkeiten der beiden angefragten Tupel wurden hier nach der **Blockzahl** erfasst, nicht nur im β=24-Rand. Kein Ausschluss von 14.3, kein exakter neuer Rang für Breite 14 als Gesamtaussage.

**Vermutet (gezielter Anschluss):** (1) ist auch bei D=4 nützlich, dann mit j(ℒ)≤3 statt 1. Der nächste enge Schritt wäre, die K₁-Eingänge für (d_Ω,q_Ω)=(1,2) zu bestimmen. Obwohl dort die direkte Punktzerlegung C_Y=S_Y fehlt, gilt die polynomiale Y-Teilbarkeitsbedingung weiterhin. Der kubische Syzygienpreis und der gemeinsame Rohfehler-/Normalenlift bleiben deshalb Kandidaten; die 24 reinen Potentialrichtungen dürfen dort nicht blind übernommen werden.

## 8. Prüfer und Reproduktion

Der ZIP enthält die Programme in zwei Ordnern. `linear/check.cpp` ist der exakt aus R/BL übernommene universelle Produktspanntest; `search.py`, `joint2.cpp`, `simul.cpp` erweitern die bisherige Kodierung. `quad/q3.cpp`, `search3.py`, `search4.py` erzeugen die notwendigen Q- und T-Tafeln; `quad.cpp` führt die Spezialfarb- sowie Produktspanntests und die vorgesehenen Mehrreferenzgleichungen aus (keine Tafel gelangt in letztere). `independent.cpp` kontrolliert die quadratische universelle Produktraumrechnung mit eigener Kodierung. Alle Modelle und Restlisten werden im Lauf neu erzeugt; insbesondere wird die letzte Einzeltabelle an den Simultantest aus der tatsächlichen Ausgabe weitergegeben. Kein Zufall, kein MILP-Negativresultat und keine vorausgesetzte Referenz-Suchliste. Kein Lean-Lauf.

`run.sh` ist POSIX-sh-kompatibel, arbeitet in einem temporären Verzeichnis, setzt PYTHONSAFEPATH=1, erzeugt die Gesamtausgabe und vergleicht sie zeichengenau mit `ref.txt`. Die leeren Restdateien werden zusätzlich geprüft.

**Nachgerechnet:** Voller Lauf mit gesetztem PYTHONSAFEPATH=1 und POSIX-Aufruf `sh run.sh`, Rückgabecode 0, Referenzvergleich identisch. Laufzeit 51,812 Sekunden einschließlich aller Kompilierungen; Referenzerzeugung 60,987 Sekunden.
