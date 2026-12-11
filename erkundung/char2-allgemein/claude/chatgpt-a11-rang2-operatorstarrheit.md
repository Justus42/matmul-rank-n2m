Außerhalb der Stufen, ungeprüft, kein Status.

# Globale Operatorstarrheit IV — A₁₁, Rang zwei der Ergänzungsmatrix

**hergeleitet (Prosa)** — Zwei bedingte Ausschlüsse und ein neuer exakter Test. (I) Der gesamte Rang-zwei-Typ mit gemeinsamer skalarer Linearform in allen vier Ergänzungseinträgen entfällt, auch ohne uΩ=8. (II) Bei irreduzibler Determinantenquadrik lässt sich die gemischte Präsentation modulo Eichung vollständig durch zwei binäre Septiken beschreiben. Ihr gemeinsamer Nulltyp ist ausgeschlossen; Sekanten und Tangenten sind durch eine feste reziproke Korrespondenz exakt bestimmt. In der teilerfremden generischen Lage sind höchstens 22 Sekanten und 4 Tangenten möglich. Ein tatsächlich gerechneter lokaler Datensatz mit 19 Sekanten und vollem Θ-Rang zeigt, warum diese Gradschranken allein nicht schließen. (III) Für uΩ=8 muss der q-Projektionsrang 7 oder 8 sein; im Rang-7-Fall ist der gemischte Tz-Rang exakt 9, ein von der Rahmenbasiswahl unabhängiger Test. Ein vollständiger Ausschluss des irreduziblen Zweigs oder von A₁₁ ist nicht erreicht.

## 0. Quellen und Reichweite

