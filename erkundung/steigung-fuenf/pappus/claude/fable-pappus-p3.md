Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-artige Verfahren für ⟨4,2,m⟩: Kernsatz in vier Dimensionen, Reye-Konfiguration, ⟨4,2,14⟩ mit 89 Produkten

Antwort auf `erkundung/steigung-fuenf/pappus/auftrag-fable-pappus-p3.md`. Gewähltes Format: ⟨4,2,m⟩. ⟨3,3,m⟩ habe ich nicht bearbeitet (§9).

## 0. Ergebnis

| Nr. | Aussage | Belegart | Fehlender Schritt |
|---|---|---|---|
| 1 | ⟨4,2,14⟩ hat über ℚ ein Verfahren mit **89** Produkten. Der Katalogwert ist 90 in jeder Körperklasse. | gerechnet (Programm): alle 12 544 Brent-Gleichungen exakt in Brüchen, mit zwei getrennt geschriebenen Prüfern; Datei `fable-pappus-p3/reye_4x2x14_r89_q.json` | Nachrechnung durch den Begleitchat. Ob 89 außerhalb der Messlatte schon bekannt ist, habe ich nicht nachgesehen. |
| 2 | Dieselbe Länge 89 gilt über jedem Körper der Charakteristik ≠ 2, 3. | gerechnet (Programm): Die ℚ-Datei hat nur Nenner mit den Primteilern 2, 3, 5, 7, 13; für 5, 7 und 13 gibt es eigene Dateien, modulo p nachgerechnet | Charakteristik 3: über F₃ nichts gefunden, F₉ nicht versucht. Charakteristik 2: Die Konfiguration fällt dort zusammen. |
| 3 | Neue Steigung 89/14 ≈ 6,3571 für ⟨4,2,m⟩ statt 70/11 ≈ 6,3636, bei Charakteristik ≠ 2, 3. Durch Blocksummen mit Katalogwerten außerdem ⟨4,2,25⟩ ≤ 159 (Katalog 160) und ⟨4,2,28⟩ ≤ 178 (Katalog 179). | hergeleitet (Prosa) aus Nr. 1, 2 und der Messlatte | keiner außer Nr. 1 |
| 4 | Der Konstruktionssatz (Sätze A und B aus `fable-kernsatz.md`) gilt wörtlich für ⟨n,2,m⟩. Im ausgeglichenen Fall ist r = (3n+1)m/2 − e/2, für n = 4 also r = 6,5m − e/2 und m = (2ℓ − e)/3. | hergeleitet (Prosa); für n = 4 an fünf Kernen gerechnet (Programm) | Gegenlesung; Lean. Der Treffer Nr. 1 hängt nicht daran, er ist ein ausgeschriebenes Verfahren. |
| 5 | Die Katalogverfahren ⟨4,2,5⟩ mit 32, ⟨4,2,8⟩ mit 51 und ⟨4,2,11⟩ mit 70 haben genau diese Kernform, mit ℓ = 8, 13, 18 Kerntermen. In r = 6,5m − e/2 sind das e = 1, 2, 3. Das 32er-Verfahren liegt auf der Reye-Konfiguration. | gerechnet (Programm) an den Lille-Dateien | keiner |
| 6 | Die Reye-Konfiguration (12 Punkte, 16 Geraden in P³) ist das räumliche Gegenstück zum Pappus-Netz: Auf ihr liegen Kerne für 32 bei m = 5, 51 bei m = 8, 64 bei m = 10, 70 bei m = 11 und 89 bei m = 14. | gerechnet (Programm), je ein ausgeschriebenes Verfahren über ℚ | keiner |
| 7 | Neu gegenüber der Ebene ist der Dreifachstern: drei nicht komplanare Geraden durch einen Punkt mit Gewichten vom Rang 2. In der Ebene braucht ein Stern mindestens 2 Terme je Rangeinheit, im Raum 3/2. | hergeleitet (Prosa), nur als notwendige Bedingung | Eine hinreichende Bedingung fehlt; die Gültigkeit jedes Kerns ist eine Rangrechnung. |
| 8 | Ob das Muster ℓ = 5e + 3 weiterläuft (e = 5: 108 bei m = 17; e = 6: 127 bei m = 20), ist nicht entschieden. Bester Zwischenstand der Suche: e = 6 mit Defekt 1. | offen | längere Suche, oder ein Bauprinzip statt Suche |

