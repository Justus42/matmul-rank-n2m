Außerhalb der Stufen, ungeprüft, kein Status.

# Der binäre Frobenius-Schritt bei m = 10, 11, 12 (Länge 5m − 1)

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/a10-a12/auftrag-opus-binaerer-schritt-m10-12.md`. **Lesestand:** `main` bei `f94cff0b08f5c392dc7e4e0f721bc679da100208`, dem ersten Commit mit dem Auftrag. Gearbeitet habe ich am späteren Stand `cfad04eb3cd8bff75ae98c58fe731994aa4e489d`; alle unten genannten Dateien sind zwischen beiden Ständen unverändert (`git diff`). Keine Subagenten, keine Fremdmodell-Anfragen. Eigene Rechnungen: drei Blöcke, jeder unter 30 Minuten (Anhang A).

**Belegarten.** *hergeleitet* (eigene Herleitung in diesem Text), *nachgerechnet* (eine fremde Herleitung oder Zählung, die ich selbst nachvollzogen oder neu ausgeführt habe), *übernommen (Quelle)* (mit Dateipfad, nicht nachgeprüft). „Lean“ heißt: ein Satz im Lean-Quelltext, Fundstelle angegeben; gebaut habe ich nichts.

**Gelesen.** Die Eingänge des Auftrags, dazu `erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md` §1 (der in der Fano-Gegenlesung unter Punkt 2 gegengelesene Bericht), `erkundung/chatgpt-m12-defektreduktion.md` (§3, §4.1, §7, Anhang), `erkundung/char2-allgemein/claude/fable-gegenlesung-restprofile-9-11.md`, `versuche/V-A10-Q4-wurzelwerte.md` und `versuche/V-A10-A11-parameterbueschel.md`. Lean: `SlopeFrame.lean` (`exists_moving_frame`, `Moves`), `SlopeDimensions.lean` (`n`, `s`, `slope_dimension_identities`), `SlopeRestProfiles.lean`, `FamDefs.lean` (`V0`), `S8KppAnwendung.lean` (`f0N`, `qVec_linearIndependent`, `finrank_Jspace`), `S4BedingterAusschluss.lean` (`aVec`, `qVec`, `Jspace`), `K327Defs.lean` (`scaleAlg`), `YangN3Teil2.lean` (`changeBasis`), `FamFrame.lean` (`frame_gen`), `K327LemmaA.lean` (`lemmaA_with_factor`, nur Signatur). Rechenbausteine: `erkundung/katalog-export/bausteine/` (Hopcroft–Kerr-Blöcke, `terms13`, `binaryTerms16`).

## Kurzantwort

1. **Der Schritt gilt bei m = 10, 11, 12 wörtlich** (hergeleitet, §1–§2). Er benutzt weder m = 13 noch q, ℓ, k, |Y|, |Ω| oder r. Von m hängt nur die Folgerung 2n ≤ m ab, über dim J = m.
2. **Er liefert über F₂ mehr als s = 0** (hergeleitet, §1.3). Die Abbildung (y₀, y₁, y₂) ↦ J(y₀) + a₁²J(y₁) + a₂²J(y₂) ist injektiv. Damit verschwindet der Diagonalkern D_H = ker[H | a₁²H | a₂²H], und mit ihm der Charakteristik-2-Verlust δ_T.
3. **Die Rahmenbedingung (v^{[2]})ᵀw ≠ 0 ist im bewegten Rahmen von Lean automatisch erfüllt** (hergeleitet, §2.2). Die in der Fano-Gegenlesung vorgeschlagene Reparatur über `lemmaA_with_factor` ist für diesen Weg nicht nötig.
4. **Folgen über F₂** (Tabelle unten):
   - B₁₀ fällt, ebenso B₁₁, C₁₁ und D₁₂–J₁₂. Für den Wegfall genügen DIM2 (Lean) und s = 0.
   - A₁₀ bleibt nur mit L = 18. Der Zweig L = 17 fällt, und mit ihm die ganze Frobenius-Kette Gemini → Dot → Opus #1452–#1494 (für F₂, nicht für andere Körper der Charakteristik 2).
   - B₁₂ fällt zusätzlich über L = 6n = 24 > dim S = 23.
   - Es bleiben A₁₀ (L = 18); A₁₁ (L = 18) und E₁₁; A₁₂ (L = 18) und C₁₂.
5. **Wo der Schritt bricht:** Über F_{2^k} mit k ≥ 2 und über jedem Körper ungerader Charakteristik. Die Stelle ist λ² = α(x^{[2]}(v^{[2]})ᵀ), die F₂-Koeffizienten verlangt. Eine Reparatur über höhere Frobenius-Potenzen trägt in den Restprofilen nichts (§4).

## Tabelle

„F₂“ heißt: Zerlegung mit Koeffizienten in F₂. „char 2“ heißt: beliebiger Körper der Charakteristik 2. „vorher“ ist der Stand nach `chatgpt-restprofile-9-11.md` §10, `chatgpt-m12-defektreduktion.md` §7 und `opus-bestandsaufnahme-a10-a12.md` §2–§5. Die Zahlen in Klammern sind Hilfstupel der Aufzählungsskripte, keine Verfahren.

| m | Profil (v,g,d,e,h*,n,s) | Charakteristik | Lage vorher | Lage nachher | Beleg |
|---|---|---|---|---|---|
| 10 | A₁₀ (3,0,0,0,2,3,0) | F₂ | offen, L ∈ {17, 18} (2 Hilfstupel) | offen, nur L = 18 (1 Hilfstupel, (k_H, L) = (9, 18)) | hergeleitet (§1.3, §3.3) mit übernommener Diagonalreduktion; nachgerechnet (Skript, Anhang A2) |
| 10 | A₁₀ | char 2 allgemein | offen, L ∈ {17, 18} | unverändert | §4 |
| 10 | B₁₀ (3,0,1,0,0,4,1) | F₂ | offen, 140 Hilfstupel; Ausschluss nur in Prosa ohne Gegenlesung (Astra #1418) | fällt (s = 1 ≠ 0) | hergeleitet (§1.2, §3.1) |
| 10 | B₁₀ | char 2 allgemein | wie vorher | unverändert | §4 |
| 10 | C₁₀ (4,1,0,0,0,4,0) | alle | leer (k_H = 12 > m) | leer; überlebt den Schritt (s = 0, 2n = 8 ≤ 10), fällt wie vorher | übernommen (`chatgpt-restprofile-9-11.md` §2) |
| 11 | A₁₁ (3,0,0,0,3,3,0) | F₂ | offen, L ∈ {17, 18} | offen, nur L = 18 | wie A₁₀ |
| 11 | B₁₁ (3,0,1,0,1,4,1) | F₂ | offen, 384 | fällt (s = 1) | hergeleitet |
| 11 | C₁₁ (3,1,1,0,0,5,2) | F₂ | offen, 2163 | fällt (s = 2) | hergeleitet |
| 11 | D₁₁ (4,0,0,1,0,4,0), F₁₁ (4,1,0,0,1,4,0) | alle | leer (k_H = 12 > m) | leer; überleben den Schritt, fallen wie vorher | übernommen (ebenda §2) |
| 11 | E₁₁ (4,0,1,0,0,4,0) | F₂ | offen, 397 | offen, 306 (δ_T = 0) | Schritt greift nicht (s = 0, 2n = 8 ≤ 11); Zählung nachgerechnet mit übernommenem δ_T ≤ dim D_H (Anhang A2) |
| 11 | B₁₁, C₁₁, A₁₁, E₁₁ | char 2 allgemein | wie vorher | unverändert | §4 |
| 12 | A₁₂ (3,0,0,0,4,3,0) | F₂ | offen, L ∈ {17, 18} | offen, nur L = 18 | wie A₁₀; Diagonalreduktion übernommen aus `chatgpt-m12-defektreduktion.md` §4.1 |
| 12 | B₁₂ (4,0,0,1,1,4,0) | F₂ | offen, nur char 2, (k_H, L) = (12, 23) | fällt (L = 24 > dim S = 23) | hergeleitet (§3.4) mit übernommener Diagonalreduktion; nachgerechnet (Anhang A3) |
| 12 | C₁₂ (4,0,1,0,1,4,0) | F₂ | offen, 583 | offen, 583 (Skript ohne δ_T-Term, keine Änderung codiert) | Schritt greift nicht; nachgerechnet (Anhang A3) |
| 12 | D₁₂–J₁₂ (s = 1, 2, 2, 1, 2, 3) | F₂ | offen | fallen (s ≠ 0) | hergeleitet |
| 12 | alle | char 2 allgemein | 9 Profile | unverändert | §4 |
| 10–12 | alle | 2 ≠ 0 | wie vorher | unverändert | Der Schritt braucht Charakteristik 2 |

**Zusammengefasst über F₂:** m = 10: A₁₀ (L = 18). m = 11: A₁₁ (L = 18), E₁₁. m = 12: A₁₂ (L = 18), C₁₂. Das sind 1/2/2 Profile statt 1/2/3, wie die Bestandsaufnahme §8.2 erwartete. Der Unterschied ist B₁₂, und dazu kommt in allen A-Profilen der Wegfall von L = 17.

## 1. Der Schritt in allgemeiner Form

### 1.1 Daten und Lemma

**Hergeleitet.** Gegeben sei eine Zerlegung von ⟨3,2,m⟩ der Länge r über F₂ mit Termen (α_t, β_t, C_t). Nach Basiswechsel zu einem Körper K ⊇ F₂ sei ein Rahmen gewählt: eine Basis x₀, x₁, x₂ von K³, ein v ∈ K², ein w ≠ 0 mit vᵀw = 0. Setze

- λ_{i,t} = α_t(x_i vᵀ), mit λ_{0,t} ≠ 0 für alle t (das ist (SC) vor dem Skalieren),
- a_i = (λ_{i,t}/λ_{0,t})_t, also a₀ = 1,
- J(y) = (β_t(w yᵀ))_t für y ∈ K^m,
- κ = (v^{[2]})ᵀw, wobei ^{[2]} das Quadrieren der Einträge ist.

**Lemma F.** Ist κ ≠ 0, dann gilt für y₀, y₁, y₂ ∈ K^m:

  J(y₀) + a₁²·J(y₁) + a₂²·J(y₂) = 0 (koordinatenweise Produkte) ⇒ y₀ = y₁ = y₂ = 0.

**Beweis.** Multipliziere die t-te Koordinate mit λ_{0,t}²:

  Σ_i λ_{i,t}² β_t(w y_iᵀ) = 0 für jedes t.

Die α_t haben Koeffizienten in F₂, und char K = 2. Also gilt λ_{i,t}² = α_t(x_i vᵀ)² = α_t((x_i vᵀ)^{[2]}) = α_t(x_i^{[2]} (v^{[2]})ᵀ). Multipliziere mit C_t und summiere über t. Die Brent-Identität Σ_t α_t(A) β_t(B) C_t = AB gilt über K und gibt

  Σ_i x_i^{[2]} (v^{[2]})ᵀ w y_iᵀ = κ · Σ_i x_i^{[2]} y_iᵀ = 0.

Die Vektoren x₀^{[2]}, x₁^{[2]}, x₂^{[2]} sind linear unabhängig. In Charakteristik 2 ist nämlich det(X^{[2]}) = det(X)², denn jedes Monom der Determinante wird quadriert und die Vorzeichen fallen weg. Das gilt auch über einem nicht perfekten Körper. Wegen κ ≠ 0 sind alle y_i = 0. ∎

Eine Bemerkung zur Reichweite: Binär müssen nur die α_t sein. β_t und C_t dürfen beliebig in K liegen. Termweise Skalierungen (α_t ↦ c_t α_t, C_t ↦ C_t / c_t) ändern a_i nicht.

### 1.2 Folgerungen für H und V₀

Es sei H = J ∩ a₁⁻¹J ∩ a₂⁻¹J (Lean `S8.f0N`) und V₀ = {h ∈ H : a₁h, a₂h ∈ H} (Lean `Fam.V0`). Es sei n = dim H, s = dim V₀ (Lean `Slope.n`, `Slope.s` in `SlopeDimensions.lean`, Z. 35 und 38).

**Hergeleitet (F1).** H ∩ a₁⁻¹H = 0. Ist h = J(y) ∈ H und a₁h ∈ H, dann liegt a₁(a₁h) in J, also a₁²J(y) = J(y″). Lemma F mit (y₀, y₁, y₂) = (y″, y, 0) gibt y = 0. Ebenso für a₂.

**Hergeleitet (F2).** s = 0, denn V₀ ⊆ H ∩ a₁⁻¹H.

**Hergeleitet (F3).** 2n ≤ m. Die Multiplikation mit a₁ ist auf H injektiv: aus a₁h = 0 ∈ H folgt h ∈ H ∩ a₁⁻¹H = 0. Ihr Bild a₁H liegt in J und schneidet H nur in 0. Also gilt 2n ≤ dim J = m (Lean `S8.finrank_Jspace`, für jedes m).

Das ist der Schritt aus `chatgpt-3213-binaer-14er-fanokern.md` §1 in der J-Form. Die y-Form der Quelle, T_i: N → U/N injektiv, ist dieselbe Aussage: y ∈ N mit T_i y ∈ N erzwingt y = 0.

### 1.3 Folgerung für den Diagonalkern

**Hergeleitet (F4).** D_J := ker[J | a₁²J | a₂²J] = 0, also auch D_H := ker[H | a₁²H | a₂²H] = 0. Das ist Lemma F selbst, denn J(·) ist injektiv (Lean `S8.qVec_linearIndependent`).

**Was daraus folgt.**
- **Übernommen** (`chatgpt-restprofile-9-11.md` §0, letzter Absatz): δ_T ≤ dim D_H. Über F₂ ist also δ_T = 0, der Diagonalverlust aus (4) dort verschwindet.
- **Übernommen** (`chatgpt-restprofile-9-11.md` §2.1, Absatz nach (8); dasselbe in `chatgpt-m12-defektreduktion.md` §4.1). In Charakteristik 2 mit d = 0 und s = 0 ist jeder quadratische Kernvektor in K₂(H) rein diagonal, liegt also in D_H. Dieser Schritt ist von Fable gegengelesen und nachgerechnet (`claude/fable-gegenlesung-restprofile-9-11.md`, Zeile „3b. Kern rein diagonal“). Fable nennt als Eingaben die Fehlerfreiheit, die Θ-Injektivität auf J³₀ und s = 0.
- **Hergeleitet.** Über F₂ ist in jedem Profil mit d = 0 also K₂(H) = 0 und L = dim HP₂ = 6n.

Die beiden Wege zu L = 18 bei n = 3 (über (4) mit δ_T = 0, oder über die Diagonalreduktion) sind unabhängig. Jeder braucht einen übernommenen Prosaschritt.

## 2. Frage 1: Voraussetzungen einzeln

### 2.1 Liste

| Voraussetzung | Benutzt m = 13 oder q, ℓ, k, \|Y\|, \|Ω\|, r? | Gilt bei m = 10, 11, 12? | Beleg |
|---|---|---|---|
| Charakteristik 2, ursprüngliche α_t über F₂ | nein | ja, für jede Zerlegung über F₂ | hergeleitet |
| λ_{0,t} ≠ 0 für alle t (SC, keine Nullform) | nein | ja. Eine Nullform gäbe eine Zerlegung der Länge 5m − 2. Die Schranke 5m − 1 gilt über jedem Körper (B-043 für m = 10, 11; B-036/B-040 für m = 12). Zudem streicht der Lean-Weg Nullterme ohnehin (`YangN3Teil2.removeZeroAlpha`). | übernommen (`erkundung/stand.yml`, Z. 477–479, wie in der Bestandsaufnahme §2.1, §4.1) |
| Rahmen mit vᵀw = 0 und κ ≠ 0 | nein | ja, im bewegten Rahmen automatisch | hergeleitet, §2.2 |
| x₀, x₁, x₂ Basis | nein | ja | Basiswechsel `changeBasis` |
| J(·) injektiv | nein | ja | Lean `S8.qVec_linearIndependent`, `{m r}` |
| dim J = m | nur über „2n ≤ m“ | ja | Lean `S8.finrank_Jspace`, `{m r}` |
| Brent-Identität über der Erweiterung | nein | ja | `BilinearAlgorithm.correct`, `baseChange` |
| n, s des Schritts = n, s der Profillisten | nein | ja: beide sind dim `f0N` und dim `V0` desselben bewegten Rahmens | hergeleitet aus den Definitionen (`SlopeDimensions.lean`, Z. 35, 38; `chatgpt-restprofile-9-11.md` §0: H = J ∩ a₁⁻¹J ∩ a₂⁻¹J, W = V₀) |

Die Zahlen q = 12, ℓ, k, |Y| = 50 und |Ω| = 14 kommen in Bericht 1 nur in der Profilbilanz (§1, erster Absatz) und im Paarzwang (§2) vor, nicht im Frobenius-Schritt. Auch die Länge r = 64 geht nicht ein. **Nachgerechnet**, Zeile für Zeile in `chatgpt-3213-binaer-14er-fanokern.md` §1, zweiter Absatz.

### 2.2 Die Rahmenbedingung im bewegten Rahmen

**Übernommen (Lean-Quelltext).** Die Restprofile werden im bewegten Rahmen M gebildet (`chatgpt-restprofile-9-11.md` §0: „Unendlicher bewegter SC/FE-Rahmen F = k(z)“). In Lean entsteht er so (`SlopeRestProfiles.lean`, `yang_plus_one_seventeen_algorithm_length`):
1. `baseChange` nach k = RatFunc K;
2. `frame_gen` mit einem Basiswechsel (S₀, T₀) über k und Skalierung;
3. `exists_moving_frame`: Scherung T = [[1, z], [0, 1]] über k(z), dann erneut Skalierung.

`changeBasis` setzt α′(A) = α(S·A·T), β′(B) = β(T⁻¹B). `scaleAlg` ändert β nicht.

**Hergeleitet.** In den ursprünglichen Koordinaten ist dann:
- e_{i0} von M gleich x_i v(z)ᵀ, mit x_i = S₀e_i und v(z)ᵀ = Zeile 0 von T_sh T₀, also v(z) = p + z·q. Dabei sind p, q die beiden Zeilen von T₀ (transponiert) und linear unabhängig.
- e_{1k} von M gleich w(z) e_kᵀ mit w(z) = (T_sh T₀)⁻¹ e₁, also v(z)ᵀw(z) = 0.

Das passt zu `Moves.a_eq` und `Moves.q_eq` (aVec M i = shearedA_i / shearedA_0, qVec M = q − z·p).

In Charakteristik 2 ist w ∝ (v₂, v₁), also κ ∝ v₁v₂(v₁ + v₂) (Anhang B2). Jeder der drei Faktoren ist ein Polynom vom Grad ≤ 1 in z:
- v₁(z) ≡ 0 hieße p₁ = q₁ = 0, also p, q ∈ K·e₂, abhängig.
- v₂(z) ≡ 0 entsprechend mit e₁.
- v₁ + v₂ ≡ 0 hieße p, q ∈ K·(1, 1), ebenfalls abhängig.

Also ist κ ≠ 0 in k(z). Dazu braucht man keine Zusatzwahl in `frame_gen`. Die Bedingung λ_{0,t} ≠ 0 ist `Moves.a0_ne_zero`.

**Folgerung.** Für jede Zerlegung über F₂ ist im bewegten Rahmen M von Lean s M = 0 und 2·n M ≤ m (F1–F3), dazu D_H = 0 (F4). Eine weitere Konstantenerweiterung k(z) ⊆ k′(z), wie sie die Prosa „bei Bedarf“ vornimmt, ändert daran nichts: Die α_t bleiben binär, und Dimensionen bleiben gleich.

Die Fano-Gegenlesung (Punkt 1, „Reparatur“) empfahl für den Rahmen aus `frame_gen` den Weg über `lemmaA_with_factor`. Für einen Rahmen ohne Scherung bleibt das richtig. Für den bewegten Rahmen, in dem die Profile leben, ist es überflüssig.

## 3. Frage 2: Was von den Restprofilen über F₂ bleibt

### 3.1 Nur aus Lean und dem Schritt

**Hergeleitet.** Lean liefert für M:
- DIM1/DIM2 (`slope_dimension_identities`): x = v + g + 2d + 2e + h* und 5s = 3m − 8x + 10g + 15d + 15e + 5h*;
- Nichtnegativität (`koszul_defects_nonneg`).

Bei r = 5m − 1 ist x = m − 5, und DIM2 wird zu s = 3 − v + g + d + e (Bestandsaufnahme, Anhang B1, nachgerechnet). Mit s = 0 aus dem Schritt folgt:

  v = n = 3 + g + d + e,  h* = m − 8 − 2g − 3d − 3e ≥ 0.

Die Aufzählung (Anhang A2, gerechnet) gibt:

| m | Profile mit s = 0 aus DIM1/DIM2 | 2n ≤ m |
|---|---|---|
| 10 | A₁₀ (3,0,0,0,2,3,0), C₁₀ (4,1,0,0,0,4,0) | beide erfüllt |
| 11 | A₁₁, D₁₁, E₁₁, F₁₁ | alle erfüllt |
| 12 | A₁₂ (3,0,0,0,4,3,0), B₁₂ (4,0,0,1,1,4,0), C₁₂ (4,0,1,0,1,4,0), (4,1,0,0,2,4,0), (5,2,0,0,0,5,0) | alle erfüllt |

Die Bedingung 2n ≤ m schneidet bei m = 10–12 nichts ab. Wirksam ist allein s = 0.

**Hergeleitet.** Jedes Profil mit s ≥ 1 fällt über F₂, und zwar ohne die Profilaufzählung von ChatGPT: DIM2 und s = 0 lassen es gar nicht zu. Das betrifft B₁₀; B₁₁, C₁₁; D₁₂, E₁₂, F₁₂, G₁₂, H₁₂, J₁₂.

**Insbesondere fällt B₁₀ über F₂.** Das hängt nicht an Astra #1418 und nicht an den Hilfstupeln.

### 3.2 Die Profile mit s = 0, die schon vorher leer waren

**Übernommen (`chatgpt-restprofile-9-11.md` §2; `chatgpt-m12-defektreduktion.md` §3).** Bei d = 0 ist HP₁ = H ⊕ a₁H ⊕ a₂H, also k_H = 3n ≤ m. Damit fallen C₁₀, D₁₁, F₁₁ (3n = 12 > m) und (5,2,0,0,0,5,0) bei m = 12 (15 > 12). Der Schritt ändert daran nichts.

Bei m = 12 erfüllt (4,1,0,0,2,4,0) die Ungleichung 3n = 12 ≤ 12. Es fällt in Charakteristik 2 nach `chatgpt-m12-defektreduktion.md` §7 durch den Büschelfilter. Über F₂ fällt es auch nach §3.4: 24 > 22.

### 3.3 A₁₀, A₁₁, A₁₂: nur L = 18

**Hergeleitet.** In allen drei ist d = 0, s = 0 und n = 3. Nach §1.3 ist über F₂ K₂(H) = 0, also L = 18 − dim K₂(H) = 18. Der Zweig L = 17, also dim K₂(H) = 1 mit einem diagonalen Tripel, tritt über F₂ nicht auf.

**Nachgerechnet (Anhang A2).** Im Aufzählungsskript aus `chatgpt-restprofile-9-11.md` §9 habe ich in Charakteristik 2 nur δ_T = 0 gesetzt, sonst nichts geändert. Ergebnis:
- A₁₀ hat 1 Hilfstupel, (k_H, L) = (9, 18), wie bei 2 ≠ 0.
- A₁₁ ebenso.
- A₉ hat 0 (Kontrolle: R(⟨3,2,9⟩) = 45 ist bekannt).

Die Rechnung bestätigt nur, dass der Budgetweg (4) mit δ_T = 0 genau L = 18 übrig lässt.

**Was das für A₁₀ über F₂ heißt.** Die L = 17-Kette (Gemini Teilschritt 1, Dot-Wurzeltest, Opus #1452, #1461, #1468, #1477, #1494, Lesecheck #1559) mit ihren offenen Stellen (Lücken 1–3, (G1*), Träger mit 4 oder 5 Punkten) wird über F₂ nicht gebraucht. Es bleibt der Zweig L = 18 in Charakteristik 2, mit binären α_t. Nach der Bestandsaufnahme §2.1 ist dieser Zweig Prosa (`codex-astra-a10-a11.md` §1, §8): Ein Teilbereich fällt, Ausnahmen und Nichtinzidenz sind offen.

**Vorsicht.** Die Zahlen von A₁₀ über F₂ stimmen jetzt mit denen bei 2 ≠ 0 überein. Der Kartenbaum für 2 ≠ 0 (`chatgpt-a10-chart-landkarte.md`) überträgt sich deshalb nicht von selbst. Dort sind Schritte benutzt, die 2 ≠ 0 brauchen, etwa σ ≤ ε − ν (`chatgpt-restprofile-9-11.md` §0). Welche Blätter auf F₂ übergehen, ist offen.

### 3.4 B₁₂ fällt über F₂

**Hergeleitet.** B₁₂ = (g,d,e,h*,v,n,s) = (0,0,1,1,4,4,0) hat d = 0 und s = 0. Nach §1.3 ist über F₂ K₂(H) = 0, also L = 6n = 24.

**Übernommen** (Fable-Gegenlesung, Zeile 3f: HP₂ ⊆ JP₁ = S; `chatgpt-m12-defektreduktion.md` §3: dim S = 23 − g): L ≤ dim S = 23. Widerspruch, B₁₂ fällt.

Das ist dieselbe Rechnung, mit der B₁₂ bei 2 ≠ 0 fällt (`zero_d_quadratic_bound` nach `chatgpt-m12-defektreduktion.md` §3: 6n ≤ 23 − g). Über F₂ entfällt der Diagonalverlust, und die Rechnung bei 2 ≠ 0 gilt wieder. **Nachgerechnet (Anhang A3):** Im m = 12-Skript bleibt für char 2 mit s = 0 und 6n ≤ 23 − g bei d = 0 genau A₁₂ (1 Hilfstupel, (9, 18)) und C₁₂ (583 Hilfstupel) übrig.

### 3.5 E₁₁ und C₁₂

**Hergeleitet.** Beide haben s = 0 und 2n = 8 ≤ m, d = 1. Der Schritt schließt sie nicht aus.

**Nachgerechnet (Anhang A2).** Bei E₁₁ senkt δ_T = 0 die Hilfstupel von 397 auf 306; bei 2 ≠ 0 sind es 228. Den Rest des Unterschieds macht vor allem σ ≤ ε − ν aus, das nur bei 2 ≠ 0 gilt. Das m = 12-Skript enthält für C₁₂ keinen δ_T-Term; dort ändert sich nichts.

Ob Lemma F für d = 1 mehr hergibt, habe ich nicht untersucht. Die Diagonalreduktion braucht d = 0. Bei d = 1 kann K₂(E) gemischte Einträge haben, und für das gemischte Produkt a₁a₂ gibt es keine Frobenius-Linearisierung (§4).

## 4. Frage 3: Wo der Schritt bricht

**Über F₂ bricht er nicht** (§1, §2).

**Über F_{2^k}, k ≥ 2, und über jedem Körper der Charakteristik 2, dessen Zerlegung nicht binär ist.** Bruchstelle ist die Gleichung λ² = α(x^{[2]}(v^{[2]})ᵀ). Sie verlangt Koeffizienten c mit c² = c, also c ∈ F₂. Mit Koeffizienten in F₄ entsteht α^σ, die Form mit quadrierten Koeffizienten, und Σ α_t^σ(·) β_t(·) C_t ist keine Brent-Summe. (Hergeleitet.)

**Reparaturversuch 1 (hergeleitet).** Über F_{2^k} sind die Koeffizienten unter c ↦ c^{2^k} fest. Dasselbe Argument mit der k-ten Frobenius-Potenz gibt: J(y₀) + a₁^{2^k} J(y₁) + a₂^{2^k} J(y₂) = 0 ⇒ y = 0, wenn (v^{[2^k]})ᵀw ≠ 0. Im bewegten Rahmen gilt das wieder automatisch, weil v(z) über F_{2^k} nicht rational ist.

Für k = 2 braucht man aber h ∈ J mit a₁⁴h ∈ J. Das ist die vierte Stufe der Kette J ⊇ H ⊇ V₀ ⊇ I ⊇ …. In allen Restprofilen ist s ≤ 2, also schon I = 0 (`chatgpt-restprofile-9-11.md` §1, dritter Absatz). Die Aussage ist dort leer. Für s = 0 oder L = 18 über F₄ folgt nichts.

**Reparaturversuch 2 (hergeleitet).** Über F₂ den nicht diagonalen Teil von K₂(H) direkt zu erledigen, ohne die übernommene Diagonalreduktion, gelingt nicht auf diesem Weg. Der Eintrag a₁a₂h gibt λ₁λ₂. Das ist keine Frobenius-Linearisierung einer Form, denn in Charakteristik 2 gilt (λ₁ + λ₂)² = λ₁² + λ₂², und das gemischte Glied ist nicht zu rekonstruieren. Deshalb stützt sich §3.3 auf die übernommene Reduktion.

**Teilweise Übertragung (hergeleitet).** Lemma F gilt über jedem Körper der Charakteristik 2 für Zerlegungen, deren α_t bis auf Skalare und einen gemeinsamen Basiswechsel (S, T) über F₂ definiert sind. β_t und C_t dürfen dabei beliebig sein. Ob das bei den Restprofilen über F₄ eine nützliche Klasse ist, weiß ich nicht.

**2 ≠ 0.** Dort ist Quadrieren nicht additiv, und der Schritt hat keinen Ansatzpunkt.

## 5. Einordnung und nächste Schritte

- **Gegenlesung.** Lemma F und §2.2 sind kurz und reine lineare Algebra. Prüfen sollte man vor allem:
  - die Rückübersetzung des bewegten Rahmens in die ursprünglichen Koordinaten (Scherung, Skalierung, `changeBasis`);
  - die Aussage, dass κ in k(z) nicht verschwindet.
- **Lean.** Lemma F lässt sich in den Begriffen von `Moves` formulieren: alg ist der Basiswechsel einer F₂-Zerlegung, die Folgerung ist `finrank (V0 M) = 0` und die Injektivität von [J | a₁²J | a₂²J]. Gebraucht werden `BilinearAlgorithm.correct`, Frobenius auf F₂-Koeffizienten und det(X^{[2]}) = det(X)². Ich halte das für ein kleines Paket. Zusammen mit DIM2 gäbe es über F₂ den Wegfall aller Profile mit s ≥ 1 in Lean.
- **A₁₀ über F₂.** Der nächste Schritt wäre Auftrag 3 der Bestandsaufnahme (§9.2), jetzt nur noch für L = 18. Die L = 17-Kette kann für F₂ ruhen.
- **Kontrollrechnung (Anhang A1).** An echten binären Zerlegungen (Hopcroft–Kerr bei m = 10–13, `binaryTerms16`) mit zufälligem Rahmen über GF(2¹⁶) gilt in allen 30 Läufen (5 Zerlegungen, je 3 Rahmen, 2 Startwerte) dim D_J = dim D_H = 0, s = 0 und H ∩ a₁H = 0.

  Die Rechnung ist nur eine Plausibilitätsprobe. Die nicht binären Gegenproben fallen genauso aus: `terms13` über F₂(t) und blockweise über GF(2¹⁶) verdrehte HK-Zerlegungen. Ein Beispiel mit D_H ≠ 0 in Charakteristik 2 kenne ich nicht. Die Probe zeigt also nicht, dass die Binarität nötig ist, sondern nur, dass an binären Zerlegungen nichts widerspricht.

---

## Anhang A: Rechnungen

Alle Programme: Python 3, nur Standardbibliothek, im Sitzungsverzeichnis (nicht im Repo). Laufzeiten jeweils unter einer Minute.

### A1. Lemma F an Zerlegungen der Länge 5m bzw. 5m − 1 (gerechnet)

Das Programm `frob_check.py` macht Folgendes:
- Es arbeitet über GF(2¹⁶) mit dem Polynom x¹⁶ + x¹² + x³ + x + 1.
- Es lädt die Bausteine aus `erkundung/katalog-export/bausteine/` und setzt sie spaltenblockweise zusammen, wie `baue.py` es tut.
- Es prüft die Brent-Gleichungen (für m ≤ 13).
- Es wählt S ∈ GL₃ und T ∈ GL₂ zufällig und bildet a_i = α′(e_{i0}) / α′(e_{00}) und q_k = β(T⁻¹e_{1k}).
- Es berechnet J, H = J ∩ a₁⁻¹J ∩ a₂⁻¹J, V₀, D_J, D_H, k_H = dim HP₁, L = dim HP₂, dim K₂(H) und dim(H ∩ a₁H).

Je Fall drei Rahmen, zwei Startwerte (1 und 2). Ausgabe, Startwert 1:

```
HK m=10, binaer Brent True {'m': 10, 'r': 50, 'n': 3, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 9, 'L': 18, 'dimK2': 0, 'dim_H_cap_a1H': 0}   (3x gleich)
HK m=11, binaer Brent True {'m': 11, 'r': 55, 'n': 3, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 9, 'L': 18, 'dimK2': 0, 'dim_H_cap_a1H': 0}   (3x)
HK m=12, binaer Brent True {'m': 12, 'r': 60, 'n': 4, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 12, 'L': 24, 'dimK2': 0, 'dim_H_cap_a1H': 0}  (3x)
HK m=13, binaer Brent True {'m': 13, 'r': 65, 'n': 3, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 9, 'L': 18, 'dimK2': 0, 'dim_H_cap_a1H': 0}   (3x)
terms13, F2(t), t=17611 Brent True {'m': 13, 'r': 64, 'n': 3, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 9, 'L': 18, 'dimK2': 0, 'dim_H_cap_a1H': 0} (3x)
binaryTerms16, binaer Brent None {'m': 16, 'r': 79, 'n': 5, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 15, 'L': 30, 'dimK2': 0, 'dim_H_cap_a1H': 0} (3x)
HK m=10 blockweise verdreht Brent True {... 'n': 3, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 9, 'L': 18, ...}   (3x)
HK m=13 blockweise verdreht Brent True {... 'n': 3, 's': 0, 'dimDJ': 0, 'dimDH': 0, 'kH': 9, 'L': 18, ...}   (3x)
```

Startwert 2: alle 24 Zeilen ebenfalls mit dimDJ = dimDH = 0. „Brent None“ heißt: für m = 16 nicht geprüft; der Baustein ist im Katalog geprüft (`pruefe.py`). Die „blockweise verdrehte“ Zerlegung bekommt je Spaltenblock einen eigenen Basiswechsel (S_b, T_b) über GF(2¹⁶). Das ist eine gültige Zerlegung (Brent True), deren α_t global nicht mehr binär sind.

Kern der Rechnung:

```python
# lam[i][t] = alpha_t(S e_{i0} T) = sum_{a,b} u_t[a][b] S[a][i] T[0][b];  a_i = lam_i / lam_0
# q_k(t)    = beta_t(T^{-1} e_{1k}) = sum_a v_t[a][k] Tinv[a][1]
# H: y with Z_J (a_i * Q y) = 0 for i = 1, 2 (Z_J = left null space of J)
# D_J = 3m - rank[Q | a1^2 Q | a2^2 Q],  D_H = 3n - rank[Hb | a1^2 Hb | a2^2 Hb]
# K2(H) = 6n - rank[Hb | a1 Hb | a2 Hb | a1^2 Hb | a1a2 Hb | a2^2 Hb]
```

### A2. Profile m = 9, 10, 11 mit s = 0 und δ_T = 0 (nachgerechnet)

Skript: wörtlich der Codeblock aus `chatgpt-restprofile-9-11.md` §9. Geändert ist nur eins: Im binären Modus steht vor der letzten Budgetzeile `if binary: delta=0`. Die Spalte „F₂“ wertet Profile mit s ≠ 0 oder 2n > m nicht aus.

```
m 9
  (3, 0, 0, 0, 1, 3, 0) char2 1 char0 0 F2 0
