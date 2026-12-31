Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Opus-Eingänge der 70 (Prosa und nur gerechnet)

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-opus-eingaenge-siebzig.md`. Lesestand `main`: `e70cf54a813d197047cccd619e12660312541c87` (Merge #2231). Geändert wird nur diese Datei. Keine Subagenten, keine Fremdmodelle.

Kennzeichnung jeder Aussage: **hergeleitet**, **nachgerechnet**, **übernommen** oder **vermutet**. In Urteilsspalten stehen ausschließlich „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“.

## Teil 1: Urteil

### Kurzübersicht

| Block | Bericht / Satz | Urteil | Belegart | Prüferlauf |
|---|---|---|---|---|
| A | `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest.md` §4.2, Satz 1′ (OST) | trägt mit Präzisierung | hergeleitet, nachgerechnet | `rows_u0.py` (`rc = 0`); algebraische Gegenrechnung (`rc = 0`); §3 außerhalb des Auftrags |
| A | `opus-14-3-h6-u-null-rest.md` §4.1 (Budgetzeilen `u = 0`, `ρ′ ≤ 1`) | trägt | nachgerechnet | `src/rows_u0.py` = `ref/rows_u0.txt` (`rc = 0`) |
| A | `opus-14-3-h6-u-null-rest.md` §4.3 (Sättigungskriterium) | trägt | hergeleitet, nachgerechnet | Griesmer-Schranke nachgerechnet (`rc = 0`) |
| A | `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz.md` §§2–3, Trägeraufzählung und K4-Test ((C1)–(C5)) | trägt mit Präzisierung | hergeleitet, nachgerechnet | `run.sh` (`rc = 0`, `66 s`, alle Referenzen + `SHA256SUMS` identisch) |
| A | `opus-14-3-h6-codewort-inzidenz.md` §§3–4, Ausschluss von 10 der 13 Zeilen (`t = 1` und `κ₀ = 9` ganz, (C4)/(C6)/(C7)) | trägt | hergeleitet, nachgerechnet | in `run.sh` (`rows.txt`, `rows-noSP.txt`, `rows-nocover.txt`, `rows-nok4.txt`) |
| A | `opus-14-3-h6-codewort-inzidenz.md` §5, MPreis mit M-Zeilen, NK und Pilotrest `(11, 1, 2)` | trägt mit Präzisierung | hergeleitet, nachgerechnet | in `run.sh` (`rows.txt`) und direkte Auszählung |
| B | `erkundung/char2-allgemein/opus-14-3-theta.md` | trägt mit Präzisierung | hergeleitet, nachgerechnet | `run.sh` (`rc = 0`, `36 s`) |
| B | `erkundung/char2-allgemein/opus-14-3-theta-zwei.md` (H1) | trägt mit Präzisierung | hergeleitet, nachgerechnet | `run.sh` (`rc = 0`, `4 s`) |
| B | `erkundung/char2-allgemein/opus-14-3-kappa.md` (H2 (a)) | trägt mit Präzisierung | hergeleitet, nachgerechnet | `run.sh` Blöcke 1–4 bestanden (alle 14 Klassen UNSAT); Block 5 nach `593 s` abgebrochen (`rc = -1`) |
| B | `erkundung/char2-allgemein/opus-14-3-h3.md` | trägt | hergeleitet, nachgerechnet | `h3a.py` + beide Gegenproben (`rc = 0`, `3 s`); Blöcke 2–3 deckungsgleich mit `kappa` Blöcken 3–4 |
| B | `erkundung/char2-allgemein/opus-14-3-normalen.md` (Rest von H2 (b) und H3b) | trägt | hergeleitet, nachgerechnet | `run.sh` (`rc = 0`, `65 s`) |

Alle Urteile gelten **relativ zu den jeweiligen übernommenen Eingängen** der Berichte (`(IH₁₄)`, Lemma S, `K4`, Satz D, `f₁ ≤ 1`, Paarbasis, `H6 §1`, Hopcroft–Kerr usw.). `R₂(14)` ist kein Eingang.

---

### Block A: Tragende Sätze für die x.3-Kette (VIII–XIV)

#### 1. `opus-14-3-h6-u-null-rest.md` §4.2, Satz 1′ (OST) samt Stützabschnitten (§§2, 4.1, 4.3; OHS §§4.1–4.3)

- **Satz 1′ (§4.2, Z. 138–142) — Urteil: trägt mit Präzisierung.**
  - **hergeleitet:** Der Beweis trägt für `u = 0`, beliebiges `ρ′ ∈ {0, 1}`, beliebiges `κ₀`, gleiche und verschiedene Y-Punkte und insbesondere ohne Einschränkung an `θ` (also auch bei `θ = 2`, wie die x.3-Teile VI, VIII–XIV ihn benutzen). Er verwendet weder `σ = 0` noch Binarität von `ℰ` noch Sättigung:
    - `u = 0` ergibt `dim D_Y = π′ − u = 2`, sodass `[Y₁], [Y₂]` eine Basis von `D = V/B` bilden.
    - Für inaktive `Ω` gilt `Π(Ω) ∈ B = B₀ × B₁ × B₂`, also `q_i ⊗ y_i ∈ B₁ ⊆ B^E`, auch bei `ρ′ = 1`.
    - Für aktive `Ω_j` (`a = 17 − κ₀`) liegt `Ω_j + Σ_k t_{jk} Y_k` in `Π⁻¹(B) = σ(B) ⊕ τ(E)` mit `τ`-Anteil `e_j = q_j ⊗ (x_j + y_j) + Σ_k t_{jk} ψ(Y_k)`.
    - Aus `τ(E) ⊂ P = σ(B) + τ(B^E + C_in + ⟨e₁, …, e_a⟩) + ⟨Y₁, Y₂⟩` folgt per `Π mod B` zunächst `μ₁ = μ₂ = 0` und per `ψ` dann `E = B^E + C_in + ⟨e₁, …, e_a⟩`.
    - Mit `dim B^E = 25`, `dim C_in = κ₀`, `B^E ∩ C_in = 0` (`K4`) und `a = 17 − κ₀` liefert `25 + κ₀ + (17 − κ₀) = 42 = dim E` die Direktheit.
  - **Präzisierung 1 (Paarbasis):** Wie schon in `erkundung/char2-allgemein/antigravity-gegenlesung-h6-opus.md` (2) für OHS §4.1/§4.3 notiert, entsteht `σ(B) ⊕ τ(B^E)` aus der *gewählten* 50-elementigen Paarbasis von `R = Π⁻¹(V)` über `B` (nicht aus den rohen Faktorprodukten), ergänzt um die 19 tatsächlichen Produkte (`κ₀` inaktive `Ω`, 2 `Y`, `a` aktive `Ω`), sodass `P = R` gilt und `τ(E) ⊆ P` genügt.
  - **Präzisierung 2 (`ρ′ = 1`):** `dim B^E = 25` und `K4` beziehen sich bei `ρ′ = 1` auf den *Bildraum* `B_c` in `E` (`dim B_c = dim G′_c − ρ′_c`), nicht auf den Formalraum `G′_c`. Die Basis von `B_c` liefert über `σ_c` weiterhin `dim σ(B) = 25`.
  - **nachgerechnet (Nutzung in x.3 VI, VIII–XIV):** Die Umformung in §4.2 (Z. 144–148) (`a′_k = a_k` bei Nullfarbe 0 oder 2, `0` bei Nullfarbe 1) sowie die in `erkundung/char2-allgemein/chatgpt-f2-x-drei-neun.md` (Z. 120) und `erkundung/char2-allgemein/chatgpt-f2-x-drei-elf.md` (Z. 80) verwendeten äquivalenten Darstellungen `q ⊗ (x + y)`, `q ⊗ x` und `p ⊗ y` modulo `B^E` (mit denselben Y-Referenzen; für `p ⊗ y`: `b′_k = b_k` bei Nullfarbe 1 oder 2, `0` bei Nullfarbe 0) wurden über alle Nullfarben und `(a, b) ∈ F₂²` nachgerechnet und stimmen exakt. Auch `CQ8` in `erkundung/char2-allgemein/chatgpt-f2-x-drei-acht.md` §2.2, `N12` in Teil XII, `Br13` in Teil XIII und `Q/OST` in Teil XIV benutzen Satz 1′ genau in der bewiesenen Form.
  - **Abgrenzung (übernommen):** Soweit `chatgpt-f2-x-drei-acht.md` §2.3 (Z. 93) bei `k₂ = 0` den Ausschluss von `κ₀ = 12, ρ′ = 0` heranzieht, benutzt es **§3** von `opus-14-3-h6-u-null-rest.md` (`s_* = 1`, `FULL=1`) und OHS (`s_* = 0`), nicht §4.2. §3 war nicht Gegenstand dieses Auftrags und wurde nicht nachgelaufen.
- **§4.1 (Budgetzeilen bei `u = 0`) — Urteil: trägt.**
  - **nachgerechnet:** `python3 -I -B erkundung/char2-allgemein/opus-14-3-h6-u-null-rest/src/rows_u0.py` stimmt zeichengleich mit `ref/rows_u0.txt` überein (`rc = 0`). Alle sechs `δ`-Typen enthalten die Lücken `002, 003, 012, 013, 112` (`rho_bound = 1`, `kappa0max = 14`); `max rho bound at u=0: 1`.
- **§4.3 (Sättigungskriterium) — Urteil: trägt.**
  - **hergeleitet, nachgerechnet:** `Griesmer(k, 9)` über `F₂` liefert `{1: 9, 2: 14, 3: 17}` (`rc = 0`). Daraus folgen `dim ker T ≤ 1` für `κ₀ ≤ 13`, `dim ker T = 2` erst ab `κ₀ = 14` und `dim ker T = 3` frühestens ab `κ₀ = 17`. Sämtliche 9 Zeilen der Tabelle in §4.3 sowie der Sonderfall `ρ′ = 0, κ₀ = 11, ker T = 0` (`b_in = j + 11 ≤ f_j ⇒ j ∈ {13, 14}`, bei `j = 14, b = 25`: `Σ dim L_c = 8`, `dim K = 8`) stimmen exakt.

#### 2. `opus-14-3-h6-codewort-inzidenz.md` (Fall-II-Rest `k = 1, r = 2` in Teil VIII)

- **Prüferlauf (nachgerechnet):** `sh erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz/run.sh`: Rückgabecode `0`, Wandzeit `66 s`. Sämtliche 9 Referenzdateien (`support-k4.txt`, `support-k4-s3.txt`, `support-bounds.txt`, `support-nok4.txt`, `k4check.txt`, `rows.txt`, `rows-noSP.txt`, `rows-nocover.txt`, `rows-nok4.txt`), `K4 C++ = K4 Python` sowie `SHA256SUMS` stimmen überein.
- **§§2–3, Trägeraufzählung und K4-Test ((C1)–(C5)) — Urteil: trägt mit Präzisierung.**
  - **hergeleitet:** Die Bahnenreduktion über Punktmengentripel `(S₀, S₁, S₂)` in `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz/src/support.cpp#L158-L179` ist vollständig, die Bahnlängen-Selbstprobe (`orbitsum == weighted == 17 808`) schützt gegen Fehlzählungen. Die duale Umformulierung in `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz/src/k4check.py#L43-L131` ist exakt: In der Basis `{p⊗a, q⊗b, r⊗(a+b), q⊗a, z⊗a, z⊗b}` verschwinden die `z⊗a`- und `z⊗b`-Koeffizienten von `x₀⊗a + x₁⊗b + x₂⊗(a+b)` genau bei `n_i(x₀) = n_i(x₁) = n_i(x₂)`, und `mask >> 3 & 1` liest exakt den `q⊗a`-Koeffizienten `κ_i` aus. `static int seen[3]` in `support.cpp` (Z. 40) ist sicher, weil in `PG(2,2)` durch jeden Punkt genau drei Geraden laufen. `u128 basis[72]` (Z. 59) reicht für `w ≤ 11` (`3 · 2 · 11 = 66 ≤ 72`).
  - **Präzisierung 1 (`|S_c| ≥ 2`):** `support.cpp` (Z. 160) filtert `ca < 2 || cb < 2 || cc < 2`, ohne dies in §§2–3 explizit zu begründen. **hergeleitet, nachgerechnet:** Das folgt jedoch bereits aus `(C5)` allein: Läge `S₀ = {P}`, so wählt man eine getroffene Gerade `L₁ = {P, Q₁, P + Q₁}` und setzt `x_{0,P} = Q₁`, `x_{1,Q} = x_{2,Q} = 0` für `Q ∈ L₁ \ {P}` sowie `x_{1,Q} = x_{2,Q} = Q₁` außerhalb von `L₁`. Außerhalb von `L₁` kürzt sich der Term zu `0`, auf `L₁` ergibt er `Q₁ ⊗ a_i ≡ q_i ⊗ a_i = κ_i` modulo `p_i ⊗ a_i`, also `Σ_{i ∈ L₁} κ_i ≡ 0` gegen rohes `K4` (per `S₃` für alle Farben). Für alle `P, Q₁` per Python-Skript nachgerechnet (`rc = 0`).
  - **Präzisierung 2 (Kommentar):** Der Docstring in `src/k4check.py` (Z. 7) verweist auf „section 2.5“; im Bericht fehlt ein §2.5 (die Herleitung steht sinngemäß in §2 (C5) und §8 Punkt 4).