## 1. Lesestand und Vorgehen

**übernommen (Quelle)** — Repo `main` bei `c5a0c96a5d106880e9881e785b8adfde66a8bce9` (17.12.2026). Gelesen: der Auftrag; `CLAUDE.md`; `erkundung/LANDKARTE.md` §1.3, §1.4, §5, §6, §12; `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` ganz; `erkundung/ideensammlung.md`; `erkundung/format-npm/chatgpt-benchmark-obergrenzen.md` (Tabellen zu ⟨4,2,m⟩ und ⟨3,3,m⟩, Quellen- und Feldregeln); `versuche/README.md`, `versuche/V-H1-hesse-superatom-suche.md` und `versuche/V-QA1-pappus-quotientenabstieg.md` im Anfang. Nicht gelesen: `PROTOKOLL.md` außer den Überschriften, `STATUS.md`, `LOG.md`, `chatgpt-kernsatz-sternquotient.md`, die Lesenotiz zu den dichten Blöcken, `chatgpt-pappus-g2.md`, `eintragstext-pappus.md`, die Barrieren-Berichte.

**übernommen (Quelle)** — Von fmm.univ-lille.fr habe ich die Tensordateien `2x4x5`, `2x4x8`, `2x4x11`, `2x4x14` geladen (Abruf 17.12.2026). Sonst keine Literatur.

**hergeleitet (Prosa)** — Ich habe ⟨4,2,m⟩ gewählt, weil der Konstruktionssatz dort ohne Änderung gilt (§2) und die Bilanz sofort zeigt, wo die Katalogwerte stehen. Bei ⟨3,3,m⟩ müsste erst der Grundbaustein neu gefunden werden (§9).

## 2. Der Konstruktionssatz für ⟨n,2,m⟩

**hergeleitet (Prosa)** — Bezeichnungen wie in `fable-kernsatz.md` §1, nur mit g, h ∈ Kⁿ und Matrizen in K^{n×m}. Die Schlitzformen, die drei Farben mit σᵏ und τᵏ, der Kernterm (g, h, ρ, s) mit Q = gρᵀ, W¹ = gsᵀ, W² = hρᵀ, W³ = (g + h)(ρ − s)ᵀ und die Gleichung (3) benutzen nirgends n = 3.

**hergeleitet (Prosa)** — **Satz A_n.** Sind die Q_t linear unabhängig modulo P₁ + P₂ + P₃ und ist diese Summe direkt (Bedingungen (Z1), (Z2)), dann hat ⟨n,2,m⟩ ein Verfahren mit 2nm − ℓ Produkten. Herleitung wörtlich wie Satz A und Folgerung A′: Die Basis von K^{n×m} hat nm Elemente, davon ℓ Kernterme mit je einem Produkt und nm − ℓ Rang-1-Matrizen mit je zwei.

**hergeleitet (Prosa)** — **Satz B_n.** Ein Kern ist definiert wie dort, die Normale η_t wird durch den Annullator N_t = {ξ : ξ·g_t = ξ·h_t = 0} der Dimension n − 2 ersetzt. Ψ_n ist die Abbildung, die einem Paar (ξ_t, υ_t)_{t} mit ξ_t, υ_t ∈ N_t die Sternsummen Σ_{t∈c} a_t ⊗ λ_{t,c} zuordnet, mit λ_{t,1} = υ_t, λ_{t,2} = −ξ_t, λ_{t,3} = ξ_t − υ_t. Dann gilt:

- rk R ≤ D − e;
- rk Ψ_n + D ≤ n·rk R;
- bei Gleichheit erfüllt die allgemeine Lösung Φ von RΦᵀ = 0 die Bedingungen (Z1), (Z2), und ⟨n,2,m⟩ hat mit m = 2ℓ − rk R ein Verfahren mit 2nm − ℓ Produkten.

Herleitung: Schritt 1 des dortigen Beweises gibt dim U = nm − dim ker Ψ_n, weil Θ ⟂ U genau heißt, dass Θρ_t und Θs_t in N_t liegen. Schritt 2 ist unverändert. Schritt 3 gibt nm − (2(n−2)ℓ − rk Ψ_n) ≤ 4ℓ − D, und mit m = 2ℓ − rk R ist das die Ungleichung. ∎

