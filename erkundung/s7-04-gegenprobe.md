# S7-04: Gegenprobe an bekannten Verfahren für ⟨3,2,m⟩ (Stufe 7, Frage 3)

> **Hinweis vorab.** Erkundung nach `PROTOKOLL.md` Version 0.9, Abschnitt 3, Stufe 7, Frage 3. Nichts in dieser Datei hat einen Status über **behauptet**. Alle Zählungen sind Rechnungen eines Subagenten, keine Prüfung nach Abschnitt 5. Den Status setzt nur der Orchestrator. Kein Beweisangriff, keine eigene Suche nach Verfahren, kein Umformen bekannter Verfahren in neue (siehe 2.3 zur Vertauschung der Faktoren).

- Auftrag: S7-04, Stufe 7, Runde 1. Rolle: Subagent (Erkundung), vergeben vom Orchestrator.
- Zweig: `claude/project-thread-d6hkqq`. Beginn und Ende stehen in den Git-Zeitstempeln der Commits dieses Zweigs.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen (nur lesender Abruf öffentlicher Quellen), nichts ins Projektgedächtnis geschrieben.
- Rechenaufwand: ein Lauf von `gegenprobe.py` dauert etwa 15 Sekunden auf einem Kern; die Nachprüfung aller Dateien mit dem zweiten Prüfprogramm etwa eine Minute.

---

## 1. Ergebnis in Kürze

1. **Gegenbeispiel: ja.** Es gibt öffentliche Verfahren der Länge 5m für ⟨3,2,m⟩, deren Formen α_t nicht das Profil „4m vom Rang 1, m vom Rang 2“ haben. Das erste und am leichtesten nachzurechnende: `schemes/results/ZT/2x3x7_m35_ZT_v2.json` aus dronperminov/FastMatrixMultiplication (Commit `f70078cd`, Lizenz MIT), ein Verfahren der Länge 35 für ⟨2,3,7⟩, als ⟨3,2,7⟩ gelesen: **27 Formen α_t vom Rang 1, 8 vom Rang 2** (über ℚ, 𝔽₂ und 𝔽₃ gleich). Beide Prüfprogramme nehmen die Projektfassung an. Einzelheiten und Rechnung in Abschnitt 4.
2. Weitere Gegenbeispiele der Länge 5m gibt es für m = 3, 6, 7, 10, 11, 13, 14, 15, 16 (Tabelle in Abschnitt 3). Für m = 4, 5, 8, 9, 12 und für die nur aus dem Lille-Katalog vorliegenden m von 17 bis 32 haben alle nachgerechneten Verfahren das Profil 4m/m.
3. Die Beobachtung aus Abschnitt 3 des Protokolls zu den drei Dateien im Repo trifft zu: `3x2x5-r25-hk71` 20/5, `3x2x6-r30-hk71` 24/6, `3x2x7-r35-hk71` 28/7.
4. **In keinem der 252 nachgerechneten Fälle hat ein Verfahren der Länge 5m weniger als m Formen α_t vom Rang 2.** Alle Abweichungen gehen in dieselbe Richtung: mehr Formen vom Rang 2 als m. In allen 252 Fällen, auch für Längen über 5m, gilt Σ_t rang(α_t) ≥ 6m (beobachtet, Abschnitt 5).
5. Kürzeste bekannte Länge: Die Haupttabelle von FMM-Lille (Stand 24.11.2026) führt ⟨2,3,m⟩ für m = 3 bis 32 durchweg mit 5m, für m = 2 (⟨2,2,3⟩) mit 11.

## 2. Vorgehen

### 2.1 Was gezählt wird

Gezählt wird wie in `lean/prosa/s6_327_bauplan.md`: α_t ist die Linearform auf den 3×2-Matrizen A, ihre Koeffizientenmatrix `coeffMat (alg.alpha t)` ist eine 3×2-Matrix. Y = {t : Rang 1}, Ω = {t : Rang 2} (Bauplan, Tabelle der Definitionen, `Yset alg`, `Om alg`). G-18 (G2) sagt für ein Verfahren der Länge 34 in Lage (L): `(Yset alg).card = 26 ∧ (Om alg).card = 8`. Die Ränge ändern sich bei Basiswechsel und Skalierung nicht (G-23, G-26 Rang), deshalb wird hier an den Verfahren in der Form gezählt, in der sie veröffentlicht sind.

