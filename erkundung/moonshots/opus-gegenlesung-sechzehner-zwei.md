Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: zweiter Sechzehner-Anlauf (Astra)

Claude Code, Auftrag `opus-gegenlesung-sechzehner-zwei` (`erkundung/moonshots/auftrag-opus-gegenlesung-sechzehner-zwei.md`). Lesestand: `main` bei `12be8b0`. Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.

**Kennzeichnung.**
- *hergeleitet*: hier von Hand nachvollzogen oder neu hergeleitet.
- *nachgerechnet*: mit dem eigenen Programm `sz_own.py` (Anhang) kontrolliert, oder durch einen erneuten Lauf des genannten Prüfers.
- *übernommen*: aus der genannten Quelle, hier nicht neu abgesichert.

In Teil 2 steht nur Vermutetes.

**Kurznamen.**
- AZ = `erkundung/moonshots/astra-sechzehner-zwei.md` mit Ordner `astra-sechzehner-zwei/`
- AS = `erkundung/moonshots/astra-sechzehner.md` (erster Anlauf)
- OG = `erkundung/moonshots/opus-gegenlesung-starre-astra.md` (meine Gegenlesung des ersten Anlaufs)
- OV = `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`
- KP = `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`
- LF = `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` (Lemma F)
- Der Zeuge ist das Verfahren aus AZ §2 mit m = 176, r = 879.

## Urteile in Kürze

