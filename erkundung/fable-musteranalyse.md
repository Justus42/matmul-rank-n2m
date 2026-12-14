Außerhalb der Stufen, ungeprüft, kein Status.

# Musteranalyse über alle Stränge (Claude Fable, 14.12.2026)

Antwort auf `erkundung/auftrag-fable-musteranalyse.md`. Grundlage ist das Dossier des Auftrags. Die Muster in §1.1, §2.1 bis §2.3 habe ich aus dem Dossier allein hergeleitet. Danach habe ich gezielt nachgesehen, um Definitionen abzugleichen und nichts als neu auszugeben, was schon vorliegt: `erkundung/LANDKARTE.md`, `erkundung/n2n/chatgpt-n4-abstieg.md` (§1, §3), `erkundung/n2n/auftrag-chatgpt-mehrkern.md`, `erkundung/ideensammlung.md`, `versuche/README.md` mit Dateiliste, dazu einzelne Zeilen aus `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` (§5.1, Satz F), der Lesenotiz zu den dichten Blöcken und `erkundung/stufe16/eintragstext-pappus.md`. `STATUS.md`, `LOG.md` und `PROTOKOLL.md` habe ich nicht gelesen. Verbrauch: kein Subagent, keine Fremdmodell-Anfrage, etwa eine Minute Rechenzeit.

## 0. Kurzfassung

1. **hergeleitet** — Die Familie aus Satz F hat eine Graph-Buchführung: Atome sind Ecken, Umleitungspaare sind Kanten, und es gilt m = 7V − E bei V/2 gesparten Produkten. Die Steigung ist 5 − 1/(14 − d̄) mit dem mittleren Grad d̄. Die Vollrang-Schranke 69/14, die Werte 64/13 und 54/11 und die untere Schranke 165/34 sind in dieser Sprache d̄ = 0, 1, 3 und d̄ ≤ 7,2. Die offenen Fälle m = 12, 11, 10 sind genau „zwei Atome mit 2, 3, 4 gemeinsamen Paaren“ (§1).
2. **hergeleitet** — Die Bausteine aus Abschnitt C des Dossiers sind Aussagen über einen einzigen Gegenstand: den graduierten Modul M = Sym(X)·μ_D in F^r. (SN) und (QS) sagen, dass kein Erzeuger von einer Linearform oder Quadrik getötet wird. Die Zweikernbarriere sagt, dass zwei Erzeuger höchstens eine lineare Syzygie haben. Die Mehrkernfrage ist die Frage nach der Zahl der linearen Syzygien von s Erzeugern (§2.3).
3. **hergeleitet** — Im Wörterbuch „Codes ↔ Mengen“ ist (QS) die Sidon-Eigenschaft und (I1) der Satz, dass zwei Verschiebungen einer Sidon-Menge sich in höchstens einem Punkt treffen. Für Mengen folgt daraus die Mehrkernschranke ns − s(s−1)/2. Für Räume folgt sie nicht (§2.2, §2.4).
4. **gerechnet** — Ein Determinantenmodell erfüllt (SN), die Linearität in y und (QS) für jeden Multiplikator und hat bei n = 4, s = 3 nur dim(𝒜 ⊙ μ_D) = 8. Aus diesen Eingängen allein ist also weder f(s) = 3s + 1 noch f(s) = 2s + 3 beweisbar. Die Schwelle (3s + 7)/2 des Mehrkern-Auftrags wird im Modellzoo nur bei s = 3 nicht übertroffen, und das betrifft genau ein Profil: (m, ρ, δ) = (8, 5, 0) (§2.4).
5. **vermutet** — Die eine Vermutung, die ich für die lohnendste halte, steht in §3: die Zoo-Schranke für n = 4. Sie hat einen Test, der in einem Rechenblock läuft.

## 1. Zahlen

### 1.1 Eine gemeinsame Größe für beide Seiten

**hergeleitet** — Setze δ(r, m) = 5r − 24m. Jede Aussage des Dossiers zu ⟨3,2,m⟩ ist eine Aussage über δ:

| Aussage | in δ |
|---|---|
| Yang + 1 (m ≥ 12) | δ ≥ 7 |
| 165/34 | δ ≥ 9m/34 |
| 1626/335 (2 ≠ 0) | δ ≥ 18m/67 |
| Verfahren 5m | δ = m |
| 5m − ⌊m/16⌋ | δ ≈ 11m/16 |
| 54/11 | δ = 6m/11 |

