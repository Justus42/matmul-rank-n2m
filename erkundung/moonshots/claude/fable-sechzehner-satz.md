Außerhalb der Stufen, ungeprüft, kein Status.

# Kostet über F₂ jedes gesparte Produkt sechzehn Spalten? Relationen, ihr Preis und wo der Schluss hängt

**Auftragsnummer:** `fable-sechzehner-satz` (`erkundung/moonshots/auftrag-fable-sechzehner-satz.md`). **Autor:** Claude Code (Fable), eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 23.12.2026. **Lesestand:** `main` bei `d1e27a7627326d3bc74176e3b94240b345650378`.

## Tafel

**Der Satz m ≥ 16k ist nicht erreicht, auch nicht der erste Schritt (k ≥ 1 ⇒ m ≥ 16).** Erreicht sind Teilsätze. Die Belegarten gelten wie in den früheren Berichten: *hergeleitet* (eigene Herleitung hier), *nachgerechnet* (Programm im Ordner `fable-sechzehner-satz/`), *übernommen (Fundstelle)*, *vermutet*. Nichts ist gegengelesen, kein Lean.

| Nr. | Aussage | Geltung | Belegart |
|---|---|---|---|
| A | **2k gewichtete Ω-Relationen.** Für jede Zeile v₀ in allgemeiner Lage hat der Raum der w ∈ K^Ω mit Σ_{t∈Ω} w_t (v₀·ℓ_c(t))⁻¹ ℓ_c(t) ⊗ ρ_c(t) = 0 für alle drei Farben Dimension ≥ 2k. | jedes Verfahren mit binären linken Faktoren, jede Breite, auch nicht straff | hergeleitet (§2.1), an 8 Verfahren nachgerechnet |
| B | **Flaggenlemma.** Für jede geordnete Basis (N, N₁, N₂) von F₂³ gibt es zusammen mindestens 2k unabhängige Verfahrensrelationen mit NᵀN(x) = 0, deren Träger ganz in einer der drei Leitfarbenklassen liegt. | jedes binäre Verfahren | hergeleitet (§2.3), nachgerechnet (alle 168 Basen, 8 Verfahren; bei den Sparblöcken mit Gleichheit) |
| C | Im straffen Fall sind n, h\* und d + e binäre Invarianten von V₀; die Syzygien sind F₂^Ω; die Koszul-Syzygien stehen senkrecht auf den Ω-Relationen. Also **h\* ≥ b_Ω ≥ 2k + 2l − e_tot** und m ≥ 10k + 3(d + e) + 2l − e_tot. | straff | hergeleitet (§3), nachgerechnet |
| D | **Preisbilanz.** m − l ≤ 2\|Ω\| − ρ(Λ), also ρ(Λ) ≤ m + 2k + l. Kostet jede unabhängige Relation neun Gruppengleichungen (ρ(Λ) ≥ 9 dim Λ), so folgt m ≥ 16k + 17l. | straff, punktdirekt | hergeleitet (§4); die Voraussetzung ist für dim Λ ≥ 2 offen |
| E | **Eine Relation.** Jede Ω-Relation hat mindestens zehn Gruppen. Zehn Gruppen hat nur der Keim (neun Rahmen). Elf Gruppen haben vier Typen. | straff, punktdirekt, m ≤ 15, k = 1; Eingang nur R₂(j) für j ≤ 9 | hergeleitet (§5) mit vollständiger Aufzählung (nachgerechnet) |
| F | **Zwei Keime.** Zwei Relationen vom Keimtyp teilen keine Gruppe; ihre Vereinigung hat mindestens 17 Stellen. | wie E | hergeleitet (§6) mit Aufzählung (473 978 Lagen, 456 Rangtests; nachgerechnet) |
| G | **Kein straffes punktdirektes Verfahren der Länge 5m − 1 für m ≤ 13.** Bei m = 14, 15 bleiben nur Gewichtsmuster mit höchstens einem Keim. | wie E | hergeleitet aus E, F |
| H | In Charakteristik 2 gilt für jeden farbunabhängigen Transporter G und jede Verfahrensrelation x: Σ_Ω x_t y_t N_t = Σ_Y x_t κ_t P̃_t. | jedes Verfahren in Charakteristik 2 | hergeleitet (§3.3) |
| V | **Vermutet:** (V-ρ) ρ(Λ) ≥ 9 dim Λ; (V-h) h\* ≥ 2k für jedes binäre Verfahren. | – | vermutet (§7) |

**Benutzte Eingänge.**
- B-043, B-035, B-038, B-045 nur als R₂(j) = 5j für 3 ≤ j ≤ 9; dazu R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11 (übernommen: README-Tabelle über `a10-a12/fable-beweisarchitektur.md` §3). B-040 und B-043 als R₂(j) ≥ 5j − 1 für j ≤ 15.
- Lemma F (s = 0) aus `a10-a12/opus-binaerer-schritt-m10-12.md` §1, DIM aus `char2-allgemein/chatgpt-steigung-39-8.md` §1.
- Das binäre Wörterbuch (W0)–(W3), die Zählidentität, Satz 1′ (T1–T4), Lemma S, Lemma H und die Bedingungen (G), (L) aus `a10-a12/fable-beweisarchitektur.md` §§1–5. (L) ist dort von Astra übernommen.
- Meine Identitäten aus `moonshots/claude/fable-ersparnis-und-steigung.md` §§3–4 (zweiter Rahmen, s′ ≥ 2k).
- **Nicht benutzt:** R₂(m) = 5m für 10 ≤ m ≤ 15 und die Fallanalysen dahinter; der Kopplungspreis (er wird nur zum Vergleich genannt).

