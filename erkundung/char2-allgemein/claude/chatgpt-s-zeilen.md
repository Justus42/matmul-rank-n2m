Außerhalb der Stufen, ungeprüft, kein Status.

# S-1 — Zeilenfassung: zwei generische linke Zeilen bei festem Scherwert

Lesestand: `Justus42/matmul-rank-n2m`, `main`, Commit `a8bf282c6adde739b29b7a9adb5c4d531b5199a2`.

## 0. Urteil

**hergeleitet (Prosa)** — Der Ausschluss des Bigrads (1,1) lässt sich mittels (EV) auf sämtliche Bigrade (1,b) und (a,1) ausdehnen; bei Grad 2 in einer Variablengruppe erzwingt (EV) in Charakteristik 2 darüber hinaus die Teilbarkeit durch das Quadrat der betreffenden Zeilenform. **offen** — Schon der Bigrad (2,2) reduziert sich aber auf eine neue, genau formulierbare Quartik-Bedingung, für deren Ausschluss weder die Koeffizientenrechnung mit (EV) noch die vorliegende Normalenidentität (N) einen Abschluss liefert. **offen** — (K5) bleibt daher offen; die Kontrollbefunde für AltS(1,1) und Tri sind mit dem Zwischenstand vereinbar, und ich breche gemäß Auftrag ohne LP und ohne neue Verfahrensfamilie ab.

## 1. Rahmen und Notation

**übernommen (Quelle)** — FZ bezeichnet `claude/fable-zweiv.md` §§1,3; FZ2 bezeichnet `claude/fable-zweiv-2.md` §§2,4,6,8 (jeweils unter `erkundung/char2-allgemein/`). Die Rohdaten erfüllen (FB) aus FZ §1. Der Scherwert u ist fest und transzendent; die erste linke Zeile ist generisch im Sinn von FZ2 §2. Die Scherung und die Wahl der Zeile sind verschiedene Operationen. Die Zulässigkeit der zusätzlichen Generizität übernehme ich aus FZ2 §2, ohne dessen Lean-Quellen erneut zu öffnen.

**hergeleitet (Prosa)** — Schreibe L für den Körper der festgehaltenen Rohdaten einschließlich u, vor Einführung der beiden Zeilen x und y. Arbeite über Erweiterungen von L und durchgehend in Charakteristik 2. Die Multiplikationen von Funktionen auf den r Stellen sind koordinatenweise. Setze

- V = f^u(𝒵₀ ⊗ L),
- P = 𝒲(u),
- λ_x = Σ_i x_i C_i und λ_y = Σ_i y_i C_i,
- T_x = f^u(T₀(x,u)) = V ∩ λ_x P.

Hier laufen i,j,k über 0,1,2. P ist der kanonische Raum aus FZ2 §4.1, nicht der durch die jeweilige erste Zeile normierte Raum W = λ_x² P. V ist ebenfalls von x und y unabhängig. Insbesondere findet der Schnitt in V statt, nicht in den je nach Zeile unterschiedlichen Eingabe-Urbildräumen.

**übernommen (Quelle)** — Für jedes Z ∈ 𝒵₀ gilt q_u(Ze_i) = C_i f_Z^u. Nach (FN*) und (ΩB) ist f_Z^u durch seine Ω-Restriktion bestimmt und die Abbildung Z ↦ f_Z^u injektiv. Ferner ist die Auswertung 𝒵₀ ⊗ L³ → L^m injektiv (EV, FZ2 §4.3).

**hergeleitet (Prosa)** — Daraus folgt die für die Koeffizientenrechnung nützliche Form

    C₀ v₀ + C₁ v₁ + C₂ v₂ = 0,  v_i ∈ V
        ⇒ v₀ = v₁ = v₂ = 0.                       (EV*)

Denn schreibe v_i = f^u_{Z_i}; die linke Seite ist q_u(Σ_i Z_i e_i). Die Injektivität von q_u aus (FB) und (EV) liefert das Ergebnis. Dies gilt auch nach beliebiger Körpererweiterung und bei polynomialen Koeffizienten in zusätzlichen unabhängigen Variablen (koeffizientenweise). Es ist wesentlich, dass sämtliche drei v_i in V liegen; für bloße Elemente von 𝒣(u) ist (EV*) nicht gegeben.

