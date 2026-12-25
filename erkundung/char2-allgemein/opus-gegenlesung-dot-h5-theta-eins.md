Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Ausschluss von H5 (π′ = 3) bei θ = 1 in Profil 14.3

Auftrag `auftrag-opus-gegenlesung-dot-h5-theta-eins.md`. Lesestand: `main` bei `0861bfa` (Merge von Pull Request #2091). Gegenstand sind drei Berichte von Dot mit ihren Ordnern. Nicht Gegenstand sind θ = 2 und θ = 3.

Kurznamen (Pfade ohne Präfix unter `erkundung/char2-allgemein/`):
- **H5** = `chatgpt-14-3-h5.md`, Ordner `chatgpt-14-3-h5/`;
- **H5θ** = `chatgpt-14-3-h5-theta-eins.md`, Ordner `chatgpt-14-3-h5-theta-eins/`;
- **GP** = `chatgpt-14-3-h5-gleichpunktig.md`, Ordner `chatgpt-14-3-h5-gleichpunktig/`;
- **KD** = `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` (Satz K, Satz D, Lemma P);
- theta, normalen = `opus-14-3-theta.md`, `opus-14-3-normalen.md`; GL-143, GL-H4 = `opus-gegenlesung-dot-143.md`, `opus-gegenlesung-dot-h4.md`;
- PD = `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md`.

Belegarten:
- *hergeleitet*: eigene Herleitung in diesem Text;
- *nachgerechnet*: mit Dots `run.sh` (unverändert, aus Kopien im Scratchpad) oder mit dem Skript in Anhang A;
- *übernommen*: aus der genannten Datei, hier nicht neu abgesichert;
- *vermutet*: nicht belegt (nur in Teil 2).

Bezeichnungen wie bei Dot: A = F₂³, X = F₂¹⁴, E = A ⊗ X, ℰ: X → A ⊗ M, K = ker ℰ, B = ⊕ B_c mit β = 24, D_c die Farbhülle, W_c der reine Rechtsspann, Ŵ_c der Rechtsspann von D_c, w_c, t_c, δ_c, u_c = dim U_c, κ_c = dim(D_c ∩ A ⊗ K). Die lokale Kennzahl e_c ∈ {0, 1, 2} ist nicht der Profilparameter e. Tupel (0,1,1) heißt u = 0 (17 Ω), Tupel (1,1,1) heißt u = 1 (18 Ω).

---

## Urteil in Kürze

**Der Ausschluss von H5 bei θ = 1 trägt** unter (IH_14) und den genannten Eingängen. Ich habe keine Lücke und keinen falschen Schluss gefunden. An acht Stellen ist zu präzisieren (R1–R8). Keine davon ändert ein Ergebnis.

Die Kette hat zwei Äste:
- **u = 0, Tupel (0,1,1).** H5 §§1–4 lassen bei θ = 1 nur acht Masken mit voller Kollision. H5θ §3 schließt sie aus: w₀ = 10 am Viererträger, w₀ = 9 an (S*) und am Fixpunkttest.
- **u = 1, Tupel (1,1,1).** H5 §4 und §6 schließen verschiedene Kollisionspunkte aus. Für P = Q_c bleiben 1.468 Masken, und GP §4 leert dieses Register mit Satz E.

| Bericht | Tragender Schritt | Urteil | hier |
|---|---|---|---|
| H5 §1 | Klassen, Defektbits, lokale Labelmuster e, P ≠ Q bei u = 0 | trägt | 2.1 |
| H5 §1 | Σw_c ≥ 14 (reiner Rechtsspann = X) über den Breite-eins-Quotienten | trägt mit Präzisierung (R3); Programmzahl unabhängig nachgerechnet | 2.2 |
| H5 §1 | Klassenbudget 3(w_c + t_c) − β_c ≥ 17 bzw. 16, Rangforderung je Farbe | trägt | 2.3 |
| H5 §1 | Defektbits an fester linker Matrix unabhängig, Kapazität | trägt mit Präzisierung (R2) | 2.4 |
| H5 §2 | θ = 1 ⇒ σ = 0, ℰ binär vom Rang 12, dim K = 2 | trägt mit Präzisierung (R4); Satz K.4 aus KD deckt den Schluss | 3 |
| H5 §3 | Satz D (Mindestgewicht ≥ 9), Handbeweis Schritte 1–3 | trägt | 4.1 |
| H5 §3.1 | Relationspreis, Codedimension ≥ κ₀ − (10 + H), Griesmer-Tafel | trägt; K5 ist entbehrlich (R1) | 4.2 |
| H5 §4 | Kollisionsarten billig kollinear / billig Rang 2 / voll, vollständig | trägt | 5.1 |
| H5 §4 | billig Rang 2 ⇒ Σκ = 4 ⇒ Satz A, B ⇒ \|Ω\| ≤ 16 | trägt | 5.1 |
| H5 §4 | billige Kollision macht die Kollisionsfarbe ganz billig; volle nur an P, Q | trägt | 5.2 |
| H5 §4 | K-Masken (`cheap.cpp`) und Klassenmasken (`masks.py`) als notwendige Obermengen | trägt (Code gelesen, Lauf wiederholt) | 5.3 |
| H5 §4.1 | u = 0: billig keine Zeile, voll acht Zeilen | trägt (Programmzahl; Lauf wiederholt) | 5.4 |
| H5 §6 | u = 1, θ = 1, verschiedene Kollisionspunkte: keine Zeile; P = Q_c: 1.468 Zeilen | trägt (Programmzahl; Lauf wiederholt) | 5.5 |
| H5θ §2 | reiner Relationspreis β_c − w_c ≥ 2, ρ = 0, κ₀ ≤ 11 ohne K5 | trägt mit Präzisierung (R5) | 6 |
| H5θ §3.1 | Viererträger: w₀ ≤ 9 | trägt | 7.1 |
| H5θ §3.2 | erzwungene billige kollineare Kollision in Farbe 2 | trägt mit Präzisierung (R8) | 7.2 |
| H5θ §3.3 | (S*) auf beiden Seiten, für dieselben Ω | trägt mit Präzisierung (R6) | 7.3 |
| H5θ §3.4 | Fixpunkttest, 730.541 Tupel, kein Normalenrang neun | trägt (Code gelesen, Lauf wiederholt) | 7.4 |
| H5θ §4.2 | Mischlabel 3 nirgends einfach | trägt | 8 |
| GP §2 | Normalengrenze u_c ≥ 6, voller Preis u_c ≥ 11, zwei Richtungen u_c > 12, κ_c ≥ 4 unmöglich | trägt | 9.1 |
| GP §3 | Satz E, Fallunterscheidung in §3.2 | trägt; die Fallunterscheidung ist vollständig | 9.2 |
| GP §4 | sieben aktive Ω, Querrang (9), Registertest; Monotonie der Filter | trägt mit Präzisierung (R7) | 9.3 |

Die Präzisierungen:
- **R1 (H5 §3.1, `masks.py`, `intersect.py`, `uone-bin.py`).** Die Filter benutzen κ₀ ≤ 14 bei β ≠ w und nennen das K5. K5 wird nicht gebraucht. Bei θ = 1 haben höchstens zwei Farben dim D_c ≥ 11, denn 3 · 11 > 28. Jede Farbe trägt höchstens eine volle Relationsrichtung (zwei Richtungen verlangen u_c > 12 ≥ dim D_c, GP §2.1). Also ρ ≤ 2, Δ ≤ 12, und Satz D mit Griesmer gibt κ₀ ≤ 14 (KD §3.6). Das ist dieselbe Zahl.
- **R2 (H5 §1).** Die Unabhängigkeit der Defektbits an einer festen linken Matrix gilt für eine Basis mit größtem κ₀ unter den Basen der vorgegebenen Form. Dort gelten auch (K4), Satz D und κ₀ ≤ 11. Der Tausch lässt eine aktive Ω mit b-Bit stehen, also bleibt die Zusatz-Ω erhalten.
- **R3 (H5 §1).** Σw_c ≥ 14 hängt an der Zahl „339 Pfadräume, kein nichtnulliges Paket“ aus `kernel.py`. Die Paketform ist die aus PD §2: drei Y mit den Nullfarben 0, 1, 2, rohe Pfade mit Summe null. Ich habe die Zahl mit eigenem Code nachgerechnet (Anhang A): 339 Räume, 9.492 Pakettests, kein Paket enthalten.
- **R4 (H5 §2).** Wie KD §6 Punkte 2 und 4: „jeder aktive Defekt hat zwei Paritätseinsen“ ist entbehrlich. Der Außenspann ist Satz K (A) unter (KL) in der schwachen Form. (P2) folgt bei u = 1 schon aus der Zusatz-Ω allein (siehe 3).
- **R5 (H5θ §2).** Der Kern der Gleichung Σ_R R ⊗ k_R = 0 hat die Dimension 4 · dim K = 8, nicht „14 − 6“. Die Zahl stimmt (KD §6 Punkt 9).
- **R6 (H5θ §3.3).** (S*) gilt punktweise, aber Dots Text verdichtet zwei Schritte. Erstens liegt jede Klasse n₀ in genau einem Punktblock. Zweitens hat jede n₂ Anteile in zwei Blöcken, nämlich am dritten Punkt r und am Punkt P + R; der zweite Anteil liegt in A ⊗ ⟨l⟩ und verschwindet unter ℰ. Die genaue Fassung steht in 7.3.
- **R7 (GP §4.3).** Die Monotonie trägt. Sie braucht, dass jede wirkliche Menge aktiver Schlüssel in der Maske liegt. Das ist die Vollständigkeit der H5-Register und der Löschung der Label-3-Schlüssel, nicht eine Eigenschaft des Prüfers.
- **R8 (H5θ §3.2).** Der Satz „Der ursprüngliche Maskenrang acht ist an acht verschiedenen linken Matrizen realisiert …“ ist unklar formuliert. Gemeint und richtig ist: Die acht Schlüssel liegen an acht verschiedenen linken Matrizen. Die Kapazität einer Teilmenge ist deshalb ihre Größe, und `check_input.py` stellt höchstens vier Schlüssel ohne fremden Punkt in Farbe 2 fest.

Alle drei Prüfer laufen (nachgerechnet, Kopien im Scratchpad, Repo unverändert):
- GP: 6 s, Rückgabecode 0;
- H5θ: 14 s, Rückgabecode 0, „direct pass matches staged pass“;
- H5: 98 s, Rückgabecode 0.

Alle Referenzvergleiche und Gegenproben bestehen.

---

## Teil 1: Urteil

### 1. Eingänge

**Übernommen**, nicht Gegenstand:
- (IH_14);
- das Gerüst aus theta §§1–2 (Satz I, Paarbasis, (K1)–(K4), Paarzahl);
- Lemma S mit f₁ ≤ 1 und f₂ ≤ 3;
- k_H ≥ 12 − u (G3);
- die Pakettheorie aus PD §2;
- Lemma H aus theta §3;
- die Klassenformeln n_c aus H5 §1 (Übertrag von N3 §1);
- der Normalenrang zwölf der Ω (normalen E2);
- die Sätze A und B (gegengelesen in GL-143), B′ und das Kriterium (I) aus normalen §§2.1–2.3;
- Satz K und Lemma P aus KD;
- die Griesmer-Schranke.

KD rechnet Satz D mit eigener Fano-Tafel nach. Den Handbeweis lese ich hier selbst (4.1).

Die Kette braucht K5 nicht (R1). Ebenso wenig braucht sie R₂(14) oder einen Fremdmodell-Lauf.

### 2. H5 §1: Klassen, Defektbits, Rechtsspann

#### 2.1 Labelmuster

**Hergeleitet. Trägt.** Der Defektraum D = V/B hat Dimension drei und bettet über die Farbklassen in ⊕_c D_c/B_c ein. Ein Defekt, dessen Label nur in einer Farbe nicht null ist, darf dort keinen einfachen Vertreter haben. Sonst zieht man die reinen Anteile der anderen Farben ab und erhält einen einfarbigen einfachen Vektor in V, also einen reinen Pfad mit Nichtnull-Label.

Daraus folgen die Muster:
- **u = 0.** e₂ = 0 (fehlende Farbe der Einzel-Y), e₀, e₁ ≠ 0, also bei θ = 1 bis auf Tausch der sichtbaren Farben e = (1, 2, 0).
- **P ≠ Q bei u = 0.** Bei P = Q hätte der Defekt (1,1,1) die Labels (0, 3, 0). Sein Label wäre am gemeinsamen Punkt einfach.
- **u = 1.** Genau ein e_c = 2 bei θ = 1. Die Muster mit einem einfarbigen Defekt in einem einfachen Label fallen. Zum Beispiel hat (1,1,2) den Defekt (0,0,1) mit den Labels (0, 0, 2), und Label 2 ist am nativen Q₂ einfach. Es bleiben die Permutationen von (0,1,2). Bei P = 1 fallen zusätzlich (2,0,1) und (2,1,0), weil dort Label 3 bei P = Q₀ einfach wäre. Das ist genau der Filter `allmodes` in `masks.py`.
- **Normierung.** P = 1 deckt P ∈ {1, 2, 3} nach Farbenwechsel. P = 4 vertritt die Bahn {4, 5, 6, 7} unter dem Stabilisator von (1, 2) in GL₃(F₂).

#### 2.2 Der reine Rechtsspann ist X

**Hergeleitet, nachgerechnet. Trägt mit Präzisierung (R3).**
- B liegt in V ∩ (A ⊗ W)³. Lemma S gibt bei j = dim W = 12 höchstens 69 − 36 − 11 = 22 < 24. Also gilt j ≥ 13.
- Bei j = 13 gilt Gleichheit, f(W) = 24 = β. Damit ist V ∩ (A ⊗ W)³ = B, und D geht injektiv in den Quotienten der Breite eins.
- Dieser Quotient ist ein optimaler Sechser für ⟨3,2,1⟩. Sein Pfadraum ist ein dreidimensionaler Raum, der die Paketebene enthält.
- Die Paketebene hat am Punkt P die Form {(x, y, 0), (x, 0, z), (0, y, z)} (Farbbits). Sie ist nicht null, wenn höchstens eines der Bits x, y, z null ist.

Der Schluss hängt an der Programmzahl. Ich habe sie unabhängig von `kernel.py` nachgerechnet (Anhang A). Ich zähle alle Räume R′ = τ(E′) + ⟨drei Rang-eins-Produkte⟩ der Dimension sechs, die von Rang-eins-Produkten erzeugt werden:
- 189 Rang-eins-Produkte, 206.209 Kandidaten, 339 zulässige R′, 339 verschiedene V′;
- 9.492 Pakettests, keiner im Raum.

Das deckt sich mit Dot. Also gilt Σw_c ≥ 14 und w_Σ = 14. Wie in PD §5 bei Breite 13.

#### 2.3 Klassenbudget

**Hergeleitet. Trägt.** Die Klassen der Ω sind eine Basis von E/E₀ (dim 17), bei u = 1 zusammen mit der b-Koordinate (dim 18).
- In Farbe c liegt n_c in A ⊗ Ŵ_c, bei der fehlenden Farbe von u = 0 bis auf den festen Zusatz b·Q ⊗ z₂.
- A ⊗ W_c bildet sich auf höchstens 3w_c − β_c Dimensionen ab, denn B_c ⊂ E₀.
- Also muss der Querteil (n_c mod A ⊗ W_c, b) mindestens 17 + u + β_c − 3w_c Rang haben.
- Inaktive Ω haben Querteil null. Die Forderung trifft also nur die aktiven Schlüssel und ist monoton in der Schlüsselmenge.
- Die Grenzen 3(w_c + t_c) − β_c ≥ 17 (bzw. 16 in der fehlenden Farbe bei u = 0) sind der Fall „alle Klassen“.

Die Klassenformeln selbst sind übernommen (H5 §1 aus N3 §1). In allen Registerzeilen gilt dim D_c ≤ 12. Das folgt aus den Budgets: Bei u = 0 ist β ≥ (7, 6, 7), bei u = 1 ist β_c ≥ 7 bzw. ≥ 6 in der Doppelfarbe.

#### 2.4 Unabhängigkeit der Bits, Kapazität

**Hergeleitet. Trägt mit Präzisierung (R2).** Sind die Bits aktiver Ω an derselben linken Matrix abhängig, so ist eine Summe dieser Ω ein inaktives Produkt mit derselben linken Matrix. Tauscht man es ein, wächst κ₀. Die Aussage gilt also für eine Basis mit größtem κ₀, und dort gelten auch (K4), Satz D und die Schranke κ₀ ≤ 11. Der Tausch kann immer ein Element außer der Zusatz-Ω treffen, denn eine minimale abhängige Menge hat mindestens zwei Elemente. Die Kapazität Σ_{(p,q)} rank ist damit eine obere Schranke für die Zahl der aktiven Ω.

### 3. H5 §2: Binarität bei θ = 1

**Hergeleitet. Trägt mit Präzisierung (R4).** Satz K.4 aus KD deckt den ganzen Abschnitt. Ich prüfe nur die Voraussetzungen:
- **(KW)** mit T = F₂ (Parität): übernommen (PD §3.2, KD §1).
- **(P2)** bei u = 0: Das Paket-Y am P hat eine Komponente der Parität eins, etwa beim Defekt (1,0,0) die Paritäten (1, 0, 1). Die Einzel-Y am Q hat die Paritäten (1, 1, 0). Wegen P ≠ Q (2.1) sind das zwei Punkte.
- **(P2)** bei u = 1: Die Zusatz-Ω hat den Defekt b = 1. In der Farbe mit e_c = 1 hat sie das Label 1, in der mit e_c = 2 das Label 2 mit Parität eins. Diese beiden Komponenten liegen an Q_c und Q_d. Die Punkte sind verschieden.
- **k_H ≥ 10:** k_H ≥ 12 − u ≥ 11 (G3).
- **(Bm):** m − dim K₂ ≤ 14 bei m = 14.

Also σ = 0, ℰ ist binär, k_H = 12, dim K = 2. Rang elf bei u = 1 fällt, weil k_H durch drei teilbar ist (Satz K (C); Dot benutzt N3 §4.1, das ist schwächer und reicht).

Dots eigener Text: Der Außenspann gilt unter (KL) in der schwachen Form („aktiv ⇒ in L oder ausgerichtet“). Dot schreibt „Einschränkung auf die Außenzeile tötet die Aktiven“. Das stimmt nur für Aktive mit Paritätseins. Aktive mit lauter Paritätsnullen sind ausgerichtet und fallen unter Lemma K1. Der Schluss bleibt gültig.

### 4. H5 §3: Satz D und Relationspreis

#### 4.1 Handbeweis von Satz D

**Hergeleitet. Trägt.**
1. *Rang zwei je Gerade.* Die Form ω_N(a, b) = [a ⊗ R_N(b)] mod B^E auf ⟨N⟩ ist alternierend, denn a ⊗ R_j(a) ist ein Endpunkttensor in B_c. Hat R_N eine Nullstelle p ∈ N ∖ 0, so gilt ω_N(p, q) = ω_N(q, p) = [q ⊗ 0] = 0. Auf einer Ebene über F₂ ist ω_N(p, q) für jede Basis gleich der Klassensumme. Also wäre die Summe der β_j über N null, gegen (K4). Rang eins ist ein Sonderfall davon.
2. *Mindestens sechs Geraden.* Summiert man die Gruppensummen am Punkt P über die Farben, folgt Σ_{N ∋ P} R_N(P) = 0. Also liegt kein Punkt auf genau einer getroffenen Geraden. Daraus folgt: Fehlen zwei Geraden, fehlt die dritte durch ihren Schnittpunkt. Fehlt dann noch eine vierte, so fehlen alle. Getroffen sind also 4, 6 oder 7 Geraden.
   - Im Viererfall stimmen die R_N an den sechs Punkten paarweise überein und verkleben zu einem linearen R. KD rechnet das nach: acht verträgliche Karten je Büschel, alle linear.
   - Die Summe Σ_P P ⊗ R(P) ist null, also liegt v ⊗ R(v) in B^E.
   - Die alternierende Form auf A gibt dann die Klassensumme als Summe der vier Normalen n mit n(v) = 1. Diese vier Funktionale bilden eine affine Ebene, ihre Summe ist null. Wieder (K4).
3. *Formaltest.* Eine wirkliche Belegung ist ein linearer Lift aus F₂^{2n}/(Gruppensummen) nach X. Liegt im formalen Raum eine nichtleere Summe der Kreuztensoren im Endpunktspann, so liegt ihr Bild in B^E. Das ist der Schluss. Die Tafel (6, 12, 12, 474; Ränge 6, 7, 7, 7) hat KD mit eigenem Code getroffen.

f₁ ≤ 1 ist entbehrlich (KD §3.3 Schritt 0). Dots Satz zur „Konsistenz über 3“ in Schritt 2 ist knapp. Er ist aber durch KDs Nachrechnung gedeckt, und KD zeigt, dass der Formaltest allein schon alle Gewichte ≤ 8 trifft.

#### 4.2 §3.1: Relationspreis und Griesmer

**Hergeleitet. Trägt; K5 entbehrlich (R1).**
- „α = 0 nur bei der Nullrelation“: Wegen f₁ ≤ 1 sind die Nichtnullwerte über K verschieden, also höchstens drei. Ein Koeffizientenvergleich nach k₁, k₂ erzwingt dann drei gleiche Punkte.
- Die Kosten u_c ≥ 6d + ⌈3(4 − d)/2⌉ stimmen: 11 bei d = 1, 15 bei d = 2.
- Die Dimension des Codes ist mindestens κ₀ − Δ mit Δ = 24 + ρ − 14 (KD §3.4).
- Für die Masken bei θ = 1 ersetzt H5θ §2 das H durch ρ = 0 (Abschnitt 6).

### 5. H5 §4 und §6: Kollisionen und gemeinsamer K-Test

#### 5.1 Kollisionsarten

**Hergeleitet. Trägt; vollständig.** Ein Label sei an zwei verschiedenen Punkten einfach. Dann gibt der Vergleich eine Relation Σ_T T ⊗ x_T = 0 mit gemeinsamem α (eine Quadratrelation). Es gibt drei Fälle:
- α ≠ 0: voll.
- α = 0: Die Lösungen sind affin (Lemma H, 256 Stück). Unter f₁ ≤ 1 für die reinen Werte und x_P, x_R ≠ 0 bleiben genau der kollineare Typ und der Rang-2-Typ. Ich habe die Klassifikation von Hand nachvollzogen: Bei Rang eins mit x₀ = k liegen P, R auf ker λ. Bei Rang zwei mit x₀ ≠ 0 liegen P und R in verschiedenen Urbildpaaren. Alle anderen Fälle haben zwei gleiche reine Werte. `local_check.py` in GP zählt 63 und 504.

Bei u = 0 ist die Kollision in Farbe 0 zwingend, denn e₀ = 1 und P ≠ Q. Bei u = 1 ist sie zwingend in der Farbe mit e_c = 1, wenn P ≠ Q_c. Bei P = Q_c gibt es keine Kollision; dieser Fall wird getrennt geführt.

*Rang 2:* κ_c ≥ 4. Σκ ≤ 4 erzwingt Gleichheit, also Direktheit der Farbhüllen. Zwei E_c sind null, also ist α nach (I) injektiv. B′ gibt O ≤ 16 < 17 bzw. 18. Trägt.

#### 5.2 Billig kollinear und voll

**Hergeleitet. Trägt.**
- *Kollinear:* β₀ ≤ 24 − 6 − 7 = 11, also dim D₀ ≤ 12. Mit κ₀ ≥ 2 folgt u₀ ≤ 10. Die Kollisionsfarbe ist ganz billig, auch wenn dim D₀ ≥ 11.
- *Voll:* u₀ ≥ 11, also β₀ ≥ 10 und κ₀ ≤ 1.
  - Ein dritter Punkt mit demselben Label gäbe einen billigen Vergleich (κ ≥ 2), einen vollen mit anderem α (u > 12) oder einen vollen mit gleichem α.
  - Im letzten Fall ist die Summe der beiden Relationen eine billige Kollision Q–R mit Nichtnull-Werten, wieder κ ≥ 2.
  - Also nur P und Q. Das ist dieselbe Fallunterscheidung wie in Satz E (9.2).

#### 5.3 Die beiden Maskenaufzählungen

**Gelesen, nachgerechnet (Lauf). Trägt.**

`cheap.cpp` und `cheap-uone.cpp` gehen so vor:
- Jedes k ∈ K ∖ 0 bekommt höchstens einen von 21 Farb-Punkt-Orten. Das ist f₁ ≤ 1 mit Schließung bei gleichem Ort, zusammen 9.325 Belegungen.
- Der reine K-Teil hat Rang ≤ 3 (f₂ ≤ 3).
- K-Vertreter der Labels werden nur dort gewählt, wo ein billiger Vergleich sie erzwingt.
- Dann folgen Σκ⁰ ≤ 3 + θ, im Gleichheitsfall das Kriterium (I) und der Test „höchstens ein Nichtnullvektor über jeder K-Geraden“.

Im Gleichheitsfall Σκ⁰ = 4 sind die erzeugten K-Räume die ganzen E_c. Dann ist auch B_c ∩ A ⊗ K der Spann der reinen K-Pfade. Das habe ich nachvollzogen: Ein Element von B_c in A ⊗ K mit gemeinsamem α ≠ 0 brauchte u_c ≥ 11. In einer Farbe mit u_c ≤ 10 gibt es das also nicht, und in einer relaxierten Farbe schließt Σκ⁰ = 4 es aus. Farben, in denen ein voller Vergleich möglich ist, sind relaxiert: volle Punktmaske, keine K-Eignung. Das ist permissiv und damit richtig für eine Obermenge.

`masks.py` (`local`) zählt bei β_c − w_c ≤ 1 die Koeffizienten der Label- und Zusatzrechten in einer Basis aus reinen Punktvektoren vollständig durch:
- Ein einfacher Vertreter an R existiert genau dann, wenn G(a) an R einfach ist und F_j(a) ∈ ⟨R, L_j⟩ für alle Basisstellen j gilt.
- Die Unabhängigkeitsbedingung ist richtig gefasst.
- Die DP-Zustände wachsen monoton, denn die Rolle (aj = 0) ist die Identität. Der Abbruch bei Gleichheit ist daher korrekt.
- Bei β_c − w_c ≥ 2 wird die volle Maske gesetzt.

Die Querwerte in `trans` sind die Formeln aus H5 §1.

#### 5.4 u = 0: das Ergebnis

**Nachgerechnet (Lauf).** `intersect.py` gibt bei e = (1, 2, 0) keine Zeile im billigen Zweig und acht im vollen. Im vollen Zweig ist Farbe 0 nach 5.2 auf die Schlüssel mit Label an P oder Q beschränkt. Die Kapazitätsgrenzen 6/5/3 stehen für κ₀ ≤ 11/12/14 und sind ohne K5 richtig (R1).

#### 5.5 u = 1: verschiedene Kollisionspunkte

**Nachgerechnet (Lauf).** `uone-bin.py` mit `cheap-uone.cpp` lässt nur Zeilen mit col = −2 übrig (P = Q_c): 734 je e-Muster (1,0,2) und (1,2,0). Das deckt P = 4 und P = 1 mit Kollisionsfarbe ≠ 0. Die Fallzuordnung in `cheap-uone.cpp` passt zu `uone-bin.py`:
- billig kollinear mit he = h ∖ {c};
- voll nur bei c ∈ h;
- gleicher Punkt ohne Kollisionsannahme.

### 6. H5θ §2: reiner Relationspreis, κ₀ ≤ 11

**Hergeleitet. Trägt mit Präzisierung (R5).** Lemma P (KD §3.5) mit d = 1 und ρ^K = 0. Der Schritt im Einzelnen:
- Wegen U = A ⊗ M gibt es J₀ mit ℰ(J₀(R)) = R ⊗ α₀. Die Reste k_R erfüllen Σ R ⊗ k_R = 0 und sind affin. Die sieben Rechten spannen also höchstens vier Dimensionen.
- Die sieben Tensoren haben nur die eine Relation „alle sieben“, denn ihre Bilder R² ⊗ α₀ haben nur diese. Also ist jede Sechser- und jede Fünferteilmenge unabhängig.
- Eine volle reine Relation kostet daher β_c − w_c ≥ 2. Eine Kernrelation scheitert an f₁ ≤ 1 und dim K = 2.

In den acht Zeilen und den 1.468 Zeilen gilt β_c − w_c ≤ 1. `check_input.py` und `decode` in GP stellen das mit Assertions fest. Also ρ = 0, Δ = 10, und Griesmer gibt κ₀ ≤ 11 ohne K5. Mindestens 6 aktive Ω bei u = 0, mindestens 7 bei u = 1.

### 7. H5θ §3: (0,1,1)

#### 7.1 Viererträger

**Hergeleitet. Trägt.** Die fünf reinen Trägertensoren sind unabhängig und liegen über höchstens vier Rechten. Ergänzt man sie zu einer reinen Basis von B₀, wächst der Rechtsspann um höchstens eins je Tensor; W_c ist der Spann der Basisrechten. Also w₀ ≤ 4 + 5 = 9, und die vier Zeilen mit w₀ = 10 fallen.

Bei w₀ = 9 ist alles scharf:
- dim C = 4 und W₀ = C ⊕ ⟨r₁, …, r₅⟩;
- D₀ = ⟨sieben Trägertensoren⟩ (dim 6) ⊕ ⟨P_i ⊗ r_i⟩;
- u₀ = 11 = dim D₀, also κ₀ = 0.

#### 7.2 Billige Kollision in Farbe 2

**Hergeleitet, nachgerechnet. Trägt mit Präzisierung (R8).** Die Kollision ist zwingend:
- Ohne aktiven Schlüssel mit Label 2 an einem Fremdpunkt bleiben höchstens vier Schlüssel, alle an verschiedenen linken Matrizen. Nötig sind sechs.
- Also nutzt eine aktive Ω das Label an ihrem dritten Punkt R ≠ P. Ihre Farbkomponente dort ist ein einfacher Vertreter.

Der Typ ist billig kollinear:
- dim D₂ = 9, also nicht voll.
- Rang 2 gäbe u₂ ≤ 5 < 6.
- Also kollinear mit l ∈ K, und (P + R) ⊗ l ist ein reiner Pfad. Daher liegt l in der **einen** Gruppe W_{2,P+R}.
- β₂ = w₂ und ρ₂ = 0 machen die Gruppen W_{2,R′} direkt.

#### 7.3 (S*) auf beiden Seiten, für dieselben Ω

**Hergeleitet. Trägt mit Präzisierung (R6).** Prüfpunkt des Auftrags. Ich schreibe die Herleitung vollständig aus.

*Zugehörigkeit.* Für jede Ω an (p, q, r = p + q) gilt ᾱ ∈ L_p ∩ T_r^act.
- **Seite 0:** Ihre Farbkomponente p ⊗ x liegt in D₀, mit x ∈ W₀ wegen t₀ = 0. Schreibe x = c + Σ c_i r_i. Der Vergleich der Komponenten in A ⊗ C ⊕ ⊕_i A ⊗ r_i zeigt c_i ≠ 0 nur bei P_i = p. Da ℰ(C) ⊆ A ⊗ N, folgt ᾱ = Σ_{P_i=p} c_i μ̄_i ∈ L_p.
- **Seite 2:** Ihre Komponente r ⊗ v liegt in D₂ = B₂ + ⟨P ⊗ l⟩, mit v ∈ W₂ wegen t₂ = 0. Der Vergleich in ⊕_{R′} A ⊗ W_{2,R′} gibt drei Fälle:
  - v_{R′} = 0 für R′ ∉ {r, P + R};
  - v_{P+R} ∈ ⟨l⟩;
  - v_r ∈ W_{2,r}.

  Also gilt ℰ(v) = ℰ(v_r) und ᾱ ∈ T_r^act. Das deckt auch die aktive Ω am Fremdpunkt R mit v = w_R + l.

*Seite 0 der Sättigung.* Wegen 3w₀ − β₀ = 17 ist A ⊗ W₀/B₀ → E/E₀ ein Isomorphismus. Die n₀ spannen also A ⊗ W₀/B₀, und dieser Raum zerfällt in (A ⊗ C)/⟨fünf Trägertensoren⟩ ⊕ ⊕_i (A/P_i) ⊗ r_i. Die Projektion auf den zweiten Summanden ist dort wohldefiniert, denn B₀ projiziert auf null.
- Die Korrekturen a₁P ⊗ r₀ + bQ ⊗ z₀ liegen in A ⊗ C und projizieren auf null.
- Das Bild von n₀(ω) liegt **nur im Block des Punkts p(ω)**.
- Spannen alle Bilder die direkte Summe der Blöcke, so spannt jeder Block für sich die Bilder seiner ω.
- Ψ: (a mod P_i) ⊗ r_i ↦ (P_i ∧ a) ⊗ μ̄_i bildet den p-Block auf N_p ⊗ L_p ab und n₀(ω) auf (p ∧ r) ⊗ ᾱ_ω.

Das ist die erste Gleichung.

*Seite 2 der Sättigung.* (v, b) ↦ [v + bQ ⊗ z₂] ist ein Isomorphismus (A ⊗ W₂/B₂) ⊕ F₂ → E/E₀ (Dimension 17 = 3·8 − 8 + 1, surjektiv). Es gilt A ⊗ W₂/B₂ = ⊕_{R′} (A/R′) ⊗ W_{2,R′}.
- n₂′(ω) = q ⊗ v + a₁P ⊗ l hat Anteile im Block r(ω) und im Block P + R. Der zweite liegt in A ⊗ ⟨l⟩.
- Ψ₂: (a mod R′) ⊗ w ↦ (R′ ∧ a) ⊗ μ̄(w) tötet A ⊗ ⟨l⟩, denn ℰ(l) = 0.
- Für r ≠ P + R kommen im Block r nur die ω mit drittem Punkt r vor.
- Für r = P + R kommen andere ω nur mit l-Termen dazu, und die verschwinden unter Ψ₂.

So folgt N_r ⊗ T_r^act = span{(p ∧ r) ⊗ ᾱ_ω : r(ω) = r} für jedes r. Das ist die zweite Gleichung. Beide Gleichungen laufen über dieselben 17 Ω mit demselben ᾱ_ω, denn jede Ω hat ein α in allen drei Farben.

*Σ dim L_p = 5.* Die Bilder der fünf Zusatztensoren P_i² ⊗ μ_i sind modulo S ⊗ N unabhängig, denn u₀ = 6 + 5. Am selben Punkt wäre eine Relation der μ̄_i eine Relation dieser Bilder. Also dim L_p = #{i : P_i = p}.

*Rang neun.* Der Normalenrang zwölf projiziert auf Λ²A ⊗ M′, Rang neun.

#### 7.4 Fixpunkttest

**Gelesen, nachgerechnet (Lauf). Trägt.** `closure.cpp` setzt die Formeln wörtlich um:
- `supported(L,T,r)` ist Σ_{p≠r} (p ∧ r) ⊗ (L_p ∩ T_r);
- `saturate` behält a genau dann, wenn (b ∧ r) ⊗ a für b ∈ {1, 2, 4} im Spann liegt, also N_r ⊗ a ⊆ Spann;
- die L-Seite ist symmetrisch, `allnormal` ist der Rang von Σ (p ∧ r) ⊗ (L_p ∩ T_r).

Beide Schritte entfernen keine wirkliche Richtung: Der T-Schritt hält T_r ⊇ T_r^act nach (S*) Seite 2 und Induktion. Der L-Schritt lässt die wirklichen L_p nach Seite 0 unverändert. Jede Normale der wirklichen Ω liegt im Spann am Fixpunkt.

Die Rekursion zählt jedes Tupel mit Σ dim = 5 genau einmal, zusammen 730.541. Am Fixpunkt ist der Rang immer 0, 3 oder 6, nie 9. Die Gegenprobe mit sechs Richtungen erreicht 9. Damit fallen die vier Zeilen mit w₀ = 9, und (0,1,1) bei θ = 1 ist ganz ausgeschlossen (unter den Eingängen).

### 8. H5θ §4.2: Mischlabel

**Hergeleitet. Trägt.** Bei e = (1, 0, 2) hat der Defekt (a₀, a₁, b) = (1, 0, 1) die Labels (0, 0, 3). Es gibt also v ∈ V mit Farbkomponenten in B₀, B₁ und einer Klasse 3 in der Doppelfarbe. Wäre R ⊗ x ∈ D_D irgendwo ein einfacher Vertreter der Klasse 3, so läge (0, 0, R ⊗ x) in V, wäre also rein. Widerspruch. Das gilt unabhängig von den Schlüsseln. Daraus folgt auch: Die Labels 1 und 2 der Doppelfarbe haben keinen gemeinsamen einfachen Punkt. Bei e = (1, 2, 0) gilt dasselbe nach Farbtausch.

### 9. GP: Satz E und der Registertest

#### 9.1 Normalen- und Kernpreise (GP §2)

**Hergeleitet. Trägt.**
- (1): D_c wird von einfachen ausgerichteten Vektoren erzeugt (Satz K (B)). Daher U_c = Σ R² ⊗ M_{c,R} mit dem Kern der konstanten Familien.
- (2): Die Normale jeder Ω liegt in R^⊥ ⊗ M_{c,R}.
- (3): Liegt das Bild in S ⊗ (M/⟨α⟩) bei Rang ≤ 4, so gilt s̄ = 0, und die projizierten Normalen haben Rang ≤ 8 < 9.
- Zwei Richtungen: U_c ⊇ S ⊗ N vom Rang zwölf. Bei u_c ≤ 12 also U_c = S ⊗ N, jedes α_ω liegt in N, und der Normalenrang ist ≤ 6.
- §2.2: Σκ ≤ 4. Bei κ_c ≥ 4 sind die anderen E null. Die Injektivität kommt aus den zwei Nullkernen, also O ≥ 18. (5) ist B′ aus normalen §2.2.
- Die Fallrechnung s_c = 0 / s_c > 0 stimmt: O ≤ 16 bzw. ≤ 12.

#### 9.2 Satz E und die Vollständigkeit von GP §3.2

**Hergeleitet. Trägt.** Prüfpunkt des Auftrags. Jeder der beiden Vergleiche (P–R, P–S) ist voll oder billig, billig zerfällt in kollinear und Rang 2 (5.1). Die Paare sind:

| Vergleich 1 | Vergleich 2 | Widerspruch |
|---|---|---|
| Rang 2 | beliebig | κ_c ≥ 4, §2.2 |
| kollinear k | kollinear k | zwei reine Pfade (P+R) ⊗ k, (P+S) ⊗ k, f₁ ≤ 1 (P + R ≠ P + S) |
| kollinear k | kollinear k′ ≠ k | P ⊗ k, R ⊗ k, P ⊗ k′, S ⊗ k′ unabhängig, κ_c ≥ 4 |
| voll | billig | u_c ≥ 11 und κ_c ≥ 2, dim D_c ≥ 13 > 12 |
| voll a | voll a′ ≠ a | u_c > 12 |
| voll a | voll a | R ⊗ (x_R + x′_R), S ⊗ (…) über K, Klasse λ, unabhängig; κ_c ≥ 2 und u_c ≥ 11 |

Die Fälle decken jede Auswahl der Vergleichsrelationen ab. Die beiden P-Vertreter dürfen verschieden sein; das stört keinen Fall. Die Voraussetzung dim D_c ≤ 12 gilt in allen Registerzeilen (Assertion in `decode`). E gilt für jedes Label mit einfachem Vertreter am nativen Punkt:
- Label 1 in jeder Farbe (nativ P), auch in der Kollisionsfarbe mit P = Q_c;
- Label 2 der Doppelfarbe (nativ Q_c);
- Label 3 ist nach 8 nirgends einfach.

#### 9.3 Registertest und Monotonie (GP §4)

**Hergeleitet, gelesen, nachgerechnet. Trägt mit Präzisierung (R7).** Prüfpunkt des Auftrags. Alle drei Filter sind monoton steigend in der Schlüsselmenge:
- Kapazität (7): Rang je linker Matrix wächst mit der Menge.
- Querrang (9): wie 2.3; der Rang über eine Obermenge ist mindestens der Rang über die wirkliche Menge.
- Anwesenheit der Referenz (Q, a = 4).

Die Alternativen sind Obermengen der wirklichen Schlüsselmengen. `variants` gabelt je Farbe und Label 1 bzw. 2 über die Fremdpunkte der Maske. Eine wirkliche Auswahl hat nach E höchstens einen Fremdpunkt je Paar (c, λ) und liegt in der Alternative mit diesem Punkt; ohne Fremdpunkt liegt sie in jeder. Versagt jede Obermenge an (7), (9) oder der Referenz, so versagt die wirkliche Menge.

Die Querspalten in `columns` sind (8) wörtlich mit b in jeder Farbe (u = 1). Die Bedingung lautet 18 + β_c − 3w_c. Vorausgesetzt ist, dass die wirkliche Menge in der Maske liegt: Vollständigkeit der H5-Register und die Löschung von Label 3 (8). Das ist R7.

Ergebnis (nachgerechnet): 848 Zeilen mit 1.928 Alternativen, 1.468 Zeilen mit 3.264 Alternativen, keine besteht. Der Cliquentest in `independent.py` kommt zum selben Ergebnis.

### 10. Gesamtbild

Unter (IH_14) und den Eingängen in 1 ist H5 bei θ = 1 ausgeschlossen. Die tragenden Teile:
- **u = 0:** H5 §§1–4 → acht Masken → H5θ §2 (κ₀ ≤ 11), §3.1 (w₀ = 10 fällt), §3.2–§3.4 (w₀ = 9 fällt).
- **u = 1, P ≠ Q_c:** H5 §4 mit §6 → keine Zeile.
- **u = 1, P = Q_c:** H5 §6 → 1.468 Masken → GP (Satz E, Mischlabel, sieben Aktive, (9)) → keine Zeile.

H5θ §4.3 und die Zwischenregister mit 1.300, 984 und 848 Zeilen sind für den Schluss nicht nötig, denn GP leert das Register mit 1.468 Zeilen direkt.

Wo ein Handschritt an einer Programmzahl hängt:

| Stelle | Programm | Was ich getan habe |
|---|---|---|
| H5 §1, W = X | `kernel.py` | unabhängig nachgerechnet (Anhang A) |
| H5 §3, Satz D | `relation.py` | KD hat die Tafel unabhängig nachgerechnet; Handschritte gelesen (4.1) |
| H5 §4.1, §6 | `masks.py`, `cheap*.cpp`, `intersect.py`, `uone-bin.py` | Code gelesen (5.3), Lauf wiederholt; die Aufzählung selbst nicht unabhängig neu geschrieben |
| H5θ §3.2 | `check_input.py` | Code gelesen, Lauf wiederholt |
| H5θ §3.4 | `closure.cpp` | Code gegen (S*) gelesen (7.4), Lauf wiederholt |
| GP §3.1 | `local_check.py` | Klassifikation von Hand (5.1) |
| GP §4.3 | `foreign_bound.py`, `independent.py` | `foreign_bound.py` gelesen, Lauf wiederholt |

Die größte verbleibende Abhängigkeit vom Programm ist die Vollständigkeit der H5-Masken. Ihre Modellierung halte ich nach dem Lesen für richtig. Eine unabhängige Neuimplementierung habe ich nicht geschrieben.

---

## Teil 2: Was sich ergibt

**Vermutet.** Höchstens drei Punkte, keine ausgeführten Beweise.

1. **Ein Handlemma statt `closure.cpp`.** Am Fixpunkt kommen nur die Normalenränge 0, 3 und 6 vor, also Vielfache von drei. Die Gegenprobe mit sechs Richtungen erreicht 9. Vermutung: Unter gegenseitiger Sättigung ist der gemeinsame Spann von der Form Λ²A ⊗ N′ mit N′ ⊆ M′, und dim N′ = 3 erzwingt Σ dim L_p ≥ 6. Das wäre ein Gegenstück zu Satz K (C) (Rang durch drei teilbar). Es ersetzte 730.541 Tupel durch ein kurzes Argument und wäre für Lean günstiger.
2. **„Ein voller Vergleich kostet β_c − w_c ≥ 1“ als allgemeiner Filter.** Das Argument aus H5θ §3.1 braucht nur U = A ⊗ M: fünf unabhängige reine Trägertensoren über höchstens vier Rechten. In jeder binären Lage mit β_c = w_c kann die Farbe c also auch bei dim D_c ≥ 11 als billig geführt werden. Das sollte die relaxierten Farben in den binären Registern bei θ = 2 und 3 (H5 §5, §6) verengen. Zusammen mit (S*) könnte es auch den offenen Zweig H3a mit voller Paketkollision (normalen §6) treffen, wenn dort eine zweite Farbe billig gesättigt ist.
3. **Satz E bei θ = 2.** Bei θ = 2 gilt Σκ ≤ 5, und κ_c ≥ 4 erzwingt keine Direktheit mehr. Die Fälle „Rang 2“ und „kollinear, k ≠ k′“ von E fallen also nicht unmittelbar. Nächste Frage: Liefert das zweite Label einer Doppelfarbe die fehlende Kerndimension? Dann könnten E, κ₀ ≤ 11 und der Querrang (9) die binären θ = 2-Register ebenso leeren wie bei θ = 1.

---

## Anhang A: eigener Nachrechner zum Breite-eins-Quotienten (H5 §1)

Nur Standardbibliothek, Aufruf `python3 -I width1.py`, rund 10 s, im Scratchpad gelaufen. Ausgabe:

```
rank-one products 189
candidate R 206209
R spanned by rank-ones 339
distinct V 339
package checks 9492 contained 0
```

```python
from itertools import combinations, product
def span(vs):
    s={0}
    for v in vs:
        if v not in s: s|={x^v for x in s}
    return frozenset(s)
# product (p,q)(x)(x,y) as blocks (p.x, p.y, q.x, q.y), 3 bits each
def prod_(p,q,x,y): return (p*x)|((p*y)<<3)|((q*x)<<6)|((q*y)<<9)
def Pi(t):
    px=t&7; py=(t>>3)&7; qx=(t>>6)&7; qy=(t>>9)&7
    return px|(qy<<3)|((px^py^qx^qy)<<6)   # colours p.x, q.y, (p+q).(x+y)
tau=[(a<<3)|(a<<6) for a in (1,2,4)]       # tau(a): both cross blocks equal a
ones=sorted({prod_(p,q,x,y) for p in range(8) for q in range(8)
             for (x,y) in ((1,0),(0,1),(1,1)) if p or q})
print('rank-one products',len(ones))
spaces=set()
for tr in combinations(ones,3):
    S=span(tau+list(tr))
    if len(S)==64: spaces.add(S)
print('candidate R',len(spaces))
good=[S for S in spaces if len(span([t for t in ones if t in S]))==64]
print('R spanned by rank-ones',len(good))
Vs={frozenset(Pi(t) for t in S) for S in good}
assert all(len(V)==8 for V in Vs)
print('distinct V',len(Vs))
bad=checks=0
for V in Vs:
    for P in range(1,8):
        for x,y,z in product(range(2),repeat=3):
            a=P*x; b=(P*y)<<3; c=(P*z)<<6
            trip={a^b,a^c,b^c}          # three-Y package plane at P
            if 0 in trip: continue
            checks+=1; bad+=trip<=V
print('package checks',checks,'contained',bad)
```

Jeder Raum R′ der Dimension sechs, der τ(E′) enthält und von Rang-eins-Produkten erzeugt wird, hat die Form τ(E′) + ⟨drei Rang-eins-Produkte⟩: Man wählt drei Erzeuger, deren Bilder R′/τ(E′) aufspannen. Die Aufzählung ist also vollständig.

---

## Gelesen, Offenlegung, Verbrauch

- **Gelesen:**
  - `CLAUDE.md` und der Auftrag;
  - die Gliederung von `PROTOKOLL.md`, der Kopf von `STATUS.md`, das Ende von `LOG.md`, die Dateinamen in `versuche/` (kein Eintrag zu H5);
  - H5 ganz, H5θ ganz, GP ganz, KD ganz;
  - theta §§1–3, normalen §§1–10, GL-143 Kopf und §1, GL-H4 Kopf und 1.1;
  - PD, Stellen zu Paketen und §5 (Breite eins);
  - der Code: in `chatgpt-14-3-h5/` die Dateien `masks.py`, `cheap.cpp` (mit dem Unterschied zu `cheap-uone.cpp`), `intersect.py`, `uone-bin.py` und `kernel.py`; in `chatgpt-14-3-h5-theta-eins/` die Dateien `check_input.py` und `closure.cpp`; in `chatgpt-14-3-h5-gleichpunktig/` die Dateien `foreign_bound.py` und `local_check.py`; dazu die drei `run.sh` und die drei Begleitchat-Läufe.
- **Nachgerechnet:** die drei `run.sh` aus Kopien im Scratchpad, Rückgabecode jeweils 0; dazu Anhang A.
- **Offenlegung:** Das Projektgedächtnis enthielt nichts zu diesem Auftrag. Ich habe nichts hineingeschrieben.
- **Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit rund zwei Minuten für die drei Prüfer und 10 s für Anhang A.
