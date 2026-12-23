Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: binärer Kopplungspreis und Steigung 44/9 über F₂

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-kopplungspreis.md`, Auftragsnummer `opus-gegenlesung-kopplungspreis`.
- **Lesestand:** `main` bei `6d788f060b5a7544cadd7284b1850bde16212fc8`, dem ersten Commit mit dem Auftrag. Gearbeitet habe ich an `ceb425a` (Merge von #1975). `git diff 6d788f0 ceb425a` ist leer für `lean/`, den Gegenstand, seinen Ordner, den Auftrag und alle unten gelesenen Eingänge.
- **Gegenstand:** `chatgpt-f2-kopplungspreis-44-9.md` (Dot) mit `chatgpt-f2-kopplungspreis-44-9/` (`pruefer.py`, `run.sh`, `ausgabe.txt`).
- **Programme und Ausgaben:** `opus-gegenlesung-kopplungspreis/` (`nachrechnung.py`, `ausgabe.txt`, `run.sh`). `run.sh` startet meine Nachrechnung und danach Dots Prüfer; beide vergleichen mit der abgelegten Ausgabe. Laufzeit zusammen unter 5 s.
- **Verbrauch:** ein Rechenblock (weit unter 30 min), keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Build.
- **Kennzeichnung:**
  - *hergeleitet*: von mir hergeleitet oder Schritt für Schritt nachvollzogen;
  - *nachgerechnet*: von `nachrechnung.py` gerechnet oder von mir neu ausgeführt;
  - *übernommen*: aus der genannten Datei oder dem Lean-Quelltext gelesen, von mir nicht neu bewiesen;
  - *vermutet*.
  - „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status.
- **Gelesen:**
  - `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 1, 2, 4, 5, 6 und 7 bis 11), Kopf von `STATUS.md`, die Liste unter `versuche/` (einschlägig ist nichts; `V-M17-kopplungszaehlung.md` betrifft eine andere Kopplung).
  - Gegenstand und Prüfer, vollständig.
  - Lean: `SlopeDimensions.lean` (ganz), `SlopePairSpace.lean` (Z. 1–200, 300–400, 600–732), `SlopeFrame.lean` (`Moves`, `exists_moving_frame`), `K327Defs.lean` (`Scaled`, `Yset`, `Om`, `KOn`, `Kpp`), `SlopeErrorSpace.lean` (`g`, `d`, `syzygy_dimension`), `SlopeBrentFixed.lean` (`brentU`, `brentQ`, `brent_pair_mem`, `directional_factor`), `SlopeBrentMoving.lean` (`moving_brent_range`, Signatur), `SlopeQuadratic.lean` (`nu`), `K327Decomp.lean` (`decomp_finrank_Kprime`), `S8KppAnwendung.lean` (`finrank_Jspace`), `FamFrame.lean` (`frame_gen`, Signatur).
  - Prosa: `a10-a12/opus-binaerer-schritt-m10-12.md` (§§1–2, 4, Anhang B), `a10-a12/fable-beweisarchitektur.md` §§5–8, `moonshots/claude/fable-ersparnis-und-steigung.md` §§3 und 8, `char2-allgemein/chatgpt-restprofile-9-11.md` §0 und §3, `char2-allgemein/opus-lean-lemma-f.md` §§1–4.
  - Nicht gelesen: `chatgpt-m18-f2-fortsetzung.md` und `chatgpt-14-7-ziel-b.md`. Den Null-Defekt-Satz übernehme ich so, wie Dot ihn zitiert, und zusätzlich nach `opus-lean-lemma-f.md` §3 (`six_n_le_S`).

# Teil 1: Urteil

## 0. Urteil je Prüfpunkt