**hergeleitet (Prosa)** — **Bilanz.** Ist Ψ_n injektiv und rk R = D − e, dann ist (n − 1)D = (2n − 4)ℓ + ne, m = (2ℓ − e)/(n − 1) und

r = 2nm − ℓ = (3n + 1)m/2 − e/2.

Für n = 3 ist das 5m − e/2 (Folgerung B′). Für n = 4 ist es **r = 6,5m − e/2**, m = (2ℓ − e)/3, 3D = 4ℓ + 4e. Der erste Summand ist die Hopcroft–Kerr-Steigung. Ist Ψ_n nicht injektiv, mit Kern der Dimension κ, dann steht e − κ an der Stelle von e.

**hergeleitet (Prosa)** — Bedeutung von e. e ist die Zahl der unabhängigen Abhängigkeiten unter den Sternrelationen. Eine solche Abhängigkeit ist eine Funktion a auf den Termen, deren Einschränkung auf jeden Stern eine Relation dieses Sterns ist. Ohne solche Abhängigkeiten kommt kein Kern unter (3n + 1)m/2.

**hergeleitet (Prosa)** — Vergleich der Dichten. Mit ℓ = L·e ist r/m = (3n+1)/2 − (n−1)/(2(2L−1)). Für n = 3 und L = 6 ist das 54/11. Für n = 4 und L = 6 ist es 70/11. Der Katalogwert 70/11 hat also dieselbe Kerndichte wie F108. Unter 70/11 kommt man genau mit ℓ < 6e.

**gerechnet (Programm)** — Probe für n = 4. `kp.py` rechnet zu einem Kern R, Φ, m und den Defekt z = ℓ + Σ dim P_k − dim(Spann der Q und W) modulo einer Primzahl. z = 0 ist (Z1) und (Z2). `exact.py` baut bei z = 0 das Verfahren nach Satz A in Brüchen und zählt die verletzten Brent-Gleichungen. Bei fünf Kernen (§5, §6) kam m wie in der Bilanz und null Verletzungen heraus.

## 3. Buchführung der Sterne

**hergeleitet (Prosa)** — **Fülle.** Sei c ein Stern am Punkt p mit Gewichtsraum A_c vom Rang k_c. Die Geraden der Terme durch p haben Richtungen d_t im Tangentialraum T_p = Kⁿ/p. Bei x = 0 und rk R = D − e muss der Block von Ψ_n zu c den vollen Rang (n − 1)k_c haben. Das heißt: Es gibt keine lineare Abbildung Z ≠ 0 von A_c nach T_p mit Z(a_t) ∈ K·d_t für alle t ∈ c. Jeder Term stellt n − 2 Bedingungen an die (n − 1)k_c Unbekannten, also

|c| ≥ (n − 1)/(n − 2) · k_c.

Für n = 3 sind das zwei Terme je Rangeinheit, für n = 4 nur 3/2.

**hergeleitet (Prosa)** — **Dreifachstern.** Drei Terme auf drei nicht komplanaren Geraden durch p mit Gewichten a, b, a + b (paarweise unabhängig) bilden einen vollen Stern vom Rang 2: Aus Z(a) = x·d₁, Z(b) = y·d₂ und Z(a + b) ∈ K·d₃ folgt x = y = 0. In der Ebene gibt es das nicht. Gleichwertig: Die drei Terme teilen sich eine einzige Matrix W.

**hergeleitet (Prosa)** — **Zählung.** Aus 3D = 4ℓ + 4e wird

4e = Σ_{Sterne c} (3k_c − (4/3)|c|).

Ein Doppelpunkt (|c| = 2, k_c = 1) trägt 1/3 bei, ein Stern mit 4 Termen vom Rang 2 trägt 2/3, ein Dreifachstern 2, ein Stern mit 6 Termen vom Rang 4 trägt 4. Nur mit Doppelpunkten ist ℓ = 8e, das ist die Steigung 6,4. Jeder Dreifachstern spart drei Terme: Mit J Dreifachsternen und sonst Doppelpunkten ist ℓ = 8e − 3J. Die Katalogwerte bei m = 5, 8, 11 haben ℓ = 5e + 3.

