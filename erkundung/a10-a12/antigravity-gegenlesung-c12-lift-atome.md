Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-gegenlesung-c12-lift-atome · Gegenlesung Dot, C₁₂ gemeinsamer Lift und Atomreste

**Autor:** Antigravity (Gemini 4 Helium). **Auftrag:** [auftrag-antigravity-gegenlesung-c12-lift-atome.md](auftrag-antigravity-gegenlesung-c12-lift-atome.md) (Auftragsnummer `antigravity-gegenlesung-c12-lift-atome`). **Lesestand:** `a8c97f5` (`main`).

**Belegarten.** *übernommen*: direkt aus der genannten Quelldatei zitiert oder abgeglichen. *hergeleitet*: eigene mathematische Prüfung oder Codeanalyse in diesem Bericht. *nachgerechnet*: eigener Nachlauf der mitgelieferten Programme (`projection.cpp`, `lift.cpp`, `trio.cpp`, `zwei.cpp`, `tl_fast.cpp` auf Seed 6, `grad2.py`) sowie eigene Kontrollläufe in `/tmp/` (keine Zusatzdateien im Repo). *vermutet*: nicht ausgeführte Hypothese in Teil 2. Eine Kennzeichnung gilt bis zum nächsten Wechsel.

---

## Teil 1: Urteil

### Gesamtübersicht

| Punkt | Gegenstand | Urteil |
|---|---|---|
| L1 | Lift-Bericht §1: Normierung, Einzelatom mit unabhängigen `τ, υ`, gleicher Fehlerrest, Signaturbijektion | **trägt mit Präzisierung** |
| L2 | Lift-Bericht §2: Projektion (`projection.cpp`), `h = 2..5`, `⟨160, 1⟩`, 9 aktive Typen × 8 + 342 inaktive = 414 | **trägt mit Präzisierung** |
| L3 | Lift-Bericht §3: Gemeinsamer exakter Lift (`lift.cpp`), 27 Seeds, `GL₃(ker M)`-Normierung, Abbruchkappen | **trägt** |
| A1a | Atomreste §1 (Z. 19–23): Projektion mit zwei Einzelatomen (`zwei.cpp`), harte Assertions auf `⟨160, 1⟩` | **trägt mit Präzisierung** |
| A1b | Atomreste §1 (Z. 25–31): Reine Werte `P Pᵀ ⊗ η ∈ B_c ⇒ η ∈ Λ_{P,c}`, Direktheit der sechs `G_σ` (`K_{3,3}`) | **trägt mit Präzisierung** |
| A1c | Atomreste §1 (Z. 33): Momentenwiderspruch — Fall `L₀ = L` | **trägt mit Präzisierung** |
| A1d | Atomreste §1 (Z. 33): Momentenwiderspruch — Fall `L₀ ≠ L` (Verweis `chatgpt-c12-l0-reste.md`) | **Lücke** |
| A1e | Atomreste §1 (Z. 35–39): Gleiche Nullfarbe senkt auf Grad eins in allen Graden | **trägt mit Präzisierung** |
| A2a | Atomreste §2 (Z. 41–51): Dreier-Normalform, 7 Signaturen, Projektion (`trio.cpp`), 13 aktive Typen | **trägt mit Präzisierung** |
| A2b | Atomreste §2 (Z. 53–57): Gemeinsamer Lift Dreieratom (`tl.cpp` / `tl_fast.cpp`), 126 Seeds, `shards/`-Abweichung | **trägt mit Präzisierung** |
| A3 | Atomreste §3 (Z. 59–67): Grad zwei mit Einzelatom, lokaler Filter (`grad2.py`) | **trägt mit Präzisierung** |
| A4 | Atomreste §4 (Z. 69–73): Abgrenzung Nr. 7 / Nr. 8 und Restliste | **übernommen** |

**Hergeleitet.** In beiden Berichten wurde **genau eine echte Lücke** gefunden: der Momentenwiderspruch im Fall `L₀ ≠ L` (Atomreste §1, Z. 33). Er stützt sich auf eine nicht im Repo vorhandene Datei `chatgpt-c12-l0-reste.md` („Dot, Nr.-1-Bericht §3“) und deren dort nicht nachvollziehbare **gemeinsame `q/p`-Relation** ohne Nullgewichte mit gemeinsamer Rohskalierung pro Rahmen. `zwei.cpp` prüft nur die `F₂`-Unabhängigkeit der **Paare** `(q_σ⁰, p_σ⁰)`; die `K`-Unabhängigkeit von `q_σ⁰ + z p_σ⁰` scheitert auf **allen 216** Geraden mit drei aktiven Rahmen. Im Fall `L₀ = L` dagegen trägt der Widerspruch auch ohne die fehlende Datei allein aus `F/λ ⊥ Z₄`. Alle übrigen Ausschlussbehauptungen (Nr. 2 Einzelatom Grad 1, Nr. 1 gleiche Nullfarbe, Nr. 2 Dreieratom Grad 1 sowie der lokale Grad-2-Filter) **tragen** bzw. **tragen mit Präzisierung**.

---

### Klärung des Verweises auf `chatgpt-c12-l0-reste.md`