| Prüfpunkt | Urteil | Kern |
|---|---|---|
| **1.** §1, Identität (1) und s = 0 | **trägt** (mit Anmerkung) | s = 0 gilt für jedes binäre Verfahren jeder Breite im bewegten Rahmen (Lemma F). Für n = 3k + g + d + e und dim S = 2m − k − g braucht man s = 0 aber gar nicht; s steht nur in der Zeile für h*. |
| **2.** §2, ρ_H ≤ u_S | **trägt** | Die drei Schritte sind nachvollzogen, auch der Wechsel in die binäre Außenbasis. Die Unterscheidung u gegen u_S ist richtig; für 44/9 ist sie aber nicht nötig. |
| **3.** §2, Lean-Eingänge | **trägt** | `uS_add_nu_le` braucht nur `Moves alg M` und `Scaled M`, die Richtung l ist frei. `qOm_le` braucht nur `Scaled M`. Dass derselbe Rahmen Lemma F erfüllt, steht nicht im Hauptbaum, aber in der Prosa (Opus §2.2) und im Erkundungspaket `paket-lemma-f`. |
| **4.** §2, (K) und 9R ≥ 44m | **trägt** | Die Rechnung ist eine Identität linearer Formen (nachgerechnet). Fable fehlte eine obere Schranke für ρ_H. Dot liefert sie: ρ_H ≤ u_S ≤ d + q ≤ g + 2d. Es fehlt kein Glied. |
| **5.** §§3–6 | **trägt** | (NS) und (K+) sind nachvollzogen, die Eingänge stehen in 1.5. Die Tafel, (B) und der Rand m = 9k + 2 sind unabhängig nachgerechnet. Das „+1“ in 9R ≥ 44m + 1 braucht §2 und den Null-Defekt-Satz, aber nicht §§3–4. |
| **Gesamturteil** | **trägt** | Unter den Eingängen in 1.5 gilt 9·R_{F₂}(⟨3,2,m⟩) ≥ 44m für jedes m. §§3–6 verschärfen das zu (B). |

## 1. Einzelbefunde

### 1.1 Prüfpunkt 1: Identität (1) und s = 0

**Nachgerechnet** (`nachrechnung.py`, Teil A, symbolisch mit linearen Formen). Aus DIM1, DIM2 (Lean `slope_dimension_identities`), x = 5r − 24m, r = 5m − k und v = n − s (Lean-Definition von `v`) folgt ohne jede Annahme an s:

- n = 3k + g + d + e,
- h* = m − 8k − 2g − 3d − 3e + s,
- dim S = 2m − k − g. Das folgt aus dim K′ = r − 3m (Lean `decomp_finrank_Kprime`) und g = dim K′ − dim S (Lean-Definition von `g`).

Mit s = 0 sind das genau Dots Zeilen (1). **Anmerkung:** Für (K) wird nur die erste Zeile benutzt, und die gilt für jedes skalierte Verfahren. Der Eingang s = 0 ist für §2 also entbehrlich. Er wird erst in §3 gebraucht (Kern von Δ ist W).

**Übernommen** (`opus-binaerer-schritt-m10-12.md` §1.2 F2 mit §2.2; Lean `binary_V0_eq_bot` in `paket-lemma-f`, Erkundung, ungeprüft). s = 0 gilt für jede Zerlegung mit binären α-Koeffizienten, für jede Breite m und jede Länge r, im bewegten Rahmen von Lean. Minimalität wird nicht gebraucht. Das Streichen von Nulltermen (`removeZeroAlpha`) verkürzt nur, und 9r′ ≥ 44m mit r′ ≤ r gibt 9r ≥ 44m.

**Hergeleitet.** Die Lean-Größen in (1) sind die Größen aus §2: `n` ist dim `f0N` = dim H, und `g`, `d` sind dieselben Ausdrücke, die in `uS_add_nu_le` und `qOm_le` stehen (Namensraum `YangBounds.Slope`). Die Kette in (K) mischt also keine verschiedenen Begriffe.

### 1.2 Prüfpunkt 2: ρ_H ≤ u_S

**Hergeleitet.** Rahmen: der bewegte Rahmen M eines binären Verfahrens. In den ursprünglichen Koordinaten ist α^M_t(X) = ν_t Σ_{a,b} c_t(a,b)(S X G)_{ab}. Dabei ist c_t binär, S ∈ GL₃ konstant und G = [[1, z], [0, 1]]·T. Das ist die Form `BinaryFrame` aus `paket-lemma-f` zusammen mit `Moves`. Mit A_i := (shearedA)_i gilt A(t) = ν_t Sᵀ(c_t g), wobei g die erste Zeile von G ist. Die normierten Werte sind a = A/A₀ (Lean `Moves.a_eq`). Setze a^bin := (Sᵀ)⁻¹a = ν_t c_t g / A₀(t). Das ist eine konstante invertible Änderung von a, wie Dot sagt.

