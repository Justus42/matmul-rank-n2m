Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Rahmen-Eingänge zum binären Abschluss bei m = 17

Auftragsnummer: `antigravity-gegenlesung-m17-eingaenge`. Antigravity (Gemini 4 Helium, Reasoning high). Basisstand: `main` bei `ea80ea4`. Keine Subagenten, keine Fremdmodelle, kein `lake build`, keine Suche nach Brent-Zerlegungen.

**Gelesen (übernommen):** `CLAUDE.md`, `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md` samt `fable-gegenlesung-m17-abschluss/profil_kubik.py` und `profil_kubik-ausgabe.txt`, `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`, `erkundung/char2-allgemein/chatgpt-omega-defekt.md`, `erkundung/char2-allgemein/pruefung-chatgpt-omega-defekt.md`, `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` §0, `erkundung/char2-allgemein/chatgpt-restprofile.md` §0, `erkundung/steigung-150-31/uebergabe-chatgpt.md` §§1–5 und §§11, sowie zum Abgleich der Aussagenköpfe (ohne Lean-Lauf): `erkundung/steigung-bauplan/paket-b/SlopeFrame.lean`, `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean`, `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean`, `paket-2/SlopeBrentMoving.lean`, `paket-3/SlopeQuadratic.lean`, `paket-11/SlopeHasse.lean`, `paket-13/SlopeOmega.lean` (mit `bericht-13.md`), `paket-14/SlopeRestProfiles.lean` (mit `bericht-14.md`), `paket-16/SlopeSixteenCharTwo.lean`, `lean/YangBounds/FamBrent.lean`, `lean/YangBounds/Fam3K1.lean`, `lean/YangBounds/K327Decomp.lean`, `lean/YangBounds/SlopeFiberK52.lean`.

**Hinweis zur Kennzeichnung:** Jede inhaltliche Aussage ist als **hergeleitet**, **nachgerechnet** oder **übernommen** markiert. Statuswörter folgen Regel 6 von `CLAUDE.md`. Es wurde kein Lean-Bau und kein Prüflauf nach Protokoll Abschnitt 5 ausgeführt; die Lean-Dateien aus `erkundung/` und dem Hauptbaum dienen hier ausschließlich dem Schnittstellenabgleich (ob die Prosa stillschweigend mehr verlangt, als in Lean steht).

---

## Teil 1: Urteil

### Übersicht

| Nr. | Eingang (Fable §4) | Urteil | Kernbeleg | F₂ / Char 2 nötig? | Verlangt Prosa mehr als Lean? |
|---|---|---|---|---|---|
| 1 | `q ≤ g + d` (`chatgpt-omega-defekt.md`, `pruefung-chatgpt-omega-defekt.md`) | **trägt mit Präzisierung** | hergeleitet (Dualbeweis unabhängig nachvollzogen inkl. `P(cS) ⊆ P(aC)`) | nein (gilt charakteristikfrei) | ja, geringfügig: Prosa formuliert für beliebige (auch endliche) Körper via Tensorierung; `omega_projection_bound` fordert `[Infinite K]` (`RatFunc k` ist bei `m = 17` aber unendlich) |
| 2 | `ε ≤ g + 2d`, `σ ≤ d + p`, `B + R ≤ ε + σ` (`chatgpt-restprofile-9-11.md` §0, (1)–(3) mit Quellen) | **trägt mit Präzisierung** | hergeleitet (alle drei unabhängig nachvollzogen) | nein (gilt charakteristikfrei; für `σ ≤ d + p` ist in Char 2 die Hasse-Ableitung zwingend) | ja, in der Quellenangabe und bei `c_λ`: `B + R ≤ ε + σ` verlangt `c_λ ≠ 0` auf `Ω`; `σ ≤ d + p` steht nicht in Paket 14, sondern erst in Paket 16 (`sigL_le_d_add_pL`) |
| 3 | L1: `dim(S ∩ L₀) = d` (`uebergabe-chatgpt.md` §4.3) | **trägt mit Präzisierung** | hergeleitet (unabhängig über `Ξ` nachvollzogen) | nein (gilt charakteristikfrei) | ja, präzisiert: braucht `K^r = K′ ⊕ Θ(J³)` und `Θ`-Injektivität auf **ganz** `J³` (`decomp_W_Theta_eq_zero`, `brent_groups_gen`), nicht nur `decomp_gen` (4) auf `J³₀` |
| 4 | Arithmetik in Fables §4 und `profil_kubik.py` | **trägt** | hergeleitet (analytisch) und nachgerechnet (unabhängiges Python-Skript) | nein (reine Ganzzahlarithmetik) | entfällt (Nebenbefund außerhalb §4: `SHARP = True` in `profil_kubik.py` ist bei `s = 3, w = 1` um `1` zu scharf; für `m = 17` irrelevant) |

**Gesamtbild für `m = 17` (hergeleitet):** Alle vier Eingänge gelten in genau der Allgemeinheit, die Dot und Fable bei `m = 17` benutzen (bewegter skalierter Rahmen über `F = k(z)`, Charakteristik 2, binäre linke Faktoren, `g = d = 0` im entscheidenden Fall). **Keiner** der vier Eingänge benutzt `F₂`, binäre linke Faktoren oder Charakteristik 2; auch `FiberProp` (FE) wird in keinem der vier Eingänge und nicht einmal für den Schluss `g = d = 0 ⇒ 3n ≤ m` gebraucht. Die Abhängigkeit von `F₂` und Charakteristik 2 liegt ausschließlich im Kubik-Lemma selbst (übernommen aus Fables Gegenlesung).

