Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 mit θ ≥ 1: Hängestelle H7 (κ₀) und H2 bei ⟨3,2,14⟩ über F₂

Auftrag `auftrag-opus-14-3-kappa.md`. Grundlage ist `opus-14-3-theta-zwei.md` (im Folgenden „Vorgänger“). Ergebnis in Kürze:

- **H2, Zeile (a)** („voll + billig kollinear“) ist unter den Eingängen ausgeschlossen. Die Ω-Kopplung (gemeinsames α_ω in allen drei Farben, Normalen spannen A* ⊗ M) verträgt die Schranken (8, 7, 11) für dim U_c nicht. Das ist eine endliche Rechnung: 14 Klassen der Farbe-2-Lage, jede einzeln mit einem SAT-Löser, Kodierung gegen direkte Rechnung nachgerechnet.
- **H2, Zeile (b)** („billig + billig“) bleibt offen. Das Kopplungsmodell hat bei β = (6, 9, 9) Lösungen. Sie erfüllen auch Lemma S an allen Urbildern ℰ⁻¹(A ⊗ N). Ob die übrigen Aufteilungen von β an der Kopplung scheitern, hat der Löser nicht entschieden.
- **H7 im Zweig von H3a:** κ₀ ≤ 8 habe ich nicht gezeigt. Gezählt wird aber nicht κ₀, sondern κ_out, die Zahl der inaktiven Ω, deren Ebene L verlässt. Dafür gilt stets κ_out ≥ 8. Außerdem hat Schritt 1 des Vorgängers (§5.2, „innen = 9 genau“) eine Lücke: Neben (innen, außen) = (9, 14) bleibt (8, 15) möglich. Im Fall (8, 15) gibt die Zählung auch bei κ_out = 8 keinen Widerspruch. Der Widerspruch steht genau bei (9, 14) mit κ_out = 8.
- **H6** (κ₀ ≤ 11 bei π′ = 1) ist offen. Die Übertragung braucht die ganze straffe Kette bei m = 14. Die einfachen Budgetungleichungen allein kürzen nichts, auch bei m = 13 nicht.

## Tafel

| Punkt | Teil | Ergebnis | Belegart | Eingänge | § |
|---|---|---|---|---|---|
| H7 / H3a | welche Zahl zählt | nicht κ₀, sondern **κ_out**; inaktive Ω mit Ebene L liegen selbst in L² ⊗ K_f² und schaden nicht; stets κ_out ≥ 8 | hergeleitet | E1, E5 | 2.1 |
| H7 / H3a | innen/außen | **Lücke im Vorgänger §5.2, Schritt 1**: (i, o) ∈ {(9, 14), (8, 15)}, nicht nur (9, 14) | hergeleitet, nachgerechnet (`zaehlung.py`) | E1, E5, E6 | 2.2 |
| H7 / H3a | (9, 14), κ_out = 8 | Widerspruch: 33 Produkte spannen das 33-dimensionale Urbild, also ⟨2,2,10⟩ ≤ 33 < 35 | hergeleitet, nachgerechnet | E5, E7 | 2.3 |
| H7 / H3a | (9, 14), κ_out ≥ 9 | **offen**; Fehlbetrag κ_out − 8; genaue Beschreibung in §2.4 | hergeleitet, nachgerechnet | E1, E5 | 2.4 |
| H7 / H3a | (8, 15) | **offen** für jedes κ_out; Fehlbetrag mindestens 1 (bei κ_out = 8) | hergeleitet, nachgerechnet | E1, E5 | 2.3, 2.5 |
| H6 | κ₀ ≤ 11 bei π′ = 1 | **offen**; nötig ist die ganze straffe Kette bei m = 14; die einfachen Budgetungleichungen kürzen weder bei 13 noch bei 14 | hergeleitet, nachgerechnet (`zaehlung.py`) | E8 | 3 |
| H2 (a) | voll + billig kollinear, 24 = 24 | **ausgeschlossen**: Kopplungsmodell mit (u₀, u₁, u₂) ≤ (8, 7, 11) unerfüllbar in allen 14 Farbe-2-Klassen | hergeleitet, nachgerechnet (`farbe2.py`, `kopplung.py`) | E1–E4, E9 | 4 |
| H2 (b) | billig + billig | **offen**; Kopplung bei (u_c) = (8, 8, 8), also β = (6, 9, 9), erfüllbar, auch mit Lemma S an ℰ⁻¹(A ⊗ N); {7, 8, 9} und {7, 7, 10} nicht entschieden; Struktur in §5 | hergeleitet, nachgerechnet (`kopplung.py`, `pruefe_modell.py`) | E1–E4, E6, E9 | 5 |

„Ausgeschlossen“ heißt: Unter den Eingängen E0 bis E9 gibt es im Zweig kein Verfahren. Ungeprüft.

## 1. Eingänge

Jede Aussage steht unter diesen Eingängen. Gegengelesen habe ich keinen, außer wo „nachgerechnet“ steht.

