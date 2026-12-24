Außerhalb der Stufen, ungeprüft, kein Status.

# Sechzehner-Satz, straffer punktdirekter Fall: die Relationspaare bei m = 14 und 15

**Auftragsnummer:** `opus-sechzehner-keimpaare` (`erkundung/moonshots/auftrag-opus-sechzehner-keimpaare.md`). **Autor:** Claude Code, eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 24.12.2026. **Lesestand:** `main` bei `b6a7b44b102a1ab1170b045083d0e3a7be65e033`. Grundlage ist `erkundung/moonshots/claude/fable-sechzehner-satz.md` (im Folgenden „Fable“, nicht gegengelesen) mit seinem Ordner.

## Tafel

**Satz G gilt auch für m = 14 und m = 15:** Unter Fables Voraussetzungen gibt es kein straffes, punktdirektes binäres Verfahren der Länge 5m − 1 für m ≤ 15. Die Abbruchregel greift nicht. Belegarten: *hergeleitet* (eigene Herleitung hier), *nachgerechnet* (Programm im Ordner `opus-sechzehner-keimpaare/`), *übernommen (Fundstelle)*, *vermutet*. Nichts ist gegengelesen, kein Lean.

| Nr. | Ergebnis | Belegart | Geltung |
|---|---|---|---|
| 1 | **Typenliste.** Mit (G), (L), mindestens zehn Gruppen, max(9, γ − 1) ≤ \|F\| ≤ 14 gibt es genau 823 Typen (762 321 Rahmenmengen): 1 mit zehn Gruppen (der Keim), 4 mit elf, keinen mit zwölf, 4 mit dreizehn, 80 mit vierzehn, 734 mit fünfzehn. Die Typen mit zehn und elf Gruppen sind zeichengleich die aus Fables `atome.py`. Bei allen 823 ist der Gruppenrang γ − 1. | nachgerechnet (`typen.py`; unabhängig `gegen.c` mit anderer Suche) | rein kombinatorisch, Fano-Ebene |
| 2 | **Ordnung.** Ordnet man die drei Relationen nach ihrer Rahmenzahl, so hat die kleinste höchstens 10 Rahmen, die mittlere höchstens 11, die größte höchstens 14. Gruppenzahlen über 15 kommen nicht vor; Fables Schätzung „zwölf bis vierzehn Gruppen“ muss um fünfzehn ergänzt werden. | hergeleitet (§1.3); ohne die Ordnung nachgerechnet (`gegen.c E`) | straff, punktdirekt, k = 1, m ≤ 15 |
| 3 | **Paare.** Mit höchstens 16 verschmolzenen Stellen (m ≤ 15) kommen nur 12 Typentripel vor. Elf davon enthalten zwei oder drei Keime. Genau eines hat höchstens einen Keim: Keim + 11.10.2 + 14.13.46, sechs geordnete Lagen, Gruppenrang 18. Alle anderen Typenpaare mit höchstens einem Keim lassen keine Lage mit höchstens 16 Stellen zu. | nachgerechnet (`paare.py`, `gegen.c`) | wie 2 |
| 4 | **Gruppenrang.** Jede Lage hat Gruppenrang mindestens 17. Rang 17 haben 351 geordnete Lagen (drei Keime, oder zwei Keime und 13.12.4), alle mit mindestens zwei Keimen. In allen 351 sind die Klassen im universellen rechten Raum abhängig modulo der Endpunkttensoren; zu jeder gibt es ein Zertifikat mit 3, 12, 13 oder 14 Stellen. | nachgerechnet | wie 2 |
| 5 | **Bilanz D schließt.** m = 14 braucht ρ ≤ 16: keine Lage. m = 15 braucht ρ ≤ 17: nur die 351 Lagen aus 4, die am universellen Test scheitern. Für m ≤ 13 folgt dasselbe aus derselben Rechnung, ohne Fables Satz F. | hergeleitet aus 1–4 und den übernommenen Teilen (§1) | wie 2; Eingänge wie bei Fable |
| 6 | **Robustheit.** Lässt man in der Typenliste die Schranke \|F\| ≥ γ − 1 fallen (nur \|F\| ≥ 9, bis 18 Gruppen), bleibt 5 richtig: kleinster Gruppenrang 17, Rang 17 nur mit zwei oder drei Keimen, alle 375 Lagen mit Rang 17 scheitern am universellen Test. | nachgerechnet (`gegen.c relaxed`) | wie 2 |
| 7 | **Positivkontrolle.** Die vier bekannten binären Sparblöcke (zwei 79er, 84er, 89er) bestehen alle Tests: Gruppenrang 18, 18, 18, 19; die wirklichen rechten Werte erfüllen die Gleichungen; Klassen unabhängig im universellen und im echten Raum. Die 79er liegen mit 17 Stellen und Rang 18 genau auf der Bilanzgrenze 2\|Ω\| − ρ = m. | nachgerechnet (`kontrolle.py`) | die vier Verfahren |
| 8 | **Gegenproben.** Zehn absichtlich verfälschte Läufe (sechs Filterstufen, zwei davon auch an der Positivkontrolle) werden alle vom Referenzvergleich erkannt. Sechs davon melden trotz Fehler weiter „no configuration for m = 14 and m = 15“ oder „all checks passed“. | nachgerechnet (`run.sh`) | die Programme dieses Ordners |