---

### 1. `q ≤ g + d` (`chatgpt-omega-defekt.md`, `pruefung-chatgpt-omega-defekt.md`)

**Urteil: trägt mit Präzisierung.**

**Übernommen (Voraussetzungen und Quellen):** `chatgpt-omega-defekt.md` §2 behauptet im festen skalierten Brent-Rahmen über jedem Körper, ohne FE und ohne bewegten Rahmen, `q_Ω = dim P(F^Ω) ≤ g + d`. Die Begleitchat-Notiz `pruefung-chatgpt-omega-defekt.md` hat die Schritte (5), (7)–(12) nachgerechnet, ließ aber die Inklusion `P(cS) ⊆ P(aC)` in (4), den Rangübergang und das §3-Gegenbeispiel offen.

**Hergeleitet (vollständige unabhängige Prüfung der Kette (4)–(12)):**
- **(4) `P(c_λ S) ⊆ P(a_λ C) =: R_a` und `dim R_a ≤ d`:** Für `λ = (λ₁, λ₂)` mit `a = λ₁a₁ + λ₂a₂`, `b = λ₁b₁ + λ₂b₂`, `c = b − ab₀ = λ₁c₁ + λ₂c₂` gilt identisch `a_i c − a c_i = λ₁(a_i b₁ − a₁ b_i) + λ₂(a_i b₂ − a₂ b_i)` für alle `i ∈ {0, 1, 2}` (bei `i = 0` mit `a₀ = 1, c₀ = 0` steht links `c`, rechts `λ₁c₁ + λ₂c₂ = c`). Nach T17 (`Fam.decomp_gen` (7), übernommen) liegen `(a_i b_l − a_l b_i) j` und insbesondere `c_i j = (a₀ b_i − a_i b₀) j` für alle `j ∈ J` in `C = K″`. Damit folgt `c(a_i j) − a(c_i j) ∈ C`, also `P(c(a_i j)) = P(a(c_i j)) ∈ P(aC)`. Summieren über `S = J + a₁J + a₂J` ergibt `P(cS) ⊆ R_a`. Dies schließt die in `pruefung-chatgpt-omega-defekt.md` noch offene Lücke zu (4). Weiter liegen `K′` und `Z` in `C`, und `a_i K′ ⊆ C` (Definition von `C`) sowie `a_i Z ⊆ C` (K1, `Fam3.k1` (1), übernommen). Somit liegt `K′ ⊕ Z` im Kern von `P ∘ mul(a)|_C`, also `dim R_a ≤ dim C − dim K′ − dim Z = d` (mit `dim Z = dim J³₀` aus `Θ`-Injektivität).
- **(5) `dim(S + T)^⊥ = g`:** Mit `T = span_F{a_i p_k : 0 ≤ i ≤ 2, 0 ≤ k < m}` geben `Fam.brent_groups_gen` (3)–(5) (übernommen) `a_i p_k − b_i q_k ∈ K′` und die Basis-Eigenschaft der `b_i q_k`-Klassen in `V/K′`. Daher bilden auch die `a_i p_k`-Klassen eine Basis von `V/K′`, also `V = K′ ⊕ T`, `dim T = 3m`, `dim K′ = r − 3m`. Aus `S ⊆ K′` (`brent_groups_gen` (1), (6)) folgt `dim(S + T) = dim S + 3m`, also `dim(S + T)^⊥ = r − dim S − 3m = dim K′ − dim S = g`.
- **Standardbilinearform in Charakteristik 2:** `⟨y, v⟩ = ∑_t y_t v_t` hat Gram-Matrix `I_r` (`det = 1 ≠ 0`), ist also über **jedem** Körper (auch `F₂` und Charakteristik 2) symmetrisch und nichtentartet. Es gelten `dim A + dim A^⊥ = r`, `(A^⊥)^⊥ = A` und Selbstadjungiertheit von Diagonalmultiplikationen. Weder `⟨y, y⟩ = 0 ⇒ y = 0` noch Division durch `2` wird benutzt.
- **(6)–(7) `codim_D D_a = dim R_a ≤ d`:** Für `D = C^⊥` und `D_a = {y ∈ D : a y ∈ D} = D ∩ (aC)^⊥` ist `D_a` der Kern der zu `φ: C → V/C, v ↦ P(av)` dualen Abbildung `φ^*: (V/C)^* ≅ D → C^*`, denn `⟨y, av⟩ = ⟨ay, v⟩`. Also `dim(D/D_a) = rk φ^* = rk φ = dim R_a ≤ d`.
- **(8)–(10) `c D_a ⊆ (S + T)^⊥`:** Für `y ∈ D_a` und `h ∈ S` liefert (4) ein `v ∈ C` mit `ch − av ∈ C`; wegen `y ∈ C^⊥` und `ay ∈ C^⊥` folgt `⟨cy, h⟩ = ⟨y, ch⟩ = ⟨y, av⟩ = ⟨ay, v⟩ = 0`. Für `a_i p_k ∈ T` gilt `⟨cy, a_i p_k⟩ = ⟨a_i y, b p_k⟩ − ⟨a_i a y, b₀ p_k⟩`. Da `a_i K′ ⊆ C` und `y, ay ∈ C^⊥`, liegen `a_i y` und `a_i a y` in `(K′)^⊥`; nach `brent_groups_gen` (2) liegen `b p_k` und `b₀ p_k` in `K′`. Also `⟨cy, a_i p_k⟩ = 0`. Zusammen `dim(c D_a) ≤ g`.
- **(11)–(12) `q_Ω ≤ g + d`:** Wähle `λ` mit `c(t) ≠ 0` für alle `t ∈ Ω` (auf `Y` ist `c(t) = 0`). Dann hat `y ↦ cy` auf `D_a` denselben Rang wie die Restriktion `y ↦ y|_Ω`, also `rk(D_a → F^Ω) ≤ g`. Die duale Abbildung zu `P|_{F^Ω}: F^Ω → V/C` ist genau die Restriktion `D → F^Ω`, also `q_Ω = rk(D → F^Ω) ≤ rk(D_a → F^Ω) + codim_D D_a ≤ g + d`. (Der Fall `Ω = ∅` gibt trivial `q_Ω = 0 ≤ g + d`.)
- **Endliche Körper (Präzisierung 1):** Für ein beliebiges `t ∈ Ω` ist `(c₁(t), c₂(t)) ≠ (0, 0)`, sodass `λ₁c₁(t) + λ₂c₂(t) = 0` eine echte Gerade in `(F′)²` ausschließt. Über einer unendlichen Erweiterung `F′/F` (z. B. `F(T)` mit `λ = (1, T)`) existiert daher immer ein zulässiges `λ`. Da `Ω, Y, K′, C, J, S, J³₀, F^Ω` als Kerne, Bilder und Spannräume von über `F` definierten linearen Abbildungen invariant unter Körpererweiterung sind, bleiben `g, d, q_Ω` unverändert.

