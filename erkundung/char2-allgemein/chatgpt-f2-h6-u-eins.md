Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei u = 1: gemeinsamer Referenzquotient und letzter Fünferraumrest

OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert), 31.12.2026.

| Satz / Ergebnis | Voraussetzungen | Geltungsbereich | Belegart und offene Teile |
|---|---|---|---|
| LQΩ/CQΩ: dieselbe Y- und Ω-Referenz in allen drei Farbgleichungen; korrigierter Kreuzrang | reine Ausrichtung, tatsächliche Defektbasis, K4/Q | beliebige Breite und beliebige Anzahl Referenz-Ω, sofern die Referenzbasis aus wirklichen Produkten besteht | [H], §2 |
| LQΩ/CQΩ auf H6 | geerbte AG-Endrest-Lage, κ₀≤11 | beide Restmuster; bei δ=022 k=1: 84→36, und deren zwei Farbpermutationen | [N], 112 Bildraumblätter in den zwei repräsentativen Farbtypen |
| GΩ/NΩ: gemeinsamer Blockkarten- und lokaler Normalenpreis mit einer Ω-Referenz | G11, N12, E8, Q; ρ′=0, g_c≤1; bei k=1 höchstens ein reiner Kernslot | beide Farbtypen, k=0 und k=1 | [H/N], 1020 Karten, am Ursprung 642 negativ; sämtliche 24 k=1-Karten fallen |
| SΩ: skalare Projektion des gemeinsamen Endtests | Rang-eins-Hyperebene U, LQΩ/GΩ; gemeinsame Inaktivrahmen | 370 der 378 am Ursprung verbliebenen Karten | [H/N], 362 negativ; exakt acht skalare Restkarten |
| **BΩ und JΩ: letzter Rest** | NΩ und SΩ; gemeinsame Gruppen und echte Inaktivkeime | 8 nicht-Rang-eins-Karten sowie 8 skalare Karten; 2900 Inaktivkeime vor Symmetrieabbildung zweier ganzer Formen | [N/H], alle acht nicht-Rang-eins-Karten negativ; 2580 Inaktivkeime am Ursprung negativ; 160 Vertreter der übrigen, 132 in Stufe 1, 28 in Stufe 2 negativ. Kein Deckeltreffer am Ende |
| **H6, (1,1,1), π′=2, θ=2, u=1, letzter Rest vollständig leer** | (IH₁₄) und die ausdrücklich übernommenen Eingänge aus §1 | alle **828** geerbten Masken, beide Muster (0,3,5),(1,3,4) | [H/N] relativ zu den Eingängen; unabhängige Gegenlese dieser Lieferung und der noch nicht abgenommenen Eingänge fehlen |

**Ergebnis [H/N]:** Der im Lagebild für die 70 zuletzt offen gebliebene Zweig hat unter den Auftragsvoraussetzungen keinen Kandidaten mehr. Der Abschluss kommt nicht aus einer Inaktiv-Untergrenze allein. Er benutzt die tatsächliche aktive Auswahl, deren gemeinsame affine Referenzkarte und dann eine eindimensionale Projektion mit gemeinsamen Fano-Orientierungen. Kein vollständiger Koeffizientenzeuge, kein negatives Urteil aus einem Suchabbruch. Insbesondere wird nicht behauptet, die bloße relative Leerheit dieses Zweiges sei bereits ein unabhängig abgenommener oder formal geprüfter Rangwert 70. Für jene Gesamtfolgerung sind auch die Eingänge der übrigen 14.3- und 14.8-Zweige abzunehmen.