**Benutzte Eingänge (wie bei Fable, Auftrag „Eingänge“).** Ränge bis zur Breite 9, Lemma F, DIM, jeweils nur über Fables Teilsätze. Über E geht wie bei Fable auch R₂(j) ≥ 5j − 1 für j ≤ 15 ein (B-040, B-043; Fable, „Benutzte Eingänge“), nämlich als κ ≤ 1 in (S). Übernommen aus Fable: Aussage C (b ≥ 2k + 2l − e_tot), die Bilanz D (§4), die Bedingungen (G), (L) und die Verschmelzung von Zwillingen (§5.1), Aussage E (§5.2: jede Relation hat mindestens zehn Gruppen und |T\*| ≥ γ − 1 Rahmen), die Griesmer-Folgerung b = 2, l = 0 (§6) und (T2) in der Fassung „die Klassen der Ω-Stellen sind modulo V₀ unabhängig“ (Fable §3.1, übernommen dort aus `a10-a12/fable-beweisarchitektur.md`). **Nicht benutzt:** R₂(m) = 5m für m ≥ 10, die Fallanalysen dahinter, der Kapazitätstest aus `char2-allgemein/chatgpt-typ-3000.md`, Fables Satz F.

---

**Schreibweise.** Wie bei Fable. Ein **Rahmen** ist ein geordnetes Tripel (P₁, P₂, P₃) von Punkten einer Fano-Geraden, P_c der linke Wert in Farbe c; es gibt 42. Ein **Typ** ist eine Rahmenmenge F, γ(F) ihre Gruppenzahl (Paare (Punkt, Farbe)). Typnamen haben die Form γ.\|F\|.i (Reihenfolge in `typen.py`); 10.9.1 ist der Keim. G = GL₃(F₂) × S₃ (Kollineationen und Farbvertauschungen, Ordnung 1008).

## 1. Die Reduktion

### 1.1 Was übernommen ist

Voraussetzung: binäres Verfahren für ⟨3,2,m⟩ der Länge r = 5m − 1, straff (|Ω| = m + 1), punktdirekt (e_tot = 0), m ≤ 15.

