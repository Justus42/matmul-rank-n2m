Außerhalb der Stufen, ungeprüft, kein Status.

# Globale Operatorstarrheit II — Quotientenoperator, Schlupfraum und Mischrang

**hergeleitet (Prosa)** — Ein globaler Quotientenoperator auf dem rechten Paarraum liefert einen strukturellen Ersatz für die bisherige Spektralabrechnung. Sein Kern auf der Y-Seite ist ein konkreter Tensorraum, dessen Dimension der gesamte Schlupf ist. Daraus folgen ein universeller Teilmengen-Rangtest auf Ω, ein gemeinsames lokales Schnittbudget sowie eine Quantisierung des Mischrangs bei Restriktionen. Anwendungen: Im A₁₁-Zweig mit u=8 und einem unbenutzten Ergänzungskanal muss der Mischrang zu m'=10 exakt 3 sein (unter dem Quotientenrahmen). Im reinen A₁₀-Frobeniuszweig u=8 muss die Projektion des Ω-Paarraums auf die neun H-Koordinaten Rang 8 behalten, sobald der A₉-Endsatz gilt. Kein Gesamtausschluss A₁₀/A₁₁, keine neue asymptotische Ranguntergrenze.

## 0. Lesestand und Rahmen

**übernommen (Quelle)** — `Justus42/matmul-rank-n2m`, `main`, Commit [70de5730a930869a85d9d870b126cc39cbfe7354](https://github.com/Justus42/matmul-rank-n2m/commit/70de5730a930869a85d9d870b126cc39cbfe7354). Lesebasis aus `erkundung/char2-allgemein/`: `chatgpt-a-familie-9-11.md` (AF, insbesondere §§0–3,6–7), `chatgpt-a10-ungerade.md` (AU, §§1–3), und die im vorangegangenen Chat gelesenen `claude/chatgpt-a9-uomega-budget.md` (UB), `claude/chatgpt-a9-globaler-starrheitssatz.md` (GS), `claude/chatgpt-a9-lean-bruecke.md` (B) und `claude/chatgpt-a9-wegdatei-starrheit.md` als Kontext (letztere nicht als mathematische Voraussetzung). Die älteren Berichte werden nicht erneut vollständig gegengelesen. Eine begrenzte Repo-Suche nach entsprechenden Begriffen lieferte keine Treffer, ist aber keine Neuheitsprüfung. Selbst gewählter Forschungsangriff auf Wunsch von Justus, kein vorgegebener Repo-Auftrag; früherer Gesprächskontext war eingeblendet. Kein Lean, keine numerische Suche, keine Fremdmodelle/Subagenten, keine Änderung des Repositories.

**übernommen (Quelle)** — A-Profil aus AF: r=5m−1, dim H=3, J=HP₁⊕G₀, dim G₀=j=m−9, S=K′, dim S=2m−1, C=SP₁=S⊕F^Ω, dim C=3m, |Y|=4m−2, |Ω|=m+1. Verwendet für m=9,10,11; größere m nur unter explizit denselben Rahmenhypothesen, nicht automatisch für alle kurzen Verfahren. A=F³, W=F^m, E=A⊗W, V⊂E der geometrische Zeilenraum, dim V=2m−1. Auf allen Stellen z=a⊗q, Tz=b⊗q−a⊗p, Nz=−b⊗p. Auf Ω ist a,b unabhängig; auf Y gilt b=βa. Die Klassen [b_ω⊗q_ω] bilden eine Basis von E/V (AF (11), (15), §3.3); [a_ω⊗p_ω] sind dieselben Klassen. Ferner V=⊕_P X_P mit X_P=P⊗W_P, P₀=1, W_P=π₀X_P⊂W; T,N blocktreu. Die Y-Paare (z,βz) bilden eine Eigenbasis der Begleitmatrix [[0,I],[-N,T]] auf V². π₀:V→W ist surjektiv. Kontraktion π_f=π₀A_f, wobei A_f auf X_P als f(P)I wirkt. U′=span_Ω(q,p)⊂W², u=dim U′; R=ker(F^Ω→U′). D=ker(π₀,π₀T,π₀N), V∞=ker π₀.

Das Vorzeichen in B′=(π₀,π₀T,−π₀N) wird bewusst gewählt, damit U′ die Paare (q,p) ohne Vorzeichenwechsel enthält. Die zusätzliche Hypothese für den Quotientenoperator ist

    B′(V∞)=0×U′.                                      (Q0)

Sie ist in UB für A₉ und AU für A₁₀ im geeigneten Rahmen hergeleitet; §3 unten überträgt das Kriterium. §§1.1–1.2 brauchen Q0 nicht. Das bloße Vorliegen einer geometrischen Teilkonfiguration genügt nicht: insbesondere die Θ-Quotientenbasis ist wesentlich.

## 1. Globaler Schlupfraum und normaler Relationsrang

### 1.1 Dimensionssatz (charakteristikfrei)

**hergeleitet (Prosa)** — Identifiziere A⊗(W⊕W) mit E⊕E. Setze s=|Ω|=m+1 und

    S_sl = (A⊗U′) ∩ (V⊕V),       ε = dim S_sl.        (Q1)

Die Projektion A⊗U′→(E/V)² ist surjektiv: Für u_ω=(q_ω,p_ω) sind die Bilder von a_ω⊗u_ω und b_ω⊗u_ω genau (0,[b_ω⊗q_ω]) und ([b_ω⊗q_ω],0). Die 2s Vektoren bilden eine Quotientenbasis. Also

    ε = 3u − 2s = 3u−2(m+1).                           (Q2)

Die Projektion F_sl:V²→A⊗C_U, C_U=W²/U′, ist ebenfalls surjektiv, weil E²=V²+(A⊗U′). Ihr Kern ist S_sl. Damit ist ε ohne irgendeine Spektralklassenrechnung nichtnegativ. Die numerische Untergrenze u≥ceil(2(m+1)/3) folgt direkt aus der Θ-Quotientenbasis; für A₉, A₁₀, A₁₁ sind dies 7,8,8. Zusammen mit u≤m−1−dim D aus der Brücke erhält man die Defektgrenzen 1,1,2. Bei Q0 gilt Gleichheit u=m−1−dim D. Die bekannte Zahlenuntergrenze wird hier strukturell neu interpretiert, nicht verbessert.

| m | u | ε | dim D bei Q0 |
|---|---|---|---|
| 9 | 7 | 1 | 1 |
| 9 | 8 | 4 | 0 (durch DQ ausgeschlossen) |
| 10 | 8 / 9 | 2 / 5 | 1 / 0 |
| 11 | 8 / 9 / 10 | 0 / 3 / 6 | 2 / 1 / 0 |

### 1.2 Normaler Relationsrang, ein Ω-Test ohne Y-Suche

**hergeleitet (Prosa)** — Für jede Teilmenge I⊆Ω gilt, weil die entsprechenden 2|I| Quotientenbasisvektoren unabhängig sind,

    3 rk{u_ω : ω∈I} ≥ 2|I|.                           (Q3)

Insbesondere dim(R∩F^I)≤floor(|I|/3). Stärker: Sei n_ω=a_ω×b_ω als Kovektor aufgefasst. Identifiziere A⊗R mit Familien (v_ω)∈A^Ω, deren drei Koordinatenvektoren in R liegen. Dann ist

    L_R:A⊗R → F^Ω,    (v_ω) ↦ (n_ω(v_ω))_ω           (Q4)

injektiv. Denn L_R(v)=0 bedeutet v_ω∈span(a_ω,b_ω). Wegen v∈A⊗R gilt zugleich Σ v_ω⊗u_ω=0; die beiden Vektoren je Ω sind jedoch bereits modulo V² unabhängig. Folglich alle v_ω=0. Eine Paarrelation darf daher nicht vollständig in einem Büschel konkurrenter Rohgeraden getragen sein: Wähle einen gemeinsamen Punktvektor P≠0 und v_ω=r_ω P. Das gilt auch bei wiederholten Normalen und ohne Frobeniusform.

Präziser ist S_sl≅coker L_R als Vektorraum: Unter A⊗F^Ω→A⊗U′ ist die Summe der lokalen Ebenen ⊕_ω span(a_ω,b_ω) injektiv abgebildet. Ihr Bild ist ein Komplement zu S_sl, weil es die doppelte Quotientenbasis liefert. Der Quotient des Ursprungsraums nach diesen Ebenen ist über n_ω gerade F^Ω, und der zusätzliche Quotient nach A⊗R liefert coker L_R. Damit ist Q4 ein rein aus Ω-Daten prüfbarer Rangtest. Insbesondere muss bei A₁₁,u=8 die 12×12-Matrix mit Spalten (n_{ω,i}r_{ω,j})_ω invertierbar sein (j=1,...,4 für eine Basis von R). Allgemein muss der Rang 3 dim R sein. Das ist keine zusätzliche unabhängige Bedingung, wenn die volle Θ-Basis bereits erzwungen ist, wohl aber eine kompakte Ersatzfolge für reduzierte Paar-/Normalendaten; kein Anspruch auf Äquivalenz zur gesamten Θ-Bedingung.

### 1.3 Quantitative Fassung des G2-Rangarguments

**hergeleitet (Prosa)** — Setze q_Ω=rank span(q_ω)=d_q und Z=span z_ω. Die Quotientenbasis liefert dim((A⊗span q_ω)∩V)=3d_q−s, also dim Z≤3d_q−s. Eine Relation c der z_ω wird durch c↦Σ c_ω a_ω⊗u_ω injektiv in A⊗ker(U′→span q_ω) abgebildet: Die erste Komponente ist null, die zweite hat modulo V die Koeffizienten c in der Quotientenbasis. Folglich

    s−3(u−d_q) ≤ dim Z ≤ 3d_q−s.                     (Q5)

Insbesondere d_q=u ⇒ dim Z=s (der Graphfall aus GS G2), ohne Frobenius und für jede A-Familie. Diese Schranken sind nötig, nicht hinreichend. Ihre Kombination reproduziert Q2≥0.

## 2. Der eigentliche Operatorstarrheitssatz

### 2.1 Quotientenoperator und Intertwiner

**hergeleitet (Prosa)** — Setze jetzt Q0 voraus. Für jedes u=(q,p)∈U′ gibt es einen Lift hat z(u) mit B′hat z=(q,−p,0): auf Ω folgt das aus den Lifts (UB (9A), AU (7)), dann linear fortsetzen. Definiere auf C_U=W²/U′ einen Operator

    L_U([q,p]) = [(π₀Tv+p, −π₀Nv)],  π₀v=q.           (Q6)

Die Wahl v ist belanglos, denn die Differenz liegt in V∞, deren letzte B′-Komponenten nach Q0 in U′ liegen. Wird der Vertreter (q,p) um (q′,p′)∈U′ geändert, so kann v um hat z(q′,p′) geändert werden. Dessen B′-Bild ergibt im Ausdruck exakt (−p′+p′,0)=0. Damit ist L_U wohldefiniert.

Auf V² definiere K′(v,w)=(Tv+w,−Nv). Dieser Operator ist zur Begleitmatrix [[0,I],[-N,T]] konjugiert über (v,w)↦(v,w−Tv), also diagonalisierbar mit Y-Eigenbasis (z,βz−Tz)=(a⊗q,a⊗p). Hier bezeichnet K′ nur diesen Operator, nicht den älteren Ausgabekern K′=S.

Für jeden Kovektor f auf A gilt π_f=π₀A_f, und A_f kommutiert mit T,N. In Q6 kann daher für q=π_f v der Lift A_f v gewählt werden. Auswerten an jeder ersten Tensorkoordinate liefert

    F_sl K′ = (I_A ⊗ L_U) F_sl.                        (Q7)

Das ist die globale Operatorstruktur: Die Begleitmatrix auf Y wird nach Herausquotientieren des einen Schlupfraums zum Tensorprodukt der Identität auf A mit einem einzigen Operator auf dem rechten Paarquotienten. Insbesondere ist S_sl invariant, und L_U ist als Faktor eines diagonalisierbaren Operators selbst diagonalisierbar. Der Spektralzerfall von C_U braucht jetzt nicht als unabhängige Hypothese angenommen zu werden.

### 2.2 Spektralbudget als Dimensionszerlegung

**hergeleitet (Prosa)** — Sei C_{U,β}=ker(L_U−β). Da F_sl surjektiv ist und Q7 gilt, bildet der β-Eigenraum von K′ (Dimension m_β) auf A⊗C_{U,β} surjektiv ab. Der Kern hat Dimension m_β−3dim C_{U,β}. Identifiziere C_U^* mit (U′)^⊥. Ein β-Eigenfunktional (ξ,χ) von L_U^* erfüllt nach Q6 für alle v,p

    ξ(π₀Tv+p)−χ(π₀Nv)=β ξ(π₀v)+β χ(p).

Variation von p ergibt ξ=βχ, danach χπ₀(β²I−βT+N)=0. Umgekehrt annihiliert (βχ,χ) für jedes solche χ auch U′: Setze in χπ₀(β²I−βT+N)=0 die Ω-Lifts v_ω mit B′v_ω=(0,q_ω,p_ω) ein. Es folgt χ(−βq_ω−p_ω)=0. Somit dim C_{U,β}=δ_β in der Notation von AU/UB. Diagonalisierbarkeit und Q7 ergeben

    C_U = ⊕_β C_{U,β},     S_sl = ⊕_β (S_sl∩ker(K′−β)),
    dim(S_sl∩ker(K′−β))=m_β−3δ_β=ε_β ≥0.              (Q8)

Also Σδ_β=2m−u, Σε_β=ε, die bekannten Spektralbudgetformeln. Die Herleitung benötigt weder einfache Eigenwerte noch eine Enumeration der Profile. Sie braucht Q0 und den vollständigen Θ-/Y-Rahmen. Der Vorteil gegenüber der bloßen Rechnung ist Q7 und die dadurch erzwungene Invarianz der Schlupfanteile.

### 2.3 Gemeinsames Budget für alle lokalen Blöcke

**hergeleitet (Prosa)** — Weil X_P²=P⊗W_P² gilt,

    S_sl ∩ X_P² = P⊗(U′∩W_P²),
    Σ_P dim(U′∩W_P²) ≤ ε.                             (Q9)

Die Summe ist direkt, da die X_P direkt summieren. Jeder lokale Schnitt ist K′-invariant (S_sl invariant, X_P² invariant). Auf W_P² ist der induzierte Operator (q,p)↦(T_P^q q+p,−N_P^q q), wobei T_P^q,N_P^q über π₀|X_P übertragen sind. Bei ε=0 hat also jeder lokale Paarraum trivialen Schnitt mit U′, und die Bilder P⊗(W_P² mod U′) summieren direkt zu A⊗C_U. Für ε=1 kann höchstens ein Block einen nichttrivialen Schnitt besitzen; dieser ist dann eine Eigenlinie. Allgemeiner darf jede nichttriviale Vertikalrichtung (0,w) in einem lokalen Schnitt nicht als eine einzige Dimension gezählt werden: K′ liefert auch (w,0), linear unabhängig.

Global sei W_vert={w∈W:(0,w)∈U′}. Für v∈V∩(A⊗W_vert) gilt (0,v)∈S_sl; nach Q7 auch K′(0,v)=(v,0)∈S_sl. Daher

    2 dim(V∩(A⊗W_vert)) ≤ ε.                          (Q10)

Dies ist ein gemeinsames, nicht je Spektralklasse oder je Block neu verfügbares Budget. Q9 ist nur eine Unterabrechnung von S_sl: Es kann nichtlokale Schlupfvektoren geben, also nicht Gleichheit unterstellen.

### 2.4 Quantisierung des Restriktions-Mischrangs

**hergeleitet (Prosa)** — Sei G⊂W ein zu löschender Eingabekanalraum, π_G:E→A⊗(W/G), K_G=ker(π_G|V), und

    δ_G = rk((π_G T,π_G N)|K_G)                       (AF (35)).

Nehme an, K_G hat Produktform A_0⊗G für einen Unterraum A_0⊂A, h=dim A_0. Für dim G=1 ist diese Form stets gegeben; bei größeren G ist sie eine Zusatzannahme. Setze C_G=Bild(G²→C_U), d_G=dim(U′∩G²), s_G=dim((L_U C_G+C_G)/C_G). Dann gilt

    h s_G ≤ δ_G ≤ h s_G + ε − h d_G,    s_G≤dim G.   (Q11)

Herleitung: Der Rang von K′:K_G²→V²/K_G² ist genau δ_G, da der freie zweite Eingang w∈K_G im Quotienten nicht beiträgt. Unter F_sl wird K_G² auf A_0⊗C_G abgebildet; der Kern auf K_G² ist A_0⊗(U′∩G²) (Dimension h d_G). Die induzierte Surjektion V²/K_G²→(A⊗C_U)/(A_0⊗C_G) hat somit Kerndimension ε−h d_G. Q7 bildet das betrachtete Bild auf A_0⊗((L_U C_G+C_G)/C_G) ab; dessen Dimension ist h s_G. Dies liefert beide Schranken. Schließlich L_U([0,p])=[p,0] liegt für p∈G in C_G, sodass die Modulo-Bilddimension nur von den dim G ersten Komponenten kommen kann. Der Fall ε=0 ergibt die exakte Quantisierung δ_G=h s_G, also insbesondere Teilbarkeit durch h, und bei h>0 d_G=0.

Für G eindimensional gilt zusätzlich d_G≥1 ⇒ s_G=0: C_G hat dann Dimension höchstens 1 und wird von [0,g] erzeugt, denn falls [0,g]=0, folgt auch [g,0]=L_U[0,g]=0. Im eindimensionalen Fall ist das Bild des Erzeugers wieder in C_G. (Q11) gilt auch ohne diese Verschärfung.

## 3. Reichweite des Quotientenrahmens und Geradenträger

**hergeleitet (Prosa)** — Aus AF (6) gilt ker eval_3=P₁ R_form mit eindeutigen linearen Koeffizienten, wobei R_form die formale Relationsmatrix ist (nicht der Paarrelationsraum R). Ist R_form modulo der gewählten affinen Koordinate X₀ rational spaltenunabhängig, so gilt S^(1)={f∈S:a₁f,a₂f∈S}=J. Der Beleg aus AU §2.1 ist charakteristikfrei: X_i F₂−X₀G_i=R_form L_i; modulo X₀ führt Kreuzmultiplikation auf X₂ L̄₁=X₁ L̄₂; die L_i sind linear, also L̄_i=X_i c. Daher F₂−R_form c durch X₀ teilbar, und f∈J. UB/AU zeigen dann aus dem Annihilator der Ω-Differenzvektoren exakt Q0. Dieser letzte Schritt verwendet nur die direkte Y-Blockzerlegung, die z-Spannbedingung auf Y, die B′-Liftidentitäten und die Dimension J, nicht die Charakteristik.

Eine rational spaltenunabhängige R_form kann nach Körpererweiterung modulo einer generisch gewählten Linearform X₀ spaltenunabhängig gehalten werden (nichtnulligen maximalen Minor nehmen, dessen endlich viele lineare Faktoren meiden; zugleich die endlich vielen tatsächlichen a-Punkte meiden). Die homogene Umkoordinierung ist innerhalb des bereits gewonnenen A-Rahmens zulässig: für η(a_s)≠0 wird a,b durch C a/η(a_s), C b/η(a_s) ersetzt (erste Zeile von C ist η); die linke Summandenskalierung wird in der Ausgabe kompensiert. V,T,N transformieren durch C⊗I und Ähnlichkeit, z,l,n^row jeweils zusätzlich durch denselben Stellenfaktor. Y-β bleiben unverändert, die Blockpunkte werden umkoordiniert. Für den H-Kanal wird in den rechten Koordinaten C auf den A-Faktor angewendet und h_s durch η(a_s)h_s ersetzt, so dass q_H=a′⊗h′. Ergänzungskomponenten bleiben unverändert. Damit transformieren die homogenen Präsentationen durch Variablen-/Basiswechsel und die entsprechenden Stellenfaktoren: HP₁ unveränderte Dimension, S mit Faktor η(a_s)^−1, C mit Faktor η(a_s)^−2. Ω, Y, Θ-Rang und Paar-Rang bleiben erhalten. Dies ist ein Wechsel innerhalb der algebraischen Normalform, kein neuer Lean-Moves-Satz. Q0 gilt im so gewählten Rahmen; D kann sich mit der affinen Kontraktion ändern.

**hergeleitet (Prosa)** — Die rationale Spaltenunabhängigkeit von R_form steht für A₉, A₁₀ (L=17 und L=18) in AF §1.3; für A₁₁,L=17 ergibt sie sich zusätzlich aus (6): Bei rationalem Rang 2 der beiden gemischten ℓ-Spalten sind diese zusammen mit R₀ unabhängig. Bei Rang 1 schreibt AF §1.2 die Spalten als konstante Richtung mal zwei unabhängige Linearformen λ₁,λ₂. Eine rationale Abhängigkeit der drei ganzen Spalten würde bedeuten, dass λ₂R₁−λ₁R₂ ein rationales Vielfaches von R₀ ist. Die H-Koordinaten von R₀=(X₀²,X₁²,X₂²) sind primitiv; das Vielfache muss eine polynomiale Linearform sein. Das wäre eine nichttriviale lineare Syzygie, im Widerspruch zu (6). Damit reicht Q0 im generischen Rahmen auch für den reinen A₁₁-Frobeniuszweig. **offen:** Für alle A₁₁,L=18-Varianten (insbesondere in Char. 2) wird die volle rationale Spaltenunabhängigkeit hier nicht pauschal behauptet. Q1–Q5 bleiben davon unabhängig.

### Exakte Geradenträgerformel

**hergeleitet (Prosa)** — Für eine nichtnullige Linearform η sei S_η der Unterraum der f∈S, deren a-Träger ganz auf η=0 liegt (über alle Stellen, nicht nur Y). Dann gilt

    S_η ≅ {L̄ homogene lineare Koeffizienten : R̄_form L̄=0},     (Q12)

wobei der Balken Reduktion mod η bedeutet. Denn ηF₂=R_form L ist nach (6) die eindeutige Darstellung der kubischen Relation. Reduktion gibt die rechte Seite. Ein anderer Vertreter von f ändert L um ηc. Umgekehrt ist R_form L bei einer reduzierten Syzygie durch η teilbar; Quotient ist ein Vertreter in M₂, dessen Auswertung von η annihiliert wird. Nullauswertung heißt F₂=R_form c, und (6) liefert L=ηc. Also ist die Abbildung bijektiv. Insbesondere ist volle rationale Spaltenunabhängigkeit mod η hinreichend für S_η=0. Dies verallgemeinert GS G5.

- A₁₀,L=17: S_η=0 für jede Gerade. Bei η nicht proportional zur einzigen gemischten Linearform ℓ ist die Spaltenunabhängigkeit modulo η wegen der Ergänzungszeile ℓ und der nichtnulligen reinen Spalte R₀ klar. Bei η=ℓ würde Abhängigkeit eine rationale Proportionalität der gemischten Quadrik F und R₀ modulo ℓ erfordern; R₀ ist dort in geeigneten Koordinaten (0,X₁²,X₂²), primitiv, also wäre die Proportionalität konstant. AF §6.1, insbesondere die Nichtnulligkeit der Normalenquartik (31), schließt genau dies aus. Diese Anwendung übernimmt die dortige K35a-Folge; nicht unabhängig geprüft.
- A₁₀,L=18: Setze κ=ℓ₂F₁−ℓ₁F₂ wie AF (8). Dann S_η≠0 genau dann, wenn η alle drei Komponenten von κ teilt. Denn mindestens eine der unabhängigen ℓ_i bleibt mod η nichtnullig; die reduzierten Spalten sind genau im Fall κ̄=0 abhängig. Die linearen Syzygien sind dann exakt die von (ℓ̄₁,ℓ̄₂). Sind diese zwei Formen unabhängig, ist der Syzygienraum eindimensional, sonst zweidimensional. Somit dim S_η=1 für einen gemeinsamen Linearfaktor außerhalb span(ℓ₁,ℓ₂), und dim S_η=2 für einen solchen in dieser Ebene von Linearformen. Sonst null. Es gibt höchstens drei verschiedene schlechte Geraden, da κ eine nichtnullige Kubik ist. Bei primitiver κ gibt es keine. Diese Aussage betrifft nicht die Existenz eines Verfahrens, sondern den exakten Trägertest der gegebenen Präsentation.

**hergeleitet (Prosa)** — Lokale Konsequenz: Schreibe D_P=pr_P D. Aus A_n z_ω∈D folgt z_{ω,P}∈D_P, wenn P nicht auf der Rohgeraden L_ω liegt (A_n wirkt skalar n(P)). Für f_P∈X_P^* mit f_P(D_P)=0 hat die Auswertung der Nullfortsetzung nur Y-Träger bei P und Ω-Träger auf Geraden durch P. Wähle eine beliebige Gerade η durch P und evaluiere diese Funktionale an den inzidenten Ω-Stellen mit a_ω außerhalb η. Der Kern dieser linearen Abbildung injiziert in S_η, weil die Y-z ganz V aufspannen. Also

    dim X_P−dim D_P ≤ #{ω:P∈L_ω, η(a_ω)≠0}+dim S_η.  (Q13)

Wenn S_η=0 für alle η, braucht jeder Block mit dim X_P>dim D_P mindestens zwei verschiedene inzidente Rohgeraden. Ist D=0, braucht jeder Block mindestens dim X_P+1 inzidente Ω-Stellen (eine der tatsächlichen Rohgeraden als η wählen); Mehrfachstellen auf einer Geraden werden nicht als verschiedene Geraden verbucht. Bei A₁₀,L=17,u=8,dim D=1 folgt insbesondere: Jeder Block der Dimension ≥2 liegt auf mindestens zwei verschiedenen Rohgeraden, ohne irgendeine Annahme über T-Singularität. Das ist eine allgemeine Trägersperre, noch keine vollständige Inzidenzklassifikation.

## 4. Konkrete Anwendungen auf A₁₀ und A₁₁

### 4.1 A₁₁, u=8: maximaler Mischrang eines unbenutzten Kanals

**hergeleitet (Prosa)** — Sei m=11 und Q0 hergestellt. u=8 bedeutet ε=0. Bei rationalem Rang eins der Ergänzungsmatrix ℓ (in AF §1.2 beschrieben) lassen sich alle gemischten Relationen in einem einzigen der beiden Ergänzungskanäle schreiben. G sei der andere, unbenutzte eindimensionale rechte Eingabekanal. AF §7.2 liefert K_G=A⊗G, dim K_G=3, weil die ganze Relationsmatrix in den beibehaltenen zehn Koordinaten liegt. AF (37) bzw. (39):

    R_F(<3,2,10>) ≤ 3·10+(21−3)+δ_G=48+δ_G.

Die bekannte Untergrenze 49 (Yang, in AF §7.2 benutzt) erzwingt δ_G≥1. Q11 mit h=3, ε=0 und dim G=1 liefert δ_G=3s_G, s_G∈{0,1}. Also

    δ_G=3;  ker((π_G T,π_G N)|K_G)=0.                 (A11-Q)

Damit entfallen die Mischränge 1 und 2, nicht nur der alte entkoppelte Fall δ_G=0. Das gilt bereits ohne einen neuen Abschluss von m=10 und auch ohne A₉. Für L=17, ℓ-Rang eins ist Q0 nach §3 im generischen Rahmen verfügbar. Für L=18 ist die Aussage konditional auf die dortige volle Präsentations-/Q0-Brücke. Der Mischrang 3 bleibt möglich; kein Gesamtausschluss von A₁₁,u=8. Der Mechanismus ist charakteristikfrei.

### 4.2 A₁₀, L=17, u=8: kein Paar-Rangverlust bei H-Projektion

**hergeleitet (Prosa)** — Sei m=10,L=17 (reine Frobeniusrelation plus eine gemischte Relation). G ist der eine Ergänzungskanal. Dann K_G=(ker ℓ)⊗G, dim=2, weil die pure Ergänzung nur der gemischten Linearform unterliegt (AF §7.1). u=8 ergibt ε=2. Ist R_F(<3,2,9>)=45 abgesichert, so erzwingt AF (38) δ_G≥1. Hier wird der A₉-Endsatz ausdrücklich als zukünftiger konditionaler Eingang benutzt.

Angenommen d_G≥1. Bei dim G=1 liefert §2.4 s_G=0. Q11 gibt δ_G≤2−2d_G≤0. Widerspruch. Somit

    U′∩G²=0,  rk pr_H^{pair}(U′)=8.                   (A10-Q)

Der volle Paar-Rang acht darf im reinen H-Anteil nicht auf sieben (oder weniger) fallen. Dies schließt eine klar bestimmte Untergruppe ohne Spektralprofilprüfung aus, bedingt auf A₉. Zudem s_G=1 ⇒ δ_G=2 (maximal), da h=2. Für den u=9-Zweig gilt ε=5: Falls pr_H^{pair} Rang 7 hat, ist d_G=2, C_G=0 und Q11 erzwingt δ_G≤1, also δ_G=1 bei A₉-Abschluss. Der u=8-Fall mit s_G=0,d_G=0 bleibt ebenfalls offen. Keine vollständige Ausschlusskette für A₁₀.

### 4.3 Kleiner Defektträger bei A₁₀,L=17

**hergeleitet (Prosa)** — Unter A₉-Endsatz kann im Zweig dim D=1 der Nichtnullgenerator k nicht auf höchstens zwei Blöcken getragen sein. Ein Block allein ist ausgeschlossen, da π₀ dort injektiv ist. Für zwei verschiedene Punkte P,Q müssten π₀k_P=−π₀k_Q≠0 in W_P∩W_Q liegen. Diese Schnittmenge liegt im reinen Ergänzungskanal G: Auf dem H-Teil ist W_P⊂P⊗F³, W_Q⊂Q⊗F³, deren Schnitt null ist. Weil k∈D, gilt dieselbe Schnittbedingung auch für π₀T k_P und π₀N k_P und ihre Gegenstücke bei Q. Somit sind die beiden nichtnulligen reinen Ergänzungslinien Fk_P,Fk_Q je unter T,N invariant. Sie spannen K_G (Dimension 2). Daher δ_G=0, im Widerspruch zu AF (38) bei A₉-Abschluss. Dies ist eine neue Trägeruntergrenze |supp k|≥3 unter diesem Eingang; keine Behauptung über größere oder kollineare Träger.

### 4.4 Was vom singulären T direkt weiterträgt

**hergeleitet (Prosa)** — In Char. 2 liegt Tz_Ω im gemischten (diagonalfreien) symmetrischen H-Raum der Dimension 9 plus Ergänzungsraum der Dimension 3j. Die reinen Relationen schneiden den gemischten H-Raum nicht zusätzlich, wenn L=17 die Frobeniusrelation ist. Die unabhängigen gemischten Relationslifts geben auf diesem Raum unabhängige Gleichungen, da ihre Ergänzungskoeffizienten konstant unabhängig sind (AF §1.2). Daher rk span(Tz_Ω)≤9+2j für L=17, bzw. ≤8+2j für L=18. Die erste Schranke ist bei A₉ 9<10, bei A₁₀ 11=11, bei A₁₁ 13>12: Der frühere zwingende Rangverlust folgt hier für größere m nicht automatisch. Im A₁₀,L=18-Zweig (Char. 2) ist die zweite Schranke 10<11. Ist die Projektion von U′ auf q injektiv, liefert Q5 die Unabhängigkeit der elf z_Ω und damit T singulär. Es reicht auch Injektivität nach der formalen gemeinsamen Scherung q′=q+t p: z′=(I+tT+t²N)z, dieser blocktreue Operator ist über F(t) invertierbar; die gemischten Tz_Ω bleiben in Char. 2 unverändert. Keine Behauptung eines neuen bewegten Algorithmus nötig.

Unter Q0 kann man die generische Projektion exakt beschreiben: Aus Q8 und der Dualidentifikation C_U^*=⊕_β{(βχ,χ):χ∈H_β} folgt W_vert=∩_β H_β^⊥. Für generisches t ist der Kern von (q,p)↦q+t p auf U′ genau {(−t w,w):w∈W_vert}, denn (1−tβ)χ(w)=0 für alle β. Also ist die generische Projektion genau dann injektiv, wenn W_vert=0. Damit erhält man im A₁₀,L=18-Zweig (Char. 2) die Alternative T singulär oder W_vert≠0, und für Letzteres die Budgetschranke Q10. Bei höherdimensionalen Blöcken bedeutet Singularität nur, dass keine gemeinsame vollständige invariante Fahne von T_P,N_P existiert: eine solche Fahne würde den diagonalisierbaren Begleitoperator in skalare Begleitquotienten zerlegen, deren T-Koeffizienten in Char. 2 sämtlich nichtnull sein müssen (GS G3). Die A₉-Lokalisierung in Ausnahmegeraden lässt sich ohne neue Geometrie nicht übernehmen.

## 5. Reichweite bis Steigung 5 und Abbruch

**hergeleitet (Prosa)** — Q1/Q3/Q6/Q7/Q11 sind als lineare Algebra nicht an n=3 oder Char. 2 gebunden. Angenommen, für ein allgemeines hypothetisches kurzes <n,2,m>-Verfahren der Länge r=nm+k läge derselbe saturierte Rahmen vor: A=F^n, dim V=k, |Ω|=nm−k, |Y|=2k, Θ-Quotientenbasis und B-Lifts. Dann gilt

    n u≥2(nm−k),     u≤k−m−dim D.

Somit (n+2)k≥3nm+n dim D und

    r≥ n(n+5)/(n+2)·m + n/(n+2)·dim D.               (Q14)

Für n=3 ist das r≥(24m+3 dim D)/5. Ein skalierender struktureller Zwang dim D≥m/3 (oder eine andere gleichwertige zusätzliche Rangzahlung) würde innerhalb eines solchen Rahmens 5m erzwingen. Das ist eine präzise Zielgröße, keine neue Schranke über den Yang-artigen Grundkoeffizienten 24/5 hinaus; insbesondere keine Verbesserung der vorhandenen Schranke 63/13. Die Rahmenexistenz für beliebiges m oder n ist nicht hergestellt. Die allgemeine Hopcroft–Kerr-Vermutung für n2m ist zudem nicht universell richtig; n-spezifische Ziele sind zu unterscheiden.

**offen** — Nächster konkreter Angriff: A₁₁,L=17,u=8 zuerst, da S_sl=0; prüfe Q4 (12×12), die lokale direkte Zerlegung aus Q9 und den exakten Mischrang A11-Q gemeinsam mit den gemischten Relationsdaten, insbesondere im ℓ-Rang-eins-Zweig. Der nächste konkrete A₁₀-Test ist nach A₉-Abschluss A10-Q (kein Verlust im H-Paar-Rang) plus Q12/Q13. Der noch fehlende skalierende Satz muss entweder einen wachsenden Defekt erzwingen oder die Kosten der nichtlokalen Schlupf-/Mischräume als Funktion von m kontrollieren; ein bloßer positiver Rangverlust ist nicht ausreichend. Keine Behauptung, dass Q14 mit diesen neuen Tests schon verschärft ist. Die formalen Eingänge, der generische Kartenwechsel, der neue Intertwiner Q7, die Rangquantisierung Q11 und die Anwendungen A10-Q/A11-Q sind unabhängig gegenzulesen. Kein Statuswechsel, kein Lean-Nachweis. Ende dieses Durchgangs.
