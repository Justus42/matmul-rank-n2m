Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Ausschlüsse der Nebentupel (0,1,1) und (1,1,1) bei π′ = 3 und Astra §6, erster Absatz

Auftrag: `auftrag-opus-gegenlesung-13-3-pi-drei.md`. Gelesener Stand: Zweig `main` am 22.12.2026 (Kopf `fcb4348`). Pfade ohne Ordner liegen unter `erkundung/moonshots/3213-fanokern/`.

**Kürzel.**
- D3 = `chatgpt-13-3-pi-drei.md`
- GK = `gegenlesung-13-3-pi-drei-kern.md`
- N3 = `chatgpt-13-3-pi-drei-nebentupel.md`
- E111 = `chatgpt-13-3-pi-drei-eins-eins-eins.md`
- N011 = `chatgpt-13-3-pi-drei-null-eins-eins.md`
- HB = `chatgpt-13-3-pi-drei-null-eins-eins-hebung.md`
- PD = `chatgpt-13-3-punktdirektheit.md`
- OG = `opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md`
- Astra = `erkundung/a10-a12/codex-astra-e11-c12-f2.md`

**Belegarten.**
- **Hergeleitet:** Ich habe den Schritt selbst von Hand nachvollzogen oder ergänzt.
- **Nachgerechnet:** Eigenes Programm im Ordner `opus-gegenlesung-13-3-pi-drei/` oder ein eigener Lauf von Dots `run.sh`. Ich sage jeweils, welches von beiden.
- **Übernommen:** Ich stütze mich auf die genannte Quelle, ohne sie hier nachzuvollziehen.

## Kurzantwort

1. **Gesamturteil zu π′ = 3 ohne (0,0,1): trägt, unter den übernommenen Eingängen.** Die beiden Nebentupel (0,1,1) und (1,1,1) sind relativ zu D3s Eingangsregister leer.
   - Ich habe keinen falschen Schritt gefunden, der ein Ergebnis ändert, und keine Korrektur gebraucht.
   - Es gibt drei Präzisierungen (P1 bis P3 unten).
   - Es gibt drei Vorbehalte: Die Registerregeln von D3 §§5–6 sind nicht gegengelesen. Die vorgelagerten Filter von N3 §§1–3 und §§5–8 habe ich nur nachlaufen lassen. Die Endrechnung `hyper.cpp` in E111 habe ich nicht unabhängig nachgebaut.
2. **Zählteil.**
   - Alle vier `run.sh` laufen hier durch: 4, 84, 143 und 51 Sekunden; alle Referenzausgaben stimmen.
   - **Eigener Nachbau der Zählungen:**
     - Eingangsregister: 111 Zeilen und 388 925 Signaturen, auch aus D3s Regeln von Grund auf neu erzeugt.
     - Abgaberegister von N3: 66 Zeilen, 149 Signaturen, 24 Modelle bei u = 0; 5 Zeilen, 8 Signaturen, 20 Modelle bei u = 1.
     - 66 → 3 bei N011, also 63 Zeilen fallen.
     - Σ dim D_c je Modell.
   - **Eigener Nachbau der Hebung der letzten drei Zeilen:** H1, H5, H7, H8, die Lokalisierung und der Viererschnitt.
   - Keine Abweichung.
3. **Strukturteil.**
   - Der Satz zum Auswertungsrang 3n − 1 trägt.
   - H1 trägt. Die Rechnung ist scharf, weil in den drei Zeilen D_in = κ₀ + j gilt. Genau diese Ungleichung ist auch die b = 0-Untergrenze des Registers.
   - Der Hebel aus Annullator und Punktträgern trägt. Ich trenne unten, was die 553 119 744 Formen erschöpfend abdecken und was Normalform ist.
   - f₁ ≤ 1 geht in N3 nur an einer Stelle ein: an der binären Kerngeraden K = ker ℰ im Binärzweig. E111, N011 und HB benutzen f₁ nicht.
4. **Astra §6, erster Absatz: trägt.**
   - |Ω| ≥ 14 folgt mit den Eingängen Astra §1, §2 (Formel für |Ω|, Paarraum ℒ, Tabelle (k, L) = (11, 21)), §3 (Fehlertripel u(h), w(h), Schluss über π und Θ) und dem ersten Absatz von §4 (Annullatorverbot bei k = 11).
   - ℓ₀ = 0 wird nicht gebraucht.

## Teil 1: Urteile

### Übersicht

| Nr. | Prüfpunkt | Urteil |
|---|---|---|
| Z1 | Läufe aller vier `run.sh` | trägt |
| Z2 | Eingangsregister gegen D3 und GK | trägt (Vorbehalt V1) |
| Z3 | Σ dim D_c je Modell, (1,1,1) und (0,1,1) | trägt |
| Z4 | Zeilenzahlen 111, 66, 63 | trägt (Vorbehalt V2) |
| Z5 | Hebung der letzten drei Zeilen (HB) | trägt |
| S1 | Satz zum Auswertungsrang 3n − 1 (N3 §4.1) und seine Folgerungen | trägt |
| S2 | Binärzweig: Fano-Relationen und gesättigter Viererschnitt (N3 §5, §5.1) | trägt mit Präzisierung P1, Vorbehalt V2 |
| S3 | Wo f₁ ≤ 1 eingeht | trägt mit Präzisierung P2 |
| S4 | (1,1,1): Annullator und Punktträger (E111 §5), erschöpfend und Normalform | trägt (Vorbehalt V3) |
| S5 | (0,1,1): Relationsraum H1 und Hebung (HB §§1–5) | trägt mit Präzisierung P3 |
| A | Astra §6, erster Absatz: \|Ω\| ≥ 14 | trägt |
| G | Gesamturteil π′ = 3 ohne (0,0,1) | trägt unter den übernommenen Eingängen |

