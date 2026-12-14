Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenprobe der Kernpaare: `kernel_pairs.py`

Das Programm gehört zur Gegenlesung `erkundung/n2n/gegenlesung-n4-alle-m.md`, Abschnitt 9. Die drei älteren Programme in diesem Ordner beschreibt `LIESMICH.md`. Das Programm ist eigener Code ohne fremde Vorlage.

Es rechnet Beispiele. Es belegt keinen Schritt der Beweisfassung oder des gelesenen Berichts und setzt keinen Status.

## Was es rechnet

Die Beweise von (I1), (P7) und (P_s) in §3.4 von `erkundung/n2n/chatgpt-n4-beweisfassung.md` benutzen weder n = 4 noch die Länge der Zerlegung. Für eine Zerlegung von ⟨n,2,m⟩ mit gemeinsamem Kern D der Dimension s ≥ 2 lauten sie, mit dim X = n:

- (P7): dim(E_y(X) + E_y′(X)) ≥ 2n − 1 für unabhängige y, y′ in D,
- (P_s): dim Σ_y E_y(X) ≥ s + 2n − 3,
- (P*): dim U_* ≥ 2n − 3. Für n = 4 ist das (P5) aus `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`,
- (K*): s ≤ m − (2n − 3). Für n = 4 ist das (K5).

Zerlegungen mit s ≥ 2 baut das Programm auf zwei Arten:

- Spaltensumme: Die Blöcke der Kommandozeile wirken auf getrennten Spaltengruppen, bei gleichem n.
- Flips: Zufällige Flip-Züge, die die Länge erhalten und die Blockgestalt zerstören. Jede Variante wird exakt über ℤ mit dem Matrixmultiplikationstensor verglichen.

Für jede Variante druckt es s, dim Σ_y E_y(X), dim U_* und das Minimum von dim(E_y(X) + E_y′(X)) über alle Ebenen aus Paaren von Basisvektoren von D und über sechs zufällige Ebenen. Die Ränge werden modulo p = 2³¹ − 1 gerechnet, an zwei zufälligen Stellen für z. Beide müssen übereinstimmen, sonst druckt das Programm `UNSTABLE under z`. Mit `--symbolic` ruft es zusätzlich `probe_identities.probe` auf und rechnet (S_y), (R), (QS) und den Schnitt aus (I1) exakt über ℚ(z) oder GF(p)(z).

## Voraussetzungen

- Python 3. Gerechnet wurde mit Python 3.13.18.
- Nur mit `--symbolic` zusätzlich `sympy`. Gerechnet wurde mit sympy 1.14.0.
- Die Dateien `normal_form.py` und `probe_identities.py` aus diesem Ordner.
- Alle Aufrufe gehen vom Wurzelverzeichnis des Repos aus.
- Rückgabewert 0, wenn keine Schranke verletzt ist und alle Varianten den Tensor treffen, sonst 1.
- Laufzeit: jeder Aufruf unter einer Sekunde, mit `--symbolic` bis etwa 25 Sekunden.

## Aufruf

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py [--flips N] [--variants V] [--seed S] [--symbolic] [--char P] BLOCK [BLOCK ...]
```

`BLOCK` ist `strassen` oder eine JSON-Datei im Format von `verfahren/README.md`. `--flips` ist die Zahl der versuchten Flips je Variante, `--variants` die Zahl der Varianten, `--seed` der Startwert des Zufallsgenerators (Vorgabe 1, damit wurden alle Aufrufe unten gerechnet). `--char P` wählt für `--symbolic` den Körper GF(P)(z) statt ℚ(z).

Eingabedateien aus `verfahren/`: `3x2x5-r25-hk71.json`, `3x2x7-r35-hk71.json`, `3x2x8-r40-hk71.json`, `4x2x4-r26-s001.json`.

## Gerechnete Aufrufe und erwartete Ausgabe

Die Zeilen sind hier auf die Zahlen gekürzt. Jede Ausgabezeile endet bei s ≥ 2 mit `(P7) ok, (P_s) ok, (P*) ok, (K*) ok`.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py strassen strassen --flips 12 --variants 6
```