- **E0 (IH_14).** R₂(j) ≥ 5j für 3 ≤ j < 14, R(⟨3,2,1⟩) = 6, R(⟨3,2,2⟩) = 11. Über R(14) setze ich nichts voraus.
- **E1 Gerüst** (übernommen, Vorgänger §1 E1 und §§1–2 von `opus-14-3-theta.md`): r = 69, dim V = 27, β = 27 − π′, Paarbasis, Pakettheorie aus D3 (`chatgpt-13-3-pi-drei.md` §§2–4.1), ℰ: X → A ⊗ M binär und surjektiv vom Rang 12, K = ker ℰ eine Ebene. Für jedes Ω gilt ℰ(ρ_c) = ℓ_c ⊗ α_ω mit demselben α_ω in allen drei Farben. Reine Pfade P ⊗ r erfüllen ℰ(r) ∈ P ⊗ M.
- **E2 Normalenpreis** (übernommen, D3 §3.3, `opus-13-3-pi-drei-quotient.md` §§0, 4):
  - Die Normalen (p ∧ q) ⊗ α_ω der Ω spannen A* ⊗ M (Rang 12). Y-Produkte und Paarprodukte liefern null.
  - U_c := (id ⊗ ℰ)(D_c) hat die Diagonalform U_c = Σ_P P ⊗ P ⊗ M_{P,c}. Hier ist M_{P,c} = {α : P ⊗ P ⊗ α ∈ U_c}. Das ist die Form, die `normalpreis.c` voraussetzt.
  - Eine volle Kollision mit Wert α* ≠ 0 gibt U_c ⊇ Sym²(A) ⊗ ⟨α*⟩.
- **E3 Billige Kollisionen und Lemma S an K** (übernommen, Vorgänger §§1, 4): In der Zeile „billig, billig“ von H2 ist f(K) = 3. V ∩ (A ⊗ K)³ wird dort von den vier Vektoren des Vorgängers §4, Ansatz 3, aufgespannt.
- **E4 Gleichheitsstruktur von H2** (übernommen, Vorgänger §4, Ansatz 2): β ≥ (6, 8, 8), δ = (2, 1, 1). In Zeile (a) gilt β = (6, 8, 10), dim U₀ ≤ dim D₀ = 8, 6 ≤ dim U₁ ≤ 7 und dim U₂ = 11.
- **E5 Paketgerade** (übernommen, `chatgpt-13-3-pi-vier.md` §2):
  - Die reinen Rechten mit Punkt außerhalb L spannen X.
  - Die Normalenprojektion hat Rang 12, aktive Ω liegen in Λ²L ⊗ M.
  - Ein äußeres Ω hat genau einen Punkt X_t ∈ L, mit ℰ-Wert X_t ⊗ α_t.
  - Λ²A/Λ²L ≅ L über p ∧ q ↦ f(p)q + f(q)p.
  - Bei θ = 1 ist h = 4. Alle aktiven Rechten liegen in K_f.
  - Das Π-Urbild von V ∩ (L ⊗ K_f)³ in L² ⊗ K_f² hat die Dimension 2 dim K_f + dim V ∩ (L ⊗ K_f)³.
  - Bei m = 14 ist dim K_f = 10.
- **E6 Lemma S** (übernommen, `fable-beweisarchitektur-m13.md` Zeile 37): f(U) ≤ r − 3j − R(14 − j) für dim U = j. Mit E0 ergibt das f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27.
- **E7 Hopcroft–Kerr** (übernommen, Literatur, wie im Vorgänger): R(⟨2,2,10⟩) ≥ 35 über F₂.
- **E8 Straffe Kette bei 13** (übernommen nur als Beschreibung dessen, was zu übertragen wäre; `chatgpt-straffe-kette-13-3.md` §§2.2–2.5, `fable-beweisarchitektur-m13.md` §6 (K1)–(K5)).
- **E9 Paarbasis** (übernommen, Fable (K2), (K4)): Die r Produkte bilden eine Basis von R = Π⁻¹(V). Die Klassen der inaktiven Ω sind modulo B^E unabhängig.

## 2. H7 im Zweig von H3a (π′ = 4, (0,1,1), θ = 1, alle aktiven Ω in L)

Bezeichnungen wie im Vorgänger §5.2 und in E5. β = 23, sechs Paket-Y, Ω-Zahl 69 − 46 − 6 = 17, dim K_f = 10.

### 2.1 Welche Zahl zählt

**Hergeleitet.** κ₀ teilt sich in κ_in (inaktive Ω mit Ebene L) und κ_out (inaktive Ω mit Ebene ≠ L).

1. Jedes Ω mit Ebene L, ob aktiv oder inaktiv, liegt in L² ⊗ K_f². Seine linken Punkte liegen in L. Für jede Rechte ρ_c gilt ℰ(ρ_c) = ℓ_c ⊗ α (E1), also fℰ(ρ_c) = f(ℓ_c) α = 0. Der Vorgänger zählt in §5.2, Schritt 4, nur die 17 − κ₀ aktiven Ω. Richtig sind 17 − κ_out Ω in L² ⊗ K_f².
2. Die Normalen der aktiven Ω und der Ω mit Ebene L liegen in Λ²L ⊗ M (Dimension 4). Die übrigen 8 Dimensionen von A* ⊗ M kommen also von den κ_out äußeren inaktiven Ω (E2, E5). Daher gilt **κ_out ≥ 8**. Genauer spannen die X_t ⊗ α_t den Raum L ⊗ M auf. Mit M_X = ⟨α_t : X_t = X⟩ gilt Σ_{X ∈ L} X ⊗ M_X = L ⊗ M, also Σ_X dim M_X ≥ 8.

