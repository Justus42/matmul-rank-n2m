Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: Durchgang der Reste

Antigravity (Gemini 4 Helium). Auftrag: [auftrag-antigravity-c12-reste.md](auftrag-antigravity-c12-reste.md). Repo: `github.com/Justus42/matmul-rank-n2m`, Zweig `antigravity-c12-reste`, Ausgangspunkt `main` (`e3c0dc7`). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.

**Belegarten.** *hergeleitet* heißt eigene Herleitung in diesem Text. *nachgerechnet* heißt eigenes Programm [c12_reste_check.py](antigravity-c12-reste/c12_reste_check.py) mit Ausgabe [run.log](antigravity-c12-reste/run.log) (Python 3.10+, Standardbibliothek). *übernommen* heißt aus den Vorberichten zitiert (wo die Herleitung nachvollzogen wurde, ist dies vermerkt). Eine Kennzeichnung gilt bis zur nächsten.

## Kurzantwort und Übersichtstabelle

**Kein vollständiger Ausschluss von C₁₂.** Es fallen jedoch zwei vollständige `(12, 23)`-Unterzweige (`u = 0` mit `d_Ω + q_Ω = 1`), zwei `(11, 21), u = 2`-Unterzweige (`d = P` binär mit `j ∈ HP₁`, sowohl `U ⊆ HP₂` als auch `U ⊄ HP₂`) sowie der `u(h) = 0`-Teil aller `(12, 23)`-Fälle mit `u ≤ 1`. Alle übrigen Reste werden strukturell weiter eingeengt; die genauen Abbruchstellen sind unten dokumentiert.

| Rest | Lage vorher | Lage nachher | Begründung (Belegart) |
|---|---|---|---|
| `(12, 23), u = 0, (d_Ω, q_Ω) = (0, 1)` | offen (Dot §5) | **fällt** | Zweifach: (1) `dim ℒ = 1` + kein linearer Annullator in `S` ⇒ `u(h) = w(h) = 0` ⇒ `H = 𝒟_F` ⇒ `dim diag(σ(K)) ≤ 11 < 12` ⇒ `∃ μ ≠ 0` mit `v_k ∈ U = 0`, Widerspruch zur Unabhängigkeit der 12 Normalenspalten `Z₄`. (2) `dim K = 1` ⇒ `rk_F(X) ≤ 1` ⇒ ein geordneter Rahmen auf `supp(F)` ⇒ `q`-Zeilenabhängigkeit (§5.1). *(hergeleitet; Identitäten nachgerechnet)* |
| `(12, 23), u = 0, (d_Ω, q_Ω) = (1, 0)` | offen (Dot §5) | **fällt** | Derselbe `H = 𝒟_F`- und `Z₄`-Widerspruch (Beweis (1) oben) (§5.1). *(hergeleitet; Identitäten nachgerechnet)* |
| `(12, 23), u = 0, (d_Ω, q_Ω) = (1, 1)` | offen (Dot §5) | **offen, eingeengt** | `u(h) = 0` für alle `h` fällt durch denselben `H = 𝒟_F`-Beweis; zwingend Rang-2-Syzygie `D 𝓕₁ + E 𝓕₂ = L Q` mit `L ∉ ⟨D, E⟩` und `Q(p_{DE}) = 0`. Zudem `supp(F)` = 4–6 verschiedene Rahmen auf **einer** binären Fano-Geraden `L₀`, `|L₀ ∩ Ω| ≤ 7` (§5.2). *(hergeleitet / nachgerechnet)* |
| `(12, 23), u = 1, (d_Ω, q_Ω) = (1, 1)` | offen (Dot §5) | **offen, eingeengt** | `u(h) = 0` für alle `h` fällt (wie oben, mit 2-dim `c ∈ F³` gegen `c · v = 0`); zwingend `D 𝓕_U + E 𝓕_f = L Q` (bei `L ∈ ⟨D, E⟩` gilt `U_F = E h₁`, `f = D h₁`, `E` binär, `h₁` auf zwei Punkten). Zudem `supp(F)` = 4–6 Rahmen auf **einer** binären Fano-Geraden `L₀`, `|L₀ ∩ Ω| ≤ 8` (§5.3). *(hergeleitet / nachgerechnet)* |
| `(12, 23), u = 2` | offen, `H ≠ 𝒟_F` (Dot §5) | **offen, eingeengt** | **`dim 𝒟 = 5` exakt** (statt nur `≥ 5`), da `dim T = 13` nur die 7 binären Punkte `P` (Fall A: eindeutige isolierte binäre Rechtsform `j`, binäre Relationen `R_𝒟 = ⟨X T_j, Y T_j, r₃⟩`) und die `≤ 4` gemeinsamen Nullstellen von `Q` (Fall B: `Q(d) = 0`) zulässt (§5.4). *(hergeleitet)* |
| `(11, 21), u = 2`, ohne linearen Annullator in `S`, `d = P` binär, `j ∈ HP₁`, `U ⊄ HP₂` | offen (Dot §4) | **fällt** | Fano-Budget `dim(HP₂)_Y = 20` liefert `l ≤ 4 + b`; alle zulässigen Paare `(rk R, A)` erzwingen `l ≥ 5 + b` bzw. `l ≥ 7 > 6` (§4.1). *(hergeleitet)* |
| `(11, 21), u = 2`, ohne linearen Annullator in `S`, `d = P` binär, `j ∈ HP₁`, `U ⊆ HP₂` | offen (Dot §4) | **fällt** | `dim(HP₂)_Y = 19` und `s_Y` kürzt sich weg; Astras §5 und §5.1 übertragen sich vollständig: `R = (X, Y, 0, 0)`, `j = X h₁ = Y h₂`, 5-Koordinaten-Projektion liefert `0` Ergänzungen (Defizite 2, 3, 4) (§4.1). *(hergeleitet / nachgerechnet)* |
| `(11, 21), u = 2`, ohne linearen Annullator in `S`, übrige Fälle | offen, `dim 𝒟 = 5` (Dot §4) | **offen, eingeengt** | Bei `d = P` binär und `j ∉ HP₁`: Wahl `g = j` gibt binäres `U = ⟨x g, y g⟩`, `𝒟 = H ⊕ F T_g`, `D(P) = 0`, `U_F = D g = Q_D`. In Bahn 1 `(2, 16, 18)` gilt zusätzlich `R(P) ≠ 0` und kein binärer Nullpunkt `C = P`. Bei `R(d) = 0` keine weitere Reduktion (§4.1). *(hergeleitet / nachgerechnet)* |
| `(11, 21), u = 2`, mit linearem Annullator `D` in `S` | offen, `rk R = 2`, `D ∈ span R` (Dot §4) | **offen, eingeengt** | **`D` muss binär sein** (sonst träfe `{D = 0}` keine `Ω`-Gerade und höchstens einen `Y`-Punkt, sodass ein `E ∦ D` das Element annullierte). Nach Shift `R = (D, Y, 0, 0)`, `ℓ = Y`, `D g = Q_{D,2} h₂` (§4.2). *(hergeleitet)* |
| `(11, 20), u = 2` | offen, `U ⊆ HP₂` (Dot §4) | **offen, eingeengt** | Hat `U` keinen linearen Annullator (auch über `F̄`), folgt **`dim 𝒟 = 5` exakt** (wie `(12, 23), u = 2`, da `Q(d) ∈ F R(d)` nur endlich viele Punkte trifft). Fano-Budget `dim(HP₂)_Y = 18` (§4.3). *(hergeleitet)* |
| `(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1)` | offen (Dot §3) | **offen** | `dim(HP₂)_Y = 19`, `dim(S_Y/(HP₂)_Y) = 3`. Reduktion von `D′ Q_F + E 𝓕 = B R + A Q` mod `E` erzwingt bei `A ∦ E` nur `D̄′(R̄ ∧ Q̄_F) = Ā(R̄ ∧ Q̄)`, bzw. bei `D̄′ ∥ Ā` ein `U_F = E h_lin` mit binärem `E` (§3). *(hergeleitet; gescheiterter Ausschluss in `versuche/`)* |
| `(11, 21), u = 1, (d_Ω, q_Ω) = (1, 1), f ∉ HP₂` | offen (Dot §3) | **offen** | Fano-Budget `∑ dim D_P = 20 + s_Y`, `dim ⋂ D_P = s_Y ∈ {0,1,2}` erzwingt `rk R ≥ 3` oder `rk R = 2` mit binärem Nullpunkt. Gleichung `D′ Q_F + D 𝓕_H + ℓ Q_D = B R` hat sowohl `D′ = ℓ, Q_D = Q_F mod (D, R)` (erzwingt binäres `D`, `g′_Y` auf `{P₀, Q₁}`) als auch nichttriviale Lösungen `D′ ∦ ℓ` (§2). *(hergeleitet / nachgerechnet; gescheiterter Ausschluss in `versuche/`)* |

