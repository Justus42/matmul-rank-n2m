Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 mit θ ≥ 1, zweiter Anlauf: Hängestellen H1 bis H7 bei ⟨3,2,14⟩ über F₂

Auftrag `auftrag-opus-14-3-theta-zwei.md`. Grundlage ist `opus-14-3-theta.md` (im Folgenden „Vorgänger“) mit den Hängestellen H1 bis H7. Ergebnis in einem Satz: **H1 fällt in allen drei Zweigen.** Dafür übertrage ich die Klassenformel (Lemma K) auf die Zweige mit Paketen und wende Lemma S an der Kernebene K an. Ansatz (A) ist in allen (0,0,1)-Zweigen von selbst erfüllt und liefert nichts Neues. H2 bis H7 bleiben offen. Bei H3a ist die Stelle jetzt genau benannt: Der Widerspruch steht, sobald κ₀ = 8 ist, also hängt H3a an H7.

## Tafel

| Hängestelle | Teil | Ergebnis | Belegart | Eingänge | § |
|---|---|---|---|---|---|
| (A) | farbweise Gleichheit \|Y_c\| = 27 − dim D_c in H1, H2 | in allen (0,0,1)-Zweigen von selbst erfüllt, kein Gewinn | hergeleitet, nachgerechnet (`kette.py`) | E1, E5 | 2 |
| H1 | π′ = 5, (0,0,1), alle Typwahlen | **ausgeschlossen**: Klassenformel β_c ≥ 7; eine volle Farbe gibt 23 > 22; drei billige kollineare Farben geben f(K) ≥ 4 > 3 | hergeleitet, nachgerechnet (`kette.py`, `kern.py`, `kreuz.py`) | E0–E4, E7 | 3.2 |
| H1 | π′ = 4, (0,0,1), siebte Y | **ausgeschlossen**: β_c ≥ (8,7,7); eine volle Farbe gibt 24 > 23; drei billige kollineare Farben geben f(K) ≥ 4 > 3 | hergeleitet, nachgerechnet | E0–E4, E7 | 3.3 |
| H1 | π′ = 3, (0,0,1), Q ≠ R | **ausgeschlossen**: β_c ≥ (7,8,8); eine volle Farbe gibt 25 > 24; drei billige kollineare Farben geben f(K) ≥ 4 > 3 | hergeleitet, nachgerechnet | E0–E4, E7 | 3.4 |
| H2 | π′ = 3, (0,0,1), Q = R, voll + billig kollinear | **offen**, 24 = 24; Gleichheitsstruktur verschärft (dim Ŵ₀ = 8, dim W₁ = 8, E₀ ∩ A ⊗ W₁ = B₁, dim U₂ = 11, D₂ ∩ A ⊗ K = 0, dim U₁ ≤ 7) | hergeleitet | E1–E4 | 4 |
| H2 | π′ = 3, (0,0,1), Q = R, billig + billig | **offen**, 22 ≤ 24; f(K) = 3 aus den bekannten Vektoren, also Gleichheit in Lemma S | hergeleitet, nachgerechnet (`kern.py`) | E0–E4 | 4 |
| H3a | π′ = 4, (0,1,1), θ = 1, alle aktiven Ω in L | **offen**; die Aufteilung innen/außen = (8,15) entfällt, innen = 9 genau; Widerspruch mit ⟨2,2,10⟩ ≥ 35 genau bei κ₀ = 8; κ₀ ≥ 9 offen (an H7) | hergeleitet, nachgerechnet (`kette.py`) | E1, E6, E8 | 5.2 |
| H3b | π′ = 4, (0,1,1), θ = 1, Falltabelle | **offen**; die Klassenformel gibt genau das Querbudget (9, 7, 6) wieder | hergeleitet, nachgerechnet | E1, E4 | 5.3 |
| H4 | π′ = 4, (0,1,1), θ = 2 | **offen**; σ₃ = 0 und (A) gelten von selbst, Klassenformel nur β_c ≥ 6 | hergeleitet | E1, E5 | 6 |
| H5 | π′ = 3, (0,1,1) und (1,1,1) | **offen**, nur eingeordnet (θ ≤ 2 bzw. ≤ 3) | hergeleitet | E5 | 7 |
| H6 | π′ = 1, 2 | **offen**; Tupelliste nach (C) gekürzt | hergeleitet, nachgerechnet (`kette.py`) | E5 | 8 |
| H7 | Senkung von κ₀ | **offen**, nicht bearbeitet; H3a hängt an κ₀ ≤ 8 | – | – | 9 |

„Ausgeschlossen“ heißt hier: Unter den Eingängen E0 bis E8 gibt es im Zweig kein Verfahren. Ungeprüft. Zahlen der Form „a > b“ vergleichen eine Untergrenze für Σβ_c mit dem vorhandenen β.

## 1. Eingänge

Jede Aussage steht unter diesen Eingängen. Keinen davon habe ich gegengelesen, außer wo „nachgerechnet“ steht.

