Außerhalb der Stufen, ungeprüft, kein Status.

# F27 über ℚ: 123 Produkte bei m = 25 über ℤ[1/6]

## 0. Ergebnis

**gerechnet** — Zwei rationale Realisierungen desselben F27-Netzes mitsamt den drei Zusatzpunkten liefern jeweils x = σ = 0, m = 25 und 123 Produkte. Beide vollständigen Zertifikate bestehen eine unabhängige exakte Prüfung aller 300 Matrixeinheitenpaare bzw. 22.500 skalaren Brent-Gleichungen. Die erste Realisierung reduziert sich modulo 11 exakt auf die ursprüngliche Kern-JSON (Git-Blob-SHA nachgerechnet). Die zweite hat kleinere Nenner und ist das Hauptzertifikat `3x2x25-r123-q-f27.json`. Sämtliche Eingabefaktoren sind ganzzahlig; die Nenner der Ausgabefaktoren teilen 6. Damit gilt die obere Schranke R(⟨3,2,25⟩) ≤ 123 über ℤ[1/6] und nach Basiswechsel über jedem Körper der Charakteristik ≠ 2,3. Obere Steigung 123/25 = 4,92, Ersparnis 2 gegenüber 5m.

**offen** — Keine Behauptung über die Minimalität der Nennerprimzahlmenge, über Charakteristik 2 oder 3 oder über die Optimalität der Produktzahl. Kein Statuswechsel.

## 1. Lesestand