## 1. Übernommene Grundlagen und Prüfung von Dots Herleitungen

**Übernommen (Quelle):** [codex-astra-e11-c12-f2.md](codex-astra-e11-c12-f2.md) §§1–7, [opus-c12-resttest.md](opus-c12-resttest.md) §§1, 4, [chatgpt-c12-f2-e11-hebel.md](chatgpt-c12-f2-e11-hebel.md) §§1–5 samt Prüfer und [chatgpt-e11-f2-letzter-datensatz.md](chatgpt-e11-f2-letzter-datensatz.md) §§1–5. Notation wie dort: `F = F₂(z)` (bzw. algebraischer Abschluss `F̄` wo angegeben), `dim H = 4`, `dim J = 12`, `dim S = 23`, `dim C = 37`, `|Ω| = 13 + u + d_Ω + q_Ω`, `ℓ₀ = d_Ω + q_Ω − u`, `U = S ∩ F^Ω`, `u = dim U`, `ℒ = {x ∈ S : b₀ x_Y ∈ S_Y}`, Fehlertripel `u(h) = a × p(h) + (a × b) h`, `w(h) = b × p(h)`.

**Übernommen und nachvollzogen (Dot §§2–5):**
- **§2 Binärer Pfadzerfall.** Die Inklusions-Exklusions-Ungleichung `∑_{i<j} dim(V_i ∩ V_j) ≥ 2 ∑_i dim V_i − 3 d_Y = d_Y` und die Injektivität der generischen Pfadauswertung `K_Y → V` (aus `rk Π_Y = 23 − u`) liefern tatsächlich `K_Y = (B₁ × 0 × 0) ⊕ (0 × B₂ × 0) ⊕ (0 × 0 × B₃)` über `F₂` und bei `u = 2` (wegen `d_Ω = 1`) punktweise `W_P = W_{P,1} ⊕ W_{P,2} ⊕ W_{P,3}` mit `∑_P dim W_P = 21`.
- **§3 Lineare H-Relation und Budgets.** Die Unabhängigkeit der 12 Spalten `N_i h_j` (Astra §2) liefert den Überlebens- und Annullatorbeweis für `U_F = R(X^[2])`. Die formalen Dimensionen bei `(11, 20)` (`ker₂ = P₁ R ⊕ F Q`, `ker₃ = P₂ R ⊕ P₁ Q`, `dim HP₃ = 31`) und `(11, 21)` (`ker₂ = P₁ R`, `ker₃ = P₂ R`, `dim HP₃ = 34`, `C / HP₃ ≃ P₂ / (D P₁)`) stimmen. *Wichtige Bemerkung zur Skalierung:* `Q_F = R(X^[2])` ist in `R` `F`-linear (`(A R)(X^[2]) = A(R(X^[2]))`), fällt aber nur bei **binärem** `D` modulo `D` mit der komponentenweisen Quadrierung `R̄(s², t²)` zusammen.
- **§4 Einbettung `𝒟_F / H`.** Für jedes `T ∈ 𝒟_F` liegt `a × T(q)` in `S³` (da `∑_t (a_t ⊗ q_t) ⊗ γ_t = 0` aus Brent folgt!), auf `Y` verschwindet es wegen `T(W_P) ⊆ F P`, also `a × T(q) ∈ U³`, und der Kern ist genau `H`. Der Test auf 1 bzw. 2 isolierte binäre Rechtsformen wurde in [c12_reste_check.py](antigravity-c12-reste/c12_reste_check.py) Abschnitt 5 nachgerechnet (identische Zahlen: Fano-Ränge 6 und 7; 651 → 21 Ebenen; 198/17 259 max. 2/4 und 429/79 052 max. 3/4).
- **§5 Fester H-Raum bei `(12, 23)`.** Die Konvention `q_t = λ_t⁻¹(t′ p₀ + s q₀)`, `p_t = λ_t(t″ p₀ + s′ q₀)` mit `s t″ + t′ s′ = 1` liefert `T(q₀) = a₀ h₀`, `T(p₀) = b₀ h₀` mit gleichem binärem `h₀ ∈ F₂⁴`; alle drei Pfadkanäle liegen in `E = Sym²(F₂³) ⊗ F₂⁴` (`dim E = 24`), und die `Ω`-Zeilensummen spannen ganz `E_alt` (`dim = 12`) auf.

