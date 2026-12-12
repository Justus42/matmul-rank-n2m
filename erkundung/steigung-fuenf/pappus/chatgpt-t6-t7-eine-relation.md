Außerhalb der Stufen, ungeprüft, kein Status.

# T6/T7 – Richtungsschnitte, Kollaps und minimale Q-Träger

**Gerechnet, 12.12.2026.** T6 an allen zwölf ausdrücklich genannten x=1-Kernen (neun Primkörperzeugen ungerader Charakteristik, drei GF(2)-Orbitrepräsentanten) und T7 an der einen genannten Positivkontrolle abgeschlossen. Keine neue Geometriesuche, keine Lean-Arbeit, keine Repo-Änderung.

**Ergebnis:** 12/12 Negativzeugen haben genau eine Richtung mit lokalem Kollapsverlust b+1. 0/12 halten alle Kollapsbudgets ein. In allen zwölf ist der durch einzelne Löschungen bestimmte inklusionsminimale x=1-Teilkern exakt der Q-Träger und zugleich das Komplement der budgetverletzenden Richtung. T7 bestätigt beide vorhergesagten Schlupfformräume vollständig. Kein zweiter budgetunsichtbarer Mechanismus in diesen Daten.

## 1. Lesestand und Verfahren

Repo [Justus42/matmul-rank-n2m, Commit 508b0cc0781dd7a33e5f7b7960ccdbc4ef3ecfc1](https://github.com/Justus42/matmul-rank-n2m/commit/508b0cc0781dd7a33e5f7b7960ccdbc4ef3ecfc1). Gelesen: `erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md` §§1–4, 7 (T6/T7), auch §5 zum F₂-Vergleich; sämtliche elf angeforderten JSON-Dateien am Commit. Die zehn Einzeldateien wurden zusätzlich mit den lokalen Kopien per Git-Blob-SHA abgeglichen (alle identisch). Die drei F₂-Orbits wurden aus dem gelesenen JSON in eine lokale, inhaltlich gleiche, neu serialisierte Datei übernommen; deren ursprüngliche Blob-SHA lautet `e07ed271fae049187c45c9216b8af8497821471d` (keine Bytegleichheit behauptet). Gezählt werden Orbitrepräsentanten, nicht die 588 Realisierungen. Die im Fable-Auftrag zusätzlich erwähnten 329+26 lokalen Kandidaten und weiteren 64er sind nicht Teil der hier ausdrücklich eingegrenzten Liste.

Skript `t6t7.py`, Python 3, nur Standardbibliothek; sämtliche Rechnungen modulo p, keine numerische Toleranz. Termindizes ab 0, Farben 1–3. Richtungen werden durch die erste Nichtnullkoordinate 1 normiert. Färbung ist Bestandteil der Punktidentität. Rahmen g,h sind durch g+h=z (der gespeicherte dritte Eckpunkt) skaliert, η=g×h (nicht nochmals normiert). Eckzeilen sind σ_t, −ρ_t, ρ_t−σ_t; Q_t=g_t⊗ρ_t.

Für S=Ω\T wird jeder lokale Fächercode **verkürzt**, nicht bloß auf S projiziert: β wird auf den gelöschten Gewichtsspalten annihiliert; β·a_t liefert den verbleibenden Code. Aus dessen Rang folgen D(S), e(S)=2−rk(A|T), σ_f=2|S|−2D(S)+3e(S). Die Schlupfformgleichungen sind Σ_c λ_{t,c}=0 und Σ_t n_t λ_{t,c}η_t=0 für jede lokale Codebasis n. Ihre Nullität ist s; x=s−σ_f. Unabhängig davon werden N, K³⊗N, W und Q im formalen Raum konstruiert und direkt durch modulare Elimination geprüft: x=4|S|−D−dim(W+Q). Auch tatsächliche Fächerdimensionen und alle rechten Termränge werden überprüft (D_ist=D, minimaler Termrang 2). Die Q-Relation wird durch Projektion des vollständigen Relationsraums auf die Q-Koeffizienten bestimmt und direkt durch Zugehörigkeit zu W modulo K³⊗N nachgeprüft.

Kollaps: Jede lokale Schlupfform mit Träger auf einem Doppeltripel bzw. auf zwei Ecken eines Paars mit genau zwei gemeinsamen farbigen Punkten wird direkt aus dem Gleichungssystem berechnet. Für unabhängige Spalten prüft das Skript Satz C (Doppeltripel max(0,j−1), Paar 1 genau bei zwei geschnittenen Punkten). In zwei Negativzeugen gibt es außerdem ein bereits paralleles Paar. Deshalb sind in den Tabellen L_C (reiner Kollaps auf unabhängigen Spalten) und L_all (einschließlich bereits vorhandener Abhängigkeit) getrennt. Für das parallele Paar gilt allgemein dim=|Γ|−rk(A|Γ)+dim(W_Γ∩V_c^T∩V_d^T)=1. Alle Γ haben höchstens zwei Terme. Die Dimensionen werden als Rang der vereinigten lokalen Schlupfformen berechnet, nicht blind addiert. Zusätzlich prüft das Skript die maximal termdisjunkte Summe; in sämtlichen Tabellen stimmt diese mit L_all und der rohen Summe überein.

Minimalisierung: In aufsteigender Termreihenfolge jeweils den ersten Term löschen, dessen Entfernung x=1 belässt; wiederholen bis keine weitere Einzellöschung möglich ist. Satz A macht das inklusionsminimal. Alle Endlöschungen werden auch im direkten formalen Quotienten erneut mit x=0 bestätigt. Der minimale Kern hat in allen Fällen dieselbe normierte Q-Relation wie der Gesamtkern, auf den verbleibenden Termen.

## 2. Zusammenfassung T6

| Kern | kritische Richtung | k | p | b | L_C | x(S) | minimaler Q-Träger |
|---|---|---:|---:|---:|---:|---:|---|
| erweitert-best-11-12 | (0,1) | 7 | 9 | 1 | 2 | 1 | {0, 3, 7, 9, 10} |
| erweitert-best-11-13 | (0,1) | 8 | 10 | 1 | 2 | 1 | {0, 2, 3, 11, 12} |
| erweitert-best-13-12 | (1,0) | 7 | 9 | 1 | 2 | 1 | {0, 2, 6, 7, 11} |
| erweitert-best-13-13 | (1,0) | 8 | 10 | 1 | 2 | 1 | {1, 5, 6, 7, 9} |
| erweitert-best-7-12 | (1,0) | 7 | 9 | 1 | 2 | 1 | {1, 2, 3, 4, 6} |
| erweitert-best-7-13 | (0,1) | 8 | 10 | 1 | 2 | 1 | {0, 2, 4, 5, 7} |
| unter-14-best-11-13-1102 | (1,8) | 7 | 10 | 3 | 4 | 1 | {0, 2, 5, 9, 10, 11} |
| unter-14-best-13-13-1303 | (1,10) | 8 | 10 | 1 | 2 | 1 | {0, 1, 3, 9, 11} |
| unter-14-best-7-13-701 | (1,1) | 8 | 10 | 1 | 2 | 1 | {0, 1, 2, 4, 10} |
| F2-Orbit 0 | (1,0) | 6 | 9 | 3 | 4 | 1 | {5, 6, 7, 8, 10, 11, 12, 13} |
| F2-Orbit 1 | (1,0) | 6 | 10 | 5 | 6 | 1 | {4, 5, 6, 7, 9, 10, 11, 12} |
| F2-Orbit 2 | (1,0) | 6 | 10 | 5 | 6 | 1 | {4, 5, 6, 7, 9, 10, 11, 12} |

- 8/12: b=1, L_C=2 (je ein ganz kollabiertes Doppeltripel; jeweils fünf Terme im minimalen Kern).
- 1/12: b=3, L_C=4 über GF(11), zwei ganz kollabierte Doppeltripel; sechs Terme im minimalen Kern.
- 3/12: GF(2), b=3 bzw. 5, L_C=4 bzw. 6; jeweils acht Terme im minimalen Kern.
- 12/12: ein Richtungsbudget verletzt; 0/12: alle Richtungsbudgets eingehalten und dennoch x=1. Auf allen übrigen Richtungsschnitten x(S)=0.

Nicht alle kritischen Richtungen sind straff (b=1): der alte GF(11)-Kern und alle drei F₂-Orbits haben b=3 oder 5. Die Kollapsvorhersage ist trotzdem richtig; die engere Beschreibung „dominante straffe Richtung“ erfasst nur acht der zwölf Fälle.

## 3. T6 – Einzelkern-Tabellen

L_C = Kollapsverlust Satz C bei unabhängigen Spalten; L_all = Rang aller lokalen Paar-/Tripelformen einschließlich paralleler Spalten; s = gesamte Schlupfformdimension des Komplements. b = formales σ_f(S). Fett markiert ist jeweils die budgetverletzende Richtung.

### erweitert-best-11-12

GF(11), ℓ=12, e=2, D=15, m=11, dim W=21, dim U=32, x=1, s(Ω)=1; Farbränge (7,7,7).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **(0,1)** | {1, 2, 4, 5, 6, 8, 11} | 7 | 9 | 1 | 2 | 2 | 2 | 1 | D{0, 9}:2 |
| (1,0) | {0} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,2) | {3, 7} | 2 | 5 | 3 | 1 | 1 | 3 | 0 | D{0, 9}:1 |
| (1,6) | {9} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,10) | {10} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (1,2,4,5,6,8,11). Minimaler Teilkern C={0, 3, 7, 9, 10}=S_(0,1)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,0,0,2,0,0,0,9,0,1,10,0)`; auf C: `(1,2,9,1,10)` (erste Nichtnullkoordinate 1).

### erweitert-best-11-13

GF(11), ℓ=13, e=2, D=16, m=12, dim W=23, dim U=35, x=1, s(Ω)=1; Farbränge (7,8,8).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **(0,1)** | {1, 4, 5, 6, 7, 8, 9, 10} | 8 | 10 | 1 | 2 | 2 | 2 | 1 | D{2, 3}:2 |
| (1,0) | {0, 11, 12} | 3 | 6 | 3 | 2 | 2 | 3 | 0 | D{2, 3}:2 |
| (1,4) | {3} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,7) | {2} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (1,4,5,6,7,8,9,10). Minimaler Teilkern C={0, 2, 3, 11, 12}=S_(0,1)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,0,10,10,0,0,0,0,0,0,0,3,8)`; auf C: `(1,10,10,3,8)` (erste Nichtnullkoordinate 1).