**hergeleitet** — Die Ungleichung 5R ≥ 24m + 7 ist für m ≥ 12 geprüft. Aus den exakten Rängen folgt sie auch für m = 7 (175 = 175, Gleichheit), m = 8 (200 ≥ 199) und m = 9 (225 ≥ 223). Für m = 3 bis 6 ist sie falsch (zum Beispiel 5·15 = 75 < 79). Es fehlen genau m = 10 und m = 11, und dort ist sie gleichwertig zu R(10) = 50 und R(11) = 55. Gleichheit δ = 7 ist nur bei m ≡ 2 (mod 5) möglich: m = 7 (erreicht), m = 12 (Länge 59), m = 17 (Länge 83), m = 22 (Länge 107). Wegen 165/34 kann Gleichheit für m > 26 nicht mehr eintreten. Der Fall m = 12 ist also kein beliebiger Restfall, sondern der erste Gleichheitsfall von Yang + 1 nach m = 7.

### 1.2 Graph-Buchführung der Familie aus Satz F

**übernommen (Quelle: `fable-kernsatz.md` §5.1 und Satz F)** — Ein gepaartes System aus n_T Dreiecksatomen und n_S Punktatomen gibt m = (11n_T + 13n_S)/2 und r = 27n_T + 32n_S. Ein Dreiecksatom hat drei Umleitungen, ein Punktatom eine. Die Umleitungen sind in Paare zerlegt.

**hergeleitet** — Lies die Atome als Ecken eines Graphen und die Paare als Kanten. Dann ist V = n_T + n_S, E = (3n_T + n_S)/2, und Einsetzen gibt

- m = 7V − E,
- 5m − r = V/2,
- δ = 5r − 24m = (9V − 2E)/2.

Jedes Atom kostet sieben Spalten, jede Kante gibt eine Spalte zurück, und zwei Atome sparen ein Produkt. Probe: S + S hat (V, E) = (2, 1), also m = 13. F27 = T + 3S hat (4, 3), also m = 25. F40 = 2T + 4S hat (6, 5), also m = 37. F108 = 18T hat (18, 27), also m = 99. Alle vier stimmen mit dem Dossier überein.

**hergeleitet** — Mit dem mittleren Grad d̄ = 2E/V ist die Steigung 5 − 1/(14 − d̄). Umgekehrt entspricht eine untere Steigung c der Bedingung d̄ ≤ 14 − 1/(5 − c).

| d̄ | Steigung | wo sie im Projekt vorkommt |
|---|---|---|
| −2 | 79/16 | F₂ (formal: acht Spalten je Atom, keine Kante) |
| 0 | 69/14 | Vollrang-Schranke in 𝔐 (keine Punkte kleinen Rangs) |
| 1 | 64/13 | nur Punktatome |
| 3 | 54/11 | nur Dreiecksatome, beste bekannte Steigung |
| 4 | 49/10 | |
| 5 | 44/9 | |
| 6 | 39/8 | bedingte untere Route (Landkarte 1.1) |
| 7 | 34/7 ≈ 4,8571 | |
| 7,16 | 1626/335 | untere Schranke bei 2 ≠ 0 |
| 7,2 | 165/34 | untere Schranke, jeder Körper |
| 9 | 24/5 | Yang |

Dass die unabhängig hergeleitete Vollrang-Schranke 69/14 genau auf d̄ = 0 fällt, stützt die Lesart: „Punkte kleinen Rangs“ sind die Kanten.

**vermutet** — Die Formel „sieben Spalten je Atom, eine zurück je Kante“ ist nur für die zwei Atomtypen aus Satz F hergeleitet (5,5 = 7 − 3/2 und 6,5 = 7 − 1/2). Für Atome mit vier oder mehr Umleitungen ist sie eine Extrapolation aus zwei Datenpunkten. Wenn sie hält, ist die Frage nach L für Körper mit einem Element außer 0, 1 die Frage nach dem größten mittleren Grad. Bekannt wäre dann 3 ≤ d̄ ≤ 7,16. Das Dreiecksatom hat je Farbe eine Umleitung, und es gibt drei Farben. Unter 54/11 kommt man in dieser Sprache nur mit mehr als einer Umleitung je Farbe. Die Lesenotiz führt das als „Doppelumleitung“ unter offen.