**Wo es hängt (kurz, §8).** (1) Paare von Relationen, von denen höchstens eine ein Keim ist. (2) Fehlende Punktdirektheit. (3) Nicht straffe Verfahren: dort gibt es nur A und B, keine Entsprechung zu (G), (L), (S). (4) Für k ≥ 2 die Additivität des Preises.

**Wie viel Fallanalyse ersetzt das (§9)?** Wenig. G ersetzt die straffen, punktdirekten Zweige bis m = 13 durch eine Aufzählung von unter einer Minute und braucht dafür keinen Rang jenseits der Breite 9. Die positiven Profile (E₁₁, C₁₂, 13.3, 14.3, 14.7, 14.8, 15.3, 15.9, 15.10) und der offene Einrelationenrest 15.1 bleiben unberührt.

---

**Schreibweise.** Wie in `a10-a12/fable-beweisarchitektur.md` §1: Stellen t mit A_t ∈ F₂^{3×2}, B_t ∈ F₂^{2×m}, C_t ∈ F₂^{3×m}; Farben v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂; ℓ_c(t) = A_t v_c, ρ_c(t) = B_tᵀJ v_c mit J = [[0,1],[1,0]]; X = F₂^m, E = F₂³ ⊗ X. Ω sind die Stellen mit linkem Rang zwei, Y_c die Stellen mit ℓ_c = 0. Eine Ω-Stelle hat einen **Rahmen** (ℓ₁, ℓ₂, ℓ₃), drei Punkte einer Fano-Geraden, und die Normale N_t = ℓ₁ × ℓ₂. z(t) = (ℓ_c(t)ρ_c(t)ᵀ)_c ist der Pfadvektor, V ihr Spann, D_c die Farbspanne, V₀ = ΣD_c. Eine **Verfahrensrelation** ist ein x mit Σ_t x_t z(t) = 0; dann ist N(x) = Σ_t x_t ℓ₁(t)ρ₂(t)ᵀ, und x = (⟨C_t, N(x)⟩)_t. Rel ist ihr Raum (Dimension 3m). k = 5m − r. K ist eine Erweiterung von F₂.

G_{P,c} ist der Spann der ρ_c(t) der Ω-Stellen mit ℓ_c(t) = P. Λ ist der Raum der **Ω-Relationen**: Mengen T ⊆ Ω, bei denen an jedem Punkt in jeder Farbe die rechten Werte zu null summieren. Die Stellen von T mit demselben Punkt in derselben Farbe sind eine **Gruppe**. Ferner b = dim Λ, X′ = Σ G_{P,c}, l = m − dim X′, e_c = Σ_P dim G_{P,c} − dim Σ_P P ⊗ G_{P,c}, e_tot = Σ e_c. **Punktdirekt** heißt e_tot = 0. **Straff** heißt |Ω| = 6m − r.

## 1. Die Frage in einer Zeile

**Übernommen (eigener Bericht §8, mit s = 0 aus Lemma F).** m − 8k = h\* + 2g + 3(d + e). Der Satz m ≥ 16k heißt also h\* + 2g + 3(d + e) ≥ 8k. Bei k = 1 sind das drei Aussagen: h\* ≥ 8 für d + e = 0, h\* ≥ 5 für d + e = 1 und h\* ≥ 2 für d + e = 2 (jeweils bei g = 0).

Die Frage ist damit eine Frage nach **h\***, der Zahl der Syzygien von J, die nicht aus Transportern kommen. Die binären 79er haben h\* = 2 und d + e = 2. Dieser Bericht gibt h\* im straffen Fall eine binäre Lesart (§3) und zeigt, dass dort h\* mindestens die Zahl der Ω-Relationen ist.

## 2. Zwei Aussagen für jedes Verfahren

### 2.1 Gewichtete Ω-Relationen

**Hergeleitet.** Es sei v₀ ∈ K³ mit v₀·P ≠ 0 für alle sieben Punkte P (zum Beispiel allgemein, oder v₀ = (1, ω, ω²) mit ω ∈ F₈ ∖ F₂). Setze c_a(t) = v₀·ℓ_a(t) für a = 1, 2, 3, also c₃ = c₁ + c₂, und P′ = {(⟨C_t, N⟩)_t : v₀ᵀN = 0}, Q_B = {z : Σ z_t B_t = 0}.

1. Brent mit A = v₀ψᵀ gibt Σ_t θ_t (ψ₁c₁(t) + ψ₂c₂(t)) B_t = 0 für θ ∈ P′. Die Abbildung P′³ → Q_B², (θ₀, θ₁, θ₂) ↦ (c₂θ₀ + c₁θ₁, c₂θ₁ + c₁θ₂) hat also einen Kern der Dimension ≥ 6m − 2(r − 2m) = 2k.
2. Weil (c₁(t), c₂(t)) nirgends null ist, hat jedes Kernelement die Gestalt θ_j = θ̃ · c₁^{2−j} c₂^j. Also liegt θ̃ · q(c) in P′ ⊆ Rel für jede quadratische Form q.
3. Wähle q_a = c_{a′} c_{a″} (das Produkt der beiden anderen Koordinaten). An einer Y-Stelle der Klasse a\* ist c_{a\*} = 0. Also trägt x^{(a)} = θ̃ q_a(c) nur auf Ω ∪ Y_a. In der Relationsgleichung der Farbe a fallen die Stellen von Y_a weg, weil dort ℓ_a = 0 ist. Mit w_t = θ̃_t c₁c₂c₃ auf Ω bleibt

  **Σ_{t∈Ω} (w_t / (v₀·ℓ_a(t))) · ℓ_a(t) ρ_a(t)ᵀ = 0 für a = 1, 2, 3.**   (1)

