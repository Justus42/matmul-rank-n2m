Außerhalb der Stufen, ungeprüft, kein Status.

# Beweisarchitektur für den binären Dreizehner: Produktspann, Farbhülle und aktive Stellen

**Autor:** Claude Code (Fable). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-fable-beweisarchitektur-m13.md` (Auftragsnummer `fable-beweisarchitektur-m13`), dazu der Nachtrag des Begleitchats während des Laufs (Schranke 2g ≤ d + e, Ausrichtung auf 13.3, Übertrag auf 14.3 und 15.3).

**Lesestand:** Der Auftrag entstand in `910bb91fe1b2aa28596087972aa0fba77c427136`. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `4521bc9` (Merge von Pull Request #1858); an ihm habe ich gearbeitet. Den Bericht `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` aus dem Nachtrag habe ich an `main` bei `1b4ca49` gelesen.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-beweisarchitektur-m13/` selbst gerechnet. *übernommen (Quelle)*: aus der genannten Datei, nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean-Lauf.

---

## Kurzantwort

**Die Frage ist nicht entschieden.** Es bleibt 64 ≤ R_F₂(⟨3,2,13⟩) ≤ 65. Ich habe 13.3 nicht ausgeschlossen. Was ich liefere, ist eine andere Zerlegung des Problems und ein Plan in sieben Paketen.

1. **Stand der Profile** (§1). Nach den Quellen bleibt bei Länge 64 nur 13.3 offen. 13.1 und 13.2 fallen über die straffe Kette (Opus, Dot), 13.5 über Dots binären Abstieg, 13.5 und 13.7 über die neue Schranke 2g ≤ d + e. Die Herleitung dieser Schranke habe ich nachvollzogen; sie trägt relativ zu Lemma F und den DIM-Identitäten (§2).
2. **Das Rahmenprofil ist keine Eigenschaft des Verfahrens allein** (hergeleitet, nachgerechnet, §3). Ein Verfahren ist eine Basis aus Rang-eins-Tensoren in seinem Produktspann R. Wechselt man die Basis innerhalb von R, so bleiben v, g, h*, n, s und die Summe d + e gleich. Der Wert d ändert sich. Beim bekannten binären 65er kommen im selben Spann (d, e) = (0, 3), (1, 2) und (2, 1) vor. **13.2 und 13.3 sind dieselbe Klasse von Produktspannen**, in zwei Basen gelesen.
3. **Die Größe, die 13.2 von 13.3 trennt, ist θ** (hergeleitet, §4). Es sei V der Pfadraum und D_c seine Projektion auf die Farbe c. Dann ist θ = Σ_c dim D_c − dim V die Kodimension von V in seiner **Farbhülle** D₁ × D₂ × D₃. θ hängt nur von R ab. Für g = 0 gilt: θ = 0 genau dann, wenn R eine Basis mit d = 0 hat. Dann ist diese Basis straff.
4. **Folge bei m = 13** (hergeleitet aus übernommenen Eingängen, §5). θ = 0 fällt mit der straffen Kette. Offen ist genau: g = 0 und θ ≥ 1. In jeder Basis eines solchen Spanns ist d = 1. An die Stelle der 37 Hilfsfälle (k_H, L, u, d_Ω, q_Ω) aus Dots letztem Bericht tritt **eine** ganze Zahl, die Defektdimension π′ mit 1 ≤ π′ ≤ 3.
5. **Struktur bei θ ≥ 1** (hergeleitet, §6). In einer Basis mit möglichst vielen Paaren besteht das Verfahren aus 25 − π′ Paaren und 14 + 2π′ Kerntermen. Die Kernterme zerfallen in inaktive (Pfadvektor im Paarraum) und aktive.
   - Höchstens 13 inaktive Kernterme sind unabhängig (Astras Datensatz bei (13, 14), übernommen).
   - Mindestens drei verschiedene linke Matrizen tragen einen aktiven Term.
   - Alle aktiven Terme haben Pfadvektoren in einem Raum der Dimension π′ modulo dem Paarraum. Im Fall π′ = 1 sind es Nebenklassen eines einzigen Vektors; dort sind die möglichen Zusammenstöße zweier aktiver Terme bis auf drei Typen bestimmt.
6. **Der Plan** (§8) macht die Frage in folgendem Sinn entscheidbar: Für π′ = 1, 2, 3 bleibt je ein endlicher Test über der Fano-Ebene nach dem Muster von Astras Rahmentest. Fällt er leer aus, ist 13.3 ausgeschlossen. Liefert er Daten, so prüft `spann.py` mit linearer Algebra, ob ein Kandidat für V ein Verfahren ist. Die Pakete sind einzeln vergebbar und einzeln prüfbar.
7. **Übertrag auf 14.3 und 15.3** (§9). Die Sätze der §§3, 4 und 6 hängen nicht an m. Bei m = 14 und 15 ist der Zweig θ = 0 aber nicht geschlossen; er ist der straffe Typ, den Dot bearbeitet. Der Zweig θ ≥ 1 braucht dort zwei Eingänge, die bei m = 13 vorhanden sind: die Ränge kleinerer Breite für das Einsetzen und die Schranke für die inaktiven Kernterme.

---

## 0. Bezeichnungen und Eingänge

**Übernommen (`erkundung/a10-a12/fable-beweisarchitektur.md` §§1–3 und `fable-c12-neuer-ansatz.md` §1; dort hergeleitet und nachgerechnet).**