Kopfzeile `n=2 m=4 r=14`, Schranken `(P7) >= 3, (P_s) >= s + 1, (P*) dim U_* >= 1, (K*) s <= 3`. Für die Summe und alle sechs Varianten: `s=2  dim sum E_y(X)=4  dim U_*=2  min dim(E_y(X)+E_y'(X))=4`.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py strassen strassen strassen --flips 20 --variants 4
```

`n=2 m=6 r=21`. Für die Summe und alle vier Varianten: `s=3  dim sum E_y(X)=6  dim U_*=3  min dim(E_y(X)+E_y'(X))=4`.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py verfahren/3x2x5-r25-hk71.json verfahren/3x2x5-r25-hk71.json --flips 30 --variants 6
```

`n=3 m=10 r=50`, Schranken `(P7) >= 5, (P_s) >= s + 3, (P*) dim U_* >= 3, (K*) s <= 7`. Für die Summe und alle sechs Varianten: `s=2  dim sum E_y(X)=6  dim U_*=4  min dim(E_y(X)+E_y'(X))=6`.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py verfahren/3x2x5-r25-hk71.json verfahren/3x2x7-r35-hk71.json --flips 30 --variants 4
```

`n=3 m=12 r=60`. Für die Summe und alle vier Varianten dieselben Zahlen: `s=2`, `6`, `4`, `6`. Die Varianten machen 23, 19, 15 und 22 Flips, weil nicht jeder versuchte Flip möglich ist.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py verfahren/3x2x5-r25-hk71.json verfahren/3x2x7-r35-hk71.json verfahren/3x2x8-r40-hk71.json --flips 40 --variants 3
```

`n=3 m=20 r=100`. Für die Summe und alle drei Varianten: `s=3  dim sum E_y(X)=9  dim U_*=6  min dim(E_y(X)+E_y'(X))=6`.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py verfahren/4x2x4-r26-s001.json --flips 30 --variants 8
```

`n=4 m=4 r=26`. Für die Zerlegung und alle acht Varianten: `s=0` und `no pair to probe`.

```
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py strassen strassen --flips 12 --variants 1 --symbolic
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py strassen strassen --flips 12 --variants 1 --symbolic --char 2
python3 erkundung/n2n/gegenproben-n4/kernel_pairs.py verfahren/3x2x5-r25-hk71.json verfahren/3x2x5-r25-hk71.json --flips 30 --variants 1 --symbolic
```

Zusätzlich zu den Zeilen oben je Variante ein Block der Form

```
    symbolic, direct sum, Q(z): n=2 m=4 r=14 dim D = 2
    y#0: (S_y) ok, (R) ok, rk E_y = 2 of 2, weighted quadrics: rank 3 of 3
    y#1: (S_y) ok, (R) ok, rk E_y = 2 of 2, weighted quadrics: rank 3 of 3
    (I1) y#0, y#1: dim of the intersection of the images = 0 (bound 1)
```

Im zweiten Aufruf steht `GF(2)(z)` statt `Q(z)`. Im dritten lauten die Zahlen `n=3 m=10 r=50`, `rk E_y = 3 of 3` und `rank 6 of 6`.

## Grenzen

- In allen Beispielen ist der Schnitt E_y(X) ∩ E_y′(X) null. Der Fall, auf den es in (I1) ankommt (Schnitt der Dimension eins gegen zwei), kommt nicht vor.
- Für n = 4 gibt es unter den Eingabedateien kein Beispiel mit D ≠ 0. (P5) selbst wird also nicht berührt.
- Die Übertragung der Schranken auf allgemeines n steht nicht in der Beweisfassung. Sie ist die Lesart der Gegenlesung.
- Die Ränge ohne `--symbolic` sind Rechnungen modulo p an zufälligen Stellen, kein exakter Rang über K(z).
