Außerhalb der Stufen, ungeprüft, kein Status.

# T1/T2 – dichte Blöcke: lokale Codes und Stabilisatoralgebra

**Gerechnet:** T1 an allen sechs Zertifikaten; T2 zusätzlich am 133er-G2. Keine Beweisarbeit, kein Lean, keine Änderung im Repository.

Lesestand: [`a5496c5f109476f95cb09bcdb898197a7651236e`](https://github.com/Justus42/matmul-rank-n2m/commit/a5496c5f109476f95cb09bcdb898197a7651236e). Grundlage: `erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md`, §§2, 3, 7; Eckzeilen-Konvention aus `claude/fable-pappus-mechanismus.md`, §1. Alle sechs JSONs am festgelegten Commit vollständig über den GitHub-Connector gelesen. Die (2,2)-Terme wurden durch Rangrechnung in beiden Eingabefaktoren ausgewählt. Alle sind die ersten ℓ Produkte; nur diese wurden in die lokale Rechnung übertragen. Die Git-Blob-SHAs sind unten verzeichnet. Jeder übertragene Kernterm wurde mit einem separat auf den Quelldaten bestimmten FNV-1a-Fingerabdruck abgeglichen (kein kryptographischer Integritätstest); die ZIP enthält die Kerndaten und Fingerabdrücke. Keine neue Prüfung der Brent-Identitäten, da nicht beauftragt.

## 1. Zusammenfassung

| Zertifikat | ℓ | e | D | Σ codim N_c | codim M | Redundanz | Paarspalten Fehler / nichtleere Paare | Punkte außerhalb 𝔐 | dim W / U |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3x2x13-r64-gf7-g2-small.json | 14 | 2 | 17 | 25 | 12 | 13 | 0/31 | 0 | 25/39 |
| 3x2x14-r69-gf3-m7.json | 15 | 2 | 18 | 27 | 13 | 14 | 0/43 | 0 | 27/42 |
| 3x2x15-r74-gf3.json | 16 | 2 | 19 | 29 | 14 | 15 | 0/24 | 1 | 29/45 |
| 3x2x16-r79-gf3.json | 17 | 2 | 20 | 31 | 15 | 16 | 3/26 | 2 | 31/48 |
| 3x2x16-r79-gf2.json | 17 | 2 | 20 | 31 | 15 | 16 | 0/36 | 0 | 31/48 |
| 3x2x27-r133-gf7-g2.json | 29 | 4 | 35 | 52 | 25 | 27 | 0/31 | 0 | 52/81 |

**Befund:** Die Prüfredundanz ergibt in allen sechs Fällen genau m; die allgemeine Paarbedingung N_c|_Γ + N_d|_Γ = K^Γ besteht überall. Die stärkere Spaltenbedingung scheitert ausschließlich am GF(3)-79er, der nicht in 𝔐 liegt. Beim GF(3)-74er und -79er ist der tatsächliche lokale Code an Kopplungspunkten größer als die Einschränkung von M. Dort darf die in 𝔐 formulierte Vorhersage nicht ungeprüft übertragen werden. Der binäre 79er liegt in 𝔐, hat aber mehrere verschiedene gefärbte Tripel auf derselben geometrischen Geraden; das ist für den Punktsatz relevant. Der 133er-G2 ist nach T2 in der getesteten Unterraumanordnung unzerlegbar (Stabilisatoralgebra nur Skalare).

## 2. Definitionen, Konventionen und Auswertung

Zu u=[g h], v=[ρ; s] nehmen wir die Eckpunkte g, h, g+h und Eckzeilen s, −ρ, ρ−s. Punkte sind je Farbe projektiv normiert (erste Nichtnullkoordinate 1); eine geometrische Gerade ist durch die entsprechend normierte Normale η=g×h identifiziert. Ein gefärbtes Tripel τ ist die geordnete Liste der drei Punkte. **Geometrische Gerade und gefärbtes Tripel sind nicht immer dasselbe.** Beide Zählungen werden getrennt ausgegeben. N_c ist der Nullraum der transponierten Eckzeilenmatrix am Punkt; M der Schnitt der Restriktionsbedingungen. A ist die durch RREF festgelegte Zeilenbasis von M, a_j ihre Spalte. W_τ=span(a_j:j∈τ). Für geometrische Geraden am Punkt wird über alle zugehörigen Tripel summiert. k=dim N_c, v=dim span(a_j:j∈Ω_c), δ=|Ω_c|−2k. Klasse 𝔐 genau dann, wenn k=v überall (Inklusion wird explizit geprüft).

B1(M) ist der Rang der a_j⊗η_j, mit Ziel 2v; B1(N) ist derselbe Rang mit den Spalten einer Basis des tatsächlichen N_c, Ziel 2k. Alle Paarprüfungen laufen über die nichtleeren Schnittmengen verschiedener Farben; leere Schnittmengen sind trivial. Die allgemeine Paarbedingung wird getrennt von der Spaltenversion gemessen. W- und U-Ränge sind direkt aus den Eckelementen und Q_j=g_j⊗ρ_j gemessen; alle sechs erfüllen Farbdirektheit, D=3ℓ−dim W, dim U=3m und dim W+ℓ=dim U. Kein Schluss über andere Verfahren.

Bei drei geometrischen Geraden wird T=W₁∩W₂∩W₃ durch Nullräume berechnet und K_ij als RREF-basiertes Komplement von T in W_i∩W_j gewählt. Geprüft wird, dass T und die drei K_ij direkt summieren und die drei W_i exakt rekonstruieren. Jede angegebene Basis ist in den Koordinaten von A. Bei zwei Geraden werden Gleichheit und δ=0 geprüft; bei vier oder mehr wird die gesamte Unterraumanordnung mit Basen, Normalen und Schnittdimensionen ausgegeben. Die gewählte Komplementbasis ist nicht kanonisch.

## 3. Einzelbefunde

### 3x2x13-r64-gf7-g2-small.json

Git-Blob `03861dd1fd9817a639251ce3c42704ca7d5d0311`. GF(7), r=64, ℓ=14, e=2, D=17, Farbränge [8, 9, 8], W=25, U=39, rechter Spannrang=13; δ gesamt=8. Prüfredundanz 25−12=13. Paarspalten: 31/31 bestanden; allgemeine Paarbedingung: 31/31. Maximaler Paarumfang 2.

Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):
```text
4 1 4 4 6 2 3 4 1 6 3 4 1 0
4 2 5 3 5 0 3 5 0 0 2 1 0 1
```

