Außerhalb der Stufen, ungeprüft, kein Status.

# opus-projektion-lifts · Nachbau der Projektionsschritte von C₁₂ Nr. 2 und Gegenlesung des E₁₁-Zwillings

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-projektion-lifts.md](auftrag-opus-projektion-lifts.md), Auftragsnummer `opus-projektion-lifts`. **Lesestand:** [`61d8019e3b2fd2200a1963aff6b8ad54861677f3`](https://github.com/Justus42/matmul-rank-n2m/commit/61d8019e3b2fd2200a1963aff6b8ad54861677f3) auf `main`, der Merge mit dem Auftrag.

**Gegenstand.**
- **V2:** die Projektionsschritte in [chatgpt-c12-gemeinsamer-lift.md](chatgpt-c12-gemeinsamer-lift.md) §2 (Einzelatom, Ausgabe [ausgabe.txt](chatgpt-c12-gemeinsamer-lift/ausgabe.txt) Z. 1–12) und [chatgpt-c12-atomreste.md](chatgpt-c12-atomreste.md) §2 (Dreieratom, Ausgabe [trio.txt](chatgpt-c12-atomreste/trio.txt)).
- **V1:** der Absatz „L = 21, u = 1, ℓ₀ = 1“ in [chatgpt-c12-f2-e11-hebel.md](chatgpt-c12-f2-e11-hebel.md) §3, Z. 67–69, gegen [chatgpt-e11-f2-letzter-datensatz.md](chatgpt-e11-f2-letzter-datensatz.md) §§2–5.

**Belegarten.** *hergeleitet*: eigene Herleitung oder Lesung in diesem Text. *nachgerechnet*: eigener Programmlauf, Ausgaben in [opus-projektion-lifts/ref/](opus-projektion-lifts/ref/). *übernommen*: aus der genannten Datei, ohne eigene Nachrechnung. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten.

**Reihenfolge und Unabhängigkeit.** `projection.cpp` und `trio.cpp` habe ich nicht gelesen, auch nicht nach dem Lauf. Gebaut habe ich aus der Prosa der beiden Berichte und aus [codex-astra-c12-rest3.md](codex-astra-c12-rest3.md) §2, auf die sich beide für die Projektion stützen. Gelesen habe ich vorher auch die Gegenlesung [antigravity-gegenlesung-c12-lift-atome.md](antigravity-gegenlesung-c12-lift-atome.md), die der Auftrag nennt. Sie beschreibt einzelne Codezeilen von `projection.cpp` und `trio.cpp` (L2, A2a). Das lege ich offen. Die Zähllogik (d und d + a getrennt) habe ich dort nicht gefunden, sondern aus dem Zahlenabgleich erschlossen (§1.3). Den Prüfer für ⟨2,2,3⟩ in V1 habe ich ebenfalls selbst geschrieben. Das Anhangskript von E₁₁ habe ich dabei gelesen, aber nicht übernommen.

---

# Teil 1: Urteil

| Vorbehalt | Urteil |
|---|---|
| **V2** Projektionsschritte | **trägt mit Präzisierung.** Der eigene Nachbau trifft alle zehn Zahlen der beiden Ausgaben genau: 65 / 951 / 387 810 / 2684 / 12 und 100 / 3891 / 971 730 / 12 360 / 36. Dazu kommen die Bahnzahlen 3, 17, 95, 239, 239 und die Überlebendenlisten Zeile für Zeile (6 bzw. 36, alle im Raum ⟨160, 1⟩). Die Überlebenden bleiben dieselben, wenn man die Lemma-S-Bedingung oder das Punktbudget weglässt. Die Präzisierungen betreffen nur Zählweisen (§1.3). |
| **V1** Hebel §3, (11,21), u = 1, ℓ₀ = 1, ℒ ⊂ HP₂ | **trägt mit Präzisierung.** Jeder Schritt der übertragenen Kette geht mit den eigenen C₁₂-Eingängen durch. Der Absatz benutzt die **Methode** von E₁₁ §§2–5, nicht das Ergebnis „E₁₁ fällt“ und nicht R(11) = 55. Die Präzisierungen betreffen Eingänge, die der Absatz nicht nennt, und zwei Stellen, an denen E₁₁ §§1–3 bei C₁₂ eine kleine Änderung oder Ergänzung braucht (§2.2). |

## 1. V2: Nachbau der Projektion

### 1.1 Modell (hergeleitet aus der Prosa)

**Übernommen.** Die Rahmeneingänge von Nr. 2 übernehme ich aus den beiden Berichten, ohne sie zu prüfen. Dazu gehören M : Λ → Mat₃(F₂) mit dim Λ = 5 und drei unabhängigen Gleichungen. Weiter gehören dazu die Ω-Produkte vom Grad eins q = a⊗η + d⊗x, p = b⊗η + d⊗y mit der Signatur (a×d, b×d), das Einzelatom q = a⊗τ + d⊗x, p = a⊗υ + d⊗y mit unabhängigen τ, υ und das Dreieratom t₁, t₂, t₃ aus atomreste §2. Ebenso übernommen sind die Regularität det M(x + zy) ≠ 0, die Signaturdimension 2 bzw. 3, die Punktbudgets 21 bzw. 20 und der rechte Spann j ≥ 11 aus Lemma S.

**Hergeleitet.** Die Projektion längs C = ker M in meinem Prüfer [proj.cpp](opus-projektion-lifts/proj.cpp):
- **Räume.** D = im M ⊂ Mat₃(F₂) mit h = dim D. Bahnen unter m ↦ g m k⁻¹ (Gleichungs- und Punktbasis), erzeugt von den sechs Elementartransvektionen auf beiden Seiten. Für jedes h laufen alle Teilräume durch; jede Bahn wird vollständig markiert. Ich habe also keine Orbitgeneratoren übernommen.
- **Punktbedingungen.** D_P = {m ∈ D : mP = 0}. Verlangt werden Σ_P (5 − h + dim D_P) ≥ 21 bzw. ≥ 20 und dim Σ_P P⊗D_P ≥ 3h − 4 (lift §2, Z. 38). Außerdem h ≥ 2 nach dem Argument in lift §2, Z. 38; ich habe es nachgeprüft (§1.4).
- **Paare.** (x̄, ȳ) ∈ D² mit det(x̄ + z ȳ) ≠ 0 in F₂[z]. Die Determinante wird als Polynom über alle sechs Permutationen gebildet.
- **Atome.** Fall 1: Punkt a und d mit a×d ≠ 0; τ̄ und ῡ müssen lösbar sein (τ̄a = x̄d, ῡa = ȳd). Fall 2: Punkt P, d mit P×d ≠ 0, L̄ = P⊗τ̄ + d⊗x̄, M̄ = P⊗ῡ + d⊗ȳ. R = P⊗ρ entfällt in der Projektion, denn P⊗P⊗ρ̄ liegt in B′ und in F.
- **Signaturräume.** Alle Ebenen in F₂⁶ durch (a×d, 0), das sind 31. Im Fall 2 alle Dreierräume durch ⟨(n,0), (0,n)⟩, das sind 15.
- **Rangprobe.** B′ = Σ_P PPᵀ⊗D_P und F = B′ + ⟨a⊗b⊗m : m ∈ D_a ∩ D_b⟩. Die Zeilen (σ, a⊗p̄ mod F) des Atoms und aller aktiven Ω-Produkte mit σ im Signaturraum müssen den Rang dim Σ + 3·dim X′ − dim F erreichen. Das ist die Surjektion auf Σ ⊕ E′/F, die aus ker Π ⊂ Produktspann folgt.
- **Lineare Pfadzuordnung.** Die Atome legen den Pfad auf ihren Signaturen fest. Dazu kommt eine Referenz r mit Signatur außerhalb, durchprobiert über alle Kandidaten. Übrig bleiben die Produkte, deren drei Pfadkanäle modulo B′ mit der linearen Fortsetzung übereinstimmen. Mit ihnen wird die Rangprobe wiederholt.

Die Wahl von η̄, τ̄ und ῡ ist gleichgültig: Verschiedene Lösungen unterscheiden sich um D_a ∩ D_b bzw. D_a. Das verschiebt die Pfade um Elemente von B′ und die vierte Koordinate um Elemente von F. Ich nehme jeweils die erste Lösung.

### 1.2 Ergebnis und Vergleich (nachgerechnet)

[ref/orbits.txt](opus-projektion-lifts/ref/orbits.txt), [ref/case1-raw.txt](opus-projektion-lifts/ref/case1-raw.txt), [ref/case2-raw.txt](opus-projektion-lifts/ref/case2-raw.txt), Vergleich mit [compare.py](opus-projektion-lifts/compare.py), Protokoll in [ref/run-protokoll.txt](opus-projektion-lifts/ref/run-protokoll.txt).

| Stelle der Ausgabe | Original | Nachbau |
|---|---|---|
| ausgabe.txt und trio.txt, Z. 1–5: Bahnen h = 1…5 | 3, 17, 95, 239, 239 (Teilräume 511, 43 435, 788 035, 3 309 747, 3 309 747) | gleich |
| ausgabe.txt Z. 6 (Fall 1) | spaces 65, regular 951, trials 387 810, rank 2684, compatible 12 | gleich |
| ausgabe.txt Z. 7–12 | 6 Überlebende: (x, y) ∈ {(1,161), (160,161)}, left 3/5/7 mit sig 4/2/6 | gleich, alle im Vertreter ⟨1, 160⟩ |
| trio.txt Z. 6 (Fall 2) | spaces 100, regular 3891, trials 971 730, rank 12 360, compatible 36 | gleich |
| trio.txt Z. 7–42 | 36 Überlebende: alle sechs geordneten Basen von ⟨160, 1⟩ mal left 3/5/7 mal zwei delta | gleich, alle im Vertreter ⟨1, 160⟩ |

`compare.py` endet mit „comparison OK“. **Abweichungen in den Ergebnissen gibt es keine.** Mein Bahnvertreter ist der Raum ⟨1, 160⟩ selbst, also der Raum, in dem die Originalausgaben ihre Überlebenden nennen. Der Prüfer lässt den Test zusätzlich auf dem fest vorgegebenen Raum ⟨160, 1⟩ laufen ([ref/case1-space160-1.txt](opus-projektion-lifts/ref/case1-space160-1.txt)). Dort kommen dieselben sechs Zeilen heraus, je mit genau einer Signaturebene {(n, 0) : n ∈ ⟨2, 4⟩}. Das ist die Ebene, die lift §2, Z. 46 als „ganze Signatur der Form (n, 0)“ benutzt.

### 1.3 Präzisierungen (hergeleitet und nachgerechnet)

Die Zahlen stimmen erst mit zwei Zählweisen überein, die die Prosa nicht ausspricht. Am Ausschluss ändern sie nichts.

1. **„65 Vertreter“ und „100 Raumvertreter“ enthalten Räume mit nicht surjektiver Kontraktion V⊗D → V** (lift Z. 40, atomreste Z. 51). Verlange ich drei unabhängige Gleichungen, wie lift §1 Z. 20 voraussetzt, bleiben 38 bzw. 73 Räume. Die Zahl der regulären Paare bleibt 951 bzw. 3891. Das muss so sein: Ist det(x̄ + zȳ) ≠ 0, so ist x̄ + zȳ über F₂(z) invertierbar, und die Kontraktion ist surjektiv. Die überzähligen 27 Räume haben also kein reguläres Paar.
2. **d und d + a zählen doppelt** (lift Z. 40: „387 810 Kombinationen aus Einzelstelle und Signaturebene“; atomreste Z. 51: 971 730, 12 360, 36). Fall 1: Die Zahlen 387 810, 2684 und 12 entstehen nur, wenn d und d + a als verschiedene Einzelstellen zählen. Beide geben aber dasselbe Produkt q̄, p̄, nur mit τ̄ + x̄ und ῡ + ȳ statt τ̄ und ῡ. Modulo d ↦ d + a sind es 193 905, 1342 und 6 ([ref/case1.txt](opus-projektion-lifts/ref/case1.txt)). Fall 2: 485 865, 6180 und 18 ([ref/case2.txt](opus-projektion-lifts/ref/case2.txt)). Das erklärt auch, warum ausgabe.txt bei „compatible 12“ nur sechs Zeilen zeigt und trio.txt delta 1 und delta 2 getrennt listet. Die „12“ in lift Z. 40 zählt also sechs verschiedene Kombinationen, je zweimal.
3. **Normierung danach.** [normform.py](opus-projektion-lifts/normform.py) rechnet nach: Sechs Paare (g, k) fixieren die Matrizen 1 und 160. Ihre Punktwechsel k bilden 3 auf 3, 5 und 7 ab und fixieren den Punkt 1, den Kern von 160. Die Scherung x ↦ x + y führt (160, 161) in (1, 161) über. Im Fall 2 sind die sechs Paare (x̄, ȳ) genau die geordneten Basen von D, also eine Bahn unter dem inneren GL₂. Die Normalformen der Lifts (left 3, d = 1, (1, 161)) decken damit alle Überlebenden ab. Das bestätigt lift §2, Z. 42, atomreste Z. 51 und Antigravity L2, A2a mit eigener Rechnung.

### 1.4 Eingänge und Empfindlichkeit (hergeleitet und nachgerechnet)

**Hergeleitet.** Der Ausschluss von h = 1 steht in der Prosa (lift Z. 38), nicht im Programm. Ich habe ihn nachvollzogen. Bei h = 1 erzwingt die Regularität einen invertierbaren Erzeuger m₀. Dann ist X′ = 0, also X = V⊗C mit dim C = 4. Die Linearform λ ↦ Koeffizient von m₀ verschwindet auf ganz X. Sie entspricht einer Abbildung in 𝒟, die auf X null ist. Das widerspricht der Unabhängigkeit der fünf Abbildungen. **Trägt.**

**Nachgerechnet** ([ref/case1-hone.txt](opus-projektion-lifts/ref/case1-hone.txt), [ref/case2-hone.txt](opus-projektion-lifts/ref/case2-hone.txt)). Der Test braucht das Argument nicht einmal. Nimmt man h = 1 hinzu, so besteht einer der drei Räume die Punktbedingungen und hat drei reguläre Paare. Ein zulässiges Atom hat er aber nicht: τ̄a = x̄d mit τ̄, x̄ ∈ {0, m₀} verlangt d = a oder x̄ = 0, und dann scheitert ῡa = ȳd ebenso. Ab den Atomen bleiben alle Zahlen gleich.

**Nachgerechnet** ([ref/run-protokoll.txt](opus-projektion-lifts/ref/run-protokoll.txt), Teil „sensitivity“, reduzierte Zählung wie in §1.3 Punkt 2):

| Variante | Fall 1 | Fall 2 |
|---|---|---|
| ohne dim Σ P⊗D_P ≥ 3h − 4 (Lemma-S-Eingang) | 41 Räume, 990 Paare; Überlebende nur in ⟨1, 160⟩, dieselben sechs | 78 Räume, 4026 Paare; Überlebende nur in ⟨1, 160⟩, dieselben 18 |
| ohne Punktbudget | 483 Räume, 205 029 Paare; Überlebende nur in ⟨1, 160⟩, dieselben sechs | 483 Räume, 205 029 Paare; Überlebende nur in ⟨1, 160⟩, dieselben 18 |
| ohne beides | 563 Räume, 216 732 Paare; dieselben sechs | 563 Räume, 216 732 Paare; dieselben 18 |

Das Ergebnis der Projektion hängt also nicht an der Stelle, an der gemeinsamer-lift §2 Lemma S einsetzt. Das ist dieselbe Stelle, die die Gegenlesung `opus-gegenlesung-m12-ohne-e11.md` in K5e korrigiert („Restbreite 2 statt Rangwerte bis 11“). Für das Ergebnis der Projektion wird sie nicht gebraucht. Die Lifts selbst benutzen die Budgets weiter.

**Grenze.** Nachgebaut ist der Projektionsschritt, wie die Prosa ihn beschreibt. Die Modelleingänge in §1.1 sind übernommen. Stimmt ein Eingang nicht, etwa die Form der Ω-Produkte vom Grad eins oder die Signaturdimension, dann irren Original und Nachbau gemeinsam. Offen ließ die Prosa nur die beiden Zählweisen aus §1.3. Ich habe beide gerechnet, und die Überlebenden sind in beiden gleich. Für das Ergebnis gab es keine zweite Lesart.

## 2. V1: Gegenlesung Hebel §3, (11,21), u = 1, ℓ₀ = 1

### 2.1 Lage

**Hergeleitet.** Der C₁₂-Teilfall hat dasselbe Datentupel wie E₁₁: (k_H, L, u, d_Ω, q_Ω) = (11, 21, 1, 1, 1). Verschieden sind m = 12 statt 11 und damit J = HP₁ ⊕ Fg (dim 12) statt J = HP₁ (dim 11). Dazu kommen dim S = 23, dim C = 37, |Ω| = 16, |Y| = 43 statt 21, 34, 15, 39. Der Absatz (Hebel Z. 67–69) überträgt unter ℒ ⊂ HP₂ die Kette aus E₁₁ §§2–5 und nennt ihre Eingänge.

### 2.2 Schritt für Schritt

| # | Schritt (E₁₁-Stelle) | was C₁₂ dafür braucht | woher bei C₁₂ | Urteil |
|---|---|---|---|---|
| 1 | Formale Kerne: Grad 2 = P₁R, Grad 3 = P₂R (E₁₁ §2 Abs. 1) | dim HP₂ = 21, dim HP₃ = 34 | Hebel §3 „formale Budgets“: S = HP₂ + gP₁ mit gD ∈ HP₂ gibt dim HP₂ ≥ 21, C = HP₃ + gP₂ mit gDP₁ ⊂ HP₃ gibt dim HP₃ ≥ 34; die Vielfachen von R geben ≤ | trägt; von mir nachgerechnet |
| 2 | Kein Vektor von HP₂ mit linearem Annullator (E₁₁ §2) | Schritt 1 | Hebel §3, letzter Satz „formale Budgets“. **Nur für HP₂**, nicht für S (S hat bei C₁₂ den g-Anteil) | trägt |
| 3 | Budget: A_P = R(P)^⊥ = D_P + F₀, bei Rang zwei binärer Nullpunkt (E₁₁ §2 Abs. 2) | Σ_P dim D_P − dim ∩D_P = 20 | aus dim (HP₂)_Y = 21 − u = 20 und der einen Summenrelation der Fano-Quadrikauswertungen | trägt mit Präzisierung (a) |
| 4 | U = F·U₀, U₀ = Auswertung von R(X^[2]) (E₁₁ §2 Abs. 3) | U₀ ≠ 0 | Hebel §3 Abs. 1: U_F hat keinen linearen Annullator, also ≠ 0; U_F ∈ HP₂ ∩ F^Ω ⊆ U, u = 1 | trägt |
| 5 | ℒ_Y eindimensional an einem Punkt P₀ (E₁₁ §3 Abs. 1) | ℓ₀ = 1, S_Y invariant | Datentupel (ℓ₀ = d_Ω + q_Ω − u = 1) und d_Ω = 1 (Hebel §1) | trägt |
| 6 | Es gibt ein nichtnulliges erstes Tripel u(h) (E₁₁ §3 Abs. 2) | U nicht annullierbar, Θ auf T injektiv | Schritt 4 und Hebel §1 (Θ, aus Astra e11-c12) | trägt |
| 7 | Rang zwei der Komponenten, Syzygie D(a)U₀ + E(a)f = 0 | kein linearer Annullator in ℒ | Schritt 2 **und ℒ ⊂ HP₂** | trägt, braucht die Fallannahme |
| 8 | Keil: E teilt R ∧ 𝒬, Rang drei unmöglich, E = X (E₁₁ §3) | quadratischer H-Vertreter 𝓕 von f, Grad-3-Kern P₂R | **ℒ ⊂ HP₂** und Schritt 1 | trägt, braucht die Fallannahme |
| 9 | 𝒬 = YR + X(X+Y)e₁, f = D(X+Y)h₁, X(P₀) = 0, Y(P₀) ≠ 0; weitere Syzygien proportional (E₁₁ §3) | nur Algebra in F[X, Y] | — | trägt mit Präzisierung (b) |
| 10 | Drei Rechtsformen i = XT₁ = YT₂, j = (X+Y)T₁, k = (X+Y)T₂ mit disjunkten Y-Paaren (E₁₁ §4 Tabelle) | R auf ganz J als Gleichheit von Rechtsformen, Schritte 3 und 9 | J ↔ Rechtsformen bijektiv (dim J = 12 = dim W, Hebel §2) | trägt |
| 11 | Jede Form einzeln binär (E₁₁ §4 letzter Absatz) | u = 1, K35a für J, S = JP₁ | Hebel §1 | trägt |
| 12 | Projektion auf ⟨2,2,3⟩, höchstens zwei aktive Typen, kein Aufspann (E₁₁ §5) | zurückskalierte U-Gerade binär | S = ker Γ binär definiert (restfaelle §1), U = S ∩ F^Ω | trägt; Rechnung unabhängig von m, eigener Prüfer (§2.4) |

**Präzisierung (a), Schritt 3.** E₁₁ §1 hat ∩_P D_P = 0 aus C_Y = S_Y und der Unabhängigkeit der kubischen Fano-Auswertungen. Diesen Schritt nennt der C₁₂-Absatz nicht, und er braucht ihn nicht: Er rechnet mit s = dim ∩D_P und schreibt „F₀/(∩D_P) injiziert in ⊕_P R(P)^⊥/D_P“. Das setzt ∩D_P ⊆ F₀ voraus. Es gilt, weil D_P ⊆ R(P)^⊥ (die Relation R ist auf jeder Y-Zeile null) und ∩_P R(P)^⊥ = (im R)^⊥ = F₀. Dann heben sich die s auf beiden Seiten weg: dim F₀ − s ≤ Σ(dim A_P − dim D_P) = Budget − 20 − s. Die Fallunterscheidung (21 bei Rang drei oder nichtbinärem Nullpunkt, 22 bei Rang zwei mit binärem Nullpunkt, nötig 20 + dim F₀) ist richtig. Sie erzwingt Gleichheit und damit A_P = D_P + F₀ an jedem Punkt. Die Formel Σ dim D_P − s = 20 habe ich selbst hergeleitet: Das Bild von (c_P) ∈ (F⁴)⁷ mit Σ c_P = 0 unter c ↦ (⟨c_P, h(t)⟩)_t hat Dimension 24 − (28 − Σ dim D_P − (4 − s)).

**Präzisierung (b), Schritt 9.** E₁₁ §3 schreibt nur „Daraus folgt X(P₀) = 0“. Der Grund ist die Syzygie selbst: Auf Y ist U₀ = 0, also X(a)f = 0 an jeder Y-Stelle. An P₀ ist f ≠ 0, also X(P₀) = 0. Aus f(P₀) ≠ 0 folgt (X+Y)(P₀) ≠ 0 und damit Y(P₀) ≠ 0. Bei C₁₂ gilt das wörtlich gleich.

**Präzisierung (c), Eingänge.** Der Absatz nennt vier Eingänge: U-Gerade aus Q_F, kein Annullator in HP₂, ℒ_Y an einem Fano-Punkt, formaler Grad-3-Kern P₂R. Die Kette braucht außerdem:
- Θ injektiv auf T (Schritt 6);
- K35a für J und die Bijektion J ↔ Rechtsformen (Schritte 10 und 11);
- S binär definiert, damit die U-Gerade binär ist (Schritt 12);
- d_Ω = 1 für die Invarianz von S_Y (Schritt 5).

Alle stehen in Hebel §§1–2 bzw. restfaelle §1. Die Fallannahme ℒ ⊂ HP₂ wird zweimal gebraucht (Schritte 7 und 8). Genau dort trennt sich der Gegenfall f ∉ HP₂ (Nr. 8), den Hebel Z. 71–75 als offenen Rest nennt.

### 2.3 Ergebnis oder Methode?

**Hergeleitet.** Der Absatz benutzt **nur die Methode**. Kein Schritt zitiert die Folgerung „E₁₁ fällt“ (E₁₁ §6) oder R(11) = 55. Jeder Eingang der Tabelle hat eine C₁₂-eigene Quelle, die ich nachgelesen und an den Stellen 1, 3 und 9 nachgerechnet habe. Mit E₁₁ teilt der Absatz genau ein Stück, das nicht von m abhängt: das endliche Lemma von E₁₁ §5 über die ⟨2,2,3⟩-Projektion. Es ist eine Aussage über binäre Produkte aus zwei Links- und drei Rechtsformen. m kommt darin nicht vor. Der Absatz wiederholt das analytische Argument (höchstens zwei zulässige Permutationen) in eigenen Worten.

Damit bleibt von V1 nur die gemeinsame Fehleranfälligkeit. Ein Fehler in E₁₁ §§2–5 träfe auch diesen C₁₂-Teilfall. Einen solchen Fehler habe ich in der Kette nicht gefunden.

### 2.4 Eigene Rechnung zu Schritt 12 (nachgerechnet)

[z223.py](opus-projektion-lifts/z223.py), [ref/z223.txt](opus-projektion-lifts/ref/z223.txt). Das Modell stammt aus der Prosa von E₁₁ §5. Es zählt alle 7³ = 343 Tripel nichtnulliger binärer Quadriken, also auch die nicht zerfallenden. Inaktiv heißt, dass xJ = yK = (x+y)I = 0 als Polynome gilt. Die inaktiven Produkte spannen Rang 12, mit den Zielen 15. Höchstens zwei aktive Typen kommen vor. Kein Tripel erreicht alle sechs Ziele. Bilanz nach Zahl der aktiven Typen:
- 0 Typen: 214 Tripel (davon 127 mit nicht zerfallender Quadrik), drei Ziele fehlen;
- 1 Typ: 96 Tripel, drei Ziele fehlen;
- 2 Typen: 33 Tripel, zwei Ziele fehlen.

Das ist die Tabelle in E₁₁ §5 (87 / 96 / 33). Meine erste Fassung hatte die inneren Indizes ohne die Vertauschung J₂ gepaart („rechte Werte an J₂v“, E₁₁ §5 Abs. 1). Sie gab bei zwei aktiven Typen drei statt zwei fehlende Ziele. Das ist eine andere, stärkere Aussage. Die Kontrolle `z223.py noswap` hält sie fest. Der Ausschluss gilt in beiden Paarungen, die Tabelle von E₁₁ trifft nur die richtige.

---

# Teil 2: Was sich ergibt (vermutet)

1. **Vermutet: Die Projektion von Nr. 2 braucht Lemma S nicht.** Ohne die Bedingung dim Σ P⊗D_P ≥ 3h − 4 und sogar ohne das Punktbudget bleibt in beiden Fällen nur ⟨160, 1⟩ mit denselben Überlebenden (§1.4). Damit hinge die Kette Nr. 2 / Grad eins an dieser Stelle an keinem Rang ⟨3,2,k⟩. Ob die Lifts danach mit Budgets ohne Lemma S auskommen, habe ich nicht geprüft.
2. **Vermutet: Die Projektion ist klein genug für eine endliche Formalisierung.** Alle Zählungen laufen über 590 Bahnvertreter (h = 2 … 5) und 951 bzw. 3891 Paare. Ein Lean-Nachweis „nur ⟨160, 1⟩ überlebt“ per `decide` über einer festen Vertreterliste ist vermutlich machbar. Die Vollständigkeit der Vertreterliste wäre dann der schwierige Teil. Sie ließe sich über die Bahnsummen 511 … 3 309 747 (Gauß-Binomialkoeffizienten) absichern.
3. **Vermutet: Ein gemeinsames Lemma für E₁₁ (11,21) und C₁₂ (11,21), u = 1, ℓ₀ = 1.** Die Schritte 4–12 von §2.2 hängen nur an dim U = 1, ℓ₀ = 1, d_Ω = 1, K35a, Θ, den formalen Kernen P₁R, P₂R und ℒ ⊂ HP₂, nicht an m. Als ein abstraktes Lemma formuliert, würde ein Beweis (auch in Lean) beide Fälle auf einmal abdecken. Die Schnittstelle zu Nr. 8 wäre dann genau die Annahme ℒ ⊂ HP₂.

---

## Lauf

```
bash run.sh          # Hauptlauf, etwa drei Minuten auf einem Kern
bash run.sh --sens   # dazu die sechs Empfindlichkeitsläufe, parallel, je höchstens 30 min
```

Der Ordner [opus-projektion-lifts/](opus-projektion-lifts/) enthält:
- `proj.cpp`: Bahnen, Punktbedingungen, Paare, Rangprobe und Pfadzuordnung für beide Fälle (C++17);
- `normform.py`: Normierung der Überlebenden;
- `z223.py`: ⟨2,2,3⟩-Projektion aus E₁₁ §5;
- `compare.py`: Vergleich mit ausgabe.txt und trio.txt;
- `run.sh`, `SHA256SUMS` und die Referenzausgaben in `ref/`.

g++ ab Version 9 und Python 3 mit Standardbibliothek genügen.

**Rechenblöcke (Wanduhr, nachgerechnet).** Fünf Rechenblöcke, jeder unter 30 Minuten, vier Kerne:
1. Erste Läufe von `proj.cpp` (Bahnen, beide Fälle, fester Raum ⟨160, 1⟩), jeder unter 25 s, zusammen etwa 2 min.
2. Empfindlichkeitsläufe nacheinander in einer Schleife, nach einigen Minuten abgebrochen und danach parallel gestartet.
3. `run.sh --sens` (erste Fassung), 5 min 52 s.
4. Kleine Läufe (`z223.py`, `normform.py`, h = 1), zusammen unter 1 min.
5. Schlusslauf `run.sh --sens` mit der endgültigen `proj.cpp`, 7 min 35 s. Sein Protokoll ist [ref/run-protokoll.txt](opus-projektion-lifts/ref/run-protokoll.txt). Danach habe ich in `run.sh` nur noch zwei Kommentarzeilen (Laufzeitangaben) geändert.

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.

## Gelesen

`CLAUDE.md`; der Auftrag; `versuche/` (Liste, dazu `V-C12-nr2-grad1-punktlift`, `V-C12-rest3-projektion`); `chatgpt-c12-gemeinsamer-lift.md` ganz; `chatgpt-c12-atomreste.md` ganz; `codex-astra-c12-rest3.md` ganz; `chatgpt-c12-restfaelle.md` §§0–1; `opus-gegenlesung-m12-ohne-e11.md` ganz; `opus-nachbau-c12-lifts.md` ganz; `antigravity-gegenlesung-c12-lift-atome.md` (Tabelle, L1–L3, A1a, A2a, A2b); `chatgpt-c12-f2-e11-hebel.md` §§1–5; `chatgpt-e11-f2-letzter-datensatz.md` ganz; die abgelegten Ausgaben `ausgabe.txt` und `trio.txt` sowie die beiden `run.sh`. Nicht gelesen: `projection.cpp`, `trio.cpp`, `zwei.cpp`, `lift.cpp`, `tl*.cpp`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen und verweist nur auf `CLAUDE.md`.

## Offenlegung

Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Den Status setze ich nicht.