- **§§3–4, Ausschluss von 10 der 13 offenen Zeilen (`t = 1`, `κ₀ = 9` ganz, `(10,1,2,II,12..14)`, `(11,1,2,II,14)`) — Urteil: trägt.**
  - **hergeleitet, nachgerechnet:** Der Abgleich mit `opus-14-3-h6-fall-zwei/ref/register.txt` bestätigt exakt die 13 offenen Zeilen mit `k = 1, r = 2` (alle Fall II). `(C4)`, `(C6)` und `(C7)` in `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz/src/rows.py#L63-L117` sind exakt kodiert: weil jedes Inaktive in genau einer Farbe-0-Gruppe liegt und die `s_i ∈ F₂` frei bleiben, genügt in jeder unbesetzten Gruppe `(0, P)` mit `P ∉ M₀` mindestens ein `i ∈ (0, P) ∩ I` mit `λ_i = 1`.
  - Die 112 Überlebenden (`8 + 70 + 34`) wurden aus `ref/rows.txt` direkt nachgezählt: `W=missing:True` in `8 + 64 + 28 = 100` Fällen, `line-colour=[0]` in `0 + 2 + 2 = 4` Fällen, `Delta_M` in `(11,1,2,II,12)` gleich `[(11, 2), (12, 34), (13, 34)]` (`36` mit `Δ_M ≤ 12`).
