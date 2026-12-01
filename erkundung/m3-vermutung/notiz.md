# Restfälle für ⟨3,2,m⟩ nach Stufe 12 und die widerlegte Vermutung (M3)

30.11.2026, Chat außerhalb des Projekts, im Auftrag von Justus. Diese Datei gehört zu keiner Stufe, setzt keinen Status und ist keine Prüfung nach Abschnitt 5 des Protokolls. Sie beweist nichts. Alles hier ist ungeprüfte Rechnung und Prosa; kein Prüfer hat sie gelesen.

## 1. Ergebnis in Kürze

1. **Auszählung.** Die Karte `erkundung/s11-restklassen.md` ist mit den Werkzeugen aus Stufe 11 und 12 neu gerechnet ((K1), (K2), (K3), (E0), (E1) aus Lean; Satz 2 und die allgemeine Fassung von Satz 1 aus `erkundung/gemini-frage/antwort/schritt-8.txt` nur als Prosa, getrennt ausgewiesen). Für jede Restklasse gilt: Die Restfälle, die für große m offen bleiben, sind genau die, in denen dim K″ über dim K′ + dim J³_0 liegen darf, in denen also (K1) K″ nicht zum 𝒜-Modul macht. Wäre K″ dort ein 𝒜-Modul, schlössen (K2) und (K3) jeden dieser Fälle für große m.
2. **Vermutung (M3), widerlegt.** Meine Vermutung „η ≤ d“ (Abschnitt 3) ist falsch, auch unter (FE). Gegenbeispiele liefert `m3probe.py` in Sekunden.
3. **3×2×9.** Bei Länge 44 bleiben fünf Restfälle offen; die Werkzeuge aus Stufe 12 schließen davon keinen ganz (Abschnitt 2.2).
4. **Was bleibt.** Die offenen Restfälle sind Gleichheitsfälle mehrerer Ungleichungen von Yang zugleich und haben großes V_0. Ein Lemma, das dort die Modul-Eigenschaft von K″ (oder direkt einen Widerspruch) zeigt, müsste diese besondere Lage benutzen. An bekannten Verfahren lässt es sich nicht testen, weil dort V_0 = 0 ist (Abschnitt 4).

## 2. Die Auszählung

### 2.1 Was gerechnet wurde

Programm `karte2.py`, reine Ganzzahlrechnung. Restfälle sind die Tupel (rk L, rk H, dim N, dim V_0) = (ℓ, h, n, s), die die Bedingungen (Q), (I1) bis (I5), (R), (S) aus `erkundung/s11-restklassen.md` 1.3 erfüllen, bei Länge r = ⌈(24m+2)/5⌉. Bezeichnungen: q = r − 4m, u = r − m − ℓ = dim K′ + dim J³_0 (untere Schranke für dim K″), o = 3r − 12m + n (obere Schranke (★)), d := dim K″ − u, δ := dim K″ − 3m, e := 2·dim K′ − |Y|.

Benutzt je Restfall und je Wert von dim K″ zwischen u und o:

- d = 0: K″ ist ein 𝒜-Modul (K1), also e ≤ 2δ (K2). Immer e ≥ q − ℓ, denn Θ(J³_0) ⊆ K^Ω und Θ ist auf J³_0 injektiv, also dim J³_0 ≤ |Ω|; das ist im Bauplan der Stufe 12 Schritt (5.5), hier von mir für allgemeines m von Hand übertragen. Weiter s ≤ 2e (K3); e = 0 ⇒ 3n ≤ m (E0); e = 1 ⇒ s ≤ 1 (E1).
- Nur Prosa, in der Spalte „Prosa“: e ≥ 1 ⇒ s ≤ 2e − 1 (Satz 2); 3n − m ≤ 6e (Satz 1, allgemeine Fassung).
- d ≥ 1: keine obere Schranke für e aus Lean. Das Programm vermerkt, ob der Fall zu wäre, wenn K″ ein Modul wäre (s > 4δ).

Nicht eingerechnet ist das Büschel-Argument aus Stufe 12 (Hauptfall für m = 8); deshalb steht (6, 4, 4, 2) bei m = 8 in der Ausgabe als offen mit e = 2.

Ausgabe: `ausgabe-karte2.txt` (m = 8, 9, 14, 19, 24, 10, 25, 11, 31).

### 2.2 m = 9, Länge 44

| (ℓ, h, n, s) | dim K″ | Lage |
|---|---|---|
| (6, 4, 5, 3) | 29, erzwungen | offen, e ∈ {2, 3, 4} |
| (7, 5, 4, 1) | 28, erzwungen | offen, e ∈ {1, 2} |
| (7, 5, 4, 2) | 28, erzwungen | offen nur mit e = 2: Gleichheit in (K2), wie der Hauptfall bei m = 8. Dort trug dim J³_0 = 3·dim D_N − dim V_0; hier ist dim J³_0 = 11 gegen 12 − 2 = 10, Schritt (5.8) des Bauplans überträgt sich also nicht |
| (8, 5, 4, 2) | 27 oder 28 | bei 27 zu; bei 28 offen (d = 1) |
| (8, 6, 3, 0) | 27, erzwungen | offen, e = 0, und (E0) gilt mit Gleichheit: 3·3 = 9 ≤ 9 |
| (8, 6, 3, 1) | 27, erzwungen | zu |