**Lesestand [Ü]:** [54663f23a0c4f44d89984956d133a6b2870b6bd0](https://github.com/Justus42/matmul-rank-n2m/commit/54663f23a0c4f44d89984956d133a6b2870b6bd0), erster Commit auf der Hauptlinie mit [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/54663f23a0c4f44d89984956d133a6b2870b6bd0/erkundung/char2-allgemein/auftrag-chatgpt-f2-h6-u-eins.md). Im ersten Elterncommit b899b47bb487b859f5066c52e74bdbe10fe7010b fehlt der Pfad. Nur gelesen; keine Änderung am Repo; kein Lean-Lauf. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Keine unabhängige Gegenlese dieser neuen Lieferung.

## 1. Rahmen [Ü]

Alle nachstehenden Kurzquellen liegen unter erkundung/char2-allgemein/, soweit nicht anders angegeben.

- AG = antigravity-14-3-h6-endrest.md (§§1–3,5) und antigravity-14-3-h6-n-eins.md. Die Eingangsreduktion ist die im Auftrag genannte, nicht eine neue Klassifikation aller H6-Profile. Der vorherige Bericht opus-omega-inaktivseite.md liefert Gegenmodelle A–C für die isolierte Inaktivseite; N6Ω und SLOT werden hier nicht als Ausschluss benutzt.
- OBU = opus-14-3-h6-budget.md §§2–5, ONB = opus-14-3-h6-nichtbinaer.md; H6 = chatgpt-14-3-h6.md §1 (Q), H5NB = chatgpt-14-3-h5-nichtbinaer.md; AG-E = antigravity-14-3-h6-einbettung.md. Insbesondere übernimmt diese Lieferung κ₀≤11 bei ρ′=0 aus dem Auftragsstand (AG-E/AG und der dortigen Kette, AG-E im Lagebild noch Prosa). Auch die Reduktionen auf h=5,n=1, die reine Erzeugung W=X und die KMC/UC1–3-Hebung sind Eingänge. Keine davon wird hier als eigene neue Herleitung oder als lückenlos fremd abgenommen ausgegeben.
- VIII: chatgpt-f2-x-drei-acht.md §2 (LQ8/CQ8), §4 (E8). XI: chatgpt-f2-x-drei-elf.md §§1–3 (T11/G11), XII §1 (N12/S12), XIII §§1–4 (Br13/J13/C13/K13) und XIV §§1–4 (S14/J14) der x.3-Reihe. Diese sind laut Auftrag bis XIV gegengelesen. Ihre bisherigen konkreten Ergebnisse für u=0 werden nicht als Ausschluss bei u=1 aufgefasst; die anpassungsbedürftigen Schritte folgen hier.
- IH₁₄, Lemma S, K4, K6, die Budgetfilter (Q) und Satz P werden ausdrücklich übernommen. Die Argumentation benutzt R₂(14) nicht. Die alten Berichte selber listen Abhängigkeiten von noch nicht gegengelesenen Vorarbeiten auf; der vorliegende Abschluss ist konditional auf die im Auftrag genannten Eingänge.

Notation: A=F₂³, X=F₂¹⁴, E=A⊗X. Ein hypothetischer unabhängiger Produktsatz der Länge 69 spannt R und enthält τ(E). Die Pfadprojektion

    Π((p,q)⊗(x,y)) = (p⊗x, q⊗y, (p+q)⊗(x+y))

hat V=Π(R) von Dimension 27. B=⊕_c B_c ist der reine Pfadraum mit β=25 und direkter Summe B^E=Σ_c B_c in E. B_c ist von den gesättigten, ausgerichteten reinen Gruppenslots W_{cP}={x:P⊗x∈B_c} erzeugt. ρ′=0 bedeutet, dass auch innerhalb jeder Farbe alle Punkttensor-Gruppen direkt sind. Die Rechtslücken g_c=β_c−dim Σ_P W_{cP} liegen im übertragenen Rest je in {0,1}. Präzisierung: Das folgt NICHT aus ρ′=0 allein. In AG2 §6.2 (antigravity-14-3-h6-u-eins-zwei-rest.md) bezeichnet rcls im Quellcode die obere Relationsklasse aus Σ⌊g_c/2⌋; mnew=1 bedeutet nur noch rcls=0. Die anderen Budgetklassen werden mit ihren schwächeren Aktivschranken ausgeschlossen. Genau diesen geerbten Budgetabschluss benutzt feed_u1_n1.py, wenn Lücken ≥2 ausgelassen werden. In θ=2 gibt es nach Q nur die rcls=0- oder 1-Budgetklasse (direkte Rechnung budgetgap.py/ref/budgetgap.txt; größte einzelne Lücke 3 und höchstens eine Lücke ≥2), sodass der geerbte Ausschluss der oberen Klasse 1 über die schwächere Aktivgrenze auch tatsächliches ρ′=0 mit einer großen Lücke erfasst. Diese Abhängigkeit ist wesentlich. D=V/B ist zweidimensional. Genau eine aktive Y (Label 1) und eine ausgewählte Ω (Label 2) bilden eine Defektbasis; 18 Ω einschließlich dieser Referenz, also 17 korrigierte Ω-Kreuze. Die übrigen 50 Produkte bilden die Paarbasis. κ₀≤11 inaktive Ω; damit mindestens sieben aktive Ω **einschließlich der Referenz**.

K_c=ker(D→D_c/B_c), δ_c=dim D/K_c; θ=2 heißt hier δ∈Perm(022,112). Ein aktiver Schlüssel (p,q;b) mit b∈{1,2,3} hat p,q verschieden und nichtnull, und nach K6 höchstens zwei unabhängige aktive Labels je linkem Rahmen. Für Label 0 (inaktiv) werden alle tatsächlich möglichen inaktiven Rechte weiterhin zugelassen, nicht nur eine unverbundene Palette.

Die gemeinsame generische Auswertung ℰ:X→A_F⊗M hat hier binären Koeffizientenspann N von Dimension h=5. Wir schreiben C=F₂⁵ für die normierten Koeffizientenkoordinaten, U=ℰ(X)⊂A⊗C, k=dim₂ kerℰ∈{0,1}, M_P={v:P⊗v∈U}. (Das k des Berichts ist die Kerndimension der Auswertung, nicht die Ersparnis des Ranges.) Es bleiben die beiden Muster (k,v,dim U_C)=(0,3,5),(1,3,4) in AGs Notation. Dort bezeichnet U_C die Einschränkung auf den sichtbaren Zweierkern (hier C_vis=⟨1,2⟩ in den Bitkoordinaten), nicht den ganzen Fünferraum C.

## 2. Ansatz 1: LQΩ und CQΩ – die wirkliche Referenzkorrektur [H]

### 2.1 Quotient der reinen Bilder

Für jede Farbe c sei P_c=(p,q,p+q)_c und u_c=(ℰx,ℰy,ℰ(x+y))_c. Für Referenzen i=1,2 (Y und Ω) seien P_ic deren linke Werte und u_ic deren ausgewertete Rechte; bei linker Nullfarbe wird der jeweilige Pfad null gesetzt. Der Labelvektor b hat zwei Bits b_i. Aus der Definition von D folgt physisch für jedes aktive Produkt

    P_c⊗u_c + Σ_i b_i P_ic⊗u_ic ∈ (id⊗ℰ)B_c.       (LQΩ)

Die rechte Seite liegt in S_U=Σ_P P⊗P⊗M_P⊂A⊗U. Anders als bei zwei Y müssen beide Nichtnull-Referenzbits auch in einer Farbe mit δ_c=0 auf den **wirklichen Ω-Pfad** angewandt werden: die Bezeichnung als lokale Nullklasse bedeutet, dass er rein ist, nicht, dass er verschwindet. Die labelkorrigierte Gleichung gilt global in D, bevor auf die lokale Klasse D/K_c übergegangen wird.

Nach KV aus AG haben die Rechten eines festen aktiven Schlüssels mit Keilvektor N_b die Form

    u₀=p⊗ν+ε₀N_b, u₁=q⊗ν+ε₁N_b,
    u₂=(p+q)⊗ν+ε₂N_b.

Zwei erlaubte Vertreter unterscheiden sich in p⊗μ,q⊗μ mit μ∈M_p∩M_q und entsprechend im dritten Slot. Die Y-Referenz verschiebt sich an jedem sichtbaren Punkt P um P⊗ζ. Auch für die Ω-Referenz gilt genau dieselbe gemeinsame ν-Verschiebung wie für einen anderen Ω-Schlüssel. Folglich ändert sich die linke Seite von LQΩ bei jeder erlaubten Wahl nur um Elemente von S_U. Eine einzige beliebige Wahl jeder Referenz und jedes Schlüssels entscheidet daher die notwendige Mitgliedschaft in S_U. Es werden keine unabhängigen ν pro Farbe benutzt.

### 2.2 Korrigierter Ausgangsrang

Schreibe ψ((p,q),(x,y))=q⊗(x+y); dies ist die Kreuzauswertung auf τ(E), dort die Identität. Nach Abzug der beiden wirklichen Referenzen setze

    e_b = q⊗u₂ + b₁ ψ(Y) + b₂ ψ(Ω_ref).

Der Ω-Referenzschlüssel selbst hat e_b=0. Die 17 übrigen korrigierten Ω-Kreuze, gemeinsam mit B^E, spannen E: modulo Paarbasis und Referenzen hat man zuerst die 2-dimensionalen Pfadklassen entfernt, und der Rest (Dimension 17) ist der Ausgabekern modulo B^E. In Farbe c kann dieselbe Kreuzabbildung durch die Richtung Q_c=(q,p,q)_c mit Recht u_c berechnet werden; Differenzen der so gewählten Ausgabedarstellungen sind die jeweiligen korrigierten reinen Pfade.

Für Inaktive gilt u₀=p⊗μ, u₁=q⊗μ, u₂=(p+q)⊗μ; modulo S_U genügt die Kreuzklasse q⊗p⊗μ. Setze I_max als Spann sämtlicher dieser Vektoren mit μ∈M_p∩M_q. Bei Variation von ν eines Schlüssels und seiner Referenzen ändert sich e_b nur um S_U+I_max. Folglich notwendig

    A⊗U = S_U + I_max + span{e_b : b besteht LQΩ}.      (CQΩ)

Hier ist I_max absichtlich eine Obermenge, keine als tatsächlich ausgewählt ausgegebene Inaktivmenge. LQΩ/CQΩ sind der x.3-VIII-Transfer; sie benötigen die Defektbasis aus Produkten, nicht die Spezialannahme zweier Y.

### 2.2a Normalenüberdeckung auch mit Ω-Referenz [H]

Der alte Normalenfilter in AGs Hebung ist hier tatsächlich noch notwendig. Für Ω gilt q∧ℰ(x) = (q∧p)⊗ν + ε₀ w₁(b), da q∧N_b = w₁(b) im skalaren Keilmodell. Der zweite Term ist linear in den zwei Defektbits. Für Y mit linker Nullfarbe 1 ist q=0 und w₁=0; bei Nullfarbe 2 ist p=q und w₀=w₁; bei Nullfarbe 0 ist p=0 und die Summe der beiden sichtbaren Keile liefert (ε₁+ε₂)w₁=ε₀w₁. In allen drei Fällen ist also q∧ℰ(x)=ε₀w₁(b). Die reinen Paare liefern Keilnull. In jeder Ausgabedarstellung mit Pfadnull (also Labelsumme null) heben sich sämtliche label-linearen Terme auf. Weil τ(E)⊂R und ℰ surjektiv auf U ist, erzeugen die tatsächlichen Ω-Normalen (q∧p)⊗ν ganz A∧U. Es dürfen daher sowohl der Rangtest A∧U≤18 als auch die maximal gelockerte gemeinsame Normalenüberdeckung aus AG mitgeführt werden. Hier wird die Ω-Referenz mitgezählt und ihr Keilterm nicht wie ein Inaktiver auf null gesetzt.

### 2.3 Rechnung [N]

lift.cpp ist der AG-Bildraumheber mit derselben KMC/UC- und Satz-P-Reduktion. Er zählt hier ausschließlich die zwei Restmuster vollständig (kein max_exam-Deckel), führt mindestens sieben Aktive mit, und wendet LQΩ/CQΩ vor dem alten maximalen Brent-Spann an. Seine U-Aufzählung und Symmetriereduktion über U_C,S_L/Scherungen werden aus AG übernommen.

| Repräsentativer δ-Typ | alte Masken mit k=0 | alte Masken mit k=1 | nach LQΩ/CQΩ k=0 | nach LQΩ/CQΩ k=1 | alle erzeugten U-Blätter mit maximaler Schlüsselmaske |
|---|---:|---:|---:|---:|---:|
|022|84|84|84|36|76 (56 k=0, 20 k=1)|
|112|192|144|192|144|36 (30 k=0, 6 k=1)|

Die Maskenzahlen sind nicht additiv über die beiden k-Muster. Alle 828 verschiedenen geerbten Masken = 3·84+3·192. Der Mutant ohne LQΩ/CQΩ lässt im ersten Typ erneut 84 statt 36 für k=1 durch. Die 112 ausgegebenen Bildraumblätter (W-Zeilen in lift022/lift112.txt) umfassen sämtliche durchlaufenen bestandenen Hebungen; ein positives Blatt ist noch kein Modell. Insbesondere erfolgt keine frühzeitige Abbruchsuche nach dem ersten Bestehen.

## 3. Ansatz 2: GΩ, NΩ – gemeinsame affine Karten, dann wirkliche Slotoptionen [H/N]

### 3.1 Gemeinsame Ortskarten mit der Ω-Referenz

Für eine konkret ausgewählte Menge aktiver Schlüssel (sieben oder mehr, Referenz eingeschlossen) seien W_c=Σ_P W_{cP} und Ŵ_c der rechte Spann von D_c. Das Klassenbudget aus H6/Q lautet mit genau 17 korrigierten Kreuzen

    j_c = [Y in Farbe c unsichtbar],
    t_c = dim Ŵ_c/W_c,
    σ_c = 2β_c−3g_c+3t_c+j_c−17 ≥ 0.                  (QΩ)

Beide Referenzpfade werden als tatsächliche Vertreter übernommen. Jede lokale Klasse λ∈D/K_c hat eine lineare transversale Karte T_c:D/K_c→A⊗(Ŵ_c/W_c). Wenn λ an P ein einfacher Vertreter ist, liegt dessen Bild in P⊗(Ŵ_c/W_c). Die Bilder aller tatsächlich vorkommenden Klassen erzeugen im rechten Faktor den ganzen t_c-Raum. Da die zwei Referenzen einfache Pfade sind, ist t_c≤δ_c≤2. Die Menge der möglichen Karten T_c ist daher bereits eine kleine lineare Menge (Bilder von höchstens zwei lokalen Basiswerten in A⊗F₂^{t_c}). Wir zählen **alle** solchen Karten, mit den tatsächlichen Ortsbedingungen einschließlich ihrer Summen am selben Punkt. N_c=ker T_c; kein künstlicher Zwang, nur wiederholte Einzellabel könnten im Kern liegen.

Für t_c=0 sind alle Klassen in N_c. In g_c=0 hat der physische Rechtsspann W_c direkte Einpunktblöcke. In g_c=1 hat die Summenabbildung der physischen Einpunktgruppen genau eine Relation, repräsentiert nach Wahl je eines Generators an einem Träger S⊂{1,…,7}, |S|≥3 (kein Zweiträger wegen f₁≤1). Der Block ist F₂^{|S|−1}, Rechte e_i und ihre Summe; im Quotienten (A⊗W_c)/B_c besitzt ein Label genau eine gemeinsame Karte auf diesen Block und auf die Einpunktkomplemente. Die Karten müssen für jedes Vorkommen am Punkt P in der Klasse von P⊗W_c liegen. Liegt ein Label in allen trivialen Blockkarten im Kern, muss es im Relationsblock getrennt werden: die lokale Defektklasse ist injektiv. Dies ist genau GL10/G11, ohne die alte Beschränkung auf zwei Y.

Für die Symbole verwende ich je zwei sichtbare Y-Verschiebungen und eine einzige ν-Variable je gewähltem Aktivrahmen, **einschließlich der Ω-Referenz**. In jeder Farbe wird das physische Relationswort durch Σ_P P⊗μ_P=0 im Auswertungsbild repräsentiert. Für jede nichttransversale Klasse am Punkt P entsteht eine einzige lineare Gleichung für den ganzen Vertreter aus den blockweisen Karten; die Einpunkt-Komponenten erzeugen die notwendigen Unterräume F_{cP}. Gleiche Label und gleiche Orte liefern ferner die tatsächlichen Differenzen, die rein sein müssen. Im transversalen Fall werden identische Nebenklassen am selben Punkt mit einer gemeinsamen tatsächlichen Referenz abgezogen; der Rest liegt wieder in N_c. Andersgeartete transversale Fälle würde der Prüfer als offen (unsupported) stehen lassen. Im vorliegenden Eingang entsteht kein solcher Rest.

Bei k=0 sind alle μ_P der physisch ausgewählten Relation nichtnull. Bei k=1 darf höchstens einer von ihnen zu null projizieren: sonst enthielten zwei verschiedene reine Gruppenslots denselben nichtnulligen rechten Kernvektor. Die beiden physischen reinen Punkttensoren sind unabhängig (ρ′=0 und direkte Farben) und lägen im Schnitt über einer rechten Geraden, im Widerspruch zu f₁≤1. Aus demselben Grund kann in der gesamten reinen Gruppensumme höchstens ein Slot einen physischen Kernvektor enthalten. Insbesondere liegt die Summe der Dimensionen der wirklichen Bildslots H_{cP}=M_{cP} je Farbe in {β_c,β_c−1} bei k=1; bei k=0 genau β_c. Dies begründet den hier gegenüber XIII ergänzten k=1-Optionsfall.

### 3.2 Lokale Normalen und der gemeinsame Ausgangsspann

Wie N12, aber mit den 17 nach beiden Referenzen korrigierten Spalten: Jedes tatsächliche H_{cP} enthält F_{cP} und liegt in M_P. Die physische Zerlegung von W_c in Einpunktkomplemente und gegebenenfalls den Relationsblock induziert eine surjektive lineare Projektion des Klassenraums auf

    D_c^* = ⊕_{P≠0} (A/⟨P⟩)⊗(H_{cP}/⟨μ_P⟩)
            ⊕ F₂^{j_c}.                                (NΩ)

Die transversalen Teile und der Relationsblock werden verworfen. Bei k=1 wird auch der Auswertungskern wegprojiziert; keine Injektivität vorausgesetzt. Die Kodimension des Bildes der 17 Spalten in D_c^* ist deshalb höchstens σ_c. Dies folgt direkt aus der Dimensionsformel im Klassenbudget QΩ: Der physische Klassenraum (A⊗Ŵ_c)/B_c plus j_c Bits hat Dimension 17+σ_c; die 17 korrigierten Spalten erzeugen darin mindestens Rang 17, weil ihre Bilder in E/B^E den ganzen 17-Raum spannen.

Die aktiven Blockvektoren werden in allen drei Farben mit denselben beiden Referenzen subtrahiert; die inaktiven Rahmen liefern in Farbe c am Punkt P_c die Richtung Q_c⊗v, mit *demselben* v in allen drei H_{cP_c}. Ein unsichtbares Y-Referenzbit ist genau b₁, nicht ein freier Parameter. Eine Ω-Referenz hat keine unsichtbare linke Farbe, auch wenn ihre lokale Defektklasse null ist. Dies liefert sämtliche N12/S12-Ranggrenzen und K13-Aktivkernbedingungen wie bisher. Alle Optionslisten bestehen aus Unterräumen von F₂⁵ (374 Stück insgesamt).

Zwei weitere übertragene Preise:

1. E8: Am Punkt ist die Bildüberlappung o_P≤k; Σ_P o_P+dim∩_P Σ_c H_{cP} ≤3k. Bei k=1 sind die Punkte mit positiver Überlappung unabhängig. Das folgt wie E8 aus dem gemeinsamen physischen Kern-Schnitt und der einen Relation der sieben Quadrate P⊗P; tatsächlich dürfen im wirklichen Schnitt zusätzliche Kernvektoren auftreten. Eine untere Wahl, deren Rechtssummendefekt in Farbe c bereits g_c+k übersteigt, fällt ebenfalls. Physische Lifte von unabhängigen Bildvektoren innerhalb der einzelnen Gruppen sind in der direkten Gruppensumme unabhängig.
2. C13: dim(B^E_{≠c}∩(A⊗Ŵ_c))≤σ_c, da E durch B^E, A⊗Ŵ_c und höchstens j_c unsichtbare Referenzkreuzwerte erzeugt wird. Im Bildraumtest für k=1 wird diese Schranke ausschließlich mit einer zusätzlichen Sicherheitstoleranz 3k benutzt (Rangverlust von id⊗ℰ höchstens 3k). Bei k=0 gilt sie exakt. Die Dreifach-Direktheit der Bildslots, der strikte J13-DP und der unabhängige Aktivrang werden **nur** bei k=0 verlangt.

Br13: Aus jeder noch möglichen Slotoption entsteht eine obere Menge V_{cP} (Vereinigung, nicht vermeintlicher linearer Raum). Die reinen Quadrate und möglichen Inaktivkreuze liegen in

    D_max = span{P⊗P⊗v : v∈V_{cP}}
           + span{q⊗p⊗v : v∈V_{0p}∩V_{1q}∩V_{2,p+q}}.

Modulo D_max haben die aktiven korrigierten Kreuzspalten affine Funktionen des gemeinsamen Parameterraums. Ihr Rang bei einer gemeinsamen Auswertung ist höchstens sowohl der Rang der vektorwertigen affinen Funktionen als auch der Spannrang aller ihrer Koeffizienten. Also muss dim D_max+min(r_f,r_v)≥3dim U sein. Dieser Satz ist im k=1-Fall ebenso gültig wie im injektiven Fall. Nur die zusätzliche Forderung der Unabhängigkeit aller tatsächlich ausgewählten Aktiven modulo den schon erzwungenen reinen Bildern setzt k=0 voraus.

### 3.3 Ausführung [N]

makecards.py zählt für jedes W-Blatt sämtliche Teilmengen der gültigen Aktiven mit Referenz, alle β-Aufteilungen, g_c=0/1, alle lokalen transversalen Karten (t≤δ_c) und die Träger/Karten des Relationsblocks. Keine drei unabhängigen Ortskarten; die Gleichungssysteme enthalten dieselben wirklichen Referenz- und Schlüsselverschiebungen. Die freien Variablen werden durch lineare Elimination komprimiert; ggf. bleiben auch freie μ-Koeffizienten. Im Rest gilt t≤1 und die implementierte transversale Dekodierung greift überall.

| Zahl | Bedeutung |
|---:|---|
|112|Bildraumblätter aus §2|
|434|zulässige Schlüsselteilmengen vor Budgets (einschließlich der Referenz)|
|2028|gemeinsame Blockkartenversuche|
|1008|wegen zu vieler identisch nuller Relationskoeffizienten negativ|
|1020|übrige symbolische Karten (24 mit k=1 und 996 mit k=0); keine unsupported oder zu vielen freien Bits|
|642|negative Wurzeltests nach NΩ, Br13, C13 bzw. im injektiven Fall zusätzlich J13/K13|
|378|Wurzelreste, sämtlich k=0 (alle 24 k=1-Karten negativ)|

Die IDs der W-Blätter sind Indizes der lexikographisch sortierten W-Zeilen beider Repräsentativtypen, keine IDs des gesamten alten Registers. Die Kartennummern sind im Prüfer getrennt. Sämtliche Blätter des δ=112-Typs sind spätestens hier negativ. Die 1020 Karten werden durch das Skript erneut erzeugt und über SHA256-Liste byteweise kontrolliert.

## 4. Ansatz 3: SΩ und JΩ – ein skalarer Kanal, dann gemeinsame reale Inaktive [H/N]

### 4.1 Eine Rang-eins-Hyperebene

Bei 370 der 378 Wurzelkarten ist U eine Hyperebene mit Rang-eins-Normale. Schreibe

    J = ∩_P M_P = ker η (dim J=4),
    L₀ = ker α ⊂ A (dim L₀=2),
    U = (A⊗J) + L₀⊗⟨e⟩, η(e)=1.

Daher M_P=J außerhalb L₀ und C auf der binären Geraden L₀. Sei E_c die Menge der Punkte von L₀ mit η(H_{cP})≠0. Je relationsfreier Stelle oder Stelle mit η(μ_P)=0 induziert η eine surjektive Abbildung des lokalen Quotienten in NΩ auf A/⟨P⟩, sofern P∈E_c. Falls η(μ_P)≠0, wird die ganze betreffende Stelle stattdessen verworfen. Damit umgehen wir den unzulässigen Schluss, η müsse einfach auf H/⟨μ_P⟩ absteigen. Sei E'_c die nach diesem Verwerfen verbleibende Menge.

Ein tatsächlicher Inaktiver mit η(v)=1 benutzt in allen drei Farben verschiedene Punkte auf L₀, also einen der sechs geordneten Rahmen (p,q,p+q) der Geraden. Ist η(v)=0, liefert er im skalaren Quotienten nichts. Mit der Menge S der tatsächlich benutzten Rahmen mit mindestens einem solchen Inaktiven ergibt sich notwendig:

    (SΩ.1) (p,q)∈S ⇒ p∈E₀, q∈E₁, p+q∈E₂;
    (SΩ.2) rank( proj_η der korrigierten Aktiven,
                   standardisierte Inaktivspalten für S,
                   mit den tatsächlichen unsichtbaren Bits )
             ≥ 2|E'_c|+j_c−σ_c    für jede Farbe c.

Wichtig: Ein Rahmen in S liefert an seinen drei Punkten nur die je eine Richtung L₀/⟨P⟩, nicht zwei unabhängig wählbare Richtungen. Die Beiträge in den drei Farben sind dieselben tatsächlichen Inaktiven.

Zusätzlich projizieren wir den globalen Ausgangsraum auf A⊗L₀ durch id⊗id⊗η. Die reinen Quadrate werden entweder null oder P⊗P; skalare Inaktive geben q⊗p für (p,q)∈S. Die Aktiven geben ihre wirklich korrigierten φ_η(e_b). Es gilt somit

    rank(P⊗P, P in ∪_c E_c;
         q⊗p, (p,q) in S;
         φ_η(e_b), b aktiv korrigiert) = 6.          (SΩ.3)

Dies ist ein zweiter, globaler Rangtest neben den drei lokalen Preisen. Man darf S zunächst als die gesamte mit SΩ.1 kompatible Rahmenmenge wählen, weil das beide Ränge nur erhöht. Für eine tatsächliche Ergänzung muss dagegen irgendeine Teilmenge die vier Rangbedingungen gleichzeitig erfüllen. Die Wahl der E_c beschränkt sich auf drei 3-Bit-Masken und muss alle durch die gemeinsamen affinen F_{cP} erzwungenen skalaren Stützen enthalten.

### 4.2 Resultat [N]

Die 370 Rang-eins-Karten haben im Raum ihrer *gesamten* skalaren affinen Funktionen nur null oder eine freie Dimension (294 konstante, 76 eindimensionale Karten). scalar.py wertet sämtliche dieser Funktionswerte exakt aus, nicht beispielhafte Parameterpunkte. 362 Karten fallen schon mit maximaler zulässiger Rahmenmenge. Acht bestehen die Lockerung. audit_scalar.py verwendet unabhängig davon zwei Annullatoren je P und baut die tatsächlichen binären Span-Mengen durch XOR-Abschluss auf; es erhält exakt dasselbe Ergebnis 362/8, ohne dieselbe Rangroutine zu benutzen.

Die acht anderen Wurzelkarten (IDs 100,101,102,103,106,107,108,109 mit jeweils einer Karte) haben Rang-drei-Normale. Hier reicht eine sehr kleine gekoppelte Slotverzweigung (BΩ): alle acht Bäume mit je 18 Knoten und 12 negativen Endknoten; am Ende keine gedeckelte Zeile. Keine Skalarhypothese auf diese acht Karten übertragen.

Für die acht skalaren Restkarten sind die skalaren Funktionen konstant; daher zählt patterns.py alle E_c-Masken und die sechs Rahmen exakt aus. Jede echte Lösung muss eine inklusionsminimale Rahmenmenge enthalten, die SΩ.1–3 erfüllt. Es genügt, je Mindestmenge zu verzweigen; weitere tatsächliche Inaktive bleiben zulässig. Zusammen 16 E-Masken mit 40 Mindestmengen.

### 4.3 JΩ: Erzwungene wirkliche Inaktivkeime

Für jeden Rahmen einer solchen Mindestmenge muss *mindestens ein* Inaktiver mit η(v)=1 tatsächlich existieren. Wähle je Rahmen ein wirkliches v=e+j, j∈J (16 Möglichkeiten). Bei drei erzwungenen Rahmen sind das 16³, bei vier 16⁴. Diese v werden allen drei benötigten H-Slots als untere Vektoren hinzugefügt; nicht etwa den drei Farben getrennt zufällige Koeffizienten.

Die Unterraumgruppe, die C_vis=⟨1,2⟩ punktweise festhält, J auf J abbildet und ein gewähltes Komplement von J festhält, hat auf den acht Karten 1344 Elemente. gauge.py vergleicht **alle 1344 Abbildungen** mit dem gesamten (nicht nur einzelnen) affinen Kartenbild: Konstante und alle 36 unabhängigen Parameterrichtungen zugleich auf 525 Koeffizientenvektoren. In allen acht Fällen ist das affine Bild invariant. seeds.py zählt die Tupelbahnen exhaustiv und kontrolliert disjunkte Überdeckung aller 16^d Tupel. Für Mindestmengen mit d=2,3,4 entstehen jeweils 11,51,306 Bahnen. In einem tieferen Baum werden nur die Automorphismen benutzt, welche ausgewählte Keimwerte punktweise sowie fixierte Slotoptionen und gegebenenfalls μ-Werte festhalten; kein unabhängig pro Farbe gewählter Basiswechsel.

| Karten | Keimbahnen vor Wurzeltest | Wurzel-positive |
|---|---:|---:|
|104_76, 105_76, 110_0, 111_0|je 714|je 76|
|104_77, 105_77, 110_74, 111_74|je 11|je 4|
|gesamt|2900|320|

Der neue Keimtest erzwingt nicht nur, dass eine skalare Orientierung in der Palette vorkommt. Jede der drei zugehörigen Slotlisten muss ein gemeinsames *konkretes* e-Koeffizientenelement unterstützen. Die Optionen werden unter Beachtung der gewählten E-Masken, erzwungenen Keime, affinen Gleichungen und der NΩ/Br13/J13/C13-Bedingungen weiter reduziert.

Die beiden gesamten Bildraumblätter 110 und 111 sind äquivalent zu 104 bzw. 105. Konkret: Vertausche Farben 1 und 2 durch (p,q)↦(p,p+q), (x,y)↦(x,x+y); anschließend die linke Fano-Transformation (0,1,2,3,4,5,6,7)↦(0,1,2,3,6,7,4,5) und die Koeffiziententransformation (0,1,2,3)↦(0,1,3,2) auf C_vis, die restlichen drei Koordinaten fest. equiv.py vergleicht den ganzen U-Raum, Y-Referenz sowie alle Schlüssel und ihre **vollen gemeinsamen affinen Fasern** (inklusive der Ω-Referenzmarke), nicht bloß eine Typzahl. Die Wirkung erhält die Pfadgleichungen, Direktheit, die drei wirklichen Farbplätze und die Ausgabe; die simultane invertierbare innere Transformation über F₂ erhält τ(E) (alternierende Zweiermatrix, Determinante 1). Deshalb genügt der vollständige Ausschluss der Blätter 104 und 105. Das schließt die entsprechenden äquivalenten Blätter 110/111 als ganze Probleme, nicht aufgrund einer angenommenen Gleichheit der Zahl ihrer Karten.

Es bleiben somit 160 Keimbaum-Vertreter aus 104/105. Die erste Stufe (Knotendeckel 400, Tiefe 21) schließt 132 vollständig; die 28 Deckeltreffer werden *alle* konservativ weitergereicht. Die zweite Stufe führt eine zusätzliche notwendige Symbolbedingung ein und verwendet eine andere Verzweigungsordnung:

**LPΩ [H].** Im verbleibenden δ=022-Fall sind die beiden Referenzklassen in jeder der Farben 1 und 2 unabhängig modulo dem tatsächlichen B_c. Schreibe die affine Funktion des jeweiligen Referenzpfades P_ic⊗u_ic in denselben Parametern wie sämtliche erzwungenen reinen Gruppengeneratoren. Modulo dem schon sicher enthaltenen konstanten B′_c dürfen die beiden Referenzfunktionen im Raum der vektorwertigen affinen Funktionen nicht von diesen reinen Funktionen abhängig sein. Andernfalls gilt dieselbe nichttriviale Labelrelation bei jeder gemeinsamen Auswertung; dies widerspricht der Unabhängigkeit im tatsächlichen D_c/B_c. LPΩ ist ausschließlich im injektiven 022-Rest benutzt. Die Verzweigungsordnung bevorzugt Slots mit variablen erzwungenen Koeffizienten, sie hat keine mathematische Ausschlusswirkung.

Mit Knotendeckel 1500 enden alle 28 zweiten Bäume negativ; kein Deckel, kein positives exaktes Blatt. Die Ausgaben pro Ast stehen in ref/trees400.txt und ref/trees1500.txt. Die acht Rang-drei-Bäume benötigen zusammen 144 Knoten; die erste Keimstufe 23.081 Knoten einschließlich der 28 Deckel, die zweite 15.707 Knoten (größter vollständiger Baum 1236). Die negative Entscheidung fällt jeweils vor einem vollständigen Parameterblatt. Der Endtest für einen eventuellen vollständigen Zeugen dient nur der Sicherheit und wurde in keinem dieser Bäume als positives oder negatives Zeugnis gebraucht. Der letzte Fünferraumabschluss braucht also keine Enumeration der 11 inaktiven physischen Rechtenpaare in Breite 14. Er reduziert sie auf 21 kleine Slots, eine skalare Gerade und bis zu vier wirkliche e-Keime. Die Vergleichstafel ist:

| Stufe | Eingänge | negativer Ausgang | tatsächlich weiterer Rest |
|---|---:|---:|---:|
|gemeinsame Karten am Ursprung|1020|642|378|
|skalare Projektion der Rang-eins-Karten|370|362|8|
|nicht-Rang-eins-Bäume|8|8|0|
|Keimbahnen der acht skalaren Karten|2900|2580|320|
|Äquivalenz der ganzen Blätter|320|—|160 Vertreter|
|erster Slotbaum|160|132|28 (Deckel)|
|zweiter Slotbaum|28|28|0|

## 5. Vollständigkeit der Markierungen und Gegenproben [N]

- Die Original-Zuführung feed_u1_n1.py und ihre fünf Abhängigkeiten sind dem gepinnten Lesestand entnommen. Die Eingabedateien in inputs/ sind byteweise Referenzen; 108 Masken für jeden der Typen 022/202/220, 360 für jeden 112/121/211, nach der geerbten Bildraumreduktion die 84/192 Masken. audit_masks.py bildet die GL₃-Bahnen unabhängig nach; für 022 sind die Größen 12,12,12,24,24,24. Für 112 sind es 18 Bahnen (siehe ref/maskaudit.txt). Zusätzlich kontrolliert es innerhalb jeder ursprünglichen Bahn dieselben K- und Budgetprofile; die Farbsymmetrie wird anhand der vollständigen Schlüssel- und Referenzdaten samt Budgetprofilen und Keilfasern (bis auf gemeinsame Verschiebung) geprüft, nicht nur anhand der Anzahl von Masken. Damit sind die beiden Repräsentativtypen ausreichend. Das ist keine neue Vollständigkeitsbehauptung über die vorgelagerte H6-Reduktion.
- Gegenprobe 1: Der absichtlich gelockerte LQΩ/CQΩ-Test (mode 0) ergibt wieder 84 statt 36 k=1-Masken im 022-Typ. Der neue Filter ist also nicht bloß eine Neuordnung der alten Rechnung.
- Gegenprobe 2: Der tatsächliche binäre 79er wird aus pappus79.json (ursprünglich PappusBinary16.lean) geladen. Alle 192 Brent-Koeffizienten werden exakt aus den drei Faktormatrizen berechnet. An 136 skalaren Funktionalen in jeder der drei Farben, insgesamt 408 Rangpreisen, wird die allgemeine Projektion des Normalenpreises nachgerechnet. Dabei wird der 79er nicht fälschlich als H6-Modell behandelt. Er ist eine echte Positivprobe für die allgemeine Quotientenrangbedingung.
- Gegenprobe 3: 1500 zufällige exakte Pfaddifferenzen und 500 korrigierte Kreuzdifferenzen erfüllen die Vertreterinvarianz in §2. Bei 326 der zufälligen Proben ist ein weggelassener Ω-Korrekturterm nichtnull modulo dem Quadratraum. Der absichtlich falsche Schluss, η steige auch bei η(μ)≠0 nach H/⟨μ⟩ ab, wird schon durch 0 und μ als dieselbe Klasse widerlegt; im hiesigen Test wird diese ganze Stelle verworfen.
- Der abschließende Prüfbaum trifft keinen Deckel; die 28 vorherigen Deckel sind keine Negativzertifikate, sondern vollständig durch die zweite Stufe ersetzt. Sämtliche Referenzausgaben sind deterministisch, ohne Zeiten.

## 6. Reproduktion und Schluss

ZIP mit POSIX-run.sh, eigenem Code, den nötigen unveränderten Eingangsprogrammen (Herkunft SOURCES.md), gepinnten Eingabereferenzen, .txt-Ausgaben und SHA256SUMS. Kein Netzwerk nötig. Der Lauf erzeugt die sechsfache Eingabe, die beiden repräsentativen U-Listen, alle 1020 Karten, die Wurzeltests, die skalaren und nichtskalaren Reste, die Inaktivkeime und beide Baumstufen neu. Höchstens zwei gleichzeitige Worker; Python3-Standardbibliothek sowie g++ für C++17/20. Alle Dateien werden byteweise verglichen. **Vollreplay: 9 min 15,534 s Wandzeit (13 min 53,542 s Benutzer-CPU, 8,749 s Systemzeit), Rückgabecode 0. Ende: all checks OK**. Kein Lean ausgeführt. Die ergänzende Budgetkontrolle budgetgap.py wurde als separater Kleintest mit PYTHONSAFEPATH=1 ausgeführt; ihre Textreferenz liegt ebenfalls bei.

[H] Relativ zur Aufgabenlage sind alle 828 Masken leer. Im Hinblick auf die gesamte 70 bleibt die unabhängige Gegenlese dieser Herleitung, der Eingänge von AG-E/OBU/ONB und der übrigen bedingten 14.8-Kette erforderlich. Der Prüfweg hat die isolierte Inaktiv-Untergrenze nicht hergeleitet und benötigt sie auch nicht. Kein Gegenmodell gefunden.

[V] Für den Lean-Weg würde ich bevorzugt zuerst LQΩ/CQΩ und NΩ (Referenzklassensystem mit beliebig vielen wirklichen Referenzprodukten) formalisieren. Die eigentliche neue Fünferraum-Rechnung reduziert sich dann auf die gemeinsamen Karten, den skalaren Rangpreis SΩ und eine kleine Folge expliziter Keim-/Slotzertifikate. Insbesondere die 362 skalaren Negativen können als endlicher Kleintest ersetzt werden; dafür ist kein formalisiertes Faktorlistenregister mit unabhängigen Fano-Farben nötig. Eine generische Lean-Fassung des Preisarguments kann später auch die Ω-Referenztypen am 44/9-Rand bedienen; diese Übertragung ist hier nicht als weitere Resultataussage ausgeführt.

Für die Fremdgegenlese empfehle ich insbesondere vier Stellen: (i) §2.2 den Wechsel von 18 Ω auf 17 korrigierte Ausgabevektoren, (ii) §3.1/3.2 den einzelnen Kernslot aus f₁ und den Sicherheitszuschlag 3k bei C13, (iii) §4.1 die Behandlung von η(μ_P)≠0 und die unsichtbaren Bits, (iv) §4.3 die Äquivalenz der ganzen Blätter, die gemeinsame affine Gruppenwirkung und LPΩ. Den alten AG-Maximalspann allein nochmals laufen zu lassen genügt nicht als Gegenlese dieser vier neuen Anschlüsse.
