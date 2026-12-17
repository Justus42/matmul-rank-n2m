Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Schwellenrand von plus zwei überall“, Leser 1

Auftrag: `erkundung/format-npm/auftrag-gegenlesung-schwellenrand.md`, Abschnitt „Leser 1“. Leser: Claude Code (Opus 5.5), Sitzung vom 17.12.2026. Ich bin Leser, nicht Autor. Ich repariere nichts.

**Lesestand.** Kopf von `main` beim Start: `7c9618a364341ca618d88885c5fe4eef95c76241`. (hergeleitet)

**Gelesen.** `CLAUDE.md`; der Auftrag; SR = `erkundung/format-npm/chatgpt-schwellenrand.md` vollständig; aus `erkundung/format-npm/opus-plus-zwei-ueberall.md` §1 (Lückentabelle L5, L6) und §3 („Gestalt des Rands, analytisch“, Schritte 1 bis 4), dazu §4 nur zum Vergleich mit (Q-H); als Grundlage nach Bedarf S1 = `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` §§3–5, S2 = `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` §§1–3 und `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1. Die Antwort von Leser 2 habe ich nicht gelesen; sie lag beim Start nicht vor. (hergeleitet)

**Verbrauch.** Ein Rechenblock (Profilaufzählung, unten in Punkt 7.3), unter 30 Minuten. Keine Subagenten, keine Fremdmodelle, kein Lean. (hergeleitet)

**Projektgedächtnis.** Mir wurde nichts zu Prüfurteilen oder Befunden eingeblendet. (hergeleitet)

## Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| 1 | (Z), SR §2 | **trägt** |
| 2 | H_η, SR §2 | **trägt** |
| 3 | (A), SR §3 | **trägt.** Alle vier Ableitungsterme stimmen, auch die Vorzeichen. SR nennt den Term aus ∂_i P₀ = e_iᵀ nicht ausdrücklich; er liefert den zweiten Summanden von (A). Das ist eine Lücke in der Darstellung, nicht in der Rechnung. |
| 4 | (Q), SR §3 | **trägt**, in jeder Charakteristik |
| 5 | Verkürzung, SR §4 | **trägt** |
| 6 | Widerspruch und Beispiele, SR §4 | **trägt** |
| 7 | Reduktion (Opus §3) und Reichweite | **trägt mit Lücke (Darstellung).** Die Rückführung auf (0, 0, d, 0) mit a ≤ δ ≤ δ_max gilt in ganz L5 und ganz L6, relativ zu den Eingängen (K-P+), (Q-out), (10), (1) und (12+). Opus Schritt 1 nennt als Begründung für s = 0 nur (Q-out) und (10). Ohne (K-P+) (u = 0 und die Schranke für δ und q) folgt s = 0 daraus nicht. Die Reihenfolge muss sein: erst (K-P+) gibt u = 0, dann (Q-out) gibt s = 0, dann (1) gibt δ ≥ a und (K-P+) gibt q = 0. In dieser Reihenfolge schließt die Kette ohne Zirkel. Die Voraussetzungen von (K-P+) sind im ganzen Rand erfüllt. |

Gesamtbild (hergeleitet): Ich finde in SR §§2–4 keinen Fehler. Der neue Ausschluss ist so stark wie seine Eingänge: die Reduktion, also (K-P+) mit (K-DG) und damit Mirandola–Zémor Thm 3.3, ferner (DG), (Q-out), (10) und S1. Diese Eingänge habe ich nach dem Auftrag als gegeben genommen und nicht neu geprüft, außer wo unten vermerkt.

## Punkt 1: (Z)

**hergeleitet.** Im Restprofil ist s = 0, also D_R = 0 und U' = U, f_i = F_{x_i}. ρ = rk f₁ = d, daher dim N = dim ker f₁ = b − d. δ ist nach S1 §3 genau dim Σ_{i≥2} f_i(N) = dim D. D' ist eine Hyperebene in D; sie existiert, weil δ ≥ 1 (sogar δ ≥ a ≥ 2 nach der Reduktion; δ ≥ 1 folgt schon aus (1), da k = am ≥ 2(d+1) > d = ρ).

**hergeleitet.** Für η ∈ N liegt f_i(η) für i ≥ 2 schon in D. Die Bedingung f_i(η) ∈ D' ist also das Verschwinden einer Linearform D → D/D' ≅ F, zusammengesetzt mit f_i|_N. Das sind d − 1 lineare Bedingungen auf N, also dim N' ≥ (b − d) − (d − 1) = b − 2d + 1. Wegen b = am ≥ 2(d+1) ist das mindestens 3. Für den Beweis genügt dim N' > b − 2d. Punkt 1 trägt.

## Punkt 2: H_η

**hergeleitet.** x ↦ q_x ist F-linear, also auch x ↦ F_x(η) = Σ c_i f_i(η) für x = Σ c_i x_i mit c_i ∈ F. Für η ∈ N' gilt f₀(η) = q_{x₀}B_η mod B = 0 (q_{x₀} = 1), f₁(η) = 0 (η ∈ N), f_i(η) ∈ D' für i ≥ 2. Das Bild von x ↦ F_x(η) liegt in D', Dimension δ − 1. Der Kern H_η hat Dimension mindestens n − (δ − 1) = d + 2 − δ. H_η ist ein F-Teilraum von X, und x ∈ H_η heißt genau q_x B_η ∈ B. Punkt 2 trägt.

**hergeleitet.** Dass H_η von η abhängt, ist harmlos. Die Schlüsse in §3 und §4 werden für genau ein festes η geführt. Die Verkürzung in §4 benutzt nur N', nicht H_η.

## Punkt 3: (A)

**hergeleitet (Brent-Identitäten).** Mit α_t, β_t, O_t über K und W(c) = Σ_t c_t O_t (F-linear) gilt, da P₀v_j = 0, P₀e₀ = 1, e_iᵀv_j = δ_ij für i, j ≥ 1:

- W(A_x B_ζ) = x P₀ Σ_j v_j y_jᵀ = 0 für jedes x ∈ F^n, auch für nichtkonstantes x;
- W(A_x D_y) = x (P₀e₀) yᵀ = x ⊗ y, mit D_y = (β_t(e₀yᵀ))_t;
- W(A_x^{(i)} B_ζ) = x e_iᵀ Σ_j v_j y_jᵀ = x ⊗ π_iζ, mit A_x^{(i)} = (α_t(x e_iᵀ))_t.

Das sind die drei Identitäten aus SR §3. Sie stimmen.

**hergeleitet (Ableitungen).** ∂_i := ∂/∂z_i ist eine K-Derivation von F = K(z₁, …, z_a). Sie wirkt koordinatenweise. Für x ∈ F^n und ζ = (y₁, …, y_a) ∈ U:

- ∂_i A_x = A_{∂_i x} + A_x^{(i)}, denn ∂_i(x P₀) = (∂_i x)P₀ + x e_iᵀ;
- ∂_i B_ζ = B_{∂_iζ} − D_{π_iζ}, denn ∂_i v_j = −δ_ij e₀.

**hergeleitet (Herleitung von (A)).** Für festes x ∈ H gilt in F^r die Identität A_x μ = B_{E_η x}. Ableiten nach z_i ergibt

(∂_iμ) A_x = B_{∂_i(E_η x)} − D_{π_i E_η x} − A_{∂_i x} μ − A_x^{(i)} μ.

Multipliziere mit A_{x'} (x' ∈ H) und wende W an. Die vier Terme rechts:

1. W(A_{x'} B_{∂_i(E_η x)}) = 0, Form W(A·B).
2. −W(A_{x'} D_{π_iE_ηx}) = −x' ⊗ π_iE_ηx. Das ist der Term aus der Kanalbasis v_j.
3. −W(A_{∂_i x} μ A_{x'}) = −W(A_{∂_i x} B_{E_ηx'}) = 0. Hier geht nur x' ∈ H ein (μA_{x'} = B_{E_ηx'}). ∂_i x muss nicht in H liegen. A_{∂_i x} ist ein gewöhnlicher Auswertungsvektor, weil W(A_{x''}B_ζ) = 0 für jedes x'' ∈ F^n gilt.
4. −W(A_x^{(i)} μ A_{x'}) = −W(A_x^{(i)} B_{E_ηx'}) = −x ⊗ π_iE_ηx'. Dieser Term kommt aus ∂_iP₀ = e_iᵀ, also aus der Ableitung von A_x selbst.

Summe: W((∂_iμ)A_xA_{x'}) = −x'⊗π_iE_ηx − x⊗π_iE_ηx'. Das ist (A), mit beiden Vorzeichen. Die rechte Seite ist symmetrisch in x, x', wie es die linke sein muss. μ = B_η/u₀ wird als fester Vektor abgeleitet; eine Ableitung von u₀ tritt nicht gesondert auf. Alle Ableitungen bleiben in F. (hergeleitet)

**hergeleitet (Linearität und Injektivität von E_η).** E_η ist wohldefiniert und F-linear, weil H ein F-Teilraum ist, x ↦ q_xB_η linear ist und B: U → B injektiv ist (S1 §3). Aus E_ηx = 0 folgt A_xB_η = 0, nach (SN) also x = 0. E_η ist injektiv.

**Bemerkung zur Darstellung (hergeleitet).** SR beschreibt die Terme 1 und 3 als verschwindend und Term 2 als „übrigen Term“ aus v_j. Term 4, der den zweiten Summanden −x⊗π_iE_ηx' liefert, wird nicht gesondert genannt. Die Formel (A) enthält ihn richtig. S1 §5.1 nennt ihn ausdrücklich („W((∂_iA_x)B_{E_η x'}) = x⊗π_iE_ηx'“). Ich werte das nicht als Lücke im Beweis. Punkt 3 trägt.

## Punkt 4: (Q)

**hergeleitet (T + Tᵀ = 0).** Sei Q(Z) = Σ_{k≤l} T_{kl} Z_kZ_l mit T_{kl} ∈ F und μ·Q(A_{h₁}, …, A_{h_e}) = 0 koordinatenweise. Für jede Koordinate t ist μ_t ∈ F oder Q(…)_t ∈ F das Nullelement von F. Im ersten Fall ist (∂_iμ)_t = ∂_i(0) = 0. Also (∂_iμ)Q(A) = 0. Die Koeffizienten T werden dabei nicht abgeleitet; sie dürfen in F liegen. Wende W an und setze (A) ein, mit g_k := π_iE_ηh_k:

0 = −Σ_{k≤l} T_{kl}(h_l⊗g_k + h_k⊗g_l) = −Σ_{k,l} S_{kl} h_l⊗g_k, S := T + Tᵀ.

Die Diagonale stimmt: S_kk = 2T_kk, und der Term k = l liefert 2T_kk h_k⊗g_k. Weil h₁, …, h_e linear unabhängig sind, folgt Σ_k S_{kl} g_k = 0 für jedes l, also π_iE_η(Σ_k S_{kl}h_k) = 0 für alle i = 1, …, a. Die Projektionen π₁, …, π_a auf U = Y^a sind gemeinsam injektiv, E_η ist injektiv, die h_k sind unabhängig. Daraus folgt S = 0. (hergeleitet)

**hergeleitet (Charakteristik ≠ 2).** S = 0 gibt T_kl = 0 für k < l und 2T_kk = 0, also Q = 0.

**hergeleitet (Charakteristik 2).** S = 0 gibt nur T_kl = 0 für k < l. Es bleibt Q = Σ_k T_kk Z_k². Für t ∈ supp μ sei λ_t: H → F, x ↦ (A_x)_t. Weil x ↦ μA_x = B_{E_ηx} auf H injektiv ist, haben die λ_t mit μ_t ≠ 0 keinen gemeinsamen Kern in H und spannen H*. Die Funktion φ ↦ Σ_k T_kk φ(h_k)² auf H* ist in Charakteristik 2 additiv und erfüllt f(cφ) = c²f(φ). Ihre Nullstellenmenge ist also ein F-Teilraum. Er enthält das Erzeugendensystem {λ_t}, also ganz H*. Einsetzen der dualen Basis h_k* gibt T_kk = 0. Also Q = 0. Der Hinweis auf den Basiswechsel in SR ist dafür nicht nötig, aber richtig.

**hergeleitet (Ergebnis).** Die Abbildung von den quadratischen Formen in e Variablen (Dimension C(e+1, 2)) nach F^r, Q ↦ μQ(A_h), ist injektiv. Die Vektoren μA_{h_k}A_{h_l} (k ≤ l) sind also linear unabhängig. Es gilt q_xq_{x'}B_η = u₀⁻¹ μA_xA_{x'}, und Multiplikation mit dem invertierbaren Diagonalfaktor u₀⁻¹ erhält die Dimension. Also dim 𝒜_H²B_η = C(dim H + 1, 2). Ferner ist q_{x'}(q_xB_η) ∈ q_{x'}B ⊆ 𝒜B = P für x, x' ∈ H, also 𝒜_H²B_η ⊆ P. Punkt 4 trägt.

## Punkt 5: Verkürzung

**hergeleitet.** dim B(N') = dim N' ≥ b − 2d + 1, weil B injektiv ist. Die Koordinatenfunktionale eingeschränkt auf B(N') spannen B(N')*. Man kann also b − 2d von ihnen wählen, die auf B(N') linear unabhängig sind. Unabhängigkeit auf dem Teilraum B(N') ⊆ B ⊆ P vererbt sich auf P. Ihr gemeinsamer Nullraum in P hat genau die Dimension dim P − (b − 2d) = (b + d) − (b − 2d) = 3d. Dabei ist dim P = k + s + l = am + d im Restprofil.

**hergeleitet.** Der gemeinsame Kern der b − 2d Funktionale auf B(N') hat Dimension mindestens dim N' − (b − 2d) ≥ 1. Es gibt also η ∈ N' \ {0} mit B_η = 0 auf diesen Koordinaten.

**hergeleitet (alle Quadriken im Schnitt).** Produkte sind koordinatenweise. Ist (B_η)_t = 0, dann ist (q_xq_{x'}B_η)_t = (q_x)_t(q_{x'})_t · 0 = 0. Also liegt 𝒜_H²B_η im Nullraum dieser Koordinaten und nach Punkt 4 in P, zusammen in einem Raum der Dimension 3d. Zur Reihenfolge: D' wird vor η gewählt, die Koordinaten werden vor η gewählt, H_η erst danach. (Z) hängt nicht von η ab, und (Q) braucht nur das eine gewählte η. Die Reihenfolge ist zulässig. Punkt 5 trägt.

## Punkt 6: Widerspruch und Beispiele

**hergeleitet.** Aus δ ≤ ⌊d/2⌋ − 1 folgt dim H_η ≥ d + 2 − δ ≥ d + 3 − ⌊d/2⌋ = ⌈d/2⌉ + 3 = u* + 3. Dann gilt C(dim H_η + 1, 2) ≥ C(u* + 4, 2) = (u*² + 7u* + 12)/2. Das ist größer als 6u*, weil u*² − 5u* + 12 > 0 (Diskriminante 25 − 48 < 0). Und 6u* ≥ 3d. Zusammen gilt C(dim H_η + 1, 2) > 3d, im Widerspruch zu Punkt 5. Ich habe die Ungleichung zusätzlich für 6 ≤ d ≤ 59 und alle zulässigen δ ausgezählt (siehe Punkt 7, Spalte „SR-Widerspruch“). Es gab keine Ausnahme. (hergeleitet, Rechnung)

**hergeleitet (⟨7,3,7⟩, ⟨7,3,8⟩).** n = 7, p = 3: d = 6, a = 2, δ_max = 2. Für m = 7 bzw. 8 gilt ⌈(am − d)/(d − 1)⌉ = ⌈8/5⌉ = 2 bzw. ⌈10/5⌉ = 2, also δ = 2. Das stimmt mit dem aufgezählten Profil in Opus §3 überein. b = 14 bzw. 16, dim N' ≥ 3 bzw. 5. Verkürzt wird um 2 bzw. 4 Koordinaten; es bleibt 3d = 18. dim H_η ≥ 6, also C(7, 2) = 21 > 18. Die Längen sind (n+p)m + d = 76 bzw. 86. Nach S1 gilt R ≥ (n+p)m + n − 1 = 76 bzw. 86. Mit dem Ausschluss der Länge 76 bzw. 86 folgt R_K(⟨7,3,7⟩) ≥ 77 und R_K(⟨7,3,8⟩) ≥ 87, relativ zu den Eingängen. Punkt 6 trägt.

## Punkt 7: Reduktion und Reichweite

### 7.1 Voraussetzungen von (K-P+)

**übernommen (antigravity §2.1.2, S2 §2.3).** (K-P+) entsteht aus (P+ mit Schlupf) durch Einsetzen von (K-DG-Kette). Ich zähle die Voraussetzungen auf:

| Voraussetzung | Herkunft | Im Rand L5/L6 erfüllt? |
|---|---|---|
| e = d (Länge (n+p)m + d) | Rahmen | ja, genau die betrachtete Länge |
| d ≥ 4, a ≥ 2, m ≥ d + 1 | (K-DG-Kette) | ja: d ≥ 6, a ≥ 2, m ≥ n = d + 1 |
| 2 ≤ a ≤ d, m ≥ n | Rahmen von S2 §2.3 | ja: in L6 ist a ≤ ⌊d/2⌋ |
| (W) w ≥ 1 − d | S2 §2.3, aus h ≥ d(d−1) und (10) | ja, für jedes m ≥ d + 1 |
| Klein-j-Zweig l < ad, also w ≤ d − 1 | aus (12+) und (10) | ja, siehe unten |
| (DG) mit v = 1 − w ≤ d < m bzw. v = 1 | S2 §2.2 | ja, wegen m ≥ d + 1 |
| (K-DG) mit Δ ≤ σ_w ≤ d − 1, w < d − σ_w | antigravity §2.1.1; Eingang Mirandola–Zémor Thm 3.3 | ja, im Beweis von (K-DG-Kette) hergestellt |

**hergeleitet (Klein-j-Zweig, nachgerechnet).** (12+) lautet Lu + aδ + Cq ≤ d(a+1) mit L = a(d−1) − 1 ≥ C = a(d−2)/2 − 1.

- a = 2, d ≥ 7: Aus u + q ≥ 6 folgt LHS ≥ 6(d − 3) > 3d. Also u + q ≤ 5 und l ≤ d + 5 < 2d.
- a = 2, d = 6: Es gilt 9u + 2δ + 3q ≤ 18, also u + q ≤ 6. Gleichheit nur bei u = δ = 0, q = 6. Dann ist k ≤ ρ = 6 nach (1), s ≥ 14 − 6 ≥ 2, und (10) verlangt k ≥ 11. Widerspruch. Also l ≤ 11 < 12.
- a ≥ 3, d ≥ 5: 6C − d(a+1) = (2a−1)d − 6a − 6 ≥ 4a − 11 ≥ 1. Also u + q ≤ 5 und l ≤ d + 5 < ad.

Damit gilt (K-P+) in ganz L5 und ganz L6. Die Bedingung m < m₀ wird dafür nicht benutzt.

### 7.2 Schritte 1 bis 3 von Opus §3

**hergeleitet (Schritt 2, u = 0, zuerst).** Ohne Annahme über s oder δ: Der u-Koeffizient d − 2 − 1/a in (K-P+) ist größer als die rechte Seite d/a − a + 1 (bei a = 2: d − 5/2 > d/2 − 1 für d > 3; bei a ≥ 3 erst recht). Die übrigen Koeffizienten sind nichtnegativ, weil (d − 4)/2 − 1/a ≥ 0 für d ≥ 5. Also u = 0, ρ = d.

**hergeleitet (Schritt 1, s = 0).** Angenommen s > 0. Mit u = 0 gilt k ≤ d + (d−1)δ nach (1) und l = d + q, also k + l ≤ 2d + (d−1)δ + q.
- a = 2: (K-P+) gibt δ + ((d−5)/2)q ≤ d/2 − 1. Weil (d−1)(d−5)/2 ≥ 1 für d ≥ 6, gilt (d−1)δ + q ≤ (d−1)(d/2 − 1), also k + l ≤ Q_n − 1 − (d − 1) < Q_n − 1.
- a ≥ 3: Ist d/a − a + 1 < 0, widerspricht (K-P+) sofort. Sonst gilt k + l ≤ 2d + (d−1)(d/a − a + 1) < 2d + d(d−1)/2 = Q_n − 1, wegen (d−1)((d−4)/2 − 1/a) ≥ 10/3 > 1 und d/a − a + 1 ≤ d/3 − 2 < d/2.

Beide Fälle widersprechen (Q-out). Also s = 0 und k = am. Das ist die Rechnung aus antigravity §2.1.3, Punkte 2 und 3. Dort wird m ≥ m₀ nur gebraucht, um s > 0 zu erzwingen. Der Schluss „s > 0 ist unmöglich“ gilt für jedes m ≥ d + 1.

**hergeleitet (Lücke in der Darstellung).** Opus Schritt 1 begründet s = 0 nur mit „(Q-out) und (10)“. Ohne die obere Schranke für k + l aus (K-P+) folgt das nicht. (10) geht nur über (W) und den Fall d = 6 des Klein-j-Zweigs ein. Die Aussage ist richtig. Die Begründung muss aber (K-P+) nennen und vor Schritt 1 die Elimination von u setzen. Einen Zirkel gibt es nicht: u = 0 braucht weder s = 0 noch δ ≥ a.

**hergeleitet (Schritt 2, δ ≥ a und q = 0).** Mit s = 0 und u = 0 gibt (1): am ≤ d + (d−1)δ. Mit m ≥ d + 1 folgt δ ≥ ((a−1)(d−1) + 2a − 1)/(d − 1) > a − 1, also δ ≥ a. Dann gilt:
- a = 2: ((d−5)/2)q ≤ d/2 − 3, also q ≤ (d−6)/(d−5) < 1.
- a ≥ 3: ((d−4)/2 − 1/a)q ≤ d/a − 2a + 1. Die rechte Seite ist kleiner als der Koeffizient, weil d/a − d/2 < 0 < 2a − 3 − 1/a. Also q < 1. Bei a = 3 ist das genau q ≤ (2d − 30)/(3d − 14) aus Opus.

Also q = 0 und l = ρ = d. (hergeleitet)

**hergeleitet (Schritt 3).** δ ≥ ⌈(am − d)/(d − 1)⌉ aus (1). Die Ganzzahligkeit gibt δ ≤ ⌊d/2⌋ − 1 (a = 2) bzw. δ ≤ ⌊d/a⌋ − a + 1 (a ≥ 3). Der Bereich ist genau für m < m₀ nicht leer. Das stimmt mit den Formeln für m₀ in Opus §1 überein.

**hergeleitet (Schritt 4).** σ_w ≥ d − d/a folgt aus (K-DG-Kette) mit l = d. SR braucht diesen Schritt nicht.

### 7.3 Rechenprobe

**hergeleitet (Rechnung).** Ein Python-Skript im Scratchpad der Sitzung, nicht abgelegt, zählt für 7 ≤ n ≤ 60, 3 ≤ p ≤ ⌊(n−1)/2⌋ + 1 und n ≤ m < m₀(n,p) alle ganzzahligen (u, q, δ, k) mit 0 ≤ u, q ≤ 11 auf. Filter: l ≤ m + d, (12+), (1), (10), (Q-out) bei s > 0, (K-P+) im Klein-j-Zweig. Ein Profil im Groß-j-Zweig oder außerhalb von (0, 0, d, 0) mit a ≤ δ ≤ δ_max würde gemeldet. Für jedes überlebende Profil prüft es außerdem C(d + 3 − δ, 2) > 3d. Ergebnis: siehe Zeile unten. Die Schranke u, q ≤ 11 ist nach 7.1 (u + q ≤ 6) keine Einschränkung.

- 7 ≤ n ≤ 60, alle Tripel in L5 und L6 (22211 Tripel): 199480 überlebende (m, u, q, δ, k)-Profile. Alle haben u = q = s = 0 und a ≤ δ ≤ δ_max. Kein Profil liegt im Groß-j-Zweig. Bei allen gilt C(d + 3 − δ, 2) > 3d.
- Gegenprobe: 7 ≤ n ≤ 30, m₀ ≤ m < m₀ + 30, dieselben Filter: 0 Profile. Das passt zu „m < m₀ genau dann, wenn der δ-Bereich nicht leer ist“.

Die Rechnung prüft nur die ganzzahlige Reduktion, nicht die Eingänge.

### 7.4 Reichweite für L6

**hergeleitet.** SR §4 benutzt aus dem Profil nur: s = 0, u = q = 0 (ρ = l = d), 1 ≤ δ ≤ ⌊d/2⌋ − 1, b ≥ 2d. Für a ≥ 3 ist δ_max = ⌊d/a⌋ − a + 1 ≤ ⌊d/3⌋ − 2 ≤ ⌊d/2⌋ − 1, und b = am ≥ 3(d+1). Nach 7.2 erschöpft die Reduktion das Profil in ganz L6. Der Widerspruch überträgt sich also ohne weiteren Fall auf L6. Ebenso auf L5. Die Bedingung m < m₀ wird in SR nicht gebraucht; für m ≥ m₀ ist der δ-Bereich ohnehin leer.

**offen.** Diese Reichweite hängt an den Eingängen, die ich nach dem Auftrag als gegeben genommen habe: (K-DG) mit Mirandola–Zémor Thm 3.3 (über (K-DG-Kette)), (DG), (Q-out) samt der gewichteten Quadrikeninjektivität auf D_R, (10), das Sternbudget (2), (6) und (SN) aus S1. Wird einer davon widerlegt, fällt die Reduktion, nicht aber SR §§2–4 als bedingte Aussage über das Restprofil.

## Offenlegung

- Ich habe nur diese Datei angelegt. (hergeleitet)
- Keine Reparatur. Die Darstellungslücken in Punkt 3 und Punkt 7 habe ich benannt, nicht geschlossen. (hergeleitet)
- Kein Statuswort außer in der ersten Zeile. Nichts hier ist geprüft im Sinn von Abschnitt 5 des Protokolls. (hergeleitet)