- **E0 (IH_14).** R₂(j) ≥ 5j für 3 ≤ j < 14, dazu R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11 (Lesart der Theta-Karte §3.1). Gebraucht werden nur R(13) ≥ 65 und R(12) ≥ 60. Über R(14) setze ich nichts voraus.
- **E1 Gerüst** (übernommen, Vorgänger §§1–2, mit dessen Eingängen E1–E5): dim V = 27, β = 27 − π′. Dazu die Paarbasis und die Pakettheorie aus D3 (`chatgpt-13-3-pi-drei.md` §§2–4.1), also Dreiecksform, siebte Y und die Lage im Zweig π′ = 3. Ferner σ = 0, ℰ: X → A ⊗ M binär und surjektiv vom Rang 12 und K = ker ℰ eine binäre Ebene (Vorgänger §2, E4 dort).
- **E2 Normalenpreis** (übernommen, D3 §3.3, `opus-13-3-pi-drei-quotient.md` §4): Eine Kollision zwischen verschiedenen Punkten mit α ≠ 0 („voll“) gibt dim U_c ≥ 11. Jede Farbe hat dim U_c ≥ 6. Dabei ist U_c = (id ⊗ ℰ)(D_c).
- **E3 Billige Kollisionen** (übernommen, Vorgänger §3, nachgerechnet dort mit `billig.py`): Bei α = 0 gibt es nur den kollinearen Typ und den Rang-2-Typ. Der kollineare Typ hat w_P = w_Q = k, einen reinen Pfad (P + Q) ⊗ k und dim D_c ≥ 8. Der Rang-2-Typ hat dim D_c ≥ 10. Wegen f₁ ≤ 1 trägt jedes k ∈ K∖0 reine Pfade in höchstens einer Farbe. Eine Rang-2-Farbe schließt jede weitere billige Farbe aus.
- **E4 Klassenformel** (Mechanik übernommen aus `opus-13-3-pi-drei-quotient.md` §2): N^{(c,c′)}(A ⊗ B) = ℓ_{c′} ⊗ ρ_c, N ∘ τ = id. Mit Y₀ = Spann einer Teilmenge 𝔅₀ der Basis und E₀ = τ⁻¹(Y₀) gilt

  dim E/E₀ ≤ 3 dim Ŵ_c − dim(E₀ ∩ A ⊗ Ŵ_c) + i_c ≤ 3 dim Ŵ_c − β_c + i_c.   (K)

  Hier ist Ŵ_c der Rechtsspann von D_c und i_c die Zahl der nötigen Zusatzvektoren von Produkten außerhalb 𝔅₀, die in c unsichtbar sind. Die Übertragung auf die Zweige mit mehreren Paketen und auf m = 14 leite ich in §3.1 her.
- **E5 Theta-Karte** (übernommen, `opus-sechzehner-theta-karte.md`): T1 θ + σ₃ = g + u + d_Ω + q; T2 θ ≤ u + d_Ω + q, (0,0,0) entfällt; (K7) θ ≤ 2π′.
- **E6 Paketgerade** (übernommen, `chatgpt-13-3-pi-vier.md` §2): die Schritte „innen/außen“, h ∈ {4,5} und der Fall h = 4.
- **E7 Lemma S** (übernommen, `fable-beweisarchitektur-m13.md` Zeile 37): Für U ⊆ X binär mit dim U = j gilt f(U) := dim(V ∩ (A ⊗ U)³) ≤ r − 3j − R(m − j). Bei m = 14, r = 69 folgt mit E0: f₁ ≤ 1, f₂ ≤ 3.
- **E8 Hopcroft–Kerr** (übernommen, Literatur, wie in `chatgpt-13-3-pi-vier.md` §2): R(⟨2,2,n⟩) ≥ ⌈7n/2⌉ über F₂, also ⟨2,2,10⟩ ≥ 35. Nur für H3a gebraucht.

## 2. Ansatz (A): farbweise Gleichheit

**Hergeleitet.** In einer Paarbasis gehört zu jedem reinen Pfad der Farbe c₁ ein Paar. Seine beiden Glieder haben die rechten Werte (w, 0, w) in passender Anordnung und je eine der beiden Nullfarben ≠ c₁. Ein reiner Pfad der Farbe c₁ ≠ c liefert also genau ein Glied mit Nullfarbe c, einer der Farbe c keines. Mit a_c, der Zahl der aktiven Y mit Nullfarbe c, gilt deshalb

  |Y_c| = (β − β_c) + a_c,   27 − dim D_c = β + π′ − β_c − δ_c   (δ_c = dim D_c/B_c).

Die Gleichheit |Y_c| = 27 − dim D_c ist also gleichwertig zu **a_c = π′ − δ_c**, und σ₃ = Σ_c (π′ − δ_c − a_c).

**Hergeleitet aus E1, nachgerechnet (`kette.py`, Block (A)).** In allen drei (0,0,1)-Zweigen ist das schon durch die Paketstruktur von D3 erfüllt:

| Zweig | a = (a₀, a₁, a₂) | δ | π′ − δ |
|---|---|---|---|
| π′ = 5 (drei Pakete) | (3,3,3) | (2,2,2) | (3,3,3) |
| π′ = 4 (zwei Pakete, Z_S mit Nullfarbe 0) | (3,2,2) | (1,2,2) | (3,2,2) |
| π′ = 3 (ein Paket, Z_Q mit Nullfarbe 2, Z_R mit Nullfarbe 1) | (1,2,2) | (2,1,1) | (1,2,2) |

**Ergebnis zu (A).** Die Gleichheit legt keine weitere Struktur fest, die die Kette nicht schon benutzt. Insbesondere schreibt sie keinen Preis für billige Farben vor. Die Vermutung T10 (A) der Karte trägt in dieser Form nicht. Der Gewinn bei H1 kommt aus anderer Richtung (§3).

## 3. H1: Klassenformel und Lemma S an der Kernebene

### 3.1 Die Klassenformel in Zweigen mit Paketen

**Hergeleitet.** Ich wiederhole die Schritte aus `opus-13-3-pi-drei-quotient.md` §2 mit 𝔅₀ = Paarglieder ∪ alle Paket-Y.

1. *Kreuzterme.* Ein Paarglied hat den Kreuzterm 0 oder L ⊗ w ∈ B^E ⊆ E₀. Ein in c sichtbares Produkt t hat N^{(c,c′)}(t) = ℓ_{c′}(t) ⊗ ρ_c(t) ∈ A ⊗ Ŵ_c, denn ℓ_c(t) ⊗ ρ_c(t) ∈ D_c. Für das Paket i am Punkt P_i mit den Rechten r^{(i)}_0, r^{(i)}_1, r^{(i)}_2 (rohe Pfadsumme null) ist die Summe der drei Y gleich τ(N_i) mit N_i = P_i ⊗ (r^{(i)}_0 + r^{(i)}_1 + r^{(i)}_2) ∈ E₀. Das Paket-Y mit Nullfarbe c hat den Kreuzterm N_i + P_i ⊗ r^{(i)}_c ∈ E₀ + A ⊗ Ŵ_c. **Nachgerechnet (`kreuz.py`, m = 14):** Π ∘ τ = 0 und N^{(c,c′)} ∘ τ = id auf allen 42 Basisvektoren von E. An 300 zufälligen Paketen gelten die Farbkomponenten der Tabelle in §2 sowie Pfadsumme null und N^{(c,c′)}(Y₀ + Y₁ + Y₂) = P ⊗ (r₀ + r₁ + r₂) für alle sechs Farbpaare. Außerdem gilt Y₀ + Y₁ + Y₂ = τ(P ⊗ (r₀ + r₁ + r₂)) im Produktraum.
2. *Klassenraum.* E/E₀ ≅ Kern von R/Y₀ → V/Π(Y₀). Er wird von Elementen r − y erzeugt, mit r außerhalb 𝔅₀ und y ∈ Y₀. Ist jedes solche r in c sichtbar, so gilt E = E₀ + A ⊗ Ŵ_c. Jedes in c unsichtbare r außerhalb 𝔅₀ kostet einen Zusatzvektor (i_c). Ω ist in allen Farben sichtbar.
3. *Rechtsspann.* Liegen zwei Farbkomponenten an verschiedenen Punkten P ≠ Q im selben Koset modulo B_c, so liegen beide Rechten in W_c. Denn modulo W_c folgt P ⊗ r̄ = Q ⊗ z̄, also r̄ = z̄ = 0. Also gilt dim Ŵ_c ≤ dim W_c + e_c ≤ β_c + e_c. Dabei ist e_c die Zahl der Defektrichtungen der Farbe c, die an keiner Kollision zwischen verschiedenen Punkten hängen.

Aus (K) folgt **β_c ≥ ⌈(dim E/E₀ − 3e_c − i_c)/2⌉**.

**Nachgerechnet (`kette.py`).** Die Zahlen der drei Zweige bei m = 14:

| Zweig | β | \|𝔅₀\| | dim Π(Y₀) | dim E₀ | dim E/E₀ | e | i | δ | β_c ≥ |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| π′ = 5 | 22 | 44 + 9 = 53 | 27 | 26 | 16 | (1,1,1) | (0,0,0) | (2,2,2) | (7,7,7) |
| π′ = 4, siebte Y | 23 | 46 + 6 = 52 | 27 | 25 | 17 | (0,1,1) | (1,0,0) | (1,2,2) | (8,7,7) |
| π′ = 3, Q ≠ R | 24 | 48 + 3 = 51 | 26 | 25 | 17 | (1,0,0) | (0,1,1) | (2,1,1) | (7,8,8) |

Herkunft von e, i, δ (hergeleitet aus D3 §§3.1, 4, 4.1):

