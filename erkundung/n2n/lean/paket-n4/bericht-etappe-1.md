Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „n4“, Etappe 1: Bestandsaufnahme, Quadrikenschluss, Zweikernbarriere und Mehrkernschranke

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-n4.md`. Die mathematische Vorlage ist `erkundung/n2n/chatgpt-n4-beweisfassung.md`, im Folgenden „die Prosa“, für m ≥ 10 zusätzlich `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`, im Folgenden „der Moonshot“.

**Lesestand.** `main` auf Commit `c82731a`. Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- die Prosa vollständig und den Moonshot vollständig;
- aus `erkundung/n2n/fable-gesamtlesung-n4.md` und `erkundung/n2n/gegenlesung-n4-alle-m.md` nur die Stellen zu (R), (QS), (I1) und (P_s), per Stichwortsuche;
- `erkundung/n2n/lean/paket-quadrat-module.txt`, `paket-rechteck-module.txt` und die Berichte beider Pakete;
- die Lean-Dateien `RectFamily`, `RectKern` und `RectGeneric` ganz, die übrigen Paketdateien nur ihre Importe;
- unter `lean/YangBounds/` die Kopfkommentare und Signaturen von `YangN4Haupt`, `Lemma13Prime`, `SatzC444Kern` und `YangN3Teil2`;
- `.github/workflows/erkundung-n2n.yml` und `.github/scripts/erkundung_pakete.py`.

`versuche/` habe ich durchgesehen. Dort liegt nichts zu ⟨4,2,m⟩ in Lean. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md` und `LOG.md`, wie in den Berichten der beiden anderen Pakete. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Zwei neue Lean-Dateien, ohne `sorry`. Jeder Satz hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `N4Quadric.lean` | 367 | (QS) in polarer Form: `polar_zero`, `QuadPolar`, `quadPolar_genAlgR`, `span_active_eq_top`, `quad_vanish`, `quadric_injective` |
| `N4Barrier.lean` | 503 | Rückkehrabbildungen, 𝒜 ⊙ b(D), (I1), (P7), (P_s), (K5), jeweils allgemein für n = d + 1 und als Fall n = 4 am generischen Punkt |

Dazu kommen die Bauliste `erkundung/n2n/lean/paket-n4-module.txt` und ein dritter Matrixeintrag im Workflow.

Die Rückkehridentität (R) ist schon formalisiert: `Rect.polar_return` aus `paket-rechteck/RectKern.lean` gilt für beliebige x, x′ und beliebiges n. Ich verwende sie unverändert und formalisiere sie nicht neu.

Einen Fehler in der Prosa habe ich nicht gefunden. Die Abbruchregel greift nicht.

## 1. Bestandsaufnahme

### 1.1 Wiederverwendbar

Die Spalte „Stelle“ nennt die Paragraphen der Prosa.

| Stelle | Inhalt | Lean | Bemerkung |
|---|---|---|---|
| §2.1 | Normalform, (Br), dim ker W, dim Q | `genAlgR`, `genSN1R`, `genSN2R`, `G2`, `G3`, `finrank_J`, `finrank_Kbar` | `genAlgR` hat beliebiges d und m; n = 4 ist d = 3 |
| §2.1 | (SN) | `Rect.psi_nonsing_R` | für alle n, m |
| §2.2 | Yangs (1) | `ineq1` | allgemein: d·m + h ≤ l + d·dim Q |
| §2.2 | ρ ≥ 3 (Lemma 14), l ≥ 3 | `lemma14`, `lemma8'` | mit d = 3, m ≥ 3 |
| §2.2 | l ≤ m + 1 | `range_Lq_le_Kbar`, `finrank_Kbar` | mit r = 6m + 1 |
| §2.2 | ρ ≤ l | nicht als eigener Satz vorhanden | kurz: Das Bild einer Kombination liegt im Bild von L. `lemma15a` gibt die andere Richtung, l ≤ 3ρ |
| §2.2 | (S): 2h ≥ 3ρ + l + 2δ | `Lemma13Prime.lemma13Prime` mit e = 1 | δ ist dort `sDim` zu einem maximierenden γ, nicht zu einem generischen x₁ (siehe 1.3) |
| §3.1 | Familie E_y, (S_y) | `Rect.exists_family`, `Rect.family_injective` | D ist der gemeinsame Kern der `Fq` |
| §3.1 | (8), (R) | `Rect.identD_rect`, `Rect.polar_return` | für beliebige x, x′, ohne Basisvektoren |
| §3.4 | Koordinatenwahl für die Verkürzung | `exists_coords`, `coordZero`, `Rect.ySub`, `Rect.finrank_ySub_ge` | wie in (9) des Rechteckpakets |
| Satz | kürzere Zerlegungen und Nullterme | `yang_theorem_two_algorithm`, `removeZeroAlpha` | Yangs Satz 2 ist in `lean/` schon da (B-007) |

