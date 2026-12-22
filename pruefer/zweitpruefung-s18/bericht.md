# S18-03: Bericht des zweiten Prüfprogramms für ⟨3,2,9⟩ mit 45 Produkten

Programm: `pruefer/zweitpruefung-s18/pruefe.py` (Python 3, nur Standardbibliothek, nur ganze Zahlen, keine Gleitkommazahlen).

## Aufruf

Aus der Wurzel des Repos, nach `git fetch origin main stufe18`:

```
python3 pruefer/zweitpruefung-s18/pruefe.py --rev 8eb2e64a4a8f6723b4b3778af101e0f9463a515d
```

Das Programm liest die beiden Lean-Dateien mit `git show 8eb2e64…:<Pfad>` und die JSON-Datei mit `git show origin/main:verfahren/3x2x6-r30-hk71.json` (änderbar mit `--json-rev`). Alternativ nimmt es die Dateien über `--json`, `--lean6` und `--lean9` als Pfade. Rückgabewert 0 heißt: alle Prüfungen bestanden. Lauf hier mit Python 3.13.18.

## 1. SHA-256

| Datei | SHA-256 | Abgleich |
|---|---|---|
| `verfahren/3x2x6-r30-hk71.json` (main) | `6c8fb92da3a05092040def6619c09798ee3352b65b6b869c1efe37622dd7ba16` | stimmt |
| `lean/YangBounds/Upper3x2x6.lean` (8eb2e64) | `1a8764c09690a2e0f71ee4dcc90f2eadf90dc0db3cf0b2ed79bcd3ce60c6717a` | stimmt |
| `lean/YangBounds/Upper3x2x9.lean` (8eb2e64) | `6cab3f21fc72953abb9a648d64672ed34b200b9b3b7dfc27fa92b7a3d89b96c7` | stimmt |

Weicht ein Wert ab, bricht das Programm vor allen weiteren Prüfungen ab.

## 2. Zahlbereich

- JSON: Alle 30 · (6 + 12 + 18) = 1080 Koeffizienten sind Zeichenketten ganzer Zahlen. Wertebereich {−1, 0, 1}. Formate: u 3 × 2, v 2 × 6, w 3 × 6 bei jedem Produkt.
- Lean-Tabellen `u`, `v`, `w` (Zeilen 50 bis 151): Typen `Fin 30 → Fin 3 → Fin 2 → ℤ`, `Fin 30 → Fin 2 → Fin 6 → ℤ` und `Fin 30 → Fin 3 → Fin 6 → ℤ`. Das Programm liest sie als verschachtelte Listen. Sie sind rechteckig mit den Formen (30,3,2), (30,2,6) und (30,3,6) und enthalten nur ganze Zahlen. Die Zeilen tragen die Kommentare „product 1“ bis „product 30“ in dieser Reihenfolge. Wertebereich {−1, 0, 1}.
- Das zusammengesetzte Verfahren ⟨3,2,9⟩ hat ebenfalls nur Koeffizienten aus {−1, 0, 1}.

## 3. ⟨3,2,6⟩ aus der JSON-Datei

**Konvention** (für JSON und Lean gleich): A ist 3 × 2, B ist 2 × 6, C = A·B ist 3 × 6. Für das Produkt r gilt
a_r = Σ_{i,j} u_r[i][j] · A[i][j], b_r = Σ_{j,l} v_r[j][l] · B[j][l], C[i][l] = Σ_r w_r[i][l] · a_r · b_r.
w ist nicht transponiert: Der erste Index ist die Zeile von C, der zweite die Spalte. Das passt zur Form 3 × 6 von w in der JSON-Datei. Eine transponierte Lesart wäre nach der Form nicht möglich. Die Brent-Gleichung zum Indextupel (i,j,p,q,s,t) lautet
Σ_r u_r[i][j] · v_r[p][q] · w_r[s][t] = [i = s] · [j = p] · [q = t].

**Ergebnis:**
- `n, k, m` = 3, 2, 6.
- `rank` = 30 = Zahl der Einträge in `products`.
- Brent-Gleichungen: (3·2)·(2·6)·(3·6) = **1296** Gleichungen, alle über ℤ erfüllt, 0 verletzt.

## 4. Die Lean-Tabellen als Daten

- Doc-Kommentare: Das Programm prüft, dass die Zeilen 50 bis 151 die drei Formeln a_r = ∑ u r i j * A i j, b_r = ∑ v r j l * B j l und C i l += w r i l * a_r * b_r (not transposed) enthalten. Sie stimmen mit der Konvention in Punkt 3 überein.
- **Polynomidentität:** Das Programm multipliziert Σ_r w r i l · a_r · b_r als Polynom in den Unbestimmten A[i][j] und B[j][l] aus. Es vergleicht das Ergebnis mit (A·B)[i][l] = Σ_j A[i][j]·B[j][l], und zwar für alle 18 Einträge von C und alle 6 · 12 = 72 möglichen Monome A[x][y]·B[z][w]. Verglichen werden **1296** Koeffizienten, es gibt 0 Abweichungen. Dieser Rechenweg entfaltet die Monome und ist von der Brent-Summe in Punkt 3 getrennt programmiert. Zusätzlich laufen die 1296 Brent-Gleichungen über die Lean-Tabellen, ebenfalls mit 0 Verletzungen.
- **Vergleich mit der JSON-Datei:** Lean-Produkt r und JSON-Produkt r stimmen für r = 1 bis 30 in allen Koeffizienten von u, v und w überein, in derselben Reihenfolge. Es sind also dieselben 30 Produkte.

