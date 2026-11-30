# S10-07: Rechnung zu J·P_d, K′·P_d, e, δ, η und V_0 an elf Verfahren

> **Hinweis vorab.** Erkundung nach `PROTOKOLL.md` Version 0.12, Abschnitt 3, Stufe 10, Frage 4. Nichts in dieser Datei hat einen Status über **behauptet**. Die Zahlen sind Rechnungen eines Subagenten, keine Prüfung nach Abschnitt 5. Den Status setzt nur der Orchestrator. Kein Beweisangriff, keine Suche nach Verfahren, kein Umbau bekannter Verfahren zu neuen.

- Auftrag: S10-07, Stufe 10, Runde 2. Rolle: Subagent (Erkundung), vergeben vom Orchestrator.
- Zweig: `claude/project-thread-7nm8gu`, Basis `main` bei `ce0c348`. Beginn und Ende stehen in den Git-Zeitstempeln der Commits dieses Zweigs.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` (Abschnitt 3 „Stufe 7“ und „Stufe 10“, Abschnitt 6, Abschnitt 11); `STATUS.md` (Stand und Sperren); das Ende von `LOG.md`; `versuche/` (Dateiliste und Suche nach „Hilbert“, „P_d“, „invariant“: nichts zu dieser Frage); `erkundung/s10-01-lemma-ungleichung.md` ganz; aus `erkundung/s10-03-pruefbericht.md` Abschnitt 0 und die Befunde; `erkundung/s7-01/hk_invarianten.py`; `erkundung/s7-07-einordnung-gegenbeispiel.md` (Abschnitte 1 bis 3 und 6); `erkundung/s7-04/holen.sh`; aus `erkundung/s7-04-gegenprobe.md` die Abschnitte 1 und 2; `erkundung/s7-04/gegenprobe.py` (Aufruf); `erkundung/s10-01/gegenprobe.py` (Teile zum Basiswechsel). Für die Bedeutung von P_d habe ich die Fundstellen von „P_d“ und „P_2“ im Repo mit `grep` gesucht (Abschnitt 2.1).
- Nicht gelesen: die Dateien von S10-04, S10-05 und S10-06; `archiv/`; `pruefvermerke/`; `erkundung/astra-erweiterung/`. Aus `erkundung/gemini-frage/pruefdatei.md` habe ich nur die `grep`-Treffer zur Schreibweise v·P_d gesehen (Abschnitt 2.1), keine Aussage daraus benutzt.
- Eingeblendet waren der Index des Projektgedächtnisses und die Einzeleinträge `verfahren-datenformat`, `hk-verfahren-a10`, `verfahren-randfaelle-s1-04` und `pruefer-python-s1-07` (Datenformat und Prüfprogramme). Benutzt habe ich daraus nichts, was nicht auch in `verfahren/README.md` und `pruefer/` steht.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen (nur lesender Abruf eines öffentlichen Repos über `git clone`, ohne geänderte Kennung), nichts ins Projektgedächtnis geschrieben. Keine Domain war gesperrt.
- Rechenaufwand: zwei Läufe des Programms, etwa 35 s und 11 s auf einem Kern; Umrechnung etwa 9 s; Nachrechnung mit beiden Prüfprogrammen wenige Sekunden.

**Kennzeichen:** **[R]** gerechnet mit dem Programm aus `erkundung/s10-07/`, **[A]** abgelesen aus einer Datei des Repos, **[H]** eigene Herleitung, ohne Prüfung.

---

## 1. Ergebnis in Kürze

1. **Kein Verstoß.** An allen elf Verfahren gelten dim V_0 ≤ 2e und e ≤ 2δ + 2η, in jedem der 13 Läufe je Verfahren [R]. Es ist überall **dim V_0 = 0**; die Schranke 2e wird also nirgends knapp.
2. **e bei den sieben Verfahren aus S7-07:** e = 1, 0, 1, 0, 2, 0, 2 (in der Reihenfolge m3 abweichend, m3 Vergleich, m7 abweichend, m7 Vergleich, m10 abweichend, m10 Vergleich, m13 abweichend). e ist also **nicht** überall 0; e = 0 genau bei den Verfahren mit Profil 4m/m. Bei den vier Verfahren aus `verfahren/` ist e = 0, wie S10-01 sagt [R].
3. **Muster zu sehen**, und zwar bei allen zehn Verfahren für ⟨3,2,m⟩ (alle haben die Länge r = 5m) [R]:
   - dim J·P_d = m, 2m, 3m + e, 3m + e, … (Stillstand ab d = 2);
   - dim K′·P_d = 2m, 3m + e, 3m + e, … (Stillstand ab d = 1, also ist K″ schon ein 𝒜-Modul);
   - J·P_1 = K′ als Räume, also J·P_{d+1} = K′·P_d für alle d;
   - **δ = e, η = 0, dim V_0 = 0.** Die Ungleichung (B) lautet dann e ≤ 2e und gilt mit Spielraum e; Gleichheit nur bei e = 0;
   - K^Ω ⊆ K″ und K′ ∩ K^Ω = 0, mit dim K″ = dim K′ + |Ω|, also K″ = K′ ⊕ K^Ω. Daraus und aus r = 5m folgt δ = e durch Zählen (Abschnitt 5.2, [H]).
4. **Das einzige Verfahren für n = 4** (`4x2x4-r26-s001`, r = 26 = 6m + 2) folgt dem Muster nicht: dim J·P_d = 4, 10, 17, 18, 18, dim K′·P_d = 10, 17, 18, 18, also e = 0, δ = 1, η = 1, dim V_0 = 0; K″ ist kein 𝒜-Modul, und dim K″ = 17 > dim K′ + |Ω| = 16. Aus einem einzigen Verfahren lässt sich für n = 4 kein Muster ablesen.
5. Alle Zahlen sind exakt über **ℚ** gerechnet (Python `fractions.Fraction`, keine Gleitkommazahlen) und hängen in 13 zufälligen Basiswechseln je Verfahren nicht vom Basiswechsel ab. Nur (FE) und die Zahl der Fasern ändern sich, und nur bei kleinen Einträgen von S, T (Abschnitt 3.3).

---

## 2. Definitionen, wie das Programm sie rechnet

### 2.1 P_d

**P_d** ist der Raum der Polynome vom Grad ≤ d in den Unbestimmten x_1, …, x_{n−1} über ℚ. Ein Polynom f wirkt auf ℚ^r punktweise durch (f·v)(t) = f(a_1(t), …, a_{n−1}(t))·v(t). Für einen Unterraum X ⊆ ℚ^r ist **X·P_d** = span{f·x : x ∈ X, deg f ≤ d}.

Begründung der Wahl [A]: So steht es in `erkundung/s10-01-lemma-ungleichung.md` 1.3 (𝒜 = K[x_1, x_2], f wirkt durch Auswertung an ξ(t); für allgemeines n in 5.1 mit n − 1 Variablen) und als Schreibweise v·P_d = {v·G(a_1, a_2) : deg G ≤ d} mit dim P_d = (d+1)(d+2)/2 an den `grep`-Treffern in `erkundung/gemini-frage/pruefdatei.md`. Gleichwertig mit „Polynome vom Grad ≤ d in den a_i“, wie der Auftrag sagt, wenn man a_0 = 1 mitzählt.

Das Programm rechnet X·P_0 = X und X·P_{d+1} = X·P_d + a_1·(X·P_d) + … + a_{n−1}·(X·P_d). Das ist dieselbe Folge, weil jedes Monom vom Grad d + 1 ein a_i mal ein Monom vom Grad d ist. Sobald dim X·P_{d+1} = dim X·P_d, ist X·P_d ein 𝒜-Modul und die Folge bleibt stehen („Stillstand“); das Programm rechnet bis zum ersten Mal, an dem zwei aufeinanderfolgende Werte gleich sind, und gibt diesen zweiten Wert noch mit aus.

### 2.2 Normalform

Ein Verfahren ist eine Liste von Tripeln (u, v, w) im Projektformat (`verfahren/README.md`): u ist die n×2-Koeffizientenmatrix von α_t, v die 2×m-Matrix von β_t, w die n×m-Matrix C_t. Wie in S7-01 (K-10, K-12) und in `erkundung/s10-01/gegenprobe.py`:

1. Brent-Gleichungen exakt über ℚ nachrechnen.
2. Zufälliger Basiswechsel: S ∈ GL_n(ℚ), T ∈ GL_2(ℚ) mit ganzen Einträgen in [−R, R], α′_t(A) = α_t(SAT), β′_t(B) = β_t(T⁻¹B), C′_t = S⁻¹C_t; neu ziehen, bis alle α′_t(e_00) ≠ 0.
3. Skalieren, damit α_t(e_00) = 1 (das ist (SC)); C_t wird mit dem Faktor mal genommen.
4. Brent-Gleichungen erneut nachrechnen; Ränge der α_t müssen gleich bleiben.

### 2.3 Größen

In der Normalform, Schreibweise von S10-01 (1.3 und 5.1):

| Zeichen | wie gerechnet |
|---|---|
| a_i, q_k | a_i(t) = α_t(e_{i0}) (i = 0, …, n−1; a_0 = 1), q_k(t) = β_t(e_{1k}) |
| W, **K′** | W(v) = Σ_t v(t)·C_t ∈ ℚ^{n×m}; K′ = ker W (Nullraum der nm×r-Matrix) |
| **J** | span{q_1, …, q_m} |
| **J·P_d, K′·P_d** | wie 2.1 |
| **K″** | K′·P_1 = K′ + a_1·K′ + … + a_{n−1}·K′ |
| **M** | K′·P_d beim Stillstand, der kleinste 𝒜-Modul, der K′ enthält |
| **e** | Σ_t rk α_t − 2nm (für n = 3: Σ_t rk α_t − 6m) |
| **δ** | dim K″ − nm |
| **η** | dim M − dim K″ |
| D_N | {g ∈ J : a_i·g ∈ J für i = 1, …, n−1} |
| **V_0** | {g ∈ D_N : a_i·g ∈ D_N für i = 1, …, n−1} (S10-01, G5 und 5.1; für n = 3 gleich f_0(Ŝ)) |
| Y, Ω | {t : rk α_t = 1}, {t : rk α_t = 2} |
| K^Ω | Vektoren mit Träger in Ω |
| (FE) | sind t ≠ t′ und (a_1(t), …, a_{n−1}(t)) = (a_1(t′), …, a_{n−1}(t′)), dann α_t = α_{t′} oder rk α_t = rk α_{t′} = 1 |
| Fasern | Zahl der verschiedenen Punkte (a_1(t), …, a_{n−1}(t)) |
| Rangprofil | Ränge der Matrizen u (α_t), v (β_t), w (C_t) über ℚ, als „Rang:Anzahl“, am Verfahren vor dem Basiswechsel |

D_N und V_0 werden als Urbilder gerechnet: Für einen Unterraum mit Basis B und Bedingungen „c·v ∈ Z“ nimmt das Programm die Linearformen φ mit φ(Z) = 0 und löst Σ_j x_j·φ(c·B_j) = 0.

Nachgerechnet werden die beiden Aussagen aus S10-01 (dort mit Status höchstens behauptet): **(A)** dim V_0 ≤ 2e (verlangt nur (SC)) und **(B)** e ≤ 2δ + 2η (verlangt (SC) und (FE)). Zusätzlich drei Strukturfragen: ob J·P_1 = K′ als Räume, ob K^Ω ⊆ K″, und dim(K′ ∩ K^Ω).

### 2.4 Körper

Gerechnet wird über **ℚ**, exakt. Alle elf Verfahren haben im Projektformat ganze Koeffizienten (`ring` = `Z`); die Brent-Gleichungen gelten also über ℚ. Die Zahlen gelten für die gerechneten Normalformen über ℚ. Für andere Körper (etwa 𝔽_p) ist nichts gerechnet.

---

## 3. Verfahren, Quellen und Nachrechnung

### 3.1 Die elf Verfahren

| Kurzname | Projektdatei | Quelle | m | r | Rolle in S7-07 |
|---|---|---|---|---|---|
| hk5 | `verfahren/3x2x5-r25-hk71.json` | Repo | 5 | 25 | – |
| hk6 | `verfahren/3x2x6-r30-hk71.json` | Repo | 6 | 30 | – |
| hk7 | `verfahren/3x2x7-r35-hk71.json` | Repo | 7 | 35 | – |
| s001 | `verfahren/4x2x4-r26-s001.json` (n = 4) | Repo | 4 | 26 | – |
| m3 abw. | `3x2x3-r15-perm-m15-cr43-cn77-zt-reduced-e1.json` | Perminov `schemes/results/addition_reduced_ZT/2x3x3_m15_cr43_cn77_ZT_reduced.json`, Einbettung 1 | 3 | 15 | abweichend |
| m3 Vgl. | `3x2x3-r15-perm-m15-zt-e1.json` | Perminov `schemes/known/alpha_tensor/2x3x3_m15_ZT.json`, Einbettung 1 | 3 | 15 | Vergleich 4m/m |
| m7 abw. | `3x2x7-r35-perm-m35-zt-v2.json` | Perminov `schemes/results/ZT/2x3x7_m35_ZT_v2.json` | 7 | 35 | abweichend |
| m7 Vgl. | `3x2x7-r35-perm-m35-zt.json` | Perminov `schemes/results/ZT/2x3x7_m35_ZT.json` | 7 | 35 | Vergleich 4m/m |
| m10 abw. | `3x2x10-r50-perm-m50-zt-v2.json` | Perminov `schemes/results/ZT/2x3x10_m50_ZT_v2.json` | 10 | 50 | abweichend |
| m10 Vgl. | `3x2x10-r50-perm-m50-zt.json` | Perminov `schemes/results/ZT/2x3x10_m50_ZT.json` | 10 | 50 | Vergleich 4m/m |
| m13 abw. | `3x2x13-r65-perm-m65-zt-v2.json` | Perminov `schemes/results/ZT/2x3x13_m65_ZT_v2.json` | 13 | 65 | abweichend |

„Die gespeicherten Verfahren aus `verfahren/`“ sind die vier Dateien dort; dazu gehört `4x2x4-r26-s001` für ⟨4,2,4⟩. Ich habe es mitgerechnet, weil der Auftrag alle gespeicherten Verfahren nennt und S10-01 die Größen für allgemeines n erklärt (5.1).

### 3.2 Quelle, Lizenz und Nachrechnung (Protokoll 11.3, Vorgehen aus S7-04 und S7-07)

- Quelle: github.com/dronperminov/FastMatrixMultiplication, Commit `f70078cd9d1674cbc9c27e71011d4d6dff771d40`, Lizenz MIT (`LICENSE` am Commit gelesen: „MIT License … Copyright (c) 2025 Andrew Perminov“). Geholt mit Teil 1 von `erkundung/s7-04/holen.sh` (`git clone --filter=blob:none`, dann `git checkout` der 114 Dateien) in ein Verzeichnis **außerhalb** des Repos. Erreichbar, keine Domain gesperrt.
- Umrechnung ins Projektformat unverändert mit `erkundung/s7-04/gegenprobe.py` (SHA-256 `e8d1ba6b…16567`), nur Transposition und zyklische Vertauschung der Faktoren, wie in S7-04 2.3.
- Nachrechnung vor der Rechnung: jede der elf Projektdateien mit `pruefer/python/pruefer.py` (SHA-256 `6eb07c98…60c1`) und mit `pruefer/rust` (`cargo build --release`). **Alle elf: `ANGENOMMEN`, Rückgabewert 0, bei beiden.** Die Zeilen wörtlich mit SHA-256 der Projektdateien und der Quelldateien stehen in `erkundung/s10-07/pruefung.txt`. Die SHA-256 der sieben Quelldateien und der Projektdatei zu m7 abw. (`5c6cc0d1…3c71d`) stimmen mit S7-04 und S7-07 überein.
- Ins Repo kommen nur Dateinamen, Prüfsummen und Invarianten. Die Ausgaben des Programms enthalten keine Koeffizienten.

### 3.3 Läufe und Abhängigkeit vom Basiswechsel

Die Größen J, K′, a_i hängen von der Normalform ab, also von (S, T). Deshalb je Verfahren 13 Läufe [R]:

- Zufallszahlen 1 bis 10 mit Einträgen von S, T in [−3, 3] (`ausgabe-klein.jsonl`),
- Zufallszahlen 101 bis 103 mit Einträgen in [−1000, 1000] (`ausgabe-gross.jsonl`).

Ergebnis (`zusammenfassung-ausgabe.txt`): Bei allen elf Verfahren sind **alle** ausgegebenen Größen außer (FE) und der Zahl der Fasern in allen 13 Läufen gleich. (FE) gilt in allen Läufen mit Einträgen bis 1000 und in 137 der 143 Läufe insgesamt; die sechs Läufe ohne (FE) (hk5 dreimal, hk7 einmal, m10 Vgl. zweimal, alle mit Einträgen in [−3, 3]) haben weniger Fasern als die übrigen, also zufällig zusammenfallende a-Punkte. Die Ungleichung (B) gilt auch in diesen sechs Läufen (dort ohne ihre Voraussetzung (FE)). Die Tabellen unten zeigen die Werte der Läufe mit Einträgen bis 1000.

---

## 4. Ergebnisse

### 4.1 Übersicht [R]

| Verfahren | n | m | r | α-Profil | dim J·P_d | dim K′·P_d | e | δ | η | dim D_N | dim V_0 | (A) dim V_0 ≤ 2e | (B) e ≤ 2δ + 2η |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hk5 | 3 | 5 | 25 | 1:20/2:5 | 5, 10, 15, 15 | 10, 15, 15 | 0 | 0 | 0 | 1 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 0) |
| hk6 | 3 | 6 | 30 | 1:24/2:6 | 6, 12, 18, 18 | 12, 18, 18 | 0 | 0 | 0 | 0 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 0) |
| hk7 | 3 | 7 | 35 | 1:28/2:7 | 7, 14, 21, 21 | 14, 21, 21 | 0 | 0 | 0 | 1 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 0) |
| s001 | 4 | 4 | 26 | 1:20/2:6 | 4, 10, 17, 18, 18 | 10, 17, 18, 18 | 0 | 1 | 1 | 0 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 4) |
| m3 abw. | 3 | 3 | 15 | 1:11/2:4 | 3, 6, 10, 10 | 6, 10, 10 | 1 | 1 | 0 | 1 | 0 | gilt (0 ≤ 2) | gilt (1 ≤ 2) |
| m3 Vgl. | 3 | 3 | 15 | 1:12/2:3 | 3, 6, 9, 9 | 6, 9, 9 | 0 | 0 | 0 | 1 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 0) |
| m7 abw. | 3 | 7 | 35 | 1:27/2:8 | 7, 14, 22, 22 | 14, 22, 22 | 1 | 1 | 0 | 1 | 0 | gilt (0 ≤ 2) | gilt (1 ≤ 2) |
| m7 Vgl. | 3 | 7 | 35 | 1:28/2:7 | 7, 14, 21, 21 | 14, 21, 21 | 0 | 0 | 0 | 1 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 0) |
| m10 abw. | 3 | 10 | 50 | 1:38/2:12 | 10, 20, 32, 32 | 20, 32, 32 | 2 | 2 | 0 | 2 | 0 | gilt (0 ≤ 4) | gilt (2 ≤ 4) |
| m10 Vgl. | 3 | 10 | 50 | 1:40/2:10 | 10, 20, 30, 30 | 20, 30, 30 | 0 | 0 | 0 | 3 | 0 | gilt (0 ≤ 0) | gilt (0 ≤ 0) |
| m13 abw. | 3 | 13 | 65 | 1:50/2:15 | 13, 26, 41, 41 | 26, 41, 41 | 2 | 2 | 0 | 2 | 0 | gilt (0 ≤ 4) | gilt (2 ≤ 4) |

Die Folgen beginnen bei d = 0; der letzte Wert ist der erste wiederholte (Stillstand). (FE) gilt bei jedem Verfahren in den Läufen der Tabelle, also ist (B) dort mit seiner Voraussetzung gerechnet. Die Werte zu hk5, hk6, hk7 und s001 (e, δ, η, dim D_N, dim V_0) stimmen mit der Tabelle in S10-01 6.2 überein [A, R].

### 4.2 Tabelle je Verfahren [R]

Werte aus `erkundung/s10-07/ausgabe-gross.jsonl`, Zufallszahl 101, Einträge bis 1000; in allen anderen Läufen gleich (Abschnitt 3.3).

#### hk5: `3x2x5-r25-hk71.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 5, 25, 15 |
| Rangprofil α (Rang:Anzahl) | 1:20/2:5 |
| Rangprofil β | 1:20/2:5 |
| Rangprofil C_t (`w`) | 1:12/2:12/3:1 |
| Σ rk α_t, \|Y\|, \|Ω\| | 30, 20, 5 |
| dim J·P_d, d = 0, …, 3 | 5, 10, 15, 15 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 10, 15, 15 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 10, 15, 15 |
| e, δ, η | 0, 0, 0 |
| dim D_N, dim V_0 | 1, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 0) |

