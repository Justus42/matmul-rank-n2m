Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.7: gesättigte Frobenius-Fehler, beweglicher Transporter und Paarrest

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Auftrag erkundung/char2-allgemein/auftrag-chatgpt-14-7-ziel-b.md. Lesestand: erster Commit auf main mit dieser Auftragsdatei, [001870072307ddd2f8c249bd4eb3d6cca0bccb74](https://github.com/Justus42/matmul-rank-n2m/commit/001870072307ddd2f8c249bd4eb3d6cca0bccb74). Nur gelesen; keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der Frobenius-Raum von höchstens zwei unabhängigen linearen H-Relationen hat **keine lineare Syzygie**. | hergeleitet | F₂, s=0 und Normalen-Injektivität; generischer Rahmen |
| u=3n−k_H≤2 und ℓ₀=0 ist unmöglich, falls 3n−k_H>0. | hergeleitet | binärer Rahmen g=0; unabhängig von d=1 |
| **Drei der fünf** (k_H,u,dΩ,q)-Hilfstupel von 14.7 fallen. | hergeleitet/nachgerechnet | Nur Rest (14,1,1,1), (14,2,1,1). |
| Der vollständig farbunabhängige Transporterraum H ist in 14.7 unmöglich: jeder konstante Kern H₀ hat 3 dim H₀ unabhängige rechte Koordinatenformen. | hergeleitet | F₂, s=0; m<3n verbietet vollständige Konstanz |
| Rest k_H=14: eindeutige lineare H-Relation R; quadratischer Kern RP₁, kubischer Kern RP₂ plus **eine** neue Relation. Der lineare Syzygienraum der beiden möglichen ersten Fehlerdimensionen hat Dimension ≤2; bei Rang R=3 sogar ≤1. | hergeleitet | beide Resttupel |
| Bei u=1 muss der erste Fehler gerade die zusätzliche kubische Relation benutzen; der nur aus RP₂ bestehende Teil fällt über den E₁₁-Drei-Rechtsformen-Hebel. | hergeleitet aus übernommenem lokalen Test, siehe §3.3 | u=1; kein Eingang R₂(11)≥55 |
| **π′≥2** in der ganzen n=5-Klasse. Bei 14.7 bleiben vier Paar-/Blockzeilen, siehe §4. | hergeleitet/nachgerechnet | basisinvariant, auch wenn eine andere Basis d=2 hat |
| Ziel B reduziert sich auf die Schwellen 15 bzw. 16 für die rechten Ω-Faktoren. | hergeleitet | Diese Ranguntergrenzen sind noch nicht hergeleitet; kein vollständiger Ausschluss von 14.7. |

**Kurz:** Der günstigere Zugang war nicht Ziel B direkt, sondern der schon im ersten Rahmen vorhandene Frobenius-Raum. Sein linearer Syzygienkern ist leer, sobald er von höchstens zwei linearen H-Relationen stammt. Damit fallen beide kleinen Ω-Ränder und der gesättigte Zweierkern. Die Schlussbilanz ist deutlich enger: In der ursprünglichen d=1-Basis müssen beide Ω-Defekte gleich eins sein, k_H muss 14 sein, und π′ liegt zwischen zwei und drei. Kein neuer Rangwert. Der Beweis der nächsten Stufe muss den **einen zusätzlichen Kubikgenerator** dieses Raumes mit der Ω-Ausgaberelation koppeln.

## 0. Eingänge und Notation (übernommen)

- opus-m14-f2-lage.md §§2–4 und chatgpt-gegenlesung-m14-lage.md §§1–4 (Rahmenzahlen, Lemma D, Satz I, Paarbasis/K5, Paarzählung); opus-gegenlesung-typ-3000-4001.md Teil 1 (straffe 69er ausgeschlossen ohne E₁₁, 55, 60, 65). Alle unter erkundung/char2-allgemein/.
- chatgpt-restprofile-9-11.md §0 (1),(2), §3 (14)–(17): Injektivität von Θ auf J³₀, Normalenrang 3n−s, K35a, Ω- und Fehlerbudget. Hier n=5, s=g=h*=0, d=1, r=69, m=14, dim J=14, dim S=dim K′=27, dim C=43, ρ_J=15. P_j bezeichnet homogene Formen (formal bzw. ausgewertet, je nach Kontext). H⊆J, HP₁⊆J, HP₂⊆S. U=S∩F^Ω, u=dim U.
- a10-a12/opus-binaerer-schritt-m10-12.md §1.1–1.3: Lemma F, Frobenius-Injektivität auf J³: in der ursprünglichen binären Außenbasis sind die drei Räume a_i²J direkt. Dies gilt unabhängig von kritischer Breite für binäre linke Originalfaktoren.
- a10-a12/fable-beweisarchitektur.md §8: Lemma D; a10-a12/codex-astra-e11-c12-f2.md §§2–3 und a10-a12/chatgpt-e11-f2-letzter-datensatz.md §§1–5: die beiden Fehlertripel, die Fano-Kubiken und der lokale kleine Projektionsausschluss. Nur die jeweiligen algebraischen Eingänge, nicht die Rang-55-Folgerung aus E₁₁.
- moonshots/3213-fanokern/gegenlesung-paarzahl.md §§3.4,4: die Gleichung der Blockdimension, Graphpaare und Dreierblöcke; in der d≤2-Fassung der m14-Gegenlesung §4 K3.
- chatgpt-zweiter-rahmen-frobenius.md §§1–2,6: i′≤max(0,bΩ−3) und Ziel B; chatgpt-rangabschaelung-e11.md §1: Rangabschälung für einen *ganzen* linearen Matrixraum mit beschränktem Maximalrang. Keine erneute Verifikation dieser beiden Berichte.

Arbeite im generischen Erweiterungskörper F. Die binären ursprünglichen A_t:P→B (3×2) bleiben unverändert. Benutze A=F³ und X=F^m für die äußere und rechte Koordinate. Schreibe a,b für die beiden linken generischen Spalten in den ursprünglichen äußeren Koordinaten, beide mit demselben nichtnulligen Stellenfaktor normiert. Die a_i sind daher eine linear invertible Umparametrisierung der normierten drei Rahmenkoordinaten (eine der letzteren ist 1). a und b auf Ω unabhängig; auf Y gilt b=b₀a, und a ist proportional zu einem binären Fano-Punkt P. In binären Außenkoordinaten gilt

    span{(a×b)_i H : i=0,1,2} = Z
    dim Z = 3n = 15.

Hier die erste Gleichheit aus h*=0, s=0 und ΘΔ; die zweite ist der übernommene Normalenrang. Die drei H-Kanäle sind unabhängig. Für h∈H setze p(h)=(π(a_i h))_i und die Fehlertripel

    e(h)=a×p(h)+(a×b)h,   e′(h)=b×p(h).

Die Komponenten liegen in S, und e′(h)_Y=b₀e(h)_Y. Insbesondere a·e=0, b·e′=0, a·e′=b·e (in Charakteristik 2). Der Raum ℒ der möglichen ersten Fehlerkomponenten ist

    ℒ={f∈S: b₀f_Y∈S_Y},  dim ℒ=u+ℓ₀=dΩ+q,
    ℓ₀=dΩ+q−u,    |Ω|=15+u+dΩ+q.

Hier q ist der RP-Ω-Defekt, nicht ein rechter Vektor. Bei d=1 gilt 0≤dΩ,q≤1. Nach Lemma D u≥15−k_H≥1. Also k_H∈{13,14}, u∈{1,2}.

## 1. Ansatz 1: gesättigter Frobenius-Raum

### 1.1 Die drei kubischen Fano-Kanäle

**Hergeleitet aus dem Normalenrang.** Für Formalvariablen X₀,X₁,X₂ setze

    T_Fano = span_F{ X_i²X_j+X_iX_j² : i<j }.

Das ist exakt der 3-dimensionale Kern der homogenen Kubikauswertung an den sieben nichtnulligen binären Punkten (Grad drei hat zehn Monome; Rang sieben durch die sieben nichtleeren quadratfreien Monome).

Wesentlich stärker: Die **Auswertung** T_Fano⊗H→F^r ist injektiv. Denn bei ursprünglich binären A_t und generischem inneren v=(v₀,v₁) ist mit L=A_t v

    L × L^[2] = v₀v₁(v₀+v₁) (A_{t,0}×A_{t,1}).

Unter dem nichtnulligen Normierer λ_t erhält man a×a^[2] als stellenweises gemeinsames Nichtnullvielfaches von a×b (auf Y sind beide null). Die drei Koordinaten von a×a^[2] sind genau die ausgewerteten Fano-Kubiken. Injektivität folgt aus ΘΔ auf H³, dessen Kern s=0 ist. Anders als bei einer bloßen Zählung der sieben Punkte ist dies die Injektivität auf allen 15 gewichteten Fano-Kubiken im hypothetischen 69er.

### 1.2 Linearrelationen und deren Frobenius-Bilder

**Hergeleitet.** Sei ℛ=ker(H⊗P₁→J), ρ=dim ℛ=3n−k_H. Schreibe R=Σ_i X_i h_i für einen formalen Relationsvektor, und Q(R)=Σ_i X_i² h_i. Q lässt die Koeffizienten in H unbeändert und quadriert **nur die Formalvariablen**. Aus a_i h_i∈J folgt Q(R)(a)∈S. Auf Y gilt a=λP, also Q(R)(a)=λ²R(P)=0. Lemma F garantiert die Injektivität R↦Q(R)(a); daher ist der Bildraum F_ℛ ein ρ-dimensionaler Teilraum von U (Lemma D).

**Satz (hergeleitet).** Wenn ρ≤2, hat F_ℛ keine lineare Syzygie:

    F_ℛ ⊗ P₁ → HP₃,     f⊗D ↦ D(a) f

ist injektiv (P₁ hier formal). Dies gilt ohne d=1 und ohne feste/binarisierte H-Basis.

**Herleitung.** Angenommen, für eine Basis R₁,...,R_ρ und Linearformen D₁,...,D_ρ gilt Σ D_i(a)Q(R_i)(a)=0. Definiere D_i^(2) linear auf den Koeffizienten durch X_j↦X_j² (nicht die Koeffizienten quadrieren). Betrachte den formalen Kubikvektor

    C = Σ_i ( D_i Q(R_i) + D_i^(2) R_i ).

Bei binären Punkten stimmen die beiden Summanden jeweils überein, C liegt daher in T_Fano⊗H. Seine Auswertung ist null, weil die ersten Terme die angenommene Syzygie bilden und R_i am Rahmen identisch null sind. §1.1 erzwingt C=0 **formal**. Koeffizientenvergleich bei X_j²X_k ergibt

    Σ_i D_i ∧ R_i = 0                                      (*)

in Λ²(P₁)⊗H.

- ρ=1: Bei D≠0 folgt R=D h für h∈H. K35a verbietet D(a)h=0 für nichtnulliges h∈J.
- ρ=2 und D₁,D₂ abhängig: Zusammenfassen ergibt dieselbe Rechnung mit einer nichtnulligen Linearkombination der unabhängigen R_i.
- ρ=2 und D₁,D₂ unabhängig: Ergänze D₁,D₂ zur Basis von P₁. Die Koeffizienten von (*) in dieser Basis erzwingen

      R₁=D₁ h + D₂ k,
      R₂=D₁ k + D₂ l             (h,k,l∈H).

  Beide R_i evaluieren zu null, damit D₁(a)h+D₂(a)k=0 und D₁(a)k+D₂(a)l=0. Multiplikation der ersten Gleichung mit D₁(a), der zweiten mit D₂(a), Addition in Charakteristik 2 liefert

      D₁(a)² h + D₂(a)² l=0.

  Das widerspricht Lemma F, sofern h oder l nicht null sind: die Koeffizientenvektoren der beiden D_i bleiben nach dem Quadrieren unabhängig. Also h=l=0; mit K35a auch k=0. Dann waren R₁,R₂ null, Widerspruch.

Dies ist der gesamte Schluss; man darf ihn für ρ≥3 nicht ohne weiteren Beweis verwenden.

**Nachgerechnet.** Anhangprogramm test.py kontrolliert die Fano-Ränge 3/6/7 und den dreidimensionalen Fano-Kubikkern; getrennt die Gleichwertigkeit von C=0 und (*) bei allen 2688 binären Konfigurationen (zwei unabhängige D, zwei einzelne R-Komponenten), außerdem das Normalformbudget in GF(4) über 4096 R-Paare. Es zählt kein Verfahren; die obige Herleitung gilt über F.

### 1.3 Anwendung auf 14.7

**Hergeleitet.** Falls u=ρ≤2 und ℓ₀=0, ist ℒ=U=F_ℛ. Dann liegen e(h) und e′(h) beide komponentenweise in U. Die Gleichung a·e(h)=0 ist eine lineare Syzygie auf diesem Raum, also e=0. Damit a·e′=0, folglich auch e′=0. Auf Ω sind a,b unabhängig, sodass aus a×(p(h)+bh)=0 und b×p(h)=0 folgt p(h)=bh.

Sei nun R=Σ_i a_i h_i=0 eine nichtnullige Relation (ρ≥1). Anwenden der linearen Auswertungsabbildung π ergibt Σ_iπ(a_i h_i)=0. Auf Ω ist dies Σ_i b_i h_i=0; auf Y gilt letzteres ebenfalls wegen b=b₀a. Das heißt Θ((h_i))=0 für einen nichtnulligen Vektor in J³₀, im Widerspruch zur übernommenen Θ-Injektivität.

**Damit fällt jede gesättigte Lage u=ρ>0, ρ≤2, ℓ₀=0.** Der Ausschluss benutzt weder einen exakten Rang in kleinerer Breite noch B-040 außer der Rahmen-/Minimalitätslage. Er ist insbesondere keine Verwendung von C₁₂ oder E₁₁ als Gesamtrang.

| k_H | u | dΩ | q | ρ | ℓ₀ | Ω | Ergebnis (hergeleitet) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 14 | 1 | 0 | 1 | 1 | 0 | 17 | fällt |
| 14 | 1 | 1 | 0 | 1 | 0 | 17 | fällt |
| 13 | 2 | 1 | 1 | 2 | 0 | 19 | fällt |
| 14 | 1 | 1 | 1 | 1 | 1 | 18 | Rest R1 |
| 14 | 2 | 1 | 1 | 1 | 0 | 19 | Rest R2 |

**Nachgerechnet:** test.py erzeugt die fünf notwendigen Tupel und entfernt exakt die genannten drei. In beiden Resten gilt k_H=m=14, damit J=HP₁, S=HP₂, C=HP₃; die gemeinsame H-Auswertung ℰ hat Rang 14 (nicht surjektiv auf A⊗H*, Ziel dimension 15).

## 2. Ansatz 2: Konstanz des Transporterraums

### 2.1 Der konstante Raum ist notwendigerweise echt

**Hergeleitet.** Schreibe H₀ für den Raum der Transformationen G:X→A, die für alle Farben φ die Transporterbedingung Gρφ(t)∥ℓφ(t) erfüllen (Schnitt der H_φ über die Farben, als F-linearer Raum in derselben ursprünglichen rechten Koordinate). Auch wenn F ein Funktionenkörper ist, ist H₀ durch Polynomkoeffizienten binär definiert. Setze c=dim H₀≤n.

Auf Ω gilt für G∈H₀:

    G B_tᵀ J₂ = η_t(G) A_t,      η_t∈H₀*.

Denn die beiden A-Spalten sind unabhängig und deren lineare Kombinationen erzwingen denselben Proportionalitätsfaktor an beiden. Die Projektion der vollen Normalensäulen auf H₀* zeigt, dass die N_t⊗η_t den ganzen Raum A*⊗H₀* erzeugen (N_t die binäre Normale der Ω-Stelle). Dies ist die Normalen-Injektivität aus §0, nach Rücknahme gemeinsamer Normierung, nicht eine neue Annahme.

Angenommen, die drei Zeilenformen aller G∈H₀ seien linear abhängig. Dann existiert ein nichtnulliger R₀∈A*⊗H₀, der auf allen rechten Auswertungen null ist. Dies liefert auf Ω mit beiden binären inneren Basisfarben

    R₀(η_t) ∈ F N_t ⊆ A*,

wobei R₀ als Abbildung H₀*→A* gelesen wird: R₀(η_t) annihiliert beide A-Spalten. Folglich liegen alle N_t⊗R₀(η_t) im symmetrischen Teil von A*⊗A*. Ihr Spann müsste wegen des vollen Normalenspanns aber A*⊗im R₀ sein. Ist w≠0 im Bild von R₀, dann enthält dieser Raum b⊗w für ein b unabhängig von w; dieser Tensor ist nicht symmetrisch. Widerspruch.

Daraus folgt

    rank der gemeinsamen rechten Zeilenformen von H₀ = 3c,
    3c≤m.

In der ganzen Klasse n=5, m=14 ist c ≤4. Insbesondere kann H nicht vollständig farbunabhängig sein. Damit ist der in chatgpt-zweiter-rahmen-frobenius.md §4 bedingte Weg über ein *vollständig* konstantes H für dieses Profil nicht der richtige Ansatz: Die Voraussetzung ist mit dem 69er-Rahmen unverträglich. Dies ist ein Grund, die dortige bedingte Kopplung nicht als Ausschluss eines Rests mit k_H=14 einzusetzen.

### 2.2 Der mögliche Fehlerkanal im Rest

**Hergeleitet.** In beiden Resten ist die lineare relation R einzigartig (ρ=1), und Rang R≥2 (K35a). Die formalen Polynomrelationen sind

    ker(H⊗P₂→S) = R P₁                (Dimension 30−27=3),
    ker(H⊗P₃→C) = R P₂ ⊕ F T         (Dimension 50−43=7).

Hier T ein zusätzlicher Kubikvektor, modulo RP₂ eindeutig bis auf Skalar. Die Inklusion der angegebenen Vielfachen und die Multiplikationsinjektivität für R als formalem nichtnulligen Vektor geben die Gleichheiten durch Dimensionsvergleich.

Es sei ℒ=span(Q_R,f), Q_R=Q(R)(a), weil dim ℒ=2 und Q_R∈U⊆ℒ. Wähle einen quadratischen Vertreter F_f von f. Die möglichen linearen Syzygien auf ℒ entsprechen den Paaren (D,E) von Linearformen mit

    D Q(R)+ E F_f ∈ R P₂ + F T.

Sei j die Dimension dieses Syzygienraums, j₀ die Dimension des Teilraums, der schon in RP₂ landet. Offensichtlich j≤j₀+1. Wir zeigen j₀≤1:

Eine solche Syzygie mit E=0 ist unmöglich, nach §1.2. Außenprodukt mit R gibt

    D(R∧Q(R)) + E(R∧F_f)=0.

Beide Keile sind nichtnullig. Für F_f folgt dies daraus, dass R primitive gemeinsame Koordinaten (ggT=1, Rang≥2) hat; würde der Keil null, wäre F_f ein lineares Vielfaches von R und f null. Für Q(R) gilt derselbe Schluss, da Q_R nichtnullig. Würden D,E proportional sein, wäre F_f ein konstantes Vielfaches von Q(R) modulo RP₁, was die Unabhängigkeit von Q_R und f verletzt. Damit sind D,E teilerfremd. Alle Paare können dann aufgrund des festen Quotienten D/E nur skalare Vielfache eines Paares sein. Also j₀≤1, j≤2.

Bei Rang R=3 kann die H-Basis so gewählt werden, dass R=(X₀,X₁,X₂,0,0) in den ursprünglichen Außenvariablen. Die drei Komponenten von R∧Q(R) sind dann X_iX_k(X_i+X_k); sie haben keinen gemeinsamen nichtkonstanten Faktor. Eine formal in RP₂ landende Syzygie würde hingegen wegen ggT(D,E)=1 erfordern, dass E alle Keilkomponenten teilt. Somit j₀=0, j≤1.

Diese Schranke ist stärker als eine Anwendung der Rangabschälung auf den bloßen ersten 3×2-Fehlerraum: dessen Rang zwei schöpft die Spaltendimension schon aus, sodass Abschälung dort keine neue Ecke hinterlässt. Für eine gekoppelte größere Matrixfamilie wurde keine geeignete Maximalrangschranke hergeleitet.

**Hergeleitet (Konstanz-Kern).** Der gemeinsame Kern der Fehlerabbildungen e,e′ auf H ist genau H₀. In der Rückrichtung gibt die Nullheit beider Tripel auf Ω p(h)=bh, auf Y sind sowohl p- als auch q-Werte parallel zum festen linken Punkt. Damit erfüllt dieselbe Abbildung G die Keilbedingung für beide unabhängigen inneren Richtungen und alle Kombinationen. Umgekehrt geben die allfarbigen Transporterbedingungen die beiden Nullfehler sofort.

- R1 (u=1): Auf ker e liegt e′ in U³, und a·e′=0; §1.2 für U=F_ℛ erzwingt e′=0. Somit dim H₀=5−rank(e:H→Syzygienraum(ℒ)), also c≥5−j.
- R2 (u=2): Auf ker e ist e′ in U³=ℒ³ eine lineare Syzygie; dim H₀≥5−2j. Es gilt c≤4 nach §2.1.

Für beide Reste ist j≥1, denn j=0 würde beide Fehler null machen und die ausgeschlossene Konstanz liefern. Bei Rang R=3 folgt j=1. In R1 ist dann c=4, in R2 c∈{3,4}. Bei Rang R=2 bleibt j∈{1,2}; in R1 c∈{3,4}, in R2 wenigstens c≥1 (bei j=1 wenigstens 3).

### 2.3 R1: Die tatsächlich auftretende erste Fehlersyzygie muss den zusätzlichen Kubikgenerator benutzen

**Hergeleitet aus lokalem E₁₁-Mechanismus.** Hier u=1, dΩ=q=1. S_Y=C_Y ist punktinvariant (RP §3), ℒ_Y ist eindimensional und sitzt an einem P₀. Für Y-Punkte P sei D_P der Spann der H-Auswertungszeilen in F⁵. Aus der Fano-Quadrik und Kubikauswertung und S_Y=C_Y folgt

    Σ_P dim D_P = 26,     ∩_P D_P=0.

Rang R=2 oder 3. Sei A_P=R(P)^⊥ und F₀=(im R)^⊥. Dann ist F₀→⊕ A_P/D_P injektiv. Rang R=3 gibt Kapazität Σ dim A_P=28 und zwei fehlende Dimensionen, genau dim F₀=2. Rang R=2 gibt Kapazität 28 plus höchstens eins (ein binärer Nullpunkt von R); dim F₀=3 erzwingt den Nullpunkt und Kapazität 29. In beiden Fällen wird der Verlust exakt durch F₀ ausgeschöpft. Also A_P=D_P+F₀ an jedem P. Bei Rang zwei können R und Q(R) in binärer Außenkoordinatenwahl als (X,Y,0,0,0) und (X²,Y²,0,0,0) geschrieben werden.

Angenommen, **alle tatsächlichen** ersten Fehlersyzygien landen formal in RP₂. Mindestens eine ist nichtnullig (sonst folgt e′=0 wie §2.2). Damit j₀=1. Rang R=3 geht nach §2.2 nicht. Im Rang-zwei-Fall teilt E den Kubik XY(X+Y). Nach binärem Koordinatenwechsel E=X; D und X unabhängig. Dann liefert genau dieselbe Teilrechnung wie chatgpt-e11-f2-letzter-datensatz.md §3:

    Q_R = X(a)(X+Y)(a)h₁,
    f = D(a)(X+Y)(a)h₁.

Alle tatsächlichen e(h) sind proportional zur Syzygie (D,X). Damit sitzt ihr Y-Bild am Punkt P₀ mit X(P₀)=0, Y(P₀)≠0, und X(p(h))=0 dort. Außerhalb P₀ ist p(h) parallel zu a.

Das sind alle Voraussetzungen für die drei binären Rechtsformen aus dem lokalen E₁₁-Argument §§4–5: j=(X+Y)T₁, k=(X+Y)T₂, i=XT₁=YT₂. Ihre Y-Träger sind die jeweils zwei Punkte der drei disjunkten Paare (X,Y)=(0,1),(1,0),(1,1). Sie sind nichtnullig, denn A_P=D_P+F₀; sie sind unabhängig und einzeln binär nach demselben Annullatorargument gegen dim U=1 und K35a. Der Projektionsbeweis §5 schließt die daraus entstehende ⟨2,2,3⟩-Projektion aus (höchstens zwei aktive Produkttypen für drei benötigte Zielrichtungen). Die dortigen 216 Quadriktripel und der Schluss enthalten **keine** Annahme über m=11 oder die übrigen H-Generatoren; hier nur dieser lokale Teil übernommen. Insbesondere wird keine Aussage R₂(11)=55 benutzt. Anders als dort wird **nicht** behauptet, jede formale Kubikrelation liege in RP₂; der Widerspruch galt unter der eben angegebenen Annahme über die tatsächlichen ersten Fehler.

Folgerung: In R1 ist die Projektion des tatsächlichen ersten Fehlerbildes auf

    ker(H⊗P₃→C) / R P₂      (Dimension 1)

surjektiv, vermittelt durch (D,E)↦D Q(R)+E F_f. Mindestens ein Fehler benutzt die zusätzliche Kubikrelation. Für Rang R=3 hat dieses Bild Rang eins und c=4. Für Rang R=2 (binärer Nullpunkt) bleiben tatsächlicher Fehlerrang eins oder zwei, c=4 bzw.3. Das ist die explizite Abweichung vom alten E₁₁-Weg.

## 3. Ansatz 3: Paarbasis, Ω-Rangbudget und die verbleibenden Träger

### 3.1 Ausschluss von π′=1 in der ganzen n=5-Klasse

**Hergeleitet.** Satz I lässt d in verschiedenen Basen wechseln, hält aber n=5, h*=g=0 und d+e=2 fest. Außerdem bleibt k_H als Rang des gemeinsamen rechten Zeilenraums im normierungsfreien H-Raum invariant (Satz P/Keilbeschreibung, m14-Gegenlesung). In jeder Basis u≥1, u≤dΩ+q. Aus |Ω|=15+u+dΩ+q folgt daher |Ω|≥17.

Angenommen β≥26. Wähle die Paarbasis über allen β unabhängigen reinen Pfaden (FA K1–K4). Sie hat mindestens 52 Y-Produkte, also höchstens 17 Ω-Produkte. Das erzwingt Ω=17, u=1, dΩ+q=1, also ℓ₀=0, ρ=1. Die Ausschlussrechnung §1.3 ist unabhängig von d=1 und gilt auch in dieser möglicherweise d=2-Basis. Widerspruch.

    β≤25, d.h. π′≥2.

Diese neue Schranke verwendet keine Ranguntergrenze 65, 60 oder 55.

### 3.2 Exakte Blockzeilen des verbleibenden Profils 14.7

**Hergeleitet aus dem Paarzählungseingang.** In einer Basis mit d=1 sei p die Graphpaarzahl aus der alten Punktblockzerlegung, c₃ die Dreierblockzahl und s₁ die Einzelfaserzahl (nicht die H-Kettengrößen c,s). Es gilt

    y=s₁+2p+3c₃,
    dim C_Y=s₁+p+2c₃,
    ε=2 dim C_Y−y=s₁+c₃,
    p=y−dim C_Y−c₃,    β≥p.

Die Zerlegung ist durch binäre Basiswechsel innerhalb gleicher linker Rang-eins-Matrizen erreichbar; gemäß der Paarzahlgegenlesung und m14-Gegenlesung K3. dΩ=1 in beiden Resten, dim C_Y=27−u. Also:

| Rest | Ω/Y | ε | p | c₃ | s₁ | β | π′ | rechter Ziel-B-Rang |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| R1a | 18/51 | 1 | 25 | 0 | 1 | 25 | 2 | ≥15 |
| R1b | 18/51 | 1 | 24 | 1 | 0 | 25 | 2 | ≥15 |
| R1c | 18/51 | 1 | 24 | 1 | 0 | 24 | 3 | ≥15 |
| R2 | 19/50 | 0 | 25 | 0 | 0 | 25 | 2 | ≥16 |

Die β-Obergrenze kommt aus §3.1. Diese Tabelle beschreibt **notwendige** Block-/Zahlmöglichkeiten in der d=1-Basis. Insbesondere R1b ist nicht dasselbe wie R1a: Bei R1b kommt ein reiner Paarpfad zusätzlich zum Graphpaarspann vor. Ein Wechsel zu einer maximal inaktiven Paarbasis kann d ändern; ich behaupte nicht die simultane Existenz einer maximalen Paarbasis mit d=1.

**Nachgerechnet:** test.py zählt alle c₃∈{0,…,ε} und β∈[p,25]. Genau diese vier Zeilen.

### 3.3 Ziel B und sein Hindernis

**Übernommen:** chatgpt-zweiter-rahmen-frobenius.md §2, §6: bΩ=|Ω|−Rang der ursprünglichen rechten B_t auf Ω; i′≤max(0,bΩ−3). Aus 18 bzw. 19 Ω-Stellen folgen die in der Tabelle angegebenen Ziel-B-Ränge 15 bzw. 16. Diese Ränge konnte ich **nicht** aus den vorhandenen Rahmenbudgets herleiten: Der volle Normalenspann ist Rang 15, doch die Normalen sind quadratische Ausdrücke in den A_t, während Ziel B einen linearen Rang des gemeinsamen B-Spanns verlangt. Die Projektion auf den konstanten Teil H₀ liefert lediglich eine Auswertung A_t⊗η_t(H₀), deren Rang nicht automatisch der Rang der Normalen ist. Auch die Definition des beweglichen H-Raums in der ersten Farbe allein gibt keinen Beweis für diese beiden Ziel-B-Zahlen.

Ein konkretes Beispiel für die fehlende allgemeine Rangbrücke (hergeleitet, kein Algorithmus): Die binären Rahmen [e₁,e₂], [e₂,e₃] und ihre Summe haben gemeinsam Matrizenrang zwei als Spann, aber drei unabhängige Normalen e₃,e₁,e₁+e₂+e₃. Die Rangzahl eines Normalenspanns lässt sich deshalb nicht einfach als untere Rangzahl des Rahmenspan­n­es übernehmen. Eine solche lokale Nichtimplikation ist **keine** Widerlegung von Ziel B für ein echtes 69er-Profil.

## 4. Restregister und nächster Schritt

**Hergeleitet.** Der engste hier erreichte Rest ist die Tabelle §3.2, mit den folgenden zusätzlichen algebraischen Anforderungen:

- immer einzigartiges R (Rang 2 oder 3), T als einzige extra Kubikrelation; k_H=14, u=1 oder 2, dΩ=q=1;
- R1a–c: ein einziger Y-Fehlerpunkt, bei Rang R=2 binärer Nullpunkt. Tatsächlicher erster Fehler muss T benutzen. Bei Rang R=3 genau ein erster Fehlerkanal, dim H₀=4; bei Rang R=2 ein oder zwei Fehlerkanäle, dim H₀=4 bzw.3;
- R2: alle Y-Stellen sind Graphpaare; ℒ=U, eine Frobeniusrichtung und eine zusätzliche Richtung. Die linearen Syzygien auf U haben Dimension maximal 2 (bei Rang R=3 genau1). Kein völlig konstantes H; bei j=1 dim H₀≥3, bei j=2 dim H₀≥1.
- π′=2 in R2 und in R1a/b, π′=3 nur in R1c. In jedem Fall voller Normalenspann 15, der aus H stammende konstante Teil hat 3 dim H₀ unabhängige Zeilenformen.

**Vermutet (mein nächster enger Angriff, nicht ausgeführt):** R1a oder R2 zuerst, weil es dort 25 Graphpaare gibt und nur zwei Defektdimensionen. Stelle den gemeinsamen rohen Fehlerkanal modulo dem festen H₀ auf und erzwinge die zusätzliche Kubikklasse T *gleichzeitig* mit den beiden Nichtnullklassen der übrigen Defekte. Bei R1a sitzt der gesamte Y-Fehler in der Einzelfaser. Das ist wesentlich konkreter als ein genereller Versuch, alle 69er über den zweiten Rahmen zu erfassen. Ziel B als Nebentest an den tatsächlich aufgespannten Ω-Rechtsmatrizen anwenden. Ein Ausschluss von I′ allein würde das Profil ohnehin noch nicht ausschließen.

## 5. Reichweite (nur Randbemerkung)

**Hergeleitet.** Für 14.8 gelten die allgemeine Syzygienfreiheit des Frobenius-Raums bei ρ≤2, der Ausschluss gesättigter U bei ℓ₀=0, das Konstanzverbot und β≤25/π′≥2 unverändert. Die spezifische Kubik-Kerndimension aus §2.2 und die Blockrestliste verwenden d=1; kein Übertrag dieser Tabellen auf d=2.

Für 14.3 gilt das allgemeine Frobenius- und Konstanzlemma, wenn deren jeweilige Voraussetzungen erfüllt sind. n=4 mit m=14 erzwingt allerdings keine Bewegung; 3n≤m. Die numerische Reduktion für n=5 gilt dort nicht. Kein anderer Profiltyp bearbeitet.

## 6. Reproduktion und Abbruch

**Nachgerechnet.** Eigenes test.py (reine Python-Standardbibliothek) enthält:
1. Fano-Ränge und die drei Kubiken;
2. genaue Koeffizientenkontrolle der beiden linearen Syzygiennormalformen über GF(2), GF(4) und 2688 binäre unabhängige D-Paare mit R-Komponenten;
3. vollständige numerische Tupel-/Blockliste, einschließlich der Kontrolle Ω≤17 in d=1- und d=2-Basen.

run.sh setzt PYTHONSAFEPATH=1, führt den Prüfer aus und vergleicht seine Ausgabe mit ref.txt. Die Programme ersetzen die generischen Herleitungen nicht und testen keine hypothetischen Brent-Zerlegungen. Keine Fremdmodelle, kein Lean, keine Änderung der Quellen. Nach drei Ansätzen ist kein vollständiger 14.7-Ausschluss erreicht; hier Abbruch mit dem Rest §4.

