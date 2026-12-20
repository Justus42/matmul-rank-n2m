Außerhalb der Stufen. Gegenlesung, kein Status.

# Gegenlesung der Kette zum binären ⟨3,2,13⟩ (Fano-Kern, Ausnahmegerade, fester Block, Rand 25)

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-gegenlesung-fanokette.md`. Keine Subagenten, keine Fremdmodell-Anfragen. Gelesen: die vier Berichte in der Reihenfolge des Auftrags, die acht genannten Lean-Dateien und dazu, wo sie auf Hilfssätze verweisen, `Fam3SatzK.lean`, `FamDefs.lean`, `FamBrent.lean`, `K327Decomp.lean`, `K327LemmaA.lean`, `Fam3Frame.lean`, `Fam3Restfall.lean`, `Fam3Spaces.lean` (nur Signaturen) sowie `ergebnisse/schranke-familie-3.md` (Aussage von B-037). Nichts gebaut, keine Zählprogramme der Berichte ausgeführt. Die kleinen Kontrollrechnungen im Anhang habe ich selbst geschrieben.

## Kurztabelle

| Punkt | Gegenstand | Urteil | Belegart | Kern |
|---|---|---|---|---|
| 1 | Lean-Signaturen für r = 64, m = 13 | trägt mit Reparatur | übernommen (Lean-Quelltext), hergeleitet | Alle benutzten Sätze sind in `{m r}` parametrisch. Nirgends ist r = 63 oder eine Restfallliste eingebaut. Die Zusatzgenerizität, die die Berichte brauchen, liefert der Wortlaut von `frame_gen` nicht, wohl aber sein Beweisweg über `lemmaA_with_factor`. |
| 2 | Bericht 1, §1: sieben Profile, Frobenius | trägt | hergeleitet, gerechnet | Der Frobenius-Schritt ist korrekt. Er braucht nur, dass die ursprünglichen α_t binär sind und dass (v^{[2]})ᵀw ≠ 0 gilt. 60 bzw. 7 Tupel nachgezählt. |
| 3 | Bericht 1, §§2–3: Paarzwang, U = ⊕U_ij, Gegenbeispiel, 14er-Kerntest | trägt | hergeleitet, gerechnet | K2/K3-Gleichheit, Zerlegung, Graphpaare und Rechtsfaktoren nachvollzogen. Das F₄-Gegenbeispiel gilt. Der Kerntest ist notwendig und hinreichend. |
| 4 | Bericht 2, §§1–2: Defektzerlegung, Ausnahmegerade | trägt | hergeleitet | ε = 2w − y, Einzel-, Paar- und Dreierblöcke und die Kommutatorrechnung für die Ausnahmegerade nachvollzogen. |
| 5 | Bericht 3, §§1–3: bewegliche Spaltung, Rang-eins-Dreier, Parität, Ersetzung | trägt mit Reparatur | hergeleitet, gerechnet | Eine Begründung in §1 habe ich durch ein direktes Argument ersetzt. Die binäre Spezialisierung in §3 habe ich nur in groben Zügen nachvollzogen. |
| 6 | Bericht 4, §§2–4: Shitov-Schnitt, exakte Außenspaltung, Hilfsargument | Lücke | hergeleitet, offen | Der Shitov-Schnitt 2r ≥ 91 − 3g − t trägt, das Hilfsargument zu zwei festen Kreuzblöcken auch. Der Ausschluss der exakten Außenspaltung (§3) übergeht in Abs. 2 die Normalzeilen-Anteile der Gruppenprodukte. Damit hängen δ ≥ 13 („höchstens 25 Innenterme“) und die Rechnungen in §4 offen. Ohne §3 folgt nur δ ≥ 10, also höchstens 28 Innenterme. |

Abgebrochen habe ich nicht: In den Punkten 1–3 fand ich keine Lücke.

---

## Punkt 1: Signaturen

**Übernommen (Lean-Quelltext, `main` bei 62c6217).** Alle Sätze, auf die die Berichte sich stützen, stehen für beliebige `m r : ℕ` und einen beliebigen Körper `K`:

| Benutzt als | Datei | Satz | Voraussetzungen | Feste Zahlen? |
|---|---|---|---|---|
| Rahmen (SC), (SN2), (FE) | `FamFrame.lean` | `Fam.frame_gen` | `[Infinite K]`, `{m r}`, `∀ t, α_t ≠ 0` | keine |
| K1 | `Fam3K1.lean` | `Fam3.k1` | `{m r}`, `Scaled` | keine |
| K2 | `Fam3K2.lean` | `Fam3.k2` | `{m r}`, `Scaled`, `FiberProp`, `IsAModule (Kpp)` | keine |
| K3 | `Fam3K3.lean` | `Fam3.k3` | `{m r}`, `Scaled` | keine |
| J30 | `Fam3J30.lean` | `Fam3.finrank_J30_add_rank_L` | `{m r}`, `Scaled` | keine |
| obere Kpp-Schranke | `S8KppAnwendung.lean` | `S8.kpp_dim_bound_alg` | `{m r}`, `Scaled` | keine (`kpp_finrank_eq_21` daneben ist m = 7, r = 34 und wird nicht benutzt) |
| G | `YangN3Teil3.lean` | `ineq_G`, `lemma_G` | `{m r}`, `SN1` | keine |
| H, I, B | `YangN3Teil3.lean` | `lemma_H`, `lemma_I`, `lemma_B` | `{m r}`, `SN1`, `SN2` | keine |
| q = r − 4m, ℓ ≤ q | `YangN3Teil3.lean` | `finrank_Kbar`, `rank_L_le_q` | `{m r}` | keine |
| dim K′ = r − 3m | `K327Decomp.lean` / `YangN3Teil3.lean` | `decomp_finrank_Kprime` / `G3_finrank_ker_W` | `{m r}` | keine |
| Satz K | `Fam3SatzK.lean` | `Fam3.satzK` | `{m r}`, `Scaled`, `FiberProp`, Gleichheit in K1 | keine |
| Definitionen | `K327Defs.lean`, `FamDefs.lean` | `Kpp`, `J30`, `Theta`, `Yset`, `Om`, `FiberProp`, `scaleAlg`, `V0` | `{m r}` | keine |

**Feste Längen, nicht benutzt.** `Fam.no_zero_forms_fam` (m = 5k+2, r = 24k+10) passt für m = 13 nicht. `Fam3.no_zero_forms_fam3`, `Fam3.restfall_fam3` und `Fam3.spaces_fam3` (m = 5k+3, r = 24k+15, also r = 63 bei k = 2) enthalten die B-037-Restfallliste. Keiner der vier Berichte zitiert sie. Bericht 1 schließt Nullterme richtig über die Minimalität aus: Eine binäre 64er-Zerlegung mit Nullterm gäbe eine 63er-Zerlegung, im Widerspruch zu B-037, das über jedem Körper gilt (`lower_bound_family3_check_k_two`, übernommen aus `ergebnisse/schranke-familie-3.md`). Beim Übergang zu einer unendlichen Erweiterung bleibt eine Form genau dann null, wenn sie es über F₂ war.

**Hergeleitet (eine Rechnung, die in keinem Lean-Satz steht).** Die Schranke k ≤ 49 − h braucht dim f₀(N) = n. Unter (SC) gilt a₀ = 1 und φ_i = a_i·φ₀ (`scaled_basics_gen`, Lemma E). Also liegt φ₀(y) genau dann in J ∩ a₁⁻¹J ∩ a₂⁻¹J, wenn φ₁(y), φ₂(y) ∈ J, also y ∈ N (`mem_N_iff`). Da φ₀ injektiv ist, folgt dim `f0N` = n. Mit `kpp_dim_bound_alg` gilt dann k + 39 ≤ 75 + n, also k ≤ 49 − h. Ebenso ist dim V₀ = s, denn `V0` ist nach `FamDefs.lean` gerade f₀(Ŝ). Satz K liefert damit s + 156 ≤ 4k. Die Bedingung „s > 0 ⇒ s + 2 ≤ n“ ist `lemma_B`, angewandt auf Ŝ wie im Beweis von `lemma_I`, mit f₀(Ŝ)+f₁(Ŝ)+f₂(Ŝ) ⊆ f₀(N).

**Reparatur (Generizität).** Die Berichte brauchen außer (SC), (SN2) und (FE) weitere offene Bedingungen an den Rahmen:
- (v^{[2]})ᵀw ≠ 0 (Bericht 1, §1),
- verschiedene a-Punkte für die sieben binären Außenrichtungen,
- drei verschiedene b₀-Werte auf den drei binären Innenrichtungen,
- uᵀx₀ ≠ 0 usw.

Der Wortlaut von `frame_gen` ist nur eine Existenzaussage und gibt das nicht her. Der Beweis wählt den Rahmen aber über `K327.lemmaA_with_factor` (`K327LemmaA.lean`, `{m r}`, `[Infinite K]`). Dieser Satz nimmt einen beliebigen nichtnullen Polynomfaktor `g` an. Multipliziert man diesen Faktor mit den Zusatzbedingungen (nach Beseitigen der Determinantennenner sind sie polynomial im Rahmenparameter), entsteht ein Rahmen mit allen Eigenschaften. Mathematisch ist das Standard. Zitieren sollte man aber `lemmaA_with_factor`, nicht `frame_gen`.

## Punkt 2: Bericht 1, §1

**Hergeleitet.** Die Ungleichungen der Profilbilanz habe ich einzeln den Lean-Sätzen zugeordnet:

| Ungleichung | Quelle |
|---|---|
| q = 12, ℓ ≤ 12 | `finrank_Kbar`, `rank_L_le_q` |
| 26 + h ≤ ℓ + 24 | `ineq_G` |
| ℓ + min(2,n) ≤ 2h | `lemma_I` |
| n + ℓ ≤ s + 2h | `lemma_H` |
| k ≥ dim K′ + dim J³₀ = 25 + 26 − ℓ | K1 und J30 |
| k ≤ 49 − h | siehe Punkt 1 |
| bei Gleichheit links: Modul, s + 156 ≤ 4k | K1 (iii), `satzK` |

**Hergeleitet (Frobenius-Schritt, nachgerechnet).** Gegeben sind der Rahmen e_{i0} ↔ x_i vᵀ und U ↔ {w yᵀ} mit vᵀw = 0. Dann ist φ₀(y)_t = β_t(w yᵀ) und a_i = D_i = diag(λ_{i,t}/λ_{0,t}). Für y ∈ N gilt D_i J(y) = J(T_i y). Liegt zusätzlich T_i y in N, folgt D_i² J(y) = J(T_i² y). Termweise mit λ_{0,t}² multipliziert:

λ_{i,t}² β_t(wyᵀ) = λ_{0,t}² β_t(w(T_i²y)ᵀ) für alle t.

Weil α_t F₂-Koeffizienten hat und char K = 2 ist, gilt λ_{i,t}² = α_t(x_i vᵀ)² = α_t(x_i^{[2]} (v^{[2]})ᵀ). Summiert man mit den ursprünglichen C_t, gibt die Brent-Identität (bilinear, über K gültig)

((v^{[2]})ᵀw)·x_i^{[2]} yᵀ = ((v^{[2]})ᵀw)·x₀^{[2]} (T_i²y)ᵀ.

Die Vektoren x₀^{[2]} und x_i^{[2]} sind linear unabhängig. Ihre 2×2-Minoren sind die Quadrate der Minoren von x₀, x_i, denn in Charakteristik 2 gilt a²d² + b²c² = (ad + bc)². Das gilt auch über einem nicht perfekten Körper. Also y = 0. Damit ist T_i: N → U/N injektiv, 2n ≤ 13, und Ŝ ⊆ {y ∈ N : T₁y ∈ N} = 0, also s = 0. Mit v = (v₁, v₂) und w ∝ (v₂, v₁) ist (v^{[2]})ᵀw ∝ v₁v₂(v₁ + v₂). Das ist eine nichtleere offene Bedingung (v ist kein binärer Punkt), siehe Punkt 1. Richtig ist auch Dots Hinweis, dass nur die **ursprünglichen** α_t binär sein müssen.

**Gerechnet (Anhang A).** 60 Tupel vor dem binären Schnitt, danach genau die sieben der Tabelle.

**Offen.** Den F₆₄-Kontrollfall habe ich nicht nachgerechnet. Er trägt zur Herleitung nichts bei.

## Punkt 3: Bericht 1, §§2–3

**Hergeleitet (K2/K3-Gleichheit).** Bei k = 39 = 51 − ℓ ist K″ ein Modul (K1 iii). Dann gilt:
- K2 gibt 128 ≤ 78 + |Y|.
- K3 gibt dim V₀ + 2|Y| ≤ 100.
- Also |Y| = 50, |Ω| = 14 und dim V₀ = 0.

Im Beweis von K3 hat D = ker Ψ die Dimension 2·25 − |Y| = 0. Also ist Ψ injektiv und damit auch K′ → K^Y. Der K2-Beweis (Schritte `hOmF`, `hle2`, `hloc`) zeigt zweierlei:
- K″ = ⊕_ξ M_ξ, und auf Ω-Fasern ist M_ξ = K^{T_ξ}.
- Gleichheit in K2 heißt |T_ξ| = 2 dim M_ξ für jede Y-Faser, also M_ξ ⊕ b₀M_ξ = K^{T_ξ}.

Damit hat proj_Y K″ = proj_Y K′ die Dimension 25, und die 14 Ω-Ausgaben sind unabhängig.

**Hergeleitet (Fasern und Skalen).** Für α = u⊗ξ vom Rang eins hängt der a-Punkt nur von u ab, b₀ nur von ξ. Die Skalierung λ₀ ist auf einer Faser je Innenrichtung skalar. Deshalb ist M_ξ = Λ·(U ⊗ K) mit U = proj(P₀), wobei P₀ der binäre Ausgabekern ist und Λ mit D kommutiert. Es folgt U_K ⊕ DU_K = E₁⊕E₂⊕E₃. Dass proj_Y P₀ in seine Faserprojektionen zerfällt, gilt über K und damit auch über F₂, denn Dimensionen bleiben beim Erweitern gleich.

**Hergeleitet (U = ⊕U_ij).** Die einzelnen Schritte:
- U ist surjektiv auf jedes E_i, weil proj_i(U + DU) = proj_i U.
- U ∩ E_i = 0, weil sonst d_i x ∈ U ∩ DU.
- dim U_ij = dim U − e_k, und die drei Dimensionen summieren sich zu dim U.

Eine Relation a₁₂ + a₁₃ + a₂₃ = 0 hat die Gestalt (p,q,0), (p,0,r), (0,q,r). Sie liefert eine Ebene P ⊆ U im D-invarianten Raum ⟨(p,0,0), (0,q,0), (0,0,r)⟩ der Dimension ≤ 3. Die Ebene ist echt zweidimensional, sonst entstünde ein Einzelblockvektor. Dann schneiden sich P und DP, Widerspruch. Ausgearbeitet:
- Die Graphen sind Isomorphismen, weil U_ij ∩ E_i = U_ij ∩ E_j = 0.
- Die Halbbilder in E_i ergänzen sich direkt, weil dim U_ij + dim U_ik = e_i.
- Alle Räume sind über F₂ definiert.

**Hergeleitet (Gegenbeispiel).** Es stimmt. U = ⟨(1)_λ, (λ²)_λ⟩ und DU = ⟨(λ), (λ³)⟩ bilden die Vandermonde-Zeilen 0–3. Ein nichtnulles a + bX² = (a′ + b′X)² hat in F₄ höchstens eine Nullstelle, also Gewicht ≥ 3 (gerechnet, Anhang A). Eine Feinheit: D hat hier den Eigenwert 0. Das schadet nicht, denn U + (D + c)U = U + DU, und mit c außerhalb von F₄ sind alle Eigenwerte nichtnull.

**Hergeleitet (Rechtsfaktoren).** Die Identität (α_t(x₀vᵀ) β_t(wyᵀ))_t ∈ P₀ ⊗ K ist schon Brent für AB = 0 und gilt für jedes v, nicht nur für generische. Die drei Blockpolynome habe ich mit ξ·v = 1, t, 1 + t nachgerechnet. Koeffizientenvergleich auf einem Paar ergibt:

| Paar | Term i | Term j | Summe der inneren Matrizen |
|---|---|---|---|
| (1,2) | β = f auf Zeile 0 | β = f auf Zeile 1 | E₀₀ + E₁₁ = I₂ |
| (1,3) | f(Zeile 0 + Zeile 1), innere Matrix [[1,1],[0,0]] | f auf Zeile 1, innere Matrix [[0,1],[0,1]] | I₂ |
| (2,3) | f(Zeile 0 + Zeile 1), innere Matrix [[0,0],[1,1]] | f auf Zeile 0, innere Matrix [[1,0],[1,0]] | I₂ |

Die 25 Funktionale u⊗f sind die Dualbasis der 25 Klassen [C_p] in Z/G, also eine Basis von Ann(G).

**Hergeleitet (14er-Kerntest).** Die Produkte spannen Π ⊂ Z ⊗ M₂ mit dim Π = 64 ⊇ Z ⊗ I₂. Die 25 Paarklassen u_p f_p ⊗ P_c spannen Π/(Z⊗I₂). Die drei Farbprojektoren sind modulo I₂ unabhängig (nachgerechnet). Daraus folgt p_{ct} ∈ E_c.

Eine kleine Korrektur der Schreibweise: Direkt nachgerechnet ist α_t⊗β_t = Σ_c p_{ct}⊗P_c + d′_t⊗I₂ mit d′_t = u₁⊗(f₀ + f₁). Da u₁⊗f₀ ∈ E, gilt modulo E die Kette d′_t ≡ u₁⊗f₁ ≡ u₀⊗f₀ = d_t. Die zweite Kongruenz folgt aus p_{2t} ∈ E. Damit gilt Π = (E + ⟨d_t⟩)⊗I₂ ⊕ ⊕_c E_c⊗P_c, also:
- **Notwendig:** die d_t sind unabhängig modulo E. Auch Rang zwei von (f₀, f₁) folgt wie angegeben.
- **Hinreichend:** Man wählt in jedem P_c eine Basis aus den einfachen p_{ct} und ergänzt P ⊕ ⟨d⟩ durch einfache Tensoren s zu Z. Jede Farbzuordnung der s ergibt ein direktes E mit E ⊕ ⟨d⟩ = Z. Jeder einfache Basistensor e ∈ E_c liefert die zwei Rang-eins-Produkte e⊗P_c und e⊗(I − P_c). Dann ist Z ⊗ I₂ ⊂ Π bei 14 + 50 = 64 Produkten.

Der Test ist korrekt. §4 von Bericht 1 (Fano-Lasten) gehörte nicht zum Auftrag und ist nicht gegengelesen.

## Punkt 4: Bericht 2, §§1–2

**Hergeleitet (Defektzerlegung).** In den drei Modulprofilen gilt k = 51 − ℓ (nachgezählt). Die Schranken leiten sich so her:
- 128 − 2k ≤ y ≤ 50 folgt aus K2 und K3.
- 2u ≥ y folgt aus der Surjektivität von Ψ in K3.
- u ≤ w ≤ k + y − 64 gilt, weil proj_Y K″ = ⊕_{Y-Fasern} M_ξ die Dimension k − (64 − y) hat und W in dieser Summe liegt.

Pro Faser:
- Das Herausnehmen der Einzelräume S_i senkt ε um s. Im Quotienten bleibt die Projektion auf jeden Block surjektiv, und es gibt keine Einzelvektoren mehr.
- Die Summe der Paarraumdimensionen ist dim W′ + ε′.
- Eine Relation (p,q,r) bildet man injektiv nach W′ ∩ DW′ ab, durch (λ₁p, λ₂q, λ₃r) mit Σλ_i = Σλ_i/D_i = 0. Es ist λ ∝ (1/D₃ − 1/D₂, …), alle Einträge nichtnull. Wegen dim(W′ ∩ DW′) = 2 dim W′ − Σe′ = ε′ hat der Relationsraum genau die Dimension ε′, und die Paarräume spannen W′ auf.
- Die Komplementwahl gelingt verträglich: Ein Graph bildet die Tripelrichtungen T_i auf T_j ab, also kann man das Komplement in E_j als Bild des Komplements in E_i wählen.

Dreierblöcke (2 Dimensionen auf 3 Koordinaten) und Einzelblöcke kosten je eine Defekteinheit. Global gilt ε = 2w − y ≤ 2k + y − 128 ≤ 2k − 78, und die Zahl der Paare ist ≥ 192 − 3k − y: 22 bei k = 40, 19 bei k = 41 (nachgerechnet). Die Rechtszeilen des Dreierblocks, (h+f, f), (g, h+g), (g, f), habe ich aus den drei Koeffizientengleichungen gewonnen. Ihre Summe ist (h+f+g)·I₂. Den Ranganteil im letzten Absatz von §1 (Spaltenrang ≤ δ, „schlimmstenfalls 11 bzw. 8“) habe ich nicht im Einzelnen geprüft.

**Hergeleitet (Ausnahmegerade).** M₀ = K′ ⊕ Θ(J³₀) hat die Dimension 51 − ℓ = k − 1 (K1). Es gilt a_i M₀ ⊆ M nach der Definition von K″ und nach K1 (i). Aus der Kommutativität folgt μ_j ⊗ λ_i = μ_i ⊗ λ_j mit dim M/M₀ = 1. Daraus ergeben sich die Fälle:
- **λ₁, λ₂ unabhängig:** μ = 0, also ist M ein Modul.
- **Beide λ null:** M₀ ist invariant. Ein fehlender Koordinatenvektor e_t ist Eigenvektor beider a_i, und M₀ + Ke_t ist invariant und überdeckend. Für K2 genügt jeder solche Modul, der K′ enthält und M + b₀K′ = K⁶⁴ erfüllt; das sind genau die Annahmen im K2-Beweis.
- **Rang eins:** μ_B = 0 für die Kombination B mit λ_B = 0. M und M₀ zerfallen nach B-Eigenräumen. Die übrigen Blöcke sind invariant, weil die a_i mit B kommutieren. Der β-Block ist eine projektive Gerade und enthält mindestens zwei a-Punkte.

## Punkt 5: Bericht 3, §§1–3

**Hergeleitet (§1).** Die Grundlagen:
- Produktunabhängigkeit folgt aus der Minimalität (B-037).
- F ist der Zeilenraum der C_i, und P₀ = F^⊥.
- Mit K′ = λ⁻¹P₀ gilt K″ = λ⁻²Σ_x μ_x P₀, also ν ∈ M^⊥ ⇔ μ_xη ∈ F für alle x.
- Die Symmetrie Φ_xᵀy = Φ_yᵀx folgt aus Brent mit A = yvᵀ: die linke Seite Σ_i μ_{y,i}μ_{x,i}η_iβ_i(B) ist symmetrisch, und vᵀB durchläuft ganz K¹³.

**Reparatur.** Die Begründung für Φ_x ∈ H⊗Y* („die linke Bildmenge … enthält u⊗ξ“) verstehe ich nicht als Beweis. Ich ersetze sie: Für feste binäre H = n^⊥ haben alle Ausnahmeterme L_iᵀn = 0. Also verschwindet jedes α_i, i ∈ E, auf A = nξᵀ. Ein nur von E-Termen gesehenes Ausgabefunktional z erfüllt z(nξᵀB) = 0 für alle ξ und B, also nᵀz = 0.

**Hergeleitet (§2, bewegliche Fälle).**
- **Quadratisch:** Aus x(s,t)ᵀ L (s,t)ᵀ ≡ 0 mit x = (s², st, t²) folgt L = [[0,b],[−b,d],[−d,0]]. Dieser Raum enthält über jedem Körper keine Matrix vom Rang eins (die Minoren sind b², bd, d²). Zu einem nichtnullen z gibt es ein c mit zc ≠ 0, und mit B = e₀⊗c liegt die Koeffizientenmatrix z Bᵀ = (zc)e₀ᵀ vom Rang eins im Spann der Block-L_i. Das ist unmöglich, also z = 0. Mit der B-Eigenblockzerlegung aus Bericht 2 folgt M ⊇ K^E.
- **Linear:** L = [[0,b],[−b,0],[e,f]]. Rang eins heißt b = 0, mit Außenrichtung e₂. Mit Φ_{x₀} = φ und Φ_x = ψ (Koeffizientenvergleich über die C_i) gibt die Symmetrie ψᵀx₀ = φᵀx = 0. Wegen ψ = u gᵀ und uᵀx₀ ≠ 0 ist ψ = 0. Für x ⊥ u ist μ_{x,i} = b(x₀v₁ − x₁v₀) ≠ 0 auf den Rang-zwei-Termen. Der Block spaltet wie behauptet.
- **Rang-eins-Dreier (fest):** Wegen u₃ = u₁ + u₂ durchläuft (xᵀu₁, xᵀu₂, xᵀu₃) genau {(c₁, c₂, c₁ + c₂)}. Also liegen g₁ + g₃ und g₂ + g₃ in F. Die Trennung nach den unabhängigen Außenrichtungen u₁, u₃ und die Eindeutigkeit der Koeffizienten geben g_j ∈ F.

**Hergeleitet (§3).**
- **Paritätsrelation:** Vertauscht man x und y in der Brent-Identität mit A = ywᵀ, entsteht die 2×2-Determinante det(x,y)·det(L_i)·det(v,w). Rang-eins-Terme fallen weg, binäre invertierbare L_i haben Determinante 1, also gilt Σ_{Ω_E} η_iβ_i = 0.
- **Paritätsklassen:** Dass verschiedene Matrizen aus GL₂(F₂) genau bei entgegengesetzter Parität eine Summe vom Rang eins haben, ist gerechnet (Anhang A). Die Ersetzungsidentität (A+B)⊗β⊗C₁ + B⊗β⊗(C₁+C₂) = A⊗β⊗C₁ + B⊗β⊗C₂ gilt in Charakteristik 2.
- **Ersetzung eines Rang-zwei-Terms:**
  - u_j⊗R_j := u_j⊗f_j⊗I₂ − (Beiträge der Rang-eins-Faser j) ist eindeutig bestimmt und liegt in Π.
  - Die Darstellung Σ_j (xᵀu_j)Y_j ist nur bis auf ein gemeinsames Y′ eindeutig, und Y′ = 0, weil es zugleich Außenrichtung u₁ und u₂ hätte.
  - Für A = I, B = J habe ich nachgerechnet, dass die Rang-zwei-Beiträge Σ_j (xᵀu_j) u_j⊗r_j⊗β ergeben, mit r_j = (a+b, a), (a, b), (b, a+b) (Anhang A). Also ist R_j = r_j⊗β, ein Produkt mit linkem Rang eins.
  - Die Koeffizienten an einem alten Rang-zwei-Term erfüllen Σ_j c_{ij}u_j = S(C_i) = η_iL_iz ≠ 0. Der Austausch erhält Π und senkt die Zahl der Rang-zwei-Terme.

**Offen bzw. nur grob nachvollzogen.** Die Minimalität ist unter binären Zerlegungen gewählt. Darum muss die Ersetzung binär sein, und dafür braucht es die Spezialisierung in §3 Abs. 3 (primitive rationale Familie, Kürzen gemeinsamer Faktoren, Auswerten in einer binären Richtung). Mein Argument dafür: Ein primitiver Polynomvektor über F₂[T] verschwindet an keiner Stelle. Ist (S, η) dann binär, gilt die Brent-Identität für jedes binäre S automatisch. Die Konstruktion ist schlüssig. Ob aber der „Anteil der Gegenparität“ bei der Spezialisierung wegfallen kann und so die Fallzuordnung stimmt, habe ich nicht im Einzelnen geprüft. Nicht geprüft habe ich auch die Budgetungleichung y + 2σ ≥ 128 − 2k, das Erweiterungsargument mit Grad s − 3 und die gerechneten Tabellen (gemischter Dreier, 54 Quotienten, Nachbarn).

## Punkt 6: Bericht 4, §§2–4

**Hergeleitet (§1).** Die Außenterme rechnen auf A = e₂aᵀ das ⟨1,2,13⟩ (Rang 26, konzis), also dim K = δ. λ·(H-Ausgaberaum) ⊆ K gibt g ≤ δ. Modulo G rechnen die Innenterme AB mod G.

**Hergeleitet (§2, Shitov-Schnitt).** Shitovs Text lag mir nicht vor. Ich habe den Schritt selbst rekonstruiert:
- Nach Quotient und Einschränkung bleiben Breite n = 13 − t und a = g − 2t, ohne ganze verlorene Spalten. Die rechten Auswertungen sind injektiv.
- W ist surjektiv auf (H⊗Y′)/G₀, also dim ker W = r − 2n + a.
- J = D(E₁₁)B(V₂), k₁ und k₂ liegen in ker W.
- Ist k₁(v), k₂(v) ∈ J, also D(E₂₁)B(v) = D(E₁₁)B(v′) und k₁(v) = D(E₁₁)B(v″), dann gibt die Kommutativität der Diagonalen nach Kürzen von D(E₁₁) die Gleichung D(E₂₁)B(E₁₂v + v″) = D(E₁₂)B(v′). Brent modulo G₀ ergibt e₂⊗v₂ + e₁⊗v′₂ ∈ G₀. Also liegt die zweite Zeile von v in proj₂ G₀, und die Abbildung v ↦ v₂ ist auf V₂ injektiv.
- Ergebnis: n − a ≤ 2(r − 3n + a), also 2r ≥ 91 − 3g − t.

Die Generizität (D(E₁₁) invertierbar) gilt, weil die Rang-eins-Idempotenten M₂ aufspannen.

**Reparatur (e-Schranke in §3 Abs. 3).** Die Formulierung „rechte Koeffizienten landen im Relationsraum“ ist für den tatsächlichen Relationsraum der eingeschränkten Produkte falsch. Ein Gegenbeispiel mit zwei Termen: α⊗β und α⊗β′ mit gleicher Ausgabe, β|_U = −β′|_U ≠ 0, β|_{Y′} und β′|_{Y′} unabhängig. Richtig und ausreichend ist dagegen ρ := dim span{β_t|_{K²⊗U}} ≤ r − Rang. Das zeigt die Substitution:
- Wähle ρ Terme, deren β auf K²⊗U unabhängig sind.
- Wähle ein Komplement V′ von K²⊗U, auf dem diese ρ Formen verschwinden. Das gibt es, denn der gemeinsame Kern hat Kodimension ρ und überdeckt zusammen mit K²⊗U alles.
- Der Tensor faktorisiert über B/(K²⊗U), also hat seine Einschränkung auf V′ denselben Rang und höchstens r − ρ Terme.

Damit gilt dim U* ≥ t − 2e mit e = r − ⌈(91 − 3g − t)/2⌉, wie behauptet, und bei g = δ folgt dim U* ≥ 15 − δ (nachgerechnet).

**Hergeleitet (Teile von §3 Abs. 1–2).** Bei g = δ gilt:
- K und der Ausgaberaum zerfallen nach den drei Gruppen.
- Die rechten Spannräume sind direkt, und V = ⊕ξ_i⊗Y_i.
- Y = R₁⊕R₂⊕R₃: Der Dreifachschnitt ist 0, Σ dim R_i ≥ 13, eine Relation landet im Dreifachschnitt. Außerdem Y_i = R_j⊕R_k.
- G = ⊕G_j: Spaltenrang der Gruppenblöcke = dim F_j.
- Gruppe j bekommt bei Eingabe ξ_i⊗u den Anteil ξ_j⊗p_i(u). Ihr H-Beitrag ist proj_j((Aξ_i)_H⊗u).

Ergänzend gilt, was §3 nur behauptet: Die Ausgaben einer Gruppe sind linear unabhängig. Eine Relation c in Gruppe j steht senkrecht auf F_j, also ist λ⁻¹c = (β_s(B₀))_s mit B₀ ∈ ξ_j⊗Y_j. Brent in der Normalzeile gibt dann Σ c_s C_s^N = (v·ξ_j)y₀, also B₀ = 0. Damit fallen Produktraum und Scheibenraum der Gruppe zusammen.

**Lücke (§3 Abs. 2).** Der Schluss „Ihre Scheiben müssen daher von Rang-eins-Scheiben aufgespannt sein. Jede solche Scheibe wäre auf H⊗U* null“ ist nicht begründet:
- Die Rangaussage („wenigstens Rang zwei“) ist nur für Gruppenscheiben ζ∘T_j mit ζ^N = 0 bewiesen, also für Funktionale, die nur den H-Teil lesen. Nur für sie hängt der Block zu R_i von A allein über Aξ_i ab.
- Ein Produkt α_s⊗β_s ist die Scheibe eines ζ_s, das im Allgemeinen auch einen Normalzeilen-Anteil hat.
- Dessen Beitrag N_j(A,u) = Σ_{s∈j} α_s(A)β_s(ξ_j⊗p_i(u))C_s^N hängt über die H-Anteile der Außenformen beliebig von A ab, auch bei a₃ = 0.
- Die Bedingung Σ_j N_j(A,u) = (a₃·ξ_i)u koppelt nur die Summe über die Gruppen. Deren Normalzeilen-Ausgaben überlappen, denn Y_j ∩ Y_k = R_i ≠ 0.
- Ein Produkt vom Rang eins kann deshalb einen nichtnullen H⊗U*-Anteil tragen, ohne dass das Rangargument greift.

Die Bemerkung „letztere Scheiben haben keine Normalzeilenkomponente“ stimmt nur für die G_j-Scheiben: Sie verschwinden auf A = e₂aᵀ, weil λ·ζ(C^H) ∈ K_j. Sie gilt nicht für die Produkte. Eine Reparatur müsste N_j(A_H, u) = 0 für u ∈ U* zeigen oder das Rangargument mit Normalzeilen-Anteil führen. Keins von beiden ist naheliegend.

**Folgen.** Von dieser Stelle hängen ab:
- der Ausschluss der exakten Außenspaltung für δ ≤ 14,
- damit δ ≥ 13 und „höchstens 25 Innenterme“, ebenso die erledigten Marken 28/36, 27/37 und 26/38,
- in §4 dieselbe Zählung „höchstens zwei Dimensionen pro Gruppe“, angewandt auf Produkte, im invarianten Fall wie bei der Zweigruppenkopplung.

Ohne §3 gilt nur die ganzzahlige Schranke aus dem Shitov-Schnitt: δ ≥ 10, also höchstens 28 Innenterme (gerechnet, Anhang A).

**Hergeleitet (Hilfsargument zu zwei festen Kreuzblöcken, als reine lineare Algebra).** Die Einbettungen E_i, E_k seien injektiv. Für e = 1 gibt es drei Fälle:
- **Beide Kreuzblöcke nichtnull:** Ihre Richtungen sind fest. Aus c_i d_k = c_k d_i = 1 folgt Diagonalblock i = s·M_i und Diagonalblock k = s⁻¹·M_k. Also ist φ(s) affin in s und spannt höchstens 2 Dimensionen auf.
- **Ein Kreuzblock null:** a_k = 0 oder b_i = 0 setzt einen Diagonalblock auf null und legt φ fest. Es bleiben höchstens zwei feste Werte.
- **Beide null:** ebenso höchstens zwei feste Werte.

Die Behauptung „höchstens zwei Dimensionen“ trägt also. Die übrige Klassifikation in §4 Abs. 1 (Invarianzlücke, Restträger (2,2) und (2,1,1)) habe ich wegen der Lücke oben nicht weiter geprüft.

---

## Anhang A: Kontrollrechnungen (Python, eigene Fassung)

**Gerechnet.** Skript im Sitzungsverzeichnis (nicht im Repo), Ausgabe:

```
profile 60 7 [(10,8,5,0,41), (11,8,5,0,40), (11,8,5,0,41), (11,9,4,0,40), (12,9,4,0,39), (12,9,4,0,40), (12,10,3,0,39)]
GL2 Paritaet: Summe verschiedener Matrizen hat Rang 1 genau bei Gegenparitaet: True
z (1,0) Zeilen j=1,2,3: [(1,1), (1,0), (0,1)]
z (0,1) Zeilen j=1,2,3: [(1,0), (0,1), (1,1)]
z (1,1) Zeilen j=1,2,3: [(0,1), (1,1), (1,0)]
F4: Mindestgewicht in U ohne Null: 3
delta 10..12: mit Ausschluss g = δ (Bericht 4, §3) leer; delta 13: (g,t) = (12,5), (12,6)
kleinstes zulässiges delta ohne §3: 10
```

Kern des Skripts:

```python
# Profile: Bedingungen aus G, I, H, Lemma B, K1+J30, Kpp, Satz K
for l in range(13):
  for h in range(14):
    n = 13 - h
    for s in range(n + 1):
      if 26+h > l+24 or l+min(2,n) > 2*h or n+l > s+2*h or (s > 0 and s+2 > n): continue
      for k in range(51 - l, 49 - h + 1):
        if k == 51 - l and s + 156 > 4*k: continue
        allp.append((l,h,n,s,k)); binp += [(l,h,n,s,k)] if s == 0 and 2*n <= 13 else []
