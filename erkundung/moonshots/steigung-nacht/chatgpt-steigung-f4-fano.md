Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Steigung, Nachtangriff I: F₄-Spezialfarbe und der Fano-Relationspreis 5/2

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesereferenz: [main 1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7), #2269. Nur gelesen; kein Repo-Eingriff. Keine Statusvergabe, kein Lean-Lauf, noch nicht fremd gegengelesen.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **9163 R_{F₂}(⟨3,2,m⟩) ≥ 44811 m**, also L ≥ **4,8904288988…** | H/N, relativ zu den gegengelesenen Rahmeneingängen | Alle Breiten, nicht nur k=1; neuer F₄-Preis und exaktes ganzzahliges Zertifikat |
| **Fano-Satz F5/2:** 2(dₓ−cₓ) ≤ 5vₓ−3hₓ | H/N | Beliebige sieben Teilräume X_p über jedem Körper der Charakteristik 2; vₓ=dim Σ p⊗X_p, hₓ=dim Σ X_p |
| **F₄-Normalpreis:** 2K ≤ 26(D−u)+12η+9t+5u | H | Alle Breiten, gemeinsamer zulässiger Rahmen mit konjugierten inneren F₄-Farben; keine Minimalität nötig |
| F₄-Quadrik und gemischter Raum haben pro Normale jeweils nur Rang 2 (statt der generischen gemeinsamen 6) | H/N | Alle 42 binären Rang-zwei-Labels; tatsächliche H-Räume nicht vorausgesetzt |
| An der neuen arithmetischen Ecke gilt u=3t, M/u=32/9, L/t=56/9, und der Normalpreis muss voll ausgeschöpft sein | H/N | Notwendige Relaxation, **kein** Verfahren |
| In einem einzelnen Normalenkoeffizientenkanal t=1: voller 15-dimensionaler Produktspann erzwingt Rang ≥7 des linearen ℓn-Spanns | N/H (vollständige F₄-Rechnung) | Alle beliebigen Träger aus den 42 Labels; nicht für gekoppelte mehrdimensionale Kanäle behauptet |
| Die stärkere lokale Fano-Lift-Vermutung „lokal kompatible lineare Karte ist global“ ist falsch | N | Expliziter 3D-Teilraummodellzeuge, kein Brent-Gegenverfahren |
| L(F₂)>54/11, 79/16 und exakte Steigung über größeren Körpern bleiben offen | V/Grenze | Nachtauftrag noch in Arbeit |

**Urteil zuerst.** Die Verbesserung der Geraden ist numerisch klein (vorher 16632/3401 ≈4,89032637). Der wichtigere Schritt ist ein anderes Verfahren: Nicht mehr ausschließlich generische innere Farben verwenden. Die zulässigen konjugierten F₄-Farben zerlegen die 42 binären Rang-zwei-Labels in sieben gekoppelte Sechsergruppen mit zwei projektiven Richtungen. An ihnen erzwingt der Fano-Hamming-Code einen quantitativen Schattenpreis, ohne irgendeine Aufzählung großer Verfahren. Damit ist eine bisherige Gleichheitsecke ausgeschlossen; eine andere skalierbare Relaxationsecke bleibt. Keine Behauptung über einen neuen exakten Einzelrang. Der Fano-Satz ist auch als Werkzeug für andere rein erzeugte Räume brauchbar; eine eigenständige Literatur-Neuheitsprüfung wurde nicht durchgeführt.

## 1. Gemeinsamer Rahmen [Ü/H]