Die Bedingung des Vorgängers „κ₀ = 8“ lautet damit richtig „κ_out = 8“. Sie ist schwächer: Inaktive Ω in L sind erlaubt.

### 2.2 Innen und außen: die Lücke in Schritt 1 des Vorgängers

**Hergeleitet.** Sei I_c = Σ_{P ∈ L} P ⊗ W_{P,c} der innere reine Teil von B_c. Sei i = Σ_c dim I_c die Zahl der inneren Glieder einer reinen Basis und o = β − i die Zahl der äußeren. Die Paarbasis liegt über einer reinen Basis, die I_c fortsetzt. Sei X_c = (f ⊗ id)(B_c) ⊆ X.

- **i ≥ 8.** Jedes äußere inaktive Ω_t hat am Punkt X_t ∈ L die Komponente X_t ⊗ ρ_t. Sie ist rein und liegt in B, weil der Pfad von Ω_t in B = B₀ × B₁ × B₂ liegt. Also liegt sie in I_{c_t}. Ihr Bild unter id ⊗ ℰ ist X_t ⊗ X_t ⊗ α_t. Die drei X ⊗ X für X ∈ L sind in Sym²L unabhängig. Also gilt i = Σ_c dim I_c ≥ Σ_c dim (id ⊗ ℰ)(I_c) ≥ dim Σ_X X ⊗ X ⊗ M_X = Σ_X dim M_X ≥ 8 (§2.1); die mittlere Ungleichung legt die drei Farben in denselben Raum Sym²L ⊗ M.
- **o ≥ 14.** f ⊗ id bildet B_c auf X_c ab, mit einem Kern, der I_c enthält. Also gilt o_c = β_c − dim I_c ≥ dim X_c. Die äußeren reinen Rechten spannen X (E5), also gilt Σ_c dim X_c ≥ dim(X₀ + X₁ + X₂) = 14.

Mit i + o = 23 bleiben **(i, o) = (9, 14) und (8, 15)**.

Der Vorgänger schließt (8, 15) aus. Dazu rechnet er dim(B^E ∩ L ⊗ X) = 23 − 14 = 9 aus. Diese Zahl stimmt (K1 und Bild = X). In die Zählung von Schritt 3 geht aber nicht B^E ∩ L ⊗ X ein, sondern

  B ∩ (L ⊗ X)³ = ⊕_c (B_c ∩ L ⊗ X),  dim = 23 − Σ_c dim X_c.

Wegen 14 ≤ Σ_c dim X_c ≤ o ≤ 15 ist die Summe 14 genau dann, wenn X₀ + X₁ + X₂ direkt ist. Sonst ist sie 15, und ein gemischtes Element b₀ + b₁ + b₂ ∈ B^E ∩ L ⊗ X mit b_c ∉ L ⊗ X liegt nicht in B ∩ (L ⊗ X)³. Bei (9, 14) ist Σ dim X_c = 14 erzwungen, und dann gilt B_c ∩ L ⊗ X = I_c. Bei (8, 15) ist Σ dim X_c ∈ {14, 15}.

Bei m = 13 tritt die Lücke nicht auf: Dort ist β − m = 8, also (8, 13) die einzige Aufteilung.

**Hergeleitet (Rechte innen).** Es gilt B_c ∩ L ⊗ X ⊆ L ⊗ K_f. Begründung: Für x = Σ_P P ⊗ w_P ∈ B_c ∩ L ⊗ X ist Σ_{P ∉ L} w_P = (f ⊗ id)(x) = 0. Also gilt Σ_{P ∉ L} P ⊗ m_P = ℰ(Σ_{P ∉ L} w_P) = 0, wobei ℰ(w_P) = P ⊗ m_P. Daraus folgt (id ⊗ fℰ)(x) = 0. Damit ist dim V ∩ (L ⊗ K_f)³ = dim B ∩ (L ⊗ X)³ + 4; die Paketvektoren liegen nach E5 in (L ⊗ K_f)³.

### 2.3 Die Zählung

**Hergeleitet, nachgerechnet (`zaehlung.py`, Block H3a).** Sei W = L² ⊗ K_f².

- Das Urbild R ∩ W hat die Dimension 2 · 10 + dim B ∩ (L ⊗ X)³ + 4 (E5).
- In W liegen 2i Paarglieder, 6 Paket-Y und 17 − κ_out Ω.
- Sie sind unabhängig (E9). Zusammen sind es 2i + 23 − κ_out.

