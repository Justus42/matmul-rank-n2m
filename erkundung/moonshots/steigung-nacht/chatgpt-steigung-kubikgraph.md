Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff XIII: Kubikgraph, notwendige Index-3-Kanäle und unabhängige q-Gegenproben

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesereferenz wie XII: [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Nur lesend, keine Statussetzung, kein Lean, Gegenlese offen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Exakte Hilbertfunktion des kubischen Graphen.** Seine bewegten Kerne haben nur die Indizes 1,2,3. Der Index-3-Anteil ist exakt die Kodimension der Summe der drei binären Farbnullräume im Pfadtupelraum. | H/N | Unabhängige Produkte, jede Breite, auch außerhalb der straffen Lage |
| Im kritischen Normalprofil aus XII hat der Kubikgraph in den Indizes1,2,3 die Anzahlen \(t_Y,D-u,u\). Das tatsächliche Ausgabepencil benötigt mindestens q Kanäle von Index≥2 und mindestens q−(D−u) von Index≥3, falls g,d,q generisch und d_Ω=d, σ₃=ξ=0. | H/Ü | Kritisches Profil; generische Farbwerte nicht durch spezielle F₄-Werte ersetzen |
| **Zweikonjugierter q-Preis:** Die Ω-Projektionen zweier konjugierter Ausgabekerne haben Schnittdimension höchstens \(D-u+2(d-d_Ω)\). Die Normalkerndimension τ_N erfüllt daher τ_N≥2q−(D−u)−2(d−d_Ω). Ferner τ_N+2k≤u_B aus dem zweiten Rahmen. | H/Ü/N | Die erste Ungleichung gilt auch im festen F₄-Rahmen; die zweite per gültigem zweiten Rahmen aus IV |
| Vier generische Farben, kubische Interpolation: **τ_N≥ε+θ−4h_gen**, h_gen=g_gen+d_gen. Im kritischen Profil ergibt das τ_N≥2u. | H | Weitere direkte q-/Normalen-Kopplung; noch keine allgemeine Steigungsverbesserung |
| **Echte unabhängige Darstellungen mit q>0 konstruiert**, sogar mit neuen Ω-gestützten polynomialen Kanälen erst ab Grad 1,2,3,4. Ein Beispiel hat q>0 im F₄-Rahmen, aber generisch q=0 (exakt über zusätzlichen F₈-Rahmen geprüft). | N/H | A⊗B-Produkte unabhängig, Brent exakt. Nichtminimal; keine Widerlegung der Vermutung q=0 bei *Minimalverfahren* |
| Kurzer Angriff auf kleinere binäre Oberrate durch Rangsummen-Moves: zweifacher 79er, 192.350 Move-Bewertungen und 19.191 geprüfte +1-Vorstufen mit exaktem zweiten −2-Test; kein 157er. | N | Gerichteter Pilot, ausdrücklich keine erschöpfende Suche |
| Keine neue unbedingte Steigungszahl. | Grenze | Nachtwert bleibt 4317539/882847, Körpertrennung und genaue Werte offen |

**Urteil zuerst.** Die Y-Normalform aus XII wird durch einen vollständig berechenbaren Kubikgraphen ergänzt. Seine drei Minimalindizes haben exakte geometrische Bedeutungen, und die bisher schwierige q-Komponente ist nun mit einem konkreten *Index-3-Phänomen* verknüpft. Besonders wichtig: Produktunabhängigkeit allein erzwingt q=0 definitiv nicht. Ich habe mehrere vollständige Brent-Darstellungen konstruiert, auch mit neuen Ω-Kanälen erst in Grad4. Jeder Ausschluss solcher Kanäle muss also eine wirksame Minimalitäts-/Dichtebedingung benutzen. Die frühere Frage „könnte die Unabhängigkeit der Produkte q=0 liefern?“ ist damit entschieden, aber nicht die mathematische Vermutung für minimale Verfahren.

## 1. Notation [Ü]

Wie XII: r=5m−k, V_path=Spann der Pfadtupel, v=r−3m=dim V_path bei Produktunabhängigkeit. D_c seine Farbprojektionen, V^(c) der Farbnullraum, θ=Σ dim D_c−v, ξ=Σ dim D_c−dim V₀. T=Z(E) der Zielkoeffizientenraum, dim3m, ker Π=T. ε=D+u, |Ω|=m+k+ε, |Y|=2v−ε; t_Y=dim T_Y=v−D, dim V_Y=v−u, h_Y=d−d_Ω. v ist hier die Dimension des Pfadtupelraums, nicht eine äußere Richtung. Der zweite Rahmen benutzt den rechten Ω-Relationsraum U_B (simultane Nullsummen der rechten Zeilen), u_B dessen Dimension; nicht mit U des Ausgabedekoders verwechseln.

## 2. Der Kubikgraph besitzt nur drei Indextypen [H]

Für einen Koeffizientenvektor w seien (A(w),B(w),C(w),D(w)) die vier inneren Blöcke Σ w p⊗x, Σ w p⊗y, Σ w q⊗x, Σ w q⊗y. Ziel bedeutet A=D=0, B=C. Setze d=Π(w)=(d₁,d₂,d₃)=(A,D,A+D+B+C).

Definiere den **Kubikgraphkern G** durch die Gleichung aus XII

    s³ A(w)+s²t B(w)+st² C(w)+t³ D(w)=0.

Über dem Funktionenkörper hat G Rang v, der echte Ausgabepencilraum W(s,t) liegt in G mit Rang w_gen=v−h_gen. Hier wird h_gen immer generisch gemessen. Die Abbildung Π:G→V_path ist bijektiv für eine generische innere Farbe. Der benötigte Mixed-Block ist (XII)

    B=((s+t)/t)d₁+(t/s)d₂+(t/(s+t))d₃.

### 2.1 Homogene Polynome, direkte Dimensionsrechnung

Für einen homogenen polynomialen w vom Grad j im Kubikgraphen ist das Pfadtupel d(s,t) ein Polynom vom Grad j mit Koeffizienten in V_path. Umgekehrt liegt ein solches d genau dann im Bild eines polynomialen w, wenn

    t | d₁,  s | d₂,  s+t | d₃.

Denn die drei Pole haben verschiedene Nullstellen, also kann kein anderes Summenglied die jeweilige Polstelle kompensieren. Nach den Teilbarkeiten ist B homogen vom Grad j; eine feste lineare Sektion d↦w_d mit B=0 und Zielkorrektur Z(B) liefert den eindeutigen w. Dies ist eine elementare polynomial-lineare Bijektion; man braucht zur Dimensionsrechnung keine Vektorbündeltheorie.

Grad0: alle drei d_c=0, nur der Nullvektor. Grad1: Schreibt man d=s x+t y, so müssen x∈V^(1), y∈V^(2), x+y∈V^(3) gelten. Bezeichne z_V=dim(V^(1)+V^(2)+V^(3)). Die Dimension ist Σ dim V^(c)−z_V=2v−θ−z_V. Für j≥2 sind die drei binären Spezialauswertungen des homogenen Polynoms unabhängig vorgebbar. Entsprechend sind die drei Constraints d_c an den jeweiligen binären Punkten unabhängig, mit gesamt Σ dim D_c=v+θ. Die Dimension ist dann (j+1)v−(v+θ)=jv−θ. Insgesamt

    dim G_0=0, dim G_1=2v−θ−z_V, dim G_j=jv−θ (j≥2). (GH)

In der gewöhnlichen Terminologie minimaler polynomialer Kernelbasen (oder äquivalent als zweite Differenzen dieser Dimensionsfolge) sind die Anzahlen

    b₁=2v−θ−z_V,  b₂=2z_V+θ−2v,  b₃=v−z_V.

Alle höheren Anzahlen sind null. Man kann die Nichtnegativität auch aus der direkten Konstruktion der Gradfolgen ersehen; im Prüfer zusätzlich die drei Koeffizienten kontrolliert. V^(c) enthält den Pfadspann der Y_c. Sie zusammen erzeugen V_Y von Rang v−u. Der Zusatzrang beträgt höchstens σ₃. Also

    v−u ≤ z_V ≤ v−u+σ₃.

### 2.2 Konsequenz für das tatsächliche Ausgabepencil

Die homogenen Kerne von W sind Teilräume derjenigen von G. Insbesondere liegen die bewegten W-Kanalvektoren der Grade ≤1 in einem generischen Raum von Dimension höchstens b₁; die der Grade ≤2 in einem Raum von Dimension höchstens b₁+b₂=z_V (aus der polynomialen Minimalbasis). Daher sind im W mindestens

    max(0,θ−u−h_gen) Kanäle mit Mindestgrad ≥2,
    max(0,u−σ₃−h_gen) Kanäle mit Mindestgrad ≥3.

Für die zweite Zeile benutze w_gen=v−h_gen und z_V≤v−u+σ₃, für die erste b₁≤v−θ+u. Gemeint ist nicht eine Obergrenze für den Grad eines W-Kanals: die Untermodulbedingungen können höhere Grade erzwingen, obwohl G nur bis3 reicht.

Im kritischen generischen Profil aus XII (σ₃=ξ=0, d=d_Ω) ist z_V=v−u, θ=D+u, D=g+d+q, also

    b₁=t_Y=v−D, b₂=D−u, b₃=u.

Das echte W benötigt damit mindestens q Kanäle mit Mindestgrad≥2 und q−(D−u) mit Mindestgrad≥3. Am bisherigen numerischen Rand, **wenn die Maße dort generisch dieselben wären**, entspräche dies etwa 0,07k bzw. 0,0414k hochgradigen Kanälen. Die bisherige F₄-Ecke beweist diese generische Gleichheit nicht. Die Sätze sind für ihre exakten Hypothesen formuliert und setzen h_gen nie stillschweigend mit h_F4 gleich.

### 2.3 Der globale Ω-Anteil im Kubikgraphen

Bleibe bei der exakten Y-Normalform aus XII, und bezeichne D_Y den Spann aller einzelnen Y-Pfade in E (nicht den Tupelraum). Dann enthält D_Y den Y-Zielmatrixraum Z⁻¹(T_Y) mit Kodimension genau 2(D−u), denn dieser ist punktweise von Dimension t_Y und die lokalen zusätzlichen rechten Zeilen liefern 2e_P pro Punkt.

Für jede polynomiale G-Lösung vom Grad≤2 liegen die Pfadtupelkoeffizienten in V_Y: an den drei binären Punkten liegen die Werte in V^(c)⊂V_Y (σ₃=0), und Grad≤2 wird durch diese Auswertungen bestimmt. Wähle eine Y-gestützte polynomiale Sektion y(s,t) der Tupel; die Differenz w−y ist ein Zielkoeffizient, dessen Zielmatrix B(w)−B(y) in D_Y liegt (Graphform, und Mischmatrizen einer Y-Stelle liegen in ihren Pfaden). Damit liegen sämtliche **Ω-Koeffizienten** dieser polynomialen Lösungen im festen Raum der Ω-Projektionen von Z(D_Y), dessen Dimension gerade 2(D−u) ist. Dieselbe Aussage gilt für einzelne Werte eines G-Vektors mit Pfadtupel in V_Y.

Allgemein ist die Projektion des Pfadtupels modulo V_Y für jede polynomiale G-Lösung durch st(s+t) teilbar, aus den drei binären Auswertungen. Folglich ist der Grad-3-Start der globalen Ω-Quotientenrichtungen ganz konkret. Insbesondere, wenn q>2(D−u), so benötigt W auch **generisch** mindestens q−2(D−u) wirklich außerhalb V_Y liegende Pfadtupelrichtungen. Wäre die gesamte W-Projektion auf V_path/V_Y null, ergäbe sich **q≤2(D−u)**, was die alte numerische Ecke strikter ausschließt. Diese Nullbehauptung ist nicht hergeleitet (V), sie ist ein sehr kleiner, jetzt konkret formulabler Rest ohne Y-Register.

## 3. Neue q-/Normalen-Kopplung [H/Ü]

Sei K_N={z∈F₂^Ω: Σ z_t n_t⊗B_t=0}, τ_N=dim K_N, wobei B_t als Paar beider rechten Zeilen genommen wird und n_t=p_t×q_t. Der Raum ist binär definiert. Für jede nichtbinäre innere Farbe α ist die Ω-Projektion Z_α von W(α) in K_N enthalten. Denn α_i w∈T impliziert für jeden Pfad c

    Σ_t w_t α_t⊗P_{tc}⊗R_t(P_{tc})=0.

Antisymmetrisieren der ersten zwei Indizes ergibt auf Y null, auf Ω (für c=1 bzw.2) ein nichtnulliges konstantes Vielfaches von Σ z_t n_t⊗x_t bzw. Σ z_t n_t⊗y_t. Das ist der bereits bekannte Normalenraum, hier unmittelbar vom Ausgabepencil her.

### 3.1 Zwei konjugierte Farben ohne generische Annahme

W_α∩W_β=0 für unabhängige innere Farben α,β. Denn w im Schnitt würde p_i w,q_i w∈T für alle i erfüllen. Die Diagonale der drei Pfadgleichungen liefert A(w)=D(w)=0, und die Diagonale der gemischten Gleichheit für p_i w zusammen mit der Pfadgleichung von q_i w liefert B(w)=0; symmetrisch C(w)=0. Produktunabhängigkeit erzwingt w=0.

Nehme φ=(1,ω), ψ=(1,ω²). Beide Räume haben Ω-Projektionsrang q, da binäre Konjugation. Ihre Y-only-Unterränge sind beide L=t_Y−h_Y, XII. Der Schnitt Z_φ∩Z_ψ injiziert in F^Y/(W_φ,Y+W_ψ,Y): wφ,wψ mit gleicher Ω-Projektion differieren nur auf Y, und wenn diese Differenz in der genannten Summe liegt, kann man sie zu einem gemeinsamen Vertreter korrigieren, der null sein muss. Somit

    dim(Z_φ∩Z_ψ)≤|Y|−2L=D−u+2h_Y.

Beide Projektionen liegen im selben K_N. Daher

    **τ_N≥2q−D+u−2h_Y.**                             (Q2)

Im Gegensatz zu manchen Bündelabschätzungen ist dies eine gültige **feste F₄-Zeile**. Außerdem trivial τ_N≥q.

### 3.2 Vier generische Farben, ohne Minimalindex-Zitat

Für k' verschiedene generische innere affine Parameter z_i hat jede Auswertung W(z_i) Rang w_gen. Der Gesamtspan hat Rang

    k' w_gen − dim{polynomiale W-Kerne vom Grad≤k'−2}. (Int)

