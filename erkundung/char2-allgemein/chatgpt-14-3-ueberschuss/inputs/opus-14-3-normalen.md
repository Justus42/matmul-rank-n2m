Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3: Normalendirektheit und Punktpreis an den offenen Zweigen bei ⟨3,2,14⟩ über F₂

Auftrag `auftrag-opus-14-3-normalen.md`. Lesestand: `6911ef0` (Merge von Pull Request #2074). Grundlage sind die Sätze A (Normalendirektheit) und B (Punktpreis) aus `chatgpt-14-3-acht.md` (im Folgenden „Dot“) und meine Berichte `opus-14-3-theta.md`, `opus-14-3-theta-zwei.md`, `opus-14-3-kappa.md`, `opus-14-3-h3.md`, `opus-14-3-acht.md` (im Folgenden „theta“, „theta-zwei“, „kappa“, „h3“, „acht“).

Belegarten: *hergeleitet* heißt eigene Herleitung in diesem Text. *nachgerechnet* heißt mit `opus-14-3-normalen/normalen.py` gerechnet; `opus-14-3-normalen/run.sh` ruft alle Blöcke auf. *übernommen* heißt aus der genannten Datei, hier nicht neu abgesichert. *vermutet* heißt nicht belegt. Jeder Ausschluss, der A oder B benutzt, ist in der Tafel mit „an A“ bzw. „an B“ markiert. Die Gegenlesung von A und B steht aus und ist nicht Teil dieses Auftrags.

## Ergebnis in Kürze

- **Werkzeug (§2).** B braucht nicht die volle Direktheit der 21 Farb-Punkt-Hüllen und nicht das Budget Σ dim M_{c,R} ≤ 24. Es genügt, dass die drei *Farbhüllen* U₀, U₁, U₂ direkt liegen. Unter A gilt stets Σ_c u_c ≥ 24, und Direktheit heißt genau Σ_c u_c = 24. Bei θ = 1 ist das gleichwertig mit Σ_c κ_c = 4, wobei κ_c = dim(D_c ∩ A ⊗ K). Dann gilt O ≤ 2 min_c (u_c + s_c) ≤ 16. Mit Injektivität von α folgt |Ω| ≤ 16.
- **H2 (b) mit {7, 8, 9} und {7, 7, 10}: ausgeschlossen (an A, an B).** Die Schranken summieren zu 24, Gleichheit ist erzwungen, die K-Anteile sind bekannt, α ist injektiv. Das kleinste u_c ist 7, also O ≤ 14 < 16. Mit Dot §4 für (8, 8, 8) und kappa für H2 (a) ist **H2 ganz ausgeschlossen** (unter A und B, ungeprüft).
- **H3b, die übrigen Zeilen „billig / billig“: ausgeschlossen (an A, an B).** Dot hat (9, 8, 6) und (11, 6, 6) erledigt. Die Zeilen (10, 7, 6), (9, 7, 7) mit billigem c₀ und billigem d und (9, 6, 8), (9, 7, 7), (10, 6, 7) mit zwei billigen Kollisionen in c₀ fallen ebenso: O ≤ 14 bzw. 12 < 17. Mit h3 §3.2 ist **H3b ganz ausgeschlossen** (unter A und B, ungeprüft).
- **Neu: Paketkollision vom Rang 2 bei π′ = 4, (0,1,1), θ = 1: ausgeschlossen (an A, an B)**, in H3a wie in H3b. Sie allein liefert κ_{c₀} ≥ 4, also Σκ = 4 und Direktheit.
- **H3a mit kollinearer oder voller Paketkollision, Rest κ_out ≥ 10 bzw. ε = 1: offen.** Es fehlen genau zwei Dimensionen K-Anteil (Σκ ≥ 2 bekannt, 4 nötig). Ohne Direktheit greift B nicht.
- **H4 (θ = 2), H5 (π′ = 3), H6 (π′ = 1, 2): offen.** Bei H4 fehlt die Direktheit (Σκ = 5 nötig, nicht erzwungen), bei h = 5, 6 zusätzlich die Diagonalform. Bei H5 fehlt die Binarität von ℰ, bedingt fiele die Rang-2-Kollision. Bei H6 gibt selbst Direktheit nur O ≤ 16 = |Ω| in den Tupeln mit s = 1.
- **13.3 und 15.3 (θ ≥ 1):** A und B übertragen sich formal, Direktheit braucht Σκ = 2m − 25 + θ. Bei 13 genügt eine einzige billige kollineare Kollision; der Punktpreis schließt dann aber nur s ≥ 3 aus. Bei 15 bräuchte man Σκ = 6; dann fiele jedes Tupel mit s ≥ 1. Unmittelbar anwendbar ist es dort nicht (§10).

## Tafel

Spalten (1)–(4) sind die vier Voraussetzungen des Auftrags: (1) Normalen spannen A* ⊗ M, (2) Budget bzw. Direktheit der Farbhüllen, (3) Hüllen nur R ⊗ R ⊗ M_{c,R}, (4) α injektiv, auch bei α = 0.

| Zweig | Fall | (1) | (2) | (3) | (4) | Ergebnis | Belegart | Stelle |
|---|---|---|---|---|---|---|---|---|
| Werkzeug | A*: Σu ≥ 24; Σu = 24 ⟺ U₀ ⊕ U₁ ⊕ U₂ | – | – | – | – | hergeleitet aus A | hergeleitet | 2.1 |
| Werkzeug | B unter Farbhüllen-Direktheit, s_c ≥ 1 erlaubt | – | – | – | – | O ≤ 2 min_c(u_c + s_c) ≤ 16 | hergeleitet aus dem Beweis von B; nachgerechnet (`variante`) | 2.2 |
| Werkzeug | Injektivitätskriterium (I) | – | – | – | – | kein Ω-förmiger Vektor über K | hergeleitet; nachgerechnet (`inj`) | 2.3 |
| H2 (b) | β = (6, 8, 10), (6, 10, 8), (7, 8, 9), (7, 9, 8), (8, 8, 8) | ✓ | ✓ Σ = 24 erzwungen | ✓ | ✓ | **ausgeschlossen** (an A, an B): O ≤ 14 < 16 | hergeleitet; nachgerechnet (`zweige`, `inj`) | 3 |
| H2 (b) | β = (6, 9, 9) | ✓ | ✓ | ✓ | ✓ | ausgeschlossen nach Dot §4 (an A, an B); hier nur Schranke 16 = 16 | übernommen | 3 |
| H3b | billig c₀ / billig d, β = (10, 7, 6), (9, 7, 7) | ✓ | ✓ | ✓ | ✓ | **ausgeschlossen** (an A, an B): O ≤ 14 < 17 | hergeleitet; nachgerechnet | 4 |
| H3b | billig zweimal in c₀, β = (9, 6, 8), (9, 7, 7), (10, 6, 7) | ✓ | ✓ | ✓ | ✓ | **ausgeschlossen** (an A, an B): O ≤ 12, 12, 14 < 17 | hergeleitet; nachgerechnet | 4 |
| H3b | (9, 8, 6), (11, 6, 6) | ✓ | ✓ | ✓ | ✓ | ausgeschlossen nach Dot §5 (an A, an B) | übernommen; hier nachgerechnet | 4 |
| π′ = 4, (0,1,1), θ = 1 | Paketkollision vom Rang 2 (H3a und H3b) | ✓ | ✓ Σκ = 4 erzwungen | ✓ | ✓ | **ausgeschlossen** (an A, an B): O ≤ 16 < 17 | hergeleitet; nachgerechnet | 5 |
| H3a | Paketkollision kollinear, κ_out ≥ 10 oder ε = 1 | ✓ | **fehlt**: Σκ ≥ 2, nötig 4 | ✓ | ✓ nur falls E bekannt | **offen** | hergeleitet | 6 |
| H3a | Paketkollision voll | ✓ | **fehlt**; zudem s_{c₀} ≥ 1, Budget von A verletzt | ✓ | offen | **offen** | hergeleitet | 6 |
| H4 | h = 4 | ✓ | **fehlt**: Σκ = 5 nötig, nicht erzwungen | ✓ | offen | **offen** | hergeleitet | 7 |
| H4 | h = 5, 6; Ω verlässt L | ✓ für inaktive Ω | **fehlt** | **fehlt** (σ ≠ 0) | **fehlt** | **offen** | hergeleitet | 7 |
| H5 | π′ = 3, θ = 1, (0,1,1) | übernommen nur bei 13 | **fehlt**; bedingt bei Rang-2-Kollision erfüllt | **fehlt** (Binarität nicht übertragen) | bedingt | **offen**; bedingt ausgeschlossen | hergeleitet | 8 |
| H5 | (1,1,1); θ = 2 | – | **fehlt** | **fehlt** | **fehlt** | **offen** | hergeleitet | 8 |
| H6 | π′ = 1, 2 | ✓ | **fehlt** | **fehlt** | offen | **offen**; bei s = 1 reicht B nicht einmal mit Direktheit | hergeleitet | 9 |
| 13.3 / 15.3 | Einordnung | – | Σκ = 2 bzw. 6 nötig | – | – | 13: teilweise; 15: nicht unmittelbar | hergeleitet; nachgerechnet (`karte`) | 10 |

„Ausgeschlossen“ heißt: Unter den Eingängen in §1 und unter A und B gibt es in diesem Fall kein Verfahren. Ungeprüft.

## 1. Eingänge

- **E0 (IH_14)** (übernommen, kappa E0): R₂(j) ≥ 5j für 3 ≤ j < 14, R(⟨3,2,1⟩) = 6, R(⟨3,2,2⟩) = 11. R₂(14) ist kein Eingang.
- **E1 Gerüst** (übernommen, h3 E1, theta §§1–2): r = 69, A = F₂³ (sieben Punkte), X = F₂¹⁴, M = F₂⁴, Π((p, q) ⊗ (x, y)) = (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)), dim V = 27, β = 27 − π′, Σ_c dim D_c = 27 + θ. Bei θ = 1 ist ℰ: X → A ⊗ M binär und surjektiv vom Rang 12, K = ker ℰ eine Ebene. Jedes Ω hat dasselbe α in allen drei Farben. |Ω| = 15 + s.
- **E2 Normalenrang** (übernommen, acht E2, kappa §4.1): Die Normalen n(p, q) ⊗ α der Ω spannen A* ⊗ M (Rang 12). Pro Farbe: Rang ≤ 2u_c − 9s_c, also s_c ≥ 1 ⇒ u_c ≥ 11; stets u_c ≥ 6.
- **E3 Kollisionen** (übernommen, theta §3 Lemma H, h3 §3.1, E7): Eine billige kollineare Kollision in Farbe c gibt einen Raum A′ ⊗ k ⊆ D_c ∩ A ⊗ K der Dimension 2; zwei mit k ≠ k′ geben 4; eine Kollision vom Rang 2 gibt drei reine Pfade über ganz K ∖ 0 und Dimension 4. Eine volle Kollision gibt u_c ≥ 11 und s_c ≥ 1.
- **E4 Zeilen** (übernommen): H2 (b) aus acht E3 und kappa §5; H3b-Tafel aus h3 §3.1; H3a aus kappa §2 und h3 §2; H4 aus h3 §4; H5, H6 aus kappa §3 und der Hängestellenliste des Auftrags.
- **E5 Sätze A und B** (übernommen, Dot §§2–3): (N) und Diagonalform geben ΣU_c = S ⊗ M (Dimension 24); mit Σ dim M_{c,R} ≤ 24 sind die 21 Stücke direkt (A). Unter A ist F_p: ⊕_q Z_{p,q} → p^⊥ ⊗ M_{0,p} injektiv, also O ≤ 2 min_c Σ_R dim M_{c,R} (B).

