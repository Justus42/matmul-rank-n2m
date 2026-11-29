# S7-07: Einordnung der Gegenbeispiele zum Profil 4m/m (Stufe 7, Runde 2)

> **Hinweis vorab.** Erkundung nach `PROTOKOLL.md` Version 0.9, Abschnitt 3, Stufe 7. Nichts in dieser Datei hat einen Status über **behauptet**. Kein Beweisangriff, keine Suche nach Verfahren, kein Umformen bekannter Verfahren über Vertauschen und Transponieren der Faktoren hinaus. Die Rechnungen sind Rechnungen eines Subagenten, keine Prüfung nach Abschnitt 5. Den Status setzt nur der Orchestrator.

- Auftrag: S7-07, Stufe 7, Runde 2. Rolle: Subagent (Erkundung), vergeben vom Orchestrator.
- Zweig: `claude/project-thread-d8pf4o`, Basis `main` bei `f225272`. Beginn und Ende stehen in den Git-Zeitstempeln der Commits dieses Zweigs.
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3 „Stufe 7“ im Wortlaut, 11.3), `STATUS.md`, `LOG.md`, `erkundung/s7-01-uebertragbarkeit.md` mit `erkundung/s7-01/`, `erkundung/s7-04-gegenprobe.md` mit `erkundung/s7-04/`, aus `lean/prosa/s6_327_bauplan.md` die Definitionen von (SC), (SN2), (FE) und die Zeilen G-09, G-17 bis G-22, `versuche/` (Verzeichnisliste, nichts zu dieser Frage). Nichts von S7-05, S7-06, S7-08. `archiv/` nicht gelesen.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen (nur lesender Abruf eines öffentlichen Repos), nichts ins Projektgedächtnis geschrieben. Keine Domain war gesperrt.
- Rechenaufwand: alle Läufe zusammen unter einer Minute auf einem Kern.

**Kennzeichen:** **[R]** gerechnet mit einem Programm aus `erkundung/s7-07/` (oder den dort aufgerufenen Prüfprogrammen), **[A]** abgelesen aus einer Datei des Repos, **[H]** eigene Herleitung, ungeprüft, **[V]** Vermutung.

---

## 1. Ergebnis in Kürze

1. **(a)** Das Verfahren für m = 7 (Perminov, `schemes/results/ZT/2x3x7_m35_ZT_v2.json`, Commit `f70078cd`, MIT, SHA-256 der Quelle `57627647…c76f9`) wird nach der Umrechnung aus S7-04 von `pruefer/python` und `pruefer/rust` angenommen. Sein Profil, mit eigenem Code exakt über ℚ gezählt: **27 Formen α_t vom Rang 1, 8 vom Rang 2**, Σ rk α_t = 43 = 6m + 1 [R]. Das bestätigt S7-04.
2. **(b)** An diesem Verfahren und an drei weiteren abweichenden (m = 3, 10, 13) gelten (SN2) und (FE) nach zufälligem Basiswechsel, K″ ist ein 𝒜-Modul, Θ(J³_0) ⊆ K″, und rk L = dim Q = m, dim Ŝ = 0 [R]. **Es fällt die Dimensionsbedingung aus (R1) aus:** dim K″ = 3m + δ mit δ = 1 (m = 3, 7) bzw. δ = 2 (m = 10, 13), für m = 7 also dim K″ = 22 statt 21. Ebenso fällt (R2) aus (Ŝ = 0, W_2 = 0), wie schon bei den Verfahren nach Hopcroft und Kerr. Damit liegt **kein Widerspruch zu S7-01** vor: S7-01 4.2 setzt (R1) voraus, und die Schranke „mit Spielraum“ aus S7-01 4.2 (6m − r ≤ |Ω| ≤ 6m − r + 2δ) wird eingehalten.
3. **Wo genau die Abweichung sitzt** [R, H]: Bei allen vier abweichenden Verfahren der Auswahl ist K″ = K′ ⊕ K^Ω wie bei den Verfahren mit 4m/m, aber eine Faser in Y verletzt |T_ξ| = 2·dim χ_ξK″ (G-18 (G2), letzter Teil). Bei m = 7 hat diese Faser 5 Elemente und d_ξ = 3. Allgemein gelten die Gleichungen (Abschnitt 4.1) |Ω| − (6m − r) = D_Y − 2ε und dim K″ − 3m = |Ω| − (6m − r) + ε, mit D_Y = Σ_Y (2d_ξ − |T_ξ|) und ε = dim K″|_Y − dim K′ ≥ 0. Beide Gleichungen gelten an allen 98 nachgerechneten Dateien [R].
4. **Über alle 98 Perminov- und Repo-Dateien der Länge 5m** [R]: (SN2), (FE), 𝒜-Modul, Θ(J³_0) ⊆ K″, K^Ω ⊆ K″, G-06, rk L = dim Q = m und dim Ŝ = 0 gelten überall. dim K″ = 3m gilt genau bei den 65 Dateien mit Profil 4m/m und ε = 0. Zwei Dateien haben das Profil 4m/m und trotzdem dim K″ > 3m (ε > 0). (R1) ist also an den Daten genau „4m/m und ε = 0“.
5. **(c)** Eine Zielaussage für die Familie kann das Profil 4m/m **nicht für alle Verfahren der Länge 5m** enthalten, auch nicht für alle mit (FE). Mit den Daten verträglich sind die schwächere Form Σ rk α_t ≥ 6m (S7-01 4.1, dort [H]) und die bedingte Form „(FE) und (R1) ⇒ 4m/m“ (S7-01 4.2). Die schwächere Form allein gibt keine Schranke für die Länge (nur r ≥ 3m). **Den Weg zur unteren Schranke bei Länge 5m − 1 berühren die Gegenbeispiele nicht unmittelbar**, weil sie die Länge 5m haben und über 5m − 1 nichts aussagen. Sie zeigen aber, dass dim K″ = 3m und Θ(J³_0) = K^Ω keine Folgen von (FE) und der Modul-Eigenschaft sind, sondern wie bei 7/34 aus der Länge kommen müssten (Abschnitt 5). Für m = 3 liegt ein abweichendes Verfahren sogar bei der kleinsten möglichen Länge 15.

