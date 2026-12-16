Außerhalb der Stufen, ungeprüft, kein Status.

# Über welchen Körpern gelten die Obergrenzen für ⟨4,2,m⟩, m = 6 bis 10?

Auftrag: `erkundung/n2n/auftrag-opus-lille-koerper.md`. Lesestand: `b1159da90d0a80b3049e3b65973c7a19ff5b8ebd` (16.12.2026), der erste Commit auf `main`, der den Auftrag enthält. Bearbeiter: Claude Code (Opus 5.5), keine Fremdmodelle, keine Subagenten.

Prüfskript: `erkundung/n2n/opus-lille-koerper/pruefe.py`. Quellen mit URL, Abrufdatum und SHA-256: `opus-lille-koerper/quellen.txt`. Ausgabe des Laufs: `opus-lille-koerper/ausgabe.txt`.

## Kurzfassung

- Für jedes m = 6, …, 10 gibt es eine veröffentlichte Zerlegung der Länge 39, 45, 51, 58, 64 mit Koeffizienten in {−1, 0, 1}. Mein Skript rechnet die Brent-Gleichungen jeweils exakt über ℚ nach, dazu modulo 2 und modulo 3.
- Ganzzahlige Koeffizienten und exakte Identität über ℤ bedeuten: Die Zerlegung gilt über jedem kommutativen Ring, also über jedem Körper.
- Damit gelten **R(⟨4,2,m⟩) ≤ 39, 45, 51, 58, 64 über jedem Körper**, für m = 6, 7, 8, 9, 10.
- **m = 8 (L13):** Die Lille-Zerlegung ⟨2×4×8:51⟩ (AlphaEvolve) hat schon selbst Koeffizienten in {−1, 0, 1}. Sie gilt über jedem Körper, auch über 𝔽₂. Teil 3 des Auftrags entfällt.
- **m = 9, 10, Abweichung von `erkundung/stand.yml`:** Die Lille-Zerlegungen für 58 und 64 brauchen 1/2. Daher stehen in `stand.yml` 59 und 65 als Obergrenzen über jedem Körper (Einträge `r-429-alle`, `r-4210-alle`). Perminovs öffentliches Repo enthält aber ternäre Zerlegungen ⟨2,4,9⟩:58 und ⟨2,4,10⟩:64. Beide rechnet mein Skript exakt nach, auch modulo 2. Die Obergrenzen über jedem Körper sind also 58 und 64, nicht 59 und 65. Die Einträge in `stand.yml` habe ich nicht geändert. Sie gehören nicht zu meinem Auftrag.

## 1. Quellen

| Quelle | Inhalt | Lizenz | Abgelegt |
|---|---|---|---|
| Lille-Katalog, A. Sedoglavic, fmm.univ-lille.fr, Seiten `2x4xM.html` und Dateien `2x4xM_tensor.mpl.bz2`, M = 4, …, 10; abgerufen am 16.12.2026, 16:43 UTC | Länge, Herkunft, Maple-Tensordarstellung | keine Lizenzangabe gefunden (Startseite und Einzelseiten durchsucht) | nur URL, Abrufdatum, SHA-256 |
| A. Perminov, github.com/dronperminov/FastMatrixMultiplication, Commit `b764e5c` (15.12.2026), Dateien `schemes/results/ZT/2x4xM_mR_ZT.json`; zugehörige Arbeit arXiv:2603.02398 | Flip-Graph-Ergebnisse, getrennt nach Koeffizientenmengen ZT = {−1, 0, 1}, Z, Q | MIT | nur URL, Commit, SHA-256 (Ablage verlangte einen Eintrag in `lit/LIZENZEN.md`, der außerhalb meines Auftrags liegt) |

Der Lille-Katalog führt für 2×4×m nur die Reihenfolge 2×4×m. Die Formate ⟨4,2,m⟩, ⟨m,2,4⟩ usw. gehen durch zyklische Vertauschung und Transposition auseinander hervor. Dabei werden Koeffizienten nur umgestellt. Koeffizientenring und Gültigkeit mod p ändern sich also nicht. Das Skript führt diese Umformung ⟨2,4,m⟩ → ⟨4,m,2⟩ → ⟨m,2,4⟩ → ⟨4,2,m⟩ für jede Zerlegung aus und rechnet das Ergebnis für ⟨4,2,m⟩ noch einmal getrennt nach (Zeilen „→ <4,2,m>“ in `ausgabe.txt`).

Laut Perminovs `docs/ranks.md` sind die besten Längen für 2×4×m über ZT, Z und Q gleich: 39, 45, 51, 58, 64 für m = 6, …, 10. Die einzige Ausnahme in diesem Bereich ist m = 5 (33 / 33 / 32). Laut seinem `CHANGELOG.md` sind die ternären Fassungen für 2×4×9 und 2×4×10 „rediscovered“, also ternäre Nachbauten bekannter Längen. Die Dateien kamen am 03.04.2026 (2×4×9) und am 13.04.2026 (2×4×10) ins Repo.