### 2.3 Große m

Für m ≡ 4 mod 5 bleibt ab m = 19 genau ein Restfall: ℓ = q = 4k + 4, h = 2k + 3, n = 3k + 1, s = 3k − 1, dim K″ = u + 1 = o. Dort gilt Gleichheit in (I1), (I3), (I4), (I5) und (★), und (I2) hat Spiel 1. Wäre K″ ein Modul, gäbe (K2) e ≤ 2 und (K3) 3k − 1 ≤ 4. Für m ≡ 0 und m ≡ 1 mod 5 bleiben drei beziehungsweise sieben Fälle derselben Art (`ausgabe-karte2.txt`, m = 25 und m = 31). In allen ist das größte d gleich dem Spiel in (I2).

### 2.4 Was ein Modul-Lemma brächte (Rechnung unter falscher allgemeiner Annahme)

`schwelle.py` rechnet unter der Annahme η ≤ C·d zusammen mit (B) e ≤ 2δ + 2η (nur Prosa, `erkundung/s10-01-lemma-ungleichung.md`). Ausgabe `ausgabe-schwelle.txt`:

- C = 0 (K″ in allen offenen Fällen ein Modul): Yang plus eins für alle m ≥ 27.
- C = 1: Yang plus eins für alle m ≥ 32, Yang plus zwei für m = 5k + 2 ab m = 42, und die geschlossene Länge wächst wie 29m/6 statt 24m/5.

Die Annahme ist in dieser Allgemeinheit falsch (Abschnitt 3). Die Zahlen sagen nur, was ein Lemma wert wäre, das η in den offenen Restfällen selbst beschränkt.

## 3. Die Vermutung (M3) und ihre Widerlegung

**(M3), von mir vermutet:** Für jedes Verfahren für ⟨3,2,m⟩ mit (SC) ist η ≤ d, mit M := 𝒜·K′, η := dim M − dim K″ und d := dim K″ − dim K′ − dim J³_0. Der Fall d = 0 ist (K1).

Anlass: In `erkundung/astra-erweiterung-3/m0test-ausgabe.txt` (28 Verfahren mit n = 3) hat keines η > d; η > 0 kommt nur bei d ≥ 2 vor.

**Widerlegt.** `m3probe.py` erzeugt aus Standard-, Hopcroft-Kerr- und Lagrange-Verfahren durch zufällige Aufspaltungen und Flips neue Verfahren, prüft jedes mit den Brent-Gleichungen und rechnet exakt über ℚ. Lauf mit 60 je Ausgangsverfahren, Startwert 1 (`m3probe-ausgabe.txt`): 410 Verfahren, davon 398 mit (FE); zehn Verstöße gegen η ≤ d, davon sieben mit (FE). Beispiele mit (FE): m = 5, r = 26, d = 2, η = 5; m = 5, r = 27, d = 3, η = 7. Schon d = 1 mit η = 1 kommt unter (FE) 18-mal vor. Auch die schwächere Fassung „d = 1 ⇒ η = 0“ ist damit falsch.

Grenze der Probe: In allen 410 Verfahren ist V_0 = 0, alle haben Länge ≥ 5m, und (SN2) habe ich nicht geprüft. Die Probe sagt nichts über Verfahren mit den Eigenschaften der offenen Restfälle; solche Verfahren sind nicht bekannt.

## 4. Was daraus folgt

- Eine allgemeine Schranke für η durch d gibt es nicht. Ein Lemma für die offenen Restfälle muss deren besondere Lage benutzen: Länge unter 5m, ℓ = q (also K′ = J + a_1J + a_2J), Gleichheit in (★) und dim V_0 = dim D_N − 2.
- Rechnerisch lässt sich so ein Lemma nicht vorprüfen, solange keine Verfahren mit V_0 ≠ 0 in der Nähe dieser Lage vorliegen.
- Ein möglicher Papierauftrag an ein Fremdmodell wäre genau der eine Restfall aus 2.3 für m ≡ 4 mod 5: Ist K″ dort ein 𝒜-Modul, oder führt die Gleichheit in (★) zusammen mit dim V_0 = dim D_N − 2 auf einen Widerspruch? Gelänge das, folgte 24k + 21 ≤ R(⟨3,2,5k+4⟩) für k ≥ 3. Gestellt ist die Frage nicht; über eine Anfrage entscheidet Justus.

## 5. Dateien und Verbrauch

- `karte2.py`, `ausgabe-karte2.txt` (Aufruf `python3 karte2.py 8 9 14 19 24 10 25 11 31`)
- `schwelle.py`, `ausgabe-schwelle.txt` (Aufruf `python3 schwelle.py`)
- `m3probe.py`, `m3probe-ausgabe.txt` (Aufruf `python3 m3probe.py 60 1`; braucht `erkundung/s10-01/gegenprobe.py`)
- Keine Subagenten, keine Fremdmodell-Anfrage. Rechenzeit zusammen unter zwei Minuten.