**übernommen (Quelle)** — (N) aus FZ2 §4.2 besagt: Liegen φ_Z = n₀₁ρ und φ_Z̃ = n₀₂ρ für dieselbe Ω-Funktion ρ im Bild von 𝒵₀, so folgt ρ = 0, sofern n₀₁ auf Ω nirgends verschwindet. Diese Voraussetzung lässt sich laut FZ2 §6.3 in die Generizitätswahl aufnehmen. Anders als (EV*) ist (N) eine Aussage über die Normalen n_ij = A_j B_i − A_i B_j, nicht über die C_i.

## 2. Polynomialisierung und Bigrade

**hergeleitet (Prosa)** — Ein nichttrivialer generischer Schnitt T_x ∩ T_y liefert über L(x,y) eine nichtverschwindende Funktion F und zwei Lifts H_x,H_y mit

    F ∈ V ⊗ L(x,y),   H_x,H_y ∈ P ⊗ L(x,y),
    F = λ_x H_x = λ_y H_y.                         (1)

Durch Multiplikation aller drei Funktionen mit demselben Nenner kann man F,H_x,H_y polynomial wählen. Da V und P feste lineare Räume sind und beide Gleichungen bihomogen sind, darf man einen nichtverschwindenden bihomogenen Anteil F_(a,b) wählen. Die dazugehörigen Anteile von H_x und H_y haben Bigrade (a−1,b) und (a,b−1). Insbesondere a,b ≥ 1. Umgekehrt liefert jede nichtverschwindende solche polynomiale Familie einen nichttrivialen Schnitt über L(x,y).

**hergeleitet (Prosa)** — An jeder Stelle, an der der Vektor (C₀,C₁,C₂) nicht null ist, sind λ_x und λ_y nichtverschwindende Linearformen in disjunkten Variablengruppen und deshalb teilerfremd in L[x,y]. Dies gilt auch auf Y: dort haben sie zwar denselben α-Vektor als Zeilenrichtung, aber verschiedene Variablen. Für den transzendenten u und die betrachteten nichtverschwindenden linken Rohformen ist (C₀,C₁,C₂) an jeder Stelle nicht null. Daher gibt es koordinatenweise ein eindeutiges G, so dass

    F = λ_x λ_y G,
    H_x = λ_y G ∈ P[x,y],  H_y = λ_x G ∈ P[x,y].    (2)

G hat Bigrad (a−1,b−1). Es ist eine Funktion mit polynomialen Koeffizienten, nicht automatisch ein Element von V, P oder 𝒣(u). Diese letzte Unterscheidung ist der wesentliche Punkt für einen möglichen Gradabstieg.

**hergeleitet (Prosa)** — Auf Ω genügt die Teilerfremdheit bereits zur Teilbarkeit von φ_Z; die Vollstellenfassung (2) hat den Vorteil, dass die beiden P-Bedingungen einschließlich der Y-Anteile erhalten bleiben. Die Teilerfremdheit in (2) ist charakteristikfrei. Sie erfordert nicht die Teilerfremdheit der beiden Zeilenformen in *denselben* Variablen, wie sie in FZ2 §6.3 für zwei Scherwerte verwendet wird.

## 3. Ausschluss einer Gradkomponente 1

**hergeleitet (Prosa)** — Lemma L1: Ist F ∈ V[x,y] homogen vom Grad 1 in x und gilt F = λ_x H_x mit H_x polynomial, dann ist F = 0.

Schreibe H_x = h(y); dies ist vom Grad 0 in x. Die Koeffizienten von F sind v_i = C_i h ∈ V[y]. Für i ≠ j gilt C_j v_i − C_i v_j = 0. Nach (EV*) sind v_i und v_j null (in Charakteristik 2 ist − gleich +). Also sind alle Koeffizienten null. Es wird nicht einmal H_x ∈ P benötigt. Äquivalent ist dies die Koeffizientenform des Ausschlusses konstanter Kernfamilien (K0) in FZ2 §6.1.

