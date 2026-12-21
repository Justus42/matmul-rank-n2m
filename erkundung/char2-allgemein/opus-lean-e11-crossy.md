Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-e11-crossy: CrossY im Fall (10, 18, 2) und der Fall (11, 21) im binären Lean-Rahmen

- **Autor:** Claude Code (Opus), Auftragsnummer `opus-lean-e11-crossy`.
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-e11-crossy.md`.
- **Lesestand:** `4f9c1d0` (Merge von Pull Request #1884). Das ist der erste Commit auf der Erstelternlinie von `main`, der den Auftrag enthält.
- **Verbrauch:** fünf Rechenblöcke, jeder unter dreißig Minuten:
  1. Werkzeugkette (Lean 4.36.0 aus dem GitHub-Release, `elan toolchain link`) und Mathlib-Cache;
  2. Bau der Kette von `paket-e11-k-zehn` (dreizehn Module) samt gebrauchter Hauptbaum-Module;
  3. erste Übersetzungsläufe von `E11Crossy` (Namenskonflikt `Ysub`, Entscheidbarkeit des Filters);
  4. weitere Übersetzungsläufe bis zum fehlerfreien Bau;
  5. Paketlauf wie in Actions mit `sorry`-Prüfung und Achsen-Scan.

  Keine Subagenten, keine Fremdmodell-Anfragen.
- **Belegarten:** *hergeleitet* (von mir, in Lean oder von Hand), *nachgerechnet* (reine Arithmetik in Lean mit `omega`), *übernommen* (aus der genannten Quelle, nicht neu hergeleitet). Alle Lean-Sätze unten sind hergeleitet und bauen ohne `sorry`. Geprüft im Sinn von Abschnitt 5 des Protokolls ist nichts davon.
- **Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Kurzfassung

Ein neues Paket `paket-e11-crossy` mit einem Modul `E11Crossy.lean` (301 Zeilen). Es baut über die Bauliste die dreizehn unveränderten Dateien von `paket-e11-k-zehn` mit.

Erreicht ist (hergeleitet, in Lean):

1. **`CrossY M` im Fall (10, 18, 2)** (`crossY_k10`). Der Beweis ist viel kürzer als bei Astra. Der Fall (10, 18, 2) selbst ist im Lean-Rahmen widersprüchlich (`k10_false`). `CrossY` gilt dort also leer.
2. Damit **ohne Voraussetzung nur (k, L) = (11, 21)** (`e11_k11`, über `E11KZehn.e11_k11_of_crossY`).
3. **Auch (11, 21) ist im Lean-Rahmen widersprüchlich** (`k11_false`). Zusammen: Unter binären Koeffizienten, `Moves`, `Scaled` und dem Profil E₁₁ folgt `False` (`e11_false`). Über `ZMod 2` lautet das: Kein Algorithmus `alg` über `ZMod 2` mit bewegtem Rahmen `M` (`Moves`, `Scaled`) hat das Profil E₁₁ (`e11_false_F2`).

Der Kern ist eine Zählung an den Punkten von Y (hergeleitet). Im Lean-Rahmen hat a(t) auf Y nur die vier Werte (1, x, y) mit x, y ∈ {0, 1} (`E11KZehn.a_binary_on_Y`, übernommen aus `paket-e11-k-zehn`). An jedem dieser Punkte ist a konstant. Daher ist die Einschränkung von HP₂ auf die Stellen Y_P des Punktes P in der Einschränkung von H enthalten. Es folgt

  dim (HP₂)_Y ≤ Σ_P dim H_{Y_P} ≤ 4 · dim H = 16.

Andererseits ist dim (HP₂)_Y ≥ L − u, weil HP₂ ∩ F^Ω in U liegt. Bei (11, 21) ist u ≤ 2, also 19 ≤ 16, Widerspruch. Bei (10, 18, 2) ist 16 ≤ 16. Gleichheit erzwingt dim H_{Y_P} = 4 an jedem der vier Punkte, also ist H → H_{Y_P} injektiv. Eine lineare Relation h₀ + a₁h₁ + a₂h₂ = 0 mit hᵢ ∈ H gibt an P = (1, x, y) den Vektor h₀ + xh₁ + yh₂ ∈ H, der auf Y_P verschwindet, also null ist. Die drei Punkte (1,0,0), (1,1,0), (1,0,1) geben h₀ = h₁ = h₂ = 0. Also ist T ∩ H³ = 0 und dim HP₁ = 12, Widerspruch zu k = 10.

**Wichtige Einschränkung (hergeleitet; die Folgerung für `NoProfile11` ist nicht geprüft).** Der Widerspruch gilt im Rahmen der Pakete `paket-e11-kubik` und `paket-e11-k-zehn`. Dort hat der Algorithmus `alg` Koeffizienten in einem Körper `k` mit x² = x (also `k` = F₂), und `Moves` verlangt A₀ + zB₀ ≠ 0 an jeder Stelle. Die Definition `Slope.Binary.NoProfile11 (ZMod 2) profileE11` (Paket `paket-m11`, übernommen) quantifiziert dagegen über `alg` mit Koeffizienten in `RatFunc (ZMod 2)` und `BinaryFrame alg`. `BinaryFrame` erlaubt Basiswechsel S, T über `RatFunc (ZMod 2)`. Dort gilt `hbin` nicht, und auf Y sind bis zu sieben Punkte möglich (Astras Lage). Für `NoProfile11` liefert `e11_false` daher nichts. Ich habe nicht geprüft, ob sich jeder Fall von `NoProfile11 (ZMod 2) profileE11` auf den binären Rahmen zurückführen lässt. Wegen der leichten Zählung halte ich das für unwahrscheinlich; geprüft ist es nicht. Dieselbe Einschränkung betrifft schon `e11_cases_F2` und `e11_k11_of_crossY` der Vorgängerpakete.

Astra §4 ist damit im binären Rahmen erledigt, ohne Astras Argument zu benutzen. Im Rahmen mit Basiswechsel ist §4 nicht begonnen.

## Paket und Bau

Paket `erkundung/char2-allgemein/lean/paket-e11-crossy/`, Modulliste `erkundung/char2-allgemein/lean/paket-e11-crossy-module.txt`.

| Modul | Inhalt | importiert | Zeilen |
|---|---|---|---:|
| `E11Crossy.lean` | Punktzerlegung auf Y, Schranke dim (HP₂)_Y ≤ 16, Injektivität an den Punkten, keine Relation auf H, Ausschluss beider Fälle | `YangBounds.E11KZehn` | 301 |

Die Bauliste nennt vierzehn Dateien. Dreizehn davon sind unveränderte Dateien vorhandener Pakete:
- `paket-e11`: `MovingSpaces`, `MovingFormal`, `MovingBudget`;
- `paket-lemma-f`: `BinaryLemmaF`, `BinaryFrameBridge`, `BinaryZeroD`;
- `paket-kubik`: `BinaryKubik`;
- `paket-f2-rest`: `BinaryRestProfiles`;
- `paket-m11`: `M11Reduce`;
- `paket-e11-bruecke`: `E11Cubic`, `E11Bridge`;
- `paket-e11-kubik`: `E11Kubik`;
- `paket-e11-k-zehn`: `E11KZehn`.

Neu ist nur `E11Crossy.lean`.

**Workflow:** In `.github/workflows/erkundung-n2n.yml` steht genau ein neuer Matrixeintrag `paket-e11-crossy` (Liste `char2-allgemein/lean`). Dazu kommen die Pfade `erkundung/char2-allgemein/lean/paket-e11-crossy-module.txt` und `erkundung/char2-allgemein/lean/paket-e11-crossy/**`, je unter `pull_request` und unter `push`. Sonst ist an Workflows nichts geändert. Unter `lean/` und in den vorhandenen Paketen ist nichts geändert.

**Build-Ergebnis (lokal, Schritt für Schritt wie der Workflow):**
- Werkzeugkette: Lean 4.36.0 aus dem GitHub-Release, mit `elan toolchain link` eingebunden. Mathlib aus `lean/lake-manifest.json`, Cache über `lake exe cache get`.
- `erkundung_pakete.py stage`: vierzehn Dateien kopiert.
- `lake build` der vierzehn Module: „Build completed successfully (18429 jobs)“. `E11Crossy` baut ohne Warnungen.
- `erkundung_pakete.py sorry-check`: `SORRY-COUNT|0`.
- Die kopierten Dateien unter `lean/YangBounds/` habe ich danach gelöscht.

Den Lauf in Actions sehe ich erst am Pull Request.

**Achsenliste:** Achsen-Scan des Workflows (`gen-axioms`, `lake env lean`, `axiom-report`) über die vierzehn Module: `AXIOM-SUMMARY|theorems=614|nonstandard=0`. Auf `E11Crossy` entfallen 26 Sätze, mitgezählt die automatisch erzeugten Hilfssätze. Jeder hängt genau an `propext`, `Classical.choice` und `Quot.sound`. Es gibt kein `sorryAx`, keine eigenen Axiome und kein `native_decide`.

## Sätze im Wortlaut

Belegart: hergeleitet (Lean), wenn nicht anders vermerkt. Namensraum `YangBounds.E11Crossy`. `onSet`, `Yset` stammen aus `K327`, `mulP1`, `Hsp`, `Tsp` aus `MovingFrame` (Paket `paket-e11`).

### Punktzerlegung (allgemein)

`K` ein Körper, `a : Fin 3 → Fin r → K`.

```lean
def Ypt (a : Fin 3 → Fin r → K) (Y : Finset (Fin r)) (x y : K) : Finset (Fin r) :=
  Y.filter fun t => a 1 t = x ∧ a 2 t = y

theorem mem_Ypt {Y : Finset (Fin r)} {x y : K} {t : Fin r} :
    t ∈ Ypt a Y x y ↔ t ∈ Y ∧ a 1 t = x ∧ a 2 t = y
theorem onSet_Y_split {Y : Finset (Fin r)}
    (hY : ∀ t ∈ Y, (a 1 t = 0 ∨ a 1 t = 1) ∧ (a 2 t = 0 ∨ a 2 t = 1)) (v : Fin r → K) :
    onSet Y v = onSet (Ypt a Y 0 0) v + onSet (Ypt a Y 1 0) v + onSet (Ypt a Y 0 1) v +
      onSet (Ypt a Y 1 1) v
theorem map_onSet_mulP1_le {X : Finset (Fin r)} (c : Fin 3 → K)
    (hc : ∀ t ∈ X, ∀ i, a i t = c i) (W : Submodule K (Fin r → K)) :
    (mulP1 a W).map (onSet X) ≤ W.map (onSet X)
theorem map_onSet_HP2_le (h0 : a 0 = 1) (Y : Finset (Fin r)) (x y : K)
    (W : Submodule K (Fin r → K)) :
    (mulP1 a (mulP1 a W)).map (onSet (Ypt a Y x y)) ≤ W.map (onSet (Ypt a Y x y))
theorem finrank_HP2_Y_le (h0 : a 0 = 1) {Y : Finset (Fin r)}
    (hY : ∀ t ∈ Y, (a 1 t = 0 ∨ a 1 t = 1) ∧ (a 2 t = 0 ∨ a 2 t = 1))
    (W : Submodule K (Fin r → K)) :
    finrank K ((mulP1 a (mulP1 a W)).map (onSet Y)) ≤
      finrank K (W.map (onSet (Ypt a Y 0 0))) + finrank K (W.map (onSet (Ypt a Y 1 0))) +
        finrank K (W.map (onSet (Ypt a Y 0 1))) + finrank K (W.map (onSet (Ypt a Y 1 1)))
theorem Tsp_eq_bot_of_inj (h0 : a 0 = 1) (Y : Finset (Fin r)) (W : Submodule K (Fin r → K))
    (hinj : ∀ x y : K, (x = 0 ∧ y = 0) ∨ (x = 1 ∧ y = 0) ∨ (x = 0 ∧ y = 1) →
      W ⊓ LinearMap.ker (onSet (Ypt a Y x y)) = ⊥) :
    Tsp a W = ⊥
```

### E₁₁

`alg : BilinearAlgorithm k 3 2 11 54`, `M : BilinearAlgorithm (RatFunc k) 3 2 11 54`, `F` = `RatFunc k`. `Hᴱ`, `HP₁ᴱ`, `HP₂ᴱ` sind `Hsp (aVec M) (Jspace M)` und dessen erste und zweite `mulP1`-Iterierte, wie in `E11Kubik`. `hP` steht für die Profilhypothese `(Slope.v M, …, Slope.s M) = Slope.Binary.profileE11`.

```lean
theorem a12_binary_on_Y (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M) :
    ∀ t ∈ Yset M,
      (aVec M 1 t = 0 ∨ aVec M 1 t = 1) ∧ (aVec M 2 t = 0 ∨ aVec M 2 t = 1)
theorem finrank_HP2_Y_ge (hm : Slope.Moves alg M) (hs : Scaled M) (hP : …) :
    finrank F HP₂ᴱ ≤ finrank F (HP₂ᴱ.map (onSet (Yset M))) + Slope.Brent.uDim M
theorem finrank_HP2_Y_le_local (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    finrank F (HP₂ᴱ.map (onSet (Yset M))) ≤
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 0 0))) +
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 1 0))) +
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 0 1))) +
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 1 1)))

theorem k10_false (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) : False
theorem crossY_k10 (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) : E11KZehn.CrossY M
theorem e11_k11 (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) : finrank F HP₁ᴱ = 11 ∧ finrank F HP₂ᴱ = 21
theorem k11_false (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) (hL : finrank F HP₂ᴱ = 21) : False
theorem e11_false (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : …) : False

theorem e11_false_F2 {alg : BilinearAlgorithm (ZMod 2) 3 2 11 54}
    {M : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54} (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) ≠
      Slope.Binary.profileE11
```

## Zuordnung zu den Prosaschritten

Quelle der Gliederung (übernommen als Gliederung, nicht als gegeben): `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 und §4 sowie mein Abschnitt „Nächster Abschnitt“ in `opus-lean-e11-k-zehn.md`.

| Prosa | Lean | Belegart / Abweichung |
|---|---|---|
| Schritt 1, Punktzerlegung: „(HP₂)_Y = ⊕_P (H)_{Y_P}, also Σ dim D_P = 16“ | `Ypt`, `onSet_Y_split`, `map_onSet_mulP1_le`, `map_onSet_HP2_le`, `finrank_HP2_Y_le`, `finrank_HP2_Y_le_local`, `a12_binary_on_Y` | hergeleitet. Bewiesen ist nur die Ungleichung dim (HP₂)_Y ≤ Σ_P dim H_{Y_P}. Mehr wird nicht gebraucht. dim H_{Y_P} ist Astras dim D_P (Zeilenrang = Spaltenrang). Die Trennung der Punkte durch Polynome entfällt: Die Zerlegung geschieht direkt über die Stellenmengen Y_P. |
| Schritt 1, untere Schranke | `finrank_HP2_Y_ge` | hergeleitet. dim (HP₂)_Y ≥ L − u, weil HP₂ ⊆ S und Vektoren mit (·)_Y = 0 auf Ω getragen sind (`E11Kubik.ker_onSet_Y_le`, übernommen). Die Gleichheit dim (HP₂)_Y = 16 aus `e11_k10_sharp` wird nicht gebraucht. |
| Schritt 2, lokale Rangverluste: „D_P annihiliert beide Werte bei P“, b = 2 | `Tsp_eq_bot_of_inj`, `k10_false` | hergeleitet. Abweichung: Bei vier Punkten und dim H = 4 erzwingt Σ = 16 schon D_P = F⁴ an jedem Punkt, also R₁(P) = R₂(P) = 0. Drei Punkte genügen, um eine lineare Relation zu null zu machen. Damit gibt es im Lean-Rahmen keine Relationen R₁, R₂. Der Fall (10, 18, 2) ist widersprüchlich; Astras Argument über Q₁R₁ + Q₂R₂ und die Fano-Kubiken wird nicht gebraucht. Die Arithmetik (vier Summanden ≤ 4 mit Summe ≥ 16, 12 ≠ 10) ist nachgerechnet (`omega`). |
| Schritt 3, Rang-13-Rechnung, `CrossY` | `crossY_k10` | hergeleitet, **leer**: `CrossY` folgt aus `False`. Keine Rangrechnung. |
| §3 insgesamt: „Das schließt k = 10 aus.“ | `k10_false`, `e11_k11` | hergeleitet, im binären Lean-Rahmen. `e11_k11` ist `E11KZehn.e11_k11_of_crossY` (übernommen aus `paket-e11-k-zehn`) mit `crossY_k10`. |
| §4, ab dem zweiten Absatz (u = 2 bei k = 11) | `k11_false`, `e11_false`, `e11_false_F2` | hergeleitet, im binären Lean-Rahmen, **ohne Astras Argument**. Die Zählung 19 ≤ L − u ≤ dim (HP₂)_Y ≤ 16 schließt (11, 21) für jedes u ≤ 2 aus (`E11Kubik.u_le_two`, übernommen). Damit entfallen im binären Rahmen auch §5 und §6. Im Rahmen mit Basiswechsel (sieben Punkte) gilt die Zählung nicht; Astra §7 rechnet dort mit Σ dim D_P = 20. |

## Befund zum Rahmen (hergeleitet; die Bewertung ist nicht geprüft)

`e11_false` zeigt: Die Voraussetzungen der E₁₁-Kette (binäre Koeffizienten `hbin`, `Moves`, `Scaled`, Profil E₁₁) sind zusammen unerfüllbar. Der Grund ist nur die Vier-Punkte-Lage auf Y, die `Moves.a0_ne_zero` bei binärem `alg` erzwingt (`a_binary_on_Y`, Befund schon im Bericht `opus-lean-e11-k-zehn.md`). Das spricht dafür, dass dieser Rahmen enger ist als die Lage in `NoProfile11`. Dort erlaubt `BinaryFrame` Basiswechsel S, T über `RatFunc (ZMod 2)`, und auf Y sind bis zu sieben Punkte möglich.

Für die Kette heißt das:
- `e11_cases_F2`, `e11_k11_of_crossY` und `e11_false_F2` gelten für `alg` über `ZMod 2` mit `Moves`.
- Eine Brücke von `NoProfile11 (ZMod 2) profileE11` (Algorithmen über `RatFunc (ZMod 2)` mit `BinaryFrame`) zu diesem Rahmen gibt es in den Paketen nicht. Ob es sie geben kann, habe ich nicht geprüft.
- Die Zählung oben überträgt sich nicht auf sieben Punkte: Dort ist Σ_P dim D_P ≤ 7 · 4 = 28, und Astras Zahlen (16 bei k = 10, 20 bei k = 11) liegen darunter.

## Nächster Schritt (genau benannt)

1. **Rahmenfrage klären**, vor jeder weiteren Formalisierung von Astra §§3–6. Zu entscheiden ist, ob `NoProfile11 (ZMod 2) profileE11` sich auf Algorithmen über `ZMod 2` mit `Moves` zurückführen lässt (dann folgt E₁₁ aus `e11_false_F2`), oder ob die E₁₁-Kette auf den Rahmen mit `BinaryFrame` umzustellen ist. Im zweiten Fall ist auf Y a(t) nur bis auf einen gemeinsamen Basiswechsel binär. Dann gibt es bis zu sieben Punkte, und die Pakete `paket-e11-kubik` (Teil (c) über `hbin`), `paket-e11-k-zehn` (`a_binary_on_Y`) und dieses Paket sind neu aufzusetzen: Statt `hbin` ist eine Hypothese „a(t) ∈ S·{binäre Punkte} bis auf Skalar auf Y“ zu führen.
2. Im Rahmen mit sieben Punkten bleibt `CrossY` im Fall (10, 18, 2) offen. Dort gelten Astras drei Schritte wie im Bericht `opus-lean-e11-k-zehn.md` beschrieben. Werkzeuge aus diesem Paket: `finrank_HP2_Y_le` (für sieben Mengen Y_P zu verallgemeinern), `map_onSet_mulP1_le` (gilt für jeden konstanten Punkt c, nicht nur binäre) und `Tsp_eq_bot_of_inj`.

## Technisches

- `Ysub` ist im Hauptbaum schon belegt (über `open K327`/`Fam`). Der Name hier ist `Ypt`.
- `Finset.filter` mit Gleichheit in einem Körper braucht `open Classical in` vor der Definition.
- Im Modulsystem nimmt eine `def` Abschnittsvariablen, die nur im Rumpf vorkommen, nicht auf; `a` explizit in die Signatur schreiben.
- `set` kürzt nur Terme, die schon im Kontext stehen; danach erzeugte Hypothesen (`hle`, `hge`) behalten die langen Terme, und `omega` sieht dann verschiedene Atome. Lokale Notation statt `set`.
- Wie in `E11KZehn`: Kern-Mitgliedschaft von `onSet` per `change onSet … = 0` statt `rw [LinearMap.mem_ker]`.

## Dateien dieses Auftrags

- `erkundung/char2-allgemein/lean/paket-e11-crossy/E11Crossy.lean`
- `erkundung/char2-allgemein/lean/paket-e11-crossy-module.txt`
- `.github/workflows/erkundung-n2n.yml` (ein Matrixeintrag samt Pfaden)
- `versuche/V-E11C-LEAN-e11-crossy.md`
- dieser Bericht

## Gelesen

- `CLAUDE.md`;
- `versuche/` nach Titel, ganz gelesen `V-E11-C12-pfadraeume.md`, `V-E11B-LEAN-e11-bruecke.md`, `V-E11K-LEAN-e11-kubik.md`, `V-E11Z-LEAN-e11-k-zehn.md`;
- der Auftrag und `opus-lean-e11-k-zehn.md`;
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–4, §§6–7 überflogen;
- `paket-e11-k-zehn/E11KZehn.lean`, aus `paket-e11-kubik/E11Kubik.lean` die Sätze `ker_onSet_Y_le`, `part_c`, `u_le_two`, `e11_cases`, `e11_k10_sharp`, aus `paket-e11-bruecke/E11Bridge.lean` `e11_data`, aus `paket-e11/MovingSpaces.lean` die Definitionen und Sätze zu `mulP1`, `Hsp`, `Tsp`, `finrank_map_add_inf_ker`, aus `paket-m11/M11Reduce.lean` `NoProfile11`, aus `paket-lemma-f/BinaryFrameBridge.lean` `BinaryFrame`;
- im Hauptbaum `SlopeFrame.lean` (`Moves`, `shearedA`) und `K327Defs.lean` (`Yset`, `Om`, `onSet`, `KOn`);
- `.github/workflows/erkundung-n2n.yml`; `.github/scripts/erkundung_pakete.py` (benutzt).

`PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