## 2. Werkzeug

### 2.1 Was A ohne Budget liefert

**Hergeleitet aus E5.** Sei S ⊆ A ⊗ A der Spann der sieben R ⊗ R (Dimension 6, genau eine Relation: die Summe aller sieben). Die Farbhülle U_c = Σ_R R ⊗ R ⊗ M_{c,R} hat die Dimension u_c = Σ_R dim M_{c,R} − s_c mit s_c = dim ∩_R M_{c,R}, denn der Kern von ⊕_R M_{c,R} → S ⊗ M besteht genau aus den konstanten Familien. Der erste Teil von A (ΣU_c = S ⊗ M) braucht kein Budget. Also gilt **Σ_c u_c ≥ 24**, mit Gleichheit genau dann, wenn U₀ + U₁ + U₂ direkt ist.

Bei θ = 1 gilt u_c = dim D_c − κ_c (h3 §3.1), Σ_c dim D_c = 28, also **Σ_c κ_c ≤ 4**, und Direktheit heißt Σ_c κ_c = 4. Allgemein: Direktheit ⟺ Σ_c κ_c = Σ_c dim D_c − 24 = 3 + θ bei m = 14.

### 2.2 B braucht nur die Direktheit der Farbhüllen

**Hergeleitet aus dem Beweis von B (Dot §3, nach Formel (3)).** Ein Kernelement von F_p gibt 0 = p² ⊗ Σ_q α_q + Σ_q q² ⊗ α_q + Σ_q (p + q)² ⊗ α_q, eine Darstellung der Null in U₀ + U₁ + U₂ mit Farbe-1-Anteil Σ_{q ≠ p} q ⊗ q ⊗ α_q (α_q ∈ M_{1,q}). Dot benutzt A nur, um diesen Anteil zu null zu machen. Dafür genügt U₀ ⊕ U₁ ⊕ U₂. Dann gilt Σ_{q ≠ p} q ⊗ q ⊗ α_q = 0 mit sechs verschiedenen Punkten q. Die einzige Relation unter den R ⊗ R braucht alle sieben, also α_q = 0. Damit ist F_p injektiv, auch wenn s_c ≥ 1, und **O ≤ 2 min_c (u_c + s_c)**.

