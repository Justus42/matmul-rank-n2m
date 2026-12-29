Außerhalb der Stufen, ungeprüft, kein Status.

# Einheitlicher x.3-Satz III — gemeinsamer Normalen-Relationspreis und der geschlossene Rest 1

28.12.2026 · OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert)

**Lesestand (übernommen):** [77119dce48eefe897c88b824426e57f175702ef5](https://github.com/Justus42/matmul-rank-n2m/commit/77119dce48eefe897c88b824426e57f175702ef5), Merge #2190. In der Änderungsmenge gegen den Hauptlinienvorgänger wird die Auftragsdatei erstmals mit Patch `@@ -0,0 +1,40 @@` hinzugefügt (Git-Blob 5a39296bc805071a435337090c6d500dd3b78ae3). Gelesen: X3, X3-Z (= Teil II), `antigravity-gegenlesung-x-drei.md` ganz bezüglich der benutzten Eingänge. Keine Repoänderung, kein Lean, keine Breiten- oder Profilregister.

## Tafel — Ergebnis zuerst

| Satz | Voraussetzungen | Geltungsbereich / Ergebnis | Belegart und offene Teile |
|---|---|---|---|
| **N2R (Normalen-Relationspreis)** | ausgerichtet, h=4; eine Farbhülle U_f vom Rang 11 mit S⊗α_f; eine weitere U_b vom Rang ≤7; ΣU_c=S⊗N, Rela­tionsdimension d_U≤2 | O=Summe der frameweisen α-Dimensionen ≤ 2u_b+d_U, selbst bei nichtdirekten Farben | hergeleitet §2; kleine formale Gegenproben. Kein Profilbezug |
| **Vollständig großer billiger Kernanteil** | Rest 1, gemischt, m=15, zwei Punkte, β_b=10 und billigem Kernanteil ≥4 | alle verbleibenden β=(6,10,10) bzw. (7,10,10) fallen | hergeleitet §§2–3; X3-Rahmen sowie β-Ränder des noch nicht gegengelesenen Teils II übernommen |
| **Innerer Zyklus und äußerer Konstantenpreis** | σ=0,h=4, voll/billig kollinear; rechte Viererrelation der vollen Farbe | alle in X3-Z §9 verbliebenen kleinen Mischränder (m=14 und 15) fallen | hergeleitet §4, hängt an Teil II |
| **Rechtsdirekte Kollisionsklasse** | δ=1, rechte Punktgruppen direkt | genau zwei einfache Nichtnull-Punktorte, unabhängig von der Größe des Kernanteils | hergeleitet §3. Dies streicht die verbliebenen β_b=9-Ränder bzw. führt sie in den Kleinpreis zurück |
| **Reine Affinrelation** | drei aktive Y am selben Punkt im Tupel (0,0,1), π′=2 | Es muss eine reine Tensorrelation über verschiedene Punkte geben; diese kostet mindestens zwei Rechtsdimensionen | hergeleitet §5, Rahmen der gegen­ge­le­se­nen Paarzahl und (IH_m) |
| **Gleichpunktiger Rest** | dieselbe Lage, m=13,14,15 | alle Fälle ausgeschlossen; insbesondere auch die mehrfachen einfachen Punktorte und der verdrehte Fall | hergeleitet §§5–6; keine Übernahme eines ausgeschlossenen 13er-Registers |
| **X3-Rest 1 (Gesamtschluss)** | x.3, (IH_m), θ=1, (u,dΩ,q)=(0,0,1) in einer Paarbasis, 13≤m≤15 | **kein Verfahren dieses Typs** | hergeleitet aus X3-I, II und III. Teil I gegengelesen; II und III bedürfen der Gegenlesung. Rest 2/θ≥2 nicht Gegenstand |

**Der wesentliche neue Hebel:** Nicht das große Feld oder eine weitere Liste von Rechtsräumen entscheidet den Mischrest. Ein Relationsvektor zwischen den Farbhüllen hat eine kanonische Koeffizientenfunktion auf den sieben Fano-Punkten. Ein Verlust im punktweisen Normalenpreis setzt eine binäre **Periode** dieser Funktion voraus. Die wenigen gemeinsamen Relationsdimensionen können nicht mehrfach verbraucht werden, ohne den vollen Normalenspann zu verletzen. Das ersetzt die ursprünglich geplante Aufzählung der vierdimensionalen billigen Kernstücke. Im Gleichpunktfall greift zusätzlich eine reine Tensorrelation mit genau messbarem Rechtsverlust.

Die folgende Schließung ist relativ zu X3-I/II und den benannten Rahmenlemmata. Weder R₂(14) noch R₂(15), noch ein allgemeiner Rangwert bei Breite m selbst, werden eingesetzt.

## 1. Rahmen und Präzisierungen aus der Gegenlesung

**Übernommen.** A=F₂³, X=F₂^m, E=A⊗X, Produktraum R eines hypothetischen unabhängigen Verfahrens der Länge 5m−1. Pfad

    Π(p,q;x,y)=(p⊗x,q⊗y,(p+q)⊗(x+y)).
    dim V=2m−1, τ(E)=ker Π in R.

D_c=pr_c V, B_c=Spann der reinen Pfade in c; B^E=Σ_c B_c direkt (g=0); β_c=dim B_c, β=Σβ_c=2m−1−π′. W_{c,p}={x:p⊗x∈B_c}, W_c=Σ_p W_{c,p}, w_c=dim W_c, ganze Rechtenhülle Ŵ_c. Schreibe δ_c=dim(D_c/B_c), t_c=dim Ŵ_c−w_c, ℓ_c=β_c−w_c. Für Rest 1 ist Σδ_c=π′+1, θ=1, |Ω|=m+2, a_Y=2π′−1. Die gegengelesene Rahmenbilanz t_Y=π′−2≥0 und Paarzahl ergeben 2≤π′≤5. Die Paarbasis hat 2β Paarglieder, der Paarspann P_a erfüllt P_a∩τ(E)=τ(B^E) und Π(P_a)=B. Alle übrigen Produkte sind modulo P_a unabhängig.

**Übernommen (X3 §§2–4, mit den Präzisierungen KG).** Jede Farbe besitzt genau eine Paritätsabbildung τ_c auf D_c/B_c (für π′=2 alle δ=1, für π′=3 δ=(2,1,1)). V hat die Gleichung Στ_c=0. Ein **einfacher** Vektor von Parität null in einer Farbe ist rein; ein beliebiger nichtsimpler gerader Vektor muss nicht in B_c sein. Alle nichtreinen einfachen Vektoren haben Parität eins. Im generischen Keil steht

    p∧ℰ(x)=ε_c στ_c(p⊗x),
    ε_0+ε_1+ε_2=0, die drei ε_c paarweise verschieden.

Die ε sind nicht als drei binär unabhängige Vektoren zu behandeln (die Summe ist null). Vier H-Funktionale und u=0 geben generischen Rang zwölf. Wenn wenigstens zwei verschiedene aktive einfache Punktorte existieren, ist bei σ≠0 die Ebene L=⟨P,Q⟩ bestimmt und alle Aktiven liegen darin. Dann bzw. bei σ=0 gibt (X3 (5)) den binären Bildraum

    ℰ(X)=A⊗N,  3h=m−dim K, h=dim₂ N, K=ker₂ ℰ.

Bei σ≠0,h=4 entsteht der Widerspruch der verschiedenen F-proportionalen γ_c in einer binären F-Basisform; also σ≠0 nur h=5,m=15. Bei σ=0 ist h=4 oder 5 (letzteres nur 15). Im Ebenenargument werden alle drei Y-Nullfarben beachtet: etwa bei p=0 ist der unsichtbare x=y+(x+y), die beiden sichtbaren Rechten liegen auf demselben äußeren Punkt. Der Kreuzausgang Φ und die linke Kontraktion Ψ funktionieren deshalb auch dort (KG Teil c). Unter σ=0 brauchen wir keine zweite aktive Stelle zur Anwendung von (5).

**Basispräzisierung KG Teil a.** Das Nebentupel (0,0,1) wird hier in der gewählten Paarbasis vorausgesetzt. Ein Wechsel zu einer Paarbasis kann prinzipiell (0,1,0) erzeugen; das wäre Rest 2. Die Unmöglichkeit eines beliebigen Verfahrens mit irgendeiner Basis dieser Zahlen wird nur behauptet, soweit dieser Paarbasisanschluss gesichert ist (für π′≥3 bzw. drei verschiedene Y-Punkte wie in KG; der gleichpunktige Wechsel müsste gegebenenfalls in Rest 2 mitgeprüft werden). Kein Wechsel nach Rest 2 ist unten als Ausschluss benutzt. Die Tafel betrifft exakt die Paarbasis aus der Auftragsbeschreibung und X3-I/II. Die beiden τ-Bedeutungen (Ausgabeinjektion vs. Paritätsformen) sind wie dort getrennt.

**Übernommen bzw. kurz hergeleitet.** Aus (IH_m) gilt bei dim T≤3 stets f(T)=dim(V∩(A⊗T)^3)≤2dim T−1; allgemeiner ist die kleine Schnittform (f(T)≤2dim T−1) bis dim T≤m−3. Daher

    Σ_c dim(D_c∩(A⊗T)) ≤ f(T)+1 ≤ 2dim T.                  (Kt)

Insbesondere gibt es über einer Rechtsgeraden nicht gleichzeitig zwei verschiedene reine Pfade. Dies gilt auch über T nicht im generischen Kern. Für eine Farbe c setze a_c Zahl der aktiven Y Nullfarbe c, s_c^vis=3m−β−a_c. Die beiden sichtbaren Y bei π′=2 spannen D=V/B (verschiedene Nullfarben; falls zwei gleiche Nullfarbe D erzeugten, wäre die andere Klasse ein einfacher Einfarbdefekt, nicht aktiv). Bei zwei Punkten und π′=3 gilt ebenfalls r_vis=π′ (II §1). Also

    s_c^vis ≤ 3w_c+3t_c−dim(B^E∩(A⊗Ŵ_c))
            ≤ 2β_c+3t_c−3ℓ_c.                             (SKl)

Sind alle transversalen sichtbaren Kreuzpunkte in einer festen linken Ebene L, gilt aus Teil II schärfer

    s_c^vis ≤ 3w_c+2t_c−dim(B^E∩(A⊗W_c+L⊗Ŵ_c))
            ≤ 2β_c+2t_c−3ℓ_c.                              (L-SKl)

Dabei bezeichnet im ersten Term 3w_c+2t_c die Dimension des Schnittzieles. Gleichheit in der letzten Schranke zwingt den jeweiligen B^E-Schnitt gleich B_c, insbesondere B^E∩(A⊗W_c)=B_c. Liegt nur der betreffende nichtreine einfache Punktort in L und alle seine aktiven Partner ebenfalls in L, so ist dies die benötigte Hypothese; eine rechte Klasse außerhalb W_c ist automatisch nichtrein. Die Zahlen s_c^vis sind für π′=2 in jeder Farbe m+2; für π′=3 bei m=15 (18,17,17). (Die Tafel-Tippfehler von X3 sind hier nicht übernommen.)

**Übernommen/angeschlossen (Normalenpreis X3 §4, KG Teil d).** Bei σ=0 schreibe S für die symmetrischen Tensoren in A⊗A, dim S=6. Die sieben p²=p⊗p haben die einzige Relation Σp²=0. U_c=(id⊗ℰ)(D_c) ⊂S⊗N wird von einfachen Quadraten p²⊗a erzeugt. Setze

    M_{c,p}={a:p²⊗a∈U_c},  I_c=⋂_p M_{c,p},  j_c=dim I_c,
    u_c=dim U_c=Σ_p dim M_{c,p}−j_c.

Der Normalenspann ist ganz Λ²A⊗N (auf τ(E) surjektiv, Y kein Keil; alle Ω ausgerichtet). In Farbe c entsteht er aus den Räumen p^⊥⊗M_{c,p}. Folglich

    3h ≤ 2u_c−9j_c.                                       (NP)

Enthält U_c den ganzen S⊗⟨α⟩, α≠0, so muss nach Quotientierung nach α der Normalenspann noch 3(h−1) betragen; u_c≥6+ceil(3(h−1)/2). Zwei verschiedene volle Linien kosten bei h=4 mindestens 12+ceil(6/2)=15, bei h=5 mindestens 17. Eine volle Kollisionsfarbe (α≠0 in der rohen affinen Relation) hat diese volle S-Linie; Endpunkte in K sind eine billige Kollision.

Die gemeinsame Summe ΣU_c ist ganz S⊗N: der Normalenspann liefert den alternierenden Unterraum, und ein Annullator der Diagonale würde Tα proportional zur Normale n(p,q) für alle Ω verlangen. Der Operator n⊗α↦n∧Tα wäre dann auf dem ganzen Normalenspann null, also T=0. Wir benutzen in diesem Schritt **keine Direktheit**; sie ist erst die besondere Situation d_U=0 unten.

## 2. Neuer gemeinsamer Normalen-Relationspreis N2R

Der frühere Punktpreis (X3 (9)) erforderte direkte U_c. Wir zeigen eine kleine Erweiterung, die genau den großen billigen Kernrest erfasst.

**Satz N2R (hergeleitet).** Sei h=4, σ=0, U_f vom Rang 11 mit S⊗⟨α_f⟩ ⊂U_f, und eine andere Farbe b mit u_b≤7. Der dritte Kanal heiße a. Setze

    ℛ = ker(U_b⊕U_f⊕U_a → S⊗N),  d_U=dim ℛ≤2,
    Q=ker(pr_b|ℛ) ≅ U_f∩U_a, q_b=dim Q.

Für jede feste linke Matrix mit drei verschiedenen Punkten (p,q,p+q) schreibe Z_{p,q} für den Spann der generisch ausgewerteten α-Werte der dortigen Ω; normiere dabei p als Punkt in Farbe b und q als Punkt in f. Dann

    O=Σ_{p≠q, p,q≠0} dim Z_{p,q} ≤ 2u_b+d_U.               (N2R)

Die Summe hat 42 geordnete Rahmen. Es wird nicht angenommen, dass α auf einem Ω-Rechtsraum injektiv ist; der α-Nullanteil wird in §2.4 gesondert addiert.

### 2.1 Punktgruppen und das besondere Überschneiden

**Hergeleitet.** Aus (NP) folgt j_b=0. Für jedes p besitzt der Normalenpfeil

    ⊕_{q≠0,p} Z_{p,q} → p^⊥⊗M_{b,p},
    (α_q) ↦ Σ_q n(p,q)⊗α_q

einen Kern, der injektiv in ℛ abgebildet wird durch

    ( p²⊗Σα_q, Σ_q q²⊗α_q, Σ_q (p+q)²⊗α_q ).              (N1)

Die Summe dieses Tripels ist null wegen der alternierenden Tensoridentität. Ist das Tripel null, verschwindet insbesondere die zweite Komponente; die sechs q² ohne p sind unabhängig. Also α_q=0. Die Bilder nennen wir ℛ_p. Die pr_b-Bilder für verschiedene p liegen in der **direkten** Quadratsumme von U_b (j_b=0). Daher

    O ≤ 2u_b+(d_U−q_b)+Σ_p dim(ℛ_p∩Q).                  (N2)

Es reicht zu zeigen Σ_p dim(ℛ_p∩Q)≤q_b für q_b=0,1,2. Der Fall q_b=0 ist klar.

### 2.2 Kanonische Siebenpunkt-Koeffizienten und Perioden

**Hergeleitet.** Jedes T∈S⊗N hat genau eine Koeffizientenfunktion z:A→N mit

    z(0)=0, Σ_{q≠0} z(q)=0,   T=Σ_{q≠0} q²⊗z(q).          (N3)

Denn die einzige Relation der sieben Quadrate erlaubt genau eine gemeinsame Verschiebung aller sieben Koeffizienten; da sieben ungerade ist, wählt man die Verschiebung als ihre Summe. Die Zuordnung ist linear.

Ein von null verschiedenes Q-Element ist ein gemeinsames T in U_f und U_a. Wenn es in ℛ_p∩Q vorkommt, ist seine kanonische Funktion z gerade die α-Liste aus (N1), ergänzt um z(0)=z(p)=0. Die Gleichheit der beiden anderen Komponenten erzwingt

    z(q+p)=z(q) für alle q∈A,   z(q)∈M_{b,p}.              (Per)

Die beiden Koeffizientenlisten haben bei p immer null und repräsentieren denselben Tensor; ihre Differenz kann also nicht die gemeinsame Nichtnullverschiebung einer Fano-Relation sein. Das ist der eigentliche neue **Periodenpreis**. Ein nichtnull T hat höchstens eine zweidimensionale Periodenfläche (eine dreidimensionale machte z konstant null).

**Hergeleitet, Zweierperiode.** Ist die Periodenfläche zweidimensional, so hat z auf ihr Wert null und auf den vier anderen Punkten einen gemeinsamen α≠0. Dann zwingt U_f vom Rang elf, mit S⊗α_f,

    α=α_f.                                                 (N4)

Dazu quotientiere U_f nach der vollen α_f-Linie. Es verbleibt Rang fünf in S⊗(N/⟨α_f⟩), dessen Normalenspann Rang neun hat. Wenn α modulo α_f nichtnull wäre, müssten die sieben Koeffizienten einer Darstellung dort die Werte γ (auf den drei inneren Nichtnullpunkten) bzw. ᾱ+γ (außen auf vier Punkten) haben. Das folgt direkt aus der einzigen Fano-Relation. Bei γ=ᾱ sind drei gleiche Koeffizientenrichtungen nötig, bei γ=0 vier. Ihre gemeinsame Normalenkapazität ist höchstens drei; die übrigen höchstens (5−3)·2 bzw. (5−4)·2. Also höchstens sieben bzw. fünf statt neun. Bei γ weder null noch ᾱ sind sieben nichtnullige Koeffizientenstellen nötig. Die Punktgruppen dieses Quotienten stehen direkt, weil (NP) im dreidimensionalen Koeffizientenraum bei Rang fünf keinen gemeinsamen Schnitt erlaubt; schon sieben Stellen kosten mehr als fünf. Damit (N4).

Folglich kann ein T mit Periodenfläche nur an p vorkommen, für die α_f∈M_{b,p}. Dann liegt p²⊗α_f in U_b∩U_f. Für verschiedene solche p in der Periodenfläche sind die drei möglichen Quadrate unabhängig. Der Schnitt U_b∩(U_f+U_a) hat Dimension d_U−q_b (Bild von pr_b auf ℛ). Es können also für dieses T höchstens d_U−q_b Punkte p auftreten.

Für q_b=1 besitzt der einzige Nichtnullvektor von Q entweder nur eine Periodengerade und kann bei höchstens einem p belegen, oder eine Periodenfläche und kann bei höchstens d_U−1≤1 p belegen. Damit (N2) wie gewünscht. Für q_b=2 haben Periodenflächen keinen zulässigen p, so dass jedes verwendbare Nichtnull-T höchstens ein p belegen kann.

### 2.3 Der einzige mögliche Dreierverbrauch einer zweidimensionalen Q

**Hergeleitet.** Bei q_b=d_U=2 könnte die Summe der Dimensionen in (N2) nur dann >2 sein, wenn alle drei Nichtnullvektoren T_1,T_2,T_3=T_1+T_2 bei drei verschiedenen Punkten p_1,p_2,p_3 auftreten (besitzen zwei denselben p, trägt der dortige Zweiraum nur Dimension zwei). Ihre kanonischen Funktionen z_1,z_2,z_3=z_1+z_2 haben jeweils genau die Periodengerade ⟨p_i⟩. Alle ihre Werte gehören zu M_{b,p_i}. Schreiben wir Δ_p z(q)=z(q+p)+z(q).

* Kollinear, p_3=p_1+p_2: Die gemeinsame Differenz Δ_{p_2}z_1=Δ_{p_1}z_2 ist invariant unter p_1,p_2. Zudem ist sie Δ_{p_1}z_3. Jeder ihrer Werte gehört daher zum gemeinsamen Schnitt der drei M-Punktkoeffizienten; hier gehören auch Summen von Werten zu M. Ein nichtnulliger solcher Wert liefert drei Punktkoeffizienten derselben α-Linie. Diese drei unabhängigen Quadrate können zusammen höchstens drei Normalendimensionen liefern, die übrigen u_b−3 höchstens 2(u_b−3)≤8. Das ergibt ≤11 statt 12. Also wäre die gemeinsame Differenz identisch null; damit hätten z_1,z_2 eine ganze Periodenfläche, ausgeschlossen.

* Nichtkollinear: wähle p_i als Koordinatenbasis. Δ_{p_3}z_1=Δ_{p_3}z_2 ist invariant unter p_1,p_2,p_3, folglich eine Konstante γ. Mit z_i(0)=0 ergeben sich zwingend

      z_1(x)=a x_2+γ x_3,
      z_2(x)=b x_1+γ x_3,
      z_3(x)=b x_1+a x_2.

  Je zwei von a,b,γ, die in einer Funktion vorkommen, sind unabhängig (sonst hätte die betreffende Funktion eine größere Periodenfläche). Es liegen also sechs unabhängige Punktkoeffizientendimensionen in U_b, je zwei an drei Punkten, verteilt über die drei Koeffizienten a,b,γ. Die Normale dieser sechs hat Dimension höchstens neun (je wiederholtem Koeffizienten höchstens drei, auch wenn die drei Koeffizienten untereinander abhängig sind). Die übrigen u_b−6≤1 Dimension tragen höchstens zwei. Wieder ≤11 statt 12.

Damit ist der vermeintliche dritte Verbrauch unmöglich. Dies liefert Σ_p dim(ℛ_p∩Q)≤2. Zusammen mit 2.1/2.2 folgt (N2R). ∎

**Nachgerechnet als Gegenkontrolle:** Der eigene Prüfer erzeugt in drei binären Koeffizientendimensionen alle 490 kanonischen Funktionen mit genau vorgegebener Periodengerade. Für p_1=1,p_2=2 werden alle Paare geprüft, p_3=3 (kollinear) oder 4 (unabhängig); die GL(A)-Normierung erfasst beide Typen. Es gibt 3752 bzw. 210 geprüfte Dreier, alle erfüllen genau die vorigen Formeln. Geprüft werden außerdem die 56 möglichen α,γ-Darstellungen der Zweierperiode im Dreierquotienten, mit Normalenkapazitäten 3, 3, 6 je nach Typ. Die absichtlich weggelassene Quotientennormalenforderung neun lässt eine nichtvolle Periodenlinie tatsächlich zu (Rang sieben); die Forderung darf nicht stillschweigend fallen.

### 2.4 α-Nullpreise bei einer kernfreien vollen Farbe

**Hergeleitet.** Eine auf einer festen linken Matrix summierte Ω-Kombination mit α=0 hat alle drei Rechten in K. Wenn D_f∩(A⊗K)=0, ist die f-Rechte null und die zwei anderen sind dieselbe Rechte k. Für k≠0 müssen beide betreffenden einfachen Komponenten ungerade sein: wären sie beide gerade, lägen zwei unabhängige reine Pfade über k in V, gegen f₁≤1. Verschiedene Paritäten gehen wegen θ=1 nicht.

Setze a_K=dim(D_a∩(A⊗K)). Zu jeder nichtnulligen ungeraden **einfachen** Komponente p⊗k aus diesem Kern kann höchstens ein Punkt in der anderen Farbe b den Wert k tragen, denn (Kt) über ⟨k⟩ lässt insgesamt höchstens zwei Dimensionen zu. Also ist die ganze linke Matrix bestimmt. Auf einem Rahmen ist der α-Nullraum höchstens eindimensional, weil sein einziges nichtnulliges Label ungerade sein muss (ein zweidimensionaler Raum enthält einen geraden Nichtnullwert). Damit

    totaler α-Nullpreis ≤ 0,1,2 für a_K=0,1,2.             (ZK)

Sind die billigen zwei Orte kollinear (mit dem Kernwert k in einem rechten Strahl), und der einzige mögliche nichtnullige Kernwert dieser Farbe ist dort k, so ist der Nullpreis sogar null, denn D_b∩(A⊗⟨k⟩) hat bereits Dimension zwei, lässt keinen weiteren Wert einer anderen Farbe zu. Für die spätere m14-Anwendung genügt: D_b^K ist genau dieser kollineare Zweiraum. Auf jeder linken Matrix zählt die unabhängige Ω-Basis höchstens dim Z_{p,q} plus den α-Nullpreis dieser Matrix. Es sind also wirklich alle Ω mitgezählt, auch wenn Kombinationen davon α-Null sind.

## 3. Zweipunktrest, großer billiger Kernanteil

**Hergeleitet (Punktträger ohne Kernbeschränkung bei rechten Direktheiten).** Sei δ_c=1 und Σ_p W_{c,p} direkt. Eine Kollision P⊗x≡Q⊗y mod B_c mit P≠Q ergibt x,y∈W_c. Vergleiche ihre Komponenten in der direkten Rechtenzerlegung. In W_{c,P} kann man einen reinen P-Anteil abziehen, in W_{c,Q} entsprechend; in W_{c,P+Q} müssen beide dieselbe Rechte k besitzen, in allen übrigen Slots null. Also sind die zwei Vertreter modulo reine Punktrechte genau P⊗k,Q⊗k, mit k≠0 im Slot P+Q. Ein dritter einfacher Ort S ließe sich durch Projektion auf die k-Richtung dieses Slots vergleichen: λ S+P ∈⟨P+Q⟩, daraus S=P oder Q. Das ist die in KG (e) bestätigte Direktheitsregel, jetzt ohne verdrehten Auswertungsfall und unabhängig von dim Kern. Bei σ=0 ist dieser kollidierende k im generischen Kern, da P und Q beide ausgerichtet sein müssen.

**Übernommen aus II §7 und punktuell neu gerechnet.** Bei m=15 mit großen billigen Kernanteilen sind die einzigen vorläufigen Zahlentripel

    π′=3: (β_0,β_f,β_b) = (6,10,10),(6,11,9),(7,10,9);
    π′=2: (7,10,10),(7,11,9),(8,10,9).

Vollfarben haben aus P2 von II bei D-Dimension ≤12 genau P,Q als tatsächliche Orte. Billige Farben mit β_b=9 müssen wegen s_b^vis=17≤2β_b−3ℓ_b rechte Direktheit besitzen. Auch bei β_b=10,ℓ_b=0 greift die soeben gezeigte Direktheitsregel. Somit liegen alle aktiven Querwerte in L (auch wenn die dritte Farbe einen zunächst nicht fixierten rechten Zusatzwert hat: jedes transversale aktive 0-Produkt hat eine zweite aktive Farbe an P oder Q, und seine Kreuzpunkte liegen entsprechend in L; die Y-Punkte liegen bereits dort). L-SKl in Farbe 0 liefert

    s_0^vis ≤ 2β_0+2δ_0.

π′=3 mit β_0=6 und π′=2 mit β_0=7 scheitern daran (18>16 bzw.17>16). Damit bleibt bei solchen direkt stehenden billigen Farben exakt der bereits im Kleinkernzweig behandelte volle/billige kollineare Typ (7,10,9) bzw. (8,10,9). Für den hier interessierenden großen Kernanteil kann man sogar direkt N2R benutzen: Bei β_b=9 und b_K≥4 hat D_b Rang zehn ⇒ b_K=4, u_b=6 (NP). Der volle Kanal β_f=10 hat u_f=11 und Kern null, der native Kanal Rang neun, a_K≤2. Folglich d_U=2−a_K und O≤12+2−a_K, plus (ZK) ≤a_K, also Gesamt≤14<17. Damit braucht diese Zeile weder den Kleinkern-Ortsanschluss noch einen Außenpreis. Bei einem kleinen Kernanteil greifen weiterhin die Schlüsse von II §7 und §4 unten.

**Noch zu schließen:** β_b=10, ℓ_b=1, β_f=10, β_0=6 oder7. Der volle Kanal hat D-Dimension elf, daher u_f=11, sein Kern null. Der billige Kanal hat D-Dimension elf, der native Kanal acht (δ_0=2 bei π′=3, 1 bei π′=2). Setze b_K=dim D_b^K, a_K=dim D_0^K. Aus (Kt) für K der Dimension drei sowie (NP):

    b_K=4 oder 5, a_K≤6−b_K,
    u_b=11−b_K≤7, u_0=8−a_K,
    d_U=6−b_K−a_K≤2.

Somit greift N2R, ohne irgendeine Klassifikation von zusätzlichen Punktorten der billigen Farbe, und (ZK) greift ebenso. Die gemeinsame Gesamtkapazität ist

| b_K | a_K | d_U | O maximal | α-Nullpreis | Gesamt |
|---:|---:|---:|---:|---:|---:|
|4|0|2|16|0|16|
|4|1|1|15|1|16|
|4|2|0|14|2|16|
|5|0|1|13|0|13|
|5|1|0|12|1|13|

Benötigt werden 17 Ω. Damit fällt der große Kernanteil, in beiden π′, vollständig. Dies ist der Ersatz für die ursprünglich vermutete Aufzählung der rohen vier- bis fünfdimensionalen Kernstücke. Die Kopplung aller Farben geschieht im Rang d_U und in den Perioden der gemeinsamen Relationsvektoren. Ein Rückgriff auf das zuvor vorgeschlagene m-abhängige Register ist nicht nötig.

## 4. Zweipunktrest, kleine kollineare Fälle

Wir schließen jetzt die expliziten Gleichheitsränder aus II §7. Die dort bereits entschiedenen Teile werden nicht nochmals als neue Beweise beansprucht. Es seien P,Q verschiedene Punkte, R_*=P+Q, L=⟨P,Q⟩. Färbung: 0 nativ, f=1 voll, b=2 billig kollinear. Voller affiner Kollisionswert

    w_s=J(s)+k_*,  ℰ(w_s)=s⊗α, α≠0,
    w_{R_*} rein, w_P,w_Q nichtrein; k_*∈K\{0}.

Billiger Wert k≠0 im reinen Slot (b,R_*), Vertreter an P,Q. Alle inneren Slots liegen über L, der innere Rechtsspann X_I hat Dimension j, formal i. Der äußere Formalraum hat Dimension o=β−i, e=o−m. Eine einzige Einfarbenrelation außen liegt in f, genau die Summe der vier w_s, s∉L. Der **physische** Außenrelationsraum hat daher Dimension e′=e−1. Innere Slots jeder einzelnen Farbe stehen direkt. Alle diese Aussagen sind aus X3-Z §7 übernommen; bei β_b=9 und großem Kernanteil folgen die benötigten tatsächlichen Orte jetzt aus §3. Sie benutzen in diesem Fall keine Klasse über den anderen Kernrechten.

**Hergeleitet (Erinnerung an den äußeren Gruppenpreis).** Für die Ω mit innerem Punkt a in Farbe c, gruppiere die vier äußeren Punkte s der anderen Farbe; der dritte äußere Punkt ist s+a. Einen Kernvektor der Summation der inneren Slotrechte schickt man auf die gemeinsame physische äußere Rechte v in T_c. Diese Abbildung ist injektiv auch bei der einen äußeren Defektfarbe: bei v=0 wären die Außenslot-Summen entweder sämtlich null oder in f genau die einzigartige Viererrelation. Letztere ist mit einer Nullsumme auf der anderen Außenfarbe unvereinbar, denn jedes w_s hat Bild s⊗α≠0 und kann nicht in einem inneren Slot bei a liegen. Sind alle Summen null, fällt die lineare Kombination getrennt nach vollständiger linker Matrix null aus, gegen Basisunabhängigkeit. Daher gilt

    |Ω_{c,a}|≤dim W_{c,a}+dim T_{c,a},   T_{c,a}⊂T_c.

Im physischen Außenrelationsraum sind T_c (Relationen, denen Farbe c fehlt) paarweise trivial im Schnitt. Bei e′=0/1 ist Σdim T≤0/1, bei e′=2 höchstens 3 (eine Ebene oder drei verschiedene Geraden). Der stets gültige konservative Preis i+3Σdim T ist der Ausgangspunkt für die beiden folgenden Verbesserungen.

### 4.1 Der innere Zyklus (t=0)

**Hergeleitet.** Bei π′=2 hat die native Farbe ihren einzigen transversalen Ort P. Bei global direkter innerer Rechtenzerlegung (i=j, t=0) sind keine inaktiven inneren Ω möglich: jede würde einen Nichtnullwert einer formalen Drei-Slot-Relation liefern.

Es gibt höchstens vier aktive innere Paarwerte, wie in II. Drei dieser vier sind die Frames

| Punkte (0,f,b) | Summe der zwei aktiven Vertreter | Korrekturraum |
|---|---|---|
| (R_*,Q,P) | w_Q+k | W_{0,R_*}+W_{f,Q}+W_{b,P} |
| (P,Q,R_*) | z+w_Q | W_{0,P}+W_{f,Q}+W_{b,R_*} |
| (P,R_*,Q) | z+k | W_{0,P}+W_{f,R_*}+W_{b,Q} |

(z ist der native Vertreter). Sind alle drei möglich, so summieren sich die dargestellten drei rechten Werte zu null. Wegen **globaler** innerer Direktheit kann jede nur einmal auftretende Slotkomponente nichtnull nicht vorkommen. In der ersten Zeile bleiben deshalb nur die Komponenten im Slot (f,Q). Also w_Q+k∈W_{f,Q}. Da Q⊗w_Q∈D_f und die rechte Korrektur rein ist, folgt 0≠Q⊗k∈D_f∩(A⊗K). Aber D_f hat Dimension elf und vollen Normalenpreis elf, also keinen Kern. Widerspruch.

Somit haben alle t=0-Ränder mit solchen Orten höchstens **drei** aktive innere Werte, auch wenn k_*=k oder k_* in X_I liegt. Es braucht keinen optimistisch kleineren äußeren Preis.

**Nachgerechnet:** neun formale Slotbitmasken; die drei Korrektursummen aus der Tafel können sich nur dann null summieren, wenn die erste im Vollslot Q liegt. Gegenprobe: Zulassen einer Drei-Slot-Relation h=261 (A=4,B=256,C=1) macht die erste Summe auch modulo h nicht im Vollslot Q möglich. Das ist eine Gegenprobe zur Direktheitsvoraussetzung, kein Faktormodell.

### 4.2 Präziser Außenpreis bei J(R_*) außerhalb X_I

**Hergeleitet.** In den Rändern j=9 bei m=15, π′=2 ist X_I∩K=⟨k⟩. Da in der vollen Farbe s_f^vis=17=3w_f−β_f (w_f=9, β_f=10), gilt B^E∩(A⊗W_f)=B_f. Wie in II folgt k_*≠k: k_* liegt in W_f, und k liefert einen fremden reinen Pfad. Daher

    J(R_*)=w_{R_*}+k_* ∉ X_I.                              (Jout)

Das folgende Werkzeug braucht genau (Jout), nicht die Injektivität von ℰ auf X.

Sei c eine fehlende Außenfarbe und a,b verschiedene innere Punkte in L. Für v∈T_{c,a}∩T_{c,b} sind die physischen Außenwerte gleich. Ist die Defektfarbe f unter den beiden Außenfarben, schreibe die gruppierten f-Slotwerte aus der a-Gruppe als x_s+ε_a w_s und aus der b-Gruppe als x_s+ε_b w_s. Die andere Außenfarbe ist direkt und ihre Gruppe y_t ist identisch. Bei c=f existiert keine äußere Einfarbenrelation, setze ε_a=ε_b=0. Die inneren Rechten

    z_a(s)=x_s+ε_a w_s+y_{s+a} ∈W_{c,a},
    z_b(s)=x_s+ε_b w_s+y_{s+b} ∈W_{c,b}

gelten für alle vier äußeren s. Die Translation a+b zerlegt diese vier Punkte in zwei Paare. Wähle je einen Repräsentanten s₁,s₂. Summation über sie ergibt

    v + (ε_a+ε_b) J(s₁+s₂) ∈ W_{c,a}+W_{c,b}.

Der affine Konstantenvektor k_* fällt in w_{s₁}+w_{s₂} weg. Die zwei möglichen Summen s₁+s₂ sind genau a,b. Folglich:

* bei gleichem Lift: v∈W_{c,a}+W_{c,b}⊂X_I;
* bei verschiedenem Lift: J(a+b)∈W_{c,a}+W_{c,b}, sowie v+J(a),v+J(b) in dieser Summe.

Nach (Jout) kann im zweiten Fall a+b nicht R_* sein, also ist einer von a,b gleich R_*. Insbesondere v+J(R_*)∈X_I, also v∉X_I. Diese genaue Alternative setzt sich an die Stelle des nicht auf K≠0 übertragbaren Verdrehargumentes aus II §3.

**Erste Folgerung:** ∩_{a∈L∖0} T_{c,a}=0. Denn bei drei Gruppen sind zwei der Liftbits gleich; für die gemeinsame v folgt v∈X_I. Unterschiedliche Lifts sind daher ausgeschlossen. Mit lauter gleichen Lifts liegt v in allen drei paarweisen inneren Slotsummen derselben Farbe, also v=0 aufgrund innerer Rechtsdirektheit in dieser Farbe. Nun gilt O auch im physischen e′-Raum:

    κ_out ≤ i+2Σ dim T_c.

**Zweite Folgerung:** Für t=0,e′=2 reicht i+4, auch mit der äußeren Einfarbenrelation. Ist Σ dim T_c≤2, klar. Sonst sind es drei verschiedene Geraden des gemeinsamen Relationszweiraums. Ihre drei Nichtnullrelationen summieren sich zu null; komponentenweiser Vergleich zeigt denselben gemeinsamen physischen Wert v. Er könnte in höchstens zwei Gruppen je Farbe vorkommen (erste Folgerung). Zwei Farben mit je zwei Gruppen sind jedoch unmöglich:

* Haben beide Vergleiche gleiche Lifts, so liegt v in zwei verschiedenen inneren Farbspannen, gegen t=0.
* Bei einem gleichen, einem verschiedenen Lift würde v gleichzeitig in und außerhalb X_I liegen.
* Bei beiden verschiedenen Lifts muss J(a+b) für jede Farbe im jeweiligen inneren Farbspann liegen und a+b∈{P,Q}. Nur **einer** dieser beiden J-Werte kann in X_I liegen (ihre Summe J(R_*) liegt außen). Daher müssten die beiden inneren Farbspannen denselben Nichtnullwert J(a+b) enthalten. Wieder gegen t=0.

Also nur eine Farbe mit zwei Vorkommen, die anderen höchstens eines; κ_out≤i+4. Damit die fehlende Eins bzw. die fehlenden zwei Einheiten, ohne eine Annahme der Injektivität auf den gesamten Rechtsraum.

### 4.3 Alle offenen kleinen Ränder

**Hergeleitet relativ zu X3-Z §7.** Die verbleibenden Zeilen genau:

| m | π′ | β | j,t,e | äußerer Preis | innere Kapazität | Gesamt < m+2 |
|---:|---:|---|---|---:|---:|---:|
|14|2|(7,10,8)|9,0,2, k_*=k|12 (konservativ)|3 (§4.1)|15<16|
|15|2|(8,10,9)|10,0,2, k_* innen|13 (konservativ)|3 (§4.1)|16<17|
|15|2|(8,10,9)|9,0,3|13 (§4.2, e′=2)|3|16<17|
|15|2|(8,10,9)|9,1,2|12 (§4.2, e′=1)|4|16<17|

Die letzte innere Schranke ist drei aktive Werte (k_* außerhalb X_I, verhindert mindestens einen vollen Paarwert) plus maximal eine inaktive Relation. Die übrigen Kombinationen j,t,e waren in X3-Z §7 bereits abgetragen. Für π′=3 bleibt bei genau denselben beiden Kollisionsorten kein kleiner Rand; II §7 schließt ihn ab. Große Kernanteile sind bereits separat in §3 durch die in jedem Fall anwendbare N2R-Rechnung geschlossen. Damit ist der **ganze Zweipunktrest** unter den übernommenen Eingängen leer.

## 5. Drei gleiche Y-Punkte: eine reine Affinrelation ist zwingend

Nun π′=2, die drei aktiven Y haben den gleichen Außenpunkt P. Alle δ_c=1, alle drei Labels ungerade, a_c=1, β=2m−3 und s_c^vis=m+2. Es wird nicht angenommen, dass die tatsächlichen einfachen Orte ihrer Klassen nur P sind.

### 5.1 Lokale Y-Dimension — nicht mit der rechten Direktheit verwechseln

**Übernommen mit Anschluss.** Im binären Rahmen sei Z_P der Spann der Pfade der gewählten Y am Punkt P. Aus der rahmenfreien Gegenlesung zur Paarzahl (Opus, §3.4, bereits in X3-I benutzt) gilt

    Σ_P dim Z_P = dim M_Y,
    dim M_Y = 2m−u−dΩ = 2m,
    dim span_P Z_P = 2m−1−u=2m−1.

Hier wird die dort hergeleitete Folgerung für dim M_Y−dim U_Y≤1 ausdrücklich auf diesen Tupelwert angewendet. Man darf nicht statt Z_P die möglicherweise größeren Räume aller im Produktspann verfügbaren Y am Punkt P benutzen: es sind die Stellen der gewählten Basis.

**Hergeleitet.** Angenommen, für jede Farbe sei die Summe der **Tensorgruppen** Σ_p p⊗W_{c,p} direkt. Dann erzeugen die Paarglieder am Punkt P in der gewählten Paarbasis sämtliche reinen Pfade dieser Farb-/Punktgruppe. Denn eine aus reinen Pfaden ausgewählte globale Basis eines solchen direkten Tensorraums zerfällt selbst nach den Punktgruppen. In allen anderen Punkten als P liegen keine aktiven Y, daher ist dort dim Z_Q gleich der lokalen Zahl der Paarpfade. Am Punkt P summieren sich die drei Y-Klassen modulo B zu null (Rang zwei, drei verschiedene Nullfarben). Die wirkliche Summe ihrer Pfade gehört somit zu B und ist farbweise an P einfach oder null; nach vorausgesetzter Tensorgruppendirektheit liegt sie im lokalen reinen Pfadraum am Punkt P. Also können die drei aktiven Y die lokale Dimension dort um genau zwei, nicht drei, erhöhen. Daraus

    Σ_Q dim Z_Q = β+2 = 2m−1,

Widerspruch zu dim M_Y=2m. **Mindestens eine Farbe c besitzt also eine nichttriviale reine Tensorrelation zwischen verschiedenen Punktgruppen.** Diese Folgerung benutzt das q=1-Paarbasisbudget und vermeidet einen Wechsel zu einer Basis mit einem an P zusammengefügten Dreierpaket (durch den ungerechtfertigt Rest 2 entstehen könnte).

### 5.2 Reine Affinrelation kostet mindestens zwei Rechtsdimensionen

**Hergeleitet, allgemeines kleines Lemma.** Eine nichttriviale Relation zwischen reinen Punktgruppen hat die Form

    Σ_{R≠0} R⊗w_R=0,    w_R∈W_{c,R}, nicht alle null.

Wie in X3 Lemma H gilt w_R=J R+k_* affin-linear für alle sieben Nichtnullpunkte (der Kern der Summationsabbildung hat Dimension 4 dim X; der Raum der affinen Karten hat genau diese Dimension und evaluiert injektiv auf den sieben Punkten). Alle nichtnulligen w_R sind nach f₁=1 paarweise verschieden.

Dies erzwingt Rang J=3: Wäre ein a≠0 im Kern von J, so müssten w_R=w_{R+a}=0 auf den drei von ⟨a⟩ verschiedenen Zweierkosets sein. Die affine Karte auf A/⟨a⟩ verschwindet damit auf drei Punkten eines binären Zweiraumes und ist null, Widerspruch.

Spanne die sieben Tensoren bzw. ihre Rechten auf. Die Rechten spannen im Ganzen im(J)+⟨k_*⟩; Differenzen der Nichtnullpunkte erzeugen A und über eine Dreiersumme z.B. w_P+w_Q+w_{P+Q} erhält man k_*. Die Rangmöglichkeiten sind genau:

| Konstante k_* | Tensor-Rang | Rechtsrang | Verlust mindestens |
|---|---:|---:|---:|
| außerhalb im(J) | 6 | 4 | 2 |
| null | 6 | 3 | 3 |
| nichtnull in im(J) | 5 | 3 | 2 |

Begründung: In der ersten Zeile identifiziert eine Projektion auf im(J) mit Vernichtung von k_* die Tensoren mit den sieben Quadraten (Rang 6 und einzige Relation). In der zweiten sind es unmittelbar diese Quadrate. In der dritten schreibe k_*=J v; der Nullwert ist bei R=v, die sechs übrigen Tensoren haben eine Relation. Wäre Σ ε_R R⊗(R+v)=0, müsste Σ ε_R R²=(Σ ε_R R)⊗v symmetrisch sein, also Σ ε_R R=0 oder v. Bei 0 folgt aus den sechs unabhängigen Quadraten ohne v ε=0, bei v ergänzt v² genau die einzige Relation aller sieben, also alle sechs ε=1. Rang fünf. Eine reine Tensorbasis dieses Rohraumes lässt sich zu einer reinen Basis von B_c verlängern; jede weitere Basisrechte erhöht den Rechtenrang um höchstens eins. Der Rechtsverlust der ganzen Farbe ist also **ℓ_c≥2**.

Der Prüfer zählt die affinen Karten in Kerngröße 1,…,4 (jede rohe affine Karte braucht höchstens vier Rechtsdimensionen) und bestätigt diese drei Fälle ohne Profilbezug. Bei absichtlich entferntem f₁-Filter gibt es schon in Rechtsdimension eins eine nichttriviale reine Relation mit Verlust eins: w=(1,1,1,0,0,0,0). Der Verlustfilter ist somit wirklich ein binärer Schnittschluss, nicht nur eine Dimensionsdefinition.

### 5.3 Wenn sämtliche einfachen Orte singleton P sind

**Hergeleitet.** Dann sind alle Ω inaktiv: ein aktiver Ω benötigt zwei aktive Farben mit verschiedenen linken Punkten. Wie schon in II §8 besteht der sichtbare Kern in SKl genau aus den Ω; also s_c^vis ≤2β_c−3ℓ_c, sogar falls die Y-Rechte transvers sind (sie bleiben aus dem Kreuzkern heraus). Für m=13/14/15 fordert das ohne Verlust je β_c≥8/8/9. In mindestens einer Farbe ist ℓ_c≥2 durch 5.1/5.2, also braucht sie drei β-Einheiten zusätzlich. Keine der Summen passt zu β=23/25/27. Damit fällt der gesamte singleton-Fall, **ohne irgendeine Auswertungsannahme an h oder σ** und ohne Rückgriff auf eine allgemeine externe Ranguntergrenze bei m.

## 6. Gleichpunktig mit zusätzlichen einfachen Orten — vollständig

**Hergeleitet.** Es gibt nun mindestens eine Kollisionsfarbe (ihre Klasse hat einen weiteren einfachen Ort neben P). Deshalb gelten die drei Auswertungsfälle in §1: zwei verschiedene einfache Nichtnull-Punktorte reichen für die dortige Keil-/Ebenenreduktion. Sei c eine nach §5.1 vorhandene Farbe mit reiner Affinrelation, ℓ_c≥2. Wir nennen eine Farbe im Folgenden „singleton“, wenn ihre Klasse nur P als einfachen Ort hat; sie kann t_c=0 oder1 haben. Eine Kollisionsfarbe hat immer t=0. Zur Erinnerung s_c^vis=m+2 in jeder Farbe.

### 6.1 Verdrehung und ausgerichteter h=5

**Hergeleitet.** Bei σ≠0 gilt m=15,h=5, alle Aktiven in einer festen linken Ebene. L-SKl liefert für eine gewöhnliche singleton-Farbe β≥8, für eine Kollisionsfarbe β≥9. In der reinen Relationsfarbe ℓ_c≥2 fordert es β_c≥11 (singleton) bzw. ≥12 (Kollision). Da wenigstens eine Kollisionsfarbe vorhanden ist, sind die Summen mindestens 11+9+8 oder 12+8+8, jeweils 28>27. Der verdrehte Gleichpunktfall fällt damit ohne jeden Neun-Slot-Test.

Bei σ=0,h=5 hat ker ℰ Dimension null. Die sieben reinen Relationstensoren enthalten eine volle Koeffizientenlinie S⊗α, α≠0. Normalenpreis u_c≥12. Eine Kollision in einer anderen Farbe wäre ebenfalls voll und ergäbe mindestens 12+12+8=32>30. Eine Kollision in c mit derselben Koeffizientenlinie α kann nicht nichtrein sein: die reine Affinrelation liefert an **jedem** der sieben Punkte einen reinen Vertreter mit Bild p²⊗α, und ℰ ist injektiv. Eine Kollision mit anderer Koeffizientenlinie kostet mindestens 17 Ausgabedimensionen (zwei volle Linien und Restnormale), während dim D_c=β_c+1 höchstens 14 ist (die anderen beiden Farben benötigen je mindestens sieben β-Einheiten). Somit gäbe es keine Kollision, auch ein Widerspruch zur Voraussetzung.

### 6.2 Ausgerichtet h=4: reine Relation mit Koeffizient null

**Hergeleitet.** Jede rohe reine Affinrelation projiziert gemäß der einzigen Relation der sieben Quadrate auf dieselbe α-Linie: ℰ(w_R)=R⊗α. Sei zunächst α=0. Alle w_R liegen in K. Das Affinlemma verlangt mindestens drei rechte Dimensionen, folglich m=15, dim K=3. Mindestens fünf unabhängige reine Pfade liegen im Kern der Farbe c. Nach (S) über K und Kt haben wir insgesamt höchstens sechs D-Kerndimensionen.

* Falls c kollidiert: eine volle Kollision würde u_c≥11 und zusammen mit mindestens fünf Kern­dimensionen dim D_c≥16 fordern. Wegen β_c≤13 unmöglich. Die Kollision ist billig, liefert mindestens eine weitere (ungerade) Kerndimension. Damit genau sechs Kerndimensionen, alle in c. Die U_c sind direkt in S⊗N (Σu=30−6=24). α ist auf jedem Ω-Rechtsraum injektiv, da beide anderen Farben keinen Kern haben. Der Punktpreis X3 (9) liefert O≤16, denn bei mindestens einem u_c≤8 ist j_c=0. Benötigt werden 17 Ω.
* Falls c singleton ist: Eine billige Kollision in anderer Farbe bräuchte zwei Kerndimensionen, also insgesamt ≥7. Andere Kollisionen sind mithin voll. Schon eine volle Farbe f verlangt β_f≥10, c verlangt wegen ℓ≥2 den Wert β_c≥10 aus SKl, die dritte a mindestens sieben. Es ist also exakt (β_c,β_f,β_a)=(10,10,7); der zweite Vollfall scheitert an der Summe. Die volle andere Farbe hat u_f=11 und Kern null, c hat wegen der fünf Kerndimensionen und u_c≥6 genau u_c=6 und fünf Kerndimensionen, die letzte Farbe besitzt a_K≤1. Der gemeinsame Relationsraum hat d_U=1−a_K. Satz N2R, mit c an der Stelle der kleinen Farbe b, gibt O≤12+1−a_K. Zusammen mit (ZK) höchstens 13 statt 17.

Beide Lösungen setzen keine zusätzliche Punktträgerbehauptung in der großen Kernfarbe voraus.

### 6.3 Ausgerichtet h=4: reine Relation mit Koeffizient α≠0

**Hergeleitet.** Dann liefert die reine Relation sieben wirkliche reine Punktrechte, eine ganze S⊗α-Linie. Aus NP folgt u_c≥11, also β_c≥10. Eine nichtnullige billige Kollision kostet mindestens zwei Kerndimensionen.

**Falls die Relationsfarbe c selbst kollidiert:** In jeder Kollision mit einem beliebigen weiteren Ort Q′ gilt dasselbe affine Relationslemma. Deren Koeffizient α′ ist entweder null oder eben α; eine unabhängige zweite volle Linie verlangte u_c≥15, während dim D_c≤12 bei m=13/14 bzw. ≤14 bei m=15 (andere Farben benötigen je β≥6/7/7). Bei α′=0 erhält man direkt einfache Nichtnullvertreter in K. Bei α′=α ziehe von beiden nichtreinen einfachen Vertretern die **wirklich vorhandenen reinen Affinrechte** an ihren beiden Punkten ab. Die Differenzen sind ungerade, einfach und liegen in K. Damit besitzt jeder tatsächliche einfache Ort der Kollisionsklasse einen K-Vertreter (für P folgt es schon aus einer einzigen Kollision).

Zwei verschiedene Orte liefern zwei unabhängige K-Tensoren, also dim D_c≥11+2=13, β_c≥12. Bei m=13 oder 14 ist das mit den übrigen Minimalwerten sechs bzw. sieben unmöglich (bei m=13: 12+6+6=24>23; m=14: 12+7+7=26>25).

Bei m=15 bleiben β_c≤13, dim D_c≤14. Wegen u_c≥11 ist dim D_c^K≤3, und B_c∩(A⊗K) hat höchstens Dimension zwei (die Klasse besitzt einen Kernvertreter). **Wichtige Ergänzung:** Dieser reine Kern ist tatsächlich durch einfache reine **K-Pfade** erzeugt, nicht nur der Schnitt des ganzen reinen Spanns. Um dies zu sehen, schreibe einen seiner Vektoren als Σ_R R⊗v_R mit v_R∈W_{c,R}. Aus der Quadrat­relation folgt ℰ(v_R)=R⊗γ für ein gemeinsames γ. Das liegt im gemeinsamen Schnitt I_c. Da u_c≤14 und NP gilt, ist dim I_c≤1; da α darin liegt, ist γ=0 oder α. Im zweiten Fall ziehe die ganze bekannte reine Affinrelation Σ_R R⊗w_R=0 ab, im ersten nichts. Nun liegen alle v_R in K. Damit ist B_c^K rein auf K erzeugt.

Seine Dimension ≤2 erzwingt rechte Direktheit der dortigen reinen Rechte (zwei unabhängige reine Basisvektoren können nicht dieselbe Nichtnullrechte haben, f₁). Zwei einfache K-Vertreter derselben Klasse an verschiedenen Punkten unterscheiden sich um B_c^K. Die Direktheitsregel §3, jetzt auf diesem kleinen Raum, fixiert genau zwei Orte P,Q. Weil alle tatsächlichen Orte einen K-Vertreter haben, hat die ganze Klasse nur diese zwei Orte. Die übrigen beiden Farben können nicht kollidieren: sonst benötigte man mindestens 12+9+7=28 β-Einheiten. Beide singleton bei P. Alle aktiven Produkte liegen daher in L=⟨P,Q⟩. L-SKl fordert je β≥8 bei den beiden anderen Farben. Zusammen mindestens 12+8+8=28>27. Also fällt eine kollidierende reine Relationsfarbe in sämtlichen Breiten.

**Es bleibt c singleton, mindestens eine andere Farbe kollidiert.** Die gewöhnlichen Minima aus SKl für singleton sind (6,7,7), für eine Kollision (8,8,9) bei m=13,14,15. Mit β_c≥10 ergibt sich:
* Bei m=13 mindestens 10+8+6=24>23.
* Bei m=14 genau (β_c,β_b,β_a)=(10,8,7). Die einzige Kollisionsfarbe b ist billig: eine volle würde ≥10 kosten. Sie ist rechts direkt, da 2·8=s_b^vis. Die beiden Orte P,Q und kollineare Kernrechte k folgen aus §3. Dieser Fall wird unten §6.4 separat geschlossen.
* Bei m=15 kann es ebenfalls nur eine Kollisionsfarbe b geben (zwei brauchten 10+9+9>27). Ist b voll, bleibt nur (10,10,7), und P2 fixiert ihre Orte P,Q (D_b-Dimension elf). Also liegen alle Aktiven in L, und L-SKl der übrigen singleton-Farbe a, β_a=7, verlangt 17≤2·7+2=16, falsch.
* Bei m=15 und b billig sind die drei Preisvektoren (10,9,8),(11,9,7),(10,10,7). Ist β_b=9, ist b rechts direkt und die Klasse besitzt genau P,Q als Orte. Aus L-SKl für a folgt β_a≥8, also nur der erste Vektor. Nun verlangt L-SKl für **c**, wegen ℓ_c≥2, 17≤2·10+2−6=16, falsch. Ist β_b=10, dann ist β_c=10 und β_a=7. Wenn b rechts direkt ist oder einen Kernanteil ≤3 hat, fixiert §3 bzw. P2 von II ihre Orte P,Q; β_a=7 scheitert wieder. Es bleibt ℓ_b=1 und b_K≥4. Der Normalen-Relationspreis §2/§3 trifft diese Lage **wortwörtlich**: D_c hat Rang elf mit S⊗α, Kern null (c spielt die Rolle f), D_b Rang elf, D_a Rang acht. Keine Annahme aus dem großen Mischpreis darüber, dass die volle Farbe selbst kollidiert, wurde benötigt. Die fünf Zeilen aus §3 geben Gesamt ≤16<17.

Damit ist ausschließlich die ausdrücklich bezeichnete m14-Gleichheitslage offen, die der nächste Absatz abträgt.

### 6.4 Die m14-Gleichpunktzeile (10,8,7)

**Hergeleitet (Struktur).** Wir haben nun σ=0,h=4, K zweidimensional. Farbe c singleton mit reiner Relation, β_c=10, D_c-Dimension elf, u_c=11 (ganzer voller Normalenpreis), D_c^K=0. Farbe b billig kollinear bei P,Q mit spezieller Rechte k im Slot (b,R_*); b ist rechts direkt. Farbe a singleton bei P, β_a=7, rechte Direktheit aus (SKl). Alle Aktiven in L. Aus L-SKl der Relationsfarbe c folgt

    16 ≤ 20+2t_c−3ℓ_c,  ℓ_c≥2, t_c≤1.

Also ℓ_c=2,t_c=1 exakt und s_c^vis ist gleich 3w_c+2t_c−β_c. Insbesondere

    B^E ∩ (A⊗W_c) = B_c.

Die rohe reine Relation w_s=J s+k_* mit ℰ(w_s)=s⊗α hat k_*∈K. Wäre k_*=0, hätte sie Verlust drei statt der erlaubten zwei (siehe §5.2), also k_*≠0. Weil k_* in W_c liegt (Summe der drei reinen w_P,w_Q,w_{R_*}), erzwingt obige Schnittgleichheit k_*≠k. Beide sind somit unabhängig im zweidimensionalen K.

**Hergeleitet (Formalsumme mit exakt einem zusätzlichen Tensor).** Die sieben reinen Relationstensoren in c haben Rang sechs, ihre Rechten Rang vier. Wähle sechs davon als reine Teilbasis und vier weitere reine Tensoren als Ergänzung zur Basis von B_c. Deren vier Rechten müssen modulo dem rohen Viererspann unabhängig sein, da w_c=β_c−2=8. Alle einfachen Tensoren in der rohen Sechserhülle haben als Nichtnullvertreter genau die sieben w_s: denn ℰ ist auf D_c injektiv, und das Bild dieser Hülle ist S⊗α, dessen einziger einfacher ausgerichteter Vektor an s von der Form s²⊗α ist. Ein weiterer einfacher Tensor von B_c erhält nach Projektion rechts modulo dem rohen Viererspann wegen der vier unabhängigen Ergänzungsrechten nur Ergänzungsanteile seines eigenen Punktes (Koeffizientenvergleich); der verbleibende Tensor ist dann einfach in der rohen Hülle. Somit werden die ganzen Punktgruppen der Farbe c wirklich von den sieben w_s und den vier Zusatzrechten an ihren jeweiligen Punkten erzeugt. Die formale Tensor-/Slotdimension ist elf statt zehn. Die einzigen Rechtsabhängigkeiten darin sind die drei Relationseinheiten unter den sieben w_s (7−4); die anderen vier Rechten addieren sich direkt hinzu.

Auf L stehen die drei w_P,w_Q,w_{R_*} direkt in den rechten Slots (ihre Summe ist das nichtnullige unabhängige k_*; paarweise unabhängig). Außen stehen die vier w_s, s∉L, mit genau einer Relation (Summe null, keine echte Teilmenge hat Summe null). Somit stehen die inneren Slotgruppen jeder Farbe direkt; die formale Gesamtdimension über alle drei Farben ist

    i+o=β+1=26,

und das einzige äußere Einfarbendefizit ist die Viererrelation in c mit α≠0. Das ist keine direkte Übernahme von II, wo β=i+o stand; die zusätzliche Einheit wird hier ausgerechnet.

**Innerer und äußerer Anschluss.** Kontraktion des äußeren Keils tötet die inneren Produkte, alle Y und die Paare und erzwingt L⊗N im Bild der inneren reinen Rechten (X3 §6, KG Teil f; benötigt keine direkte Punktgruppensumme). Die inneren Rechten enthalten außerdem die beiden unabhängigen Kernrechte k_* und k: k_* ist die Summe der drei w_S im L. Daher j≥8+2=10, und j≤10 wegen X_I⊂ℰ⁻¹(L⊗N). Die äußeren reinen Rechten spannen X durch linke Kontraktion (alle aktiven Produkte liegen in L); also

    j=10, t=i−j, e=o−14, t+e=2, e≥1.

Der äußere Gruppenpreis benutzt nur die tatsächlichen drei Rechte eines Ω und die äußere Defektgerade. Genau die Injektivitätsrechnung zu Beginn von §4 gilt auch hier: ist für einen Gruppen-Kernwert der physische gemeinsame Außenwert null, kann die nichtdirekte Farbe nur die einzigartige Viererrelation mit s⊗α≠0 tragen; diese kann nicht in den inneren Slot am Punkt R∈L kompensiert werden. Ansonsten alle gruppierten Summen null und Widerspruch zur unabhängigen Basis. Es wird nirgends β=i+o vorausgesetzt. Für e′=e−1≤1 ist der konservative Preis i+3e′ gültig. Innen sind höchstens zwei mögliche aktive Rahmen (ein singleton bei P, b bei Q, die dritte Farbe mit Punkt R_*); pro Rahmen höchstens ein Label, und bei t=1 höchstens eine inaktive Relation.

| j | t | i | e | e′ | äußere Schranke | innere Schranke | Gesamt |
|---:|---:|---:|---:|---:|---:|---:|---:|
|10|0|10|2|1|13|2|15|
|10|1|11|1|0|11|3|14|

Benötigt werden m+2=16 Ω. Damit fällt auch diese letzte Gleichpunktzeile. Die Anzahl zusätzlicher einfacher Punktorte wurde in den vorigen Fällen entweder durch Direktheit / den kleinen reinen K-Kern beschränkt oder gar nicht benötigt (Normalen-Relationspreis). Für diesen letzten Typ genügt die kollineare billige Klasse aufgrund rechter Direktheit. Kein Suchregister.

## 7. Gesamtanschluss und Abbruch

**Hergeleitet relativ zu den benannten Eingängen.** X3-I schließt die drei verschiedenen Kollisionspunkte für π′=2,…,5 (KG gegengelesen). Teil II (noch in Gegenlesung) behandelt die zwei verschiedenen Y-Punkte des π′=2/3, alle verdrehten Fälle und die beiden reinen (voll/voll, billig/billig) Lagen. Die in II §9 ausdrücklich verbleibenden **sämtlichen** Mischränder werden hier durch §§2–4 ausgeschlossen. §5–6 schließt unabhängig die bisher offene Lage aller drei Y am gleichen P bei π′=2. Die Herleitung dieser letzten Lage benutzt aus II hauptsächlich SKl/L-SKl und die Auswertungsanschlüsse, nicht irgendeine Registerrechnung.

Damit ist als einheitlicher Baustein erreicht:

> Für 13≤m≤15 existiert unter (IH_m) im Profil x.3 kein binärer (5m−1)-Spann mit θ=1 und Nebentupel (u,dΩ,q)=(0,0,1) in einer Paarbasis der beschriebenen Struktur.

Die Gegenlese von II und der vorliegenden neuen Herleitungen steht noch aus. Keine Aussage über θ≥2 oder Rest 2. Die Basispräzisierung aus §1 bleibt für eine spätere Anwendung auf einen beliebigen Nichtpaarbasis-Eingang zu beachten; hier wird das Nebentupel in der Paarbasis behandelt. Kein Schluss auf einen bereits feststehenden exakten Gesamtrang für m14/15.

**Drei Ansatzlinien:** 1. Statt Rohkernregister gemeinsame Normalenrelationen: periodische Fano-Koeffizientenfunktion und voller Normalenspann kontrollieren die mehrfachen Verbräuche. 2. Affine Außenkorrektur plus innerer Zyklus: die fehlenden Einheiten im kleinen Mischrand fallen, ohne Injektivität der gesamten generischen ℰ zu behaupten. 3. Lokale Y-Dimension und reine Affinrelation: der gleichpunktige Fall erzwingt Rechtsverlust ≥2, daraus Kernpreis, Normalenpreis oder ein einziges enges 14er-Slotmodell. Der Auftrag konnte auf diesen Wegen relativ zu den angegebenen Eingängen abgeschlossen werden; weitere Profile wurden nicht aufgenommen.

**Vermutet (zur späteren Architektur, nicht hier ausgeführt):** Die periodische Überlappungsregel N2R könnte mit mehr als zwei gemeinsamen Relationsdimensionen verallgemeinert werden; der einzige Dreierverbrauch ist bereits eine kleine, breitenunabhängige Beweisfigur. Ebenso ist die Gleichpunkt-Reduktion aus lokaler Y-Dimension und Rechtsverlust auf andere Paketanordnungen aussichtsreich. Im Gegensatz zu einer vollständigen Faktorsuche wären die betreffenden Beweisfiguren kurze algebraische Falllemmata für Lean.

## 8. Reproduktion und Offenlegung

Quellen: X3-I `chatgpt-f2-x-drei-satz.md` Blob 1a8524227e2eccee69d4ada84838137261824d50; `antigravity-gegenlesung-x-drei.md` Blob 906176c6889d0bd05fb2430a8ea203d6ebf6ef4f; X3-II `chatgpt-f2-x-drei-zwei.md` Blob c61280ce38ac4bf0914029ff40f7059103f31d20. `gegenlesung-paarzahl.md` (insb. §3.4) zusätzlich im Lesestand geprüft, die Rahmenanschlüsse und IH übernommen. Keine neue Lean-Ausführung. X3-II ist nicht neu vollständig gegengelesen; seine übernommenen Teilschlüsse sind ausdrücklich von der Gegenlesung abhängig.

**Hergeleitet:** sämtliche neuen Aussagen von N2R, Zyklus, physischem Außenvergleich, Gleichpunktrelation und dreiteiliger Gleichpunktrechnung. **Nachgerechnet:** kleine affine Karten, Periodenfunktionen, Normalenräume, Slotzyklus, Außenvertretungen und Arithmetik. Die in §2.3 gezählten Funktionen sind nicht Registerpunkte von Verfahren: nur der binäre Fano-Raum und ein drei­dimensionaler Koeffizientenraum werden iteriert. Allgemeine Koeffizientenraumdimensionen und tatsächliche Verfahren sind durch die Handherleitungen erfasst. Keine Superspannenliste der Breite m.

Prüfarchiv: `chatgpt-f2-x-drei-drei.zip`, Python 3 Standardbibliothek, unabhängige lokale Prüfer (kein fremder Bericht und kein fremdes Register im ZIP). Aufruf `PYTHONSAFEPATH=1 sh run.sh`, POSIX-Shell, genaue Referenzausgabe. Drei eigenständige Gegenproben:
1. f₁-Doppelwertfilter entfernt: affine reine Relation mit nur einem Rechtsverlust.
2. innere globale Direktheit entfernt: drei Slotkorrekturen mit Relation h=261, erste Summe nicht im Vollslot Q.
3. Normalenpreis neun im Vollquotienten fehlt: eine Periodenflächenrelation mit Koeffizient außerhalb der vollen Linie kann bei Rang sieben auftreten.

Die Gegenproben sind absichtlich gelockerte Modelle, niemals als Verfahren behauptet. Keine Profilregister, keine Kappe. Laufzeit siehe Referenzabschluss.

**Vollständiger eigener Referenzlauf:** 1,52 s Wandzeit, Rückgabecode 0. Der Prüfer benötigt nur einen Kern. Alle Referenzen identisch.
