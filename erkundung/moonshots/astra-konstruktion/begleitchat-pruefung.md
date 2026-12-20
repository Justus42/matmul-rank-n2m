Außerhalb der Stufen, ungeprüft, kein Status.

# Nachrechnung der Konstruktion aus Astras Bericht (Begleitchat)

Gegenstand: `../openrouter/astra-steigung-n2m.md` §§1–2 (OpenAI GPT 6.3 Astra über OpenRouter, Batch `openrouter:batch-1797592367-ChHO77F8NZqYOZKT427Z`, 0,41 US-$).

**übernommen (Quelle).** Für P_d = homogene Polynome vom Grad d in np Variablen X_{ik}, N_d = dim P_d, und die Linearform a = Σ A_{ik} X_{ik} gilt mit D_i(f) = Σ_k ∂_{ik} f_k die Identität (AB)_i = D_i(a f_0, …, a f_{p−1}) − a·D_i(f). Die p Produkte a·f_k ∈ P_{d+1} und die n Produkte a·D_i(f) ∈ P_d werden über Auswertung an unisolventen Punktmengen und Interpolation berechnet. Daraus R(⟨n,p,N_d⟩) ≤ n·N_d + p·N_{d+1} über jedem Körper mit unisolventen Punktmengen (jeder unendliche Körper; endliche Körper mit q ≥ d + 2), und r/m = n + p + p(np − 1)/(d + 1) → n + p.

**gerechnet.** Das Programm `begleitchat-pruefe-konstruktion.py` baut die Zerlegung explizit (Terme der Klassen I und II, Ausgaben aus Lagrange-Basen) und vergleicht sie mit dem Matrixmultiplikationstensor, exakt modulo 1 000 003 mit Zufallspunkten:

| n | p | d | m = N_d | Terme | nm·p | Abweichungen |
|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 4 | 28 | 16 | 0 |
| 3 | 2 | 1 | 6 | 60 | 36 | 0 |
| 4 | 2 | 1 | 8 | 104 | 64 | 0 |
| 2 | 2 | 2 | 10 | 60 | 40 | 0 |
| 3 | 3 | 1 | 9 | 162 | 81 | 0 |
| 4 | 2 | 2 | 36 | 384 | 288 | 0 |

Bei kleinem d ist die Konstruktion schlechter als die naive; sie gewinnt nur asymptotisch. Für ⟨4,2,m⟩ unterbietet sie 70/11 erst ab d ≥ 38 (m = C(45,7) ≈ 4,5 · 10⁷).

**hergeleitet (Einordnung, Begleitchat).** Zusammen mit den Untergrenzen der Steigung n + p (Yang für p = 2, n ≥ 4; B-044 für n ≥ 4, p ≥ 3 und ⟨3,3,m⟩) ergäbe das über jedem unendlichen Körper lim R(⟨n,p,m⟩)/m = n + p für alle diese Paare. Nach Gemini DR (`gemini-dr-m4-grenzsteigung.pdf`) ist der Grenzwert bisher nur für (2,2) bekannt. Ob die Konstruktion in der Literatur steht, ist ungeprüft.

## Nachtrag 18.12.: Gegenlesung (Opus) und Literaturwache (ChatGPT)

**übernommen (Quelle).** Opus (`opus-gegenlesung-astra-konstruktion.md`, Pull Request 1580): Die Konstruktion trägt. Über F_q genügt q ≥ d + 1 statt q ≥ d + 2, an elf Fällen exakt nachgerechnet. §§3–7 tragen relativ zu den übernommenen Yang-Eingängen, §6 nur von Hand gelesen. Der Fehler in Dots κ₀-Bericht (§7) trifft zu und betrifft keinen späteren Bericht.

**übernommen (Quelle).** ChatGPT (`chatgpt-literaturwache-konstruktion.md`, maßgebliche Wache): Für die Konstruktion und die allgemeine Schranke (n+p)m + o(m) fand die Wache keinen Vorläufer. Das ist kein Neuheitsnachweis. Die einschlägigen Kapitel von Bürgisser–Clausen–Shokrollahi (polynomiale Arithmetik, Differentialmethoden, bilineare Komplexität) waren nicht im Volltext zugänglich. Für ein späteres Manuskript empfiehlt die Wache nur die Formulierung „not located in the literature“.

**hergeleitet (Korrektur am Absatz oben, Begleitchat von Hand nachgeprüft).** Die Untergrenze für den Grenzwert braucht B-044 nur für (3,3). Die Wache gibt in §4.2 eine elementare Substitution an: R(n,p,m) ≥ R(n,p−1,m) + m. Man wählt m Terme, deren rechte Formen auf der letzten Zeile von B unabhängig sind, legt diese Zeile so fest, dass die m Formen verschwinden, und setzt die letzte Spalte von A null. Mit Yang (R(n,2,m) ≥ (n+2)m für n ≥ 4) und der Symmetrie der drei Dimensionen folgt daraus R ≥ (n+p)m für max(n,p) ≥ 4 und min(n,p) ≥ 2. Zusammen mit Astra ergibt sich lim R/m = n + p über jedem unendlichen Körper für diese Paare. Für (3,3) braucht man zusätzlich 6m − o(m) von unten (B-044: 6m + 2; Stapleton behauptet 6m + 1). Für (2,3) ist der Grenzwert offen.

**übernommen (Quelle, nicht nachgeprüft).** Die Wache gibt zwei weitere eigene Ableitungen an. Erstens ist in Charakteristik ℓ > 0 der Grenzrang höchstens (n+p)m + O(1), über die Algebra K[X]/(X_i^ℓ) und eine Degeneration aus ℓ^{np} Punkten. Zweitens fällt ein allgemeiner Übergang vom Grenzrang zum Rang mit additivem o(m): Für ⟨2,2,3k⟩ ist der Grenzrang höchstens 10k, der Rang nach Shitov ⌈21k/2⌉.

## Nachtrag 18.12. (zweiter): Dots Körperabstand bei ⟨5,2,m⟩ über F₂

**übernommen (Quelle).** Dot (`../../n2n/chatgpt-koerperabstand-52m-f2.md`, Auftrag direkt im Chat) schärft Astras §6 bei n = 5: R_{F₂}(⟨5,2,m⟩) ≥ ⌈441m/62⌉. Der Schnitt mit vielen Nullkoordinaten aus §6 wird auf ρ gebucht, den größten Einzelschnittrang, statt auf rk L. Bei n = 5 fällt rk L in Yangs Ungleichung heraus: r ≥ 7m + (rk H − rk L)/4 und rk H ≥ rk L + 2ρ. Dot weist dabei auf einen Druckfehler in Yangs Lemma 13 hin: Der Sternraum Γ muss erste Zeile und erste Spalte umfassen. Über F_q ergibt sich der Zuschlag (q³ − 1)/(2(q⁵ − 1)).