---

## 2. (a) Nachprüfung des Verfahrens für m = 7

### 2.1 Quelle und Lizenz

| | |
|---|---|
| Quelle | github.com/dronperminov/FastMatrixMultiplication, Commit `f70078cd9d1674cbc9c27e71011d4d6dff771d40` |
| Datei | `schemes/results/ZT/2x3x7_m35_ZT_v2.json` |
| SHA-256 der Quelle | `57627647f8c25b1a786ad89eaabc26372e14e60609ad860e3aa0befe814c76f9` (gleich wie in S7-04) [R] |
| Lizenz | MIT, `LICENSE` am Commit gelesen: „MIT License … Copyright (c) 2025 Andrew Perminov“ [A] |
| Was ins Repo kommt | nur Fundstelle, Prüfsumme und Ergebnis; die Daten werden zur Laufzeit geholt (keine Kopie, weil dieser Auftrag `lit/LIZENZEN.md` nicht ändern darf) |

Geholt wurden nur die 114 Perminov-Dateien aus S7-04 (gleicher Commit, gleiche Auswahl wie `erkundung/s7-04/holen.sh` Teil 1), in ein Verzeichnis außerhalb des Repos. Lacelle (keine Lizenzdatei) und FMM-Lille (keine Lizenz) wurden nicht geholt.

### 2.2 Umrechnung und Prüfung

Die Umrechnung ins Projektformat macht unverändert `erkundung/s7-04/gegenprobe.py` (SHA-256 `e8d1ba6b…16567`): Transposition und eine zyklische Vertauschung der Faktoren, sonst nichts. Die Projektfassung `3x2x7-r35-perm-m35-zt-v2.json` (nicht im Repo) hat SHA-256 `5c6cc0d17ed97fcaf3ceb81e30031cb0bdf378d95a8888f7e7c4e920fc23c71d`, gleich wie in S7-04 [R].

Prüfprogramme des Projekts (Stand `f225272`; `pruefer/python/pruefer.py` SHA-256 `6eb07c98…60c1`, `pruefer/rust` mit `cargo build --release`):

```
$ python3 -I pruefer/python/pruefer.py 3x2x7-r35-perm-m35-zt-v2.json
ANGENOMMEN 3x2x7-r35-perm-m35-zt-v2 3x2x7 rank=35 ring=Z
$ pruefer/rust/target/release/pruefer 3x2x7-r35-perm-m35-zt-v2.json
ANGENOMMEN 3x2x7-r35-perm-m35-zt-v2 3x2x7 rank=35 ring=Z
```