**Korrektur-/Präzisionshinweis zu Astra §6:** In `Z = Θ(T)` gilt bei E₁₁ `dim Z = dim Z₄ = 12`, bei C₁₂ aber `dim Z = 13 = dim Z₄ + 1`. Da `λ⁻¹ Z₄ ⊆ HP₃ ⊆ C` (aber nicht allgemein `λ⁻¹ Z ⊆ C`), liefert `F ⊥ C ∩ F^Ω` präzise `a_k F ∈ Z^⊥` (für `k = 0, 1, 2`) und `F/λ ∈ Z₄^⊥`, sowie die Paarungen `⟨F/λ, Z₄⟩ = ⟨a_k F, Z₄⟩ = 0`, welche die Spaltenabhängigkeit von `N ⊗ (1, X)` bzw. `N ⊗ X` erzwingen. Entsprechend ist auf einer Fano-Geraden `L₀` bei C₁₂ nur `rk(Z|_{L₀}) ≤ rk(Z₄|_{L₀}) + 1 ≤ 5` (nicht `4`).

## 2. `(11, 21), u = 1, (d_Ω, q_Ω) = (1, 1), f ∉ HP₂`

**Hergeleitet.** Hier gilt `dim S_Y = dim C_Y = 22`, `|Ω| = 16`, `|Y| = 43`, `dim(HP₂)_Y = 21 − 1 = 20` (da `U = F U_F ⊆ HP₂`). Mit `s_Y := dim ⋂_P D_P` gilt wegen der Fano-Quadrik- und -Kubikauswertung
\[
 \sum_P \dim D_P = 20 + s_Y,\qquad \dim(HP_3)_Y = 20 + s_Y \le \dim S_Y = 22 \implies s_Y \in \{0, 1, 2\}.
\]
Für `F₀ = (im R)^⊥ ⊆ A_P = R(P)^⊥` injiziert `F₀ / ⋂ D_P` in `⊕_P A_P / D_P`, sodass sich `s_Y` wegkürzt: `∑_P dim A_P ≥ 20 + dim F₀`. Folglich ist `rk R = 2` mit nichtbinärem Nullpunkt ausgeschlossen (`21 < 22`); es bleiben `rk R = 3` (exakt, `s_Y ≤ 1`), `rk R = 2` mit binärem Nullpunkt (exakt, `s_Y ≤ 2`) und `rk R = 4` (Schlupf 1, `s_Y = 0`).

In Dots Gleichung `D′ Q_F + D 𝓕_H + ℓ Q_D = B R` (`f = F_H + g ℓ`, `ℓ ∦ D`, `D g = Q_D`, `D(P₀) = 0`) gibt die Reduktion modulo `D` in `F[s, t]₃⁴`:
\[
 \bar D' \bar Q_F + \bar\ell \bar Q_D = \bar B \bar R, \qquad Q_D \notin (D, R)\text{ (sonst Widerspruch zu K35a)}.
\]
- **Sonderfall `D′ ≡ ℓ (mod D)` und `Q_D ≡ Q_F (mod (D, R))`:** Nach Shift von `g` um `HP₁` gilt `D g′ = U_F` und `f = ℓ g′`. Auf `Y` verschwindet `U_F`, sodass `g′_Y` auf `{D = 0}` getragen ist. Wäre `D` nicht binär, enthielte `{D = 0}` höchstens den einen binären Punkt `P₀`; ein `E ∦ D` mit `E(P₀) = 0` gäbe `E g′ ∈ U = F U_F = F D g′`, im Widerspruch zu K35a. Also ist `D` **binär**; da `f_Y = ℓ g′_Y` nur bei `P₀` trägt und `ℓ ∦ D`, trägt `g′_Y` genau auf `{P₀, Q₁} ⊂ {D = 0}` mit `ℓ(Q₁) = 0`. Auf jeder `Ω`-Stelle mit Rohgerade `{D = 0}` muss `U_F = 0` gelten.
- **Allgemeiner Fall `D′ ∦ ℓ (mod D)` (nachgerechnet):** Die Gleichung lässt sich **nicht** rein formal ausschließen. In [c12_reste_check.py](antigravity-c12-reste/c12_reste_check.py) Abschnitt 3 wird die explizite binäre Polynomidentität
\[
 R = (X_0, X_1, X_2, 0),\quad D = X_0,\quad \ell = X_1,\quad D' = X_2,\quad B = X_2^2,
\]
\[
 Q_D = (0,\, X_2(X_1 + X_2),\, 0,\, 0),\quad \mathcal F_H = (X_2(X_0 + X_2),\, 0,\, 0,\, 0)
\]
nachgerechnet (`Q_D ∉ (D, R)`). Auf allen vier Fano-Punkten mit `X₀ = 1` gilt `f(P) = 0`, und bei `[0:0:1]` erzwingt `A_{[0:0:1]} = D_{[0:0:1]} + F₀` sogar `f = h₀ ≠ 0`, also `P₀ = [0:0:1]`. (Vgl. [V-C12-reste-gleichung-mod-d.md](../../versuche/V-C12-reste-gleichung-mod-d.md).)