- Ein binäres Verfahren der Länge r für ⟨3,2,m⟩ hat Stellen t mit A_t ∈ F₂^{3×2}, B_t ∈ F₂^{2×m}, C_t. Die drei Farben sind v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂. Linke Werte ℓ_c(t) = A_t v_c ∈ F₂³, rechte Werte ρ_c(t) = B_tᵀ J v_c ∈ X = F₂^m. E = F₂^{3×m}.
- Pfadvektor z(t) = (ℓ_c(t) ρ_c(t)ᵀ)_c ∈ E³, Pfadraum V = Spann der z(t), dim V = r − 3m bei unabhängigen Produkten. D_c ist die Projektion von V auf die Farbe c, V₀ = D₁ + D₂ + D₃.
- Y-Stellen haben linken Rang eins, Ω-Stellen linken Rang zwei. Die Zählidentität lautet r = 6m − |Ω| + σ/2 mit σ ≥ 0. Ein Verfahren mit σ = 0 heißt straff.
- Lemma S (Einsetzen): Für U′ ⊆ X mit dim U′ = j ist dim(V ∩ (F₂³ ⊗ U′)³) ≤ r − 3j − R_F₂(⟨3,2,m − j⟩).
- Lemma H: Σ_P P ⊗ w_P = 0 über die sieben Punkte gilt genau für w_P = x(P) + x₀ mit linearem x.

**Übernommen (Rahmen).** v, g, d, e, h*, n, s, J, H, S, K′, C wie in `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0. DIM-Identitäten: x = 5r − 24m = v + g + 2d + 2e + h*, dim S = r − 3m − g, dim C = 3m + g + d.

**Übernommen (Ränge für das Einsetzen).** R_F₂(⟨3,2,k⟩) = 5k für 3 ≤ k ≤ 12, dazu 6 und 11 für k = 1, 2. Stand nach den Quellen, die ich gesehen habe:

| k | Beleg |
|---|---|
| ≤ 9 | Lean, `erkundung/char2-allgemein/lean/paket-k5-k7/K5Restrict.lean`, `five_mul_le_rank` |
| 10 | Lean laut Commit-Betreff `e952ce6` („Ablage des binären Zehners in Lean“); nicht gelesen |
| 11 | Lean bedingt (`paket-m11`, `binary_eleven_rank_zmod_two_of_no_A11_E11`) |
| 12 | Prosa, gegengelesen, bedingt auf die Rahmeneingänge (`erkundung/a10-a12/begleitchat-lesenotiz.md`, letzter Nachtrag zu C₁₂) |

Jede Aussage unten, die Lemma S bei m = 13 benutzt, ist auf diese Zeilen bedingt.

## 1. Stand der fünf Profile bei Länge 64

**Übernommen (Lean, `erkundung/char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean`, `binary_rest_profile_thirteen`).** Jedes binäre Verfahren der Länge 64 hat im bewegten Rahmen eines der fünf Profile (v, g, d, e, h*, n, s):

| Zeile | Profil | Stand | Quelle | gegengelesen |
|---|---|---|---|---|
| 13.1 | (3,0,0,0,5,3,0) | fällt | straffe Kette: `erkundung/a10-a12/opus-moonshot-a13-f2.md` §§1–2, 4; Restfall in `chatgpt-a13-restfall.md` | nach der Lesenotiz nein |
| 13.2 | (4,0,0,1,2,4,0) | fällt | dieselbe Kette (beide Profile mit dim K″ = 39) | nein |
| 13.3 | (4,0,1,0,2,4,0) | **offen** | – | – |
| 13.5 | (4,1,0,0,3,4,0) | fällt | `chatgpt-3213-modulprofil-13-5-ausschluss.md`; zweiter Weg: 2g ≤ d + e | erster Weg ja (Opus), zweiter laut Nachtrag vergeben |
| 13.7 | (5,1,1,0,0,5,0) | fällt | 2g ≤ d + e, `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §§1–2 | laut Nachtrag vergeben |

**Hergeleitet.** Zwei Stellen dieser Tabelle hängen an ungegengelesener Prosa: die straffe Kette für 13.1 und 13.2 und die neue Schranke für 13.7. Die straffe Kette ist auch ein Eingang meines Plans (§5, §6). Sie zuerst gegenlesen zu lassen, ist Paket P0.

## 2. Prüfung der Schranke 2g ≤ d + e

**Nachvollzogen (hergeleitet, relativ zu den Eingängen).** Dots Argument hat zwei Hälften.

- **Unten.** a_i² J = a_i · (a_i J) ⊆ a_i S ⊆ SP₁, und J ⊆ S ⊆ SP₁ wegen a₀ = 1. Lemma F (übernommen, `opus-binaerer-schritt-m10-12.md` §1.1) sagt: J + a₁²J + a₂²J ist direkt. Also dim SP₁ ≥ 3m.
- **Oben.** SP₁ ist das Bild von J ⊗ P₂ (Dimension 6m). Der Kern enthält das Bild von μ: T ⊗ P₁ → J ⊗ P₂ mit T = ker(J ⊗ P₁ → S), dim T = ρ = 3m − dim S. Ein Element von T ⊗ P₁ ist eine Matrix (t_ij) mit Einträgen in J, deren Spalten in T liegen: Σ_i a_i t_ij = 0. Sein Bild Σ t_ij X_i X_j verschwindet genau dann, wenn die Diagonale null und die Matrix symmetrisch ist (Charakteristik 2). Mit h = t₁₂ geben die Spalten 1 und 2: t₀₁ = a₂h, t₀₂ = a₁h. Die Spalte 0 ist dann a₁a₂h + a₂a₁h = 0. Die Einträge liegen genau für h ∈ H in J. Also ker μ ≅ H, und dim SP₁ ≤ 6m − 3ρ + n.
- **Einsetzen der DIM-Identitäten** bei s = 0 und k = 5m − r: ρ = m + k + g, n = 3k + g + d + e (beides nachgerechnet von Hand aus den Identitäten in §0). Das gibt dim SP₁ ≤ 3m + d + e − 2g.

**Befund.** Die Herleitung ist richtig. Sie benutzt Lemma F, s = 0 und die DIM-Identitäten, sonst nichts. Für 13.5 ist 2g = 2 > 0, für 13.7 ist 2 > 1. Beide fallen. In der Sprache von §3 ist 2g ≤ d + e eine Aussage über den Produktspann, denn g und d + e hängen nur von ihm ab.

## 3. Der Produktspann und was von der Basis abhängt

**Hergeleitet.** Es sei R ⊆ F₂^{3×2} ⊗ F₂^{2×m} der Spann der Produkte A_t ⊗ B_t. Brent sagt genau: R enthält die 3m Tensoren τ_N (N ∈ E). Die Abbildung Π: A ⊗ B ↦ z hat den Kern τ(E), und V = Π(R). Umgekehrt ist R = Π⁻¹(V). Ein Verfahren der Länge r ist also dasselbe wie