### 1.3 Wo 5m zuerst bricht

**hergeleitet** — Für zwei Atome mit E gemeinsamen Paaren ist m = 14 − E und δ = 9 − E:

| E | m | Länge | δ | Stand |
|---|---|---|---|---|
| 1 | 13 | 64 | 8 | vorhanden (S + S), exakt |
| 2 | 12 | 59 | 7 | offen; Gleichheitsfall von Yang + 1 |
| 3 | 11 | 54 | 6 | offen |
| 4 | 10 | 49 | 5 | offen |
| 5 | 9 | 44 | 4 | durch R(9) = 45 ausgeschlossen |

Die drei offenen kleinen Fälle des Dossiers sind in dieser Buchführung eine einzige Frage: Wie viele Paare können zwei Atome teilen? In der Klasse 𝔐 beantwortet das laut Landkarte Satz L (ℓ ≥ 14 bei e = 2; nach meiner Lesart ist e dort die Zahl der Atome): Für Punkt- und Dreiecksatome ist ℓ = 6n_T + 7n_S, also fallen T + S (ℓ = 13) und T + T (ℓ = 12) weg, und es bleibt höchstens ein gemeinsames Paar. Außerhalb von 𝔐 ist es offen.

**vermutet** — R(10) = 50, R(11) = 55 und R(12) = 60 über jedem Körper. 5m bricht also zuerst bei m = 13, wenn der Körper ein Element außer 0, 1 hat. Über F₂ bricht es irgendwo zwischen 13 und 16. Gründe: Satz L in 𝔐, die Suchen ohne Fund, und dass δ ≥ 7 an jeder Stelle hält, an der man es nachrechnen kann. Am unsichersten ist m = 12, weil dort die untere Schranke Gleichheit erlaubt.

**offen** — Ein Abgleich, den ich nicht gesehen habe: Ein hypothetischer Zwei-Atom-Kern mit E = 2, 3, 4 hätte bestimmte Kennzahlen (Zahl der Terme vom Typ (2,2), Defekte Δ_A, Δ_B). Stimmen sie mit den Restprofilen bei m = 12, 11, 10 überein, zeigen beide Seiten auf dasselbe Objekt. Stimmen sie nicht überein, kann die Atomfamilie diese m gar nicht erreichen, und die Restprofile brauchen eine andere Deutung (Schritt 3 in §4).

### 1.4 Der Grenzwert und der Körper

**hergeleitet** — Für K ⊆ K′ ist R_{K′}(m) ≤ R_K(m), also L(K′) ≤ L(K). Wegen Subadditivität ist L(K) = inf_m R_K(m)/m. Ein Verfahren über dem algebraischen Abschluss von F_p hat endlich viele Koeffizienten und liegt schon über einem endlichen Teilkörper. Also ist L(F̄_p) = inf_k L(F_{p^k}). Der Körper kann L nur über endlich viele „kleine“ Ausnahmen oder über die Charakteristik beeinflussen.

**vermutet** — Es gibt zwei verschiedene Körpereffekte, und das Dossier vermischt sie in einem Satz.

- Die obere Seite hängt an der Zahl der Punkte. Die Bedingung „ein Element außer 0, 1“ heißt, dass eine Gerade mindestens vier Punkte hat. Eine Umleitung braucht auf ihrer Geraden einen weiteren Punkt. Über F₂ gibt es ihn nicht, deshalb dort keine Kanten. Das ist ein Effekt von |K|, nicht der Charakteristik: F108 trägt laut Lesenotiz über GF(4).
- Die untere Seite hängt an der Charakteristik. Dort fehlt in Charakteristik 2 die Polarisierung (Division durch 2), unabhängig von |K|.

Daraus folgt eine prüfbare Erwartung: L nimmt höchstens die Werte L(F₂) und einen gemeinsamen Wert für alle anderen Körper an, und der Unterschied zwischen 165/34 und 1626/335 ist ein Artefakt der Beweise, kein Unterschied der Ränge. Die Schranke 1626/335 müsste dann auch über GF(4) gelten.