In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.

| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |
|---|---|---:|---:|---:|---|---:|---|
| 1:001 | 4,5,6,11 | 2/2 | 0 | 3/3 | 2/2,1/1,1/1 | 4/4 | K12=[41]; K13=[10]; K23=[]; T=[]; split=ja; δ=dim T: True |
| 1:100 | 1,2,3,10,13 | 2/2 | 1 | 3/4 | 2/2,1/1,2/2 | 4/4 | K12=[]; K13=[10]; K23=[]; T=[41]; split=ja; δ=dim T: True |
| 1:164 | 7,8,9,12,14 | 2/2 | 1 | 3/4 | 2/2,1/1,2/2 | 4/4 | K12=[]; K13=[01]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 2:010 | 1,4,7,11,13,14 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 2:111 | 6,9,10 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 2:133 | 3,8 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[13]; W₂=[13]; gleich V: True; δ=0: True |
| 2:141 | 2,5,12 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[41]; split=ja; δ=dim T: True |
| 3:012 | 2,4,9,11 | 2/2 | 0 | 3/3 | 1/1,2/2,1/1 | 4/4 | K12=[41]; K13=[]; K23=[10]; T=[]; split=ja; δ=dim T: True |
| 3:110 | 1,6,8,12,13 | 2/2 | 1 | 3/4 | 2/2,1/1,2/2 | 4/4 | K12=[]; K13=[01]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 3:144 | 3,5,7,10,14 | 2/2 | 1 | 3/4 | 2/2,2/2,1/1 | 4/4 | K12=[10]; K13=[]; K23=[]; T=[41]; split=ja; δ=dim T: True |

Geraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):

- 1:001: η=100: (4,11) → [10, 01]; η=150: (5) → [12]; η=160: (6) → [10].
- 1:100: η=001: (1,13) → [10, 01]; η=013: (2) → [12]; η=016: (3,10) → [10, 01].
- 1:164: η=105: (7,14) → [10, 01]; η=151: (9) → [10]; η=163: (8,12) → [10, 01].
- 2:010: η=001: (1,13) → [10, 01]; η=100: (4,11) → [10, 01]; η=105: (7,14) → [10, 01].
- 2:111: η=016: (10) → [10]; η=151: (9) → [10]; η=160: (6) → [10].
- 2:133: η=016: (3) → [13]; η=163: (8) → [13].
- 2:141: η=013: (2) → [12]; η=150: (5) → [12]; η=163: (12) → [12].
- 3:012: η=013: (2) → [12]; η=100: (4,11) → [10, 01]; η=151: (9) → [10].
- 3:110: η=001: (1,13) → [10, 01]; η=160: (6) → [10]; η=163: (8,12) → [10, 01].
- 3:144: η=016: (3,10) → [10, 01]; η=105: (7,14) → [10, 01]; η=150: (5) → [12].

Gefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):

- 1:100: τ=(1:100,2:010,3:110), η=001, Terme 1,13, Wτ=[10, 01]; τ=(1:100,2:111,3:144), η=016, Terme 10, Wτ=[10]; τ=(1:100,2:133,3:144), η=016, Terme 3, Wτ=[13]; τ=(1:100,2:141,3:012), η=013, Terme 2, Wτ=[12].
- 1:164: τ=(1:164,2:010,3:144), η=105, Terme 7,14, Wτ=[10, 01]; τ=(1:164,2:111,3:012), η=151, Terme 9, Wτ=[10]; τ=(1:164,2:133,3:110), η=163, Terme 8, Wτ=[13]; τ=(1:164,2:141,3:110), η=163, Terme 12, Wτ=[12].
- 3:110: τ=(1:001,2:111,3:110), η=160, Terme 6, Wτ=[10]; τ=(1:100,2:010,3:110), η=001, Terme 1,13, Wτ=[10, 01]; τ=(1:164,2:133,3:110), η=163, Terme 8, Wτ=[13]; τ=(1:164,2:141,3:110), η=163, Terme 12, Wτ=[12].
- 3:144: τ=(1:001,2:141,3:144), η=150, Terme 5, Wτ=[12]; τ=(1:100,2:111,3:144), η=016, Terme 10, Wτ=[10]; τ=(1:100,2:133,3:144), η=016, Terme 3, Wτ=[13]; τ=(1:164,2:010,3:144), η=105, Terme 7,14, Wτ=[10, 01].

Bei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):

- 1:001: K12=[10], K13=[41], K23=[], T=[]; direkt=True, δ=0, dim T=0.
- 2:010: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 2:111: K12=[], K13=[], K23=[], T=[10]; direkt=True, δ=1, dim T=1.
- 2:141: K12=[], K13=[], K23=[], T=[41]; direkt=True, δ=1, dim T=1.
- 3:012: K12=[41], K13=[10], K23=[], T=[]; direkt=True, δ=0, dim T=0.

Abweichungen:

Keine Abweichung von den hier einschlägigen Vorhersagen.

### 3x2x14-r69-gf3-m7.json

Git-Blob `ceacdc37e6adafd2abd77ea371238392053a6405`. GF(3), r=69, ℓ=15, e=2, D=18, Farbränge [9, 9, 9], W=27, U=42, rechter Spannrang=14; δ gesamt=9. Prüfredundanz 27−13=14. Paarspalten: 43/43 bestanden; allgemeine Paarbedingung: 43/43. Maximaler Paarumfang 2.

Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):
```text
0 1 0 1 1 1 1 1 1 1 0 0 0 0 0
1 0 1 0 1 0 0 0 0 0 1 1 1 1 1
```