Weiter gilt dann **O ≤ 16**: Bei s = 0 ist min u_c ≤ 8. Hat eine Farbe s_{c*} ≥ 1, so u_{c*} ≥ 11 (E2); zwei solche Farben gäben mit u ≥ 6 schon Σu ≥ 28 > 24; die beiden anderen haben s = 0 und zusammen höchstens 13, also min ≤ 6 und O ≤ 12.

**Nachgerechnet (`variante`).** 3000 Zufallsmodelle (Ω-Tripel (p, q, p + q) mit gemeinsamem α, jedes zweite mit einer konstanten Farbe, also s_c ≥ 1). 410 haben direkte Farbhüllen, 86 davon mit s_c ≥ 1. In ihnen gibt es 1166 Zeilen (c, R) mit Σ dim Z ≥ 2, keine mit nicht injektivem F und keine über 2 dim M_{c,R}. **Gegenproben:** Ohne Direktheitsfilter gibt es 742 nicht injektive Zeilen. Ein ausdrückliches nicht direktes Modell (α an (1, 2) und (1, 3), dieselbe Normale) hat eine nicht injektive Zeile (0, 1).

**Nachgerechnet (`kappa`), nur zur Einordnung.** Das Modell (8, 8, 8) aus `opus-14-3-acht/kappa-modell-888.txt` hat O = 16 = 2 min u. Alle 279 Erweiterungen um einen Vektor mit Normalenrang 12 (Σu = 25, nicht direkt) halten O ≤ 2 min(u + s). Unter 2637 Zufallsmodellen mit Normalenrang 12 und voller Hülle verletzen 2 die Schranke, das kleinste mit Σu = 34. Direktheit ist also nicht überflüssig. Ob schon Σu = 26 genügt (das wäre H3a), weiß ich nicht.

