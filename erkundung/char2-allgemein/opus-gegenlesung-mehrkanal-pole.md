Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots Mehrkanal- und Polberichten

Auftrag: [auftrag-opus-gegenlesung-mehrkanal-pole.md](auftrag-opus-gegenlesung-mehrkanal-pole.md). Claude Code (Opus 5.5), 27.12.2026. Lesestand: `main` bei `0c3011f`.

Gelesene Berichte:

- `chatgpt-defektquotient-mehrkanal.md`, SHA-256 `a9957166d166a5c23b158eaceda4eadd7bb24f8b89df26982de2ec615f9a9f8a`, dazu der Prüferordner `chatgpt-defektquotient-mehrkanal/`. Kurzname im Folgenden: **MK**.
- `chatgpt-f2-transporterbuedel-pole.md`, SHA-256 `192535ad29fab8dce2f82716db5d8a172ad0dcf74532f28322e197fcfae0a3af`, dazu der Prüferordner `chatgpt-f2-transporterbuedel-pole/`. Kurzname: **PO**.

Zusätzlich gelesen: `opus-gegenlesung-rohrelationssatz.md` (eigene Vorlesung zu Satz Z, A, G, E), `chatgpt-m15-theta-drei.md` §§2–3 (Stelle (4)), der Kopf von `opus-14-3-h6-rest.md` (für Teil 2). Nicht gelesen: `chatgpt-m15-r3h.md` §5.1, `chatgpt-m15-theta.md`, `chatgpt-bueschel-14-7.md`. Was daran hängt, ist unten als übernommen markiert. `STATUS.md` und `LOG.md` habe ich nicht gelesen, der Auftrag braucht sie nicht.

**Kennzeichnung:** *hergeleitet* heißt: hier Schritt für Schritt nachvollzogen oder neu begründet. *Nachgerechnet* heißt: durch einen eigenen Lauf in dieser Sitzung bestätigt. *Übernommen* heißt: aus Dots Bericht oder einem Vorbericht, hier nicht neu begründet. Keine Subagenten, keine Fremdmodelle, kein Lean. Geändert wurde nur diese Datei.

## Tafel

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | MK §1: (L+), Satz A+, Satz G+, 3s-Ebenentest, Satz Kε, Blockanschluss | **trägt mit Präzisierung** (Blockanschluss Σ dim W_p ≤ ε und die Gleichsetzung von s_Y mit dem Kanalrang von Σ W_p sind Eingänge) |
| (b) | MK §2: (H+), (Y+), Tafel §2.2, Kurvenregister §2.3 | **trägt mit Präzisierung** (Gradschranke der Ergänzungszeile nur skizziert; Normalform folgt allgemein aus Kronecker) |
| (c) | MK §3: Satz P, Vollpunktpreis, 175 Muster; Satz P bei theta-drei (4) | **trägt**. Satz P greift bei (4) tatsächlich nicht; Grund und Ersatzbedingung unten |
| (d) | PO §1: Satz B, Satz Pol, Satz 9 | **trägt mit Präzisierung** (Satz B: Rangbedingung nach Konstantenerweiterung begründen; Satz 9 prüft nur die Zielrichtungen auf ker y, das genügt) |
| (e) | PO §2: Satz S, Satz F, Anwendung auf h = 7, 8 | **trägt** unter den übernommenen Eingängen (Normalform R3h §5.1, j-Schranken, m′ ∈ {14, 15}) |
| (f) | PO §§3–5: Ein-Defekt-Satz, Zweiermatrixebene, Polpreis für Matrixebenen, Diagonalrest, Einpunktfall | **trägt mit Präzisierung** (Übersetzung Syzygie → Abbildung in §3.3 und Gradbudget in §3.4 nur skizziert; Deszendenzschritt in §5 setzt eine binäre Form voraus, die nicht gezeigt wird) |
| (g) | Kodierung, Stichprobe | **trägt**. Beide Prüferläufe stimmen byteweise mit den Referenzen überein; acht Teilaussagen unabhängig nachgebaut |

Ich habe keine Lücke gefunden, die einen behaupteten Ausschluss kippt. Die Präzisierungen betreffen Eingänge, die als solche gekennzeichnet werden sollten, und zwei nur skizzierte Übergänge.

**Was die Folgerung im Auftrag trägt.** Bei Nr. 14, 20 und 23 fallen alle h = 8 sowie alle h = 7 mit j(ℒ) = 3. Das hängt an diesen Bausteinen:

1. (H+) (hergeleitet in (b), mit den übernommenen Syzygienschranken j(ℒ) ≤ 3 aus theta-drei §1.2);
2. der Normalform ℒ = FQ_R ⊕ h₀P₁ aus R3h §5.1 (übernommen, hier nicht gelesen);
3. Satz B und dem Polsatz (hergeleitet);
4. Satz 9 bei m′ = 15 (hergeleitet und nachgerechnet) und dem Register `bundle14` bei m′ = 14 (nur reproduziert).

Satz S und Satz F werden für diese Folgerung nicht gebraucht.

---

## Teil 1: Urteil

### (a) MK §1: trägt mit Präzisierung

**(L+), hergeleitet.** Für einen Y-Faktor am Punkt p mit rechtem Paar (x, y) lautet der H-Filter p × G(x + z y) = 0 für alle G ∈ H(z), identisch in z. Modulo ⟨p⟩ heißt das: x̄ + z ȳ ∈ (A/⟨p⟩) ⊗ N(z). Für jede Linearform φ auf A/⟨p⟩ ist (φ⊗id)(x̄ + zȳ) = a + zb mit binären a, b und a + zb ∈ N(z), also (a, b) ∈ C. Deshalb gilt x̄ = Σ v̄_i ⊗ a_i und ȳ = Σ v̄_i ⊗ b_i mit **derselben** Liste v_i. Die Injektivität beider Projektionen C → V folgt, weil N keine konstante Richtung enthält. Die Abschätzung s ≤ dim_F N folgt aus einem Minor bei v = 0. Beides ist richtig.

**Satz A+, hergeleitet.** (A0+) ist dieselbe Rechnung wie (A0)/(A1) im Rohrelationssatz. Zur Balance: Liegt eine Familie in ker M₀, so ist Σ_p p⊗x_p symmetrisch. Der Anteil Σ p⊗p⊗α_p ist in den ersten beiden Faktoren symmetrisch, welches Label man auch abliest. Weil die a_i unabhängig sind, darf man die a_i-Koordinate einzeln ablesen. Daraus folgt Σ_p p × v_{p,i} = 0 für jedes i, und für ker M₁ folgt dasselbe über die b_i. Damit gibt es den affinen Ansatz z_{p,i} = M_i p + b_i^out (Hammingcode, je Kanal zwölf Variablen). Umkehrung und Wohldefiniertheit gehen wie bei A: Eine andere Darstellung ändert M_i nur um ein Skalar, und das fällt in Q_sym. **Trägt.**

