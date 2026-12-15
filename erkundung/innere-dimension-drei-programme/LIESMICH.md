Außerhalb der Stufen, ungeprüft, kein Status.

# Programme zu `erkundung/fable-innere-dimension-drei.md`

Zwei Programme, beide brauchen nur Python 3 und numpy. Sie rechnen an gegebenen Zerlegungen und suchen nichts. Alle Ränge sind Ränge modulo p = 2³¹ − 1 an einem zufälligen Punkt. Das ist eine Rechnung an Beispielen und kein Beweis.

## `schnitt.py`

Punktschnitt einer Zerlegung von ⟨n,k,m⟩ mit innerer Dimension k ≥ 2, wie in §2 des Berichts. Für k = 2 ist es der Schnitt aus `erkundung/grundfragen-programme/kernel_ledger.py`. Die Hilfsfunktionen `modmat`, `echelon`, `rank`, `nullspace` und `solve_coords` sind von dort übernommen.

Aufruf, vom Wurzelverzeichnis des Repos:

```
python3 erkundung/innere-dimension-drei-programme/schnitt.py [--inner K] [--seeds 1,2] [--param L] DATEI [DATEI ...]
```

Eine Datei ist entweder JSON im Format von `verfahren/README.md` oder eine entpackte Datei `*_tensor.mpl` des Katalogs https://fmm.univ-lille.fr. Jede Datei wird in jeder Lage des Formats ausgewertet (zyklische Vertauschung und Transposition), deren innere Dimension K ist. Voreinstellung ist K = 3.

Das Programm prüft für jede Lage:

- die Zerlegungsgleichung modulo p,
- W surjektiv, erste Familie in ker W, die gemischten Gleichungen (E2) und (E3) des Berichts,
- Δ ≥ 0, η₁ ≥ 0, η₂ ≥ 0, λ ≥ 0, σ_R ≤ m + l/(k−1) und υ = Δ + η₁ + η₂,
- dass zwei Zufallskeime dieselben Zahlen geben.

Es endet mit 0, wenn alles gilt, und jede Zeile endet dann auf `ok`. Die Spalten sind im Kopf des Programms erklärt. `sigR` ist σ_R, `ups` ist υ, `lam` ist λ, `yD` ist die Dimension des kleinsten Y′ mit D ⊆ T ⊗ Y′.

## `summe.py`

Hängt an die Lage ⟨n,3,m⟩ einer Zerlegung q Zeilen des linken Faktors an, die mit dem trivialen Verfahren multipliziert werden (3m Produkte je Zeile), und wertet das Ergebnis ⟨n+q,3,m⟩ mit `schnitt.report` aus. Aufruf aus dem Programmordner:

```
cd erkundung/innere-dimension-drei-programme
python3 summe.py [--n N] [--rows Q] DATEI [DATEI ...]
python3 summe.py --rows Q --trivial M
```

Die zweite Form wertet die triviale Zerlegung von ⟨Q,3,M⟩ aus (3QM Produkte), ohne Datei.

## Eingaben

Im Repo liegen:

- `verfahren/3x2x5-r25-hk71.json`, `verfahren/3x2x6-r30-hk71.json`, `verfahren/3x2x8-r40-hk71.json`, `verfahren/4x2x4-r26-s001.json`,
- `erkundung/steigung-fuenf/pappus/3x2x13-r64-q-from3.json`, `…/3x2x16-r79-q.json`, `…/3x2x25-r123-q-f27.json`.

Nicht im Repo liegen die Katalogdateien. Ich habe keine Lizenzangabe des Katalogs gelesen, deshalb sind sie nach Abschnitt 11.3 des Protokolls nicht kopiert. Abruf am 15.12.2026 von

```
https://fmm.univ-lille.fr/<Format>_tensor.mpl.bz2
```

für die Formate `2x3x3`, `3x3x3`, `3x3x4`, `3x3x5`, `3x3x6`, `3x3x7`, `3x3x8`, `3x3x9`, `3x3x12`, `3x4x4`, `3x4x5`, `3x4x6`, `3x5x5`, entpackt mit `bunzip2`. Das einzige Symbol in den Einträgen ist `l`. Es wird mit `--param` belegt, Voreinstellung 3. Eine Datei `3x3x2` gibt es im Katalog nicht; die Lage ⟨3,3,2⟩ entsteht aus `2x3x3`.

## Läufe für den Bericht

Rechenblock 1 und 2, zusammen etwa fünf Minuten auf einem Kern, Python 3.13.18, numpy 2.5.3:

```
python3 erkundung/innere-dimension-drei-programme/schnitt.py KATALOG/{2x3x3,3x3x3,3x3x4,3x3x5,3x3x6,3x3x7,3x3x8,3x3x9,3x3x12,3x4x4,3x4x5,3x4x6,3x5x5}_tensor.mpl \
    verfahren/3x2x5-r25-hk71.json verfahren/3x2x6-r30-hk71.json verfahren/3x2x8-r40-hk71.json \
    erkundung/steigung-fuenf/pappus/3x2x13-r64-q-from3.json erkundung/steigung-fuenf/pappus/3x2x16-r79-q.json \
    erkundung/steigung-fuenf/pappus/3x2x25-r123-q-f27.json
python3 erkundung/innere-dimension-drei-programme/schnitt.py --inner 2 verfahren/3x2x5-r25-hk71.json \
    verfahren/4x2x4-r26-s001.json erkundung/steigung-fuenf/pappus/3x2x16-r79-q.json
```

Der erste Aufruf gibt 35 Zeilen, der zweite 5, alle mit `ok`. Die Zahlen stehen in §6 des Berichts. Zur Kontrolle drei Zeilen (gekürzt):

```
3x3x6_tensor.mpl <3,3,6> r=40 e=4 | rho=8 l=10 h=8 delta=0 lam=0 | s=4 p*=8 g=[4, 4] chain=[0] pair=(6, 6) yD=3 | sigR=6 AK=34 Delta=0 eta1=0 eta2=0 ups=0 gap=10 | tau: rho=5 l=9 s=1 s_line=1 l_line=9 | ok
3x3x3_tensor.mpl <3,3,3> r=23 e=5 | rho=6 l=8 h=6 delta=0 lam=0 | s=0 p*=0 g=[] chain=[] pair=None yD=0 | sigR=3 AK=20 Delta=0 eta1=4 eta2=0 ups=4 gap=8 | tau: rho=3 l=6 s=0 s_line=0 l_line=6 | ok
3x2x13-r64-q-from3.json <2,3,13> r=64 e=-1 | rho=12 l=12 h=0 delta=0 lam=0 | s=14 p*=12 g=[12] chain=[2, 0] pair=(4, 4) yD=12 | sigR=14 AK=50 Delta=0 eta1=0 eta2=0 ups=0 gap=10 | tau: rho=11 l=11 s=2 s_line=2 l_line=11 | ok
```

Dazu `summe.py` auf `2x3x3`, `verfahren/3x2x5-r25-hk71.json` und `3x2x13-r64-q-from3.json` (drei Zeilen, alle `ok`, unter einer Sekunde) und `summe.py --rows 3 --trivial M` für M = 1, 2, 3, 4, `--rows 4 --trivial 3`, `--rows 2 --trivial 3` (sechs Zeilen, alle `ok`, überall `gap=0`).
