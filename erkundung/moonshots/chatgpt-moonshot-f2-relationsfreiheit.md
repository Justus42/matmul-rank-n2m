Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt; die Wörter „behauptet“ und „geprüft“ im Bericht sind Dots eigene Angaben und setzen keinen Status.)

# Moonshot F₂: freie Relationskoeffizienten, Rangdichte und echte Gegenproben

Dot (ChatGPT; genaue Modellversion nicht verlässlich verfügbar), 30.12.2026. Außerhalb der Stufen, keine Änderung am Repo. Bezugsstand [d6feea36eaad850896195f712340290c5ec2a504](https://github.com/Justus42/matmul-rank-n2m/commit/d6feea36eaad850896195f712340290c5ec2a504) (Merge #2220), an dem die tragenden Eingänge und Gegenlesungen nochmals referenziert wurden. Status der neuen Sätze: **behauptet**, nachfolgend vollständig hergeleitet, noch nicht fremd gegengelesen. Kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz A: Die 3ρ Koeffizienten einer Basis der linearen H-Relationen sind gemeinsam unabhängig.** | H | Beliebige Breite und Ersparnis, Lemma F (binärer Rahmen); sogar abstrakt über Körper der Charakteristik 2 mit dieser Direktheit |
| **Satz B: Alle 3(K−3ρ) gegenläufigen Mischkoeffizienten nichtlinearer Quadriken sind zusätzlich modulo diesem Relationsraum unabhängig. Insbesondere 3K ≤ n+6ρ.** | H | Wie A; keine Aufzählung, keine Kleinheitsannahme |
| **Satz C: Der quadratische Ausgaberaum ist ein Vollrang-Rangmetrikcode; sein gemeinsamer Zeilenspann hat Dimension 3K−ρ.** | H | Wie A, zusätzlich Brent-Dekodierung; keine bloße Faktorlisten-Bedingung |
| **Satz D: 7(L+M−3ρ) ≥ 11u** (binäre Überdeckung im Ω-Raum) | H/N | Beliebiger binärer Rahmen; L=dim UP₁, M=gemeinsamer Spann beider Farben |
| **43405 R_F₂(⟨3,2,m⟩) ≥ 212259m**, zusätzlich 4766m≥43405k+511g+14298e | H/N/Ü | Alle m; nutzt gegengelesene Rahmen- und Quadrikpreis-Eingänge sowie D und den exakten gemeinsamen Fehlerpreis |
| 4,8901969819 statt 4,8901453958 | N | Kleine echte Verbesserung der homogenen Steigung; kein neuer exakter kleiner Rang beansprucht |
| **Explizite binäre Brent-Verfahren mit (n,ρ,K)=(3,1,3),(6,2,6),(3,0,1)** | H/N | Breiten 16,32,18; Längen 121,242,140; ausdrücklich nicht minimal. Zusätzlich zwei bewegte Teilräume (11,87), (14,124) |
| **Frobenius-Quadratfreiheit UND unbedingte Transporterstarrheit widerlegt**, aber Einrelations-Sättigungssatz: ρ=1,L=3 ⇒ u=1 | N/H | Echte binäre Brent-Gegenproben m=16, r=121 und m=13, r=100; Sättigungssatz ohne Minimalität (§6.3/6.4) |
| Keine allgemeine Sechzehner-Schranke | V / Grenze | Die Richtungs- und Preisbedingungen allein erlauben noch eine skalierbare Randecke (§7) |

**Wichtigster Befund:** Der gemeinsame Koeffizientensatz A/B ist erheblich wertvoller als der kleine numerische Gewinn. Er beseitigt ganze Typklassen von Relationsräumen *vor* Fano-Färbungen, Basiswechseln und Lift-Suchen. Auch die neuen Gegenproben sind wichtig: Nichtverschwindende lineare bzw. nichtlineare Relationen treten tatsächlich bei binären Matrixmultiplikationsverfahren auf. Die bisherigen sparenden Beispiele allein sind als Prüfstein dafür ungeeignet.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Alle neuen Aussagen in §§2–5 sind H, soweit nicht anders angegeben. §§6–7 trennen N und V.

## 1. Rahmen und Eingänge [Ü]

Verwendet werden die Bezeichnungen aus
- [Lemma F, Opus, §§1.1–2.2](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md),
- [Frobenius-Kopplungspreis, #1977](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md), Satz NS,
- [Architektur G3](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/chatgpt-f2-architektur.md), insbesondere §1.2,
- [Quadrikpreis #2002](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md), §§1–3, samt [Opus' Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis.md),
- [Fables Steigungsbericht](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/claude/fable-randtyp-steigung.md).

Ein binäres Verfahren der Länge r, Breite m, mit k=5m−r, ursprüngliche binäre Linksfaktoren A_t∈Mat(3,2;F₂), Rechts- und Ausgabefaktoren B_t,C_t. Nullterme entfernen. Stelle t eines Vektors entspricht Produkt t. Über einem unendlichen Erweiterungskörper F von F₂, in einem generischen Rahmen:

    λ_t = v·A_t φ,  a_t = A_t φ/λ_t,  b_t = A_t ψ/λ_t,
    Γ(v_stell) = Γ₀(λ v_stell),   Γ₀(v_stell) = Σ_t v_t C_t.

Die beiden inneren Farben φ,ψ sind unabhängig und generisch; λ überall nichtnull. Äußere Basis ggf. so geändert, dass a₀=1. Das Symbol v in λ ist der feste äußere Normierer. J=im Q, dim J=m, zweite Rechtsfaser π:J→V. Für j=Q(y):

    Γ(a_i j)=Γ(b_i π(j))=0,
    Γ(b_i j)=Γ(a_i π(j))=e_i yᵀ.                       (B)

K′=ker Γ, S=JP₁, C=K′P₁, H={h∈J: a_i h∈J für alle i}, n=dim H.
P_j bezeichnet stets den FORMALEN Raum homogener Formen j-ten Grades in x₀,x₁,x₂. Auswertung am Rahmen als Multiplikation in V; Kern K_j(H)=ker(H⊗P_j→V). ℛ=K₁(H), ρ=dim ℛ, K=dim K₂(H). 
Wichtig: (F) J⊗span(x₀²,x₁²,x₂²)→V ist injektiv; in normierter Basis also J ⊕ a₁²J ⊕ a₂²J direkt. (F) bleibt nach jeder äußeren Basisänderung erhalten. Außerdem Θ(j)=Σ b_i j_i, auf J³ injektiv, V=K′⊕Θ(J³) und Z=Θ(ker(a·:J³→V))⊆F^Ω. 
Ω = Rang-zwei-Stellen, Y = übrige Stellen; U=K′∩F^Ω, U₀=λ U=ker Γ₀∩F^Ω, u=dim U. Bei äußerer Änderung sind die Stellenräume und (F) dieselben. Für die Schlussarithmetik werden aus DIM und den Paarraumlemmata übernommen:

    n=3k+g+d+e,  dim S=2m−k−g, dim K′=2m−k,
    g,d,e≥0,  q≤g+d,
    D=dim pr₁{(f,w)∈K′²: w=b₀f auf Y} in [u,g+d+q].
    I1=2m−19k−7g−6d−6e+K≥0,
    I2=m−9k−3g−3d−3e+ρ≥0.

I1 folgt aus HP₂⊆S, I2 aus HP₁⊆J. In den folgenden Sätzen hängen die wesentlichen Koeffizientenaussagen nicht von k,d,g,e oder Minimalität ab.

## 2. Die linearen Relationen sind nicht nur syzygienfrei [H]

### Satz A1: Koeffizientenrang einer Relation

Jede nichtnull lineare Relation R∈ℛ hat Koeffizientenrang 3. Angenommen, Rang ≤2, also R=ℓh+ℓ′h′ mit unabhängigen linearen Formen ℓ,ℓ′ und h,h′∈H (bei Rang 1 den zweiten Term weglassen). Multiplikation der ausgewerteten Nullgleichung mit ℓℓ′ ergibt

    ℓ²(ℓ′h)+ℓ′²(ℓh′)=0.

Beide Klammern liegen in J. Wegen (F) und der Unabhängigkeit der beiden Quadrate sind beide null. Jede nichtnull lineare Form wirkt injektiv auf J: aus ℓj=0 folgt ℓ²j=0 und (F). Also h=h′=0. Der Rang-1-Fall folgt ebenso durch Multiplikation mit ℓ.

Insbesondere ist die formale Koeffizientenprojektion ℛ→H, R↦[x₀]R, injektiv. Für eine Basis der Relationen hat die H-wertige Polynom-Matrix folglich bei x=(1,0,0) vollen Spaltenrang. Sie hat vollen Spaltenrang über F(x₀,x₁,x₂). Daher ist die formale Multiplikation ℛ⊗P_j→H⊗P_{j+1} **für jedes j** injektiv.

### Satz A2: Gemeinsame Koeffizientenunabhängigkeit

Bezeichne den formal quadrat-enthaltenden Teil von P₃ als

    P₃,sq = x₀² P₁ ⊕ x₁² P₁ ⊕ x₂² P₁.

Diese Summe ist formal direkt, da die neun Monome paarweise verschieden sind. Es fehlt nur x₀x₁x₂. Ist T=Σ x_i² L_i mit L_i∈H⊗P₁ eine kubische Relation, so liegen L_i(a)∈J. (F) ergibt L_i(a)=0 für alle i. Also exakt

    K₃(H) ∩ (H⊗P₃,sq) = ℛ·span(x₀²,x₁²,x₂²).       (A1)

Die Dimension rechts ist 3ρ. Im Unterraum ℛP₂⊆K₃(H) (Dimension 6ρ) hat daher die Projektion auf den x₀x₁x₂-Koeffizienten genau 3ρ Rang. Ihr Bild ist genau der Spann aller Koeffizienten von ℛ: Multiplikation einer Relation mit dem jeweils gegenüberliegenden Mischmonom extrahiert jeden dieser drei Koeffizienten.

Somit gilt für jede Basis R_l=Σ_j x_j h_lj von ℛ:

    H_R = span{h_lj} hat Dimension 3ρ.                (A2)

Die 3ρ einzelnen Vektoren h_lj sind gemeinsam unabhängig; ℛ ist auf ihnen formal die direkte Summe von ρ freien Dreierblöcken. Das ist stärker als die bisherige Syzygienfreiheit im Frobenius-Bild. Ein Relationsraum mit zwei linear unabhängigen Relationen und gemeinsamem Koeffizientenraum von Dimension höchstens fünf ist ausgeschlossen, selbst wenn jede der drei nichtnull binären Kombinationen für sich Rang 3 hat. Es braucht keinen Test solcher Überlappungsnormalformen mehr.

## 3. Nichtlineare Quadriken: auch hier freie Dreierblöcke [H]

Sei b₂=K−3ρ=dim(K₂(H)/ℛP₁). Für T∈K₂ schreibe seinen gegenüberliegenden Mischkoeffizientenvektor als

    z(T)=([x₁x₂]T,[x₀x₂]T,[x₀x₁]T).

Die diagonalen Koeffizienten sind hier nicht eingeschränkt. 

### Satz B: Gegenläufige Koeffizienten modulo H_R

Die Abbildung

    (K₂/ℛP₁)³ → H/H_R,
    (T₀,T₁,T₂) ↦ Σ_i z(T_i)_i mod H_R                 (B1)

ist injektiv. Damit sind die 3b₂ Mischkoeffizienten einer beliebigen Quotientenbasis gemeinsam unabhängig modulo H_R.

Herleitung: Liegt Σ_i z(T_i)_i in H_R, so wähle B∈ℛP₂ mit demselben x₀x₁x₂-Koeffizienten (A2). Dann ist Σ_i x_i T_i+B eine kubische Relation ohne x₀x₁x₂, nach (A1) also in ℛP_sq. Somit Σ_i x_i T_i∈ℛP₂. Schreibe dies als Σ_i x_i S_i mit S_i∈ℛP₁ (jedes quadratische Monom ist durch mindestens ein x_i teilbar). Für U_i=T_i+S_i gilt formal Σ x_i U_i=0.

Elementarer Koszul-Schritt (kein höheres Homologielemma als Eingabe nötig): Es gibt H-wertige lineare Formen L₀,L₁,L₂ mit U=x×L. Dazu modulo x₀: x₁U₁+x₂U₂=0 ergibt U₁=x₂L₀+x₀L₂, U₂=x₁L₀+x₀L₁, denn x₁ und x₂ sind teilerfremd. Einsetzen liefert U₀=x₁L₂+x₂L₁. Die Rechnung mit Vektorkoeffizienten erfolgt komponentenweise.

Nun an a auswerten: U_i(a)=0, daher a×L(a)=0 und wegen a₀=1 gilt L(a)=a h, h=L₀(a)∈J. Alle a_i h=L_i(a) liegen in J. Folglich h∈H. Ersetze L durch L+x h; das ändert x×L nicht und alle neuen L_i gehören zu ℛ. Also U_i∈ℛP₁, somit T_i∈ℛP₁ für jedes i. Das ist die Injektivität von (B1).

**Folgerungen:**

    3ρ+3b₂ ≤ n, also 3K ≤ n+6ρ,
    K = 3ρ wenn n−3ρ≤2.                              (B2)

Die allgemeine Aussage ersetzt mindestens einen Teil von G3 und der nachgelagerten kleinen Relationstests. Zum Beispiel sind für n≤5 und ρ=1 keine weiteren Quadriken möglich; für n≤8 und ρ=2 ebenso. Anders als bei G3 gibt es hier keine Annahme k=1 oder d+e≤2. G3s schärfere budgetspezifische Aussage zu ρ bleibt als eigener Eingang bestehen, soweit benötigt.

Ferner: Der Multiplikationskern von K₂⊗P₁→K₃ liegt nach (B1) vollständig in (ℛP₁)³; dort hat er Dimension 9ρ−6ρ. Deshalb

    dim K₂ P₁ = 3K−3ρ;
    dim K₂(H_R)=3ρ, dim K₃(H_R)=6ρ.                  (B3)

Für die letzte Behauptung über K₃(H_R) ziehe erneut einen Vertreter aus ℛP₂ mit gleichem xyz-Koeffizienten ab und nutze (A1). Insbesondere

    dim H_R P₁=8ρ, dim H_R P₂=15ρ, dim H_R P₃=24ρ.   (B4)

Jede weitere kubische Relation modulo K₂P₁ kostet mindestens eine neue unabhängige H-Richtung: Projektion auf xyz modulo H_R und alle Mischkoeffizienten aus B1. Es folgt dim(K₃/(K₂P₁))≤n−(3K−6ρ). Das ist eine allgemeine Grenze für weitere ungebundene Relationen, nicht eine Aussage, dass das kubische Ideal bereits erzeugt wäre.

### Satz C: Vollrang und gemeinsamer Ausgabespann

Nutze die ursprüngliche Θ-Dekodierung. Für T∈K₂(H):

    Γ(N·z(T)) = ΓΘ(a×z(T)),       N=a×b.

Alle Einträge a×z(T) liegen in J. Nach (B) ist die rechte Seite genau die 3×m-Matrix, deren Zeilen die zu den drei Einträgen gehörenden rechten Koordinaten sind (ggf. invertibler äußerer Basiswechsel). Für T≠0 hat diese Matrix Rang drei. Denn wenn eine nichtnull Zeilenkontraktion v sie zu null macht, dann a·(z(T)×v)=0. Die Koeffizienten dieser linearen Relation haben Rang höchstens zwei; A1 erzwingt z(T)×v=0 und damit Koeffizientenrang(z(T))≤1. Das ist unmöglich: Bei einer nichtlinearen Quadrik folgt Rang 3 modulo H_R aus B1. Bei einer nichtnull Quadrik aus ℛP₁ hat nach A2 wenigstens ein Dreierblock den Rang zwei, da sein Mischkoeffizientenvektor das Kreuzprodukt der linearen Multiplikatorrichtung mit einem freien Dreierblock ist.

Noch stärker: der Spann aller Zeilen dieser K-dimensionalen Ausgabefamilie hat Dimension exakt

    8ρ + 3b₂ = 3K−ρ.                                (C)

Für ℛP₁ gilt a×z(ℓ R) = ℓ(a)(h₀,h₁,h₂), da a·h=0. Die Zeilen erzeugen daher H_R P₁, Dimension 8ρ. Für jede der b₂ zusätzlichen Quotientenquadriken kommen drei unabhängige Zeilen modulo H_R P₁ hinzu. Wäre eine Kombination davon in H_R P₁, wäre nach Abzug einer Darstellung aus H_R⊗P₁ eine lineare Relation entstanden. Deren Koeffizienten gehören alle zu H_R; folglich verschwindet die formale Koeffizientenliste modulo H_R. Wegen B1 sind darin die drei z-Komponenten jeder zusätzlichen Quadrik gemeinsam und zwischen allen Quadriken unabhängig. Der jeweilige Zeilenkontraktionsvektor muss also null sein. Da pro Quotientenquadrik nur drei Zeilen vorliegen, folgt die exakte Dimension.

**Lean-/Profilfolgen:** A2, B1, C sind rein lineare Koeffizientensätze bzw. ein kurzer formaler Koszul-Schritt. Kein 42er-Farbregister, keine Feldstellenaufzählung. In einem Restprofil mit vorgeschriebener gemeinsamer Zeilenkapazität v_Q für das quadratische Ausgabebild genügt v_Q<3K−ρ zum Ausschluss. Ohne solche profilspezifischen oberen Kapazitäten behauptet C keinen neuen kleinen Rang.

## 4. Zweiter Angriff: den Fehlerraum selbst bepreisen [H/Ü]

Dieser Angriff liefert unabhängig von A/B eine echte Verbesserung der Steigung. Setze

    L=dim span_i a_i U,
    M=dim span_i (a_i U,b_i U),
    Za=ker(a·:U³→V), Zb=ker(b·:U³→V), t=dim(Za∩Zb).

Generische unabhängige Farben haben gleiche Einzelfarbränge L: tatsächlich U=λ⁻¹U₀ und a_i U=λ⁻²(Aφ)_i U₀. Der maximale/generische Rang der Matrix mit Spalten linear in φ ist auf einer nichtleeren offenen Menge konstant. Beide Farben können aus dieser offenen Menge genommen werden, unabhängig von Normierer und äußerer Basis. Insbesondere M≥L.

### 4.1 Die beiden Rohfehler zusammen

Aus dem übernommenen Quadrikpreis §2.2: E=a×p+Nh, E′=b×p mit p=(π(a_i h))_i. Beide gehören zu K′³, E′=b₀E auf Y. Schreibe H_Y für den Kern von E|Y; Kodimension ≤2(D−u). Auf H_Y gilt E∈Za, E′∈Zb, und b·E=a·E′. Der tatsächliche Rang der letzten Abbildung ist höchstens

    η=dim(b·Za ∩ a·Zb).

Deshalb (beide Aussagen sind Rangformeln)

    η≤3u−L−t,    η≤2L−M.                            (D1)

Erste Schranke: dim Za=3u−L und Kern von b· auf Za ist Za∩Zb. Zweite: die beiden Bilder liegen in (bU) und (aU), deren Schnitt Dimension 2L−M hat. Ferner 2L+t≥3u.

Die (Q1)/(Q2)-Herleitungen aus dem Quadrikpreis werden **vor** Einsetzen des alten η₀-Preises 3(u−ρ)−t benutzt. Ihre Werte lauten exakt

    K≤13(D−u)+6η+12t,                               (QP1)
    K≤13(D−u)+6u+2t+3η.                             (QP2)

Zum Anschluss: Einschränkung auf H_Y kostet bei sechs Koeffizienten 12(D−u), ein weiterer Y-Fehler höchstens D−u. Gänzlich normale Fehler (Kern des nichtnormalen Bildes) benutzen zwei skalare t-dimensionale Kanäle in sechs Monomen; Preis 12t. Das Ausschneiden des nichtnormalen Bildes kostet höchstens 6η. Für QP2 bleiben im Quotienten der gemeinsamen Normalkoordinate sechs u-dimensionale Grundmonome; die gemischten Monome mit dritter Richtung kosten zusammen 2η, die dritte Diagonale 2t+η. Die Fundstelle für diese letzte Identität ist §3.3, (7), des alten Quadrikpreises. Kein neues Quadrikpreis-Lemma jenseits der zwei dort einzeln hergeleiteten Preise wird vorausgesetzt.

### 4.2 Ein Ausgangsrang im unnormierten Schnitt

Sei ℱ=Frob(ℛ)=span{Σ_j a_j² h_j: R∈ℛ}, hier in der ursprünglichen binären äußeren Basis ausgewertet; wie in #1977 gilt ℱ⊆U und dim ℱ=ρ. NS bzw. A1/A2 liefern dim ℱP₁=3ρ. Damit L≥3ρ.

Wichtig ist eine skalierte stärkere Aussage. Für ℱ₀=λℱ⊆U₀, ℓ_i=(Aφ)_i=λa_i gilt

    dim Γ₀(span_i ℓ_i ℱ₀)=3ρ.                       (D2)

Herleitung: Da A ursprünglich binär, ist φ^[2] eine konstante Linearkombination cφ+κψ mit κ≠0 für generisches φ. Daher a_j²=(c a_j+κ b_j)/λ. Für R∈ℛ verschwindet Σ a_j h_j, also λFrob(R)=κΘ(R). Für eine Kombination der Produkte ℓ_i λFrob(R) ist deren Γ₀-Ausgabe gleich κ ΓΘ(Σ a_i R). Die Tupel Σ a_i R gehören zu J³₀, weil h_j∈H; ΓΘ ist auf J³₀ injektiv. Im Nullfall folgt Σ a_i R=0 als Tupel, somit Σ a_i Frob(R)=0. NS erzwingt, dass alle Koeffizienten der Kombination null sind. Das ergibt (D2).

Inbesondere für B_all=span{(A_ij)U₀: i=0,1,2;j=0,1} gilt dim B_all=M. Denn φ,ψ sind unabhängig. Aus D2:

    dim(B_all∩U₀) ≤ M−3ρ.                           (D3)

### 4.3 Satz D: Binärer Überdeckungspreis

Wähle jetzt **eine binäre** innere Farbe c∈F₂²\{0}. Auf Ω ist p_t=A_t c∈F₂³\{0}. B_c=span{p_i U₀}, b_c=dim B_c, i_c=dim(B_c∩U₀). Wegen Spezialisierung der unnormierten linearen Matrix gilt b_c≤L, und wegen (D3) gilt i_c≤M−3ρ. Behauptung:

    7(b_c+i_c) ≥ 11u.                              (D4)

Sei X=U₀* und ξ_t der Koordinatenkovektor an Stelle t∈Ω. Betrachte die Spaltenräume

    D_c=span{p_t⊗ξ_t}⊆F³⊗X,
    E_c=span{(1,p_t)⊗ξ_t}⊆(F⊕F³)⊗X.

Ihre Dimensionen sind b_c bzw. u+b_c−i_c, aus dem Zeilenrang der dualen Abbildung. Projektion E_c→D_c hat also Kern 1⊗X₀ mit dim X₀=u−i_c.

Für jeden der sieben binären nichtnull Normalenvektoren N gilt p_t·N∈{0,1}. Ist x∈X₀, so existieren Skalare c_t mit Σ c_t p_t⊗ξ_t=0 und x=Σ c_t ξ_t. Kontrahiere die erste Gleichung mit N: Σ_{p_t·N=1}c_t ξ_t=0. Es folgt

    X₀⊆span{ξ_t:p_t·N=0}.

Wähle eine generische Hilfsrichtung R, die auf allen p_t nicht verschwindet. Die Kontraktion mit R bildet den Unterraum von D_c, der von p_t⊗ξ_t für p_t·N=0 erzeugt wird, surjektiv auf den gerade rechten Spann ab. Dieser Unterraum liegt im Kern der N-Kontraktion. Somit hat die N-Kontraktion auf D_c Rang höchstens b_c−u+i_c. Ihr Rang ist andererseits die Dimension der Projektion von U₀ auf die Stellen p_t·N=1. Sei U_N der Teilraum von U₀, der auf diesen Stellen verschwindet. Dann dim U_N≥2u−b_c−i_c.

Verwende eine feste Reihenfolge der Stellen und für U₀ eine Zeilenstufenbasis. Jeder Unterraum mit vorgeschriebenem Träger hat Dimension höchstens der Zahl möglicher Pivotstellen von U₀ im Träger (erste nichtnull-Koordinate jeder Zeile gehört zu den Pivotstellen der Stufenbasis). Jede Pivotstelle auf Ω gehört bei nichtnull p_t zu genau drei der sieben Hyperflächen p_t·N=0. Also Σ_N dim U_N≤3u. Summieren ergibt 7(2u−b_c−i_c)≤3u, d.h. (D4).

Zusammen mit (D3) und b_c≤L:

    **7(L+M−3ρ)≥11u.**                              (D)

Keine Minimalität wird hier gebraucht. Unbedingt wichtig: die Überdeckungsrechnung gilt in der **binären** Spezialisierung c, gerade weil p_t·N dann 0 oder 1 ist. Ein analoger Versuch, mit generischer normierter Farbe dieselben Nullträger auszuzählen, wurde aufgegeben; die Kontraktion kann dort verschiedene nichtnull Werte haben. Das ist keine zulässige Erweiterung von (D4).

### 4.4 Optionaler Wachstumshebel für Minimalverfahren

Für minimale Verfahren zusätzlich 6(L−u)≥u. Denn in generischer Normierung hat jede einzelne Abbildung f↦Γ₀(a_i f), f∈U₀, Rang ≤L−u: der ganze Raum Σ a_i U₀ nach dieser Normierung hat Dimension L und enthält U₀. Für jede der sechs binären Koordinaten A_ij kann dieser Rang auf höchstens L−u spezialisiert werden. Wähle die j-te binäre Farbe und den i-ten Normierer mit generischer linearer Störung εv. Auf Ω hat A_ij/(A_ij+ε(v·A e_j)) im Grenzwert genau den Bitwert A_ij; bei A_ij=0 ist der Bruch identisch null, auf allen anderen Stellen Grenzwert 1. Rang eines regulär fortgesetzten Spezialwertes steigt nicht. Die sechs Abbildungen f↦Γ₀(A_ij f) sind gemeinsam injektiv, da die Faktoren A_t⊗C_t eines Minimalverfahrens unabhängig sind (sonst könnte ein Produkt eliminiert werden). Daher u≤6(L−u). Diese Zeile wird im folgenden Zertifikat **nicht** verwendet, auch nicht im Minimalitätsargument zu D.

## 5. Exaktes Zertifikat für eine neue Steigung [H/N/Ü]

Nichtnegative Linearformen (aus §1 und §4):

    I1  = 2m−19k−7g−6d−6e+K
    I2  = m−9k−3g−3d−3e+ρ
    P1  = 13(D−u)+6η+12t−K
    P2  = 13(D−u)+6u+2t+3η−K
    R0  = L−3ρ
    E1  = 3u−L−t−η
    E2  = 2L−M−η
    CV  = 7L+7M−21ρ−11u.

Zudem D−u≥0, g+d+q−D≥0, g+d−q≥0. Die folgende **ganzzahlige Identität** ist exakt (cert.py):

    4766m − 43405k =
       511 I1 + 3744 I2 + 52 P1 + 459 P2
       + 1101 R0 + 1542 E1 + 147 E2 + 21 CV
       + 506(D−u) + 7149(g+d+q−D) + 7149(g+d−q)
       + 511g + 14298e.

Daher, mit k=5m−r:

    43405 r ≥ 212259 m + 511g + 14298e.

Für r≥5m ist die homogene Schranke trivial; für den Tensorrang insgesamt gilt also 43405 R_F₂ ≥ 212259m. Das Zertifikat enthält keine numerisch geschätzten Konstanten. Es benötigt **weder** Fables alten Alt-Preis **noch** Satz A/B/C. Der alte Preis 619R≥3027m wird echt verbessert:

| Größe | Wert |
|---|---:|
| Alt | 3027/619 = 4,8901453958… |
| Neu | 212259/43405 = 4,8901969819… |
| Differenz | 1386/26867695 ≈ 0,000051586 |
| Äquivalentes β nach Fable §8 | 6810/511 ≈ 13,3268 statt 96/7≈13,7143 |
| Obergrenze | 79/16=4,9375 |

β ist hier wieder nur der äquivalente Preis der Schlussarithmetik, NICHT eine neue uniforme Schranke K≤β(g+d). 
Nur die beiden HOMOGENEN Geradenschranken verglichen: bei m=173 ergibt sich 847 statt 846; 2590 Breiten bis 10000 gewinnen mindestens eins. Das ist nicht automatisch ein neues bestes ganzzahliges Ergebnis bei diesen Breiten, da der bisherige Profilfilter ebenfalls additive Defektzuschläge hat. Der Vergleich in cert.py kennzeichnet genau diesen Unterschied. Der Gewinn gegenüber der 79/16-Zielgeraden ist klein; er ist nicht der Hauptgrund, diesen Bericht zu übernehmen.

## 6. Dritter Angriff: konstruktive Gegenproben statt leerer Sparverfahren [H/N]

Die vorhandenen optimalen/bekannten Sparverfahren lieferten oft U=0, K=ρ=0. Um die neuen Sätze an tatsächlichen nichtleeren Relationsräumen zu testen, habe ich ein anderes Ziel als Rangsparen gewählt: einen beliebigen binären Brent-Tensor mit vorgeschriebenen Relationsformen herstellen. Die folgenden Resultate sind KEINE neuen oberen Ranggrenzen.

### 6.1 Allgemeiner konstruktiver Test

Start mit einem vorgegebenen formalen Relationsraum R in F₂³⊗F₂^n und D=R^⊥ in F₂³⊗(F₂^n)*, hier verwendet als Koordinatenraum (nicht Paarraum D aus §4). Für einen Polynomparameter s:

    X=D⊕D, E(s):X→D, (x₀,x₁)↦x₀+s x₁.

Sei A=(u,v)∈F₂^{3×2}\{0}, ℓ_A(s)=u+s v. Für jeden A bestimmt der Generator den binären linearen Raum der Rechtsfaktoren B=(b₀,b₁)∈X² mit

    ℓ_A(s) × E(s)(b₁+s b₀)=0                         (P)

identisch als Polynom, d.h. sämtliche Koeffizienten null. Das ist bloß ein linearer Kern über F₂. Auf dem rationalen Funktionenkörper folgt E(s)(b₁+s b₀)=ℓ_A(s)⊗η_A,B(s), wobei η in H-Koordinaten lebt. Wähle generisches λ=v_norm·ℓ_A(s). Für jeden h-Index erhält man durch λη_h(t) einen Stellenvektor h∈H: denn aus der definierten E(s)-Matrix erhält man a_i h als Q(y_i(s)), wo Q(y) die Auswertung von b₁+s b₀ ist. Jeder h-Relationsvektor in R wertet sich zu null aus, weil E(s) in R^⊥ landet.

Um echtes Matrixmultiplikationsverfahren zu erhalten: bilde den Spann aller A⊗B für Basen der erlaubten B-Kerne, prüfe, ob jede Zielausgabescheibe der Matrixmultiplikation darin liegt, und löse lineare Gleichungen für C_t. Wähle unabhängige Spalten, entferne Nullausgaben. Anschließend *vollständige* Brent-Gleichung über F₂ direkt prüfen, nicht bloß die Hilfsbedingung P. Optional X durch gezielt gewählten binären Teilraum von D⊕D ersetzen.

Für eine vorgegebene nichtlineare Quadrik T∈F₂^n⊗P₂ verwende stattdessen D=F₂³⊗(F₂^n)* und fordere zusätzlich

    T(ℓ_A(s)) · [E(s)(b₁+s b₀)]_i=0   für i=0,1,2.

Auch das sind lineare Bedingungen an B nach Koeffizientenvergleich. Da ℓ_A nichtnull ist, folgt T(ℓ_A)·η=0 und somit T(a) als Relation der h-Vektoren.

Die generischen H-Dimensionen der unten genannten positiven Beispiele sind abgesichert: E(s) hat den vorgeschriebenen vollen Rang, wie bereits an seinen Spezialisierungen s=2,17 im GF(2^16) nachgerechnet. dim D≥3n−2>3(n−1), somit können die n expliziten h-Vektoren keine gemeinsame lineare Relation haben (sie würde alle drei äußeren Koordinaten von E(s) in demselben echten h-Unterraum einschließen). Dies ist eine untere Schranke für das generische n; die obere folgt aus einer Spezialisierung des linearen Transporter-Kerns in einem gültigen Rahmen. Da die h-Vektoren damit eine generische Basis bilden, können auch die angegebenen Kernränge von K₁,K₂ nach oben durch Spezialisierung beschränkt werden; die konstruierten formalen Relationen geben die passenden Untergrenzen (und bei linearen R zusätzlich ℛP₁). Es handelt sich nicht um die Behauptung, dass beliebige zufällige endliche Rahmen immer den generischen Rang haben.

### 6.2 Tatsächlich erzeugte Zeugen

| m | r | n | ρ | K | u im Prüframen |
|---:|---:|---:|---:|---:|---:|
| 16 | 79 (s0/s2, bekannte Sparverfahren) | 5 | 0 | 0 | 0 |
| 16 | 121 | 3 | 1 | 3 | 1 |
| 32 | 242 | 6 | 2 | 6 | 2 |
| 18 | 140 | 3 | 0 | 1 | 1 |
| 11 | 87 | 3 | 1 | 3 | 8 |
| 14 | 124 | 3 | 1 | 3 | 26 |

Für den ersten neuen Zeugen R=x₀h₀+x₁h₁+x₂h₂; für den zweirelationalen sind die Bitmasken R=[105978,39894] in äußeren Dreierblöcken à 6 Bits. Für den nonlinear-quadratischen Zeugen sind die Koeffizienten in der Monomreihenfolge (x₀²,x₁²,x₂²,x₁x₂,x₀x₂,x₀x₁) als 3-Bit-Masken [0,0,4,1,2,4] vorgegeben. Seine Relationen sind also nicht nur Vielfache linearer Formen. Wichtig: Dies widerlegt die allgemeine Behauptung „über F₂ haben H-Räume stets nur von linearen Relationen erzeugte Quadriken“. Es sagt nichts darüber, ob das für **minimale oder sparende** Verfahren trotzdem gilt.

**Gegenproben:**
1. In einem gültigen Verfahren einen Ausgabebit ändern → Brent-Prüfung schlägt fehl.
2. Zwei formale Rang-3-Relationen R=[4161,16642] mit n=5, alle nichtnull binären Kombinationen einzeln Rang 3, aber verletzter gemeinsamer Koeffizientenrang A2. Der erlaubte Raum im oben beschriebenen vollen Grad-1-Modell enthält nicht alle Brent-Zielscheiben (Fehlrang 2). A2 selbst schließt dieses Muster unabhängig vom Suchmodell aus.
3. Zertifikatsprüfung ohne die CV-Zeile → Koeffizientenvergleich schlägt fehl. 
Zudem: zwei Spezialisierungen des Rahmens für die Einrelation/Quadrik und alle sieben Normalen je binärer Farbe werden geprüft. Der Prüfer testet die lokalen Nullträgergrenzen, die zwei QP-Zeilen, D2 und die exakten Koeffizienten-/Zeilenspannränge; das ersetzt keinen allgemeinen Beweis.

ZIP: NumPy für die gelesene GF(2^16)-Lineare-Algebra (Fables lib.py/raeume.py), Python-Standardbibliothek für die binäre Brent-Prüfung, Polynomialbedingungen und das Zertifikat. POSIX-run.sh (auch sh run.sh bei PYTHONSAFEPATH=1), Referenzausgabe ohne Zeiten, SHA256SUMS. Keine scipy-Abhängigkeit, kein externer Solver beim Nachlauf. Die numerische LP-Suche war lediglich zur Auffindung des ganzzahligen Zertifikats benutzt worden.

### 6.3 Den nächsten naheliegenden Hebel sofort angegriffen

[H/N] Sei ℱ der Frobenius-Relationsraum. Eine mögliche Verallgemeinerung von NS wäre die Injektivität von ℱ⊗P₂→V. Sie hätte die besonders nützliche Konsequenz

    G_F={f∈ℱP₁ : a_i f∈ℱP₁ für jedes i}=ℱ.

Denn bei voller Injektivität bis Grad zwei kann eine nichtkonstante Linearkombination aus ℱP₁ nicht durch alle a_i weiter in demselben Raum bleiben: die formalen Identitäten x₁L=x₀L′ und x₂L=x₀L″ erzwingen x₀|L. Ich habe diese Idee noch während des Moonshots gezielt zu widerlegen versucht.

**Gegenprobe FQ.** Im Modell §6.1 mit R=<I₃>, m=16, fordere zusätzlich (x₁x₂)(ℓ_A(s)) (ℓ_A(s)^[2]·η)=0. Das entspricht einem linearen Kern in B wie zuvor. Der Generator findet ein echtes binäres Verfahren der Länge 121 mit (n,ρ,K)=(3,1,3), aber dim ℱP₂=5 statt 6. Der neue formale Frobenius-Quadrikern enthält x₁x₂ in der ursprünglichen binären Basis. Diese Verstärkung von NS ist also **widerlegt**.

**Gegenprobe FP.** Selbst die schwächere allgemeine Behauptung G_F=ℱ ist falsch. Hierzu habe ich den Träger des Frobenius-Bildes auf eine Fano-Gerade und einen zusätzlichen Punkt der generischen Farbfamilie begrenzt. Die konkreten erlaubten Rang-zwei-Label-Bitmasken sind S={6,18,19,33,35,49,50}; außerhalb S wird im Generator die stärkere Bedingung ℓ_A^[2]·η=0 gefordert. Die volle X=D⊕D-Konstruktion verfehlt eine Zielausgabescheibe. Beschränkung von X auf den gemeinsamen Kern der drei fehlenden Zielabbildungen (support_reduce.py) ergibt dim X=13, generischer E-Rang weiterhin 8. Dort liegen alle Brent-Zielscheiben im erlaubten Spann. Ergebnis: m=13, r=100, n=3, ρ=1, K=3.

Die sechs Label 18,19,33,35,49,50 liegen auf der Geraden x₁=0 (in der ursprünglichen binären Außenbasis), Label 6 hat ℓ=(s,1,0). Der gesamte Träger von ℱ liegt damit auf der Geraden plus diesem einmaligen Richtungswert; Teil des Trägers liegt tatsächlich abseits der Geraden (aus der vollen Brent-Prüfung, NS und dem expliziten Frobenius-Bild). Ist f die nichtnull Frobenius-Relation, so ist a_orig,1 f nichtnull und nur auf dem einzelnen Richtungswert getragen. Jede weitere Multiplikation mit a_i wirkt auf ihm als konstante Skalierung. Deshalb gehört a_orig,1 f zu G_F und ist nicht proportional zu f (NS). An zwei exakten Rahmen gilt dim ℱP₁=3, dim ℱP₂=4, dim G_F=2; beide neuen Polynomialnullbedingungen werden zudem unabhängig für jedes Produkt geprüft. **Auch unbedingte Transporterstarrheit ist somit widerlegt.** Die Beispiele sind nicht sparend; der eigentliche genügende Sättigungssatz U∩G_F=ℱ wird dadurch nicht widerlegt (hier u=ρ=1).

| Zeuge | m | r | dim ℱP₁ | dim ℱP₂ | dim G_F |
|---|---:|---:|---:|---:|---:|
| Einrelation (alt aus §6.2) |16|121|3|6|1|
| FQ |16|121|3|5|1|
| FP |13|100|3|4|2|

[H] **Allgemeiner Preis für bewegliche Frobenius-Transporter.** Setze p=dim G_F−ρ, K_F=dim ker(ℱ⊗P₂→V). Dann

    2 K_F ≥ 3p.                                    (FP1)

Wegen NS besitzt f∈G_F eine eindeutige Darstellung L∈ℱ⊗P₁. Die Bilder modulo x₀ bilden einen p-dimensionalen Raum V'⊆ℱ⊗span(x₁,x₂). Für jedes L gibt es L_i mit x_i L−x₀L_i im quadratischen Kern, i=1,2. Modulo x₀ enthält dessen Bild also x₁V'+x₂V'. Der Schnitt x₁V'∩x₂V' entspricht genau W'={w∈ℱ:x₁w,x₂w∈V'}; 2 dim W'≤p durch die formale Direktheit der beiden x_i W'. Daher ist der Bildrang mindestens 2p−p/2. Das ist (FP1). Diese Zeile ist eine notwendige Bedingung und wird in verify.py an den tatsächlichen Gegenproben kontrolliert.

### 6.4 Der richtige Einrelations-Sättigungssatz [H]

Trotz FP gelingt die Konsequenz aus L=3ρ für ρ=1. **Satz S1:** Falls ρ=1 und L=3, dann u=1.

Sei f₀ eine Basis von ℱ₀, Bφ=span ℓ_i f₀. Wegen (D2) ist Γ₀ auf Bφ injektiv, also Bφ∩U₀=0. Weil L=3, enthält Bφ bereits alle ℓ_i U₀. Normiere mit λ≠0; alle h∈U₀ haben Träger innerhalb des Trägers I von f₀ (aus λh∈Bφ). Sei P=span der drei normierten Koordinatenfunktionen a_i auf I; dim P=3 nach NS, 1∈P. Für h∈U₀ setze r=h/f₀ auf I. Aus ℓ_i h∈Bφ folgt rP⊆P.

Angenommen r nichtkonstant. Für jede verschiedene Stellewertklasse I_j von r ist die Indikatorfunktion 1_{I_j} ein Polynom in r (Lagrange-Interpolation über den verschiedenen r-Werten). Sie erhält also P. Damit zerfällt P in die direkte Summe der P_j=1_{I_j}P. Jede Klasse ist nichtleer und enthält die Indikatorfunktion; dim P_j≥1. Es gibt höchstens drei Klassen. In einer Klasse mit dim P_j=1 sind alle normierten Richtungen a_i konstant. Auf Ω bedeutet das einen einzigen binären A-Label: für zwei Rang-zwei-Paare (u,v),(u′,v′) ist die Proportionalität der generischen Vektoren u+s v und u′+s v′ nur möglich, wenn diese Paare identisch sind. Denn der Koeffizientenvergleich im Kreuzprodukt gibt u′=u, v′=v (beide u,v unabhängig und binär). Folglich ist λ auf dieser Klasse konstant und nichtnull.

- Bei drei Klassen sind alle P_j eindimensional; dann f₀=λ f₀ Σ_j (1/λ)|_{I_j} 1_{I_j}∈Bφ. Das widerspricht f₀∈U₀ und Γ₀|Bφ injektiv.
- Bei zwei Klassen ist mindestens eine eindimensional, etwa I₁. Subtraktion des r-Wertes der anderen Klasse von r ergibt eine nichtnull Konstante mal 1_{I₁}. Daher ist h−r|_{I₂} f₀ eine nichtnull Kombination in U₀, aber auch in Bφ, weil 1_{I₁}∈P und λ auf I₁ konstant. Wieder Widerspruch.

Also r konstant, jedes h∈U₀ ist proportional zu f₀. Damit u=1. Dieser Satz schließt die Sättigung (ρ,L,u)=(1,3,u>1) aus, OHNE falsche allgemeine Frobenius-Transporterstarrheit. Er gilt bei beliebiger Breite, liefert aber noch keine quantitative Mehrrelationsschranke für das Verhältnis u/ρ bei großer ρ.

## 7. Abbruchpunkt und konkretes nächstes Ziel

[H/N] Die neue Steigungsschlussarithmetik lässt die folgende ganzzahlige Ecke zu:

    m=43405, k=4766, g=e=0, d=q=252, D=u=504,
    ρ=245, t=99, K=5256, L=735, M=792, η=678.

Alle Zeilen des Zertifikats sind erfüllt, die Identität wird zur Gleichheit. Auch die neue Nebenbedingung 3K≤n+6ρ hält (n=14550, rechte Seite 16020, linke 15768). Diese Ecke ist kein Verfahren. Insbesondere erzeugt die Binärüberdeckung keine neue kleine Profilklassifikation im Alleingang.

Die Gleichheit erzwingt insbesondere L=3ρ: **Der gesamte UP₁-Raum wird schon von ℱP₁ erzeugt.** Damit hängt die nächste Steigungsverbesserung an einem neuen Transporterproblem innerhalb des Frobenius-Raumes, nicht an noch mehr Breitenfällen. Die naheliegende unbedingte Grad-2-Injektivität und die unbedingte Transporterstarrheit wurden in §6.3 gezielt widerlegt. §6.4 zeigt jedoch, dass bei einer einzigen Relation eine zusätzliche, echte Ausgabekernbedingung ausreicht. Im Mehrrelationsfall müssen die ρ Basisrichtungen gemeinsam behandelt werden: analog zum Sättigungssatz ist Bφ≅F³⊗ℱ₀ durch Γ₀ injektiv; jede zusätzliche h-Richtung ist in der gemeinsamen Prolongation, aber liegt nicht im Ausgangsbild Bφ. Ein bloßer Gradpreis unabhängig von dieser Lage reicht nicht.

**Was sich ergibt (V, drei Punkte):**
1. Primär A2/B1/C fremd gegenlesen und als gemeinsame Lean-Basis für H- und Defektquotientenprofile einsetzen. Die Koeffizientenbasis ist ein natürlicher Ersatz für mehrere alte Relationstyp-Register; genauer Umfang erst nach Abgleich der tatsächlichen Hypothesen spezifischer Profile. 
2. Den neuen Satz D und das winzige lineare Zertifikat separat gegenlesen. Für weitere Steigung zuerst die Gleichheit L=3ρ quantitativ destabilisieren: den Satz S1 zusammen mit FP1 zu einer Mehrrelationsschranke ausbauen, dabei Γ₀-Injektivität auf Bφ einbeziehen; keine zusätzliche reine LP-Rechnung.
3. Die konstruktive Gegenprobenmethode jetzt gezielt auf gekoppelte lineare UND quadratische Relationen erweitern. Bestünde das Gegenmodell sogar bei r<5m, wäre es wesentlich stärker. Keine solche Ersparnis erreicht. Die Beispiele sollen besonders verhindern, dass genuine Nichtlinearität aus leeren Sparblöcken versehentlich als allgemein ausgeschlossen wird.

**Urteil zum Moonshot:** Kein Sechzehnersatz und keine neuen exakten Einzelränge. Dafür ein breitenunabhängiges Relationsstrukturtheorem mit einem gemeinsamen Ausgaberang, eine (kleine, aber echte) globale Steigungsverbesserung, ein Einrelations-Sättigungssatz und reproduzierbare nichttriviale Gegenproben. Priorität für Claude: §2–3 vor der Schlussarithmetik; dort ist das größere langfristige Einsparpotential für Lean.