### 2.3 Injektivität von α

**Hergeleitet aus E1.** O zählt Σ dim Z_{p,q}. Damit O ≥ |Ω| gilt, muss an jeder linken Matrix (p, q) die Abbildung von den zulässigen Rechten (x, y) nach α injektiv sein (die Produkte sind unabhängig, acht §3). Bei α = 0 liegen x, y in K, und (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)) liegt komponentenweise in E₀ × E₁ × E₂ mit E_c = D_c ∩ A ⊗ K. **Kriterium (I):** Gibt es kein (p, q) und kein (x, y) ≠ 0 in K² mit p ⊗ x ∈ E₀, q ⊗ y ∈ E₁, (p + q) ⊗ (x + y) ∈ E₂, so ist α injektiv. Hinreichend: zwei der E_c sind null; oder E_c ⊆ A ⊗ ⟨k_c⟩ mit einem E null und zwei verschiedenen Geraden k_c.

**Nachgerechnet (`inj`).** Erschöpfend über alle 42 linken Matrizen und alle (x, y) ∈ K²:

| Konfiguration | Anzahl | mit Ω-förmigem Vektor |
|---|---:|---:|
| H2 (b): E₀ = 0, E_c = ⟨P, Q⟩ ⊗ k_c, k₁ ≠ k₂ | 126 | 0 |
| zwei Farben je A′ ⊗ k, A″ ⊗ k′, k ≠ k′, beliebige Paare (enthält H2 (b) mit verschiedenen Paaren) | 15 876 | 0 |
| zweimal billig in einer Farbe, k ≠ k′ | 7 938 | 0 |
| eine Rang-2-Relation aus Lemma H in einer Farbe, sonst 0 | 1 512 | 0 |

