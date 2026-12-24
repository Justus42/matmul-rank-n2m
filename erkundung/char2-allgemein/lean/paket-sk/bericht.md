Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-sk: SK (Frobenius–Koszul) in Lean

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-lean-sk.md`, dort Auftrag L-E aus `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6, also der alte Auftrag L3 aus `erkundung/lean-machbarkeit/opus-f2-lean-plan.md` §5.
- **Autor:** Claude-Code-Sitzung im Auftrag opus-lean-sk.
- **Lesestand:** `main` bei `b8fa516` (Merge von #2049). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Eingeführt wurde sie in `d6afdc0`.
- **Lieferung:**
  - `erkundung/char2-allgemein/lean/paket-sk/SKBound.lean` (Lean-Datei, 335 Zeilen);
  - `erkundung/char2-allgemein/lean/paket-sk/paket-sk-module.txt` (Bauliste);
  - diese Datei.
- **Belegarten:** [L] in Lean ohne `sorry` gebaut (lokal, siehe „Bau“); [H] hier von Hand hergeleitet; [N] nachgerechnet; [Ü] übernommen, mit Quelle.

## Kurzfassung

1. Die Ungleichung **2g ≤ d + e** steht als Lean-Satz `sk_bound`, für jede Breite m und jede Länge r. Die Voraussetzungen sind Charakteristik 2, ein binärer Rahmen und ein bewegter Rahmen (`Moves`) [L].
2. Auch die genauere Fassung der Prosa steht in Lean, `sk_sandwich`: **3m ≤ dim S·P₁ ≤ 3m + d + e − 2g** [L].
3. Die verkürzten Restlisten stehen für m = 13, 14 und 15 [L]:
   - `binary_rest_profile_sk_thirteen` mit 13.1, 13.2, 13.3;
   - `binary_rest_profile_sk_fourteen` mit 14.1, 14.2, 14.3, 14.7, 14.8;
   - `binary_rest_profile_sk_fifteen` mit 15.1, 15.2, 15.3, 15.9, 15.10.
   Gestrichen sind 13.5, 13.7, 14.5, 14.9, 15.6, 15.12 und 15.17.
4. Die obere Schranke gilt über jedem Körper für jedes skalierte Verfahren (`sk_upper`). Sie braucht keine DIM-Identität und nicht s = 0 [L].
5. Gegenüber dem Plan hat `sk_bound` andere Voraussetzungen. `Scaled M` folgt aus `Moves`, `FiberProp M` wird nicht gebraucht. Neu ist `hTwo : (2 : RatFunc k) = 0`, denn ohne Charakteristik 2 gibt es Lemma F nicht (§2).
6. Abbruch: keiner. Deshalb gibt es keinen Eintrag unter `versuche/`.

## 1. Endsätze

Alle Sätze stehen im Namensraum `YangBounds.Slope.Binary`.

**Allgemein, über jedem Körper `F`** (M ein Verfahren für ⟨3,2,m⟩ der Länge r):

```lean
theorem sk_upper (hs : Scaled M) :
    (finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) : ℤ) ≤
      3 * (m : ℤ) + d M + e M - 2 * g M

theorem sk_lower_of_witness (hs : Scaled M) (hw : FrobWitness M) :
    3 * m ≤ finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M)))
```

**Binärer Rahmen** (`alg` über `k`, `M` über `RatFunc k`):

```lean
theorem sk_sandwich (hTwo : (2 : RatFunc k) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    3 * (m : ℤ) ≤ (finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) : ℤ) ∧
      (finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) : ℤ) ≤
        3 * (m : ℤ) + d M + e M - 2 * g M

theorem sk_bound (hTwo : (2 : RatFunc k) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    2 * g M ≤ d M + e M
```

**Restlisten.**
- `restProfilesSK m := (restProfiles m).filter (2g ≤ d + e)`.
- `binary_rest_profile_sk` ist `binary_rest_profile` aus `paket-f2-rest` mit Schluss `∈ restProfilesSK m`. Es gilt für 10 ≤ m ≤ 15 und r + 1 = 5m.
- `binary_rest_profile_sk_thirteen`, `_fourteen`, `_fifteen` geben dieselbe Aussage mit ausgeschriebener Liste, in der Form von `binary_rest_profile_thirteen` usw. Die Listen:

| m | Liste in Lean, Tupel (v, g, d, e, h\*, n, s) | Dots Zeilen |
|---|---|---|
| 13 | (3,0,0,0,5,3,0), (4,0,0,1,2,4,0), (4,0,1,0,2,4,0) | 13.1, 13.2, 13.3 |
| 14 | (3,0,0,0,6,3,0), (4,0,0,1,3,4,0), (4,0,1,0,3,4,0), (5,0,1,1,0,5,0), (5,0,2,0,0,5,0) | 14.1, 14.2, 14.3, 14.7, 14.8 |
| 15 | (3,0,0,0,7,3,0), (4,0,0,1,4,4,0), (4,0,1,0,4,4,0), (5,0,1,1,1,5,0), (5,0,2,0,1,5,0) | 15.1, 15.2, 15.3, 15.9, 15.10 |

**Wächter und Register.**
- `sk_removed_thirteen`, `_fourteen`, `_fifteen` [L]: Jede gestrichene Zeile liegt in `restProfiles m` und hat d + e < 2g.
- `restProfilesSK_ten`, `_eleven`, `_twelve` [L]: Bei m = 10, 11 und 12 streicht SK nichts. Das deckt sich mit dem alten Plan §1.1: „SK ist für die 60 also unnötig“.
- Die Zeilennamen der gestrichenen Profile habe ich über die Zahlen der Prosa-Tafel (§2 dort) zugeordnet [N, von Hand]. Mit 3m gegen 3m + d + e − 2g ergibt sich:

| Zeile | Tupel | 3m | 3m + d + e − 2g | Prosa |
|---|---|---:|---:|---|
| 13.5 | (4,1,0,0,3,4,0) | 39 | 37 | 39 > 37 |
| 13.7 | (5,1,1,0,0,5,0) | 39 | 38 | 39 > 38 |
| 14.5 | (4,1,0,0,4,4,0) | 42 | 40 | 42 > 40 |
| 14.9 | (5,1,1,0,1,5,0) | 42 | 41 | 42 > 41 |
| 15.6 | (4,1,0,0,5,4,0) | 45 | 43 | 45 > 43 |
| 15.12 | (5,1,1,0,2,5,0) | 45 | 44 | 45 > 44 |
| 15.17 | (6,2,1,0,0,6,0) | 45 | 42 | 45 > 42 |

Alle sieben Werte stimmen mit der Prosa überein.

## 2. Weg und Abgleich mit der Prosa

Die Prosa ist `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §1–§2 [Ü]. Bezeichnungen: a = `aVec M` mit a₀ = 1, J = `Jspace M`, S = J·P₁ = `subP1 M J`, S·P₁ = J·P₂, H = f₀(N).

**Obere Schranke** (`sk_upper`) [L, H].
- Baustein ist `MovingFrame.koszul_bound` aus `paket-e11/MovingSpaces.lean`: dim J·P₂ + 3 dim J ≤ 3 dim J·P₁ + dim H bei a₀ = 1. Das ist die obere Schranke der Prosa vor dem Einsetzen der DIM-Identitäten.
- Für die Brücke zum Hauptbaum habe ich zwei kurze Sätze aufgenommen: `subP1_eq_mulP1` (subP1 M X = mulP1 a X) und `f0N_eq_Hsp` (S8.f0N M = Hsp a J). Es sind Abschriften von `E11Bridge.subP1_eq` und `E11Bridge.hsp_eq`/`f0N_eq` aus `paket-e11-bruecke`. Ich habe sie abgeschrieben statt importiert, weil `paket-e11-bruecke` über `E11Cubic` und `M11Reduce` viel nachzieht.
- Dann geht es ohne DIM-Identität. Eingesetzt werden nur die Definitionen g = dim K′ − dim S, d = dim K″ − dim K′ − dim J³₀ und e = 3 dim K′ − 3m + n − dim K″, dazu dim J³₀ + dim S = 3m (`syzygy_dimension`). Damit ist

  d + e − 2g = 3 dim S + n − 6m,

  also 3m + d + e − 2g = 3 dim S + n − 3m. Die rechte Seite ist genau die Schranke aus `koszul_bound` mit dim J = m. `decomp_finrank_Kprime` steht im Beweis als Hypothese, wird aber nicht gebraucht, weil sich dim K′ und dim K″ wegheben. Den Rest erledigt `omega`.
- Das ist etwas allgemeiner als die Prosa. Dort werden die DIM-Identitäten bei s = 0 eingesetzt (n = 3k + g + d + e, dim S = 2m − k − g, ρ = m + k + g). Lean braucht weder s = 0 noch Binarität, nur `Scaled M`.

**Untere Schranke** (`sk_lower_of_witness`) [L, H].
- Prosa: aᵢJ ⊆ S, also aᵢ²J ⊆ S·P₁, und nach Lemma F ist J ⊕ a₁²J ⊕ a₂²J direkt.
- In Lean ist `jDiag : (Fin 3 → J) →ₗ V`, (j₀, j₁, j₂) ↦ j₀ + a₁²j₁ + a₂²j₂. Die Abbildung ist injektiv nach `diag_injective` (`paket-lemma-f/BinaryLemmaF.lean`), mit `exists_jv` wie in `DH_eq_bot`. Ihr Bild liegt in mulP1 a (mulP1 a J) (`range_jDiag_le`). Daraus folgt 3m = dim J³ ≤ dim S·P₁.
- Die Frobenius-Eingabe `FrobWitness M` kommt aus `frobWitness_of_moves` (`paket-lemma-f/BinaryFrameBridge.lean`) und braucht Charakteristik 2, `BinaryFrame alg` und `Moves alg M`. Das deckt sich mit der Prosa: „Es genügt Binarität der ursprünglichen linken Faktoren“. Weder Fehlerfreiheit noch g = 0 werden gebraucht, wie dort vermerkt.

**Voraussetzungen von `sk_bound`, mit dem Plan verglichen** [H].
- Plan: `(hb : BinaryFrame alg) (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)`.
- Lean: `(hTwo : (2 : RatFunc k) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)`.
- `Scaled M` folgt aus `Brent.scaled_of_moves'`. `FiberProp M` wird nicht gebraucht. `hTwo` ist nötig, weil `frobWitness_of_moves` es verlangt. Der Plan hatte es nicht ausgeschrieben.
- `binary_rest_profile_sk` hat dieselben Voraussetzungen wie `binary_rest_profile`, nämlich `(2 : K) = 0` und `BinaryCoeffs alg0`. Dort wird `hTwo` mit `two_eq_zero_ratFunc` zweimal gehoben.

**Nicht formalisiert** [H]:
- die Deutung der Differenz dim S·P₁ − 3m als Dimension der formalen Grad-zwei-Relationen von J modulo der aus Grad eins erzeugten (Prosa §1, letzter Absatz). In Lean steht nur die Zahl, nicht die Relationsdeutung.
- der Gleichheitsfall d + e = 2g (Frobenius-Quadrate spannen S·P₁);
- §3 und §4 der Prosa (Fenstertest, 74er). Sie gehören nicht zum Auftrag.

## 3. Was SK für 65, 70 und 75 liefert [H]

- **m = 13:** Nach SK bleiben 13.1, 13.2, 13.3 (g = 0 in allen drei). Das ist der Eingang des Baums in `opus-f2-lean-plan-zwei.md` §1.2. Die Zeile „13.5, 13.7 (g = 1) ── SK ── fällt“ steht damit in Lean.
- **m = 14, 15:** Die Listen stehen, wie im Plan erbeten, „wenn die Zeit reicht“.
- **m ≤ 12:** keine Wirkung (`restProfilesSK_twelve`).
- Der Satz `sk_bound` ist nicht an m ≤ 15 gebunden. Er gilt für jedes binäre Verfahren in Charakteristik 2 und taugt damit auch für S4 (g = 0 bei k = 1) und für die Theta-Karte, falls diese Pakete ihn brauchen.

## 4. Bau

Gebaut wie in `.github/workflows/erkundung-pakete.yml` beschrieben, ohne Workflow-Datei:
- Die sieben Dateien der Bauliste wurden nach `lean/YangBounds/` des eigenen Arbeitsbaums kopiert und nicht committet; `cmp` gegen die Quelle ergab keine Abweichung.
- Danach liefen `lake exe cache get` und je Modul `lake build YangBounds.<Name>`, in Bauordnung.
- Werkzeuge: Lean 4.36.0 (`lean-toolchain`), Mathlib laut `lake-manifest.json`.
- Den Installer `elan-init.sh` blockte das Netz (release.lean-lang.org). Deshalb habe ich elan und den Lean-Werkzeugsatz v4.36.0 von den GitHub-Releases geladen und mit `elan toolchain link` eingebunden. Die Version ist dieselbe.

| Modul | Rückgabecode | Zeit |
|---|---:|---:|
| `YangBounds.MovingSpaces` | 0 | 6,3 s |
| `YangBounds.BinaryLemmaF` | 0 | 1,7 s |
| `YangBounds.BinaryFrameBridge` | 0 | 1,9 s |
| `YangBounds.BinaryZeroD` | 0 | 1,9 s |
| `YangBounds.BinaryKubik` | 0 | 1,9 s |
| `YangBounds.BinaryRestProfiles` | 0 | 1,8 s |
| `YangBounds.SKBound` | 0 | 10,6 s (davon 3,0 s für die Datei selbst, frisch übersetzt) |

- Die Abhängigkeiten aus dem Hauptbaum und den sechs vorhandenen Dateien wurden vorher einmal übersetzt: `lake build YangBounds.MovingSpaces YangBounds.BinaryRestProfiles` brauchte 4 min 14 s (Rückgabecode 0). Die Zeiten in der Tafel sind die des zweiten Laufs. Dort wurden die vorhandenen Module wiederverwendet, nur `SKBound` wurde neu übersetzt.
- **Zeilen mit `sorry`:** keine. Das Bauprotokoll enthält keine Meldung „declaration uses 'sorry'“, und die Quelle enthält weder `sorry`, `admit`, `native_decide` noch `axiom`.
- Warnungen in `SKBound.lean`: keine.
- **Ausgabe von `#print axioms`** (am Dateiende):

```
'YangBounds.Slope.Binary.sk_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.sk_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.sk_sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.binary_rest_profile_sk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.binary_rest_profile_sk_thirteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.binary_rest_profile_sk_fourteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.binary_rest_profile_sk_fifteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.sk_removed_thirteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.sk_removed_fourteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.sk_removed_fifteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Binary.restProfilesSK_twelve' does not depend on any axioms
```

**Technische Notizen.**
- Im Namensraum `YangBounds.Slope.Binary` ist `Jspace` mehrdeutig: `Slope.Jspace` ist ein `abbrev` nur über `RatFunc`, daneben gibt es `S4BedingterAusschluss.Jspace`. Die Datei schreibt deshalb überall `S4BedingterAusschluss.Jspace` aus.
- `scaled_of_moves'` liegt in `Slope.Brent` und wird mit `open Brent (scaled_of_moves')` geholt.
- Die Gleichungen `restProfilesSK m = […]` gehen mit `rfl`. `decide` fand in dieser `module`-Datei keine `Decidable`-Instanz für die Listengleichheit; den Grund habe ich nicht untersucht. `rfl` ist eine Kernreduktion, kein `native_decide`.
- Die `decide`-Sätze `sk_removed_*` prüfen je zwei oder drei Listenmitgliedschaften. Das liegt weit unter der Stückregel aus Plan §2.1 (≈ 10⁵ Schritte).

## 5. Bauliste

Die Datei `paket-sk-module.txt` in diesem Ordner, im Format von `erkundung/steigung-150-31/lean/paket-a9-module.txt`:

```
char2-allgemein/lean/paket-e11/MovingSpaces.lean
char2-allgemein/lean/paket-lemma-f/BinaryLemmaF.lean
char2-allgemein/lean/paket-lemma-f/BinaryFrameBridge.lean
char2-allgemein/lean/paket-lemma-f/BinaryZeroD.lean
char2-allgemein/lean/paket-kubik/BinaryKubik.lean
char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean
char2-allgemein/lean/paket-sk/SKBound.lean
```

- Die ersten sechs Zeilen sind unveränderte Dateien vorhandener Pakete, neu ist nur die letzte.
- `SKBound.lean` importiert nur `YangBounds.MovingSpaces` und `YangBounds.BinaryRestProfiles`. Diese ziehen Mathlib und den Hauptbaum nach.
- Keine bestehende Datei wurde geändert, und keine Workflow-Datei wurde angelegt.

## Gelesen

- `CLAUDE.md`; `versuche/` (die Liste, dazu `V-E11L-LEAN-e11-raeume.md` wegen `koszul_bound`)
- `erkundung/lean-machbarkeit/auftrag-opus-lean-sk.md`; `opus-f2-lean-plan-zwei.md` (ganz, vor allem §6); `opus-f2-lean-plan.md` §1.1–1.2, §4.5, §5 (L1–L5)
- `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` (ganz)
- Lean, Paketordner unter `erkundung/char2-allgemein/lean/`:
  - `paket-e11/MovingSpaces.lean` (ganz);
  - `paket-e11-bruecke/E11Bridge.lean` (ganz);
  - `paket-f2-rest/BinaryRestProfiles.lean` (ganz);
  - `paket-lemma-f/BinaryLemmaF.lean` (ganz);
  - `paket-lemma-f/BinaryFrameBridge.lean` (Signaturen, `BinaryFrame`, `frobWitness_of_moves`);
  - `paket-lemma-f/BinaryZeroD.lean` (Kopf, `binary_moving_frame`, `six_n_le_S`);
  - `paket-kubik/BinaryKubik.lean` (Kopf);
  - die Baulisten `paket-f2-rest-module.txt`, `paket-e11-module.txt` und `paket-e11-bruecke-module.txt`.
- Lean im Hauptbaum `lean/YangBounds/`, gezielt:
  - `SlopeDimensions.lean` (Definitionen n, s, v, e, h\*, `koszul_defects_nonneg`);
  - `SlopeErrorSpace.lean` (g, d, `syzygy_dimension`);
  - `S8KppAnwendung.lean` (`f0N`, `finrank_Jspace`), `FamDefs.lean` (`subP1`, `V0`), `K327Defs.lean` (`jv`, `Kpp`, `J30`);
  - `SlopeFifteen.lean` (`scaled_of_moves'`), `SlopeSixteenCharTwoClose.lean` (`diagEval`).
- `.github/workflows/erkundung-pakete.yml` (Kopf), `erkundung/steigung-150-31/lean/paket-a9-module.txt` (Kopf); `lean/lakefile.toml`, `lean/lean-toolchain`
- `PROTOKOLL.md` (Kopf, §§4, 5, 8, 9, 11.1, Stufe 18 in §3); `STATUS.md` (Anfang); `LOG.md` (Ende)

## Offenlegung

- Aus dem Projektgedächtnis wurde nichts eingeblendet.
- Fremdmodelle habe ich nicht befragt, Subagenten nicht vergeben.
- Die kopierten Dateien unter `lean/YangBounds/` sind nicht committet.

## Verbrauch

- Gesamtdauer etwa eine Stunde.
- Rechenblöcke, jeder unter 30 Minuten:
  - Laden von elan, Lean 4.36.0 und dem Mathlib-Cache (etwa 3 min);
  - erster Bau der Abhängigkeiten (4 min 14 s);
  - drei Bauläufe von `SKBound` mit Fehlerbehebung und ein Endlauf aller sieben Module (je unter 1 min).
- Keine Subagenten, keine Fremdmodell-Anfragen.