Im Projektformat (`verfahren/README.md`) ist α_t das Feld `u` (3×2), β_t das Feld `v` (2×m). Zusätzlich gezählt: die Ränge von β_t (2×m), von `w` (3×m), das gemeinsame Profil (rang α_t, rang β_t) und, für die Formen α_t vom Rang 2, wie viele davon bis auf einen Faktor gleich sind. Ränge exakt über ℚ, dazu über 𝔽₂ und 𝔽₃. Bei den Verfahren mit ganzen Koeffizienten stimmen die α-Profile über ℚ, 𝔽₂ und 𝔽₃ überein, bis auf eine Datei für m = 2 (Lacelle `known/section3/2x2x3-r11-flips_mod0-3b5c46a.json`, Einbettung 1). Bei β weichen drei Dateien ab, darunter Perminov `serendipitous_base/2x3x14_m70_0dc046cf…` (β über ℚ und 𝔽₃ 51/19, über 𝔽₂ 55/15). Die Tabellen unten nennen die Ränge über ℚ.

### 2.2 Quellen und Lizenzen (Protokoll 11.3)

| Quelle | Stand | Lizenz | Was ins Repo kommt |
|---|---|---|---|
| `verfahren/3x2x5-r25-hk71.json`, `3x2x6-r30-hk71.json`, `3x2x7-r35-hk71.json` | `main` bei 983e1ae | eigenes Repo | – |
| github.com/dronperminov/FastMatrixMultiplication (Perminov) | Commit `f70078cd9d1674cbc9c27e71011d4d6dff771d40` (16.11.2026) | MIT (`LICENSE` gelesen, „Copyright (c) 2025 Andrew Perminov“) | nur Pfade, SHA-256 und Ergebnis. Übernahme wäre nach 11.3 erlaubt, braucht aber einen Eintrag in `lit/LIZENZEN.md`, den dieser Auftrag nicht ändern darf; deshalb keine Kopie |
| fmm.univ-lille.fr (Sedoglavic), Dateien `2x2x3_tensor.mpl.bz2` und `2x3x3_tensor.mpl.bz2` bis `2x3x32_tensor.mpl.bz2` | abgerufen 29.11.2026; Haupttabelle `Last-Modified: Tue, 24 Nov 2026` | keine angegeben | nur Fundstelle, SHA-256 und Ergebnis |
| github.com/solven-eu/matmulcatalog (Lacelle) | Commit `b6f31a8763b71b0e71ee1d26eea4ef77204abd30` (29.11.2026 12:05 UTC) | keine Lizenzdatei im Wurzelverzeichnis | nur Fundstelle, SHA-256 und Ergebnis |

Fremde Daten liegen nur in einem Arbeitsverzeichnis außerhalb des Repos. Alle Quellen waren erreichbar; keine Domain war gesperrt.

Ausgewählt wurden alle Verfahrensdateien, deren Format eine Vertauschung von {3, 2, m} ist (Dateinamen mit 2x3xm, 3x2xm, 2xmx3, 3xmx2, mx2x3, mx3x2). Bei Perminov: 114 Dateien unter `schemes/` (Ordner `known/alpha_tensor`, `results/ZT`, `results/addition_reduced_ZT`, `results/naive_addition_reduced_ZT`, `results/serendipitous_base`). Bei Lacelle: 221 Dateien unter `src/main/resources/schemes/`. Bei FMM-Lille: 31 Dateien (m = 2 bis 32).

### 2.3 Umrechnung ins Projektformat

