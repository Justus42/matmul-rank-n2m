Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer zweiter Rahmen: Frobenius-Endpunkte und das Ω-Relationsbudget

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Ausgangspunkt: Fables PR #1965, Merge f85e4293da7fcb49dedd306329c1aa5b1d9d6d77. Repo nur gelesen. Keine neue Exaktheitsaussage zu m=14, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Q∩ε⁻⁴Q=0 und P′∩ε⁻²P′∩ε⁻⁴P′=0. | hergeleitet | F₂, generischer zweiter Rahmen; Q ist unten definiert |
| Jedes θ∈W′ hat θ,ε²θ∈Q; beide Endpunkträume sind direkt. Also 2s′≤m und 4k+4g′+2z≤m. | hergeleitet | F₂; unabhängig von Minimallänge |
| Jede vierstufige Kette liegt ganz in Q; ihre vier Räume sind direkt. | hergeleitet | F₂; die vierstufige Kette selbst ist nicht allgemein ausgeschlossen |
| **i′≤max(0,bΩ−3)**, wobei bΩ die Dimension der linearen Relationen der ursprünglichen rechten Ω-Faktoren B_t ist. Insbesondere bΩ≤3 ⇒ I′=0. | **hergeleitet**, an bekannten Verfahren nachgerechnet | F₂; **keine** Annahme binärer Ausrichtung von H oder straffer Struktur |
| Bei der neuen gemischten Abbildung L_v gilt 4i′≤m−rank L_v. | hergeleitet | F₂; basisunabhängiger Rangtest |
| Bei farbunabhängigem H, h*=0, n=5, m=14, d=1: k_H=14 ⇒ I′=0; bei k_H=13 ist i′≤1. | hergeleitet **unter der ausdrücklich zusätzlichen Voraussetzung** | Profile 14.7; für 14.8 mit d=2 nur, falls Ω-Budget entsprechend klein |
| Vier binäre Sparblöcke m=16,16,17,18 haben bΩ=2, also ist I′=0 dort bereits durch das neue Kriterium erzwungen. | nachgerechnet | Brent vollständig kontrolliert; zwei Rahmen je Verfahren |
| Ein direkter Summenblock m=32 hat bΩ=4, aber ebenfalls I′=0. | nachgerechnet | Negativkontrolle: Kriterium hinreichend, nicht notwendig |
| Kein Ausschluss der offenen 69er und keine neue asymptotische Steigung. | hergeleitet (Reichweitengrenze) | Der noch fehlende Schritt ist insbesondere ein Rangbudget für BΩ in den offenen Profilen. |

**Kurz:** Statt Fables schlupffreie zweite Kette weiter zu vermuten, können wir nun die vierstufigen Ketten an die **linearen Relationen der rechten Ω-Faktoren** koppeln. Das ist keine neue reine Profilarithmetik: Es benutzt den linken Spann aller sechs Koordinaten, die drei binären Innenrichtungen und eine gemeinsame 4-dimensionale Klasse von Einsetzrelationen. Vier bekannte einzelne Sparblöcke sind damit vollständig erklärt, soweit I′ betroffen ist. Für 14.7 gibt es zusätzlich einen echten konditionalen Strukturweg, sobald H gemeinsam binär ausgerichtet ist.

## 0. Quellen und Konvention