Beweis: Für eine lineare Summenrelation Σ_i w_i=0, w_i∈W(z_i), bilde p(z)=Σ_i w_i∏_{j≠i}(z−z_j). Wegen der Relation ist sein Grad höchstens k'−2. Das lineare Ausgabepencil auf p ergibt ein Polynom vom Grad≤k'−1, das an allen k' Punkten null ist, also identisch null. Umgekehrt liefert jeder solche Kernel p die Relation seiner entsprechend skalierten Lagrange-Werte (führender Koeffizient null). Alle Schritte sind linear und invers. Über einem unendlichen Erweiterungskörper lassen sich beliebig viele generische Parameter wählen; Rang von K_N ändert sich dadurch nicht.

Da W⊂G, kann man in (Int) die Dimensionalformel (GH) als obere Schranke für den abziehbaren Term benutzen. Nach Projektion auf Ω verliert man höchstens |Y| Dimensionen. Mit k'=3,4 erhält man

    τ_N ≥ ε+θ−u−3h_gen,
    **τ_N ≥ ε+θ−4h_gen.**                            (Q4)

Dabei ist auch die erste Zeile nützlich, falls h_gen>u. Im exakten generischen Profil mit θ=ε, D=g+d+q liefert Q4 genau τ_N≥2u. Die Schranke benutzt die hohe Indexstruktur, nicht eine unzulässige Summation von Einzelrängen.

