Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3, π′ = 4: Fables Klassen 1 und 2, β = (5, 5, 11)

**Autor:** Claude Code (Opus 5.5). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-13-3-klassen-eins-zwei.md` (Auftragsnummer `opus-13-3-klassen-eins-zwei`), mit dem Nachtrag des Begleitchats vom 22.12.2026.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `opus-13-3-klassen-eins-zwei/` gerechnet. *übernommen (Quelle)*: nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean-Lauf.

---

## Kurzantwort

**Die Klassen 1 und 2 sind nicht ganz geleert.** Ihr Fall zerfällt nach d = dim(Ŵ₀ ∩ Ŵ₁), der Schnittdimension der Hüllen der beiden Fünferfarben.

1. **d ∈ {1, 2}** (hergeleitet, §2). Das ist der Vorfilter des Nachtrags, d + k ≤ 2 mit k = dim(D₂ ∩ A ⊗ Ŵ₁). Ich habe ihn selbst hergeleitet, bevor ich ihn benutze. Er folgt aus (R2), (R4) und der Kette im Beweis von Satz U.
2. **Relationssatz** (hergeleitet, §2). Jede lineare Relation unter den Farbe-2-Komponenten φ(ω) = ℓ₂ ⊗ ρ₂ der 16 Basis-Ω liefert ein Element von A ⊗ (Ŵ₀ ∩ Ŵ₁), injektiv. Es gibt mindestens drei unabhängige solche Relationen.
3. **Der Fall d = 1 ist leer** (hergeleitet, §3, Satz B), in jeder Zeile, jeder Farbreihenfolge und bei jeder Paketlage. Der Beweis ist eine Zählung: An einem Punkt im Träger des Schnittvektors müssen die ℓ₂-Werte ganz A aufspannen. Dafür braucht es drei verschiedene ℓ₁-Werte an Stellen ohne Starrheit. Der Überschuss von zwei Ω in Farbe 1 gibt höchstens zwei.
4. **Der Fall d = 2 bleibt offen.** Hergeleitet sind sechs scharfe notwendige Bedingungen (§4, N1 bis N6). Unter anderem gibt es kein Ω mit ρ₀ = 0 oder ρ₁ = 0, und der Relationsraum hat Dimension mindestens 4, bei P₁ = P₂ mindestens 5. Den Farbe-2-Realisierungstest habe ich nicht gebaut.
5. **Rechnungen** (nachgerechnet, §5). Die Lagen der Hüllenvektoren zerfallen in 19 325 Bahnen. In einem Teil der allgemeinsten Lage gibt es keinen Treffer für d = 1, aber zehntausende Ω-Mengen, die die Dimensionsbedingung für d = 2 erfüllen. In einer Stichprobe von 3 000 davon scheitert jede an N4 oder N5. Ein Parallellauf mit allen Bedingungen N1 bis N6 hat 26 Lagen ausgewertet, 15 davon vollständig, und keine Konfiguration gefunden. Die Vollsuche ist zu teuer (§5.4, `versuche/V-O133-klassen-eins-zwei-vollsuche.md`).

**Überlebende.** Es bleibt genau der Fall d = 2 mit N1 bis N6, als Familie beschrieben (§6). Eine Liste habe ich nicht. Ein Kandidat, der alle Tests besteht, ist mir nicht begegnet; einen 64er habe ich nicht gefunden.

---

## 0. Bezeichnungen und Eingänge

**Übernommen (`fable-13-3-rest.md` §§0–3, §5.1; gegengelesen in `gegenlesung-fable-13-3-rest.md` mit P1 bis P5, dort „trägt“).** A = F₂³, X = F₂¹³, E = A ⊗ X. Basis aus 42 Paarprodukten, sechs Paket-Y und 16 Ω. Ein Ω ω = (p, q) ⊗ (x, y) hat ℓ₀ = p, ℓ₁ = q, ℓ₂ = p + q, ρ₀ = x, ρ₁ = y, ρ₂ = x + y und Labels (t₀, t₁, t₂) mit t₂ = t₀ + t₁. Die Klassen n⁽⁰⁾ = q ⊗ x + Σ_i t_{1,i} P_i ⊗ r_{i0} und n⁽¹⁾ = p ⊗ y + Σ_i t_{0,i} P_i ⊗ r_{i1}. E_Y = B₀ ⊕ B₁ ⊕ B₂ ⊕ S, dim 23, Q = E/E_Y. Satz 1: Die 16 Klassen sind genau dann eine Basis von Q, wenn die 64 Produkte R aufspannen. Für β_a = 5 gelten (R1) bis (R4), mit P3. Für β = (5, 5, 11) ist ŵ₂ = w₂ (§5.1 mit P3).

**Eigene Bezeichnungen.** Farbe 0 und 1 sind die Fünferfarben, Farbe 2 die Elferfarbe; ihre Reihenfolge ist durch die Symmetrie (p, x) ↔ (q, y) gleichgültig.

- H = Ŵ₀, G = Ŵ₁ (je Dimension 7), K = H ∩ G, d = dim K.
- a_P = dim Ŵ_{P,0}, b_Q = dim Ŵ_{Q,1}, Σ a_P = Σ b_Q = 7.
- 𝒪_P = Basis-Ω mit ℓ₀ = P und ρ₀ ≠ 0, N_P = |𝒪_P|. N₀ = Zahl der Basis-Ω mit ρ₀ = 0. Ebenso 𝒪¹_Q, N¹_Q, N¹₀ in Farbe 1.
- φ(ω) = ℓ₂ ⊗ ρ₂ ∈ D₂ (die Farbe-2-Komponente des Pfads). Für eine Teilmenge T der 16 Basis-Ω ist φ(T) = Σ_{ω∈T} φ(ω), ebenso α(T) = Σ_T ℓ₂ ⊗ ρ₀ ∈ A ⊗ H und β(T) = Σ_T ℓ₂ ⊗ ρ₁ ∈ A ⊗ G.
- 𝔎 = {T : φ(T) = 0}, der **Relationsraum**. Λ₀ = {T : Σ_T t₂ = 0}.
- C⁰(m) für m ∈ A ⊗ H ist die Teilmenge T mit Σ_T n⁽⁰⁾ ≡ m modulo B₀. Sie ist eindeutig, wenn die n⁽⁰⁾ eine Basis von (A ⊗ H)/B₀ sind. Ebenso C¹.

## 1. Das Kriterium

**Hergeleitet.** Nach Satz 1 existiert ein 64er in der Klasse genau dann, wenn es Daten (B_c, Pakete) und 16 Ω in R gibt, deren Klassen Q aufspannen. Weil jede Klasse einen Vertreter n⁽⁰⁾ in A ⊗ H hat und (A ⊗ H) ∩ E_Y ⊇ B₀ ist, ist das gleichwertig zu

- **(K1)** die n⁽⁰⁾ sind eine Basis von (A ⊗ H)/B₀ (Dimension 21 − 5 = 16), und
- **(K2)** (A ⊗ H) ∩ E_Y = B₀, also (B₁ + B₂ + S) ∩ A ⊗ H = 0 bei dim(B₁ + B₂ + S) = 18.

Symmetrisch gelten (K1′) für n⁽¹⁾ und (K2′) mit G. Aus (K2) und (K2′) folgt B₂ ∩ (A ⊗ G + B₀) = 0 und B₂ ∩ (A ⊗ H + B₁) = 0. Denn aus b₂ = g + b₀ folgt b₂ − b₀ ∈ A ⊗ G ∩ E_Y = B₁, und B^E ist direkt.

**Überschuss.** (R4) gibt N_P ≥ 2a_P. Mit 16 Basis-Ω und Σ 2a_P = 14 folgt **Σ_P e_P + N₀ = 2** mit e_P = N_P − 2a_P ≥ 0, ebenso Σ_Q e¹_Q + N¹₀ = 2. Ein Punkt mit e_P = 0 heißt **starr** (Farbe 0).

**Lokale Basis (hergeleitet).** Projiziert man (A ⊗ H)/B₀ auf (A/P) ⊗ Ŵ_{P,0}, so bleiben nur die q ⊗ x der Ω aus 𝒪_P. Die Korrekturen P_i ⊗ r_{i0} und B₀ liegen in P_i ⊗ Ŵ_{P_i,0} bzw. Q ⊗ Ŵ_{Q,0}. An einem starren Punkt sind diese 2a_P Bilder also eine Basis von (A/P) ⊗ Ŵ_{P,0}. Für jede Teilmenge T ist dann T ∩ 𝒪_P durch das Bild von Σ_T n⁽⁰⁾ in (A/P) ⊗ Ŵ_{P,0} festgelegt.

## 2. Schnittdimension und Relationssatz

**Lemma A (hergeleitet; deckt sich mit V2 des Nachtrags).** Sei k = dim(D₂ ∩ A ⊗ G). Dann gilt d + k ≤ 2 und d ≥ 1.

*Beweis.* d ≥ 1 wegen 7 + 7 > 13. Sei ι: X → Z = X/G, dim Z = 6, und 𝔊_c = (id ⊗ ι)(D_c). Aus E = A ⊗ G + E_Y (Satz 2 für Farbe 1) folgt A ⊗ Z = ι(B₀) + ι(B₂) + ι(S). Wegen s_i ≡ r_{i0} + r_{i2} modulo G ist das 𝔊₀ + 𝔊₂. Für ein Ω mit ℓ₀ = P ist ι(ℓ₂ ⊗ ρ₀) = ℓ₂ ⊗ ι(ρ₂) ∈ 𝔊₂. Nach (R4) spannen die ℓ₂ ⊗ ρ₀ zusammen mit P ⊗ Ŵ_{P,0} den Raum A ⊗ Ŵ_{P,0} auf (ℓ₂ ≡ ℓ₁ modulo P). Also ist A ⊗ G_P ⊆ P ⊗ G_P + 𝔊₂ mit G_P = ι(Ŵ_{P,0}). Nach (R2) ist 𝔊₀ = Σ_P P ⊗ G_P. Die Kette aus Fables Schritt 5 gibt dim(𝔊₀ + 𝔊₂)/𝔊₂ ≤ dim ι(H) = 7 − d. Also 18 − (13 − k) ≤ 7 − d. ∎

Damit ist d ∈ {1, 2} und dim(H + G) ∈ {13, 12}. Bei d = 2 ist k = 0, mit vertauschten Farben ebenso dim(D₂ ∩ A ⊗ H) = 0.

**Satz R, Relationssatz (hergeleitet).** Für T ∈ 𝔎 gilt:

1. α(T) = β(T) =: κ_T liegt in A ⊗ K.
2. Σ_T t₂ = 0, also 𝔎 ⊆ Λ₀.
3. κ_T ≡ Σ_T n⁽⁰⁾ modulo B₀ und κ_T ≡ Σ_T n⁽¹⁾ modulo B₁.
4. κ: 𝔎 → A ⊗ K ist injektiv.
5. dim 𝔎 ≥ 3. Also ist dim 𝔎 ≤ 3d.

*Beweis.* (1) φ(T) = α(T) + β(T) = 0 mit α(T) ∈ A ⊗ H und β(T) ∈ A ⊗ G. (2) λ₂ ist linear auf D₂, und λ₂(φ(ω)) = t₂(ω). (3) ℓ₂ ⊗ x = n⁽⁰⁾ + (p ⊗ x + Σ_i t_{1,i} P_i ⊗ r_{i0}). Der Klammerausdruck liegt in D₀ mit Label t₀ + t₁ = t₂. Summiert über T ist das Label null nach (2), die Summe liegt also in B₀. (4) Aus κ_T = 0 folgt Σ_T n⁽⁰⁾ ∈ B₀ ⊆ E_Y. Die Klassen sind unabhängig, also T = ∅. (5) Alle φ(ω) liegen in D₂, dim D₂ = 13. ∎

Dazu gilt (hergeleitet aus (K2)): A ⊗ K ∩ E_Y ⊆ B₀ ∩ B₁ = 0.

## 3. Der Fall d = 1 ist leer

**Lemma L, Lokalisierung (hergeleitet).** Sei T ∈ 𝔎 und P ein starrer Punkt der Farbe 0. Liegt die P-Komponente κ_{T,P} ∈ A ⊗ Ŵ_{P,0} in P ⊗ Ŵ_{P,0}, so ist κ_{T,P} = 0 und T ∩ 𝒪_P = ∅. Ebenso in Farbe 1.

*Beweis.* Nach Satz R (3) ist das Bild von Σ_T n⁽⁰⁾ in (A/P) ⊗ Ŵ_{P,0} das Bild von κ_{T,P}, also null. Nach der lokalen Basis (§1) ist T ∩ 𝒪_P = ∅. Weil ℓ₂ ⊗ ρ₀ eines Ω im Block seines Punktes ℓ₀ liegt, ist κ_{T,P} = Σ_{T∩𝒪_P} ℓ₂ ⊗ ρ₀ = 0. ∎

**Satz B (hergeleitet).** In den Klassen 1 und 2 ist d = 1 unmöglich.

*Beweis.* Sei K = ⟨k⟩. Nach Satz R (4), (5) ist κ: 𝔎 → A ⊗ k bijektiv. Für jedes a ∈ A gibt es also T_a ∈ 𝔎 mit α(T_a) = a ⊗ k und β(T_a) = a ⊗ k.

*Schritt 1: Der Träger von k meidet starre Punkte.* Sei P starr in Farbe 0 und k_P ≠ 0 seine Komponente in Ŵ_{P,0}. Für a = P ist κ_{T_P,P} = P ⊗ k_P ∈ P ⊗ Ŵ_{P,0}, nach Lemma L also null, Widerspruch. Ebenso in Farbe 1.

*Schritt 2: T_a meidet die starren Punkte.* Ist P starr, so ist k_P = 0 nach Schritt 1, also κ_{T_a,P} = 0 und T_a ∩ 𝒪_P = ∅ nach Lemma L. Jedes Ω in einem T_a hat daher ℓ₀ an einem nicht starren Punkt oder ρ₀ = 0, und ℓ₁ an einem nicht starren Punkt der Farbe 1 oder ρ₁ = 0.

*Schritt 3: Zählung.* Wähle einen Punkt P mit k_P ≠ 0 (es gibt ihn, k ≠ 0) und eine Linearform w auf Ŵ_{P,0} mit w(k_P) = 1. Die P-Komponente von α(T_a) = a ⊗ k gibt

  Σ_{ω ∈ T_a ∩ 𝒪_P} w(ρ₀(ω)) ℓ₂(ω) = a für alle a ∈ A.

Die ℓ₂ der Ω in ⋃_a T_a ∩ 𝒪_P spannen also A auf. Es ist ℓ₂ = P + ℓ₁. Man braucht daher drei verschiedene Werte ℓ₁ unter diesen Ω. Nach Schritt 2 ist jeder davon ein nicht starrer Punkt der Farbe 1, oder er gehört zu einem Ω mit ρ₁ = 0. Ein nicht starrer Punkt Q hat e¹_Q ≥ 1. Es gibt also höchstens Σ_Q e¹_Q + N¹₀ = 2 solche Werte. Widerspruch. ∎

**Nachgerechnet (`enum.cpp`, Lauf 1).** In fünf Minuten des Laufs über die allgemeinste Lage (fünf reine Punkte und zwei Paketpunkte verschieden, in beiden Farben gleich) gab es unter allen Ω-Mengen mit (K1) und (K1′) keine, deren Rang-eins-Teil einen Raum a ⊗ k für alle a enthält. Das passt zu Satz B.

**Folgerung.** Es ist d = 2: dim(H + G) = 12, und X = (H + G) ⊕ ⟨e⟩.

## 4. Der Fall d = 2: notwendige Bedingungen

Alle Punkte dieses Abschnitts sind hergeleitet. Sei K = ⟨k₁, k₂⟩. U_H ⊆ F₂⁷ seien die Koordinaten von K in der Hüllenbasis der Farbe 0, U_G die in Farbe 1.

**N1. D₂ ∩ A ⊗ G = 0 und D₂ ∩ A ⊗ H = 0.** Das ist Lemma A mit d = 2, in beiden Farbreihenfolgen.

**N2. 𝔎 = α⁻¹(A ⊗ K) = β⁻¹(A ⊗ K).** Ist α(T) ∈ A ⊗ K ⊆ A ⊗ G, so liegt φ(T) = α(T) + β(T) in D₂ ∩ A ⊗ G = 0. Insbesondere sind α und β injektiv: Aus α(T) = 0 folgt T ∈ 𝔎 mit κ_T = 0.

**N3. Kein Basis-Ω hat ρ₀ = 0 oder ρ₁ = 0** (sonst wäre α bzw. β auf ihm null). Also N₀ = N¹₀ = 0 und Σ_P e_P = Σ_Q e¹_Q = 2. Weil α auf 𝒪_P injektiv ist und in A ⊗ Ŵ_{P,0} landet, ist e_P ≤ a_P.

**N4. 𝔎 ⊆ Λ₀** (Satz R (2)).

**N5. 𝔎 = Λ₀ ∩ C⁰(A ⊗ K) = Λ₀ ∩ C¹(A ⊗ K).** „⊆“ ist Satz R (3). „⊇“: Für T ∈ Λ₀ ist φ(T) ∈ B₂. Liegt Σ_T n⁽⁰⁾ modulo B₀ in A ⊗ K, so ist α(T) ∈ A ⊗ K + B₀ (wie in Satz R (3)). Dann ist φ(T) ∈ A ⊗ G + B₀. Mit B₂ ∩ (A ⊗ G + B₀) = 0 (§1) folgt φ(T) = 0.

**N6. dim 𝔎 ≥ 6 − σ ≥ 4**, wobei σ = dim⟨P_i ⊗ ē(s_i)⟩ ≤ 2, und σ ≤ 1 bei P₁ = P₂. Genauer gilt dim 𝔎 ≥ dim Λ₀ − 8 − σ. *Beweis.* E = A ⊗ H + E_Y gibt modulo A ⊗ (H + G): A ⊗ ⟨ē⟩ = Bild von B₂ + S. Das Bild von S hat Dimension σ. B₂ hat also mindestens 3 − σ Dimensionen außerhalb von A ⊗ (H + G), und dim(B₂ ∩ A ⊗ (H + G)) ≤ 8 + σ. Dort liegt φ(Λ₀), mit dim φ(Λ₀) = dim Λ₀ − dim 𝔎 und dim Λ₀ ≥ 14. ∎

Bei d = 2 ist dim 𝔎 also 4, 5 oder 6. Nach N2 ist 𝔎 ≅ α(F₂¹⁶) ∩ A ⊗ U_H, mit α(F₂¹⁶) = ⊕_P α(𝒪_P) blockweise. An einem starren Punkt ist α(𝒪_P) ein Komplement von P ⊗ Ŵ_{P,0} in A ⊗ Ŵ_{P,0}.

**Was fehlt.** Der Farbe-2-Realisierungstest: D₂ = B₂ ⊕ ⟨P_i ⊗ r_{i2}⟩ mit B₂ aus elf reinen Tensoren, φ(Ω) ⊆ D₂, Labels, w₂ ∈ {10, 11} und (K2) mit S. Bei d = 2 enthält D₂ Richtungen außerhalb von A ⊗ (H + G), mindestens 3 − σ. Diesen Test habe ich nicht gebaut.

## 5. Rechnungen

Alle Programme liegen in `opus-13-3-klassen-eins-zwei/`; `run.sh` ruft sie auf. Python 3 (numpy nur in `search.py`) und g++.

### 5.1 Lagen (nachgerechnet, `place.py`)

Eine Lage ist: die Punkte der fünf reinen Hüllenvektoren in Farbe 0 (Multimenge), dieselben für Farbe 1, und (P₁, P₂). Bis auf GL₃(F₂), Farbtausch und Pakettausch gibt es **19 325 Lagen**: 14 303 mit P₁ ≠ P₂ und 5 022 mit P₁ = P₂.

### 5.2 Aufzählung (nachgerechnet, `enum.cpp`, `enum3.cpp`)

Je Lage zählt eine Tiefensuche die 16-Mengen von Ω auf. Ein Ω ist (p, x, q, y) mit x ∈ Ŵ_{p,0} und y ∈ Ŵ_{q,1} in Hüllenkoordinaten. Bedingungen: (K1) und (K1′), der lokale Gradsatz (R4) je Punkt, der Überschuss zwei in jeder Farbe. Für jede vollständige Menge folgt der Kerntest: Es gibt K′ = Graph eines Isomorphismus U_H → U_G der Dimension 1 oder 2 mit dim(J ∩ A ⊗ K′) ≥ 3, wobei J = ⟨(ℓ₂ ⊗ ρ₀, ℓ₂ ⊗ ρ₁)⟩ ⊆ A ⊗ F₂¹⁴. Das ist Satz R in Koordinaten: 𝔎 ≅ J ∩ A ⊗ K′, und J ist injektiv. Die Suche läuft über alle 2¹⁶ Elemente von J.

- **Lauf 1** (`enum.cpp`, allgemeinste Lage, nach fünf Minuten abgebrochen): **keine Treffer für d = 1**; etwa 1,1·10⁵ Ω-Mengen mit dim(J ∩ A ⊗ K′) ≥ 3 bei d = 2.
- **Lauf 2** (Vorstufe von `enum3.cpp`: N3 und Schwelle 4 aus N6, noch ohne N2, N4, N5; dieselbe Lage, nach zehn Minuten abgebrochen): 41 480 Ω-Mengen mit dim 𝔎 ≥ 4 für ein K′.
- **Stichprobe** (`check2.py`, die ersten 3 000 davon, mit allen gefundenen K′): Jede scheitert an N4 und an N5. N2 gilt in 2 237 Fällen auf beiden Seiten.
- **Lauf 3** (`enum3.cpp`, alle Bedingungen N1 bis N6 als Test, vier Teile einer gemischten Lagenliste, je Lage höchstens etwa 15 Sekunden, geplant 26 Minuten): siehe §5.3.

### 5.3 Ergebnis von Lauf 3 (nachgerechnet)

Lauf 3 habe ich nach zwölf Minuten von Hand gestoppt. Der Zeitdeckel wird nur zwischen zwei Punkten geprüft, und an Punkten mit vielen Hüllenvektoren hängt die innere Schleife. Ausgewertet sind **26 Lagen, davon 15 vollständig** (11 am Deckel abgebrochen), mit zusammen **135 358 Ω-Mengen**, die (K1), (K1′), (R4) und N3 erfüllen. **Keine davon besteht N2, N4, N5 und N6 zugleich.** Die Nummern der Lagen stehen in `opus-13-3-klassen-eins-zwei/lauf3.txt` (Zeilennummern der gemischten Teillisten, die `run.sh` erzeugt). Bei 19 325 Lagen ist das keine Abdeckung, nur ein Befund.

### 5.4 Struktur der Stichprobe (nachgerechnet an drei Beispielen, sonst vermutet)

In den untersuchten Fällen wird 𝔎 von **Quadraten** aufgespannt. Ein Quadrat sind zwei Punkte P, P′ der Farbe 0 und zwei Punkte Q, Q′ der Farbe 1 mit P + Q = P′ + Q′. Dazu gehören die vier Ω (P, Q), (P′, Q′), (P, Q′), (P′, Q). Dann ist {(P,Q), (P′,Q′)} ∈ 𝔎 mit κ = (P + Q) ⊗ k, k = h_P + h_{P′} = g_Q + g_{Q′}, und {(P,Q′), (P′,Q)} gibt (P + Q′) ⊗ k. Zwei Quadrate geben dim 𝔎 = 4. N4 verlangt, dass jedes Quadrat die Paketpunkte gerade oft trifft. In der Stichprobe berührt immer ein Quadrat einen Paketpunkt. Ich vermute, dass das allgemein erzwungen ist, habe es aber nicht hergeleitet.

## 6. Was bleibt

**Hergeleitet.** In den Klassen 1 und 2 bleibt genau der Fall d = 2, mit N1 bis N6. Die überlebende Familie ist: Lagen mit dim(Ŵ₀ ∩ Ŵ₁) = 2, ohne Ω mit Wert null in einer Fünferfarbe, mit genau zwei Überschuss-Ω je Fünferfarbe, und mit einem Relationsraum der Dimension mindestens 4. Dieser Raum muss in Λ₀ liegen und von beiden Seiten gleich gesehen werden (N2, N5). Eine vollständige Liste habe ich nicht.

**Vorschlag für den nächsten Schritt.**

1. *Ein Profilfilter statt der Vollsuche.* Der Test dim(α(F₂¹⁶) ∩ A ⊗ U_H) ≥ 4 hängt nur von den lokalen Bildern α(𝒪_P) der Farbe 0 ab, nicht von der Paarung mit Farbe 1. An einem starren Punkt mit a_P = 1 gibt es dafür nur vier Möglichkeiten. Man zählt also zuerst die Profile je Farbe, filtert, und paart erst dann.
2. *Herleitung zu den Quadraten.* Zeigen, dass 𝔎 bei d = 2 von Quadraten aufgespannt wird, und dann N4 gegen die Paketpunkte zählen. Das wäre ein Beweis ohne Rechnung, analog zu Satz B.
3. *Farbe-2-Test* für alles, was 1 und 2 übersteht.

## 7. Gelesenes, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag mit Nachtrag, `versuche/README.md`, `versuche/V-F133-rest.md`, die übrigen Namen in `versuche/`. Ganz: `fable-13-3-rest.md`. In Teilen: `fable-13-3-rest/lin.py`, `struktur.py`, `lauf2.py` (Konventionen), `gegenlesung-fable-13-3-rest.md` (P1 bis P5, Kurzurteil). Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md` (der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md` und `versuche/`).

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Lemma A habe ich vor dem Nachtrag selbst hergeleitet; es deckt sich mit V2 des Nachtrags. Satz R, Lemma L, Satz B und N1 bis N6 sind von mir. Starre Farben, (R1) bis (R4), Satz U und die Klassenformel sind Fables (gegengelesen laut Nachtrag).

**Rechenblöcke.** Sechs, jeder unter 30 Minuten: Lagen (eine Minute), ein Python-Probelauf der Aufzählung (acht Minuten, abgebrochen), Lauf 1 (fünf Minuten), Lauf 2 (zehn Minuten), Stichprobe mit `check2.py` (unter fünf Minuten), Lauf 3 (zwölf Minuten, vier Kerne).

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Dauer etwa zweieinhalb Stunden.

**Gescheiterte Ansätze.** `versuche/V-O133-klassen-eins-zwei-vollsuche.md`.