Das Prüfprogramm liest nur das Projektformat für ⟨n,k,m⟩. Die Quellen speichern ⟨2,3,m⟩ oder andere Vertauschungen. `erkundung/s7-04/gegenprobe.py` bringt jedes Verfahren auf ⟨3,2,m⟩, und zwar nur durch die beiden Standardsymmetrien des Tensors: zyklische Vertauschung ⟨n,k,m⟩ → ⟨k,m,n⟩ (u′ = v, v′ = wᵀ, w′ = uᵀ) und Transposition ⟨n,k,m⟩ → ⟨m,k,n⟩ (u′ = vᵀ, v′ = uᵀ, w′ = wᵀ). Die Produkte bleiben dieselben, jede Faktormatrix wird höchstens transponiert, Ränge bleiben gleich. Das ist kein neues Verfahren im Sinn der Sperre, sondern dasselbe Verfahren in der Schreibweise des Projekts; ohne diesen Schritt ließe sich kein Prüfprogramm anwenden. **Strengere Lesart:** Die umgerechneten Dateien kommen nicht ins Repo und nicht nach `verfahren/`.

Für ⟨2,3,m⟩ in der Schreibweise C = A·B (A 2×3) wird α_t dabei zu uᵀ der Quelle, also gilt: Profil von α = Rangprofil der 2×3-Faktoren der Quelle.

Für m = 2 und m = 3 hat ⟨3,2,m⟩ zwei Einbettungen, die sich darin unterscheiden, welcher Faktor der Quelle zu α wird. Beide werden geprüft und gezählt (Zeilen „[Einbettung 1]“ und „[Einbettung 2]“ in der Tabelle).

Lesen der Quellformate:

- Perminov und Lacelle: `u`, `v` zeilenweise flach; die Richtung von `w` (n₁×n₃ oder transponiert) wird gewählt, indem beide Richtungen intern nachgerechnet werden (bei allen Dateien passte die transponierte Richtung). Dateien mit `u_fresh`, `v_fresh`, `w_fresh` (Perminov „reduced“) werden über die Hilfsvariablen ausgerechnet. Die Entscheidung, ob das Ergebnis stimmt, trifft danach allein das Prüfprogramm.
- FMM-Lille: `Triad([U, V, W])` mit C = Σ tr(UᵀA)·tr(VᵀB)·Wᵀ, also w = Wᵀ (Formel aus der letzten Zeile jeder Datei).
- Zahlbereich: `Z`, wenn alle Koeffizienten ganz sind, sonst `Q`; `GF(2)`, wenn die Quelle das Verfahren nur über 𝔽₂ angibt (Perminov `z2`, Lacelle `fields: ["F2"]`).

### 2.4 Nachprüfung

Jede umgerechnete Datei geht durch `pruefer/python/pruefer.py` (Stand 21a4235). Ein Profil wird nur bestimmt, wenn die erste Zeile `ANGENOMMEN` lautet. Zusätzlich sind alle Dateien mit `pruefer/rust` (Stand 21a4235, `cargo build --release`) nachgerechnet worden.

| | Anzahl |
|---|---|
| gelesene Dateien | 369 (3 Repo, 114 Perminov, 221 Lacelle, 31 FMM-Lille) |
| geprüfte Projektdateien (mit zweiter Einbettung für m = 2, 3) | 252 |
| davon `ANGENOMMEN` durch `pruefer/python` | 252 |
| davon `ANGENOMMEN` durch `pruefer/rust` | 252 |
| `ABGELEHNT` oder `FEHLERHAFT` | 0 |
| nicht geprüft: FMM-Lille mit Parametern (m = 5, 10, 13, 15, 20, 23, 25, 26, 29, 30) | 10 |
| nicht geprüft: Lacelle ohne Koeffizienten (nur Abstammung, Ordner `derived/` großenteils) | 137 |

Die zehn Lille-Dateien mit Parametern enthalten symbolische Einträge wie `-(a11*a32-a12*a31)/(a21*a32-a22*a31)`. Das Prüfprogramm kennt keine Parameter. Werte einzusetzen hieße, aus der Familie ein bestimmtes Verfahren zu machen; nach der strengeren Lesart der Sperre ist das unterblieben. Ihre Profile sind nicht bestimmt.

