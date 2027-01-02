Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff XI: Der Spur-null-Fluss und der quadratische Farbrelationspreis

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Referenzstand [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7), wie Nachtangriffe VIII–X. Repo nur lesend. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Kein Lean-Lauf, keine Statussetzung, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Spur-null-Fluss:** Jeder lokale Ω-Punktrelationsvektor faktorisiert kanonisch durch die 8D Spur-null-Matrizen sl₃(F₂). Die sieben Linienklassen sind (nnᵀ,n₁n₂n₃) in einem 10D-Quotienten. | H/N | Beliebige binäre Verfahren, beliebige Breite |
| Für jeden klasseninjektiven Teil Λ⁰ des lokalen Relationsraums sind die normalmarkierten Kerne n⊗K_n direkt. Der Defekt der zugehörigen Ebenenpackung Σ n⊥⊗K_n kostet höchstens σ₁ Klassenrelationen. | H/N | Auch ohne Straffheit; bei Klassenunabhängigkeit genau direkte Ebenenpackung |
| **Quadratischer Farbrelationspreis:** Mit λ₀=dim Λ⁰ und L₀ᶜ der Summe der lokalen Punkt-Farb-Relationsdimensionen gilt **36λ₀ ≤ 5L₀ᶜ**. Beim minimalen Preis 7λ₀ gibt es keine nichtnulligen lokalen Relationen. | H/N | Allgemeine Fehlerlage, keine Annahme ausgerichteter Farbbasen |
| In minimaler straffer Gegenbreite gilt **41m ≥ 414k+176l+93s+93g₂**. Insbesondere m≥414k/41≈10,09756k; bei Ω-Punktdirektheit m≥52k/5=10,4k. | H/Ü/N | Straff; neue lineare Lücke gegenüber m=10k, noch nicht m>11k |
| Ein unfarbiges Modell mit m=10, κ=1, e=0, unabhängigen 11 Klassen und direktem Punktspann existiert, fällt aber mit echter Farbkopplung. Eine ungewichtete Direktheit ΣK_n ist falsch. | N/H | Abstraktes Pfad-/Klassenmodell; kein Matrixmultiplikationsverfahren |
| Für einen einzelnen lokalen Relationsvektor bei unabhängigen Klassen sind mindestens 10 Punkt-Farb-Labels erforderlich. ≤9 Labels sowie volle Sieben-Normalenlage mit ≤12 Labels sind ausgeschlossen. | N/H | Skalare Relation (λ₀=1), keine Verallgemeinerung auf beliebige λ₀ beansprucht |
| Keine neue unbedingte Steigungszahl in r. | Grenze | Nachtwert bleibt 4317539/882847; exakte Steigung offen |

**Urteil zuerst.** Diesmal ist der bisher bloß als Dimensionszahl geführte lokale Relationsraum Λ selbst geometrisch parametrisiert. Der Übergang durch Spur-null-Matrizen ist kein Katalog und liefert eine direkte Normalenpackung. Die Farbprojektionen müssen in den lokalen Relationsräumen beinahe affine Funktionen der sieben Punkte sein. Ein Summenargument für ein quadratisches Polynom über F₂ widerspricht dieser Affinität. Es ergibt sich ein neuer quantitativer Preis, auch ohne Straffheit. In der straffen Route schließt er den gesamten unteren Rand m=10k und sogar eine lineare Umgebung davon. Der allgemeine Klassen-/Pfadtupeldefekt bleibt zu teuer, um damit schon die unbedingte Körpertrennung zu erhalten.

## 1. Notation und echter lokaler Relationsraum [Ü/H]

V=F₂³, X=F₂^m. Identifiziere V* mittels der gewählten Koordinaten mit F₂³ und schreibe P·n für die Paarung. Für Ω-Stellen (linker Rang zwei) sei L_t=n_t⊥, R_t:L_t→X linear, mit R_t(p_t)=x_t, R_t(q_t)=y_t und R_t(p_t+q_t)=x_t+y_t. Die drei Pfadfarben c=1,2,3 gehen auf die drei verschiedenen Punkte der Geraden. Bezeichne durch V₀ den Spann aller Pfade, durch D_Ω den Ω-Pfadspann und durch [c_t] die Klasse [p_t⊗y_t] modulo V₀. Sie ist unabhängig von der Wahl des geordneten Rahmens p_t,q_t von L_t: ein Rahmenwechsel permutiert die drei Punkte; die Abweichungen sind Pfade. Die Klassen spannen (V⊗X)/V₀ (Fables W3, [Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/fable-beweisarchitektur.md), Ü).