4. θ̃ ↦ w ist injektiv: Ist w = 0, so trägt x^{(a)} nur auf Y_a, und eine Verfahrensrelation mit Träger in Y_a ist null (W2).

Das ist Aussage A. Sie braucht weder Straffheit noch Punktdirektheit. Binär müssen nur die linken Faktoren sein.

**Hergeleitet (Lesart).** Gruppiert nach dem Punkt P = ℓ_a(t) heißt (1): Σ_P (v₀·P)⁻¹ P ⊗ g_{P,a}(w) = 0 mit g_{P,a}(w) = Σ_{t an (P,a)} w_t ρ_a(t). Die sieben Vektoren (v₀·P)⁻¹P haben einen vierdimensionalen Relationenraum, nämlich die Funktionen P ↦ (v₀·P)(α(P) + α₀). Also

  g_{P,a}(w) = (v₀·P) · (X_a(P) + x_a) mit X_a: K³ → K^m linear und x_a ∈ K^m.   (2)

Im punktdirekten Fall ist die rechte Seite null, und w ist eine K-Kombination von Elementen von Λ. Ohne Punktdirektheit ist (2) der **affine Defekt**: Die Gruppensummen dürfen ein Vielfaches einer Tensorrelation der Form von Lemma H sein.

**Nachgerechnet** (`zweiter_rahmen.py`, GF(2¹⁶), zwei Zufallszeilen): Bei den vier binären Sparblöcken ist dim W′ = 2, die Gewichte w haben Rang 2, sind punktweise Relationen und über F₂ definiert. Dort ist also W′(v₀) ≅ Λ ⊗ K über die Multiplikation mit der Fano-Kubik c₁c₂c₃. Das beantwortet Frage 1 aus §10 meines früheren Berichts für diese Blöcke. Bei Hopcroft–Kerr (m = 5 bis 8) ist W′ = 0.

### 2.2 Was das nicht leistet

A sagt nichts über die Größe der Träger. Im straffen, punktdirekten Fall ist A genau das bekannte b ≥ 2k. Im Einrelationenfall von 15.1 ist A von selbst erfüllt: Dort ist die Abbildung der Stellen auf die Punkträume surjektiv auf den Summenkern, und der zweite gewichtete Vektor existiert für jede Zeile (hergeleitet, Zählung wie in `char2-allgemein/chatgpt-typ-3000.md` §5).

### 2.3 Der binäre Schatten: Flaggenlemma

**Hergeleitet.** Der Kern aus Schritt 1 ist W′ = P′³ ∩ 𝒞(v₀), wobei 𝒞(v₀) die Tripel sind, die an jeder Stelle proportional zu (c₁², c₁c₂, c₂²) sind. Lässt man v₀ längs N + sN₁ + s²N₂ gegen einen binären Vektor N laufen, so konvergieren beide Räume, und die Dimension des Schnitts kann im Grenzwert nur wachsen. Der Grenzwert von 𝒞 ist stellenweise die Gerade zum **Leitvektor** ĉ_t, dem ersten von null verschiedenen unter A_tᵀN, A_tᵀN₁, A_tᵀN₂. An binären Punkten trifft jede der drei Formen q_a genau eine der drei Farben. Also zerfällt der Grenzraum nach den drei Leitfarbenklassen 𝒯^u, und

  **Σ_u dim {x ∈ Rel : NᵀN(x) = 0, Träger in 𝒯^u} ≥ 2k** für jede geordnete Basis (N, N₁, N₂).   (3)

Gleichwertig: Die auf zwei Klassen eingeschränkten Ausgabefaktoren C_t modulo N ⊗ X haben Ränge, die sich zu höchstens 6m − 2k summieren. Jede solche Relation gibt eine lineare Abhängigkeit Σ B_t = 0 unter den rechten Faktoren ihrer Stellen mit A_tᵀN ≠ 0.

**Nachgerechnet** (`flaggen.py`): (3) gilt für alle 168 Basen an acht Verfahren. Bei den vier Sparblöcken ist das Minimum genau 2, bei Hopcroft–Kerr 0. (3) ist eine rein binäre Aussage ohne Rahmen. Eine untere Schranke für m habe ich daraus nicht gewonnen (§8.3).

## 3. Der straffe Fall: h\* zählt mindestens die Ω-Relationen

### 3.1 Alles ist binär

**Hergeleitet.** Für eine Farbe φ in allgemeiner Lage ist ℓ_φρ_φᵀ = φ₁(φ₁+φ₂)·ℓ₁ρ₁ᵀ + φ₂(φ₁+φ₂)·ℓ₂ρ₂ᵀ + φ₁φ₂·ℓ₃ρ₃ᵀ. Im straffen Fall ist V = D₁ × D₂ × D₃ und V₀ = D₁ ⊕ D₂ ⊕ D₃ (übernommen: Satz 1′). Also ist der Spann D_φ der generischen Tensoren gleich V₀ ⊗ K, für jede Farbe. Daraus:
- Der Syzygienraum ist V₀^⊥ ⊗ K, und ν: V₀^⊥ → F₂^Ω, M ↦ (ℓ₁(t)ᵀMρ₂(t))_t ist bijektiv (T2). **Die Syzygien sind die Ω-Stellen.**
- Der Transporterraum ist 𝒢 ⊗ K mit 𝒢 = {G ∈ Hom(X, F₂³) : Gρ × P = 0 für alle P ⊗ ρ ∈ V₀}. Jeder Transporter ist farbunabhängig: G R_t = y_t · A_t an Ω-Stellen mit y_t ∈ F₂, und Gρ_c(t) ∈ ⟨P_t⟩ an Y-Stellen. (Die Fassung „Gρ_c = 0 auf Y_c“ wäre zu streng und gäbe 𝒢 = 0; siehe `versuche/V-SZ-sechzehner-satz.md`.)
- n = dim 𝒢, g = 0, h\* = |Ω| − 3n = m + k − 3n, d + e = n − 3k.
- Die Koszul-Syzygie [u]_× G hat das ν-Bild y(G) ∘ (u·N_•). Der **Koszul-Code** 𝒦 = {y(G) ∘ (u·N_•)} ⊆ F₂^Ω hat wegen s = 0 Dimension 3n.