**hergeleitet (Prosa)** — Die Zählung allein würde ℓ ≥ 2e erlauben. Das ist unerreichbar, denn es gäbe r = 6m, unter der Untergrenze 6m + 3. Zwischen ℓ = 2e und dem Katalog bei ℓ = 6e entscheidet die globale Bedingung z = 0, nicht die lokale Zählung. Eine notwendige globale Bedingung ist die Vererbung: Jede Teilmenge der Terme mit ihren eigenen Relationen erfüllt wieder die Ungleichung aus Satz B_n, und Teilmengen in einer Ebene erfüllen die schärfere Ungleichung für n = 3.

## 4. Die Katalogverfahren sind Kerne

**gerechnet (Programm)** — `parse_lille.py` und `analyze2.py` lesen die Lille-Dateien und sortieren die Produkte nach den Rängen der Faktoren. In der Schreibweise ⟨4,2,m⟩ (A ist 4×2, B ist 2×m):

| m | Länge | Produkte mit Rang 2 in A und in B | übrige Produkte, Rang 1 in A und in B | 2·(4m − ℓ) |
|---:|---:|---:|---:|---:|
| 5 | 32 | 8 | 24 | 24 |
| 8 | 51 | 13 | 38 | 38 |
| 11 | 70 | 18 | 52 | 52 |
| 14 | 90 | 22 | 68 | 68 |

**gerechnet (Programm)** — Das 70er-Verfahren steht schon in den drei Farben des Konstruktionssatzes. Seine 18 Kernterme liegen auf 10 Geraden durch 11 Punkte, die Sternrelationen haben D = 28, der Raum der Abhängigkeiten hat e = 3. Das ist die Bilanz: 3·28 = 4·18 + 4·3 und m = (36 − 3)/3 = 11. Die Gewichte sind die sechs Punkte x, y, z, x − y, y − z, x − z eines vollständigen Vierseits. Am Punkt (1,1,0,0) sitzen zwei Dreifachsterne.

**gerechnet (Programm)** — Das 51er-Verfahren hat nach einem Vorzeichenwechsel der inneren Basis dieselben drei Farben. Es besteht aus zwei 3×3-Gittern auf Quadriken (je sechs Terme, neun Doppelpunkte) mit einer gemeinsamen Geraden und einem dreizehnten Term ohne Gewicht, der an zwei seiner Ecken je einen Dreifachstern bildet. D = 20, e = 2.

**gerechnet (Programm)** — Das 32er-Verfahren hat acht Kernterme und zwölf Rang-1-Punkte. Diese zwölf Punkte sind genau e_i ± e_j, die Punkte der Reye-Konfiguration. Die Datei benutzt fünf verschiedene Rahmen der inneren Basis, steht also nicht in den drei Farben; §5 gibt ein Verfahren derselben Länge in drei Farben.

**hergeleitet (Prosa)** — Folgerung für die Frage des Auftrags: Das Prinzip steckt im Katalog schon drin. Die Werte 32, 51, 70 sind e = 1, 2, 3 in r = 6,5m − e/2. Der Katalogwert 90 bei m = 14 hat e = 2 und ist damit schwächer als das Muster.

## 5. Die Reye-Konfiguration

**übernommen (Quelle)** — Aus dem Gedächtnis, klassische Geometrie: Die Reye-Konfiguration hat 12 Punkte und 16 Geraden in P³, je 3 Punkte auf einer Geraden, je 4 Geraden durch einen Punkt. Ein Modell sind die acht Ecken eines Würfels, sein Mittelpunkt und die drei Fernpunkte der Kanten, mit den zwölf Kanten und vier Raumdiagonalen. Ein anderes sind die Punkte e_i ± e_j, die Wurzeln von D₄.

**gerechnet (Programm)** — `reye.py` baut das Modell e_i ± e_j und zählt nach:

- 12 Punkte, 16 Geraden, 4 Geraden je Punkt.
- Die Punkte zerfallen in drei Klassen zu je vier: Träger {1,2} oder {3,4}; {1,3} oder {2,4}; {1,4} oder {2,3}. Jede Gerade hat einen Punkt aus jeder Klasse. Die Klassen sind die drei Farben.
- Je drei der vier Geraden durch einen Punkt sind nicht komplanar. An jedem Punkt sind also Dreifachsterne möglich.
- In Charakteristik 2 fallen e_i + e_j und e_i − e_j zusammen. Die Konfiguration braucht 2 ≠ 0, wie das 32er-Verfahren.