In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.

| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |
|---|---|---:|---:|---:|---|---:|---|
| 1:001 | 1,2,3,4,5 | 2/2 | 1 | 4/5 | 1/1,2/2,1/1,1/1 | 4/4 | Paar-Schnitte [1, 0, 0, 1, 1, 0]; Dreier-Schnitte [0, 0, 0, 0] |
| 1:100 | 6,7,8 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 1:102 | 9,10 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[10]; W₂=[10]; gleich V: True; δ=0: True |
| 1:110 | 11,12,13 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[01]; split=ja; δ=dim T: True |
| 1:112 | 14,15 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[01]; W₂=[01]; gleich V: True; δ=0: True |
| 2:010 | 1,2,6,9,11,14 | 2/2 | 2 | 3/6 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 2:101 | 3,12,15 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[01]; split=ja; δ=dim T: True |
| 2:111 | 4,7 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[10]; W₂=[10]; gleich V: True; δ=0: True |
| 2:121 | 5,8,10,13 | 2/2 | 0 | 3/4 | 1/1,1/1,2/2 | 4/4 | K12=[]; K13=[10]; K23=[11]; T=[]; split=ja; δ=dim T: True |
| 3:011 | 1,13,15 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[01]; split=ja; δ=dim T: True |
| 3:012 | 2,8 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[10]; W₂=[10]; gleich V: True; δ=0: True |
| 3:100 | 3,11 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[01]; W₂=[01]; gleich V: True; δ=0: True |
| 3:110 | 4,6,10 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 3:122 | 5,7,9,12,14 | 2/2 | 1 | 4/5 | 1/1,2/2,1/1,1/1 | 4/4 | Paar-Schnitte [1, 0, 0, 1, 1, 0]; Dreier-Schnitte [0, 0, 0, 0] |

Geraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):

- 1:001: η=010: (3) → [01]; η=100: (1,2) → [10, 01]; η=110: (5) → [11]; η=120: (4) → [10].
- 1:100: η=001: (6) → [10]; η=011: (8) → [10]; η=012: (7) → [10].
- 1:102: η=101: (9) → [10]; η=121: (10) → [10].
- 1:110: η=001: (11) → [01]; η=121: (13) → [01]; η=122: (12) → [01].
- 1:112: η=101: (14) → [01]; η=112: (15) → [01].
- 2:010: η=001: (6,11) → [10, 01]; η=100: (1,2) → [10, 01]; η=101: (9,14) → [10, 01].
- 2:101: η=010: (3) → [01]; η=112: (15) → [01]; η=122: (12) → [01].
- 2:111: η=012: (7) → [10]; η=120: (4) → [10].
- 2:121: η=011: (8) → [10]; η=110: (5) → [11]; η=121: (10,13) → [10, 01].
- 3:011: η=100: (1) → [01]; η=112: (15) → [01]; η=121: (13) → [01].
- 3:012: η=011: (8) → [10]; η=100: (2) → [10].
- 3:100: η=001: (11) → [01]; η=010: (3) → [01].
- 3:110: η=001: (6) → [10]; η=120: (4) → [10]; η=121: (10) → [10].
- 3:122: η=012: (7) → [10]; η=101: (9,14) → [10, 01]; η=110: (5) → [11]; η=122: (12) → [01].

Gefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):

- 1:001: τ=(1:001,2:010,3:011), η=100, Terme 1, Wτ=[01]; τ=(1:001,2:010,3:012), η=100, Terme 2, Wτ=[10]; τ=(1:001,2:101,3:100), η=010, Terme 3, Wτ=[01]; τ=(1:001,2:111,3:110), η=120, Terme 4, Wτ=[10]; τ=(1:001,2:121,3:122), η=110, Terme 5, Wτ=[11].
- 2:010: τ=(1:001,2:010,3:011), η=100, Terme 1, Wτ=[01]; τ=(1:001,2:010,3:012), η=100, Terme 2, Wτ=[10]; τ=(1:100,2:010,3:110), η=001, Terme 6, Wτ=[10]; τ=(1:102,2:010,3:122), η=101, Terme 9, Wτ=[10]; τ=(1:110,2:010,3:100), η=001, Terme 11, Wτ=[01]; τ=(1:112,2:010,3:122), η=101, Terme 14, Wτ=[01].
- 2:121: τ=(1:001,2:121,3:122), η=110, Terme 5, Wτ=[11]; τ=(1:100,2:121,3:012), η=011, Terme 8, Wτ=[10]; τ=(1:102,2:121,3:110), η=121, Terme 10, Wτ=[10]; τ=(1:110,2:121,3:011), η=121, Terme 13, Wτ=[01].
- 3:122: τ=(1:001,2:121,3:122), η=110, Terme 5, Wτ=[11]; τ=(1:100,2:111,3:122), η=012, Terme 7, Wτ=[10]; τ=(1:102,2:010,3:122), η=101, Terme 9, Wτ=[10]; τ=(1:110,2:101,3:122), η=122, Terme 12, Wτ=[01]; τ=(1:112,2:010,3:122), η=101, Terme 14, Wτ=[01].

Bei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):

- 1:100: K12=[], K13=[], K23=[], T=[10]; direkt=True, δ=1, dim T=1.
- 1:110: K12=[], K13=[], K23=[], T=[01]; direkt=True, δ=1, dim T=1.
- 2:101: K12=[], K13=[], K23=[], T=[01]; direkt=True, δ=1, dim T=1.
- 3:011: K12=[], K13=[], K23=[], T=[01]; direkt=True, δ=1, dim T=1.
- 3:110: K12=[], K13=[], K23=[], T=[10]; direkt=True, δ=1, dim T=1.