**Satz G+, hergeleitet.** Aus F₁ = 0, F₀ = q, F₀′ = 0 und F₁′ = q folgt J₁b = 0, J₀b′ = 0 und J₀b = J₁b′. In Charakteristik zwei heißt das (J₀ + vJ₁)(b′ + vb) = 0, und aus der Injektivität folgt b = b′ = 0. Liegen alle w_{p,i} (alle Kanäle, ein gemeinsames n) in ⟨n⟩, so ist jeder nichtnullige Kanal an genau zwei Punkten von n^⊥ besetzt. Dann ist sein konstanter Teil die Summe dieser beiden Punkte, also b_i^out ≠ 0. Widerspruch. Der Ebenenfall M_i = λ_i·id + n⊗f_i folgt kanalweise wie in Satz E. Die 3s-Reduktion trägt. Dot behauptet ausdrücklich keine pauschale Nullheit. Das Gegenmodell (B* = 28, Zusatz eins) steht in `ref/price.txt` („plane B>=25 not width-free 28 1“) und wurde reproduziert.

**Satz Kε, hergeleitet.**

- F₀ und F₁ hängen nur von der w-Familie ab, weil ein Vertreterwechsel in Q_sym verschwindet.
- Ein positiver Zusatz braucht eine Familie f mit F₁(f) = 0 und F₀(f) = q ≠ 0 und eine Familie f′ mit F₀(f′) = 0 und F₁(f′) = q. Hätten f und f′ dieselbe w-Familie, so wäre q = F₀(f) = F₀(f′) = 0. Also sind es zwei verschiedene nichtnullige binäre w-Familien, und sie sind unabhängig. Daraus folgt dim ℬ ≥ 2.
- Für b ≤ 2 gilt dim ℬ ≤ 1.
- Bei b = 3 und dim ℬ = 2 gilt dim Σ W_p = 1. Dann sitzen drei Punkte mit W_p = ⟨w⟩. Wegen w ∈ p^⊥ ⊗ F₂^s für drei Punkte liegen diese auf einer Geraden n^⊥, und w = n⊗c.

Alles richtig.

**Präzisierung 1 (Eingang).** Der Blockanschluss Σ dim W_p ≤ T_b + S_b = ε hängt an der Blockstruktur aus der Paarzahl und aus theta (gerader Dreier ρ₀ + zρ₁ + (1+z)ρ₂ = 0). Den Schritt „Injektivität beider Projektionen C → V erzwingt dieselbe w-Familie an allen drei Stellen“ habe ich nachvollzogen. Die Blockbegriffe selbst sind **übernommen**. Er sollte in der Tafel als Eingang stehen, wie (4).

**Präzisierung 2 (Eingang).** In §2.2 wird Kε bei Nr. 14 über „s_Y ≥ 2“ angewandt. Dafür braucht man, dass s_Y (Zeilenrang von W(V_H)|_Y) höchstens der Kanalrang von Σ W_p ist. Dot sagt das in §2.1 in einem Satz („s_Y genau der binäre Spannrang der tatsächlich verwendeten Kanal-Koordinaten“). Es ist plausibel, weil die Y-Zeilen von W gerade die w-Werte der Zusatzblöcke sind. Es ist aber nicht als Lemma ausgeführt und hängt an derselben Blockstruktur. Ich führe es als **übernommen**.

### (b) MK §2: trägt mit Präzisierung

**(H+), hergeleitet unter übernommenen Syzygieneingängen.**

- Für G ∈ H(v) gilt W_G(v) = (v×v)·T = 0. Der Kern der Auswertung G ↦ W_G(v) ist nach Definition H(v), also hat W(V_H)(v) den Rang r = h − 5.
- Der Urbildraum von P₁(z)K₁ ist binär und enthält H(v), also enthält er V_H.
- Die Auswertung von P₁(z)K₁ bei z = v liegt im Spann der T(v), T ∈ K₁. Deren Rang ist höchstens j(ℒ), der Y-null-Teil höchstens j(U). Diese beiden Schranken sind **übernommen** aus theta-drei §§1–2.

Daraus folgen r ≤ j(ℒ) und r − s_Y ≤ j(U). (Y+) mit s_Y ≤ 2ε folgt, weil jede Blockmarkierung in p^⊥ liegt, also höchstens zwei äußere Koordinaten hat (unter Präzisierung 2 aus (a)).

**Tafel §2.2, hergeleitet (Arithmetik):**

- Nr. 23: r = h − 5 ≤ 3 streicht h = 9. Bei h = 8 erzwingen r − s_Y ≤ 1 und s_Y ≤ min(r, 2ε) = 2 genau s_Y = 2. Bei h = 7 gilt s_Y ∈ {1, 2}.
- Nr. 14 und 20: Wegen j(U) = 0 gilt s_Y = r, also 3 bei h = 8 und 2 bei h = 7.

Alle Einträge stimmen.

**Normalform als disjunkte Ketten, hergeleitet und allgemeiner als im Bericht.** Dot rechnet t ≤ 3 direkt. Die Aussage gilt für jedes t nach Kronecker. Ein t×h-Büschel A + zB von vollem Zeilenrang ohne konstanten Vektor im rationalen Zeilenspann hat keinen regulären Teil: Ein regulärer Block der Größe k hat als rationalen Zeilenspann den ganzen Raum seiner k Spalten, und der enthält Konstanten. Es hat auch keine L^T-Blöcke, weil deren Zeilen abhängig sind. Also bleiben nur L_ε-Blöcke, also Ketten e₁ + ze₂, …, e_ε + ze_{ε+1}, und Nullspalten. Minimalindizes sind körperunabhängig, die Zerlegung gilt also über F₂.

**Nachgerechnet** (`kurven.py`, unabhängig von `curves.py`):

| t | rohe Graphen | davon mit konstantem Vektor | Bahngrößen der übrigen |
|---:|---:|---:|---|
| 1 | 2 | 1 | 1 |
| 2 | 16 | 9 | 1, 6 |
| 3 | 512 | 301 | 1, 42, 168 |

Das stimmt genau mit §2.3 überein. Die Graphenzahl hat auch eine geschlossene Form (hergeleitet): Σ_k [t über k]₂ · (2^t − 1)(2^t − 2)⋯(2^t − 2^{k−1}), also 2, 16 und 512.

**Präzisierung (Vollständigkeit).** Das Register ist vollständig, sofern N(v) von den s_Y linearen Y-Zeilen und, bei r = s_Y + 1, **einer** Zeile vom Grad ≤ 2 erzeugt wird. Die Gradschranke ≤ 2 kommt aus dim K₀ ≤ j(U) ≤ 1 und der Präsentation „eine Quadrikzeile und dim K₁ − 2 Linearzeilen“ (§2.1, letzter Absatz). Diese Präsentation ist nur skizziert. Der Schluss ist plausibel: Bei k₀ = 1 liegt der Kern von T(v) in (v×z)K₀, und die Ergänzung von K₁ durch z₀k, z₁k erzeugt genau eine Quadrik. Für einen späteren Prüfer sollte er aber ausgeschrieben werden.

**Nicht nachgerechnet:** die Verdichtung in `compress.py` (55 → 53 Vertreter), die Gruppenwirkung z ↔ 1/z, z ↦ z+1 und der u=1-Test bei Nr. 14. Diese Zahlen sind nur durch den reproduzierten Lauf belegt. Durch PO sind die h=8-Einträge (32 bei Nr. 23, 2 und 3 bei Nr. 14 und 20) ohnehin überholt.

### (c) MK §3: trägt; zur Frage nach (4)

**Satz P, hergeleitet.** Ich habe den Beweis vollständig nachvollzogen.