**hergeleitet (Prosa)** — Auf (1) angewandt zeigt L1, dass jeder gemeinsame nichttriviale Z die beiden Schranken

    a ≥ 2,   b ≥ 2                                 (3)

erfüllen müsste. Der Ausschluss (1,1) in FZ2 §6.3 ist damit nicht nur für konstantes G, sondern auch bei beliebig hohem Grad in der jeweils anderen Zeile gültig. Dies ist ein Gradschluss und keine Dimensionsschranke.

## 4. Grad 2: Quadratteilbarkeit

**hergeleitet (Prosa)** — Lemma L2 (Charakteristik 2): Sei F ∈ V[x,y] homogen vom Grad 2 in x und F = λ_x H_x mit H_x polynomial. Dann existiert eine Funktion h(y), unabhängig von x, mit

    F = λ_x² h(y).                                 (4)

Schreibe H_x = Σ_i x_i h_i(y), ferner

    F = Σ_i x_i² v_ii + Σ_{i<j} x_i x_j v_ij,
    v_ii = C_i h_i,
    v_ij = C_i h_j + C_j h_i ∈ V[y].

Die drei gemischten Koeffizienten erfüllen

    C₀ v₁₂ + C₁ v₀₂ + C₂ v₀₁ = 0.                 (5)

**Charakteristik 2:** Jeder Summand C_i C_j h_k erscheint zweimal; in anderer Charakteristik wäre diese Rechnung mit diesen symmetrischen Koeffizienten nicht null. Da die drei v_ij zu V[y] gehören, erzwingt (EV*) in (5) v₁₂ = v₀₂ = v₀₁ = 0. Folglich C_i h_j = C_j h_i für alle i,j. Wähle an jeder Stelle einen Index i mit C_i ≠ 0 und setze h = h_i/C_i. Die Gleichungen zeigen h_j = C_j h für jedes j, auch wenn C_j = 0. Das so erhaltene h hat polynomiale y-Koeffizienten, da durch einen von den Zeilenvariablen unabhängigen Skalar dividiert wurde. Also H_x = λ_x h und (4) folgt.

**hergeleitet (Prosa)** — Dieses Lemma gilt mit x und y vertauscht. Es liefert für den Schnitt im Bigrad (2,b) die präzisere Form F = λ_x² λ_y G₁(y), mit G₁ vom y-Grad b−1. Hier wird erneut nur koordinatenweise Teilerfremdheit verwendet. Die beiden P-Lifts lauten dann λ_x λ_y G₁ und λ_x² G₁. Für b=2 ergibt sich die folgende exakte Reduktion.

## 5. Der erste offene Bigrad (2,2)

**hergeleitet (Prosa)** — Satz Q22 (Äquivalenz, keine Ausschlussaussage): Eine nichtverschwindende gemeinsame polynomiale Familie vom Bigrad (2,2) existiert genau dann, wenn es eine Funktion h ∈ L^r, h ≠ 0, gibt mit

    C_i² C_j² h ∈ V             für alle i,j,       (Q-V)
    C_i C_j² h ∈ P              für alle i,j.       (Q-P)

Dabei kann L durch den jeweiligen Konstantenkörper der Zeilenvariablen ersetzt werden.

Notwendigkeit: L2 in beiden Variablengruppen und die Teilerfremdheit liefern F = λ_x² λ_y² h. Bihomogenität macht h unabhängig von x,y. **Charakteristik 2:** λ_x² = Σ_i x_i² C_i² und entsprechend für y. Koeffizientenvergleich liefert (Q-V). Der Lift F/λ_x = λ_x λ_y² h liegt in P[x,y], also (Q-P). Der andere Lift liefert dieselben Bedingungen mit vertauschten Indizes. Hinreichend: Aus (Q-V) und (Q-P) entstehen F = λ_x² λ_y² h ∈ V[x,y], H_x = λ_x λ_y² h und H_y = λ_x² λ_y h ∈ P[x,y]; sie erfüllen (1). F ist nicht null, da h nicht null ist und beide Zeilenformen an jeder Stelle nicht null sind.