| (i, o) | Σ dim X_c | dim R ∩ W | Produkte in W | Ergebnis |
|---|---:|---:|---:|---|
| (9, 14) | 14 | 33 | 41 − κ_out | κ_out = 8: 33 = 33, spannt; ⟨2,2,10⟩ ≤ 33 < 35, **Widerspruch**. κ_out ≥ 9: Fehlbetrag κ_out − 8 |
| (8, 15) | 15 | 32 | 39 − κ_out | Fehlbetrag κ_out − 7 ≥ 1, **kein Widerspruch** |
| (8, 15) | 14 | 33 | 39 − κ_out | Fehlbetrag κ_out − 6 ≥ 2, **kein Widerspruch** |

Bei m = 13 gibt derselbe Block (8, 13) mit 30 = 30 bei κ_out = 8 und 30 < 32 (E5 dort). Mehr unabhängige Produkte als dim R ∩ W kommen nicht vor.

### 2.4 Genaue Beschreibung des Restes κ_out ≥ 9

**Hergeleitet.**

1. κ_out ≥ 9 heißt: Die κ_out Klassen X_t ⊗ α_t ∈ L ⊗ M der äußeren inaktiven Ω haben κ_out − 8 unabhängige Relationen. Gleichwertig: Es gibt eine nichtleere Teilmenge T mit Σ_{t ∈ T} (p_t ∧ q_t) ⊗ α_t ∈ Λ²L ⊗ M. Das verträgt sich mit (K4), denn die Kreuzklassen modulo B^E sind eine andere Größe als die Normalen.
2. Im Fall (9, 14) fehlen in R ∩ W genau κ_out − 8 Dimensionen, die nicht von Produkten in W kommen. Jede solche Dimension ist eine Kombination, in der Produkte außerhalb W vorkommen: äußere Paarglieder, äußere Ω oder Produkte mit linkem Punkt außerhalb L. Nach (K5) ist κ_out ≤ κ₀ ≤ 14, also beträgt der Fehlbetrag höchstens 6.
3. κ_in ist für H3a gleichgültig. Eine Herleitung von „κ₀ ≤ 8“ wäre mehr als nötig. Es genügt: keine Relation unter den X_t ⊗ α_t, und die Aufteilung (9, 14).

Ein Ersatz für die Zählung müsste die Kombinationen aus Punkt 2 in eine Rangschranke für ⟨2,2,10⟩ übersetzen. Keine meiner Rechnungen tut das (§6).

### 2.5 Ansätze zum Fall (8, 15)

Alle drei sind hergeleitet und ohne Ergebnis:

1. *Normalen schärfer.* Bei i = 8 gilt Σ_X dim M_X = 8. Die Farbstücke M′_{X,c} liegen dann an jedem X direkt, und I = ⊕I_c wird von den Endpunkten X_t ⊗ ρ_t erzeugt. Daraus folgt nichts gegen o = 15.
2. *Die Relation in ℰ.* Aus x₀ + x₁ + x₂ = 0 mit x_c ∈ X_c folgt Σ_c Σ_{P ∉ L} P ⊗ m_{P,c} = 0. Die vier äußeren Punkte haben genau eine Relation, ihre Summe. Also ist Σ_c m_{P,c} für alle vier äußeren P gleich. Das ist erfüllbar.
3. *Lemma S an K_f* (f₁₀ = 19). V ∩ (A ⊗ K_f)³ enthält 12 bzw. 13 innere Dimensionen und dazu äußere reine Pfade über K. Das gibt keine Grenze unter 19.

**Die genaue Hängestelle H3a nach diesem Bericht:** (α) Der Fall (8, 15) (Schritt 1 des Vorgängers muss ihn ausschließen oder getrennt behandeln). (β) Im Fall (9, 14) der Rest κ_out ≥ 9, beschrieben in §2.4.

## 3. H6: κ₀ ≤ 11 bei π′ = 1

**Hergeleitet aus E8.** Bei m = 13 kommt κ₀ ≤ 11 aus der ganzen straffen Kette: aus Teil 1 (abstrakter Datensatz bei Breite j), Opus’ Defekt-0/1/2-Schranken, dem Rahmentest, dem Auswertungsfilter (6 + 4 > f₅ = 9) und dem Zwölfer-Einerkern (§2.3, mit Fable R3/Satz 2, Lemma D und `onewide`/`quot1all`-Aufzählungen). Bei m = 14 ändern sich:

- β = 26 statt 24 bei π′ = 1, und (K5) gibt κ₀ ≤ 14 statt 13;
- f_j: f₁₁ = 21 statt 20, f₁₂ = 22 wie bei 13, f₁₃ = 24 statt 25 (dim V), neu f₁₄ = 27; für j ≤ 10 gilt f_j = 2j − 1 wie bei 13;
- die Breite j läuft bis 14.

**Nachgerechnet (`zaehlung.py`, Block H6).** Mit den einfachen Budgetungleichungen aus E8 (r_c ≥ ⌈κ₀/2⌉, Σr_c ≤ min(β, 3j − κ₀, f_j), b ≥ κ₀ − D + j, 7b ≤ 3κ₀ − D, 6b ≤ 2κ₀ − j) bleiben bei m = 14 für jedes κ₀ von 9 bis 14 Restfälle, bei κ₀ = 13 und 14 in den Breiten j = 12, 13, 14. Zur Kontrolle: Bei m = 13 bleiben mit denselben Ungleichungen ebenfalls Restfälle bis κ₀ = 13. Die Kette bei 13 kürzt also erst mit Teil 1 und den Rahmentests. Mehr habe ich nicht übertragen.