- **Übernommen (Fable, Aussage C):** b = dim Λ ≥ 2 + 2l.
- **Übernommen (Fable, Aussage E, §5):** Jede von null verschiedene Relation T hat nach Verschmelzen der Zwillinge einen Typ T\* mit (G), (L), mindestens zehn Gruppen und |T\*| ≥ γ − 1 Rahmen. Zehn Gruppen hat nur der Keim. Insbesondere |T| ≥ |T\*| ≥ 9.
- **Übernommen (Fable, §6):** Wegen |Ω| ≤ 16 und Griesmer (9 + 5 + 3 = 17) ist b = 2 und l = 0. Die drei Relationen T₁, T₂, T₃ = T₁ + T₂ sind minimal.
- **Übernommen (Fable, §4, Aussage D):** ρ(Λ) ≤ m + 2k + l = m + 2. **Hergeleitet (nachvollzogen):** X wird von den 2|Ω| = 2m + 2 Werten ρ₁(t), ρ₂(t) erzeugt, und diese erfüllen ρ(Λ) unabhängige Gleichungen; also m ≤ 2m + 2 − ρ(Λ).

### 1.2 Verschmolzene Lagen

**Hergeleitet.** Jede Stelle des Trägers liegt in genau zwei der drei Relationen. Eine **verschmolzene Stelle** ist ein Paar (Rahmen, Muster) mit Muster A (in T₁ und T₃), B (in T₂ und T₃) oder C (in T₁ und T₂); ihre rechten Werte sind die Summen über die Stellen mit diesem Rahmen und Muster. Ein Rahmen nur in T₁ trägt Muster A, einer nur in T₂ Muster B, ein gemeinsamer eine der Mustermengen {C}, {A,B}, {A,C}, {B,C}, {A,B,C}. Dann gilt:

1. **M ≤ |Ω| = m + 1** für die Zahl M der verschmolzenen Stellen.
2. Alle Gruppengleichungen hängen nur von den verschmolzenen Werten ab, und das Zurückziehen auf die ursprünglichen Stellen ist injektiv. **Der Gruppenrang ist in beiden Variablensätzen derselbe.**
3. **Minimale Relationen haben Gruppenrang γ − 1.** Eine weitere Abhängigkeit unter den Gruppengleichungen von T wählt Gruppen so aus, dass jede Stelle in allen drei Farben ausgewählt ist oder in keiner. Die ausgewählten Stellen bilden dann eine echte Teilrelation von T. Das schließt Minimalität aus. Nachgerechnet wird es nur als Kontrolle: Alle 823 Typen haben Gruppenrang γ − 1.
4. Bezeichnet M_i die Zahl der verschmolzenen Stellen in T_i, so ist M₁ + M₂ + M₃ = 2M ≤ 32 und |T_i\*| ≤ M_i.

### 1.3 Ordnung der drei Relationen

**Hergeleitet.** Nummeriere so, dass |T₁\*| ≤ |T₂\*| ≤ |T₃\*|. Aus 1.2 (4) und |T_i\*| ≥ 9 folgt 3|T₁\*| ≤ 32, also **|T₁\*| ≤ 10**; 2|T₂\*| ≤ 32 − 9, also **|T₂\*| ≤ 11**; |T₃\*| ≤ 32 − 18 = **14**. Mit |T\*| ≥ γ − 1 ist dann **γ ≤ 15** für alle drei. Fables Schätzung (Typen mit „zwölf bis vierzehn Gruppen“, Rahmenmengen bis 20) ist damit zu ersetzen: Es braucht auch fünfzehn Gruppen (734 Typen mit 14 Rahmen), dafür vereinigen T₁ und T₂ höchstens 16 Rahmen.

Die Suche läuft deshalb so: T₁\* über die drei Typvertreter mit höchstens 10 Rahmen, T₂\* über alle zulässigen Rahmenmengen mit \|T₁\*\| ≤ \|T₂\*\| ≤ 11, die Muster über die gemeinsamen Rahmen; T₃\* muss zulässig sein mit \|T₃\*\| ≥ \|T₂\*\|, und M ≤ 16. Dass die Ordnung nichts verliert, prüft `gegen.c E` ohne sie (§5.1).

### 1.4 Der universelle Test