Beide mit Rückgabewert 0 [R]. Ebenso angenommen von beiden: die übrigen sechs Dateien der Auswahl in Abschnitt 3 [R]. Hinweis: Der Auftrag nennt „ein Prüfprogramm aus `verfahren/`“; die Prüfprogramme des Projekts liegen unter `pruefer/`, `verfahren/` enthält nur Verfahren und Berichte. Benutzt sind die beiden unter `pruefer/`.

### 2.3 Profil

Gezählt von `erkundung/s7-07/einordnung.py` mit eigenem Rangcode (exakt mit `Fraction`, unabhängig von `profile()` aus S7-04): α_t als 3×2-Matrix (Feld `u`). Ergebnis: **27 vom Rang 1, 8 vom Rang 2**, Σ rk α_t = 43, Überschuss Σ rk α_t − 6m = 1 [R]. Nach Basiswechsel und Skalierung modulo p = 2³¹ − 1 sind die Ränge dieselben (Feld `ranks_modp_equal_exact`, drei Zufallszahlen) [R]. Die acht Formen vom Rang 2 liegen nach Skalierung in vier Fasern zu je zwei Elementen mit gleichem α̂_t; das passt zu den vier Klassen zu je zwei aus S7-04 Abschnitt 4 [R].

---

## 3. (b) Größen aus S7-01 und dem Bauplan an abweichenden Verfahren

### 3.1 Was gerechnet wurde

`erkundung/s7-07/einordnung.py` ruft für jede Datei `analyse()` aus `erkundung/s7-01/hk_invarianten.py` auf (unverändert, SHA-256 `10bd38b7…e94c`; zufälliger Basiswechsel modulo p wie in K-10, Skalierung wie in K-12, dann (SN1), (SN2), (FE), Restfall-Größen, J, K′, K″, J³_0, Θ, W_2, Fasern) und rechnet mit derselben Normalform (gleiche Zufallszahl, gleicher Verbrauch des Zufallsgenerators) zusätzlich:

- δ := dim K″ − 3m und den Überschuss Σ rk α_t − 6m = |Ω| − (6m − r) (für r = 5m: |Ω| − m),
- den kleinsten 𝒜-Modul, der K′ enthält, und ob Θ(J³_0) darin liegt,
- ob K^r = K″ + b_0·K′ (G-06),
- je Faser ξ: |T_ξ|, d_ξ := dim χ_ξK″, Typ (Y oder Ω), ob α̂ auf der Faser gleich und b_0 konstant ist,
- dim(K″ ∩ K^Ω), dim Θ(J³_0), ob K″ = K′ ⊕ Θ(J³_0) und ob K″ = K′ ⊕ K^Ω,
- dim K″|_Y (Einschränkung auf die Indizes in Y), ε := dim K″|_Y − dim K′ und D_Y := Σ_{ξ ⊆ Y} (2d_ξ − |T_ξ|).

Alles über GF(p) mit zufälligem (S, T). Das zeigt das Verhalten einer generischen Normalform nur mit hoher Wahrscheinlichkeit, nicht sicher (wie in S7-01 4.3). Drei Zufallszahlen (1, 2, 3) geben bei allen sieben Dateien der Auswahl dieselben Werte [R]. Ausgabe wörtlich: `erkundung/s7-07/ausgabe-auswahl.jsonl`.

### 3.2 Auswahl: vier abweichende Verfahren und drei Vergleichsverfahren

Alle aus Perminov (MIT), Commit `f70078cd`; Pfade relativ zu `schemes/`. „Vergleich“ heißt: Verfahren derselben Quelle mit Profil 4m/m.