**offen** — Den Wert von L kenne ich nicht. Die unteren Schranken der letzten Wochen liegen dicht unter 34/7 (d̄ = 7) und bewegen sich dort kaum. Die Konstruktionen stehen bei d̄ = 3. Die exakten Werte bei m = 13 bis 16 entscheiden nichts, weil dort Konstruktion und Yang + 1 zusammenfallen. Die erste Stelle, die etwas über L verrät, ist m = 25 (122 oder 123).

## 2. Werkzeuge

Notation wie in `chatgpt-n4-abstieg.md` §1: F = K(z), a: X → F^r, b: Y → F^r, u = a(x₀), 𝒜 = a(X) ⊘ u, ℬ = b(Y), μ_y = b(y) ⊘ u, a_t ∈ X* die t-te Koordinatenform, μ_D = {μ_y : y ∈ D}, s = dim D, n = dim X.

### 2.1 Ein Gegenstand: gewichtete Punkte

**hergeleitet** — Ein Verfahren in Normalform ist eine Menge von r Punkten (a_t, b_t) in P(X*) × P(Y*) über F. Ψ(x, y) = a(x) ⊙ b(y) ist die Auswertung der Bilinearform x ⊗ y an diesen Punkten. Wegen p·v = 0 liegt das Bild von Ψ in ker W, und dim ker W = r − nm. Die r Punkte stellen also an die Formen vom Bigrad (1,1) höchstens r − nm Bedingungen statt min(r, nm). Bei n = 4 und Länge 6m + 1 sind das 2m + 1 statt 4m. Das ist die eine Zahl, an der alle Profilgrößen hängen: Nach meiner Lesart zerlegen ρ, l, h, δ diesen Rang nach Büscheln und Netzen in X.

**hergeleitet** — (QS) sagt das Gegenteil für den Bigrad (2,0): Die Punkte a_t im Träger eines Multiplikators μ_y liegen auf keiner Quadrik. Die Beweise leben von dieser Spannung. Im Bigrad (1,1) ist die Hilbert-Funktion fast minimal, im Bigrad (2,0) auf jedem Multiplikatorträger maximal.

**übernommen (Quelle: `erkundung/s3-05-uebertragung.md` §3.2)** — Dass ρ die Zahl der Kronecker-Blöcke des Büschels (Ψ(x₀,·), Ψ(x₁,·)) ist, steht dort schon. Ich hatte es aus dem Dossier neu hergeleitet und füge nichts hinzu.

### 2.2 Wörterbuch Codes ↔ Mengen

**hergeleitet** — Ersetzt man Teilräume von F^r durch endliche Mengen in einer abelschen Gruppe und das koordinatenweise Produkt durch die Summenmenge (das ist der Fall von Monom-Codes), dann übersetzen sich die Bausteine so:

| Baustein | bei Mengen A (n Elemente), M (s Elemente), B |
|---|---|
| 𝒜 ⊙ b(D) ⊆ ℬ | A + M ⊆ B |
| (QS): Sym²X → F^r injektiv | A ist Sidon-Menge: alle Summen a + a′ verschieden |
| (I1): zwei Multiplikatorbilder schneiden sich in höchstens einer Geraden | zwei Verschiebungen einer Sidon-Menge treffen sich in höchstens einem Punkt |
| (P7): dim ≥ 2n − 1 | \|A + {μ₀, μ₁}\| ≥ 2n − 1 |
| Mehrkernfrage | \|A + M\| ≥ ? |

Der Beweis von (I1) über eindeutige Faktorisierung in Sym(X) ist die lineare Fassung des Sidon-Arguments: Aus a + μ₀ = a′ + μ₁ und ã + μ₀ = ã′ + μ₁ folgt a + ã′ = ã + a′.

**hergeleitet** — Bei Mengen gibt Einschluss-Ausschluss sofort die Mehrkernschranke |A + M| ≥ ns − s(s−1)/2. Gleichheit gilt, wenn M selbst eine Verschiebung einer Teilmenge von −A ist. Die lineare Fassung dieses Extremfalls ist das Koszul-Modell μ_y = λ ⊙ a(ψy) mit injektivem ψ: D → X. Dort ist 𝒜 ⊙ μ_D das Bild von X·ψ(D) ⊆ Sym²X und hat Dimension ns − s(s−1)/2. Bei s = 2 ist das 2n − 1, also ist (P7) scharf.

