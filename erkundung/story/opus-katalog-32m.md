Außerhalb der Stufen, ungeprüft, kein Status.

# Katalog der offenen Fälle ⟨3,2,m⟩ ab m = 10 und Hebel aus unseren Werkzeugen

Bericht zu `erkundung/story/auftrag-opus-katalog-32m.md`. Claude Code (Opus 5.5), eine Sitzung, keine Fremdmodelle, keine Subagenten, kein Beweisversuch. Ein kurzer Rechenblock (Python, exakte ganzzahlige Arithmetik, unter einer Minute) für die Tabelle; das Skript steht im Anhang.

**Lesestand:** `main` bei `4862177ccfc647327d321785c45d9b870fe18c0d` (Merge #1562).

**Gelesen:** `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 3 zu den Stufen 16 und 17, 5), Kopf von `STATUS.md`, Ende von `LOG.md`, `erkundung/stand.yml` (Ergebnisse, Aufträge, Rangkatalog `r-32*`), `erkundung/LANDKARTE.md` (Nachtrag, Stränge 1.1–1.3, 3, 4, 10), in `erkundung/char2-allgemein/` die Berichte `opus-m17-defekt.md` (§§0–3), `opus-roentgen-pappus.md` (§§0–3), `chatgpt-m10-12-quotientenangriff.md` (§0), `codex-astra-a10-a11.md` (Kopf), `opus-a10-i1.md` (§0), `chatgpt-affine-plus8-m17b.md` (§§1–2), dazu `erkundung/chatgpt-m12-defektreduktion.md` (§0), `erkundung/lage-n2m.md` (veraltet, nur zur Vorgeschichte), `erkundung/steigung-fuenf/pappus/chatgpt-f2-schranke.md` (§0), `erkundung/flipgraph/bericht.md` (Ergebnis), `erkundung/flipgraph-m10/` (dort liegt beim Lesestand nur der Auftrag, noch kein Bericht), `erkundung/moonshots/README.md`, `chatgpt-m3d-restfaelle.md` und `opus-gegenlesung-m3d.md` (je Kopf und §§1–2), `moonshots/chatgpt-m1-plus-drei.md` und `moonshots/fable-yang-rkl.md` (Köpfe), `format-npm/fable-critical-pairs.md` (Tabelle) sowie aus `versuche/` die Dateien `V-M17-kopplungszaehlung.md`, `V-QA1-pappus-quotientenabstieg.md`, `V-A10-A11-parameterbueschel.md`. Die Liste der Zertifikatsdateien `3x2x*.json` habe ich nur nach Dateinamen durchgesehen.

**Lesart der Statusangaben.** „geprüft“ steht nur bei Sätzen mit B-Nummer, die in `STATUS.md` diesen Status haben. Alles andere ist Prosa, Rechnung oder Lean in der Erkundung, so wie die Quelle es einordnet. Ich habe keinen Beweis nachgeprüft.

## Zusammenfassung

1. Von m = 10 bis 32 ist ⟨3,2,m⟩ über jedem Körper nur bei m = 16 exakt (79, B-043); bei |K| ≥ 3 kommen m = 13, 14, 15 hinzu (B-043). Überall sonst liegen eine bis drei Längen offen.
2. Die Untergrenze ist in diesem Bereich für alle Körperklassen dieselbe (1626/335 bei 2 ≠ 0 greift erst ab m = 34, die Prosa-Kandidaten 18807/3874 und 2626/541 bringen bis m = 32 nichts). Die Körper unterscheiden sich nur oben: 𝔽₂ hat 5m − ⌊m/16⌋, jeder andere Körper, also auch 𝔽₄, 𝔽₈, … in Charakteristik 2, hat 5m − ⌊2m/25⌋. In Charakteristik 2 gibt es auf der unteren Seite aber mehr Restprofile, deshalb ist dort die Arbeit schwerer, nicht die Zahl anders.
3. Alle Lücken lassen sich über den Defekt x = 5r − 24m ordnen (x ≡ m mod 5). Die kleinste offene Länge hat stets x ∈ {5, …, 12}. Eine einzige Aussage „5R ≥ 24m + 8 über jedem Körper“ (ChatGPTs Ziel „affin +8“) schlösse m = 10, 11, 12 und 17 und höbe m = 22 auf 108. Eine Konstruktion mit 5m − 2 Produkten schlösse dagegen jedes m von 17 bis 21 von oben.
4. Unsere Werkzeuge nach unten (Profile im bewegten Rahmen, Quotienten-Lemma, Kopplungsbudgets) arbeiten nach Körpererweiterung. Sie können deshalb die reinen 𝔽₂-Lücken (m = 13–15 und die oberste Länge bei m = 25–31) grundsätzlich nicht schließen, weil die gesuchte Schranke über 𝔽₄ falsch ist. Dort hilft nur eine Konstruktion über 𝔽₂ oder ein 𝔽₂-eigenes Argument, und beides fehlt.
5. Eine eigene Story „exakte Ränge ⟨3,2,m⟩ für weitere m“ halte ich für nicht lohnend. Lohnend ist eine schmale Story „plus acht bei x = 7“: zuerst m = 17 und m = 22 bei 2 ≠ 0, wo die Restlisten schon kurz sind. Realistisch in einer Woche sind dort gegengelesene Prosa-Ausschlüsse, aber kein neuer Satz mit Status geprüft.

## 1. Tabelle m = 10 bis 32

**Schranken (alle geprüft):**
- unten: 34R ≥ 165m (B-043, jeder Körper); 5R ≥ 24m + 7 für m ≥ 12 (B-040, jeder Körper); R(⟨3,2,5k+2⟩) ≥ 24k + 11 (B-036); R(⟨3,2,5k+3⟩) ≥ 24k + 16, k ≥ 2 (B-037). Die älteren Steigungen 402/83, 1647/340, 63/13 (B-039, B-041, B-042) sind in diesem Bereich nie besser. 335R ≥ 1626m (B-043, nur 2 ≠ 0) ist hier nie besser; erstmals bei m = 34 (166 statt 165).
- oben: R ≤ 5m − ⌊m/16⌋ (B-043, jeder Körper, also auch 𝔽₂); R ≤ 5m − ⌊2m/25⌋ (B-043, Körper mit einem Element außer 0 und 1, also |K| ≥ 3).

**Spalten:** „Lücke alle“ gilt für die Aussage über jedem Körper und ist zugleich die Lücke über 𝔽₂. „Lücke |K| ≥ 3“ gilt für jeden Körper außer 𝔽₂, also für Charakteristik ≠ 2 und für Charakteristik 2 mit |K| ≥ 4; die Zahlen sind in beiden Klassen gleich, weil die Untergrenzen in diesem Bereich übereinstimmen. „offene x“: Defekt x = 5r − 24m der offenen Längen r, von unten nach oben. „Art“: siehe §2.

| m | unten | Quelle unten | oben alle (𝔽₂) | oben \|K\| ≥ 3 | Lücke alle (𝔽₂) | Lücke \|K\| ≥ 3 | offene x, alle | offene x, \|K\| ≥ 3 | Art |
|---:|---:|---|---:|---:|---:|---:|---|---|---|
| 10 | 49 | B-043 (165/34) | 50 | 50 | 1 | 1 | 5 | 5 | A |
| 11 | 54 | B-043 (165/34) | 55 | 55 | 1 | 1 | 6 | 6 | A |
| 12 | 59 | B-043 (165/34), B-040, B-036 | 60 | 60 | 1 | 1 | 7 | 7 | B |
| 13 | 64 | B-043 (165/34), B-040, B-037 | 65 | 64 | 1 | 0 | 8 | – | C |
| 14 | 69 | B-040 | 70 | 69 | 1 | 0 | 9 | – | C |
| 15 | 74 | B-040 | 75 | 74 | 1 | 0 | 10 | – | C |
| 16 | 79 | B-040 | 79 | 79 | 0 | 0 | – | – | – |
| 17 | 83 | B-043 (165/34), B-040, B-036 | 84 | 84 | 1 | 1 | 7 | 7 | B |
| 18 | 88 | B-043 (165/34), B-040, B-037 | 89 | 89 | 1 | 1 | 8 | 8 | D |
| 19 | 93 | B-043 (165/34), B-040 | 94 | 94 | 1 | 1 | 9 | 9 | D |
| 20 | 98 | B-043 (165/34), B-040 | 99 | 99 | 1 | 1 | 10 | 10 | D |
| 21 | 103 | B-040 | 104 | 104 | 1 | 1 | 11 | 11 | D |
| 22 | 107 | B-043 (165/34), B-040, B-036 | 109 | 109 | 2 | 2 | 7, 12 | 7, 12 | B + E |
| 23 | 112 | B-043 (165/34), B-040, B-037 | 114 | 114 | 2 | 2 | 8, 13 | 8, 13 | E |
| 24 | 117 | B-043 (165/34), B-040 | 119 | 119 | 2 | 2 | 9, 14 | 9, 14 | E |
| 25 | 122 | B-043 (165/34), B-040 | 124 | 123 | 2 | 1 | 10, 15 | 10 | E + C |
| 26 | 127 | B-043 (165/34), B-040 | 129 | 128 | 2 | 1 | 11, 16 | 11 | E + C |
| 27 | 132 | B-043 (165/34) | 134 | 133 | 2 | 1 | 12, 17 | 12 | E + C |
| 28 | 136 | B-043 (165/34), B-040, B-037 | 139 | 138 | 3 | 2 | 8, 13, 18 | 8, 13 | E + C |
| 29 | 141 | B-043 (165/34), B-040 | 144 | 143 | 3 | 2 | 9, 14, 19 | 9, 14 | E + C |
| 30 | 146 | B-043 (165/34), B-040 | 149 | 148 | 3 | 2 | 10, 15, 20 | 10, 15 | E + C |
| 31 | 151 | B-043 (165/34), B-040 | 154 | 153 | 3 | 2 | 11, 16, 21 | 11, 16 | E + C |
| 32 | 156 | B-043 (165/34) | 158 | 158 | 2 | 2 | 12, 17 | 12, 17 | E |

**Abgleich.** Für m = 10 bis 16 stimmt die Tabelle mit dem Rangkatalog in `erkundung/stand.yml` (`r-3210` bis `r-3216`, `r-3213-k3` bis `r-3215-k3`) überein. Für m = 10 bis 30 stimmt sie mit den Zahlen der Lesenotiz `erkundung/begleitchat-lesenotiz-katalogabgleich.md` überein. Ab m = 17 führt der Rangkatalog keine Einträge. Die Untergrenze 156 bei m = 32 kommt nur aus 165/34; B-040 gäbe dort 155.

**Nebenbefunde aus der Rechnung (hergeleitet, Arithmetik):**
- Die Prosa-Kandidaten 3874R ≥ 18807m (Codex, gegengelesen durch Opus und Neon, nur Prosa) und 541R ≥ 2626m (Moonshot IV, gegengelesen durch Fable) heben im Bereich 10 bis 32 keine einzige Untergrenze.
- Die Subadditivität R(a + b) ≤ R(a) + R(b) mit den geprüften Werten 64, 69, 74 (|K| ≥ 3) und 79 (jeder Körper) unterbietet die Formeln in keinem m des Bereichs, sie erreicht sie nur (zum Beispiel 29 = 13 + 16 mit 143).
- Die Zertifikate unter `erkundung/steigung-fuenf/pappus/` für m = 17 (84, GF(2)), 18 (89, GF(2)), 25 (123), 27 (133) liegen genau auf den Formeln. Unter der oberen Formel liegt nur F40 bei m = 37 mit 182 (gerechnet, nicht geprüft; Formel 183), außerhalb des Bereichs.
- Die Lücke wächst im Mittel wie (54/11 − 165/34)·m = 21m/374, also etwa um eins je 18 Spalten. Exakte Werte für alle m gibt es also erst, wenn die Grenzsteigung selbst bekannt ist.

## 2. Lückenarten

Die Arten beziehen sich auf die Spalte „offene x“.

| Art | m | Was fehlt | Seite, die schließen könnte |
|---|---|---|---|
| **A** | 10, 11 | Yang + 1 gilt erst ab m = 12 (B-040). Auf m = 10, 11 ausgedehnt gäbe es ⌈(24m + 7)/5⌉ = 50 bzw. 55, also Gleichheit. Offen ist genau x = 5 bzw. 6. | unten: Bündel A (A₁₀, A₁₁ und in Charakteristik 2 B, C, E); oben: ein Verfahren mit 49 bzw. 54 |
| **B** | 12, 17, 22 (unterste Länge) | Yang + 1 ist scharf, offen ist x = 7. x = 7 kommt nur bei m ≡ 2 (mod 5) vor, und 34x ≥ 9m schließt es ab m = 27 aus. Also sind 12, 17, 22 die einzigen Fälle. | unten: „affin +8“, d. h. 5R ≥ 24m + 8; oben: 59, 83, 107 |
| **C** | 13, 14, 15; oberste Länge bei 25 bis 31 | Nur über 𝔽₂ offen. Über jedem anderen Körper ist die obere Formel 5m − ⌊2m/25⌋ erreicht. | unten nur mit einem 𝔽₂-eigenen Argument (siehe §3.4); oben: ein 𝔽₂-Verfahren |
| **D** | 18, 19, 20, 21 | eine offene Länge mit x = 8, 9, 10, 11, über jedem Körper | unten: x ≥ 13 an diesen m; oben: ein Verfahren mit 5m − 2 |
| **E** | ab 22 | zwei oder drei offene Längen, die oberste mit x ≥ 12 | einzeln nicht realistisch; nur über bessere Steigungen oder neue Konstruktionsfamilien |

**Bemerkung zu Art C (hergeleitet).** Bei m = 13 ist R über 𝔽₄ gleich 64 (B-043), also x = 8 dort erreicht. Jede Aussage, die nach Körpererweiterung gilt, kann deshalb über 𝔽₂ nicht mehr als 64 liefern. Das betrifft alle unsere Werkzeuge nach unten, siehe §3.4.

## 3. Was je Lücke vorliegt

### 3.1 m = 10 und 11 (Art A)

- **m = 10, 2 ≠ 0:** A₁₀ ist das einzige verbliebene Profil (Landkarte, Strang 3). Teile gegengelesen: regulärer Dreipunktbereich (R3-0) im Erkundungssinn; zwei einfache Sondergeraden (D1–D3) durch Neon; bei L = 17 die Kette Gemini Teilschritt 1, Dot Wurzeltest, gegengelesen durch Opus (#1452).
- **m = 10, Charakteristik 2:** A₁₀ und B₁₀ offen. B₁₀ fällt nach Astra Runde 1 (#1418, `codex-astra-a10-a11.md`, nur Prosa, nicht gegengelesen); Δ_A = 2 schon früher ausgeschlossen (gegengelesen durch Claude Code).
- **A₁₀ bei L = 17, Dreipunktzweig:** Opus #1461 (Dots §4-Lage unmöglich) und `opus-a10-i1.md` (Satz 2: Teilfall T1 unter den Regeln (G1), (G2) unmöglich). Der erste nicht ableitbare Schritt ist (G2), „keine inzidente Stelle hat einen Queranteil“. Träger mit 4 oder 5 Punkten sind nicht bearbeitet. Gescheitert: `versuche/V-A10-Q4-wurzelwerte.md`, `versuche/V-A10-A11-parameterbueschel.md`.
- **A₁₀ bei L = 18:** Nach dem Quotientenangriff (`chatgpt-m10-12-quotientenangriff.md` §0, Punkt 2) kommt kein eindimensionaler rechter Quotient unter 45. Das schließt den Zweig nicht aus, es schließt nur den direkten Abstieg nach m = 9 aus.
- **m = 11:** A₁₁ ruht; Rang-eins-Zweig ausgeschlossen (gegengelesen durch Neon), reduzibler Rang-zwei-Typ offen. E₁₁ bei Δ_A ≤ 1 ausgeschlossen (gegengelesen durch Antigravity), Δ_A ≥ 2 offen. In Charakteristik 2 zusätzlich B₁₁ (durch Astra eingeengt; Mischrang ≥ 4 nach dem Quotientenangriff) und C₁₁ offen.
- **Obere Seite:** Flip-Graph-Suche nach 49 bei m = 10 und 59 bei m = 12 über GF(2) und GF(3) ist an Sonnet vergeben (`erkundung/flipgraph-m10/auftrag-sonnet-flipgraph-m10-m12.md`). Beim Lesestand liegt noch kein Bericht vor. Ein 49er wäre zugleich eine obere Steigung 49/10 unter 54/11.

### 3.2 x = 7: m = 12, 17, 22 (Art B)

- **m = 12:** Defektreduktion auf 9 Restprofile in Charakteristik 2 und 8 sonst (`chatgpt-m12-defektreduktion.md`, nur Prosa, geparkt). Der Quotientenangriff klassifiziert für A₁₂ und B₁₂ die möglichen schiefen Quotienten (§0, Punkt 4), ohne Ausschluss. Abstieg aus den Pappus-Verfahren nach 59: kein Kandidat (`opus-roentgen-pappus.md` §3, gerechnet über GF(3) und GF(4); `versuche/V-QA1-pappus-quotientenabstieg.md`).
- **m = 17 (M17):** Bei (m, x) = (17, 7) bleiben nach allen skalaren Filtern drei Profile (`opus-m17-defekt.md`, #1434, nur Prosa):
  - M17a = (5,0,1,0,0,7,2): offen in beiden Charakteristikklassen.
  - M17b = (4,0,1,0,1,7,3): fällt bei 2 ≠ 0 (übernommene Filter). In Charakteristik 2 bleibt der Zweig w = 1, B = 3, R = 0; nach ChatGPT fällt auch er (`chatgpt-affine-plus8-m17b.md`, nur Prosa, nicht gegengelesen, Eingangslemmata nicht neu gegengelesen).
  - M17c = (4,1,1,0,0,8,4): offen in beiden Klassen.
  - Gescheitert: reine Budgetzählung (K) gegen Kanalschranke gegen (Qall) (`versuche/V-M17-kopplungszaehlung.md`). Die Lehre dort: Ein Ausschluss braucht eine Strukturaussage über C ∩ F^Ω modulo HP₃ (dim D_Ω ≤ 1 oder D_Ω = 0), keine weitere Zählung.
- **m = 22, unterste Länge 107:** Nach `opus-m17-defekt.md` (Frage 3, nur Prosa) fällt bei (22, 7) und 2 ≠ 0 jedes Profil an übernommenen Filtern. In Charakteristik 2 bleiben drei Profile (zwei mit v = 3 und linearen Wachstumsketten, eines das Gegenstück zu M17c). Die zweite offene Länge 108 (x = 12) ist nicht bearbeitet.

### 3.3 m = 18 bis 21 (Art D)

Nichts Gezieltes. Keine Profillisten bei (18, 8), (19, 9), (20, 10), (21, 11). Das Skript `opus-m17-defekt/profile_m17.py` erzeugt solche Listen für beliebige (m, x) (`python3 profile_m17.py 16 6` reproduziert die Lage von C16 nach dem Bericht). Wie lang die Listen werden, ist nicht gerechnet.

### 3.4 𝔽₂-Lücken (Art C)

- Oben: Die Zertifikate über GF(2) erreichen genau 5m − ⌊m/16⌋ (m = 16, 17, 18). Nach `chatgpt-f2-schranke.md` (nur Prosa) ist r/m ≥ 79/16 in der erweiterten Klasse koordinatisierbarer Fano-Blöcke über 𝔽₂ scharf. Ein besserer 𝔽₂-Block müsste die gemeinsame Koordinatisierbarkeit verletzen; ein Kandidat ist dort benannt, aber nicht gebaut. Kern 24 bei ℓ = 25: über 𝔽₂ kein Rahmen, über 𝔽₄ offen (Landkarte, Strang 4).
- Flip-Graph über GF(2) ab den eigenen Verfahren: bei m = 16 keine Kalibrierung von 80 auf 79, bei m = 25 bis 30 kein Treffer (`flipgraph/bericht.md`, gerechnet).
- Unten (hergeleitet): Die Profilmethoden gehen zum algebraischen Abschluss über (`codex-astra-a10-a11.md` §1, `chatgpt-m12-defektreduktion.md` §2, „Minimalität auch nach Körpererweiterung“ in `opus-m17-defekt.md` §1). Was sie über 𝔽₂ zeigen, gilt damit auch über 𝔽₄. Da R(⟨3,2,13⟩) über 𝔽₄ gleich 64 ist, können sie bei m = 13 über 𝔽₂ höchstens 64 liefern. Dasselbe gilt für m = 14, 15 und die oberste Länge bei m = 25 bis 31. Die Spektral- und Produktschranke über endlichen Körpern (Landkarte, Strang 8) gibt bei n = 3 über 𝔽₂ nur 135/28, also keine Körpertrennung.

### 3.5 Ab m = 22 (Art E)

- Flip-Graph über GF(3) und GF(2) bei m = 25, 26, 27, 28, 30: kein Treffer unter der Startlänge in acht Kernstunden (gerechnet). m = 29 nicht gelaufen. Die Ziele 122, 127, 132 über GF(3) lägen genau auf der Untergrenze.
- Konstruktionsbarrieren (keine Untergrenzen): C7-Kopien bei m = 21, 21-Term-Kern bei m = 22, F108-Rahmen (Landkarte, Strang 1.3). G2 bei ℓ = 13: nichts gefunden, kein Ausschluss.
- Unten: nur die Steigungen. Die LP-Methode gilt bei 591/122 bzw. 606/125 als ausgereizt; Fables Hebel der zweiten Rückkehr ist bei 1722/355 gedeckelt (Landkarte, Strang 1.1, Sackgassen).

## 4. Hebel

### 4.1 Nach unten

| Werkzeug | Wo es greifen könnte | Kleinster erster Schritt | Modell, Aufwand |
|---|---|---|---|
| **Profilaufzählung im bewegten Rahmen** (DIM1/DIM2, K39, S3Y, Wachstum; `profile_m17.py`) | Art D: (18, 8) bis (21, 11); Kontrolle bei (22, 7) | Restlisten für (18, 8), (19, 9), (20, 10), (21, 11), (22, 12) erzeugen, je Charakteristikklasse. Reine Rechnung mit vorhandenem Skript, kein Beweis. | Claude Code (Sonnet oder Opus, medium), eine Sitzung, unter einer Stunde Rechenzeit |
| **Quotienten-Lemma und Kopplungsbudget** (`chatgpt-m10-12-quotientenangriff.md` §§1, 6) | Art A und B: schiefe Quotienten bei A₁₀, A₁₁, A₁₂, B₁₂, M17 | Nicht weiter zählen (`V-M17`). Erst lohnend mit einer Strukturaussage über C ∩ F^Ω modulo HP₃. | – |
| **Gemeinsamer Quotient aus M3d** (`moonshots/chatgpt-m3d-restfaelle.md` §2: ein konstanter Quotient Q̂ = (X* ⊗ Y*)/(D_voll + W), jede gewöhnliche Klasse kostet höchstens s_γ − 3, jeder übrige Term höchstens eins; gegengelesen durch Opus) | Art B, besonders M17a und M17c (h* = e = 0) und die 8 bzw. 9 Restprofile bei m = 12. Der Gewinn von M3d war, eine Fallunterscheidung durch eine einzige Zählung in einem konstanten Quotienten zu ersetzen. Genau das fehlt nach `V-M17`. | Übertragungsnotiz: Was sind bei ⟨3,2,m⟩ die „gewöhnlichen Klassen“, der Ausnahmeblock und W? Dann die Zählung bei (17, 7) für M17a und M17c ausrechnen. | Dot (ChatGPT) für die Prosa, danach Gegenlesung durch Opus. Eine Runde, ein Tag. Ob die Übertragung trägt, ist offen (vermutet). |
| **(RT)/(RI)** (`format-npm/fable-critical-pairs.md`: Träger-Rückkehrschranke auf Koordinatenmengen; gegengelesen durch Sol) | Art B. Liefert eine Strukturaussage über Träger von Ausgabeformen. Das ist die Sorte Aussage, die `V-M17` verlangt. | Prüfen, ob (RT) bei p = 2 eine Schranke für dim D_Ω in M17a/M17c ergibt. Nach `moonshots/chatgpt-m1-plus-drei.md` verschwindet der lineare Mindestpreis aus RT/RI schon bei Aufschlag +1; einen Steigungsgewinn erwarte ich also nicht, nur Einzelfall-Ausschlüsse. | Opus (medium), eine Sitzung, Prosa |
| **(MM)** (zwei generische Schnitte, Quotient nach der Schnittwahl; `format-npm/chatgpt-333-schwelle.md`) | Art B, Profile mit Blockstruktur | Erst nach der M3d-Übertragung; (MM) wurde bei ⟨3,3,m⟩ zusammen mit Lemma B und Blockschranke gebraucht. | – |
| **A-Familien-Profile, Yang-Operatorrahmen, Dreipunktzweig** (A₁₀-Kette) | Art A | Fortsetzung bei (G2) aus `opus-a10-i1.md`: Querstellen inzidenter Stellen. Läuft schon (I₁ bei Opus, Astra Runde 2 geparkt). | wie bisher; Schätzung Astra: 3 bis 5 Runden für m = 10 |
| **Steigungen** (LP, Rückkehr) | Art E | Keiner; ausgereizt laut Landkarte. | – |

### 4.2 Nach oben

| Werkzeug | Wo es greifen könnte | Kleinster erster Schritt | Modell, Aufwand |
|---|---|---|---|
| **Abstieg durch Projektion** (Lemma 1 im Quotientenangriff: aus r Produkten bei m werden r − 3j − d_G bei m − j) | Jede Lücke, wenn ein großes Verfahren gut absteigt | Röntgenskript `opus-roentgen-pappus/` auf die übrigen Zertifikate anwenden: F27 (m = 25, 123), G2 bei m = 27 (133), F40 (m = 37, 182). Der Linienscan läuft über die projektiven x ∈ 𝔽⁹, nicht über alle Linien in 𝔽^m, und bleibt deshalb auch bei m = 37 klein. | Claude Code (Sonnet oder Opus), eine Sitzung |
| **Flip-Graph** | Art A (m = 10, 12) und C (𝔽₂ bei m = 13 bis 15) | m = 10, 12 vergeben. Für Art C: GF(2)-Läufe bei m = 13 ab einer 65er-Zerlegung, Ziel 64. Unsere GF(2)-Läufe fanden bisher nie etwas. | Sonnet, ein bis zwei Sitzungen; Erfolgsaussicht gering |
| **Pappus/G2, Kernsatz** | Art D und E (5m − 2 bei m = 17 bis 21) | Kein konkreter. Die bekannten Barrieren (C7 bei m = 21, 21-Term-Kern bei m = 22) sprechen gegen diese Familie bei kleinem m. | – |
| **Fano-Blöcke über 𝔽₂ ohne gemeinsame Koordinatisierbarkeit** (`chatgpt-f2-schranke.md` §5) | Art C | Den dort genannten Fano-Kandidaten mit drei nicht gleichzeitig koordinatisierbaren Geradenrichtungen als Block bauen oder per SAT ausschließen | Antigravity oder Claude Code; zwei bis drei Sitzungen; offen, ob es den Block gibt |

**Welche Abstiegsbilanz nötig wäre (hergeleitet, Arithmetik).** Aus einem Verfahren mit 5m − k Produkten wird bei Projektion auf m′ = m − j eines mit 5m′ − k′ Produkten genau dann, wenn d_G = 2j + k′ − k. Beispiele:
- 64 bei m = 13 (k = 1) nach 59 bei m = 12 (k′ = 1): d_G = 2. Die Rechnung fand höchstens 1.
- 123 bei m = 25 (k = 2) nach 83 bei m = 17 (k′ = 2): j = 8, d_G = 16, bei dim B = 48.
- 182 bei m = 37 (k = 3) nach 103 bei m = 21 (k′ = 2): j = 16, d_G = 31, bei dim B = 71.
Die Pappus-Verfahren bei m = 13 bis 16 haben auf jeder Linie d_G ≤ 1 (`opus-roentgen-pappus.md` §2). Gilt das ähnlich für F27 und F40, bringt der Abstieg aus dieser Familie nichts. Das ist mit dem ersten Schritt in der Tabelle in einer Sitzung zu klären.

**Wo ein Abstieg schließen würde.** Eine Konstruktion mit genau der Untergrenze als Länge schlösse jede Lücke der Arten A, B und D, also m = 10, 11, 12, 17, 18, 19, 20, 21, und bei |K| ≥ 3 auch m = 25, 26, 27 (122, 127, 132). Bei m = 22 bis 24 und 28 bis 32 bliebe auch dann eine Lücke, außer die Konstruktion träfe die unterste offene Länge.

## 5. Einschätzung

**Lohnt sich eine Story „exakte Ränge ⟨3,2,m⟩ für weitere m“?** In dieser Breite nicht.
- Die Lücken der Art E wachsen mit m, und ohne neue Grenzsteigung gibt es dort keine exakten Werte.
- Die 𝔽₂-Lücken (Art C) sind mit unseren Werkzeugen nach unten grundsätzlich nicht erreichbar (§3.4). Nach oben gibt es keinen konkreten Kandidaten.
- Art A ist seit Wochen in Arbeit und noch nicht auf einen gelesenen Ausschluss gebracht.

**Was ich stattdessen vorschlage:** eine schmale Story „plus acht bei x = 7“ mit dieser Reihenfolge:
1. m = 22 bei 2 ≠ 0. Nach `opus-m17-defekt.md` fällt dort schon jedes Profil an übernommenen Filtern. Es fehlen eine Gegenlesung und eine Liste der übernommenen Eingänge mit ihrem Lesestand. Ergebnis wäre 108 ≤ R ≤ 109 bei 2 ≠ 0, also noch kein exakter Wert.
2. m = 17 bei 2 ≠ 0: M17a und M17c. Erster Versuch mit der M3d-Übertragung und (RT) (§4.1). Gelingt das, ist R(⟨3,2,17⟩) = 84 bei 2 ≠ 0 in gegengelesener Prosa erreicht. Das wäre der erste exakte Wert jenseits von 16.
3. Danach Charakteristik 2 für m = 17 (Gegenlesung von `chatgpt-affine-plus8-m17b.md`, dann M17a, M17c) und m = 12 (9 bzw. 8 Restprofile).
4. Parallel und billig: Röntgenscan von F27, G2-133 und F40 (§4.2) sowie die Restlisten für Art D (§4.1, erste Zeile). Beides ist Rechnung, kein Beweis, und sagt, ob sich die obere Seite oder Art D überhaupt anbieten.

**Realistisch in einer Woche:**
- die beiden Rechnungen aus Schritt 4 (je eine Sitzung);
- die Gegenlesung zu (22, 7) bei 2 ≠ 0 (eine Opus-Sitzung, eine Neon-Lesung);
- ein Versuch an M17a/M17c bei 2 ≠ 0 mit der M3d-Übertragung (eine Dot-Runde, eine Opus-Gegenlesung).

Ein neuer Satz mit Status geprüft ist in einer Woche nicht realistisch. Dafür bräuchte es Lean für die Profilmethode bei m = 17. Die Profilmethode liegt bisher nur bis m = 16 und nur als Yang + 1 in Lean vor; das Restprofil-Gerüst (K39, S3Y, Wachstum) ist nach `opus-m17-defekt.md` §1 ungeprüft übernommen. Fremdmodell-Anfragen (Dot, Neon) gibt Justus einzeln frei.

**Was die Arbeit kippen würde:** ein Treffer der Flip-Graph-Suche bei m = 10 oder 12. Ein 49er oder 59er macht den ganzen unteren Angriff auf Art A bzw. B an dieser Stelle hinfällig und verschiebt das Interesse auf die obere Seite (Grenzsteigung unter 54/11).

## Anhang: Rechenblock

```python
def cdiv(a, b): return -((-a) // b)
for m in range(10, 33):
    c = {'B-043 (165/34)': cdiv(165*m, 34)}
    if m >= 12: c['B-040'] = cdiv(24*m + 7, 5)
    if m % 5 == 2: c['B-036'] = 24*((m - 2)//5) + 11
    if m % 5 == 3 and m >= 13: c['B-037'] = 24*((m - 3)//5) + 16
    L = max(c.values())
    U16 = 5*m - m//16            # jeder Körper
    U25 = 5*m - (2*m)//25        # |K| >= 3
    xs16 = [5*r - 24*m for r in range(L, U16)]
    xs25 = [5*r - 24*m for r in range(L, U25)]
    print(m, L, U16, U25, U16 - L, U25 - L, xs16, xs25)
```

Zusätzlich gerechnet, ohne Ausgabe in der Tabelle: ⌈63m/13⌉, ⌈1647m/340⌉, ⌈402m/83⌉ (nie größer als L), ⌈1626m/335⌉ (erstmals größer bei m = 34), ⌈18807m/3874⌉ und ⌈2626m/541⌉ (nie größer als L für m ≤ 32).