- **§5, MPreis mit M-Zeilen, NK und Pilotrest `(11, 1, 2)` — Urteil: trägt mit Präzisierung.**
  - **hergeleitet, nachgerechnet:** Die Rangformel `R_M` in `rows.py` (Z. 69–84) und die Schranke `D_N ≥ Δ_M − 5 − 2^{3−t}` (bei `t = 2`: `Δ_M − 7`) stimmen exakt mit `chatgpt-f2-x-drei-fuenf.md` §6 (`MPreis`) überein (Koeffizienten von `κ, j, e` heben sich auf; Konstante `7·14 − 4·25 − 7·1 + 4 − 2^{3−t} = −5 − 2^{3−t}`). Die Pilotrest-Einordnung passt zu `chatgpt-f2-dualer-defektkern.md` §5 (`D_N ≤ 5` bei `t_U = 3`, gleiche Nullfarben).
  - **Präzisierung (`e`-Grenze in `rows.py`):** In `rows.py` (Z. 129) läuft `e` nur bis `3` (statt `F[j] − (j + κ − 1)`). Das ist unkritisch, weil schon für `e ≥ 4` in allen 13 Zeilen `Tot ≤ 7 < 10` gilt und kein K4-Träger Kosten `< 10` hat.
  - **Abgrenzung (übernommen):** Wie §7 selbst nennt, stehen die Ausschlüsse relativ zu `Satz D`, `OPR Lemma L`, `ORR Lemma G/Z`, `Lemma S`, `PR⁺`, `SP`, `MPreis`, `NK` und `OFZ`-Register. (Zur Form in Teil VIII: `chatgpt-f2-x-drei-acht.md` führt `I` als Eingang auf, stützt sich für seine neuen Ausschlüsse aber nicht isoliert auf `I`, sondern übernimmt nur die Restzeilen.)