### 3.3 Anschluss an den zweiten Rahmen

Übernommen aus [Zweitrahmen IV, §2](N2M_STEIGUNG_ZWEITRAHMEN_DOT.md): für jede zulässige Moore-Richtung v gibt es einen Raum F_v⊂U_B vom Rang≥2k, auf dem u↦Γ_B(d_v u) injektiv ist, mit d_v=(v×v²)·n überall auf Ω nichtnullig. Für z∈K_N liegen n_i z∈U_B, also auch d_v z und d_v² z (weil n_i binär). Wäre d_v z∈F_v, so würde Γ_B(d_v·d_v z)=0 dessen Injektion widersprechen, außer z=0. Daher liegen d_v K_N und F_v in U_B **direkt**. Es folgt

    **τ_N + 2k ≤ u_B.**                              (QN)

Dies ist eine direkte Verbindung des linken Ausgabepencils und des rechten zweiten Rahmens. Die zusätzlichen Zeilen Q2, Q4, QN reichen mit den derzeitigen übrigen sicheren LP-Zeilen noch nicht aus, den alten Wert strikt zu heben (in Q4 darf h_gen nicht durch einen kleineren F₄-Wert ersetzt werden). Bedarf ist jetzt eine schärfere Preisformel für die normalgewichteten Rechtsrelationen τ_N.