**gerechnet (Programm)** — Die 16 gerahmten Geraden. g ist ein Vielfaches des Punkts der Farbe 1, h eines der Farbe 2, g + h eines der Farbe 3.

| Nr. | g | h | g + h |
|---:|---|---|---|
| 0 | (1,1,0,0) | (−1,0,−1,0) | (0,1,−1,0) |
| 1 | (1,1,0,0) | (−1,0,1,0) | (0,1,1,0) |
| 2 | (1,1,0,0) | (0,−1,0,1) | (1,0,0,1) |
| 3 | (1,1,0,0) | (0,−1,0,−1) | (1,0,0,−1) |
| 4 | (1,−1,0,0) | (−1,0,−1,0) | (0,−1,−1,0) |
| 5 | (1,−1,0,0) | (−1,0,1,0) | (0,−1,1,0) |
| 6 | (1,−1,0,0) | (0,1,0,1) | (1,0,0,1) |
| 7 | (1,−1,0,0) | (0,1,0,−1) | (1,0,0,−1) |
| 8 | (0,0,1,−1) | (−1,0,−1,0) | (−1,0,0,−1) |
| 9 | (0,0,1,1) | (−1,0,−1,0) | (−1,0,0,1) |
| 10 | (0,0,1,1) | (1,0,−1,0) | (1,0,0,1) |
| 11 | (0,0,1,−1) | (1,0,−1,0) | (1,0,0,−1) |
| 12 | (0,0,1,−1) | (0,1,0,1) | (0,1,1,0) |
| 13 | (0,0,1,1) | (0,1,0,−1) | (0,1,1,0) |
| 14 | (0,0,1,1) | (0,−1,0,−1) | (0,−1,1,0) |
| 15 | (0,0,1,−1) | (0,−1,0,1) | (0,−1,1,0) |

**gerechnet (Programm)** — Kerne auf diesen Geraden. Sterne sind immer die gröbsten: alle Terme mit derselben Ecke derselben Farbe. Die Relation zum Stern c und zur Gewichtskoordinate i ist Σ_{t∈c} a_t[i]·y_{t,k} = 0 mit y_{t,1} = s_t, y_{t,2} = −ρ_t, y_{t,3} = ρ_t − s_t.

| Kern | Geraden | ℓ | e | D | m | r | Katalog bei m | Datei |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Zweifaktor | 8 Geraden, jeder Punkt auf genau zwei; Gewicht 1 | 8 | 1 | 12 | 5 | 32 | 32 (2 ≠ 0) | `reye_4x2x5_r32.json` |
| dreizehn Geraden | 13 Geraden je einmal | 13 | 2 | 20 | 8 | 51 | 51 | `reye_4x2x8_r51.json` |
| alle Geraden | alle 16 je einmal, beliebige allgemeine Gewichte in K² | 16 | 2 | 24 | 10 | 64 | 64 | `reye_4x2x10_r64.json` |
| drei Doppelgeraden | 15 Geraden, drei davon doppelt | 18 | 3 | 28 | 11 | 70 | 70 | `reye_4x2x11_r70.json` |
| **neu** | 14 Geraden, eine dreifach, sieben doppelt | 23 | 4 | 36 | 14 | **89** | 90 | `reye_4x2x14_r89_q.json` |

Alle fünf Dateien sind ausgeschriebene Verfahren über ℚ mit null verletzten Brent-Gleichungen. Es gibt genau zwölf Zweifaktoren; jeder gibt 32. Die Geradennummern und Gewichte jedes Kerns stehen im Kopf der jeweiligen Datei.

## 6. Der Treffer: ⟨4,2,14⟩ mit 89 Produkten

**gerechnet (Programm)** — Der Kern hat 23 Terme. Term t liegt auf der Reye-Geraden mit der angegebenen Nummer aus §5 und hat das Gewicht a_t ∈ ℤ⁴.