### Z1. Läufe

**Nachgerechnet (eigener Lauf).** `opus-gegenlesung-13-3-pi-drei/dot-laeufe.sh` ruft die vier `run.sh` unverändert auf, mit `PYTHONSAFEPATH=1` und je höchstens 30 Minuten. Umgebung: Python 3.13, g++ 13.3, vier Kerne. Die Protokolle liegen als `lauf-*.txt` im Ordner.

| Bericht | Dauer | Ausgang | Schlusszeile |
|---|---:|---|---|
| HB | 4 s | 0 | „All reference files identical.“ |
| N011 | 84 s | 0 | „Alle 18 Referenzausgaben stimmen.“ |
| N3 | 143 s | 0 | „Alle neun Referenzausgaben stimmen.“ |
| E111 | 51 s | 0 | „Alle 17 Referenzausgaben stimmen.“ |

Ein Lauf zeigt nur, dass die Programme die abgelegten Ausgaben wieder erzeugen. Ob die Programme das Richtige rechnen, steht in den folgenden Punkten.

### Z2. Eingangsregister gegen D3 und GK

**Nachgerechnet (eigener Code, `zaehlung.py` Teil A).**
- **Gleichheit der Dateien.** N3s `input.jsonl` hat genau die 111 Zeilen mit π′ = 3 aus D3s `refs/rest.jsonl`, in gleicher Reihenfolge. Sie sind bis auf das Feld `sides` gleich.
  - D3 führt alle drei Tupel (0,0,1), (0,1,1), (1,1,1).
  - N3 führt nur die beiden beauftragten.
- **Signaturen.** 388 925 Breitensignaturen je Seitentupel.
- **Verteilung nach κ₀.**

  | κ₀ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
  | Zeilen | 1 | 1 | 2 | 4 | 8 | 13 | 22 | 26 | 25 | 9 |

- **b und e.** Alle Zeilen haben b = 0 und e = (0,0,0).
- **D_in.** In allen 111 Zeilen gilt D_in = Σ r_c und D_in ≥ κ₀ + j. Gleichheit D_in = κ₀ + j gilt in 78 Zeilen.
- **Neunerrand.** Die neun κ₀ = 9-Zeilen stimmen mit D3 §6 überein: fünf Zeilen mit j = 12, D_in = 21 und vier mit j = 13, D_in = 22.
  - Das Feld `width12_cut_sides` vermerkt für j = 12: Beim Verlust 21 bleibt nur (0,0,1), beim Verlust 22 alle drei Tupel.
  - Die beiden beauftragten Tupel kommen dort also nur mit Verlust 22 vor. Das ist D3 §6: „Geht Rang 22 verloren, … Dieser Fall bleibt.“

**Nachgerechnet (eigener Code, `zaehlung.py` Teil A2).** Ich habe die numerischen Zeilen (κ₀, j, r, D_in) unabhängig von `budget.py` aus den Regeln aufgezählt, die D3 §§5–6 nennt:
- r_c ≥ ⌈κ₀/2⌉;
- D_in ≤ min(3j − κ₀, β, f_j);
- b = 0 nur bei D_in ≥ κ₀ + j;
- kein reiner saturierter Schnitt bei j = 10, 11, 12;
- j + β − D_in ≥ 13;
- der markierte Neuner fällt;
- die Breitenregeln.

Ergebnis: dieselben 111 Zeilen und dieselben 388 925 Signaturen.

**Gegen GK (hergeleitet).** GK §7 lässt bei π′ = 3 nur q_Ω = 1 mit (u, d_Ω) ∈ {(0,0), (0,1), (1,1)} stehen. Das Feld `sides` in D3 trägt genau diese drei Tupel, N3 übernimmt davon die beiden beauftragten. Weitere Zeilenaussagen trifft GK nicht.

**Urteil: trägt.**

**Vorbehalt V1.** GK hat D3 nur bis §4.1 gegengelesen. Die Regeln, aus denen die 111 Zeilen entstehen, sind nicht gegengelesen, ebenso die dahinterstehenden Programme. Gemeint sind:
- D3 §5: `one.py`, `two.cpp`, `pi3marked.cpp`, der markierte Neuner, κ₀ ≤ 9, die Ausschlüsse reiner Schnitte;
- D3 §6: `onewide.cpp`, die Grundbudgets aus `chatgpt-straffe-kette-13-3.md` und `chatgpt-13-3-pi-zwei.md`.

Meine Aufzählung zeigt nur, dass die Arithmetik aus diesen Regeln genau das Register ergibt. Die Regeln selbst sind übernommen.

### Z3. Σ dim D_c je Modell

**Nachgerechnet (eigener Code, `zaehlung.py` Teil C).** Je Modell habe ich β_c, die Kollisionsbits e_c und die Keilwerte der Generatoren aus den Modelldateien gelesen. Daraus habe ich berechnet:
- dim D_c = β_c + 1 + [e_c = 2]: reine Pfade, Paketlabel und das Zusatzlabel, wenn e_c = 2;
- die Untergrenze L_D = 23 + Rang der Generator-Keile für dim D^E. Sie gilt, weil E₀ (Dimension 23) im Kern des rohen Keils liegt.