**hergeleitet (Prosa)** — (Q-V) und (Q-P) sind Vollstellenbedingungen, also stärker als bloße Bedingungen der gleichen Form auf Ω ohne Kontrolle der Y-Lifts. Die fehlende Ausschlussaussage für Bigrad (2,2) ist exakt:

    (Q0) Unter (FB) und generischer Rahmenwahl
         implizieren (Q-V) und (Q-P) stets h = 0.

Wegen (ΩB) würde es genügen, aus diesen Bedingungen h|_Ω = 0 zu erhalten: Dann verschwinden alle C_i² C_j² h ∈ V, und da an jeder Stelle ein C_i ≠ 0 ist, folgt h = 0.

**hergeleitet (Prosa)** — Weshalb die bisherige (EV*)-Rechnung hier endet: Die sechs symmetrisch indizierten Quartik-Koeffizienten C_i² C_j² h haben ausschließlich gerade Exponenten. Multipliziert man sie mit einem C_k, entstehen in formalen drei Variablen 18 verschiedene Monome; an der Parität erkennt man k und nach dessen Abzug das ursprüngliche Quadratpaar. Es gibt deshalb keine universelle lineare Kommutativitätsrelation zwischen diesen 18 Monomen, wie sie (5) geliefert hat. Der Befund betrifft nur formale Koeffizientenidentitäten; an den tatsächlichen Stellen können zusätzliche lineare Relationen bestehen. Er behauptet insbesondere weder deren Unabhängigkeit im Verfahren noch ein Modell von (FB).

**hergeleitet (Prosa)** — Auch die unmittelbare Ableitungsrechnung (K1) schließt Q22 nicht aus. In Charakteristik 2 verschwinden die gewöhnlichen Ableitungen von F = λ_x² λ_y² h nach x und y (bei festem h). Wegen der Injektivität von f^u gilt dasselbe für die entsprechende Z-Familie. Für die x-Zeile ist dann die in FZ2 §6.2 eingeführte Eingabe w_i(Z) = Ze_i. In der Tat ist

    q_u(Ze_i) = C_i λ_x² λ_y² h
               ∈ λ_x² P,

weil C_i λ_y² h ∈ P[y] nach (Q-P). Somit ergibt sich gerade die von (K1) verlangte Zugehörigkeit, kein Widerspruch. Die über (EV) getrennten Auswertungsrichtungen in (K2) bleiben ebenfalls konsistent; eine zusätzliche Dimensionsrestriktion wäre ein weiterer Satz und wird hier nicht unterstellt.

**offen** — (N) verlangt zwei Normalenprodukte n₀₁ρ und n₀₂ρ im Ω-Bild von 𝒵₀, mit *derselben* ρ. Die Quotientenbildung ρ = C_i² C_j² h/n₀₁ auf Ω liefert zwar den ersten Faktor, aber (Q-V) liefert die Zugehörigkeit von n₀₂ρ nicht. Die Normalen sind andere Funktionen als die C_i. In Charakteristik 2 lautet n_ij = C_j B_i + C_i B_j; die Quartik-Koeffizienten enthalten bei festem u keine expliziten Normalenfaktoren. Insbesondere erzwingt die formale Monomstruktur allein keine Identität n₀₂ P₄(C) = n₀₁ Q₄(C) mit nichtnullen Quartiken in den C_i: Bei formalen unabhängigen B_i und C_i zeigt schon der Koeffizient von B₂, dass C₀ P₄(C) = 0 sein müsste. Dies ist lediglich ein Test auf universelle formale Identitäten, kein Ersatz für die Beziehungen der wirklichen Rohdaten. Eine Nutzung der zusätzlichen Brent-Information könnte genau hier ansetzen, ist in der erlaubten Leseliste aber nicht als entsprechende Rückkehr in V verfügbar.

## 6. Warum die Induktion über höhere Grade nicht geschlossen ist