Zahlbereiche der 252: 245 `Z`, 2 `Q` (beide m = 7, Primteiler der Nenner 3, 5, 7, 17; über 𝔽₃ ist für sie kein Rang angegeben), 5 `GF(2)` (Lacelle, AlphaTensor- und Flip-Verfahren für m = 2 bis 6). Bei `GF(2)` sind die Ränge über 𝔽₂ gezählt.

## 3. Rangprofile

Schreibweise: „1:a/2:b“ heißt a Formen vom Rang 1, b vom Rang 2. In der Spalte „Profile (α, β)“ steht jedes vorkommende Paar mit Anzahl der Dateien. Vollständige Liste je Datei mit SHA-256 der Quelldatei: `erkundung/s7-04/ergebnis.tsv`. Diese Tabelle erzeugt `erkundung/s7-04/auswertung.py`.

| m | Länge | = 5m | Profile (α, β) → Anzahl Dateien | Quellen |
|---|---|---|---|---|
| 2 | 11 | nein (kürzeste bekannte) | (10/1, 10/1) ×11; (10/1, 9/2) ×2; (8/3, 10/1) ×4; (8/3, 8/3) ×1; (8/3, 9/2) ×1; (9/2, 10/1) ×3; (9/2, 8/3) ×1; (9/2, 9/2) ×1 | Lille 2, Lacelle 16, Perminov 6 |
| 3 | 15 | ja | (11/4, 11/4) ×8; (12/3, 12/3) ×20 | Lille 2, Lacelle 16, Perminov 10 |
| 3 | 16 | nein | (13/3, 13/3) ×4; (14/2, 14/2) ×4 | Lacelle 4, Perminov 4 |
| 4 | 20 | ja | (16/4, 16/4) ×22 | Lille 1, Lacelle 15, Perminov 6 |
| 4 | 21 | nein | (18/3, 15/6) ×2 | Lacelle 1, Perminov 1 |
| 4 | 22 | nein | (20/2, 20/2) ×2 | Lacelle 1, Perminov 1 |
| 5 | 25 | ja | (20/5, 18/7) ×2; (20/5, 19/6) ×1; (20/5, 20/5) ×18 | Repo 1, Lacelle 12, Perminov 8 |
| 5 | 26 | nein | (20/6, 22/4) ×2; (22/4, 22/4) ×2 | Lacelle 2, Perminov 2 |
| 5 | 27 | nein | (23/4, 21/6) ×2; (24/3, 21/6) ×2 | Lacelle 2, Perminov 2 |
| 6 | 30 | ja | **(22/8, 22/8) ×1**; (24/6, 24/6) ×15 | Repo 1, Lille 1, Lacelle 10, Perminov 4 |
| 7 | 35 | ja | **(27/8, 27/8) ×10**; (28/7, 28/7) ×16 | Repo 1, Lille 1, Lacelle 15, Perminov 9 |
| 8 | 40 | ja | (32/8, 32/8) ×14 | Lille 1, Lacelle 8, Perminov 5 |
| 9 | 45 | ja | (36/9, 33/12) ×1; (36/9, 36/9) ×3 | Lille 1, Perminov 3 |
| 9 | 46 | nein | (38/8, 38/8) ×2 | Perminov 2 |
| 10 | 50 | ja | **(38/12, 38/12) ×4**; (40/10, 40/10) ×6 | Perminov 10 |
| 11 | 55 | ja | **(43/12, 43/12) ×7**; (44/11, 44/11) ×4 | Lille 1, Perminov 10 |
| 11 | 56 | nein | (46/10, 46/10) ×1 | Perminov 1 |
| 12 | 60 | ja | (48/12, 48/12) ×3 | Lille 1, Perminov 2 |
| 13 | 65 | ja | **(49/16, 49/16) ×2; (50/15, 50/15) ×3; (51/14, 51/14) ×1**; (52/13, 45/20) ×1; (52/13, 46/19) ×1; (52/13, 52/13) ×5 | Perminov 13 |
| 13 | 66 | nein | (52/14, 53/13) ×1; (53/13, 53/13) ×1; (54/12, 54/12) ×1 | Perminov 3 |
| 14 | 70 | ja | **(55/15, 51/19) ×1; (55/15, 55/15) ×1**; (56/14, 56/14) ×6 | Lille 1, Perminov 7 |
| 14 | 71 | nein | (56/15, 58/13) ×1 | Perminov 1 |
| 15 | 75 | ja | **(59/16, 59/16) ×5**; (60/15, 59/16) ×1; (60/15, 60/15) ×5 | Perminov 11 |
| 16 | 80 | ja | **(63/17, 63/17) ×1**; (64/16, 64/16) ×3 | Lille 1, Perminov 3 |
| 17, 18, 19, 21, 22, 24, 27, 28, 31, 32 | 5m | ja | je (4m/m, 4m/m) ×1 | Lille je 1 |