**Hergeleitet (wie Fable §6).** Der universelle rechte Raum einer Lage ist F₂^{2M} modulo der Gruppengleichungen. Der wirkliche rechte Raum X ist ein Bild davon: Die wirklichen Werte erfüllen die Gleichungen. Die **Klasse** einer verschmolzenen Stelle ist ℓ₁ ⊗ ρ₂, ihre **Endpunkttensoren** sind ℓ_c ⊗ ρ_c. Die Endpunkttensoren liegen in V₀. Nach (T2) sind die Klassen der Ω-Stellen modulo V₀ linear unabhängig, also auch jede nichtleere Summe von Klassen verschmolzener Stellen. Liegt im universellen Raum eine nichtleere Klassensumme im Spann der Endpunkttensoren, so liegt ihr Bild in X in V₀. Das widerspricht (T2). Ein **Zertifikat** ist eine solche Menge verschmolzener Stellen. Die Injektivität aller R ist mitgeprüft; sie folgt hier schon aus der Unabhängigkeit der Klassen (ist ρ_c(τ) = 0, so liegt ℓ₁ ⊗ ρ₂(τ) im Spann der Endpunkttensoren von τ).

### 1.5 Warum Abzählen nicht reicht

**Hergeleitet.** Ein Block (P, c) der Lage liegt in genau zwei Relationen (eine Mustersorte, eine unabhängige Gleichung) oder in allen dreien (mehrere Mustersorten, zwei Gleichungen). Mit n₂, n₃ Blöcken dieser Arten ist Σγ_i = 2n₂ + 3n₃. Innerhalb einer Farbe sind die Gleichungen unabhängig, über alle Farben gibt es mindestens die zwei Abhängigkeiten „Summe aller Gleichungen von T₁“ und „von T₂“. Also

  ρ(Λ) = (γ₁ + γ₂ + γ₃ + n₃)/2 − 2 − δ mit δ ≥ 0.

Mit γ_i ≥ 10 gibt das nur ρ ≥ 13 − δ (Fables Zahl 13). Die Programme rechnen den Rang deshalb exakt und nicht mit dieser Formel.

## 2. Die Typen

**Nachgerechnet** (`typen.py`). Die Suche läuft über die Punktmengen S₁, S₂, S₃ der drei Farben (S₁ ein Vertreter je GL₃-Bahn, S₂ und S₃ beliebig) und wählt die Rahmen durch Rückverfolgen über die Gruppen. Die Bahnen unter G werden durch Ausfüllen der 1008 Bilder gezählt.

| Gruppen | Rahmen | Typen | Rahmenmengen |
|---:|---:|---:|---:|
| 10 | 9 | 1 (Keim) | 168 |
| 11 | 10 | 2 | 756 |
| 11 | 11 | 1 | 252 |
| 11 | 12 | 1 | 21 |
| 13 | 12 | 4 | 3 276 |
| 14 | 13 | 67 | 56 448 |
| 14 | 14 | 13 | 9 576 |
| 15 | 14 | 734 | 691 824 |
| zusammen | | 823 | 762 321 |

- **Nachgerechnet:** Die fünf Typen mit zehn und elf Gruppen stimmen zeichengleich mit Fables Liste überein (`typen.py` liest dazu `fable-sechzehner-satz/referenz.txt`). Bis 14 Rahmen gibt es keinen Typ mit zwölf Gruppen (und mindestens elf Rahmen) und keinen mit dreizehn Gruppen und mehr als zwölf Rahmen.
- **Nachgerechnet:** 544 der 823 Typen scheitern schon für sich am universellen Test (zum Beispiel 13.12.4: Klassen 11 von 12). Die Suche benutzt das nicht; es wäre ein zusätzlicher, zulässiger Filter.
- **Nachgerechnet** (`gegen.c`, unabhängig): Eine Tiefensuche über die 42 Rahmen (Rahmen einzeln aufnehmen oder weglassen, eine Gruppe nach ihrem letzten Rahmen prüfen) findet dieselben 762 321 Rahmenmengen mit derselben Verteilung in etwa einer Sekunde.

## 3. Die Paare