1. **Q(R) ∈ S.** a^bin_i ist eine konstante Kombination der a_j, liegt also in P₁. Für h ∈ H ist a^bin_i h ∈ J. Also liegt (a^bin_i)²h_i = a^bin_i·(a^bin_i h_i) in P₁·J = S. Das stimmt.
2. **Verschwinden auf Y.** An einer Y-Stelle hat das binäre c_t Rang 1, also c_t = p wᵀ mit p ∈ F₂³ und w ∈ F₂². Damit ist a^bin = μ_t p. Also gilt Σ(a^bin_i)²h_i = μ_t² Σ p_i h_i = μ_t Σ a^bin_i h_i = 0 (nachgerechnet, G4).
   - Jede Stelle liegt in Y oder in Ω, denn `Scaled M` gibt α^M_t(e₀₀) = 1, und eine 3×2-Matrix ≠ 0 hat Rang 1 oder 2. Also liegt Q(R) in F^Ω.
   - S ⊆ K′ ist Lean `syzygy_dimension` (erste Komponente).
   - Zusammen ist Q(R) ∈ S ∩ K′ ∩ F^Ω, das ist Lean `USp M`.
3. **Injektivität.** Zwei Wege tragen:
   - Lemma F mit der Außenbasis x_i = e_i. Der Beweis in `opus-binaerer-schritt-m10-12.md` §1.1 benutzt nur, dass x₀, x₁, x₂ eine Basis ist. Multipliziert wird dort mit λ₀², nicht mit (λ^bin_0)².
   - Dots Weg: Σ_i (a^bin_i)² h_i = Σ_j a_j² (Σ_i C_ij² h_i), und det(C^{[2]}) = det(C)² ≠ 0 (nachgerechnet, G2 und G3). Danach greift Lemma F in der normierten Form.
   - Beide Wege brauchen κ ≠ 0. Im bewegten Rahmen gilt das von selbst (übernommen: Opus §2.2 und Lean `kappa_ne_zero` in `paket-lemma-f`).

Also gilt dim Q(ℛ) = ρ_H ≤ u_S. Dabei ist ρ_H = 3n − k_H, denn das Bild von (h_i) ↦ Σ a^bin_i h_i ist H + a₁H + a₂H = HP₁; die Änderung C ist konstant und invertierbar.

**u gegen u_S (hergeleitet).** Fables Lemma D (`fable-beweisarchitektur.md` §8) nennt die Größe u, definiert sie aber als dim(S ∩ F^Ω). Das ist u_S. Dots Umbenennung ist richtig; bei E₁₁ und C₁₂ ist g = 0, dort ist u = u_S. Für 44/9 ist die Unterscheidung nicht nötig. Mit ρ_H ≤ u und `uU_add_nu_le` (u + ν ≤ g + d + q) folgt m ≥ 9k + g + d + 3e + ν + (g + d − q) ≥ 9k (nachgerechnet, Teil B, Variante mit u). Die Fassung mit u_S gibt nur den stärkeren Defektterm.

### 1.3 Prüfpunkt 3: Lean-Eingänge und Rahmung

**Übernommen (Lean-Hauptbaum, `SlopePairSpace.lean`).**
- `uS_add_nu_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) : uS M + nu M l ≤ d M + qOm M`, Z. 631. Keine Bedingung `l 0 = 1`, kein `GoodDirection`. Es ist `nu M l : ℕ`, also ν ≥ 0.
- `qOm_le (hs : Scaled M) : qOm M ≤ g M + d M`, Z. 642, für M über RatFunc k.
- Dots Lesart „u_S + ν ≤ d + q, q ≤ g + d, ν ≥ 0“ stimmt mit dem Wortlaut überein.
- `qOm` ist dim P(F^Ω) mit P = Quotient nach `Kpp` = K′ + a₁K′ + a₂K′, also Dots q. `USp` ist S ⊓ K′ ⊓ F^Ω, also Dots U_S.