**hergeleitet (Prosa)** — Das Lemma L2 hat einen speziellen Randkoeffizientenmechanismus. Für eine allgemeine homogene Familie F = λ_x H_x vom x-Grad d, schreibe

    F = Σ_|β|=d x^β v_β,     H_x = Σ_|γ|=d−1 x^γ h_γ,
    v_β = Σ_i C_i h_(β−e_i),

mit h_γ=0 bei negativen Indizes. Für |α|=d−2 ergibt dieselbe Rechnung wie (5), **in Charakteristik 2**,

    C₀ v_(α+e₁+e₂) + C₁ v_(α+e₀+e₂)
      + C₂ v_(α+e₀+e₁)
      = C₀² h_(α+e₁+e₂−e₀)
        + C₁² h_(α+e₀+e₂−e₁)
        + C₂² h_(α+e₀+e₁−e₂).                   (6)

Für d=2 ist α=0, alle drei Indizes rechts haben eine negative Komponente; damit ist die rechte Seite null, was L2 liefert. Für d=3 und α=e₀ bleibt rechts bereits der Term C₀² h_(e₁+e₂). (EV*) ist auf die linke Seite nur bei einer Nullrelation anwendbar, oder wenn die rechte Seite als Σ_i C_i w_i mit kontrollierten w_i ∈ V umgeschrieben werden kann. Dass C₀ h_(e₁+e₂) in V läge, ist nicht Teil der Annahmen.

**hergeleitet (Prosa)** — Auch das direkte Differenzieren von (2) ergibt keinen legitimen Gradabstieg. Für eine Richtung x_i gilt

    ∂_(x_i) F = C_i λ_y G + λ_x λ_y ∂_(x_i)G ∈ V[x,y].

Der zweite Summand hat den gewünschten Faktor λ_x λ_y, aber es ist nicht gegeben, dass der erste Summand C_i λ_y G für sich zu V gehört. Die differenzierte Lift-Gleichung zeigt nur

    ∂_(x_i)H_y = C_i G + λ_x ∂_(x_i)G ∈ P[x,y].

Daraus folgt weder C_i G ∈ P noch λ_x ∂_(x_i)G ∈ P einzeln. Dies ist dieselbe Art von Aufspaltungsproblem wie in (K1), das gerade eine Summe E₀+W liefert und keine separate Rückkehr in E₀. (N) enthält keinen solchen Aufspaltungssatz. Außerdem können in Charakteristik 2 alle gewöhnlichen Ableitungen einer nichtkonstanten Quadratfamilie verschwinden. Hasse-Ableitungen umgehen das Verschwinden, aber nicht die fehlende getrennte Zugehörigkeit der Leibniz-Summanden.

**offen** — Der genaue fehlende Induktionsschritt wäre ein aus den rohen Brent-Gleichungen herzuleitender Gradabstieg: Aus einer nichtnullen bihomogenen Lösung von (1) mit a,b≥2 müsste man entweder einen Widerspruch oder eine nichtnulle Lösung kleineren Bigrads (mindestens eine Komponente strikt kleiner, keine größer) gewinnen, wobei *beide* P-Lifts und die V-Zugehörigkeit erhalten bleiben. Ohne diese drei Erhaltungsbedingungen ist es kein Induktionsschritt. Ein Abstieg lediglich für a+b>4 würde zusätzlich Q0 als Anfang benötigen. Ein bis zu Komponente 1 reichender Abstieg würde dagegen mit L1 abschließen. Weder (6) noch die Ableitungen liefern diesen fehlenden Satz.

## 7. Gegenproben und Reichweite

**übernommen (Quelle)** — FZ2 §6.1 nennt für AltS eine quadratische Z-Familie Z(x)=Σ_i x_i²(…), also einen Lift vom x-Grad 1. §6.2 nennt für AltS(1,1) K1=0 und s=27=3t₀, t₀=9. Der Auftrag gibt N₀=36 an, in Einklang mit FZ2 §4.3 (3N₀=108≤126). FZ2 §6.3 nennt die Zeilenfassung für AltS als erfüllt und beschreibt sie über D_x²ν und D_y²ν̃.