**Offene ungelesene Eingänge nach Block A:** Von den in `lage-siebzig.md` §3 genannten Block-A-Eingängen sind OST §4.2 und `opus-14-3-h6-codewort-inzidenz.md` jetzt gegengelesen; für `H6 u = 0` bleiben danach weiterhin `antigravity-14-3-h6-fuenf.md` (Prosa) sowie – soweit `x.3` VIII §2.3 den Ausschluss `κ₀ = 12, ρ′ = 0, s_* = 1` heranzieht – der Volllauf `opus-14-3-h6-u-null-rest.md` §3 (`FULL=1`) und die nur als Eingänge genannten Vorstufen der `x.3`-Kette ungelesen.

---

### Block B: `θ = 1` bei 14.3 (bisher nur gerechnet)

#### 1. `opus-14-3-theta.md` — Urteil: trägt mit Präzisierung

- **Prüferlauf (nachgerechnet):** `sh erkundung/char2-allgemein/opus-14-3-theta/run.sh`: Rückgabecode `0`, Wandzeit `36 s`; `bilanz.py` und `billig.py` reproduzieren `bilanz-referenz.txt` und `billig-referenz.txt` zeichengleich.
- **hergeleitet, nachgerechnet:** Das Gerüst (§2: `x = 9`, `dim V = 27`, Hülle `28`, `f₁ ≤ 1`, `f₂ ≤ 3`, `f₃ ≤ 5`, Paarzahl-Tupel, `σ = 0` wegen `3·5 = 15 > 14`, `k_H = 12` für `π′ ≥ 4`), **Lemma H** (`256 = 2⁸` affine Lösungen, da `Σ_{R≠0} R = 0` und `Σ_{R: λ(R)=1} R = 0`), die Klassifikation unter `f₁ ≤ 1` (`63` kollinear, `504` Rang 2), die Kernanteile (`dim = 2` kollinear, `dim = 4` Rang 2), die Farbunverträglichkeit aus `B = ⊕_c B_c` und `f₁ ≤ 1`, die Dreiecksbilanz (§4) sowie die `π′ = 3, (0,0,1), Q = R`-Bilanz (§6) tragen lückenlos.
- **Präzisierung 1:** In §4 (Z. 123) übernimmt der Bericht die Dreiecksform für `π′ = 4, (0,0,1)` und `π′ = 3, (0,0,1), Q ≠ R` ohne eigene Nachrechnung aus `chatgpt-13-3-pi-drei.md` §§4/4.1. In der Profilkette wird dies durch `opus-14-3-theta-zwei.md` §3.1 (explizite `(e, i, δ)`) direkt geschlossen.
- **Präzisierung 2:** In §5 (Z. 143–145, 150) nutzt die vorläufige Tabelle für „billig/voll in c“ und „voll/voll in c“ noch den `m = 13`-Zuschlag `+1` statt `+2` (aus §3); das verschärft die Zeilen nur, und die gesamte Tabelle ist durch `theta-zwei`, `kappa`, `h3` und `normalen` abgelöst.
- **Hinweis (Hopcroft–Kerr):** §5 (Z. 137) benutzt korrekt `R₂(⟨2,2,9⟩) ≥ ⌈7·9/2⌉ = 32` und `R₂(⟨2,2,10⟩) ≥ 35` (in `lage-siebzig.md` Z. 88 steht `31` statt `32`).