- ein Raum V ⊆ E³ der Dimension r − 3m, für den Π⁻¹(V) von Rang-eins-Tensoren aufgespannt wird,
- zusammen mit einer **Basis** von Π⁻¹(V) aus Rang-eins-Tensoren.

Für jede der 63 linken Matrizen A ≠ 0 ist 𝒴_A = {B : z(A, B) ∈ V} ein linearer Raum, und die Rang-eins-Tensoren in R sind genau die A ⊗ B mit B ∈ 𝒴_A. `spann.py` berechnet die 63 Räume und entscheidet, ob Π⁻¹(V) von ihnen aufgespannt wird.

**Satz I (was nur von R abhängt).** Die Größen g, n, s, h*, v und d + e hängen nur von V ab, nicht von der Basis. Der Wert d hängt von der Basis ab.

*Beweis.*
- g: dim S = Rang der Auswertung V → E an einer generischen Richtung v, z ↦ z(v) = Σ_c λ_c(v) z_c mit λ(v) = (u₀(u₀+u₁), u₁(u₀+u₁), u₀u₁). Denn die Spalten von S sind (⟨ℓ_v(t) ρ_v(t)ᵀ, M⟩)_t, und ℓ_v ρ_vᵀ = z(t)(v).
- n: h = Qy ∈ J liegt genau dann in H, wenn es y₁, y₂ gibt mit ℓ_{v,i}(t) · ρ_v(t)·y = ℓ_{v,0}(t) · ρ_v(t)·y_i für alle Stellen t und i = 1, 2. Das ist die Bedingung, dass die beiden Funktionale e_i ⊗ y − e₀ ⊗ y_i auf allen z(t)(v) verschwinden, also auf dem Bild der Auswertung. Sie hängt nur von V ab. Für s (dieselbe Bedingung, eine Stufe weiter) gilt dasselbe.
- h* = ρ_J − 3n + s mit ρ_J = 3m − dim S, und v = n − s.
- d + e folgt aus x = v + g + 2d + 2e + h*.
- d: dim C = Rang der Vektoren ℓ_v(t) ⊗ z(t) ∈ F³ ⊗ V. Die Abbildung A ⊗ B ↦ ℓ_v(A) ⊗ z(A, B) ist quadratisch in A und setzt sich nicht linear auf R fort. ∎

**Nachgerechnet** (`lauf5.py`, `lauf6.py` Teil b).
- Binärer 65er für m = 13 (Hopcroft–Kerr-Blöcke): in der gegebenen Basis (3,0,0,3,4,3,0), in zwölf zufälligen Basen desselben Spanns einmal (3,0,1,2,4,3,0) und elfmal (3,0,2,1,4,3,0).
- Binärer 69er für m = 13: in der gegebenen Basis d = 1, e = 11; in zwölf zufälligen Basen d von 5 bis 9, stets d + e = 12.
- Binärer 79er für m = 16: in neun Basen stets (5,0,0,2,2,5,0).
- 199 aufgefüllte Spanne für m = 5, 6 (Hopcroft–Kerr plus ein oder zwei Rang-eins-Tensoren), je drei Basen: (v, g, h*, n, s, d + e) stimmt in allen Fällen überein (Assert).

**Folgerung (hergeleitet).** Die fünf Zeilen aus §1 sind vier Klassen von Produktspannen:

| Klasse | (v, g, h*, n, s) | d + e | Zeilen |
|---|---|---:|---|
| I₁ | (3, 0, 5, 3, 0) | 0 | 13.1 |
| I₂ | (4, 0, 2, 4, 0) | 1 | 13.2 (d = 0) und 13.3 (d = 1) |
| I₃ | (4, 1, 3, 4, 0) | 0 | 13.5 |
| I₄ | (5, 1, 0, 5, 0) | 1 | 13.7 |

Der Satz aus Lean gilt für jede Basis. In I₄ steht die Zeile (5,1,0,1,0,5,0) nicht in der Liste; also hat dort jede Basis d = 1.

## 4. Farbhülle, θ und die Paarbasis

**Definition.** V̂ = D₁ × D₂ × D₃ heißt die **Farbhülle** von V, und θ = dim V̂ − dim V = Σ_c dim D_c − dim V. Ein Vektor von E³ heißt **rein**, wenn er in genau einem Kanal steht und dort ein reiner Tensor P ⊗ y ist.

**Hergeleitet.**

- **(H1)** θ ≥ 0 hängt nur von V ab. θ = 0 gilt genau dann, wenn V von reinen Vektoren aufgespannt wird. Denn D_c wird von den reinen Tensoren ℓ_c(t) ρ_c(t)ᵀ aufgespannt.
- **(H2) Paare.** Liegt der reine Vektor (P ⊗ y)_c in V, so enthält R zwei Y-Produkte mit diesem Pfadvektor, eines je Klasse c′, c″ ≠ c. Ihre Summe ist τ_{P⊗y}: Sie berechnen die eine Ausgabe (PᵀA)(By) als zwei gewöhnliche Produkte. Das ist ein **Paar**. Zwei Stellen mit gleichem Pfadvektor sind in der Sprache von Dots Fano-Berichten ein Paar.
- **(H3) Hüllensatz.** R̂ = Π⁻¹(V̂) wird von Rang-eins-Tensoren aufgespannt und hat Dimension r + θ. Jedes Verfahren der Länge r liegt also in einem Verfahren der Länge r + θ, dessen Pfadraum ein Produkt von Farbräumen ist. (R̂ = R plus die Paare zu den reinen Tensoren der D_c.)
- **(H4) Paarbasis bei θ = 0.** Ist V = ∏ D_c, so hat R eine Basis aus dim V + dim V₀ Paarprodukten und 3m − dim V₀ Ω-Stellen. In ihr ist d = 0.
  *Beweis.* Jedes Y-Produkt in R hat einen Pfadvektor (0, P ⊗ x, P ⊗ y) mit beiden Teilen einzeln in V; es ist eine Summe zweier Paarprodukte. Die Paarprodukte spannen einen Raum der Dimension dim V + dim V₀ auf (Pfadanteil plus die τ_N mit N ∈ V₀). Ω-Stellen ergänzen. Für C zählen beide Glieder eines Paars denselben Vektor P ⊗ p bis auf einen Skalar. Also dim C ≤ dim V + (3m − dim V₀). Bei V = ∏ D_c ist der generische Auswertungsrang dim V₀, also g = dim V − dim V₀ und dim C ≤ 3m + g. ∎
