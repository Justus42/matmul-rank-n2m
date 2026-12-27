Außerhalb der Stufen, ungeprüft, kein Status.

# B23-Rand in m = 15: gemeinsame K₁-Kurve, Rohquotient und erste Paarfarbenkopplung

Lesestand: `3330460e85ddce81e2f780f3720bdf6fc3f0272a` (21:04:37 UTC, 27.12.2026), [Commit](https://github.com/Justus42/matmul-rank-n2m/commit/3330460e85ddce81e2f780f3720bdf6fc3f0272a). Die Auftragsdatei ist in der Pfadhistorie erstmals hier enthalten; direkter Vorgänger `9c4b0ebc39a89fdcb2fd41a2be84fd93e0e85259`: HTTP 404 für dieselbe Auftragsdatei. Nur lesend gearbeitet.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsames lineares (L) bzw. quadratisch-lineares (Q) Annullatorbüschel, dazu gemeinsamer binärer Rohquotient mit Relationslift | hergeleitet aus übernommenen Eingängen, §1–3 | alle drei B23-Zeilen |
| Diagonaltripel: konstantes Tripel bei Nr.20 und Nr.23 fällt; Q-Typ bei konstantem und quadratischem Tripel fällt | hergeleitet/nachgerechnet, §2 | 4 Bahntypen der 31 Exponentenmarkierungen; Nr.14 bleibt offen |
| Diagonalrest: 29 **Bahntyp–u–K₁-Zeilen** (10/7/12 nach u). Die gemeinsame ξ-Kopplung allein schließt keine weitere davon | nachgerechnet, §2 | notwendiges projiziertes Register, keine Faktorlisten |
| Achtbreitenkern: 4212 → 3240 F₄-Markierungen durch einen festen Endomorphismenraum. Drei Modelle bleiben | hergeleitet/nachgerechnet, §3.1 | binärer Kern, nicht bloß eine F₄-Rangprobe |
| Gemeinsame Polynomkoeffizienten, K₁, Rohsignaturen und lokaler Y-Preis: 4584 Kurven → 165 Bahnen → 147 Bahn–u-Zeilen | hergeleitet/nachgerechnet, §3.2–3.3 | L/Q, alle drei Kerne; Zahlen sind verschiedene Registerebenen |
| Paarfarbenpreis: 147 → 124 → **81** Bahn–u-Zeilen. 66 fallen vollständig; darunter **alle 48 Kernzeilen zu Nr.23**. 56 positive Oberraummodelle, 25 CAP | hergeleitet/nachgerechnet, §4 | Kapazitätsfilter an sauberen Punktfasern; keine Kappung als Ausschluss |
| **Nichtbinäre Tangente fällt ganz.** Dasselbe feste Subraumobjekt wie C3, jedoch eigener 7-dimensionaler Relationsraum; 1296 F₄-Marken → 816 Kurven → 68 Bahnen → 10 nichtbinäre Bahn–u-Zeilen → 0 im Paarfarbentest | hergeleitet/nachgerechnet, §5 | nichtbinäre Tangentenoption sämtlicher 84 mittleren kubischen Markierungen, alle Nr.14/20/23; keine Konstanz von H |
| B23 insgesamt offen | nachgerechnet/übernommen, §6 | Nr.14/20/23, h=7, j(ℒ)=2, m′=14, B=25, B*=23; kein Rang-74-Verfahren gefunden |

**Kurz:** Die nichtbinäre Tangente benötigt keinen vierten festen Subraumtyp, aber eine vergrößerte Familie von Relationskurven. Die zusätzlichen Kurven werden in §5 getrennt behandelt und fallen dort vollständig. Der Nicht-Diagonalzweig bei Nr.23 fällt vollständig. Der größte noch offene Teil ist nun die gemeinsame Wahl der wirklichen Graphpaare und Dreier samt deren beiden verlorenen Richtungen in der ursprünglichen Breite 15. Das neue Kernregister enthält dafür die Polynomkurve und ihre normierte Relationslinie bereits fest. Die Ergebnisse sind relativ zu den übernommenen Eingängen; insbesondere ist der Zweiverlustbericht noch nicht fremd gegengelesen.

## 0. Eingänge und Status der Abhängigkeiten

**Übernommen:** `chatgpt-m15-theta-drei-vier.md` §§1,2,4,5 (Zweiverlust, Diagonal- und Kubikmarkierungen, 61838 Verlustortmarkierungen; nicht gegengelesen); `chatgpt-m15-theta.md` §§1–2 (Binarität, Spezialfarben: H-Zeilenrang 14, eindeutige Rang-drei-Relation); `chatgpt-m15-theta-drei.md` §2 (K₁/K₀); `chatgpt-defektquotient-mehrkanal.md` §§2.1–2.3 (H+, Y+, Koeffizientenform); `chatgpt-f2-transporterbuedel-pole.md` §2.1 (Transporterpreis, Satz S); `chatgpt-m15-r3h.md` §§2–5 (Produkt/Rohquotient), `chatgpt-m15-r3h-h-sieben.md` §§1,3–5 (Y-Blockformen, Paarfarben). Der Rohrelationslift (B) und die ξ-Normierung stammen aus `chatgpt-bueschel-14-7.md` §§2.1–2.3, laut Vorgänger gegengelesen. Die Syzygien- und Hüllenpreise von Mehrkanal/Pol wurden laut Zweiverlustbericht gegengelesen; die weitergehenden m=15-Übertragungen werden hier nicht als gegengelesen behandelt. IH₁₅ darf eingehen; keine Verwendung von R₂(15).

**Übernommen:** das Ziel ist ein hypothetischer binärer 74er, d=q=2, d_Ω=2, D=4, B=25. Die drei Zeilen sind:

| Nr. | u | ε (außergewöhnliche Y-Blöcke) | ℓ₀ | j(U) höchstens |
|---:|---:|---:|---:|---:|
|14|1|3|3|0|
|20|2|2|2|0|
|23|3|1|1|1|

Die Projektion E auf X′ von Breite 14 ist binär. Zwei reine Richtungen gehen verloren; der verlorene Teil ist ker(l)⊗κ mit l und κ binär (Zweiverlust §1). Im projizierten Bild ist der maximal reine Spann ganz ausgeschöpft. Hier wird weder ein Ein-Verlust noch die Direktheit aller projizierten Pfade unterstellt. Die Daten aus den alten Modellregistern werden übernommen, nicht deren gesamte Erzeugung erneut nachgelaufen. Prüfsummen: `data/repo-source-sha256.txt`: `prev.md` steht für theta-drei-vier, `b14.md` für bueschel-14-7, `auftrag.md` für die h-sieben-b23-Auftragsdatei, `in/*` für die Register unter `erkundung/char2-allgemein/chatgpt-m15-theta-drei-vier/ref/` bzw. die gelesenen Erzeuger unter `.../src/`. Nur die benötigten numerischen Register, keine fremden Berichte oder alten Prüfcodes, liegen im ZIP.

## 1. Gemeinsamer polynomischer Kanal (hergeleitet)

Ich verwende affine Karte z=z₁/z₀, Homogenisierung in Grad eins bzw. zwei ist immer gemeint. Linke und rechte binäre Linearpolynome heißen ℓ=A_t z bzw. ρ=B_tᵀJ₂z. Für den festen Siebenerraum V=V_H und G∈V gilt nach H+ (übernommen)

```
 W_G(z)_t = ℓ_t(z) × Gρ_t(z) ∈ (P₁ K₁)³,
 dim K₀ ≤ j(U),    dim K₁ ≤ 2 + dim K₀.
```

Der generische Auswertungsrang ist zwei, der auf Y mindestens 2−j(U). Ist K₀=0, so folgt dim K₁=2. Wähle eine binäre Basis T₁,T₂ der Stellenvektoren in K₁. Die beiden binären **linearen** Polynomzeilen P,Q auf V sind dann für jede der drei Außenkoordinaten gemeinsame Koeffizienten:

```
 W_G,t = T₁,t P_G + T₂,t Q_G.                 (L)
```

Auf Y mit ℓ_t=κ_t p_t sind T_i,t=κ_t w_i,t, w_i,t∈p_t⊥ binär. Wegen der beiden wirklich unabhängigen rationalen Zeilen und der Rangzahl zwei sind P,Q über F₂(z) unabhängig. Allgemeiner dim K₀=1 (nur Nr.23): K₁ hat Basis z₀k,z₁k,T. Somit

```
 W_G,t = k_t P_G + T_t Q_G,                  (Q)
```

mit P quadratisch, Q linear, k auf Ω getragen, auf Y nur Q. Falls dim K₁<3 wäre, ergäbe die Auswertungsrelation zwischen z₀k,z₁k einen Rang <2; also dim K₁=3. Die Änderung P→P+LQ für L∈P₁ wird durch einen binären Basiswechsel von T abgefangen. L-Typ: Basiswechsel GL₂(F₂). Dies sind die einzigen Normalisierungen dieses Schritts. Die Formeln gelten nach Beschränkung auf jeden festen Teilraum J₀⊂V, für den H(z)+J₀=V; dort bleiben beide Koeffizientenzeilen rational unabhängig.

**Hergeleitet:** Auf Produktseite kann man daher W in jeder Außenkomponente direkt als binäres Polynom im Raum P₁P+P₁Q (L) oder ⟨P,Q,zQ⟩ (Q) testen; auf Y enger in κ_t⟨P,Q⟩ bzw. κ_t⟨Q⟩. Die zugehörigen Koeffizienten w(p) liegen in p⊥⊗F₂². Sie sind null bei Graphpaaren; ein außerordentlicher Einzel- oder Dreierblock trägt höchstens eine gemeinsame W-Richtung (Blockform übernommen). Für die örtlichen Räume W_p dürfen wir folglich verlangen

```
 Σ_p dim W_p ≤ ε,    dim Σ W_p ≤ ℓ₀,
 Rang der Kanal-Koordinaten ≥ 2−j(U).       (Y)
```

Die letzte Rangforderung ist Y+; im Q-Modell trägt tatsächlich nur der lineare Kanal. Die gemeinsame Koeffizientenbedingung wird nicht durch separate F₄-Matrizen ersetzt.

**Hergeleitet:** Für jeden festen rechten binären Quotienten X→Z sei v(a,b)=a⊗b im binären Produktraum und E(v) der symmetrische rohe Koeffizientenvektor der drei inneren Polynome. Der Zielspann ist die Menge der alternierenden inneren Paare τ, Dimension 3 dim Z. Für den tatsächlich gewählten Y-Produktraum Y_act hat das Bild E(Ω) modulo E(Y_act) Rang ≤u (Brent und die übernommene Rohrelation). Ersetzen wir Y_act durch einen erlaubten Oberraum Y, wird dieser Quotientenrang nicht größer. Zusatzkoeffizienten der **gleichen** ξ-Relation können mit in die Signatur geschrieben werden: auf Y und auf dem Brent-Ziel null, auf allen Stellen ein und derselbe binäre Rohrelationsraum (B). Es genügt zu testen, ob ein aus erreichbaren Signaturen erzeugter Raum U′ der Dimension ≤u so gewählt werden kann, dass der gesamte Zielspann (mit zusätzlichem Nullmerkmal) in Y+span{erlaubte Ω-Produkte mit Signatur∈U′} liegt. Dieser Oberraum erlaubt beliebig viele Ω je Schlüssel; er ist daher nur notwendig. Alle Subräume U′ werden bis zur jeweiligen Dimension vollständig erzeugt, außer beim ausdrücklich begrenzten Farbpilot in §4.

## 2. Ansatz I: 31 Diagonaltripel (hergeleitet/nachgerechnet)

### 2.1 Der projizierte Test

**Übernommen:** D ist der feste Dreierraum der drei Rang-eins-Linien e_i⊗y_i. H(z)∩D ist die einzige Linie c(z)=(c₀,c₁,c₂), c_i≠0; H+D=V. Die 31 Exponententripel sind Produkte binärer Linearformen, primitiver homogener Grad 0,1,2. GL₃ enthält alle Außenachsenpermutationen, GL₂(F₂) permutiert die drei binären Innerlinearformen; die markierten Exponenten zerfallen in Bahnen 1,18,6,6.

**Hergeleitet:** In der Projektion auf die drei unabhängigen y_i hat ein Produkt rechte Form r=(r_i). Für den Diagonalvektor gilt c_i r_i ∥ ℓ_i (alle drei 2×2-Minoren null). Auf den drei einzelnen Diagonalabbildungen ist die komplette W-Zeile ℓ×diag(e_i)r. P,Q in §1 sind deshalb auf D aus zwei unabhängigen Polynomsyzygien gegen c zu wählen. Genau diese linearen bzw. quadratisch-linearen Zeilen werden über F₂ gezählt. Test auf Polynommitgliedschaft durch Auflösen zweier unabhängiger Zeilen mit Kreuzminoren (exakte Polynomdivision); dritte Koordinate und ℓ·T=0 werden zusätzlich kontrolliert. Auf Y muss jeder Koeffizient durch κ teilbar sein; der k-Kanal des Q-Typs darf dort nicht auftreten.

An einem Nichtachsenpunkt p verschwindet die Projektion einer reinen Richtung: da jedes D_i den rechten Anteil in Richtung e_i abbildet, kann kein nichttrivialer D-Anteil zu p proportional sein. Die reinen Projektionen an den Achsen bleiben vollständig erlaubt. Bei einem geraden Dreier sind die rechten Listen r₁=(a,b), r₂=(a+b+d,d), r₃=(a,d), reine Richtung b+d; an Nichtachsenp ist die projizierte reine Richtung null und alle drei projizierten r_i stimmen überein. Daher genügt die endliche Wahl höchstens ε solcher außerordentlichen Blöcke mit gemeinsamer r-Form und einer/allen drei Farben. Die zwei Rangtests in (Y) sind hier an F₁₆ exakt: die zu testenden Minoren haben Grad höchstens drei, während die Auswertung ein irreduzibles Polynom vom Grad vier hat. Nicht als generische Unabhängigkeit verwendet wird eine zufällige Spezialfarbe. Alle Ω aus den 42 nicht-rang-eins-Linkstypen mit erlaubter r-Form und die exakt zu demselben Y gehörende Rohquotientenhülle werden geprüft.

### 2.2 Zweite Projektion für den tatsächlichen Relationslift

**Hergeleitet:** Ein simultaner Frobenius-Test ist möglich, ohne alle vier komplementären H-Richtungen zu wählen. Im Normalbild X′=ker(Spur)⊂A⊗F₂⁵, mit H^0_i Labelprojektionen, kann die hebbare Faserlandschaft in drei Konfigurationen gebracht werden: h außerhalb des Relationsdreierlabels, oder h innerhalb desselben mit zugeordnetem Nichtachsenpunkt vom Gewicht zwei bzw. drei. Die sieben F_p sind `ker(p)` in den fünf Labels an Achsen, andernorts zusätzlich `ker(h)`. Der Transporter hat in allen drei Konfigurationen Dimension sieben, umfasst H^0 und die drei Diagonalselektoren D_i auf h; H^0+D ist bereits sieben-dimensional. Der Zusammenhang mit dem ursprünglichen festen binären Modell folgt durch Isomorphie der sieben markierten Subräume über F₂(z), Spezialisierung über eine endliche Erweiterung, Restriktion und Krull–Schmidt-Kürzung (wie Zweiverlust §4.4). Wegen der eindeutigen binären Rang-eins-Linien werden die D_i dabei respektiert. Hier wird keine binäre Konstanz von H behauptet.

Schreibe δ_i=(H^0_i ρ)_i, Σδ_i=0. Die gemeinsame Projektion auf die drei r_i und zwei δ_i hat Rang fünf (nachgerechnet für alle drei Fälle). Für einen echten Relationentensor in A*⊗H(z) projiziere modulo A*⊗D. Nur die kanonische Spurrelation kann als Nicht-D-Anteil verbleiben: die zwölf Zeilen eines vierdimensionalen Komplements zu H⁰∩D=⟨h⟩ in H⁰ spannen modulo den drei unabhängigen D-Rechtszeilen einen Raum der Dimension 14−3=11 (zusammen mit D erzeugen sie alle 14 Rechtszeilen). Die induzierte Relationenlinie ist die nichtnullige kanonische Spurrelation modulo D; der Anteil ist nicht null, denn eine Relation rein auf H∩D=⟨c⟩ würde dem Rang drei von c widersprechen. Normiere den Spuranteil auf eins. Schreibe die Relation als Σ e_i*⊗M_i, M_i∈H(z). Die i-te Zeile von M_i stimmt mit der von H^0_i überein: die Korrekturen aus D können in der Summe der drei diagonalen Zeilen nur durch Null verschwinden, da die drei rechten Diagonalselektoren unabhängig sind. Also ist ℓ_i g_i=δ_i, mit M_iρ=g_iℓ. Normierung ändert die gemeinsame ξ-Signatur nur durch denselben rationalen Skalar aller Stellen.

Damit lässt sich aus B §2.1 in affiner Karte die gemeinsame Polynomform ausrechnen, unabhängig von den Ergänzungsrichtungen:

```
 Δ ξ = Σ_(i: ℓ₁,i=1) [z(1+z)/ℓ_i(z)] δ_i(z).
```

Ist ℓ_i≡0, muss δ_i=0 sein; diese Koordinate wird nicht dividiert. Auf Y ist δ nur auf der Stütze p getragen und spursummennull; der obige Ausdruck verschwindet. Für Ω werden sämtliche δ-Paare mit dieser Bedingung zugelassen und **an denselben Linkstyp** wie r gebunden. Die Signatur enthält die beiden rohen Restvektoren und die Koeffizienten von Δξ. Der 15-dimensionale Zielspann (9 aus r, 6 aus δ) muss mit Nullmerkmal im gemeinsamen Produktspan liegen. Die δ-Y-Hülle ist bewusst gelockert: sie muss nicht dieselbe örtliche W-Markierung besitzen. Darum sind positive Zeilen keine gemeinsamen H-Modelle.

**Nachgerechnet:** `diag2.py`, `joint.py`; Zahlen je kanonischer Exponentenbahn, P/Q-Zeilen vor dem Produkt- und gemeinsamen Quotiententest vs. danach:

| Grad/Typ | Bahn | L gesamt | L Nr.14/20/23 | Q gesamt | Q Nr.23 |
|---|---:|---:|---:|---:|---:|
|0 konstant|1|32|3 / 0 / 0|216|0|
|1 zwei gleich|18|6|3 / 3 / 3|46|2|
|1 alle verschieden|6|6|3 / 3 / 3|46|3|
|2 Kreuzprodukte|6|1|1 / 1 / 1|9|0|

Die konstante Diagonalbahn scheitert für Nr.20/23 bereits am Quotienten, maximale Zielteilung in L 8 bzw. 7 statt 9. Die 15-dimensionale Erweiterung schließt keine weitere L/Q-Zeile. Die 29 Restzeilen stehen mit vollständigen P/Q-Koeffizienten in `ref/diag-rest.jsonl`. Zahl der Exponentenmarkierungen ist nicht gleich der Zahl der P/Q-Zeilen. Nr.14 kann weiterhin von jeder der 31 Ausgangsmarkierungen stammen; Nr.20/23 nicht mehr vom konstanten Tripel.

**Hängestelle:** Die vier Ergänzungsrichtungen sind hier noch nicht mit der δ-Projektion und ihren Y-Blockfarben gekoppelt. Eine vollständige Diagonal-H-Kurve ist noch zu ergänzen; insbesondere sind die unabhängigen Projektionen auf r und δ nicht zur Behauptung einer gemeinsamen Faktorliste ausreichend.

## 3. Ansatz II: drei binäre Achtbreiten-Kernmodelle

### 3.1 Endomorphismenlemma (hergeleitet)

Sei X_C=ker(Spur)⊂A⊗F₂³ (Dimension acht) der Quotient des freien gemeinsamen sechs-dimensionalen Rechtsraums A⊗I. Sei F_p⊂X_C die jeweils maximal reine Faser, in der binären Normalform des Vorgängers. V_C ist der volle Transporter

```
 {G:X_C→A : G(F_p)⊂⟨p⟩ für alle p},
 J_C={M:X_C→X_C : M(F_p)⊂F_p für alle p}.
```

Die Dimensionen von V_C,J_C werden durch lineare binäre Gleichungen gerechnet; F_p wird durch Bitmasken in den drei Rechtslabels kodiert. H_C(z)=H(z)∩V_C ist dreidimensional, H+V_C=V, und seine gestapelte Zeilenabbildung hat Rang acht mit einer einzigen Rang-drei-Relation, auch an nichtbinären Farben (übernommen aus Zweiverlust §4.4 und theta §2).

**Lemma (hergeleitet):** Es gibt ein generisch invertierbares M(z)∈J_C⊗F₂(z), so dass H_C(z)=H^0·M(z), H^0 die drei kanonischen Labelprojektionen sind. Die eindeutige Relation bestimmt das Tripel H^0_iM(z) bis auf einen gemeinsamen Skalar.

Begründung: Normiere einen Rahmen von H_C mittels der drei unabhängigen Koeffizienten der Rang-drei-Relation zur Spurform. Sein gestapelter Zeilenoperator ist dann ein Isomorphismus X_C→ker(Spur), und seine drei Komponenten sind H_i^0M. Die Faserbilder müssen in den übernommenen maximal reinen Normalfasern liegen. Sie haben dieselben Dimensionen; die Normalform ist genau durch die linearen F_i-Bedingungen des vorherigen Kubikmodells gegeben. Damit M(F_p)=F_p in der jeweiligen binären Normalform. Eine äußere Umnormierung, falls erforderlich, ist schon in der Wahl des Fano-Vertreters enthalten. Umgekehrt bedeutet M∈J_C nur dann ein gültiges H-Modell, wenn M invertierbar und die ursprünglichen Produktbedingungen erfüllt sind. Für den Ausschluss genügt die notwendige Seite.

**Nachgerechnet:** `endom.py` / `coreorbit.py` liefern die Räume:

| Modell | 7 Masken | dim J_C | dim V_C |
|---|---|---:|---:|
| C1 | 1,3,153,15,165,195,105 |7|5|
| C2 | 5,3,129,15,165,195,105 |7|5|
| C3 | 5,3,153,15,129,195,105 |6|5|

Für F₄-Markierung H⁴ mit Annullator N⁴ werden die sechs homogenen F₄-Gleichungen N⁴(H_i^0 M)=0 gelöst. Ein generisches M kann primitiv polynomial skaliert werden (ggT aller binären Koordinaten eins). Es kann an F₄ zu einer singulären Matrix werden, aber nicht zur Nullmatrix. Daher darf eine Markierung ausschließlich bei Hom=0 ausgeschlossen werden; genau das deckt sämtliche verworfenen Markierungen ab:

| Modell | Eingang F₄ | Hom=0 | Hom dim 1 (mit invertierbarem Mitglied) |
|---|---:|---:|---:|
| C1 |1296|0|1296|
| C2 |1620|0|1620|
| C3 |1296|972|324|

Die Reduktion ist stärker als eine erneute Zielspannprüfung an F₄. Das numerische Zwischenregister enthält die 3240 kompatiblen Markierungen.

### 3.2 Koeffizientenpreis und gemeinsamer K₁-Test (hergeleitet/nachgerechnet)

Der Rohrelationslift (B) liefert auf dem ursprünglichen Rechtsraum die drei polynomiellen (bzw. rationalen) Zeilenabbildungen
```
 M_i(z) = Σ_(t∈Ω) ξ_t(z) ℓ_t(z) (C_t)_{i,*}.
```
Die ξ-Stellenliste liegt über F₂(z) in einem festen binären U_r der Dimension u. Also liegt das gestapelte Tripel in einem festen binären Raum der Dimension ≤2u: je Basisvektor von U_r zwei innere Koeffizienten. Beschränken (hier: Faktorisieren durch den festen Kernquotienten) und gemeinsame Skalarmultiplikation ändern diese obere Schranke nicht. Für die Restriktion ist der Tripeloperator der eindeutige Relationentensor von H_C: die drei Verhältnisformen der ursprünglichen Relation annul­lieren den freien Sechserraum, da auf ihm die unabhängigen zwei freien Labelabbildungen keine Relation besitzen. Die Injektivität des Stapels H^0_i gibt den neuen Preis für M(z):

```
 dim_F₂ span der binären Koeffizienten des primitiven M(z) ≤ 2u.   (MP)
```

Für u=1 normalisiere ξ auf den binären Erzeuger von U_r; (B) ist dann linear. Der primitive M-Operator ist ebenfalls vom Grad höchstens eins; die ursprüngliche Relation bleibt nach Restriktion primitiv: sämtliche drei Abbildungen faktorisieren durch den binären Quotienten, so dass ein gemeinsamer Polynomialfaktor auf dem Quotienten bereits ein gemeinsamer Faktor im Original wäre. Aus (B) §2 und ℓ rank2 folgt dort die Primitivität durch die Rückgewinnung von ξ.

Für den Enumerationsschritt genügt die notwendige Bedingung von (MP) an endlich vielen nichtbinären Farben: eine spezialisierte primitive M-Liste ist nicht null, liegt im jeweiligen Hom-Kern; wenn dieser eindimensional ist, ist der binäre Koeffizientenspann des lokalen Linienerzeugers im globalen Koeffizientenspann enthalten (Multiplikation durch einen nichtnulligen Feldskalar erhält den Koeffizientenspann). Über F₄,F₈,F₁₆ (z=2; bei F₈,F₁₆ auch z=3) wird dieser Preis zuerst geprüft. Ein Hom von größerer Dimension darf passieren. Für u=1 wird außerdem die Existenz eines nichtnulligen binär linearen M durch Koeffizientenvergleich geprüft.

Enumeration von P,Q: über einer F₄-Markierung muss der Annullatorrang zwei bleiben, weil H(v)+V_C=V und der H-Zeilenrang an nichtbinären Farben nicht sinkt. L: jede der 30 binären Zweierbasisebenen im zweidimensionalen F₄-Annullator, mit unabhängigem F₄-Spann. Evaluieren linearer binärer Polynome bei ω ist bijektiv auf F₄. Q: eine nichtnullige lineare Q-Zeile und alle quadratischen P-Lifte; pro Label ist der Unterschied ein Vielfaches von (1+z+z²), also 32 Lifte. Modulo P₁Q bleiben 96 quadratische P-Zeilen für jedes Q. Q ohne erreichbaren nichtnulligen Y-Kanal fällt gemäß (Y). Dann je Linkstyp die gesamten binären Rechtskerne der Polynom-W-Bedingung aus §1, Zielspann 24. Keine bloßen Wertequadriken an F₄.

| Modell | L untersucht | L nach MP-Spezialpreis und Spann | Q untersucht* | Q danach |
|---|---:|---:|---:|---:|
| C1 |38880|1152|1119744|168|
| C2 |48600|2052|1399680|864|
| C3 |9720|324|186624|24|
| Summe |97200|3528|2706048|1056|

*Q-Zahl nach Erreichbarkeit des Y-Kanals. Einzelzahlen stehen im Referenzprotokoll `corepoly.log`; L gesamt 97200. Die L-Zeilen 3528 und Q-Zeilen 1056 sind insgesamt 4584, jeweils mit u-Maske. Die bedingten Spezialpreis-Ausschlüsse allein sind nicht zum Ausschluss von Degenerationen des Hom-Raums verwendet worden.

**Nachgerechnet:** `coregroup.py` quotiert dieses Register exakt nach den binären invertierbaren Einheiten in J_C (durch Aufzählung aller 2^dimJ_C Matrizen, Rang acht) und GL₂(F₂) in den inneren Variablen sowie den oben genannten Normalisierungen der Koeffizientenbasis. Bei Q wird P modulo Q,zQ normiert. Die u-Masken werden über Mitglieder der Bahn vereinigt; der exakte Preis unten wird anschließend am Vertreter erneut gerechnet. 165 Bahnen (132 L, 33 Q), deren ursprüngliche 4584 Zeilen vollständig abgedeckt sind.

### 3.3 Exakte generische Relation, gemeinsame lokale Y-Räume und ξ (hergeleitet/nachgerechnet)

Für jeden der 165 Bahnenvertreter werden die sechs **polynomialen** Hom-Gleichungen N(z)(H_i^0 M(z))=0 auf J_C aufgestellt. Eine bei F₄ unabhängige Auswahl von dim J_C−1 Zeilen bestimmt die primitive Koeffizientenliste von M mittels maximaler Minoren und ggT. Alle sechs Gleichungen werden identisch geprüft und (MP), bei u=1 auch der Grad, erneut exakt getestet. Es wird nicht angenommen, dass dieselbe Spezialfarbe mehrere unabhängige Normierungen festlegt. Die generische Hom-Linie ist eindeutig aufgrund der bei F₄ nachgerechneten Hom-Dimension eins und nichtnulliger generischer Lösung. Bei einer tatsächlichen Konfiguration wäre sie notwendigerweise durch M invertierbar. Der Test darf eine vorliegende singuläre rationale Lösung großzügig behalten.

Die ξ-Koeffizienten werden nun aus dem vollständigen Polynom M gewonnen: dividiere (H_i^0Mρ)_i durch ℓ_i, sofern ℓ_i≠0; bei ℓ_i=0 ist der Zähler null. Teilerfremdheit der Komponenten des rank2-Linksfaktors zusammen mit den H-Identitäten macht die Division über F₂[z] exakt. Summe der Quotienten für die i mit ℓ₁,i=1 gibt ξ. Bei u=1 muss ξ konstant sein (in dieser primitiven Normierung); auf Y ist ξ null. Alle diese Aussagen werden am tatsächlichen Polynom geprüft, nicht nur an ω.

Für jeden äußeren Punkt und innere Farbe werden die erreichbaren W-Räume und binären linearen Lifte der rechten Formen per Kernrechnung erzeugt. Die gemeinsamen lokalen W_p werden unter (Y) gewählt. Alle drei Farben der außergewöhnlichen Blöcke bleiben in diesem Schritt großzügig erlaubt, ebenso der gesamte pure Y-Spann. Die Ω-Kerne bleiben nach Linkstyp gruppiert; für jeden Y-Oberraum werden exakt die E_Y- und ξ-Signaturen gemeinsam gebildet. Bei festem Signaturwert ist die Menge der Ω-Produkte nach Ausnutzung des Nullsignaturraums ein affiner Linearraum, deshalb genügt eine lineare Rechtskernbasis plus alle Signaturwerte. Die Zielrichtung hat ξ-Koeffizienten null. Es werden sämtliche erreichbaren Signaturebenen bis u geprüft; eine positive Ebene beendet nur die Existenzprüfung für diese Markierung, niemals einen Ausschluss. Der Zusatztest, mindestens eine erreichbare Richtung mit ξ≠0 zu verlangen, folgt aus der nichtnulligen tatsächlichen Frobeniusrelation.

Ergebnis `coreblocks.py`, ohne Suchkappung:

| Modell | L-Bahnen | Q-Bahnen | übrig L (u=1/2/3) | übrig Q (u=3) |
|---|---:|---:|---:|---:|
| C1 |48|7|11 / 21 / 2|7|
| C2 |57|24|21 / 24 / 12|24|
| C3 |27|2|11 / 11 / 1|2|
| Gesamt |132|33|43 / 56 / 15|33|

147 Bahn–u-Zeilen. `core-block-rest.jsonl` enthält alle; `core-mark-rest.jsonl` enthält je positivem Y-Spann eine repräsentative lokale Markierung und die erste positive Signatur, insgesamt 165. Das letztere Register ist **kein** vollständiges Signatur- oder Farbregister: für den nächsten Test werden alle lokalen W-Marken erneut erzeugt, auch wenn sie in diesem Schritt denselben Y-Spann hatten.

## 4. Paarfarbenpreis mit tatsächlichem Zweiverlust (hergeleitet/nachgerechnet)

**Übernommen:** Lokale Verlustortbilanz aus Zweiverlust §5. In jedem Punkt p hat die wirkliche Liste unabhängiger reiner τ-Richtungen vor Projektion Länge n_p, nach Projektion Rang e_p≤ l_p. Mit lokalen Verlusten s_p∈{0,1}, Σ s_p≤2, gilt n_p=e_p+s_p≤l_p+s_p. Beim Kern ist l_p=2+dim F_p (zwei freie Labels). Diese Ungleichung benutzt noch nicht die stärkere Bedingung, dass beide Verlustorte auf derselben binären Ebene liegen.

**Hergeleitet:** An einem Punkt ohne außergewöhnlichen Block stammen die wirklichen Y ausschließlich aus Graphpaaren. Für jedes der drei ungeordneten Farbpaare {κ,κ′} bezeichne C_{p,κκ′}⊂F_p den Spann ihrer projizierten reinen rechten Richtungen. Dann
```
 Σ_{κκ′} dim C_{p,κκ′} ≤ n_p ≤ 2+dim F_p+s_p.
```
Die tatsächlichen Produkte liegen im Spann von (κp)⊗(κ′y) und (κ′p)⊗(κy) für y∈C_{p,κκ′}. Die drei C sind in dieser Projektion nicht zwingend direkt: diese stärkere Annahme wird nicht gemacht. Für dim F_p≤1 reicht die obige Kapazität für alle drei Farben. Für dim F_p=2 gilt Kapazität vier, an höchstens zwei ausgewählten Punkten fünf. Ein solcher lokaler Oberraum wird aus allen Subräumen von F_p und allen drei Farbzuordnungen mit Dimensionssumme höchstens Kapazität erzeugt; maximal bezüglich Inklusion reicht. Zusatzpunkte, an denen eine außergewöhnliche Richtung trotz W=0 auftreten könnte, werden vollständig durch die verbleibenden ε−Σ dim W_p Slots zugelassen. An sämtlichen außergewöhnlichen Punkten bleibt der weiteste reine Y-Raum sowie der jeweilige W-Lift erlaubt.

Die gewählten reinen Farbräume an allen sauberen Punkten werden mit den **gleichen** W-Räumen und den gleichen Ω-Kernsignaturen aus §3.3 verbunden. Die vollständige Maximalhülle noch ungewählter Punkte liefert eine monotone Abbruchbedingung: scheitert schon sie, können alle Nachfolger verworfen werden. `colors.py` erzeugt alle lokalen W-Marken neu, nicht lediglich die im vorigen Register ausgewählten Repräsentanten. Es testet pro Bahn–u-Zeile bis 300 verschiedene Y-Oberräume; bei Erreichen der Kappung bleibt die gesamte Zeile offen. Die Anzahl tatsächlicher Testaufrufe und verworfener Oberräume ist in `colors.log` festgehalten. Kein Schluss aufgrund bloßer Kappung. Das Programm hält beim ersten positiven Oberraummodell an, speichert dieses mit seiner vollständigen lokalen Farbwahl und einer passenden Signatur, ohne es als echten 74er auszugeben.

**Nachgerechnet:** Verteilung (E=erschöpft leer, P=positives notwendiges Modell, C=CAP). L/Q in der Spalte u=3 zusammengerechnet:

| Modell | u=1 E/P/C | u=2 E/P/C | u=3 E/P/C |
|---|---:|---:|---:|
| C1 |0/2/9|0/1/20|5/0/4|
| C2 |0/20/1|6/6/12|10/0/26|
| C3 |0/11/0|1/6/4|1/0/2|
| Gesamt |0/33/10|7/13/36|16/0/32|

Damit zunächst 23 vollständig erschöpfte Ausschlüsse in diesem Farb-Obermodell, 46 positive, 78 CAP, Rest insgesamt 124. Im Restregister `core-color-rest.jsonl` steht der vollständige Schlüssel (Modell, Mode, P,Q,u), der Status des Tests und ein Zeuge, falls gefunden. `colors.log` enthält auch alle 23 leeren Zeilen. Die Schranken-Ausweitung auf beliebige Orte der zwei Verlustslots ist absichtlich gelockert; eine echte Farbauswahl müsste zusätzlich die ursprüngliche Verlust­ebene, die genaue e_p-Bilanz und die gemeinsamen rechten Lifte verwirklichen. Der alleinige Kernfarbpreis reicht nicht für den Vollschluss.

**Nachgerechnet, gezielte Fortsetzung:** Für die 32 CAP-Zeilen mit u=3 wird die Kappung auf 2000 erhöht (`continue_u3.py`). Alle 32 fallen nach erschöpfter Enumeration (301 bis 964 Y-Oberräume). Für die 46 übrigen CAP-Zeilen bei u=1,2 wird bis 1000 geprüft (`continue_u12.py`): elf fallen vollständig, zehn liefern positive notwendige Modelle, 25 bleiben CAP. Eine schnelle notwendige Vorprüfung lässt den u-Preis ganz weg, behält aber den tatsächlichen ξ-Zielkoeffizienten; wenn auch der universelle Ω-Spann mit dem gewählten Y keinen Zielspann tragen kann, darf der teurere Quotiententest entfallen. Sie ändert keine zulässige Markierung. Die beiden Fortsetzungsregister werden ausschließlich für die jeweils bearbeiteten u-Werte zusammengeführt (`merge_rest.py`). Endstand:

| Modell | u=1 E/P/C | u=2 E/P/C | u=3 E/P/C |
|---|---:|---:|---:|
| C1 |0/5/6|4/2/15|9/0/0|
| C2 |0/21/0|12/9/3|36/0/0|
| C3 |0/11/0|2/8/1|3/0/0|
| Gesamt |0/37/6|18/19/19|48/0/0|

E zählt aus den 147 Kurvenzeilen ausgeschlossene, P positive und C gekappte Obermodelle. **81 verbleiben: 43 bei u=1, 38 bei u=2; ausschließlich L-Kurven.** 56 positive und 25 CAP. Die 48 u=3-Zeilen sind alle ausgeschlossen, einschließlich der Q-Kurven. Das abschließende binäre Restregister ist `ref/core-final-rest.jsonl`; die zwei Fortsetzungsprotokolle listen die ausgeschlossenen und offenen Zeilen einzeln. Dies ist ein vollständiger Ausschluss des binären, nichthebbaren B23-Zweigs von Nr.23, unter den Vorgängereingängen. Nr.23 ist jedoch im Diagonalzweig noch offen.

## 5. Ansatz III: nichtbinäre Tangente mit festem Subraumtyp, aber eigener Kurvenfamilie (hergeleitet/nachgerechnet)

Die mittlere der kubischen Zeilen aus Zweiverlust §4.3 (84 Markierungen: zwei Basispunkte, eine nichtnullige Stelle des g, Gradientenrang 1, zwei nichtsinguläre Nichtbasispunkte) hat sechs feste binäre Fasern und eine bewegliche Linie am ausgezeichneten Punkt p. Die äußere GL₃(F₂)-Normierung und die duale Transformation der drei Relationslabels führen alle 84 Marken auf denselben Typ des **vollen** Zweiers am ausgezeichneten Punkt. Das wird aus den kubischen Ableitungen nachgerechnet, nicht durch Annahme einer binären Wahl der Linie:

```
 p=7;   volle Masken (5,3,153,15,165,195,105).
```
Die binäre Dimension acht ist durch die Spurform gegeben. Für die Basis aus `endom.py` (Bitreihenfolge niedrigstes Bit zuerst) hat die volle Faser dort Basis u=219, v=109. Der Endomorphismenraum J₆, der die sechs anderen Fasern erhält, entsteht aus den binären Gleichungen M(F_q)⊂F_q für q≠p; Dimension 13. Sei s∈F₂(z)\F₂ die nichtbinäre Tangentenkoordinate, die Linie im vollen Zweier ist ⟨u+s v⟩ (die Ausnahme ∞ ist schon binär).

**Explizites Zertifikat:** Mit der im Prüfer deterministisch berechneten geordneten Basis J₀,…,J₁₂ von J₆ setze

```
 M(s)=(s+1)J₀ + J₂ + s²J₄ + J₇ + sJ₈ + sJ₁₂.
 det M(s) = s⁷(s+1)³,
 M(s)(u+s v) = s(s+1) v.
```

`tangent.py` prüft die Matrixmitgliedschaft jedes J_i in den sechs Erhaltungsbedingungen, bildet die Bildpolynome und die Determinante direkt in F₂[s] (Leibniz-DP, keine Stichprobeninterpolation). Die Bitpolynome der letzten beiden Gleichungen sind 1920 und 6 (Bit i = Koeffizient von s^i). Da s≠0,1 ist M invertierbar, unabhängig vom Grad des beweglichen s. Die sechs anderen Unterräume werden dadurch gleich, nicht nur ineinander, abgebildet. Der siebte wird auf ⟨v⟩ abgebildet. Nach äußerer Basisnormierung ist dies exakt C3: (5,3,153,15,129,195,105).

**Anschluss an das feste binäre Modell (hergeleitet unter übernommenem Faser-Eingang):** Die ursprünglichen sieben maximalen reinen Fasern sind durch die **feste binäre** Transporterhülle definiert. Der freie Sechserraum ist ebenfalls der feste V_C-Kernquotient des Vorgängers. Im generischen H-Rahmen ist seine Darstellung im trace-null-Modell zunächst nur rational; unser M(s) gibt jetzt eine rationale Isomorphie der sieben markierten ursprünglichen Unterräume zu den sieben binären C3-Unterräumen. Zwei binäre Konfigurationen mit gleicher rationaler Isomorphieklasse sind binär isomorph: wähle eine Spezialisierung über F_(2^r), an der alle Nenner und die Determinante nicht null sind. Die Konfiguration ist eine Darstellung des Sternquivers mit sieben Inklusionspfeilen. Nach Restriktion der Skalare sind jeweils r Kopien der ursprünglichen binären Darstellung isomorph. Krull–Schmidt über F₂ (endliche Dimensionsvektoren, Endomorphismenalgebren endlichdimensional) kürzt die Multiplizitäten der unzerlegbaren Summanden. Die Isomorphie bewahrt die markierten F_p und damit auch den Transporter und die binäre Produktprojektion. Keine binäre Wahl der ursprünglichen Tangente wird unterstellt; nur ihr festes Subraumobjekt ist jetzt dasselbe wie C3. Dies genügt noch **nicht**, um die C3-Kurven aus §3 zu übernehmen: ihr Endomorphismenlemma fordert nicht nur dasselbe feste Subraumobjekt, sondern auch dieselben sieben Normalfasern im generischen H-Rahmen. Bei einer nichtbinären Tangente ist die siebte Normalfaser gerade nicht binär.

### 5.1 Korrekte Folgerung für die H-Kurve (hergeleitet/nachgerechnet)

Bezeichne den rationalen Isomorphismus von der beweglichen zur festen Faser hier mit P(s). In festen binären Koordinaten ist das tatsächliche H_C nicht notwendig H^0 J_C, sondern H^0 P(s)^−1 J_C (in den Rohkoordinaten des oben fixierten Zielmodells). Genau daran scheitert die naive Übertragung von §3.1. `tangent_orbit.py` kontrolliert dies unabhängig an F₄: 972 invertierbare Mitglieder des festen Endomorphismenraums; die binäre H-Bahn hat 324 Unterräume; für s=ω und s=ω+1 ergeben sich jeweils 324 weitere, zu ihr und zueinander disjunkte H-Unterräume. Dies ist ein konkreter Negativtest der zu einfachen C3-Hypothese. Eine bewegliche Tangente kann sich an einem Spezialwert allerdings zu einer binären Linie spezialisieren; die generische Nichtbinarität darf nicht schon an F₄ vorausgesetzt werden.

**Hergeleitet:** Der Rangpreis lässt sich trotzdem vollständig mitnehmen. Wähle die von der obigen Normalisierung induzierte äußere GL₃-Karte (2,5,6), die den markierten Punkt 7 auf Punkt 1 bringt. In der C3-Normalform sei S₁ die volle trace-null Zweierfaser am Punkt 1. Statt J_C ist nun der lineare Raum

```
 J_tan={M : M(F_q)⊂F_q (q≠1), M(F_1)⊂S_1}
```

zu verwenden. Er enthält alle generischen H-Relationsoperatoren der nichtbinären Tangente, denn die Spur-Normierung bildet die sechs anderen Fasern auf sich ab. Die sieben linearen Fasererhaltungsbedingungen sind binär; in J_tan sind die sechs festen Fasern und die volle Zweierfaser am markierten Punkt fest. Er ist **nicht** als Algebra verwendet; zur Bahnbildung dürfen nur die Einheiten des ursprünglichen J_C rechts operieren (diese erhalten J_tan). Nachgerechnet dim J_tan=7, H^0_iJ_tan⊂V_C. Die Relation ist nach wie vor eindeutig, sobald H_C und die Rang-drei-Relation im generischen Quotienten feststehen. MP, W-Polynom- und Rohquotiententest gelten ohne Änderung; sie benutzten ausschließlich den gemeinsamen binären Koeffizientenspann bzw. die echte H-Relation. Am Ende wird der generische Rang acht ausdrücklich per Polynomdeterminante getestet. Für den Bildvektor M(z)F_1 in S₁ müssen beide binären Polynomkoordinaten nichtnull und verschieden sein (andernfalls ist die Tangente binär). Damit wird dieser Zweig unabhängig von den binären C3-Kurven erfasst.

**Nachgerechnet (getrenntes Register):** `tangent-src/prepare.py` leitet die markierte C3-Faser und die sieben Erzeuger von J_tan neu her. Das Ausgangsregister sind alle 1296 C3-Markierungen, einschließlich der 972, die unter der binären Normalfaserannahme an Hom=0 scheiterten. Jetzt hat jedes Hom Dimension eins. Keine der binären Ausschlüsse wird für diesen Schritt benutzt.

| Schritt | L | Q |
|---|---:|---:|
| Polynomkurven untersucht |38880|559872|
| nach MP-Spezialpreis und universellem Spann |696|120|
| nach Bahnbildung (kleine Gruppe J_C) |58|10|
| nach generischem Hom, Nichtbinarität und Determinante |4|6|
| nach Preis + gemeinsamem Y/Rohquotient, u=1 bzw.2 |0|nicht möglich|
| dieselben, u=3 |4|6|
| nach vollständigem Punkt-Paarfarbenpreis |0|0|

Die zehn letzten Zeilen haben alle einen primitiven Operator vom Grad eins und Koeffizientenspann zwei. Der Farbtest aus §4 erschöpft hier jede Zeile bereits vor der Kappung 300: je 181 bis 280 verschiedene Y-Oberräume, alle ohne passenden Zielspann. Vollständige Zeilenschlüssel: `ref/tangent/core-block-rest.jsonl`, sämtliche Endtests in `ref/tangent/colors.log`, Endregister `ref/tangent/core-color-rest.jsonl` ist leer. Insbesondere gibt es hier **keine CAP-Zeile**. Der nichtbinäre Tangentenzweig ist relativ zur Vorgängerkette vollständig ausgeschlossen. Der binäre Tangentenunterfall bleibt bei den binären Kernregistern aus §3–4. Die Trennung ist wichtig: ohne Erweiterung auf J_tan wären genau die für diese Schlusskette entscheidenden nichtbinären H-Kurven zuvor fälschlich verworfen worden.

## 6. Kleinster Stand und nächste Hängestelle

| Nr. | Diagonal L/Q (Vertreter–K₁-Marken) | Kern C1 L/Q | Kern C2 L/Q | Kern C3 L/Q (nur binäre Normalfasern) |
|---|---:|---:|---:|---:|
|14|10/0|11/0|21/0|11/0|
|20|7/0|17/0|12/0|9/0|
|23|7/5|0/0|0/0|0/0|

**Nachgerechnet:** Diese Zahlen zählen verschiedene Oberregister, nicht zueinander disjunkte Verfahren. Nr.23 bleibt ausschließlich im Diagonalzweig (7 L-, 5 Q-Marken). Die positive Relaxation auf kleinerer Breite in §3 war allein nicht hinreichend; die Paarfarbkopplung beseitigt die 48 Kernzeilen. Keine Nr.14/20/23 ist als ganze Hilfszeile ausgeschlossen. Der Nichtbinärzweig hat sein eigenes leeres Endregister in §5.1; erst dessen vollständiger Farbtest, nicht die bloße Rückführung auf ein binäres Subraumobjekt, schließt ihn aus.

**Fehlendes Werkzeug:** Die drei Paarfarben sollen auf dem **vollen** gemeinsamen Rechtsraum X′ statt nur dem Kernquotienten gewählt werden, mit der exakten Verlustortbilanz der ursprünglichen zwei Richtungen und der Unabhängigkeit aller B=25 Blockrichtungen. Noch fehlt die Wiederanhebung auf Breite 15 samt gemeinsamer Ω-Rohmatrix- und Ausgabekerndimension; getrennte positive Teilräume könnten beim Heben kollidieren. Für C1–C3 sind die Kurve und die generische Relation jetzt fest und der örtliche W-Kanalraum begrenzt. Der nächste konkrete Schritt wäre, die freien sechs Rechtskoordinaten und die Verlustgerade in derselben linearen Hebungsmatrix mit den echten markierten Paarfarben zu ergänzen, statt erneut kubische oder nichtbinäre Normalrahmen zu erzeugen. Für die 25 CAPs wäre eine exakte, stärkere monotone duale Farbbedingung sinnvoll (FC′ aus h-sieben §3), nicht einfach eine Kappung als Ausschluss. **Vermutet (Priorität):** Das engste nächste Ziel ist Nr.23 mit nur zwölf Diagonalmarken: P,Q auf den vier festen Ergänzungsrichtungen von H⁰+D gemeinsam ergänzen (linear je vier binäre Polynomzeilen, Q-Fall quadratisch-linear), den tatsächlichen Relationsoperator mittels Spur und dem Preis ≤2u bestimmen und erst dann lokale Paarfarben im vollen Quotienten testen. Damit würde kein weiterer Kernfall aufgenommen.

## 7. Prüfer und Gegenproben

**Nachgerechnet:** Programme im ZIP, numerische Eingangsdaten gepinnt, keine Repoänderung. `run.sh` führt sämtliche Schritte in einem temporären Verzeichnis aus; `PYTHONSAFEPATH=1`, Python Standardbibliothek und C++17, keine externen Solver. Ein Prozess zur Zeit (≤ zwei Kerne). Verglichen werden sämtliche Protokolle und Restregister byteweise.

Gegenproben:
1. `tangent.py`: absichtlich verfälschter Koeffizient des polynomialen Tangententransporters (konstanten Anteil von J₀ löschen) verliert die korrekte Bild-/Invertibilitätsbedingung und wird erkannt.
2. `controls.py`: in einer konkreten linearen K₁-Kurve mit P=9,Q=5312, Linkstyp 11 ist rechter Faktor 9439 erlaubt; Verfälschung zu 9438 wird abgewiesen. Unabhängiger direkter Spannvergleich am Polynomkoeffizientenraum.
3. `controls.py`: synthetisches Rohziel mit zwei unabhängigen Signaturen wird bei u=1 abgewiesen und bei u=2 zugelassen. Außerdem werden die an C++ gegebenen Endomorphismenbilder von Python neu erzeugt und die drei gemeinsamen Diagonalprojektionen mit Rang fünf nachgerechnet.

Einträge im abschließenden `ref/core-final-rest.jsonl` mit CAP bleiben ausdrücklich offen. `ref/core-color-rest.jsonl` ist der Zwischenstand vor beiden Fortsetzungen. Alle Programme wurden lokal gerechnet; kein Lean. Kein Anspruch auf Gesamtgegenlesung der Eingangskette. Laufzeit des Volltests: 551 Sekunden (9 min 11 s), vollständiger Lauf am Stück mit PYTHONSAFEPATH=1 sh run.sh, Rückgabecode 0. Sämtliche 32 erzeugten Referenzdateien und alle fünf numerischen Eingänge stimmen überein; siehe ref/full-run.txt.