**Geltung bei `m = 17` und `F₂`/Charakteristik 2 (hergeleitet):** Gilt uneingeschränkt. Weder `F₂` noch Charakteristik 2 noch binäre linke Faktoren noch FE noch der bewegte Rahmen werden benutzt. Das §3-Gegenbeispiel aus `chatgpt-omega-defekt.md` wird für `q ≤ g + d` nicht gebraucht und wurde hier nicht nachgerechnet.

**Abgleich mit Lean und Präzisierungen:**
1. **Endlichkeitsvoraussetzung:** In `erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean` beweist `omega_projection_bound` (Zeile 178) die primale (gleichwertige) Fassung `K^Ω ⊆ c_λ V` mit `P(c_λ V) ⊆ P(a_λ K″) + P(c_λ G)` unter `[Infinite K]`; die Variante `omega_projection_bound_of_dir` (Zeile 169) gilt über jedem Körper bei gegebener Richtung `λ` mit `c_λ ≠ 0` auf `Ω`. Die in `chatgpt-omega-defekt.md` §2.2 benutzte Basiswechsel-Invarianz von `g, d, q_Ω` für endliche Körper ist in `SlopeOmega.lean` nicht als eigener Satz formalisiert (`bericht-13.md`, Zeile 98). Für `m = 17` schadet das nicht, weil dort bereits über `F = k(z)` (unendlich) gearbeitet wird.
2. **Konstante Richtung:** `chatgpt-omega-defekt.md` §2.2 (Zeile 91) merkt für die bewegte Anwendung in §4 an, man wähle `λ` konstant nach Erweiterung des Konstantenkörpers. Für `q ≤ g + d` selbst (und dank `SlopeHasse.lean` auch für `σ ≤ g + 2d`, vgl. Punkt 2) ist diese Konstanzforderung **nicht** nötig.
3. **Formulierung in Zeile 157:** „FE wird erst für den stärkeren Null-Defekt-Satz `q_Ω = 0` bei beliebigem `g` gebraucht“ meint klar `d = 0` (nicht `g = d = 0`) bei beliebigem `g` — bei `g = d = 0` folgt `q_Ω = 0` bereits aus (12) ohne FE.

---

### 2. `ε ≤ g + 2d`, `σ ≤ d + p`, `B + R ≤ ε + σ` (`chatgpt-restprofile-9-11.md` §0, (1)–(3) mit Quellen)

**Urteil: trägt mit Präzisierung.**

**Übernommen (Quellenkette):** `chatgpt-restprofile-9-11.md` §0 (Zeilen 46–58) übernimmt `(3)` pauschal als „(Paket 14 und frühere Arbeiten)“ und verweist im Kopf auf `chatgpt-restprofile-15-16.md` (dort §0 (4) mit Verweis auf `paket-14/bericht-14.md` und `chatgpt-restprofile.md`). Erst `chatgpt-restprofile.md` §0 (Zeilen 41 und 64–72) nennt explizit `SlopeBrentFixed.lean` (Paket 1), `SlopeBrentMoving.lean` (Paket 2), `SlopeQuadratic.lean` (Paket 3), `SlopeHasse.lean` (Paket 11) und `chatgpt-omega-defekt.md`.

