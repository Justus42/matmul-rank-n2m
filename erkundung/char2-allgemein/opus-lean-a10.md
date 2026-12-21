Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-a10: A₁₀ in Lean, Fables straffer Weg

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-a10`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-a10.md`.
- **Lesestand:** `b45d3b4250c4424685b60b36e415303ef3db414c` (Merge von Pull Request #1821), der erste Commit auf `main`, der den Auftrag enthält (hinzugefügt in `4d63fc3`).
- **Verbrauch:** sieben Rechenblöcke, jeder unter dreißig Minuten (Werkzeugkette und Cache; `A10Fano`; `A10Tail`; Paketbau und Achsenprüfung; `A10Lower`; Python-Gegenprobe zu (L) und Paketbau; `A10Dict` und abschließender Paketbau). Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Programm), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`; geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.

## Kurzfassung

Das Ziel **50 ≤ tensorRank (ZMod 2) 3 2 10** ohne Zusatzannahme ist **nicht erreicht**. Abbruch nach der Abbruchregel des Auftrags mit benanntem offenem Ziel.

Erreicht ist der **kombinatorische und lineare Schluss** von Fables Weg für m = 10 (K8 und K9 in §9.1 der Beweisarchitektur), in Lean ohne Aufzählung:

1. Eine inklusionsminimale Relation unter den Rang-zwei-Stellen mit (G), (L) und (S) für T′ = T hat mindestens acht Stellen (`eight_le_card_of_minRel`). Der Kern ist ein Fano-Satz, der ohne Fables Aufzählung von Hand geht und in Lean mit `decide +kernel` über einer Fano-Tabelle steht (`card_add_two_le_groups`).
2. Damit gibt es bei höchstens elf Rang-zwei-Stellen keine zwei verschiedenen nichtleeren Relationen (`no_two_relations`).
3. (S) für T′ = T folgt in Lean aus S1 mit Punktdirektheit (`card_le_finrank_of_minRel`, Fables Lemma R3, untere und obere Schranke).
4. Fables Wörterbuch ist für ein konkretes `BilinearAlgorithm (ZMod 2) 3 2 m r` definiert; die restlichen Voraussetzungen sind als eine Lean-Aussage `OpenA10 alg` gebündelt, und `ten_rank_of_openA10` zeigt: Gilt `OpenA10` für jedes Verfahren der Länge 49, so ist der Rang mindestens 50.

Offen bleiben die Schritte K3 bis K7 (Rahmenbrücke und Zählidentität, Gestalt straffer Verfahren, Lemma S mit dem Einschränkungsargument, Punktdirektheit, Lemma R1 und (L)), also genau die Aussage `∀ alg, OpenA10 alg` (Abschnitt „Offenes Ziel“).

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-a10/`, Modulliste `erkundung/char2-allgemein/lean/paket-a10-module.txt`, Bauordnung:

| Modul | Inhalt | importiert |
|---|---|---|
| `A10Fano.lean` | Fano-Ebene als Tabelle, Rahmen, bunte Geraden, der Fano-Kern `card_add_two_le_groups` | Mathlib |
| `A10Tail.lean` | Relationen, minimale Relationen, Gruppenrelationen, `finrank_span_add_card_groups_le`, `eight_le_card_of_minRel`, `no_two_relations` | `A10Fano` |
| `A10Lower.lean` | S1 mit Punktdirektheit (`PointS1`), untere Schranke aus Lemma R3, `no_two_relations_of_pointS1` | `A10Tail` |
| `A10Dict.lean` | Wörterbuch für `BilinearAlgorithm (ZMod 2) 3 2 m r`, `OpenA10`, `not_openA10`, `ten_rank_of_openA10` | `YangBounds.Basic`, `A10Lower` |

