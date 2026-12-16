Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,3,m⟩ ≥ 6m + 2 in Lean, Etappe 1: die Hälfte g ≤ 2 (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-333-etappe1.md`.
Prosa-Vorlage: `erkundung/fable-333-plus-eins.md`, im Folgenden „Fable“. Paragraphen wie §4.2 beziehen sich darauf.

## 0. Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `b0902d5cab5d9c701c965046861f5e6f1105f38d`. Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Auf `main` kam er mit dem Merge `3b595a03df8e2f977a06c478ff65c67966116002` (Pull Request #1401). Mein Zweig `claude/serene-newton-piij8r` geht von `3b595a0` ab. Zwischen `b0902d5` und `3b595a0` liegen sieben geänderte Dateien aus anderen Merges. Keine davon liegt unter `erkundung/format-npm/lean/` oder in Fable.
- **Später auf `main`:** Während der Arbeit kam auf `main` der Auftrag für Etappe 2 hinzu (`e2d16a6`, Pull Request #1403). Ich habe ihn nicht gelesen. Die Schätzung in §7 stützt sich nur auf Fable und auf diese Etappe.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und die Auftragsdatei.
  - Aus Fable §§0–4, §6.1 und §9, dazu die Gliederung und die Überschriften von §5, §6.2 und §10.
  - `erkundung/format-npm/lean/paket-stapleton/bericht.md`, vor allem die Abschnitte zu E3 und E4 (Bauweg, Stand).
  - Die Bauliste `erkundung/format-npm/lean/paket-stapleton-module.txt`, `.github/workflows/erkundung-n2n.yml` und die Unterbefehle von `.github/scripts/erkundung_pakete.py`.
  - Lean, nur lesend:
    - Paket: `PlusOneFrame`, `PlusOneDual`, `PlusOneQuadric`, `PlusOneGeneric`, `PlusOneSlice`, `PlusOneBarrier`, `PlusOneLast` (Signaturen), `PlusOneExclusion` (Textsuche).
    - Hauptbaum: Signaturen aus `YangN4Haupt`, `YangN3Teil2`, `YangN3Teil3`, `SatzC444Kern`, `SatzC444`.
  - `versuche/`: nur die Dateinamen durchsucht. Es gibt keinen Eintrag zu ⟨3,3,m⟩ oder zur Kette.
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, Fable §§5, 6.2–12 im Einzelnen, und der Auftrag zu Etappe 2. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Fremdmodelle, keine Subagenten.** Jeder Rechenblock (lokale `lake build`-Läufe) lag unter 30 Minuten. Die Sitzung lief ab etwa 19:05 UTC. Bis zum Commit dieses Berichts um etwa 19:45 UTC waren es weniger als eine Stunde, also innerhalb der zwei Stunden.

## 1. Probe d = a = 2

**Ergebnis:** Für d = a = 2 (n = p = 3) brauchte keine vorhandene Paketdatei eine Änderung. Die Dateien bis `PlusOneLast` tragen n = p = 3.

- **Textsuche:** `3 ≤ d` steht nur in `PlusOneExclusion.lean` (Arithmetik von S1, `e_eq_rho_eq`, `gen_general_exclusion`). Außerdem steht es in den späteren Dateien `PlusOneLast.lean` (nur im Endsatz, Zeile 531) und `PlusOneEnd.lean`, die auf `PlusOneExclusion` aufbauen. In den Dateien davor kommt es nicht vor.
- **Bau mit eingesetztem d = 2:** `ThreeThreeBalance.lean`, Abschnitt `Probe`, setzt d = a = 2 in die benutzten Sätze ein, und alles elaboriert ohne Anpassung. Die Probesätze:

  | Satz | eingesetzt aus |
  |---|---|
  | `probe_mul_budget_num`, `probe_dual_budget_num` | (Bu), `PlusOneDual` |
  | `probe_dual_inclusion` | (N) in voller Form, `PlusOneDual` |
  | `probe_dual_rest_nonneg` | `2·dim G ≤ 2m + l`, `PlusOneDual` |
  | `probe_master_inequality` | g ≤ 4e, `PlusOneDual` |
  | `probe_finrank_P` | dim 𝒜J = 2m + l, `PlusOneSlice` |
  | `probe_generic` | `genSN1`, `genSN2`, `quadPolar_genAlg` am generischen Punkt |

- **Was neu gebraucht wurde:** Die Gleichung h = a·m − s (Fable §3, h = rk H, s = dim(ker F₁ ∩ ker F₂)) gilt nur bei d = 2, und das Paket hat sie nicht. Es kennt nur Ungleichungen zwischen s und a·m, etwa `PlusOneExclusion`, Zeile 239, und `PlusOneBarrier`, Zeile 474. Dafür gibt es den neuen Satz `finrank_range_Hq_two`, eine Erweiterung in `ThreeThreeBalance.lean`. Er benutzt die Abbildung `skewTwo : η ↦ [[0, η], [−η, 0]]` auf den schiefen 2×2-Matrizen. Sie ist surjektiv, und es gilt `H(skewTwo η) = (F₁η, −F₀η)`. Vorhandene Dateien habe ich nicht geändert.

## 2. Neue Dateien

Alle neu unter `erkundung/format-npm/lean/paket-stapleton/`. In der Bauliste `paket-stapleton-module.txt` sind sie in dieser Reihenfolge angehängt. Alle beginnen mit `module`. Kein `sorry`, kein `native_decide`, keine eigenen Axiome. Unter `lean/` und am Workflow ist nichts geändert.

| Datei | Zeilen | Inhalt | sha256 |
|---|---:|---|---|
| `ThreeThreeChain.lean` | 518 | Abstrakte Kette, (GI), Kerne der Stifte, (MAC2), (L12), (K) | `f3106bd7e760b86e84914d68c6bf4a82f2320916e7568a40b376eb2963336ee1` |
| `ThreeThreeBalance.lean` | 307 | Probe d = 2, h = a·m − s, (Bil), Starrheit bei e = 1, Kette im Rahmen | `e47121e5e999efde31cf66db60e9473c7f288a08fa0b048eb34a06674270636e` |
| `ThreeThreeHalf.lean` | 154 | (AS) als Aussage `HigherClosure`, Zählung, Arithmetik, Hälfte g ≤ 2 unter (AS) | `edcb6652991a21f01ed399bf39c2bac0811d620c8367783eb3545270792e7e3f` |
| `ThreeThreeClosure.lean` | 654 | (AS) in jedem Grad und jeder Charakteristik am generischen Punkt, Hälfte g ≤ 2 ohne Zusatzannahme | `a89e1f775fed0d2ab0c6b932020a1b597936bbabc0d3dc7a8161dc971ed6175a` |

Zusammen 1633 Zeilen.

## 3. Was formalisiert ist

Schreibweise wie im Paket. Der Rahmen `PlusOneFrame` hat `alg : BilinearAlgorithm K (d+1) (a+1) m r` mit u = a(e₀). Hier ist d = a = 2.

- J = u ⊙ b(U) ist `J alg`, 𝒜J ist `Asp alg * J alg`.
- l = rk L, h = rk H und 𝒜L = `Gsp alg`.
- Fables L (= (𝒜𝒦)^⊥) ist `Dv alg`.
- q_c = a(e_c)/a(e₀) ist `qv alg c`, und T_c ist die Multiplikation mit q_c (`Tq alg c`).

### 3.1 Kette und (MAC2) (Fable §4.1–4.2), `ThreeThreeChain.lean`

Die Kette ist abstrakt definiert, für zwei vertauschbare Endomorphismen T₁, T₂ eines Vektorraums über einem Körper F und Unterräume J ≤ P:

`chain 0 = P`, `chain 1 = J`, `chain (n+2) = chain (n+1) ⊓ T₁⁻¹(chain (n+1)) ⊓ T₂⁻¹(chain (n+1))`.

Im Rahmen ist `chain33 alg = chain (Tq 1) (Tq 2) (𝒜J) J`. Fables C_k ist `chain33 alg (k+2)`, und `chain33_two` zeigt C₀ = u ⊙ b(ker F₁ ∩ ker F₂).

- **(GI)** gilt nach Definition (`mem_chain_succ_succ`, `T₁_chain`, `T₂_chain`). `chain_antitone` zeigt, dass die Kette fällt.
- **Kerne der Stifte:** Für ℓ_c = T₁ + c·T₂ ist `kerL` der Kern von ℓ_c modulo der nächsten Stufe. `kerL_inf_le` ist (GI) für zwei Stifte. `kerL_indep` zeigt, dass die Summe von n+1 solchen Kernen direkt ist.
- **(MAC2):** `mac2` (mit einer Menge S von n+1 Skalaren) und `mac2_inf` (F unendlich):
  `e_{n+1} − e_{n+2} ≤ (e_n − e_{n+1}) + (e_n − e_{n+1})/(n+1)`, mit e_n = dim chain n.
- **(L12):** `layer_two_le`. Unter P ≤ J + T₁J + T₂J gilt `(e₂ − e₃) + (e₀ − e₁) ≤ 2(e₁ − e₂)`. Im Rahmen gibt `layer_two_le33` daraus `(e₂ − e₃) + l ≤ 2h`, also dim V₂ ≤ g.
- **(K):** `chain_lower`. Aus g ≤ 2 und e₂ − e₃ ≤ g folgt `e₂ ≤ e_{k+2} + k·g`. `pow_mem_chain` sagt: T₁^i T₂^j bildet C_{k} für i + j ≤ k nach C₀ ab.

### 3.2 Die Bilanz (Bil) (Fable §3), `ThreeThreeBalance.lean`

- `budget_L`: `m + h ≤ dim L + 2e`, also (Bu) mit d = dim L. Es benutzt `mul_budget_num`.
- Die zweite Ungleichung gilt, weil 1 ∈ 𝒜. Die dritte ist `dual_rest_nonneg` des Pakets mit a = 2 (`2·dim 𝒜L ≤ dim 𝒜J = 2m + l`). Ihr Beweis benutzt die volle Dualinklusion `dual_inclusion`, also (N).
- `balance`: Die drei Ungleichungen `m + h ≤ dim L + 2e`, `dim L ≤ dim 𝒜L` und `2·dim 𝒜L ≤ 2m + l` gelten, und in ℤ gilt
  `g + 2ε₁ + 2ε₂ + t₁ = 4e` mit g = 2h − l, ε₁ = dim L − (m − 2e + h), ε₂ = dim 𝒜L − dim L, t₁ = 2m + l − 2·dim 𝒜L.
  Folgerung: `g_le` (g ≤ 4e).
- `balance_rigid`: Bei e = 1 und g ≥ 3 gilt `dim L + 2 = m + h`, `𝒜L = L` und t₀ = 4 − g (Fable §3, Folgerung). Das wird erst in Etappe 2 gebraucht.

### 3.3 (AS) in jedem Grad und jeder Charakteristik (Fable §4.3), `ThreeThreeClosure.lean`

**Aussage.** `HigherClosure alg` (in `ThreeThreeHalf.lean`) lautet:

> Für jedes k und jedes v ∈ C_k, v ≠ 0, sind die (k+2)(k+3)/2 Vektoren q₁^i q₂^j ⊙ v mit i + j ≤ k + 1 linear unabhängig.

Das ist Fables (AS) für die homogenen Formen vom Grad k + 1 in a(x₀), a(x₁), a(x₂), dehomogenisiert bei x₀ = e₀.

**Satz.** `higherClosure_gen : HigherClosure (genAlg alg)` gilt für jede Zerlegung über einem beliebigen Körper K, deren Linksformen alle ungleich null sind (`hα`).

**Beweisweg:**

- **`relation_zero` (abstrakt).** Eine Relation vom Grad ≤ N ist ein Polynom Π in zwei Variablen mit deg Π ≤ N und Π(q₁, q₂) ⊙ v = 0. Angenommen, mit jeder solchen Relation sind auch ∂₁Π und ∂₂Π Relationen. Dann ist jede Relation vom Grad ≤ N null. Der Beweis ist eine starke Induktion über den Grad.
  - Charakteristik 0: Alle partiellen Ableitungen verschwinden nur bei Konstanten.
  - Charakteristik p: Verschwinden alle partiellen Ableitungen, so sind alle Exponenten durch p teilbar. `descent` gibt dann eine Relation Π′ ≠ 0 vom Grad ≤ deg Π / p.
- **`deriv_eval` (Kettenregel).** Für eine Derivation D des Körpers gilt `D(Π(q)) = (DΠ)(q) + Σ_c (∂_cΠ)(q)·D q_c`. Dabei wendet DΠ (`dCoef`) die Derivation D auf die Koeffizienten an.
- **`gen_step` (analytischer Schritt am generischen Punkt).** Gegeben v = u ⊙ b(η) ∈ C_k und eine Relation Π vom Grad ≤ k + 1.
  1. Wegen der Kette (`ev_mul_mem_chain`) liegen (∂_cΠ)(q) ⊙ v und (q_c ∂_cΠ)(q) ⊙ v in J. Sie haben also die Form u ⊙ b(ε_c) und u ⊙ b(ε′_c), und es gilt a(e_c) ⊙ b(ε_c) = u ⊙ b(ε′_c).
  2. Man wendet die Derivationen ∂_{p_i} des generischen Körpers in Richtung der Zeile 0 von T an (`Dg K 2 2 (Sum.inr (0, i+1))`). Mit `deriv_avec` (∂_i a(e_c) = aⁱ(e_c), Fable §1) und der Quotientenregel `deriv_div` wird daraus punktweise:
     `(DΠ)(q)⊙v + Σ_c (aⁱ(e_c)⊙b(ε_c) − aⁱ(e₀)⊙b(ε′_c)) = 0`.
  3. W tötet den ersten Summanden, weil (DΠ)(q) ⊙ v ∈ 𝒜J (`AJ_le_ker`). (E2) (`W_aD`) gibt `Σ_c e_{c} ⊗ (w_i · emb ε_c) − e₀ ⊗ (…) = 0`.
  4. Die Zeile e_c liefert w_i · emb ε_c = 0 für i = 0, 1. `eq_zero_of_wrow` (aus `eq_zero_of_rows` des Pakets) liefert ε_c = 0.
- **`higherClosure_gen`.** Eine lineare Abhängigkeit der q₁^i q₂^j ⊙ v wird zu einer Relation vom Grad ≤ k + 1. Nach `relation_zero` mit `gen_step` ist sie null. Die Koeffizienten liest man über die Injektivität der Exponenten ab (`monExp_injective`).

### 3.4 Die Hälfte g ≤ 2 (Fable §6.1), `ThreeThreeHalf.lean` und `ThreeThreeClosure.lean`

- `closure_bound`: Aus (AS) und C_k ≠ 0 folgt `(k+2)(k+3) ≤ 2·(a·m)`, denn die Monome liegen in C₀ und dim C₀ = s ≤ a·m.
- `l_le`: `a·m + l ≤ (a+1)·m + e`.
- `arith_half`: Für m ≥ 6, 3m ≤ 4k + 7 und (k+2)(k+3) ≤ 4m gibt es keine Lösung.
- `half_g_le_two` (über unendlichem K, unter SN1 und `HigherClosure`): Für r = 6m + e mit e ≤ 1, m ≥ 6 und g = 2h − l ≤ 2 gibt es keine Zerlegung.
- `gen_half_g_le_two` ist dieselbe Aussage am generischen Punkt, mit (AS) als Annahme.
- **`gen_half_g_le_two'`** (Ziel 4 des Auftrags): ohne Zusatzannahme. Für jede Zerlegung `alg` von ⟨3,3,m⟩ über einem beliebigen Körper K der Länge r = 6m + e mit e ≤ 1, m ≥ 6 und allen Linksformen ungleich null gilt am generischen Punkt `l + 3 ≤ 2h`, also g ≥ 3. Das ist Fables „keine Zerlegung mit g ≤ 2“.
- **`gen_e_one_g_mem`**: Zusammen mit `g_le` folgt am generischen Punkt e = 1 und g ∈ {3, 4}. Das ist die Zwischenstufe aus Fable §9.

### 3.5 Abweichungen von Fable

1. **(Bil):** Fables Kette `2(m − 2e + h) ≤ 2d ≤ 2j ≤ 2 dim S ≤ 2m + l` läuft hier ohne den Raum S. Den Schritt `2j ≤ 2 dim S ≤ 2m + l`, also (N) mit Injektivität von Wᵀ und (Z2), ersetzt `dual_rest_nonneg` des Pakets: `2j ≤ dim 𝒜J = 2m + l`, bewiesen mit `dual_inclusion`. (Z2) selbst, S ⊗ T* ⊆ R, ist nicht als eigener Satz formalisiert. Die Schlupfvariablen ε₁, ε₂ und t₁ sind dieselben wie bei Fable, mit d = dim L und j = dim 𝒜L.
2. **Kette:** Sie ist rekursiv als Durchschnitt definiert, (GI) gilt also nach Definition. Fables Beschreibung als graduierter Modul wird nicht gebraucht.
3. **(MAC2), Schritt (b):** Dass die Summe der Kerne direkt ist, ist mit einer Induktion über die Zahl der Stifte bewiesen (`kerL_indep`), nicht mit Polynomen.
4. **(AS):** dehomogenisiert bei x₀ = e₀, mit Polynomen in zwei statt drei Variablen. Der Abstieg in Charakteristik p geht nicht über den Teilkörper F^p mit Ranginvarianz. Er geht über einen maximalen Minor (`SatzC444.exists_submatrix_det_ne_zero`), der unter Frobenius (`RingHom.map_det`) ungleich null bleibt. Fables Fall nicht konstanter x_c wird nicht gebraucht, weil nur die Derivationen ∂_{p_i} der Zeile 0 von T vorkommen und die Monome nur in q₁ = q_{e₁}, q₂ = q_{e₂} gebildet werden.
5. **§6.1:** Die Arithmetik benutzt für g = 0, 1 und 2 dieselbe Wahl, nämlich Fables Wahl für g = 2: k = ⌈s/2⌉ − 1 = ⌊(s − 1)/2⌋. Dann ist k·g ≤ 2k < s, also C_k ≠ 0 nach (K). Aus `l_le` und g ≤ 2 folgt 3m ≤ 2s + 3. `arith_half` schließt für m ≥ 6 ab. Eine Fallunterscheidung nach g gibt es nicht. Dafür gilt der Satz auch für g ≤ 1 nur für m ≥ 6. Fables schärfere Aussagen für g = 0 (jedes m ≥ 1, Stapletons Satz A auf diesem Weg) und g = 1 sind nicht formalisiert.
6. **Zerlegung über K selbst:** Der Satz steht am generischen Punkt, wie im Auftrag („am generischen Punkt“). Den Übergang zu einer Zerlegung über K mit allen Linksformen ungleich null liefert das Paket schon (Normalform, `PlusOneNormal`). Er ist nicht Teil dieser Etappe.

## 4. `#print axioms`

Ermittelt mit dem Unterbefehl `gen-axioms` des Workflows über alle Module der Bauliste. Ergebnis der Zusammenfassung: `AXIOM-SUMMARY|theorems=1797|nonstandard=0`.

Davon liegen 151 Sätze in den neuen Modulen:

| Modul | Sätze |
|---|---:|
| `ThreeThreeChain` | 40 |
| `ThreeThreeBalance` | 39 |
| `ThreeThreeHalf` | 17 |
| `ThreeThreeClosure` | 55 |

Alle hängen höchstens von `propext`, `Classical.choice` und `Quot.sound` ab. Die Hauptsätze:

| Satz | Axiome |
|---|---|
| `YangBounds.ThreeThree.mac2_inf` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.chain_lower` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.balance` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.layer_two_le33` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.half_g_le_two` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.relation_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_step` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.higherClosure_gen` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_half_g_le_two'` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_e_one_g_mem` | `propext`, `Classical.choice`, `Quot.sound` |

## 5. Bauweg und Actions-Lauf

**Lokal**, mit Lean `v4.36.0` und dem Mathlib-Stand aus `lean/lake-manifest.json` (`lake exe cache get`), genau die Schritte des Workflows `erkundung-n2n.yml`:

1. `python3 ../.github/scripts/erkundung_pakete.py stage ../erkundung/format-npm/lean/paket-stapleton-module.txt .. modules.txt`
2. `lake build $(cat modules.txt)`: „Build completed successfully (4707 jobs)“, Exit-Code 0.
3. `sorry-check`: `SORRY-COUNT|0`.
4. `gen-axioms` und `lake env lean PaketAxioms.lean`, dann `axiom-report`: `AXIOM-SUMMARY|theorems=1797|nonstandard=0`.

Die Kopien, die `stage` unter `lean/YangBounds/` anlegt, sind nicht eingecheckt. Unter `lean/` ist im Zweig nichts geändert.

**Actions:** siehe §8.

## 6. Stand

Die vier Ziele des Auftrags, jeweils als Lean-Satz ohne `sorry`, lokal gebaut, ungeprüft:

1. **Probe d = a = 2:** ohne Änderung an vorhandenen Dateien. Neu ist h = a·m − s für d = 2 (`finrank_range_Hq_two`).
2. **(Bil):** `balance`, dazu `g_le` und `balance_rigid`. Die Eingänge sind (Bu) über `mul_budget_num` und (N) über `dual_inclusion` in `dual_rest_nonneg`. (Z2) geht nur in dieser Folgerung ein (§3.5, Punkt 1).
3. **Kette, (MAC2), (L12), (K)** über jedem unendlichen Körper. **(AS) in jedem Grad** am generischen Punkt, in jeder Charakteristik: `higherClosure_gen`.
4. **Hälfte g ≤ 2:** `gen_half_g_le_two'`, dazu `gen_e_one_g_mem` (e = 1, g ∈ {3, 4}).

Was der Prüfer ansehen sollte:

- Ob `HigherClosure` Fables (AS) im benötigten Umfang trifft (§3.3, Dehomogenisierung).
- Ob die Aussage von `gen_half_g_le_two'` „am generischen Punkt, alle Linksformen ungleich null“ so gemeint ist, wie der Auftrag es verlangt.

## 7. Schätzung für Etappe 2

Grundlage: Fable §5, §6.2 und §9 und die Erfahrung dieser Etappe. Alles hier ist vermutet.

- **Lemma A** (Fable §5.1: Klasseneinteilung, Interpolation, Abstieg von L auf einen Unterraum über K): 800 bis 1500 Zeilen. Der heikle Punkt bleibt die Rationalität über K. Das Paket arbeitet ganz über `GField K 2 2 = FractionRing (GPoly K 2 2)`. Ein Unterraum, der über K definiert ist, muss als Bild unter `algebraMap` greifbar werden. `poly_eq_zero_of_algebraMap` und `eq_zero_of_rows` sind dafür gute Ansatzpunkte. `balance_rigid` liefert schon 𝒜L = L.
- **Lemma B** (Fable §5.2: vier Punkte, Halbstetigkeit des Rangs, sl, Spurfaktorisierung, direkte Summe der Y_t): 1500 bis 2500 Zeilen, der größte Teil.
  - `GField` ist als Quotientenkörper von `GPoly` greifbar, also hat „Minor ist das Nullpolynom“ einen Sinn. Das spricht für Fables Variante mit den vier Punkten in einer Karte.
  - Die Auswertung an Punkten über K braucht eine Spezialisierung `GPoly → K`. Die gibt es im Paket als `evL`.
- **Hälfte g ∈ {3, 4}, e = 1** (Fable §6.2): 300 bis 600 Zeilen, sobald A und B stehen. Die Kette und (MAC2) aus dieser Etappe sind dafür fertig.
- **Endsatz** ⟨3,3,m⟩ ≥ 6m + 2 für m ≥ 7 über jedem Körper: 200 bis 400 Zeilen. Er setzt `gen_e_one_g_mem` mit der Hälfte g ∈ {3, 4} zusammen und kommt von einer beliebigen Zerlegung über K zum generischen Punkt. Das Paket macht das schon für den Endsatz von S1 (`PlusOneLast`, `PlusOneEnd`), und das Muster lässt sich übernehmen. Zu prüfen ist, ob die Normalform mit allen Linksformen ungleich null bei n = p = 3 ohne `3 ≤ d` auskommt. Die Textsuche in §1 spricht dafür.
- **Zusammen:** etwa 3000 bis 5000 Zeilen, in Fables Rahmen. Für eine Sitzung von zwei Stunden ist das zu viel. Sinnvoll wären zwei bis drei Etappen: Lemma A, dann Lemma B, dann g ∈ {3, 4} mit dem Endsatz.

## 8. Actions

Lauf `49887045794` des Workflows „Lean build (erkundung n2n)“ auf Pull Request #1406, Commit `4949189`. Job `Build paket-stapleton and report axioms` (`153737687826`):

- alle Schritte `success`;
- „Build completed successfully (4707 jobs)“;
- `SORRY-COUNT|0`;
- `AXIOM-MODULE|YangBounds.ThreeThreeChain|40`, `…ThreeThreeBalance|39`, `…ThreeThreeHalf|17`, `…ThreeThreeClosure|55`;
- `AXIOM-SUMMARY|theorems=1797|nonstandard=0`.

Das stimmt mit dem lokalen Lauf in §5 überein. Der Nachtrag dieses Abschnitts ändert nur den Bericht, keine Lean-Datei.

## Etappe 3: Zusammensetzen und Endsatz (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-333-etappe3.md`. Außerhalb der Stufen, ungeprüft, kein Status.

### E3.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `892417d372877e939185231b369b714ec10b43a6` (Merge von Pull Request #1408). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Die Datei selbst kam mit dem Zweig-Commit `6d88941`. Mein Zweig `claude/loving-faraday-i7vofy` geht von `7b0dca7` ab (Merge #1407). Zwischen `892417d` und `7b0dca7` änderte sich nur `bericht-333-teil-b.md`. Bis zum Ende der Sitzung kamen auf `main` zehn Dateien hinzu oder wurden geändert (bis `c64660e`). Keine davon liegt unter `erkundung/format-npm/lean/` oder in Fable.
- **Gelesen:** `CLAUDE.md` (in der Sitzung eingeblendet), der Auftrag, die drei Berichte `bericht-333.md`, `bericht-333-teil-a.md` und `bericht-333-teil-b.md` ganz, Fable §§1–3, §5 und §6. Aus dem Paket habe ich nur die Stellen gelesen, die ich gebraucht habe:
  - `PlusOneFrame` (Objekte), `PlusOneDual` (`orth`, `qv`, `Asp`, `Dv`, `Gsp`, `frob`, `Mmap`, `dual_inclusion`, `WdualL`, `range_WdualL`), `PlusOneGeneric` (`GField`, `xg`, `Sg`, `Tg`, `prow`, `genAlg`, `genAlg_beta`, `genSN1`);
  - `PlusOneEnd`, `PlusOneStatements`, `PlusOneSolution`, `comparatorStapleton.json` und `bericht.md` §E6;
  - aus `ThreeThreeBalance`, `ThreeThreeHalf`, `ThreeThreeClosure`, `ThreeThreeLemmaA` und `ThreeThreeLemmaB` die Signaturen und Kommentare der benutzten Sätze;
  - der Workflow `erkundung-n2n.yml` mit dem Hilfsskript, der Kopf von `comparator.yml` und `YangN3Teil2.changeBasis`.
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und `versuche/`. Der Auftrag liegt außerhalb der Stufen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Subagenten, keine Fremdmodelle.** Jeder Rechenblock (lokale `lake build`-Läufe) lag unter 30 Minuten. Die Sitzung lief nach der Uhr des Containers von etwa 19:58 bis etwa 20:40 UTC, also innerhalb der zwei Stunden.

### E3.1 Neue Dateien

Alle neu unter `erkundung/format-npm/lean/paket-stapleton/`. Alle beginnen mit `module`. Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome, keine fremden Bibliotheken. Fertige Dateien sind nicht geändert, und unter `lean/` und am Workflow ist nichts geändert. Die Bauliste `paket-stapleton-module.txt` ist am Ende um fünf Blöcke ergänzt: `ThreeThreeLinkA`, `ThreeThreeLinkB`, `ThreeThreeLinkC`, `ThreeThreeEnd` und `ThreeThreeSolution`. `ThreeThreeStatements.lean` steht absichtlich nicht darin, wie `PlusOneStatements.lean`.

| Datei | Zeilen | Inhalt | sha256 |
|---|---:|---|---|
| `ThreeThreeLinkA.lean` | 254 | Lemma A am generischen Punkt, π mit Kern S₀, Arithmetik von Fable §6.2 | `6b6956f8546a292d81e30171b9eb7ee22597f7e67bc8289bb4e7ff2f8791ae32` |
| `ThreeThreeLinkB.lean` | 108 | Zeilenraumschranke (abstrakt) | `0ecc43760eb5771d6bc7f6202ee713f376475091c2acfc100320c016cdf2f700` |
| `ThreeThreeLinkC.lean` | 500 | Karte P = p/p₀, Zeilen von M an P, `hgen`, Fable §6 am generischen Punkt | `548e7b59b975362918223087969793c5a6d6d582a448e19df568e72a4380c689` |
| `ThreeThreeEnd.lean` | 71 | jede Zerlegung, `YangBounds.tensorRank` | `87c41e7bb589b350e1214b45a586e04bf162703c0d270f786a79ee694e57d416` |
| `ThreeThreeStatements.lean` | 96 | Aussagen-Datei (mit `sorry`) | `87a305ba040e16351fe24e06d96e0704008205917d01fd40fa7d162e8b0b6452` |
| `ThreeThreeSolution.lean` | 47 | Lösungsdatei, Brücke `tensorRank_eq_yangBounds` | `6b7065617203d955c99bfa66e995d6eadee33d147c2b8d6f29306112e80fd6de` |
| `comparatorThreeThree.json` | 6 | Comparator-Konfiguration | `ce4e8eb68fed10428a4586271c931a448efac039ed4a12db8ac691968591c3f5` |

### E3.2 Was formalisiert ist

Schreibweise wie in §3 und in den Berichten zu Teil A und Teil B. Es ist F = `GField K 2 2` und `genAlg alg` die generische Normalform. Deren Koeffizienten sind Sg⁻¹ C_t.

**Ziel 1: Lemma A anbinden (`ThreeThreeLinkA`).** Die Punkte 1–5 aus Teil A, „Was Etappe 3 zum Anschluss braucht“:
1. Die Einbettung ist `eG Φ = Sgᵀ · Φ_F` statt `Matrix.map · (algebraMap K F)`, weil `genAlg` die Koeffizienten mit Sg⁻¹ dreht. Damit gilt `WdualL (genAlg alg) (eG Φ) = extL (WdualL alg Φ)` (`WdualL_eG`). Die `eG Φ` spannen F^{3×m} auf (`span_range_eG`), und `hinj` ist `WdualL_injective alg`.
2. Es ist `qmap = Fintype.linearCombination F (qv (genAlg alg))` mit `range qmap = Asp` (`range_qmap`) und `qmap (Pi.single 0 1) = 1` (`qmap_single_zero`, aus `genSN1`).
3. L = `Dv (genAlg alg)` und 𝒦 = ker W. Daraus kommen `hK` (über `range_WdualL`) und `hLdef` (Definition von `orth`).
4. `hinv` folgt aus `Gsp = Dv`. Bei d = a = 2, r = 6m + 1 und g ≥ 3 ist das `balance_rigid`.
5. S₀ ⊗ F ⊆ S folgt aus `dual_inclusion`, also aus (N). Jedes Ψ ∈ span_F eG(S₀) verschwindet auf jeder Scheibe von ker M.

Die Sätze:
- `lemmaA_gen`: unter `Gsp = Dv` für allgemeine d, a;
- `lemmaA_33`: dasselbe für ⟨3,3,m⟩, r = 6m + 1, g ≥ 3, zusätzlich mit dim S₀ + 2 = m + h und t₀ = 4 − g;
- `lemmaA_33_of_alg`: dasselbe für jede Zerlegung der Länge 6m + e mit e ≤ 1, m ≥ 6 und α_t ≠ 0, über `gen_e_one_g_mem`.

Dazu `piQ S₀`, die Koordinaten von K^{3×m}/S₀, mit Kern S₀ (`ker_piQ`), und die Arithmetik `arith_g34`.

**Ziel 2: Lemma B anbinden (`ThreeThreeLinkB`, `ThreeThreeLinkC`).** Gewählt ist der zweite Weg aus Teil B, Punkt 2: `lemmaB` direkt, mit einem eigenen Ring R. Der Rang wird also nicht nach K(z₁, z₂) übertragen.
- **R und P.** Die generische Zeile des Pakets ist p = `prow` = (x₀₀, x₀₁, x₀₂), deren erste Koordinate nicht 1 ist. Deshalb ist R = K[x][x₀₀⁻¹] (`Localization.Away x₀₀`) und P = (1, x₀₁/x₀₀, x₀₂/x₀₀) (`Pch`). Weiter gilt:
  - Die Abbildung `ιL : R →ₐ[K] F` ist injektiv (`ιL_injective`), und es ist `ιL (P i) = p i / p 0` (`ιL_Pch`).
  - Für jeden der vier Punkte schickt `specL k : R →ₐ[K] K` (Auswertung x₀ⱼ ↦ `pts k j`, fortgesetzt auf die Lokalisierung) P auf den Punkt (`specL_Pch`). Das ist `hpts`.
- **Abgleich `Lmap`/`Bmap` mit `avec`/`bvec`.** Der Abgleich läuft über Testvektoren statt über eine Umbenennung.
  - `Mmap_Zt`: M(Z^j_{i,y})_t = α_t^F(e_i pᵀ) · β_t^F(τ_j(P) e_yᵀ). Die Drehung mit Sg hebt sich auf (`sum_alpha_gen`). Aus τ_j(P) ∈ p^⊥ folgt, dass c_j = Tg τ_j(P) die Koordinate 0 hat (`cT_zero`).
  - `alpha_unit_mul_Tg`, `beta_vecMulVec` und `pi_phi_single` entwickeln beide Seiten nach Elementarmatrizen. `rhoL_rowForm` zeigt dann, dass ρ(λ_t) die Zeile t von `genMat alg π (p/p₀)` ist, mit ρ(λ)_{j,k} = p₀⁻¹ Σ_{i,y} π(e_{iy})_k λ(Z^j_{i,y}).
- **Homomorphiesatz (Neon Prüfpunkt 1, erster Punkt).** `finrank_span_rows_le` ist abstrakt: Verschwindet W ⊆ D* auf ker M und ist W ≤ ker ρ, dann gilt dim span ρ(Zeilen) + dim W ≤ rk M. Der Beweis benutzt `range_dualMap_eq_dualAnnihilator_ker` und `finrank_range_dualMap_eq_finrank_range` aus Mathlib. Eingesetzt wird W = (S₀ ⊗ F) ⊗ T* (`lamS`, injektiv nach `lamS_injective`).
  - W verschwindet auf ker M nach Lemma A.
  - ρ tötet W nach `kfun_span`: π_F ∘ (Sgᵀ)⁻¹ verschwindet auf eG(S₀), weil S₀ ≤ ker π.
  - Mit rk M = dim 𝒜J = 2m + l (`range_Mmap`, `probe_finrank_P`) folgt `genMat_rank_add_le`: rk genMat(p/p₀) + 2·dim(S₀ ⊗ F) ≤ 2m + l.
  - Weil `WdualL` injektiv ist und `WdualL(S₀ ⊗ F) = L`, ist dim(S₀ ⊗ F) = dim L = dim S₀. Daraus folgt `hgen` mit t₀ = 2m + l − 2 dim S₀.

**Ziel 3: Die Hälfte g ∈ {3, 4}, e = 1.** Sie steht in `gen_no_short_decomp` (`ThreeThreeLinkC`): Für m ≥ 7 hat keine Zerlegung von ⟨3,3,m⟩ über K mit allen α_t ≠ 0 die Länge 6m + e mit e ≤ 1. Der Beweis setzt zusammen:
- `lemmaA_33_of_alg`, also e = 1, g ∈ {3, 4} und S₀;
- `balance_rigid`, also dim L + 2 = m + h;
- `genMat_rank_add_le` mit π = `piQ S₀`;
- `ThreeThreeLemmaB.lemmaB` mit R, P, `specL` und `ιL`, also (B) 3m ≤ dim S₀ + 8t₀ + ⌊m/3⌋;
- `l_le`, also l ≤ m + 1;
- `arith_g34` (`omega`, ohne eigene Fallunterscheidung nach g).

**Ziel 4: Endsatz.** Er folgt dem Muster von `PlusOneEnd`, `PlusOneStatements` und `PlusOneSolution`.
- `bound_algorithm_33` (`ThreeThreeEnd`): Jede Zerlegung von ⟨3,3,m⟩ mit m ≥ 7 hat die Länge ≥ 6m + 2. Der Beweis benutzt `removeZeroAlpha`, `pad` und `pad_alpha_ne_zero` aus `PlusOneEnd` sowie `gen_no_short_decomp`.
- `three_three_rank_ge`: dieselbe Schranke für `YangBounds.tensorRank`, über `le_tensorRank_iff`.
- `ThreeThreeStatements.lean` enthält den Satz des Auftrags wörtlich, `MatMulRank.three_three_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 7 ≤ m) : 6 * m + 2 ≤ tensorRank K 3 3 m`, mit `sorry`. Der Block der gemeinsamen Definitionen ist zeichengleich mit `lean/MatMulRank/Definitions.lean` (`diff` leer), und die Imports sind dieselben.
- `ThreeThreeSolution.lean` beweist ihn mit `rw [tensorRank_eq_yangBounds]` und `three_three_rank_ge`.

**Kommt die Normalform ohne `3 ≤ d` aus?** Ja. Der Weg braucht keine Normalform aus `PlusOneNormal` und keinen Satz aus `PlusOneExclusion` oder `PlusOneLast`, in denen `3 ≤ d` steht. Er braucht nur:
- `removeZeroAlpha` aus dem Hauptbaum;
- `pad` aus `PlusOneEnd`, das ohne `3 ≤ d` formuliert ist;
- `genAlg` mit `genSN1`, das nur α_t ≠ 0 verlangt.

`PlusOneEnd` wird nur importiert. Sein Endsatz mit `3 ≤ d` wird nicht benutzt.

**Aussagen-Abgleich.** Ich habe lokal zwei Prüfdateien im Scratchpad übersetzt, eine mit `import YangBounds.ThreeThreeStatements`, eine mit `import YangBounds.ThreeThreeSolution`. Beide enthielten `set_option pp.all true`, `#check @MatMulRank.three_three_plus_one`, `#print MatMulRank.BilinearAlgorithm` und `#print MatMulRank.tensorRank`. Die beiden Ausgaben (je 385 Zeilen) sind gleich (`diff` leer). Die Kopfzeilen des Satzes stimmen in beiden Dateien zeichengleich überein. Die Aussagen-Datei warnt wie erwartet nur in Zeile 92 vor `sorry`. Den Comparator selbst habe ich nicht ausgeführt. `comparator.yml` liest nur Dateien unter `lean/`.

**Comparator-Konfiguration** `comparatorThreeThree.json`. Sie folgt `comparatorStapleton.json`:

```json
{
  "challenge_module": "YangBounds.ThreeThreeStatements",
  "solution_module": "YangBounds.ThreeThreeSolution",
  "theorem_names": ["MatMulRank.three_three_plus_one"],
  "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]
}
```

### E3.3 `#print axioms` des Endsatzes

Aus dem lokalen Bauprotokoll (`#print axioms` am Ende von `ThreeThreeSolution.lean`):

```
'MatMulRank.three_three_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Lokal mit den Schritten des Workflows über die ganze Bauliste: „Build completed successfully (4739 jobs)“, `SORRY-COUNT|0`, `AXIOM-SUMMARY|theorems=2017|nonstandard=0`. Die Einträge der neuen Module sind Sätze und von Lean erzeugte Hilfssätze: `ThreeThreeLinkA` 28, `ThreeThreeLinkB` 7, `ThreeThreeLinkC` 80, `ThreeThreeEnd` 4 und `ThreeThreeSolution` 1. Alle hängen höchstens von `propext`, `Classical.choice` und `Quot.sound` ab. Die tragenden Sätze:

| Satz | Axiome |
|---|---|
| `YangBounds.ThreeThree.WdualL_eG` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.lemmaA_gen` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.lemmaA_33_of_alg` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.arith_g34` | `propext`, `Quot.sound` |
| `YangBounds.ThreeThree.finrank_span_rows_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.ιL_injective` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.rhoL_rowForm` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.genMat_rank_add_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_no_short_decomp` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.bound_algorithm_33` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.three_three_rank_ge` | `propext`, `Classical.choice`, `Quot.sound` |
| `MatMulRank.three_three_plus_one` | `propext`, `Classical.choice`, `Quot.sound` |

Der lokale Lauf benutzte Lean `v4.36.0` (von den GitHub-Releases geladen) und den Mathlib-Stand aus `lean/lake-manifest.json` (`lake exe cache get`). Gebaut wurde in einer Kopie von `lean/` außerhalb des Repos. Nichts davon liegt im Repo.

### E3.4 Actions-Lauf

Workflow „Lean build (erkundung n2n)“ auf Pull Request #1409:

- Lauf `49893057379` auf `df112b7` (nur `ThreeThreeLinkA`): success.
- Lauf `49894181032` auf `3d42eda` (dazu `ThreeThreeLinkB`): success.
- Lauf `49896387726` auf `eb140cb` und Lauf `49897185562` auf `4285149`: cancelled. Beide wurden durch den jeweils nächsten Push abgelöst (Concurrency-Gruppe des Workflows).
- Lauf `49897505184` auf `e60390b`: success. Das ist der Commit mit allen neuen Lean-Dateien und der ersten Fassung dieses Abschnitts. Alle fünf Jobs waren erfolgreich. Im Job „Build paket-stapleton and report axioms“:
  - „Build completed successfully (4739 jobs).“
  - `SORRY-COUNT|0`
  - `AXIOM-SUMMARY|theorems=2017|nonstandard=0`
  - `'MatMulRank.three_three_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]`

  Danach änderte sich nur dieser Bericht.

### E3.5 Stand

Alle vier Ziele des Auftrags sind als Lean-Sätze ohne `sorry` lokal gebaut und ungeprüft. Der Endsatz ist `MatMulRank.three_three_plus_one`: 6m + 2 ≤ R_K(⟨3,3,m⟩) für m ≥ 7 über jedem Körper K. Er hängt an der ganzen Kette der Etappen 1, 2A, 2B und 3. Das ist eine Formalisierung außerhalb der Stufen ohne Prüfung nach Abschnitt 5 des Protokolls.

Abweichungen vom Wortlaut des Auftrags und der Berichte:
1. Die Einbettung e ist `Sgᵀ · Φ_F`, nicht `Matrix.map`. Der Grund ist die Basisänderung in `genAlg` (E3.2, Ziel 1, Punkt 1).
2. Für Lemma B gibt es keinen Rangübertrag nach K(z₁, z₂). Stattdessen gilt R = K[x][x₀₀⁻¹] mit P = p/p₀.
3. `HigherClosure` und der Rest von Etappe 1 gehen nur über `gen_e_one_g_mem` ein. Die Prüfpunkte aus §6 dieses Berichts bleiben bestehen.

Was der Prüfer ansehen sollte:
- Ob `ThreeThreeStatements.lean` den Satz des Auftrags trifft.
- Ob die Konstruktion von R, P, `specL` (vier Punkte mit erster Koordinate 1) zu `lemmaB` passt, wie es Teil B verlangt. Lean nimmt die Hypothesen `hpts` und `hgen` von `lemmaB` als bewiesen an.
- Ob W = (S₀ ⊗ F) ⊗ T* als `range lamS` Fables „R enthält S₀ ⊗ T*“ trifft. Das ist Neon Prüfpunkt 1, erster Punkt.

### E3.6 Hinweise für die Portierung in den Hauptbaum

- **Abhängigkeitshülle.** `ThreeThreeSolution` braucht `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.ThreeThreeEnd`. `ThreeThreeEnd` importiert `ThreeThreeLinkC` und `PlusOneEnd`. Die Hülle umfasst damit:
  - die Bauliste bis einschließlich `PlusOneEnd`, also `PlusOneFrame` bis `PlusOneLast` mit den Abhängigkeiten aus `paket-quadrat`, `paket-rechteck` und `paket-n4`;
  - die Dateien der Etappen 1, 2A und 2B;
  - die vier neuen Lean-Dateien dieser Etappe.

  `PlusOneSolution`, `PlusOneConsequences`, `PlusOneBundle` und die Dateien aus `paket-425` und `paket-buendel` gehören nicht zur Hülle. Strenger wäre `ThreeThreeEnd` ohne `PlusOneEnd`, wenn man `pad` kopiert, denn `PlusOneEnd` zieht `PlusOneLast` und `PlusOneExclusion` nach. Für eine kleinere Hülle könnte man das Padding in eine eigene Datei legen. Im Paket habe ich das nicht getan: fertige Dateien werden nicht geändert, und ein Duplikat sollte nicht entstehen.
- **Namen.** Die neuen Sätze liegen im Namensraum `YangBounds.ThreeThree`, wie in Etappe 1. Lemma A und Lemma B liegen in `YangBounds.ThreeThreeA` und `YangBounds.ThreeThreeLemmaB`. Die Modulnamen in `comparatorThreeThree.json` sind die Namen des Erkundungsbaus (`lean/YangBounds/<Name>`). Im Hauptbaum heißen Challenge und Solution sonst `MatMulRank.Challenge…` und `MatMulRank.Solution…`. Dort sind sie umzustellen, und das Paar ist in `comparator.yml` aufzunehmen, wie bei `PlusOneStatements`.
- **Warnungen.** Die neuen Dateien bauen ohne Fehler. Ein Teil der Warnungen in den älteren Dateien (veraltete Namen wie `if_pos` und `Module.End.mul_apply`) kommt aus dem Mathlib-Stand und betrifft die neuen Dateien nicht.
- **Universen.** `ThreeThreeEnd` benutzt `universe v` für den Körper. `three_three_rank_ge` ist universenpolymorph, und `ThreeThreeSolution` setzt `u` ein.

## Etappe 4: m = 5 und m = 6 (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-333-etappe4.md`. Außerhalb der Stufen, ungeprüft, kein Status. Prosa-Vorlage: `erkundung/codex-astra-333-m5-m6.md`, im Folgenden „Astra“. Paragraphen wie §2 beziehen sich darauf.

### E4.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `13f6ee733d90da4d4b66c4fe29ecdce8b1a0d17f` (Merge von Pull Request #1416). Das ist der erste Commit auf der Hauptlinie von `main`, der die Auftragsdatei enthält. Die Datei selbst kam mit dem Zweig-Commit `528bd71`. Mein Zweig `claude/gallant-brown-ayzubl` geht von `13f6ee7` ab. Während der Arbeit kam auf `main` der Merge `b8176e0` (#1417) hinzu. Er ändert fünf Dateien, keine davon liegt unter `erkundung/format-npm/lean/` oder in Astra.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet), der Auftrag und Astra ganz;
  - dieser Bericht ab „Etappe 3“ und die Überschriften der Abschnitte davor;
  - aus Fable `erkundung/fable-333-plus-eins.md` §4.2 und §4.3;
  - aus dem Paket `ThreeThreeHalf` ganz, aus `ThreeThreeClosure` die Abschnitte zu `relation_zero`, `gen_step` und `higherClosure_gen`, aus `ThreeThreeChain` `chain_lower` und `pow_mem_chain_one`, aus `ThreeThreeLinkA` Lemma A und `arith_g34`, aus `ThreeThreeLinkC` Karte, `genMat_map_ιL` und `gen_no_short_decomp`, aus `ThreeThreeLemmaB` Kopf, Lemma B und `lemmaB_mvPolynomial`, `ThreeThreeEnd` ganz;
  - der Workflow `erkundung-n2n.yml`.
- **Nicht gelesen:** die Gegenlesung `erkundung/antigravity-gegenlesung-333-m5-m6.md` (nur ihr Umfang), `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und `versuche/`. Der Auftrag liegt außerhalb der Stufen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Subagenten, keine Fremdmodelle.** Jeder Rechenblock (lokale `lake build`-Läufe) lag unter 30 Minuten. Die Sitzung begann nach der Uhr des Containers um etwa 20:41 UTC; das Ende steht in E4.5.

### E4.1 Neue Dateien

Alle drei neu unter `erkundung/format-npm/lean/paket-stapleton/`. Alle beginnen mit `module`. Kein `sorry`, kein `native_decide`, keine eigenen Axiome, keine fremden Bibliotheken. Fertige Dateien sind nicht geändert, und unter `lean/` und am Workflow ist nichts geändert. Die Bauliste `paket-stapleton-module.txt` ist am Ende um drei Blöcke ergänzt: `ThreeThreeEquality`, `ThreeThreeSmall` und `ThreeThreeRowsOne`.

| Datei | Zeilen | Inhalt | sha256 |
|---|---:|---|---|
| `ThreeThreeEquality.lean` | 402 | Astra §2: Schritt bis Grad k + 2, dim C_k ≤ 1, Hälfte g ≤ 2 für m ≥ 5 | `672aa675bb3d8cf5d3a7cc39fe1d22f2d5ced1fed8d0662b0da7fa0126d15201` |
| `ThreeThreeSmall.lean` | 254 | Lemma A für m ≥ 5, Übergang p/p₀ → (1, z₁, z₂), Astra §3 als Aussage, Profilrechnung, Schranke unter §3 | `22fdf374b88eb7313ad1b4f59c96a74e4a5c723de30d82c14c902fba6900d040` |
| `ThreeThreeRowsOne.lean` | 440 | Astra §3.3 (konstante Faktoren) und Lemma B, Schritte 3–4, für beliebiges Q₀; Astra §3 aus der Dichotomie `RowsDichotomy` | `382afc90e9632190e6c80839ff2980cef76a41cd7ddebc13035cc6739bc61bab` |

Nicht geliefert sind eine Aussagen-Datei, eine Lösungsdatei und eine Comparator-Konfiguration für den Endsatz (Ziel 4, siehe E4.5).

### E4.2 Was formalisiert ist

Schreibweise wie in §3 und E3.2. Es ist F = `GField K 2 2`, C_k = `chain33 (genAlg alg) (k + 2)`, J = `chain33 _ 1`, dim J = 2m.

**Ziel 2: Astra §2 (`ThreeThreeEquality`).**
- `euler_low`: Hat P den Grad ≤ N + 1, so hat Σ_c X_c ∂_c P − (N + 1)·P den Grad ≤ N. Der Beweis zerlegt P in homogene Teile und benutzt die Euler-Identität aus Mathlib (`IsHomogeneous.sum_X_mul_pderiv`).
- `gen_step_top`: der analytische Schritt von `gen_step` für Relationen vom Grad ≤ k + 2 statt ≤ k + 1. Fable §4.3 erlaubt Formen vom Grad j ≤ k + 2. Astra §2 beruft sich auf diese „volle Aussage (AS)“. Der vorhandene Satz `higherClosure_gen` deckt nur Grad ≤ k + 1 ab, deshalb ist der Schritt neu bewiesen.
  - **Abweichung vom Beweis in `gen_step`:** Dort liegen die Vektoren (q_c ∂_c P)(q) ⊙ v einzeln in J. Bei Grad k + 2 gilt das nicht mehr. In J liegt aber ihre Summe, nach `euler_low` und der Relation selbst. Nur diese Summe geht in die e₀-Komponente ein, und diese Komponente wird nicht gebraucht. Das ist die entthomogenisierte Form von Fables Π₀ = ∂Π/∂x₀.
- `relation_zero_top`: Für 0 ≠ v ∈ C_k verschwindet jede Relation vom Grad ≤ k + 2 (`relation_zero` mit N = k + 2). Das ist die Injektivität aus Astra §2, erster Absatz.
- `finrank_chain_le_one`: Ist (k + 2)(k + 3) = 2·dim J, also dim J = C(k + 3, 2), so gilt dim C_k ≤ 1. Das ist Astra §2, zweiter Absatz.
  - **Abweichung vom Prosa-Schritt:** Astra schreibt w = f(q)v mit Grad f = a ≥ 1 und multipliziert mit q₁^b, b = k + 2 − a. Lean senkt den Grad schrittweise. Ist Grad f ≤ k + 1 − j, so ist q₁^{j+1} w = f′(q)v mit Grad f′ ≤ k + 1. Dann ist X₀^{j+1} f − f′ eine Relation vom Grad ≤ k + 2, also null, und es folgt Grad f ≤ k − j. Nach k + 1 Schritten ist f konstant. So braucht der Beweis den Begriff „Grad genau“ nicht.
  - Dass die Monomvektoren J aufspannen, folgt aus `higherClosure_gen` und der Abzählung `card_monIdx` = dim J.
- `gen_half_g_le_two_five`: die Hälfte g ≤ 2 für m ≥ 5. Für m ≥ 6 ist das der vorhandene Satz `gen_half_g_le_two'`. Für m = 5 läuft es so:
  - Die Schranken geben s = 6 und g = 2.
  - (AS) gibt C₃ = 0, weil 30 > 20 (`closure_bound`).
  - Nach (K) gilt dim C₂ ≥ s − 2g = 2 (`chain_lower`).
  - `finrank_chain_le_one` mit k = 2 gibt dim C₂ ≤ 1, Widerspruch.
- `gen_e_one_g_mem_five`: e = 1 und g ∈ {3, 4} für m ≥ 5.

**Ziel 1: Profilrechnung (`ThreeThreeSmall`).** Prüfung der Voraussetzungen `m ≥ 6` und `m ≥ 7` in den vorhandenen Sätzen:
- `arith_half` braucht m ≥ 6. Für m = 6 gilt die vorhandene Rechnung (k ≥ 3 aus 18 ≤ 4k + 7, dann 30 > 24). Für m = 5 versagt sie genau an der Kette (6, 4, 2, 0). Damit ist `gen_e_one_g_mem` für m = 6 schon gültig, für m = 5 braucht es §2.
- `lemmaA_33` hat keine Voraussetzung an m. `lemmaA_33_of_alg` braucht m ≥ 6 nur über `gen_e_one_g_mem`. `lemmaA_33_of_alg_five` ist derselbe Satz für m ≥ 5.
- `balance_rigid`, `l_le`, `genMat_rank_add_le` und `lemmaB` haben keine Voraussetzung an m.
- `gen_no_short_decomp` braucht m ≥ 7 nur in `arith_g34`. Für m ∈ {5, 6} lässt (B) mit t₀ = 4 − g die Fälle mit g = 3 übrig, so wie in Astras Tabelle.
- `arith_five`: Mit der Folgerung von §3, „t₀ ≤ 1 ⇒ 3m ≤ s₀ + m + 2“, haben die Relationen für m ≥ 5 keine Lösung (`omega`). Für m ≥ 5 schließt §3 allein schon jedes g ∈ {3, 4} bis auf m = 5, h = 5, g = 4 aus: aus s₀ = m + h − 2 folgt h ≥ m, und 2h ≤ m + 5 lässt nur m = 5 zu. Diesen letzten Fall schließt (B) aus, 15 > 8 + 0 + 1. Die Barriere (Z) wird nicht benutzt, wie in Astra §1 vermerkt.

**Ziel 3: Astra §3 ist nur zum Teil bewiesen.** Es steht als ausdrückliche Aussage `RowBoundOne K` in `ThreeThreeSmall`, in der Form von `lemmaB_mvPolynomial`. Die Aussage lautet: Für jede Zerlegung von ⟨3,3,m⟩ über K und jedes lineare π auf (X_K ⊗ Y_K)* gilt 3m ≤ dim ker π + m + 2, wenn die Zeilen an (1, z₁, z₂) über K(z₁, z₂) höchstens Rang 1 haben. Angebunden ist sie so:
- `psiL`, `retL`, `psiL_injective`: z_j ↦ x₀ⱼ/x₀₀ von K[z₁, z₂] nach K[x][x₀₀⁻¹] ist injektiv. Die Retraktion schickt x₀₀ ↦ 1, x₀ⱼ ↦ z_j und die übrigen Variablen auf 0.
- `genMat_map_alg`: Die Zeilen sind mit K-Algebrenhomomorphismen verträglich.
- `rank_Pgen_le`: Die Rangschranke `hgen` an der Karte p/p₀ aus `ThreeThreeLinkC` gibt dieselbe Schranke an (1, z₁, z₂) über K(z₁, z₂). Der Beweis geht über `rank_map_le_of_injective`.
- `gen_no_short_decomp_five_of`, `bound_algorithm_33_five_of`, `three_three_rank_ge_five_of`: 6m + 2 ≤ `YangBounds.tensorRank K 3 3 m` für m ≥ 5, **unter der Voraussetzung `RowBoundOne K`**.

Zur Form der Aussage: Astra §3 setzt t₀ = 1 voraus. `RowBoundOne` verlangt nur Rang ≤ 1 und schließt damit auch Rang 0 ein. Bei Rang 0 verschwinden alle Gᵢ, also ist Q₀ = 0, und Lemma B, Schritte 3–4, gibt dim Q ≤ ⌊m/3⌋ ≤ m + 2. In `ThreeThreeRowsOne` fällt dieser Fall unter die konstanten Faktoren (alle c_t = 0). Die projizierte Brent-Gleichung (1) gilt für jedes π, deshalb steht π in der Aussage frei.

**Ziel 3, zweiter Teil (`ThreeThreeRowsOne`).** Hier ist `RowBoundOne` auf eine engere Aussage `RowsDichotomy K` zurückgeführt, und der Fall konstanter Faktoren ist ganz bewiesen. Schreibweise wie in `ThreeThreeLemmaB`: D_t = π ∘ Φ_t auf V* ⊗ V = K^{3×3}, Q das Ziel von π.
- `finrank_range_le_of_factor`: Faktorisiert jedes D_t modulo eines beliebigen Teilraums Q₀ über die Spur, so gilt dim im π ≤ dim Q₀ + ⌊m/3⌋. Das ist Lemma B, Schritte 3–4, für beliebiges Q₀ (Astra §3.2, letzter Absatz). Der Beweis folgt der zweiten Hälfte von `ThreeThreeLemmaB.finrank_range_le`.
- `Q0sl`, `mkQ_phi_Q0sl`: Q₀ = Σ_t D_t(sl), und modulo Q₀ faktorisiert jedes D_t über die Spur.
- `exists_normal_form`: Aus D_t = c_t D_{r'} + tr(·) z_t folgt, dass die z_t das Bild von π aufspannen. Der Beweis benutzt die projizierte Brent-Gleichung (1) zweimal: an einem spurfreien ω mit D_{r'}(ω) ≠ 0 gibt sie Σ_t C_t c_t = 0, an ω₀ dann π(φ) = Σ_t φ(C_t) z_t.
  - **Abweichung von Astra:** Verschwindet D_{r'} auf sl, so gibt es kein solches ω. Dann ersetzt der Beweis c durch 0 und z_t durch c_t D_{r'}(ω₀) + z_t. Astra behandelt diesen Fall nicht eigens.
- `Mlam`, `phi_single`, `det_Mlam_eq_zero`: Für λ : Q → R mit λ(π(e₀ ⊗ e_y)) = 0 für alle y faktorisiert die 3×3-Matrix M_t(λ)_{ab} = λ(π(Φ_t(e_a ⊗ e_b))) durch eine 3×2-Matrix. Also ist det M_t(λ) = 0.
- `finrank_range_le_of_const`: Unter D_t = c_t D_{r'} + tr(·) z_t für alle t gilt dim im π ≤ m + 2. Das ist Astra §3.3.
  - **Abweichung von Astra:** Das generische H ist der Punkt Σ_j X_j h_j über dem Bruchkörper von K[X₁, …, X_d]. Dabei ist (h_j) eine Basis von E = {H ∈ Q* : H(π(e₀ ⊗ e_y)) = 0 für alle y}. Die Werte −z_t(H)/c_t mit c_t ≠ 0 sind Nullstellen des charakteristischen Polynoms von M_{r'}(H). Dieses Polynom hat Grad 3 und die Nullstelle 0. Also nehmen die z_t(H) mit c_t ≠ 0 höchstens zwei Werte ungleich 0 an. Daraus folgt dim (span der z_t) ≤ dim W + 2 ≤ m + 2, mit W = span π(e₀ ⊗ e_y).
- `finrank_range_le_of_dichotomy`: Aus „konstante Faktoren oder dim Q₀ ≤ 3“ folgt dim im π ≤ m + 2. Im zweiten Fall ist 3 + ⌊m/3⌋ ≤ m + 2.
- `RowsDichotomy K` (Definition, ein `Prop`): Haben die Zeilen an (1, z₁, z₂) über K(z₁, z₂) höchstens Rang 1, so sind die Faktoren konstant oder es gilt dim Q₀ ≤ 3. Das ist der Inhalt von Astra §3.1–3.2, ohne die Schlussrechnung. **Nicht bewiesen.**
- `rowBoundOne_of_dichotomy`: `RowsDichotomy K` ⇒ `RowBoundOne K`.
- `three_three_rank_ge_five_of_dichotomy`: 6m + 2 ≤ `YangBounds.tensorRank K 3 3 m` für m ≥ 5, **unter der Voraussetzung `RowsDichotomy K`**.

### E4.3 `#print axioms`

Ein Endsatz `three_three_plus_one_ge_five` ohne Voraussetzung existiert nicht (E4.5). Aus dem lokalen Lauf mit den Schritten des Workflows über die ganze Bauliste:
- „Build completed successfully (4747 jobs)“;
- `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=2078|nonstandard=0`.

Neue Einträge: `ThreeThreeEquality` 33 und `ThreeThreeSmall` 28, Sätze und von Lean erzeugte Hilfssätze. Das waren die Zahlen vor `ThreeThreeRowsOne`. Der zweite lokale Lauf mit `ThreeThreeRowsOne` gab „Build completed successfully (4749 jobs)“, `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=2107|nonstandard=0`. Dabei hatte `ThreeThreeRowsOne` 29 Einträge. Alle hängen höchstens von `propext`, `Classical.choice` und `Quot.sound` ab. Die tragenden Sätze:

| Satz | Axiome |
|---|---|
| `YangBounds.ThreeThree.euler_low` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_step_top` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.relation_zero_top` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.finrank_chain_le_one` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_half_g_le_two_five` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_e_one_g_mem_five` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.lemmaA_33_of_alg_five` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.psiL_injective` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.rank_Pgen_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.arith_five` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.gen_no_short_decomp_five_of` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.bound_algorithm_33_five_of` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.three_three_rank_ge_five_of` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.finrank_range_le_of_factor` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.exists_normal_form` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.phi_single` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.det_Mlam_eq_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.finrank_range_le_of_const` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.mkQ_phi_Q0sl` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.finrank_range_le_of_dichotomy` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.rowBoundOne_of_dichotomy` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.ThreeThree.three_three_rank_ge_five_of_dichotomy` | `propext`, `Classical.choice`, `Quot.sound` |

`RowBoundOne` und `RowsDichotomy` sind Definitionen (jeweils ein `Prop`), keine Axiome. Die Sätze mit `_of` nehmen sie als Voraussetzung. Den Toolchain-Stand und den Bauweg des lokalen Laufs beschreibt E3.3. Die Toolchain kam diesmal als Archiv von den GitHub-Releases, weil `release.lean-lang.org` im Netz der Sitzung gesperrt ist.

### E4.4 Actions-Lauf

Workflow „Lean build (erkundung n2n)“ auf Pull Request #1419:
- Lauf `49902361254` auf `6abc03d`: success. Das ist der Commit mit beiden Lean-Dateien und der ergänzten Bauliste. Alle fünf Jobs waren erfolgreich. Im Job „Build paket-stapleton and report axioms“:
  - „Build completed successfully (4747 jobs).“
  - `SORRY-COUNT|0`
  - `AXIOM-SUMMARY|theorems=2078|nonstandard=0`
- Lauf `49904665136` auf `37c2309`: success. Das ist der Commit mit `ThreeThreeRowsOne` und dem dritten Block der Bauliste. Alle fünf Jobs waren erfolgreich. Im Job „Build paket-stapleton and report axioms“:
  - „Build completed successfully (4749 jobs).“
  - `SORRY-COUNT|0`
  - `AXIOM-MODULE|YangBounds.ThreeThreeRowsOne|29`
  - `AXIOM-SUMMARY|theorems=2107|nonstandard=0`

### E4.5 Stand

Geliefert in der Reihenfolge des Auftrags, alles lokal ohne `sorry` gebaut und ungeprüft:
- **Ziel 2 (Astra §2):** vollständig, `finrank_chain_le_one` und `gen_half_g_le_two_five`.
- **Ziel 3 (Astra §3):** zum Teil. Bewiesen sind §3.3 (`finrank_range_le_of_const`), die Schlussrechnung von §3.2 (`finrank_range_le_of_factor` mit Q₀ = Σ_t D_t(sl)) und die Anbindung an `piQ`, an die Karte aus `ThreeThreeLinkC` und an Lemma B. Offen ist die Dichotomie `RowsDichotomy` aus §3.1–3.2:
  - der gemeinsame Polynomvektor G über K[z₁, z₂] mit Gᵢ = fᵢ G, die ggT-Kürzung im faktoriellen Ring und die Identifikation von Q₀ mit den Koeffizienten von G;
  - Grad 0 ist unmöglich;
  - bei Grad 1 gilt dim Q₀ ≤ 3 (schiefe Matrix);
  - bei Grad 2 sind die fᵢ konstant, und daraus folgt die Form D_t = c_t D_{r'} + tr(·) z_t, die `finrank_range_le_of_const` verlangt.

  Nach meiner Schätzung braucht das mehr als eine weitere Sitzung. Am meisten Arbeit machen der ggT in K[z₁, z₂] und die Gradbuchführung.
- **Ziel 1 (Profilrechnung):** vollständig unter `RowBoundOne` und damit unter `RowsDichotomy`, mit der Prüfung der Voraussetzungen an m (E4.2).
- **Ziel 4 (Endsatz):** nur bedingt, als `three_three_rank_ge_five_of_dichotomy` mit Voraussetzung `RowsDichotomy K`. Den Satz `three_three_plus_one_ge_five` ohne Voraussetzung, die Aussagen-Datei, die Lösungsdatei und die Comparator-Konfiguration habe ich nicht angelegt. Eine Lösungsdatei ließe sich ohne Beweis der Dichotomie nicht ohne `sorry` bauen.
- **Ende der Sitzung:** gegen 21:15 UTC nach der Uhr des Containers. Das liegt im Rahmen von zwei Sitzungsstunden.

Was der Prüfer ansehen sollte:
- Ob `gen_step_top` Fables (AS) für j = k + 2 trifft. Neu ist die Euler-Summe statt der Einzelvektoren ε′_c.
- Ob `RowBoundOne` Astra §3 trifft: Rang ≤ 1 an (1, z₁, z₂) über K(z₁, z₂), π beliebig, Schluss 3m ≤ dim ker π + m + 2.
- Ob `RowsDichotomy` genau das ist, was §3.1–3.2 liefert. Zu prüfen ist vor allem, ob der Fall Gᵢ = 0 für alle i und der Fall D_{r'}|sl = 0 unter „konstante Faktoren“ fallen.
- Ob `rank_Pgen_le` die Karte aus Etappe 3 korrekt auf die Karte (1, z₁, z₂) überträgt.
- Ob das generische H in `finrank_range_le_of_const` Astras „generisches H ∈ E“ ersetzt.

### E4.6 Hinweise für die Portierung

- **Abhängigkeitshülle.** Neue Importe aus Mathlib:
  - `ThreeThreeEquality`: `Mathlib.RingTheory.MvPolynomial.EulerIdentity` und `Mathlib.Algebra.MvPolynomial.NoZeroDivisors`, dazu `ThreeThreeClosure`;
  - `ThreeThreeSmall`: keine, nur `ThreeThreeEquality` und `ThreeThreeEnd`;
  - `ThreeThreeRowsOne`: `Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff` und `Mathlib.LinearAlgebra.Dual.Lemmas`, dazu `ThreeThreeSmall`.

  Die Hülle ist damit die aus E3.6 plus diese drei Dateien.
- **Namen.** Alle neuen Sätze liegen im Namensraum `YangBounds.ThreeThree`. Die Namen `psiL`, `retL`, `zEval`, `Mlam` und `Q0sl` sind neu. `retL` heißt nicht `rhoL`, weil `rhoL` in `ThreeThreeLinkC` schon vergeben ist.
- **Fortsetzung.** Ein weiterer Lauf kann `RowsDichotomy` in einer neuen Datei beweisen. Dann folgt der Endsatz mit `three_three_rank_ge_five_of_dichotomy` in einer Zeile. Dazu kommen eine Aussagen-Datei, eine Lösungsdatei und eine Comparator-Konfiguration nach dem Muster von Etappe 3.
- **Warnungen.** Alle drei neuen Dateien bauen ohne Warnung.

## Etappe 4b: Dichotomie und Endsatz ab m = 5 (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-opus-lean-333-etappe4b.md`. Außerhalb der Stufen, ungeprüft, kein Status. Prosa-Vorlage wie in Etappe 4: `erkundung/codex-astra-333-m5-m6.md` („Astra“), §3.1–3.2.

### E4b.0 Lesestand, Gelesenes, Abgrenzung

- **Lesestand:** `02d22491a3e438a583116fd5a039c7c160972179` (Merge von Pull Request #1422). Das ist der erste Commit auf der Hauptlinie von `main`, der die Auftragsdatei enthält. Die Datei selbst kam mit dem Commit `68e5716`. Mein Zweig `claude/bold-edison-h09n2x` geht von `02d2249` ab.
- **Gelesen:**
  - `CLAUDE.md` (in der Sitzung eingeblendet) und der Auftrag;
  - Astra §3 ganz, die Gegenlesung `erkundung/antigravity-gegenlesung-333-m5-m6.md` §3;
  - dieser Bericht ab „Etappe 3“ (E3 nur, soweit für Aussagen-Datei und Abgleich nötig);
  - aus dem Paket `ThreeThreeRowsOne` ganz, aus `ThreeThreeLemmaB` die Definitionen `Lmat`, `Bmat`, `phi`, `brent`, `ω₀`, `tau`, `genMat`, `Pgen` und `linearMap_eq_sum_single`, aus `ThreeThreeSmall` `RowBoundOne`, dazu `ThreeThreeStatements`, `ThreeThreeSolution` und `comparatorThreeThree.json`;
  - der Workflow `erkundung-n2n.yml` und das Hilfsskript `erkundung_pakete.py` (Bauliste, Achsenprüfung).
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und `versuche/`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- **Keine Subagenten, keine Fremdmodelle.** Jeder Rechenblock lag unter 30 Minuten. Die Toolchain kam wie in Etappe 4 als Archiv von den GitHub-Releases, der Mathlib-Cache über `lake exe cache get`. Lokal gebaut wurde in einer Kopie von `lean/` im Scratchpad. Das Staging-Skript schreibt nach `lean/YangBounds/` des Arbeitsbaums. Die dort einmal kopierten Dateien habe ich sofort in die Scratchpad-Kopie verschoben. Unter `lean/` ist nichts geändert oder committet.

### E4b.1 Neue Dateien

Alle neu unter `erkundung/format-npm/lean/paket-stapleton/`. Die Lean-Dateien beginnen mit `module`. Kein `native_decide`, keine eigenen Axiome, keine fremden Bibliotheken. `sorry` steht nur im Endsatz der Aussagen-Datei. Fertige Dateien sind nicht geändert, und unter `lean/` und an den Workflows ist nichts geändert. Die Bauliste `paket-stapleton-module.txt` ist am Ende um einen Block ergänzt: `ThreeThreeDichotomy` und `ThreeThreeFiveSolution`. Die Aussagen-Datei steht wie in Etappe 3 absichtlich nicht in der Bauliste.

| Datei | Zeilen | Inhalt | sha256 |
|---|---:|---|---|
| `ThreeThreeDichotomy.lean` | 548 | Astra §3.1–3.2: Beweis von `RowsDichotomy K` für jeden Körper, Schranke für m ≥ 5 ohne Voraussetzung | `df8427ee7e2f8d4452e83d435c3194f0b6a485036678703e77d22c6f6f6b3bff` |
| `ThreeThreeFiveStatements.lean` | 100 | Aussagen-Datei, `MatMulRank.three_three_plus_one_ge_five` mit `sorry` | `275cf439fa6bedb57b499e4c7a817d8a697731a9ef87829ac14fd03a39e7a605` |
| `ThreeThreeFiveSolution.lean` | 47 | Lösungsdatei, Beweis über `tensorRank_eq_yangBounds` | `aebb01ef8133ad7f55578c214fb6d6f3c98d3c395943f6a43d128ab1400ff669` |
| `comparatorThreeThreeFive.json` | 6 | Comparator-Konfiguration | `1f1f195019cd800b8009e36b7616092122cfa012f2fc72a080ae4e51640f62e4` |

### E4b.2 Ziel 1: Prüfung der Formulierung von `RowsDichotomy`

`RowsDichotomy K` sagt: Haben die Zeilen g_t = (D_t(p ⊗ τ₁), D_t(p ⊗ τ₂)) an p = (1, z₁, z₂) über K(z₁, z₂) höchstens Rang 1, so gibt es r', c, z mit D_t(ω) = c_t D_{r'}(ω) + tr(ω) z_t für alle t und ω, oder es gilt dim Q₀ ≤ 3 mit Q₀ = Σ_t D_t(ker tr).

Ergebnis: Die Formulierung trifft das, was Astra §3.1–3.2 liefert. Sie ist nicht zu stark. Sie ist in `ThreeThreeDichotomy` unverändert bewiesen, eine abgeschwächte Fassung war nicht nötig. Im Einzelnen:
- **Gᵢ = 0 für alle i** (Rang 0). Dann verschwinden alle Koeffizienten der Zeilen. Nach der Koeffizientenrechnung (E4b.3, Teil c) ist D_t(ker tr) = 0 für jedes t, also Q₀ = 0. Damit gilt der zweite Fall, dim Q₀ = 0 ≤ 3. Das deckt auch r = 0 ab. Dort gibt es kein r' : Fin r, und der erste Fall wäre leer. Die Begründung in E4.2, der Fall falle unter „konstante Faktoren (alle c_t = 0)“, stimmt nur für r ≥ 1. Der Beweis benutzt den zweiten Fall.
- **D_{r'}|sl = 0.** Im Beweis kommt dieser Fall nicht vor. Gewählt wird r' mit g_{r'} ≠ 0. Die Koeffizienten von g_{r'} sind Werte von D_{r'} auf ker tr, also ist D_{r'}|sl ≠ 0. Die Aussage selbst erlaubt jedes r'. `exists_normal_form` aus Etappe 4 deckt den Fall D_{r'}|sl = 0 ohnehin ab.
- **Astras Fallunterscheidung nach δ.** Bei δ = 2 liefert Astra konstante Faktoren, das ist der erste Fall. Bei δ = 1 liefert Astra dim Q₀ ≤ 3, das ist der zweite Fall. δ = 0 ist unmöglich. Mehr als diese Disjunktion wird in §3.3 nicht benutzt.
- **Q₀.** Astra sagt, Q₀ sei genau der Spann der Koeffizienten der Gᵢ. Gebraucht und bewiesen ist nur die Inklusion D_t(ker tr) ⊆ Spann der Koeffizienten von g_t.

### E4b.3 Ziel 2: Was formalisiert ist (`ThreeThreeDichotomy`)

Schreibweise wie in E4.2: R = K[z₁, z₂], D_t = π ∘ Φ_t, g_t ∈ R^{2N} die Zeile t, Q = K^N. Der Beweis bleibt in der Karte p = (1, z₁, z₂) und homogenisiert nicht.

a) **Minoren** (`minors_of_rank_le_one`): Rang ≤ 1 über einem Körper heißt, alle 2×2-Minoren verschwinden. Der Beweis geht über `rank_eq_finrank_span_row` und `finrank_le_one_iff`. Weil R → K(z₁, z₂) injektiv ist, gilt g_t(α) g_s(β) = g_t(β) g_s(α) schon in R.

b) **Gemeinsamer Vektor und ggT** (`exists_common_factor`, Astra §3.1). Der Satz ist allgemein für einen faktoriellen Integritätsring formuliert. Sei g_{r'} ≠ 0, d der ggT seiner Einträge und G = g_{r'}/d. Dann ist der ggT der Einträge von G eine Einheit (`Finset.extract_gcd`). Aus den Minoren folgt G(β₀) ∣ g_x(β₀) · G(α) für alle α, also G(β₀) ∣ g_x(β₀) · ggT(G) ∼ g_x(β₀) (`Finset.gcd_mul_left'`). Mit f_x = g_x(β₀)/G(β₀) gilt dann g_x = f_x G für jedes x. Mathlib hat für `MvPolynomial` keine globale `NormalizedGCDMonoid`-Instanz. Der Beweis baut sie lokal aus `UniqueFactorizationMonoid.strongNormalizationMonoid` und `UniqueFactorizationMonoid.toNormalizedGCDMonoid`. Die Instanz `UniqueFactorizationMonoid (MvPolynomial (Fin 2) K)` kommt aus Mathlib.

c) **Die Zeilen als Polynome** (`rowPoly`, `rowPoly_zero`, `rowPoly_one`, `cvec_r*`, `sl_mem`, `sl_mem_of_cvec`). `rowPoly D j k` ist definitionsgleich mit dem Eintrag von `genMat` (`genMat_eq_rowPoly` ist `rfl`). Ausgeschrieben gilt:
  - D(p ⊗ τ₁) = D(e₀₁) + z₁ D(e₁₁ − e₀₀) + z₂ D(e₂₁) − z₁² D(e₁₀) − z₁z₂ D(e₂₀);
  - D(p ⊗ τ₂) = D(e₀₂) + z₂ D(e₂₂ − e₀₀) + z₁ D(e₁₂) − z₂² D(e₂₀) − z₁z₂ D(e₁₀).

  Acht Koeffizienten liefern die Werte von D auf den sechs e_{ab} mit a ≠ b und auf e₁₁ − e₀₀ und e₂₂ − e₀₀. Diese acht Tensoren erzeugen ker tr über jedem Körper (`sl_mem`, mit ω₀₀ = −ω₁₁ − ω₂₂). Damit gilt: Liegen alle Koeffizientenvektoren von g_t in einem Teilraum T, so ist D_t(ker tr) ⊆ T. Das ist die benötigte Hälfte von Astras „Q₀ ist der Spann der Koeffizienten“.