**(1,1,1), 20 Modelle:**

| Typ | Modelle | dims D_c | Σ | L_D |
|---|---|---|---:|---:|
| β = (6,8,8) usw., e = (2,2,2) | 1, 2, 5, 6 | Permutationen von (8,10,10) | 28 | 28 |
| ebenso | 0, 3, 4, 7, 8, 9, 14, 15, 18, 19 | Permutationen von (8,10,10) | 28 | 27 |
| β = (7,7,8) usw., ein e_c = 0 | 10, 11, 12, 13, 16, 17 | Permutationen von (8,9,10) | 27 | 27 |

- Die vier Modelle, die E111 nach §4 noch behandelt (1, 2, 5, 6), sind genau die mit Σ = L_D = 28.
- Dort ist D^E direkt mit dim D^E = 28. Das benutzt E111 §5.1.

**(0,1,1), 24 Modelle:** Alle haben β = w = (8,8,6) und dims D_c = (10,10,7). Σ = 27 = L_D, also ist D^E direkt. Das ist die Tabelle in N011 §1.2.

**Urteil: trägt.**

Hinweis zu meinem Code: Der erste Lauf gab für (0,1,1) L_D = 26. Ich hatte den Keil des Zusatz-Generators bei u = 0 als (t₀, t₁, t₀+t₁) gelesen. Nach N3 §4 und `normal.py` (`components`) ist er bei u = 0 aber (t, t, t). Nach der Korrektur stimmt alles. Der Fehler lag bei mir, nicht bei Dot.

### Z4. Zeilenzahlen 111, 66, 63

**Nachgerechnet (eigener Code, `zaehlung.py` Teil B).**

**111 → 66: der Abgang aus N3.**
- `final-0.jsonl` (u = 0, Tupel (0,1,1)):
  - 66 Zeilen, 149 Signaturen;
  - 24 Modelle: 0, 1, 2, 3, 5, 6, 8, 11, 12, 13, 14, 15, 24, 26, 27, 28, 29, 31, 32, 33, 35, 36, 38, 39;
  - nach κ₀: 22 bei 6, 23 bei 7, 19 bei 8, 2 bei 9.
- `final-1.jsonl` (u = 1, Tupel (1,1,1)): 5 Zeilen, alle mit κ₀ = 9, 8 Signaturen, 20 Modelle.
- Das stimmt mit N3 §9 überein.

**Übergaben.** Alle sechs Übergabedateien sind byteweise gleich (Git-Blobs):

| Von N3 | Nach | Blob |
|---|---|---|
| `final-0.jsonl` | N011 `rows.jsonl` | `5ffd7ec` |
| `contract-0.jsonl` | N011 `models.jsonl` | `54c6ccd` |
| `final-1.jsonl` | E111 `rows.jsonl` | `9e0f4a2` |
| `contract-1.jsonl` | E111 `models.jsonl` | `e703b63` |
| N011 `ref/rest.jsonl` | HB `input/rest.jsonl` | `4909495` |
| N011 `ref/rest-models.jsonl` | HB `input/rest-models.jsonl` | `76239c9` |

**66 → 3: der Abgang aus N011.**
- Rest: 3 Zeilen (κ₀, j, r, D_in):
  - (6, 11, (5,6,6), 17)
  - (7, 12, (5,7,7), 19)
  - (8, 12, (6,7,7), 20)
- Modelle 0, 1, 2, 3, 24, 28, 32, 36. Alle drei Zeilen liegen unter den 66.
- Also fallen 63 Zeilen, wie N011 und der Auftrag sagen.

**Urteil: trägt** für die Zahlen und Übergaben.

**Vorbehalt V2.** Die Ausschlusslogik der Filterkaskade habe ich gelesen und die Läufe reproduziert, aber nicht nachgebaut:
- in N3: Quotient, Schlüssel und Querbudget nach §§1–3; Relations-DP; Träger; Stift; gemeinsames Fünferbild nach §§5–8;
- in N011: §§2–5, also Fünferbild, skalares Inaktivenhyperplan-Bild, Klassenquotienten und gemeinsamer rechter Quotient.

Die Zeilenzahlen sind nachgerechnet, die Ausschlüsse dahinter nur gelesen. Ausnahmen sind S1 und der Viererschnitt in S2: Diese habe ich hergeleitet.

### Z5. Hebung der letzten drei Zeilen

**Nachgerechnet (eigener Code, `hebung_nachbau.py`).** Ich habe den Nachbau aus der Herleitung in HB geschrieben, nicht aus `check.py`. Gelesen werden nur N011s `ref/rest.jsonl` und `ref/rest-models.jsonl`: 26 Abbildungen in 23 Konfigurationen. Ergebnisse:

| Schritt | Ergebnis | Dot (HB) |
|---|---|---|
| H1: dim K₀ + dim K₁ + dim K₂ | (0,0,1), (0,0,2), (1,1,2), Summe = 2κ − j in allen drei Zeilen | gleich (Tabelle §1) |
| H5 (κ = 6, 7) | v-Lösungen nur in Konfig. 14–16 (bei p = 6), w-Lösungen nur in 17–19 (bei p = 5), nie beide; 0 überlebende Abbildungen | „All 26 maps rejected“ |
| H7 (κ = 8) | kein Trägerbit mit beiden Relationsbits null, Konfig. 0, 1, 2 | gleich |
| H8 (κ = 8), bewegliche Parität | d = 3: 0 von 3 211 264 Fällen; d = 4: 1216 je Konfiguration | „{0: 1216, 1: 1216, 2: 1216}“ |
| Lokalisierung | in allen 3 × 1216 Fällen beide Träger auf einer linken Matrix | gleich (§4.3) |
| Viererschnitt | 36 Paare; reiner Rang mindestens 6, mit beiden Defektklassen mindestens 8; die Defektklassen sind immer unabhängig modulo reinem Rang | 8 > 7 (§5) |
| Lemma S | 64 − 3·4 − 45 = 7 | gleich |