### erweitert-best-13-12

GF(13), ℓ=12, e=2, D=15, m=11, dim W=21, dim U=32, x=1, s(Ω)=1; Farbränge (7,7,7).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (0,1) | {2, 6} | 2 | 5 | 3 | 2 | 2 | 3 | 0 | P{3, 7}:1; P{4, 11}:1 |
| **(1,0)** | {1, 3, 4, 5, 8, 9, 10} | 7 | 9 | 1 | 2 | 2 | 2 | 1 | D{0, 6}:2 |
| (1,5) | {7, 11} | 2 | 5 | 3 | 2 | 2 | 3 | 0 | D{0, 6}:1; D{2, 5}:1 |
| (1,10) | {0} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (1,3,4,5,8,9,10). Minimaler Teilkern C={0, 2, 6, 7, 11}=S_(1,0)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,0,10,0,0,0,4,6,0,0,0,2)`; auf C: `(1,10,4,6,2)` (erste Nichtnullkoordinate 1).

### erweitert-best-13-13

GF(13), ℓ=13, e=2, D=16, m=12, dim W=23, dim U=35, x=1, s(Ω)=1; Farbränge (7,8,8).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (0,1) | {1, 6} | 2 | 5 | 3 | 2 | 2 | 3 | 0 | D{4, 5}:1; D{8, 9}:1 |
| **(1,0)** | {0, 2, 3, 4, 8, 10, 11, 12} | 8 | 10 | 1 | 2 | 2 | 2 | 1 | D{6, 7}:2 |
| (1,2) | {7} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,4) | {9} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,9) | {5} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (0,2,3,4,8,10,11,12). Minimaler Teilkern C={1, 5, 6, 7, 9}=S_(1,0)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(0,1,0,0,0,2,12,11,0,2,0,0,0)`; auf C: `(1,2,12,11,2)` (erste Nichtnullkoordinate 1).

