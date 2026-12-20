Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Kette zu ⟨3,2,10⟩ über F₂

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/a10-a12/auftrag-opus-gegenlesung-f2-kette.md` (Auftragsnummer `opus-gegenlesung-f2-kette`).

**Lesestand:** `f12045a77d973578e05b45b05d0d610240bf2283`. Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Datei selbst entstand in `9e4d80a15643c0f4b1b8cb7dfae670610dc65a84` auf einem Seitenzweig. Gearbeitet habe ich an genau diesem Stand. Der spätere Commit `0a1c1b4` auf `main` bringt eine Antigravity-Gegenlesung der Farben. Die habe ich nicht gelesen, damit dieser Bericht unabhängig bleibt.

**Belegarten.** *hergeleitet*: eigene Herleitung oder ein eigener Schluss in diesem Text. *nachgerechnet*: eine fremde Herleitung oder Zählung, die ich Schritt für Schritt nachvollzogen oder mit eigenem Programm neu gezählt habe. *übernommen*: aus der genannten Quelle, nicht nachgeprüft. „Lean“ heißt: ein Satz im Quelltext, Fundstelle angegeben. Gebaut habe ich nichts.

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: Astras Programm einmal (unter 1 s), eigene Programme in drei Läufen (je unter 1 min). Ein abgebrochener Lauf von 6 min ohne Pruning ist durch den abgelegten Lauf ersetzt.

**Gelesen.** Die drei Eingänge des Auftrags in den genannten Teilen. Dazu `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §§0–3 ganz, weil Astra dort viele Nummern übernimmt. Lean: `lean/YangBounds/SlopeRestProfiles.lean` ganz, dazu die Stellen, auf die die Kette verweist: `SlopeFiberK52.lean` (`zero_d_brentU`, `zero_brent_quadratic_budgets`, `zero_d_quadratic_bound`), `SlopeHasse.lean` (`zero_d_brentQ`, `zero_d_s_eq_zero`), `SlopeFifteen.lean` (`finrank_HP1_le`, `quadEval_H_injective`), `SlopeRestProfiles.lean` (`c_comb_mem_Z`, `tPair_injective`, der dort benutzte `c_comb_injective`). Außerdem `erkundung/stand.yml` Z. 52–56 und 123–126 (B-043 und Marken). Nicht gelesen: `begleitchat-lesenotiz.md`, `chatgpt-a10-binaere-kartenblaetter.md` und die Quelle C16 der Dreieckskopplung (8). Der Kartenbericht wird für den Schluss nicht gebraucht, siehe Schritt 2.5.

**Programme.** In [`opus-gegenlesung-f2-kette/`](opus-gegenlesung-f2-kette/): `relationen_farben.py` (eigene Nachzählung des Schlussschritts, anders aufgebaut als Astras Programm), `profile_m10.py` (Profilliste) und `lauf.txt` (Ausgabe beider). Python 3, nur Standardbibliothek, Aufruf `python3 -I <datei>`. Astras `enumerate_fano.py` habe ich am Lesestand neu ausgeführt. Die Ausgabe ist zeichengleich mit `run.log`.

---

## Teil 1: Urteil

**Gesamturteil.** Ich habe keinen falschen Schritt gefunden. Astras Ausschluss (Teil 2 der Kette) trägt in jedem Schritt, den ich nachvollzogen habe, bedingt auf die übernommenen Eingänge aus AF und Restprofile. Die Reduktion (Teil 1 der Kette) trägt ebenfalls. Lean deckt davon aber nur DIM1/DIM2, die Nichtnegativität, die Yang-Schranke r ≥ 49 und die Fehlerfreiheit bei d = 0. Lemma F, C₁₀, L = 18 und der A-Rahmen (12) sind Prosa. Offen im strengen Sinn bleibt eine Stelle, die ich nicht prüfen konnte: die Dreieckskopplung (8) aus C16. An ihr hängt die Diagonalreduktion und damit L = 18. Sie ist übernommen, aber gegengelesen (Fable). Eine offene Lücke im eigenen Gang der Kette habe ich nicht gefunden.