Lemma H gibt 63 kollineare Relationen (K-Raum der Dimension 2) und 504 vom Rang 2 (Dimension 4). **Gegenproben:** Gleiche Kerngerade k₁ = k₂ in H2 (b) gibt in allen 63 Fällen Ω-förmige Vektoren. Drei billige Farben über allen drei Kerngeraden am Paar ⟨1, 2⟩ geben 6.

## 3. H2 (b): alle Aufteilungen

**Hergeleitet.** Prüfung der Voraussetzungen:

1. *Normalen:* E2. ✓
2. *Direktheit:* π′ = 3, δ = (2, 1, 1), Farben 1 und 2 billig kollinear mit k₁ ≠ k₂ (E4), also κ ≥ (0, 2, 2). Mit Σκ ≤ 4 (§2.1) gilt Gleichheit, U₀ ⊕ U₁ ⊕ U₂ und u_c gleich den Schranken (β₀ + 2, β₁ − 1, β₂ − 1). Alle Schranken sind ≤ 10, also s = 0 (E2). ✓
3. *Diagonalform:* θ = 1, ℰ binär, gemeinsames α (E1). ✓
4. *Injektivität:* Aus κ = (0, 2, 2) folgt E₀ = 0 und E_c = A′_c ⊗ k_c mit k₁ ≠ k₂. Nach (I) injektiv, für jedes β. ✓

**Nachgerechnet (`zweige`).** β ∈ {(6, 8, 10), (6, 10, 8), (7, 8, 9), (7, 9, 8), (8, 8, 8)} geben u = (8, 7, 9), (8, 9, 7), (9, 7, 8), (9, 8, 7), (10, 7, 7). Das kleinste u_c ist jeweils 7, also O ≤ 14 < 16 = |Ω|. **Ausgeschlossen (an A, an B).** Das sind genau die Schrankenmengen {7, 8, 9} und {7, 7, 10}. Bei β = (6, 9, 9) gibt B nur 16 = 16; dort trägt Dot §4 (Hyperebenen kosten zwei).

Mit kappa (H2 (a), ausgeschlossen) und Dot §4 ist der Zweig H2 damit unter A und B ganz ausgeschlossen. Die Aufzählung der engsten Farbe aus h3 §5 ist nicht mehr nötig.