### erweitert-best-7-12

GF(7), ℓ=12, e=2, D=15, m=11, dim W=21, dim U=32, x=1, s(Ω)=1; Farbränge (7,7,7).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (0,1) | {1, 2, 4} | 3 | 6 | 3 | 2 | 2 | 3 | 0 | D{3, 6}:2 |
| **(1,0)** | {0, 5, 7, 8, 9, 10, 11} | 7 | 9 | 1 | 2 | 2 | 2 | 1 | D{3, 6}:2 |
| (1,5) | {6} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,6) | {3} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (0,5,7,8,9,10,11). Minimaler Teilkern C={1, 2, 3, 4, 6}=S_(1,0)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(0,1,6,1,1,0,2,0,0,0,0,0)`; auf C: `(1,6,1,1,2)` (erste Nichtnullkoordinate 1).

### erweitert-best-7-13

GF(7), ℓ=13, e=2, D=16, m=12, dim W=23, dim U=35, x=1, s(Ω)=1; Farbränge (7,8,8).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **(0,1)** | {1, 3, 6, 8, 9, 10, 11, 12} | 8 | 10 | 1 | 2 | 2 | 2 | 1 | D{4, 5}:2 |
| (1,0) | {0, 2, 4} | 3 | 6 | 3 | 2 | 2 | 3 | 0 | D{6, 7}:2 |
| (1,5) | {7} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,6) | {5} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (1,3,6,8,9,10,11,12). Minimaler Teilkern C={0, 2, 4, 5, 7}=S_(0,1)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,0,4,0,6,6,0,3,0,0,0,0,0)`; auf C: `(1,4,6,6,3)` (erste Nichtnullkoordinate 1).