**Hergeleitet (Prüfung von (1), (2) und den drei Ungleichungen in (3)):**
- **Zu (1):** `dim K′ = r − 3m` (`brent_groups_gen`), `dim S = r − 3m − g` (Definition von `g`), `ρ_J = dim J³₀ = 3m − dim S` (Surjektivität von `σ: J³ → S` und `dim J = m` aus linearer Unabhängigkeit der `q_k`), `Z ⊂ F^Ω` (`Θ(j) = c₁j₁ + c₂j₂` auf `J³₀`, `c_i = 0` auf `Y`), `Z ∩ K′ = 0` und `Θ`-Injektivität (`decomp_gen` (4)–(5)), `dim C = dim K′ + ρ_J + d = 3m + g + d`, `dim A = d` (L1, siehe Punkt 3), `dim L₀ = g + d` (`V = C + b₀K′` gibt Surjektivität von `P∘b₀: K′ → V/C`, also `dim L₀ = dim K′ − (r − dim C) = g + d`), `dim Δ(H³) = 3n − s` (`ker Δ|_{H³} = {(a₂k, −a₁k, k) : k ∈ W = V₀}`), `h* = ρ_J − 3n + s`. Alles exakt und charakteristikfrei.
- **Zu (2):** `u_λ(h) = π(a_λ h) − a_λ π(h) + c_λ h`, `w_λ(h) = b₀π(a_λ h) − b_λ π(h)`. Nachrechnen ergibt `b₀ u_λ(h) − w_λ(h) = (b_λ − a_λ b₀)π(h) + c_λ b₀ h = c_λ(π(h) + b₀ h)`, und wegen `c_λ = 0` auf `Y` ist dies gleich `c_λ ψ_J(h)` (nullfortgesetzt von `Ω`). **Präzisierung (Notation):** Die vierte Zeile `ψ(a_i h) = a_i ψ(h) + u_i(h)|_Ω − c_i h` gilt wörtlich für `h ∈ W = V₀` (oder wenn `ψ` als `ψ_J` auf ganz `J` gelesen wird), da `ψ` in Zeile 32 nur auf `H` definiert ist; für die drei Zielungleichungen ist das folgenlos.
- **Ungleichung 2a: `ε ≤ g + 2d` (`ε = rk(u_λ|_{H_λ})`, `H_λ = J ∩ a_λ⁻¹J`) — trägt.**
  - *L2 (`u(J³₀) ⊆ S`):* Für `j = (q_z ξ_i) ∈ J³₀` gilt `∑_i A_i(z) q_z ξ_i = 0` mit `A_i(z) = A_i + z B_i` und `q_z = q − z p_β`. Anwendung der ersten Hasse-Ableitung `D₁ = ∂_z` (eine `k`-Derivation mit `D₁(z) = 1`, charakteristikfrei) liefert `0 = ∑_i B_i q_z ξ_i − ∑_i A_i(z) p_β ξ_i + ∑_i A_i(z) q_z (D₁ ξ_i)`. Nach Division durch das auf jeder Stelle von null verschiedene `A₀(z)` ergibt das `u(j) = ∑_i a_i q_z (D₁ ξ_i) ∈ S`.
  - *Koszul-Faktorisierung:* Für `h ∈ H_λ` ist `j_λ(h) = (−a_λ h, λ₁ h, λ₂ h) ∈ J³₀` mit `u_λ(h) = −u(j_λ(h)) ∈ S` und `w_λ(h) = −Q(j_λ(h)) ∈ K′`.
  - *Projektion:* Aus `b₀ u_λ(h) − w_λ(h) = c_λ(π(h) + b₀ h)`, `κ(h) = π(h) − b₀ h ∈ K′` und `c_λ π(h) = b_λ π(h) − a_λ b₀ π(h) ∈ C` folgt `P(b₀ u_λ(h)) = −P(c_λ κ(h)) ∈ P(c_λ K′)` (charakteristikfrei: `π(h) + b₀ h = 2π(h) − κ(h)`, und `2 c_λ π(h) ∈ C`). Nach (4) und Zerlegung `K′ = S ⊕ G` mit `dim G = g` gilt `dim P(c_λ K′) ≤ dim P(a_λ C) + dim G ≤ d + g` (P2).
  - *Budget mit L1:* Auf `im u_λ ⊆ S` hat `P ∘ mul(b₀)` Kern in `S ∩ L₀` (Dimension `d` nach L1) und Bild in `P(c_λ K′)` (Dimension `≤ g + d`). Also `ε ≤ g + 2d` für **jedes** `λ ∈ F²`, ohne `2 ≠ 0`, ohne FE und ohne Konstanz von `λ`.