| | m3 abw. | m3 Vgl. | **m7 abw.** | m7 Vgl. | m10 abw. | m10 Vgl. | m13 abw. |
|---|---|---|---|---|---|---|---|
| Datei | `results/addition_reduced_ZT/2x3x3_m15_cr43_cn77_ZT_reduced.json` (Einbettung 1) | `known/alpha_tensor/2x3x3_m15_ZT.json` (Einbettung 1) | `results/ZT/2x3x7_m35_ZT_v2.json` | `results/ZT/2x3x7_m35_ZT.json` | `results/ZT/2x3x10_m50_ZT_v2.json` | `results/ZT/2x3x10_m50_ZT.json` | `results/ZT/2x3x13_m65_ZT_v2.json` |
| r | 15 | 15 | 35 | 35 | 50 | 50 | 65 |
| Profil α (ℚ) | 11/4 | 12/3 | **27/8** | 28/7 | 38/12 | 40/10 | 50/15 |
| Überschuss Σ rk α − 6m | 1 | 0 | **1** | 0 | 2 | 0 | 2 |
| (SN2), (FE) | ja, ja | ja, ja | ja, ja | ja, ja | ja, ja | ja, ja | ja, ja |
| dim Q, rk L, rk H, dim N, Δ, dim Ŝ | 3, 3, 2, 1, 1, 0 | 3, 3, 2, 1, 1, 0 | **7, 7, 6, 1, 5, 0** | 7, 7, 6, 1, 5, 0 | 10, 10, 8, 2, 6, 0 | 10, 10, 7, 3, 4, 0 | 13, 13, 11, 2, 9, 0 |
| dim K′ | 6 | 6 | 14 | 14 | 20 | 20 | 26 |
| dim K″ (3m) | 10 (9) | 9 (9) | **22 (21)** | 21 (21) | 32 (30) | 30 (30) | 41 (39) |
| δ = dim K″ − 3m | 1 | 0 | **1** | 0 | 2 | 0 | 2 |
| K″ 𝒜-Modul; = 𝒜-Hülle von K′ | ja; ja | ja; ja | ja; ja | ja; ja | ja; ja | ja; ja | ja; ja |
| dim J³_0 = dim Θ(J³_0); Θ ⊆ K″; Θ ⊆ K^Ω | 3; ja; ja | 3; ja; ja | **7; ja; ja** | 7; ja; ja | 10; ja; ja | 10; ja; ja | 13; ja; ja |
| \|Ω\| = dim K^Ω | 4 | 3 | **8** | 7 | 12 | 10 | 15 |
| Θ(J³_0) = K^Ω | nein | ja | **nein** | ja | nein | ja | nein |
| K″ = K′ ⊕ K^Ω | ja | ja | ja | ja | ja | ja | ja |
| K″ = K′ ⊕ Θ(J³_0) | nein | ja | **nein** | ja | nein | ja | nein |
| G-06: K^r = K″ + b_0K′ | ja | ja | ja | ja | ja | ja | ja |
| dim K″\|_Y, ε | 6, 0 | 6, 0 | 14, 0 | 14, 0 | 20, 0 | 20, 0 | 26, 0 |
| Fasern in Y mit \|T_ξ\| ≠ 2d_ξ: (\|T_ξ\|, d_ξ) | (1, 1) | – | **(5, 3)** | – | (4, 3) | – | (6, 4) |
| D_Y | 1 | 0 | **1** | 0 | 2 | 0 | 2 |
| Fasern in Ω: Größen (je α̂ gleich, b_0 konstant, d_ξ = \|T_ξ\|) | 1,1,1,1 | 1,1,1 | 2,2,2,2 | 2,2,2,1 | 3,3,3,3 | 2,2,2,1,1,1,1 | 4,4,4,3 |
| dim W_2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Alle Werte [R], Zufallszahlen 1 bis 3 gleich.

### 3.3 Welche Voraussetzung ausfällt

S7-01 verwendet (Abschnitt 2.3) für ein Verfahren mit (SC) und (FE):

- **(R1)** K″ ist ein 𝒜-Modul, Θ(J³_0) ⊆ K″, und dim K″ = 3m.
- **(R2)** J³_0 ⊆ (W_2·P_2)³.

An den vier abweichenden Verfahren [R]:

| Bedingung | m3 | m7 | m10 | m13 |
|---|---|---|---|---|
| (SC) nach Skalierung, (SN2) | ja | ja | ja | ja |
| (FE) | ja | ja | ja | ja |
| (R1), Teil „K″ ist 𝒜-Modul“ | ja | ja | ja | ja |
| (R1), Teil „Θ(J³_0) ⊆ K″“ | ja | ja | ja | ja |
| **(R1), Teil „dim K″ = 3m“** | **nein (10)** | **nein (22)** | **nein (32)** | **nein (41)** |
| (R2) | nein (W_2 = 0, J³_0 ≠ 0) | nein | nein | nein |

