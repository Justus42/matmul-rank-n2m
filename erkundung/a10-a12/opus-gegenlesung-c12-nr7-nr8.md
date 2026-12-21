Außerhalb der Stufen, ungeprüft, kein Status.

# opus-gegenlesung-c12-nr7-nr8 · Gegenlesung der Helium-Berichte zu C₁₂ Nr. 7 und Nr. 8

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-gegenlesung-c12-nr7-nr8.md](auftrag-opus-gegenlesung-c12-nr7-nr8.md) (Auftragsnummer `opus-gegenlesung-c12-nr7-nr8`). **Lesestand:** `8965b9260fedcdda12173957ae00238bba3a2c16`. Mit diesem Commit kam der Auftrag in die Historie, auf `main` über den Merge `a073f95`. **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen, kein Lean, sieben Rechenblöcke (jeder unter fünf Minuten).

**Gegenstand.** Bericht 1 ist [`antigravity-c12-nr7-nr8.md`](antigravity-c12-nr7-nr8.md) mit [`verify_nr8.py`](antigravity-c12-nr7-nr8/verify_nr8.py) und [`verify_nr7_r3.py`](antigravity-c12-nr7-nr8/verify_nr7_r3.py). Bericht 2 ist [`antigravity-c12-nr7-unterfaelle.md`](antigravity-c12-nr7-unterfaelle.md) mit [`verify_reductions.py`](antigravity-c12-nr7-unterfaelle/verify_reductions.py), [`check_ii.cpp`](antigravity-c12-nr7-unterfaelle/check_ii.cpp) und [`check_iii.cpp`](antigravity-c12-nr7-unterfaelle/check_iii.cpp). Die Übernahmen habe ich an [`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md), [`codex-astra-c12-rest3.md`](codex-astra-c12-rest3.md), [`chatgpt-c12-gemeinsamer-lift.md`](chatgpt-c12-gemeinsamer-lift.md) und [`V-C12-nr7-rang3-h0-t5.md`](../../versuche/V-C12-nr7-rang3-h0-t5.md) nachgeschlagen. Deren eigene Herleitungen habe ich nicht geprüft.

**Gegenprüfer** unter [`opus-gegenlesung-c12-nr7-nr8/`](opus-gegenlesung-c12-nr7-nr8/):
- [`gegenpruefer.py`](opus-gegenlesung-c12-nr7-nr8/gegenpruefer.py) → [`gegenpruefer.txt`](opus-gegenlesung-c12-nr7-nr8/gegenpruefer.txt). Neu geschrieben, ohne Code der Helium-Programme. Für jeden Trägerrahmen wertet er `U_F = R(a^[2]) · h` **direkt** aus, ohne die Determinantenabkürzung. Dann verlangt er ein gemeinsames `κ` mit `U_F = κ E(a) j₀(q)`.
- [`check_ii_exact.cpp`](opus-gegenlesung-c12-nr7-nr8/check_ii_exact.cpp) und [`check_ii_single6.cpp`](opus-gegenlesung-c12-nr7-nr8/check_ii_single6.cpp): abgewandelte Kopien von `check_ii.cpp` mit exakter Rahmenbedingung (Kopfkommentar nennt die Änderungen). Ausgaben in `check_ii_exact*.txt` und `check_ii_single6*.txt`. Das unveränderte `check_ii.cpp` reproduziert `check_ii.txt` zeichengleich.

---

# Teil 1: Urteil

## Kurzfassung

| Gegenstand | Urteil |
|---|---|
| Bericht 1, Nr. 8 | **trägt mit Präzisierung.** Die Kette §1.2–§1.3 ist algebraisch richtig, und der Gegenprüfer bestätigt den Endausschluss auf anderem Weg. Offen ist ein Eindeutigkeitsschritt (§1.2.1 und §1.2.4), der nicht aus K35a folgt (siehe A1). |
| Bericht 1, Nr. 7 Unterfall I | **trägt**, unter demselben Vorbehalt A1. |
| Bericht 1, Nr. 7 Unterfall II, Rahmenzählung | **falsch beschriftet, mit Folgen.** `κ = 1 + ζ` stimmt. Von den „10 Farbe-2-Rahmen (`r₄ = s + t`)“ haben aber nur **4** `r₄(A) = s + t`. **4** haben `r₄(A) = s`, **2** haben `r₄(A) = t`. |
| Bericht 2, Lemma `E ∩ E′ = Q₂` | **trägt** (kurze Präzisierung in B1). |
| Bericht 2, Reduktion Unterfall III auf `R′ = ((c_λ+ζ)s′, (c_λ+ζ)β + E′)` | **trägt.** |
| Bericht 2, `E′(A_t)` auf dem Träger in III (§2.1.3) | **falsch für `c_λ = 1`.** Zwei Farbe-1-Rahmen mit `E′(A) = s + t` erfüllen die exakte Relation und fehlen. |
| Bericht 2, Reduktion IIb (`c_t = d_t = 1`) | **Lücke.** Sie stützt sich auf die falsche Beschriftung oben. |
| `check_ii.cpp`: Ausschluss `IIa-1`/`IIa-2` TRIPLE | **falsch.** Mit den exakten Rahmen überleben beide Modelle im selben `W₀`-Lift, je 654 Blätter mit `dim = 20`. |
| `check_ii.cpp`: SINGLE-Ausschlüsse | **tragen innerhalb des `W₀`-Modells**, auch mit exakten Rahmen und allen sechs Signaturgleichungen. Das Modell selbst hat ungeklärte Filter (B4). |
| `check_iii.cpp`: Läufe mit `c_λ = 1` | **tragen nicht** (unvollständige Farbe-1-Rahmen). |
| Die zwei „offenen“ Modelle (IIb TRIPLE, III TRIPLE `c_λ = 0`) | Ihre Zeugen verletzen je eine notwendige Bedingung, die Helium nicht prüft (A3, A4). Offen bleiben stattdessen **`IIa-1` und `IIa-2` TRIPLE**. |

Unter den Eingängen, vorbehaltlich A1 und der Filter in B4, sieht der Rest von Nr. 7 Rang 3 damit anders aus, als Bericht 2 ihn angibt. Unterfall III fällt nach meinen Rechnungen ganz, IIb fällt, `IIa-1`/`IIa-2` TRIPLE bleiben offen. Das ist **vermutet**: Es beruht auf meinen eigenen Rechnungen (A3, A4), nicht auf einer Prüfung.

## A. Bericht 1 (`antigravity-c12-nr7-nr8.md`)

**§0, Übernahmen.** Sie stimmen mit `chatgpt-c12-restfaelle.md` überein:
- §3: `J = HP₁ ⊕ Kg`, `Dg = U_F`, `f = D′g`, `g` binär mit genau zwei Y-Stützpunkten, nicht quadratisches `u₀`, beide Farbreihenfolgen auf `supp(U)`.
- §2, Rang 3: zwei Ausnahmen, `Q₄ ∝ (X+Y)(X+Y+Z)`, `E` eine dieser Formen, `U_F ∝ Ej`, `j` binär auf zwei Punkten, `U_F = E′k` mit nicht als binär gezeigtem `k`.

Dass keine Ausnahme auf `E′ = 0` liegt, steht dort nicht wörtlich. Es folgt aus `Q₄ = EE′` und `Q₄(e₁) = Q₄(e₂) ≠ 0`. **trägt.**

**§1.1, Normierung und `g₀` auf Y.** **trägt.** Das Verschwinden auf guten Paaren am Punkt `P₀` benutzt `b₀ f_Y ∈ S_Y`. Das gilt für `ℒ`, steht aber nicht unter den Übernahmen; zu ergänzen.

**A1. §1.2.1 und §1.2.4, Eindeutigkeit von `u(h)` und `φ`. Lücke.** Der Text folgert aus K35a, dass jedes `u ∈ ℒ³` mit `a · u = 0` ein Vielfaches von `(X₁, X₀, 0) g₀` ist. Schreibt man `u_i = m_i(a) g₀` mit `m_i ∈ ⟨X₀, X₁⟩_K`, so heißt `a · u = 0` genau: `q(a) g₀ = 0` für die Quadrik `q = Σ X_i m_i`. Diese Quadrik liegt im fünfdimensionalen Raum `⟨X₀², X₀X₁, X₁², X₀X₂, X₁X₂⟩`, und die gewünschte Lösung ist `q = 0`. K35a verbietet nur **lineare** Annullatoren eines Vektors aus `J`.
- Der Y-Punkt `P₀` erzwingt den Koeffizienten von `X₁²` gleich null.
- Der Fall `q = X₀ ℓ` scheitert, weil `U_F = X₀ g₀` keinen linearen Annullator hat.
- Der Fall `q = X₀ ℓ + μ X₁X₂` mit `μ ≠ 0` ist nicht ausgeschlossen. Dazu braucht man, dass die Punkte `a_t`, `t ∈ supp(g₀) ∩ Ω`, zusammen mit `P₀` und `Q₁` auf keinem solchen Kegelschnitt liegen.

Davon hängen ab: `dim H₀ = 3` (gestützt auch durch die Übernahme aus Dot, singuläre Projektion §4), der Faktor `φ`, die Identität `s (A × T₅(Q)) = t V₀` und damit jede Rahmenrechnung beider Berichte. Alle Programme setzen diese Identität voraus und prüfen sie nicht.

**§1.2.2–§1.2.5.** **trägt.** Die Rechnungen habe ich einzeln nachvollzogen:
- `H₀ = ker Λ`, neun unabhängige Formen, `h_{j,t} ∈ F₂`;
- `T₄ ∈ 𝒟_rel`, `dim 𝒟_rel = 5`;
- Kürzen und Homogenisieren mit `gcd(m, x₂) = 1`, also `m ∈ {s, t}`;
- `T_{h₄} = T₅ + ζT₄ + Σ μ_j T_j` aus `φ(h₄) = 0`.

**§1.3.1–§1.3.3.** **trägt.**
- 13 Formen in einem 12-dimensionalen Raum geben eine Relation mit `α ≠ 0`.
- `g₀ ∉ HP₁` und `ζ` transzendent erzwingen `α₂ = c_g = 0`.
- Die Frobenius-Kürzung `r₄ r_j(X^[2]) + r₄² r_j = s_j r₄ (s_j + r₄)` habe ich von Hand nachgerechnet; `μ_j` fällt heraus.
- Aus `r₄(a_t) = 0` folgt `U_F(t) = (R(a_t)·h_t)² = 0`.

**§1.3.4.** **trägt.** In allen drei Fällen von `r₄` stimmen die Rechnungen: Teilbarkeit `s | X₁(A)` auf Farbe 1, die dritte Komponente des Kreuzprodukts, der `t`-Koeffizient gleich `c_t`.

**`verify_nr8.py`.** Das Programm prüft, was der Text sagt. Der Modellraum ist vollständig: 42 geordnete Rahmen, alle 64 Werte von `T₅(Q)`, alle Summen `S = Σ s_j h_j`. Kleinigkeit: Die Frobenius-Identität wird nur auf einer Stichprobe getestet (`% 13`), sie ist aber termweise trivial. **Gegenprüfer Teil A** schließt Nr. 8 auf anderem Weg aus: Er wertet `U_F` direkt aus und sucht ein gemeinsames `κ`. Für keines der drei `r₄` gibt es ein gemeinsames `κ` für beide Farben. **Gesamturteil Nr. 8: trägt mit Präzisierung (A1).**

**§2.1–§2.2, Nr. 7.**
- Fallzerlegung I/II/III: vollständig und disjunkt. Ein zweiter Relationsvektor mit `α · Q₁ = 0` oder `γ = 0` fällt in Unterfall I. **trägt.**
- **Unterfall I** benutzt dieselben Gleichungen wie Nr. 8 (`f = Y₁ j₀`, `α₂ = 0`). Er ist vom Gegenprüfer Teil A mit abgedeckt. **trägt (unter A1).**
- **A2. Unterfall II, Punkt 1. falsch beschriftet.** `κ = 1 + ζ` ist der einzige gemeinsame Wert; Gegenprüfer Teil B bestätigt das unabhängig. Aus `κ = 1 + ζ` folgt aber nur `r₄(A_t) = c_t s + d_t t`, nicht `r₄(A_t) = s + t`. `verify_nr7_r3.py` zählt die Rahmen mit Verhältnis 1 und schreibt sie unter „`r₄ = s + t`“. Tatsächlich liegen die 10 Farbe-2-Rahmen so: 4 mit `s + t`, 4 mit `s`, 2 mit `t` (Gegenprüfer Teil B und D). Die Farbe-1-Rahmen haben wirklich `r₄ = s + t`.
- Punkt 3 (binäres `k₀` bei `P₀ ∈ {E′ = 0}`) setzt `E′(A) k₀(Q) = st` an. Erzwungen ist nur „dieselbe binäre Quadrik `F` auf allen Trägerrahmen“. Das ist durch das Lemma aus Bericht 2 gegenstandslos.
- **Unterfall III** (§2.2): nur lokale Verträglichkeit, wie angegeben. **trägt.**

## B. Bericht 2 (`antigravity-c12-nr7-unterfaelle.md`)

**B1. Lemma `E ∩ E′ = Q₂`. trägt.** Ich habe es nachvollzogen:
1. `Q = cQ_F + EL + B′R` stammt aus chatgpt §2 Rang 3. Basiswechsel auf `H` ändert die Kontraktion mit `f ∈ F₀` nicht. `f · Q_F = (f · R′)(X^[2]) = 0`, denn `Q_F` ist `K`-linear in `R`.
2. Also `Q₄ ∝ f · Q = E (f · L′)`, und `Q₄ = cEE′` mit `c ≠ 0` gibt `f · L′ = cE′` (Faktorisierung im Polynomring).
3. `Q₂` ist keine Ausnahme und trägt kein Defektatom, also `span{h_t : t ∈ Y_{Q₂}} = R′(Q₂)^⊥`. Da `j₀` auf `Y_{Q₂}` verschwindet, folgt `L′(Q₂) ∈ K R′(Q₂)` und damit `E′(Q₂) = 0`.

Präzisierung: Der Schritt braucht `R′(Q₂) ≠ 0`, das aus `rk R = 3` folgt. Ob die Symmetrie `M` exakt ist, muss man nachrechnen: Sie ersetzt `f` durch `f + U_F` und damit `V₀`, also auch die Normierung von `T₅`. Als Symmetrie der Modelle ist sie plausibel, im Text aber nicht durchgerechnet.

**B2. §1.1, Unterfall II.**
- IIa-Normalformen: Die Orbitzählung in `verify_reductions.py` habe ich nicht unabhängig wiederholt. **trägt mit Präzisierung.** Der Text bleibt beim dritten Nullpunkt von `p` knapp.
- IIb: Bei `rk(p|_{E′}) = 2` gilt automatisch `s|_{E′} = c · p|_{E′}` mit konstantem `c ∈ F₂` (Linearität auf drei Punkten). Den Fall `c = 0` verwirft der Text mit „`c_t = 1` auf `supp(U)`“. Das stützt sich auf die falsche Annahme `r₄(A) = s + t` (A2). **Lücke.** Er fällt aber unter A4: Auch für `c = 0` ist `k` binär.

**B3. §2.1, Unterfall III, Reduktion.** **trägt.** Ich habe nachgerechnet:
- Zwei Relationen: 13 binäre Formen in `(HP₁) ∩ W*`, `F₂`-Dimension höchstens 11, bei 10 unabhängigen.
- Normierung auf `(α·Q₁, c_g) = (1, 0)` und `(0, 1)`.
- Elimination ergibt `R′ = (s + ζs′, α + ζβ)` und `L′ = (s′, β)`.
- `r_E = 0, 1` fallen.
- Bei `r_E = 2` ist `R′ − λL′ = E′v`. Auswerten an `Q₁` gibt `v₄ = 1`, `λ = c_λ + ζ`, `α = E′ + c_λβ`, `v` binär.
- `f₄ = c_λ + ζ`, und `rk s′ = 3`.

§2.1.3 ist **falsch für `c_λ = 1`**. Die exakte Rahmenrelation `E′ · T₅(Q) = c_λ j₀(Q)` lässt auf Farbe 1 auch zwei Rahmen mit `E′(A) = s + t` zu (Gegenprüfer Teil D). Der Text und `check_iii.cpp` (Zeile 363) lassen nur `E′(A) = t` zu. Für `c_λ = 0` stimmt die Aussage.

**B4. Die `W₀`-Programme: Prüfen sie das Behauptete, und sind die Modellräume vollständig?** Für einen Ausschluss muss jeder Filter eine **notwendige** Bedingung sein. Zu streng sind:
1. **Trägerrahmen in `check_ii.cpp`** (`y0p == PT && r4p ∉ {0, s+t}` bzw. `epp != PST`). Damit fallen pro `r₄` sechs zulässige Farbe-2-Rahmen weg. **falsch.** Mit der exakten Bedingung `r₄(A) = (c_t, d_t)` je `T₅`-Lösung (`check_ii_exact.cpp`) ergibt sich:
   - `IIa-1` TRIPLE: 27313 Blätter, **654** Überlebende, `min_dim = 20`;
   - `IIa-2` TRIPLE: ebenso **654**;
   - `IIb` TRIPLE: **77364** Überlebende.

   Die SINGLE-Ausschlüsse bleiben (`check_ii_single6.cpp`: alle sechs Gleichungen `fs | ft | fs+ft = 0 | u`, alle drei Modelle, `surv_all = 0`).
2. **Trägerrahmen in `check_iii.cpp` für `c_λ = 1`**, siehe B3. **falsch.** Die Läufe mit `c_λ = 1` tragen nicht.
3. **Im Text nicht hergeleitete Filter. Lücke.** Ich habe sie weder bestätigen noch entkräften können:
   - die Punktschranke `Σ_c dim Λ′_{P,c} ≤ dim D_P^bin + 1` an **jedem** Punkt;
   - `|I ∩ E′| ≤ 2`;
   - die Schranke `dim im Σ₅ ≤ dim(S/B) = 2` (SINGLE).

   Hinzu kommt: Inaktive Produkte werden in `can_assign_I` fest an `a, b, a+b` gebucht. Die gemeinsame Verschiebung um einen Vektor in `⋂_{P≠a} Λ_{P,c}` erlaubt das Programm nur für aktive Zeilen (`solve_shifts`). Ob das je etwas ändert, habe ich nicht geprüft.
4. Die Brent-Bedingung (Rang 12 in `(A ⊗ W₀)/(B_max + def)`) und `rk Z₄ = 12` sind Abschwächungen notwendiger Bedingungen. **trägt.** Das Argument „`deg det ≤ 12 < 31`“ stimmt, weil `make_z4_row` mit dem Nenner `h4d` multipliziert, sodass alle Einträge Grad höchstens 1 haben. Eine Gegenprobe mit bruchfreiem Rang ist eingebaut.
5. `verify_reductions.py` habe ich nur stichprobenhaft gelesen. Seine Aussage zu den `h₄′`-Werten in III gilt für die bereits gefilterten Rahmen und übernimmt den Fehler aus B3.

**A3. Der `κ`-Test erledigt Unterfall III fast ganz (Gegenprüfer Teil C).** In III gilt:
- `E′(a) h₄′ = (c_λ + ζ) j₀` und `β(a) h₄′ = Σ s′_j h_j + j₀`;
- daraus `U_F = u (β h₄′ + j₀)² + (u β² + E′²) h₄′` mit `u = c_λ + ζ`. Dabei ist `h_{j,t} ∈ F₂`, also `Σ s′_j² h_j = (Σ s′_j h_j)²`.

Verlangt man ein gemeinsames `κ` mit `U_F = κ E(a) j₀` auf Farbe 1 und Farbe 2, so gibt es **keines** für `c_λ = 0` (alle drei `β`) und keines für `c_λ = 1, β = Y₀`. Für `c_λ = 1, β ∈ {Y₁, Y₀+Y₁}` ist `κ = 1 + ζ`, und auf **allen** Trägerrahmen gilt `E′(A) = s + t`. Der Zeuge der Dimension 20 für III TRIPLE (`c_λ = 0`) verletzt also schon diese Bedingung.

**A4. Projektion auf `(E′, k₀)`.** Hier überträgt man das Argument aus chatgpt §3 („beide Farbreihenfolgen“) auf das zweite Faktorpaar.
- In Unterfall III gilt `k ∝ E(a) h₄′`, und `E(a) h₄′` ist die binäre Rechtsform `t₀ = T_{5,0}`. Denn `T₄ = e₂ ⊗ j₀` hat keine `Y₀`-Komponente.
- In IIb gilt mit `s|_{E′} = c · p|_{E′}`: `(ζ + c) j₀ = E′(h̃ + Σ w_j h_j)`. Also ist `k` binär, `k₀ = T_{5,0} + Σ w_j T_{j,0}`.

Ist `k` binär, so gilt nach Kontraktion des Tensors mit der Außenform `E′` und der Rechtsform `k₀`: `Σ_t ψ(γ_t) E′(A_t) ⊗ k₀(Q_t)` ist invertierbar (`2×2`). Nur Trägerrahmen tragen bei, und dort ist `E′(A) k₀(Q)` dieselbe binäre Quadrik. Daraus folgt:
- **III, `c_λ = 1`, `β ∈ {Y₁, Y₀+Y₁}`:** Überall ist `E′(A) = s + t`. Es gibt also nur einen Rang-eins-Typ, Widerspruch. Zusammen mit A3 **fällt Unterfall III ganz**.
- **IIb:** `E′(A) k₀(Q) = t(s+t)`. Beide Reihenfolgen müssen vorkommen, also muss mindestens ein Trägerrahmen `E′(A) = t` haben. Der Zeuge aus `check_ii.txt` hat nur Rahmen mit `E′(A) = s + t` und verletzt das. Mit dieser Bedingung (`./check_ii_exact proj`) hat IIb SINGLE und TRIPLE **0 Blätter**.
- **IIa:** Hier ist `k₀ = T_{1,0}` und `E′(A) = ` die zu `E(A)` komplementäre Farbe. Beide Reihenfolgen kommen automatisch vor, es gibt keinen neuen Filter. `IIa-1`/`IIa-2` TRIPLE überleben auch mit dieser Bedingung (`check_ii_exact_proj.txt`).

A3 und A4 sind meine eigenen Schlüsse und **vermutet**. Sie setzen A1 und die Identität `s (A × T₅(Q)) = t V₀` voraus.

---

# Teil 2: Was sich ergibt (vermutet)

1. **Zwei billige globale Filter fehlen in jedem Lift.**
   - Der **`κ`-Test**: `U_F` direkt aus `R′(a^[2]) · h` auf jedem Trägerrahmen auswerten, mit einem gemeinsamen `κ`.
   - Der **Projektionstest**: Für jede binäre Außenform `L` und jede binäre Rechtsform `r` muss der Spann der Rang-eins-Matrizen `L(A_t) ⊗ r(Q_t)` über alle Produkte eine invertierbare Matrix enthalten.

   Beide sind notwendig und brauchen keine Pfadtheorie. Sie entscheiden die zwei Modelle, für die Bericht 2 einen Zeugen der Dimension 20 angibt. Der III-Zeuge verletzt den `κ`-Test, der IIb-Zeuge den Projektionstest für `(E′, k₀)`. In den Lift eingebaut, gerade auch mit allen Paaren `(L, r)` aus `W₀*`, ersetzen sie vielleicht einen Teil der ungeklärten Filter aus B4.3.
2. **Der eigentliche Rest sind `IIa-1` und `IIa-2` TRIPLE**, mit exakten Rahmen einschließlich `r₄(A) ∈ {s, t}` auf Farbe 2. Entscheiden würden:
   - der volle zwölfdimensionale Lift mit `g` bzw. `w₀`;
   - die ausdrückliche Verträglichkeit der drei Dreierprodukte bei `P₀` (`Q_c = Q₃ + ℓ R`, `T₅(R) ∈ F₂ P₀`);
   - der Projektionstest für weitere Paare, etwa `(Y₂, j₀)` oder `(r₄, T_{j,0})`.

   Vorher sollte man die IIa-Normalformen (`p = (E′, 0, 0)`, `s = (0, Y₀, Y₁)`) unabhängig nachrechnen, denn jetzt hängt der Rest an ihnen.
3. **Lücke A1 zuerst schließen.** Gesucht ist: Keine Quadrik `q = X₀ℓ + μX₁X₂` mit `μ ≠ 0` annulliert `g₀` (bzw. `j₀`). Ein möglicher Weg ist der Projektionstest mit `(X₂, g₀)`. Gilt `q g₀ = 0`, so zwingt das die Trägerrahmen auf einen Kegelschnitt durch `P₀` und `Q₁`. Das lässt sich gegen die endliche Liste der Farbrahmen (je zwölf) aufzählen. Ohne diesen Schritt stehen alle Rahmenrechnungen beider Berichte und dieses Berichts unter Vorbehalt.

---

## Programme

Python 3 (Standardbibliothek) und g++ (C++17), im Verzeichnis [`opus-gegenlesung-c12-nr7-nr8/`](opus-gegenlesung-c12-nr7-nr8/):

```bash
python3 -I gegenpruefer.py
```

```bash
g++ -O2 -std=c++17 -o check_ii_exact check_ii_exact.cpp && ./check_ii_exact && ./check_ii_exact proj
```

```bash
g++ -O2 -std=c++17 -o check_ii_single6 check_ii_single6.cpp && ./check_ii_single6 && ./check_ii_single6 proj
```

Laufzeit: `check_ii_exact` etwa zweieinhalb Minuten für beide Varianten, die anderen Programme Sekunden.