### unter-14-best-11-13-1102

GF(11), ℓ=13, e=2, D=16, m=12, dim W=23, dim U=35, x=1, s(Ω)=1; Farbränge (8,7,8).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (1,2) | {0, 2} | 2 | 5 | 3 | 1 | 2 | 3 | 0 | P{1, 10}:1; P{3, 12}:1 (parallel) |
| (1,5) | {9} | 1 | 3 | 1 | 0 | 1 | 1 | 0 | P{3, 12}:1 (parallel) |
| (1,7) | {11} | 1 | 3 | 1 | 0 | 1 | 1 | 0 | P{3, 12}:1 (parallel) |
| **(1,8)** | {1, 3, 4, 6, 7, 8, 12} | 7 | 10 | 3 | 4 | 4 | 4 | 1 | D{0, 9}:2; D{2, 11}:2 |
| (1,9) | {5, 10} | 2 | 5 | 3 | 2 | 3 | 3 | 0 | D{0, 9}:1; D{2, 11}:1; P{3, 12}:1 (parallel) |

- Löschreihenfolge: (1,3,4,6,7,8,12). Minimaler Teilkern C={0, 2, 5, 9, 10, 11}=S_(1,8)=Q-Träger.
- C: D=6, e=1, m=7, W=12, U=17, s=4, x=1. Alle 6 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,0,10,0,0,9,0,0,0,6,2,9,0)`; auf C: `(1,10,9,6,2,9)` (erste Nichtnullkoordinate 1).

### unter-14-best-13-13-1303

GF(13), ℓ=13, e=2, D=16, m=12, dim W=23, dim U=35, x=1, s(Ω)=1; Farbränge (8,8,7).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (1,2) | {9} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| (1,3) | {1, 3} | 2 | 5 | 3 | 2 | 2 | 3 | 0 | D{0, 9}:1; P{2, 11}:1 |
| (1,5) | {11} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |
| **(1,10)** | {2, 4, 5, 6, 7, 8, 10, 12} | 8 | 10 | 1 | 2 | 2 | 2 | 1 | D{0, 9}:2 |
| (1,12) | {0} | 1 | 3 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (2,4,5,6,7,8,10,12). Minimaler Teilkern C={0, 1, 3, 9, 11}=S_(1,10)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,2,0,11,0,0,0,0,0,9,0,9,0)`; auf C: `(1,2,11,9,9)` (erste Nichtnullkoordinate 1).