1. *Gemeinsame Labels projizieren injektiv:* Aus λ ∈ ⋂L_p ∩ K folgt A⊗λ ⊆ X′ ∩ (A⊗K) = Fk, ein Widerspruch.
2. *Surjektivität:* Die Liftsumme längs einer Fano-Geraden liegt in Fk. Ist sie nicht null, so liegt das äußere Bild von k in der Ebene der Geraden. Ein zweidimensionales Bild oder eine nichtbinäre Gerade liegt in höchstens einer binären Ebene: Zwei binäre Ebenen schneiden sich in einer binären Geraden.
3. Die übrigen sechs Geradenrelationen spannen den vierdimensionalen Relationsraum der sieben Punkte. Die sieben Gewichte-drei-Wörter des Hammingcodes haben einen dreidimensionalen Relationsraum, der jedes Wort trifft. Also definieren die Lifte eine lineare Abbildung φ: A → A⊗V mit φ(p) ∈ p⊗V. Auswertung an e_i und e_i + e_j gibt φ(a) = a⊗η.
4. *Binärer Fall ⟨p₀⟩:* Die vier Geraden ohne p₀ haben Rang drei (jeder der sechs Punkte liegt auf genau zwei von ihnen). φ(p₀) unterscheidet sich von x_{p₀} um ein Vielfaches von k = p₀⊗κ, ist also selbst ein reiner Lift.
5. *Dimensionsgleichung:* L_p ∩ K ≠ 0 heißt k = p⊗η. Das geht an höchstens einem Punkt, und dort ist die Dimension eins.

**Trägt.** Dot hat das in `capacity.py` an 363 Projektionen geprüft; der Lauf ist reproduziert.

**Vollpunkttafel §3.2, nachgerechnet** (`vollpunkt.py`, unabhängig von `capacity.py`). Modell: X″ = {x ∈ A⊗F₂⁵ : x₀₀ + x₁₁ + x₂₂ = 0}, volle Faser L_p = {η : Σ_{i<3} p_iη_i = 0}. Für jede Vollpunktmenge S habe ich drei Größen bestimmt: den maximalen Transporterraum, die maximalen reinen Fasern an den fehlenden Punkten und i.

| S | Dimension über H | Fasern an den fehlenden Punkten | i |
|---|---:|---|---:|
| 7 | 0 | – | 2 |
| 6 | 1 | 2 | 2 |
| 5 | 3 | 2, 2 | 2 |
| 4, Komplement kollinear | 5 | 2, 2, 2 | 2 |
| 4, Komplement nicht kollinear | 8 | 0, 0, 0 | 0 |

Jede Zeile stimmt mit Dots Tafel überein, und zwar für jede der 1 + 7 + 21 + 7 + 28 Mengen einzeln.

**Fünferverschärfung, nachgerechnet** (`fuenf.py`). Für alle 21 Fünfermengen und alle sieben Zwischenräume H ⊂ V′ ⊂ V(S) mit dim V′/H = 2 haben die beiden fehlenden Fasern die Dimensionen (2, 2) (189 Fälle mit Basisdoppelzählung) oder (2, 3) (252 Fälle). Es gilt stets i = 2. Bei h′ = 7 hat also mindestens ein fehlender Punkt l_p ≤ 2, bei h′ = 8 beide, und B″ ≤ 23. Das ist genau Dots Behauptung.

**175 Muster, hergeleitet (Arithmetik).**

- Drei Vollpunkte, alle anderen l_p = 3, i = 0: C(7,3) = 35 Muster.
- Vier Vollpunkte mit nicht kollinearem Komplement (28 Mengen): l_p = (3,3,2) in drei Anordnungen bei i = 0, dazu (3,3,3) bei i = 0 und bei i = 1. Das sind 28·5 = 140 Muster.

Zusammen 175. Die Ausschlüsse von ≤ 2, 5 und ≥ 6 Vollpunkten und von kollinearem Komplement folgen aus der Tafel (Σ l_p ≤ 23 bzw. i ≥ 2). Die Schwellenrechnungen in `capacity.txt` (1932 und 1890 bei 22) habe ich nur reproduziert.

**Anschluss an die drei Zeilen (§3.2 Ende).** Der m′=15-Absatz (Rang eins der Auswertung bei h = 8, maximale V′-Fasern) ist richtig, aber durch PO überholt: h = 8 fällt dort ohne Tafel.

**Zur Frage: Gilt Satz P wirklich nicht für die Projektion in theta-drei (4)? Ja, er gilt dort nicht.** Begründung (hergeleitet):

1. In (4) wird nicht ein Teilraum X′ ⊆ A⊗V labelweise projiziert. Projiziert wird der ursprüngliche Rechtsraum X (Dimension 15) längs der binären Kernlinie ⟨κ⟩ des Zeilenoperators E: X → A⊗V*. Die Projektion A⊗X → A⊗X′ hat den Kern **A⊗κ**. Er ist dreidimensional, nicht Fk.
2. Jede Abbildung der Hülle tötet κ, denn E(κ) = 0. Daher liegt κ in **jeder** vollen reinen Faser von X, und p⊗κ ist an allen sieben Punkten eine reine Richtung. Die Voraussetzung von Satz P, dass höchstens ein Punktträger den Kern enthält, ist also verletzt.
3. Der Schritt, der bricht, ist „jede Liftrelation einer Fano-Geraden ist ein Vielfaches des einen k“. Hier ist sie ein Element a_ℓ⊗κ von A⊗κ. Verschiedene Geraden können verschiedene a_ℓ in ihrer eigenen Ebene tragen, ohne Widerspruch.
4. Im linearen Modell wird die Schranke scharf: Liegt κ in allen vollen Fasern, so enthält der volle reine Spann ganz A⊗κ, und der Verlust ist 3. Ob die B tatsächlichen τ-Richtungen so viel von A⊗κ treffen, entscheidet erst ein Zusatzeingang. Das ist die Rolle von IH₁₅/Lemma S (f₁ ≤ 1) in theta-drei §3.

Dots Satz „dort ist uns keine volle Labelkarte vor der Projektion gegeben“ trifft den Kern. Eine Bedingung, unter der Satz P doch greift, steht in Teil 2, Punkt 1.

### (d) PO §1: trägt mit Präzisierung

**Satz B, hergeleitet.** Für unabhängige y, y′ gilt C⊗y ∩ C′⊗y′ = 0. Die Summe hat also Dimension 2r und besteht aus Abbildungen vom Rang ≤ 2. Ihr Schnitt mit H(v) hat Dimension ≥ r > 0. Mit zwei unabhängigen Transzendenten v, w folgt y(v) ∥ y(w). Die Koordinatenverhältnisse liegen in F₂(v) ∩ F₂(w) = F₂. Danach ist {G ∈ V : G = c⊗y} binär, hat Dimension r (sonst trifft es H) und ist gleich C⊗y.

**Präzisierung.** Der Satz „Dieser Einwand gilt nach Erweiterung der Konstanten“ braucht einen Halbsatz. Die Voraussetzung „keine Abbildung vom Rang ≤ 2 in H(v)“ steht über F₂(v), angewandt wird sie über F₂(v, w). Das ist zulässig. Ein F₂(v,w)-Punkt der abgeschlossenen Rang-≤2-Varietät in P(H) lässt sich nach Klärung der Nenner bei unendlich vielen Werten w = c ∈ F₂(v) spezialisieren, ohne zu verschwinden. Das gibt einen F₂(v)-Punkt. Die Rangbedingung selbst kommt aus der einzigen Relation vom Rang drei. Eine Abbildung G ∈ H vom Rang ≤ 2 hätte eine Linearform a mit a∘G = 0, und a⊗G wäre eine Zeilenrelation vom Rang eins. Das ist im Bericht richtig gesagt.

