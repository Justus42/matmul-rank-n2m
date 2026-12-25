Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,2,15⟩ über F₂: u=3, reine Qp-Zeile mit dim K₀=1

**Lesestand:** `74343cd9bc6dcc1c109d0f9ddc994fa0b6127c4b` (erstes Vorkommen der [Auftragsdatei](https://github.com/Justus42/matmul-rank-n2m/blob/74343cd9bc6dcc1c109d0f9ddc994fa0b6127c4b/erkundung/char2-allgemein/auftrag-chatgpt-m15-u-drei.md) in der Pfadhistorie auf main). Elterncommit `be55542277203e91c1c8edfd4057ab6f5998a803`; der Raw-Pfad der Auftragsdatei liefert dort 404. Repo nur gelesen.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Opus' Farbzerlegung gilt auch bei u=3, ε=0: P hat Dimension 26, Y besteht aus 26 Graphpaaren | hergeleitet, §1 | reine Zeile, dim K₀=1; Eingänge unten |
| 6 Modelle mit (σ,B*)=(0,26), T=(8800,1024,32768), ausgeschlossen | hergeleitet/nachgerechnet, §2 | die sechs bisher bestandenen Einzelklassen |
| 6 Modelle mit (σ,B*)=(0,27), T=(32,1024,32768), ausgeschlossen | hergeleitet/nachgerechnet, §2 | je 2358 Formklassen, je 11 280 Restpaare nach Rangpreis |
| 24 Modelle mit (σ,B*)=(1,27), T=(8,5152,32768), ausgeschlossen | hergeleitet/nachgerechnet, §3 | gemeinsamer Signaturpreis ohne Wahl der zusätzlichen U_r-Zeile |
| 6 Modelle mit (σ,B*)=(1,28), T=(32,1024,65536), ausgeschlossen | hergeleitet/nachgerechnet, §§4–5 | vollständige Normalform der reinen Kodimension-zwei-Räume; D+S≤44 |
| 24 Modelle mit (σ,B*)=(1,28), T=(16,512,32768), ausgeschlossen | hergeleitet/nachgerechnet, §§4, 6 | D+S=45 erzwingt straffen Teilrangpreis; dritte Referenz nur bei Bedarf |
| **Alle 66 Modelle ausgeschlossen**, relativ zu den übernommenen Eingängen | hergeleitet/nachgerechnet | 15.10 (3,2,1), ε=0, dim K₀=1; (IH₁₅) |
| Keine Aussage über ε>0, dim K₀≥2 oder u=4 | Geltungsgrenze | nicht Teil des Auftrags |

Der dritte Referenzvektor ist bei σ=1 kein vorgegebener Normalenwert. Der Angriff benutzt zuerst den universellen Ω-Raum ohne die zusätzliche Form, dann die reine Kodimension-zwei-Normalform, und erst bei den straffen Modellen einen gemeinsamen Rohreferenztest. Auf diese Weise muss die unbekannte zusätzliche Zeile des Relationskerns **nicht** vor der Rechnung aufgezählt werden.

Alle Ergebnisse sind relativ zu den übernommenen Eingängen. Fables und Opus' Reduktionen sowie der eigene vorherige QP-Bericht sind hier nicht als gegengelesen behandelt. Keine Lean-Ausführung. Andere Zeilen nicht angegriffen.

## 0. Eingänge und Notation

**Übernommen:**
- (IH₁₅), Rahmen, Y-Zählung und reine Zeilen aus `erkundung/char2-allgemein/chatgpt-m15-theta.md` §§0, 5–6 sowie `chatgpt-m15-theta-vier.md` §§1–4 (Sechserraum, T-Register der 228 Modelle, Ebenenpreis).
- `fable-m15-q-merkmal.md` §§1.1–1.5: Lemma B, Lemma P, P1/P2, Satz Z, explizite χ-Typformeln und die Formklasse(n). §2.1: der Rang-eins-Transporter in den 54 Modellen σ=1 erzwingt, dass χN genau einen zweidimensionalen Spann hat. §3: bei σ=0 und u=3 ist U_r=Spann der drei χN-Zeilen, und die sechs + sechs Modelle verbleiben dort; die übrigen 162 fallen nach Fable (nicht neu beantragt).
- `opus-m15-qp-farben.md` §§1.1–1.3: ε-Auswertung auf den drei binären Farben, Γ-Bedingung, Graphpaarstruktur (bei ε=0). Die Anwendung auf u=3 wird unten hergeleitet. 
- `chatgpt-m15-qp-rest.md` §§2–4: Teilrangpreis, lokale Hebung der Referenzkombinationen und Zielpreis. Der vorliegende Bericht formuliert die benötigte allgemeine Version neu.
- Fables `fable-m15-q-merkmal/src/qmerk.cpp` und Referenz `ref/u3.sum`; Modellliste `ref/models.txt`. Der Generator zu σ=0 und seine Form-Normalform sind übernommen; der Prüfer rechnet die verbliebenen Klassen im selben Register nach. Der neue zweidimensionale Formraum bei σ=1 wird dagegen unten vollständig neu parametrisiert.
- Keine Verwendung von R₂(15).

Schreibweise:
- A=F₂³, V*=F₂⁶, X′=T^⊥≤A⊗V*, dim X′=15. Ein Produkt hat linken Typ (a,b), rechte Faktoren (b₀,b₁) und Normalen χN mit N=a×b. Für χ=0 lautet der Ω-Typ Q_{a,b}(η)=(a,b;b⊗η,a⊗η). Für χ=1 lauten die rechten Faktoren nach Fable §1.5
  `b₀=a⊗p²+b⊗η, b₁=a⊗(η+p¹)+b⊗p⁰`,
  wobei p⁰,p¹,p² die drei Koeffizientenspalten des quadratischen W-Merkmals sind (nicht mit den Fano-Tensoren p⊗p zu verwechseln).
- T_Z=τ(A⊗X′) (Zielraum, Dimension45). ε(x) ist das Tripel der drei binären Auswertungen von ℓ(z)⊗ρ(z), ker ε=T_Z; Σ summiert seine drei Komponenten.
- Die alte reine Potentialbelegung sei L_p={η: p⊗η∈X′}. B*=dim P*, P*=Σ_p p²⊗L_p mit p²=p⊗p für die sieben Fano-Punkte. P bezeichnet den tatsächlichen Y-Labelspann.
- Ymax(B) ist der Spann sämtlicher möglichen Graphpaarprodukte mit Labels aus den Punktfasern eines durch reine Vektoren erzeugten B≤P*. Dann Ymax(B)∩T_Z=τ(B), ε(Ymax(B))=B³. (Hergeleitet: beide Paarprodukte addieren sich zu τ(p²⊗η), ihre Auswertung ist ein Slot in genau einer Farbe, und der innere (0,0)-Block aller Ymax-Produkte liegt B.)

## 1. Farbzerlegung und allgemeiner Teilrangpreis

### 1.1 26 statt 27 Paare, sonst dieselbe Zerlegung

**Hergeleitet.** In der beauftragten Zeile u=D=3 gilt y=58−u−D=52, Ω=22, B=26 und ε=0 (die Zählungen stammen aus theta §5). Nach der übernommenen Graphpaarzerlegung gibt es keine Dreier/Einzelblöcke. Also besteht Y aus exakt 26 Graphpaaren. Opus' Argument für ein einzelnes Paar ist unabhängig von u: Die beiden Produkte eines Paars haben gleiche ε-Bilder, je einen anderen binären Nullfaktor, und somit lebt ihr Bild in der **einen** dritten Farbe v; es lautet π_v(p²⊗η). Die Summe des Paars ist τ(p²⊗η).

Lemma P/P2 liefert dim P=29−u=26, T_Z∩Y=τ(P), somit dim E_Y=52−26=26. Die 26 ε-Paarbilder sind unabhängig; aus der Gleichheit der Dimension des reinen Spanns P mit der Zahl der Paare folgt genau wie bei Opus die Direktheit

    P=⊕_v P^(v)=⊕_p p²⊗N_p,   N_p=⊕_v N_p^(v) ⊂ L_p,
    Σ_p dim N_p=26,    ∩_p N_p=0,
    E_Y=⊕_v π_v P^(v),    Σ:E_Y→P isomorph.

Die einzige Relation der sieben p² ist ihre Summe; tensoriert mit V* heißt das: zwei Punktdarstellungen desselben reinen Vektors unterscheiden sich durch sieben gleiche Labels. Das ist der einzige gebrauchte Punktrelationssatz. 
Damit ist die Farbzerlegung für u=3, ε=0 hergeleitet. Sie benutzt die Reinheit; kein Übertrag auf ε=2.

### 1.2 Teilrangpreis mit beliebigem bekanntem Ω-Oberraum

**Hergeleitet. Satz RP₃.** Sei P₀ ein linearer Ω-Oberraum, der die Ω-Anteile aller Zielelemente enthält, so dass T_Z⊂Y+P₀. Schreibe 
`W₀=τ⁻¹(T_Z∩P₀), E₀=ε(P₀), D₀=dim(P+W₀), G=E₀∩P³, S=ΣG`.
Dann gilt

    rmax := D₀−19 ≥ dim(E_Y mod E₀) ≥ 26−dim S,
    D₀+dim S ≥45.                                          (R₃)

Denn Auszählen von ker ε auf Y+P₀ gibt
`45 = 26+dim W₀−dim(Y∩P₀)+dim(E_Y∩E₀)`;
die ersten drei Terme sind höchstens D₀. Σ ist auf E_Y injektiv, woraus die zweite Ungleichung folgt.

Allgemeiner: Ist ein Raum S₀⊃Σ(E₀∩P³) bekannt (z.B. Σ(E₀∩(P*)³)), so induziert Σ die surjektive Abbildung

    (E_Y+E₀)/E₀ → (P+S₀)/S₀.

Für jeden schon erzwungenen Slot-Unterraum C'≤E_Y gilt daher

    dim(C' mod E₀)−dim(ΣC' mod S₀)
        ≤ D₀−45+dim(P∩S₀).                               (RP₃)

Der Unterschied ist der Rang eines Teilraums im Kern der angegebenen Abbildung. Er ist nichtnegativ und monoton beim Anwachsen von C'. Bei S₀=S erhält man den vertrauten Rest rem=D₀+dim S−45; es genügt, die Teilräume zu prüfen. Dieses Argument setzt keine Kenntnis aller Γ-Zeilen voraus. Es genügt, dass der gewählte P₀ die Ω-Zielanteile enthält.

### 1.3 Zielpreis

**Hergeleitet.** Für einen reinen Oberraum B⊃P und b mit ε(b)∈B³ sei ψ_B(b) das Ziel modulo τ(B), das man nach Abzug einer linearen ε-Hebung aus Ymax(B) erhält. Dies ist eine lineare Abbildung; die Wahl der Hebung ist modulo B irrelevant. Wenn ein Ω-Anteil einer tatsächlichen Zielkombination vorliegt, stimmt diese Korrektur mit dem Abzug seines tatsächlichen Y-Anteils modulo B überein.

Bei einem bekannten normalen Merkmal Γ₀ vom Rang k wähle je benutztem χ=1-Typ einen affinen Vertreter; innerhalb eines Typs sind alle Differenzen χ=0-Produkte. Wähle k unabhängige Normalenreferenzen aus diesen Vertretern. Für jeden weiteren χ=1-Typ gibt es genau eine Γ₀-null Kombination mit seinen Referenzen. Sei Q_all der Spann der ψ_B-Bilder aller χ=0-Produkte der Relaxation und H der der bisherigen Γ₀-null Referenzkombinationen. Mit a unentschiedenen Typen und r schon gewählten unabhängigen Referenzen ist notwendig

    dim(Q_all+H)+max(0,a−(k−r)) ≥ 45−dim B.                (ZP₃)

Jeder noch gewählte Typ, der keine fehlende Referenz ist, kann höchstens eine neue Richtung beitragen. Jedes Zielelement modulo B stammt aus Γ₀-null Ω-Kombinationen. Auch wenn Γ₀ nur ein Quotient des wirklichen Merkmals ist, ist dieser Zielpreis eine gültige Relaxation.

## 2. Die zwölf σ=0-Modelle

**Übernommen** aus Fable §3: Hier hat χN Rang3, U_r ist sein Spann, genau eine neue Formklasse; die Form ist bei B*=26 fest, bei B*=27 ein reiner Hyperflächenvertreter θ. Die n-Werte laufen über F₂⁹ (512). 

**Hergeleitet.** Der neue QP-DFS überträgt sich wörtlich mit drei statt zwei unabhängigen Referenzen. Aus der Γ₀-null-Kombination jedes weiteren Typs ergibt sich ein Bild ε(g)∈E_Y. Für jede seiner drei Farbkomponenten wählen wir sämtliche Punktdarstellungen in den L_p^θ. Es sind 2^s (s=dim∩ L_p^θ), die sich durch eine gemeinsame Labelverschiebung unterscheiden; die Nulldarstellung ist für e_v=0 zwingend. Alle nichtnullen Stücke werden in die Punktspannen C_p, Farbspannen C_v und ihre Gesamtsumme C eingetragen. Ein Stück im bestehenden C_p muss bereits in C_v liegen; ein neues Stück muss den Gesamtrang erhöhen. Außerdem wird RP₃ mit S=Σ(E₀∩P³) sofort geprüft. Schließlich ist ZP₃ mit k=3 und B=P (Zielrang19) anzuwenden. Der DFS darf Typen auslassen und erzeugt alle affinen Optionen des jeweiligen Typs; Referenzen werden gemeinsam gehalten. Keine vollständige Färbung wird geraten.

**Nachgerechnet.** Die sechs erzwungenen Formklassen bei B*=26 haben jeweils genau einen Fable-Restwert: n=54 in den Familien 126/40, n=48 in 130/64 und n=432 in 28/53 (in der verwendeten Koeffizientenkoordinate). Satz R₃ lässt ihn zunächst bestehen, rem=0, Schlupf1, 12 zulässige χ=1-Typen. Der gemeinsame DFS schneidet jede Klasse nach 712 Knoten, null Endblätter.

Bei B*=27 gibt es je 2358 Formklassen; genau 1958 bestehen Fables Form-Spanntest (in 66 259 Paaren (θ,n)). Die erneute Γ-Prüfung entfernt keines dieser Paare, R₃ entfernt 54 979, es bleiben je 11 280. Alle diese 67 680 Paarreste der sechs Modelle fallen im DFS, null Endblätter. Da alle 6 erzwungenen Formklassen ebenfalls fallen, sind es **67 686** neue Paarentscheidungen. Insgesamt wurden 61 577 371 DFS-Knoten besucht; das Maximum eines Paars ist 279 242.

| Tafel | Modelle | alte Klassen je Modell | nach Fable Paare | nach R₃ Paare | nach DFS |
|---|---:|---:|---:|---:|---:|
| B*=26, σ=0 | 6 | 1 | 1 | 1 | 0 |
| B*=27, σ=0 | 6 | 2358 | 66 259 | 11 280 | 0 |

Die neue Vollrechnung verwendet keine weitere Symmetriereduktion für diese zwölf Modelle. Fünf (θ,n)-Paare wurden unabhängig in Python mit Fables expliziten rohen Typformeln, anstelle der C++-Signatur-Elimination, nachgerechnet (`ref/independent12.txt`).

## 3. Die 24 Rang-eins-Transporter-Modelle B*=27

**Übernommen:** In diesen Modellen σ=1 ist U_r dreidimensional, χN hat Rang2. Insbesondere darf man nicht U_r=Spann χN setzen. Die zusätzliche Zeile ist unbekannt. 

**Hergeleitet. Satz Kombinierte Signatur.** Betrachte zunächst alle Produkte, die nur die Grundgleichungen des Sechserraums erfüllen, ohne zusätzliche Q-Form. Für jeden Ω-Typ ist die χ=1-Menge affin über dem χ=0-Raum desselben linken Typs; ihre ε-Bilder unterscheiden sich durch Vektoren in (P*)³, denn χ=0 hat die drei reinen Slots seines Linienlabels als ε-Bild. Definiere pro χ=1-Typ die Signatur

    s_τ = (N_τ, ε(rep_τ) mod (P*)³).

Sie ist unabhängig von der Wahl des affinen Vertreters. In einer tatsächlichen Zerlegung faktorisiert die lineare Abbildung `(χN,ε mod (P*)³)` durch E/E_Y ≅ U_r* (Dimension3), da die χN-Zeilen in U_r liegen und E_Y≤(P*)³. Also gilt für die tatsächlich genutzten Typen J:

    rank(s_τ: τ∈J)≤3,   rank(N_τ: τ∈J)=2.                 (KS)

Sei R*=Ymax(P*)+Spann aller χ=0-Ω-Produkte. Die Zielreste mod R* müssen im Spann der modulo R* festen χ=1-Vertreter aus J liegen. Das ist notwendig, weil sowohl die tatsächlichen Y-Produkte als auch sämtliche χ=0-Produkte bzw. Differenzen gleicher χ=1-Typen in R* liegen. Zusammen mit KS genügt hier bereits der farbfreie Test.

**Nachgerechnet.** Mit den expliziten rechten Typformeln wird jeder der 12 χ=1-Typen pro Modell erzeugt. Alle 2¹² Teilmengen werden durchlaufen. Die Zielreste modulo R* haben Dimension5. Kein J mit Normalenrang2, kombiniertem Signaturrang≤3 und Zielspanne besteht. Der zulässige kombinierte Rang ist je Modell konstant; der Rang der *universellen* Signaturen beträgt 4 oder 5. Alle 24 Modelle fallen. Bei einer Gegenprobe wird KS absichtlich gelockert: in der ersten Modellzeile bestehen 96 Teilmengen (kombinierter Rang4), so dass die strenge Nullrest-Prüfung mit Code7 fehlschlägt. Keine Formwahl und kein Bezug auf eine unbekannte f-Zeile werden benötigt.

## 4. Rang-eins-Transporter B*=28: universeller Rangpreis und Normalform der reinen Kodimension zwei

### 4.1 Der gemeinsame Oberraum

**Hergeleitet.** Für die beiden übrigen Tafeln lassen wir anfänglich **alle** zusätzlichen Formbedingungen weg. Γ₀=χN hat Rang2. P₀⁰ sei der Spann aller χ=0-Ω-Produkte plus aller Kombinationen von (beliebig gewählten) kanonischen χ=1-Vertretern, deren Summe der Normalen null ist. Die Wahl der kanonischen Vertreter ändert diesen Raum nicht, da ihre Differenzen in den χ=0-Raum fallen. Die tatsächlich vorkommenden Ω-Zielanteile liegen in P₀⁰: echte Γ-null Kombinationen haben insbesondere Γ₀-Wert null. Ist E₀⁰=ε(P₀⁰), so darf RP₃ mit diesem größeren Raum verwendet werden.

**Nachgerechnet.** Für alle fünf Repräsentanten der beiden Tafeln gilt E₀⁰⊂(P*)³. dim E₀⁰=70. Setze S₀=ΣE₀⁰, W₀=τ⁻¹(T_Z∩P₀⁰). Es gilt:

| c | dim P* | dim S₀ | dim W₀ | dim(W₀∩P*) | dim(P*+W₀) |
|---|---:|---:|---:|---:|---:|
| 4 | 28 | 16 | 27 | 25 | 30 |
| 3 | 28 | 17 | 27 | 25 | 30 |

Das Programm beschränkt die Dimension des jeweiligen χ=1-Affinunterschieds nicht künstlich; alle χ=0-Differenzen werden komplett aufgenommen. Im universellen Raum gibt es 9 χ=1-Typen, Normalenrang2. 

### 4.2 Vollständige Normalform des fehlenden Formpaares

**Hergeleitet.** Sei P≤P* ein durch reine Tensoren erzeugter Unterraum der Kodimension2. Schreibe P=ker θ für eine surjektive lineare Abbildung θ:P*→F₂². Es genügen geordnete Formpaare (θ₀,θ₁); eine zusätzliche Quotientierung nach GL₂ der Zielwerte ist nicht erforderlich.

Setze I=∩_p L_p. In diesen beiden Tafeln hat I Dimension4, und jedes L_p ist I oder eine Erweiterung von I um genau eine feste Labelrichtung. Vier Punkte besitzen die Erweiterung (direkt aus T nachgerechnet). Sei θ_p:L_p→F₂², θ_p(η)=θ(p²⊗η), r_p=rank θ_p∈{0,1,2}, m=Σ_p r_p. Da die einzige Relation der sieben p² ihre Summe ist, gilt ∑_p θ_p|I=0; umgekehrt garantiert genau diese Gleichung, dass ein Tupel lokaler Abbildungen zu einer Abbildung auf P* absteigt.

Weil P von reinen Tensoren erzeugt wird, ist P=Σ_p p²⊗ker θ_p. Die Dimensionsformel ergibt

    28−26 = Σ r_p − rank((θ_p|I)_p) = 2,
    also r:=rank((θ_p|I)_p)=m−2 und 2≤m≤6.                 (F2)

Für jeden Punkt wählen wir die Bildräume:
- r_p=0: keine Richtung;
- r_p=1: eines der drei Nichtnullbilder g_j∈F₂²;
- r_p=2: Bild F₂², feste Basis g_j=(1,0),(0,1).

Daraus entsteht ein geordnetes Register von m Bildrichtungen g_j. Sie spannen F₂², sonst wäre θ nicht surjektiv. Es sei h_j∈I* der Koeffizient der j-ten Bildrichtung in θ_p|I. Die beiden Gleichungen ∑_j(g_j)_i h_j=0 ergeben zwei unabhängige Relationen R₀,R₁∈F₂^m. Nach (F2) ist der Raum aller Relationen der h_j **genau** ⟨R₀,R₁⟩. Die Folge h_j ist somit die Folge der Koordinatenklassen im Quotienten F₂^m/⟨R₀,R₁⟩ unter einer beliebigen Injektion in I*. Eine Basis und die relativen Koordinaten dieser Klassen werden durch exakte Elimination gewonnen. Das ist die Normalform, die die naive Enumeration von zwei beliebigen Funktionalen auf 28 Koordinaten ersetzt.

**Symmetrie der Injektionen (hergeleitet).** Die Relationstafeln T benutzen nur zwei feste bewegliche Labels; die komplementären vier Labelrichtungen sind die freien Richtungen. Bei c=4 sind sie alle konstant; GL₄ wirkt vollständig auf I*. Bei c=3 ist eine davon beweglich-frei. Auf I* kann GL₃ der konstanten Richtungen benutzt und die freie bewegliche Kovektorrichtung um eine konstante Richtung verschoben werden. Das erhält p_G und die festen T-Relationen, wie in Fables Normalform (§2.2); hier ist das dieselbe lineare Gruppenwirkung, nicht deren Hyperflächen-Register. Deshalb ist lediglich der Wert der ausgezeichneten beweglichen Koeffizientenfunktion `I*→F₂` auf der r-dimensionalen injizierten Folge festzuhalten. Die 2^r Möglichkeiten werden alle aufgezählt; bei r=4 und c=3 ist das Nullmuster unmöglich. Für eine nichtnullige Funktion wählt man den ersten Basisvektor mit Wert1 als freie bewegliche Richtung und die übrigen unabhängigen Basisvektoren als sukzessive konstante Einheiten plus gegebenenfalls diese bewegliche Richtung. Bei Wert0 wählt man nur konstante Einheiten. Zwei Injektionen mit derselben Funktion unterscheiden sich genau durch einen Gruppentransformator dieser Art (Basisergänzung). Keine Einschränkung an wirksamen Formpaaren wird dadurch vorgenommen.

Für die höchstens eine Extra-Richtung in L_p/I wähle alle 2^r_p Werte im gewählten Bildraum; danach prüfe den exakten lokalen Rang r_p. Die Relationen der h_j bleiben hiervon unberührt. Für jeden solchen Eintrag gilt (F2), und θ ist surjektiv. Also liefert die Konstruktion den vollständigen Registerraum der **reinen** Kodimension-zwei-Kerne ohne unzulässigen Formtyp. Sie darf Wiederholungen enthalten; die ausgegebenen Kandidatenzahlen sind normalisierte geordnete Einträge, nicht Anzahlen paarweise verschiedener GL₂-Orbits.

### 4.3 Schneller exakter Rangtest für alle Einträge

**Hergeleitet.** Berechne für jeden θ
`D(θ)=dim(P+W₀)`,
`S(θ)=dim Σ(E₀⁰∩P³)`,
`S_cap(θ)=dim(P∩S₀)`,
wobei in dieser Formel S(θ) als Dimension notiert ist. Mit B*=28, dim W₀=27, dim(W₀∩P*)=25 gilt

    D(θ)=28+rank(θ|W₀∩P*).
    S(θ)=dim S₀−rank(θ³|E₀⁰)+rank(θ³|ker(Σ|E₀⁰)).
    S_cap(θ)=dim S₀−rank(θ|S₀).

Die mittlere Formel ist Rang-Nullität auf der Schnittmenge ker θ³. Die drei Ränge haben höchstens 2, 6, 2 Zeilen. Man muss also keine vollständigen Produkträume pro Formpaar neu bilden. Nach R₃ muss D(θ)+S(θ)≥45 gelten; sonst fällt P. Auch wenn wir alle zusätzlichen Formen im Ω-Modell weggelassen haben, ist dies eine gültige **unbedingte notwendige** Bedingung relativ zu den übernommenen Eingängen.

**Nachgerechnet:** 

| c | normalisierte Einträge je Repräsentant | D/S/S_cap | Anzahl | R₃ |
|---|---:|---|---:|---|
| 4 | 283 721 | 29/14/14 | 2250 | 43<45 |
| 4 | | 30/14/14 | 281 471 | 44<45 |
| 3 | 3 543 099 | 29/14/15 | 18 198 | 43<45 |
| 3 | | 29/15/15 | 18 | 44<45 |
| 3 | | 30/15/15 | 3 524 883 | 45=45 |

Alle vier c=3-Repräsentanten ergeben dieselben Zahlen (jeweils vollständig gerechnet). Insgesamt sind es 14 456 117 normalisierte Formpaare in den fünf Repräsentanten. Bei c=4 fällt jeder Eintrag bereits an R₃. Die sechs c=4-Modelle sind damit ausgeschlossen. Bei c=3 trägt der Test allein nicht: es bleiben je 3 524 883 normalisierte Einträge. Aber die **Gleichheitslage** genügt für den nächsten Schritt, ohne sie einzeln zu speichern.

**Hergeleitet aus der Rechnung:** In jedem hypothetischen verbleibenden c=3-Modell gilt
 
    dim(P+W₀)=30,  dim Σ(E₀⁰∩P³)=15,  dim(P∩S₀)=15.

In RP₃ mit dem **universellen** S₀ (Dimension17) ist der tatsächliche Preis deshalb

    rem = 30−45+15=0.                                    (RP-strikt)

Insbesondere haben forcierte farbige Slots C' eine feste Summe-/Bildrang-Kopplung
`dim(C' mod E₀⁰)=dim(ΣC' mod S₀)`.
Zusätzlich darf ihr Gesamtpunktspann C=ΣC' nicht mehr als 26 Dimensionen haben; dim(C∩S₀)≤15; dim(C' mod E₀⁰)≤11. Dies ist eine neue **simultane** straffe Randlage. Der rohe Rangpreis mit P* allein hätte rem=2 erlaubt und wäre zu schwach. Gerade die Reinheit des nicht bekannten P (die vollständige Kodimension-zwei-Normalform) schärft den Preis wieder auf null. Es ist nicht erforderlich, die 3,5 Mio. überlebenden Formpaare einzeln im folgenden DFS abzuarbeiten.

## 5. Exakte innere Symmetrie für die 30 Modelle mit B*=28

**Hergeleitet.** Die beiden T-Tafeln bleiben jeweils fest. Für J∈GL₂(F₂) ersetze ℓ(z),ρ(z) durch ℓ(Jz),ρ(Jz). Das ist eine invertierbare Transformation der linken und rechten inneren Koordinaten. Weil det J=1, bleibt die Zielform z₀y₁+z₁y₀ erhalten, ebenso N=a×b. Die drei binären Farben werden nur permutiert. X′, T, die reinen L_p und P* bleiben fest, die quadratischen Polynome p_G werden durch p_G(Jz) ersetzt. Die Grundgleichungen, Γ₀, ε-Summenraum, Zielrang und jede Direktheits-/Rangbedingung in §§4 und 6 sind deshalb invariant. Insbesondere ist das eine Symmetrie der **hier ausgewerteten notwendigen Bedingungen**, unabhängig davon, ob eine echte Zerlegung existiert.

**Nachgerechnet:** `check/normalform.py` bestimmt für jedes der 30 Modelle explizit J (seine beiden Spalten in {1,2,3}) zu einem der fünf Repräsentanten und vergleicht die *vollen Mengen roher zulässiger Ω-Produkte* unter der entsprechenden inneren Transformation (einschließlich χ). Damit werden die Polynomkonvention und die entgegengesetzte innere Indizierung von b₀,b₁ geprüft. Die Gruppenwirkung auf Y-Graphpaare ist unmittelbar die Permutation ihrer Farben, weil die reinen Labelräume unverändert bleiben.

| c | Repräsentant (p-Vektor) | zugehörige Familienindizes | Ergebnis |
|---:|---|---|---|
| 4 | 10 (2,6) | 10,13,16,31,32,7 | ausgeschlossen, R₃ |
| 3 | 124 (6,2,1) | 124,128,29,42,52,66 | ausgeschlossen, §6 |
| 3 | 125 (6,2,3) | 125,129,30,41,54,65 | ausgeschlossen, §6 |
| 3 | 126 (6,2,5) | 126,130,28,40,53,64 | ausgeschlossen, §6 |
| 3 | 127 (6,2,7) | 127,131,31,43,55,67 | ausgeschlossen, §6 |

Die genaue Zuordnung samt allen Transformationsmatrizen steht in `ref/normalform.txt`. Die 30 Modelle werden also nicht aufgrund gleicher Histogramme identifiziert; es ist ein geprüfter endlicher Rohproduktabgleich.

## 6. Die straffe c=3-Tafel B*=28: zusätzliche Referenz ohne Kenntnis der f-Zeile

### 6.1 Die vollständige dritte Referenz muss nicht in χ=1 auftreten

**Hergeleitet.** Sei E das ε-Bild der hypothetischen echten Zerlegung. Die Abbildung Γ₀ auf E/E_Y hat Rang2, ihr Kern Dimension1. Die tatsächliche dritte Zeile darf auf χ=0-Produkten ungleich null sein. Wir bestimmen sie nicht. Für die ausgewählten χ=1-Typvertreter (höchstens neun) wählen wir zwei unabhängige Normalenreferenzen wie zuvor. Jede weitere gleichzeitige Wahl liefert einen Γ₀-null Vektor g.

In E/E_Y haben alle solche g entweder das Bild 0 oder dasselbe feste nichtnullige Bild (der Kern der Γ₀-Abbildung ist eindimensional über F₂). Deshalb gibt es exakt die folgenden Möglichkeiten, die der Suchbaum vollständig zulässt.
- Solange kein g mit nichtnulligem Bild gewählt wurde, kann g entweder ε(g)∈E_Y haben oder als erste zusätzliche Referenz g* mit nichtnulligem Bild gespeichert werden.
- Ist g* gespeichert, muss entweder ε(g) oder ε(g+g*) in E_Y liegen. Im zweiten Fall wird die **ganze rohe** Kombination g+g* mit derselben zusätzlichen Referenz geprüft.
- Falls sämtliche g Bild0 haben und die fehlende Richtung nur bei χ=0-Produkten oder Differenzen desselben χ=1-Typs entsteht, wird kein g* gebraucht. Dieser Fall wird mit erfasst. Wir verlangen nicht, dass die dritte Referenz unter χ=1-Produkten vorkommt.

Für jede in E_Y geforderte Kombination werden alle Darstellungen ihrer drei Komponenten in den vollen sieben L_p (nicht in einem frei geratenen P) gewählt. Hier ist dim I=4, also gibt es pro Komponente 16 mögliche gemeinsame Labelverschiebungen (bei null nur die Nulldarstellung). Die tatsächlichen Punkt-/Farbkomponenten sind darunter. Teilzustände werden auf Punkt- und Farbdirektheit, die drei Ranggrenzen aus RP-strikt, und ZP₃ (B=P*, k=2, Zielrang17) geprüft. Im Zielrang wird auch ψ_{P*}(g*) mitgeführt: Es handelt sich hier um eine obere Relaxation der tatsächlichen Γ-null-Summe.

**Warum Vollständigkeit:** Jede tatsächliche Zerlegung liefert eine Menge genutzter χ=1-Typen und je Typ ein konkretes Produkt. Deren Differenzen kodieren wir als zusätzliche χ=0-Produkte. Bei der lexikographisch bzw. nach Optionszahl festgelegten Typordnung können wir die beiden ersten unabhängigen Normalen als Referenzen wählen. Jedes reale g hat das eine oder andere Bild im eindimensionalen Kern; die erste Nichtnullrichtung bestimmt, falls vorhanden, die Referenz g*. Die wirklichen Y-Punktdarstellungen treffen jedes folgende Verzweigungsangebot. Alle getesteten Schranken sind für diese Folge notwendig, daher kann der Suchbaum eine reale Zerlegung nicht ausschließen. Dass eine fiktive notwendige Folge übrig bliebe, würde dagegen nicht als Treffer gewertet.

### 6.2 Normalisierung der konstanten Labelanteile

**Hergeleitet.** Bei c=3 hat jeder χ=1-Vertreter einen Labelanteil η=(η_const,η_mov), η_const∈F₂³. GL₃ der konstanten Labelkoordinaten ist eine Symmetrie (p_G auf ihnen null, T benutzt nur die bewegenden Koordinaten). Wähle für eine hypothetische vollständige Folge von χ=1-Vertretern einmal einen solchen Transformator, der ihre sukzessiven ersten unabhängigen konstanten Labelvektoren auf e₁,e₂,e₃ abbildet. Dann sind die neuen konstanten Labels bei bereits erreichtem Rang j entweder im Spann der ersten j Einheiten (alle Möglichkeiten behalten) oder genau e_{j+1}. 
Wichtig: Die Normalisierung betrifft die **gesamte** geordnete Vertreterfolge. Sie wird nicht durch eine wechselnde nachträgliche Transformation bereits fixierter lokaler Punktspannen begründet. Die zugehörigen lokalen Darstellungen werden im normalisierten Modell selbstverständlich alle mit aufgezählt. So gibt es mindestens einen normalisierten Vertreter jeder tatsächlichen Folge, auch wenn lokale Entscheidungen vorher im DFS getroffen werden.

Im Programm wird η zu jedem affinen Rohprodukt aus b₀ durch einen binären Kovektor gewonnen, der a₀ tötet und a₁ auf1 abbildet; das Rohprodukt wird zur Kontrolle aus η und Fables Formel vollständig wieder aufgebaut. Die konstante Komponente wird auf das genannte Präfixmuster geprüft. Die unabhängige Probe zählt alle 512 Dreierfolgen unter sämtlichen 168 invertierbaren 3×3-Matrizen: jede besitzt genau einen kanonischen Folgevertreter; die allgemeine Normalform folgt aus Basisergänzung.

### 6.3 Ergebnis

**Nachgerechnet.** An jedem der vier Repräsentanten (Familien 124–127) hat der universelle Rangpreis rem=2. Die vollständige Formraumrechnung macht daraus RP-strikt mit aktivem rem=0. Der beschriebene gemeinsame Referenztest prüft je 172 341 Knoten, mit 2 445 749 Direktheitsverletzungen, 19 866 013 Rang-/Kapazitätsverletzungen und 80 041 Zielpreisverwerfungen; null Endblätter. (Die internen Zähler sind keine disjunkten Fallzahlen.) Die in der Programmschnittstelle gesetzte Sicherheitsgrenze von zwei Millionen Knoten pro Modell wird nicht erreicht. Bei Erreichen würde LIMIT statt OUT ausgegeben; die Referenzprüfung würde fehlschlagen. Es wird kein Baum mit Grenzüberschreitung als ausgeschlossen gewertet.

Damit fallen alle vier Repräsentanten und über §5 alle 24 Modelle dieser Tafel. Die bisher unbekannte zusätzliche Zeile ist nicht konstruiert worden. Ihre gesamte Wirkung auf die χ=1-Relationen wurde als binäre Einbit-Wahl mit gemeinsamem g* überdeckt, einschließlich des Falls, dass kein gewählter χ=1-Relationsvektor sie repräsentiert.

## 7. Vollständige Modelltafel

**Nachgerechnet.** Für die zwölf σ=0-Modelle siehe §2, für die 24 B*=27-Modelle KS aus §3, für die sechs c=4-Modelle Formraumtest §4 und für die letzten 24 c=3-Modelle §6 mit §5. Jede der folgenden 66 Modellzeilen ist ausgeschlossen, relativ zu den Eingängen §0.

| σ | B* | T | Familie | p-Vektor | Ausschluss über |
|---:|---:|---|---:|---|---|
| 0 | 26 | (8800,1024,32768) | 126 | (6,2,5) | §2 |
| 0 | 26 | (8800,1024,32768) | 130 | (6,3,4) | §2 |
| 0 | 26 | (8800,1024,32768) | 28 | (2,3,4) | §2 |
| 0 | 26 | (8800,1024,32768) | 40 | (2,6,1) | §2 |
| 0 | 26 | (8800,1024,32768) | 53 | (3,2,5) | §2 |
| 0 | 26 | (8800,1024,32768) | 64 | (3,6,1) | §2 |
| 0 | 27 | (32,1024,32768) | 125 | (6,2,3) | §2 |
| 0 | 27 | (32,1024,32768) | 129 | (6,3,2) | §2 |
| 0 | 27 | (32,1024,32768) | 30 | (2,3,6) | §2 |
| 0 | 27 | (32,1024,32768) | 41 | (2,6,3) | §2 |
| 0 | 27 | (32,1024,32768) | 54 | (3,2,6) | §2 |
| 0 | 27 | (32,1024,32768) | 65 | (3,6,2) | §2 |
| 1 | 28 | (32,1024,65536) | 10 | (2,6) | §4/5 |
| 1 | 28 | (32,1024,65536) | 13 | (3,2) | §4/5 |
| 1 | 28 | (32,1024,65536) | 16 | (3,6) | §4/5 |
| 1 | 28 | (32,1024,65536) | 31 | (6,2) | §4/5 |
| 1 | 28 | (32,1024,65536) | 32 | (6,3) | §4/5 |
| 1 | 28 | (32,1024,65536) | 7 | (2,3) | §4/5 |
| 1 | 27 | (8,5152,32768) | 120 | (6,1,2) | §3 |
| 1 | 27 | (8,5152,32768) | 121 | (6,1,3) | §3 |
| 1 | 27 | (8,5152,32768) | 122 | (6,1,4) | §3 |
| 1 | 27 | (8,5152,32768) | 123 | (6,1,5) | §3 |
| 1 | 27 | (8,5152,32768) | 140 | (6,7,2) | §3 |
| 1 | 27 | (8,5152,32768) | 141 | (6,7,3) | §3 |
| 1 | 27 | (8,5152,32768) | 142 | (6,7,4) | §3 |
| 1 | 27 | (8,5152,32768) | 143 | (6,7,5) | §3 |
| 1 | 27 | (8,5152,32768) | 36 | (2,5,1) | §3 |
| 1 | 27 | (8,5152,32768) | 37 | (2,5,3) | §3 |
| 1 | 27 | (8,5152,32768) | 38 | (2,5,4) | §3 |
| 1 | 27 | (8,5152,32768) | 39 | (2,5,6) | §3 |
| 1 | 27 | (8,5152,32768) | 44 | (2,7,1) | §3 |
| 1 | 27 | (8,5152,32768) | 45 | (2,7,3) | §3 |
| 1 | 27 | (8,5152,32768) | 46 | (2,7,4) | §3 |
| 1 | 27 | (8,5152,32768) | 47 | (2,7,6) | §3 |
| 1 | 27 | (8,5152,32768) | 56 | (3,4,1) | §3 |
| 1 | 27 | (8,5152,32768) | 57 | (3,4,2) | §3 |
| 1 | 27 | (8,5152,32768) | 58 | (3,4,5) | §3 |
| 1 | 27 | (8,5152,32768) | 59 | (3,4,6) | §3 |
| 1 | 27 | (8,5152,32768) | 68 | (3,7,1) | §3 |
| 1 | 27 | (8,5152,32768) | 69 | (3,7,2) | §3 |
| 1 | 27 | (8,5152,32768) | 70 | (3,7,5) | §3 |
| 1 | 27 | (8,5152,32768) | 71 | (3,7,6) | §3 |
| 1 | 28 | (16,512,32768) | 124 | (6,2,1) | §6/5 |
| 1 | 28 | (16,512,32768) | 125 | (6,2,3) | §6/5 |
| 1 | 28 | (16,512,32768) | 126 | (6,2,5) | §6/5 |
| 1 | 28 | (16,512,32768) | 127 | (6,2,7) | §6/5 |
| 1 | 28 | (16,512,32768) | 128 | (6,3,1) | §6/5 |
| 1 | 28 | (16,512,32768) | 129 | (6,3,2) | §6/5 |
| 1 | 28 | (16,512,32768) | 130 | (6,3,4) | §6/5 |
| 1 | 28 | (16,512,32768) | 131 | (6,3,7) | §6/5 |
| 1 | 28 | (16,512,32768) | 28 | (2,3,4) | §6/5 |
| 1 | 28 | (16,512,32768) | 29 | (2,3,5) | §6/5 |
| 1 | 28 | (16,512,32768) | 30 | (2,3,6) | §6/5 |
| 1 | 28 | (16,512,32768) | 31 | (2,3,7) | §6/5 |
| 1 | 28 | (16,512,32768) | 40 | (2,6,1) | §6/5 |
| 1 | 28 | (16,512,32768) | 41 | (2,6,3) | §6/5 |
| 1 | 28 | (16,512,32768) | 42 | (2,6,5) | §6/5 |
| 1 | 28 | (16,512,32768) | 43 | (2,6,7) | §6/5 |
| 1 | 28 | (16,512,32768) | 52 | (3,2,4) | §6/5 |
| 1 | 28 | (16,512,32768) | 53 | (3,2,5) | §6/5 |
| 1 | 28 | (16,512,32768) | 54 | (3,2,6) | §6/5 |
| 1 | 28 | (16,512,32768) | 55 | (3,2,7) | §6/5 |
| 1 | 28 | (16,512,32768) | 64 | (3,6,1) | §6/5 |
| 1 | 28 | (16,512,32768) | 65 | (3,6,2) | §6/5 |
| 1 | 28 | (16,512,32768) | 66 | (3,6,4) | §6/5 |
| 1 | 28 | (16,512,32768) | 67 | (3,6,7) | §6/5 |

## 8. Prüfer und Gegenproben

**Nachgerechnet.** Der ZIP-Prüfer enthält:

- `src/u3.cpp`: Volltest der 12 σ=0-Modelle; Formgenerator und Rangvorfilter aus Fables/Opus' Registern und dem früheren QP-Prüfer adaptiert, Drei-Referenzschluss neu.
- `src/p2.cpp`: neuer vollständiger Kodimension-zwei-Generator (§4.2), kompakter Rangtest (§4.3); die geprüften Repräsentanten und die genauen Ranghistogramme stehen in der Referenz.
- `src/rank1.cpp`: der Schluss mit zwei normalen und einer optionalen zusätzlichen Referenz (§6), die neue straffe Rangprüfung bei unbekanntem P und die GL₃-Normalisierung.
- `check/raw.py`: voneinander unabhängige Rohberechnung von KS mit expliziten η-Typformeln und 2¹² Teilmengen je B*=27-Modell.
- `check/independent12.py`: fünf unabhängige Rohrechnungen, Fables Formwerte nachgerechnet; anderer Code als der C++-Typgenerator.
- `check/normalform.py`: vollständige Gleichheit der rohen Ω-Typmengen für die inneren Symmetrien der 30 B*=28-Modelle, unabhängige **Zählung** der Anzahl der Formraumeinträge. Für die Zählung braucht man keine eingebetteten h_j: Der Rang der lokalen h_j ist r_p minus die Dimension der beiden Relationszeilen, die ganz im lokalen Koordinatenblock liegen. Für eine Extra-Richtung gibt es 2^{r_p} Möglichkeiten bei bereits vollem Rang, 2^{r_p−1} bei genau einer fehlenden Dimension, sonst null. Multiplikation über die vier Extra-Punkte und die zulässigen Einbettungsmuster reproduziert 283 721 und 3 543 099 Einträge. Zusätzlich die erwähnte 512-Folgen/168-Transformatoren-Probe.
- `check/p2check.py`: unabhängige Rohrechnung aller 14 exportierten Stichproben, mindestens eine je (D,S,S_cap)-Kategorie und Repräsentant. Hier wird P von den konkreten sieben Labelkernmasken aufgespannt. Es werden E₀⁰, der Schnitt mit P³, S direkt durch Elimination mit Payload und W₀ als Zielkern gerechnet, also ohne die kompakte Rangformel des Hauptprogramms. Alle 14 Stichproben stimmen.
- `ref/`: Eingangsregister, vollständige Einzelentscheidungen der 67 686 Paarreste, Ranghistogramme, Referenzdateien, SHA256-Prüfsummen der gelesenen Dateien. Keine fremden Prosa-Berichte, keine Kopie von CLAUDE.md. Der Prüfer hat keine Zufalls- oder Solver-Aufrufe.

**Gegenprobe A (absichtlich falsch, nachgerechnet):** KS-Ranggrenze3 aufheben. Im Modell T=(8,5152,32768), Familie120, kommen 96 Teilmengen wieder durch; alle besitzen kombinierten Rang4. Der falsche Test wird mit Code7 zurückgewiesen.

**Gegenprobe B (absichtlich falsch, nachgerechnet):** R₃ mit Schwelle44 statt45. Ein c=4-Rohmodell mit D=30, S=14 würde bestehen, obwohl seine korrekte Zielpreisbilanz 44<45 lautet. Direkte unabhängige Rohrechnung des exportierten Kernmaskenmodells erkennt die falsche Bedingung, Code7. Beide falschen Tests müssen beim Gesamtprüfer genau diesen Fehlercode liefern, während der Gesamtprüfer Code0 liefert. Die übrigen unabhängigen Nachrechnungen sind zusätzliche Kontrollen.

**Beleggrenze:** Die 66er-Eingangsliste und die Symmetrien des σ=0-Formregisters sind aus Fable/Opus übernommen bzw. gegen deren Register abgeglichen. Der neue Formpaar-Generator, die kleine Kombinationssignatur, RP-strikt und der Schlusstest sind hier ausgeschrieben und gerechnet. Die Stichproben sind keine unabhängige Vollaufzählung des gesamten 66er-DFS. Es liegt keine Lean-Übertragung vor.

## 9. Folgerung für das Profil und Abbruch

**Hergeleitet, relativ zu den Eingängen:** Von den 228 Ausgangsmodellen bei u=3, dim K₀=1 hat Fable 162 ausgeschlossen (übernommen); die verbleibenden 66 fallen hier. Damit ist der **reine Graphpaarzweig** 15.10 (3,2,1) für dim K₀=1 unter diesen Eingängen ausgeschlossen. Es ist keine Aussage über den ε=2-Zweig 15.10 (3,1,2), den Fall dim K₀=2 oder3 oder u=4. Der Auftrag ist damit ausgeschöpft. 

**Vermutet (kein zusätzlicher Angriff):** Die Normalform in §4.2 verallgemeinert die Hyperflächenformel: Bei reiner Kodimension d und gemeinsamem I ist der Relationsraum der lokalen Koeffizientenzeilen genau d-dimensional und durch die d Zeilen der lokalen Bildvektoren bestimmt. Daher wäre für kleine d und kleinen I eine entsprechend kompakte Enumeration möglich. Die Kodimension-zwei-Rechnung hier benutzt jedoch die konkreten Extra-Fasern und die konkrete Gruppenwirkung; sie kann nicht ohne deren Prüfung auf u=4 oder ε>0 übertragen werden.

## 10. Abschließender vollständiger Referenzlauf

**Nachgerechnet:** Der abschließende Lauf des POSIX-`run.sh` (aus /tmp, zwei CPU-Kerne, mit PYTHONSAFEPATH=1) dauerte **294 Sekunden = 4 min 54 s**, Rückgabecode **0**. Die beiden absichtlich verfälschten Bedingungen wurden jeweils mit Code7 erkannt, alle Referenzvergleiche stimmten. Damit ist die Grenze von 30 Minuten deutlich eingehalten. 

```text
exit=0 wall_seconds=294
[1] build
[2] all twelve sigma=0 models, exact DFS (two processes)
67686 pairs, zero open, zero leaves
[3] exact B*=27 signature test, all 24
[4] all B*=28 representatives: codimension-two normal form and strict reference test (two processes)
M 28 4 10 2 6 | 32 1024 65536 | total 283721 pass 0 localfail 16678 | 29/14/14:2250 30/14/14:281471
M 28 3 124 6 2 1 | 16 512 32768 | total 3543099 pass 3524883 localfail 135109 | 29/14/15:18198 29/15/15:18 30/15/15:3524883
M 28 3 125 6 2 3 | 16 512 32768 | total 3543099 pass 3524883 localfail 135109 | 29/14/15:18198 29/15/15:18 30/15/15:3524883
M 28 3 126 6 2 5 | 16 512 32768 | total 3543099 pass 3524883 localfail 135109 | 29/14/15:18198 29/15/15:18 30/15/15:3524883
M 28 3 127 6 2 7 | 16 512 32768 | total 3543099 pass 3524883 localfail 135109 | 29/14/15:18198 29/15/15:18 30/15/15:3524883
28 3 124 6 2 1 | 16 512 32768 | universal_rem 2 active_rem 0 S 17 DYW 30 chi 7 | OUT 172341 0 2445749 19866013 80041
28 3 125 6 2 3 | 16 512 32768 | universal_rem 2 active_rem 0 S 17 DYW 30 chi 7 | OUT 172341 0 2445749 19866013 80041
28 3 126 6 2 5 | 16 512 32768 | universal_rem 2 active_rem 0 S 17 DYW 30 chi 7 | OUT 172341 0 2445749 19866013 80041
28 3 127 6 2 7 | 16 512 32768 | universal_rem 2 active_rem 0 S 17 DYW 30 chi 7 | OUT 172341 0 2445749 19866013 80041
[5] independent normal-form count and all thirty raw symmetry matches
count 4 10 283721 16678 patterns 29442
count 3 124 3543099 135109 patterns 322609
GL3 normalisation control: 512 sequences, 168 maps, unique representative
[6] independent raw rank calculations for P2 and five u3 samples
c 3 family 126 slack 1 chi 9 S 16 rem 0 Qrank 12 relax 0 global 0 OUT nodes 712 leaves 0
c 3 family 125 slack 1 chi 9 S 17 rem 1 Qrank 12 relax 0 global 0 OUT nodes 888 leaves 0
c 3 family 125 slack 1 chi 11 S 16 rem 0 Qrank 11 relax 0 global 0 OUT nodes 541 leaves 0
c 3 family 125 slack 0 chi 10 S 17 rem 1 Qrank 12 relax 0 global 0 OUT nodes 297 leaves 0
c 3 family 125 slack 0 chi 9 S 16 rem 0 Qrank 12 relax 0 global 0 OUT nodes 62 leaves 0
[7] deliberately false combined signature rank: expected code 7
27 3 120 6 1 2 [8, 5152, 32768] types 12 sigmax 4 targetneed 5 good 96 {4: 96}
[8] deliberately false rank threshold 44: expected code 7
P2 raw 4 10 30 14 14 rem -1
wrong threshold 44 allows 44
12 sigma=0 models; 67686 exact rest-pair exclusions
24 sigma=1 B*=27 models; 30 sigma=1 B*=28 models via 5 representatives
66/66 models; no remaining model under inputs
all comparisons passed
```