**Die genaue Hängestelle H6:** Teil 1 der straffen Kette (Opus’ Stellenbilanz und Defektschranken) bei Breiten bis 14 und Kodimension bis 14. Dazu die Rahmenrechnung (sieben Punktkosten, Zweier-Spaltenräume) mit den Zahlen bei 14 und der Zwölfer-Einerkern mit der neuen Lage von f₁₃.

## 4. H2, Zeile (a): voll + billig kollinear

### 4.1 Das Kopplungsmodell

**Hergeleitet aus E1, E2, E4.** Farbe 2 ist voll mit dem Wert α*, Farbe 1 billig kollinear, Farbe 0 ohne Kollision. Der Fall, in dem Farbe 1 voll und Farbe 2 billig ist, geht aus diesem durch Vertauschen der Farben 1 und 2 hervor. Ein Ω (ℓ₀, ℓ₁, ℓ₂) = (p, q, p + q) wird dabei zu (p, p + q, q), also wieder zu einem Tripel derselben Form mit derselben Normale.

1. *Zulässigkeit.* Für jedes Ω und jede Farbe c gilt (id ⊗ ℰ)(ℓ_c ⊗ ρ_c) = ℓ_c ⊗ ℓ_c ⊗ α_ω ∈ U_c. Also ist α_ω ∈ M_{ℓ₀,0} ∩ M_{ℓ₁,1} ∩ M_{ℓ₂,2}.
2. *Spann.* Die Normalen n(p, q) ⊗ α_ω der zulässigen Tripel spannen A* ⊗ M (E2). Gleichwertig: Für jedes T ≠ 0 in Hom(M, A) ≅ (A* ⊗ M)* gibt es ein zulässiges Tripel mit n(T α) = 1.
3. *Dimension.* Unter den sieben P ⊗ P in Sym²A gibt es genau eine Relation, die Summe aller sieben. Also gilt u_c = Σ_P dim M_{P,c} − s_c mit s_c = dim ∩_P M_{P,c}. Das bestätigt `pruefe_modell.py` an jedem Modell; `normalpreis.c` hat es an allen Tupeln nachgerechnet.
4. *Schnitt null.* Die Normalen der Farbe c liegen in Σ_P P^⊥ ⊗ M_{P,c}. Modulo A* ⊗ ∩M_P hat dieser Raum höchstens die Dimension 2(Σ dim M_P − 7s), also insgesamt höchstens 3s + 2(u + s − 7s) = 2u − 9s. Er muss 12 erreichen. Bei u ≤ 10 folgt s = 0. In Farbe 2 rechne ich modulo α*: U₂ ⊇ Sym²(A) ⊗ ⟨α*⟩ (E2), also u₂ = 6 + ū mit ū = Σ dim M̄_P − dim ∩ M̄_P in M̄ = M/⟨α*⟩. Ist ∩ M̄_P ≠ 0, so ist u₂ ≥ 12.
5. *Schranken.* Nach E4 gilt u₀ ≤ 8, u₁ ≤ 7 und u₂ ≤ 11, also ū ≤ 5. Mit Punkt 4: Σ_P dim M_{P,0} ≤ 8, Σ_P dim M_{P,1} ≤ 7, Σ_P dim M̄_{P,2} ≤ 5.
6. *Farbe 2 genau.* Modulo α* müssen die Normalen A* ⊗ M̄ (Dimension 9) spannen. Jedes M̄_R trägt höchstens 2 dim M̄_R bei, also ist Σ dim M̄_R ≥ 5. Zusammen gilt Σ dim M̄_R = 5, ∩ M̄_R = 0 und Σ_R R^⊥ ⊗ M̄_R = A* ⊗ M̄.

Das Modell ist eine Abschwächung: Jedes Verfahren im Zweig liefert eine Lösung, nämlich M_{P,c} wie in E2 und die tatsächlichen Ω.

### 4.2 Rechnung

**Nachgerechnet (`farbe2.py`, nur Standardbibliothek).** Es gibt 730 541 Tupel (M̄_R) mit Σ dim = 5. Davon erfüllen 192 864 Punkt 6. Unter GL₃(A) × GL₃(M̄) zerfallen sie in **14 Klassen**. Die Schnittbedingung folgt dabei schon aus der Normalenbedingung, wie in Punkt 4; das Programm prüft sie trotzdem. Die Zahl 192 864 stimmt mit der Zahl der minimalen Tupel in `normalpreis.c` überein (`opus-13-3-pi-drei-quotient.md` §4). Das ist dieselbe Menge, von einer unabhängigen Rechnung gezählt. Eine C-Fassung aus der Erkundung (nicht beigelegt) gab dieselben 14 Klassen. Die Symmetrie ist erlaubt: GL₃(M̄) hebt sich blockdiagonal zu Elementen von GL(M), die α* festhalten. Die Bedingungen an die Farben 0 und 1 sind unter ganz GL(M) invariant.

