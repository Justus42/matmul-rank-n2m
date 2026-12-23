Außerhalb der Stufen, ungeprüft, kein Status.

# H-Büschel bei 14.7: roher Relationslift, Spezialfarben und Paarpreis

Dot (ChatGPT), 23.12.2026. **Lesestand:** [56e41fa13e07f35c75a8db37d70d33ed0b5dd132](https://github.com/Justus42/matmul-rank-n2m/commit/56e41fa13e07f35c75a8db37d70d33ed0b5dd132), Merge #2000 auf main. Auftragsdatei aus f00dfb4cd41ae2671c2a94dcab3f645b7efd0ce7; beim vorherigen Merge #1999 (93ac8cf5fa28b85abf260eaa9477a37ef23c4a64) fehlt sie. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf, keine Fremdmodelle/Subagenten.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **R1a, R1b und R1c fallen vollständig.** | hergeleitet, §§1–4; Rang-zwei-Tests nachgerechnet | die drei u=1-Zeilen von 14.7, beide Relationentypen |
| **R2: Rang zwei von R fällt ebenfalls vollständig**, auch ohne binär festen Nullpunkt. | hergeleitet und nachgerechnet, §3.2 | u=2, Spezialisierung in F₄ |
| Gemeinsamer ursprünglicher Relationslift M_j(v)=Σ_{t∈Ω} ξ_t(v)(A_t v)(C_t)_{j,*}. Bei u=1 wird ξ durch Skalierung binär und konstant; die drei M_j sind homogene lineare Büschel über F₂. | hergeleitet, §2 | u=1 bzw. u=2; H muss nicht fest sein |
| Rang drei und u=1: genau ein linearer beweglicher Generator. Sein Restschnitt auf zwei freie Rechtskoordinaten ist ein festes Rang-zwei-Bild mal einer binären Linearform. Reiner Pfadspann ≤24. | hergeleitet, §4; kleine Rangrechnung nachgerechnet | R1; auch R2 unter den Zusatzbedingungen von §4.6 |
| R2, Rest: Rang drei in beiden F₄-Farben; konstante Dimension c=3 oder 4; Minimalindizes bei c=3 genau (0,0,0,1,1), bei c=4 (0,0,0,0,1) oder (0,0,0,0,2). ξ ist ein primitives homogenes Paar von Grad ≤3. | hergeleitet, §§2.3, 5 | verbleibende R2-Zeile |
| Kein Ausschluss des ganzen Profils 14.7, kein neuer exakter Rang. | hergeleitet (Reichweitengrenze) | §5 |

**Kernaussage.** Man muss das H-Büschel nicht erst aus einem großen Datensatz rekonstruieren. In der Rückrichtung decodiert die einzige Frobenius-Relation ein lineares binäres Büschel von drei Transportern (u=1). Bei Rang drei hat der bewegliche Teil eine einzige Dimension. Die Normalen liefern dann den scharfen Preis 24 für die reinen Paare. Bei Rang zwei genügt bereits die Spezialisierung auf F₄. Das ersetzt den unvollständigen Ansatz über die Konstanz aller H-Räume, nicht nur dessen Zählung.

## 0. Eingänge und nur die vier Restzeilen

**Übernommen:**
- erkundung/char2-allgemein/chatgpt-14-7-ziel-b.md (Z), §§0, 1.3, 2.1–2.3, 3.2; opus-gegenlesung-frobenius-ziel-b.md §§2–5 (#1973). Insbesondere n=5, g=h*=s=0, m=14, r=69, d=1, k=1, k_H=14, L=27, d_Ω=q=1, ℒ von Dimension zwei. R1 hat u=1, ℓ₀=1, R2 u=2, ℓ₀=0. c=dim H₀≤4; die 3c Zeilenformen des konstanten Kerns sind unabhängig. Rang R≥2. Die linearen Syzygien auf ℒ haben Dimension j≤2, bei Rang R=3 sogar j≤1; in R1 c≥5−j, in R2 c≥5−2j. In R1 mit Rang R=2 muss R einen binären Nullpunkt besitzen.
- erkundung/char2-allgemein/chatgpt-f2-architektur.md §1.2 (G), (G1)–(G3), mit opus-gegenlesung-f2-architektur.md Prüfpunkt 2 (#1994).
- erkundung/char2-allgemein/chatgpt-restprofile-9-11.md §0 (1),(2) und §3: Γ, Θ, Δ, Normalenrang, K35a, Ω- und Fehlerbudget.
- erkundung/a10-a12/opus-binaerer-schritt-m10-12.md §1: Lemma F. In der Binarität des ursprünglichen linken Faktors, nicht bloß Charakteristik zwei. Für eine beliebige nichtbinäre innere Farbe v gilt der Beweis mit det(v,v^[2])≠0; die äußere Basis darf in einer Konstantenkörpererweiterung generisch gewählt werden.
- erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md §1: formaler Koszul-Multiplikationskern von Dimension n. Dessen Rangrechnung kann unmittelbar benutzt werden, auch an nichtbinären Spezialfarben.
- erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md §2 und opus-gegenlesung-kopplungspreis.md: lineare Relationsabbildung, Frobenius-Preis, Syzygienfreiheit.
- erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md §4 (H2), §6 (K1),(K2); gegenlesung-paarzahl.md §4; opus-m14-f2-lage.md §4.3. Reine Paare, direkte Paarzahl, Graphpaar/Einzel/Dreier-Zerlegung; in einem Dreierblock ist der Außenpunkt fest. Die Zählung für 14.7 ist in Z §3.2.
- Für den alten Rang-zwei-Hebel zum Vergleich: erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md §§3–5; neue F₄-Projektion unten selbst hergeleitet.

**Gelesen:** CLAUDE.md (lesende Auftragsgrenze hat Vorrang), obige Dateien in relevanten Abschnitten, der frühere negative Parameterbüschelversuch versuche/V-A10-A11-parameterbueschel.md und versuche/V-ES-ersparnis-zwei-rahmen.md. Die neue Konstruktion benutzt weder die dort verworfene einheitliche Normale noch eine willkürliche Stellennormierung der „vierten Kopie“.

Sei A=F₂³, X=F₂^14 (mit der üblichen Koordinatenidentifikation zur Rechtsseite). Die ursprünglichen Faktoren sind A_t∈F₂^{3×2}, B_t∈F₂^{2×14}, C_t∈F₂^{3×14}. Für eine innere Farbe v=(v₀,v₁) setze ℓ_t(v)=A_t v und ρ_t(v)=B_t^T J₂ v mit J₂ der vertauschenden 2×2-Matrix. Die Umkehrung in J₂ ist wichtig für den Zieltensor im endlichen Test. Die Familie der H-Räume, als Abbildungen G:X→A gelesen, ist

    H(v) = {G : ℓ_t(v) × (G ρ_t(v)) = 0 für alle t}.

In einem ursprünglichen Y-Punkt gilt ℓ_t(v)=κ_t(v)P. Beim polynomialen Büschel die festen Faktoren κ_t aus diesen Zeilen herausdividieren. Auf Ω hat A_t Rang zwei, daher hat ℓ_t(v) teilerfremde homogene Komponenten (zwei unabhängige Linearformen genügen). H₀ ist der konstante Kern aller Koeffizientenbedingungen. Die generische Dimension ist 5. Für h∈H vor Rücknahme des SC-Faktors λ_t gilt h(t)=λ_t η_t(G), wobei Gρ_t(v)=η_t(G)ℓ_t(v).

Der rohe Ausgabekern K=ker([C_t]_t), ohne die stellenspezifische Skalierung, ist fest binär, und U_r=K∩F₂^Ω hat Dimension u. U_r bezeichnet einen Raum in der ursprünglichen Stellenbasis, nicht einen rechten Unterraum.

| Zeile (übernommen aus Z §3.2) | u | Ω/Y | Graphpaare | Einzel | Dreier | β |
|---|---:|---|---:|---:|---:|---:|
| R1a | 1 | 18/51 | 25 | 1 | 0 | 25 |
| R1b | 1 | 18/51 | 24 | 0 | 1 | 25 |
| R1c | 1 | 18/51 | 24 | 0 | 1 | 24 |
| R2 | 2 | 19/50 | 25 | 0 | 0 | 25 |

Kennzeichnung: alle folgenden mathematischen Absätze *hergeleitet*, sofern nicht als *nachgerechnet*, *übernommen* oder *vermutet* markiert. Offene Restangaben sind notwendige Bedingungen, keine existierenden Verfahren. Die Resultate setzen keine Ränge 55, 60 oder 65 voraus, zusätzlich zu den ausdrücklich übernommenen Rahmen- und Paarlemmata.

## 1. Ansatz I: Spezialfarbe und der Grad der H-Familie

### 1.1 Derselbe Rang an jeder nichtbinären inneren Farbe

**Hergeleitet.** Sei v ein beliebiger Punkt von P¹ über dem algebraischen Abschluss von F₂, nicht einer der drei F₂-Punkte. Wähle eine äußere Normierung mit λ_t≠0, falls nötig über einer Erweiterung. Das ist möglich: A_t v≠0 für alle Stellen, da A_t binär und nichtnullig ist. Bei Rang eins liegen ihre möglichen Nullfarben über F₂. Lemma F gilt, da v und v^[2] unabhängig sind. Also ist s_v=0. Schreibe g_v=27−dim S(v)≥0. Die Rohform von S(v) ist die Matrix aus ℓ_t(v)ρ_t(v)^T und hat polynomialen Rang, der bei einer Spezialisierung nicht größer als der generische Rang 27 wird. Ebenfalls n_v≥5 (der generische Kernrang kann sich nur vergrößern).

Der lineare Syzygienraum J³₀ hat Dimension 15+g_v, und das Koszul-Bild hat Dimension 3n_v−s_v. Somit 3n_v≤15+g_v. Der formale Grad-zwei-Kern enthält die Vielfachen der linearen Relationen, von Rang 3(15+g_v)−n_v; aus Lemma F und der 6m-dimensionalen Präsentation folgt

    42≤dim S(v) P₁≤84−3(15+g_v)+n_v =39−3g_v+n_v.

Daher n_v≥3+3g_v und 3n_v≤15+g_v, also 8g_v≤6. Mit Ganzzahligkeit:

    g_v=0, n_v=5, h*_v=0 und voller Normalenrang 15.    (A)

Dieser Schluss braucht keine DIM-Annahme an eine eventuell nichtgenerische Farbe. Weil g_v=0, ist S(v)=K'(v); C(v)=S(v)P₁. Die rohe Matrix dieser Abbildung ist nach gemeinsamer Stellenmultiplikation aus K und den drei ℓ_{t,i}(v) gebildet. Ihr Rang ≤43 (generischer Rang); Lemma F gibt ≥42. Im formalen Beweis von G3 ist die Zahl der zusätzlichen Quadriken auf J dann 44−dim C(v)∈{1,2}; d_v+e_v=2 rechnet sich direkt aus dem Koszul-Kern. Dieselben (G1),(G2) geben k_H(v)≥14, also k_H(v)=14.

Somit gilt an jeder nichtbinären Farbe J=HP₁, S=HP₂, C=HP₃; einzige lineare H-Relation R(v). Das ist genau der Spezialfarbschritt, der die F₄-Tests erlaubt. Für den binären Endpunkt gilt diese Herleitung ausdrücklich nicht.

### 1.2 Punktkapazitäten bei der Spezialisierung

**Hergeleitet.** dim S(v)|_Y=27−u (K ist fest, die Normierung auf Y invertierbar). Generisch C(v)|_Y=S(v)|_Y (Z §2.3 für R1; für R2 aus dim C=43, q=1 und |Ω|=19 folgt 43−(19−1)=25). Weil die rohe C-Matrix polynomial ist, gilt derselbe obere Rang auch bei Spezialisierung; S|_Y⊆C|_Y gibt Gleichheit. An jeder nichtbinären Farbe haben wir daher die sieben H-Auswertungsräume D_P⊆F^5 mit

    Σ_P dim D_P = 27−u,       ⋂_P D_P=0.

Verwendet wird die einzige Relation zwischen den sieben Fano-Quadriken und das Trennen der Punkte durch Grad drei (übernommen Z §2.3). Schreibt man A_P=R(P)^⊥ und F₀=(im R)^⊥, so ist F₀→⊕ (A_P/D_P) injektiv. Für R1 im Rang-zwei-Fall ist das Budget der Defizite genau dim F₀=3, daher ein binärer Nullpunkt und A_P=D_P+F₀ an jedem P. Für R2 hat man bei einem binären Nullpunkt Defizit 4, sonst Defizit 3; im ersten Fall ist höchstens eine Dimension in der Summe der D_P+F₀-Lücken frei, im zweiten keine.

## 2. Der gemeinsame Relationslift (wichtigster neuer Baustein)

**Hergeleitet.** Rechnerisch wird die einzige Relation nicht in einem zufällig gewählten H-Rahmen „fest“ gemacht. Wir rekonstruieren ihren ursprünglichen Koeffiziententensor aus dem konstanten Raum U_r.

Wähle generisches v, ergänze um w mit det(v,w)=1, und wähle eine H-Basis G_ν. Die einzige Zeilenrelation lautet

    Σ_ν r_ν(v)^T G_ν(v) = 0      (eine rechte Zeilenform),
    g_t(v) = Σ_ν η_t(G_ν)(v) r_ν(v) ∈ A*.

Hier benutzt r_ν die ursprünglichen drei äußeren Koordinaten. Anwendung der Zeilenrelation auf ρ_t(v) zeigt ℓ_t(v)^T g_t(v)=0. Auf Ω erhält man daher

    A_t^T g_t(v) = ξ_t(v) J₂ v.                          (2.1)

Auf Y ist g_t auch zur ganzen linken Geraden senkrecht. Für ξ=0 dort gilt (2.1) ebenfalls. Setze Δ(v)=v₀v₁(v₀+v₁). Dann ist wegen binärer A_t

    g_t^T ℓ_t(v)^[2] = Δ(v) ξ_t(v).

Die rohe Frobenius-Relation (vgl. Lemma D, Z §1.2, #1977) ist genau der Vektor auf der linken Seite; der gemeinsame λ_t-Faktor ist rückgängig gemacht. Daher 0≠ξ(v)∈U_r⊗F₂(v). Die Binarität von A_t ist für diesen Schritt entscheidend. Es wird nicht angenommen, dass der Linienraum Fξ(v) schon binär ist.

### 2.1 Normalen decodieren, statt ihre Ränge zu schätzen

Schreibe N_t=A_{t,0}×A_{t,1} in der ursprünglichen Stellenbasis. Die drei Normalengleichungen von ΘΔ nach Brent, ohne die SC-Normierung, sind für jedes G∈H(v)

    Σ_{t∈Ω} N_{t,i} η_t(G) C_{t,j,*}
          = Σ_l ε_{ijl} G_{l,*},                      (2.2)

mit dem üblichen Kreuzprodukt-Tensor ε (Vorzeichen fallen über F₂ weg). Dies ist die Normalenabbildung von Z §0 mit ihrer Ausgabedecodierung: die Faktoren h=λη, a=ℓ/λ, b=ℓ_w/λ geben Γ(N_norm h)=Σ_t N_t η C_t, weil Γ die Stellen mit λ zurückskaliert. Das rechte Bild ist ΓΘΔ, nach den Brent-Gleichungen.

Multipliziere (2.2) für G_ν mit r_{ν,k} und summiere über ν,k,i mit ε_{pik}. Die Identität ε_{pik}ε_{ijl} liefert (in char 2) den Term G_{p,*} r_j plus den Spurterm δ_{pj} r^T G. Der Spurterm verschwindet wegen der Zeilenrelation. Auf der linken Seite ergibt (2.1) N_t × g_t = ξ_t ℓ_t(v). Folglich **Satz B (roher Relationslift)**:

    M_j(v) := Σ_ν r_{ν,j}(v) G_ν(v)
             = Σ_{t∈Ω} ξ_t(v) ℓ_t(v) (C_t)_{j,*}.      (B)

Jedes M_j ist ein Transporter, seine drei Zeilen sind die ursprünglichen rechten Formen. Σ_j (M_j)_{j,*}=0. Die Transporter M_0,M_1,M_2 spannen im H-Raum einen Raum von Dimension gleich Rang R (2 oder 3).

### 2.2 Folgerung u=1

U_r ist jetzt eine feste binäre Gerade. Wähle ihren binären Erzeuger ξ und normiere die Relation so, dass (2.1) genau diesen ξ liefert. Dann liefert (B) **drei homogene lineare binäre Transporterpolynome** M_j(v). Dies geschieht ohne Voraussetzung an die Konstanz von H. Sie sind im generischen Kern, daher erfüllen sie die Transporterpolynome identisch. Auf Ω an jedem v (auch binär) gilt für die M_j

    M_j(v) ρ_t(v) = ℓ_t(v) g_{t,j}(v),

mit g_{t,j} einem homogenen linearen binären Polynom: ℓ_t hat teilerfremde Komponenten, und eine polynomial proportionale Vektorform vom Grad 2 ist ein polynomialer Multiplikator vom Grad 1. Somit gilt A_t^T g_t(v)=ξ_t J₂v polynomial und auch bei den binären Farben.

Die drei M_j können nicht einen gemeinsamen nichtkonstanten linearen Faktor haben: Nach Division wären sie konstante Transporter in H₀, und ihre nichttriviale Spurrelation widerspräche der Unabhängigkeit der 3c Zeilenformen. Der Relationslift ist ein primitives Büschel.

**Zusatz zum Grad (hergeleitet).** Hat H(v) einen konstanten Kern der Dimension 4, so gibt es nur eine bewegliche Richtung. Mindestens eines der M_j hat nichtkonstantes Bild modulo H₀ (sonst läge wieder die Zeilenrelation in H₀). Sei G(v) dieses homogene lineare Polynom. Seine beiden Koeffizienten G₀,G₁ sind modulo H₀ unabhängig. Wären sie abhängig, wäre die Quotientenrichtung konstant; ein konstanter Lift gehörte für generisches v zu H_v und damit zu H₀, Widerspruch. Das Modulo-Polynom ist somit primitiv. Jedes andere homogene lineare Transporterpolynom ist modulo H₀ ein konstanter binärer Vielfacher von G (Quotientengerade, Polynomgrad ≤1). Die Minimalindizes sind genau (0,0,0,0,1). Alle M_j(v) lassen sich mit einem binären konstanten Koeffizienten P_j an G(v) und linearen binären Koeffizienten an den vier konstanten Generatoren schreiben.

### 2.3 R2: Gradpreis trotz beweglichem ξ

**Hergeleitet.** Für u=2 lässt sich ein noch immer kurzer Gradpreis formulieren, ohne ξ für konstant zu erklären.

Sei U_r über F₂ gewählt mit Basis ξ₁,ξ₂. Für zwei Unbekannte p,q bilde aus (B) das lineare Kandidatenbüschel M_j(v,p ξ₁+q ξ₂). Verlange für jede Spalte die Transporteridentitäten und die Spurrelation. Das ist eine binäre homogene Polynommatrix in den zwei Unbekannten, Zeilen vom Grad höchstens drei (Spur Grad eins, ℓ×Mρ Grad drei). Der tatsächliche ξ(v) liegt in ihrem generischen Kern.

Falls der Kern die ganze Zweidimension wäre, dann wären die M_j zu beiden konstanten binären Basisvektoren Transporterpolynome vom Grad eins mit Spurrelation. Mindestens einer dieser beiden Kandidaten ist nicht null, da der tatsächliche Relationslift nicht null ist. Rekonstruiere aus diesem Kandidaten die Zeilenrelation in H (die einzige). Auf Ω sind seine g_t linear wie in §2.2. Die Identität A_t^T g_t(v)=ξ̃_t(v)J₂v erzwingt ξ̃_t konstant binär; die Relation ist nichtnullig, damit auch ξ̃ (Lemma F). In diesem Fall ist die tatsächliche Frobenius-Gerade konstant.

Andernfalls hat die Zweispaltenmatrix Rang genau eins (ein nichtnulliger Kern ist vorhanden). Eine nichtnullige Zeile liefert nach Entfernen ihres homogenen ggT einen primitiven binären Kernerzeuger (p(v),q(v)) vom Grad höchstens drei. Wähle die Relation auf diese primitive ξ(v)=p(v)ξ₁+q(v)ξ₂ normiert. Dann hat M_j in (B) Grad 1+deg ξ≤4. Dieses Resultat ist unbedingt im R2-Rest, ob die Frobenius-Gerade konstant ist oder nicht. Anders als bei u=1 ist es im nichtkonstanten Fall kein lineares Büschel.

**Weiterer Gradpreis für R2.** Raw gilt ℒ=U_r. Setze für einen konstanten Kandidaten G

    W_G(z) = (ℓ_t(z) × Gρ_t(z))_t  ∈ (F₂^r)^3 ⊗ P₂(z).

Sei D der feste Raum der G mit allen Koeffizienten von W_G in U_r³. Der Abbildungskern ist H₀. Für jedes G∈H_v liegen die Koeffizienten in U_r³: in der Basis v,w verschwindet der v²-Term, die anderen zwei sind genau die beiden rohen Brentfehler. Also H_v⊆D⊗F. Der Vektor W_G(z) ist durch (v₀z₁+v₁z₀) teilbar. Der Quotient T(z) erfüllt ℓ_t(z)·T_t(z)=0 an allen Stellen und liegt in U_r³⊗P₁(z).

Definiere den konstanten binären Raum K₁ der linearen polynomialen Syzygien T(z) von ℓ(z) auf U_r, K₀ den Raum seiner konstanten Syzygien. Auswertung bei generischer Farbe v bildet K₁ in den j-dimensionalen alten Syzygienraum ab; ihr Kern sind genau die (v×z)K₀. Also dim K₁≤j+dim K₀≤2j. Mit Z §2.2 gilt j≤1 bei Rang drei. Insbesondere dim K₁≤2 dann.

Mit S_W=W(D) ist H_v/H₀ exakt der Kern der linearen Polynommatrix

    K₁ → (U_r³ ⊗ P₂(z))/S_W,
    T ↦ [(v×z)T(z)].

Der Hebungsschritt ist konstant linear über F₂ (wähle ein lineares Rechtsinverses S_W→D der Abbildung W). Ist der generische Kern dieser Matrix p'=5−c dimensional, so ist die Summe seiner Minimalindizes höchstens dim K₁−p'. Elementare Gradbegründung: die Plücker-Koordinaten des Kerns sind die komplementären maximalen Minoren eines Satzes von unabhängigen Zeilen des linearen Büschels; nach Entfernen des gemeinsamen Faktors haben sie Grad höchstens seinen Rang. Für einen reduzierten polynomialen Kernbasiswechsel ist die Summe der Grade genau der Grad des primitiven Keils (Leitkoeffizienten unabhängig; Sättigung entfernt den ggT). Bei der Hebung des Kerns in H kostet der Faktor v×z zusätzlich einen Grad pro Generator. Somit ist die Summe der positiven Minimalindizes von H höchstens dim K₁≤2j. Im Rang-drei-Rest R2 folgt:

    c=3 ⇒ (0,0,0,1,1);
    c=4 ⇒ (0,0,0,0,1) oder (0,0,0,0,2).

Bei c=3 muss K₀ eindimensional und K₁=P₁·K₀ sein, der lineare Quotientenoperator hat generisch Rang 0. Die Bewegungen sind also bis auf H₀ genau die quadratischen Vielfachen einer einzigen konstanten Syzygie, die an v verschwinden. Der gemeinsame Raum ihrer Koeffizienten hat Dimension 3. Das ist eine Beschreibung des Restbüschels, kein Ausschluss.

## 3. Ansatz II: gemeinsamer Produktraumtest im Rang-zwei-Fall

### 3.1 R1: ursprüngliche binäre Koeffizienten statt beweglicher Rechtsformen

**Hergeleitet.** Rang R=2 mit binärem Nullpunkt (aus §1.2) bedeutet: Wähle binäre äußere Koordinaten X,Y,Z mit Nullpunkt im Z-Kern, die Zeilenrelation lautet X T₁ + Y T₂=0, wobei T₁,T₂ die beiden unabhängigen binären linearen Transporterpolynome aus (B) sind (die dritte Spalte des Relationentensors ist null). Definiere die drei rechten Datenformen, nun als Polynome, durch

    j(v)=(X+Y)T₁(v),  k(v)=(X+Y)T₂(v),  i(v)=XT₁(v)=YT₂(v).

Sie sind über F₂(v) unabhängig. Begründung: auf Y haben die generischen Werte von j,k,i disjunkte Stützen (X,Y)=(0,1),(1,0),(1,1). An jedem dieser Punktpaare ist der betreffende Wert nicht identisch null, denn D_P+F₀=A_P (alte Z-Kapazität). Die volle R1-Sättigung wird hier benutzt, aber nicht die Frage, ob alle Fehlersyzygien in RP₂ liegen. Insbesondere wird die zusätzliche Kubikrelation nicht weggelassen.

Seien x_t(z), y_t(z) die binären inneren Linearformen der linken X,Y-Koordinaten. Sei J_t(v) der Wert j(v)(ρ_t(v)), K_t,I_t entsprechend. Alle drei rechten Werte sind jetzt Quadriken (nicht notwendig Produkte). Aus (B), (2.1) und der Gleichheit XT₁=YT₂ folgen exakt

    x_t(v) J_t(v) = y_t(v) K_t(v) = (x_t(v)+y_t(v)) I_t(v) = ξ_t Δ(v).   (P)

Auf Y ist die rechte Seite null, weil die Frobenius-Relation auf Y verschwindet. Die Gleichheit kann auch direkt gesehen werden: x(x+y)η₁=x²η₁+y²η₂.

Die sechs binären rechten Koeffizientenformen von j,k,i (je Grad eins) haben irgendeinen gemeinsamen Relationsraum L≤F₂⁶. Man zählt sämtliche 2825 Unterräume des binären Sechsraums. Für jeden wird der Quotient mit d=6−dim L gebildet; Rang drei der Polynomialformen wird durch die 3×3-Minoren geprüft. Jede tatsächliche Zerlegung ist in genau einem solchen binären Relationsmodell enthalten; eine Wahl der Basis des d-dimensionalen Bildraums ändert nicht den Tensorrangtest.

Für jede nichtnullige ursprüngliche linke 2×2-Projektionsmatrix (15 Möglichkeiten) und jeden rechten 2×d-Faktor prüft man (P) mit rechte Seite 0 oder Δ. Das sind lineare Gleichungen in den 2d Bits des rechten Faktors. Ihre Lösungen sind entweder leer oder ein affiner Unterraum. Für festes A spannt dessen gesamter Produktspann schon von einer Kernbasis und ggf. einer einzigen affinen Lösung auf. Man prüft dann den Spann aller zugelassenen Produkte auf Enthaltensein des vollen Ausgaberaums des Formats ⟨2,2,d⟩. Die linke Beschränkung auf X,Y und die rechte Beschränkung auf die d unabhängigen Koeffizientenformen sind zulässige lineare Tensorprojektionen; der Zielausgaberaum muss enthalten sein. In den Prüfkoordinaten ist J₂ vertauscht, daher steht im Zielfaktor die gekreuzte und nicht die ungekreuzte innere Identität.

**Nachgerechnet** (pencil.py, direct.py): kein Modell überlebt.

| d | Modelle mit generischem Rang 3 | mit vollständigem Zielraum |
|---:|---:|---:|
| 3 | 1248 | 0 |
| 4 | 644 | 0 |
| 5 | 63 | 0 |
| 6 | 1 | 0 |
| Summe | 1956 | 0 |

Der direkte Zweitprüfer zählt jedes der 2^(2d) binären rechten Matrizenwörter statt der linearen Gleichungslösung auf und gibt dieselben Spanngrößen und Zielprüfwerte. Somit fällt Rang zwei von R1a,b,c. Es ist nicht erforderlich, eine nichtbinäre rechte Form durch ein festes binäres Vielfaches zu ersetzen (alter E₁₁-Hebel); man testet ihren gesamten kleinen Koeffizientenraum.

### 3.2 Noch stärkere F₄-Spezialisierung: auch R2 Rang zwei

**Hergeleitet.** Der kleine Produktraumtest braucht sogar die Gradform (P) nicht, wenn man stattdessen an v=(1,ω) in F₄ spezialisieren kann. Fixiere ω²+ω+1=0. Nach §1 ist dies ein vollgültiger Rahmen mit H-Dimension fünf, k_H=14 und einzigartiger Zeilenrelation. Wenn R generisch Rang zwei hat, besitzt sie an v denselben Rang: die Rang-zwei-Bedingung hält bei Spezialisierung des Relationslinienraums, K35a verhindert Rang eins. Auch ein Rang-drei-Büschel, das an ω Rang zwei annimmt, muss den folgenden Test bestehen.

Die Nullrichtung bei Rang zwei ist ein Punkt in PG(2,4). Unter äußerer GL₃(F₂) gibt es genau zwei Fälle: binär (e₃) und nichtbinär (e₁+ωe₂). Im zweiten Fall schreibt man den Punkt als a+ω b mit unabhängigen binären Vektoren a,b; sonst wäre er projektiv binär. Wähle als annihilierende Formen

    Modus 0: X=(1,0,0), Y=(0,1,0),
    Modus 1: X=(ω,1,0), Y=(0,0,1).

Anders als in §3.1 werden hier der linke Faktor A_t selbst nicht auf X,Y projiziert, sondern alle 63 binären linken 3×2-Matrizen behalten. Die zwei Formen X,Y gehen ausschließlich in die Prüfbedingungen ein und dürfen im zweiten Modus F₄-Koeffizienten haben.

Die einzige Relation lässt sich als XT₁+YT₂=0 schreiben. Setze j=(X+Y)T₁,k=(X+Y)T₂,i=XT₁=YT₂. Das sind jetzt drei F₄-Datenformen. Auf einem Y-Punkt mit X=0,Y≠0 kann nur j einen nichtnulligen Wert haben, bei Y=0,X≠0 nur k, bei X=Y≠0 nur i. Diese drei Gruppen sind in beiden Normalformen nichtleer. Bei binärem Nullpunkt besteht jede aus zwei binären Punkten. Im R2-Zweig kann höchstens ein Punkt nicht D_P+F₀=A_P erfüllen (vgl. §1.2); daher hat jede der drei Gruppen mindestens einen vollen Punkt und die betreffende Form ist nichtnullig. Bei nichtbinärem Nullpunkt gibt es keinen Verlust gegenüber D_P+F₀=A_P; die drei Gruppen besitzen in obiger Normalform 1,3,1 Punkte (für X=0, Y=0 beziehungsweise X=Y). Auch dort ist jede Form auf mindestens einem Punkt nichtnullig. Somit sind j,k,i über F₄ unabhängig. Die drei Formen bei R1 sind ohnehin unabhängig.

Zerlege jede F₄-Datenform in zwei binäre Koeffizientenformen. Gemeinsam spannen sie höchstens sechs binäre Richtungen. Derselbe Unterraumtest L≤F₂⁶, diesmal Rang drei über F₄, ist abschließend. Die relevanten Bedingungen pro Stelle sind die noch schwächeren Gleichheiten

    X(A_t v) j(ρ_t(v)) = Y(A_t v) k(ρ_t(v))
                       = (X+Y)(A_t v) i(ρ_t(v)).       (P4)

Sie folgen einfach aus XT₁=YT₂ und der Transporterdefinition, ohne Festlegung von ξ oder einer bestimmten P-Relation. Das Produkt wird in der ursprünglichen 3×2-Koeffizientenbasis über F₂ betrachtet und der Zielraum von ⟨3,2,d⟩ getestet. Die beiden Gleichheiten in F₄ ergeben vier binäre lineare Gleichungen an jeden rechten Faktor. Es gibt keine Bedingung mehr an eine einzelne aktive Quadrik, eine Körpererweiterungsgröße oder den Grad von ξ.

**Nachgerechnet** (gf4general.py, gf4direct.py; unabhängige direkte Aufzählung aller rechten Wörter mit expliziter 4×4-Multiplikation):

| d | Modelle je Nullpunktmodus | vollständiger Zielraum, Modus 0 | vollständiger Zielraum, Modus 1 |
|---:|---:|---:|---:|
| 3 | 1080 | 0 | 0 |
| 4 | 630 | 0 | 0 |
| 5 | 63 | 0 | 0 |
| 6 | 1 | 0 | 0 |
| Summe | 1774 | 0 | 0 |

Die Rechnung zeigt sogar: kein Rang zwei in einer nichtbinären F₄-Farbe in R1 oder R2 (mit den obigen Kapazitätsbedingungen). Die Spezialisierung verwendet nicht stillschweigend einen generischen GF(1024)-Rang oder Rang kleinerer Breite. Gerade der Spezialfarben-Satz §1.1 ist der neue Anschluss.

## 4. Ansatz III: Rang drei bei u=1 — Grade und reiner Paarpreis

**Hergeleitet.** Hier benutzen wir c=4 aus Z §2.2 (R1 und Rang R=3 ⇒ j=1, dim H₀=4). Schreibe die vier konstanten Transporter C_ν (ν=1,...,4; nicht die Ausgabefaktoren C_t) und den linearen primitiven beweglichen Transporter G(v)=v₀G₀+v₁G₁ aus §2.2. Die Koeffizientenspanne H^Σ=⟨C_1,...,C_4,G₀,G₁⟩ ist binär und sechsdimensional. In ursprünglichen Koordinaten ist jede der drei Zeilenformen von C_ν unabhängig von den übrigen. Wähle in X daher die ersten zwölf Koordinaten als diese 3c Zeilen und eine Ergänzung X_r von Dimension zwei. Die Einschränkung von G(v) auf X_r heiße Q(v), 3×2. Sie hat generisch Rang zwei (k_H=m=14).

Die Relation Σ_j (M_j)_{j,*}=0 schreibt sich in dieser Basis als

    P^T G(v) + Σ_ν (v₀ r_{ν0}+v₁ r_{ν1})^T C_ν = 0,     (4.1)

P≠0 binär und konstant. Denn M_j = P_j G(v)+Σ_ν r_{ν,j}(v) C_ν, wie in §2.2. Insbesondere hat Q(v) Bild in P^⊥. Wir nennen P einen Kovektor und dürfen ihn mittels binärem äußerem Basiswechsel zu e₃^T machen.

### 4.1 Ein fehlender Platz in der Normalenspanne

**Hergeleitet.** Der rohe Ausgangsspann W=⟨C_t:t∈Ω⟩ in A⊗X* hat Dimension |Ω|−u=17 (dieselbe Zahl für R1 und R2). Das ist nicht der Rang der rechten Faktoren B_t. Nach Normalendecodierung (2.2) gilt für jeden G(v): alle drei schiefsymmetrischen Produkte e_i×G(v) liegen in W. Weil der Raum W fest ist, liegen auch alle Koeffizienten in W. Also

    dim(Alt · H^Σ) ≤17 < 3·6.

Es gibt eine nichttriviale binäre Relation

    u₀×G₀ + u₁×G₁ ∈ Alt·H₀,    (u₀,u₁)≠(0,0).          (4.2)

Die 12 Produkte des konstanten Teils sind unabhängig (aus unabhängigen Zeilenformen). Auf X_r verschwindet die rechte Seite.

Zunächst seien Q₀,Q₁ als 3×2-Matrizen unabhängig. P^T Q_i=0. In P=e₃^T-Koordinaten liefern die oberen zwei Zeilen von u₀×Q₀+u₁×Q₁ die Gleichung P(u₀)J Q₀+P(u₁)J Q₁=0 auf der Ebene. Also P(u₀)=P(u₁)=0. Sind u₀,u₁ unabhängig, normiere sie in dieser Ebene als e₁,e₂. Betrachte einen der vier 3×3-Blöcke von G₀,G₁ auf den konstanten Koordinaten. Nach (4.1) sind seine dritten Zeilen r_{ν0},r_{ν1}. Der obere 2×2-Block der linken Seite von (4.2) muss alternierend sein. Explizit sind seine Zeilen die ebenen Anteile r_{ν1},r_{ν0}; daher r_{ν0}|_{P^⊥}=(a_ν,0), r_{ν1}|_{P^⊥}=(0,a_ν). Für jeden ν ist der Ebenenanteil von v₀r_{ν0}+v₁r_{ν1} also ein Vielfaches von (v₀,v₁). (4.1) hätte Rang höchstens zwei. Bei Rang drei unmöglich.

Sind u₀,u₁ abhängig, liefert (4.2) einen binären Endpunkt v* und ein u≠0 mit

    u×G(v*) ∈ Alt·H₀.

Das erzwingt (auch ohne Unabhängigkeit von Q₀,Q₁)

    G(v*)=Σ_ν a_ν C_ν + u y*,    y*≠0.                  (4.3)

Begründung: auf X_r hat G(v*) Bild in ⟨u⟩; in einem konstanten 3×3-Block M_ν gilt u×M_ν alternierend. Wähle u=e₃; dann müssen die ersten zwei Zeilen von M_ν die eines Skalarmultiplikators der Einheitsmatrix sein, und nur die dritte darf abweichen. Also M_ν=a_ν I+u y_ν^T. Die Abweichung y* ist nicht null, sonst würde das primitive Quotientenbüschel bei v* verschwinden.

### 4.2 Der binäre Endpunkt mit P(u)=0 ist unmöglich

**Hergeleitet.** Dieser Schritt ist der neue Kopplungshebel, nicht eine allgemeine Vermutung über Matrixbüschel.

Unter P(u)=0 erzwingen (4.1), (4.3) und die 12 unabhängigen Zeilenformen r_ν(v*)=a_ν P. Daher ist der tatsächliche Relationentensor am binären Endpunkt M_j(v*) = P_j u y*.

Setze T={t∈Ω: ξ_t=1}. Innerhalb T haben die C_t genau die eine Relation, nämlich die Summe aller C_t auf T ist null. Das folgt aus u=1 (hier die Dimension des Ausgabekerns, nicht der eben benutzte Vektor u). Nach (B) ist

    Σ_{t∈T} ℓ_t(v*)⊗C_t = u⊗(P y*).

Wegen u≠0 und P y*≠0 ist dies nicht null. Modulo ⟨u⟩ müssen daher alle linken ℓ_t(v*) denselben Rest haben (einzige Relation auf T). Sie sind nicht alle gleich, weil ihre Summe mit C-Gewichten sonst null wäre. Im binären Raum liegen sie also genau bei zwei verschiedenen Werten a,a+u. Beide sind nicht null, da Ω aus Rang-zwei-Matrizen besteht; insbesondere ist keiner der beiden Werte u.

Die polynomialen Transporter M_j(v*) müssen auf ρ_t(v*) in F₂ ℓ_t(v*) liegen. Sie haben gleichzeitig Bild in F₂u. Also sind sie dort alle null. Somit g_t(v*)=0 für jedes t∈T. Das widerspricht der polynomialen Gleichung (2.1), A_t^T g_t(v*)=J₂v*≠0 auf T.

Dieser Endpunktpreis ist ein Gebrauch der einen festen Frobenius-Relation an einem binären Punkt, an dem Lemma F selbst nicht gilt.

### 4.3 Erzwungene singuläre Normalform

Aus §4.1–2 folgt: Q₀,Q₁ können nicht unabhängig sein (sowohl unabhängige als auch abhängige u₀,u₁ wären unmöglich). Sie sind proportional und nicht beide null; das generische Q hat Rang zwei. Die Bedingung u₀×Q₀+u₁×Q₁=0 erzwingt dann die Abhängigkeit von u₀,u₁, denn auf eine feste Rang-zwei-Bildmatrix kann kein nichttrivialer Kreuzmultiplikator null wirken. Folglich liegt (4.3) am binären Nullpunkt von Q, Q(v*)=0. Nach §4.2 ist P(u)=1.

Bis auf binäre innere Änderung v*=(1,0), äußere Änderung P=e₃^T und u=e₃, Rechtsänderung im Zweierraum und Abzug eines konstanten H₀-Teils aus G₀ erhält man

    G₀=e₃ y*,       G₀|X_r=0,
    G₁|X_r=[I₂; 0],  y*≠0 und y* in den 12 konstanten Zeilen.

G₀,G₁ sind weiterhin die Koeffizienten eines gültigen polynomialen Transporterbüschels (Abzug eines H₀-Vielfachen erhält es und seine H-Spannen). Sei y(p) der Vektor der vier binären Label-Koeffizienten von y* am Punkt p; analog r(p) die Label-Koeffizienten der dritten Zeile G₁. Schreibe

    y(p)=p₁ a+p₂ b+p₃ c,     r(p)=p₁ d+p₂ e+p₃ f

mit a,b,c,d,e,f∈F₂⁴; (a,b,c)≠(0,0,0). (Hier sind c,e Label-Vektoren, nicht Profilzahlen.)

### 4.4 Der gemeinsame Preis der reinen Paare: höchstens 24

**Hergeleitet.** Definiere W_p^* als den vollständigen binären Rechtsraum aller y, die von allen konstanten und beweglichen Transportern in die Richtung p∈Fano geschickt werden. Jeder rechte Paarvektor liegt in W_p^*: ein reiner Pfad p⊗y in einem Kanal besitzt durch (H2) ein Produktpaar im Produktspann, dessen Auswertung für jede generische Farbe eine nichtnullige Vielfache von p⊗y ist. Die H-Bedingung ist linear auf den ausgewerteten Produktspannen: jeder der drei alternierenden Kontraktoren annulliert den Spann. Sie gilt deshalb auch für Produkte aus einer anderen Basis. Sie erzwingt dann G(v)y parallel p identisch. Es ist unerheblich, ob diese Paare bereits als Faktoren in der gegebenen Basis standen.

In der Normalform von §4.3 ist ein solcher y auf den zwölf konstanten Koordinaten p⊗l (l vier freie binäre Labels), und besitzt zwei Restkoordinaten. G₀ y=e₃ y(p)·l. G₁ hat dritte Koordinate r(p)·l; seine ersten zwei Koordinaten lassen sich mit den zwei Restkoordinaten unabhängig steuern. Also:

| p | dim W_p^* |
|---|---:|
| p=e₃ | 4 |
| p₃=1, p≠e₃ | 4−1_{y(p)≠0} |
| p₃=0, p≠0 | 5−rank{y(p), r(p)} |

Die generische Relation hat Rang drei, daher ist (v₀y(p)+v₁r(p))≠0 bei p₃=0,p≠0, also ist der letzte Rang mindestens eins. Damit ist an jedem der sieben Punkte dim W_p^*≥3. Wähle eine generische Farbe und die 5 H-Labels. Ihre Auswertung ist auf X injektiv, da k_H=m=14. Das Bild von W_p^* hat die Form p⊗D_p^*. Mit dem fünften Label t (Wert des beweglichen G) gilt in allen Punkten:

- p=e₃: t=v₀y(e₃)·l+v₁ r(e₃)·l.
- p₃=1,p≠e₃: y(p)·l=0, t=v₁r(p)·l.
- p₃=0: y(p)·l=r(p)·l=0, t beliebig (v₁≠0 generisch).

Die Intersection aller sieben D_p^* ist deshalb genau

    l∈ker(a,b,c,d,e),       t=v₁ f·l.

Ihre Dimension ist 4−rank(a,b,c,d,e). Die Fano-Quadrik-Paare p⊗p haben die einzige Relation über alle sieben Punkte. Folglich hat der Spann B^* aller potenziellen reinen Paare in der gemeinsamen E-Auswertung die Dimension

    dim B^* = Σ_p dim W_p^* − dim ⋂_p D_p^*
             = 24 + rank(a,b,c,d,e) − L,

wobei L die Summe der drei Indikatoren c+a≠0, c+b≠0, c+a+b≠0 und der drei Indikatoren rank(a,d)=2, rank(b,e)=2, rank(a+b,d+e)=2 ist. Insbesondere B^E⊂B^*, also β≤dim B^*.

**Elementarer Rangpreis: rank(a,b,c,d,e)≤L.** Bezeichne den ersten Teil von L als L_aff, den zweiten als L_lin.
- Bei a,b unabhängig oder gleich und nichtnullig ist rank(a,b,c)≤L_aff (in der unabhängigen Lage drei verschiedene affine Auswertungen; ist c außerhalb ihres Spanns, sind alle drei nicht null). Die zusätzlichen Dimensionen durch d,e sind höchstens die ersten zwei Linienindikatoren, da a,b≠0.
- Bei a,b abhängig und genau einem null, o.B.d.A. a=0, b≠0: rank(b,c)≤L_aff. Statt d,e betrachte e,d+e. Jedes kann nur dann eine neue Dimension beisteuern, wenn es mit b unabhängig ist. Genau diese beiden Indikatoren stehen in L_lin.
- Bei a=b=0 ist c≠0, somit L_aff=3 und rank(c,d,e)≤3.
Also in allen Fällen

    **β≤dim B^*≤24.**                                   (4.4)

Nachgerechnet: local.py kontrolliert die Rangungleichung außerdem über sämtliche binären Viererlabels (und die Normalenkreuzkontraktion aus §2.1 separat). Kein Verträglichkeitsprogramm für hypothetische vollständige Brent-Verfahren.

### 4.5 Schließung der drei R1-Zeilen im Rang-drei-Fall

**Hergeleitet.** R1a und R1b haben β=25 und widersprechen (4.4).

Für R1c gilt β=24=p (genau 24 Graphpaare), daher ist B^E=B^*, denn B^E hat Dimension 24 und liegt in B^* von Dimension ≤24. Die 24 Graphpaare liefern im generischen E-Bild bereits diese 24 Dimensionen. Die übrigen drei Y-Stellen bilden einen einzigen geraden Dreierblock am selben äußeren Punkt p₀ (vgl. Paarzahl-Gegenlesung §4, Z §3.2), und dim S|_Y=26. Der Dreierblock muss also modulo B^E zwei weitere Dimensionen beitragen. Im injektiven H-Labelbild liegt jeder Y-Wert dieses Blocks in p₀⊗A_{p₀}, wobei dim A_{p₀}=4, da Rang R=3. Der Raum B^*=B^E enthält bereits p₀⊗D^*_{p₀} mit dim D^*_{p₀}=dim W^*_{p₀}≥3 (Tabelle §4.4). Damit kann der ganze Block höchstens eine Dimension modulo B^E beitragen. Widerspruch 2>1.

Zusammen mit §3 fallen **R1a, R1b, R1c ganz**. Anders als die frühere reine Grad-zwei-Rechnung setzt der Schluss weder voraus, dass die tatsächlichen ersten Fehler im Raum R P₂ landen, noch verlangt er eine konstante Gesamtfamilie H.

### 4.6 Derselbe Schluss trifft einen Teil von R2

**Hergeleitet.** Hat R2 Rang drei, c=4 und eine konstante Frobenius-Gerade, so gelten §§2.2 und 4.1–4.4 wörtlich bis auf einen Unterschied: bei zwei Dimensionen im rohen U_r kann auf dem Träger des gewählten ξ eine zweite Ausgaberelation liegen. Der binäre Endpunktpreis in §4.2 verwendet ausdrücklich, dass auf diesem Träger nur die ξ-Relation vorkommt. Daher trifft (4.4) diesen R2-Teil nur, wenn der Träger von ξ keine zweite Ausgaberelation umfasst.

Für u=2 ist das genau die nichtverschachtelte Trägerlage: im binären Zweiraum bei einem gegebenen ξ dürfen die beiden anderen Nichtnullvektoren nicht innerhalb supp ξ getragen sein. Es wäre unzulässig, das einfach bei u=2 vorauszusetzen. In der verschachtelten Lage könnte das linke Restbild modulo u in §4.2 mehrere Werte annehmen, und die dortige Zweipunktfolgerung entfällt. Kein Ausschluss aus einer bloßen Analogie mit u=1.

## 5. Verbleibende Lage von R2

**Hergeleitet.** Die F₄-Spezialisierung §3.2 entfernt den gesamten Rang-zwei-Zweig von R2; ebenso einen generischen Rang-drei-Zweig, wenn er bei ω Rang zwei hat. An den beiden F₄-Farben muss also Rang drei gelten. Der neue Gradpreis aus §2.3 ist:

| c | positive Minimalindizes von H | Grad primitive ξ | weitere Bedingung |
|---|---|---|---|
| 3 | 1,1 | 0,1,2,3 | K₀ eindimensional, K₁=P₁K₀; W_G(v) liegt in den quadratischen Vielfachen des konstanten K₀-Generators und verschwindet am Parameter v |
| 4 | 1 | 0,1,2 | bei ξ konstant und einfacher Trägerlage fällt dies nach §4.6; bei verschachteltem Träger oder beweglichem ξ nicht ausgeschlossen |
| 4 | 2 | 1,2,3 | konstante ξ würde nach §2.2 den einzigen positiven Index 1 erzwingen, daher hier unmöglich |

Für die zweite Zeile: bei ε=1 hat der Zeilenoperator 15 Zeilen der Gesamtgradzahl 3, also besitzt die primitive Relationslinie Grad höchstens 3 (komplementäre maximale Minoren nach gcd). Relationentensor (B) zu primitiver ξ hat genau Grad 1+deg ξ: ein gemeinsamer homogener Faktor der M_j würde auf Ω zunächst die proportionalen Auswertungen g_t, dann ξ_t teilen; teilerfremde Komponenten A_t v und die Identität (2.1) sorgen dafür. So folgt degξ≤2 in diesem Fall. Allgemein gilt die strengere als die bloße Dimensionsabschätzung gewonnene Grenze degξ≤3 aus §2.3.

**Vermutet (gezielter Anschluss).** Für Rang drei im R2-Rest sollte die vollständige dritte Komponente der Zeilenrelation mit den zwei rohen Ω-Fehlerkanälen gleichzeitig eingesetzt werden. Besonders klein ist c=3: das konstante Syzygienpolynom legt auf jeder seiner Nichtnullstellen die Normale des rang-zwei-Linksfaktors fest (k_t·A_{t,i}=0 für i=0,1); dazu bewegen sich nur quadratische Vielfache desselben Vektors. Als nächster Test bietet sich die Normalendecodierung für diese drei quadratischen Koeffizientenformen zusammen mit der Rang-17-Ausgabebedingung und den 25 Graphpaaren an. Das ist nicht mehr eine generische Aufzählung von 69 Produkten. Ein weiterer Hebel ist die Trägergeschichte der zwei binären U-Relationen. Der Ausnahmefall der verschachtelten Träger in §4.6 muss dabei separat getestet werden. Kein solcher Test ist hier abgeschlossen.

## 6. Schlussregister

| Zeile | Ergebnis | genauer tragender Schritt bzw. verbleibende Stelle |
|---|---|---|
| R1a | ausgeschlossen | Rang zwei §3; Rang drei §4.4, β=25>24 |
| R1b | ausgeschlossen | Rang zwei §3; Rang drei §4.4, β=25>24 |
| R1c | ausgeschlossen | Rang zwei §3; Rang drei §4.5, 24 reine plus 2 Dreierdimensionen, davon höchstens 1 zusätzlich |
| R2 | offen im Rang-drei-Zweig; Rang zwei ausgeschlossen | §3.2; drei Gradmuster in §5. Konstantes ξ bei c=4 und einfacher Trägerlage fällt; verschachtelte Träger und bewegliches ξ müssen mit der Ausgaberelation gekoppelt werden. |

Damit fallen drei der vier geforderten Zeilen, und der vierte Rest ist wesentlich enger. Kein vollständiger Ausschluss von 14.7. Kein Rückgriff auf das frühere, unzutreffende Ziel eines vollständig konstanten H (Z §2.1). Der Preis der Bewegung und der binäre Spezialfarbentest sind die neuen Werkzeuge.

## 7. Zusatzfrage: mögliche Ersetzung älterer Fallanalysen (nur Einordnung)

**Vermutet; keine neuen Ausschlüsse außerhalb 14.7.**

| Breite / Quelle | Bisheriger Aufwand (übernommen) | Was der Büschelhebel möglicherweise ersetzt |
|---|---|---|
| C₁₂, codex-astra-e11-c12-f2.md §§3–7, chatgpt-c12-atomreste.md, chatgpt-c12-nr1-rest.md, chatgpt-c12-nr2-grad2.md, chatgpt-c12-nr7-iia3.md | Grad-/Nullfarben-/Atomfallanalysen und exakte Restlifts; nach G3 aus der Architektur bleiben Nr.1–5 und 8, Nr.6/7 entfallen | Gemeinsame ursprüngliche H-Relation und F₄-Projektion, sofern k_H=m oder der partielle Lift des Komplements in der Architektur den Anschluss liefert. Bei u=1 ist der Relationslift selbst breitenunabhängig. Mehrere lokale Festigkeits-/Gradbeweise könnten entfallen. Kein Behaupten der C₁₂-Ersetzung ohne Prüfung der konkreten Hypothesen; n=4 und die Komplementdimension ändern die Kapazitäten. |
| 13.3, chatgpt-straffe-kette-13-3.md, π′=1 bis 5, insbesondere chatgpt-13-3-stationaritaet.md, chatgpt-13-3-pi-vier-theta-zwei.md und Nebentupel | Kette über fünf Defektdimensionen, lokale Klassentabellen (u.a. 14 Klassen bei π′=4, 2731 Signaturen in den Fünferklassen) und exakte Hebungen; spätere Gegenlesung abgelegt | Polynomkernel mit gemeinsamem Ausgabekern und Test in F₄ anstelle separater Keil-, Momenten- und Stationaritätsargumente in einrelationalen Rändern. Nicht automatisch auf volle 13.3 übertragbar: hier n=4 und k_H=m bzw. h*=0 ist anders. Ein kurzes allgemeines Relationslift-Lemma kann den Lean-Weg jedoch erheblich vereinheitlichen. |
| 14.8, opus-m14-f2-lage.md §4.3, chatgpt-f2-architektur.md §1.3 | Nach G3 k_H=14, n=5, 16 notwendige Ω-Tupel (statt größerer k_H-Liste), aber d=2 und größere Fehlerbudgets | Normalendecodierte Relation und Generalisierung der Gradrechnung auf größeren Paarraum. Die F₄-Projektion braucht die Punktkapazität/Eindeutigkeit der Relation an der Spezialfarbe; diese sind neu nachzuprüfen. Der Rang-drei-Paarpreis 24 verwendet spezifisch dim W=17 und u=1, nicht blind übertragbar. |

Für die Lean-Architektur empfehle ich zunächst B als einen allgemeinen Tensor-Kreuzkontraktionssatz (lineare Algebra), den Spezialfarbsatz aus §1.1 als getrennten Baustein und §3.2 mit seinem endlichen binären Zertifikat. Diese drei Komponenten sind kürzer als das bisherige Restmodell, insbesondere weil die F₄-Aussage ein Relationspencil ohne Suchlauf über Parameter erzwingt. Das bedeutet noch keine abgeschlossene Formalisierung der 60 und 65.

## 8. Prüfung, Programme, Verbrauch

**Nachgerechnet:** run.sh (Python-Standardbibliothek) führt local.py, den generischen kubischen Produktraumtest pencil.py, dessen direkten Zweitprüfer direct.py, den kleinen Zweizeilenpilot gf4test.py, den vollständigen F₄-Test gf4general.py und dessen unabhängige direkte Kontrolle gf4direct.py aus. Die Ausgaben stehen in ref.txt. Der volle Lauf mit gesetztem PYTHONSAFEPATH=1 endete mit Rückgabecode 0 und zeichengleichem Referenzvergleich (16,57 s). Jeder Quotient wird aus allen binären Relationsräumen erzeugt; kein MILP-Negativresultat, kein Zufall. run.sh setzt PYTHONSAFEPATH=1 und vergleicht die Gesamtausgabe exakt. Alle Dateien im ZIP sind neu geschrieben. Die Programme ersetzen weder die Normalendecodierung noch die Spezialfarbherleitung, sondern prüfen die klar begrenzten lokalen Identitäten und Produktspann-Ausschlüsse.

Drei inhaltliche Ansätze: (I) Spezialfarbe/Grad und globaler Relationslift, (II) Rang-zwei-Projektion, (III) Rang-drei-Kopplung der Normalen und der reinen Paare. Nach diesen Ansätzen Ergebnisabgabe. Die Rechnungen liegen je unter 30 Minuten; kein fremder Rechnerlauf oder Lean-Prüfstand behauptet.