**Abbruchstelle.** Für `D′ ∦ ℓ` wird `Q_D` nicht über `HP₂` allein blockiert; es fehlt eine Kopplung der `g`-Koordinate an die 12 Normalenspalten oder an die zweite Fehlersyzygie `w(h)` (die auf dem 3-dim Kern `ker c₁` verschwindet). Zudem liefert `q_Ω = 1, u = 1` wegen `P₁ U_F ⊆ C ∩ F^Ω` nur `rk_F(X) ≤ 2` auf `supp(F)`, aber wegen `J = HP₁ ⊕ F g` noch keine `q`-Zeilenabhängigkeit aus `Z₄` allein.

## 3. `(11, 20), u = 1, (d_Ω, q_Ω) = (1, 1)`

**Hergeleitet.** Hier ist `ℒ ⊆ HP₂` (Dot §3), `dim S_Y = dim C_Y = 22`, `dim(HP₂)_Y = 20 − 1 = 19`, sodass `g P₁` genau 3 Dimensionen modulo `(HP₂)_Y` beiträgt. Mit `s_Y = dim ⋂_P D_P ∈ {0, 1, 2, 3}` ergibt sich `∑_P dim D_P = 19 + s_Y` und `∑_P dim A_P ≥ 19 + dim F₀` (Schlupf 2 bei `rk R = 4`, 1 bei `rk R = 3` oder `rk R = 2` binär, 0 bei `rk R = 2` nichtbinär).

Aus der ersten Fehlersyzyzygie `D′ Q_F + E 𝓕 = B R + A Q` (`D′, E` unabhängig, `E(P₀) = 0`):
- Ist `A ∥ E`, absorbiert `𝓕` den `Q`-Term und man ist in `D′ Q_F + E 𝓕 = B R`, wo `E ∣ (R ∧ Q_F)` sofort `rk R = 2` erzwingt.
- Ist `A ∦ E`, liefert das Außenprodukt mit `R` modulo `E` die Bedingung `D̄′ (R̄ ∧ Q̄_F) = Ā (R̄ ∧ Q̄)`. Bei `D̄′ ∥ Ā` folgt `Q − c Q_F ∈ E P₁ + P₁ R` (`c ≠ 0` wegen `E Q ∉ P₁ R`), also `U_F = E h_lin` mit `h_lin ∈ HP₁`; wie in §2 erzwingt K35a dann, dass `E` binär ist und `h_lin` auf `{E = 0}` getragen ist. Bei `D̄′ ∦ Ā` legt die Gleichung `Q̄` nur modulo `(E, R)` auf das rationale Vielfache `(D̄′/Ā) Q̄_F` fest.

**Abbruchstelle.** Weder `A ∥ E` (hier erlaubt der zusätzliche Schlupf in `∑ A_P ≥ 19 + dim F₀` gegenüber E₁₁ das Verschwinden eines der drei Paare in `j, k, i` oder einen nichtbinären Nullpunkt) noch `A ∦ E` (die Zusatzquadrik `Q` wird modulo `E` nicht verboten) liefert allein einen Widerspruch. (Vgl. [V-C12-reste-gleichung-mod-d.md](../../versuche/V-C12-reste-gleichung-mod-d.md).)

## 4. `u = 2`: `(11, 21)` und `(11, 20)`

### 4.1 `(11, 21), u = 2` ohne linearen Annullator in `S` (auch über `F̄`)

**Übernommen (Dot §4):** `dim 𝒟 = 5`, `dim S_Y = dim C_Y = 21`, punktweiser binärer Zerfall `∑_P dim W_P = 21`, höchstens eine nichtnullige isolierte binäre Rechtsform `j`. Jeder Nichtnullvertreter `T ∈ 𝒟_F / H` hat einen Annullatorpunkt `d ∈ ℙ²(F̄)` mit entweder `R(d) = 0` oder `d = P` binär und `T(q) = a h + P j` (`j ∈ J \ {0}` isoliert bei `P`).