d) **Grad** (`totalDegree_rowPoly`, `cross_rowPoly`, `totalDegree_cross`). Die Einträge von g_t haben Totalgrad ≤ 2. Ebenso hat z₁ g_t(τ₂) − z₂ g_t(τ₁) = D_t(p ⊗ (z₁e₂ − z₂e₁)) Totalgrad ≤ 2, obwohl die Faktoren z_j den Grad einzeln heben könnten. Das ist die entthomogenisierte dritte Komponente G₁₂ und ersetzt Astras Relation p₁G₂₃ − p₂G₁₃ + p₃G₁₂ = 0.

e) **Grad ≤ 1** (`span_low_degree`, Astra §3.2). Haben G₁ und G₂ Totalgrad ≤ 1 und hat z₁G₂ − z₂G₁ Totalgrad ≤ 1, so ist G = (a + b z₁, c + b z₂) mit a, b, c ∈ Q. Der Koeffizientenvergleich an z₁², z₂² und z₁z₂ gibt das in jeder Charakteristik. Alle Koeffizienten von G liegen also im Spann von a, b, c, und mit `cvec_mul_mem` auch alle Koeffizienten von f·G für jedes f ∈ R. Das ist die schiefe Matrix aus Astra §3.2 in der Karte.

f) **Die Dichotomie** (`rowsDichotomy : RowsDichotomy K` für jeden Körper K). Die Fälle:
  - alle g_t = 0: zweiter Fall, Q₀ = 0 (E4b.2);
  - sonst r' mit g_{r'} ≠ 0 und g_x = f_x G nach b).
    - Alle f_x haben Totalgrad 0: Dann ist f_x = C(c_x), c_{r'} ≠ 0 und g_x = (c_x/c_{r'}) g_{r'}. Mit c) für D_x − (c_x/c_{r'}) D_{r'} (`rowPoly_sub_smul`, `sl_eq_of_cvec`) verschwindet D_x − (c_x/c_{r'}) D_{r'} auf ker tr. Mit z_x = D_x(ω₀) − (c_x/c_{r'}) D_{r'}(ω₀) folgt D_x = (c_x/c_{r'}) D_{r'} + tr(·) z_x. Das ist der erste Fall.
    - Ein f_x hat Totalgrad ≥ 1: Dann ist f_x ≠ 0. Nach `totalDegree_mul_of_isDomain` und d) haben die Einträge von G und z₁G₂ − z₂G₁ Totalgrad ≤ 1. Nach e) und c) ist D_t(ker tr) ⊆ Spann(a, b, c) für jedes t, also dim Q₀ ≤ 3. Das ist der zweite Fall.

