Außerhalb der Stufen, ungeprüft, kein Status.

# C38 — Unabhängige Lesung des Hebels für N₂ = 2 und N₂ = 1

## §0 Lesestand und Ergebnis

**übernommen (Quelle).** Repo `Justus42/matmul-rank-n2m`, `main`, am 5.12.2026 abgefragter [Main-Commit `a15f2f647899830daf81546d7dc6dcef95cb4274`](https://github.com/Justus42/matmul-rank-n2m/tree/a15f2f647899830daf81546d7dc6dcef95cb4274/erkundung/steigung-150-31/quadratisch); gelesen wurden an diesem festen SHA die Erkundung `claudecode-char2-r0-sieben-hebel.md` (H), A3 `antigravity-char2-r0-sieben-3.md` §§0, 1.1, 4–5, die einschlägigen Eingänge aus A1 `antigravity-char2-r0-sieben.md` §§1–4 und Korollar 5a, A2 `antigravity-char2-r0-sieben-2.md` §§2.1–2.2, 3.2 und 5, der Bauplan §§1.1–1.5, A8 `claudecode-char2-r0-sieben-8.md` §§3.1–3.3 und 8.4 sowie Ausschnitte der beiden zugelassenen Python-Dateien. Die ausgeschlossenen Dateien wurden nicht geöffnet; keine Repo-Änderung, kein Lean.

**hergeleitet (Prosa).** Satz 11 einschließlich der Konstantenfreiheit, die gewichteten Leitteile und H4 tragen nach meiner Rechnung unter den angegebenen Eingängen; die drei Kernzahlen und die nachgerechneten Tabellenzeilen stimmen. Die Aussagen über exakte statt minimale Ordnungen in H §1.3 sind zu korrigieren, und aus `r_λ = 3` lässt sich zusätzlich `det(a,b) ≠ 0` in `q` herleiten.

**offen.** Der entscheidende Vorbehalt ist weiterhin das Vorliegen nichtnulliger, teilerfremder Polynome; der kollineare Büschelzweig lässt sich auf eine invariante Faserrichtung zurückführen, und der Originallauf wurde durch SHA-256 der GitHub-Bytes ersetzt.

## §1 Punkt 1 — Satz 11 (A3 §1.1)

### 1.1 Die Eingänge

**übernommen (Quelle).** Rahmen A1 §1.1, insbesondere `dim W = 17`, `dim W_even = 8`, `rk M = 10`, `L = MT`, `N = MS₀`, `ker L = W_even`, `[T,A_i]=[S₀,A_i]=0`, `T_P ≠ 0`, `T|_{H_Y·P₁}` injektiv, `T(J₀) ⊆ H_Y·P₁` und `π(J)|_Ω ⊆ J|_Ω`. Dies sind die R-/V-Eingänge des Auftrags, nicht hier neu aus den Brent-Gleichungen hergeleitet.

**hergeleitet (Prosa).** Satz 5, für die beiden verlangten N₂: Aus `T(W_even) ⊆ ker M` folgt `dim ker T ≥ 8−7=1`. Ferner liegt `ker T ⊆ W_even`, und jede eindimensionale Faser ist wegen `T_P ≠ 0` invertibel; auf einer zweidimensionalen Faser kann der Kern höchstens eindimensional sein. Für N₂=1 ergibt das sofort die Gleichheit. Für N₂=2 würde ein größerer Kern zwei verschiedene Trägerpunkte `p₁*,p₂*` liefern; ich habe dafür den Mechanismus aus A1 Satz 5 in der korrigierten Fassung A2 §2.2 nachgerechnet.

**hergeleitet (Prosa).** Bezeichne die beiden entsprechenden Vektorprodukte mit `Q=P×E₂P`, `Q̃=P×E₁P` und die Kubik mit `C=det(P,E₁P,E₂P)`. Aus den teilerfremden Paaren in A1 Hilfssatz 0c und den verschiedenen Einzelträgern folgt `C≠0`: andernfalls wären die beiden Paare proportional und damit die beiden Trägerelemente proportional. Die drei Normalformen aus A2 Satz 7 haben jeweils `gcd(Q_i)=1`. Die Kodimension in A1 Satz 5(2) habe ich unabhängig mittels GF(2)-Elimination der Monomkoeffizienten nachgerechnet: für `I=(XY,YZ,XZ)`, `(XY,YZ,X²)` und `(Y²,XY,ZY+X²)` jeweils Rang 7 der 9 Spalten `Q_i·P₁` und Rang 19 der 36 Spalten `Q_i Q_j·P₂` (`i≤j`); im Diagonalfall sind die von null verschiedenen Eigenwertdifferenzen nur Skalierungen der Monomgeneratoren. Also gilt für den dortigen Raum `K`:

    dim K ≥ 17 − (19−7) = 5.                                  (38.1)

**hergeleitet (Prosa).** Der Kongruenzschluss für jedes `f∈K` ist korrekt: aus `C | f·Q^[2]` und `Q×Q̃=C P` folgt `C | Q_i²(f·Q̃^[2])` für alle i, daher wegen `gcd(Q_i)=1` auch `C | f·Q̃^[2]`, einschließlich mehrfacher Faktoren von C (je irreduziblem Faktor eine nicht durch ihn teilbare Komponente wählen). Auf jeder eindimensionalen Faser außerhalb der gemeinsamen Eigenpunkte verschwindet K damit; an den beiden zweidimensionalen Trägerpunkten liefert jeweils das nichtnullige andere Vektorprodukt eine nichttriviale lineare Gleichung. Gemeinsame Eigenpunkte in `P_Y` gibt es höchstens zwei, weil `p₁*` zwar Eigenpunkt von E₂, aber nicht von E₁ ist; bei N₂=2 sind diese gemeinsamen Eigenpunkte sämtlich eindimensionale Fasern. Somit hat die Gesamtauswertung von K Rang höchstens `1+1+2=4`, im Gegensatz zu (38.1) und der Injektivität der Auswertung modulo R. Die Behauptung in A1 Satz 5(3), K verschwinde auf sämtlichen eindimensionalen Fasern, wäre allein nicht hinreichend begründet; A2 §2.2 berücksichtigt gerade die fehlenden gemeinsamen Eigenpunkte und trägt hier. Folglich ist der in Satz 11 benutzte Eingang `dim ker T=1` für beide N₂ nachgerechnet.

**hergeleitet (Prosa).** Korollar 5a: `ψ=χM` ist von null verschieden wegen `rk M=10`; auf jeder Faser `P≠p*` gilt wegen der Invertibilität `M(W_P)=MT(W_P)=L(W_P)⊆ker χ`. Auf `p*` annulliert ψ das Bild von `T_{p*}` ebenfalls wegen `χMT=0`. Weil S₀ fasertreu ist, ist auch `χN=ψS₀` auf `p*` getragen (es muss nicht gesondert als von null verschieden verlangt werden). In der ursprünglichen affinen Karte `p*=(0,0)` folgt

    χN(A_i h)=0,    χM(A_i j)=0    (h∈H_Y, j∈H_Y·P₁).        (38.2)

**hergeleitet (Prosa).** Der zweite Teil von (38.2) gibt `χ·a_i^Ω∈(J|_Ω)^⊥`. Für Satz 10(2) normiere χ wie in A2 §5 durch `χ(λ c₁ c₂ Δ)=1`. Punktweise auf Ω gilt aus `b_i=a_i b₀+c_i`, `h₀=a₁²h₁₁+a₂²h₂₂` und den Ausdrücken der h aus A1 §1.1

    b₀h₀ + a₁b₁h₁₁ + a₂b₂h₂₂ = λ c₁ c₂ Δ.                 (38.3)

**hergeleitet (Prosa).** Die letzten beiden Summanden werden von χ annulliert, da `b_i h∈π(J)|_Ω⊆J|_Ω`. Für `ψ_b=(χ·b₀^Ω)M` folgt damit `ψ_b(h₀)=1`, und `ψ_b(A_i h)=χ(a_i b₀h)=0` aus derselben Inklusion. Auf `J₀⊆ker M` ist ψ_b null. Weil `dim J₀=2` und `J₀|_{p*}⊆im(T_{p*})` von Dimension höchstens 1 ist, gibt es ein `0≠j*∈J₀` mit `j*|_{p*}=0`; die behauptete exakte Dimension 1 aus A2 Satz 8(2) wird hierfür nicht einmal benötigt. Schreibt man `j*=α₀h₀+α₁h₁₁+α₂h₂₂+A₁u₁+A₂u₂`, dann liefert die Faser `α₁=α₂=0` (h₀ verschwindet dort), und ψ_b liefert `α₀=0`. Die punktweisen Ω-Identitäten für `Δu_i` folgen durch Multiplizieren der Gleichungen `a₁u₁+a₂u₂=0`, `c₁u₁+c₂u₂=L(j*)` ohne Division durch Δ; auch Δ=0 verursacht keine Ausnahme. Damit trägt der benötigte Teil von Satz 10(2).

### 1.2 Konstantenfreiheit von T(j*)

**hergeleitet (Prosa).** Für ein beliebiges Urbild v² von j* unter `T:U₀→J₀` liegt `v²|_{p*}∈ker T_{p*}=⟨w*|_{p*}⟩`. Subtraktion (gleich Addition) des entsprechenden Vielfachen von `w*∈U₀∩ker T` normiert es eindeutig zu `v²|_{p*}=0`. Für j* gilt nach A1 Hilfssatz 0b:

    N(j*) = b₀(b₁u₁+b₂u₂)
           = b₀²(a₁u₁+a₂u₂)+b₀(c₁u₁+c₂u₂)
           = b₀ L(j*),                                      (38.4)

**hergeleitet (Prosa).** wobei die erste Klammer wegen `M(j*)=0` verschwindet und sämtliche Ω-Restriktionen in (38.4) unterdrückt sind. Aus (38.2) folgt `χ(b₀L(j*))=0`. Nach R5 schreibe `T(j*)=w₀+A₁w₁+A₂w₂`, und nach der Injektivität auf `H_Y·P₁` ist dieser Vektor nichtnullig. Fasertreue von T gibt `w₀|_{p*}=0`, also `w₀=c₀h₀`; mit Satz 10(2) und (38.4) erhält man

    c₀ = ψ_b(T(j*)) = χ(b₀M(T(j*))) = χ(b₀L(j*)) = 0.        (38.5)

**hergeleitet (Prosa).** Somit gilt exakt die Aussage A3 Satz 11(1), nicht bloß eine Konstantenfreiheit modulo einem Faserkernelement; auch die abschließende Ω-Gleichung folgt direkt aus `MT=L`.

### 1.3 Grad-5-Gleichungen

**hergeleitet (Prosa).** Die Zuordnung A3 §0.2 ist korrekt: für `R=c·Q*` und Linearform `ℓ` entspricht `ℓ(A)² h_R` der Matrix `D=c^[2]ℓ^[2]ᵀ`, also `E=cℓᵀ` und der Kubik `ℓR`. Auf S ist die h-Auswertungsrichtung proportional zu `(Q*)^[2]`, daher mit einem festen Nichtnullfaktor κ_P die Auswertung `h_R|_P=κ_P R(P)²`, `w|_P=κ_P C_w(P)²`. Ich arbeite zunächst in der ursprünglichen affinen Karte H=1 (H ist das alte Z) mit `ℓ₀=H`, `ℓ₁,ℓ₂` durch p*; nach einem projektiven Normalformwechsel bleibt H die ursprüngliche homogenisierende Form und nicht notwendig die neue Koordinate Z.

**hergeleitet (Prosa).** In der eindimensionalen Faser P∈S sei T der Skalar t; aus `Tv¹=j¹`, `Tv²=j*`, `Tj*=A₁w₁+A₂w₂` ergeben sich durch Wahl eines beliebigen gemeinsamen Fasermaßstabs

    j¹ v² + j* v¹ = 0,       (j*)² + v² T(j*) = 0.           (38.6)

**hergeleitet (Prosa).** Schreibe `C_k^i=C_{(ℓ_k/H)(A)v^i}` und die Quadriken U_k,R_k,W_k wie in H mit `R₀=W₀=0`. Es gilt `(C_k^i(P))²=ℓ_k(P)(C_0^i(P))²` in H=1. Nach Division von (38.6) durch κ_P² und Ausnutzen von `(x+y)²=x²+y²` sind die beiden linken Seiten die Quadrate der folgenden Ausdrücke:

    Ψ₁ = Σ_{k=0}² U_k C_k^(2) + Σ_{k=1}² R_k C_k^(1),
    Ψ₂ = Σ_{k=1}² ℓ_k R_k² + Σ_{k=1}² W_k C_k^(2).         (38.7)

**hergeleitet (Prosa).** Hier bezeichnet der obere Index `(i)` die Richtung, nur `R_k²` ist ein Quadrat. Die injektive Frobeniusabbildung liefert `Ψ₁(P)=Ψ₂(P)=0`; homogen haben beide Ausdrücke Grad 5 (falls nichtnullig) und gehören zu `(I*²)_5`. Es ist keine Division durch t nötig. Ergebnis Punkt 1: nachgerechnet, Satz 11 trägt; Nichtnulligkeit oder Teilerfremdheit ist keine Folgerung von Satz 11.

## §2 Punkt 2 — Leitteile, Frobenius und Zusatzordnung

### 2.1 Die Abbildung ι_e

**hergeleitet (Prosa).** Sei K der algebraische Abschluss von F; alle Wurzelziehungen erfolgen in K, dessen Frobenius ein Automorphismus ist. Dimensions-, Kern- und Injektivitätsaussagen des F-Rahmens bleiben bei dieser Skalarenweiterung erhalten. Bei einem Eigenpunkt e mit Repräsentant ê liefert der gewichtete Teil kleinsten möglichen Gewichts b(e) der Quadrik `c·Q*` eine lineare Abbildung ι_e; in den drei Normalformen ist der Kern genau Kê:

| Normalform/Punkt | b(e) | nachgerechneter Teil (geeignete Karte) |
|---|---:|---|
| diag, e=[1:0:0] | 1 | `λ c₁Y+c₂X` mit `λ≠0,1` |
| jordan₂₊₁, s=[0:0:1] | 1 | `(c₀+c₁)X+c₁Z` in Y=1 |
| jordan₂₊₁, J=[1:0:0] | 2 | `c₁Y+c₂X²` in Z=1 |
| jordan₃, J=[1:0:0] | 3 | `c₁X³+c₂T` in Z=1, `T=Y+X²` |

**hergeleitet (Prosa).** Die beiden anderen Diagonalpunkte folgen durch Vertauschung der Koordinaten und nichtnullige Eigenwertdifferenzen. Für jordan₃ ist `Q*=(Y²,XY,ZY+X²)`, also nach Substitution `Y=T+X²` der erste Eintrag von Gewicht mindestens 4, der zweite mit Leitteil X³ und der dritte T. Das rechtfertigt alle drei Gewichte unabhängig. Da bei einer Kubik `(E_wP)·Q*` der variable Anteil von `E_wP` mindestens Gewicht 1 hat, gilt

    [c·Q*]_{b(e)}=ι_e(c mod ê),
    [C_w]_{b(e)}=ι_e(E_w ê mod ê),
    ker ι_e=0 auf K³/Kê.                                    (38.8)

**hergeleitet (Prosa).** Der Wertebereich in (38.8) ist ein zweidimensionaler Raum; im gewichteten Fall ist er nicht der gesamte Raum sämtlicher Formen des Gewichts b(e), sondern der von den angegebenen zwei Formen erzeugte. Das genügt. Wechsel zwischen der Karte H=1 für tatsächliche Fasern und der Normalformkarte multiplizieren die homogenen Auswertungen mit den passenden Einheiten; bei Q1–Q4 wird ein und derselbe Repräsentant in H=1 benutzt, und ι wird entsprechend definiert.

### 2.2 T′ und Q1–Q4

**hergeleitet (Prosa).** An q∈P₂\{p*} ist die Auswertung der drei h surjektiv mit der einzigen Relation `q^[2]`; daher ist die Abbildung `f_q:K³/Kq→W_q`, `x↦Σ_i x_i² h_i|_q`, additiv, Frobenius-semilinear und bijektiv. Damit ist die wohldefinierte Fassung von T′ (H §1.2 schreibt die Identifikation implizit)

    T′ = f_q⁻¹ T_q f_q,
    T′(αx+βy)=αT′x+βT′y.                                   (38.9)

**hergeleitet (Prosa).** Die zweite Gleichung folgt aus `f_q(αx)=α² f_q(x)` und der Linearität von T_q. Auch T′ ist invertibel nach Satz 5. In den Matrizenrepräsentanten für W_even unterscheiden sich Repräsentanten nur um skalare Identität; am Eigenpunkt liefert außerdem E* einen Vielfachen von q, sodass die Modulo-q-Klassen unabhängig davon sind. Setze `a=E_{v¹}q mod q`, `b=E_{v²}q mod q`, `s_k=√ℓ_k(q)` bei H(q)=1. Die Auswertung eines h_R ist `f_q(c_R)`; die Auswertung `(ℓ_k/H)(A)v^i` ist `s_k² v^i|_q`. Nach Anwendung von f_q⁻¹ auf die drei Vektorgleichungen erhält man genau

    Σ_{k=0}² s_k c_{U_k} = T′a,
    Σ_{k=1}² s_k c_{R_k} = T′b,
    Σ_{k=1}² s_k c_{W_k} = T′²b,
    E_{(ℓ_k/H)(A)v¹}q ≡ s_k a,
    E_{(ℓ_k/H)(A)v²}q ≡ s_k b                    (mod Kq).  (38.10)

**hergeleitet (Prosa).** Insbesondere ist s₀=1, wenn ℓ₀=H. Ein allgemeines ℓ₀ mit ℓ₀(q)≠0 kann entsprechend normiert werden; die Division durch H in den Operatoren bleibt wesentlich. T′ ist nicht bloß eine additive oder semilineare Abbildung: zwei entgegengesetzte Frobeniusverdrehungen heben sich auf. Q1–Q4 stimmen einschließlich der Wurzelfaktoren; kein unzulässiger Wurzelzug in einem möglicherweise nicht perfekten F wird benötigt.

**hergeleitet (Prosa).** Zusatzbefund aus A2 Satz 8 (`r_λ=3`): Die Auswertung von H₇=U₀·P₁ auf q hat Rang 2, nicht nur ≥1. Denn wäre ihr Rang 1, so gäbe es ein nichtnulliges Funktional f auf W_q, das H₇ annulliert; die Surjektivität der Auswertung von W_even und die Kodimension 1 von H₇ erzwingen `λ=c f∘ev_q` für die H₇ definierende Linearform λ. Auf den drei Kopien `H_Y,A₁²H_Y,A₂²H_Y` folgt dann `λ₁=x_q² λ₀`, `λ₂=y_q² λ₀`, im Widerspruch zu `r_λ=3`. Da w* außerhalb p* verschwindet und A_i auf q skalar wirken, erzeugen v¹,v² die Auswertung von H₇; somit

    W_q=⟨v¹|_q,v²|_q⟩,       Δ_ab:=det(a,b)≠0.             (38.11)

**hergeleitet (Prosa).** Präzisierung/Fehler in H §1.3: Für U_k,R_k,W_k ist stets nur `ord_q≥b(q)` gesichert, nicht die dort formulierte Gleichheit für jedes einzelne Polynom; ein Koeffizientenvektor kann in Kq liegen oder null sein. Ebenso haben die Kubiken `ord_q≥b(q)` mit Leitteil `s_kι(a)` bzw. `s_kι(b)`; bei `s_k=0` ist die Ordnung mindestens b(q)+1. An p* sind für Quadriken keine positiven Einzelordnungen allein aus der Fasergleichung gesichert (Ordnung 0 ist eine untere Schranke); für die Kubiken gelten die angegebenen Verschwindungen aus der Normierung von v² und ℓ₁(p*)=ℓ₂(p*)=0. Die Nichtnulligkeit von C_0^(1)(p*) bei ℓ₀=H folgt zusätzlich aus A2 Satz 8(2): v¹ und w* haben unabhängige Auswertungen auf W_{p*}, also ist det(p*,E_{v¹}p*,E*p*)≠0. Reparatur: sämtliche dortigen Gleichheiten durch untere Schranken ersetzen, sofern kein zusätzlicher Nichtnullbefund vorliegt; H §1.4 benutzt ohnehin nur solche Schranken.

### 2.3 Die alternierende Form und Ψ₊

**hergeleitet (Prosa).** Setze `ι=ι_q` und `B(x,y)=ι(T′x)ι(y)+ι(x)ι(T′y)`. B ist bilinear und alternierend in Charakteristik 2; nach Wahl einer Basis `(e₁,e₂)` des Quotienten gilt `B(x,y)=det(x,y)B₀`, wobei `B₀=B(e₁,e₂)`. Mit `(38.8)–(38.10)` erhält man am Gewicht 2b(q):

    [Ψ₁]_{2b}=ι(T′a)ι(b)+ι(T′b)ι(a)=B(a,b),
    [Ψ₂]_{2b}=ι(T′b)²+ι(T′²b)ι(b)=B(T′b,b).                (38.12)

**hergeleitet (Prosa).** Beim ersten Term von Ψ₂ ist ausdrücklich `Σ ℓ_k(q)ι(c_Rk)² = (Σ s_kι(c_Rk))²`; variable Anteile der ℓ_k haben höheres Gewicht. Damit fällt der Teil vom Gewicht 2b in

    Ψ₊=det(T′b,b) Ψ₁ + Δ_ab Ψ₂                             (38.13)

**hergeleitet (Prosa).** weg. Wegen (38.11) ist der Koeffizientenvektor von (38.13) niemals null in der tatsächlichen Konfiguration (anders als in einem Modell nur mit Q1–Q4). Die untere Schranke `ord_q Ψ₊≥2b(q)+1` ist korrekt, sofern Ψ₊ nicht das Nullpolynom ist; jede Ψ_i hat an allen anderen Eigenpunkten Ordnung ≥2b(e) und an p* Ordnung ≥1, unmittelbar aus (38.7). Die Tabelle H §1.4 folgt daraus.

**hergeleitet (Prosa).** Weitere Präzisierung: Für `T′=[[u,v],[w,z]]` und `f=ι(e₁),g=ι(e₂)` ist `B₀=v f²+(u+z)fg+w g²`. Die drei Produkte sind linear unabhängig, wie in den jeweiligen Normalformen an den zwei unabhängigen lokalen Variablen (bzw. X²,Y oder X³,T) ablesbar ist. Daher

    B₀=0  ⇔  T′ ist skalar.                                (38.14)

**hergeleitet (Prosa).** Ist T′ nicht skalar, so ist wegen (38.11) Ψ₁ sicher nichtnullig; der Kern der Leitteilabbildung auf dem formalen Koeffizientenraum ist die Gerade (38.13). Ist T′ skalar, so haben beide Ψ_i bereits die Zusatzordnung und man darf jedes nichtnullige von ihnen verwenden, auch wenn gerade die fest gewählte Kombination Ψ₊ verschwindet. Die Aussage in H §1.4, im Zweig Ψ₊≡0 bleibe nur 2b(q), ist deshalb nicht allgemein richtig; sie trifft den nichtskalaren Proportionalitätszweig. Ergebnis Punkt 2: nachgerechnet, zwei Präzisierungen und die stärkere Determinantenbedingung; kein Fehler in der eigentlichen Leitteilrechnung.

## §3 Punkt 3 — H4 an gewöhnlichen Eigenpunkten in P₁

**hergeleitet (Prosa).** In der gewöhnlichen Faser e ist die Auswertung ein nichtnulliges Funktional auf den quadrierten Koeffizienten mit Relation ê^[2]; seine Wurzelform `η(x)=n·x` auf `K³/Kê` ist linear und von null verschieden. Weil ι_e eine Bijektion auf den zweidimensionalen Raum der Linearteile ist, entspricht η genau einem nichtnulligen Tangentialvektor τ mit `ι_e(x)(τ)=η(x)` (die projektive Richtung ist unabhängig vom gewählten Maßstab). Die Behauptung aus A8 §8.4 wird hier nicht als allgemeines H4 vorausgesetzt, sondern nachgerechnet.

**hergeleitet (Prosa).** Setze `A=η(E_{v¹}ê)`, `B=η(E_{v²}ê)`; die Linearteile in Richtung τ der Kubiken zu F(A)v¹ bzw. F(A)v² sind `√F(e)·A` bzw. `√F(e)·B` (ursprüngliche Karte H(e)=1). Daher verschwindet der Grad-2-Teil jedes Minors M_x an τ, denn er lautet `√F(e)√G(e)(BA+BA)`. Bei den Φ lautet er `G(e)F(e)B²+F(e)G(e)B²` bzw. dasselbe mit A. Für die Ω-Kurven schreibe `σ=√t_e`; aus den Fasergleichungen folgen `Σ s_kη(c_Uk)=σA`, `Σ s_kη(c_Rk)=σB`, `Σ s_kη(c_Wk)=σ²B`. Damit lauten ihre Teile vom Grad 2 in Richtung τ

    σAB+σBA=0,           (σB)²+σ²B²=0.                    (38.15)

**hergeleitet (Prosa).** Dasselbe gilt für jede konstante Linearkombination der Ψ_i. Für zwei nichtnullige teilerfremde Kurven mit gewöhnlichen Ordnungen genau 2 gibt die gemeinsame Tangente nach Aufblasen einen gemeinsamen Punkt der strikten Transformierten über e, also `I_e≥2·2+1=5`. Hat eine Kurve höhere Ordnung, folgt sogar `I_e≥3·2=6` aus dem Produkt der Ordnungen. Somit gewinnt H4 für jedes betrachtete ungekürzte teilerfremde Paar mindestens 1. Es darf nicht ohne neue Rechnung auf bereits durch Geraden gekürzte Polynome übertragen werden; H §1.6 und Skript Teil C wenden H4 ausdrücklich nur in den nichtkollinearen Lagen an. Ergebnis Punkt 3: nachgerechnet, H4 trägt; der gewichtete Punkt J ist dadurch nicht erfasst.

## §4 Punkt 4 — Kernzahlen und ausgewählte Tabellenzeilen

**hergeleitet (Prosa).** Voraussetzung für alle folgenden Bézout-Rechnungen: beide eingesetzten Formen sind nichtnullig und die tatsächlich eingesetzten (gegebenenfalls gekürzten) Formen sind teilerfremd. Bei gewichteten Ordnungen a,b mit Gewichten (1,r) liefert der freie Rang-r-Übergang `K[[x,t]]→K[[u,v]], x↦u,t↦v^r` die gewöhnlichen Ordnungen a,b, während sich die Schnittlänge mit r multipliziert. Daher gilt auch für r=3, unabhängig von Separabilität:

    I_J ≥ ceil(ab/r),   r=2 oder 3.                         (38.16)

**hergeleitet (Prosa).** Für `M_q` verwende zwei unabhängige Linearformen durch q. Die vier Kubiken haben in q wegen Q4 und (38.8) Ordnung mindestens b(q)+1; in den übrigen Eigenpunkten mindestens b(e), und jeder Summand des Minors verschwindet in p* wegen v². Also `ord_q M_q≥2b(q)+2`. Dies und (38.12)–(38.13) liefern die Kernzahlen ohne Übernahme der Arithmetik des Originalskripts:

| Typ / Paar | Gradprodukt | lokale Untergrenzen | Rest |
|---|---:|---|---:|
| diag allgemein, M_q × Ψ₊ | 6·5=30 | 4·3, 2·2, 2·2, 1·1 | 30−21=9 |
| jordan₂₊₁, q=J allgemein, M_J × Ψ₊ | 6·5=30 | ceil(6·5/2)=15, 2·2, 1·1 | 30−20=10 |
| N₂=1 diag, Ψ₁ × Ψ₂ | 5·5=25 | 4+4+4+1 | 25−13=12 |
| N₂=1 jordan₂₊₁, Ψ₁ × Ψ₂ | 5·5=25 | ceil(4·4/2)+4+1=13 | 12 |
| N₂=1 jordan₃, Ψ₁ × Ψ₂ | 5·5=25 | ceil(6·6/3)+1=13 | 12 |

**hergeleitet (Prosa).** Die drei verlangten Kernzahlen und die beiden anderen N₂=1-Normalformen stimmen. Für die zusätzliche Zeile H §1.6 wähle ich bewusst den kollinearen Diagonalfall, um die Geradenbuchung zu prüfen, nicht bloß eine weitere ungekürzte Rechnung.

### 4.1 Zusätzliche Zeile aus §1.6: diag, p* auf L=qq₂

**hergeleitet (Prosa).** Jede Kubik zu einer Linearform F durch q für v² ist auf L null: auf L hat sie in q mindestens zwei Nullstellen mit Vielfachheit, in q₂ mindestens eine und in p* mindestens eine. Also teilt L den Minor M_q. Für Ψ₊ ergeben die drei Sonderpunkte auf L die Mindestzahl `3+2+1=6>5`, also `L|Ψ₊`. Der auf L verbuchte Anteil muss vom Restpaar getrennt werden: für `M_q/L` vom Grad 5 ergeben sich Ordnungen `(3,1,2,0)`, für `Ψ₊/L` vom Grad 4 `(2,1,2,0)` in der Reihenfolge q,q₂,q₃,p*. Jede Subtraktion ist zulässig, weil lokale Ordnung eines Produkts additiv ist. Damit

    |S\L| ≤ 5·4−(3·2+1·1+2·2+0)=9.                       (38.17)

**hergeleitet (Prosa).** Ohne Zusatzregel ist `|S∩L|≤4` für k=0,1 (ungünstigste Verteilung) und ≤3 für k=2, also sind die Gesamtwerte 13/13/12 und die Ränder gegen `12−k` gleich −1/−2/−2. Im Zweig, dass L nicht das ganze Ψ-Büschel teilt, ist `S∩L=∅`: jede nichtnullige Ψ_i|L hat bereits mindestens `2+2+1=5` Nullstellen mit Vielfachheit, und ein weiterer S-Punkt würde ihr identisches Verschwinden erzwingen. Es bleiben 9/9/9 und die Ränder +3/+2/+1. Das stimmt mit H §1.6 überein; das Paar ist nachgerechnet, eine vollständige Suche über alle alternativen Kandidaten wurde nicht durchgeführt.

**hergeleitet (Prosa).** Die in H §1.5 benutzten gewichteten Restriktionsschranken stimmen ebenfalls: für (1,2) auf X=0 bzw. Y=0 erhält man ceil(w/2) bzw. w, für (1,3) auf Y=0 ist T=X² und jedes Monom X^aT^b mit a+3b≥w hat a+2b≥w−floor(w/3). Das liefert die dortigen Summen 6 für Ψ₊ und 5 für Ψ_i in allen fünf kollinearen Lagen. Eine Transversale in der (1,3)-Karte liefert mindestens ceil(w/3), weil X,T beide mindestens einfach verschwinden.

### 4.2 Zusätzliche Zeile aus §3: N₂=1, jordan₂₊₁

**hergeleitet (Prosa).** Das Ausgangspaar Ψ₁,Ψ₂ hat an J gewichtete Ordnungen ≥4, an s gewöhnliche Ordnungen ≥2 und in p* jeweils ≥1; mithin bleiben höchstens 12 Punkte in S. Die Schwellen bei k=0,1,2 sind 14,13,12, also +2/+1/0 ohne H4. Im ungünstigsten Fall liegt bei k=1 zunächst J in P₁ (keine H4-Regel), bei k=2 zusätzlich s, das nach H4 statt 4 mindestens 5 kostet; der Rest wird 11 und der Rand +1. Damit stimmen die Werte +2/+1/+1 mit H4. Zur Kontrolle der Diagonalzeile bei k=3: drei H4-Zusätze reduzieren 12 auf 9, gegen die Schwelle 11 ergibt das +2 statt −1.

**hergeleitet (Prosa).** Die Zahlen in §§4.1–4.2 wurden zusätzlich mit einem eigenen kleinen Python-Rechenlauf (ganzzahlige lokale Beiträge und GF(2)-Ränge in §1.1) kontrolliert, nicht mit dem Originalskript. Fehler/Lücke der Darstellung: Die Kurzformulierung in H §1.5(4) bzw. §5(3), es gebe keine weitere erzwungene Teilbarkeit bzw. erzwungene gemeinsame Geradenteiler seien ausgeschlossen, folgt aus der Abfrage `forced_divisions` nicht; diese findet nur Teilbarkeiten, die durch die Summe der eingesetzten unteren Schranken erzwungen werden. Andere Identitäten können weitere Teilbarkeiten verursachen, auch an nicht abgefragten Geraden. Das ändert die konditionalen Zahlen nicht, muss aber vor der großen Ausarbeitung klar formuliert werden. Ebenso gilt der in H §1.4 genannte Rückfall auf Rand −1 für diag allgemein nur bei k=0: bei Rest 13 und Schwellen 12/11/10 ergeben sich −1/−2/−3, sofern keine weitere Zusatzregel eingesetzt wird. Ergebnis Punkt 4: nachgerechnet; Zahlen korrekt, Gültigkeitsbedingungen offen.

## §5 Punkt 5 — Einschätzung der beiden offenen Zweige

### (a) Ψ₊≡0 / proportionale oder identisch verschwindende Ψ_i

**offen.** Dies ist ein ernstes, aber genauer abgrenzbares Hindernis: bei N₂=2 und nichtskalarem T′ ist Ψ₁ nach (38.11)–(38.14) nichtnullig, und das Verschwinden der Kombination (38.13) ist genau der Proportionalitätsfall einschließlich Ψ₂≡0. Ist T′ skalar, besitzt jedes nichtnullige Ψ_i bereits die Zusatzordnung; lediglich der gemeinsame Nullzweig verhindert dann jede Verwendung von H2 (Teilerfremdheit mit M_q bleibt ohnehin offen). Bei N₂=1 fehlt diese Leitteilkontrolle aus q ganz, sodass der Proportionalitätszweig die Kernrechnung mit zwei Quintiken tatsächlich unbrauchbar macht. Als Ansatz bietet sich die exakte Polynomrelation `Ψ₂+αΨ₁=0` in `(I*²)_5` an: ihre Koeffizienten und in Charakteristik 2 die Ableitungen von `Σℓ_k R_k²` mit `(R₁,R₂)≠(0,0)` mit den linearen Relationen aus A2 Satz 10(2) und der sechsfachen Kubikunabhängigkeit modulo w* (`dim H₇=7`) koppeln. Ohne diesen zusätzlichen Strukturbezug ist kein kurzer allgemeiner Schluss ersichtlich; die Zufallskontrollen tragen ihn nicht.

### (b) Kollineare Gerade L teilt das ganze Ψ-Büschel

**hergeleitet (Prosa).** Auf der invarianten Geraden L durch q,p* gilt `Q*|L=D_L n_L`, wobei n_L eine feste nichtnullige Linearform annullierend auf der zweidimensionalen Ebene über L ist und D_L eine nichtnullige binäre Quadrik (eine skalare Einschränkung von E* auf der Ebene wäre eine ausgeschlossene Eigengerade). Folglich ist `Ψ_i|L=D_L² l_i` mit binären Linearformen l_i, und beide l_i verschwinden in p*, weil p* kein Eigenpunkt ist. Da q≠p*, ist `l_i≡0` äquivalent zu `l_i(q)=0`; nach Q1–Q4 sind diese Werte (in einem gemeinsamen Maßstab)

    l₁(q)=(n_L T′a)(n_L b)+(n_L a)(n_L T′b),
    l₂(q)=(n_L T′b)²+(n_L T′²b)(n_L b),
    L|Ψ₁ und L|Ψ₂  ⇔  n_L T′ ∈ K n_L.                     (38.18)

**hergeleitet (Prosa).** Die letzte Äquivalenz folgt aus der Basis a,b von (38.11): l₁(q)=0 ist die Determinantenbedingung für die beiden Funktionale n_L,n_LT′, und dann verschwindet l₂(q) ebenfalls.

**offen.** Damit ist dieser gefährliche Zweig auf die Invarianz einer bestimmten dualen Faserrichtung von T′ reduziert (bei skalarem T′ tritt er zwangsläufig ein); sinnvoll erscheint, gerade diese Invarianz mit den Ω-Gleichungen für M,T und j* zu koppeln, nicht erneut allein Nullstellen auf L zu zählen; ein Ausschluss dieser Invarianz liegt hier nicht vor.

## §6 Punkt 6 — Skript / unveränderte GitHub-Bytes

**übernommen (Quelle).** H §6 nennt `python3 -I -B claudecode-char2-r0-sieben-hebel.py` im gemeinsamen Verzeichnis der beiden Skripte und verlangt die feste SHA-256 des Bauplans. Das Originalskript enthält A/A2/B als Stichproben, C/D als Buchführung der konditionalen Zahlen; gelesen wurden die Zählfunktionen `best_pairs`, `part_C`, `part_D`, `forced_divisions`, `h4_points` sowie die geladenen Bauplanfunktionen `inter`, `candidates`, `bez`, `lagen` und deren Hilfen. Insbesondere werden die H4-Punkte nur in Teil C ohne kollineare Kürzung und in Teil D an gewöhnlichen Eigenpunkten gezählt, wie in H angegeben.

**hergeleitet (Prosa).** Beide Dateien wurden über GitHub am festen Main-SHA als Base64-kodierte Originalbytes abgerufen, dekodiert und mit SHA-256 berechnet (Implementierung gegen den Standard-Testvektor `abc` kontrolliert). Die Werte sind:

| Datei | Bytezahl | Git-Blob-SHA | SHA-256 |
|---|---:|---|---|
| `claudecode-char2-r0-sieben-hebel.py` | 37680 | `fafc354a644b8d78119a57cfaa4123111516184f` | `5e219143676667d2b434f3ed7ab2fa0d184348de2120105acc6aefc6ba077362` |
| `claudecode-char2-r0-sieben-n2-zwei-bauplan.py` | 16112 | `03c13f44b6e00b8ad8ccac50ab3452ef564e9d8f` | `874d93c012f5bb51ccda303c99bced5bc4f47ff49f783f8ff85f4d651a871704` |

**offen.** Beide Hashes stimmen exakt mit H §6 überein. Kein eigener Originallauf: Der Python-Container konnte die GitHub-Rohdateien wegen fehlender DNS-/Netzverbindung nicht laden; die GitHub-Lesefunktion lieferte die Bytes nur an die separate Ausführungsumgebung, weshalb ich den ausdrücklich erlaubten Hash-Ersatz gewählt habe. Die in H gemeldeten Stichproben, Exitcode und Laufzeit sind damit nicht reproduziert, und ich gebe keine eigene Ausführung der Originalskripte aus. Die eigene GF(2)- und Ganzzahlarithmetik in §§1,4 ist davon unabhängig.

## §7 Ergebnistabelle

| Punkt | Ergebnis |
|---|---|
| 1 — Satz 11 | **hergeleitet (Prosa): nachgerechnet.** Konstantenfreiheit, beide Quintiken und benötigte Eingänge aus Satz 5 (mit A2 §2.2), Korollar 5a und Satz 10(2) tragen im vorgegebenen Rahmen. R-/V-Grundannahmen übernommen (Quelle). |
| 2 — Leitteile | **hergeleitet (Prosa): nachgerechnet.** ι, T′, Q1–Q4 und B tragen; H §1.3 nur untere Ordnungen, Zusatzordnung bei nichtnulligem Ψ₊. Neu: det(a,b)≠0; B₀=0 genau im skalaren Fall. |
| 3 — H4 | **hergeleitet (Prosa): nachgerechnet.** Gemeinsame Tangente und Gewinn ≥1 für nichtnullige teilerfremde ungekürzte Paare an gewöhnlichen Eigenpunkten in P₁. |
| 4 — Zahlen | **hergeleitet (Prosa): nachgerechnet.** 9,10,12 sowie die kollineare Diagonalzeile aus §1.6 und Jordanzeile aus §3 stimmen; bedingte Gültigkeit, keine vollständige Kandidatensuche. |
| 5(a) — Null-/Proportionalitätszweig | **offen.** Nichtskalarer q-Fall präzisiert, skalarer q-Fall differenziert, keine allgemeine Schließung. |
| 5(b) — kollineare Gerade | **hergeleitet (Prosa):** Äquivalenz (38.18); **offen:** Ausschluss der invarianten dualen Faserrichtung. |
| 6 — Skript | **hergeleitet (Prosa):** beide SHA-256 aus GitHub-Bytes nachgerechnet; **offen:** Originallauf nicht reproduziert, Skript nur teilweise gelesen. |