**Urteil: trägt.**

Ich habe zusätzlich nachgesehen, dass für κ = 8 die Slotreihenfolge `[[0,4,0],[1,4,0],['extra','r2']]` ist. Die einzige Slotmaske je aktivem Schlüssel ist dann χ(y) am U-Slot von Farbe 1 plus a₂ am Slot r₂, wie HB §2 sagt.

### S1. Satz zum Auswertungsrang 3n − 1 (N3 §4.1)

**Hergeleitet.**

**Annahmen.** n ausgerichtete Auswertungen X → A, dim A = 3. Das gemeinsame Bild I ⊂ A ⊗ M, dim M = n, hat Kodimension eins. Der Produktspann enthält die ganze Ausgabe.

**Schritt 1: Die Keilabbildung A ⊗ I → Λ²A ⊗ M ist surjektiv.**
- Sonst gäbe es ein Nichtnull-Funktional Φ auf Λ²A ⊗ M, das das Bild annulliert.
- Für jedes m* ∈ M* mit Φ(·, m*) ≠ 0 ist ω = Φ(·, m*) eine alternierende Form auf A.
- Die Kontraktionen a ↦ ω(a, ·) ⊗ m* liegen in I^⊥, und I^⊥ ist eindimensional.
- Also hat ω höchstens Rang eins. Alternierende Formen haben geraden Rang, also ist ω = 0, ein Widerspruch.

**Schritt 2: der Widerspruch über den Annullator.**
- Sei L ≠ 0 der Annullator von I, aufgefasst als L: M → A*.
- Y liefern keinen Keil.
- Ein Ω mit Gerade ⟨p, q⟩ hat drei additiv verbundene, ausgerichtete Werte. Sie haben deshalb einen gemeinsamen Koeffizienten α, und der Keil ist (p∧q) ⊗ α.
- Aus L(p ⊗ α) = L(q ⊗ α) = 0 folgt L(α) ∈ ⟨n_ω⟩, wobei n_ω die Normale von p∧q ist.
- Unter id ⊗ L wird jeder Keilwert n_ω ⊗ L(α) ein Vielfaches von n_ω ⊗ n_ω, also symmetrisch.
- Nach Schritt 1 muss das Bild aber ganz A* ⊗ im L treffen. Für v ∈ im L, v ≠ 0, und n ∉ ⟨v⟩ ist n ⊗ v nicht symmetrisch.
- Widerspruch.

**Folgerungen, hergeleitet.**
- **k_H = 12 im Binärzweig.** Mit k_H ≥ 11 (übernommen, N3 §4) wäre k_H = 11 genau der Fall „Kodimension eins“. Also ist k_H = 12, und K = ker ℰ ist eine Gerade, auch bei u = 1.
- **Konstantenrang neun im nichtbinären Zweig.** Rang ≥ 8 (übernommen); Rang 8 ist Kodimension eins in A³ ⊗ F₂³, also fällt er.
- E111 §2 stützt den Konstantenrang neun auf den Satz. N011 §§1.2 und 2 übernehmen k_H = 12 bei u = 0 aus Lemma D und schließen daraus auf Rang neun; dort ist der Satz nicht nötig.

**Urteil: trägt.**

### S2. Binärzweig (N3 §5 und §5.1)

**Hergeleitet (Fano-Relation).** Die sieben Tensoren R ⊗ R (R ∈ Fano) haben genau eine lineare Relation, die Summe. Aus Σ R² ⊗ α_R = 0 folgt deshalb α_R = α für alle R. Für α ≠ 0 liegt Sym²A ⊗ ⟨α⟩ in der Farbhülle. Der Preis 6 + ⌈3·3/2⌉ = 11 > 10 schließt das in kleinen Farben aus.

**Hergeleitet (Viererschnitt §5.1).** Nach dem Schnitt mit S = ℰ⁻¹(A ⊗ ⟨α⟩), dim S = 4, gilt
27 = dim E′ ≤ dim E₀′ + 3 dim Ŵ_a′ − dim B_a′ ≤ 16 + 2(β_a − 7) ≤ 24 für β_a ∈ {10, 11}.

Die Ungleichung braucht drei Dinge:
- E = E₀ + A ⊗ Ŵ_a, weil die große Farbe a sichtbar ist;
- dim E₀′ ≤ 23 − 7, weil der reine Schnitt in a Rang 7 hat;
- D_a′ = B_a′, weil alle Labels über S vertreten sind.

**Übernommen** sind die DP-Tabelle (welche Tupel nach der Relations-DP bleiben) und f₄ = 7. f₄ = 7 kommt aus Lemma S mit R(⟨3,2,9⟩) ≥ 45 (Lean `five_mul_le_rank`, nach HB §0). Die Arithmetik 64 − 12 − 45 = 7 ist nachgerechnet (`zaehlung.py` Teil D).