**Abweichungen von Astra.**
- Es gibt keinen homogenen Grad δ. Unterschieden wird danach, ob alle Faktoren f_x konstant sind. Der Grund: In der Karte ist der Totalgrad von G nicht δ. Ein Faktor p₀ des homogenen ggT verschwindet beim Entthomogenisieren. Die Unterscheidung „f konstant oder nicht“ braucht diesen Vergleich nicht.
- „Grad 0 ist unmöglich“ wird nicht gebraucht. Ein in der Karte konstantes G fällt unter e) mit b = 0.
- Die Relation p₁G₂₃ − p₂G₁₃ + p₃G₁₂ = 0 wird durch die Gradschranke für z₁G₂ − z₂G₁ ersetzt (d).
- Der ggT wird über alle 2N Einträge von g_{r'} gebildet, in festen Koordinaten von Q = K^N, wie bei Astra.

g) **Endsatz ohne Voraussetzung** (`three_three_rank_ge_five`): 6m + 2 ≤ `YangBounds.tensorRank K 3 3 m` für m ≥ 5, aus `three_three_rank_ge_five_of_dichotomy K (rowsDichotomy K)`.

### E4b.4 Ziel 3: Endsatz, Aussagen-Datei, Lösungsdatei, Comparator

- `ThreeThreeFiveStatements.lean` enthält den Satz des Auftrags wörtlich: `MatMulRank.three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) : 6 * m + 2 ≤ tensorRank K 3 3 m`, mit `sorry`. Die Datei ist aus `ThreeThreeStatements.lean` abgeleitet. `diff` zeigt nur Kopf- und Grenzentext, den Satznamen und `7 ≤ m` → `5 ≤ m`. Der Block der gemeinsamen Definitionen ist zeichengleich mit `lean/MatMulRank/Definitions.lean` (`diff` leer), und die Imports sind dieselben (`diff` leer).
- `ThreeThreeFiveSolution.lean` beweist ihn mit `rw [tensorRank_eq_yangBounds]` und `YangBounds.ThreeThree.three_three_rank_ge_five`, nach dem Muster von `ThreeThreeSolution.lean`. Die Brücke ist dieselbe, eine neue Brücke gibt es nicht.
- **Aussagen-Abgleich** wie in E3.2. Ich habe lokal zwei Prüfdateien im Scratchpad übersetzt, eine mit `import YangBounds.ThreeThreeFiveStatements`, eine mit `import YangBounds.ThreeThreeFiveSolution`. Beide enthielten `set_option pp.all true`, `#check @MatMulRank.three_three_plus_one_ge_five`, `#print MatMulRank.BilinearAlgorithm` und `#print MatMulRank.tensorRank`. Die beiden Ausgaben (je 385 Zeilen) sind gleich (`diff` leer). Die Aussagen-Datei warnt wie erwartet nur in Zeile 96 vor `sorry`.
- **Comparator-Konfiguration** `comparatorThreeThreeFive.json`, nach `comparatorThreeThree.json`: Challenge `YangBounds.ThreeThreeFiveStatements`, Solution `YangBounds.ThreeThreeFiveSolution`, Satz `MatMulRank.three_three_plus_one_ge_five`, erlaubte Axiome `propext`, `Quot.sound`, `Classical.choice`. Den Comparator selbst habe ich nicht ausgeführt. `comparator.yml` liest nur Dateien unter `lean/`.