Setze o=|Ω|, κ=2m−dim V₀, σ₁=Kerndimension der Klassenabbildung C:F₂^Ω→(V⊗X)/V₀. Es gilt o=m+κ+σ₁.

Ω_n={t:n_t=n}. Definiere den **farbgetrennten** lokalen Relationsraum Λ durch

    Λ={u∈F₂^Ω: Σ_{t:P_tc=P} u_t R_t(P)=0 für alle P≠0 und c=1,2,3}.

P_tc ist der Punkt der Farbe c des Terms t. In Report VI hieß dieser Raum ebenfalls Λ. Der unfarbige Raum mit nur sieben Punktsummen wäre im Allgemeinen größer und darf für den Farbsatz nicht eingesetzt werden. Wähle Λ⁰⊂Λ komplementär zu Λ∩ker C; setze λ=dim Λ, λ₀=dim Λ⁰. Dann λ₀≥λ−σ₁. Die Wahl der Sektion ist beliebig, C ist auf Λ⁰ injektiv. In Straffheit σ₁=0 ist Λ⁰=Λ.

Sei π_n:Λ⁰→F₂^{Ω_n} der Koordinatenausschnitt, K_n=ker π_n und k_Σ=Σ_n dim K_n. Insbesondere ∩_n K_n=0. K_n ist NICHT der Kern der Pfadauswertung K_j aus X.

## 2. Der kanonische Fluss [H]

### 2.1 21 Fano-Inzidenzen, 8 freie Koordinaten

Für u∈Λ⁰ und jedes inzidente Paar (n,P) mit P·n=0 sei

    w_{n,P}(u)=Σ_{t∈Ω_n} u_t R_t(P).

Die Summe der drei w an jedem n ist null, da R_t linear ist. Die Summe der drei w an jedem Punkt P ist null, da u∈Λ. Der bipartite Inzidenzgraph der Fano-Ebene ist zusammenhängend, hat 14 Knoten und 21 Kanten. Seine Knoten-Kanten-Matrix über F₂ hat Rang13 (Spannbaum liefert 13 unabhängige Spalten; Summe aller Knotenreihen ist null). Die universelle Familie der Kantenvektoren mit diesen 14 Summenrelationen hat deshalb Dimension8.

Ein konkretes Modell dieser Familie sind die 3×3-Matrizen P nᵀ mit P·n=0. Sie haben Spur null. Die drei der gleichen Geraden summieren sich zu null, ebenso die drei der gleichen Punktinzidenz. Sie spannen den 8D-Raum S=sl₃(F₂): eine Matrix A im Annullator erfüllt Pᵀ A n=0 für alle P in n⊥; also A n∈F₂n für alle n≠0. Die drei Basisrichtungen und ihre paarweisen Summen zwingen A zu einem skalaren Vielfachen der Identität. Der Annullator im 9D-Matrizenraum ist somit genau 1D. Dimensionengleichheit mit dem universellen Graphraum liefert einen kanonischen linearen Morphismus

    Φ:S⊗Λ⁰→X, Φ(P nᵀ⊗u)=w_{n,P}(u).                 (F)

Weder gemeinsame Transporter noch ein bewegter Funktionskörperrahmen sind dafür nötig. Es ist möglich, dass Φ nicht injektiv ist. Insbesondere gilt Φ(P nᵀ⊗K_n)=0 für P∈n⊥.

### 2.2 Der Pfadquotient des Flusses

Im Raum V⊗S (Dimension24) sei D_F der Spann der P⊗P nᵀ mit P·n=0. Die sechs Koordinaten der symmetrischen Quadrate P² haben auf den sieben Punkten genau die eine Relation Σ_P P²=0 (Nacht VIII/X). Daher sind die sieben zweidimensionalen Punktblöcke P²⊗P⊥ direkt: bei einer Relation müssten alle zweiten Koeffizienten gleich einem n sein, das zu allen sieben P orthogonal ist. Das ist null. Also dim D_F=14.

Definiere Q_F:V⊗S→Mat₃(F₂)⊕F₂ durch

    Q_F(v⊗M)=( [v×col_j(M)]_{j=1}³, Σ_i v_i M_ii ).     (Q)

Die Kreuzkomponente annihiliert die Pfade. Die skalare Diagonalkomponente tut dies auch, denn Σ P_i²n_i=P·n=0. Für ein P nᵀ mit P·n=0 kann die zweite Komponente besonders einfach geschrieben werden:

    Q_F(v⊗P nᵀ)=(a nᵀ, ℓ(n)·a), a=v×P,
    ℓ(n)=(n₂n₃,n₁n₃,n₁n₂).                            (Qn)