### 1.2 In dieser Etappe neu

| Stelle | Inhalt | Lean |
|---|---|---|
| §3.2 | (QS) als polare Identität | `polar_zero`, `QuadPolar`, `quadPolar_genAlgR` |
| §3.2 | aktive Formen spannen X*, (QS) in jeder Charakteristik | `span_active_eq_top`, `quad_vanish`, `quadric_injective` |
| §3.4 | (I1) | `two_kernel_barrier`, `n4_two_kernel_barrier` |
| §3.4 | (P7) | `finrank_sup_ranges_ge`, `prodSpan_pair_eq`, `finrank_prodSpan_ge_of_pair`, `n4_pair_bound` |
| §3.4 | (P_s) | `multi_kernel_bound`, `n4_multi_kernel_bound` |
| §3.4 | (K5) | `kernel_bound`, `n4_kernel_bound` |

### 1.3 Was fehlt

1. **Quotient nach D.** Es fehlen U = Y/D, die f_i, N_U, I, q, M und t. Ebenso fehlt der Nachweis, dass l und h beim Übergang zu U erhalten bleiben (§2.2).
2. **Sternrichtung und Basiswechsel.** `lemma13Prime` arbeitet mit einem maximierenden γ und dem Raum `sDim` dazu. Die Prosa wählt dagegen eine Basis x₀, x₁, x₂, x₃ von X mit maximalrangigem x₁.

   Für die Fallunterscheidung braucht man Ränge in einer gewählten Basis. Dazu gehört, dass rk H unter Basiswechseln von X, die x₀ festhalten, invariant ist (Moonshot §3, zweiter Schritt). Ein Basiswechsel am generischen Punkt ist in Lean bisher nur über S erreichbar, also nicht frei wählbar. Das ist der größte technische Brocken der nächsten Etappen.
3. **(S_t)**, also h ≥ 2ρ + δ + t, und **(Zahl)**. `lemma13Prime` gibt nur (S).
4. **Kopplung.** Es fehlen G_i, U_*, (C), (Gdim) und daraus (P5): dim U_* ≥ 5 bei s ≥ 2.
5. **Matrixbüschel (§4.1).** Es fehlen (MP), (MPmix), (Def), (BS) und daraus δ ≤ 2. (MP) braucht ein Polynomargument in λ über dem unendlichen Körper F: Der Schurkomplement-Block muss bei rk(f₁ + λg) ≤ ρ verschwinden.
6. **δ = 2 ausschließen (§5.4).**
7. **Zweig m ≥ 10** (Moonshot §§2–4):
   - Kopplungsabschätzung (SSk);
   - δ = 0 über drei maximalrangige Richtungen;
   - δ = 1 über (Line), (Sat), den Basiswechsel x₃ ↦ x₂ + λx₃ und (Inv).
8. **Zweig m = 6 bis 9** (Prosa §§3.5–3.6, 4.2–4.4, 5–6): (HK), (Qshort), (Qmin), (SI), (SS/SS6), die Fallbäume und die Zahlenbilanz.
   - (Qshort) und (Qmin) brauchen „(QS) hat Bilddimension 10“. Das ist `quadric_injective` aus dieser Etappe, zusammen mit dim Sym²(F⁴) = 10.
9. **Endschluss.** Es fehlen:
   - `removeZeroAlpha`;
   - eine Länge r ≤ 6m + 1 statt Gleichheit, entweder über `yang_theorem_two_algorithm` oder direkt;
   - die Aussagen-Datei, die Lösungsdatei und der Abgleich wie in den beiden anderen Paketen.

### 1.4 Etappenplan

Die Größen sind grobe Schätzungen in Lean-Zeilen, gemessen an dieser Etappe (870 Zeilen für §3.2 und §3.4).