**Lesart** [H]: Die Aussage S7-01 4.2 („(FE) und (R1) ⇒ |Y| = 2r − 6m, |Ω| = 6m − r“) ist auf diese Verfahren nicht anwendbar, weil die Dimensionsbedingung von (R1) fehlt. Ein Widerspruch zu S7-01 entsteht nicht. Die Zusatzaussage „mit Spielraum“ aus S7-01 4.2 („𝒜-Modul, Θ(J³_0) ⊆ K″, dim K″ = 3m + δ ⇒ 6m − r ≤ |Ω| ≤ 6m − r + 2δ“) ist anwendbar und stimmt: m = 7 mit δ = 1 gibt 7 ≤ 8 ≤ 9, m = 10 mit δ = 2 gibt 10 ≤ 12 ≤ 14, m = 3 gibt 3 ≤ 4 ≤ 5, m = 13 gibt 13 ≤ 15 ≤ 17. Die untere Schranke |Ω| ≥ 6m − r (S7-01 4.1) gilt ebenfalls. (R2) fällt aus wie bei den Verfahren nach Hopcroft und Kerr (S7-01 4.3); das betrifft das Gerüst „(FE), (R1), (R2) ⇒ r = 6m“ aus S7-01 4.4, das dort ohnehin an (R2) scheitert.

Im Vergleich mit den Aussagen des Bauplans, mit allgemeinem m gelesen [R, H]:

| Aussage (Bauplan) | Teil | m7 abweichend | m7 Vergleich 28/7 |
|---|---|---|---|
| G-06 | K^r = K″ + b_0K′, dim K″ ≥ 3m | gilt (22 ≥ 21) | gilt |
| G-07 (allgemeine Fassung S7-01) | dim J³_0 = 2m − rk L, Θ injektiv, Θ(J³_0) ∩ K′ = 0 | gilt (7) | gilt |
| G-09 / G-17 (GM) | dim K″ = 3m | **fällt aus** | gilt |
| G-17 (GM) | K″ 𝒜-Modul | gilt | gilt |
| G-17 (GM) | K″ = K′ ⊕ Θ(J³_0) | **fällt aus** (dim 14 + 7 = 21 < 22) | gilt |
| G-17 (GM) | J³_0 ⊆ (w·P_2)³ | fällt aus (kein w, W_2 = 0) | fällt aus |
| G-18 (G0), (G1) | Fasern rein Y oder rein Ω, α̂ auf Ω-Fasern gleich | gilt | gilt |
| G-18 (G2) | \|Y\| = 2r − 6m, \|Ω\| = 6m − r | **fällt aus** (27, 8 statt 28, 7) | gilt |
| G-18 (G2) | \|T_ξ\| = 2d_ξ auf Y-Fasern | **fällt aus** an einer Faser (5, 3) | gilt |
| G-18 (G3) | K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω | gilt | gilt |
| G-18 (G3) | Θ(J³_0) = K^Ω | **fällt aus** (7 < 8) | gilt |
| G-19 | Ω-Fasern einelementig | fällt aus (Größe 2) | fällt aus (2, 2, 2, 1) |
| G-20 | dim K″\|_Y = dim K′ | gilt (14) | gilt |

Bei m7 abweichend fällt also genau die Kette „dim K″ = 3m ⇔ Θ(J³_0) = K^Ω ⇔ \|Ω\| = 6m − r ⇔ alle Y-Fasern mit \|T_ξ\| = 2d_ξ“ aus; der Rest des Bildes ist derselbe wie beim Vergleichsverfahren. Dass G-19 (einelementige Ω-Fasern) auch beim Vergleichsverfahren ausfällt, liegt an dim W_2 = 0 statt 1 und hat mit dem Profil nichts zu tun (so schon bei `3x2x6-r30-hk71` in S7-01 4.3).

---

## 4. Alle Perminov-Verfahren der Länge 5m

### 4.1 Zwei Gleichungen

[H] Sei ein skaliertes Verfahren der Länge r mit (FE) gegeben, K″ ein 𝒜-Modul und K^Ω ⊆ K″. Dann ist K″ = ⊕_ξ χ_ξK″ (G-16), und:

- dim K″ = dim K″|_Y + dim(K″ ∩ K^Ω) = dim K″|_Y + |Ω| (Kern der Einschränkung auf Y ist K″ ∩ K^Ω).
- K′ ∩ K^Ω = 0 (gilt an allen Daten; bei 7/34 G-18 (G3)), also ist K′ → K″|_Y injektiv und ε := dim K″|_Y − dim K′ ≥ 0. Mit dim K′ = r − 3m:

  **dim K″ − 3m = |Ω| − (6m − r) + ε.**

- Σ_{ξ ⊆ Y} d_ξ = dim K″|_Y und |Y| = Σ_{ξ ⊆ Y} |T_ξ| = 2·dim K″|_Y − D_Y. Mit |Y| = r − |Ω|:

  **|Ω| − (6m − r) = D_Y − 2ε.**

Der Überschuss |Ω| − (6m − r) = Σ rk α_t − 6m ist nach S7-01 4.1 nie negativ. Also ist dim K″ = 3m genau dann, wenn das Profil randscharf ist (Σ rk α_t = 6m, bei r = 5m also 4m/m) **und** ε = 0. Das ist die Umkehrung von S7-01 4.2 unter den genannten Annahmen.

### 4.2 Rechnung über alle Dateien

`python3 -I erkundung/s7-07/einordnung.py <dir> alle 1` läuft über alle Projektdateien der Länge 5m aus der Umrechnung (Perminov und die drei Dateien in `verfahren/`, für m = 3 nur Einbettung 1), Zufallszahl 1. Ausgabe wörtlich: `erkundung/s7-07/ausgabe-alle.jsonl`; Zählung mit `erkundung/s7-07/zusammenfassung.py`, Ausgabe `erkundung/s7-07/zusammenfassung-ausgabe.txt` [R]:

| | Anzahl |
|---|---|
| Dateien (m = 3 bis 16) | 98 |
| übersprungen (nicht ganzzahlig, `hk_invarianten.py` liest nur ganze Zahlen) | 1 (`2x3x7_m35_7eb3b298…_Q.json`, Profil 28/7 laut S7-04) |
| Profil 4m/m / abweichend | 67 / 31 |
| (SN2), (FE), K″ 𝒜-Modul, Θ(J³_0) ⊆ K″, K^Ω ⊆ K″, G-06 | je 98 |
| rk L = dim Q = m, dim Θ(J³_0) = m, dim Ŝ = 0, dim W_2 = 0 | je 98 |
| beide Gleichungen aus 4.1 | 98 |
| dim K″ = 3m | 65 |
| dim K″ = 3m ⇔ (4m/m und ε = 0) | 98 |
| 4m/m mit ε > 0 | 2 |
| abweichend mit ε = 0 (wie m7) | 28 |
| abweichend mit ε > 0 | 3 |

Die zwei Dateien mit Profil 4m/m und ε > 0 (also dim K″ > 3m, (R1) verletzt, trotzdem 4m/m) [R]:

- `results/serendipitous_base/2x3x4_m20_a6efbc098bdd86b5f3e20276b031f69215ccddcf_ZT.json`: dim K″ = 13 = 3·4 + 1, ε = 1, D_Y = 2.
- `results/serendipitous_base/2x3x13_m65_2f3eee92e9c7fd0d8cc2675ea6432d6988720413_ZT.json`: dim K″ = 41 = 3·13 + 2, ε = 2, D_Y = 4.

Bei ihnen ist K″ ≠ K′ ⊕ K^Ω, und G-20 (dim K″|_Y = dim K′) fällt aus. Das Profil 4m/m folgt also aus (R1), aber nicht umgekehrt.

### 4.3 Was nicht geprüft ist

- Lacelle und FMM-Lille sind nicht einbezogen (keine Lizenz; nur Perminov und das Repo), ebenso Einbettung 2 für m = 3.
- Alles über GF(p) mit einem zufälligen (S, T) (Auswahl: drei). Kein Beweis, dass die Größen für jede generische Normalform gleich sind.
- Die Gleichungen in 4.1 sind eine kurze eigene Herleitung [H], von niemandem gegengelesen.

---

## 5. (c) Folgen für eine Zielaussage zur Familie ⟨3,2,m⟩

### 5.1 Kann eine Zielaussage das Profil 4m/m enthalten?