Beispielsweise ist der Koeffizient von v₁ rechts n₁(P₂n₂+P₃n₃)=P₁n₁; ebenso für die anderen beiden. Die Kreuzkomponente hat Rang9: für festes n variieren P∈n⊥ und v und erzeugen sämtliche a, dann variiert n über drei Basisrichtungen. Für einen Rahmen p,q der Geraden n⊥ gilt p×q=n. Der Klassenvektor [p⊗q nᵀ] hat Bild (n nᵀ,n₁n₂n₃). Die Summe dieser sieben Vektoren ist (0,1): die quadratischen n nᵀ summieren sich zu null, und nur n=(1,1,1) liefert 1 im Kubikmonom. Die skalare Komponente ist also von der Kreuzkomponente unabhängig. Zusammen ergibt sich Rang10, und der 14D-Kern ist exakt D_F. Die sieben Klassenvektoren sind unabhängig, weil der einzige Relationsvektor der sieben n² die volle Summe ist, die hier nicht verschwindet.

Wir identifizieren folglich

    Q=(V⊗S)/D_F = Mat₃⊕F₂,
    C_F=Sym₃⊕F₂ = span{C_n=(n nᵀ,n₁n₂n₃):n≠0}.

Die induzierte Abbildung Q⊗Λ⁰→(V⊗X)/V₀ existiert durch (F). Sie sendet C_n⊗u auf die Summe der Ω_n-Klassen mit den Koeffizienten π_n(u), und (0,1)⊗u auf C(u). Gerade der reine Skalarkanal ist deshalb auf Λ⁰ injektiv.

## 3. Direkte Normalen und der Ebenenpackungspreis [H]

### 3.1 Normalenkerne sind gewichtet direkt, nicht ungewichtet

Betrachte eine Relation Σ_n n⊗u_n=0, u_n∈K_n. Für jedes a∈F₂³ ist (a nᵀ,ℓ(n)·a)⊗u_n im Kern der induzierten Abbildung: nach (Qn) entsteht es aus den von Φ getöteten P nᵀ⊗u_n, weil a durch Kreuzprodukte mit P∈n⊥ aufgespannt wird. Summieren liefert wegen der angenommenen Relation einen reinen Skalarkanal. Dieser ist injektiv auf Λ⁰, also Σ_n ℓ(n)⊗u_n=0. Die sechs Koordinaten der n und ℓ(n) sind die sechs quadratfreien Monome vom Grad 1 und 2 auf den sieben Punkten. Sie sind unabhängig und ihre einzige gemeinsame Relation auf den sieben Spalten ist die volle Summe. Somit müssen alle u_n gleich sein. Da ∩K_n=0, sind sie null. Wir erhalten

    **B=Σ_n n⊗K_n ist direkt, dim B=k_Σ.**             (B)

Das Argument verwendet nur die Injektivität des *gesamten* Klassenvektors auf Λ⁰, keine Unabhängigkeit aller Ω-Klassen.

### 3.2 Ebenenpackung

Die Abbildungen (Qn) auf die Teilräume V⊗K_n erzeugen im 10λ₀-dimensionalen Q⊗Λ⁰ einen Raum R der Dimension 3k_Σ: sein Matrixanteil identifiziert R mit V⊗B durch (B), da jede der drei Zeilen separat eine B-Koordinate hat. Der Raum R liegt im Kern der induzierten Abbildung (F).

Auf Q/C_F wirkt die Kreuzbildung der beiden Matrixindizes (Sym₃ ist ihr Kern, der Skalarkanal gehört bereits zu C_F). Das Bild von R ist exakt

    A=Σ_n n⊥⊗K_n.

Der Schnitt R∩(C_F⊗Λ⁰) hat somit Dimension 3k_Σ−dim A. Andererseits hat die Klassenabbildung auf C_F⊗Λ⁰ einen Kern von Dimension höchstens k_Σ+σ₁: zunächst bilden die sieben unabhängigen C_n auf die separaten Koordinaten π_n(Λ⁰) ab, mit Kern direkt Σ C_n⊗K_n; die anschließende echte Klassenabbildung hat Kerndimension σ₁ insgesamt. Daraus folgt

    **2k_Σ−dim A ≤ σ₁.**                              (AP)