**Übernommen:** [Fable, ersparnis-und-steigung](https://github.com/Justus42/matmul-rank-n2m/blob/f85e4293da7fcb49dedd306329c1aa5b1d9d6d77/erkundung/moonshots/claude/fable-ersparnis-und-steigung.md), §§3–4, 8–10 (zweiter Rahmen, Kettendimensionen, offene Frage I′=0); [V-ES](https://github.com/Justus42/matmul-rank-n2m/blob/f85e4293da7fcb49dedd306329c1aa5b1d9d6d77/versuche/V-ES-ersparnis-zwei-rahmen.md). Aus [Opus' Lemma F](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md) §1.1 kommt die Frobenius-Decodierungsidee, nicht der nachfolgende Schluss im transponierten Rahmen. Für die Paar- und Profilwerte: opus-m14-f2-lage.md §§2,4.3 und chatgpt-gegenlesung-m14-lage.md. Für Rang der Normalenspalten: chatgpt-restprofile-9-11.md §0 (Θ und Koszul), chatgpt-typ-4001.md §2 (rohe Normalentensoren bei festem H). Die Rechnung dieses Berichts stützt sich in §§1–4 nur auf Brent und binäre linke Originalfaktoren.

Alle ursprünglichen Faktoren A_t,B_t,C_t sind über F₂, in den jeweiligen Dimensionen 3×2, 2×m, 3×m. Wir arbeiten ohne Änderung der Zerlegung über einem generischen Erweiterungskörper F. Die transponierte Brent-Identität lautet

    Γ_B((<A_t,D><C_t,N>)_t) = DᵀN,
    Γ_B(z)=Σ_t z_t B_t.

Der C-Auswertungsoperator ist Θ(N)=(<C_t,N>)_t. Er ist injektiv, denn die C_t spannen den Ausgaberaum. Auch die A_t,B_t spannen ihre jeweiligen vollen Faktorräume. Für w und x schreibe Θ(w xᵀ) kurz als Θ(w,x).

Sei v eine generische äußere Zeile, φ₀,φ₁ eine unabhängige innere Basis, d_i(t)=vᵀ A_t φ_i, d₀ ohne Nullstelle und ε=d₁/d₀ stellenweise. Wähle v,φ generisch genug, dass auch alle drei binären Innenrichtungen einen endlichen ε-Wert haben. Notation hochgestelltes [2],[4] bedeutet komponentenweisen Frobenius, nicht Matrizenpotenzen. Der Raum des zweiten Rahmens ist

    P′ = {Θ(N): vᵀN=0},     dim P′=2m.
    H′ = {θ∈P′: εθ∈P′},
    W′ = {θ∈P′: εθ, ε²θ∈P′},
    I′ = {θ∈P′: εθ, ε²θ, ε³θ∈P′}.

n′, s′, i′ sind ihre Dimensionen. Fables Identität ist s′=2k+2g′+z mit k=5m−r, g′,z≥0. Die drei Frobenius-Zeilen v,v^[2],v^[4] sind unabhängig (Moore-Determinante); beispielsweise v=(1,t,t²) mit transzendentem t liefert die Vandermonde-Matrix zu t,t²,t⁴. Setze

    w = v × v^[2],     Q = {Θ(w,x): x∈F^m}.

Dann w≠0, w annihiliert v und v^[2], aber nicht v^[4]. dim Q=m. Die drei Koordinaten von w sind über F₂ linear unabhängig: Für jeden binären Nichtnullnormalen N=p×q mit unabhängigen binären p,q gilt w·N=(p·v)(q·v)²+(q·v)(p·v)²≠0. Denn die generischen Werte p·v und q·v sind verschieden und nicht null. Das ist bei der späteren Stützstellenrechnung wesentlich.

## 1. Frobenius-Schritt im zweiten Rahmen

**Hergeleitet.** Für θ=Θ(N) gilt bei j=1,2 und auch j=0:

    Γ_B(d_i^[2^j] θ) = φ_i^[2^j] (v^[2^j])ᵀ N.                 (F)

Grund: Die ursprünglichen A_t sind binär. Also ist d_i^[2^j] (als Stellenvektor) genau die A-Auswertung am Eingang v^[2^j](φ_i^[2^j])ᵀ. Nun transponierte Brent-Identität anwenden. Insbesondere ist

    d₀² ε²=d₁²,      d₀⁴ ε⁴=d₁⁴.

Sind θ₀=Θ(N₀) und θ₂=ε²θ₀=Θ(N₂) beide in P′, so folgt aus (F)

    φ₁^[2] (v^[2])ᵀN₀ = φ₀^[2] (v^[2])ᵀN₂.

Die beiden quadrierten Farben bleiben unabhängig. Beide Zeilenprodukte müssen also null sein. Da aus P′ bereits vᵀN₀=vᵀN₂=0 gilt, haben N₀,N₂ ihre äußere Bildrichtung in Fw:

    θ₀,θ₂ ∈ Q.

Dasselbe Argument mit vierten Potenzen zeigt: Wenn θ₀ und ε⁴θ₀ in P′ liegen, dann verschwinden beide zusätzlich auf v^[4]. Zusammen erhält man

    P′ ∩ ε⁻²P′ ∩ ε⁻⁴P′ = 0,     Q ∩ ε⁻⁴Q = 0.           (1)

Dabei ist ε⁻ʲQ die Urbildmenge unter der Multiplikation mit ε^j; es muss nicht mit negativen Potenzen auf Nullstellen gerechnet werden.

**Hergeleitet.** Für W′ liegen daher W′ und ε²W′ in Q und haben Schnitt null: Falls θ=ε²η mit θ,η∈W′, liegt ε⁴η=ε²θ∈Q. Dann η=0 nach (1). Somit

    2s′ ≤ m,
    also 4k+4g′+2z ≤ m.                                  (2)

Das ist eine Schranke für den Schlupf des zweiten Rahmens, für sich aber noch schwächer als Yang bei g′=z=0.

**Hergeleitet.** Bei θ∈I′ liefert dasselbe Endpunktargument für (0,2) und (1,3) vier Abbildungen N_j=w x_jᵀ. Die vier Unterräume I′,εI′,ε²I′,ε³I′ liegen in Q und sind gemeinsam direkt. Beweis: In einer nichttrivialen Relation Σ_{j=0}³ ε^j θ_j=0, θ_j∈I′, wähle den höchsten nichtnulligen Index t. Multiplikation mit ε^(4−t) gibt ε⁴θ_t als Summe von Vektoren aus Q, da alle anderen Exponenten höchstens 3 sind. Wegen (1) muss θ_t=0 sein. Widerspruch.

Damit ist 4i′≤m. Es gibt keinen fünften Schritt einer solchen Kette. Fables Frage I′=0 bleibt dennoch offen; der maximal vierstufige Fall kann mit den Frobenius-Potenzen allein nicht auf denselben Weg eliminiert werden.

## 2. Der entscheidende Hebel: vierstufige Ketten erzeugen Ω-Relationen

### 2.1 Die drei Y-Richtungen herausfiltern

**Hergeleitet.** Sei Ω die Menge linker Rang-zwei-Stellen, Y ihr Komplement (Nullprodukte entfernt). Auf einer Y-Stelle ist A_t=P κᵀ mit κ∈F₂²\{0}. Daher ist ε auf dieser Stelle genau einer der drei Werte

    λ_κ=(κᵀ φ₁)/(κᵀ φ₀).

Diese drei Werte sind verschieden. Sei p(T)=∏_{κ∈F₂²\{0}}(T−λ_κ), Grad 3. Dann ist für θ∈I′

    θ_Ω = p(ε)θ ∈ Q∩F^Ω.

Auf Y verschwindet es. Die Abbildung θ↦θ_Ω ist injektiv, weil die vier Kettenräume aus §1 direkt sind und der führende Koeffizient von p eins ist. Insbesondere

    i′ ≤ jΩ,   jΩ := dim(Q∩F^Ω)
                    = m−rank{C_tᵀ w : t∈Y}.             (3)

Das ist bereits eine einfache notwendige Ω-Ausgabebedingung. Sie setzt keinerlei Binarität oder Stationarität von H voraus.

### 2.2 Jede nichtnullige solche Ausgaberichtung fordert vier rechte Relationen

**Hergeleitet, neuer Satz.** Schreibe

    bΩ = dim{z∈F^Ω : Σ_{t∈Ω} z_t B_t=0}
       = |Ω| − dim span{B_t:t∈Ω}.

Dann gilt

    jΩ ≤ max(0,bΩ−3).                                   (4)

**Beweis.** Setze U=Q∩F^Ω. Sei θ∈U nichtnullig, θ=Θ(w,x) mit x≠0. Weil θ auf Y verschwindet, gibt die Brent-Tensoridentität

    τ(w xᵀ) = Σ_{t∈supp θ} θ_t A_t ⊗ B_t

mit τ(w xᵀ)=Σ_{j=0}¹ (w e_jᵀ) ⊗ (e_j xᵀ). Das Bild der linken Abflachung dieser Zweiermatrix ist genau w⊗F². Folglich enthält der Spann der A_t auf supp θ das w⊗F².

Der Spann ist die Erweiterung eines **binären** Teilraums. Wäre er echt in F^{3×2}, gäbe es ein nichtnulliges binäres Funktional D, das alle diese A_t annulliert. Es müsste dann auch w⊗e_j für j=0,1 annullieren. Das ist Dᵀw=0. Weil die w-Koordinaten F₂-linear unabhängig sind, folgt D=0: Widerspruch. Somit spannen die ursprünglichen linken A_t auf **jedem Nichtnullträger einer θ∈U den ganzen sechsdimensionalen linken Faktorraum**.

Nimm den gemeinsamen Raum V_w={D∈F^{3×2}: Dᵀw=0}. Er hat Dimension vier. Für jedes θ∈U und D∈V_w liefert transponierte Brent:

    Σ_{t∈Ω} θ_t <A_t,D> B_t = Dᵀw xᵀ = 0.

Also liegt das Bild der bilinearen Abbildung (θ,D)↦(θ_t<A_t,D>) in ker BΩ. Für festes θ≠0 ist diese Abbildung auf V_w **injektiv**: Die θ_t auf dem Träger sind Nichtnullskalare und die betreffenden A_t spannen alle sechs Dimensionen. Also mindestens vier unabhängige Relationen, sobald U≠0.

Die stärkere dimensionsabhängige Aussage folgt elementar induktiv. Wenn dim U=j≥2, wähle eine Stelle t, auf der U nichtnullige Werte hat. U₀={θ∈U:θ_t=0} hat Dimension j−1. Sein Bild hat nach Induktion Dimension ≥(j−1)+3 und verschwindet an Stelle t. Das ganze Bild hat dort aber einen Nichtnullwert: A_t hat auf Ω Rang zwei, ist also nicht im Rang-eins-Raum V_w^⊥=w⊗F², und deshalb existiert D∈V_w mit <A_t,D>≠0. Wähle θ mit θ_t≠0. Dies gibt eine weitere unabhängige Dimension. Damit bΩ≥j+3 für j>0. QED.

Zusammen mit (3):

    **i′ ≤ jΩ ≤ max(0,bΩ−3).**                         (5)

Insbesondere bΩ≤3 erzwingt I′=0! Das beantwortet Fables Frage für eine konkrete Klasse mit einer direkt an den Originalfaktoren messbaren Voraussetzung. Keine allgemeine Aussage, dass bΩ≤3 bei beliebiger Ersparnis notwendig sei.

### 2.3 Warum das mehr als eine numerische Beobachtung ist

**Hergeleitet.** Selbst ohne den Kettenraum I′ verbietet bΩ≤3 jede auf Ω beschränkte Ausgaberichtung w⊗x für binär unabhängiges w. Das ist ein universeller Supporttest. Insbesondere könnte eine künftige Aufzählung mit solchen Ω-Ausgabeträgern den linken Spann von sechs und die vier unabhängigen rechten Spaltenrelationen direkt als gemeinsame Bedingung verwenden. Keine Entscheidung darüber, ob sie in sämtlichen kritischen Profilen erreicht wird.

## 3. Gemischte quadratische Abbildung und Kopplungsdatum

**Hergeleitet.** Für x∈F^m definiere

    L_v(x) = Γ_B(d₀d₁ Θ(w,x)) ∈ F^{2×m}.

Ihr Rang hängt nicht von der inneren Basis φ₀,φ₁ ab: Bei deren Wechsel ist das neue Produkt d₀d₁ eine bekannte Nichtnullskalierung des alten Produkts plus eine Linearkombination von d₀²,d₁². Beide Quadrate werden auf Q durch (F) zu null decodiert, weil v^[2]ᵀw=0. D.h. L_v ändert sich nur um einen gemeinsamen Nichtnullfaktor.

Für θ∈W′ schreibe θ=Θ(w,x₀), ε²θ=Θ(w,x₂), und εθ=Θ(N₁). Setze y=(v^[2])ᵀN₁ als rechten Zeilenvektor (identifiziert mit seiner Transponierten). Dann

    L_v(x₀)=φ₀^[2] yᵀ,
    L_v(x₂)=φ₁^[2] yᵀ,                                  (6)

denn d₀d₁ θ = d₀² εθ und d₀d₁ ε²θ = d₁² εθ. Das gibt eine lineare Abbildung Y_mid:W′→F^m, θ↦y. Die zwei Endpunkträume X₀,X₂ haben je Dimension s′ und bilden nach (1) eine direkte Summe in F^m. Wegen der beiden unabhängigen Farben hat L_v auf X₀+X₂ genau den Rang 2 rank Y_mid. Insbesondere ist rank L_v≥2 rank Y_mid.

Bei θ∈I′ sind auch N₁,N₃ im äußeren Raum Fw. Folglich liegt Y_mid sowohl für θ als auch für εθ bei null. Damit liegen alle vier zugehörigen rechten Endpunkträume X₀^I,...,X₃^I in ker L_v. §1 liefert ihre Direktheit, also

    **4i′ ≤ m−rank L_v.**                                (7)

Im Gegensatz zum beobachteten s′=2k ist (6) eine zwingende Kopplung zweier Endpunkträume und eines gemeinsamen mittleren Werts. Sie ist für m=14 ein kleinerer Ansatz als ein voller Test aller Transporter.

**Nachgerechnet (siehe §5).** Alle vier bekannten einzelnen binären Sparblöcke haben rank Y_mid=2=s′ und rank L_v=m−6; die Blocksumme hat rank Y_mid=4=s′ und rank L_v=m−12. Das ist eine Beobachtung, **kein** bewiesenes Gesetz rank L_v=m−6k. In diesen Kontrollen sind die X₀-,X₂- und Y_mid-Rechtsräume nicht einfach unabhängig vom ersten HP₁-Rechtsraum; siehe Tabelle. Insbesondere wäre die naheliegende pauschale Forderung m≥k_H+s′ falsch (der 79er liefert 16<15+2). Ein solcher Tausch der Buchführung wäre kein brauchbarer Beweis.

## 4. Konditionale Kopplung an das Normalenbudget n=5

Hier ist eine zweite, stärkere Variante für solche Rahmen, in denen wir H bereits farbunabhängig ausgerichtet haben. Die generische Binarität von H alleine wird **nicht** behauptet.

### 4.1 Ein Normalenpreis für Ω-Ausgaben

**Hergeleitet unter Zusatzannahme.** Es existiere ein fester n-dimensionaler Raum von Transportern G:X→A, der dieselben Keilbedingungen für **alle** generischen Farben φ erfüllt (dann auch nach polynomialer Fortsetzung). Dies ist stärker als die bloße Existenz eines n-dimensionalen H_φ in jeder Farbe.

Auf Ω ist daher G B_tᵀJ=η_t(G)A_t mit einem Funktional η_t∈H*; auf einer Rang-zwei-Stelle genügt die Parallelitätsbedingung in allen Farben für diese Gleichheit. N_t bezeichne die binäre Normale der beiden A-Spalten. Der Spann der N_t⊗η_t hat Rang 3n (übernommene Θ-Injektivität/Koszulbeschreibung, s=0 in F₂; die Rücknahme der Rahmenskalierung ändert die Zeilenränge nicht, wie in chatgpt-typ-4001.md §2 beschrieben).

Setze LΩ=τ⁻¹(R_Ω∩τ(E)), also der Raum aller N, deren Ausgabe τ(N) sich allein durch Ω-Produkte darstellen lässt (R_Ω deren Spann). Für Minimalverfahren entspricht das genau support(Θ(N))⊆Ω; im Folgenden benötigen wir diese Produktunabhängigkeit. Für θ=Θ(N) unterstützt auf Ω gilt an jeder Farbe Σ_t θ_t ℓφ(t)⊗ρφ(t)=0. Wende G auf den rechten Faktor an. Das ergibt

    Σ_{t∈Ω} θ_t η_t ⊗ (A_tφ ⊗ A_tφ)=0

für alle φ. Die gemischten Koeffizienten in φ₀φ₁ liefern gerade Σ θ_t N_t⊗η_t=0, denn in Charakteristik 2 ist p⊗q+q⊗p das Bild des Keils. Somit

    dim LΩ ≤ |Ω|−3n.                                    (8)

Außerdem: Wenn N=w⊗x∈LΩ, ist für jedes G die Kreuzabbildung (id_A⊗G)N=w⊗Gx symmetrisch. Das folgt explizit aus den zwei verschiedenen binären Farben: Die unsymmetrische Differenz der Kreuzdarstellungen ist genau die oben verschwindende Summe der Normalen. Daher Gx∈Fw für alle G.

### 4.2 Rang-eins-Räume der Dimension höchstens vier

**Hergeleitet.** Sei L⊆F₂^{3×m} ein linearer Raum der Dimension höchstens 4. Hat L über einem generischen w eine nichtnullige Faser {x:w⊗x∈L}, dann enthält L (nach Erweiterung) A⊗x_* für **eine feste** rechte Richtung x_*≠0, und die generische Faser hat Dimension genau 1.

Beweis über den algebraischen Abschluss des Grundkörpers: Schreibe generischen w=(1,t,s), löse die linearen Gleichungen für x über dem rationalen Funktionenkörper. Ist die Richtung x konstant, enthält L die drei entsprechenden einfachen Tensoren. Andernfalls wähle zwei Koordinaten x_a,x_b, deren Verhältnis nicht konstant ist. Die zweifachen Koordinatenfunktionen w_i x_a und w_i x_b spannen je einen dreidimensionalen Raum. Ihr Schnitt hat höchstens Dimension eins: Eine nichtnullige gemeinsame Funktion entspricht l x_a = l′ x_b, mit linearen Formen l,l′ in 1,t,s. Nichtkonstantes Verhältnis erzwingt, dass l,l′ teilerfremd sind. Jede weitere solche Gleichung l₁x_a=l₁′x_b ergibt l₁l′=ll₁′, damit l|l₁, also dieselbe Gleichung bis auf einen Skalar. Die sechs Koordinatenfunktionen haben Gesamtrang ≥5, unmöglich für einen Vektor w⊗x in einem festen höchstens vierdimensionalen Raum L. Also ist jede generische Lösungsrichtung konstant. Zwei unabhängige solche Richtungen würden bereits zwei direkte dreidimensionale A⊗x-Räume erzwingen. Folglich generische Faserdimension eins.

Der Frobenius-Vektor w=v×v^[2] ist projektiv tatsächlich generisch für generisches v. Er ist orthogonal zu v und v^[2]; umgekehrt ist v orthogonal zu w und w^[1/2], also (sofern diese unabhängige Punkte sind) bis auf Skalar bestimmt als deren Kreuzprodukt. w,w^[1/2] sind generisch unabhängig, wie die binäre Koordinatenunabhängigkeit zeigt. Somit sind die Koordinatenverhältnisse von v algebraisch über denen von w, also hat w Transzendenzgrad 2. Das rechtfertigt den geometrischen Einsatz des Lemmas.

### 4.3 Anwendung bei m=14

**Hergeleitet unter der Zusatzannahme aus §4.1.** Für n=5,h*=0,d=1, also Profil 14.7, ist

    |Ω|=15+u+dΩ+q≤19,
    dim LΩ≤4                            nach (8).

Wenn jΩ>0, enthält LΩ einen Raum A⊗x_* mit konstanter rechter Richtung. Die Kreuzsymmetrie aus §4.1 erzwingt dann Gx_*∈Fw für **alle** w, also Gx_*=0 für jedes G. Folglich x_*∈ker ℰ. Bei k_H=14 ist ℰ injektiv, Widerspruch. Bei k_H=13 ist ker ℰ eindimensional; jΩ≤1 aus §4.2, und i′≤jΩ.

Also:

- farbunabhängiges H und k_H=14 bei 14.7 ⇒ I′=0 (sogar jΩ=0);
- farbunabhängiges H und k_H=13 ⇒ i′≤1; falls es eine generische Ω-Ausgaberichtung gibt, stammt sie aus der festen Kerngerade;
- 14.8 mit d=2: nur dann derselbe Schluss, wenn u+dΩ+q≤4, sonst reicht §4.2 nicht.

Das ist eine tatsächliche Kopplung beider Rahmen. Aber sie ist **bedingt** auf das feste H, welches im Nichtmodulprofil nicht automatisch vorliegt. Es wurde weder ein solcher allgemeiner Satz über unbewegliche Transporter bewiesen noch ein Profil 14.7/14.8 dadurch ausgeschlossen.

## 5. Kontrollen an vorhandenen Zerlegungen

**Nachgerechnet.** Vier Originaldateien aus erkundung/steigung-fuenf/pappus/ (Merge von #1965) sowie eine direkte Summe zweier 79er. Die Brent-Identität in allen Eingabedimensionen wird vor jedem Test vollständig geprüft, zunächst über GF(2¹⁶), also exakt für die binären Originalfaktoren. Zwei deterministisch gewählte, gültige Rahmen je Verfahren (Seed 1965). Die Rangmessungen für generische Abbildungen bleiben Spezialisierungsrechnungen, keine Beweise über alle Rahmen. Die mathematischen Sätze §§1–4 sind separat hergeleitet.

K = gemeinsamer rechter HP₁-Spann aus Fables erstem Rahmen; X₀,X₂ aus (6). Die vier einzelnen Blöcke und direkte Summe liefern:

| m | k | n | k_H | s′ | i′ | bΩ | dim LΩ | jΩ | rank L_v | rank Y_mid |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 (Codex) | 1 | 5 | 15 | 2 | 0 | 2 | 2 | 0 | 10 | 2 |
| 16 | 1 | 5 | 15 | 2 | 0 | 2 | 2 | 0 | 10 | 2 |
| 17 | 1 | 5 | 15 | 2 | 0 | 2 | 2 | 0 | 11 | 2 |
| 18 | 1 | 5 | 15 | 2 | 0 | 2 | 2 | 0 | 12 | 2 |
| 32=16+16 | 2 | 10 | 30 | 4 | 0 | 4 | 4 | 0 | 20 | 4 |

dim LΩ wird in den bekannten minimalen Einzelblöcken als 3m−rank der C_t auf Y berechnet; die Richtigkeit dieser Definition des Stützraums gilt als lineare Aussage auch für die Blocksumme. Im gesamten Rechentest ist dies genau der Raum der auf Ω unterstützten C-Auswertungen. Die BΩ-Nullitäten sind Ränge binärer Matrizen und daher unabhängig von der Wahl des Erweiterungskörpers.

| m | dim(K∩X₀) | dim(K∩X₂) | dim(K∩(X₀+X₂)) | dim(K∩Y_mid(W′)) |
|---:|---:|---:|---:|---:|
| 16 (beide) | 1 | 1 | 3 | 1 |
| 17 | 0 | 0 | 2 | 0 |
| 18 | 0 | 0 | 2 | 0 |
| 32 | 2 | 2 | 6 | 2 |

Wichtig: Die Summe der einzelnen Schnittdimensionen reicht nicht, um den gemeinsamen Schnitt zu zählen. Genau dies ist ein negativer Kontrollbefund gegen eine bloße additive Kopplung der beiden Rahmen.

**Prüfer.** ZIP enthält test.py (eigener Test), fable_profile.py (unveränderte Feldarithmetik und Brent-Routinen aus Fables profile.py, umbenannt), die vier binären Original-JSONs, ref.txt und run.sh. Abhängigkeit numpy (hier 2.3.5). Keine Internetverbindung für den Lauf. Alle zehn Kontrollläufe stimmen; PYTHONSAFEPATH=1, Rückgabecode 0. Laufzeit etwa 0,66 s. Die JSONs entsprechen den Git-Blobs 3dbe585a80a448dc1689a49288b8f0ce3579bd9a (16), 1b70e0cae9426bc9e1c0d3c5a48c6de7c9491616 (16 Codex), 1075ceb53fb9e0a44996af197b245a54d2d3e85a (17), 8643122f30ed163a3abfb6bc6d4bc6dad78ef331 (18).

## 6. Was für den nächsten Angriff tatsächlich noch fehlt

**Hergeleitet.** Der neue Satz (5) macht einen konkreten Filter möglich. Bei m=14 gilt für die Klasse n=5, ρ_J=15:

    |Ω| = 15 + u + dΩ + q.

Für einen direkten Ausschluss vierstufiger Ketten reicht daher die neue, **noch nicht aus den alten Eingängen hergeleitete** Rangvoraussetzung

    rank(B_t : t∈Ω) ≥ 12 + u + dΩ + q.                  (Ziel B)

Bei d=1 gilt u≤2, dΩ,q≤1. Bei d=2 sind auch größere Ω-Mengen möglich. Ziel B ist je Hilfstupel eine sehr konkrete gemeinsame binäre Matrizenbedingung. Die Normalenspaltenrangzahl 15 allein liefert diese rechte Rangzahl nicht: Normalen sind quadratische Ausdrücke in den A_t, ein linearer B-Rang folgt daraus nicht ohne zusätzliche Kopplung.

**Vermutet (gezielter nächster Ansatz):** Bei 14.7 zunächst Ziel B prüfen; bei nicht erreichbarem Ziel B den Träger des kubischen Vektors p(ε)θ verwenden. Er fordert gleichzeitig den vollen linken Spann 6 und mindestens vier BΩ-Relationen. Dann wäre der Resttest des zweiten Rahmens stark auf Ω lokalisiert und könnte mit den vorhandenen Normalenklassen kombiniert werden. Als alternativer Hebel: die Konstanz des ersten Transporterraums für diesen Zweig herleiten oder den Fehler bei wanderndem H kontrollieren; nur dann ist §4 automatisch anwendbar.

**Vermutet (Fernziel):** Die beobachteten Bilder X₀,X₂ und Y_mid im HP₁-Quotienten unterscheiden die Breiten 16/17/18 auf interessante Weise. Ich würde nicht versuchen, alle diese Maße empirisch zu einer Steigungsformel zu addieren. Die eigentliche Aufgabe ist, im gemeinsamen Modell erst den erzwungenen Schnitt oder die erzwungene Nullstelle herzuleiten.

**Abbruchbefund:** Das allgemeine Ziel I′=0 und eine bessere Steigung sind nicht erreicht. Der Nachweis von bΩ≤3 für hypothetische 69er ist offen. Die drei Resultate (1), (5), (7) sind jedoch allgemeine neue binäre Einschränkungen, keine lediglich neu tabellierten Profile. Insbesondere (5) erklärt I′=0 in den vier Kontrollverfahren ohne W′ numerisch ausrechnen zu müssen. Das ist der Übergabepunkt; kein erneuter Angriff auf die bereits geschlossenen Breiten.