- **Nicht als Aussage über alle Verfahren der Länge 5m** [R]: Sie ist durch die abweichenden Verfahren für m = 3, 7, 10, 11, 13 bis 16 widerlegt (S7-04; hier für m = 3, 7, 10, 13 nachgerechnet und für 31 Perminov-Dateien gezählt). Auch die Einschränkung auf Verfahren mit (FE) oder (SN2) hilft nicht: Beide gelten nach generischem Basiswechsel an allen 98 Dateien.
- **Nicht als Aussage über alle Verfahren kleinster Länge** [R, A]: Für m = 3 hat das abweichende Verfahren die Länge 15. Nach `lit/WACHE.md` (Tabelle, Zeile zu ⟨2,3,3⟩) ist R(⟨2,3,3⟩) = 15 [A, Literatur, im Projekt nicht geprüft]; ⌈(24·3 + 2)/5⌉ = 15 ist auch Yangs Schranke. Schon bei der kleinsten Länge ist das Profil also nicht festgelegt.
- **Als bedingte Aussage ja** [H]: „(SC), (FE), (R1) ⇒ |Y| = 2r − 6m, |Ω| = 6m − r“ (S7-01 4.2) ist mit allen Daten verträglich, ebenso die Umkehrung aus 4.1 („… ⇒ dim K″ = 3m genau bei Randschärfe und ε = 0“). Diese Fassung sagt aber nur, was aus (R1) folgt, nicht, wann (R1) gilt.
- **Die schwächere Form Σ_t rk α_t ≥ 6m** (gleichwertig |Ω| ≥ 6m − r ohne Nullformen; S7-01 4.1, dort [H] mit zwei Wegen) ist mit allen Daten verträglich (S7-04: 252 Fälle; hier 98). Als Zielaussage ist sie schwach: Allein gibt sie wegen rk α_t ≤ 2 nur r ≥ 3m [H] und keine Schranke über Yang hinaus.

### 5.2 Berühren die Gegenbeispiele den Weg zur unteren Schranke bei Länge 5m − 1?

**Nicht unmittelbar** [H]. Die Gegenbeispiele haben die Länge 5m. Eine Aussage der Art „es gibt kein Verfahren der Länge 5m − 1“ oder „jedes Verfahren der Länge 5m − 1 mit (FE) erfüllt (R1) und (R2)“ wird durch sie weder widerlegt noch gestützt. Zum Vergleich: Bei m = 7 ist 5m − 1 = 34 genau Yangs Schranke, und dort erzwingt der Restfall (G-01) über G-05, G-10 bis G-13 und G-09 die Gleichung dim K″ = 21 = 3m; die Verfahren der Länge 35, abweichend oder nicht, haben einen anderen Restfall (dim Q = 7, dim Ŝ = 0) und liegen außerhalb dieser Kette.

**Mittelbar ja, an zwei Stellen** [H, V]:

1. Die Gegenbeispiele zeigen an konkreten Verfahren, dass dim K″ = 3m (und damit Θ(J³_0) = K^Ω, |Ω| = 6m − r) **keine Folge** von (FE), der 𝒜-Modul-Eigenschaft von K″ und Θ(J³_0) ⊆ K″ ist. Ein Weg für die Familie kann (R1) also nicht aus diesen allgemeinen Eigenschaften gewinnen, sondern nur aus der Länge, wie bei 7/34 über den Restfall. Für r = 5m − 1 und m ≥ 8 lassen die Ungleichungen des Restfalls nach S7-01 2.2 mehrere Fälle zu, darunter solche mit Ŝ = 0 (Beispiel m = 8, r = 39: (7, 5, 3, 3, 0)). Bei Ŝ = 0 ist W_2 = 0, und (R2) kann für r < 6m nicht gelten (S7-01 4.4). Diese Lücke besteht unabhängig von den Gegenbeispielen; die Gegenbeispiele fügen eine zweite hinzu: Auch dim K″ = 3m bräuchte bei 5m − 1 einen eigenen Grund.
2. Die Teile des Kerns, die an dim K″ = 3m hängen, sind nach 3.3 G-17 (dim K″, K″ = K′ ⊕ Θ(J³_0)), G-18 (G2) und (G3) (Θ(J³_0) = K^Ω) und über diese G-19 (Schritt K^Ω = Θ(J³_0) ⊆ 𝒜·w). Ein Ersatz mit δ > 0 müsste ohne K^Ω = Θ(J³_0) auskommen. Ob der Schluss „W_2 verschwindet auf Ω“ (G-21) und das Gerüst aus S7-01 4.4 eine Fassung mit δ > 0 zulassen, ist hier nicht untersucht [V]; das wäre ein Beweisangriff und gehört nicht zu diesem Auftrag.

