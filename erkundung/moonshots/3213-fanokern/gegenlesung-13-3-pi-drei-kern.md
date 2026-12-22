Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dreierpakete, Normalenpreis und der Ausschluss von π′ = 5 in 13.3

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-13-3-pi-drei-kern.md` (Auftragsnummer `gegenlesung-13-3-pi-drei-kern`).

**Lesestand:** `main` bei `5c60fb8` (Merge von Pull Request #1897). Dots Bericht nennt als eigenen Lesestand `52645b1` (Merge #1895). Der Gegenstand ist an beiden Ständen gleich.

**Gegenstand:** `chatgpt-13-3-pi-drei.md` §§2, 3, 4 und 4.1 (im Folgenden „Dot“). §§5 und 6 lese ich nur mit, wo sie Zahlen aus §§2–4 benutzen. Ihre Programme habe ich laufen lassen, aber nicht beurteilt.

**Kürzel.** Alle Pfade ohne Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.
- GP = `gegenlesung-paarzahl.md`.
- OP = `opus-gegenlesung-produktspann.md`.
- SK = `chatgpt-straffe-kette-13-3.md`.
- PS = `chatgpt-13-3-pi-zwei-schluss.md`.
- G2 = `gegenlesung-13-3-pi-zwei.md`.

Meine Programme liegen unter `gegenlesung-13-3-pi-drei-kern/`.

**Belegarten.** *Hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet. *Nachgerechnet:* mit eigenem Programm belegt. *Übernommen:* Eingang, den der Auftrag ausnimmt. Dort beurteile ich nur den Anschluss.

**Schreibweise.** Dot benutzt den Buchstaben L doppelt: für L = L₀ + L₁ + L₂ ⊆ T und in §3.2 für die binäre Fano-Gerade. Ich schreibe die Gerade als Λ und ihr Annullatorfunktional als f.

## Kurzantwort

1. **Gesamturteil:** Unter den übernommenen Eingängen fällt π′ = 5. Auch die Einschränkungen für π′ = 4 und π′ = 3 tragen:
   - π′ = 4 nur noch mit (u, d_Ω, q_Ω) = (0, 1, 1), zwei Paketen und θ ∈ {1, 2};
   - π′ = 3 nicht mit q_Ω = 0, nicht mit (1, 0, 1), im Zweig (0, 0, 1) nur mit Q = R ≠ P.

   Ich habe keinen falschen Schritt und keine Lücke gefunden, die ein Ergebnis ändert. Mehrere Schritte sind nur skizziert. Ich fülle sie in Teil 1 aus (Präzisierungen P1 bis P6).
2. **Dreierpakete = Dreierblöcke.** In einer Paarbasis über einer reinen Basis von B sind Dots Dreierpakete genau die Dreierblöcke (2;1,1,1) aus GP §4. Pro Punkt gilt t_P = c_P, und die Paarzahl p ist β. Damit wird p = 24 − q_Ω − c zu **c = t = π′ − 1 − q_Ω**. Außerdem ist die Zahl s der Einzelblöcke gleich a_Y − 3t (hergeleitet, an 1539 Punkt-Basis-Paaren nachgerechnet).
3. **Ein ungenannter Eingang.** Dot benutzt dim D_Y = π′ − u in §§2, 3.1 und 4.1, ohne Quelle. In GP stand diese Formel noch als vermutet. Sie folgt aber in zwei Zeilen aus dem übernommenen dim S_Y = 25 − u (P1). Damit trägt sie.
4. **Stichproben.**
   - Exakte Hilfssätze: Fano-Relation, Normalenlemma, Außenzeilenlemma und Kernkonfigurationen für t ≤ 3, alle mit Punktmuster.
   - 228 Basisläufe an künstlichen Modellen, gebaut aus den Hopcroft–Kerr-Zerlegungen m = 5 bis 8 unter `verfahren/` mit eingepflanzten Paketen und Kollisionen, darunter 14 Basisläufe in genau Dots Dreiecksform von §3.1.
   - 32 Läufe mit nichttrivialem generischem H_v über GF(2¹⁶).

   Kein Widerspruch. Der Zweig σ ≠ 0 und die Kollision mit α ≠ 0 kommen in den Modellen nicht vor. Dafür steht nur meine Herleitung.

## Teil 1: Urteile

### 0. Anschluss der übernommenen Eingänge

| Ort bei Dot | Urteil | Begründung |
|---|---|---|
| §1: Paarbasis mit 2β Paargliedern | trägt mit Präzisierung | Die Paare müssen über einer **Basis von B aus reinen Vektoren** gebildet sein (OP (H4)). „Für jeden reinen Pfad“ heißt dann „für jeden reinen Basispfad“. Mehr braucht §2 nicht: Jeder Vektor von B_c ist eine Summe reiner Basispfade, und deren Paarglieder stehen in der Basis. |
| §1 und §2: Paarzahl, Gleichheit dim W = dim M, t-Formel | trägt (Anschluss) | **Hergeleitet:** t = (y − β) − Σ_P dim Z_P, und GP §3 gibt Σ_P dim Z_P = dim W = dim M = 26 − u − d_Ω in jeder Rang-eins-Basis. Mit y = 50 − u − d_Ω − q_Ω und β = 25 − π′ folgt t = π′ − 1 − q_Ω. Die Paarglieder am Punkt P ändern Z_P nicht, weil zwei Glieder denselben Pfad haben. |
| §1: u ≤ 1 für π′ ≥ 3 | trägt | **Hergeleitet:** u = 2 erzwingt d_Ω = q_Ω = 1 (u ≤ d_Ω + q_Ω) und β ≥ 23, also π′ ≤ 2. Wie GP §5. |
| §§2, 3.1, 4.1: dim D_Y = π′ − u | trägt mit Präzisierung (P1) | Bei Dot ohne Quelle. **Hergeleitet:** dim S_Y = 25 − u ist übernommen (SK §2.1). S_Y ist bis auf eine Diagonale die Einschränkung von K′ = {(ψ(z(t)))_t} auf Y (GP §1). Seine Dimension ist daher der Rang der Y-Pfade. Die Paarglieder tragen ganz B, die aktiven Y tragen D_Y. Also ist dim S_Y = β + dim D_Y und u = π′ − dim D_Y. Das ist der Schluss aus PS §1, ohne die Zahl 23. |
| §3.2: k_H = 12 und ℰ surjektiv bei u = 0 | trägt (Anschluss) | Lemma D gibt k_H ≥ 12 − u (übernommen), und k_H ≤ 3n = 12. Die normierungsfreie Form von H_v stammt aus OP Teil 1, Teil n. |
| §3.3: f₁ = 1 | trägt (Anschluss) | Lemma S mit f_j = 2j − 1 bei j = 1 (übernommen). |

### 1. §2: Der gemeinsame Kern der drei Nullfarben

| Schritt | Urteil | Begründung |
|---|---|---|
| Relationsraum T = ⊕_P T_P, Dimension t | trägt | Siehe §0. Eine lokale Relation am Punkt P benutzt nur Paarpfade an P. |
| Summen einer festen Nullfarbe haben keinen Pfad in B, auch über mehrere Punkte | trägt | **Hergeleitet:** Mit fester innerer Richtung κ ist Π auf (A ⊗ κ) ⊗ X² eine Isomorphie auf die zwei sichtbaren Kanäle (**nachgerechnet**, L1). Ein Pfad b ∈ B mit Nullkanal c′ ist die Summe reiner Basispfade. Deren Paarglieder mit Nullfarbe c′ haben dieselbe Linksrichtung. Gleichheit der Pfade gibt also Gleichheit der Tensoren, gegen die Basisunabhängigkeit. Nichtpaarige Y sind aktiv nach OP (K3). |
| Gruppensumme an einem Punkt ist ein Rang-eins-Y mit zwei aktiven Farben | trägt | **Hergeleitet:** Gleiche Linksmatrix P κᵀ, also addieren sich die Rechten. Ist eine sichtbare Komponente in B_c, so liegt die andere einzeln in V und ist rein, also in B. Dann läge der ganze Pfad in B. |
| Jede Relation trifft alle drei Nullfarben; Projektion auf jede Nullfarbe injektiv | trägt | **Hergeleitet:** Eine Gruppe allein widerspricht der Injektivität. Bei zwei Gruppen mit den Nullfarben c′ und c″ ist die Summe im Kanal c′ allein die aktive Komponente der Gruppe c″. Eine Relation ohne aktive Y ist eine Relation unter reinen Basispfaden, also null. |
| Basiswechsel zu Paketen, rohe Pfadsumme null, Rest a_Y − 3t | trägt | **Hergeleitet:** Die Koeffizientenvektoren einer Basis von T_P sind pro Linksmatrix unabhängig (Injektivität). Also kann man innerhalb jeder Linksmatrix die Gruppensummen als Basisvektoren wählen. Die Restsumme in Farbe c liegt in P ⊗ W_{P,c} und wird mit dem Paarglied gleicher Linksmatrix abgezogen. a_Y = y − 2β = 2π′ − u − d_Ω − q_Ω. |
| F_c, Paarungen in D, dim D_Pakete = 2t − Σ dim L_c + dim L, θ_Pakete = t − dim L | trägt | **Hergeleitet:** Das Paketbild ist das Bild von {(a_c) ∈ T³ : Σ a_c = 0} unter (F_c). Der Kern ist {(l_c) ∈ ∏ L_c : Σ l_c = 0} mit Dimension Σ dim L_c − dim L. Für θ: D ↪ ⊕ D_c/B_c, und bei voller Paketquelle ist D_c/B_c = F_c(T). **Nachgerechnet:** Die Formel stimmt direkt gezählt (L6, alle Punktmuster für t ≤ 3) und in 125 Modellbasen. θ = t − dim L stimmt in 75 Modellbasen mit voller Paketquelle. |
| L_c paarweise trivial | trägt | **Hergeleitet:** a ∈ L_c ∩ L_{c′} macht die Summe der Paket-Y mit Nullfarbe c″ über a zu einem Pfad in B. **Nachgerechnet** in allen Modellbasen. |
| Kein e_i in L; F_c injektiv auf T_P | trägt mit Präzisierung (P2) | **Hergeleitet, etwas stärker:** Für jedes a ∈ L ist (F_c(a), 0, 0) ∈ D. Die Klasse F_c(a) wird also von einem Vektor aus V ∩ Kanal c getragen. Hat sie einen **Rang-eins-Vertreter**, so liegt dieser in B_c, also ist F_c(a) = 0. Für a ∈ T_P ist die c-Komponente ein einziger Tensor P ⊗ ρ. Daraus folgt **L ∩ T_P = 0 für jeden Punkt P**, also auch e_i ∉ L und L_c ∩ T_P = 0. Dots Satz „Sein Vertreter in Farbe c ist ein einfacher nichtreiner Tensor“ ist genau dieser Schluss für a = e_i. Wichtig: B_c ist nur der von **reinen Tensoren** aufgespannte Teil von V ∩ Kanal c (Fable §6.1). Deshalb kann L ≠ 0 überhaupt vorkommen. |
| t = 2: Paketdefektrang 4; Ausschluss von π′ = 3, q_Ω = 0 und π′ = 4, (1, 0, 1) | trägt | **Hergeleitet:** dim L ≤ 1, weil L kein e_i enthält. Bei dim L = 1 ist höchstens ein L_c = L. Also Rang 4 > 3 = dim D bei π′ = 3, q_Ω = 0. Bei (1, 0, 1) ist a_Y = 6 = 3t, also D_Y = D_Pakete mit Dimension 4 ≠ π′ − u = 3. **Nachgerechnet:** L6 für t = 2 mit beiden Punktmustern, stets Rang 4. Dots `kernels(t)` in `budget.py` lässt die Punktbedingung weg. Seine Liste ist eine Obermenge und enthält beim Rang 5 dieselben sechs Konfigurationen. |

### 2. Dreierpakete und Dreierblöcke (Prüfauftrag aus dem Auftrag)

**Hergeleitet.** In der Paarbasis über einer reinen Basis von B gilt:
- Die β Paare liefern β unabhängige reine Vektoren, jeweils in einem Z_{P,i} ∩ Z_{P,j}. Also ist p ≥ β. Mit β ≥ p aus OP §4 folgt **p = β**.
- Pro Punkt ist p_P = Σ_{i<j} dim(Z_{P,i} ∩ Z_{P,j}) gleich der Zahl der expliziten Paare an P. Ein weiterer Vektor im Durchschnitt wäre eine Relation zwischen zwei Gruppen, und §2 schließt sie aus.
- Mit y_P = 2p_P + s_P + 3c_P und dim Z_P = p_P + s_P + 2c_P ist dim T_P = (y_P − p_P) − dim Z_P = c_P.

Ein Paket sind drei Y an P, je eine innere Richtung, mit Pfaden, die eine Ebene aufspannen und sich zu null summieren. Das ist der unzerlegbare Summand (2;1,1,1) des Köchers D₄. Die Zerlegung ist nach Krull–Schmidt bis auf Isomorphie eindeutig. Dots Normierung ist dieselbe blockdiagonale Basiswahl innerhalb gleicher Linksmatrix wie in GP §4. **Die Dreierpakete sind also die Dreierblöcke.**

**Zahlen.** Aus p = 24 − q_Ω − c und p = β = 25 − π′ folgt c = π′ − 1 − q_Ω = t. Die Einzelblöcke s = ε − c = 3 − π′ − u − d_Ω + 2q_Ω sind genau a_Y − 3t, also Dots „übrige Y“. Im Einzelnen:

| Fall | t = c | a_Y − 3t = s |
|---|---|---|
| π′ = 5 | 3 | 0 |
| π′ = 4, (0, 0, 1) | 2 | 1 (die siebte Y) |
| π′ = 4, (0, 1, 1) | 2 | 0 |
| π′ = 3, (0, 0, 1) | 1 | 2 (zwei Einzel-Y) |
| π′ = 3, (1, 0, 1) | 1 | 1 |
| π′ = 3, (0, 1, 1) | 1 | 1 |
| π′ = 3, (1, 1, 1) | 1 | 0 |

Die Schranke c ≤ ε fügt nichts hinzu. Alle Fälle in Dots Liste erfüllen sie.

**Nachgerechnet** (`k2_modelle.py`):
- In 1539 Punkt-Basis-Paaren ist dim T_P gleich der D₄-Dreierzahl c_P aus Durchschnittsdimensionen.
- Die expliziten Paare an P sind stets Σ p_ij.

### 3. §3.1: Die Dreiecksform

| Schritt | Urteil | Begründung |
|---|---|---|
| Pakete erzeugen D | trägt | Mit P1: dim D_Y = 5, a_Y = 9 = 3t. |
| Σ dim L_c − dim L = 1 ⇒ dim L = 2, L = Paritätsebene, drei verschiedene Geraden, θ = 1 | trägt | **Hergeleitet:** dim L ∈ {0, 1} gibt höchstens Σ dim L_c − dim L = 0. dim L = 3 enthält e_i. Eine Ebene ohne e₁, e₂, e₃ ist ker(1,1,1). **Nachgerechnet** (L6): Rang 5 bei t = 3 hat genau sechs Konfigurationen, alle mit θ = 1, den Kernen (1,1,1), dim L = 2 und **drei verschiedenen Punkten**. |
| Drei Paketpunkte verschieden; eine Kollision in jeder Farbe | trägt | Folgt aus P2. |

**Nachgerechnet:** Diese Form existiert als lineare Algebra. In 14 Basisläufen an Modellen der Typen A-col und A-tri (m = 5 bis 8) gilt θ = 1, mit drei Paketen und drei Kollisionen, und alle Aussagen von §2 halten. Dort ist aber n = dim H_v = 0. Der Ausschluss liegt also ganz in H_v (n = 4, k_H = 12) und in den Zahlen 28 > 26.

### 4. §3.2: Ein binärer Auswertungsraum bei θ = 1

| Schritt | Urteil | Begründung |
|---|---|---|
| H_v, ℰ, Keilform Σ_c λ_c ℓ_c ∧ ℰ(ρ_c) | trägt (Anschluss) | OP Teil g: ℓ_v ρ_vᵀ = Σ λ_c z_c. Die Bedingung φ(ρ_v) ∥ ℓ_v ist ℓ_v ∧ φ(ρ_v) = 0, linear in z(t). Reine Pfade geben ℰ(r) ∈ P ⊗ H_v*. |
| Surjektor D_c/B_c → T/L; Kern einfarbig realisiert; w_c tötet Kern und B_c | trägt | **Hergeleitet:** D_c/B_c = F_c(T) ≅ T/L_c → T/L. Für a ∈ L ist (F_c(a), 0, 0) ∈ D (P2), und λ_c w_c verschwindet darauf. **Nachgerechnet:** Einfarbige Realisierung in 204 Fällen, w_c(B_c) = 0 in allen 32 Läufen mit n ≥ 1. |
| Eine Richtung σ = λ_c w_c(·); aktive Produkte haben genau zwei Paritätsfarben | trägt | **Hergeleitet:** Realisierte Klassen haben gerade Parität, weil Σ a_c = 0. Jede Paket-Y liefert ein Paar mit Parität (1, 1), denn e_i ∉ L. Eine Rang-eins-Komponente mit Parität null liegt in B_c (P2). **Nachgerechnet:** Genau zwei Paritätsfarben bei 363 aktiven Produkten. λ₀w₀ = λ₁w₁ = λ₂w₂ in allen 32 Läufen über GF(2¹⁶) mit zufälligem v. |
| σ ≠ 0 ⇒ alle aktiven linken Werte auf einer Geraden Λ | trägt | **Hergeleitet:** Für jede Paritätskomponente gilt ℓ ∧ σ = λ_c ℓ ∧ ℓ ∧ ℰ(ρ) = 0. Der Annullator einer Nichtnull-σ ∈ Λ²A_F ⊗ H* ≅ A_F* ⊗ H* hat Dimension ≤ 2. Seine binären Punkte bilden einen F₂-Raum der Dimension ≤ 2. Zwei verschiedene Paketpunkte legen ihn fest. Nebenbei: Bei π′ = 5 müssten dann alle drei Paketpunkte auf Λ liegen. |
| ℰ(r) ∈ Λ_F ⊗ H*, K = ker(fℰ) ∩ X, aktive Produkte verschwinden rechts modulo K | trägt | **Hergeleitet:** ℓ ∧ a ∈ Λ²Λ_F genau dann, wenn a ∈ Λ_F (für 0 ≠ ℓ ∈ Λ). Die dritte Rechte ist die Summe der beiden anderen. Reine Rechte an Punkten von Λ liegen in K. |
| Inaktive Ω zerfallen projiziert in Paarglieder; (B₀ + B₁ + B₂) + A ⊗ K = A ⊗ X | trägt mit Präzisierung (P3) | **Hergeleitet:** Die Zerlegung (p, q) = (q, q) + (p + q, 0) bei verschwindender Rechte ist richtig (**nachgerechnet**, L2, 882 Fälle). Der Satz „Ausgabeanteil = Spann der Paardifferenzen“ braucht ein Argument. Es lautet: Eine Kombination projizierter Paarglieder mit Bild null zerfällt nach reinem Kanal c und nach den zwei Nullfarben. Auf jeder festen Linksrichtung ist Π injektiv (L1). Also ist sie τ(Σ_c s_c) mit s_c ∈ B̄_c. Weil τ(A ⊗ X̄) im projizierten Spann liegt und τ injektiv ist, folgt A ⊗ X̄ = Σ B̄_c. Die Gleichung braucht keine Farbdirektheit. |
| 3 dim M_f ≤ 13, dim M_f = 4, binäre Basis F-unabhängig | trägt | **Hergeleitet:** (id ⊗ fℰ)(B^E) = A ⊗ M_f hat F₂-Dimension 3 dim M_f (Koordinaten getrennt). ℰ∘(f ⊗ id) bildet in ℰ(X) mit F₂-Dimension ≤ 13 ab. Surjektivität gibt dim M_f ≥ 4. |
| Die reinen Rechten an Punkten außerhalb Λ spannen X | trägt mit Präzisierung (P4) | Dot skizziert das nur („vollständige Multiplikation auf einer Außenzeile“). **Hergeleitet, vollständig:** Sei g: X → F₂ null auf allen diesen Rechten. Für jedes Basisprodukt und jede Farbe gilt f(ℓ_c) g(ρ_c) = 0. Bei Aktiven ist f(ℓ_c) = 0. Bei Paaren und Inaktiven ist jede Komponente rein, und entweder ist der Punkt in Λ oder die Rechte in ker g. Aus den drei Farbbedingungen folgt (f(ℓ₁), f(ℓ₂)) ⊗ (g(b₀), g(b₁)) = 0 (**nachgerechnet**, L3, alle 16 Fälle). Also verschwindet das Funktional N ⊗ m ↦ (f ⊗ g)(N) · μ(m) auf allen Basisprodukten, für jedes μ auf F₂² ⊗ F₂². Auf τ(n ⊗ x) = n ⊗ x ⊗ J mit μ(J) ≠ 0 ist es f(n) g(x). Da R ⊇ τ(E), folgt g = 0. |
| Außenkoordinaten von ℰ(r) in M_f; γ/λ_c ∈ M_f für zwei Farben; Widerspruch | trägt | **Hergeleitet:** ℰ(X) ⊆ A ⊗ M_f. In der binären Basis (P, Q, N) mit Λ = ⟨P, Q⟩ ergibt jede Lage von ℓ ∈ Λ (P, Q oder P + Q) γ/λ_c ∈ M_f. Zwei verschiedene, F-proportionale Elemente (λ₀/λ₁ = u₀/u₁ ∉ F₂) einer binären Spanne mit F-unabhängiger Basis gibt es nicht. |
| σ = 0 ⇒ H_v binär, ℰ binär mit Kerngerade, ℰ(ρ_c) = ℓ_c ⊗ α mit gemeinsamem α auf Ω | trägt | **Hergeleitet:** σ = 0 heißt, dass die Bedingung farbweise gilt. Das sind binäre Gleichungen an φ, also H_v = H_bin ⊗ F. Binärer Rang 12 gibt einen Kern der Dimension 1. **Nachgerechnet:** In allen 32 Läufen mit n ≥ 1 (B1phi und C2) ist σ = 0, die binäre Lösungsmenge hat genau die Dimension n, und ℰ(ρ_c) = ℓ_c ⊗ α gilt für jedes Basisprodukt, auf Ω mit gemeinsamem α. |

### 5. §3.3: Der Normalenpreis

| Schritt | Urteil | Begründung |
|---|---|---|
| U_c ⊆ Sym²(A) ⊗ M; die sieben P² mit der einen Relation | trägt | **Nachgerechnet** (L4): Rang 6, Relation 1111111. U_c ist symmetrisch in allen Modellläufen. |
| Voller Normalenspann A* ⊗ M aus Brent | trägt | **Hergeleitet:** Der Kreuzblockkeil ist auf τ(A ⊗ (A ⊗ M)) surjektiv auf Λ²A ⊗ M. Y liefert null, Ω liefert (p ∧ q) ⊗ α_ω mit ℓ_c² ⊗ α_ω ∈ U_c. Dafür ist ℰ surjektiv nötig, bei Dot ist das k_H = 12. **Nachgerechnet:** voller Normalenspann in allen 96 Farbläufen mit surjektivem ℰ. |
| 3 dim N ≤ 2 dim U, genauer Normalenrang ≤ 2 dim U − 9s | trägt | **Hergeleitet** wie bei Dot. **Nachgerechnet** (L5): dim U = Σ dim N_P − s und die Ungleichung gelten in allen 5⁷ Tupeln für n = 2, allen 2⁷ für n = 1 und je 30 000 zufälligen für n = 3, 4. Die Schranke ⌈3n/2⌉ wird erreicht. Bei n = 4 gibt es dim U = 6 durch drei paarweise komplementäre Ebenen an drei nichtkollinearen Punkten. |
| Kollision: Σ_R R ⊗ w_R = 0, alle η_R = α | trägt | **Hergeleitet:** ℰ(w_R) ∈ R ⊗ M für reine und für die zwei Paketkomponenten (farbweise Bedingung). Die einzige Fano-Relation gibt gleiche η_R. **Nachgerechnet** in den C2-Modellen: Alle sieben η_R sind gleich. |
| α = 0 höchstens in einer Farbe | trägt mit Präzisierung (P5) | **Hergeleitet:** Bei α = 0 ist w_P = w_Q = k die Kerngerade, und ein weiteres R hat einen reinen Pfad R ⊗ k. Zwei Farben gäben zwei reine Pfade über ⟨k⟩ in verschiedenen Kanälen, gegen f₁ = 1. Die Darstellung Σ_R R ⊗ w_R ist nicht eindeutig. Gibt es in B_c eine volle Fano-Relation reiner Pfade, verschiebt sie α um ein festes η. Das Argument braucht aber nur: In höchstens einer Farbe gibt es **irgendeine** Darstellung mit α = 0, die anderen Farben haben in jeder Darstellung α ≠ 0. **Nachgerechnet:** 5 Kollisionen mit α = 0 in den C2-Modellen, jeweils mit einem reinen Pfad über ker ℰ. |
| α ≠ 0 ⇒ dim U_c ≥ 6 + ⌈9/2⌉ = 11 | trägt | **Hergeleitet:** Sym²A ⊗ ⟨α⟩ ⊆ U_c. Das Lemma im Quotienten N/⟨α⟩ der Dimension 3 gibt dim Ū_c ≥ 5. **Nachgerechnet** (L5): Für n = 2 und n = 3 wird 6 + ⌈3(n − 1)/2⌉ erreicht. Für n = 4 fand die Zufallssuche 12, nicht 11. Die Schranke 11 genügt aber für Dot. |
| Σ dim U_c ≥ 28 > 26 = Σ dim D_c | trägt | θ = 1 gibt Σ dim D_c = 26. Eine Projektion erhöht keinen Rang. |

### 6. §4: π′ = 4

| Schritt | Urteil | Begründung |
|---|---|---|
| u = 0, q_Ω = 1; Pakete erzeugen D | trägt | §1 mit P1. |
| θ = 2 verträgt keine siebte Y | trägt | **Hergeleitet:** Bei L = 0 sind die Defektklassen mit Nullkomponente c genau {0, Y_{1,c}, Y_{2,c}, Summe}. |
| θ = 1, genau ein L_c; siebte Y hat Nullfarbe c, Klassen e₁ und e₂, liegt nicht bei P oder Q; drei Kollisionen | trägt mit Präzisierung (P6) | **Hergeleitet:** Für c′ ≠ c ist die Menge mit Nullkomponente c′ wieder zweidimensional: a_{c′} = 0 erzwingt a_c = a_{c″}, und F_{c″}(e₁ + e₂) ≠ 0. Also bleibt Nullfarbe c. Die Tupel (e₁ + e₂, a, a + e₁ + e₂) mit a ∈ {0, e₁ + e₂} haben nur eine aktive Farbe, das ist nicht erlaubt. Bei P (oder Q) hätte die Summe mit Y_{1,c} nur die Komponente F_{c″}(e₁ + e₂) ≠ 0. Dot nennt diese beiden Zwischenschritte nicht. **Nachgerechnet:** 18 Basisläufe an Modellen der Typen C und C2 in genau dieser Form erfüllen §2 und §3.2. In den C2-Läufen mit n = 1 ist σ = 0, und die Kollisionsaussagen gelten. |
| Rest: (0, 1, 1), zwei Pakete, θ ∈ {1, 2} | trägt | L6. |

### 7. §4.1: π′ = 3

| Schritt | Urteil | Begründung |
|---|---|---|
| (1, 0, 1) fällt | trägt | **Hergeleitet:** t = 1, L = 0, dim D_Y = 2 = D_Pakete. Die Paketebene hat je Nullfarbe genau eine Klasse. |
| (0, 0, 1): Nullfarben der Einzel-Y verschieden | trägt mit Präzisierung | Bei Dot nur in Klammern. **Hergeleitet:** Bei gleicher Nullfarbe c wäre D^{(c)} = {d : d_c = 0} zweidimensional. Es enthielte Y_{1,c}, Z₁ und Z₂, und eine Summe gleicher Nullfarbe läge in B. |
| Klassen außerhalb der Paketebene; Summe in der Ebene; Farbwerte; Q, R ≠ P | trägt | **Hergeleitet:** D/Ebene ist eindimensional. Die Summe hat beide Farben 1 und 2 aktiv, ist also Y_0. Z_Q ≡ Y_2 ist ausgeschlossen, also ist der neue Wert in Farbe 0 vom Paketwert verschieden. Bei Q = P hätte Z_Q + Y_2 nur eine aktive Farbe. |
| θ = 1, eine Parität, §3.2 überträgt sich | trägt | **Hergeleitet:** D ist dreidimensional in einem vierdimensionalen Raum. Die einzige Relation ψ ist 1 auf f₀, f₁, f₂ und g. Der Kern in Farbe 0 ist ⟨f₀ + g⟩, einfarbig realisiert durch Y₂ + Z_Q. Paritätspaare in allen Farben, zwei verschiedene Punkte P, Q. |
| Q ≠ R fällt (28 > 26); also Q = R ≠ P | trägt | Wie §5. |
| Genau eine der zwei Kollisionen liegt über ker ℰ; reiner 60er mit vier faktorisierten H-Abbildungen | trägt (Strukturaussage, nur skizziert) | **Hergeleitet:** In der α = 0-Farbe ist die Defektklasse P ⊗ k. Modulo ⟨k⟩ verliert diese Farbe mindestens zwei Dimensionen (R ⊗ k und P ⊗ k). Dann ist Σ dim D̄_c ≤ 24 = dim V̄, also θ̄ = 0. Kein Widerspruch: k̄_H = 12 ≤ 12. Dot benutzt die Aussage für keinen Ausschluss. |

## Stichproben (was die Programme tun)

`gegenlesung-13-3-pi-drei-kern/run.sh` ruft zwei Programme auf. Python 3, nur Standardbibliothek. Laufzeit etwa eine Minute. Die Ausgaben stehen in `k1_lemmata.txt` und `k2_modelle.txt`.

**`k1_lemmata.py`** (exakt):
- **L1:** ker Π = τ(E). Die Paarsumme liegt in τ(E). Π ist injektiv auf (A ⊗ κ) ⊗ X², für m = 2, 3 erschöpfend.
- **L2:** Zerlegung der Ω mit einer Nullrechten.
- **L3:** Außenzeilenlemma.
- **L4:** Fano-Relation.
- **L5:** Normalenlemma mit Minima.
- **L6:** alle Kernkonfigurationen (L₀, L₁, L₂) für t ≤ 3 und alle Punktmuster, mit direkter Rangzählung.

**`k2_modelle.py`.** Eine Hopcroft–Kerr-Zerlegung aus `verfahren/` (m = 5 bis 8, beim Laden gegen alle Brent-Gleichungen kontrolliert, θ = 0) bekommt eingepflanzte Pakete. Das sind drei Y an einem Punkt mit roher Pfadsumme null. Kollisionen erzwinge ich über (P_i + P_j) ⊗ a ∈ B_c. R = Π⁻¹(V) wird von den Produkten, τ(E) und den Y erzeugt.

Modelltypen:
- A: Dreiecksform von §3.1.
- B: freie Pakete.
- C: Form von §4 mit siebter Y.
- A2, C2, B1phi: wie A, C und ein Einzelpaket. Alle Werte sind mit einer binären φ ∈ H_HK verträglich, damit n ≥ 1. Die Dreiersumme τ(P ⊗ (v₀ + v₁ + v₂)) ist modulo B^E unabhängig.

Je Modell bilde ich drei Paarbasen über einer reinen Basis von B:
1. maximal inaktiv;
2. erst die gepflanzten Y, dann die Inaktiven;
3. ein Teil der Inaktiven.

Dann kontrolliere ich alle Aussagen von §2 und, bei θ = 1 mit voller Paketquelle, die Mechanik von §§3.2 bis 3.3 mit generischem H_v über GF(2¹⁶).

**Befund am Rand (hergeleitet, nachgerechnet).** In maximal inaktiven Basen der Modelle ist stets t = 0. Dort füllt der inaktive Teil ganz Π⁻¹(B), und es gibt nur π′ aktive Produkte. Im 64er erzwingt erst κ₀ ≤ 13 mindestens 1 + 2π′ Aktive. Dots §2 braucht aber nur eine Basis, die alle Paare enthält. Deshalb sind die Basen 2 und 3 legitime Prüffälle.

**Grenzen.** Die Modelle sind keine 64er. Sie prüfen die lineare Algebra, nicht die Zahlen 25, 26 und 13. Der Zweig σ ≠ 0 und Kollisionen mit α ≠ 0 kamen in Modellen mit n ≥ 1 nicht vor. Modelle in Dreiecksform hatten stets n = 0. Für diese Teile steht nur die Herleitung in §§4 und 5.

**Dots Programme.** `chatgpt-13-3-pi-drei/run.sh` lief mit `PYTHONSAFEPATH=1` in 160 s durch: „Alle acht Referenzausgaben stimmen.“, Rückgabecode 0. Beurteilt habe ich davon nur die Zeile „Packet dimensions“ aus `budget.py`, siehe §1.

## Gesamturteil

**π′ = 5 fällt unter den übernommenen Eingängen.** Dazu gehören die Paarzahl mit dim W = dim M (GP), Lemma S mit f₁ = 1, Lemma D mit k_H = 12 bei u = 0 und die normierungsfreie Form von H_v (OP). Die Kette lautet:
1. Dreiecksform (§3.1).
2. σ ≠ 0 ist unmöglich (§3.2). Dafür zählt die Präzisierung P4.
3. Bei σ = 0 ist H binär.
4. Normalenpreis Σ dim U_c ≥ 28 > 26.

Jeder Schritt trägt. Die Präzisierungen P1 bis P6 ergänzen fehlende Zwischenschritte. Keine ändert ein Ergebnis.

**Die Einschränkungen für π′ = 4 und 3 tragen.**
- π′ = 4: nur (0, 1, 1), zwei Pakete, keine weitere aktive Y, θ ∈ {1, 2}.
- π′ = 3: q_Ω = 1, und (u, d_Ω) ∈ {(0, 0), (0, 1), (1, 1)}. Im Zweig (0, 0, 1) ist Q = R ≠ P, eine Kollision liegt über der Kerngeraden von ℰ, und es gibt einen reinen 60er-Quotienten.

Dots Dreierpakete sind die Dreierblöcke von GP §4. Seine Zahlen passen zu p = 24 − q_Ω − c mit c = t und s = a_Y − 3t.

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet: §3.2 überträgt sich auf θ = 2 mit einer zweidimensionalen Keilabbildung.** Dot schreibt in §6, für θ = 2 stehe „die gemeinsame eindimensionale Skew-Abbildung“ nicht zur Verfügung. Bei L = 0 ist aber D_c/B_c ≅ T für jede Farbe, und w_c tötet B_c. Die realisierten Tupel (a, a, 0), (a, 0, a) und (0, a, a) für jedes a ∈ T geben dann λ₀w₀F₀ = λ₁w₁F₁ = λ₂w₂F₂ =: σ als lineare Abbildung T → Λ²A_F ⊗ H*. Ich erwarte, dass derselbe Annullator- und Binärschluss auf jedes σ(a) ≠ 0 angewandt H binär macht. Das gilt für den offenen Zweig π′ = 4, (0, 1, 1), θ = 2 und für π′ = 3 mit L = 0. Danach greift der Normalenpreis farbweise. Nicht ausgeführt.
2. **Vermutet: Ein Normalenpreis mit Punktlage ersetzt die fehlende zweite Kollision bei π′ = 4, θ = 1.** Dort gibt §3.3 nur 11 + 6 + 6 = 23 ≤ 26. In L5 wird das Minimum 6 bei n = 4 nur von drei paarweise komplementären Ebenen an drei **nichtkollinearen** Punkten erreicht. U_c muss aber auch die Bilder aller reinen Pfade von B_c enthalten, und deren rechte Werte spannen nach §3.2 ganz X. Lässt sich daraus dim U_c ≥ 8 für die kollisionsfreien Farben zeigen, folgt 11 + 8 + 8 = 27 > 26 im Fall α ≠ 0. Der Fall α = 0 bliebe getrennt. Das ist eine kleine, endliche Frage über Unterräume von Sym²(F₂³) ⊗ F₂⁴ mit Nebenbedingung.
3. **Vermutet: Im Restzweig π′ = 3, (0, 0, 1), Q = R ≠ P macht der 60er-Quotient ℰ̄ zur Isomorphie.** Mit m̄ = 12 und k̄_H = 12 ist ℰ̄: X̄ → A ⊗ M bijektiv. Dann trägt X̄ eine Produktstruktur A ⊗ F₂⁴, und alle reinen Rechten am Punkt P liegen im vierdimensionalen Raum ℰ̄⁻¹(P ⊗ M). Das ist eine starke Normalform für einen reinen binären 60er. Lemma S (f₄ = 7) über diesen sieben Vierer-Räumen könnte mit β̄ = 24 schon zu eng sein. Nicht nachgerechnet.

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Rechenblöcke.** Sechs von höchstens sechs, jeder unter 30 Minuten (2026-12-21, UTC). Die Blöcke 1 bis 3 habe ich vor 22:11 gestartet.
1. `k1_lemmata.py`, 48 s.
2. Erster Lauf von `k2_modelle.py`. Ergebnis: t = 0 in allen maximal inaktiven Basen. Daher der Umbau auf drei Basistypen. Dauer nicht gemessen, unter der gesetzten Grenze von 1700 s.
3. Zweiter Lauf von `k2_modelle.py` mit Paketbasen. Dauer nicht gemessen, unter derselben Grenze.
4. Dots `run.sh`, 160 s, Start 22:11:05.
5. Mein `run.sh`, 58 s, Start 22:11:46. Die φ-verträglichen Modelle hatten noch nie volle Paketquelle.
6. Mein `run.sh` in der Endfassung, 63 s, Start 22:14:05. Ausgabe wie abgelegt.

Kein Lauf zeigte einen Widerspruch zu Dot.

**Eigene Dateien.** `gegenlesung-13-3-pi-drei-kern/`: `gemein.py`, `k1_lemmata.py`, `k2_modelle.py`, `run.sh`, `k1_lemmata.txt` und `k2_modelle.txt`. Eigener Code. Die Lese- und Pfadkonventionen entsprechen meinem früheren `gegenlesung-paarzahl/gemein.py`, aus dem ich auch die GF(2¹⁶)-Arithmetik übernommen habe. Kein Code aus Dots Ordner.

**Gelesen.**
- Regeln und Auftrag: `CLAUDE.md` (eingeblendet) und der Auftrag.
- Gegenstand: Dots Bericht ganz, mit Schwerpunkt §§1 bis 4.1. §§5 und 6 nur mitgelesen.
- Eingänge:
  - GP ganz und OP ganz;
  - PS §§1 und 3 (Anfang bis „reiner Kernausschnitt“);
  - in `fable-beweisarchitektur-m13.md` die Definitionen von Hülle und Paarraum (§§4 und 6.1, per Suche);
  - Fundstellen von „D_Y“ in PS, `chatgpt-13-3-pi-zwei-rest.md` und G2.
- Programme: Dots `README.md`, `run.sh`, den Anfang von `budget.py` (bis `sides`) und `refs/budget.txt` (Anfang). Ferner OPs `paare.py`, nur um Konventionen abzugleichen.

`STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. `versuche/` habe ich nicht geöffnet, weil ich keinen eigenen Beweisansatz begonnen habe. Die Ideen in Teil 2 sind nicht ausgeführt.

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. GP und G2 sind meine eigenen früheren Gegenlesungen. GP Teil 2 Punkt 1 hatte erwartet, dass π′ = 5 und π′ = 4 an den Dreierblöcken fallen. Das ist eine Vorprägung in Richtung von Dots Ergebnis. Ich habe deshalb jeden Schritt einzeln nachgerechnet, statt ihn an dieser Erwartung zu messen. Andere Urteile zu Dots Bericht kenne ich nicht.

**Verbrauch.** Ein Agent (ich), keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Rechenzeit der vier gemessenen Blöcke zusammen etwa 5,5 Minuten. Die Gesamtdauer der Sitzung habe ich nicht gemessen.