**R3h-Anschluss.** Die Form W_G(v)_t = (ρ_t(v)·y(v))(ℓ_t(v) × c_G(v)) folgt aus der Normalform ℒ = FQ_R ⊕ h₀P₁ (R3h §5.1, **übernommen**). Daraus folgen G − c_G⊗y ∈ H(v) und (B1) (hergeleitet).

**Satz Pol, hergeleitet.** Ich habe jeden Teilschritt nachgerechnet.

- *Brent-Eingang:* Die Kontraktion mit y ∈ X* macht aus ⟨3,2,m⟩ den Tensor ⟨3,2,1⟩. Er ist im linken Faktor konzise, die y-aktiven linken Faktoren spannen also A⊗F². Kontrahiert man zusätzlich den rechten Faktor an v₀ und den linken an einer komplementären Farbe w, bleibt φ(v₀)·id_A. Also spannen die ℓ_t(w) mit r_t(v₀) ≠ 0 ganz A.
- *Kein nichtbinärer Pol:* Ein führender Polkoeffizient π mit ℓ_t(v₀) × π r_t(v₀) = 0 und r_t(v₀) ≠ 0 erzwingt π ∥ ℓ_t(v₀) bei allen aktiven Faktoren. Für Y teilt man κ_t vorher heraus, das ist als Polynomidentität zulässig. Daraus folgt: entweder ein gemeinsamer binärer Ebenenträger aller aktiven Ω, oder ein gemeinsamer Punkt aller aktiven Y. Beides widerspricht dem Brent-Eingang.
- *Keine Polordnung ≥ 2:* Ich habe die Ordnung −d+1 ausgeschrieben. Mit ℓ(v₀+tw) = ℓ(v₀) + tℓ(w) und ℓ(v₀) = p ergibt sich p × (c_{−d+1} + ℓ(w)) = 0. Der Term G⁰ρ trägt dort nicht bei, weil −d + 1 ≤ −1. Also gilt ℓ_t(w) ≡ c_{−d+1} mod p für alle diese Ω, und aktive Y liefern ℓ(w) ∈ ⟨p⟩. Die ℓ_t(w) spannen höchstens ⟨p, c_{−d+1}⟩. Widerspruch.
- *Höchstens zwei Pole:* Jede binäre Linearform r ≠ 0 verschwindet an genau einer der drei binären Farben. Liegen p₀, p₁, p_∞ in einer Ebene, so liegt jedes aktive ℓ ganz darin, und die linken Faktoren spannen höchstens vier Dimensionen. Sind sie unabhängig, gibt es kein aktives Y, und (ℓ, r) ist durch die Nullfarbe eindeutig, über F₂ ohne Skalarwahl. Höchstens drei Produkte, also ein linker Spann ≤ 3 < 6.
- *r ≤ 2:* V_H ist der Spann der Partialbruchkoeffizienten (die Funktionen 1, 1/v, 1/(v+1), v sind unabhängig). Der Teil aus den Residuen hat Dimension ≤ Zahl der Pole, weil jedes Residuum Bildrang ≤ 1 hat.

**Trägt.** Die Grenze zu anderen Körpern ist richtig benannt: „genau eine Abbildung“ ist der einzige F₂-spezifische Schritt. `field_probe` reproduziert die Gegenprobe über F₃ und F₅.

**Lokale Tafel §1.3, nachgerechnet** (`poltab.py`, Brute Force spaltenweise):

- Die homogene Lösung ist genau (aλ, bλ).
- Die zulässigen aktiven Ω-Typen bei f, g ≠ 0 sind genau die 13 Typen (a, q, z), (p, b, 1) und (p, q, 1+z).
- Die Formeln für X₀ und X₁ stimmen für alle 13 Typen und alle (f, g)-Spalten.
- Aktive Y gibt es nur bei p mit r = 1 und bei q mit r = z.

Ebenfalls hergeleitet: Reine Blockrichtungen liegen in ker y, denn y(x)p ∥ p′ und y(x)q ∥ p′ erzwingen y(x) = 0.

**Satz 9, hergeleitet und nachgerechnet.**

- Ĥ hat auf ker y den Zeilenrang 3n − 1. Sonst würde ein gemeinsamer Kernvektor in ker y auch von D = C⊗y getötet.
- Daraus folgen die einzige Relation R vom Rang drei, d = 0, R(p)f = 0 und R(q)g = 0. Der letzte Schritt stimmt, weil R(pf/v + d + qgv) = 0 für alle v gilt.
- Die Projektion auf h₀, h₁, h₂ und s ist surjektiv auf eine Neunerbreite.
- Eine Zerlegung von ⟨3,2,X⟩ ergibt nach surjektiver Projektion der Rechtsfaktoren eine Zerlegung des projizierten Tensors.

`pole9.py` habe ich vollständig gelesen. Es setzt genau die 13 Ω-Typen, die homogenen Ω für alle (a, b), alle reinen Y und die vier aktiven Y-Formen ein. Es prüft, ob τ(A⊗ker y) im Produktspann liegt.

**Präzisierung.** Geprüft werden nur die 24 Zielrichtungen auf ker y, nicht die s-Richtung. Das ist ein schwächerer, aber gültiger notwendiger Test. Alle 16 Modelle verfehlen 2 oder 3 Richtungen (reproduziert). Satz 9 trägt.

### (e) PO §2: trägt

**Satz S, hergeleitet und nachgerechnet.**

- dim S_H = 6n − 3 und B_gen = 7(n−1) − (n−3) = 6n − 4. Q_R annulliert, weil Q_R(p) = R(p) auf binären Punkten.
- *Torsionsfreiheit von P^n/(R, Q_R), hergeleitet auf anderem Weg als im Bericht.* Die Kokernel-Präsentation P² → P^n ist injektiv, die Projektivdimension also ≤ 1. Das Ideal der 2×2-Minoren hat ggT eins (x_ix_j(x_i+x_j)), liegt also in keinem Primideal der Höhe eins. Damit ist der Modul an allen Primidealen der Höhe ≤ 1 frei und hat an allen anderen Tiefe ≥ 1. Das ist S₁, also torsionsfrei. Dots „Nennerkürzung“ kommt zum selben Ergebnis.
- Die Folgerung „Annullator ≤ 2 ⇒ V = H, ≤ 3 ⇒ dim V ≤ n+1“ ist richtig, wenn die Syzygien injektiv in den Quotienten nach FQ_R gehen.

**Nachgerechnet** (`sats.py`, unabhängig): Im Hyperebenenmodell habe ich für **alle** rein erzeugten P₀ = Σ p²⊗L′_p (L′_p ⊆ L_p beliebige Unterräume) die Dimension des vollen Transporterraums V(P₀) bestimmt.

| n | erfasste Konfigurationen | max dim V(P₀) je B |
|---:|---:|---|
| 4 | 15 198 (vollständig für B ≥ 18) | B=17: 7, B=18: 5, B=19: 4, B=20: 4 |
| 5 | 2 779 288 (vollständig für B ≥ 24) | B=22: 9, B=23: 8, B=24: 6, B=25: 5, B=26: 5 |

Bei B ≥ 6n − 5 gilt also V = H, bei B = 6n − 6 gilt dim V ≤ n + 1, und beide Schranken werden angenommen. Darunter versagt der Preis tatsächlich (n = 5: B = 23 lässt dim V = 8 zu). Das passt zur Restliste in PO §7 („m′ = 14 ohne (4): Kapazitäten 22, 23, Satz S allein liefert keinen Widerspruch“).