- **(H5)** Für g = 0 sind gleichwertig: θ = 0; R hat eine Basis mit d = 0; R hat eine straffe Basis.
  *Beweis.* θ = 0 gibt d = 0 nach (H4). Eine Basis mit g = d = 0 hat |Ω| = 6m − r (übernommen, Rahmenbrücke, `fable-beweisarchitektur.md` §2 und §7, Lean-Paket `paket-rahmenbruecke`), ist also straff, und dann ist V = ∏ D_c (Satz 1′ dort). ∎

**Nachgerechnet.**
- (H4): In allen aufgefüllten Spannen mit θ = 0 hat die Paarbasis d = 0 (`lauf6.py`, Assert).
- Alle sieben bekannten binären Verfahren (m = 5, 8, 13, 13, 16, 17, 18) haben θ = 0, und die reinen Teile haben die Dimensionen der D_c (`lauf1.py`).
- **Gegenprobe über F₄** (`lauf6.py` Teil a): Der 64er über F₄ (`erkundung/steigung-fuenf/pappus/3x2x13-r64-gf4-new.json`) hat 14 Stellen mit linkem Rang zwei und 50 mit linkem Rang eins. Alle 50 verschwinden an einer der drei binären Farben (17, 17, 16). In den drei binären Farben ist dim D_c = (8, 8, 9), dim V₀ = 25 und θ = 0; an den Farben ω, ω² ist dim D_c = 25. Über F₄ gibt es also einen Spann mit θ = 0 bei m = 13. Dass θ = 0 über F₂ fällt (§5), liegt an der straffen Kette, nicht an der Sprache.

**Hergeleitet (Gradidentität, Nebenergebnis).** Die Auswertung ist eine Abbildung von Bündeln V ⊗ O(−2) → E ⊗ O über der projektiven Geraden. Ihr Kern hat Rang g und ist ⊕ O(−2 − a_i) mit a_i ≥ 1. Der Vergleich der Grade gibt

  Σ_c dim D_c = dim V − g + Σ a_i + deg⁻ + τ′,

mit deg⁻ ≥ 0 (Grad des saturierten Bildes) und τ′ ≥ 0 (Torsion außerhalb der einfachen Rangabfälle an den drei binären Punkten). Daraus: dim V₀ ≥ dim V − g, also e₀ := dim V₀ − (dim V − g) ≥ 0, und θ + g ≥ e₀. In 561 aufgefüllten Spannen ohne Verletzung nachgerechnet (`lauf3.py`). Die Identität ist Buchhaltung; ich benutze sie unten nicht.

## 5. θ = 0 fällt bei m = 13; was von 13.3 bleibt

**Hergeleitet aus übernommenen Eingängen.** Es sei r = 64, g = 0 und θ = 0. Dann ist V = ∏ D_c mit direkten D_c, dim V₀ = 25, codim V₀ = 14. Die Klassen der Ω-Stellen erzeugen E/V₀ ((W3) in `fable-beweisarchitektur.md`). 14 Stellen mit unabhängigen Klassen, der Raum V₀ und die Farbräume D_c sind ein Datensatz von Astra bei (m, k) = (13, 14): Endpunkttensoren in V₀, Klassen als Basis, Farbspanne direkt mit Summe ≤ 25. Solche Daten gibt es nicht (übernommen, `opus-moonshot-a13-f2.md` §§1–2 und `chatgpt-a13-restfall.md`).

**Bemerkung (nachgerechnet).** Mit g ≥ 1 und θ = 0 entstünde ein Datensatz bei (13, 14 + g) mit Farbdefekt höchstens g. Opus' Zählprogramm `ungleichungen.py` lässt mit dem Bereich k ≤ 18 für 8 ≤ m ≤ 13 nur k = m + 1 übrig. Nach 2g ≤ d + e braucht man das nicht mehr.

**Folgerung.** Ein binärer 64er hat einen Produktspann mit

  **g = 0, θ ≥ 1, (v, h*, n, s) = (4, 2, 4, 0), und d = 1 in jeder Basis.**

Die Zeile 13.3 ist damit basisfrei beschrieben. Der Versuch, 13.3 durch einen Basiswechsel auf 13.2 zurückzuführen, scheitert genau an θ (`versuche/V-M13-beweisarchitektur.md` Nr. 1).

## 6. Struktur bei θ ≥ 1

Durchweg: r = 64, m = 13, g = 0, θ ≥ 1.

### 6.1 Paarraum, Defektraum, Kernterme

**Definition.** W_{P,c} = {y ∈ X : (P ⊗ y)_c ∈ V}, B_c = Σ_P P ⊗ W_{P,c} (der von reinen Tensoren aufgespannte Teil von V im Kanal c), B = B₁ × B₂ × B₃ ⊆ V (der **Paarraum**), β = dim B und **π′ = 25 − β** (die **Defektdimension**). B^E = B₁ + B₂ + B₃ ⊆ E.

**Hergeleitet.**

