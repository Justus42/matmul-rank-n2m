Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, θ≥1: R3h nach Abspaltung des Frobeniusvektors

Dot (ChatGPT), 24.12.2026. **Lesestand:** [b8fa516bf250e8933965e0d5c71e153eaccd5e67](https://github.com/Justus42/matmul-rank-n2m/commit/b8fa516bf250e8933965e0d5c71e153eaccd5e67), Merge #2049, erster Hauptliniencommit mit `erkundung/char2-allgemein/auftrag-chatgpt-m15-theta-drei.md` (Blob 57cb546a36e8bfe35a676beb0ba87feb5dc0608a; Abruf am vorherigen Hauptlinienmerge 635abe25983c68b4a4bea62d6eec4800c3c472af ergibt HTTP 404). Nur lesend, keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Neuer **Frobeniusquotient ist torsionsfrei**: M/P Q_R | hergeleitet, §1 | eine H-Linearrelation vom Rang drei, ein Komplementgenerator, direkte Quadratkanäle |
| D=3: höchstens eine erste Syzygie; bei u≤2 kein konstanter Rohsyzygienvektor | hergeleitet, §2 | alle sechs R3h-Zeilen mit D=3 |
| **(3,1,2), (3,2,1) ausgeschlossen** | hergeleitet und nachgerechnet, §§2–5 | 15.10, k_H=14, D=3, reine Fehler |
| **Beide R3e-Zeilen ausgeschlossen** | hergeleitet und nachgerechnet, §6 | 15.9, k_H=14, D=2, (1,1,1),(2,1,1); nutzt den zusätzlichen Kubikquotienten korrekt |
| D=3, u=1,2: Sechserraum; bei B=26 bleibt ausschließlich gemeinsamer Zeilenrang 15, bei u=1 noch fünf, bei u=2 noch 14 Relationenmodelle | hergeleitet/nachgerechnet, §7 | vier gemischte R3h-Zeilen; keine Ausschlussbehauptung für die ganze Zeile |
| D=4, u=4: j(ℒ)≤2, gemeinsame Koeffizientenhülle höchstens sieben; bei einem Normalenkanal entfällt c=4, bei c=3 bleiben 24 Modelle mit 60 Merkmalsräumen | hergeleitet/nachgerechnet, §8 | reine D=4-Zeile, noch offen |
| D=4, u≤3 | hergeleitete notwendige Schranken, §9 | drei gemischte Zeilen offen |
| **Vier weitere Zeilen fallen insgesamt** | hergeleitet/nachgerechnet, §§2–6 | 2 R3h + 2 R3e der 51er-Tabelle; relativ zu IH₁₅ und den übernommenen Eingängen |

**Zählkorrektur:** Der Auftrag nennt zwölf R3h-Zeilen. Die vollständige 51er-Tabelle des ersten θ-Berichts enthält für k_H=14,d=2 genau **zehn** Zeilen mit D≥3 (sechs mit D=3, vier mit D=4). Dazu kommen die zwei optionalen R3e-Zeilen aus 15.9. Alle zwölf Zeilen sind unten verzeichnet. Nach den vier neuen Ausschlüssen bleiben in der gesamten 51er-Tabelle 37 Zeilen (vorher vier D=1 und sechs R3l ausgeschlossen). Das ist kein Ausschluss des ganzen Profils und kein neuer exakter Rang.

## 0. Eingänge und Beleggrenze (übernommen)

Alle Pfade relativ zu `erkundung/`. Die Berichte zum m=15-Rahmen werden hier als Eingänge benutzt, nicht insgesamt gegengelesen.

- `char2-allgemein/chatgpt-m15-theta.md` §§0–2, 4, 5.1, 6 und `chatgpt-m15-theta/rows.json`: Rahmen, 51er-Register, Rang-drei-Schritt auch an nichtbinären Spezialfarben, B = P_b+T_b und ε. Insbesondere die **Passage über die Punktblockzerlegung** vor dem konstanten Quadrikstift: B=29−d−q reine, unabhängige τ-Richtungen, auch für d_Ω<d. Hier nicht pauschal C_Y=S_Y vorausgesetzt.
- `char2-allgemein/chatgpt-m15-theta-zwei.md` §§1–4: M-Präsentation, Q_R∈U, H nicht konstant, Ausschluss jeder Zweiersyzygie mit Q_R in M; in d=1 genau eine zusätzliche Kubikrelation, j(ℒ)=1. Nicht gegengelesen.
- `moonshots/claude/opus-sechzehner-theta-karte.md` T1–T4, T9; `opus-sechzehner-schlupf.md` §§2–4 und IH₁₅: R₂(j)≥5j für 3≤j<15, R₂(1)=6 und R₂(2)=11. Lemma S aus `a10-a12/fable-beweisarchitektur.md` §3 liefert f₁≤74−3−70=1. R₂(15) wird nicht als Eingang benutzt.
- `char2-allgemein/chatgpt-f2-architektur.md` §1.2 (G3) und `opus-gegenlesung-f2-architektur.md` Prüfpunkt 2; `chatgpt-restprofile-9-11.md` §0, §3: S=K′, U, ℒ, Θ, die beiden Fehleridentitäten, K35a/b.
- `a10-a12/opus-binaerer-schritt-m10-12.md` §1 (Lemma F, drei direkte Quadratkanäle x_i²J); `char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` §§2–3: Frobeniusvektor im Ω-Kern.
- `char2-allgemein/chatgpt-14-8-u-zwei.md` (UZ) §§1–2 (Rohsyzygien, Sechserraum, Paarpreis, Fano-Labelrelation); `chatgpt-bueschel-14-7.md` §2 (roher Relationslift und ξ), `chatgpt-bueschel-r2.md` §4 (konstante Normalen und gemeinsamer Matrixkanal). Gegenlesungen `opus-gegenlesung-bueschel-14-7.md` und `opus-gegenlesung-14-8-teil.md`. **Nicht übernommen** ist die Annahme k_H=m aus dem 14er: beim m=15 ist der gemeinsame Zeilenrang entweder 14 oder 15. Die 14er-Sättigungsregister dürfen nicht allein eine 15er-Zeile ausschließen.
- `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4, 6, `gegenlesung-paarzahl.md` §§3.4,4: die reinen Blockrichtungen und Produktspann. B-040 für die Unabhängigkeit einer hypothetischen 74er-Produktbasis; sie ist wegen der allgemeinen Untergrenze mindestens 74 unabhängig.

Schreibweise wie im Vorbericht: m=15,r=74,n=5,k_H=14,L=27, dim J=15, dim H=5, dim S=29, dim C=45+d, ℒ={f∈S:b₀f_Y∈S_Y}, U=S∩F^Ω⊆ℒ, D=dimℒ=d_Ω+q, u=dim U. |Ω|=16+u+D, dim W_Ω=16+D. P=F[x₀,x₁,x₂] mit **äußeren** Originalkoordinaten, F=F₂(v₁/v₀). Die zwei inneren Koordinaten werden z bzw. v genannt. H hat fünf Labels h_i. j bezeichnet einerseits den Komplementgenerator, andererseits j(B) (mit Klammern) die Dimension der linearen Syzygien auf B⊂S. Alle neuen mathematischen Absätze sind **hergeleitet**, soweit nicht als *übernommen*, *nachgerechnet* oder *vermutet* bezeichnet.

## 1. Ansatz I: Frobeniusvektor nicht nur paarweise abtrennen

### 1.1 Der neue Quotient

Wie im letzten Bericht gilt nach geeigneter H-Basiswahl

    R = x₀h₀+x₁h₁+x₂h₂,     Q_R = x₀²h₀+x₁²h₁+x₂²h₂,
    M = (P^5 ⊕ P j)/⟨R, l j + F₀⟩,   deg j=1,
    0≠l∈P₁, F₀∈H⊗P₂.

M₁=J, M₂=S, dim M₃=47, M₃=C bei d=2. Bei d=1 ist C=M₃/E mit einer weiteren Relationsgerade E. Q_R∈U{0}. M ist nach dem letzten Bericht torsionsfrei.

**Lemma Q (neu).** Unter diesen Voraussetzungen ist auch

    N = M/P Q_R

torsionsfrei. Für diesen Satz braucht Grad drei nicht exakt M₃=C zu sein: die Direktheit der 45 Quadratkanäle im tatsächlichen C genügt.

**Herleitung.** Sei V₀=⟨h₀,h₁,h₂⟩⊂H. Zuerst muss F₀ modulo l eine Nichtnullkomponente in H/V₀ besitzen. Andernfalls ändere j zu j'=j+F₁ mit F₁∈HP₁, sodass l j'=F'₀ mit F'₀∈V₀⊗P₂. Dann ist in C

    l² j' = l F'₀.

Das rechte Kubikpolynom enthält nur die ersten drei H-Labels. Jedes nicht quadrathaltige Monom hat Form x₀x₁x₂ h_i. Die drei Beziehungen R·x_j x_k (j,k die beiden von i verschiedenen Indizes) ersetzen diese Monome durch quadrathaltige Monome. Somit l F'₀∈Σ x_i² J_H, wobei J_H=HP₁. Die linke Seite ist Σ l_i² x_i² j'. Wegen Lemma F folgt l_i² j'∈J_H für jedes i, und bei mindestens einem ist l_i≠0. Das widerspricht j'∉J_H. Diese Herleitung hängt nicht an l∈P₁(F₂).

Die drei Relationsspalten von N sind R, Q_R, l j+F₀. Modulo jeder irreduziblen Form p≠l sind sie unabhängig über Frac(P/(p)): die j-Komponente der dritten Spalte ist nicht null und der ggT der Komponenten von R∧Q_R ist 1. (Die drei Nichtnullkomponenten sind x_i x_j(x_i+x_j).) Modulo l gilt dieselbe Unabhängigkeit: R,Q_R bleiben unabhängig, und die dritte Spalte besitzt die gerade erzwungene Nichtnullkomponente außerhalb V₀. Dieselbe Begründung gilt für alle irreduziblen Polynome, nicht nur homogene. Der Relationsmodul ist deshalb gesättigt: Bei einer im freien Modul liegenden rationalen Kombination der drei Spalten mit gekürztem gemeinsamem Nenner würde ein irreduzibler Nennerfaktor nach Reduktion eine nichttriviale Abhängigkeit der drei Spalten liefern. Damit N torsionsfrei.

Insbesondere entsteht in N keine künstliche Syzygie durch einen Annullator einer Nichtnullform. Dies ist stärker als der vorige Zweier-Ausschluss, aber nicht die falsche Behauptung, dass Q_R mit jeder drei- oder vierdimensionalen Familie syzygienfrei sei.

### 1.2 Linearer Preis

Sei B⊂M₂ ein b-dimensionaler Raum mit Q_R∈B und B̄ sein Bild in N₂. Projektion der linearen Syzygien auf B̄⊗P₁ ist injektiv: ihr Kern ist eine Relation LQ_R=0, und M ist torsionsfrei. Somit gilt

    j(B)≤j_N(B̄)≤ [0,0,1,3]_(b=1,2,3,4).                  (1)

Die letzte Schranke: ein torsionsfreier Modul lässt sich, nach gemeinsamer Nennerbeseitigung, in einen freien Polynomraum einbetten. Bei 1,2,3 unabhängigen homogenen Vektoren haben die drei Linearvielfachen eines jeden Leitterms zusammen mindestens 3,5,6 verschiedene Leitmonome (Vorbericht §1.3, dort nachgerechnet). Alternativ bei zwei Vektoren: eine primitive nichtkonstante Syzygie kann im linearen Grad höchstens einen freien Skalar haben. (1) gilt für B=ℒ,U bei d=2, nicht blind im zusätzlichen d=1-Kubikquotienten.

**Gegenproben (nachgerechnet, module-check.py).** Setze l=x₂,F₀=x₀x₁h₃, also x₂j=x₀x₁h₃. Die formalen Gradstücke haben 15,29,47 Dimensionen, mit 45 direkten Quadratkanälen. Folgende Räume in M₂ existieren:

| B (außer Q_R) | b | j(B) | Charakter |
|---|---:|---:|---|
| x₀x₁h₄, x₀x₂h₄ | 3 | 1 | Zweiersyzygie außerhalb Q_R |
| x₀(x₀+x₁)h₁, x₀(x₀+x₂)h₂ | 3 | 1 | Dreiersyzygie: x₀Q_R+x₁f+x₂g=x₀²R |
| x₀x_i h₄, i=0,1,2 | 4 | 3 | Maximaler Syzygienpreis |

Im mittleren Modell hat keine zweidimensionale Teilfamilie eine Syzygie (alle sieben binären Zweierhüllen geprüft; insbesondere nicht mit Q_R). Die Modelle zeigen die Grenze des vorgeschlagenen Abspaltens: j(ℒ)>0 impliziert für D≥3 **nicht** das Vorhandensein einer syzygischen Zweierfamilie mit Q_R. Das sind formale Module, keine lokalen oder globalen Brent-Verfahren.

## 2. Die Rohseite und der Sechserraum für D=3

Übernommen aus UZ §1.1 und dem ersten θ-Bericht §2.2, mit den dort hergeleiteten Normierungsfaktoren: K=ker[C_t], U_r=K∩F₂^Ω; W_G(z)_t=ℓ_t(z)×Gρ_t(z) mit ℓ=A_t z, ρ=B_tᵀJ₂ z. Für G∈H(v) gilt W_G=(v×z)T_G(z), T_G im festen binären K₁, wo

    K₁={T(z)∈K³⊗P₁(z): ℓ_t(z)·T_t(z)=0, κ_t|T_t auf Y},
    K₀={k∈U_r³ : ℓ_t(z)·k_t=0 identisch}.
    dim K₀≤j(U),    dim K₁≤j(ℒ)+dim K₀.                    (2)

Auf Y ist ℓ_t(z)=κ_t(z)p_t, κ_t binäre Linearform, p_t Fano-Punkt; der Faktor κ_t bleibt bei der Division durch generisches v×z erhalten. Die H-Familie ist nicht konstant (Vorbericht §1.2: sonst verschwindet Q_R). Also K₁≠0. Für die reinen Lagen u=D gilt K₁=P₁(z)K₀. Begründung: T(v)|Y=0 und κ_t nicht gleich null generisch, also T_Y=0; beide binären Koeffizienten sind in K₀.

**D=3, u=1,2.** Nach (1),(2) K₀=0 und dim K₁=1. Sei T dessen binärer Erzeuger. Da W(G(v))=(v×z)T bis auf einen generischen Skalar auftritt, liegen z₀T,z₁T im Bild des konstanten W-Operators. Sie sind unabhängig. Hebe zu G₀,G₁ mit W_G₀=z₁T,W_G₁=z₀T. Dann H(v)=H₀+⟨v₀G₀+v₁G₁⟩, weil die Bedingung W_G(v)=0 die H-Familie definiert; also c=dim H₀=4 und V=⟨H₀,G₀,G₁⟩ hat Dimension 6.

**D=3,u=3.** Rein, j(ℒ)≤1 ⇒ K₀=⟨k⟩, K₁=P₁(z)k. Definiere V=W⁻¹(k P₂(z)), mit p:V→P₂(z), W_G=k p_G. Der Auswertungskern p_G(v)=0 hat Dimension 5 und generischer Auswertungsrang auf dem nichtnulligen binären Polynombild genau 1. Also dim V=6, c=3 oder 4. Für c=4 besitzt p(V) Dimension 2, für c=3 Dimension 3 (ganz P₂). Dies erfasst auch nichtlineare primitive Büschel; kein Schluss, dass ξ konstant wäre.

## 3. Gemeinsames Relationenregister im Sechserraum

Dies ist der zweite Ansatz. Der wichtige Unterschied zum 14er ist die Möglichkeit eines gemeinsamen Zeilenrangs **15** trotz k_H=14.

Setze A=F₂³, X=F₂¹⁵, V die binäre Sechserhülle der Transporter. Der gemeinsame Zeilenoperator E:X→A⊗V* hat Bild X' vom Rang m'∈{14,15}. Sein konstanter binärer Relationsraum T⊂A*⊗V hat Dimension a=18−m'∈{4,3}. Alle ursprünglichen Produkte werden auf X' projiziert; ihre Bilder müssen den vollen projizierten Matrixmultiplikationstensor spannen. Ob es auf der ursprünglichen Seite weitere Einschränkungen gibt, ist für einen negativen Spanntest unerheblich.

Die 3c Zeilenformen des konstanten Kerns sind unabhängig: eine konstante Relation in ihnen wäre die einzige H-Relation und würde durch den binären Konstantenargument-Schritt des Vorberichts Q_R=0 erzwingen. Folglich projiziert T injektiv auf die 6−c beweglichen Labelspalten, Bild Q⊂F₂^{3×(6−c)}.

Für jeden der sieben binären Außenpunkte p definiere L_p=ker T(p)⊂F₂⁶. Die vollen reinen Potentialrichtungen in X' bilden

    B* = Σ_p p⊗p⊗L_p, 
    dim B* = 36 − Σ_p rk T(p) + rk(span_p T(p)).           (3)

Die sieben Fano-Quadriken haben Rang sechs und die einzige Relation ist die Summe aller sieben. Daher (3), ohne Annahme, dass die sieben lokalen Räume unabhängig wären. Die Blockzerlegung des ersten θ-Berichts liefert B unabhängige τ-Richtungen, die sämtlichen Koeffizienten von H genügen. Bei m'=15 gehen keine verloren. Bei m'=14 verliert man durch die Projektion höchstens eine Richtung: die binäre Kernlinie von E erfüllt f₁≤1 nach IH₁₅/Lemma S, und die τ-Richtungen sind Vektoren im Originalproduktspann. Also

    dim B*≥ B, wenn m'=15;   dim B*≥B−1, wenn m'=14.       (4)

Kein Gebrauch einer f₁-Schranke für eine bewegliche, nichtbinäre Kernelgerade. Für m'=14 ist rk T(p)≥2: die generische H-Label-Auswertung auf X' ist injektiv und R(p)≠0 (H-Relationsrang drei) lässt höchstens vier Labeldimensionen. Für m'=15 genügt rk T(p)≥1, weil die tatsächliche Relation R(p)≠0 ist. Diese Unterscheidung ist im Programm zwingend.

### 3.1 Vollständigkeit des endlichen Registers

**Nachgerechnet** und **hergeleitet** wie folgt (alle binären Koordinaten):
- Bei c=4 hat Q zwei bewegliche Spalten. Vollständige RREF-Unterraumaufzählung in F₂⁶, Quotient nach GL₃ außen und GL₂ der beweglichen Labels. Bei m'=15 sind es 1395 Dreierunterräume in elf Bahnen; bei m'=14 651 Viererunterräume in sieben Bahnen.
- Bei c=3 hat Q drei bewegliche Spalten. Vollständige RREF-Aufzählung in F₂⁹ (788035 Dreierunterräume, 3309747 Viererunterräume), Bahnen mittels der zwölf elementaren Zeilen-/Spaltenadditionen, die GL₃×GL₃ über F₂ erzeugen. Das Programm zählt 95 bzw. 239 Bahnen und kontrolliert die Summe aller Bahngrößen. Keine bloßen Zufallsrepräsentanten.
- Die const-Labelspalten von T sind Vektoren in F₂^{3a}. Durch Addition konstanter Generatoren zu beweglichen Generatoren können diese modulo den beweglichen Spalten Q_col gewählt werden. Durch GL_c werden sie als Unterraumbasis mit Nullspalten aufgefüllt. Man zählt also sämtliche Räume der Dimension ≤c in einem festen Restkomplement zu Q_col, nicht bloß volle c-Räume. Wenn die beweglichen Spalten zusammen Rang 1 haben, ist generische Kontraktion auf Q injektiv; es gäbe keine H-Relation. Dieser Fall entfällt.
- Bei c=4, a=4 wird zusätzlich die alte K_p-Abkürzung aus UZ §2 eingesetzt: K_p=ker(T→T(p))⊆ker(Q→Q(p)), dim K_p≤2, Σ dim K_p≥10 für B*≥24. Alle K_p-Wahlen werden erzeugt; die Konstantspalten liegen in ihrem gemeinsamen Annullator. Bei c=3 wird der Restkomplementraum unmittelbar ausgezählt (bis zu Dimension neun bzw. zehn).
- Nach Konstruktion wird (3) erneut direkt gerechnet, mit Schwelle 24 (m'=14) bzw. 25 (m'=15). Für die Zielzeilen sind dies die schwächsten möglichen Schwellen. In c=4 linear wird die F₄-Relationsbedingung schon im Erzeuger verwendet. Im allgemeinen reinen Fall werden die **gesamten 42 geordneten unabhängigen Paare** von P₂ bzw. **168 geordneten Basen** von P₂ zu jedem Vertreter Q,T durchgegangen; der GL-Wechsel der beweglichen Labels darf die Polynomfamilie ändern. Bei v=(1,ω) muss der Kern der Kontraktion der T-Relationen mit der Liste p_G(v) eindimensional über F₄ sein, und dessen Relation hat Rang drei. Das ist der übernommene Spezialfarbfilter für k_H=14, nicht eine Annahme über binäre Endpunkte.

Die Spanntests verwenden sechs linke und 2×18 rechte Bitkoordinaten, also 216 Produktkoordinaten, unabhängig vom ursprünglichen m. Für jeden der 63 nichtnulligen binären A_t wird sein zulässiger Rechtsraum (zwei X'-Vektoren) als linearer Kern erzeugt. Alle Basisvektoren genügen, weil A_t fest ist und Tensorprodukt mit A_t linear. Ziel sind je drei äußere Richtungen für eine Basis des binären X', d.h. 42 bzw. 45 Zielvektoren (Swap der ursprünglichen beiden B-Zeilen gegenüber ρ ausdrücklich berücksichtigt). Liegt auch nur einer außerhalb des gesamten erlaubten Produktspanns, ist das Modell ausgeschlossen. Positiv bedeutet nur, dass dieser notwendige Spanntest nicht ausschließt.

## 4. Reine Sechserräume: gemeinsame quadratische Rohbedingung

Im reinen Fall mit dim K₀=1 hat jedes V-Mitglied W_G=k p_G. Auf Ω ist k_t entweder null oder N_t=A_{t,0}×A_{t,1}; auf Y stets null. Daher gibt es je Stelle ein binäres χ_t mit

    W_{G_g}(z)_t=χ_t N_t p_g(z)  (bewegliche G_g),
    W_{C_i}(z)_t=0              (konstante C_i).

Für Y verlangen wir sämtliche W gleich null. Diese Gleichungen sind **stärker** als der generische Transporterfilter, und linear in den rechten Faktoren, sobald A_t und die gemeinsame Polynomfamilie feststehen. Auf Ω darf χ_t frei 0 oder 1 sein; die gleiche χ_t multipliziert alle p_g. Es werden keine unabhängigen quadratischen Fehler pro Generator zugelassen.

**Nachgerechnet** (Registerdateien im ZIP; vollständige Zahlen im Referenzprotokoll):
| Fall | m'=14 | m'=15 |
|---|---:|---:|
| c=4, allgemeine reine Polynomfamilie (inkl. gemeinsame Wurzel) | 4746 T/Polynom-Modelle, 0 volle Zielspannen | 12852 Modelle, 0 volle Zielspannen |
| c=3, volle quadratische Familie | 28512 Modelle, 0 volle Zielspannen | 79800 Modelle, 24 volle Zielspannen |

Die erste Zeile ist auch mit einem separaten linearen Test für die drei möglichen gemeinsamen Linearfaktoren kontrolliert. Für m'=15 bleiben nur drei Relationenmatrizen (jeweils bis zur gewählten Vertreterkoordinate) mit 12,6,6 Polynommarkierungen. Sie haben B* gleich 27 (12 Modelle) oder 26 (12 Modelle). Die vollständigen Zeilen stehen in `ref/rank15/c3-rest.txt`.

## 5. D=3 rein: der letzte gemeinsame Rohpreis

Für die 24 verbleibenden Modelle darf die Frobeniusrelation nicht unabhängig von k gewählt werden.

An v=(1,ω) (F₄) wähle den einzigen Relationsvektor R_v∈T_F₄∩(A*⊗H(v)) vom Rang drei. Schreibe entlang der V-Labels die drei Zeilenstellungen r_g. Für einen erlaubten Ω-Produkttyp (A_t,ρ_t) definiere η_g über **eine beliebige nichtnullige Koordinate** von ℓ_t(v):

    η_g = (G_gρ_t(v))_i / ℓ_{t,i}(v),   g_t=Σ_g r_g η_g,
    ξ_t=(A_{t,1})ᵀg_t.

Auch wenn G_g nicht einzeln im H(v) liegt, stimmt diese Rechnung: jede der drei Zeilenkombinationen aus R_v ist in H(v), und η ist auf diesen Kombinationen die richtige skalare Auswertung. Der rohe Relationslift aus B §2 bzw. Lemma D liefert ξ∈U_r⊗F₄ und A_tᵀg_t=ξ_t (ω,1). ξ ist nicht null. Die Rechnung überprüft zusätzlich die erste Komponente dieser Gleichung.

Für jeden A_t löst der Prüfer die binären lokalen Gleichungen aus §4. Der erlaubte Raum wird in den Kern von χ und ggf. eine χ=1-Nebenklasse zerlegt. Auf dem χ=0-Kern ist ξ=0 (nachgerechnet für jede Basis; auf Y ohnehin 0). Daher hängt der relevante Wert ξ_t bei festem A_t nur von χ ab. Folglich ist das gesamte Merkmal

    F_t = (χ_t N_t ∈F₂³, zwei F₂-Koeffizienten von ξ_t∈F₄) ∈F₂⁵.

Alle fünf Zeilen der Stellenmatrix liegen in **demselben** U_r: die ersten drei wegen K₀, die letzten beiden wegen der binär definierten Ausgabekernrelation ξ. Also muss der Spann der tatsächlichen F_t Dimension höchstens u haben. Hier ist der neue Gleichzeitigkeitsschritt. Er setzt nicht voraus, dass die drei Normalenkoordinaten unabhängig sind.

**Vollständiger Test (nachgerechnet):** alle 155 Dreierunterräume von F₂⁵ (kleinere werden mit erfasst) werden durch Paare unabhängiger annihilierender Linearformen erzeugt. Für jeden Raum wird der Produktspann aus dem gesamten χ=0-Kern und sämtlichen erlaubten χ=1-Typen mit F_t im Raum gebildet. Keine Wahl einzelner Faktoren und kein Solver. In **allen 24 Modellen** fehlt mindestens eine der 45 Zielrichtungen. Ein zweiter Test zerlegt zunächst nach Normalenrang ≤2 oder 3: 12 Modelle bleiben beim Rangkriterium grob übrig; danach 756 erlaubte Typteilauswahlen je Modell, maximal 38 Zielrichtungen, kein volles Ziel. Die direkte Merkmalsraumrechnung schließt die zwölf anderen Modelle ebenfalls aus.

Zwei Gegenproben: Erhöhung des gemeinsamen Preises auf u=4 liefert bei allen 24 Modellen einen vollen Zielspann (60 Raum-Markierungen). Entfernt man die Dimensionsschranke ganz (u=5), bleiben 24 Modellmarkierungen. Damit ist der Verlust an Kombinationen wirklich auf der **gemeinsamen** Dimension drei zurückzuführen; kein vorab leerer Zieltest.

Somit sind die reinen R3h-Zeilen (3,1,2) und (3,2,1) vollständig ausgeschlossen. Sie haben B=25 bzw.26. Der kleinere B-Wert wird in allen Stufen erfasst. Kein Rückgriff auf das gesamte 14.8-Register als Scheinbeleg und keine Rangannahme m'=15 ohne die m'=14-Rechnung.

## 6. Beide optionalen R3e-Zeilen

Übernommen: `chatgpt-m15-theta-zwei.md` §4: hier d=1,C=M₃/E, j(ℒ)=1, der Syzygienraum injiziert in die neue Relationsgerade E. Die alte formale Zweier-Unverträglichkeit gilt nicht blind im tatsächlichen Quotienten. Die unten benutzte rohe Ungleichung (2) gilt weiterhin.

- (u,d_Ω,q)=(1,1,1): j(U)=0 (kein linearer Annullator von Q_R, direkte Quadratkanäle); daher K₀=0, dim K₁=1, linearer Sechserraum. B=27. Bei m'=14 muss B*≥26 gelten, doch das vollständige lineare Register mit universellem Produkttest hat Maximum 24. Bei m'=15 verlangt B*≥27, der nach den lokalen linearen Bedingungen zulässige volle Produkttest liefert nur B*=25 oder26 (203 bzw. 14 Modelle). Damit ausgeschlossen. Die beiden formalen Gegenmodelle des letzten Berichts bleiben richtig, aber nicht auf den Originalproduktspann anhebbar.
- (2,1,1): rein; (2) und j(ℒ)=1 liefern K₀ genau eindimensional und Sechserraum, c=3 oder4, B=27. §§4–5 schließen jede reine Sechserlage mit B≥25 und u≤3 aus, also erst recht diese. Kein D=2→D=3-Schluss am tatsächlichen Kubikquotienten.

Damit fallen beide optionalen Zeilen. Dieser Anschluss ist ein wesentlicher Nutzen des gemeinsamen Bildraumtests über die beiden Berichte hinweg.

## 7. Vier gemischte D=3-Zeilen: der genaue Rest

Der lineare Sechserraum aus §2 gilt auch mit Y-Fehler, nicht aber W_G=k p_G. Deshalb wäre die Übernahme des reinen Tests eine Lücke.

**Dritter Ansatz, nachgerechnet:** für jedes übrig gebliebene lineare Relationenmodell (62 bei m'=14, 217 bei m'=15) bestimme die Relation an F₄ und F₈. Modelle mit falscher Kerndimension an F₈ werden verworfen. ξ(v) liegt jeweils im gleichen binären U_r. Aus den zwei bzw. drei binären Koeffizienten der beiden ξ-Vektoren erhält man einen Merkmalsraum in F₂⁵. Für u=1/2 müssen alle Merkmale in einem gemeinsamen Raum der Dimension höchstens 1/2 liegen, mit nichtnulliger Projektion auf beide Körper. Vollständige Erzeugung dieser Räume (21 bzw.147). Bei jedem festen A_t wird der zulässige Rechtsraum um die lineare Merkmalsbedingung verkleinert; auf Y verbleiben die ursprünglichen linearen Transporterbedingungen. Es ist nicht erforderlich, die ξ-Werte zwischen F₄ und F₈ gleich zu skalieren. Die einzelnen Rangbedingungen sind damit gekoppelt, aber nicht die gesamte Y-Fehlermatrix.

| B, u | m'=14 Modellzahl nach Merkmalen | m'=15 Modellzahl nach Merkmalen | kleinster Rest |
|---|---:|---:|---|
| 25,1 | 61 (B*=24) | 138 (B*=25:133, 26:5) | gemeinsamer linearer Sechserlift |
| 26,1 | 0 | 5 (B*=26) | fünf T-Tafeln, jedes mit genau einer ξ-Geraden-Markierung |
| 25,2 | 62 (B*=24) | 189 (B*=25:175,26:14) | gemeinsamer linearer Sechserlift |
| 26,2 | 0 | 14 (B*=26) | 84 Raum-Markierungen |

Für u=2 und B=25 sind es bei m'=14 916, bei m'=15 insgesamt 2121 Raum-Markierungen. Die 14er-Spanne mit B*=24 scheidet bei B=26 durch (4) aus. Alle T- und Raum-Markierungen sind exakt in den Dateien `mixed1-rest.txt`, `mixed2-rest.txt` der beiden Referenzordner enthalten; es handelt sich nicht um vollständige Verfahrensdaten.

Ein letzter unabhängiger, notwendiger Y-Pfadtest (`paths.py`) lässt jeden dieser Resttypen stehen. Er bildet bei jedem p sämtliche binären erlaubten Rechtsvektorpaare für ℓ=κp unter den konstanten und linearen Transporterbedingungen. Ihre ausgewerteten p⊗ρ(z) müssen zusammen Rang mindestens 29−u im Originalraum tragen (das ist die Zeilenmatrix von S_Y). Beim festen binären Projektionskern von Dimension eins darf der Pfadspanntest höchstens drei Dimensionen verlieren. Exakte generische Rangrechnung durch Auswertung in F_(2^64) mit selbst verifiziertem irreduziblem Polynom X^64+X^4+X^3+X+1: alle Minoren haben Grad ≤54<64. Bei m'=14 lautet der maximale Pfadrang 26, bei m'=15 28 oder29. Keine weitere Zeile fällt.

**Hängestelle:** Die wirklichen Y-Pfade müssen gemeinsam aus genau B Blockrichtungen und ε Einzel-/Dreierzusätzen aufgebaut werden. Ihre T(z)|Y-Koeffizienten müssen mit sämtlichen Ω-Rohmerkmalen aus demselben K stammen. Der universelle Pfadspann kontrolliert diesen gleichzeitigen Lift nicht. Insbesondere bei B=26 ist der 26er-Potentialraum gesättigt; die verbleibenden fünf bzw.14 Modelle sind ein kleiner Einstieg, aber keine Existenzbelege.

## 8. D=4, reine Zeile u=4: maximaler Syzygienpreis fällt

Hier ist ein zusätzlicher struktureller Preis möglich. Es sei j(ℒ)=3. Nach §1 ist j_N(ℒ/Q_R)=3. Der dreidimensionale Raum B̄=ℒ/Q_R hat rationalen Rang eins: bei rationalem Rang zwei wäre sein Relationsraum über Frac(P) eindimensional, und ohne konstante Syzygie hat eine primitive Relation höchstens einen freien konstanten Skalar im linearen Grad. Bei rationalem Rang drei gäbe es keine Syzygie.

Schreibe B̄ als drei homogene, gleichgradige teilerfremd gemachte Polynome f_i mal einen rationalen Vektor. Zwei unabhängige lineare Syzygienspalten besitzen als Kreuzprodukt einen polynomiellen Vielfachen der primitiven Liste (f_i); folglich hat diese Grad höchstens zwei. Grad null widerspricht der F-Unabhängigkeit der drei f_i. Bei Grad zwei wäre der Kreuzprodukt-ggT eine Einheit: die beiden Spalten sind dann modulo jedem irreduziblen Polynom unabhängig und erzeugen den gesamten saturierten Syzygienmodul. Eine dritte lineare Syzygie wäre nur eine konstante Kombination. Also Grad eins, die drei f_i sind eine Basis von P₁. Nach Basiswahl B̄=⟨x₀h̄,x₁h̄,x₂h̄⟩ in der rationalen Einbettung.

Wähle Hebungen f_i in ℒ. Sämtliche drei Koszulsyzygien heben, weil j(ℒ)=j_N(B̄)=3. Also x_i f_j+x_j f_i=l_ij Q_R. Die zyklische Summe nach weiterer Multiplikation liefert x₀ l_12+x₁ l_02+x₂ l_01=0, wegen Torsionsfreiheit. Die linearen Koeffizienten haben Form l_ij=x_i c_j+x_j c_i. Ändere f_i um c_i Q_R, nun ist x_i f_j=x_j f_i in M₃.

Tatsächlich liegt der gemeinsame Grad-eins-Vektor h im M₁, nicht bloß im rationalen Modul: hebe die f_i in den freien Modul und schreibe die drei Differenzen als R A_ij+(lj+F₀)B_ij. Zyklische Summation, Unabhängigkeit der beiden Relationsspalten und exakte Koszulidentität liefern A_ij=x_i a_j+x_j a_i, B_ij=x_i b_j+x_j b_i (Grad a_i=1, b_i=0). Ziehe diese Relationsmultiplikate von den f_i ab. Dann sind die freien Spalten f_i gleich x_i mal einer gemeinsamen homogenen Spalte vom Grad eins. Also

    ℒ=U=⟨Q_R⟩ ⊕ hP₁,     h∈J\{0}.                       (5)

Die drei Syzygien sind genau die Koszulsyzygien auf hP₁, ohne Q_R-Komponente. h wird auf Ω getragen: auf jedem Punkt ist mindestens eine der a_i nicht null und alle a_i h verschwinden auf Y. J∩U hat Dimension höchstens eins; wären zwei unabhängige J-Vektoren dort, hätten ihre sechs Produkte im torsionsfreien Modul höchstens eine Syzygie (oder keine bei rationalem Rang zwei), also mindestens fünf unabhängige Vektoren in U. Über Brent auf Y gilt π(Q(y))=b₀Q(y); daher bedeutet Q(y)|Y=0, dass beide ursprünglichen rechten Koordinatenformen aller Y-Stellen y annihilieren. Die eindimensionale Rechtsunterraumlinie zu J∩U ist folglich binär; wähle h=Q(y) bis auf einen gemeinsamen Skalar, y binär und von null verschieden.

Rein und nichtkonstante H-Familie ⇒ es gibt k≠0 in K₀. Seine normierte Auswertung ist eine Syzygie auf U. Nach (5) hat sie die Form h(a×c) mit c∈F³{0}; alle Syzygien von drei Linearformen gegen a sind die alternierenden Koszulsyzygien. In der rohen Stellenbasis lautet dies bis auf einen gemeinsamen Skalar

    k_t=(ρ_t(v)·y)(ℓ_t(v)×c).

Auf jedem Ω-Punkt mit ρ_t(v)·y≠0 gehört c zur Ebene im A_t: entweder das Kreuzprodukt ist null, oder es ist parallel der binären Normalen N_t. Über Brent auf der Rechtsrichtung y spannen die A_t dieser Stützstellen den ganzen Außenraum, da sämtliche Y-Stellen y annihilieren. Die Schnittmenge ihrer Ebenen hat daher Dimension höchstens eins. Somit c proportional zu einem festen binären Außenpunkt p. Für jeden der Stützpunkte ist ℓ_t(v)×p generisch nicht null, da A_t Rang zwei. Die rohe Konstanz k_t=N_t dort erzwingt, dass alle nichtnulligen binären Quadriken

    (ρ_t(v)·y)·[ (ℓ_t(v)×p) / N_t ]

proportional und daher identisch sind (der Quotient ist eine skalare binäre Linearform). Ihre zwei binären Linearwurzeln können nicht zusammenfallen; andernfalls würden sämtliche rechten Faktoren der kontrahierten Breite eins an derselben inneren Farbe verschwinden, gegen Brent. Normiere die beiden verschiedenen Wurzeln binär auf die Koordinatenrichtungen. Die tatsächlichen Stützstellen zerfallen dann in die Typen

    A_t=(a,p), B_t y=(1,0)   oder   A_t=(p,b), B_t y=(0,1).

Für die Breite-eins-Brent-Ziele e_i⊗I₂ muss in jeder Typklasse die Summe der a- bzw. b-Werte unter gerader Koeffizientensumme den ganzen Außenraum erzeugen (die jeweils andere A-Spalte ist derselbe Nichtnullpunkt p). Die paarweisen Differenzen der a-Werte erzeugen also ganz F₂³. Die Vektoren der drei Koeffizienten der neun skalaren Polynome ℓ_{t,i}(z)(ρ_t(z)·y) liegen wegen Brent in U_r; außerhalb der Ω-Stützstellen sind sie null. Ihre Zeilenwerte in den zwei Typklassen sind a z₀z₁+p z₁² bzw. b z₀z₁+p z₀². Die Differenzen der ersten Klasse liefern drei unabhängige mittlere Richtungen, beide Klassen je eine zusätzliche quadratische Richtung. Damit u≥5. Widerspruch.

Also in der reinen D=4-Zeile **j(ℒ)≤2**, dim K₀≤2. W liegt in K₀⊗P₂(z), Auswertungsrang bei v höchstens dim K₀; damit dim V≤7. Wenn dim K₀=1, gilt wiederum der reine Sechserraumtest; er beseitigt c=4 vollständig. Bei c=3 bleiben genau die 24 Modelle von §4 mit 60 Markierungen eines Merkmalsraums der Dimension höchstens vier. Wenn dim K₀=2, bleibt ein Sechser- oder Siebenerraum mit zwei gemeinsamen Normalenkanälen; das Ein-Kanal-Register ist dann nicht vollständig. Beide strukturellen Reste bleiben offen.

**Geltungsgrenze:** (5) und der Breite-eins-Preis eliminieren nur j=3 in der reinen Lage. Für die gemischten D=4-Zeilen darf man daraus nicht j≤2 folgern.

## 9. Vollständige Tafel der Zielzeilen

Hergeleitet aus §§1–8, arithmetisch nachgerechnet gegen die unveränderte gepinnte 51er-Tabelle. Reihenfolge (u,d_Ω,q).

| Profil | Tupel | B | j(ℒ) / j(U) obere Schranke | Notwendiger Rest / Ergebnis |
|---|---|---:|---|---|
| 15.10 | (1,1,2) |25|1/0| offen: linear h=6,c=4; 61/138 T-Modelle nach §7 |
| 15.10 | (1,2,1) |26|1/0| offen: nur Rang 15, fünf T-Modelle |
| 15.10 | (2,1,2) |25|1/0| offen: linear h=6,c=4; 62/189 T-Modelle |
| 15.10 | (2,2,1) |26|1/0| offen: nur Rang 15, 14 T-Modelle |
| 15.10 | (3,1,2) |25|1/1| **ausgeschlossen**, §§2–5 |
| 15.10 | (3,2,1) |26|1/1| **ausgeschlossen**, §§2–5 |
| 15.10 | (1,2,2) |25|3/0| offen: 1≤dim K₁≤3, c≥2,h≤8 |
| 15.10 | (2,2,2) |25|3/0| offen: ebenso, zwei Ω-Relationen |
| 15.10 | (3,2,2) |25|3/1| offen: dim K₁≤4, c≥1,h≤9 |
| 15.10 | (4,2,2) |25|2/2 (verbessert)| offen: §8, ein Kanal mit c=3 und 60 Markierungen, oder zwei Kanäle h≤7 |
| 15.9 | (1,1,1) |27|1/0| **ausgeschlossen**, §6, linearer Potentialpreis |
| 15.9 | (2,1,1) |27|1/1| **ausgeschlossen**, §§4–6 |

Für D=4,u≤3 ist der nächste konkrete Schritt die gemeinsame polynomiale K₁-Abbildung nach Abspalten Q_R. Eine j=3-Lage besitzt die Form (5) für ℒ, aber nicht notwendig für U; das hP₁-Bild auf Y ist dann noch mit beiden Rohfehlern zu koppeln. Kein automatischer Transfer des reinen Ausschlusses. Bei dim K₁=1 ist der lineare Sechserraum schon wie §7 zu behandeln, ohne daraus den Ausschluss aller D=4-Zeilen zu behaupten.

## 10. Prüfer und Abbruch

Die drei Ansätze waren (I) Sättigung bzw. Syzygienquotient, (II) vollständige Sechserregister einschließlich der fehlenden gemeinsamen 15er-Zeilenbreite und (III) der gemeinsame rohe Merkmalspreis mit Y-Pfadkontrolle; bei der reinen D=4-Zeile zusätzlich die maximale Syzygienlage innerhalb (I). Die übrigen Zeilen sind an den bezeichneten Stellen offen. Keine Faktorliste einer Länge 74 gefunden, keine anderen Profile untersucht.

Der ZIP-Prüfer enthält reine Standardbibliothek-Pythonprogramme und C++17-Programme mit exakten ganzzahligen Bitoperationen, ohne MILP, Zufallsfilter oder externe Bibliotheken. `old-search.py`, `old-check.cpp` sind (übernommen) aus UZ `linear/`; die 15er-, Polynomfamilien- und Merkmalsvarianten werden neu erzeugt. Die Zahlen zu den linearen 14er-Modellen werden nachgerechnet. Das RREF-Register und die vollständige Bahnabdeckung für drei bewegliche Labels sind neuer Code. `direct.cpp` und die getrennten Programme `lift.cpp`, `feature.cpp` kontrollieren den letzten gemeinsamen Test auf zwei Wegen. `module-check.py` liefert Gegenmodelle gegen zu starke algebraische Schlüsse. Die Referenzen enthalten vollständige Listen, nicht nur Nullsummen. Keine der übernommenen Rahmenherleitungen wird durch diese Programme automatisch geprüft.

Start aus beliebigem Verzeichnis: `PYTHONSAFEPATH=1 sh run.sh`. Das Skript baut alle Programme in einem temporären Verzeichnis neu, erzeugt die Register und vergleicht die kanonischen Referenzausgaben (Hash der sortierten Zeilenmengen, einschließlich der erhaltenen Restlisten). Die Laufzeit steht im beigefügten Laufprotokoll und unten im Nachtrag. Die beiden negativen Kontrollen u=4 und u=5 sind Teil jedes Laufs, nicht nur kommentierte Alternativen. Alle Zahlen gelten relativ zu den eingangs genannten, teilweise noch nicht gegengelesenen Sätzen.

**Voller Nachlauf:** aus /tmp mit exakt `PYTHONSAFEPATH=1 sh run.sh`, ohne Referenz-Neuschreiben: 62,675 s Wandzeit, Rückgabecode 0. Zuvor Referenzerzeugung 59,507 s. Alle kanonischen Listen und der formale Modulprüfer stimmen mit den beigelegten Referenzen überein. Das vollständige Protokoll ist `verified-run.txt`.