Abweichungen:

Keine Abweichung von den hier einschlägigen Vorhersagen.

### 3x2x15-r74-gf3.json

Git-Blob `88102ae1aea79efbdc39cbff0c668d3175b78c6d`. GF(3), r=74, ℓ=16, e=2, D=19, Farbränge [9, 10, 10], W=29, U=45, rechter Spannrang=15; δ gesamt=10. Prüfredundanz 29−14=15. Paarspalten: 24/24 bestanden; allgemeine Paarbedingung: 24/24. Maximaler Paarumfang 2.

Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):
```text
1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0
0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1
```

In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.

| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |
|---|---|---:|---:|---:|---|---:|---|
| 1:001 | 4,5,6,12,13,14 | 3/2 | 0 | 3/3 | 2/2,2/2,2/2 | 4/6 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: False; **außerhalb 𝔐** |
| 1:100 | 1,2,3,9,10,11 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 1:102 | 7,8,15,16 | 2/2 | 0 | 2/2 | 2/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: True |
| 2:010 | 1,4,7,9,12,15 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 2:111 | 3,6,11,14 | 2/2 | 0 | 2/2 | 2/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: True |
| 2:121 | 2,5,8,10,13,16 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 3:012 | 2,4,10,12 | 2/2 | 0 | 2/2 | 2/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: True |
| 3:110 | 1,6,8,9,14,16 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 3:122 | 3,5,7,11,13,15 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |

Geraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):

- 1:001: η=100: (4,12) → [10, 01]; η=110: (5,13) → [10, 01]; η=120: (6,14) → [10, 01].
- 1:100: η=001: (1,9) → [10, 01]; η=011: (2,10) → [10, 01]; η=012: (3,11) → [10, 01].
- 1:102: η=101: (7,15) → [10, 01]; η=121: (8,16) → [10, 01].
- 2:010: η=001: (1,9) → [10, 01]; η=100: (4,12) → [10, 01]; η=101: (7,15) → [10, 01].
- 2:111: η=012: (3,11) → [10, 01]; η=120: (6,14) → [10, 01].
- 2:121: η=011: (2,10) → [10, 01]; η=110: (5,13) → [10, 01]; η=121: (8,16) → [10, 01].
- 3:012: η=011: (2,10) → [10, 01]; η=100: (4,12) → [10, 01].
- 3:110: η=001: (1,9) → [10, 01]; η=120: (6,14) → [10, 01]; η=121: (8,16) → [10, 01].
- 3:122: η=012: (3,11) → [10, 01]; η=101: (7,15) → [10, 01]; η=110: (5,13) → [10, 01].

Gefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):

Keine.

Bei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):

- 1:001: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=0, dim T=2.
- 1:100: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 2:010: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 2:121: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 3:110: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 3:122: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.

Abweichungen:

- 1:001: Terme 4,5,6,12,13,14; Basis N_c=[111000, 020110, 010001]; Basis M|_c=[111000, 000111]. Strikte Inklusion.
- 1:001, Terme 4,5,6,12,13,14: k=3, v=2, δ=0; Geradenränge=[2, 2, 2], Spaltenanzahlen=[2, 2, 2]; dim Dreifachschnitt=2.

### 3x2x16-r79-gf3.json

Git-Blob `7aba0ea021324b9ed4aa5e9d02b24621a3e57b77`. GF(3), r=79, ℓ=17, e=2, D=20, Farbränge [10, 10, 11], W=31, U=48, rechter Spannrang=16; δ gesamt=11. Prüfredundanz 31−15=16. Paarspalten: 23/26 bestanden; allgemeine Paarbedingung: 26/26. Maximaler Paarumfang 3.

Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):
```text
1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0
0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 0
```

In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.

| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |
|---|---|---:|---:|---:|---|---:|---|
| 1:001 | 4,5,6,12,13,14,17 | 3/2 | 1 | 3/4 | 3/2,2/2,2/2 | 4/6 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: False; **außerhalb 𝔐**; **abhängige Spalten auf geometrischer Gerade** |
| 1:100 | 1,2,3,9,10,11 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 1:102 | 7,8,15,16 | 2/2 | 0 | 2/2 | 2/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: True |
| 2:010 | 1,4,7,9,12,15,17 | 3/2 | 1 | 3/4 | 2/2,3/2,2/2 | 4/6 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: False; **außerhalb 𝔐**; **abhängige Spalten auf geometrischer Gerade** |
| 2:111 | 3,6,11,14 | 2/2 | 0 | 2/2 | 2/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: True |
| 2:121 | 2,5,8,10,13,16 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 3:011 | 17 | 0/0 | 1 | 1/1 | 1/0 | 0/0 | Paar-Schnitte []; **abhängige Spalten auf geometrischer Gerade** |
| 3:012 | 2,4,10,12 | 2/2 | 0 | 2/2 | 2/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: True |
| 3:110 | 1,6,8,9,14,16 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 3:122 | 3,5,7,11,13,15 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |

Geraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):

- 1:001: η=100: (4,12,17) → [10, 01]; η=110: (5,13) → [10, 01]; η=120: (6,14) → [10, 01].
- 1:100: η=001: (1,9) → [10, 01]; η=011: (2,10) → [10, 01]; η=012: (3,11) → [10, 01].
- 1:102: η=101: (7,15) → [10, 01]; η=121: (8,16) → [10, 01].
- 2:010: η=001: (1,9) → [10, 01]; η=100: (4,12,17) → [10, 01]; η=101: (7,15) → [10, 01].
- 2:111: η=012: (3,11) → [10, 01]; η=120: (6,14) → [10, 01].
- 2:121: η=011: (2,10) → [10, 01]; η=110: (5,13) → [10, 01]; η=121: (8,16) → [10, 01].
- 3:011: η=100: (17) → [].
- 3:012: η=011: (2,10) → [10, 01]; η=100: (4,12) → [10, 01].
- 3:110: η=001: (1,9) → [10, 01]; η=120: (6,14) → [10, 01]; η=121: (8,16) → [10, 01].
- 3:122: η=012: (3,11) → [10, 01]; η=101: (7,15) → [10, 01]; η=110: (5,13) → [10, 01].

Gefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):

- 1:001: τ=(1:001,2:010,3:011), η=100, Terme 17, Wτ=[]; τ=(1:001,2:010,3:012), η=100, Terme 4,12, Wτ=[10, 01]; τ=(1:001,2:111,3:110), η=120, Terme 6,14, Wτ=[10, 01]; τ=(1:001,2:121,3:122), η=110, Terme 5,13, Wτ=[10, 01].
- 2:010: τ=(1:001,2:010,3:011), η=100, Terme 17, Wτ=[]; τ=(1:001,2:010,3:012), η=100, Terme 4,12, Wτ=[10, 01]; τ=(1:100,2:010,3:110), η=001, Terme 1,9, Wτ=[10, 01]; τ=(1:102,2:010,3:122), η=101, Terme 7,15, Wτ=[10, 01].

Bei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):

- 1:100: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 2:121: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 3:110: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 3:122: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.

Abweichungen:

- Paar 1:001, 2:010: Terme 4,12,17, Spalten [10, 01, 00], Rang 2 statt 3. Allgemeine Paarbedingung besteht.
- Paar 1:001, 3:011: Terme 17, Spalten [00], Rang 0 statt 1. Allgemeine Paarbedingung besteht.
- Paar 2:010, 3:011: Terme 17, Spalten [00], Rang 0 statt 1. Allgemeine Paarbedingung besteht.
- 1:001: Terme 4,5,6,12,13,14,17; Basis N_c=[1110000, 0001110, 0200001]; Basis M|_c=[1110000, 0001110]. Strikte Inklusion.
- 2:010: Terme 1,4,7,9,12,15,17; Basis N_c=[1110000, 0001110, 0001101]; Basis M|_c=[1110000, 0001110]. Strikte Inklusion.
- 1:001, Terme 4,5,6,12,13,14,17: k=3, v=2, δ=1; Geradenränge=[2, 2, 2], Spaltenanzahlen=[3, 2, 2]; dim Dreifachschnitt=2.
- 2:010, Terme 1,4,7,9,12,15,17: k=3, v=2, δ=1; Geradenränge=[2, 2, 2], Spaltenanzahlen=[2, 3, 2]; dim Dreifachschnitt=2.

### 3x2x16-r79-gf2.json

Git-Blob `3dbe585a80a448dc1689a49288b8f0ce3579bd9a`. GF(2), r=79, ℓ=17, e=2, D=20, Farbränge [11, 11, 9], W=31, U=48, rechter Spannrang=16; δ gesamt=11. Prüfredundanz 31−15=16. Paarspalten: 36/36 bestanden; allgemeine Paarbedingung: 36/36. Maximaler Paarumfang 2.

Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):
```text
1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0
0 1 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1
```

In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.

| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |
|---|---|---:|---:|---:|---|---:|---|
| 1:010 | 4,5,6,12,13,14 | 2/2 | 2 | 2/4 | 3/2,3/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: False; **abhängige Spalten auf geometrischer Gerade** |
| 1:100 | 1,2,3,10,11 | 2/2 | 1 | 2/4 | 3/2,2/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: False; **abhängige Spalten auf geometrischer Gerade** |
| 1:110 | 7,8,9,15,16,17 | 2/2 | 2 | 2/4 | 2/2,4/2 | 4/4 | W₁=[10, 01]; W₂=[10, 01]; gleich V: True; δ=0: False; **abhängige Spalten auf geometrischer Gerade** |
| 2:001 | 11,14,17 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[01]; split=ja; δ=dim T: True |
| 2:011 | 2,5,8,12,15 | 2/2 | 1 | 3/3 | 1/1,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[10]; T=[11]; split=ja; δ=dim T: True |
| 2:101 | 1,4,7,10,13,16 | 2/2 | 2 | 3/3 | 2/2,2/2,2/2 | 4/4 | K12=[]; K13=[]; K23=[]; T=[10, 01]; split=ja; δ=dim T: True |
| 2:111 | 3,6,9 | 1/1 | 1 | 3/3 | 1/1,1/1,1/1 | 2/2 | K12=[]; K13=[]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 3:001 | 1,5,9,10,12 | 2/2 | 1 | 3/3 | 2/2,2/2,1/1 | 4/4 | K12=[01]; K13=[]; K23=[]; T=[10]; split=ja; δ=dim T: True |
| 3:011 | 3,7,14,16 | 2/2 | 0 | 3/3 | 1/1,1/1,2/2 | 4/4 | K12=[]; K13=[10]; K23=[01]; T=[]; split=ja; δ=dim T: True |
| 3:101 | 6,8,11,15 | 2/2 | 0 | 3/3 | 1/1,1/1,2/2 | 4/4 | K12=[]; K13=[01]; K23=[10]; T=[]; split=ja; δ=dim T: True |
| 3:111 | 2,4,13,17 | 2/2 | 0 | 3/3 | 1/1,2/2,1/1 | 4/4 | K12=[11]; K13=[]; K23=[01]; T=[]; split=ja; δ=dim T: True |

Geraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):