| Schritt | AltS(1,1) | Tri im eigenen Rahmen / nach generischem Zeilenwechsel |
|---|---|---|
| (EV*) | Die angegebene Auswertungsinjektivität trägt die Rechnung; 3N₀=108. | (EV*) selbst benötigt keine generische Familie durch die spezielle Zeile; es ist keine Aussage über die lokale Kerndimension. |
| (1), (2) | Gelten für generische polynomiale Schnittfamilien, sofern eine existierte. | Ein Schnitt an einer speziellen Zeile liefert keine Familie über L(x,y). Nach Zeilenwechsel t₀=0, also keine nichtnulle Familie. |
| L1 / K0 | Der angegebene kleinste Z-Grad 2 wird zugelassen, Grad 1 ausgeschlossen. | L1 betrifft polynomiale Familien in frei variierenden Zeilen, nicht ein Element der Spezialfaser. |
| L2 | Die angegebene quadratische Familie besitzt gerade die erzwungene Quadratgestalt. | Nach Wechsel leer; kein Ausschluss der Spezialfaser. Die freie x-Variation ist für den Koeffizientenvergleich unverzichtbar. |
| Q22 | Wegen der angegebenen Zeilenfassung kann es kein nichtnulles h mit beiden Q-Bedingungen geben. | Nach Wechsel ebenfalls kein solches h; aus einem Spezialvektor folgt Q-V/Q-P nicht. |
| Ableitung / (6) | Quadratfamilien zeigen, warum gewöhnliche Ableitung keinen Gradabstieg garantiert. | Eine Ableitung durch einen beliebigen Spezialkernvektor ist nicht zulässig. |

**hergeleitet (Prosa)** — Zahlenkontrolle für AltS(1,1): 2t₀=18≤36=N₀ und s=27=3t₀. Der Ausschluss des Grads 1 und die Quadratteilbarkeit in Grad 2 verbieten die bekannte nichtnulle Familie also nicht. Ein Ansatz, der aus (EV*) bereits das Nichtvorhandensein aller λ_x-teilbaren V-Familien folgern wollte, wäre an AltS gescheitert. Ebenso ist die Teilbarkeit D_x²ν=D_y²ν̃ allein kein Ausschluss: Sie erzwingt zunächst nur die zusätzlichen Quadratfaktoren in ν bzw. ν̃. Für den tatsächlichen AltS-Ausschluss muss die spezielle Struktur des verbleibenden Koeffizientenraums benutzt werden. Diese Struktur wird in den erlaubten Abschnitten nicht vollständig angegeben; die dort genannte Zeilenfassung wird daher als Quellenbefund, nicht als hier neu hergeleitete Modellrechnung verwendet.

**übernommen (Quelle)** — FZ2 §6.2 berichtet für Tri im eigenen Rahmen K1=2kk bzw. 12 (also nicht null) und s−3t₀<0. Nach dem Wechsel ist t₀=0. Die Aufgabenbeschreibung warnt ausdrücklich vor der Spezialfaser.

**hergeleitet (Prosa)** — Das erklärt die Grenze sämtlicher obiger Schlüsse an Tri: Die Polynomialisierung beginnt mit einem Vektor im Schnitt über dem Funktionenkörper zweier *unabhängiger* generischer Zeilen. Ein Element einer Spezialfaser muss nicht zu einer solchen Familie hebbar sein; eine springende Kerndimension kann reine Spezialvektoren liefern. Bei einer einzigen festgehaltenen Zeile sind x_i keine unabhängigen Unbekannten, und die Koeffizientengleichungen (5) bzw. (6) sind nicht verfügbar. Damit ist kein Schritt enthalten, der allein aus einem Spezialvektor von Tri im eigenen Rahmen den Widerspruch ableitet. Die Zahl t₀=0 nach Wechsel macht die Zeilenfassung für Tri im generischen Rahmen unmittelbar leer.