**Nachgerechnet (`kopplung.py`, python-sat, Löser CaDiCaL 1.5.3).** Variablen und Bedingungen:
- Für jede Farbe und jeden Punkt gibt es Zugehörigkeitsvariablen m[c][P][α] mit Abschluss unter Addition.
- Dimensionsanzeiger werden durch je k unabhängige Elemente ausgelöst. Kardinalitätsschranken setzen die Summen von Punkt 5.
- Zulässigkeitsschalter a(p, q, α) erzwingen die drei Zugehörigkeiten.
- Für jedes der 4095 T ≠ 0 verlangt eine Klausel einen zulässigen Schalter mit n(Tα) = 1.
- Farbe 2 wird auf die jeweilige Klasse festgelegt.

**Ergebnis: Alle 14 Klassen sind unerfüllbar.** Die Laufzeit liegt zwischen 11 s und 83 s je Klasse (zwei Läufe parallel). In der Erkundung mit vier parallelen Läufen waren es eine bis vier Minuten, mit demselben Ergebnis. Alle 14 Klassen habe ich zusätzlich mit Glucose 4 gerechnet: ebenfalls alle unerfüllbar, je 21 s bis 393 s (Block 6 von `run.sh`).

**Gegenproben (nachgerechnet).**
- *Kodierung gegen direkte Rechnung* (`kopplung.py fest 1`): 40 Fälle mit zufällig festgelegten M_{P,c} in beiden Modi, je mit den exakten Summen und mit einer um eins verkleinerten Schranke. Die SAT-Antwort stimmt in allen 40 Fällen mit einer Rechnung in der Standardbibliothek überein (Summen der Dimensionen, Rang der zulässigen Normalen). Beide Antworten kommen vor.
- *Eine Einheit Luft in Farbe 2:* Ohne Klassenfixierung mit (8, 7, 6), also u₂ ≤ 12, ist das Modell erfüllbar. Das Modell prüft `pruefe_modell.py` in der Standardbibliothek: u = (8, 7, 6 + 6), Schnitte null, Normalenrang 12.
- Ohne Schranke an Farbe 0, also (28, 7, 5), sind die Klassen 0 bis 3 erfüllbar. Die Schranke an Farbe 0 ist also nötig. Mit (9, 7, 5) bleibt Klasse 0 unerfüllbar; eine Einheit Luft in Farbe 0 reicht dort nicht. Diese Läufe stammen aus der Erkundung mit einer älteren Fassung desselben Programms und sind nicht in `run.sh`.

**Ergebnis H2 (a), hergeleitet unter E0–E4, E9, nachgerechnet:** Die Zeile „voll + billig kollinear“ ist ausgeschlossen. Mit dem Vorgänger §4 sind damit alle Zeilen von H2 mit voller Farbe erledigt.

## 5. H2, Zeile (b): billig + billig

### 5.1 Kopplung

**Hergeleitet aus E1–E4.** Beide Farben 1 und 2 sind billig kollinear, keine Farbe ist voll. Es gilt dim D_c = β_c + δ_c. In D_c ∩ A ⊗ K liegen für c = 1, 2 die Vektoren (P + Q) ⊗ k_c, P ⊗ k_c und Q ⊗ k_c (E3); sie spannen einen Raum der Dimension 2 auf. Also gilt u₀ ≤ β₀ + 2, u₁ ≤ β₁ − 1 und u₂ ≤ β₂ − 1, mit Σβ = 24, β₀ ≥ 6 und β₁, β₂ ≥ 8. Die Schranken summieren sich immer zu 24. Möglich sind (8,7,9), (8,8,8), (8,9,7), (9,7,8), (9,8,7) und (10,7,7). Das Modell (§4.1, Punkte 1–4, ohne volle Farbe) ist unter allen Permutationen der Farben symmetrisch. Es bleiben also {7, 8, 9}, {8, 8, 8} und {7, 7, 10}.

**Nachgerechnet (`kopplung.py ohne 8 8 8 --fix`).** (8, 8, 8) ist erfüllbar. Die Symmetriebrechung „(p, q, α) = (e₁, e₂, e₁) ist zulässig“ ist erlaubt, weil GL₃(A) × GL(M) auf geordneten Punktpaaren mit α ≠ 0 transitiv ist. Das gefundene Modell rechnet `pruefe_modell.py` in der Standardbibliothek nach: Σ dim = (8, 8, 8), Schnitte null, Normalenrang 12, 21 zulässige Tripel. Die Kopplung allein schließt (b) also nicht aus. Die Zeile bleibt mindestens bei β = (6, 9, 9) offen.

**Nicht entschieden** sind {7, 8, 9} und {7, 7, 10}. Ohne Lemma-S-Klauseln lief der Löser je 1700 s, mit ihnen (§5.2) je 1600 s, beide Male ohne Ergebnis. Diese Schranken decken β ∈ {(6,8,10), (6,10,8), (7,8,9), (7,9,8)} bzw. β = (8,8,8). Ob die Kopplung dort trägt, ist also offen. Für die Hängestelle ändert das nichts, denn (6, 9, 9) bleibt in jedem Fall.

### 5.2 Gleichheit und Lemma S an ℰ-Urbildern