**Nachgerechnet** (`paare.py`). Drei Vertreter für T₁\* (10.9.1, 11.10.1, 11.10.2), 1 176 Rahmenmengen für T₂\*, 631 Paare mit höchstens 16 Rahmen zusammen, 2 358 Lagen mit zulässigem T₃ und M ≤ 16.

| Gruppenrang | M = 15 | M = 16 |
|---:|---:|---:|
| 17 | 162 | 189 |
| 18 | – | 2 007 |

Kleinere Gruppenränge und kleinere M kommen nicht vor. Nach Typentripeln:

| Typentripel | Lagen (geordnet) | Gruppenrang | M |
|---|---:|---:|---|
| Keim + Keim + Keim | 324 | 17 | 15–16 |
| Keim + Keim + 11.10.1 | 486 | 18 | 16 |
| Keim + Keim + 11.10.2 | 1 458 | 18 | 16 |
| Keim + Keim + 13.12.4 | 27 | 17 | 16 |
| Keim + Keim + 15.14.104 / 105 / 140 / 495 / 539 / 552 / 722 | 6 / 12 / 6 / 12 / 12 / 3 / 6 | 18 | 16 |
| **Keim + 11.10.2 + 14.13.46** | **6** | **18** | 16 |

**Hergeleitet (Lesart für den Auftrag).** „Typenpaare mit höchstens einem Keim“ heißt hier: Lagen, in denen höchstens eine der drei Relationen ein Keim ist. Davon gibt es mit M ≤ 16 nur die sechs Lagen der letzten Zeile, alle mit Gruppenrang 18. Ein Beispiel (Rahmen als Ziffern P₁P₂P₃, dahinter das Muster):

  145A 154A 167A 257A 264A 365A 213B 312B 617B 642B 653B 743B 752B 246C 347C 356C.

Für jedes andere Typenpaar mit höchstens einem Keim ist die Menge der Lagen mit M ≤ 16 leer. Das Zertifikat ist die vollständige Aufzählung. Sie ist klein, weil die Stellenzahl knapp ist: Mit höchstens einem Keim ist 2M ≥ 9 + 10 + 10, also M ∈ {15, 16}. Dann bleiben für die Muster außerhalb von {C} höchstens 16 − |T₁\* ∪ T₂\*| Rahmen.

## 4. Rang 17: nur mit zwei Keimen, und dort scheitert der universelle Raum

**Nachgerechnet** (`paare.py`).

| Typentripel | M | universelles m | Klassen unabhängig | Lagen |
|---|---:|---:|---|---:|
| Keim + Keim + Keim | 15 | 13 | nein | 162 |
| Keim + Keim + Keim | 16 | 15 | nein | 162 |
| Keim + Keim + 13.12.4 | 16 | 15 | nein | 27 |

Zertifikate nach Größe: 324 mit drei Stellen, 12 mit zwölf, 12 mit dreizehn, 3 mit vierzehn. Jedes Zertifikat prüft das Programm noch einmal getrennt: Die Klassensumme der gewählten Stellen erhöht den Rang des Endpunktspanns nicht. Beispiel (drei Keime, 15 Stellen):

  Lage 145A 246A 347A 176B 275B 374B 154A 154B 167C 257A 257B 264C 356A 356B 365C, Zertifikat 145A 275B 365C.

**Hergeleitet (Schluss, Aussage 5 der Tafel).**
- m ≤ 14: Es ist M ≤ 15 und ρ ≤ 16 nötig. Jede Lage hat ρ ≥ 17. Kein Verfahren.
- m = 15: Es ist M ≤ 16 und ρ ≤ 17 nötig. Das lassen nur die 351 Lagen der Tabelle zu, und jede hat ein Zertifikat. Kein Verfahren.
- Lagen mit höchstens einem Keim haben ρ ≥ 18 > 17. Für sie schließt die Bilanz D allein, ohne universellen Test.
- Fables Satz F (zwei Keime: ρ = 18 und mindestens 17 Stellen) wird nicht gebraucht: Für M ≤ 16 erledigen die Bilanz (ρ = 18) und der universelle Test (ρ = 17) die Lagen mit zwei Keimen ebenso.