- 1:010: η=100: (5,12,14) → [10, 01]; η=101: (4,6,13) → [10, 01].
- 1:100: η=010: (1,10,11) → [10, 01]; η=011: (2,3) → [10, 01].
- 1:110: η=110: (9,17) → [10, 01]; η=111: (7,8,15,16) → [10, 01].
- 2:001: η=010: (11) → [01]; η=100: (14) → [01]; η=110: (17) → [01].
- 2:011: η=011: (2) → [11]; η=100: (5,12) → [10, 01]; η=111: (8,15) → [10, 01].
- 2:101: η=010: (1,10) → [10, 01]; η=101: (4,13) → [10, 01]; η=111: (7,16) → [10, 01].
- 2:111: η=011: (3) → [10]; η=101: (6) → [10]; η=110: (9) → [10].
- 3:001: η=010: (1,10) → [10, 01]; η=100: (5,12) → [10, 01]; η=110: (9) → [10].
- 3:011: η=011: (3) → [10]; η=100: (14) → [01]; η=111: (7,16) → [10, 01].
- 3:101: η=010: (11) → [01]; η=101: (6) → [10]; η=111: (8,15) → [10, 01].
- 3:111: η=011: (2) → [11]; η=101: (4,13) → [10, 01]; η=110: (17) → [01].

Gefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):

- 1:010: τ=(1:010,2:001,3:011), η=100, Terme 14, Wτ=[01]; τ=(1:010,2:011,3:001), η=100, Terme 5,12, Wτ=[10, 01]; τ=(1:010,2:101,3:111), η=101, Terme 4,13, Wτ=[10, 01]; τ=(1:010,2:111,3:101), η=101, Terme 6, Wτ=[10].
- 1:100: τ=(1:100,2:001,3:101), η=010, Terme 11, Wτ=[01]; τ=(1:100,2:011,3:111), η=011, Terme 2, Wτ=[11]; τ=(1:100,2:101,3:001), η=010, Terme 1,10, Wτ=[10, 01]; τ=(1:100,2:111,3:011), η=011, Terme 3, Wτ=[10].
- 1:110: τ=(1:110,2:001,3:111), η=110, Terme 17, Wτ=[01]; τ=(1:110,2:011,3:101), η=111, Terme 8,15, Wτ=[10, 01]; τ=(1:110,2:101,3:011), η=111, Terme 7,16, Wτ=[10, 01]; τ=(1:110,2:111,3:001), η=110, Terme 9, Wτ=[10].

Bei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):

- 2:001: K12=[], K13=[], K23=[], T=[01]; direkt=True, δ=1, dim T=1.
- 2:011: K12=[], K13=[10], K23=[], T=[11]; direkt=True, δ=1, dim T=1.
- 2:101: K12=[], K13=[], K23=[], T=[10, 01]; direkt=True, δ=2, dim T=2.
- 2:111: K12=[], K13=[], K23=[], T=[10]; direkt=True, δ=1, dim T=1.
- 3:001: K12=[01], K13=[], K23=[], T=[10]; direkt=True, δ=1, dim T=1.
- 3:011: K12=[], K13=[01], K23=[10], T=[]; direkt=True, δ=0, dim T=0.
- 3:101: K12=[], K13=[10], K23=[01], T=[]; direkt=True, δ=0, dim T=0.
- 3:111: K12=[11], K13=[01], K23=[], T=[]; direkt=True, δ=0, dim T=0.

Abweichungen:

- 1:010, Terme 4,5,6,12,13,14: k=2, v=2, δ=2; Geradenränge=[2, 2], Spaltenanzahlen=[3, 3]; Zwei geometrische Geraden, δ ist nicht null.
- 1:100, Terme 1,2,3,10,11: k=2, v=2, δ=1; Geradenränge=[2, 2], Spaltenanzahlen=[3, 2]; Zwei geometrische Geraden, δ ist nicht null.
- 1:110, Terme 7,8,9,15,16,17: k=2, v=2, δ=2; Geradenränge=[2, 2], Spaltenanzahlen=[2, 4]; Zwei geometrische Geraden, δ ist nicht null.

### 3x2x27-r133-gf7-g2.json

Git-Blob `91ccdaa6605ed9e7c573cfee57b31e0c26b8e3d1`. GF(7), r=133, ℓ=29, e=4, D=35, Farbränge [17, 18, 17], W=52, U=81, rechter Spannrang=27; δ gesamt=17. Prüfredundanz 52−25=27. Paarspalten: 31/31 bestanden; allgemeine Paarbedingung: 31/31. Maximaler Paarumfang 4.

Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):
```text
0 0 6 6 1 6 4 5 4 3 5 4 2 5 6 6 3 3 0 5 4 1 5 0 1 1 0 0 0
1 1 1 4 0 1 0 3 0 4 4 6 6 3 4 4 4 0 4 1 6 1 6 2 4 0 1 0 0
6 0 4 0 4 4 5 5 5 3 4 5 3 4 1 1 3 2 4 5 5 3 1 0 1 0 0 1 0
0 6 2 4 6 5 5 1 0 2 0 0 6 4 0 0 6 5 0 0 2 3 2 5 3 0 0 0 1
```

In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.

| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |
|---|---|---:|---:|---:|---|---:|---|
| 1:001 | 4,5,6,13,14,15,22,23,24,28 | 4/4 | 2 | 3/4 | 3/3,4/4,3/3 | 8/8 | K12=[0100]; K13=[]; K23=[6100]; T=[0310, 5101]; split=ja; δ=dim T: True |
| 1:100 | 1,2,3,10,11,12,19,20,21 | 4/4 | 1 | 3/3 | 3/3,3/3,3/3 | 8/8 | K12=[0100]; K13=[0410]; K23=[5610]; T=[5511]; split=ja; δ=dim T: True |
| 1:152 | 7,8,9,16,17,18,25,26,27,29 | 4/4 | 2 | 3/4 | 3/3,3/3,4/4 | 8/8 | K12=[]; K13=[1100]; K23=[0100]; T=[5310, 0401]; split=ja; δ=dim T: True |
| 2:010 | 1,4,7,10,13,19,22,25 | 3/3 | 2 | 3/3 | 3/3,3/3,2/2 | 6/6 | K12=[0100]; K13=[]; K23=[]; T=[0510, 5201]; split=ja; δ=dim T: True |
| 2:112 | 15,16 | 1/1 | 0 | 2/2 | 1/1,1/1 | 2/2 | W₁=[1360]; W₂=[1360]; gleich V: True; δ=0: True |
| 2:113 | 3,6,9,12,18,21,24,27 | 3/3 | 2 | 3/3 | 3/3,3/3,2/2 | 6/6 | K12=[0100]; K13=[]; K23=[]; T=[5510, 0601]; split=ja; δ=dim T: True |
| 2:131 | 2,5,8,11,14,17,20,23,26,28,29 | 4/4 | 3 | 3/3 | 3/3,4/4,4/4 | 8/8 | K12=[]; K13=[]; K23=[1000]; T=[6100, 4010, 6001]; split=ja; δ=dim T: True |
| 3:015 | 2,4,9,11,13,18,20,22,27 | 4/4 | 1 | 3/3 | 3/3,3/3,3/3 | 8/8 | K12=[0410]; K13=[5610]; K23=[0100]; T=[5511]; split=ja; δ=dim T: True |
| 3:110 | 1,6,8,10,15,17,19,24,26,29 | 4/4 | 2 | 3/4 | 3/3,3/3,4/4 | 8/8 | K12=[]; K13=[0100]; K23=[6100]; T=[0310, 5101]; split=ja; δ=dim T: True |
| 3:132 | 3,5,7,12,14,16,21,23,25,28 | 4/4 | 2 | 3/4 | 3/3,3/3,4/4 | 8/8 | K12=[]; K13=[0100]; K23=[1100]; T=[5310, 0401]; split=ja; δ=dim T: True |

Geraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):

- 1:001: η=100: (4,13,22) → [1003, 0100, 0010]; η=120: (5,14,23,28) → [1000, 0100, 0010, 0001]; η=160: (6,15,24) → [1006, 0106, 0013].
- 1:100: η=001: (1,10,19) → [1003, 0100, 0010]; η=012: (3,12,21) → [1030, 0100, 0001]; η=014: (2,11,20) → [1006, 0106, 0014].
- 1:152: η=103: (7,16,25) → [1005, 0102, 0014]; η=114: (9,18,27) → [1030, 0100, 0001]; η=162: (8,17,26,29) → [1000, 0100, 0010, 0001].
- 2:010: η=001: (1,10,19) → [1003, 0100, 0010]; η=100: (4,13,22) → [1003, 0100, 0010]; η=103: (7,25) → [1033, 0130].
- 2:112: η=103: (16) → [1360]; η=160: (15) → [1360].
- 2:113: η=012: (3,12,21) → [1030, 0100, 0001]; η=114: (9,18,27) → [1030, 0100, 0001]; η=160: (6,24) → [1031, 0106].
- 2:131: η=014: (2,11,20) → [1006, 0106, 0014]; η=120: (5,14,23,28) → [1000, 0100, 0010, 0001]; η=162: (8,17,26,29) → [1000, 0100, 0010, 0001].
- 3:015: η=014: (2,11,20) → [1006, 0106, 0014]; η=100: (4,13,22) → [1003, 0100, 0010]; η=114: (9,18,27) → [1030, 0100, 0001].
- 3:110: η=001: (1,10,19) → [1003, 0100, 0010]; η=160: (6,15,24) → [1006, 0106, 0013]; η=162: (8,17,26,29) → [1000, 0100, 0010, 0001].
- 3:132: η=012: (3,12,21) → [1030, 0100, 0001]; η=103: (7,16,25) → [1005, 0102, 0014]; η=120: (5,14,23,28) → [1000, 0100, 0010, 0001].

Gefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):

- 1:001: τ=(1:001,2:010,3:015), η=100, Terme 4,13,22, Wτ=[1003, 0100, 0010]; τ=(1:001,2:112,3:110), η=160, Terme 15, Wτ=[1360]; τ=(1:001,2:113,3:110), η=160, Terme 6,24, Wτ=[1031, 0106]; τ=(1:001,2:131,3:132), η=120, Terme 5,14,23,28, Wτ=[1000, 0100, 0010, 0001].
- 1:152: τ=(1:152,2:010,3:132), η=103, Terme 7,25, Wτ=[1033, 0130]; τ=(1:152,2:112,3:132), η=103, Terme 16, Wτ=[1360]; τ=(1:152,2:113,3:015), η=114, Terme 9,18,27, Wτ=[1030, 0100, 0001]; τ=(1:152,2:131,3:110), η=162, Terme 8,17,26,29, Wτ=[1000, 0100, 0010, 0001].
- 3:110: τ=(1:001,2:112,3:110), η=160, Terme 15, Wτ=[1360]; τ=(1:001,2:113,3:110), η=160, Terme 6,24, Wτ=[1031, 0106]; τ=(1:100,2:010,3:110), η=001, Terme 1,10,19, Wτ=[1003, 0100, 0010]; τ=(1:152,2:131,3:110), η=162, Terme 8,17,26,29, Wτ=[1000, 0100, 0010, 0001].
- 3:132: τ=(1:001,2:131,3:132), η=120, Terme 5,14,23,28, Wτ=[1000, 0100, 0010, 0001]; τ=(1:100,2:113,3:132), η=012, Terme 3,12,21, Wτ=[1030, 0100, 0001]; τ=(1:152,2:010,3:132), η=103, Terme 7,25, Wτ=[1033, 0130]; τ=(1:152,2:112,3:132), η=103, Terme 16, Wτ=[1360].

Bei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):

- 1:100: K12=[0100], K13=[0410], K23=[5610], T=[5511]; direkt=True, δ=1, dim T=1.
- 2:010: K12=[0100], K13=[], K23=[], T=[0510, 5201]; direkt=True, δ=2, dim T=2.
- 2:113: K12=[], K13=[], K23=[0100], T=[5510, 0601]; direkt=True, δ=2, dim T=2.
- 2:131: K12=[], K13=[1000], K23=[], T=[6100, 4010, 6001]; direkt=True, δ=3, dim T=3.
- 3:015: K12=[0410], K13=[0100], K23=[5610], T=[5511]; direkt=True, δ=1, dim T=1.

