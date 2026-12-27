Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, nichtbinärer Teil, u = 1 und u = 2: Ausschluss von `ρ′ = 1, κ₀ = 13`, Satz P und vollständige Leerung von u = 2

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-u-eins-zwei-rest.md` (Auftragsnummer `antigravity-14-3-h6-u-eins-zwei-rest`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei-rest/`. Zweig: `antigravity-14-3-h6-u-eins-zwei-rest` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind `(IH₁₄)` und die Berichte zu 14.3. `R₂(14)` ist kein Eingang. Während der Arbeit erschien `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest.md` auf `origin/main` (`u = 0`); dieser Bericht bleibt streng auf `u = 1` und `u = 2` beschränkt (der `j = 14`-Teil von Satz 3 fällt lediglich als Nebenbefund auch für `u = 0` ab).

**Abhängigkeit von nicht gegengelesenen Berichten:** Die folgenden Schlüsse bauen auf den nicht gegengelesenen Berichten `antigravity-14-3-h6-u-eins-zwei.md` (AG1), `opus-14-3-h6-nichtbinaer.md` (ONB), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-saettigt.md` (OST), `opus-14-3-h6-rest.md` (OHR) und `chatgpt-14-3-h6.md` (H6) auf. Insbesondere stammen `κ₀ ≤ 11` bei `ρ′ = 0` und die `Q_z`-Zerlegung (`verify_qz_s1.py`) aus AG1 §3, Lemma A und Lemma B (`β_c − w_c ≥ 2ρ′_c` für alle `k ≤ 4`) aus OBU §3, die Budgetzeilen (`options`, `colour_cap`, `Q_c`, `t_c`) aus H6 §1 und OBU §5 sowie `UC1`/`KMC` aus ONB §5. `chatgpt-14-3-h4-sym.md` ist in `opus-gegenlesung-h4-schluss.md` gegengelesen.

## 1. Ergebnis in Kürze

| Lage / Aussage | Ergebnis | Belegart | Abhängigkeit |
|---|---|---|---|
| **Korrektur an AG1 Satz 2 (`b_in` statt `b′_in`)** | Lemma S gilt für `b_in = b′_in − ρ′_in ≤ f_j`, nicht für `b′_in`. Bei `ρ′ = 1, κ₀ = 14` bleibt `j = 13, b′_in = 25, ρ′_in = 1, b_in = 24 = f₁₃` zunächst offen, fällt aber weiterhin wegen `z = 0` (`[14,2,9]`-Code): `dim L_{c_ρ} ≤ 14 − 9 = 5 < 6 ≤ |P_{c_ρ}|` (und bei `u = 1, 2` zusätzlich über `Q_z`). `ρ′ = 2` bei `u = 1, 2` hängt ohnehin nicht an Satz 2 (fällt schon an T1). | **[H], [N]** | OBU §3, AG1 §4 |
| **`ρ′ = 1, κ₀ = 13` bei `u = 1` und `u = 2`** | **vollständig ausgeschlossen:** `j ≤ 12` scheitert an Lemma S (`b_in ≥ j + 11 > f_j`); `j = 13, b′_in = 25, ρ′_in = 1` scheitert an `Q_z` + K6 (`u = 2: 0/882`; `u = 1: max 2 < 4` Schlüssel); `j = 14, b′_in = 26` erzwingt `dim L_2 = n_2(M) = 3`, `|S_2| ≥ 2`, `e_0, e_1 ≥ 2`, also `n = (3, 3, 3)` mit `m ∈ {9, 10}`, wo **0 / 720** bzw. **0 / 2 268** Träger das rohe K4 bestehen. Damit sinkt `κ₀max` bei `ρ′ = 1` auf **`12`** (`κ₀max = (11, 12, 14, 12)`). | **[H], [N]** | OBU §3, H6 §1, AG1 §3.3 |
| **Satz P (Transversale Punktgesetze `(P-a)`–`(P-e)`)** | elementare Zwangsbedingungen aus `Q_c = ker(D → (A⊗Ŵ_c)/(A⊗W_c))` und `(A⊗W_c)/B_c = ⊕_r ((A/⟨r⟩)⊗W_{c,r})` bei `β_c = w_c` | **[H]** | H6 §1, OBU §3 |
| **u = 2, `θ = 2, δ ∈ {112, 121, 211}, n = 1` (120 Restmasken)** | **alle 120 / 120 ausgeschlossen:** `need = 9` lässt `0` Masken (also `κ₀ = 11` exakt); einzige Budgetrow `B = w = (9,9,7), t = (0,0,1), gap = (0,0,0)`; in jeder der 120 Masken gilt `max_sel = 8` und Satz P `(P-d)` verwirft mit `q = p₁ ⊕ p₂`. Damit ist ganz **`u = 2, θ = 2`** leer. | **[H], [N]** | AG1 §3, OBU §5 |
| **u = 2, `θ = 4` (`δ = 222`, alle `n = 1..5`)** | **vollständig ausgeschlossen:** bei `ρ′ = 1` maskenfrei höchstens `6 < 7` aktive `Ω` nach `(P-a/b/c)`; bei `ρ′ = 0` (`need = 8`) erreichen nur 2 Zeilentypen `≥ 8` (Typ A unmöglich wegen `min |P₀ ⊕ P₁| = 4 > 3`; Typ B mit K6: **`0 / 40 795`** Masken). | **[H], [N]** | H6 §1, OBU §5, AG1 §3 |
| **u = 2, `θ = 3` (`δ ∈ {122, 212, 221}`, alle `n = 1..4`)** | **vollständig ausgeschlossen:** nach `T1 + Satz P` überleben `2 805` Masken (`n = 1: 1 020`, `n = 2: 1 530`, `n = 3: 255`, `n = 4: 0`), und **jede einzelne** hat genau eine Nichtnull-Normale (`dim Δ = 2`). Alle `1 020` bei `n = 1` fallen an `UC1`, alle `1 530 + 255` bei `n = 2, 3` an `KMC` (`3·dv − 3n − 2 = 4 > 2`). Hängt bei `θ = 3` nicht einmal an `κ₀ = 13` (`--k13-rho1` liefert exakt dieselben Zahlen). | **[H], [N]** | ONB §5, OBU §5, AG1 §3 |
| **Gesamtes Tupel `u = 2`** | **vollständig ausgeschlossen** (über alle `θ ∈ {2,3,4}`, alle `δ`, alle `n = 1..5`, alle `ρ′ ∈ {0,1,2}`, alle `κ₀ ≤ 15`). | **[H], [N]** | wie oben |
| **u = 1, alle `ρ′ ≥ 1` und ganz `θ = 2, n ≥ 2`** | **vollständig ausgeschlossen:** in `u = 1` überleben `T1 + Satz P ∩ (UC1/KMC)` **ausschließlich** Masken mit `ρ′ = 0, κ₀ ≤ 11` (`mnew = 1` überall). Bei `u = 1, θ = 2, n = 2` fallen alle `936 → 0`. | **[H], [N]** | wie oben |
| **Restregister `u = 1` (einziger Rest bei `u ∈ {1, 2}`)** | ausschließlich **`ρ′ = 0, κ₀ ≤ 11`**: `θ = 2, n = 1` (**`828`**), `θ = 3, n = 1` (**`2 484`**), `θ = 3, n = 2` (**`10 260`**), `θ = 3, n = 3` (**`702`**). | **[N]** | wie oben |

## 2. Rahmen und Präzisierung von AG1 Satz 2

**[Ü]** (H6 §1, ONB §2, OBU §§2–3, AG1 §2.) Profil 14.3: `r = 69`, `A = F₂³`, `X = F₂¹⁴`, `E = A ⊗ X`, `β = 25`, `dim V = 27`, `D = V/B ≅ F₂²`, `π′ = 2`, `k = dim ker ℰ ≤ 2 + u`. Für `u = 1` ist `|Ω| = 18` (eine Y-, eine `Ω`-Referenz), für `u = 2` ist `|Ω| = 19` (zwei `Ω`-Referenzen). `G′ = ⊕_{c,p} W′_{c,p}` hat `dim G′ = β + ρ′ = 25 + ρ′`, `J′ = ker(s: G′ → X)` hat `dim J′ = 11 + ρ′`. Nach Lemma B gilt `β_c − w_c ≥ 2ρ′_c` für alle `k ≤ 4`. Nach Hilfssatz 1 in AG1 §4 erzwingen `(Q)`, Lemma B und `t_c ≤ 2 − j_c`:
- `ρ′_c = 1 ⇒ w_c ≥ 7, β_c ≥ 9, dim G′_c = β_c + 1 ≥ 10` (mit `j_c = 0` im Gleichheitsfall).

**[H] Präzisierung zu Lemma S (AG1 Satz 2):** Lemma S (OBU §3.2, H6 §1) schränkt die Dimension `b_in = dim B′_in` der **reinen Tensoren** in `A ⊗ X_in` ein, nicht unmittelbar `b′_in = dim G′_in`. Ist `ρ′_in ∈ {0, ρ′}` die Dimension der reinen Punktrelationen innerhalb `G′_in`, so gilt `b_in = b′_in − ρ′_in ≤ f_j`.
- Bei **`ρ′ = 1, κ₀ = 14`** liefert `dim ker T = 2`, `b′_in − j = 12` neben `(j, b′_in, ρ′_in) = (14, 26, 1)` auch `(13, 25, 1)` mit `b_in = 24 = f₁₃` (`verify_rho1_k13.py`). Da `ker T` der eindeutige `[14, 2, 9]`-Code mit `z = 0` Nullspalten ist, erhält jeder Punkt `p ∈ P_{c_ρ}` (`|P_{c_ρ}| ≥ 6`, AG1 Hilfssatz 2) mindestens eine Relation in `L_{c_ρ, p}`. Selbst bei `s′_* = 26 − b′_in = 1` gilt jedoch `dim L_{c_ρ} ≤ 14 − (10 − 1) = 5 < 6 ≤ |P_{c_ρ}|`, Widerspruch. Satz 2(1) bleibt damit gültig.
- Bei **`ρ′ = 2`** greift für `u = 1, 2` bereits T1 (auch noch bei `κ₀max = 15`, AG1 §4); eine Berufung auf Satz 2(2)–(3) wird für `u = 1, 2` nicht benötigt.

## 3. Vollständiger Ausschluss von `ρ′ = 1, κ₀ = 13` bei `u = 1` und `u = 2`

**[H] Satz 3.** Unter den Eingängen von §2 ist die Lage **`ρ′ = 1, κ₀ = 13`** für `u = 1` und `u = 2` ausgeschlossen (in jeder Maske, jedem Labeltyp, jedem `θ ≥ 2`, jedem `n` und jedem `k ≤ 4`). Damit gilt bei `ρ′ = 1` jetzt **`κ₀max = 12`**, insgesamt `κ₀max = (11, 12, 14, 12)`.

*Beweis.* O. B. d. A. (`S₃`) sei `ρ′ = (0, 0, 1)`, also `c_ρ = 2`. Es ist `dim G′ = 26`, `dim J′ = 12`, `T: F₂¹³ → J′`. Nach Satz D und Griesmer (`g(2, 9) = 14 > 13`) ist `dim ker T ≤ 1`, also `dim ker T = 1` und `T` surjektiv: `J′ ⊂ G′_in`, `ker T = ⟨M⟩` mit Gewicht `m ≥ 9`, und `b′_in − j = 12`.

**Schritt 1 (Lemma S auf `b_in = b′_in − ρ′_in`):** Aus `b_in ≤ f_j` (`f_j ≤ 2j − 1` für `j ≤ 11`, `f₁₂ ≤ 22`, `f₁₃ ≤ 24`, `f₁₄ ≤ 27`) folgen genau zwei Fälle (`verify_rho1_k13.py`):
- **Fall B:** `j = 13, b′_in = 25, ρ′_in = 1, b_in = 24 = f₁₃` (`s′_* = 1`).
- **Fall A:** `j = 14, b′_in = 26, G′_in = G′, ρ′_in = 1, b_in = 25` (`s′_* = 0`).

**Schritt 2 (Ausschluss von Fall B über `Q_z` + K6):** Wegen `dim(G′ / G′_in) = 1` gibt es eine eindeutige Gruppe `(c_*, p_*)` mit `z ∈ W′_{c_*, p_*} \ W′^{in}_{c_*, p_*}`. Wäre `z ∈ X_in = s(G′_in)`, so gäbe `z = s(g)` (`g ∈ G′_in`) ein Element `g_* − g ∈ J′ \ G′_in`, gegen `J′ ⊂ G′_in`. Also `X = X_in ⊕ ⟨z⟩`, `B_{c_*} = B′^{in}_{c_*} ⊕ ⟨p_* ⊗ z⟩`, `B_c = B′^{in}_c` (`c ≠ c_*`) und `C_in ⊂ A ⊗ X_in`. Damit zerfällt `Q = E / (B^E + C_in) = Q_in ⊕ Q_z` mit `Q_z = (A ⊗ ⟨z⟩) / ⟨p_* ⊗ z⟩`, `dim Q_z = 2` (und `dim Q_in = 39 − 24 − 13 = 2`, `dim Q = 4`). Da `τ(E) ⊂ P`, müssen die `|Ω| − 13 − u = 4` Nicht-Referenz-Aktiven `Q` und damit `Q_z` aufspannen. Die Rechnung `verify_qz_s1.py` (AG1 §3.3, unabhängig von `κ₀` und `ρ′`) ergibt:
- `u = 2`: **`0 / 882`** Konfigurationen erreichen `dim S_z(u_z) = 2`.
- `u = 1`: in allen **`48 / 441`** Konfigurationen mit `dim S_z(u_z) = 2` gibt es höchstens **`2 < 4`** in `⟨z⟩` lösbare Nicht-Referenz-Schlüssel (gegen K6).

Damit fällt Fall B vollständig (nebenbei auch `ρ′ = 1, κ₀ = 14, j = 13`, da dort `3 > 2` bei `u = 1` und `0 / 882` bei `u = 2`).

**Schritt 3 (Fall A erzwingt `dim L_2 = n_2(M) = 3` und `X ≅ F₂²⁶ / K`):** Setze `L_c = ⊕_p L_{c,p} ⊂ F₂¹³` mit `L_{c,p} = ker(F₂^{I_{c,p}} → W′_{c,p})`. Da `G′_in = G′`, gilt `Σ_c dim L_c = 39 − 26 = 13` und `L_0 ∩ L_1 ∩ L_2 = ker T = ⟨M⟩`. Für `Φ: F₂²⁶ → X`, `(a, b) ↦ Σ (a_i x_i + b_i y_i)` ist `K := (L_0, 0) + (0, L_1) + diag(L_2) ⊆ ker Φ` von Dimension `13 − 1 = 12 = 26 − 14 = dim ker Φ`, also **`ker Φ = K`**.
Die `n_c(M)` Einschränkungen `M|_{c,p}` (`p ∈ P_c(M)`) sind paarweise disjunkt und wegen K4 je vom Gewicht `≥ 2`, also linear unabhängig in `L_c`: `dim L_c ≥ n_c(M)`. Nach Satz D trifft `M` mindestens sechs Fano-Geraden; zwei Punkte treffen höchstens fünf Geraden, also `n_c(M) ≥ 3` für alle `c`. Nach Hilfssatz 1 gilt `dim G′_2 ≥ 10`, also `dim L_2 = 13 − dim G′_2 ≤ 3`. Zusammen folgt **`dim L_2 = n_2(M) = 3`**, **`L_2 = span{M|_{2,p} : p ∈ P_2(M)}`**, **`dim G′_2 = 10`**, **`β_2 = 9, w_2 = 7, t_2 = 2, j_2 = 0, K_2 = {0}`** und **`dim L_0 + dim L_1 = 10`**.

**Schritt 4 (Die Punktrelation erzwingt `n = (3, 3, 3)` und `m ∈ {9, 10}`):** Sei `Σ_{p ∈ P_2} p ⊗ w_p = 0` (`w_p ∈ W′_{2,p} \ {0}`) die reine Punktrelation in Farbe 2. Nach Hilfssatz 2 (AG1 §4) ist `|P_2| ∈ {6, 7}`, also `|P_2 \ P_2(M)| ≥ 6 − 3 = 3`. Sei `E_out = {1, …, 13} \ supp(M)` (`|E_out| = 13 − m`). Da `E_out` alle Punkte von `P_2 \ P_2(M)` abdecken muss, folgt `13 − m ≥ 3`, also `m ∈ {9, 10}`.
Sei `S_2 ⊆ E_out` die Menge der Indizes, deren Farbe-2-Punkt `r_i ∈ P_2 \ P_2(M)` die Multiplizität 1 in `{1, …, 13}` hat. Für jede Zerlegung von `13 − m ∈ {3, 4}` in `≥ 3` positive Summanden (`(1,1,1)`, `(1,1,1,1)`, `(2,1,1)`) gilt **`|S_2| ≥ 2`** (`verify_rho1_k13.py`). Da die `r_i` (`i ∈ S_2`) paarweise verschiedene Nichtnullvektoren in `F₂³` sind, folgt **`dim(span{r_i : i ∈ S_2}) ≥ 2`**.

Wähle für jedes `p ∈ P_2` ein Urbild `u^{(p)} ∈ F₂^{I_{2,p}}` mit `s_2(u^{(p)}) = w_p`; für `i ∈ S_2` ist `I_{2, r_i} = {i}` und `w_{r_i} ≠ 0`, also `u^{(r_i)} = e_i`. Für jede Linearform `α ∈ A^*` setze `r_α := Σ_{p ∈ P_2} (α·p) u^{(p)}`. Dann ist
\[
Φ(r_α, r_α) = Σ_{p ∈ P_2} (α·p) w_p = (α ⊗ \mathrm{id})(Σ_p p ⊗ w_p) = 0,
\]
also `(r_α, r_α) ∈ ker Φ = K = (L_0, 0) + (0, L_1) + diag(L_2)`. Schreibe `(r_α, r_α) = (l_0 + l_2, l_1 + l_2)` mit `l_c ∈ L_c`. Dann gilt `v_α := r_α + l_2 = l_0 = l_1 ∈ L_0 ∩ L_1`. Da `L_2` auf `supp(M)` getragen wird, gilt `(l_2)_i = 0` für alle `i ∈ S_2`, also **`(v_α)_i = α · r_i` für alle `i ∈ S_2`**. Folglich ist
\[
\dim \pi_{S_2}(L_0 \cap L_1) \ge \dim\operatorname{span}\{(\alpha \cdot r_i)_{i \in S_2} : \alpha \in A^*\} = \dim\operatorname{span}\{r_i : i \in S_2\} \ge 2.
\]
Andererseits enthält `ker(π_{S_2}|_{L_c})` (`c ∈ {0, 1}`) die `n_c(M)` unabhängigen Wörter `M|_{c,p}`, sodass `e_c := dim L_c − n_c(M) ≥ dim π_{S_2}(L_c) ≥ 2` für beide `c ∈ {0, 1}`. Mit `e_0 + e_1 = 10 − n_0(M) − n_1(M) ≤ 4` folgt **`n_0(M) = n_1(M) = n_2(M) = 3`** (`n = (3, 3, 3)`).

**Schritt 5 (Rohes K4 für `n = (3, 3, 3)`):** **[N]** (`src/verify_rho1_k13.py`, `ref/rho1_k13.txt`.) Da `GL₃(F₂)` transitiv auf kollinearen und nichtkollinearen Dreipunktmengen ist, decken `P_2 ∈ {{1,2,3}, {1,2,4}}` alle Bahnen ab. Die direkte `GF(2)`-Prüfung des rohen K4-Tests in `A ⊗ (F₂^{2m} / ⟨Gruppensummen⟩)` über **sämtliche** `n = (3, 3, 3)`-Multimengen (jede Gruppe `≥ 2`, mindestens 6 verschiedene Geraden) liefert:
- **`m = 9`:** `720` Multimengen, **`0` bestehen** (`cr = 6`: `216`, `cr = 8`: `504`, `rB = 18`, `dim V = 10`).
- **`m = 10`:** `2 268` Multimengen, **`0` bestehen** (`cr = 7`: `756`, `cr = 9`: `1 512`, `rB = 21`, `dim V = 12`).

Da `X` ein Quotient von `F₂^{2m}/⟨Gruppensummen⟩` (auf den Koordinaten von `M`) ist, bleibt jede lineare Abhängigkeit der Kreuzklassen modulo Endpunkttensoren in `A ⊗ X` modulo `B^E` erhalten, gegen K4. ∎ *(Nebenbefund: Schritt 3–5 schließt `ρ′ = 1, κ₀ = 13, j = 14` auch bei `u = 0` aus; `u = 0` wird hier nicht weiter verfolgt.)*

## 4. Satz P: Transversale Punktgesetze

**[H] Satz P.** Sei `c ∈ {0, 1, 2}` eine Farbe mit **`K_c = {0}`** (`δ_c = 2`). Bezeichne `Q_c = ker(D → (A ⊗ Ŵ_c)/(A ⊗ W_c))` und `t_c = dim(Ŵ_c / W_c)`. Für eine feste gültige Menge aktiver `Ω` (samt sichtbarer Y-Referenzen) sei `P_c(a) ⊆ A \ {0}` die Menge der in Farbe `c` besetzten Punkte aller aktiven Produkte mit Label `a ∈ {1, 2, 3}`. Dann gilt:

- **(P-a) `t_c = 1, Q_c = {0, b}`:** Sei `{b₁, b₂} = {1, 2, 3} \ {b}`. Jedes besetzte `b_i` hat `|P_c(b_i)| = 1` (etwa `{q_i}`). Sind `b₁` und `b₂` beide besetzt, so gilt **`q₁ = q₂`**.
- **(P-b) `t_c = 1, Q_c = {0}`:** Jedes besetzte `a ∈ {1, 2, 3}` hat `|P_c(a)| = 1` (`{q_a}`). Zwei verschiedene besetzte Labels haben **`q_a ≠ q_b`**; sind alle drei besetzt, so gilt **`q₁ ⊕ q₂ ⊕ q₃ = 0`** (kollinear).
- **(P-c) `t_c = 2, Q_c = {0}`:** Jedes besetzte `a` hat `|P_c(a)| = 1`, und alle besetzten Labels teilen **denselben Punkt** (`q₁ = q₂ = q₃`).
- **(P-d) `β_c = w_c` (`gap_c = 0`), `t_c = 1, Q_c = {0, b}`:** Sind `b₁` und `b₂` beide besetzt (mit gemeinsamem Punkt `q = q₁ = q₂` nach (P-a)) und hat Label `b` zwei verschiedene aktive Punkte `{p₁, p₂}`, so gilt **`q ∈ {p₁, p₂}`**. Insbesondere ist `q = p₁ ⊕ p₂` unmöglich.
- **(P-e) `β_c = w_c` (`gap_c = 0`), `t_c = 0, Q_c = D`:** Haben alle drei Labels `1, 2, 3` je genau zwei aktive Punkte `{p_a, p′_a}` mit Differenzen `r_a = p_a ⊕ p′_a`, so gilt **`r₁ = r₂ = r₃ =: r`**, und die drei Nebenklassen von `p_a` modulo `⟨r⟩` sind entweder alle gleich oder alle verschieden (nie `2 + 1`).

*Beweis.* Für `(P-a)–(P-c)` rechne in `A ⊗ (Ŵ_c / W_c)`: jedes `a ∉ Q_c` hat `u_{a,c} ≡ q_a ⊗ v̄_a (mod A ⊗ W_c)` mit `v̄_a ≠ 0` und eindeutigem `q_a ≠ 0`, und `u_{1,c} + u_{2,c} + u_{3,c} ≡ 0`.
- Bei `(P-a)` ist `dim(Ŵ_c/W_c) = 1`, also `v̄_{b₁} = v̄_{b₂} = v̄ ≠ 0`, und `u_{b,c} ∈ A ⊗ W_c` erzwingt `(q₁ + q₂) ⊗ v̄ = 0`, also `q₁ = q₂`.
- Bei `(P-b)` ist ebenso `v̄₁ = v̄₂ = v̄₃ = v̄ ≠ 0`, also `(q₁ + q₂ + q₃) ⊗ v̄ = 0`, mithin `q₁ ⊕ q₂ ⊕ q₃ = 0` (und `q_a ≠ q_b`, sonst läge `a + b ∈ Q_c = {0}`).
- Bei `(P-c)` sind `v̄₁, v̄₂` eine Basis von `Ŵ_c/W_c`; schreibe `v̄₃ = α v̄₁ + β v̄₂`. Aus `q₁ ⊗ v̄₁ + q₂ ⊗ v̄₂ = q₃ ⊗ v̄₃` folgt `q₁ = α q₃, q₂ = β q₃`, wegen `q₁, q₂ ≠ 0` also `α = β = 1` und `q₁ = q₂ = q₃`.

Für `(P-d)` und `(P-e)` gilt wegen `β_c = w_c` (`ρ′_c = 0`) die direkte Zerlegung
\[
(A \otimes W_c) / B_c = \bigoplus_{r \in A \setminus \{0\}} \bigl((A / \langle r \rangle) \otimes W_{c,r}\bigr).
\]
Hat ein Label `a ∈ Q_c \ {0}` zwei verschiedene Punkte `p₁ ≠ p₂`, so gibt `p₁ ⊗ z₁ ≡ p₂ ⊗ z₂ ≡ u_{a,c} (mod B_c)` mit `z₁, z₂ ∈ W_c` durch Projektion auf jeden Summanden `(A/⟨r⟩) ⊗ W_{c,r}`: `z₁,r = z₂,r = 0` für `r ∉ {p₁, p₂, p₁⊕p₂}`, `z₂,p₁ = z₁,p₂ = 0`, und `z₁,r = z₂,r =: w_a ∈ W_{c,r}` für `r = p₁ ⊕ p₂`. Daher **`u_{a,c} ≡ p₁ ⊗ w_a (mod B_c)`** mit `w_a ∈ W_{c, p₁⊕p₂} \ {0}` (da `a ∉ K_c = {0}`).
- `(P-d)`: Aus `u_{b₁,c} ≡ q ⊗ z₁, u_{b₂,c} ≡ q ⊗ z₂ (mod B_c)` folgt `u_{b,c} ≡ q ⊗ s (mod B_c)` mit `s = z₁ + z₂ ∈ W_c` (da `b ∈ Q_c`). Projektion von `p₁ ⊗ w_b ≡ q ⊗ s` auf `(A/⟨p₁⊕p₂⟩) ⊗ W_{c, p₁⊕p₂}` zeigt `q ≡ p₁ (mod ⟨p₁⊕p₂⟩)` (da `w_b ≠ 0`), also `q ∈ {p₁, p₂}`.
- `(P-e)`: Projektion von `p₁ ⊗ w₁ + p₂ ⊗ w₂ + p₃ ⊗ w₃ ≡ 0` auf die einzelnen `r_a`-Summanden verbietet ein isoliertes `r_a`, erzwingt also `r₁ = r₂ = r₃ =: r`. Liegen im Quotienten `A/⟨r⟩ ≅ F₂²` genau zwei Punkte in derselben Nebenklasse (etwa `p̄₁ = p̄₂ ≠ p̄₃`), so gibt `p̄₁ ⊗ (w₁ + w₂) + p̄₃ ⊗ w₃ = 0` wegen linearer Unabhängigkeit `w₃ = 0`, Widerspruch. ∎

## 5. Vollständiger Ausschluss von `u = 2`

### 5.1 Die 120 Restmasken bei `u = 2, θ = 2, δ ∈ {112, 121, 211}, n = 1`

**[N]** (`src/verify_satzp_120.py`, `ref/satzp_120.txt`.) In allen drei Labeltypen `δ ∈ {112, 121, 211}` bei `u = 2, θ = 2, n = 1`:
- Bei `need = 9` (`κ₀ ≤ 10`) überleben **`0 / 120`** Masken. Alle 120 erzwingen somit **`ρ′ = 0, κ₀ = 11` exakt**.
- Die **einzige** überlebende Budgetzeile (bis `S₃`) ist `B = w = (9, 9, 7), t = (0, 0, 1), gap = (0, 0, 0)` (in der Farbe `c` mit `δ_c = 2` ist `Q_c = {0, b}`, und die beiden anderen Labels teilen denselben Punkt `q = p₁ ⊕ p₂`).
- In **allen 120 Masken** hat die eindeutige maximale Auswahl genau `8` aktive `Ω` (`max_sel = 8`), und **alle `120 / 120`** verletzen Satz P **`(P-d)`** mit **`q = p₁ ⊕ p₂`**.
- Damit ist **`u = 2, θ = 2`** vollständig ausgeschlossen (zusammen mit AG1 §5.2 für `δ ∈ {022, 202, 220}` und `n = 2`).

*(Bemerkung: Der gemeinsame Transporterquotient mit `J`-Menge aus `chatgpt-14-3-h4-sym.md` §§2–3 wurde für diese 120 Masken nicht mehr benötigt, weil das rein kombinatorische Dreipunktgesetz Satz P `(P-d)` sie direkt ausschließt.)*

### 5.2 Vollständiger Ausschluss von `u = 2, θ = 4` (`δ = 222`, alle `n = 1..5`)

**[H] + [N]** (`src/verify_u2_th4.py`, `ref/u2_th4.txt`.)
- **`ρ′ = 2`:** fällt bereits an T1 (`AG1 §4`).
- **`ρ′ = 1` (`need = 7`, nach Satz 3):** selbst ohne jede Maske erlaubt **keine** Budgetzeile und **kein** Referenzpaar `(R₁, R₂)` nach `(P-a), (P-b), (P-c)` mehr als **`6 < 7`** aktive `Ω` (`rho1_pure_max=6`).
- **`ρ′ = 0` (`need = 8`):** nur zwei Zeilentypen (18 orientierte Zeilen) erreichen die maskenfreie Schranke `≥ 8`:
  - **Typ A:** `B = (7, 9, 9), w = (7, 8, 8), t = (1, 1, 1), Q = ({0,b}, {0,b}, {0,b}), gaps = (0, 1, 1)` (bis `S₃`). Die beiden anderen Labels teilen nach `(P-a)` denselben Punkt in allen drei Farben (höchstens `2` aktive `Ω`), also braucht Label `b` sechs aktive `Ω` in `P₀(b) × P₁(b)` mit disjunkten `|P₀(b)| = 2, |P₁(b)| = 3` und `|P₀(b) ⊕ P₁(b)| ≤ 3`. Nachgerechnet ist jedoch **`min |P₀ ⊕ P₁| = 4 > 3`** (unmöglich schon ohne Maske: eine Dreiermenge kann nicht unter Translation um `a ⊕ b ≠ 0` invariant sein).
  - **Typ B:** `B = (7, 9, 9), w = (7, 9, 9), t = (1, 0, 0), Q = ({0,b}, D, D), gaps = (0, 0, 0)` (bis `S₃`). Label `b` bildet einen `2×2`-Block (`4` `Ω`), die beiden anderen Labels liefern je `2` `Ω` mit gemeinsamem Punkt `q ∈ P_{c_t}(b)` (`(P-a), (P-d)`), gleicher Differenz `r` und `(P-e)` in den beiden `t = 0`-Farben. Direkt gegen alle **`40 795`** Masken von `u = 2, θ = 4` (mit K6) geprüft: **`0 / 40 795`** bestehen (`rowB_surviving=0`). *(Ohne K6 bestehen `64` Schein-Fälle, Gegenprobe `--false-no-k6`.)*

### 5.3 Vollständiger Ausschluss von `u = 2, θ = 3` (`δ ∈ {122, 212, 221}`, alle `n = 1..4`)

**[N]** (`src/feed_t1_p.py`, `src/t1_satzp.cpp`, `src/intersect_kmc_det.py`; `ref/t1p_u2.txt`, `ref/t1p_kmc_u2.txt`.)
- Bei `T1 + Satz P` (mit `κ₀max = (11, 12, 14, 12)`) fallen `n = 4` (`33 → 0`), und es überleben nur noch **`2 805`** Masken (`n = 1: 1 020`, `n = 2: 1 530`, `n = 3: 255`; jeweils je ein Drittel auf `δ ∈ {122, 212, 221}`).
- **Ein-Normalen-Kollaps (unabhängig nachgerechnet):** In **sämtlichen `2 805`** Überlebenden existiert neben `0` **genau eine** von Null verschiedene Normale (`|distinct nonzero Nb| = 1`, daher **`dim Δ = 2`** in allen `2 805` Masken).
  - `n = 1` (`1 020` Masken): alle scheitern an **`UC1`** (`dv = 2, dd = 2`).
  - `n = 2` (`1 530` Masken): alle scheitern an **`KMC`** (`3·4 − 3·2 − 2 = 4 > 2 = dim Δ`).
  - `n = 3` (`255` Masken): alle scheitern an **`KMC`** (`3·5 − 3·3 − 2 = 4 > 2 = dim Δ`).
- *(Bemerkung: `--k13-rho1` liefert bei `u = 2, θ = 3` exakt dieselben `2 805` `T1 + Satz P`-Masken; der Ausschluss von `u = 2, θ = 3` hängt daher nicht einmal an Satz 3.)*

**Folgerung:** Unter den Eingängen von §2 ist **`u = 2` im nichtbinären H6 bei `θ ≥ 2` vollständig ausgeschlossen.**

## 6. Neues Restregister für `u = 1`

**[N]** (`ref/t1p_u1.txt`, `ref/t1p_kmc_u1.txt`; deterministische Sortierung `sorted(subspaces(B), key=sorted)` mit exakten `(θ, n, δ)`-Assertions je Masken-ID in `intersect_kmc_det.py`.)

### 6.1 Wirkung von Satz 3 und Satz P bei T1 allein

Vergleich der überlebenden Masken bei T1: „AG1“ = `κ₀max = (11, 13, 14, 12)` ohne Satz P; „neu“ = `κ₀max = (11, 12, 14, 12)` mit Satz P:

| u | θ | n | AG1 (T1) | neu (`T1 + Satz P`) | neu gefallen |
|---|---|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 404 | **828** | 576 |
| 1 | 2 | 2 | 1 314 | **378** | 936 |
| 1 | 2 | 3 | 0 | **0** | 0 |
| 1 | 3 | 1 | 2 988 | 2 988 | 0 |
| 1 | 3 | 2 | 11 916 | **11 016** | 900 |
| 1 | 3 | 3 | 5 364 | 5 364 | 0 |
| 1 | 3 | 4 | 378 | 378 | 0 |
| 2 | 2 | 1 | 120 | **0** | 120 |
| 2 | 3 | 1 | 2 436 | **1 020** | 1 416 |
| 2 | 3 | 2 | 3 696 | **1 530** | 2 166 |
| 2 | 3 | 3 | 762 | **255** | 507 |
| 2 | 3 | 4 | 33 | **0** | 33 |
| 2 | 4 | 1 | 2 232 | **0** | 2 232 |
| 2 | 4 | 2 | 4 126 | **0** | 4 126 |
| 2 | 4 | 3 | 441 | **0** | 441 |

*(Isolation bei `u = 1, θ = 2`: `n = 1` fällt von `1 404` mit nur Satz P auf `900`, mit nur `κ₀max(ρ′=1)=12` gar nicht, gemeinsam auf **`828`**; `n = 2` fällt mit nur Satz P auf `702`, mit nur `κ₀max(ρ′=1)=12` auf **`378`**, gemeinsam auf **`378`**.)*

### 6.2 Neues Restregister nach Schnitt mit `UC1 / KMC` („AG1 → neu“)

| u | θ | n = 1 | n = 2 | n = 3 | n = 4 | n = 5 |
|---|---|---|---|---|---|---|
| **1** | **2** | 1 404 → **828** | 936 → **0** | – | – | – |
| **1** | **3** | 2 484 → **2 484** | 11 160 → **10 260** | 702 → **702** | **0** | – |
| **2** | **2** | 120 → **0** | **0** | – | – | – |
| **2** | **3** | 1 380 → **0** | 2 166 → **0** | 111 → **0** | **0** | – |
| **2** | **4** | 1 880 → **0** | 3 628 → **0** | 358 → **0** | **0** | **0** |

Aufschlüsselung des gesamten verbleibenden Restregisters bei **`u = 1`** (`ref/t1p_kmc_u1.txt`):
- **`ρ′ ≥ 1` (also `mnew ∈ {2, 3}`):** **vollständig ausgeschlossen (`0` Masken).** Sämtliche verbleibenden Masken tragen **`mnew = 1` (`ρ′ = 0, κ₀ ≤ 11`)**!
- `θ = 2, n = 1` (`828`): `δ ∈ {022, 202, 220}` je **`84`**, `δ ∈ {112, 121, 211}` je **`192`**.
- `θ = 3, n = 1` (`2 484`): `δ ∈ {122, 212, 221}` je **`828`**.
- `θ = 3, n = 2` (`10 260`): `δ ∈ {122, 212, 221}` je **`3 420`**.
- `θ = 3, n = 3` (`702`): `δ ∈ {122, 212, 221}` je **`234`**.

*(Zusatzbeobachtung: `u = 1, θ = 2, n = 2` hatte vor `KMC` noch `378` Masken mit `mnew = 2`; nach Schnitt mit `KMC` fällt sie vollständig auf **`0`**.)*

## 7. Hängestelle und Wiedereinstieg

**Gezielte Reststelle [H]:** Von den höheren Tupeln `u ∈ {1, 2}` bleibt **ausschließlich `u = 1` mit `ρ′ = 0, κ₀ ≤ 11`** (also **`P1` und `P2` in allen drei Farben**, `s_* = 0, j = 14` oder `s_* = 1, j = 14` oder `s_* ≥ 2, j ≤ 13`; `s_* = 1, j = 13` ist bereits nach AG1 §3.3 ausgeschlossen).

**Hängestelle [H]:**
1. Die Budgetkapazität + Satz P + `UC1`/`KMC` schöpft die transversalen Punktzwänge bei `u = 2` vollständig aus, lässt aber bei `u = 1, ρ′ = 0, κ₀ ≤ 11` noch die `828` (`θ = 2, n = 1`) und `13 446` (`θ = 3, n = 1..3`) Masken übrig, weil `u = 1` nur **eine** `Ω`-Referenz (und eine Y-Referenz mit einer Nullfarbe) hat und damit eine Freiheitsstufe mehr beim Platzieren der Punkte besitzt.
2. Bei `ρ′ = 0, κ₀ ≤ 11` fehlt weiterhin eine starre `M`-Modellaufzählung (`dim ker T = 0` bei `s_* = 0, j = 14` bzw. ein fehlender Pfad bei `s_* = 1, j = 14`).

**Wiedereinstiege [V]:**
- **T3 (`UC2/UC3` + `C ⊂ N`) mit Satz P auf `u = 1, θ = 2, n = 1` (`828` Masken) und `u = 1, θ = 3, n = 1` (`2 484` Masken):** Die `n = 1`-Masken sind jetzt deutlich weniger und nur noch `ρ′ = 0, κ₀ ≤ 11` (`need = 7`); `UC3` zusammen mit den durch Satz P erzwungenen Punktbindungen (`(P-a/b/c/d/e)`) sollte insbesondere `θ = 2, n = 1` (`828` Masken) weiter stark schrumpfen.
- **KMC mit gemischten Termen der nach Satz P zulässigen Auswahlen** auf `u = 1, θ = 3, n = 2, 3` (`10 260 + 702` Masken): Analog zu `T4` in OBU §5.2, aber jetzt mit der drastisch kleineren `Satz P`-Auswahlmenge (nur noch `ρ′ = 0, κ₀ ≤ 11`!).
- **Erweiterung von Satz P auf `gap_c = 1`:** Bei `ρ′ = 0, κ₀ ≤ 11` treten Zeilen mit `gap_c = 1` (`cap = 3`) auf; auch dort ist `ρ′_c = 0`, sodass `(A ⊗ W_c) / B_c` noch fast direkt ist (nur eine eindimensionale Relation `Σ p ⊗ w_p` pro Farbe mit `gap_c = 1`).

## 8. Reproduktion und Gegenproben

**[N]** `taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-u-eins-zwei-rest/run.sh` (POSIX `sh`, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, kein `pip`, schreibt **ausschließlich** in ein temporäres `mktemp -d`-Verzeichnis, höchstens zwei parallele Jobs, Rückgabecode `0`, Wandzeit: `7 min 55 s` (`7m55.295s` real, `13m30.162s` user, `0m2.185s` sys)).

Geprüft werden:
1. Bau von `t1_satzp` aus `src/t1_satzp.cpp`.
2. `verify_rho1_k13.py` gegen `ref/rho1_k13.txt` und `../antigravity-14-3-h6-u-eins-zwei/src/verify_qz_s1.py` gegen `../antigravity-14-3-h6-u-eins-zwei/ref/qz_s1.txt`.
3. `verify_satzp_120.py` und `verify_u2_th4.py` byteweise gegen `ref/satzp_120.txt` und `ref/u2_th4.txt`.
4. `feed_t1_p.py | t1_satzp` (`u = 1, 2`) byteweise gegen `ref/t1p_u1.txt` und `ref/t1p_u2.txt`.
5. `feed_t1_p.py | t1_satzp --dump` + `intersect_kmc_det.py` (mit `sorted(subspaces(B), key=sorted)` und strikten `(θ, n, δ)`-Assertions) byteweise gegen `ref/t1p_kmc_u1.txt` und `ref/t1p_kmc_u2.txt`.
6. **Sieben absichtlich verfälschte Gegenproben:**
   - (a) `verify_rho1_k13.py --false-n343`: Lockern auf `n = (3, 4, 3), m = 9` liefert `ok=True`.
   - (b) `verify_rho1_k13.py --false-badred`: Weglassen der unteren Bit-Reduktion verfälscht `rB` von `18` auf `18..22` (enthält `(False, 19,`).
   - (c) `verify_satzp_120.py --false-allow-third`: Erlauben von `q = p₁ ⊕ p₂` lässt alle `120` Masken bei `u = 2, θ = 2` überleben.
   - (d) `verify_u2_th4.py --false-no-k6`: Weglassen von K6 in Typ B (`u = 2, θ = 4`) erzeugt `64` Schein-Treffer.
   - (e) `t1_satzp --false-pa` auf `u = 1, θ = 2`: Umdrehen von `(P-a)` lässt alle `1 404` Masken bei `n = 1` statt `828` überleben.
   - (f) `t1_satzp --no-satzp` auf `u = 2, θ = 2`: Abschalten von Satz P lässt alle `120` Masken bei `n = 1` statt `0` überleben.
   - (g) Eine verfälschte Referenz (`rowB_surviving=0` → `rowB_surviving=1`) wird von `cmp` abgelehnt.

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `antigravity-14-3-h6-u-eins-zwei.md`, `auftrag-opus-14-3-h6-u-null-rest.md`, `opus-14-3-h6-saettigt.md`, `opus-14-3-h6-budget.md`, `opus-14-3-h6-nichtbinaer.md` (§§1–6), `chatgpt-14-3-h4-sym.md`, `opus-gegenlesung-h4-schluss.md`, `chatgpt-14-3-h5-nichtbinaer.md` (Auszüge zu `KV`/`N_b`/`ε₀`), `chatgpt-14-3-h6.md` (Auszüge zu `Q_c`/Transversalität), `versuche/V-OH6ST-h6-saettigt.md`, `versuche/V-OH6BU-h6-budget.md`, sowie die Hilfsprogramme in `opus-14-3-h6-budget/src/`, `opus-14-3-h6-saettigt/src/` und `antigravity-14-3-h6-u-eins-zwei/src/`.
- Keine Subagenten, keine Fremdmodell-Anfragen, nichts ins Projektgedächtnis geschrieben.
- Rechenzeit auf dieser Maschine (4 Kerne, `run.sh` auf 2 Kernen): alle Einzelläufe deutlich unter 30 Minuten; `task-79` (ungedämpftes `t1_filter` ohne Satz P) lief in einen 600-s-Timeout und wurde durch das beschleunigte `t1_satzp` ersetzt.