#### hk6: `3x2x6-r30-hk71.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 6, 30, 18 |
| Rangprofil α (Rang:Anzahl) | 1:24/2:6 |
| Rangprofil β | 1:24/2:6 |
| Rangprofil C_t (`w`) | 1:12/2:18 |
| Σ rk α_t, \|Y\|, \|Ω\| | 36, 24, 6 |
| dim J·P_d, d = 0, …, 3 | 6, 12, 18, 18 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 12, 18, 18 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 12, 18, 18 |
| e, δ, η | 0, 0, 0 |
| dim D_N, dim V_0 | 0, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 0) |

#### hk7: `3x2x7-r35-hk71.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 7, 35, 21 |
| Rangprofil α (Rang:Anzahl) | 1:28/2:7 |
| Rangprofil β | 1:28/2:7 |
| Rangprofil C_t (`w`) | 1:20/2:15 |
| Σ rk α_t, \|Y\|, \|Ω\| | 42, 28, 7 |
| dim J·P_d, d = 0, …, 3 | 7, 14, 21, 21 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 14, 21, 21 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 14, 21, 21 |
| e, δ, η | 0, 0, 0 |
| dim D_N, dim V_0 | 1, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 0) |

#### s001: `4x2x4-r26-s001.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 4, 4, 26, 16 |
| Rangprofil α (Rang:Anzahl) | 1:20/2:6 |
| Rangprofil β | 1:20/2:6 |
| Rangprofil C_t (`w`) | 1:13/2:7/3:6 |
| Σ rk α_t, \|Y\|, \|Ω\| | 32, 20, 6 |
| dim J·P_d, d = 0, …, 4 | 4, 10, 17, 18, 18 (Stillstand ab d = 3) |
| dim K′·P_d, d = 0, …, 3 | 10, 17, 18, 18 (Stillstand ab d = 2) |
| dim K′, dim K″, dim M | 10, 17, 18 |
| e, δ, η | 0, 1, 1 |
| dim D_N, dim V_0 | 0, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 4) |