Workflow: In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-a10` (Liste `char2-allgemein/lean`) samt den beiden Pfaden `erkundung/char2-allgemein/lean/paket-a10-module.txt` und `erkundung/char2-allgemein/lean/paket-a10/**` unter `pull_request` und `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, wie der Workflow):** Lean 4.36.0, Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`. Ablauf `erkundung_pakete.py stage` (alle vier Dateien nach `lean/YangBounds/` kopiert), `lake build YangBounds.A10Fano YangBounds.A10Tail YangBounds.A10Lower YangBounds.A10Dict`: „Build completed successfully (18259 jobs)“. `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`. Warnungen nur von Lintern (`push_neg` veraltet, ungenutzte Abschnittsvariable `DecidableEq Ω`). Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder gelöscht. Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Mit dem Achsen-Scan des Workflows (`gen-axioms`, gleiche Ausgabe) über alle vier Module: 157 Sätze (`A10Fano` 84, `A10Tail` 31, `A10Lower` 18, `A10Dict` 24, mitgezählt die automatisch erzeugten Hilfssätze). Jeder Satz hängt höchstens an `propext`, `Classical.choice`, `Quot.sound`. Kein `sorryAx`, keine eigenen Axiome, kein `native_decide`. Die Fano-Fakten stehen mit `decide +kernel`, also im Kern nachgerechnet.

## Sätze im Wortlaut und Zuordnung

Bezeichnungen: `Ω` ist ein Typ von Stellen, `fr : Ω → Fin 3 → Fin 8` ihr Rahmen (Punkte der Fano-Ebene als Zahlen 1–7 in Bitkodierung, Farben 0, 1, 2 für Fables 1, 2, 3), `R : Ω → Fin 3 → X` die rechten Werte in einem `ZMod 2`-Vektorraum `X`.

```lean
def Valid (f : Fin 3 → Fin 8) : Prop := f 0 ≠ 0 ∧ f 1 ≠ 0 ∧ f 0 ≠ f 1 ∧ f 2 = f 0 ^^^ f 1
def lines : Finset (Fin 7) := T.image (fun t => lineOf (fr t))
def groups : Finset (Fin 8 × Fin 3) := (T ×ˢ univ).image (fun p => (fr p.1 p.2, p.2))
def GroupCond : Prop := ∀ t ∈ T, ∀ c, ∃ t' ∈ T, t' ≠ t ∧ fr t' c = fr t c
def IsRel (T : Finset Ω) : Prop :=
  ∀ (P : Fin 8) (c : Fin 3), ∑ t ∈ T.filter (fun t => fr t c = P), R t c = 0
def IsMinRel (T : Finset Ω) : Prop :=
  IsRel fr R T ∧ T.Nonempty ∧ ∀ T' ⊆ T, IsRel fr R T' → T'.Nonempty → T' = T
def values (T : Finset Ω) : Set X := {x | ∃ t ∈ T, ∃ c, R t c = x}
def Gsp (P : Fin 8) (c : Fin 3) : Submodule (ZMod 2) X :=
  Submodule.span (ZMod 2) {x | ∃ t, fr t c = P ∧ R t c = x}
def PointS1 [FiniteDimensional (ZMod 2) X] : Prop :=
  ∀ U : Submodule (ZMod 2) X, U ≠ ⊥ → ∀ G' : Fin 8 × Fin 3 → Submodule (ZMod 2) X,
    (∀ g, G' g ≤ U ⊓ Gsp fr R g.1 g.2) → ∑ g, finrank (ZMod 2) (G' g) + 1 ≤
      2 * finrank (ZMod 2) U
```

Zuordnung der Definitionen (hergeleitet aus §1, §4, §5 der Beweisarchitektur): `Valid` ist „die drei linken Werte sind die Punkte einer Geraden, ℓ₃ = ℓ₁ + ℓ₂“; `IsRel` ist „an jedem Punkt und in jeder Farbe summieren die rechten Werte zu null“ (T ∈ Λ); `groups` sind Fables Gruppen; `GroupCond` ist (G); `6 ≤ (lines fr T).card` ist (L); `Gsp P c` ist G_{P,c}. `PointS1` fasst S1 und Punktdirektheit (e_c = 0) zusammen, in der Form, in der Lemma R3 sie benutzt: Für G′_{P,c} ⊆ G_{P,c} ∩ U′ ist Σ dim G′_{P,c} ≤ Σ_c dim(D_c ∩ F₂³ ⊗ U′) ≤ 2j′ − 1.

### A10Fano.lean

```lean
theorem rainbow_le : ∀ χ : Fin 8 → Fin 3, (univ.filter (Rainbow χ)).card ≤ 4
theorem simple_case (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T)
    (hL : 6 ≤ (lines fr T).card) (h1 : ∀ n, (onLine fr T n).card ≤ 1) : False
theorem double_case (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T) (hT : T.card ≤ 7)
    (hL : 6 ≤ (lines fr T).card) {N : Fin 7} (hN : 2 ≤ (onLine fr T N).card) :
    T.card + 2 ≤ (groups fr T).card
theorem card_add_two_le_groups (hv : ∀ t, Valid (fr t)) (hG : GroupCond fr T)
    (hT : T.card ≤ 7) (hL : 6 ≤ (lines fr T).card) : T.card + 2 ≤ (groups fr T).card
```

- `rainbow_le` (hergeleitet, im Kern nachgerechnet): Eine Färbung der Fano-Punkte mit drei Farben hat höchstens vier bunte Geraden. Fable §5, Absatz „Von Hand sieht man …“ (dort nachgerechnet mit `struktur.py` Teil C).
- `simple_case` (hergeleitet): Liegt auf jeder Geraden höchstens eine Stelle, so erzwingt (G) an jedem Punkt eine einzige Farbe (höchstens drei Stellen durch einen Punkt), die getroffenen Geraden sind bunt, und sechs bunte Geraden widersprechen `rainbow_le`. Das ist Fables Handargument für die Zeilen „sechs einfache“ und „sieben einfache“ der Tabelle in §5, für jede Stellenzahl.
- `double_case` (hergeleitet): Trägt eine Gerade N zwei Stellen, so hat T bei |T| ≤ 7 mindestens |T| + 2 Gruppen. Beweisgang: Mit (L) und |T| ≤ 7 ist |T| = 7, genau eine Gerade N₀ fehlt, N ist die einzige doppelte Gerade. Beide Endpunkte P, R von N außerhalb N₀ sind nicht einfarbig: Andernfalls ergäben die Gerade M durch den dritten Punkt Q von N und die beiden anderen Geraden durch P eine Färbung, die die Kongruenz `k4` verletzt (eine endliche Tabelle `geo`, `decide +kernel`). Zählt man die Gruppen über die Punkte mit dem Gewicht `gW`, so folgen mindestens neun Gruppen. Das ist Fables Zeile „sieben Stellen, sechs Geraden, eine doppelt: sechs bestehen (G), alle mit neun Gruppen“, hier ohne Aufzählung.
- `card_add_two_le_groups` (hergeleitet): Fallunterscheidung aus den beiden vorigen.

**Nachgerechnet, Gegenprobe** (Python im Arbeitsverzeichnis, nicht abgelegt): Die Konfigurationen mit sieben Stellen auf sechs Geraden, eine davon doppelt, die (G) bestehen, sind sechs, alle mit neun Gruppen. Das deckt sich mit Fables Tabelle.

### A10Tail.lean

```lean
theorem finrank_span_add_card_groups_le (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hmin : IsMinRel fr R T) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) + (groups fr T).card ≤
      2 * T.card + 1
theorem eight_le_card_of_minRel (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0) {T : Finset Ω}
    (hmin : IsMinRel fr R T) (hL : 6 ≤ (lines fr T).card)
    (hS : T.card ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T))) : 8 ≤ T.card
theorem no_two_relations [Fintype Ω] (hΩ : Fintype.card Ω ≤ 11) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card)
    (hS : ∀ T, IsMinRel fr R T →
      T.card ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)))
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False
```

- `finrank_span_add_card_groups_le` (hergeleitet): Fables obere Schranke j′ ≤ 2|T′| − ρ(T′) aus dem Beweis von Lemma R3 für T′ = T, zusammen mit ρ(T) = γ − 1. Der Schritt ρ(T) = γ − 1 steht in der Prosa nur für zusammenhängende T; hier folgt er aus der Minimalität: Eine Abhängigkeit unter den Gruppenrelationen, die nicht alle umfasst, ergäbe eine echte Teilrelation. Lean zeigt dazu, dass γ − 1 der Gruppenvektoren linear unabhängig sind (`li_gv`).
- `eight_le_card_of_minRel` (hergeleitet): (G) folgt aus R ≠ 0 (`groupCond_of_rel`, Fables Beweis von (G) mit (T3)); mit `card_add_two_le_groups` und der vorigen Schranke widerspricht |T| ≤ 7 der Voraussetzung (S) für T′ = T, also |T| ≤ j. Das ist Satz 2 in der Stärke, die m = 10 braucht: Fable zeigt ≥ 9 Stellen und braucht für acht Stellen zusätzlich das Dreiecksverbot (T′ ≠ T); bei m = 10 genügen acht.
- `no_two_relations` (hergeleitet): Fables Satz 3 bei m = 10. Mit T₁, T₂ ist auch T₁ Δ T₂ eine nichtleere Relation; jede enthält eine minimale Relation mit mindestens acht Stellen; jede Stelle von T₁ ∪ T₂ liegt in genau zwei der drei, also 2|T₁ ∪ T₂| ≥ 24 > 22 ≥ 2|Ω|.

### A10Lower.lean

```lean
theorem lower_bound [FiniteDimensional (ZMod 2) X] (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hmin : IsMinRel fr R T) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) + T.card ≤
      ∑ g, finrank (ZMod 2) (Gloc fr R T g) + 1
theorem card_le_finrank_of_minRel [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hPS : PointS1 fr R) (hmin : IsMinRel fr R T) :
    T.card ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T))
theorem no_two_relations_of_pointS1 [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hΩ : Fintype.card Ω ≤ 11) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card) (hPS : PointS1 fr R)
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False
```

- `lower_bound` (hergeleitet): Fables untere Schranke im Beweis von Lemma R3 für T′ = T (λ = 1): Die Elemente φ(t) liegen im Kern der Summation ⊕ G′_{P,c} → U′ und haben Rang |T| − 1. `Gloc fr R T g` ist G′_{P,c} (Spann der Werte der Stellen von T an (P, c)).
- `card_le_finrank_of_minRel` (hergeleitet): `lower_bound` und `PointS1` für U′ = Spann der Werte von T geben j′ ≥ |T|, also (S) für T′ = T.
- `no_two_relations_of_pointS1` (hergeleitet): `no_two_relations` mit (S) aus `PointS1`.

### A10Dict.lean

```lean
def encode (v : Fin 3 → ZMod 2) : Fin 8
theorem encode_add : ∀ v w : Fin 3 → ZMod 2, encode (v + w) = encode v ^^^ encode w
theorem encode_eq_zero : ∀ v : Fin 3 → ZMod 2, encode v = 0 → v = 0
def amat (t : Fin r) (i : Fin 3) (j : Fin 2) : ZMod 2 := alg.alpha t (unitMatrix i j)
def bmat (t : Fin r) (i : Fin 2) (j : Fin m) : ZMod 2 := alg.beta t (unitMatrix i j)
def leftVal (t : Fin r) : Fin 3 → Fin 3 → ZMod 2
  | 0 => fun i => amat alg t i 0
  | 1 => fun i => amat alg t i 1
  | 2 => fun i => amat alg t i 0 + amat alg t i 1
def rightVal (t : Fin r) : Fin 3 → Fin m → ZMod 2
  | 0 => fun j => bmat alg t 1 j
  | 1 => fun j => bmat alg t 0 j
  | 2 => fun j => bmat alg t 0 j + bmat alg t 1 j
def OmegaT : Type := {t : Fin r // ∀ c, leftVal alg t c ≠ 0}
def frameOf (t : OmegaT alg) : Fin 3 → Fin 8 := fun c => encode (leftVal alg t.1 c)
def rval (t : OmegaT alg) : Fin 3 → Fin m → ZMod 2 := fun c => rightVal alg t.1 c
theorem frame_valid (t : OmegaT alg) : Valid (frameOf alg t)
theorem rightVal_sum (t : OmegaT alg) : rval alg t 0 + rval alg t 1 + rval alg t 2 = 0
def OpenA10 : Prop :=
  Fintype.card (OmegaT alg) ≤ 11 ∧ (∀ t c, rval alg t c ≠ 0) ∧
    (∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card) ∧
    PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂
theorem not_openA10 : ¬OpenA10 alg
theorem ten_rank_of_openA10 (h49 : 49 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10)
    (hOpen : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, OpenA10 alg) :
    50 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10
```

- `leftVal`, `rightVal`, `OmegaT` (hergeleitet aus §1): ℓ_c(t) = A_t v_c, ρ_c(t) = B_tᵀ J v_c mit v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂ und J = [[0,1],[1,0]]. Wegen J e₁ = e₂ ist ρ₁ die zweite Zeile von B_t; das ist `rightVal … 0 = bmat … 1`. Die Einträge von A_t und B_t sind die Werte der Linearformen `alpha t`, `beta t` auf den Einheitsmatrizen. Den Abgleich dieser Kodierung mit Fables Konvention habe ich nur von Hand gemacht.
- `frame_valid`, `rightVal_sum` (hergeleitet): Die Standardannahmen der drei anderen Module gelten für diese Daten.
- `ten_rank_of_openA10` (hergeleitet): Ein Verfahren der Länge `tensorRank` existiert (`tensorRank_attained` aus `lean/YangBounds/Basic.lean`); bei Rang 49 widerspräche es `not_openA10`. Die Voraussetzung `h49` liefert `paket-f2-rest` (`binary_slope` mit `binaryCoeffs_zmod_two`, dort für die Länge 49 im Beweis von `binary_ten_rank_zmod_two_of_no_A10` benutzt); ich habe sie nicht importiert, damit das Paket ohne fremde Paketdateien baut.

Im Hauptbaum benutzt: nur `BilinearAlgorithm`, `unitMatrix`, `tensorRank`, `tensorRank_attained` aus `lean/YangBounds/Basic.lean`. Werkzeuge der A-Profile über beliebigen Körpern habe ich nicht gebraucht.

## Offenes Ziel

**Lean-Aussage** (in `A10Dict.lean` definiert, nicht bewiesen):

```lean
∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, OpenA10 alg
```

Zusammen mit `h49` aus `paket-f2-rest` gibt sie über `ten_rank_of_openA10` das Ziel. Abschwächung (vermutet, nicht ausgeführt): Über `binary_ten_rank_zmod_two_of_no_A10` genügt `OpenA10` für die Verfahren, deren bewegter Rahmen das Profil A₁₀ hat. Dafür fehlt die Brücke vom bewegten Rahmen über `RatFunc (RatFunc (ZMod 2))` zurück zum binären Verfahren (K3, siehe unten).

**Die fünf Teile und ihre Prosaschritte:**

| Teil von `OpenA10` | Prosaschritt (Beweisarchitektur) | woran es hängt |
|---|---|---|
| `Fintype.card (OmegaT alg) ≤ 11` | K3 Rahmenbrücke und K4: Satz 1 (r = 6m − \|Ω\| + σ/2), straff ⇔ \|Ω\| = m + 1 | Satz 1 braucht (W1)–(W3), also Brent in Farben und den Pfadrang dim V = r − 3m (unabhängige Produkte bei minimaler Länge); für „≤ 11“ statt „≥ 11“ braucht es die Straffheit, also die Rahmenbrücke g = d = 0 ⇒ \|Ω\| = m + 1 im bewegten Rahmen und ihre Rückübertragung (übernommen von Astra und ChatGPT, nicht in Lean) |
| `∀ t c, rval alg t c ≠ 0` | (T3) in Satz 1′ | (W3): ν bijektiv auf F₂^Ω im straffen Fall |
| (L) für minimale Relationen | Lemma R2 (L) | (T2) und das Quadrikargument auf dem Vierseit (übernommen von Astra) |
| `PointS1` | K5 Lemma S, S1; K6 Lemma H, Lemma P, Folgerung P1 | das Einschränkungslemma für den Tensorrang (Lemma S) mit R_{F₂}(⟨3,2,k⟩) ≥ 5k für k ≤ 9 (für binäre Verfahren `binary_length_ge_five_mul` in `paket-f2-rest`), dazu e_c = 0 bei m = 10 aus Astras Ungleichung r_c − w_c ≤ ⌊(2r_c − m − 1)/3⌋ |
| zwei verschiedene nichtleere Relationen | K7 Lemma R1 (b ≥ 2) | (T1) und Punktdirektheit: g ≤ 2m − 1 − 3l und der Kern der Summation |

**Was nicht geht (nachgerechnet):** (L) lässt sich nicht durch die schwächere, rein kombinatorische Bedingung „jeder Punkt einer getroffenen Geraden liegt auf mindestens zwei getroffenen Geraden“ ersetzen. Unter dieser Bedingung bleiben die sieben Vierseite (vier Geraden in allgemeiner Lage) als Geradenmengen. Mit höchstens sieben Stellen auf einem Vierseit bestehen 7686 Multimengen (G), davon haben 4452 weniger als |T| + 2 Gruppen. Der Fano-Kern braucht also (L) selbst, und (L) braucht das Quadrikargument.

## Gelesen

`CLAUDE.md`; `versuche/V-A10-LEAN-f2-restprofile.md` und die übrigen Einträge in `versuche/` zu A₁₀ nach Titel; der Auftrag; `erkundung/a10-a12/fable-beweisarchitektur.md` (§§1–6, §9.1); `erkundung/a10-a12/antigravity-gegenlesung-beweisarchitektur.md`; `erkundung/a10-a12/fable-beweisarchitektur/relationen.py`; `erkundung/char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean`; `lean/YangBounds/Basic.lean`; `lean/YangBounds/K327Defs.lean` (`Om`); `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py`.

## Offenlegung

Aus dem Projektgedächtnis ist mir nichts eingeblendet worden. Ich habe keine Prüfurteile oder Befunde dorthin geschrieben.