## 4. Echte q-Gegenproben, nicht nur Profilzahlen [H/N]

Die Frage, ob unabhängige A⊗B-Produkte schon q=0 erzwingen, ist für die weitere Arbeit entscheidend. In der früheren Fable-Suche traten q>0 besonders durch wiederholte rechte Faktoren auf, dabei waren die angehängten wegkürzenden Produkte abhängig. Dieser Ausweg ist jetzt ausgeschlossen: Es gibt unabhängige vollständige Darstellungen mit q>0.

### 4.1 Bauprinzip

Fixiere endliche Listen von binären Rang-zwei-Rahmen t=(p_t,q_t,r_t) (Wiederholungen erlaubt) und einen polynomialen Stellenkoeffizientenvektor w(s,t). Bei einem festen nichtbinären F₄-Punkt kann man stattdessen w∈F₄^Ω vorgeben. Die nötigen Multiplikationen α_i w für die W-Bedingung ergeben endlich viele binäre Koeffizientenspalten (Patt): bei Grad j jeweils die Koeffizienten von (s p_i+t q_i) w(s,t); bei festem F₄-Punkt die beiden F₂-Komponenten. Gib pro Term zwei freie formale rechte Endpunktvariablen x_t,y_t. Quotientiere diesen rechten Vektorraum nach der Gesamtheit aller Pfadgleichungen für die Patt. Dies ist eine lineare Rechnung, keine Suche in einem Brent-Raum.