**hergeleitet** — Bei Räumen gilt Einschluss-Ausschluss nicht. Der Mehrkern-Auftrag sagt das schon für die bloße Paarschranke. §2.4 zeigt, dass es auch mit (QS) für alle Multiplikatoren nicht gilt.

**offen** — Zur Literatur: Für Produkte von Codes gibt es einen Satz vom Kneser-Typ, dim(C ⊙ D) ≥ dim C + dim D − dim St(C ⊙ D), nach meiner Erinnerung von Mirandola und Zémor (2015, „Critical pairs for the product Singleton bound“), und eine Übersicht von Randriambololona über Produkte von Codes. Der Existenz dieser Arbeiten bin ich mir ziemlich sicher, dem genauen Wortlaut nicht. Hier hilft der Satz nicht direkt, weil dim(𝒜 ⊙ ℬ) ≈ 2m weit über dem Kneser-Minimum n + m − 1 liegt. Die Lage entspricht eher dem Bereich „Verdopplung nahe 2“ der additiven Kombinatorik. Ob es dafür einen Struktursatz für Codes gibt, weiß ich nicht.

### 2.3 Modul-Lesart

**hergeleitet** — Sym(X) wirkt auf F^r durch a, also durch Auswertung an den Punkten a_t. Sei M = Sym(X)·μ_D der von μ_D erzeugte graduierte Modul, M_k = Spann aller μ_y ⊙ a(x₁) ⊙ … ⊙ a(x_k). Dann ist M₁ = a(X) ⊙ μ_D = 𝒜 ⊙ b(D), und:

- (SN) für y ∈ D: Kein Erzeuger wird von einer Linearform getötet.
- (QS): Kein Erzeuger wird von einer Quadrik getötet.
- Lineare Syzygien: K₁ = ker(X ⊗ D → M₁), also dim(𝒜 ⊙ b(D)) = ns − dim K₁.
- (I1): Zwei Erzeuger haben höchstens eine lineare Syzygie.
- Mehrkernfrage: Wie groß kann dim K₁ bei s Erzeugern sein?

**hergeleitet** — Eine Folgerung im Grad 2, die nur (QS) und die Verkürzung (V) benutzt: dim M₂ ≥ n(n+1)/2 + s − 1. Beweis: Wähle s − 1 Koordinaten T, auf die μ_D surjektiv projiziert, und μ_T ≠ 0 in μ_D mit μ_T|_T = 0. Nach (QS) hat Sym²X·μ_T die Dimension n(n+1)/2 und liegt in {v ∈ M₂ : v|_T = 0}. Die Vektoren u ⊙ u ⊙ μ_y liegen in M₂ und projizieren surjektiv auf F^T, weil u invertierbar ist. Die Schranke ist für die Profile zu schwach, zeigt aber: Hat ein Modul mit s = 3, n = 4 fünf lineare Syzygien, dann müssen diese untereinander lineare Relationen haben (sonst wäre dim M₂ ≤ 30 − 20 = 10 < 12).

**hergeleitet** — Eine Warnung zum Körper: (QS) ist die Injektivität einer linearen Abbildung und bleibt bei Körpererweiterung erhalten. (SN) und (I1) sind Aussagen über alle F-rationalen Punkte und bleiben es nicht. Sätze über Räume von Matrizen konstanten Rangs über algebraisch abgeschlossenen Körpern (Schranken vom Hopf-Typ) sind über F = K(z) deshalb nicht verfügbar. Über K(z) gibt es Körpererweiterungen jeden Grades und damit nullteilerfreie bilineare Abbildungen F^k × F^k → F^k.

### 2.4 Modellzoo und Rechnung

**hergeleitet** — Ein Modell ist ein Tripel aus Punkten a_t ∈ X*, einem invertierbaren u und einem Raum μ_D ⊆ F^r, das (SN) für y ∈ D, die Linearität y ↦ μ_y und (QS) für jedes μ ≠ 0 in μ_D erfüllt. Es kommt nicht von einem Verfahren: b, ℬ, W und die Profilgleichungen fehlen. Ein Modell zeigt also nie, dass ein Profil realisierbar ist. Es zeigt nur, was aus (SN), (S_y) und (QS) allein nicht folgen kann.