**Gibt es immer eine solche Rahmung?**
- **Übernommen:** Ja, für jedes Verfahren über jedem Körper und jedes m, r. `slope_1647_340_algorithm_length` baut sie so: `baseChange`, dann `removeZeroAlpha`, `Fam.frame_gen`, `exists_moving_frame`. Das Ergebnis ist ein M mit `Scaled M` und `Moves scaled M`.
- **Was §2 zusätzlich braucht (hergeleitet):** Derselbe Rahmen muss auch Lemma F und die Binarität auf Y erfüllen. Dazu muss man wissen, dass `scaled` aus dem binären Verfahren durch Basiswechsel und Skalierung entsteht.
- **Lücke im Hauptbaum:** `Fam.frame_gen` ist ein reiner Existenzsatz und verliert diese Gestalt.
- **Wo sie geschlossen ist:**
  - in der Prosa: `opus-binaerer-schritt-m10-12.md` §2.2, die Rückübersetzung mit (S₀, T₀), dann Scherung;
  - in Lean: `frame_gen_binary` und `binary_moving_frame` in `erkundung/char2-allgemein/lean/paket-lemma-f/`. Laut `opus-lean-lemma-f.md` liefern sie `Scaled alg ∧ BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ V0 M = ⊥`. Das Paket ist Erkundung und ungeprüft.
- **Urteil:** Die Voraussetzungen passen auf jedes binäre Verfahren jeder Breite.

### 1.4 Prüfpunkt 4: (K), 9R ≥ 44m und Fables ρ_H = 0

**Nachgerechnet** (Teil B). Es gilt 3n − d − q + ν = 9k + 2g + d + 3e + ν + (g + d − q) als Identität. Die Kette lautet:
- m ≥ k_H = 3n − ρ_H; dabei folgt k_H ≤ m aus HP₁ ⊆ J und Lean `finrank_Jspace`;
- ρ_H ≤ u_S ≤ d + q − ν;
- q ≤ g + d und die Nichtnegativität von g, d, e (Lean `koszul_defects_nonneg`).

Daraus folgt m ≥ 9k, also 9r ≥ 44m. Für k ≤ 0 ist das trivial.

**Warum Fable ρ_H = 0 brauchte (hergeleitet).**
- Fables (3′) ist m ≥ 9k + 3(g + d + e) − ρ_H. Für m ≥ 9k braucht man ρ_H ≤ 3(g + d + e), und eine obere Schranke für ρ_H hatte Fable dort nicht.
- Sein eigenes Lemma D gibt ρ_H ≤ u_S. Die Lean-Kappen u_S + ν ≤ d + q und q ≤ g + d (aus dem Weg zu 1647/340) hat er damit nicht verbunden.
- Zusammen folgt ρ_H ≤ g + 2d ≤ 3(g + d + e), mit Spielraum. Das ist das fehlende Glied, und Dot setzt es ein.
- Fables Gegenbeispiel zum bloßen Zählen (§8: ρ_H = k bei m = 8k und g = d = e = 0) fällt damit, denn dort wäre ρ_H ≤ 0.

**Zur Belegart in Dots Tabelle (hergeleitet).** Zeile 2 nennt „9R ≥ 44m + 1“ als hergeleitet. Aus §2 allein folgt nur 9R ≥ 44m. Das „+1“ braucht im Fall d = 0, g = e = 0 den Null-Defekt-Satz (siehe 1.5). Dot sagt das in §5 selbst; die Tabellenzeile sollte den Eingang nennen.

### 1.5 Prüfpunkt 5: §§3–6

**(NS), §3 (hergeleitet; nachgerechnet G1, G5, G6, F).** Ich habe jeden Schritt nachvollzogen:
- **P verschwindet an den binären Punkten:** X_i² = X_i und Charakteristik 2.
- **P verschwindet am Rahmen:** R_l(a) = 0 und die angenommene Relation.
- **Kubikkern:** Die zehn kubischen Monome haben an F₂³ ∖ 0 den Auswertungsrang 7. Der Kern wird von X_i²X_j + X_iX_j² aufgespannt (nachgerechnet).
- **Kreuzprodukt:** a × a^{[2]} = v₀v₁(v₀ + v₁)λ⁻³(A₀ × A₁) (nachgerechnet G1). Der Faktor λ⁻¹ gegenüber a × b ist ein gemeinsamer Stellenfaktor der ganzen Summe; das ist unschädlich.
- **Injektivität auf H³:** Es ist (a × b)·h = b·(a × h) = Θ(Δh). Dabei liegt a × h in J³₀ (nachgerechnet G7), Θ ist auf J³₀ injektiv (übernommen), und ker Δ ≅ W = 0 (s = 0).
- **Koeffizientenvergleich:** Er gibt M_ij = M_ji (G5). Weiter gilt aᵀMa = Σ a_i²M_ii (G6), Lemma F gibt M_ii = 0, und Ma = a × z (G6).
- **z = f·a mit f ∈ W:** Es gibt eine konstante Kombination mit c·a = 1. Also folgt f = 0.

