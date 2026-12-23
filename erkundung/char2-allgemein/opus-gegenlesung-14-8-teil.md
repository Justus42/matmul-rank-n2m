Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: die drei 14.8-Berichte bis zum Tupel (2,1,1)

- **Auftrag:** opus-gegenlesung-14-8-teil (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-14-8-teil.md`).
- **Lesestand:** Die Auftragsdatei kommt mit `e6fb2e5e83d6232d4455b1791fd6dfceddf2ff7b` („Begleitchat: Blockbericht ablegen, Gegenlesung und Folgeauftrag an Dot“) ins Repo. Auf der Hauptlinie von `main` ist der erste Commit mit der Datei der Merge #2014, `732e7f01b1eca436bdfee0ad85df7aa6a464ab0d`. Während der Arbeit kam #2015 auf `main` (`d9f8dd9`). Es ändert keine der drei Berichtsdateien und keinen ihrer Ordner; den neuen Bericht `chatgpt-14-8-u-zwei` habe ich nicht gelesen.
- **Gegenstand:**
  - **D** = `erkundung/char2-allgemein/chatgpt-14-8-bueschel.md` mit Ordner `chatgpt-14-8-bueschel/`;
  - **R** = `erkundung/char2-allgemein/chatgpt-14-8-rest.md` mit Ordner `chatgpt-14-8-rest/`;
  - **Bl** = `erkundung/char2-allgemein/chatgpt-14-8-bloecke.md` mit Ordner `chatgpt-14-8-bloecke/`.
- **Eingänge laut Auftrag:** meine Gegenlesungen #1994 (`opus-gegenlesung-f2-architektur.md`) und #2010 (`opus-gegenlesung-bueschel-14-7.md`).
- **Abkürzungen:** B = `chatgpt-bueschel-14-7.md`, Z = `chatgpt-14-7-ziel-b.md`, FA = `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`.
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-gegenlesung-14-8-teil/`. `run.sh` lässt zuerst die drei Prüfer der Berichte gegen ihre `ref.txt` laufen, dann meine eigenen Programme, und vergleicht deren Ausgabe mit `ausgabe.txt`. Mit `--full` rechnet es zusätzlich den globalen Test von Bl für alle 61 Schlüssel.
- **Kennzeichnung:**
  - *hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet;
  - *nachgerechnet:* von meinen Programmen oder den Programmen der Berichte ausgerechnet und von mir laufen gelassen;
  - *übernommen:* aus der genannten Datei, von mir nicht neu durchgesehen;
  - *vermutet:* nicht belegt.
- **Bedeutung der Urteile:** „trägt“ heißt, dass ich keinen Fehler gefunden habe. Es ist kein Status.

# Teil 1: Urteil

## 0. Urteile im Überblick

| Prüfpunkt | Gegenstand | Urteil | Art |
|---|---|---|---|
| 1 | D §2: Spezialfarbe bei d = 2, universeller F₄-Spanntest für Rang zwei | **trägt.** Die Spezialfarbe hängt nur an dim S = 27, n = 5, m = 14 und gilt bei d = 2 unverändert; Ergänzung zur Belegart (K1) | hergeleitet; F₄-Test mit eigener Kodierung nachgerechnet |
| 2 | D §3: Multiplikationssatz §3.2, c ≥ 5 − j(ℒ) − j(U) | **trägt** | hergeleitet; der Fall b = 2 über F₂ erschöpfend, b = 3, 4 als Stichprobe nachgerechnet |
| 3 | D §4: Paarzahlschranke (5) in maximaler Paarbasis | **trägt** | hergeleitet aus übernommenen FA-Sätzen |
| 4 | R §§1–4: Normierung des Sechserraums, Modellerzeugung, Lift (3) mit zwei Y-Kosets | **trägt** | hergeleitet; Register mit anderer Aufzählung und eigenem Brent-Test nachgerechnet; `pairlift.cpp` im Code durchgesehen |
| 5 | Bl §§1–4: Blockbilanz (P, C, S), Dreierformel (1), Pfadbedingung (5), Punktwahl (8) | **trägt mit Korrektur.** Die Begründung für dim V_Y = 26 in §3.4 ist unvollständig; die Aussage stimmt (K2) | hergeleitet |
| 6 | Bl §§5–7: Kandidatenschnitt, Kern in §6.2, Hebung (9), Reduktion auf drei Bahnvertreter | **trägt.** Die Reduktion trägt (§6.4) und wird durch den vollen Lauf über alle 61 Schlüssel überflüssig (§6.5) | hergeleitet; Bahnen mit eigener Rechnung nachgerechnet; `all.cpp` und `global.cpp` im Code durchgesehen; `global --full` nachgerechnet |

**Gesamturteil.** In keinem der drei Berichte habe ich einen mathematischen Fehler gefunden. Unter den übernommenen Eingängen folgt:
- In 14.8 fällt der Rang-zwei-Zweig der einzigen H-Relation für alle 16 Hilfstupel (D §2).
- Die sechs Tupel mit D = 2 fallen ganz (D §3.3).
- Ein Spann mit β ≥ 25 hat einen Vertreter mit d ≤ 1. Bei β = 24 bleiben in maximaler Paarbasis nur (2,1,u) (D §4).
- Das Tupel (d_Ω, q_Ω, u) = (2,1,1) fällt bei allen drei Blockzahlen P = 24, 23, 22 (R §4, Bl §5, Bl §7).

Damit bleiben von den 16 Hilfstupeln neun: (1,2,1), (1,2,2), (1,2,3), (2,1,2), (2,1,3), (2,2,1), (2,2,2), (2,2,3), (2,2,4). Das ist mein Leseergebnis, kein Status.

Übernommen, nicht neu durchgesehen:
- die Profildaten von 14.8 (`opus-m14-f2-lage.md` §§2, 4.3) und (G1)–(G3) der Architektur (#1994);
- die Fehlertripel e, e′, der Konstanz-Kern H₀ und c ≤ 4 aus `chatgpt-14-7-ziel-b.md` §§0–2 (#1973);
- Lemma D (Q_R ∈ U), Lemma F, Θ-Injektivität;
- aus `fable-beweisarchitektur-m13.md`: (H2), (H4), (K2), (K8), Satz I;
- die binäre Blockzerlegung aus `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §4;
- die Unabhängigkeit der 69 Produkte (aus R ≥ 69 über jedem Körper, B-040);
- der Ausschluss von 14.7 aus den beiden 14.7-Berichten, gegengelesen in #2010; er wird nur für die Folgerung in D §4 gebraucht.

**Welche Tupel bei welchem Schritt hängen.** Diese Kette ist nur für den Fall angegeben, dass ein Eingang später fällt:
- D §2 trägt den Rang-zwei-Zweig aller 16 Tupel.
- D §3 trägt die sechs D = 2-Tupel und die Werte von c in den Resten.
- R §§1–4 tragen (2,1,1) bei P = 24.
- Bl §§3–5 tragen (2,1,1) bei P = 23.
- Bl §§6–7 tragen (2,1,1) bei P = 22.
- D §4 wird für (2,1,1) nicht gebraucht: Bl testet nach Blockzahl P in jeder Basis mit diesem Tupel. D §4 braucht man nur für die Aussage über β ≥ 25.

Die Prüfer laufen alle drei und geben ihre `ref.txt` zeichengleich wieder (§7). Die tragenden Zählungen habe ich mit eigenen Programmen und anderer Aufzählung nachgebaut. Sie stimmen.

## 1. Prüfpunkt 1: D §2

### 1.1 Spezialfarbe bei d = 2

**Hergeleitet.** In #2010, Teil 2, Punkt 2 hatte ich vermutet, die Spezialfarbe sei profilgebunden und müsse bei d = 2 neu gerechnet werden. Das habe ich jetzt getan. Die Kette in D §2.1 benutzt an einer festen nichtbinären Farbe v:
- s_v = 0 aus Lemma F (gilt an jeder nichtbinären Farbe, #2010 K1);
- dim S(v) = 27 − g_v ≤ 27 und n_v ≥ 5 (Halbstetigkeit);
- 3n_v ≤ 15 + g_v (Koszul-Bild im linearen Syzygienraum);
- 42 ≤ dim S(v)P₁ ≤ 84 − (3(15 + g_v) − n_v) = 39 − 3g_v + n_v.

Keine dieser Zahlen hängt an d. In 14.8 sind dim S = 2m − k − g = 27, n = 5 und m = 14 dieselben wie in 14.7. Es folgt wie dort 8g_v ≤ 6, also g_v = 0, n_v = 5, h*_v = 0.

Das d hängt an der Spezialfarbe so: dim C(v) liegt zwischen 42 und 44. Der formale Grad-zwei-Kern auf J hat Dimension 84 − dim C(v) = 42 − d_v. Das Bild von T ⊗ P₁ hat Dimension 3(m + k) − n_v = 40. Also gilt e_v = 2 − d_v, d. h. d_v + e_v = 2 unabhängig davon, ob dim C an v fällt. Mit k = 1 und d_v + e_v = 2 geben (G1) und (G2) punktweise 2k_H − 1 ≤ L ≤ 3k_H − 15, also k_H(v) ≥ 14 und damit k_H(v) = 14. Beide Ungleichungen benutzen nur Lemma F an v und die punktweise Koszul-Zählung.

An v = (1, ω) gilt also: dim H(ω) = 5, die Zeilenformen haben Rang 14, es gibt genau eine Zeilenrelation. Die einzige generische Relation spezialisiert zu ihr (#2010 K3), und ihr Rang fällt nicht unter zwei (#2010 K1).

**Unabhängigkeit von j, k, i.** Die neue Begründung in D §2.1 stimmt. Ergänze X, Y zu einer Basis X, Y, Z von A* ⊗ F₄. Die sechs Zeilenformen XT₁, YT₁, ZT₁, XT₂, YT₂, ZT₂ haben genau eine Relation, nämlich XT₁ + YT₂ = 0, denn k_H(ω) = 14. Diese Relation hat einen Koeffizienten ungleich null bei YT₂. Also sind XT₁, YT₁, XT₂ unabhängig. (j, k, i) = (XT₁ + YT₁, XT₁ + XT₂, XT₁) geht daraus durch eine invertierbare Matrix hervor. Damit entfällt der Kapazitätsschritt aus B §1.2.

**(P4)** folgt aus der Transporterbedingung allein. Mit T₁ρ = η₁ℓ und T₂ρ = η₂ℓ werden alle drei Ausdrücke zu η₁X(ℓ)(X + Y)(ℓ), denn η₁X(ℓ) = η₂Y(ℓ). An einer nichtbinären Farbe ist ℓ_t ≠ 0 für jedes t.

### 1.2 Universeller Spanntest

**Hergeleitet.**
- Das Zielargument stimmt. Die rechten Faktoren eines Verfahrens bilden über J nach E = F₄³ ab, und ihre Zeilenpaare sind erlaubte Paare. Also liegt der projizierte Produktspann in W_test.
- Brent verlangt τ_{p,y} ∈ W_test für jedes y ∈ J(X_binär). Die Zielscheibe hat in den ursprünglichen Koordinaten die ungekreuzte Identität; die Vertauschung J₂ steckt nur in ρ = ωb₀ + b₁.
- Die zulässigen y bilden einen binären Teilraum. Ist er {(λ, λ, λ)}, so liegt J(X_binär) in einer F₄-Geraden. Sein F₄-Spann muss aber ganz F₄³ sein, weil j, k, i über F₄ unabhängig sind. Widerspruch.
- Die zwei Modi decken alles ab: GL₃(F₂) hat auf PG(2,4) genau die Bahnen der Größe 7 und 14, und jede Basis X, Y des Annullators des Nullpunkts ist erlaubt.

**Nachgerechnet** (`f4_rang_zwei.py`, eigene GF(4)-Arithmetik, eigene Bitordnung, alle 63 linken Matrizen und alle 4095 rechten Paare). In beiden Modi gibt es 27585 erlaubte Produkte, der Spann hat Rang 66, und die zulässigen y sind genau (0,0,0), (1,1,1), (ω,ω,ω), (ω²,ω²,ω²). Kontrollen:
- die Bahnen 7 und 14 von GL₃(F₂) auf PG(2,4);
- die Nullpunkte der Modi: e₃ (binär) und e₁ + ωe₂ (nicht binär);
- ohne (P4) hat der Spann den vollen Rang 72.

Das ist zeichengleich mit D.

**Urteil:** trägt. **Ergänzung K1 (Belegart):** D §2.1 sollte d_v + e_v = 2 aus der punktweisen Koszul-Zählung herleiten (oben). Es genügt nicht, „G3 gilt mit d_v + e_v = 2“ zu schreiben, denn dim C kann an v fallen.

## 2. Prüfpunkt 2: D §3

### 2.1 Der straffe Kubikkern (§3.1)

**Hergeleitet.**
- dim H ⊗ P₃ = 50 und dim HP₃ = dim C = 3m + d = 44. Also hat der Kern Dimension 6 = dim RP₂, denn die Multiplikation mit R ≠ 0 ist injektiv.
- Ebenso ist ker(H ⊗ P₂ → S) = RP₁ (30 − 27 = 3).
- In der Basis mit R = (X₀, X₁, X₂, 0, 0) ist Q_R = (X₀², X₁², X₂², 0, 0). Die Komponenten von R ∧ Q_R sind X_iX_j(X_i + X_j) und haben ggT 1.
- Aus R ∧ F = c·(R ∧ Q_R) über F(X) folgt: c ist ein Polynom vom Grad 0. Dann ist R ∧ (F − cQ_R) = 0, also F − cQ_R = R·f. Da R primitiv ist, ist f ein Polynom vom Grad 1, also F ≡ cF_R in HP₂.

### 2.2 Multiplikationssatz (§3.2)

**Hergeleitet.**
- Φ(F) = (R ∧ F) ∧ (R ∧ Q_R) ist F-linear und P-linear. Φ verschwindet auf RP₂ und auf allen Vielfachen von Q_R. Sein Kern auf B ist nach §2.1 genau ⟨F_R⟩. Also sind die Bilder W₂, …, W_b unabhängig.
- Eine Syzygie Σ λ_iF_i ∈ RP₂ gibt Σ_{i≥2} λ_iW_i = 0.
- Die Projektion auf (λ₂, …, λ_b) ist injektiv. Aus λ₁Q_R ∈ RP₂ folgt λ₁X_i² = X_i q für i = 0, 1, 2, also q = λ₁X₀ = λ₁X₁ und λ₁ = 0.
- Daher gilt j(B) ≤ 3(b − 1) − dim(W·P₁).
- Die Leitterm-Schranke stimmt. Zwei Dreiermengen {X₀m, X₁m, X₂m} zu verschiedenen Monomen gleichen Grades teilen höchstens ein Element; bei verschiedenen Vektorkomponenten sind sie disjunkt. Inklusion und Exklusion geben 3, 5 und 6 verschiedene Leitterme für a = 1, 2, 3.
- Ergebnis: j ≤ 0, 1, 3 für b = 2, 3, 4 und j = 0 für b = 1.

**Nachgerechnet** (`syzygien.cpp`, formal über F₂ statt über F; der Beweis gilt über jedem Körper):
- Alle 2²⁶ Räume ⟨F_R, F⟩ mit F ∉ ⟨F_R⟩ + RP₁ haben j = 0. Das ist der Kern des D = 2-Ausschlusses.
- In 2·10⁶ Stichproben ist max j = 1 für b = 3 und max j = 3 für b = 4. Beide Schranken werden also erreicht.

Das ist eine Gegenprobe, kein Beweis über F.

### 2.3 Folgerung für die Fehlerkanäle (§3.3)

**Hergeleitet** mit den übernommenen Fehlertripeln aus Z §2.2:
- e bildet H in den Syzygienraum von ℒ ab, hat also Rang ≤ j(ℒ).
- Auf ker e gilt a·e′ = b·e = 0 und e′ ∈ U³. Also bildet e′ ker e in den Syzygienraum von U ab, mit Rang ≤ j(U).
- Der gemeinsame Kern ist H₀. Damit gilt c ≥ 5 − j(ℒ) − j(U).
- D = 2 gibt j(ℒ) = j(U) = 0, also c = 5 > 4: Widerspruch für alle sechs Tupel.
- D = 3 gibt c = 4 bei u ≤ 2 (dann ist dim U ≤ 2, also j(U) = 0) und c ≥ 3 bei u = 3 (U = ℒ).
- D = 4 gibt 2, 2, 1, 0.
- Die Tafel in D §5 stimmt damit überein. Gebraucht werden j(U) ≤ j(ℒ), u ≥ 1 (wegen Q_R ∈ U) und Rang R = 3 generisch (Rang zwei fällt nach §1).

**Urteil:** trägt.

## 3. Prüfpunkt 3: D §4

**Hergeleitet.**
- In der maximalen Paarbasis (FA K2) sind alle 2β Paarprodukte Y-Stellen. Die beiden Glieder eines Paars geben proportionale Kubiklifte (FA H4/K8, übernommen). Also ist dim C_Y ≤ y − β.
- Mit y = 69 − |Ω| = 54 − u − D und dim C_Y = 44 − 15 − u − d_Ω = 29 − u − d_Ω folgt β ≤ 25 − D + d_Ω = 25 − q_Ω. Das ist (5).
- Schluss: Hat der Spann keinen Vertreter mit d ≤ 1, so hat jede Basis d = 2 und ist ein 14.8-Rahmen. Der D = 2-Ausschluss ist basisfrei, also gilt D ≥ 3 in jeder Basis. Wegen d_Ω ≤ 2 ist dann q_Ω ≥ 1 und β ≤ 24.
- Bei β = 24 folgt q_Ω = 1, d_Ω = 2 und D = 3.
- Die Folgerung „β ≥ 25 ⇒ Vertreter mit d ≤ 1“ ist richtig formuliert. Dass dieser Teil dann fällt, braucht die Ausschlüsse von d = 0 (3n > m) und von 14.7 (#2010).

**Urteil:** trägt.

## 4. Prüfpunkt 4: R §§1–4

### 4.1 Normierung des Sechserraums (§1)

**Hergeleitet.**
- **Linearer beweglicher Erzeuger.** Bei c = 4 und u = 1 ist ξ binär und konstant, und die M_j sind lineare binäre Transporterpolynome (B §2.2, #2010). Es gibt genau einen beweglichen Erzeuger G(v) = v₀G₀ + v₁G₁, und G₀, G₁ sind modulo H₀ unabhängig. Damit ist dim V_H = 6.
- **Einbettung.** X bettet sich in A₀ ⊗ V_H* ein, weil k_H = 14. T hat Dimension 4. Die Projektion von T auf den beweglichen Teil ist injektiv, weil die 12 Zeilenformen der Konstanten unabhängig sind.
- **Konstantes P.** Es ist M_j = Σ_i r_{i,j}(v)F_i + P_jG(v). M_j und G(v) sind linear, also ist P_j konstant. P ≠ 0, sonst wäre R eine Relation unter den Konstanten. Weiter gilt R(v) ∈ T ⊗ F[v]₁, also R(v) = v₀R₀ + v₁R₁ mit R_i ∈ T und pr_mov R_i = e₃* ⊗ G_i.
- **Q′.** Der Raum Q = pr_mov T enthält die ganze dritte Zeile. Sein Quotient nach dieser Zeile ist zweidimensional und wird durch Q′ (dritte Zeile null) vertreten.
- **Determinantenbedingung.** Eine Relation in A* ⊗ H(v) hat bewegliche Zeilen proportional zu (v₀, v₁). In den Zeilen 1 und 2 heißt das (μ₁q₁ + μ₂q₂)w = 0 mit w = (v₁, v₀). Eindeutigkeit der Relation ist also gleichwertig mit det[q₁w | q₂w] ≢ 0.
- **Spezialfarbe.** Der Rang von R(ω) als 3 × 6-Matrix ist der Rang von R(ω) in A* ⊗ H(ω). Der Test „Rang drei an ω“ ist also der aus D §2.

### 4.2 Modellerzeugung (§2.1–2.3)

**Hergeleitet.**
- y ∈ W_p* heißt: die Einbettung von y hat die Form p ⊗ l. Daraus folgen D_p* = ker T(p) und (1).
- dim D_p* ≤ 4: W_p* ⊗ F bettet sich über H(v) in Hom(H(v), ⟨p⟩) ≅ F⁵ ein. Die Relation R(v) gibt dort eine nichttriviale Bedingung, weil R(v)(p) ≠ 0 bei Rang drei. Also gilt Rang T(p) ≥ 2 an jedem p.
- (1) mit B* ≥ 24 gibt Σ_p dim K_p ≥ 10.
- Die Aufzählung über die K_p-Register und die Teilräume von S_*^⊥ ist vollständig: Die K_p eines echten T sind unter den aufgezählten, und seine Konstantenspalten liegen in S_*^⊥.
- Der universelle Brent-Test ist notwendig. Jedes echte Produkt erfüllt die Transporterbedingungen für alle sechs Erzeuger, und die erlaubten Rechtsräume sind bei festem A_t linear.

**Nachgerechnet** (`modelle.py`). Die Aufzählung ist absichtlich eine andere: eine Tiefensuche über die Schlüssel C + Q_col / Q_col mit der monotonen Schranke Σ_p Rang T(p) ≤ 18 (aus (1) und Rang span ≤ 6). Dazu kommen eine eigene Q′-Bahnenrechnung, B* direkt als Spann in A₀ ⊗ F₂¹⁸ und ein eigener Brent-Test in Koordinaten einer X-Basis (168 statt 216 Bit). Ergebnisse:
- Q′: Bahngrößen 2, 3, 3, 9, 18; genau eine Klasse der Größe 3 hat det ≡ 0.
- Nach Punktpreis und Rang-drei-Test bleiben 13 bzw. 129 Schlüssel für die beiden Q′-Klassen, die bei Dot 613 bzw. 5865 Tafeln haben; die anderen zwei zulässigen Klassen geben 0. Formel (1) und direkter Spann stimmen in allen 142 Fällen überein.
- Nach Brent bleiben 61 Schlüssel, alle mit B* = 24.
- Abgleich mit Dots Register: Seine 6478 Tafeln haben genau meine 142 Schlüssel, seine 2477 genau meine 61. Jede Schlüsselklasse ist unter Brent vollständig (29 oder 88 Tafeln).
- Mein Brent-Test auf allen 6478 Tafeln einzeln stimmt mit dem Schlüsselurteil überein.

### 4.3 Normalendecodierung und Lift (3) (§§3–4)

**Hergeleitet.**
- Die η-Gleichungen des beweglichen Erzeugers folgen aus dem Koeffizientenvergleich von G(v)ρ(v) = (η₀v₀ + η₁v₁)ℓ(v).
- (2.2) gilt für jedes G (#2010). Für G(v) gibt der Koeffizientenvergleich in v die Gleichungen für G₀ mit η₀ und für G₁ mit η₁. Also gilt CN = L auf ganz A₀ ⊗ V_H.
- g_i = R_i(Λ_t) und Aᵀ[g₀, g₁] = ξJ₂, daraus ξ_t = A_{t,1}·g_{t,0}.
- (2): Rang N ≥ l wegen CN = L, und Rang N ≤ l, weil der universelle Normalenspann Rang l hat. Dann ist im Nᵀ = im Lᵀ und col N ∩ ker C = 0, also ξ ∉ col N.
- (3): τ_Q = PCᵀ modulo Y′, Lᵀ = NᵀCᵀ.
  - Wegen ξ ∉ col N ist ker Nᵀ ∩ ξ^⊥ von Dimension 18 − l. Also dim W ≤ 18 − l.
  - F ist auf im Lᵀ wohldefiniert, und (P − FNᵀ) verschwindet auf im Cᵀ = ξ^⊥.
  - Daraus P_t − Fn_t = ξ_t v_*.
  - F und W hängen nur von Modell und Y′ ab, nicht von der unbekannten Ω-Auswahl.
- §4: Y_pure enthält alle Paarprodukte (H2, #2010 §4.4), und die zwei übrigen Y-Produkte liegen je in einem aufgezählten Koset. Also enthält eines der getesteten Y′ den wahren Y-Spann. Der Test ist notwendig.

**Code durchgesehen** (`pairlift.cpp`):
- η aus F_g x₀ und G_g x_g;
- n_t = N_t ⊗ Λ_t;
- g₀, g₁ aus den Zeilen T[0], T[1], die nach `form` R₀, R₁ sind;
- die Assertions Aᵀ[g₀, g₁] = ξJ₂ (sie halten, was die Normierung bestätigt);
- Y_pure mit der Reinheitsbedingung beider Zeilen;
- alle Kosets mit Wiederholung und null;
- Lᵀφ für φ = (p, y) als (e_p × G_g y);
- W, F und die Gruppen nach v_*.

Ich habe keinen Fehler gefunden. Der Prüfer gibt 0 von 2477 (2448 mit l = 17, 29 mit l = 18).

**Urteil:** trägt.

## 5. Prüfpunkt 5: Bl §§1–4

**Hergeleitet.**
- **Blockbilanz.** Mit |Y| = 50 und dim C_Y = 26 sowie den Gewichten 2, 3, 1 (Produkte) und 1, 2, 1 (Pfaddimension) folgen P + C = 24 und C + S = 2, also (P, C, S) ∈ {(24,0,2), (23,1,1), (22,2,0)}. Die Blockzerlegung selbst ist übernommen. Die drei Tests nach P decken jede Basis mit dem Tupel (2,1,1) ab. Der Fall P = 24 ist genau die Lage von R §4 (24 reine Paare, zwei Einzelprodukte).
- **Dreierformel (1).** Aus v₀ρ₁ + v₁ρ₂ + (v₀ + v₁)ρ₃ = 0 folgen a₁ = a₃, b₂ = b₃ und b₁ + a₂ = a₃ + b₃. Das ist (1) mit t = a₂ + a₃. Die Summe der drei Produkte habe ich blockweise ausgerechnet: Die Diagonalblöcke sind p ⊗ t, die gemischten Blöcke null, also τ_{p,t}.
- **t ∈ W_p*.** Aus ρ₃ und ρ₁: F t ∈ ⟨p⟩ für die Konstanten. Aus G₀a, G₁b, G₀b + G₁a ∈ ⟨p⟩ und G₁(b + t), G₀(b + t) + G₁a ∈ ⟨p⟩ folgen G₀t, G₁t ∈ ⟨p⟩.
- **B* ≥ 24.** Die 24 Paar- und Dreiersummen sind unabhängig, weil die 69 Produkte unabhängig sind (übernommen).
- **Pfadbedingung (5).** Kontrahiere Brent mit φ und rechne modulo span Y. Dann ist Σ_{t∈Ω} φ(C_t)P_t eine Zielscheibe. Die Vektoren (φ(C_t))_t durchlaufen im Cᵀ = ξ^⊥, und a = e_t + ξ_te_ref liegt in ξ^⊥. π tötet genau die Zielscheiben. Also gilt (5).
- **Pfade (7).** κ₁ verschwindet an (0,1), κ₂ an (1,0), κ₃ an (1,1). Daraus folgen die Pfade (a, 0, a+b+t), (0, b, a+b+t) und (a, b, 0).
- **Punktwahl (8).** Haben zwei Produkte am selben p denselben Koset modulo Y_pure, so ist ihre Differenz rein am selben p. Jeder innere Block eines Elements von Y_pure ist in Labelkoordinaten symmetrisch in den zwei A₀-Faktoren, und ein symmetrisches p ⊗ z erzwingt z = p ⊗ l. Also ändern sich a und b + t um Elemente von W_p*. Ein neuer Dreier hat wieder die Form (1), also gleiche dritte Komponenten. Daraus folgt (8) mit t_neu = t_alt + α + β′ + ω′.
- **(6).** Der Kern von ⊕_p p ⊗ p ⊗ label(T_p) → A₀ ⊗ A₀ ⊗ F₂⁶ besteht aus den Diagonalen (i, …, i) mit i ∈ ∩_p label(T_p). Unabhängigkeit der 24 Richtungen ist also gleichwertig mit ∩_p label(T_p) = {0}.

**Korrektur K2 (Bl §3.4, Begründung).** „Wegen der 50 unabhängigen Y-Produkte hat V_Y Dimension 26“ folgt aus der Unabhängigkeit allein nicht. Richtig ist:
- dim V_Y = 50 − dim(span Y ∩ τ-Raum) ≤ 50 − 24 = 26, wegen der 24 unabhängigen Blocksummen.
- dim V_Y ≥ 26, weil die Auswertung der Y-Pfade an der generischen Farbe den Rang dim S|_Y = 27 − u = 26 hat.

Für den F₄-Filter braucht man nur den Rang 26 der ω-Auswertung. Er folgt aus dim S(ω)|_Y = 27 − u, also aus g_ω = 0 (D §2.1) und dem festen Kern K, wie in B §1.2 an fester Farbe. Der Filter ist auch im Code richtig gerechnet: q(1, ω) = (x₀ + x₁) + ω(x₀ + x₂). Bei den reinen Pfaden genügt Kanal 0, weil die drei Kanäle über F₄ Vielfache desselben p ⊗ y geben. Das Ergebnis ändert sich nicht.

**Urteil:** trägt mit Korrektur (K2, nur Begründung).

## 6. Prüfpunkt 6: Bl §§5–7

### 6.1 Kandidatenschnitt (§5)

**Hergeleitet.**
- An einem Punkt p enthält die Überhülle Z (volle reine Pfade an q ≠ p und kanonische Zusatzpfade dort) die wahren Pfade der anderen Punkte, nach (8) und nach dem Symmetrieargument für Einzelprodukte. Also gilt π(P_t) + ξ_tπ(P_ref) ∈ V_p + Z für jedes wahre Ω-Produkt.
- Die wahre Ω-Menge liegt deshalb in jeder lokalen Kandidatenmenge zur wahren lokalen Wahl, und ihr Rang ist l + 1.
- Das Behalten maximaler Mengen ist zulässig. Im 22er-Teil von `global.cpp` gilt das nur bei gleichen Kosten und kleinerer I-Spur, und so ist es auch programmiert.

**Code durchgesehen** (`all.cpp`, 23 Paare): Punkte mit Zusatzblock werden übersprungen. An gewöhnlichen Punkten sind beliebige Projektionen mit Kostensumme ≤ d_p erlaubt, ohne Direktheit; das ist eine Lockerung. Die ξ = 1-Zeilen werden nach dem Rest modulo (Z + V_p) gruppiert, die ξ = 0-Zeilen müssen den Rest null haben. Danach wird geschnitten. Der Test ist notwendig. Ergebnis: 0 von 61 Schlüsseln.

### 6.2 Kern der Summeabbildung (§6.2)

**Hergeleitet.** Sind die vier Dreierpfade modulo (B*)³ unabhängig, so muss in jeder Kernrelation ihr Koeffizient verschwinden. Übrig bleiben Relationen Σ_p p ⊗ p ⊗ λ_{p,c} = 0 je Kanal c. Für jede Labelkoordinate ist das die Fano-Relation, also λ_{p,c} = i_c für alle p mit i_c ∈ I. Der Kern ist also I³.

Die Voraussetzung (Rang vier modulo (B*)³) ist nicht allgemein bewiesen. `global.cpp` prüft sie für jede Lage, die die globale Stufe erreicht, durch die Assertion `Dec.rk==76 && dim-Dec.rk==3·dim I`. Eine Lage, in der sie verletzt wäre, würde den Lauf abbrechen und nicht still durchlassen. Der Lauf endet regulär. Das genügt, denn §6.2 wird nur dort benutzt.

### 6.3 Hebung (9)

**Hergeleitet.** Ist x_t = Σ_p v_p mit v_p ∈ V_p ⊆ P_p, so liegt (v_p − x_{t,p})_p im Kern. Also ist v_p = x_{t,p} + p ⊗ p ⊗ i mit demselben i ∈ I³ an allen Punkten. Die Umkehrung ist klar. (9) ist exakt für das Pfadbild.

**Code durchgesehen** (`global.cpp`):
- Die Verschiebungsliste `pshift` ist eine Gruppe: Die Indizes der Labels in I werden XOR-linear erzeugt, und der Index j ist a | b<<s | c<<2s.
- `tab[r] = {s : r ⊕ pshift[s] ∈ V_p}`. Die Maske des Kandidaten ist {s ⊕ shiftid[x]}, und das ist genau M_{t,p}.
- Der Schnitt über die Punkte ist ein UND der Masken.
- Die Rangschranke wird in jedem Schritt geprüft (monoton).
- Die Kosten müssen am Ende genau 22 sein, die Labelspur genau {0}.
- Der Memo-Schlüssel (Stufe, Kosten, Spur, Zustand) bestimmt den Rest der Suche.
- Die Referenzpfade laufen über alle ξ = 1-Kandidaten.
- Die lokalen Optionen sind exakt: direkte Farbräume, Budget d_p minus Zahl der Dreier, alle Verschiebungen nach (8) mit t_neu ≠ 0, und die Dreier-t unabhängig von den Paarrichtungen.

Ich habe keinen Fehler gefunden. Die Kontrolle `--control` lässt den dritten Vertreter wieder durch, wie berichtet. Der Ausschluss liegt also an der gemeinsamen Verschiebung.

### 6.4 Trägt die Reduktion auf drei Bahnvertreter (§2.1)?

**Hergeleitet: ja.** Die Begründung braucht keine Invarianz des Programms.
- Die Schritte 1 und 2 (GL₄ auf den Konstanten, G₀, G₁ plus Konstante) sind Basiswechsel in V_H. H(v) und das Verfahren bleiben dieselben.
- Äußere GL₃(F₂) und innere GL₂(F₂) sind Symmetrien von ⟨3,2,14⟩. Die innere wirkt als A ↦ AM, B ↦ M⁻¹B. Wegen M⁻ᵀJ₂ = J₂M über F₂ wird daraus ρ(v) ↦ ρ(Mv).
- Diese Symmetrien bilden ein hypothetisches Verfahren auf ein Verfahren mit demselben Tupel und denselben Blockzahlen ab. Graphpaare gehen auf Graphpaare, Dreier auf Dreier, und die Farbe (1, ω) geht auf (1, ω) oder (1, ω²), mit galoisgleichen Rängen.
- Gehört der Schlüssel eines Verfahrens zur Bahn eines Vertreters, so gibt es also ein Verfahren mit dem Vertreter als Tafel. Der Vertreter liegt selbst im normierten Register, und für ihn ist der Test notwendig. Fällt er, fällt die ganze Bahn.
- Zwei Tafeln mit gleichem Schlüssel (gleiches geordnetes Q, gleiches C + Q_col) sind durch die Schritte 1–2 verbunden. Das Argument mit zwei Surjektionen auf denselben Bildraum stimmt.

**Nachgerechnet** (`bahnen.py`, eigene Matrixwirkung und eigene kanonische Form). Die 61 Schlüssel zerfallen unter GL₃ × GL₂ in drei Bahnen:

| Bahngröße aller Schlüssel | davon im 61er-Register |
|---:|---:|
| 126 | 1 |
| 252 | 12 |
| 1008 | 48 |

Die drei Vertreter aus `product-orbits.txt` liegen je in ihrer Bahn. Die 48 Schlüssel, die `all.cpp` bei 22 Paaren übrig lässt, sind genau die dritte Bahn. Die ersten beiden Bahnen fallen bei 22 Paaren also schon in `all.cpp` über alle 61 Schlüssel. Die Bahnreduktion wird nur für die dritte Bahn gebraucht.

### 6.5 `global --full`

**Nachgerechnet.** Bl rechnet den globalen Test exakt nur für die drei Bahnvertreter und bietet `--full` als Gegenprobe an. Ich habe `global --full` über alle 61 Schlüssel laufen lassen, in vier Teilen zu 15, 16, 15 und 15 Schlüsseln. Jeder Teil endet mit „gemeinsam hebbar (notwendig) 0“ und leerer `global-rest.txt`; die Laufzeiten waren 389, 423, 395 und 361 s.

Damit hängt der Ausschluss bei 22 Paaren nicht an der Bahnreduktion. Ein Fehler in §2.1 oder in meiner Bahnrechnung würde kein Tupel wieder öffnen.

**Urteil zu Prüfpunkt 6:** trägt.

## 7. Läufe der Berichtsprüfer

**Nachgerechnet:**
- D: `bash run.sh`, Rückgabecode 0, zeichengleich, 0,8 s. Mit `sh run.sh` bricht das Skript sofort ab, weil `set -o pipefail` in POSIX-sh fehlt. D schreibt `./run.sh`, und das ruft über die erste Zeile bash auf. Kein Fehler, nur ein Hinweis.
- R: `sh run.sh`, Rückgabecode 0, zeichengleich, 73 s.
- Bl: `sh run.sh`, Rückgabecode 0, zeichengleich, 141 s.

## 8. Korrekturen

| Nr. | Stelle | Art | Inhalt |
|---|---|---|---|
| K1 | D §2.1 | Belegart | d_v + e_v = 2 an der Spezialfarbe aus der punktweisen Koszul-Zählung herleiten (e_v = n_v − 3k − d_v), nicht als Eigenschaft von G3 setzen; dim C kann an v auf 42 oder 43 fallen. Dann gibt (G1)–(G2) punktweise k_H(v) = 14. |
| K2 | Bl §3.4 | Begründung | dim V_Y = 26 aus „≤ 26 wegen 24 unabhängiger Blocksummen“ und „≥ 26 wegen des Auswertungsrangs dim S|_Y = 27 − u“; für den F₄-Filter genügt der Rang 26 der ω-Auswertung aus dim S(ω)\|_Y = 27 − u. |

Keine Korrektur ändert ein Ergebnis. Kein Tupel wird wieder offen.

Redaktionelle Stellen ohne mathematisches Gewicht: R §2.1 „(vor und nach konstantem Teil unterscheiden!)“ ist unverständlich; gemeint ist der Kern der ganzen Auswertung T(p). R §1, Absatz zu Q′, ist schwer lesbar; gemeint ist die Determinantenbedingung aus §4.1 oben.

# Teil 2: Was sich ergibt (vermutet)

1. **Der Fano-Label-Lift ist auf die übrigen neun Tupel nur teilweise übertragbar (vermutet).** Der Lift selbst (Kern I³, Hebung (9)) ist reine lineare Algebra. Er braucht drei Dinge: die reine Hülle Σ_p p ⊗ W_p* mit der einen Fano-Relation, Nichtpaar-Pfade, die modulo (B*)³ unabhängig sind, und eine Referenz für die Ω-Ausgaberelation. Die beiden ersten Dinge hängen nur an d_Ω = 2, also an C_Y = S_Y und der Blockzerlegung. Sie liegen bei (2,1,2) und (2,1,3) ebenso vor.
   - Bei **(2,1,2)** fehlt das konstante ξ. Bei u = 2 kann ξ beweglich sein, M_j hat dann höheren Grad, und V_H ist womöglich größer als sechs. Ist ξ dort doch konstant, so scheint der Weg von R und Bl fast wörtlich zu gehen, mit einem zusätzlichen Y-Platz bei P = 24 und einer zweiten Referenz in (5).
   - Bei **(2,1,3)** ist c ≥ 3 und die Ausgaberelation dreidimensional. Die Normierung des Koeffizientenraums müsste neu gemacht werden.
   - Bei **(1,2,u)** fehlt C_Y = S_Y, also die Blockbilanz. Der Lift lässt sich nicht direkt anwenden.
   - Bei **(2,2,u)** ist c ≤ 2. Der bewegliche Teil hat mindestens drei Richtungen, das Register würde sehr viel größer, und das Normalenbudget ist 19.

   Ich erwarte daher eine Übertragung höchstens für (2,1,2), vielleicht für (2,1,3), nicht ohne neues Werkzeug für die übrigen sieben.

2. **Der F₄-Spanntest ist breitenunabhängig (vermutet).** Der universelle Spann in D §2.2 hängt nur von (P4) und E = F₄³ ab, nicht von m. Er schließt Rang zwei an einer nichtbinären Farbe aus, sobald die Zeilenformen dort genau eine Relation haben. Das gilt bei 14.7, wie D §2.2 bemerkt; dort trägt die Spezialfarbe nach B §1.1. Vermutlich gilt es auch bei 15.9 und 15.10 im Zweig k_H = 14 mit ρ_H = 1, wenn die Spezialfarbe dort ebenso trägt. Nachgerechnet habe ich das nicht.

3. **Der Multiplikationssatz gilt in jedem Profil mit straffem Kubikkern (vermutet).** D §3.2 braucht nur eine primitive Relation vom Rang drei und ker(H ⊗ P₃ → HP₃) = RP₂. Die Schranken 0, 1, 3 werden über F₂ erreicht (§2.2). Für c-Schranken in anderen Profilen mit dim HP₃ = 10n − 6 wäre er also sofort verwendbar. In 14.7 fehlt diese Voraussetzung wegen der zusätzlichen Kubikrelation.

# Anhang

## A. Programme und Rechenblöcke

Ordner `erkundung/char2-allgemein/opus-gegenlesung-14-8-teil/`. Kein Code aus den Berichtsordnern wird in meine Programme übernommen; deren Programme laufen nur als Prüfer und zum Erzeugen des Vergleichsregisters.
- `f4_rang_zwei.py`: D §2.2 mit eigener GF(4)-Arithmetik und Bitordnung; Kontrollen zu den Bahnen auf PG(2,4), den Nullpunkten und dem Spann ohne (P4).
- `syzygien.cpp`: D §3.2 formal über F₂; b = 2 erschöpfend (2²⁶ Räume), b = 3, 4 je 2·10⁶ Stichproben mit festem Startwert.
- `modelle.py`: R §§1–2 und Bl §2 mit eigener Q′-Bahnenrechnung, eigener Tiefensuche über die Schlüssel, B* direkt, eigenem Brent-Test; Abgleich mit Dots Register (erzeugt von dessen `search.py`, `check.cpp`).
- `bahnen.py`: Bl §2.1, Bahnen der 61 Schlüssel unter GL₃ × GL₂ mit eigener Wirkung und kanonischer Form; Abgleich mit `product-orbits.txt` und `all-rest.txt`.
- `ausgabe.txt`: Ausgabe der vier eigenen Programme.
- `run.sh`: die drei Berichtsprüfer gegen ihre `ref.txt`, dann das Vergleichsregister in einem temporären Verzeichnis, dann die eigenen Programme und der zeichengenaue Vergleich mit `ausgabe.txt`. Mit `--full` zusätzlich `global --full` von Bl in vier Teilen.

Rechenblöcke, je unter 30 Minuten:
1. Die drei Berichtsprüfer: D 0,8 s, R 73 s, Bl 141 s.
2. `f4_rang_zwei.py` (1,4 s), `modelle.py` (Erzeugung 25 s; Abgleich mit Brent-Test auf allen 6478 Tafeln 5 min 43 s), `bahnen.py` (0,3 s), `syzygien.cpp` (12 s).
3. `global --full` über alle 61 Schlüssel, vier Teile parallel: 7 min Wandzeit, kein Schlüssel übrig.
4. Erzeugung von `ausgabe.txt` mit den vier eigenen Programmen: 5 min 28 s.
5. `sh run.sh --full` ganz: 14 min 52 s, Rückgabecode 0. Die drei Prüfer melden „Referenzvergleich: OK“, die eigene Ausgabe ist gleich `ausgabe.txt`, und `global --full` meldet für alle vier Teile 0 hebbare Modelle.

## B. Gelesen

- `CLAUDE.md`, die Auftragsdatei; D, R und Bl ganz; die Programme `search.py`, `check.cpp`, `pairlift.cpp` (R), `reduce.py`, `orbits.py`, `all.cpp`, `global.cpp` (Bl), `check.py` (D, nur Aufruf und Ausgabe).
- Meine Gegenlesung #2010 ganz.
- `chatgpt-f2-architektur.md` §§1.1–1.3; `chatgpt-14-7-ziel-b.md` §§1–2; `chatgpt-bueschel-14-7.md` §§0–3.2.
- `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, nur die Stellen zu (H2), (H4), (K1), (K2), (K8).
- `STATUS.md` und `LOG.md` nur die letzten Einträge.

## C. Verbrauch und Offenlegung

- Fünf Rechenblöcke. Keine Subagenten, keine Fremdmodelle, kein Lean-Lauf.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