## 4. H3b: die übrigen Zeilen „billig / billig“

**Hergeleitet.** π′ = 4, δ = (1, 2, 2), |Ω| = 17 (theta §2).

- *Billig c₀ / billig d* (k ≠ k′, h3 §3.1): κ ≥ 2 in c₀ und d, Σκ = 4 erzwungen, E = (A′ ⊗ k, A″ ⊗ k′, 0) bis auf Farbtausch. Schranken (9, 7, 8) bei β = (10, 7, 6), (8, 7, 9) bei (9, 7, 7). O ≤ 14 < 17.
- *Zweimal billig in c₀* (k ≠ k′): κ_{c₀} ≥ 4, Σκ = 4, die beiden anderen E sind null. Schranken (6, 8, 10), (6, 9, 9), (7, 8, 9) bei β = (9, 6, 8), (9, 7, 7), (10, 6, 7). O ≤ 12, 12, 14 < 17.

Alle Schranken ≤ 10, also s = 0. Injektivität nach (I), nachgerechnet. **Ausgeschlossen (an A, an B).** Die Rechnung listet in der zweiten Gruppe auch (9, 8, 6) und (10, 7, 6); das sind nach h3 §3.1 Farbtausche von (9, 6, 8) und (10, 6, 7) und fallen ebenso. Mit Dot §§5.1, 5.2 ((9, 8, 6), (11, 6, 6)) und h3 §3.2 (voll / billig) ist **H3b unter A und B ganz ausgeschlossen**.

## 5. Paketkollision vom Rang 2 bei π′ = 4, (0,1,1), θ = 1

**Hergeleitet.** Ist die Paketkollision in c₀ billig vom Rang 2 (E3), so ist κ_{c₀} ≥ 4 und damit Σκ = 4; die anderen beiden E sind null. Das gilt unabhängig davon, ob alle aktiven Ω in L liegen (H3a) oder nicht (H3b). Die Untergrenzen β ≥ (9, 6, 6) und Σβ = 23 geben Schranken mit Maximum 10, also s = 0, und min u_c ≤ 8. Injektivität: zwei E null, (I). O ≤ 16 < 17. **Ausgeschlossen (an A, an B).** Nachgerechnet (`zweige`, `inj`, Zeilen „Paketkollision Rang 2“).

## 6. H3a: kollineare oder volle Paketkollision

**Hergeleitet.** Bekannt ist nur Σκ ≥ 2 (kollinear) bzw. die volle Farbe mit s_{c₀} ≥ 1. Gebraucht wird Σκ = 4. Die Schranken summieren zu 26 (`zweige`, Zeilen H3a), also fehlen zwei Dimensionen. Mit §2.1: Direktheit ⟺ f(K) = 3 und Φ(V) = ⊕U_c (kappa §5.2), denn Σu ≥ dim Φ(V) = 27 − f(K) und f(K) ≤ f₂ = 3. Das ist in H3a nicht erzwungen.

Bei voller Kollision ist das Budget von A verletzt (Σ_R dim M_{c₀,R} ≥ u_{c₀} + 1 ≥ 12), aber §2.2 erlaubt s_{c₀} ≥ 1. Auch dort fehlt nur Σκ = 4.

**Drei Ansätze ohne Fortschritt (Abbruchregel):**
1. *A auf D_c mit Budget.* Σ_R dim M_{c,R} ≤ 24 verlangt Σu + Σs ≤ 24, die Schranken geben 26. Keine Information.
2. *Reine Fassung A′.* Mit den reinen Stücken aus B_c gilt Σ_R dim W_{R,c} ≤ β_c + s′_c, da K-Relationen unter reinen Stücken f₁ ≤ 1 verletzen. Spannten die inaktiven Normalen A* ⊗ M bei s′ = 0, so folgte β ≥ 24; bei π′ = 4 ist β = 23. Das sagt nur, dass aktive Ω Normalen beitragen müssen, und das ist in H3a ohnehin so (κ_out ≥ 8, kappa §2.1). Kein Widerspruch.
3. *Zeilenweises B auf die äußeren Ω.* Für F_{c,R} eingeschränkt auf die κ_out äußeren inaktiven Ω braucht man wieder einen verschwindenden Farbanteil; ohne Direktheit bleibt ein Kernelement, wie die Gegenprobe in §2.2 zeigt.