## 2. Prüfverfahren

Eine Zerlegung ist eine Liste von Produkten (A_t, B_t, C_t). Die Brent-Gleichungen lauten

Σ_t A_t[i,j] · B_t[j',k] · C_t[i',k'] = [j = j'] · [k = k'] · [i = i'].

Das Skript (`pruefe.py`):

1. prüft die SHA-256 jeder Eingabedatei gegen die Werte in `quellen.txt`;
2. liest die Lille-Dateien mit einem eigenen kleinen Ausdrucksauswerter (kein `eval`) und Perminovs JSON (u, v, w; w kodiert Cᵀ);
3. rechnet alle Brent-Gleichungen mit `Fraction` exakt nach;
4. bestimmt die Koeffizientenmenge und die Primteiler der Nenner;
5. reduziert modulo 2 und modulo 3, wenn kein Nenner durch p teilbar ist, und rechnet die Gleichungen in 𝔽_p nach. Ist p ein Nenner, prüft es, ob ein Umskalieren je Produkt (x, y, z) ↦ (s·x, t·y, z/(st)) p aus allen Nennern entfernen kann. Das geht genau dann, wenn für jedes Produkt die Summe der kleinsten p-Bewertungen der drei Faktoren ≥ 0 ist;
6. formt jede Zerlegung in das Format ⟨4,2,m⟩ um und rechnet erneut nach;
7. Gegenprobe: Ein einziges vertauschtes Vorzeichen in ⟨2,4,8⟩:51 verletzt 12 Gleichungen. Der Fehler wird also erkannt.

Laufzeit unter einer Sekunde. Aufruf: `python3 -I pruefe.py LILLE_DIR PERMINOV_DIR`. LILLE_DIR enthält die entpackten Lille-Dateien, PERMINOV_DIR die fünf JSON-Dateien.

**⟨2,4,6⟩ bei Lille (Hopcroft–Kerr):** Die Datei enthält freie Parameter a11, …, a42 und die Nenner a11, a42 und a21·a32 − a22·a31. Das Skript belegt die Parameter zweimal so, dass alle drei Nenner 1 werden: (a11, a21, a32, a42) = 1, Rest 0, und ein zweites Mal mit lauter Parametern ≠ 0. Beide Belegungen ergeben ganzzahlige Zerlegungen, die exakt gelten. Die Familie selbst prüft das Skript nicht symbolisch. Für die Obergrenze genügt eine ganzzahlige Instanz.

## 3. Ergebnis je m

„gültig mod p“ heißt: Die Koeffizienten sind modulo p definiert, und die Brent-Gleichungen gelten in 𝔽_p. Alle Zeilen hat `pruefe.py` exakt nachgerechnet, im Format ⟨2,4,m⟩ und nach Umformung im Format ⟨4,2,m⟩.

### m = 6

| Länge | Quelle mit Datum | Koeffizientenring | gültig mod 2 | gültig mod 3 |
|---|---|---|---|---|
| 39 | Lille ⟨2×4×6:39⟩, Hopcroft–Kerr (SIAM J. Appl. Math. 20(1), 1971); Datei mit Parametern, nach Spezialisierung | ℤ (Koeffizienten 0, ±1, ±2) | ja | ja |
| 39 | Perminov ZT `2x4x6_m39_ZT.json` (im Repo seit 26.02.2026) | ℤ (Koeffizienten 0, ±1) | ja | ja |

Körperbedingung: keine. R(⟨4,2,6⟩) ≤ 39 über jedem Körper.

### m = 7

| Länge | Quelle mit Datum | Koeffizientenring | gültig mod 2 | gültig mod 3 |
|---|---|---|---|---|
| 45 | Lille ⟨2×4×7:45⟩, AlphaEvolve (Novikov u. a., Google DeepMind, Mai 2025, arXiv:2506.13131) | ℤ (0, ±1) | ja | ja |
| 45 | Perminov ZT `2x4x7_m45_ZT.json` (seit 13.05.2026) | ℤ (0, ±1) | ja | ja |

Körperbedingung: keine. R(⟨4,2,7⟩) ≤ 45 über jedem Körper.

### m = 8

| Länge | Quelle mit Datum | Koeffizientenring | gültig mod 2 | gültig mod 3 |
|---|---|---|---|---|
| 51 | Lille ⟨2×4×8:51⟩, AlphaEvolve (Mai 2025) | ℤ (0, ±1) | ja | ja |
| 51 | Perminov ZT `2x4x8_m51_ZT.json` (seit 04.05.2026) | ℤ (0, ±1) | ja | ja |

Körperbedingung: keine. R(⟨4,2,8⟩) ≤ 51 über jedem Körper, auch über 𝔽₂. Teil 3 des Auftrags (keine 51 über 𝔽₂) tritt nicht ein. Für L13 im Gerüst `opus-beweisfassung-4m-geruest.md` heißt das: Die Obergrenze 51 schränkt den Körper nicht ein.

