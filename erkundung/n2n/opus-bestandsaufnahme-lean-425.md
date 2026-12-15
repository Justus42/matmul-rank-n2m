Außerhalb der Stufen, ungeprüft, kein Status.

# Bestandsaufnahme: R_K(⟨4,2,5⟩) ≥ 32 in Lean

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-bestandsaufnahme-lean-425.md`. Die Vorlage ist `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, im Folgenden „die Fassung“. Paragraphen wie §7.2 beziehen sich auf sie, wenn nichts anderes dabeisteht.

## Ergebnis

**Gesamtgröße: 7 bis 10 Sitzungen, etwa 6 000 bis 9 000 Lean-Zeilen.** Dabei rechne ich mit 900 bis 1 400 Zeilen je Sitzung. So viel haben die Etappen 1 und 2 des Pakets n4 geschafft (870 und 1 365 Zeilen). Zum Vergleich: Die Kette für ⟨4,2,4⟩ unter `lean/YangBounds/` hat 8 825 Zeilen. Etwa ein Drittel der Kette für ⟨4,2,5⟩ liegt schon vor, nämlich §§2–5 fast ganz, in `paket-rechteck` und `paket-n4`.

**Größtes Risiko: die bilineare Dimensionsschranke in Satz Z** (§6.1, drittes Hilfslemma). Sie ist echte Dimensionstheorie über dem algebraischen Abschluss. Eine Abkürzung über eine Variable, wie bei B2 mit Resultanten, kenne ich nicht: Gebraucht werden die Formate 3 × 4 → 5 und 4 × 4 → 6, also mindestens drei Parameter. In der gepinnten Mathlib gibt es den Höhensatz von Krull, den Nullstellensatz und die Noether-Normalisierung. Einen projektiven oder multiprojektiven Dimensionssatz gibt es nicht. §2.3 skizziert einen Weg über den Höhensatz, ohne projektive Geometrie, für 1 bis 2 Sitzungen. Er ist noch von niemandem ausprobiert.

**Weitere Befunde (Skizzen, ungeprüft, vor der Umsetzung gegenlesen lassen):**

1. **Satz B und damit B2 lassen sich umgehen** (§2.4). Das Profil 5-4b mit dim D = 1 fällt bei m = 5 schon mit Werkzeugen aus dem Paket n4: Sternschranke (S_t), Kopplung (C) und quadratischer Mindestbildrang (Qmin). Dasselbe Argument schließt auch 5-7 aus. Satz C bleibt nur für 5-6b mit dim D = 1 nötig. Algebraische Geometrie bleibt dann nur in Satz A (Zweig D = 0) und in Z.
2. **Z0 entfällt in der Anwendung.** Ist ϑ ∈ 𝓑, dann liegt der konstruierte Multiplikatorraum in 𝔐(X), und dieser hat Dimension 0 (A) bzw. 1 (B).
3. **Das Linearitätslemma geht polynomial** mit denselben Lemmata wie B2: ggT, Resultante auf einer generischen Geraden und Blockform auf der Geraden (§2.2).
4. **R3: ja** (§3). Die Generizität ist das Nichtverschwinden von 1 + 31 Polynomen auf den Geradenkoordinaten. Die abgeschlossenen Teile („dim 𝔐(P₂) ≥ 2“, „Produktspann höchstens eine Gerade“) gelten nicht nur generisch, sondern auf der ganzen offenen Menge. Grund: Die Profilzählung gilt an jedem zulässigen Basispunkt. Ein Abstieg vom generischen Punkt ist nicht nötig.
5. **Einen Fehler in der Prosa habe ich nicht gefunden.** Ein paar Stellen, die für Lean wichtig sind, stehen in §5.