Eingänge: [Fable Randtypsteigung](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/claude/fable-randtyp-steigung.md) §§1–5, [Quadrikpreis](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md) §§2–3, [Moonshot II](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/chatgpt-moonshot-f2-frobenius-kanalpreis.md) §§2–6 und [Opus' Gegenlesung #2229](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/opus-gegenlesung-moonshot-f2-steigung.md) insbesondere Rahmenpräzisierung R. Lemma F aus [opus-binaerer-schritt-m10-12.md](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md) §1; NS aus [Kopplungspreis #1977](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md) §3. qOm_le in lean/YangBounds/SlopePairSpace.lean verlangt Scaled M, nicht Moves.

Gegeben ein binäres Verfahren der Länge r, k=5m−r. Erweitere den Körper für die Rahmenwahl, ändere aber nicht die binären Koeffizientenmatrizen A_s. Setze ausdrücklich

    ω²+ω+1=0, φ=(1,ω), ψ=(1,ω²).
    ℓ=A_s φ, ℓ̄=A_s ψ=ℓ^[2]     (ursprüngliche binäre Außenbasis).

Diese Wahl ist **nicht generisch in der inneren Farbe**, aber zulässig: φ und ψ sind unabhängig, kein nichtnuller binärer Linksfaktor verschwindet auf φ, und κ=(φ^[2])·w_Q=1 für w_Q=(ω,1). Lemma F gilt also. Eine äußere Normierung λ=v·ℓ überall ungleich null kann über einem unendlichen Erweiterungskörper generisch gewählt werden. Innere Dualvektoren w_Q=(ω,1), w_π=(ω²,1) erfüllen die vier verlangten Paarungen. Setze a=ℓ/λ, b=ℓ̄/λ, ggf. danach gemeinsamer äußerer Basiswechsel. Die gewöhnlichen Räume:

    J=im Q, K′=ker Γ, S=JP₁, C=K′P₁,
    H={h∈J:a_i h∈J für alle i}, n=dim H=3k+g+d+e,
    ρ=dim K₁(H), K=dim K₂(H).
    U=K′ ∩ F^Ω, U₀=λU=ker Γ₀ ∩ F^Ω, u=dim U.
    D=dim{f∈K′: ∃w∈K′, w=b₀f auf Y}
    μ=dim{f∈K′:b₀f∈K′} in der Basis a₀=1.

Ω bezeichnet linke Rang-zwei-Stellen, Y den Rest. Γ₀ ist die unskalierte Ausgabekarte. U₀ ist binär definiert. Daher sind die beiden Einzelfarbränge L=dim Σℓ_i U₀=dim Σℓ̄_i U₀ gleich (Frobenius); M=dim Σ(ℓ_i U₀+ℓ̄_i U₀). Die Gleichheit der Ränge wird hier **nicht** aus einer behaupteten generischen inneren Farbe gewonnen. Setze

    Z_a=ker(a·:U³→V), Z_b=ker(b·:U³→V),
    t=dim(Z_a∩Z_b), η=dim(b·Z_a ∩ a·Z_b).

(Außenbasis und Multiplikation durch λ ändern die betreffenden Dimensionen nicht.) Für festen F₄-Farbwechsel bleiben DIM, D≤g+d+q, q≤g+d und die Θ-Dekodierung gültig. NS benutzt nur die Unabhängigkeit φ,φ^[2] und die Profilgleichungen, also auch diese Farbe. Für P2* und Alt* werden die äußeren Richtungen wie in den jeweiligen Herleitungen gültig gewählt: für P2* q₀≠0 auf Ω, für Alt* Moore-Rahmen. Diese sind nur gemeinsame Außenbasiswechsel bzw. dieselbe generisch gewählte Normierung v; L,M,t,η,K,ρ und die übrigen benutzten Größen bleiben im selben Rahmen. Keine Zeile, die zusätzlich Einzelfarbränge bei Spezialisierung mit einem generischen inneren Maximum vergleicht (insbesondere CV2), wird in das Zertifikat aufgenommen.

## 2. Satz F5/2: reine Fano-Hüllen [H]

Sei X ein endlichdimensionaler Raum über einem Körper F der Charakteristik 2, seien X_p⊂X Teilräume, p∈F₂³\{0}. Schreibe

    hₓ=dim ΣX_p,  dₓ=Σ dim X_p,  cₓ=dim ∩X_p,
    E=Σ_p p⊗X_p, vₓ=dim E.

Ersetze X durch ΣX_p. Zu zeigen:

    2(dₓ−cₓ) ≤ 5vₓ−3hₓ.                           (F5/2)

### 2.1 Der Relationscode

Die lineare Abbildung ⊕X_p→E, (x_p)↦Σ p⊗x_p, hat Kern der Dimension dₓ−vₓ. Der binäre Code ker[p] in F^7 ist exakt der vierdimensionale Raum

    x_p=x₀ + Σ_i p_i x_i.

Denn die konstante Funktion und die drei Koordinatenfunktionen liegen im Kern: Σp_i=0 und Σp_i p_j=0 in Charakteristik 2. Sie sind unabhängig (auswerten an den sieben Punkten); die Matrix [p] hat Rang 3. Die Aussage gilt komponentenweise mit X-wertigen Koeffizienten. Sei R₁ der Raum der linearen Koeffiziententripel x=(x₁,x₂,x₃), zu denen ein x₀ mit x_p∈X_p existiert. Der Kern des Abwerfens von x₀ besteht genau aus ∩X_p. Also

    r₁=dim R₁=dₓ−vₓ−cₓ.

### 2.2 Kreuzbild und Pivotpreis

Für jede äußere Form f=(f_i) und x∈R₁ liegt

    Σ_p f(p) p⊗(x₀+p·x) = f×x

in E. Gleichheit komponentenweise: die Summe der quadratischen Monomwerte ist null; die Summe p_i p_j p_k ist genau dann 1, wenn i,j,k paarweise verschieden sind. Damit ist die rechte Seite das gewöhnliche Kreuzprodukt in Charakteristik zwei mit X-wertigen Einträgen. Die Kontraktion γ_f:E→X bildet f×x auf null ab. Für generisches f, das auf keinem p verschwindet, ist γ_f surjektiv und sein Kern hat Dimension vₓ−hₓ.

Der Kern von x↦f×x in R₁ besteht genau aus R₁∩(F f⊗X). Sei s dessen generische Dimension. Wähle drei unabhängige generische f (bei Bedarf nach Körpererweiterung); die drei Räume F f⊗X liegen direkt, und damit 3s≤r₁. Für generisches f hat also das Kreuzbild mindestens 2r₁/3 Dimensionen. Folglich 2(dₓ−vₓ−cₓ)=2r₁≤3(vₓ−hₓ). Umstellen gibt F5/2.

Dies verlangt keine reine Punktdirektheit, keine Sättigung von E und kein festes X_p-Register. Scharf z.B. X_p=X für alle sieben (vₓ=3hₓ, dₓ=7hₓ, cₓ=hₓ) oder für sechs voll, einen null. Der Prüfer testet alle 5^7=78.125 Familien in Dimension 2 und 4.000 deterministisch erzeugte höhere/niedrigere Modelle. Es wird keine Vollständigkeit oberhalb Dimension 2 behauptet.

## 3. Der F₄-Normalpreis [H]

### 3.1 Zwei Projektivpunkte auf jeder binären Geraden

Für jede binäre Rang-zwei-Matrix A=(u,v) ist ℓ=u+ωv, ℓ̄=u+ω²v. Die Normale

    N₀=ℓ×ℓ̄=u×v=p∈F₂³\{0}

ist unabhängig von den sechs möglichen geordneten Basen (u,v) der binären Ebene p^⊥. Über F₄ haben diese Basen genau zwei projektive ℓ-Richtungen, konjugiert zueinander, und jeweils drei Skalierungen durch F₄*. Dies folgt auch direkt aus den fünf Punkten von PG(1,4): drei binär und zwei nichtbinär.

Für einen skalaren Stellenraum W mit W* als Koeffizientenraum seien ξ_s die Auswertungskovektoren, X_p=span{ξ_s:Normalentyp p}. Dann X=ΣX_p=W*, hₓ=dim W. Schreibe n_i für die drei binären Normalenfunktionen und

    U_N=Σ n_i W,  vₓ=dim U_N=dim Σ p⊗X_p

(dualer Zeilenrang). Definiere die beiden Stellenwert-Räume

    Q_W=span{ℓ_iℓ_j W : i≤j},
    M_W=span{ℓ_iℓ̄_j W : i,j=1,2,3}.

Der quadratische Raum hat dim Q_W≤6hₓ (und auch ≤2dₓ). Auf jeder normalen Gruppe besitzt die Auswertung der sechs Quadriken wegen der zwei Projektivpunkte Zeilenrang höchstens 2. Die Skalierung der ℓ-Richtung skaliert alle Quadrikeinträge zugleich.

Im gemischten Raum heben sich Skalierungen auf: γγ²=1 in F₄*. Seine zwei Zeilen am Normalentyp p sind die beiden Matrizen B_p=ℓℓ̄ᵀ und B̄_p=ℓ̄ℓᵀ. Ihre Summe ist die alternierende Matrix N(p) mit den drei Offdiagonalpaaren p (über Kreuzprodukt identifiziert). Die Zeilenspanne des gemischten Produktraums liegt also in

    Σ_p B_p⊗X_p + Σ_p N(p)⊗X_p.

Der zweite Summand hat Rang vₓ. Im Quotienten der 3×3-Matrizen nach dem alternierenden Raum wird B_p durch gemeinsame Diagonal- und Offdiagonal-Summen beschrieben. Auf der Diagonale steht ℓ_i³, also 0 genau beim Normalentyp p=e_i und sonst 1; offdiagonale Summen sind die Koordinaten von p (in fester Permutation). Die Summe dieser Quotientenvektoren über die sieben p ist null: jede Diagonale erscheint sechsmal, die Summe aller p ist null. Für jedes x∈∩X_p ist also Σ B_p⊗x im normalen Summanden, weil jede alternierende Matrix in der Spanne von N(p) liegt und x in allen X_p ist. Damit ist

    dim M_W ≤ vₓ + dₓ − cₓ.

Und U_N⊂M_W (die drei antisymmetrischen Summen). Folglich gilt durch F5/2

    dim Q_W + M_W modulo U_N
       ≤ 6hₓ + dₓ − cₓ ≤ (9hₓ+5vₓ)/2.           (NP4)

Dies zählt Räume, nicht Punkte; Wiederholungen eines Labels und beliebige Koeffizientenkanäle sind zugelassen. Zusätzlich dₓ≤3vₓ−2hₓ: wähle eine Basis von X aus der Vereinigung X_p und für jedes X_p seine Echelon-Pivotstellen. An jeder Basisstelle j ist mindestens ein Pivot vorhanden. Die zugehörigen p spannen einen Raum vom Rang r_j≥1; die darauf gestützten führenden Tensorvektoren aller j sind unabhängig, also Σr_j≤vₓ. Es gibt höchstens 3r_j−2 solche verschiedene binäre Punkte. Somit dₓ≤3vₓ−2hₓ. Die letzte Variante liefert schwächere, separat testbare Zeilen, nicht den besten Endschluss.

### 3.2 Anwendung auf echte Brent-Fehler

Für h∈H setze p_i(h)=π(a_i h), w_i(h)=p_i(h)+b_i h. Die beiden Fehlertripel E=a×w und E′=b×w gehören nach den übernommenen Brent-Identitäten zu K′³, und E′=b₀ E auf Y. Sei H_Y={h:E|Y=0}, codim χ≤2(D−u). Sei H_*={h∈H_Y:b·E=0}, codim in H_Y höchstens η. Denn E∈Z_a, E′∈Z_b und b·E=a·E′. Benutze in diesem Abschnitt die ursprüngliche binäre Außenbasis (nicht willkürliche generische Koordinaten).

Auf Ω bedeutet die letzte Nullbedingung N₀·w=0. Da ℓ und ℓ̄ unabhängig sind, gilt dort eindeutig

    w=ℓ f+ℓ̄ g.

Dann λE=N₀g, λE′=N₀f gehören zu U₀³. Also f,g∈W={z auf Ω: n_i z∈U₀ für alle i}, dessen Dimension t ist (invertierbare Stellen-Skalierung der üblichen Normalengerade). U_N⊂U₀, daher vₓ≤u.

Für eine quadratische Relation T mit sämtlichen Koeffizienten in H_* gilt die übernommene Polaridentität

    N·z(T)=G(T)+u_B(Ta),  G(T)=Σ_{i≤j} a_i w_j(T_ij),

wobei u_B∈D₁ und N·z(T)∈Z mit Z∩K′=0. Der Polarvektor detektiert T injektiv nach Lemma F. Auf Ω gehört λG in Q_W+M_W. Auf Y gilt G=u_B. Daher ist die Abbildung der Relationen in (Bild(λG|Ω) modulo U₀) plus D₁|Y injektiv: Nullbild impliziert N·z(T)∈Z∩K′=0 und T=0. Die Y-Bilddimension ist höchstens D−u. Der Übergang von H zu H_* kostet höchstens sechs Koeffizientenslots pro fehlender H-Dimension. NP4 liefert daher

    K ≤ 6[2(D−u)+η] + (9t+5u)/2 + (D−u),
    **2K ≤ 26D−21u+12η+9t.**                       (F4e)

Das ist der neue Preis. Die frühere 12t-Normalgrenze bleibt zusätzlich gültig. Die Herleitung hat keine Breitenbeschränkung. Ihre spezielle innere F₄-Farbe ist entscheidend, nicht die Tatsache, dass irgendein Erweiterungskörper genommen wurde.

## 4. Homogener Schluss und exactes Zertifikat [H/N/Ü]

Die nichtnegativen Zeilen:

    I1=2m−19k−7g−6d−6e+K,
    I2=m−9k−3g−3d−3e+ρ,
    P1=13(D−u)+6η+12t−K,
    P2s=13(D−u)+2M−2u+2t+3η−K,
    A*=11D+7u−3μ−2K,
    R0=L−3ρ, E1=3u−L−t−η, E2=2L−M−η,
    Dcap=g+d+q−D, qcap=g+d−q,
    F4e=26D−21u+12η+9t−2K.

Alle außer F4e aus den in §1 bezeichneten Eingängen. Im gemeinsamen Rahmen gelten I1,I2 durch HP₂⊆S, HP₁⊆J; E1,E2 sind reine Rangformeln. P2s und A* sind die gegengelesenen Preise. Exakte Identität:

    15060m − 137445k =
       1905 I1 + 11250 I2 + 103 P1 + 660 P2s + 145 A*
       +3750 R0 + 6390 E1 +1320 E2
       +22590 Dcap +22590 qcap
       +1905 g +45180 e +435 μ +426 F4e.

Somit nach Kürzen des linken Ausdrucks durch 15: 1004m≥9163k. Mit k=5m−r äquivalent zu

    9163r ≥ 44811m.

Für r≥5m trivial; andernfalls gilt das Zertifikat. 44811/9163 ≈4,8904288988, strikt größer als 16632/3401. Alle Koeffizienten werden von certificate.py ganzzahlig geprüft (kein LP-Solver im Nachlauf). Die alte Arithmetik wurde nicht als neue Leistung gezählt.

**Wie klein der Gewinn ist:** Die Differenz zur bisherigen stärksten gegengelesenen Schranke beträgt nur rund 0,000103. Bis zum Körperabstands-Ziel 54/11=4,90909 bleibt eine beträchtliche Lücke. Der Mehrwert dieses ersten Nachtabschnitts ist das neue strukturelle Fano-Lemma und der neue feste-F₄-Rahmen, nicht die Zahl allein.

## 5. Der neue Rest und die nächste Angriffskarte [H/N/V]

Der folgende skalierte Rand erfüllt alle benutzten Zeilen mit Gleichheit:

    (m,k,g,d,e,q,D,u,μ,ρ,K,L,M,t,η)
    =(64141,7028,0,483,0,483,966,810,0,560,8148,1680,2880,270,480).

Das ist eine zulässige Arithmetik, kein Verfahren. Insbesondere u=3t und L/t=56/9<7, M/t=32/3<12. Weil P1 und F4e zugleich aktiv sind, wird der Normalenraumpreis ausgeschöpft. NP4 kann dann nur Gleichheit haben, wenn vₓ=u=3t, quad Rang 6t und der gemischte Beitrag modulo U_N Rang 6t besitzt. Also U₀=Σ n_iW mit drei direkten Koeffizientenslots, und **die fünfzehn F₄-Produktfunktionen (6 Quadriken, 9 gemischte) sind auf W gemeinsam injektiv.** Das ist ein neuer, sehr präziser Rest:

    dim ℓ n W = 56t/9 unter gleichzeitig
    dim (ℓ² + ℓℓ̄) W = 15t    (hier ℓ² bezeichnet den ganzen quadratischen Spann).

### 5.1 Ein skalarer Kanal fällt bereits [N/H]

Sei t=1 und W=span(w) binär definiert. Alle Ränge der Funktionsprodukte mit W sind die entsprechenden Ränge auf der Menge der Labels, auf denen w nichtnull ist (Vielfachheiten ändern nichts). Der skalare Funktionsraum A₁=span{ℓ_i n_j} hat Rang 8 auf allen 42 Labels. Vollständige F₄-Rechnung (two_relation.py):

- Jede der (4^8−1)/3=21.845 projektiven Nichtnullrelationen wird auf ihren Nullträger getestet. Nur 14 haben dort den vollen Produktfunktionsrang 15.
- Schnitt jeder der 91 Paare dieser 14 möglichen Nullträger hat Produktfunktionsrang kleiner als 15. Daher kann ein beliebiger Unterträger mit vollem Rang 15 höchstens eine unabhängige Relation in A₁ tragen, d.h. sein A₁-Rang ist mindestens 7. Das ist ein vollständiger Test auf der skalaren Ebene, keine Monte-Carlo-Aussage.
- Es gibt tatsächlich einzelne zulässige Relationen (die 14), also die stärkere „A₁ muss vollen Rang 8 haben“ wäre falsch.

Um diesen Befund für beliebiges t zu nutzen, müsste der Gleichheitsfall 15t einen **quantitativen Mehrkanalsatz** liefern, z.B. dim(ℓ n W)≥7t oder eine entsprechende Verlustungleichung bei nichtvoller 15t-Dimension. Dann wäre der neue Rand ausgeschlossen, und der Verlust könnte direkt in die Steigungsbilanz eingehen. Skalare Labeltests allein begründen keine solche Übertragung.

### 5.2 Ein versuchter lokaler Lift ist tatsächlich falsch [N/H]

Bei den Fano-Teilräumen X_p liegt ein natürlicher Induktionsversuch nahe: Eine linear von p abhängige Klasse modulo E=Σ p⊗X_p, die für jeden p in der lokalen Faser liegt, sollte durch einen einzigen Koeffizienten x kommen. Das würde eine stärkere Pivotklassifikation geben. Der folgende kleine Zeuge widerlegt die Aussage:

    X=F₂³, X_p in Maskenreihenfolge p=1..7:
    {0,3,5,6}, {0}, {0,6}, {0,7}, {0,4}, {0,2}, {0,3}.

(hₓ,dₓ,cₓ,vₓ)=(3,7,0,7). Setze Q=(F₂³⊗X)/E.
Raum lokalkompatibler linearer Karten s:F₂³→Q mit s(p)∈π(p⊗X) hat Dimension 4; Karten aus einem gemeinsamen x haben Rang 3. Der Prüfer verifiziert beide Ränge exakt. Das widerlegt nicht F5/2 und ist kein Matrixmultiplikationsverfahren. Es ist aber eine Abbruchmarke gegen eine allzu starke lokale Verklebung, wie bei CA.

### 5.3 Nächster Teilangriff [V]

1. Vor allem den Mehrkanalrest aus §5.1 angreifen: entweder ein Rangtransfer von den 15 Produktfunktionen auf ℓ n, oder ein echter mehrdimensionaler Träger, der den skalaren Rangtransfer widerlegt. Dazu die Binärdefinition von W und das F₄-konjugierte Paar getrennt nutzen.
2. Die beiden übrigen Fehlerklassen (η und Y-Rand) in den festen F₄-Rahmen übertragen; bisher bleiben dort die alten Preise 6η und 13(D−u). Auch ein gemeinsamer Rangpreis anstelle dieser getrennten Slots wäre sinnvoll.
3. Der neue Fano-Satz und NP4 sind eng formulierte lineare Lemmata, gut geeignet für unabhängige Gegenlese und Lean. Erst danach als Eingang einer Stufenprüfung behandeln.

## 6. Nachrechnung und Lieferzustand [N]

Prüfer: standardbibliothekbasiertes F₂/F₄-Rechnen. check.py prüft die komplette Sechsergruppenstruktur, alle 78.125 Fano-Teilraumfamilien in Dimension 2, 4.000 weitere deterministische Familien und 160 ausgewählte Normalproduktmodelle (inkl. scharfe zusätzliche Modelle), den nichtglobalen Lift sowie zwei vollständige Brent-Identitäten: der binäre 79er s0 aus dem Repo und einen neu aus einer vorgegebenen linearen Relation erzeugten 121-Term-Zeugen (nicht sparend). Dessen H-Relationsdimension ist 1 und K=3 in der festen F₄-Farbe; der 79er hat n=5,K=0. Ein Ausgabebit-Wechsel wird als falsches Brent-Tensor verworfen. certificate.py prüft die exakte Identität und zwei mutierte Zertifikate. two_relation.py prüft das vollständige skalare Register. s0.json ist aus dem bisherigen Moonshot-II-Prüfer übernommen (Git-Blob d11fda0ab29af2264f8b2361064c70ce4c5de541). Kein Lösch-/Suchkatalog großer Breite.

**Keine Statussetzung.** Die neue Steigung bleibt bis zur unabhängigen Gegenlese behauptet; die Rechnungen sind nachgerechnet, nicht formalisiert. Das Nachtziel bleibt aktiv.