Dass H im straffen Fall über F₂ definiert ist, steht als Nebenergebnis schon in `a10-a12/fable-beweisarchitektur.md` §7. Neu ist nach meinem Lesestand die Identifikation mit F₂^Ω und das Folgende.

### 3.2 Die Relationen stehen senkrecht auf dem Koszul-Code

**Hergeleitet.** Es sei x eine Verfahrensrelation mit Träger in Ω und G ∈ 𝒢. Aus Σ_t x_t (A_tv)(R_tw)ᵀ = det(v, w)·N(x) folgt nach Anwenden von G auf den rechten Faktor

  Σ_t x_t y_t (A_tv) ⊗ (A_tw) = det(v, w) · Z, Z = (id ⊗ G)N(x).

Tauscht man v und w und transponiert, so bleibt die linke Seite gleich, und die rechte wird det(w, v)Zᵀ. In Charakteristik 2 ist also Z = Zᵀ. Mit v = e₁, w = e₂ ist Z = Σ x_t y_t ℓ₁ ⊗ ℓ₂, und Z − Zᵀ = 0 heißt

  **Σ_{t∈Ω} x_t y_t(G) N_t = 0.**   (4)

Die Paarung der Koszul-Syzygie [u]_×G mit der Klasse von N(x) ist u·Σ x_t y_t N_t, also null. Die Klassen N(x) der Ω-Relationen sind in E/V₀ linear unabhängig (T2). Also liegt Rel ∩ F₂^Ω in 𝒦^⊥, und

  **h\* = |Ω| − dim 𝒦 ≥ b_Ω := dim(Rel ∩ F₂^Ω) ≥ b.**   (5)

In ungerader Charakteristik gibt dieselbe Rechnung Z = −Zᵀ; dort verschwindet der symmetrische Teil und nicht Σ x_t y_t N_t. (4) ist also eine Aussage der Charakteristik 2.

**Hergeleitet (Zählung von Λ, wie Lemma R1, mit Defekt).** Im straffen Fall ist b ≥ 2k + 2l − e_tot: Das Bild von Ω in ⊕G_{P,c} liegt im Kern der Summation nach X′, und Σ dim G_{P,c} ≤ dim V₀ − 3l + e_tot = 2m − k − 3l + e_tot.

**Folgerung (Aussage C).** Im straffen Fall gilt m − 8k = h\* + 3(d + e) ≥ 2k + 2l − e_tot + 3(d + e). Punktdirekt also **m ≥ 10k + 3(d + e)**. Das ist für k = 1 dieselbe Zahl wie der Null-Defekt-Satz (übernommen: 2m ≥ 19k + 6e), hat aber eine andere Quelle und ist bei den 79ern scharf: h\* = b = 2.

**Nachgerechnet** (`straff.py`): An den vier Sparblöcken und vier Hopcroft–Kerr-Verfahren ist das Verfahren straff, ν bijektiv, dim 𝒦 = 3n, Λ ⊥ 𝒦 und h\* ≥ b. Die Werte (n, h\*, b) sind (5, 2, 2) bei beiden 79ern, (5, 3, 2) beim 84er, (5, 4, 2) beim 89er; n und h\* stimmen mit den Rahmenwerten aus meinem früheren Bericht §5 überein.

### 3.3 Die allgemeine Fassung von (4)

**Hergeleitet (Aussage H).** Für eine beliebige Verfahrensrelation x und einen farbunabhängigen Transporter G mit G·R_t = P_t w_tᵀ an den Y-Stellen (linker Faktor P_t c_tᵀ) sei κ_t = det(c_t, w_t). Derselbe Vergleich gibt

  Σ_{t∈Ω} x_t y_t N_t = Σ_{t∈Y} x_t κ_t P̃_t und Σ_{t∈Y} x_t κ_t P_t = 0, mit P̃ = (P₂P₃, P₁P₃, P₁P₂).

Das ist die Polarisierung der Darstellung A J AᵀG = Σ_Ω y_t⟨A_t, A⟩²C_t + Σ_Y (…) aus meinem früheren Bericht §3. In Charakteristik 2 sind die Quadrate additiv, und der ganze Transporter wird von den Y-Stellen mit κ_t ≠ 0 getragen: Σ_{P} (P·a)(P·b) M_P = (abᵀ + baᵀ)G mit M_P = Σ_{t∈Y an P} κ_t C_t.

## 4. Die Preisbilanz: warum 16, und warum es am Gruppenrang hängt

**Definition.** Für einen Teilraum Λ′ ⊆ Λ sei ρ(Λ′) der **Gruppenrang**: der Rang der Gleichungen Σ_{t ∈ T an (P,c)} ρ_c(t) = 0 (T ∈ Λ′, alle Punkte und Farben) in den 2|Ω| formalen rechten Werten ρ₁(t), ρ₂(t). Für eine zusammenhängende Relation mit γ Gruppen ist ρ = γ − 1.

