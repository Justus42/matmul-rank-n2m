Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Opus’ H6-Strang bei 14.3, u = 0

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-h6-opus.md` (Auftragsnummer `antigravity-gegenlesung-h6-opus`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben. Rechenläufe ausschließlich im Arbeitsverzeichnis außerhalb des Repos; im Repo entsteht nur diese Datei.

Kennzeichnung: **[H]** hergeleitet (von mir Schritt für Schritt nachvollzogen oder selbst begründet), **[N]** nachgerechnet (eigenes Programm oder direkter Aufruf der genannten Skripte), **[Ü]** übernommen (nicht neu hergeleitet; genaue Quelle angegeben).

Kurznamen (alle unter `erkundung/char2-allgemein/`, außer `FBA`):
- OBU = `opus-14-3-h6-budget.md`
- OST = `opus-14-3-h6-saettigt.md`
- OUNb = `opus-14-3-h6-u-null-gesaettigt-b.md`
- OPR = `opus-14-3-h6-punktrelation.md`
- OPRR = `opus-14-3-h6-punktrelation-rest.md`
- ORR = `opus-14-3-h6-rho-eins-rest.md`
- OGL = `opus-14-3-h6-gleichheit.md`
- FBA = `erkundung/a10-a12/fable-beweisarchitektur.md`
- OK = `opus-14-3-kappa.md`
- H6 = `chatgpt-14-3-h6.md`, OHR = `opus-14-3-h6-rest.md`, OUR = `opus-14-3-h6-u-null-rest.md`, SAT = `chatgpt-14-3-h5-saettigung.md`, AGU = `antigravity-14-3-h6-u-eins-zwei.md`, OGA = `opus-gegenlesung-h6-antigravity.md`.

Alle Urteile gelten **relativ zu den benannten Eingängen** (`(IH₁₄)`, `Lemma S` aus FBA §3 mit den Werten `f_j` aus OK E6, `K4`, `Satz D`, `f₁ ≤ 1`, `pure-width`, `Paarbasis` über `B` mit `dim B = 25`, `H6 §1` `(Q)`, sowie `AGU` Hilfssätze 1 und 2). `R₂(14)` ist kein Eingang.

---

## Teil 1: Urteil

### 0. Kurzübersicht

| Nr. | Bericht | Gegenstand | Urteil |
|---|---|---|---|
| (1) | OBU | Budgetzeilen (§5; mitgelesen: Lemma B §3.2) | **trägt mit Präzisierung** |
| (2) | OST | Satz 1, Brent-Test, `ψ`, Vollständigkeit der Inaktivmodelle (§§3–5) | **trägt mit Präzisierung** |
| (3) | OUNb | Rahmen, Lemma S bei `κ₀ ≤ 12` (§2, inkl. Lemma R) | **trägt mit Präzisierung** |
| (4) | OPR | Lemma L, Lemma W, Lemma Ü | Lemma L: **trägt**; Lemma W: **trägt mit Präzisierung**; Lemma Ü: **trägt** |
| (5) | OPRR | Lemma T, Satz 2, Satz 3 | Lemma T: **trägt**; Satz 2: **trägt mit Präzisierung**; Satz 3: **trägt** |
| (6) | ORR | Lemma Z, Lemma T′, Lemma G, Satz 4, Satz 5 | Lemma Z, T′, Satz 4, Satz 5: **trägt**; Lemma G: **trägt mit Präzisierung** |
| (7) | OGL | §3 (Lemma E) und Satz Q | **trägt** (mit kleiner Präzisierung zur Folgerung für `r = 0`) |
| (8) | Kodierung | Stichprobe über alle sieben Programmordner (Schwerpunkt OST) | kein Fehler in OST, OBU, OPR, OPRR, ORR, OGL; **Lücke in OUNb `stage_bc13.py` (§4.3)** (`K.red` nicht kanonisch, Gesamtrelation statt farbweiser Punktrelation) |

Keine der Präzisierungen entkräftet eine der tragenden Folgerungen für `u = 0`. Die einzige echte Programm-Lücke liegt in `OUNb/src/stage_bc13.py` (außerhalb von OUNb §2); sie wurde teilweise schon in OPR §6.1 bemerkt und betrifft die Ausschlussbegründung von `κ₀ = 13` für `(s, m) ≠ (0, 9)`, nicht aber OUNb §2, OST oder OGL.

---

### 1. (1) `opus-14-3-h6-budget.md` (OBU): Budgetzeilen

**Geprüfte Aussagen:** §5.1–5.2 (`budget.py`, `uc23.py`, `t3.py`, `t4.py`), sowie die direkt eingehende Schranke `κ₀max` aus Lemma B (§3.2, `rel2.py`).

- **Abgleich mit `gen.py` [H], [N]:** `budget.py` stimmt bei `u = 0` in `types(0)` (9 Typen), `options(B, K_c, 17, 0, j_c)` für alle `(K, c, B)` und in allen `14 226` Zeilen von `gen.rows()` (Kapazitäten `cap_c(λ)` und `kappa_max`) exakt mit `opus-14-3-h6-rest/src/gen.py` überein (`0` Abweichungen).
- **Kapazitäten und Referenzbindung [H]:** `colour_cap` setzt `1` bei `lam ∉ Q_c`, sonst `2, 3, 7` für `gap = 0, 1, ≥ 2` (entspricht H6 §1 [Ü]). `forced` trägt Y-Referenzen nur in den sichtbaren Farben und Ω-Referenzen in allen Farben mit `a ∉ K_c` ein. `count_act` deckelt auf `min(2, len(v))` je linker Matrix `(p, q)`. Die Summenschranke `B0 ∈ 1..23, B1 ∈ 1..(24−B0)` verliert keinen Fall `B_c = 0`, weil `(Q)` dann `3t ≤ 6 < 17 − j_c` liefert.
- **Monotonie und UC1–UC3 / `C ⊂ N` [H]:** In `t3.py` darf `maximal(sels)` ein Paar `(s, need)` verwerfen, sobald ein `(t, nt)` mit `s ⊆ t` und `nt ≤ need` existiert, weil `Δ_f`, `S_L`, `count_act` und der größte Fixpunkt monoton in der Schlüsselmenge und antimonoton in `need` sind. In `uc23.py` ist die Schleife über Basisvektoren `a, p ∈ {1, 2, 4}` in `solve_SL` wegen Bilinearität in `(a, p)` vollständig; `gamma_span` bildet exakt `Σ_f f(U_C) + Γ(S_L)`. In `t4.py` wird die nicht-monotone Fassung mit gemischten Termen in `V_vis` korrekt auf **jeder** Auswahl statt nur auf maximalen geprüft.
- **Lemma B (als Eingang für `κ₀max`) [H], [N]:** `rel2.py` reproduziert `ref/rel2.txt` byteweise (`k = 1, 2: 0`; `k = 3: 1 344 / 0`; `k = 4: 40 320 / 48`, `min T0 − f_k = 2`). Die Bahneninvariante `(rk(m), 0 ∈ m)` in `rel2.py` ist unter `GL(K) × GL(A)` vollständig, weil `f₁ ≤ 1` zwingend `rank J = 3` liefert (`rk(m) = 3` bei `0 ∈ m`, `rk(m) = 4` bei `0 ∉ m`, `k = 4`).
- **Präzisierungen:**
  1. Im Fall `r₀ = 1` von Lemma B sollte ausdrücklich stehen, dass `dim T₀ − dim Z₀ ≥ 2` bei `k = 3` durch Einbettung `K ↪ F₂⁴` (erhält `dim T₀` und `dim Z₀`) auf die `k = 4`-Zählung zurückfällt.
  2. `uc3_ok` prüft `(L, ν)` je Schlüssel unabhängig (also eine echte Lockerung) — dies ist konservativ richtig, sollte aber bei §5.2 explizit neben der Lockerung von `Γ` stehen.

**Urteil (1): trägt mit Präzisierung.**

---

### 2. (2) `opus-14-3-h6-saettigt.md` (OST): Satz 1, Brent-Test, `ψ`, Vollständigkeit der Inaktivmodelle (§§3–5)

**Geprüfte Aussagen:** §3 (Struktur von `K`, Träger, Erweiterungen, `Model`-Prüfungen), §4 (`σ_c`, `ψ`, Y-Tabelle, Satz 1, Lockerung, Flachverband, `GL₃ × S₃`-Symmetrie), §5 (Protokollierung der Volläufe).

- **Vollständigkeit der Inaktivmodelle (§3.1–3.2) [H]:**
  - Bei `ρ′ = 0, κ₀ = 12, s_* = 0` (`j = 14, b = 25`) gilt `dim ker T = 1`, `T: F₂¹² → J` surjektiv (aus OBU §4 [Ü]), `Σ_c dim L_c = 36 − 25 = 11`.
  - Die Abbildung `L₀ ⊕ L₁ ⊕ L₂ → F₂²⁴`, `(λ₀, λ₁, λ₂) ↦ (λ₀ + λ₂, λ₁ + λ₂)` hat Kern `{(λ, λ, λ) : λ ∈ L₀ ∩ L₁ ∩ L₂} = diag(ker T)` (Dimension `1`). Ihr Bild liegt in `ker Φ` (`dim = 24 − 14 = 10`) und hat Dimension `11 − 1 = 10`, also Gleichheit `ker Φ = (L₀, 0) + (0, L₁) + diag(L₂)`.
  - Jede von `M` getroffene Gruppe `(c, p)` trägt eine Einschränkung `M|_{(c,p)} ∈ L_{c,p}` vom Gewicht `≥ 2` (sonst Nullwert, gegen `K4`). Da diese Wörter disjunkte Träger haben, sind sie in `L_c` linear unabhängig, also `Σ_c n_c ≤ 11`. Wegen Satz D (`≥ 6` Geraden) gilt `n_c ≥ 3` (zwei Punkte liegen auf höchstens fünf Fano-Geraden).
  - Bei `Σ_c n_c = 10` gibt es genau ein zusätzliches Basiswort in einer Gruppe `(c, p)` mit Gewicht `≥ 2` (und bei `M|_{(c,p)} ≠ 0` zusätzlich `wt(w + M|_{(c,p)}) ≥ 2`). `stage_bc.py` erfasst sämtliche solchen Erweiterungen (bis auf `w ↔ w + M|_{(c,p)}`, das denselben Raum erzeugt) und prüft zusätzlich `sum_n` für `Σ n_c = 9` (kommt laut `stage_a` nicht vor).
  - Die Stabilisatorreduktion `stab(ms)` in `stage_bc.py` bewahrt den markierten Träger `M` (Indizes `0..m−1`) und permutiert `m..11` unter sich; sie verliert kein Modell.
  - Die vier Prüfungen in `model.py` (`dim X = 14`, kein Nullwert, `B^E` direkt, `K4`, `f₁`) sind sämtlich notwendig und werden auf der exakt vollreduzierten Normalform (`echelon` mit Rückwärtsreduktion) gerechnet.
- **`σ_c`, `Π`, `τ`, `ψ` und Y-Tabelle (§4.1–4.2) [H]:**
  - Auf `w = [p⊗x, p⊗y, q⊗x, q⊗y]` gilt `Π(w) = (w₁, w₄, w₁+w₂+w₃+w₄) = (p⊗x, q⊗y, (p+q)⊗(x+y))`, `ker Π = τ(E)` mit `τ(t) = [0, t, t, 0]`.
  - Alle sechs Paarprodukte aus SAT §3 (`c=0`: `(p,0;v,v)`, `(p,p;v,0)`; `c=1`: `(0,p;v,v)`, `(p,p;0,v)`; `c=2`: `(p,0;0,v)`, `(0,p;v,0)`) liegen in `R = Π⁻¹(V)` und liefern exakt `σ_c(p⊗v)` und `σ_c(p⊗v) + τ(p⊗v)`.
  - `ψ(w) = w₃ + w₄` erfüllt `ψ ∘ σ_c = 0`, `ψ ∘ τ = id` und `ψ(p, q; x, y) = q⊗(x+y)`.
  - Alle drei Zeilen der Y-Tabelle sind exakt:
    - `n = 2`: `(P, P; a, b) = [P⊗a, P⊗b, P⊗a, P⊗b]` → `(P⊗a, P⊗b, 0)`, `ψ = P⊗(a+b)`;
    - `n = 0`: `(0, P; a, b) = [0, 0, P⊗a, P⊗b]` → `(0, P⊗b, P⊗(a+b))`, `ψ = P⊗(a+b)`;
    - `n = 1`: `(P, 0; a, b) = [P⊗a, P⊗b, 0, 0]` → `(P⊗a, 0, P⊗(a+b))`, `ψ = 0`.
- **Satz 1 (§4.3) [H]:** Der Beweis trägt. **Präzisierung 1:** In §4.1 sollte klar stehen, dass die `50` Paarprodukte als *gewählte* Paarbasis `σ_c(p⊗w), σ_c(p⊗w) + τ(p⊗w)` in `R = Π⁻¹(V)` (im Sinne von `FBA-m13` `(K2)`) auftreten — nicht als die ursprünglichen `50` Faktorprodukte —, und dass die übrigen `19` Stellen der Paarbasis aus den *wirklichen* Produkten (`12` inaktive `Ω`, `2` `Y`, `5` aktive `Ω`) ergänzt werden, sodass `P = σ(B) + τ(B^E + C_in) + ⟨τ(e_1), …, τ(e_5)⟩ + ⟨Y₁, Y₂⟩` genau `R` ist und `τ(E) ⊂ R` enthält. (Selbst die schwächere Inklusion `⊆` genügt im Beweis von Satz 1.)
- **Entscheidungsverfahren & `GL₃ × S₃`-Symmetrie (§4.4) [H]:**
  - Jedes `u ≠ 0` mit `S(u) = Q` definiert seine Flachstelle `F* = ∩_{κ ∈ I(u)} U_κ`. Für jeden Vorfahren `A ⊇ F*` gilt `u ∈ A \ {0}`, also `Q = S(u) ⊆ Pot(A)` und `dim Pot(A) = 5`; kein Vorfahr kann durch die Potenzialschranke verworfen werden. `F*` wird also stets erreicht, und die lineare Abbildung `u ↦ (f_κ(u) mod M_I)_{κ ∈ I}` wird über ihr volles Bild (Gray-Code) erschöpfend geprüft.
  - **Präzisierung 2 (Symmetrie):** Für die `S₃`-Reduktion der Modelle lohnt die explizite Begründung, dass nicht nur `GL₃(F₂)`, sondern auch `S₃` den Raum `B^E + C_in`, `τ(E)` und `ψ` *modulo `B^E`* erhält (ich habe `(0 ↔ 1)` und `(0 ↔ 2)` explizit nachgerechnet: `(0 ↔ 1)` schickt `q_i⊗x_i` auf `p_i⊗y_i ≡ q_i⊗x_i mod B^E`; `(0 ↔ 2)` schickt `(p, q; x, y)` auf `(p+q, q; x+y, y)`, also `ψ` von `q⊗(x+y)` auf `q⊗x`, Differenz `q⊗y ∈ B₁ ⊂ B^E`; Y-Nullfarben und die `42` aktiven Schlüssel werden dabei jeweils bijektiv permutiert).
- **§5 (Ergebnisse) [N], [Ü]:** `ref/e0.summary.txt` und `ref/e1.summary.txt` sind konsistent; mein eigener Lauf über alle `648` Modelle bei `m = 12` (Modus 0) reproduziert `e0.summary.txt` für `m = 12` exakt (siehe (8)). **Präzisierung 3:** Wie OST §9 selbst offenlegt, stammt `ref/e1.summary.txt` aus einem Volllauf vor einer Eingabeformat-Änderung (danach umnummeriert); im Standardlauf `run.sh` wird nur die `mod 100`-Stichprobe (`e1.sample.summary.txt`) gegen das endgültige Format nachgerechnet.

**Urteil (2): trägt mit Präzisierung** (Paarbasis-Begründung in §4.1, explizite `S₃`-Invarianz von `ψ mod B^E`, Herkunftshinweis zu `e1.summary.txt`).

---

### 3. (3) `opus-14-3-h6-u-null-gesaettigt-b.md` (OUNb): Rahmen, Lemma S bei `κ₀ ≤ 12` (§2)

**Geprüfte Aussagen:** §2 (Rahmen), Lemma S mit den Werten `f_j` bei `κ₀ ≤ 12`, §2.1 (Lemma R), §2.2 (`z`-Test mit Slots). Grundlage: FBA §3 und OK E6.

- **Lemma S [H]:** Aus FBA §3 gilt `dim(V ∩ (F₂³ ⊗ U')³) ≤ r − 3j − R_{F₂}(⟨3, 2, m − j⟩)` für `dim U′ = j`. Mit `r = 69, m = 14` und `(IH₁₄)` (`R(1) = 6, R(2) = 11, R(k) ≥ 5k` für `3 ≤ k ≤ 13`) [Ü] ergeben sich exakt:
  - `j = 14`: `69 − 42 − 0 = 27 = dim V`;
  - `j = 13`: `69 − 39 − 6 = 24`;
  - `j = 12`: `69 − 36 − 11 = 22`;
  - `1 ≤ j ≤ 11`: `69 − 3j − 5(14 − j) = 2j − 1`.
  Für `B_in ⊂ V ∩ (A ⊗ X_in)³` folgt `dim B_in ≤ f_j` ohne Zusatzannahme (insbesondere auch bei `κ₀ ≤ 12` und `ρ′ ∈ {0, 1}`).
- **Lemma R (§2.1) [H]:**
  - (1) `s = 14 − j` und Unabhängigkeit der Slotwerte modulo `X_in` folgen direkt aus `s(G′) = X`, `s(G′_in) = X_in` und `ker s = J′ ⊂ G′_in`.
  - (2) **Präzisierung:** Dass eine Punktrelation in *einer* Farbe liegt (und somit ihre Projektion nach `A ⊗ (X/X_in)` `Σ_k λ_k p_k ⊗ z̄_k = 0` ergibt, woraus wegen unabhängiger `z̄_k` und `p_k ≠ 0` alle `λ_k = 0` folgen), beruht darauf, dass `B = B₀ × B₁ × B₂` die *äußere* direkte Summe ist (`ker(G′ → B) = ⊕_c ker(G′_c → B_c)`), im Gegensatz zu `B^E`. Das sollte explizit in den Beweis von Lemma R (2).
  - (3) `dim B_in = b′_in − ρ′ ≤ f_j`. Die vier Tabellenzeilen in §2.1 sind sämtlich exakt (`j = 12 ⇒ 23 > 22 = f₁₂`; `j = 13 ⇒ 24 ≤ 24 = f₁₃`; `j = 14 ⇒ 25 ≤ 27 = f₁₄`).
- **§2.2 (`z`-Test mit Slots) [H]:** Die Zerlegung `Q = Q_in ⊕ Q_z`, `dim Q_z = 2s`, und die Folgerung `s = 0` (`j = 14`) bei gleichem Y-Punkt aus `0 / 882` bestehenden Fällen tragen (relativ zu `OUR §4.2` / `OST §4.3`).
- **Befund außerhalb von §2 (relevant für (8)):** `stage_bc13.py` (§4.3) enthält zwei Programmmängel (`Rank.red` nicht kanonisch, `R.r != bprime - RHO` prüft Gesamtrelation statt farbweiser Punktrelation); siehe (8).

**Urteil (3): trägt mit Präzisierung** (für §2: explizite Farbtrennung von `ker(G′ → B)` in Lemma R (2); Abhängigkeit von `(IH₁₄)` und `r = 69`; separater Hinweis auf `stage_bc13.py` in (8)).

---

### 4. (4) `opus-14-3-h6-punktrelation.md` (OPR): Lemma L, W, Ü

**Geprüfte Aussagen:** Kongruenz (§2), Lemma L (§3.2), Lemma W (§3.3), Lemma Ü (§4.1), sowie Nachprüfung von §6.1.

- **Kongruenz (§2) [H]:** Alle sechs Fälle von `x ⊗ v ≡ κ_i = q_i⊗a_i (mod B_in)` für `x ∈ ℓ_i \ ⟨pt_c(i)⟩` und den Farbe-`c`-Wert `v` von `i` nachgerechnet:
  - `c = 0`: `q⊗a = κ_i`, `(p+q)⊗a = p⊗a + κ_i ≡ κ_i`.
  - `c = 1`: `p⊗b = p⊗a + p⊗(a+b) ≡ (q+r)⊗(a+b) ≡ q⊗(a+b) = κ_i + q⊗b ≡ κ_i`, `(p+q)⊗b ≡ κ_i`.
  - `c = 2`: `p⊗(a+b) = p⊗a + p⊗b ≡ κ_i`, `q⊗(a+b) = q⊗a + q⊗b ≡ κ_i`.
  Alle sechs stimmen.
- **Lemma L (§3.2) [H], [N]:** Ist `Λ̄ ≠ 0` in `(A/P) ⊗ L_{c,P}` mit `D_{c,P}(Λ̄) = 0`, so liegen alle Spalten `col_i(Λ)` in `ℓ_i`, und mindestens eine liegt nicht in `⟨P⟩` (sonst läge `Λ` in `P ⊗ L_{c,P}`). Zerlegung `col_i(Λ) = α_i P + β_i t_i` (`t_i ∈ ℓ_i \ {P}`) liefert mittels der Kongruenz `Σ β_i κ_i ∈ B_in` mit `β ≠ 0`, gegen `K4`. Keine Annahme über `ρ_in` oder Sättigung nötig. **Urteil: trägt.**
- **Lemma W (§3.3) [H], [N]:** `ker T = 0` macht `⊕_c A ⊗ L_c → A ⊗ K` injektiv. **Präzisierung:** Im Beweis steht knapp, `x₀⊗a_i + x₁⊗b_i + x₂⊗(a_i+b_i) ∈ ℓ_i ⊗ F_i` gelte genau bei `n_i(x₀) = n_i(x₁) = n_i(x₂)`. Zwischenschritt: In der Basis `(a_i, b_i)` von `F_i` lautet der Term `(x₀+x₂)⊗a_i + (x₁+x₂)⊗b_i`; er liegt genau dann in `ℓ_i ⊗ F_i`, wenn `n_i(x₀+x₂) = n_i(x₁+x₂) = 0`, also `n_i(x₀) = n_i(x₁) = n_i(x₂)`. Der Rest (Quotient nach `R = ⊕ P ⊗ L_{c,P}`, Injektivität der `D_c`, `OUNb Lemma V(4)`) ist exakt. **Urteil: trägt mit Präzisierung.**
- **Lemma Ü (§4.1) [H]:** `ι|_{(1,q_i)} ∈ A ⊗ L_{1,q_i}` ist modulo `q_i` ungleich null, falls `c_i ∉ ⟨q_i⟩`. Nach Lemma L ist sein `D`-Bild `(n_m(c_m))_{m ∈ (1,q_i)}` ungleich null, also gibt es einen Defektträger `m` in `(1, q_i)`. Farbe 2 analog. **Urteil: trägt.**
- **Abgleich zu §6.1 [N]:** OPRs Befund zur nicht-kanonischen `K.red`-Funktion in `OUNb/src/stage_bc13.py` bestätigt sich direkt am Code (siehe (8)). Ebenso liefert `twolines.py` byteweise `ref/twolines.txt` (`case A: 2`, `case B: 6`, `case C: [(1, 21), (5, 168)]`).

---

### 5. (5) `opus-14-3-h6-punktrelation-rest.md` (OPRR): Lemma T, Satz 2, Satz 3

**Geprüfte Aussagen:** §3.1 (Lemma T), §3.3 (Satz 2), §3.4 (Lemma M), §4 (Satz 3, `colsearch.py`).

- **Lemma T (§3.1) [H], [N]:** `C ≅ U*`, `(A/Q) ⊗ C ≅ Hom(U, A/Q)`, `D_{c,Q}(h) = (n̄_j(h(c_j)))_j`. Die Funktionale `c_j ⊗ n_j ∈ U ⊗ Q^⊥` spannen genau dann `Hom(U, A/Q)*` (Dimension `2 dim U`) auf, wenn `D_{c,Q}` auf `(A/Q) ⊗ C` injektiv ist. `verify.py di 1 2000` nachgerechnet: `18 268` Gruppen, `991` injektiv, `17 277` nicht, `0` Abweichungen. **Urteil: trägt.**
- **Satz 2 (§3.3) und Lemma M (§3.4) [H]:** Die Herleitung aus `(E1)–(E6)` ist schlüssig; die Auslassung der Inaktivzahl `12` und der Kapazität `dim L_{c,Q} ≤ n_{c,Q}/2` ist eine zulässige Lockerung. **Präzisierung:** In der Formulierung von Lemma M (§3.4) werden die Nebenbedingungen aus §3.3 (`c′ ∈ {c, c + p}` für `p ∈ Σ`; `c = p, c′ = 0` für `p ∉ Σ`; `(c, c′) ≠ (0, 0)`) nicht wiederholt. Im Code (`colsearch.py`, Funktion `types_for`, Z. 90–104) sind alle drei korrekt implementiert. **Urteil: trägt mit Präzisierung.**
- **Satz 3 (§4) [H], [N]:** Im Code (`colsearch.py`) ist jede Pruning-Regel exakt:
  - `cand1[Q]` (optimistisch `U₂ = A`) umfasst `𝒯(U*, U₂*)`, erzwingt daher `span(cols) == U₁*[Q]` und `(DI)` für die echten Spannräume `U*`.
  - In `rec1` (Z. 142) gilt für echte Spannräume `Σ_R dim U₂*[R] ≥ dim Σ_R U₂*[R] = dim⟨alle Spalten⟩ = dim Σ_Q U₁*[Q] ≥ dim(sp2)`, also ist `c2 + DIM[sp2] <= B` notwendig.
  - Die Blattprüfung (Z. 186–203) testet die tatsächlichen Spannräume, `(DI)` in allen drei Farben, `dim U₀[P] ≤ d_P`, `(B)` und `(R)`.
  Mein Lauf `colsearch.py 14 1` stimmt byteweise mit `ref/c14_1.txt` überein (`U1 = 546`, `leaves = 2 282`, `maxrel = 2`, `survivors = 0`). **Urteil: trägt** (relativ zu `(E1)–(E6)`).

---

### 6. (6) `opus-14-3-h6-rho-eins-rest.md` (ORR): Lemma Z, T′, G, Satz 4, Satz 5

**Geprüfte Aussagen:** §§4–8 (`cases.py`, `csp.cpp`, `verify.py`).

- **Lemma Z (§4) [H]:** Alle sieben Teile sind sauber und ohne Sättigungsannahme hergeleitet:
  - (1) `(α ⊗ id)(Σ_P P⊗w_P) = 0 ⇒ s(R_α) = 0`.
  - (2) `T⁻¹(G′₀) = L₁ ∩ L₂ =: I`.
  - (3) `r = rank r̄ ≤ dim(J′/Im T) = 12 − rank T`, `V_r = (ker r̄)^⊥`.
  - (4)–(5) Basiswahl auf `ker r̄`, Linearität liefert `ι ∈ (A/V_r) ⊗ I` und `Λ₀ ∈ (A/V_r) ⊗ L₀`; für `P ∉ V_r` gibt ein `α₀ ∈ ker r̄` mit `α₀(P) = 1` direkt `w_P = Σ_{i ∈ S_P} a_i ∈ W^in_{0,P}`. Für `P ∈ V_r` gilt `p̄_i = 0` in `A/V_r`, sodass `c̄_i + p̄_i[i ∈ S_P] = c̄_i` unabhängig von `S_P` ist.
  - (6) Gilt auch bei `L_{0,P} ≠ 0`: `Σ_{i ∈ (0,P)} α₀(c̄_i) a_i = w_P ≠ 0` erzwingt `c̄_i ≠ 0` für mindestens ein `i ∈ (0, P)`.
  - (7) `r = 0` liefert `(E6)` ohne Sättigung.
  **Urteil: trägt.**
- **Lemma T′ (§5) [H], [N]:** Die Geradenform `Σ_L dim V̄_L − dim(∩_L V̄_L) = 2 dim Ū` gilt auch für `Q ∈ W` unverändert, weil `C ≅ Ū*` (`Ū ⊂ A/W`), `Hom(Ū, A/Q)* ≅ Ū ⊗ Q^⊥` (`dim = 2 dim Ū`) und `n_{L₁} + n_{L₂} + n_{L₃} = 0` in `Q^⊥` weiterbestehen. Nachgerechnet mit `verify.py di W 1 2000` für `W = 1, 3, 15`: bytegleich mit `ref/di1.txt`, `ref/di3.txt`, `ref/di15.txt` (je `18 263` Gruppen, `0` Abweichungen). **Urteil: trägt.**
- **Lemma G (§6) [H]:** Alle vier Identitäten/Schranken (`Σ_c dim L_c = 2κ₀ − j + k − e`; `dim B_in = j + rank T + e − [Fall I] ≤ f_j`; `e ≥ r` in Fall I, `e ≥ 0` und `r ≥ 1` in Fall II; `2 dim L_{c,Q} ≤ n_{c,Q}`) sind exakt. **Präzisierung:** `cases.py` (Z. 36) startet bei `k0 = 1` (`range(1, 13)`). Der theoretische Randfall `κ₀ = 0` (`X_in = 0, j = 0, rank T = 0`, Fall II) hätte nach Hilfssatz 2 mindestens sechs Punkte `w_P ≠ 0` in `V_r`, also zwingend `r = 3` (ohnehin nicht durchsucht und für `r ≤ 2` folgenlos). Das sollte kurz erwähnt sein. **Urteil: trägt mit Präzisierung.**
- **Satz 4 (§7) [H]:** `(DI′)`, `(R′)`, `(K)` und `(G)` sind korrekt abgeleitet. Insbesondere gilt `dim̄ U_{c,Q} ≤ dim L_{c,Q}` auch für `r > 0`, weil der Spaltencode `C_{c,Q} = {(α(c̄_i))_i : α ∈ (A/V_r)*}` in `L_{c,Q}` liegt und Dimension `dim̄ U_{c,Q}` hat. In `(K)` für Farbe 0 zählt `spec` genau die Relationspunkte außerhalb von `W` mit `U₀[P] ≠ W` (dort stehen bereits `2 dim̄ U₀[P] ≥ 2 ≥ 1` Mitglieder); alle übrigen Relationspunkte außerhalb `W` haben `U₀[P] = W` und brauchen nach Lemma Z (6) mindestens ein Mitglied. **Urteil: trägt.**
- **Satz 5 (§8) [H], [N]:** Die Monotonie von `propagate`, die Bahnenreduktion unter `Stab(W) ≤ GL₃(F₂)`, die Histogrammbildung `HIST[D0STAR + c1 + c2][cap]` und die Auswertung in `cases.py` sind vollständig und korrekt (siehe (8)). `cases.py` reproduziert `ref/cases.txt` aus den Referenzdateien byteweise. **Urteil: trägt** (relativ zu `(E1′)–(E5′)`).

---

### 7. (7) `opus-14-3-h6-gleichheit.md` (OGL): §3 und Satz Q

**Geprüfte Aussagen:** §3 (Lemma E, Folgerung für `r = 0`), §4 (Satz Q, Bemerkung, Relaxierung), sowie §5.2–5.3 (`extra = 1` bei `j = 11`, Lemma A).

- **Lemma E (§3) [H]:**
  - (1) `slackS = 0` erzwingt `e = e_min`, `dim B_in = f_j` und `V ∩ (A ⊗ X_in)³ = B_in` (via Lemma S).
  - (2) `φ(B_c) = Σ_P P ⊗ Ŝ_{c,P}`; `ker(φ|_V) = B_in ⊂ B`, also `dim φ(B) = 25 − f_j = s_B`, `φ(V) = φ(B) ⊕ ⟨φ(Y₁), φ(Y₂)⟩` (`dim = 27 − f_j`). Ferner `Σ dim Ŝ ≤ 26 − b′_in = s_B` (Fall I) bzw. `s_B + 1` (Fall II); `Σ Ŝ = Q̄` aus `pure-width`.
  - (3) `φ|_V⁻¹((A ⊗ Q′)³) = V ∩ (A ⊗ U)³` mit `dim U = j + dim Q′` liefert `dim(φ(V) ∩ (A ⊗ Q′)³) ≤ f_{j + dim Q′} − f_j`.
  - (4) In Fall I erzwingt `26 − b′_in = s_B` Gleichheit in der ganzen Kette von (2), also `W′_{c,P} ∩ X_in = W^in_{c,P}` und Direktheit von `Σ_P P ⊗ Ŝ_{c,P}` in jeder Farbe.
  - (5) `dim K = 2κ₀ − j`, `dim K_loc = Σ dim L_c − dim(L₀ ∩ L₁ ∩ L₂) = (2κ₀ − j + k − e) − k = 2κ₀ − j − e`, also `dim K/K_loc = e`.
  - **Präzisierung:** Die Folgerung für `r = 0` (`A ⊗ X_in = B_in^E ⊕ C_in` bei `3j = f_j + κ₀`) setzt `K4` und Direktheit von `B^E` voraus (beides in §2 bzw. ORR als Eingang genannt; sollte an der Stelle knapp mitzitiert werden).
- **Satz Q (§4) [H], [N]:** Der Beweis nutzt von OST Satz 1 tatsächlich nur `E = B^E + C_in + ⟨e_j⟩` (ohne `K4`, ohne Sättigung, ohne `ker T = 0`). Anwenden von `φ_E: E → A ⊗ Q̄` vernichtet `C_in ⊂ A ⊗ X_in`, sodass die `φ_E(e_j)` den Raum `(A ⊗ Q̄)/φ_E(B^E)` aufspannen. Die Umformung der Bemerkung (Z. 97–101, `ē ≡ p⊗ȳ + Σ t_k ψ′_k mod φ_E(B^E)`) habe ich für alle drei Nullfarben nachgerechnet:
  - `n = 2`: `P⊗(a+b) + P⊗a + 0 = P⊗b`;
  - `n = 0`: `P⊗(a+b) + 0 + P⊗(a+b) = 0`;
  - `n = 1`: `0 + P⊗a + P⊗(a+b) = P⊗b`.
  Alle drei stimmen.
- **Mitgeprüft: `extra = 1` bei `j = 11` (§5.2) und Lemma A (§5.3) [H]:** Die Begründung via Lemma H (`v_P = d + J(P)` in `Q̄`: `rank J ≤ 2` verletzt `f₁₂ − f₁₁ = 1`, `rank J = 3` verletzt `Σ dim Ŝ ≤ 5`) trägt, ebenso alle vier Fälle in Lemma A (im vierten Fall erzwingt `Σ_{w̄_P = x̄} P = 0` in `A = F₂³` mindestens drei Farb-0-Gruppen mit `x̄ ∈ Ŝ_{0,P}`, also `m ≥ 3` und `19 + m − 1 ≥ 21`).

**Urteil (7): trägt.**

---

### 8. (8) Kodierung (Stichprobe)

Was ich konkret **gelesen** und was ich **selbst ausgeführt** habe:

#### a) OST (`opus-14-3-h6-saettigt/`) — Schwerpunkt
- **Gelesen (vollständig):** `src/common.py`, `src/stage_a.cpp`, `src/stage_bc.py`, `src/model.py`, `src/brent.cpp`, `src/brent_ref.py`, `src/summary.py`, `README.md`, `ref/stage_bc.txt`, `ref/e0.summary.txt`, `ref/e1.sample.summary.txt`, `ref/e1.summary.txt`.
- **Befunde im Code [H]:**
  - `stage_a.cpp`: `OT[42][3]`, `1008` Abbildungen von `GL₃ × S₃`, `k4raw` (Bitbreiten: `2m ≤ 24 ≤ 32`, `3·32 = 96 ≤ 128` in `u128`), Pruning `nc[0]+nc[1]+nc[2] <= 11`, `max <= m/2`, `need <= rem - 1` (gilt nach `cnt++`, also für die verbleibenden `m − (n + 1)` Stellen) — alles exakt.
  - `stage_bc.py`: `stab(ms)`, `cwr(range(42), 12 - m)`, `extras` für `nsum == 10` (keine Wortgewichte 1, `key = min(w, w ^ Mw)`), Prüfung `sum_n` für `nsum ∉ {10, 11}`. `model.py`: `echelon` führt vollständige Rückwärtsreduktion aus, `free` bildet daher einen echten Isomorphismus `F₂²⁴ / K → F₂¹⁴` (kein `K.red`-Defekt). `checks()` prüft Nullwert, Direktheit von `B^E`, `K4`, `f₁`.
  - `brent.cpp`: `yr(nc, c)` stimmt mit der Y-Tabelle in OST §4.2 überein; `key_graph` kodiert `(L)` und `e` korrekt (`x: 0..13`, `y: 14..27`, `u: 28..83` bzw. `tag >> 5`); `U_k`/`M_k`-Trennung, `G[i].red(b << 5)` (mit `ERR`-Wächter), `Pot`-Schranke, `MI.fred`-Normalform, `TW = 10` Bitpackung (`126 · 5 = 630 ≤ 640`, Grenzfall `bit % 64 > 59` korrekt), Gray-Code `1 .. (1<<d) - 1` und Zassenhaus-Schnitt (`u128`, `112` Bit) sind korrekt. Alle `42` (`mode 0`) bzw. `189` (`mode 1`) Referenzlagen werden getestet.
- **Selbst ausgeführt [N]:**
  1. `stage_a.cpp` mit `g++ -O2 -std=c++17` kompiliert und für `m = 9` laufen lassen: `m=9 leaves=71736 passK4raw=168 classes=1`, bytegleich mit `ref/A9.txt`.
  2. `stage_bc.py` auf `ref/A12.txt`: `m=12 supports=87 K4=526 candidates=1174 ok=648`, stimmt exakt mit `ref/stage_bc.txt` überein.
  3. `brent.cpp` kompiliert und auf allen `648` `m = 12`-Modellen (Modus 0, Ziel 5) ausgeführt, mit `summary.py` ausgewertet: `models 648 instances 27216`, `diff-null excl 3366 / sup 10242`, `same-null excl 3366 / sup 10242`, `every instance excluded: yes` — stimmt exakt mit den `m = 12`-Zeilen von `ref/e0.summary.txt` überein.
  4. `brent.cpp` gegen `brent_ref.py` auf `m = 12`, Modell 0, Modus 0 (je `42` Fälle) für Ziel `5` **und** Ziel `3`: **exakte Übereinstimmung** (`42/42` bei Ziel `5`; bei Ziel `3`: `24 excl`, `18 sup`, alle `42/42` übereinstimmend).
- **Nicht erneut ausgeführt:** `stage_a` für `m = 10..12`, `stage_bc` für `m = 9..11`, Vollauf `brent` für `m = 9..11` und Modus 1.

#### b) OUNb (`opus-14-3-h6-u-null-gesaettigt-b/`) — **konkrete Lücke in `stage_bc13.py`**
- **Gelesen:** `src/stage_bc13.py`, `src/zslots.cpp`.
- **Befund [H], [N]:**
  1. In `stage_bc13.py` (Z. 40–46) bricht `Rank.red` ab, sobald das höchste Bit kein Pivot ist (`if b not in piv: return v`). Auch nach `full_reduce(K.piv)` (Z. 92) liefert `K.red` **keine** Normalform modulo `K`. Ich habe dies direkt reproduziert: Für `K = ⟨0b101, 0b010⟩` (voll reduziert: `{2: 0b101, 1: 0b10}`) sind `0b1100` und `0b1001` kongruent modulo `K`, `K.red` liefert jedoch `0b1100` bzw. `0b1001`; ein nachfolgendes `Rank()` zählt daher Rang `2` statt `1`.
  2. In Z. 110 (`if R.r != bprime - RHO`) wird nur der Gesamtrang von `B^E` geprüft, nicht die Punktrelation in *einer* Farbe (bereits in OPR §6.1 bemerkt).
  3. **Tragweite:** Die kanonische Gegenprobe in OPR §6.1 deckt nur `s = 0, m = 9` ab; für `s = 0, m = 10` und `s = 1, m = 9, 10, 11` ist die Auswirkung von `K.red` im Repo nicht geprüft. Da `zslots.cpp` unabhängig davon arbeitet und OUNb §2 nicht auf `stage_bc13.py` ruht, bleibt §2 davon unberührt.

#### c) OBU (`opus-14-3-h6-budget/`)
- **Gelesen:** `src/budget.py`, `src/uc23.py`, `src/t3.py`, `src/t4.py`, `src/rel2.py`, sowie `opus-14-3-h6-rest/src/gen.py`.
- **Selbst ausgeführt [N]:** `rel2.py` (bytegleich `ref/rel2.txt`); direkter Abgleich `budget.py` gegen `gen.py` bei `u = 0` (`types`: 9/9 gleich, `options`: 0 Abweichungen, `profiles` gegen alle `14 226` `gen.rows()`-Zeilen: 0 Abweichungen; `kappa0max`-Werte `{12, 14}` bei `u = 0`, `{12, 14, 15}` bei `u = 1, 2`).

#### d) OPR (`opus-14-3-h6-punktrelation/`)
- **Gelesen:** `src/lemma_check.py`, `src/twolines.py`, `src/k13_reanalyse.py`.
- **Selbst ausgeführt [N]:** `twolines.py` (bytegleich `ref/twolines.txt`); `lemma_check.py 1 20000` (Positivkontrolle `[1, 0, 0]`, `708` Fälle mit lokalem `K4`, `11 309` mit Verletzung, `7 983` Nullwerte, `0` Gegenbeispiele zu Lemma L oder Lemma W).

#### e) OPRR (`opus-14-3-h6-punktrelation-rest/`)
- **Gelesen:** `src/colsearch.py`.
- **Selbst ausgeführt [N]:** `verify.py di 1 2000` (`18 268` Gruppen, `991` injektiv, `17 277` nicht, `0` Abweichungen); `colsearch.py 14 1` (bytegleich `ref/c14_1.txt`).

#### f) ORR (`opus-14-3-h6-rho-eins-rest/`)
- **Gelesen:** `src/cases.py`, `src/csp.cpp`. (Befund: `di_lines`, `di1`, `di2`, `di0`, `relset`, `k0count`, `propagate`, `GL`-Stabilisatorreduktion und `HIST` entsprechen exakt Lemma T′, Lemma Z und Satz 4/5.)
- **Selbst ausgeführt [N]:** `sha256sum -c SHA256SUMS` (alle 19 Dateien `OK`); `verify.py di W 1 2000` für `W = 1, 3, 15` (bytegleich `ref/di1.txt`, `di3.txt`, `di15.txt`); `cases.py` aus `ref/w0_p*.txt`, `ref/r1.txt`, `ref/r2.txt` (bytegleich `ref/cases.txt`).

#### g) OGL (`opus-14-3-h6-gleichheit/`)
- **Gelesen:** `src/quot.cpp`, `src/verify.py`, `ref/d3_p0.txt`, `ref/d3_p1.txt`, `ref/register.txt` (Z. 1–60). (Befund: `FJ`, `FD`, `projV`, `lemma_s`, `is_rep`, `ycol`, `ypsi`, `KeyData`, `LINE1` und `Bit`-Breiten bis `d = 4` (`9·4 = 36 ≤ 64`, `ZB = 24 ≤ 64`) sind exakt.)
- **Selbst ausgeführt [N]:** `sha256sum -c SHA256SUMS` (alle 10 Dateien `OK`); `quot.cpp` kompiliert und `quot 1 1` ausgeführt (bytegleich `ref/d1.txt`); `verify.py surv 2 ref/d2.txt` (`65/65` `br`, `ind`, `ls`); `verify.py surv 3 ref/slack1_rep44.txt` (`span 4 of 5`, `ind 1`, `ls 1`, `br 0`); `register.py` (bytegleich `ref/register.txt`).

---

## Teil 2: Was sich ergibt (vermutet)

1. **vermutet — `stage_bc13.py` gezielt nachprüfen:** Bevor weitere Schlüsse auf `κ₀ = 13` (insbesondere in OUNb §4.3 für `s = 0, m = 10` und `s = 1, m = 9, 10, 11`) als fest übernommen werden, sollte `stage_bc13.py` mit vollständiger Reduktion (`for b in sorted(piv, reverse=True)`) und farbweiser Relationsprüfung nachgerechnet werden. Die `s = 0, m = 9`-Gegenprobe in OPR §6.1 legt nahe, dass die Zahlen sich nicht ändern; sicher ist es erst nach dem Lauf.
2. **vermutet — `GL(Q̄)`-Bahnenreduktion bei `j = 10` (`d = 4`) statt `GL₃` allein:** In OGL §5.3 läuft `quot.cpp` bei `d = 4` ohne `GL(Q̄)` (`NOQSYM || D > 3`), was den Suchraum stark aufbläht (`372 820` Bahnen nach zwei Minuten). Zusammen mit Lemma A (höchstens ein Slot je Punkt von `Q̄`, also eine starre Einbettung von bis zu `5` Punkten in `PG(3, 2)`) könnte eine direkte Kanonisierung unter `GL₃(F₂) × GL₄(F₂)` die Zahl der Bahnen drastisch drücken und den Fall `(11, 1, 10)` mit `r = 0` entscheidbar machen.
3. **vermutet — `K = K_loc ⊕ ⟨(r_α, 0)⟩` in Fall I mit `slackS = 0` für `r ≥ 1` nutzen:** OGL Lemma K beschreibt den vollständigen Kern `K` in Fall I mit `slackS = 0` exakt, sodass die nichtlokale Komponente `r_α` bekannt ist. Ein Test, der `r_α` direkt in den Gruppen der Farben `1` und `2` (also *vor* dem Quotienten modulo `V_r`) zusammen mit `Lemma T′` und der `R`-Projektion auf `A⊗X_in` liest, könnte die Lücke von ORR §9 `(b)` schließen, ohne das ganze `V_r`-Modell aufzuzählen.

---

## Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, der Auftrag, `FBA` §§1–3, `OK` (ganz), alle sieben Gegenlese-Berichte `OBU`, `OST`, `OUNb`, `OPR`, `OPRR`, `ORR`, `OGL` (ganz), sowie unterstützend `H6` (ganz), `SAT` (ganz), `OHR` (Z. 1–200), `OUR` (Z. 1–150), `AGU` (Z. 1–150), `OGA` (Z. 1–120), `FBA-m13` (Auszug zu Paarbasis/`(K2)`) und `chatgpt-straffe-kette-13-3.md` (Auszug zur Paarbasis).
- **Programme gelesen und geprüft:** wie in Teil 1 (8) einzeln aufgeführt.
- **Laufzeiten:** alle eigenen Python- und C++-Stichproben liefen deutlich unter 30 Minuten (längster Lauf: `m = 12` `stage_bc.py` + `brent.cpp` + `brent_ref.py` ca. 3 min).
- **Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.**