- **Ungleichung 2b: `σ ≤ d + p` (`σ = dim W_λ`, `W_λ = w_λ(ker u_λ)`, `p = dim P(b₀ W_λ)`) — trägt mit Präzisierung.**
  - *Zweite Hasse-Ableitung (zwingend in Charakteristik 2!):* Definiere `D₂` auf `F = k(z)` als Koeffizient von `ε²` in `f(z + ε)`. Es gelten charakteristikfrei `D₂(z) = 0`, `D₂(c) = 0` (`c ∈ k`) und `D₂(fg) = D₂(f)g + D₁(f)D₁(g) + f D₂(g)`. Daraus `D₂(A_i(z)) = 0` und `D₂(q_z ξ) = q_z(D₂ ξ) − p_β(D₁ ξ)`. Anwendung auf `∑_i A_i(z) q_z ξ_i = 0` ergibt nach Division durch `A₀(z)`:
    `0 = ∑_i a_i q_z(D₂ ξ_i) − u(j′) − Q(j)` mit `j′ = (q_z D₁ ξ_i)`.
    Für `u(j) = 0` folgt aus `D₁` bereits `j′ ∈ J³₀`, also `u(j′) ∈ S` (L2), und somit `Q(j) ∈ S`. Zudem ist `b₀ u(j) − Q(j) = −Q(j)` auf `Y` null und `Q(j) ∈ K′`, also `Q(j) ∈ U`. Mit der Koszul-Faktorisierung folgt `W_λ ⊆ S ∩ U` für **jedes** `λ ∈ F²` und in **jeder** Charakteristik (auch Charakteristik 2).
  - *Warnung gegenüber `uebergabe-chatgpt.md` §5.4:* Die dortige Herleitung von L4 (`2 w_λ(h) = −u_λ(q_z ξ̇)`) teilt durch `2` und **versagt in Charakteristik 2**. Für `F₂` / Charakteristik 2 trägt `σ ≤ d + p` nur über die Hasse-Variante (`SlopeHasse.lean:376`, `moving_second_brent_range'`), nicht über das bloße Zitat von `uebergabe-chatgpt.md` §5.4 / `SlopeBrentMoving.lean` L4.
  - *Abschluss:* Auf `W_λ ⊆ S` hat `P ∘ mul(b₀)` Kern in `S ∩ L₀` (Dimension `d` nach L1) und Bild `P(b₀ W_λ)` (Dimension `p`). Also `σ = dim W_λ ≤ d + p`. (Mit `W_λ ⊆ U` folgt `b₀ W_λ ⊆ F^Ω`, also `p ≤ q ≤ g + d` nach Punkt 1.)
- **Ungleichung 2c: `B + R ≤ ε + σ` (`B = dim ψ(H)`, `R = rk(u_λ|_E)`) — trägt mit Präzisierung.**
  - *Bedingung `c_λ ≠ 0` auf `Ω` (Präzisierung):* Für `h ∈ H` gilt `F_λ(h) = (u_λ(h), w_λ(h)) = 0 ⇔ u_λ(h) = 0 ∧ ψ(h) = 0` genau dann, wenn `c_λ(t) ≠ 0` für alle `t ∈ Ω` (aus `b₀ u_λ(h) − w_λ(h) = c_λ ψ(h)`). Ohne diese Bedingung ist die Aussage falsch: Bei `Ω ≠ ∅`, `B > 0` und `λ = (0, 0)` ist `u_0 = w_0 = 0`, also `ε = σ = R = 0 < B`. In `chatgpt-restprofile-9-11.md` §0 Zeile 44 ist `c_λ ≠ 0` auf `Ω` für eine gute Richtung vorausgesetzt; für Fables §4 sollte die Bedingung ausdrücklich mitgenannt werden (über dem unendlichen Körper `F = k(z)` ist sie stets erfüllbar).
  - *Abschluss:* Unter `c_λ ≠ 0` auf `Ω` ist `ker(F_λ|_H) = ker(u_λ|_E)`. Rang-Nullität ergibt `rk(F_λ|_H) = dim H − dim ker(u_λ|_E) = (dim H − dim E) + (dim E − dim ker(u_λ|_E)) = B + R`. Wegen `H ⊆ H_λ` gilt `rk(F_λ|_H) ≤ rk(F_λ|_{H_λ}) = ε + σ`. Letztere Gleichung gilt allgemein für jedes Abbildungspaar `(u_λ, w_λ)` (Kern der ersten Projektion auf dem Paarbild ist isomorph zu `w_λ(ker u_λ)`).

**Geltung bei `m = 17` und `F₂`/Charakteristik 2 (hergeleitet):** Im bewegten Rahmen `F = k(z)` über `F₂` gelten alle drei Ungleichungen für ein `λ ∈ F²` mit `c_λ ≠ 0` auf `Ω`, ohne FE und ohne binäre linke Faktoren. Bei `g = d = 0` erzwingt das `ε = 0`, `p = q = 0`, `σ = 0`, `B = R = 0`, also `u₁ = u₂ = 0` (da `ε_λ = 0` sogar für alle `λ ∈ F²`, insbesondere `(1, 0)` und `(0, 1)`) und `ψ = 0` auf `H`. Daraus folgt (wie von Fable nachvollzogen) für `e₀ + a₁ e₁ + a₂ e₂ = 0` mit `e_i ∈ H` über `ψ_J` und `u_i = 0` auf `H` sofort `c₁ e₁ + c₂ e₂ = 0` (auf `Y` sind beide `c_i = 0`), also mit `j = (−a₁ e₁ − a₂ e₂, e₁, e₂) ∈ J³₀` und `Θ`-Injektivität `e₁ = e₂ = e₀ = 0`, mithin `HP₁ = H ⊕ a₁H ⊕ a₂H ⊆ J` und `3n ≤ m`. Auch dafür wird keine FE gebraucht.