**Satz F, hergeleitet.** Ich habe die Kette in §2.2 Schritt für Schritt nachvollzogen.

1. B* ≥ 6n−4 und Satz P geben B″ ≥ 6n−5. Mit Satz S folgt V′ = H, die Auswertung V_H/H → A auf k ist also injektiv. Bei h−n ≥ 2 hat sie Rang ≥ 2. Dann liegt k in keinem reinen Punktträger, und es gibt keinen Verlust.
2. Volle Kapazität heißt D = k_U. Die Scherung wirkt nur auf die U-Koordinaten, R bleibt unverändert. Jede U-Koordinate trägt höchstens einen Defekt, weil die Defektfunktionale auf U unabhängig sind.
3. Gewöhnliche Relationen:
   - core: 14 Eingaben, Bild 8, Kern 6. Die sieben Geraden haben genau eine Relation, je sechs davon sind unabhängig.
   - U-Koordinate: Rang 4, auch ohne eine Gerade.
   - Mit fehlendem Punkt: die vier Geraden ohne ihn, Rang 3, je drei davon unabhängig.
4. Bei Auswertungsrang ≥ 2 trägt höchstens eine Gerade eine k-Relation. Also gibt es die Sektion σ.
5. G∘σ erhält die vollen Fasern, nach Satz S ist es aus H. Dann ist G − G∘σ∘π = G(k)⊗y. Das ist genau (B1) mit r = h − n.
6. Satz B, Pol und Satz 9 schließen r ≥ 2 aus.

**Trägt.**

**Anwendung auf h = 7, 8, hergeleitet aus den Bausteinen:**

| Fall | trägt durch | Eingänge |
|---|---|---|
| h = 8, alle drei Zeilen, m′ = 14 und 15 | (H+) erzwingt j(ℒ) = 3 und r = 3; Satz B; Pol (r ≤ 2) | Normalform R3h §5.1, j(ℒ) ≤ 3 |
| h = 7, j(ℒ) = 3, m′ = 15 | Satz B, Pol, Satz 9 | wie oben |
| h = 7, j(ℒ) = 3, m′ = 14 | Satz B, Pol, Register `bundle14` (19 806 generische Wahlen, alle ausgeschlossen) | wie oben; nur B* ≥ 22, kein (4) |
| h = 7, m′ = 15, B* ≥ 26 | Satz F | m′ = 15 ⇒ B* ≥ 25 (theta, übernommen) |
| h ≥ 7, m′ = 14, B* ≥ 24 | Satz S | B* ≥ 24 nur mit (4) |

Satz S und Satz F werden für die Folgerung im Auftrag (h = 8 und h = 7 bei j(ℒ) = 3) nicht gebraucht. Sie streichen zusätzlich Kapazitätsbereiche bei j(ℒ) = 2. Die Tafelzeile in PO („h = 7 bei j(ℒ) = 2: Rang-14 B* ≥ 24 unmöglich, bedingt durch (4); Rang-15 B* ≥ 26 unmöglich“) ist richtig gekennzeichnet.

### (f) PO §§3–5: trägt mit Präzisierung

**§3, Fallunterscheidung nach s_k, hergeleitet.**

- s_k = 0 ist unmöglich.
- s_k = 1: dim V′ = 6. Nach Satz S gilt B″ ≤ 24, nach Satz P B″ ≥ 24. Der Fall ist richtig offen gelassen.
- s_k = 2: kein Verlust, B″ = 25.

**§3.1, hergeleitet.**

- Der Annullator hat in S_H Dimension 27 − 25 = 2, in S′ Dimension 30 − 25 = 5. Die Projektion auf jP₁ ist surjektiv, also gibt es L_i = x_ij + Q_i.
- Die Syzygien gehen injektiv in die drei Koszulsyzygien, also dim V(P) ≤ 8.
- Bei acht heben sich alle drei. Dann gilt L_i = x_iw, und es folgt (B1) mit r = 2. Satz 9 schließt das aus, also V(P) = V_H.
- Die beiden gehobenen Syzygien sind {x × c : c ∈ C}. Mit C = ⟨e₀, e₁⟩ sind das genau die beiden angegebenen Gleichungen; ich habe x × e₀ = (0, x₂, x₁) und x × e₁ = (x₂, 0, x₀) nachgerechnet.
- Sind Q_R und F modulo l rational unabhängig, so werden die Koeffizienten durch l teilbar, und die dritte Syzygie hebt sich. Das gilt, weil P/l ein Integritätsring ist und M′/PQ_R torsionsfrei.

Der Satz „Pol liefert höchstens zwei bewegliche Richtungen“ ist hier überflüssig. dim V_H/H = 2 liegt ohnehin fest.

**§3.2, hergeleitet.**

- D − k_U = 1.
- Fano-Summe einer Quadrik: x_i² ist an vier Punkten eins, x_ix_j an zwei, die Summe ist also null. Deshalb sind bei D = 2 oder 3 alle aktiven U-Komponenten nicht null.
- *Teilbarkeit durch l:* F ist modulo l rational ein Vielfaches von Q_R, und Q_R hat keine U-Komponente. Also sind die U-Komponenten von F durch l teilbar.
- *Fall D = 2:* fünf binäre Nullstellen. Eine nichtbinäre Gerade enthält höchstens einen binären Punkt, also sind beide Faktoren binär.
- *Fall D = 3:* l nichtbinär gäbe höchstens 1 + 1 < 4 gemeinsame Nullstellen.
- *Fall D = 1:* Die Auswertung der sechs Quadrikmonome auf sieben Punkten ist injektiv. Auf F₂³ \ {0} gilt 1 = Σ der sieben nichtkonstanten Monome, die sechs quadratischen sind also unabhängig.
- *Quintik G:* doppelte Nullstellen an den sechs nichtaktiven Punkten, eine einfache bei p₀. Die vier Geraden ohne p₀ tragen je 3·2 = 6 > 5 Nullstellen, teilen also G. l | G, weil Q_R·(R×Q_R) = 0.

Den Koeffizientenvergleich „F = R·linear + cQ_R mod l“ habe ich nicht unabhängig ausgerechnet (**übernommen**). Der Absatz „auch aus einem anderen Grund nur binär“ ist für den Hauptschluss nicht nötig. Seine Arithmetik (7 − (2^{3−d} − 1) − d ≥ 3, höchstens vier Eigenpunkte) stimmt.

**§3.3.** Die Kürzungen in M′/PQ_R sind zulässig (hergeleitet; der a·Q_R-Term fällt modulo Q_R weg).

**Präzisierung 1.** Die Übersetzung L_i = x_iw + b_ih ↦ e_i⊗y_w + c⊗y_h („in Abbildungssprache“) ist nur behauptet. Sie folgt aus dem Wörterbuch Ψ in §2.1, j-Komponente x × G(k), sollte aber ausgeschrieben werden. **Übernommen.**

**Nachgerechnet:** Unter den 35 Ebenen in M₂(F₂) haben 29 vollen Zeilen- und Spaltenraum. Ihre Rangmuster sind (1,1,2) ×18, (1,2,2) ×9 und (2,2,2) ×2. Das stimmt mit den Bahngrößen 18, 9, 2 aus `plane2.py` überein.

**§3.4, hergeleitet bis auf das Gradbudget.**