### E4b.5 `#print axioms` des Endsatzes

Aus dem lokalen Bau (Ausgabe der Zeile `#print axioms` in der Lösungsdatei):

```
'MatMulRank.three_three_plus_one_ge_five' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Achsenprüfung des Workflows (`gen-axioms`, `axiom-report`) habe ich lokal für die beiden neuen Module der Bauliste laufen lassen: `AXIOM-SUMMARY|theorems=57|nonstandard=0`. Darunter sind `YangBounds.ThreeThree.rowsDichotomy`, `YangBounds.ThreeThree.three_three_rank_ge_five` und `MatMulRank.three_three_plus_one_ge_five`, alle mit höchstens `propext`, `Classical.choice` und `Quot.sound`. Alle drei neuen Lean-Dateien bauen lokal ohne Warnung, bis auf die erwartete `sorry`-Warnung der Aussagen-Datei.

### E4b.6 Actions-Lauf

Workflow „Lean build (erkundung n2n)“ auf Pull Request #1423:
- Lauf `49910452984` auf `2a59e70`: success. Das ist der Commit mit den Lean-Dateien, der Comparator-Konfiguration und der ergänzten Bauliste. Der Runner baute den Merge-Commit `92fa76e` des Pull Requests. Alle fünf Jobs waren erfolgreich. Im Job „Build paket-stapleton and report axioms“:
  - „Build completed successfully (4753 jobs).“
  - `SORRY-COUNT|0`
  - `AXIOM-MODULE|YangBounds.ThreeThreeDichotomy|56`
  - `AXIOM-MODULE|YangBounds.ThreeThreeFiveSolution|1`
  - `AXIOM-RESULT|YangBounds.ThreeThreeFiveSolution|MatMulRank.three_three_plus_one_ge_five|propext,Classical.choice,Quot.sound|STANDARD`
  - `AXIOM-RESULT|YangBounds.ThreeThreeDichotomy|YangBounds.ThreeThree.rowsDichotomy|propext,Classical.choice,Quot.sound|STANDARD`
  - `AXIOM-SUMMARY|theorems=2164|nonstandard=0`
  - In den Warnungen des Logs kommen die drei neuen Dateien nicht vor.

  Der Bericht selbst kam mit einem späteren Commit. Er ändert keine Lean-Datei.

### E4b.7 Stand

Geliefert, lokal ohne `sorry` gebaut und ungeprüft:
- **Ziel 1:** Die Formulierung `RowsDichotomy` trifft Astra §3.1–3.2 und ist nicht zu stark (E4b.2). Eine Abschwächung war nicht nötig. Die Begründung für Rang 0 in E4.2 ist zu korrigieren: bei r = 0 greift der zweite Fall.
- **Ziel 2:** `RowsDichotomy K` ist für jeden Körper K bewiesen (`rowsDichotomy`), auf einem eigenen Weg in der Karte (E4b.3).
- **Ziel 3:** Endsatz `MatMulRank.three_three_plus_one_ge_five` mit Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration und Aussagen-Abgleich.

Was der Prüfer ansehen sollte:
- ob `rowsDichotomy` wirklich `RowsDichotomy K` aus `ThreeThreeRowsOne` beweist, ohne zusätzliche Voraussetzung;
- ob die Fallunterscheidung „alle f_x konstant oder nicht“ Astras δ-Unterscheidung vollständig ersetzt (E4b.3, Abweichungen);
- ob die Aussagen-Datei den Satz des Auftrags wörtlich trifft und ihr Definitionsblock mit `lean/MatMulRank/Definitions.lean` übereinstimmt;
- die übrigen Prüfpunkte aus E4.5, besonders `RowBoundOne`, `rank_Pgen_le` und `finrank_range_le_of_const`. Der Endsatz hängt an ihnen.

### E4b.8 Hinweise für die Portierung

- **Abhängigkeitshülle.** Die Hülle ist die aus E4.6 plus `ThreeThreeDichotomy` und `ThreeThreeFiveSolution`. Neue Importe aus Mathlib in `ThreeThreeDichotomy`:
  - `Mathlib.RingTheory.Polynomial.UniqueFactorization`;
  - `Mathlib.RingTheory.UniqueFactorizationDomain.GCDMonoid`;
  - `Mathlib.Algebra.GCDMonoid.Finset`;
  - `Mathlib.Algebra.MvPolynomial.NoZeroDivisors`.

  `ThreeThreeFiveSolution` importiert `MatMulRank.Definitions`, `MatMulRank.Solution` und `YangBounds.ThreeThreeDichotomy`.
- **Namen.** Alle neuen Sätze liegen im Namensraum `YangBounds.ThreeThree`, der Endsatz in `MatMulRank`. Neu sind unter anderem `rowPoly`, `cvec`, `sl_mem`, `mon_cases`, `span_low_degree`, `minors_of_rank_le_one`, `exists_common_factor`, `rowsDichotomy` und `three_three_rank_ge_five`. Im Paket gibt es `cvec` auch in `PlusOneDual`, in einem anderen Namensraum. Der Bau mit beiden zusammen geht durch. `exists_common_factor` gibt es auch in `erkundung/n2n/lean/paket-425/B425Lines.lean`. Vor einer Portierung in den Hauptbaum sind die Namensräume dort zu prüfen. `lean/` enthält heute keinen Namensraum `ThreeThree`.
- **Aussagen-Datei.** Die Aussagen-Datei hat einen anderen Satznamen als `ThreeThreeStatements.lean`. Beide Lösungsdateien lassen sich nebeneinander bauen.
- **Warnungen.** Die drei neuen Lean-Dateien bauen ohne Warnung, außer der `sorry`-Warnung der Aussagen-Datei.
