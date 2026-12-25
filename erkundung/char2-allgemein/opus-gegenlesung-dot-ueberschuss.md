Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots äußerer Punktpreis bei 14.3, H3a

Auftrag `auftrag-opus-gegenlesung-dot-ueberschuss.md`. Lesestand: `f594c4b` (Merge von Pull Request #2080). Gegenstand ist `chatgpt-14-3-ueberschuss.md` mit Ordner (im Folgenden „Dot“). Meine Vorgänger heißen hier theta, theta-zwei, kappa, h3 und normalen (`opus-14-3-theta.md`, `opus-14-3-theta-zwei.md`, `opus-14-3-kappa.md`, `opus-14-3-h3.md`, `opus-14-3-normalen.md`). D3 ist `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md`, pi-vier ist `chatgpt-13-3-pi-vier.md` im selben Ordner. Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`.

Belegarten:
- *hergeleitet*: eigene Herleitung in diesem Text.
- *nachgerechnet*: mit Dots `run.sh` gerechnet oder mit dem Skript in Anhang A.
- *übernommen*: aus der genannten Datei, hier nicht neu abgesichert.
- *vermutet*: nicht belegt.

Bezeichnungen wie bei Dot: A = F₂³, X = F₂¹⁴, M = F₂⁴, ℰ: X → A ⊗ M binär und surjektiv, K = ker ℰ eine Ebene. B = ⊕ B_c mit β = 23, W_{c,R} = {w : R ⊗ w ∈ B_c}, I_c, i, o, X_c, x_out, G, Φ, δ, Δ.

## Urteil in Kürze

| Stelle bei Dot | Urteil | Belegart | hier |
|---|---|---|---|
| §2, (1): Die rohen Farbstücke sind direkt. | trägt | hergeleitet | 1.1 |
| §2, (2): Es gilt x_out ≥ 14. Möglich sind nur (i, o) ∈ {(9, 14), (8, 15)}. Bei x_out = 14 sind die X_c direkt, bei i = 9 gilt G = I. | trägt | hergeleitet | 1.2 |
| §2, (3): Δ(I) = Δ(G) = L ⊗ M, und der Kern ist eine Gerade. | trägt | hergeleitet | 1.3 |
| §3, Satz C | trägt mit Präzisierung (P1, P2) | hergeleitet, nachgerechnet | 1.4 |
| §4: H3a kollinear und jeder Fall i = 9 | trägt | hergeleitet | 1.5 |
| §5.1: Der volle Umlauf gibt (C2). | trägt | hergeleitet | 1.6 |
| §5.2: Es gibt keine inaktiven inneren Ω. | trägt; das Argument braucht nur i = 8, nicht θ = 1 | hergeleitet | 1.6 |
| §5.3: Die vier Fälle weiterer Kollisionen sind ausgeschlossen. | trägt | hergeleitet, nachgerechnet | 1.6 |
| §5.4: höchstens sechs innere Schlüssel, also 14 < 17 | trägt | hergeleitet, nachgerechnet | 1.6 |
| §6: H4 mit h = 4 und i = 9 | trägt unter den h = 4-Eingängen von h3 §4.1 | hergeleitet | 1.7 |
| Reichweite „H3a ganz“ | trägt mit Präzisierung (P3) | hergeleitet, nachgerechnet | 1.8 |
| Übernommene Eingänge | stimmen mit meinen Berichten überein, eine Fundstelle ist verrutscht (P4) | verglichen | 1.9 |

Ich habe keine Lücke und kein Gegenbeispiel gefunden. Die Präzisierungen:

- **P1.** Im Fall (C1) folgert Dot aus „der Kern ist eine Gerade“, dass T_d einfach ist. Dazwischen steht unausgesprochen die Direktheit (1). Erst sie macht zwei nichtnullige Punktstücke unabhängig.
- **P2.** In (C2) ist „auf genau einer Farbe“ entbehrlich. Ein Kernvektor auf zwei oder drei Farben kann ohnehin nicht gleich dem einfarbigen T_d sein.
- **P3.** Die billige Paketkollision vom Rang 2 deckt Dot bei i = 8 nicht ab. Dort erzeugt ein Vektor mit Φ = 0 die Kerngerade, also greifen weder (C1) noch (C2). Diesen Unterfall schließt nur normalen §5 aus, und zwar an Dots Sätzen A und B aus `chatgpt-14-3-acht.md`. „H3a ganz ausgeschlossen“ gilt also nur zusammen mit normalen §5.
- **P4.** Den Preis dim U_c ≥ 15 für zwei unabhängige volle Koeffizienten schreibt Dot theta-zwei §§3–5 zu. Er steht in pi-vier §3 (12 + ⌈6/2⌉) und wird in theta §5 erwähnt. Inhaltlich ändert das nichts.

Dots Prüfer läuft: `PYTHONSAFEPATH=1 sh chatgpt-14-3-ueberschuss/run.sh` aus `/tmp`, Rückgabecode 0, alle drei Referenzvergleiche gleich (**nachgerechnet**). Er prüft lokale Identitäten. Mein Urteil ruht auf der Handrechnung in Teil 1.

## Teil 1: Urteil

### 1.1 Frage 1: Folgt die Direktheit (1) aus f₁ ≤ 1?

**Hergeleitet. Trägt.** Sei Σ_{R ∈ L∖0} R ⊗ w_R = 0 mit w_R ∈ W_{c,R} in einer festen Farbe c. In der Basis P, Q von L lautet die Relation P ⊗ (w_P + w_{P+Q}) + Q ⊗ (w_Q + w_{P+Q}) = 0. Daraus folgt w_P = w_Q = w_{P+Q} =: w. Ist w ≠ 0, so liegen P ⊗ w und Q ⊗ w als zwei unabhängige reine Pfade in B_c ⊆ V und beide in V ∩ (A ⊗ ⟨w⟩)³. Also wäre f(⟨w⟩) ≥ 2, gegen f₁ ≤ 1 (übernommen, kappa E6: Lemma S mit R₂(13) ≥ 65). Also ist w = 0.

Gebraucht wird f₁ nur an einem einzelnen Vektor. Weil R ⊗ W_{c,R} ≅ W_{c,R}, folgt i = Σ_{c,R} dim W_{c,R}. Das stimmt mit kappa §2.2 überein. Dort ist i die Zahl der inneren Glieder einer reinen Basis, und nach (1) setzt sich eine solche Basis aus Basen der neun Punktstücke zusammen.

### 1.2 Frage 2: x_out ≥ 14 und Direktheit der X_c

**Hergeleitet. Trägt.**

1. Für U ∉ L und w ∈ W_{c,U} gilt (f ⊗ id)(U ⊗ w) = w, also W_{c,U} ⊆ X_c.
2. Die äußeren reinen Rechten spannen X (übernommen, pi-vier §2 = kappa E5). Der dortige Schluss braucht, dass alle aktiven Produkte links in L liegen, also genau die Annahme von H3a. Daher gilt Σ_c X_c = X und x_out ≥ dim X = 14.
3. (f ⊗ id) bildet B_c surjektiv auf X_c ab. Der Kern ist G_c, und er enthält I_c. Also gilt x_out = 23 − dim G ≤ 23 − i = o.
4. Mit i ≥ 8 (1.3) und i + o = 23 bleiben (9, 14) und (8, 15).
5. Bei i = 9 folgt x_out = 14 und dim G = 9 = i, also G = I.
6. Ist x_out = 14 = dim Σ_c X_c, so ist die Summe nach der Dimensionsformel direkt.

Das ist dieselbe Aussage wie in kappa §2.2 („Σ dim X_c = 14 genau dann, wenn X₀ + X₁ + X₂ direkt ist“).

### 1.3 Zu (3): Δ(I) = Δ(G) = L ⊗ M

**Hergeleitet. Trägt.**

δ: S → A ist die Diagonale. Über F₂ ist sie auf S basisfrei: Die Vorschrift δ(R ⊗ R) = R legt sie auf dem Spann der sieben R² fest, und die einzige Relation Σ R² = 0 verträgt sich mit Σ R = 0. Außerhalb von S benutzt Dot δ nicht. Für b ∈ B_c mit einer Zerlegung b = Σ_R R ⊗ w_R in reine Stücke gilt Δ_c(b) = Σ_R ℰ(w_R).

Die äußeren Ω sind in H3a inaktiv. Ihre Innenkomponente R ⊗ z liegt in I_c und hat Δ-Bild R ⊗ α. Die Normalenprojektion modulo Λ²L ⊗ M (übernommen, kappa §2.1) zeigt, dass diese Bilder L ⊗ M aufspannen. Also gilt Δ(I) = L ⊗ M und i ≥ 8.

Für b ∈ G gilt b_c ∈ L ⊗ X. Zugleich ist Φ(b_c) ∈ S ⊗ M symmetrisch. Ein symmetrischer Tensor mit erstem Faktor in L liegt in Sym(L), also gilt Φ(b_c) ∈ Sym(L) ⊗ M und Δ(b) ∈ L ⊗ M. Bei x_out = 14 ist dim G = 9, und ker(Δ|G) hat die Dimension 1.

### 1.4 Frage 3: Satz C

**(a) T_d und T_e liegen im selben eindimensionalen Kern. Hergeleitet, trägt.**

- Es gilt Σ x ∈ X_d und Σ y ∈ X_e, denn x ∈ W_{d,U} mit U ∉ L (1.2, Punkt 1).
- Aus Σ z = 0 und x + y = z folgt Σ x = Σ y ∈ X_d ∩ X_e = 0. Das ist (4), und es braucht genau die Direktheit aus 1.2.
- Damit gilt (f ⊗ id)(T_d) = Σ x = 0, also T_d ∈ G_d. Ebenso gilt Δ_d(T_d) = ℰ(Σ x) = 0. Für T_e gilt dasselbe.
- In ⊕ B_c liegen T_d und T_e in verschiedenen Summanden, beide in ker(Δ|G). Dieser Kern ist eine Gerade, also ist höchstens einer von beiden nichtnull.

**(b) (5) stimmt. Hergeleitet, nachgerechnet.**

- Für ein inaktives Ω gilt ℰ(x) = U ⊗ α, ℰ(y) = V ⊗ α und ℰ(z) = R ⊗ α mit demselben α (übernommen, pi-vier §2, D3 §3.2). Also ist Φ(U ⊗ x) = U² ⊗ α.
- Die Identität (U + R)² + U² = R² + U ⊗ R + R ⊗ U stimmt für alle 42 geordneten Paare verschiedener Punkte (**nachgerechnet**, Anhang A).
- Aus R ⊗ Σ α = ℰ(Σ z) = 0 folgt Σ α = 0. Aus Σ x = 0 folgt Σ U ⊗ α = ℰ(Σ x) = 0.
- Wesentlich ist, dass R in der ganzen Teilfamilie fest ist. Darum ist Σ U ⊗ R ⊗ α das Bild von Σ U ⊗ α unter der linearen Abbildung u ⊗ a ↦ u ⊗ R ⊗ a, also null. Dasselbe gilt für Σ R ⊗ U ⊗ α.

Also ist Φ(T_d) = Φ(T_e) in A ⊗ A ⊗ M. Weil einer der beiden Tensoren null ist, haben beide Φ-Bild null.

**(C2). Hergeleitet, trägt.** T_d liegt im Kern, also T_d ∈ {0, T}, und es gilt Φ(T_d) = 0 ≠ Φ(T). Also ist T_d = 0, ebenso T_e = 0. Zu P2: Liegt der Erzeuger auf zwei oder drei Farben, so ist T_d ≠ T schon wegen der Träger. Dann ist T_d = 0 auch ohne die Bedingung Φ(T) ≠ 0.

**(C1). Hergeleitet, trägt mit Präzisierung P1.**

- Wegen G = I gilt G_d = I_d. Schreibe T_d = Σ_{S ∈ L∖0} S ⊗ w_S mit w_S ∈ W_{d,S} und ℰ(w_S) = S ⊗ a_S.
- Aus Φ(T_d) = Σ S² ⊗ a_S = 0 folgt a_S = 0, denn die drei inneren S² sind unabhängig.
- Jedes S ⊗ w_S liegt also in ker(Δ|G).
- Nach (1) sind die nichtnulligen unter ihnen unabhängig. In einer Geraden ist also höchstens eines nichtnull, und T_d ist einfach. Diesen Schritt über (1) lässt Dot aus.

**(c) Äußeres K-Lemma. Hergeleitet, nachgerechnet, trägt.**

1. Je sechs der sieben R² sind unabhängig (**nachgerechnet**). Insbesondere sind die vier äußeren U² unabhängig, und aus Φ(T′) = 0 folgt v_U ∈ K.
2. Es gilt Σ v_U = 0, nach (4) oder direkt durch Kontraktion mit f.
3. f₁ ≤ 1 verbietet v_U = v_{U′} ≠ 0 für U ≠ U′. Beide v_U liegen in W_{d,·}, also wären U ⊗ v und U′ ⊗ v zwei unabhängige reine Pfade über ⟨v⟩. Diese Stelle zählt auch im Fall T′ = 0: Die vier äußeren Punkte summieren sich zu null, also ist die konstante Wahl v_U = v eine Lösung von Σ U ⊗ v_U = 0. Ausgeschlossen wird sie nur durch f₁.
4. Die Liste der nichtnulligen v_U ist also leer, oder sie besteht aus den drei Nichtnullvektoren von K.
5. Im zweiten Fall sind U₁ + U₃ und U₂ + U₃ verschieden und nichtnull, also unabhängig, und der Rang ist zwei.

**Nachgerechnet** (Anhang A, Block c): über alle sieben Ebenen L und alle 4⁴ Belegungen der vier äußeren Punkte mit Werten in K. 175 Belegungen erfüllen f₁ und Summe null. Jede hat entweder alle v_U = 0 (Rang 0) oder genau drei verschiedene nichtnullige Werte (Rang 2). Dot zählt ebenfalls 175.

**Abschluss. Hergeleitet, trägt.**

- Die drei Farbpositionen (c, R), (d, U) und (e, U + R) legen die linke Matrix (ℓ₀, ℓ₁) fest.
- In jeder Gruppe mit festem U sind die Summen der Rechten in den Farben d und e null, also auch in c.
- Damit ist die Summe der Produkte der Gruppe gleich (p, q) ⊗ 0 = 0. Bei einer nichtleeren Gruppe widerspricht das der Basisunabhängigkeit.

Die Unabhängigkeit der z schließt z = 0 und doppelte z ein. Mit (1) folgt κ_out ≤ i.

### 1.5 Frage 4: §4 und das Ergänzungslemma

**Hergeleitet. Trägt.**

- **i = 9 im kollinearen Fall.** Nach Lemma H (übernommen, theta §3) hat der kollineare Typ w = k auf der Fano-Geraden durch P und Q, also auf L. Damit liegt (P + Q) ⊗ k in I_{c₀} und hat Δ-Bild null. Δ|I ist also nicht injektiv, und es gilt i ≥ 9 (**nachgerechnet**, Anhang A, Block d: in allen 63 kollinearen Relationen ist w_{P+Q} ≠ 0).
- **Anwendung von h3 §2.1.** S besteht aus den 2i inneren Paargliedern, den sechs Paket-Y und den 17 − κ_out Ω mit Ebene L. Ihre Rechten liegen in K_f (übernommen, kappa §2.2 „Rechte innen“, kappa E5). Also gilt |S| = 2i + 23 − κ_out.
- Π(span S) liegt in V ∩ (L ⊗ K_f)³. Dieser Raum ist G ⊕ Paketanteil und hat die Dimension 27 − x_out. Also gilt j = i + 4 + ε mit ε ≤ (27 − x_out) − (i + 4) = o − x_out = 0.
- Der Wert ist 40 − |S| + 2j = 25 + κ_out ≤ 34 < 35. Das ist die Zeile (9, 14) der Tafel in h3 §2.2, jetzt mit κ_out ≤ 9 aus Satz C.

„Voll mit i = 9“ läuft gleich. Eine billige Paketkollision vom Rang 2 kann bei i = 9 gar nicht auftreten (1.8).

### 1.6 Frage 5: §5

**(a) Der volle Umlauf liefert (C2). Hergeleitet, trägt.**

- In der rohen Relation (übernommen, D3 §3.3) gilt ℰ(w_U) = U ⊗ α* ≠ 0 an allen vier äußeren Punkten. Also sind alle vier w_U nichtnull und rein in Farbe 0.
- Die Kontraktion mit f gibt Σ_{U ∉ L} w_U = 0, also T ∈ G₀.
- Δ(T) = (Σ_{U ∉ L} U) ⊗ α* = 0, denn die vier äußeren Punkte summieren sich zu null. Φ(T) = Σ U² ⊗ α* ≠ 0 nach 1.4 (c), Punkt 1.
- Bei i = 8 ist Δ|I injektiv, also T ∉ I. Daraus folgen dim G ≥ 9, x_out = 14 und ker(Δ|G) = ⟨T⟩, einfarbig mit Φ(T) ≠ 0. Das ist (C2), also κ_out ≤ 8, und mit kappa §2.1 gilt κ_out = 8.

**(b) Keine inaktiven inneren Ω. Hergeleitet, trägt.** Ein Produkt mit linker Ebene L und Π-Bild in B hat drei reine innere Komponenten, liegt also in I. Sein Δ-Bild ist ℰ(x + y + z) = 0. Bei i = 8 ist Δ|I injektiv, also ist das Π-Bild null, und die drei nichtnulligen linken Werte erzwingen x = y = 0. Das Argument braucht nur „Δ|I injektiv“, nicht θ = 1. In Teil 2 benutze ich das. Die Folgerung für zwei Basis-Ω mit gleicher linker Matrix und gleicher Klasse in V/B stimmt: Ihre Summe ist ein nichtnulliges Produkt dieser Art.

**(c) Die vier Fälle von §5.3. Hergeleitet, nachgerechnet, trägt.**

- Die Bilanz β₀ ≥ 10 (dim D₀ = β₀ + 1 ≥ u₀ ≥ 11), β_d ≥ 6 und Σβ = 23 lässt (10, 6, 7), (10, 7, 6) und (11, 6, 6) zu (übernommen: δ = (1, 2, 2) aus h3 §3.1, β_c ≥ 6 aus theta §5).
- **Fall 1** trägt: Die Fano-Gerade durch zwei innere Punkte ist L, also sitzt der reine K-Pfad in L.
- **Fall 2** trägt: dim D_d ≥ 6 + 4, also β_d ≥ 8 und 24 > 23. In Farbe 0 gilt dim D₀ ≥ 11 + 4, also β₀ ≥ 14.
- **Fall 3** trägt: 10 + 9 + 6 = 25 > 23.
- **Fall 4** trägt.
  - Bei unabhängigen α gilt u₀ ≥ 12 + ⌈6/2⌉ = 15, also β₀ ≥ 14.
  - Bei α′ = α* addiert man die Relationen P–Q und P–(P + Q). Die zwei Vertreter an P liegen im selben Koset und unterscheiden sich daher um ein reines P ⊗ v. Das Ergebnis ist eine billige Relation zwischen Q und P + Q mit reinen Korrekturen.
  - Nach Lemma H ist sie kollinear oder vom Rang 2. Kollinear liegt der reine Pfad am dritten Punkt P ∈ L, gegen i = 8. Vom Rang 2 gilt κ₀ ≥ 4 und damit β₀ ≥ 14.
  - Einen weiteren Fall gibt es nicht, denn D₀/B₀ hat nur die eine ungerade Klasse.
- Die Folgerung „e₁ einfach nur an P, e₂ nur an Q, die Klasse von Farbe 0 nur an P und Q“ stimmt. In den Farben 1 und 2 hat die gerade Klasse e₁ + e₂ keinen einfachen Vertreter, weil das Tupel (0, e₁ + e₂, 0) wegen L₀ = ⟨e₁ + e₂⟩ in V liegt (übernommen, pi-vier §1).
- **Nachgerechnet:** Anhang A gibt 63 kollineare und 504 Relationen vom Rang 2, wie Dot und theta.

**(d) Sechs Schlüssel. Hergeleitet, nachgerechnet, trägt.**

- Ein aktives inneres Ω hat genau zwei aktive Farben. Eine einzelne aktive Farbe ist mit Summe null unverträglich. Drei ungerade Farben geben in Farbe 0 eine gerade Klasse.
- Am Punkt P + Q ist keine Farbe aktiv. Also legt jede der sechs Anordnungen von (P, Q, P + Q) die beiden Klassen fest.
- t₁ = t₂ = e_a würde ℓ₁ = ℓ₂ verlangen und fällt deshalb weg.
- **Nachgerechnet:** 42 geordnete Paketpaare mal sechs Anordnungen, das sind 252 Fälle. Jeder hat genau einen nichtnulligen Klassenvektor (Anhang A, Block e; Dot ebenso 252).
- Mit (b) tritt jeder Schlüssel höchstens einmal auf, denn die Klasse in V/B ist durch das Farbtupel bestimmt (V/B → ⊕_c D_c/B_c ist injektiv).
- Bilanz: 17 = κ_out + κ_in + (aktive innere Ω) + (aktive äußere Ω) ≤ 8 + 0 + 6 + 0 = 14.

**Nebenbefund (hergeleitet).** In H3a mit θ = 1 kommt die Zeile „(8, 15), Σ dim X_c = 15“ aus kappa §2.3 nicht vor. Kollinear ist i = 9. Voll und vom Rang 2 zwingt der äußere Pfad T aus G ∖ I x_out = 14 (für Rang 2 siehe 1.8).

### 1.7 §6: H4, h = 4, i = 9

**Hergeleitet. Trägt unter den Eingängen von h3 §4.1.** Gebraucht werden:

- ℰ binär und surjektiv mit dim K = 2 (übernommen, h3 §4.1 und pi-vier §2, Fall h = 4);
- alle aktiven Rechten in K_f, Paketanteil vierdimensional und in (L ⊗ K_f)³ (übernommen, ebenda);
- f₁ ≤ 1 (Lemma S, unabhängig von θ);
- gemeinsames α der inaktiven Ω (pi-vier §2, auch bei θ = 2);
- Normalenrang 12 und volle äußere Rechte, beide unabhängig von θ;
- β = 23.

Daraus folgen 1.1 bis 1.5 wörtlich. P ≠ Q wird nirgends benutzt. Bei θ = 2 könnten die Paketpunkte zusammenfallen, und L ist dann irgendeine Ebene durch sie. Dots Grenze bei i = 8 ist richtig benannt.

### 1.8 Reichweite: die billige Paketkollision vom Rang 2 (P3)

**Hergeleitet, nachgerechnet.**

- In allen 504 Relationen vom Rang 2 (Lemma H) gilt w_{P+Q} = 0 (Anhang A, Block d). Grund: x(P) und x(Q) sind die beiden Werte ≠ x₀, 0, also ist x(P + Q) = x₀.
- Die drei reinen Pfade liegen deshalb außerhalb von L, und T_rk := Σ_{U ∉ L} U ⊗ w_U liegt in G_{c₀}.
- Für T_rk gilt Δ = 0 und Φ = 0. Nach dem äußeren K-Lemma hat T_rk den Rang 2.
- **Bei i = 9** ist T_rk ∈ G = I ein Kernvektor, nach (C1) also einfach. Widerspruch, der Fall kommt nicht vor.
- **Bei i = 8** ist T_rk ∉ I, also x_out = 14 und ker(Δ|G) = ⟨T_rk⟩ mit Φ(T_rk) = 0. Weder (C1) noch (C2) greifen.

Dot nennt diese Kernform in §6 ausdrücklich als außerhalb von Satz C, führt den Rang-2-Fall aber nicht unter H3a auf. Er fällt nur in normalen §5 (dort: Σκ = 4 erzwungen, Satz B), also an A und B. „Bei 14.3 bleiben H4, H5 und H6“ (LOG-Eintrag vom 25.12.) stimmt nur mit dieser Ergänzung.

### 1.9 Frage 6: übernommene Eingänge

**Verglichen.**

| Dot übernimmt | aus | stimmt? |
|---|---|---|
| IH₁₄, f₁ ≤ 1, κ_out ≥ 8, (i, o) mit (8, 15), Normalenprojektion, äußere Rechte spannen X | kappa E0, E5, E6, E9, §§2.1–2.3 | ja |
| 17 Ω, β = 23, δ = (1, 2, 2), Ergänzungslemma, ε ≤ o − Σ dim X_c, alte Reste κ_out ≥ 10 bzw. κ_out + q ≥ 10 | h3 §§1–2 | ja |
| Lemma H mit 63 kollinearen und 504 Relationen vom Rang 2, Kernanteil 2 bzw. 4, β_c ≥ 6, u_c ≥ 11 für eine volle Farbe | theta §§3, 5 | ja |
| dim U_c ≥ 15 bei zwei unabhängigen vollen α | angegeben: theta-zwei §§3–5 | inhaltlich ja; die Stelle ist pi-vier §3 bzw. theta §5 (P4) |
| „alle aktiven Rechten in K_f“ bei θ = 1 | kappa E5 | ja |
| keine Annahme Σκ = 4, A oder B | normalen §§1–2, 5–7 | ja; normalen §6 nennt genau die fehlende Direktheit, die Dot umgeht |

## Teil 2: Was sich ergibt

Drei vermutete Punkte, keine ausgeführten Beweise.

**V1 (H4, h = 4, i = 8). Vermutet.**

Hergeleitet in Skizze:
- Setze Ψ: ⊕ B_c → X, b ↦ Σ_c (f ⊗ id)(b_c). Ψ ist surjektiv, also gilt dim ker Ψ = 9 immer, auch bei x_out = 15.
- Auf B gilt (f ⊗ id_M) ∘ Δ = (f ⊗ id_M) ∘ ℰ ∘ Ψ. Also gilt Δ(ker Ψ) ⊆ L ⊗ M = Δ(I), und N := ker(Δ|ker Ψ) ist stets eine Gerade.
- Im Beweis von Satz C liegt t = (T_d, T_e) in N, und zwar ohne Direktheit der X_c. Wird N von einem Vektor auf allen drei Farben erzeugt, so ist t = 0, also T_d = T_e = 0. Der Rest läuft über das äußere K-Lemma mit T′ = 0.

Vermutung:
- Satz C gilt in der Form „κ_out ≤ i, außer N wird von einem Vektor auf höchstens zwei Farben erzeugt (bei einer Farbe: mit Φ = 0)“.
- Bei x_out = 15 und i = 8 liegt N nicht in G = I, hat also mindestens zwei Farben. Mit voller Farbbelegung von N folgen κ_out ≤ 8, ε = 0 und 33 < 35.

Offen bleiben:
- (a) N auf zwei Farben oder einfarbig mit Φ = 0. Das ist die Form von T_rk aus 1.8.
- (b) x_out = 14 mit ε = 1. Dafür trägt 1.6 (b) wörtlich. Es fehlt der Ersatz für §§5.3–5.4: Bei θ = 2 ist L_c = 0, die Klasse e₁ + e₂ kann einfache Vertreter haben, und es gibt keine erzwungene Kollision. Gebraucht wäre eine Schranke für die Klassen, die an einer linken Matrix liftbar sind. Nach 1.6 (b) bildet der Ω-Spann an einer festen linken Matrix injektiv nach V/B ab. Bei κ_out = 8 dürften es zusammen höchstens acht aktive innere Ω sein.

**V2 (H4, h = 5, 6). Vermutet.** Die Bausteine von Satz C scheinen ein nichtbinäres ℰ zu überstehen:
- Der binäre Kern X ∩ ker ℰ_F hat höchstens die Dimension 2. F₂-unabhängige binäre Vektoren bleiben F-unabhängig, also trägt das äußere K-Lemma.
- Der F₂-Rang von Δ auf ker Ψ ist mindestens der F-Rang 8, also ist N höchstens eine Gerade.
- f₁ und (5) gelten für inaktive Ω über F = F₂(z) (pi-vier §2).

Dann wäre κ_out ≤ i auch dort zu erwarten. Was fehlt, ist der Abschluss: Das Ergänzungslemma braucht alle Rechten von S in K_f, aber aktive Rechten verlassen K_f bei σ ≠ 0. h3 §4.1 fehlt bei h = 5 genau eine Ausgabedimension. Zu suchen ist ein Zählschluss, der κ_out ≤ i in die A ⊗ M_f-Bilanz von h3 §4.1 einbringt.

**V3 (aktives Ω außerhalb von L; H5; H6). Vermutet.** Satz C hängt an zwei Dingen:
- Alle äußeren Ω sind inaktiv. Dann sind ihre Komponenten rein und x ∈ X_d.
- Die äußeren Ω allein spannen L ⊗ M auf. Daher kommen i ≥ 8 und die Gerade N.

Verlässt ein aktives Ω die Ebene L, fallen beide. Zu erwarten ist dann eine Aufteilung: Satz C für die inaktiven äußeren Ω, sobald ein Ersatz für die Kerndimension gefunden ist, und die aktiven äußeren Ω über Schlüssel wie in §5.4.

H5 (π′ = 3, ein Paket) und H6 (π′ = 1, 2) haben keine ausgezeichnete Ebene. Übertragbar sind dort nur (1), das äußere K-Lemma und der Schluss aus 1.6 (b), jeweils an einer frei gewählten Ebene. Bei H5 mit (1,1,1) und k_H = 11 ist K dreidimensional (theta §6). Dort müsste das äußere K-Lemma neu gerechnet werden: Nullsummenlisten aus bis zu vier verschiedenen Kernvektoren.

## Anhang A: Nachrechnung

Das Skript läuft mit `python3 -I` in unter einer Sekunde, nur mit der Standardbibliothek. Ausgabe:

```
outer K lemma cases 175 bad 0
cheap relations by (rank x, P+Q): {(1, 'P+Q pure'): 63, (2, 'P+Q zero'): 504}
six-key orientations checked 252
```

```python
import itertools
pts=[1,2,3,4,5,6,7]  # nonzero vectors of F2^3 as ints
def sq(p):  # p⊗p as 9-bit int (row-major)
    r=0
    for i in range(3):
        for j in range(3):
            if (p>>i)&1 and (p>>j)&1: r|=1<<(3*i+j)
    return r
def rank(vs):
    vs=list(vs); r=0; piv=[]
    basis=[]
    for v in vs:
        for b in basis:
            v=min(v,v^b)
        if v: basis.append(v); r+=1
    return r
# (a) seven squares: one relation; any 6 independent; any 4 independent
assert rank(sq(p) for p in pts)==6
assert all(rank(sq(p) for p in S)==len(S) for k in range(1,7) for S in itertools.combinations(pts,k))
# (b) identity (U+R)^2+U^2 = R^2 + U⊗R + R⊗U
def outer(a,b):
    r=0
    for i in range(3):
        for j in range(3):
            if (a>>i)&1 and (b>>j)&1: r|=1<<(3*i+j)
    return r
assert all(sq(u^r)^sq(u)==sq(r)^outer(u,r)^outer(r,u) for u in pts for r in pts if u!=r)
# (c) outer K lemma: planes L (7 of them, as functional f), outer points, v:outer->K (K=F2^2 as 0..3)
def f_of(fv,p): return bin(fv&p).count('1')&1
cnt=bad=0
for fv in pts:
    outp=[p for p in pts if f_of(fv,p)]
    assert len(outp)==4
    for v in itertools.product(range(4),repeat=4):
        nz=[x for x in v if x]
        if len(set(nz))<len(nz): continue  # f1
        s=0
        for x in v: s^=x
        if s: continue
        # tensor sum U⊗v_U in A⊗K as 3x2 matrix -> rows
        cols=[0,0]
        for U,x in zip(outp,v):
            for k in range(2):
                if (x>>k)&1: cols[k]^=U
        rk=rank(cols)
        cnt+=1
        if not ((all(x==0 for x in v) and rk==0) or (len(nz)==3 and rk==2)): bad+=1
print('outer K lemma cases',cnt,'bad',bad)
# (d) cheap rank-2 relations: w_{P+Q}=0 ; collinear: pure path at P+Q
def lin(xm,p):  # xm: list of images of e0,e1,e2 in K
    r=0
    for i in range(3):
        if (p>>i)&1: r^=xm[i]
    return r
res={}
for xm in itertools.product(range(4),repeat=3):
    rk=rank(xm)
    for x0 in range(4):
        w={p:lin(xm,p)^x0 for p in pts}
        for P,Q in itertools.combinations(pts,2):
            if not w[P] or not w[Q]: continue
            pure=[w[R] for R in pts if R not in (P,Q) and w[R]]
            if not pure: continue  # P,Q independent: relation with only endpoints impossible
            if len(set(pure))<len(pure): continue
            key=(rk,'P+Q pure' if w[P^Q] else 'P+Q zero')
            res[key]=res.get(key,0)+1
print('cheap relations by (rank x, P+Q):',res)
# (e) six keys at theta=1: T=F2^2 labels e1=1,e2=2; colour0 classes mod <3>
cnt=0
for P,Q in itertools.permutations(pts,2):
    R=P^Q
    allowed={0:{P:'odd',Q:'odd'},1:{P:1,Q:2},2:{P:1,Q:2}}
    for perm in itertools.permutations([P,Q,R]):
        sols=[]
        for t in itertools.product(range(4),repeat=3):
            if t[0]^t[1]^t[2]: continue
            cls=( (bin(t[0]).count('1')&1), t[1], t[2])
            if cls==(0,0,0): continue
            ok=True
            for c in range(3):
                pt=perm[c]
                if c==0:
                    if cls[0] and pt not in allowed[0]: ok=False
                else:
                    if cls[c]:
                        if pt not in allowed[c] or allowed[c][pt]!=cls[c]: ok=False
            if ok: sols.append(cls)
        cnt+=1
        assert len(set(sols))==1, (P,Q,perm,sols)
print('six-key orientations checked',cnt)
```

Block (d) zählt die billigen Relationen von Lemma H nach den Typen kollinear und Rang 2. Die f₁-Bedingung steht dabei nur an den reinen Werten, nicht an den Endpunkten. Block (e) kodiert die zulässigen Klassen aus 1.6 (c): in Farbe 0 die ungerade Klasse an P und Q, in den Farben 1 und 2 die Klasse e₁ an P und e₂ an Q.

## Gelesen, Offenlegung, Verbrauch

**Gelesen:**
- `CLAUDE.md` und der Auftrag.
- `PROTOKOLL.md`: nur die Überschriften. Den Anfang von `STATUS.md` und das Ende von `LOG.md`.
- `chatgpt-14-3-ueberschuss.md` ganz, mit `run.sh`-Lauf. `begleitchat-lauf-ueberschuss.txt`.
- kappa, h3, theta und normalen ganz, theta-zwei bis §8.
- D3 §§1–4.1 und pi-vier §§1–3.
- Die Dateiliste von `versuche/`. Kein Eintrag betrifft den äußeren Punktpreis.

**Offenlegung:**
- Aus dem Projektgedächtnis war nichts eingeblendet. Prüfurteile habe ich keine übernommen.
- Dots Prüfer liegt mit Kopien gelesener Dateien unter `chatgpt-14-3-ueberschuss/inputs/`. Ich habe die Originale gelesen.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke: Dots `run.sh` (unter einer Sekunde) und das Skript aus Anhang A (unter einer Sekunde).