| Etappe | Inhalt | Prosa | Größe |
|---|---|---|---:|
| 2 | Basiswahl in X mit festem x₀ (am generischen Punkt oder abstrakt nach der Normalisierung), Invarianz von l und h, U = Y/D, f_i, (S_t), (Zahl), G_i, U_*, (C), (Gdim), (P5) | §2.2, §3.3, Moonshot §2 | 900–1 300 |
| 3 | Blockform, (MP) über das Schurkomplement, (MPmix), (Def), (BS), δ ≤ 2, (D1) δ ≤ 1 | §4.1, §5.4 | 600–900 |
| 4 | Zweig m ≥ 10: (SSk), δ = 0 über die Richtungsvariation, δ = 1 über (Line), (Sat), den Basiswechsel und (Inv) | Moonshot §§2–4 | 700–1 000 |
| 5 | Zweig m = 6 bis 9: (HK), (Qshort), (Qmin), (SI), (SS/SS6), (Tline), (Inv), die Fallbäume §§5.1–5.3 und die Bilanz §6 | §§3.5–3.6, 4.2–4.4, 5–6 | 1 200–1 800 |
| 6 | Endschluss für alle m ≥ 6, Aussagen-Datei, Lösungsdatei, Abgleich; später Bündelung mit den Paketen für n ≥ 5 | §6 Schluss, Moonshot §5 | 300–400 |

Die Reihenfolge 2 → 3 ist zwingend. Die Etappen 4 und 5 hängen beide von 2 und 3 ab, aber nicht voneinander. Etappe 4 ist die kleinere und deckt alle m ≥ 10 ab. Ich würde sie vor Etappe 5 bauen.

## 2. Die Sätze dieser Etappe

Bezeichnungen wie im Rechteckpaket:
- X = K^n mit n = d + 1, Y = K^m;
- a_t(x) = `aform alg t x` und b_t(y) = β_t(emb y);
- das x₀ der Prosa ist e₀, also u_t = a_t(x₀) = `avecsR alg t 0`;
- D ist `commonKer alg`, der gemeinsame Kern der `Fq alg i`;
- `IsFamily alg y E` heißt a_{t,0} b_t(E x) = a_t(x) b_t(y) für alle x und t, das ist (S_y);
- `prodSpan alg D` ist 𝒜 ⊙ b(D), der Spann aller a(x) ⊘ u ⊙ b(y) mit y ∈ D.

### 2.1 Quadrikenschluss (Prosa §3.2)

`polar_zero` ist der analytische Schritt. Gegeben sind:
- ein Körper F mit Ableitung D und eine Zerlegung mit D-konstanten Formen;
- p·v = 0 und (Dp)·v ≠ 0;
- ein injektives E mit β_t(v (Ex)ᵀ) = μ_t α_t(x pᵀ);
- Vektoren ξ_j, ξ′_j mit μ_t ∑_j a_t(ξ_j) a_t(ξ′_j) = 0 für alle t.

Dann gilt für jede Linearform f:

```lean
∑ j, (f (ξ j) • ξ' j + f (ξ' j) • ξ j) = 0
```

`QuadPolar alg` ist diese Folgerung für eine normalisierte Zerlegung. `quadPolar_genAlgR alg` zeigt sie am generischen Punkt jeder Zerlegung über jedem Körper. Daraus folgt:

```lean
theorem quad_vanish (hQ : QuadPolar alg) (E : (Fin (d + 1) → K) →ₗ[K] (Fin m → K))
    (μ : Fin r → K) (hE : Function.Injective E)
    (hS : ∀ t x, alg.beta t (emb (E x)) = μ t * aform alg t x)
    {ι : Type} [Fintype ι] (ξ ξ' : ι → Fin (d + 1) → K)
    (hq : ∀ t, μ t * ∑ j, aform alg t (ξ j) * aform alg t (ξ' j) = 0)
    (f : Module.Dual K (Fin (d + 1) → K)) : ∑ j, f (ξ j) * f (ξ' j) = 0
```

Dazu kommt die Koordinatenfassung von (QS), die Injektivität von Sym² X → F^r:

```lean
theorem quadric_injective (hQ : QuadPolar alg) (E : ...) (μ : Fin r → K)
    (hE : Function.Injective E) (hS : ∀ t x, alg.beta t (emb (E x)) = μ t * aform alg t x)
    (c : Fin (d + 1) → Fin (d + 1) → K) (hc : ∀ i j, j < i → c i j = 0)
    (hq : ∀ t, μ t * ∑ i, ∑ j, c i j * avecsR alg t i * avecsR alg t j = 0) : c = 0
```

### 2.2 Zweikernbarriere (I1)