**Hergeleitet (Ausschluss von `d = P` binär mit `j ∈ HP₁`).** Schreibe `j = A h ∈ HP₁` (`A : F³ → F⁴`), `r = rk R ∈ {2, 3}`, `b = dim(im R + im A)` und `l` für die Summe der lokalen Ränge der durch `R` und (außer bei `P`) `A` erzwungenen Bedingungen. Mit `s_Y = dim ⋂_P D_P` und `F₀ = (im R + im A)^⊥` injiziert `F₀ / ⋂ D_P` in `⊕_P A_P / D_P`; wie in §2 kürzt sich `s_Y` weg:
\[
 (4 - b) - s_Y \le (28 - l) - \big(\dim(HP_2)_Y + s_Y\big) \implies l \le 24 - \dim(HP_2)_Y + b.
\]
- **Fall `U ⊄ HP₂` (`dim(HP₂)_Y = 20`, fällt):** Es folgt `l ≤ 4 + b`. Dies ist stets unmöglich:
  - Bei `r = 3` ist `l_R = 7`. Für `A ∉ im R` (`b = 4`) fügt die von `R` unabhängige Linearform mindestens 3 weitere Bedingungen auf den 6 Punkten `Q ≠ P` hinzu (`l ≥ 10 > 8`). Für `A ∈ im R` (`b = 3`) ist `R⁻¹ A` nicht skalar (`j ≠ 0`) und hat unter den 7 binären Punkten höchstens 4 Eigenpunkte, also `l ≥ 7 + 2 = 9 > 7`.
  - Bei `r = 2` ist `l_R = 6`. Hat `A mod im R` Rang 1 (`b = 3`), gilt `l ≥ 6 + 3 = 9 > 7`; bei Rang 2 (`b = 4`) gilt `l ≥ 6 + 5 = 11 > 8`. Bleibt `b = 2` (`A ∈ im R`), also `l ≤ 6` (`l_A = 0`). Ohne binären Nullpunkt von `R` müsste `det(R, A)` an allen 6 Punkten `Q ≠ P` verschwinden, also identisch (Quadrikauswertung auf Fano), Widerspruch zu `j ≠ 0`. Mit binärem Nullpunkt `C`: ist `A(C) ≠ 0`, gibt `C ≠ P` sofort `l_A ≥ 1`, und bei `C = P` erzwingen 6 Nullstellen von `det(R, A)` erneut Identität; ist `A(C) = 0`, wirkt `R⁻¹ A` auf dem 2-dim Quotienten `F³/C` als nichtskalarer Endomorphismus mit höchstens 2 Eigenrichtungen (je 2 Urbilder), sodass mindestens 1 Punkt `Q ≠ P, C` nicht Eigenpunkt ist (`l_A ≥ 1`). In allen Fällen `l ≥ 7 > 6`.
- **Fall `U ⊆ HP₂` (`dim(HP₂)_Y = 19`, fällt; nachgerechnet):** Es folgt `l ≤ 5 + b`, exakt wie in Astra §5 (`E₁₁`). Die gesamte Klassifikation aus Astra §5 überträgt sich unverändert (inklusive `A_Q = D_Q + F₀` an allen sieben Punkten, unabhängig von `s_Y`!): `R = (X, Y, 0, 0)`, binärer Nullpunkt `C = (0, 0, 1)`, `P = (1, 1, 0)`, `j = X h₁ = Y h₂`, `l = 7`. Ebenso überträgt sich Astras §5.1 vollständig:
  1. `j` ist binär und eindeutig (Dot §4).
  2. `T₁ + P j` bzw. `T₂ + P j` liegen in `𝒟_F` und tragen auf `Y` nur auf `X = 0` bzw. `Y = 0`. Da `dim(𝒟_F / H) = 1`, schnitte ein 2-dim Raum `H` nichttrivial im Widerspruch zu K35a und `J ↪ J_Y`. Also `T₁ = P j + f B₁`, `T₂ = P j + g B₂` mit festen binären `B₁, B₂` und 5 unabhängigen rechten Koordinaten.
  3. Die 6 Normalenspalten `N_i h₁, N_i h₂` sind unabhängig (Astra §2).
  4. In der Projektion modulo `P` und auf `j` verschwindet `Y`, und der verkettete Pfadrang von `((x+y) J′, z′ J′)` ist höchstens `dim S − dim S_Y = 23 − 21 = 2` (genau wie in E₁₁!). Die `Y`-Lokalisierungen der 5 Koordinaten (`p = 3`: nur `j`; `X = 0`: `B₁`; `Y = 0`: `B₂`; `p = 7`: null wegen `A₇`) sind identisch.
  5. Die Rechnung ([c12_reste_check.py](antigravity-c12-reste/c12_reste_check.py) Abschnitt 4) ergibt exakt `117` Paare `(f, g)`, `33` nach Rang-6-Normalentest, `48` Pfadebenen mit Defiziten `[(2, 6), (3, 12), (4, 30)]` und **`0` Ergänzungen**.

**Hergeleitet / nachgerechnet (verbleibende Unterfälle in §4.1):**
- **Fall `d = P` binär mit `j ∉ HP₁`:** Wähle `g = j` als Komplement zu `HP₁`, sodass `g` binär und nur bei `P` getragen ist. Sind `x, y` die beiden binären Linearformen durch `P`, so liegen `x g, y g` in `U` und sind nach K35a unabhängig; wegen `u = 2` ist **`U = span_F(x g, y g)` binär**. Da `U_F ∈ U ∩ HP₂` und `D g = Q_D ∈ HP₂` eindeutig bis auf Skalar ist, folgt **`D(P) = 0`**, **`U_F = D g = Q_D`** und `𝒟 = H ⊕ F T_g` mit `T_g(w) = g(w) P`. In Dot §4s Bahn 1 `(2, 16, 18)` (nachgerechnet in Abschnitt 5) liegen **alle** `Ω`-Stellen mit Nichtnullmuster auf Geraden durch `P` (`N₂ = 0`), und auf allen 4 Geraden nicht durch `P` gilt `U_F = 0`, d. h. `M_t × N_t = 0`. Wäre `R(P) = 0`, so verschwänden zwei feste Linearkombinationen `c₀ = ∑_j r_{j,1} N₂ h_j` und `c₁ = ∑_j r_{j,0} N₂ h_j` auf allen 17 `Ω`-Stellen, im Widerspruch zur Unabhängigkeit der 12 Normalenspalten (`rk R ≥ 2`). Also `R(P) ≠ 0` (insbesondere kein binärer Nullpunkt `C = P`).
- **Fall `R(d) = 0`:** Hier liegt `d` auf dem Nullpunkt von `R` (bei `rk R = 2`). **Abbruchstelle:** Weder das `g`-Komplement in `j ∉ HP₁` (inkl. Bahn 2 `(2, 24, 26)`) noch der Fall `R(d) = 0` werden durch `dim 𝒟 = 5` und die „15 gegen 15“-Bilanz allein geschlossen.

### 4.2 `(11, 21), u = 2` mit linearem Annullator `D` in `S`

