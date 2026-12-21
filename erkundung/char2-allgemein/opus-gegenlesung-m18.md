Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots binäres m = 18, die Randklassen und die Steigung 327/67

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-m18.md`, Auftragsnummer `opus-gegenlesung-m18`. **Lesestand:** `main` bei `816501e8d6c130c40989f08408e49bf15db71392`, dem ersten Commit mit der Auftragsdatei (gemergt mit `cbc552a`). Dot las `7e62c1e`. Zwischen beiden Ständen sind die benutzten Quellen und alles unter `lean/` unverändert (`git diff --stat`, nur der Bericht selbst kam hinzu). Keine Subagenten, keine Fremdmodell-Anfragen, kein `lake build`. Zwei Rechenblöcke, jeder unter einer Minute (Anhang).

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: fremde Rechnung oder Zählung, selbst nachvollzogen oder neu ausgeführt. *übernommen*: mit Fundstelle, nicht selbst nachgeprüft. „Lean-Hauptbaum“ heißt: Satz in `lean/YangBounds/`, Quelltext gelesen, ohne `sorry` (per `grep`), nicht selbst gebaut.

**Gelesen.** `CLAUDE.md`; `PROTOKOLL.md` (Gliederung), `STATUS.md` (Kopf), `LOG.md` (Ende); der Auftrag; `chatgpt-m18-f2-fortsetzung.md` mit Prüfer und Ausgabe; `chatgpt-m19-f2.md` mit Prüfer und Ausgabe; `chatgpt-steigung-39-8.md`; `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`; `chatgpt-restprofile-9-11.md` §§0–2; `chatgpt-restprofile.md` §0, (4)–(12), (37)–(38); `antigravity-gegenlesung-m17-eingaenge.md`; `pruefung-chatgpt-kernungleichung.md`; `erkundung/stand.yml` (B-040, B-043 und die binären Einträge). Lean (Hauptbaum): `SlopeFiberK52.lean`, `SlopeHasse.lean`, `SlopeSixtyThreeCharTwo.lean`, `SlopeSixteenCharTwoClose.lean`, `SlopeQuadratic.lean`, `SlopeBrentImage.lean`, `SlopeBrentMoving.lean`, `SlopeKappa.lean`, `SlopeTwentyOne.lean`, `Slope558.lean`, `YangPlusOneAnyChar.lean`, `K327Defs.lean` (`FiberProp`).

## Teil 1: Urteil

### Übersicht

| Punkt | Urteil | Kern |
|---|---|---|
| A: R_{F₂}(⟨3,2,18⟩) = 89 | **trägt mit Präzisierung** | Profilliste und beide Ausschlüsse nachgerechnet. Die Null-Defekt-Fassung 6n ≤ dim S gilt bei d = 0 für jedes g. Bis auf Lemma F steht sie im Lean-Hauptbaum, auf einem anderen Weg als dem von Dot zitierten. Präzisierung: Rahmen ist der bewegte Lean-Rahmen (`Moves`, `FiberProp`), nicht der Rahmen aus 39/8 §2. |
| B: Randklassen 0, 1, 2 mod 8 | **trägt** | (1), (2) und die Fallunterscheidung nachgerechnet. Für k = 2 bis 30 bleibt an 5m − k kein Profil. Hängt an denselben Eingängen wie A. |
| C: 67·R ≥ 327m | **trägt mit Präzisierung** | Die Elimination stimmt. Alle sechs übernommenen Budgets stehen als Sätze im Lean-Hauptbaum. Dot zitiert nur Prosa. Nur Lemma F (δ_T = 0) ist reine Prosa. Ein kürzerer Weg über `brent_row_seven` braucht weder h* noch ν. |
| Prüfer, Profilarithmetik (18, 88), (19, 93) | **trägt** | `pruefer.py` reproduziert `ausgabe.txt` zeichengleich. Eine unabhängige Aufzählung direkt aus DIM1/DIM2 gibt dieselben Tupel und dieselbe Tabelle. |
| Anhang m = 19 | **trägt mit Präzisierung** (J = HP₁ ⊕ Fτ, kubischer Kern, Fano-Zerfall); Linienbedingung nur in der Form geprüft | Beim Fano-Zerfall fehlt ein Schritt; er lässt sich schließen (unten). |

### A. Der 89er bei m = 18

**1. Eingänge außerhalb der Null-Defekt-Fassung.**

- *Übernommen.* B-040 (5R ≥ 24m + 7 ab m = 12) und B-043 `upper_floor16` (R ≤ 5m − ⌊m/16⌋) über jedem Körper. Beide sind in `stand.yml` mit Marke `geprueft` geführt. Bei m = 18 geben sie 88 ≤ R ≤ 89.
- *Übernommen.* DIM1/DIM2 und die Nichtnegativität (`slope_dimension_identities`, `koszul_defects_nonneg`), für jeden skalierten Rahmen.
- *Hergeleitet.* Dots Gleichungen (1) folgen aus DIM1/DIM2 mit s = 0. Aus DIM2 kommt 5(m − 8k) = 10g + 15d + 15e + 5h*, also 2g + 3d + 3e + h* = m − 8k. DIM1 mit v = n gibt dann n = m − 5k − g − 2d − 2e − h* = 3k + g + d + e. Dazu dim S = dim K′ − g = r − 3m − g = 2m − k − g.
- *Hergeleitet.* Bei (18, 88) ist m − 8k = 2. Also ist d = e = 0, und es bleiben genau (g, h*) = (0, 2) und (1, 0) mit n = 6 bzw. 7. Bei d = 0 verlangt 6n ≤ dim S die Ungleichungen 36 ≤ 34 bzw. 42 ≤ 33. Beide Tupel fallen.

**2. Lemma F trägt s = 0, n = v und δ_T = 0.**

- *Übernommen.* Lemma F aus `opus-binaerer-schritt-m10-12.md` §1.1, Folgerungen F1–F4 aus §§1.2–1.3, κ ≠ 0 im bewegten Lean-Rahmen aus §2.2. In `stand.yml` (`n310-f2-binaerer-schritt`) für m = 10 gegengelesen (#1691). Der Beweis benutzt m nirgends. m geht nur über dim J = m in die Folgerung 2n ≤ m ein.
- *Hergeleitet.* s = 0 ist F2. n = v ist dann die Definition v = n − s. Für δ_T = 0 gilt: Jedes Tripel in D_* (`chatgpt-restprofile.md` (38)) bzw. in 𝒟′ (Lean `DEprime`, `SlopeSixtyThreeCharTwo.lean:55`) erfüllt h₀ + a₁²h₁ + a₂²h₂ = 0 mit hᵢ ∈ E ⊆ H ⊆ J. Lean zeigt `DEprime ≤ DE ≤ DH = ker diagEval` (`SlopeSixteenCharTwoClose.lean:62–74`). Lemma F gibt DH = 0. Dots Gebrauch ist also wörtlich gedeckt.
- *Hergeleitet (Präzisierung zum Rahmen).* Lemma F verlangt nur binäre α_t vor dem Basiswechsel und κ = (v^{[2]})ᵀw ≠ 0. Ich habe κ auch im Rahmen aus `chatgpt-steigung-39-8.md` §2 nachgerechnet. Dort ist die erste Spalte αₜ + zβₜ, also v = (1, z). Die rechte Substitution Y = D^{−T}Y′ gibt w = D^{−T}e₁ = (z, 1). Damit ist vᵀw = 2z = 0 und κ = z + z² ≠ 0. Lemma F gilt also in beiden Rahmen. Für A muss man aber den bewegten Lean-Rahmen nehmen: P11 und `quadratic_budget_two` verlangen `Moves alg M` und `FiberProp M` (FE).

**3. Gilt die Null-Defekt-Fassung bei g = 1, d = 0? Wo steht sie?**

Antwort: **Ja.** Sie steht im Lean-Hauptbaum, bis auf den einen Schritt DH = 0, also Lemma F. Die Prosaquellen, die Dot zitiert, decken g = 1 nur dem Argument nach, nicht dem Wortlaut nach.

- *Übernommen (Lean-Hauptbaum).* Bei d = 0 und FE (`FiberProp`), ohne jede Bedingung an g:
  - `zero_d_brentU` (`SlopeFiberK52.lean`, T-69) gibt brentU = 0.
  - `zero_d_brentQ` (`SlopeHasse.lean`, T-70′, jede Charakteristik) gibt brentQ = 0.
  - `zero_brent_quadratic_budgets` (`SlopeFiberK52.lean`, T-71b) gibt für eine Richtung mit c_λ ≠ 0 auf Ω: B = 0, EE = 0, q_Y = 0.
- *Übernommen (Lean-Hauptbaum).* `quadratic_budget_two` (`SlopeSixtyThreeCharTwo.lean:240`, für 2 = 0): 6(n − B) ≤ dim HP₂ + q_Y + 3 dim EE + dim 𝒟′. `HP2_le_S` (`SlopeFiberK52.lean`, T-72): HP₂ ⊆ S, ohne Voraussetzung an d oder g.
- *Hergeleitet.* Zusammen gilt bei d = 0: 6n ≤ dim HP₂ + dim 𝒟′. Mit Lemma F ist 𝒟′ = 0, also 6n ≤ dim HP₂ ≤ 6n und L = dim HP₂ = 6n ≤ dim S = r − 3m − g. Das gilt für jedes g, insbesondere für (g, d) = (1, 0).
- *Hergeleitet.* Dots Prosaweg trägt ebenfalls für jedes g. Er läuft über die Dreieckskopplung (8) aus `chatgpt-restprofile-9-11.md` §2.1, Θ-Injektivität und s = 0 (x₄ ∈ W = 0), danach rein diagonal und D_H = 0.
  - Die Quelle formuliert §2.1 aber nur für die Profile A₉–A₁₁ mit s = g = d = e = 0.
  - Erst `opus-binaerer-schritt-m10-12.md` §1.3 sagt „in jedem Profil mit d = 0“. Benutzt wird das dort nur bei g = 0 (A-Profile, B₁₂).
  - Weder der Wortlaut noch eine Gegenlesung deckt g = 1. Der Lean-Weg oben schließt diese Lücke im Wortlaut und braucht die Prosa-Kopplung (8) nicht.
- *Hergeleitet.* FE ist bei g = 1 wirklich nötig. Ohne P11 gibt `brent_row_seven` (`SlopeBrentImage.lean:169`, jede Charakteristik) nur B + dim EE + q_Y ≤ 2(g + 2d). Bei (1, 0, 0, 0, 7) wäre das 6n ≤ dim S + 12g = 45. 42 ≤ 45 schließt nichts aus.
- *Übernommen.* FE für den bewegten Rahmen: `moving_fiberProp` aus `FiberProp alg`, so wie in `YangPlusOneAnyChar.lean:52` aufgerufen.

**4. Ergebnis A.** *Hergeleitet:* Der Schluss auf 89 trägt, bedingt auf Lemma F und auf die Rahmenbrücke vom F₂-Verfahren zum bewegten Lean-Rahmen (`opus-binaerer-schritt-m10-12.md` §2.2, übernommen). Der Satz zu 2n ≤ m wird bei m = 18 nicht gebraucht.

### B. Randklassen 0, 1, 2 mod 8

- *Hergeleitet.* Bei d = 0 gibt 6n ≤ dim S mit (1): 18k + 6g + 6e ≤ 2m − k − g, also (2): 2m ≥ 19k + 7g + 6e. Bei d ≥ 1 gibt die erste Gleichung von (1): 3 ≤ m − 8k. Für eine kürzeste Länge folgt k ≤ max(⌊2m/19⌋, ⌊(m − 3)/8⌋).
- *Hergeleitet.* Sei m = 8k + i mit 0 ≤ i ≤ 2 und k ≥ 2. Dann ist ⌈39m/8⌉ = 5m − k. 2m ≥ 19k hieße 2i ≥ 3k ≥ 6, aber 2i ≤ 4. m ≥ 8k + 3 hieße i ≥ 3. Beides ist falsch, also fällt die Länge 5m − k. Kürzere Längen schließt 39/8 aus.
- *Nachgerechnet.* m = 24, 25, 26 ergeben 118, 123, 128. Für k = 2 bis 30 und i = 0, 1, 2 bleibt an 5m − k kein Profil. Das zeigen Dots Prüfer und meine Aufzählung, die DIM1/DIM2 direkt benutzt und nicht (1).
- *Hergeleitet, Nebenbemerkung.* Bei m = 16 gibt die Formel 79 = 5m − ⌊m/16⌋, bei m = 17 gibt sie 84. Beides ist schon anderweitig bekannt (B-043 `rank_16`; `f2-3217-kubik`).
- **Urteil B: trägt.** Gleiche Bedingungen wie A.

### C. Steigung 327/67

**1. Herkunft der Budgets.** Alle Sätze stehen im Lean-Hauptbaum. Die Spalte „Gegenlesung“ nennt nur, was ich gefunden habe.

| Budget bei Dot | Prosaquelle | Lean-Hauptbaum | Gegenlesung |
|---|---|---|---|
| 6(n − B) ≤ L + q_Y + 3 dim EE + δ_T | `chatgpt-restprofile.md` (8), `chatgpt-kernungleichung.md` (8)–(9) | `quadratic_budget_two` (`SlopeSixtyThreeCharTwo.lean:240`), mit δ = dim 𝒟′ und genau dim EE, nicht dim EE\|_Ω | Kernidentifikation (8) laut `pruefung-chatgpt-kernungleichung.md` nicht nachgerechnet; in Lean über `triangle_witness'` |
| q_Y ≤ 4ν + h* | `chatgpt-restprofile.md` (8) | `Y_error_bound` (`SlopeQuadratic.lean:647`, gute Richtung) | keine gefunden |
| dim EE ≤ 2R_E | `chatgpt-restprofile.md` (8) | `rank_EE_le` (`SlopeQuadratic.lean:587`, gute Richtung) | keine gefunden |
| B + R_E ≤ ε + σ | `chatgpt-restprofile.md` (7) | `bE_add_rE_le_eps_add_sig` (`SlopePairSpacePlus.lean:277`, c_λ ≠ 0 auf Ω) | Antigravity, `antigravity-gegenlesung-m17-eingaenge.md` Punkt 2c |
| ε ≤ g + 2d | `chatgpt-restprofile.md` (7) | `moving_direction_bound` (`SlopeBrentMoving.lean:256`, jedes λ) | Antigravity, Punkt 2a |
| ν + σ ≤ g + 2d | `chatgpt-restprofile.md` (12) | `nu_add_sigma_le` (`SlopeTwentyOne.lean:555`, c_λ ≠ 0 auf Ω) | nicht in der Antigravity-Gegenlesung (dort σ ≤ d + p); Lean-Paket 14 (`bericht-14.md`) |
| B + R_E + ν ≤ 2g + 4d (Dots Kombination) | — | `bE_add_rE_le_nu` (`SlopeKappa.lean:301`) | — |
| δ_T = 0 | Lemma F | **nicht in Lean**; 𝒟′ ⊆ DH steht dort | Lemma F für m = 10 gegengelesen (#1691) |

- *Übernommen.* Die Fundstellen oben. Die gute Richtung aus `exists_good_direction` (`SlopeQuadratic.lean:867`) erfüllt die Voraussetzungen von `Y_error_bound`, `rank_EE_le` und c_λ ≠ 0 auf Ω gleichzeitig. Wie in `brent_rows` (`Slope558.lean`) ist das für alle Budgets dieselbe Richtung.
- **Präzisierung.** Dot nennt nur Prosaquellen und trennt §3 als „zusätzlichen Prosa-Eingang“ ab. Der Prosa-Anteil von C ist aber derselbe wie bei A: Lemma F und die Rahmenbrücke. Alles andere sind Lean-Sätze aus dem Hauptbaum, die bisher in anderen Ketten benutzt wurden.

**2. Elimination.**

- *Nachgerechnet.* Erste Zeile: 6n ≤ L + h* + 6B + 4ν + 6R_E, mit q_Y ≤ 4ν + h*, 3 dim EE ≤ 6R_E und δ_T = 0.
- *Nachgerechnet.* Zweite Zeile: 6B + 4ν + 6R_E ≤ 6(B + R_E + ν) ≤ 12g + 24d, dazu L ≤ dim S = 2m − k − g.
- *Nachgerechnet.* Dritte Zeile: mit n = 3k + g + d + e wird daraus 19k ≤ 2m + 5g + 18d − 6e + h*.
- *Nachgerechnet.* Letzte Zeile über die Identität
  8m − 67k − 7g − 24e − 5h* = (2m + 5g + 18d − 6e + h* − 19k) + 6(m − 8k − 2g − 3d − 3e − h*).
  Der zweite Summand ist nach (1) null. Daraus folgt 67k + 7g + 24e + 5h* ≤ 8m, also k ≤ 8m/67 und r ≥ 327m/67. Die Identität habe ich auf einem ganzzahligen Gitter gegengeprüft (Anhang).
- *Nachgerechnet.* 327/67 − 39/8 = 3/536.

**3. Kürzerer Weg ohne h* und ohne ν.**

- *Hergeleitet.* Aus `quadratic_budget_two` mit 𝒟′ = 0 und `brent_row_seven` folgt:
  6n ≤ dim S + 6B + q_Y + 3 dim EE ≤ dim S + 6(B + dim EE + q_Y) ≤ 2m − k − g + 12g + 24d.
- *Hergeleitet.* Das gibt 19k + 6e ≤ 2m + 5g + 18d und mit derselben Identität 67k + 7g + 24e + 6h* ≤ 8m. Die Steigung ist dieselbe. Gebraucht werden nur drei Lean-Sätze statt sechs, dazu Lemma F.
- *Nachgerechnet.* Meine Aufzählung zeigt, dass sich die kleinste überlebende Länge für die getesteten m durch diese Fassung nicht ändert.

**4. Tabelle §4 und Randfamilie.**

- *Nachgerechnet.* Meine Aufzählung reproduziert jede Zeile der Tabelle in §4 (m = 18 bis 34). Auf der Prüfmenge m = 12 bis 42, 50, 67, 100, 134, 200 stimmt die kleinste nach A, B und C überlebende Länge in jeder Zeile mit Dots `lo_formula` überein.
- *Nachgerechnet.* Randfamilie m = 8k + 3, r = 5m − k: Für 3 ≤ k ≤ 8 bleibt genau (g, d, e, h*, n) = (0, 1, 0, 0, 3k + 1). Ab k = 9 bleibt nichts.
- *Hergeleitet.* Die fehlenden Dimensionen sind 6n − dim S = 3k, und 67k ≤ 8m = 64k + 24 heißt k ≤ 8.

**Urteil C: trägt mit Präzisierung.** Die Präzisierungen sind die Lean-Fundstellen anstelle der Prosaquellen und die Feststellung, dass nur Lemma F Prosa bleibt.

### Prüfer und Profilarithmetik

- *Nachgerechnet.* `python3 pruefer.py` in `chatgpt-m18-f2-fortsetzung/` und in `chatgpt-m19-f2/` erzeugt jeweils `ausgabe.txt` zeichengleich (`diff` leer).
- *Nachgerechnet, unabhängig.* `opus-gegenlesung-m18/nachrechnung.py` erzeugt die Profile direkt aus DIM1/DIM2 über (v, g, d, e, h*, s), also nicht aus Dots (1). Erst danach filtert es mit Lemma F (s = 0, 2n ≤ m), Q0 und den beiden §3-Fassungen.
  - **(18, 88):** 173 DIM-Profile; nach Lemma F bleiben 2: (0,0,0,2,6) mit dim S = 34 und (1,0,0,0,7) mit dim S = 33. Beide fallen an Q0. Gleichungen (1) per `assert` bestätigt.
  - **(19, 93):** 241 DIM-Profile; nach Lemma F bleiben 4.
    - Es überleben (0,0,0,3,6) mit dim S = 36 = 6n, also HP₂ = S, und (0,1,0,0,7) mit dim S = 36 < 42.
    - Es fallen (0,0,1,0,7) an Q0 und an beiden §3-Fassungen sowie (1,0,0,1,7) an Q0.
    - Das stimmt mit Dots Liste überein.
- *Hergeleitet.* Dots `rows` setzt s = 0 schon in der Parametrisierung voraus (h = t − 2g − 3d − 3e). Daher prüft sein Prüfer die Gleichungen (1) gegen sich selbst. Meine Aufzählung zeigt zusätzlich, dass nach DIM1/DIM2 und s = 0 keine weiteren Tupel bestehen.

### Anhang m = 19 (`chatgpt-m19-f2.md` §§2–3)

- **J = HP₁ ⊕ Fτ: trägt.** *Hergeleitet.*
  - dim S = 2m − k − g = 36 = 6n gibt mit HP₂ ⊆ S die Gleichheit S = HP₂, und wegen g = 0 auch S = K′.
  - Lineare Injektivität: Eine formale lineare Relation, multipliziert mit einer Linearform ≠ 0, wird eine formale quadratische Relation. Die ist null, weil L = 6n. H ⊗ F[X] ist frei, also ist schon die lineare Relation null.
  - Daher dim HP₁ = 18 < 19 = dim J. Die Qᵢ existieren und sind eindeutig, weil aᵢτ ∈ S = HP₂.
- **Kubischer Kern: trägt.** *Hergeleitet.*
  - C = SP₁ = HP₃ hat Dimension 3m + g + d = 57. Die formale Seite hat 60, also ist der Kern dreidimensional.
  - Die neun Monome außer X₀X₁X₂ sind ⊕ᵢ Xᵢ²·P₁ (eindeutig). In Charakteristik 2 ist dieser Raum invariant unter linearem Wechsel, weil (Σ cᵢXᵢ)² = Σ cᵢ²Xᵢ².
  - Lemma F auf HP₁ ⊆ J und lineare Injektivität zeigen, dass der Kern diesen Raum nur in 0 trifft.
  - Die drei Kreuzprodukte sind unabhängig: Jeder Bivektor in drei Dimensionen ist zerlegbar, H ⊗ F[X] ist faktoriell in den Koeffizienten, und U(a) ist auf J injektiv über U(a)² = Σ Uᵢ²aᵢ² und Lemma F.
- **Direkter Zerfall über die Fano-Punkte: trägt mit Präzisierung.** *Hergeleitet.*
  - C = S ⊕ Z folgt aus den Dimensionen 36 + 21 = 57 und S ∩ Z ⊆ K′ ∩ Z = 0. F^Ω ⊆ C ist `zero_d_omega_le_Kpp`. S ∩ F^Ω ⊆ S ∩ L₀ = 0 gilt wegen dim(S ∩ L₀) = d (übernommen, `finrank_S_inf_L0`). Daraus F^Ω = Z, |Ω| = 21 und |Y| = 72.
  - Die Summe Σ_P dim H_P^0 = 6 stimmt, weil S|_Y = ⊕_P S|_{Y_P} mit dim S|_Y = 36.
  - **Lücke im Wortlaut:** Dot schließt aus „die Quadrik Φ verschwindet auf Y“ direkt h_P = 0. Aus der Injektivität folgt aber nur Φ = Σ_P h_P ⊗ φ_P = 0 formal. Dabei ist φ_P eine Quadrik mit φ_P(P) = 0 und φ_P(P′) = 1 sonst. Die sieben φ_P liegen im sechsdimensionalen Quadrikraum und erfüllen Σ_P φ_P = 0.
  - **Schluss:** Aus Σ h_P ⊗ φ_P = 0 folgt nur, dass alle h_P gleich einem h sind. Dann verschwindet h auf ganz Y, also h ∈ H ∩ F^Ω ⊆ S ∩ F^Ω = 0. Damit ist der Zerfall direkt, und die Aussage trägt.
- **Linienbedingung Q(x) = xℓ(x): nur in der Form geprüft.** *Hergeleitet.*
  - Auf Ω gilt bei verschwindenden Fehlern ψ = 0. In Charakteristik 2 heißt das π(h) = b₀h und π(aⱼh) = bⱼh. Das stimmt mit `chatgpt-restprofile-9-11.md` (2) überein.
  - Die Lifts Σⱼ aⱼ(Σₖ aₖh_{ijk}) − aᵢτ = 0 liegen in J³₀.
  - Die beiden Koeffizientengleichungen vor (*) habe ich nicht Zeile für Zeile aus den Fehlerdefinitionen nachgerechnet. Sie bleiben *übernommen*.
  - Aus ihnen folgt (*) in der angegebenen Form. Die Teilbarkeit von X × Q^ω durch die Geradengleichung folgt dann aus (*).

## Teil 2: Was sich ergibt (vermutet, keine Beweise)

1. **Ein kleines Lean-Paket könnte A, B und C bis auf die Rahmenbrücke schließen (vermutet).**
   - Nach Teil 1 fehlt im Hauptbaum nur Lemma F in der Form `DH M = ⊥` (und `V0 M = ⊥`) für `Moves alg M`, wenn alg aus einem F₂-Verfahren kommt.
   - Alles andere sind vorhandene Sätze: `zero_d_brentU`, `zero_d_brentQ`, `zero_brent_quadratic_budgets`, `quadratic_budget_two`, `HP2_le_S`, `brent_row_seven`, DIM1/DIM2. Danach braucht es nur noch `omega`/`linarith`.
   - Das deckt sich mit der Machbarkeitsnotiz in `opus-binaerer-schritt-m10-12.md` §5. Neu ist nur, dass dieselbe Lean-Stelle auch 327/67 trägt.
2. **Zum d = 1-Tupel bei m = 19, r = 93 und zur Randfamilie m = 8k + 3 (vermutet).**
   - Mit Lemma F und `quadratic_budget_two` gilt 6n − dim S ≤ 6B + q_Y + 3 dim EE. Beim Tupel (0,1,0,0,7) ist die linke Seite 6.
   - Es fiele also, wenn sich bei (g, d) = (0, 1) zeigen ließe, dass 6B + q_Y + 3 dim EE ≤ 5 ist, etwa B = 0 zusammen mit q_Y + 3 dim EE ≤ 5.
   - Der Engpass ist B = dim ψ(H). Lean gibt nur B + dim EE + q_Y ≤ 4.
   - Ein Kandidat ist EE ⊆ A mit dim A = d (`chatgpt-restprofile-9-11.md` (1), (3), übernommen, nicht in Lean gesucht). Er begrenzt dim EE ≤ 1, aber nicht B.
   - Eine Schranke B ≤ 2d − 1 oder ähnlich bei g = 0 wäre die nächste Frage. In der Randfamilie wirkt sie wie ein verschärfter Koeffizient vor d.
3. **Endliche Fallunterscheidung im straffen Tupel bei m = 19 (vermutet).**
   - Die Dimensionen (dim H_P^0)_P summieren sich über sieben Fano-Punkte zu 6. Mindestens ein Punkt hat also H_P^0 = 0.
   - Bis auf GL₃(F₂) gibt es nur wenige Dimensionsmuster.
   - Zusammen mit Dots Parallelitätsbedingung an den sechs anderen Punkten und der Linienbedingung auf den 21 Ω-Stellen könnte man Muster für Muster prüfen, ob der augmentierte Rang 21 überhaupt erreichbar ist.
   - Das wäre ein endlicher Test über die Muster, nicht über alle Räume. Dots Abbruchstelle verlangt genau den Rang über alle zulässigen Wahlen.

## Anhang: Rechnungen

- **Block 1** (< 1 s und < 1 min): Dots beide Prüfer neu ausgeführt; Ausgaben gleich `ausgabe.txt`.
- **Block 2** (≈ 15 s): `erkundung/char2-allgemein/opus-gegenlesung-m18/nachrechnung.py`, Ausgabe `opus-gegenlesung-m18/ausgabe.txt`. Aufruf `python3 -I nachrechnung.py`, nur Standardbibliothek. Inhalt:
  - Profile aus DIM1/DIM2 bei (18, 88) und (19, 93) mit Filtermarken;
  - die beiden Eliminationsidentitäten auf einem Gitter;
  - die kleinste überlebende Länge je m nach A und B, nach A, B und Dots §3 sowie nach A, B und der kürzeren §3-Fassung, verglichen mit `lo_formula`;
  - die Randklassen für k = 2 bis 30;
  - die Familie m = 8k + 3 für k = 3 bis 11.

  Keine Suche nach Zerlegungen.