#### m3 abw.: `3x2x3-r15-perm-m15-cr43-cn77-zt-reduced-e1.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 3, 15, 9 |
| Rangprofil α (Rang:Anzahl) | 1:11/2:4 |
| Rangprofil β | 1:11/2:4 |
| Rangprofil C_t (`w`) | 1:7/2:7/3:1 |
| Σ rk α_t, \|Y\|, \|Ω\| | 19, 11, 4 |
| dim J·P_d, d = 0, …, 3 | 3, 6, 10, 10 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 6, 10, 10 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 6, 10, 10 |
| e, δ, η | 1, 1, 0 |
| dim D_N, dim V_0 | 1, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 2) |
| e ≤ 2δ + 2η | gilt (1 ≤ 2) |

#### m3 Vgl.: `3x2x3-r15-perm-m15-zt-e1.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 3, 15, 9 |
| Rangprofil α (Rang:Anzahl) | 1:12/2:3 |
| Rangprofil β | 1:12/2:3 |
| Rangprofil C_t (`w`) | 1:6/2:9 |
| Σ rk α_t, \|Y\|, \|Ω\| | 18, 12, 3 |
| dim J·P_d, d = 0, …, 3 | 3, 6, 9, 9 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 6, 9, 9 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 6, 9, 9 |
| e, δ, η | 0, 0, 0 |
| dim D_N, dim V_0 | 1, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 0) |