- **π′ = 5.** Farbe c kollidiert zwischen den Paketpunkten P_{c+1} und P_{c+2} (L_c = ⟨e_{c+1} + e_{c+2}⟩). Nur die Komponente des Pakets an P_c ist eine neue Richtung, also e_c = 1. Es gibt keine Einzel-Y, also i = 0. Π(Y₀) = V, weil die Pakete D erzeugen.
- **π′ = 4, siebte Y.** Pakete an P, Q; Z_S an S ∉ {P, Q} mit Nullfarbe 0 (Farbe 0 ist die Kollisionsfarbe P–Q). Z_S kollidiert in Farbe 1 mit P und in Farbe 2 mit Q. Also gilt Ŵ₀ = W₀ und e₀ = 0, in den Farben 1, 2 bleibt je eine Paketrichtung, e = 1. Z_S liegt außerhalb 𝔅₀ und ist in Farbe 0 unsichtbar, also i₀ = 1.
- **π′ = 3, Q ≠ R.** Paket an P, Z_Q (Nullfarbe 2), Z_R (Nullfarbe 1), Z_Q + Z_R ≡ Y₀ modulo B. Farbe 1 kollidiert P–Q, Farbe 2 kollidiert P–R. In Farbe 0 ist Y₀ unsichtbar, also Q ⊗ z₀ + R ⊗ z₀′ ∈ B₀: eine Kollision Q–R. Daher e = (1,0,0). Wie in `opus-13-3-pi-drei-quotient.md` §2 gilt i = (0,1,1).

**Kontrolle bei m = 13 (nachgerechnet).** `kette.py` gibt für Q = R bei 13 die bekannten Zahlen β₀ ≥ 5, β₁, β₂ ≥ 8 und 23 > 22 wieder (`opus-13-3-pi-drei-quotient.md` §5).

### 3.2 Die Bilanz und der Fall „alles billig“

**Hergeleitet.** In jedem der drei Zweige hat jede Farbe eine Kollision zwischen verschiedenen Punkten. Sie ist voll, billig kollinear oder billig vom Rang-2-Typ (E3). Für die Farbe c gilt β_c ≥ max(Klassenschranke, Preis − δ_c) mit den Preisen 11, 8, 10 (E2, E3). Wegen f₁ ≤ 1 (E3) ist eine Rang-2-Farbe nur neben zwei vollen Farben möglich.

**Nachgerechnet (`kette.py`).** Alle verträglichen Typwahlen:

| Zweig | jede Wahl mit einer vollen Farbe | Rang 2 + voll + voll | drei billige kollineare |
|---|---|---|---|
| π′ = 5 (β = 22) | ≥ 9 + 7 + 7 = 23 > 22 | 26 > 22 | 7 + 7 + 7 = 21 ≤ 22 |
| π′ = 4, siebte Y (β = 23) | ≥ 24 > 23 | 27 > 23 | 8 + 7 + 7 = 22 ≤ 23 |
| π′ = 3, Q ≠ R (β = 24) | ≥ 25 > 24 | 28 > 24 | 7 + 8 + 8 = 23 ≤ 24 |

Damit bleibt in jedem Zweig nur die Zeile „drei billige kollineare Farben“. Beim Vorgänger standen dort 24 ≤ 28; die Zeile mit zwei billigen Farben (27 ≤ 28) fällt jetzt schon an der Klassenformel.

**Hergeleitet, Lemma S an K.** In dieser Zeile hat Farbe c einen reinen Pfad R_c ⊗ k_c (k_c ∈ K∖0). An jedem kollidierenden Punkt T gilt die Normalform w_T = k_c: Die Farbkomponente ist T ⊗ (k_c + v) mit einer reinen Korrektur T ⊗ v ∈ B_c (Darstellung der Koset-Gleichheit als Σ_R R ⊗ w_R = 0, D3 §3.3). Ein Y, dessen beide sichtbaren Komponenten an Kollisionen hängen, gibt nach Abzug der reinen Korrekturen einen Vektor in V ∩ (A ⊗ K)³. Die vier Vektoren je Zweig:

| Zweig | reine Pfade | normiertes Y |
|---|---|---|
| π′ = 5 | ((P₁+P₂) ⊗ k₀)₀, ((P₀+P₂) ⊗ k₁)₁, ((P₀+P₁) ⊗ k₂)₂ | Y(P₂, Nullfarbe 2) ↦ (P₂ ⊗ k₀, P₂ ⊗ k₁, 0) |
| π′ = 4, siebte Y | ((P+Q) ⊗ k₀)₀, ((S+P) ⊗ k₁)₁, ((S+Q) ⊗ k₂)₂ | Z_S ↦ (0, S ⊗ k₁, S ⊗ k₂) |
| π′ = 3, Q ≠ R | ((Q+R) ⊗ k₀)₀, ((P+Q) ⊗ k₁)₁, ((P+R) ⊗ k₂)₂ | Z_Q ↦ (Q ⊗ k₀, Q ⊗ k₁, 0) |

**Hergeleitet.** Die vier Vektoren sind unabhängig, sobald die drei Punkte verschieden sind. Beispiel π′ = 5: Die Farbe 2 erzwingt, dass der dritte Pfad fehlt. Die Farbe 0 gibt a(P₁ + P₂) + dP₂ = 0, also a = d = 0. Dann fehlt auch der zweite Pfad. Die beiden anderen Zweige gehen ebenso. **Nachgerechnet (`kern.py`).** Über alle geordneten Tripel verschiedener Punkte von PG(2,2) und alle 27 Wahlen (k₀, k₁, k₂) ∈ (K∖0)³ ist der Rang immer genau 4. Nimmt man die beiden anderen normierten Y hinzu, ist er immer 5.