**Präzisierung P1.** `normal.py` testet die Alternative k = 2 noch mit f₂ = 3. Ein Ausschluss verlangt dort aber, dass beide Werte überschritten werden: val(k=1) > 1 und val(k=2) > 3. Nach S1 ist K immer eine Gerade, also entscheidet nur der Test mit f₁. Der Wert f₂ = 3 (über 55) ist damit ein harmloses Überbleibsel und trägt nichts. Das passt zu OG Punkt 9, wonach N3 in §5 nur f₁ und f₄ benutzt.

**Urteil: trägt mit Präzisierung P1, Vorbehalt V2** (die DP selbst ist nur nachlaufen gelassen).

### S3. Wo f₁ ≤ 1 eingeht

**Hergeleitet (durch Lesen der Berichte und des Codes).**
- **N3 §5, einzige Stelle.** f₁ = 1 ist der Rangpreis für V ∩ (A ⊗ K)³ an der binären Kerngeraden K = ker ℰ in `normal.py` und `relations.py`. „Verlangt sind f₁ = 1 und f₄ = 7.“
- **N3 §§6–8.** Der nichtbinäre Zweig benutzt f₁ nicht.
- **E111** benutzt f₁ nicht. Die Normen, der Annullator und die Punktträger kommen ohne Lemma S aus.
- **N011** benutzt f₁ nicht.
- **HB** benutzt nur f₄ = 7 (§5).
- **D3 §4.1 im Zweig (0,0,1)** benutzt f₁ = 1, gehört aber nicht zu diesem Auftrag.

**Quelle von f₁ ≤ 1 an K.** K ist binär (Kern eines binären ℰ im Binärzweig).
- PD liefert f(⟨r⟩) ≤ 1 für binäre Linien r über Satz P und den C₁₂-Profilausschluss. OG sagt dazu: „trägt mit Vorbehalten“; die C₁₂-Fallbeweise sind dort nicht neu nachvollzogen.

**Präzisierung P2.** Im Binärzweig gibt es einen zweiten, kürzeren Weg ohne PD: Atlas S24 nach OG Punkt 10.
- Voraussetzungen: ℰ surjektiv, die reinen Rechten spannen X (D3 §5, „Der gesamte reine Rechtsspann ist bei π′ = 3, 4 gleich X“), K = ker ℰ.
- Aus rang F̄ = 24 ≤ dim V̄ = 25 − f(K) folgt f(K) ≤ 1.
- OG stellt diesen Schluss für den 60er-Quotienten dar. Hier wird er für K im Binärzweig von N3 gebraucht.
- Ich habe nicht nachgelesen, ob S24 an dieser Stelle alle Voraussetzungen erfüllt. Deshalb steht der Punkt in Teil 2 als vermutet. Für das Urteil genügt PD mit dem Vorbehalt aus OG.

**Urteil: trägt mit Präzisierung P2.** f₁ ≤ 1 geht genau einmal ein, an einer binären Linie, wie es PD verlangt.

### S4. (1,1,1): Annullator und Punktträger (E111 §5)

**Hergeleitet (Logik).**

**(a) Das Funktional f.**
- D^E ∩ ker Ψ = E₀ (dim 23). Konstantenkeile verschwinden auf D^E, der bewegliche Keil hat dort Rang 5, und dim D^E = 28 (Z3).
- ker Ψ hat Dimension 24 (Rang Ψ = 15 auf 39). Also gibt es f mit f(D^E) = 0 und f|ker Ψ ≠ 0.
- Dann ist ker (Ψ, f) = ker Ψ ∩ ker f von Dimension 23 und enthält E₀, ist also gleich E₀.
- Daraus folgt Rang 17 für (6) über die 17 Ω: 16 Ω plus Zusatz-Ω, mit Klasse b als eigener Koordinate.

**(b) Punktträger.**
- In den t = 0-Farben folgen aus P ∧ h_i(v_c) = Q_c ∧ h_i(v_c) = 0 die Gleichungen h_i(v_c) = 0.
- Der Koeffizientenvergleich gibt φ_j(v_c) = ε_{c,j} U_c.
- Also ist J(v_c) = (0,0,0, ε_c(U_c)), und U_c ⊗ J(v_c) ∈ B_c^E ⊂ D^E. Dort muss f null sein.
- v_c ≠ 0 ist erzwungen, weil der Keil s = P ∧ U_c nicht null ist.

**Was ist erschöpfend?** **Nachgerechnet (`zaehlung.py` Teil D, nur die Zählarithmetik):**
- **Bildformen.** Alle 64 Bildformen Z aus E111 §4, mit ihren Modellnummern.
- **Form auf A ⊗ Z.** Alle 4096 = 2¹² Formen.
- **Konstante Teile.** Alle 2110 = 1 + 63 + 651 + 1395 Teilräume der Dimension ≤ 3 von F₂⁶. Jeder ist durch seine reduzierte Zeilenstufenform einmal vertreten.
- **Ausgeschlossen** sind nur die f, die auf ker Ψ null sind. Das sind je Z genau 64 Formen: konstanter Teil null, und die Form verschwindet auf den reinen beweglichen Vektoren. Eine nichtnullige konstante Quadrik ist als Funktion auf F₂³ nicht null, weil die quadratfreien Monome als Funktionen linear unabhängig sind.
- **Summe.** 2110 · 4096 − 64 = 8 642 496 je Z; mal 64 ergibt 553 119 744.
- **Lauf mit Trägern zuerst.** Die beiden Träger sind zwei unabhängige lineare Bedingungen an den 12-Bit-Teil: 2110 · 1024 − 64 = 2 160 576 je Z; mal 64 ergibt 138 276 864.
- **Je Form, alle Kandidaten.** Alle Kandidatenpaare (v, w) in Z je Schlüssel. Alle inaktiven Ω mit f = 0 an allen drei Endpunkten, also p, q und p + q ausdrücklich, nicht nur eine Ebene. Die Budgets aus (3).

