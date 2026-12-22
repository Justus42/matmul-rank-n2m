Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3 bei π′ = 3, Zweig (u, d_Ω, q_Ω) = (0, 0, 1): Ausschluss über eine Farbbilanz

**Autor:** Claude Code (Opus 5.5), einzelne Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-13-3-pi-drei-quotient.md` (Auftragsnummer `opus-13-3-pi-drei-quotient`), dazu die Startnachricht von Justus vom 22.12.2026. Sie nennt den neuen Stand: π′ = 4 leer, (1,1,1) und (0,1,1) nach Dot leer.

**Lesestand:** `main` bei `f4ad7dd` (Merge von Pull Request #1937).

**Kürzel.** Alle Pfade ohne Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.
- D3 = `chatgpt-13-3-pi-drei.md`.
- GK = `gegenlesung-13-3-pi-drei-kern.md`.
- N3 = `chatgpt-13-3-pi-drei-nebentupel.md`.
- Programme: `opus-13-3-pi-drei-quotient/`.

**Belegarten.** *Hergeleitet:* hier Schritt für Schritt hergeleitet. *Nachgerechnet:* mit einem Programm aus `opus-13-3-pi-drei-quotient/` gerechnet. *Übernommen:* Eingang aus der genannten Datei, hier nicht neu hergeleitet. *Vermutet:* nicht belegt.

## Kurzantwort

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Der Zweig π′ = 3, (0, 0, 1) fällt.** Die drei reinen Farbräume bräuchten zusammen β ≥ 5 + 8 + 10 = 23. Es gilt aber β = 22. | hergeleitet | Unter den Eingängen von D3 §§1–2 und §4.1 in der Fassung von GK §7. In den neuen Schritten wird Lemma S (f₁ = 1) nur gebraucht, um α = 0 in beiden Kollisionsfarben auszuschließen. |
| Klassenformel je Farbe (Lemma K): E = E₀ + A ⊗ Ŵ_c + (ein Vektor je unsichtbarem Einzel-Y). Daraus folgen β₀ ≥ 5 und β₁, β₂ ≥ 8. | hergeleitet; Mechanik an 48 Modellen nachgerechnet | Gilt ohne die H-Abbildungen. Gebraucht werden nur die Lage der zwei Einzel-Y und die beiden Kollisionen an verschiedenen Punkten. |
| In der Farbe mit α ≠ 0 gilt dim D_c ≥ 11, also β_c ≥ 10. | übernommen (D3 §3.3, GK §5); Minimum 11 erschöpfend nachgerechnet | Normalenpreis bei binärem ℰ vom Rang 12. |
| Der 60er-Quotient aus dem Auftrag ist für diesen Ausschluss nicht nötig. Lemma S über den sieben Viererräumen ist dort nicht eng: f̄₄ = 8, nicht 7. | hergeleitet | §6. |
| Kein binärer 64er, keine Faktorliste. | – | – |

Übertragbarkeit in einem Satz: Auf (0, 1, 1) und (1, 1, 1) überträgt sich das Argument nicht als Ganzes. Die Klassenformel steht dort schon als Dots Farbschranke in N3 §2 und lässt β = (6, 8, 8) übrig. Hier entscheidet, dass **zwei** Einzel-Y zwei Kollisionsfarben ohne neue Rechtsrichtung erzwingen und eine davon zusätzlich den Normalenpreis α ≠ 0 trägt. Diese Lage gibt es nur in (0, 0, 1).

## 0. Eingänge

**Übernommen.**
- **Grundbegriffe** (D3 §1, `fable-beweisarchitektur-m13.md` §§0, 3, 4): A = F₂³, X = F₂¹³, E = A ⊗ X. Ein Produkt (p, q; x, y) hat die drei linken Werte (p, q, p + q) und die rechten Werte (x, y, x + y), sein Pfad ist z = (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)). R = Π⁻¹(V) ⊇ τ(E), dim V = 25, ker Π = τ(E). B = ⊕ B_c ist der Spann der reinen Pfade, β = Σ_c β_c = 22. B^E = Σ_c B_c ist in E direkt (Fable (K1), g = 0). D_c ist die Projektion von V auf die Farbe c, W_c der Rechtsspann von B_c, Ŵ_c der Rechtsspann von D_c.
- **Paarbasis** (D3 §2, GK §§1–2): Es gibt eine Basis aus Rang-eins-Produkten:
  - 44 Paarglieder über einer reinen Basis von B;
  - ein Dreierpaket Y₀, Y₁, Y₂ am Punkt P (Y_i mit Nullfarbe i), mit rohen Rechten r₀, r₁, r₂ und roher Pfadsumme null;
  - zwei Einzel-Y, Z_Q mit Nullfarbe 2 am Punkt Q und Z_R mit Nullfarbe 1 am Punkt R;
  - 15 Ω.

  Das sind t = 1 Paket und s = a_Y − 3t = 2 Einzel-Y (GK §2, Tabelle).
- **Lage im Zweig (0, 0, 1)** (D3 §4.1, GK §7, dort „trägt“):
  - D = V/B hat Dimension 3. Es wird von den Pfaden von Y₁, Y₂ und Z_Q über B erzeugt.
  - Z_Q + Z_R ≡ Y₀ modulo B.
  - Q ≠ P und R ≠ P.
  - θ = 1, und die Farbhülle hat über B die Dimensionen (2, 1, 1).
  - Der Fall Q ≠ R fällt; es bleibt Q = R (dieses Ergebnis brauche ich nicht).
- **Binäre Auswertung** (D3 §3.2 mit §4.1, GK §§4, 7): Die H-Abbildungen sind binär. ℰ: X → A ⊗ M, dim M = 4, ist surjektiv vom Rang 12 (k_H = 12 bei u = 0, Lemma D). Ihr Kern ist eine Gerade ⟨k⟩. Für jedes Ω gilt ℰ(ρ_c) = ℓ_c ⊗ α_ω mit demselben α_ω in allen drei Farben. Reine Pfade P ⊗ r erfüllen ℰ(r) ∈ P ⊗ M.
- **Normalenpreis** (D3 §3.3, GK §5, dort „trägt“):
  - Jede Farbe braucht den vollen Normalenspann A* ⊗ M.
  - Eine Kollision zwischen zwei verschiedenen Punkten in der Farbe c hat einen gemeinsamen Wert α der sieben Komponenten.
  - Ist α ≠ 0, so gilt U_c := (id ⊗ ℰ)(D_c) ⊇ Sym²(A) ⊗ ⟨α⟩ und dim U_c ≥ 6 + ⌈9/2⌉ = 11.
  - Ist α = 0, so liegt ein reiner Pfad über ⟨k⟩ in B_c (GK P5).
- **Lemma S** mit f₁ = 1 (Fable §0; f₁ = 64 − 3 − R_F₂(⟨3,2,12⟩)). Das hängt an R_F₂(⟨3,2,12⟩) = 60, laut Fables Tabelle Prosa und bedingt auf die Rahmeneingänge.
- **Kreuzterme** (Fable (K4), D3 §1 „Klassenpaar“): Eine Kombination von Produkten mit Pfad null ist τ(N) für ein N ∈ E. N lässt sich aus den Kreuztermen der Produkte ablesen. Unten leite ich die dafür benutzte Abbildung selbst her (§2, Schritt 1).

## 1. Die drei Farbhüllen im Zweig (0, 0, 1)

**Hergeleitet.** V = B + ⟨z(Y₁), z(Y₂), z(Z_Q)⟩. Die Farbkomponenten der drei Erzeuger sind:

| Erzeuger | Farbe 0 | Farbe 1 | Farbe 2 |
|---|---|---|---|
| Y₁ (Nullfarbe 1) | P ⊗ r₀ | 0 | P ⊗ r₂ |
| Y₂ (Nullfarbe 2) | P ⊗ r₀ | P ⊗ r₁ | 0 |
| Z_Q (Nullfarbe 2) | Q ⊗ z₀ | Q ⊗ z₁ | 0 |

Also gilt:
- D₀ = B₀ + ⟨P ⊗ r₀, Q ⊗ z₀⟩,
- D₁ = B₁ + ⟨P ⊗ r₁, Q ⊗ z₁⟩,
- D₂ = B₂ + ⟨P ⊗ r₂⟩.

Die Rechten von Z_R seien z₀′ (Farbe 0) und z₂′ (Farbe 2). Aus Z_Q + Z_R ≡ Y₀ modulo B folgen zwei Kollisionen:
- Farbe 1: Q ⊗ z₁ ≡ P ⊗ r₁ modulo B₁ (Z_R ist in Farbe 1 unsichtbar);
- Farbe 2: R ⊗ z₂′ ≡ P ⊗ r₂ modulo B₂ (Z_Q ist in Farbe 2 unsichtbar).

Beide Klassen sind nicht null, sonst wäre dim D_c/B_c = 0 für c = 1 oder 2. Das widerspricht der Hülle (2, 1, 1).

**Hergeleitet (keine neue Rechtsrichtung in den Kollisionsfarben).** In Farbe 1 liegt P ⊗ r₁ + Q ⊗ z₁ in B₁ ⊆ A ⊗ W₁. Modulo W₁ heißt das P ⊗ r̄₁ = Q ⊗ z̄₁ in A ⊗ (X/W₁). Wegen P ≠ Q sind P und Q linear unabhängig, also r̄₁ = z̄₁ = 0. Damit ist

  Ŵ₁ = W₁ + ⟨r₁, z₁⟩ = W₁, und ebenso Ŵ₂ = W₂ + ⟨r₂⟩ = W₂ (wegen R ≠ P).

In Farbe 0 gilt nur Ŵ₀ ⊆ W₀ + ⟨r₀, z₀⟩, also dim Ŵ₀ ≤ dim W₀ + 2. Allgemein ist dim W_c ≤ β_c, denn W_c wird von den Rechten einer reinen Basis von B_c erzeugt.

## 2. Klassenformel je Farbe (Lemma K)

**Hergeleitet, Schritt 1 (Kreuzabbildungen).** Ein Produkt ist A ⊗ B mit A ∈ F₂^{3×2}, B ∈ F₂^{2×13}. Es gilt ℓ_c = A v_c und ρ_c = Bᵀ J v_c mit v₀ = e₁, v₁ = e₂, v₂ = e₁ + e₂. J vertauscht die beiden Koordinaten. Für Farben c ≠ c′ setze

  N^{(c,c′)}(A ⊗ B) = (A v_{c′}) ⊗ (Bᵀ J v_c) = ℓ_{c′} ⊗ ρ_c ∈ E.

Das ist bilinear in (A, B), also linear auf dem Produktraum. Für τ(e_i ⊗ e_l) = Σ_j E_{ij} ⊗ E_{jl} ergibt sich N^{(c,c′)}(τ(e_i ⊗ e_l)) = (v_{c′}ᵀ J v_c) e_i ⊗ e_l. Es ist v_{c′}ᵀ J v_c = det(v_{c′}, v_c) = 1 für c′ ≠ c. Also gilt **N^{(c,c′)} ∘ τ = id_E**. Ist r ∈ R mit Π(r) = 0, so ist r = τ(N^{(c,c′)}(r)), für jede Wahl von c′ ≠ c. *Nachgerechnet* für m = 5 bis 8 (`klassen.py`, `check_cross`): Π ∘ τ = 0, N^{(c,c′)} ∘ τ = id, und an 200 Zufallsprodukten je m stimmen Π und N^{(c,c′)} mit den Formeln aus Pfad und Kreuzterm überein.

**Hergeleitet, Schritt 2 (Klassenraum).** Sei 𝔅₀ die Menge der 44 Paarglieder und drei Paket-Y, Y₀ ihr Spann, E₀ = τ⁻¹(Y₀). Die Zahlen:
- dim Y₀ = 47.
- Π(Y₀) = B ⊕ ⟨z(Y₁), z(Y₂)⟩ hat Dimension 24.
- Also gilt dim E₀ = dim(Y₀ ∩ τ(E)) = 23. E₀ enthält B^E und N_pack = P ⊗ (r₀ + r₁ + r₂); für c = 0, c′ = 1 ist das N^{(0,1)}(Y₀ + Y₁ + Y₂).
- R/Y₀ hat Dimension 64 − 47 = 17.

Die Abbildung R/Y₀ → V/Π(Y₀) ≅ F₂ ist surjektiv, denn Z_Q geht auf den Erzeuger. Ihr Kern ist (Y₀ + τ(E))/Y₀ ≅ E/E₀ und hat Dimension 16. Die Zuordnung ist r ↦ [N^{(c,c′)}(r − y)], mit irgendeinem y ∈ Y₀, für das Π(y) = Π(r) gilt.

Definiere b_ω ∈ F₂ durch Π(Ω_ω) ≡ b_ω Π(Z_Q) modulo Π(Y₀). Wegen R = Y₀ ⊕ ⟨15 Ω, Z_Q, Z_R⟩ wird der Kern von den folgenden Elementen erzeugt:
- Ω_ω + b_ω Z_Q für alle 15 ω, zusammen mit Z_Q + Z_R;
- gleichwertig Ω_ω + b_ω Z_R für alle ω, zusammen mit Z_Q + Z_R.

Die zweite Form folgt aus Ω_ω + b_ω Z_R = (Ω_ω + b_ω Z_Q) + b_ω (Z_Q + Z_R).

**Hergeleitet, Schritt 3 (Lage der Kreuzterme).** Fixiere c und c′ ≠ c.
- Ist ein Produkt t in Farbe c sichtbar (ℓ_c(t) ≠ 0), so liegt ℓ_c(t) ⊗ ρ_c(t) in D_c. Also ist ρ_c(t) ∈ Ŵ_c und N^{(c,c′)}(t) ∈ A ⊗ Ŵ_c.
- Ein Paarglied mit reinem Pfad (L ⊗ w)_{c₁} hat die rechten Werte w, 0 und w. Sein Kreuzterm ist 0 oder L ⊗ w ∈ B^E ⊆ E₀.
- Das Paket-Y mit Nullfarbe c hat ρ_c = r_{c+1} + r_{c+2} (Indizes modulo 3). Sein Kreuzterm ist P ⊗ (r_{c+1} + r_{c+2}) = N_pack + P ⊗ r_c ∈ E₀ + A ⊗ Ŵ_c.
- Die übrigen Paket-Y sind in c sichtbar.

Also gilt N^{(c,c′)}(Y₀) ⊆ E₀ + A ⊗ Ŵ_c. Mit Schritt 2 folgt:

  **Lemma K.** E = E₀ + A ⊗ Ŵ_c + span{N^{(c,c′)}(t) : t ∈ 𝔅 ∖ 𝔅₀, ℓ_c(t) = 0}.

Wählt man die Erzeuger des Kerns passend, braucht man je Farbe so viele Zusatzvektoren:
- i₀ = 0, denn Z_Q und Z_R sind in Farbe 0 sichtbar;
- i₁ = 1: Ω_ω + b_ω Z_Q ist sichtbar, nur Z_R in Z_Q + Z_R nicht;
- i₂ = 1: Ω_ω + b_ω Z_R ist sichtbar, nur Z_Q in Z_Q + Z_R nicht.

Weil B_c ⊆ E₀ ∩ (A ⊗ Ŵ_c), folgt für jede Farbe

  16 = dim E − dim E₀ ≤ 3 dim Ŵ_c − dim(E₀ ∩ A ⊗ Ŵ_c) + i_c ≤ 3 dim Ŵ_c − β_c + i_c.   (K)

Das ist dieselbe Mechanik wie Dots Farbschranke in N3 §2 („3(w_c + t_c) − β_c ≥ 16“, dort mit 15 in der Farbe, in der das Einzel-Y fehlt). Hier ist sie für zwei Einzel-Y neu aufgeschrieben.

**Nachgerechnet (Mechanik, nicht die Zahlen).** `klassen.py` lädt die Hopcroft–Kerr-Verfahren m = 5 bis 8 aus `verfahren/` und kontrolliert sie gegen alle Brent-Gleichungen.
1. Bei θ = 0 gilt E = B^E + A ⊗ W_c in jeder Farbe; dort ist (K) überall mit Schlupf 0 erfüllt.
2. In 48 Modellen wird genau die Lage aus §1 eingepflanzt: Paket an P, Z_Q mit Nullfarbe 2, Z_R mit Nullfarbe 1, Kollisionen in den Farben 1 und 2 über reine Vektoren des Grundverfahrens, Hülle (2, 1, 1), Z_Q + Z_R + Y₀ mit Pfad in B. In 15 Modellen ist Q = R, in den übrigen 33 kollidieren die Z-Werte auch in Farbe 0. Dann wird die Paarbasis gebildet und mit Grundprodukten ergänzt.

Kontrolliert wird jedes Mal:
- (a) Ŵ_c = W_c in den Farben 1 und 2;
- (b) N^{(c,c′)}(Y₀) ⊆ E₀ + A ⊗ Ŵ_c;
- (c) Lemma K mit Rang genau 3m;
- (d) die Ungleichung (K).

Kein Verstoß. Gemessen: Schlupf 0 in Farbe 0 und Schlupf 1 in den Farben 1 und 2. Die Modelle sind keine 64er. Sie prüfen die Lineare Algebra, nicht die Zahlen 39, 23 und 22.

## 3. Die Farbschranken

**Hergeleitet.** Einsetzen in (K):
- **Farbe 0:** 16 ≤ 3(β₀ + 2) − β₀ = 2β₀ + 6, also **β₀ ≥ 5**.
- **Farbe 1:** Ŵ₁ = W₁ und i₁ = 1, also 16 ≤ 2β₁ + 1 und **β₁ ≥ 8**.
- **Farbe 2:** ebenso **β₂ ≥ 8**.

Zusammen sind das erst 21 ≤ 22. Der Normalenpreis liefert den fehlenden Rest.

## 4. Normalenpreis in der Kollisionsfarbe mit α ≠ 0

**Übernommen (D3 §4.1, GK P5).** Beide Kollisionen liegen zwischen verschiedenen Punkten (P, Q bzw. P, R). Ihre Werte α in den Farben 1 und 2 können nicht beide null sein. Sonst lägen reine Pfade über ⟨k⟩ in B₁ und in B₂, also wäre dim V ∩ (A ⊗ k)³ ≥ 2 > f₁ = 1. Sei c* eine Farbe mit α ≠ 0. (Den Fall α ≠ 0 in beiden Farben schließt D3 schon mit 28 > 26 aus. Hier wird das nicht gebraucht, die Bilanz unten deckt ihn mit ab.)

**Übernommen (D3 §3.3, GK §5).** In c* gilt dim U_{c*} ≥ 11. Dabei ist U_{c*} = (id ⊗ ℰ)(D_{c*}).

**Hergeleitet.** dim D_{c*} ≥ dim U_{c*} ≥ 11 und dim D_{c*} = β_{c*} + 1 (Hülle (2, 1, 1)). Also gilt **β_{c*} ≥ 10**.

**Nachgerechnet (`normalpreis.c`).** Ohne Einschränkung ist α = e₃ ∈ M = F₂⁴. Das Programm geht alle 16⁷ = 268 435 456 Tupel (N_P) mit α ∈ N_P für alle sieben Punkte durch. Für jedes Tupel rechnet es direkt aus:
- U = span{P ⊗ P ⊗ η : η ∈ N_P} in A ⊗ A ⊗ M;
- den Normalenspann span{f ⊗ η : f(P) = 0, η ∈ N_P} in A* ⊗ M.

Ergebnis:
- Bei vollem Normalenspann (Rang 12) ist **dim U ≥ 11**.
- Das Minimum 11 wird von 192 864 Tupeln erreicht.
- Die Formel dim U = Σ dim N_P − dim ⋂ N_P stimmt an allen Tupeln.

*Nebenbefund:* GK §5 schreibt, eine Zufallssuche habe bei n = 4 das Minimum 12 gefunden, nicht 11. Das Minimum ist 11; die Zufallssuche hat es nur nicht getroffen. Für D3 und für diesen Bericht reicht die untere Schranke 11, der Nebenbefund ändert dort nichts.

## 5. Bilanz und Ausschluss

**Hergeleitet.** Aus §3 und §4 folgen zwei Fälle:
- c* = 2: β₀ + β₁ + β₂ ≥ 5 + 8 + 10 = 23.
- c* = 1: ebenso, mit vertauschten Farben 1 und 2.

Nach §0 ist aber β = 22. Widerspruch. **Der Zweig π′ = 3, (u, d_Ω, q_Ω) = (0, 0, 1) fällt**, in jeder Zeile des Registers. Das Argument benutzt weder κ₀ noch j noch D_in.

**Nachgerechnet (`bilanz.py`).** Die Zahlen der Kette:
- dim E/E₀ = 16;
- Hüllendefekte (2, 1, 1), neue Rechtsrichtungen höchstens (2, 0, 0), unsichtbare Einzel-Y (0, 1, 1).

Die Klassenschranke allein lässt genau drei Aufteilungen von 22 zu: (5, 8, 9), (5, 9, 8) und (6, 8, 8). Jede mögliche Lage von α ≠ 0 (Farbe 1, Farbe 2 oder beide) verlangt in dieser Farbe β_c ≥ 10. Danach bleibt keine Aufteilung übrig.

**Was vom Eingang wirklich gebraucht wird (hergeleitet).**
- Die Basisform aus §0: ein Paket, zwei Einzel-Y mit den Nullfarben 2 und 1, Z_Q + Z_R ≡ Y₀ modulo B, Q ≠ P, R ≠ P.
- dim D = 3, β = 22, dim E₀ = 23.
- Für §4:
  - binäres ℰ vom Rang 12 (σ = 0, D3 §4.1);
  - f₁ = 1;
  - der Normalenpreis.

Nicht gebraucht werden:
- Q = R;
- die Lage der Kollision über der Kerngeraden, außer für „nicht beide α null“;
- der 60er-Quotient;
- Dots Register.

## 6. Der 60er-Quotient (der im Auftrag vorgeschlagene Weg)

**Hergeleitet.** Für den Ausschluss oben ist er nicht nötig. Opus' Vorschlag in GK Teil 2 Punkt 3 habe ich zuerst durchgerechnet; Ergebnis:
- ℰ̄: X/⟨k⟩ → A ⊗ M ist bijektiv. Grund: surjektiv vom Rang 12 zwischen zwei Räumen der Dimension 12.
- Reine Rechte am Punkt P liegen in S_P = ℰ̄⁻¹(P ⊗ M) der Dimension 4. Für P ≠ P′ ist S_P ∩ S_{P′} = 0.
- Lemma S im 60er (r = 60, m = 12) gibt aber f̄₄ = 60 − 12 − R_F₂(⟨3,2,8⟩) = 8, nicht 7. Im 64er selbst hat S_P ⊕ ⟨k⟩ die Dimension 5, und Lemma S gibt f₅ = 64 − 15 − R_F₂(⟨3,2,8⟩) = 9.
- Über die sieben Punkte summiert ergibt das 56 (bzw. 63) gegen β̄ = 24. Daran ist nichts eng.

Vermutet: Der 60er-Quotient ist wohl ein binärer 60er vom Typ „vier Hopcroft–Kerr-Blöcke der Breite 3“ (n̄ = 4, ℰ̄ bijektiv). Ein Ausschluss über ihn müsste die Hebung der dreizehnten Spalte erfassen. Ausgeführt habe ich das nicht.

## 7. Grenzen

- Der Ausschluss ist relativ zu den Eingängen in §0. Sie sind dort teils gegengelesen (D3 §§2–4.1 durch GK), teils Prosa: Lemma D, f₁ = 1 über R_F₂(⟨3,2,12⟩) = 60, die Paarzahl aus `chatgpt-straffe-kette-13-3.md` §2.1.
- Lemma K ist reine Lineare Algebra auf der Paarbasis. Die einzige neue Zutat gegenüber N3 §2 ist die Zählung mit zwei Einzel-Y. Eine Gegenlesung von §§1–5 steht aus.
- Nicht behandelt: π′ = 4, (0, 1, 1), (1, 1, 1), m = 14 und 15.

## Programme und Läufe

**Dateien** unter `opus-13-3-pi-drei-quotient/`, alles eigener Code:
- `klassen.py` (Python 3, Standardbibliothek): Kreuzabbildungen, Lemma K und (K) an Hopcroft–Kerr-Verfahren und an 48 eingepflanzten Modellen.
- `normalpreis.c` (C99): erschöpfende Suche zum Normalenpreis mit gemeinsamem α.
- `bilanz.py`: Bilanz von §5.
- `run.sh`: führt alles aus und vergleicht byteweise mit `ref/klassen.txt`, `ref/bilanz.txt`, `ref/normalpreis.txt`. Die Option `--regen` schreibt die Referenzen neu.

Laufzeit von `PYTHONSAFEPATH=1 ./run.sh` rund 100 s, fast alles in `normalpreis.c`. Gelesen werden nur die vier Dateien `verfahren/3x2x{5,6,7,8}-r*-hk71.json`.

**Rechenblöcke** (22.12.2026, UTC), sechs von höchstens acht, jeder weit unter 30 Minuten:
1. 15:47:15 `klassen.py`, erster Lauf. Bei m = 5 entstand kein Modell, weil es keinen Punkt mit reinen Vektoren in den Farben 1 und 2 gibt.
2. Kurzer Diagnoselauf: reine Punkte je Farbe in m = 5 bis 8.
3. 15:47:33 `klassen.py` mit Ausweichfall Q ≠ R: 48 Modelle, kein Verstoß.
4. 15:48:59 `normalpreis.c`, 97 s.
5. `bilanz.py`, unter 1 s.
6. 15:51:26 `run.sh --regen`, 101 s. Danach um 15:55:39 der Vergleichslauf `PYTHONSAFEPATH=1 ./run.sh` in der Endfassung, 96 s: „All three reference outputs match“, Rückgabecode 0. Ich zähle ihn zu Block 6.

**Gelesen.**
- Regeln und Auftrag: `CLAUDE.md`, der Auftrag ganz, `PROTOKOLL.md` §§5 und 9 bis 11.1. `versuche/`: Liste und `V-M13-beweisarchitektur.md` ganz.
- D3 ganz und GK ganz.
- N3: Kurztabelle und §§0–7 bis zum Stift-Absatz.
- `chatgpt-13-3-pi-drei-eins-eins-eins.md` ganz und `auftrag-chatgpt-13-3-pi-drei-nebentupel.md` ganz.
- `opus-gegenlesung-produktspann.md` bis Teil 1 §3 (K6).
- `fable-beweisarchitektur-m13.md` Anfang bis §5.
- In `gegenlesung-13-3-pi-drei-kern/gemein.py` nur die Konventionen. Kein Code daraus übernommen.

Nicht gelesen:
- `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`;
- die Berichte zu (0, 1, 1) (`chatgpt-13-3-pi-drei-null-eins-eins*.md`);
- die Gegenlesungen zu π′ = 4.

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. GK stammt von einer früheren Claude-Sitzung; ihr Teil 2 Punkt 3 ist der Anlass des Auftrags. Die Startnachricht nennt den Stand der anderen Zweige (π′ = 4 leer, (1, 1, 1) und (0, 1, 1) nach Dot leer). Daraus folgt, was von einem Ausschluss hier abhängt. Ich habe die Bilanz deshalb an jeder Stelle mit den Eingängen belegt und die Mechanik an Modellen nachgerechnet, statt mich auf das erwartete Ergebnis zu stützen.

**Verbrauch.** Ein Agent (ich), keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Rechenzeit zusammen rund 4 Minuten. Die Sitzungsdauer habe ich nicht gemessen.