**Lesestand.** `main` auf `ab17370` (Merge von #1212), dort liegt der Auftrag. **Gelesen:**
- `CLAUDE.md`;
- die Fassung vollständig;
- `erkundung/opus-gegenlesung-425-b2-minoren.md` und `erkundung/begleitchat-lesenotiz-425-b2.md`;
- die Aufträge `erkundung/n2n/auftrag-opus-lean-425-b2.md` und `auftrag-opus-lean-n4-etappe3.md`;
- `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§2–6;
- `ergebnisse/rang-444.md` §3;
- `lean/README.md`;
- die Kopfkommentare und Satzsignaturen in `lean/YangBounds/` (YangN4Haupt, Statements, SatzC444Kern, SatzC444Generisch, Bruecke444, SatzE444, LemmaP444);
- alle Lean-Dateien und Baulisten unter `erkundung/n2n/lean/` (Kopfkommentare, Signaturen, ausgewählte Beweise) und `paket-n4/bericht-etappe-1.md` §1.4 sowie `bericht-etappe-2.md` (Anfang).

In `versuche/` liegt nichts zu ⟨4,2,5⟩ in Lean und nichts zur bilinearen Schranke. Den Mathlib-Stand habe ich am gepinnten Commit `fc4f59e` nachgesehen (Dateiliste und Satznamen, siehe §2.3). `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Es gab keine Rechnung, kein Lean und keine Fremdmodell-Anfrage.

**Bezeichnungen.** n = 4, m = 5, r = 31, X = F⁴, Y = F⁵. s = dim D (wie im Paket n4; die Fassung benutzt s in B3 für rk F_{x∞}). t und q wie in `N4Quotient.lean`: t ist der Rang der gestapelten Abbildung (f̄₂, f̄₃) : U → (Q/I)², q = dim(im f̄₂ + im f̄₃), M = ker f̄₂ ∩ ker f̄₃. Lean-Namen ohne Pfad liegen in `erkundung/n2n/lean/paket-*/` (Namensraum `N4`, `Rect`) oder in `lean/YangBounds/`.

## 1. Die Schritte der Fassung (Punkt 1)

Größen in Lean-Zeilen, grob. „vorhanden“ heißt: Ein Satz mit dieser Aussage, oder einer stärkeren, baut ohne `sorry`. Den Status prüft diese Bestandsaufnahme nicht.

### 1.1 §2 Normalform, (SN), Transporter

| Teil | braucht | vorhanden | neu | Größe |
|---|---|---|---|---:|
| Nullterme, Länge 31 | Terme mit α_t = 0 streichen; Längen ≤ 30 sind durch Yang ausgeschlossen | `YangN3Teil2.removeZeroAlpha`; `YangBounds.rank_four_two_five_ge` (31 ≤ R) | – | 0 |
| generische Scheibe | Normalform mit m = 5 Spalten, eine Ableitung | `Rect.genAlgR` über `GField K 3` (= K(S,T)), `Dg` = ∂/∂T₀₁ (`RectGeneric.lean`, `SquareGeneric.lean`); ersetzt K(z) mit p = (1,z) wie im Paket n4 | Spezialisierung auf d = 3, m = 5 | 30 |
| (SN) | Injektivität von x ↦ (α_t(xp) β_t(B))_t für jedes B ≠ 0 | `Rect.genSN1R`, `Rect.genSN2R` (SN2 ist genau (SN) für alle B) | – | 0 |
| W surjektiv, dim ker W = 11, dim J = 5, dim Q = 6 | | `YangN4Haupt.G2`, `G3`, `finrank_J`, `finrank_Kbar` | – | 0 |
| (T) Transporter 𝔐(V) ≅ ⋂_{x∈V} ker F_x | nur für Satz A (und B) | – | neu | 120–200 |
| L1, generischer Basispunkt | nur für A (und B) | am generischen Punkt teilweise; besser über §3 dieser Notiz | Umnormierung an einem beliebigen zulässigen Basispunkt (Basiswechsel in X über `GField`, e₀ ↦ x₀′; SN1, SN2, Länge und `QuadPolar` bleiben) | 200–350 |

Die Umnormierung braucht auch C2 (Neuwahl von x₀ außerhalb X′). Sie ist das Gegenstück zu `N4Basis` mit **beweglichem** x₀ (Etappe 2 hält x₀ fest).

### 1.2 §3 Profilliste

| Teil | vorhanden | neu | Größe |
|---|---|---|---:|
| Yangs (1), h ≤ l + 3 | `N4.n4_h_le_l_add_three_gen` (Voraussetzung r ≤ 6m + 1 = 31) | – | 0 |
| ρ ≥ 3 (Lemma 14) | `YangN4Haupt.lemma14` mit `N4.isGreatest_starRank_iff` | – | 0 |
| maximalrangiges x₁, Ergänzung | `N4.exists_completion`; Invarianz: `range_sumMap_starFamily`, `finrank_skewExt_starFamily`, `iInf_ker_starFamily` | – | 0 |
| (S), (S_t), l = ρ + q, q ≤ 2t | `N4.n4_star` | – | 0 |
| (Zahl): 3ρ + 2δ ≤ l + 6, l ≤ m + 1, s + ρ ≤ m ≤ s + ρ + 2δ | `N4.n4_count_gen` (ρ = rk F_{w₁}, Maximalität nicht benutzt) | – | 0 |
| Aufzählung der neun Profile, dim D | – | ganzzahlige Rechnung (`omega`). In Lean folgt dim D aus (Zahl) und nicht aus der Formel D = ker(N → Q²) | 100–200 |

### 1.3 §4 Rückkehr, (R), (QS)

| Teil | vorhanden | neu |
|---|---|---|
| E_y, (S_y), linear in y | `Rect.exists_family`, `N4.retMap`, `N4.bmap_retMap` | – |
| polare Rückkehridentität (R) | `Rect.polar_return` (mit beliebigen Vektoren, injektivem E : F⁴ → F^m) | – |
| (QS), auch in Charakteristik 2 | `N4.quadric_injective`, `N4.quadPolar_genAlgR`, `N4.quad_vanish` | – |

Nichts Neues. (QS) über k = F̄ (§6, Körperkonvention) braucht nur Satz B. Fällt B weg (§2.4), entfällt das.

### 1.4 §5 Dreierkette, (DK)

`N4.n4_kernel_bound` sagt: s ≥ 2 ⇒ s + 5 ≤ m. Bei m = 5 ist das sofort ein Widerspruch. Der Weg ist ein anderer als in der Fassung: (P7) über die Zweikernbarriere (I1) statt über die Kette. Der Kettenweg liegt ebenfalls vor (`Rect.exists_chain`, `chain_linearIndependent`, `chain_quadric`, `Rect.satzR_kern`). Neu ist nur ein Aufruf, etwa 20 Zeilen. Damit sind 5-1, 5-2, 5-3, 5-4a, 5-5 und 5-6a erledigt.

### 1.5 §6 Satz Z

| Teil | braucht | vorhanden | neu | Größe |
|---|---|---|---|---:|
| Linearitätslemma | rationale Abbildung, linear auf generischen Geraden ⇒ linear | – | polynomial über ggT und Resultante, §2.2; teilt die Lemmata 1–4 und 9–11 mit dem Auftrag B2 | 600–900 |
| Spurlemma | lineare Algebra | – | neu | 80–120 |
| bilineare Dimensionsschranke | über F̄, Formate (3,4,5) und (4,4,6) | – | neu, §2.3 | 800–1 500 |
| Z0 | – | – | entfällt (§2.1) | 0 |
| Z1–Z6 | lineare Algebra, (SN), Trägerargumente, zweimal die Schranke | – | neu; über F statt F̄ mit Abstieg der Nullteiler (§2.1) oder mit (SN) über F̄ nach dem Vorbild `Bruecke444.genInjL` | 500–800 |

### 1.6 §7.1 Satz A (ρ = 3, δ = 1, D = 0; Profile 5-4b und 5-6b)

| Teil | neu | Größe |
|---|---|---:|
| A1: Paarung (X/P₂) × 𝔐(P₂) → k nicht ausgeartet, projektiver Isomorphismus auf jeder zulässigen Geraden | Blockform wie bei Opus B2, §1.3, jetzt mit zwei aktiven Spalten | 250–400 |
| A2–A3: Abbildung ξ ↦ 𝔐(ker ξ) über Minoren der kartenfreien Koszulmatrix N(ξ) (156 × 31); Fortsetzung auf die Inzidenz; Injektivität von M | Koszulmatrix und Minorenlemmata gemeinsam mit B2 (Lemmata 1–3); Inzidenz über die Polynomidentität in den Vektoren v_ij(ξ), ohne Irreduzibilität | 400–600 |
| A4 | Spurlemma, dann Z | 100 |
| Generizität (R3) | §3 | in 1.1 enthalten |

### 1.7 §7.2 Satz B (ρ = 3, δ = 1, dim D = 1; Profil 5-4b, auch 5-6b)

Wörtlich nach der Fassung: B1 etwa 300 Zeilen, B2 1 200 bis 1 800 (Auftrag `auftrag-opus-lean-425-b2.md`), B3 bis B7 1 500 bis 2 200 (Eigenvektor- und Potenzbasisargument in B4, Rang-1-Familie in B5, zweites Linearitätslemma in B6, dann Z). Zusammen 3 bis 4 Sitzungen.

**Vorschlag:** Satz B durch das Argument Q1 aus §2.4 ersetzen, 250 bis 400 Zeilen einschließlich (Qmin). B bleibt die Rückfallebene, falls Q1 bei der Gegenlesung nicht trägt.

### 1.8 §7.3 Satz C (dim D = 1, l = 6; Profile 5-7 und 5-6b)

| Teil | braucht | neu | Größe |
|---|---|---|---:|
| C1 | 𝔔 ≅ Sym²X (aus (QS)) | über die obere Dreiecksdarstellung wie `SatzC444Kern.UT` | 150 |
| C2 | P = ker W bei l = 6; X′ hat Dimension 3; x₀ ∉ X′ | P/J = im L; **Neuwahl von x₀**: im Lean ist x₀ = e₀ fest, also Umnormierung (1.1) oder Abstieg | 200–350 |
| C3 | Q ≅ Sym² X̄, F_i(Ex) = x̄_i x̄, F_i(y′) = q̄_i | Sym² X̄ als Koeffizientenraum der Größe 6 | 250–400 |
| C4–C5 | Koszul-Rang 8 in Grad 3, Minoren M_ij, Syzygie | Kern der 9 → 18-Abbildung ist eindimensional; elementar über Teilbarkeit linearer Formen in `MvPolynomial (Fin 3) F` (faktoriell in Mathlib) | 250–400 |
| C6 | h = 8 ⇒ q̄_i = x̄_i v̄ ⇒ zweiter Kernvektor | Teilbarkeit, dann (DK) | 100–150 |

Mit Q1 braucht man C nur noch für 5-6b mit dim D = 1. Q1 schließt 5-7 schon aus.

### 1.9 §8 Abschluss

Fallbilanz, Satz `31 + 1 ≤ tensorRank K 4 2 5`, Aussagen- und Lösungsdatei, Comparator-Konfiguration. Vorlagen sind `RectEnd.lean`, `RectSolution.lean` und `RectStatements.lean` (zusammen 323 Zeilen). Etwa 300 bis 400 Zeilen.

## 2. Satz Z und Satz A: wo die algebraische Geometrie steckt (Punkt 2)

### 2.1 Bestandsaufnahme

| Stelle | Werkzeug der Fassung | in Lean |
|---|---|---|
| L1 (§2), A1, B1 | generische Konstanz auf Grassmann-Karten, irreduzible Inzidenz, dominante Projektionen | polynomial, §3 |
| Linearitätslemma (A2/A3, B6) | Kodimension des Basisorts ≥ 2, Rückzug von 𝒪(1) ist 𝒪(e) | polynomial, §2.2 |
| A2, B7: Bedingung auf der ganzen Inzidenz | Irreduzibilität der Inzidenz {ξ(x) = 0} | polynomial: Für ξ ≠ 0 spannen die v_ij(ξ) = ξ_j e_i − ξ_i e_j den Raum ker ξ auf. Die Bedingung ist dann eine Polynomidentität in ξ, die auf einer dichten Menge gilt, also überall (F unendlich) |
| B2 | Grad, glatte Punkte, Transversalität | polynomial (Opus B2-Gegenlesung); mit Q1 nicht mehr nötig |
| **Z0, Z3, Z6** | **bilineare Dimensionsschranke** (Segre-Kegel, Schnittdimension) | **echt dimensionstheoretisch**, §2.3 |
| Körperkonvention §6 (k = F̄) | (SN) und Transporterdimensionen über F̄ | nur für die bilineare Schranke nötig, siehe unten |

**Z0 entfällt.** In A4 und B7 ist der Raum 𝔐̂ vierdimensional und erfüllt μ ⊙ a(x) ∈ 𝓑 + kϑ. Ist ϑ ∈ 𝓑, dann ist 𝔐̂ ⊆ 𝔐(X). Das ist in A der Nullraum und in B der Raum kμ_D. Beides widerspricht dim 𝔐̂ = 4 sofort. Die bilineare Schranke wird also nur in Z3 (Format 4 × 4 → 𝓑 ⊕ kϑ, Dimension 6) und in Z6 (Format 3 × 4 → Y, Dimension 5) gebraucht.

**Körperkonvention.** Die Nullstellenmenge von (μ, x) ↦ μ ⊙ a(x) ist eine endliche Vereinigung von Produkten linearer Räume: (𝔐̂ ∩ k^T) × ⋂_{t∈T} ker a_t über die Trägermengen T. Diese Räume sind über F definiert. Ein Nullteiler über F̄ liefert also einen über F, und einer außerhalb F̄μ* liefert einen außerhalb Fμ* (Dimension bleibt bei Skalarerweiterung erhalten). Damit lassen sich A und Z1–Z6 über F führen, und nur die bilineare Schranke selbst läuft über F̄. Ein Abstieg wie in `Bruecke444` ist für A und Z nicht nötig. Den einfacheren der beiden Wege wählt man in Lean. Die andere Möglichkeit ist (SN) über F̄ nach dem Vorbild `genInjL`, etwa 150 Zeilen.

### 2.2 Linearitätslemma polynomial (Skizze)

Über unendlichem F: N(ξ) ist die kartenfreie Koszulmatrix (156 × 31, Einträge linear in ξ), mit ker N(ξ) = 𝔐(ker ξ). In Satz A hat sie generisch Rang 30. Wähle 30 Zeilen mit einem Minor ≠ 0. Der Cramer-Vektor κ(ξ) der signierten 30er-Minoren spannt den Kern, wo der Rang 30 ist. Setze f = κ / ggT(κ) mit teilerfremden Komponenten.

Für eine zulässige Gerade L = ℙ(P₂^⊥) bringt A1 die Geradenmatrix N_L(s,t) wie in Opus B2 §1.3 in Blockform: 29 Pivots und die zwei Spalten zu 𝔐(P₂) = ⟨m₁, m₂⟩, nämlich λ₁(s,t)θ und λ₂(s,t)θ mit unabhängigen Linearformen λ₁, λ₂ (nicht ausgeartete Paarung, rechter Kern 𝔐(X) = 0). Der Kern ist ℓ(s,t) = λ₂m₁ − λ₁m₂. Seine Komponenten sind Linearformen mit ggT 1.

Also ist f|_L = c · ℓ mit einem Polynom c. Nach dem Resultantenlemma (Opus B2, Lemmata 9–11) ist ggT(f|_L) = 1 für eine generische Gerade, also ist c konstant. Damit hat f Grad 1, ist also linear. Das ist M. Algebraische Abgeschlossenheit wird nicht gebraucht.

Gegenüber B2 gibt es eine Spalte mehr, und Lemma 2.2 der B2-Gegenlesung wird auf den Kern statt auf die Minorenideale angewandt. Die Infrastruktur ist dieselbe: Koszulmatrix, Minoren unter Zeilenkombinationen, ggT in `MvPolynomial`, Resultante (`Polynomial.resultant`, `resultant_ne_zero` liegen in Mathlib).

### 2.3 Die bilineare Schranke: warum keine Abkürzung wie bei B2, und ein Weg über den Höhensatz

**Warum keine Abkürzung über eine Variable.** B2 und die Büschelargumente in `SatzE444` und `LemmaP444` kommen mit binären Formen und Eigenwerten aus: Ein Parameter läuft auf einer Geraden, und eine Nullstelle einer binären Form existiert über F̄. Hier ist das linke Argument drei- bzw. vierdimensional.

Schränkt man auf ein Büschel ein, wird aus 3 × 4 → 5 das Format 2 × 4 → 5. Ein solches Büschel ist generisch überall injektiv, die Einschränkung verliert also gerade die Nullstelle. Die Aussage ist, dass der determinantielle Ort {u : rk B(u) ≤ 3} in ℙ² nicht leer ist. Das ist eine Kodimensionsaussage (Eagon–Northcott). Ein Resultantenbeweis für die beiden kleinen Formate wäre denkbar (zwei ebene Kurven schneiden sich). Er müsste aber die Punkte ausschließen, an denen der gewählte 3 × 3-Minor verschwindet, und dafür habe ich keine saubere Fassung.

**Weg über den Höhensatz (Skizze).** Sei k algebraisch abgeschlossen und β : k^p × k^q → k^N bilinear mit N ≤ p + q − 2. Zu zeigen: β(u,w) = 0 für ein u ≠ 0 und ein w ≠ 0.

1. Sei S = k[u_i w_j] ⊆ k[u,w] der Ring des Segre-Kegels (`Algebra.adjoin`, endlich erzeugt, also noethersch), und 𝔪 sein irrelevantes Ideal, erzeugt von den z_ij = u_i w_j. Die Komponenten β_l von β sind Linearkombinationen der z_ij, liegen also in 𝔪.
2. **height 𝔪 ≥ p + q − 1 durch eine explizite Kette.** Man zieht die von Variablen erzeugten Primideale (u₂), (u₂,u₃), …, (u₂…u_p), (u₂…u_p, w₂), …, (u₂…u_p, w₂…w_q), (u₁…u_p, w₂…w_q) nach S zurück. Jede Inklusion ist echt (Zeugen u_{k+1}w₁, u₁w_{l+1}, u₁w₁). Das letzte Glied ist 𝔪: ein Element von S darin hat Konstante 0. Die Kette hat die Länge p + q − 1, und man braucht weder Dimensionstheorie noch Transzendenzgrad.
3. **Höhensatz** (`Ideal.height_le_card_of_mem_minimalPrimes_span_finset`, `Ideal.height_le_spanFinrank` in `Mathlib/RingTheory/Ideal/KrullsHeightTheorem.lean`): Ein minimales Primideal P über (β₁,…,β_N) mit P ⊆ 𝔪 (`Ideal.exists_minimalPrimes_le`) hat Höhe ≤ N < p + q − 1 ≤ height 𝔪. Also ist P ≠ 𝔪.
4. **Jacobson und Nullstellensatz:** S ist ein Jacobson-Ring, also ist P der Schnitt der maximalen Ideale über P. Es gibt daher ein maximales M ⊇ P mit M ≠ 𝔪. Da k algebraisch abgeschlossen und S endlich erzeugt ist, gilt S/M = k. Der Punkt φ : S → k hat Werte c_ij = φ(z_ij), nicht alle null. Sie erfüllen c_ij c_kl = c_il c_kj, also ist c = u ⊗ w mit u, w ≠ 0. Es folgt β(u,w) = φ(β) = 0.

Mathlib hat am gepinnten Commit `KrullsHeightTheorem.lean`, `KrullDimension/Polynomial.lean` (`MvPolynomial.ringKrullDim_of_isNoetherianRing`), `Nullstellensatz.lean` und `NoetherNormalization.lean`. Nachgesehen habe ich Dateiliste und Satznamen, nicht die genauen Voraussetzungen. Für Schritt 4 braucht man Zariskis Lemma für endlich erzeugte Algebren, für Schritt 2 den Umgang mit `Ideal.height` über Ketten in `PrimeSpectrum`. Das ist der unsicherste Teil des ganzen Plans: 800 bis 1 500 Zeilen, 1 bis 2 Sitzungen. Scheitert er an der Mathlib-API, gibt es zwei Ausweichwege:
- (b) ein Prosa-Auftrag für einen Ersatz von Z, der die Diagonalstruktur und (SN) ausnutzt;
- (c) die beiden Formate einzeln über Resultanten.

Für beide kenne ich heute keinen Ansatz, der sicher trägt.

### 2.4 Satz B entfällt: Argument Q1 (Skizze)

Es läuft über F, ohne Abschluss. Voraussetzungen: s = dim D = 1, t = 1 und q = 2. Dann gilt:

- M = ker f̄₂ ∩ ker f̄₃ hat Dimension dim U − t = 3.
- Jedes f̄_i hat Rang ≤ t = 1. Wegen q = 2 haben beide Rang 1 und unabhängige Bilder. Beide Kerne enthalten M und haben Dimension 3, sind also gleich M.
- Mit der Kopplung (C) liegen G₁(D), G₂(D) und G₃(D) in M (`N4.range_Gmap_le_mSpace`, `N4.n4_range_Gmap_le_mSpace_of_disjoint`). Also gilt U_* ⊆ M.
- Daher ist Σ_i f_i(U_*) ⊆ I, denn f₂(M), f₃(M) ⊆ I nach Definition von M, und f₁(U) = I. Es folgt dim Σ_i f_i(U_*) ≤ ρ.
- (Qmin) (n4-Fassung §3.6) gibt dim Σ_i f_i(U_*) = 10 − dim(𝔔_y ∩ J) ≥ 10 − m = 5. Dafür werden (QS) und die Kopplung benutzt; die vier Produkte mit a(x₀) liegen in J.
- Also ρ ≥ 5. Aber ρ ≤ dim U = 4. Widerspruch.

**Anwendung bei m = 5:**
- Profil 5-4b = (3,5,8,1) mit s = 1: q = l − ρ = 2. Aus (S_t), 2ρ + δ + t ≤ h, folgt 7 + t ≤ 8, also t ≤ 1. Aus q ≤ 2t folgt t ≥ 1.
- Profil 5-7 = (4,6,9,0), s = 1: q = 2, 8 + t ≤ 9, also wieder t = 1.

Beide fallen. Für 5-6b = (3,6,9,1) mit s = 1 ist t = 2, und das Argument greift nicht. Dort bleibt Satz C.

Das ist das Argument der n4-Fassung §6.1 für das Profil (3,5,8,1) bei m = 6. Dort kommt t aus (Tline), hier aus (S_t). Bei m = 5 ist (Qmin) um eins stärker, und das genügt auch bei ρ = 4.

In Lean liegt alles bis auf (Qmin) vor: `N4.n4_star`, `N4.n4_quotient_ranks`, die beiden `Gmap`-Sätze und `N4.finrank_Ustar`. (Qmin) steht im Etappenplan von n4 als Teil von Etappe 5. Man baut es einmal, für beide Pakete. **Vor dem Bau gegenlesen lassen:** Es ist ein neues Zusammenfügen vorhandener Glieder, kein übernommener Schritt.

### 2.5 Satz A selbst

Abgesehen von Z wird Satz A mit §2.2 und §3 polynomial. Ob A sich wie B umgehen lässt, weiß ich nicht. Im Zweig s = 0 gibt es weder U_* noch (Qmin). Die Büschelwerkzeuge des Pakets n4 ((MP), (Tline): bei s = 0 ist N ≅ T², also gilt (Tline)) liefern keinen Widerspruch, den ich sehe. Ein Prosa-Auftrag „Ausschluss von (3,5,8,1) und (3,6,9,1) bei s = 0 ohne Satz Z“ wäre die Alternative zu §2.3.

## 3. R3: Generizität aus B1 als Nichtverschwinden von Polynomen (Punkt 3)

Gelesen habe ich dafür die Opus B2-Gegenlesung §3.2 (c) und §5 R3 sowie die Fassung §§2–3 und §7.1–7.2 (B1).

**Antwort: ja.** Die Generizität lässt sich als Nichtverschwinden endlich vieler Polynome auf den Geradenkoordinaten schreiben, für B1 im Profil 5-4b und ebenso für A1. Die Fassung braucht dazu den generischen Wert auf der Grassmannschen. Das umgeht man so:

**Schritt 1, an jedem zulässigen Basispunkt.** Sei x₀′ ∈ X mit a(x₀′) koordinatenweise invertierbar. Nach Umnormierung (1.1) gelten alle Sätze aus §3 der Fassung auch dort: (1), (S), (Zahl) (`n4_count` gilt für jede SN1-Zerlegung mit r ≤ 31). Basispunktfrei sind D ≅ 𝔐(X) und l = dim P − 5. Für jedes x mit rk F_x = 4 an x₀′ würde (Zahl) Folgendes geben:
- im Zweig D = 0: δ = 0, l = 6 und s ≥ 1, Widerspruch;
- im Profil 5-4b (l = 5): 12 ≤ l + 6 = 11, Widerspruch.

Also ist max_x rk F_x = 3 an jedem zulässigen x₀′. Mit (T) heißt das: **dim 𝔐(P₂) ≥ 2 für jede Ebene P₂, die einen zulässigen Punkt enthält.**

Für eine solche Ebene mit dim 𝔐(P₂) = 2 wähle x ∈ P₂ mit rk F_x = 3 als Ergänzung. Dann gibt (Zahl) δ ≤ 1 und δ ≥ 1, denn δ = 0 erzwingt s ≥ 2. Der Produktspann modulo 𝓑 ist also **genau eine Gerade** und die Paarung nicht null. Das ist die Struktur von B1 bzw. A1, und zwar auf der ganzen offenen Menge. Die Maximalität von ρ wird nirgends gebraucht.

**Schritt 2, die Polynome.** Eine Gerade sei gegeben durch (α, β) ∈ F⁸, P₂ = ker α ∩ ker β.
- P₂ wird kartenfrei von polynomialen Vektoren aufgespannt: den Kontraktionen von α ∧ β mit e_k^*, über die Volumenform.
- **dim 𝔐(P₂) ≤ 2:** Ein 29er-Minor der gestapelten Matrix [Φ(w₁); …; Φ(w₄)] ist ungleich null. Das ist ein Polynom.
- **P₂ enthält einen zulässigen Punkt**, sobald P₂ ⊄ ker a_t für alle 31 t: Je eine Plücker-Koordinate von α ∧ β ∧ A_t ist ungleich null. Das sind 31 Polynome. Daraus folgt der zulässige Punkt, weil F unendlich ist.
- **Zeuge**, dass keines dieser Polynome das Nullpolynom ist: die Gerade zu P₂ = ⟨e₀, e₁⟩ in normierten Koordinaten (α = e₂^*, β = e₃^*), mit e₁ maximalrangig. Man wählt den Minor und die Plücker-Koordinaten so, dass sie dort nicht verschwinden.
- Mit der Bedingung aus R2 (Resultante) und dem Produkt aller Polynome (Opus B2 §3.2 (c)) gibt es über dem unendlichen F eine gemeinsame Nichtnullstelle.

**Einschränkungen.**
1. Für B1 im Profil 5-6b (l = 6) unterscheidet l die Profile (3,6,9,1) und (4,6,9,0) nicht. An anderen Basispunkten könnte dann ρ = 4 auftreten. Das betrifft den Plan nicht, weil 5-6b mit dim D = 1 über Satz C läuft.
2. Die Umnormierung muss (SN2) und `QuadPolar` mitnehmen. (SN2) ist invariant unter Basiswechsel in X. `QuadPolar` ist eine Aussage über a und μ und überträgt sich mit a′ = a ∘ S′. Beides ist in Lean noch zu zeigen (in 1.1 enthalten).
3. Schritt 1 benutzt die Profilzählung, also Yangs (1). Das Argument ist damit spezifisch für r = 31, nicht allgemein.

## 4. Etappenplan (Punkt 4)

| Etappe | Inhalt | hängt ab von | Größe | Sitzungen |
|---|---|---|---:|---:|
| E1 Gerüst | Spezialisierung m = 5; Profilaufzählung; (DK) über `n4_kernel_bound`; (Qmin); Q1 für 5-4b und 5-7 mit s = 1; Endschluss mit den Hypothesen „Satz A“ und „Satz C für (3,6,9,1)“ als benannte Aussagen | Pakete rechteck, n4 (Etappen 1–2), Gegenlesung von Q1 | 700–1 000 | 1 |
| E2 Satz C | C1–C6 mit Umnormierung für x₀ ∉ X′ | E1 (Schnittstelle), Umnormierung aus E3 oder eigene | 900–1 500 | 1–1,5 |
| E3 Umnormierung und Transporter | Basiswechsel mit beweglichem x₀; (T); A1-Struktur auf der offenen Menge (§3, Schritt 1); Polynome der Generizität (§3, Schritt 2) | E1 | 700–1 000 | 1 |
| E4 Satz A ohne Z | polynomiales Linearitätslemma (§2.2), A1–A4 mit Z als Hypothese | E3; Lemmata 1–4 und 9–11 des B2-Pakets | 900–1 500 | 1–1,5 |
| E5 Satz Z, algebraischer Teil | Spurlemma, Z1–Z6 über F mit Abstieg der Nullteiler, bilineare Schranke als Hypothese | – | 600–900 | 1 |
| E6 bilineare Schranke | §2.3 über F̄ | – | 800–1 500 | 1–2 |
| E7 Abschluss | Hypothesen einsetzen; Aussagen- und Lösungsdatei, Comparator, Abgleich | alle | 300–400 | 0,5 |

**Reihenfolge und Parallelität.** E1 zuerst, denn sie legt die Schnittstellen fest (die Aussagen von A, C und Z als Lean-Prädikate). Danach laufen E2, E5 und E6 unabhängig voneinander. E3 → E4 ist eine Kette. E6 würde ich früh beginnen, weil dort das Risiko liegt. Scheitert E6, steht der Rest trotzdem, mit einer benannten Hypothese.

**Laufende Aufträge.**
- Das **B2-Paket** (`auftrag-opus-lean-425-b2.md`) wird mit Q1 für die Kette nicht mehr gebraucht. Seine Lemmata 1–4 (Koszulmatrix, Minoren, Kern über k[s,t]) und 9–11 (zwei teilerfremde Kombinationen, Resultantenlemma, gemeinsame Generizität) sind aber genau der Unterbau von E4. Es ist also nicht umsonst. Trägt Q1 nicht, ist es der erste Baustein des B-Wegs.
- **n4 Etappe 3** ((MP), (Def), (BS), δ ≤ 2) braucht ⟨4,2,5⟩ nicht: Bei m = 5 folgt δ ≤ 1 schon aus (Zahl).
- **(Qmin)** gehört zu n4 Etappe 5 und zu E1 hier. Es sollte einmal gebaut werden.

**Wiederverwendbar aus `paket-n4` (n = 4, ab m = 6), alles für beliebiges m formuliert:**
- `N4Quadric`: (QS) als `quadric_injective`, `quadPolar_genAlgR`, `quad_vanish`;
- `N4Barrier`: `n4_kernel_bound` (ersetzt §5), `two_kernel_barrier`, `n4_pair_bound`;
- `N4Basis`: `starMap`, Ergänzungen, Invarianz von l, h, D, `isGreatest_starRank_iff`, `exists_completion`, `n4_h_le_l_add_three_gen`;
- `N4Quotient`: U = Y/D, `qF`, `mSpace`, `tRank`, `qRank`, `n4_star`, `n4_count_gen`, `n4_quotient_ranks`;
- `N4Coupling`: `retMap`, `Gmap`, `coupling`, `Ustar`, `finrank_Ustar`, `range_Gmap_le_mSpace`, `n4_range_Gmap_le_mSpace_of_disjoint`.

Aus `paket-rechteck`: `genAlgR`, `genSN1R`, `genSN2R`, `exists_family`, `polar_return`, `exists_chain`, `satzR_kern`, dazu `RectEnd` als Vorlage. Aus `lean/YangBounds/`: `ineq1`, `lemma14`, `removeZeroAlpha`, `rank_four_two_five_ge` und `Bruecke444` als Vorlage, falls doch über F̄ gearbeitet wird.

**Vergleich zur Fassung wörtlich** (mit B und B2, ohne Q1): 10 bis 13 Sitzungen.

## 5. Befunde an der Prosa

Einen Fehler habe ich nicht gefunden. Nachgerechnet habe ich:
- die Aufzählung der Profile in §3;
- Z1–Z6 (Fallunterscheidungen in Z4 und Z5 sowie die Dimensionen in Z3 und Z6);
- A1–A4;
- C2–C6 (Rang der Abbildung nach P/𝔔, direkte Summen in C3, die Formel h = 8 + dim⟨M_ij⟩ über den Kokern Sym³ X̄, die Syzygie, die Teilbarkeit in C6).

B2 bis B7 habe ich nur so weit gelesen, wie es für Q1 und R3 nötig war.

Für Lean wichtige Stellen, keine Fehler:
1. **C2 verlangt eine Neuwahl des Basispunkts** (x₀ ∉ X′). Die Lean-Pakete halten x₀ = e₀ fest. Das kostet die Umnormierung aus 1.1, oder einen Abstieg, um zu zeigen, dass der generische Punkt e₀ ∉ X′ erfüllt.
2. **„Wähle x₁ als generische Richtung“ (§3)** braucht die Profilliste nicht. Sie gilt für jede maximalrangige Richtung, und so ist `n4_count` formuliert. Gebraucht wird die Generizität nur für die Ebenenstruktur in A1 und B1, und dafür genügt §3 dieser Notiz.
3. **§6, Körperkonvention:** (QS) über k ist nur für B nötig. A und Z kommen mit F und einem Abstieg der Nullteiler aus (§2.1).
4. **Bezeichnung:** In B3 bezeichnet s den Rang rk F_{x∞}. In den n4-Paketen ist s = dim D. In Lean sollte man das trennen.