**hergeleitet (Begleitchat, von Hand nachgesehen, keine Gegenlesung).** Die Zählung stimmt: dim E = r − 6m, Rang von Φ gleich 4m + rk H, also r ≥ 7m + ρ/2. Jedes A_j ∈ F₂^{5×2} hat einen Linkskern der Dimension mindestens 3, also mindestens sieben Richtungen v ≠ 0. Daraus folgen ρ ≥ ⌈7m/31⌉ und 7 + 7/62 = 441/62. Vergleich bei n = 5 und q = 2: Astra §6 gibt 7/248, die gegengelesene Spektralschranke (`spektral`) 1/12, Dot 7/62. Für jedes q ≥ 2 liegt Dots Zuschlag über dem spektralen 1/(2(q² + q)), denn (q³ − 1)(q² + q) − (q⁵ − 1) = q⁴ − q² − q + 1 > 0. Nicht nachgesehen habe ich die Rangschranke rk H ≥ s + 2ρ über Γ (Dots Prüfpunkt ii).

**hergeleitet (Einordnung).** Mit Astras Konstruktion ist die Steigung über F̄₂ genau 7, über F₂ mindestens 441/62. Das ergibt einen linearen Rangabstand zwischen F₂ und seinem Abschluss. Schon die gegengelesene Spektralschranke gab zusammen mit Astra einen solchen Abstand; Dot vergrößert die Konstante.

## Nachtrag 18.12. (dritter): Körperabstand allgemein und Lean-Schätzung