Damit gilt **Satz G′: Unter Fables Voraussetzungen und Eingängen gibt es kein straffes, punktdirektes binäres Verfahren der Länge 5m − 1 für m ≤ 15.** Belegart: hergeleitet aus §1 (teils übernommen) und den Aufzählungen §§2–4 (nachgerechnet).

## 5. Gegenrechnung, Robustheit, Positivkontrolle

### 5.1 Ohne die Ordnung (`gegen.c E`)

**Nachgerechnet.** Ein C-Programm mit eigener Rahmenaufzählung (Tiefensuche, §2), eigener Bahnberechnung, eigener Mustersuche (rekursiv über alle fünf Mustermengen, nur mit den Schranken M ≤ 16 und |T₃\*| ≥ 9) und eigener Elimination über F₂ (Gruppenrang in 64 Bit, Tensoren in 128 Bit). T₁\* läuft über **alle 823 Typvertreter**, T₂\* über alle 762 321 Rahmenmengen, ohne Ordnung.
- 270 901 Paare, 5 240 Lagen: Rang 17 bei M = 15 (162) und M = 16 (234), Rang 18 bei M = 16 (4 844).
- Dieselben 12 Typentripel mit denselben Namen und Rängen.
- Die Teilmenge mit der Ordnung aus §1.3 gibt genau die Zahlen von `paare.py` (162, 189, 2 007).
- Alle 396 Lagen mit Rang 17 scheitern am universellen Test.

Die Ordnung verliert also nichts. Das Programm braucht etwa vier Sekunden.

### 5.2 Ohne |T\*| ≥ γ − 1 (`gegen.c relaxed`)

**Nachgerechnet.** Typen nur mit (G), (L), 10 ≤ γ ≤ 18 und 9 ≤ |F| ≤ 14. γ ≤ 18 ist zulässig, weil ρ(T_i) = γ_i − 1 ≤ ρ(Λ) ≤ 17 (1.2 (3), hergeleitet). Die Ordnung aus §1.3 bleibt gültig, weil sie nur |T_i\*| ≥ 9 braucht. Ergebnis: 70 Vertreter für T₁\*, 250 488 Rahmenmengen bis 11 Rahmen, 1 382 033 Lagen, 516 Typentripel. Der kleinste Gruppenrang ist 17. Rang 17 haben 180 Lagen mit M = 15 und 195 mit M = 16, alle mit zwei oder drei Keimen. Alle 375 scheitern am universellen Test. Ohne Keim ist der kleinste Rang 18, mit einem Keim ebenfalls 18. Von Aussage E wird also für m ≤ 15 nur „mindestens zehn Gruppen und mindestens neun Rahmen“ gebraucht.

**Nachgerechnet (Abgleich mit Fable §6, `abgleich_fable.py`).** Das Programm lässt Fables Aufzählung aus `keimpaare.py` noch einmal laufen (T₁ der Keim, T₂ eines seiner 168 Bilder, T₃ mit (G), (L) und mindestens zehn Gruppen, ohne Schranke an seine Rahmen) und behält die Lagen mit M ≤ 16 und Rang höchstens 17. Das sind 180 Lagen mit M = 15 und 195 mit M = 16, also dieselben Zahlen wie in 5.2 und wie in Fables `referenz.txt`. Davon sind 162 + 162 drei Keime und 27 Keim + Keim + 13.12.4, also die Lagen aus §4. Die übrigen 18 + 6 haben ein T₃ mit 11 Rahmen und 13 Gruppen, das E wegen |T\*| ≥ γ − 1 ausschließt. Fable hat diese Lagen am universellen Test scheitern lassen, `gegen.c relaxed` ebenso.

### 5.3 Positivkontrolle an den wirklichen Sparblöcken (`kontrolle.py`)

**Nachgerechnet.** Ein Test, der echte Lagen verwirft, wäre falsch, und ein Ausschluss ohne zulässigen Testfall sagt wenig. Deshalb laufen dieselben Funktionen (`equations`, `rank`, `universal` aus `paare.py` und `fano.py`) an den vier binären Verfahren aus `steigung-fuenf/pappus/`:

| Verfahren | \|Ω\| | Typen der drei Relationen | M | ρ | 2\|Ω\| − ρ | Klassen unabhängig (universell / echt) |
|---|---:|---|---:|---:|---:|---|
| 79er | 17 | Keim, Keim, 11.11.1 | 17 | 18 | 16 = m | ja / ja |
| 79er (codex) | 17 | Keim (9 Stellen), Keim (12 Stellen), 14.13.55 | 17 | 18 | 16 = m | ja / ja |
| 84er | 18 | Keim, Keim, Keim (18 Stellen) | 18 | 18 | 18 > m | ja / ja |
| 89er | 19 | Keim, 11.10.1, 11.12.1 | 19 | 19 | 19 > m | ja / ja |

Alle Verfahren sind nach Brent geprüft, straff und punktdirekt und haben b = 2. Die wirklichen rechten Werte erfüllen jede Gruppengleichung. Alle Typen stehen in der Liste aus §2. **Hergeleitet:** Die 79er sind die Grenzfälle, an denen die Rechnung für m = 16 nicht mehr schließen kann: 17 Stellen, Rang 18, Bilanz mit Gleichheit.

## 6. Gegenproben

**Nachgerechnet** (`run.sh`, zweiter Teil). Jede Verfälschung wird über `--mutation=NAME` eingeschaltet. Der Lauf wird mit dem passenden Abschnitt von `referenz.txt` verglichen und muss abweichen. `run.sh` endet mit Rückgabecode 1, wenn eine Verfälschung unerkannt bleibt.

| Verfälschung | Programm | letzte Zeile des verfälschten Laufs | Referenzvergleich |
|---|---|---|---|
| (G) verlangt drei statt zwei Rahmen je Gruppe | `typen.py` | CHECK FAILED | erkannt (Zeile 1) |
| (L) verlangt sieben statt sechs Geraden | `typen.py` | CHECK FAILED | erkannt (Zeile 1) |
| (G) mit drei Rahmen | `paare.py` | **no configuration for m = 14 and m = 15** | erkannt (Zeile 1) |
| (L) mit sieben Geraden | `paare.py` | **no configuration for m = 14 and m = 15** | erkannt (Zeile 1) |
| Mustermenge {A,B,C} fehlt | `paare.py` | **no configuration for m = 14 and m = 15** | erkannt (Zeile 4) |
| Gleichungen der dritten Farbe fehlen (Rang zu klein) | `paare.py` | SOME CONFIGURATION SURVIVES | erkannt (Zeile 5) |
| Bilanz um eins verschärft (ρ ≤ m + 1) | `paare.py` | **no configuration for m = 14 and m = 15** | erkannt (Zeile 24) |
| Klasse ℓ₁ ⊗ ρ₁ statt ℓ₁ ⊗ ρ₂ (ein Endpunkt, also stets abhängig) | `paare.py` | **no configuration for m = 14 and m = 15** | erkannt (Zeile 28) |
| Gleichungen der dritten Farbe fehlen | `kontrolle.py` | **all checks passed** | erkannt (Zeile 3) |
| Klasse ℓ₁ ⊗ ρ₁ | `kontrolle.py` | CHECK FAILED | erkannt (Zeile 4) |

**Hergeleitet (Lesart).** Die fett gesetzten Läufe melden trotz Fehler weiter den Ausschluss. (G) und (L) verschärft leeren die Typenliste, und der Ausschluss wird dadurch leer. Die falsche Klasse erklärt jede Lage für abhängig. Ein Prüfen nur der Schlusszeile hätte diese Fehler nicht bemerkt; der Vergleich mit der ganzen Referenz bemerkt sie. Die falsche Klasse fällt zusätzlich an der Positivkontrolle auf, weil sie dort echte Verfahren verwirft. Vorbild ist `char2-allgemein/chatgpt-f2-jordan-pilot.md` §3.3.