#### 2. `opus-14-3-theta-zwei.md` (H1) — Urteil: trägt mit Präzisierung

- **Prüferlauf (nachgerechnet):** `sh erkundung/char2-allgemein/opus-14-3-theta-zwei/run.sh`: Rückgabecode `0`, Wandzeit `4 s`; `kette.py`, `kern.py`, `kreuz.py` reproduzieren alle drei Referenzen zeichengleich, alle vier Gegenproben (`kf-aus`, `fk-aus`, `kern-gerade`, `punkt`) werden erkannt.
- **H1 (§§2–3) — hergeleitet, nachgerechnet:** Ansatz `(A)` (`a_c = π′ − δ_c`), die Klassenformel mit Paketen (`π′ = 5`: `β_c ≥ (7,7,7)`; `π′ = 4` siebte Y: `(8,7,7)`; `π′ = 3, Q ≠ R`: `(7,8,8)`, vgl. `erkundung/moonshots/3213-fanokern/opus-13-3-pi-drei-quotient.md` §2) und der Ausschluss der Zeile „drei billige kollineare Farben“ über **Lemma S an `K`** (`4` explizite unabhängige Vektoren nach Abzug farbweiser reiner Korrekturen in `B_c`, also `f(K) ≥ 4 > 3 ≥ f₂`) tragen vollständig.
- **Präzisierung (echte Lücken außerhalb von H1, in §5.2 zu H3a, Z. 160–165):**
  1. Schritt 1 (Z. 160) folgert „`innen = β − 14 = 9` genau“ aus `dim(B^E ∩ L ⊗ X) = 9`, übersieht aber `(i, o) = (8, 15)` (weil `B ∩ (L ⊗ X)³` bei `Σ dim X_c = 15` echt kleiner ist).
  2. Schritt 4 (Z. 163) zählt nur `17 − κ₀` aktive `Ω` statt `17 − κ_out` (aktive plus innere inaktive `Ω`).
  Beides ist in `opus-14-3-kappa.md` §§2.1–2.2 korrigiert; die Profilkette stützt H1 allein auf §§2–3, nicht auf §5.2.