Also gilt **f(K) ≥ 4 > 3 ≥ f₂** (E7, R(12) ≥ 60). Widerspruch. Die Zeile fällt in allen drei Zweigen, **H1 ist ausgeschlossen.**

Was gebraucht wird: E1 (Dreiecksform, siebte Y, Lage bei π′ = 3), E2 nur für „voll ⇒ dim D_c ≥ 11“, E3 nur für die Typliste und f₁, E4 und E7. Nicht gebraucht werden der 65er- und der 60er-Quotient und κ₀.

### 3.3 Warum das bei 13 nicht nötig war

**Hergeleitet.** Bei m = 13 ist K eine Gerade. Dann verbietet f₁ schon zwei billige Farben (`kette.py`, Block m = 13: alle Wahlen mit zwei billigen Farben sind unverträglich), und die Hülle reicht. Bei 14 erlaubt die Ebene drei billige Farben über verschiedenen Geraden. Dann aber liegen vier unabhängige Vektoren über K, und Lemma S mit j = 2 greift.

## 4. H2: π′ = 3, (0,0,1), Q = R

**Nachgerechnet (`kette.py`).** Die Klassenformel gibt β ≥ (6, 8, 8), e = (2,0,0), i = (0,1,1), δ = (2,1,1), wie beim Vorgänger. Farbe 0 hat keine Kollision zwischen verschiedenen Punkten (Q = R). Offen bleiben:

| Farben 1, 2 | Untergrenze | Ergebnis |
|---|---:|---|
| voll, billig kollinear | 6 + 10 + 8 = 24 | offen, Schlupf 0 |
| billig kollinear, billig kollinear | 6 + 8 + 8 = 22 | offen |

Die übrigen Zeilen fallen wie beim Vorgänger (26, 25 > 24).

**Ansatz 1: (A).** Hergeleitet in §2: erfüllt, ohne Gewinn.

**Ansatz 2: Gleichheitsstruktur der Klassenformel (hergeleitet).** In der Zeile „voll, billig kollinear“ mit Farbe 2 voll und Gleichheit 24 = 24 gilt:

- Farbe 1: 17 ≤ 3 dim Ŵ₁ − dim(E₀ ∩ A ⊗ Ŵ₁) + 1 ≤ 2 · 8 + 1. Also ist Ŵ₁ = W₁, dim W₁ = 8 und **E₀ ∩ A ⊗ W₁ = B₁**.
- Farbe 0: β₀ = 6, dim Ŵ₀ ≤ dim W₀ + 2 ≤ 8. Bei dim Ŵ₀ ≤ 7 wäre 3 · 7 − 6 = 15 < 17. Also ist **dim Ŵ₀ = 8**, dim W₀ = 6, r₀ und z₀ sind modulo W₀ unabhängig, und dim(E₀ ∩ A ⊗ Ŵ₀) ≤ 7.
- Farbe 2: β₂ = 10, dim D₂ = 11 ≥ dim U₂ ≥ 11. Also ist **dim U₂ = 11** (das Minimum aus `normalpreis.c`) und **D₂ ∩ A ⊗ K = 0**.
- Farbe 1: dim D₁ = 9 = dim U₁ + dim(D₁ ∩ A ⊗ K) ≥ dim U₁ + 2, also **6 ≤ dim U₁ ≤ 7**. Außerdem gilt dim U₀ ≤ dim D₀ = 8.

Daraus folgt kein Widerspruch. Ein Versuch, E₀ mit Z_Q, Z_R statt der Paket-Y zu bilden, ergibt dieselbe Zahl: Der Gewinn in i₁ wird vom kleineren E₀ aufgezehrt.

**Ansatz 3: Lemma S an K.** In der Zeile „billig, billig“ (k₁ ≠ k₂) liegen in V ∩ (A ⊗ K)³ die Vektoren ((P+Q) ⊗ k₁)₁, ((P+Q) ⊗ k₂)₂, Y(P, Nullfarbe 0) ↦ (0, P ⊗ k₁, P ⊗ k₂) und (Z_Q + Z_R) ↦ (0, Q ⊗ k₁, Q ⊗ k₂). Die Farbe-0-Komponente von Z_Q + Z_R ist rein, weil Q = R. **Nachgerechnet (`kern.py`):** Ihr Rang ist immer genau 3. Zusammen mit f₂ ≤ 3 folgt Gleichheit: V ∩ (A ⊗ K)³ ist genau dieser Raum, und der Quotient nach K ist ein optimaler 60er. Das ist kein Widerspruch. Ein vierter Vektor würde eine Farbe-0-Komponente über K brauchen. Farbe 0 kollidiert aber nicht.