- **Koszul-Modell** (s ≤ n): μ_y = λ ⊙ a(ψy). dim M₁ = ns − s(s−1)/2.
- **Idealmodelle**: μ_y = λ ⊙ a(q_y) mit Formen q_y gleichen Grades. dim M₁ ist die Dimension des nächsten Grades des erzeugten Ideals. Die kleinste mögliche Dimension gibt der Wachstumssatz von Macaulay.
- **Determinantenmodell**: Ψ sei eine s × k-Matrix aus Linearformen in n Variablen. Die Punkte sind die F-rationalen Punkte, an denen Ψ Rang s − 1 hat, und (μ_{1,t}, …, μ_{s,t}) spannt dort den Linkskern. Die Spalten von Ψ sind k lineare Syzygien, also dim M₁ ≤ ns − k. Für k = n + s − 3 ist der Ort eine Kurve. Für s ≥ 3 liegt sie auf keiner Quadrik, weil ihr Ideal von Minoren des Grades s erzeugt wird. Für s = 2 liegt sie auf Quadriken, das Modell verletzt dann (QS), in Übereinstimmung mit (P7).

**gerechnet** — Das Programm im Anhang baut das Determinantenmodell für n = 4 mit zufälligem Ψ über F_p, zählt die Punkte der Kurve auf und prüft (QS) und (SN) für jeden Erzeuger in P^{s−1}(F_p), nicht nur für eine Stichprobe. Die Punkte sind anders skaliert als durch u = (1, …, 1); das ändert keine der Dimensionen.

```
p=31 s=3 k=4: r=28, 39, 32 Punkte  dim(A.mu_D)=8   QS-Rang min 10 über alle 993 Erzeuger    SN-Rang min 4   Paare (Stichprobe) min 7
p=53 s=3 k=4: r=65, 50 Punkte      dim(A.mu_D)=8   QS-Rang min 10 über alle 2863 Erzeuger   SN-Rang min 4   Paare min 7
p=41 s=4 k=5: r=50, 36 Punkte      dim(A.mu_D)=11  QS-Rang min 10 über alle 70644 Erzeuger  SN-Rang min 4   Paare min 8
```

**hergeleitet** — Zoo für n = 4. Die Spalte „Schwelle“ ist (3s + 7)/2 aus dem Mehrkern-Auftrag; gebraucht wird f(s) echt darüber.

| s | Koszul | Idealmodelle (Macaulay-Minimum, Quadriken) | Determinante, Kurve | kleinster Wert im Zoo | Schwelle |
|---|---|---|---|---|---|
| 2 | 7 | 7 | verletzt (QS) | 7 | 6,5 |
| 3 | 9 | 9 | **8** (gerechnet) | 8 | 8 |
| 4 | 10 | 10 | 11 (gerechnet) | 10 | 9,5 |
| 5 | – | 13 | 14 | 13 | 11 |
| 6 | – | 15 | 17 | 15 | 12,5 |
| 7 | – | 16 | 20 | 16 | 14 |

Die Macaulay-Werte habe ich von Hand gerechnet (Hilbert-Funktion 10 − s im Grad 2, größtmögliches Wachstum in den Grad 3), nicht mit einem Programm.

**hergeleitet** — Folgen für den laufenden Mehrkern-Auftrag:

- f(s) = 3s + 1 und f(s) = 2s + 3 sind aus (SN), (S_y) und (QS) allein nicht beweisbar, weil das Modell bei s = 3 den Wert 8 hat. Ein Beweis einer dieser Schranken muss weitere Eingänge benutzen (Yangs Gleichung (1), die Sternabschätzung, die Brent-Gleichungen für andere p, v) oder er enthält einen Fehler.
- Im Zoo wird die Schwelle für 4 ≤ s ≤ 10 übertroffen (weiter habe ich die Idealmodelle nicht gerechnet; das Determinantenmodell liegt mit 3s − 1 für jedes s ≥ 4 darüber) und nur bei s = 3 genau erreicht. Bei δ = 0 gehört s = 3 nach (K5) und 3ρ ≤ m + 7 nur zu (m, ρ) = (8, 5). Für m = 9 ist s = 4 und man braucht f(4) ≥ 10, für m = 10 ist s = 5 und man braucht f(5) ≥ 11.
- Im Fall (8, 5, 0) ist dim ℬ = 8. Gilt f(3) ≥ 8, dann ist ℬ = 𝒜 ⊙ b(D), also Y = Σ_y E_y(X), und die Abbildung X ⊗ D → Y ist surjektiv mit vierdimensionalem Kern. Der Kern ist ein Tensor vom Format 4 × 3 × 4. Das ist eine Normalform für den einen Restfall, an der man Yangs Gleichung direkt ansetzen kann.