Eine Kleinigkeit zum Schluss: Astras §5 braucht das Punktbudget nicht. Der lokale Farbtest allein schließt alle 35 Rangvektoren aus, auch die sieben mit konkurrenten einfachen Geraden (nachgerechnet, Schritt 2.6).

### Teil 1a: Reduktion eines binären 49ers auf A₁₀ mit L = 18

| # | Schritt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| 1.1 | Es gibt keinen Algorithmus kürzer als 49. Nullterme fallen weg (`removeZeroAlpha`). | B-043 `lower_all` (34R ≥ 165m ⇒ R ≥ 49); `SlopeRestProfiles.lean` Z. 504–509 | trägt | Lean, übernommen. Nach Streichen der Nullterme bleibt die Länge 49, sonst Widerspruch zu B-043. Binäre α_t bleiben binär. |
| 1.2 | Bewegter Rahmen, DIM1/DIM2, Defekte nicht negativ | Lean `exists_moving_frame`, `slope_dimension_identities`, `koszul_defects_nonneg` | trägt | Lean. Keine Annahme an die Charakteristik. |
| 1.3 | Lemma F: [J \| a₁²J \| a₂²J] ist injektiv, wenn die α_t binär sind und κ ≠ 0 | Opus §1.1, Anhang B1, B3 | trägt | nachgerechnet. Das Quadrieren der Zeile t gibt α_t(x_i^{[2]}(v^{[2]})ᵀ), weil die Koeffizienten in F₂ liegen. Brent liefert κ·Σ x_i^{[2]} y_iᵀ = 0, und es gilt det X^{[2]} = (det X)². Die Skalierung pro Term ändert a_i nicht. Lean: keiner. |
| 1.4 | κ ≠ 0 im bewegten Rahmen | Opus §2.2, Anhang B2 | trägt | nachgerechnet. In Charakteristik 2 ist κ ∝ v₁v₂(v₁+v₂). Mit v(z) = p + zq und unabhängigen p, q verschwindet keiner der drei Faktoren identisch. Die Rückübersetzung α′(A) = α(SAT), β′(B) = β(T⁻¹B) und w = (T_sh T₀)⁻¹e₁ habe ich an den Definitionen nachvollzogen, aber nicht gegen jede Zeile von `frame_gen` gelesen. |
| 1.5 | Daraus folgen F1–F3: s = 0 und D_H = 0 | Opus §1.2–1.3 | trägt | nachgerechnet. Ist h ∈ H und a₁h ∈ H, so gilt a₁²J(y) = J(y″), und Lemma F gibt y = 0. |
| 1.6 | Mit s = 0 lassen DIM1/DIM2 bei m = 10 nur A₁₀ und C₁₀ zu | Opus §3.1, A2 | trägt | nachgerechnet (`profile_m10.py`). Ohne s = 0 gibt es 48 Tupel, mit s = 0 genau (3,0,0,0,2,3,0) und (4,1,0,0,0,4,0). Damit fällt B₁₀, ohne Astra #1418 und ohne Hilfstupel. |
| 1.7 | C₁₀ fällt: d = 0 ⇒ HP₁ = H ⊕ a₁H ⊕ a₂H, also 12 ≤ m = 10 | Restprofile §2, (6) | Lücke schließbar | hergeleitet. Bei d = 0 gelten B = 0 und EE = 0. Das folgt in Lean aus `zero_d_brentU`, `zero_d_brentQ` (ohne 2 ≠ 0) und `zero_brent_quadratic_budgets`. Mit ψ = 0 und u_i = 0 auf H gibt (2) aus e₀ + a₁e₁ + a₂e₂ = 0 die Gleichung c₁e₁ + c₂e₂ = 0. `c_comb_injective` (Lean) gibt dann e₁ = e₂ = 0. Es fehlt nur ein Lean-Satz, der diese Teile zusammensetzt. Inhaltlich ist der Schritt vollständig. `zero_d_quadratic_bound` ist hier nicht verwendbar, weil er 2 ≠ 0 voraussetzt. |
| 1.8 | A₁₀: d = 0, s = 0 ⇒ jeder Vektor in K₂(H) ist rein diagonal | Restprofile §2.1 nach (8) | trägt bedingt | Der Schritt von (8) zu G(x) = 0 und weiter zu x₁ = x₂ = x₄ = 0 ist nachgerechnet. In Charakteristik 2 hat T_x + T_xᵀ eine Nulldiagonale, und es gilt Σ a_iG_i = 2aᵀT_xa = 0, also G(x) ∈ J³₀. Θ ist injektiv, und es folgt x₄ ∈ W = 0. Die Kopplung (8) selbst ist übernommen (C16, nicht gelesen). Fable hat sie gegengelesen, Zeile 3b laut Opus §1.3. |
| 1.9 | Über F₂ gilt K₂(H) ⊆ D_H = 0, also L = 18 | Opus §1.3, §3.3 | trägt, bedingt auf 1.8 | hergeleitet aus 1.5 und 1.8. Astras eigener Weg für L = 17 (§2) ist ein zweiter, unabhängiger Beleg, braucht aber dieselbe Diagonalität: Die reine Relation hat die Form Σ X_i²h_i. Nur dann gilt F₀(P) ≠ 0 an allen Fano-Punkten, und der Rang auf Y ist höchstens 14. |
| 1.10 | A-Rahmen: \|Ω\| = 11, U = 0, F^Ω = Z, dim S = 19, J = HP₁ ⊕ G₀ | Restprofile (12), (1), (3); AF (2) | trägt | nachgerechnet: F^Ω = Z ⊕ (F^Ω ∩ K′) = Z (modulares Gesetz) und \|Ω\| = 3m − dim S = 11. Übernommen sind q ≤ g + d (also F^Ω ⊆ C) und die Zerlegung C = K′ ⊕ Z (Lean `decomp_gen`). |