Insbesondere in Straffheit ist A eine direkte Ebenenpackung. Daraus 2k_Σ≤3λ₀+σ₁. Die getrennten Normalenkoordinaten der Λ⁰ bilden einen Raum von Dimension 7λ₀−k_Σ≤o. Folglich

    **11 λ₀ ≤ 2o+σ₁.**                               (NP)

Als Nebenfolgerung in Straffheit: Für eine kollineare Normalendreiergruppe n₁,n₂,n₁+n₂ sind auch die *ungewichteten* K_n direkt: gemeinsamer nichtnulliger P senkrecht zu allen drei, dann eine Relation mit P tensorieren und (AP) verwenden. Für drei unabhängige Normale ist der ungewichtete Schluss falsch (Gegenprobe unten).

## 4. Der neue Farbpreis [H]

### 4.1 Punktrelationen und Projektionsdefekt

Für jeden P≠0 sei J_P der Raum der Koeffizienten auf allen Ω-Stellen mit P∈L_t, deren rechte Summe **für jede Farbe getrennt** null ist. Bezeichne d_P:Λ⁰→J_P die Restriktion. Sie ist injektiv: läge u in ihrem Kern, dann läge u in allen drei K_n mit P·n=0. Diese drei n summieren sich zu null; (B) erzwingt u=0. Setze

    L₀ᶜ=Σ_P dim J_P,
    Δ_P=dim J_P−λ₀≥0,
    Δ=Σ_P Δ_P=L₀ᶜ−7λ₀.

Auf J_P wirken die drei Koordinatenprojektionen E_{P,c}, die nur die Terme mit Farbe c am Punkt P behalten. Sie erhalten J_P gerade aufgrund seiner farbgetrennten Definition. Sie sind orthogonale Idempotente mit Summe Identität. Wähle eine lineare Linksinverse ρ_P:J_P→Λ⁰ zu d_P. Auf Λ⁰ definiere

    T_{P,c}=ρ_P E_{P,c} d_P,
    R_{P,c}=E_{P,c}d_P−d_P T_{P,c}.

Das Bild von R_{P,c} liegt im festen Komplement ker ρ_P der Dimension Δ_P. Also für jede Farbe c hat der gemeinsame Nullraum W_c=∩_P ker R_{P,c} Kodimension höchstens Δ.

### 4.2 Auf W_c müssen alle Projektionen affin sein

Fixiere c und u∈W_c. Für n und P∈n⊥ ist die Normalengruppenrestriktion von d_P T_{P,c}u exakt E_{n,P,c}π_n(u), wobei E_{n,P,c} die tatsächliche Koordinatenprojektion auf Ω_n ist. Für die drei P∈n⊥ summieren sich diese E zu I, weil jeder Term genau einen Punkt der Farbe c hat. Setze

    s_n=Σ_{P∈n⊥,P≠0} T_{P,c}u + u ∈ K_n.

(In allen Formeln sind Plus und Minus gleich.) Es gilt Σ_n n⊗s_n=0: bei der Umordnung tritt für jeden P die Summe der drei n∈P⊥ auf, die null ist; auch Σ_n n=0. Mit (B) folgt s_n=0 für jedes n. Da die drei Punkte jeder Geraden unabhängig zwei erzeugen und der dritte ihre Summe ist, ist über W_c die Funktion P↦T_{P,c}u+u additiv. Schreibe L_c(P) als lineare Funktion von P mit Endomorphismenkoeffizienten L_c(e_i)=T_{e_i,c}+I. Dann gilt

    T_{P,c}u=(I+L_c(P))u für u∈W_c.                  (Aff)

Die L_c(P) sind auf ganz Λ⁰ definiert; die Identität (Aff) gilt nur auf W_c. Hier wird keine Kommutativität der T oder L auf Λ⁰ angenommen.

### 4.3 Quadratische Summation erzwingt den Preis

Benutze nur Farben 1 und 2. Für u∈W₂ gilt

    T_{P,1}T_{P,2}u=ρ_P E_{P,1} d_P T_{P,2}u
                  =ρ_P E_{P,1} E_{P,2} d_P u=0.

Der zweite Schritt benutzt ausschließlich R_{P,2}u=0. Schneide nun auf

    W'=W₁∩W₂∩⋂_{i=1}³ L₂(e_i)⁻¹(W₁).

Dieser Schnitt kostet höchstens 5Δ Dimensionen. Für u∈W' liegt T_{P,2}u=(I+L₂(P))u in W₁, also nach zweifacher Verwendung von (Aff)

    (I+L₁(P))(I+L₂(P))u=0 für alle P≠0.

