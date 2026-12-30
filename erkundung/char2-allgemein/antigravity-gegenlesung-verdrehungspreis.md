Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Verdrehungspreis (`chatgpt-f2-verdrehungspreis.md`)

- **Auftrag:** `erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-verdrehungspreis.md`.
- **Gegenstand:** `erkundung/char2-allgemein/chatgpt-f2-verdrehungspreis.md` sowie die `twist*.py`-Prüfskripte und Referenzen `ref/twist*.txt` im Ordner `erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/`.
- **Lesestand:** `main` bei `3c2b60d` (Merge #2213).
- **Kennzeichnung:** *hergeleitet* = eigenständig von Hand nachvollzogen; *nachgerechnet* = mit eigenem unabhängigen Skript oder den Prüfprogrammen des Ordners geprüft; *übernommen* = aus den genannten Quellen ohne Neuprüfung; *vermutet* = nicht belegt.

---

## Teil 1: Urteil

| Punkt | Abschnitt | Urteil | Kern |
|---|---|---|---|
| (a) | §1 Rahmen, Astra-Übernahme, `L = [A]_× T`, Dichotomie, `k_H = m` | **trägt mit Präzisierung** | Alle Dimensionen und Übernahmen stimmen; `s = 0` (Lemma F, `2n ≤ m`) und die `𝔽₂`-Lesart von `L = [A]_× T` sollten explizit benannt werden. |
| (b) | §2.1 Quotient der rechten Koordinaten und `W_out` | **trägt mit Präzisierung** | Fixpunkttest und Bit-Layout sind über jedem Körper korrekt; `W` muss genau `F_0(X)` sein, was hier durch Brent automatisch erfüllt ist. |
| (c) | §2.2 Satz OQ und duale Formel | **trägt** | Primale und duale Rangformel sind äquivalent und exakt; eigene primale Nachrechnung am 79er gibt Preis 0 (und 1 beim Weglassen jeder einzelnen Basisrichtung von `L`). |
| (d) | §3 Symmetrische Alternative (S9), 7 Normalformen / 385 primitive Normalen | **trägt** | (S9) umfasst `ℓ ∥ b`; alle 385 primitiven Normalen zerfallen unter `GL_3(𝔽₂)` in genau die 7 Bahnen (7 + 5·42 + 168); alle Verläufe und der Schluss in `b = (1, 0, 0)` stimmen. |
| (e) | §4.1 Rang-eins-Alternative (30 Paare, 12 übrig, 2 Gradtypen, 3 Familien) | **trägt mit Präzisierung** | 30→12, die zwei `GL_2(𝔽₂)`-Bahnen und die drei Familien stimmen exakt; in Zeile 97 ist „eine auf `G_*` nicht verschwindende Zeile“ präziser als „eine nichtverschwindende Zeile“. |
| (f) | §4.2–4.3 Zwei binäre Relationen, Konzentration, freie Blöcke auf null | **trägt mit Präzisierung** | Die Blockreduktion modulo `D` ergibt exakt ein direktes Produkt `W = W_local × A^{n_0 − r}` und rechtfertigt OQ mit `e = 0`; in §4.2 Zeile 141 fehlt der explizite Ausschluss der reinen `ξ`-Relation. |
| (g) | §5 Grad eins: `307 → 178 →` kein Preis null | **trägt** | Normalform, `374 − 67 = 307` Unterräume, Bitcodierung in `twist_plane1.py`, Eingangsspann-Zahlen und OQ-Preisverteilung stimmen exakt. |
| (h) | §6 Grad zwei: `1.608` Normformen und zwölf Endzeugen | **trägt** | `24` Ebenen mit jeweils `dim D = 2`, `24·67 = 1.608` Formen über alle `r = 0..4`, `1.596` im Einzelrelationstest gestrichen, alle 12 Restfälle haben `ξ = 0` und primal/dual OQ-Preis 1. |
| (i) | §6.1 und §7 Folgerungen für `E₁₁`, `14.7`, `14.8` und `h* = 1` | **trägt mit Präzisierung** | Grenzen sind sauber gezogen; bei `h* = 1, j = 1, ρ_H = 1` ist `F_all` im Fall `codim = 2` nicht injektiv (OQ bleibt trotzdem korrekt wegen Surjektivität auf `im F_all`); kleinere Wortwahl-Präzisierungen. |
| (j) | Prüferordner `run.sh` und Gegenproben aus §8 | **trägt mit Präzisierung** | Alle Referenzen und Gegenproben reproduzieren bytegleich; der ungeteilte `time ./run.sh`-Lauf brach nach ~593 s am ~10-Minuten-Umgebungslimit mit Rückgabecode `-1` ab (direkt nach `old2_strata OK`), alle verbleibenden Stufen liefen direkt anschließend mit Rückgabecode `0` durch. |

---

### (a) §1: Übernahme aus Astra, `L = [A]_× T`, Dichotomie und `k_H = m` aus (G3)

**Urteil: trägt mit Präzisierung.**

- **[H/Ü]** Notation und Brent-Konvention `(p, q) ⊗ (u, v)` mit `τ(a ⊗ x) = (a, 0) ⊗ (0, x) + (0, a) ⊗ (x, 0)` decken sich mit `core.py` (`prodv`, `tau`) und `pappus79.json` (rechte Rollen durch `J` getauscht).
- **[H]** Bei `a_Ω = 2, h* = 0` liefert Astra §3 (`erkundung/moonshots/astra-verdrehung.md`, gegengelesen in `antigravity-gegenlesung-x-drei-zwei.md` (j)) `j = 1`, also `dim T = n + 1`, sowie eine eindimensionale Kerngerade von `A ⊗ T → L`. Daraus folgt `dim [A]_× T = 3(n + 1) − 1 = 3n + 2 = dim S_s + a_Ω = dim L`. Weil `[A]_× T ⊆ L` bereits über `𝔽₂` gilt, folgt `L = [A]_× T` über `𝔽₂`.
- **[H/Ü]** Die Dichotomie aus Astra §3 (genau eine projektive, binär normierbare Rang-eins-Richtung `G_* = w ⊗ ξ ∈ T` oder ein Kernerzeuger vom `A`-Rang 3 mit drei unabhängigen binären `G_1, G_2, G_3 ∈ T`, sodass `Z(x) = [G_1 x, G_2 x, G_3 x]` symmetrisch ist, da `e_1 × G_1 x + e_2 × G_2 x + e_3 × G_3 x = (Z_{23}+Z_{32}, Z_{31}+Z_{13}, Z_{12}+Z_{21}) = 0` auch in Charakteristik 2) ist korrekt übernommen.
- **[H/Ü]** Aus (G3) (`chatgpt-f2-architektur.md` §1.2, `opus-gegenlesung-f2-architektur.md` #1994) folgt bei `k = 1, g = 0, d + e ≤ 2` die Schranke `ρ_H = 3n − k_H ≤ 1`. Bei `h* = 0` ist `3n = m + 1`, also `k_H ≥ m`; mit `k_H ≤ m` folgt `k_H = m`. Wegen Brent spannen die rechten Werte `ρ(s)` den Raum `X_K` auf, weshalb `k_H = dim HP_1` mit dem Zeilenrang der gestapelten Transporterbasis übereinstimmt.

**Präzisierungen:**
1. Die Voraussetzung `s = 0` (Lemma F, `dim Kos(s) = 3n` und `2n ≤ m`) geht über `h* = dim S_s − 3n` und (G3) stillschweigend ein; wegen `3n = m + 1` ist `2n ≤ m` für alle `m ≥ 2` automatisch erfüllt.
2. Für `L = [A]_× T` über `𝔽₂` sollte kurz festgehalten werden, dass `dim_{𝔽₂}([A]_× T) = dim_K(([A]_× T)_K) = 3n + 2 = dim_{𝔽₂} L`.

---

### (b) §2.1: Quotient der rechten Koordinaten und Fixpunkttest `W_out`

**Urteil: trägt mit Präzisierung.**

- **[H]** Für eine lineare Abbildung `F_0 : X → W_max` mit Bild `W = F_0(X)` liefert die Zielraumeinschränkung eine Surjektion `F : X → W`, die eine Sektion `i : W → X` (`F i = id_W`) besitzt. Anwenden von `id_{A⊕A} ⊗ (F ⊕ F)` auf die Brent-Identität an `id_A ⊗ i(a ⊗ x)` reproduziert `τ_W(a ⊗ x)` auf der linken Seite und die projizierten Produkte mit den restringierten Kovektoren `C̃_t` auf der rechten Seite. Daher gilt `τ_W(A ⊗ W) ⊆ P` und somit `W ⊆ W_out`. Die Iteration ist monoton und trägt über jedem Körper.
- **[N/H]** Das Bit-Layout in `twist.py`, `twist_rankone.py`, `twist_multi.py` und `twist_hyper.py` stimmt mit `core.py` überein: für Blockbreite `d` liegt `τ(e_a, x)` auf `n >> (2d·a + d) ^ n >> (2d·(a + 3))`. Die Polynombedingung über `K = 𝔽₂(s)` erfasst auch alle `Y`-Paare (`p = 0`, `q = 0`, `p = q`, nicht beide null), weil `ℓ(s) ≠ 0` in `K`.

**Präzisierung:**
Damit die Sektion `i : W → X` existiert, muss `W` exakt der Bildraum `F_0(X)` sein (nicht nur ein Teilraum, der die projizierten Produktpaare enthält). Wegen der Brent-Identität spannen die rechten Produktfaktoren `(u_t, v_t)` allerdings bereits `X` auf, sodass `F_0(X)` und der Spann der projizierten rechten Faktoren hier zusammenfallen.

---

### (c) §2.2: Satz OQ (Outputquotienten-Preis) und duale Formel

**Urteil: trägt.**

- **[H]** Für `y ∈ L^⊥` verschwindet in der projizierten Brent-Identität jedes `Ω`-Glied, also `τ_W(y) ∈ P_Y`. Aus `L_0 ⊆ L` folgt `L^⊥ ⊆ L_0^⊥`, daher verschwindet die Abbildung `ψ : L_0^⊥ → V/P_Y`, `y ↦ τ_W(y) mod P_Y`, auf `L^⊥`. Ihr Rang ist höchstens `dim(L_0^⊥ / L^⊥) = dim L − dim L_0 ≤ e`.
- **[H]** Die Transponierte `ψ* : (V/P_Y)* → (L_0^⊥)*` identifiziert sich über `(V/P_Y)* ≅ P_Y^⊥` und `(L_0^⊥)* ≅ E*/L_0` mit `P_Y^⊥ --Φ--> E* → E*/L_0` (`Φ = τ_W*`). Daraus folgt `rank(ψ) = rank(ψ*) = dim(L_0 + Φ(P_Y^⊥)) − dim L_0`.
- **[N]** Sowohl die primale Umsetzung (`twist_output.py`) als auch die duale Umsetzung (`twist_audit.py`, `independent_price`) sind konsistent codiert. Die Konvention `⟨[a]_× G, e_j ⊗ v⟩ = e_j^T (a × G v)` stimmt in `twist_output.py:23` und `twist_audit.py:79` mit `τ(e_j ⊗ v)` überein. Eine unabhängige primale Nachrechnung am 79er (`pappus79.json`) ergibt `price(L, P_Y) = 0`, und beim Entfernen jeder einzelnen der 17 Basisrichtungen von `L` jeweils `price = 1`.

---

### (d) §3: Symmetrische Alternative (S9), sieben Normalformen / 385 primitive Normalen

**Urteil: trägt.**

- **[H]** Die Ebene `span{G_1, G_2, G_3} ∩ M_s` entspricht `b(s)^⊥` mit primitivem `b(s) ∈ 𝔽₂[s]_{≤2}^3 \ {0}`. Da `{[b(s)]_× w : w ∈ K^3} = b(s)^⊥`, ist `[ℓ(s)]_× (Z_0 + s Z_1) [b(s)]_× = 0` (S9) exakt die notwendige Polynombedingung (Grad `≤ 4`) einschließlich des kollinearen Falls `ℓ ∥ b`.
- **[H]** Unter `C ∈ GL_3(𝔽₂)` gilt `[C v]_× = C^{-T} [v]_× C^{-1}` (wegen `det C = 1` in `𝔽₂`). Die gleichzeitige Transformation `ℓ ↦ Cℓ`, `b ↦ Cb`, `Z ↦ C Z Cᵀ` erhält (S9) exakt. Schreibt man die drei Koordinatenpolynome von `b(s)` als Zeilen einer `3 × 3`-Matrix über `(1, s, s²)`, so wirkt `C` als invertierbare Zeilenoperation; der Zeilenspann ist eine vollständige Invariante.
- **[N]** Unabhängig nachgezählt: Es gibt genau `385` primitive Tripel in `𝔽₂[s]_{≤2}^3`. Die `GL_3(𝔽₂)`-Bahnen sind genau die `7` gcd-freien Unterräume (Dimension 1: nur `⟨1⟩`, Größe `7`; Dimension 2: `5` Bahnen à `42` = `210`, da `⟨s, s²⟩` und `⟨1+s, 1+s²⟩` nichttrivialen ggT `s` bzw. `1+s` haben; Dimension 3: `⟨1, s, s²⟩`, Größe `168`; Summe `385`), exakt repräsentiert durch die sieben Tupel der Tabelle. Alle sieben `W_out`-Dimensionsfolgen stimmen mit eigener Ausführung von `twist.fixed` überein (insbesondere `(1, 2, 0)` mit `6 → 1 → 0`, `(1, 0, 0)` mit `6 → 1 → 1`).
- **[H]** In der konstanten Klasse `b = (1, 0, 0)` bleibt nur `W_out = span{E_{11}} = span{b bᵀ}`. Für jedes `c ∈ b^⊥` (etwa `e_2, e_3`) gilt dann `Z(x) c = 0` für alle `x ∈ X`, sodass die zugehörigen Transporter `G_2, G_3` identisch null wären – im Widerspruch zur linearen Unabhängigkeit von `G_1, G_2, G_3` (und zum Rang 3 jedes nichtnulligen Elements von `M_s`). `twist.py` rechnet überdies direkt alle 385 Normalen durch, nicht nur die 7 Repräsentanten.

---

### (e) §4.1: Normalform der Rang-eins-Alternative

**Urteil: trägt mit Präzisierung.**

- **[H/N]** Mit `G_* = w ⊗ ξ` (`w = e_1`, `ξ ≠ 0`) und einer Basis `G_*, G_1, …, G_n` von `T` liefert eine auf `G_*` nicht verschwindende Zeile des Transportersystems eine primitive Gleichung `f(s) c_* + Σ g_i(s) c_i = 0` vom Grad `≤ 2` mit `f ≠ 0`, also `H_i(s) = G_i + (g_i(s)/f(s)) G_*` als `K`-Basis von `M_s`. Aus `deg ≤ 2` und `j = 1` folgt `t = dim_{𝔽₂} span{f, g_1, …, g_n} − 1 ∈ {1, 2}` sowie `t = n − n_0`.
- **[N]** Unabhängig nachgezählt: Es gibt genau `30` teilerfremde nichtkonstante Paare `(f, g)` mit `f, g ∈ {1..7}`, `f ≠ g`. `twist_rankone.py` eliminiert `18` (`W_out` ohne `ξ`-Richtung) und belässt `12` (`dim W_out = 4`).
- **[H/N]** Homogene `GL_2(𝔽₂)`-Substitutionen auf `(t, s)` wirken zugleich auf beiden Farbseiten und erhalten `τ` (wegen `M J Mᵀ = (det M) J = J` über `𝔽₂`); `G_i ↦ G_i + G_*` liefert `g ↦ g + f`. Unabhängig geprüft: Die `12` Paare zerfallen genau in die zwei Bahnen der Größe `6` (Grad 1 um `(1, s)`, Grad 2 um `(s, 1 + s²)`). Für `t = 2` spannt `{f, g_1, g_2}` ganz `𝔽₂[s]_{≤2}`, sodass `f` alle sechs `g ∈ {1..7} \ {f}` bestehen muss; das lässt genau `f ∈ {s, 1+s, s+s²}` (`{2, 3, 6}`), transitiv unter `GL_2(𝔽₂)` (homogen `ts, t(t+s), s(t+s)`). Nach Wahl von `f = s` und Reduktion modulo `s` sind `g_1 = 1, g_2 = s²` erreichbar, was genau die drei Familien `((1,2),)`, `((2,5),)`, `((2,1),(2,4))` liefert.

**Präzisierung (Zeile 97):**
„Eine nichtverschwindende Zeile des Transportersystems“ garantiert noch nicht `f(s) ≠ 0`, weil `G_*` einzelne Gleichungen durchaus erfüllen kann. Gemeint ist eine **auf `G_*` nicht verschwindende** Zeile; eine solche existiert wegen `G_* ∉ M_s` und definiert wegen `dim(T/M_s) = 1` dieselbe Hyperebene `M_s`.

---

### (f) §4.2 und §4.3: Zwei binäre Relationen, Konzentration und freie Blöcke

**Urteil: trägt mit Präzisierung.**

- **[H]** Da `H_i = G_i + (g_i/f) G_*` über `F_all : X → A^n ⊕ 𝔽₂` faktorisiert, folgt aus `k_H = m` (`§1`) sofort `ker F_all = 0`. Bei `h* = 0` (`3n = m + 1`) hat `W = F_all(X)` im Raum der Dimension `3n + 1` genau Kodimension `2`. Die reine `ξ`-Relation ist wegen `ξ ≠ 0` ausgeschlossen.
- **[H/N]** Für eine einzelne Relation in `R = Ann(W)` lässt sich ihr konstanter Teil durch `GL_{n_0}(𝔽₂)` auf `r = dim E ≤ 3` konstante Karten konzentrieren. Eine Koordinatenprojektion eines Kodimension-2-Raums hat Kodimension `≤ 2`. Die Auswertung von `ref/twist_hyper.txt` ergibt exakt `255 + 255 + 2047 = 2.557` Zeilen (jeweils alle `E ⊆ 𝔽₂³`, `z ∈ {0, 1}`, `h ∈ 𝔽₂^{3t}` ohne den Nullvektor); keine Zeile endet bei `len(L) = 2`.
- **[H]** Die Rechtfertigung in §4.3 trägt vollständig: Zu einer geordneten Basis `(r^{(1)}, r^{(2)})` von `R` kodieren die bewegten Karten feste Spaltenpaare `M_i = (h_i, g_i) ∈ A* ⊕ A*` (`D = span{M_i}`) und die konstanten Karten Spalten `S_j = (Y_j, Z_j) ∈ A* ⊕ A*`. Die Operation `G_i ↦ G_i + α_{ij} C_j` erhält `M_0, M_s, T`, die Quotienten `(f, g_i)` und alle `M_i` und verschiebt ausschließlich `S_j` um `α_{ij} M_i`. Mit einem direkten Komplement `span(C)` von `D` in `𝔽₂⁶` lässt sich jedes `S_j` eindeutig in `span(C)` reduzieren; anschließender Basiswechsel unter den `C_j` stellt die reduzierten Spalten auf `r ≤ dim span(C)` Karten dar und setzt alle übrigen Spalten auf `(0, 0)`. Damit ist `W = W_local × A^{n_0 − r}` ein direktes Produkt. Die Projektion auf `W_local` ist surjektiv, die Sektion „alle freien Blöcke null“ ist zulässig, alle weggelassenen `[a]_× C_j` verschwinden identisch auf `A ⊗ W_local`, und `L = [A]_× T` restringiert exakt auf `[A]_× T_local` (`e = 0` in OQ).

**Präzisierung (§4.2, Zeile 141):**
Im zweiten Spiegelstrich (`t = 1`, Grad 1) fehlt der explizite Zusatz „abgesehen von der ohnehin ausgeschlossenen reinen `ξ`-Relation `(E = (), h = 0, z = 1)`“; in `ref/twist_hyper.txt` bleibt sie mit `len(L) = 1` stehen. Ohne sie sind es exakt `139 = 128 + 11` verbleibende Zeilen, die ausnahmslos die genannte Beschreibung erfüllen.

---

### (g) §5: Grad eins: `307 → 178 →` kein Preis null

**Urteil: trägt.**

- **[H]** Im Grad-eins-Zweig haben zwei unabhängige bewegte Kovektoren nicht beide Wert 1 auf `w` (ihre Summe wäre nichtnull mit Wert 0, entgegen der Tafel §4.2); Bildrang 0 würde zwei Relationen mit `ξ`-Bit 1 ergeben, deren Summe `ξ`-Bit 0 hätte. Somit gibt es eine eindeutige Nichtnullrelation mit `(h, z) = (0, 1)` und eine zweite, normierbar auf `h(w) = 1, z = 0`. Der Stabilisator von `w = e_1` in `GL_3(𝔽₂)` operiert transitiv auf `{h ∈ A* : h(e_1) = 1}`, sodass `h = e_1*` wählbar ist.
- **[H/N]** Nach §4.3 werden alle konstanten Spalten `(Y_j, Z_j)` modulo `D = span{(e_1*, 0)}` reduziert, sodass sie in `𝔽₂⁵` (`Z_j` in 3 Bits, `Y_j mod h` in 2 Bits) liegen. Die Bedingung „mindestens ein `Z_j` hat Wert 1 auf `w`“ schließt genau die `67` Unterräume in `Z_1 = 0` aus: `374 − 67 = 307` Formen. Die Bitcodierung in `twist_plane1.py:12-14` (`Z = v & 7`, `Y = (v >> 3) << 1`, `L1 = 1 | ...`, `L2 = 1 << (d - 1) | ...`) stimmt exakt.
- **[N]** Alle Einträge der Tabelle in §5 stimmen mit `ref/twist_plane1.txt`, `ref/twist_output.txt` und `ref/twist_audit.txt` überein (`r = 1..5`: `16, 120, 140, 30, 1`; nach Spanntest `0, 30, 117, 30, 1`, Summe `178`; Preise: `15` mit Preis 1, `139` mit Preis 2, `24` mit Preis 4; kein Preis 0). Das Mitnehmen von `r > n_0` macht das Ergebnis nur stärker.

---

### (h) §6: Grad zwei: `1.608` Normformen und die zwölf Endzeugen

**Urteil: trägt.**

- **[N]** In `twist_plane2.py` stellt `assert 0 not in allowed` sicher, dass keine Nichtnullrelation `(h_1, h_2, z) = (0, 0, 0)` (mit `E ≠ 0`) die Tafel aus §4.2 besteht. Die Projektion von `R` auf die sieben Koordinaten `(h_1, h_2, z)` ist daher injektiv.
- **[N]** Unabhängige Auswertung von `ref/twist_hyper.txt` (`cc = 2`): `33` zulässige Schlüssel, daraus genau `24` Zweiebenen in `𝔽₂⁷`, deren alle drei Nichtnullworte zulässig sind. In sämtlichen `24` Ebenen gilt `dim D = 2` (`D = span{M_1, M_2}`). Damit hat `span(C) ≅ 𝔽₂⁴` exakt `67` Unterräume, und `24 · 67 = 1.608` erfasst sämtliche reduzierten Konfigurationen für `r = 0..4`.
- **[N]** `twist_plane2.py:39` vergleicht die drei konstanten Spanne `E_1, E_2, E_3` korrekt über `span(E) == span(F)` (unabhängig von der gewählten Basis). `1.596` Formen fallen (`24 + 348 + 840 + 360 + 24`); die `12` übrigen (`r = 1`, `B[1] = 64`, `L[1] = 512 = 1 << 9`) erzwingen alle die reine Relation `ξ = 0` (Widerspruch zu `ξ ≠ 0`) und besitzen zudem unabhängig geprüft primal wie dual den OQ-Preis `1`.
- *Hinweis:* Der alte Kommentar in `twist_plane2.py:33` (`# keep r<=3 ...`) ist überholt; der Code prüft tatsächlich alle `r = 0..4`. Die Darstellung `FG = ((2, 1), (2, 4))` kodiert `s G_2 + s² G_*`, was über `𝔽₂[s]` (und in `GF(8)` an allen 7 Nichtnullstellen, weiter `> 4`) äquivalent zu `G_2 + s G_*` ist.

---

### (i) §6.1 und §7: Folgerungen für `E₁₁`, `14.7`, `14.8` und Übertrag auf `h* = 1`

**Urteil: trägt mit Präzisierung.**

- **[H/Ü]** `E₁₁ = (1, 0, 1, 0, 0, 4)` und `14.7 = (1, 0, 1, 1, 0, 5)` erfüllen `k = 1, g = 0, d = 1, h* = 0, d + e ≤ 2` und nach Astra §§1–2 `2 ≤ a_Ω ≤ 2d = 2`, also `a_Ω = 2`; sie fallen damit unter Satz V0 (relativ zu Astra, `(G3)` und `s = 0`). Bei `14.8` (`d = 2`) fällt `a_Ω = 2`, während `a_Ω = 3, 4` nicht behandelt sind.
- **[H/N]** In §7 sind die Grenzen richtig gezogen:
  - Bei `h* = 1, j = 1`, eindimensionalem Kreuzkern und `a_Ω = 2` gilt `dim L − dim([A]_× T) = (3n + 3) − (3n + 2) = 1`, sodass OQ ab Preis `≥ 2` widerspricht. Die symmetrische Alternative und der Ausschluss der `ξ = 0`-Richtungen in den beiden Grad-zwei-Typen übertragen sich; im Grad-eins-Typ bleiben exakt die `15` Preis-1-Formen (`12` bei `r = 2`, `3` bei `r = 3`). Bei nur einer Relation zeigt `ref/twist_h1.txt` Preis-0- und Preis-1-Zeugen.
  - Bei `h* = 0, a_Ω > 2, j = 1` und eindimensionalem Kreuzkern gilt `e ≤ a_Ω − 2` (die Restriktion induziert eine Surjektion `L / L_0 ↠ ρ(L) / ρ(L_0)`), sodass bei `a_Ω = 3` die `163` Formen mit Preis `≥ 2` fallen (`15` Preis-1-Formen bleiben) und bei `a_Ω = 4` die `24` Preis-4-Formen (`154` bleiben). Die Hürde `j > 1` bzw. injektive Kreuzabbildung wird sauber benannt.

**Präzisierungen:**
1. Bei `h* = 1, j = 1, ρ_H = 1` (`k_H = m − 1`, `m = 3n`) ist `dim ker(F_all) ∈ {0, 1}`. Im Fall `codim(im F_all) = 2` ist `F_all` nicht injektiv; das Quotientenkriterium (§2.1–2.2) gilt dennoch unverändert, weil es nur Surjektivität von `F_all : X → im(F_all)` (samt Sektion) benötigt. Das sollte in §7 kurz expliziert werden.
2. In §6.1 sollte die implizite Voraussetzung `s = 0` (Lemma F) und die Kombination mit `a_Ω ≥ 2` aus Astra §2 kurz erwähnt werden. In §7 (Zeile 194) ist „im reinen Grad-zwei-Doppelrelationszweig“ etwas unpräzise; gemeint ist der Kodimension-2-Zweig von `t = 2`, Grad 2.

---

### (j) Prüferordner `run.sh` und Gegenproben aus §8

**Urteil: trägt mit Präzisierung.**

- **[N] Ungeteilter Gesamtlauf (`time ./run.sh`):** Der Aufruf in `erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/` wurde nach ca. 593 s (knapp 10 Minuten Laufzeitlimit der Umgebung) mit Rückgabecode **`-1`** abgebrochen. Bis zum Abbruch waren bereits erfolgreich und mit `cmp` bytegleich gelaufen: `slot OK`, `fibres-new OK`, `prepare-new OK`, alle 24 `cstage1`-Läufe (`0`–`23`), `filter.py`, alle 8 `cstage3`-Läufe (`0`–`7`) sowie `old2_strata OK`.
- **[N] Vollständige Prüfung aller übrigen Stufen (mit `PYTHONSAFEPATH=1`, `PYTHONPATH="$w"`):**
  - `sha256sum -c SHA256SUMS`: OK.
  - Alle neun `twist*.py`-Skripte (Rückgabecode **`0`**, zusammen **`157,22 s`**, sämtlich bytegleich zu `ref/twist*.txt`): `twist` `45,87 s`, `twist_rankone` `0,85 s`, `twist_hyper` `12,68 s`, `twist_plane1` `2,08 s`, `twist_output` `1,58 s`, `twist_plane2` `0,66 s`, `twist_h1` `2,37 s`, `twist_normalize` `1,16 s`, `twist_audit` `89,97 s`.
  - Die vier restlichen Skripte (mit `ref/slot.txt`, `ref/fibres-new.txt`, `ref/prepare-new.txt`, `ref/old2_strata.txt`, `ref/stage1/`, `ref/stage3/` als Eingabe; Rückgabecode **`0`**, zusammen **`86,96 s`**, sämtlich bytegleich zu `ref/*.txt`): `fibre_audit` `55,49 s`, `out_x3_pilot` `3,95 s`, `jquot` `18,47 s`, `jvp_pilot` `9,05 s`.
  - `summary.py`: Rückgabecode **`0`** (`fibres-new`: pass 1568; `old2_strata`: pass 24194; `stage1`: survivors 96; `stage3`: survivors 0).
- **[N] Gegenproben aus §8:**
  1. 79er (`pappus79.json`): `m = 16`, `79` Terme, `rank(L) = 17`, `rank(P_Y) = 62`, Brent-Identität auf allen 48 Ausgabekoordinaten erfüllt, `price = 0`; unabhängig geprüft gibt das Entfernen jeder einzelnen der 17 Basisrichtungen von `L` jeweils `price = 1`.
  2. Verkürzter R9-Test an `(f, g, p, q) = (1, 2, 0, 2)`: unabhängig geprüft ergeben voller Koeffiziententest und `GF(8)`-Auswertung Rang `5`, Weglassen der Grade `3` und `4` nur Rang `4`.
  3. Weglassen von OQ in Grad 1: `178` Formen überstehen den reinen Eingangsspanntest, `0` nach OQ.
  4. `twist_audit.py`: `441 + 1.890 + 1.134 = 3.465` `GF(8)`-Vergleiche, `178` duale Grad-eins-Preise und `12` duale Grad-zwei-Preise exakt übereinstimmend.

**Präzisierung:**
Der ungeteilte `run.sh`-Lauf konnte unter dem ~10-Minuten-Laufzeitlimit dieser Umgebung nicht bis zum Ende durchlaufen (Rückgabecode `-1` nach `old2_strata OK`). Alle Referenzen des Ordners wurden jedoch durch die direkte Fortsetzung der übrigen Stufen bytegleich reproduziert (die neun `twist*.py`-Skripte allein benötigen rund 2,6 Minuten).

---

## Teil 2: Was sich ergibt (vermutet)

1. **Injektive Kreuzabbildung bei `h* = 0, a_Ω = 3, j = 1` (14.8) erhält `e = 0` in OQ (vermutet).**
   Bei `h* = 0` (`dim S_s = 3n`), `a_Ω = 3` (`dim L = 3n + 3`) und `j = 1` (`dim(A ⊗ T) = 3n + 3`) erzwingt eine injektive Kreuzabbildung `A ⊗ T → L` wieder die exakte Gleichheit `L = [A]_× T` mit Überschuss `e = 0`. Es fehlt dort nur Astras Dichotomie aus dem eindimensionalen Kreuzkern; falls sich eine kleine Normalform für eine generische Hyperebene `M_s ⊂ T_K` vom Grad `≤ 2` ohne Rang-eins-Richtung bzw. ohne symmetrischen Kern findet, könnte der `W_out` + OQ-Apparat (`e = 0`) unmittelbar greifen. Für `j = 2, a_Ω = 3` wäre analog der auf Dimension `3` (statt `4`) gesenkte Kreuzkern in Astras Büschelargument aus §3 zu prüfen.

2. **Auflösung der `15` Preis-1-Formen in Grad 1 über `Ω`-Nebenbedingungen und Gruppenstruktur (vermutet).**
   Sowohl bei `h* = 1, j = 1, a_Ω = 2` als auch bei `h* = 0, j = 1, a_Ω = 3` bleiben im Grad-eins-Zweig exakt dieselben `15` Formen (`12` mit `r = 2, dim W_local = 8` und `3` mit `r = 3, dim W_local = 11`). Da OQ bislang nur `P_Y` gegen `[A]_× T_local` testet, könnten eine zusätzliche Auswertung von `Ω`-Paarbedingungen auf diesen kleinen Räumen, eine `n_0`-Schranke oder Astras `Sym_3(𝔽₂) ⊗ H_0`-Gruppenstruktur aus §5 diese `15` Formen weiter trennen, ohne zunächst `j > 1` lösen zu müssen.

3. **Kompakte Dualzeugen statt Rangtafeln für eine spätere Lean-Formalisierung (vermutet).**
   Für die `178` Grad-eins-Fälle (und die `12` Grad-zwei-Fälle, wobei dort bereits `ξ ≠ 0` genügt) muss eine Formalisierung den Rang von `τ(L_0^⊥) mod P_Y` nicht neu berechnen: Pro Fall reicht ein einziger expliziter Dualzeuge `h ∈ P_Y^⊥` zusammen mit einem `y ∈ L_0^⊥` und `⟨Φ(h), y⟩ = 1` in fest kleiner Dimension. Die eigentliche Formalisierungshürde dürfte deshalb weniger in den endlichen Prüfregistern liegen als in der vorgeschalteten Brücke (Astras Kernlemma, `GL_2`-Homogenisierung, `(G3)` mit `s = 0`).