- Ein Pol an einer nichtbinären Farbe legt einen Koeffizienten aus D (Rang ≤ 2) in den Grenzraum. Das widerspricht dem übernommenen Rang-drei-Filter an nichtbinären Farben.
- Polordnung ≥ 2: Projiziert man den Breite-zwei-Tensor auf A/C, bleiben nur Rechtswerte in ker J. Sie spannen keine Zweierbreite.

**Präzisierung 2.** „Summe der Residuenränge ≤ Minimalindexsumme“ ist die Gleichheit von McMillan-Grad und Plückergrad, für einfache Pole ist das bekannt. Dazu kommt die übernommene Schranke Σ Minimalindizes ≤ j(ℒ) + dim K₀ = 2 bzw. 3. Beides ist nur zitiert. Die Budgets 2 (Nr. 14, 20) und 3 (Nr. 23) sind damit **übernommen**.

**§4 (Diagonalrest).** Nur reproduziert: alle Register und Hashes gleich, „Q [2]“ bei u = 1, 2, 3. Dot meldet hier keinen Ausschluss, nur ein Restregister. Das ist richtig gekennzeichnet.

**§5 (Einpunktfall).** Die Sektionsschritte (vier Geraden ohne p₀, keine k-Hebung, Fasern voll) habe ich wie in Satz F nachvollzogen (hergeleitet).

**Präzisierung 3.** Der Deszendenzschritt ist im Kern der Satz von Noether–Deuring: Zwei Darstellungen über F₂, die über einer Erweiterung isomorph werden, sind über F₂ isomorph. Er setzt voraus, dass **beide** Darstellungen über F₂ definiert sind. Der Text zeigt das für die eingeschränkten Räume nicht. Sie entstehen über F₂(v) durch eine Sektion. Plausibel ist es, weil y und V_H ∩ Hom(X′, ⟨p₀⟩) binär sind. Es fehlt aber ein Satz.

Dot beschränkt das Ergebnis von §5 ohnehin auf lineare Kurven mit sechs echten vollen Fasern und meldet keinen Ausschluss des ganzen Einpunktfalls. Das ist korrekt eingegrenzt. Die Zahlen (1012 Vertreter, 237 Modelle, null Überlebende bei u = 1, 2, 3) sind nur reproduziert.

**§6.1 (Qm), hergeleitet.** Die Koszulhebung ist richtig:

- In Charakteristik zwei verschwindet die zyklische Summe links. Also gilt x_kc_ij + x_ic_jk + x_jc_ki = 0, und die Exaktheit des Koszulkomplexes gibt c_ij = x_iα_j + x_jα_i.
- Nach F_i ↦ F_i + α_iQ folgt F_i = x_ih₀.
- Der Polarrangschluss stimmt: Die gemischten Koeffizienten von R·l bilden die Kontraktion Λ²A → A mit l und haben Rang ≤ 2; Q_R ist diagonal.

Die Reduktion von 34 auf 2 Modelle ist reproduziert (`qm-polar`: „polar ranks [(0,2),(2,14)]“).

### (g) Kodierung (Stichprobe): trägt

**Nachgerechnet (Läufe):**

1. MK: `run.sh` aus einer Kopie im Arbeitsordner, `PYTHONSAFEPATH=1`. Rückgabecode 0, 7,3 s. Alle sieben Vergleiche gleich (rows, curves, curves.jsonl, compress, rest-curves, price, capacity). Eingangsprüfsumme OK.
2. PO: `run.sh`, vier Kerne vorhanden, höchstens zwei genutzt. Rückgabecode 0, 13 min 9 s Wandzeit. Hauptlauf, Einpunktlauf und Zusatzaudits jeweils mit „match“. Dabei waren alle kanonischen Register-Hashes gleich, „exceptional registers match“, „additional audits match“.

**Gelesen und mit dem Bericht verglichen:**

- `pole9.py` ganz. Es setzt genau, was §1.3/§1.4 sagen; Präzisierung zu ker y siehe (d).
- `bundle14.py`, Kopf bis zur Lauf-Schleife:
  - Ω-Typen wie in pole9;
  - lokale Lösungen mit d über `solve` unter den R-, S-Bedingungen;
  - Rang-drei-Filter über den ggT der 3×3-Minoren der primitiven Relation;
  - `checkpoly` prüft jede lokale Lösung als Polynomidentität.

  Die Zahlen in `ref/bundle14.txt` (32 316 = 12 510 + 19 806, 2 656 nichtbinäre Faltungen mitgetestet, „kept 0“) stimmen mit §1.4 überein.
- `run.sh` von MK und die drei Startskripte von PO: Sie vergleichen gegen die Referenzen und brechen bei Abweichung ab (`set -eu`, `cmp`).

**Unabhängig nachgebaut** (eigener Code, kein gemeinsamer Code mit Dot):

| Aussage | Programm | Ergebnis |
|---|---|---|
| PO §1.3 lokale Tafel, 13 Ω-Typen, aktive Y | `poltab.py` | stimmt |
| PO §2.1 Satz S, n = 4 und 5 | `sats.py` | stimmt, Schranken scharf |
| MK §3.2 Vollpunkttafel | `vollpunkt.py` | stimmt, alle 64 Mengen |
| MK §3.2 Fünferverschärfung | `fuenf.py` | stimmt |
| MK §2.3 rohe Graphen, Konstantentest, Bahnen | `kurven.py` | stimmt (2/16/512, 1/9/301, 1; 1,6; 1,42,168) |
| PO §3.3 Klassifikation der Zweiermatrixebenen | Einzeiler | stimmt (18, 9, 2) |
| B = 24 mit dim V(P₀) = 6, Muster | `s24.py` | siehe Teil 2, Punkt 3 |

**Nicht nachgerechnet:** `price.py` (720 Vergleiche), `compress.py` (symbolische Minoren), `diag_*`, `exceptional*`, `qm_pilot`, `one_relation` und `plane2_lift`, über den reproduzierten Lauf hinaus.

**Kleine Ungenauigkeiten im Text, ohne Folgen:**

- MK-Tafel „Nr. 23: … 13 bzw. 32 Kurvenvertreter“: Das sind die Zahlen **nach** Verdichtung (11 + 2 bzw. 32). Die Fließtextzahl „55 Kurvenvertreter“ steht vor dem u=1-Test, „53“ danach. Beides stimmt mit `compress.txt` überein, wird im Text aber abwechselnd benutzt.
- PO §3.1: Der Satz „Pol liefert höchstens zwei bewegliche Richtungen“ ist überflüssig, siehe (f).

---

## Teil 2: Was sich ergibt (vermutet)

1. **Ein Weg zu theta-drei (4) über Satz P (vermutet).** Satz P greift, sobald es eine binäre Abbildung G* gibt, die alle B tatsächlichen τ-Richtungen erhält und G*(κ) ≠ 0 erfüllt. Dann bettet E ⊕ G* den Raum X injektiv in A⊗(V* ⊕ F) ein. Das Vergessen des G*-Labels ist eine labelweise Projektion mit eindimensionalem Kern ⟨κ⟩. Satz P gibt dann Verlust ≤ 1 für den vollen reinen Spann, also auch für jeden Teilraum, insbesondere den τ-Spann. Das ist (4) für m′ = 14 ohne IH₁₅. Die Existenz eines solchen G* ist nach Satz S eine Syzygienfrage im Rohmodul S′: Die j-Komponente von Ψ(G) ist x × G(k). Gesucht ist also eine lineare Syzygie des τ-Annullators mit nichtnulliger j-Komponente. Nächste Frage: Ist das bei den m′=14-Tafeln von theta-drei (651 Viererunterräume, sieben Bahnen bei c = 4) nachrechenbar?