**Abgleich mit Lean und Präzisierungen:**
1. **Ungenauer Quellenverweis in `chatgpt-restprofile-9-11.md`:** Die Sammelangabe „(Paket 14 und frühere Arbeiten)“ verschleiert, wo die einzelnen Aussagen stehen:
   - `ε ≤ g + 2d`: `paket-2/SlopeBrentMoving.lean:256` (`moving_direction_bound`, charakteristikfrei, für alle `l : Fin 2 → F`).
   - `W_λ ⊆ S ∩ U` (in Charakteristik 2): `paket-11/SlopeHasse.lean:376` (`moving_second_brent_range'`) + `paket-13/SlopeOmega.lean:350` (`directional_second_mem`).
   - `σ ≤ d + p`: steht **nicht** als eigener Satz in Paket 14 (dort/in Paket 13 nur `σ ≤ g + 2d`, `SlopeOmega.lean:377`), sondern erst in `paket-16/SlopeSixteenCharTwo.lean:100` (`sigL_le_d_add_pL`, charakteristikfrei, für alle `l : Fin 2 → F`).
   - `B + R ≤ ε + σ`: steht in Paket 14 nur kombiniert mit `pair_rank_bound` als `bE_add_rE_le` (`SlopeRestProfiles.lean:399`); einzeln sind es `rank_directional_H_eq` (`paket-3/SlopeQuadratic.lean:496`, unter `hnz : ∀ t ∈ Om M, cLam M l t ≠ 0`) und `finrank_pair_eq'` (`paket-13/SlopeOmega.lean:211`).
2. **Überflüssige Richtungsvoraussetzungen:** `chatgpt-restprofile-9-11.md` Zeile 44 fordert für eine gute Richtung zusätzlich maximale beteiligte Ränge, `a_λ` trennend auf `Ω` und Konstanz nach Erweiterung des Konstantenkörpers. Keine dieser Zusatzbedingungen wird für `ε ≤ g + 2d`, `σ ≤ d + p` oder `B + R ≤ ε + σ` gebraucht (`B + R ≤ ε + σ` braucht einzig `c_λ ≠ 0` auf `Ω`).
3. **Hinweis auf Notation:** `p` bezeichnet in `uebergabe-chatgpt.md` §1 `2k − |Y|`, in `chatgpt-omega-defekt.md` und `chatgpt-restprofile-9-11.md` hingegen `p_λ = dim P(b₀ W_λ)`.

---

### 3. L1: `dim(S ∩ L₀) = d` (`uebergabe-chatgpt.md` §4.3)

**Urteil: trägt mit Präzisierung.**

**Hergeleitet (unabhängige Prüfung von `uebergabe-chatgpt.md` §4.3):**
Sei `M` ein skalierter Rahmen (`a₀ = 1`) über einem beliebigen Körper `K`.
1. **Zerlegung `K^r = K′ ⊕ Θ(J³)` und `Θ`-Injektivität auf ganz `J³`:** Nach `Fam.brent_groups_gen` (4)–(5) bilden die Klassen der `b_i q_k` eine Basis von `K^r/K′`. Da die `q_k` linear unabhängig sind (`famBrent_qVec_linearIndependent`), ist `j ↦ Θ(j) = ∑_{i,k} y_{ik} b_i q_k` für `j_i = ∑_k y_{ik} q_k` injektiv auf **ganz** `J³`, und `Θ(J³) ∩ K′ = 0` sowie `K^r = K′ ⊕ Θ(J³)` (identisch mit `K327.decomp_W_Theta_eq_zero`).
2. **Abbildung `Ξ: K^r → S`:** Jedes `w ∈ K^r` zerfällt eindeutig als `w = w′ + Θ(j)` mit `w′ ∈ K′` und `j ∈ J³`. Definiere `Ξ(w) = σ(j) = ∑_i a_i j_i`. `Ξ` ist wohldefiniert, linear und surjektiv auf `S = J + a₁J + a₂J` (da `a₀ = 1`, Urbild von `σ(j)` ist `Θ(j)`).
3. **Kern von `Ξ`:** `w′ + Θ(j) ∈ ker Ξ ⇔ σ(j) = 0 ⇔ j ∈ J³₀ ⇔ Θ(j) ∈ Z`. Wegen `K′ ∩ Θ(J³) = 0` ist `ker Ξ = K′ ⊕ Z`.
4. **Dimension von `Ξ(K″)`:** `K′ ⊆ K″` nach Definition, `Z ⊆ K″` nach K1 (`Fam3.k1` (1) mit `l = 0` und `a₀ = 1`). Also `ker(Ξ|_{K″}) = K′ ⊕ Z`. Rang-Nullität und `dim Z = dim J³₀ = ρ` ergeben `dim Ξ(K″) = dim K″ − dim K′ − ρ = d`.
5. **Gleichheit `S ∩ L₀ = Ξ(K″)`:**
   - Aus `S ⊆ K′` (`brent_groups_gen` (1), (6)) und `Θ(j) − b₀ σ(j) = ∑_{i=0}^2 (b_i − a_i b₀) j_i = ∑_{i=0}^2 c_i j_i`: Wegen `a₀ = 1` ist `c₀ = 0`, und für `i = 1, 2` ist `c_i j_i = (a₀ b_i − a_i b₀) j_i ∈ K″` nach T17 (`decomp_gen` (7)). Folglich gilt für jedes `j ∈ J³` mit `v = σ(j)`: `b₀ v ∈ K″ ⇔ Θ(j) ∈ K″`.
   - `⊆`: Für `v ∈ S ∩ L₀` wähle `j ∈ J³` mit `v = σ(j)`. Aus `b₀ v ∈ K″` folgt `Θ(j) ∈ K″`, also `v = Ξ(Θ(j)) ∈ Ξ(K″)`.
   - `⊇`: Für `v = Ξ(w)` mit `w ∈ K″` gilt `v ∈ S ⊆ K′`. Wähle `w = w′ + Θ(j)` mit `w′ ∈ K′ ⊆ K″` und `j ∈ J³`. Dann ist `v = σ(j)` und `Θ(j) = w − w′ ∈ K″`, also `b₀ v ∈ K″`, somit `v ∈ S ∩ L₀`. (Gleichwertig zur Formulierung in `uebergabe-chatgpt.md`, dass zwei Urbilder sich um ein Element aus `ker Ξ = K′ ⊕ Z ⊆ K″` unterscheiden.)