- **(K1)** Wegen g = 0 ist die Summe B₁ + B₂ + B₃ direkt, dim B^E = β. (Eine Relation b₁ + b₂ + b₃ = 0 gäbe den Kernvektor (b_c/λ_c)_c der generischen Auswertung.)
- **(K2) Paarbasis.** R hat eine Basis aus 2β Paarprodukten und 14 + 2π′ weiteren Rang-eins-Tensoren, den **Kerntermen**. Ein Kernterm heißt **inaktiv**, wenn sein Pfadvektor in B liegt, sonst **aktiv**.
- **(K3)** Jeder inaktive Kernterm ist eine Ω-Stelle. (Ein Y-Produkt mit Pfadvektor in B liegt im Spann der Paarprodukte, wie in (H4).)
- **(K4)** Die Klassen der inaktiven Kernterme einer Basis sind modulo B^E linear unabhängig.
  *Beweis.* Die Relationsabbildung N ist bijektiv auf E. Die Relationen im Spann der Paare und der k₀ inaktiven Terme haben die Dimension β + k₀. Die Paarrelationen gehen auf B^E. Für einen inaktiven Term t ist N ≡ [ℓ₁(t) ρ₂(t)ᵀ] modulo B^E, weil die gekreuzten Tensoren der Paarglieder in B^E liegen. ∎
- **(K5) Kernsatz.** k₀ ≤ 13.
  *Beweis.* 14 inaktive Terme mit B^E als Teil des Raums, den Farbräumen B_c (direkt, Summe 25 − π′ ≤ 25) und unabhängigen Klassen sind ein Datensatz von Astra bei (13, 14). ∎ (bedingt wie §5)
- **(K6)** Mindestens 1 + 2π′ aktive Kernterme, und für jede linke Matrix A tragen höchstens π′ von ihnen unabhängig bei (𝒴_A modulo dem inaktiven Teil hat höchstens Dimension π′). Also tragen **mindestens drei verschiedene linke Matrizen** einen aktiven Term, für jedes π′.
- **(K7)** θ ≤ 2π′. (V = B ⊕ W_def mit dim W_def = π′, und D_c = B_c + Projektion von W_def.)
- **(K8)** π′ = d + ρ_x = 1 + ρ_x. Dabei ist ρ_x ≥ 0 die Zahl der linearen Abhängigkeiten unter den Vektoren ℓ_v(t) ⊗ z(t) der Kernterme und den P ⊗ p der Paare, über die Paarabhängigkeiten hinaus. (dim C = β + 14 + 2π′ − ρ_x = 39 + d.)

**Übernommen (`chatgpt-3213-ausnahmegerade-hankel.md` §1; in `opus-gegenlesung-fanokette.md` gegengelesen).** Bei dim K″ = 40 hat ein binärer 64er mindestens 22 Paare. Also **π′ ≤ 3**. Dots Paare sind über gleiche linke Originalformen definiert; dass seine Zahl meine Zahl β von unten beschränkt, habe ich nicht im Einzelnen abgeglichen (Paket P2).

**Einordnung (hergeleitet).** (K2)–(K6) sind die basisfreie Fassung dessen, was bei C₁₂ „Stellen im Träger von U“ hieß (`fable-c12-neuer-ansatz.md`, Satz C). Dort brauchte ich u = 2 und ℓ₀ = 0. Hier braucht es keine Annahme an u, ℓ₀, k_H oder L: Die Basis wird so gewählt, dass alles Reine in Paaren steht. Die 37 Hilfsfälle aus `chatgpt-3213-profil-13-3-13-7.md` §3 sind Fälle verschiedener Basen derselben Spanne; sie ordnen sich unter π′ ∈ {1, 2, 3}.

### 6.2 Der Fall π′ = 1

**Hergeleitet.** Es sei π′ = 1, also 24 Paare und 16 Kernterme, V = B ⊕ ⟨w⟩.

- **(A1)** Jeder aktive Kernterm hat z ≡ w modulo B, kanalweise: ℓ_c ρ_cᵀ ≡ w_c modulo B_c.
- **(A2)** Die **aktiven Kanäle** sind die c mit w_c ∉ B_c. Ihre Zahl ist θ + 1, also 2 oder 3.
- **(A3)** Zwei aktive Terme mit derselben linken Matrix unterscheiden sich um einen inaktiven Rang-eins-Tensor. Man darf annehmen, dass die aktiven Terme paarweise verschiedene linke Matrizen haben. Dann ist ihre Zahl a = 16 − k₀ ≥ 3.
- **(A4)** Bei θ = 2 sind alle aktiven Terme Ω-Stellen. Bei θ = 1 kann ein aktiver Y-Term nur die Klasse des inaktiven Kanals haben, und sein Punkt ist in beiden aktiven Kanälen derselbe.
- **(A5)** Zwei verschiedene aktive linke Matrizen haben in mindestens einem aktiven Kanal verschiedene Punkte P ≠ P′. Dort gilt P ⊗ ρ + P′ ⊗ ρ′ ∈ B_c mit ρ ∉ W_{P,c}, ρ′ ∉ W_{P′,c}.
- **(A6) Drei Typen.** Nach Lemma H ist dann v_Q = x(Q) + x₀ mit v_Q ∈ W_{Q,c} für Q ∉ {P, P′}, v_P ≡ ρ, v_{P′} ≡ ρ′ modulo W. Lemma S mit j = 1 verbietet, dass zwei verschiedene Punkte denselben Vektor ≠ 0 in ihrem W tragen. Die Fallunterscheidung nach dem Rang von x lässt genau drei Möglichkeiten:
  - **kollinear** (Rang 1): ρ ≡ ρ′ ≡ x₀ und x₀ ∈ W_{P+P′,c}. Der aktive Tensor wandert entlang einer Geraden, getragen von einem Paar am dritten Punkt.
  - **Dreieck** (Rang 2, Kern e außerhalb der Geraden): ρ ≡ y_a, ρ′ ≡ y_b mit unabhängigen Paarvektoren y_a ∈ W_{P+e,c}, y_b ∈ W_{P′+e,c} und y_a + y_b ∈ W_{e,c}.
  - **allgemein** (x injektiv): An den fünf übrigen Punkten stehen mindestens vier Paare des Kanals c mit rechten Vektoren in einem Raum der Dimension höchstens vier.
  Rang 2 mit Kern auf der Geraden und x = 0 sind unmöglich.

Mit (A3)–(A6) ist der Fall π′ = 1 ein endliches Problem über der Fano-Ebene: mindestens drei aktive Rahmen, ihre paarweisen Zusammenstöße in den aktiven Kanälen, dazu höchstens 13 inaktive Stellen mit den Relationsbedingungen der straffen Maschine. Ich habe dieses Problem nicht aufgezählt (Paket P4).