**übernommen (Quelle).** Dot (`chatgpt-koerperabstand-allgemein.md`): Für n ≥ 5 gilt R_{F_q}(⟨n,2,m⟩) ≥ ⌈(n + 2 + c_n(q))m⌉ mit c_n(q) = (n−3)/(n−1) · (q^{n−2} − 1)/(q^n − 1). Bei n = 4 reicht die Buchung auf ρ nicht. Dort liefert eine eigene Rückkehrrechnung mit zwei Maximalrangpartnern c₄(q) = 4/(27(q² + q) − 1). Über die Substitution trägt der Zuschlag auf alle p ≥ 2, mit c_{max(n,p)}. Opus (#1586, Lean-Schätzung): (K) 380–690 Zeilen, (G) zusätzlich 245–445. Es fehlt eine Vertauschung R(n,p,m) = R(p,n,m) im Hauptbaum (80–140 Zeilen). Der unsicherste Posten ist die Monombasis mit finrank als Binomialkoeffizient.

**hergeleitet (Begleitchat, von Hand nachgesehen, keine Gegenlesung).**
- **Konstanten:** c₅(2) = 7/62, c₆(2) = 1/7, c₅(3) = 13/242, c₄(2) = 4/161 und 2/103 aus der Produktvariante stimmen.
- **Vergleich mit der Spektralschranke:** Der Vorteil ist (q^{n−2} − 1)(q² + q) − (q^n − 1) = q^{n−1} − q² − q + 1 > 0, auch bei n = 4.
- **Kette in §3 bei n = 4:** Aus l ≤ m + e, l = 3ρ − t und ρ = m − d − κ folgt 2m ≤ e + t + 3d + 3κ. Mit d ≤ (Q_q − 1)(t/2 + κ), κ ≤ t und t + κ ≤ 6e folgt 2m ≤ (27Q_q − 1)e/2.
- **Nicht nachgesehen:** die Sternrechnung h ≥ (n−1)ρ/2 + (n−3)l/2 + δ und die Rückkehrrechnung über das Nullprodukt der T_u.

**hergeleitet (Einordnung).** Zusammen mit Astra hat jedes Paar mit max(n,p) ≥ 4 und min(n,p) ≥ 2 über F_q eine untere Steigung echt über dem Grenzwert n + p über dem algebraischen Abschluss. (3,3) ist davon nicht erfasst.

**übernommen (Quelle).** Dot (`chatgpt-zweiter-term-unten.md`, Moonshot): Für ⟨4,2,m⟩ ist kein Wachstum von R − 6m bewiesen, aber auch keine Familie mit konstantem Zuschlag gefunden. Hergeleitet ist eine bedingte Schranke: Treffen s Richtungen alle linken Faktoren, dann gilt e ≥ 4m/(27s − 28). Ein konstanter Zuschlag erzwingt daher linear viele Richtungen. Über ℚ wächst dann die Koeffizientenhöhe der linken Faktoren wie Ω(m^{1/4}), über F̄_ℓ der Körpergrad wie ½ log m. Der Ansatz über die vierte Brent-Gleichung bleibt offen, weil eine obere Schranke für λ fehlt.

**hergeleitet (Begleitchat, von Hand).** Die Rechnung ist dieselbe Kette wie bei c₄, mit s statt Q_q + 1: (2 + 9(s−2)/4) · 6 + 1 = (27s − 28)/2. Bei s = q² + q + 1 ergibt sich 27(q² + q) − 1. Das Schubfachargument stimmt: (10H + 1)⁴ > (80H² + 1)².

## Nachtrag 18.12. (vierter): Gegenlesung Körperabstand, GDR Polynomumfeld, obere Seite über F_q

**übernommen (Quelle).** Opus (`opus-gegenlesung-koerperabstand.md`, Pull Request 1589): Alle fünf Prüfpunkte tragen. Das gilt für beide Körperabstand-Berichte, auch in Charakteristik 2. Der Druckfehler in Yangs Lemma 13 ist bestätigt. Opus hat 1 800 Zufallsfälle über GF(2) und GF(3) exakt nachgerechnet. Zu ergänzen ist eine fehlende triviale Zeile (A_j uᵀ ≠ 0). Im Vierer-Zweig sind zwei Schritte nur verdichtet ausgeführt.

**übernommen (Quelle).** Gemini Deep Research (`gemini-dr-polynomumfeld.pdf`), Wache für die laufende Forschung:
- **Vorläufer:** keiner gefunden, weder für die Konstruktion noch für die Kommutator-Sicht [D_i, M_a]. In der Komplexitätsliteratur erscheinen Weyl-Kommutatoren nur auf der Seite der Untergrenzen. Bürgisser–Clausen–Shokrollahi war wieder nicht im Volltext zugänglich.
- **Körperschwelle:** q ≥ d + 1 ist genau die Injektivitätsschwelle projektiver Reed–Muller-Codes.
- **Körperabhängigkeit der Steigung:** In der Literatur ist sie nicht belegt. Die bekannten F_q-Untergrenzen (Nazarov 2023, Ja'Ja'–Takche) bleiben unter n + p. Über ⟨2,2,m⟩ ist die Steigung nach Shitov sogar körperunabhängig. Unser Ergebnis wäre nach diesem Stand der erste Nachweis.
- **Zweiter Term:** In der Literatur offen.
- **Grenzrang:** Für ⟨2,4,m⟩ gibt es (n+p)m + 0 (Nazarov–Smirnov 2023, Charakteristik 0). Die Ableitung über die abgeschnittene Polynomalgebra in Charakteristik ℓ ist nicht publiziert.
- **Asymptotisches Spektrum:** Es sieht bei festem n, p nur max(n,p)·m.
- **⟨2,3,m⟩:** Für den Stand zitiert der Bericht unsere Palomar-Einträge.

**übernommen (Quelle).** Dot (`chatgpt-koerperabstand-oben-viererkreis.md`, Auftrag direkt im Chat): Über F_q gilt R(⟨4,2,q^7⟩) ≤ 6q^7 + 11q^6, also obere Steigung höchstens 6 + 11/q. Dafür dehomogenisiert Dot auf das affine Gitter und setzt einen Euler-Term am Pivot. Dazu kommt ein Barrierensatz im Sechsgruppenmodell: Getrennt diagonal organisierte Gruppen kosten Reparatur der Größe Ω(m/q).

**hergeleitet (Begleitchat, von Hand).** Die Pivotidentität stimmt formal: (d + 1 − E)(a f₀) − a(d − E)f₀ = (a − Ea) f₀ = c₀ f₀. Auch die Zählung 6q^7 + (7 + 4)q^6 stimmt. Für q ≥ 31 liegt 6 + 11/q unter 70/11. Damit gilt über F_q: 6 + 4/(27(q² + q) − 1) ≤ lim R(⟨4,2,m⟩)/m ≤ 6 + 11/q. Der Abstand ist für jedes q echt positiv und geht für q → ∞ gegen null. Der Barrierensatz ist nicht nachgesehen.

## Nachtrag 18.12. (fünfter): Körperabstand bei ⟨3,3,m⟩

**übernommen (Quelle).** Dot (`chatgpt-koerperabstand-333.md`): R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈c(q)m⌉ für jedes m, mit c(q) = 3/(8A_q + 5) und A_q = (N−2)(N+3)/6. Dabei ist N die kleinste Zahl mit C(N+2, 2) > M_q = (q⁹ − 1)/(q − 1). Über F₂ ist c = 9/3959. Der Weg geht nicht über Yangs Sternrechnung, sondern über Fables Rahmen für 6m + 2 (`erkundung/fable-333-plus-eins.md`, Teil von B-044). Die linken Faktoren liegen in höchstens M_q projektiven Klassen. Daraus folgt eine homogene Relation Π vom Grad N, und Fables (AS) bricht die Rückkehrkette bei C_{N−2} = 0 ab. Mit (L12), (MAC2) und der Bilanz (Bil) kostet das linear viele Produkte.

**hergeleitet (Begleitchat, von Hand).** Die Arithmetik stimmt:
- M₂ = 511, C(33, 2) = 528 > 511 ≥ C(32, 2), also N = 31.
- Die Induktion dim V_j ≤ (j+1)g/3 folgt aus (MAC2). Die Teleskopsumme Σ_{j=2}^{N−1}(j+1)/3 ergibt (N−2)(N+3)/6.
- Aus s ≥ (3m − e − g)/2 und g ≤ 4e folgt 3m ≤ (8A + 5)e.
- 3/(8 · 493/3 + 5) = 9/3959. Die Größenordnung ist q^{−8}.

Nicht nachgesehen sind die eigentlichen Prüfpunkte:
- ob (Bil), (L12), (MAC2) und (AS) in Fables Bericht wirklich für beliebiges e gelten und nicht nur für e = 1;
- ob (AS) eine Relation vom Grad N mit Koeffizienten in F = K(z₁, z₂) ausschließt.

**hergeleitet (Einordnung).** Trägt das, liegt für jedes Paar mit Grenzwert n + p über unendlichen Körpern der Grenzwert über jedem F_q echt darüber. Bei (2,2) gilt das nicht, dort ist die Steigung körperunabhängig. (2,3) bleibt offen.

## Nachtrag 18.12. (sechster): Astra zum zweiten Term von oben

**übernommen (Quelle).** Astra (`../openrouter/astra-zweiter-term-oben.md`, Batch, 0,41 US-$) findet keine Konstruktion mit kleinerem zweitem Term. Stattdessen benennt Astra drei Hindernisse:
1. **Funktionenkörper:** In einem Funktionenkörper mit gewöhnlichen Derivationen und vollständiger Rekonstruktion der Produkte ist der Exponent 1 − 1/(np − 1) optimal. Der Beweis läuft über die algebraische Unabhängigkeit der Koeffizienten und dim(W + x₁W + … + x_hW) ≥ m + m^{1−1/h} (Loomis–Whitney).
2. **Kommutator-Lemma:** Simultan diagonalisierbare S, T mit zwei approximativen Ableitungen bis auf Rang ρ erzwingen ρ ≥ m/(4⌈√(2m)⌉).
3. **Zeilenweise Gruppen:** Zeilenweise Eingabe- und Ausgabegruppen mit einer Nichtkonzentrationsbedingung erzwingen einen Zuschlag Ω(√m).

O(√m) und O(1) bleiben für den uneingeschränkten Rang offen. Eine solche Konstruktion müsste Zeilen mischen.

**hergeleitet (Begleitchat, Plausibilität).** Für eine einzelne Kommutatorrelation reicht Rangfehler 1: Mit D_{ij} = 1/(s_i − s_j) gilt [D,S] = I − J, J die Matrix aus lauter Einsen. Erst zwei unabhängige Relationen erzwingen Wachstum.

*Anmerkung:* Dieser Nachtrag stand ursprünglich in Pull Request 1593. Der kam wegen eines Stapelfehlers des Begleitchats nicht auf `main` und wird hier nachgeholt.

## Nachtrag 18.12. (siebter): Gegenlesungen zum ⟨3,3⟩-Abstand und zu Astras Hindernissen

**übernommen (Quelle).** Opus (`opus-gegenlesung-koerperabstand-333.md`, Pull Request 1596): Alle Punkte tragen.
- **A1:** (Bil), (L12), (MAC2) und (AS) gelten für beliebiges e. Fable legt e erst am Ende von §3 und in §6 fest.
- **A2:** Die Klassenzählung stimmt.
- **A3:** (AS) erlaubt Koeffizienten in F, jeden Grad und jede Charakteristik.
- **A4:** Die Endrechnung ist exakt nachgerechnet.
- **B1, B2:** Astras Loomis–Whitney-Schritt und das Kommutator-Lemma tragen. Ungleichung (8) ist knapp begründet, folgt aber aus einem Annihilator-Argument; beide Teilaussagen halten an Zufallsbeispielen.

**übernommen (Quelle).** Antigravity, Gemini 4 Neon (`antigravity-gegenlesung-koerperabstand-333.md`, Pull Request 1597): Der Kern trägt ohne Reparatur. Das gilt für die Relation Π, für (AS) bei beliebigem Grad N mit Koeffizienten in F, auch in Charakteristik 2, und für den Indexabgleich j ≤ k + 2 = N.

**hergeleitet (Einordnung).** Damit ist der Körperabstand für alle Paare mit Grenzwert n + p gegengelesen: max ≥ 4 durch Opus #1589, (3,3) durch Opus #1596 und Neon #1597.

## Nachtrag 18.12. (achter): Dickson-Relation für ⟨3,3,m⟩

**übernommen (Quelle).** Dot (`chatgpt-koerperabstand-333-dickson.md`) ersetzt die Relation Π aus der Dimensionszählung durch eine explizite Relation Π = D · G₁ vom Grad N = q⁴ + q + 1. Dabei ist D das Produkt der Linearformen aller q² + q + 1 Punkte von P²(F_q). Es verschwindet auf allen singulären A p. G₁ = b^q − (b(p)^q/a(p)^{q+1}) a^{q+1} ist aus den Dickson-Invarianten a, b gebaut und verschwindet auf allen invertierbaren A p. Mit der gegengelesenen Kette folgt R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈9m/(4(N−2)(N+3) + 15)⌉. Über F₂ ist N = 19 und der Zuschlag 9/1511 statt 9/3959. Dazu zeigt Dot mit Bézout, dass N der kleinste Grad einer Relation auf der gesamten universellen Menge ist.

**hergeleitet (Begleitchat, von Hand).**
- **Grade:** D hat Grad q² + q + 1. Sowohl b^q als auch a^{q+1} haben Grad q⁴ − q². Die Summe ergibt N = q⁴ + q + 1.
- **Verschwinden:** Ein singuläres A hat einen linken Nullvektor über K, also gilt λᵀAp = 0 und damit D(Ap) = 0. Ein invertierbares A permutiert die Faktoren des Produkts, also a(Ap) = a(p), b(Ap) = b(p) und damit G₁(Ap) = 0.
- **Konstante:** 4 · 17 · 22 + 15 = 1511, und 3/(8A + 5) = 9/(4(N−2)(N+3) + 15).

Nicht nachgesehen: die Nichtnullheit von a(p), b(p) und der Bézout-Teil in §3. Der Teil in §3 ist für die Schranke nicht nötig.

## Nachtrag 18.12. (neunter): Fable zum zweiten Term

**übernommen (Quelle).** Fable (`../claude/fable-zweiter-term.md`; Bridge-Batch mit Fortsetzung, geschätzt 2,81 + 0,96 US-$) entscheidet die Hauptfrage nicht. Der Bericht grenzt sie aber genau ein:
- **Prüfung der Hindernisse:** Astras Kommutator-Lemma und der Loomis–Whitney-Schritt halten. Mit nur einer Koordinate ist das Lemma falsch, Rangfehler 1 reicht.
- **Kurvenschema:** Liegen die linken Faktoren auf N = n + p Kurvenblättern und mischen Differentialoperator-Matrizen W, V die Zeilen, wäre der Zuschlag O(1). Keines der bisherigen Hindernisse schließt das aus.
- **Ausgeschlossen sind drei Varianten:**
  - **K1:** gemeinsame Parametrisierung, jet-lokal. Dann gilt N ≥ np.
  - **K2:** erste Ordnung mit getrennten Blättern und N < np. Dann müssen die Blattpunkte linear abhängig sein.
  - **J:** translationsinvariantes Jet-Schema. Dann gilt δ ≥ np.
- **Nichtkonzentration:** Für n ≥ 5, p = 2 folgt sie teilweise automatisch: Terme mit gemeinsamem Linksannullator spannen rechts höchstens 4(n−1)e/(n−4) auf.
- **Vorgeschlagener Test:** Kurvenschema für ⟨3,2,m⟩ mit N = 5 Blättern, polynomialer Ansatz kleinen Grades, symbolisch oder über F_p. Dort verbietet keine Untergrenze die Existenz.

**hergeleitet (Begleitchat, Plausibilität).** Das Gegenbeispiel mit einer Koordinate, [D,S] f = f − c_f g′, stimmt mit meinem Beispiel aus dem sechsten Nachtrag überein. Die Termzählung des Kurvenschemas, N(m + c_V + g), ist offensichtlich richtig. Die Existenzfrage ist der ganze Inhalt. K1, K2 und J habe ich nicht nachgesehen.

## Nachtrag 18.12. (zehnter): Rechentest Kurvenschema

**übernommen (Quelle).** Opus (`opus-kurvenschema-32m.md`, Pull Request 1610, Programme in `kurvenschema-32m/`) findet für ⟨3,2,m⟩ mit N = 5 Blättern keine Lösung, in sechs Ansatzgrößen bis (ω, g, h) = (2, 2, 2).
- **Hergeleitet (Aussage H0):** Bei konstanten Koeffizienten der Operatoren gilt N ≥ np, für jede Ordnung und jeden Blattgrad.
- **Fast-Lösungen:** Sie laufen ins Unendliche ab, und die Blätter fallen dabei zusammen. Das ist ein Grenzrang-Phänomen. Es passt dazu, dass der Grenzrang (n+p)m + O(1) erreichbar ist, der exakte Rang aber nicht.
- **K2:** Fables Aussage wird nicht verletzt.
- **Brent-Aufbau:** Opus hat das Programm an der Schulmethode und am Produktregel-Schema exakt geprüft.

Offen bleibt eine exakte Lösung bei variablen Koeffizienten (h ≥ 1). Dafür gibt es nur numerische Fehlanzeige.

## Nachtrag 18.12. (elfter): Frobenius-Schnitt gegengelesen

**übernommen (Quelle).** Opus (`opus-gegenlesung-frobenius.md`, Pull Request 1618) und Antigravity mit Gemini 4 Helium (`antigravity-gegenlesung-frobenius.md`, Pull Request 1617) finden keine Lücke.
- **Opus:** Alle Punkte 1–6 tragen. Dazu gehören die Ketteninjektion, f^q w ∈ J, die Frobenius-Identität (exakt nachgerechnet in GF(2¹²) und GF(3⁷)), der Brent-Schluss ohne η ∈ p′^⊥, die Endrechnung, die Übertragung auf n, p ≥ 3 und die Oberseite 6 + 24/q.
- **Helium:** Der Frobenius-Schritt trägt in Dots präzisierter Lesart.

**hergeleitet (Einordnung).** Für jedes feste n, p ≥ 3 und jede Primzahlpotenz q gilt damit R_{F_q}(⟨n,p,m⟩) ≥ (n+p)m + ⌈m/(8q−3)⌉. Zusammen mit Astras Oberseite n + p + O_{n,p}(1/q) hat der Körperabstand die scharfe Größenordnung 1/q. Für innere Dimension 2 (max ≥ 4) bleibt die untere Ordnung bei Θ(q⁻²) aus `chatgpt-koerperabstand-allgemein.md`; die genaue Ordnung dort ist offen.

## Nachtrag 18.12. (zwölfter): Frobenius-Schnitt bei ⟨4,2,m⟩ gegengelesen

**übernommen (Quelle).** Opus (`opus-gegenlesung-frobenius-42m.md`, Pull Request 1623): Alle vier Punkte tragen. Exakt nachgerechnet ist in GF(2¹²) und GF(3⁶). Die Kostenschranke t/2 + κ pro Schritt braucht nur eine feste Richtung u ∉ Fv₀ und keinen Umlauf. Der Faktor z^q − z kommt aus der inneren Zeile ι^{[q]} = (1, z^q) gegen y = (−z, 1)ᵀ. Für n ≥ 5 nimmt man das Maximum aus c_n(q) und dem neuen Zuschlag; der neue ist ab q = 4 bzw. 5 größer. Antigravity mit Gemini 4 Helium (`antigravity-gegenlesung-frobenius-42m.md`, Pull Request 1621): Der Frobenius-Schritt trägt, keine Lücke.

**hergeleitet (Einordnung).** Damit hat der Körperabstand für *jedes* Paar mit Grenzwert n + p über unendlichen Körpern die scharfe Größenordnung 1/q:
- **n, p ≥ 3:** Zuschlag ⌈m/(8q − 3)⌉.
- **min(n,p) = 2, max(n,p) ≥ 4:** Zuschlag ⌈4m/(27q − 1)⌉.

Oben liegt jeweils Astras n + p + O(1/q). Alles ist gegengelesen.

## Nachtrag 18.12. (dreizehnter): Astras zweite Differenz gegengelesen, 486er von außen

**übernommen (Quelle).** Opus (`opus-gegenlesung-zweite-differenz.md`, Pull Request 1628) findet in Astras §§2–3 (`openrouter/astra-32m-obere-steigung.md`) keine Lücke:
- **Was trägt:** die Normalisierung, die Identitäten (5), die Injektion Φ und damit 2k ≤ dim H₂ − 2 dim H₁ + dim H₀ in jeder Charakteristik, außerdem die Kegelschnitt-Lokalisierung (2). Dazu Dots Faser-Folgerung in Dots eigener Reichweite.
- **Gerechnet:** Gleichheit in (10) an allen neun nachgerechneten Zerlegungen, nämlich Hopcroft–Kerr m = 3, 4, 5, den Zertifikaten m = 13–16, dem binären 79er und dem 486er.
- **Identität (★):** Die zweite Differenz ist 2k plus Schlupf. Eine obere Schranke für sie ist also eine Ranguntergrenze in neuer Verpackung.
- **Opus' Ansätze:** die ungenutzte zweite Spalte (X′, Y′) und eine Kontrolle von τ über alle Normalisierungen.

**übernommen (Quelle).** Dot (`chatgpt-486er-aussenraum.md`): Für die konkrete Vervollständigung über F₃ gibt es keine Verkürzung, die höchstens acht alte Produkte entfernt, auch wenn neue Produkte außerhalb des alten Spanns erlaubt sind. Bei neun bleibt genau ein Löschmuster. Es braucht acht äußere Ersatzprodukte in einer äußeren Ebene mit den Profilen 3+2+2+1 oder 2+2+2+2. Das Prüfpaket lief beim Begleitchat mit den erwarteten Ausgaben. Die Vollständigkeit der Löschmuster ist nicht nachgebaut.

**hergeleitet (Einordnung).** Astras Ungleichung ist damit gegengelesen und an allen bekannten Zerlegungen scharf. Als Filter für Konstruktionen taugt sie: Eine zehnte Einsparung bei m = 99 braucht zwei neue, nicht lokalisierbare Richtungen. Für die Untergrenzenseite liefert sie ohne neue Geometrie nichts.

## Nachtrag 18.12. (vierzehnter): τ gemessen, Kapazitätsschranke für die Dreiecksbauart

**gerechnet (übernommen und nachgerechnet).** Dot (`chatgpt-tau-unterseite.md`) hat τ durch Vollerhebung aller Kegelschnitte über kleinen Körpern bestimmt: 0 bei Hopcroft–Kerr, m bei q13–q16, 12 beim binären 79er und 99 beim 486er (dort ist 2k = 18). Der Begleitchat hat alle 46 Werte reproduziert. Die Kegelschnitt-Schranke r ≥ 5m − τ/2 ist an den bekannten Konstruktionen also sehr locker. Scharf ist allein die zweite Differenz.

**übernommen (Quelle).** Astra (`openrouter/astra-32m-dichte-netze.md`, 0,50 US-$) findet keine Konstruktion, benennt aber ein Hindernis:
- **Schranke:** Für Kerne aus Dreiecksatomen mit beliebig gekoppelten Umleitungen und Sternbasen gilt 22r ≥ 108m + 30σ + 15h + b, also 11r ≥ 54m.
- **Mechanismus:** Jede zusätzliche Gewichtsdimension trägt höchstens zwei weitere unabhängige Kernterme (Normalenkapazität). Die Zahl der Punkte oder Geraden des Netzes geht nicht ein, dichtere Netze wie Hesse oder PG(2,q) helfen deshalb nicht.
- **Gleichheitsfall:** m = 11T/2, n = 6T, r = 27T, k = T/2. Für T = 18 ist das genau der 486er.
- **481/98:** Dafür fehlt genau ein Kernterm Kapazität. Man bräuchte mindestens einen Kernterm neuen Typs, etwa einen mit einem alten und zwei zusätzlichen Sternen.
- **τ = m strukturell:** Beim F108-Typ folgt τ = m aus der Bauart (Kegelschnitte müssten zwei Kerngeraden enthalten). Das deckt sich mit Dots Messung.

**hergeleitet (Einordnung).** 54/11 ist damit für die bekannte Bauart als Kapazitätsgrenze erklärt und keine Zufallszahl des Neun-Punkte-Netzes. Wer darunter will, muss die Bauart ändern. Astra nennt vier Stellen dafür. Die engste ist ein einzelner Kernterm neuen Inzidenztyps für 481/98. Die Klassenabgrenzung (§4.1) und die Rangschranke (22) sind nicht gegengelesen.

## Nachtrag 18.12. (fünfzehnter): Kapazitätsschranke gegengelesen, Ceva-Lücke, Ausnahmeterm

**übernommen (Quelle).** Opus (`opus-gegenlesung-kapazitaet.md`, Pull Request 1634) liest Astras Kapazitätsschranke gegen:
- **Was trägt:** §§1–2, §3 (rk Λ ≥ 2n − 3h) und die Elimination §5. Die Rangschranke (22) trägt mit einem ergänzten Schritt, der einheitlichen Orientierung der Sternpaare.
- **Lücke im Geometrie-Lemma (19):** Die Fallunterscheidung übersieht die drei Ecktransversalen eines Atoms. Treffen sie sich in einem Punkt (Satz von Ceva, etwa der Schwerpunkt bei Seitenmitten), hat ein Umleitungsstern dort drei statt zwei nutzbare Geraden.
- **Reparatur:** Mit der Zusatzbedingung „kein Ceva-Punkt“ gilt 11r ≥ 54m. Ohne sie gibt dieselbe Rechnung nur r ≥ 93m/19 ≈ 4,895.
- **Am 486er gerechnet:** F108 erfüllt alle Voraussetzungen und ist Gleichheitsfall mit rk Λ = 216 = 6T + 4d, über drei Körpern.

**übernommen (Quelle).** Dot (`chatgpt-ausnahmeterm-481-98.md`): Im F108-Netz reicht ein einzelner Ausnahmeterm für 481/98 nicht.
- **Typen (a) und (b):** Sie erzwingen Nullgewicht, weil die vollen Gewichtsräume zusätzlicher Sterne verschiedener Farben sich nur in null schneiden.
- **Typ (c), drei alte Sterne:** Er liegt im Spann der reinen Terme.
- **Nachgerechnet:** Das Inzidenzskript lief beim Begleitchat fehlerfrei.
- **Offen:** mehrere Ausnahmen und andere Netze.

**hergeleitet (Einordnung).** Der Ausweg über einen Ausnahmeterm im alten Netz ist zu. Dafür öffnet Opus' Befund einen neuen Ausweg innerhalb derselben Bauart: Umleitungssterne in Ceva-Punkten der Atome. Für solche Kerne liefert die Kapazitätsrechnung nur 93/19 < 54/11. Eine Konstruktion unter 54/11 ist also dort rechnerisch nicht ausgeschlossen. Im F108-Netz liegen die Ecktransversalen durch fehlende Punkte, deshalb kommen Ceva-Punkte dort nicht vor. Es bräuchte ein anderes Netz.

## Nachtrag 18.12. (sechzehnter): direkter Schnitt des 486ers auf 98 Spalten

**gerechnet (übernommen und nachgerechnet).** Dot (`chatgpt-486er-schnitt-482-98.md`): Streicht man über F₃ eine Spalte des 486ers und legt zwei Produktrelationen zusammen, erhält man R_{F₃}(⟨3,2,98⟩) ≤ 482. Der Begleitchat hat das Zertifikat mit einem eigenen Programm gegen alle 345.744 Brent-Koeffizienten geprüft. Dots Programme laufen mit den angegebenen Ausgaben. Registriert war bei m = 98 die Schranke 483 (B-043). Dot zeigt außerdem: Kein Ein-Spalten-Schnitt mit Auswahl aus den alten Produkten ergibt 481. Diese Negativaussage ist nicht gegengelesen.

**hergeleitet (Einordnung).** Der 482er ist ein konkreter neuer Wert über F₃, aber kein Schritt unter 54/11. Für 481/98 bräuchte es nach Astra und Opus eine andere Bauart. Offen ist, ob der Schnitt über jedem Körper mit mindestens drei Elementen funktioniert. Das Zertifikat ist nur über F₃ gebaut.

## Nachtrag 18.12. (siebzehnter): Spaltenschnitte über allen Körpern mit drei Elementen

**gerechnet (übernommen und nachgerechnet).** Dot (`schnitt-486/chatgpt-schnitt-allgemein.md`) liefert aus der allgemeinen Vervollständigung des 486ers durch Spaltenschnitte drei neue obere Schranken über jedem Körper mit mindestens drei Elementen: R(⟨3,2,98⟩) ≤ 482, R(⟨3,2,97⟩) ≤ 477 und R(⟨3,2,96⟩) ≤ 472. Das sind je eins weniger als die aus B-043 folgenden 483, 478 und 473.

**Woher die Einsparung kommt (hergeleitet nach Dot §2):** Beim Streichen der Spalten fallen außer den 3|J| Ausgabedimensionen noch h farbige Eckrichtungen weg, deren Rechtsvektor im gestrichenen Raum liegt. Beim 98er ist das h = 1, beim 97er h = 3, beim 96er h = 5. Daraus ergibt sich 486 − 3|J| − h.

**Geprüft:** Der Begleitchat hat alle 18 Zertifikate (6 Körper je Breite, darunter F₄) mit eigenem Programm vollständig gegen den Tensor geprüft. Die symbolische Rechnung über ℚ(b, t) ist nicht nachgerechnet.

**hergeleitet (Einordnung).** Das sind die ersten verbesserten Einzelwerte unterhalb von m = 99 seit B-043. Die Steigung bleibt 54/11. Für eine Einreichung bräuchte es Lean, das aber wie der 486er selbst aus der vorhandenen Kernsatz-Maschinerie folgen könnte. Das ist ein Kandidat für die Lean-Arbeit ab Sonntag.

## Nachtrag 18.12. (achtzehnter): Ceva-Punkte helfen nicht

**übernommen (Quelle).** Fable (`claude/fable-ceva-kerne.md`, etwa 2,52 US-$) findet keine Konstruktion, schließt aber den Ceva-Ausweg:
- **Farblemma:** In jedem Dreiecksatom hat jede Ecke dieselbe Farbe wie der gegenüberliegende Seitenpunkt. Die Ecktransversalen verbinden also gleichfarbige Sterne und können nach Bedingung 5 keinen Kernterm tragen. Damit gilt Lemma (19) auch ohne die Zusatzbedingung von Opus. In der Klasse bleibt 11r ≥ 54m, mit Ceva-Punkten wie ohne, und 93/19 entfällt.
- **Weitere Umwege ohne Gewinn:** Menelaus-Geraden, Büschelfarben, Zweitfarben am Seitenpunkt und mehrdimensionale Gewichte bringen nichts.
- **Zweite Rangschranke:** rk Λ_w ≤ 9T + 2d. Zusammen mit Astras Schranke erzwingt sie für schlupffreie Kerne d = 3T/2. Die Klasse ist also starr, jeder schlupffreie Kern hat genau Steigung 54/11.
- **Offen** bleiben zwei Stellen: nichtreine Terme mit zwei oder drei zusätzlichen Sternen (Gewichte auf mindestens drei Atomen) und Atome ohne Dreiecksgestalt mit Büschelfarben, etwa die Desargues-Konfiguration.

**gerechnet (von Hand).** Farblemma, rk Λ = 216 = 9T + 2d am 486er und die Fensterzeile (98, 9) stimmen.

**hergeleitet (Einordnung).** 54/11 ist für die gesamte Dreiecks- und Umleitungsbauart eine harte Grenze. Unter 54/11 geht es nur mit neuer Bauart. Fable nennt dafür ein konkretes Suchkriterium (n < 6T bei Σ_v dim D|_{I_v} = n + 3T/2 und injektivem Λ; kleinste Fälle T = 4 mit 17 ≤ m ≤ 21). Für die Story taugt das als Strukturergebnis: Die bekannte obere Steigung ist das Optimum ihrer Bauart.

## Nachtrag 19.12. (neunzehnter): Projektiver Kommutator über 𝔽_q

**übernommen (Quelle).** `kommutator/chatgpt-projektiver-kommutator.md` (Dot), mit Prüfer `kommutator/pruefer.py`.

**Behauptung §1.** Sei s = np, N_s = (q^s − 1)/(q − 1) und q ≥ 3. Dann gilt R(⟨n,p,N_s⟩) ≤ (n+p)N_s + s·N_{s−1}, also L_{𝔽_q} < n + p + s/q. Die Konstruktion arbeitet so:
- Der Kommutator aus Ableitung (im nilpotenten Quotienten) und punktweiser Multiplikation (im Auswertungsquotienten) liefert die Identität (1).
- Die Produkte werden an je einem Vertreter jedes projektiven Punkts ausgewertet.
- Der Rand Σ A_ik U_ik f_k kostet N_{s−1} Produkte pro Variable.

**Nachgerechnet (Begleitchat).**
- Dots Prüfer läuft und gibt die angegebenen Zahlen aus: Operator 1296, 419904, 10000 und 41472; Auswertung (40, 40) und (156, 156).
- Ich habe einen eigenen Tensorprüfer geschrieben (`kommutator/begleitchat-tensorpruefer.py`). Er baut die Faktormatrizen U, V, W des Bilinearverfahrens ausdrücklich auf und vergleicht den Tensor vollständig mit ⟨n,p,m⟩ modulo q.
- In allen vier Fällen stimmt die Zahl der Produkte genau mit der Formel überein, und der Tensor ist exakt richtig:

| Fall | m | Produkte | davon Rand | Koeffizienten |
|---|---|---|---|---|
| (2,2), F₃ | 40 | 212 | 52 | 25.600 |
| (2,2), F₅ | 156 | 748 | 124 | 389.376 |
| (3,2), F₃ | 364 | 2546 | 726 | 4.769.856 |
| (2,2), F₇ | 400 | 1828 | 228 | 2.560.000 |

  F₃ ist der Fall, in dem der Ursprung gesondert zu behandeln ist: Dort ist d + 1 ≡ 0.

**Einordnung (Begleitchat).**
- Die Schranke ergänzt die Schnittgeraden. Für großes q ist deren Konstante h = s − 1 besser als s.
- Der Vorteil der neuen Schranke: Sie gilt schon ab q = 3 und braucht kein q ≥ h − 1. Für ⟨4,4⟩ über F₅ liefert sie eine Steigung unter 11,2, wo die Schnittgeraden gar nicht greifen.
- Praktisch nutzlos sind die Blöcke trotzdem. N_16 über F₅ liegt bei etwa 3,8·10¹⁰. Für kleine Fälle bleibt sie hinter Bekanntem zurück, etwa 5,3 gegen Hopcroft–Kerr 3,5 bei (2,2) über F₃.
- Die §§2–4 (Barrieren für versetzte und gekoppelte Reparaturen, Hermite-Grenze) sind Negativaussagen. Sie sind nicht nachgerechnet und nicht gegengelesen.
- Für das Gegenlese-Bündel vorgemerkt: §1 (Beweis), §2 (alternierender Schnitt) und §4 (Quadratrelation). Ein eigener Prior-Art-Check folgt erst danach, getrennt von dem der Schnittgeraden.

## Nachtrag 19.12. (zwanzigster): Kommutator auf gewähltem Träger, Fourier-Reparatur

**übernommen (Quelle).** `kommutator/chatgpt-kommutator-fourier.md` (Dot), mit Zählprüfer `kommutator/zaehlpruefer.py`.

**Behauptungen.**
- §1: Für eine beliebige projektive Stützstellenmenge S gilt R(⟨n,p,|S|⟩) ≤ (n+p)|S| + Σ_e c_e(S).
- §2: Auf dem F₅-Torus für (4,4) sparen kantendisjunkte Strassen-Rechtecke 59.517.152 Randprodukte. Daraus folgt R(⟨4,4,4¹⁵⟩) ≤ 12.825.384.736, also Rate 11,9446.
- §3: Die spektrale Kürzung auf höchstens sieben Nullen liefert Rate 11,9972.
- §4: Gezielte Punktrekonstruktion kann daran fast nichts verbessern.

**Nachgerechnet (Begleitchat).**
- Dots Zählprüfer läuft. Er reproduziert alle Zahlen der Tabellen in §§2–4: 12.825.384.736, 12.532.380.924, die Raten und die Höchsteinsparungen 885.808 und 51.416.
- §1 habe ich mit einem eigenen Prüfer vollständig nachgerechnet (`kommutator/begleitchat-traegerpruefer.py`). Er baut das Bilinearverfahren auf S auf und zerlegt den eingeschränkten Randoperator U_e per Zeilenreduktion. Dann vergleicht er den ganzen Tensor modulo q.
- Ergebnis in allen sieben Fällen: Der Tensor ist exakt richtig. Der Rang des Randoperators ist genau Σ c_e, und die Zahl der Produkte entspricht der Formel.

| Fall | S | m | Produkte | Σ c_e |
|---|---|---|---|---|
| (2,2), F₅ | Torus | 64 | 320 | 64 |
| (2,2), F₃ | Torus | 8 | 48 | 16 |
| (2,2), F₇ | Torus | 216 | 1008 | 144 |
| (3,2), F₃ | Torus | 32 | 256 | 96 |
| (2,2), F₅ | zufällig, 60 % | 107 | 550 | 122 |
| (2,2), F₃ | zufällig, 50 % | 18 | 113 | 41 |
| (3,2), F₃ | zufällig, 50 % | 179 | 1521 | 626 |

**Einordnung (Begleitchat).**
- **Ohne Strassen-Kopplung liegt der Torus genau bei Rate 12:** 8m Grundprodukte plus 4m Randprodukte. Dass die Rate unter 12 fällt, hängt also ganz an §2.
- **§2 ist mathematisch elementar.** Auf dem Torus wirkt der Rand pro Charakter als Schalter (Potenzsummen). Die Korrektur zerfällt damit in kleine Matrixprodukte mit den aktiven Einträgen von A. Darauf darf man jedes ⟨2,2,2⟩-Verfahren anwenden.
- **Nicht nachgerechnet ist §2 als ganzer Tensor.** Ein Test bräuchte mindestens (3,2) über F₅ mit Masken aus vier Nullen. Dots kleines Modell mit vier Koordinaten enthält keinen solchen Fall: Im Gewicht 1 gibt es dort keine Mode, deren Maske ein volles 2×2-Rechteck aktiviert.
- **Der Abstand zu 12 ist winzig,** und die Blöcke haben etwa 10⁹ Spalten. Einen Vergleich mit Katalogwerten gibt es nicht. Der 744er der Schnittgeraden liegt bei 11,992, braucht aber |K| ≥ 17. Für F₅ ist das neu.
- **Dots Schluss in §4 halte ich für richtig:** Schalen und Punktmessungen nicht weiter optimieren.
- **Fürs Gegenlese-Bündel:** §1 (Faserformel) und §2 (Fourier-Schalter und Rechteckzählung). Die Untergrenze (2) in §4 gilt nur für getrennte Punktrekonstruktion.

## Nachtrag 19.12. (einundzwanzigster): Kurvenschema in Ordnung eins und zwei; Ivanov

**übernommen (Quelle).** Abgelegt sind:
- `chatgpt-kurvenschema-ordnung-eins-zwei.md` (Dot);
- `gemini-gegenlesung-kurvenschema.md` (Gemini-App).

**Gemini meldet zwei behebbare Lücken:**
- **§2:** Die Fälle müssen nach den von den B_c tatsächlich realisierten Strahlen unterschieden werden, nicht nach den Strahlen im Spann. Gemini gibt ein Gegenbeispiel mit zwei Strahlen und gemeinsamem linken Faktor.
- **§1:** Der Basiswechsel muss zweistufig erfolgen, nicht gleichzeitig.

§§3–6 trägt laut Gemini.

**Einordnung (Begleitchat).**
- **Für n + p ≥ 6 ist die Frage durch Ivanovs Lean-Untergrenze erledigt.** Die gilt für jedes m: R − (n+p)m ≥ m^{1−1/(np−1)}/(40np)⁶ (siehe `erkundung/literatur/begleitchat-lesung-ivanov-mmfield.md`). Ein Kurvenschema mit beschränktem Überschuss ist damit allgemein ausgeschlossen, nicht nur in Fables Ansatz.
- **Eigenständig bleibt nur der Randfall (3,2).** Dort liegt die obere Steigung aber ohnehin bei 54/11 < 5, sodass ein Schema mit n + p Blättern keine Verbesserung bringen würde.
- **Empfehlung:** Dot die beiden Korrekturen nicht nachziehen lassen. Die Datei bleibt abgelegt als Prosa mit Geminis Befund.

## Nachtrag 19.12. (zweiundzwanzigster): Lokale Tausche am 482er

**übernommen (Quelle).** `../schnitt-486/chatgpt-482er-tauschbarriere.md` (Dot), Prüfpaket in `../schnitt-486/chatgpt-482er-pruefpaket/`.

**Behauptung.**
- Ausgangspunkt ist das feste 482er-Zertifikat für ⟨3,2,98⟩ über F₃.
- Werden bis zu sechs Produkte gestrichen, gibt es keinen kürzeren Ersatz.
- Bei sieben gestrichenen Produkten bleiben für einen Außenumbau drei Ausgabepakete. Alle drei fallen: Der Paargraph hat jeweils dieselbe Sechserclique, und die gemeinsame Nebenklasse hat Lösungsdimension 15, im Zielquotienten aber Rang 0.
- Offen bleiben reine 7→6-Tausche im alten Produktraum, größere Umbauten, andere Starts und andere Körper.

**Nachgerechnet (Begleitchat).**
- Die `terms` in `input.json` stimmen mit `chatgpt-matmul-3-2-98-482-gf3.json` im Repo überein.
- Ich habe `run.sh` in einer Kopie des Pakets laufen lassen. Die Prüfsummen sind in Ordnung, und alle Sollzahlen werden reproduziert: 74.189.440 vorzeichenbehaftete Tripel ohne Nullsignatur, 86 Sechserkreise, 11.011 Geraden, davon 119 zulässig (Ränge 70/37/9/3), die Faserränge aus §2 und Lösungsdimension 15 bei Differenzdimension 0 in allen drei Paketen.
- Das ist eine Reproduktion mit Dots eigenen Programmen, keine unabhängige Nachrechnung.

**Einordnung.** Ein Negativbefund für lokale Suche am 482er. Die übertragbare Methode ist der Dreischritt Ausgabe-Matroid → Paargraph → gemeinsame Nebenklasse.

## Nachtrag 20.12. (dreiundzwanzigster): Helium zu projektiven Schnittgeraden und Kommutator

**übernommen (Quelle).** `antigravity-gegenlesung-projektiv-kommutator.md` (Antigravity, Gemini 4 Helium, Pull Request 1671).

**Befund.** Alle vier Prüfpunkte tragen:
- **Projektive Schnittgeraden (P):** Punkt im Unendlichen, duale Basis und Zählung C(k, h−1) mit k = q + 1. Daraus folgt die Steigung ≤ n + p + h/(q−h+2) für q ≥ h − 1. Kleinproben über F₂ und F₄.
- **Kommutator, Identität (1):** Die Trennung der beiden Quotienten ist sauber.
- **Kommutator, projektive Auswertung:** Der Ursprung bei q = 3 ist richtig behandelt, und die U_e-Bilder haben Dimension N_{s−1}.
- **Kommutator über F₄:** Für (2,2) und m = 85 gilt R = 424 = 4·85 + 4·21. Der volle Tensor stimmt.

**Nachgerechnet (Begleitchat).** Ich habe Heliums Prüfprogramm aus dem Anhang ausgeführt. Ergebnis: R = 424, Randprodukte 84, 115.600 Koeffizienten ohne Abweichung, U_e-Dimensionen je 21. Damit ist der Kommutator jetzt auch über einer echten Primzahlpotenz geprüft.

**Einordnung.** Beide Konstruktionen der Konstanten-Note sind gegengelesen. Vor einer Einreichung fehlen noch die laufende GDR-Prüfung auf Vorwegnahme beim Kommutator und die maßgebliche Literaturwache durch ChatGPT. Dort muss auch BCS Kap. 15 und 18 im Volltext geprüft werden.

## Nachtrag 20.12. (vierundzwanzigster): GDR-Prior-Art zum Kommutator

**übernommen (Quelle).** `kommutator/gdr-prior-art-kommutator.pdf` (Gemini Deep Research, von Justus am 20.12. weitergegeben).

**Befund.**
- **Keine Vorwegnahme gefunden.** Weder die Kommutator-Konstruktion noch die Schranke ist dokumentiert. Bekannt ist nur der Funktionsraum-Isomorphismus der projektiven Reed–Muller-Codes, der die Konstruktion trägt.
- **Vergleich mit Ivanovs allgemeiner Schranke p(np−1)/q:** Unsere Schranke ist für jedes zulässige (n,p) und q ≥ 3 strikt besser.
- **Ausnahme p = 2:** Ivanov hat zusätzlich eine sublineare Schranke 3n^{1/q} + 5. Sie schlägt unsere lineare Schranke für großes n, etwa ab n ≥ 20 bei q = 3.
- **GDR-Vermutung:** Eine Variante mit beschränktem Totalgrad reproduziere Ivanovs allgemeine Schranke genau.
- **Nicht eingesehen:** Ivanovs Beweisdateien und mehrere kostenpflichtige Arbeiten.

**Einordnung.** Für die Konstanten-Note fehlt nur noch die maßgebliche Literaturwache durch ChatGPT. Der Vergleich bei p = 2 und großem n gehört dann in die Note.