2. **Bündel- und Polpreis bei H6 in 14.3 (vermutet).** Satz B und der Polsatz brauchen nur drei Dinge: keine Abbildung vom Rang ≤ 2 im generischen H, die Konzision von ⟨3,2,1⟩ im linken Faktor und F₂. Profil und m spielen keine Rolle. Bei 14.3 ist der binäre Teil von H6 ausgeschlossen, der nichtbinäre offen (`opus-14-3-h6-rest.md` §1). Ich vermute zwei Anknüpfungen:
   - Sobald dort ein Normalformfall „Zusatz = C⊗y“ auftritt (etwa ein maximaler linearer Syzygienraum h₀P₁), gibt der Polsatz r ≤ 2 und Pole nur an binären Farben.
   - Schon der Teilschritt „kein nichtbinärer Pol“ sagt, dass eine feste Rang-eins-Bewegung an nichtbinären Farben nicht stattfinden kann. Das ist genau die Stelle, an der der nichtbinäre H6-Teil hängt.

   Zu prüfen wäre zuerst, ob H6 bei 14.3 eine einzige Zeilenrelation vom Rang drei hat. Fehlt sie, entfällt die Rangvoraussetzung von Satz B. Die F₃/F₅-Gegenprobe zeigt, dass Pol nicht über die Charakteristik hinaus trägt.

3. **Der offene Zweig s_k = 1 als endliches Register (vermutet).** Mein Lauf zu Satz S zeigt, dass B = 24 bei n = 5 genau die Grenze ist, an der ein zusätzlicher Transporter möglich wird (dim V(P₀) = 6). Der offene Zweig „m′ = 15, B* = 25, s_k = 1, B″ = 24“ verlangt genau einen Transporter mehr im projizierten Raum. Alle reinen Konfigurationen mit B = 24 und dim V = 6 lassen sich vollständig aufzählen (`s24.py`): 179 039 beschriftete vor jeder Symmetriereduktion; die Muster stehen im Anhang. Nächster Schritt: Für jede solche Konfiguration prüfen, ob der Zusatztransporter G die Bedingung „G(k) hat Rang eins und k liegt im binären Punktträger des einen Verlustpunkts“ erfüllen kann. Das ist ein kleines lineares Problem und ersetzt die von Dot vorgeschlagene „exakte Hebung der Verlustlinie“ durch eine Aufzählung.

---

## Anhang: eigene Programme (nachgerechnet, Python 3, ohne Zusatzpakete)

Alle Läufe im Arbeitsordner dieser Sitzung, `python3 -I` bzw. mit dem Arbeitsordner als einzigem Zusatzpfad. Laufzeiten: `poltab.py` < 1 s, `sats.py 4` etwa 4 min (n = 5, Σ Kodimension ≤ 4), `vollpunkt.py` und `fuenf.py` je < 5 s, `kurven.py` 3 min, `s24.py` siehe unten.

### `poltab.py` (lokale Poltafel)

```python
import itertools
def cross(u,v):
    u0,u1,u2=[(u>>i)&1 for i in range(3)]; v0,v1,v2=[(v>>i)&1 for i in range(3)]
    return (u1&v2^u2&v1)|((u2&v0^u0&v2)<<1)|((u0&v1^u1&v0)<<2)
p,q=1,2
R={'0':(0,0),'z':(0,1),'1':(1,0),'1+z':(1,1)}
def coeffs(X0,X1,r,f,g):  # z*[X0+zX1+r(p f/z+q g z)] as coefficients z^0..z^3
    s0,s1=R[r]; P=[0,X0,X1,0]
    if f: P[0]^=s0*p; P[1]^=s1*p
    if g: P[2]^=s0*q; P[3]^=s1*q
    return P
def sols(a,b,r,f,g):
    out=[]
    for X0 in range(8):
        for X1 in range(8):
            P=coeffs(X0,X1,r,f,g); c=[0]*5
            for j,x in enumerate(P): c[j]^=cross(a,x); c[j+1]^=cross(b,x)
            if not any(c): out.append((X0,X1))
    return out
types=set(); adm={}
for a in range(1,8):
  for b in range(1,8):
    if a==b: continue
    for r in R:
      S={fg:sols(a,b,r,*fg) for fg in itertools.product((0,1),repeat=2)}
      assert set(S[(0,0)])=={(a*l,b*l) for l in (0,1)}
      adm[(a,b,r)]=S
      if r!='0' and ((S[(1,0)] and S[(0,1)]) or S[(1,1)]): types.add((a,b,r))
claim={(a,q,'z') for a in range(1,8) if a!=q}|{(p,b,'1') for b in range(1,8) if b!=p}|{(p,q,'1+z')}
print('types == claim', types==claim)
def table(a,b,r,f,g):
    o=set()
    for l in (0,1):
        if r=='z': o.add((a*l^p*f, q*l^a*g))
        if r=='1': o.add((b*f^p*l, b*l^q*g))
        if r=='1+z': o.add(((p^q)*f^p*l, (p^q)*g^q*l))
    return o
print('table mismatches', sum(set(adm[t][fg])!=table(*t,*fg) for t in claim for fg in itertools.product((0,1),repeat=2)))
yt=set()
for c in range(1,8):
  for r in ('z','1','1+z'):
    ok=lambda f,g: any(not any(cross(c,x) for x in coeffs(X0,X1,r,f,g)) for X0 in range(8) for X1 in range(8))
    if (ok(1,0) and ok(0,1)) or ok(1,1): yt.add((c,r))
print('active Y types', sorted(yt))
```

Ausgabe: `types == claim True`, `table mismatches 0`, `active Y types [(1, '1'), (2, 'z')]`.

### `sats.py` (Satz S, Hyperebenenmodell)