### 6.3 Einsetzen und die Quotienten nach Paarvektoren

**Hergeleitet.** Bei r = 64 gibt Lemma S für jedes U′ ≠ 0 der Dimension j: f(U′) := dim(V ∩ (F₂³ ⊗ U′)³) ≤ 2j − 1, mit Gleichheit bei U′ = X. Die Funktion f ist supermodular. Räume mit Gleichheit heißen **dicht**; Summe und Schnitt zweier dichter Räume mit Schnitt ≠ 0 sind dicht.

- Jeder Paarvektor y hat f(y) = 1. Der Quotient nach y ist ein Verfahren der Länge 60 für ⟨3,2,12⟩, also ein **optimales**.
- Für die Hülle sei F(U′) = dim(V̂ ∩ (F₂³ ⊗ U′)³). Der Quotient nach einem dichten U′ hat θ̄ = θ + 2j − 1 − F(U′) ∈ [0, θ]. Für einen Paarvektor: θ̄ = θ + 1 − F(y).
- Also: **Ein 64er mit θ ≥ 1 liefert für jeden Paarvektor y ein optimales binäres 60er-Verfahren für m = 12. Es ist nur dann rein (θ̄ = 0), wenn y zugleich rechter Vektor von θ weiteren unabhängigen reinen Vektoren der Hülle ist.**

**Vermutet (Reinheitsfrage Q(m)).** Jedes binäre Verfahren der Länge 5m für ⟨3,2,m⟩, 3 ≤ m ≤ 12, hat θ = 0.

**Hergeleitet (Skizze, bedingt auf Q(12), nicht ausgearbeitet).** Unter Q(12) und θ = 1 trägt jeder der mindestens 22 Paarvektoren y_i einen reinen Hüllenvektor a_i außerhalb von V, und a_i + a_j ∈ V. Für eine minimale lineare Abhängigkeit unter den y_i mit j + 1 Gliedern enthält der Raum U′ der Dimension j dann j + 1 Paare und j Differenzen, also f(U′) ≥ 2j, gegen Lemma S. Offen sind die Lagen, in denen diese 2j + 1 Vektoren abhängig sind (gleiche Punkt-Farb-Plätze, kollineare Tripel). Die Skizze zeigt, wie viel an Q(12) hängt.

**Nachgerechnet (schwacher Hinweis zu Q, `lauf7.py`).** Ausgehend von den Hopcroft–Kerr-Spannen für m = 3, 4, 5 habe ich je 150 Sekunden lang einen Rang-eins-Tensor hinzugefügt und alle (m = 3) oder bis zu 400 zufällige Hyperebenen des erweiterten Pfadraums geprüft. Keine andere Hyperebene war wieder ein Produktspann. Das ist eine Stichprobe, keine Klassifikation, und sie sagt nichts über Spanne, die weit von Hopcroft–Kerr liegen.

## 7. Wo F₂ gebraucht wird

**Hergeleitet.**
- In Satz I, im Hüllensatz und in (K1)–(K4), (K6)–(K8) nur als Grundkörper mit drei Farben. Über F_q gäbe es q + 1 Farben, und θ hinge von der Wahl dreier Farben ab (§4, Gegenprobe).
- In (K5) und §5 über den Ausschluss von Astras Datensatz (Fano-Ebene, binäre Rahmenschnitte).
- In Lemma S über die Ränge kleinerer Breite, die nur über F₂ gleich 5k sind.
- In (A6) über Lemma H (sieben Punkte, 16 Nullsummenmengen).
- In §2 über Lemma F.

## 8. Der Plan

Die Pakete sind so geschnitten, dass jedes eine Aussage mit festen Eingängen hat und einzeln gegengelesen oder nachgerechnet werden kann. „Art“ sagt, was für eine Arbeit es ist.

| Nr. | Aussage | Eingänge | Art | hängt ab von |
|---|---|---|---|---|
| **P0** | Die straffe Kette bei (13, 14) trägt: `opus-moonshot-a13-f2.md` §§1–2 und `chatgpt-a13-restfall.md`. Dazu die Gegenlesung von 2g ≤ d + e (laut Nachtrag vergeben). | Astra §§3–5 | Gegenlesung | – |
| **P1** | Satz I: g, n, s, h*, v, d + e hängen nur vom Produktspann ab; d nicht. | §3 | Gegenlesung; kleiner Lean-Baustein möglich (H als Bedingung an das Bild der Auswertung) | – |
| **P2** | Hüllensatz (H1)–(H5) und (K1)–(K4), (K6)–(K8). Abgleich von β mit Dots Paarzahl, also π′ ≤ 3. | §4, §6.1; Dots Hankel-Bericht §1 | Gegenlesung | P1 |
| **P3** | Kernsatz (K5) und seine Verschärfung: Mit Punktdirektheit und „jede Relation hat mindestens neun Stellen“ (Satz 2 der Beweisarchitektur) folgt k₀ ≤ 12, und eine Tabelle k₀ gegen (π′, l) wie in Satz C. | P0, P2; Lemma S | Herleitung mit kleiner Zählrechnung | P0, P2 |
| **P4** | **π′ = 1 ist leer.** Endlicher Test: aktive Rahmen nach (A3)–(A6), höchstens 13 inaktive Stellen, Budgets wie in Opus' `rahmen.py`, dazu die drei Zusammenstoßtypen. | P3; §6.2 | Programm nach dem Muster des Rahmentests; Positivkontrolle an den 79ern (dort π′ = 0), Negativkontrolle über F₄ | P3 |
| **P5** | **π′ = 2, 3.** Erst versuchen: ρ_x = 0, also π′ = 1 (aus der Gestalt der Abhängigkeiten unter den ℓ_v ⊗ z im Quotienten V/B, wo nur aktive Terme stehen). Gelingt das nicht: P4 mit einem Defektraum der Dimension 2 oder 3. | P3; (K8) | Herleitung, sonst Programm | P3 |
| **P6** | Reinheitsfrage Q(m) für m = 3, 4, 5: vollständige Nachbarschaft der Hopcroft–Kerr-Spanne unter „ein Tensor dazu, eine Hyperebene“, dann eine vollständige Liste der binären 15er für ⟨3,2,3⟩. | `spann.py`, `lauf7.py` | Rechnung | – |
| **P7** | Abschluss: Aus P0–P5 folgt, dass 13.3 leer ist; mit §1 dann R_F₂(⟨3,2,13⟩) = 65. | alle | Zusammenführung, Gegenlesung | P0–P5 |