### unter-14-best-7-13-701

GF(7), ℓ=13, e=2, D=16, m=12, dim W=23, dim U=35, x=1, s(Ω)=1; Farbränge (7,8,8).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **(1,1)** | {3, 5, 6, 7, 8, 9, 11, 12} | 8 | 10 | 1 | 2 | 2 | 2 | 1 | D{1, 10}:2 |
| (1,2) | {4, 10} | 2 | 5 | 3 | 2 | 3 | 3 | 0 | P{0, 9}:1; P{2, 11}:1; P{3, 12}:1 (parallel) |
| (1,4) | {0, 2} | 2 | 5 | 3 | 1 | 2 | 3 | 0 | D{1, 10}:1; P{3, 12}:1 (parallel) |
| (1,5) | {1} | 1 | 3 | 1 | 0 | 1 | 1 | 0 | P{3, 12}:1 (parallel) |

- Löschreihenfolge: (3,5,6,7,8,9,11,12). Minimaler Teilkern C={0, 1, 2, 4, 10}=S_(1,1)=Q-Träger.
- C: D=6, e=1, m=5, W=9, U=13, s=2, x=1. Alle 5 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(1,6,6,0,2,0,0,0,0,0,5,0,0)`; auf C: `(1,6,6,2,5)` (erste Nichtnullkoordinate 1).

### F2-Orbit 0

GF(2), ℓ=14, e=2, D=17, m=13, dim W=25, dim U=38, x=1, s(Ω)=1; Farbränge (8,8,9).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (0,1) | {5, 7, 10, 12} | 4 | 6 | 1 | 0 | 0 | 1 | 0 | – |
| **(1,0)** | {0, 1, 2, 3, 4, 9} | 6 | 9 | 3 | 4 | 4 | 4 | 1 | D{5, 6}:1; D{7, 8}:2; D{12, 13}:1 |
| (1,1) | {6, 8, 11, 13} | 4 | 6 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (0,1,2,3,4,9). Minimaler Teilkern C={5, 6, 7, 8, 10, 11, 12, 13}=S_(1,0)=Q-Träger.
- C: D=8, e=1, m=9, W=16, U=23, s=4, x=1. Alle 8 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(0,0,0,0,0,1,1,1,1,0,1,1,1,1)`; auf C: `(1,1,1,1,1,1,1,1)` (erste Nichtnullkoordinate 1).
- Doppeltripel-Terme {5, 6, 7, 8, 10, 11, 12, 13} stimmen exakt mit C überein.

### F2-Orbit 1