## 7. Was das ersetzt, was offen bleibt

- **Hergeleitet:** Im straffen, punktdirekten Fall mit k = 1 sind m = 14 und 15 jetzt ohne die Werte R₂(m) = 5m für m ≥ 10 ausgeschlossen. Nach Fables §9 (übernommen, nicht geprüft) entspricht das dem punktdirekten Teil des Zweirelationenfalls in 14.1, 14.2, 15.1 und 15.2.
- **Nicht abgedeckt:** e_tot ≥ 1 (Fable §8.2, dort liegt der offene Einrelationenrest von 15.1), nicht straffe Verfahren (Fable §8.3), k ≥ 2 (Fable §8.4). Die Vermutungen (V-ρ) und (V-h) bleiben vermutet.
- **Vermutet:** Für m = 16 schließt dieselbe Rechnung nicht: Die 79er bestehen alle Tests (§5.3). Eine Ausdehnung auf m = 16 müsste die Lagen mit M = 17 und ρ = 18 genau beschreiben und zeigen, dass nur die bekannten vorkommen. Das habe ich nicht versucht.
- **Lean-Tauglichkeit (Einschätzung, nicht erprobt).** Die endlichen Teile sind klein: 823 Typen (als Liste mit Bahnzeugen), 631 geordnete Paare, 2 358 Lagen mit je einer Rangrechnung in höchstens 32 Variablen und 351 Zertifikate mit höchstens 14 Stellen. Teuer ist die Vollständigkeit der Typenliste: Die Tiefensuche aus `gegen.c` läuft über alle Teilmengen der 42 Rahmen mit höchstens 14 Elementen, die (G) nicht schon verletzen. Mit den Bahnvertretern für S₁ wie in `typen.py` ist der Suchraum deutlich kleiner. Neu zu formalisieren wären die verschmolzenen Lagen, der Gruppenrang, die Ordnung aus §1.3 und der universelle Test; E, (G), (L), Bilanz D und (T2) kämen aus Fables Kette.

## 8. Programme

Ordner `opus-sechzehner-keimpaare/`, Python 3 (nur Standardbibliothek) und ein C-Compiler (`cc`). `run.sh` (POSIX-sh) übersetzt `gegen.c` in ein Zeitverzeichnis, lässt alles laufen und vergleicht mit `referenz.txt`. Danach laufen die zehn Gegenproben. Rückgabecode 0, auch mit `PYTHONSAFEPATH=1`, etwa zwei Minuten.

| Datei | Inhalt |
|---|---|
| `fano.py` | Rahmen, Gruppe G, Bahnen, Gruppen, Geraden, Rang über F₂, universeller Raum |
| `typen.py` | §2: Typen mit (G), (L), E, höchstens 14 Rahmen; Abgleich mit Fables `atome.py` |
| `paare.py` | §§3–4: geordnete Paarsuche, Gruppenrang, universeller Test, Zertifikate, Schluss für m = 14, 15 |
| `kontrolle.py` | §5.3: Positivkontrolle an den vier binären Sparblöcken |
| `abgleich_fable.py` | §5.2: Abgleich mit Fables `keimpaare.py` (benutzt dessen Programme im Nachbarordner) |
| `gegen.c` | §5.1–5.2: unabhängige Rechnung, Modus `E` ohne Ordnung, Modus `relaxed` ohne \|T\*\| ≥ γ − 1 |
| `referenz.txt` | Referenzausgabe der sechs Läufe |
| `run.sh` | Lauf, Referenzvergleich, Gegenproben |

**Grenzen.** Die Programme prüfen nur die kombinatorischen Schritte. Die übernommenen Aussagen (C, D, E, (G), (L), (T2), b = 2) gehen als Voraussetzungen ein und sind hier nicht nachgerechnet, außer an den vier Verfahren der Positivkontrolle. Gescheiterte Ansätze gab es in diesem Auftrag nicht; deshalb gibt es keinen Eintrag unter `versuche/`.