#### m7 abw.: `3x2x7-r35-perm-m35-zt-v2.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 7, 35, 21 |
| Rangprofil α (Rang:Anzahl) | 1:27/2:8 |
| Rangprofil β | 1:27/2:8 |
| Rangprofil C_t (`w`) | 1:15/2:12/3:8 |
| Σ rk α_t, \|Y\|, \|Ω\| | 43, 27, 8 |
| dim J·P_d, d = 0, …, 3 | 7, 14, 22, 22 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 14, 22, 22 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 14, 22, 22 |
| e, δ, η | 1, 1, 0 |
| dim D_N, dim V_0 | 1, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 2) |
| e ≤ 2δ + 2η | gilt (1 ≤ 2) |

#### m7 Vgl.: `3x2x7-r35-perm-m35-zt.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 7, 35, 21 |
| Rangprofil α (Rang:Anzahl) | 1:28/2:7 |
| Rangprofil β | 1:28/2:7 |
| Rangprofil C_t (`w`) | 1:12/2:18/3:5 |
| Σ rk α_t, \|Y\|, \|Ω\| | 42, 28, 7 |
| dim J·P_d, d = 0, …, 3 | 7, 14, 21, 21 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 14, 21, 21 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 14, 21, 21 |
| e, δ, η | 0, 0, 0 |
| dim D_N, dim V_0 | 1, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 0) |