**Hergeleitet (Bilanz, Aussage D).**
- X′ wird von 2|Ω| Werten erzeugt, die ρ(Λ) Gleichungen erfüllen: m − l ≤ 2|Ω| − ρ(Λ). Straff ist |Ω| = m + k, also **ρ(Λ) ≤ m + 2k + l**.
- Es gibt b ≥ 2k + 2l unabhängige Relationen (punktdirekt).
- Kostet jede davon c Gleichungen, also ρ(Λ) ≥ c·b, so folgt **m ≥ (2c − 2)k + (2c − 1)l**.

Mit c = 9 ist das m ≥ 16k + 17l. Die Zahl 16 ist also 2·9 − 2: zwei Relationen je gespartem Produkt, neun Gleichungen je Relation, minus zwei.

**Hergeleitet (S).** Für eine Familie 𝒮 paarweise disjunkter verschmolzener Stellen (§5.1) mit rechtem Spann U′ der Dimension j′ gilt

  ρ(𝒮) ≤ |𝒮| + λ(𝒮) − 1 + κ, κ = 5(m − j′) − R₂(m − j′),   (S)

wobei λ(𝒮) die Dimension der Relationen ist, die Vereinigungen von Gliedern von 𝒮 sind, und ρ(𝒮) der Rang ihrer Gleichungen. Beweis wie Lemma R3: Die Stellenbilder haben Rang |𝒮| − λ im Summenkern, also Σ dim G′ − j′ ≥ |𝒮| − λ; Lemma S mit V = ∏D_c und Punktdirektheit gibt Σ dim G′ ≤ 2j′ − 1 + κ; und j′ ≤ 2|𝒮| − ρ(𝒮). Für m − j′ ≤ 9 ist κ ≤ 0 nach den Eingängen, ohne Induktion.

Aus (S) folgt |Träger(Λ′)| ≥ ρ(Λ′) − dim Λ′ + 1, wenn κ ≤ 0 ist und im Träger keine weiteren Relationen liegen. Die Trägergröße folgt also aus dem Gruppenrang, nicht umgekehrt.

**Nachgerechnet** (`straff.py`): ρ(Λ) = 18 bei beiden 79ern und beim 84er, 19 beim 89er. Bei den 79ern ist m = 2|Ω| − ρ: Der rechte Raum ist der universelle. Beim 84er und 89er ist er ein echter Quotient.

**Hergeleitet (Paarformel).** Für zwei Relationen T₁, T₂ ist ρ(⟨T₁, T₂⟩) = ρ(T₁) + ρ(T₂) − c₁₂, wobei c₁₂ die Zahl der **geteilten Gruppen** ist (Blöcke (P, c), auf denen T₁ und T₂ dieselbe nichtleere Stellenmenge haben), sofern es keine dritte unabhängige Relation in der Gruppenhülle gibt. Abzählen allein gibt nur ρ ≥ 13: Drei Relationen mit je zehn Gruppen, von denen je zwei fünf teilen, wären zahlenmäßig möglich (15 Blöcke, Rang 15 − 2). Das ist das Muster der Pappus-Blöcke, und an dieser Stelle muss die Fano-Ebene eingehen.

**Deutung, nicht nachgerechnet.** Liest man die Bilanz formal für die Blöcke mit drittem Körperelement (dort habe ich Λ nicht berechnet), so wäre der Preis je Relation höchstens 7,5 beim 64er (ρ ≤ m + 2k = 15 bei b = 2) und 6,5 beim 486er (ρ ≤ 117 bei b = 18). Die drei Zahlen 9, 7,5 und 6,5 entsprächen 16, 13 und 11 Spalten je gespartem Produkt.

## 5. Eine Relation kostet neun: der Keim ist das einzige Atom mit zehn Gruppen

Voraussetzung in §§5–6: straff, punktdirekt, r = 5m − 1, m ≤ 15.

### 5.1 Verschmelzen von Zwillingen

**Hergeleitet.** Stellen einer Relation mit demselben Rahmen heißen Zwillinge. Ersetzt man eine Zwillingsmenge τ durch eine Stelle mit R_τ = Σ_{t∈τ} R_t, so bleiben die Gruppengleichungen gültig, die Endpunkttensoren liegen in V₀, und die Klasse von τ ist die Summe der Klassen. Dann gilt:
- (G) Keine Gruppe besteht aus einer einzigen verschmolzenen Stelle. Sonst wäre R_τ(P) = 0 und die Klasse von τ null, gegen (T2).
- (L) Die Relation trifft mindestens sechs Geraden (übernommen; die Aussage hängt nur von den Geradensummen ab).
- (S) gilt für verschmolzene Stellen (§4).

Der **Typ** T\* einer Relation ist ihre Rahmenmenge. Gruppenzahl und Gruppenrang von T und T\* sind gleich.

### 5.2 Mindestens zehn Gruppen

**Hergeleitet.** Jede Farbe benutzt mindestens drei Punkte: Durch zwei Punkte gehen nur fünf Geraden, gegen (L). Also γ ≥ 9.

**Nachgerechnet** (`atome.py`, vollständig über alle Punktmengen der drei Farben, bis auf Kollineationen und Farbvertauschung):

