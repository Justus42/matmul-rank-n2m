Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der straffen Typen bei m = 14 über F₂ (typ-3000 und typ-4001)

- **Autor:** Claude Code (Opus 5.5).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-typ-3000-4001.md` (Auftragsnummer `opus-gegenlesung-typ-3000-4001`).
- **Lesestand:** `main` bei `208688d` (Merge von #1964).
- **Gegenstand:**
  - `chatgpt-typ-3000.md` mit `chatgpt-typ-3000/` (`capuniv.cpp`, `mark14.py`, `ausgabe.txt`);
  - `chatgpt-typ-4001.md` mit `chatgpt-typ-4001/`;
  - der Schluss „θ = 0 von 14.3 fällt mit 14.2“ in `opus-m14-f2-lage.md` §0 und §7.1.
  - Gelesen wird nur, was bei m = 14 trägt. Die Teile zu m = 15 (typ-3000 §§2–3 und §5 für 15, typ-4001 §§2–5) habe ich nicht gegengelesen. Ihre Programme habe ich aber laufen lassen.
- **Programme und Ausgaben:** `opus-gegenlesung-typ-3000-4001/`, Reproduktion mit `run.sh` (etwa 1,5 min; mit `--rahmen` etwa 5 min).
- **Kennzeichnung:**
  - *hergeleitet*: von mir hergeleitet oder Schritt für Schritt nachvollzogen;
  - *nachgerechnet*: von einem Programm im Ordner gerechnet oder von mir neu ausgeführt;
  - *übernommen*: aus der genannten Datei, von mir nicht neu durchgesehen;
  - *vermutet*.
  - Das einzige Statuswort hier ist „vermutet“. „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status.
- **Abkürzungen:**
  - FA = `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`;
  - FB = `a10-a12/fable-beweisarchitektur.md`;
  - AS = `a10-a12/codex-astra-a11-a12-f2.md`;
  - OA = `a10-a12/opus-moonshot-a13-f2.md`;
  - RF = `a10-a12/chatgpt-a13-restfall.md`;
  - Lage = `char2-allgemein/opus-m14-f2-lage.md`.
  - f(U) = dim(V ∩ (A ⊗ U)³) für einen rechten Teilraum U der Dimension j, k = 14 − j.

# Teil 1: Urteil

## 0. Urteil je Prüfpunkt

| Prüfpunkt | Urteil | Kern |
|---|---|---|
| **A.** Ausschluss von 14.1 (typ-3000 §§1–4 bei m = 14) | **trägt**, bedingt auf die Eingänge in 1.6 | Alle Schritte bei m = 14 sind nachvollzogen. Beide tragenden Zählungen sind unabhängig nachgebaut und gleich: der markierte Einrelationentest (alle 35 Dreiermengen H) und der Kapazitätstest bis Budget 18 mit Opus' `rahmen.py`. Zwei kleine Textkorrekturen (1.7) ändern nichts am Ergebnis. |
| **B.** Ausschluss von 14.2 (typ-4001 §1) | **trägt** | Der Ausschluss in typ-3000 §§2–4 benutzt n = 3 nicht. Im Programm `mark14.py` hängt genau ein Filter an n = 3 (Schwelle 9 = 3n). Er greift bei m = 14 nie; ohne ihn ist die Ausgabe zeichengleich. |
| **C.** Rangeingänge von S1 bei j = 2, 3; hängt m = 14 hier an E₁₁? | **trägt mit Korrektur** | So wie geschrieben braucht typ-3000 bei j = 2 die 60 (A₁₂ und C₁₂) und bei j = 3 die 55, also E₁₁. Das ist nicht nötig. Es genügen B-040 (59, 54), g = 0 in den Profillisten bei 11 und 12, die Schnittstabilität aus typ-3000 §1 und der Ausschluss straffer 59er und 54er durch Astras abstrakten Abstieg. Dieser benutzt keinen Rang kleinerer Breite. Damit hängt der straffe Zweig bei m = 14 (14.1, 14.2, θ = 0 von 14.3) **nicht** an E₁₁, nicht an C₁₂ und nicht an der 55, 60 oder 65. |
| **D.** „θ = 0 von 14.3 fällt mit 14.2“ (Lage §0) | **trägt** | Nach FA (H5) hat ein 14.3-Spann mit θ = 0 eine straffe Basis. Nach Satz I ist ihr Profil 14.2. Der Ausschluss gilt für jedes straffe binäre 69er-Verfahren. |
| **Gesamturteil** | **trägt mit Korrektur** | 14.1, 14.2 und der Zweig θ = 0 von 14.3 fallen unter den Eingängen in 1.6. Die Korrektur betrifft die Rangeingänge und verringert sie. |

## 1. Begründung

### 1.1 Nachlauf (nachgerechnet)

Alle Programme laufen in einer frischen Kopie, Ausgaben zeichengleich (`nachlauf.txt`):

| Programm | Zeit | Vergleich |
|---|---|---|
| `capuniv.cpp` + `mark14.py` | 1,5 s + 3,9 s | gleich `chatgpt-typ-3000/ausgabe.txt` und `typ-3000-referenz.txt` |
| `pruefe15.py` (typ-4001) | 48 s | gleich `typ-4001-referenz.txt` |
| `mark14.py` ohne den 3n-Filter (Zeile 58) | 4 s | gleich `mark14.py` |

**Nachgerechnet.** `chatgpt-typ-3000/run.sh` vergleicht mit `capuniv-final.out` und `mark14.out`. Diese Dateien liegen nicht im Ordner, dort heißt die Ausgabe `ausgabe.txt`. Das `run.sh` von typ-4001 ist dagegen vollständig. Ohne Folgen.

### 1.2 Unabhängige Nachzählungen (nachgerechnet)

**(a) Markierter Einrelationentest bei m = 14 (`nachbau14.py`, 37 s).** Den Test habe ich aus dem Text von typ-3000 §4 neu geschrieben, ohne Code aus `mark14.py`. Absichtlich anders als dort:
- Alle 35 Dreiermengen H werden gezählt, ohne GL(3,2)-Reduktion.
- Klassen werden als P_{t,0} ⊗ ρ₁(t) statt P_{t,1} ⊗ ρ₀(t) vertreten; beide unterscheiden sich um die Summe der drei Endpunkttensoren.
- Der markierte Endpunktrang wird je Farbe durch r_c begrenzt, nicht durch r₀ + 1.
- Die lineare Algebra ist eigene.

Ergebnis:
- Je kollinearer Menge H: 57 Rahmenmengen. Je nichtkollinearer Menge: 2. Die Werte sind innerhalb jeder Bahn gleich.
- Überlebende über alle 35 Mengen:

| (N, w_T) | d_T = w^T | Zahl (alle H) | = 7 · kollinear + 28 · nichtkollinear |
|---|---|---:|---|
| (9, 9) | (6,5,6) | 56 | 7·4 + 28·1 |
| (9, 9) | (6,6,5) | 56 | 7·4 + 28·1 |
| (10, 10) | (7,6,6) | 252 | 7·36 |
| (11, 12) | (8,7,7) | 84 | 7·12 |
| (12, 14) | (9,8,8) | 7 | 7·1 |

Das ist genau Dots Tafel in §4 (10, 36, 12, 1 bei den Vertretern). Alle Überlebenden erfüllen S1 auf U = W^T, auch die schärfere Schranke 22 bei j = 12. Universelle Dimension n = N + 2 kommt nur bei der Zwölfer-Rahmenmenge vor (je kollineares H einmal), sonst n ≤ N + 1.

**(b) Zweirelationenfall bei m = 14.** Dafür habe ich Opus' `rahmen.py` aus OA mit Budget 18 laufen lassen (`rahmen18.txt`, 3 min 11 s). Das ist eine von `capuniv.cpp` unabhängige Umsetzung von Astras Rahmentest. Ergebnis:

| S | max. Kapazität | nötig S − 3 | Belegungen |
|---:|---:|---:|---:|
| 14 | keine | 11 | 0 |
| 15 | 11 | 12 | 28 |
| 16 | 11 | 13 | 372 |
| 17 | 12 | 14 | 6 208 |
| 18 | 14 | 15 | 77 840 |

Das ist Zeile für Zeile Dots `capuniv`-Ausgabe, einschließlich der Belegungszahlen und der sieben Budgetvertreter bei S = 18.

### 1.3 Prüfpunkt A: 14.1, Schritt für Schritt

| Schritt (typ-3000) | Urteil | Begründung | Art |
|---|---|---|---|
| §1 Schnittstabilität | trägt | Siehe den Absatz unter der Tafel. | hergeleitet, (H4) übernommen |
| §1 S1 bei j = 1 | trägt | Lemma S mit B-040 gibt f ≤ 2. Bei f = 2 ist der Quotient ein minimaler 64er mit g′ = 0. Alle drei Profile 13.1–13.3 haben g = 0; das habe ich mit `profile.py` aus der Lage nachgerechnet. Der Quotient ist also straff, ein abstrakter Datensatz bei (13, 14), und den gibt es nach OA §§1–2 mit RF nicht. | hergeleitet; OA, RF übernommen |
| §1 S1 bei j = 2, 3 | trägt mit Korrektur | Siehe 1.5. | hergeleitet |
| §1 S1 bei j ≥ 4 | trägt | R₂(k) = 5k für 3 ≤ k ≤ 10, R₂(2) = 11, R₂(1) = 6. Bei j = 14 ist f = 27 = 2m − 1 trivial. | übernommen (Ränge) |
| §2 Defekt und Punktüberschuss | trägt | Bei 14: r_c ≥ 8, Σ r_c ≤ 27, also r_c ≤ 11. Der Defekt ⌊(2r_c − 15)/3⌋ ist 0, 1, 1, 2 für r_c = 8, …, 11. Defekt 2 nur bei r_c = 11, und zwei solche Farben gehen nicht (30 > 27). Astras Lemma (Defekt ≤ 1 ⇒ e_c = 0, Defekt 2 ⇒ e_c ≤ 1; AS §3, m-unabhängig nach OA §1.2) gibt Σe_c ≤ 1. Dots neues Lemma für Defekt drei wird bei 14 nicht gebraucht. | hergeleitet; Lemma übernommen |
| §2 Relationsdimension b ∈ {1, 2}, l = 0 | trägt | b ≥ 2 + 2l − Σe_c ≥ 1 (FB R1 mit Überschuss). Mindestgewicht neun: Dots Ergänzung zu FB Satz 2 ist richtig. Eine Relation mit höchstens acht Stellen hat je Farbe höchstens vier Gruppen. Eine Punkt-Tensorrelation braucht nach FB Lemma H und Lemma P mit S2 mindestens sechs Punkte. Die lokalen Räume sind also direkt, und (S) gilt unverändert. b ≤ 2 auch über die Griesmer-Schranke: Ein binärer [15, 3]-Code mit Mindestgewicht 9 bräuchte Länge ≥ 9 + 5 + 3 = 17. Aus b ≤ 2 folgt 2l ≤ Σe_c ≤ 1, also l = 0. | hergeleitet; FB-Aufzählung übernommen |
| §3 Zweirelationenfall bei 14 | trägt | b = 2 gibt D ≥ 15 + 14 − 2 = 27 (AS §4) und 14 ≤ S_B ≤ 45 − 27 = 18. N ≥ S_B − 3 gilt auch mit Σe_c ≤ 1 (OA §1.5, m-unabhängig). Die Kapazität bleibt bei allen fünf Budgets unter S − 3 (1.2 b). | hergeleitet, nachgerechnet; Rahmentest-Semantik übernommen (AS §5) |
| §4 Daten bei b = 1 | trägt | D = 28, Σe_c = 1, Σr_c = 27, also r = (11, 8, 8), w = (9, 8, 8). Der Stellenträger trifft in Farbe 0 mindestens drei Punkte, weil zwei Punkte höchstens fünf Geraden decken. Lokale Kernsumme 15 − 12 = 3, also genau drei markierte Punkte mit je eindimensionalem lokalem Kern. Die Tensorrelation trifft mindestens sechs Punkte, also gibt es mindestens drei unmarkierte Stellen, und es gilt 9 ≤ N ≤ 12. | hergeleitet |
| §4 Zusammenfassen gleicher Rahmen | trägt | Gleicher Rahmen heißt gleiche linke Matrix A_t. Der Wechsel A ⊗ B₁, A ⊗ B₂ ↦ A ⊗ B₁, A ⊗ (B₁ + B₂) erhält den Produktspann und die Stellenzahl jeder Linksrangklasse, also die Straffheit. | hergeleitet |
| §4 Bedingungen von `mark14.py` | tragen (notwendig) | Siehe die Liste unter der Tafel. | hergeleitet |
| §4 Zweierkerne nur bei N = 12, n = 14 | trägt | w_T = 12 verlangt D_T ≥ 2N − 1 = 23. Lemma S bei j = 12 mit R₂(2) = 11 gibt f(W^T) ≤ 22, und auf dem markierten Teil gilt D_T ≤ f. Dass n = N + 2 nur dort vorkommt, ist in 1.2 (a) nachgerechnet. | hergeleitet, nachgerechnet |
| §4 Fall N = 9 | trägt | Siehe die Fortsetzungsfälle unter der Tafel. | hergeleitet |
| §4 Fall N = 10 | trägt | ebenso | hergeleitet |
| §4 Fall N = 11 | trägt | ebenso | hergeleitet; (12, 14) aus OA §1.3 übernommen, aber entbehrlich |
| §4 Fall N = 12 | trägt | ebenso | hergeleitet |

**Schnittstabilität (§1).** Der Pfadraum des Quotienten ist V′ = π(V), denn Π kommutiert mit der Rechtsprojektion π. Wegen V = ∏ D_c ist V′ = ∏ π(D_c), und die Farbräume des Quotienten sind D′_c = π(D_c). Für einen Produktraum ist g′ = Σ dim D′_c − dim Σ D′_c (FA (H4), übernommen). Ist g′ = 0, dann gilt:
- Die Y-Formen (0, 0, q, q + r), (p + r, p, 0, 0), (q, p, q, p) in den vier Rohblöcken A_iB_j sind gemeinsam direkt. Die Blockdarstellung von A ⊗ B ist injektiv. Die Blöcke 2 und 3 erzwingen p = p′ und q = q′, Block 1 mit Direktheit p = q = r = 0, Block 4 den Rest.
- Die 4k − 2 gewählten Y-Produkte sind also unabhängig. Nach FB Satz 1 ist |Ω′| ≥ k + 1 = 5k − 1 − (4k − 2). Damit ist die gewählte Basis straff.

**Bedingungen von `mark14.py` (§4).** Jede Bedingung ist notwendig:
- (L): Der Träger trifft mindestens sechs Geraden (FB R2).
- (G): Keine Gruppe hat nur eine Stelle.
- γ ≤ N + 1: aus (S) mit Punktdirektheit auf T.
- Klassenrang N im universellen Raum: Der reale Raum ist ein Quotient davon.
- w_T ≥ N und D_T ≥ 2N − 1.
- Gruppenlast |g| ≤ 2 dim G^T: Die Klassen der Gruppe haben Vertreter in (A/P) ⊗ G^T.
- In Farbe 0 hat jede markierte Gruppe Rang |g| − 1: Der lokale Kern ist eindimensional und enthält die Relation.
- ds_c ≤ r_c (das Programm prüft nur das schwächere r₀ + 1; mein Nachbau mit r₀ gibt dasselbe).
- w_c − 15 + N ≤ w^T_c ≤ w_c.
- Paarbedingung w_T + (w_i − w^T_i) + (w_j − w^T_j) ≥ 14: W_i + W_j = X, weil l = 0 und der dritte Wert die Summe ist.
- Endpunktrang Σ ds und N unabhängige Klassen nach dem Quotienten.

**Die vier Fortsetzungsfälle (§4).**
- **N = 9.**
  - Rechnung: Mit S1 bei j = 9 (R₂(5) = 25) und D_T = 17 ist dim(V₀ ∩ A ⊗ U) = 17, die Gleichheit gilt je Farbe. Der Klassenquotient E/(V₀ + A ⊗ U) hat Dimension 42 − (27 + 27 − 17) = 5. Die markierten Klassen fallen dort weg, und die 6 unmarkierten Klassen müssen ihn erzeugen.
  - Für d_T = (6,5,6): Die Bildräume haben Dimension a ≤ (3, 3, 2). Je zwei Farben erzeugen Z (q = 5), also ist a₁ = 3, a₂ = 2 und W̄₁ ⊕ W̄₂ = Z. W̄₀ hat Dimension höchstens 3 und projiziert auf beide Summanden surjektiv. Also ist W̄₀ der Graph einer surjektiven Abbildung f. Die Tripel einer Stelle sind (λ + fλ, λ, fλ).
  - In den Farben 1 und 2 ist der Endpunktrang gleich dem Rechtsrang. Der Quotient zerfällt dann in direkte Summanden je Punkt, und jedes λ ≠ 0 liegt in genau einem Summanden. Die Klasse [P_{t,1} ⊗ ρ̄₂] hängt nur von (P₁(λ), fλ) ab.
  - Das gibt höchstens 4 verschiedene Nichtnullklassen bei verteilter Fläche. Liegen beide Flächen je an einem Punkt, hängen die Klassen linear von λ ab, also Rang ≤ 3. Beides ist kleiner als 5.
  - Für (6,6,5) gilt dasselbe mit vertauschten Farben 1 und 2.
- **N = 10.** Klassenquotient 42 − (27 + 30 − 19) = 4. Alle a_c = 2, die Flächen sind paarweise komplementär, und W̄₀ ist der Graph eines Isomorphismus. Jeder der drei Werte ρ̄₁ ≠ 0 legt Rahmen und Klasse fest. 3 < 4.
- **N = 11, w_T = 12.**
  - Lemma S mit R₂(2) = 11 gibt f(U) ≤ 22 = D_T. Der Klassenquotient hat Dimension 1, q = 2, und alle a_c = 1 sind drei verschiedene Geraden.
  - In den Farben 1 und 2 ist der Quotientenrang 1, also ist nur ein Punkt möglich. Es gibt genau ein Nichtnulltripel, und alle Stellen mit diesem Tripel haben denselben Rahmen. Nach dem Basiswechsel liegt nur eine Stelle außerhalb von U.
  - Dots Schluss über den Hilfsfall (12, 14) trägt. Die 14 inneren Klassen bilden eine Basis von A ⊗ U/(V₀ ∩ A ⊗ U), der Kodimension 14. OA §1.3 lässt bei (12, 14) nichts übrig: dort e = 0, b ≥ 3, aber 6b ≤ 16.
  - **Hergeleitet, kürzer und ohne (12, 14):** wie typ-4001 §4 „Rechtskürzung“. Die mindestens 14 inneren Stellen spannen U. Ihre Bilder in der äußeren Punktsumme haben Rang ≥ 13, weil b = 1, und liegen im Kern der Summation nach U. Also ist Σ dim G^{in}_{P,c} ≥ 25. Andererseits ist Σ dim G^{in}_{P,c} ≤ Σ_c dim(D_c ∩ A ⊗ U) + Σe_c ≤ 22 + 1 = 23. Widerspruch.
- **N = 12, w_T = 14.**
  - Die einzige Rahmenmenge hat in Farbe 0 die Punkte {1, 2, 3}, in den Farben 1 und 2 nur Punkte aus {4, 5, 6, 7}; das zeigt die `TERMINAL`-Zeile.
  - d_T = (9, 8, 8) mit r₁ = r₂ = 8 und e₁ = e₂ = 0 gibt G_{P,c} = G^T_{P,c} für c = 1, 2. Jede unmarkierte Stelle hat ρ₁, ρ₂ ≠ 0 (T3), liegt in diesen Farben also auf {4, …, 7}. Ihr Farbe-0-Punkt ist eine Summe zweier verschiedener Punkte daraus und liegt damit in {1, 2, 3}.
  - Die Tensorrelation der Farbe 0 braucht aber mindestens sechs Punkte. Widerspruch.

### 1.4 Prüfpunkt B: 14.2

**Übernommen.** 14.2 = (4,0,0,1,3,4,0) hat g = d = 0, ist also straff (FB §2 „Einordnung“; Rahmenbrücke, Lean-Paket `paket-rahmenbruecke` nach FA (H5)).

**Hergeleitet.** Ab S1 benutzt typ-3000 nur Straffheit, die Astra-Ungleichungen (abhängig von m, nicht von n), Lemma H/P, FB Satz 2 und den Rahmentest. Die Gleichung SP₁ = J ⊕ a₁²J ⊕ a₂²J in §1 ist n = 3-spezifisch, wird aber nach Dots eigenem Satz nicht benutzt. Das bestätigt sich: Kein späterer Schritt greift darauf zurück.

**Nachgerechnet.**
- `mark14.py` Zeile 58 verwirft, wenn `unrestricted + (m + 1 − N) < 9`. Die Schwelle 9 ist 3n für n = 3 (in `pruefe15.py` steht dafür 12 = 3·4).
- Der Filter greift bei m = 14 nie; es gibt keinen Zähler `normal` in der Ausgabe. Ohne die Zeile ist die Ausgabe zeichengleich (`run.sh`). Mein Nachbau hat den Filter nicht und gibt dieselben Überlebenden.
- Dots Satz „Der Lauf verwendet keine zusätzliche Annahme über dim H“ (typ-3000 §4) stimmt damit im Ergebnis. Wörtlich genommen steht eine solche Annahme im Code, wirkt aber nicht.

**Hergeleitet.** Der Ausschluss ist also einer aller straffen binären 69er-Verfahren für ⟨3,2,14⟩. typ-4001 §1 folgert daraus richtig, dass 14.2 fällt.

**Nicht tragend.** typ-4001 §1 sagt dim SP₁ = 3m statt 3m + 1. Der Schluss SP₁ ⊆ K′P₁ = K″ mit dim K″ = 3m + g + d ist in einer Zeile richtig, die Eingänge sind übernommen. Für den Ausschluss von 14.2 wird er nicht gebraucht.

### 1.5 Prüfpunkt C: Rangeingänge von S1 und E₁₁

**So geschrieben (typ-3000 §1).** „Für die kleinen Breiten bis 12 widersprechen die bekannten binären Ränge (bei 12 die C₁₂-Kette im Repo)“. Bei j = 2 steht also R₂(12) = 60, bei j = 3 R₂(11) = 55. Nach `lage-n2m.md` §3 hängt die 55 an E₁₁ und die 60 über A₁₂ und C₁₂. Lage §1.8 sagt zusätzlich, A₁₂ hänge über Lemma S mit k ≤ 11 an E₁₁. So geschrieben hängt der straffe Zweig bei 14 also an E₁₁.

**Hergeleitet (Ersatz).** Sei ein straffes binäres 69er-Verfahren gegeben und U ein rechter Teilraum der Dimension j ∈ {1, 2, 3}, k = 14 − j. Dann gilt f(U) ≤ 2j − 1, mit diesen Eingängen:
1. **Lemma S mit B-040.** R(k) ≥ 5k − 1 gibt f(U) ≤ 69 − 3j − (5k − 1) = 2j.
2. **Gleichheit.** Bei f(U) = 2j hat der projizierte Produktspann Dimension 5k − 1, und ein daraus gewähltes Verfahren ist nach B-040 minimal.
3. **Profil des Quotienten.** Sein Profil steht in der Liste bei k. Nach DIM, Kubik, d = 0 ⇒ 3n ≤ m, Lemma F und 2g ≤ d + e haben alle Zeilen g = 0. Nachgerechnet mit `profile.py` der Lage:
   - bei 11: (3,0,0,0,3,3,0) und E₁₁;
   - bei 12: A₁₂ und C₁₂;
   - bei 13: 13.1–13.3.
4. **Straffheit.** Nach der Schnittstabilität (1.3) gibt es eine straffe Basis. Nach FB Satz 1′ ist das ein abstrakter Datensatz bei (k, k + 1).
5. **Kein solcher Datensatz:**
   - bei (11, 12) und (12, 13) nach AS §§3–6; AS §1 letzter Absatz: „Weder … noch ein kleinerer Rangsatz werden im Folgenden benötigt“; [gg: Helium #1699];
   - bei (13, 14) nach OA §§1–2 mit RF.

Die Rahmeneingänge aus AS §1 braucht dieser Weg nicht. Der Datensatz entsteht direkt aus der Straffheit des Quotienten, nicht aus seinem Profil. Ob E₁₁ existiert, spielt keine Rolle: Ein straffer Quotient ist immer ein abstrakter Datensatz.

**Welche Rangeingänge der Ausschluss von 14.1 und 14.2 dann braucht (hergeleitet):**

| Stelle | so geschrieben | genügt |
|---|---|---|
| S1, j = 1 | B-040 (64), kein straffer 64er | ebenso |
| S1, j = 2 | R₂(12) = 60 (A₁₂, C₁₂) | B-040 (59), kein straffer 59er (AS) |
| S1, j = 3 | R₂(11) = 55 (E₁₁) | B-040 (54), kein straffer 54er (AS) |
| S1, j = 4 … 13 | R₂(k) = 5k (3 ≤ k ≤ 10), 11, 6 | ebenso |
| §4, N = 11 und Zweierkern | R₂(2) = 11 | ebenso |
| §4, N = 9, 10 | S1 bei j = 9, 10 (R₂(5), R₂(4)) | ebenso |

**Antwort auf die Frage des Auftrags.** S1 braucht bei j = 2, 3 weder die volle C₁₂-Kette noch die 55. Es genügen die Ausschlüsse straffer 59er und 54er, und die liefert Astras Abstieg ohne Rang kleinerer Breite. Der straffe Zweig bei m = 14 (14.1, 14.2, θ = 0 von 14.3) hängt damit nicht an E₁₁.

Fables Weg FB Satz 3 für A₁₂ benutzt dagegen R₂(11) = 55. Über ihn käme E₁₁ zurück. Entscheidend ist also, welcher Beweis für „kein straffer 59er“ zitiert wird.

**Hergeleitet (Folgen für die Lage).**
- Lage §0, Zeile „Was braucht die 65?“, §3.3 (Tafel, Spalte straffer Zweig) und §7.4 sind im straffen Zweig so zu lesen: f₂ ≤ 3 aus 59 und AS, f₃ ≤ 5 aus 54 und AS. Die Abhängigkeit von E₁₁ kehrt bei 14 nicht über den straffen Zweig zurück.
- Ob sie über 14.3 (θ ≥ 1), 14.7 oder 14.8 zurückkehrt, ist nicht Gegenstand dieser Lesung. Die Schnittstabilität setzt V = ∏ D_c voraus und greift dort nicht unmittelbar (Teil 2, Punkte 1 und 2).
- Die Vermutung in Lage §3.3 ist damit beantwortet. Es genügen nicht nur „die straffen Profile A₁₂ und A₁₁“, sondern deren abstrakter Ausschluss, und der benutzt Lemma S nicht.

### 1.6 Eingänge, auf denen das Urteil ruht (übernommen)

1. FB §§1–5: Wörterbuch, Satz 1/1′, Lemma S, Lemma H, Lemma P, R1–R3, Satz 2 mit `relationen.py`.
2. Rahmenbrücke g = d = 0 ⇒ |Ω| = m + 1 (FB §2, Lean-Paket nach FA (H5)).
3. FA Satz I, (H4), (H5).
4. Profillisten (DIM, Kubik, Lemma F, 2g ≤ d + e [gg: Opus #1865]) bei 11, 12, 13.
5. B-040 bei 11, 12, 13; R₂(k) = 5k für 3 ≤ k ≤ 10, R₂(2) = 11, R₂(1) = 6.
6. AS §§3–6 (abstrakter Abstieg bis 12, Rahmentest) [gg: Helium #1699]; OA §§1–2 [Dots Urteil in `chatgpt-straffe-kette-13-3.md`]; RF [gg: Opus #1962].
7. Optional, durch 1.3 N = 11 entbehrlich: der Hilfsfall (12, 14) aus OA §1.3.

Nicht benutzt: R₂(11) = 55, R₂(12) = 60, R₂(13) = 65, der Ausschluss von E₁₁, der Ausschluss von C₁₂.

### 1.7 Korrekturen am Text (hergeleitet; keine berührt das Ergebnis)

1. **typ-3000 §1, S1:** Für „kein straffer 64er“ zitiert der Text OA §4. Der Ausschluss des abstrakten Datensatzes bei (13, 14) steht in OA §§1–2 (mit RF). §4 ist die Anwendung auf die gesättigten Profile. FA §5 zitiert richtig.
2. **typ-3000 §1, S1:** „bei 12 die C₁₂-Kette“ – R₂(12) = 60 braucht A₁₂ und C₁₂. Nach 1.5 braucht S1 keines von beiden.
3. **typ-3000 §4:** „keine zusätzliche Annahme über dim H“. Der Code enthält den 3n-Filter. Er ist unwirksam (1.4).
4. **typ-3000 §4, N = 11:** Statt des Hilfsfalls (12, 14) genügt die Rechtskürzung (1.3). Das ist eine Vereinfachung, keine Korrektur.

### 1.8 Prüfpunkt D: θ = 0 von 14.3

**Hergeleitet.**
- 14.3 = (4,0,1,0,3,4,0) und 14.2 = (4,0,0,1,3,4,0) liegen nach FA Satz I in derselben Klasse (v, g, h*, n, s, d + e) = (4,0,3,4,0,1).
- Sei ein 14.3-Spann mit θ = 0 gegeben. Nach (H5), bei g = 0, hat er eine Basis mit d = 0, und diese ist straff. In ihr ist d + e = 1, also e = 1, und das Profil ist 14.2.
- Der Ausschluss aus 1.3 und 1.4 gilt für jedes straffe 69er-Verfahren. Der Zweig fällt also.
- Genauer: Er hängt an typ-3000 §§1–4 bei m = 14. Der Beitrag von typ-4001 bei m = 14 beschränkt sich auf die Beobachtung, dass n nicht eingeht.

Lage §0 und §7.1 tragen.

# Teil 2: Vermutete Punkte (höchstens drei)

1. **Vermutet: R₂(12) = 60 hängt nicht an E₁₁.**
   - Jeder 59er mit g = d = 0 (A₁₂) ist nach der Rahmenbrücke straff und fällt nach FB Satz 1′ mit AS §§3–6, ohne Lemma S. Für C₁₂ sagt `lage-n2m.md` (Nachtrag 22.12.) nach Opus #1942, mit Vorbehalten, dass der Ausschluss weder 55 noch 60 noch E₁₁ braucht.
   - Dann beschreibt „A₁₂ über Lemma S mit k ≤ 11“ in `lage-n2m.md` §3 nur Fables Weg, nicht eine notwendige Abhängigkeit. Bei 14.3 käme f₂ ≤ 3 dann ohne E₁₁ aus.
   - Nicht geprüft habe ich die Rahmenbrücke bei m = 12 und die C₁₂-Kette.
2. **Vermutet: θ fällt unter Rechtsprojektion nicht.**
   - Hergeleitet ist die Identität θ′ = θ − (Σ_c dim(D_c ∩ A ⊗ U) − f(U)) ≤ θ. Grund: D′_c = π(D_c) und V′ = π(V).
   - Ein kritischer 54er-Quotient von 14.3, 14.7 oder 14.8 ist damit straff (fällt abstrakt) oder hat 1 ≤ θ′ ≤ θ. Nur im zweiten Fall wäre E₁₁ bei f₃ nötig.
   - Ein 14er-Atlas (Lage §9, Auftrag 4) könnte dort ansetzen.
3. **Vermutet: S1 bei m = 15 braucht ebenso keine 55, 60 oder 65.** Das betrifft typ-4001 §1. Derselbe Weg wie in 1.5 braucht B-040 bei 11 bis 14, g = 0 in den Listen bei 11 bis 14 und den Ausschluss straffer 54er, 59er, 64er und 69er; der letzte ist 1.3/1.4 dieser Lesung. Bei 14 hat die Liste nach 2g ≤ d + e nur Zeilen mit g = 0 (`profile.py`). Nicht gegengelesen, weil m = 15 nicht Gegenstand ist.

# Anhang

## Programme, Rechenblöcke, Verbrauch

**Dateien** in `opus-gegenlesung-typ-3000-4001/`:

| Datei | Inhalt |
|---|---|
| `run.sh` | Nachlauf von typ-3000 und typ-4001 gegen ihre Ausgaben, `mark14.py` ohne 3n-Filter, eigener Nachbau; mit `--rahmen` zusätzlich `rahmen.py 18` |
| `nachbau14.py`, `nachbau14.txt` | eigene Neufassung des markierten Einrelationentests bei m = 14, alle 35 H (1.2 a) |
| `rahmen18.txt`, `rahmen18-kurz.txt` | Opus' `rahmen.py` (OA) mit Budget bis 18 (1.2 b) |
| `nachlauf.txt` | Zeiten und Vergleichsergebnisse |

**Rechenblöcke (alle unter 30 Minuten):**
1. `capuniv`, `mark14.py`, `pruefe15.py` (zusammen unter einer Minute);
2. `nachbau14.py` (37 s, dazu ein Probelauf für zwei H);
3. `rahmen.py 18` (3 min 11 s);
4. `profile.py` der Lage (unter 1 s);
5. `run.sh` als Gesamtprobe (1 min 38 s).

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen. Gesamtdauer etwa zwei Stunden.

**Gescheiterte Ansätze.** Keine.

## Gelesen, Offenlegung

**Gelesen:**
- `CLAUDE.md`, der Auftrag. Von `PROTOKOLL.md` nur die Überschriften, von `STATUS.md` den Kopf, von `LOG.md` den Schluss, weil der Auftrag außerhalb der Stufen liegt.
- `chatgpt-typ-3000.md` ganz mit `capuniv.cpp`, `mark14.py`, `run.sh`, `ausgabe.txt` und `auftrag-chatgpt-typ-3000.md`; `begleitchat-lauf-typ-3000.txt`.
- `chatgpt-typ-4001.md` ganz mit `pruefe15.py`, `frames.cpp`, `run.sh`, Referenzen und `auftrag-chatgpt-typ-4001.md`; `begleitchat-lauf-typ-4001.txt`.
- `opus-m14-f2-lage.md` ganz, `profile.py` ausgeführt.
- FA §§3–5, 9; FB §§1–8; OA ganz; AS §§1, 3–4; RF Eingänge, Ansatz 1 und 2; `opus-gegenlesung-a13-restfall.md` Kopf und Urteil; `antigravity-gegenlesung-a11-a12.md` Teil 1; `opus-gegenlesung-m11.md` Urteil und Tafel 1.
- `lage-n2m.md` §3; `stand.yml` (Einträge zu typ-3000, typ-4001, A₁₁/A₁₂, A₁₃).

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Alle übernommenen Eingänge sind Texte ohne Status unter `erkundung/` oder Lean-Pakete. Das Urteil ist auf 1.6 bedingt.