#### m10 abw.: `3x2x10-r50-perm-m50-zt-v2.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 10, 50, 30 |
| Rangprofil α (Rang:Anzahl) | 1:38/2:12 |
| Rangprofil β | 1:38/2:12 |
| Rangprofil C_t (`w`) | 1:26/2:18/3:6 |
| Σ rk α_t, \|Y\|, \|Ω\| | 62, 38, 12 |
| dim J·P_d, d = 0, …, 3 | 10, 20, 32, 32 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 20, 32, 32 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 20, 32, 32 |
| e, δ, η | 2, 2, 0 |
| dim D_N, dim V_0 | 2, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 4) |
| e ≤ 2δ + 2η | gilt (2 ≤ 4) |

#### m10 Vgl.: `3x2x10-r50-perm-m50-zt.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 10, 50, 30 |
| Rangprofil α (Rang:Anzahl) | 1:40/2:10 |
| Rangprofil β | 1:40/2:10 |
| Rangprofil C_t (`w`) | 1:24/2:22/3:4 |
| Σ rk α_t, \|Y\|, \|Ω\| | 60, 40, 10 |
| dim J·P_d, d = 0, …, 3 | 10, 20, 30, 30 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 20, 30, 30 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 20, 30, 30 |
| e, δ, η | 0, 0, 0 |
| dim D_N, dim V_0 | 3, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 0) |
| e ≤ 2δ + 2η | gilt (0 ≤ 0) |