6. Also `dim(S ∩ L₀) = dim Ξ(K″) = d`.

**Geltung bei `m = 17` und `F₂`/Charakteristik 2 (hergeleitet):** Gilt uneingeschränkt in jedem skalierten Rahmen über jedem Körper, ohne `2 ≠ 0`, ohne FE, ohne bewegten Rahmen, ohne binäre linke Faktoren.

**Abgleich mit Lean und Präzisierung:** Stimmt genau mit `paket-1/SlopeBrentFixed.lean:163–183` (`xi_map_Kpp`, `finrank_S_inf_L0`) überein. **Präzisierung zur Auftragsformulierung:** Der Auftrag fasst den Hauptbaum-Eingang als „Θ-Injektivität, K1, T17“ zusammen; L1 braucht tatsächlich `Θ`-Injektivität auf **ganz** `J³` samt `K^r = K′ ⊕ Θ(J³)` (im Hauptbaum vorhanden als `K327.decomp_W_Theta_eq_zero` und `Fam.brent_groups_gen` (4)–(5)), **nicht** bloß `Set.InjOn (Theta alg) (J30 alg)` aus `Fam.decomp_gen` (4). Außerdem geht `a₀ = 1` (SC) an drei Stellen ein (`S = J + a₁J + a₂J`, `c₀ = 0` und `Z ⊆ K″`).

---

### 4. Arithmetik in Fables §4 und `profil_kubik.py`

**Urteil: trägt.**

**Hergeleitet (rein analytisch, ohne Programm):**
Aus `DIM1`: `x = v + g + 2d + 2e + h*`, `DIM2`: `5s = 3m − 8x + 10g + 15d + 15e + 5h*`, `x = 5r − 24m`, Nichtnegativität `v, g, d, e, h*, s ∈ ℤ_{≥ 0}` und `2s ≤ g + 2d`:
- Multipliziere `DIM2` mit `2` und setze `10s ≤ 5g + 10d` ein:
  `6m − 16x + 20g + 30d + 30e + 10h* ≤ 5g + 10d`,
  also `6m + 15g + 20d + 30e + 10h* ≤ 16x`.
- Daraus sofort `3m ≤ 8x`, bzw. mit `x = 5r − 24m`: `39m ≤ 8r`.
- **Bei `m = 17` und `r ≤ 82`:** `8 · 82 = 656 < 663 = 39 · 17`. Kein Profil überlebt `2s ≤ g + 2d` (`r ≤ 81` hat bereits `x ≤ −3 < 0`; für `r = 82` ist `x = 2` und `s = 7 + 2g + 3d + 3e + h*`, also `14 + 3g + 4d + 6e + 2h* ≤ 0`). `B-040` wird für die untere Seite tatsächlich nicht gebraucht.
- **Bei `(m, r) = (17, 83)`:** `x = 415 − 408 = 7`, `16x = 112`, `6m = 102`, also `15g + 20d + 30e + 10h* ≤ 10`. Das erzwingt `g = d = e = 0` und `h* ∈ {0, 1}`. `DIM2` reduziert sich auf `s = −1 + h*`, mit `s ≥ 0` also `h* = 1`, `s = 0`. `DIM1` liefert `v = 7 − 1 = 6`, `n = v + s = 6`. Also bleibt exakt das Profil `(v, g, d, e, h*, n, s) = (6, 0, 0, 0, 1, 6, 0)`. An `3n ≤ m` scheitert es wegen `18 > 17`.