**offen** — Ob im Zoo bei s = 3 auch der Wert 7 vorkommt, weiß ich nicht. Das Determinantenmodell mit k = 5 (zehn Punkte) verletzt (QS): Ein Erzeuger, der an einem der Punkte verschwindet, hat nur neun Punkte im Träger. Nach §2.3 bräuchte ein Beispiel mit Wert 7 fünf lineare Syzygien mit linearen Relationen untereinander. Einen Beweis für dim K₁ ≤ 4 habe ich nicht.

## 3. Nächster Angriff

**vermutet** — **Zoo-Schranke.** Für n = 4 folgt aus (SN), (S_y) und (QS):

dim(𝒜 ⊙ b(D)) ≥ 8 bei s = 3, ≥ 10 bei s = 4, und > (3s + 7)/2 für jedes s ≥ 4.

Folge, falls sie stimmt: Bei Länge 6m + 1 fällt für m ≥ 6 der ganze Zweig δ = 0 bis auf das eine Profil (m, ρ, δ) = (8, 5, 0), und dieses hat die Normalform aus §2.4.

Warum diese und nicht eine Vermutung zu L oder zu m = 12: Sie ist klein, sie entscheidet einen ganzen Zweig, der Auftrag dazu läuft schon, und sie sagt vorher, wo sein Ergebnis landen muss. Kommt aus dem Mehrkern-Auftrag ein f mit f(3) ≥ 9, widerspricht das der Rechnung in §2.4, und dann ist eines von beiden falsch.

**Test, der sie schnell widerlegt:** Suche über F_p nach einem Modell mit s = 3 und dim M₁ = 7 oder mit s = 4 und dim M₁ ≤ 9, das (QS) für jeden Erzeuger erfüllt. Kandidaten sind 3 × 5-Matrizen Ψ, deren Spalten zwei lineare Relationen haben (zum Beispiel ein Koszul-Block in drei der fünf Spalten), und Determinantenmodelle mit k = n + s − 2 über einem Erweiterungskörper, über dem alle Punkte rational sind. Ein Fund widerlegt die Vermutung und zeigt zugleich, dass der Weg über (P7) bei s = 3 nicht weiter trägt.

## 4. Nächste Schritte

1. **Rechnung: Zoo-Test.** Das Programm im Anhang um die zwei Kandidatenfamilien aus §3 erweitern und über F_p mit p ≤ 53 laufen lassen; (QS) immer für alle Erzeuger prüfen. Abbruchregel: zwei Rechenblöcke zu je höchstens 30 Minuten. Ohne Fund „kein Fund“ notieren und aufhören; das ist kein Beweis der Vermutung.
2. **Beweis in Prosa: der Fall s = 3.** Zeige dim K₁ ≤ 4 für n = 4, s = 3 aus (SN), (QS) und der Grad-2-Schranke aus §2.3, und führe damit (8, 5, 0) auf die Normalform 4 × 3 × 4 zurück. Erst danach Yangs Gleichung (1) an dieser Normalform ansetzen. Abbruchregel: Gelingt dim K₁ ≤ 4 im ersten Ansatz nicht, die offene Stelle benennen und abgeben; keine Fallaufzählung über Tensorklassen, kein anderes Profil.
3. **Rechnung und Abgleich: Zwei-Atom-Kerne gegen Restprofile.** Für hypothetische Kerne mit (V, E) = (2, 2), (2, 3), (2, 4) die Kennzahlen nach der Buchführung aus §1.2 ausrechnen (Länge, Zahl der Terme je Rangtyp, Defekte) und neben die Restprofile bei m = 12, 11, 10 legen. Abbruchregel: eine Sitzung. Lassen sich die Kennzahlen der beiden Seiten nicht in dieselbe Sprache bringen, notieren, welche Größe fehlt, und aufhören. Keine neue Suche nach Verfahren.