#### m13 abw.: `3x2x13-r65-perm-m65-zt-v2.json`

| Größe | Wert |
|---|---|
| n, m, r, nm | 3, 13, 65, 39 |
| Rangprofil α (Rang:Anzahl) | 1:50/2:15 |
| Rangprofil β | 1:50/2:15 |
| Rangprofil C_t (`w`) | 1:23/2:28/3:14 |
| Σ rk α_t, \|Y\|, \|Ω\| | 80, 50, 15 |
| dim J·P_d, d = 0, …, 3 | 13, 26, 41, 41 (Stillstand ab d = 2) |
| dim K′·P_d, d = 0, …, 2 | 26, 41, 41 (Stillstand ab d = 1) |
| dim K′, dim K″, dim M | 26, 41, 41 |
| e, δ, η | 2, 2, 0 |
| dim D_N, dim V_0 | 2, 0 |
| J·P_1 = K′; K^Ω ⊆ K″; dim(K′ ∩ K^Ω) | ja; ja; 0 |
| dim V_0 ≤ 2e | gilt (0 ≤ 4) |
| e ≤ 2δ + 2η | gilt (2 ≤ 4) |

---

## 5. Muster

### 5.1 Antwort: Muster zu sehen

**Muster zu sehen**, bei allen zehn Verfahren für ⟨3,2,m⟩ (m = 3, 5, 6, 7, 10, 13; alle mit r = 5m; Profile 4m/m und abweichende) [R]:

| Größe | an allen zehn Verfahren für n = 3 |
|---|---|
| dim J·P_d | m, 2m, 3m + e, 3m + e, … (Stillstand ab d = 2) |
| dim K′·P_d | 2m, 3m + e, 3m + e, … (Stillstand ab d = 1) |
| J·P_1 = K′ (als Räume) | ja; daher J·P_{d+1} = K′·P_d |
| δ | = e |
| η | = 0 (K″ ist schon ein 𝒜-Modul, M = K″) |
| dim V_0 | = 0 (dim D_N ist 0, 1, 2 oder 3) |
| K^Ω ⊆ K″, K′ ∩ K^Ω = 0, dim K″ = dim K′ + \|Ω\| | ja, also K″ = K′ ⊕ K^Ω |
| (A) dim V_0 ≤ 2e | gilt als 0 ≤ 2e |
| (B) e ≤ 2δ + 2η | gilt als e ≤ 2e, Spielraum e; Gleichheit nur bei e = 0 |
| Profil β | gleich dem Profil α (bei allen elf Verfahren, auch s001) |

Die Unterscheidung „Profil 4m/m“ gegen „abweichend“ aus S7-07 ist in diesen Zahlen genau e = 0 gegen e > 0: Die drei Vergleichsverfahren und die drei Verfahren nach Hopcroft und Kerr haben e = δ = 0 und dim J·P_d = m, 2m, 3m, die vier abweichenden haben e = δ ∈ {1, 2} und dim J·P_2 = 3m + e. Sonst unterscheiden sich die Folgen nicht: der Stillstand kommt immer bei d = 2 (J) und d = 1 (K′).

### 5.2 Woher δ = e kommt (Zählung, [H])

Für ein Verfahren der Länge r = 5m für ⟨3,2,m⟩ mit (SC):

- dim K′ = r − 3m = 2m (S10-01 G3 (ii)).
- |Y| + |Ω| = 5m und |Y| + 2|Ω| = Σ_t rk α_t = 6m + e, also |Ω| = m + e (S10-01 G1).
- Ist K″ = K′ ⊕ K^Ω, dann dim K″ = 2m + m + e = 3m + e, also δ = e.

Die Zerlegung K″ = K′ ⊕ K^Ω ist an allen zehn Verfahren gerechnet [R], nicht hergeleitet; S7-07 hat sie an 98 Verfahren der Länge 5m gesehen (dort über GF(p)) [A]. Ebenso ist J·P_1 = K′ bei r = 5m nur eine Dimensionsfrage: J·P_1 ⊆ K′ gilt immer (S10-01 G3 (iii)), und dim J·P_1 = 2m = dim K′ ist gerechnet [R]. Dass η = 0 ist, folgt aus keiner dieser Zeilen; es ist nur gerechnet [R].

Mit δ = e und η = 0 sagt (B) an diesen Verfahren e ≤ 2e. Die Rechnung kann (B) hier also nicht knapp treffen; ebenso wenig (A), weil V_0 = 0 ist. Das deckt sich mit der Einschränkung in S10-01 6.2.

### 5.3 n = 4

Für ⟨4,2,m⟩ liegt nur ein Verfahren vor (`4x2x4-r26-s001`, m = 4, r = 26). Dort ist e = 0, δ = 1, η = 1, dim J·P_d = 4, 10, 17, 18, 18 und dim K′·P_d = 10, 17, 18, 18 (Stillstand später als bei n = 3), J·P_1 = K′ (dim K′ = r − 4m = 10), K^Ω ⊆ K″ und K′ ∩ K^Ω = 0, aber dim K″ = 17 > dim K′ + |Ω| = 16. Die Zeilen δ = e, η = 0 und K″ = K′ ⊕ K^Ω aus 5.1 gelten hier nicht. Ob das an n = 4 liegt oder an der Länge 6m + 2 statt einer kleinsten Länge, lässt sich an einem Verfahren nicht trennen. Für n = 4 sehe ich **kein Muster**; dazu fehlen Daten.

### 5.4 Grenzen der Rechnung