| t | Gerade | Gewicht | t | Gerade | Gewicht | t | Gerade | Gewicht |
|---:|---:|---|---:|---:|---|---:|---:|---|
| 1 | 14 | (1,−1,1,−1) | 9 | 2 | (−1,0,0,−1) | 17 | 5 | (−2,3,2,2) |
| 2 | 11 | (−17,13,7,7) | 10 | 10 | (−23,−3,−14,0) | 18 | 15 | (−1,1,0,1) |
| 3 | 3 | (0,−1,−1,0) | 11 | 7 | (0,1,0,0) | 19 | 14 | (−1,1,0,1) |
| 4 | 3 | (−1,0,1,1) | 12 | 9 | (1,0,0,1) | 20 | 6 | (−1,−1,1,1) |
| 5 | 15 | (0,−1,0,1) | 13 | 2 | (8,3,−1,0) | 21 | 1 | (1,1,1,1) |
| 6 | 14 | (0,−1,−1,0) | 14 | 10 | (0,0,1,−1) | 22 | 0 | (1,0,0,1) |
| 7 | 7 | (1,1,−1,−1) | 15 | 13 | (−1,−1,−1,−1) | 23 | 8 | (−1,−1,1,1) |
| 8 | 9 | (−1,−1,1,1) | 16 | 11 | (3,−2,−2,0) | | | |

**gerechnet (Programm)** — Kenngrößen:

- Die zwölf Sterne haben (Terme, Rang) = (6,3), (4,2), (7,4), (6,3), (2,1), (7,4), (6,3), (6,3), (8,4), (4,2), (5,3), (8,4). Das sind 69 Eckplätze und D = 36.
- rk R = 32, also e = 4 und m = 46 − 32 = 14. Bilanz: 3·36 = 4·23 + 4·4.
- dim P₁ = dim P₂ = dim P₃ = 11, und der Spann aller Q und W hat Dimension 23 + 33 = 56 = 4m. Also z = 0.
- Satz A_4 gibt 2·4·14 − 23 = 89 Produkte: 23 Kernprodukte und 66 Produkte mit Rang-1-Faktoren.

**gerechnet (Programm)** — Das Verfahren. Die Datei `reye_4x2x14_r89_q.json` enthält die 89 Terme als Tripel (alpha, beta, gamma) mit alpha ∈ ℚ^{4×2}, beta ∈ ℚ^{2×14}, gamma ∈ ℚ^{4×14}, alle Einträge als Brüche. Es gilt

AB = Σ_r ⟨alpha_r, A⟩ · ⟨beta_r, B⟩ · gamma_r

für alle A ∈ K^{4×2}, B ∈ K^{2×14}, mit ⟨X, Y⟩ = Σ X_{ij}Y_{ij}. Die Nenner haben nur die Primteiler 2, 3, 5, 7, 13; Zähler und Nenner haben höchstens vier Stellen.

**gerechnet (Programm)** — Nachrechnung, zweifach:

- `exact.py` (Funktion `brent_check`) prüft beim Bau alle 8·28·56 = 12 544 Gleichungen in Brüchen: null Verletzungen.
- `check_json.py` liest nur die Datei, kennt den Kern nicht und rechnet dieselben 12 544 Gleichungen über Matrixeinheiten neu, dazu drei zufällige ganzzahlige Matrizenpaare: null Verletzungen.
- `rebuild.py` baut das Verfahren aus der Tabelle oben neu auf.

**gerechnet (Programm)** — Körper.

- Charakteristik 0: die ℚ-Datei.
- Charakteristik p ∉ {2, 3, 5, 7, 13}: die ℚ-Datei modulo p. Mit `check_json.py` für p = 11, 17, 19, 23 nachgerechnet.
- p = 5, 7, 13: eigene Gewichte für denselben Geradenplan und eigene Dateien `reye_4x2x14_r89_gf5.json`, `…_gf7.json`, `…_gf13.json`, je 12 544 Gleichungen modulo p ohne Verletzung.
- p = 3: In 3000 Versuchen mit Gewichten in F₃ blieb der Defekt bei z ≥ 1. Über F₃ hat jede Gerade nur vier Punkte, das engt die Gewichte stark ein. F₉ habe ich nicht versucht.
- p = 2: nicht anwendbar.

**gerechnet (Programm)** — Wie der Kern gefunden wurde. `seqgen2.py` sucht über Entwürfe: eine Liste von ℓ Geradennummern, ein Zielrang je Stern und eine Reihenfolge der Terme. Die Gewichte werden dann der Reihe nach allgemein gewählt: Jeder Term bekommt einen zufälligen Vektor im Schnitt der Gewichtsräume derjenigen seiner Sterne, die ihren Zielrang schon erreicht haben. Bewertet wird mit 3m − 2ℓ + 4z modulo 10007. Lauf `seqgen2.py 23 4 300000 1`, Treffer nach etwa 31 000 Schritten; der Entwurf steht in `kern-23-4-entwurf.txt`. Die kleinen ganzzahligen Gewichte der Tabelle stammen aus `nice.py`.