```lean
theorem two_kernel_barrier (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {y' y'' : Fin m → K} (hy : LinearIndependent K ![y', y''])
    {E' E'' : (Fin (d + 1) → K) →ₗ[K] (Fin m → K)} (hE' : IsFamily alg y' E')
    (hE'' : IsFamily alg y'' E'') :
    finrank K (LinearMap.range E' ⊓ LinearMap.range E'' : Submodule K (Fin m → K)) ≤ 1
```

Für n = 4 am generischen Punkt:

```lean
theorem n4_two_kernel_barrier (alg : BilinearAlgorithm K 4 2 m r) (hα : ∀ t, alg.alpha t ≠ 0)
    {y' y'' : Fin m → GField K 3} (hy : LinearIndependent (GField K 3) ![y', y''])
    {E' E'' : (Fin 4 → GField K 3) →ₗ[GField K 3] (Fin m → GField K 3)}
    (hE' : IsFamily (genAlgR alg) y' E') (hE'' : IsFamily (genAlgR alg) y'' E'') :
    finrank (GField K 3) (LinearMap.range E' ⊓ LinearMap.range E'' : Submodule _ _) ≤ 1
```

Dass jedes y ∈ D ein E_y hat, sagt `n4_exists_family`.

**Beweisgang** (wie Prosa §3.4, erster Absatz):
1. Angenommen, der Schnitt hat Dimension ≥ 2. Dann gibt es unabhängige w₁, w₂ mit w_i = E′x_i = E″z_i.
2. Aus (S_y) folgt a_t(x_i) b_t(y′) = a_t(z_i) b_t(y″). Daraus folgt μ′_t (a_t(x₁)a_t(z₂) − a_t(x₂)a_t(z₁)) = 0 mit μ′ = b(y′) ⊘ u.
3. `QuadPolar` und `quad_vanish` für die Quadrik x₁z₂ − x₂z₁ geben über `proportional_of_polar` die Darstellung z₁ = c x₁, z₂ = c x₂.
4. Dann gilt a(x₁) ⊙ b(y′ − c y″) = 0. Nach (SN) ist x₁ = 0, ein Widerspruch zur Unabhängigkeit.

### 2.3 (P7), (P_s), (K5)

```lean
theorem n4_pair_bound (hα : ∀ t, alg.alpha t ≠ 0) {D : Submodule (GField K 3) (Fin m → GField K 3)}
    (hD : D ≤ commonKer (genAlgR alg)) {y' y'' : Fin m → GField K 3} (hy' : y' ∈ D)
    (hy'' : y'' ∈ D) (hy : LinearIndependent (GField K 3) ![y', y'']) :
    7 ≤ finrank (GField K 3) (prodSpan (genAlgR alg) D)

theorem n4_multi_kernel_bound (hα : ∀ t, alg.alpha t ≠ 0)
    {D : Submodule (GField K 3) (Fin m → GField K 3)} (hD : D ≤ commonKer (genAlgR alg))
    (hs : 2 ≤ finrank (GField K 3) D) :
    finrank (GField K 3) D + 5 ≤ finrank (GField K 3) (prodSpan (genAlgR alg) D)

theorem n4_kernel_bound (hα : ∀ t, alg.alpha t ≠ 0)
    (hs : 2 ≤ finrank (GField K 3) (commonKer (genAlgR alg))) :
    finrank (GField K 3) (commonKer (genAlgR alg)) + 5 ≤ m
```

Die allgemeinen Fassungen gelten für n = d + 1. `finrank_prodSpan_ge_of_pair` gibt 2n − 1 ≤ dim, `multi_kernel_bound` gibt s + 2n − 3 ≤ dim, `kernel_bound` gibt s ≤ m − (2n − 3). Das ist die Übertragung auf allgemeines n aus der Gegenlesung `gegenlesung-n4-alle-m.md`, Abschnitt 9. Sie ist hier bewiesen.

`prodSpan_pair_eq` gibt die Gleichheit der Prosa: 𝒜 ⊙ b(D′) = b(E′X + E″X) für D′ = span{y′, y″}.

**Beweisgang von (P_s):**
1. `exists_coords` liefert s − 2 Koordinaten Z mit dim(b(D) ∩ C) ≤ 2. Dabei ist C der Koordinatenraum zu Z.
2. Der Teilraum D′ = D ∩ Y_Z hat Dimension ≥ 2. Nach (P7) ist dim(𝒜 ⊙ b(D′)) ≥ 2n − 1.
3. 𝒜 ⊙ b(D′) liegt in V_D ∩ C. Außerdem liegt b(D) in V_D, denn 1 ∈ 𝒜.
4. Die modulare Dimensionsformel gibt dim b(D) + dim(V_D ∩ C) ≤ dim V_D + dim(b(D) ∩ C). Daraus folgt s + 2n − 3 ≤ dim V_D.

