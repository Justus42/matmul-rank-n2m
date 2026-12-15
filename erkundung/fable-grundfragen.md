Außerhalb der Stufen, ungeprüft, kein Status.

# Grundfragen zu n2m: Kernbuchführung, Rückkehrketten und ein Polynommodell

Bericht von Claude Code zum Auftrag `erkundung/auftrag-fable-grundfragen.md`. Alles hier ist ungeprüft. Die Marken „hergeleitet“, „übernommen“, „vermutet“ und „offen“ sagen, woher eine Aussage kommt, nicht, dass sie stimmt. Die Fragen A und C sind ausführlich bearbeitet, Frage B nur so weit, wie die Buchführung aus §2 reicht.

## Kernaussagen

1. **hergeleitet (bei n = 3 eine Umschreibung von Zeilen, die das Projekt schon hat, siehe §2.2)** — Bei n = 3 kostet jedes unter 5m gesparte Produkt genau drei Dimensionen des gemeinsamen Kerns: s = 3σ + λ + υ mit σ = 5m − r und zwei Schlupfgrößen λ, υ ≥ 0. In allen zehn gerechneten Verfahren unter 5m ist λ = υ = 0, s = 3σ, die Rückkehr ist frei (X ⊗ D → Y injektiv, also 9 Spalten je gespartem Produkt) und es gibt keine Rückkehrketten (D₁ = 0). Eine lokale Einsparung lässt sich so oft wiederholen, wie ihr Kern samt Rückkehrbild Platz in den m Spalten findet. Daraus ergeben sich zwei Schwellen der oberen Seite: freie Rückkehr nur bis hinunter zu 44/9, kettenfrei nur bis hinunter zu 39/8 (§2.4).
2. **hergeleitet** — Bei ⟨4,2,m⟩ und Länge 6m + e kippt zuerst die Rückkehrspann-Schranke: Unten steht weiter die Konstante dim U_* ≥ 5, oben ein Budget, das mit e wächst (dim U_* ≤ 4,5e im Zweig δ = 0, allgemein ≤ 18e). Ein Aufpreis εm folgt, sobald eine Richtung x mit rk G_x ≥ η·s existiert („Rückkehrwachstum“, §3.2). Über F_q liefert das annihilierende Produkt genau das, mit η = 1/(q² + q − 1).
3. **hergeleitet (Charakteristik 0 oder größer als der jeweilige Grad)** — Aus den Brent-Gleichungen folgt eine Abschlussbedingung in jedem Grad, nicht nur für Quadriken: Für 0 ≠ y ∈ Dⱼ ist Symʲ⁺¹X → Y injektiv (§3.3). Rückkehrketten haben deshalb höchstens Länge J₀ ≈ ((n−1)!·m)^(1/(n−1)). Im Stratum δ = 0 genügt eine Richtung, um die ganze Kette zu kontrollieren, und es folgt für n = 4 die Schranke e ≥ 2m/(18J₀ + 7), also e ≳ m^(2/3)/16,4, über jedem solchen Körper (§3.4). Genügen zwei Richtungen, bleibt e ≳ m^(1/3)/30; braucht man drei, bleibt nur eine Konstante (§3.5).
4. **hergeleitet, mit Rechnung nachvollzogen** — Das abgeschnittene Polynommodell (a(X) = Polynome vom Grad ≤ 1, b(Y) = Polynome vom Grad ≤ D in n − 1 Variablen) erfüllt nach meiner Lesung alle Eingänge von Beweisfassung, Moonshot n = 4 und Produktvariante, soweit sie Aussagen über die erste Familie a ⊙ b sind, dazu den höheren Abschluss aus Aussage 3, und zwar bei δ = 0 mit e ≈ 0,55·m^(2/3) für n = 4. Der Exponent 2/3 aus Aussage 3 ist für diese Werkzeuge also scharf, und ein Aufpreis εm über jedem Körper ist aus ihnen allein nicht zu gewinnen (§3.6). Das einvariable statische Modell aus `chatgpt-n6-steigung-kernstabilitaet.md` §5 verletzt dagegen schon den kubischen Abschluss.
5. **offen, mit einer Beobachtung** — Die fehlende Bedingung ist eine Schranke für λ = dim ker W − dim(a(X) ⊙ b(Y)), also dafür, wie weit die generische Produktabbildung X ⊗ Y → ker W von der Surjektivität entfernt ist, oder, ebenso brauchbar, das Rückkehrwachstum aus Aussage 2. In allen 15 gerechneten Verfahren ist λ = 0. Für n ≥ 5 gilt e ≥ (n−3)(m − λ)/(n² − 3n + 4); ein proportionaler Aufpreis scheitert dort nur, wenn λ fast m ist. Ob eine solche Schranke aus den Brent-Gleichungen folgt, weiß ich nicht. Sie kann nur aus der zweiten Familie (ȧ, ḃ, W) kommen (§3.7).

## 0. Lesestand, Gelesenes, Rahmen