**Offen.** Die genaue Stelle: zwei Dimensionen D_c ∩ A ⊗ K außerhalb der Paketkollision, oder ein Punktpreis bei Σu = 26 (§2.2 Einordnung).

## 7. H4: θ = 2

**Hergeleitet.** Σ dim D_c = 29, Direktheit braucht Σκ = 5. Bei θ = 2 gibt es keine L_c-Kollision, die K-Anteil erzwingt (h3 §4, Paketgerade).

- *h = 4:* ℰ binär, Diagonalform ✓, Normalen ✓ (h3 §4.1). Es fehlt Σκ = 5. Die Zählung ist die von H3a (h3 §4.1), der Rest ebenso.
- *h = 5, 6:* σ ≠ 0. Das gemeinsame α und die Diagonalform der aktiven Ω gelten nicht; Voraussetzung (3) fehlt, (4) ebenso.
- *Ω verlässt L:* nicht übertragen (h3 §4.2).

Drei Ansätze: (a) Σκ-Zählung über die Paketgerade (keine Kollision, kein Beitrag); (b) A nur für die inaktiven Ω (ihre Normalen spannen höchstens 8 Dimensionen außerhalb Λ²L ⊗ M, zu wenig für S ⊗ M); (c) Rückführung auf H3a (nur h = 4). **Offen.**

## 8. H5: π′ = 3, Tupel außer (0, 0, 1)

**Hergeleitet.** Bei (0,1,1) und θ = 1 gibt es genau eine Kollision P–Q in einer Farbe c* ≠ c_Y (ein Paket, L_c = 0, zusätzliche Y-Klasse). |Ω| = 15 + 2 = 17. Die Binarität von ℰ (Analogon zu `chatgpt-13-3-pi-drei.md` §3.2) habe ich bei 14 nicht übertragen; ohne sie fehlen (3) und das gemeinsame α.

*Bedingt:* Ist ℰ binär und die Kollision billig vom Rang 2, so ist κ_{c*} ≥ 4, also Direktheit, die anderen E null, Injektivität, O ≤ 16 < 17, ausgeschlossen (an A, an B, und an der Binarität). Bei kollinearer Kollision fehlen wie in H3a zwei Dimensionen.

Bei θ = 2 fehlt die Diagonalform. Bei (1,1,1) ist k_H = 11, ℰ nicht surjektiv, K dreidimensional; Σ dim D_c und das Ziel S ⊗ M ändern sich, A gilt nicht in der Form von E5.

Drei Ansätze: Binarität aus der Paketgeraden (bei 14 fehlt wie in H4 eine Dimension), Rang-2-Zweig (nur bedingt), Zählung Σκ aus der Y-Klasse (gibt keinen K-Anteil). **Offen; bedingt ausgeschlossen im Rang-2-Fall.**

## 9. H6: π′ = 1, 2

**Hergeleitet.** β = 26 bzw. 25. Die Binarität und die Kollisionsstruktur bei 14 sind nicht übertragen (kappa §3). Selbst bei Direktheit und Injektivität gibt §2.2 nur |Ω| ≤ 16; die Tupel mit s = 1 haben |Ω| = 16, dort bräuchte man min_c(u_c + s_c) ≤ 7. Tupel mit s ≥ 2 fielen unter Direktheit und Injektivität, beides ist hier nicht erzwungen.

Drei Ansätze: Σκ aus Kollisionen (keine bekannt), Budget (kappa §3: kürzt nichts), B ohne Direktheit (Gegenprobe §2.2). **Offen.**