#### 3. `opus-14-3-kappa.md` (H2 (a)) — Urteil: trägt mit Präzisierung

- **Prüferlauf (nachgerechnet):** `JOBS=3 sh erkundung/char2-allgemein/opus-14-3-kappa/run.sh`:
  - Block 1 (`farbe2.py` + Gegenprobe `--falsch-rang`): bestanden (`raw = 730 541`, `good = 192 864`, `14` Klassen; identisch mit `farbe2-referenz.txt` und `farbe2-klassen.txt`).
  - Block 2 (`zaehlung.py` + Gegenprobe `--kappa0`): bestanden (identisch mit `zaehlung-referenz.txt`).
  - Block 3 (`kopplung.py fest 1`, mit `python-sat==1.9.dev27` in temporärem venv): bestanden (`encoding test: 40 cases, 0 mismatches`; identisch mit `fest-referenz.txt`).
  - **Block 4 (H2 (a), alle 14 Farbe-2-Klassen mit `(8, 7, 5)` und `cadical153`): bestanden — alle 14 Klassen `UNSAT`** (identisch mit `zeile-a-referenz.txt`).
  - Block 5 (Kontrollen `(8, 7, 6)` frei, `(8, 8, 8)` mit/ohne `--lemma-s`, `pruefe_modell.py`): nach `593 s` Gesamtlaufzeit mit Rückgabecode `-1` abgebrochen (Zeitlimit). Optionaler Block 6 (`glucose4`) wurde nicht ausgeführt.
- **hergeleitet:** Die Korrektur zu H3a (§§2.1–2.2: `κ_out`, `(i, o) ∈ {(9, 14), (8, 15)}`, `B_c ∩ L ⊗ X ⊆ L ⊗ K_f` aus `(id ⊗ fℰ)(x) = ℰ((f ⊗ id)(x)) = 0`), das Kopplungsmodell (§4.1: `s_c = 0` für `u_c ≤ 10`, Farbe 2 modulo `α*` mit `ū = 5`, `s̄₂ = 0`, `Σ dim M̄_R = 5`), die `GL₃(A) × GL₃(M̄)`-Symmetrie (§4.2) sowie die SAT-Kodierung in `erkundung/char2-allgemein/opus-14-3-kappa/kopplung.py#L68-L118` (Abschluss, Dimensionsanzeiger, Schalter, `4095` `T ∈ Hom(M, A)`) tragen vollständig.
- **Präzisierung 1 (§5.2, Z. 190):** Die Umformung `Σ_{c,P} dim(M_{P,c} ∩ N) ≤ 6, 12, 18` setzt `∩_P (M_{P,c} ∩ N) = 0` (also `s_c = 0`) voraus; bei `(8, 8, 8)` ist dies wegen `u_c ≤ 10` zwar erfüllt, sollte aber ausdrücklich genannt sein.
- **Präzisierung 2 (Laufumfang):** Block 5 lief ins Zeitlimit und Block 6 (`glucose4`) lief nicht. Der tragende Ausschluss von H2 (a) (Blöcke 1, 3, 4) ist vollständig reproduziert.