**Lesestand.** Die Auftragsdatei kam mit dem Commit `bd2dea086a75f1408170295861b3739005421783`; der erste Commit auf `main`, der sie enthält, ist der Merge `6a8abd48d021c642a9294d9799e42a5a4784fcdb` (PR #1186). Gearbeitet habe ich auf `main` bei `0a97d5c` (Merge von PR #1187, enthält die Gegenlesung).

**Gelesen.** `CLAUDE.md`; `erkundung/LANDKARTE.md` (ganz); `erkundung/auftrag-fable-grundfragen.md`; `erkundung/fable-musteranalyse.md` (ganz); `erkundung/gemini-app-rueckmeldung-projektstand.md` (ganz); `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` (ganz); `erkundung/n2n/begleitchat-lesenotiz-moonshots.md` (Z. 1–60); `erkundung/n2n/chatgpt-moonshot-525.md` (§§6–7); `erkundung/n2n/chatgpt-produktvariante.md` (ganz); `erkundung/n2n/gegenlesung-n4-alle-m.md` (meine Gegenlesung, ganz); `erkundung/n2n/chatgpt-n4-beweisfassung.md` (§§2, 3, 4.1, 4.3, 4.4, 5.4, 6); `erkundung/n2n/chatgpt-spektralprinzip-n3.md` (§§0–2.1); `erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md` (§5 ab (16), dazu die Trefferzeilen zu „universell“ in §§0 und 6); `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (Z. 1–40, also §0 und Tabelle 1.1); `erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md` (nur Z. 88–99 und 126); `erkundung/k35-test/bericht.md` (Kopf); `erkundung/chatgpt-n4-dreierkette-reichweite.md` (§0); `erkundung/steigung-fuenf/pappus/chatgpt-whiteley-geradenkomponenten.md` (§0 und (GKS)); `erkundung/steigung-fuenf/pruefung-claudecode-hesse-pruefstein.md` (nur Trefferzeilen); `erkundung/katalog-export/bericht.md` (Z. 1–80); `behauptungen/B-043.md`; `versuche/README.md` und die Köpfe aller `versuche/V-*.md`, davon `V-S2-16-f-daten-58.md` ganz. Die lange Linie zur unteren Steigung bei n = 3 (`steigung-150-31/`, `steigung-fuenf/`) habe ich darüber hinaus nicht gelesen. Die Literatur zu Räumen beschränkten Rangs habe ich nicht gelesen.

**Rahmen.** Zwei Rechenblöcke von vier, zusammen unter einer Minute Rechenzeit (§7). Kein Lean, keine Fallanalysen zu ⟨3,2,m⟩ bei m = 10 bis 12 oder zu ⟨5,2,5⟩, keine Fremdmodelle, keine Subagenten. Nichtfunde stehen als Nichtfunde da.

## 1. Kurzantwort auf die Leitfrage

Eine lokale Einsparung ist in der generischen Scheibe ein Stück gemeinsamer Kern D: rechte Vektoren y, für die jedes Produkt a(x) ⊙ b(y) wieder von der Form u ⊙ b(y′) ist, mit y′ = E_y x. Der Kern braucht Platz in Y, und zwar zweimal: für sich selbst und für sein Rückkehrbild Σ_y E_y(X). Wiederholbar ist eine Einsparung, solange jede Kopie ihren Kern und ihr Rückkehrbild unterbringt. Die Größe, die das misst, ist die Multiplikationsabbildung

μ_D : X ⊗ D → Y, x ⊗ y ↦ E_y x,

genauer ihr Rang s + p_* (p_* = dim U_*) und ihre Syzygien. Die bekannten Verfahren unter 5m haben μ_D injektiv („freie Rückkehr“). Die untere Seite erzwingt bei kleiner Länge einen großen Kern und braucht dann eine untere Schranke für den Rang von μ_D. Bekannt ist nur eine konstante Schranke (zwei Kernvektoren haben höchstens eine gemeinsame Rückkehrrichtung, daher p_* ≥ 5 bei n = 4), und deshalb ist der Aufpreis konstant. Er wächst mit m, sobald man die Syzygien von μ_D kontrolliert. Das gelingt in dieser Arbeit im Stratum δ = 0 bis zur Ordnung m^(2/3) (n = 4); weiter kommt man mit den Werkzeugen der ersten Familie nicht, weil ein Polynommodell mit lauter Koszul-Syzygien alle diese Werkzeuge erfüllt.

Die Erklärung hängt nicht an einzelnen Rangzahlen. Sie sagt, welche Struktur ein besseres Verfahren zeigen muss (§4) und welche Aussage eine bessere untere Schranke braucht (§3.7).

## 2. Die Buchführung des gemeinsamen Kerns

### 2.1 Bezeichnungen

Wie in der Beweisfassung §2, für allgemeines n: F = K(z), X = Fⁿ, Y = Fᵐ, a(x)_t = α_t(xp), b(y)_t = β_t(vyᵀ), u = a(x₀) ohne Nullkoordinaten, J = u ⊙ b(Y), Q = ker W/J, F_x(y) = [a(x) ⊙ b(y)]. Länge r = (n+2)m + e, also dim Q = m + e; e darf negativ sein. ρ = max rk F_x, l = rk L, h = rk H, D = ⋂ ker F_x, s = dim D, U = Y/D, k = dim U, N = ker F_{x₁} für generisches maximalrangiges x₁, κ = dim N/D, δ wie dort. Für y ∈ D ist E_y die Rückkehrabbildung, G_x : D → U, G_x(y) = π(E_y x), U_* = Σ_x G_x(D), p_* = dim U_*.

Neu sind nur Namen:

- λ = m + e − l ≥ 0 (Schlupf von l gegen dim Q),
- υ = (n−1)e − (h − l) ≥ 0 (Schlupf in Yangs Gleichung (1)),
- τ = 3ρ − l bei n = 4 (in der Produktvariante heißt diese Zahl t; ich schreibe τ, weil t in der Beweisfassung etwas anderes ist),
- die Rückkehrkette D₀ = D, Dⱼ₊₁ = {y ∈ Dⱼ : E_y(X) ⊆ Dⱼ}, mit Schichten cⱼ = dim Dⱼ₋₁/Dⱼ. D₁ ist der Raum D₀ der Beweisfassung §3.5 und der Raum S aus `chatgpt-spektralprinzip-n3.md`.

### 2.2 Bei n = 3: drei Kerndimensionen je gespartem Produkt

**übernommen** (`chatgpt-spektralprinzip-n3.md` §1): Bei n = 3 ist H(y) = (−F₂y, F₁y), also h = m − s, und Yangs Lemma 10 gibt h − l ≤ 2e.

**hergeleitet.** Setze σ = 5m − r = −e. Dann

s = m − h = m − l − 2e + υ = (λ − e) − 2e + υ, also **s = 3σ + λ + υ.** (B1)

**übernommen** (ebenda, Gleichung (3), Yangs Lemma 12): dim D₁ ≥ s − (2h − l). Eingesetzt:

dim D₁ ≥ 8σ + 2λ + 3υ − m. (B2)

Beide Zeilen sind nicht neu. Mit x = 5r − 24m = m − 5σ sind sie die Zeilen (DIM3) und (DIM2) aus `chatgpt-grenzanalyse-steigung.md` §1.1 (dort n = dim H ist mein s, s = dim W mein dim D₁, und g + d + e ist mein λ + υ; die Zuordnung der Summanden einzeln habe ich nicht abgeglichen). Neu ist nur die Lesart in σ: Der Kern wird in Einheiten von drei je gespartem Produkt bezahlt, und alles darüber ist Schlupf.

### 2.3 Was die Verfahren zeigen

Rechnung mit `kernel_ledger.py` (§7), 15 Zerlegungen, je zwei Zufallsstartwerte mit gleichem Ergebnis:

| Datei | n, m, r | σ | ρ, l, h | δ | λ, υ | s | p_* | rk G_x | dim D₁ | Paar |
|---|---|---|---|---|---|---|---|---|---|---|
| 3x2x5-r25-hk71 | 3, 5, 25 | 0 | 4, 5, 4 | 0 | 0, 1 | 1 | 2 | 1 | 0 | – |
| 3x2x6-r30-hk71 | 3, 6, 30 | 0 | 6, 6, 6 | 0 | 0, 0 | 0 | 0 | – | – | – |
| 3x2x7-r35-hk71 | 3, 7, 35 | 0 | 6, 7, 6 | 0 | 0, 1 | 1 | 2 | 1 | 0 | – |
| 3x2x8-r40-hk71 | 3, 8, 40 | 0 | 7, 8, 7 | 0 | 0, 1 | 1 | 2 | 1 | 0 | – |
| 4x2x4-r26-s001 | 4, 4, 26 | – | 4, 6, 11 | 0 | 0, 1 | 0 | 0 | – | – | – |
| 3x2x13-r64 (drei Dateien) | 3, 13, 64 | 1 | 10, 12, 10 | 0 | 0, 0 | 3 | 6 | 3 | 0 | 6 |
| 3x2x14-r69-q-m7 | 3, 14, 69 | 1 | 11, 13, 11 | 0 | 0, 0 | 3 | 6 | 3 | 0 | 6 |
| 3x2x15-r74-q | 3, 15, 74 | 1 | 12, 14, 12 | 0 | 0, 0 | 3 | 6 | 3 | 0 | 6 |
| 3x2x16-r79-q | 3, 16, 79 | 1 | 13, 15, 13 | 0 | 0, 0 | 3 | 6 | 3 | 0 | 6 |
| 3x2x25-r123-q-f27 | 3, 25, 123 | 2 | 19, 23, 19 | 0 | 0, 0 | 6 | 12 | 6 | 0 | 6 |
| 3x2x27-r133 (zwei Dateien) | 3, 27, 133 | 2 | 21, 25, 21 | 0 | 0, 0 | 6 | 12 | 6 | 0 | 6 |
| 3x2x99-r486-q-f108 | 3, 99, 486 | 9 | 72, 90, 72 | 0 | 0, 0 | 27 | 54 | 27 | 0 | 6 |

„Paar“ ist dim(E_y(X) + E_y′(X)) für die getesteten Paare in D (Minimum gleich Maximum). In allen Dateien sind die r Formen α_t ⊗ β_t linear unabhängig. Für zufällige Teilräume D′ ⊆ D der Dimension j ist dim Σ_{y∈D′} E_y(X) = 3j, bis j = 6 gerechnet.

Befund an diesen Daten (kein Satz):

- Unter 5m gilt überall λ = υ = 0 und s = 3σ genau. Kein Verfahren trägt Kern, den es nicht in Einsparung umsetzt.
- Die Rückkehr ist frei: p_* = 2s, μ_D ist injektiv, D ⊕ U_* belegt 9σ Spalten.
- Es gibt keine Ketten: D₁ = 0, rk G_x = s für jede getestete Richtung.
- Überall ist δ = 0 und λ = 0, auch bei 4x2x4 und bei Hopcroft–Kerr.

F40 (m = 37) liegt nur über GF(11) und GF(3) vor und ist nicht gerechnet.

### 2.4 Drei Schwellen bei n = 3

**hergeleitet** aus (B1), (B2) und s + p_* ≤ m. Schreibe γ = p_*/s ≤ 2.

| Bedingung | Folge | Steigung | d̄ in der Graph-Buchführung |
|---|---|---|---|
| nur s + p_* ≤ m | σ ≤ m/(3(1 + γ)) | ≥ 5 − 1/(3(1 + γ)) | |
| freie Rückkehr (γ = 2) | 9σ ≤ m | ≥ 44/9 | d̄ ≤ 5 |
| keine Ketten (D₁ = 0) | 8σ + 2λ + 3υ ≤ m | ≥ 39/8 | d̄ ≤ 6 |
| bekannte Verfahren | σ = m/11 | 54/11 | d̄ = 3 |
| untere Schranke B-043 (Status laut Landkarte: geprüft) | σ ≤ 5m/34 | 165/34 | d̄ ≤ 7,2 |

Die letzte Spalte benutzt m = σ(14 − d̄) aus `fable-musteranalyse.md` §1.2. In dieser Sprache hat die Zahl 14 − d̄ eine Bedeutung: Spalten je gespartem Produkt. Davon sind 3 Kern und, bei freier Rückkehr, 6 Rückkehrbild; es bleiben 5 − d̄ Spalten außerhalb von D ⊕ U_*. Kontrolle an den Daten: F108 hat 99 − 81 = 18 = 9·2, F27 hat 25 − 18 = 7 = 2·3,5, m = 16 hat 16 − 9 = 7.

Die Zeile „keine Ketten“ ist als bedingte Route schon bekannt (Landkarte 1.1, 39/8). Die Zeile „freie Rückkehr“ habe ich im Projekt nicht gefunden; sie ist eine einfache Folge. Zusammen sagen sie: Zwischen 54/11 und 44/9 kann ein Verfahren so aussehen wie die bekannten. Zwischen 44/9 und 39/8 müssen sich Rückkehrbilder überlappen. Unter 39/8 muss ein Teil des Kerns in den Kern zurückkehren.

### 2.5 n = 4 und n ≥ 5

**hergeleitet** aus den Definitionen und aus (11), (12), κ ≤ τ der Produktvariante (dort körperunabhängig): Bei n = 4 gilt genau

3s = 2m + λ − e − τ − 3κ, und daher 3s ≥ 2m + λ − 13e. (B3a)

Ein Kern ist also erst unterhalb von e = 2m/13 erzwungen, das heißt unter der Steigung 6 + 2/13. Bei n ≥ 5 ist s ≥ m − (n−1)ρ ≥ m − (n−1)²e/(n−3); die Schwelle liegt bei e = (n−3)m/(n−1)². Bei n = 3 fällt die Schwelle genau auf 5m. Das erklärt, warum die Kernstruktur bei n = 3 an den bekannten Verfahren sichtbar ist und bei 4x2x4 (e = m/2, s = 0) nicht.

## 3. Untere Seite

### 3.1 Länge 6m + e: welche Ungleichung kippt zuerst

**hergeleitet**, durch Einsetzen von e in den gleichmäßigen Beweisvorschlag (`chatgpt-moonshot-n4-alle-m.md` §§2–3):

- Yangs Gleichung wird h ≤ l + 3e, also (Qlo) q ≥ ρ + δ + t − 3e. Lemma 1 (2q ≤ 3t + k − p_*) bleibt wörtlich. Zusammen: t ≥ 2ρ + 2δ − k + p_* − 6e.
- Zweig δ = 0 (k = ρ): Für jede maximalrangige Richtung x ist dim M_x ≤ 6e − p_*, also rk G_x ≤ 6e − p_*, und mit drei solchen Richtungen p_* ≤ 3(6e − p_*), das heißt **p_* ≤ 4,5e**. (B3b)
- Allgemein gibt (14) der Produktvariante rk G_x ≤ τ + κ ≤ 6e für jede Richtung x ∉ Fx₀ (das Argument dort benutzt von u nur die Unabhängigkeit modulo x₀), also **p_* ≤ 3(τ + κ) ≤ 18e**. (B3c)
- Die untere Schranke (P5), p_* ≥ 5 für s ≥ 2, hängt weder von e noch von m ab.

Bei e = 1 ist 5 > 4,5 (ganzzahlig gerechnet sogar p_* ≤ 3, wie im Moonshot). Bei e = 2 ist 5 ≤ 9. Es kippt also zuerst der Vergleich „Rückkehrspann gegen Budget“, und zwar schon beim zweiten zusätzlichen Produkt. Die Budgetseite ist in Ordnung (sie ist linear in e); schwach ist die Konstante 5. Sie stammt aus (I1) und (P7), also aus Paaren von Kernvektoren. Der Kern selbst ist dagegen groß: s ≥ (2m − 13e)/3 nach (B3a).

### 3.2 Was die Körpergröße leistet

**hergeleitet.** Nenne Rückkehrwachstum die Aussage

(RW_η) Es gibt eine Richtung x ∉ Fx₀ mit rk G_x ≥ η·s.

Aus (RW_η) folgt bei n = 4 mit rk G_x ≤ τ + κ ≤ 6e und (17) der Produktvariante: 2m ≤ e + 2(τ + κ) + 3s ≤ (13 + 18/η)e, also

**e ≥ 2ηm/(13η + 18).** (B10)

Bei n ≥ 5 folgt aus (RW_η) mit rk G_x ≤ k = m − s und (5) der Produktvariante: e ≥ (n−3)ηm/((n−1)²(1 + η)).

**übernommen und umgelesen.** Die Produktvariante ist genau eine Herleitung von (RW_η) über F_q: Weil das Produkt der q² + q + 1 Operatoren T_u verschwindet, überlebt kein Kernvektor q² + q − 1 Rückkehrschritte, und jeder Schritt kostet höchstens rk G_u. Also s ≤ (q² + q − 1)·max rk G_u, das ist (RW_η) mit η = 1/(q² + q − 1); (B10) gibt dann 2/(18(q² + q) − 5) zurück, die Konstante der Produktvariante. Die Körpergröße begrenzt die Länge einer Rückkehrkette. Über einem unendlichen Körper muss etwas anderes die Kettenlänge begrenzen. §3.3 gibt einen solchen Ersatz, aber er wächst mit m.

### 3.3 Höherer Abschluss

Für y ∈ Dₖ₋₁ (k ≥ 1; für k = 0 jedes y ∈ Y) gibt es die symmetrische multilineare Abbildung εₖ : SymᵏX → Y mit

uᵏ ⊙ b(εₖ(x⁽¹⁾⋯x⁽ᵏ⁾)) = b(y) ⊙ a(x⁽¹⁾) ⊙ ⋯ ⊙ a(x⁽ᵏ⁾),

nämlich ε₀ = y, ε₁ = E_y und εₖ(x⁽¹⁾⋯x⁽ᵏ⁾) = εₖ₋₁ zu E_y x⁽¹⁾ ∈ Dₖ₋₂. Für p ∈ SymᵏX schreibe p(a) für den Vektor mit Koordinaten p(a_t). Mit ν = b(y) ⊘ uᵏ ist b(εₖ(p)) = ν ⊙ p(a).

**hergeleitet. Aussage (AS).** Sei 0 ≠ y ∈ Dₖ₋₁ und die Charakteristik 0 oder größer als k + 1. Dann ist c ↦ b(y) ⊙ c(a) auf Symᵏ⁺¹X injektiv. Ist y ∈ Dₖ, so ist εₖ₊₁ : Symᵏ⁺¹X → Y injektiv; insbesondere

**0 ≠ y ∈ Dⱼ ⟹ C(n + j, n − 1) ≤ m.** (B4)

Herleitung durch Induktion nach k; Annahme: εₖ ist injektiv (für k = 0 heißt das y ≠ 0). Leite b(εₖ(p)) = ν ⊙ p(a) nach z ab, für p mit konstanten Koeffizienten in der Standardbasis e₁, …, eₙ, mit denselben Konventionen wie in der Beweisfassung §3.1:

ḃ(εₖp) + b(∂εₖp) = ∂ν ⊙ p(a) + Σᵢ ν ⊙ ȧ(eᵢ) ⊙ (∂ᵢp)(a).

Multipliziere mit a(x″) und wende W an. Mit (8) der Beweisfassung und ν ⊙ (∂ᵢp)(a) ⊙ a(x″) = b(εₖ(x″∂ᵢp)) ergibt sich

W(∂ν ⊙ (x″p)(a)) = −x″ ⊗ εₖ(p) − Σᵢ eᵢ ⊗ εₖ(x″∂ᵢp).

Beide Seiten sind F-linear in p und x″. Für c = Σⱼ eⱼpⱼ ∈ Symᵏ⁺¹X folgt durch Summieren, wegen ∂ᵢc = pᵢ + Σⱼ eⱼ∂ᵢpⱼ,

**W(∂ν ⊙ c(a)) = −Σᵢ eᵢ ⊗ εₖ(∂ᵢc).** (R_k)

Für k = 1 ist das (R) der Beweisfassung. Ist nun ν ⊙ c(a) = 0, so ist in jeder Koordinate ν_t = 0 oder c(a_t) = 0, in beiden Fällen (∂ν_t)·c(a_t) = 0. Also verschwindet die linke Seite von (R_k), damit εₖ(∂ᵢc) = 0 für alle i, nach Induktionsannahme ∂ᵢc = 0 für alle i, und nach Euler (k+1)c = Σ eᵢ∂ᵢc = 0. Ist zusätzlich y ∈ Dₖ, so existiert εₖ₊₁ und b(εₖ₊₁(c)) = (ν ⊘ u) ⊙ c(a), also ist εₖ₊₁ injektiv. ∎

Bemerkungen:

- k = 0 ist (SN) über F (b(y) ⊙ a(x) = 0 erzwingt x ⊗ y = 0), k = 1 ist (QS). Der Schritt k = 0 leitet (SN) direkt aus (8) her; das wäre ein zweiter, kürzerer Weg zu (SN) und gehört in die Gegenlesung.
- In kleiner positiver Charakteristik bleibt der Fall, dass alle partiellen Ableitungen von c verschwinden. Für k = 1 und Charakteristik 2 schließt die Beweisfassung §3.2 ihn mit einem eigenen Argument. Für höhere Grade habe ich das nicht versucht.
- Bei n = 3 hat das Projekt eine Aussage dieser Art schon als Prosasatz K35 („unabhängige Monome bis Grad 4“, benutzt in `chatgpt-12-d1-vier-luecken.md`, Z. 88–99; Quelle dort `chatgpt-4-kette.md`, nicht gelesen). Ich habe K35 nicht mit (AS) abgeglichen. Für n ≥ 4 benutzen Beweisfassung, Moonshots und Produktvariante nur den Grad 2.
- (B4) begrenzt die Kettenlänge: D_J = 0 für J ≥ J₀(m) := min{J : C(n + J, n − 1) > m}, also J₀ ≈ ((n−1)!·m)^(1/(n−1)). Bei n = 4: J₀ = 2 für 10 ≤ m ≤ 19, J₀ = 3 für 20 ≤ m ≤ 34, J₀ = 4 für 35 ≤ m ≤ 55.

### 3.4 Bei δ = 0 genügt eine Richtung

Sei x eine Richtung mit ker F_x = D. Bei δ = 0 ist das jede maximalrangige Richtung (Moonshot §3, erster Schritt).

**hergeleitet. Lemma (Eine Richtung).**
(a) Für y ∈ D: E_x y ∈ D ⟹ E_x′ y ∈ D für alle x′. Also D₁ = ker G_x und c₁ = rk G_x.
(b) Für y ∈ Dⱼ: E_x y ∈ Dⱼ ⟹ y ∈ Dⱼ₊₁.
(c) E_x induziert eine injektive Abbildung Dⱼ/Dⱼ₊₁ → Dⱼ₋₁/Dⱼ. Also c₁ ≥ c₂ ≥ c₃ ≥ ….

Herleitung. (a) Nach (C) ist F_x(E_x′ y) = F_x′(E_x y) = 0, also E_x′ y ∈ ker F_x = D. (b) Induktion nach j, der Fall j = 0 ist (a). Sei y ∈ Dⱼ mit E_x y ∈ Dⱼ und x′ beliebig. Dann ist z = E_x′ y ∈ Dⱼ₋₁ und E_x z = E_x′(E_x y) ∈ Dⱼ₋₁ (Rückkehrabbildungen vertauschen, weil die Diagonaloperatoren vertauschen). Nach Induktionsannahme z ∈ Dⱼ. Das gilt für alle x′, also y ∈ Dⱼ₊₁. (c) folgt aus (b). ∎

**hergeleitet. Folgerung (Kettenschranke, n = 4, δ = 0, Charakteristik 0 oder größer als J₀ + 1).** Es ist s = Σⱼ cⱼ ≤ J₀·c₁ = J₀·rk G_x ≤ J₀·τ. Mit 3s = 2m + λ − e − τ (aus (B3a) bei κ = 0) und τ ≤ 6e:

2m ≤ e + (3J₀ + 1)τ ≤ (18J₀ + 7)e, also **e ≥ 2m/(18J₀ + 7).** (B6)

Asymptotisch ist das e ≳ m^(2/3)/(9·6^(1/3)) ≈ m^(2/3)/16,4. Mit rk G_x ≤ 6e − p_* ≤ 6e − 5 aus §3.1 wird daraus (18J₀ + 7)e ≥ 2m + 15J₀ für s ≥ 2. Bei e = 1 schließt das den Zweig δ = 0 für alle m ≥ 10 aus, auf anderem Weg als der Moonshot und nur in den genannten Charakteristiken. Bei e = 2 schließt es δ = 0 für 50 ≤ m ≤ 55 und für m ≥ 60 aus. Eine Rangschranke ist das nicht, weil die Zweige δ ≥ 1 offen bleiben.

Für n ≥ 5 gibt dieselbe Rechnung im Stratum δ = 0: m = s + ρ ≤ (J₀ + 1)ρ und (n−1)e ≥ (n−3)ρ, also e ≥ (n−3)m/((n−1)(J₀ + 1)), das ist die Ordnung m^(1−1/(n−1)).

Die Antwort auf „was müsste über ℂ die Körpergröße ersetzen“ ist damit zur Hälfte gegeben: Die Zahl q² + q − 1 der Rückkehrschritte wird durch J₀(m) ersetzt. Das kostet den Faktor m^(1/3) und funktioniert in dieser Form nur, wenn eine Richtung genügt.

### 3.5 Zwei Richtungen, drei Richtungen

**hergeleitet.** Gibt es zwei Richtungen x, x̃ mit ker F_x ∩ ker F_x̃ = D (nenne das κ₂ = 0), so gilt Lemma (b) mit „E_x y ∈ Dⱼ und E_x̃ y ∈ Dⱼ“ als Voraussetzung, mit derselben Herleitung. Dann bettet (E_x, E_x̃) die Schicht Dⱼ/Dⱼ₊₁ in (Dⱼ₋₁/Dⱼ)² ein, und wegen der Vertauschbarkeit in Hom(Symʲ⟨x, x̃⟩, D/D₁). Also cⱼ₊₁ ≤ (j + 1)c₁ und c₁ ≤ 2(τ + κ). Bei n = 4:

s ≤ (τ + κ)·J₀(J₀ + 1) ≤ 6e·J₀(J₀ + 1), und mit (B3a): **e ≥ 2m/(18J₀(J₀ + 1) + 13)** ≈ m^(1/3)/30. (B7)

Bei δ = 1 und κ = 1 ist κ₂ = 0 (nimm x₁ und eine generische zweite Richtung); bei δ = 1 und κ = 2 erfüllt kein generisches Paar die Bedingung. Bei n = 3 genügen immer zwei Richtungen.

Im allgemeinen Fall bei n = 4 braucht man drei Richtungen. Dann gibt dasselbe Argument cⱼ₊₁ ≤ C(j + 2, 2)·c₁, die Summe bis J₀ ist von der Ordnung J₀³·e, das ist m·e, und es folgt nichts. Die Zählung lautet bei n = 4 allgemein: Braucht man d Richtungen, um D auszuschneiden, wachsen die Schichten wie j^(d−1) und ihre Summe wie J₀^d, während m wie J₀³ wächst, und es bleibt e ≳ m^((3−d)/3). Bei d = 3 ist der Exponent null. **Das ist in dieser Buchführung der Grund, warum der Aufpreis im allgemeinen Fall konstant bleibt.**

**offen.** Eine gleichmäßige Schichtschranke cⱼ ≤ C·(τ + κ) für alle j würde (B6) bis auf die Konstante ohne Stratumsbedingung geben. Im Polynommodell fallen die cⱼ. Ich habe weder eine Herleitung noch ein Modell mit allen Abschlussbedingungen, in dem die Schichten wachsen.

### 3.6 Das abgeschnittene Polynommodell

**Definition.** Seien P₁, …, P_r Punkte in Fⁿ⁻¹, auf denen kein Polynom vom Grad ≤ D + 1 außer null verschwindet. Schreibe 𝒫_d für die Polynome vom Grad ≤ d in n − 1 Variablen und S_d für die Formen vom Grad d. Setze a(X) = Auswertungen von 𝒫₁ (u = 1), b(Y) = Auswertungen von 𝒫_D, 𝒦 ein beliebiger Raum der Dimension 2m + e, der die Auswertungen von 𝒫_{D+1} enthält, in der Rolle von ker W. Das Modell hat keine Ableitungsfamilien und kein W.

**hergeleitet; für die genannten Fälle nachgerechnet (§7).**

- m = dim 𝒫_D, D-Kern = 𝒫_{D−1}, Rückkehr = Multiplikation, Dⱼ = 𝒫_{D−1−j}, U_* = U.
- ρ = k = p_* = dim S_D, l = dim S_{D+1}, δ = 0, h = Rang der Koszul-Abbildung Λ²V ⊗ S_D → V ⊗ S_{D+1} (V = S₁).
- (SN), (C), (QS) und (AS) in jedem Grad gelten, weil alle vorkommenden Produkte Grad ≤ D + 1 haben und Polynommultiplikation injektiv ist. (I1) und (P7) gelten mit Gleichheit für geeignete Paare, (S_t) bei n = 4 mit Gleichheit, (B2) bei n = 3 mit Gleichheit.
- Zu erfüllen bleiben nur die beiden Zählbedingungen h ≤ l + (n−1)e und l ≤ m + e. Bei n = 4 ist h − l = D(D + 3)/2, also e_min = ⌈D(D + 3)/6⌉ für D ≥ 2.

| n | D | m | s | ρ = p_* | l | h | rk G_x | Kette dim D₁, D₂, … | e_min | λ bei e_min |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 2 | 10 | 4 | 6 | 10 | 15 | 3 | 1, 0 | 2 | 2 |
| 4 | 3 | 20 | 10 | 10 | 15 | 24 | 6 | 4, 1, 0 | 3 | 8 |
| 4 | 4 | 35 | 20 | 15 | 21 | 35 | 10 | 10, 4, 1, 0 | 5 | 19 |
| 4 | 5 | 56 | 35 | 21 | 28 | 48 | 15 | 20, 10, 4, 1, 0 | 7 | 35 |
| 4 | 6 | 84 | 56 | 28 | 36 | 63 | 21 | 35, 20, 10, 4, 1, 0 | 9 | 57 |
| 3 | 5 | 21 | 15 | 6 | 7 | 6 | 5 | 10, 6, 3, 1, 0 | 0 | 14 |
| 5 | 3 | 35 | 15 | 20 | 35 | 84 | 10 | 5, 1, 0 | 13 | 13 |

Asymptotisch bei n = 4: m ≈ D³/6, e_min ≈ D²/6 ≈ 0,55·m^(2/3), max rk G_x/s ≈ 3/D → 0. Bei n = 3 liegt das Modell bei e = 0, also genau bei 5m, mit großem λ: viel Kern, keine Einsparung.

**hergeleitet (nach meiner Lesung der Eingänge).** Beweisfassung, Moonshot n = 4 und Produktvariante benutzen von einer Zerlegung: (SN), die Zählung dim Q = m + e, Yangs Gleichung (1), (QS), und danach nur lineare Algebra der Familie F_x und der Rückkehrabbildungen ((C), (S_t), (I1), (P7), (P_s), (HK), (Qshort), (Qmin), (MP), (SI), Lemma 1, (14)–(17), κ ≤ τ). Die Produktvariante benutzt zusätzlich, dass die α_t über F_q liegen. Das Polynommodell erfüllt alles außer dem Letzten. Den Moonshot 525 habe ich nur in §§6–7 gelesen und nicht gegen das Modell gehalten. Folgen:

- Bei n = 4 können diese Werkzeuge, auch zusammen mit (AS), keinen Aufpreis oberhalb von etwa 0,55·m^(2/3) erzwingen, und insbesondere kein εm mit festem ε über jedem Körper.
- Im Stratum δ = 0 ist die Ordnung m^(2/3) genau das, was sie leisten: unten (B6) mit m^(2/3)/16,4, oben das Modell mit 0,55·m^(2/3).
- Bei m = 10 liegt das Modell bei Länge 6m + 2. Das passt zum Moonshot (6m + 1 ausgeschlossen für m ≥ 10) und heißt: 6m + 2 für m = 10 lässt sich mit diesen Werkzeugen nicht ausschließen.

**übernommen und verglichen.** `chatgpt-n6-steigung-kernstabilitaet.md` §5 hat schon ein statisches Modell für n = 6: a(X) = ⟨1, T, T³, T⁷, T¹⁵, T^L⟩, b(Y) = Polynome vom Grad < m in einer Variablen. Es erfüllt die Sternränge und den Quadrikenausschluss und lässt, wie ich seine Zahlen lese, sogar konstanten Überschuss zu (L = 31 genügt). Sein Kern hat lange Ketten, und für y ∈ D₁ verlangt (AS) im Grad 3, dass die 56 kubischen Monome in den sechs linken Formen unabhängig sind. Im Modell sind es Potenzen von T, und 1 + 1 + 1 = 0 + 0 + 3 ist schon eine Relation. Der höhere Abschluss schließt dieses Modell also aus. Das ist der Unterschied zwischen beiden Modellen: Das einvariable zeigt, dass Quadriken allein nichts über eine Konstante hinaus erzwingen; das mehrvariable zeigt, wo die Grenze liegt, wenn man alle Grade dazunimmt.

### 3.7 Welche Bedingung fehlt

**hergeleitet. Lemma (Minimalität).** In einer Zerlegung minimaler Länge sind die r Formen α_t ⊗ β_t linear unabhängig. (Sonst lässt sich eine durch die anderen ausdrücken und ihr Produkt auf die übrigen verteilen; die Länge sinkt um eins.) Die Auswertung K^{n×2} ⊗ K^{2×m} → Kʳ ist dann surjektiv, und ker W ist das Bild des Kerns der Multiplikation. Über F heißt das

ker W = im Ψ + im ∂Ψ + im Ψ̈, mit Ψ = a ⊙ b, ∂Ψ = ȧ ⊙ b + a ⊙ ḃ, Ψ̈ = ȧ ⊙ ḃ. (B9a)

Also ist λ = dim ker W − dim im Ψ, und λ = 0 heißt: Der generische Produktcode a(X) ⊙ b(Y) ist schon ganz ker W und hängt nicht von z ab. Der Dimension nach ist das der erwartete Fall (nm ≥ 2m + e). In den 15 gerechneten Verfahren ist λ = 0. Das Polynommodell hat λ in der Größenordnung m.

**hergeleitet.** Für n ≥ 5 gilt l ≤ (n−1)ρ, l = m + e − λ und (n−1)e ≥ (n−3)ρ, also

**e ≥ (n−3)(m − λ)/(n² − 3n + 4).** (B9b)

Für n = 5 ist das (m − λ)/7. Bei λ = 0 wäre R(⟨5,2,m⟩) ≥ (7 + 1/7)m. Für n = 4 hilft λ allein nicht; dort weicht das Budget in den Kern aus (B3a), und man braucht (RW_η) oder eine Schichtschranke.

**offen.** Welche Bedingung fehlt? Eine der folgenden, nach fallender Stärke:

- (RW_η) mit festem η > 0 über jedem Körper. Gibt εm für alle n ≥ 4.
- λ ≤ (1 − c)m. Gibt εm für n ≥ 5.
- cⱼ ≤ C·(τ + κ). Gibt m^(2/3) für n = 4 ohne Stratum.

Folgt eine davon aus den Brent-Gleichungen? Ich habe es nicht herleiten können. Was ich sagen kann: Das Polynommodell erfüllt alles, was nur a ⊙ b und ker W ⊇ im Ψ benutzt, und verletzt alle drei. Eine Herleitung muss also die zweite Familie benutzen, in einer Weise, die über (R_k) hinausgeht, denn die Folgerungen aus (R_k), die ich gezogen habe, erfüllt das Modell auch. Ein Ansatzpunkt ist (B9a): In einer minimalen Zerlegung spannen drei Familien ker W auf, und alle drei sind Bilder von X ⊗ Y. Das Modell hat nur eine Familie und kein W. Ob es sich zu einem Tripel (ȧ, ḃ, W) mit allen Gleichungen aus (8) ergänzen lässt, ist die genaue Form der offenen Frage. Mein Versuch, daraus einen Widerspruch zu ziehen, blieb ohne Ergebnis: Für y ∈ D gilt W(u ⊙ b(y) ⊙ ∂(a(x) ⊘ u)) = x ⊗ y − x₀ ⊗ E_y x, und im Modell führt das auf eine Derivationsstruktur, die in sich stimmig aussieht. Das ist ein Nichtfund, kein Nachweis der Verträglichkeit.

Der 525-Bericht §6 und `versuche/V-S2-16` zeigen dasselbe im Kleinen: Die Daten F_i reichen nicht. Hier kommt hinzu, dass auch die Rückkehrstruktur mit allen Abschlussgraden nicht reicht.

### 3.8 Räume beschränkten Rangs

**vermutet (Einschätzung, Literatur nicht gelesen).** Zwei Stellen, an denen diese Theorie eingreifen könnte:

- Die Familie {F_x} ist ein (n−1)-dimensionaler Raum von Abbildungen vom Rang ≤ ρ. Die Klassifikationssätze greifen, wenn der Raum groß ist im Verhältnis zum Rang. Hier ist er dreidimensional bei ρ von der Ordnung m. Außerdem verschwinden alle F_x auf D; über D sagt die Familie nichts.
- Die Familie {E_y : y ∈ D} ist ein s-dimensionaler Raum injektiver Abbildungen X → Y, also ein Raum konstanten Rangs n, und (SN) bleibt nach Skalarerweiterung gültig. Über dem algebraischen Abschluss gibt die Kodimension der Determinantenvarietät s ≤ m − n + 1. Bei n = 4 ist das s ≤ m − 3 und damit schwächer als (K5), s ≤ m − 5, das zusätzlich (QS) benutzt.

Was fehlt, ist keine Aussage über einen Raum von Matrizen, sondern über einen Modul: Sym(X) wirkt auf D durch Rückkehr, und gebraucht wird eine untere Schranke für den Rang von μ_D oder eine obere für die Schichten cⱼ. Näher liegen deshalb Hilbert-Funktionen und Syzygien (Macaulay-Schranken für die Schichten, Koszul-Homologie für den Kern von μ_D). Ob die genannten Arbeiten dafür etwas hergeben, kann ich ohne Lektüre nicht sagen.

## 4. Obere Seite

Frage B habe ich nicht in der Tiefe bearbeitet. Was die Buchführung hergibt:

**hergeleitet (notwendige Bedingungen, n = 3).** Eine Änderung an einem Baustein, die σ Produkte spart, erzeugt in der generischen Scheibe 3σ + λ + υ Kerndimensionen. Die bekannten Bausteine haben die Signatur

λ = υ = 0, s = 3σ, p_* = 2s, D₁ = 0, Paarsumme 6.

Daraus eine Regel zum Testen, nicht zum Finden: Rechne für einen Kandidaten die Kernbuchführung (`kernel_ledger.py`).

- s > 3σ heißt, der Baustein trägt Kern, den er nicht umsetzt.
- 14 − d̄ ist die Zahl der Spalten je gespartem Produkt. Bis d̄ = 5 ist freie Rückkehr möglich. Ein Kandidat mit 3 < d̄ ≤ 5 muss dieselbe Signatur zeigen wie oben, nur mit weniger Spalten außerhalb von D ⊕ U_* (bei d̄ = 4 eine je gespartem Produkt, bei d̄ = 5 keine).
- Für 5 < d̄ ≤ 6 muss μ_D einen Kern haben: Rückkehrbilder überlappen. Das geschieht entweder schon bei einem Paar (Paarsumme 5; zwei Kernvektoren teilen höchstens eine Rückkehrrichtung, das Argument für (I1) in der Beweisfassung §3.4 benutzt n = 4 nicht) oder erst zwischen drei und mehr Kernvektoren bei lauter Paarsummen 6. Welcher der beiden Fälle eintreten muss, habe ich nicht hergeleitet.
- Für d̄ > 6 muss D₁ ≠ 0 sein, und nach (B4) belegt ein Kernvektor der Tiefe j mindestens C(j + 3, 2) Spalten.

**offen.** Hesse-Superatome habe ich nicht ausgewertet. Die Buchführung verbietet d̄ zwischen 3 und 5 nicht; sie sagt nur, was eine Konstruktion dort zeigen müsste. Die vorhandene Lesenotiz zum Hesse-Prüfstein schreibt, dass lokal und auf Relationsebene nichts die Hesse-Pakete ausschließt; die Geradenkomponenten-Schnittschranke (GKS) habe ich nicht auf sie angewandt. Ob es „an der lokalen Schnittschranke scheitert“, kann ich deshalb nicht beantworten.

**hergeleitet (zweites Format).** Bei ⟨4,2,m⟩ ist ein Kern erst unter der Steigung 6 + 2/13 erzwungen (B3a). Die bekannte obere Steigung ist 6,5, und 4x2x4-r26 hat s = 0. Eine Kopplungsregel über den Kern kann dort also erst greifen, wenn Verfahren unter 6,154 gesucht werden; dazwischen sagt sie nichts voraus. Das spricht dagegen, die Regel von n = 3 unbesehen zu übertragen: Bei n = 3 fällt die Schwelle „Kern erzwungen“ zufällig genau auf die klassische Länge 5m.

## 5. Verbindung

**hergeleitet.** Die gemeinsame Größe ist die Rückkehr des gemeinsamen Kerns, gemessen durch μ_D : X ⊗ D → Y.

- Obere Seite: Einsparung σ = (s − λ − υ)/3 bei n = 3; Platzbedarf Rang μ_D = s + p_* ≤ m. Wiederholbar ist, was mit injektivem μ_D auskommt oder dessen Syzygien eine Konstruktion tatsächlich herstellt.
- Untere Seite: Kleine Länge erzwingt großen Kern ((B1), (B3a)), das Budget begrenzt p_* von oben ((B3b), (B3c)), und der Widerspruch braucht eine untere Schranke für p_* oder eine obere für s in Einheiten von rk G_x.

**Warum ist der Aufpreis genau eins?** Weil die einzige bekannte untere Schranke für p_* aus Paaren von Kernvektoren kommt und deshalb konstant ist (p_* ≥ 5 bei n = 4), während das Budget im Zweig δ = 0 genau 4,5e beträgt. 5 > 4,5 ist ein Produkt. Bei n = 3 steht an derselben Stelle der Übergang von 24/5 zu den späteren Schranken: Yang entspricht γ ≥ 2/3 in der Tabelle von §2.4, 165/34 entspräche γ = 19/15, wenn die Buchführung dort scharf wäre.

**Was müsste sich ändern, damit er mit m wächst?** Die untere Schranke für die Rückkehr muss mit s wachsen. Drei Stufen:

1. Kettenlänge begrenzen. Das leistet (AS) über jedem Körper der Charakteristik 0, mit J₀ ≈ (6m)^(1/3) bei n = 4, und über F_q das annihilierende Produkt mit q² + q − 1.
2. Schichtkosten begrenzen. Das gelingt, wenn eine Richtung den Kern ausschneidet (δ = 0), und gibt m^(2/3). Mit zwei Richtungen bleibt m^(1/3), mit drei nichts.
3. Lineares Wachstum (RW_η). Das gäbe εm, folgt aber aus keinem Werkzeug der ersten Familie (§3.6).

## 6. Behauptungen zum gezielten Prüfen

Jede ist so gefasst, dass ein Gegenleser sie einzeln prüfen kann. Notation wie in §2.1.

- **(B1)** n = 3: s = 3σ + λ + υ mit σ = 5m − r, λ = m + e − l, υ = 2e − (h − l). Zu prüfen: h = m − s und die Übereinstimmung mit (DIM3) der Grenzanalyse.
- **(B2)** n = 3: dim D₁ ≥ 8σ + 2λ + 3υ − m. Zu prüfen: Übereinstimmung mit (DIM2).
- **(B3)** n = 4, Länge 6m + e: (a) 3s = 2m + λ − e − τ − 3κ ≥ 2m + λ − 13e; (b) bei δ = 0: p_* ≤ 4,5e; (c) allgemein p_* ≤ 3(τ + κ) ≤ 18e. Zu prüfen bei (c): dass (14) der Produktvariante für jede Richtung u ∉ Fx₀ gilt.
- **(B4)** Aussage (AS) und (R_k), §3.3, mit der Charakteristikbedingung. Zu prüfen: die Ableitung der Identität, die F-Linearität in p, der Schritt k = 0 als Herleitung von (SN).
- **(B5)** Lemma (Eine Richtung), §3.4, Teile (a) bis (c). Zu prüfen: die Vertauschbarkeit E_x E_x′ = E_x′ E_x auf D₁ und der Induktionsanfang.
- **(B6)** n = 4, δ = 0, Charakteristik 0 oder > J₀ + 1: e ≥ 2m/(18J₀ + 7), J₀ = min{J : C(J + 4, 3) > m}. Dazu die Fassung für n ≥ 5: e ≥ (n−3)m/((n−1)(J₀ + 1)).
- **(B7)** n = 4, κ₂ = 0: e ≥ 2m/(18J₀(J₀ + 1) + 13).
- **(B8)** Das Polynommodell aus §3.6 erfüllt jeden Eingang von Beweisfassung, Moonshot n = 4 und Produktvariante außer der Lage der α_t über F_q; Formeln für m, s, ρ, l, h, e_min. Zu prüfen: eine vollständige Liste der Eingänge dieser drei Texte, Punkt für Punkt gegen das Modell; dazu der Moonshot 525, den ich nicht abgeglichen habe.
- **(B9)** (a) Lemma (Minimalität) und ker W = im Ψ + im ∂Ψ + im Ψ̈; (b) n ≥ 5: e ≥ (n−3)(m − λ)/(n² − 3n + 4).
- **(B10)** (RW_η) ⟹ e ≥ 2ηm/(13η + 18) bei n = 4 und e ≥ (n−3)ηm/((n−1)²(1 + η)) bei n ≥ 5; die Produktvariante als (RW_η) mit η = 1/(q² + q − 1).

## 7. Rechnungen

Programme unter `erkundung/grundfragen-programme/`, Aufrufe und erwartete Ausgaben in der `LIESMICH.md` dort. Python 3.13.18, numpy 2.5.3. Ränge modulo p = 2³¹ − 1 an einer zufälligen Stelle, je zwei Startwerte.

**Rechenblock 1: `kernel_ledger.py`** auf den 15 Dateien aus §2.3 (fünf aus `verfahren/`, zehn aus `erkundung/steigung-fuenf/pappus/`). Laufzeit etwa 4 Sekunden, Exitcode 0. Alle Dateien erfüllen die Brent-Gleichungen modulo p; beide Startwerte stimmen überein; die Identität (B1) gilt in allen 14 Dateien mit n = 3. Die Zahlen stehen in §2.3.

**Rechenblock 2: `rm_model.py`** für (n, D) = (4, 1) bis (4, 6), (3, 2), (3, 3), (3, 5), (3, 8), (5, 2), (5, 3), (6, 2). Laufzeit etwa 7 Sekunden, Exitcode 0. In allen 13 Fällen stimmen die gerechneten Werte von m, s, ρ, l, h, δ, p_* und der Kette mit den Formeln überein; (P_s), (Qshort) überall, (HK) und (S_t) bei n = 4 erfüllt; beide Startwerte gleich. Die Zahlen stehen in §3.6.

Was die Rechnungen nicht zeigen: (AS) ist an echten Verfahren jenseits des Grades 2 nicht prüfbar, weil keines eine Kette hat. (B5) bis (B7) sind an echten Verfahren nur trivial erfüllt (D₁ = 0). Das Modell wurde nicht gegen jede einzelne Zeile der Texte gerechnet, nur gegen die in `rm_model.py` genannten Bedingungen.

## 8. Grenzen und Offenlegung

- Eine Sitzung, ein Modell, dieselbe Sitzung wie die Gegenlesung zu `chatgpt-moonshot-n4-alle-m.md` (PR #1187). Keine unabhängige Gegenlesung der Herleitungen hier.
- (AS), das Lemma (Eine Richtung) und die Schranken (B6), (B7) sind neu aufgeschrieben und nur von mir nachgerechnet. Sie gelten in dieser Form nicht in kleiner positiver Charakteristik.
- Die Aussage „das Modell erfüllt alle Eingänge“ beruht auf meiner Liste der Eingänge. Die Liste ist nicht von dritter Seite abgeglichen.
- Die Linie zur unteren Steigung bei n = 3 habe ich nur an den genannten Stellen gelesen. Es ist gut möglich, dass dort Teile von §3.3 bis §3.5 schon stehen (K35, Kettenberichte). (B1) und (B2) stehen dort sicher schon.
- Frage B ist nicht in der Tiefe bearbeitet, die Hesse-Konfiguration nicht ausgewertet.
- Die Literatur zu Räumen beschränkten Rangs ist nicht gelesen; §3.8 ist eine Einschätzung.
- Die Beobachtung λ = 0 beruht auf 15 Zerlegungen, von denen viele aus denselben Atomen gebaut sind.
- Im Projektgedächtnis steht aus dieser Sitzung nichts.

## 9. Nächste Aufträge

1. **An ChatGPT (oder Opus): Gegenlesung von (B4) bis (B7).** Zeile für Zeile: (R_k), der Induktionsschluss, Lemma (Eine Richtung), die Zählung zu (B6) und (B7). Abbruchregel: beim ersten Fehler, der (B4) oder (B5) kippt, aufhören und ihn genau beschreiben; kein Reparaturversuch im selben Auftrag.
2. **An Neon oder Opus: Abgleich des Polynommodells (B8).** Alle Eingänge aus `chatgpt-n4-beweisfassung.md`, `chatgpt-moonshot-n4-alle-m.md`, `chatgpt-moonshot-525.md` und `chatgpt-produktvariante.md` auflisten und jeden am Modell prüfen, für n = 4, D = 2 und D = 3 auch rechnerisch mit `rm_model.py` als Ausgangspunkt. Abbruchregel: beim ersten Eingang, den das Modell verletzt, aufhören; das wäre dann die gesuchte fehlende Bedingung und geht zurück an den Begleitchat.
3. **An ChatGPT: Schichtschranke bei δ ≥ 1.** Entweder cⱼ ≤ C·(τ + κ) für alle j herleiten (zuerst für δ = 1, κ = 2), oder ein statisches Modell angeben, das (SN), (C), (AS) in allen Graden erfüllt und wachsende Schichten hat. Abbruchregel: zwei Ansätze je Richtung; scheitern beide, den genauen Punkt des Scheiterns unter `versuche/` ablegen.
4. **An ChatGPT: zweite Familie.** Lässt sich das Polynommodell für n = 4, D = 2 (m = 10, r = 62) zu einem Tripel (ȧ, ḃ, W) ergänzen, das alle Gleichungen aus (8) der Beweisfassung erfüllt? Das ist die Frage, ob das Modell als generischer Schnitt einer Zerlegung über F vorkommt, mit ȧ, ḃ als Ableitungen nach z. Zum Einstieg eignen sich die kleinsten Fälle D = 1: n = 3 (m = 3, r = 15) und n = 4 (m = 4, r = 26). Dort ist die Modelllänge die Länge bekannter Verfahren. Bei n = 4 hat das Modell das Profil (ρ, l, h, s) = (3, 6, 8, 1) mit δ = 0, das Verfahren `4x2x4-r26-s001` dagegen (4, 6, 11, 0); ob eine andere Zerlegung der Länge 26 das Modellprofil hat, ist offen. Abbruchregel: Ein Widerspruch beendet den Auftrag mit Erfolg (und benennt die fehlende Bedingung); eine explizite Ergänzung beendet ihn ebenfalls (dann ist die Barriere echt); ohne eines von beiden nach zwei Ansätzen aufhören.
5. **An Claude Code (Rechnen, ein Block): mehr Kernbuchführung.** `kernel_ledger.py` auf F40 über GF(11) erweitern (Rechnung über dem Primkörper statt modulo 2³¹ − 1) und auf alle Zerlegungen von ⟨n,2,m⟩ im Katalog-Export und unter `erkundung/steigung-fuenf/pappus/` anwenden. Die Dateien unter `erkundung/katalog-export/bausteine/` haben ein anderes JSON-Schema (`format`, `summanden` mit u, v, w); das Programm liest sie bisher nicht und braucht dafür einen zweiten Leser. Gesucht: ein Verfahren mit λ > 0, υ > 0 unter 5m, D₁ ≠ 0 oder δ > 0. Abbruchregel: ein Rechenblock; ein Fund wird gemeldet, ein Nichtfund als Nichtfund notiert.
6. **An Opus: kleine Charakteristik in (AS).** Den Fall „alle partiellen Ableitungen von c verschwinden“ für Grad 3 in Charakteristik 2 und 3 schließen oder ein Hindernis benennen. Abbruchregel: nur Grad 3; scheitert es dort, aufhören.
7. **Erst nach 1 und 2, an den Begleitchat zur Entscheidung:** ob (B6) als bedingte Aussage (Stratum δ = 0) in das Dossier zu ⟨4,2,m⟩ aufgenommen wird und ob die Frage „εm über jedem Körper“ als Frage nach (RW_η) oder nach λ weitergeführt wird.