### m = 9

| Länge | Quelle mit Datum | Koeffizientenring | gültig mod 2 | gültig mod 3 |
|---|---|---|---|---|
| 58 | Lille ⟨2×4×9:58⟩ = ⟨2×4×4:26⟩ + ⟨2×4×5:32⟩ (Baustein 32 von AlphaEvolve, Mai 2025) | ℤ[1/2] (0, ±1/2, ±1) | nein (Nenner 2, durch Umskalieren nicht zu beheben) | ja |
| 58 | Perminov ZT `2x4x9_m58_ZT.json` (seit 03.04.2026) | ℤ (0, ±1) | ja | ja |

Körperbedingung: keine. R(⟨4,2,9⟩) ≤ 58 über jedem Körper. Die Lille-Zerlegung allein gäbe 58 nur bei 2 ≠ 0. Über ℤ wäre sie dann 26 + 33 = 59, wie in `stand.yml` steht.

### m = 10

| Länge | Quelle mit Datum | Koeffizientenring | gültig mod 2 | gültig mod 3 |
|---|---|---|---|---|
| 64 | Lille ⟨2×4×10:64⟩ = ⟨1×1×2:2⟩ ⊗ ⟨2×4×5:32⟩ | ℤ[1/2] (0, ±1/2, ±1, ±2) | nein (Nenner 2, durch Umskalieren nicht zu beheben) | ja |
| 64 | Perminov ZT `2x4x10_m64_ZT.json` (seit 13.04.2026) | ℤ (0, ±1) | ja | ja |

Körperbedingung: keine. R(⟨4,2,10⟩) ≤ 64 über jedem Körper.

### Bausteine (nur zur Einordnung)

| Format | Länge | Quelle | Koeffizientenring | mod 2 | mod 3 |
|---|---|---|---|---|---|
| ⟨2,4,4⟩ | 26 | Lille | ℤ (0, ±1) | ja | ja |
| ⟨2,4,5⟩ | 32 | Lille, AlphaEvolve | ℤ[1/2] (0, ±1/2, ±1, ±2) | nein (Nenner 2, nicht umskalierbar) | ja |

## 4. Folgerung für die Körperbedingung

| m | Obergrenze über jedem Körper | bisher in `stand.yml` (über jedem Körper) | 6m + 3 |
|---|---|---|---|
| 6 | 39 | 39 | 39 |
| 7 | 45 | 45 | 45 |
| 8 | 51 | 51 | 51 |
| 9 | **58** | 59 | 57 |
| 10 | **64** | 65 | 63 |

- Für m = 6, 7, 8 ist die Obergrenze 6m + 3 und gilt über jedem Körper. Wo R ≥ 6m + 3 über einem Körper gilt, ist der Rang dort genau 6m + 3. Bei m = 8 betrifft das die Gleichheit R(⟨4,2,8⟩) = 51. Ob die untere Schranke trägt, ist nicht Gegenstand dieses Berichts.
- Für m = 9 und 10 ist die Obergrenze über jedem Körper 58 bzw. 64. Die Unterscheidung „bei 2 ≠ 0“ und „über jedem Körper“ in `stand.yml` (`r-429`/`r-429-alle`, `r-4210`/`r-4210-alle`) fällt bei der oberen Seite weg. Die Lücke zur unteren Schranke beträgt über jedem Körper je 1, nicht 2.
- Der Hinweis in `stand.yml`, die Obergrenze 64 für ⟨4,2,10⟩ gelte nur bei 2 ≠ 0 (Lille), trifft nur auf die Lille-Zerlegung zu, nicht auf die beste bekannte Obergrenze.

## 5. Grenzen

- Die Herkunftsangaben (AlphaEvolve, Hopcroft–Kerr, Perminov) stammen aus den Quellseiten. Die Originalarbeiten habe ich nicht gelesen. Für die Obergrenzen ist das unerheblich, da jede Zerlegung explizit nachgerechnet ist.
- Die Rechnung ist eine einzige Implementierung (Python, `Fraction`). Eine zweite, unabhängige Nachrechnung außerhalb von Claude gibt es nicht. Die Vorarbeit `opus-familie-4m-programme/obergrenzen.py` (#1289) prüft dieselben Lille-Dateien für m = 5–8 und stimmt in Koeffizientenmengen und Ergebnis überein. Sie ist aber ebenfalls von Claude.
- Perminovs Dateien liegen nicht im Repo. Wer nachrechnen will, holt sie über die Commit-gebundenen URLs in `quellen.txt`. Die SHA-256-Prüfung im Skript stellt sicher, dass es dieselben Dateien sind.
- Ich habe weder `stand.yml` noch andere Dateien außerhalb des Auftrags geändert.

## Verbrauch

Ein Durchgang von Claude Code (Opus 5.5), keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit unter einer Sekunde. Netz: fmm.univ-lille.fr (Seiten und sieben Tensordateien), github.com und raw.githubusercontent.com (Perminovs Repo, nur lesend).