| Punkte je Farbe | Typen mit (G), (L) | Rahmen | Gruppenrang | (S) | universeller Raum |
|---|---:|---:|---:|---|---|
| 3 + 3 + 3 | 1 („Siebener“) | 7 | 8 | verletzt | m = 6, Klassen 6 von 7 |
| 3 + 3 + 4 | 1 (**Keim**) | 9 | 9 | erfüllt | m = 9, Endpunktrang 17, Klassen 9 von 9 |
| 3 + 4 + 4, mindestens 10 Rahmen | 4 | 10, 10, 11, 12 | 10 | erfüllt | m = 10, 10, 12, 14 |

**Hergeleitet (Aussage E).**
- Der Siebener hat ρ = 8 bei 7 Stellen. Nach (S) mit λ = 1 wäre κ ≥ 1 und j′ = 6, also R₂(m − 6) = 5(m − 6) − 1. Für m ≤ 15 ist m − 6 ≤ 9, und das widerspricht den Eingängen. **Jede minimale Relation hat mindestens zehn Gruppen.** Der Siebener ist die F₂-Gestalt der Neun-Gruppen-Figur: Er wäre ein Kern für m = 6 mit sieben Stellen, also eine Ersparnis schon bei Breite 6. Über größeren Körpern hat die Neun-Gruppen-Figur neun Stellen (Pappus) und ist zulässig. Hier geht „sieben Punkte statt neun“ in einen Beweisschritt ein.
- Mit zehn Gruppen gibt es nur den Keim: Farbe 1 auf einer Geraden a, Farbe 2 auf drei der vier Punkte außerhalb, Farbe 3 auf allen vier. Das ist der Keim aus `steigung-fuenf/pappus/chatgpt-fano-f1.md`.
- Eine minimale Relation hat |T\*| ≥ γ − 1 Rahmen (aus (S); κ = 1 erzwänge j′ ≤ 5 und |T\*| ≤ 6, was mit (G), (L) nur der ausgeschlossene Fall γ = 9 erlaubte). Also |T| ≥ 9, und |T| ≥ 10, wenn T kein Keim ist. Typen mit 3 + 3 + 5 Punkten haben höchstens neun Rahmen und scheiden bei elf Gruppen aus.

Gegenüber Satz 2 aus `fable-beweisarchitektur.md` §5 braucht das keine Ränge der Breiten 10 bis m − 1 und keine Prüfung aller Teilmengen: (S) wird nur für die ganze Relation benutzt, und die Aufzählung läuft über Typen statt über Multimengen.

**Nachgerechnet** (`straff.py`): Die Relationen der vier Sparblöcke haben 10, 11 oder 14 Gruppen. Beim 84er sind alle drei vom Keimtyp (zwei Kopien desselben Keims auf disjunkten Stellen). Beim 79er aus `…-codex.json` ist die Relation mit zwölf Stellen ein Keim mit drei Zwillingspaaren.

## 6. Zwei Keime teilen keine Gruppe

**Nachgerechnet** (`keimpaare.py`). T₁ habe die Rahmen des Keims, T₂ die eines seiner 168 Bilder. Eine verschmolzene Stelle ist ein Paar (Rahmen, Muster) mit Muster A (nur in T₁), B (nur in T₂), C (in beiden). Für jede Belegung der gemeinsamen Rahmen muss T₃ = T₁ + T₂ (G) und (L) erfüllen und mindestens zehn Gruppen haben. Das lässt 473 978 Lagen. Der Gruppenrang ist 18 − c₁₂ mit c₁₂ ∈ {0, 1}. In allen 456 Lagen mit c₁₂ = 1 sind im universellen rechten Raum die Klassen der verschmolzenen Stellen abhängig modulo der Endpunkttensoren. Das vererbt sich auf jeden Quotienten und widerspricht (T2).

**Hergeleitet (Aussage F).** Ist b = 2 und sind zwei der drei Relationen vom Keimtyp, so ist ρ(Λ) = 18, und nach (S) mit λ = 2 hat ihre Vereinigung mindestens 17 Stellen. Dann ist |Ω| ≥ 17 und m ≥ 16. Die beiden 79er realisieren die Gleichheit.

**Hergeleitet (Aussage G).** Es sei m ≤ 15, also |Ω| ≤ 16.
- Alle Relationen haben mindestens neun Stellen. Ein binärer Code der Länge ≤ 16 mit Mindestgewicht 9 hat höchstens Dimension 2 (Griesmer: 9 + 5 + 3 = 17). Mit b ≥ 2 + 2l folgt b = 2, l = 0. Alle drei Relationen sind minimal.
- Höchstens eine ist ein Keim (F). Die beiden anderen haben mindestens zehn Stellen.
- Jede Stelle liegt in genau zwei der drei Relationen: 2|Ω| ≥ 9 + 10 + 10 = 29, also |Ω| ≥ 15 und **m ≥ 14**.

Für m = 14 bleiben die Gewichte (9, 10, 11) und (10, 10, 10), für m = 15 dazu (9, 10, 13), (9, 11, 12), (10, 10, 12), (10, 11, 11), jeweils mit höchstens einem Keim. Die Relationen mit zehn Stellen sind dann zwillingsfrei und von einem der beiden Zehner-Typen aus §5.2.

## 7. Vermutungen

**(V-ρ) Vermutet:** ρ(Λ′) ≥ 9 dim Λ′ für jeden Relationenraum eines straffen, punktdirekten binären Verfahrens. Nach §4 folgt daraus m ≥ 16k + 17l in dieser Klasse, für jedes k. Belege: §5 (Dimension 1), §6 (zwei Keime), die vier Sparblöcke. Dagegen spricht nichts, was ich kenne; die erfolglosen Nahtsuchen des Bestands (kein 153er, übernommen: `stand.yml`, `n3231-f2-nahthebung`) passen dazu. Eine Kette von 2k Keimen, in der aufeinanderfolgende eine Stelle teilen, hätte 16k + 1 Stellen, also m = 15k + 1, aber einen rechten Raum der Dimension höchstens 14k + 2. Für k ≥ 2 ist das zu klein; dann ist l > 0, und es braucht weitere Relationen. Die Kette scheitert an der Bilanz, nicht an der Trägergröße.