## 3. Abweichungen von der Prosa

1. **(QS) zuerst in polarer Form, ohne Fallunterscheidung nach der Charakteristik.** Die Prosa schreibt q₀ = ∑_{i≤j} q_ij e_i e_j. Für Charakteristik ≠ 2 schließt sie direkt, für Charakteristik 2 über den Diagonalteil.

   Hier ist die Quadrik eine beliebige endliche Summe ∑_j ξ_j ξ′_j. Die polare Identität macht q in jeder Charakteristik additiv. Eine additive, quadratisch homogene Funktion, die auf einem Erzeugendensystem verschwindet, verschwindet überall (`quad_vanish`). Das ist das Diagonalargument der Prosa, nur für alle Charakteristiken auf einmal. Die Koordinatenfassung `quadric_injective` folgt daraus: Die Diagonalwerte sind q(e_a*), die übrigen Koeffizienten sind Werte der polaren Form.
2. **Eᵀ zeilenweise statt einer Rechtsinversen.** Die Prosa kürzt Eᵀ in (Q₀ + Q₀ᵀ)Eᵀ = 0. Hier ist eine Linearkombination der Zeilen von (R) gleich E, angewandt auf den polaren Vektor. E ist injektiv.
3. **(I1) ohne Faktorialität von Sym X.** Die Prosa schließt aus a₁′a₂″ − a₂′a₁″ = 0 in Sym X mit Teilerfremdheit auf a_i″ = λa_i′.

   Hier wertet `proportional_of_polar` die polare Identität und q an zwei dualen Vektoren f, g aus, mit f(x₁) = 1, f(x₂) = 0 und g umgekehrt, und dann an f + g. Ein Polynomring kommt nicht vor.
4. **(P_s) über eine modulare Dimensionsformel.** Die Prosa projiziert V_D auf s − 2 Koordinaten und benutzt, dass die Projektion auf V_D surjektiv ist, weil b(D) ⊆ V_D. Hier steht dasselbe als Ungleichung zwischen Dimensionen von Teilräumen, mit denselben Koordinaten.
5. **(P_s) für jeden Teilraum des gemeinsamen Kerns**, nicht nur für D selbst. (K5) steht für D.
6. **(P7) als Ungleichung für jedes D, das zwei unabhängige Vektoren enthält.** Die Gleichheit der Prosa für den zweidimensionalen Teilraum steht getrennt in `prodSpan_pair_eq`.
7. **Generischer Punkt statt K(z)**, wie im Quadrat- und im Rechteckpaket. Dort hatte der Begleitchat das freigegeben, für dieses Paket habe ich nicht neu gefragt.
   - D, E_y, 𝒜 und b sind die Räume der generischen Normalform `genAlgR alg` über dem Funktionenkörper in den Einträgen von S und T.
   - Die Ableitung ist ∂/∂T₀₁, nicht d/dz.
   - x₀ ist e₀ unter dem generischen S, nicht ein rational gewähltes generisches x₀.
8. **Voraussetzung `hα : ∀ t, alg.alpha t ≠ 0`.** Die Prosa setzt alle Faktoren als von null verschieden voraus und begründet das mit Yangs Satz 2. Hier ist das eine Voraussetzung der n = 4-Sätze. Im Endschluss stellt `removeZeroAlpha` sie her, wie in den anderen Paketen.

## 4. Lesung der Prosa an den formalisierten Stellen

Formalisiert sind §3.2 und §3.4 bis einschließlich (K5). Dort habe ich die Prosa Schritt für Schritt mit dem Lean-Beweis verglichen und keinen Fehler gefunden.
- **(I1).** Die Subtraktion nach Multiplikation mit a(a₂″) und a(a₁″) gibt genau die Quadrik, auf die (QS) angewandt wird. Der Schluss y′ = λy″ über (SN) stimmt.
- **(P_s).** Die Zählung 7 ≤ dim V_D − (s − 2) stimmt.
- **Charakteristik 2.** Der Schritt in §3.2, die aktiven Formen spannten X* auf, weil bE = diag(μ)a injektiv ist, ist `span_active_eq_top`.