### 5.3 Zusammengefasst für die Einschätzung

- Das Profil 4m/m ist an den Daten **gleichwertig zur Randschärfe Σ rk α_t = 6m** bei r = 5m, aber **nicht** gleichwertig zu (R1): (R1) ist an den Daten genau „randscharf und ε = 0“ (98 von 98) [R].
- Eine Zielaussage zur Familie, die die Mittel des Kerns benutzt, kann 4m/m nur als Folge von (R1) enthalten. Die tragende Frage ist dann, ob bei Länge 5m − 1 (oder zwischen Yangs Schranke und 5m − 1) etwas dim K″ = 3m und Ŝ ≠ 0 erzwingt [V]. Die Gegenbeispiele beantworten das nicht; sie zeigen nur, dass es bei Länge 5m nicht erzwungen ist.
- Eine mögliche Gegenprobe für eine künftige Zielaussage [V]: Jede Aussage, die (R1) oder |Ω| = 6m − r aus Bedingungen folgert, die auch bei Länge 5m gelten (etwa (FE), 𝒜-Modul, Θ ⊆ K″, rk L = dim Q), lässt sich an `2x3x7_m35_ZT_v2.json` und den übrigen 30 abweichenden Dateien prüfen; die Rechnung dafür liegt mit `einordnung.py` vor.

---

## 6. Wiederholbare Rechnung

```
# Perminov an festem Commit holen (nur Teil 1 von erkundung/s7-04/holen.sh), außerhalb des Repos
D=/tmp/s707 && mkdir -p $D/lille && cd $D
git clone -q --filter=blob:none --no-checkout https://github.com/dronperminov/FastMatrixMultiplication.git perm
cd perm && C=f70078cd9d1674cbc9c27e71011d4d6dff771d40 && git checkout -q $C -- LICENSE
git ls-tree -r --name-only $C schemes | grep -E '\.json$' \
  | grep -E '/(2x3x[0-9]+|3x2x[0-9]+|2x[0-9]+x3|3x[0-9]+x2|[0-9]+x2x3|[0-9]+x3x2)_' > ../perm_liste.txt
xargs git checkout -q $C -- < ../perm_liste.txt
cd <repo>
python3 -I erkundung/s7-04/gegenprobe.py $D $D/out . > /dev/null      # Umrechnung + pruefer/python
python3 -I pruefer/python/pruefer.py $D/out/3x2x7-r35-perm-m35-zt-v2.json
(cd pruefer/rust && cargo build --release) && pruefer/rust/target/release/pruefer $D/out/3x2x7-r35-perm-m35-zt-v2.json
python3 -I erkundung/s7-07/einordnung.py $D/out 1 2 3   > erkundung/s7-07/ausgabe-auswahl.jsonl
python3 -I erkundung/s7-07/einordnung.py $D/out alle 1  > erkundung/s7-07/ausgabe-alle.jsonl
python3 -I erkundung/s7-07/zusammenfassung.py erkundung/s7-07/ausgabe-alle.jsonl
```

Laufzeiten: Umrechnung etwa 9 s, Auswahl mit drei Zufallszahlen etwa 3 s, alle Dateien etwa 24 s, je auf einem Kern. `gegenprobe.py` erwartet ein Verzeichnis `lille/` (hier leer). Die Ausgabedateien enthalten keine fremden Koeffizienten, nur Dateinamen und Invarianten.

## 7. Dateien

- `erkundung/s7-07-einordnung-gegenbeispiel.md`: diese Datei
- `erkundung/s7-07/einordnung.py`: Größen des Kerns an Projektdateien (benutzt `erkundung/s7-01/hk_invarianten.py` unverändert)
- `erkundung/s7-07/zusammenfassung.py`: Zählung über `ausgabe-alle.jsonl`
- `erkundung/s7-07/ausgabe-auswahl.jsonl`, `ausgabe-alle.jsonl`, `zusammenfassung-ausgabe.txt`: Ausgaben wörtlich

## 8. Verbrauch

- Subagenten: keine. Fremdmodell-Anfragen: keine.
- Rechenzeit: zusammen unter einer Minute auf einem Kern.
- Dauer: aus den Git-Zeitstempeln des Zweigs.
