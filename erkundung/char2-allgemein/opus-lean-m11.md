Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-m11: m = 11 über F₂ in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-m11`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m11.md`.
- **Lesestand:** `a073f95d5d6fb4a0cea392b3c64abd48ad3bb911` (Merge von Pull Request #1841), der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält (hinzugefügt in `8965b92`).
- **Verbrauch:** sechs Rechenblöcke, jeder unter dreißig Minuten (Werkzeugkette und Cache; `M11Reduce`; `M11Tail` und `M11Dict`; Python-Aufzählung des Achterfalls und Gegenproben; `M11Eight`; Paketbau mit Sorry- und Achsenprüfung). Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (Programm), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`; geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.

## Kurzfassung

Das Ziel **55 ≤ tensorRank (ZMod 2) 3 2 11** ohne Zusatzannahme ist **nicht erreicht**. Abbruch nach der Abbruchregel mit benanntem offenem Ziel; vier der zehn Rechenblöcke sind ungenutzt, weil der offene Rest (E₁₁ und die Rahmenschritte K3–K7) in diesem Rahmen nicht zu schließen war.

Erreicht, in Lean ohne `sorry` und nur mit `propext`, `Classical.choice`, `Quot.sound`:

1. **Reduktion auf die zwei Profile** (`M11Reduce.lean`): `54 ≤ tensorRank (ZMod 2) 3 2 11` ohne Voraussetzung, und `55 ≤ tensorRank (ZMod 2) 3 2 11`, sobald die Profile A₁₁ und E₁₁ an der Länge 54 ausgeschlossen sind.
2. **Fables Satz 3 bei m = 11, kombinatorisch-linearer Teil** (`M11Tail.lean`, `M11Eight.lean`): Bei höchstens zwölf Rang-zwei-Stellen mit (L) und S1 samt Punktdirektheit gibt es keine zwei verschiedenen nichtleeren Relationen. Neu gegenüber `paket-a10`:
   - Lemma R3 für T′ ≠ T (untere Schranke für relationsfreie Teilmengen) und das **Dreiecksverbot** in Lean;
   - die **Achterzeilen von Fables Tabelle (Satz 2)**: Acht Stellen mit (G) auf mindestens sechs Geraden und höchstens neun Gruppen enthalten ein Dreieck (`eightCore`). Fable hat das aufgezählt; hier steht ein Handbeweis, in Lean ohne Aufzählung, mit `decide +kernel` nur für Fano-Fakten.
3. **Wörterbuch** (`M11Dict.lean`): Die offenen Rahmenvoraussetzungen bei m = 11 sind als `OpenA11 alg` gebündelt; `eleven_rank_of_openA11` zeigt: Gilt `OpenA11` für jedes Verfahren der Länge 54 über `ZMod 2`, so ist der Rang mindestens 55.

Offen bleiben (Abschnitt „Offenes Ziel“): E₁₁ ganz, und für A₁₁ die Rahmenschritte K3–K7 (dieselben wie bei `OpenA10`, dazu Astras Ausnahmefall r = (9,6,6)).

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-m11/`, Modulliste `erkundung/char2-allgemein/lean/paket-m11-module.txt`. Die ersten neun Zeilen der Liste sind die unveränderten Dateien aus `paket-lemma-f`, `paket-kubik`, `paket-f2-rest` und `paket-a10`; dann die vier neuen Module:

| Modul | Inhalt | importiert | Sätze im Achsen-Scan |
|---|---|---|---:|
| `M11Reduce.lean` | Profile `profileA11`, `profileE11`, `NoProfile11`, Reduktion, `54 ≤ R` | `BinaryRestProfiles` | 9 |
| `M11Tail.lean` | `PairGroup`, `HasTriangle`, Lemma R3 für T′ ≠ T, Dreiecksverbot, `EightCore` (Aussage), `no_two_relations_eleven` | `A10Lower` | 28 |
| `M11Eight.lean` | Beweis von `EightCore` | `M11Tail` | 95 |
| `M11Dict.lean` | `OpenA11`, `not_openA11`, `eleven_rank_of_openA11` | `A10Dict`, `M11Eight`, `M11Reduce` | 6 |

(Mitgezählt die automatisch erzeugten Hilfssätze.)

Workflow: In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-m11` (Liste `char2-allgemein/lean`) samt den beiden Pfaden `erkundung/char2-allgemein/lean/paket-m11-module.txt` und `erkundung/char2-allgemein/lean/paket-m11/**` unter `pull_request` und `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, wie der Workflow):** Lean 4.36.0 (Werkzeugkette aus dem GitHub-Release, weil `release.lean-lang.org` in dieser Sitzung gesperrt ist), Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`. Ablauf `erkundung_pakete.py stage` (alle dreizehn Dateien nach `lean/YangBounds/` kopiert), `lake build` der dreizehn Module: „Build completed successfully (18427 jobs)“. `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`. Warnungen nur von Lintern (ungenutzte Abschnittsvariablen und Namen, veraltete Namen in den übernommenen Dateien). Die kopierten Dateien unter `lean/YangBounds/` habe ich danach wieder gelöscht. Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `axiom-report`) über alle dreizehn Module: `AXIOM-SUMMARY|theorems=582|nonstandard=0`. Jeder Satz hängt höchstens an `propext`, `Classical.choice`, `Quot.sound`. Kein `sorryAx`, keine eigenen Axiome, kein `native_decide`. Fano-Fakten stehen mit `decide +kernel`.

## Sätze im Wortlaut und Zuordnung

### `M11Reduce.lean` (Namensraum `YangBounds.Slope.Binary`)

```lean
def profileA11 : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ := (3, 0, 0, 0, 3, 3, 0)
def profileE11 : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ := (4, 0, 1, 0, 0, 4, 0)

def NoProfile11 (K : Type u) [Field K] (P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ) : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 11 54),
    BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
      (v M, g M, d M, e M, hStar M, n M, s M) ≠ P

theorem binary_eleven_length_of_no_A11_E11 {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (hA : NoProfile11 K profileA11) (hE : NoProfile11 K profileE11)
    {r : ℕ} (alg0 : BilinearAlgorithm K 3 2 11 r) (hbin : BinaryCoeffs alg0) : 55 ≤ r

theorem binary_eleven_rank_ge_54 : 54 ≤ YangBounds.tensorRank (ZMod 2) 3 2 11

theorem binary_eleven_rank_zmod_two_of_no_A11_E11
    (hA : NoProfile11 (ZMod 2) profileA11) (hE : NoProfile11 (ZMod 2) profileE11) :
    55 ≤ YangBounds.tensorRank (ZMod 2) 3 2 11
```

- Hergeleitet aus `binary_slope` (`paket-kubik`, 39m ≤ 8r, bei m = 11 also r ≥ 54) und `binary_rest_profile_eleven` (`paket-f2-rest`, an der Länge 54 nur A₁₁ oder E₁₁). Prosa: `chatgpt-restprofile-9-11.md` §1 (Profilnamen), `chatgpt-f2-kubik-m12-15.md` §2 (Restlisten).

### `M11Tail.lean` (Namensraum `YangBounds.A10`, Bezeichnungen wie in `paket-a10`)

```lean
def PairGroup (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) (t t' : Ω) : Prop :=
  t ≠ t' ∧ ∃ c, fr t c = fr t' c ∧ ∀ s ∈ T, fr s c = fr t c → s = t ∨ s = t'

def HasTriangle (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω) : Prop :=
  ∃ a ∈ T, ∃ b ∈ T, ∃ c ∈ T, PairGroup fr T a b ∧ PairGroup fr T a c ∧ PairGroup fr T b c

theorem free_lower_bound [FiniteDimensional (ZMod 2) X] (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (T : Finset Ω) (hfree : ∀ S ⊆ T, IsRel fr R S → S.Nonempty → False) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) + T.card ≤
      ∑ g, finrank (ZMod 2) (Gloc fr R T g)

theorem card_add_one_le_finrank_of_free [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hPS : PointS1 fr R) (T : Finset Ω) (hT : T.Nonempty)
    (hfree : ∀ S ⊆ T, IsRel fr R S → S.Nonempty → False) :
    T.card + 1 ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T))

theorem finrank_span_triangle_le [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) {T : Finset Ω} (hrel : IsRel fr R T)
    {a b c : Ω} (ha : a ∈ T) (hb : b ∈ T) (hc : c ∈ T)
    (hab : PairGroup fr T a b) (hac : PairGroup fr T a c) (hbc : PairGroup fr T b c) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R {a, b, c})) ≤ 3

theorem no_triangle [FiniteDimensional (ZMod 2) X] (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hRne : ∀ t c, R t c ≠ 0) (hPS : PointS1 fr R) {T : Finset Ω} (hmin : IsMinRel fr R T)
    (hT : 3 < T.card) (htri : HasTriangle fr T) : False

def EightCore : Prop :=
  ∀ (Ω : Type) [DecidableEq Ω] (fr : Ω → Fin 3 → Fin 8) (T : Finset Ω), (∀ t, Valid (fr t)) →
    GroupCond fr T → T.card = 8 → 6 ≤ (lines fr T).card → (groups fr T).card ≤ 9 →
      HasTriangle fr T

theorem card_groups_le_nine [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0) (hPS : PointS1 fr R)
    {T : Finset Ω} (hmin : IsMinRel fr R T) (h8 : T.card = 8) : (groups fr T).card ≤ 9

theorem no_two_relations_eleven {Ω : Type} [DecidableEq Ω] {fr : Ω → Fin 3 → Fin 8}
    {R : Ω → Fin 3 → X} [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hCore : EightCore) (hΩ : Fintype.card Ω ≤ 12) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card) (hPS : PointS1 fr R)
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False
```

Zuordnung (Prosa: `erkundung/a10-a12/fable-beweisarchitektur.md` §§5–6):

- `free_lower_bound`, `card_add_one_le_finrank_of_free` (hergeleitet): Lemma R3, untere Schranke für T′ ≠ T (λ = 0) und S1 mit Punktdirektheit, also j′ ≥ |T′| + 1. Die Relationsfreiheit von T′ ⊊ T folgt aus der Minimalität von T.
- `finrank_span_triangle_le` (hergeleitet): Lemma R3, obere Schranke für das Dreieck. Die drei Paargruppen liegen bei drei verschiedenen Farben; die Werte der drei Stellen liegen im Spann von drei Vektoren.
- `no_triangle` (hergeleitet): Fables Dreiecksverbot (ρ = 3 > 2), aus den beiden vorigen Sätzen.
- `card_groups_le_nine` (hergeleitet): Lemma R3 für T′ = T (`paket-a10`): 8 ≤ j und j + γ ≤ 2·8 + 1.
- `no_two_relations_eleven` (hergeleitet): Fables Satz 3 bei m = 11 in abstrakter Form. Jede nichtleere Relation enthält eine minimale mit mindestens acht Stellen (`eight_le_card_of_minRel`, `paket-a10`). Bei höchstens zwölf Stellen zwingt das |T₁| = |T₂| = |T₁ Δ T₂| = 8, und T₁ enthält dann eine minimale Relation mit genau acht Stellen. Sie hat höchstens neun Gruppen, also nach `EightCore` ein Dreieck, im Widerspruch zu `no_triangle`. Fable kommt mit „mindestens neun Stellen“ (Satz 2) aus; hier genügt der Achterfall, weil die Siebener schon `paket-a10` erledigt.

### `M11Eight.lean`

```lean
theorem eightCore : EightCore
```

Hergeleitet, ein Handbeweis der Achterzeilen von Fables Tabelle in der benötigten Form (Fable: Aufzählung, `relationen.py`). Gang des Beweises:

1. Höchstens eine Gerade N₀ trägt keine Stelle, jeder Punkt ist bedeckt (`exists_N0`). Mit γ ≤ 9 Gruppen an sieben Punkten tragen höchstens zwei Punkte U, V mehr als eine Farbe; jeder andere Punkt X hat eine Farbe χ(X) (`exists_UV`). Zwei einfarbige Punkte X ≠ Y, die nicht beide auf N₀ liegen, liegen auf einer getroffenen Geraden, also χ(X) ≠ χ(Y) (`Ctx.chi_ne`).
2. Zwei verschiedene Geraden ≠ N₀, die U und V meiden, lassen sich nicht so färben (`twoLines`, `decide +kernel` über alle Färbungen). Die zwei Geraden, die U ≠ V meiden, schneiden sich in O = U + V; also ist eine davon N₀ ∋ O (`twoAvoid`, `decide +kernel`).
3. Für a ∈ N₀, a ≠ O, setze a′ = a + O, b_U = a + U, b_V = a + V. Dann sind χ(O), χ(b_U), χ(b_V) verschieden und χ(a) = χ(O); N₀ trägt keine Stelle (`cols_of`, `no_term_N0`). Auf den Geraden aU = {a, b_U, U} und aV = {a, b_V, V} sind die Rahmen erzwungen (`colour_U`, `colour_V`); auf OUV hat eine Stelle U bei χ(b_V) (Menge τ(a)) oder bei χ(b_U) (Menge τ(a′)) (`colour_OUV`, `AData.card_OUV`).
4. (G) gibt |aU| ≥ 2 oder |τ(a)| ≥ 1 sowie |aV| ≥ 2 oder |τ(a)| ≥ 1, für a und für a′ (`AData.G_U`, `AData.G_V`). Die sieben Geraden N₀, L*, OUV, aU, aV, a′U, a′V sind alle Geraden (`lineFacts`), ihre Vielfachheiten summieren sich zu acht. Daraus folgt mit `omega` für a oder für a′: |aU| = |aV| = |τ| = 1, und die drei Stellen bilden ein Dreieck (`AData.pair_a`, `AData.pair_U`, `AData.pair_V`, `AData.triangle`).

**Nachgerechnet (Gegenprobe, Python, Anhang):** Alle Multimengen von acht Rahmen auf mindestens sechs Geraden, bis auf Kollineationen nach Geradenmustern: Die Zahlen stimmen mit Fables Tabelle (Zeilen mit acht Stellen) überein, und jede Belegung mit (G) und höchstens neun Gruppen hat genau neun Gruppen, die Farbverteilung (1,1,1,1,1,2,2) an den Punkten und ein Dreieck im Sinn von `PairGroup`. Die drei Hilfsaussagen `twoAvoid`, `twoLines` und die `omega`-Folgerung aus Schritt 4 habe ich vor dem Lean-Beweis ebenfalls in Python geprüft.

| Geradenmuster (bis auf Kollineation) | Multimengen | bestehen (G) | davon γ = 9 | davon mit Dreieck |
|---|---:|---:|---:|---:|
| sieben Geraden, eine doppelt | 979 776 | 0 | 0 | 0 |
| sechs Geraden, eine dreifach | 435 456 | 12 | 12 | 12 |
| sechs Geraden, zwei doppelt (Muster 0,1,1,1,1,2,2) | 571 536 | 474 | 36 | 36 |
| sechs Geraden, zwei doppelt (Muster 0,1,1,1,2,1,2) | 571 536 | 12 | 12 | 12 |

### `M11Dict.lean`

```lean
def OpenA11 : Prop :=
  Fintype.card (OmegaT alg) ≤ 12 ∧ (∀ t c, rval alg t c ≠ 0) ∧
    (∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card) ∧
    PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

theorem not_openA11 : ¬OpenA11 alg

theorem eleven_rank_of_openA11
    (hOpen : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, OpenA11 alg) :
    55 ≤ YangBounds.tensorRank (ZMod 2) 3 2 11
```

- `OpenA11` (Definition): das Gegenstück zu `OpenA10` mit zwölf statt elf Rang-zwei-Stellen; Wörterbuch `OmegaT`, `frameOf`, `rval` unverändert aus `A10Dict.lean`.
- `not_openA11`, `eleven_rank_of_openA11` (hergeleitet): aus `no_two_relations_eleven`, `eightCore`, `frame_valid`, `rightVal_sum` und `binary_eleven_rank_ge_54`.

Im Hauptbaum benutzt: nur `BilinearAlgorithm`, `tensorRank`, `tensorRank_attained` (über die Pakete). Aus den Paketen: `binary_slope`, `binaryCoeffs_zmod_two`, `binary_rest_profile_eleven` (bewegter Rahmen und Restprofile), das Wörterbuch und der Fano-Kern aus `paket-a10` (`eight_le_card_of_minRel`, `finrank_span_add_card_groups_le`, `card_le_finrank_of_minRel`, `Gloc`, `sigma`, `psi`, `mono_of_star_le`, `chi`, `two_le_fiber_of_not_mono`, `one_le_fiber`, `cover`).

## Offenes Ziel

Zwei gleichwertige Formen; jede gibt mit den Sätzen oben das Ziel.

**Form 1 (Profile, `M11Reduce.lean`):**

```lean
NoProfile11 (ZMod 2) profileA11 ∧ NoProfile11 (ZMod 2) profileE11
```

dann `binary_eleven_rank_zmod_two_of_no_A11_E11`.

**Form 2 (Wörterbuch, `M11Dict.lean`):**

```lean
∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, OpenA11 alg
```

dann `eleven_rank_of_openA11`. Diese Form bündelt mehr als A₁₁: Ein Verfahren mit Profil E₁₁ hätte fünfzehn Rang-zwei-Stellen (`chatgpt-e11-f2-letzter-datensatz.md` §1), erfüllt also `OpenA11` nicht. Form 2 enthält daher den Ausschluss von E₁₁ und die Rahmenbrücke „Profil A₁₁ ⇒ |Ω| = 12“.

**Woran es hängt:**

| Teil | Prosaschritt | woran es hängt |
|---|---|---|
| E₁₁ ganz | `chatgpt-e11-f2-letzter-datensatz.md` §§2–5 mit `codex-astra-e11-c12-f2.md` und `codex-astra-e11-u2-luecke.md` (übernommen, bedingt auf die Rahmenaussagen dort §1) | die Kette im bewegten Rahmen: H-Relation vom Rang zwei (Fano-Quadriken), erste Fehlersyzygie, drei binäre Rechtsformen, ⟨2,2,3⟩-Projektion mit dem Test der 216 Tripel. Nichts davon steht in Lean; die Rahmenaussagen (J = HP₁, S = HP₂ = ker Γ, C = HP₃, K35a, die Tripel u(h), w(h)) liegen nur teilweise im Hauptbaum (`Kprime`, `subP1`, `Jspace`). |
| `Fintype.card (OmegaT alg) ≤ 12` | K3 Rahmenbrücke und K4 Satz 1 bei m = 11 | wie bei `OpenA10`: g = d = 0 ⇒ \|Ω\| = m + 1 im bewegten Rahmen und die Rückübertragung auf das binäre Verfahren (übernommen von Astra und ChatGPT, nicht in Lean); dazu der Ausschluss von E₁₁ |
| `∀ t c, rval alg t c ≠ 0` | (T3) in Satz 1′ | (W3) im straffen Fall |
| (L) für minimale Relationen | Lemma R2 (L) | (T2) und das Quadrikargument |
| `PointS1` | K5 Lemma S, S1; K6 Lemma H, Lemma P, Folgerung P1 | Einschränkungslemma mit R_{F₂}(⟨3,2,k⟩) ≥ 5k für k ≤ 10, also auch R_{F₂}(⟨3,2,10⟩) = 50, das selbst noch an `OpenA10` hängt; bei m = 11 dazu Astras Ausnahmefall r = (9,6,6) mit e_c ≤ 1 (übernommen, `codex-astra-a11-a12-f2.md` §3–4) |
| zwei verschiedene nichtleere Relationen | K7 Lemma R1 (b ≥ 2) | (T1) und Punktdirektheit |

Ein mathematisches Hindernis habe ich nicht gefunden. Grund des Abbruchs: Aufwand. Die E₁₁-Kette und K3–K7 sind je mehrere Sitzungen (Fables Schätzung §10: E₁₁ ist der teuerste Posten).

## Anhang: Gegenprobe zum Achterfall (Python 3, Standardbibliothek)

Nachgerechnet; Laufzeit etwa eine Minute. Die Kodierung der Punkte als Bitvektoren 1–7 entspricht `A10Fano.lean`.

```python
import itertools, collections
pts = range(1, 8)
lines = sorted({tuple(sorted((a, b, a ^ b))) for a in pts for b in pts if a < b})
frames = [(li, p) for li, L in enumerate(lines) for p in itertools.permutations(L)]
byline = collections.defaultdict(list)
for i, (li, p) in enumerate(frames):
    byline[li].append(i)

def analyze(T):
    groups = collections.defaultdict(list)
    for k, f in enumerate(T):
        for c in range(3):
            groups[(frames[f][1][c], c)].append(k)
    if any(len(v) == 1 for v in groups.values()):
        return None                      # (G) fails
    pairs = {tuple(v) for v in groups.values() if len(v) == 2}
    tri = any((a, b) in pairs and (a, c) in pairs and (b, c) in pairs
              for a, b, c in itertools.combinations(range(len(T)), 3))
    return len(groups), tri

# line patterns up to collineation (canonical representatives)
pats = [(1, 1, 1, 1, 1, 1, 2), (0, 1, 1, 1, 1, 1, 3), (0, 1, 1, 1, 1, 2, 2), (0, 1, 1, 1, 2, 1, 2)]
for mv in pats:
    per = [list(itertools.combinations_with_replacement(byline[li], k)) if k else [()]
           for li, k in enumerate(mv)]
    cnt = collections.Counter()
    for combo in itertools.product(*per):
        r = analyze([f for part in combo for f in part])
        cnt['G-fail' if r is None else r] += 1
    print(mv, dict(cnt))
```

Ausgabe (gekürzt auf die Zählungen): Muster (1,1,1,1,1,1,2): 979 776 ohne (G). Muster (0,1,1,1,1,1,3): 435 444 ohne (G), 12 mit γ = 9 und Dreieck. Muster (0,1,1,1,1,2,2): 571 062 ohne (G), mit (G) 36 mit γ = 9 (alle mit Dreieck), 120 mit γ = 10, 186 mit γ = 11, 132 mit γ = 12. Muster (0,1,1,1,2,1,2): 571 524 ohne (G), 12 mit γ = 9 und Dreieck. Die vier Muster sind die Bahnen der 154 Vielfachheitsvektoren (Summe 8, mindestens sechs Geraden) unter den 168 Kollineationen; diese Bahnzerlegung habe ich ebenfalls in Python bestimmt.

## Gelesen

`CLAUDE.md`; `versuche/` nach Titel, ganz `V-A10-LEAN-f2-restprofile.md` und `V-A10-LEAN-a10.md`; der Auftrag; `erkundung/char2-allgemein/opus-lean-a10.md`; `erkundung/a10-a12/codex-astra-a11-a12-f2.md`; `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` (§§1–6); `erkundung/a10-a12/fable-beweisarchitektur.md` (§§4–7, §9.2); die Lean-Dateien der Pakete `paket-f2-rest`, `paket-kubik` (Teil), `paket-a10`; `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py`. Die Gegenlesungen (Helium, #1720, #1733) und `codex-astra-e11-c12-f2.md`, `codex-astra-e11-u2-luecke.md` habe ich nicht gelesen; die E₁₁-Kette habe ich nicht formalisiert.

## Offenlegung

Aus dem Projektgedächtnis ist mir nichts eingeblendet worden. Ich habe keine Prüfurteile oder Befunde dorthin geschrieben.