## 10. Einordnung: 13.3 und 15.3 bei θ ≥ 1

**Hergeleitet, unter der Annahme a = dim M = 4 wie bei 14.** dim V = 2m − 1, Σ dim D_c = 2m − 1 + θ, Direktheit ⟺ Σκ = 2m − 25 + θ, |Ω| = m + 1 + s (`karte`).

- **m = 13:** Σκ = 2 bei θ = 1. Eine einzige billige kollineare Kollision erzwingt Direktheit. B gibt dann O ≤ 16, also schließt es nur s ≥ 3 aus. A und B sind anwendbar, aber schwach. Die Kette bei 13 ist ohnehin geschlossen (unter (IH_13) und Hopcroft–Kerr, `opus-sechzehner-theta-karte.md`).
- **m = 15:** Σκ = 6 bei θ = 1, mit dim K ≥ 3 (Sechzehner-Karte). Unter Direktheit und Injektivität fiele jedes Tupel mit s ≥ 1, denn |Ω| = 16 + s > 16. Die nötigen sechs Dimensionen K-Anteil sind aber nicht erzwungen. **Nicht unmittelbar anwendbar.** *Vermutet:* Wo bei 15 Kollisionen vom Rang 2 in zwei Farben oder drei kollineare in verschiedenen Farben vorliegen, trägt dasselbe Muster.

## 11. Gescheiterte Ansätze

- *H3a, H4, H5, H6:* je drei Ansätze in §§6–9.
- *Budgetform von A an H3a:* Die Schranken geben 26 > 24 (§6, Ansatz 1).
- *Notwendigkeit der Direktheit über das Kopplungsmodell:* Ich wollte am Modell (8, 8, 8) zeigen, dass schon eine überzählige Dimension B bricht. Alle 279 Erweiterungen halten B (§2.2). Das zeigt weder Notwendigkeit noch Überflüssigkeit nahe Σu = 24.

`versuche/` gelesen (README und Liste); kein Eintrag betrifft Normalendirektheit oder Punktpreis.

## 12. Reproduktion

`sh opus-14-3-normalen/run.sh` (POSIX, nur Python-Standardbibliothek, etwa 30 s, Rückgabecode 0, auch mit `PYTHONSAFEPATH=1` und aus anderem Arbeitsverzeichnis). Blöcke von `normalen.py`: `zweige` (Schranken, Direktheit, Punktpreis), `inj` (Kriterium (I) erschöpfend), `variante` (B unter Farbhüllen-Direktheit), `kappa` (Modell (8, 8, 8) aus `../opus-14-3-acht/kappa-modell-888.txt`, unverändert gelesen), `karte` (m = 13, 14, 15). Die Ausgabe wird mit `ausgabe.txt` verglichen. Gegenproben: ohne K-Anteil wird keine Zeile ausgeschlossen; k₁ = k₂ gibt Ω-förmige Vektoren; drei Kerngeraden am selben Paar ebenso; ohne Direktheitsfilter nicht injektive Zeilen; nicht direktes Modell mit nicht injektiver Zeile; Zufallsmodelle ohne Direktheit verletzen B.

## 13. Gelesen, Offenlegung, Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `chatgpt-14-3-acht.md` mit Ordner, `opus-14-3-theta.md`, `opus-14-3-theta-zwei.md`, `opus-14-3-kappa.md`, `opus-14-3-h3.md`, `opus-14-3-acht.md` mit `kappa-modell-888.txt` und `gf2.py`, `opus-14-3-theta/billig.py`, `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md`, `chatgpt-13-3-pi-vier.md`, Anfang von `chatgpt-13-3-pi-drei-null-eins-eins.md`, `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`, das Ende von `LOG.md`, `versuche/README.md`.
- Offenlegung: Keine Prüfurteile oder Befunde aus dem Projektgedächtnis eingeblendet. Die Arbeit lief über eine Kontextzusammenfassung hinweg; alle Zahlen dieses Berichts sind danach neu gerechnet.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit unter einer Minute pro Lauf.