Fett: α-Profile ungleich 4m/m bei Länge 5m. Für m = 3 sind beide Einbettungen gezählt (sie ergeben dort jeweils dasselbe Profil). Für m = 2 hängt das Profil von der Einbettung ab; m = 2 hat ohnehin keine bekannte Länge 5m = 10.

Auch das Profil von β_t weicht bei Länge 5m manchmal von 4m/m ab, bei gleichem α-Profil 4m/m (etwa m = 5, 9, 13, 15). In diesen Fällen hat β_t mehr Formen vom Rang 2 als m, nie weniger.

## 4. Gegenbeispiel (ausdrücklich gemeldet)

**Fundstelle:** github.com/dronperminov/FastMatrixMultiplication, Commit `f70078cd9d1674cbc9c27e71011d4d6dff771d40`, Datei `schemes/results/ZT/2x3x7_m35_ZT_v2.json`, SHA-256 `57627647f8c25b1a786ad89eaabc26372e14e60609ad860e3aa0befe814c76f9`, Lizenz MIT. Ein Verfahren der Länge 35 für ⟨2,3,7⟩ mit Koeffizienten aus {−1, 0, 1}.

**Projektfassung** (nicht im Repo): `3x2x7-r35-perm-m35-zt-v2.json`, Umrechnung „TC“ (Transposition, dann eine zyklische Vertauschung), `ring` `Z`, SHA-256 `5c6cc0d17ed97fcaf3ceb81e30031cb0bdf378d95a8888f7e7c4e920fc23c71d` (die Datei entsteht bei jedem Lauf gleich). `pruefer/python` und `pruefer/rust`: `ANGENOMMEN 3x2x7-r35-perm-m35-zt-v2 3x2x7 rank=35 ring=Z`.

**Profil:** α: 27 vom Rang 1, 8 vom Rang 2 (über ℚ, 𝔽₂, 𝔽₃ gleich). β: 27/8. w (3×7): 15 vom Rang 1, 12 vom Rang 2, 8 vom Rang 3. Gemeinsames Profil (rang α, rang β): (1,1) ×27, (2,2) ×8.

Die acht Produkte mit α_t vom Rang 2 sind in der Zählung der Quelle m5, m13, m14, m20, m23, m24, m33, m35. Ihre α_t (Projektfassung, 3×2, zeilenweise):

| Produkt | α_t | in der Quelle |
|---|---|---|
| m5, m35 | [[−1, 1], [1, 0], [0, 0]] | (−a11 + a12 + a21) |
| m13, m23 | [[0, 1], [0, 0], [−1, 0]] | (−a13 + a21) |
| m14, m20 | [[0, 0], [0, 1], [1, −1]] und das Negative | (a13 + a22 − a23), (−a13 − a22 + a23) |
| m24, m33 | [[−1, 0], [1, −1], [0, 1]] | (−a11 + a12 − a22 + a23) |