Die Tests sind Obermengen der wirklichen Belegungen, sie können nur ausschließen.

Den Sättigungsschluss habe ich eigens nachvollzogen: Kapazität 8 = tatsächliche Zahl 8 aktiver Ω, also tritt jeder erlaubte Schlüssel als einzelnes Produkt auf. Er bleibt richtig, wenn die Masken Obermengen sind. Eine Obermaske lässt mehr Kandidaten zu und schwächt den Test nur ab.

**Was ist Normalform? (hergeleitet)**
- **f modulo Konstantenkeilen.** Zwei Bilinearformen mit gleicher Diagonale unterscheiden sich um eine alternierende Form, also um eine Kombination der drei Keilkomponenten. Das ändert (5) nicht, weil Konstantenkeile auf D^E verschwinden. Es ändert die Träger nicht, weil deren Konstantenteil null ist. Den Rang von (6) ändert es nicht, weil die Konstantenkeile schon Zeilen von Ψ in (6) sind.
- **GL₃ auf den Konstanten.** Die Dreierfamilie der Quadriken wird durch eine Basis ihres Spanns ersetzt. Alle Tests sind invariant: Schlüssel und DS laufen über alle α; IN, IP und IC sind Spanne; `norm` wirkt blockweise.
- **Davor (E111 §§3–4):** GL(A) und Farbpermutation, Eiche auf den F_i.

**Nachgerechnet (Dots Lauf, Z1).**
- Mit Trägern am Ende: 553 119 744 → 46 828 928 → 4 344 448 → 1 604 096 → 893 952 → 601 600 → 16 384 → **0**.
- Mit Trägern zuerst, ohne Farbhüllenfilter: 138 276 864 → 16 199 040 → 2 123 776 → 919 936 → 587 392 → **0**.
- Je Bildform überleben ohne (7) 256 Funktionale den Rang-17-Test. Keines tötet beide Träger.

**Urteil: trägt.**

**Vorbehalt V3.** `hyper.cpp` habe ich gelesen, aber nicht unabhängig nachgebaut. Die Ausschlusszahlen sind also Dots Lauf, nicht mein Code. Der Code stimmt mit der Prosa überein:
- `forms` = RREF-Teilräume;
- `fm` = 12-Bit-Form;
- `movNonzero`-Ausschluss;
- Schlüsselmuster über alle (x, y);
- IN/IP/IC über alle α, δ mit f = 0 an allen Endpunkten;
- Normrang 17 einschließlich f-Bit und b-Bit;
- Trägertest über `required`/`goodcar`.

Ebenso nur gelesen und nachlaufen gelassen sind E111 §§1–4 (Schlüsselzahl, gemeinsames Fünferbild, Fünfer-Volltest mit Rest 64 Bildformen in vier Modellen).

### S5. (0,1,1): Relationsraum H1 und Hebung (HB §§1–5)

**Hergeleitet (H1).**
- Φ: F₂^κ ⊕ F₂^κ → J ist surjektiv, also dim ker Φ = 2κ − j.
- K₀ × 0, 0 × K₁ und diag K₂ liegen im Kern.
- **Direktheit.** Aus (a,0) + (0,b) + (c,c) = 0 folgt a = b = c ∈ K₀ ∩ K₁ ∩ K₂.
  - Für κ = 6, 7 ist K₀ = K₁ = 0.
  - Für κ = 8 ist jede Relation in K₀ bzw. K₁ an einem Punkt p bzw. q lokalisiert, weil die Punktgruppen jeder Farbe direkt sind.
  - Ein c ≠ 0 im Schnitt sitzt dann auf Ω mit derselben linken Matrix (p, q). Die Summe ihrer Produkte wäre null, gegen die Unabhängigkeit der Basisprodukte. Bei einem einzigen Element wäre das Produkt selbst null.
- **Dimension.** dim K_c = κ − r_c, weil β_c = w_c (übernommen aus N011 §1.1). Also hat die direkte Summe Dimension 3κ − D_in.
- **Gleichheit.** 3κ − D_in = 2κ − j genau dann, wenn D_in = κ + j. Die drei Zeilen erfüllen das: 17 = 6 + 11, 19 = 7 + 12, 20 = 8 + 12.

**Präzisierung P3.** Die allgemeine Ungleichung 3κ − D_in ≤ 2κ − j ist genau die Registeruntergrenze D_in ≥ κ₀ + j bei b = 0, die D3 benutzt. H1 ist also der Gleichheitsfall dieser Ungleichung. Das macht klar, warum H1 hier exakt ist. Es zeigt auch, wo H1 sonst greift: in allen Zeilen mit Gleichheit (Teil 2, Punkt 1).

