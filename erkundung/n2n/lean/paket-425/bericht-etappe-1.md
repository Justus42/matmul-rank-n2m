Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „425“, Etappe 1: Satz B2 bei ⟨4,2,5⟩ als algebraische Aussage in Lean

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-425-b2.md`. Die mathematische Vorlage ist `erkundung/opus-gegenlesung-425-b2-minoren.md`, im Folgenden „die Gegenlesung“. Die Eingänge B1 und die Generizität stammen aus `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §7.2, im Folgenden „die Beweisfassung“.

**Lesestand.** `main` auf Commit `ab17370`. Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- die Gegenlesung vollständig, mit Schwerpunkt auf §§1–5 und der Lemma-Liste in §7;
- `erkundung/dot-vorschlag-425-b2.md`;
- die Beweisfassung §7.2, also B1 bis B4;
- `erkundung/n2n/lean/paket-n4-module.txt` und die Berichte unter `erkundung/n2n/lean/paket-n4/`;
- `.github/workflows/erkundung-n2n.yml` und `.github/scripts/erkundung_pakete.py`.

`versuche/` habe ich per Stichwortsuche durchgesehen. Dort liegt nichts zu ⟨4,2,5⟩, B2 oder Minoren in Lean. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md` und `LOG.md`, wie in den Berichten der anderen Pakete. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Fremdmodelle und Subagenten habe ich nicht benutzt. Jeder Rechenblock, also jeder einzelne `lake build`, blieb unter 30 Minuten.

## Ergebnis

Fünf neue Lean-Dateien ohne `sorry`. Jeder Satz hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab (Abschnitt 5). Dazu kommen die Bauliste `erkundung/n2n/lean/paket-425-module.txt` und ein vierter Matrixeintrag `paket-425` im Workflow `erkundung-n2n.yml`. Der Workflow ist sonst unverändert. Unter `lean/` habe ich nichts geändert.

Der Endsatz ist `YangBounds.B425.b2_plane` in `B425Plane.lean`, für allgemeine Blockgrößen p und n. Der Spezialfall mit 26 Zeilen je Block und 31 Spalten ist `b2_plane_425`. Er hat die Minoren der Größen 30 und 29.

Einen Fehler in der Prosa habe ich nicht gefunden. Die Abbruchregel greift nicht.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `B425Minors.lean` | 163 | Minoren und Rang über einem Körper; Punkt 3 der Liste (`pow_mul_det_mem_span_minors`) |
| `B425Lines.lean` | 374 | Einschränkung auf eine Gerade (`lineSubst`), Grad und Leitkoeffizient (Punkt 7), Scherung, untere Schranke (`exists_common_factor`), Polynome vom Totalgrad ≤ 1 |
| `B425Koszul.lean` | 430 | Koszul-Matrix, Transporter, Punkt 1 (`koszulAt_mulVec_eq_zero_iff`), B1 als Hypothese (`B1Line`, `B1Data`), Minoren auf einer B1-Geraden |
| `B425LineMinor.lean` | 320 | Punkte 2, 3 und 5 in der benötigten Form: ein Minor M(s) vom Grad ≤ 1 mit ℓ_i^{n+1}·M im Ideal der eingeschränkten Minoren (`B1Data.exists_linear_mem_span`) |
| `B425Plane.lean` | 365 | Endsatz `b2_plane` und `b2_plane_425`, Hilfssätze zu Nichtnullstellen, Teilerfremdheit und Homogenität |

## 1. Die Aussage in Lean

Über einem unendlichen Körper `k` beliebiger Charakteristik. X = k⁴, Punkte von X* sind Vektoren ξ : Fin 4 → k, und ξ(x) ist `ξ ⬝ᵥ x`.

**Matrixstruktur (Lemma 5 der Liste, Gegenlesung §1.1).** Gegeben ist eine k-lineare Abbildung Φ : X → Mat_{p×(n+2)}(k). In der Anwendung ist p = 26, n + 2 = 31, und es gilt Φ(x)μ = 0 genau dann, wenn μ ⊙ a(x) ∈ 𝓑. Lean benutzt davon nur die Linearität. Der Transporter ist `transp Φ V` = {μ : Φ(x)μ = 0 für alle x ∈ V}. Die Koszul-Matrix `koszul Φ` hat die Zeilen Φ(ξ_j e_i − ξ_i e_j)_r für alle 16 Paare (i, j) und alle r, mit linearen Formen in ξ als Einträgen. `koszulAt Φ ξ` ist ihr Wert in ξ. Die Gegenlesung nimmt nur die sechs Paare i < j. Die Zeilen mit i = j sind null, die Zeile zu (j, i) ist das Negative der Zeile zu (i, j). Beide Fassungen haben deshalb dieselben Minoren bis auf Vorzeichen und Null. Minoren sind `det (A.submatrix f g)` mit beliebigen Abbildungen f, g : Fin r → …. Nicht injektive f oder g geben den Minor 0.

**Hypothesen.**
- `hμD : μD ≠ 0` und `hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD`. Das ist 𝔐(X) = kμ_D aus B1.
- `G : MvPolynomial (Fin 4 ⊕ Fin 4) k`, `G ≠ 0`, und `hgen : ∀ α β, eval (Sum.elim α β) G ≠ 0 → B1Line Φ α β`. Das ist die polynomiale Fassung der Generizität (R3) auf den Geradenkoordinaten (α, β) ∈ k⁸.
- `B1Line Φ α β` fasst B1 für eine Gerade zusammen. Es verlangt:
  - α und β sind linear unabhängig;
  - dim 𝔐(P₂) = 2 für P₂ = ker α ∩ ker β;
  - es gibt θ mit Φ(x)μ ∈ kθ für alle x ∈ X und μ ∈ 𝔐(P₂).

  Der dritte Punkt ist die skalare Paarung aus B1 (Profilwert δ = 1). Verlangt wird nur „liegt in einer Geraden“. Dass die Paarung nicht null ist, leitet Lean aus 𝔐(X) = kμ_D ab, wie die Beweisfassung (`nonempty_b1Data`, Feld `hne`).

**Schlussaussagen von `b2_plane`.** Es gibt `xinf : Fin 4 → k` mit `xinf ≠ 0`, so dass gilt:
1. Die Linearform ∑ xinf_i ξ_i teilt in `MvPolynomial (Fin 4) k` jeden Minor der Größe n + 1 der Koszul-Matrix (Lemma 12, Teilbarkeit).
2. Für alle ξ mit ξ(xinf) = 0 verschwinden alle Minoren der Größe n + 1 von N(ξ) (Lemma 12).
3. Es gibt ξ mit ξ(xinf) = 0 und einen Minor der Größe n von N(ξ), der dort nicht null ist (Lemma 13, R4). Als Polynom verschwindet dieser Minor also nicht identisch auf x_∞^⊥.

`b2_plane_425` ist dieselbe Aussage mit `Fin 26`, `Fin 31`, Minoren der Größe 30 und 29.

## 2. Der Beweisweg in Lean

1. **Eine B1-Gerade und ein Minor ≠ 0.** Weil G ≠ 0 und k unendlich ist, gibt es (α₀, β₀) mit G(α₀, β₀) ≠ 0. Auf dieser Geraden liefert Schritt 5 einen Minor M ≠ 0 mit ℓ_i^{n+1}M im Ideal der eingeschränkten Minoren. Also ist nicht jeder Minor der Größe n + 1 null.
2. **Richtung α der unteren Schranke.** α ist eine Nichtnullstelle des Produkts aus drei Faktoren:
   - G;
   - der obersten homogenen Komponente eines Minors m_{j₀} ≠ 0, nach `rename` in die α-Variablen;
   - m_{j₀} selbst, ebenfalls nach `rename`.
3. **Untere Schranke (`exists_common_factor`, Gegenlesung §3.2).** Zu zeigen ist: Zu jedem D ≠ 0 gibt es β mit D(β) ≠ 0, für das die Gerade s ↦ sα + β eine gemeinsame Nullstelle aller Minoren trägt. β wird als Nichtnullstelle von D · G(α, ·) gewählt. Dann ist die Gerade eine B1-Gerade. Mit w₃ = Φ(x₃)μ₁ und w₄ = Φ(x₄)μ₁ = c₄θ gilt: Am Punkt s = c₃/c₄ liegen μ₁ und μ_D beide im Kern von N(sα + β), also verschwinden dort alle Minoren der Größe n + 1 (`B1Data.exists_point_minors_eq_zero`). c₄ ≠ 0 folgt daraus, dass m_{j₀}(α) ≠ 0 ist. Ergebnis: ein gemeinsamer Faktor h aller Minoren, der keine Einheit ist.
4. **Zweite Gerade für die obere Schranke.** (α′, β′) ist eine Nichtnullstelle von G mal der obersten Komponente von h, nach `rename`. Dann hat h_L = h(sα′ + β′) den Grad deg h (`lineSubst_natDegree_le_and_coeff`, Punkt 7).
5. **Linearer Minor (`B1Data.exists_linear_mem_span`).** Auf jeder B1-Geraden gibt es einen Minor M(s) der eingeschränkten Matrix N_L mit M ≠ 0 und deg M ≤ 1. Er erfüllt ℓ_i^{n+1}M ∈ I_{n+1}(N|_L) für alle Koordinaten ℓ_i(s) = sα_i + β_i (Lemma 2.2(b) der Gegenlesung). M ist die Determinante aus
   - einer Zeile von Φ(x₃ − s x₄),
   - n konstanten Zeilen Φ(π e_c)_r, die 𝔐(P₂) ausschneiden; dabei ist π die Projektion auf P₂.

   Die erste Zeile ist linear in s, die übrigen sind konstant. Laplace-Entwicklung gibt deg M ≤ 1. Bei einem s₀ ∈ {0, 1} mit w₃ − s₀w₄ ≠ 0 ist der Kern der Matrix kμ_D. Dann hat sie Rang n + 1, und geeignete Spalten geben M(s₀) ≠ 0.
6. **deg h ≤ 1 (Gegenlesung §3.1).**
   - Aus h | m_j folgt h_L | ℓ_i^{n+1}M für alle i.
   - Zwei der ℓ_i sind teilerfremd, nämlich die mit einem 2×2-Minor von (α′, β′) ungleich null. Also gilt h_L | M und deg h = deg h_L ≤ deg M ≤ 1.
   - deg h ≥ 1 gilt, weil h keine Einheit und nicht null ist.
7. **Konstanter Term.** h = c + ∑ a_i ξ_i. Die Minoren sind homogen: m(tξ) = t^{n+1} m(ξ), über `koszulAt_smul` und `det_smul`. Wäre c ≠ 0, so wäre (h − c)·m_{j₀} an jedem Punkt null, also m_{j₀} = 0 (`MvPolynomial.funext`). Also ist c = 0 und x_∞ := a ≠ 0.
8. **29er-Minor (Gegenlesung §4.2, R4).** h_L hat Grad 1, also eine Nullstelle s*. Der Punkt ξ* = s*α′ + β′ liegt auf x_∞^⊥. Dort gilt ker N(ξ*) = 𝔐(ker ξ*) ⊆ 𝔐(P₂), mit dim 𝔐(P₂) = 2 nach Punkt 1. Also ist der Rang mindestens n, und ein Minor der Größe n ist ungleich null (`B1Data.exists_minor_ne_zero`).

## 3. Abweichungen von der Lemma-Liste (Gegenlesung §7)

| Punkt | Lean | Abweichung |
|---|---|---|
| 1 Koszulspann | `koszulAt_mulVec_eq_zero_iff` | keine; Beweis über ξ_{i₀}x = ∑_j x_j(ξ_{i₀}e_j − ξ_j e_{i₀}) + ξ(x)e_{i₀} |
| 2 Kartenidentität | `smul_polyRow_mem_span` | nur die Form für Vektoren y ∈ k[s]⁴ mit ∑ y_j ℓ_j = 0 auf der Geraden: ℓ_i Φ(y) = ∑_j y_j(ℓ_iΦ(e_j) − ℓ_jΦ(e_i)). Das deckt konstante p ∈ P₂ und x₃ − s x₄ ab |
| 3 Minoren und Zeilenkombinationen | `pow_mul_det_mem_span_minors` | nur der Teil „u^r I_r(A) ⊆ I_r(B)“ für Minoren mit allen Zeilen von A; Invarianz unter unimodularen Operationen und Blockminoren werden nicht gebraucht |
| 4 Kern über k[s,t] | — | nicht gebraucht |
| 5 Blockform | `B1Data.exists_linear_mem_span`, `B1Data.minors_eq_zero_of`, `B1Data.exists_minor_ne_zero` | statt I_{30}(N_L) = (λ) und I_{29}(N_L) = (1) nur, was gebraucht wird: ein Minor M ≠ 0 vom Grad ≤ 1; alle (n+1)-Minoren verschwinden an der Nullstelle von λ; an jedem Punkt der Geraden ist ein n-Minor ≠ 0 |
| 6 ggT auf der Geraden | in Schritt 6 | kein ggT-Begriff; es genügt h_L \| M, über zwei teilerfremde ℓ_i statt aller vier |
| 7 Homogenität | `lineSubst_natDegree_le_and_coeff` | Grad und Leitkoeffizient der Einschränkung über die oberste homogene Komponente; Homogenität von Teilern wird nicht gebraucht, der konstante Term fällt über die Homogenität der Minoren weg (Schritt 7) |
| 8 obere Schranke | Schritt 6 in `b2_plane` | wie §3.1, mit M statt λ |
| 9, 10 Kombinationen, Resultante | `exists_common_factor` | anderer Weg, siehe unten |
| 11 gemeinsame Generizität | `exists_eval_ne_zero`, Produkte mit `rename` | wie vorgeschlagen, als Nichtnullstelle eines Produkts |
| 12 untere Schranke und Ebene | `b2_plane`, Schritte 3, 6, 7 | statt „ggT g ist linear“: „es gibt einen gemeinsamen Faktor h vom Grad 1 ohne konstanten Term“; die Schlussaussagen von Lemma 12 folgen daraus direkt |
| 13 genau zweidimensional | `b2_plane`, Schritt 8 | über Punkt 1 und dim 𝔐(P₂) = 2 statt über I_{29}(N_L) = (1) und Lemma 2.2; das B3-Generizitätslemma für generisches x₀ ist nicht Teil dieser Etappe |

**Untere Schranke anders als in §3.2(a)–(c).** Lean braucht keine Resultante und keine zwei teilerfremden Kombinationen. `exists_common_factor` argumentiert so:
1. Die Einschränkungen F_j(s) = m_j(sα + β) leben in R[s] mit R = k[β₁, …, β₄], ausgewertet in sα + β mit β als Unbestimmten. In K[s] mit K = Frac(R) erzeugen sie ein Hauptideal (g).
2. Ist g eine Einheit, so gibt es eine Darstellung 1 = ∑ c_j F_j. Nennerfrei gemacht wird daraus D(β) = ∑ c′_j F_j mit 0 ≠ D ∈ R (`IsLocalization.integerNormalization_spec`). An einem β mit D(β) ≠ 0, dessen Gerade eine gemeinsame Nullstelle trägt, ist das ein Widerspruch.
3. Sonst hat g positiven Grad. Weil F_{j₀}, bis auf eine Konstante, normiert in s ist (Leitkoeffizient m_{j₀}^{top}(α) ≠ 0), gibt Gauß (`IsIntegrallyClosed.eq_map_mul_C_of_dvd`) einen gemeinsamen Teiler in R[s], der keine Einheit ist.
4. Die Scherung β ↦ β − sα macht daraus einen gemeinsamen Teiler der m_j in k[ξ], der keine Einheit ist.

Die Bedingung „D(β) ≠ 0“ ersetzt also die Resultantenbedingung R_α(β) ≠ 0. Die gemeinsame Nullstelle auf der Geraden kommt aus B1 (Schritt 3 in Abschnitt 2), nicht aus einem ggT-Argument auf der Geraden.

**Geraden in Karten.** Lean schreibt Geraden affin als s ↦ sα + β, nicht als binäre Formen in (s, t). Den Punkt α („s = ∞“) behandelt Lean getrennt: Für die untere Schranke wird m_{j₀}(α) ≠ 0 verlangt (Schritt 2). Sonst wären an α alle Minoren null (`B1Data.minors_eq_zero_at_α`), und die Nullstelle λ = 0 läge im Unendlichen.

**Körper.** Benutzt wird nur, dass k unendlich ist. Algebraische Abgeschlossenheit, Glattheit und Transversalität kommen nicht vor, ebenso keine Einschränkung an die Charakteristik. Das entspricht der Bemerkung am Ende von §3.2 der Gegenlesung.

## 4. Was nicht gemacht ist

- **B1 und (R3)** sind Hypothesen, wie im Auftrag vorgesehen. Lean leitet sie nicht aus den Daten a, 𝓑 her. Insbesondere ist nicht formalisiert, dass die B1-Generizität durch ein Polynom G ≠ 0 in (α, β) beschrieben wird (Reparatur R3, gestützt auf L1).
- **Die Definition von Φ aus a und 𝓑** und die Äquivalenz Φ(x)μ = 0 ⟺ μ ⊙ a(x) ∈ 𝓑 fehlen. Lean benutzt nur ein beliebiges lineares Φ.
- **ggT-Aussagen.** Nicht formalisiert ist, dass der ggT der 30er-Minoren genau die Linearform ist. Dazu gehören, dass Π mit Vielfachheit 1 vorkommt und dass 𝒮 außerhalb von Π keine weitere Flächenkomponente hat (Gegenlesung §4.1, dort als „nicht gebraucht“ markiert). Der Beweis von Schritt 6 zeigt deg ≤ 1 zwar für jeden gemeinsamen Teiler, Lean hält das aber nicht als eigenen Satz fest.
- **Das B3-Generizitätslemma** aus Punkt 13 fehlt. Es besagt, dass für generisches x₀ der 29er-Minor auf der Geraden ⟨x₀, x_∞⟩^⊥ nicht verschwindet. Lean zeigt nur, dass ein 29er-Minor auf x_∞^⊥ nicht identisch verschwindet.
- **Die sechs-Paare-Fassung** der Koszul-Matrix (156 × 31) ist nicht eigens formalisiert. Wie in Abschnitt 1 beschrieben, hat die 16-Paare-Fassung dieselben Minoren bis auf Vorzeichen und Null. Auch dieser Vergleich ist nicht als Lean-Satz festgehalten.

## 5. Bau und Axiome

Lokal gebaut mit Lean `v4.36.0` und Mathlib `fc4f59e`, also Toolchain und Manifest aus `lean/`. Dabei habe ich die Schritte des Workflows mit `.github/scripts/erkundung_pakete.py` nachgespielt: `stage`, dann `lake build` der fünf Module, `sorry-check`, `gen-axioms` und `axiom-report`. Ergebnis:

```
Build completed successfully (18259 jobs).
SORRY-COUNT|0
- axioms: 107 theorem(s) in 5 module(s), 0 with an axiom beyond propext, Classical.choice, Quot.sound
AXIOM-SUMMARY|theorems=107|nonstandard=0
```

`#print axioms` für die Hauptsätze:

```
'YangBounds.B425.b2_plane' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.b2_plane_425' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.B1Data.exists_linear_mem_span' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.exists_common_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.koszulAt_mulVec_eq_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.B1Data.exists_point_minors_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.B1Data.exists_minor_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.pow_mul_det_mem_span_minors' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.B425.eq_C_add_sum_of_totalDegree_le_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die übrigen Sätze der fünf Module stehen in der Axiomtabelle, die der Workflow in die Job-Zusammenfassung schreibt. Der Lauf in Actions steht zum Zeitpunkt dieses Berichts noch aus. Der Bau erzeugt Warnungen, aber keine Fehler: veraltete Namen (`push_neg`, `if_neg`, `MvPolynomial.coeff_add` und andere) und nicht benutzte `simp`-Argumente.

Jede `.lean`-Datei beginnt mit der Zeile `module`, danach folgt der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“.