**Reihenfolge.** P0, P1 und P6 sofort und nebeneinander. P2 nach P1. P3 nach P0 und P2. P4 und P5 nach P3. P7 zuletzt.

**In welchem Sinn das entscheidbar macht (hergeleitet).**
- Die Tests in P4 und P5 sind endlich, weil sie nur Rahmen, Punkte und Dimensionen kleiner lokaler Räume zählen, wie Astras Test.
- Sie prüfen notwendige Bedingungen. Ein leeres Ergebnis ist ein Ausschluss.
- Ein nichtleeres Ergebnis ist kein Verfahren. Es beschreibt aber V bis auf die Wahl der Räume W_{P,c} und der aktiven rechten Werte. Für jeden ausgeschriebenen Kandidaten entscheidet `spann.py` in Millisekunden, ob Π⁻¹(V) von Rang-eins-Tensoren aufgespannt wird, also ob es ein 64er ist. Das ist der Unterschied zum direkten Brent-Test (`versuche/V-C12-resttest-direkt.md`): Unbekannt ist V mit 25 Dimensionen, nicht 64 Stellen.

**Was der Plan nicht leistet.** Er setzt auf den Ausschluss. Ob P4 leer ausfällt, weiß ich nicht. Bei C₁₂ blieb an der entsprechenden Stelle (aktive Stellen) eine lange Fallarbeit; (A3)–(A6) verkürzen sie auf Zusammenstöße in einem einzigen Defektvektor, ersetzen sie aber nicht.

**Schätzung (vermutet).** P0: eine Sitzung. P1, P2: je eine halbe bis eine. P3: eine. P4: zwei bis vier, davon die Hälfte für Kontrollen. P5: eine bis fünf, je nachdem, ob ρ_x = 0 gelingt. P6: eine bis zwei.

## 9. Übertrag auf 14.3 und 15.3

**Hergeleitet.** Die Zeilen 14.3 = (4,0,1,0,3,4,0) und 15.3 = (4,0,1,0,4,4,0) gehören nach Satz I zur selben Klasse wie 14.2 und 15.2. Es überträgt sich:

| Schritt | m = 14, 15 | Bemerkung |
|---|---|---|
| Satz I, Hüllensatz, (H5) | unverändert | hängen nicht an m |
| θ = 0 ⇔ straffe Basis | unverändert | **Der Zweig θ = 0 von 14.3 und 15.3 ist der straffe Typ** und damit Teil von Dots Aufgabe (zusammen mit 14.2, 15.2). Ich bearbeite ihn nicht. |
| (K1)–(K4), (K6)–(K8), (A1)–(A6) | unverändert, mit 2m − 1 − π′ Paaren und m + 1 + 2π′ Kerntermen | – |
| (K5) k₀ ≤ m | nur, wenn es bei (m, m + 1) keinen Datensatz von Astra gibt | bei m = 14, 15 offen (Dots Aufgabe); bei m = 16 falsch, die 79er sind straff |
| Lemma S | braucht R_F₂(⟨3,2,m − 1⟩) = 5(m − 1) | also die Reihenfolge 13, 14, 15; ohne das nur f(U′) ≤ 2j |
| π′ ≤ 3 | Dots Paarschranke ist für m = 13 gerechnet | neu zu rechnen |
| 2g ≤ d + e | gilt für jedes m | schließt bei 14 und 15 weitere Zeilen, nicht 14.3, 15.3 |

Der Plan überträgt sich also als Gerüst. Er ist bei m = 14 und 15 an zwei Stellen schwächer: Die Schranke für die inaktiven Kernterme hängt am straffen Typ derselben Breite, und das Einsetzen hängt am exakten Rang der Breite davor. Die Zeilen 14.7, 14.8, 15.9, 15.10 (n = 5, d + e = 2) sind andere Klassen; für sie gilt Satz I, aber §6 müsste mit π′ = d + ρ_x ≥ 1 und anderen Zahlen neu aufgestellt werden.

## 10. Was nicht trägt

Sieben Ansätze stehen in `versuche/V-M13-beweisarchitektur.md`: der Basiswechsel von 13.3 nach 13.2, Flip-Wanderungen als Datenquelle, das Büschel zweiter Ordnung, eine Zählung über die Paarquotienten, Astras Datensatz in der Hülle, die zweite Pfadidentität über die Fahnen der Fano-Ebene und die Suche nach Nachbarspannen optimaler Verfahren.

## 11. Neu und übernommen

| Aussage | Belegart |
|---|---|
| Stand der fünf Profile | übernommen (Quellen in §1) |
| 2g ≤ d + e | übernommen (Dot); Herleitung nachvollzogen |
| Satz I | hergeleitet; an vier Verfahren und 199 Spannen nachgerechnet |
| (H1)–(H5), Hüllensatz | hergeleitet; (H4) nachgerechnet; (H5) benutzt die übernommene Rahmenbrücke |
| Gegenprobe über F₄ | nachgerechnet |
| Gradidentität | hergeleitet; drei Folgerungen an 561 Spannen nachgerechnet |
| θ = 0 fällt bei m = 13 | hergeleitet aus der übernommenen straffen Kette |
| (K1)–(K4), (K6)–(K8) | hergeleitet, nicht nachgerechnet (es gibt kein Beispiel mit g = 0, θ ≥ 1 bei minimaler Länge) |
| (K5) | hergeleitet aus der übernommenen straffen Kette |
| π′ ≤ 3 | übernommen (Dot), Abgleich der Paarbegriffe offen |
| (A1)–(A6) | hergeleitet, nicht nachgerechnet |
| Quotienten nach Paarvektoren, θ̄ | hergeleitet |
| Q(m), Skizze unter Q(12) | vermutet |
| θ ≤ 2d in den aufgefüllten Spannen | nachgerechnet (`lauf6.py`); allgemein gilt nur θ ≤ 2π′ |