Die Summe dieser sieben Operatorprodukte ist jedoch I: Der konstante Term erscheint siebenmal, jedes lineare und jedes quadratische Monom der Punktkoordinaten summiert sich zu null. Dieses Argument ist gültig **auch für nichtkommutierende Operatorkoeffizienten**, weil die skalarwertigen P_i lediglich die Koeffizienten der geordneten Produkte gewichten. Also u=0 und W'=0. Damit

    **λ₀ ≤ 5Δ**, äquivalent **36λ₀ ≤ 5L₀ᶜ.**        (FP)

Das ist ein breitenunabhängiger, vom physischen Restgraphen unabhängiger Preis. Die gesamte Argumentation §2–4 setzt weder Straffheit noch Minimalität noch einen gemeinsamen rechten Transporter voraus. Sie ist elementare lineare Algebra über F₂. Insbesondere ist sie für Lean erheblich günstiger als eine Klassifikation aller Punkt-Farb-Anordnungen.

## 5. Auswirkung auf die Steigung [H/Ü]

### 5.1 Untere Schranke für λ₀

Notation aus X: W ist der Spann aller Ω-Rechtswerte, w=dim W=m−l, d_p=dim D_Ω, d₀=dim V₀, s=d₀−d_p−3l≥0 (die Klassen liegen in V⊗W, daher müssen die fehlenden 3l Außenkoordinaten durch Pfade erzeugt werden). Ferner δ=Σ_P dim W_P−d_p, und δ_c=Σ_{P,c}dim W_{P,c}−Σ_P dim W_P (lokaler Farbüberlapp). Damit

    L₀ᶜ=3o−Σ_{P,c}dim W_{P,c}=3o−d_p−δ−δ_c.

Die Summe der J_P bildet in den Kern der rechten Endpunktabbildung F₂^{2o}→W ab: für Term t mit seinen drei lokalen Koeffizienten a,b,c entstehen die beiden Koeffizienten a+c,b+c. Deren rechte Summe ist wegen sämtlicher lokalen Relationsbedingungen null. Der Kern dieser Abbildung ist genau Λ (a=b=c pro Stelle). Somit

    λ≥L₀ᶜ−(2o−w)=o+w−d_p−δ−δ_c,
    λ₀≥λ−σ₁≥2κ+2l+s−δ−δ_c.

Einsetzen in (FP) liefert ohne Straffheit

    **5m≥52κ+57l+31s−31δ−31δ_c−15σ₁.**              (FPG)

Die Konstanten sind exakt: L₀ᶜ=m+4κ+3σ₁+3l+s−δ−δ_c. Beachte κ=k+ε−σ₁, nicht allgemein κ=k! Die Nacht-LP-Gegenbreite hat ε=D+u und keine Straffheit. Es wäre nicht zulässig, dort (FPG) mit κ=k einzusetzen.

### 5.2 Kombination mit Gale-Frobenius aus X

Sei jetzt die Gegenbreite minimal und straff, α<5. Übernommen aus X (Gegenlese offen): κ=k, σ₁=0, δ_c=0, gemeinsamer Ω-Punktraum a=0, e≥δ+g₂ und

    m≥10k+2e+2l+s+g₂.                                  (PGP-X)

(FPG) ergibt nach δ≤e−g₂

    5m≥52k+57l+31s−31e+31g₂.

Addiere 31×(PGP-X) und 2×diese Zeile. Der e-Term verschwindet. Es folgt

    **41m≥414k+176l+93s+93g₂.**                       (NEU)

Damit ist in straffer minimaler Gegenbreite m≥414k/41=10,097560975… k. Das entsprechende Ratenmaß ist r/m≥2029/414≈4,90096618. Bei δ=0 gilt bereits aus (FPG) m≥52k/5, entsprechend r/m≥255/52≈4,90384615. Die Steigungen sind **bedingte** Ausschlüsse, keine neuen allgemeinen Schranken. (NEU) ist eine lineare Lücke und nicht bloß ein Ganzzahligkeits-Ausschluss des Gleichheitsfalls m=10k.

### 5.3 Was zur Körpertrennung fehlt