#### 4. `opus-14-3-h3.md` — Urteil: trägt

- **Prüferlauf (nachgerechnet):** Block 1 (`h3a.py` sowie beide Gegenproben `--kosten-eins` und `--nur-spannen`): Rückgabecode `0`, Wandzeit `3 s`, zeichengleich mit `h3a-referenz.txt`, beide Gegenproben erkannt. Die Blöcke 2 und 3 von `opus-14-3-h3/run.sh` rufen unverändert exakt dieselben `kopplung.py`-Befehle (`fest 1` sowie 14 Klassen `(8, 7, 5)` mit `cadical153`) auf, die bereits in `opus-14-3-kappa` (Blöcke 3 und 4) identisch zu `fest-referenz.txt` und `zeile-a-referenz.txt` reproduziert wurden. Block 4 (`ohne 8 8 8 --fix` + `pruefe_modell.py`) wurde wegen fehlendem System-`pysat` nicht erneut gestartet.
- **hergeleitet:** Das **Ergänzungslemma** (§2.1: `ker Π ∩ W′ = τ(L ⊗ K′)` der Dimension `2n`, Basisergänzung durch `d = 2n − (|S| − j)` reine Tensoren zu je zwei Produkten ⇒ `R(⟨2,2,n⟩) ≤ 4n − |S| + 2j`), die Anwendung auf H3a (§§2.2–2.3: `25 + κ_out + 2ε` bzw. `25 + κ_out + q`), die Rückführung von H3b „voll `c₀` / billig `d`“ (`β = (10, 7, 6)` eindeutig erzwungen aus `β₀ ≥ 10, β_d ≥ 7, β₂ ≥ 6, Σβ = 23`) auf H2 (a) per Farbtausch (§§3.1–3.2) und die `h = 5`-Bilanz in H4 (§4.1; `h = 6` ausdrücklich als *vermutet* markiert) tragen sauber.

#### 5. `opus-14-3-normalen.md` (Rest von H2 (b) und H3b) — Urteil: trägt

- **Prüferlauf (nachgerechnet):** `sh erkundung/char2-allgemein/opus-14-3-normalen/run.sh`: Rückgabecode `0`, Wandzeit `65 s`, zeichengleich mit `ausgabe.txt`, alle 7 Gegenproben greifen.
- **hergeleitet:**
  - `A*` (§2.1): Aus `Σ U_c = S ⊗ M` (`dim = 24`) folgt `Σ u_c ≥ 24`, mit Gleichheit genau bei `U₀ ⊕ U₁ ⊕ U₂` (bei `θ = 1`: `Σ κ_c = 4`).
  - `B′` unter bloßer Farbhüllen-Direktheit (§2.2): In der Nullrelation eines Kernelements von `F_p` verschwindet wegen `U₀ ⊕ U₁ ⊕ U₂` der Farbe-1-Anteil `Σ_{q ≠ p} q² ⊗ α_q = 0`; die sechs `q²` (`q ≠ p`) sind unabhängig, also `α_q = 0`, auch bei `s_c ≥ 1`. Damit `O ≤ 2 min_c(u_c + s_c) ≤ 16`.
  - Injektivitätskriterium `(I)` (§2.3) samt erschöpfendem Test in `normalen.py` (`inj`).
  - H2 (b) ohne `(6, 9, 9)` (§3), H3b „billig/billig“ (§4) und Rang-2-Paketkollision bei `π′ = 4, (0,1,1), θ = 1` (§5) sind lückenlos; wegen `Σ(dim D_c − κ_c^min) = 24` und `A*` ist Gleichheit `κ_c = κ_c^min` in jeder Farbe erzwungen.
