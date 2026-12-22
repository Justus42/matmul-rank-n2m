Außerhalb der Stufen, ungeprüft, kein Status.

# Bestandsaufnahme der Werkzeuge über F₂ seit dem 19.12.: Übertragungen und Kombinationen, Werkzeugblatt Fanokern

**Auftragsnummer:** `opus-bestandsaufnahme-werkzeuge-f2`. Auftrag: `erkundung/auftrag-opus-bestandsaufnahme-werkzeuge-f2.md`. Erstellt von Claude Code in einer Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Rechenblöcke: keine.

**Lesestand:** `main` bei Commit `d5116ff1adf72da21e9b3e1fbb689ab178a0c28f` (Merge #1920).

**Kennzeichnung.** Jede Angabe zu einem Werkzeug ist **übernommen** aus der genannten Fundstelle. Ich habe nichts hergeleitet und nichts nachgerechnet. Den Prüfstand habe ich aus `erkundung/stand.yml`, den Gegenlesungen im Ordner und `erkundung/moonshots/3213-fanokern/begleitchat-lesenotiz.md` übernommen. `pruefvermerke/` habe ich nicht gelesen. Jede Übertragung und jede Kombination in Teil B ist **vermutet**. „Gegengelesen“ heißt nur, dass eine Gegenlesung im Repo liegt. Ein Status ist damit nicht gesetzt.

**Abkürzungen.** Pfade ohne Präfix liegen in `erkundung/moonshots/3213-fanokern/`.

| Kürzel | Datei |
|---|---|
| FR | `fable-13-3-rest.md` |
| GF | `gegenlesung-fable-13-3-rest.md` (Opus, #1913) |
| O12 | `opus-13-3-klassen-eins-zwei.md` |
| E13 | `chatgpt-13-3-klassen-elf-bis-dreizehn.md` |
| K13 | `chatgpt-13-3-klasse-dreizehn-schnitt.md` |
| K14 | `chatgpt-13-3-klasse-siebensiebensieben.md` |
| PV | `chatgpt-13-3-pi-vier.md` |
| GPV | `gegenlesung-13-3-pi-vier-werkzeuge.md` (Opus, #1908) |
| TZ | `chatgpt-13-3-pi-vier-theta-zwei.md` |
| PR | `chatgpt-13-3-pi-vier-rest.md` |
| DA | `chatgpt-13-3-dambrosio-transfer.md` |
| ST | `chatgpt-13-3-stationaritaet.md` |
| P3 | `chatgpt-13-3-pi-drei.md` |
| GP3 | `gegenlesung-13-3-pi-drei-kern.md` (Opus, #1899) |
| SK | `chatgpt-straffe-kette-13-3.md` |
| GPZ | `gegenlesung-paarzahl.md` (Opus, #1896) |
| FA | `fable-beweisarchitektur-m13.md` |
| GPS | `opus-gegenlesung-produktspann.md` (Opus, #1870) |
| M1415 | `erkundung/char2-allgemein/opus56-moonshot-m14-m15.md` (#1900) |
| AST | `erkundung/a10-a12/codex-astra-e11-c12-f2.md` |
| FBA | `erkundung/a10-a12/fable-beweisarchitektur.md` |
| Register | `chatgpt-13-3-klasse-dreizehn-schnitt/ref/rest-new.jsonl` (nach K13: 60 Zeilen, 2 731 Signaturen) |

## Zielliste

Übernommen aus dem Auftrag. Ich habe `stand.yml` (Status `vergeben`) und den Schluss von `begleitchat-uebergabe.md` gelesen und keine weitere offene Stelle über F₂ gefunden, die in der Liste fehlt.

1. ⟨3,2,11⟩ über F₂, über R ≥ 55 hinaus. Meine Lesart: Gemeint sind die Stellen der 13.3-Kette, an denen ein Quotient der Breite elf mit Produktrang genau 55 entsteht. Dort reicht die Untergrenze allein nicht, oder die Kette hängt an ihr. Die Untergrenze 55 selbst steht nach GPV, Zeile „⟨3,2,11⟩ hat binären Rang 55“, unter dem Ausschluss von A₁₁ und E₁₁. Sie hängt damit an Ziel 6.
2. 13.3, π′ = 4, Klassen 1 und 2, Fall d = 2 (O12 §§4–6).
3. 13.3, π′ = 4, Gleichheitsfälle (S2) und Fables Klassen 3 bis 10 (FR §5.2).
4. 13.3, π′ = 3, auch Zweig (0,0,1) über den 60er-Quotienten.
5. m = 14 und m = 15 über F₂, Fortsetzung des Quotientenlemmas für m = 15.
6. E₁₁ in Lean, Rest (11,21).

**Nicht aufgeführt:** Dots Schlüsselzählung aus E13 §2 auf Fables Klassen 1 bis 10. Nach `auftrag-chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` umfasst dieser Auftrag auch die Modelle aus E13 §§1–4. Kandidat 8 grenzt sich deshalb ausdrücklich davon ab.

---

## Teil B: Übertragungen und Kombinationen

Nach erwartetem Nutzen geordnet. Jede Zeile ist vermutet. „Passend“ nennt nur, warum die übernommenen Voraussetzungen auf das Ziel zu passen scheinen. Werkzeuge, die an der Zielstelle schon angewandt sind, stehen hier nicht.

| Rang | Werkzeug oder Kombination | Fundstelle | Voraussetzungen (übernommen) | Prüfstand | Ziel | Warum passend (vermutet) | Erster prüfbarer Schritt |
|---:|---|---|---|---|---|---|---|
| 1 | **Klasse-13-Bausatz:** Direktheit der ursprünglichen Farbhüllen D₀⊕D₁⊕D₂ (dim 27, Rang ≥ 21 auf X/S), Isomorphie Z = X/S → (A⊗F₂³)⊕A/⟨U⟩, 18-Bit-Normalform mit exakter Rangformel dim L_η = 23 − h − r + g, Schlüsseltest im Einerquotienten | K13 §§1, 3.1, 4, 5; Zweierschnitt S aus E13 §5 | 13.3, π′ = 4. Zwei Farben mit t = 2 (label-direkt nach E13 §1.1). Gemeinsamer nichtnulliger Keil mit zwei unabhängigen Normalen P_i∧U. Gesättigter Zweierschnitt S: dim(V∩(A⊗S)³) = 3 nach Lemma S (f₂ ≤ 3), X/S hat Breite 11 und Produktrang 55. Für §3.1 zusätzlich: am Punkt U in allen Farben nur das Label null (nur per Programm). | nicht gegengelesen; Programme von Dot | 3 (Klassen 3, 4, 8, darin die Gleichheitsfälle 3 und 8); auch 1 | Die Klassen 3, 4 und 8 haben wie Klasse 13 zwei Farben mit t = 2: die starre (5,5) und (6,6) bzw. (8,6). Die große Farbe hat dort t = 0 bzw. t ∈ {0,1,2}. K13 braucht keine Aussage über optimale 55er. | Für die Zeilen der Klassen 3, 4 und 8 im Register feststellen, ob die beiden t = 2-Farben einen gemeinsamen Keil mit zwei unabhängigen Normalen P_i∧U haben, also ob der Zweierschnitt S aus E13 §5 dort entsteht. |
| 2 | **Direktheit statt Untergrenze 55:** K13 §1 (Direktheit der Farbhüllen) und §4 (exakte Rangformel) an den Stellen, an denen die 13.3-Kette die Untergrenze R_F₂(⟨3,2,11⟩) ≥ 55 benutzt | K13 §§1, 4; Nutzung der 55: PV §4 („Bei G = 11 spannen 53 … widerspricht der Untergrenze 55“), E13 §5, P3 §5 (Schnitte der Breite eins und `two.cpp` bei j = 11) | wie Rang 1. An jeder Nutzungsstelle ist zu klären, ob dort zwei Farbhüllen mit gemeinsamem Keil vorliegen. | K13 nicht gegengelesen; PV §4 nur im Anschluss an die 55 gegengelesen (GPV §4) | 1 und, über die Abhängigkeit der 55 von E₁₁, mittelbar 6 | Die 55 steht nach GPV unter dem Ausschluss von A₁₁ und E₁₁. K13 zeigt an einer Stelle, dass man ohne Aussage über 55er auskommt. Gelingt das an allen Nutzungsstellen, hängt die 13.3-Kette nicht mehr an E₁₁ (11,21). | Alle Stellen in PV, E13, P3, PR und TZ auflisten, an denen R_F₂(⟨3,2,11⟩) ≥ 55 eingeht, und je Stelle prüfen, ob die Voraussetzung „zwei unabhängige Normalen P_i∧U“ aus K13 §1 erfüllt ist. |
| 3 | **Acht-Slot-Bilanz + Slot-Normalform + B₀-Filter:** Rangschranke ≤ 3 dim F₀ + t auf X/W₀ (DA), Fables Slot-Normalform im Gleichheitsfall von Satz U, Filter V∩(A⊗W₀)³ = B₀ | DA (Acht-Slot-Bilanz, §7); FR §4.3; GPV Teil 2 | DA: X/W₀, β = w = (5,8,8), κ₀ = 8. FR §4.3: Gleichheit in Satz U, Bild einer Farbhülle zerfällt in Slots „Gerade ⊗ Vektor“; nach GF P5 nur mit „höchstens ein Hüllenvektor je Punkt“ (echte Fallunterscheidung). GPV Teil 2: vermutet. | DA gegengelesen in GPV (P7), ohne Volltest; FR §4.3 in GF mit P5; B₀-Filter vermutet | 3 (Gleichheitsfälle der Klassen 8 bis 10 mit ŵ = 8) | DAs Signatur (5,8,8) mit β = w ist genau Klasse 10. Fables Slot-Normalform und Dots Slots beschreiben dieselbe Gestalt „Gerade ⊗ Vektor“. Zusammen könnten sie den endlichen Test liefern, den der Auftrag S2 nahelegt. | Im Register die κ₀-Werte der Zeilen mit Klasse 8, 9 oder 10 und ŵ = 8 auslesen und feststellen, ob DAs Eingang κ₀ = 8 dort erfüllt ist oder ersetzt werden muss. |
| 4 | **Koszul-Algebra aus dem Hauptbaum + Quadrikwerkzeuge:** `syzygy`, `exists_lin_of_minors`, `minors_eq_zero_of_finrank_le_one`, `exists_lin_of_finrank_kosz_le` zusammen mit `qint_eval`, `quad_rel_framePt`, `eq_zero_of_two_zeros`, `fc_eq` | `lean/YangBounds/C425Koszul.lean`; `erkundung/char2-allgemein/lean/paket-e11-quadrik/` | C425Koszul: Polynome in drei Variablen über einem Körper K, homogene Quadriken, Minoren eines Tripels. Quadrik: Rahmen `E11Rahmen.IsFrame`, (2 : k) = 0, sieben verschiedene Rahmenpunkte. | C425Koszul im Hauptbaum `lean/`, Prüfvermerk nicht gelesen; paket-e11-quadrik in Lean ohne `sorry`, ungeprüft | 6 (Astra §4, erster Absatz: formale Kerne in Grad 2 und 3 sind Vielfache von R; aus DQ = BR folgt D \| B, dann Q ∈ (R)) | Astra §4 ist Algebra in den drei Koordinaten von a mit homogenen Formen kleinen Grades. Genau das behandelt C425Koszul (Minoren, lineare Faktoren). Die Quadrikwerkzeuge decken die „Quadrikauswertung in §3“ ab, auf die Astra §4 und §5 zurückgreifen. | Den Wortlaut von `exists_lin_of_minors` neben den Teilbarkeitsschritt „D \| B, da R Rang mindestens zwei hat“ in AST §4 legen und notieren, welche Hypothese fehlt. |
| 5 | **Elf-Spalten-Normalform auf den 60er-Quotienten:** K13 §3.1 (Isomorphie auf A⊗F₂³ ⊕ Rest) und §4 (Normalform, exakte Rangformel, Aufzählung aller Formen) | K13 §§3.1, 4; GP3 Teil 2 Punkt 3 | K13 wie Rang 1. 60er-Quotient: Zweig (0,0,1), Q = R ≠ P, eine Kollision über der binären Kerngeraden von ℰ (P3 §4.1); vermutet ℰ̄: X̄ → A⊗M bijektiv, also X̄ ≅ A⊗F₂⁴ (GP3 Teil 2). | K13 nicht gegengelesen; der Zweig (0,0,1) selbst in GP3 „trägt (Strukturaussage, nur skizziert)“; die Isomorphie ist vermutet | 4 | In beiden Fällen trägt ein Quotient eine Produktstruktur A ⊗ F₂^k (k = 3 bei K13, k = 4 beim 60er). K13 hat dafür eine vollständige endliche Normalform mit exakter Rangformel gebaut. | Prüfen, ob K13s Rangformel (5) nur k = 3 benutzt, und die Zahl der Formen für k = 4 bestimmen. Das Ergebnis ist die Größe des Tests, keine Rechnung über den Ausgang. |
| 6 | **Binärzweig-Schlüsselzählung + Außengeradensatz:** K-Paketpreis, höchstens 6 statt 8 aktive Schlüssel bei σ = 0; jede Fano-Gerade durch beide Paketpunkte wird von einem aktiven Ω verlassen | TZ §3; PV §2 | TZ §3: σ = 0, ℰ binär mit binärer Kerngerade K, f₁ = 1 (eindeutiger reiner K-Pfad), max β_c ≤ 8, Außengeradensatz. PV §2: zwei Pakete, κ₀ ≤ 8, benutzt ⟨2,2,9⟩ ≤ 30 gegen Hopcroft–Kerr. | PV §2 gegengelesen (GPV); TZ §§2–3 gegengelesen für den Zweig σ = 0 (GPV, Nachtrag in der Lesenotiz) | 4 (Zweig (0,0,1)) | (0,0,1) liefert nach P3 §4.1 genau die Lage von TZ §3: binäres ℰ mit Kerngerade K und eine Kollision über K. Abweichungen: π′ = 3 hat ein Dreierpaket statt zweier Pakete, und κ₀ ≤ 9 statt ≤ 8. | In `chatgpt-13-3-pi-drei/refs/rest.jsonl` die Zeilen mit (0,0,1) nach κ₀ trennen und für κ₀ ≤ 8 notieren, welche Schritte von PV §2 die zweite Paketlage benutzen. |
| 7 | **Relationssatz + Einsetzen links + Alternierung:** Satz R (κ injektiv 𝔎 → A⊗K, dim 𝔎 ≥ 3, 𝔎 ⊆ Λ₀), Lemma L (Lokalisierung), dim V_P ≤ 5 und dim V_L ≤ 12, höchstens ein toter Fano-Punkt | O12 §§3–4; FR §6.1, §6.3 | O12: Klassen 1, 2, (5,5,11), d = dim(Ŵ₀∩Ŵ₁). FR §6: π′ = 4, starre Fünferfarbe. Für Ω-Zahlen auf vier Geraden um P nur Prosa. | O12 nicht gegengelesen; FR §6 nicht gegengelesen (GF deckt nur Sätze 1–4 und §5.1) | 2 (Quadratstruktur, N4 an den Paketpunkten) | Ein Quadrat braucht zwei Punkte P, P′ der Farbe 0 und Q, Q′ der Farbe 1 mit P + Q = P′ + Q′ (O12 §6). FR §6.1 begrenzt, was an einem Punkt und auf einer Geraden liegen kann. Liegen die Quadrate an den Paketpunkten, könnte die lokale Schranke N4 dort zählbar machen. | An den Stichproben aus `enum3.cpp` (O12 §6) je Paketpunkt dim V_P ablesen und mit FR §6.1 (≤ 5) vergleichen. |
| 8 | **(D1)/(D2)-Normalform + N1–N6 als Farbe-2-Realisierungstest** | E13 §1.2–1.3; O12 §4 (N1–N6), §5 („Was fehlt“) | E13 §1.2: t = 0, β = w ∈ {8, 9}, einfache reine Basis d_j⊗u_j, 28 Typen je Platz. O12: d = 2, Farbe 2 ist (11,10) oder (11,11) mit t = 0. | beide nicht gegengelesen | 2 (Klasse 2, d = 2; Klasse 1 nur mit Ergänzung um eine reine Rechtsrelation) | Die große Farbe von Klasse 2 hat β = w = 11 und t = 0. Das ist E13s Typ, nur mit β = 11 statt 8 oder 9. O12 nennt den fehlenden Test genau: D₂ = B₂ ⊕ ⟨P_i⊗r_i2⟩ mit elf reinen Tensoren. Abgrenzung: Der vergebene Dot-Auftrag wendet E13 §§1–4 auf die Klassen 1–10 an, aber ohne O12s Bedingungen N1–N6. | Prüfen, ob E13 §1.2 β ≤ 9 irgendwo benutzt (außer in der Zustandszahl 88/115 der Aufzählung). |
| 9 | **Klasse-14-Werkzeuge:** V1(b) hergeleitet (eine Rechtsrelation ⇒ Fremdvertreter nur an einem Punkt), t = 2 ⇒ ≤ 5 Schlüssel, (1,1,1) über Querquotient + Normalenpunkt ⇒ σ = 0 | K14 §§1–3 | Klasse 14: (7,7,7), alle t ∈ {1,2}, π′ = 4 | nicht gegengelesen | 3 (Klassen 6, 7, 9 mit Farben (7,7) oder (8,7), t ∈ {1,2}) | Die Klassen 6, 7 und 9 enthalten Farben mit β = w + 1 bzw. β = w und t ∈ {1,2}. Das ist K14s Lage für zwei der drei Farben. Abgrenzung wie bei 8: nur soweit nicht schon Teil von E13 §§1–4. | Für die t-Muster (1,1,·) der Klassen 6, 7 und 9 feststellen, ob K14s Querquotient-Schluss alle drei Farben vom Typ (7,7) braucht oder nur zwei. |
| 10 | **Keil-Rangpreis + Normalenlift:** dim G ≥ 4 + t, Satz N (Normalenlift durch polynomialen Koeffizientenvergleich), Einzel-Slot-Schluss | ST §§3.1, 4, 5.1 | π′ = 4, θ = 2, Zweig σ ≠ 0; angewandt auf die Achterrandzeilen j = 13 mit r = (7,7,7) und (6,7,8) | nicht gegengelesen | 3 (Klassen 8 bis 10, soweit σ ≠ 0 und j = 13) | Die Achterrandzeilen haben dieselbe Breite j = 13 wie mögliche Zeilen der Klassen 8 bis 10. Der Einzel-Slot-Schluss arbeitet wie FR §4.3 mit Slots. | Im Register die Zeilen der Klassen 8 bis 10 mit j = 13 auflisten und notieren, ob sie im Zweig σ ≠ 0 liegen. |
| 11 | **Satz U + Farbspannsatz + Klassenraum für m = 14 und 15:** 3z_c − dim 𝔊_b ≤ ū_a + Δ_a, e_c ≥ 0, Klassenraum | FR §§1, 2, 4.1; GF (Bestätigung, dass Satz U für jede binäre Produktspanne gilt) | FR: 13.3, A = F₂³, X = F₂¹³, π′ = 4. Satz U nach GF für jede binäre Produktspanne. | FR Sätze 1, 2, U gegengelesen (GF, P1–P5) | 5 (14.3, 14.7, 14.8, 15.3, 15.9, 15.10 im Zweig θ ≥ 1) | M1415 §2 nennt als Hindernis Fables m13-Architektur, die bei m = 14 Lemma S mit dem exakten Rang 65 braucht. Satz U und der Farbspannsatz brauchen nach GF keinen exakten Rang. | Die Zahlen in FR §§2 und 4.1 (16, 23, 39 und Ähnliche) markieren, die von m = 13 abhängen, und für m = 14 neu benennen. |
| 12 | **Rahmenfreie Paarzahl + Satz U** | GPZ §§3.4, 4 (dim W − dim M = dim Δ, D₄-Köcher, p = 24 − q_Ω − c); FR §4.1 | GPZ: 13.3, Paarzahl β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 | GPZ ist selbst die Gegenlesung (#1896); FR §4.1 gegengelesen (GF) | 5 (Schranke für π′ bei m = 14, 15) | FA §9 verlangt bei m = 14 die Paarschranke π′ ≤ 3 neu gerechnet (M1415 §2). Die rahmenfreie Herleitung in GPZ kommt ohne den Rahmen aus, der die exakte 65 braucht. | In GPZ §§3.4 und 4 jede Stelle markieren, an der m = 13 oder die Zahl 65 eingeht. |
| 13 | **Quotientenlemma (Q) + Lemma H als Fortsetzungstest** | M1415 §§3, 7; FBA §4 (Lemma H: Σ P⊗v_P = 0 genau dann, wenn v_P = x(P) + x₀) | (Q): straffes Schema, m + 1 Ω-Stellen, Σ r_c = 2m − 1. Lemma H: Punkte von F₂³, rechte Werte beliebig. | (Q): Kontrollteile nachgerechnet (Begleitchat), nicht gegengelesen. Lemma H: in `erkundung/a10-a12/antigravity-gegenlesung-beweisarchitektur.md` gegengelesen | 5 (Einrelationenrest 15.1, Bauarten α und β) | M1415 vermutet, dass α und β mit einem Fortsetzungstest über die unmarkierten Stellen fallen. Lemma H beschreibt genau die Relationen unter Endpunkttensoren P⊗v_P an verschiedenen Punkten. | Für einen Datensatz der Bauart α den Relationsraum der unmarkierten Endpunkttensoren nach Lemma H aufschreiben und mit der Spannschranke „jede unmarkierte Stelle erhöht w_c um höchstens eins“ (M1415 §4) vergleichen. |
| 14 | **Schnittstabilität + (Q) rekursiv** | `erkundung/char2-allgemein/chatgpt-typ-3000.md` (Schnittstabilität S1, Lesenotiz m17); M1415 §3 | Kritische Rechtskürzung eines straffen Verfahrens bleibt straff, wenn das Ziel g = 0 hat | typ-3000 nicht gegengelesen (Lesenotiz m17); (Q) wie bei 13 | 5 (Einrelationenrest 15.1, Bauart γ) | (Q) gilt nur für straffe Schemata (V-M1415 §2). Die Schnittstabilität liefert straffe Kürzungen. Dann gilt (Q) auf jeder Kürzung erneut. | Für einen γ-Datensatz feststellen, ob die Kürzung an seinem markierten Unterraum ein Ziel mit g = 0 hat. |
| 15 | **Lemma F in Lean für die binäre Definiertheit** | `erkundung/char2-allgemein/lean/paket-lemma-f/` (`binary_moving_frame`, `frobWitness_of_moves`, `binaryCoeffs_baseChange`, `binary_DH_eq_bot`) | Charakteristik zwei, Rahmen mit `Moves` | in Lean ohne `sorry`, ungeprüft | 6 (AST §4, zweiter Absatz: „Bei u = 2 sind die Räume der rechten Y-Zeilen je Punkt nach Skalierung über F₂ definiert und unabhängig vom bewegten Parameter“) | Die Aussage ist eine Binärheitsaussage über Koeffizienten unter einem bewegten Parameter. Das ist die Form, die Lemma F in Lean schon trägt. | Prüfen, ob `binaryCoeffs_baseChange` die Gestalt „(sa+tb)⊗(sq+tp) mit Spalten in S“ aus AST §4 aufnehmen kann, ohne `Moves` zu erweitern (V-E11Z: `Moves` lässt auf Y nur vier Punkte zu). |
| 16 | **Lokale Verluste und Schnitt null für (11,21):** `k11_seven`, `local_loss`, `Tsp_eq_bot_of_inj3` zusammen mit dem Muster `sup_ker_eq` (⋂_P D_P = 0 dual als ⨆_P (H ∩ ker) = H) | `paket-e11-sieben`; `paket-e11-quadrik` | `k11_seven`: Fall (11,21), Σ_P dim H_{Y_P} ≥ 19, Σ λ_P ≤ 9, dim Tsp = 1. `sup_ker_eq`: bisher im Fall (10,18,2) mit dim (HP₂)_Y = 16 | in Lean ohne `sorry`, ungeprüft | 6 (AST §4, letzter Absatz: D_P ≤ 3, Summe 19, Schnitt null wegen S = HP₂, C = HP₃, S_Y = C_Y) | AST §4 schließt den nichtbinären Nullpunkt mit genau dieser Zählung und einem Schnitt null. `sup_ker_eq` liefert einen Schnitt null in der dualen Form, bisher nur für (10,18,2). | Prüfen, welche Hypothese von `sup_ker_eq` im Fall (11,21) fehlt (statt dim 16 die Werte aus `k11_seven`). |

**Die drei besten Kandidaten.** Rang 1 überträgt den vollständigen Bausatz, mit dem Dot Klasse 13 ohne Aussage über optimale 55er geleert hat, auf die Klassen 3, 4 und 8: Auch sie haben zwei Farben mit t = 2. Rang 2 zielt auf die Abhängigkeit der 13.3-Kette von der Untergrenze 55 und damit von E₁₁ (11,21); der erste Schritt ist eine reine Bestandsliste der Nutzungsstellen. Rang 3 verbindet die einzige gegengelesene Slot-Bilanz (DA, Signatur (5,8,8) wie Klasse 10) mit Fables Slot-Normalform für die Gleichheitsfälle. Alle drei hängen an nicht gegengelesenen Eingängen: K13 und E13 bei 1 und 2, FR §4.3 mit P5 bei 3. Ob eine dieser Übertragungen trägt, bleibt vermutet.

---

## Teil A: Werkzeugblatt Fanokern

**Markierungen.** **[N]** gleicher Name für verschiedene Aussagen (Liste in A.2). **[D]** verschiedene Namen für dieselbe Aussage (A.3). **[E]** Voraussetzung später stillschweigend erweitert (A.4).

Prüfstand: „gegengelesen (wer, #PR)“; „nur nachgerechnet“ heißt Programm oder Lauf ohne Gegenlesung, ggf. Lauf durch den Begleitchat; „nur Prosa“ heißt weder gegengelesen noch nachgerechnet.

### A.1 Die Tabelle

| Nr. | Werkzeug | Wortlaut (kurz, übernommen) | Fundstelle | Voraussetzungen | Prüfstand | Benutzt in | Marke |
|---|---|---|---|---|---|---|---|
| | **Rahmen, Normalformen, Klassenräume** | | | | | | |
| A1 | Satz I (Produktspann-Invarianten) | v, g, h*, n, s und d + e hängen nur vom Produktspann ab, d von der Basis; bei g = 0 gleichwertig: θ = 0, Basis mit d = 0, straffe Basis (H5) | FA §§3–4 | m allgemein, F₂ | gegengelesen (Opus, GPS #1870, mit Präzisierungen) | M1415 §2, Profilzuordnung θ ≥ 1 | [N] |
| A2 | Hüllensatz, θ, Paarbasis, (K1)–(K8) | Farbhüllen über B, θ als Kodimension des Pfadraums, Paarbasis mit maximal vielen inaktiven Ω | FA §§4–6 | 13.3; (K6) nur in Basis mit maximal vielen inaktiven, hängt an (K5) | P1/P2 gegengelesen (GPS #1870): Lücke bei π′ ≤ 3 benannt | ganze 13.3-Kette | |
| A3 | Paketnormalform (π′ = 4) | zwei Pakete P₁, P₂ mit Labels in T = F₂², Labelabbildungen λ_c: D_c → T | PV §1 | π′ = 4, 13.3 | gegengelesen (GPV #1908) | PV, TZ, PR, FR, O12, E13, K13 | |
| A4 | Dreierpakete | Defekt in Dreierpaketen geordnet; π′ = 5 fällt | P3 §§2–3 | π′ ∈ {3, 4, 5} | Kern gegengelesen (GP3 #1899, P1–P6) | P3, π′ = 3-Rest | [D] |
| A5 | Klassenraum (FR Satz 1) | Zerlegung nach Farbklassen (β_c, w_c, t_c), ŵ_c = w_c + t_c | FR §1 | π′ = 4 | gegengelesen (GF #1913) | FR §5.2 | [N] |
| A6 | 14-Klassen-Tabelle | bis auf Farbreihenfolge 14 Klassen (β, w, t, e) | FR §5.2 | Register nach PR, 71 Zeilen | nur nachgerechnet (`lauf3.py`) | O12, E13, K13, K14, Aufträge S1–S6 | |
| A7 | Slot-Normalform im Gleichheitsfall | bei Gleichheit in Satz U zerfällt das Bild einer Farbhülle in Slots „Gerade ⊗ Vektor“; (5,8,8) mit ŵ = 8, (5,6,10) mit ŵ₁₀ = 9 | FR §4.3 | Gleichheit in Satz U | gegengelesen mit P5 (GF): nur mit „höchstens ein Hüllenvektor je Punkt“ (echte Fallunterscheidung) | Auftrag S2 | [D] zu A40 (verwandt) |
| A8 | lokale Basis, Überschuss Σ e_P + N₀ = 2 | (K1), (K2) als Kriterium, Überschuss zwei | O12 §1 | Klassen 1, 2 | nur Prosa | O12 | |
| A9 | (D1)/(D2)-Normalform | r_i = Σ a_ij u_j; Vertreter existiert genau bei F_j(t) ∈ ⟨P, d_j⟩ (D1); Unabhängigkeit (D2); 28 Typen je Platz | E13 §§1.2–1.3 | t = 0, β = w ∈ {8, 9} | nicht gegengelesen; Programm (88/115 Zustände) | E13 | |
| A10 | 18-Bit-Normalform auf dem Elf-Spalten-Quotienten | Normalform auf X/S mit exakter Rangformel dim L_η = 23 − h − r + g; 262 143 Formen, 5 463 mit Rang ≥ 21, maximale gemeinsame Hülle 31 < 33 | K13 §4 | Klasse 13, Zweierschnitt S wie in E13 §5 | nicht gegengelesen; nur nachgerechnet (Dot) | K13 | |
| A11 | Isomorphie Z = X/S → (A⊗F₂³) ⊕ A/⟨U⟩ | Produktstruktur des Elf-Spalten-Quotienten | K13 §3.1 | wie A10, dazu am Punkt U in allen Farben nur Label null (per Programm) | nicht gegengelesen | K13 §§3.2–4 | [E] |
| A12 | H_v-Basis (drei binäre Ausrichter, ein beweglicher) | H_v = ⟨h₁, h₂, h₃, φ₀ + zφ₁⟩ mit ε-Tripeln | K13 §2 | Klasse 13, nichtbinärer Zweig | nicht gegengelesen | K13 | |
| | **Zähl-, Kapazitäts- und Paarschranken** | | | | | | |
| A13 | Paarzahl | β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 | SK §2.1 | 13.3 | gegengelesen (GPZ #1896); dort auch rahmenfreie Herleitung (dim W − dim M = dim Δ, D₄-Köcher, p = 24 − q_Ω − c) | alle π′-Berichte | [D] |
| A14 | κ₀-Schranke | κ₀ ≤ 11 | SK | 13.3 | gegengelesen (Opus, π′ = 1, #1888) | Register | |
| A15 | Querbudget | μ_c = max(0, 16 + β_c − 3w_c) ≤ 3t_c, β_c ≥ 5 | PV §3 | π′ = 4, θ = 1 | gegengelesen (GPV) | PV-Falltabelle, FR | [N] (t_c bei Fable feiner als bei Dot, GF P2) |
| A16 | Farbspannsatz (FR Satz 2) | e_c = 3ŵ_c − β_c − 16 ≥ 0 | FR §2 | π′ = 4 | gegengelesen (GF) | FR §5 | [N] |
| A17 | Satz 4 (Fable) | 2ŵ_c + β_b ≥ 24 bei β_a = 5; Variante mit e_a für (6,6,2) | FR §4.2 | starre Fünferfarbe | gegengelesen (GF) | FR §5.2, Gleichheitsfälle | [N] |
| A18 | Schlüsselzählung | höchstens 6/2/0 aktive Schlüssel je nach t der dritten Farbe ⇒ Klassen 11, 12 leer | E13 §2 | κ₀ ≤ 8 mit mindestens acht aktiven verschiedenen Schlüsseln, label-direkte Farben | nicht gegengelesen; Programm | E13; vergeben für Klassen 1–10 | |
| A19 | Binärzweig-Schlüsselzählung, K-Paketpreis | bei σ = 0 höchstens 6 statt 8 Schlüssel; kein Paketlabel mit K-Vertreter in zwei Farben | TZ §3 | σ = 0, max β_c ≤ 8, f₁ = 1 | gegengelesen für σ = 0 (GPV, Nachtrag); `universal.py` | TZ | |
| A20 | Rangpreis aus inaktiven Endpunkten | 2h + max(⌈(12−h)/2⌉, ⌈(j−1)/3⌉) ≤ 17 | TZ §6 | π′ = 4, θ = 2, Kontraktion mit f | nur Prosa (Teil des TZ-Nachtrags; Gegenlesung nicht gefunden) | TZ-Register | |
| A21 | binärer Koeffizientenspann ≤ 2 | N_σ hat F-Dimension ≤ 2, also ≥ 2 binäre H-Abbildungen | TZ §5 | wie A20 | nur nachgerechnet (`ref/universal.txt`) | TZ, ST | |
| A22 | Kapazität der Defektebene | ≤ 10 Punkte ⇒ κ₀ ≥ 8 | `chatgpt-13-3-pi-zwei-rest.md` | π′ = 2 | gegengelesen (Opus, `gegenlesung-13-3-pi-zwei.md`, #1894) | π′ = 2 | |
| A23 | Querdimension auf Fano-Gerade, reiner Kernausschnitt | n̄ ≥ 4 ⇒ k̄_H = 3n̄ ≥ 12 > 11 | `chatgpt-13-3-pi-zwei-schluss.md` | π′ = 2 | gegengelesen (#1894) | π′ = 2 | |
| A24 | Aggregationslemma | g ≥ t + 1 (Trägerschnitt der inaktiven Ω) | PR §3 | π′ = 4, Achterrand | nur Prosa | PR-Register | |
| A25 | Rangschranke Acht-Slot-Bilanz | Rang ≤ 3 dim F₀ + t; Acht-Slot-Bilanz auf X/W₀ | DA §7 | β = w = (5,8,8), κ₀ = 8 | gegengelesen (GPV P7) ohne Volltest | DA | [D] zu A7 (verwandt) |
| A26 | Lemma S (Fassung f_j) | dim V∩(A⊗U′)³ ≤ 2j − 1, scharf 20/22 bei j = 11, 12 | FBA §3 | ⟨3,2,m⟩ über F₂ | gegengelesen (Antigravity, `erkundung/a10-a12/antigravity-gegenlesung-beweisarchitektur.md`) | E13 §5 (f₂ ≤ 3), GP3 Teil 2 (f₄ = 7), PV | [N] |
| A27 | Hopcroft–Kerr, ⟨2,2,9⟩ ≤ 30 | R(⟨2,2,n⟩) = ⌈7n/2⌉; benutzt gegen ⟨2,2,9⟩ ≤ 30 | PV §2 | Literatur | übernommen | Außengeradensatz | |
| A28 | Untergrenze R_F₂(⟨3,2,11⟩) ≥ 55 | Breite-elf-Schnitt mit τ widerspricht 55 | PV §4; E13 §5; K13 Kontext | unter dem Ausschluss von A₁₁ und E₁₁ (PV §1, E13 Eingänge, GPV) | in GPV §4 nur der Anschluss gegengelesen | PV §4, E13 §5 | |
| | **Struktursätze über Farben und Hüllen** | | | | | | |
| A29 | starre Farben (FR Satz 3), (R1)–(R4) | β_c = 5 ⇒ starre Gestalt; Gradsatz | FR §3 | starre Fünferfarbe | gegengelesen (GF, P3: (R4) gilt nur modulo W_{P_i}) | FR §5, O12 | [E] (R2) |
| A30 | Hilfssatz K | fremder Vertreter ⇒ r_ic ∈ W_c | FR §3 | starre Farbe | gegengelesen (GF) | FR | [N] |
| A31 | Satz U (Farbquotienten-Ungleichung) | 3z_c − dim 𝔊_b ≤ ū_a + Δ_a; Variante mit K_c | FR §4.1 | jede binäre Produktspanne (in FR so formuliert, von GF bestätigt); nur für m = 13 ausgeschrieben | gegengelesen (GF) | FR §5.1, §5.2 | |
| A32 | (5,5,11) mit w = 9 leer | Ausschluss durch Satz U | FR §5.1 | Klasse (5,5,11) | gegengelesen (GF) | FR | |
| A33 | Label-Direktheit | t = 2 ⇒ keine fremden Vertreter, auch bei abhängigen reinen Rechten, z. B. (7,6,2) | E13 §1.1 | t = 2 | nicht gegengelesen | E13, K13, Dot-Auftrag Klassen 1–10 | [E] zu V1(b) |
| A34 | Einrelationslemma | Vertreter bei einer Rechtsrelation | E13 §1.1 | ursprünglich β = w, t = 1; in E13 auf β = 7, 8, 9 ausgedehnt | nicht gegengelesen | E13 | [E] |
| A35 | V1(b) | Eine Rechtsrelation ⇒ Fremdvertreter nur an einem Punkt | GF Teil 2 (vermutet); K14 §1 (hergeleitet) | rechts direkte und starre Farbe | GF: vermutet; K14: nicht gegengelesen | K14, E13 | [N] [E] |
| A36 | V2 = Lemma A (O12) | d + k ≤ 2 | GF Teil 2 (V2, vermutet); O12 §2 (Lemma A) | Klassen 1, 2 | nicht gegengelesen | O12 | [D] [N] |
| A37 | Satz R (Relationssatz, O12) | κ injektiv 𝔎 → A⊗K, dim 𝔎 ≥ 3, 𝔎 ⊆ Λ₀ | O12 §3 | Klassen 1, 2 | nur Prosa | O12 | [N] |
| A38 | Lemma L (Lokalisierung, O12) | Relationen lokalisieren an Punkten | O12 §3 | wie A37 | nur Prosa | O12 | [N] |
| A39 | Satz B (O12) | d = 1 ist leer (Zählung) | O12 §3 | Klassen 1, 2 | nur Prosa | O12 | [N] |
| A40 | N1–N6 | sechs notwendige Bedingungen bei d = 2: kein Ω mit ρ₀ = 0 oder ρ₁ = 0, Relationsraum dim ≥ 4 (bei P₁ = P₂ ≥ 5) u. a. | O12 §4 | d = 2 | nur Prosa, Stichprobe | O12 §6 | [N] |
| A41 | Quadratstruktur | 𝔎 von Quadraten aufgespannt (P + Q = P′ + Q′) | O12 §6 | d = 2 | vermutet (Stichprobe) | Zielliste 2 | |
| A42 | Außengeradensatz | jede Fano-Gerade durch beide Paketpunkte wird von einem aktiven Ω verlassen | PV §2 | π′ = 4, κ₀ ≤ 8 | gegengelesen (GPV); GPV Teil 2 vermutet: ohne κ₀ außer h = 4 | TZ §3, PR | |
| A43 | Ausschluss θ = 1 (π′ = 4) | Falltabelle 22 > 21, voller und billiger Preis | PV §3 | π′ = 4, θ = 1 | gegengelesen (GPV) | Register | |
| A44 | gemeinsamer binärer Normalenpunkt ⇒ σ = 0 | σ(T) ⊂ Λ²(ker f)⊗M ⇒ σ = 0 | TZ §2 | π′ = 4 | gegengelesen (GPV, Nachtrag) | TZ §3, K14 | |
| A45 | Direktheit der Farbhüllen | D₀⊕D₁⊕D₂ direkt (dim 27) ⇒ Rang ≥ 21 auf X/S | K13 §1 | gemeinsamer nichtnulliger Keil mit zwei unabhängigen Normalen P_i∧U; Koeffizientenvergleich binärer Labeltupel über F₂(z) | nicht gegengelesen | K13 | |
| A46 | Labelunabhängigkeit bei fester Linksmatrix | Labels unabhängig bei fester linker Matrix | E13 §4.1 | Klassen 11–13 | nicht gegengelesen | E13 | |
| A47 | Klasse 14 leer | V1(b), t = 2 ⇒ ≤ 5 Schlüssel, (1,1,1) über Querquotient + Normalenpunkt ⇒ σ = 0 | K14 | (7,7,7) | nicht gegengelesen | Register | |
| A48 | Satz H (Hasse-Ersatz) | Stationarität in Charakteristik zwei über Hasse-Koeffizienten | ST §1.1 | Wierenga H1–H4; H1 am bisherigen H_v nicht erfüllt (ST §2) | nicht gegengelesen | – | [N] |
| A49 | Satz L (lokaler Schritt) | lokal mit Fortsetzungsannahme | ST §1.3 | Bewegungsannahme | nicht gegengelesen | – | [N] |
| A50 | Keil-Rangpreis dim G ≥ 4 + t | allgemeiner Rangpreis für den Keil in der Koeffizientenhülle | ST §3.1 | σ ≠ 0 | nicht gegengelesen | ST §3.2 (Achterrand j = 13) | |
| A51 | Satz N (Normalenlift) | polynomialer Koeffizientenvergleich, Rangpreis in der Koeffizientenhülle | ST §4 | σ ≠ 0 | nicht gegengelesen | ST §5 | [N] |
| A52 | Einzel-Slot-Schluss, Trägerfilter | lokaler exakter Schnitt; exakter Trägerfilter | ST §5 | Achterrand (7,7,7), (6,7,8) | nicht gegengelesen | ST | |
| | **Quotiententests und Schnitte** | | | | | | |
| A53 | Zweierschnitt S | rechter Zweiraum S mit dim(V∩(A⊗S)³) = 3; X/S Breite 11, Produktrang 55, Farbkanäle (8,7,7) | E13 §5 | Klassen 11–13, Lemma S (f₂ ≤ 3) | nicht gegengelesen | K13 | |
| A54 | Einerquotient-Schlüsseltest (K13) | 120 Einträge × 4 × 64, keiner besteht | K13 §5 | Klasse 13 nach §§1–4 | nicht gegengelesen; nur nachgerechnet | K13 | [N] (zu A57) |
| A55 | abhängige Alternative | E/E_Y → A/⟨U⟩ surjektiv, aktive Ω-Klassen null | K13 §3.2 | Klasse 13 | nicht gegengelesen | K13 | |
| A56 | Querquotient, gemeinsame Normalen, Zweifarbenquotient | min. Breite 39 − (3w_c + 23 − β_c); Kapazität 4(3 − dim L); d_c + d_e − max(0, 26 − 2max(j, w_c, w_e)) | E13 §§3, 4.2 | Klassen 11–13 | nicht gegengelesen | E13, K14 | |
| A57 | Einerquotient-Test (PR) | gemeinsamer endlicher Test im Einerquotienten | PR §4.2 | π′ = 4, alle Zeilen | nicht gegengelesen | PR | [N] (zu A54) |
| A58 | kleiner Schnitt Breite eins | allgemeiner kleiner Schnitt über binärem Körper | PR §4.1 | π′ = 4 | nicht gegengelesen | PR | |
| A59 | Sieben-Slot-Test, Transfer nach unten | (6,7,8): eine Zusatzrichtung, roher Lift endlich | PR §§5–6 | (6,7,8), j = 13 | nicht gegengelesen | PR | |
| A60 | straffe Rechtsschnitte mit Defektverlust, Gruppenrang | G = 11: 53 Kerngeneratoren, Widerspruch zu 55 | PV §4 | π′ = 4, j = 10, 11 (15 Zeilen) | Anschluss an 55 gegengelesen (GPV §4) | PV | |
| A61 | binäre Auswertung bei θ = 1, Normalenpreis | 28 > 26 | P3 §§3.2–3.3 | π′ = 3 | gegengelesen (GP3) | P3 §4 | |
| A62 | (1,0,1) fällt; (0,0,1): Q = R ≠ P, reiner 60er-Quotient | eine Kollision über ker ℰ; 60er mit vier faktorisierten H-Abbildungen | P3 §4.1 | π′ = 3 | GP3: „trägt (Strukturaussage, nur skizziert)“ | Auftrag `opus-13-3-pi-drei-quotient` | |
| A63 | reine saturierte Schnitte | `one.py` (339 Pfadspannen bei Breite 1), `two.cpp` (j = 11) | P3 §5 | π′ = 3, 4 | nur nachgerechnet | P3-Register (111 Zeilen) | |
| A64 | Auswertungsfilter, Rahmentest, Einerkern | straffe Kette | SK | u ≤ 1; Variante u = 2 | gegengelesen (Opus, `gegenlesung-13-3-pi-eins.md`, #1888) | π′ = 1 | [E] |
| A65 | Querkanal, direkt zerlegte Punktblöcke, Geradenquotient h ≤ 1, Nebenklassenfilter | | `chatgpt-13-3-pi-eins.md` | π′ = 1 | gegengelesen (#1888) | π′ = 1 | |
| A66 | markierte Einrelation, Viererquotient, blockweise Kopplung | | `chatgpt-13-3-pi-eins-rest.md` | π′ = 1 | gegengelesen (#1888) | π′ = 1 | |
| A67 | Fünferquotient X/W₉, Rechtecktest, Geradenquotient n_L ≤ 4, Einerquotient (π′ = 2) | | `chatgpt-13-3-kappa-zehn.md` | κ₀ = 10, π′ = 2 | gegengelesen (#1894) | π′ = 2 | |
| A68 | Fano-Rechtecksperre, Viererschnitt, markierter Relationskern b ≤ 1 | | `chatgpt-13-3-pi-zwei.md` | π′ = 2 | gegengelesen (#1894) | π′ = 2 | |
| A69 | gemeinsamer Ausgabefilter | zwei Quotiententests auf gemeinsamem Ausgaberaum | PR §2 | π′ = 4 | nicht gegengelesen | PR | |
| | **Ältere Fanokern-Werkzeuge (19. bis 21.12.)** | | | | | | |
| A70 | Fano-Schnitte und Farbräume | Fano-Schnitte, Farbräume, Prüfer `fanokern-check.js` | `chatgpt-3213-fanokern-schnitte-farben.md` | ⟨3,2,13⟩ über F₂ | gegengelesen (Gemini, `gemini-gegenlesung-fanokern-schnitte.md`, Vorbehalt r < 13) | Fanokern | |
| A71 | Paarzwang, 14er-Kerntest | U = ⊕ U_ij | `erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md` | 13er-Kern | gegengelesen (Opus, `opus-gegenlesung-fanokette.md`, #1673) | Fanokette | |
| A72 | Hankel/Koszul-Ausnahmeterme | Ausnahmeterme ≤ 38/25/12; Defektzerlegung, Ausnahmegerade | `chatgpt-3213-ausnahmegerade-hankel.md`, `chatgpt-3213-hankel-rand-zwoelf.md` | | Ausnahmegerade gegengelesen (#1673); Zwölferrand überholt | Fanokette | |
| A73 | fester Ausnahmeblock | §§1–3; §4 isolierter gleichpariger Dreier | `chatgpt-3213-fester-ausnahmeblock.md` | | §§1–3 gegengelesen, trägt mit Reparatur; §4 nicht gegengelesen | | |
| A74 | Shitov-Schnitt, Rand 25 | 2r ≥ 91 − 3g − t; Rand 25 nur bis ≤ 28 gesichert | `chatgpt-3213-fester-rand-25.md`, `chatgpt-3213-rand25-normalzeilen.md` | | Shitov-Schnitt gegengelesen; Lücke: lokale Reparatur falsch, d_i ≥ 3k_i | | |
| A75 | Brent-Außenquotient | Projektion gibt Algorithmus für ⟨3,2,13 − d⟩, R ≤ 64 − dim(E ∩ ker π); d = 3 erzwingt binären 49er für ⟨3,2,10⟩ | `chatgpt-3213-brent-aussenquotient.md` | | nicht gegengelesen | | |
| A76 | Ausgabequotient | gemeinsamer Raum D der Dimension δ − 2 dim U*, exakter Gruppenfilter | `chatgpt-3213-ausgabequotient.md` | | nicht gegengelesen | | |
| A77 | Doppelraum, Defektpreis, Überlappung | g_j ≤ b_j; Defektpreis s − 1; δ + min(δ, h) ≥ s − 1 | `chatgpt-3213-doppelraum.md`, `chatgpt-f2-defektpreis.md`, `chatgpt-f2-defektpreis-ueberlappung.md` | | nicht gegengelesen | | |
| A78 | Profil 13.3/13.7 | Σ rk 𝒟(a) ≤ 42, Büschel vom Rang ≤ 1 mod B, Hilbertfilter, 23 ≤ dim B ≤ 25 | `chatgpt-3213-profil-13-3-13-7.md` | | nicht gegengelesen | | |
| A79 | Modulprofil 13.5, binärer Abstieg | Abstieg beider gekoppelter Räume, Fano-Split | `chatgpt-3213-modulprofil-13-5.md`, `…-ausschluss.md` | 13.5 | gegengelesen (`opus-gegenlesung-binaerer-abstieg.md`, #1822); reicht nach dort nicht bis 13.3 (HP₂ ≠ S) | | |
| A80 | Zweig 28/36: Satz 1, 1B, 1C, 2 | d_j ≥ 5 + 2k_j; Starrheit bei Schlupf 0; u_z = 0; Schlupfschranke | `antigravity-ungesaettigte-profile.md`, `antigravity-zweig-28-36-k5.md` | F₂ in 1B(3), 1C, Satz 2 | gegengelesen (Opus, `opus-gegenlesung-zweig-28-36.md`, #1772, P1–P6) | Zweig 28/36 | [N] [E] |
| A81 | Zweig 28/36: Satz 2A, 2B, 3, 4A, 4B, Lemma 1, Lemma 2 | innerer Ausgabescheibenrang 26, Dualcode-Gewichte, Schlupf-0-G_j-Struktur, Spaltenraum und Rang-1-Schranke | `antigravity-ungesaettigte-profile.md` §3, `antigravity-zweig-28-36-k4.md` §§2–3 | Zweig 28/36 | nicht gegengelesen | | [N] |
| A82 | Frobenius-Scherungen, 69 gegen 65 | 69er-Konstruktion; Vergleich | `chatgpt-3213-frobenius-scherungen.md`, `chatgpt-3213-69-gegen-65.md` | | nicht gegengelesen | | |
| A83 | Hyperebenen-Kriterium | alle bekannten binären Schemata haben θ = 0 | `opus56-moonshot-64er-suche.md` | | nur nachgerechnet (keine 64er-Treffer) | | |
| | **Prüfprogramme und Register** | | | | | | |
| A84 | Register-Kette | `rest.jsonl` (P3, 111 Zeilen) → PR (71) → FR `rest-nach-farbquotient.jsonl` → K13 `rest-new.jsonl` (60 Zeilen, 2 731 Signaturen) | P3, PR, FR, K13 | | Läufe teils vom Begleitchat wiederholt (Lesenotiz) | alle | |
| A85 | `enum.cpp`, `enum3.cpp` | 19 325 Lagen der Hüllenvektoren | O12 | Klassen 1, 2 | nur nachgerechnet | O12 | |
| A86 | `universal.py` (TZ) | 21 Zählmodelle, 18 mit ≤ 2, drei mit 6 aktiven Schlüsseln | TZ §3, §5 | σ = 0 bzw. Kontraktionsmodell | nur nachgerechnet | TZ | |
| A87 | `lauf3.py` (FR) | Streichen nach Satz U | FR §5.2 | | nur nachgerechnet | FR | |

Zur Einordnung aus dem Umfeld, nur soweit in Teil B benutzt: Quotientenlemma (Q) und `mark15.py` (M1415 §§3–4), Lemma H (FBA §4), Lean-Pakete unter `erkundung/char2-allgemein/lean/` (`paket-e11-*`, `paket-lemma-f`), `lean/YangBounds/C425Koszul.lean`.

### A.2 Gleiche Namen für verschiedene Aussagen [N]

| Name | Bedeutungen (Fundstelle) |
|---|---|
| Satz 1, 2, 3, 4 | Fable: Klassenraum, Farbspannsatz, starre Farben, 2ŵ_c + β_b ≥ 24 (FR §§1–4). Antigravity im selben Ordner: Satz 1 d_j ≥ 5 + 2k_j, Satz 2 Schlupfschranke (k5) bzw. Satz 2A/2B (ungesättigte Profile), Satz 3 Schlupf-0-Struktur, Satz 4A/4B (k4). |
| Satz B | O12 (d = 1 leer); außerdem `steigung-fuenf/pappus/claude/fable-*.md`, `n2n/…`, `claude-425-*`, `s3-04-restfaelle-327.md` mit anderen Aussagen. |
| Satz R | O12 (Relationssatz) und `steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md`. |
| Satz N | ST §4 (Normalenlift) und Pappus-/Steigungsberichte. |
| Satz H, Lemma H | ST §1.1: Satz H = Hasse-Ersatz. Lemma H = Hamming-Lemma (FBA §4, benutzt im Fanokern); anderes Lemma H in `steigung-fuenf/claude/fable-faecher.md` und `s3-03-restfaelle-327.md`. |
| Satz L, Lemma L | ST §1.3: Satz L = lokaler Schritt. O12 §3: Lemma L = Lokalisierung. Andere Aussagen: Satz L in `steigung-fuenf/pappus/chatgpt-gegenlesung-satz-k-l.md`, Lemma L in `n2n/antigravity-rest-4m-m6-m7.md` und `steigung-150-31/uebergabe-chatgpt.md`. |
| Lemma A | O12 §2 (d + k ≤ 2); anders in `format-npm/…` (Stapleton), `n2n/antigravity-rest-525.md`, `steigung-fuenf/…`. |
| Lemma S | FBA §3 (f_j-Schranke); in `chatgpt-typ-3000.md`/M1415 §1.6 als Endpunktform D_T ≤ r − 3w − R(m − w) („Fables Fassung“); ganz andere Aussagen in `s3-01-restfaelle-425.md`, `s3-07-einschaetzung-425.md`; Lean-Fassung in `paket-k5-k7`. |
| Hilfssatz K | FR §3 und `steigung-150-31/quadratisch/…`. |
| Satz I | FA (Produktspann-Invarianten); der Name kommt auch anderswo vor. |
| V1, V2 | GF Teil 2 (vermutete Punkte zur starren/rechts direkten Farbe) und `steigung-150-31/quadratisch/…` (V1/V2 dort andere Gegenstände). |
| N1–N6 | O12 §4 (Bedingungen bei d = 2); (N1) in `steigung-150-31/…` (linearer Schnitt) und in `n2n/lean/…` mit anderer Bedeutung. |
| S1, S2, … | Fables Schritte S0–S6 (FR §7); „S1“ auch als Schnittstabilität in `chatgpt-typ-3000.md` und als Lean-Schritt; „S“ zugleich Name des Zweierschnitts (E13 §5, K13) und des Raums S = HP₂ (AST). |
| Einerquotient | K13 §5 (Schlüsseltest nach Klasse-13-Normalform) und PR §4.2 (gemeinsamer Test über alle Zeilen) und `chatgpt-13-3-kappa-zehn.md` (π′ = 2). |
| t_c, Querbudget | Dot (PV §3) und Fable (FR) zählen t_c verschieden fein (GF P2). |
| Lemma D | A₁₀-Lemma (höchstens eine Doppelgerade, `char2-allgemein/chatgpt-a10-dreipunkt-kern.md`) und `steigung-fuenf/claude/fable-faecher.md`. Im Fanokern nicht als Name verwendet. |

### A.3 Verschiedene Namen für dieselbe Aussage [D]

| Aussage | Namen |
|---|---|
| d + k ≤ 2 in den Klassen 1, 2 | V2 (GF Teil 2, vermutet) = Lemma A (O12 §2) |
| Defektordnung in Dreiergruppen | Dreierpakete (P3) = Dreierblöcke (GP3, frühere Gegenlesungen) |
| Paarzahl | Paarzahl (SK §2.1) = Brücke zu β (GPS §4, Prüfstelle 6) = rahmenfreie Paarzahl (GPZ) |
| Slots „Gerade ⊗ Vektor“ im Gleichheitsfall | Slot-Normalform (FR §4.3) und Acht-Slot-Bilanz (DA): verwandt, nicht gleich; DA hat eine feste Signatur (5,8,8) und κ₀ = 8 |
| V1(b) | V1(b) (GF Teil 2) = „eine Rechtsrelation ⇒ Fremdvertreter nur an einem Punkt“ (K14 §1) |

### A.4 Stillschweigend erweiterte Voraussetzungen [E]

| Werkzeug | ursprüngliche Voraussetzung | spätere Nutzung |
|---|---|---|
| (R2) aus FR Satz 3 | starre Farbe | FR §5.2 dehnt (R2) mit einem Halbsatz ohne eigene Herleitung auf die rechts direkte Sechserfarbe der Zeilen 3 und 4 aus („(R2) gilt für sie ebenso“). GF bestätigt das nachträglich (Abschnitt zur Spalte t = 0 der Klassen 3 und 4). |
| V1(b) | starre und rechts direkte Farbe (GF Teil 2, vermutet) | E13 §1.1 dehnt auf label-direkte Farben aus, z. B. (7,6,2). |
| Einrelationslemma | β = w, t = 1 | E13 dehnt auf β = 7, 8, 9 aus. |
| Auswertungsfilter (SK) | u ≤ 1 | in der Kette auch bei u = 2 gebraucht; die Gegenlesung π′ = 1 macht die Variante erst als Präzisierung ausdrücklich. |
| K13 §3.1 | Zweierschnitt S | braucht zusätzlich „am Punkt U nur Label null in allen Farben“, nur per Programm. |
| Satz 1C (Antigravity) | Schlupf 0, K = 5 (k5) | „verallgemeinerter Satz 1C“ für K < t (k4 §2.3). |
| Lean `e11-kubik`/`e11-crossy` | Rahmen `BinaryFrame` mit `Moves` | nicht für die Daten von `NoProfile11` allein (#1889); `Moves` lässt auf Y nur vier Punkte zu (V-E11Z). |

---

## Offenlegung

**Durchsucht:**
- `erkundung/moonshots/3213-fanokern/`: alle Berichte (`*.md` außer Aufträgen) mindestens nach Überschriften und Ergebnistabellen; ganz gelesen FR, O12, K13, E13, GF (Kurzantwort, §§1.0–1.3, 1.5–1.6 teilweise, Teil 2), TZ §§2–3 und 5–6, PV §§2–4, P3 §§4–6, die Lesenotiz; Aufträge gezielt (`auftrag-opus-13-3-gleichheitsfaelle.md`, `auftrag-opus-13-3-pi-drei-quotient.md`, `auftrag-chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`); Programme nur nach Namen, nicht ausgeführt.
- `erkundung/char2-allgemein/`: M1415 §§0–4, 7–10; `begleitchat-lesenotiz-m17.md` (Abschnitte zu m = 14, 15, E₁₁, Lemma F, typ-3000, typ-4001); `auftrag-opus-lean-e11-elf.md`; `opus-lean-e11-quadrik.md` (Zuordnung, nächster Schritt); Lean-Pakete nur nach Paket- und Satznamen.
- `erkundung/a10-a12/`: AST §§4–6; FBA (Lemma S, Lemma H, Satz 2); `antigravity-gegenlesung-beweisarchitektur.md`; `chatgpt-a13-restfall.md`; `opus-bestandsaufnahme-a10-a12.md` (Kopf).
- `erkundung/moonshots/3215-binaer/`: nur die Lesenotiz.
- `erkundung/`: `stand.yml`, `begleitchat-uebergabe.md` (Anfang und Schluss), `werkzeugregister.md`, `bestandsaufnahme-werkzeuge-claudecode.md`, `pruefung-bestandsaufnahmen-werkzeuge.md`; Volltextsuche nach den Satznamen in A.2 über ganz `erkundung/`.
- `versuche/`: Dateinamen; gelesen V-O133, V-M1415, V-E11Q, V-E11Z, V-E11S, V-C12-quotient-222.
- `lean/`: nur Satznamen per Suche (`C425Koszul.lean`).
- `behauptungen/`, `ergebnisse/`: Suche nach F₂ und „binär“; keine einschlägigen Werkzeuge gefunden (nur B-021, B-032 mit anderem Gegenstand).
- `PROTOKOLL.md` nur Überschriften, `STATUS.md` Kopf, `LOG.md` Schluss.

**Nicht durchsucht:** `archiv/`, `pruefvermerke/`, `lit/`; `erkundung/steigung-*`, `erkundung/n2n/`, `erkundung/format-npm/`, `erkundung/katalog-export/`, `erkundung/stufe17/`, `erkundung/stufe18/` nur über Treffer der Namenssuche; die übrigen Ordner unter `erkundung/moonshots/` außer 3213 und 3215. Kein Programm ausgeführt.

**Projektgedächtnis:** Mir wurde nichts eingeblendet. Die vorhandenen Gegenlesungen und die Lesenotiz enthalten Urteile („trägt“, „trägt mit Präzisierung“). Ich gebe sie in der Spalte Prüfstand nur wieder.

**Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, keine Rechenblöcke.