### Teil 1b: Eingänge aus AF, die Astra übernimmt (§2)

| # | Schritt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| A.1 | (6): ker(𝓜₃ → C) = 𝒫₁𝓡, und 𝒫₁ ⊗ 𝓡 → 𝓜₃ ist injektiv | AF §1.1 | trägt | nachgerechnet. Der Kern von S³ → C hat Dimension 3·19 − 30 = 27. Für Δ auf J³ ist der Kern H, also hat Δ Rang 27, und der Kern ist Δ(J³). Der Koszul-Lift und das Dimensionszählen kommen ohne 2 ≠ 0 aus. |
| A.2 | ℓ₁, ℓ₂ sind unabhängig, und die Relationsmatrix ist rational unabhängig | AF §1.2, §1.3 | trägt | hergeleitet. Aus ℓ₂ = cℓ₁ folgt eine reine Relation R₂ − cR₁, im Widerspruch zu L = 18. Eine rationale Abhängigkeit ergibt ℓ₂R₁ − ℓ₁R₂ = 0 im Widerspruch zu (6). |
| A.3 | (9): S ∩ F^{Faser P} = 0 | AF §1.3 | trägt | nachgerechnet. Aus D₂A₁ = D₁A₂ folgt A_i = D_ic, weil teilerfremde Linearformen vorliegen. Das ist charakteristikfrei. |
| A.4 | (10)–(12): Normalform, Θ bijektiv auf 𝒳, h_ω ≠ 0 für j = 1 | AF §2.1 | trägt | übernommen. Ich habe nur geprüft, dass h_ω ≠ 0 aus der Unabhängigkeit von p_ω und q_ω folgt. |
| A.5 | (13), (19): Der ganze Pfad (sa+tb) ⊗ (sq+tp) liegt in 𝓥 | AF §2.2, §3.1 | trägt | nachgerechnet auf einem kürzeren Weg. Für ξ ∈ 𝒳 gibt (11) z·ξ = Σa_i qξ_i = 0, l·ξ = Σb_i qξ_i + Σa_i pξ_i = 2Θ(ξ) = 0 und n·ξ = Σb_i pξ_i = 0. Die Gleichungen (11) selbst sind übernommen. |
| A.6 | (20): globale T, N mit Tz = l und Nz = n | AF §3.1 | trägt | übernommen (col Zmat = K′, col Lmat, col Nmat ⊆ K′). |
| A.7 | T8: F^Y = W ⊕ βW, V = ⊕_P X_P, \|Y_P\| = 2d_P; (z_t, β_t z_t) ist eine Basis von X_P² | AF §3.2 | trägt | T8 ist übernommen. In Charakteristik 2 habe ich β²z = βl − n auf Y nachgerechnet: l = βz + a⊗p, n = β·a⊗p. Daraus folgt, dass T und N jeden Block erhalten. |
| A.8 | (21): X_P ⊆ {P ⊗ (P⊗h, x) : F_j(P)·h = ℓ_j(P)x} | AF §3.2 | trägt | übernommen (das ist (14) auf Y). |
| A.9 | (26): Die Projektionen der Ω-z spannen X_P | AF §3.4 | trägt | nachgerechnet aus (9). Ein Funktional auf X_P, das alle Ω-Projektionen tötet, gäbe einen Vektor in K′, der nur auf Y_P getragen ist. |
| A.10 | b_ω ⊗ q_ω mod 𝓥 ist eine Basis von E/𝓥 (dim 30 − 19 = 11) | AF §3.1 | trägt | übernommen, folgt aus Θ bijektiv. |