m 10
  (3, 0, 0, 0, 2, 3, 0) char2 2 char0 1 F2 1   kL F2 [(9, 18)]   kL char0 [(9, 18)]
  (3, 0, 1, 0, 0, 4, 1) char2 140 char0 102 F2 0 (s=1)
  (4, 1, 0, 0, 0, 4, 0) char2 0 char0 0 F2 0
m 11
  (3, 0, 0, 0, 3, 3, 0) char2 2 char0 1 F2 1   kL F2 [(9, 18)]
  (3, 0, 1, 0, 1, 4, 1) char2 384 char0 286 F2 0 (s=1)
  (3, 1, 1, 0, 0, 5, 2) char2 2163 char0 1260 F2 0 (s=2)
  (4, 0, 0, 1, 0, 4, 0) char2 0 char0 0 F2 0
  (4, 0, 1, 0, 0, 4, 0) char2 397 char0 228 F2 306  kL F2 [(7,9), (8,12), (9,15), (10,18), (11,21)]
  (4, 1, 0, 0, 1, 4, 0) char2 0 char0 0 F2 0
```

Profile mit s = 0 allein aus DIM1/DIM2 (§3.1):

```python
for m in (9, 10, 11, 12):
    x = m - 5
    # v,g,d,e >= 0, h = x - v - g - 2d - 2e >= 0, 3m - 8x + 10g + 15d + 15e + 5h == 0 (s = 0), n = v