**(V-h) Vermutet:** h\* ≥ 2k für jedes binäre Verfahren. Belege: (5) im straffen, punktdirekten Fall; alle Blöcke der Tabelle in meinem früheren Bericht §5 (auch die rationalen). Folgen, falls es gilt: m ≥ 10k über F₂ (Steigung 49/10), und bei k = 1 entfielen die sechs positiven Profile mit h\* ≤ 1: E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10. Dagegen spricht: Mein Beweis von (5) braucht, dass die Transporter farbunabhängig sind und dass es Relationen mit Träger in Ω gibt. Beides kenne ich nur im straffen Fall. Der naheliegende allgemeine Weg (W′ gegen die Koszul-Syzygien paaren) trägt nicht (§8.3).

## 8. Wo es genau hängt

### 8.1 Paare mit höchstens einem Keim

Für m = 14, 15 fehlt in meiner Kette der Gruppenrang von Paaren, in denen höchstens eine Relation ein Keim ist. Nötig wäre die Liste der Typen mit zwölf bis vierzehn Gruppen und für jedes Typenpaar die Aufzählung wie in §6. Das ist endlich und von derselben Art, aber größer: Die Rahmenmengen haben bis zu 20 Rahmen. Ich habe es nicht gerechnet. Der Bestand schließt den Zweirelationenfall bei 14 und 15 auf anderem Weg aus (übernommen: `char2-allgemein/chatgpt-typ-3000.md` §3, Kapazitätstest).

### 8.2 Fehlende Punktdirektheit

Bei e_tot = 1 gibt die Zählung nur b ≥ 1. A liefert zwar zwei gewichtete Vektoren, der zweite hat aber einen affinen Defekt (2). Seine Paarung mit dem Koszul-Code ist nicht null: Für G ∈ 𝒢 ist G auf der Tensorrelation w_P = x(P) + x₀ entweder null oder „P ↦ P“ (hergeleitet: eine lineare Abbildung L und ein Vektor c mit L(P) + c ∈ {0, P} für alle P erzwingen c = 0 und L ∈ {0, id}), und die Paarung ist λ·μ(G)·v₀ mit einem Funktional μ auf 𝒢. Man verliert also höchstens einen Transporter, gewinnt aber nur h\* ≥ 1. Das ist die Lage des offenen Einrelationenrests 15.1.

### 8.3 Nicht straffe Verfahren

Hier fehlt fast alles:
- V ist kein Produkt, D_φ hängt von der Farbe ab, und ich weiß nicht, ob die Transporter farbunabhängig sind. Das Transporterbündel über der Farbgeraden kann getwistet sein.
- Es gibt nur A und B. Für die gewichteten Relationen habe ich weder (G) noch (L) noch (S). Lemma S gibt ohne Produktgestalt nur „Rang der Pfadvektoren mit rechtem Bild in U′ ≤ 2j′ − 1 + κ“, das ist um den Faktor zwei schwächer.
- Schlupf geht in die Bilanz mit beiden Vorzeichen ein. Mit |Ω| = m + k + σ/2 wird sie zu ρ ≤ m + 2k + σ + l. Zugleich wächst die Zahl der Relationen um σ₂ + σ₃, solange die Farbspanne der Ω-Endpunkte direkt bleiben. Mit einem Neunerpreis gäbe das m ≥ 16k + 8(σ₂ + σ₃) − σ₁ + …; der Schlupf σ₁ (abhängige Klassen) schadet.
- Die Paarung von W′ mit den Koszul-Syzygien ist ⟨[u]_×G, N(θ̃q(c))⟩ = u·Σ_Ω θ̃_t q(c_t) g_t n_t. Sie verschwindet für quadratische q nicht, schon am Keim nicht. Nur das kubische Vielfache θ̃c₁c₂c₃ paart zu null, und das ist im Allgemeinen keine Verfahrensrelation.

Alle bekannten binären Verfahren sind straff. Für die positiven Profile gibt es kein Beispiel, an dem man eine Struktur ablesen könnte.

### 8.4 k ≥ 2

Schon im straffen Fall braucht m ≥ 16k den Gruppenrang ganzer Räume (V-ρ), nicht nur von Paaren, und Lemma S braucht dann die Ersparnisse kleinerer Breiten. Aus den Trägergrößen allein folgte nur m ≥ 15k + 1. Ob m ≥ 16k für k ≥ 2 gilt, lasse ich offen; der erste Schritt (k = 1) ist die sichere Hälfte der Frage.

## 9. Was die Teilsätze ersetzen

| Teilsatz | ersetzt | ersetzt nicht |
|---|---|---|
| G (m ≤ 13, straff, punktdirekt) | die Relationsaufzählung bis acht Stellen mit (S) für alle Teilmengen (`relationen.py`), die Induktion über die 50, 55 und 60 in diesem Zweig; im Lean-Plan die straffen Zweige von A₁₁, A₁₂, A₁₃, 13.2, soweit punktdirekt | A₁₀ steht schon in Lean; die Ausnahmefälle mit e_c ≥ 1; alles ab 14 |
| G mit §8.1 (nicht gerechnet) | den Zweirelationenfall bei 14 und 15 (14.1, 14.2, 15.1, 15.2, je der punktdirekte Teil) | den Einrelationenfall (15.1 offen) |
| C (h\* ≥ b) | nichts unmittelbar; gibt aber in jedem straffen Profil b ≤ h\* = m − 8 − 3(d + e) | – |
| (V-h), falls es sich zeigen lässt | E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10 | 13.3, 14.3, 15.3 und alle straffen Profile |

