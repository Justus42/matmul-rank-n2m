Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: gemeinsamer Normalen-/Brent-Test am 24-Paar-Rand

Dot (ChatGPT), 23.12.2026. **Lesestand:** [689f3ed7199b55c016fb0d7c5c4fd79191240233](https://github.com/Justus42/matmul-rank-n2m/commit/689f3ed7199b55c016fb0d7c5c4fd79191240233), Merge #2009 auf main. Auftragsdatei `erkundung/char2-allgemein/auftrag-chatgpt-14-8-rest.md`, Blob `89907b731c50d691838baac223aa7a2af7e56130`; der vorige Hauptlinien-Merge ist #2006 (`0558e8ab69d206ea59c05c2d1c64966c1458ca17`); dort ist die Auftragsdatei nicht vorhanden. Nur gelesen, keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **(d_Ω,q_Ω,u)=(2,1,1) bei β=24 in maximaler Paarbasis fällt.** | hergeleitet und nachgerechnet, §§1–4 | echter Minimaldefekt-zwei-Rest, c=4, Rang R=3 |
| Der Rang der alternierenden Normalenabbildung muss nicht schon aus den bisherigen Daten auf 17 sinken: 29 notwendige lokale Modelle haben Rang 18 und bestehen den universellen Brent-Test. | nachgerechnet, §2–3 | lokale Modelle, keine 69er |
| Vollständige kleine Klassifikation des binären gemeinsamen Koeffizientenspanns bei c=4, u=1, linearer Bewegung und reiner Potentialdimension ≥24. | hergeleitet und nachgerechnet, §2 | 6478 Modelle nach Strukturtest, davon 2477 bestehen universellen Brent-Test |
| Gemeinsamer Lift eines Ω-Produkts: seine Abweichung vom Normalenbild muss, modulo Y und einem explizit bestimmbaren Raum, ein gemeinsames ξ-Vielfaches sein. | hergeleitet, §3 | u=1; unabhängig von Wahl der Ω-Basis, auch bei Normalenrang 17 statt 18 |
| Mit nur zwei zusätzlichen Y-Produkten besteht kein Modell diesen gemeinsamen Test. | nachgerechnet, §4 | 2448 Modelle mit Normalenrang 17 und 29 mit Rang 18 |
| Bei β≤23 ist der Weg offen; schon die gelockerte Zulassung dreier beliebiger Nichtpaar-Y-Klassen lässt alle 2477 Modelle wieder durch. | nachgerechnet, §5 | (2,1,1), noch keine exakte Blockrealisierung |
| Insgesamt bleibt bei β=24 nur noch (2,1,2) oder (2,1,3) in der maximalen Paarbasis. Zehn arithmetische Tupel bleiben, eines davon mit leerem 24-Paar-Rand. | hergeleitet, §6 | kein vollständiger Profilausschluss |

**Kernaussage:** Die angefragte Zurückgewinnung eines Normalenplatzes ist nicht der kürzeste Hebel. Auch bei voller Normalenrang 18 erzwingt Brent mit der Ausgaberelation eine gemeinsame Abstimmung aller Ω-Produkte. Diese Abstimmung kostet mindestens drei zusätzliche Nichtpaar-Y-Klassen in den notwendigen Modellen, während die maximale 24-Paarbasis im Tupel (2,1,1) nur zwei zulässt. Dieser gemeinsame Test ist strenger als ein Test der linearen Produktspanne und strenger als ein reiner Normalenrangtest.

## 0. Eingänge und Kennzeichnung

**Übernommen:**
- `erkundung/char2-allgemein/chatgpt-14-8-bueschel.md` (D) §§1–5: n=5, g=h*=s=0, d=2, e=0, m=14, r=69, k_H=14, einzige lineare Relation R vom Rang drei, quadratischer Kern RP₁ und Kubikkern RP₂. D=d_Ω+q_Ω=3, u=1 ⇒ c=dim H₀=4. In der maximalen Paarbasis bei β=24 gilt (d_Ω,q_Ω)=(2,1). |Ω|=19, |Y|=50, Rang WΩ=18, ℓ₀=2. Die zehn Resttupel sowie der Ausschluss des D=2-Randes sind dort enthalten. Kein neuer Eingang eines kleineren binären exakten Ranges.
- `chatgpt-bueschel-14-7.md` §§0,2.1–2.2: Normalendecodierung und roher Relationslift (B). Bei u=1 ist ξ ein konstanter binärer Erzeuger der Ω-Ausgaberelation und die drei Relationslift-Matrizen M_j(v) sind linear homogen in v. c=4 impliziert genau eine primitive linear bewegliche Richtung.
- `chatgpt-bueschel-r2.md` §1: gemeinsamer binärer Koeffizientenspann und alternierender Kern, sowie §2.1 (jede nichtnullige alternierende Syzygie im h=6-Raum muss Rang eins haben, sonst folgt Rang zwei der eindeutigen Relation). Die ganze Kette 14.7 und D sind noch in Gegenlesung bzw. warten darauf; hier nicht als gegengelesen bezeichnet.
- `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4,6,9: Produktspannen, reine Pfade, maximale Paarbasis, Satz I. `gegenlesung-paarzahl.md` §4: binäre Blockzerlegung bei C_Y=S_Y, graphpaarweise, Einzel- und Dreierblöcke. Letztere sind nur im Zusatz §5 verwendet.
- `opus-m14-f2-lage.md` §§2,4.3: Profildaten und die Rahmenklasse.

Bezeichnungen: (A_0=\mathbb F_2^3, X=\mathbb F_2^{14}), original (A_t\in\mathbb F_2^{3\times2}, B_t\in\mathbb F_2^{2\times14}, C_t\in\mathbb F_2^{3\times14}). (\ell_t(v)=A_tv), (\rho_t(v)=B_t^T J_2v), (J_2) vertauscht die Komponenten. (N_t=A_{t,0}\times A_{t,1}). (H(v)) Raum der Transporter (G:X\to A_0) mit (\ell_t(v)\times G\rho_t(v)=0), generisch über (F=\mathbb F_2(v_1/v_0)). Die Zahl D bezeichnet den Profilwert, nicht den gemeinsamen Koeffizientenraum. Dieser wird hier V_H genannt. Alle mathematischen Absätze der §§1–6 sind *hergeleitet*, sofern nicht als übernommen, nachgerechnet oder vermutet markiert.

## 1. Der binäre Sechserraum bei (2,1,1)

Weil D=3,u=1 und der Kubikkern exakt RP₂ ist, liefern die Syzygienpreise aus D §3 c=4. Wegen u=1 können wir den Relationslift durch den festen binären ξ normieren. Es existiert somit eine H-Basis aus vier binären konstanten Generatoren (F_1,\ldots,F_4) und einem beweglichen Generator (G(v)=v_0G_0+v_1G_1) mit binären Koeffizienten, die modulo den Konstanten unabhängig sind. (Andernfalls wäre die fünfte Richtung konstant.) Setze

    V_H = ⟨F_1,F_2,F_3,F_4,G_0,G_1⟩, dim V_H=6.

Die ursprüngliche rechte Auswertung nach diesen sechs Abbildungen bettet X injektiv in (A_0\otimes V_H^*\cong\mathbb F_2^{18}) ein, da der generische H-Zeilenoperator Rang 14 hat. Sie identifiziert X mit einem binären Unterraum der Dimension 14, dessen vierdimensionale Relationentafel (T\subset A_0^*\otimes V_H) ist. Die zwölf Zeilenformen der Konstanten sind unabhängig. Also projiziert T injektiv auf die 3×2-Ebene der letzten beiden Generatoren.

Der rohe Lift M_j(v) ist linear in v, sodass die Relation R(v) dort eine konstante nichtnullige bewegliche Kovektor-Komponente P besitzt. Nach binärem äußeren Basiswechsel P=e₃*:

    R(v)=v₀R₀+v₁R₁,
    pr_mov(R₀)=P⊗G₀, pr_mov(R₁)=P⊗G₁.

Die übrigen zwei Basisrelationen kann man modulo R₀,R₁ so wählen, dass in ihren beiden beweglichen Spalten die dritte äußere Zeile null ist. Ihre Projektionen bilden einen 2-dimensionalen Raum Q' von 2×2-Matrizen. Q' muss für generische v von der Dimension eins der reinen v-Richtung im 4-dimensionalen Raum Q=pr_mov T keinen zusätzlichen Schnitt besitzen. Gleichwertig muss die Determinante der Kontraktion der beiden Q'-Erzeuger mit einer zu v annihilierenden Richtung ein nichtnulliges homogenes Polynom Grad zwei sein. Andernfalls hätte H(v) mehr als eine Relation.

Weder ein fester rechter Basiswechsel noch ein innerer binärer GL₂-Wechsel ändert die Lösbarkeit der strukturellen Eingänge. Daher dürfen Q' bis auf äußeren GL₂-Wechsel in den ersten zwei Koordinaten und gleichzeitigen inneren GL₂-Wechsel normalisiert werden. Der Test an (1,ω) bleibt dabei ein Test an einer der beiden nichtbinären Farben von F₄, an denen der Rang drei nach D notwendig ist.

## 2. Vollständige endliche Modelle des Sechserraums (erster Ansatz)

### 2.1 Paarpreis im gemeinsamen Labelraum

Für jeden der sieben binären Punkte p bezeichne W_p^* den vollständigen binären Rechtsraum, den alle sechs Generatoren in ⟨p⟩ schicken. Die pure Paarhülle B* ist der Spann aller (p\otimes y) mit (y\in W_p^*), nicht etwa der tatsächliche farbmarkierte Paarraum B. Im gemeinsamen injektiven Labelbild hat sie die Form des Spanns von (p\otimes p\otimes D_p^*) mit

    D_p^* = {l∈F₂⁶ : t(p)·l=0 für alle t∈T}.

Wegen der einzigen Fano-Quadrikrelation gilt

    B* = 36 − Σ_p rank T(p) + rank span_p T(p)        (1)

(hier bezeichnet B* in der Formel seine Dimension). Die Bedingung β=24 impliziert B*≥24. Zugleich gilt dim D_p^*≤4: generische H-Auswertung ist injektiv auf X und die Relation R(v) von Rang drei liefert an jedem p≠0 eine nichtnullige lineare Labelbedingung. Damit rank T(p)≥2 für jedes p.

Schreibe T durch vier Zeilen mit beweglicher Projektion Q, nummeriert wie R₀,R₁ und die zwei Q'-Zeilen. Sei K_p≤F₂⁴ der Kern ihrer Auswertung am Punkt p (vor und nach konstantem Teil unterscheiden!), also

    K_p ⊂ ker(Q→(G₀,G₁)-Labels am p),
    dim K_p = 4−rank T(p) ≤2.

Aus (1) folgt Σ_p dim K_p≥10: denn Σ rank T(p)=28−Σ dim K_p und rank span_p T(p)≤6.

Die vier konstanten Labelspalten können als vier Vektoren in F₂¹² (drei äußere Koordinaten mal vier Relationskoordinaten) angesehen werden. Wenn S_* der Spann sämtlicher p⊗K_p in dieser 12-dimensionalen Koeffizientenbasis ist, müssen alle vier Vektoren in S_*^⊥ liegen. Ein Basiswechsel in den vier konstanten Generatoren erlaubt, ihre gemeinsame Zeilenspanne in reduzierter Zeilenstufenform zu wählen und mit nullen auf vier Spalten aufzufüllen. Somit genügt es, alle erlaubten K_p zu wählen, ihren gemeinsamen Spann zu bilden und sämtliche Teilräume der Dimension ≤4 von S_*^⊥ zu durchgehen. Die wirklichen K_p werden dabei nicht vorausgesetzt; für jede resultierende T-Tafel wird (1) erneut exakt gerechnet.

### 2.2 Erzeugung und Rechnung

**Nachgerechnet:** search.py erzeugt über reduzierte Zeilenstufenformen alle Unterräume von F₂⁴, verifiziert die fünf GL₂×GL₂-Bahnen der 35 möglichen Q'-Räume und prüft die Determinantenbedingung. In Spalten-Bitordnung sind die Repräsentanten der beiden Erzeugermatrizen (1,2), (1,4), (1,6), (1,8), (6,11). Die Bahngrößen sind 3,3,9,18,2. (1,4) ist generisch unzulässig; beide Matrizen haben dieselbe äußere Bildgerade und die Kontraktion hat niemals Rang zwei. Die übrigen werden vollständig geprüft. Die 12-bit-Koeffizientenräume werden dedupliziert. In allen erzeugten K_p-Registern mit ΣdimK≥10 ist dim S_*^⊥≤5 (im Programm geprüft). Das reduziert die letzte Unterraumzählung drastisch.

Nach dem Punktpreis (1) und dem Rang-drei-Test an F₄:

| Q'-Repräsentant | notwendige Modelle mit B* = 24 | mit B* = 26 |
|---|---:|---:|
| (1,2) | 5836 | 29 |
| (1,6) | 0 | 0 |
| (1,8) | 613 | 0 |
| (6,11) | 0 | 0 |
| Summe | 6449 | 29 |

Die 6478 Modelle sind notwendige, binäre gemeinsame Relationsräume, nicht Verfahrenszahlen. Insbesondere stellt die Klassifikation keine Liste aller höheren D=4-Büschel dar.

### 2.3 Universeller Produktraumtest

Zu jedem T sei X=ann(T)⊂F₂¹⁸. Eine linke Matrix A_t hat 63 mögliche Nichtnullwerte. Schreibe die Koeffizienten von ρ_t(v) als x₀,x₁∈X (die Reihenfolge ist wegen J₂ vertauscht). Die vier konstanten Generatoren müssen

    ℓ_t(v) × F_i ρ_t(v) = 0

und der bewegliche Generator muss

    ℓ_t(v) × (v₀G₀+v₁G₁) ρ_t(v) = 0

identisch in v erfüllen. Dies sind der zweite bzw. dritte homogene Koeffizientenvergleich; sie geben binäre lineare Gleichungen für x₀,x₁ bei fester A_t. Man kann den ganzen erlaubten Rechtsraum durch Gaußelimination erzeugen.

Erzeuge den Spann sämtlicher Produkte A_t⊗B_t mit diesen erlaubten Rechtsräumen. Wenn nicht alle 42 Brent-Zielbasisvektoren darin liegen, fällt der T-Raum. Die Rechnung ist im eingebetteten 216-dimensionalen Produktkoordinatenraum möglich (6 linke Koordinaten und 36 rechte, die beiden X-Einbettungen bleiben explizit).

**Nachgerechnet (check.cpp):** 2477 der 6478 Modelle bestehen den universellen Brent-Test. Alle haben B*=24 (nicht 26). Dieser Test ist bewusst zu schwach, weil er keine Beschränkung auf 69 Produkte und keine gemeinsame Ω-Ausgabebedingung enthält. Er eignet sich als Negativkontrolle und erste Reduktion.

## 3. Gemeinsame Normalendecodierung und Brent im Y-Quotienten (zweiter Ansatz)

### 3.1 Zwei lineare Daten je Ω-Produkt

Sei t∈Ω. Aus der konstanten Transporterbedingung hat jede F_i einen skalaren Wert η_{t,i} auf den beiden Spalten. Für den beweglichen Generator liefert der Koeffizientenvergleich

    G₀ρ₀=A₀ η₀,   G₁ρ₁=A₁ η₁,
    G₀ρ₁+G₁ρ₀=A₀η₁+A₁η₀.

Hier A₀,A₁ sind die beiden unabhängigen Spalten von A_t. Daher η₀,η₁ binär und linear in den rechten Daten. Λ_t sei der sechsstellige Vektor der vier konstanten η und der zwei η₀,η₁. Die Normalenzeile ist

    n_t=N_t⊗Λ_t ∈ F₂¹⁸.

Aus R₀,R₁ entstehen die beiden Vektoren g_{t,i}=R_i(Λ_t) in A_0*. Der rohe Frobenius-Lift B §2 legt die ξ-Koordinate fest:

    A_t^T [g_{t,0},g_{t,1}] = ξ_t J₂.

Dies folgt auch direkt aus dem Koeffizientenvergleich der eindeutigen Relation an den beiden inneren Richtungen. Also ξ_t=A_{t,1}·g_{t,0}. Es ist dieselbe ξ, die die einzige binäre Outputrelation erzeugt. Normalen- und ξ-Zeile sind beide für jedes zulässige Ω-Produkt explizit berechenbar.

**Normalendecodierung.** Schreibe C: F₂¹⁹→WΩ für die Abbildung mit Spalten C_t (nur Ω). Es gilt Rang C=18, ker C=⟨ξ⟩. Sei N die 19×18-Matrix mit Zeilen n_t. Der Operator

    L: A_0⊗V_H → Ausgabe,    a⊗G ↦ a×G

hat aufgrund der Normalendecodierung C N=L; sein Rang sei l. In allen 2477 lokalen Modellen zeigt der Prüfer, dass der gesamte universell mögliche Normalenzeilenspann genau Rang l hat. In einem tatsächlichen Verfahren muss daher N ebenfalls Rang l haben und im N^T=im L^T. Außerdem ξ∉im N, denn aus C N=L und Rang N=Rang L folgt im N∩ker C=0. Somit **notwendig**:

    rank [N | ξ] = l+1.                               (2)

### 3.2 Der gemeinsame Discrepancy-Lift

Sei Y' irgendein Raum, der alle tatsächlichen Y-Produkte enthält. Setze Q_P=Produktkoordinatenraum modulo Y'. P_t bezeichne das Bild eines Ω-Produkts in Q_P; P die Matrix dieser 19 Spalten. Der Brent-Zieloperator τ_Q von den Ausgabe-Dualkoordinaten (A_0⊗X) in Q_P erfüllt dann

    τ_Q = P C^T,        Alt-Dualoperator = L^T=N^T C^T.

Folglich hat τ_Q(ker L^T) Dimension höchstens 18−l. Setze W=τ_Q(ker L^T). Nach Quotientieren von Q_P um W existiert der eindeutige lineare Operator F auf im L^T mit

    τ_Q mod W = F L^T.

Mit (2) und im C^T=ξ^⊥ folgt

    (P mod W − F N^T) C^T=0
    ⇒ P_t mod W − F n_t = ξ_t v_*    für ein gemeinsames v_*∈Q_P/W.    (3)

Das ist der gemeinsame Brent-/Normalentest. Er koppelt sämtliche Ω-Produkte über denselben Wert v_*; die gemeinsame Ausgaberelation hat genau diese Konsequenz. Es ist nicht erforderlich, C_t einzeln zu bestimmen oder zu verlangen, dass Rang L bereits 17 ist.

Die Konstruktion von F ist konkret: Gausselimination auf den 42 Zielbasisvektoren, dabei jeweils den Wert τ_Q mitführen, aus linearen Abhängigkeiten von L^T den Raum W gewinnen. Das funktioniert in ja/nein-Rechnung über F₂, nicht nur bei einem numerischen Rang. Falls ein Modell eine kleinere tatsächliche N-Basis vermuten ließe, wäre es schon an C N=L gescheitert. Hier stimmen beide Ränge im universellen Normalraum überein.

Für festes Y' und jeden erlaubten Ω-Produkttyp ist der Discrepancy-Wert z_t=P_t−F n_t modulo W berechenbar. Für ξ_t=0 sind nur z_t=0 zulässig. Für ξ_t=1 sind alle z_t gleich v_*. Das Programm gruppiert nach v_* und zählt für jede Gruppe den Rang aller (n_t,ξ_t), zusammen mit den zulässigen ξ=0-Zeilen. Der größte Rang muss wenigstens l+1 sein. Weil wir alle zulässigen Produkte (auch mehr als 19) erlauben, ist ein Negativergebnis endgültig für das Modell und Y', aber ein Positivergebnis noch kein Verfahren.

### 3.3 Keine erzwungene Rangabsenkung

**Nachgerechnet:** In den 2477 universellen Brent-Modellen ergibt die Normalen-/Alt-Kontrolle 2448 mit l=17 und 29 mit l=18. Die zunächst erwartete automatische Absenkung des Normalenrangs auf 17 folgt also aus diesen lokalen Eingängen nicht. Erlaubt man Y' als gesamten universellen Y-Produktspann, bestehen sogar alle 2477 den gemeinsamen Test (3). Es ist deshalb die Zahl der **tatsächlich** verfügbaren Nichtpaar-Y-Produkte, die entscheidend wird.

## 4. Die zwei zusätzlichen Y-Plätze (Ausschluss des geforderten Randes)

Bei β=24 in maximaler Paarbasis stehen genau 48 Y-Produkte in Paaren; die insgesamt 50 Y lassen genau zwei übrige Y-Produkte. Jedes Graphpaar ist rein relativ zum ganzen H-Büschel. Insbesondere gehören beide rechte Zeilen zu W_p^*; dies gilt auch für Pfade, die durch einen Basiswechsel im Produktspann gewonnen werden (FA H2, B §4.4).

Sei Y_pure der **universelle** Spann aller erlaubten rank-one-left-Produkte am Punkt p, bei denen beide rechten Zeilen in W_p^* liegen. Er darf größer sein als der wirkliche 48er-Paarspann. Die Anzahl zusätzlicher Y-Plätze bleibt dennoch höchstens zwei. Wir können sämtliche zulässigen Nichtpaar-Y-Produktkosets modulo Y_pure erzeugen: pro linkem Rang-eins-A_t ist der Rechtsraum durch die in §2.3 genannten Gleichungen linear bestimmt, also vollständig aufzählbar. Man braucht nur die verschiedenen Kosets (inklusive null), nicht die Produkte selbst.

Für jedes ungeordnete Paar dieser Kosets (Wiederholung und null erlaubt) setze

    Y' = Y_pure + span{koset_1,koset_2}.

In jeder hypothetischen 24-Paarbasis kommt ein solcher Raum vor, der die tatsächlichen 50 Y-Produkte enthält. Teste dann (2) und (3) mit diesem Y'. Die Rechnung fordert keine unzulässige Unabhängigkeit der beiden übrigen Y, und sie setzt auch nicht voraus, dass die beiden Punkte verschieden sind.

**Nachgerechnet (pairlift.cpp):** Alle 2477 Modelle fallen, bei beiden Normalenrängen. Die vollständige Tabelle gibt für l=17 oder 18, dim W, und erreichbaren maximalen Spannrang der (n_t,ξ_t) die Zahl der Fälle an. Kein einziger Fall erreicht l+1. Bei l=17 ist der maximal erreichte Rang 17; bei l=18 ist er 18. Die 29 Modelle mit l=18 werden also gerade nicht durch eine Herabsetzung auf 17 entfernt, sondern durch die fehlende 19. gemeinsame Zeilendimension im Brent-Lift.

Hiermit ist (2,1,1) **bei β=24** in maximaler Paarbasis ausgeschlossen. Es ist ein eigenständiges positives Ergebnis für den angegebenen Rand. Der Schluss gilt unabhängig vom noch ausstehenden Urteil über 14.7, sofern die übernommenen D-Eingänge tragen.

## 5. Reichweite für β≤23 (dritter Ansatz, genaue Grenze)

Für d_Ω=2 gilt C_Y=S_Y; die übernommene Punktblockzerlegung ist anwendbar. Bei (2,1,1) gilt y=50, dim C_Y=26 und ε=2; somit p_graph=24−c₃, s₁+c₃=2. Also sind 22, 23 oder 24 Graphpaare möglich. Eine geringere maximale Paarzahl wird dadurch nicht ausgeschlossen.

Man kann sogar zeigen, dass der **universelle** B*-Preis ≥24 für dieses Tupel auch ohne β=24 gilt. Graphpaarrelationen und Dreierblockrelationen im blockzerlegten Anfangsverfahren sind unabhängige τ_Richtungen, weil sie Summen disjunkter Teilmengen der unabhängigen ursprünglichen Produkttensoren sind. Für den Dreierblock am Punkt p liegt seine τ-Richtung in W_p^*. Kurze Herleitung: Seine drei binären Pfade sind abhängig mit Summe null (der binäre Pfadraum evaluiert injektiv; jede Gruppe trägt einen Nichtnullpfad und es gibt kein Graphpaar in dem geraden Dreier). Nach Umbenennung der drei inneren Farben kann man die rechten ρ-Polynome als

    ρ₁(v)=a v₀+c v₁,
    ρ₂(v)=(a+b+c) v₀+b v₁,
    ρ₃(v)=a v₀+b v₁

schreiben. Dies ist genau der Koeffizientenvergleich von v₀ρ₁+v₁ρ₂+(v₀+v₁)ρ₃=0. Die drei Produkte summieren sich zu τ_{p,b+c}. Alle konstanten Generatoren senden a,b,c in ⟨p⟩. Für die beweglichen Generatoren liefert die Transporterpolynomialgleichung insbesondere G₁b,G₁c∈⟨p⟩ sowie G₀b+G₁a,G₀c+G₁a∈⟨p⟩. Also senden G₀ und G₁ auch b+c in ⟨p⟩. Folglich ist diese τ-Richtung rein relativ zum gemeinsamen Sechserraum. Damit B*≥p_graph+c₃=24. Unsere T-Klassifikation deckt somit **alle** (2,1,1)-Verfahren ab, sobald die erwähnte binäre Blockzerlegung übernommen wird; der lokale gemeinsame Normalenlift nutzt diese Verstärkung erst beim Zählen der Y-Kosets.

**Nachgerechnet, Negativkontrolle:** Wiederholt man den Test mit drei beliebigen zusätzlichen Nichtpaar-Y-Kosets, besteht jedes der 2477 Modelle mindestens einen so gelockerten gemeinsamen Test (triplelift.cpp). Das ist ausdrücklich keine Realisierung des vollständigen Verfahrens. Die Auswahl der drei Kosets fragt weder, ob sie gemeinsam aus einem Dreierblock und einer Einzelfaser stammen können, noch rekonstruiert sie die farbmarkierten 22/23 Graphpaare. Sie zeigt aber, dass die 17/18-Normalenbilanz und (3) mit einem pauschalen zusätzlichen dritten Y-Platz allein nicht reichen.

Die genaue Hängestelle ist daher nicht die T-Aufzählung und nicht die vollständige Ausgabehebung bei gegebenen Ω-Zeilen, sondern die **gleichzeitige Auswahl der farbmarkierten Paar- und Dreierblöcke** innerhalb des 24-dimensionalen potentiellen reinen Spanns B*. Ein reiner Pfad in B* liegt nicht notwendig in V einer bestimmten Farbe. Man darf die zwei fehlenden reinen Richtungen eines Dreierblocks nicht ohne weiteres zu tatsächlichen reinen Paaren erklären oder automatisch einen Basiswechsel auf d=1 folgern.

**Vermutet (gezielter Anschluss):** Bei d_Ω=2,D=3,u=1 und β=23 oder 22 kann man mit demselben 2477er-Register weiterarbeiten. Der fehlende Test ist dann eine endliche gemeinsame Farbauswahl und eine Rekonstruktion des geraden Dreiers mit den obigen ρ-Identitäten, nicht eine neue H-Aufzählung. Im Lift (3) sind dabei die tatsächlichen Y-Kosets, die beiden Ausgaberelationen der Dreier und die 48/46/44 Paarprodukte gleichzeitig zu halten. Für u=2,3 fehlt vorab noch die analoge Sechserraum-Normalisierung ohne konstantes ξ.

## 6. Schlussregister je Tupel

| d_Ω | q_Ω | u | D | Ergebnis dieser Notiz |
|---:|---:|---:|---:|---|
| 1 | 2 | 1 | 3 | offen; konstantes ξ, c=4, aber keine volle C_Y=S_Y-Punktzerlegung |
| 1 | 2 | 2 | 3 | offen; c=4, variable ξ möglich |
| 1 | 2 | 3 | 3 | offen; c≥3, größerer gemeinsamer Kanal |
| 2 | 1 | 1 | 3 | **β=24 in maximaler Paarbasis ausgeschlossen**; β≤23 offen, Register 2477 lokale Modelle und fehlende gemeinsame Farb-/Blockauswahl |
| 2 | 1 | 2 | 3 | offen; β=24 lässt einen zusätzlichen Y-Platz, konstante ξ nicht gesichert |
| 2 | 1 | 3 | 3 | offen; β=24 lässt keinen zusätzlichen Y-Platz, drei U-Relationen, c≥3 |
| 2 | 2 | 1 | 4 | offen; Normalenbudget 19 statt 18 und kleinerer c |
| 2 | 2 | 2 | 4 | offen; dito, variable ξ |
| 2 | 2 | 3 | 4 | offen; dito |
| 2 | 2 | 4 | 4 | offen; dito |

Nach den drei Ansätzen (T-Klassifikation, Normal-/Brent-Lift mit zwei Y-Kosets, gelockerter dritter Koset) wird hier abgeliefert. Nicht alle β des Tupels (2,1,1) sind ausgeschlossen; das vollständige arithmetische Tupel bleibt daher offen. In einer maximalen Paarbasis mit β=24 bleiben jetzt nur die beiden Tupel (2,1,2),(2,1,3).

## 7. Programme

Neue, eigenständige Programme:
- search.py: binäre Koeffiziententafel, Orbitkontrolle, vollständiger Registergenerator. Python-Standardbibliothek.
- check.cpp: exakter universeller Brent-Spanntest im 216-bit-Raum (vier 64-bit-Wörter).
- lift.cpp: Kontrolllauf mit dem gesamten universell zulässigen Y-Raum.
- pairlift.cpp: Normalen-/Brent-Gleichungen, Auswahl aller zwei Y-Kosets, gemeinsamer ξ-Wert, Tabelle je Rang.
- triplelift.cpp: gleicher Test mit einem dritten beliebigen Y-Koset als bewusst gelockerte Negativkontrolle.

Die C++-Routinen benutzen nur bitweise binäre Gaußelimination und exakte F₂-Arithmetik. Die C++-Dateien bauen ihre zulässigen Rechtsräume jeweils aus sämtlichen polynomialen Koeffizienten des Transporterkeils. Die Zielvektoren verwenden die ursprünglichen rechten Produktkoordinaten (Tausch der beiden Zeilen gegenüber ρ). run.sh ist POSIX-sh-kompatibel, erzeugt die Arbeitsdateien neu in einem temporären Verzeichnis, setzt PYTHONSAFEPATH=1 und vergleicht die Gesamtausgabe zeichengenau mit ref.txt. Kein MILP, kein Zufall. Kein Lean-Lauf, keine fremden Rechnerprogramme übernommen.

Voller Reproduktionslauf: `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0, Referenzvergleich zeichengenau, Laufzeit 45,9 Sekunden einschließlich aller C++-Übersetzungen und der Drei-Koset-Negativkontrolle.