### Teil 1c: Ausschluss von A₁₀ über F₂ (Astra)

| # | Schritt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| 2.1 | Ω-Stellen liegen auf Fano-Geraden, Y-Stellen auf Fano-Punkten. Die drei binären Argumente (Farben) sind global. Die verketteten Pfadwerte sind bis auf gemeinsame Koordinatenwechsel und einen Skalar pro Stelle binär. | Astra §2, zweiter Absatz | trägt | nachgerechnet. Aus Bᵀ J B = det(B) J folgt c′ᵀJβ′ = det(B)⁻¹(Bc′)ᵀJβ. Im zurückgezogenen Linkskoordinatensystem ist der Linkswert an c′ = B⁻¹c gleich κ_t·α_t c, mit dem Skalierungsfaktor κ_t der Stelle. Damit ist v_c ⊗ R(v_c) = κ_t⁻¹det(B)⁻¹·(binär). Der Skalar ist für alle drei Farben einer Stelle gleich. Also ist der F-Relationsraum der F-Spann des binären. |
| 2.2 | Quotientenklasse: [Q⊗R(P)] = det·[b⊗R(a)]; die h auf einer Geraden sind unabhängig | Astra §2 | trägt | hergeleitet. Weil v⊗R(v) ∈ V für v ∈ B gilt, ist (v,w) ↦ [w⊗R(v)] alternierend. Liegt eine Kombination mit h = 0 vor, so gilt ℓ_i·G′ ≡ 0 auf B. Nicht beide ℓ_i verschwinden auf B, also G′ = 0. |
| 2.3 | L = 17 ist unmöglich, weil der Rang auf Y höchstens 14 < 17 ist | Astra §2, letzter Absatz | trägt, bedingt auf 1.8 | nachgerechnet. Das Argument braucht nur, dass die Y-Punkte binär sind, die Relation diagonal ist (P^{[2]} ≠ 0) und U = 0. Es ist von Lemma F unabhängig. |
| 2.4a | X_P = ⊕_c X_{P,c}; Π_c ist ein Skalar ≠ 0 auf X_{P,c} und null auf den anderen Summanden | Astra §3, erster Absatz | trägt | nachgerechnet. Σ dim U_c = 2d_P folgt aus der Paarbasis. Der Dreifachschnitt ist 0, weil eine binäre Quadrik mit drei Nullstellen null ist. Direktheit: I_a ∩ (I_b + I_c) ⊆ U₁∩U₂∩U₃. Die Dimensionen summieren sich zu mindestens d_P. Keine Farbe ist [1:0], denn sonst wäre a = 0 im Widerspruch zu SC. Also ist ℓ_a(1,0)ℓ_b(1,0) ≠ 0, und der Faktor ist wohldefiniert. |
| 2.4b | 11 ≤ 3w_c − d_c, w_c ≤ d_c, Σd_c = 19 ⇒ (6,6,7); Kern der Summenabbildung ≤ 1 | Astra §3 | trägt | nachgerechnet. Wichtig ist, dass R(P_c) ∈ D_c ohne den späteren Schritt 2.4c folgt: Man wendet ein Funktional f mit f(P_c) = 1 auf P_c⊗R(P_c) ∈ V_c an. Der Schluss ist also nicht zirkulär. |
| 2.4c | Aus P⊗u ∈ V_c folgt P⊗u ∈ X_{P,c} (der entscheidende Schritt) | Astra §3 | trägt | nachgerechnet. Mit f(P) = 0 liegt (f(Q)u_Q) im Kern, der höchstens eindimensional ist. Die beteiligten Q liegen mit P auf einer Geraden. Modulo P bleibt u_{Q₁} = u_{Q₂}. Nach (21) liegen die H-Teile in Q_i ⊗ F³, also h = 0. Dann wäre x ≠ 0 nur an P_* möglich, und Q₁ und Q₂ können nicht beide gleich P_* sein. |
| 2.4d | Träger jeder Ω-Stelle sind genau ihre drei Farbpunkte; die Endpunkte spannen jedes X_{P,c} | Astra §3 | trägt | nachgerechnet. Das folgt aus h ≠ 0 (A.4), der Interpolation und (26). |
| 2.5a | ΣD_c = W; φ hat Rang 10; die 11 verketteten Pfade liegen in ker φ ⇒ zwei binäre Relationen Λ | Astra §4, erster Absatz | trägt | nachgerechnet. Die rechten Zeilen an den drei Farben summieren sich zu R(v₁+v₂+v₃) = R(0) = 0, wenn die Vertreter v_c binär sind (2.1). |
| 2.5b | Σ_{n∋P} R_n(P) = 0; der Inzidenzkern ist {n ↦ Mn} | Astra §4 | trägt | nachgerechnet. Die Komponente (P,c) einer Relation ist null, dann wird über c summiert. Der 2-Rang der Fano-Inzidenz ist 4 (Astras Programm prüft das). Ein Rang über F₂ ist auch der Rang über F. |
| 2.5c | Eine Nichtnullrelation lässt höchstens eine Gerade aus | Astra §4 | trägt | nachgerechnet. M hat Rang 1. Es bleiben vier Geraden in allgemeiner Lage, mit Normalen in einem affinen Komplement, von denen sich keine drei zu null summieren. Die R_n verkleben über ein Dreieck. Eine Quadrik, die auf vier Geraden verschwindet, ist null (F ist unendlich). Dann ist [w⊗R(v)] alternierend auf A, und Σ der vier Normalen = 0 ergibt eine Relation zwischen Basisklassen. |
| 2.5d | Rangvektoren: genau 35, immer 3×1 und 4×2, mit r_n = Stellenzahl | Astra §4 | trägt | nachgerechnet, eigene Zählung: 35 Vektoren, alle vom Typ 3×1 + 4×2, davon 7 konkurrent und 28 Dreiecke. Geraden ohne Stellen sind erfasst (r_n = 0 kostet drei Auslassungen). |
| 2.5e | Lokaler Kern dim 2 = Λ\|_P; er zerfällt nach Farben (Farbtest) | Astra §4, letzte zwei Absätze | trägt | nachgerechnet. Es gilt Σ(t_P − d_P) = 33 − 19 = 14 = 7·2, und Λ\|_P hat Rang 2 nach 2.5c. |
| 2.6 | Punktbudget t_P ≤ 2d_P schließt die 7 konkurrenten Fälle aus; der Farbtest schließt die 28 Dreiecke aus | Astra §5 letzter Absatz, §6 | trägt | nachgerechnet, zwei Wege. (i) Astras `enumerate_fano.py` neu ausgeführt: Ausgabe zeichengleich mit `run.log`. (ii) Eigene Zählung `relationen_farben.py`. Sie arbeitet direkt mit den Spalten von Λ in F₂² und je einer Farbbijektion pro Stelle, nicht mit Farbpaaren. Geprüft werden (G), (R) und die primitive Form des Farbtests, Σ_c rk(Λ-Spalten der Farbe c bei P) = 2. Ergebnis: **0 Belegungen für alle 35 Rangvektoren, auch ohne Punktbudget.** Die Kontrolle mit abgeschwächtem Farbtest (Summe ≤ 3) findet Belegungen, die Null kommt also nicht von einem Suchfehler. Daraus folgt außerdem, dass d_P = t_P − 2 und t_P ≤ 2d_P nur t_P ≥ 4 bedeuten. |
| 2.7 | §5 Vorfilter (κ ≠ 0, Kapazitäten, Viergeradenfilter) | Astra §5 | nicht benötigt | Für den Schluss ist das entbehrlich, wie Astra selbst schreibt. Ich habe es nicht im Einzelnen geprüft. |
| 2.8 | Positivkontrolle am HK-25 und am 50er | Astra §1 | trägt als Programmtest | neu ausgeführt, gleiche Ausgabe. Sie prüft die Rahmensuche, nicht die A₁₀-Schlüsse. |