Der Preis λ₀≤5Δ ist noch schwach. Wenn unter denselben Hypothesen λ₀≤Δ/3 gelänge, ergäbe sich L₀ᶜ≥10λ₀, folglich m≥16k−9e+17l+9s+9g₂. Zusammen mit PGP-X wäre m≥(122/11)k>11k, also eine *strikte* Körpertrennung im straffen Fall. Dies ist eine neue klar formulierbare Hürde (V), nicht bereits eine Folgerung. Bei den bisher gerechneten echten 79ern ist λ₀=2, L₀ᶜ=20, Δ=6; die stärkere Vermutung ist dort exakt. §7 zeigt, dass sie für eine einzelne Relation aus dem skalaren Test folgt.

In der allgemeinen Lage liefert die schwächste sichere Verbindung mit X, etwa unter dessen Minimalitätsannahme und θ,ξ aus X, die Zeile

    41m≥414κ−93a−248ξ−30σ₁
        ≥414k−(444+93/(6−α))θ−83ξ−30ε.

Herleitung: GP aus X gibt δ≤e+a−g₂−σ₁+τ≤e+a−g₂ und δ_c≤7ξ/3; in FPG und PGP-X (allgemeine Version) einsetzen, mit 2 und 31 kombinieren, die nichtnegativen l,s,g₂,σ₁−τ weglassen; dann a≤3ξ+θ/(6−α), κ=k−θ+ξ und σ₁=ε+θ−ξ verwenden. Diese sehr konservative Zeile trifft den bisherigen unbedingten LP-Rand nicht. Es wäre irreführend, aus der Verbesserung in Straffheit eine neue unbedingte Steigungszahl abzuleiten.

## 6. Exakte Rechnungen und Gegenproben [N]

Die sieben Normalenpunkte und die sieben Punktkoordinaten verwenden die Binärmasken 1…7. `canonical.py` prüft die Spur-null-Identifikation unabhängig vom abstrakten Graph-Relationsmodell und die Formeln (Q), (Qn), die Dimensionen (8,14,10,7) sowie Rang6 der sieben Spalten (n,ℓ(n)). `flow.py` baut denselben Flussraum zunächst nur aus der Inzidenzmatrix, quotientiert dann nach den erzwungenen Normalenkerneingängen und rechnet Pfad- und Klassenränge direkt.

Ein wichtiges falsches Abkürzungsmodell ist λ₀=2, K₁=⟨1⟩, K₂=⟨2⟩, K₄=⟨3⟩, sonst K_n=0. Die drei Normalen sind unabhängig, die drei K-Richtungen dagegen nicht. Quotientiere sl₃⊗F₂² nach sämtlichen P nᵀ⊗K_n. Der Prüfer ergibt:

| Normalen und Kernlinien | m | dim D | Punktrelationsüberschuss | e | Klassenrang / erwarteter Rang |
|---|---:|---:|---:|---:|---:|
| n=1,2,3; K=1,2,3 | 10 | 19 | 0 | 1 | 10/11 |
| n=1,2,4; K=1,2,3 | 10 | 19 | 0 | 0 | 11/11 |
| n=1,2,3,4; K=1,2,4,7 in F₂³ | 16 | 30 | 0 | 0 | 17/17 |

Der kollineare erste Fall verliert eine Klasse. Der unabhängige zweite Fall hat alle elf Klassen, κ=1 und e=0, Punktdirektheit, genau den früheren dimensionsmäßigen unteren Rand m=10k. Er widerlegt die ungewichtete Direktheitsbehauptung. Er ist **kein echtes Brent-Verfahren**: wählt man je Normalengruppe eine Basis der elf möglichen Termkoeffizienten, dann gibt es eine 2D unfarbige lokale Relationsfamilie; würde sie farbgetrennt lokal bleiben, wäre L₀ᶜ≤33−19=14, somit Δ≤0 und (FP) würde sie ausschließen. Der neue Farbsatz erklärt genau, warum die reine Spurgeometrie allein nicht reicht. Es handelt sich nicht um ein ausgeschöpftes Register anderer, größerer Gegenbreiten.

`flow_actual.py` überprüft alle Brent-Koeffizienten der tatsächlichen Tensoralgorithmen, bildet Λ und Λ⁰, den Kern je Normalengruppe, die lokale farbgetrennte Relation J_P, eine Linksinverse und die daraus folgenden T_{P,c}, W₁,W₂. Die angegebene affine Identität wird direkt auf den Basen der berechneten W_c geprüft, der gemeinsame Nullraum W' hat Rang null. Auch die Defektformeln werden geprüft:

| Verfahren | m | r | κ | σ₁ | λ / λ₀ | k_Σ | Ebenenpackungsdefekt | L₀ᶜ | Δ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 79er | 16 | 79 | 1 | 0 | 2/2 | 2 | 0 | 20 | 6 |
| 86er mit wegkürzendem Gadget | 16 | 86 | 0 | 8 | 2/1 | 1 | 0 | 25 | 18 |
| 121er (nichtminimal) | 16 | 121 | −16 | 33 | 0/0 | 0 | 0 | 32 | 32 |
| 46er (aus IX, nichtminimal) | 6 | 46 | 0 | 6 | 0/0 | 0 | 0 | 14 | 14 |
| verdrillter 77er (aus X, nichtminimal) | 8 | 77 | −8 | 37 | 0/0 | 0 | 0 | 27 | 27 |
| zwei direkte 79er | 32 | 158 | 2 | 0 | 4/4 | 4 | 0 | 40 | 12 |

Die Klasse des zusätzlichen zweiten Λ-Vektors im Gadget86 ist tatsächlich abhängig, darum der Unterschied λ→λ₀. Die Definition von Λ ist wesentlich: kein unfarbiger λ-Überschuss wird als Ausgang einer Farbprojektion benutzt. Der 79er wird aus der unveränderten s0.json der früheren Nachtberichte geladen, der direkte Doppelblock unabhängig darin zusammengesetzt.

## 7. Schärferer Test der skalaren Relationshürde [H/N/V]

Für diesen Abschnitt seien die Ω-Klassen unabhängig. Ein Ω_n-Koeffizientenvektor mit rechter Summe null an **einem einzigen** Punkt P der Geraden muss null sein: die Klassenkombination ist [Q⊗Σ u_t R_t(P)] für einen anderen Punkt Q, also null. Deshalb ist die rechte Gruppenauswertung an jedem Punkt ihrer Geraden injektiv, auch wenn mehrere Terme dasselbe Rahmenlabel haben.

Sei 0≠u∈Λ. Falls zwei Normalengruppen a,b im Träger fehlen, dann fehlt auch a+b: ihre gemeinsame Punktinzidenz enthält nur diese dritte Normalengruppe; die unfarbige Punktsumme ist null und die gerade genannte Injektivität greift. Nun wäre u im Kern der Restriktion an diesem Punkt, im Widerspruch zu §4.1. Daher hat u mindestens sechs aktive Normalengruppen. Außerdem muss jedes von u belegte Punkt-Farb-Label mindestens zwei *verschiedene* aktive Normalengruppen enthalten: bei nur einer würde die farbgetrennte Punktsumme und die Gruppeninjektivität sämtliche Koeffizienten dort zwingen zu verschwinden.

Nun der exakte skalare Test für ein einziges u. Jedes benutzte Punkt-Farb-Label wird in einer Maske S_P⊆{1,2,3} festgehalten. Für aktive Normalen (sechs bis auf GL(3,2) eindeutig, oder alle sieben) ist jede zulässige Rahmenpermutation so definiert, dass alle drei Labels erlaubt sind. Für eine solche Maskenwahl schalten wir **alle** zulässigen Permutationen ein, mit zwei freien formalen Rechtsendpunkten pro Rahmen. Quotientiere nach den Summen der Endpunkte an jedem Punkt-Farb-Label. Die tatsächlichen aufsummierten Endpunkte jedes gleichen Rahmens ergeben einen Morphismus dieses universellen Problems in das gegebene X: ein nicht benutzter Rahmen wird auf null geschickt. Die Summe aller Rahmenklassen im universellen Quotienten geht auf C(u). Ist diese Summe bereits im Pfadspann, fällt somit jede kleinere tatsächliche Rahmenselektion mit derselben Maske. Es ist nicht erforderlich, alle Teilmengen der sechs Permutationen einzeln aufzuzählen. Dies begründet Vollständigkeit des skalaren Tests.

`scalarflow.py` zählt für jedes P sämtliche sieben nichtleeren Farbmasken, begrenzt die Gesamtzahl belegter Labels auf 12, verlangt jede aktive Gerade und die obige notwendige Bedingung von mindestens zwei Normalengruppen je belegtem Label. Zu jeder verbleibenden Maske wird die universelle Quotientenrechnung ausgeführt. Ergebnis (inklusive maximaler Rahmenselektion):

| aktive Normale | Zahl Labels | Masken | C(u) unabhängig vom Pfadspann |
|---:|---:|---:|---:|
| 6 | 9 | 36 | 0 |
| 6 | 10 | 24 | 24 |
| 6 | 11 | 75 | 3 |
| 6 | 12 | 168 | 0 |
| 7 | 12 | 1680 | 0 |