- Zehn Verfahren für n = 3, alle von der Länge 5m, aus zwei Quellen (Repo nach Hopcroft und Kerr, Perminov). Über Verfahren anderer Länge sagt das Muster nichts; an den aufgespaltenen Verfahren und den Interpolationsverfahren aus S10-01 6.2 ist zum Beispiel δ ≠ e oder η > 0 [A].
- Nur über ℚ, nur 13 Basiswechsel je Verfahren. Dass die Werte für jeden Basiswechsel gleich sind, ist nicht gezeigt, nur in 13 Läufen gesehen.
- Nirgends ist dim V_0 > 0. Die Rechnung gibt also keinen Fall, an dem (A) etwas Nichttriviales aussagt.
- (FE) gilt in den Läufen der Tabellen, nicht in allen Läufen mit kleinen Einträgen (Abschnitt 3.3).

---

## 6. Aufruf

```
# Perminov an festem Commit holen (Teil 1 von erkundung/s7-04/holen.sh), außerhalb des Repos
D=<leeres Verzeichnis außerhalb des Repos> && mkdir -p $D/lille && cd $D
git clone -q --filter=blob:none --no-checkout https://github.com/dronperminov/FastMatrixMultiplication.git perm
cd perm && C=f70078cd9d1674cbc9c27e71011d4d6dff771d40 && git checkout -q $C -- LICENSE
git ls-tree -r --name-only $C schemes | grep -E '\.json$' \
  | grep -E '/(2x3x[0-9]+|3x2x[0-9]+|2x[0-9]+x3|3x[0-9]+x2|[0-9]+x2x3|[0-9]+x3x2)_' > ../perm_liste.txt
xargs git checkout -q $C -- < ../perm_liste.txt
cd <repo>
python3 -I erkundung/s7-04/gegenprobe.py $D $D/out . > $D/umrechnung.tsv     # Umrechnung + pruefer/python
(cd pruefer/rust && cargo build --release)
# beide Prüfprogramme auf die elf Dateien, Ausgabe in erkundung/s10-07/pruefung.txt
F="verfahren/3x2x5-r25-hk71.json verfahren/3x2x6-r30-hk71.json verfahren/3x2x7-r35-hk71.json \
   verfahren/4x2x4-r26-s001.json $D/out/3x2x3-r15-perm-m15-cr43-cn77-zt-reduced-e1.json \
   $D/out/3x2x3-r15-perm-m15-zt-e1.json $D/out/3x2x7-r35-perm-m35-zt-v2.json \
   $D/out/3x2x7-r35-perm-m35-zt.json $D/out/3x2x10-r50-perm-m50-zt-v2.json \
   $D/out/3x2x10-r50-perm-m50-zt.json $D/out/3x2x13-r65-perm-m65-zt-v2.json"
python3 -I erkundung/s10-07/hk_invarianten.py 1,2,3,4,5,6,7,8,9,10 $F > erkundung/s10-07/ausgabe-klein.jsonl
python3 -I erkundung/s10-07/hk_invarianten.py --range=1000 101,102,103 $F > erkundung/s10-07/ausgabe-gross.jsonl
python3 -I erkundung/s10-07/zusammenfassung.py erkundung/s10-07/ausgabe-klein.jsonl \
   erkundung/s10-07/ausgabe-gross.jsonl > erkundung/s10-07/zusammenfassung-ausgabe.txt
```

## 7. Dateien

- `erkundung/s10-07-rechnung.md`: diese Datei
- `erkundung/s10-07/hk_invarianten.py`: erweiterte Kopie von `erkundung/s7-01/hk_invarianten.py` (das Original ist unverändert, SHA-256 `10bd38b7…e94c`). Der erste Commit des Zweigs legt die Kopie unverändert ab, der zweite enthält die Erweiterung; der Unterschied ist also mit `git diff` sichtbar. Geändert: exakte Arithmetik über ℚ statt GF(2³¹ − 1), beliebiges n, kleine ganze S, T; neu: Folgen dim J·P_d und dim K′·P_d bis zum Stillstand, e, δ, η, dim D_N, dim V_0, Rangprofile von α, β, C_t, die Proben (A) und (B), J·P_1 = K′, K^Ω ⊆ K″, dim(K′ ∩ K^Ω). Weggelassen: (SN2), Δ, Θ, W_2 und die übrigen Größen von S7-01, die die Frage nicht nennt
- `erkundung/s10-07/zusammenfassung.py`: Auswertung der Läufe je Verfahren
- `erkundung/s10-07/ausgabe-klein.jsonl`, `ausgabe-gross.jsonl`, `zusammenfassung-ausgabe.txt`: Ausgaben wörtlich
- `erkundung/s10-07/pruefung.txt`: Ausgaben der beiden Prüfprogramme, SHA-256 der Projekt- und Quelldateien

## 8. Verbrauch

- Subagenten: keine. Fremdmodell-Anfragen: keine.
- Rechenzeit: zusammen unter zwei Minuten auf einem Kern.
- Dauer: aus den Git-Zeitstempeln des Zweigs.
