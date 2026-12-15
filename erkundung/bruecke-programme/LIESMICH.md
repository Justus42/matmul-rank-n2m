Außerhalb der Stufen, ungeprüft, kein Status.

# Programme zu `erkundung/fable-bruecke-schnitte.md`

Zwei Programme, beide brauchen nur Python 3 und numpy. Sie rechnen an gegebenen Zerlegungen und suchen keine Verfahren. Alle Ränge sind Ränge modulo p = 2³¹ − 1 an Zufallspunkten. Das ist eine Rechnung an Beispielen und kein Beweis. Beide Programme benutzen die Hilfsfunktionen aus `erkundung/innere-dimension-drei-programme/schnitt.py`.

## `bewegung.py`

Misst für jede Lage einer Zerlegung mit innerer Dimension 2 oder 3, wie sich der Zeilenraum des Schnitts zwischen Schnitten bewegt (Bericht §§2 bis 4). Aufruf, vom Wurzelverzeichnis des Repos:

```
python3 erkundung/bruecke-programme/bewegung.py [--inner 2,3] [--seeds 1,2] [--maxdeg 6] [--maxn 40] [--param 3] DATEI [DATEI ...]
```

Eine Datei ist JSON im Format von `verfahren/README.md` oder eine entpackte Datei `*_tensor.mpl` des Katalogs https://fmm.univ-lille.fr. Die Spalten und die Prüfungen stehen im Kopf des Programms. In der Schreibweise des Berichts: `rhoR` ist ρ_R, `b2` ist b₂, `cR` ist ρ_R − dim ⋂ Row(ω), `L` ist dim 𝔏, `sigR` ist σ_R, `c2` ist c₂, `bst` ist β\*, `d` ist die Dimension des Konduktors, `Nhi` ist N_hi, `beta` ist β, `nu` ist ν, `s` ist die Dimension des gemeinsamen Kerns, `eps` sind die rechten minimalen Indizes des Konduktorbüschels auf einer generischen Geraden.

Geprüft wird je Lage: die Zerlegungsgleichung, Δ ≥ 0, (U1), (U2) bei n = q, c₂ ≤ c ≤ β\* ≤ Δ + β, β ≤ ν, b₂ ≤ (ρ_R − σ_R) + c₂, b₂ ≤ cR ≤ bLR, Lemma 2 von Peng–Wu bei n ≥ 3, kein minimaler Index 0 bei q = 2, und dass zwei Zufallskeime dieselben Zahlen geben. Jede Zeile endet dann auf `ok`, und das Programm endet mit 0.

## `flipwalk.py`

Zufälliger Flip-Lauf bei gleicher Länge von einer gegebenen Zerlegung aus. Jeder ausgegebene Zustand wird gegen alle Brent-Gleichungen geprüft und mit `bewegung.analyse` gemessen. Ein Flip, der einen Nullfaktor erzeugen würde, wird übersprungen. Mit `--junk K` werden vorher K Störpaare f⊗g⊗h − f⊗g⊗h angehängt (Länge plus 2K), deren einer Faktor von einem vorhandenen Produkt kopiert ist.

```
python3 erkundung/bruecke-programme/flipwalk.py [--orient N,Q,M] [--steps 200] [--every 20] [--walks 3] [--seed 1] [--maxdeg -1] [--param 3] [--junk 0] DATEI
```

## Rohausgaben

| Datei | Aufruf | Zeilen mit `ok` | Rechenzeit |
|---|---|---|---|
| `ausgabe-bewegung.txt` | `bewegung.py` je Datei, `--maxdeg 6` für Katalogdateien, `--maxdeg 3` für die Dateien aus dem Repo | 82 | 19 s |
| `ausgabe-flipwalk.txt` | `flipwalk.py --steps 300 --every 60 --walks 2`, 14 Startlagen (im Kopf der Blöcke genannt) | 168 | 23 s |
| `ausgabe-stoerpaare.txt` | `flipwalk.py --steps 200 --every 100 --walks 3 --junk K`, K = 1, 2, 3, 4, 6, 7 Startlagen | 315 | 53 s |

Gerechnet am 15.12.2026 mit Python 3 und numpy in einem Container, ein Kern.

## Eingaben

- Aus dem Repo: `verfahren/4x2x4-r26-s001.json`, `verfahren/3x2x5-r25-hk71.json`, `verfahren/3x2x6-r30-hk71.json`, `verfahren/3x2x8-r40-hk71.json`, `erkundung/steigung-fuenf/pappus/3x2x13-r64-q-from3.json`, `erkundung/steigung-fuenf/pappus/3x2x16-r79-q.json`, `erkundung/steigung-fuenf/pappus/3x2x25-r123-q-f27.json`.
- Aus dem Katalog, geladen am 15.12.2026 von `https://fmm.univ-lille.fr/<Format>_tensor.mpl.bz2` und entpackt: 2x2x2, 2x2x3, 2x2x4, 2x2x5, 2x2x6, 2x3x3, 2x3x4, 2x3x5, 2x3x6, 2x4x4, 2x4x6, 2x4x7, 2x4x8, 2x4x9, 2x5x5, 2x5x6, 2x5x7, 2x5x8, 2x6x6, 2x6x7, 3x3x3, 3x3x4, 3x3x5, 3x3x6, 3x3x7, 3x3x8, 3x3x9, 3x3x12, 3x4x4, 3x4x5, 3x5x5. Die Dateien 2x3x5 und 2x4x6 haben symbolische Einträge und werden übersprungen. Die Katalogdateien liegen nach der Lizenzregel nicht im Repo. Die Dateien 2x4x5 und 2x4x10 wurden nach dem Rahmen des Auftrags nicht geladen.