| Punkt | Urteil | Kern |
|---|---|---|
| (a) §1 | **trägt** | dim V = 2m − k und x_i = ⟨C_i, N(x)⟩ gelten für jede Pfadrelation. Gebraucht werden nur Brent und die Unabhängigkeit der Produkte. Nebenbei: x ↦ N(x) ist eine Bijektion vom Raum der Pfadrelationen auf A ⊗ X. |
| (b) Zeuge | **trägt mit Präzisierung** | Unabhängig nachgerechnet: ein gültiges binäres ⟨3,2,176⟩-Verfahren mit 879 unabhängigen Produkten, also k = 1. Es gilt dim V = 351, θ = 8, \|Ω\| = 197 und g = 0. Für jedes U ≠ 0 gilt f(U) ≤ 2 dim U − 1. V1′, V1 und V2 scheitern: α₂(e₃) = 1, τ = 1, λ = 1. Damit scheitert auch mein Vorschlag aus OG, Teil 2, Punkt 1, in jeder Lesart. Zur Präzisierung: Der Zeuge hat h\* = 60, n = 39 und n₀ = 35. Er liegt also weit weg von den Profilen, die h\* ≤ 1 haben. „widerlegt“ in der Tafel von AZ ist ein Statuswort, und den Status setzt Justus. |
| (c) §5 | **trägt mit Präzisierung** | Die Schritte 1 bis 3 sind richtig. Schritt 1 beruft sich auf die übernommene Aussage dim Kos = 3n (Lemma F und DIM). Für die dort gebrauchte Unabhängigkeit genügt aber ein direkter Schluss aus §1, den ich unten angebe. In Schritt 3 fehlt nur ein Zwischensatz: Ein Spann der Dimension ≤ 5 aus Produkten vom Rang ≤ 1 gäbe ein Verfahren mit fünf Produkten für 3×2 mal 2×1. |
| (d) §6 | **trägt mit Präzisierung** | b ≤ a + h\*, die Binarität von Kos bei Gleichheit und n₀ = n stimmen. Daraus folgt b ≤ a + h\* − 1. Auch a = d_Ω + q (bei g = 0) und die Einordnung in die Profile stimmen. Übernommen sind (K+) aus KP (gegengelesen, #1977) und h\* = m + k + g − 3n (s = 0 nach LF). Ergänzung: In der Klasse k = 1, g = 0, h\* ≤ 1 ist die Voraussetzung von §5 gleichwertig mit n₀ = n. Also erzwingt dort a ≤ 2 verdrehte Transporter, und a = h\* = 0 ist unmöglich. |
| (e) Kodierung | **trägt** | `run.sh` gibt Rückgabecode 0 und die Ausgabe ist bytegleich mit `reference.txt`. Der Vergleich steht jetzt im Prüfer selbst, die formale Lücke aus OG (g) ist damit geschlossen. Was der Bericht „nachgerechnet“ nennt, prüft der Code wirklich. a und u berechnet er über die Formel aus §5, nicht direkt. dim L = 187 habe ich direkt nachgerechnet. |

---

# Teil 1: Urteil

## (a) §1: dim V = 2m − k und die Zielidentität

**Hergeleitet, trägt.**

- *Blockform.* Eine Stelle hat linke Spalten p, q und rechte Zeilen vᵀ, uᵀ. Ihr Produkt hat die vier Blöcke (1,1) = p⊗v, (1,2) = p⊗u, (2,1) = q⊗v und (2,2) = q⊗u. Die Pfadabbildung schickt (b₁₁, b₁₂, b₂₁, b₂₂) auf (b₁₂, b₂₁, b₁₁ + b₁₂ + b₂₁ + b₂₂). Ihr Kern sind genau die Blockdiagonalen (N, N) mit verschwindenden Nebenblöcken.
- *Ziele im Produktspann.* Kontrahiert man den Matrixmultiplikationstensor auf der Ausgabeseite mit N ∈ A ⊗ X, so entsteht diag(N, N). Brent gibt also Σ_i ⟨C_i, N⟩ A_i ⊗ B_i = diag(N, N). Alle 3m Blockdiagonalen liegen damit im Produktspann. Bei r unabhängigen Produkten folgt dim V = r − 3m = 2m − k.
- *Zielidentität.* Für eine Pfadrelation x liegt Σ x_i A_i ⊗ B_i im Kern. Also ist N(x) = Σ x_i p_i⊗v_i = Σ x_i q_i⊗u_i. Aus der Unabhängigkeit folgt x_i = ⟨C_i, N(x)⟩, für jede Pfadrelation und nicht nur für Gruppenrelationen.
- *Nebenbei.* Der Raum R der Pfadrelationen hat die Dimension r − dim V = 3m. N: R → A ⊗ X ist injektiv, also bijektiv. Das benutze ich unten in (c) und (d).
- *Teilfamilien mit P_c = 0.* Ist p = 0, so verschwindet der Block (1,1). Ist q = 0, so verschwindet (2,2). Ist p = q, so ist (1,2) = (2,2), und (1,2) muss null sein. In allen drei Fällen ist N = 0, also x = 0. Die Formulierung „da der innere linke Faktor fest ist“ in AZ ist knapp, aber richtig gemeint.

## (b) §§2–4: der Zeuge

### Gültigkeit und Grundwerte

**Nachgerechnet** mit `sz_own.py`. Das Programm hat eine eigene Kodierung und benutzt numpy. Von AZ übernimmt es nur die Baudaten: die JSON-Datei, `LIFTS`, die Tafeln X und Y und die Masken von G.
- Der 79er selbst erfüllt den vollen Brent-Tensor ⟨3,2,16⟩ mit seinen eigenen Ausgaben aus der JSON-Datei.
- Am Zeugen habe ich die C_t aus dem Produktspann gelöst. Danach habe ich den **vollen** Brent-Tensor als Matrixprodukt kontrolliert, nicht nur die Zugehörigkeit der Ziele. Er stimmt. Alle C_t sind ≠ 0, der Produktrang ist 879, also k = 5·176 − 879 = 1.
- dim V = 351, (dim D_c) = (128, 126, 105), θ = 8, dim V₀ = 357, \|Ω\| = 197, \|Y\| = 682.
- **g = 0.** dim D(s) = 351 an zwei zufälligen Stellen s ∈ GF(2⁸) \ GF(4), mit den Saaten 1 und 2. Eine Spezialisierung kann den Rang nur senken, und 351 = dim V ist die obere Schranke. Das ist also ein Beweis, unabhängig von AZs Rechnung über F₄.
- dim W = 341, also u = 10. Direkt aus den C_t berechnet: dim L = 187 = \|Ω\| − u, und a = dim L − dim S = 187 − 177 = 10. Die beiden Identitäten aus §5 stimmen: \|Ω\| = m + k + g + a + u und 2 dim W − \|Y\| = a + g − u.
- Hier gilt u = a + g. Passend dazu ist W das Produkt seiner Projektionen: Σ dim π_c W = 121 + 121 + 99 = 341 = dim W, und \|Y_c\| = (220, 220, 242) = dim ker π_c|_W.

### Die beiden Relationen

**Nachgerechnet.**
- x (die acht X-Zeilen) und y (die vier Y-Zeilen) liegen in Λ. N(x) = (e₁ + e₂) ⊗ r₄ und N(y) = (e₁ + e₂ + e₃) ⊗ r₇.
- Astras G = G₀ + sG₁ ist an allen 879 Stellen ein Transporter (Koeffizientenvergleich bis s³). G r₄ = s e₁.
- γ = (1, 1, 1, 1, s, s, s, s) und E = (4, 5, 6, 7, 1, 1, 1, 1), wie in AZ §3.1.
- **Der Fehlerträger von G auf ganz Ω besteht genau aus diesen acht Zeilen.** Auf ihm ist der Rang der p × E, q × E gleich 2, der Rechtsspann hat Dimension 4 und f(U_x) = 7.

**Hergeleitet.**
- *V1′.* In Farbe 2 bei Punkt e₃ liegen die Zeilen 1, 5 und 7 mit γ = 1, s, s. Also ist α₂(e₃) = 1 ≠ 0.
- *V1.* ⟨[e₃]_×G, N(x)⟩ = (e₁ + e₂) · (e₃ × s e₁) = s. Also ist τ ≥ 1. Nachgerechnet an den Stellen s ist τ = 1.
- *V2.* Die Vierergitter-Identität aus §3.2 habe ich von Hand nachgeprüft. Mit Z(t) = A₀⊗B₀ + t·X + t²·D⊗R gilt s(Z(1) + Z(0)) + Z(s) + Z(0) = (s + s²)·D⊗R. Sie benutzt nur drei der vier Ecken. Die Gruppengleichungen gelten, weil auch die rechten Werte jeweils nur vom selben Bit abhängen. Also ist λ ≥ 1. Nachgerechnet ist λ = 1, mit b = 22.
- *Fehlerrang.* Die L_i(t) liegen in e₁^⊥ und haben schon bei t = 0 Rang 2. Generisch ist der Rang also genau 2. Nach AS §1 folgt Δ ≥ 2. Nachgerechnet: Δ ≥ 5 (Spezialisierung, untere Schranke) und Δ ≤ e₀ = 6.

### Lemma S und f(U) ≤ 2 dim U − 1

**Hergeleitet.** Das Zertifikat in §4 ist richtig.
- Aus T(V[U]) ⊆ U² und T|_V injektiv folgt f(U) ≤ 2 dim U.
- Jeder Gleichheitsraum liegt induktiv in jedem W_i. Die W_i fallen monoton.
- W_{i+1}^⊥ ist der Spann beider Komponenten von T(V[W_i])^⊥. Das gilt, weil (y, 0) ∈ Bild genau dann, wenn α·y = 0 für alle (α, β) im Annullator, und ebenso für (0, y) mit β.
- Alle Schritte vertragen Skalarerweiterung.
- `orthogonal` in `check.py` ist eine korrekte Rücksubstitution: Die Zeilen sind nach führendem Bit aufsteigend sortiert, und das Umschalten des führenden Bits stört keine frühere Zeile.

**Nachgerechnet** mit eigener Implementierung derselben Kontraktion (Plätze 1, 2, 9 und 1, 3, 6):
- T ist injektiv auf V.
- Die Folge der Dimensionen ist 176, 174, 162, 113, 44, 8, 0, wie in AZ.
- f(U_x) = 7 bei dim U_x = 4 (Gleichheit in 2j − 1) und f(U_y) = 3 bei dim U_y = 3.
- 300 zufällige Spanne rechter Werte (Dimension 1 bis 6): Der größte Wert von f(U) − 2 dim U ist −1.

**Hergeleitet (Einordnung).**
- In OG habe ich die Filterform f(U) ≤ 2j − k + 1 aus B-040 abgeleitet. B-040 (24m + 7 ≤ 5R) gibt R(m′) ≥ 5m′ − 1 aber nur für m′ ≤ 12. Für die Gegenlesung spielt das keine Rolle: Der Zeuge erfüllt sogar die schärfste Form 2j − k = 2j − 1, die man mit der Induktionsannahme R(m′) = 5m′ erhielte.
- Mein Vorschlag in OG, Teil 2, Punkt 1 lautete: Lemma S mit k ≥ 1 ⇒ α = 0, τ = λ = 0. Er scheitert am Zeugen, ebenso der lokale Satz „Fehlerrang ≥ 2 ⇒ f(U) > 2j für den Rechtsspann des Fehlerträgers“. Der Fehlerträger ist genau U_x, und dort ist f = 7 < 8. Bei f(U) ≤ 2j − 1 für alle U scheitert der lokale Satz in jeder Lesart.

### Präzisierung: Wie weit der Zeuge von der Zielklasse liegt

**Nachgerechnet** (an zwei zufälligen Stellenpaaren gleich; der Spezialisierungsrang gibt für n nur die obere Schranke):

| Größe | Zeuge | Profile E₁₁, C₁₂, 14.7, 15.9 |
|---|---|---|
| m, k, g | 176, 1, 0 | 11–15, 1, 0 |
| n, n₀ | 39, 35 (also verdreht) | 4 oder 5, n₀ unbekannt |
| dim Kos, h\* | 117 = 3n, 60 = m + k + g − 3n | h\* ∈ {0, 1} |
| θ, a, u, b, Δ | 8, 10, 10, 22, 5 oder 6 | θ ≥ 1, Rest offen |
| 6n₀ gegen 2m − k | 210 < 351 | — |

- Die Gleichung h\* = m + k + g − 3n (s = 0) gilt am Zeugen, ebenso dim Kos = 3n und die Unabhängigkeit der 3n₀ Kreuzmultiplikationen konstanter Transporter (Rang 105).
- Der Zeuge ist der erste mir bekannte Testfall mit k = 1, θ ≥ 1 und verdrehten Transportern. OV hatte festgehalten, dass alle Testverfahren mit Verdrehung k ≤ 0 haben.
- Der Zeuge ist auch kein Minimalverfahren. Die elf Blöcke allein haben 869 Produkte (übernommen aus AZ §6, Arithmetik nachgeprüft).

## (c) §5: der Preis konstanter Transporter

**Zählung, hergeleitet, trägt.**
- Die Projektion der Pfadrelationen auf Ω ist der Kern von K^Ω → V/W. Diese Abbildung ist surjektiv, also hat der Kern die Kodimension u. Nach (a) ist er das Bild von A ⊗ X unter N ↦ (⟨C_i, N⟩)_{i∈Ω}, mit Rang dim L.
- Daraus folgen \|Ω\| = m + k + g + a + u und 2 dim W − \|Y\| = a + g − u.
- Jede Y-Stelle fehlt genau eine Farbe, da p = q = 0 bei unabhängigen Produkten nicht vorkommt. Nach (a) sind die Pfade mit P_c = 0 unabhängig. Daraus folgen \|Y\| ≤ 3 dim W − Σ dim π_c W ≤ 2 dim W, also u ≤ a + g. Bei Gleichheit ist W das Produkt seiner Projektionen.
- Mit V statt W folgt ebenso θ ≤ g + a + u.

**Konstante Transporter, hergeleitet.**
- Ω: Gu ∈ {0, p}, Gv ∈ {0, q} und G(u + v) ∈ {0, p + q}. Das erzwingt einen gemeinsamen Faktor η.
- Y: Beide rechten Werte gehen in die Richtung des einzigen Punktes ≠ 0. Ist P_c = 0, so ist die Farbe c leer, aber U_c ist die Summe der beiden anderen.
- 𝒢₀ ⊗ K liegt in den Transportern.

**Schritt 1, trägt mit Präzisierung.**
- Annullator (w_j) ⇒ Z = Σ [w_j]_×G_j hat ⟨Z, p_i⊗v_i⟩ = 0 an jeder Stelle. Auf Ω folgt das aus η_j·w_j·(p × q) mit der Annullatorbedingung. Auf Y folgt es, weil G_j v ∥ P und P·(w × P′) = 0 für P′ ∥ P.
- Mit der Bijektion aus (a) folgt Z = 0.
- Für „Z = 0 ⇒ w_j = 0“ beruft sich AZ auf dim Kos = 3n (übernommen: LF gibt s = 0, OV §0 gibt h\* = m + k + g − 3n + s). **Präzisierung (hergeleitet): Das geht direkt.**
  - Z = 0 ergibt an jeder Ω-Stelle ω_i := Σ_j η_j(i)·w_j mit ω_i × p = 0 und ω_i × q = 0, also ω_i = 0.
  - Spannen die η(i), i ∈ Ω, ganz H₀, so folgt w = 0.
  - Andernfalls gibt es einen konstanten Transporter G ≠ 0 mit Gu = Gv = 0 auf ganz Ω. Für jedes w paart dann [w]_×G null mit allen p_i⊗v_i, also nach (a) mit ganz A ⊗ X. Also ist [w]_×G = 0 für alle w, und damit G = 0. Widerspruch.
  - §5 braucht damit keinen übernommenen Eingang. §6 braucht dim Kos = 3n für **alle** Transporter weiterhin (siehe (d)).

**Schritt 2, hergeleitet, trägt.**
- Die Kanalsumme einer Stelle ist p⊗v + q⊗u. Auf Ω wird daraus (pqᵀ + qpᵀ) ⊗ η: symmetrisch mit Diagonale null. Über Λ²A ≅ A (p ∧ q ↦ p × q) spannen diese Bilder nach Schritt 1 ganz Alt ⊗ H₀, mit Dimension 3n₀.
- Auf Y ist die Kanalsumme P⊗U_c und ihr Bild PPᵀ ⊗ h. Dessen Diagonale ist P ⊗ h = F U_c, weil P binär ist.
- Die Diagonalabbildung Sym → A ist in Charakteristik 2 linear, mit Kern Alt. Also gilt 3n₀ + dim⟨F U_c⟩ ≤ dim V = 2m − k.
- Nachgerechnet am Zeugen: dim⟨F U_c⟩ = 105 ≤ 246.

**Schritt 3, hergeleitet, trägt mit Präzisierung.**
- (id ⊗ ξ) der Kanalsumme tötet W.
- Auf Ω ergibt sich p(q·Bη) + q(p·Bη) = (p × q) × Bη, wegen (a × b) × c = b(a·c) + a(b·c) in Charakteristik 2.
- Nach Schritt 1 spannen diese Bilder ⟨z × Bh⟩, mit Dimension ≥ 2. Für Bh = w ≠ 0 ist das schon w^⊥. Daraus folgt u ≥ 2.
- Bei a + g ≤ 2 ist u = a + g = 2 und W ein Produkt. Also tötet ξ jeden Kanal von W, und der kanalweise projizierte Pfadraum hat Dimension ≤ 2.
- Die Projektion mit ξ ist ein gültiges Verfahren für 3×2 mal 2×1. Man setzt B = b·yᵀ, wo y der Vektor von ξ ist, und liest die Ausgabe mit einem z mit yᵀz = 1. Der Kern seiner Pfadabbildung hat Dimension 3. Also hat der Spann der projizierten Produkte Dimension ≤ 5.
- **Fehlender Zwischensatz:** Dieser Spann wird von Elementen vom Rang ≤ 1 erzeugt. Eine Basis daraus berechnet alle Ausgaben, also gäbe es ein Verfahren mit fünf Produkten. Die Abflachung von ⟨3,2,1⟩ nach der linken Matrix ist injektiv, also ist der Rang 6. Widerspruch.
- Mit diesem Zwischensatz trägt das Ergebnis: **6n₀ > 2m − k ⇒ u ≥ 2, a + g ≥ 3.**

**Nachgerechnet am Zeugen:** Die Voraussetzung gilt dort nicht (210 < 351). §5 sagt über ihn also nichts, im Einklang mit a = 10.

## (d) §6: Folgerung für die Gruppenpaarung

**Hergeleitet, trägt.**
- **b ≤ a + h\*.** Λ → L\* über N ist injektiv: Nach (a) ist x_i = ⟨C_i, N(x)⟩, und der Träger liegt in Ω. Unter V1 liegt Kos ⊆ S(s) ⊆ L_K im Annullator des Bildes, und dieser hat die Dimension dim L − b. Also ist dim S − h\* ≤ dim S + a − b.
- **Binarität bei Gleichheit.** Dann ist Kos = Ann_{L_K}(N(Λ_K)), und L und N(Λ) sind binär. Also ist Kos = (binärer Annullator) ⊗ K.
  - Eine binäre Matrix Y ∈ S(s) erfüllt ⟨Y, p⊗u⟩ + s⟨Y, p⊗v + q⊗u⟩ + s²⟨Y, q⊗v⟩ = 0. Durch Koeffizientenvergleich annulliert sie alle drei Kanäle. Das gilt dann auch für die K-Linearkombinationen.
  - Für [w]_×G gilt ⟨[w]_×G, P⊗U⟩ = w · (GU × P). Verschwindet das für alle w, so ist GU × P = 0, für jede Farbe.
  - Das System ist binär, also sind die Transporter 𝒢₀ ⊗ K und n = n₀.
- **3n = m + 1 − h\*** bei k = 1, g = 0. Übernommen: h\* = m + k + g − 3n + s (Fables Definition, OV §0), s = 0 für jedes binäre Verfahren (LF, F2). Am Zeugen nachgerechnet.
- **b ≤ a + h\* − 1 für a ≤ 2.** Bei h\* ≤ 1 ist 6n ≥ 2m > 2m − 1. Gleichheit gäbe n₀ = n und nach §5 a ≥ 3. Die Folgerungen „a ≤ 1, h\* ≤ 1 ⇒ b ≤ h\*“ und „a ≤ 1, b ≥ 2 ⇒ h\* ≥ 2“ stimmen. Dabei kommt V1 bei a ≤ 1 aus Δ ≤ a (AS §3, gegengelesen in OG (e)).
- **a = d_Ω + q.**
  - In KP ist U = K′ ∩ F^Ω mit K′ = ker Γ. Also ist dim U = \|Ω\| − dim L, und das ist Astras u.
  - Bei g = 0 ist S = K′ (KP §4), also ρ_J = 3m − (r − 3m) = m + k. Dann gilt d_Ω + q = \|Ω\| − u − (m + k) = a.
  - Das passt zur Ω-Identität von KP, \|Ω\| = ρ_J + u + d_Ω + q, und zu dim M_{Y,0} = g + d_Ω + q − u, also Astras 2 dim W − \|Y\|.
  - Die Identität ist nur bei g = 0 belegt. Mehr wird nicht gebraucht.
- **Profile.** (K+) ist übernommen: ρ_H > 0, g = 0 ⇒ ρ_H < d_Ω + q (KP §4, gegengelesen #1977). Mit k_H ≤ m folgt: a ≤ 1 ⇒ ρ_H = 0 ⇒ k_H = 3n ≤ m.
  - E₁₁ (m = 11, n = 4) und 14.7 (m = 14, n = 5) haben 3n = m + 1. Dort ist a ≥ 2.
  - C₁₂ und 15.9 haben 3n = m. Dort gelten k_H = m und b ≤ h\* = 1.
  - Bei θ ≥ 2 und a ≤ 1 folgt aus θ ≤ a + u ≤ 2a, dass θ = 2 und u = a = 1. Dafür braucht es nur die Zählung aus §5.

**Ergänzung (hergeleitet), wichtig für Teil 2.**
- In der Klasse k = 1, g = 0, h\* ≤ 1 ist 3n = m + 1 − h\*. Die Bedingung 6n₀ > 2m − 1 ist dort gleichwertig mit 3n₀ ≥ m, also mit 3(n − n₀) ≤ 1 − h\*, also mit **n₀ = n**.
- §5 sagt dort also genau: **Ein unverdrehtes Verfahren hat a ≥ 3 und u ≥ 2.** Umgekehrt erzwingt a ≤ 2 verdrehte Transporter (n > n₀).
- Bei n = n₀ gilt V1 ohnehin. Nach OV R3 (übernommen) paart Λ null mit Kos(𝒢₀ ⊗ K), und das ist dann ganz Kos.
- Am Gleichheitsfall b = a + h\* = 0: Mit a ≤ 1 gilt V1, Gleichheit erzwingt n₀ = n, und §5 verlangt dann a ≥ 3. **a = h\* = 0 ist bei k = 1, g = 0 also unmöglich.** AZ nennt nur den Fall b ≥ 1.

## (e) Kodierung (Stichprobe)

**Nachgerechnet und gelesen.** `run.sh` gibt Rückgabecode 0 in unter einer Sekunde. Die Ausgabe ist bytegleich mit `reference.txt`. Der Prüfer vergleicht sie vor der Ausgabe selbst und bricht sonst mit `ValueError` ab, also mit Rückgabecode ≠ 0.

Geprüft habe ich, dass der Code tut, was AZ sagt:
- *Brent:* Alle 528 Zielscheiben werden durch Elimination dargestellt, und die Darstellung wird zurückmultipliziert. Bei r unabhängigen Produkten ist das gleichwertig mit Brent. Die Kodierung (p, v) mit (q, u) entspricht A[:, a]·B[a, :] mit den Zeilen (v, u) der JSON-Datei. „all outputs nonzero“ wird über die Vereinigung der Koeffizientenmasken geprüft, was bei Eindeutigkeit korrekt ist.
- *Transporter:* alle vier Koeffizienten von (p + sq) × G(u + sv), an allen Stellen.
- *Relation x:* Gruppengleichungen samt Ω-Test, N(x), G r₄ = s e₁, die Zerlegung in γ und E (erzwingt γ = 1 auf vier und γ = s auf vier Zeilen), die Fehlerliste, Fehlerrang 2 in e₁^⊥, Rechtsspann 4 und Pfadrang 7.
- *Relation y:* Gruppengleichungen, N(y) und die Gitterform jeder Zeile.
- *g = 0:* Der Rang über F₄ wird über die Verdopplung (d, e), (e, d + e) gerechnet. Das ist richtig, weil s·(d + se) = e + s(d + e) bei s² = s + 1.
- *Teilraumschranke:* siehe (b). Die Schleife endet nur bei dim 0 oder mit einem Fehler.
- *Gegenproben:* Eine Stelle wird aus x entfernt, das scheitert an „group“. Die doppelte Maske 259 scheitert an „contraction“. Beide Zurückweisungen werden verlangt.

**Präzisierung.**
- α₂(e₃) = 1, der Paarungswert s und λ ≥ 1 werden nicht berechnet. Sie folgen von Hand aus geprüften Daten, und AZ kennzeichnet sie als hergeleitet.
- u und a gibt der Prüfer über |Ω| − u − (3m − dim V) aus. Das setzt dim L = \|Ω\| − u und g = 0 voraus. Ich habe dim L = 187 direkt aus den C_t berechnet.

---

# Teil 2: Was sich ergibt (vermutet)

1. **Die naheliegende Zusatzannahme ist h\* ≤ 1, und der eigentliche Knoten ist die Verdrehung.**
   - Der Zeuge erfüllt jede Form von Lemma S. Er verletzt aber h\* ≤ 1 deutlich (h\* = 60).
   - Diese Bedingung gilt in allen sechs Profilen. Sie ist genau die Stelle, an der kleines m über DIM eingeht.
   - Direkte Summen von 79ern auf getrennten rechten Koordinaten haben additives m, k, g und n (hergeleitet: ein Transporter zerfällt blockweise). Der 79er hat θ = 0, n = n₀ = 5 und damit h\* = m + k + g − 3n = 2 (nachgerechnet, mit s = 0 übernommen). Also ist dort h\* = 2 je Block. Jede Bauweise aus solchen Summen liegt weit weg von h\* ≤ 1.
   - Nach (d), Ergänzung, ist die Lage in der Klasse k = 1, g = 0, h\* ≤ 1 übersichtlich:
     - unverdreht ⇒ V1, a ≥ 3 und u ≥ 2;
     - a ≤ 2 ⇒ verdreht.
   - Nächste Frage: Lassen k = 1, g = 0 und h\* ≤ 1 überhaupt verdrehte Transporter zu? Etwa so: „n − n₀ ≥ 1 ⇒ h\* ≥ 2“, oder eine Schranke h\* ≥ c·(n − n₀).
   - Der alte Zeuge (n − n₀ = 1, h\* = 1) hat k = −28 und g = 26. Er widerspricht also nicht.
   - Ohne Verdrehung entfiele der ganze Zweig a ≤ 2, und mit ihm die Unterfälle von C₁₂ und 15.9 aus §6.

2. **V2 aus dem Weg nehmen und nur mit V1 rechnen.**
   - Das Vierergitter aus AZ §3.2 erzeugt λ ≥ 1 mit vier Ω-Stellen über einem dreidimensionalen Rechtsraum (f = 3). Kein Lemma-S-Filter kann das verbieten.
   - §6 braucht V2 nicht.
   - Zusammen mit OV R2 (b ≥ 2 + 2l + σ₃ − e_tot, übernommen) bleibt in C₁₂ und 15.9 bei a ≤ 1 die Bedingung e_tot ≥ 1 + 2l + σ₃.
   - Für den Weg über die Gruppenpaarung liegen die Hängestellen also beim Defekt e_tot und beim Zweig a ≥ 2, nicht bei λ.
   - Ob Gitter in Verfahren mit h\* ≤ 1 vorkommen, wäre eine billige Testfrage am Zeugen und an Varianten.

3. **Breitenprojektion mehrfach anwenden.**
   - §5 benutzt einen einzigen Funktionalvektor ξ und den Rang 6 von ⟨3,2,1⟩. Der Raum der zulässigen ξ hat mindestens die Dimension 6n₀ − 2m + k. Die Abbildung von der Linearform auf ξ ist injektiv, denn Schritt 3 gibt ξ ≠ 0.
   - In der Klasse k = 1, g = 0, unverdreht, ist das 3 − 2h\*. Bei h\* = 0 (E₁₁, 14.7, 14.8) gibt es also drei unabhängige ξ.
   - Vermutung: Projiziert man auf Breite zwei oder drei und vergleicht mit R(⟨3,2,2⟩) = 11 und R(⟨3,2,3⟩) = 15, so folgt eine stärkere Schranke für u, und damit für a = d_Ω + q, als u ≥ 2. Das Werkzeug hängt nicht an m. Es braucht nur Brent und kleine bekannte Ränge.
   - Die Hürde ist dieselbe wie in Punkt 1: Es greift nur im unverdrehten Fall.

**Zur Frage des Auftrags.** Die Gruppenpaarung lohnt sich nach meiner Einschätzung nur noch, wenn man sie um die Verdrehung n − n₀ herum ordnet. Mit Lemma S allein ist V1 nicht zu haben, das zeigt der Zeuge. Das wertvollste neue Werkzeug ist §5. Es trennt in der Profilklasse sauber zwischen verdreht und unverdreht. Ein Zugang, der die Verdrehung direkt angreift, etwa über die Fehler E und den Fehlerrang Δ, scheint mir aussichtsreicher als ein weiterer Anlauf auf V1 oder V2.

---

## Offenlegung und Verbrauch

**Gelesen:**
- `CLAUDE.md` und der Auftrag. Von `PROTOKOLL.md` den Kopf, von `STATUS.md` den Kopf und die Zeile zu B-040. Der Auftrag liegt außerhalb der Stufen.
- AZ ganz, mit `check.py`, `run.sh` und `reference.txt`; `versuche/V-ASZ-astra-sechzehner-zwei.md`; `auftrag-astra-sechzehner-zwei.md`.
- AS ganz; OG: Tafel, Teil 1B, Teil 2 und `astra_own.py`.
- OV §0 bis §3 und Teile der Tafel; LF: Kurzantwort, Tabelle, §§1–3.1; KP: Kopf, Notation und §4.
- Die JSON-Datei des 79ers.

**Projektgedächtnis:** Mir wurde nichts eingeblendet.

**Verbrauch:** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit insgesamt etwa zwei Minuten, jeder Lauf unter 40 Sekunden.

## Anhang: eigenes Programm

`sz_own.py` braucht Python 3 und numpy. Aufruf aus beliebigem Verzeichnis mit der Wurzel des Repos als erstem Argument:

    python3 -I sz_own.py <repo> 1          # Zeuge, Saat 1
    python3 -I sz_own.py <repo> 2          # Zeuge, Saat 2 (gleiche Werte, andere Stellen s, t)
    python3 -I sz_own.py <repo> 1 base79   # nur der 79er

Die allgemeinen Größen werden durch Einsetzen zufälliger s, t ∈ GF(2⁸) \ GF(4) bestimmt.
- dim D(s) = 351 ist dabei beweisend.
- Für Δ und rang(D(s) + N(Λ)) ist der Spezialisierungsrang eine untere Schranke.
- Für n ist er nur eine obere Schranke. Hier stimmen vier Stellen überein.

Ausgabe mit Saat 1:

```
base79 Brent ok True
lift rank 7
r 879 k=5m-r 1
product rank 879
full Brent tensor ok True all C_t nonzero True
dimV 351 dimD [128, 126, 105] theta 8 dimV0 357 |Omega| 197 |Y| 682
dimW 341 u 10 dimL 187 |Omega|-u 187
dim pi_c W [121, 121, 99] sum 341
|Y_c| (missing colour c) [220, 220, 242]
s0 36 t0 147 dim D(s) 351 g 0 Delta 5 e0 6
a = dimL - dimS 10  |Omega| = m+k+g+a+u ? True  2dimW-|Y| = a+g-u ? True
n (at s0) 39 n (at t0) 39 n0 35
dim Kos 117 3n 117 dim S 177 h* 60  h* = m+k+g-3n ? True
rank of cross-multiplications of binary constant transporters 105 3n0 105
b 22 lambda 1 tau 1  b <= a+h* ? True
x in Lambda True  y in Lambda True
N(x) = (e1+e2) r4 ? True  N(y) = (e1+e2+e3) r7 ? True
Astra G is a transporter on all rows True
alpha_2(e3) for x as (const, s-coeff) [1, 0]
G r4 =  [0 0 0] + s [1 0 0]
error support of G on Omega: 8 rows; inside x: 8
rank of span of p x E, q x E over error support 2
right span dim of whole error support 4
U_x dim 4 f(U_x) 7
U_y dim 3 f(U_y) 3
T injective on V True
equality-space dims [176, 174, 162, 113, 44, 8, 0]
random spans: max f(U) - 2 dim U = -1
gamma on x rows (const,s): [(1, 0), (1, 0), (1, 0), (1, 0), (0, 1), (0, 1), (0, 1), (0, 1)]
E on x rows: [4, 5, 6, 7, 1, 1, 1, 1]
6 n0 = 210  2m-k = 351  u = 10  a+g = 10
dim span F U_c over Y 105  bound 2m-k-3n0 = 246
```

Ausgabe mit `base79`:

```
m 16 r 79 k 1 dimV 31 theta 0 e0 0 g 0 Delta 0 |Om| 17 u 0 a 0 n 5 n0 5 h* 2
```

### `sz_own.py`

```python
# Independent re-check of the second Astra witness (m=176, r=879).
# Own encoding with numpy over GF(2) and GF(2^8); only the construction data
# (base JSON, LIFTS, X, Y, G masks) is taken from the report.
import json, sys, random
import numpy as np

ROOT = sys.argv[1]
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = random.Random(SEED)
M = 176

# ---------------- GF(2) linear algebra ----------------
def rref2(Mx):
    A = (np.array(Mx, dtype=np.uint8) & 1).copy()
    rows, cols = A.shape
    piv = []
    r = 0
    for c in range(cols):
        if r == rows: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]
        if k != r: A[[r, k]] = A[[k, r]]
        mask = A[:, c].copy(); mask[r] = 0
        idx = np.nonzero(mask)[0]
        if len(idx): A[idx] ^= A[r]
        piv.append(c); r += 1
    return A[:r], piv

def rank2(Mx):
    if len(Mx) == 0: return 0
    return len(rref2(Mx)[1])

def null2(Mx, n):
    """basis of {x in F2^n : Mx @ x = 0}"""
    if len(Mx) == 0: return np.eye(n, dtype=np.uint8)
    R, piv = rref2(Mx)
    free = [j for j in range(n) if j not in set(piv)]
    B = np.zeros((len(free), n), dtype=np.uint8)
    for i, f in enumerate(free):
        B[i, f] = 1
        for r, pc in enumerate(piv):
            B[i, pc] = R[r, f]
    return B

# ---------------- GF(256) ----------------
EXP = [0]*512; LOG = [0]*256
# generator 3 for the AES polynomial 0x11B
def mul_slow(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 0x100: a ^= 0x11B
    return r
x = 1
for i in range(255):
    EXP[i] = x; LOG[x] = i
    x = mul_slow(x, 3)
for i in range(255, 512): EXP[i] = EXP[i-255]
MUL = np.zeros((256, 256), dtype=np.uint8)
for a in range(1, 256):
    for b in range(1, 256):
        MUL[a, b] = EXP[LOG[a] + LOG[b]]
INV = np.zeros(256, dtype=np.uint8)
for a in range(1, 256): INV[a] = EXP[255 - LOG[a]]
assert all(mul_slow(a, int(INV[a])) == 1 for a in range(1, 256))

def rref256(Mx):
    A = np.array(Mx, dtype=np.uint8).copy()
    rows, cols = A.shape
    piv = []; r = 0
    for c in range(cols):
        if r == rows: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r] = MUL[INV[A[r, c]], A[r]]
        col = A[:, c].copy(); col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            A[idx] ^= MUL[col[idx][:, None], A[r][None, :]]
        piv.append(c); r += 1
    return A[:r], piv

def rank256(Mx):
    if len(Mx) == 0: return 0
    return len(rref256(Mx)[1])

def null256(Mx, n):
    R, piv = rref256(Mx)
    ps = set(piv)
    free = [j for j in range(n) if j not in ps]
    B = np.zeros((len(free), n), dtype=np.uint8)
    for i, f in enumerate(free):
        B[i, f] = 1
        for r, pc in enumerate(piv):
            B[i, pc] = R[r, f]
    return B

# ---------------- optional: the 79er alone ----------------
if len(sys.argv) > 3 and sys.argv[3] == "base79":
    js = json.load(open(ROOT + "/erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json"))
    M=16
    rows=[]; Cs=[]
    for t in js["products"]:
        A = np.array([[int(c) for c in row] for row in t["u"]], dtype=np.uint8)
        B = np.array([[int(c) for c in row] for row in t["v"]], dtype=np.uint8)
        C = np.array([[int(c) for c in row] for row in t["w"]], dtype=np.uint8)
        rows.append((A[:,0].copy(),A[:,1].copy(),B[1].copy(),B[0].copy())); Cs.append(C.reshape(-1))
    r=len(rows); k=5*M-r
    pA=np.array([x[0] for x in rows]); qA=np.array([x[1] for x in rows]); uB=np.array([x[2] for x in rows]); vB=np.array([x[3] for x in rows])
    Cco=np.array(Cs)
    def outer(P,U): return (P[:,None]*U[None,:]).reshape(-1)%2
    Z=np.array([np.concatenate([outer(p,u),outer(q,v),outer(p^q,u^v)]) for p,q,u,v in rows])
    dimV=rank2(Z); dimD=[rank2(Z[:,3*M*c:3*M*(c+1)]) for c in range(3)]
    dimV0=rank2(np.concatenate([Z[:,3*M*c:3*M*(c+1)] for c in range(3)]))
    Om=[t for t in range(r) if pA[t].any() and qA[t].any() and (pA[t]^qA[t]).any()]; Yi=[t for t in range(r) if t not in set(Om)]
    dimW=rank2(Z[Yi]); u_=dimV-dimW; dimL=rank2(Cco[Om])
    s0=37; t0=201
    def lin(P,Q,s): return (P^MUL[s,Q]).astype(np.uint8)
    def Dg(s):
        L=lin(pA,qA,s); R=lin(uB,vB,s); return MUL[L[:,:,None],R[:,None,:]].reshape(r,-1)
    Ds=Dg(s0); Dt=Dg(t0); rDs=rank256(Ds); Delta=rank256(np.concatenate([Ds,Dt]))-rDs
    g=dimV-rDs; a_=dimL-(3*M-rDs)
    def crossmat(l): return np.array([[0,l[2],l[1]],[l[2],0,l[0]],[l[1],l[0],0]],dtype=np.uint8)
    def teq(s):
        L=lin(pA,qA,s); R=lin(uB,vB,s); E=[]
        for t in range(r):
            X=crossmat(L[t])
            for a in range(3): E.append(MUL[X[a][:,None],R[t][None,:]].reshape(-1))
        return np.array(E,dtype=np.uint8)
    Gb=null256(teq(s0),3*M); n=len(Gb)
    E0=[]
    for t in range(r):
        for P,U in ((pA[t],uB[t]),(qA[t],vB[t]),(pA[t]^qA[t],uB[t]^vB[t])):
            X=crossmat(P)
            for a in range(3): E0.append((X[a][:,None]*U[None,:]).reshape(-1)%2)
    n0=len(null2(np.array(E0),3*M))
    print("m",M,"r",r,"k",k,"dimV",dimV,"theta",sum(dimD)-dimV,"e0",dimV0-rDs,"g",g,"Delta",Delta,"|Om|",len(Om),"u",u_,"a",a_,"n",n,"n0",n0,"h*",M+k+g-3*n)
    sys.exit(0)

# ---------------- construction ----------------
def bitsvec(x, n):
    return np.array([(x >> i) & 1 for i in range(n)], dtype=np.uint8)

js = json.load(open(ROOT + "/erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json"))
base = []
for t in js["products"]:
    A = np.array([[int(c) for c in row] for row in t["u"]], dtype=np.uint8)  # 3x2
    B = np.array([[int(c) for c in row] for row in t["v"]], dtype=np.uint8)  # 2x16
    C = np.array([[int(c) for c in row] for row in t["w"]], dtype=np.uint8)  # 3x16
    base.append((A, B, C))
assert len(base) == 79
# validate base 79 directly: sum_t A_t[i,a] B_t[b,j] C_t[i',j'] = d_ab d_ii' d_jj'
T = np.zeros((3, 2, 2, 16, 3, 16), dtype=np.int64)
for A, B, C in base:
    T += np.einsum('ia,bj,kl->iabjkl', A, B, C)
T %= 2
ref = np.einsum('ik,ab,jl->iabjkl', np.eye(3, dtype=np.int64), np.eye(2, dtype=np.int64), np.eye(16, dtype=np.int64))
print("base79 Brent ok", bool((T == ref).all()))

LIFTS = [
    "b064 7370 b129 916e 2860 804f 6481 8c84 4016 9b0b 2fd5",
    "6bef 7d60 cfeb 9849 e836 255c 1eac 50ef e113 d4cc f7ef",
    "a00a cc24 42f3 bdb7 365d a363 7bc5 eed5 3ebb 88f2 e631",
    "3191 ce77 bb5c 172a cd19 1a31 63a9 b99c 93c3 25a5 c5cf",
    "3180 bf13 ad9c bb30 49dd 65ea cd82 149c 1732 13ec 4629",
    "4791 bc99 a998 381e d544 9d87 0da4 f2fd 87f3 7480 1a4b",
    "7c01 4d88 d36f 6864 d21c f176 1fe3 46b2 6a28 a66c f4ed",
]
lift = []
for line in LIFTS:
    v = np.zeros(M, dtype=np.uint8)
    for blk, h in enumerate(line.split()):
        v[16*blk:16*blk+16] = bitsvec(int(h, 16), 16)
    lift.append(v)
lift = np.array(lift)
print("lift rank", rank2(lift))
Xr = [(1,4,1,3), (1,5,10,0), (1,6,6,0), (1,7,14,0), (1,4,0,2), (1,5,3,9), (2,4,15,1), (2,5,15,9)]
Yr = [(2,1,1,2), (2,6,1,6), (5,1,5,2), (5,6,5,6)]

rows = []  # (p,q,u,v) as numpy vectors; A=[p q], B rows = (v,u)
for blk in range(11):
    for idx, (A, B, C) in enumerate(base):
        if (blk, idx) in ((0, 4), (1, 14)): continue
        v = np.zeros(M, dtype=np.uint8); u = np.zeros(M, dtype=np.uint8)
        v[16*blk:16*blk+16] = B[0]; u[16*blk:16*blk+16] = B[1]
        rows.append((A[:, 0].copy(), A[:, 1].copy(), u, v))
def comb(mask, vecs):
    out = np.zeros(M, dtype=np.uint8)
    for i in range(len(vecs)):
        if (mask >> i) & 1: out ^= vecs[i]
    return out
nold = len(rows)
for (P, Q, um, vm) in Xr:
    rows.append((bitsvec(P, 3), bitsvec(Q, 3), comb(um, lift[:4]), comb(vm, lift[:4])))
for (P, Q, um, vm) in Yr:
    rows.append((bitsvec(P, 3), bitsvec(Q, 3), comb(um, lift[4:]), comb(vm, lift[4:])))
r = len(rows)
print("r", r, "k=5m-r", 5*M - r)
pA = np.array([x[0] for x in rows]); qA = np.array([x[1] for x in rows])
uB = np.array([x[2] for x in rows]); vB = np.array([x[3] for x in rows])

# ---------------- Brent (own encoding) ----------------
Aall = np.stack([pA, qA], axis=2)          # r x 3 x 2
Ball = np.stack([vB, uB], axis=1)          # r x 2 x M  (row a' of B)
Pm = np.einsum('tia,tbj->tiabj', Aall, Ball).reshape(r, -1) % 2   # r x (3*2*2*M)
print("product rank", rank2(Pm))
# targets: for output (i,j): sum_a E_{ia} (x) E_{aj}
tgt = np.zeros((3*M, 3*2*2*M), dtype=np.uint8)
for i in range(3):
    for j in range(M):
        for a in range(2):
            tgt[i*M+j, ((i*2+a)*2+a)*M + j] = 1
# solve x Pm = tgt: augment [Pm^T | tgt^T] and reduce
aug = np.concatenate([Pm.T, tgt.T], axis=1)   # (12M) x (r + 3M)
R, piv = rref2(aug)
assert all(p < r for p in piv), "target outside product span"
Cco = np.zeros((r, 3*M), dtype=np.uint8)      # C_t flattened (i,j)
# with Pm.T full column rank r and rref: pivot rows give unique solution
for rr, pc in enumerate(piv):
    Cco[pc] = R[rr, r:]
full = (Pm.T.astype(np.int64) @ Cco.astype(np.int64)) % 2
print("full Brent tensor ok", bool((full == tgt.T).all()), "all C_t nonzero", bool(Cco.any(axis=1).all()))

# ---------------- paths and counts ----------------
def outer(P, U):  # 3 x M flattened
    return (P[:, None] * U[None, :]).reshape(-1) % 2
Z = np.array([np.concatenate([outer(p, u), outer(q, v), outer(p ^ q, u ^ v)]) for p, q, u, v in rows])
dimV = rank2(Z)
dimD = [rank2(Z[:, 3*M*c:3*M*(c+1)]) for c in range(3)]
dimV0 = rank2(np.concatenate([Z[:, 3*M*c:3*M*(c+1)] for c in range(3)], axis=0))
Om = [t for t in range(r) if pA[t].any() and qA[t].any() and (pA[t] ^ qA[t]).any()]
Yi = [t for t in range(r) if t not in set(Om)]
print("dimV", dimV, "dimD", dimD, "theta", sum(dimD) - dimV, "dimV0", dimV0, "|Omega|", len(Om), "|Y|", len(Yi))
dimW = rank2(Z[Yi]); u_ = dimV - dimW
dimL = rank2(Cco[Om])
k = 5*M - r
print("dimW", dimW, "u", u_, "dimL", dimL, "|Omega|-u", len(Om) - u_)
# W product of its projections?
projW = [rank2(Z[Yi][:, 3*M*c:3*M*(c+1)]) for c in range(3)]
print("dim pi_c W", projW, "sum", sum(projW))
Yc = [sum(1 for t in Yi if [pA[t], qA[t], pA[t] ^ qA[t]][c].any() == False) for c in range(3)]
print("|Y_c| (missing colour c)", Yc)

# ---------------- generic quantities at random s in GF(256) ----------------
def pick():
    while True:
        s = rng.randrange(2, 256)
        if mul_slow(s, s) not in (s ^ 1,): return s   # avoid GF(4)
s0 = pick(); t0 = pick()
while t0 == s0: t0 = pick()
def lin(P, Q, s):   # P + sQ in GF(256)
    return (P ^ MUL[s, Q]).astype(np.uint8)
def Dgens(s):
    L = lin(pA, qA, s); Rr = lin(uB, vB, s)
    return MUL[L[:, :, None], Rr[:, None, :]].reshape(r, -1)
Ds = Dgens(s0); Dt = Dgens(t0)
rDs = rank256(Ds); rDt = rank256(Dt); rDst = rank256(np.concatenate([Ds, Dt]))
g = dimV - rDs
print("s0", s0, "t0", t0, "dim D(s)", rDs, "g", g, "Delta", rDst - rDs, "e0", dimV0 - rDs)
a_ = dimL - (3*M - rDs)
print("a = dimL - dimS", a_, " |Omega| = m+k+g+a+u ?", len(Om) == M + k + g + a_ + u_,
      " 2dimW-|Y| = a+g-u ?", 2*dimW - len(Yi) == a_ + g - u_)

# transporters at s0: unknown G (3 x M), equation l x (G rho) = 0
def crossmat(l):  # y -> l x y ; char 2
    return np.array([[0, l[2], l[1]], [l[2], 0, l[0]], [l[1], l[0], 0]], dtype=np.uint8)
def transporter_eqs(s):
    L = lin(pA, qA, s); Rr = lin(uB, vB, s)
    E = []
    for t in range(r):
        X = crossmat(L[t])
        for a in range(3):
            # sum_b X[a,b] sum_j G[b,j] rho[j]
            E.append(MUL[X[a][:, None], Rr[t][None, :]].reshape(-1))
    return np.array(E, dtype=np.uint8)
Gb = null256(transporter_eqs(s0), 3*M); n_s = len(Gb)
Gb_t = null256(transporter_eqs(t0), 3*M)
# binary colour-independent transporters
E0 = []
for t in range(r):
    for P, U in ((pA[t], uB[t]), (qA[t], vB[t]), (pA[t] ^ qA[t], uB[t] ^ vB[t])):
        X = crossmat(P)
        for a in range(3):
            E0.append((X[a][:, None] * U[None, :]).reshape(-1) % 2)
G0b = null2(np.array(E0), 3*M); n0 = len(G0b)
print("n (at s0)", n_s, "n (at t0)", len(Gb_t), "n0", n0)
# Kos at s0
def kos(Gbasis):
    out = []
    for G in Gbasis:
        Gm = G.reshape(3, M)
        for w in (np.array([1,0,0],dtype=np.uint8), np.array([0,1,0],dtype=np.uint8), np.array([0,0,1],dtype=np.uint8)):
            W = crossmat(w)
            Y = np.zeros((3, M), dtype=np.uint8)
            for i in range(3):
                for kk in range(3):
                    if W[i, kk]: Y[i] ^= Gm[kk]
            out.append(Y.reshape(-1))
    return np.array(out, dtype=np.uint8)
K = kos(Gb); dimKos = rank256(K) if len(K) else 0
dimS = 3*M - rDs
hstar = dimS - dimKos
print("dim Kos", dimKos, "3n", 3*n_s, "dim S", dimS, "h*", hstar, " h* = m+k+g-3n ?", hstar == M + k + g - 3*n_s)
K0 = kos(G0b); print("rank of cross-multiplications of binary constant transporters", rank2(K0), "3n0", 3*n0)

# Lambda: binary group relations on Omega
cols = []
keys = {}
for t in Om:
    for c, (P, U) in enumerate(((pA[t], uB[t]), (qA[t], vB[t]), (pA[t] ^ qA[t], uB[t] ^ vB[t]))):
        Pi = int(P[0]) | int(P[1]) << 1 | int(P[2]) << 2
        keys.setdefault((c, Pi), len(keys))
Geq = np.zeros((len(keys)*M, len(Om)), dtype=np.uint8)
for col, t in enumerate(Om):
    for c, (P, U) in enumerate(((pA[t], uB[t]), (qA[t], vB[t]), (pA[t] ^ qA[t], uB[t] ^ vB[t]))):
        Pi = int(P[0]) | int(P[1]) << 1 | int(P[2]) << 2
        kk = keys[(c, Pi)]
        Geq[kk*M:(kk+1)*M, col] ^= U
Lam = null2(Geq, len(Om)); b = len(Lam)
def Nmat(x):
    N = np.zeros(3*M, dtype=np.uint8)
    for i, t in enumerate(Om):
        if x[i]: N ^= outer(pA[t], vB[t])
    return N
NL = np.array([Nmat(x) for x in Lam], dtype=np.uint8) if b else np.zeros((0, 3*M), dtype=np.uint8)
lam = b - (rank256(np.concatenate([Ds, NL])) - rDs) if b else 0
# pairing over GF(256): sum of products with binary N -> xor of selected entries
if b:
    P2 = np.zeros((len(K), b), dtype=np.uint8)
    for j in range(b):
        sel = NL[j].astype(bool)
        P2[:, j] = np.bitwise_xor.reduce(K[:, sel], axis=1) if sel.any() else 0
    tau = rank256(P2)
else:
    tau = 0
print("b", b, "lambda", lam, "tau", tau, " b <= a+h* ?", b <= a_ + hstar)
# x and y relations as found in the report
xi = np.zeros(len(Om), dtype=np.uint8); yi = np.zeros(len(Om), dtype=np.uint8)
for i, t in enumerate(Om):
    if nold <= t < nold + 8: xi[i] = 1
    if t >= nold + 8: yi[i] = 1
print("x in Lambda", not (Geq @ xi % 2).any(), " y in Lambda", not (Geq @ yi % 2).any())
Nx = Nmat(xi).reshape(3, M); Ny = Nmat(yi).reshape(3, M)
print("N(x) = (e1+e2) r4 ?", bool((Nx == np.outer(np.array([1,1,0]), lift[3]) % 2).all()),
      " N(y) = (e1+e2+e3) r7 ?", bool((Ny == np.outer(np.array([1,1,1]), lift[6]) % 2).all()))

# ---------------- Astra's G = G0 + s G1 symbolically ----------------
G0 = np.zeros((3, M), dtype=np.uint8); G1 = np.zeros((3, M), dtype=np.uint8)
for i, mk in enumerate((100, 96, 36)):
    G0[i, :16] = bitsvec(mk, 16); G1[i, 16:32] = bitsvec(mk, 16)
def cross2(a, b):
    return np.array([a[1]&b[2] ^ a[2]&b[1], a[2]&b[0] ^ a[0]&b[2], a[0]&b[1] ^ a[1]&b[0]], dtype=np.uint8)
ok = True; gam = {}; Err = {}
for t in range(r):
    p, q, u, v = rows[t]
    c0 = G0 @ u % 2; c1 = (G0 @ v + G1 @ u) % 2; c2 = G1 @ v % 2   # G(u+sv) = c0 + s c1 + s^2 c2
    coeffs = [cross2(p, c0), cross2(p, c1) ^ cross2(q, c0), cross2(p, c2) ^ cross2(q, c1), cross2(q, c2)]
    if any(cc.any() for cc in coeffs): ok = False
    if t in set(Om):
        # gamma = g0 + s g1 with c0 = g0 p, c2 = g1 q
        g0 = int(c0.any()); g1 = int(c2.any())
        assert (c0 == g0*p).all() and (c2 == g1*q).all()
        gam[t] = (g0, g1)
        Err[t] = (G0 @ v + g0*q) % 2      # E = Gv + gamma q, constant part (G1 v = g1 q)
print("Astra G is a transporter on all rows", ok)
# alpha for x in colour 2 at point 4 (= e3)
acc = [0, 0]
for t in range(nold, nold+8):
    if (qA[t] == np.array([0,0,1])).all():
        acc[0] ^= gam[t][0]; acc[1] ^= gam[t][1]
print("alpha_2(e3) for x as (const, s-coeff)", acc)
Gr4_0 = G0 @ lift[3] % 2; Gr4_1 = G1 @ lift[3] % 2
print("G r4 = ", Gr4_0, "+ s", Gr4_1)
supp = [t for t in Om if Err[t].any()]
print("error support of G on Omega:", len(supp), "rows; inside x:", sum(1 for t in supp if nold <= t < nold+8))
Lv = np.array([cross2(pA[t], Err[t]) for t in supp] + [cross2(qA[t], Err[t]) for t in supp])
print("rank of span of p x E, q x E over error support", rank2(Lv))
Usp = np.array([uB[t] for t in supp] + [vB[t] for t in supp])
print("right span dim of whole error support", rank2(Usp))

# ---------------- f(U) and the equality-space iteration (own code) ----------------
Vb, _ = rref2(Z)                      # basis of V, 351 x 9M
Zs = Vb.reshape(len(Vb), 9, M)        # slot j = colour j//3, coordinate j%3
def f_of(Ub):
    Ann = null2(Ub, M)               # rows: annihilator of U
    eq = np.concatenate([(Zs[:, j, :].astype(np.int64) @ Ann.T.astype(np.int64)) % 2 for j in range(9)], axis=1)
    return len(null2(eq.T, len(Vb)))
Ux = np.array([uB[t] for t in range(nold, nold+8)] + [vB[t] for t in range(nold, nold+8)])
print("U_x dim", rank2(Ux), "f(U_x)", f_of(Ux))
Uy = np.array([uB[t] for t in range(nold+8, r)] + [vB[t] for t in range(nold+8, r)])
print("U_y dim", rank2(Uy), "f(U_y)", f_of(Uy))
Tm = (Zs[:, 0] ^ Zs[:, 1] ^ Zs[:, 8], Zs[:, 0] ^ Zs[:, 2] ^ Zs[:, 5])
Timg = np.concatenate(Tm, axis=1)     # 351 x 2M
print("T injective on V", rank2(Timg) == len(Vb))
Ann = np.zeros((0, M), dtype=np.uint8); dims = [M]
while len(Ann) < M:
    if len(Ann):
        eq = np.concatenate([(Zs[:, j, :].astype(np.int64) @ Ann.T.astype(np.int64)) % 2 for j in range(9)], axis=1)
        Cb = null2(eq.T, len(Vb))
    else:
        Cb = np.eye(len(Vb), dtype=np.uint8)
    img = (Cb.astype(np.int64) @ Timg.astype(np.int64)) % 2
    An2 = null2(img, 2*M) if len(img) else np.eye(2*M, dtype=np.uint8)
    comp = np.concatenate([An2[:, :M], An2[:, M:]], axis=0)
    R_, _ = rref2(comp)
    if M - len(R_) >= dims[-1]:
        print("iteration stalls at", dims); break
    Ann = R_; dims.append(M - len(R_))
print("equality-space dims", dims)
# random spot checks of f(U) <= 2 dim U - 1 on spans of random right values
worst = -99
for trial in range(300):
    j = rng.randrange(1, 7)
    picks = [rng.randrange(r) for _ in range(j)]
    Ub = np.array([[uB[t], vB[t], uB[t] ^ vB[t]][rng.randrange(3)] for t in picks])
    d = rank2(Ub)
    if d == 0: continue
    worst = max(worst, f_of(Ub) - 2*d)
print("random spans: max f(U) - 2 dim U =", worst)
enc = lambda v: int(v[0]) | int(v[1]) << 1 | int(v[2]) << 2
print("gamma on x rows (const,s):", [gam[t] for t in range(nold, nold+8)])
print("E on x rows:", [enc(Err[t]) for t in range(nold, nold+8)])
print("6 n0 =", 6*n0, " 2m-k =", 2*M-k, " u =", u_, " a+g =", a_+g)
# dimension of span of F U_c over Y (Schritt 2), F built from binary constant transporters
FU = []
for t in Yi:
    p, q, u, v = rows[t]
    for P, U in ((p, u), (q, v), (p ^ q, u ^ v)):
        if not P.any():
            FU.append(np.concatenate([(G0b[j].reshape(3, M) @ U) % 2 for j in range(n0)]))
print("dim span F U_c over Y", rank2(np.array(FU)), " bound 2m-k-3n0 =", 2*M-k-3*n0)
```