**offen** — Die Gegenproben sind logische und numerische Abgleiche mit den ausdrücklich erlaubten Textabschnitten, keine erneute Ausführung des rohen Brent-Tests. Der Auftrag enthält keine Positivliste der Modellskripte oder vollständigen Modellmatrizen. Die Zahlen und die behauptete AltS-Zeilenfassung wurden deshalb nicht unabhängig regeneriert. Es wird kein neues (FB)-Gegenmodell behauptet.

## 8. Schluss und Abbruch

**übernommen (Quelle)** — Nach der FR-Gegenlesung §0 folgt aus einer trivialen generischen Schnittdimension in 𝒵₀ die Kappe 2t₀≤N₀ und daraus über t≤t₀+a_* und a_*≤2R die gewünschte Zeile 2t≤N+2R.

**hergeleitet (Prosa)** — Die hier erreichte Verschärfung betrifft die möglichen Bigrade eines Schnittvektors: a,b≥2; bei einer Komponente 2 tritt ein Quadratfaktor auf; im ersten verbleibenden Bigrad (2,2) ist die Existenzfrage genau Q-V/Q-P. Der notwendige Dimensionsschluss 2t₀≤N₀ ist dadurch noch nicht erreicht. Bei der Büschelfassung ist ferner zwischen der hinreichenden Endpunkt-Transversalität und der bloßen numerischen Ungleichung zu unterscheiden: Zwei t₀-dimensionale Unterräume eines N₀-dimensionalen Raums sind aus 2t₀≤N₀ allein nicht notwendig transversal. Für die vom Auftrag verlangte Implikation genügt die Richtung von der Transversalität zur Kappe.

**offen** — Für eine Fortsetzung sind zwei konkrete Hebel benannt: Q0 (Ausschluss der Quartik-Bedingung aus rohen Brent-Gleichungen) und ein die drei Mitgliedschaften in (1) erhaltender Gradabstieg, insbesondere eine Behandlung der rechten Seite von (6). Q0 allein würde höhere Bigrade nicht erledigen. Ein solcher Gradabstieg oder ein anderer vollständiger Ausschluss ist in diesem Bericht nicht erreicht. Gemäß Abbruchregel endet der Auftrag hier; kein LP, keine neue Familie, kein Zugriff auf den parallelen (HH)-Bericht.

## 9. Lesedisziplin

**übernommen (Quelle)** — Fixierter Commit: `a8bf282c6adde739b29b7a9adb5c4d531b5199a2`. Verwendete Dateien und Abschnitte:

| Datei | Blob-SHA | Verwendeter Bereich |
|---|---|---|
| `erkundung/char2-allgemein/claude/auftrag-chatgpt-s-zeilen.md` | `60df32a71b32749ba429f56874b950a4d3b3c1a7` | vollständig |
| `CLAUDE.md` | `a50ce44b9114b81d01f26ba003c4298376d18aed` | vollständig |
| `erkundung/char2-allgemein/claude/fable-zweiv-2.md` | `48e36b22c4c4c664e715641119c21f69e0748476` | §§2,4,6,8, Z. 29–40,49–80,120–148,171–182 |
| `erkundung/char2-allgemein/claude/fable-zweiv.md` | `cf74c7496345d6b89c5c98faf5da5c9c9e0f08d5` | §§1,3, Z. 21–32,58–117 |
| `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-zweiv.md` | `d1dc1db5d55d399a07b15c9cae9ce18dfc7ae65f` | §0, Z. 7–26 |

**hergeleitet (Prosa)** — Es wurden nur die genannten Pfade abgerufen; bei den drei Berichtsdateien wurden Abschnittsüberschriften zur Bereichsauswahl und anschließend die genannten Textbereiche ausgewertet. Keine der gesperrten Dateien wurde geöffnet. Im Chat war automatisch allgemeiner Kontext zu früheren Projektaufträgen sichtbar; er wurde nicht als mathematische Quelle eingesetzt. Keine Änderung am Repository: wie im Auftrag vorgesehen wird nur diese herunterladbare Datei zur Ablage durch Justus geliefert.
