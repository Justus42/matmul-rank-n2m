Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, nichtbinärer Teil, u = 1 und u = 2: gesättigte Lagen, Q_z-Zerlegung und verschärftes Restregister

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-u-eins-zwei.md` (Auftragsnummer `antigravity-14-3-h6-u-eins-zwei`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei/`. Zweig: `antigravity-14-3-h6-u-eins-zwei` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abhängigkeit von nicht gegengelesenen Berichten:** Die folgenden Schlüsse bauen auf den nicht gegengelesenen Berichten `opus-14-3-h6-nichtbinaer.md` (ONB), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-saettigt.md` (OST), `opus-14-3-h6-rest.md` (OHR) und `chatgpt-14-3-h6.md` (H6) auf. Insbesondere stammen Lemma A und Lemma B (`β_c − w_c ≥ 2ρ′_c` für alle `k ≤ 4`) aus OBU §3, die Inaktivmodelle (`37 396` Modelle bei `s_* = 0`) aus OST §3, die Budgetzeilen und die Punktkapazität aus H6 §1 und OBU §5 sowie KMC/UC1/T3 aus ONB §5 und OBU §5. `antigravity-saettigungsstarre.md` (AGS) und `chatgpt-14-3-h4-sym.md` sind gegengelesen bzw. referenziert.

## 1. Ergebnis in Kürze

| Lage / Aussage | Ergebnis | Belegart | Abhängigkeit |
|---|---|---|---|
| Satz 1 (Breite-null-Brent-Test mit Labels) für u = 1 und u = 2 | wörtlich übertragbar: `|Ω| − κ₀ − u = (17 + u) − 12 − u = 5` Nicht-Referenz-Aktive, `dim Q = 42 − 25 − 12 = 5` | **[H]** | OST §4, H6 §1 |
| **u = 1, `ρ′ = 0, κ₀ = 12, s_* = 0` (`j = 14, b = 25`)** | **ausgeschlossen:** alle `37 396 × 882 = 32 983 272` Fälle verwerfen (`sup`: `20 816 808`, `excl`: `12 166 464`, `other`: `0`, `369 275 027` Flachstellen) | **[H], [N]** | OST §3, OBU §3 |
| **u = 2, `ρ′ = 0, κ₀ = 12, s_* = 0` (`j = 14, b = 25`)** | **ausgeschlossen:** alle `37 396 × 903 = 33 768 588` Fälle verwerfen (`sup`: `30 252 153`, `excl`: `3 516 435`, `other`: `0`, `61 948 091` Flachstellen) | **[H], [N]** | OST §3, OBU §3 |
| **u = 2, `ρ′ = 0, s_* = 1, j = 13, b = 24` (alle `κ₀ ≤ 12`)** | **ausgeschlossen** ohne Inaktivmodelle über die direkte Zerlegung `Q = Q_in ⊕ Q_z` (`dim Q_z = 2`): `0 / 882` Konfigurationen bestehen; Einzel-Ω-Identität `e_z ≡ 0 (mod ⟨p_*⟩)` | **[H], [N]** | H6 §1, OST §4 |
| **u = 1, `ρ′ = 0, s_* = 1, j = 13, b = 24` (alle `κ₀ ≤ 12`)** | **ausgeschlossen** ohne Inaktivmodelle über `Q_z` + K6: `48 / 441` Konfigurationen bestehen `rank Q_z = 2` (je eindeutiges `u_z`), und in allen `48` existieren höchstens `2 < 5 ≤ 17 − κ₀` lösbare Nicht-Referenz-Schlüssel in `⟨z⟩` | **[H], [N]** | H6 §1 (K6), OST §4 |
| **`ρ′ = 0, κ₀ = 12` bei u = 1 und u = 2 insgesamt** | **vollständig ausgeschlossen** (`s_* = 0`: Vollläufe; `s_* = 1`: `Q_z` + K6; `s_* ≥ 2`: Lemma S). Damit gilt bei `ρ′ = 0` jetzt **`κ₀ ≤ 11`** | **[H], [N]** | OBU §§3–4, OST §3, H6 §1 |
| **`(ρ′ = 1, κ₀ = 14)` und `(ρ′ = 2, κ₀ = 15)` (alle `u ∈ {0, 1, 2}`)** | **analytisch ausgeschlossen** über `(Q)` + Lemma B (`dim G′_c ≥ 10` bzw. `14`), `[14, 2, 9]`/`[15, 2, 9]`, `f₁ ≤ 1` und den Überlappungssatz affiner 3D-Unterräume in `F₂^k` (`k ≤ 4`) | **[H], [N]** | OBU §3, H6 §1 |
| **`ρ′_c = 2` mit `κ₀ ≥ 13` (alle `u ∈ {0, 1, 2}`)** | **analytisch ausgeschlossen** über `dim G′_c ≥ 14`, Lemma S und Griesmer | **[H], [N]** | OBU §3, H6 §1 |
| **`ρ′ = 2` (alle `κ₀ ≤ 15`) bei u = 1 und u = 2** | **vollständig ausgeschlossen** an T1 (`0` überlebende Masken in beiden Tupeln; bei `cap = 1` in zwei Farben passen höchstens 2 bzw. 3 aktive Ω) | **[H], [N]** | OBU §5, H6 §1 |
| **Verschärftes Restregister (`κ₀max = (11, 13, 14, 12)`)** | bei **u = 2, `θ = 2`** fallen **alle drei Labeltypen `δ ∈ {022, 202, 220}` ganz** (`108 → 0`), in `{112, 121, 211}` bleiben nur je **`40` (`n = 1`)**; bei **u = 2** fallen **alle `n = 4` (`297 → 0`) und `n = 5` (`11 → 0`)**; bei **u = 1, `θ = 2, n = 2`** sinkt die Zahl von `2 178` auf **`936`** | **[N]** | ONB §5, OBU §5 |
| Gesamturteil für u = 1 und u = 2 | **nicht vollständig ausgeschlossen.** Neu ausgeschlossen sind alle gesättigten Lagen `ρ′ = 0, κ₀ = 12`, die Maximalfälle `(ρ′ = 1, κ₀ = 14)`, `(ρ′ = 2, κ₀ = 15)` sowie ganz `ρ′ = 2`, alle `n = 4, 5` bei u = 2 und die drei Typen `δ ∈ {022, 202, 220}` bei u = 2, `θ = 2`. Genaue Reststellen und Hängestelle stehen in §§6–7. | **[H], [N]** | wie oben |

## 2. Rahmen und Eingänge

**[Ü]** (H6 §1, ONB §2, OBU §2.) Profil 14.3: `r = 69`, `A = F₂³`, `X = F₂¹⁴`, `E = A ⊗ X` (`dim E = 42`), `β = 25`, `dim V = 27`, `D = V/B ≅ F₂²`, `π′ = 2`.
- **u = 1:** `(u, dΩ, qΩ) = (1, 1, 1)`, `|Ω| = 18`, eine Y-Referenz `R₁` (Label 1) und eine Ω-Referenz `R₂` (Label 2). `k = dim ker ℰ ≤ 2 + u = 3`.
- **u = 2:** `(u, dΩ, qΩ) = (2, 1, 1)`, `|Ω| = 19`, keine Y-Referenz, zwei Ω-Referenzen `R₁, R₂` (Labels 1, 2). `k ≤ 4`.
- **K6 (H6 §1):** An einer festen linken Matrix `(p, q)` sind die aktiven Defektbits linear unabhängig (maximale inaktive Basis). Insbesondere können zwei verschiedene aktive Ω am selben `(p, q)` nicht dasselbe Label `t ∈ F₂² \ {0}` tragen.
- **Klassenbudget (Q) (H6 §1):** `3(w_c + t_c) − β_c + u + j_c ≥ |Ω| = 17 + u`, also `3(w_c + t_c) − β_c + j_c ≥ 17`, wobei `j_c` die Zahl der gewählten Y-Referenzen mit Nullfarbe `c` ist.
- **Lemma A und B (OBU §3):** Die gesättigten Gruppen `W′_{c, p} = {x : p ⊗ x ∈ B_c}` sind ausgerichtet, und `β_c − w_c ≥ 2ρ′_c` gilt in jeder Farbe für alle `k ≤ 4`. Mit `Σ ⌊(β_c − w_c)/2⌋ ≤ 2` folgt `ρ′ ∈ {0, 1, 2}`, und Satz D mit Griesmer (`g(b, 9) = 9, 14, 17, 19`) liefert als Ausgangsschranken `κ₀ ≤ 12, 14, 15` für `ρ′ = 0, 1, 2`.
- **Lemma S:** `f_j ≤ 2j − 1` für `1 ≤ j ≤ 11`, `f₁₂ ≤ 22`, `f₁₃ ≤ 24`, `f₁₄ ≤ 27`. Ferner `f₁ ≤ 1` (verschiedene Farb-Punkt-Gruppen haben keinen gemeinsamen Nichtnullwert).
- **Satz D:** Jedes nichtnullige Codewort von `ker T` hat Gewicht `≥ 9` und trifft mindestens sechs verschiedene Fano-Geraden.

## 3. Gesättigte Lage `ρ′ = 0, κ₀ = 12` bei u = 1 und u = 2

**[Ü]** (OBU §4.) Bei `ρ′ = 0` ist `G = ⊕_{c, p} W_{c, p}` 25-dimensional, `dim J = 11` (`J = ker s`). Bei `κ₀ = 12` erzwingen Satz D und Griesmer (`14 > 12`) `dim ker T = 1` und `T: F₂¹² → J` surjektiv, also `J ⊂ G_in` und `b − j = 11`. Lemma S lässt nur `(j, b, s_*) ∈ {(14, 25, 0), (13, 24, 1)}` zu (`j ≤ 12` gibt `b = j + 11 > f_j`).

### 3.1 Übertragung von Satz 1 auf u = 1 und u = 2

**[H] Satz 1′.** Sei `ρ′ = 0, κ₀ = 12, s_* = 0` (`j = 14, b = 25`), `u ∈ {0, 1, 2}`. Seien `R₁, R₂` die zwei Referenzprodukte (`2 − u` Y-Referenzen, `u` Ω-Referenzen), deren Klassen `[R₁], [R₂]` eine Basis von `D = V/B ≅ F₂²` bilden. Dann bleiben genau `|Ω| − κ₀ − u = (17 + u) − 12 − u = 5` Nicht-Referenz-aktive `Ω₁, …, Ω₅`. Jedes erfüllt eine Labelgleichung `(L)` mit Label `t_j = (t_{j,1}, t_{j,2}) ∈ F₂² \ {0}`:
\[
\ell_{j,c} \otimes v_{j,c} + t_{j,1} (R_1)_c + t_{j,2} (R_2)_c \in B_c \quad (c = 0, 1, 2).
\]
Gilt `τ(E) ⊂ P`, so bilden die fünf Vektoren
\[
e_j = q_j \otimes (x_j + y_j) + t_{j,1} \psi(R_1) + t_{j,2} \psi(R_2) \quad (j = 1, \dots, 5)
\]
modulo `B^E + C_in` eine Basis des fünfdimensionalen Raums `Q = E / (B^E + C_in)`.

*Beweis.* Wörtlich wie in OST §4.3: Nach `(L)` liegt `Ω_j + t_{j,1} R₁ + t_{j,2} R₂` in `Π⁻¹(B) = σ(B) ⊕ τ(E)` mit `τ`-Anteil `e_j`. Also gilt `P = σ(B) + τ(B^E + C_in) + ⟨τ(e₁), …, τ(e₅)⟩ + ⟨R₁, R₂⟩`. Ist `τ(z) ∈ P`, so liefert `Π mod B` die Gleichung `0 = μ₁[R₁] + μ₂[R₂]`, wegen der Basiseigenschaft also `μ₁ = μ₂ = 0`. Anwenden von `ψ` ergibt `z ∈ B^E + C_in + ⟨e₁, …, e₅⟩`. Da `dim Q = 42 − 25 − 12 = 5`, bilden die fünf Erzeuger eine Basis. Für eine Ω-Referenz `(p, q; a, b)` gilt dabei `(R_k)_0 = p ⊗ a`, `(R_k)_1 = q ⊗ b`, `(R_k)_2 = (p+q) ⊗ (a+b)` und `ψ(R_k) = q ⊗ (a+b)`. ∎

**[H]** Die `37 396` Inaktivmodelle aus OST §3 sind auch bei u = 1 und u = 2 vollständig (die Herleitung in OST §3 benutzt nur die zwölf inaktiven Ω, `dim X = 14`, `B^E` direkt, K4, `f₁ ≤ 1`, Satz D und `dim ker T = 1`, nicht `u`). Da die Modelle bis `GL₃(F₂) × S₃` normiert sind, durchläuft der Test alle Referenzlagen:
- **u = 1:** `7` Punkte `P` × `3` Nullfarben `nc` für `Y₁` und `42` orientierte Geraden `(q₀, q₁)` für `R₂`, zusammen `21 × 42 = 882` Fälle je Modell.
- **u = 2:** alle `42 × 43 / 2 = 903` ungeordneten Paare orientierter Geraden für `(R₁, R₂)` je Modell (Vertauschung `R₁ ↔ R₂` entspricht dem Labelwechsel `1 ↔ 2`).

**[H]** Wie in OST §4.4 ist die Lockerung `S(u) := Σ_{κ : u ∈ U_κ} span E_κ(u) = Q` exakt über den Flachverband von `U_κ` entschieden. Zur Beschleunigung faktorisiert `src/brent_u12.cpp` einmalig je Modell und linker Matrix `(p, q)` den 28-dimensionalen `(x, y)`-Teil `P_{p, q}` vollständig aus (vollständig reduzierte Stufenform, damit Pivotbits von `P_{p, q}` in den Resten nicht wieder auftauchen) und bildet für jede Referenz `R` den Einergraphen `G^{(1)}_{p, q}(R)` sowie den Rest `rem[R]`. Für `t = 1, 2` werden die `28` freien Bits der jeweils anderen Referenzvariablen explizit ergänzt; für `t = 3` entstehen die restlichen Vektoren exakt aus den Kollisionen zwischen `rem[R₁]` und `rem[R₂]`.

**[N]** Abgleich gegen `opus-14-3-h6-saettigt/src/brent.cpp` auf u = 0, Modus 0, Modelle ≡ 0 mod 100 (`374` Modelle, `15 708` Fälle): exakt übereinstimmend (`sup = 12 480`, `excl = 3 228`, `other = 0`, `flats = 533 041` bis auf die einzelne Flachstelle). Abgleich gegen die unabhängige Python-Matrixreferenz `src/brent_u12_ref.py`: auf acht festen Fällen mit Zielen `2, 3, 5` exakt übereinstimmend, einschließlich der `FOUND`-Fälle bei Ziel `2`.

### 3.2 Ergebnisse für `s_* = 0` (`j = 14, b = 25`)

**[N]** (`ref/s0_u1.parts.txt`, `ref/s0_u2.parts.txt`; je 4 Teile über alle `37 396` Modelle, `TARGET = 5`.)

| Tupel | Modelle | Fälle | `sup` | Flachtest `excl` | `other` | Flachstellen |
|---|---:|---:|---:|---:|---:|---:|
| **u = 1** | 37 396 | 32 983 272 | 20 816 808 | 12 166 464 | **0** | 369 275 027 |
| **u = 2** | 37 396 | 33 768 588 | 30 252 153 | 3 516 435 | **0** | 61 948 091 |

Aufschlüsselung nach Trägergewicht `m`:

- **u = 1:** `m = 9`: `sup 9 627 352 / excl 5 574 800`; `m = 10`: `8 178 942 / 4 725 600`; `m = 11`: `2 673 474 / 1 631 568`; `m = 12`: `337 040 / 234 496` (überall `other = 0`).
- **u = 2:** `m = 9`: `sup 13 961 792 / excl 1 602 316`; `m = 10`: `11 860 593 / 1 351 200`; `m = 11`: `3 923 415 / 484 128`; `m = 12`: `506 353 / 78 791` (überall `other = 0`).

**[H] + [N] Folgerung:** Die gesättigten Lagen `ρ′ = 0, κ₀ = 12, s_* = 0` sind für **u = 1 und u = 2** vollständig ausgeschlossen (in jeder Maske, jedem Labeltyp und jedem Muster `(k, v, dim U_C)`). Es gibt keinen Fund und keinen Abbruch (`toomany`, `bigimg`, `toolong`, `ERR`).

### 3.3 Ausschluss von `s_* = 1` (`j = 13, b = 24`) über die `Q_z`-Zerlegung

**[H] Satz (`Q_z`-Zerlegung).** Sei `ρ′ = 0`, `j = 13` und `b = 24` (`s_* = 1`, beliebiges `κ₀ ≤ 12`). Dann gilt `X = X_in ⊕ ⟨z⟩` mit einer einzigen fehlenden reinen Gruppenrichtung `p_* ⊗ z` in Farbe `c_*` (`B_{c_*} = B^in_{c_*} ⊕ ⟨p_* ⊗ z⟩`, `B_c = B^in_c` für `c ≠ c_*`) und `C_in ⊂ A ⊗ X_in`. Folglich zerfällt
\[
Q = E / (B^E + C_in) = Q_in \oplus Q_z, \qquad Q_z = (A \otimes \langle z \rangle) / \langle p_* \otimes z \rangle, \quad \dim Q_in = 3, \; \dim Q_z = 2.
\]
Jedes Nicht-Referenz-aktive `Ω_j` (`17 − κ₀ ≥ 5` Stück) erfüllt die `z`-Komponente von `(L)`:
\[
\ell_c \xi_c + t_1 r_{1,c} + t_2 r_{2,c} \in \delta_{c, c_*} \langle p_* \rangle \quad (c = 0, 1, 2), \qquad (\xi_0, \xi_1, \xi_2) = (\xi, \eta, \xi + \eta) \in \mathbb{F}_2^3,
\]
und die `Q_z`-Anteile `e_{j, z} = q_j(\xi + \eta) + t_1 \psi_z(R_1) + t_2 \psi_z(R_2) \pmod{\langle p_* \rangle}` müssen `Q_z` aufspannen (`dim = 2`) bei einem gemeinsamen `u_z ∈ F₂⁴`.

**[H] Einzel-Ω-Identität.** Für eine Ω-Referenz `R_k = (p_k, q_k; a_k, b_k)`, das zugehörige Einzellabel `t = 1 << k`, **jedes** `(c_*, p_*)` und **jedes** `u_z ∈ F₂⁴` gilt `e_z ≡ 0 (mod ⟨p_*⟩)`.

*Beweis.* Durch `S₃`-Invarianz von `Π(Ω) ∈ σ(B) ⊕ τ(E)` sei `c_* = 2`. Schreibe `a = a_k, b = b_k ∈ F₂`:
- `(0, 0)`: `r₀ = r₁ = 0 ⇒ ξ = η = 0 ⇒ e_z = 0`.
- `(1, 1)`: `r₀ = p_k, r₁ = q_k, r₂ = 0, ψ_z = 0 ⇒ ξ = η = 1 ⇒ e_z = 0`.
- `(0, 1)`: `r₀ = 0, r₁ = q_k, r₂ = p_k + q_k, ψ_z = q_k ⇒ ξ = 0, η = 1, q = q_k ⇒ e_z = q_k + q_k = 0`.
- `(1, 0)`: `r₀ = p_k, r₁ = 0, r₂ = p_k + q_k, ψ_z = q_k ⇒ ξ = 1, p = p_k, η = 0`; die Farbe-2-Gleichung lautet `(p_k + q) + (p_k + q_k) ∈ ⟨p_*⟩`, also `e_z = q + q_k ≡ 0 (mod ⟨p_*⟩)`. ∎

**[H] Eindeutigkeit bei `t = 3`.** Bei festem `u_z` und `c_* = 2` bestimmt `(r₀(3), r₁(3))` den Wert `e_z mod ⟨p_*⟩` eindeutig (in allen vier Fällen `(0, 0)`, `(≠0, 0)`, `(0, ≠0)`, `(≠0, ≠0)` gibt es modulo `⟨p_*⟩` höchstens einen Wert für `e_z`). Analog für `c_* = 0, 1`.

**[H] + [N] Folgerungen (`src/verify_qz_s1.py`, `ref/qz_s1.txt`):**
- **u = 2 (`s_* = 1, j = 13, b = 24`):** Beide Referenzen sind Ω, also `e_z(1) ≡ e_z(2) ≡ 0`, und `t = 3` liefert höchstens einen Vektor modulo `⟨p_*⟩`. Also `dim S_z(u_z) ≤ 1 < 2 = dim Q_z` für alle `u_z`. Nachgerechnet (nach Normierung `R₁ = (1, 2)`): **`0 / 882`** Konfigurationen bestehen. **Vollständig ausgeschlossen** für alle `κ₀ ≤ 12`.
- **u = 1 (`s_* = 1, j = 13, b = 24`):** Nach Normierung `R₂ = (1, 2)` bestehen nur **`48 / 441`** Konfigurationen die Bedingung `dim S_z(u_z) = 2` (jeweils mit eindeutigem `u_z`, `|s₁| = 1`, `|s₂| = 0`, `|s₃| = 1`). In **allen 48** Fällen beträgt die Gesamtzahl der in `⟨z⟩` lösbaren Nicht-Referenz-Schlüssel `(p, q; t)` (nach Abzug von `R₂ = (1, 2; 2)`) genau **`2`**. Nach K6 (H6 §1) darf jeder Schlüssel `(p, q; t)` höchstens ein aktives Ω tragen. Gefordert sind aber `17 − κ₀ ≥ 5` Nicht-Referenz-aktive Ω (`2 < 5`). **Vollständig ausgeschlossen** für alle `κ₀ ≤ 12`.
- *(Nebenbefund, u = 0 gleicher Y-Punkt: `0 / 126` Konfigurationen bestehen `dim S_z(u_z) = 2`, im Einklang mit dem Slotcode in OBU §4.)*

*(Hinweis: Eine vorherige Trägerprüfung `stage_a` mit `Σ n_c ≤ 12` ergab zudem exakt dieselben `113` Träger wie `Σ n_c ≤ 11` (`1, 4, 21, 87` für `m = 9..12`). Durch den `Q_z`-Ausschluss wird eine `s_* = 1`-Modellaufzählung bei u = 1 und u = 2 nicht mehr benötigt.)*

**[H] + [N] Zusammenfassung für `ρ′ = 0`:** Bei u = 1 und u = 2 ist `ρ′ = 0, κ₀ = 12` vollständig ausgeschlossen. Es gilt **`κ₀ ≤ 11` bei `ρ′ = 0`**, und selbst bei `κ₀ ≤ 11` ist die Lage `(s_* = 1, j = 13, b = 24)` ausgeschlossen.

## 4. Analytische Ausschlüsse für `ρ′ = 1` und `ρ′ = 2`

Alle Aussagen dieses Abschnitts gelten für **alle** `u ∈ {0, 1, 2}`, **alle** `k ≤ 4`, **alle** `θ ≥ 2`, **alle** Labeltypen und **alle** Masken (rechnerisch kontrolliert in `src/verify_rho12.py`, `ref/rho12.txt`).

**[H] Hilfssatz 1 (Schranken aus `(Q)` und Lemma B).** Bezeichne `G′ = ⊕_{c, p} W′_{c, p}` (`dim G′ = 25 + ρ′`), `J′ = ker(s: G′ → X)` (`dim J′ = 11 + ρ′`). Da die gewählten `j_c` Y-Referenzen mit Nullfarbe `c` linear unabhängig in `K_c` liegen, gilt `t_c ≤ δ_c = 2 − dim K_c ≤ 2 − j_c`. Zusammen mit `(Q)` (`2 w_c + 3 t_c − (β_c − w_c) + j_c ≥ 17`) und Lemma B (`β_c − w_c ≥ 2ρ′_c`) folgt:
- `ρ′_c = 1` ⇒ `w_c ≥ 7`, `β_c ≥ 9`, `dim G′_c = β_c + 1 ≥ 10` (mit `j_c = 0` im Gleichheitsfall);
- `ρ′_c = 2` ⇒ `w_c ≥ 8`, `β_c ≥ 12`, `dim G′_c = β_c + 2 ≥ 14` (mit `j_c = 0` im Gleichheitsfall).

**[H] Hilfssatz 2 (Trägergröße einer reinen Punktrelation).** Eine nichtnullige reine Punktrelation `Σ_p p ⊗ w_p = 0` (`w_p ∈ W′_{c, p}`) erfüllt nach Lemma A `ℰ(w_p) = p ⊗ α` mit gemeinsamem `α ∈ M`. Ist `α ≠ 0`, so sind alle `7` Werte `w_p ≠ 0` (`|P_c| = 7`). Ist `α = 0`, so ist `p ↦ d + Jp` eine affine Karte nach `K = ker ℰ` mit paarweise verschiedenen Nichtnullwerten (`f₁ ≤ 1`), also `rank J = 3` und `|P_c| ∈ {6, 7}` (`6` genau bei `d ∈ J(A)`). In jedem Fall ist `|P_c| ≥ 6`.

**[H] Hilfssatz 3 (Überlappung zweier Kernrelationen).** Es können nicht zwei verschiedene Farben `c₁ ≠ c₂` beide eine Kernrelation (`α = 0`, `|P_c| = 6`) tragen, solange `k ≤ 4`.

*Beweis.* Jede Kernrelation mit `|P_c| = 6` hat als Bildmenge `H_i \ {d_i}` mit einem dreidimensionalen Unterraum `H_i = J_i(A) ⊂ K` und `d_i ∈ H_i`. Wegen `dim K ≤ 4` gilt `dim(H₁ ∩ H₂) ≥ 3 + 3 − 4 = 2`, also `|(H₁ ∩ H₂) \ {0}| ≥ 3`. Weglassen von `d₁` und `d₂` lässt mindestens einen gemeinsamen Nichtnullwert in `W′_{c₁, p} ∩ W′_{c₂, q}`, gegen `f₁ ≤ 1`. ∎ *(Nachgerechnet auf allen 1 bzw. 15 dreidimensionalen Unterräumen von `F₂³` bzw. `F₂⁴`: Minimalüberlappung `5` bzw. `1`; bei `k = 5` fällt sie auf `0`, `src/verify_rho12.py --false-k5`.)*

**[H] + [N] Satz 2.** Unter den Eingängen von §2 sind ausgeschlossen:
1. **`ρ′ = 1, κ₀ = 14`.** Denn `dim ker T ≥ 14 − 12 = 2`; nach Satz D und Griesmer (`g(2, 9) = 14`, `g(3, 9) = 17`) ist `dim ker T = 2`, `T` surjektiv (`J′ ⊂ G′_in`), und `ker T` ist der eindeutige binäre `[14, 2, 9]`-Code mit Spaltentypen `(z, a, b, c) = (0, 4, 5, 5)` (keine Nullspalte!). Nach Lemma S (`b′_in − j = 12`, `f₁₃ = 24 < 25`) gilt `j = 14, b′_in = 26`, also `G′_in = G′`. In der Farbe `c_ρ` mit `ρ′_{c_ρ} = 1` liefert jeder Punkt `p ∈ P_{c_ρ}` wegen `z = 0` mindestens eine Dimension in `L_{c_ρ, p}`, also `dim L_{c_ρ} ≥ |P_{c_ρ}| ≥ 6`, mithin `dim G′_{c_ρ} = 14 − dim L_{c_ρ} ≤ 8 < 10`, gegen Hilfssatz 1.
2. **`ρ′ = 2, κ₀ = 15`.** Analog erzwingen Satz D, Griesmer (`g(3, 9) = 17`) und Lemma S (`f₁₃ = 24 < 26`) `dim ker T = 2`, `j = 14, b′_in = 27` (`G′_in = G′`). Die Spaltentypen eines `[15, 2, 9]`-Codes erfüllen `z ∈ {0, 1}` (`(0, 3, 6, 6), (0, 4, 5, 6), (0, 5, 5, 5), (1, 4, 5, 5)`). Damit gilt `dim L_c ≥ |P_c| − z` in jeder Farbe mit `ρ′_c > 0`.
   - Bei `ρ′_c = 2`: `dim L_c = 15 − dim G′_c ≤ 1 < 5 ≤ |P_c| − z`, Widerspruch.
   - Bei `ρ′ = (1, 1, 0)`: Für beide Farben `c₁, c₂` gilt `dim L_c ≤ 15 − 10 = 5`, andererseits `dim L_c ≥ |P_c| − z ≥ 6 − 1 = 5`. Gleichheit erzwingt `z = 1` und `|P_{c₁}| = |P_{c₂}| = 6`, also zwei Kernrelationen in verschiedenen Farben, gegen Hilfssatz 3.
3. **`ρ′_c = 2, κ₀ ≥ 13`.** `κ₀ = 15` ist durch (2) erledigt. Bei `κ₀ = 14` erzwingt Lemma S `b′_in = 27, j = 14`, `dim ker T = 1`, aber `dim L_c = 14 − dim G′_c ≤ 0 < 1`, Widerspruch. Bei `κ₀ = 13` ist `dim J′ = 13`, `s′_* = 27 − b′_in`:
   - `s′_* = 0`: `dim G′_c ≥ 14 > 13 = κ₀`, unmöglich.
   - `s′_* = 1`: `b′_in = 26`, Lemma S erzwingt `j = 14`, `dim(J′ ∩ G′_in) = 12`, also `dim ker T ≥ 1`, aber `dim(G′_c ∩ G′_in) ≥ 13`, also `dim L_c ≤ 0 < 1`, Widerspruch.
   - `s′_* ≥ 2`: mit Lemma S folgt `dim(J′ ∩ G′_in) ≤ 11`, also `dim ker T ≥ 2`, gegen `g(2, 9) = 14 > 13`.

Damit verbessern sich die `κ₀`-Schranken für die vier `ρ′`-Klassen wie folgt:

| `ρ′`-Klasse | `ρ′`-Typ (sortiert) | `κ₀max` alt (OBU) | `κ₀max` neu (u = 1, 2) |
|---|---|---:|---:|
| 0 | `(0, 0, 0)` | 12 | **11** (§3) |
| 1 | `(1, 0, 0)` | 14 | **13** (Satz 2) |
| 2 | `(1, 1, 0)` | 15 | **14** (Satz 2) |
| 3 | `(2, 0, 0)` | 15 | **12** (Satz 2) |

**[H] + [N] Ausschluss von ganz `ρ′ = 2` bei u = 1 und u = 2:** Schon an der Budgetkapazität T1 (sogar noch bei `κ₀max = 15`) besteht **keine einzige Maske** in `u = 1` oder `u = 2` ein `ρ′ = 2`-Profil (`ref/t1_u1.txt`, `ref/t1_u2.txt`, `RCLS`-Ausgaben: `bit 2` und `bit 3` treten nie auf). Grund: In allen `ρ′ = 2`-Budgetzeilen erzwingt `(Q)` in zwei Farben `cap = 1` für alle Labels (bzw. `cap = 7` nur in einer einzelnen Farbe), sodass je Label höchstens ein aktives Ω passt. Bei u = 1 ist Label 1 eine Y-Referenz (höchstens `2 < 3 = 18 − 15` aktive Ω), bei u = 2 höchstens `3 < 4 = 19 − 15`.

## 5. Wirkung auf das Maskenregister (ungesättigte Lagen)

**[N]** (`src/feed_t1.py`, `src/t1_fast.cpp`, `src/t1_filter.cpp`, `src/intersect_kmc.py`; Referenzen `ref/t1_u1.txt`, `ref/t1_u2.txt`, `ref/t1_u1_k12.txt`, `ref/t1_u2_k12.txt`, `ref/t1_kmc_u1.txt`, `ref/t1_kmc_u2.txt`.)

Die `old`-Werte von `t1_fast` stimmen exakt mit OBU §6.2 überein. Zudem wurde `t1_fast` auf allen `612` Masken von u = 2, `θ = 2, n = 1` unabhängig gegen Python `budget.py` gegengerechnet (exakt `612 / 396 / 120`).

### 5.1 T1 allein (Anteil von Satz 2 gegen §3)

Die Spalte „nur Satz 2“ hält `ρ′ = 0` bei `κ₀max = 12` (`--k12-rho0`); „gesamt“ setzt `κ₀max = (11, 13, 14, 12)`.

| u | θ | n | alt (T1 in OBU) | nur Satz 2 | gesamt (T1 neu) | neu gefallen |
|---|---|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 404 | 1 404 | 1 404 | 0 |
| 1 | 2 | 2 | 2 556 | 1 962 | **1 314** | 1 242 |
| 1 | 2 | 3 | 378 | **0** | **0** | 378 |
| 1 | 3 | 1 | 2 988 | 2 988 | 2 988 | 0 |
| 1 | 3 | 2 | 14 022 | 11 916 | **11 916** | 2 106 |
| 1 | 3 | 3 | 5 868 | 5 364 | **5 364** | 504 |
| 1 | 3 | 4 | 378 | 378 | 378 | 0 |
| 2 | 2 | 1 | 396 | 396 | **120** | 276 |
| 2 | 2 | 2 | 0 | 0 | 0 | 0 |
| 2 | 3 | 1 | 3 108 | 3 108 | **2 436** | 672 |
| 2 | 3 | 2 | 8 604 | 8 604 | **3 696** | 4 908 |
| 2 | 3 | 3 | 3 792 | 3 792 | **762** | 3 030 |
| 2 | 3 | 4 | 255 | 255 | **33** | 222 |
| 2 | 4 | 1 | 2 340 | 2 232 | **2 232** | 108 |
| 2 | 4 | 2 | 13 824 | 4 126 | **4 126** | 9 698 |
| 2 | 4 | 3 | 6 574 | 441 | **441** | 6 133 |
| 2 | 4 | 4 | 670 | **0** | **0** | 670 |
| 2 | 4 | 5 | 11 | **0** | **0** | 11 |

### 5.2 Neues Restregister (`T1_new ∩ (UC1 / KMC)`)

Vergleich der überlebenden Masken mit OBU §6.2 („OBU → neu“):

| u | θ | n = 1 | n = 2 | n = 3 | n = 4 | n = 5 |
|---|---|---|---|---|---|---|
| **1** | **2** | 1 404 → 1 404 | 2 178 → **936** | – | – | – |
| **1** | **3** | 2 484 → 2 484 | 12 276 → **11 160** | 702 → 702 | **0** | – |
| **2** | **2** | 396 → **120** | **0** | – | – | – |
| **2** | **3** | 2 052 → **1 380** | 7 074 → **2 166** | 477 → **111** | **0** | – |
| **2** | **4** | 1 988 → **1 880** | 13 314 → **3 628** | 2 013 → **358** | 297 → **0** | 11 → **0** |

**[N] Neu vollständig ausgeschlossene Labeltypen und Dimensionen:**
- **u = 2, `θ = 2, δ ∈ {022, 202, 220}`:** **vollständig ausgeschlossen** (`36 → 0` je Typ bei `n = 1`, `0` bei `n ≥ 2`). In u = 2, `θ = 2` bleiben nur `δ ∈ {112, 121, 211}` mit je **`40` Masken bei `n = 1`**, ausschließlich über `ρ′ = 0, κ₀ ≤ 11` (`mnew = 1`).
- **u = 2, `n = 4` und `n = 5`:** **vollständig ausgeschlossen** (`297 → 0` und `11 → 0`, einschließlich des `n = 5`-Zeugen aus ONB §6.2).
- **Nur `ρ′ = 1` tragend (`mnew = 2`):** Sämtliche `936` verbleibenden Masken bei **u = 1, `θ = 2, n = 2`** und sämtliche `358` bei **u = 2, `θ = 4, n = 3`** (sowie `3 612` von `3 628` bei **u = 2, `θ = 4, n = 2`**) überleben **nur noch** durch `ρ′ = 1, κ₀ ≤ 13`.

**[N] T3 auf den `120` Restmasken von u = 2, `θ = 2, n = 1` (mit `κ₀max = 11` bei `ρ′ = 0`):** Alle `120` Masken bestehen T3 unverändert mit den sieben Mustern `(0,3,5)`, `(0,4,2)`, `(1,3,4)`, `(1,4,1)`, `(2,3,3)`, `(3,3,2)`, `(4,3,1)`. *(Ein Lauf außerhalb von `run.sh`, ~15 s.)*

## 6. Restregister und genaue Stelle

Nach diesem Bericht bleiben bei **u = 1** und **u = 2** nur noch:

1. **`ρ′ = 0, κ₀ ≤ 11` (ungesättigt):**
   - `s_* = 1, j = 13, b = 24` ist nach §3.3 ebenfalls ausgeschlossen. Es bleiben:
     - `s_* = 0` (`b = 25, j = 14`, `dim ker T = 0` bei `κ₀ = 11`),
     - `s_* = 1` (`b = 24, j = 14`, `dim ker T = 1` bei `κ₀ = 11`),
     - `s_* ≥ 2` (`b ≤ 23, j ≤ 13`).
   - Im Maskenregister: die Zeilen mit `mnew ∈ {1, 3}` in `ref/t1_kmc_u1.txt` und `ref/t1_kmc_u2.txt`, insbesondere die **120** einzigen Restmasken bei u = 2, `θ = 2` (`δ ∈ {112, 121, 211}`, `n = 1`, `need = 8`, alle Farben mit Lücke `≤ 1`, also P1 und P2 überall).
2. **`ρ′ = 1, κ₀ ≤ 13`:**
   - Nach Satz 2 erzwingt der Grenzfall `κ₀ = 13`: `j = 14, b′_in = 26`, `dim ker T = 1`, `m ∈ {9, 10}`, `β_{c_ρ} = 9, w_{c_ρ} = 7, t_{c_ρ} = 2, δ_{c_ρ} = 2, j_{c_ρ} = 0`, `dim L_{c_ρ} = n_{c_ρ}(M) = 3` (kein Zusatzwort in `c_ρ`, und die `13 − m` Elemente außerhalb von `M` müssen mindestens drei Punkte außerhalb von `P_{c_ρ}(M)` treffen).
   - Im Maskenregister: die Zeilen mit `mnew ∈ {2, 3}` in `ref/t1_kmc_u1.txt` und `ref/t1_kmc_u2.txt`.

## 7. Hängestelle und Abbruch

Drei Ansätze auf den ungesättigten Lagen (nach der Abbruchregel):

1. **Übertrag von `Satz 1` / `Q_z` auf `ρ′ = 0, κ₀ = 12` (§3):** Schließt `s_* = 0` und `s_* = 1` (sogar `s_* = 1, j = 13` für alle `κ₀ ≤ 12`) aus und drückt `ρ′ = 0` auf `κ₀ ≤ 11`.
2. **Analytische Schranken für `ρ′ = 1, 2` (§4):** Schließt `(ρ′ = 1, κ₀ = 14)`, `(ρ′ = 2, κ₀ = 15)` und `ρ′_c = 2, κ₀ ≥ 13` allgemein aus; `ρ′ = 2` fällt ganz an T1.
3. **Budgetkapazität T1 + UC1/KMC + T3 mit den verschärften `κ₀max` (§5):** Halbiert bis eliminiert große Teile des Registers (alle `n = 4, 5` bei u = 2, drei Labeltypen bei u = 2, `θ = 2`), schließt aber die `120` Masken bei u = 2, `θ = 2, n = 1` und die übrigen Restlagen nicht.

**Hängestelle [H]:**
- Bei **`ρ′ = 0, κ₀ ≤ 11`** ist `ker T` bei `s_* = 1, j = 14` eindimensional (aber mit einem fehlenden reinen Pfad in `X_in`), bei `s_* = 0, j = 14` gilt `dim ker T = 0` (die elf Inaktiven sind unabhängig), und bei `s_* ≥ 2` fehlen mindestens zwei reine Richtungen. Die starre Modellaufzählung `X = F₂²⁴ / K` mit eindeutiger Relation `M` greift nicht mehr. Zugleich gibt es bei u = 1 und u = 2 Einzelslots im skalaren Filter (OHR §4.2), sodass die Slotcode-Cliquenschranke entfällt.
- Bei **`ρ′ = 1, κ₀ ≤ 13`** trägt eine Farbe `c_ρ` eine echte reine Punktrelation (Lücke `≥ 2`, also weder P1 noch P2 dort). Eine gemeinsame Aufzählung mit `b′_in = 26, dim L_{c_ρ} = 3` und den `13 − m` freien Inaktiven fehlt; für `κ₀ ≤ 12` fehlt erneut die starre `M`-Struktur.

**Wiedereinstieg [V]:**
- Die **`120` Restmasken** bei u = 2, `θ = 2, δ ∈ {112, 121, 211}, n = 1` haben `ρ′ = 0` (P1/P2 in allen drei Farben), `need = 8` und keine `ρ′ = 1`-Alternative. Dort ist ein gemeinsamer Transporterquotient mit `J`-Menge (`chatgpt-14-3-h4-sym.md` §§2–3) bzw. ein auf `κ₀ = 11` zugeschnittener `S_in`-Test (bei `s_* = 0, j = 14` oder `s_* = 1, j = 14`, wo `dim L` um 1 größer wird) der engste Angriff.
- Den Grenzfall **`ρ′ = 1, κ₀ = 13`** (`m ∈ {9, 10}`, nur 5 Träger `A9..A10`, `n_{c_ρ}(M) = 3`, `β_{c_ρ} = 9, w_{c_ρ} = 7, t_{c_ρ} = 2`) als eigene Stufe analog OST §3 auszählen; ein Ausschluss würde `κ₀max` bei `ρ′ = 1` auf `12` senken und damit u. a. u = 1, `θ = 2, n = 2` (`936` Masken) und u = 2, `θ = 4, n = 3` (`358` Masken) weiter treffen.

## 8. Reproduktion und Gegenproben

**[N]** `taskset -c 0,1 sh run.sh` im Ordner `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei/` (POSIX `sh`, höchstens zwei parallele Jobs, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, kein `pip`, Rückgabecode 0, Wandzeit: `9 min 9 s` (`9m9.325s` real, `12m32.561s` user, `0m1.367s` sys), alle Prüfungen und Gegenproben bestanden).

Geprüft werden:
1. Bau von `brent_u12`, `t1_fast`, `t1_filter` und Neuerzeugung von `models.txt` (SHA-256 gegen `opus-14-3-h6-saettigt/ref/models.sha256`).
2. `verify_qz_s1.py` und `verify_rho12.py` byteweise gegen `ref/qz_s1.txt` und `ref/rho12.txt`.
3. `brent_u12` auf u = 0 (`step = 100`, Abgleich gegen OST), u = 1 und u = 2 (`step = 20`), sowie die unabhängige Python-Referenz `brent_u12_ref.py`. Mit `FULL=1 sh run.sh` werden zusätzlich beide vollständigen `37 396`-Modell-Läufe gegen `ref/s0_u1.parts.txt` und `ref/s0_u2.parts.txt` byteweise verglichen.
4. `t1_fast` (gesamt und `--k12-rho0`) sowie `t1_filter` + `intersect_kmc.py` byteweise gegen `ref/t1_*.txt`.
5. **Absichtlich verfälschte Gegenproben:**
   - (a) `verify_qz_s1.py --false-pq` (erlaubt `p = q`): liefert `u2=40/882` statt `0/882` und `forced_unique=False`.
   - (b) `verify_qz_s1.py --false-drop` (streicht `c ≠ c_*`): liefert `u2=882/882`.
   - (c) `verify_rho12.py --false-k5` (`k = 5` statt `k ≤ 4`): Minimalüberlappung fällt auf `0`.
   - (d) `brent_u12_ref.py` bei abgeschwächtem Ziel `2`: liefert `FOUND` bei u = 1 und u = 2.
   - (e) Eine verfälschte Referenz (`other=0` ersetzt durch `other=1`) wird von `cmp` abgelehnt.

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Kopf), `STATUS.md` (Kopf), `LOG.md` (Auszug), der Auftrag, `versuche/V-OH6ST-h6-saettigt.md`, `versuche/V-OH6BU-h6-budget.md`, `opus-14-3-h6-nichtbinaer.md`, `opus-14-3-h6-budget.md`, `opus-14-3-h6-saettigt.md`, `opus-14-3-h6-rest.md` (§§1–5), `chatgpt-14-3-h6.md`, `chatgpt-14-3-h5-nichtbinaer.md` (§§3–5), `antigravity-saettigungsstarre.md`, `chatgpt-14-3-h4-sym.md`, sowie die Programme in `opus-14-3-h6-saettigt/src/` und `opus-14-3-h6-budget/src/`.
- Keine Subagenten, keine Fremdmodell-Anfragen, nichts ins Projektgedächtnis geschrieben.
- Rechenzeit (auf dieser Maschine mit vier Kernen): Volllauf `s_* = 0`, u = 2 etwa `3,9 min` Wandzeit; Volllauf `s_* = 0`, u = 1 etwa `15 min` Wandzeit; `stage_a` mit `Σ n_c ≤ 12` etwa `5 min`; `t1_fast` und `T1_new ∩ (UC1/KMC)` zusammen etwa `4 min`; alle übrigen Prüfungen je unter einer Minute.