GF(2), ℓ=14, e=2, D=17, m=13, dim W=25, dim U=38, x=1, s(Ω)=1; Farbränge (8,8,9).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (0,1) | {4, 6, 9, 11} | 4 | 6 | 1 | 0 | 0 | 1 | 0 | – |
| **(1,0)** | {0, 1, 2, 3, 8, 13} | 6 | 10 | 5 | 6 | 6 | 6 | 1 | D{4, 5}:1; D{6, 7}:2; D{9, 10}:1; D{11, 12}:2 |
| (1,1) | {5, 7, 10, 12} | 4 | 6 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (0,1,2,3,8,13). Minimaler Teilkern C={4, 5, 6, 7, 9, 10, 11, 12}=S_(1,0)=Q-Träger.
- C: D=7, e=1, m=10, W=17, U=24, s=6, x=1. Alle 8 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(0,0,0,0,1,1,1,1,0,1,1,1,1,0)`; auf C: `(1,1,1,1,1,1,1,1)` (erste Nichtnullkoordinate 1).
- Doppeltripel-Terme {4, 5, 6, 7, 9, 10, 11, 12} stimmen exakt mit C überein.

### F2-Orbit 2

GF(2), ℓ=14, e=2, D=17, m=13, dim W=25, dim U=38, x=1, s(Ω)=1; Farbränge (8,8,9).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (0,1) | {4, 6, 9, 11} | 4 | 6 | 1 | 0 | 0 | 1 | 0 | – |
| **(1,0)** | {0, 1, 2, 3, 8, 13} | 6 | 10 | 5 | 6 | 6 | 6 | 1 | D{4, 5}:2; D{6, 7}:1; D{9, 10}:1; D{11, 12}:2 |
| (1,1) | {5, 7, 10, 12} | 4 | 6 | 1 | 0 | 0 | 1 | 0 | – |

- Löschreihenfolge: (0,1,2,3,8,13). Minimaler Teilkern C={4, 5, 6, 7, 9, 10, 11, 12}=S_(1,0)=Q-Träger.
- C: D=7, e=1, m=10, W=17, U=24, s=6, x=1. Alle 8 Einzellöschungen ergeben x=0 (auch direkt geprüft).
- Q-Koeffizienten im Gesamtkern: `(0,0,0,0,1,1,1,1,0,1,1,1,1,0)`; auf C: `(1,1,1,1,1,1,1,1)` (erste Nichtnullkoordinate 1).
- Doppeltripel-Terme {4, 5, 6, 7, 9, 10, 11, 12} stimmen exakt mit C überein.

### unter-14-best-7-14-714

GF(7), ℓ=14, e=2, D=17, m=13, dim W=25, dim U=39, x=0, s(Ω)=0; Farbränge (8,9,8).

| Richtung | T (Termklasse) | k | p | b | L_C | L_all | s(S) | x(S) | lokale Stücke (Dimension) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| (1,1) | {0, 13} | 2 | 5 | 3 | 0 | 0 | 3 | 0 | – |
| (1,2) | {1, 3, 4, 5, 8, 12} | 6 | 8 | 1 | 1 | 1 | 1 | 0 | P{2, 10}:1 |
| (1,3) | {6, 7, 10, 11} | 4 | 8 | 5 | 5 | 5 | 5 | 0 | D{0, 12}:2; D{3, 13}:2; P{4, 9}:1 |
| (1,5) | {2, 9} | 2 | 5 | 3 | 2 | 2 | 3 | 0 | D{3, 13}:1; D{5, 11}:1 |

## 4. T7 – Positivkontrolle GF(7), ℓ=14, Seed 714

Budgettabelle siehe letzte Tabelle in §3. Die vier Budgets 3,1,5,3 und Kollapsverluste 0,1,5,2 stimmen exakt mit Fables §4.2 überein. Die Summe ist 12; E=9, n=4. Für beide verlangten Komplemente folgt die vollständige Basis unten (Reihenfolge der Komponenten: Farben 1,2,3; alle nicht angegebenen Terme null; Λ(ŝ_t,c)=λ_t,c η_t). Die Basis ist aus dem modularen Nullraum berechnet, nicht aus der Vorhersage konstruiert.

### S_(1,2) = {0, 2, 6, 7, 9, 10, 11, 13}

Dimension s=1, b=1, x=0. Vollständige Basis:

| Form | Nichtnullwerte λ_t (Term : Vektor) |
|---|---|
| Λ1 | 2: (1,0,6); 10: (6,0,1) |

Vergleich: genau eine Form auf {2,10}, ausschließlich Ecken Farbe 1 (B) und 3 (Z₁). Vorhersage bestätigt.

### S_(1,3) = {0, 1, 2, 3, 4, 5, 8, 9, 12, 13}

Dimension s=5, b=5, x=0. Vollständige Basis:

| Form | Nichtnullwerte λ_t (Term : Vektor) |
|---|---|
| Λ1 | 4: (1,0,6); 9: (6,0,1) |
| Λ2 | 0: (4,3,0); 12: (6,1,0) |
| Λ3 | 0: (4,0,3); 12: (6,0,1) |
| Λ4 | 3: (2,5,0); 13: (6,1,0) |
| Λ5 | 3: (2,0,5); 13: (6,0,1) |

Vergleich: zwei unabhängige Formen auf {0,12}, zwei auf {3,13}, eine auf {4,9}; die drei lokalen Räume sind direkt und spannen den gesamten fünf-dimensionalen Nullraum. Vorhersage bestätigt.

## 5. Abweichungen und Grenzen

**Keine Gegeninstanz zur eigentlichen T6-Kollapsvorhersage oder zu T7.** Fables GF(7)-12er-Relation stimmt exakt: normiert (1,6,1,1,2) auf {1,2,3,4,6}; multipliziert mit 4 ergibt (4,3,4,4,1), wie in §4.1. Die F₂-Vorhersage trifft in allen drei Orbits: kritische Richtung (1,0), k=6; E=4,5,5 und L_C=2E−4, b=2E−5; alle acht Doppeltripel-Terme sind exakt der minimale Q-Träger.

**Zwei Ausnahmen bei wörtlicher Übertragung des Klassenlemmas auf x=1-Daten:** im ersten GF(7)-Kern `best-7-13-701`, Terme 3 und 12, beide Richtung (1,1), gemeinsame farbige Punkte (Farbe 2: (1,3,1), Farbe 3: (1,3,5)); im ersten GF(11)-Kern `best-11-13-1102`, Terme 3 und 12, beide Richtung (1,8), gemeinsame Punkte (Farbe 1: (1,0,0), Farbe 3: (1,1,0)). Beide haben paarweise abhängige Gewichtsspalten, trotz formalem σ_f=0. Satz C in der Spezialform für unabhängige Spalten kann auf diese Paare nicht direkt angewendet werden. Das Klassenlemma/Paarlemma für zulässige Vollblöcke wird dadurch nicht widerlegt (hier x=1, tatsächliche U-Kodimension 1). Der zusätzliche parallele Paarverlust in anderen Richtungsschnitten verbraucht Budget, überschreitet es aber nicht. Er ist kein zweiter budgetunsichtbarer x-Mechanismus.

Die Feststellung 12/12 betrifft die angeforderten, bereits selektierten Zeugen. Sie ist keine Aussage über beliebige e=2-Kerne, keine Exhaustivität über den früheren Suchraum und kein Beweis, dass ℓ≤13 unmöglich ist. Keine neue Suche, kein Lift, kein Lean.

## 6. Reproduktion

ZIP enthält Bericht, `t6t7.py`, `report.py`, `inputs/`, `results.json` (alle Richtungstabellen, Schlupfformbasen und Q-Relationen) und `raw.txt` (unveränderte Skriptausgabe).

```sh
python t6t7.py > raw.txt
python report.py
```

Git-Blob-SHA der unveränderten zehn Einzel-JSONs:

- `chatgpt-g2-erweitert-best-11-12.json`: `a81c0ad90347eaf5c74a0c8776ba1da7e164d13d`
- `chatgpt-g2-erweitert-best-11-13.json`: `e9cff7748cb4c7c11fd4c69638b22cc732e1052a`
- `chatgpt-g2-erweitert-best-13-12.json`: `fe8132f45e96de5c4e780c771bac1f23f7fcb031`
- `chatgpt-g2-erweitert-best-13-13.json`: `2776b316b93f5be99cb10d6943293c668836b26e`
- `chatgpt-g2-erweitert-best-7-12.json`: `c6fd5e5f655fda8f69f58506b98cf79fda9f141b`
- `chatgpt-g2-erweitert-best-7-13.json`: `2b33d7980c329fb3fbd79d323a9babac1eab3965`
- `chatgpt-g2-unter-14-best-11-13-1102.json`: `630bb3a4ae0f83988fcd0170e1c83bf6eff7549c`
- `chatgpt-g2-unter-14-best-13-13-1303.json`: `d494219b164e179dfd314cc39b2460d4b8e15dad`
- `chatgpt-g2-unter-14-best-7-13-701.json`: `d35c5386e6140d0c07e9fb00bd4a26f02eacbe23`
- `chatgpt-g2-unter-14-best-7-14-714.json`: `605d9dd2ce34787bc804f5c3c27da1991f123017`

**Abbruch:** T6 an allen zwölf Kernen und T7 an der einen Positivkontrolle vollständig gelaufen; Auftrag beendet.