In der so erhaltenen rechten Familie prüfe die Unabhängigkeit aller A_t⊗B_t. Falls sie gilt, ergänze aus den gewöhnlichen rank-eins-linken Basisprodukten eine unabhängige Produktbasis, die den kompletten echten Zielraum enthält. Die Ausgabefaktoren werden durch lineare Rekonstruktion jeder einzelnen Zielscheibe in dieser Basis berechnet; Nullausgaben werden gestrichen. Solange jede ursprüngliche Stelle in einem der Patt benutzt wird, bleibt sie erhalten: eine solche lineare Kombination ist jetzt eine nichtnullige Zielscheibe und ihre eindeutigen Koeffizienten müssen in der Basis bleiben. Damit bleibt die gewünschte W-Bedingung auf dem ursprünglichen Ω-Träger exakt und alle Brent-Koeffizienten werden anschließend nachgerechnet. Das ist eine reproduzierbare Konstruktion vollständiger **unabhängiger** Verfahren, nicht nur einer abstrakten Relaxation.

### 4.2 Konkrete Darstellungen

Die Dateien `q_*_seed13.json` enthalten die jeweiligen formal quotientierten Endpunktdaten und Patt. `q_models.py` rekonstruiert alle Ausgabefaktoren eigenständig und prüft unabhängig vom Rang der polynomialen Kerne alle Brent-Koeffizienten und die Produktunabhängigkeit. Die Grade0 bis6 werden durch ganzzahlige (bitweise binäre) Faltung des linearen Pencils exakt berechnet. Die angegebene Dimension ist der Überschuss des Gesamtkerns über die Y-only-Kerne im jeweiligen Grad:

| Breite m | Länge r | Ω-Terme | F₄-W-Projektion q≥1 | Grade0,1,2,3,4,5,6: Überschuss über Y-Kern |
|---:|---:|---:|---|---|
| 28 | 194 | 38 | ja | 0,0,0,0,0,0,0 |
| 10 | 80 | 38 | ja | 0,1,2,3,4,5,6 |
| 24 | 177 | 57 | ja | 0,0,1,2,3,4,5 |
| 60 | 417 | 87 | ja | 0,0,0,1,2,3,4 |
| 102 | 696 | 120 | ja | 0,0,0,0,1,2,3 |

Die erste Darstellung hat eine **spezielle** nichtbinäre F₄-Richtung, aber generisch exakt q=0: `residue_probe.py` misst in F₈ Rank W=78 gleich dem unabhängig bestimmten Y-only-Rang78. Damit kann der generische W-Rang weder größer noch kleiner sein. In den übrigen vier gibt es generische Ω-Richtungen, deren erster Überschuss im angegebenen Grad 1,2,3 bzw.4 liegt. Somit kann man die Ausgabepencil-Kanäle nicht auf Grad≤2 oder ≤3 beschränken, auch bei unabhängigen Produkten und exakter Brent-Gleichung nicht. Keine Aussage über die Optimalität dieser sehr langen Darstellungen. Insbesondere widerlegen sie nicht die Vermutung q=0 **bei Minimalverfahren**; sie zeigen vielmehr, dass diese Vermutung einen echten Minimalitätseingang benötigt. Eine Universalquantifizierung über unabhängige Produkte allein wäre falsch.

Die unabhängige Breite28-Darstellung demonstriert zudem die Notwendigkeit des **generischen** W-Defekts in der Residuenzeile aus XII: h_F4=g+d=31, h_gen=32 (F₈-Rangmessung und Y-only-Rang), und ein binärer Residuenrang ist32. Es wäre unzulässig, den festen F₄-Defekt in den generischen Output-Rangpreis einzusetzen. Die Tabelle ist aus der tatsächlichen endlichen Rekonstruktion abgeleitet, nicht nur aus einem abstrakten Polynomialkern.

`graph.py` kontrolliert GH und den Rang der Summe der Farbnullräume direkt, u.a. beim 79er (G-Indexzahlen31,0,0), bei der Breite10-q-Darstellung (22,22,6) und bei der Breite60-Darstellung (165,62,10). `q_pair.py` kontrolliert Q2 und QN durch getrennte F₄-Nullraumbildung und binäre normalgewichtete Rechtsrankrechnung. Beim 79er ist q=τ_N=0, u_B=2 (QN Gleichheit). Bei den ersten vier unabhängigen Gegenproben ist e_Y=h_Y=0, die beiden q-Linien sind jeweils disjunkt; τ_N beträgt2,2,3,4. Die konkrete Y-Pointlocal-Eigenschaft ohne ξ=σ₃=0 reicht somit nicht, um die globalen q-Richtungen zu streichen.

## 5. Kurzer unabhängiger Konstruktionspilot [N/H]

Um nicht ausschließlich an Untergrenzen zu arbeiten, habe ich ein direktes Doppel des bekannten 79ers (Breite32, 158 Produkte) exakt als Matrizenausdruck gruppiert. Jeder nichtnullige binäre linke Faktor A hat eine Matrix M_A der rechten/ausgabeseitigen Produkte. Bei der hier verwendeten 79er-Datei gibt es 30 verschiedene A (Ränge2 zehnmal, 1 siebenmal, 4 sechsmal, 3 viermal, 5 zweimal und 6 einmal). Alle 435 paarweisen Schnitte sowohl der Spalten- wie der Zeilenräume sind 0. Das erklärt eine starke Ein-Schritt-Rigidität: Ein balancierter Rang-eins-Move auf drei linken Labels A,B,A+B addiert dieselbe Rank-eins-Matrix zu allen drei, ohne den Tensor zu ändern. Eine Rangsenkung in einem Label verlangt Mitgliedschaft in dessen beiden Räumen; bei disjunkten anderen Spalten-/Zeilenräumen erhöht derselbe Move deren Ränge jeweils um1. Es gibt an dieser direkten Summe keine unmittelbar reduzierenden solchen Moves.

