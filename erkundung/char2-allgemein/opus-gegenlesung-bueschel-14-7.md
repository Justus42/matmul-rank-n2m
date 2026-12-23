Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: H-Büschel bei 14.7 (B) und der Rang-drei-Rest R2 (R)

- **Auftrag:** opus-gegenlesung-bueschel-14-7 (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-bueschel-14-7.md`).
- **Lesestand:** `main` bei `b89bf16071f873810b09fc028bb57b1187dbc3a4` („Begleitchat: Büschelbericht zur Restzeile ablegen, Gegenlesungsauftrag“). Das ist der erste Commit, der die Auftragsdatei enthält; seinem Elternteil fehlt sie. Beim Arbeiten stand `main` bei `0558e8a` (Merge #2006). Die beiden Berichte und ihre Programmordner sind dort unverändert.
- **Gegenstand:**
  - **B** = `erkundung/char2-allgemein/chatgpt-bueschel-14-7.md` mit Ordner `chatgpt-bueschel-14-7/`;
  - **R** = `erkundung/char2-allgemein/chatgpt-bueschel-r2.md` mit Ordner `chatgpt-bueschel-r2/`.
- **Eingänge laut Auftrag:** die Restliste aus `chatgpt-14-7-ziel-b.md` (Z) mit der Gegenlesung `opus-gegenlesung-frobenius-ziel-b.md` (#1973) und die Architektur `chatgpt-f2-architektur.md` mit ihrer Gegenlesung (#1994).
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-gegenlesung-bueschel-14-7/`. `run.sh` lässt erst die Prüfprogramme von B und R gegen ihre `ref.txt` laufen, dann das eigene `gegen.py`, und vergleicht dessen Ausgabe mit `ausgabe.txt`. Nur Python-Standardbibliothek, Laufzeit etwa 40 s.
- **Kennzeichnung:**
  - *hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet;
  - *nachgerechnet:* von `gegen.py` oder den Programmen der Berichte ausgerechnet und von mir laufen gelassen;
  - *übernommen:* aus der genannten Datei, von mir nicht neu durchgesehen;
  - *vermutet:* nicht belegt.
- **Bedeutung der Urteile:** „trägt“ heißt, dass ich keinen Fehler gefunden habe. Es ist kein Status.

# Teil 1: Urteil

## 0. Urteile im Überblick

| Prüfpunkt | Gegenstand | Urteil | Art |
|---|---|---|---|
| 1 | B §§1.1–1.2: Spezialfarbensatz (g_v = 0, n_v = 5, k_H = 14 an jeder nichtbinären Farbe), Punktkapazitäten | **trägt.** Ergänzung zur Belegart: K35a an fester Farbe ist nicht der Lean-Satz, folgt aber aus Lemma F (K1) | hergeleitet, nachgerechnet an vier Verfahren |
| 2 | B §2: roher Relationslift (Satz B), Normalendecodierung (2.2), Folgerung u = 1, Gradpreis R2 (§2.3) | **trägt** | hergeleitet, Brent-Identitäten nachgerechnet |
| 3 | B §3: Rang-zwei-Fall, Zulässigkeit der Tensorprojektionen, F₄-Spezialisierung §3.2 | **trägt.** Die Projektionen sind zulässig. §3.2 ist sauber begründet, wenn man K1 und die Spezialisierung des primitiven Liftes ausschreibt (§3.3) | hergeleitet; beide Produktraumtests mit eigener Kodierung nachgerechnet |
| 4 | B §4: Rang drei bei u = 1, Endpunktpreis §4.2, Paarpreis ≤ 24 in §4.4 | **trägt** | hergeleitet; Blockfakten, Rangpreis und Tafel nachgerechnet |
| 5 | R §§1–2: S_alt, Schranke (1), Schluss (2)–(3), Fall h = 6 mit Quotiententest | **trägt mit Korrektur.** Ein Satz in §2.2 stimmt wörtlich nur für die W^*-Räume, nicht kanalweise. Der Schluss bleibt (K2) | hergeleitet; Quotiententafel nachgerechnet |
| 6 | R §§3–5: Fall h = 7, erweiterte Normalendecodierung (9), dim V_a ≤ 1 | **trägt** | hergeleitet; kleine Fakten nachgerechnet |

**Gesamturteil zu 14.7.** In beiden Berichten habe ich keinen mathematischen Fehler gefunden. Zusammen schließen sie alle vier Restzeilen von Z §3.2 aus:
- R1a, R1b, R1c: Rang zwei nach B §3, Rang drei nach B §§4.4–4.5;
- R2: Rang zwei (auch Rang drei mit Rang zwei an ω) nach B §3.2, Rang drei nach R.

Damit fällt das Profil 14.7 von ⟨3,2,14⟩ über F₂ unter den übernommenen Eingängen. Das ist mein Leseergebnis, kein Status. Die Eingänge, die ich nur übernommen habe:
- die Profilzahlen und die Restliste von Z (§§0, 2.1–2.3, 3.2), die ich in #1973 gegengelesen habe, insbesondere c = 4 bei R1 mit Rang drei, j ≤ 1 bei Rang drei und die Graphpaar-Tafel;
- (G1)–(G3) der Architektur mit k_H = m = 14 und der einzigen Relation (#1994);
- Lemma F (`opus-binaerer-schritt-m10-12.md` §1), Θ und Normalenrang 3n − s (`chatgpt-restprofile-9-11.md` §0);
- die Fehlertripel und ℓ₀ wie in Z;
- (H2) und (K1) aus `fable-beweisarchitektur-m13.md` sowie die Graphpaar-, Einzel- und Dreierzerlegung der Paarzahl-Gegenlesung §4.

Zwei Stellen verlangen eine Ergänzung im Text, nicht in der Mathematik: K1 (Belegart von K35a an fester Farbe) und K2 (R §2.2 im W^*-Sinn lesen). Die Programme beider Berichte laufen und geben ihre Referenzausgaben zeichengleich wieder. Die tragenden Zählungen habe ich in `gegen.py` mit eigener Kodierung und eigener Körperarithmetik nachgebaut (Anhang A). Sie stimmen Zahl für Zahl.

## 1. Prüfpunkt 1: B §§1.1–1.2

### 1.1 Spezialfarbensatz

**Hergeleitet.** Jeder Eingang der Rechnung in B §1.1 gilt punktweise an einer festen nichtbinären Farbe v. Das ist die eigentliche Frage, denn die übernommenen Sätze sind teils für die generische Farbe formuliert.
- dim K′ = 27: K′ ist der Raum der rohen Ausgaberelationen. Das ist eine Brent-Folgerung ohne Farbe.
- S(v) ⊆ K′: die Diagonale v·J₂v verschwindet in Charakteristik zwei. Das gilt an jedem v.
- dim J(v) = m an jedem v ≠ 0 und die Formel ρ_J = 3m − dim S: lineare Algebra an fester Farbe.
- Normalenrang dim Δ(H³) = 3n − s mit Kern W: Die Θ-Injektivität, die dafür gebraucht wird, folgt an fester Farbe direkt aus Brent. Für jedes G gilt Σ_t Θ(j)_t C_t = det(w, v)·G′. Das habe ich in der Form (A2) unten an echten Verfahren nachgerechnet.
- Der Kern von T ⊗ P₁ → J ⊗ P₂ ist ≅ H: das ist der Koszul-Schritt, ebenfalls punktweise.
- Lemma F: Der Beweis braucht nur κ = (v^{[2]})ᵀw ≠ 0 und λ_{0,t} ≠ 0. Beides gilt an jedem nichtbinären v nach geeigneter äußerer Basiswahl. Das habe ich in #1973 und `opus-binaerer-schritt-m10-12.md` §§1–2 so gelesen.
- n_v ≥ 5 und dim S(v) ≤ 27: Halbstetigkeit polynomialer Ränge.

Die Rechnung selbst ist richtig:
- 42 ≤ 39 − 3g + n und 3n ≤ 15 + g geben 3(3 + 3g) ≤ 3n ≤ 15 + g, also 8g ≤ 6. Damit g = 0, n = 5, h* = 0.
- k = 1 und d + e = 2 aus dim S = 27.
- Mit (G1) und (G2) folgt k_H(v) = 14 und L = 27.

**Ergänzung K1 (Belegart).** B §3.2 benutzt „K35a verhindert Rang eins“ an der festen Farbe ω. Der Lean-Satz `degree_one_independent` in `erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean` ist eine Aussage im bewegten Rahmen, denn er braucht eine Parameterableitung. An fester Farbe gilt K35a trotzdem, und zwar aus Lemma F: Aus c(a_t)h_t = 0 für alle t folgt durch Quadrieren Σ_i c_i² a_{i,t}² h_t = 0. Lemma F (Direktheit von J ⊕ a₁²J ⊕ a₂²J) gibt dann c_i²h = 0 für jedes i, also c = 0 oder h = 0. B sollte diese Herleitung nennen, statt K35a als übernommenen Satz zu führen.

**Nachgerechnet** (`gegen.py`, Teil A). An vier echten binären Verfahren (⟨3,2,16⟩ mit r = 79, ⟨3,2,17⟩ mit r = 84, ⟨3,2,5⟩ mit r = 25 und ⟨3,2,6⟩ mit r = 30, die letzten beiden mod 2) habe ich an v = (1, ω) in GF(2¹⁶) den Rang von J + a₁²J + a₂²J berechnet. Er ist jedes Mal 3m. Dort stimmen auch n und k_H an (1, ω) mit den generischen Werten überein. Das ist ein Beispiel für den Satz, kein Beweis für 14.7.

### 1.2 Punktkapazitäten

**Hergeleitet.**
- dim S(v)|_Y = 27 − u, weil K fest und die Normierung auf Y invertierbar ist.
- C(v)|_Y ⊆ der Spezialisierung des generischen C|_Y. Der Rang einer polynomialen Matrix steigt bei Spezialisierung nicht. Mit S|_Y ⊆ C|_Y folgt Gleichheit. Für R2 stimmt die Zahl 43 − (19 − 1) = 25 = 27 − 2.
- Die injektive Abbildung F₀ → ⊕_P A_P/D_P folgt aus der einzigen Relation der sieben Fano-Quadriken (nachgerechnet: Rang 6, einzige Relation die Summe aller sieben) und dem Trennen der Punkte durch Grad drei (übernommen aus Z §2.3).
- Die Kapazitätsbilanz: Σ_P dim A_P = 7·(5 − 1) = 28 bei Rang R ≥ 2. Für R1 mit u = 1 und Rang zwei ist das Defizit 28 − 26 = 2 ohne Nullpunkt, mit binärem Nullpunkt (dort dim A_P = 5) 29 − 26 = 3. Da das Defizit mindestens dim F₀ = 3 sein muss, braucht R1 im Rang-zwei-Fall einen binären Nullpunkt, und dann gilt A_P = D_P + F₀ an jedem P. Für R2 (27 − 2 = 25) ergeben sich Defizit 4 mit und 3 ohne binären Nullpunkt, also höchstens eine freie Lücke.

**Urteil:** trägt, mit der Ergänzung K1.

## 2. Prüfpunkt 2: B §2

**Hergeleitet.**
- **(2.2).** Ich habe (2.2) direkt aus Brent hergeleitet, und zwar in der stärkeren Form Σ_t ((Gρ_t(v)) × (A_t w))_i C_t = det(v, w)·(e_i × G) für jedes G, nicht nur für G ∈ H(v). Für G ∈ H(v) ist Gρ_t(v) = η_t ℓ_t(v), und ℓ_t(v) × ℓ_t(w) = det(v, w) N_t. Das gibt (2.2).
- **(2.1).** Die Zeilenrelation, auf ρ_t(v) angewandt, gibt ℓ_t(v)ᵀg_t(v) = 0. Auf Ω hat A_t Rang zwei, also A_tᵀg_t ∈ F·J₂v. Die Zeile g_tᵀℓ_t(v)^{[2]} = Δ(v)ξ_t habe ich ausgerechnet. Sie braucht die Binarität von A_t.
- **Satz B.** Die ε-Kontraktion mit r_ν ist richtig. Der Spurterm δ_{pj} rᵀG fällt durch die Zeilenrelation weg. Links steht N_t × g_t = ξ_t ℓ_t(v): mit den Spalten a₀, a₁ von A_t ist (a₀ × a₁) × g = a₁(a₀·g) + a₀(a₁·g), und (2.1) gibt a₀·g = ξ_t v₁, a₁·g = ξ_t v₀, zusammen ξ_t(v₀a₀ + v₁a₁) = ξ_t ℓ_t(v).
- **u = 1.** ξ ist eine feste binäre Gerade, also sind die M_j homogene lineare binäre Polynome. Sie sind Transporterpolynome, weil sie generisch in H liegen. Teilerfremde Komponenten von ℓ_t geben g_{t,j} linear. Die Primitivität (kein gemeinsamer linearer Faktor) folgt aus der Unabhängigkeit der 3c konstanten Zeilenformen. Der Zusatz zum Grad (Minimalindizes (0,0,0,0,1) bei c = 4) ist richtig.
- **§2.3, Kandidatenmatrix.** Die Zeilen haben Grad höchstens drei. Bei Rang eins ist der primitive Kernerzeuger vom Grad ≤ 3. Der Fall „voller Kern“ gibt eine konstante Frobenius-Gerade.
- **§2.3, weiterer Gradpreis.** Für jedes G liegen die Koeffizienten von W_G(z) in K, das ist wieder Brent (nachgerechnet als (A3): die z-Diagonale verschwindet). Dass sie in U_r³ liegen, braucht ℓ₀ = 0 auf Y (übernommen, Fehlertripel). D ist fest. Die Auswertung K₁ → Syzygien an v hat den Kern (v × z)K₀, also dim K₁ ≤ j + dim K₀, und dim K₀ ≤ j, zusammen ≤ 2j. Die Minimalindexschranke habe ich über komplementäre maximale Minoren nachvollzogen. Sie gibt c = 3 ⇒ (1,1) mit K₁ = P₁k, und c = 4 ⇒ 1 oder 2.

**Nachgerechnet** (`gegen.py`, Teil A, an den vier Verfahren über GF(2¹⁶) mit Zufallsfarben):
- (A1): Σ_t ((A_t y) × (Gρ_t(z)))_i C_t = det(y, z)(e_i × G) für beliebiges G;
- (A2): Σ_t ((A_t y)·(Gρ_t(z))) C_t = det(y, z) G (Θ-Decodierung);
- (A3): die Diagonale von W_G verschwindet für beliebiges G;
- (2.2) mit η_t an einer generischen Farbe für eine Basis von H(v).

Alle bestehen.

**Urteil:** trägt.

## 3. Prüfpunkt 3: B §3

### 3.1 R1, Rang zwei (B §3.1)

**Hergeleitet.**
- (P): Aus XT₁ = YT₂ und (B) folgt xJ = yK = (x + y)I = ξΔ. Das habe ich ausmultipliziert. Alle drei Ausdrücke reduzieren sich auf x²g₁ + y²g₂, und das ist g_tᵀℓ_t(v)^{[2]} = ξ_tΔ aus §2 in den Koordinaten X, Y.
- Unabhängigkeit von j, k, i: Ihre Y-Werte haben disjunkte Träger, nämlich die Punkte mit X = 0, mit Y = 0 und mit X = Y. Wegen A_P = D_P + F₀ (aus §1.2) ist jeder dieser Werte an einem der zugehörigen Punkte ungleich null.
- **Zulässigkeit der Projektionen.** Projiziert man links auf die zwei Formen X, Y und rechts auf die d unabhängigen Koeffizientenformen, so wird ⟨3,2,14⟩ zu einem Tensor, dessen C-Abflachung genau die Scheiben von ⟨2,2,d⟩ (mit gekreuzter innerer Identität) als Bild hat. Jede Scheibe ist eine Summe Σ_t c(C_t)·(projiziertes A_t) ⊗ (projiziertes B_t). Die tatsächlichen Produkte erfüllen (P) mit rechter Seite ξ_tΔ ∈ {0, Δ}. Also muss der Spann aller zulässigen Produkte jede Zielscheibe enthalten. Das ist eine notwendige Bedingung und genau der Test. Produkte mit Projektion null tragen nichts bei und schaden nicht.
- Die Modellreduktion über die 2825 Unterräume L ≤ F₂⁶ ist richtig. Der Basiswechsel im Bildraum ändert den Tensorrangtest nicht.

**Nachgerechnet.** Mein eigener Test (`gegen.py`, Teil B) arbeitet mit natürlicher Indizierung, eigener Unterraumaufzählung und eigener Modellkonstruktion. Den generischen Rang drei prüfe ich durch Auswertung an vier Punkten von GF(2¹⁶). Ergebnis: Modelle nach d = 3, 4, 5, 6: 1248, 644, 63, 1, zusammen 1956. Kein Modell überlebt. Das ist zeichengleich mit B.

### 3.2 F₄-Spezialisierung (B §3.2)

**Hergeleitet.**
- Bahnen: GL₃(F₂) hat auf PG(2,4) genau zwei Bahnen, mit 7 und 14 Punkten (nachgerechnet). Der nichtbinäre Nullpunkt hat die Normalform e₁ + ωe₂, und die Formen X = (ω, 1, 0), Y = (0, 0, 1) annihilieren ihn.
- Gruppengrößen: In Modus 0 hat jede der drei Gruppen zwei binäre Punkte. In Modus 1 haben sie 1, 3 und 1 Punkte. An den übrigen zwei binären Punkten können mehrere Formen zugleich ungleich null sein. Das schadet nicht, denn für die Unabhängigkeit genügen die drei Gruppen.
- Nichtverschwinden der Formen: Im R2-Zweig ist höchstens ein Punkt nicht voll (§1.2). In Modus 0 hat jede Gruppe also einen vollen Punkt. In Modus 1 gibt es nach §1.2 keinen Verlust. Damit sind j, k, i über F₄ unabhängig.
- (P4) folgt aus XT₁ = YT₂ und der Transporterdefinition allein. Die beiden F₄-Gleichungen ergeben vier binäre Gleichungen am rechten Faktor. Hier wird der linke Faktor nicht projiziert. Alle 63 binären A behalten, Ziel ⟨3,2,d⟩ mit gekreuzter Identität.

### 3.3 Ist die Spezialisierung an ω sauber begründet?

**Hergeleitet.** Ja, mit zwei Sätzen, die B nicht ausschreibt.
1. An ω gilt nach §1.1 dim H(ω) = 5 = n. Der Rang der definierenden Matrix fällt dort also nicht. Dann spezialisiert eine saturierte polynomiale Basis von H zu einer Basis von H(ω), und der primitive Relationslift (B) spezialisiert zu einer Relation ungleich null zwischen den Zeilen von H(ω). Wegen k_H(ω) = 14 ist das bis auf einen Skalar die einzige Relation R(ω).
2. Rang R(ω) ≤ 2 folgt aus den Minoren, wenn R generisch Rang zwei hat. Rang R(ω) ≥ 2 folgt aus K35a an ω, also aus Lemma F (K1).

Damit muss jedes Verfahren mit R vom Rang zwei an ω den Test bestehen, gleich ob R generisch Rang zwei oder drei hat.

**Nachgerechnet.** Mein eigener F₄-Test (`gegen.py`, Teil C) mit eigener GF(4)-Tafel gibt je Modus: 1080, 630, 63, 1 Modelle, zusammen 1774, und kein Überlebender. Das ist zeichengleich mit B.

**Urteil:** trägt. Die Projektionen sind zulässig, und die F₄-Spezialisierung ist mit §3.3 und K1 sauber begründet.

## 4. Prüfpunkt 4: B §4

**Hergeleitet.**
- **(4.1)** folgt aus M_j = P_jG(v) + Σ_ν r_{ν,j}(v)C_ν und der Spurrelation. c = 4 kommt aus Z §2.2 (R1, Rang drei ⇒ j ≤ 1 ⇒ c ≥ 5 − j ≥ 4; c ≤ 4). Übernommen.
- **§4.1.** Mit (2.2) liegen alle e_i × G in W, auch für die Koeffizienten. Also dim Alt·H^Σ ≤ 17 < 18, und (4.2) folgt.
  - Unabhängige u₀, u₁: Die Blockrechnung gibt r_{ν0}|_{P^⊥} = (a_ν, 0) und r_{ν1}|_{P^⊥} = (0, a_ν). Der Ebenenanteil von (4.1) ist dann a_ν(v₀, v₁), die Relation hat Rang ≤ 2. Nachgerechnet (D1): unter allen 2¹⁸ Blockpaaren mit e₁ × M₀ + e₂ × M₁ alternierend (4096 Treffer) verletzt keines diese Form.
  - Abhängige u₀, u₁: u × M alternierend ⇔ M = aI + uyᵀ. Nachgerechnet (D2) für u = e₃ über alle 512 Blöcke.
- **§4.2, Endpunktpreis.** Schritt für Schritt:
  - Unter P(u) = 0 zwingen (4.1), (4.3) und die unabhängigen Zeilenformen r_ν(v*) = a_νP, also M_j(v*) = P_j·u y*ᵀ.
  - Auf T = {ξ_t = 1} haben die C_t nur die Summenrelation, weil u = 1.
  - Σ_{t∈T} ℓ_t(v*) ⊗ C_t = u ⊗ (Py*) ≠ 0. Modulo ⟨u⟩ haben alle ℓ_t(v*) denselben Rest. Nicht alle sind gleich, also kommen genau a und a + u vor. Beide sind nicht null, weil Ω aus Rang-zwei-Matrizen besteht.
  - M_j(v*)ρ_t(v*) ∈ ⟨u⟩ ∩ ⟨ℓ_t(v*)⟩ = 0, also g_t(v*) = 0 auf T. Das widerspricht A_tᵀg_t(v*) = J₂v* ≠ 0 aus (2.1).
  Ich habe keinen Fehler gefunden.
- **§4.3, Normalform.** Q₀, Q₁ proportional; die Kreuzbedingung erzwingt abhängige u; der Endpunkt liegt am Nullpunkt von Q; P(u) = 1. Die Normalform ist richtig.
- **§4.4, Paarpreis.**
  - Reine Pfade liegen in W_p^*: Die Transporterbedingung ist linear auf dem ausgewerteten Produktspann. Die (H2)-Paarprodukte haben die Form Pαᵀ ⊗ βyᵀ, und ihre Auswertung ist ein Vielfaches von p ⊗ y. Also gilt G(v)y ∥ p für jedes Element des Spanns, auch wenn die Paare nicht in der gegebenen Basis stehen.
  - Die Tafel dim W_p^* und der Schnitt l ∈ ker(a, b, c, d, e), t = v₁ f·l sind richtig.
  - dim B^* = 24 + rank(a, b, c, d, e) − L und der Rangpreis rank ≤ L sind richtig.
- **§4.5, R1c.** Die 24 Graphpaare spannen B^E = B^*. Die drei Dreierwerte liegen in p₀ ⊗ p₀ ⊗ A_{p₀} (Dimension 4). B^* enthält schon p₀ ⊗ p₀ ⊗ D^*_{p₀} (Dimension ≥ 3). Höchstens 1 < 2 neue Dimension. Der Widerspruch steht. Die Dreierblock-Zerlegung und dim S|_Y = 26 sind übernommen.

**Nachgerechnet** (`gegen.py`, Teil D):
- D3: rank(a, b, c, d, e) ≤ L erschöpfend über alle 1 036 110 Labeltupel unter der Rang-drei-Bedingung; das Maximum von rank − L ist 0.
- D4: für 1489 zufällige Normalformen (davon ein Drittel mit f ∈ {0, a, b}) habe ich W_p^* direkt als Kern in F₂¹⁴ und B^* direkt als Spann in A ⊗ X ausgerechnet. Tafel und Formel 24 + rank − L stimmen jedes Mal; das Maximum von dim B^* ist 24. Das ist eine Stichprobe, die Herleitung trägt allein.

**Urteil:** trägt.

## 5. Prüfpunkt 5: R §§1–2

**Hergeleitet.**
- **(1).** e_i × G ∈ W ⊗ F für G ∈ H(v), und die Bedingung ist binär-linear, also gilt sie für alle Koeffizienten. dim S_alt ≥ 3h − 17.
- **T, (2), (3).** E ist injektiv, weil k_H = 14. dim T = 3h − 14. p × U ∈ T_F, weil p·Σ_i (u_i × G_i) = 0. Rang ≤ 2, weil alle p × u_i in p^⊥ liegen. (3) ist die Bedingung, dass die V-Seite in H(v) liegt. Richtig.
- **§1.2, h.** h ≥ 6 aus c ≤ 4. Bei c = 3 gibt B §2.3 W(V) ⊆ P₂(z)·k mit Kern H₀, also h ≤ c + 3 = 6. Bei c = 4: linearer Generator h = 6, quadratischer h ∈ {6, 7}. Richtig.
- **§2.1, h = 6.** Ein U ∈ S_alt vom Rang ≥ 2 gibt ein p mit p × U(q) = 0 und p × U ≠ 0, also eine Relation vom Rang ≤ 2 in A* ⊗ H(v). Widerspruch. Also U = a ⊗ G_*, G_* = a y_*ᵀ, und q(G_*) ≠ 0. Richtig.
- **§2.2, Quotiententest.**
  - Die Reinheitsbedingung gilt auf ganz V, nicht nur auf H(v), denn sie ist für alle generischen Farben erfüllt, also für den Koeffizientenspann.
  - T′ = Bild von T nach Weglassen der G_*-Spalte. dim T = 4, T ∩ (A* ⊗ G_*) = a^⊥ ⊗ G_* hat Dimension 2, also dim T′ = 2. (4) ist richtig.
- **§2.3.** Die Fälle (1,1,1) und (1,1,2) sind richtig. Im zweiten Fall zeigt die Hebung a_i ⊗ L′_i ∈ T, und die Relation in A* ⊗ H(v) hat w ∈ span{a₁, a₂}, also Rang ≤ 2.

**Korrektur K2.** R §2.2 sagt: „Der Spann der reinen Pfade, geschnitten mit A ⊗ X₀, ist aus reinen Pfaden in X₀ erzeugt.“ Kanalweise, also für die tatsächlich vorkommenden Paarvektoren, stimmt das nicht ohne Weiteres: Eine Summe von Paaren mit y_*(y) ≠ 0 kann in A ⊗ X₀ landen, ohne selbst ein Paar zu sein. Richtig ist die Aussage für die vollen Räume W_p^* (wie in B §4.4): B^* = Σ_p p ⊗ W_p^*, und B^* ∩ (A ⊗ X₀) hat Dimension B₀, denn die Beiträge mit y_*(y) ≠ 0 kommen nur bei p = a vor und bilden höchstens eine Dimension modulo A ⊗ X₀. Mit β ≤ dim B^* ≤ B₀ + 1 folgt B₀ ≥ 24, also derselbe Test. Der Schluss bleibt. Der Satz sollte so umformuliert werden.

**Nachgerechnet** (`gegen.py`, Teil E, eigene Unterraumaufzählung, direkte Spanne in A ⊗ A ⊗ F₂⁵):
- 2778 unabhängige Paare L, M mit d′ ≤ 5; (4) stimmt bei jedem.
- B₀ ≥ 24 genau in drei Klassen:
  - d′ = 1, B₀ = 25, Ränge (1,1,1): 42;
  - d′ = 2, B₀ = 24, Ränge (1,1,1): 7;
  - d′ = 2, B₀ = 24, Ränge (1,1,2): 126.
- Das ist zeichengleich mit R.

**Urteil:** trägt mit Korrektur (K2).

## 6. Prüfpunkt 6: R §§3–5

**Hergeleitet.**
- **§3.** dim S_alt ⊗ F ≥ 3·7 − 17 = 4. S_i = ker(U ↦ U(q_i)) hat Dimension ≥ 1. S₁ ∩ S₂ = 0, sonst gibt (2)–(3) eine Relation vom Rang ≤ 2. Jedes S_i hat nur Elemente vom Rang ≤ 1 (Wahl von p parallel zum anderen U(q_j)). Richtig.
- **§4.1.** Index zwei braucht dim K₁ = 2 (Minimalindexschranke aus B §2.3). Mit dim K₁ ≥ 2 dim K₀ und j ≤ 1 folgt dim K₀ = 1 und K₁ = P₁k, also (6). Die Koordinaten k_t ∈ {0, N_t}, weil k_t beide Spalten von A_t annulliert. (7) folgt, weil die Zeilen von k in U_r liegen. Der Spann der N_t auf I ist ≤ 2, weil dim U_r = 2.
- **§4.2.** G B_tᵀJ₂ = A_t M_t(G) auf I. Die Abbildung M ↦ det(z, Mz) hat genau die Skalare als Kern (nachgerechnet). Daraus (8). (9): Auf H(v) ist η_t = a_t + μ auf I und a_t sonst. Die μ-Korrektur Σ_{t∈I} N_{t,i} μ C_t verschwindet nach (7). Beide Seiten sind binär-linear in G, also gilt (9) auf V und V_F. Richtig.
- **§4.3.** Rang-eins-G hat a_t = 0 außerhalb I. Der Spann von e_i × G ist zweidimensional, also hat der N-Spann auf I Dimension genau 2. Das Bild von G B_tᵀJ₂ liegt in allen im A_t, deren Schnitt eine binäre Gerade ⟨a₀⟩ ist. Richtig.
- **§4.4.** Ein einziger Eigenwert λ auf I gäbe mit (7) e_i × G = 0. Also zwei verschiedene Eigenwerte. Die Eigenlinien sind binär, weil A_t binär und injektiv ist und das Bild auf ⟨a₀⟩ liegen muss. Damit ist p_G eines der drei Produkte in (10) (nachgerechnet: genau drei binäre Quadriken haben zwei verschiedene binäre Wurzeln). p ist auf V_a injektiv, weil nichtnullige Elemente von H₀ ⊗ F Rang drei haben (3c unabhängige Zeilenformen). Ein linearer Raum über dem unendlichen Körper F der Dimension ≥ 2 liegt nicht in drei Geraden. Also dim V_a ≤ 1.
- **§5.** Zwei unabhängige Rang-eins-Syzygien aus S₁ und S₂ gegen höchstens eine Gerade. Widerspruch.

**Urteil:** trägt.

## 7. Korrekturen

| Nr. | Stelle | Art | Inhalt |
|---|---|---|---|
| K1 | B §1.1, §3.2 | Belegart | K35a an fester nichtbinärer Farbe nicht als Lean-Satz zitieren (der ist im bewegten Rahmen), sondern aus Lemma F herleiten: c(a)h = 0 ⇒ Σ c_i²a_i²h = 0 ⇒ c = 0. Ebenso die Punktweisigkeit von Θ-Injektivität und Normalenrang ausdrücklich nennen. |
| K2 | R §2.2 | Formulierung | „Spann der reinen Pfade ∩ A ⊗ X₀ ist aus reinen Pfaden in X₀ erzeugt“ im W^*-Sinn lesen: dim(B^* ∩ A ⊗ X₀) = B₀ und β ≤ dim B^* ≤ B₀ + 1. Der Test B₀ ≥ 24 bleibt. |
| K3 | B §3.2 | Ergänzung | Die Spezialisierung der einzigen Relation an ω ausschreiben: dim H(ω) = 5 gibt eine Basisspezialisierung, der primitive Lift spezialisiert zu R(ω) ≠ 0 (§3.3 oben). |

Keine Korrektur ändert ein Ergebnis. Keine Restzeile wird wieder offen.

# Teil 2: Was sich ergibt (vermutet)

1. **Relationslift und Normalendecodierung sind breitenunabhängig (vermutet).** (2.2) gilt in der Form Σ_t ((Gρ_t(v)) × (A_tw))_i C_t = det(v, w)(e_i × G) für jedes G und jede Breite. Satz B braucht nur eine einzige H-Relation und den festen Ausgabekern U_r. Beides gibt die Architektur auch bei 14.8 (k_H = 14, n = 5) und, wo k_H = m gilt, bei den C₁₂-Resten. Ich vermute, dass B §2 als ein allgemeines Lemma (ohne Profilzahlen) formulierbar ist und dass die Fallanalysen, die heute Grad und Träger von ξ unterscheiden, dort durch dieses Lemma kürzer werden. Für 14.3 ist das unklar, weil die Bewegung dort nicht erzwungen ist (3n ≤ m) und eine einzige Relation nicht gegeben ist.

2. **Die Spezialfarbe ist profilgebunden (vermutet).** Die Rechnung 8g ≤ 6 in B §1.1 benutzt dim S = 27, n = 5 und m = 14. Bei 14.8 ist d = 2. Dann ändern sich die Fehlerbudgets und die Punktkapazitäten §1.2, und ob der Satz „gleicher Rang an jeder nichtbinären Farbe“ dort gilt, muss neu gerechnet werden. Bei 14.3 (n = 4) gibt dieselbe Ungleichung zwar g = 0, aber n_v ≤ 5 erlaubt einen Sprung von 4 auf 5 an Spezialfarben. Der F₄-Test ist dann ohne weiteres Argument nicht anwendbar. Bei C₁₂ (n = 4) gilt dasselbe. Ich habe keine dieser Zahlen nachgerechnet.

3. **Der alternierende Kern ist der stärkste Kandidat für 14.8 (vermutet).** R braucht drei Dinge: im Λ ⊆ W mit dim W < 3h, eine einzige generische Relation vom Rang drei (k_H = m) und den Paarpreis β. Bei 14.8 könnten alle drei vorliegen, aber dim W = |Ω| − u und β sind andere Zahlen, und die Ungleichungen in R §§1.2 und 3 hängen daran. Bei C₁₂ mit n = 4 ist h kleiner und 3h − dim W vermutlich negativ, dann liefert (1) keinen Kernvektor. Der Teil (2)–(3) ist reine lineare Algebra und sollte sich unabhängig von den Zahlen als kurzes Lemma formalisieren lassen.

# Anhang

## A. Programme und Rechenblöcke

Ordner `erkundung/char2-allgemein/opus-gegenlesung-bueschel-14-7/`:
- `gegen.py`: eigene Prüfungen, nur Standardbibliothek, eigene Kodierungen, GF(2¹⁶) mit dem Modulpolynom x¹⁶ + x¹² + x³ + x + 1, ω = Element der Ordnung 3, eigene GF(4)-Tafel. Kein Code aus den Ordnern der Berichte. Teile:
  - **F:** Bahnen von GL₃(F₂) auf PG(2,4) (7, 14); Fano-Quadriken (Rang 6, einzige Relation alle sieben); Kern von det(z, Mz) (Null und Einheit); binäre Quadriken mit zwei binären Wurzeln (drei).
  - **D:** D1, D2 erschöpfende Blockfakten; D3 erschöpfender Rangpreis; D4 Stichprobe für Tafel und dim B^*.
  - **E:** R §2.2, 2778 Paare, Tafel 42 / 7 / 126.
  - **B:** B §3.1, 1956 Modelle, kein Überlebender.
  - **C:** B §3.2, je Modus 1774 Modelle, kein Überlebender.
  - **A:** Brent-Identitäten (A1)–(A3), (2.2) mit η_t, n und k_H generisch und an (1, ω), Lemma F an (1, ω), an `erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json`, `3x2x17-r84-gf2.json`, `verfahren/3x2x5-r25-hk71.json` und `verfahren/3x2x6-r30-hk71.json` (die letzten beiden mod 2; beide bestehen die binäre Brent-Prüfung).
- `ausgabe.txt`: Ausgabe von `gegen.py`.
- `run.sh`: lässt `../chatgpt-bueschel-14-7/run.sh` und `../chatgpt-bueschel-r2/run.sh` laufen (je Referenzvergleich mit ihrer `ref.txt`), dann `gegen.py` mit PYTHONSAFEPATH=1, und vergleicht mit `ausgabe.txt`.

Rechenblöcke:
1. Prüfer von B (`run.sh`, PYTHONSAFEPATH=1): Rückgabecode 0, zeichengleich mit `ref.txt`, 28,7 s. Prüfer von R: Rückgabecode 0, zeichengleich, 0,75 s.
2. `gegen.py`: Rückgabecode 0, „all checks passed“, etwa 13 s; danach `run.sh` ganz: etwa 37 s, alle drei Vergleiche gleich.

Durchgesehen habe ich außerdem den Code von `pencil.py` und `gf4general.py`: die Kodierung der rechten Seite Δ = [0, 1, 1, 0], das Kreuzen der inneren Identität im Ziel (A-Bit (r, 0) mit B-Bit d + j, A-Bit (r, 1) mit B-Bit j), X und Y je Modus und (P4) als vier binäre Gleichungen. Ich habe keinen Fehler gefunden.

## B. Gelesen

- `CLAUDE.md`, die Auftragsdatei, B und R ganz, die Programmordner beider Berichte.
- `chatgpt-14-7-ziel-b.md` ganz; `opus-gegenlesung-frobenius-ziel-b.md` ganz.
- `chatgpt-f2-architektur.md` §§1.1–1.3; `chatgpt-restprofile-9-11.md` §0.
- `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2.
- `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§0, 3, 4, 6.1; `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §§1–4.
- `erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean` (nur `degree_one_independent`).
- `versuche/V-A10-A11-parameterbueschel.md`.

## C. Verbrauch und Offenlegung

- Zwei Rechenblöcke, je unter 30 Minuten. Keine Subagenten, keine Fremdmodelle, kein Lean-Lauf.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
