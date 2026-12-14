Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtrag: Gegenlesung und Rechenprobe zu `erkundung/n2n/chatgpt-rechteck-dreierkette.md`

Gegenstand ist der Beweisvorschlag (ChatGPT) für R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für alle m > n ≥ 5. Der Teil bis zur erzwungenen Gleichheit verläuft wie im Quadrat; diesen habe ich nach `erkundung/n2n/claude/nachtrag-allgemeiner-gemeinsamer-kern.md` nur auf seine Gültigkeit im Rechteck geprüft. Der Schwerpunkt liegt auf dem neuen Teil in §2 und §3.

**Lesestand.** `main` auf Commit `1836cb0`. Gelesen habe ich nur `CLAUDE.md`, den Gegenstand und Yang, arXiv:2609.14393v3, Lemma 6, Lemma 10 und Lemma 14 erneut. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, die Dateien `begleitchat-lesenotiz-*.md` und `erkundung/n2n/claude/lean-bauplan.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

**Kurzfassung.** Alle benannten Schritte tragen. Ich habe keinen Fehler und keine Lücke gefunden, die den Schluss bricht.
- **Neuer Teil:** Das Kettenlemma ist richtig und kommt ohne algebraischen Abschluss und ohne verschiedene Diagonaleinträge aus. (R) braucht weder Surjektivität von E noch μ_t ≠ 0. Der Schluss (14) gilt auch in Charakteristik 2.
- **Rechenprobe:** Sie bestätigt (1) bis (3) bei ⟨5,2,6⟩ und ⟨5,2,8⟩ in den Charakteristiken 0, 2 und 3, ebenso (S_y) und (R) bei injektivem, nicht surjektivem E mit Nullgewichten.
- **Kettenlemma:** In keinem synthetischen Test gab es ein Gegenbeispiel.

Eine Abweichung: Meine Verfahren erreichen die Hopcroft–Kerr-Zahlen 48 und 64 nicht, sondern haben 50 und 67 Produkte.

Bezeichnungen wie im Gegenstand: r = (n+2)m + n − 3, dim ker W = 2m + n − 3, dim Q = m + n − 3, s = dim N = m − n + 1.

---

## 1. Gegenlesung

### 1.1 Yangs Gl. (1), (SN) und Lemma 14 im Rechteck: gelten unverändert

- **Gl. (1).** Yang beweist Lemma 10 für ⟨n,2,m⟩ mit beliebigem m; gebraucht wird nur, dass D(e₀₀) invertierbar und f₀ injektiv ist. Mit dim Q = r − nm − m = m + n − 3 folgt (n−1)m + h ≤ l + (n−1)(m+n−3), also h − l ≤ (n−1)(n−3), unabhängig von m. Die Rechenprobe bestätigt außerdem rk Φ = (n−1)m + h, also Lemma 10 selbst.
- **(SN).** Das Trägerargument hängt nicht vom Format ab; die innere Zeile q lässt sich in K² wählen. Daraus folgen, wie im Gegenstand angegeben, die Injektivität von y ↦ Ψ(x,y) für x ≠ 0 sowie die Injektivität von a und b.
- **Lemma 14.** Es braucht nur dim J = m ≥ n − 1. Die eigene Kontrolle des Gegenstands stimmt: J ∩ Ψ(x,Y) hat höchstens die Dimension m − (n−1), also gilt dim(J + Ψ(x,Y)) ≥ m + n − 1.
- **(2) bis (5).** Diese Schritte hängen nicht von m ab und wurden im Quadrat-Nachtrag gegengelesen. Neu ist nur dim N = m − ρ = m − n + 1 in (5); das stimmt, weil F₁ auf U mit dim U = m definiert ist.

### 1.2 (S_y) und (7): trägt

**(6) und (S_y).** Für y ∈ N gilt Ψ(X,y) ⊆ J, denn F_i(y) = 0 für i ≥ 1. Damit ist E_y wohldefiniert, bilinear in (x,y), und E_y x₀ = y. Für y ≠ 0 ist E_y injektiv: aus E_y x = 0 folgt Ψ(x,y) = 0, also x = 0 nach (SN). Die Koordinatenform b(E_y x) = μ_y ⊙ a(x) mit μ_y = b(y)/a(x₀) stimmt. Der Gegenstand vermeidet zu Recht die Behauptung, μ_y habe vollen Träger.

**(7).** Es gilt (a(x)/a(x₀)) ⊙ b(y) = b(E_y x) ∈ ℬ. Die behauptete Gleichheit 𝒜⊙𝒩 = ℬ stimmt ebenfalls: Für ein w ∈ 𝒩, das auf den s − 1 gewählten Koordinaten verschwindet, ist 𝒜⊙w ein n-dimensionaler Raum im Kern der Projektion, und 𝒩 ⊆ 𝒜⊙𝒩 wird surjektiv abgebildet. Das ergibt eine Dimension von mindestens n + s − 1 = m. Für den Schluss wird die Gleichheit nicht gebraucht.

### 1.3 Verkürzung (9), einschließlich s = 2: trägt

Weil dim 𝒩 = s (b ist injektiv), gibt es s − 2 Koordinaten Z, auf denen die Einschränkung von 𝒩 surjektiv ist. Damit ist dim N' = s − (s−2) = 2 exakt. Wegen 𝒩 ⊆ ℬ ist die Projektion auch auf ℬ surjektiv, also dim ℬ' = m − (s−2) = n + 1.

Für s = 2, also m = n + 1, ist Z = ∅, N' = N und ℬ' = ℬ, und es gilt m = n + 1. Der Fall ist im allgemeinen Argument enthalten.

(10) gilt, weil die Elemente von 𝒜 ⊙ b(N') in ℬ liegen und auf Z verschwinden.

Eine Anmerkung zu den Bezeichnungen: (9) setzt dim N = m − n + 1 voraus, also genau die Gleichheit aus (5). Die Rechenprobe zeigt das Gegenstück. Bei Verfahren, die es tatsächlich gibt, ist dim N ≤ m − n, und dort ist dim ℬ' = m − dim N + 2 > n + 1. Der enge Paarraum entsteht also wirklich erst aus der Gleichheit; siehe 2.3.

### 1.4 Injektivität X → 𝒞 und (12): trägt

**Wahl von y₀.** Für t ∈ S_* ist y ↦ b(y)_t auf N' keine Nullform. Ein generisches y₀ über dem unendlichen Körper F trifft daher alle t ∈ S_*. Außerhalb von S_* verschwinden b(y₀) und b(y₁).

**Injektivität X → 𝒞.** Liegt x im Kern, dann ist a(x) = 0 auf S_*, und außerhalb von S_* ist b(y₀) = 0. Also ist Ψ(x, y₀) = 0, und (SN) liefert x = 0.

**(11).** Multipliziert man koordinatenweise mit b(y₀)|_{S_*}, gehen 𝒞 und M𝒞 in die Einschränkungen von b(E_{y₀}X) und b(E_{y₁}X) über. Beide liegen in ℬ'|_{S_*}, und dieser Raum hat höchstens die Dimension n + 1.

**(12).** Aus Mc = λc mit λ ∈ F folgt a(x) ⊙ b(y₁ − λy₀) = 0, auf S_* nach Voraussetzung und außerhalb trivial. Weil y₁ − λy₀ ≠ 0, liefert (SN) x = 0. Die Eigenwerte von M liegen in F, denn M ist diagonal über F.

### 1.5 Kettenlemma §3.3: trägt

- **Dimension von 𝒞₁:** Die Abbildung 𝒞 → (𝒞 + M𝒞)/𝒞, c ↦ Mc, hat ein Ziel der Dimension höchstens 1. Also ist dim 𝒞₁ ≥ n − 1.
- **Dimension von 𝒞₂:** Wegen M𝒞₁ ⊆ 𝒞 ist 𝒞₁ → 𝒞/𝒞₁ wohldefiniert, und das Ziel hat die Dimension n − dim 𝒞₁ ≤ 1. Also ist dim 𝒞₂ ≥ n − 2.
- **Die Kette liegt in 𝒞:** Aus c ∈ 𝒞₂ folgt Mc ∈ 𝒞₁, also M²c ∈ 𝒞.
- **Unabhängigkeit, Fall k = 1:** Dann ist c ein Eigenvektor, im Widerspruch zu (12).
- **Unabhängigkeit, Fall k = 2:** Dann ist span(c, Mc) ⊆ 𝒞 invariant unter M. Die Spektralprojektionen P_λ = ∏_{μ≠λ} (M − μ)/(λ − μ) über die verschiedenen Diagonalwerte sind Polynome in M über F und summieren sich zur Identität. Also liefert ein Vektor ungleich null einen Eigenvektor in span(c, Mc), wieder im Widerspruch zu (12).

Weder ein algebraischer Abschluss noch verschiedene Diagonaleinträge werden gebraucht; auch Nulleinträge von M sind zugelassen.

**(13)** ist die koordinatenweise Identität c_t · (M²c)_t = ((Mc)_t)², ausgedrückt über die Urbilder ξ₀, ξ₁, ξ₂. Diese sind unabhängig, weil X → 𝒞 ein Isomorphismus ist.

### 1.6 (R) bei nur injektivem E und Nullgewichten: trägt

Zur Herleitung: Abgeleitet wird (S_y) für konstante x ∈ Kⁿ. Mit (8) liefert der Term W(a(x') ⊙ ḃ(Ex)) den Wert −x'(Ex)ᵀ, denn (8) gilt für jedes Ex ∈ F^m. Der Term W(a(x') ⊙ b((∂E)x)) ist 0. Der Term W(a(x') ⊙ μ ⊙ ȧ(x)) = W(b(Ex') ⊙ ȧ(x)) ergibt x(Ex')ᵀ.

Was die Herleitung nicht braucht:
- **Invertierbarkeit von E:** wird an keiner Stelle benutzt.
- **Nullgewichte:** Ist μ_t = 0 als Element von F, dann ist auch ∂μ_t = 0. Der Gegenstand sagt das richtig.
- **Abhängigkeit der eingesetzten Vektoren von z:** Die Fortsetzung auf beliebige x, x' ∈ Fⁿ folgt aus der F-Bilinearität beider Seiten. Deshalb darf man in (14) die ξ_i einsetzen, auch wenn sie von z abhängen.

Die Rechenprobe bestätigt das: (R) gilt exakt an Verfahren mit m > n, mit 10 bis 30 Nullgewichten und mit E vom Rang n < m.

### 1.7 Schluss (14), auch in Charakteristik 2: trägt

Auf S_* gilt (13), außerhalb ist μ_t = 0 in F. Also ist (∂μ) ⊙ q = 0. Zweimal (R) angewandt ergibt
−ξ₂(Eξ₀)ᵀ − ξ₀(Eξ₂)ᵀ + 2ξ₁(Eξ₁)ᵀ = 0.

Nun wählt man ℓ mit ℓ(ξ₀) = 1 und ℓ(ξ₁) = ℓ(ξ₂) = 0. Linksmultiplikation mit ℓ gibt (Eξ₂)ᵀ = 0. Das widerspricht der Injektivität von E, denn ξ₂ ≠ 0. Der Term mit dem Faktor 2 fällt durch ℓ ohnehin weg. Es wird weder durch 2 geteilt noch eine Wurzel gezogen, und das Argument gilt in jeder Charakteristik.

### 1.8 Nebenpunkte

- **Die Bemerkung in §3.1** zur Quadrikenmethode für Einbettungen ist richtig: Die aktiven A_t spannen X*, weil b E = diag(μ) a gilt und b E injektiv ist. Für den Schluss wird sie nicht gebraucht.
- **Die Tabelle in §4** stimmt in allen Einträgen:
  - ⟨5,2,6⟩: r = 44, dim ker W = 14, dim Q = 8, s = 2;
  - ⟨5,2,8⟩: r = 58, dim ker W = 18, dim Q = 10, s = 4;
  - in beiden Fällen dim ℬ' = 6 und Mindestdimensionen 4 und 3 für 𝒞₁ und 𝒞₂;
  - die Zählvergleiche 15 > 14, 15 ≤ 16 und 15 ≤ 18.
- **Abhängigkeit von Yang:** wie im Quadrat. Gebraucht werden Lemma 6 und Korollar 7 sowie Lemma 10 mit Gl. (1). Satz 2 lässt sich mit derselben Kette ersetzen, weil die Obergrenze in (1) für kürzere Längen echt kleiner wird.

---

## 2. Rechenprobe

Die Skripte liegen in `nachtrag-rechteck/`; sie benutzen `../nachtrag-allgemein/felder.py`. Gerechnet wird exakt, in Python 3 ohne Zusatzpakete. Jeder Lauf dauerte höchstens einige Minuten.

### 2.1 Verfahren (`verfahren_rechteck.py`)

Meine Konstruktion lässt sich auf Rechtecke erweitern. Jeder der m Y-Blöcke i bekommt eine D-Kante zum W-Block i mod n. Dann deckt man je zwei Kreuzscheiben mit dem Drei-Produkt-Baustein ab, und jede übrige Scheibe kostet zwei Produkte. Die Zerlegungsidentität ist exakt verifiziert über ℚ, GF(1000003), GF(2³¹) und GF(3¹³):

| Format | Produkte | Hopcroft–Kerr |
|---|---:|---:|
| ⟨5,2,5⟩ | 40 | 40 |
| ⟨5,2,6⟩ | 50 | 48 |
| ⟨5,2,8⟩ | 67 | 64 |
| ⟨5,2,10⟩ | 80 | 80 |

Bei m = 2n geht die Paarung auf, und die Konstruktion erreicht die Hopcroft–Kerr-Zahl. Bei ⟨5,2,6⟩ und ⟨5,2,8⟩ erreiche ich sie nicht; nach Verfahren mit 48 und 64 Produkten habe ich nicht gesucht. Für die Ungleichungen (1) bis (3) genügt jedes Verfahren.

### 2.2 Ungleichungen (1) bis (3) am Zufallspunkt (`rechenprobe_rechteck.py`, `lauf_rechteck.py`)

Je Körper gab es zwei Läufe, über ℚ, GF(1000003), GF(2³¹) und GF(3¹³). Alle Läufe eines Formats lieferten dieselben Zahlen:

| Format | r | dim ker W | dim Q | l | h | ρ | δ | dim H(Γ) | rk L̄ | rk H̄ | rk Φ | dim N |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ⟨5,2,6⟩ | 50 | 20 | 14 | 14 | 26 | 5 | 0 | 15 | 9 | 11 | 50 | 1 |
| ⟨5,2,8⟩ | 67 | 27 | 19 | 19 | 37 | 7 | 0 | 21 | 12 | 16 | 69 | 1 |

In allen Läufen gelten (wahr):
- **(1):** (n−1)m + h ≤ l + (n−1)·dim Q. Bei ⟨5,2,6⟩ ist das 50 ≤ 70, bei ⟨5,2,8⟩ 69 ≤ 95.
- **(2):** dim H(Γ) = (n−2)ρ + δ, also 15 = 3·5 und 21 = 3·7.
- **(3):** 2(h−l) ≥ 2(n−3)ρ + 2δ + (n−5)(l−ρ), also 24 ≥ 20 und 36 ≥ 28.
- **Lemma 10:** rk Φ = (n−1)m + h.
- **Lemma 14:** ρ ≥ n − 1.
- **Ränge modulo I:** rk L̄ = l − ρ, 2 rk H̄ ≥ (n−3)(l−ρ) und h ≥ dim H(Γ) + rk H̄.
- **(8):** gilt.
- **Gemeinsamer Kern:** dim N ≤ m − n, so wie es der Schluss für jedes existierende Verfahren verlangt.

**§2 und §3.1 an diesen Verfahren:** Es gilt dim N = 1. Für y ∈ N gilt (S_y) bis zur ersten Ordnung in z + ε. E_y hat den Rang n < m. Es gibt 10 beziehungsweise 27 Gewichte μ_t = 0, an allen ist ∂μ_t = 0, und (R) gilt exakt.

Rohdaten: `rechenprobe-rechteck-ausgabe.txt`. Zur Kontrolle enthält die Datei auch ⟨5,2,5⟩.

### 2.3 Verfahren mit zweidimensionalem gemeinsamem Kern (`lauf_kern2.py`)

Um die Verkürzung aus §3.2 an echten Verfahren durchzuspielen, habe ich Verfahren mit dim N = 2 gebaut: zwei Konstruktionen spaltenweise nebeneinander und die Konstruktion für ⟨5,2,10⟩. Gerechnet wurde über ℚ und GF(2³¹):

| Verfahren | r | dim N | dim N' | dim ℬ' | dim 𝒞 | dim(𝒞 + M𝒞) | (12) | (S_y), (R) |
|---|---:|---:|---:|---:|---:|---:|---|---|
| ⟨5,2,5⟩ ⊕ ⟨5,2,5⟩ | 80 | 2 | 2 | 10 | 5 | 10 | gilt | gelten |
| ⟨5,2,5⟩ ⊕ ⟨5,2,6⟩ | 90 | 2 | 2 | 11 | 5 | 10 | gilt | gelten, 10 Nullgewichte |
| Konstruktion ⟨5,2,10⟩ | 80 | 2 | 2 | 10 | 5 | 10 | gilt | gelten |

(12) gilt hier wie vorhergesagt. Der enge Paarraum (11) entsteht nicht, denn dim(𝒞 + M𝒞) = 10 > n + 1 = 6. Das passt dazu, dass diese Verfahren existieren: Für (11) bräuchte man dim N ≥ m − n + 1 = 6. Außerdem enthält `rechenprobe-kern2-ausgabe.txt` die Konstruktion für ⟨5,2,5⟩ mit naiv ergänzten Spalten (r = 50 und 70, dim N = 1).

### 2.4 Synthetische Tests des Kettenlemmas (`kettenlemma.py`)

Geprüft wird stets dreierlei:
- (11) ⇒ dim 𝒞₁ ≥ n − 1 und dim 𝒞₂ ≥ n − 2;
- (11) und (12) ⇒ für jedes c ≠ 0 in 𝒞₂ liegen c, Mc, M²c in 𝒞 und sind unabhängig;
- M darf wiederholte Einträge und Nulleinträge haben.

**(a) Vollständige Aufzählung über GF(2) und GF(3).** Durchlaufen wurden alle n-dimensionalen Unterräume 𝒞 ⊆ GF(q)^N und alle diagonalen M bis auf gemeinsame Permutation der Koordinaten; in 𝒞₂ wurde jedes c geprüft.

| Körper | n | N | Fälle | davon mit (11) | mit (11) und (12) | Fehlschläge |
|---|---:|---:|---:|---:|---:|---:|
| GF(2) | 3 | 4 | 75 | 75 | 0 | 0 |
| GF(2) | 3 | 5 | 930 | 846 | 0 | 0 |
| GF(2) | 3 | 6 | 9765 | 7749 | 0 | 0 |
| GF(2) | 4 | 5 | 186 | 186 | 0 | 0 |
| GF(2) | 4 | 6 | 4557 | 3843 | 0 | 0 |
| GF(3) | 3 | 4 | 600 | 600 | 0 | 0 |
| GF(3) | 3 | 5 | 25410 | 17346 | 0 | 0 |
| GF(3) | 4 | 5 | 2541 | 2541 | 0 | 0 |

Über GF(2) und GF(3) treten (11) und (12) nie zusammen auf. Das passt zum Lemma:
- Über GF(2) gilt M² = M, also kann es keine unabhängige Dreierkette geben.
- Über GF(3) gilt M³ = M. Eine Dreierkette spannt dann einen M-invarianten Raum auf, und der enthält einen Eigenvektor.

Die Kettenaussage ist über diesen Primkörpern deshalb leer erfüllt. Die Dimensionsaussagen werden dagegen in jedem Fall mit (11) echt geprüft, und sie gelten immer. Im Beweis selbst ist M über dem unendlichen Körper F = K(z) definiert, auch wenn K = GF(2) oder GF(3) ist. Die echten Tests der Kettenaussage in Charakteristik 2 und 3 laufen deshalb über GF(2³¹) und GF(3¹³), siehe (b).

**(b) Zufallsinstanzen.** Es gab zwei Erzeuger: Krylov-Räume ⟨c, Mc, …, M^{n−1}c⟩ und n-dimensionale Teilräume von {c ∈ V : Mc ∈ V} für ein zufälliges V der Dimension n + 1. Getestet wurde über GF(1000003), GF(2³¹), GF(3¹³), GF(7), GF(2) und GF(3), jeweils mit (n, N) ∈ {(3,5), (5,7), (5,12), (6,10)} und bis zu 200 Instanzen.
- Fälle mit (11) und (12) zusammen: 1623 von 1800 über GF(1000003), GF(2³¹) und GF(3¹³) zusammen (545, 534 und 544), 91 von 381 über GF(7), keine von 186 über GF(2) und GF(3).
- Fehlschläge der Dimensions- oder der Kettenaussage: keine.

Rohdaten: `kettenlemma-ausgabe.txt`.

### 2.5 Grenzen der Probe

- Ein Verfahren der Länge (n+2)m + n − 3 gibt es nicht als Testobjekt. Den Gleichheitsfall und den engen Paarraum aus §3.2 kann die Probe deshalb nur synthetisch prüfen; siehe 2.4.
- Die Zufallspunkte sind Körperelemente, nicht transzendent.
- Meine Verfahren für ⟨5,2,6⟩ und ⟨5,2,8⟩ sind nicht optimal.

---

## Gesamturteil

| Schritt | Urteil |
|---|---|
| Gl. (1), (SN) und Lemma 14 im Rechteck | gelten unverändert |
| (S_y) und (7) | trägt (Gleichheit in (7) stimmt, wird aber nicht gebraucht) |
| Verkürzung (9), auch s = 2 | trägt |
| Injektivität X → 𝒞, (11) und (12) | trägt |
| Kettenlemma §3.3 | trägt (ohne algebraischen Abschluss und ohne verschiedene Diagonaleinträge) |
| (R) bei injektivem E mit Nullgewichten | trägt |
| Schluss (14), auch in Charakteristik 2 | trägt |

Ich habe weder einen Fehler noch eine Lücke gefunden. Nach meiner Gegenlesung trägt der Schluss auf R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für m > n ≥ 5 unter denselben Voraussetzungen wie im Quadrat, nämlich dass Yangs Lemma 6, Korollar 7 und Lemma 10 tragen. Zusammen mit dem Quadrat-Fall gälte die Schranke für alle m ≥ n ≥ 5. Den Status setze ich nicht.

## Dateien in `nachtrag-rechteck/`

| Datei | Inhalt |
|---|---|
| `verfahren_rechteck.py` | Konstruktion für ⟨n,2,m⟩ mit n ≤ m, Zerlegungsprüfung |
| `rechenprobe_rechteck.py` | Invarianten, (1) bis (3), Lemma 10 und 14, (8); bei N ≠ 0 (S_y) und (R); bei dim N ≥ 2 die Verkürzung mit (11) und (12) |
| `lauf_rechteck.py` | Läufe für ⟨5,2,6⟩, ⟨5,2,8⟩ und ⟨5,2,5⟩ |
| `lauf_kern2.py` | Verfahren mit dim N = 2 |
| `kettenlemma.py` | vollständige und zufällige Tests des Kettenlemmas |
| `*-ausgabe.txt` | Rohausgaben |

Aufruf aus `nachtrag-rechteck/`: `python3 lauf_rechteck.py`, `python3 lauf_kern2.py`, `python3 kettenlemma.py`.
