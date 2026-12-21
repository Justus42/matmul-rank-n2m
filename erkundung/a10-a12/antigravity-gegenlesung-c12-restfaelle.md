Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-gegenlesung-c12-restfaelle · Gegenlesung Dot, C₁₂-Restfälle

**Autor:** Antigravity (Gemini 4 Helium). **Auftrag:** [auftrag-antigravity-gegenlesung-c12-restfaelle.md](auftrag-antigravity-gegenlesung-c12-restfaelle.md) (Auftragsnummer `antigravity-gegenlesung-c12-restfaelle`). **Lesestand:** `b7a0293` (`main`).

**Belegarten.** *übernommen*: direkt aus der genannten Quelldatei zitiert oder abgeglichen. *hergeleitet*: eigene mathematische Prüfung oder Codeanalyse in diesem Bericht. *nachgerechnet*: eigene kurze Python-Kontrollen im Terminal sowie Nachlauf von [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py) (keine Zusatzdateien im Repo abgelegt). *vermutet*: nicht ausgeführte Hypothese in Teil 2. Eine Kennzeichnung gilt bis zum nächsten Wechsel.

---

## Teil 1: Urteil

### Gesamtübersicht

| Punkt | Gegenstand in Dot ([`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md)) | Urteil |
|---|---|---|
| 0 | §0: Übernommene Eingänge, K35a, `U_F` ohne Annullator, Budgets `Σ dim D_P` | **trägt mit Präzisierung** |
| 1 | §4.1: Nr. 5 (annullierbares `U`, ohne Binaritätsannahme) fällt | **trägt mit Präzisierung** |
| 2 | §4.2: Nr. 6 (annullierbares `U`, ohne Binaritätsannahme) fällt | **trägt mit Präzisierung** |
| 3 | §4.3: Nr. 7, kein Rang-eins-Fehler (bedingt auf §2(a)) | **trägt mit Präzisierung** |
| 4a | §2 (Z. 46–50): Nr. 7, `rk R = 2`, `Q` in konstanter Ebene + [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py) | **trägt mit Präzisierung** |
| 4b | §2 (Z. 52): Nr. 7, absorbierbarer Fehler `A ∥ E` | **trägt mit Präzisierung** |
| 4c | §2 (Z. 54–59): Nr. 7, Fano-Kubikfilter und gesamter Rang 2 | **trägt mit Präzisierung** |
| 4d | §2 (Z. 60–64): Nr. 7, Rang 3 (`j` binär auf zwei Punkten, `j, k` unabhängig) | **trägt mit Präzisierung** |
| 5 | §1: Y-Atome für Nr. 1 und 2, `mathscr D_rel`, `d · w = 0`, Momentenkopplung | **trägt mit Präzisierung** |
| 6 | §3: Nr. 8 (`D` binär, `Dg = U_F`, `f = D′g`, `g` binär, zweifarbiger Träger) | **trägt mit Präzisierung** |

**Hergeleitet.** In keinem Abschnitt wurde eine mathematische **Lücke** oder ein Gegenbeispiel gefunden. Alle behaupteten Ausschlüsse (§4.1, §4.2, §4.3 und §2 Rang 2 samt [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py)) **tragen**, ebenso umgehen §4.1 und §4.2 vollständig die beiden in [`antigravity-gegenlesung-c12-singulaer.md`](antigravity-gegenlesung-c12-singulaer.md) §4 festgestellten Lücken von [`chatgpt-c12-singulaere-projektion.md`](chatgpt-c12-singulaere-projektion.md) §3 (weder gemischte Syzygie noch `G = D(D + E)h₁` noch `E(a) ≠ 0` auf `{D = 0}` werden benutzt). An mehreren Stellen fehlen kurze Zwischenschritte oder Vorzeichen-/Körperpräzisierungen, die unten einzeln benannt sind.

---

### 0. §0: Übernommene Eingänge, K35a und Budgets `Σ dim D_P` — **trägt mit Präzisierung**

**Übernommen und abgeglichen.** Gegen [`opus-moonshot-c12.md`](opus-moonshot-c12.md) Tabelle und §3, [`codex-astra-e11-c12-f2.md`](codex-astra-e11-c12-f2.md) §§1–3, 6, [`antigravity-c12-reste.md`](antigravity-c12-reste.md) §§1–5, [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §§2–4 und [`chatgpt-c12-singulaere-projektion.md`](chatgpt-c12-singulaere-projektion.md) §§1, 3–4:

- **`S = ker Γ = JP₁`, `C = SP₁`, `U = S ∩ K^Ω`, `S_Y + b₀ S_Y = K^Y`, `S_Y = C_Y` bei `d_Ω = 1`:** **trägt.** Direkt gedeckt durch Astra §§1–2. Alle hier behandelten Reste erfüllen `d_Ω = 1` (Nr. 1, 2, 7, 8 explizit; Nr. 5, 6 wegen `u = 2`).
- **Normierter Außenvektor auf `Y_P`:** **trägt mit Präzisierung.** Nach Astra §1 sind binäre Beschriftungen in ursprünglichen Koordinaten zulässig; mit `a_t = λ_t⁻¹ P` ist `a_t` ein gemeinsames Vielfaches des binären Punkts `P`. (In §1 Z. 22 sollte die Bezeichnung des Normalisierungsfaktors `λ_t` konsistent mit [`antigravity-c12-reste.md`](antigravity-c12-reste.md) §1 Z. 36 gehalten werden.)
- **Zwölf Normalenspalten `(a × b)_i h_j` in `Z₄ ⊂ Z`, `Z ∩ S = 0`:** **trägt.** Gedeckt durch Astra §§1–2. Wie bereits in [`antigravity-c12-reste.md`](antigravity-c12-reste.md) §1 Z. 38 präzisiert, gilt bei C₁₂ `dim Z = 13 = dim Z₄ + 1`, sodass nur `λ⁻¹ Z₄ ⊆ HP₃` (nicht `λ⁻¹ Z ⊆ C`) folgt; Dot verwendet in §1 Z. 42 korrekt `F/λ ∈ Z₄^⊥`.
- **K35a:** **trägt.** Astra §1 Z. 18: Für jedes `j ∈ J \ {0}` sind `a₀ j, a₁ j, a₂ j` unabhängig; insbesondere hat kein `j ∈ J \ {0}` einen linearen Annullator (auch über `K̄`, da K35a eine Rangbedingung über `K` ist). Daraus folgt bei `u ≤ 2` zudem die Injektivität von `J → J_Y` (`chatgpt-c12-f2-e11-hebel.md` §1 Z. 30).
- **`U_F` überlebt und hat keinen linearen Annullator:** **trägt** (hergeleitet, unabhängig nachgerechnet). In [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §3 Z. 59 ist `U_F = R(X^[2]) · h = a^[2] · M` mit `M = R^T h` (also `R` `K`-linear in `X`, ohne die Koeffizienten `r_{jk} ∈ K` zu quadrieren!). Auf `Ω` gilt `a^[2] = p a + q b` mit `q ∝ λ⁻¹ ≠ 0`, und wegen `a · M = 0` folgt `U_F = q (b · M)`. In Charakteristik 2 ergibt `(a_i b - b_i a) · M = (M × (a × b))_i` für jedes `E ≠ 0` die Identität
  $$E(a) (b \cdot M) = (E \times M) \cdot (a \times b) = \sum_{i,j} (E \times r_j)_i (a \times b)_i h_j.$$
  Wegen `rk R ≥ 2` sind nicht alle `E × r_j` null, und die Unabhängigkeit der zwölf Spalten `(a × b)_i h_j` (`Z₄`) gilt auch über `K̄`. Das benötigt **keine** Binarität von `R`.
- **Budgets `Σ_P dim D_P = dim(HP₂)_Y + s` (`s = dim ⋂_P D_P`):** **trägt** (hergeleitet). Die sieben quadratischen Fano-Auswertungszeilen `q ↦ q(P)` (`P ∈ PG(2, F₂)`) haben Rang 6 mit einziger Relation `Σ_P q(P) = 0`. Daher ist `(HP₂)_Y ≅ im(P₂ ⊗ K⁴ → ⊕_P D_P^*)` der Annullator des diagonal eingebetteten `⋂_P D_P ⊆ ⊕_P D_P`, also exakt `dim(HP₂)_Y = Σ_P dim D_P − s` (Astra §3, §7; E₁₁ §1). Die in §§2, 4 verwendeten Einzelwerte stimmen alle mit den Quellen überein:
  - **Nr. 5** (`(11, 21), u = 2`): `HP₂` hat keinen linearen Annullator (`ker₂ = P₁ R`, `ker₃ = P₂ R`), `U_F ∈ U ∩ HP₂`, `f₀ ∈ U \ HP₂`, also `dim(U ∩ HP₂) = 1`, `dim(HP₂)_Y = 20`, `Σ dim D_P = 20 + s`.
  - **Nr. 6** (`(11, 20), u = 2`): `U ⊆ ℒ ⊆ HP₂`, also `dim(HP₂)_Y = 18`, `Σ dim D_P = 18 + s`.
  - **Nr. 7** (`(11, 20), u = 1`): `U = ⟨U_F⟩ ⊆ ℒ ⊆ HP₂`, also `dim(HP₂)_Y = 19`, `Σ dim D_P = 19 + s`.
  - **Nr. 8** (`(11, 21), u = 1, f ∉ HP₂`): `U = ⟨U_F⟩ ⊆ HP₂`, also `dim(HP₂)_Y = 20`, `Σ dim D_P = 20 + s`.

  Ebenso gilt wegen `⋂_P D_P ⊆ ⋂_P A_P = F₀` (da die sieben Fano-Punkte `K³` aufspannen, ist `⋂_P R(P)^⊥ = (im R)^⊥ = F₀`) exakt die Zerlegung
  $$\sum_P a_P + \Big(\sum_P b'_P - (\dim F_0 - s)\Big) = \sum_P \dim A_P - \big(\dim(HP_2)_Y + \dim F_0\big)$$
  mit `a_P = dim A_P / (D_P + F₀)` und `b'_P = dim F₀ / (F₀ ∩ D_P)`. Das Kürzen von `s` ist damit exakt. Die Gesamtwerte `Σ_P dim A_P` betragen `21` (`rk R = 3`, `dim F₀ = 1`), `21` (`rk R = 2`, Nullpunkt nichtbinär, `dim F₀ = 2`) und `22` (`rk R = 2`, Nullpunkt binär, `dim F₀ = 2`).
- **Verweis auf `R = (D, E, 0, 0)` in `singulaere-projektion` §3:** **trägt.** In [`antigravity-gegenlesung-c12-singulaer.md`](antigravity-gegenlesung-c12-singulaer.md) §4 wurde bereits geprüft, dass der rein algebraische Schluss `R = (D, E, 0, 0)` bei `L = 20` ohne Binaritätsannahme an `D` trägt; keine der beiden dortigen Lücken (Z. 61 und Z. 63) wird im vorliegenden Bericht verwendet.

---

### 1. §4.1: Nr. 5 fällt ohne Binaritätsannahme — **trägt mit Präzisierung**

**Hergeleitet.** Jeder Schritt trägt:
1. `f₀ ∈ U \ {0}` mit `Df₀ = 0` (`D ∈ P₁ \ {0}`) liegt außerhalb `HP₂`, weil `HP₂` in `(11, 21)` keinen linearen Annullator hat (`ker₂ = P₁ R`, `ker₃ = P₂ R`). Aus `f₀ = F_H + ℓ g` (`D ∤ ℓ`) und `DF_H + ℓ Q_D = BR` folgt modulo `D` (im faktoriellen Ring `K[X₀, X₁, X₂]/(D)`), dass `ℓ̄` jede Komponente von `R̄` teilt (sonst `ℓ̄ ∣ B̄`, `Q_D − MR = D ℋ`, K35a ⇒ `g ∈ HP₁`). Nach `GL₄(K)`-Wechsel auf `H` ist `R = (D, E, 0, 0)` mit `D, E` unabhängig, und nach Skalierung von `f₀` sowie Shift von `F_H` gilt `ℓ = E` (`f₀ mod HP₂ = Eg`). Modulo `D` erzwingt `Ē Q̄_D = B̄ (0, Ē, 0, 0)` die Form `Q_D = (DK₁, B₂, DK₃, DK₄)`; Shift von `g` um `K₁ h₁ + K₃ h₃ + K₄ h₄ ∈ HP₁` ergibt `Dg = B₂(a) h₂` mit `D ∤ B₂` (sonst K35a ⇒ `g ∈ HP₁`). Binarität von `D` oder `E` wird nirgends benutzt.
2. Aus `U ∩ HP₂ = ⟨U_F⟩` folgt `dim(HP₂)_Y = 20` und `Σ_P dim A_P ≥ 20 + dim F₀ = 22`. Daher ist `C₀ = {D = E = 0}` zwingend ein **binärer** Fano-Punkt (`7 · 3 = 21 < 22`), und es gilt `D_P + F₀ = A_P` überall. Insbesondere liegt an `C₀` (`A_{C₀} = K⁴`, `F₀ = ⟨e₃, e₄⟩`) die Projektion von `D_{C₀}` auf `(h₁, h₂)` surjektiv auf `K²`, sodass ein `t ∈ Y_{C₀}` mit `h₂(t) ≠ 0` existiert.
3. Aus `D(a_t) g(t) = B₂(a_t) h₂(t)` und `D(C₀) = 0` folgt `B₂(C₀) = 0`. Da `(D, E)` das homogene Ideal von `C₀` in `K[X₀, X₁, X₂]` erzeugt, gilt `B₂ = DM + EN` mit Linearformen `M, N ∈ P₁` (auch für nichtbinäres `D, E`!). Mit `Dh₁ + Eh₂ = 0` (Charakteristik 2) folgt `Dg = D(Mh₂ + Nh₁)`. Da `g − (Mh₂ + Nh₁) ∈ J`, liefert K35a `g ∈ HP₁`, Widerspruch.

**Präzisierungen (klein):**
- `f₀ mod HP₂ = Eg` gilt nach Skalierung von `f₀` und Absorption von `cDg = cQ_D` in `F_H`; `D ∤ B₂` beruht auf K35a; `Dg = D(Mh₂ + Nh₁)` verwendet Charakteristik 2 für das Pluszeichen (allgemein `Mh₂ − Nh₁`).
- Die Begründung funktioniert wörtlich auch über `K̄`, falls `f₀ ∈ U_{K̄}` annulliert wird (`dim_{K̄}(U_{K̄} ∩ (HP₂)_{K̄}) = dim_K(U ∩ HP₂) = 1`, da `f₀ ∉ (HP₂)_{K̄}` und `U_F ∈ U ∩ HP₂`).
- Der Verweis `(Helium §4.2)` in Z. 91 meint nur die Zielgestalt; Helium §4.2 setzte noch binäres `D` voraus, was hier tatsächlich entfallen kann.

---

### 2. §4.2: Nr. 6 fällt ohne Binaritätsannahme — **trägt mit Präzisierung**

**Hergeleitet.** Jeder Schritt trägt:
1. Aus `D𝓕 = BR + L_Q Q` mit `f₀ ∈ U ⊆ HP₂`, `f₀ ≠ 0`, folgt `D ∤ L_Q` (sonst `R mod D ≠ 0 ⇒ D ∣ B ⇒ 𝓕 − cQ ∈ P₁ R ⇒ f₀ = 0`). Mit `R = (D, E, 0, 0)` (nach `singulaere-projektion` §3, ohne Binarität von `D`) liefert die Reduktion modulo `D`: `Q = (DK₁, Q₂, DK₃, DK₄)` und `B̄ Ē + L̄_Q Q̄₂ = 0`.
2. `Ē ∤ Q̄₂` (sonst `Q = L′R + D𝓐`, per K35a `𝓐(a)·h = 0`, also `Q ∈ P₁ R`), daher `Q₂(C₀) ≠ 0` am Punkt `C₀ = {D = E = 0}`, auch wenn `C₀` nichtbinär ist. Damit `L_Q ≡ cE mod D` (`c ≠ 0`). Nach Skalierung und Änderung von `𝓕` um ein `Q`-Vielfaches gilt `L_Q = E` und `B ≡ Q₂ mod D` (Charakteristik 2). Mit `B = Q₂ + DM` ergibt komponentenweises Kürzen von `D` und Streichen von `MR` exakt
   $$\mathcal F = (F_1, 0, EK_3, EK_4), \qquad F_1 = Q_2 + EK_1, \qquad F_1(C_0) = Q_2(C_0) \neq 0.$$
3. Budgets bei `dim(HP₂)_Y = 18`, `dim F₀ = 2`:
   - **`C₀` binär:** `Q(C₀) = (0, Q₂(C₀), 0, 0) ≠ 0` und `𝓕(C₀) = (F₁(C₀), 0, 0, 0) ≠ 0` annihilieren `D_{C₀}` (wegen `f₀ ∈ U`), also `D_{C₀} ⊆ F₀`, `a_{C₀} = 2`. Die Budgetidentität `Σ a_P + (Σ b'_P − (2 − s)) = 22 − 20 = 2` erzwingt `a_P = 0` für alle sechs `P ≠ C₀` (also `D_P + F₀ = A_P`) und `Σ_{P≠C₀} b'_P ≤ 2 − s ≤ 2`, also mindestens vier volle Punkte (`D_P = A_P`) unter `P ≠ C₀`.
   - **`C₀` nichtbinär:** `Σ a_P + (Σ b'_P − (2 − s)) = 21 − 20 = 1`, also `Σ a_P ≤ 1` (höchstens ein Punkt mit `D_P + F₀ ≠ A_P`) und `Σ(a_P + b'_P) = 3 − s ≤ 3` (mindestens vier volle Punkte).
4. An jedem vollen Punkt `P ≠ C₀` gilt `K₃(P) = K₄(P) = 0`: bei `D(P) ≠ 0` wegen `Q(P) ∈ K R(P)` (Komponenten 3, 4); bei `D(P) = 0` (also `E(P) ≠ 0`) wegen `𝓕(P) ∈ K e₂` (Komponenten 3, 4). Da eine binäre Fano-Gerade nur drei Punkte enthält, spannen je vier binäre Punkte `F₂³` auf, sodass `K₃ = K₄ = 0` identisch folgt.
5. Danach liegen `Q` und `𝓕` in `im R = F₀^⊥`. An jedem Punkt `P ≠ C₀` mit `D_P + F₀ = A_P` folgt analog `F₁(P) = 0`: bei `D(P) ≠ 0` aus `Q(P) ∥ R(P)` (das funktioniert auch bei `E(P) = 0`!) ⇒ `Q₂(P) = E(P) K₁(P) ⇒ F₁(P) = 0`; bei `D(P) = 0` aus `𝓕(P) = (F₁(P), 0, 0, 0) ∈ K e₂ ⇒ F₁(P) = 0`. In beiden Fällen von `C₀` verschwindet die Quadrik `F₁` an mindestens sechs binären Punkten; da die einzige quadratische Fano-Relation die Gesamtsumme ist, erzwingt das `F₁ ≡ 0`, im Widerspruch zu `F₁(C₀) ≠ 0`.

**Präzisierungen (klein):** Charakteristik 2 tritt in den Vorzeichen von `B = Q₂ + DM`, `F₁ = Q₂ + EK₁` und `Q₂(P) = E(P) K₁(P)` auf (in allgemeiner Charakteristik `F₁ = −Q₂ + EK₁`, weiterhin `F₁(C₀) = −Q₂(C₀) ≠ 0`). Die Nichtkollinearität von vier binären Fano-Punkten sollte kurz erwähnt werden. Wie §4.1 gilt der Beweis auch über `K̄` (und berührt die Lücken in `singulaere-projektion` §3 nicht).

---

### 3. §4.3: Nr. 7, kein Rang-eins-Fehler — **trägt mit Präzisierung**

**Hergeleitet.** Jeder Schritt trägt (unter Voraussetzung von §2(a) zum Ausschluss von `K₃ = K₄ = 0`):
1. In Nr. 7 (`(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1)`) ist `U = ⟨U_F⟩ ⊆ ℒ ⊆ HP₂` nicht annullierbar. Wenn ein erster Rang-eins-Fehler vorliegt (`u(h) = (d₀, d₁, d₂) f₀` mit `f₀ ∈ ℒ \ {0}` und `D f₀ = 0`, wobei `u` nicht auf ganz `H` verschwindet), liegt `f₀` in `HP₂ \ U`, sein Y-Teil ist nichtnull und nur am Fehlerpunkt `P₀` getragen (und automatisch `D(P₀) = 0`).
2. Die formale Reduktion aus §4.2 greift unverändert (`R = (D, E, 0, 0)`, `Q = (DK₁, Q₂, DK₃, DK₄)`, `𝓕 = (F₁, 0, EK₃, EK₄)`, `Q₂(C₀) ≠ 0`). An vollen Punkten `P ≠ C₀` folgt `K₃(P) = K₄(P) = 0`, außer möglicherweise bei `P = P₀` mit `D(P₀) = 0`.
3. Budget `Σ dim D_P = 19 + s`, also `Σ dim(A_P / D_P) = Σ dim A_P − 19 − s`:
   - **`C₀` nichtbinär:** höchstens `2 − s ≤ 2` nichtvolle Punkte ⇒ mindestens fünf volle Punkte; nach Streichen von `P₀` bleiben mindestens vier (nicht kollinear) ⇒ `K₃ = K₄ = 0`.
   - **`C₀` binär, `P₀ = C₀`:** höchstens `3 − s ≤ 3` nichtvolle Punkte; `C₀` selbst ist wegen `Q₂(C₀) ≠ 0` nicht voll ⇒ mindestens vier volle Punkte `P ≠ C₀ = P₀` ⇒ `K₃ = K₄ = 0`.
   - **`C₀` binär, `P₀ ≠ C₀`:** höchstens `3 − s ≤ 3` Defizitdimensionen; `C₀` verbraucht wegen `Q(C₀) ≠ 0` und `𝓕(C₀) ≠ 0` mindestens zwei davon (`D_{C₀} ⊆ F₀`) ⇒ unter den sechs Punkten `P ≠ C₀` ist höchstens einer nicht voll. Bei `D(P₀) ≠ 0` bleiben mindestens vier volle Punkte (dieser Unterfall entfällt sogar automatisch wegen `D(P₀) = 0`). Bei `D(P₀) = 0` ist `D = 0` die eindeutige binäre Fano-Gerade durch `C₀` und `P₀`; von den vier Punkten außerhalb dieser Geraden sind mindestens drei voll, und je drei Punkte außerhalb einer Fano-Geraden sind nicht kollinear (jede andere Gerade schneidet `D = 0` in einem Punkt, trifft also das Komplement nur in zwei Punkten) ⇒ `K₃ = K₄ = 0`.
4. Damit liegt `Q = (DK₁, Q₂, 0, 0)` in der konstanten Koeffizientenebene von `R`, was durch §2(a) ausgeschlossen ist.

**Präzisierung:** Kurz explizit notieren, warum ein Rang-eins-Fehler ein `f₀ ∈ ℒ \ U` mit `D f₀ = 0` (und `D(P₀) = 0`) liefert. Die Schlussfolgerung hängt direkt an §2(a).

---

### 4. §2: Nr. 7 — Ausschlüsse, [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py) und Fano-Kubikfilter

#### 4a. `rk R = 2`, `Q` in konstanter Koeffizientenebene und [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py) (Z. 46–50) — **trägt mit Präzisierung**

**Hergeleitet.**
- `W = XQ₂ + YQ₁ ≠ 0` (sonst erzwingt Teilerfremdheit von `X, Y` ein `Q ∈ P₁ R`). Aus `D_P ⊆ A_P := {R(P), Q(P)}^⊥`, `F₀ = ⟨e₃, e₄⟩` und `dim(HP₂)_Y = 19` folgt `Σ dim A_P ≥ 21`. Bei nichtbinärem `d` liegt das ungefilterte Budget bei `21`, also `W(P) = 0` für alle sieben Fano-Punkte; bei binärem `d` liegt es bei `22`, also ist höchstens ein `P ≠ d` mit `W(P) ≠ 0` möglich (und dann `Q(d) = 0`).
- **Fall `W(P) = 0` für alle sieben Punkte:** `W = c₁ C₁ + c₂ C₂ + c₃ C₃` (`c ∈ K³ \ {0}`) in den drei binären Fano-Kubiken. Auf jedem rohen binären Rahmen `α + zβ` (`N = α × β`) gilt `C_i(α + zβ) = z(1 + z) N_i` (nachgerechnet für alle 42 Rahmen), also `W(α + zβ) = z(1 + z) c · N`. Auf allen aktiven `Ω`-Stellen mit `(h₁, h₂) ≠ (0, 0)` gilt `W = 0`, also `N ∈ c^⊥`; damit liegen die sechs Normalenspalten in `c^⊥ ⊗ K²` (Dimension `4 < 6`), Widerspruch zur Unabhängigkeit von `Z₄` (auch über `K̄`).
- **Fall `d` binär, `W(P) ≠ 0` an genau einem `P ≠ d`:** Per `GL₃(F₂)` auf `d = e₁, P = e₃`, per `GL₂(K)` auf `(h₁, h₂)` auf `R = (Y, Z, 0, 0)` (erhält `im R` und den Rang 6 von `N ⊗ (h₁, h₂)`), und durch Skalieren von `Q` auf `W(P) = 1`. Das Polynom `δ(X, Y, Z) = Z(Z + X)(Z + Y)` wertet an `e₃` zu 1 und an den anderen sechs Fano-Punkten zu 0 aus (nachgerechnet). Somit `W = δ + c₁ C₁ + c₂ C₂ + c₃ C₃`; auf `α + zβ` heißt `W = 0` äquivalent `c′ · N = δ(α + zβ)` mit `c′ = z(1 + z) c ∈ K³`. Da `α ≠ β` und `z` transzendent ist, gilt `(Y(α + zβ), Z(α + zβ)) ≠ (0, 0)` auf allen 42 Rahmen, sodass auf aktiven Stellen `(h₁, h₂) ∝ (Z, Y)` und die Normalenzeile proportional zu `N ⊗ (Z, Y)` ist.

**Nachgerechnet (`pruefer.py`).**
- Eigener Lauf von [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py) liefert exakt `ausgabe.txt`: `{0: 1, 1: 20, 2: 147, 3: 220, 4: 189, 5: 32}` (609 Mengen, kein Rang 6).
- **Vollständigkeit der Rekursion `rec` (hergeleitet):** Für jedes `c′ ∈ K̄³` sei `act = {i : c′ · n_i = f_i}` und `V = span_{F₂}{n_i : i ∈ act}`. Da alle `n_i ∈ F₂³` liegen, gilt `dim_{K̄} span_{K̄}(N(act)) = dim_{F₂} V`. Wählt man eine `F₂`-Basis `i₁ < … < i_r` aus `act`, so besucht `rec` exakt die zugehörige `F₂`-lineare Abbildung `span` auf `V`, und wegen der `K̄`-Linearität von `c′` stimmt `{i : span.get(n_i) == f_i}` exakt mit `act` überein. Der bruchfreie Gauß in `rank(rows, pm)` berechnet exakt den Rang über `F₂(z)` (invariant unter `F₂(z) ⊂ K̄`). Unabhängige Cramer-Kontrolle über alle regulären Dreiertupel im Terminal liefert 400 verschiedene Vollrang-Mengen mit Maximalrang 5; Unterräume mit `dim V ≤ 2` haben ohnehin Rang `≤ 2 · 2 = 4 < 6`.
- Auch der Sonderfall `c′ = 0` (`{f = 0}`: 18 Rahmen auf den drei Geraden `Z = 0`, `Z = X`, `Z = Y` mit Normalen `4, 5, 6`) **ist** in `done` enthalten und hat Rang 4 (nachgerechnet).

**Präzisierungen (klein):**
- Die leere Menge `act = ()` (der Schlüssel `{0: 1}`) stammt von `span = {0: 0}`, nicht von `c′ = 0`; `c′ = 0` wird als die 18-elementige Menge `{f = 0}` (Rang 4) geprüft.
- Explizit vermerken, dass die Abdeckung auch für `c′ ∈ K̄³` gilt (`n_i ∈ F₂³`), dass `Q` nicht binär sein muss und dass `(Y, Z)` auf keinem der 42 Rahmen identisch verschwindet. (`dot` in `pruefer.py` Z. 4–5 ist ungenutzter Code.)

#### 4b. Absorbierbarer Fehler `A ∥ E` (Z. 52) — **trägt mit Präzisierung**

**Hergeleitet.** Nach Absorption von `AQ` in `𝓕` ergibt `D′ Q_F + E 𝓕 = BR` nach Wedge mit `R` sofort `E ∣ (R ∧ Q_F)`. In ursprünglichen binären Außenkoordinaten gilt `R = M(X₀, X₁, X₂)^T`, `Q_F = M(X₀², X₁², X₂²)^T`, sodass die Komponenten von `R ∧ Q_F` durch `Λ² M` auf die drei binären Fano-Kubiken abgebildet werden; bei `rk R = 3` ist `gcd(R ∧ Q_F) = 1` (auch über `K̄`), und jede nichtnullige Komponente verschwindet auf allen sieben Fano-Punkten. Eine nichtbinäre Gerade enthält höchstens einen Fano-Punkt, der quadratische Restfaktor müsste an sechs binären Punkten verschwinden (unmöglich) ⇒ `E` ist binär.
- **`rk R = 2`, Nullpunkt binär:** Der Drei-Rechtsformen-Schluss aus [`chatgpt-e11-f2-letzter-datensatz.md`](chatgpt-e11-f2-letzter-datensatz.md) §§3–5 trägt ohne die volle lokale Sättigung `A_P = D_P + F₀`: `j = (X + Y)T₁`, `k = (X + Y)T₂`, `i = XT₁ = YT₂` sind nach K35a in `J \ {0}`, und wegen der Injektivität von `J → J_Y` sind alle drei disjunkten Y-Paarträger wirklich belegt und die drei Formen unabhängig. Die Eindeutigkeit der ersten Fehlersyzygie `(D′, X)` folgt hier (anders als in E₁₁ §3, wo `Q` fehlt!) aus `singulaere-projektion` §4 zusammen mit §2(a) (`Q ∉ (*, *, 0, 0)`). Damit folgt die Binarität von `j, k, i` wie in E₁₁ §4 und der Widerspruch in `⟨2, 2, 3⟩` wie in E₁₁ §5.
- **`rk R = 2`, Nullpunkt `d` nichtbinär:** Setze `E = X` binär. **Präzisierung:** `X ∈ span(R)` ist noch mit zwei Zeilen zu begründen — läge `X` nicht in `span(R)`, so wären `R̄ = (L̄₁, L̄₂, 0, 0)` modulo `X` unabhängig, und `R̄ ∧ Q̄_F = det(L̄₁, L̄₂) · xy(x + y) ≠ 0` widerspräche `X ∣ R ∧ Q_F`. Danach ist `R = (X, Y, 0, 0)`, `Q_F = (X², Y_F, 0, 0)` mit `Y_F = Y(X^[2])`. Auf der binären Geraden `X = 0` verschwindet `Y_F(d)` genau dann, wenn `d` binär ist (`d = (0, d₁, d₂)` mit `βd₁ + γd₂ = 0 ⇒ βd₁² + γd₂² = βd₁(d₁ + d₂) ≠ 0`), also `Y_F(d) ≠ 0` und `Ȳ ∤ Ȳ_F`. Reduktion modulo `X` gibt `D′ = Y` (nach Skalierung und Shift von `f` um `U_F`). Die Identität `YQ_F + X(Y_F + XY) e₁ = Y_F R` gilt in Charakteristik 2 exakt, ebenso `R mod X ≠ 0 ⇒ 𝓕 ≡ (Y_F + XY, 0, 0, 0) mod P₁ R`. An allen drei binären Punkten auf `X = 0` ist `(Y_F + XY)(P) = Y(P) ≠ 0`, und `21 = 19 + dim F₀` gibt `D_P + F₀ = R(P)^⊥`, sodass `h₁` an allen drei Punkten nichtnull ist — Widerspruch zum Einpunktträger von `f_Y`.

#### 4c. Fano-Kubikfilter und Rang 2 (Z. 54–59) — **trägt mit Präzisierung**

**Hergeleitet.**
- **Kubikfilter (Z. 54):** Wenn `M ∈ P₁ \ {0}` alle Ausnahmepunkte (`Q(P) ∉ K R(P)`) annulliert und die `b_P` (`M(P) Q(P) = b_P R(P)`, `b_d` frei bei `R(d) = 0`) Summe null haben, interpoliert eine Quadrik `B ∈ P₂` die `b_P`. Dann verschwindet `MQ + BR` (in Charakteristik 2) an allen sieben Fano-Punkten, ist formal nichtnull (`Q ∉ P₁ R`, `R` primitiv mit `rk R ≥ 2`) und daher eine nichttriviale `K`-Linearkombination der zwölf Fano-Kubiken `C_i e_j`. **Präzisierung:** Die Unabhängigkeit dieser zwölf Kubiken entsteht auf `Ω`, wo sie zu `z(1 + z) λ⁻³ Z₄` (Rang 12, Astra §2) auswerten.
- **Kostenzerlegung (Z. 56):** Exakt (vgl. §0). `Q(P)|F₀ = 0` an einer Ausnahme erzwingt `a_P ≥ 1`. Wegen `Σ_P Q(P)|F₀ = 0` gibt es bei `|S_nz| ≥ 2` einen nichtnulligen Vektor in `ker(⊕_P W_P → F₀^*)` (`W_P = (F₀ ∩ D_P)^⊥ ⊆ F₀^*`, `dim W_P = b'_P`, `dim Σ_P W_P = dim F₀ − s`), also `Σ b'_P − (dim F₀ − s) ≥ 1`.
- **Rang 2, Nullpunkt nichtbinär (Z. 58):** Budget `21 − (19 + 2) = 0` erzwingt `a_P = 0` überall und `Σ b'_P = dim F₀ − s`, also `Q(P)|F₀ = 0` überall und keine Ausnahmen. `M ∈ P₁` hat drei Freiheitsgrade gegenüber einer homogenen Paritätsbedingung ⇒ Widerspruch. **Vollständig dicht.**
- **Rang 2, Nullpunkt `d` binär (Z. 59):** Da `b_d` stets frei ist (auch wenn `d` selbst Ausnahme ist!), dürfen die Ausnahmen nicht alle auf einer Geraden liegen; insbesondere gibt es mindestens drei. Aus `Σ dim(A_P / D_P) = 22 − 19 − s = 3 − s ≤ 3` folgen genau drei nichtkollineare Ausnahmen, `s = 0`, `dim(A_P / D_P) = 1` an den drei Ausnahmen und `D_P = A_P` an den vier Nichtausnahmen. **Präzisierung zur Ausschließung von `k = 2` (und proportionalen drei Restriktionen):** Für allgemeines `s` gilt `Σ a_P + (Σ b'_P − (2 − s)) = 1`; bei genau zwei nichtnulligen Restriktionen (Summe 0, also gleich) ist `dim(W_{P₂} + W_{P₃}) = 1 < 2`, sodass `s ≥ 1` und `Σ b'_P − (2 − s) ≥ 1` neben `a_{P₁} = 1` insgesamt `≥ 2 > 1` verbraucht. Bei drei nichtnulligen proportionalen Restriktionen gilt ebenso `Σ b'_P − (2 − s) ≥ 2 > 1`. Also sind alle drei Restriktionen an den Ausnahmen nichtnull und paarweise unabhängig.
  Im nichtabsorbierbaren Fehler `D′ Q_F + E 𝓕 = BR + AQ` sind `A, E` unabhängig. Projektion modulo `im R` (wo auch `(Q_F)_⊥ = (R(X^[2]))_⊥ = 0`!) gibt `E 𝓕_⊥ = A Q_⊥`, also `Q_⊥ = E L_⊥`, `𝓕_⊥ = A L_⊥` mit `rk L_⊥ = 2`. Von den vier Nichtausnahmen annulliert `L_⊥` höchstens eine, also `E = 0` an mindestens drei (genau drei, da eine Gerade nur drei Fano-Punkte hat); somit ist `E` binär, alle drei Punkte auf `E = 0` sind volle Nichtausnahmen, und `ker L_⊥` liegt außerhalb. An mindestens zwei von `P₀` verschiedenen Punkten auf `E = 0` folgt `𝓕_⊥(P) = A(P) L_⊥(P) = 0` mit `L_⊥(P) ≠ 0`, also `A(P) = 0`, damit `A ∥ E`, Widerspruch. **Vollständig dicht.**

#### 4d. Rang 3 (Z. 60–64) — **trägt mit Präzisierung**

**Hergeleitet.** `dim F₀ = 1`, `Σ dim A_P = 21`, Gap `2 − s ≤ 2`. Bei `0` oder `1` Ausnahme bleiben `M` mindestens zwei Freiheitsgrade vor der einen Paritätsbedingung; der Kubikfilter erzwingt genau zwei Ausnahmen, `s = 0`, alle fünf übrigen Punkte voll, und gleiche nichtnullige Restriktionen auf `F₀` (sonst `Σ a_P = 2 > 1`).
- **Präzisierung:** `R = (X, Y, Z, 0)` gilt nach einem `GL₄(K)`-Wechsel auf `H` (nicht der binären Außenkoordinaten!); die zwei Ausnahmen werden per `GL₃(F₂)` auf `e₁, e₂` gesetzt (gefolgt vom passenden `GL₃(K)`-Wechsel auf `h₁, h₂, h₃`).
- `Q₄` ist dann bis auf Skalar `(X + Y)(X + Y + Z)` (nachgerechnet: exakt 1 an `e₁, e₂`, 0 sonst). Aus `E 𝓕₄ = A Q₄` folgt `E ∈ {X + Y, X + Y + Z}` (ohne Ausnahmen auf `E = 0`).
- Auf `E = 0` (binäre Koordinaten `x, y`) verschwindet das transversale Residuum von `Q mod E` an drei Punkten von `P¹(F₂)`, also identisch als Grad-2-Form; `R̄ ∧ Q̄ = c · xy(x + y) v` und `R̄ ∧ Q̄_F = xy(x + y) v` (`v ≠ 0`). Wegen `D′ ∦ E` ist `c ≠ 0`; nach Shift von `f` um `U_F` folgt `Q = c Q_F + EL + B′R`, `f = Aj`, `U_F = c⁻¹ Ej` mit `j = L(a)·h ∈ HP₁ \ {0}`.
- **Präzisierung:** `P₀ ∈ {E = 0}` folgt aus `f_Y(P₀) ≠ 0` und `j_Y = 0` außerhalb `E = 0`; `|supp(j_Y)| = 2` folgt aus `dim U = 1` und K35a (bei nur einem Stützpunkt gäben zwei Linearformen durch ihn zwei unabhängige Elemente in `U`). Da in Nr. 7 `ℓ₀ = 1` gilt, sind alle Punkte `P ≠ P₀` gute Y-Atome (§1), sodass `j` bis auf Skalar binär ist.
- Die analoge Rechnung auf der zweiten Geraden `E′ = 0` ergibt `U_F = E′ k` mit `k ∈ HP₁` (Faktor `c′ ≠ 0` per K35a). Wäre `j ∥ k`, so annullierte eine Kombination von `E, E′` die Form `j` gegen K35a; also sind `j, k` unabhängig. Die Binarität von `k` wird korrekt nicht behauptet.

---

### 5. §1 (Nr. 1, 2) und §3 (Nr. 8) — kürzeres Urteil

#### §1: Y-Atome für Nr. 1 und 2 — **trägt mit Präzisierung**

**Hergeleitet.** Die Herleitung der lokalen Y-Normalform (Z. 22–32) trägt: `M = (G₁ ∩ G₂) + (G₁ ∩ G₃) + (G₂ ∩ G₃)` hat Quotientenbilder, die sich paarweise trivial schneiden, also `Σ dim Ḡ_c ≤ (3/2) dim(E_P^*/M)` gegen die Aufspannbedingung `≥ 2 dim(E_P^*/M)` ⇒ `M = E_P^*`; ebenso sind die drei Paarschnitte modulo `T = ⋂_c G_c` direkt. Das liefert die Zerlegung in Paar-Diagonalen, Dreier-Summen-Null-Ebenen (Defekt `1`, `ℒ_Y`-Richtung `(b₂ + b₃, b₁ + b₃, b₁ + b₂)`) und freie Einzelkoordinaten (Defekt `1`). *Präzisierung:* `S_P` ist über `F₂` definiert, weil `Γ` in ursprünglichen Koordinaten binär ist und `S_Y = ⊕_P S_P` (bei `d_Ω = 1`) eine koordinatenweise Blockzerlegung über `F₂` ist; die Formulierung zu `λ_t` in Z. 22 ist etwas gedrängt.

Die Rohformeln auf Paaren (`Q_c = ℓ_d R, Q_d = ℓ_c R`) und Dreiern (`Q₁ = Q₃ + ℓ₂ R, Q₂ = Q₃ + ℓ₁ R`) tragen, ebenso `mathscr D_rel` (Z. 36): Aus `b_d + b_e = det(v, w) ℓ_c(v)/(ℓ₁(v)ℓ₂(v)ℓ₃(v))` folgt die Gleichheit von `T_h(Q_c(w)) mod P` auf den drei Plätzen einer Dreiergruppe und damit `T_h(R) ∈ K P`. Nach Ausquotientieren des dreidimensionalen fehlerfreien Kerns (`singulaere-projektion` §4) bleiben höchstens vier Zeilen und fünf Spalten (Nr. 1) bzw. zwei Zeilen und drei Spalten (Nr. 2), mit primitivem Kernerzeuger vom Grad `1–4` bzw. `1–2` (Grad `0` würde `H` binär machen und `u(h) = 0` erzwingen). Sowohl `d · w = 0 ⇒ Δ_t ∥ d` außerhalb der Trägergeraden (Z. 40) als auch `dim Z₄^⊥ = 3` mit vollständigem Träger auf `L₀` (Z. 42) tragen.

#### §3: Nr. 8 (`D` binär, `Dg = U_F`, `f = D′g`, `g` binär) — **trägt mit Präzisierung**

**Hergeleitet.** Die Ausgangsdaten aus E₁₁-Hebel §3 und Helium §2 stimmen (inkl. `rk R = 2 ⇒` binärer Nullpunkt aus `Σ dim A_P ≥ 22`).
- Kontraktion mit `η ∈ F₀` mod `D` erlaubt nach Shift `Q_D ∈ im R = F₀^⊥`. Da `⋂_P D_P ⊆ F₀`, liegt `(gM)_Y` für jede auf `{D = 0} ∩ PG(2, F₂)` verschwindende Linearform `M` in `(HP₂)_Y` (die punktweisen Werte `(M(P)/D(P)) Q_D(P)` sind einzeln orthogonal zu `⋂_P D_P`). Der Zuwachs um zwei Dimensionen erzwingt mindestens zwei binäre Punkte auf `D = 0`, also ist **`D` binär**.
- An den drei binären Punkten auf `D = 0` gilt `Q_D(P) ∈ (D_P + F₀)^⊥ = K R(P)`. Sowohl der Fall `rk R = 2, D ∈ span(R)` (Widerspruch zu `Q_D ∉ (D, R)`) als auch `rk R̄ = 2` (Kürzen von `XY(X + Y)` liefert `D′̄ = c ℓ̄`, `Q_D − c Q_F ∈ (D, R)` mit linearem `R`-Koeffizienten, nach Shift `Dg = U_F`, `f = D′g`) tragen. Der formale Gegenzeuge aus [`antigravity-c12-reste.md`](antigravity-c12-reste.md) §2 scheitert tatsächlich an `Q_D([0:0:1]) = (0, 1, 0, 0) ∉ K(0, 0, 1, 0)`.
- `g_Y` trägt auf genau zwei binären Punkten `{P₀, Q₁}` (`Q₁ = {D = D′ = 0}`); alle fünf anderen Punkte sind gut (§1), sodass `z ↦ D(a) z ∈ U` + K35a die Binarität von `g` bis auf Skalar erzwingt.
- **Präzisierung zum zweifarbigen Träger (Z. 85):** In der `2 × 2`-Matrix zu `(x₀, x₁) ⊗ (y₀, y₁)` (mit `D(A_t v) = x₀ s + x₁ t`, `Q_t^{g_0}(v) = y₁ s + y₀ t`) liefert selbst das über `F₂` wie eine Summe aussehende Quadrat `(s + t)² = s² + t²` nur den einzelnen Rang-eins-Block `[[1, 1], [1, 1]]` (und `s²` bzw. `t²` nur `[[0, 1], [0, 0]]` bzw. `[[0, 0], [1, 0]]`). Erst ein Produkt zweier **verschiedener** binärer Linearformen `ℓ₁ ℓ₂` in beiden Reihenfolgen erreicht die Rang-zwei-Zielmatrix `I₂`. Das Argument trägt also exakt.

---

### Wo `F₂` gebraucht wird (und stillschweigende Annahmen)

**Hergeleitet.**
- **§0:** Die Budgets `Σ dim D_P = dim(HP₂)_Y + s`, `Σ dim A_P ∈ {21, 22}` und die Nichtkollinearität von vier Punkten bzw. drei Punkten außerhalb einer Geraden nutzen `PG(2, F₂)` (sieben Punkte, Geradengröße 3, `rk ev₂ = 6` mit einziger Relation `Σ_P q(P) = 0`). Die Unabhängigkeit von `U_F` und `Z₄` ist (bedingt auf `Z₄`) körperunabhängig, nutzt aber in `R(X^[2])` Charakteristik 2.
- **§4.1:** Die formalen Schritte (`R = (D, E, 0, 0)`, `Dg = B₂ h₂`, `B₂ = DM + EN`, K35a) sind körperunabhängig (bis auf das Pluszeichen in Charakteristik 2). `F₂` wird nur im Fano-Budget `21 < 22` gebraucht, das `C₀` binär erzwingt.
- **§4.2:** Die formale Reduktion ist körperunabhängig (bis auf das Vorzeichen in `F₁ = Q₂ + EK₁`). `F₂` wird für `Σ dim A_P ∈ {21, 22}`, die Nichtkollinearität von vier Fano-Punkten und `ev₂` (`6` Nullstellen ⇒ `F₁ ≡ 0`) gebraucht.
- **§4.3:** Wie §4.2; zusätzlich im Fall `C₀` binär, `P₀ ≠ C₀`, `D(P₀) = 0` die Fano-Geometrie (Gerade hat 3 Punkte, Komplement 4 Punkte ohne kollineares Tripel), sowie §2(a).
- **§2:** Stark `F₂`-spezifisch: `C_i(α + zβ) = z(1 + z) N_i`, `GL₃(F₂)`-2-Transitivität, die 42 binären Rahmen in [`pruefer.py`](chatgpt-c12-restfaelle/pruefer.py) (samt `F₂`-Linearität von `span` und `F₂[z]`), das Fano-Kubikfilter (`ev₂`, `ev₃`, zwölf Fano-Kubiken auf `Ω`), `E ∈ {X + Y, X + Y + Z}` in Rang 3 und die Binarität von `j` via §1. Die Voraussetzung, dass der bewegte Parameter `z` transzendent über `F₂` ist, sichert `(Y, Z) ≠ (0, 0)` auf allen 42 Rahmen.
- **§1 und §3:** `F₂` liefert die drei binären Nullfarben (`b₁, b₂, b₃` verschieden, `ℓ₁ + ℓ₂ + ℓ₃ = 0`, `det(ℓ_d, ℓ_e) = 1`), den binären Blockzerfall von `S_Y`, die Fano-Auswertung für `D` binär und `Q_D − c Q_F ∈ (D, R)` (mit `XY(X + Y)` auf `P¹(F₂)`) sowie den `2 × 2`-Rang-zwei-Test in Charakteristik 2.

Es wurden **keine** stillschweigend stärkeren Binaritätsannahmen in §4.1, §4.2, §4.3 oder §2 gefunden.

---

## Teil 2: Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **Nr. 7, Rang 3 über gemeinsame Projektion auf `(E, E′, j, k)` (`vermutet`).** Anders als in Nr. 8 liefert §2(d) zwei verschiedene binäre Nullgeraden `E, E′` von `Q₄` mit `U_F = c⁻¹ Ej = c′⁻¹ E′k` und unabhängigen `j, k ∈ HP₁`. Eine gemeinsame Projektion, die `j` (binär, auf zwei Punkten) zusammen mit dem noch nicht binären `k` (auf `E′ = 0`) gegen den zweifarbigen Träger von `U` stellt, könnte diesen Restfall ohne vorzeitige Binaritätsannahme an `k` weiter einengen.
2. **Nr. 8: Kopplung des zweifarbigen `U`-Trägers an `Z₄` (`vermutet`).** In §3 müssen auf `supp(U)` beide Reihenfolgen der Farben `(ℓ₁, ℓ₂)` und `(ℓ₂, ℓ₁)` vorkommen, während `D(a_t) = 0` auf der binären Geraden `D = 0` zugleich `U_F = 0` erzwingt. Ein kleiner endlicher Test, der die zulässigen `(D, g₀)`-Blöcke mit der Rang-12-Bedingung von `Z₄` (und `f = D′g`) kombiniert, könnte klären, ob dieser verbleibende Ast noch Lösungen zulässt.
3. **Nr. 1 und 2: Auswertung des kleinen Büschels `mathscr D_rel` (`vermutet`).** Die Grad-`≤ 4`- bzw. Grad-`≤ 2`-Grenze für den vierten `H`-Generator aus §1 erlaubt zusammen mit dem `d · w = 0`-Filter (Nr. 1) und `rk(Z₄|_I) = |I| − 3` auf `L₀` vermutlich einen kompakten Falltest nach Atomtypen (insbesondere für Grad 1 in Nr. 1 und die wenigen Paarungen in Nr. 2), ohne das vollständige Pfadmodell aufzubauen.