**Übernommen (Dot §4):** Ein linearer Annullator `D` eines `f ∈ S \ {0}` ist proportional zur Komplementform `D` (`D g = Q_D`), `R` hat Rang 2, `D ∈ span R`, und `f = F_H + g ℓ` mit `ℓ ∦ D` eindeutig modulo `D` in `span R`.

**Hergeleitet:** **`D` muss binär sein** (bis auf Skalar über `F₂` definiert). Beweis: Wegen `D f = 0` verschwindet `f` auf jeder Stelle mit `D(a_t) ≠ 0`. Wäre `D` nicht binär, enthielte `{D = 0}` keine binäre Gerade (also keine `Ω`-Stelle) und höchstens einen binären Fano-Punkt `P₀`. Für jedes `E ∦ D` mit `E(P₀) = 0` gälte dann `E f = 0` auf ganz `Ω ∪ Y`, also `E ℓ ∈ D P₁` in `C / HP₃ ≃ P₂ / D P₁`, Widerspruch zu `D ∤ E, ℓ`. Nach Basiswechsel ist daher `R = (D, Y, 0, 0)` mit binärem `D`, `ℓ = Y`, und nach Absorption von `D`-Vielfachen in `g` gilt `D g = Q_{D,2} h₂` (`D ∤ Q_{D,2}`). **Abbruchstelle:** Die verbleibende Trägerbedingung `supp(f) ⊆ {D = 0}` schließt das Vorhandensein von `Ω`-Stellen auf der binären Geraden `{D = 0}` nicht aus.

### 4.3 `(11, 20), u = 2`

**Übernommen (Dot §3–4):** `U ⊆ HP₂`, punktweiser binärer Zerfall `∑_P dim W_P = 21`, `dim(HP₂)_Y = 20 − 2 = 18`.

**Hergeleitet:** Wie in `(12, 23)` (§5.4) gilt `dim 𝒟 ≥ 5` (wäre `H = 𝒟_F`, ergäbe `π` auf `R` den `Θ`-Widerspruch). Hat `U` **keinen** linearen Annullator (auch über `F̄`), folgt sogar **`dim 𝒟 = 5` exakt**: Für `T ∈ 𝒟_F / H` gibt `d · (a × T(q)) = 0` ein `(j₂, j₁, 0) ∈ (a × H³) ⊕ F t_Q`. Bei verschwindendem `t_Q`-Anteil ist `d` binär oder `R(d) = 0`; bei nichtnulligem `t_Q`-Anteil gilt `Q(d) ∈ F R(d)`, was nur endlich viele `d ∈ ℙ²(F̄)` zulässt (hätten die `2 × 4`-Minoren von `(Q; R)` einen linearen Faktor `E`, folgte `Q − L R = E ℋ` mit `E ℋ = 0` in `HP₂`, Widerspruch zu K35a bzw. zur Unabhängigkeit von `Q`; bei quadratischem Faktor `C₂` folgte `Q = C₂ v + L R`, sodass `h_v ∈ H` auf `Ω` verschwände, Widerspruch zu `Z₄`). Dots Eigenrichtungsargument erzwingt dann `dim 𝒟 = 5`. **Abbruchstelle:** Da `Q` und `g` gleichzeitig auftreten und das Fano-Budget `∑ dim A_P ≥ 18 + dim F₀` Schlupf 1 bis 3 lässt, trägt weder Astra §5 noch §5.1 direkt.

## 5. `(12, 23)`

**Übernommen (Dot §5):** `J = HP₁`, `S = HP₂`, `C = HP₃`, keine lineare `H`-Relation, eindeutige quadratische Relation `Q` (ohne linearen Faktor), formaler Grad-3-Kern `P₁ Q`; `S` hat **keinen** linearen Annullator (auch über `F̄`).

### 5.1 Ein allgemeiner Ausschluss für `u(h) = 0` bei `u ≤ 1` — schließt `u = 0, d_Ω + q_Ω = 1` vollständig aus

**Hergeleitet (Identitäten nachgerechnet in Abschnitt 1):**
> **Satz.** In `(12, 23)` kann bei `u ∈ {0, 1}` nicht `u(h) = 0` für alle `h ∈ H` gelten (unabhängig von `ℓ₀`).