Die Bemerkung zu ℛ ⊗ P₁ → H ⊗ P₂ habe ich nicht geprüft.

**(K+), §4 (hergeleitet aus übernommenen Eingängen).**
- **Ω-Identität und dim M_{Y,0}:** Beide habe ich nachvollzogen.
  - dΩ ≥ 0, weil U ⊕ Z ⊆ C ∩ F^Ω.
  - dΩ ≤ d, weil (C ∩ F^Ω) ∩ (K′ ⊕ Z) = U ⊕ Z.
  - dim M_{Y,0} = 2 dim K′_Y − |Y|, denn f ↦ [b₀f] bildet K′_Y auf F^Y/K′_Y ab, und das ist surjektiv wegen F^Y = K′_Y + b₀K′_Y. Dafür braucht man b₀ ≠ 0 auf Y nicht.
  - Mit dim K′_Y = dim K′ − u und r − 6m + ρ_J = g folgt g + dΩ + q − u.
- **Fehlertripel:**
  - Es ist E_k(h) = ±brentU(e_k × ah) und E′_k(h) = ±brentQ(e_k × ah), mit e_k × ah ∈ J³₀.
  - Lean `brent_pair_mem` gibt (brentU j, brentQ j) ∈ `Dsp`, also beide in K′ und brentQ_Y = b₀·brentU_Y. Dots Herleitung über Γ ist damit gedeckt.
  - a·E = 0 und a·E′ = b·E (nachgerechnet G7). (NS) erzwingt nacheinander E = 0 und E′ = 0, daraus folgt p(h) = bh auf Ω.
  - Mit π auf der Relation folgt Θ(R) = 0, und das widerspricht der Injektivität. Das stimmt.

**(B), Tafel und Schranken (nachgerechnet, Teile C und D).**
- **(B) gegen die Fallunterscheidung:** Für m = 1…400 habe ich die Fallunterscheidung von §5 ganzzahlig ausgezählt. Sie ergibt genau k ≤ max(⌊2m/19⌋, ⌊(m − 2)/9⌋).
- **Die Folgerungen:** Für m = 1…4000 folgt 9R ≥ 44m + 1, für 20 ≤ m ≤ 4000 auch 9R ≥ 44m + 2. Unter 20 gibt (B) nur +1 bei m = 1, 10, 19.
- **Die Tafel:** Alle zehn Zeilen stimmen mit meiner unabhängig geschriebenen Rechnung überein.
- **Die Abstände:** 5/603 und 2/99 stimmen.

**Woher das „+1“ und das „+2“ kommen (hergeleitet).**
- **Das „+1“:** Es braucht nur (K) und den Null-Defekt-Satz.
  - Bei g = 0 und d > 0 gibt (K) schon m ≥ 9k + 2d + 3e + ν − q ≥ 9k + 1.
  - Bei d = 0 gibt der Null-Defekt-Satz 2m ≥ 19k.
- **Das „+2“ ab m = 20:** Es braucht (K+), um den Fall g = e = 0, d = q = 1 von 9k + 1 auf 9k + 2 zu heben.

**Rand m = 9k + 2 (nachgerechnet, Teil E).** Ich habe für 5 ≤ k ≤ 60 das ganze Budget ausgezählt: (1), h* ≥ 0, q ≤ g + d, 0 ≤ dΩ ≤ d, u_S + ν ≤ d + q, u_S ≤ u ≤ u_S + g, u ≤ g + dΩ + q, ρ_H ≥ 3n − m, ρ_H ≤ u_S, (K+) und die d = 0-Schranke. Es bleibt genau g = e = 0, d = 1, ρ_H = 1, k_H = m, h* = k − 1, dΩ = q = 1 und u ∈ {1, 2}. Ohne (K+) bliebe bei k = 5 auch (g, d, e) = (0, 2, 0); (K+) wird also gebraucht. Den Vergleich mit den Lagen aus 14.7 habe ich nicht geprüft.