```

```
9  [(3,0,0,0,1,3,0)]
10 [(3,0,0,0,2,3,0), (4,1,0,0,0,4,0)]
11 [(3,0,0,0,3,3,0), (4,0,0,1,0,4,0), (4,0,1,0,0,4,0), (4,1,0,0,1,4,0)]
12 [(3,0,0,0,4,3,0), (4,0,0,1,1,4,0), (4,0,1,0,1,4,0), (4,1,0,0,2,4,0), (5,2,0,0,0,5,0)]
```

In allen Fällen gilt 2n ≤ m.

### A3. Profile m = 12 (nachgerechnet)

Skript: wörtlich `profile_m12.py` aus `chatgpt-m12-defektreduktion.md`, Anhang A1, mit allen Filtern (`pencil`, `hilbert`, `rigid`). Danach habe ich in Charakteristik 2 gefiltert: s = 0; bei d = 0 zusätzlich 6n ≤ 23 − g und L = 6n.

```
char 2: 9 Profile (g,d,e,h,v,n,s)
  (0,0,0,4,3,3,0) aux 2   | F2: bleibt aux 1 [(9, 18)]
  (0,0,1,1,4,4,0) aux 1   | F2: -   (6n = 24 > 23)
  (0,1,0,1,4,4,0) aux 583 | F2: bleibt aux 583
  (0,1,0,2,3,4,1) aux 477 | F2: -   (s = 1)
  (0,1,1,0,3,5,2) aux 106 | F2: -
  (0,2,0,0,3,5,2) aux 690 | F2: -
  (1,1,0,0,4,5,1) aux 620 | F2: -
  (1,1,0,1,3,5,2) aux 496 | F2: -
  (2,1,0,0,3,6,3) aux 237 | F2: -