**hergeleitet** — Lesestand festgelegt auf den Merge-Commit von [PR #1029](https://github.com/Justus42/matmul-rank-n2m/pull/1029), `3c858552d4afe3016b37d5bb1d11dd44a2e71fea` (Merge 12.12.2026, 21:17:42 UTC). Alle sechs Dateien wurden zunächst auf main (außer dem JSON-Formatbeispiel), anschließend am genannten festen Merge-Commit abgerufen. Der folgende Lesestand ist reproduzierbar; ein späterer main-Stand ist nicht Gegenstand dieses Berichts. Pfade relativ zu [erkundung/steigung-fuenf/pappus](https://github.com/Justus42/matmul-rank-n2m/tree/3c858552d4afe3016b37d5bb1d11dd44a2e71fea/erkundung/steigung-fuenf/pappus).

| Datei | Git-Blob-SHA | Rolle |
|---|---|---|
| `claude/fable-e4.md` | `2871ee910e0f89bf075051f90f7af695eb25599c` | §5 Inzidenz und Gewichte |
| `begleitchat-f27-kern-gf11.json` | `b2647beeefee224caf8c6d6f9871744317796de8` | Originalkern, Reduktionskontrolle |
| `begleitchat-f27-bau.py` | `7801c949370e66f3d249a354a75de8c2659ece7f` | Termreihenfolge und Zusatzpunkte |
| `chatgpt-f27-zertifikat.md` | `fa9e885156543e4a998e73294dcb6e1e61af24d1` | Rangprüfung und Ergänzung |
| `chatgpt-g2-klein.md` | `bd463f1f70a9e42ce1c9ce7d1b0ebcdeba52cbaa` | Vorbild der Blockergänzung |
| `3x2x13-r64-q-from3.json` | `86d8daf4d3ee84176bb86886dc213d2e474fb5a4` | Kopf und Format der rationalen Einträge (Zeilen 1–55) |

Die GF(11)-Tensor-JSON wurde nicht als Eingabe benötigt: Der Aufbau erfolgt direkt aus dem Kern und der dort beschriebenen Ergänzung. Keine Ausführung fremder Repo-Skripte, keine Änderung des Repos.

## 2. Rationale Inzidenzen

**hergeleitet** — Nach Wahl der projektiven Koordinaten setze man

```
A1 = (1,0,0), A2 = (0,0,1), B1 = (0,1,0),
C1 = (1,1,0), C2 = (0,1,-1),
B2 = (b,1,-1), B3 = (1,1,t), C3 = (b,1,t),
A3 = (b,b+t(b-1),t).
```

Für die letzten beiden noch zu kontrollierenden Inzidenzen schreibe A3 zunächst als (b,a,t). Dann sind

- det(A3,B2,C1) = −a + bt + b − t,
- det(A3,B3,C2) = a − bt − b + t.

Beide verschwinden bei a = b + t(b−1). Die übrigen sieben Netztripel sind unmittelbar kollinear. Es ist daher keine algebraische Erweiterung von ℚ erforderlich. Ausgeschlossen werden die degenerierten Parameter durch die vollständige Inzidenzkontrolle, nicht bloß durch die neun Gleichungen. Die Zusatzpunkte sind die Kreuzprodukte der jeweiligen Geradennormalen:

- a′ = (A2C1) ∩ (A1C2),
- b′ = (A1C1) ∩ (A3C2),
- c′ = (A1C3) ∩ (A3C1).

**gerechnet** — Zwei konkrete Belegungen (primitive ganzzahlige Vertreter, erstes Nichtnullkoordinat positiv):

| Punkt | b = −1, t = 2 (direkter Lift mod 11) | b = 2, t = 2 (Hauptzertifikat) |
|---|---|---|
| A1 | (1,0,0) | (1,0,0) |
| A2 | (0,0,1) | (0,0,1) |
| A3 | (1,5,−2) | (1,2,1) |
| B1 | (0,1,0) | (0,1,0) |
| B2 | (1,−1,1) | (2,1,−1) |
| B3 | (1,1,2) | (1,1,2) |
| C1 | (1,1,0) | (1,1,0) |
| C2 | (0,1,−1) | (0,1,−1) |
| C3 | (1,−1,−2) | (2,1,2) |
| a′ | (1,1,−1) | (1,1,−1) |
| b′ | (1,3,0) | (1,3,0) |
| c′ | (5,1,2) | (1,−1,−2) |

Für beide Realisierungen: zwölf verschiedene Punkte, neun verschiedene Geraden, genau die vorgegebenen Inzidenzen zwischen diesen 12 Punkten und 9 Geraden. Jede der neun Netzgeraden enthält drei Netzpunkte, sechs Geraden tragen zusätzlich je einen der Zusatzpunkte. Der Test untersucht alle 108 Punkt-Geraden-Paare. Alle 27 gefärbten Termtripel bleiben unverändert in ihrer kombinatorischen Identität und Reihenfolge, ebenso sämtliche Gewichtsspalten.

**gerechnet** — Für b = −1, t = 2 werden alle 81 projektiven Termpunkte modulo 11 auf die erste Nichtnullkoordinate normiert, und die Gewichtsmatrix wird unverändert ausgegeben. Die damit rekonstruierte kompakte JSON hat Git-Blob-SHA `b2647beeefee224caf8c6d6f9871744317796de8`, exakt die SHA des ursprünglichen GF(11)-Kerns. `check_core.py` kontrolliert diese Übereinstimmung. Das Hauptzertifikat ist eine andere rationale Realisierung derselben Inzidenzstruktur, nicht als identischer Lift der vorgegebenen GF(11)-Koordinaten ausgegeben. Der direkte Lift bleibt gesondert im ZIP.

## 3. Rangprüfung vor Ergänzung

**hergeleitet** — Die 27 Gewichtsspalten werden aus Fables Tabelle in §5 unverändert mit den Koordinatenbasen von H, H_A, H_B, H_C übernommen. Für jeden Term werden nichtverschwindende ganzzahlige Skalare so gewählt, dass g_t + h_t ein Vertreter des dritten Punktes ist. Die Skalierung des dritten Punktes ist für den Eckspann ohne Bedeutung. Im formalen Raum F = ℚ^54 mit Koordinaten ρ_t,s_t werden die 48 Relationen aus den vier Gewichten an den zwölf gefärbten Punkten mit Eckzeilen s_t, −ρ_t, ρ_t−s_t eingesetzt. N ist ihr Spann. Die Farbräume sind die Bilder von

P1 = ⟨g_t⊗s_t⟩, P2 = ⟨h_t⊗ρ_t⟩, P3 = ⟨(g_t+h_t)⊗(ρ_t−s_t)⟩

im Raum ℚ³ ⊗ (F/N). W = P1+P2+P3; U = W+⟨g_t⊗ρ_t⟩.

**gerechnet** — Der Konstruktor `build.py` verwendet exakte SymPy-Arithmetik und stoppt bei der ersten Abweichung vom Sollprofil vor der Ergänzung. `check_core.py` rechnet dieselben Ränge mit eigener dünnbesetzter Fraction-Elimination im formalen 162-dimensionalen Raum nach, ohne SymPy oder Import des Konstruktors. Im unabhängigen Prüfer wird der dritte Vertreter sogar in der ursprünglich gespeicherten primitiven Skalierung festgehalten.

| Größe | Beide Realisierungen |
|---|---:|
| ℓ | 27 |
| D | 33 |
| Dtilde | 66 |
| rk N | 29 |
| rk(ℚ³⊗N) | 87 |
| e = D−rk N | 4 |
| m = 54−rk N | 25 |
| dim P1,P2,P3 | 16,16,16 |
| dim W | 48 |
| dim U | 75 |
| x = 4ℓ−D−dim U | 0 |
| σ_f = 2ℓ−2D+3e | 0 |
| σ_actual = 3m−dim U | 0 |

Der unabhängige Prüfer ermittelt W und U als Rangzuwächse über ℚ³⊗N. Der Konstruktor prüft zusätzlich den Rang 2 jedes rechten Termraums. Die lokalen Ränge ergeben an jeder Farbe 3,3,4,1 (Summe 11), und der lokale Normalen-Gewichts-Rang ist jeweils das Doppelte. Keine Abbruchbedingung ausgelöst.

## 4. Ergänzung und vollständige Brent-Prüfung

**hergeleitet** — Im Quotienten F/N wird eine deterministische freie Koordinatenbasis gewählt. Aus allen 27 q_t = g_t⊗ρ_t und jeweils 16 Eckgeneratoren jeder Farbe wird eine 75×75-Basismatrix B als Zeilenmatrix gebildet. Ihre inversen Spalten sind die dualen Ausgabematrizen d_j. B·B⁻¹ = I wird exakt geprüft. Die Ausdrücke sämtlicher Eckgeneratoren in dieser Basis haben keine fremden Farbanteile und keinen q-Anteil. Mit w1 = g⊗s, w2 = h⊗ρ, w3 = (g+h)⊗(ρ−s) hat ein Kernterm die inneren Blöcke

```
[q,             w1]
[w2, q + w2 − w1 − w3].
```

Die Restkorrektur für einen Eckbasisvektor a⊗b mit zugehöriger dualer Ausgabe d und Kernanteil z = Σ_t Koeffizient(t)·d_t wird genau wie im GF(11)-Bericht realisiert. Die rank-eins-Faktoren S,R in den inneren Indizes und die Ausgaben lauten:

| Farbe | S | R | Ausgaben zu S,R |
|---|---|---|---|
| 1 | (1,0)^T(1,1) | (−1,1)^T(0,1) | d, d+z |
| 2 | (1,−1)^T(1,0) | (0,1)^T(1,1) | d, d−z |
| 3 | (1,0)^T(1,0) | (0,1)^T(0,1) | d, d+z |

S+R=I₂; der jeweilige Residualblock wird damit exakt ergänzt. Für einen inneren Faktor uv^T werden Eingabematrizen au^T und vb^T genommen. 27 Kernterme plus 2·48 Ergänzungsterme ergeben 123 Produkte. Zuletzt werden beide Eingabefaktoren je Produkt primitiv ganzzahlig skaliert und ihre Skalare in die Ausgabe verschoben. Dies ist eine eigene Implementierungsentscheidung und verändert den Tensor nicht.

**gerechnet** — `verify.py` liest die endgültig geschriebenen JSONs erneut ein, prüft Form, kanonische rationale Strings, Nichtnullfaktoren und Ränge. Es importiert keinen Konstruktionscode. Für jeden Faktor-Typ wird der gemeinsame Nenner bestimmt, alle Matrixeinheitenidentitäten werden dann mit ganzzahligen Produkten und exakt entsprechend skaliertem Sollwert geprüft:

Σ_{t=1}^{123} u_t[i,a] v_t[b,j] w_t[h,k] = δ_{ab} δ_{ih} δ_{jk}.

Die Indizes i,h laufen über 0..2, a,b über 0..1, j,k über 0..24. Damit sind 300 Paare und 22.500 skalare Gleichungen vollständig erfasst.

| Kontrolle | Hauptzertifikat | Direkter mod-11-Lift |
|---|---:|---:|
| Produkte | 123 | 123 |
| Matrixeinheitenpaare | 300 | 300 |
| fehlerhafte Paare | 0 | 0 |
| Brent-Gleichungen | 22.500 | 22.500 |
| Fehler | 0 | 0 |
| Eingaberangtypen (1,1) | 96 | 96 |
| Eingaberangtypen (2,2) | 27 | 27 |
| Ausgaberang 2 / 3 | 18 / 105 | 18 / 105 |
| Δ_A, Δ_B | 0,0 | 0,0 |

Keine numerische Toleranz, keine Stichprobe. Beide Prüfläufe enden mit PASS.

## 5. Nenneroptimierung

**gerechnet** — Nach dem ersten Treffer (b,t)=(-1,2) wurden 49 Parameterpaare derselben Inzidenzfamilie getestet, mit b,t ∈ {−2,−1,1,2,3,1/2,−1/2}. Keine anderen Kerne. 13 Paare fielen wegen zusammenfallender Punkte aus, weitere 12 wegen falscher Zusatzinzidenzen. Alle 24 zulässigen Paare erreichten das Sollrangprofil und lieferten nach Ergänzung Nennerprimzahlen {2,3}. Vier Paare erreichen kgV 6: (−2,−2), (2,2), (1/2,1/2), (−1/2,−1/2). Aus diesen wurde (2,2) als kleine positive ganzzahlige Parameterwahl ausgewählt. Nur die beiden in diesem Bericht ausgegebenen Zertifikate wurden zusätzlich vollständig mit dem getrennten Brent-Prüfer nachgerechnet. Kein erschöpfender Test rationaler Parameter, anderer Quotientenbasen oder Skalierungsstrategien.

| Nenner | Hauptzertifikat: Anzahl Einträge | Direkter Lift: Anzahl Einträge |
|---:|---:|---:|
| 1 | 14660 | 15030 |
| 2 | 702 | 217 |
| 3 | 411 | 505 |
| 4 | 0 | 115 |
| 6 | 340 | 192 |
| 12 | 0 | 54 |
| Gesamt | 16113 | 16113 |

**hergeleitet** — Hauptzertifikat: u,v sind ganzzahlig; alle w-Einträge liegen in (1/6)ℤ. Der direkte Lift hat Nenner-kgV 12, aber denselben Lokalisierungsring ℤ[1/6]. Aus den exakten rationalen Identitäten folgt durch den Ringhomomorphismus in jeden Körper mit 6≠0 die entsprechende bilineare Identität. Ausfälle in Charakteristik 2 oder 3 sind damit nicht entschieden. Insbesondere wäre es unzulässig, aus der Nennerliste eine Unmöglichkeitsaussage für diese Charakteristiken abzuleiten.

## 6. SHA-256 und Reproduktion

**gerechnet** — Hauptzertifikat `3x2x25-r123-q-f27.json`:

```
be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2
```

Direkter mod-11-Lift (im Unterordner `mod11-lift/`, identischer Dateiname):

```
0c8dc9d76a6624c7b96a264aae154c2ac338198755c517c5bd0bdf6b5879b0a3
```

**hergeleitet** — ZIP enthält Hauptzertifikat, direktes Liftzertifikat, beide rationalen Kerne, rekonstruierten GF(11)-Kern, Konstruktor `build.py`, Parameterprüfung `search.py`, unabhängige Kernprüfung `check_core.py`, unabhängige Brent-Prüfung `verify.py`, Ausgaben der Läufe und diesen Bericht. Python ≥ 3.9, SymPy für die Konstruktion; die beiden Prüfer benötigen nur die Standardbibliothek. In einem entpackten Verzeichnis:

```sh
python build.py 2 2 --rank-only
python build.py 2 2 --out .
python build.py -1 2 --out mod11-lift
python check_core.py core-q.json mod11-lift/core-q.json
python verify.py 3x2x25-r123-q-f27.json
python verify.py mod11-lift/3x2x25-r123-q-f27.json
sha256sum 3x2x25-r123-q-f27.json
# optional: dieselbe endliche Parameterprüfung
python search.py
```

## 7. Abschluss und Abbruch

**gerechnet** — Das Ziel wurde erreicht; Abbruch nach kleiner Nenneroptimierung und vollständiger unabhängiger Kontrolle. Kein anderer Kern, kein Lean, kein Push, kein PR. Die einzige Variation betrifft die zwei Parameter der identischen F27-Inzidenzstruktur sowie die deterministische Quotientenbasis und die Faktor-Normalisierung.

**offen** — Keine globale Minimierung der Nenner, keine neue H-Aufzählung und keine externe Gegenlesung. Keine neue Aussage zu exakten Tensor-Rängen, zur Neuheit oder zu projektinternen Stufen.