- **Hinweis (übernommen):** Die im Text noch als ausstehend bezeichnete Gegenlesung der Sätze A und B aus `chatgpt-14-3-acht.md` ist inzwischen in `opus-gegenlesung-dot-143.md` (#2076) erfolgt.

**Offene ungelesene Eingänge nach Block B:** Die fünf rein gerechneten `θ = 1`-Berichte zu 14.3 sind jetzt gegengelesen (mit Block 5/6 von `kappa/run.sh` und Block 4 von `h3/run.sh` nicht gesondert nachgelaufen); für diesen Zweig der 70 stehen danach noch die übernommenen Literatur- und `13.3`-Eingänge offen (insbesondere Hopcroft–Kerr `R₂(⟨2,2,9⟩) ≥ 32` und `R₂(⟨2,2,10⟩) ≥ 35` über `F₂`, sowie `chatgpt-13-3-pi-drei.md`, `chatgpt-13-3-pi-vier.md`, `opus-13-3-pi-drei-quotient.md`, `fable-beweisarchitektur-m13.md` und `chatgpt-straffe-kette-13-3.md` §2, soweit nicht schon einzeln gegengelesen).

---

## Teil 2: Was sich ergibt (vermutet)

1. **vermutet:** Für den Block-B-Strang ist `lage-siebzig.md` Z. 88 (`⟨2,2,9⟩ ≥ 31`) und Z. 90 („nur gerechnet“) nach Zusammenführung dieses Pull Requests aktualisierbar; `R₂(⟨2,2,9⟩) ≥ 32` ist die korrekte Hopcroft–Kerr-Schranke, wird bei `m = 14` aber ohnehin nur als `m = 13`-Kontrolle benutzt.
2. **vermutet:** Falls `x.3` VIII §2.3 (`κ₀ = 12, ρ′ = 0`) auf einen eigenen tragenden Pfad ohne `FULL=1`-Nachlauf gestellt werden soll, lohnt die Trennung zwischen dem strukturellen Eingang OST §4.2 (hier gegengelesen) und dem numerischen Ausschluss §3 (`s_* = 1`).
3. **vermutet:** Das in `opus-14-3-h6-codewort-inzidenz.md` §3 implizite `|S_c| ≥ 2` lässt sich im Bericht (oder in einer späteren Lean-Fassung) direkt als 2-Zeilen-Korollar aus `(C5)` verankern, ganz ohne `(C3)`.

## Offenlegung

- Gelesen: `auftrag-antigravity-gegenlesung-opus-eingaenge-siebzig.md`, `erkundung/lage-siebzig.md`, die sieben Auftragsberichte ganz (`opus-14-3-h6-u-null-rest.md`, `opus-14-3-h6-codewort-inzidenz.md`, `opus-14-3-theta.md`, `opus-14-3-theta-zwei.md`, `opus-14-3-kappa.md`, `opus-14-3-h3.md`, `opus-14-3-normalen.md`), dazu die zugehörigen `run.sh`/READMEs/Quelltexte (`support.cpp`, `k4check.py`, `rows.py`, `rows_u0.py`, `bilanz.py`, `billig.py`, `kette.py`, `kern.py`, `kreuz.py`, `farbe2.py`, `zaehlung.py`, `kopplung.py`, `pruefe_modell.py`, `h3a.py`, `normalen.py`), sowie gezielt OHS §§1–4, `antigravity-gegenlesung-h6-opus.md` §§0–4, `chatgpt-14-3-h6.md` §§1–2, `chatgpt-f2-x-drei-acht.md` §§1–2, `chatgpt-f2-x-drei-fuenf.md` §6, `chatgpt-f2-dualer-defektkern.md` §5, `opus-14-3-h6-rho-eins-rest.md` (Auszüge), `opus-14-3-h6-fall-zwei/ref/register.txt` (Auszüge), `chatgpt-13-3-pi-drei.md`, `chatgpt-13-3-pi-vier.md`, `opus-13-3-pi-drei-quotient.md` §§0–5.
- Keine Subagenten, keine Fremdmodelle. `python-sat==1.9.dev27` wurde nur vom bestehenden `opus-14-3-kappa/run.sh` in ein temporäres venv unter `/tmp` installiert und beim Beenden gelöscht.
