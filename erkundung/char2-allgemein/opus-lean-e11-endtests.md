Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-endtests: E₁₁, Dots kurze Endtests in Lean

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-endtests`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-endtests.md`.
- **Lesestand:** `93ac8cf` (Merge von Pull Request #1999, „begleitchat-lean-e11-m19“). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Der Auftrag selbst kam mit `14c36a1` in diesen Zweig. Beim Abschluss stand `main` auf `492d74d`. Die Commits seit dem Lesestand berühren keine Datei dieses Auftrags.
- **Verbrauch:** fünf von zwölf Rechenblöcken, jeder unter dreißig Minuten. Der längste Einzellauf dauerte 5 min 46 s (Bau der vorhandenen Bauliste).
  1. Werkzeugkette (Lean 4.36.0 aus den GitHub-Releases, ohne elan), Mathlib-Cache, Bau der vorhandenen Bauliste (22 Module) und von `M11Rest`. Lesen von Dot, Astra §§5–6, `chatgpt-e11-f2-letzter-datensatz.md` und der Rahmenmodule.
  2. Modul `E11EndtestZwei` (Dot §2), dazu eine eigene Nachrechnung von Dots Tabelle in Python.
  3. Modul `E11EndtestDrei` (Dot §3), erster Entwurf. Der endliche Test mit Minorensuche lief im Kernel in die Speichergrenze.
  4. Umbau auf eine Zertifikatstabelle (217 Flächen, 1722 Paare), Beweis von Dots Lemma, Paketlauf wie in Actions.
  5. Satz für τ = X, zweiter Paketlauf, Bericht und Versuchsdatei.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:**
  - *hergeleitet*: von mir, in Lean;
  - *nachgerechnet*: endliche Tatsachen mit `decide` beziehungsweise `decide +kernel` in Lean (kein `native_decide`), Arithmetik mit `ring`, `linear_combination`, `omega`;
  - *übernommen*: aus einem vorhandenen Modul oder aus der Prosa, nicht neu hergeleitet.

  Alle Lean-Sätze unten bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

# Teil 1

## Ergebnis je Schritt

Das Ziel des Auftrags, `R_F₂(⟨3,2,11⟩) ≥ 55` ohne `NoProfile11`, ist **nicht erreicht**. Gebaut sind die beiden Endtests als abstrakte Kernsätze. Der Anschluss an den Algorithmus fehlt bei beiden.

| Schritt | Ergebnis | Lean | Beleg |
|---|---|---|---|
| 1. Astra §5.1 Abs. 2: feste binäre B₁, B₂, T₁ = Pj + fB₁, T₂ = Pj + gB₂ | **steht nicht.** Nicht begonnen. Er hängt an einer Lücke im Rahmen (siehe „Gegenlesung“, Punkt 1). | – | – |
| 2a. Dot §2.2, Beitragsfälle | **steht**, abstrakt | `zero_pattern`, `row_zero_or_full`, in `sec2_core` | hergeleitet, Fallprüfung nachgerechnet (`decide`) |
| 2b. Dot §2.2, Exponentengleichheit (4) aus (3) | **steht**, abstrakt | `counts_of_prod`, `rootMult_lf`, in `sec2_core` | hergeleitet |
| 2c. Dot §2.3, die 27 Zertifikate | **steht** | `dot_table_ok` (Dots Tabelle), `check_ok` (alle 162 Saaten) | nachgerechnet (`decide`) |
| 2d. Rang ≤ 2 gegen die drei Zielvektoren 006, 060, 600 | **steht** | `targets_indep`, `not_targets_of_two`, Schluss in `sec2_core` | hergeleitet |
| 2e. Dot §2.1, Projektion (1) und Zielvektoren (2) am Algorithmus | **steht nicht.** Nicht begonnen; braucht Schritt 1. | – | – |
| 3a. Dot §3.2, Lemma über Rohwerte | **steht** | `sec3_core`, `sec3_aug`, `check3_ok` | hergeleitet; endlicher Teil nachgerechnet (`decide +kernel`) |
| 3b. τ = X erfüllt die Voraussetzung an τ | **steht** | `bpE_X_ne_zero` | hergeleitet |
| 3c. Astra §6 bis zur Momentenabhängigkeit (Annullator F, K = Z^⊥, Paarung mit Z, X-Rang ≤ 2 bei u = 1) | **steht nicht.** Nicht begonnen. | – | – |
| 3d. Multiplizitätsrechnung (höchstens sieben Ω-Stellen) | **steht nicht.** Nicht begonnen. | – | – |
| 3e. Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md` | **steht nicht.** Nicht begonnen. | – | – |
| 4. Endsatz `NoProfile11 (ZMod 2) profileE11`, dann `M11Rest.eleven_rank_of_noE11` | **steht nicht.** | – | – |

Den Abbruch habe ich nicht nach der Blockzahl gewählt. Schritt 1 hängt an einer Voraussetzung, die Dots §2 und Astras §5.1 benutzen, der Lean-Rahmen aber nicht hergibt. Ich habe deshalb erst die Teile gebaut, die davon nicht abhängen.

## Urteil zu Dots §2 und §3

- **Dot §2: trägt mit Korrektur.** Die endliche Rechnung stimmt. Alle 27 Zeugenpaare der Tabelle sind richtig (`dot_table_ok`). Die Aussage gilt sogar für alle 162 Saaten ohne Normierung der Saat auf x = s, y = t (`check_ok`). Die Herleitungen in §2.2 tragen: Die Fälle x = 0, y = 0, x = y, J = 0 geben die Nullzeile, sonst sind alle Labels von null verschieden. Die Exponentengleichheit folgt aus eindeutiger Faktorisierung (`counts_of_prod`). Rang ≤ 2 widerspricht den drei Zielvektoren (`not_targets_of_two`).
  Korrektur: Dot setzt in §2.2 voraus, dass auch die rechten Formen J, B, C' in {s, t, s+t} liegen, also binäre Formen in denselben zwei inneren Variablen wie die linken x, y sind. Das steht dort ohne Herleitung und wird aus Astra §5.1 übernommen („Alle müssen binäre lineare Formen sein“). Im Lean-Rahmen ist es nicht verfügbar (Gegenlesung, Punkt 1). Der Satz `sec2_core` nimmt es deshalb als Voraussetzung.
- **Dot §3: trägt.** Die Aussage von Dots Lemma (§3.2) gilt für alle 42 rohen Rahmen. `sec3_core` liefert sie: Bei X-Rang ≤ 2 und abhängigen Momenten haben alle Rahmen dieselbe Normale, es sind mindestens vier, und je drei haben unabhängige augmentierte Spalten. `sec3_aug` liefert den Fall u = 0. Den Handbeweis über den Grad der primitiven Normale habe ich nicht formalisiert. An seine Stelle tritt eine Prüfung aller 1722 geordneten Rahmenpaare mit einem Minorenzertifikat je Fläche. Dots Zahlen stimmen mit der Prüfung überein: 7 Flächen mit 6 Rahmen und konstanter Normale, 42 mit 4 Rahmen und Momentenrang 4, 168 mit 3 Rahmen und Momentenrang 3. Einen Fehler in Dots §3 habe ich nicht gefunden.

## Gegenlesung nebenbei

1. **Binarität der rechten Formen fehlt im Rahmen (Lücke vor Dot §2 und Astra §5.1).** `BinaryFrame alg` (`paket-lemma-f/BinaryFrameBridge.lean`) hält nur fest, dass die α-Formen binär sind: α_t(X) = ν_t · ℓ_t(S X T) mit binären Koeffizienten von ℓ_t und S, T über dem Grundkörper. Über die β-Formen sagt es nichts. `NoProfile11` quantifiziert über alle `alg` mit `BinaryFrame alg`, also auch über solche mit beliebigen β. Dot §2.2 („J, B, C' liegen in {s, t, s+t}“), Astra §5.1 und `chatgpt-e11-f2-letzter-datensatz.md` §4 („beide ursprünglichen binären rechten Zeilen“) brauchen aber binäre rechte Faktoren. Außerdem müssen deren innere Variablen binär mit den linken zusammenhängen, sonst liegen linke und rechte Labels nicht in derselben Dreiermenge. Dieselbe Lücke nennen schon `opus-lean-m19.md` (Punkt 2), `opus-gegenlesung-m19-abschluss.md` und `chatgpt-f2-architektur.md` als „β-Erweiterung von `BinaryFrame`“. Ich habe sie nicht geschlossen. Dafür wären `BinaryFrame` und die Reduktionskette bis `eleven_rank_of_noE11` mit der β-Information neu zu führen.
2. **Saatnormierung unnötig.** Dot wählt in §2.2 eine Ω-Stelle als Saat und nennt deren x, y dann s, t. In Lean ist die Basis s, t fest (beliebige unabhängige Formen s = s₀ + s₁τ, t = t₀ + t₁τ), und `check_ok` prüft alle 162 möglichen Saaten. Der Basiswechsel entfällt.
3. **Projektion (1) und Zielvektoren (2) nicht nachgebaut.** Dots Begründung der Unabhängigkeit der drei Ziele („Wähle zu den drei unabhängigen rechten Funktionalen jeweils einen dualen …“) und den Satz „Auf Y verschwindet (1) immer“ habe ich nur von Hand nachvollzogen. Die Y-Beiträge verschwinden auch auf den P-Zeilen. Das folgt aus `E11Festigkeit.pi_zero_of_zero`. In Lean steht die Zielbedingung als Voraussetzung `ht` von `sec2_core`.
4. **Dot §3: Primitivität und Grad nicht gebraucht.** Die Lean-Fassung braucht von τ nur, dass kein binäres Polynom ≠ 0 bei τ verschwindet. Kreuzprodukt, primitive Normale und Gradfälle (5), (6) ersetzt eine Prüfung aller Flächen. Dots Handbeweis ist damit nicht gegengelesen im Sinn einer Formalisierung. Seine drei Gradfälle passen aber zu den gezählten Flächen (Grad 0: 7, Grad 1: 42, Grad 2 mit Rahmen: 168).
5. **Astra §6 bleibt Eingang.** Dot übernimmt aus Astra §6, dass die Momentenspalten abhängig sind und bei u = 1 der X-Rang höchstens zwei ist. Das ist in Lean nicht vorhanden. Dasselbe gilt für die Mehrfachbelegung von Rahmen durch Ω-Stellen, die Dots Lemma nicht zählt.

## Zuordnung zu Dot

| Dots Text | Lean | Beleg |
|---|---|---|
| §2.2: Dot (3) x·f·B = (x+y)·J, y·g·C' = (x+y)·J | Voraussetzungen `h1`, `h2` von `sec2_core`, Formen `lfK s₀ s₁ t₀ t₁ l` für Labels l < 4 | – |
| §2.2: Fälle x = 0, y = 0, x = y, J = 0 geben Nullzeile | `zero_pattern` (Nullmuster beider Seiten), `row_zero_or_full'` | hergeleitet, Fallprüfung nachgerechnet (`decide`) |
| §2.2: Exponentengleichheit, eindeutige Faktorisierung | `counts_of_prod` über `Polynomial.rootMultiplicity`, höchstens eine konstante Form (`nonconst_pair`) | hergeleitet |
| §2.3: Zeilenkodierung `row`, `tensor` | `row`, `tensor`, `row_bit` (Bitdarstellung), `vecK` | nachgerechnet |
| §2.3: Zulassung (4) | `adm` (kreuzmultiplizierte Multimengengleichheit `msEq`) | – |
| §2.3: Tabelle der 27 Zeugen | `dotTable`, `dot_table_ok` | nachgerechnet |
| §2.3: jede zulässige Zeile in {0, v, w, v xor w} | `check_ok`, für alle 162 Saaten, Zeugen `rowT s` und `certW s` | nachgerechnet |
| §2.3: Rang ≤ 2 gegen drei Ziele | `targets_indep`, `not_targets_of_two` | hergeleitet |
| §3.1: rohe Rahmen (p, q), X = p + tq, N = p × q, Momente N ⊗ (1, X) | `frames`, `xP`, `augP`, `nrmP`, `momP`; `Xv`, `augv`, `momv` | – |
| §3.2: X-Rang ≤ 2 und Momente abhängig ⇒ eine Fano-Gerade, ≥ 4 Rahmen, je drei augmentiert unabhängig | `sec3_core` | hergeleitet, endlicher Teil `check3_ok` |
| §3.2, erster Punkt / §3.3, u = 0 | `sec3_aug` | hergeleitet |
| §3.2: „t transzendent“ | Voraussetzung `hτ`; für τ = X in `RatFunc k`: `bpE_X_ne_zero` | hergeleitet |

## Paket und Bau

- **Module.** Neu in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`:
  - `E11EndtestZwei.lean`, Modul `YangBounds.E11EndtestZwei`, importiert `YangBounds.E11RangEins`;
  - `E11EndtestDrei.lean`, Modul `YangBounds.E11EndtestDrei`, importiert `YangBounds.E11EndtestZwei`.

  Beide haben englische Kommentare und die Kopfzeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Beide benutzen keine Definition des Algorithmusrahmens. Der Import von `E11RangEins` hält nur die Bauordnung.
- **Bauliste.** `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt`: zwei Kommentarzeilen (Auftrag und Bericht) und zwei neue letzte Zeilen mit den Pfaden der Module. `M11Defect` und `M11Rest` habe ich nicht aufgenommen, weil der Endsatz nicht steht.
- **Workflow.** Unverändert. Der vorhandene Matrixeintrag `paket-e11-rang-drei` erfasst Paketordner und Bauliste.
- Sonst ist nichts geändert: nichts unter `lean/`, kein Workflow, kein vorhandenes Modul.

**Lokaler Lauf wie in Actions** (Lean 4.36.0, Mathlib-Cache aus `lake exe cache get`, Arbeitsverzeichnis `lean/`):

1. `stage`: 24 Dateien, alle `IDENTICAL, kept` oder `COPIED`.
2. `lake build $(cat modules.txt)`: Rückgabe 0, „Build completed successfully (18449 jobs).“ Die beiden neuen Module bauen ohne Warnung. `E11EndtestDrei` braucht etwa 72 s, davon den größten Teil für `check3_ok`.
3. `sorry-check`: `SORRY-COUNT|0`, „no warning in the listed modules“.
4. `gen-axioms`, `lake env lean PaketAxioms.lean`: Rückgabe 0.
5. `axiom-report`: `AXIOM-SUMMARY|theorems=1381|nonstandard=0`.

Vor den neuen Modulen baute die Bauliste mit 22 Modulen ebenfalls, zusammen mit `M11Rest` (18477 Jobs). Die kopierten Dateien unter `lean/YangBounds/` und `PaketAxioms.lean` habe ich nach dem Lauf gelöscht. Sie sind nicht im Commit. Ein Lauf in Actions steht aus.

## Achsenliste

Der Achsen-Scan erfasst 70 Einträge des Moduls `YangBounds.E11EndtestZwei` und 98 des Moduls `YangBounds.E11EndtestDrei`, Hilfssätze und erzeugte Gleichungen eingeschlossen. Alle sind `STANDARD`: Sie benutzen nur `propext`, `Classical.choice` und `Quot.sound` oder eine Teilmenge davon. Die endlichen Sätze `check_ok`, `dot_table_ok` und `check3_ok` benutzen nur `propext`. `cnt_sum` benutzt kein Axiom. Insgesamt hat die Bauliste 1381 Sätze und 0 nichtstandardmäßige. Es gibt kein `sorryAx`, kein `Lean.ofReduceBool` und keine eigenen Axiome.

## Sätze im Wortlaut

### `E11EndtestZwei` (Dot §2)

Notation: `k`, `L` Körper, `RatFunc k` die rationalen Funktionen in τ. Ein Label l < 4 steht für die binäre Form mit Bits l (0 ↦ 0, 1 ↦ s, 2 ↦ t, 3 ↦ s + t), `lfK s₀ s₁ t₀ t₁ l` ist ihr Wert mit s = s₀ + s₁τ, t = t₀ + t₁τ. Die Summe zweier Formen ist `xor` der Labels.

```lean
theorem sec2_core (h2L : (2 : L) = 0) (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0)
    {ι : Type*} (x y J B C : ι → ℕ) (hx : ∀ i, x i < 4) (hy : ∀ i, y i < 4) (hJ : ∀ i, J i < 4)
    (hB : ∀ i, B i < 4) (hC : ∀ i, C i < 4) {f g : RatFunc k} (hf : f ≠ 0) (hg : g ≠ 0)
    (h1 : ∀ i, lfK s₀ s₁ t₀ t₁ (x i) * f * lfK s₀ s₁ t₀ t₁ (B i) =
      lfK s₀ s₁ t₀ t₁ (x i ^^^ y i) * lfK s₀ s₁ t₀ t₁ (J i))
    (h2 : ∀ i, lfK s₀ s₁ t₀ t₁ (y i) * g * lfK s₀ s₁ t₀ t₁ (C i) =
      lfK s₀ s₁ t₀ t₁ (x i ^^^ y i) * lfK s₀ s₁ t₀ t₁ (J i))
    (ht : ∀ d ∈ [0x006, 0x060, 0x600], (vecK d : Fin 12 → L) ∈
      Submodule.span L (Set.range fun i => (vecK (row (x i) (y i) (J i) (B i) (C i)) :
        Fin 12 → L))) :
    False
```
Hergeleitet, mit `check_ok` (nachgerechnet). Dot §2.2–2.3: Keine Familie von Ω-Stellen mit Labels x, y, J, B, C, die Dots Gleichungen (3) mit festen f, g ≠ 0 erfüllt, erreicht die drei Zielvektoren.

```lean
theorem check_ok : check = true
theorem dot_table_ok : checkDot = true
```
Nachgerechnet (`decide`). `check`: Für jede der 162 Saaten (x₀, y₀ verschieden und ≠ 0, J₀, B₀, C₀ ≠ 0) liegt jede zulässige Zeile in {0, v, w, v xor w} mit v = Zeile der Saat und w = erste andere zulässige Zeile ≠ 0. `checkDot`: Für Dots 27 Saaten (x₀ = s, y₀ = t) liegt jede zulässige Zeile in {0, v, w, v xor w} mit Dots Zeugen v, w.

```lean
theorem counts_of_prod (s₀ s₁ t₀ t₁ : k) (hD : s₀ * t₁ - s₁ * t₀ ≠ 0) {a b c d a' b' c' d' : ℕ}
    (ha : a ∈ labs) (hb : b ∈ labs) (hc : c ∈ labs) (hd : d ∈ labs) (ha' : a' ∈ labs)
    (hb' : b' ∈ labs) (hc' : c' ∈ labs) (hd' : d' ∈ labs)
    (h : lf s₀ s₁ t₀ t₁ a * lf s₀ s₁ t₀ t₁ b * lf s₀ s₁ t₀ t₁ c * lf s₀ s₁ t₀ t₁ d =
      lf s₀ s₁ t₀ t₁ a' * lf s₀ s₁ t₀ t₁ b' * lf s₀ s₁ t₀ t₁ c' * lf s₀ s₁ t₀ t₁ d') :
    msEq a b c d a' b' c' d' = true
```
Hergeleitet. Gleiche Produkte von vier Nichtnullformen haben dieselbe Multimenge von Labels.

```lean
theorem not_targets_of_two (h2 : (2 : L) = 0) {ι : Type*} (r : ι → ℕ) (v w : ℕ)
    (hr : ∀ i, r i = 0 ∨ r i = v ∨ r i = w ∨ r i = v ^^^ w)
    (ht : ∀ d ∈ [0x006, 0x060, 0x600],
      (vecK d : Fin 12 → L) ∈ Submodule.span L (Set.range fun i => (vecK (r i) : Fin 12 → L))) :
    False
```
Hergeleitet.

### `E11EndtestDrei` (Dot §3)

Notation: Ein Rahmen ist ein Paar `(p, q)` von Codes 1…7 binärer Vektoren in F₂³ mit p ≠ q; `frames` sind die 42 Rahmen. `bpE τ n` ist der Wert des binären Polynoms mit Bitcode n bei τ. `Xv τ f = p + τ q`, `augv τ f = (1, X)`, `momv τ f = N ⊗ (1, X)` mit N = p × q, `nkey f` die Normale.

```lean
theorem sec3_core (h2 : (2 : K) = 0) {τ : K} (hτ : ∀ n, n ≠ 0 → bpE τ n ≠ 0)
    (T : Finset (ℕ × ℕ)) (hT : ∀ f ∈ T, f ∈ frames)
    (hX : finrank K (Submodule.span K (Xv τ '' (T : Set (ℕ × ℕ)))) ≤ 2)
    (hdep : ¬ LinearIndepOn K (momv τ) (T : Set (ℕ × ℕ))) :
    4 ≤ T.card ∧ (∃ f₀ ∈ T, ∀ f ∈ T, nkey f = nkey f₀) ∧
      ∀ f ∈ T, ∀ g ∈ T, ∀ h ∈ T, f ≠ g → f ≠ h → g ≠ h →
        LinearIndependent K ![augv τ f, augv τ g, augv τ h]
```
Hergeleitet, mit `check3_ok` (nachgerechnet). Dot §3.2.

```lean
theorem sec3_aug (h2 : (2 : K) = 0) {τ : K} (hτ : ∀ n, n ≠ 0 → bpE τ n ≠ 0)
    (T : Finset (ℕ × ℕ)) (hT : ∀ f ∈ T, f ∈ frames)
    (hX : finrank K (Submodule.span K (Xv τ '' (T : Set (ℕ × ℕ)))) ≤ 2)
    (haug : finrank K (Submodule.span K (augv τ '' (T : Set (ℕ × ℕ)))) ≤ 2) :
    LinearIndepOn K (momv τ) (T : Set (ℕ × ℕ))
```
Hergeleitet. Dot §3.2, erster Punkt, und §3.3 für u = 0.

```lean
theorem bpE_X_ne_zero {k : Type*} [Field k] (n : ℕ) (hn : n ≠ 0) :
    bpE (RatFunc.X : RatFunc k) n ≠ 0
```
Hergeleitet. Die Voraussetzung `hτ` gilt für τ = X.

```lean
theorem check3_ok : check3 = true
```
Nachgerechnet (`decide +kernel`). `check3` prüft: Die Rahmen sind verschieden, jede Normale ist ein binärer Vektor ≠ 0. Für jedes der 1722 geordneten Paare verschiedener Rahmen ist X(f₁) × X(f₂) ≠ 0, die Fläche {f : det(X(f₁), X(f₂), X(f)) = 0} stimmt mit dem Tabelleneintrag überein, und der Eintrag hat entweder eine gemeinsame Normale oder einen Minor ≠ 0 der Momentenspalten in den angegebenen Koordinaten. Je zwei und je drei verschiedene Rahmen mit derselben Normale haben einen Minor ≠ 0 der augmentierten Spalten.

### Hilfssätze

- `E11EndtestZwei`: `bit`, `tensor`, `row`, `cnt`, `msEq`, `adm`, `places`, `admRows`, `certW`; `mem_places`, `row_zero_or_full'`, `row_zero_or_full`, `mem_labs0`, `mem_labs'`, `mem_labs`, `xor_lt'`, `xor_lt`, `xor_zero_iff'`, `xor_zero_iff`, `cnt_sum`, `row_bit`, `row_lt` (nachgerechnet oder hergeleitet aus ihnen); `vecK`, `bit_lt_two`, `bit_xor`, `vecK_xor`, `vecK_zero`, `targets_indep`; `lin`, `c0`, `c1`, `lf`, `lin_eq_zero`, `eval_lin`, `lf_xor`, `det_pair`, `lf_ne_zero`, `nonconst_pair`, `rootMult_lf`; `lfK`, `lfK_eq_zero`, `zero_pattern`. Hergeleitet, wo nicht anders gesagt.
- `E11EndtestDrei`: `bpE`, `bpE_zero`, `bpE_eq`, `bpE_one`, `xor_div_two`, `bpE_xor`, `bpE_double`, `clmulF`, `clmul`, `bpE_clmulF`, `bpE_clmul`, `bpE_foldr_xor` (Bitpolynome, Summe als `xor`, Produkt als `clmul`); `polyOf`, `polyOf_eq`, `polyOf_ne_zero`, `bpE_X`; `detF`, `detF_correct` (Determinante über Bitcodes, Brücke zu `Matrix.det` in Charakteristik zwei); `indepCert`, `indep_of_sig`, `indep_of_cert`, `linearIndepOn_of_list`; `pairs`, `flatTab`, `pairIdx`, `crsNZ`, `sigCert`, `fanoFlat`, `pairOk`, `normOk`, `classOf`, `triOk`, `duoOk`, `check3_parts`, `norm_bits`, `exists_one`, `exists_zip`, `pair_data`; `crsK`, `crsK_eval`, `tp_eval`, `dot_crsK_left`, `dot_crsK_right`, `indep_of_crsK`, `mem_span_pair_dot`, `bpE_bit01`, `momv_block`, `mom_indep_of_aug`. Hergeleitet.

## Nächster Schritt

In dieser Reihenfolge:

1. **β-Erweiterung des Rahmens.** `BinaryFrame` um die β-Formen ergänzen: β_t(Y) = ν'_t · m_t(S' Y U') mit binären Koeffizienten von m_t, dazu der Zusammenhang der Transformationen mit S, T aus `changeBasis`. Den Satz `binaryFrame_scaleAlg_changeBasis` entsprechend erweitern und die Kette `binary_rest_profile_eleven` bis `M11Rest.eleven_rank_of_noE11` mit dieser Information neu führen, so dass `NoProfile11` nur noch über Algorithmen mit binären α und β quantifiziert. Erst dann sind die rechten Formen J, B, C' binär in den inneren Variablen der Ω-Pfade.
2. **Astra §5.1 Abs. 1–2 am Algorithmus.** Aus `E11RangEins.exists_normal_form` die Koordinaten C = (0,0,1), P = (1,1,0), die festen binären B₁, B₂ und T₁ = Pj + fB₁, T₂ = Pj + gB₂ gewinnen. Daraus an jeder Ω-Stelle Dots Gleichungen (3) in Labelform, also die Voraussetzungen `h1`, `h2` von `sec2_core`.
3. **Dot §2.1 am Algorithmus.** Die Projektion (1) als lineare Abbildung vom Produktraum nach (F₂² ⊗ F₂²)³ definieren. Zeigen, dass die Y-Beiträge verschwinden und die drei Ziele (2) im Bild der Ω-Produkte liegen. Das gibt `ht`, und `sec2_core` schließt den Fall u = 2.
4. **Astra §6 bis zur Momentenabhängigkeit.** d_Ω = q_Ω = 1, Annullator F, Rang der (1, X) ≤ u + 2, Momente abhängig, bei u = 1 X-Rang ≤ 2. Dann `sec3_aug` für u = 0 und `sec3_core` für u = 1, mit τ = X (`bpE_X_ne_zero`) und den rohen Rahmen der Ω-Stellen.
5. **Multiplizität und Schluss.** Höchstens sieben Ω-Stellen auf der Fano-Geraden (Astra §6), dann die Rechnung aus `chatgpt-e11-f2-letzter-datensatz.md`.
6. **Endsatz.** `NoProfile11 (ZMod 2) profileE11` aus den Fällen u = 2 und u ≤ 1, dann `M11Rest.eleven_rank_of_noE11`. Dafür `M11Defect` und `M11Rest` in die Bauliste aufnehmen.

## Technisches

- `decide` im Elaborator scheitert an Funktionen, die über wohlfundierte Rekursion definiert sind (`clmul` mit `termination_by`): Die Auswertung bleibt stecken. Eine Fassung mit Treibstoff (`clmulF`, strukturelle Rekursion) geht.
- Der Test `check3` ist für `decide` im Elaborator zu groß (Zeitüberschreitung in `whnf`). `decide +kernel` geht ohne `native_decide` und ohne `Lean.ofReduceBool`.
- Eine Suche nach Minoren im Kernel (alle 4-Teilmengen von 12 Koordinaten je Fläche und je Paar) lief in die Speichergrenze des Containers. Eine erzeugte Tabelle (217 Flächen mit gewählten Koordinaten, 1722 Paarindizes) braucht etwa eine Minute. Die Tabelle wird im Test vollständig nachgerechnet, nicht nur gelesen.
- Geschachtelte beschränkte Quantoren `∀ x < 4, …` finden keine `Decidable`-Instanz. Listen `∀ x ∈ labs0, …` mit Hilfssätzen für `x < 4` gehen.
- `linearIndepOn_singleton_iff` nimmt den Ring als explizites Argument.
- `if_neg` und `if_false` sind veraltet; `ite_eq_right` und `ite_false` gehen.
- `pair_data` lief in eine Zeitüberschreitung, solange der Tabelleneintrag als `_` stand. Mit dem Eintrag explizit (`flatTab.getD y ([], [])`) geht es.
- Lean 4.36.0 direkt aus dem Release-Archiv (zstd über `zstandard`), ohne elan. `ulimit -v` verhindert das Laden der `.olean`-Dateien.

## Dateien

- `erkundung/char2-allgemein/opus-lean-e11-endtests.md` (dieser Bericht)
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11EndtestZwei.lean`
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei/E11EndtestDrei.lean`
- `erkundung/char2-allgemein/lean/paket-e11-rang-drei-module.txt` (geändert)
- `versuche/V-E11H-LEAN-e11-endtests.md`

# Teil 2: Was sich ergibt

1. **Vermutet:** Die β-Erweiterung ist die eigentliche Schranke vor dem Endsatz, nicht die Endtests. Beide Endtests stehen jetzt als kleine abstrakte Sätze. Für den Fall u = 2 fehlt aber der Satz, dass die rechten Formen an den Ω-Stellen binär in denselben inneren Variablen sind. Ohne ihn lässt sich `sec2_core` am Algorithmus nicht anwenden. Dieselbe Lücke betrifft auch die Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md`.
2. **Vermutet:** Der Fall u ≤ 1 hängt nicht an der β-Lücke, soweit er nur Dots §3 und die α-Seite benutzt. `sec3_core` braucht nur die linken Werte X = p + τq, und die liefert `BinaryFrame` schon. Astras Annullator-Eingang in §6 und die Multiplizitätsrechnung lassen sich deshalb vermutlich vor der β-Erweiterung formalisieren. Ob die Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md` rechte Binarität braucht, ist dort in §4 so formuliert und wäre zu klären.
3. **Vermutet:** Dots §2-Test ist robuster, als er dargestellt ist. Er gilt für alle 162 Saaten ohne Saatnormierung, und das Zeugenpaar lässt sich aus den zulässigen Zeilen selbst ablesen. Ein Lean-Anschluss an den Algorithmus braucht daher keine Wahl einer Saatstelle und keinen Basiswechsel der inneren Variablen. Es genügen eine feste Basis s, t und die Labelform der Gleichungen (3).
