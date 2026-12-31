Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots Reparatur der 14.8-Lücke (μ-Kanäle statt K₁^Ω ⊂ P₁(z)K₀)

Auftrag: `opus-gegenlesung-14-8-luecke` (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-14-8-luecke.md`). Lesestand: `main` bei `b182b44`. Gegenstand: `chatgpt-f2-14-8-luecke.md` (im Folgenden L) mit Prüferordner `chatgpt-f2-14-8-luecke/`. Alle Pfade liegen unter `erkundung/char2-allgemein/`, wenn nichts anderes dasteht.

Kennzeichnung: **[H]** hergeleitet, also Schritt für Schritt selbst nachvollzogen; **[N]** nachgerechnet, durch den Prüferlauf oder ein eigenes Programm in dieser Sitzung; **[Ü]** übernommen, mit Quelle und nicht neu hergeleitet; **[V]** vermutet. Als Urteile stehen nur „trägt“, „trägt mit Präzisierung“ und „trägt nicht“.

Abkürzungen wie in meiner Gegenlesung `opus-gegenlesung-eingaenge-siebzig.md` (OGS): DV = `chatgpt-14-8-d-vier.md`, DVR = `chatgpt-14-8-d-vier-rest.md`, D = `chatgpt-14-8-bueschel.md`, S8 = `opus-14-8-sat8.md`, AGL = `antigravity-gegenlesung-14-8-eingaenge.md`. A1–A22 und G1 sind die Punkte aus OGS.

---

## Teil 1: Urteil

### 1.0 Urteilstafel

| Punkt | Gegenstand | Urteil | Belegart |
|---|---|---|---|
| (a) | L §0: Eingänge, was übernommen wird | **trägt mit Präzisierung** (P1, P2) | [H] |
| (b1) | L §1.1: μ-Kanal, h − 5 ≤ j(U) bei u = 4 | **trägt mit Präzisierung** (P3) | [H], [N] |
| (b2) | L §1.2: u = 3, h = 8 | **trägt** | [H] |
| (b3) | L §1.3: u = 3, h = 7, Sättigung acht, r_Y = 2; r_Y = 0 | **trägt** | [H] |
| (c) | L §1.4: G1 auf den reinen u = 3-Zweig; quadratischer Zweig | **trägt mit Präzisierung** (P4) | [H], [N] |
| (d) | L §2: u = 4, Sättigung acht | **trägt mit Präzisierung** (P5) | [H], [N], [Ü] S8 |
| (e) | L §3: j(U) = 2, Normalformen (31), (40), (41), projiziertes Register | **trägt mit Präzisierung** (P6) | [H], [Ü] |
| (f) | L §4: W₀, Hebungswechsel samt RHS, Schlüsselsuche, Untergrenze für b | **trägt** | [H], [N] |
| (g) | Prüferordner, `run.sh`, Gegenproben | **trägt** | [N] |

Kein Punkt trägt nicht. Die Lücke aus OGS A2 (und die Folgestellen A5, A7, A8, A14, A18) ist für die beiden Fälle des Auftrags, (2,2,3) bei b = 0, j(U) = 1 und (2,2,4) bei b < j(U), durch einen Weg ersetzt, der die Inklusion nicht benutzt. Die Präzisierungen P1–P6 stehen in den Abschnitten unten.

### 1.1 Punkt (a): Eingänge

**[H] Benutzt L die Inklusion noch irgendwo?** Ich habe jeden Schritt von L darauf durchgesehen, ob er K₁^Ω = P₁(z)K₀ oder eine ihrer Folgen braucht: „Ω-Fehler normal“, „Gρ_t ∈ im A_t auf Ω“, „h − 5 ≤ b“, „T* ∈ P₁K₀“. In den Fällen b < j(U) braucht L keinen dieser Schritte.

- §1.2 und §1.3 arbeiten nur mit dim K₁^Ω ≤ j(U) + b.
- §1.4 benutzt G1, also den Test ohne Ω-Bedingung.
- §2 rekonstruiert K₁^Ω aus den q-Zeilen.
- §§3–4 lassen T, T′ an jeder Ω-Stelle alle acht lokalen Werte annehmen. Normal ist nur k ∈ K₀, und das folgt dort aus der Definition von K₀.

**P1 (Präzisierung zum Geltungsbereich).** L ersetzt die alte Kette nur für b < j(U). Die Fälle b = j(U) stehen weiter auf den alten Berichten. Dort gilt die Inklusion, denn K₁^Ω = P₁K₀ bei b = j(U) (OGS §1.1):

- u = 3, b = j(U) = 1: DVR §§5–7 mit (4). In OGS ist das A19, nur [Ü] im Gang und [N] im Lauf.
- u = 4, b = j(U) = 2, h = 7, dim V_sat = 7: DV §6.1 (D₃-Masken), §6.2 und §§7.1–7.3 (108 Tafeln, Punktpreis am Punkt 7).
- j(U) = 0: K₁^Ω = 0, also trivial.

L §0 schreibt „Nicht übernommen: … die Normalität aller Ω-Fehler in §§6–7“. Das ist für b < j(U) richtig. Für (2,2,4) insgesamt braucht man DV §§6.1–7.3 aber weiter, und zwar im Fall b = 2. Die Kopfzeile von L, „(2,2,4), b<j(U): ausgeschlossen“, sagt das korrekt; die Wegdatei muss es ausdrücklich führen.

**P2.** L §0 nennt DV §2 als Eingang. Dort steht die Liste der 1784 Masken; DV §2 ist von AGL gegengelesen. L benutzt daraus die Aufteilung dim V_sat ∈ {7, 8} und die Rang-eins-Geometrie aus DV §2.4. Die drei D₃-Normalformen stammen aus DVR §3.1, `classify3.py`. Weder L noch ich haben sie neu hergeleitet ([Ü]). Die drei D₂-Normalformen aus DV §6.3 hat AGL gegengelesen. Die sieben D₂-Resttafeln rechnet L in `normalcheck.py` direkt nach: B* = 23, 23, 22, 22, 21, 23, 22. Das kommt im Lauf wieder ([N]).

### 1.2 Punkt (b): §1.1–§1.3

**(b1) μ-Kanal [H], [N].**
- Die drei lokalen Bedingungen und der lokale Dreiraum stimmen mit OGS §1.1 überein.
- [N] Ein eigenes Skript zählt alle 42 binären Rang-zwei-Matrizen A durch. Für jede gilt:
  - Der lokale Lösungsraum hat 8 Elemente.
  - Er enthält P₁⟨N⟩.
  - Jedes ℓ × n mit n ∉ ⟨a₀, a₁⟩ liegt darin, aber nicht in P₁⟨N⟩.
- `counter.py` (Modell M) läuft im Prüferordner gleich der Referenz. M ist nur ein lokales Modell, wie L selbst sagt.

**[H] h − 5 ≤ j(U) bei u = 4.**
1. Bei u = 4 ist jedes Y ein Graphpaar, also W_{G,Y} = 0 für G ∈ V.
2. Schreibe W_G = z₀T₀ + z₁T₁ mit T_i ∈ K₁. Auf Y gilt T_{i,t} = κ_t k_{i,t}, also z₀k₀ + z₁k₁ = 0. Daraus folgt k₀ = k₁ = 0, also T_i ∈ K₁^Ω.
3. Damit liegt W(V) in P₁K₁^Ω. Die Auswertung bei v liegt im F-Spann der linearen Syzygien von U.
4. Also h − 5 ≤ j(U) ≤ 3.

**P3.** L schreibt in Klammern „bereits K₁ = K₁^Ω“. Das wird nicht gebraucht und ist so nicht begründet: Die κ-Teilbarkeit schließt ein T ∈ K₁ mit T_Y ≠ 0 nicht allgemein aus. Gebraucht wird nur W(V) ⊂ P₁K₁^Ω, und das folgt wie in Schritt 2.

**(b2) u = 3, h = 8 [H].**
1. Die gemeinsame binäre Nullfarbe z* auf Y folgt wie in DV §3.3. Diese Stelle hängt nicht an A2.
2. Bei b = 0 ist die Zerlegung W_{aφ} = z₀T₀ + z₁T₁ eindeutig. Zwei Zerlegungen unterscheiden sich um (z₁c, z₀c), und c läge in K₀ = 0.
3. Daher ist a ↦ T*_a = z*₀T₀ + z*₁T₁ linear, mit Werten in K₁^Ω. Dieser Raum hat Dimension ≤ 1.
4. Somit hat a ↦ W_{aφ}(z*) Rang ≤ 1.
5. An einer Ω-Stelle mit φρ_t(z*) ≠ 0 hat die Einschränkung auf diese Stelle allein schon Rang zwei, weil ℓ_t(z*) ≠ 0. Widerspruch.
6. Der Brent-Schluss ist derselbe wie in DV §3.2. Er ist dort von A2 unabhängig.

Der Fall b = 1 = j(U) bleibt bei DV §3.3, wo die Inklusion gilt (P1).

**(b3) u = 3, h = 7, Sättigung acht, r_Y = 2 [H].** Jeden Schritt habe ich nachvollzogen:
- E ⊗ φ = V ∩ (A ⊗ φ) hat Dimension 2, und H(v) ∩ Eφ = 0.
- Graphdarstellung H_i(v) = F_i + a_i(v)φ.
- Am Zusatzblock gilt π(F_iρ(v)) + a_i(v)v₀ = 0. Daraus folgen c_i = π(F_i x₀) und d_i = π(F_i x₁).
- Die d_i spannen E: sonst wäre dim V ≤ 6.
- Die Identität v₀W_{F_i′}(v) + v₁W_{d_iφ}(v) = 0 gilt polynomial. Setzt man z = (0, 1) ein, folgt W_{aφ}(0, 1) = 0 für alle a ∈ E.
- Weil dim E = 2 ist, folgt φρ_t(0, 1) = 0 auf Ω. Auf den reinen Y-Stellen gilt φρ = 0, am Block L = z₀.
- Der Brent-Widerspruch folgt wie oben.

**r_Y = 0 [H].** Wie OGS §1.1 Punkt 4: Der Auswertungsrang von P₁K₁^Ω ist ≤ j(U) = 1 < 2. Für r_Y = 2 bei dim V_sat = 7 bleibt DVR §4 (OGS A17); er ist von K₁ unabhängig.

### 1.3 Punkt (c): §1.4

**P4 [H].** Der Satz in L, „u = 3 mit reinem zusätzlichen Block hat dieselbe notwendige Y-Potentialhülle“, nennt nicht den eigentlichen Grund. Der Grund ist Monotonie in zwei Teilen.

1. *Die Erzeugung ist von u unabhängig.* `h6search.py` verlangt nur:
   - c = 4 und lineare Bewegung (DV §5);
   - dim ker(T → T(p)) ≤ 2, also rank T(p) ≥ 2;
   - Σ dim ker ≥ 9 und am Ende B* ≥ 23;
   - Rang drei der F₄-Relation.

   Keine dieser Bedingungen benutzt u = 4. B* ≥ 23 folgt bei u = 3 aus P + C₃ = 23. Dieselben 1495 Tafeln liegen schon DV §8.2 für u ≤ 3 zugrunde (AGL, trägt mit Präzisierung).
2. *Die Produktmenge ist eine Obermenge.* Im reinen linearen Zweig gilt T_Y = 0. Also ist auch am Zusatzblock (Einzel oder Dreier) ℓ_t × Gρ_t = 0 für alle G. Diese Produkte erfüllen genau die Y-Bedingung, die `h6ypure.cpp` für jede Rang-eins-Linksmatrix zulässt. Die Ω-Produkte sind dort bis auf die weggelassene Normalenbedingung voll zugelassen.

Der Zielspanntest ist monoton. „Brent-voll 0“ gilt deshalb auch für u = 3. [N] Der Lauf gibt wieder 1495 Modelle und Brent-voll 0. Das ist dieselbe Zahl wie mein G1 in OGS.

**Quadratischer Zweig [H].**
- Es gibt mindestens zwei unabhängige Quadriken q_G ohne gemeinsamen linearen Faktor.
- Auf Y teilt κ_t jedes q_G(z)k_t. Also ist k_t = 0 auf Y.
- Auf Ω folgt ℓ_t · k_t = 0, also k ∈ K₀.
- Bei b = 0 ist das unmöglich. Bei u = 4 gilt der alte Ausschluss (OGS A10).

Der nichtreine lineare Zweig bei u = 3 bleibt bei DVR §2 (OGS A15).

### 1.4 Punkt (d): §2

**Sichtbarer Quadrikschlüssel [H].**
- Wegen dim E ≥ 2 und reinem Y gilt φρ_t = 0 auf Y.
- q ↦ (q × a, q × b) ist injektiv und linear, weil ⟨a⟩ ∩ ⟨b⟩ = 0. Also liegen die neun Koeffizientenspalten von q_t = ℓ_t φρ_t in U_r, und die q-Zeilen spannen einen Raum Q mit dim Q ≤ 4.
- Ein aktiver Typ (A, φB) ist durch q eindeutig bestimmt.
- Der Test in `phitest.cpp` ersetzt die wirkliche Auswahl durch alle 126 Typen mit q ∈ Q. Er ist monoton.
- Y trägt in der φ-Projektion nichts bei.
- [N] Kein Raum der Dimension ≤ 3 trägt die drei projizierten Ziele. 1890 Räume der Dimension 4 tragen sie.
- [H] Die fünf Erzeuger in `phi.py` erzeugen GL₃ × GL₂: S₃ samt einer Transvektion außen, Tausch und z₀ ↦ z₀ + z₁ innen. Die Bahnsumme ist 3·504 + 252 + 126 = 1890 ([N]).

**Rekonstruktion von K₁^Ω [H], [Ü].**
- Die Bedingung „T(v) im F-Spann der drei q(v) × a“ ist linear in q_t. Deshalb genügt eine Basis von Q, wie L sagt.
- Dass die drei q(v) × a unabhängig sind, sichert `phi.py` für alle fünf Vertreter durch `assert len(B)==3` über GF(512) ([N]).
- Dass diese drei Vektoren alle linearen Syzygien sind, braucht zwei Eingänge:
  - die Identifikation „Vektoren mit Spalten in U_r ⊗ F, orthogonal zu ℓ(v)“ = „lineare Syzygien von U“ aus DV §1.1 und D §3 [Ü];
  - j(U) ≤ 3 aus D §3.3 [Ü].
- Die Minorengrade (≤ 7 < 9) habe ich nachgezählt. Die Auswertung an einer Stelle vom Grad 9 ist deshalb generisch.

**P5.** L begründet die Unabhängigkeit der q(v)-Komponenten nur in Prosa („ein Linearfaktor·φ … null“). Diese Begründung habe ich nicht nachvollzogen. Für den Schluss genügt aber die Rangprüfung in `phi.py`. Die Wegdatei sollte diese als Beleg führen.

**Bahn 252 [H].**
- Die wirklichen q-Zeilen spannen ganz Q. Wenn die Kandidaten mit Normale ≠ 4 nur einen Dreierraum spannen, gibt es ein Funktional auf Q, das auf ihnen verschwindet, aber nicht auf Q.
- Es liefert ein Nichtnullwort in U_r, das nur an Stellen mit Normale 4 getragen ist.
- Die Kandidatenhülle ist größer als die wirkliche Auswahl. Der Schluss ist daher konservativ.
- DV §3.1 (OGS A4) verbietet dieses Wort.

**h = 8 und Bahn 126 [H], [N].**
- h = 8 bräuchte drei zulässige Außenrichtungen; alle Bahnen haben ≤ 2.
- Bei h = 7 bleibt E = ⟨1, 2⟩, mit W_{e₁φ} = z₁T_b und W_{e₂φ} = z₀T_a. `sat8.py` prüft das mit `assert`.
- Damit ist b = 0, nicht b ≥ h − 5.

**Voller Siebenerraum (`sat8.py`) [H], [N], [Ü].**
- [Ü] Die Normalform X = {(y, s) : τ_k(y) = c_k s} stammt aus S8 §1. S8 ist von Helium gegengelesen (#2073). `normalcheck.py` zählt die 189 Spalträume unabhängig und erhält dieselbe Menge.
- [H] Die Menge der 189 ist unter GL₃ × GL₂ abgeschlossen (`models()`). Deshalb darf man E und Q zugleich normieren.
- [H] Die Eichung F_i → F_i + aφ mit a ∈ E lässt zwei freie Fehlerbits je F_i, also 2¹⁰ Tafeln. Sie ändert c; alle vier c werden gerechnet.
- [H] Bei φρ_t = 0 folgt aus den zwei Kanalidentitäten T_a,t = T_b,t = 0, also W_{F_i},t = 0. W₀ ist damit richtig gefasst.
- [H] Die Lösung F_iρ ist eindeutig modulo λ_i ℓ: Der homogene Fall (y₀, y₁) = λ(a₀, a₁) folgt aus den drei Koeffizientengleichungen.
- [H] Differenzen zweier Hebungen liegen in W₀.
- [N] Der Lauf gibt 774 144 Tafeln und keinen Überlebenden.

### 1.5 Punkt (e): §3

**j(U) = 2 bei u = 4, h = 7, dim V_sat = 7 [H], [Ü].**
- Die Koszul-Hebung in L §3.1 ist eine elementare Fassung des Schritts, den ich in OGS A9 nur übernommen hatte. Den Schritt modulo X₀ habe ich nachvollzogen: X₁, X₂ sind teilerfremd, also Q₀₂ = X₂L₀ und Q₀₁ = X₁L₀ mod X₀.
- Der neue Schluss auf die Rechtsform:
  1. W_G(v) = v₀T₀(v) + v₁T₁(v) liegt im F-Spann der linearen Syzygien.
  2. Bei U = ⟨Q⟩ ⊕ L·P₁ hat jede lineare Syzygie die Form L_t(a_t × r).
  3. Also gilt W_G(v)_t = ℓ_t(v) × r_G ψ(ρ_t(v)), wenn man L_t mit ψ(ρ_t(v)) und a_t mit ℓ_t(v) identifiziert. Die Rahmenskalierung stammt aus DV §4 und §6.2 (6); dass L die Auswertung einer rechten Form ist, aus J = HP₁ und k_H = m [Ü].
  4. Dann liegt G − r_Gψ in H(v). H(v) ist der Kern auf ganz Hom(X, A) ⊗ F und hat Dimension 5.
  5. Für ein Rang-eins-G hat die Differenz Rang ≤ 2, ist also null. Daraus folgt φ ∝ ψ.
  6. Bei D₂ sind φ₁, φ₂ unabhängig, bei D₃ φ₁, φ₂, φ₃. Widerspruch.
- Bei j(U) ≤ 1 widerspricht h − 5 = 2 ≤ j(U).

**P6.** In Schritt 3 steckt die Identifikation der normierten mit den rohen Syzygien. Sie ist so übernommen wie in DV §4 selbst. Die Wegdatei sollte sie als Eingang führen.

**(31), (40), (41) [H].**
- (31): T_i − L_{G,i}T hat Y-Teil null. Daraus folgt W_G = L_G T + M_G T′ mit T′ ∈ K₁^Ω.
- T ist nur bis T + cT′ bestimmt. Das ist die Normierung M ~ M + L.
- (40) folgt aus dim K₁^Ω = 2 bei b = 0.
- (41) folgt aus K₁^Ω = ⟨T, z₀k, z₁k⟩ bei b = 1. Die Dimension 3 wird gebraucht, weil P₁k generisch nur Rang eins hat.
- Der Fall b = 2 gehört nicht hierher (P1).

**Zweierminoren bei ω [H].**
- D₂: H(ω) ∩ D₂ = 0, also ist W auf D₂ bei ω injektiv. Das erzwingt det(L, M)(ω) ≠ 0.
- D₃: Der Erzeuger von H(ω) ∩ D₃ hat drei Koeffizienten ≠ 0. Also ist jeder Koordinaten-Zweierraum injektiv, und alle drei Minoren müssen bei ω nichtnull sein.
- `ok()` in `fullgen.py` prüft alle Paare. Die Auswertung bei z = (1, ω) über die Bitabbildung (1, ω, ω², 1, …) stimmt.

**Projiziertes Register [H].**
- W(a, ·) ist injektiv: ℓ × p ist für Rang-zwei-A ein nichtnulliger linearer Vektor. Deshalb verliert das Wörterbuch `Wlist` keine b.
- Eine Stelle mit Projektion null hat T = T′ = 0, weil die Determinante nicht verschwindet. Sie liegt also in W₀.
- In Modus 31 wird r_Y = 1 durch „genau eine Richtung d“ erzwungen. Zwei verschiedene Richtungen sind r_Y = 2 und gehören zu DVR §4.
- Die Normierung der inneren GL₂ ist zulässig: Der Stabilisator von z₀ vertauscht z₁ und z₀ + z₁.
- Der Zielspanntest auf der Projektion ist monoton.

### 1.6 Punkt (f): §4

**Hebungswechsel samt RHS [H].**
- F_i → F_i + c₁G₅ + c₂G₆ ändert die Relation e_iᵀF_i um c₁a_iφ₁ + c₂b_iφ₂. Neue RHS-Bits entstehen also genau dort, wo a_i bzw. b_i die Koordinate enthält.
- `fullmodels()` zählt bei D₂ genau diese Bits auf (6, 4 bzw. 3 Bits), bei D₃ alle acht RHS und bei `shared` alle vier c.
- Jedes wirkliche Paar (Code von F_i, RHS) lässt sich auf (Komplementvertreter, irgendeine RHS) bringen. Beide Seiten werden vollständig aufgezählt.
- Die Normalform (7) mit α_i, β_i ≠ 0 an Stellen mit a_i = 0 bzw. b_i = 0 hat B* < 23 und fällt vorher ([N] `normalcheck.py`).

**W₀ [H].** W₀ ist eine Obermenge der wirklichen Produkte ohne Fehler:
- Ω-Produkte mit φ-Projektion null und F_iρ = λ_iℓ;
- Rang-eins-Produkte mit F_iρ ∥ p;
- freie φ-Koordinaten nur dort, wo alle Rang-eins-Spalten zu diesem φ den Punkt p haben.

Je Typ genügt eine Hebung, weil zwei Hebungen sich um ein Element von W₀ unterscheiden.

**Schlüssel [H].**
- Modus 31: Der Schlüssel ist T mod d⊗P₁, zusammen mit T′. Die Reduktion `red` ist eine lineare Projektion. Jede Schlüsselkoordinate ist also ein Funktional, das auf d⊗P₁ verschwindet und damit auf dem Y-Teil κd. Deshalb liegen die Spalten in U_r, und dim Z ≤ u.
- Der Schlüssel eines Typs ist eindeutig, weil die Minoren nicht verschwinden.

**Vollständigkeit der Suche in `key.cpp` [H], [N].**
- [H] Das Pivot-Argument trägt:
  - `Bas::red` reduziert vollständig. Ein Nichtnullbit des Restes ist daher ein Funktional, das auf dem bisherigen Spann verschwindet, auf dem Ziel aber nicht.
  - Jeder erfolgreiche Oberraum Z′ ⊃ Z enthält einen Schlüssel aus Z′ \ Z, dessen Produkt an diesem Bit nichtnull ist.
  - Die Duplikatentfernung `seen` ist zulässig, weil B nur von sp abhängt.
- [N] **Eigene Gegenprobe G-A:** Ich habe die Suche erschöpfend nachgebaut (`keybf`, Patch in §1.8). Sie zählt jeden Raum auf, der von höchstens u Kandidatenschlüsseln erzeugt wird, ohne Pivot und ohne Abbruch. Auf allen 7424 Tafeln:
  - 4224 Schlüsselräume tragen den Zielspann.
  - Alle 4224 scheitern am lokalen Test, keiner besteht.
  - Die Verteilung je Modell und Modus ist gleich der in `key.txt`: same 31: 1728, same 41: 2304, diff23 31: 192, sonst 0.
  - Laufzeit 12,6 s.

**Untergrenze für b [H].**
- Ein Λ : Z → A mit a_{t,0} · Λ(z_t) = a_{t,1} · Λ(z_t) = 0 an allen Kandidaten der Hülle liefert k = Λ ∘ z.
- k liegt in U_r³, weil jedes Funktional auf Z eine Kombination von Schlüsselspalten ist. Es erfüllt die K₀-Bedingungen an allen wirklichen Stellen, denn die wirklichen Stellen sind eine Teilmenge der Hülle, und Schlüssel 0 gibt Λ(0) = 0.
- k ist nichtnull, weil Z von wirklichen Schlüsseln erzeugt wird.
- Die Hülle hat mehr Bedingungen als die wirkliche Auswahl. Die Zahl aus der Hülle ist also eine Untergrenze für b.
- Schwelle: 0 in den Modi 31 und 40, 1 in Modus 41. Das entspricht den Fallannahmen b = 0 bzw. b = 1.

Dasselbe Muster gilt für j. Die Auswertung bei x ∈ GF(8192) ist generisch, weil die Minorengrade ≤ 3u ≤ 12 < 13 sind.

**[N] Eigene Gegenprobe G-B (Mutanten von `keybf`):**

| ausgeschalteter Filter | Räume mit Zielspann | davon lokal bestanden |
|---|---:|---:|
| keiner | 4224 | 0 |
| j | 4224 | 0 |
| Normalenverbot | 4224 | 0 |
| j und Normalenverbot | 4224 | 0 |
| b | 4224 | **4224** (same 31: 1728, same 41: 2304, diff23 31: 192) |

Der Ausschluss der 4224 Tafeln hängt also allein an der b-Untergrenze. Die beiden anderen Filter sind für das Ergebnis entbehrlich, wie L sagt. Der Zeuge der Mutante `weak-b` aus dem Prüferordner (Tafel 36) gehört zu diesen 4224. `witness.py` misst dort sichtbares b = 1. Im Fall u = 3, b = 0 ist das ein Widerspruch. Der Fall u = 3, b = 1 ist DVRs Fall (4) (P1).

### 1.7 Punkt (g): Prüferordner

[N] Umgebung: Python 3, g++, vier Kerne, `PYTHONSAFEPATH=1`. `run.sh` lief in einem Arbeitsverzeichnis außerhalb des Repos:

| Lauf | Rückgabecode | Laufzeit | Ergebnis |
|---|---:|---:|---|
| `sh run.sh` | 0 | 137,9 s | `SHA256SUMS` stimmt; 14 Referenzvergleiche „identisch“ (h6search, h6ypure, normalcheck, counter, phitest, phi, sat8, fullgen, full0, full1, refine, key, mutant, witness); „Referenzvergleich identisch; korrigierter Endrest leer.“ |

Bei Dot liefen 160 s. Die eingebaute Mutante `key weak-b` wird erkannt. `run.sh` bricht ab, sobald `key.out` eine PASS-Zeile enthält.

### 1.8 Eigene Gegenproben

- **G-A, G-B** (§1.6): `keybf.cpp` entsteht aus `key.cpp` durch drei Änderungen.
  - Eine Methode `brute()` zählt Schicht für Schicht alle Räume sp ⊂ ⟨Schlüssel⟩ mit dim ≤ u auf. Je Raum baut sie B aus allen Gruppen in sp, prüft die Ziele und ruft bei Erfolg den unveränderten `local()` auf.
  - Die Schalter `b`, `j`, `n` setzen die drei Bedingungen in `local()` außer Kraft.
  - `full.in`, `full0/1.out` und `refine.in` habe ich mit den Programmen des Ordners neu erzeugt. `full0.out` und `refine.out` sind byte-gleich mit der Referenz.
- **G-C (Mutante für `sat8.py`):**
  - (i) Ohne die τ-Relationsprüfung der Hebungen (`v=None` als 0 behandelt) bleibt das Ergebnis leer: 774 144 Tafeln, keine überlebt, 93 s. Der Ausschluss hängt also nicht an der Relationsprüfung.
  - (ii) Zur Kontrolle, dass der Test überhaupt etwas ausschließt: Ich habe die F_i-Fehler von den zwei Kanälen entkoppelt, also an jedem aktiven Typ beliebige rechte Werte in X zugelassen. Dann erreichen alle 48 getesteten (Modell, c)-Paare der ersten 12 Modelle den Zielspann.
  - Der Ausschluss liegt also genau an der Kanalbindung W_{F_i} ∈ P₁⟨T_a, T_b⟩.
- **G-D** (§1.2): lokaler Dreiraum an allen 42 Rang-zwei-A.

---

## Schlusszeile

**14.8:** Die Lücke aus OGS A2 ist für die zwei offenen Fälle geschlossen, (2,2,3) bei b = 0, j(U) = 1 und (2,2,4) bei b < j(U), jeweils h = 6, 7, 8. Nach meinem Urteil ist 14.8 damit relativ zu den Eingängen lückenlos ausgeschlossen. Relativ zu den *gegengelesenen* Eingängen gilt das noch nicht: Einige Eingänge sind selbst ungelesen oder nur als Eingang gelesen.

- **Ungelesen:**
  - DV §§6.1, 6.2, 7.1–7.3: (2,2,4), h = 7, b = j(U) = 2. Gelesen ist dort nur §6.3, durch AGL.
  - DVR §3.1: Herleitung der drei D₃-Normalformen, `classify3.py`. L, OGS A16 und diese Gegenlesung führen sie nur als Eingang.
- **Nur als [Ü] Gang und [N] Lauf gelesen:**
  - DVR §§5.2–7: (2,2,3), h = 7, r_Y = 1, b = 1 (OGS A19).
  - Die Koszul-Schritte in DV §4.
- **Übernommene Rahmeneingänge:** D §§2–3 (j(U) ≤ 1 bzw. ≤ 3, Formalkerne, Q_R ∈ U), die Identifikation normierter und roher Syzygien (DV §1.1, §4, §6.2), GP §§3.4, 4 und B-040.
- **Gegengelesen, aber nicht in dieser Sitzung:** S8 §1 (Helium #2073), DV §2, DV §6.3, DV §8.2, CX §2 (AGL).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[V] Ein kleines Zertifikat für den neuen Kern.** G-B zeigt: Von den 7424 Tafeln erreichen genau 4224 Schlüsselräume den Zielspann, und jeder fällt nur an der b-Untergrenze. Ein Zertifikat bräuchte dann zwei Teile. Für die 4224 Räume bräuchte es je ein explizites Λ ≠ 0 mit den K₀-Bedingungen auf der Hülle. Für alle übrigen Räume aus höchstens u Schlüsseln bräuchte es einen Nachweis, dass sie die Ziele nicht spannen; das liefert der Suchbaum. Ich vermute, dass das für Lean deutlich kleiner ist als die 63 Mio. Ergänzungsprüfungen in `full.cpp`.
2. **[V] Die Fälle b = j(U) lassen sich ins selbe Register holen.** DVRs Fall (4) ist strukturell Modus 41 mit u = 3. DV §7 (b = 2) wäre ein Modus „42“ mit W_G = P_G k₁ + Q_G k₂ und u = 4. Ich vermute: Rechnet man beide mit `fullgen`/`full`/`key` nach, fallen sie ebenfalls. Dann wären die ungelesenen DV §§6.1–7.3 und die nur übernommenen DVR §§5.2–7 nicht mehr nötig. Die Kette zu 14.8 hinge dann für h = 7 nur noch an einem einzigen Programmtyp.
3. **[V] Der b-Schluss trägt vermutlich auch bei den kleinen u.** Die sichtbare K₀-Untergrenze aus der Schlüsselhülle ist ein allgemeines Werkzeug. Sie braucht weder Normalität noch j. Ich vermute, dass sie in der H6- und 14.3-Kette Stellen ersetzen kann, an denen bisher „Fehler normal“ angenommen wird. Ob dort dieselbe Lücke wie A2 vorkommt, habe ich nicht nachgesehen.

---

## Verbrauch und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenzeit:
  - `run.sh` 138 s;
  - Neuerzeugung von `full.in`/`refine.in` etwa 2 min;
  - G-A 13 s, G-B fünf Läufe zu je etwa 13 s;
  - G-C (i) 93 s, G-C (ii) unter 2 min;
  - G-D unter 1 s.
  - Kein Rechenblock über 30 Minuten.
- Eingeblendet war nichts, was ein Prüfurteil vorwegnimmt. Im Kopf von `LOG.md` steht Dots Zusammenfassung von L. Ich habe sie als Behauptung gelesen.
- Gelesen:
  - `CLAUDE.md`; Gliederung von `PROTOKOLL.md`; Kopf von `STATUS.md`; Ende von `LOG.md`;
  - der Auftrag und `auftrag-chatgpt-f2-14-8-luecke.md`;
  - L ganz; OGS ganz;
  - DV §§0–8.1 (§§6–7 nur zur Abgrenzung in P1); DVR §§0–5.1;
  - AGL (Urteilstafel und offene Eingänge); `opus-gegenlesung-astra-vh-14-8.md` (Ausschnitte);
  - die Einträge zu S8 in `erkundung/stand.yml`;
  - alle Quelltexte im Prüferordner außer `refine.py` und `witness.py`, die ich nur überflogen habe.
- Diese Datei ändert weder `stand.yml` noch einen Status.