## Anhang: Programm zu §2.4

Aufruf: `python3 detmodel.py p s k anzahl`, zum Beispiel `python3 detmodel.py 31 3 4 3`. Laufzeit: wenige Sekunden für s = 3, unter einer Minute für s = 4 bei p = 41.

```python
# Determinantal model for the multi-kernel question (abstract setting: SN + QS + linearity).
# n = 4, s generators, syzygy matrix Psi of size s x k with linear-form entries over F_p.
import itertools, random, sys
import numpy as np

def rank_mod(M, p):
    M = np.array(M, dtype=np.int64) % p
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c] % p:
                piv = i; break
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r

def left_kernel_vec(M, p):
    # M: s x k of rank s-1 ; return mu with mu^T M = 0
    s, k = M.shape
    A = np.concatenate([M % p, np.eye(s, dtype=np.int64)], axis=1)
    r = 0
    for c in range(k):
        piv = None
        for i in range(r, s):
            if A[i, c] % p: piv = i; break
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        for i in range(s):
            if i != r and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
    return r, A[r:, k:] % p

def run(p, s, k, seed):
    rng = random.Random(seed)
    n = 4
    # Psi = sum_j x_j * P[j], P[j] in F_p^{s x k}
    P = np.array([[[rng.randrange(p) for _ in range(k)] for _ in range(s)] for _ in range(n)], dtype=np.int64)
    pts, mus = [], []
    # enumerate projective points of P^3(F_p), normalized first nonzero coordinate = 1
    for lead in range(n):
        ranges = [[0]] * lead + [[1]] + [range(p)] * (n - lead - 1)
        for al in itertools.product(*ranges):
            M = sum(al[j] * P[j] for j in range(n)) % p
            r, ker = left_kernel_vec(M.copy(), p)
            if r <= s - 1:
                if r < s - 1:
                    print("  point of corank >= 2, skipped", al); continue
                pts.append(al); mus.append(ker[0])
    pts = np.array(pts, dtype=np.int64); mus = np.array(mus, dtype=np.int64)
    r = len(pts)
    # generators mu_i = i-th coordinate of the kernel vectors: vectors in F_p^r
    # M1 = span of alpha_t(x_j) * mu_{i,t}
    M1 = np.array([(pts[:, j] * mus[:, i]) % p for i in range(s) for j in range(n)])
    d1 = rank_mod(M1, p)
    quad = [(i, j) for i in range(n) for j in range(i, n)]
    Qev = np.array([(pts[:, i] * pts[:, j]) % p for (i, j) in quad])  # 10 x r
    # QS and SN for every generator c in P^{s-1}(F_p)
    worstQ, worstL, cnt = 10, 4, 0
    for lead in range(s):
        ranges = [[0]] * lead + [[1]] + [range(p)] * (s - lead - 1)
        for c in itertools.product(*ranges):
            mu = (mus @ np.array(c, dtype=np.int64)) % p
            rq = rank_mod((Qev * mu) % p, p)
            rl = rank_mod((pts.T * mu) % p, p)
            worstQ = min(worstQ, rq); worstL = min(worstL, rl); cnt += 1
    # pairwise: every 2-dim subspace of generators -> dim of A (.) mu_{D'}  (check a sample)
    minpair = 99
    for _ in range(200):
        c1 = [rng.randrange(p) for _ in range(s)]; c2 = [rng.randrange(p) for _ in range(s)]
        if rank_mod(np.array([c1, c2]), p) < 2: continue
        m1 = (mus @ np.array(c1)) % p; m2 = (mus @ np.array(c2)) % p
        M = np.array([(pts[:, j] * m) % p for m in (m1, m2) for j in range(n)])
        minpair = min(minpair, rank_mod(M, p))
    print(f"p={p} s={s} k={k} seed={seed}: points r={r}, dim(A.mu_D)={d1} (n*s={n*s}), "
          f"min rank Sym2 over all {cnt} generators={worstQ} (QS needs 10), min rank X={worstL} (SN needs 4), "
          f"min pair dim (sample)={minpair} (P7 needs >=7)")

if __name__ == "__main__":
    p = int(sys.argv[1]); s = int(sys.argv[2]); k = int(sys.argv[3])
    for seed in range(int(sys.argv[4])):
        run(p, s, k, seed)
```