**Hergeleitet.** Sei Φ: V → ⊕_c A ⊗ A ⊗ M, v ↦ ((id ⊗ ℰ)(v_c))_c.

- Der Kern von Φ ist V ∩ (A ⊗ K)³, nach E3 von der Dimension 3. Also gilt dim Φ(V) = 24.
- Φ(V) liegt in ⊕_c U_c, und Σ u_c ≤ 24.
- Daraus folgt **Φ(V) = U₀ ⊕ U₁ ⊕ U₂**, und jede Schranke ist erreicht.
- Bei β = (6, 9, 9) heißt das u = (8, 8, 8), D₀ ∩ A ⊗ K = 0 und U_c = (id ⊗ ℰ)(B_c) für c = 1, 2. Der Y-Anteil P ⊗ k_c liegt im Kern, und B_c ∩ A ⊗ K = ⟨(P + Q) ⊗ k_c⟩.

Für jeden Teilraum S ⊆ A ⊗ M hat U_S := ℰ⁻¹(S) die Dimension 2 + dim S, und es gilt V ∩ (A ⊗ U_S)³ = Φ⁻¹(⊕_c U_c ∩ A ⊗ S). Lemma S (E6) gibt deshalb

  3 + Σ_c dim(U_c ∩ A ⊗ S) ≤ f_{2 + dim S}.   (S)

Für S = A ⊗ N mit N ⊆ M folgt Σ_{c,P} dim(M_{P,c} ∩ N) ≤ 6, 12, 18 bei dim N = 1, 2, 3.

**Nachgerechnet.**
- `kopplung.py ohne 8 8 8 --fix --lemma-s` nimmt diese Schranken als Klauseln auf. Das Modell ist weiterhin erfüllbar.
- `pruefe_modell.py` rechnet (S) für beide Modelle exakt nach: für alle S = Q ⊗ N mit Q ein Punkt, eine Gerade oder ganz A und N ≠ 0 beliebig, das sind 990 Teilräume. Es gibt keine Verletzung. In 15 bzw. 19 Fällen gilt Gleichheit.
- Eine Zufallssuche über weitere S (je 20 000 Stichproben, nicht beigelegt, keine Aussage ruht darauf) fand ebenfalls keine Verletzung.

**Die genaue Hängestelle H2 (b):** β = (6, 9, 9) mit Φ(V) = U₀ ⊕ U₁ ⊕ U₂, u = (8, 8, 8), U_c = (id ⊗ ℰ)(B_c) für c = 1, 2 und D₀ ∩ A ⊗ K = 0. Dazu kommt eine Kopplungslösung, die Lemma S an allen nachgerechneten ℰ-Urbildern mit Gleichheit an mehreren Stellen erfüllt. Ein Widerspruch braucht Information, die nicht über ℰ läuft: Lemma S an Teilräumen von X, die K nicht enthalten, oder die Klassenformel mit dieser Gleichheitsstruktur. Beides habe ich nicht mehr bearbeitet.

## 6. Gescheiterte Ansätze

Sie stehen hier statt unter `versuche/`, weil der Auftrag genau eine Datei verlangt.

- *Direkte Tiefensuche über die Ω (H2).* Zwei C-Programme haben 12 Ω mit Ebenen, Farbzuordnungen und α aufgezählt, einmal je Farbe-2-Klasse. In zehn Minuten kam keine Ausgabe. Ersetzt durch das SAT-Modell mit vorab aufgezählter Farbe 2. Das entspricht der Lehre aus V-O133: die Gleichheitsfarbe vorab aufzählen und das Übrige dem Löser lassen, aber ohne große Rangbedingungen.
- *Modus „voll“ ohne Klassenfixierung mit (8, 7, 5):* nach zehn Minuten abgebrochen.
- *Projektionsweg für H3a.* Ich wollte R entlang zweier Komplemente auf einen Raum projizieren, in dem die äußeren Kombinationen aus §2.4 zu Produkten werden. Das braucht dim π³(V) ≤ 14 für die Projektion, im Allgemeinen gilt das nicht. (Herleitung aus dem ersten Kontextabschnitt, hier nicht wiederholt; keine Aussage dieses Berichts ruht darauf.)
- *Fall (8, 15) bei H3a:* drei Ansätze in §2.5.
- *Kopplung allein für H2 (b):* trägt nicht (§5.1). Auch mit Lemma S an ℰ-Urbildern nicht (§5.2). Die Läufe zu {7, 8, 9} und {7, 7, 10} kamen in je 1700 s bzw. 1600 s zu keinem Ergebnis; ein nächster Versuch sollte wie bei Zeile (a) die engste Farbe vorab nach Klassen aufzählen.
- *Budgetungleichungen allein für H6:* kürzen nichts (§3). Das ist dieselbe Lehre wie V-M17: Zählen allein reicht nicht.

## 7. Reproduktion

Ordner `opus-14-3-kappa/`.