# Korrekturzeilen: T = (Iz)⊗α_I + (Jz)⊗α_J als symmetrische Matrizen M_k,
# Koordinaten in u1u1, u2u2, u3u3: c3 = M[0][1], c1 = M[0][0]+c3, c2 = M[1][1]+c3
# delta-Bilanz: r = 38-δ, g ≤ δ, t ≤ g//2, 2r ≥ 91-3g-t, ohne g = δ für δ ≤ 14
```

Die Rechnung zu den Korrekturzeilen setzt A = I und B = J = [[0,1],[1,1]] mit J² + J + I = 0 voraus. Die Zeilen stimmen mit (a+b, a), (a, b), (b, a+b) aus Bericht 3, §3 überein.

## Anhang B: Kleine Herleitungen

1. **Minoren nach Frobenius.** Es gilt det[[a², b²], [c², d²]] = a²d² + b²c² = (ad + bc)² in Charakteristik 2. Aus der Unabhängigkeit von x₀, x_i folgt also die von x₀^{[2]}, x_i^{[2]}.
2. **(v^{[2]})ᵀw.** Mit w = (v₂, v₁) ist das v₁²v₂ + v₂²v₁ = v₁v₂(v₁ + v₂). Es verschwindet genau bei den drei binären Punkten von P¹.
3. **Farbprojektoren.** P₁₂ = [[1,0],[0,0]], P₁₃ = [[1,1],[0,0]], P₂₃ = [[0,0],[1,1]]. Aus aP₁₂ + bP₁₃ + cP₂₃ ∈ {0, I₂} folgt a = b = c = 0.
4. **Kernprodukt.** α⊗β = u₀f₀E₀₀ + u₁f₁E₁₁ + u₀f₁E₀₁ + u₁f₀E₁₀ = (u₀+u₁)(f₀+f₁)P₁₂ + u₀f₁P₁₃ + u₁f₀P₂₃ + u₁(f₀+f₁)⊗I₂.
5. **Substitution (Punkt 6).** Ist T(·, W) = 0 und sind β₁|_W, …, β_ρ|_W unabhängig, dann gibt es ein Komplement V′ von W mit β₁ = … = β_ρ = 0 auf V′. Also ist Rang T = Rang T|_{V′} ≤ r − ρ.