**Ansatz 4 (unwahrscheinlicher, begründet): Kopplung der Normalen.** Jedes Ω liefert in allen drei Farben ℓ_c² ⊗ α_ω mit demselben α_ω. Die Normalen n_ω ⊗ α_ω müssen A* ⊗ M (Rang 12) aufspannen. In der Zeile „voll, billig kollinear“ müssen dieselben 16 Ω also zugleich dim U₀ ≤ 8, dim U₁ ≤ 7 und dim U₂ ≤ 11 einhalten, Farbe 2 einschließlich Sym²(A) ⊗ ⟨α*⟩. Ich hoffte, dass das schon an den Ω allein scheitert. Eine heuristische Suche (Bergsteigen über Ebene, Farbzuordnung und α je Ω) fand keine Lage, die alle drei Schranken einhält. Der kleinste Überschuss war 1, bei (dim U₀, dim U₁, dim U₂) = (8, 7, 12). Die Suche ist nicht erschöpfend und belegt nichts. Ich lege sie nicht bei, weil keine Aussage dieses Berichts auf ihr ruht. **Vermutet:** Eine erschöpfende Aufzählung dieser Kopplungsbedingung (bis auf GL₃(F₂) × GL(M)) ist machbar. Sie wäre der aussichtsreichste Weg für die Zeile mit Schlupf 0.

**Die genaue Hängestelle H2.** (a) Zeile „voll, billig kollinear“: eine Einheit in einer der vier Gleichheiten oben, am ehesten dim U₂ = 11 zugleich mit dim U₁ ≤ 7 bei gemeinsamen α_ω. (b) Zeile „billig, billig“: Schlupf 2; nötig wäre eine Aussage über optimale 60er mit n = 4 und isomorphem ℰ̄ oder ein fünfter Preis.

## 5. H3: π′ = 4, (0,1,1), θ = 1

### 5.1 Ansatz (C)

**Hergeleitet aus E5.** u + d_Ω + q = 2, also θ ∈ {1, 2}. Bei θ = 1 gilt σ₃ = 1, bei θ = 2 gilt σ₃ = 0 (H4). Die Tupelliste kürzt hier nichts.

### 5.2 H3a: die Paketgerade bei m = 14

**Hergeleitet (Übertrag von E6).** Annahme: Alle aktiven Ω liegen mit ihrer linken Ebene in L = ⟨P, Q⟩, wobei f das Annullatorfunktional von L ist.

1. *Innen und außen.* Die Abbildung f ⊗ id: B^E → X, P ⊗ r ↦ f(P) r, hat ein Bild, das X aufspannt (E6). Also hat das Bild genau die Dimension 14. Der Kern ist B^E ∩ L ⊗ X, er ist der innere Teil. Daher gilt **innen = β − 14 = 9 genau**. Die Aufteilung (8,15) aus dem Vorgänger entfällt: Das Bild liegt in X, und mehr als 14 äußere Dimensionen sind unmöglich.
2. *Normalen.* Die aktiven Ω tragen nur Λ²L ⊗ M bei (Dimension 4). Die übrigen 8 Dimensionen des Normalenspanns kommen von inaktiven Ω, also κ₀ ≥ 8.
3. *h = 4.* Bei θ = 1 ist ℰ binär (E1), also h = dim M_f = 4 und dim K_f = 10. Alle aktiven Rechten und alle inneren reinen Rechten liegen in K_f. V ∩ (L ⊗ K_f)³ hat die Dimension 9 + 4 = 13. Sein Π-Urbild in L² ⊗ K_f² hat den Rang 2 · 10 + 13 = 33.
4. *Zählen.* Im Urbild liegen die 18 inneren Paarglieder, die 6 Paket-Y und die 17 − κ₀ aktiven Ω. Das sind 41 − κ₀ unabhängige Produkte, also κ₀ ≥ 8, wie in Schritt 2.

**Nachgerechnet (`kette.py`, Block H3).** Bei κ₀ = 8 spannen die 33 Produkte das Urbild auf, also auch τ(L ⊗ K_f) ≅ ⟨2,2,10⟩. Das ergibt eine Länge ≤ 33 < 35 (E8). **Widerspruch.** Bei κ₀ ≥ 9 sind es nur 32 oder weniger Produkte im 33-dimensionalen Urbild. Sie spannen es nicht auf, und es folgt nichts. Bei m = 13 gibt derselbe Block 30 = 30 und 30 < 32, das ist der Schluss von E6.

**Die genaue Hängestelle H3a:** κ₀ ≤ 8 in diesem Zweig bei m = 14, oder ein Ersatz für Schritt 4, der mit 41 − κ₀ < 33 Produkten auskommt. Das ist ein Teil von H7. Der Fall „ein aktives Ω verlässt L“ ist der Ausgangspunkt von H3b.

### 5.3 H3b: die Falltabelle

**Hergeleitet, nachgerechnet (`kette.py`).** Mit 𝔅₀ = Paarglieder ∪ beide Pakete ist |𝔅₀| = 52, dim E₀ = 25 und dim E/E₀ = 17. Dazu i = 0 (keine Einzel-Y). Die Klassenformel gibt β_c ≥ 9 in der Kollisionsfarbe (e = 0), ≥ 7 in einer Farbe mit zweiter Kollision (e = 1) und ≥ 6 sonst (e = 2). Das sind genau die Querbudget-Zahlen des Vorgängers. Beide Wege messen dasselbe.