## 5. ⟨3,2,9⟩ mit 45 Produkten

**Lesart des Aufbaus** (aus `Upper3x2x9.lean`, Zeilen 17 bis 52 und 60 bis 108):
- `u₃ r = u (castAdd 15 r)`, `v₃ r j t = v (castAdd 15 r) j (castAdd 3 t)` und `w₃ r i t = w (castAdd 15 r) i (castAdd 3 t)` für r < 15 und t < 3. Das sind die Produkte 1 bis 15, eingeschränkt auf die Spalten 0 bis 2 von B und C.
- `algorithm K = (Upper3x2x6.algorithm K).appendColumns (algorithmThree K)` mit m₁ = 6 und m₂ = 3. `appendColumns` übernimmt `alpha` unverändert. Für die linken 30 Produkte bekommt `beta` die Spalten `castAdd 3` (0 bis 5) von B, für die rechten 15 die Spalten `natAdd 6` (6 bis 8). `coeff` setzt die w-Werte des linken Teils in die Spalten 0 bis 5 von C und Nullen in 6 bis 8, beim rechten Teil umgekehrt.
- Das Programm baut genau so 45 Produkte: Produkte 1 bis 30 mit v und w, nach rechts um drei Nullspalten erweitert; dazu Produkte 31 bis 45 = Block-Produkte 1 bis 15 mit v und w, nach links um sechs Nullspalten erweitert. Dass die Lean-Zeilen dieser Lesart entsprechen, prüft das Programm an 13 wörtlichen Zeilenstücken, etwa `Fin.castAdd 15 r`, `Fin.castAdd 3 t`, `restrictColumns (Fin.natAdd m₁)` und `appendColumns (algorithmThree K)`. Alle 13 sind vorhanden. Eine Abweichung zwischen meiner Lesart und den Lean-Zeilen habe ich nicht gefunden.

**Ergebnis:**
- Block der Länge 15 als ⟨3,2,3⟩: (3·2)·(2·3)·(3·3) = **324** Brent-Gleichungen, 0 verletzt. Polynomidentität mit 324 Koeffizienten, 0 Abweichungen.
- Zahl der Produkte: 45.
- ⟨3,2,9⟩: (3·2)·(2·9)·(3·9) = **2916** Brent-Gleichungen über ℤ, 0 verletzt. Polynomidentität mit 2916 Koeffizienten (27 Einträge × 108 Monome), 0 Abweichungen.
- Nebenbefund zur Information: Die Produkte 1 bis 15 haben in den Spalten 3 bis 5 von v und w nur Nullen. Die Einschränkung auf die Spalten 0 bis 2 lässt also nichts weg. Der Lean-Aufbau braucht diese Eigenschaft nicht.

## Über welchen Körpern

Alle Koeffizienten sind ganze Zahlen, und die Identitäten aus Punkt 3, 4 und 5 gelten als Gleichungen in ℤ. Der Ringhomomorphismus ℤ → R bildet sie auf jeden kommutativen Ring R ab. Damit gelten die drei Ergebnisse (⟨3,2,6⟩ mit 30, ⟨3,2,3⟩ mit 15 und ⟨3,2,9⟩ mit 45 Produkten) **über jedem Körper**, auch in Charakteristik 2 und 3.

## Laufzeit

Programm 0,033 s (eigene Zeitmessung), Gesamtaufruf 0,09 s Wandzeit.

## Gegenprobe des Programms

Außerhalb des abgelegten Programms habe ich jeden der 1080 Koeffizienten der JSON-Datei einzeln um 1 verändert. In allen 1080 Fällen meldeten sowohl die Brent-Prüfung als auch die Polynomprüfung eine Verletzung.

## Offenlegungen

- Gelesen habe ich nur die Dateien der Leseliste: `CLAUDE.md`, Abschnitt 5 von `PROTOKOLL.md`, die JSON-Datei und die genannten Zeilen der beiden Lean-Dateien. Das Programm berechnet die SHA-256-Werte über die ganzen Dateien. Es wertet aber nur die freigegebenen Zeilen aus. Den Rest der Lean-Dateien habe ich nicht angesehen.
- Nicht in der Leseliste und deshalb nicht gelesen: die Definitionen von `intForm` und `Upper3x2x6.algorithm`. Meine Lesart nimmt an, dass `Upper3x2x6.algorithm` die Tabellen u, v, w mit der Konvention der Doc-Kommentare umsetzt und dass `intForm` die Linearform Σ c i j · X i j ist. Das habe ich nicht nachgeprüft.
- Spuren: Das Feld `origin` der JSON-Datei nennt Quellen, Methode und Ersteller („Verfahrenssucher, A-10“). Der Auftrag nennt Lean als erstes Prüfprogramm. Ein Urteil zu diesem Verfahren oder einen vorhandenen Prüfer habe ich nicht gesehen.
- Keine Fremdmodell-Anfragen, keine Subagenten.
