Außerhalb der Stufen, ungeprüft, kein Status.

# Kubik-Lemma in Lean und die Länge 83 für binäres ⟨3,2,17⟩

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m17.md`, Auftragsnummer `opus-lean-m17`.

**Lesestand:** `main` bei `5c52ce6340f7513e71072bd53f1bf01535464b9c`, dem ersten Commit mit dem Auftrag. Gearbeitet habe ich am Stand `b7a0293` (Merge von #1808, der diesen Commit enthält). Für `lean/`, `paket-lemma-f/`, den Auftrag und die vier Prosaquellen ist `git diff 5c52ce6 b7a0293` leer.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke, jeder unter 30 Minuten:
1. Toolchain und Mathlib-Cache holen, dann `paket-lemma-f` mit allen Hauptbaum-Abhängigkeiten bauen;
2. das neue Paket bauen, dazu `sorry-check`, `gen-axioms` und `axiom-report`.

**Belegarten.**
- *hergeleitet*: eigener Beweis, in Lean ausgeführt.
- *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe.
- *übernommen (Fundstelle)*: ein Lean-Satz aus dem Hauptbaum oder aus `paket-lemma-f`, den ich benutze und nicht neu geprüft habe.

Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions läuft mit dem Pull Request an.

**Gelesen:**
- `CLAUDE.md`, `PROTOKOLL.md` §5 und §11.1, die Liste unter `versuche/`, darunter `V-KFQ-kubik-lemma-ueber-fq.md` und `V-M17-kopplungszaehlung.md`;
- die Quellen `chatgpt-m17-f2-abschluss.md`, `fable-gegenlesung-m17-abschluss.md` und `opus-kubik-fq.md` (§§1–3);
- `antigravity-gegenlesung-m17-eingaenge.md` habe ich nur überflogen, weil der kurze Weg (§3) keinen ihrer Rahmen-Eingänge außer `binary_moving_frame` braucht;
- mein Paket `paket-lemma-f/` mit dem Bericht `opus-lean-lemma-f.md`;
- im Hauptbaum `SlopeBrentImage.lean` (`first_budget`), `SlopeFifteen.lean` (`Isp`, `finrank_HP1_le`, `cube_mul_mem_J`), `K327Defs.lean`, `FamDefs.lean`, `SlopeDimensions.lean`, `R328Defs.lean`, `Basic.lean`.

## Kurzantwort

1. **Ziel 1 steht, in der starken Form** (hergeleitet). Der Lean-Satz `binary_kubik` lautet 3s − w + q_Y ≤ g + 2d. Er gilt für jeden binären Rahmen in Charakteristik 2 im bewegten Rahmen. Die schwache Form 2s ≤ g + 2d ist `binary_kubik_weak`.
   - **Der Weg ist nicht der über die Fano-Kubiken.** Lemma F aus `paket-lemma-f` gibt dort schon V₀ = ⊥ (`binary_V0_eq_bot`). Also ist s = 0, und wegen I ⊆ V₀ auch w = 0. Die linke Seite 3s − w ist null.
   - Die rechte Hälfte u_S + q_Y ≤ g + 2d ist `first_budget` aus dem Hauptbaum (übernommen).
   - Im binären bewegten Rahmen ist das Kubik-Lemma also eine Folgerung aus Lemma F. Die Kubik-Mechanik selbst (Identität (1), W P₃ ⊆ S, Rang 3s − w über Θ) habe ich nicht formalisiert. Für dieses Ziel wird sie nicht gebraucht (§5).
2. **Ziel 2 steht** (hergeleitet).
   - `binary_seventeen_length`: Über jedem Körper mit 2 = 0 hat jedes Verfahren für ⟨3,2,17⟩ mit binären α-Koeffizienten mindestens Länge 84.
   - `binary_seventeen_rank_zmod_two`: `84 ≤ tensorRank (ZMod 2) 3 2 17`.
   - Der Beweis hat dieselbe Struktur wie `binary_eighteen_length`. Er braucht das Kubik-Lemma nicht, nur s = 0 und `six_n_le_S` (§3).
3. **Nebenergebnis** (hergeleitet): `binary_slope`. Für jedes m und jedes binäre Verfahren in Charakteristik 2 gilt 39m ≤ 8r. Das ist Fables vermutete binäre Steigung 39/8 (`fable-gegenlesung-m17-abschluss.md` §7.1). Sie folgt hier aus s = 0 und DIM2 allein.
4. **Abgleich-Notiz** zu beiden Paketen in §6.

## 1. Paket und Build

| Datei | Inhalt |
|---|---|
| `lean/paket-kubik/BinaryKubik.lean` | `binary_s_eq_zero`, `binary_w_eq_zero`, `binary_kubik_uS`, `binary_kubik`, `binary_kubik_weak`, `binary_slope` |
| `lean/paket-kubik/BinarySeventeen.lean` | `no_binary_seventeen_profile` (privat), `binary_seventeen_length`, `binary_seventeen_rank_zmod_two` |

Alle Pfade liegen unter `erkundung/char2-allgemein/`.

- **Modulliste:** `erkundung/char2-allgemein/lean/paket-kubik-module.txt`, in Bauordnung. Sie führt zuerst die drei unveränderten Dateien aus `paket-lemma-f/` auf, dann die zwei neuen.
- **Workflow:** In `.github/workflows/erkundung-n2n.yml` ist genau ein Matrixeintrag dazugekommen: `paket-kubik` mit `listdir: char2-allgemein/lean`. Dazu kommen die zwei Pfade `paket-kubik-module.txt` und `paket-kubik/**`, je einmal unter `pull_request` und unter `push`. Sonst ist nichts geändert, auch der Kopfkommentar nicht.
- **Unter `lean/` und in `paket-lemma-f/`** ist nichts geändert. Die Dateien lagen nur für den Build in `lean/YangBounds/` und wurden danach entfernt. `git status` ist für `lean/` sauber.

**Build-Ergebnis** (lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`). Ich habe die Schritte des Workflows mit `.github/scripts/erkundung_pakete.py` nachgestellt: `stage`, dann `lake build` der fünf Module, dann `sorry-check`, `gen-axioms` und `axiom-report`.
- `Build completed successfully (5429 jobs)`;
- `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=62|nonstandard=0`;
- keine Warnungen in den fünf Modulen.

Maßgeblich ist der Lauf in Actions (Protokoll §5.1).

**Hinweis zur Umgebung:** `release.lean-lang.org` ist in dieser Sitzung gesperrt. Die Toolchain habe ich deshalb von den GitHub-Releases geholt (`lean-4.36.0-linux.tar.zst`) und mit `elan toolchain link` eingebunden. Am Repo ändert das nichts.

Prüfsummen (sha256) der gebauten Fassung:
- `paket-kubik/BinaryKubik.lean`: `b7ed88625fdcb4a0da3bcc61bd6fdff7389f4d33516c6ba44cbbcc01f85fcba3`
- `paket-kubik/BinarySeventeen.lean`: `ec1476812df99663c30000646f912a3ef5a728e098e1670be354f1cc65992203`
- `paket-kubik-module.txt`: `fe3aafefd707c9ca4596b4a76da92d2b1c079591728b3eff63cdd1e20838df39`
- `paket-lemma-f/` unverändert, mit denselben Summen wie in `opus-lean-lemma-f.md` §1.

## 2. Achsenliste und Sätze im Wortlaut

`#print axioms` (über `gen-axioms`) gibt für jeden der 62 Sätze der fünf Module nur Teilmengen von {`propext`, `Classical.choice`, `Quot.sound`}. Für die acht Sätze unten lautet die Ausgabe wörtlich `[propext, Classical.choice, Quot.sound]`.

Namensraum `YangBounds.Slope.Binary`, `F` steht für `RatFunc k`. Gemeinsame Variablen: `alg : BilinearAlgorithm k 3 2 m r`, `M : BilinearAlgorithm (RatFunc k) 3 2 m r`.

```lean
theorem binary_s_eq_zero (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    s M = 0
theorem binary_w_eq_zero (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    finrank F (Isp M) = 0
theorem binary_kubik_uS (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    3 * s M - (finrank F (Isp M) : ℤ) ≤ (uS M : ℤ)
theorem binary_kubik (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    3 * s M - (finrank F (Isp M) : ℤ) + qY M ≤ g M + 2 * d M
theorem binary_kubik_weak (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    2 * s M ≤ g M + 2 * d M
theorem binary_slope {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) : 39 * m ≤ 8 * r
theorem binary_seventeen_length {K : Type u} [Field K] (hTwo : (2 : K) = 0) {r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 17 r) (hbin : BinaryCoeffs alg0) : 84 ≤ r
theorem binary_seventeen_rank_zmod_two : 84 ≤ YangBounds.tensorRank (ZMod 2) 3 2 17
```

Die Bezeichner im Hauptbaum:
- `s M = dim V₀` mit V₀ = W = {h ∈ H : a₁h, a₂h ∈ H} (`SlopeDimensions.lean`, `FamDefs.lean`);
- `Isp M` = I = {h ∈ V₀ : a₁h, a₂h ∈ V₀} (`SlopeFifteen.lean`), also w = `finrank F (Isp M)`;
- `uS M = dim(S ∩ U)` mit S = J P₁ und U = K′ ∩ F^Ω (`SlopePairSpace.lean`, `R328Defs.lean`);
- `qY M` (`SlopeQuadratic.lean`), `g M`, `d M` (`SlopeErrorSpace.lean`).

Das sind dieselben Größen wie bei Dot und Fable (Fable §2 hat die Definitionen gegen `chatgpt-restprofile-9-11.md` §0 abgeglichen).

## 3. Der Weg zu Länge 84 bei m = 17

**`binary_seventeen_length`** (hergeleitet; Struktur von `binary_eighteen_length` nachgebaut).

Übernommene Sätze:
- *Rahmen:* `binary_moving_frame` (`paket-lemma-f`, `BinaryZeroD.lean`). Er gibt r′ ≤ r und einen bewegten Rahmen M mit `Moves`, `Scaled` und `FiberProp`, dazu `BinaryFrame alg`.
- *Yangs Schranke:* `YangN3.yang_theorem_one_proof` über K(x)(z), mit `ceil_bound_iff` und `tensorRank_le`. Sie gibt 24·17 + 2 = 410 ≤ 5r′. Mit r′ ≤ r ≤ 83 bleibt r′ ∈ {82, 83}, also x = 5r′ − 408 ∈ {2, 7}.
- *s = 0:* `binary_s_eq_zero` (hergeleitet aus `binary_V0_eq_bot`, übernommen aus `paket-lemma-f`).
- *Dimensionen:* `slope_dimension_identities` (DIM1, DIM2) und `koszul_defects_nonneg` aus dem Hauptbaum. Dazu `decomp_finrank_Kprime` (dim K′ + 3m = r′) und die Definition g = dim K′ − dim S.
- *Bei d = 0:* `six_n_le_S` (6n ≤ dim S, `paket-lemma-f`) mit dem Zeugen aus `frobWitness_of_moves`.

Die Arithmetik steht im privaten Lemma `no_binary_seventeen_profile` und wird mit `omega` geschlossen (hergeleitet):
- **x = 2:** DIM2 mit s = 0 gibt 0 = 51 − 16 + 10g + 15d + 15e + 5h* ≥ 35. Das ist unmöglich.
- **x = 7:** DIM2 gibt 5 = 10g + 15d + 15e + 5h*, also g = d = e = 0 und h* = 1. DIM1 gibt 7 = v + 1, also v = n = 6. Das ist das A-Profil (6,0,0,0,1,6,0) aus Fable §4.
- Bei d = 0 verlangt `six_n_le_S` 36 = 6n ≤ dim S = r′ − 51 − g = 32. Das ist falsch.

**Unterschiede zu den Prosaquellen.**
- Dot schließt die Profile M17a, M17b und M17c (s = 2, 3, 4) mit dem Kubik-Lemma aus. Fable verkürzt auf das A-Profil und schließt es über 3n ≤ m aus.
- Hier fallen alle Profile mit s > 0 schon durch Lemma F. Das A-Profil fällt an `six_n_le_S`, nicht an 3n ≤ m.
- Die Eingänge 4 und 5 aus Fables Liste in §4 (q ≤ g + d in Prosa, die ε- und σ-Budgets) und Opus' Profilfilter werden also nicht gebraucht. Das Kubik-Lemma wird auch nicht gebraucht.
- Wie bei m = 18 braucht der Beweis B-040 nicht. Den Fall r′ = 82 schließt der Beweis selbst aus, r′ ≤ 81 schließt Yangs Schranke aus.

**`binary_seventeen_rank_zmod_two`** (hergeleitet): `tensorRank_attained` über `ZMod 2`, `binaryCoeffs_zmod_two` und `(2 : ZMod 2) = 0` per `decide`.

**Übernommen, nicht in Lean nachgesehen:** die Obergrenze R ≤ 5m − ⌊m/16⌋ = 84 (B-043, `upper_floor16`), die in `stand.yml` als geprüft steht. Zusammen mit `binary_seventeen_rank_zmod_two` gäbe sie R_{F₂}(⟨3,2,17⟩) = 84. Das Paket enthält nur die untere Schranke.

**`binary_slope`** (hergeleitet): Mit s = 0 gibt DIM2 die Gleichung 8x = 3m + 10g + 15d + 15e + 5h* ≥ 3m. Mit x = 5r′ − 24m folgt daraus 39m ≤ 8r′ ≤ 8r. Probe: Bei m = 17 gibt das nur r ≥ 83, bei m = 18 nur r ≥ 88. Der Satz allein schließt also weder Länge 83 noch Länge 88 aus. Das passt zu den Profilrechnungen oben.

## 4. Zuordnung zu den Prosaschritten

| Prosaschritt | Lean | Beleg |
|---|---|---|
| Dot §2, Fable §§1–3: 3s − w ≤ u_S über die Fano-Kubiken | `binary_kubik_uS`, aber über s = w = 0 (Lemma F), nicht über die Kubiken | hergeleitet |
| Dot (2), rechte Hälfte: u_S ≤ d + q ≤ g + 2d; Opus `opus-kubik-fq.md` §3.4: u_S + q_Y ≤ g + 2d | `first_budget` (`SlopeBrentImage.lean`) | übernommen |
| Dot §3: I ⊆ W gibt 3s − w ≥ 2s | `Isp_le_V0` in `binary_kubik_weak` | übernommen (Hauptbaum), hergeleitet (Folgerung) |
| Dot §3: M17a, M17b, M17c fallen (4 ≤ 2, 6 ≤ 2, 8 ≤ 3) | gegenstandslos: s = 0 schließt jedes Profil mit s > 0 aus | hergeleitet |
| Fable §4: bei (17, 83) bleibt nur das A-Profil | `no_binary_seventeen_profile`, Fall x = 7 | hergeleitet |
| Fable §4: das A-Profil fällt an 3n ≤ m | ersetzt durch `six_n_le_S` (36 ≤ 32 falsch) | hergeleitet, `six_n_le_S` übernommen |
| Fable §4: r ≤ 82 übersteht keinen Filter | Fall x = 2 (DIM2 mit s = 0) und Yangs Schranke | hergeleitet |
| Fable §7.1: 8R ≥ 39m (vermutet) | `binary_slope` | hergeleitet |
| Rahmen-Eingänge (Helium-Gegenlesung) | `binary_moving_frame` | übernommen (`paket-lemma-f`) |

## 5. Was nicht formalisiert ist, und warum

- **Die Kubik-Mechanik.** Das sind die Identität F_ij(α + τβ) = τ(1 + τ)(α × β)_k, die Einbettung W P₃ ⊆ S ∩ F^Ω und der Rang 3s − w über die Injektivität von Θ.
  - Im binären bewegten Rahmen ist W = V₀ = 0 nach Lemma F. Ein Beweis über die Kubiken bewiese dort 0 ≤ u_S.
  - Für Ziel 2 bringt sie nichts. Auch Fables kürzester Weg landet beim A-Profil mit s = 0, wo das Lemma nichts sagt, und das fällt an `six_n_le_S`. Das stützt sich seinerseits auf Lemma F (`DH_eq_bot`).
  - Eine Formalisierung der Mechanik hätte nur Sinn als Schablone für das F_q-Gegenstück (Moore-Formen auf I, `opus-kubik-fq.md` §3.4). Dort gibt es kein Lemma F. Das war nicht Teil des Auftrags.
  - Werkzeuge dafür liegen im Hauptbaum bereit: `cubeWeight`, `cube_mul_mem_J`, `quad_mul_mem_J`, `delta`, `finrank_HP1_le` (Kern von δ auf V₀³ ↪ I) und `decomp_W_Theta_eq_zero` (Θ injektiv auf J³).
- **Folgerung für die Prosa** (hergeleitet): Die Profile M17a, M17b und M17c haben s ≥ 2. Für binäre linke Faktoren in Charakteristik 2 sind sie schon nach Lemma F leer. Der Abschluss bei m = 17 hängt also an Lemma F und `six_n_le_S`, nicht am Kubik-Lemma. Das Kubik-Lemma bleibt richtig, ist im binären Fall aber schwächer als Lemma F.
- **Kein Eintrag in `versuche/`.** Ziel 1 ist ohne Abbruch erreicht, kein Ansatz ist gescheitert.
- **Aussagen-Abgleich nach §5.1** steht aus. Die Notiz in §6 ersetzt ihn nicht.

## 6. Abgleich-Notiz (gewöhnliche Sprache)

### Die drei Definitionen

- **`BilinearAlgorithm K n l m r`** (`lean/YangBounds/Basic.lean`). Ein Rechenverfahren der Länge r für das Produkt einer n×l-Matrix A mit einer l×m-Matrix B über dem Körper K. Es besteht aus r Linearformen α_t auf den A-Matrizen, r Linearformen β_t auf den B-Matrizen und r festen n×m-Matrizen C_t. Für alle A und B muss A·B = Σ_t α_t(A)·β_t(B)·C_t gelten. Mit (n, l, m) = (3, 2, m) ist das das Format ⟨3,2,m⟩.
- **`tensorRank K n l m`** (`Basic.lean`). Die kleinste Länge r, für die es ein solches Verfahren über K gibt, also der bilineare Rang (Tensorrang) von ⟨n,l,m⟩ über K. Eine untere Schranke `c ≤ tensorRank` heißt: Jedes Verfahren hat mindestens Länge c (`le_tensorRank_iff`).
- **`BinaryCoeffs A`** (`paket-lemma-f/BinaryFrameBridge.lean`). Jeder Koeffizient α_t(e_ab) der linken Formen in der Standardbasis erfüllt c² = c, ist also 0 oder 1. Die β_t und die C_t sind beliebig. Über `ZMod 2` gilt die Bedingung für jedes Verfahren (`binaryCoeffs_zmod_two`).
- *Hilfsbegriffe:* **`BinaryFrame`** ist die Gestalt eines Rahmens nach gemeinsamen Basiswechseln S, T und Stellenskalaren aus binären Koeffizienten. **`Moves alg M`** sagt, dass M der bewegte Rahmen zu `alg` ist. **`Scaled M`** heißt α_t(e₀₀) = 1 an jeder Stelle.

### Endsätze von `paket-lemma-f`

| Satz | In gewöhnlicher Sprache |
|---|---|
| `binary_eighteen_length` | Über jedem Körper der Charakteristik 2 braucht jedes Verfahren für 3×2 mal 2×18, dessen linke Formen nur Koeffizienten 0 und 1 haben, mindestens 89 Multiplikationen. |
| `binary_eighteen_rank_zmod_two` | Über F₂ ist der bilineare Rang von ⟨3,2,18⟩ mindestens 89. |
| `binary_moving_frame` | Aus einem solchen binären Verfahren der Länge r baut man einen bewegten Rahmen M der Länge r′ ≤ r, der skaliert ist und die Faser-Eigenschaft hat, mit D_H = 0 und V₀ = 0. |
| `six_n_le_S` | Ist im bewegten Rahmen der Defekt d null und gibt es einen Frobenius-Zeugen, so ist dim S mindestens 6n. |
| `binary_V0_eq_bot`, `binary_DH_eq_bot` | Im bewegten Rahmen eines binären Verfahrens in Charakteristik 2 sind V₀ und D_H null (Lemma F). |

### Endsätze von `paket-kubik`

| Satz | In gewöhnlicher Sprache |
|---|---|
| `binary_kubik` | Im bewegten Rahmen eines binären Verfahrens in Charakteristik 2 gilt 3·dim W − dim I + q_Y ≤ g + 2d (Kubik-Lemma, starke Form). |
| `binary_kubik_weak` | Ebenda gilt 2·dim W ≤ g + 2d (schwache Form). |
| `binary_kubik_uS` | Ebenda ist 3·dim W − dim I höchstens dim(S ∩ U). |
| `binary_s_eq_zero`, `binary_w_eq_zero` | Ebenda sind W und I null. |
| `binary_slope` | Über jedem Körper der Charakteristik 2 hat jedes Verfahren für ⟨3,2,m⟩ mit linken Koeffizienten 0 und 1 eine Länge r mit 8r ≥ 39m. |
| `binary_seventeen_length` | Über jedem Körper der Charakteristik 2 braucht jedes Verfahren für 3×2 mal 2×17 mit linken Koeffizienten 0 und 1 mindestens 84 Multiplikationen. |
| `binary_seventeen_rank_zmod_two` | Über F₂ ist der bilineare Rang von ⟨3,2,17⟩ mindestens 84. |

**Worauf ein Abgleich achten sollte:**
- Die Sätze über beliebige Körper mit 2 = 0 verlangen Binarität nur von den α-Koeffizienten in der Standardbasis. Über F₂ ist das keine Einschränkung.
- `tensorRank (ZMod 2) 3 2 17` ist der Rang des Formats 3×2 mal 2×17 über F₂ (`ZMod 2` ist der Körper mit zwei Elementen).
- Die Rahmensätze sprechen über M, nicht über das Ausgangsverfahren. Die Brücke ist `binary_moving_frame`.