**Nachgerechnet (`profil_kubik.py` und unabhängiges Python-Skript, Laufzeit unter 10 s):**
- Lauf von `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss/profil_kubik.py` reproduziert die abgelegte Ausgabe exakt: bei `(17, 82)` (`x = 2`) `8` DIM-Profile und `0` nach Kubikfilter; bei `(17, 83)` (`x = 7`) `119` DIM-Profile und `1` nach Kubikfilter, nämlich `(6, 0, 0, 0, 1, 6, 0)`.
- Unabhängige Aufzählung (Schleifenreihenfolge über `v, g, d, e`, `r = 0..83` bei `m = 17`) bestätigt exakt dieselben Zahlen: für alle `r ≤ 82` kein Treffer, für `r = 83` `119` Profile, genau `(6, 0, 0, 0, 1, 6, 0)` mit `2s − (g + 2d) ≤ 0`. (Die nächstknappen Profile bei `(17, 83)` sind `(6, 1, 0, 0, 0, 7, 1)` mit Lücke `1` sowie `(5, 0, 0, 0, 2, 6, 1)` und `(5, 0, 1, 0, 0, 7, 2)` mit Lücke `2`.)
- Die Schranke `39m ≤ 8r` wurde zusätzlich für `m = 1..100` rechnerisch bestätigt.
- **Nebenbefund in `profil_kubik.py` außerhalb von Fables §4 (`SHARP = True`, §7):** In Zeile 27 steht `low = min(3 * s, 2 * s + 3) if sharp else 2 * s` mit dem Kommentar „`w > 0` forces `s ≥ w + 3`“. Das stimmt für `w ≥ 2` (aus `dim I P₁ ≥ w + 3`), **nicht** aber für `w = 1`: K35a liefert für `0 ≠ h ∈ I` nur `dim hP₁ = 3`, also `s ≥ 3` (nicht `s ≥ 4`). Bei **`s = 3, w = 1`** gilt daher `3s − w = 8`, während `min(3s, 2s + 3) = min(9, 9) = 9` ist. Für alle anderen `s` stimmt die Formel (`s ≤ 2 ⇒ w = 0`; `s = 4 ⇒ min(12, 11) = 11 = 3·4 − 1`; `s ≥ 5 ⇒ w ≤ s − 3`). **Auswirkung:** Für die Tabelle `m = 10..40` in `profil_kubik-ausgabe.txt` ändert sich **nichts** (nachgerechnet: `0` Differenzen bei der kleinsten überlebenden Länge für `m = 10..40` und keine Treffer an den kritischen Längen aus Zeile 67). Für Fables §4 und `m = 17` ist der Befund vollständig irrelevant, weil dort nur `SHARP = False` (`2s ≤ g + 2d`) benutzt wird.

**Abgleich mit Lean:** `SlopeDimensionsIntegrated.lean` (Pakete F / `erkundung/`) enthält `slope_dimension_identities` und `koszul_defects_nonneg` ohne Charakteristikannahme (übernommen). Alle fünf Lean-Dateien `paket-{1,11,13,14,16}` sind laut `diff -q` zeichengleich mit den Kopien unter `lean/YangBounds/` (nachgerechnet). Die Arithmetik in Fables §4 verlangt nichts darüber hinaus.

---

## Teil 2: Was sich ergibt (vermutet, keine Beweise)

1. **Kürzere Abhängigkeitskette bei `g = d = 0` ohne `B, R, σ, p` und ohne FE (vermutet).** Im entscheidenden Fall `g = d = 0` braucht der Ausschluss `3n ≤ m` weder `B + R ≤ ε + σ` noch `σ ≤ d + p` als eigene Zwischenschranke noch `FiberProp`: `ε_λ ≤ g + 2d = 0` gibt `u_λ = 0` für alle `λ ∈ F²`, `W_λ ⊆ S ∩ U` (Hasse) zusammen mit `q ≤ g + d = 0` und `L1` (`S ∩ L₀ = 0`) gibt `w_λ = 0`, und für ein `λ` mit `c_λ ≠ 0` auf `Ω` folgt aus `b₀ u_λ − w_λ = c_λ ψ` sofort `ψ = 0` auf `H`. Eine darauf zugeschnittene Lean-Hilfsaussage `g = d = 0 ⇒ 3n ≤ m` würde die Schnittstelle des binären Abschlusses bei `m = 17` deutlich verkleinern.
2. **Präzisierung von `SHARP = True` für weitere Breiten `m` (vermutet).** Sollte Fables §7-Filter (`min(3s, 2s + 3) ≤ g + 2d`) für größere `m` oder nicht-minimale Längen weiterbenutzt werden, müsste der Fall `s = 3` auf `8` statt `9` gelockert werden (außer man findet eine eigene Begründung, die `s = 3, w = 1`, also `W = hP₁` mit `h ∈ I`, im Rahmen ausschließt).
3. **Nahtstelle für eine Lean-Umsetzung des `m = 17`-Abschlusses (vermutet).** Alle vier hier gegengelesenen Rahmen-Eingänge liegen bereits passend in den vorhandenen Lean-Paketen vor (`SlopeOmega`, `SlopeBrentMoving`, `SlopeHasse`, `SlopeSixteenCharTwo`, `SlopeBrentFixed`, `SlopeDimensionsIntegrated`, `FamBrent`, `Fam3K1`, `K327Decomp`). Offen bleibt neben der Formalisierung des Kubik-Lemmas selbst insbesondere, dass die Rahmenbrücke für Verfahren über `F₂` die `F₂`-Rationalität der linken Faktoren nach dem Basiswechsel nach `RatFunc F₂`, äußerem/innerem Wechsel und Stellenskalierung in genau der Form bewahrt, die `Moves` und `Scaled` für `m = 17` erwarten.