- `farbe2.py` (Standardbibliothek, etwa 15 s, mit Gegenprobe 30 s): Farbe-2-Lagen von H2 (a), 14 Klassen → `farbe2-klassen.txt`.
- `zaehlung.py` (Standardbibliothek, unter einer Sekunde): Zählung H3a bei m = 13 und 14, Budgetfilter H6.
- `kopplung.py` (python-sat): SAT-Modell für H2, Modi `voll`, `ohne` (mit `--fix`, `--lemma-s`) und `fest` (Kodierungstest).
- `pruefe_modell.py` (Standardbibliothek): rechnet jedes erfüllende Modell unabhängig nach. Geprüft werden Abschluss, u_c direkt und nach Formel, Schnitte, Normalenrang gesamt und je Farbe, sowie Lemma S (S) an 990 ℰ-Urbildern.
- Referenzen: `farbe2-referenz.txt`, `farbe2-klassen.txt`, `zaehlung-referenz.txt`, `fest-referenz.txt`, `zeile-a-referenz.txt`, `kontrollen-referenz.txt`.
- `run.sh` (POSIX), mit den Blöcken:
  1. farbe2, mit der Gegenprobe `--falsch-rang` (mit Normalenrang 8 statt 9 muss sich die Ausgabe ändern; es werden 52 Klassen);
  2. zaehlung, mit der Gegenprobe `--kappa0` (die Lesart des Vorgängers muss sich unterscheiden);
  3. Kodierungstest, 40 Fälle ohne Abweichung;
  4. H2 (a): alle 14 Klassen unerfüllbar, mit zwei Prozessen etwa vier Minuten;
  5. Kontrollen: (8, 7, 6) frei erfüllbar, (8, 8, 8) erfüllbar mit und ohne Lemma-S-Klauseln; jedes Modell durch `pruefe_modell.py`. Dazu die Gegenprobe: Ein Modell mit verfälschter Schranke muss `pruefe_modell.py` ablehnen;
  6. optional (`ZWEITER_LOESER=1`): Block 4 mit Glucose 4.

  Fehlt pysat, legt `run.sh` ein temporäres venv an und installiert `python-sat==1.9.dev27`. Geht das nicht, endet es mit Rückgabewert 3. Rückgabewert 0 gibt es nur, wenn alle Blöcke stimmen. Gelaufen unter `sh` (dash) mit `PYTHONSAFEPATH=1` und `JOBS=2` aus einem fremden Arbeitsverzeichnis, mit frischer Installation von pysat in ein temporäres venv: Rückgabewert 0 nach 465 s. Mit `ZWEITER_LOESER=1` und `JOBS=4` ebenso: Rückgabewert 0 nach 828 s.

## 8. Gelesen, Offenlegung, Verbrauch

**Gelesen:**
- `CLAUDE.md`, der Auftrag, `PROTOKOLL.md` (Überschriften, §5), der Anfang von `STATUS.md` und `LOG.md`.
- Aus `versuche/`: `README.md`, `V-O133-gleichheitsfaelle-sat.md`, `V-M17-kopplungszaehlung.md`, `V-M1415-moonshot-restprofile.md`, `V-F133-rest.md` (Stelle zu κ₀). Inhaltlich gelesen erst nach Beginn der Rechnungen; die Lehren dort widersprechen dem Vorgehen nicht.
- `opus-14-3-theta-zwei.md` und `opus-14-3-theta.md`, beide ganz.
- `fable-beweisarchitektur-m13.md` §§0–9.
- `chatgpt-13-3-pi-vier.md` ganz, `chatgpt-13-3-pi-drei.md` §§1, 5–6, `chatgpt-straffe-kette-13-3.md` Teil 1 und §§2.2–2.5, der Anfang von `chatgpt-13-3-pi-vier-rest.md`, `opus-13-3-pi-drei-quotient.md` §§0–5, eine Stichwortsuche in `chatgpt-13-3-pi-eins.md`.

**Offenlegung:**
- Die Arbeit lief über zwei Kontextabschnitte. Herleitungen aus dem ersten Abschnitt, die ich im zweiten nicht neu herleiten konnte, habe ich weggelassen oder ausdrücklich abgeschwächt. Weggelassen ist etwa eine Aussage über äußere inaktive Ω mit α = 0.
- Aus dem Projektgedächtnis war nichts eingeblendet. Prüfurteile habe ich keine übernommen.
- Für die SAT-Rechnungen habe ich `python-sat` 1.9.dev27 mit pip in ein venv installiert.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke, jeder unter 30 Minuten:
- Farbe-2-Aufzählung (C 0,3 s, Python 15 s);
- 14 Klassenläufe mit CaDiCaL (je 11 s bis 4 Minuten, zweimal gerechnet);
- 14 Klassenläufe mit Glucose 4 (je 21 s bis 393 s);
- Kontrollen (Sekunden bis 3 Minuten);
- vier Läufe zu {7, 8, 9} und {7, 7, 10}, je 1700 s bzw. 1600 s, ohne Ergebnis abgebrochen;
- drei Gesamtläufe von `run.sh`: Der erste brach an einer wirkungslosen Gegenprobe ab, die ich danach ersetzt habe; der zweite dauerte 465 s, der dritte mit Block 6 828 s;
- zwei abgebrochene Tiefensuchen (je etwa 10 Minuten).