**übernommen (Quelle)** — `Justus42/matmul-rank-n2m`, `main`, Commit [`2e7f59e06668887665b30ab167cecfcb837cf619`](https://github.com/Justus42/matmul-rank-n2m/commit/2e7f59e06668887665b30ab167cecfcb837cf619). Lesebasis: `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (AF §§1.1–1.3,2.1–2.3,6.1,6.3), `claude/chatgpt-globale-operatorstarrheit.md` (GO Q1–Q5, Q6–Q10), `claude/pruefung-chatgpt-globale-operatorstarrheit.md` (Q2 nachgerechnet, Q6–Q13 dort nicht), und der im vorigen Chat erstellte Bericht `chatgpt-a11-operatorstarrheit.md` (A11-5–7, hier aus der Gesprächsdatei gelesen; am genannten Commit nicht unter dem erwarteten Pfad vorhanden, Abruf 404). Keine neue unabhängige Gegenlesung dieser Eingänge. Keine Repo-Änderung, kein Lean, keine Fremdmodelle/Subagenten. Kein vollständiger Neuheitsabgleich. Ein selbst gewählter Folgeangriff; Bézout auf der projektiven Ebene und auf P¹×P¹ wird als klassischer mathematischer Satz benutzt.

Rahmen: Char F=2, L=17, A₁₁, dim V=21, dim E=33, |Ω|=12, |Y|=42, W=(A⊗H₀)⊕G, A=H₀=F³, G=F². Zwei gemischte Relationen F_j(X)·h=ℓ_j(X)·g (j=1,2), reine R₀=X^[2]. Schreibe M(X) mit Zeilen ℓ_j(X) (also Transponierte der AF-Spaltenmatrix). Rationale Rang-zwei-Annahme det M≠0. Auf Ω: h=λ n^[2], q=(a⊗h,x), p=(b⊗h,y), n=a×b, a,b unabhängig; h≠0 heißt aktiv. Binär gilt

    M(sa+tb)(sx+ty) = (F_j(sa+tb)·h)_{j=1,2}.       (R2.0)

Die zwölf [b⊗q] bilden eine Basis von E/V; ihr Θ-Wert in den neun Koszul-, der reinen Diagonal- und den zwei gemischten Koordinaten hat vollen Rang zwölf. Die aktiven Normalen haben Kubik-Auswertungsrang zehn. Geometrischer Y-Zeilenraum und blocktreue T,N wie AF. Für die geometrischen Schlüsse reicht Körpererweiterung zum algebraischen Abschluss; die Ausgangsränge und die formalen Identitäten bleiben erhalten. Nur §4 benutzt uΩ=8. Q0/Quotientenoperator wird in §4 nur für die dort ausdrücklich bezeichnete Zusatzfolge benötigt.

## 1. Vollständiger Ausschluss eines reduzierbaren Rang-zwei-Untertyps

### R2.1 — Gemeinsamer skalarer Linearfaktor: unmöglich

**hergeleitet (Prosa)** — Angenommen M(X)=ℓ(X)M₀ mit M₀ konstant invertierbar, ℓ≠0. Durch konstanten Basiswechsel in G wird M(X)=X₀I₂ (homogene Koordinatenwahl). Jede aktive Ω-Gerade n·X=0 schneidet X₀=0 bei P=(0,n₂,n₁), falls n nicht proportional (1,0,0) ist. Aus (R2.0) folgt für beide j die Quartikbedingung

    D_j(n)=Σ_i n_i² F_{j,i}(0,n₂,n₁)=0.              (1)

Auch für n=(1,0,0) gilt (1), unabhängig von weiteren Bedingungen auf der ganzen Komponente X₀=0. Schreibe F_{j,i}(0,X₁,X₂)=A_{ji}X₁²+B_{ji}X₁X₂+C_{ji}X₂². Dann hat D_j die Form

    D_j=Q_j²+n₁n₂ R_j²,
    R_j=Σ_i sqrt(B_{ji}) n_i,
    ∇D_j=R_j²∇(n₁n₂).                               (2)

Die beiden Gradienten sind also an jedem Punkt abhängig, nicht nur an den Ω-Normalen. Quadratwurzeln werden nur über dem algebraischen Abschluss benutzt.

**Unabhängigkeit von D₁,D₂.** Wäre D für eine nichttriviale konstante Linearkombination F der F_j identisch null, ergibt Koeffizientenvergleich (wie AF (31)): alle B_i=0, A₀=C₀=C₁=A₂=0, A₁=C₂. Folglich F modulo X₀ ist cR₀. Nach Subtraktion cR₀ und einer Eichung des zugehörigen Ergänzungskanals bleibt eine gemischte Relation X₀ g'_1=0. Die Eichung ist ein invertierbarer konstanter Wechsel der rechten Eingabekoordinaten: addiere zum Ergänzungsvektor eine lineare Abbildung der H-Produktkoordinaten, die auf a⊗h den Ausdruck B(a)·h hat. In (R2.0) folgt auf jeder Ω-Gerade mit X₀|L≠0 durch Nullteilerfreiheit x'_1=y'_1=0. Liegt L auf X₀=0, ist a₀=b₀=0 in diesen **homogenen** Koordinaten (keine neue affine Normalisierung verlangt). Der Θ-Wert des Syzygienlifts dieser Relation ist in beiden Fällen b₀x'_1=0. Dieser Lift ist neben den reinen und der anderen gemischten Relation unabhängig: sein formaler Ergänzungskoeffizient ist X₀ mal eine nichtnullige konstante Richtung. Damit wäre eine ganze Θ-Spalte null, Widerspruch. Insbesondere D₁,D₂ nichtnull und nicht proportional. Dieser Nachweis braucht nicht K35a.

Setze Gcd=gcd(D₁,D₂), Grad d≤3, über dem algebraischen Abschluss. Außerhalb Gcd=0 liegen die gemeinsamen Nullstellen auf den zwei teilerfremden Restkurven D_j/Gcd von Grad 4−d. Dort sind ihre Gradienten nach (2) weiterhin abhängig. An jedem isolierten gemeinsamen projektiven Punkt beträgt daher die Schnittmultiplizität mindestens 2: in einer affinen Karte sind die linearen Teile abhängig und der lokale Quotient hat nichttrivialen Tangentialraum, somit Länge ≥2. Bézout liefert höchstens floor((4−d)²/2) verschiedene gemeinsame Punkte außerhalb Gcd. Auf Gcd=0 beträgt der Kubik-Auswertungsrang höchstens 10−dim P_{3−d}, da sämtliche kubischen Vielfachen von Gcd verschwinden. Bei d=0 gibt es keine Punkte auf Gcd=0. Damit ist der Gesamtrang der aktiven Normalen höchstens:

| d | Rang auf Gcd | Punkte außerhalb (max.) | Gesamtrang (max.) |
|---:|---:|---:|---:|
| 0 | 0 | 8 | 8 |
| 1 | 4 | 4 | 8 |
| 2 | 7 | 2 | 9 |
| 3 | 9 | 0 | 9 |

Das widerspricht Kubikrang zehn. Der Fall d=4 wäre Proportionalität und wurde bereits ausgeschlossen. Dies schließt sämtliche M=ℓ M₀ aus, einschließlich möglicher inaktiver oder mehrfacher Ω-Stellen (nur die aktiven Normalen werden gezählt). Kein uΩ-Eingang. **Nicht** geschlossen: allgemeine Matrix mit det M=ℓ², die nicht diese skalare Form hat (z.B. Jordantyp), sowie Produkte zweier verschiedener Linearformen.

## 2. Irreduzible Determinantenquadrik: exakte Normalform und Eichquotient

### R2.2 — Glatte Konik und binäre Septiken

**hergeleitet (Prosa)** — Ist det M über dem algebraischen Abschluss irreduzibel, spannen die Koeffizientenmatrizen von M einen dreidimensionalen Unterraum der 2×2-Matrizen auf: bei Bilddimension ≤2 wäre die Determinante eine binäre Quadrik und zerfiele. Die Hyperbene ist der Kern eines nichtnulligen Spurpaarungsfunktionals. Dessen Koeffizientenmatrix muss Rang 2 haben, sonst kann man durch Links-/Rechtsbasiswechsel die Hyperbene zu einer Matrixeintragsgleichung M_{ij}=0 machen; auf dieser faktorisiert die Determinante. Alle Rang-2-Funktionale sind unter Links-/Rechtsbasiswechsel äquivalent, insbesondere zu M_{12}+M_{21}=0. Folglich kann man nach zusätzlichem linearem Variablenwechsel die Normalform wählen

    M(X) = [[X₀, X₁], [X₁, X₂]],
    D(X) = X₀X₂+X₁²,
    P(s,t) = (s², st, t²),   (s:t)∈P¹.               (3)

Die irreduzible Konik D=0 ist glatt. Ihr Kernvektor in G und zugleich ihr Linkskern ist (t,s). In (3) sind die H-Koordinaten durch den Frobenius-dualen Basiswechsel angepasst, sodass R₀=X^[2] bleibt. Die Koordinaten sind homogen; keine neue SC/FE-Behauptung.

Setze die H-wertige binäre Quintik

    κ(s,t)=t F₁(P(s,t))+s F₂(P(s,t)),
    A₇(s,t)=t² κ₁+s² κ₂,
    B₇(s,t)=t² κ₀+s² κ₁.                            (4)

(Beachte: κ ist hier eine binäre Quintik, nicht die ternäre Kubik des Rang-eins-Zweigs.) Für verschiedene Parameter (s:t),(u:v) ist eine Normale ihrer Sekante

    n=(tv, sv+tu, su).                              (5)

Dies folgt durch Kürzen des Kreuzprodukts P(s,t)×P(u,v) um sv+tu≠0. Die Einsetzung in κ·n^[2] liefert

    C(s,t;u,v)= A₇(s,t)u²+B₇(s,t)v².                (6)

Sie hat Bidegrad (7,2). Die Bedeutung ist die Kompatibilität der Ergänzungsrelationen am ersten Konikschnittpunkt der Sekante.

### R2.3 — Der Eichquotient hat exakt 16 Parameter; sein Nullpunkt entfällt

**hergeleitet (Prosa)** — Folgende Änderungen der F_j sind zulässig, ohne die binäre Aufgabe wesentlich zu ändern: Addition c_j R₀ (konstante c_j) und Addition der j-ten Komponente von M(X)B(X), wobei B ein zweikomponentiger Vektor H-wertiger Linearformen ist. Letzteres entspricht einer konstanten Änderung der beiden Ergänzungskanäle um lineare Funktionen der neun H-Produktkoordinaten. Erstere ändert die Wahl der Relationsbasis. Beide lassen (4) unverändert: M(P) hat Linkskern (t,s); der Beitrag von c_j R₀ liegt in F[s,t]_1 P^[2], dessen Bild in A₇,B₇ null ist.

Umgekehrt seien A₇=B₇=0. Dann folgt κ=λ(s,t) P(s,t)^[2] mit λ binär-linear: im Bruchkörper sind die Gleichungen t²κ₁+s²κ₂=0, t²κ₀+s²κ₁=0 äquivalent zu Proportionalität zu (s⁴,s²t²,t⁴), und diese drei Monome sind gemeinsam teilerfremd. Ziehe konstante c_j R₀ ab, um κ=0 auf der Konik zu erhalten. Dann t F₁(P)+s F₂(P)=0 ⇒ F₁(P)=s C₃, F₂(P)=t C₃ mit einer H-wertigen binären Kubik C₃. Schreibe C₃=s B₁(P)+t B₂(P), denn die Einschränkungen ternärer Linearformen auf P sind alle binären Quadriken und s,t erzeugen die Kubiken aus ihnen. Somit kann man durch Eichung M B beide F_j auf der Konik identisch zum Verschwinden bringen. Die verbleibenden ternären Quadriken sind notwendigerweise F_j=D c_j' mit konstantem H-Vektor c_j'.

Diese letzten Terme sind selbst Eichungen: D c'=M adj(M)c', wobei adj(M)c' H-wertige Linearformen sind. Folglich ist der Kern des linearen Abbildes (F₁,F₂)↦(A₇,B₇) exakt die beschriebene Eich-/Relationsfreiheit. Die Abbildung ist surjektiv: t F₁(P)+s F₂(P) kann jede H-wertige Quintik sein (Einschränkungen ternärer Quadriken erzeugen alle binären Quartiken); die Abbildung der 18-dimensionalen Quintikmenge auf die beiden Septiken hat gerade den zweidimensionalen Kern F[s,t]_1 P^[2], also Rang 16. Damit parametrisieren die 16 Koeffizienten zweier binärer Septiken die gemischte Präsentation exakt modulo Eichung, nicht lediglich eine notwendige Teilinformation.

**Ausschluss des Nulltyps:** A₇=B₇=0 würde nach Eichung F₁=F₂=0 erlauben. Auf jeder Ω-Geraden ist det M|L nicht identisch null (irreduzible Quadrik), daher liefert (R2.0) x=y=0. Dann verschwinden beide gemischten Θ-Spalten, entgegen dem vollen Rang zwölf. Alternativ: alle q,p liegen in einem festen Graphraum über dem neun-dimensionalen H-Eingaberaum; der symmetrische spurfreie H-Zeilenraum (Dimension 17) wird in V abgebildet, und der Graphquotient hat höchstens Dimension 27−17=10. Folglich

    (A₇,B₇) ≠ (0,0).                                (7)

Kein uΩ=8 benutzt.

## 3. Exakter Sekanten-/Tangententest und seine Grenze

### R2.4 — Die reziproke Korrespondenz

**hergeleitet (Prosa)** — Jede Ω-Stelle ist im irreduziblen Fall aktiv: bei h=0 ergäbe (R2.0) wegen det M|L≠0 x=y=0. Für vorgegebenes h=λn^[2] und Rohgerade L ist die binäre Ergänzungslösung eindeutig. Jede aktive Sekante ist genau dann für (R2.0) zulässig, wenn

    C(s,t;u,v)=C(u,v;s,t)=0.                        (8)

Notwendigkeit ist (6) an beiden Konikschnittpunkten. Für die Umkehrung: Über der Geraden ist adj(M)F_h ein binärer kubischer Vektor; an jedem der zwei verschiedenen einfachen Nullpunkte von det M|L verschwindet er genau dann, wenn der Linkskern F_h annihiliert. Also ist er komponentenweise durch det M|L teilbar. Der Quotient ist binär-linear und die eindeutige Lösung. Das ist eine exakte Ersetzung der binären Teilbarkeit für Sekanten, keine zusätzliche Bedingung für Y-Realisierbarkeit.

Eine Tangente an P(s,t) hat Normale (t²,0,s²); det M|L besitzt dort eine doppelte Nullstelle. Sei

    J₉(s,t)=C(s,t;s,t)=s² A₇(s,t)+t² B₇(s,t).       (9)

Dann ist die Tangente genau dann binär-zulässig, wenn J₉ am Parameter eine mindestens doppelte Nullstelle hat (bei identischem J₉ gilt dies überall). Begründung: In einer lokalen Karte der Konik mit s=1 ist P(t)=(1,t,t²). Ihre Tangente hat lokale Richtung (0,1,0); der Weg P(t+e) stimmt mit dem linearen Tangentenweg bis zur ersten Ordnung überein. Auf der Konik ist adj(M(P))=(t,s)^T(t,s). Das Nullwerden des adj(M)F_h und seiner ersten Ableitung auf dem Tangentenweg ist daher äquivalent zum Nullwerden von κ·n^[2] und dessen erster Ableitung entlang P(t) bei festem n. Im diagonalen Ausdruck J₉ ändert sich n=(t²,0,s²) nur in zweiter Ordnung (Char 2). Deshalb stimmen die Null- und ersten Ableitungsbedingungen überein. Das Argument gilt ebenso in der Karte t=1. Teilbarkeit durch das doppelte Nullpolynom ist genau diese Bedingung. Es wird über die tatsächliche Tangente, nicht über einen unzulässigen Rahmen aus zwei gleichen Punkten gerechnet.

### R2.5 — Endlicher Geometriekatalog oder ein Geradenbüschel

**hergeleitet (Prosa)** — Sind A₇,B₇ teilerfremd, ist C irreduzibel: über dem Bruchkörper der ersten P¹ ist u²/v²=B₇/A₇, welches wegen Grad sieben einer gekürzten rationalen Abbildung kein Quadrat ist. Die primitive binäre Gleichung bleibt über dem Polynomring irreduzibel. C und C^T haben verschiedene Bidegrade (7,2),(2,7) und keine gemeinsame Komponente. Auf P¹×P¹ ist ihre Schnittzahl 7·7+2·2=53. Der Schnitt mit der Diagonalen enthält mit Multiplizität mindestens 9 Punkte: J₉ hat Grad 9 und ist nicht identisch null; an einer Diagonalnullstelle surjiziert der lokale Schnittquotient auf den Diagonalquotienten, dessen Länge gerade deren Nullstellenordnung ist. Folglich verbleiben höchstens 44 verschiedene geordnete Paare abseits der Diagonale, also höchstens 22 Sekanten. Nach (9) höchstens 4 Tangenten. Dies ist ein endlicher Katalog von höchstens 26 möglichen Geraden für eine **fixierte** Septikenpräsentation. Er ist nicht klein genug, um zwölf Geraden allein zu verbieten.

Allgemeiner setze H_g=gcd(A₇,B₇), d=7−deg H_g; residuale teilerfremde Septikenquotienten A_d,B_d. Sei b die Zahl verschiedener Nullpunkte von H_g, b≤7−d. Für d≥1 und ohne gemeinsame Komponente der residualen Kurve C_d und ihrer Transponierten gilt derselbe Schnittbeweis mit d²+4, Diagonalgrad d+2. Es gibt höchstens (d²−d+2)/2 Sekanten zwischen Nichtbasispunkten, höchstens bd Sekanten mit genau einem Basispunkt (jedes vorgegebene Basisziel hat höchstens d Urbilder), höchstens binom(b,2) zwischen zwei Basispunkten. Hinzu kommen maximal b Basistangenten und floor((d+2)/2) Nichtbasistangenten. Diese groben Zahlen werden nicht als Ausschluss benutzt.

Die positive-dimensionale Restalternative ist präzise. Weil A_d,B_d koprim sind, ist C_d entweder irreduzibel vom Bidegrad (d,2), oder das Quadrat eines irreduziblen Graphen vom Bidegrad (d/2,1) (wenn A_d,B_d Quadrate sind). Eine gemeinsame Komponente mit der Transponierten erfordert in beiden Fällen d=2. Im irreduziblen Fall würde die Gleichheit bis auf Skalar mit der Transponierten erzwingen, dass auch in den ersten Variablen nur Quadrate auftreten; über dem Abschluss wäre C_d selbst ein Quadrat, Widerspruch. Im Quadratfall ist der Graph ein projektiver Möbiusoperator f; die Symmetrie des Graphen besagt f²=id. Schreibe f(s:t)=(αs+βt:γs+δt), dann α+δ=0 (auch bei Identität, da Char 2; bei nichtskalarem f aus Cayley-Hamilton und M² skalar). Nach (5) gehen sämtliche zugeordneten Sekanten durch (β,α,γ). Nichtbasistangenten sind nur an Fixpunkten möglich und gehen ebenso durch diesen Punkt; für f=id ist das der Koniknukleus (0,1,0). Damit liegen im gemeinsamen-Komponenten-Fall alle Geraden mit mindestens einem Nichtbasispunkt in einem festen Büschel; zusätzliche Geraden sind Sekanten zwischen den höchstens fünf Basispunkten und deren Tangenten. Der Fall d=0 ist separat: Nichtbasispunkte haben alle dasselbe einzige mögliche Partnerziel; Geraden mit mindestens einem Nichtbasispunkt bilden höchstens ein Büschel (plus mögliche Tangente an diesem Ziel), sonst nur Basispunktgeraden. Wegen Kubikrang zehn auf zwölf verschiedenen aktiven Normalen können höchstens sechs Ω-Geraden in einem Büschel liegen. Diese Restalternative ist eine Reduktion, kein vollständiger Ausschluss.

### R2.6 — Expliziter lokaler Gegenbefund: Grad und Θ allein genügen nicht

**hergeleitet (Prosa)** — Wähle in (3) F₁=(X₂²,0,0), F₂=(0,0,X₀²). Dann κ=(t⁵,0,s⁵), A₇=s⁷, B₇=t⁷. Für endliche nichtnullige Parameter t,v mit s=u=1 gilt (8) genau als

    t⁷ v²=1,   v⁷ t²=1.

Daraus t⁴⁵=1, v=t¹⁹; umgekehrt gelten beide Gleichungen für jedes 45-te Einheitswurzelelement t (19·2≡−7, 19·7+2≡0 mod 45). Die Involution t↦t¹⁹ hat 9 Fixpunkte, also 18 verschiedene ungeordnete Sekanten zwischen nichtnulligen endlichen Punkten. Dazu kommt die Sekante zwischen 0 und ∞. J₉=s⁹+t⁹ hat einfache Nullstellen, also keine zulässige Tangente.

**gerechnet (Programm)** — Unabhängig in GF(4096) mit exakter Bitpolynomarithmetik nachgerechnet (45 teilt 4095). Der Code kontrolliert die Erzeugerordnung 4095 im Quotientenring; dies impliziert, dass alle 4095 Nichtnullelemente Einheiten sind, also tatsächlich ein Körper vorliegt. Für alle 19 Geraden wird das volle binäre lineare Gleichungssystem gelöst, alle sechs Gleichungen geprüft, die zehn H-Kubik-/Θ-Spalten sowie die beiden gemischten Θ-Spalten berechnet. Ergebnis: Kubikrang 10, Θ-Rang 12. Eine greedy Auswahl von zwölf unabhängigen Θ-Zeilen hat Paarrang 12 (nicht 8) im gewählten Endpunktrahmen. Die Rechnung ist damit **kein** hypothetischer kurzer Algorithmus, keine Realisierung des gesättigten Ω-Raums und erst recht keine Y-Realisierung. Sie zeigt exakt, dass der feste Gradfilter und sogar der volle Θ-Rang für sich allein zwölf Geraden nicht ausschließen. Die nächste zusätzliche Bedingung muss den Paar-/Operatorrang einbeziehen. Der Tz-Rang der Auswahl ist 12; seine Bedeutung folgt in §4.

## 4. Ein basisunabhängiger Rangtest für den gesättigten irreduziblen Zweig

### R2.7 — Nur zwei q-Projektionsränge; der kleinere erzwingt einen gemischten Graphen

**übernommen (Quelle)** — GO Q5: Für s=|Ω|, u=dim U′, d_q=dim span q_Ω, Z=span z_Ω gilt s−3(u−d_q)≤dim Z≤3d_q−s. Im gesättigten A₁₁-Zweig u=8, s=12 stimmen beide Grenzen überein.

**hergeleitet (Prosa)** — Die H-Projektionen von Tz_L sind λ_L(a_L⊗b_L+b_L⊗a_L)⊗n_L^[2]. Ihre neun Koordinaten sind bis auf Reihenfolge λ_L n_{L,i}n_{L,j}²; die neun Monome sind Teil der zehn unabhängigen reinen Θ-Spalten. Sie spannen daher den ganzen neundimensionalen gemischten H-Raum A_mix. Damit dim Z≥rk span(Tz_L)≥9. Zusammen mit Q5 folgt

    d_q∈{7,8},    dim Z=3d_q−12.                   (10)

Insbesondere hat bei d_q=7 die gesamte Tz-Matrix exakt Rang 9, und ihr H-Projektionsrang ist ebenfalls 9. Also muss es eine lineare Abbildung Ξ:A_mix→A⊗G geben, sodass für **alle zwölf** Ω-Stellen gemeinsam

    b_L⊗x_L+a_L⊗y_L
      = Ξ((a_L⊗b_L+b_L⊗a_L)⊗h_L).               (11)

Dies ist ein 6×9-Graphentest. Für die irreduzible Konik kann x_L,y_L aus (8)/(9) eindeutig bestimmt werden. Die Gleichung ist unabhängig von der Wahl eines Rahmens in ker n_L: Bei einem lokalen Basiswechsel (a,b)↦(a',b') wird (x,y) durch denselben Basiswechsel transformiert (Eindeutigkeit der linearen Ergänzungslösung); h skaliert ggf. mit einem Nichtnullskalar. Beide Seiten von (11) werden mit demselben Determinanten- und h-Skalar multipliziert, weil die in Char 2 symmetrischen gemischten Kombinationen alternierend in den beiden Rahmenvektoren sind. Somit ist dieser Rangtest direkt am Geometriekatalog ausführbar, vor jeder Wahl von zwölf individuellen Rahmen oder Y-Blöcken. Ein Tz-Rang >9 zwingt im gesättigten Zweig d_q=8 und die Unabhängigkeit aller zwölf z_L. Der Tz-Rang 12 in §3 schließt daher für jene ausgewählte Normalenlage jeden gesättigten Rahmen mit d_q=7 aus, nicht aber d_q=8.

**hergeleitet (Prosa), zusätzlich unter Q0/Q7** — Die vertikale Paarkernrichtung W_vert={w:(0,w)∈U′} hat Dimension 8−d_q≤1; wegen Q6 gilt auch (w,0)∈U′. Sie kann keine reine Ergänzungsrichtung g∈G enthalten: Für jedes g≠0 existiert ein P≠0 mit M(P)g=0, da zwei lineare Gleichungen in drei Unbekannten, also P⊗g∈V. Dann läge (0,P⊗g)≠0 im globalen Schlupfraum S_sl=0. Folglich W_vert∩G=0. Das neue Q5-Resultat (10)/(11) selbst benötigt diesen zusätzlichen Quotientenoperator nicht. Für d_q=8 ist nicht behauptet, dass T singulär ist: Tz kann Rang zwölf haben. Genau dies unterscheidet den größeren Rang-zwei-Fall von der zwingenden Singularität in A₉.

## 5. Bilanz und Abbruch

**hergeleitet (Prosa)** — Neu sind (i) der Ausschluss M=ℓM₀ für alle u, (ii) die exakte 16-Koeffizienten-Normalform modulo Eichung bei glatter Konik, der Ausschluss ihres Nullpunkts, (iii) der exakte reziproke Sekanten-/Tangententest mit endlichem Katalog bzw. Büschelalternative, (iv) der Rahmen-invariante Graphentest (11) im gesättigten Unterzweig. R2.6 ist ein exakter lokaler Gegenbefund gegen den *bloßen* Grad-/Θ-Ausschluss, kein Gegenbeispiel zur Hopcroft–Kerr-Frage. Der Rang-zwei-Fall bleibt offen für den allgemeinen glatten Koniktyp und die übrigen reduziblen Determinantentypen (zwei verschiedene Geraden; nichtskalarer Doppelgeradentyp). Kein Angriff auf L=18, kein vollständiger Ausschluss von uΩ=8, keine neue asymptotische Schranke.

**offen — gezielte Gegenlesung:** R2.1 insbesondere Proportionalitätsausschluss durch Θ und Bézout mit Gcd; R2.3 Eichung und 16-dimensionale Surjektivität; R2.4 doppelte Nullstelle in beiden projektiven Karten; R2.5 Koprim-/Quadrat-/Graphklassifikation und Diagonallängen; R2.7 Rahmeninvarianz und die exakten Q5-Eingänge. Rechnerkontrolle eigenständig, kein unabhängiger zweiter Lauf. Nächster sinnvoller Schritt: im glatten Fall den endlichen Katalog und den neuen gemischten Graphentest mit dem vollständigen Paarraumtest Q4 (12×12 bei u=8) verbinden. Der reine Rangtest d_q=8 bleibt die Hauptlücke; keine Existenz oder Nicht-Existenz eines acht-dimensionalen gemeinsamen Paarraums für alle zulässigen Septiken behauptet. Ende dieses Angriffs.

## Anhang A — Ausgeführter Code (Python 3)

```python
# GF(2^12), x^12+x^6+x^4+x+1 (check primitive below)
MOD=0x1053
M=4095
def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  b>>=1;a<<=1
  if a&4096:a^=MOD
 return c
def powr(a,n):
 r=1
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n>>=1
 return r
def inv(a):assert a;return powr(a,4094)
def rank(A):
 A=[r[:] for r in A]; k=0
 for j in range(len(A[0])):
  p=next((i for i in range(k,len(A)) if A[i][j]),None)
  if p is None:continue
  A[k],A[p]=A[p],A[k]; c=inv(A[k][j]); A[k]=[mul(c,t) for t in A[k]]
  for i in range(k+1,len(A)):
   c=A[i][j]
   if c:A[i]=[x^mul(c,y) for x,y in zip(A[i],A[k])]
  k+=1
  if k==len(A):break
 return k
# verify field x^4096=x and no subfield obstruction for indeterminate
assert powr(2,4095)==1 and all(powr(2,4095//p)!=1 for p in (3,5,7,13))
print('field generator order:',4095)
roots=[t for t in range(1,4096) if powr(t,45)==1];assert len(roots)==45
edges=[(t,powr(t,19)) for t in roots if t<powr(t,19)]
print('roots, fixed, secants incl 0-infinity:',len(roots),sum(t==powr(t,19) for t in roots),len(edges)+1)
# a=(1,t,t²), b=(1,v,v²), n=(tv,t+v,1), h=n²; h scaling irrelevant.
# l1=(X0,X1), l2=(X1,X2). F1·h=X2² h0, F2·h=X0² h2.
# g(v)=(x1,x2) along line: find x,y from binarity linear system.
def solve(A,b):
 A=[r+[v] for r,v in zip(A,b)]; k=0
 for j in range(4):
  p=next((i for i in range(k,len(A)) if A[i][j]),None)
  if p is None:continue
  A[k],A[p]=A[p],A[k]; c=inv(A[k][j]); A[k]=[mul(c,t) for t in A[k]]
  for i in range(len(A)):
   if i!=k and A[i][j]:
    c=A[i][j]; A[i]=[x^mul(c,y) for x,y in zip(A[i],A[k])]
  k+=1
 assert k==4 and all(not any(r[:4]) and not r[4] for r in A[4:]);return [r[4] for r in A[:4]]
rows=[]; cub=[];pairs=[];mixed=[]
for t,v in edges+[(0,None)]:
 a=[1,t,mul(t,t)];b=[0,0,1] if v is None else [1,v,mul(v,v)]
 n=[0,1,0] if v is None else [mul(t,v),t^v,1];h=[mul(w,w) for w in n]
 A=[];rhs=[]
 for j in range(2):
  la=a[j:j+2];lb=b[j:j+2];fidx=2 if j==0 else 0;hidx=0 if j==0 else 2
  A.extend([la+[0,0],lb+la,[0,0]+lb]);rhs.extend([mul(mul(a[fidx],a[fidx]),h[hidx]),0,mul(mul(b[fidx],b[fidx]),h[hidx])])
 x1,x2,y1,y2=solve(A,rhs);x=[x1,x2];y=[y1,y2]
 q=[mul(i,j) for i in a for j in h]+x;p=[mul(i,j) for i in b for j in h]+y
 # Θ on b⊗q; Koszul first 9 using actual cross; pure diag contraction; mixed relation lift (F1 X2² h0, F2 X0² h2)
 c=[mul(a[1],b[2])^mul(a[2],b[1]),mul(a[2],b[0])^mul(a[0],b[2]),mul(a[0],b[1])^mul(a[1],b[0])]
 z=[mul(i,j) for i in c for j in h]
 z+=[mul(mul(b[0],a[0]),h[0])^mul(mul(b[1],a[1]),h[1])^mul(mul(b[2],a[2]),h[2])]
 z+=[mul(b[0],x1)^mul(b[1],x2)^mul(mul(b[2],a[2]),h[0]),mul(b[1],x1)^mul(b[2],x2)^mul(mul(b[0],a[0]),h[2])]
 rows.append(z);cub.append(z[:10]);pairs.append(q+p)
 mixed.append(z[:9]+[mul(bi,xj)^mul(ai,yj) for ai,bi in zip(a,b) for xj,yj in zip(x,y)])
print('cube rank:',rank(cub),'Theta rank:',rank(rows),'endpoint-pair rank:',rank(pairs))
sel=[]
for i in range(len(rows)):
 if rank([rows[j] for j in sel+[i]])>len(sel):sel.append(i)
print('independent Theta rows:',sel,'pair rank on selection:',rank([pairs[j] for j in sel]))
print('mixed Tz rank all/selection:',rank(mixed),rank([mixed[j] for j in sel]))
```

## Anhang B — Unveränderte Rohausgabe

```text
field generator order: 4095
roots, fixed, secants incl 0-infinity: 45 9 19
cube rank: 10 Theta rank: 12 endpoint-pair rank: 19
independent Theta rows: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12] pair rank on selection: 12
mixed Tz rank all/selection: 13 12
```