*Beweis.*
1. Aus `u(h) = 0` folgt `w(h) ∈ U³` mit `a · w(h) = b · u(h) = 0`. Da `S` keinen linearen Annullator hat und `u ≤ 1`, ist `w(h) = 0` für alle `h ∈ H`.
2. Damit gilt `H ⊆ 𝒟_F`. Umgekehrt liegt für jedes `T ∈ 𝒟_F` das Tripel `a × T(q)` in `U³` (Brent + `T(W_P^raw) ⊆ F P`); wegen `u ≤ 1` und fehlendem Annullator ist `a × T(q) = 0`, also `T ∈ H`. Folglich ist **`H = 𝒟_F`** (und `dim_F₂ 𝒟 = 4`).
3. In den 12 unabhängigen Koordinatenformen von `𝒟` als binäre Basis von `W*` (`W ≃ F₂³ ⊗ F₂⁴`) gilt auf `Y_P`: `q₀ = P ⊗ q̃`, `p₀ = P ⊗ p̃`, und auf `Ω`: `q₀ = a₀ ⊗ h₀`, `p₀ = b₀ ⊗ h₀` (wie Dot §5). Daher liegen alle drei Pfadkanäle in `E = Sym²(F₂³) ⊗ F₂⁴` (`dim E = 24`), und die Kanalsumme `σ(π₁, π₂, π₃) = π₁ + π₂ + π₃` der `Ω`-Zeilen spannt ganz `E_alt` (`dim = 12`) auf.
4. Da `dim K = rk Π = 23`, gilt `dim σ(K) ≤ 23`. Wegen `E_alt ⊆ σ(K)` und `E_alt = ker(diag : E → F₂¹²)` folgt **`dim diag(σ(K)) ≤ 23 − 12 = 11 < 12`**.
5. Es existiert also ein nichtnulliges binäres `μ ∈ (F₂³ ⊗ F₂⁴)*`, das `diag(σ(K))` annulliert. Auf jeder `Y`-Stelle `t ∈ Y_P` (mit `a₀ = α P, b₀ = β P`) heißt das `α μ(P ⊗ p̃) + β μ(P ⊗ q̃) = 0`. Mit `q_t = λ_t⁻¹(t′ p₀ + s q₀)` und `p_t = λ_t(t″ p₀ + s′ q₀)` (`s t″ + t′ s′ = 1`) ergibt sich auf allen drei `Y`-Farben `π(j_μ)_Y = b₀ (j_μ)_Y` für `j_μ = ∑_{i,j} μ_{ij} a_i h_j ∈ J` (nachgerechnet in Abschnitt 1).
6. Nach Brent liegen die drei Vektoren `v_k := a_k π(j_μ) + b_k j_μ` (`k = 0, 1, 2`) in `S` (nachgerechnet auf HK `m = 5` und `m = 16, r = 79` in Abschnitt 1). Auf `Y` verschwinden sie wegen `b_k = b₀ a_k` und `π(j_μ)_Y = b₀ (j_μ)_Y`, also `v_k ∈ U` für alle `k = 0, 1, 2`.
7. Auf `Ω` gilt `v_k = ∑_{i,j} μ_{ij} (a_k b_i + b_k a_i) h_j = ∑_{j=0}³ (μ_j × (a × b))_k h_j ∈ Z₄`.
   - Bei **`u = 0`** ist `v_k = 0` für alle `k`, also nach Unabhängigkeit der 12 Normalenspalten `μ = 0` — Widerspruch.
   - Bei **`u = 1`** liegt `{v₀, v₁, v₂}` im eindimensionalen `U`; es gibt einen 2-dim Raum von `c ∈ F³` mit `c · v = 0`, also `c × μ_j = 0` für alle `j` und jeden solchen `c`, erneut `μ = 0` — Widerspruch. ∎

**Folgerung (hergeleitet):** In **`(12, 23), u = 0, d_Ω + q_Ω = 1`** (also sowohl **`(0, 1)`** als auch **`(1, 0)`**) gilt `dim ℒ = 1`. Wegen `a · u(h) = 0` und fehlendem linearem Annullator in `S` ist `u(h) = 0` für alle `h ∈ H`. Nach dem Satz **fallen beide Zweige**.

### 5.2 `(12, 23), u = 0, (d_Ω, q_Ω) = (1, 1)`

**Hergeleitet / nachgerechnet.** Zwei starke Einengungen:
1. **Erster Fehler.** Nach dem Satz aus §5.1 existiert ein `h ∈ H` mit `u(h) ≠ 0`, dessen Komponenten `ℒ` aufspannen (`dim ℒ = 2`, `dim ℒ_Y = 2`). Das liefert eine Rang-2-Syzygie `D f₁ + E f₂ = 0` in `C = HP₃`, also `D 𝓕₁ + E 𝓕₂ = L Q` für ein `L ∈ P₁`. Wäre `L ∈ ⟨D, E⟩`, ließe sich `Q` absorbieren und eindeutige Faktorisierung ergäbe `f₁ = E h₁, f₂ = D h₁` (`h₁ ∈ H \ {0}`). Da `ℒ_Y` auf höchstens 2 Fano-Punkten getragen ist, läge `h₁` auf höchstens 2 Punkten; eine Gerade `M` durch sie gäbe `M h₁ ∈ U = 0` gegen K35a. Also **`L ∉ ⟨D, E⟩` und `Q(p_{DE}) = 0`** für den gemeinsamen Nullpunkt `p_{DE} = {D = E = 0}`.
2. **Momentenfilter (`q_Ω = 1`, nachgerechnet in Abschnitt 2).** Wegen `q_Ω = 1` existiert `F ≠ 0` in `(C ∩ F^Ω)^⊥ ∩ F^Ω`. Mit `K = Z^⊥ ∩ F^Ω` (`dim K = 2`) gilt `a_k F ∈ K`, also **`rk_F(X) ≤ 2`** auf `supp(F)`, und `F/λ ∈ Z₄^⊥` liefert die Spaltenabhängigkeit von `N ⊗ (1, X)` (und `N ⊗ X`) auf `supp(F)` (da `J = HP₁` jede `q`-Abhängigkeit auf einem einzelnen geordneten Rahmen verbietet). Die exakte Auswertung über `F₂^{10}` (`T¹⁰ + T³ + 1`) ergibt:
   - Alle 210 nicht-linearen `rk_F(X) ≤ 2`-Flachs (168 der Größe 3, 42 der Größe 4) haben **vollen** Zeilenrang in `N ⊗ X` und `N ⊗ (1, X)`.
   - Nur die 7 binären Fano-Geraden (Größe 6) sind abhängig, und dort gilt `rk(N ⊗ (1, X)) = 3` ab Größe 3.
   - Folglich besteht **`supp(F)` aus 4, 5 oder 6 verschiedenen geordneten Rahmen auf einer einzigen binären Fano-Geraden `L₀`**. (Derselbe Test schließt **`u = 0, (0, 1)`** ein zweites Mal aus: dort ist `dim K = 1`, also `rk_F(X) = 1`, nur ein Rahmen.)
   - Da `{a₀ F, a₁ F, a₂ F}` den ganzen 2-dim Raum `K` aufspannen, ist `K` ganz auf `L₀` getragen. Mit `rk(Z|_{L₀}) ≤ rk(Z₄|_{L₀}) + 1 ≤ 5` folgt **`|L₀ ∩ Ω| ≤ 5 + 2 = 7`**.

**Abbruchstelle.** Offen bleibt die Kopplung zwischen der Geraden `L₀` (4–6 Rahmen, `|L₀ ∩ Ω| ≤ 7`), dem Punkt `p_{DE}` mit `Q(p_{DE}) = 0` und den 1–2 `Y`-Stützpunkten von `ℒ_Y`.