**Hergeleitet (die übrigen Schritte).**
- **H2.** J / Z_in ≅ F₂^κ / (K₀ + K₁): Das Quotientieren identifiziert die beiden Kopien jedes e_i.
- **H3.** Zerlegung in λ, μ, ν nach den Labelnebenklassen. Für a₂ = 1 ist L = P, und der Paketgenerator wird abgezogen.
- **H5/H7.** Skalare Funktionale auf X/J bzw. J/Z_in.
- **H8.** Die bewegliche Parität im gespaltenen Bild.
- **Viererschnitt.**
  - Reine Pfade: U ⊗ v_u, V* ⊗ v_v, W* ⊗ v_w, p_v ⊗ X_v, p_w ⊗ X_w, (p_v + V*) ⊗ Z_v, (p_w + W*) ⊗ Z_w.
  - Defekte: (P ⊗ v_u, P ⊗ v_v, 0) und (Q ⊗ v_u, Q ⊗ v_w, 0).
  - Daraus folgt dim V ∩ (A ⊗ M)³ ≥ 8 > 7 = f₄.

Alle Zahlen sind in Z5 unabhängig nachgerechnet.

**Übernommen:**
- die Trägeridentitäten r₀ = z₀ = v_u, r₁ = v_v, z₁ = v_w aus N011 (7) und §6;
- die Lage der Doppelträger im inaktiven Teil;
- die Vollständigkeit der Quotientenaufzählung von N011 als Eingang.

**Urteil: trägt mit Präzisierung P3.**

### A. Astra §6, erster Absatz: |Ω| ≥ 14

**Hergeleitet.** Der Schluss lautet: Ist u(h) = 0 für alle h ∈ H, dann ist w(h) = 0 für alle h. Daraus folgt p(h) = b h auf Ω und ein Widerspruch zu Θ. Also gibt es ein h mit u(h) ≠ 0. Dessen Komponenten spannen mindestens zwei Dimensionen in ℒ. Im Einzelnen:

1. **u(h), w(h) ∈ S³ bilden Paare** im Sinn von §2, also w(h)_Y = b₀ u(h)_Y (Astra §3, übernommen: Brent, gemischte Summe, zweite Nebendiagonale). Ist u(h) = 0, so ist w(h)_Y = 0, also w(h) ∈ (S ∩ F^Ω)³ = U³.
2. **a · w = b · u in Charakteristik zwei.** Mit u = a × p + (a × b) h ist b · u = b · (a × p), weil b · (a × b) = 0. Außerdem ist a · (b × p) = b · (a × p) in Charakteristik zwei. Also ist a · w(h) = 0.
3. **w = 0 nach dem Annullatorverbot.** Bei u ≤ 1 ist U = ⟨c⟩ oder 0, also w = c ⊗ v mit v ∈ F³ und a · w = (v · a) c. Das Annullatorverbot sagt: Kein Nichtnullvektor in S wird von einer nichttrivialen Linearform D(a) annulliert (Astra §4, erster Absatz; es hängt nur an k = 11, nicht an u = 2). Also ist v = 0 oder c = 0, das heißt w = 0.
4. **p(h) = b h auf Ω.** Aus u = a × (p + b h) = 0 und w = b × (p + b h) = 0 folgt: p + b h ist parallel zu a und zu b. Auf Ω sind a und b unabhängig, also gilt p(h) = b h dort.
5. **Widerspruch zu Θ.** Bei k = 11 hat J = HP₁ genau eine lineare Relation R. Wendet man π darauf an, folgt b · R = 0 auf Ω; auf Y gilt das ohnehin. Das widerspricht der Injektivität von Θ auf T (Astra §3, letzter Absatz, übertragen; Astra §1 übernommen).
6. **Komponentenrang ≥ 2.** Also gibt es h mit u(h) ≠ 0 und a · u(h) = 0. Hätte u(h) Komponentenrang eins, also u = c′ ⊗ v mit c′ ∈ S, so gäbe dasselbe Verbot u = 0. Also hat u(h) Komponentenrang mindestens zwei.
7. **Ergebnis.** Die Komponenten liegen in der ersten Projektion ℒ des Paarraums, mit dim ℒ = d_Ω + q_Ω ≤ 2 (Astra §2). Also d_Ω = q_Ω = 1 und |Ω| = ρ + u + d_Ω + q_Ω = 12 + u + 2 ≥ 14. Bei u = 2 folgt |Ω| ≥ 14 direkt aus derselben Formel.

**Eingänge.**
- **Astra §1, übernommen:** Brent; K35a; S = JP₁ = ker Γ mit dim S = 2m − 1 = 21; dim C = 34; dim H = 4; q_Ω ≤ 1; Θ injektiv auf T.
- **Astra §2:**
  - |Ω|-Formel und dim ℒ = d_Ω + q_Ω: hergeleitet, nachvollzogen;
  - Budgettabelle mit E₁₁ ⇒ (k, L) = (11, 21): nachgerechnet bei Astra, von mir übernommen.
- **Astra §3:** Definition der Fehlertripel, Paareigenschaft, Schluss über π und Θ.
- **Astra §4, erster Absatz:** Annullatorverbot aus den formalen Kernen (24 − 21 = 3, 40 − 34 = 6) und DQ = BR ⇒ Q ∈ (R).

**Nicht gebraucht:**
- ℓ₀ = 0. Astra §3 benutzt ℓ₀ = 0, um beide Tripel in U³ zu legen. §6 braucht nur w(h) ∈ U³ bei u(h) = 0, und das folgt aus der Paareigenschaft.
- Der Rest von §6 (Dimension eins des Tripelraums, Momentspalten).

Das deckt sich mit OG Punkt 9.

**Urteil: trägt.** Den Schritt habe ich nur hergeleitet. Er hängt an keiner Zahl, die ein Programm liefert, außer an der Budgettabelle von Astra §2 (übernommen).

### Gesamturteil

**π′ = 3 ohne (0,0,1): trägt unter den übernommenen Eingängen.** Die Kette:

1. **Eingangsregister.** 111 Zeilen, 388 925 Signaturen je Tupel. Nachgerechnet; die Regeln von D3 §§5–6 sind übernommen (V1).
2. **N3.**
   - Binärzweig über S1 (k_H = 12, K Gerade), f₁ ≤ 1 an K (S3) und den Viererschnitt §5.1 (S2).
   - Nichtbinärzweig über Träger, Stift und gemeinsames Fünferbild; nur nachlaufen gelassen (V2).
   - Abgang 66 Zeilen bei u = 0 und 5 Zeilen bei u = 1 (Z4).
3. **(1,1,1).** E111 §§1–4 bis 64 Bildformen; nur nachlaufen gelassen (V2/V3). Dann Annullator und Punktträger (S4), Rest 0.
4. **(0,1,1).** N011 66 → 3 (Z4, V2), dann HB (S5, Z5), Rest 0.

Dazu kommt, außerhalb der Dateien dieses Auftrags, der Eingang Astra §6, erster Absatz, für PV §4. Er trägt (A).

Keine Korrektur ist nötig. Die Präzisierungen P1 bis P3 ändern kein Ergebnis.

**Offen nach dem Zeitrahmen:**
- ein unabhängiger Nachbau von `hyper.cpp` (V3);
- ein Nachbau der Filter von N3 §§5–8 und N011 §§2–5 (V2);
- eine Gegenlesung von D3 §§5–6 (V1). Sie gehört nicht zum Auftrag, trägt aber das Eingangsregister.

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet: H1 gilt in jeder Registerzeile mit D_in = κ₀ + j.**
   - Das sind 78 der 111 Zeilen.
   - Voraussetzung ist β_c = w_c in den Modellen. Dann ist der rechte Quotient J/Z_in allein durch die inaktive Auswahl bestimmt, wie in H2.
   - Das könnte die Hebung von HB zu einem allgemeinen Werkzeug machen, etwa für die Zeilen des Zweigs (0,0,1) oder für π′ = 4. Nicht ausgeführt.
2. **Vermutet: Im Binärzweig von N3 ersetzt Atlas S24 die Punktdirektheit PD an der Kerngeraden K.**
   - Liegen die Voraussetzungen von S24 dort vor, folgt f(K) ≤ 1 ohne Satz P und ohne C₁₂-Fallbeweise. Das sind: ℰ surjektiv, die reinen Rechten spannen X, Ausrichtung erhalten.
   - Dann hinge π′ = 3 ohne (0,0,1) nicht mehr an PD.
   - Nicht nachgelesen, ob die Voraussetzungen dort erfüllt sind.
3. **Vermutet: Für (0,1,1) entscheidet schon das Paar zweier Annullator-Funktionale.**
   - N011 §2.1 zeigt: Ein einzelnes f reicht nicht, weil dim ker Ψ = 25 ist und der Raum der Einschränkungen zweidimensional.
   - Ein gemeinsames Paar (f, g) mit beiden Punktträgern in ker f ∩ ker g könnte den Zielrang 16 in den 60 Bildformen von N011 §2 so stark beschränken, dass die 63 Zeilen und die drei Hebezeilen in einem Lauf fallen.
   - Normalformen: Teilräume eines Paars Quadrikfamilien, 2¹² × 2¹² Formenpaare je Z vor dem Trägerfilter. Das wäre wohl ohne weitere Eichung zu groß, mit dem Trägerfilter zuerst aber womöglich machbar.
   - Nicht gerechnet.

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Ordner `opus-gegenlesung-13-3-pi-drei/`.**

| Datei | Inhalt | Dauer |
|---|---|---:|
| `dot-laeufe.sh` | ruft Dots vier `run.sh` unverändert auf | 282 s gesamt |
| `lauf-*.txt` | Protokolle dieser Läufe | |
| `zaehlung.py` → `zaehlung.txt` | Teile A, A2, B, C, D (Register, Zeilenzahlen, Σ dim D_c, Formzählung) | 3,5 s |
| `hebung_nachbau.py` → `hebung_nachbau.txt` | H1, H5, H7, H8, Lokalisierung, Viererschnitt | 6 s |
| `run.sh` | erzeugt `zaehlung.txt` und `hebung_nachbau.txt` neu; Ausgaben bytegleich wiederholt | 9,5 s |

Mein Code nutzt nur die Python-Standardbibliothek. Er liest nur Datendateien aus Dots Ordnern und importiert keinen Code von dort.

**Gelesen:**
- `CLAUDE.md`, der Auftrag, das Ende von `LOG.md`;
- D3 vollständig, GK vollständig, N3 vollständig, E111 vollständig, N011 vollständig, HB vollständig;
- OG vollständig;
- Astra §§1–6.

PD selbst habe ich nicht gelesen. Für PD stütze ich mich auf OG.

**Code gelesen:**
- HB `check.py`;
- N3 `budget.py` und Teile von `normal.py`;
- E111 `prepare.py` (Anfang) und `hyper.cpp`.

**Offenlegung.**
- Mir wurde nichts aus `pruefvermerke/` oder dem Projektgedächtnis eingeblendet.
- Der Kontext dieser Sitzung wurde einmal zusammengefasst. Die Befunde oben habe ich danach an den Dateien und Ausgaben nachgelesen.

**Verbrauch.**
- Etwa drei Stunden.
- Längster Rechenblock: 143 s.
- Keine Subagenten.
- Keine Fremdmodell-Anfragen.