```python
import itertools, sys
def rank(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def kernel(rows,n):
    piv={}
    for r in rows:
        for b,pr in piv.items():
            if (r>>b)&1: r^=pr
        if not r: continue
        b=(r&-r).bit_length()-1
        for c in list(piv):
            if (piv[c]>>b)&1: piv[c]^=r
        piv[b]=r
    out=[]
    for f in [j for j in range(n) if j not in piv]:
        v=1<<f
        for b,r in piv.items():
            if (r>>f)&1: v|=1<<b
        out.append(v)
    return out
def subspaces(basis):
    k=len(basis); seen=set(); out=[]
    def span(vs):
        s={0}
        for v in vs: s|={x^v for x in s}
        return frozenset(s)
    for d in range(k+1):
        for comb in itertools.combinations(range(2**k),d):
            vs=[]
            for c in comb:
                v=0
                for i in range(k):
                    if (c>>i)&1: v^=basis[i]
                vs.append(v)
            S=span(vs)
            if len(S)==2**d and S not in seen: seen.add(S); out.append((d,vs))
    return out
def setup(n):                       # bit 3*g+i: outer coordinate i, label g
    N=3*n; trace=sum(1<<(3*i+i) for i in range(3))
    Xb=kernel([trace],N); dimX=len(Xb); piv={}
    for idx,v in enumerate(Xb):
        tag=1<<idx; w=v
        while w:
            h=w.bit_length()-1
            if h in piv: w^=piv[h][0]; tag^=piv[h][1]
            else: piv[h]=(w,tag); break
    def coords(v):
        tag=0
        while v:
            h=v.bit_length()-1; v^=piv[h][0]; tag^=piv[h][1]
        return tag
    pts=list(range(1,8))
    def tens(p,eta): return sum(1<<(3*g+i) for g in range(n) if (eta>>g)&1 for i in range(3) if (p>>i)&1)
    L={p:kernel([p],n) for p in pts}            # sum_{i<3} p_i eta_i = 0
    perp={p:[c for c in (1,2,4,3,5,6,7) if bin(c&p).count('1')%2==0][:2] for p in pts}
    def cons(p,eta):                            # n.G(p(x)eta)=0, G = 3 x dimX unknowns, bit 3*j+k
        c=coords(tens(p,eta)); rows=[]
        for nv in perp[p]:
            r=0
            for j in range(dimX):
                if (c>>j)&1:
                    for k in range(3):
                        if (nv>>k)&1: r^=1<<(3*j+k)
            rows.append(r)
        return rows
    return dimX,pts,L,cons,tens,coords
def Vdim(n,conf,cache):
    dimX,pts,L,cons,tens,coords=cache; rows=[]
    for p,etas in conf.items():
        for e in etas: rows+=cons(p,e)
    return 3*dimX-rank(rows), rows
def Bdim(n,conf):
    tot=sum(rank(v) for v in conf.values()); inter=None
    for p,v in conf.items():
        s={0}
        for x in v: s|={y^x for y in s}
        inter=s if inter is None else inter&s
    return tot-(len(inter).bit_length()-1)
def satzS(n,maxcod):
    cache=setup(n); dimX,pts,L,cons,tens,coords=cache
    subs={p:{} for p in pts}
    for p in pts:
        for d,vs in subspaces(L[p]): subs[p].setdefault(n-1-d,[]).append(vs)
    worst={}; cnt=0
    for cods in itertools.product(range(maxcod+1),repeat=7):
        if sum(cods)>maxcod: continue
        for choice in itertools.product(*[subs[p][c] for p,c in zip(pts,cods)]):
            conf=dict(zip(pts,choice)); B=Bdim(n,conf); V,_=Vdim(n,conf,cache); cnt+=1
            worst[B]=max(worst.get(B,0),V)
    return cnt,worst
if __name__=='__main__':
    for n,mc in ((4,3),(5,int(sys.argv[1]) if len(sys.argv)>1 else 2)):
        cnt,w=satzS(n,mc)
        print('n',n,'configs',cnt,'max dim V by B:',dict(sorted(w.items())))
```

Ausgabe (`sats.py 4`): `n 4 configs 15198 max dim V by B: {17: 7, 18: 5, 19: 4, 20: 4}`, `n 5 configs 2779288 max dim V by B: {22: 9, 23: 8, 24: 6, 25: 5, 26: 5}`. Vollständigkeit: B ≤ Σ dim L′_p = 7(n − 1) − Σ Kodim (n = 5: 28 − Σ Kodim, n = 4: 21 − Σ Kodim), also erfasst Σ Kodim ≤ 4 alle B ≥ 24, und bei n = 4 erfasst Σ Kodim ≤ 3 alle B ≥ 18.

### `vollpunkt.py` und `fuenf.py` (Vollpunkttafel)

Beide benutzen `setup`, `kernel` und `rank` aus `sats.py`. `Vbasis(S)` ist der Kern aller Bedingungen `cons(p, e)` für p ∈ S und e aus der Basis von L_p. `fibre(Vb, p)` löst für η ∈ L_p die Gleichungen n·G(p⊗η) = 0 für alle G der Basis und n ∈ p^⊥. i ist die Dimension des Schnitts der sieben (vollen oder maximalen) Fasern. `fuenf.py` ergänzt die fünf Spaltenabbildungen von H, wählt ein Komplement von H in V(S) und durchläuft alle Paare unabhängiger Komplementvektoren.

```python
def Vbasis(S):
    rows=[]
    for p in S:
        for e in L[p]: rows+=cons(p,e)
    return kernel(rows,3*dimX)
def apply(G,x):
    c=coords(x); out=0
    for j in range(dimX):
        if (c>>j)&1: out^=(G>>(3*j))&7
    return out
def fibre(Vb,p):
    perp=[c for c in range(1,8) if bin(c&p).count('1')%2==0][:2]; rows=[]
    for G in Vb:
        for nv in perp:
            rows.append(sum(1<<i for i,e in enumerate(L[p]) if bin(nv&apply(G,tens(p,e))).count('1')%2))
    return [sum(e for i,e in enumerate(L[p]) if (k>>i)&1) for k in kernel(rows,len(L[p]))]
def Hg(g):   # column-g map as G bitvector, Xb = kernel([trace],3n)
    return sum(((x>>(3*g))&7)<<(3*j) for j,x in enumerate(Xb))
```

Ausgaben: `(7) {(0,(),2)}`, `(6) {(1,(2,),2)}`, `(5) {(3,(2,2),2)}`, `(4, kollinear) {(5,(2,2,2),2)}`, `(4, nicht kollinear) {(8,(0,0,0),0)}`. Fünferverschärfung: `{((2,2),2): 189, ((2,3),2): 252}`.

### `kurven.py` (Kurvenregister, rohe Graphen)

Für t = 1, 2, 3 werden alle Unterräume K ⊆ F₂^{2t} aufgezählt, die beide Hälften trivial schneiden. a_i und b_i werden im Quotienten F₂^{2t}/K gebildet. Der rationale Rang von (a_i + z b_i) und der Konstantentest (Rang bleibt t nach Hinzunahme eines binären Vektors) werden durch Auswertung in GF(256) an sieben Stellen bestimmt (Polynomgrad ≤ 3t < 7, also exakt). Danach werden die Bahnen unter simultanem GL_t gezählt. Ausgabe: `t 1 raw 2 fall 1 orbit sizes [1]`, `t 2 raw 16 fall 9 orbit sizes [1, 6]`, `t 3 raw 512 fall 301 orbit sizes [1, 42, 168]`.

### Zweiermatrixebenen

Aufzählung aller 35 Ebenen in M₂(F₂). Davon haben 29 vollen Zeilen- und Spaltenspann. Ihre Rangmuster sind `(1,1,2): 18, (1,2,2): 9, (2,2,2): 2`.

### `s24.py` (B = 24, dim V = 6)

Durchläuft wie `sats.py` alle Konfigurationen mit Σ Kodim ≤ 4 bei n = 5. Gezählt werden die Kodimensionsmuster derjenigen mit B = 24 und dim V(P₀) = 6.

Ergebnis (beschriftet, ohne Symmetriereduktion, Laufzeit etwa 4 min): 179 039 Konfigurationen mit B = 24 und dim V(P₀) = 6. Nach Kodimensionsmuster der Punkte mit verkleinerter Faser: (1,1,1,1) 102 144; (1,1,2) 65 184; (1,1,1) 5 712; (2,2) 2 688; (1,3) 1 680; (1,2) 1 512; (1,1) 84; (3) 21; (2) 7; (4) 7. Unter GL₃(F₂) und den R erhaltenden Labelwechseln wird die Liste wesentlich kleiner. Diese Reduktion habe ich nicht gerechnet.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenläufe: MK-Prüfer 7 s, PO-Prüfer 13 min, eigene Programme zusammen etwa 15 min.