Die 18 Restprofile der Architektur (`char2-allgemein/chatgpt-f2-architektur.md` §1.1) bleiben also bis auf Zweige der straffen stehen. Der Gewinn dieses Berichts ist eine Erklärung der 16 und eine kürzere Form des straffen Arguments, kein Ersatz der Fallanalysen.

## 10. Lean-Tauglichkeit

**Größe der endlichen Prüfungen.**
- §5 (`atome.py`): 3 × 2450 Punkttripel mit höchstens 2¹² Rahmenmengen, je ein Gruppen- und Geradentest; das Ergebnis sind sechs Typen. In Lean ist das eine Aussage über Teilmengen von 42 Rahmen und per `decide` in Stücken oder mit einem Zertifikat je Punkttripel machbar. Für 3 + 3 + 3 gibt es einen kurzen Handbeweis über die Vielfachheiten der Punkte (jeder der sieben Punkte trägt mindestens eine Farbe, also Verteilung 1,1,1,1,1,2,2 oder 1,…,1,3); ich habe ihn nur für zwei der Unterfälle ausgeschrieben und stütze mich auf das Programm.
- §6 (`keimpaare.py`): 168 Bilder, zusammen 473 978 Lagen nach dem billigen Filter, davon 456 mit einem Rangtest an höchstens 19 Stellen (Vektoren der Länge ≤ 57). Für die 456 genügt je ein Zertifikat (eine Stellenmenge, deren Klassensumme im Endpunktspann liegt). Die Vollständigkeit der Aufzählung ist der teurere Teil; mit dem Stabilisator des Keims (sechs Elemente) sinkt sie auf etwa ein Sechstel.
- Laufzeit aller Programme: etwa 40 Sekunden, fast alles in `keimpaare.py` (Python).

**Passende Bausteine aus `erkundung/char2-allgemein/lean/`** (nur Namen gelesen, nichts gebaut):
- `paket-lemma-f` (`BinaryLemmaF`, `BinaryFrameBridge`): s = 0 und die Rahmenbrücke.
- `paket-rahmenbruecke` (`RBCount`, `RBBridge`): g = d = 0 ⇒ straff.
- `paket-k5-k7/K5Restrict.lean`: `lemmaS`, `s1_of_tight`; `K7Lines.lean`: `six_le_lines` ist (L).
- `paket-k6-k7`: `K6Direct` (Punktdirektheit bei m = 10), `K7Rel.two_le_finrank_ker_psi` (b ≥ 2), `ten_two_relations`.
- `paket-a10/A10Fano.lean`: Fano-Zählungen (`lines_through_le`, `rainbow_le`).
- `paket-m19/BinaryNormalSyzygy.lean`, `BinaryTightData.lean`: Normalen-Syzygien und straffe Daten; dort dürfte der Koszul-Code am nächsten liegen.

**Was neu zu schreiben wäre:** die Gruppengleichungen und der Gruppenrang als Definition, (S) in der Fassung für verschmolzene Stellen mit κ, die Identität (4) (zehn Zeilen lineare Algebra über Bilinearformen in Charakteristik 2) und die beiden Aufzählungen. A und B sind reine Dimensionsargumente; A braucht den zweiten Rahmen, den es in Lean noch nicht gibt, B nur Brent und Rang über F₂.

**Einschätzung.** G für m ≤ 13 läge nach dem Maßstab aus `lean-machbarkeit/opus-f2-lean-plan.md` bei wenigen Sitzungen über den vorhandenen Paketen für m = 10, spart aber gegenüber dem Plan nur die straffen Zweige. Für den Eintrag 50 bis 75 ändert das die Größenordnung nicht.

## 11. Programme

Ordner `fable-sechzehner-satz/`, Python 3, nur `zweiter_rahmen.py` braucht numpy. `run.sh` lässt alles laufen und vergleicht mit `referenz.txt` (Rückgabecode 0, auch mit `PYTHONSAFEPATH=1`). Ein Rechenblock, etwa 40 Sekunden.

| Programm | Inhalt |
|---|---|
| `gf2.py`, `relation.py` | lineare Algebra über F₂, Einlesen, Gruppen, Gruppenrang, (S), universeller rechter Raum |
| `atome.py` | §5.2: Typen mit neun, zehn und elf Gruppen |
| `keimpaare.py` | §6: Paare vom Keimtyp |
| `straff.py` | §§3–5: straffe Daten, Syzygien, Transporter, Koszul-Code, Λ, Gruppenrang, Typen der Relationen |
| `flaggen.py` | §2.3: Flaggenlemma |
| `zweiter_rahmen.py` | §2.1: W′ über GF(2¹⁶) und die Gewichte auf Ω |

Grenzen: Die Kontrollen in `straff.py`, `flaggen.py` und `zweiter_rahmen.py` laufen nur an straffen Verfahren, weil es keine anderen binären gibt. Die Aussagen A und B für nicht straffe Verfahren sind hergeleitet, aber an keinem Beispiel nachgerechnet. Die Aufzählungen in §§5–6 setzen (G), (L) und (S) voraus, also Straffheit und Punktdirektheit. Gescheiterte Wege stehen in `versuche/V-SZ-sechzehner-satz.md`.