Das sind vier Formen bis auf einen Faktor, jede zweimal. Das lässt sich ohne Programm an den Zeilen `multiplications` der Quelldatei ablesen: Eine Linearform in a11, …, a23 hat als 2×3-Matrix Rang 2 genau dann, wenn sie Einträge aus beiden Zeilen hat, die nicht in denselben Spalten im gleichen Verhältnis stehen. So hat (−a13 + a21) die Matrix [[0, 0, −1], [1, 0, 0]] vom Rang 2, (a12 − a13) die Matrix [[0, 1, −1], [0, 0, 0]] vom Rang 1.

**Zum Vergleich** die Datei `schemes/results/ZT/2x3x7_m35_ZT.json` derselben Quelle (SHA-256 `55d13495…c6d4d5`): 28/7 wie die Datei im Repo.

**Weitere Gegenbeispiele der Länge 5m** (alle angenommen, SHA-256 in `ergebnis.tsv`):

| m | α-Profil | Datei (Auswahl) | Lizenz |
|---|---|---|---|
| 3 | 11/4 | Perminov `schemes/results/addition_reduced_ZT/2x3x3_m15_cr43_cn77_ZT_reduced.json` und `…cr44_fv17_cn77…`; Lacelle `known/section3/2x3x3-r15-mizopl_2026-2200a8f.json`; über 𝔽₂ Lacelle `known/section3/2x3x3-r15-alphatensor_F2-0ef6ae7.json` | MIT bzw. keine |
| 6 | 22/8 | nur Lacelle `known/section6/2x3x6-r30-kauers_2026-4b3e0cf.json` | keine |
| 7 | 27/8 | Perminov `results/ZT/2x3x7_m35_ZT_v2.json`, drei Dateien `results/serendipitous_base/2x3x7_m35_…`; Lacelle `known/section7/2x3x7-r35-kauers_2026-3cf10a1.json`, `known/section7/7x2x3-r35-kauers_2026-7d96426.json` und weitere | MIT bzw. keine |
| 10 | 38/12 | Perminov `results/ZT/2x3x10_m50_ZT_v2.json` und drei `serendipitous_base` | MIT |
| 11 | 43/12 | Perminov `results/addition_reduced_ZT/2x3x11_m55_cr137_cn257_ZT_reduced.json` und sechs `serendipitous_base` | MIT |
| 13 | 49/16, 50/15, 51/14 | Perminov `results/ZT/2x3x13_m65_ZT_v2.json` (50/15) und fünf `serendipitous_base` | MIT |
| 14 | 55/15 | Perminov `serendipitous_base/2x3x14_m70_0dc046cf…`, `…_39ac26f0…` | MIT |
| 15 | 59/16 | Perminov `results/ZT/2x3x15_m75_ZT_v2.json` und vier `serendipitous_base` | MIT |
| 16 | 63/17 | Perminov `serendipitous_base/2x3x16_m80_80f2e138…` | MIT |

### Wiederholbare Rechnung

```
sh erkundung/s7-04/holen.sh /tmp/s704                    # Quellen an festen Commits holen (außerhalb des Repos)
python3 -I erkundung/s7-04/gegenprobe.py /tmp/s704 /tmp/s704out .  > ergebnis.tsv
python3 -I erkundung/s7-04/auswertung.py ergebnis.tsv
python3 -I pruefer/python/pruefer.py /tmp/s704out/3x2x7-r35-perm-m35-zt-v2.json
(cd pruefer/rust && cargo build --release) && pruefer/rust/target/release/pruefer /tmp/s704out/3x2x7-r35-perm-m35-zt-v2.json
```

`holen.sh` holt Perminov und Lacelle per `git` an den oben genannten Commits und die Lille-Dateien per `curl` (der Lille-Katalog hat keine Versionsnummer; maßgeblich sind die SHA-256 in `ergebnis.tsv`). `gegenprobe.py` braucht nur die Python-Standardbibliothek und rechnet exakt.

## 5. Beobachtungen (Status höchstens vermutet)