Kleinere Masken sind im jeweiligen Fall bereits beim notwendigen Belegungstest unmöglich. Die 24 bzw. 3 positiven maximalen Rahmenmodelle haben sogar jeweils die volle Unabhängigkeit ihrer Rahmenklassen. Das ist nur ein lokales Modell, noch keine Überdeckung des ganzen Klassenquotienten. Sogar nach Sättigung sämtlicher rechter Punkträume und sämtlicher daraus möglicher Ω-Dreier bleibt in diesen jeweiligen Universalfamilien Klassenrang 9 von 10 (alle 24 Masken) bzw. 12 von 17 (alle drei Masken). Der Prüfer berechnet die Dreier über lineare Kernräume, ohne weitere Rahmenaufzählung. Zusätzliche Pfaddimension in einem größeren echten Verfahren könnte diesen Mangel allerdings beheben.

Daraus folgt für λ₀=1 bei Klassenunabhängigkeit: J_P enthält für jede belegte Farbe einen nichtnulligen lokalen Relationsvektor (die farbgetrennte Komponente von d_P u). Die unterschiedlichen Farben sind direkt. Also L₀ᶜ≥10 und Δ≥3. Für λ₀>1 ist der Übergang vom minimalen skalaren Träger zum Rangpreis **nicht automatisch zulässig**: eine nichtausgerichtete lineare Familie kann mehrere einzelne Träger miteinander verschränken. Das ist die eigentliche nächste Hürde. Für die strengere Hypothese (V) Δ≥3λ₀ benötigt man eine vektorielle Variante dieses skalaren Tests oder eine direkt ranktheoretische Begründung.

Ein erster gezielter Versuch mit zwei verschränkten skalaren 10er-Masken (`synthetic.py`) startet aus zwei solchen Masken in verschiedenen GL(3,2)- und Farblagen, ändert bis zu vier Punkt-Farb-Räume, erlaubt die drei binären Richtungen der 2D-Koeffizienten sowie den ganzen Koeffizientenraum. Für jedes Rahmenlabel wird eine Basis des Schnittes der drei erlaubten Koeffizientenräume genommen. Dann wird die universelle rechte Familie nach allen Punkt-Farb-Relationsgleichungen quotientiert. Von 30.000 deterministisch erzeugten Anläufen erfüllten 8.812 den notwendigen Normalenträgertest; 5.423 hatten die volle Rahmenklassenunabhängigkeit und eine injektive zweidimensionale Relationsfamilie. Die minimalen berechneten Werte L₀ᶜ waren 20 (5.175 Fälle) und 21 (248 Fälle), keines lag unter 20. Das ist **ein kleiner gerichteter Pilot, keine vollständige Aufzählung aller zweidimensionalen Koeffizientenräume**. Die verwendeten Universalmuster sind auch nicht zwingend echte Brent-Algorithmen.

## 8. Was sich ergibt

1. Der Spur-null-Fluss und (FP) sind unabhängig von der bisher komplizierten Hilbert- und F₈-Rahmeninfrastruktur. Sie bieten einen kurzen neuen Baustein für Lean und für die Auswertung von nichtpunktlokalen Relationen in jeder Breite. (NEU) nutzt zusätzlich die Preiszeile aus X und dessen Minimalitätsannahme.
2. **Konkrete nächste Vermutung:** λ₀≤Δ/3 in der straffen minimalen Lage, alternativ eine schwächere, e-abhängige Variante mit demselben Ziel m>11k. Die Skalareingänge und die echten 79er sprechen dafür; die Schranke darf nicht durch naives Summieren von skalaren Trägern übertragen werden. Die von mir tatsächlich hergeleitete allgemeine Konstante ist 5, nicht 1/3.
3. Die nichtstraffe Lücke bleibt eigenständig; der Fluss macht sichtbar, welche Klassenrelationen im Skalarkanal verloren gehen, und kann für einen gezielten neuen Kopplungspreis σ₁ verwendet werden. Die sicheren bisherigen Fehlerabschätzungen reichen für eine unbedingte Körpertrennung noch nicht. Der Nachtwert bleibt 4317539/882847; exakte Steigung für F₂ und für |K|≥3 weiter offen.

ZIP: Python-Standardbibliothek, POSIX run.sh, SHA256SUMS, Referenzausgabe ohne Zeiten. Die tatsächlichen Brent-Gegenproben sowie der unabhängige kanonische Flusstest, die falsche ungewichtete Direktheit und der skalare Maskentest sind enthalten. Keine Repo-Änderung, kein Lean-Lauf.