**Übernommen und hergeleitet.**
- [`chatgpt-c12-atomreste.md`](chatgpt-c12-atomreste.md#L33) Z. 33 verweist auf: *„Die gemeinsame q/p-Relation aus `[Dot, Nr.-1-Bericht §3](.../erkundung/a10-a12/chatgpt-c12-l0-reste.md)` hat auf dem Träger keine Nullgewichte, und die Rohskalierung pro Rahmen ist ein gemeinsamer, von null verschiedener Faktor.“*
- Die Datei `erkundung/a10-a12/chatgpt-c12-l0-reste.md` existiert weder im aktuellen Baum noch in der Git-Historie (`git log --all --stat -- "*l0-reste*"` liefert nur den Auftrag). Im Repo liegt lediglich [`auftrag-chatgpt-c12-l0-reste.md`](auftrag-chatgpt-c12-l0-reste.md), der als Zieldatei `chatgpt-c12-l0-reste.md` verlangte (erstellt in Commit `c176fe3`).
- **Korrektur zur Lesenotiz:** Die Vermutung in [`begleitchat-lesenotiz.md`](begleitchat-lesenotiz.md#L692) (*„Gemeint ist vermutlich `chatgpt-c12-restfaelle.md` §1“*) **deckt die zitierte Aussage inhaltlich nicht ab**:
  - [`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md#L42) §1 Z. 42 behandelt nur `dim Z₄^⊥ = 3`, `F/λ ∈ Z₄^⊥` und `|I| − rk(Z₄|_I) = 3` auf `L₀`, nicht jedoch eine getrennte, gewichtsgleiche Relation für `q` und `p` oder eine gemeinsame Rohskalierung pro Rahmen.
  - [`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md#L66) §3 handelt von **Nr. 8**, nicht von Nr. 1.
  - [`codex-astra-e11-c12-f2.md`](codex-astra-e11-c12-f2.md#L139) §6 Z. 139 liefert nur `∑_{t ∈ L₀} (F_t / λ_t³) h_j(t) = 0` für `h ∈ H` (und mit `a_k F ⊥ Z₄` zusätzlich `(X_t)_k h_j(t)`), was über `H` die Kombination `q_t + z p_t` paart, nicht `q_t` und `p_t` getrennt.
  - Eine Volltextsuche über alle `chatgpt-*.md`, `codex-*.md` und `antigravity-*.md` in `erkundung/a10-a12/` nach `Nullgewicht`, `Rohskalierung`, `q/p` bzw. der gemeinsamen Relation ergibt außer `chatgpt-c12-atomreste.md` selbst keinen Treffer. Die zitierte Aussage stammt offenbar aus einem nicht abgelegten Entwurf oder einem nicht eingespielten Bericht zum Auftrag `auftrag-chatgpt-c12-l0-reste.md`.

---

### A. Lift-Bericht: [`chatgpt-c12-gemeinsamer-lift.md`](chatgpt-c12-gemeinsamer-lift.md)

#### L1. §1: Normierung, Einzelatom und Signaturbijektion — **trägt mit Präzisierung**

**Hergeleitet.**
- **Übernommene Ausgangsdaten (Z. 16):** Opus Nr. 2 hat `(k_H, L, u, d_Ω, q_Ω) = (12, 23, 1, 1, 1)`, `|Ω| = 16`, `|Y| = 43`, `dim S_Y = dim C_Y = 22` (`21` gute Paare + `1` freies Einzelatom), `dim ker Π = 36`. Stimmt mit [`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md#L20-L34) §1 (gegengelesen in [`antigravity-gegenlesung-c12-restfaelle.md`](antigravity-gegenlesung-c12-restfaelle.md#L147-L151)).
- **Vierblock-Umschreibung (Z. 18–22):** Für `(A(v), Q(v)) = (sa + tb, sq + tp)` ist `(a ⊗ q, b ⊗ p, (a + b) ⊗ (q + p); a ⊗ p)` über `F₂` invertierbar (aus den ersten drei Koordinaten erhält man `a ⊗ p + b ⊗ q`, mit der vierten auch `b ⊗ q`). `X` bettet in `V ⊗ Λ` (`dim Λ = 5`) über `M : Λ → Mat₃(F₂)` mit drei unabhängigen Gleichungen ein (`dim X = 12`). `det M(x + zy) ≠ 0` trägt: sonst läge ein `P ⊗ (x + zy) ∈ X_K \ {0}` im gemeinsamen Kern von `H` (im Widerspruch zu `HP₁ = J` mit `dim J = dim X = 12`).
- **Gleicher roher Restvektor (Z. 24–32):**
  - Auf Rang-zwei-`Ω`-Stellen erzwingt `A(v) × Q(v) ∈ (sx + ty) · K³` genau `q = a ⊗ η + d ⊗ x`, `p = b ⊗ η + d ⊗ y` (`d = 0` inaktiv, `d ∈ F₂³`, `η ∈ Λ`; Lösungsraum der 3 unabhängigen linearen Gleichungen an 6 Koeffizienten hat Dimension 3, und `d ↦ A(v) × d` ist injektiv).
  - An der Einzelstelle (`b = 0`) erzwingt `T(v) Q(v) ∥ a` genau `q = a ⊗ τ + d ⊗ x`, `p = a ⊗ υ + d ⊗ y` mit **unabhängigen** `τ, υ ∈ Λ`.
  - **Präzisierung (Z. 32):** Explizit `T(v) = t T_x + s T_y` (mit Dualbasis `T_x, T_y` zu `x, y`) notieren; dann ergibt `(t T_x + s T_y)(sq + tp) ≡ 0 (mod a)` exakt `T_y(q) ≡ 0`, `T_x(p) ≡ 0` und `T_x(q) ≡ T_y(p) (mod a)`, was genau die beiden unabhängigen Anteile `τ, υ` und das gemeinsame `d mod a` liefert.
- **Zweidimensionaler Signaturraum (Z. 34):** Die Signatur `sig(w) = (a × d, b × d)` ist linear aus dem Pfad lesbar (schiefsymmetrischer Teil der `x`-Komponente von `a ⊗ q` und der `y`-Komponente von `b ⊗ p`; die `a ⊗ a`- und `b ⊗ b`-Anteile sind symmetrisch und fallen weg) und verschwindet auf den 21 guten `Y`-Paaren. Wäre ihr Bild nur eindimensional (etwa `F₂(n₀, n₁)`), wäre mindestens ein `n_i ≠ 0` ein konstanter linearer Annullator des Fehlerelements `λ(h) ∈ ℒ \ {0}` (da `a · u(h) = 0`, `b · w(h) = 0` und `ℒ_Y` auf der Einzelstelle `P₀` sitzt). Damit ist die Signaturabbildung auf `Π / B_good` (Dimension `23 − 21 = 2`) bijektiv.

#### L2. §2: Notwendige Projektion und [`projection.cpp`](chatgpt-c12-gemeinsamer-lift/projection.cpp) — **trägt mit Präzisierung**

**Hergeleitet und nachgerechnet.**
- **Lemma S und `h = 2..5` (Z. 38):** In [`fable-beweisarchitektur.md`](fable-beweisarchitektur.md#L107-L115) §3 gilt das allgemeine Lemma S (**ohne** Straffheitsannahme!) für `m = 12, r = 59`: `dim(V ∩ (F₂³ ⊗ U′)³) ≤ 59 − 3j − R_{F₂}(⟨3, 2, 12 − j⟩)`.
  - Für `j = 10` (`R(⟨3,2,2⟩) = 11`): `59 − 30 − 11 = 18 < 21`.
  - Für `j = 11` (`R(⟨3,2,1⟩) = 6`): `59 − 33 − 6 = 20 < 21`.
  - **Präzisierung:** Die in Z. 38 aus Folgerung S1 übernommene Schranke `21 ≤ 2j − 1 ⇒ j ≥ 11` (`X.n ≥ 3h − 4`) nutzt im Original eine straffe Voraussetzung; das direkte Lemma S (ohne Straffheit) erzwingt wegen `R(⟨3,2,1⟩) = 6` sogar `j = 12` (`X.n = 3h − 3`). Dot verwendet also mit `X.n ≥ 3h − 4` eine **streng schwächere** und damit sichere Bedingung.
  - `sum += D.n + 5 − h` (`≥ 21`) ist exakt (`dim{λ ∈ Λ : M(λ)P = 0} = (5 − h) + dim{m ∈ im M : mP = 0}`). `h = 1` ist unmöglich (`det M(x + zy) ≠ 0` erzwingt `M` invertierbar, also `X′ = 0`, sodass die fünfte Koordinate auf `X` nicht benutzt würde).
- **Codeabgleich [`projection.cpp`](chatgpt-c12-gemeinsamer-lift/projection.cpp):**
  - Orbitgeneratoren `movesM[0..3]` entsprechen den von [`codex-astra-c12-rest3/search.cpp`](codex-astra-c12-rest3/search.cpp) übernommenen `GL₃(F₂)`-Erzeugern.
  - `regular(M[x], M[y], 0)` berechnet exakt `det(M[x] + z M[y]) ∈ F₂[z]`.
  - Das `break` in Z. 72 (erstes gültiges `t`) ist verlustfrei: zwei gültige `t₁, t₂` unterscheiden sich um `s` mit `M(s)a = M(s)b = 0`, sodass die Differenz im Pfad in `B` (Z. 114) und in der vierten Koordinate in `freeRows` (Z. 121–122) liegt. Analog für die unabhängigen `t₁, t₂` in `ybank` (Z. 76–79).
  - `target = 9h − 9 − freeRows.n + 2` (Z. 84) ist exakt (`dim(V ⊗ X′) = 9h − 9` plus `2` Signaturdimensionen).
  - **Eigener Lauf:** Exakt identisch zu [`ausgabe.txt`](chatgpt-c12-gemeinsamer-lift/ausgabe.txt#L1-L12): `spaces 65, regular 951, trials 387810, rank 2684, compatible 12`; alle 12 Überlebenden in `h = 2`, `⟨160, 1⟩` (`M(1)` annulliert `L = ⟨2, 4⟩`, `M(160)` annulliert `d₀ = 1` und tauscht `2 ↔ 4`).
- **Normalisierung und 9 aktive Typen (Z. 42–50):** Innere Scherung `x ↦ x + y` überführt `(160, 161)` in `(1, 161)` bei festem `b = 0`. `Stab_{GL₃(F₂)}(d₀, L)` normiert `s.a ∈ {3, 5, 7}` auf `3 = d₀ + 2`, und `d ↦ d + s.a` normiert `s.d ∈ {1, 2}` auf `1`. Die drei Zeilen I–III (`a, b, d, η`) ergeben nachgerechnet exakt `9 × 8 = 72` aktive Produkte (`cross(a, d) = 4, 2, 6` für `P = 2, 4, 6`; `cross(b, d) = 0`), dazu `6 × 15 + 36 × 7 = 342` inaktive, zusammen `414` (`bank 414`). (Die Funktion `prepare()` und `frames`/`tests` in `projection.cpp` Z. 40–55 sind ungenutzter Code aus Astras Vorlage.)

#### L3. §3: Gemeinsamer exakter Lift und [`lift.cpp`](chatgpt-c12-gemeinsamer-lift/lift.cpp) — **trägt**

**Hergeleitet und nachgerechnet.**
- **Äquivalenztest (Z. 54–58):** Die 21 guten Paare spannen `(∏_c B_c) × B` (`dim B = 21`, punktweise direkt über `c` und `P`, da eine Überschneidung zweier Farben am selben Punkt oder eine Nicht-Direktheit über die einzige Relation `∑_{P ∈ PG(2,F₂)} P Pᵀ = 0` die Unabhängigkeit der 21 guten Paare verletzte). Für feste gute Farbräume, Einzelstelle `s` und Referenz `r` ist das Bestehen von `Π_c(w) − i Π_c(s) − j Π_c(r) ∈ B_c` für `c = 0, 1, 2` zusammen mit Rang `15 = 36 − 21` der `[w₄ − i s₄ − j r₄]` in `(V ⊗ X) / B` exakt äquivalent zur Ergänzbarkeit zu `59` Produkten mit Zielrang `36`.
- **Vollständigkeit der 27 Seeds (Z. 60, [`lift.cpp`](chatgpt-c12-gemeinsamer-lift/lift.cpp#L319-L331)):** `z` hat Dimension `17` (`12` reine Pfadrichtungen + `4` reine Ausgaberichtungen + `1` inaktive Ausgaberichtung `2 ⊗ 4 ⊗ A`). `redp` projiziert in `(V ⊗ X′) / pure` (9 Bit pro Block); `z1.n == 23` verlangt `17 + 1 (sing) + 5 (aktive Ω-Zeilen) = 23` (`4` verbleibende Zielrichtungen + `2` Signaturen). Zwei identische Typen können `z1.n` nicht beide erhöhen. Der Tausch `t = (m&7) | ((m&56)<<3) | ((m&448)>>3)` tauscht `P = 4` und `P = 6` unter Fixierung von `d₀ = 1, P = 2, left = 3, delta = 1` sowie der Bilinearformen `M(1)` (`u₁ v₁`) und `M(160)` (`u₂ v₄ + u₄ v₂`) über `F₂` (da `u₂ (v₂ + v₄) + (u₂ + u₄) v₂ = u₂ v₄ + u₄ v₂` in Charakteristik 2). Weil `m > t` verwirft, wenn `m` kein `P = 4`-Element (aber ein `P = 6`-Element) hat, garantiert `fst ∈ {3, 4, 5}` (Z. 337) keinen Fallverlust.
- **`GL₃(ker M)`-Normierung und `split` (Z. 25–26, 98–109, 252–273):** `qbase = pure[3] & (A | D)` ist exakt, weil `nn(3) = 7` weder `A`- noch `D`-Bit zulässt. Da alle bisher erzeugten `pure[p]` in `span(e₁, …, e_r, A, D)` liegen, bleibt `pure[p] ^ (qbase | k)` unter `Stab_{GL₃(F₂)}(e₁, …, e_r)` äquivariant, und `k ∈ {0, …, min(7, 2^r)}` durchläuft exakt alle Bahnen. In `split` wird die eindeutige Relation `∑_P P Pᵀ = 0` durch die Schleife `q = 0..31` vollständig abgedeckt.
- **Abbruchkappen (Z. 62, 156–250):**
  - `budget < 21` (Z. 246): `dim(s.p[z]) = ctz(popcount(s.p[z]) + 1)` (korrekt, da `extend` die `0` nicht setzt, also `|s.p[z]| = 2^d − 1`); monoton nicht wachsend in `j`, daher ist `break` sicher.
  - `next.size() < 16` und `upper.n < 36` (mit `bb ⊆ fullB`, `dim fullB = 22`) sind notwendige Bedingungen.
  - `colored` (Clique-Test auf paarweise gemeinsamer Hebbarkeit): bricht bei `n > 70` (Z. 158) oder erschöpftem Budget `12000` (Z. 168) mit `false` ab (verwirft dann **nicht**).
  - `outputBranches` (Z. 229–242): `diff[n] >> bit & 1` verzweigt nach einem Produkt, das den gewählten fehlenden Ausgabepivot trägt; jede gültige Vervollständigung muss mindestens ein solches Produkt enthalten.
- **Eigener Lauf:** Vollständig wiederholt, **zeichengleich** mit [`ausgabe.txt`](chatgpt-c12-gemeinsamer-lift/ausgabe.txt#L13-L45) (`27/27` Seeds, `5260` Blätter, max. `10` Kandidaten, max. Ausgaberang `8 < 15`).

---

### B. Atomreste-Bericht: [`chatgpt-c12-atomreste.md`](chatgpt-c12-atomreste.md)

#### A1a. §1 (Z. 19–23): Projektion mit zwei Einzelatomen ([`zwei.cpp`](chatgpt-c12-atomreste/zwei.cpp)) — **trägt mit Präzisierung**

**Hergeleitet und nachgerechnet.**
- Die Reduktion auf `B_c` und zwei Rang-eins-Anker (jeweils mit unabhängigem `τ, υ`) entspricht L1/L2 mit `U = 0` (`21` gute Paare + `2` Einzelatome = `43` `Y`-Stellen, `15` `Ω`-Stellen, `dim S_Y = 21`, `dim(S / S_Y) = 2`).
- **Präzisierung zum Signaturfilter (Z. 90):** `cross(f&7, g&7) | cross(f>>3, g>>3) | (cross(f&7, g>>3) ^ cross(f>>3, g&7)) == 0` überspringt genau Paare mit `f₀ + z f₁ ∥ g₀ + z g₁` über `F₂(z)`. Für verschiedene `f, g ∈ F₂⁶ \ {0}` heißt das `f₀, f₁, g₀, g₁ ∈ F₂ n` für ein festes `n ∈ F₂³ \ {0}`; dann lägen sowohl `u(h)` als auch `w(h)` in `K n`, und `a · u = 0`, `b · w = 0` ergäben einen konstanten linearen Annullator `n` in `S` (unmöglich in Nr. 1, da `U = 0` und `S = HP₂` ohne Annullator). Der Filter ist daher sound. (Die fehlende `!(f&7)&&!(g&7)`-Prüfung aus dem ungenutzten `prepare()` macht den Lauf nur größer, also sicher.)
- **Eigener Lauf:** Zeichengleich mit [`zwei-moment.txt`](chatgpt-c12-atomreste/zwei-moment.txt) (`spaces 65, regular 951, trials 608364, compatible 216`, alle in `⟨160, 1⟩`).
- **Was die Assertions (Z. 114–122) wirklich prüfen:**
  - Auf `L = ⟨2, 4⟩` (`n = 1`) gibt es keine kompatiblen aktiven Rahmen (`assert(n != 1 && qp)`).
  - Außerhalb `L` hat jeder kompatible aktive Rahmen `(a, b)` ein eindeutiges, von null verschiedenes projektiertes Paar `(q, p) ∈ F₂³⁰` (`assert(newkey || it->second == qp)`).
  - Die Paare `(q, p)` verschiedener kompatibler aktiver Rahmen derselben Geraden `n ≠ 1` sind über **`F₂`** linear unabhängig (`assert(h.add(kv.second))`) — **nicht** jedoch die kombinierten Vektoren `q + z p ∈ K¹⁵` (siehe A1d!).

#### A1b. §1 (Z. 25–31): Reine Werte und Direktheit der `G_σ` — **trägt mit Präzisierung**

**Hergeleitet.**
- **`P Pᵀ ⊗ η ∈ B_c ⇒ η ∈ Λ_{P,c}` (Z. 25–29):** Die einzige Relation zwischen den sieben `Q Qᵀ` ist ihre Summe. Eine abweichende Darstellung lieferte `δ ∈ Λ \ {0}` mit `δ ∈ Λ_{Q,c}` für alle sechs Punkte `Q ≠ P`, also sechs unabhängige gute `Y`-Paare im höchstens dreidimensionalen rechten Raum `V ⊗ ⟨δ⟩`. Nach Lemma S (`fable-beweisarchitektur.md` §3, **ohne** Straffheitsannahme!) gilt mit `m = 12, r = 59, j = 3` und `R_{F₂}(⟨3, 2, 9⟩) ≥ 45` (übernommen, A₉): `59 − 9 − 45 = 5 < 6`. **Präzisierung:** Direkt Lemma S mit `R_{F₂}(⟨3, 2, 9⟩) ≥ 45` zitieren, statt nur die straffe Folgerung S1 (`2j − 1`).
- **Direktheit der sechs `G_σ` (Z. 31):** Vollständig dicht. In `∑_{σ ∈ S₃} g_σ = 0` erzwingt die Farbdirektheit am Punkt `P ∈ L₀` jeweils `g_{σ₊} = g_{σ₋}` (in `F₂`) für das einzige gerade/ungerade Paar mit `σ₊(P) = σ₋(P) = c`. Der Paarungsgraph zwischen `A₃` und `S₃ \ A₃` ist `K₃,₃` (zusammenhängend), also sind alle sechs `g_σ` gleich einem `g ∈ Λ_{P,0} ∩ Λ_{P,1} = {0}`.
- **Inaktive Produkte und Differenzen aktiver Hebungen (Z. 31):** Ein inaktives Produkt auf `σ = (a, b)` hat `q = a ⊗ η, p = b ⊗ η` mit Pfad `(a aᵀ, b bᵀ, (a + b)(a + b)ᵀ) ⊗ η ∈ ∏ B_c`, also `η ∈ G_σ`. Für zwei aktive Hebungen `w₁, w₂` desselben Rahmens `σ` und desselben projektierten `(q, p)`-Paars gilt `d₁ = d₂` (**Präzisierung:** explizit aus der linearen Unabhängigkeit von `M(x), M(y) ∈ ⟨160, 1⟩` in `Λ / ker M`, sodass `(d₁ − d₂) ⊗ x ∈ a ⊗ Λ` und `(d₁ − d₂) ⊗ y ∈ b ⊗ Λ` mod `ker M` auf `d₁ − d₂ ∈ ⟨a⟩ ∩ ⟨b⟩ = {0}` zwingt). Dann ist `w₁ − w₂` inaktiv mit Label in `G_σ`, und für `L₀ ≠ L` gilt `G_σ ⊆ ker M`, da kein von null verschiedenes Element von `⟨A, D⟩` alle drei Punkte von `L₀` annulliert.

#### A1c. §1 (Z. 33): Momentenwiderspruch, Fall `L₀ = L` — **trägt mit Präzisierung**

**Hergeleitet.**
- Auf `L₀ = L = ⟨2, 4⟩` sind nach `zwei.cpp` (`assert(n != 1)`) alle Produkte inaktiv, ihre Labels liegen in `ker M + ⟨A⟩` (Dimension `4`).
- Nach Helium §5.2 (`antigravity-c12-reste.md` §5.2) liegen auf `supp(F)` mindestens vier verschiedene geordnete Rahmen `σ` von `L₀`. Jedes Produkt hat ein von null verschiedenes Label (`g_t ≠ 0`), also gibt es mindestens vier direkte, nichttriviale `G_σ` in `ker M + ⟨A⟩`. Das erzwingt **genau vier** eindimensionale `G_σ` und damit **höchstens ein** Produkt `t` je Rahmen `σ` auf `L` (zwei Produkte mit gleichem Rahmen und Label wären linear abhängig).
- **Präzisierung (unabhängig von `chatgpt-c12-l0-reste.md`!):** Für `L₀ = L` braucht man die fehlende `q/p`-Relation gar nicht. Aus `F/λ ⊥ Z₄` (`codex-astra-e11-c12-f2.md` §6 Z. 139) folgt `∑_{t ∈ L} w_t h_j(t) = 0` mit `w_t = F_t / λ_t³` (`w_t ≠ 0` für `t ∈ supp(F)`). Die drei `ker M`-Generatoren `T₀, T₁, T₂` liefern direkt den `ker M`-Anteil von `g_t`; der vierte Generator `T₃(z)` bildet `A` auf einen festen, von null verschiedenen Skalar `c_A(z) ∈ K*` ab (da `M(A) = 1` Rang `1` und `M(x + zy)` Rang `3` hat, also `A ∉ K(x + zy)`). Damit folgt `∑_{t ∈ L} w_t g_t = 0` in `(ker M + ⟨A⟩)_K`. Die Direktheit der `G_σ` (über `F₂`, daher auch über `K`) trennt diese Summe rahmenweise zu `w_t g_t = 0` — Widerspruch zu `w_t ≠ 0, g_t ≠ 0`.

#### A1d. §1 (Z. 33): Momentenwiderspruch, Fall `L₀ ≠ L` — **Lücke**

**Hergeleitet und nachgerechnet.**
- **Fehlende Voraussetzung:** Der Schluss *„Durch die oben nachgerechnete Unabhängigkeit der aktiven Projektionspaare muss jedes dort auftretende aktive Rahmenpaar mindestens zweimal vorkommen: Bei einmaligem Auftreten wäre sein Koeffizient ungleich null“* setzt voraus, dass es ein Gewicht `w_t` (`w_t ≠ 0` für `t ∈ supp(F)`) gibt, das **gleichzeitig** `∑_t w_t q_t = 0` **und** `∑_t w_t p_t = 0` (also `∑_t w_t (q_t, p_t) = 0`) erfüllt — exakt jene „gemeinsame q/p-Relation“, für die Dot auf die **nicht vorhandene Datei** `chatgpt-c12-l0-reste.md` §3 verweist.
- **Konkretes Gegenbeispiel gegen einen Ersatz durch `∑ w_t (q_t + z p_t) = 0`:** Ein eigener Kontrolllauf (`/tmp/zwei_qpz.cpp`, Abwandlung von `zwei.cpp`) prüft für alle `216` Überlebenden die `K`-lineare Unabhängigkeit der kombinierten Vektoren `q_σ⁰ + z p_σ⁰ ∈ K¹⁵` (in `F₂¹⁰` mit `T¹⁰ + T³ + 1`, `z = T`). Ergebnis:
  - `qpz_tot = 648` (`size 1: 72`, `size 2: 360`, `size 3: 216`);
  - **`qpz_fail = 216`** — **alle 216** Geraden mit drei aktiven Rahmen sind über `K = F₂(z)` **linear abhängig**.
  - Beispiel (Gerade `n = 2 = {1, 4, 5}`, `(x, y) = (1, 2)`):
    - `(4, 1)`: `q = (1, 0, 2), p = (1, 0, 2)` (`d = 5, t = 3`);
    - `(5, 1)`: `q = (1, 0, 0), p = (1, 0, 2)` (`d = 4, t = 1`);
    - `(4, 5)`: `q = (1, 0, 2), p = (0, 0, 2)` (`d = 1, t = 2`).
    Als Paare `(q, p) ∈ F₂³⁰` sind die drei linear unabhängig; als `v_i = q_i + z p_i ∈ K¹⁵` erfüllen sie dagegen `(1 + z + z²) v₁ + z(1 + z) v₂ + (1 + z) v₃ = 0` über `F₂(z)` mit drei von null verschiedenen Gewichten.
- **Kein trivialer Ersatz durch `F₂`-Konstanz:** Auf `L₀ = {1, 4, 5}` hat keines der `15` Viertupel von Rahmen einen in `F₂` konstanten Kernvektor von `(1, X₀, X₂)` (nachgerechnet über `F₂¹⁰`). Aus `F/λ ⊥ Z₄` und `a_k F ⊥ Z₄` folgt unmittelbar nur `∑_{t ∈ L₀} w_t (1, X_t) h_j(t) = 0`, wobei `h₃(t)` auf aktiven Rahmen nur die eine Kombination `z α_t + β_t` sieht (im Beispiel oben `1 + z, z, 1`), nicht `(α_t, β_t)` bzw. `(q_t, p_t)` getrennt.
- **Folge:** Unter Annahme der zitierten gemeinsamen `q/p`-Relation trägt der Rest des Arguments in Z. 33 exakt (bei `L₀ ≠ L` erzwingt jedes einfach auftretende aktive Rahmenpaar einen Widerspruch, sodass jeder der ≥ 4 Rahmen in `supp(F)` mindestens ein nichtnulliges Element in `G_σ ∩ ker M` beiträgt, gegen `dim ker M = 3`). Solange die gemeinsame `q/p`-Relation im Repo jedoch weder belegt noch hergeleitet ist, ist der Ausschluss von **Nr. 1, zwei Einzelatome, Grad eins** im Fall **`L₀ ≠ L`** eine **Lücke**. (Bei genau `|I| = 4` Rahmen erzwingt `rk(Z₄|_I) = 1` immerhin `h_j` konstant auf `I`, aber nicht für `|I| ∈ {5, 6, 7}`.)

#### A1e. §1 (Z. 35–39): Gleiche Nullfarbe senkt auf Grad eins — **trägt mit Präzisierung**

**Hergeleitet.**
- Wähle `p` (`v = (0, 1)`) als gemeinsame Nullfarbe beider Einzelstellen; dann `w_Y = 0` und wegen `U = 0` identisch `w = 0`. Auf jedem Rohrahmen `(α, β)` gibt `b × p(h) = 0` genau `u_t = (α + z β) × e_t(z) ∥ N_t` (binäre Normale).
- Weil `S = ker Γ` in der physischen Normierung über `F₂` definiert ist ([`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md#L22) §1 Z. 22), sind die eindeutigen Hebungen `g₁, g₂ ∈ ℒ` der beiden Einzelkoordinaten binäre Vektoren in `F₂^{Ω ∪ Y}`, nehmen also auf `Ω` nur Werte in `{0, 1}` an (Masken `00, 10, 01, 11`).
- In `u = D(z) g₁ + E(z) g₂` sind `D, E ∈ K³` über `K` linear unabhängig (sonst hätte ein `L ⊥ E` eine Nichtnullrichtung `c g₁ + g₂ ∈ S` annulliert).
- **Präzisierung (nur Maske `11`):** Warum mindestens zwei Masken vorkommen müssen, ist in einem Satz zu ergänzen: Käme nur `11` vor, verschwände `g₁ + g₂ ∈ S \ {0}` auf ganz `Ω` und würde auf `Y` von der Geraden durch `{P₁, P₂}` annulliert. Fehlt `11`, annulliert `N₁₀` ganz `g₁` (da `P₁ · D = 0 ⇒ P₁ · N₁₀ = 0`).
- **Alle drei Masken:** `D = κ₁ N₁₀, E = κ₂ N₀₁, D + E = κ₃ N₁₁` mit `N₁₀, N₀₁` unabhängig über `F₂` erzwingt `N₁₁ = N₁₀ + N₀₁` und `κ₁ = κ₂ = κ₃ =: κ`.
- **Nur `10, 11` (analog `01, 11`):** `D = κ N₁₀, D + E = μ N₁₁`. Aus `a · u = 0` am zweiten Atom `P₂` folgt `E(P₂) = κ N₁₀(P₂) + μ N₁₁(P₂) = 0` (auch falls `P₁ = P₂`, da `g₁, g₂` unabhängige Koordinaten an `P` sind). Sind `κ, μ` über `F₂` unabhängig, verschwinden beide binären Werte `N₁₀(P₂) = N₁₁(P₂) = 0`, und `N₁₁` annulliert ganz `g₂`; also gilt `κ = μ`.
- **Senkung auf Grad eins (Z. 39):** Am Einzelatom `i ∈ {1, 2}` gilt `P_i × T(z)(p_i) = κ(z) N_i` und aus `T(z)(q_i + z p_i) ≡ 0 (mod P_i)` zusätzlich `P_i × T(z)(q_i) = z κ(z) N_i`. Mit der nach Definition injektiven `F₂`-linearen Abbildung `Φ : 𝒟_{rel} / H₀ → (F₂³ / ⟨P₁⟩)² × (F₂³ / ⟨P₂⟩)²` und einer `F₂`-linearen Linksinversen `Ψ` auf dem Umgebungsraum folgt `T(z) = κ(z) (z Ψ(v₁, 0; v₂, 0) + Ψ(0, v₁; 0, v₂))`. **Präzisierung:** Schreibt man `κ = a / b` mit teilerfremden `a, b ∈ F₂[z]`, erzwingt `gcd(z v₁, v₁) = 1` in `F₂[z]` sofort `b = 1` (also `κ ∈ F₂[z]`), und die Primitivität von `T(z)` gibt `κ = 1`, somit `deg T(z) ≤ 1` (Grad `0` ist nach `restfaelle.md` §1 Z. 38 unmöglich).
- **Wirkung von A1d:** Die Reduktion auf Grad eins trägt vollständig. Da Grad eins bei Nr. 1 wegen A1d im Fall `L₀ ≠ L` noch eine Lücke hat, überträgt sich dieser Vorbehalt auf den Gesamtausschluss der gleichen Nullfarbe in höheren Graden (bei `L₀ = L` ist er geschlossen).

#### A2a. §2 (Z. 41–51): Dreier-Normalform und [`trio.cpp`](chatgpt-c12-atomreste/trio.cpp) — **trägt mit Präzisierung**

**Hergeleitet und nachgerechnet.**
- **Dreier-Büschel (Z. 43–47):** Am Dreieratom `P` mit Farben `s, t, s + t` erzwingt `∑ Q_i = 0` zusammen mit den Querbedingungen an den Differenzen exakt `Q₁ = s L + t(M + R)`, `Q₂ = s(L + R) + t M`, `Q₃ = s L + t M` mit `R = P ⊗ ρ` (in `Ξ`). Die Signaturen sind `(P × d, 0)`, `(0, P × d)` und `(P × d, P × d)` mit `P × d ≠ 0` (sonst läge der erste Fehler auf `Y` in `U`, das nicht annullierbar ist). Die drei Pfade summieren sich zu `0`, der vierte Wert ihrer Summe ist `P ⊗ R` (reiner Punktspann, muss `B` erweitern).
- **Signaturraum (Z. 49):** Dimension `3` (die sechs Fehlerkomponenten liegen in der festen Erweiterung der Dreier-Summen-Null-Ebene durch `U`, Dimension `3`; die zwei Atomsignaturen spannen `2` `F₂`-Richtungen `(P × d, 0)` und `(0, P × d)` auf, generisch nur eine `K`-Richtung `K(P × d)`, während der Fehler Komponentenrang `2` hat, also braucht man genau eine `Ω`-Referenz außerhalb dieser Ebene). Es müssen alle `7` Nichtnullsignaturen gekoppelt werden.
- **Codeabgleich [`trio.cpp`](chatgpt-c12-atomreste/trio.cpp):**
  - `sum < 20 || X.n < 3*h − 4` (Z. 123): exakt für `20` gute Paare (hier ist `j ≥ 11` nach Lemma S scharf: `59 − 33 − 6 = 20`).
  - `r1 = item(a, 0, d, q, p)`, `r2 = item(0, a, d, q, p)` (Z. 86): das Weglassen von `R = P ⊗ ρ` (mit `M(ρ)P = 0`) ist in der Projektion exakt, da `P ⊗ (P ⊗ ρ) ∈ B ⊆ freeRows`.
  - Signaturwechsel `m = i ^ ((i & 4) ? (j & 3) : 0)` (Z. 100) ist exakt; `target = 9h − 9 − freeRows.n + 3` (Z. 91) ist exakt (`3` Signaturdimensionen).
  - **Eigener Lauf:** Zeichengleich mit [`trio.txt`](chatgpt-c12-atomreste/trio.txt) (`spaces 100, regular 3891, trials 971730, rank 12360, compatible 36`), alle in `⟨160, 1⟩`.
- **Normalisierung der 36 Treffer (Z. 51):** Alle `6` geordneten Paare `(M[x], M[y])` aus `{1, 160, 161}` werden durch inneren `GL₂(F₂)`-Wechsel auf `(1, 161)` gebracht. `Stab_{GL₃(F₂)}(d₀, L)` bringt `left ∈ {3, 5, 7}` auf `3 = 1 + 2`. **Präzisierung:** Für `left = 3` sind `delta = 1` und `delta = 2` (`1 ^ 2 = 3 = left`) gleichwertig durch Ersetzen von `d ↦ d + left` (Absorption von `left ⊗ x, left ⊗ y` in `L, M`), analog bei `left = 5, 7`.
- **13 aktive Typen:** [`tl_fast.cpp`](chatgpt-c12-atomreste/tl_fast.cpp#L313-L350) regeneriert die aktive Bank unabhängig und bestätigt `assert(got == want)` für alle `8` normierten projizierten Referenzen (`common bank 13`). `13 × 8 + 342 = 446` Produkte. Für `P = 3` gilt `applyM(1, 3) = 1, applyM(160, 3) = 4, applyM(161, 3) = 5` (alle `≠ 0`), sodass `ρ ∈ ker M \ {0}` exakt ist.

#### A2b. §2 (Z. 53–57): Gemeinsamer Lift Dreieratom ([`tl.cpp`](chatgpt-c12-atomreste/tl.cpp), [`tl_fast.cpp`](chatgpt-c12-atomreste/tl_fast.cpp)) — **trägt mit Präzisierung**

**Hergeleitet und nachgerechnet.**
- **Seed-Reduktion (Z. 55, `tl_fast.cpp` Z. 354–365):** `z` hat Dimension `17`, plus `2` Anker (`anchors[0], anchors[1]`), plus `5` aktive `Ω`-Typen ergibt `z1.n == 24` (`17 + 4` Zielrichtungen + `3` Signaturen). Die Symmetrie `sw(v) = v ^ ((v & 4) ? 2 : 0)` fixiert `M(1), M(160), d₀ = 1, P = 2, left = 3, delta = 1` (vgl. L3) und liefert `126` Seeds. `fst` (Z. 373) existiert stets, da `z1.n == 24` ein Element mit Bit `2` in `sig` erzwingt. Die Signatur-Umbasisierung in Z. 378 und ihre Rücksetzung in Z. 383 sowie `v.sig ^ ((v.sig & 4) ? (anchors[2].sig & 3) : 0)` in Z. 283 sind exakt.
- **`GL₃(ker M)`-Normierung (Z. 379–381):** `t ∈ {0, 1}`, `u ∈ {0, …, bound(t)}`, `r ∈ {1, …, bound(next_r(t, u))}` (`r ≠ 0`, weil `P ⊗ R` den guten Raum erweitern muss) ist exakt.
- **Präzisierung (Prosa vs. Code bei `triopure = P ⊗ R`):**
  - Die Prosa (Z. 55) verlangt Rang `15` *„im gemeinsamen Quotienten modulo der 20 guten reinen Werte **und `P ⊗ R`**“*.
  - Im Code ([`tl.cpp`](chatgpt-c12-atomreste/tl.cpp#L70-L88), [`tl_fast.cpp`](chatgpt-c12-atomreste/tl_fast.cpp#L70-L88)) enthält `bb` jedoch **nur** die `20` guten reinen Werte (`assert(bb.n == 20)`), **nicht** `triopure = out(3, rr)`! (Im `upper`-Test Z. 233 ist `triopure ∈ fullB` hingegen automatisch enthalten.) Ein echtes Verfahren müsste `rk(bb + ⟨triopure⟩ + lift) = 36` erfüllen, also `lift.n ∈ {15, 16}` (bei `16` würde `assert(lift.n <= 15)` in Z. 88 abbrechen, nicht still verwerfen). Da der höchste beobachtete Rang nur `10` ist, folgt `rk(bb + ⟨triopure⟩ + lift) ≤ 20 + 1 + 10 = 31 < 36`; das Ausschlussurteil bleibt vollständig unberührt.
  - (Kleinigkeit: `|| s.n == 20` in Z. 230 ist nach `if (s.n == 20) { leaf(s); return; }` in Z. 228 toter Code aus `lift.cpp`.)
- **Abweichung in `shards/`:** Ein `diff -u tl.cpp tl_fast.cpp` zeigt exakt eine inhaltliche Änderung: die zusätzliche (sounde!) Zeile `if (s.p[3] >> triolabel & 1) { pruned++; return; }` in `tl_fast.cpp` Z. 225. Ein eigener Lauf von `tl_fast 6` liefert `completed 616, best slots 10, best exact lift rank 7`, während `shards/0.txt` `completed 1454, best slots 10, best exact lift rank 7` meldet — `shards/` stammt also sehr wahrscheinlich aus `tl.cpp` (ohne die `triolabel`-Beschneidung). Der vom Begleitchat gemeldete vollständige Neulauf von `tl_fast` über alle sechs Shards (`126/126` Seeds, max. Kandidatenzahl `19`, max. Ausgaberang `10`) ist hier **übernommen**.

#### A3. §3 (Z. 59–67): Grad zwei mit Einzelatom ([`grad2.py`](chatgpt-c12-atomreste/grad2.py)) — **trägt mit Präzisierung**

**Hergeleitet und nachgerechnet.**
- Ein primitiver Grad-2-Kern eines `2 × 3`-Linearstifts über `F₂` hat drei unabhängige Koeffizienten (Kronecker-Normalform mit Zeilen `(z, 1, 0)`, `(0, z, 1)` und Kern `(1, z, z²)ᵀ`), sodass der erste Fehler am Einzelatom eine primitive lineare Richtung `E(z) = e₂ + z e₁` mit zwei über `F₂` unabhängigen Koeffizienten ist (`GL₃(F₂)`-normalisierbar ohne Nebenbedingung an `P`, da `e₁, e₂` modulo `P` unabhängig sind).
- **Präzisierung zum Kürzen des `z²`-Terms (Z. 61):** Schreibt man `T(z)(q_t + z p_t) = (a + zb) h_t(z)` mit `h_t(z) = h₀ + z h₁ + z² h₂`, so erzwingt der `z³`-Koeffizient `T₂(p_t) = h₂ b`. Dadurch hat `T(z)(p_t) + h_t(z) b = x + zy` nur noch Grad `≤ 1` in `z`, und in Charakteristik 2 ergibt sich exakt `u(h)_t = (a + zb) × T(z)(p_t) + (a × b) h_t(z) = (a + zb) × (x + zy)`.
- Da `U` eindimensional und `S` binär definiert ist, stimmt das Polynom `E(z) × u(h)_t ∈ F₂[z]³` auf dem gesamten Träger von `U` **exakt** überein (nicht nur bis auf Skalar in `K`). `grad2.py` prüft alle `42` Rahmen `(a, b)` und alle `64` Paare `(x, y) ∈ F₂³ × F₂³` und testet die notwendige Bedingung `rk_{F₂(z)}{a + zb} = 3` (kein linearer Annullator von `U`).
- **Eigener Lauf:** Zeichengleich mit [`grad2.txt`](chatgpt-c12-atomreste/grad2.txt) (`125` nichtnullige Signaturen, davon `12` mit Rang `2`, die fallen, und `113` mit Rang `3`).

#### A4. §4 (Z. 69–73): Abgrenzung Nr. 7 / Nr. 8 — **übernommen**

Kein neuer Ausschluss beansprucht; durch die Lücke A1d ist **Nr. 1 (zwei Einzelatome, Grad 1, `L₀ ≠ L`)** bis zur Belegung der gemeinsamen `q/p`-Relation wieder zur Restliste hinzuzuzählen (ebenso der zugehörige Fall gleicher Nullfarbe bei `L₀ ≠ L`).

---

### Wo `F₂` gebraucht wird

**Hergeleitet.**
- **Lift-Bericht (§§1–3):** `F₂` wird durchgängig benötigt: für die binäre Vierblock-Basis und die drei binären Nullfarben, für Fables Lemma S (`R_{F₂}(⟨3,2,k⟩)` für `k = 1, 2`), für die `GL₃(F₂)`-Orbitaufzählung der `M`-Räume und der `42` Rahmen in `projection.cpp`, für `∑_{P ∈ PG(2,F₂)} P Pᵀ = 0` in `split`, für die `sw`-Symmetrie (`u₂ v₂ + u₂ v₂ = 0` in Charakteristik 2) und die `GL₃(ker M)`-Normierung sowie für sämtliche Rang- und Liftrechnungen in `lift.cpp`. Die Transzendenz von `z` über `F₂` trägt `det M(x + zy) ≠ 0` und die `F₂[z]`-Polynomtests.
- **Atomreste §1 (`zwei.cpp`, `G_σ`, Momentenwiderspruch):** `F₂` trägt den `K₃,₃`-Beweis (in `∑ g_σ = 0` folgt aus `g_{σ₊} + g_{σ₋} = 0` direkt `g_{σ₊} = g_{σ₋}` ohne Vorzeichenprobleme; ebenso genau drei Farben und drei Punkte pro Gerade), Lemma S für `P Pᵀ ⊗ η ∈ B_c` (hier sogar über `R_{F₂}(⟨3,2,9⟩) ≥ 45` aus A₉), die `F₂`-Unabhängigkeit der `(q, p)`-Paare in `zwei.cpp` (deren Hochhebung nach `K` nur bei gemeinsamen `q/p`-Gewichten greift) und die binäre Definition von `S` in der Senkung bei gleicher Nullfarbe (`g₁(t), g₂(t) ∈ {0, 1}`, `N₁₁ = N₁₀ + N₀₁`, `gcd(z v₁, v₁) = 1` in `F₂[z]`).
- **Atomreste §2 (`trio.cpp`, `tl_fast.cpp`):** Wie im Lift-Bericht, zusätzlich die binäre Dreier-Summen-Null-Ebene (`ℓ₃ = ℓ₁ + ℓ₂`) und die `F₂`-Kombinatorik der `13` Typen und `126` Seeds.
- **Atomreste §3 (`grad2.py`):** Charakteristik 2 für das Wegheben von `h_t(z)(a × b)` in `u_t`, `F₂`-Binarität von `S` (damit `f_t ∈ {0, 1}` auf `supp(U)`), `42` binäre Rahmen, `64` Paare `(x, y)` und `detpoly` in `F₂[z]`.

---

## Teil 2: Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **Schließung der Lücke A1d über `Z₄|_I` bzw. direkten `q/p`-Beweis (`vermutet`).** Für `L₀ ≠ L` könnte untersucht werden, ob sich die zitierte gemeinsame `q/p`-Relation tatsächlich aus `F ⊥ C ∩ K^Ω` herleiten lässt — oder ob eine kurze endliche Prüfung von `rk(Z₄|_I) = |I| − 3` auf den kompatiblen aktiven Rahmen von `zwei.cpp` (für `|I| ∈ {4, 5, 6, 7}`) die Lücke unabhängig schließt (`|I| = 4` erzwingt bereits konstantes `h₃`).
2. **Strengere Schranke in `projection.cpp` für Einzelatome (`vermutet`).** Mit dem direkten Lemma S (`59 − 3·11 − R_{F₂}(⟨3,2,1⟩) = 20 < 21`) ließe sich bei `21` guten Paaren bereits `j = 12` (`X.n = 3h − 3`) erzwingen, was für künftige Projektionsläufe (etwa Nr. 1 mit Dreieratom) den Suchraum weiter verkleinern dürfte.
3. **Bereinigung von `tl_fast.cpp` und `shards/` (`vermutet`).** Ein kurzer Nachzug in `tl_fast.cpp` (`triopure` explizit zu `bb` in `leaf()` addieren, `assert(lift.n <= 15)` damit deckungsgleich mit der Prosa machen) und eine einheitliche Ablage der von `tl_fast` erzeugten Shards würden die Code-Prosa-Übereinstimmung vollständig herstellen.