Ich habe eine gezielte Suche über 24 Annealing-Restarts mit Rang-eins-Moves ausgeführt (exakte Ränge, 192.350 bewertete Moves). Bestwert blieb158. Daneben ein Zwei-Schritt-Pilot: 19.191 untersuchte verschiedene erste Moves mit Rangsteigerung genau eins; danach für jede veränderte Labelgruppe sämtlichen involvierenden Labelpartner die Schnitte der Spalten- und Zeilenräume bilden. Ein zweiter Move, der Rang mindestens2 spart, muss in zwei Labels Rang senken, also deren Spalten-/Zeilenraumschnitte treffen und im dritten Label nicht zugleich beide Räume verlassen. Für diese beiden notwendigen Mitgliedschaftsfälle kann man die beiden bilinearen Rangverlustformen direkt testen: beide dürfen als Formen auf den Schnittpaaren nichtnull sein; dann findet man einen gemeinsamen Spaltenvektor mit beiden resultierenden Zeilenfunktionalen nichtnull und einen Zeilenvektor, der beide auf1 evaluiert. Das ist exakt für den zweiten Schritt einer geprüften Vorstufe. Es wurde kein 157er gefunden. Die Vorstufenauswahl war heuristisch, nicht vollständig. `merge.py`, `anneal.py`, `lookahead.py` im ZIP enthalten die Tests mit festen Seeds; der vollständige Prüflauf umfasst sie separat als optionalen Suchlauf, die Referenzdateien des Kernprüfers enthalten keine Laufzeiten. Kein vorgeblicher Ausschluss höherer Hooks oder anderer 79er.

## 6. Was sich ergibt

1. Der harte Defektfall ist jetzt zweifach normalisiert: sämtliche Y-Blöcke aus XII und der kubische Ω-Quotientenrest mit Indexzahlen aus XIII. Statt eine weitere kleine Breite auszuschließen, ist das nächste Ziel **zu zeigen, dass die W-Projektion auf V/V_Y gar nicht existiert oder dort einen festen linearen Fehlerpreis bezahlt**. Dann wäre q≤2(D−u) bzw. eine verschärfte Zeile möglich. Die vorhandenen unabhängigen q-Gegenproben liegen weit außerhalb minimaler Gegenbreiten und schließen diesen neuen Ansatz nicht aus.
2. Die exakten Beziehungen Q2/Q4/QN können für den Beweisentwurf mit den Zweitrahmenpreisen und der neuen Y-Normalform weiter gekoppelt werden. Ein direktes Ziel ist eine stärkere obere Schranke für τ_N in Abhängigkeit von u,ρ_H und D−u statt der groben u_B−2k. Die generisch erzwungene Index-3-Ecke hat jetzt einen klaren bilinearen Ursprung.
3. Unabhängige q>0 ist nicht mehr die relevante Streitfrage; **Minimalität** und der kleine Y-/Klassenfehler sind entscheidend. Die echten hochgradigen Gegenproben verhindern, dass man eine gewöhnliche Pencil-Schranke als allgemeinen Minimalitätssatz missversteht. Es gibt noch keine exakte Steigung und keine neue unbedingte Zahl.

Prüfer: Standardbibliothek Python, POSIX run.sh, SHA256SUMS, Referenzausgabe ohne Laufzeiten. Die fünf vollständigen Brent-Darstellungen werden aus den kleinen binären Eingabeseeds rekonstruiert, nicht aus einer angenommenen externen Rangtabelle. Repo bleibt unverändert.