Drei Ansätze an den offenen Zeilen (voll c/billig d: 23 = 23; billig/billig: 22 bzw. 21 ≤ 23):

1. *Klassenformel:* gleich dem Querbudget, kein Gewinn (oben).
2. *Lemma S an K wie in H1:* Die zweite Kollision läuft über ein aktives Ω. Ω ist in allen drei Farben sichtbar. Nach Abzug reiner Korrekturen liegt nur seine Komponente in der Kollisionsfarbe über K, die anderen nicht. Ein vierter K-Vektor entsteht so nicht. In H1 trägt die Normierung, weil dort jedes benutzte Y nur Komponenten an Kollisionen hat.
3. *Quotienten nach ⟨k⟩ oder K:* optimale 65er bzw. 60er, wie beim Vorgänger. Kein Widerspruch.

**Die genaue Hängestelle H3b:** eine Einheit in der billigen Farbe d der Zeile „voll c/billig d“. Ein Kandidat ist die Normalenkopplung wie in §4, Ansatz 4: Das Ω der zweiten Kollision trägt ℓ_c² ⊗ α_ω in allen Farben.

## 6. H4: π′ = 4, (0,1,1), θ = 2

**Hergeleitet.** Nach T1 ist σ₃ = 0, also gilt (A) farbweise. Mit a = (2,2,2) und δ = (2,2,2) (Σδ = π′ + θ = 6, keine Kollision, L = 0) ist das von selbst erfüllt. Die Klassenformel mit e = (2,2,2), i = 0 und dim E/E₀ = 17 gibt nur β_c ≥ 6, zusammen 18 ≤ 23. Bei θ = 2 ist ℰ nicht von selbst binär (σ ≠ 0 möglich, E6 Fall h = 5), und Lemma S an K ist nicht formulierbar. `chatgpt-13-3-pi-vier.md` §§4–5 (straffe Rechtsschnitte, Defektverlust) habe ich nicht auf 14 übertragen. **Offen.**

## 7. H5: π′ = 3, (0,1,1) und (1,1,1)

**Hergeleitet aus E5, nachgerechnet (`kette.py`, Block (C)).** (0,1,1): a_Y = 4, θ ∈ {1, 2}. (1,1,1): a_Y = 3, θ ∈ {1, 2, 3}, σ₃ = 3 − θ. Bei (1,1,1) ist k_H = 11 möglich (Vorgänger §6). Dann ist ℰ nicht surjektiv, und E2 gilt nicht in dieser Form. Über die Einordnung hinaus habe ich H5 nicht bearbeitet. **Offen.**

## 8. H6: π′ = 1, 2 auf der gekürzten Tupelliste (C)

**Hergeleitet aus E5, nachgerechnet (`kette.py`, Block (C)).** Mit a_Y = 2π′ − s ≥ 0 (s = u + d_Ω + q), θ ≤ s (T2) und θ ≤ 2π′ (K7) bleibt:

| π′ | Tupel | a_Y | θ |
|---|---|---:|---|
| 1 | (0,0,1), (0,1,0) | 1 | 1 (σ₃ = 0) |
| 1 | (0,1,1), (1,0,1), (1,1,0) | 0 | 1 oder 2 |
| 2 | (0,0,1), (0,1,0) | 3 | 1 (σ₃ = 0) |
| 2 | (0,1,1), (1,0,1) | 2 | 1 oder 2 |
| 2 | (1,1,1) | 1 | 1 bis 3 |
| 2 | (2,1,1) | 0 | 1 bis 4 |

Tupel mit s > 2π′ fallen bei π′ = 1 weg, (0,0,0) fällt überall weg. Bei π′ = 1 mit s = 2 gibt es keine aktive Y. Der Ausschluss θ = 2 und die Tripeltabellen aus `chatgpt-13-3-pi-eins.md` brauchen κ₀ ≤ 11 aus der straffen Kette bei 13 und Zahlen von m = 13 (dort 15 + β_c ≤ 3w_c, Σβ_c = 24). Bei 14 hängt das an H7. **Offen.**

## 9. H7: Senkung von κ₀

Nicht bearbeitet. **Hergeleitet:** Sowohl H3a (§5.2: κ₀ ≤ 8 im Zweig π′ = 4, (0,1,1)) als auch H6 (κ₀ ≤ 11 bei π′ = 1) hängen an ihr. Bei H3a reicht schon κ₀ = 8 genau. Das ist eine schärfere Frage als die allgemeine Senkung auf 11. **Offen.**

## 10. Gescheiterte Ansätze

Sie stehen hier statt unter `versuche/`, weil der Auftrag genau eine Datei verlangt.