**Was die Kette insgesamt zeigt (hergeleitet aus den Tabellen).** Angenommen, über F₂ gibt es eine Zerlegung der Länge 49. Dann liegt sie in A₁₀ mit L = 18 (1.1–1.10). Für A₁₀ ist nach 2.1–2.6 kein Fall übrig. Bedingt sind die Eingänge, die als übernommen markiert sind. Am stärksten trägt die Dreieckskopplung (8) aus C16, an der 1.8, 1.9 und 2.3 hängen. Dazu kommen AF (10)–(12), (20), T8 und Restprofile (1)/(3) mit q ≤ g + d. Geprüft im Sinn des Protokolls ist davon nichts, und Lean deckt nur 1.1, 1.2 und die Bausteine von 1.7.

---

## Teil 2: Was sich ergibt

1. **vermutet.** Der Schluss lässt sich verkürzen. Nach 2.6 reicht der lokale Farbtest für alle 35 Rangvektoren. Punktbudget, Kapazitäten und κ-Filter (§5) können ganz entfallen. Die restliche Ausschlusslogik ist dann eine endliche Aussage über Fano-Daten (Λ-Spalten und Bijektionen). Sie ließe sich in Lean mit `decide` oder einer kleinen Aufzählung belegen. Der Prosateil wäre dann auf §§2–4 beschränkt.
2. **vermutet.** Die Farbzerlegung aus §3 hängt nur an drei Dingen: binäre Y-Punkte, (9)/(26) und die Ungleichung |Ω| ≤ 3w_c − d_c. Sie könnte auf A₁₁ und A₁₂ über F₂ übergehen. Bei A₁₁ (|Ω| = 12, dim V = 21, dim W = 11) gibt dieselbe Zählung wieder Rang φ ≤ 11 und mindestens zwei binäre Relationen auf 12 Stellen. Offen ist dort aber (9). Die rationale Unabhängigkeit der Relationsmatrix ist bei A₁₁ nicht automatisch (AF §1.3). Außerdem kann h_ω = 0 sein, weil j = 2. Das wäre die nächste lohnende Frage.
3. **vermutet.** Das schwächste Glied der Kette ist die Dreieckskopplung (8) aus C16 in Charakteristik 2. Von ihr hängt L = 18 ab, auf beiden Wegen. Eine gezielte Gegenlesung von (8) lohnt sich, ebenso ein F₂-eigener Ersatz, etwa ein Lemma-F-artiges Argument für den gemischten Eintrag a₁a₂. Opus §4 hält das auf direktem Weg für nicht machbar.