**Dots Prüfer (nachgerechnet).** `run.sh` läuft und gibt zeichengleich `ausgabe.txt`. Der GF(4)-Test bestätigt nur die Symmetrieidentität an drei Punkten. Die Profilaufzählung ist eine notwendige Bedingung. Beides ersetzt die Herleitung nicht, wie Dot selbst sagt.

**Eingänge, auf denen das Urteil steht.**
- *Für §2 (die Steigung 44/9):*
  - Lean-Hauptbaum: `slope_dimension_identities`, `koszul_defects_nonneg`, `uS_add_nu_le`, `qOm_le`, `syzygy_dimension`, `finrank_Jspace`, `decomp_finrank_Kprime`, `exists_moving_frame`.
  - Lemma F mit der Rahmenrückübersetzung: Prosa `opus-binaerer-schritt-m10-12.md` §§1.1, 2.2; Lean `paket-lemma-f`, Erkundung, ungeprüft.
- *Zusätzlich für §§3–6:*
  - Θ ist auf J³₀ injektiv, Z ⊆ F^Ω, Z ∩ K′ = 0, V = K′ ⊕ Θ(J³) (übernommen, `chatgpt-restprofile-9-11.md` §0 (1));
  - der Null-Defekt-Satz 6n ≤ dim S bei d = 0 (übernommen, `chatgpt-m18-f2-fortsetzung.md` §§1–2 nach Dot; Lean `six_n_le_S` in `paket-lemma-f`, ungeprüft);
  - `brent_pair_mem` (Hauptbaum).
- *Nicht geprüft:* Dots Asymptotikangaben (79/16 als Obergrenze, 54/11 über größeren Körpern) und die Aussage über F₄ in §6.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**.

1. **§2 lässt sich in Lean auf vorhandenen Sätzen aufbauen.**
   - *Vorhanden:*
     - im Hauptbaum: DIM1/DIM2, die Nichtnegativität der Defekte, `uS_add_nu_le`, `qOm_le`, S ≤ K′, dim J = m;
     - in `paket-lemma-f`: `binary_moving_frame` (Rahmen mit `BinaryFrame`, `Moves`, `Scaled`) und den Lemma-F-Kern `diag_injective`.
   - *Es fehlen vier Bausteine:*
     - (a) ℛ als Kern von H³ → V, (h_i) ↦ Σ a_i h_i, mit dim ℛ ≥ 3n − m aus HP₁ ≤ J;
     - (b) die Frobenius-Abbildung ℛ → `USp M`, R ↦ Σ_j a_j²·(B h)_j, mit einer konstanten Matrix B aus dem S von `BinaryFrame`;
     - (c) das Verschwinden auf Y: Bei binären Spalten heißt Rang 1, dass eine Spalte null ist oder beide gleich sind; dazu „jede Stelle in Y ∪ Ω“ aus `Scaled`;
     - (d) die Injektivität über `diag_injective`.
   - Danach schließt `omega` mit `slope_dimension_identities` die Ungleichung 9r ≥ 44m.
   - Ich schätze das auf die Größe von `BinaryFrameBridge.lean`. Da `paket-lemma-f` ungeprüft ist, müsste es mit portiert werden.
2. **Die Aussage gilt wohl nicht nur über F₂.** §2 benutzt nur Charakteristik 2 und binäre α-Koeffizienten, s = 0 dagegen nicht (1.1). Dann gilt 9r ≥ 44m für jedes Verfahren über einem Körper der Charakteristik 2, dessen α_t bis auf Skalare und einen gemeinsamen Basiswechsel über F₂ definiert sind. Das ist dieselbe Klasse wie in Lemma F, Opus §4, „Teilweise Übertragung“. Ich habe das nicht ausgeschrieben.
3. **Die Steigung hängt an einem einzigen Randtyp.** Asymptotisch ist 44/9 durch die Profile g = 0, d = 1, ρ_H = 1 gebunden. Bei d = 0 gibt der Null-Defekt-Satz schon m ≥ 9,5k. Für eine Steigung über 44/9 genügt deshalb ein Preis, der in diesen d = 1-Profilen mit k wächst, etwa über h* = k − 1 oder über die Normalenkanäle aus §4. Eine neue Schranke für alle Profile braucht man dafür nicht. Das ist Dots §6, und meine Auszählung in Teil E stützt die Eingrenzung.