## 7. Folgen für die Messlatte

**hergeleitet (Prosa)** — Blocksummen ⟨4,2,m₁+m₂⟩ ≤ ⟨4,2,m₁⟩ + ⟨4,2,m₂⟩ mit dem neuen Wert bei 14 und den Katalogwerten für ℚ:

| m | Katalog (ℚ) | neu | Zerlegung | Untergrenze 6m + 3 |
|---:|---:|---:|---|---:|
| 14 | 90 | **89** | Kern aus §6 | 87 |
| 25 | 160 | **159** | 14 + 11: 89 + 70 | 153 |
| 28 | 179 | **178** | 14 + 14 | 171 |

Für alle anderen m ≤ 30 bringt der neue Block allein keine Verbesserung. Die Steigung der Familie ⟨4,2,14k⟩ ≤ 89k ist 89/14 ≈ 6,3571. Die bisher beste, 70/11 ≈ 6,3636, gilt über jedem Körper; die neue gilt bei Charakteristik ≠ 2, 3.

**hergeleitet (Prosa)** — Ein Nebenbefund zur Messlatte: Für die Klasse „jeder Körper“ nennt die Tabelle bei m = 17 den Wert 111. Die Blocksumme 11 + 6 gibt schon 70 + 39 = 109 mit ganzzahligen Katalogverfahren. Ähnlich bei m = 18, 20, 21, 27, 29. Das ist kein neues Ergebnis, nur eine Lücke der Ablesung.

## 8. Was nicht ging

**gerechnet (Programm)** — Blinde Suche. Simulated annealing über Geraden, Farben und Gewichte in PG(3,2) fand vom Zufallsstart nicht einmal die bekannten Kerne wieder (bestes Ergebnis bei ℓ = 13: Defekt z = 0 erst bei m = 9 statt 8). Dasselbe auf den 16 Reye-Geraden mit Gewichten in {−1, 0, 1}. Das deckt sich mit `versuche/V-H1-hesse-superatom-suche.md`. Geholfen haben zwei Dinge: die feste Konfiguration und allgemein gewählte Gewichte. Mit Gewichten aus einem kleinen Alphabet entstehen zufällige Zusammenfälle, die z > 0 erzwingen.

**gerechnet (Programm)** — Über F₂ habe ich keinen Kern unter dem Katalog gefunden und auch keinen Kern mit ℓ = 8, e = 1 in PG(3,2). Die Suche dort war nicht erschöpfend. Die Frage 32 oder 33 für ⟨4,2,5⟩ in Charakteristik 2 (LANDKARTE §6) bleibt unberührt.

**gerechnet (Programm)** — Ein naheliegender Kandidat scheitert knapp: 15 der 16 Reye-Geraden mit Gewichten, die aus einer Projektion der Konfiguration in eine Ebene kommen (Gewicht einer Geraden gleich den Koordinaten ihres Bildes). Das gibt ℓ = 15, e = 3, D = 24, m = 9, also 57 Produkte bei m = 9, genau die Untergrenze. Der Defekt ist aber z = 2, für jede der 16 Wahlen der weggelassenen Geraden. Alle Sterne sind dabei voll; es scheitert global.

**gerechnet (Programm)** — Weitere Ziele auf Reye, je ein bis zwei Läufe von höchstens 25 Minuten, ohne Treffer:

| Ziel (ℓ, e) | wäre | bester Stand |
|---|---|---|
| (20, 4) | 76 bei m = 12 (Katalog 77) | m = 13 mit z = 0, oder m = 12 mit z = 2 |
| (28, 5) | 108 bei m = 17 (Katalog 109) | m = 18 mit z = 0 |
| (33, 6) | 127 bei m = 20 (Katalog 128) | m = 20 mit z = 1 |

Das ist kein Ausschluss. Bei (23, 4) stand die Suche ebenfalls lange bei z = 1, bevor sie traf.

## 9. Offen