- *(A) als Preis.* Ich hatte gehofft, die farbweise Gleichheit erzwinge in billigen Farben einen weiteren Y-Pfad im Kern. Sie ist aber gleichwertig zu a_c = π′ − δ_c, und das liefert die Paketstruktur schon (§2).
- *Reine Komponenten in V ∩ E_c.* Kurz habe ich (0, 0, P₁ ⊗ b₁ + P₂ ⊗ b₂) ∈ V als Element von B₂ gezählt. Falsch: B_c ist der Spann der reinen Rang-eins-Pfade, V ∩ E_c kann größer sein.
- *Normierung von Ω in H3b.* Ich hatte geschlossen, eine billige Kollision mit einem aktiven Ω erzwinge α_ω = 0. Falsch: Die Komponente ist k_d + v mit reinem R ⊗ v ∈ B_d, also α_ω = η_v, der ℰ-Wert der Korrektur. Nur bei v = 0 oder v ∈ K entsteht ein weiterer K-Vektor. Der allgemeine Fall bleibt offen (§5.3, Ansatz 2).
- *Zählung f(K) ≥ 2 beim Vorgänger.* In der Zeile mit zwei billigen Farben bei π′ = 5 ist schon f(K) ≥ 3 (zwei reine Pfade und ein normiertes Y). Das gab noch keinen Widerspruch; erst die Klassenformel nahm die Zeile heraus (§3.2).
- *Andere Basismenge in der Klassenformel bei H2.* Z_Q, Z_R nach 𝔅₀ statt der Paket-Y: Der Gewinn in i_c wird vom kleineren E₀ aufgezehrt (§4).
- *Kopplungssuche bei H2.* Heuristisch, ohne Befund (§4, Ansatz 4).

## 11. Reproduktion

Ordner `opus-14-3-theta-zwei/`, nur Python-3-Standardbibliothek, Laufzeit unter einer Sekunde:

- `kette.py`: Klassenformel, Hüllenpreise und Verträglichkeit für H1 (drei Zweige) und H2 bei m = 13 (Kontrolle) und m = 14; Block (A); gekürzte Tupelliste (C); H3 mit Klassenschranken und der Zählung von §5.2 bei m = 13 und 14.
- `kern.py`: Rang der expliziten K-Vektoren über alle Punktlagen und Kernwerte (H1, drei Zweige; H2 zum Vergleich).
- `kreuz.py`: Mechanik der Klassenformel bei m = 14 (Π ∘ τ = 0, N ∘ τ = id, Paketidentität).
- `kette-referenz.txt`, `kern-referenz.txt`, `kreuz-referenz.txt`: Referenzausgaben.
- `run.sh` (POSIX): vergleicht die drei Ausgaben mit den Referenzen. Danach laufen vier **Gegenproben**, verfälschte Filterstufen, deren Ausgabe der Vergleich als abweichend erkennen muss:
  - `kette.py kf-aus`: ohne Klassenformel;
  - `kette.py fk-aus`: ohne Lemma S an K;
  - `kette.py kern-gerade`: K als Gerade bei m = 14;
  - `kern.py punkt`: zusammenfallende Punkte zugelassen; der Rang fällt dann bis auf 1.

  Rückgabewert 0 nur, wenn alle Vergleiche stimmen und alle Gegenproben erkannt werden. Gelaufen unter `sh` und `dash`, auch mit `PYTHONSAFEPATH=1` und aus einem fremden Arbeitsverzeichnis.

## 12. Gelesen, Offenlegung, Verbrauch

Gelesen: `CLAUDE.md`; `PROTOKOLL.md` §§1–2, 4, 5, 11; Anfang von `STATUS.md`; Ende von `LOG.md`; beide Aufträge zu 14.3 mit θ; `versuche/README.md`, `versuche/V-SS-sechzehner-schlupf.md`, `versuche/V-M1415-moonshot-restprofile.md` (Anfang); `opus-14-3-theta.md` mit Programmen; `opus-sechzehner-theta-karte.md` mit Programmen; `opus-sechzehner-schlupf.md` §0; `fable-beweisarchitektur-m13.md` §§0–6; `chatgpt-13-3-pi-drei.md` §§1–4.1; `opus-13-3-pi-drei-quotient.md` §§0–5; `chatgpt-13-3-pi-vier.md` §§1–3; `chatgpt-13-3-pi-eins.md` (Tafel, §§1–3 Anfang); `chatgpt-f2-architektur/architecture.json` (Tupel zu 14.3); `chatgpt-gegenlesung-m14-lage.md` (Stelle zu A1–A6).

Offenlegung: Die Arbeit lief über mehrere Kontextabschnitte. Alle Aussagen dieses Berichts habe ich im letzten Abschnitt neu hergeleitet oder mit den beigelegten Programmen nachgerechnet. Feinere Unterfälle zu H3b aus einem früheren Abschnitt, die ich nicht neu herleiten konnte, habe ich weggelassen. Aus dem Projektgedächtnis war nichts eingeblendet. Prüfurteile habe ich keine übernommen.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: die beigelegten Programme unter einer Sekunde; zwei heuristische Kopplungssuchen (§4) von je höchstens etwa zehn Minuten, nicht beigelegt.