```

## Anhang B: Kleine Herleitungen

**B1. Frobenius auf binären Formen.** Ist α(M) = Σ c_{ab} M_{ab} mit c_{ab} ∈ F₂, dann gilt in Charakteristik 2: α(M)² = Σ c_{ab}² M_{ab}² = Σ c_{ab} M_{ab}² = α(M^{[2]}). Für M = x vᵀ ist M^{[2]} = x^{[2]}(v^{[2]})ᵀ. Mit c_{ab} ∈ F₄ ∖ F₂ steht c_{ab}² ≠ c_{ab}, und die Gleichung bricht (§4).

**B2. κ.** Es sei v = (v₁, v₂) ≠ 0 und vᵀw = 0. In Charakteristik 2 ist dann w = c(v₂, v₁) mit c ≠ 0, und κ = c(v₁²v₂ + v₂²v₁) = c·v₁v₂(v₁ + v₂). κ verschwindet genau dann, wenn [v] einer der drei F₂-Punkte von P¹ ist (wie in der Fano-Gegenlesung, Anhang B2).

**B3. Determinante nach Frobenius.** det(X^{[2]}) = Σ_σ Π_i x_{iσ(i)}² = (Σ_σ Π_i x_{iσ(i)})² = det(X)² in Charakteristik 2. Die Vorzeichen spielen keine Rolle, und die Summe von Quadraten ist das Quadrat der Summe.

**B4. DIM2 bei s = 0.** Aus 5s = 3m − 8x + 10g + 15d + 15e + 5h* mit x = m − 5 und h* = x − v − g − 2d − 2e folgt s = 3 − v + g + d + e (Bestandsaufnahme, B1). Mit s = 0 ist v = 3 + g + d + e und h* = m − 8 − 2g − 3d − 3e.
