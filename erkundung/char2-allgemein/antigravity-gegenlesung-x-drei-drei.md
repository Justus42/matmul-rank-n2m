Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Satz, Teil III

**Auftrag:** `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-x-drei-drei.md` (`antigravity-gegenlesung-x-drei-drei`).
**Gegenstand:** `erkundung/char2-allgemein/chatgpt-f2-x-drei-drei.md` samt Prüferordner `erkundung/char2-allgemein/chatgpt-f2-x-drei-drei/` (`check.py`, `run.sh`, `ref/check.txt`, `ref/sources.txt`).
**Lesestand:** `main` bei `7357a99` (Merge #2193).
**Eingänge zum Nachschlagen:**
- Teil I: `chatgpt-f2-x-drei-satz.md` und `antigravity-gegenlesung-x-drei.md`;
- Teil II: `chatgpt-f2-x-drei-zwei.md` und `antigravity-gegenlesung-x-drei-zwei.md` (Merge #2191);
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §3.4.

**Kennzeichnung:** **[H]** selbst Schritt für Schritt nachvollzogen, **[N]** mit eigenem Aufruf nachgerechnet, **[Ü]** aus den oben genannten Quellen übernommen.
**Statuswörter:** Es werden ausschließlich die zugelassenen Statuswörter (`vermutet`, `behauptet`, `geprüft`, `widerlegt`, `aufgegeben`) verwendet. In Teil 2 steht ausschließlich Vermutetes.

---

## Kurzübersicht

| Punkt | Abschnitt | Urteil | Kernbemerkung |
|---|---|---|---|
| (a) | §1: Übernahmen, Basispräzisierung, `(Kt)`, `(SKl)`, `(L-SKl)`, `(NP)`, `Σ U_c = S ⊗ N` | trägt mit Präzisierung | Alle Aussagen und Formeln stimmen; kurze Klärungen zu `dim T ≥ 1` in `(Kt)` und zur Identifikation `Λ²A ≅ A*` bei `Σ U_c = S ⊗ N` |
| (b) | §2: Satz N2R, `(N1)`–`(N4)`, `(Per)`, Dreierverbrauch (§2.3) | trägt | Vollständig schlüssig; die kanonische Siebenpunkt-Kodierung, die Zweierperiode und beide Fälle des Dreierverbrauchs greifen ohne Lücke |
| (c) | §2.4: α-Nullpreis `(ZK)` | trägt mit Präzisierung | Schranke `≤ 0, 1, 2` für `a_K = 0, 1, 2` stimmt; im Beweis ergänzen, dass ein 2-dimensionaler `D_a^K` höchstens `2^{2−1} = 2` ungerade Vektoren enthält |
| (d) | §3: Direktheitsregel und Tafel `b_K = 4, 5` | trägt | Direktheitsregel trägt ohne Kernbeschränkung; der Kurzschluss für `β_b = 9` und alle fünf Zeilen (`≤ 16 < 17`) stimmen |
| (e) | §4.1–§4.3: innerer Zyklus, `(Jout)`, beide Folgerungen, vier Randzeilen | trägt | Alle vier verbleibenden kleinen Mischränder bleiben `≤ 16` bzw. `≤ 15`; Zyklus und Translationsvergleich stimmen exakt |
| (f) | §5.1–§5.3: lokale `Y`-Dimension, Affinlemma `ℓ_c ≥ 2`, singleton-Fall | trägt | Paarbasis-Spaltung direkter Punktgruppen, alle drei Affinrangtypen und der Ausschluss für `m = 13, 14, 15` stimmen |
| (g) | §6.1–§6.3: Verdrehung, `h = 5`, reine Relation `α = 0` und `α ≠ 0` | trägt | Alle Teilfälle einschließlich Erzeugung von `B_c^K` durch einfache `K`-Pfade und N2R-Anwendung bei singleton-`c` stimmen |
| (h) | §6.4: m14-Zeile `(10, 8, 7)`, `i + o = β + 1`, Tafel | trägt mit Präzisierung | Herleitung und Tafel (`15, 14 < 16`) stimmen; kurz erwähnen, dass `k_* ∉ im(J)` wegen `ℰ(w_s) = s ⊗ α ≠ 0` |
| (i) | §7: Gesamtschluss, Rest 1, Abhängigkeit von der Paarbasis | trägt mit Präzisierung | Rest 1 folgt aus I, II und III (Teil II liegt am Lesestand inzwischen gegengelesen in #2191 vor); Paarbasis-Abhängigkeit sauber getrennt |
| (j) | Prüferordner `run.sh`, Referenzvergleich, drei Gegenproben | trägt | Rückgabecode `0`, Laufzeit `4,74 s`, bytegleich zu `ref/check.txt`; alle drei Gegenproben zeigen genau das im Bericht Angegebene |

---

## Teil 1: Urteil

### (a) §1: Übernahmen aus Teil I und II, Basispräzisierung KG Teil a, `(Kt)`, `(SKl)`, `(L-SKl)`, `(NP)`, `Σ U_c = S ⊗ N` ohne Direktheit

**Urteil: trägt mit Präzisierung.**

- **[Ü]/[H] Übernahmen aus Teil I und II (Zeilen 27–43):** Grundraum (`A = 𝔽₂³`, `X = 𝔽₂^m`, `dim V = 2m − 1`, `g = 0`, `B^E = ⊕_c B_c`, `β = 2m − 1 − π′`, `θ = 1`, `|Ω| = m + 2`, `a_Y = 2π′ − 1`, `2 ≤ π′ ≤ 5`), Paritätsabbildung `τ_c` mit `Σ τ_c = 0`, Keilform `p ∧ ℰ(x) = ε_c σ τ_c(p ⊗ x)` mit paarweise verschiedenen `ε_c` (`ε_0 + ε_1 + ε_2 = 0`), sowie `ℰ(X) = A ⊗ N` mit `3h = m − dim K` und den drei Auswertungsfällen stimmen mit `antigravity-gegenlesung-x-drei.md` (Teile a, c) und Teil II überein. Bei `σ = 0` greift X3 (5) tatsächlich ohne zweite aktive Stelle, weil für jede Ebene `L` durch `P` (`f(P) = 0`) alle aktiven `Y` unter `Φ` und `Ψ` verschwinden (bei `p = 0, q = P` ist `ℰ(x) = ℰ(y) + ℰ(x + y)` parallel zu `P`) und die ausgerichteten `Ω` außerhalb `L` den gesamten Raum `X` aufspannen.
- **[H] Basispräzisierung KG Teil a (Zeile 45):** Die Beschränkung des Satzes auf das Nebentupel `(0, 0, 1)` *in der gewählten Paarbasis* ist sauber formuliert und vermeidet die in Teil I (Präzisierung a.1) angemerkte Lücke. Ein möglicher Wechsel einer allgemeinen Basis mit `(0, 0, 1)` in eine Paarbasis mit `(0, 1, 0)` (nur bei `π′ = 2` als einzelnes Dreierpaket möglich) bleibt ausdrücklich Rest 2 vorbehalten.
- **[H] `(Kt)` (Zeilen 47–49):** Für `1 ≤ dim T ≤ m − 3` liefert `(IH_m)` die kleine Schnittform `f(T) ≤ 2 dim T − 1`; wegen `m ∈ {13, 14, 15}` gilt `m − 3 ≥ 10 ≥ 3`, sodass `Σ_c dim(D_c ∩ (A ⊗ T)) ≤ f(T) + 1 ≤ 2 dim T` für alle `dim T ≤ 3` trägt (für `dim T = 0` trivial `0 ≤ 0`).
- **[H] `(SKl)` und `(L-SKl)` (Zeilen 51–61):** Mit `3w_c + 3t_c − β_c = 2β_c + 3t_c − 3ℓ_c` und `dim(A ⊗ W_c + L ⊗ Ŵ_c) = 3w_c + 2t_c` stimmen beide Schranken exakt; Gleichheit in der letzten Ungleichung von `(L-SKl)` erzwingt `dim(B^E ∩ (A ⊗ W_c + L ⊗ Ŵ_c)) = β_c`, also insbesondere `B^E ∩ (A ⊗ W_c) = B_c`. Die sichtbaren Zahlen `s_c^vis = m + 2` für `π′ = 2` (auch bei drei gleichen `Y`-Punkten, da zwei sichtbare `Y` weiter `D` aufspannen) und `(18, 17, 17)` für `π′ = 3, m = 15` (`3 · 15 − 26 = 19`, minus `a_Y = (1, 2, 2)`) stimmen.
- **[H] `(NP)` und `Σ U_c = S ⊗ N` ohne Direktheit (Zeilen 63–74):** Da `U_c = (id ⊗ ℰ)(D_c)` von einfachen Quadraten `p² ⊗ a` erzeugt wird und die sieben `p²` in `S` (`dim S = 6`) die einzige Relation `Σ_{p ≠ 0} p² = 0` besitzen, hat der Kern der Surjektion `⊕_p M_{c,p} ↠ U_c` stets genau die Dimension `j_c = dim ⋂_p M_{c,p}`; damit gilt `u_c = Σ_p dim M_{c,p} − j_c` und `3h ≤ 3j_c + 2 Σ_p (dim M_{c,p} − j_c) = 2u_c − 9j_c`. Die Quotientenschranken `6 + ⌈3(h − 1)/2⌉` (`11` für `h = 4`, `12` für `h = 5`) und `12 + ⌈3(h − 2)/2⌉` (`15` für `h = 4`, `17` für `h = 5`) stimmen. Für `Σ U_c = S ⊗ N` liefert der Normalenspann über `p² + q² + (p + q)² = p ⊗ q + q ⊗ p` zunächst `W ⊗ N ⊆ Σ U_c` (`W` diagonalfrei, `dim W = 3`). Über `S/W ≅ A` (`p² ↦ p`, in Charakteristik `2`) definiert ein Annullator eine lineare Abbildung `T : N → A*` mit `⟨Tα, p⟩ = ⟨Tα, q⟩ = 0` auf jedem `Ω` mit α-Wert `α`, also `Tα` proportional zum Normalenfunktional `n(p, q) ∈ A*`. Ohne Direktheit folgt `T = 0` aus dem vollen Normalenspann.

**Präzisierungen:**
1. In Zeile 47 sollte `(Kt)` kurz für `dim T ≥ 1` gegen `f(T) ≤ 2 dim T − 1` abgegrenzt werden (bei `dim T = 0` gilt `(Kt)` trivialerweise direkt, nicht über `−1`).
2. In Zeile 74 wird `Λ²A` stillschweigend über die Determinante mit `A*` identifiziert, sodass `n(p, q) ∈ A*` und `n ∧ Tα ∈ Λ²A*` gebildet werden. Eine knappe Zeile dazu schließt Verwechslungen mit `n ∈ Λ²A` aus.

---

### (b) §2: Satz N2R — `(N1)`, `(N2)`, `(N3)`, `(Per)`, `(N4)` und Dreierverbrauch (§2.3)

**Urteil: trägt.**

- **[H] `(N1)` und `(N2)` (§2.1, Zeilen 91–106):** Aus `(NP)` bei `h = 4, u_b ≤ 7` folgt `12 ≤ 14 − 9j_b`, also `j_b = 0`. Damit ist `U_b = ⊕_{p ≠ 0} (p² ⊗ M_{b,p})` direkt. Für jedes feste `p ≠ 0` liefert der Rang-Nullitäts-Satz auf `⊕_{q ≠ 0, p} Z_{p,q} → p^⊥ ⊗ M_{b,p}` die Schranke `2 dim M_{b,p} + dim ker`. Die Abbildung `(α_q) ↦ (p² ⊗ Σ α_q, Σ q² ⊗ α_q, Σ (p + q)² ⊗ α_q)` in `(N1)` landet in `ℛ` (Summe ist `Σ n(p, q) ⊗ α_q = 0` unter `Λ²A ≅ W ⊂ S`; jede Komponente liegt in der zugehörigen `U_c`) und ist injektiv (Verschwinden der zweiten Komponente annulliert alle `α_q`, da die sechs `q²` ohne `p` unabhängig sind). Wegen der Direktheit von `U_b` stehen die Bilder `pr_b(ℛ_p) ⊆ p² ⊗ M_{b,p}` über verschiedene `p` direkt in `pr_b(ℛ)`, deren Dimension `d_U − q_b` beträgt (`Q = ker(pr_b|_ℛ) ≅ U_f ∩ U_a`). Summation über alle sieben `p` ergibt exakt `(N2)`: `O ≤ 2u_b + (d_U − q_b) + Σ_p dim(ℛ_p ∩ Q)`.
- **[H] Kanonische Funktion `(N3)` und `(Per)` (§2.2, Zeilen 108–120):** Der Raum `{(z(q))_{q ≠ 0} : Σ_{q ≠ 0} z(q) = 0}` hat Dimension `6 · 4 = 24 = dim(S ⊗ N)`. Ist `Σ_{q ≠ 0} q² ⊗ z(q) = 0`, erzwingt die einzige Fano-Relation aller sieben Quadrate konstante `z(q) = c`, und wegen `7 ≡ 1 (mod 2)` folgt `c = Σ z(q) = 0`. Die Zuordnung `T ↦ z` ist damit bijektiv und linear. Für `0 ≠ T ∈ ℛ_p ∩ Q` ergänzt man die α-Liste aus `(N1)` um `z(0) = z(p) = 0`. Die erste Komponente von `(N1)` liefert `Σ_{q ≠ 0, p} α_q = 0`, also ist `z` die kanonische Funktion von `T`; Umindizierung `r = p + q` in der dritten Komponente ergibt die kanonische Funktion `r ↦ z(r + p)` für denselben Tensor `T`. Eindeutigkeit erzwingt `z(q + p) = z(q)` für alle `q ∈ A` und `z(q) ∈ M_{b,p}`. Der Periodenraum `P(T)` eines `T ≠ 0` ist ein `𝔽₂`-Unterraum von `A` der Dimension `≤ 2`.
- **[H] Zweierperiode `(N4)` (§2.2, Zeilen 122–130):** Hat `T ∈ Q` eine Periodenebene `Π`, so verschwindet `z` auf `Π` und nimmt auf den vier Punkten von `A ∖ Π` einen konstanten Wert `α ≠ 0` an. Im Quotienten `N̄ = N / ⟨α_f⟩` (`dim N̄ = 3`) hat `Ū_f = U_f / (S ⊗ ⟨α_f⟩)` Rang `5` und Normalenspannrang `9`. Aus `(NP)` folgt `9 ≤ 10 − 9j̄_f`, also `j̄_f = 0`, sodass die sieben Punktgruppen `M̄_{f,q}` direkt stehen mit Gesamtdimension `5`. Wäre `ā ≠ 0`, müsste eine Darstellung von `T̄` in `Ū_f` bis auf eine gemeinsame Verschiebung `γ̄ ∈ N̄` den Wert `γ̄` auf den drei Punkten von `Π ∖ {0}` und `ā + γ̄` auf den vier Punkten von `A ∖ Π` haben. Bei `γ̄ = 0` tragen vier Punkte dieselbe Richtung `ā` (Normalenkapazität `≤ 3`, übrige Dimension `1` liefert `≤ 2`, Summe `≤ 5 < 9`); bei `γ̄ = ā` tragen drei Punkte `ā` (Normalenkapazität `≤ 3`, übrige Dimensionen `2` liefern `≤ 4`, Summe `≤ 7 < 9`); bei `γ̄ ∉ {0, ā}` sind alle sieben `M̄_{f,q}` nichtnull (`7 > 5`). Damit `α = α_f`. Für jedes `p`, an dem `T ∈ ℛ_p ∩ Q` liegt, folgt `p ∈ Π` und `α_f ∈ M_{b,p}`, also `p² ⊗ α_f ∈ U_b ∩ U_f ⊆ pr_b(ℛ)`. Die Quadrate verschiedener `p ∈ Π ∖ {0}` sind unabhängig, daher treten höchstens `d_U − q_b` solche `p` auf. Für `q_b = 0, 1` folgt `Σ_p dim(ℛ_p ∩ Q) ≤ q_b` unmittelbar; für `q_b = 2` (dann `d_U = 2`, `d_U − q_b = 0`) fällt jede Periodenfläche weg.
- **[H] Dreierverbrauch (§2.3, Zeilen 132–146):** Bei `q_b = d_U = 2` ohne Periodenflächen kann `Σ_p dim(ℛ_p ∩ Q) > 2` nur eintreten, wenn `T_1, T_2, T_3 = T_1 + T_2` an drei paarweise verschiedenen Punkten `p_1, p_2, p_3` auftreten mit `P(T_i) = ⟨p_i⟩` und `im(z_i) ⊆ M_{b,p_i}` (teilen zwei dasselbe `p`, scheiden andere Punkte wegen eindeutiger Periodengerade aus).
  - *Kollinear (`p_3 = p_1 + p_2`):* Aus `Δ_{p_3}(z_1 + z_2) = 0` folgt `Δ_{p_2} z_1 = Δ_{p_1} z_2 = Δ_{p_1} z_3 =: δ`. Diese Funktion ist invariant unter `p_1, p_2` und nimmt alle Werte in `M_{b,p_1} ∩ M_{b,p_2} ∩ M_{b,p_3}` an. Ein Wert `v ≠ 0` liefert drei unabhängige Quadrate `p_i² ⊗ v` in `U_b` (wegen `j_b = 0`), deren Normalenkapazität `≤ 3` ist; die restlichen `u_b − 3` Dimensionen tragen höchstens `2(u_b − 3) ≤ 8`, zusammen `≤ 11 < 12`. Also `δ ≡ 0`, gegen `dim P(z_1) = 1`.
  - *Nichtkollinear (`p_1, p_2, p_3` Basis von `A`):* `γ := Δ_{p_3} z_1 = Δ_{p_3} z_2` ist invariant unter `p_1, p_2, p_3` (da `Δ_{p_3}² = 0`), also konstant. Mit `z_i(0) = 0` ergeben sich exakt `z_1 = a x_2 + γ x_3`, `z_2 = b x_1 + γ x_3`, `z_3 = b x_1 + a x_2`. Aus `dim P(z_i) = 1` folgt die paarweise Unabhängigkeit von `(a, γ)`, `(b, γ)` und `(a, b)`. Die sechs unabhängigen Punktkomponenten liegen in `⟨p_1^⊥, p_3^⊥⟩ ⊗ a + ⟨p_2^⊥, p_3^⊥⟩ ⊗ b + ⟨p_1^⊥, p_2^⊥⟩ ⊗ γ ⊆ Λ²A ⊗ a + Λ²A ⊗ b + Λ²A ⊗ γ` von Dimension `≤ 9` (unabhängig davon, ob `a, b, γ` zusammen Rang `2` oder `3` haben). Mit `u_b − 6 ≤ 1` folgt Normalenrang `≤ 9 + 2 = 11 < 12`.
- **[N] Gegenkontrolle (Zeile 148):** Die Zahlen `490` (Handprobe: `8³ − (3 · 8 − 2) = 490`), `3752`, `210` (`7 · 6 · 5 = 210`) und `56` (`7 + 7 + 42`) stimmen mit `ref/check.txt` überein.

---

### (c) §2.4: der α-Nullpreis `(ZK)`

**Urteil: trägt mit Präzisierung.**

- **[H] Richtigkeit von `(ZK)` (Zeilen 150–159):** Auf einer festen linken Matrix `(p_a, p_b, p_f)` zwingt `α = 0` alle drei Rechten in `K`. Aus `D_f ∩ (A ⊗ K) = 0` folgt `r_f = 0` und `r_a = r_b = k ∈ K`. Für `k ≠ 0` erzwingen `θ = 1` (`τ_f(0) = 0`) und `f₁ ≤ 1`, dass `p_a ⊗ k` und `p_b ⊗ k` beide ungerade sind. Aus `(Kt)` über `⟨k⟩` (`Σ dim(D_c ∩ (A ⊗ ⟨k⟩)) ≤ 2`) bestimmt ein solches `k` beide Punkte `p_a` und `p_b`, also die ganze linke Matrix, eindeutig. Auf jedem einzelnen Rahmen hat der `α`-Nullraum höchstens Dimension `1`, da ein zweidimensionaler Raum in `D_a ∩ (A ⊗ K)` einen geraden Nichtnullvektor enthielte. Damit sind die Mengen `{p_a ⊗ k : 0 ≠ k ∈ ker(α|_{Ω_{frame}})}` für verschiedene Rahmen paarweise disjunkt und liegen sämtlich in der Menge der ungeraden Vektoren von `D_a^K = D_a ∩ (A ⊗ K)`.
- **[H] Fehlender Zwischensatz (Zeilen 154–156):** Im Text wird aus „jeder Rahmen hat `α`-Nullraum `≤ 1`“ unmittelbar auf `totaler α-Nullpreis ≤ 0, 1, 2 für a_K = 0, 1, 2` geschlossen. Dass bei `a_K = 2` nicht alle *drei* Nichtnullvektoren von `D_a^K` ungerade sein können, braucht die explizite Begründung durch die Linearität von `τ_a`: in einem `a_K`-dimensionalen Raum (`a_K ≥ 1`) gibt es höchstens `2^{a_K − 1}` ungerade Vektoren, also für `a_K = 0, 1, 2` genau höchstens `0, 1, 2` (für `a_K = 3` liefert diese Paritätszählung allein bereits `4`).
- **[H] Kollinearer Sonderfall (Zeile 158):** Hat `D_b ∩ (A ⊗ ⟨k⟩)` bereits Dimension `2` und ist `k` der einzige mögliche nichtnullige `K`-Wert in `D_b`, so verbietet `(Kt)` über `⟨k⟩` jeden `k`-Wert in `D_a`; der `α`-Nullpreis ist dann `0`.

**Präzisierung:** In §2.4 (Zeilen 154–156) den Einzeiler ergänzen, dass `D_a^K` für `a_K = 1, 2` wegen der Linearität von `τ_a` höchstens `2^{a_K − 1} = 1, 2` ungerade Vektoren besitzt (und deshalb nicht alle drei Nichtnullvektoren eines Zweiraums ungerade einfach sein können).

---

### (d) §3: Direktheitsregel für zwei Orte und Tafel für `b_K = 4, 5`

**Urteil: trägt.**

- **[H] Direktheitsregel ohne Kernbeschränkung (Zeile 162):** Für `δ_c = 1` und direktes `Σ_p W_{c,p}` zerlegt eine Kollision `P ⊗ x + Q ⊗ y = Σ_T T ⊗ z_T` (`P ≠ Q`) komponentenweise nach den direkten Summanden `W_{c,T}`. Für `T ∉ {P, Q, P + Q}` erzwingt die Unabhängigkeit von `P, Q, T` das Verschwinden; bei `T = P` und `T = Q` sind es reine Anteile an `P` bzw. `Q`; bei `T = P + Q` gilt `x_{P+Q} = y_{P+Q} = z_{P+Q} =: k ≠ 0`. Ein dritter einfacher Ort `S` mit `S ⊗ u ≡ P ⊗ k (mod B_c)` ergibt in der `W_{c,P+Q}`-Komponente `λ S + P ∈ ⟨P + Q⟩` (`λ ∈ 𝔽₂`), also `S ∈ {P, Q}`. Bei `σ = 0` folgt `ℰ(k) ∈ (P ⊗ N) ∩ (Q ⊗ N) = 0`, also `k ∈ K`.
- **[H] Anwendung auf die sechs vorläufigen Tripel bei `m = 15, b_K ≥ 4` (Zeilen 164–173):** Aus Teil II §7 stammen genau `(6, 10, 10), (6, 11, 9), (7, 10, 9)` (`π′ = 3`) und `(7, 10, 10), (7, 11, 9), (8, 10, 9)` (`π′ = 2`).
  - Bei `β_b = 9` erzwingt `17 = s_b^vis ≤ 2β_b − 3ℓ_b` (`t_b = 0`) sofort `ℓ_b = 0`. Die Direktheitsregel fixiert `{P, Q}` für `b`, `P2` (Teil II) fixiert `{P, Q}` für `f` (`dim D_f ∈ {11, 12}`), und `L-SKl` in Farbe `0` streicht `β_0 = 6` (`18 > 16`) und `β_0 = 7` (`17 > 16`).
  - Für `(7, 10, 9)` und `(8, 10, 9)` greift zusätzlich der direkte `N2R`-Kurzschluss: `dim D_b = 10` und `b_K ≥ 4` erzwingen mit `(NP)` genau `b_K = 4, u_b = 6`; `dim D_f = 11` erzwingt `u_f = 11, f_K = 0`; `dim D_0 = 9` gibt mit `(Kt)` genau `a_K ≤ 2, u_0 = 9 − a_K, d_U = 2 − a_K`. Damit `O ≤ 12 + 2 − a_K` und `(ZK) ≤ a_K`, gesamt `≤ 14 < 17`.
  - Bei `β_b = 10, ℓ_b = 0` greift ebenfalls die Direktheitsregel und `L-SKl` streicht `β_0 = 6` bzw. `7`.
- **[H]/[N] Tafel für `β_b = 10, ℓ_b = 1, β_f = 10, β_0 ∈ {6, 7}` (Zeilen 175–191):** Hier ist `dim D_f = 11` (`u_f = 11, f_K = 0`), `dim D_b = 11` (`u_b = 11 − b_K`), `dim D_0 = 8` (`u_0 = 8 − a_K`). Aus `b_K ≥ 4`, `(NP)` (`12 ≤ 2(11 − b_K) ⇒ b_K ≤ 5`) und `(Kt)` (`a_K ≤ 6 − b_K`) folgen exakt die fünf Zeilen mit `d_U = 6 − b_K − a_K ≤ 2` und `O + (ZK) ≤ 2(11 − b_K) + (6 − b_K − a_K) + a_K = 28 − 3b_K` (`16` für `b_K = 4`, `13` für `b_K = 5`), sämtlich `< 17`. Die Voraussetzung `a_K ≤ 2` für `(ZK)` (mit der Präzisierung aus (c)) ist in jeder Zeile erfüllt.

---

### (e) §4.1 bis §4.3: innerer Zyklus, `(Jout)` und die beiden Folgerungen, vier Randzeilen

**Urteil: trägt.**

- **[H] Äußerer Gruppenpreis (Zeile 202):** Die Injektivität der Gruppenabbildung in den physischen Raum `T_c` (Dimension `e′ = e − 1`) trägt: bei `v = 0` kann die einzige äußere Einfarbenrelation (die Viererrelation der `w_s` in `f`) nicht durch innere Slots bei `a ∈ L` kompensiert werden, weil `ℰ(w_s) = s ⊗ α ≠ 0` (`s ∉ L`) nicht in `a ⊗ N` liegt; verschwinden alle Summen, widerspricht das der Basisunabhängigkeit.
- **[H] §4.1 innerer Zyklus (Zeilen 208–224):** Bei `π′ = 2` und globaler innerer Direktheit (`t = 0`) gibt es keine inaktiven inneren `Ω`. Die drei Rahmen `(R_*, Q, P)`, `(P, Q, R_*)`, `(P, R_*, Q)` liefern die drei rechten Summen `w_Q + k`, `z + w_Q`, `z + k`, deren Gesamtsumme `0` ist. Die sechs nur einfach auftretenden Slots müssen wegen `t = 0` verschwinden; es bleibt `w_Q + k ∈ W_{f,Q}`, also `0 ≠ Q ⊗ k ∈ D_f ∩ (A ⊗ K)`, im Widerspruch zu `dim D_f = u_f = 11` (`D_f^K = 0`). Zusammen mit dem vierten möglichen Rahmen `(R_*, P, Q)` verbleiben höchstens `3` aktive innere `Ω`.
- **[H] §4.2 `(Jout)` und beide Folgerungen (Zeilen 226–260):**
  - Bei `j = 9, m = 15, π′ = 2` ist `X_I ∩ K = ⟨k⟩`. Aus der exakten `SKl`-Gleichheit `17 = 3 · 9 − 10` in `f` folgt `B^E ∩ (A ⊗ W_f) = B_f`. Da `k_* ∈ W_f` (über jede Gerade durch `R_*`) und `k` einen reinen Pfad in `B_b` liefert, gilt `k_* ≠ k`, also `k_* ∉ X_I`. Mit `w_{R_*} ∈ X_I` folgt `J(R_*) = w_{R_*} + k_* ∉ X_I` `(Jout)`.
  - Für `v ∈ T_{c,a} ∩ T_{c,b}` (`a ≠ b ∈ L ∖ {0}`) zerlegt die Translation `a + b` die vier äußeren Punkte in zwei Paare; die Wahl je eines Vertreters `s_1, s_2` ergibt `s_1 + s_2 ∈ {a, b}`, wobei `{s_1 + a, s_1 + b, s_2 + a, s_2 + b} = A ∖ L` gilt (beide `s_2`-Wahlen nachgerechnet). In `w_{s_1} + w_{s_2}` fällt `k_*` weg, sodass `v + (ε_a + ε_b) J(s_1 + s_2) ∈ W_{c,a} + W_{c,b}`. Bei gleichem Lift (`ε_a = ε_b`) folgt `v ∈ W_{c,a} + W_{c,b} ⊆ X_I`; bei verschiedenem Lift folgen `v + J(a), v + J(b) ∈ W_{c,a} + W_{c,b}`, also `J(a + b) ∈ W_{c,a} + W_{c,b} ⊆ X_I`. Mit `(Jout)` folgt `a + b ≠ R_*`, also `R_* ∈ {a, b}`, und daraus `v ∉ X_I`.
  - *Erste Folgerung:* Bei `v ∈ ⋂_{a ∈ L ∖ 0} T_{c,a}` sind zwei Liftbits gleich (`v ∈ X_I`), also müssen alle drei gleich sein; dann liegt `v` in allen drei paarweisen Summen der in Farbe `c` direkten inneren Slots, also `v = 0`. Daraus `κ_out ≤ i + 2 Σ dim T_c`.
  - *Zweite Folgerung (`t = 0, e′ = 2`):* Bei `Σ dim T_c = 3` erzwingen die drei Geradenrelationen denselben physischen Wert `v ≠ 0` (Injektivität aus §4). Käme `v` in zwei Farben `c_1 ≠ c_2` je zweimal vor, widersprechen sich zwei gleiche Lifts (`v` in zwei inneren Farbspannen gegen `t = 0`), ein gleicher und ein verschiedener Lift (`v ∈ X_I` und `v ∉ X_I`), sowie zwei verschiedene Lifts (dann liegen `J(a_1 + b_1)` und `J(a_2 + b_2)` mit `a_i + b_i ∈ {P, Q}` in verschiedenen Farbspannen; sind sie verschieden, wäre `J(R_*) = J(P) + J(Q) ∈ X_I` gegen `(Jout)`; sind sie gleich, widerspricht der gemeinsame Nichtnullwert `J(a_1 + b_1)` — denn `ℰ(J(s)) = s ⊗ α ≠ 0` — der globalen Direktheit `t = 0`). Damit `κ_out ≤ i + 4`.
- **[H]/[N] §4.3 vier Randzeilen (Zeilen 262–273):** Der Vergleich mit `chatgpt-f2-x-drei-zwei.md` §9 zeigt, dass genau diese vier kleinen Mischränder übrig waren:
  1. `(m, π′, β) = (14, 2, (7, 10, 8)), j = i = 9, e = 2, k_* = k`: `12 + 3 = 15 < 16` (konservativ + §4.1);
  2. `(m, π′, β) = (15, 2, (8, 10, 9)), j = i = 10, e = 2, k_* ∈ X_I`: `13 + 3 = 16 < 17` (konservativ + §4.1);
  3. `(m, π′, β) = (15, 2, (8, 10, 9)), j = 9, t = 0, e = 3`: `13 + 3 = 16 < 17` (§4.2 Zweite Folgerung mit `e′ = 2` + `≤ 3` aus X3-Z §7);
  4. `(m, π′, β) = (15, 2, (8, 10, 9)), j = 9, t = 1, e = 2`: `12 + 4 = 16 < 17` (§4.2 Erste Folgerung mit `e′ = 1` + `3 + 1`).

---

### (f) §5: lokale `Y`-Dimension (§5.1), Affinlemma mit `ℓ_c ≥ 2` (§5.2), singleton-Fall (§5.3)

**Urteil: trägt.**

- **[H] §5.1 lokale `Y`-Dimension (Zeilen 279–293):** Aus `gegenlesung-paarzahl.md` §3.4 folgt bei `dim M_Y − dim U_Y = 2m − (2m − 1) = 1 ≤ 2` exakt `Δ = 0` und `Σ_Q dim Z_Q = dim M_Y = 2m`. (Die Pfadkonvention `z(t_1) = z(t_2) = (Q ⊗ x, 0, 0)` für ein Paar stimmt mit `gegenlesung-paarzahl.md` §§1, 4 überein: jedes Paar trägt genau `1` zur Dimension der lokalen Paarspanne bei.) Wäre `Σ_p (p ⊗ W_{c,p})` in jeder Farbe direkt, so zerfiele eine aus reinen Pfaden bestehende Basis von `B_c` nach den Punkten `Q`; die Paar-`Y` an `Q` würden also genau `B_Q = ⊕_c (Q ⊗ W_{c,Q})` aufspannen. An allen `Q ≠ P` fehlen aktive `Y`; an `P` liegt die Summe der drei aktiven `Y`-Pfade (wegen `y_0 + y_1 + y_2 = 0` in `D = V/B` und reinem Punkt `P` in jeder Farbe) in `B_P`. Somit erhöhte sich `dim Z_P` genau um `2`, also `Σ_Q dim Z_Q = β + 2 = (2m − 3) + 2 = 2m − 1 < 2m`. Mindestens eine Farbe besitzt daher eine nichttriviale reine Tensorrelation zwischen verschiedenen Punktgruppen.
- **[H] §5.2 Affinlemma (Zeilen 295–315):** Aus `Σ_{R ≠ 0} R ⊗ w_R = 0` folgt per Dimensionsvergleich (`4 dim X`) `w_R = J R + k_*`. Wäre `0 ≠ a ∈ ker J`, erzwänge `f₁ ≤ 1` das Verschwinden von `w_R` auf den drei von `⟨a⟩` verschiedenen Zweierkosets; die induzierte affine Karte auf `A/⟨a⟩ ≅ 𝔽₂²` verschwände auf drei Punkten, also überall. Daher `rk J = 3`. Die Rechten spannen `im(J) + ⟨k_*⟩` (da `w_{e_1} + w_{e_2} + w_{e_1+e_2} = k_*`). Alle drei Tafelzeilen stimmen:
  - `k_* ∉ im(J)`: Tensorrang `6` (Projektion auf `im(J)`), Rechtsrang `4`, Verlust `2`;
  - `k_* = 0`: Tensorrang `6`, Rechtsrang `3`, Verlust `3`;
  - `0 ≠ k_* = J(v) ∈ im(J)`: `w_v = 0`; eine Relation `Σ_{R ≠ 0, v} ε_R R ⊗ (R + v) = 0` erzwingt Symmetrie von `(Σ ε_R R) ⊗ v`, also `Σ ε_R R ∈ {0, v}`, somit genau die eine Relation `ε_R = 1` für alle sechs `R` und Tensorrang `5`, Rechtsrang `3`, Verlust `2`.
  Verlängern einer reinen Basis der Relation zu einer reinen Basis von `B_c` ergibt `ℓ_c = β_c − w_c ≥ 2`.
- **[H] §5.3 singleton-Fall (Zeilen 317–320):** Haben alle drei ungeraden Klassen nur `P` als einfachen Ort, sind alle `Ω` inaktiv. Da zwei sichtbare `Y` eine Basis von `D` bilden, besteht `C_vis ∩ ker` nur aus `Ω`, sodass `s_c^vis ≤ 2β_c − 3ℓ_c` (auch bei `t_c = 1`) gilt. Für `m = 13, 14, 15` (`s = 15, 16, 17`, `β = 23, 25, 27`) folgen Minima `(8, 8, 11)`, `(8, 8, 11)`, `(9, 9, 12)` mit Summen `27 > 23`, `27 > 25`, `30 > 27` (ohne `ℰ`).

---

### (g) §6.1 bis §6.3: Verdrehung, `h = 5`, reine Relation mit `α = 0` und `α ≠ 0`

**Urteil: trägt.**

- **[H] §6.1 Verdrehung und `h = 5` (Zeilen 325–330):** Es existiert mindestens eine Kollisionsfarbe (daher mindestens zwei aktive Orte `P, Q`, sodass X3 (5) greift).
  - *`σ ≠ 0` (`m = 15, h = 5`, alle Aktiven in `L`):* `L-SKl` gibt `β ≥ 8` (singleton, `t ≤ 1`), `β ≥ 9` (Kollision, `t = 0`), und für `c` mit `ℓ_c ≥ 2` entsprechend `β_c ≥ 11` bzw. `β_c ≥ 12`. Beide Alternativen liefern `11 + 9 + 8 = 28 > 27` bzw. `12 + 8 + 8 = 28 > 27`.
  - *`σ = 0, h = 5` (`m = 15, K = 0`):* Aus Injektivität von `ℰ` folgt für die reine Affinrelation `α ≠ 0`, also `u_c ≥ 12`. Eine Kollision in einer anderen Farbe gibt `12 + 12 + 8 = 32 > 30`. Eine Kollision in `c` mit demselben `α` machte ihren nichtreinen Endpunkt wegen Injektivität von `ℰ` gleich dem reinen `w_P`; ein anderes `α′` kostete `u_c ≥ 17 > 14 ≥ β_c + 1` (die anderen beiden Farben haben `u ≥ 8 ⇒ β ≥ 7`).
- **[H] §6.2 ausgerichtet `h = 4`, `α = 0` (Zeilen 331–338):** Alle `w_R` liegen in `K`. Nach §5.2 ist `dim span(w_R) ≥ 3`, also `m = 15, dim K = 3`, und `dim(B_c ∩ (A ⊗ K)) ≥ 5`. Nach `(Kt)` über `K` gilt `Σ dim D_x^K ≤ 6`.
  - *`c` kollidiert:* Eine volle Kollision forderte `dim D_c ≥ 11 + 5 = 16 > 14 ≥ β_c + 1` (andere Farben haben `SKl`-Minima `≥ 7`). Also billig, damit `dim D_c^K = 6` und `D_x^K = 0` für die anderen beiden Farben. `Σ u_x = 30 − 6 = 24` liefert Direktheit `U_0 ⊕ U_1 ⊕ U_2 = S ⊗ N`, `α`-Injektivität auf jedem `Ω`-Rahmen und mit `min u_x ≤ 8` (`j_x = 0` aus `(NP)`) nach X3 (9) genau `O ≤ 16 < 17`.
  - *`c` singleton:* Jede andere Kollisionsfarbe muss voll sein (billig bräuchte `≥ 2` Kerndimensionen, Summe `≥ 7 > 6`), also `β_f ≥ 10`. Mit `ℓ_c ≥ 2, t_c ≤ 1` gibt `SKl` genau `β_c ≥ 10`; die dritte Farbe `a` hat `β_a ≥ 7`. Einzige Möglichkeit ist `(β_c, β_f, β_a) = (10, 10, 7)` mit `u_f = 11, f_K = 0`, `c_K = 5, u_c = 6` (wegen `u_c ≥ 6`), `a_K ≤ 1, d_U = 1 − a_K`. `N2R` (mit `c` als kleiner Farbe) plus `(ZK)` ergibt `≤ 12 + (1 − a_K) + a_K = 13 < 17`.
- **[H] §6.3 ausgerichtet `h = 4`, `α ≠ 0` (Zeilen 340–358):** `S ⊗ ⟨α⟩ ⊆ U_c` liefert `u_c ≥ 11` und `β_c ≥ 10`.
  - *`c` kollidiert:* Eine zweite volle Linie kostete `u_c ≥ 15`, während `dim D_c ≤ 12` (`m = 13, 14`) bzw. `≤ 14` (`m = 15`). Jede Kollision `(P, Q′)` in `c` hat also `α′ ∈ {0, α}`; im Fall `α′ = α` liefert Abziehen der reinen `w_P, w_{Q′}` zwei ungerade einfache `K`-Vertreter. Damit `dim D_c^K ≥ 2`, also `dim D_c ≥ 13, β_c ≥ 12`. Das schließt `m = 13` (`12 + 6 + 6 > 23`) und `m = 14` (`12 + 7 + 7 > 25`) aus. Bei `m = 15` gilt `β_c ≤ 13, dim D_c ≤ 14, dim D_c^K ≤ 3, dim B_c^K ≤ 2`. Der Schluss, dass `B_c^K = B_c ∩ (A ⊗ K)` von reinen einfachen `K`-Pfaden erzeugt wird, trägt lückenlos: aus `Σ R ⊗ v_R ∈ B_c^K` folgt `ℰ(v_R) = R ⊗ γ` mit `γ ∈ I_c`; wegen `u_c ≤ 14` und `(NP)` gilt `dim I_c ≤ 1`, also `I_c = ⟨α⟩` und `γ ∈ {0, α}`, im zweiten Fall zieht man `Σ R ⊗ w_R = 0` ab. In dem höchstens zweidimensionalen reinen `K`-Raum erzwingt `f₁` (bzw. §5.2) die Direktheit der Punktgruppen; die Direktheitsregel aus §3 fixiert genau `{P, Q}` als sämtliche einfachen Orte von `c`. Die übrigen zwei Farben können nicht kollidieren (`12 + 9 + 7 > 27`), sind also singleton bei `P`; `L-SKl` gibt je `β ≥ 8`, zusammen `12 + 8 + 8 = 28 > 27`.
  - *`c` singleton, mindestens eine andere Farbe kollidiert:* `m = 13` scheitert an `10 + 8 + 6 > 23`. `m = 14` erzwingt exakt `(10, 8, 7)` mit billigem, rechtsdirektem `b` (Übergabe an §6.4). Bei `m = 15` kollidiert genau eine andere Farbe `b` (`10 + 9 + 9 > 27`). Ist `b` voll, bleibt nur `(10, 10, 7)`, `P2` gibt `{P, Q}`, und `L-SKl` auf `a` (`β_a = 7`) scheitert an `17 > 16`. Ist `b` billig, bleiben `(10, 9, 8), (11, 9, 7), (10, 10, 7)`. Bei `β_b = 9` fixiert §3 die Orte `{P, Q}`, `L-SKl` auf `a` streicht `(11, 9, 7)`, und `L-SKl` auf `c` (`ℓ_c ≥ 2`) streicht `(10, 9, 8)` (`17 > 20 + 2 − 6 = 16`). Bei `(10, 10, 7)` schließen `ℓ_b = 0` (§3) und `b_K ≤ 3` (`P2`) über `L-SKl` auf `a` (`17 > 16`); für `ℓ_b = 1, b_K ≥ 4` greift `N2R` + `(ZK)` wortwörtlich (die Voraussetzungen von §2 verlangen nicht, dass `f` selbst kollidiert), gesamt `≤ 16 < 17`.

---

### (h) §6.4: die m14-Zeile `(10, 8, 7)`, insbesondere `i + o = β + 1` und die Tafel

**Urteil: trägt mit Präzisierung.**

- **[H] Struktur und `k_* ≠ k` (Zeilen 362–370):** `m = 14, π′ = 2, β = 25, σ = 0, h = 4, dim K = 2`. `c` hat `β_c = 10, dim D_c = u_c = 11, D_c^K = 0`; `b` ist billig kollinear mit `β_b = 8, ℓ_b = 0` und Kernrecht `k` im Slot `(b, R_*)`; `a` ist singleton mit `β_a = 7` und (aus `SKl`) `ℓ_a = 0, t_a = 1`. Aus `L-SKl` auf `c` (`16 ≤ 20 + 2t_c − 3ℓ_c` mit `ℓ_c ≥ 2, t_c ≤ 1`) folgt exakt `ℓ_c = 2, t_c = 1` und `B^E ∩ (A ⊗ W_c) = B_c`. Aus `ℓ_c = 2` folgt `k_* ≠ 0` (§5.2); wegen `k_* = w_P + w_Q + w_{R_*} ∈ W_c` und `B^E ∩ (A ⊗ W_c) = B_c` folgt `k_* ≠ k`, also `⟨k_*, k⟩ = K`.
- **[H] Punktgruppen und `i + o = β + 1 = 26` (Zeilen 372–378):** Wegen `ℰ(w_s) = s ⊗ α ≠ 0` ist kein `w_s = 0`, also `k_* ∉ im(J)`; die sieben reinen `s ⊗ w_s` haben nach §5.2 genau Tensorrang `6` und Rechtsrang `4` (`W_{raw}`). Ergänzen um vier reine Tensoren `p_i ⊗ r_i` zu einer Basis von `B_c` (`β_c = 10`) erzwingt wegen `w_c = β_c − 2 = 8`, dass die vier `r_i` modulo `W_{raw}` unabhängig sind. Für jeden einfachen Tensor `s ⊗ u ∈ B_c` ergibt Projektion rechts modulo `W_{raw}`, dass nur Ergänzungsglieder am selben Punkt `s` beitragen können; der Rest ist ein einfacher Tensor an `s` in der rohen Sechserhülle, wegen `D_c^K = 0` also `0` oder `s ⊗ w_s`. Damit ist `W_{c,s} = ⟨w_s⟩ ⊕ span{r_i : p_i = s}` für alle sieben `s`, mit formaler Slotdimension `7 + 4 = 11 = β_c + 1`. Zusammen mit den rechtsdirekten Farben `b` (`8`) und `a` (`7`) ergibt sich exakt `i + o = 11 + 8 + 7 = 26 = β + 1`. Auf `L` sind `w_P, w_Q, w_{R_*}` unabhängig (da `k_* ≠ 0` in `K`, `ℰ(w_P), ℰ(w_Q)` unabhängig), also stehen alle inneren Slotgruppen jeder Farbe direkt. Außen ist `Σ_{s ∉ L} w_s = 0` die einzige Einfarbenrelation (mit `α ≠ 0`).
- **[H] Innerer/äußerer Anschluss und Tafel (Zeilen 380–390):** Kontraktion des äußeren Keils liefert `L ⊗ N` (Dimension `8`) in `ℰ(X_I)`; zusätzlich liegen `k_* = w_P + w_Q + w_{R_*}` und `k` in `X_I ∩ K`, also `dim X_I = 8 + 2 = 10`, und wegen `X_I ⊆ ℰ⁻¹(L ⊗ N)` exakt `j = 10`. Linke Kontraktion gibt äußeren realen Rechtsspann `X` (Dimension `14`). Damit `t = i − 10`, `e = o − 14`, `t + e = (i + o) − 24 = 2`, und wegen der äußeren Viererrelation in `c` gilt `e ≥ 1`. Der physische äußere Relationsraum `ker(X_a^{out} ⊕ X_b^{out} ⊕ X_c^{out} → X)` hat wegen `dim X_c^{out} = Σ_{s ∉ L} dim W_{c,s} − 1` Dimension `e′ = e − 1`. Der Injektivitätsbeweis aus §4 gilt unverändert (es geht nirgends `i + o = β` ein). Innen können höchstens zwei Rahmen aktiv sein (`(P, Q, R_*)` und `(R_*, Q, P)`, da `a` und `c` nur an `P` aktiv sind, `b` nur an `P, Q`), jeder mit höchstens einem eindimensionalen Label; bei `t = 1` kommt höchstens `1` inaktive Relation hinzu. Die Tafel ergibt `10 + 3 · 1 + 2 = 15 < 16` (`t = 0, e = 2`) und `11 + 3 · 0 + 3 = 14 < 16` (`t = 1, e = 1`).

**Präzisierung:** In Zeile 372 sollte in einem Nebensatz festgehalten werden, dass `k_* ∉ im(J)` gilt (weil `ℰ(w_s) = s ⊗ α ≠ 0` jeden Nullwert `w_s = 0` ausschließt), sodass der Tensorrang tatsächlich `6` (und nicht `5`) ist.

---

### (i) §7: Gesamtschluss — folgt „Rest 1 leer“ aus I, II und III? Paarbasis-Abhängigkeit

**Urteil: trägt mit Präzisierung.**

- **[H] Vollständigkeit der Fallabdeckung:**
  - *Teil I (`chatgpt-f2-x-drei-satz.md`, gegengelesen in `antigravity-gegenlesung-x-drei.md`):* `2 ≤ π′ ≤ 5`; schließt alle Lagen mit drei verschiedenen Punkten (`π′ = 5`, `π′ = 4`, `π′ = 3` mit `Q ≠ R`, `π′ = 2` mit drei verschiedenen `Y`-Punkten).
  - *Teil II (`chatgpt-f2-x-drei-zwei.md`, gegengelesen in `antigravity-gegenlesung-x-drei-zwei.md`, Merge #2191):* schließt bei zwei verschiedenen Punkten (`π′ = 2, 3`) den gesamten verdrehten Zweig (`σ ≠ 0`), `σ = 0, h = 5`, beide reinen ausgerichteten Typen (voll/voll, billig/billig), `m = 13`, `m = 14, π′ = 3` und `m = 15, π′ = 3, b_K ≤ 3`. (Für `π′ = 3` ist ein Zusammenfallen aller drei `Y`-Punkte auf `P` wegen der zwei Einzel-`Y` außerhalb `Π_P` ausgeschlossen; die Gleichpunktlage tritt daher nur bei `π′ = 2` auf.)
  - *Teil III (`chatgpt-f2-x-drei-drei.md`):* schließt die sechs gemischten Tripel bei `m = 15, b_K ≥ 4` (§3), die vier kleinen Mischränder (§4.3) und sämtliche gleichpunktigen Lagen bei `π′ = 2` für `m = 13, 14, 15` (§§5–6).
  - Unter `(IH_m)` für `13 ≤ m ≤ 15`, `θ = 1` und `(u, d_Ω, q) = (0, 0, 1)` *in einer Paarbasis* folgt damit tatsächlich, dass Rest 1 leer ist (relativ zu den genannten Präzisierungen aus I, II und III).
- **[H] Aktualisierungshinweis (Zeilen 19, 395, 401, 409):** Der Bericht bezeichnet Teil II noch als „noch in Gegenlesung“; am aktuellen Lesestand (`7357a99`) liegt `antigravity-gegenlesung-x-drei-zwei.md` (Merge #2191) bereits auf `main` vor.
- **[H] Welche Schlüsse hängen an der Paarbasis?**
  - *An die Paarbasis gebunden:*
    1. Das Nebentupel `(u, d_Ω, q) = (0, 0, 1)` samt `t_Y = π′ − 2`, `a_Y = 2π′ − 1`, `β = 2m − 1 − π′`, `|Ω| = m + 2`, `2 ≤ π′ ≤ 5` (ein Basiswechsel könnte bei `π′ = 2` prinzipiell `(0, 1, 0)` erzeugen, was Rest 2 ist).
    2. `(SKl)` und `(L-SKl)` (aus I, II, III), da sie die exakte Folge `R / P_a → V / B` mit `P_a ∩ τ(E) = τ(B^E)` und `dim P_a = 2β` nutzen.
    3. **§5.1 (lokale `Y`-Dimension):** nutzt ausdrücklich das `q = 1`-Paarbasisbudget (`dim M_Y = 2m`, `dim U_Y = 2m − 1`) sowie die Eigenschaft, dass die Paarglieder der gewählten Basis die reinen Basisvektoren von `B_c` an ihren jeweiligen Punkten `Q` erzeugen.
    4. Die äußeren Gruppenpreise `O` / `O2` sowie die Slotzählungen in §§4 und 6.4, sofern sie die Unabhängigkeit der `Ω` und `Y` modulo `P_a` (Basiseigenschaft) verwenden.
  - *Von der Paarbasis unabhängig:*
    - `(Kt)` (nur `V`, `D_c`, `θ = 1`, `(IH_m)`);
    - `(NP)` und `Σ U_c = S ⊗ N` (nur `D_c`, `U_c`, `σ = 0`);
    - Satz `N2R` (§§2.1–2.3) als Schranke für `O = Σ dim Z_{p,q}` (erst die Ungleichung `|Ω| ≤ O + (α-Nullpreis)` braucht die lineare Unabhängigkeit der `Ω`);
    - Die Direktheitsregel (§3) und das Affinlemma (§5.2) (reine Eigenschaften von `B_c`, `D_c` und `f₁ ≤ 1`).

---

### (j) Prüferordner `chatgpt-f2-x-drei-drei/`

**Urteil: trägt.**

- **[N] Lauf:** `PYTHONSAFEPATH=1 sh erkundung/char2-allgemein/chatgpt-f2-x-drei-drei/run.sh` (POSIX `/bin/sh`) terminiert mit Rückgabecode **`0`**, Laufzeit **`real 4,736 s`** (`user 4,547 s`, `sys 0,124 s`; im Bericht `1,52 s` auf dem Autorenrechner), und meldet `Referenzvergleich OK.` (`diff -u ref/check.txt` leer, bytegleich).
- **[H]/[N] Prüfung der drei Gegenproben:**
  1. *`f₁`-Doppelwertfilter entfernt (`pure_relation`, Zeilen 28, 36–38):* Ausgabe `counterprobe remove f1 (0, 0, 1, 1, (1, 1, 1, 0, 0, 0, 0), 1)`. In `k = 1` liefert `w = (1, 1, 1, 0, 0, 0, 0)` tatsächlich Tensorrang `2`, Rechtsrang `1`, Verlust `1 < 2`. Zeigt genau das im Bericht Gesagte.
  2. *Innere globale Direktheit entfernt (`inner_cycle`, Zeilen 53–57):* Ausgabe `counterprobe inner nondirect 4 256 1 261 A not in the full Q slot`. Die drei Slots `a = 4` (`(0, R_*)`), `b = 256` (`(b, R_*)`), `c = 1` (`(0, P)`) liegen in den drei Masken `A, B, C` und erfüllen `a ⊕ b ⊕ c = 261 = h` (drei Bits, zwei Farben `{0, 2}`); weder `a = 4` noch `a ⊕ h = 257` liegt im Vollslot `slot = 16` (`(f, Q)`). Zeigt genau das im Bericht Gesagte.
  3. *Normalenpreis `9` im Vollquotienten fehlt (`period_test`, Zeilen 125–129):* Ausgabe `counterprobe drop quotient normal rank 7 instead of 9`. Der Raum `[(1,[1]), (2,[1]), (3,[1]), (4,[2]), (5,[4])]` in `k = 3` hat Dimension `5`, enthält den Periodenflächen-Tensor `(1² + 2² + 3²) ⊗ e_1 = (4² + 5² + 6² + 7²) ⊗ e_1` mit Koeffizient `e_1 ≠ 0` im Quotienten und besitzt Normalenrang `7 < 9`. Zeigt genau das im Bericht Gesagte.
- **[H] Kleinere Stilhinweise (ohne Einfluss auf das Ergebnis):** `check.py` nutzt `assert` (entfällt unter `python3 -O`; `run.sh` ruft normales `python3` auf). In Zeile 3 ist `permutations` unbenutzt. In Zeile 104 prüft `assert normal_rank(..., 3) <= 3 * rank(common)` die gröbere Schranke (der Text in §2.3 argumentiert stärker und korrekt mit `3 + 2(u_b − 3) ≤ 11`).

---

## Teil 2: Was sich ergibt (vermutet)

1. **Verallgemeinerung von `N2R` auf `d_U ≥ 3` und `θ ≥ 2` (vermutet).**
   Die kanonische Siebenpunkt-Funktion `(N3)` und die Periodenbedingung `(Per)` hängen weder an `θ = 1` noch an `d_U ≤ 2`, sondern allein an `Σ U_c = S ⊗ N` (ohne Direktheit) und der Struktur von `Sym²(𝔽₂³)`. Für Rest 2 (`u > 0`, also kleineres `h` und möglicherweise größeres `d_U`) oder `θ ≥ 2` könnte eine Ausdehnung der Differenzenrechnung `Δ_{p_i} z_j` aus §2.3 auf `d_U = 3` (oder eine Kopplung von `d_U` an `θ`) mehrfache Verbräuche ebenso breitenunabhängig ausschließen.

2. **Übertragung von `§5.1` + `§5.2` auf Rest 2 mit `d_Ω = 0` (vermutet).**
   Die rahmenfreie Schranke aus `gegenlesung-paarzahl.md` §3.4 gilt bis `dim M_Y − dim U_Y ≤ 2`, erfasst also auch Fälle in Rest 2 mit `d_Ω = 0` (`u > 0` oder `q = 0`), bei denen `dim M_Y = dim U_Y + 1 = β + dim D_Y + 1` ist. Sind dort alle aktiven `Y` auf einen einzigen Punkt `P` konzentriert, erzwingt direkte Punktgruppensumme sofort `Σ_Q dim Z_Q = β + dim D_Y < dim M_Y`, also wieder eine reine Affinrelation mit `ℓ_c ≥ 2` (bei `d_Ω = 1` hingegen liefert der Vergleich Gleichheit `β + dim D_Y = dim M_Y` und braucht einen Zusatzhebel).

3. **Schärfere `(ZK)`-Geometrie für `a_K ≥ 3` in Rest 2 und `θ ≥ 2` (vermutet).**
   Für `a_K ≤ 2` genügte in §2.4 bereits die Paritätszählung `2^{a_K − 1} ∈ {0, 1, 2}` der ungeraden Vektoren in `D_a^K`. In Rest 2 (`u > 0`, größerer Kern `K`) oder bei `θ ≥ 2` dürften Fälle mit `a_K ≥ 3` auftreten, in denen `2^{a_K − 1}` nicht mehr `≤ a_K` ist; dort könnte eine kleine Rang-/Einfachheitsklassifikation des affinen Komplements `{v ∈ D_a^K : τ_a(v) = 1}` in `A ⊗ K` den `α`-Nullpreis deutlich unter `2^{a_K − 1}` drücken.