## 12. Prüfstellen und Grenzen

**Hergeleitet.** Für eine Gegenlesung sind dies die tragenden Stellen:

1. **Satz I, Teil n.** H ist durch Funktionale auf dem Bild der Auswertung beschrieben. Zu prüfen: dass die Normierung a₀ = 1 und der äußere Basiswechsel daran nichts ändern. Meine Rechnung benutzt eine zufällige äußere Basis über GF(256) und zwei zufällige Richtungen.
2. **(H4).** Dass in der Paarbasis beide Glieder eines Paars für C denselben Vektor geben, und dass 3m − dim V₀ Ω-Stellen genügen.
3. **(K4).** Die Zählung β + k₀ der Relationen im Spann der Paare und der inaktiven Terme, und dass die gekreuzten Tensoren der Paarglieder in B^E liegen.
4. **(K5).** Dass 14 inaktive Terme mit B^E wirklich alle Voraussetzungen von Astras Daten erfüllen (R linear auf der Geraden, Klassen unabhängig von der Kreuzung, Farbspanne direkt).
5. **(A6).** Die Fallunterscheidung nach dem Rang von x.
6. **Die Brücke von Dots Paarzahl zu β.**

**Grenzen.**
- Kein Ausschluss von 13.3. Kein Verfahren gesucht oder gefunden.
- Für g = 0 und θ ≥ 1 bei minimaler Länge habe ich kein Beispiel; die Sätze in §6 sind nur an ihrer Herleitung zu prüfen. Die aufgefüllten Spanne (Länge 5m + 1, 5m + 2 bei m = 5, 6) sind keine Verfahren minimaler Länge.
- Die Rahmengrößen rechne ich an zwei zufälligen Punkten über GF(256). Ein ungünstiger Punkt könnte einen Rang zu klein geben; ich nehme das Maximum und habe keine Abweichung zwischen den Punkten gesehen.
- `PROTOKOLL.md`, `STATUS.md`, `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md` und `versuche/`.

## 13. Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe (nachgerechnet).** `fable-beweisarchitektur-m13/run.sh` ruft sieben Programme auf und schreibt `lauf.txt`. Python 3, nur Standardbibliothek. Es werden nur Eingabefaktoren gelesen, die Ausgaben nur für die volle Brent-Kontrolle in `lauf1.py`.

- `kern.py`: Arithmetik in GF(256), Laden, Pfadvektoren, binäre Größen, Rahmenprofil an einem Punkt.
- `spann.py`: die 63 Räume 𝒴_A zu einem Pfadraum und der Test, ob er ein Produktspann ist.
- `lauf1.py`: Größen und Profile der sieben bekannten binären Verfahren.
- `lauf2.py`: Flip-Wanderungen (gescheitert, siehe `versuche/`).
- `lauf3.py`: Folgerungen der Gradidentität an aufgefüllten Spannen.
- `lauf4.py`: Rahmenprofil gegen θ an aufgefüllten Spannen.
- `lauf5.py`: Abhängigkeit des Profils von der Basis.
- `lauf6.py`: Gegenprobe über F₄; Paarbasis; Invarianz; θ gegen d.
- `lauf7.py`: Nachbarspanne der Hopcroft–Kerr-Spanne für m = 3, 4, 5.
- `gf2.py`: Hilfsfunktionen (aus `fable-beweisarchitektur/` kopiert).

**Rechenblöcke.** Acht: die sieben Läufe einzeln (sechs unter fünf Sekunden, `lauf7.py` siebeneinhalb Minuten) und ein Gesamtlauf über `run.sh` (etwa zehn Minuten). Dazu ein Aufruf von Opus' `ungleichungen.py` mit erweitertem Bereich (unter einer Sekunde).

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, `versuche/README.md` und aus `versuche/` ganz: `V-BA-…`, alle `V-C12-…`, `V-A13-…`, `V-M3-…`, beide `V-2836-…`, `V-K1-…`, `V-KFQ-…`, `V-NPM-…`, `V-M17-…`, `V-DFH-…`; die übrigen nach Namen. Ganz: `chatgpt-3213-profil-13-3-13-7.md`, `begleitchat-lesenotiz.md` (dieser Ordner), `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`, `erkundung/a10-a12/fable-beweisarchitektur.md`, `opus-moonshot-a13-f2.md`, `codex-astra-a11-a12-f2.md`, `chatgpt-m15-frobenius-koszul.md`. In Teilen: `chatgpt-restprofile-9-11.md` (§§0–5.1), `fable-c12-neuer-ansatz.md` (§§0–4), `chatgpt-a13-restfall.md` (Kopf und Eingänge), `chatgpt-3213-ausnahmegerade-hankel.md` (§1 über Textsuche), `BinaryRestProfiles.lean` (die Aussagen), `erkundung/chatgpt-palomar-pappus-v3.md` (Kopf). Nicht gelesen: die Berichte zum Zweig 28/36 außer über die Lesenotiz, `chatgpt-3213-modulprofil-13-5-ausschluss.md` und seine Gegenlesung außer über die Lesenotiz, die Lean-Beweise.

**Offenlegung.** Die Begriffe Rahmen, Klasse und Datensatz sind Astras; Paare und Kernterme entsprechen Dots Fano-Berichten; die straffe Maschine und Satz C sind meine früheren Berichte. Neu sind hier Satz I, θ und die Farbhülle, die Paarbasis, der Kernsatz in der Form (K5) und die Analyse (A1)–(A6). Aus dem Projektgedächtnis war nichts eingeblendet. Ob die übernommenen Eingänge tragen, habe ich außer bei 2g ≤ d + e nicht untersucht.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.

**Gescheiterte Ansätze.** `versuche/V-M13-beweisarchitektur.md`.