1. **Richtung der Abweichung.** Bei Länge 5m hat kein nachgerechnetes Verfahren weniger als m Formen α_t vom Rang 2. Das Profil 4m/m ist in allen Fällen das mit den wenigsten Formen vom Rang 2.
2. **Summe der Ränge.** In allen 252 Fällen gilt Σ_t rang(α_t) ≥ 6m und ebenso Σ_t rang(β_t) ≥ 6m (Spalten „min(sum rank … − 6m)“ der Auswertung, nie negativ). Bei Länge r heißt die erste Ungleichung |Ω| ≥ 6m − r. Für r = 5m gibt das |Ω| ≥ m mit Gleichheit genau beim Profil 4m/m; für r = 34, m = 7 gibt es |Ω| ≥ 8, also genau die Zahl aus G-18 (G2). Bei den Verfahren mit Länge über 5m fällt |Ω| unter m (etwa 20/2 bei m = 4, Länge 22), bleibt aber über 6m − r. Ob Σ_t rang(α_t) ≥ 6m allgemein gilt (vermutlich über eine Abflachung des Tensors, bei der jedes Rang-1-Stück von α_t einen Beitrag vom Rang 1 liefert), ist hier nicht untersucht; das gehört zu Frage 1 und ist kein Ergebnis dieses Auftrags.
3. **Formen vom Rang 2 mehrfach.** In vielen Verfahren kommen die Formen α_t vom Rang 2 in wenigen Klassen bis auf einen Faktor vor (Spalte „alpha_rang2_klassen_Q“ in `ergebnis.tsv`), etwa beim Gegenbeispiel 4 Klassen zu je 2, bei `3x2x6-r30-hk71` 3 Klassen zu je 2, beim Lille-Verfahren für m = 27 3 Klassen zu je 9. Das ist mit der Fasereigenschaft (FE) des Kerns verträglich, wurde aber nicht weiter verfolgt.
4. **Für die Einschätzung:** Eine Zielaussage „jedes Verfahren der Länge 5m hat genau 4m Formen vom Rang 1“ ist durch die Gegenbeispiele für m = 3, 6, 7, 10, 11, 13 bis 16 ausgeschlossen. Mit den Daten verträglich bleibt „mindestens m Formen vom Rang 2“ bzw. Σ_t rang(α_t) ≥ 6m.

## 6. Grenzen

- Nur öffentlich abgelegte Verfahren der drei genannten Sammlungen und des Repos. Keine Vollständigkeit; die Verfahren in Arbeiten ohne Datendatei (etwa HK71 selbst) sind nicht eigens übertragen.
- Viele Dateien sind voneinander abgeleitet (Lacelle übernimmt Perminov und AlphaTensor; Lille baut große m aus kleinen zusammen). Die Anzahlen in Abschnitt 3 zählen Dateien, nicht unabhängige Verfahren. Ob zwei Dateien äquivalente Verfahren sind, ist nicht bestimmt.
- Lille-Dateien mit Parametern (10) und Lacelle-Dateien ohne Koeffizienten (137) sind nicht geprüft und nicht gezählt.
- Die Profile sind an den Verfahren gezählt, wie sie veröffentlicht sind, nicht in der Normalform des Kerns; nach G-23 und G-26 (Rang) ändert die Normalform die Ränge nicht. Nullformen kommen in keinem der 252 vor (keine Hinweiszeilen der Prüfprogramme zu ganz nullen `u`).
- Die Rechnung ist eine Rechnung eines Subagenten mit einem eigenen Skript; Prüfung nach Abschnitt 5 hat nicht stattgefunden.

## 7. Dateien

- `erkundung/s7-04-gegenprobe.md`: diese Datei
- `erkundung/s7-04/holen.sh`: holt die Quellen an festen Commits in ein Verzeichnis außerhalb des Repos
- `erkundung/s7-04/gegenprobe.py`: Umrechnung, Aufruf des Prüfprogramms, Profile
- `erkundung/s7-04/auswertung.py`: Zusammenfassung nach m und Länge
- `erkundung/s7-04/ergebnis.tsv`: eine Zeile je Datei mit Quelle, SHA-256, Ergebnis des Prüfprogramms und Profilen; enthält keine fremden Koeffizienten