**offen** — Bauprinzip. Der Kern aus §6 ist gesucht, nicht gebaut. Für das Pappus-Netz gibt es Satz F mit Atomen, Umleitungen und Paarung. Ein Gegenstück für Reye fehlt: Welche Atome, welche Paarung, und trägt das Muster ℓ = 5e + 3 für alle e? Dann wäre die Steigung 19/3 ≈ 6,333. Mit höheren Vielfachheiten der 16 Geraden erlaubt die Zählung auch mehr.

**offen** — Größere Konfigurationen. Reye hat nur vier Geraden je Punkt. Die Punkte und Geraden von F₄ (24 Punkte) oder andere räumliche Konfigurationen mit mehr Geraden je Punkt habe ich nicht versucht.

**offen** — Charakteristik 3 (über F₉) und Charakteristik 2 (eine andere Konfiguration).

**offen** — Ganzzahligkeit. Die Nenner der ℚ-Datei kommen aus der Wahl der Gewichte und der Ergänzungsbasis. Ob es Gewichte gibt, bei denen nur der Nenner 2 auftritt, habe ich nicht untersucht. Das entspräche der Katalogklasse „2 ≠ 0“.

**offen** — Hinreichende Bedingung. Für Reye-Kerne fehlt ein Kriterium wie Satz C. Die Vererbungsungleichungen aus §3 sind notwendig; ob sie für allgemeine Gewichte genügen, weiß ich nicht.

**offen** — ⟨3,3,m⟩. Nicht bearbeitet. Der Grundbaustein ändert sich: Die innere Algebra ist M₃, ein Rahmen besteht aus drei Idempotenten, und eine Rang-1-Matrix kostet drei Produkte statt zwei. Ein Kernterm müsste ein Produkt sein, dessen Tensor sich als I ⊗ Q plus Rang-1-Korrekturen in festen Rahmen schreibt. Ob es dafür ein Gegenstück zu Gleichung (3) gibt, habe ich nicht untersucht.

**offen** — Rückweg nach ⟨3,2,m⟩. Die Suche mit allgemein gewählten Gewichten über Entwürfe könnte auf Hesse oder dem Pappus-Netz die Frage ℓ < 6e neu angehen, an der V-H1 mit freier Zufallssuche hängen blieb.

**offen** — Prüfstand. Alles hier ist ein Lauf eines Modells. Die Verfahren sind nachrechenbar, die Sätze in §2 und §3 sind Handarbeit ohne Gegenlesung. Zur Neuheit von 89 habe ich nur die Messlatte vom 17.12.2026 herangezogen.

## 10. Dateien

**gerechnet (Programm)** — Ordner `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/`:

| Datei | Inhalt |
|---|---|
| `reye_4x2x14_r89_q.json` | das Verfahren mit 89 Produkten über ℚ; im Kopf Geraden und Gewichte des Kerns |
| `reye_4x2x14_r89_gf5.json`, `…_gf7.json`, `…_gf13.json` | dasselbe über F₅, F₇, F₁₃ |
| `reye_4x2x5_r32.json`, `reye_4x2x8_r51.json`, `reye_4x2x10_r64.json`, `reye_4x2x11_r70.json` | die Reye-Kerne aus §5 als Verfahren über ℚ |
| `check_json.py` | unabhängiger Prüfer: `python3 check_json.py DATEI [p]` |
| `rebuild.py` | Neubau aus Geraden und Gewichten: `python3 rebuild.py DATEI` |
| `reye.py`, `kp.py`, `exact.py`, `exactp.py`, `exactseq.py`, `nice.py` | Konfiguration, Kernrechnung modulo p, Satz A in Brüchen und über F_p, Gewichte über ℚ |
| `seqgen.py`, `seqgen2.py` | die Suche über Entwürfe |
| `parse_lille.py`, `analyze2.py` | Zerlegung der Lille-Dateien (§4); die Dateien selbst liegen nicht bei |
| `kern-23-4-entwurf.txt`, `kern-18-3-entwurf.txt`, `kern-13-2-entwurf.txt`, `kern-23-4-gewichte-modp.json` | Entwürfe der Suche und Gewichte modulo p |

Format der Verfahrensdateien: `n`, `p`, `m`, `rank` und eine Liste `terms`; jeder Term hat `alpha` (n×p), `beta` (p×m), `gamma` (n×m) mit Einträgen als Zeichenketten, über ℚ als Brüche, über F_p als Reste.