### 5.3 `(12, 23), u = 1, (d_Ω, q_Ω) = (1, 1)`

**Hergeleitet / nachgerechnet.**
1. **Erster Fehler.** Nach §5.1 kann `u(h)` nicht auf ganz `H` verschwinden. Somit gibt es unabhängige `D, E ∈ P₁` mit `D U_F + E f = 0`, also `D 𝓕_U + E 𝓕_f = L Q` (`E(P₀) = 0`). Im Sonderfall `L ∈ ⟨D, E⟩` entsteht `U_F = E h₁, f = D h₁` mit binärem `E` und `h₁ ∈ H` getragen auf zwei Punkten `{P₀, Q₂} ⊂ {E = 0}` (`D(Q₂) = 0`); sonst gilt `L ∉ ⟨D, E⟩` und `Q(p_{DE}) = 0`.
2. **Momentenfilter (`q_Ω = 1`).** Hier ist `dim K = 3`, aber `P₁ U ⊆ C ∩ F^Ω` zwingt alle `a_k F` gegen `U`, sodass `a₀ F, a₁ F, a₂ F` nicht ganz `K` aufspannen (`U ∩ Z = 0`). Also gilt wieder **`rk_F(X) ≤ 2`** auf `supp(F)`. Nach Abschnitt 2 besteht **`supp(F)` aus 4, 5 oder 6 verschiedenen geordneten Rahmen auf einer einzigen binären Fano-Geraden `L₀`**, mit `|L₀ ∩ Ω| ≤ rk(Z|_{L₀}) + dim K ≤ 5 + 3 = 8`.

**Abbruchstelle.** Gegenüber E₁₁ fehlt die lineare `H`-Relation `R`, die `U_F` festlegte; deshalb erzwingt `D 𝓕_U + E 𝓕_f = L Q` keine binären Drei-Formen auf `Y`.

### 5.4 `(12, 23), u = 2`

**Übernommen (Dot §5):** Punktweiser binärer Zerfall `∑_P dim W_P = 21`, `H ≠ 𝒟_F` (also `dim 𝒟 ≥ 5`), höchstens eine isolierte binäre Rechtsform `j`.

**Hergeleitet:** **`dim 𝒟 = 5` exakt.** Für jedes nichtnullige `[T] ∈ 𝒟_F / H` hat `a × T(q) ∈ U³` wegen fehlendem Annullator in `S` einen eindeutigen Annullatorpunkt `d ∈ ℙ²(F̄)`. In Koordinaten mit `d = (0,0,1)` und Formen `X, Y` durch `d` liegt `(j₂, j₁, 0)` in `T = (a × H³) ⊕ F t_Q`:
- **Fall A (`t_Q`-Anteil null):** Da `H` keine lineare Relation hat, folgt `j₁ = X h, j₂ = Y h`, also `j = a h + d f` mit `f ≠ 0` isoliert bei `P = d`; `d` ist einer der **7 binären Fano-Punkte**.
- **Fall B (`t_Q`-Anteil nichtnull):** Nach Abziehen von `a × H³` verschwindet die dritte Komponente von `t_Q`, also **`Q(d) = 0`**. Da `Q` keinen linearen Faktor hat und kein skalares Vielfaches einer irreduziblen Quadrik ist (eine solche verschwände auf keinen 3+ Punkten wie bei `Q` bzw. lieferte ein `h_v ∈ H` ohne `Ω`-Träger), hat `Q` nach Bézout **höchstens 4 gemeinsame Nullstellen** in `ℙ²(F̄)`.

Da nur endlich viele `d` (höchstens `7 + 4 = 11`) zulässig sind, zwingt Dots Eigenrichtungsargument (Dot §4, da `S` keinen linearen Annullator hat) `dim(𝒟_F / H) = 1`, also **`dim 𝒟 = 5`**. Im Fall A gilt zudem `𝒟 = H ⊕ F T_j` (`T_j(w) = j(w) P`), und der 3-dim binäre Relationsraum `R_𝒟 ⊂ (F₂³)* ⊗ 𝒟` der 15 Koordinatenformen auf `W` (`dim W = 12`) enthält `X T_j` und `Y T_j`; die dritte Basisrelation `r₃ = ∑_{k=1}⁴ L_k B_k + Z T_j` erzwingt `j = A_f h` mit einem (bis auf einen gemeinsamen Skalar) **binären** `A_f` (was mit dem Fano-Budget `∑ dim D_Q = 21` verträglich bleibt: `rk A_f = 3` mit `A_Q = D_Q + F₀` oder `rk A_f = 2` mit binärem Nullpunkt `C ≠ P`).

**Abbruchstelle.** Für eine einzelne isolierte binäre Form (Fall A) überleben im Quotienten die 21 Musterebenen aus Dot §4; anders als bei `(11, 21), u = 2` mit `j ∈ HP₁` fehlt hier die Relation `R = (X, Y, 0, 0)`, um Astras §5.1-Projektion auf fünf rechte Koordinaten zu bilden. Im Fall B (`Q(d) = 0`) liefert `dim 𝒟 = 5` noch keinen analogen binären Formschluss.

## 6. Programm und Lauf

- Skript: [erkundung/a10-a12/antigravity-c12-reste/c12_reste_check.py](antigravity-c12-reste/c12_reste_check.py) (Python 3.10+, nur Standardbibliothek).
- Lauflog: [erkundung/a10-a12/antigravity-c12-reste/run.log](antigravity-c12-reste/run.log) (Exit 0, Laufzeit ca. 8 s, `ALL CHECKS PASSED.`).
- Gescheiterter Ansatz: [versuche/V-C12-reste-gleichung-mod-d.md](../../versuche/V-C12-reste-gleichung-mod-d.md).
- Alle Aussagen dieses Berichts sind ungeprüft (kein Status).
