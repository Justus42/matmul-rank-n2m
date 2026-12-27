Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, nichtbinärer Teil, u = 1, ρ′ = 0, κ₀ ≤ 11: Leerung von n = 2 und n = 3 über KMC-f und UC3

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-14-3-h6-rho-null.md` (Auftragsnummer `antigravity-14-3-h6-rho-null`). Programme und Referenzen: `erkundung/char2-allgemein/antigravity-14-3-h6-rho-null/`. Zweig: `antigravity-14-3-h6-rho-null` (Pull Request an `main`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind `(IH₁₄)` und die Berichte zu 14.3. `R₂(14)` ist kein Eingang. Aus einer Suchgrenze folgt kein Ausschluss (hier wurden keine Suchgrenzen gesetzt; in `uc123_n2` ist `skipped=0`).

**Abhängigkeit von nicht gegengelesenen Berichten:** Die folgenden Schlüsse bauen auf den nicht gegengelesenen Berichten `antigravity-14-3-h6-u-eins-zwei-rest.md` (AG2), `antigravity-14-3-h6-u-eins-zwei.md` (AG1), `opus-14-3-h6-punktrelation.md` (OPR), `opus-14-3-h6-budget.md` (OBU), `opus-14-3-h6-nichtbinaer.md` (ONB), `chatgpt-14-3-h5-nichtbinaer.md` (H5NB) und `chatgpt-14-3-h6.md` (H6) auf. Insbesondere stammen das Ausgangsregister (`828 + 2 484 + 10 260 + 702 = 14 274` Masken, ausschließlich `ρ′ = 0, κ₀ ≤ 11`) und Satz P aus AG2 §§4, 6, die Budgetzeilen (`options`, `colour_cap`) aus H6 §1 und OBU §5, die `KMC`- und `UC1–UC3`/`C ⊂ N`-Bedingungen aus H5NB §4 und OBU §5.2 sowie Lemma L und Lemma W aus OPR §3.

## 1. Ergebnis in Kürze

Die vier offenen `u = 1`-Register bei `ρ′ = 0, κ₀ ≤ 11` (`need = 7` aktive `Ω`) schrumpfen von **`14 274`** auf **`3 096`** Masken (**78,3 %** ausgeschlossen). Insbesondere sind **beide `n ≥ 2`-Register (`10 962` Masken) vollständig leer**:

| Register (`u = 1, ρ′ = 0, κ₀ ≤ 11`) | AG2 (Ausgang) | neu (dieser Bericht) | Werkzeug | Belegart |
|---|---:|---:|---|---|
| **`θ = 3, n = 3`** (`δ ∈ {122, 212, 221}`) | 702 | **0** (`0 / 234` je `δ`) | `Satz P` + **`KMC-f`** | **[H], [N]** |
| **`θ = 3, n = 2`** (`δ ∈ {122, 212, 221}`) | 10 260 | **0** (`0 / 3 420` je `δ`) | `Satz P` + **`KMC-f`** + **`UC1–UC3`** | **[H], [N]** |
| **`θ = 3, n = 1`** (`δ ∈ {122, 212, 221}`) | 2 484 | **2 268** (`756` je `δ`, **nur `(0, 3, 5)`**) | `T3` mit `Satz P`, `need = 7` | **[H], [N]** |
| **`θ = 2, n = 1`** (`δ ∈ {022, 202, 220}`) | 252 | **252** (`84` je `δ`, alle 6 Muster) | `T3` mit `Satz P`, `need = 7` | **[N]** |
| **`θ = 2, n = 1`** (`δ ∈ {112, 121, 211}`) | 576 | **576** (`192` je `δ`, ohne `(1, 4, 1)`) | `T3` mit `Satz P`, `need = 7` | **[N]** |
| **Summe** | **14 274** | **3 096** (nur noch `n = 1`) | | **[H], [N]** |

Alle Rechnungen laufen direkt über **sämtliche** `δ`-Typen (`δ ∈ {122, 212, 221}` bei `θ = 3`, alle sechs `δ` bei `θ = 2`), ohne `S₃`-Abkürzung und ohne vorberechnete Profiltabelle.

**Antwort auf die Werkzeugfrage (§3):**
- **Lemma L** und **Lemma W** (OPR §3) wirken auf den **Inaktivmodellen** (Geraden `ℓ_i` und lokale Codes `L_{c,P}`), nicht auf den aktiven Schlüsselmasken; sie erfassen die vier Maskenregister daher nicht unmittelbar.
- **Satz P** (AG2 §4) gilt auch bei `ρ′ = 0` (insbesondere nutzen `(P-d)` und `(P-e)` gerade `β_c = w_c`, also `ρ′_c = 0`) und greift auf den aktiven Masken; er allein leert die vier Register aber nicht, sondern liefert erst im Zusammenspiel mit **`KMC-f`** und **`UC1–UC3`** den Ausschluss von `n = 3` und `n = 2` sowie die Schrumpfung von `θ = 3, n = 1` auf das einzige Muster `(0, 3, 5)`.
- **Erweiterung von Satz P auf `gap_c = 1` (§5):** Hergeleitet über die eindeutige Relation `Σ_{r ∈ S} z_r = 0` (`|S| ≥ 3`); sie schränkt die überlebenden `n = 1`-Dreierkonfigurationen (`R = {1, 4, 5}` kollinear) jedoch nicht genug ein, weil dort Lösungen für alle `|S| ∈ {3, …, 7}` existieren.

## 2. Rahmen und die verschärfte Ungleichung `KMC-f`

### 2.1 Rahmen

**[Ü]** (AG2 §§2, 6; OBU §§2–5; H5NB §4.) Bei `u = 1, ρ′ = 0, κ₀ ≤ 11` ist `|Ω| = 18`, `need = 18 − 11 = 7` aktive `Ω` (eine `Y`-Referenz, eine `Ω`-Referenz), und in jeder Farbe gilt `gap_c = β_c − w_c ∈ {0, 1}` (mit `ρ′_c = 0`, also `P1` und `P2` in jeder Farbe). Die vier nach AG2 verbleibenden Register sind `θ = 2, n = 1` (`828` Masken) und `θ = 3, n ∈ {1, 2, 3}` (`2 484`, `10 260`, `702` Masken).

Für eine Maske der Dimension `n ≥ 2` und einen zulässigen Beziehungstyp `J ≤ F₂^{2n}` (`dim J ≤ n − 1`, Projektionen auf `a`, `b`, `a + b` injektiv; `r_max = n − dim J`) sei `C = F₂^{2n} / J`, `C₀ = C ∩ N` (`V_vis mod J ⊆ C₀ ⊆ C`) und `U_C = U ∩ (A ⊗ C) ⊆ A ⊗ C₀`. Es gilt `v = dim(N / C₀) ≥ 4 − r_max` und `dim U_C = 14 − k − 3v ≤ 3 r_max + 2` (wegen `k ≥ 0`).

### 2.2 Satz `KMC-f` (Kontraktion von `KMC` mit `KM`)

**[H] Satz (`KMC-f`).** Unter den Eingängen von `KMC` und `KM` (H5NB §4) gilt für **jede** Linearform `f ∈ A^* \ {0}`, **jeden** zulässigen Beziehungstyp `J ≤ F₂^{2n}` und **jeden** Zwischenraum `C₀` mit `V_vis mod J ⊆ C₀ ⊆ C`:
\[
A \otimes C₀ \subseteq U_C + (\Delta_f \cap A \otimes C₀) + A \otimes f(\Delta \cap A \otimes C₀),
\]
und folglich die Dimensionsschranke
\[
3 \dim C₀ - \dim\bigl((\Delta_f \cap A \otimes C₀) + A \otimes f(\Delta \cap A \otimes C₀)\bigr) \le \dim U_C \le 3 r_{\max} + 2.
\]
*(Hier bezeichnen `Δ` und `Δ_f` die Bilder in `A ⊗ C = A ⊗ (F₂^{2n}/J)`.)*

*Herleitung.*
1. Aus `(KMC)` (H5NB §4) folgt `A ⊗ C₀ ⊆ U_C + (Δ ∩ A ⊗ C₀)`.
2. Anwenden von `f ⊗ id : A ⊗ C₀ → C₀` liefert `C₀ = f(A ⊗ C₀) ⊆ f(U_C) + S_f` mit `S_f := f(Δ ∩ A ⊗ C₀) ⊆ C₀`.
3. Aus `(KM)` (`A ⊗ f(U) ⊆ U + Δ_f`) und `U_C ⊆ U` folgt `A ⊗ f(U_C) ⊆ U + Δ_f`. Da `f(U_C) ⊆ C₀` und `Δ_f ⊆ A ⊗ C` gilt, erzwingt `u + d ∈ A ⊗ C₀` (`u ∈ U, d ∈ Δ_f`) sofort `u ∈ U ∩ (A ⊗ C) = U_C` und `d ∈ Δ_f ∩ (A ⊗ C₀)`. Also ist
   \[
   A \otimes f(U_C) \subseteq U_C + (\Delta_f \cap A \otimes C₀).
   \]
4. Addieren von `A ⊗ S_f` auf beiden Seiten und Einsetzen von `C₀ = f(U_C) + S_f` liefert die behauptete Inklusion.
5. Dimensionsvergleich ergibt `3 dim C₀ ≤ dim U_C + dim((Δ_f ∩ A ⊗ C₀) + A ⊗ S_f)`. (Gleichwertig modulo `A ⊗ S_f`: `3(dim C₀ − dim S_f) − dim((Δ_f ∩ A ⊗ C₀) mod A ⊗ S_f) ≤ dim U_C`, wobei sich `3 dim S_f` heraushebt.)

**Monotonie:** Vergrößert man die Schlüsselmenge, wachsen `Δ`, `Δ_f`, `Δ ∩ A ⊗ C₀`, `Δ_f ∩ A ⊗ C₀` und `S_f`. Die linke Seite der Ungleichung kann dadurch nur fallen. Deshalb genügt es exakt, für jede Maske ausschließlich die **inklusionsmaximalen** nach `Satz P` zulässigen Schlüsselauswahlen (`need = 7`) zu prüfen.

*(Hinweis zur Umsetzung: Alle Unterraum-Schnitte werden über den Zassenhaus-Algorithmus mit strikter, rückwärtssubstituierter RREF gerechnet.)*

### 2.3 `UC1`, `UC2`, `C ⊆ N` und `UC3` bei `n = 2, dim J = 1, C₀ = C`

**[H]** Im Sonderfall `n = 2, dim J = 1, dim(V_vis mod J) = 3` gilt `dim C = 3`, `r_max = 1`, `C₀ = C` (also **`C ⊆ N`**) und `v ≥ 3`, mithin `dim U_C ≤ 5` in `A ⊗ C ≅ F₂⁹`. Alle vier Bausteine aus H5NB §4.1 gelten wörtlich auch für `dim C = 3` statt `dim C = 2`:
- **`UC1`:** `U_C + Δ = A ⊗ C` und `A ⊗ f(U_C) ⊆ U_C + Δ_f` für alle `f ∈ A^* \ {0}`.
- **`UC2`:** Jede äußere Richtung `ν̄ ∈ N / C` bestimmt ein lineares Tripel `L ∈ Hom(A, A ⊗ C)` im Lösungsraum `S_L` von `a ⊗ f(L p) + f(p) L(a) ∈ U_C + Δ_f` (für alle `f, a, p`).
- **`C ⊆ N`:** Wegen `N = Σ_f f(U)` und linearer Unabhängigkeit einer Basis von `N / C` modulo `C` gilt `C = N ∩ C ⊆ Σ_f f(U_C) + Γ(S_L)`, wobei `Γ(L)` von `{f(L p) : f(p) = 0}` und `{f(L p) + f′(L p′) : f(p) = f′(p′) = 1}` erzeugt wird.
- **`UC3` (Fixpunkt):** Für jeden aktiven Schlüssel `(p, q; b)` muss `(ε₀ N_b, ε₁ N_b) = (L(p) + p ⊗ ν_C, L(q) + q ⊗ ν_C)` modulo `U_C` für ein `L ∈ S_L` und ein `ν_C ∈ C` lösbar sein. Nicht lösbare Schlüssel werden gestrichen, `Δ`, `Δ_f`, `UC1` und `S_L` neu berechnet, bis ein Fixpunkt erreicht ist; am Fixpunkt müssen `≥ 7` Aktive und die `Ω`-Referenz überleben.

## 3. Bewertung von Lemma L, Lemma W und Satz P bei ρ′ = 0

**[H]** Die drei im Auftrag genannten Werkzeuge verhalten sich bei `ρ′ = 0, κ₀ ≤ 11` grundsätzlich verschieden:

1. **Lemma L** (OPR §3.2: jedes `D_{c,P}` injektiv): Gilt ohne `ρ′ > 0` und ohne `u = 0` als notwendige Bedingung für K4. Sein Gegenstand sind aber die **Inaktivgeraden `ℓ_i` und lokalen Codes `L_{c,P}`** eines konkreten Inaktivmodells (`κ₀` Inaktive), nicht die aktiven Schlüsselmasken `S`. Ohne Modellliste schließt Lemma L keine der vier `u = 1`-Maskenregister aus.
2. **Lemma W** (OPR §3.3: `ρ_in + δ = dim(Im D₀ ∩ Im D₁ ∩ Im D₂)`): Setzt zudem Sättigung und `ker T = 0` voraus (letzteres gilt bei `ρ′ = 0, κ₀ = 11` gerade im offenen Hauptfall, ersteres bei `κ₀ = 11` ohne Gruppenrelation). Auch Lemma W ist eine reine Aussage über das Inaktivmodell (und bei `ρ′ = 0` gibt es keine Punktrelation, die über Lemma Ü Spalten `c_i` und Defektträger erzwingen würde). Auf den vier Maskenregistern greift es nicht.
3. **Satz P** (AG2 §4): Gilt unabhängig von `ρ′ > 0` für jede Farbe mit `K_c = {0}`; die Regeln `(P-d)` und `(P-e)` setzen sogar ausdrücklich `β_c = w_c` (`gap_c = 0`, also `ρ′_c = 0`) voraus. Satz P reduziert die zulässigen Schlüsselauswahlen direkt auf den aktiven Masken. Allein am Budget (`T1`) lässt er die vier `u = 1`-Register stehen; erst im Schnitt mit **`KMC-f`** und **`UC1–UC3`** leert er `n = 3` und `n = 2` vollständig und erzwingt in `θ = 3, n = 1` das einzige Muster `(0, 3, 5)`.

## 4. Ergebnisse auf den vier `u = 1`-Registern

### 4.1 Ansatz 1: Vollständige Leerung von `u = 1, θ = 3, n = 3` (`702 → 0`)

**[N]** (`src/kmcf_n23.cpp`, `ref/kmcf_n3.txt`.)

| `δ` | `kmc_in` | nach `Satz P` | nach **`KMC-f`** | `by_dJ` |
|---|---:|---:|---:|---|
| `122` | 612 | 234 | **0** | `(0, 0, 0)` |
| `212` | 612 | 234 | **0** | `(0, 0, 0)` |
| `221` | 612 | 234 | **0** | `(0, 0, 0)` |
| **Summe** | **1 836** | **702** | **0** | `(0, 0, 0)` |

**Konkretes Zertifikat** (`src/verify_indep_py.py`, `ref/indep_py.txt`, unabhängig in reinem Python mit strikter RREF): Für die erste überlebende Maske (`δ = 122`, `pl = (1, 1, 2)`, `refs = [(1,(0,1,1)), (2,(1,2,3))]`, `S = ⟨2080, 8320, 131104⟩`) enthält die einzige `Satz P`-Auswahl genau `7` Schlüssel: sechs mit Label `1` auf `{(p, q) ∈ {1, 4, 5}², p ≠ q}` (alle mit `N_b = (0, p, 0)`) und die `Ω`-Referenz `(1, 2, 2)` (`N_b = (3, 0, 2)`). Bei `J = 0` (`dU_max = 11`) und `C₀ = V_vis` (`dim = 5`) gilt `dim Δ = 6`, aber `dim(Δ ∩ A ⊗ V_vis) = 4`. Für die Form `f = 2` (mit `ker f = {1, 4, 5}`) annulliert `f` sämtliche sechs Label-1-Beiträge, sodass `S_2 = 0` und `Δ_2 ∩ A ⊗ V_vis = 0` gilt. `KMC-f` erzwingt somit `dim U_C ≥ 3 · 5 − 0 = 15 > 11`. *(Ohne `f`-Kontraktion bzw. ohne `C₀`-Schnitt überleben alle `234` Masken je `δ`, siehe §7.)*

### 4.2 Ansatz 2: Vollständige Leerung von `u = 1, θ = 3, n = 2` (`10 260 → 0`)

**[N]** (`src/kmcf_n23.cpp`, `src/uc123_n2.cpp`; `ref/kmcf_n2.txt`, `ref/uc123_n2.txt`.)

| `δ` | `kmc_in` | nach `Satz P` | nach `KMC-f` | `by_dJ` | nach **`UC1–UC3`** | `skipped` |
|---|---:|---:|---:|---|---:|---:|
| `122` | 4 362 | 3 420 | 2 772 | **`(0, 2 772, 0)`** | **0** | 0 |
| `212` | 4 362 | 3 420 | 2 772 | **`(0, 2 772, 0)`** | **0** | 0 |
| `221` | 4 362 | 3 420 | 2 772 | **`(0, 2 772, 0)`** | **0** | 0 |
| **Summe** | **13 086** | **10 260** | **8 316** | `(0, 8 316, 0)` | **0** | 0 |

Zwei Schritte:
1. **`KMC-f`** schließt **`dim J = 0` vollständig aus** (`0 / 10 260`) und senkt die Registergröße auf `2 772` je `δ`. In **sämtlichen** Überlebenden gilt `dim J = 1`, `C₀ = C` (`dim C = 3`, `dim(A ⊗ C) = 9`, `dim U_C ≤ 5`).
2. **`UC1 + UC2 + (C ⊆ N) + UC3`** (Fixpunkt, `need = 7`) über `A ⊗ C ≅ F₂⁹` leert alle `2 772` Masken je `δ` exakt (`skipped = 0`, in keinem Fall war `min_f dim Δ_f > 2`). *(Isolationsbefund in einem gesonderten Vorlauf für `δ = 122`: ohne `UC3` überleben `396` Masken; auch ohne `C ⊆ N` leert `UC3` allein alle `2 772 → 0`.)*

**Unabhängiges Zertifikat** (`src/verify_indep_py.py`, `ref/indep_py.txt`): Bei `δ = 122`, Maske `id = 4` (`S = ⟨2080, 115472⟩`, `J = ⟨13⟩`, `U_C = ⟨256, 16, 1, 36⟩`) bestehen `UC1`, `UC2` (`dim S_L = 14`) und `C ⊆ N` (`dim Σ f(U_C) = 3`), aber `UC3` streicht im ersten Schritt **7 von 8** Schlüsseln einschließlich der `Ω`-Referenz `(1, 2, 2)`.

### 4.3 Ansatz 3: `T3 + Satz P` (`need = 7`) auf `u = 1, n = 1`

**[N]** (`src/t3_satzp_n1.cpp`, `ref/t3_satzp_n1.txt`.)

| `θ` | `δ` | `uc1_in` | `Satz P` | `T3 + Satz P` | überlebende Muster `(k, v, dim U_C)` |
|---|---|---:|---:|---:|---|
| 2 | `022, 202, 220` | je 108 | je 84 | je **84** (zus. 252) | alle 6 Muster je 84 |
| 2 | `112, 121, 211` | je 360 | je 192 | je **192** (zus. 576) | `(0,3,5),(1,3,4)`: 192; `(0,4,2),(2,3,3),(3,3,2)`: 144; **`(1,4,1)`: 0** |
| 3 | `122, 212, 221` | je 828 | je 828 | je **756** (zus. **2 268**) | **ausschließlich `(0, 3, 5)`: 756** (alle 5 übrigen: **0**) |

Bei `θ = 3, n = 1` fallen **`216`** Masken ganz (`2 484 → 2 268`), und in **allen** `2 268` Überlebenden bleibt nur noch **`(k, v, dim U_C) = (0, 3, 5)`** — also `k = 0` (`ℰ` injektiv!), `dim N = 5` und `U` als Hyperebene (`dim = 14`) in `A ⊗ N ≅ F₂¹⁵` (`U_C` als Hyperebene in `A ⊗ C ≅ F₂⁶`). In allen `828` `UC1`-Kandidaten je `δ` trägt Label `1` genau sechs Schlüssel (auf einem `3 × 3`-Gitter ohne Diagonale).

*(Nebenbefund aus einer Hilfsdiagnose: Von den Hunderten `ρ′ = 0`-Budgetprofilen greifen bei `u = 1` nur `23` Tripel `(g0, t, Q)`; bei `θ = 3, n = 3` ist sogar nur das eine Profil `gap = (0, 1, 1), t = (1, 1, 1), Q = ({0,1},{0,1},{0,1})` aktiv. Die Referenzen in `ref/` rechnen dennoch ohne jede Vorfilterung über alle `ρ′ = 0`-Profile.)*

## 5. Hinweis zu Satz P bei `gap_c = 1`

**[H]** Bei `ρ′_c = 0, gap_c = β_c − w_c = 1` gilt `Σ_r dim W_{c,r} = w_c + 1`; es gibt also eine eindeutige Relation `Σ_{r ∈ S} z_r = 0` (`z_r ∈ W_{c,r} \ {0}`) mit `|S| ≥ 3` (wegen `f₁ ≤ 1` und Ausrichtung), und die exakte Sequenz
\[
0 \to A \otimes \langle z \rangle \to \bigoplus_{r \in A \setminus \{0\}} \bigl((A/\langle r \rangle) \otimes W_{c,r}\bigr) \to (A \otimes W_c)/B_c \to 0.
\]
Teilt ein Element `u ≢ 0 (mod B_c)` eine Menge `R ⊆ A \ {0}` von Punktvertretern (`u ≡ p ⊗ w_p`), so muss es für `|R| ≥ 4` in `⊕_{r ∈ S} (A/⟨r⟩) ⊗ ⟨z_r⟩` liegen (`x_r = y_r ⊗ z_r`), mit der Bedingung `det(p, r, y_r) = det(p, r, v_p)` für alle `p ∈ R, r ∈ S` (für geeignete `v_p ∈ A`), modulo den trivialen Lösungen `y_r = v mod r`.

**[N]** *(Vorlauf außerhalb von `run.sh`, daher nur diagnostisch.)* Selbst für `|R| = 4` bleiben `18` Träger `S` der Größe `3`, `13` der Größe `4` und `3` der Größe `5` lösbar; für eine kollineare Dreiermenge `R = {1, 2, 3}` (wie Label `1` auf `{1, 4, 5}` in `θ = 3, n = 1`) sind sogar **alle** Größen `|S| ∈ {3, …, 7}` lösbar (`94` Träger insgesamt). Da in den überlebenden `θ = 3, n = 1`-Auswahlen Label `3` unbesetzt ist und `(P-a)` damit keinen vierten Punkt erzwingt, schließt die `gap_c = 1`-Fassung von Satz P diese `756` Masken je `δ` nicht aus.

## 6. Einschätzung zu `ρ′ = 0, κ₀ = 11` bei `u = 0`

*(Auftragsgemäß nur eine begründete Einschätzung, keine Aufzählung.)*

1. **Lemma L und Lemma W** (OPR §§3.2–3.3) bleiben bei `u = 0, ρ′ = 0, κ₀ = 11` gültig, greifen aber wie oben erläutert nur am Inaktivmodell (`~10¹¹–10¹²` Bahnen nach `opus-14-3-h6-u-null-gesaettigt-b.md` §3.3), nicht am Maskenregister.
2. **Satz P** (AG2 §4) gilt bei `u = 0` **wortwörtlich** (er benutzt `u` nirgends; `(P-d)/(P-e)` greifen gezielt bei `gap_c = 0`). Er kann sofort als Vorfilter in `T3` auf die `126` `n = 1`-Masken und auf die `465` `n = 2`-Masken aus OBU §6.1 gelegt werden.
3. **`KMC-f` und `UC1–UC3` bei `n = 2`:** Bei `u = 0` gilt laut H5NB §3 sogar **automatisch `C ⊆ N`** für alle `n = 2`-Masken (auch ohne `V_vis = C`), mit `h = dim N ∈ {5, 6}`:
   - Für `dim J = 1` (`d = 3, r = 1`, `dim(A ⊗ C) = 9`): `v = dim(N / C) ∈ {2, 3}`, also `dim U_C = 14 − k − 3v ≤ 8`. `KMC-f` ist unmittelbar anwendbar; bei `v = 3` (`dim U_C ≤ 5`) greift auch das exakte `UC1–UC3`-Programm aus `uc123_n2.cpp` unverändert. Bei `v = 2` (`dim U_C ≤ 8`) ist der Raum `U_C` fast voll (Kodimension `≥ 1`), sodass `KMC-f` schwächer wird.
   - Für `dim J = 0` (`d = 4, r = 2`, `dim(A ⊗ C) = 12`): `h ≥ 4 + d − r = 6` erzwingt `h = 6, v = 2`, also `dim U_C = 8 − k ≤ 8` in `A ⊗ C ≅ F₂¹²`. `KMC-f` ist auch hier wörtlich anwendbar (`dim Δ ≥ 4` schon im `KMC`-Grundtest).
4. **Erwartung [V]:** Bei `u = 0, θ = 2, n = 1` (überwiegend `(0, 3, 5)` und `(0, 4, 2)`) sowie bei `u = 0, n = 2, v = 2` dürfte `KMC-f` allein nicht alles leeren, weil die größere Freiheit bei `u = 0, θ = 2` (`126` Masken mit `dim U_C = 5` bzw. `2`) der hiesigen `u = 1, θ = 2, n = 1`-Restlage entspricht; ein vollständiger Lauf auf den `465` `n = 2`-Masken ist aber rechnerisch sehr günstig (Sekunden in C++).

## 7. Hängestelle und Wiedereinstieg

**Genaue Reststelle [H]:** Im gesamten höheren nichtbinären Teil (`u ∈ {1, 2}`) verbleibt **ausschließlich `u = 1, ρ′ = 0, κ₀ ≤ 11, n = 1`**:
- `θ = 2, n = 1`: **`828`** Masken (`δ ∈ {022, 202, 220}`: je `84`, alle 6 Muster; `δ ∈ {112, 121, 211}`: je `192`, ohne `(1, 4, 1)`).
- `θ = 3, n = 1`: **`2 268`** Masken (`δ ∈ {122, 212, 221}`: je `756`, **ausschließlich `(0, 3, 5)`**).

**Hängestelle [H]:** Alle drei hier eingesetzten Verschärfungen (`KMC-f`, `UC1–UC3` auf `n = 2`, `T3 + Satz P` auf `n = 1`) haben das Register um `11 178` Masken geschrumpft und `n = 2, 3` ganz geleert, scheitern aber am verbleibenden `n = 1`-Rand (insbesondere `(0, 3, 5)` mit `k = 0, dim N = 5, dim U = 14`), weil `U = ker(ϕ)` als Hyperebene in `A ⊗ N ≅ F₂¹⁵` auf Ebene einzelner Schlüsseltests (`UC1–UC3`, `C ⊆ N`) genügend Freiheitsgrade behält und die `gap_c = 1`-Form von Satz P auf kollinearen Dreiermengen nicht weiter einschränkt.

**Wiedereinstieg [V]:**
- **Gekoppelte Bildraumhebung (`H5NB §5`) gezielt auf `u = 1, θ = 3, n = 1` (`756` Masken bis `S₃`, nur `(0, 3, 5)`):** Da `k = 0` erzwungen ist, ist `U = ker(ϕ)` (`3×5`-Matrix `Φ: N → A^*` über `F₂`) isomorph zu `X`, `dim B^E = 25` und es gibt in jedem Beispiel nur wenige `U_C`-Kandidaten mit `dim(S_L / (U_C, \text{Scherungen})) ∈ {1, 2}`. Dort lässt sich der volle Produktspann bzw. der reine Punktspann (`W_{c,p} ⊆ N_p`) samt `T`-Kopplung von `UC3` und den `Satz P`-Bindungen prüfen (ohne die `10¹¹` Inaktivmodelle aufzuzählen).
- **Koppeln von `θ = 2, n = 1` (`276` Masken bis `S₃`):** Analog für das wesentlich kleinere `θ = 2`-Register, beginnend bei `δ = 112` (`(1, 4, 1)` bereits weg).
- **Paralleler Test von `KMC-f` + `Satz P` auf `u = 0, n = 2` (`465` Masken)** als günstiger Folgelauf.

## 8. Reproduktion und Gegenproben

**[N]** `taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-rho-null/run.sh` (POSIX `sh`, `unset PIP_TARGET PYTHONPATH`, `python3 -I -B`, kein `pip`, schreibt **ausschließlich** in ein temporäres `mktemp -d`-Verzeichnis, höchstens zwei parallele Jobs, Rückgabecode `0`, Wandzeit: `4 min 19,5 s` (`4m19.508s` real, `5m8.800s` user, `0m1.867s` sys)).

Geprüft werden:
1. Bau von `kmcf_n23`, `uc123_n2` und `t3_satzp_n1`.
2. Erzeugung aller `ρ′ = 0`-Ströme (`n = 3, 2, 1`, alle `δ`-Typen) und unabhängige reine Python-RREF-Prüfung `verify_indep_py.py` byteweise gegen `ref/indep_py.txt`.
3. `kmcf_n23` (`n = 3, n = 2`) byteweise gegen `ref/kmcf_n3.txt` und `ref/kmcf_n2.txt`.
4. `uc123_n2` (`n = 2`) und `t3_satzp_n1` (`n = 1`) byteweise gegen `ref/uc123_n2.txt` und `ref/t3_satzp_n1.txt`.
5. **Sieben absichtlich verfälschte Gegenproben:**
   - (a) `kmcf_n23 --no-f` auf `n = 3`: Weglassen der `f`-Kontraktion lässt alle `234` Masken je `δ` überleben (statt `0`).
   - (b) `kmcf_n23 --no-c0` auf `n = 3`: Weglassen des `C₀`-Schnitts lässt alle `234` Masken je `δ` bei `dim J = 2` überleben (statt `0`).
   - (c) `verify_indep_py.py --false-no-f`: Weglassen von `f` im Python-Zertifikat lässt Maske #1 (`n = 3`) passieren.
   - (d) `uc123_n2 --no-uc3` auf `n = 2, δ = 122`: Abschalten von `UC3` lässt `396` Schein-Überlebende übrig (statt `0`).
   - (e) `t3_satzp_n1 --no-satzp` auf `θ = 3, δ = 122, n = 1`: Abschalten von Satz P lässt alle `828` Masken überleben (`surv=828` statt `756`).
   - (f) `t3_satzp_n1 --need 6` auf `θ = 3, δ = 122, n = 1`: Absenken von `need = 7` auf `6` lässt alle `828` Masken überleben (`surv=828` statt `756`).
   - (g) Eine verfälschte Referenz (`surv=0` → `surv=1`) wird von `cmp` abgelehnt.

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `antigravity-14-3-h6-u-eins-zwei-rest.md` (samt `README.md`, `run.sh`, `src/t1_satzp.cpp`, `src/feed_t1_p.py`, `src/intersect_kmc_det.py`, `src/verify_satzp_120.py`, `src/verify_u2_th4.py`, `ref/t1p_kmc_u1.txt`), `opus-14-3-h6-punktrelation.md`, `opus-14-3-h6-budget.md` (samt `src/budget.py`, `src/t3.py`, `src/t4.py`, `src/kmc.py`, `src/uc1.py`, `src/uc23.py`), `opus-14-3-h6-u-null-gesaettigt-b.md` (§§1–4), `opus-14-3-h6-u-null-rest.md` (§§1–3), `chatgpt-14-3-h5-nichtbinaer.md`, `versuche/V-OH6BU-h6-budget.md`, `versuche/V-OH6PR-h6-punktrelation.md`.
- Keine Subagenten, keine Fremdmodell-Anfragen, nichts ins Projektgedächtnis geschrieben.
- Rechenzeit auf dieser Maschine (4 Kerne, `run.sh` auf 2 Kernen): alle Einzelläufe und der abschließende `run.sh`-Lauf deutlich unter 30 Minuten. *(Ein erster Python-Diagnoselauf `diag_surv_profs.py`, ein Python-`KMC-f`-Lauf auf `n = 3` und ein langsamer Python-Gegenlauf wurden abgebrochen und durch C++ bzw. die gezielte Zertifikatsprüfung in `verify_indep_py.py` ersetzt; ein fehlender Rückwärtssubstitutionsschritt in einem vorläufigen Python-Hilfsfunktionen-Entwurf `gp` wurde bei der Gegenprüfung von `id = 4` entdeckt und überall durch strikte RREF ersetzt.)*
