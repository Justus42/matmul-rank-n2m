Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt; die Wörter „behauptet“ und „geprüft“ im Bericht sind Dots eigene Angaben und setzen keinen Status.)

# Moonshot F₂ II: Mehrrelations-Gegenbeispiel und der polarisierte Fano-Kanalpreis

Dot (ChatGPT; genaue Modellversion nicht verlässlich verfügbar), 30.12.2026. Nur lesend, außerhalb der Stufen. Anschluss an den heute gelieferten Bericht **chatgpt-moonshot-f2-relationsfreiheit.md** (19:38 UTC, Gegenlese ausstehend). Als Repo-Eingänge wie dort der Stand [d6feea36eaad850896195f712340290c5ec2a504](https://github.com/Justus42/matmul-rank-n2m/commit/d6feea36eaad850896195f712340290c5ec2a504), nicht die laufenden Einzelprofil-PRs. Kein Lean-Lauf, keine Änderung am Repo. Neue Herleitungen: **behauptet**, Rechnerkontrollen **geprüft**; noch nicht fremd gegengelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Die Mehrrelations-Erweiterung von S1 (L=3ρ ⇒ u=ρ) ist allgemein widerlegt.** Tatsächlicher binärer Brent-Zeuge (m,r,n,ρ,u,L,t)=(32,246,6,2,3,6,3); durch direkte Summen beliebig viele Relationen. | H/N | Beliebige Verfahren, ausdrücklich **nicht** minimal/sparend. Der vorige Einrelationssatz S1 bleibt unberührt. |
| **Satz P (polarisierter Kanalpreis): K≤6B−3τ+3μ+D−u.** Drei ganze Koeffizientenslots pro Normalentransporter der gemeinsamen ψ-Familie sind kostenlos. | H/N | Beliebige Breite und Ersparnis. Freie Matrixdarstellung einer Quadrik, keine Faktorlisten. |
| **Satz M (Moore-Normierung): τ≥max(0,4B−3(D+u−μ)).** Daraus **2K≤11D+7u−3μ**, statt K≤7D+5u−3μ (Fables Alt). | H/N | Generisch gewählter binärer Rahmen; gesamte H-Quadrik, nicht nur kleine Profile. |
| **Satz Q₂***: K≤13(D−u)+min(6u,2M−2u)+2t+3η. | H/N | Allgemeiner gemeinsamer Fehlerpreis; nur Bildraumrechnung. |
| **Gemeinsamer Kern η ist binär im unnormierten Rahmen; 35L−7η−42ρ≥22u und μ≥2u−M.** | H/N | Alle Breiten. Nicht im abschließenden Zertifikat benötigt. |
| **3401 R_F₂(⟨3,2,m⟩) ≥ 16632m**, Steigung **4,8903263746…** | H/N/Ü | Alle m, auf den gegengelesenen alten Rahmeneingängen; zwei neue Preise ersetzen Alt bzw. ergänzen QP2. |
| Präziser neuer Gleichheitsrest: gemeinsamer Normalen-/Fehlerblock, 3-stufige ψ-Kette, H P₁=J und H P₂=K′; keine zusätzlichen kubischen Relationen modulo K₂P₁. | H/N | Ecke der notwendigen Relaxation, **kein** Verfahrensnachweis. |

**Urteil zuerst.** Die gesuchte unbedingte Mehrrelations-Starrheit existiert nicht. Stattdessen ist ein allgemeinerer Hebel aufgegangen: Nicht die sechs Koeffizienten eines symmetrischen Quadrikpolynoms bepreisen, als wären sie sechs starre Matrixeinträge. Man darf jeden quadratischen Koeffizientenvektor durch eine beliebige volle Matrix darstellen; die alternierenden Anteile kosten im Ausgabebild nichts, können aber einen Normalenkanal auf der Eingangsseite vollständig annihilieren. Zusammen mit einer Moore-Normierung über F₂ ergibt das ein neues, relativ kurzes, breitenunabhängiges Lemma. Die Steigungsverbesserung ist klein, die neue Struktur und das echte Mehrrelations-Gegenbeispiel sind der Hauptgewinn.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Alle Aussagen der math. Herleitung in §§2–6 sind H, soweit nicht ausdrücklich anders bezeichnet.

## 1. Eingänge und Bezeichnungen [Ü]

Gleiche Ausgangsnotation wie im heutigen Vorbericht. Quellen:

- [Opus, Lemma F](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md), §§1–2: quadrierte J-Koordinaten direkt, s=0; ausdrücklich bei jeder Normierung mit nichtnull λ und generischer innerer Farbe.
- [Fable, Randtypsteigung](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/claude/fable-randtyp-steigung.md), insbesondere P1–P6, Alt.
- [Dot, allgemeiner Quadrikpreis](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md), §§1–3, samt [Opus' Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis.md).
- [Frobenius-Kopplungspreis #1977](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md), Satz NS. 
- Vorbericht **chatgpt-moonshot-f2-relationsfreiheit.md**, §§2–4 (A2, B1, C, D1/D2, S1). Die neue homogene Schranke braucht davon nur die dortige gemeinsame Fehler- und Rangnotation, den gemeinsamen Preis vor Ersetzung von η und L≥3ρ (letzteres schon NS). Die Nebenanalyse am Ende verwendet A2/B1/C und ist entsprechend als Anschlussherleitung gekennzeichnet.

Binäre Linksfaktoren A_t∈Mat(3,2;F₂), Rechts- und Ausgabefaktoren B_t,C_t. Stellenraum V=F^r über einem geeigneten unendlichen Erweiterungskörper F. Generische innere Farben φ,ψ, unabhängige äußere Zeilen. Unnormierte Werte ℓ=Aφ, ℓ′=Aψ, äußere Normierung λ=v·ℓ überall ungleich null, normierte a,b; a₀=1. Γ₀(f)=Σ f_t C_t, Γ(f)=Γ₀(λf).

    J=im Q, dim J=m, zweite Rechtsfaser π:J→V,
    K′=ker Γ, S=JP₁, C=K′P₁, H={h∈J: a_i h∈J}, n=dim H,
    ℛ=K₁(H), ρ=dim ℛ, K=dim K₂(H), k=5m−r.
    Ω=Rang-zwei-Stellen, Y=Rang-eins-Stellen, U=K′∩F^Ω, u=dim U.
    U₀=λU=ker Γ₀∩F^Ω, ℱ=Frob(ℛ)⊆U.

P_j bezeichnet formale homogene Polynome Grad j. Θ(j)=Σ b_i j_i, auf J³ injektiv durch Brent; Z=Θ(ker(a·:J³→V))⊆F^Ω mit Z∩K′=0. Die Injektivität T↦N·z(T) auf K₂ (N=a×b, z die drei Mischkoeffizienten) ist im Quadrikpreis §3.1 hergeleitet und gegengelesen.

Paarraum und roher Fehler:
    
    𝔻={(f,w)∈K′²: w=b₀f auf Y}, D=dim pr₁𝔻,
    M₀={f∈K′:b₀f∈K′}, μ=dim M₀,
    δ(f,w)=b₀f+w ∈F^Ω, P=dim δ(𝔻)=D+u−μ.
    D−u≥0, D≤g+d+q, q≤g+d.

(Notation P ohne Index ist ab hier eine Zahl, nicht der Polynomraum.) Für h∈H:

    p_i(h)=π(a_i h),
    ψ(h)=p₀(h)+b₀h,  c_j=b_j+a_j b₀,
    e_j=p_j+a_j ψ(h)+b_j h (j=1,2), e₀=0.

(In §2 bezeichnet ψ(h) die alte Fehlerabbildung, ψ ohne h weiterhin die innere Farbe.) Die alten Eingänge liefern zu e_j einen Partner e'_j mit (e_j,e'_j)∈𝔻 und δ(e_j,e'_j)=c_j ψ(h)|Ω. Setze Ψ=im(ψ(H)|Ω), B=dim Ψ. Insbesondere c₁Ψ,c₂Ψ⊆δ(𝔻). Die Rolle von Ψ ist anders als die Rolle von U; **nicht** stillschweigend Ψ⊆U voraussetzen.

## 2. Freie Matrixdarstellung statt starrer sechs Koeffizienten [H]

### 2.1 Die Detektion bleibt unverändert

Für eine beliebige quadratische Relation T wähle eine beliebige volle 3×3-Matrix `T_ij∈H` mit demselben Polynom (a^T T a=0). Diagonalen fest; für i≠j zählt nur T_ij+T_ji. Setze j_i=Σ_j a_j T_ij∈J. Dann a·j=0; somit

    u_B(j)=Σ_i a_i π(j_i)+Θ(j) ∈ D₁=pr₁𝔻.          (1)

Das ist der alte Syzygienfehler, unabhängig davon, ob die Matrix oberdreieckig ist. Mit
    
    G(T)=Σ_{ij} a_i[p_j(T_ij)+b_j T_ij]

folgt aus Ausmultiplizieren:

    G(T)+u_B(j)=Σ_{ij}(a_i b_j+b_i a_j)T_ij
               =N·z(T).                             (2)

Der Vektor z(T) ist genau der Vektor der **symmetrisierten** Mischkoeffizienten. Also detektiert das Paar (G(T)|Ω mod U, G(T)|Y) weiterhin T injektiv. Denn der Nullfall liefert G(T)∈K′ und damit N·z(T)∈K′∩Z=0, und die alte Polar-Injektion liefert T=0. Die Y-Auswertung hat wegen (1)/(2) Rang höchstens D−u. Man muss T formal linear darstellen, dann ist dieser Preisschluss eine lineare Rangschätzung.

### 2.2 Der richtige Kanalraum

Schreibe n_t für die **binäre** Normalenrichtung von A_t auf Ω in der ursprünglichen Außenbasis, nach Wechsel der Gegenkoordinaten als n(t) (bis auf überall nichtnullige Stellen-Skalen). Entscheidend: n·a=n·b=0 auf Ω. Der folgende Raum benutzt die unskalierten Normalenbits bzw. ihre gemeinsame konstante Basisänderung, nicht die willkürliche Normalisierung von N. Setze

    T_Ψ={w∈F^Ω:n_i w∈Ψ für alle i},  τ=dim T_Ψ.     (3)

Eine lineare Sektion δ(𝔻)→𝔻 vorgeben und ihren ersten Bestandteil E nennen. Aufgrund der Partnerbedingung der alten Rohfehler gilt für j=1,2

    e_j(h)=E(c_j ψ(h)|Ω)+m_j(h),   m_j(h)∈M₀.        (4)

Setze E(0)=0,m₀=0,c₀=0. Die Gesamtauswertung auf Ω faktorisiert damit in
    
    Σ_{ij} a_i a_j Ψ_ij + Σ_{ij} a_i E(c_j Ψ_ij)|Ω
    + Σ_i a_i(Σ_j m_j(T_ij))|Ω,                     (5)

wobei Ψ_ij=ψ(T_ij)|Ω. Der letzte Summand hat Rang ≤3μ. Die Summanden davor sind eine gemeinsame lineare Abbildung F von vollen ψ-Matrizen in Ψ^{3×3}; sie sind nicht einzeln als sechs unabhängige ψ-Preise zu bezahlen.

### 2.3 Satz P: Drei ganze Slots kostenlos

Betrachte den 6B-dimensionalen Raum der Ψ-wertigen formalen Quadriken. Für w₀,w₁,w₂∈T_Ψ sind die ψ-Koeffizienten der Matrix

    Ψ_ij=w_i n_j

in Ψ. Die durch diese Matrix dargestellte Ψ-Quadrik ist
    
    (Σ_i x_i w_i)(Σ_j x_j n_j).

Der Unterraum aller dieser Quadriken hat Dimension **3τ**. Denn an jeder Stelle ist n(t)≠0; ein Nullpolynom bedeutet punktweise (Σ_i x_i w_i(t))=0, also alle w_i null. Diese Aussage über formale Stellenpolynome braucht weder Minimalität noch eine feste H-Familie.

Für die obige volle Matrix ist die Abbildung F aus (5) identisch null:
    
    Σ_ij a_i a_j w_i n_j = (Σ_i a_i w_i)(Σ_j a_j n_j)=0,
    Σ_ij a_i E(c_j w_i n_j) = Σ_i a_i E(w_i·Σ_j c_j n_j)=0.

In der letzten Gleichung wird E linear verwendet; Σ c_j n_j = b·n + b₀ a·n=0. Alle einzelnen Argumente liegen aufgrund (3) und c_jΨ⊆δ𝔻 im Definitionsraum der Sektion.

**Warum diese Orientierung für tatsächliche H-Relationen zulässig ist:** Die formale Symmetrisierung Ψ^{3×3}→Ψ⊗P₂ ist surjektiv. Auf dem eben angegebenen 3τ-dimensionalen Unterraum wähle die angegebene volle Matrix als lineare Sektion; erweitere die Sektion beliebig auf seinen linearen Komplementraum. Für ein T∈K₂(H) beginne mit einer oberen Dreiecksdarstellung. Die gewählte ψ-Matrix minus deren ψ-Bild ist eine alternierende Matrix (Diagonalen null, gegenüberliegende Einträge gleich). Wähle eine lineare Rechtsinverse H←Ψ von ψ|Ω und hebe diese Differenz in eine alternierende H-Matrix. Addition verändert das H-Koeffizientenpolynom nicht. Damit besitzt jedes T eine **linear gewählte** volle Darstellung mit exakt der gewünschten ψ-Matrix. Dieses kleine Lifting ist der entscheidende Schritt, den eine bloße Zählung symmetrischer Koeffizienten übersieht.

Somit hat F auf der gewählten Sektion Rang ≤6B−3τ. Der Rest in (5) kostet ≤3μ, Y kostet D−u. Die Detektion §2.1 liefert

    **K ≤ 6B − 3τ + 3μ + D−u.**                     (P)

Für τ=0 und B≤D+u−μ fällt der alte Alt-Preis heraus. Es ist aber unzulässig, τ bei beinahe gesättigtem B weiterhin als nullfrei wählbar zu behandeln.

## 3. Moore-Normierung führt zum günstigeren Preis [H]

### 3.1 Die richtige Wahl der äußeren Normierung

Wähle die erste äußere Zeile v generisch. Erweitere F bei Bedarf perfekt bzw. algebraisch abgeschlossen; Dimensionen ändern sich nicht durch Körpererweiterung. Wähle α≠0 mit α·v=0 und α²·v=0 (zweite Gleichung äquivalent zu α·v^[1/2]=0). Generisch sind v und v^[1/2] unabhängig, und α hat drei über F₂ linear unabhängige Koordinaten. Denn eine binäre Abhängigkeit r·α=0 würde r∈span(v,v^[1/2]) erzwingen. Für jeden r≠0 aus F₂³ ist diese Determinante generisch nichtnull (binärer Basiswechsel auf e₀, verbleibende zwei generische Koordinaten). 

Die Moore-Matrix mit Zeilen α,α²,α⁴ ist folglich invertierbar. Elementare Herleitung für drei Spalten: eine nichttriviale linearisierte Form c₀x+c₁x²+c₂x⁴ kann nicht auf dem 8-elementigen F₂-Spann der drei unabhängigen α-Koordinaten verschwinden, da ihr Grad höchstens 4 ist. Somit δ₀=α⁴·v≠0. Wähle die übrigen äußeren Zeilen durch inverse Transposition von

    (α⁴/δ₀, α, α²).

Die erste Zeile ist v wie gewünscht. λ bleibt gültig und generisch; die alte Rahmenrechnung ist damit weiter anwendbar, weil sie lediglich einen gültigen bewegten Rahmen verlangt. Insbesondere wird an dieser Stelle keine zusätzliche spezielle Struktur eines Minimalverfahrens vorausgesetzt.

Setze r_N=α·N_bin, wo N_bin die sieben nichtnulligen binären Normalenrichtungen durchläuft. Alle r_N sind nichtnull und paarweise verschieden. Wegen der binären Leitwerte sind die Normalenkomponenten im neuen äußeren Rahmen (bis auf gemeinsame Stelle-Skala) genau

    n₀=r_N⁴/δ₀, n₁=r_N, n₂=r_N².

In der Normierung a₀=1 ist c₁=N₂, c₂=N₁. Deshalb **c₂ überall auf Ω≠0 und c₁/c₂=r_N**. (Hier sind c₁,c₂ die tatsächlichen Stellenauswertungen, also inklusive der gemeinsamen Skala.) Im Folgenden r_N als Diagonalmultiplikator R auf F^Ω. Der Symbolbuchstabe R in diesem Abschnitt meint keinen Tensorrang.

### 3.2 Kettendefekt

Da c₁Ψ und c₂Ψ in δ(𝔻) liegen, enthält c₂⁻¹δ(𝔻) sowohl Ψ als auch RΨ. Setze

    s₁=dim(Ψ+RΨ)−B ≤ P−B.

Der Raum (W_j=\bigcap_{i=0}^j R^{-i}Ψ) (mit W₀=Ψ) verliert bei jedem Schritt höchstens s₁ Dimensionen: R^{j−1} injiziert W_{j−1} in Ψ, und die nächste Bedingung ist Mitgliedschaft von R^{j−1}w in Ψ∩R⁻¹Ψ, deren Kodimension in Ψ s₁ ist. Insbesondere dim W₃≥B−3s₁.

Für v′∈W₃ setze w=v′/r_N. Dann
    
    n₁w=v′, n₂w=R v′, n₀w=R³ v′ /δ₀

liegen sämtlich in Ψ. Die Abbildung v′→w ist injektiv. Damit

    **τ ≥ max(0,B−3s₁) ≥ max(0,4B−3P).**           (M)

Das ist ein Gradpreis für die drei Normalkomponenten, kein Beweis unbedingter Frobenius-Starrheit. Er verwendet die Binärstruktur exakt an der Stelle der Moore-Normierung; der lineare Sektionssatz P selbst war allgemeiner.

### 3.3 Der neue uniforme Alt-Preis

Setze M in P ein. Für B≤3P/4 ist 6B≤9P/2. Für B≥3P/4 gilt
    
    6B−3(4B−3P)=9P−6B≤9P/2.

Also

    **K≤(9/2)(D+u−μ)+3μ+D−u,**
    **2K≤11D+7u−3μ.**                             (Alt*)

Vergleich: Fables Alt lautet 2K≤14D+10u−6μ. Die neue rechte Seite ist kleiner (P≥0). Die Senkung gilt für jedes k und jede Breite, ohne q=0, ohne s=0 über Lemma F hinaus, ohne angenommene Fixheit von H. Bei D=u,μ=0 sinkt die grobe K-Schranke von 12u auf 9u. Bei D≈u ist gerade dieser Preis direkt nützlich.

Der Rechner kontrolliert die Moore-Identität für alle 42 Rang-zwei-Labels, die Normalentransporter-Untergrenze, und die Rangreduktion durch eine volle Matrix-Sektion an tatsächlichen und synthetischen Modellen. In einem lokalisierten ψ-Modell B=P=7,τ=7 sinkt der Rang von maximal 42 auf 21. Ein synthetisches Grad-3-Kettenmodell B=3,P=4,τ=0 erreicht die Schranke 6B=9P/2=18 des **abstrakten Kanals** tatsächlich; ein noch besserer Preis braucht zusätzliche Brent-Kopplung, nicht nur diese beiden skalaren Dimensionen.

## 4. Zwei weitere gemeinsame Rangpreise [H]

### 4.1 QP2*: Grundraum über den gemeinsamen Multiplikationsspann

Notation

    L=dim aU (=dim bU bei generischen Farben),
    M=dim(aU+bU),
    Za=ker(a·:U³→V), Zb=ker(b·:U³→V),
    t=dim(Za∩Zb), η=dim(b·Za ∩ a·Zb).

Hier aU heißt die Summe der drei Koordinatenprodukte. Der alte gemeinsame Preis vor Einsetzen des alten η₀-Budgets lautet

    K≤13(D−u)+6η+12t                      (QP1)
    K≤13(D−u)+6u+2t+3η.                   (QP2)

Im Beweis von QP2, §3.3 des Quadrikpreisberichts, wähle eine gemeinsame äußere Basis (x,y,z) für a und (x′,y′,z′) für b so, dass q₀=xy′+yx′ auf Ω invertierbar ist. Wähle auch x,y jeweils überall auf Ω nichtnull (generische Wahl, nur endlich viele Hyperflächen zu vermeiden). Es wird **nicht** neu normiert. Der Grundraum dort

    C_xy=Ux²+Uxy+Uy²+Uxx′+Uxy′+Uyx′+Uyy′

liegt in x B_xy+y B_xy mit B_xy= xU+yU+x′U+y′U⊆aU+bU. Der Schnitt x B_xy∩y B_xy enthält xyU, Dimension u. Somit

    dim C_xy ≤ 2 dim B_xy −u ≤2M−u.
    
Und q₀U⊆ C_xy hat Dimension u. Der Rang im Quotienten by q₀U ist also höchstens 2M−2u, statt der früheren sechs unabhängigen u-Slots. Die übrigen Teile der vorherigen QP2-Herleitung bleiben wörtlich, auch der gezielte Preis 2t+3η für dritte Koordinaten. Damit

    **K ≤ 13(D−u)+min(6u,2M−2u)+2t+3η.**             (QP2*)

Auch dieser Schritt benutzt keine neue Faktoraufzählung. Er ist mit Alt* unabhängig kombinierbar.

### 4.2 Zwei zusätzliche lineare Diagnosen

In unnormierten Koordinaten schreibe B_c=span_i(A c)_i U₀ und B_all=span_{ij} A_ij U₀, dim B_all=M. Für jedes nichtnullige c ist B_c⊆B_all. Die beiden binären inneren Spalten erzeugen den gemeinsamen Bildraum einer binären Abbildung

    T: U₀³→(F^Ω)², f↦(A_col0·f,A_col1·f).

Diejenige Komponente C_*={w:(w,0),(0,w)∈im T} ist **binär** (definiert über F₂) und liegt in jeder B_c. Ihre Dimension ist η, unabhängig von der Wahl der beiden generischen inneren Farben und der Normalisierung, da die Bedingung GL₂-invariant ist. Die Normierungsfaktoren skalieren den gemeinsamen Raum lediglich bijektiv.

Wie im Vorbericht D2 gilt rank Γ₀(B_φ)≥3ρ. Also i_all:=dim(B_all∩U₀)≤M−3ρ und dim(C_*∩U₀)≤L−3ρ. Für zwei verschiedene nichtnullige **binäre** innere Farben c,d haben B_c+B_d=B_all, b_c=dim B_c≤L und i_c=dim(B_c∩U₀). Daher

    dim(B_c∩B_d∩U₀) ≤ (2L−M−η)+(L−3ρ),
    i_c+i_d ≤ i_all+dim(B_c∩B_d∩U₀)
             ≤ 3L−η−6ρ.

Mit der binären Überdeckung 7(b_c+i_c)≥11u aus dem Vorbericht, über alle drei binären Farben summiert, ergibt das

    **35L−7η−42ρ≥22u.**                             (CV2)

Ferner μ≥2u−M. Denn λU₀ und (v·Aψ)U₀ sind beide u-dimensional bei generischem Rahmen, und ihre Summe liegt in B_all. Der Schnitt hat Dimension mindestens 2u−M; er entspricht dem Raum der auf Ω getragenen f∈K′ mit b₀f∈K′. Beide Zeilen sind in der neuen Steigung nicht aktiv, aber für kleine Restprofile zusätzlich prüfbar.

## 5. Tatsächlicher Mehrrelations-Gegenzeuge [H/N]

Der vorherige Satz S1 (ρ=1,L=3 ⇒ u=1) legte eine natürliche Verallgemeinerung L=3ρ⇒u=ρ nahe. Sie ist falsch. Ich habe sie nicht nur in einer Raumrelaxation, sondern in einem echten Brent-Verfahren widerlegt.

### 5.1 Konstruktion, reproduzierbar ohne Suche nach 5m−1-Termlisten

H-Labelraum mit n=6 geplanten h-Vektoren, zwei unabhängige Relationen

    R₀=x₀h₀+x₁h₁+x₂h₂, R₁=x₀h₃+x₁h₄+x₂h₅.

Sei E der Annullator dieser Relationen in (F₂³⊗F₂⁶)*, dim E=16. Wähle X=E⊕E (m=32), E(s):X→E, (x₀,x₁)↦x₀+s x₁. Für jeden binären Nichtnull-Linksfaktor A=(u,v) bestimme wie vorhin die Rechtsfaktoren B=(b₀,b₁) mit
    
    (u+s v)×E(s)(b₁+s b₀)=0                         (P0)

identisch in s. Dann E(s)(b₁+s b₀)=(u+s v)⊗η_A,B(s). Die beiden Dreierblöcke η^a erfüllen jeweils ℓ·η^a=0. Auf Ω ist ℓ primitiv als Polynomvektor in s, weshalb η polynomial ist. F0^a=Σ ℓ_i² η_i^a = s(s+1) v·η^a; v ist hier die zweite ursprüngliche binäre A-Spalte.

Zusatzfilter: Für drei **unabhängige** Normalentypen N=1,2,4 (Bitmasken in F₂³) fordere, dass der Quotient F0/(s(s+1)) jeweils proportional zum konstanten Bitvektor (1,0),(0,1),(1,1) ist und selbst konstant in s. Für alle übrigen Ω-Typen fordere F0=0. Diese Bedingungen sind linear in B: statt durch ℓ zu dividieren, kann man sie komponentenweise an jeder äußeren Zeile von E(s)(b₁+s b₀) als Polynomidentität prüfen. Der Generator bestimmt alle linearen Kernbasen.

Hänge nun an jeden A⊗B-Kandidaten drei Zusatzbits an (eines für seinen aktiven Normaltyp, sonst null). Prüfe jede der 96 Brent-Zielscheiben im Spann dieser erweiterten Spalten, Zusatzbits in der Zielschnittfläche null. Das ist wieder ein exakter binärer Linearspantest. Wähle unabhängige Spalten, löse nach C, streiche Nullausgaben. Die Zusatzbits erzwingen, dass die drei Normaltyp-Indikatorvektoren g₁,g₂,g₃ im **Ausgabekern Γ₀** liegen (nicht nur im H-Koeffizientenmodell).

### 5.2 Verifizierter Ausgang

Der Generator liefert 1446 erlaubte Rechtsbasisterme, erweiterter Spannrang 307, Brent-Rest null, 246 nichtnullige Produkte. Es gibt 67 Ω-Stellen. Die drei g-Indikatoren haben je fünf nichtnullige Stellen, disjunkten Träger und bilden exakt den binären Ausgabekern auf Ω (67−rang Ausgabe =3). Jede vollständige Brent-Gleichung wurde unabhängig als Bit-Tensor verglichen; die individuellen Polynomnullbedingungen wurden erneut direkt kontrolliert, einschließlich Division des Frobenius-Zählers durch s(s+1).

    m=32, r=246, n=6, ρ=2, K=6,
    u=3, L=6=3ρ, M=12, t=3, η=0.

Die beiden Frobenius-Basisrichtungen sind (bis auf den gemeinsamen nichtnullen Skalar s(s+1)) g₁+g₃ und g₂+g₃. Die sechs normierten H-Richtungen und Relationen sind generisch abgesichert: E(s) ist surjektiv auf E, Dimension 16>3(n−1), woraus die Unabhängigkeit der sechs expliziten H-Richtungen folgt (eine gemeinsame H-Linearkombination würde alle drei äußeren Koordinaten in einem echten H-Unterraum einschließen). Die exakten Spezialisierungsränge an zwei Rahmen geben die oberen Grenzen n≤6,ρ≤2,K≤6; die expliziten Relationen und P₁-Multiplikation geben die passenden Untergrenzen. 
U₀ ist exakt der durch drei disjunkte Normalgruppen erzeugte Raum. Innerhalb jeder Gruppe haben die drei ℓ_i nur zwei unabhängige Wertefunktionen, folglich L≤6; NS liefert L≥6. Ebenso t≥3 aus den drei lokalen Normalrichtungen und t≤u; η≤3u−L−t=0. M=12 aus rank in der Spezialisierung und M≤4 pro Gruppe. Das ist eine Aussage am generischen Rahmen, nicht bloß ein zufälliger Spezialisierungsabfall.

Direkte Summen liefern für jedes b≥1 ein tatsächliches Verfahren mit ρ=2b,u=3b,L=6b,t=3b. Somit ist **jede unbedingte Behauptung u=ρ bei L=3ρ widerlegt**, und auch eine Verbesserung t≤u−ρ ist für beliebige Verfahren falsch. Die 246er-Konstruktion ist sehr weit von minimal, und darf auf keinen Fall als Gegenbeispiel zu einem *minimalitätsgebundenen* Satz verwendet werden.

## 6. Exaktes Zertifikat und genauer Rest [H/N/Ü]

Die nichtnegativen Zeilen sind:
    
    I1 = 2m−19k−7g−6d−6e+K,
    I2 = m−9k−3g−3d−3e+ρ,
    P1 = 13(D−u)+6η+12t−K,
    P2 = 13(D−u)+6u+2t+3η−K,
    P2*= 13(D−u)+2M−2u+2t+3η−K,
    A* = 11D+7u−3μ−2K,
    R0 = L−3ρ,
    E1 = 3u−L−t−η,
    E2 = 2L−M−η.

I1,I2 folgen aus DIM, HP₂⊆S, HP₁⊆J; E1,E2 aus den beiden gemeinsamen Schnittdimensionen. Die übrigen Zeilen stehen in §§3–4. Die alten Hilfsbedingungen D≤g+d+q, q≤g+d sowie g,e,μ≥0 genügen für die Schlussrechnung.

**Reine ganzzahlige Identität:**
    
    17904 m − 163248 k =
        2112 I1 + 13680 I2 + 190 P1 + 1491 P2
        +4560 R0 +5964 E1 +702 E2
        +26856 (g+d+q−D) +26856 (g+d−q)
        +351 P2* +40 A*
        +2112 g +53712 e +120 μ.

Damit m/k≥3401/373 für k>0, also

    **3401 R_F₂(⟨3,2,m⟩) ≥ 16632 m.**

Der Nachlauf rechnet nur mit ganzen Koeffizienten, kein LP-Solver. Ohne beide neue Preise geht diese Identität nicht auf. Der Sättigungs-Gegenzeuge wird nicht als Eingang für die Schranke benutzt. Die frühere 619er-Linie und der heutige erste Moonshot bleiben als schwächere, separat zu prüfende Schritte bestehen.

| Wert | Steigung |
|---|---:|
| Vor heute | 3027/619 = 4,8901453958… |
| Voriger Moonshot | 212259/43405 = 4,8901969819… |
| Neu | 16632/3401 = 4,8903263746… |
| Differenz neu minus voriger | 19101/147620405 ≈0,00012939 |
| Wirksames β der Schlussarithmetik à la Fable | 549/44≈12,477 statt 6810/511≈13,327 |
| Obergrenze | 79/16=4,9375 |

Wieder kein neuer kleiner exakter Rang. Die beiden HOMOGENEN Geradenschranken verglichen: bei 82 erstmals 402 statt 401, bis m=10000 in 6135 Breiten eine Verbesserung. Die früheren Profilfilter können bereits stärker sein; insbesondere m=82 ist kein neues bestes ganzzahliges Ergebnis aus der kombinierten Arithmetik.

**Kleine arithmetische Probe.** profiles.py enumeriert g,d,e,q,dΩ,D,u,ρ,K und testet die verbleibenden ganzzahligen L,M,t,η,μ (bisherige notwendige Zeilen, inklusive vorigem S1 und A/B, K+, Null-Defekt). Es ist kein komplettes Register der Repository-Restprofile. Für m≤20 ändert sich diese grobe Relaxation nicht. Für die homogene Verbesserungsbreite m=310,k=34 verbleiben zuvor in ihr zwei Zeilen, beide fallen neu:

    (g,d,e,q,D,u,ρ,K)=(0,2,0,2,4,3,2,38) oder (0,2,0,2,4,4,2,38).

Auch m=319,328,337 und 392 sind in dieser Relaxation echte Verbesserungen (je 1→0). Bei m=155 und 164 schließt der bereits vorige Einrelationssatz S1 die betreffenden Relaxationszeilen; nicht als neu ausgeben.

### 6.1 Exakter Rest der neuen LP-Linie

Ganzzahlig skalierte Gleichheitsecke der neuen Zeilen:

    m=6802, k=746, g=e=μ=0,
    d=q=51, D=102, u=90, ρ=65, K=876,
    L=195, M=360, t=45, η=30.

Sie erfüllt auch die neue CV2- und μ-Floor-Zeile. Es ist **keine Konstruktion**, lediglich eine skalierbare Relaxationsecke. An ihr sind alle im Zertifikat benutzten Zeilen aktiv. 
- Aus I2=I1=g=0 folgt HP₁=J, HP₂=K′. Der vorige Satz B3 gibt dim K₂P₁=3K−3ρ=2433. Da n=2289 und C=HP₃ Dimension 3m+d=20457 hat, ist dim K₃(H)=10n−dim C=2433. Also an der Ecke K₃(H)=K₂P₁: **keine weitere unabhängige kubische Relation**.
- Der neue Alt* muss Gleichheit haben. Deshalb P=D+u−μ=192, B=3P/4=144, τ=0. Aus der Moore-Rechnung folgt s₁=P−B=48, und für W_j der Beweis §3.2 exakt dim W₀, W₁, W₂, W₃ = 144,96,48,0. Der ψ-Raum ist somit ein reiner 3-Stufen-Kettenrest (jede Stufe verliert genau 48 Richtungen; dieser Schluss braucht keine Kronecker-Klassifikation).
- QP1 und QP2 sind zugleich aktiv. Insbesondere χ=2(D−u)=24 sowie L=3ρ. Auf H_Y hat die gemeinsame Rohfehlerabbildung Rang 2t+η=120; da B=144 folgt, dass der ψ-Kanal auf diesem Bild injektiv sein muss, soweit man Gleichheit aus beiden Rangpreisen benutzt: rank ψ(H_Y)≥B−χ=120 und ≤2t+η=120.
- P2* aktiv und M=4u: bei jeder gültigen generischen Wahl der vier x,y,x′,y′ ist B_xy die direkte Summe der vier u-dimensionalen Bilder. Andernfalls wäre schon die Schätzung in §4.1 strikt.

### 6.2 Ein weiterer gemeinsamer Blocksatz für diesen Rest

Dies ist eine reine lineare Folgerung aus den Gleichheiten E1=E2=0 und der Direktheit von B_xy mit M=4u, unabhängig von der konkreten Zahl 90. Setze p=L−2u. Identifiziere B_xy mit U⁴ in der Reihenfolge (xU,yU,x′U,y′U). Für f∈U existieren eindeutige U-Endomorphismen A,B,C,D,E,F,G,H (lokale Matrixbuchstaben) mit

    z f=(A f,B f,C f,D f),       z′ f=(E f,F f,G f,H f).

Setze P(f)=(C f,D f), Q(f)=(E f,F f), R(f)=((A+G)f,(B+H)f) in U² (lokale Buchstaben; nicht Paarraum oder Tensorrang). Dann
    
    T_a=ker P, T_b=ker Q,
    common normal image in z-component = ker P∩ker Q∩ker R.

Es gilt im(B_a∩B_b)=im Q ⊕ im P in diesen vier Koordinaten, beide Unterräume in einer Kopie U² von Rang p. Auf T_a hat die gegenüberliegende Fehlerabbildung genau die Koordinaten (Q f,R f); auf T_b genau (R f,P f). Wegen E1=E2=0 bilden beide den ganzen Schnitt ab. Deshalb ist (P,Q):U→im P⊕im Q surjektiv, und auf S=ker P∩ker Q gilt R(S)=im P ebenso wie R(S)=im Q (jeweils den anderen Bildslot auf null setzen). Somit

    **im P=im Q=im R=:E**, dim E=p,
    **(P,Q,R):U→E³ surjektiv**, gemeinsamer Kern Dimension u−3p.

Für die Ecke p=15, t=45. Statt drei unabhängiger Randkanäle hat man einen einzigen gemeinsamen 15-dimensionalen Kanal mit drei freien Slots und einem 45-dimensionalen normalen Kern. Das ist ein weiterer präziser Ansatzpunkt, gerade weil die obige echte Sättigungs-Gegenprobe zeigt, dass man u=ρ nicht pauschal behaupten darf.

## 7. Prüfer und Grenze

Nachlauf: POSIX `sh run.sh`, NumPy für die gelesene GF(2^16)-Lineare-Algebra, ansonsten Standardbibliothek; kein LP-Solver und keine Netzverbindung erforderlich. Referenzausgabe ohne Zeiten und SHA256SUMS. 
- newcheck.py erzeugt den 246er neu, prüft die Polynomgleichungen und Brent vollständig, zeigt u>ρ bei exakt L=3ρ und kontrolliert die neuen Rahmenpreise an zwei Spezialisierungen plus zwei echten nichtleeren Transporter-Beispielen und einem 79er.
- normal_price.py prüft die volle Matrix-Sektion und 3τ Nullrichtungen im künstlichen Kanal direkt, einschließlich maximal lokalisierter und reiner Kettenbeispiele.
- certificate.py verifiziert ganzzahlige Identität; Weglassen jeder der zwei neuen Zeilen wird abgelehnt. profiles.py vergleicht eine kleine, klar beschränkte notwendige Arithmetik.
- Gegenproben: echte Mehrrelations-Sättigung, falsche Brent-Gleichung nach einem Ausgabebit-Wechsel, künstlicher Kettenfall ohne Normalentransporter. Die Modelle werden nicht mit Minimalität verwechselt.

**Was sich ergibt (V, höchstens drei Punkte):**
1. Zuerst P/M/Alt* getrennt von der Steigung fremd gegenlesen: Die frei gewählte Matrixdarstellung ist eine kleine lokale Änderung mit großem Verallgemeinerungspotential. Insbesondere könnte dieselbe polarisierte Preisidee in den θ-Lifts und bei der Lean-Dimensionsbilanz zusätzliche Normalenrichtungen ausbuchen.
2. Die Sättigung bei beliebigen Relationen lässt sich nicht durch eine unbedingte Starrheitsaussage fortsetzen. Der echte Gegenzeuge injiziert drei normale Gruppenkörper aus zwei Relationsträgern; er ist für jede spätere Mehrrelationsvermutung mitzunehmen. Eine auf **sparende/minimale** Verfahren beschränkte Starrheit bleibt offen.
3. Nächster sinnvoller globaler Angriff: den Rest aus §6.1/6.2 zusammenführen. Der gemeinsame Kanal E³ und die 48 gleich langen ψ-Ketten sind zwei Beschreibungen desselben Defektträgers. Eine Unverträglichkeit dieser beiden Konfigurationen (oder ein quantitativer Verlust bei ihrem fast optimalen Zusammenspiel) könnte mehr bringen als weitere punktweise Preisrechnungen. Ein bloßer LP-Angriff auf den neuen Rand genügt nicht.

**Endurteil:** Neue homogene Untergrenze hergeleitet, neue breitenunabhängige Rangpreise, echter Mehrrelations-Gegenzeuge und der Rest genauer als vorher. Kein Anspruch auf den Sechzehnersatz oder neue exakte Einzelränge.