Abweichungen:

Keine Abweichung von den hier einschlägigen Vorhersagen.

## 4. Einordnung der Abweichungen

**GF(3), 74 Produkte:** am Punkt 1:001 (Terme 4,5,6,12,13,14) ist k=3, v=2. Die drei W_i sind jeweils K² und haben Dreifachschnitt der Dimension 2, aber der tatsächliche δ ist 0. Die Kanten-/Triadenzerlegung selbst stimmt. Das ist eine Abweichung bei unbedingter Anwendung des Punktsatzes, kein Gegenbeispiel zur auf 𝔐 eingeschränkten Version.

**GF(3), 79 Produkte:** der Verbindungsterm 17 hat Gewichtsspalte 00. An 1:001 und 2:010 ist k=3 statt v=2. Das Paar (1:001,2:010) enthält 4,12,17 mit Rang 2; die zwei anderen Paare des Verbindungsterms haben Rang 0 bei Umfang 1. Die allgemeine Paarbedingung bleibt wahr. An 1:001 und 2:010 ergeben die drei geometrischen Geraden jeweils W_i=K², also dim Dreifachschnitt=2, aber δ=1. Die Geradenspalten sind nicht sämtlich unabhängig.

**GF(2), 79 Produkte:** Klasse 𝔐 gilt. An den drei Punkten der ersten Farbe liegen je vier gefärbte Tripel auf lediglich zwei geometrischen Geraden. Die Geraden tragen zusammen 6,5,6 Terme, jeweils mit Rängen 2 und 2; δ=2,1,2. Bei 1:010 zum Beispiel sind die zwei Gruppen {5,12,14} und {4,6,13} (siehe exakte Normalenliste oben); jede hat Rang 2 statt 3. Somit verletzt die geometrische Zusammenfassung die Voraussetzung „Spalten je Gerade unabhängig“. Für gefärbte Tripel sind die Spalten unabhängig; deren Normalen müssen aber nicht verschieden sein. Die pauschale Folgerung in Fables §3, jeder binäre Block in 𝔐 bestehe lokal nur aus Kanten und Triaden, trifft als Aussage über geometrische Geraden nicht auf diesen Kern zu. Der bedingte Punktsatz wird dadurch nicht widerlegt. Die lokalen Vier-Tripel-Typen und ihre Normalen sind oben vollständig aufgeführt.

## 5. T2 – G2 mit m=27 über GF(7)

W_τ in der oben ausgegebenen Gewichtsbasis (RREF-Basen):

| τ | Terme | dim | Basis Wτ |
|---|---|---:|---|
| 1:001, 2:010, 3:015 | 4,13,22 | 3 | [1003, 0100, 0010] |
| 1:001, 2:112, 3:110 | 15 | 1 | [1360] |
| 1:001, 2:113, 3:110 | 6,24 | 2 | [1031, 0106] |
| 1:001, 2:131, 3:132 | 5,14,23,28 | 4 | [1000, 0100, 0010, 0001] |
| 1:100, 2:010, 3:110 | 1,10,19 | 3 | [1003, 0100, 0010] |
| 1:100, 2:113, 3:132 | 3,12,21 | 3 | [1030, 0100, 0001] |
| 1:100, 2:131, 3:015 | 2,11,20 | 3 | [1006, 0106, 0014] |
| 1:152, 2:010, 3:132 | 7,25 | 2 | [1033, 0130] |
| 1:152, 2:112, 3:132 | 16 | 1 | [1360] |
| 1:152, 2:113, 3:015 | 9,18,27 | 3 | [1030, 0100, 0001] |
| 1:152, 2:131, 3:110 | 8,17,26,29 | 4 | [1000, 0100, 0010, 0001] |

Für jedes a in einer Basis von Wτ und jedes b in einer Basis seines Annihilators wird die lineare Gleichung bᵀXa=0 in den 16 Matrixkoeffizienten aufgestellt. Rang des Systems 15, Nullraumdimension 1. Basis (zeilenweise Matrixkoeffizienten) ist I₄. Das Skript kontrolliert außerdem I₄ ∈ Algebra und multiplikative Abgeschlossenheit der Basisprodukte.

Vollständige Enumeration von 7 Elementen: genau 2 Idempotente, 0 und I₄. Kein nichttriviales Idempotent. Damit im Sinne des von Fable vorgegebenen T2-Kriteriums kein Zerfall dieser Unterraumanordnung, insbesondere keine verkleidete direkte Summe der beiden Blöcke m=13 und m=14. Keine Behauptung über andere Darstellungen oder andere Tensoralgorithmen.

## 6. Reproduktion und Abbruch

Python 3, nur Standardbibliothek. `check.py` enthält sämtliche Rang- und Nullraumrechnungen, `report.py` erzeugt diese Tabellen. `cores.txt` enthält die am Commit extrahierten Eingabefaktoren und Git-Blob-SHAs; `source-fnv.txt` die separat ermittelten Zeilenfingerabdrücke. `raw.txt` ist die unveränderte Konsolenausgabe. Optional `--json-dir PFAD` liest die sechs Originaldateien selbst, prüft die Git-Blob-SHAs und wählt die (2,2)-Terme durch Rang aus. Ohne Originaldateien sind alle beauftragten lokalen Rechnungen anhand des kompakten Eingangs reproduzierbar.

```sh
python check.py --report nachgerechnet.md
# alternativ mit den sechs Originaldateien:
python check.py --json-dir /pfad/zu/pappus --report nachgerechnet.md
```

Abbruch nach vollständigem T1 an allen sechs und unmittelbar anschließbarem T2. Die Entscheidung, sowohl geometrische Geraden als auch gefärbte Tripel auszugeben und die allgemeine Paarbedingung getrennt zu prüfen, wurde zur Klärung der Voraussetzungen getroffen. Kein neuer Beweis, kein Lean, keine Änderung im Repo.