Lean bestätigt die gegengelesenen Schlüsse für beliebiges n. Die Grenze der Beispielrechnung in der Gegenlesung bleibt: Ein Schnitt der Dimension genau eins kommt in den Beispielen dort nicht vor. Das betrifft nicht den Beweis, nur die Beispiele.

## 5. Workflow, Bauliste und Bau

**Bauliste.** `erkundung/n2n/lean/paket-n4-module.txt` nennt in dieser Reihenfolge:
- vier Abhängigkeiten aus `paket-quadrat`: `SquareEquality`, `SquareSymm`, `SquareKern`, `SquareGeneric`;
- fünf aus `paket-rechteck`: `RectEquality`, `RectChain`, `RectKern`, `RectFamily`, `RectGeneric`;
- die zwei neuen Dateien.

Geändert wird keine der übernommenen Dateien. `N4Quadric` importiert `RectGeneric`.

**Workflow.** In `.github/workflows/erkundung-n2n.yml` sind nur drei Dinge geändert:
- ein dritter Matrixeintrag, `paket-n4`;
- die beiden Pfade `paket-n4-module.txt` und `paket-n4/**` als Auslöser für `pull_request` und `push`;
- der Kopfkommentar.

Schritte und Skript sind unverändert.

**Toolchain.** Lean `v4.36.0` laut `lean/lean-toolchain`:
- elan und die Toolchain kamen aus den GitHub-Releases, weil der elan-Installer gesperrte Hosts anfragt;
- den Mathlib-Cache lieferte `lake exe cache get`.

**Lokaler Ablauf.** Ich habe die Schritte des Workflows mit `.github/scripts/erkundung_pakete.py` und der neuen Liste nachgespielt:
- `stage` hat alle elf Dateien kopiert, und `lake build` der elf Module endete mit Exit 0;
- in den beiden neuen Dateien gibt es keine Warnung;
- `sorry-check` meldet `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report` melden `AXIOM-SUMMARY|theorems=205|nonstandard=0`.

Mit denselben Werkzeugen habe ich die Listen von `paket-quadrat` und `paket-rechteck` gestaged und gebaut. Beide bauen weiter. Danach habe ich die Kopien unter `lean/YangBounds/` wieder entfernt. `git status` zeigt unter `lean/` nichts.

In Actions ist das Paket noch nicht gelaufen. Der Lauf kommt mit dem Pull Request.

**Axiome** (`#print axioms` am Ende beider Dateien und Axiom-Schritt des Workflows, lokal):

| Satz | Axiome |
|---|---|
| `YangBounds.N4.polar_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.span_active_eq_top` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.quad_vanish` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.quadric_injective` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.quadPolar_genAlgR` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.proportional_of_polar` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.two_kernel_barrier` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_sup_ranges_ge` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.prodSpan_pair_eq` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_prodSpan_ge_of_pair` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.multi_kernel_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.kernel_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_two_kernel_barrier` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_pair_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_multi_kernel_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_kernel_bound` | `propext`, `Classical.choice`, `Quot.sound` |

Das Paket benutzt weder `sorryAx` noch eigene Axiome oder `native_decide`.

## 6. Offene Punkte

- **Nicht geschafft, nicht im Paket:** nichts von dem, was diese Etappe verlangt. Alles ab §1.3 ist für spätere Etappen geplant.
- **Was die Sätze nicht sagen.** Die n = 4-Sätze sprechen über die generische Normalform `genAlgR alg`, nicht über eine Normalform über K(z). Für den Endschluss genügt das, wie in den beiden anderen Paketen.

  Eine Aussagen-Datei für (I1) und (P_s) habe ich nicht angelegt. Beide sind Zwischenschritte, und ihre Aussage hängt an den Definitionen `IsFamily`, `commonKer` und `prodSpan` dieses Pakets.
- **Prüfung.** Gegenstand einer Prüfung wären vor allem die Definitionen `IsFamily`, `commonKer` und `prodSpan` sowie die Aussagen der `n4_*`-Sätze: ob sie die Prosa-Objekte E_y, D und 𝒜 ⊙ b(D) richtig wiedergeben. Die Beweise hat Lean geprüft.

## Verbrauch

| Posten | Wert |
|---|---|
| Subagenten | 0 |
| Fremdmodell-Anfragen | 0 |
| längster Rechenblock | Download des Mathlib-Caches, unter 30 Minuten |
| längster Bau | Abhängigkeiten aus `lean/YangBounds/`, etwa eine Minute |
| Paketbau | wenige Sekunden pro neue Datei |
