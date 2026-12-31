Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung aus der Restliste der Wegdatei: E49 (Vollständigkeit der AG-Hebung), E47 (Volllauf ktype 1 und 2), E15 (Θ und Normalenrang)

Auftrag `opus-gegenlesung-weg-siebzig` (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-weg-siebzig.md`). Lesestand `main` bei `921c591` (Merge #2239). Gegenstände aus `erkundung/weg-siebzig.md` §3, Ränge 4, 9 und 11. Die Naht B23 gehört nicht dazu.

Kennzeichnung: [H] hergeleitet, [N] nachgerechnet (mit Programm), [Ü] übernommen (mit Quelle), [V] vermutet. Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`.

**Kurzfassung.**

| Gegenstand | Urteil |
|---|---|
| E49 Vollständigkeit der AG-Hebung (maximale Satz-P-Auswahlen, Bahnvertreter) | trägt |
| E47 Volllauf ktype 1 und 2 in AG-E mit `--no-noref` | trägt (Rückgabecode 0, keine Fundzeile, Summenprobe stimmt) |
| E15 Θ-Injektivität auf J³₀ und Normalenrang 3n − s (`chatgpt-restprofile-9-11.md` §0) | trägt mit Präzisierung |

---

## Teil 1: Urteil

### 1.1 E49: Vollständigkeit der AG-Hebung — trägt

**Gegenstand.** #2235 (f) nennt als feinste übernommene Stelle: `lift.cpp` gibt W-Blätter nur für Bahnvertreter (`orb_cache`) und nur für maximale Satz-P-Auswahlen nach dem UC2/3-Fixpunkt aus (`maximal_satzp_h6`, `uc23_fixpoint`). Die Kartenstufe durchläuft danach Teilmengen der Schlüssel eines Blatts bei dessen U. Vollständig ist das nur, wenn jedes U einer tatsächlichen, kleineren Aktivmenge auch unter einer maximalen Auswahl entsteht, und zwar mit einer Schlüsselmenge, die die kleinere enthält.

**Welcher Code.** [N] Dots `chatgpt-f2-h6-u-eins/lift.cpp` ist aus AGs `antigravity-14-3-h6-endrest/src/part1_u1_022_nolim.cpp` abgeleitet (`SOURCES.md`). Der Abschnitt von `maximal_satzp_h6` bis `orb_cache[...]` unterscheidet sich nur in der Ausgabe der Blätter (`mode&4`, `any_hit`), `uc23_fixpoint` ist zeichengleich, `satzp_h6.hpp` ist in beiden Ordnern dieselbe Datei. Was unten für `lift.cpp` gilt, gilt also auch für AGs Hebung.

**Monotonie [H].** Ich lese die Schritte als Funktionen der Schlüsselmaske M und zeige: Jeder Schritt ist in M monoton. Daraus folgt die Vollständigkeit.

1. `build_D`: D(M) und D_f(M) sind Spanne über die Schlüssel in M, also monoton wachsend.
2. `uc1_holds(U, D, D_f)`: Beide Bedingungen sind Enthaltenseins-Bedingungen in U + D bzw. U + D_f. Größeres D macht sie leichter. Monoton.
3. `solve_SL_mod_shear`: SL(M) ist der Lösungsraum von Gleichungen modulo U + D_f(M). Größeres D_f schwächt die Gleichungen. Also SL(M) ⊆ SL(M′) für M ⊆ M′, und ebenso das Bild modulo Scherung.
4. `uc23_fixpoint`: Der Schritt Φ(M) = {i ∈ M : tgt_i ∈ G_i(M)} ist monoton, weil G_i(M) von SL(M) aufgespannt wird. Eine tatsächliche Aktivmenge A erfüllt die UC2/3-Bedingung an sich selbst, also A ⊆ Φ(A). Mit A ⊆ M folgt induktiv A ⊆ Φⁿ(M) für alle n. Der Fixpunkt aus M enthält A. Die Abbruchprüfungen im Fixpunkt (Zahl der Aktiven ≥ need, Referenzen enthalten, UC1 auf der geschrumpften Maske, Rangprüfung `rgs < 2` mit SL) sind monoton. Was A übersteht, übersteht also auch M.
5. `compute_Spure`: R_p, K_all und S_pure_all wachsen mit dem Raum `qbasis`. Das T einer tatsächlichen Lage liegt in S_pure(A) ⊆ S_pure(fx(M)). Die Aufzählung `enum_gr_18` läuft über alle Teilräume bis zur Dimension v. Sie trifft also dasselbe U.
6. `normal_check_h`: Die Maske geht nur über die lebenden Schlüssel ein. Sie wirkt in der Lebendzahl (`cap_alive`), in den Spannen `cross` (LQ8/CQ8), I + Aktive (Normalendecke), D (UC1) und R (Brent-Bild). Mehr Schlüssel geben überall Obermengen. Monoton.

Daraus folgt: Liegt die tatsächliche Aktivmenge A in einer maximalen Auswahl M, dann wird ihr U auch unter M erzeugt, und das ausgegebene Blatt hat eine Schlüsselmenge ⊇ A. Die Kartenstufe, die Teilmengen der Schlüssel durchläuft, sieht A.

Dass A in einer maximalen Auswahl liegt, ist eine Eigenschaft von `maximal_satzp_h6`: Die Suche wählt je Label genau r = min(Kappe − erzwungen, verfügbar) Punkte, also gesättigte Belegungen. Jede Belegung unter der Kappe liegt in einer gesättigten. Die Satz-P-Reparatur in `collect_satzp_rec` verzweigt über das Weglassen je eines beteiligten Labels bzw. Punkts. Der Pareto-Filter am Ende verwirft nur Masken, die in einer anderen enthalten sind. Dass die Reparatur nichts Konsistentes verliert, habe ich nur nachgerechnet (G3), nicht hergeleitet. Ob Satz P selbst stimmt, gehört zu E46 (#2177) und ist hier nicht Gegenstand.

**Bahnvertreter [H].** Der Bahnschlüssel kanonisiert (θ, δ, Referenzen, yk, Schlüssel samt e[c]) unter GL₃(F₂). Alle Tests sind nur notwendige Bedingungen und mit der Wirkung verträglich. Die Übertragung von einem Vertreter auf seine Bahn ist daher richtig, wenn die Kartenstufe die Bahn mitzählt. Das hat #2235 (f) über `audit_masks.py` gelesen [Ü #2235].

**Eigene Gegenproben [N].** Alle in einem Arbeitsverzeichnis außerhalb des Repos, an einer Kopie von `lift.cpp` mit vier Schaltern. Ohne Schalter gibt die Kopie `ref/lift022.txt` und `ref/lift112.txt` byteweise wieder. Eingaben: `inputs/in022.txt` (108 Masken), `inputs/in112.txt` (360 Masken). Blätter vergleiche ich über (Typ, Masken-ID, k, reduzierte Zeilenstufenform von U, Y-Referenz) und die Menge der ausgegebenen Schlüssel (p, q, b, Referenz, x, y).

- **G1: nicht maximale Auswahlen.** `--nodedup` schaltet die Stabilisator-Entdopplung der Auswahlen und der (U_C, fx)-Zustände ab. Der Vergleichslauf rechnet an allen maximalen Auswahlen. `--sub` ersetzt die maximalen Auswahlen durch ihre echten Teilmengen. Dabei bleiben die Referenzen drin, und `count_act_m ≥ need` muss gelten. Ich habe drei Stufen gerechnet: ein Schlüssel weniger, zwei weniger, und alle Teilmengen.
  - δ = 022: 126 Teilauswahlen (alle). Sie geben 478 Blätter mit 86 verschiedenen U. Die maximalen Auswahlen geben 118 Blätter mit denselben 86 U. **Jedes Blatt aus einer Teilauswahl hat ein Blatt aus einer maximalen Auswahl mit gleichem U und Schlüsselmenge ⊇.** Musterzählung unverändert: PAT (0,3,5) 84, (1,3,4) 36.
  - δ = 112: 42 Teilauswahlen (alle). Sie geben 36 Blätter mit 6 verschiedenen U, alle dominiert. Musterzählung unverändert: (1,3,4) 144.
  - Kontrolle in Gegenrichtung (maximal gegen Teil): 60 bzw. 36 Blätter nicht dominiert. Der Vergleich erkennt also Abweichungen.
- **G2: Bahnvertreter.** `--noorb` schaltet `orb_cache` ab und rechnet jede Maske einzeln. Die Musterbits je Maske stimmen für alle 108 bzw. 360 Masken mit dem Lauf mit Bahncache überein. Jede Maske einer Bahn hat dieselbe Blattzahl wie ihr Vertreter: 0, 6, 6, 12, 26, 26 (Summe 76 wie in `ref/lift022.txt`); bei 112 zehnmal 0, sechsmal 4, zweimal 6 (Summe 36).
- **G3: Satz-P-Reparatur.** `--satzptest` zählt je Maske und Budgetprofil (ρ ≤ 0) alle Platzbelegungen unterhalb der Kappen auf, mit den erzwungenen Punkten. Belegungen mit ≥ need nutzbaren Schlüsseln läuft `collect_satzp_rec` durch. Jede ausgegebene Maske muss in einer Maske von `maximal_satzp_h6` liegen.
  - δ = 022: 2 674 512 Belegungen, 29 616 davon ohne Reparatur konsistent, 51 936 Ausgaben. **Alle dominiert.**
  - δ = 112: 746 880 Belegungen, 8 256 konsistent, 11 088 Ausgaben. **Alle dominiert.**
  - Kontrolle: Lässt man die erste maximale Maske weg, bleiben 9 167 bzw. 3 765 Ausgaben undominiert.
  - Die Prüfung benutzt `collect_satzp_rec` selbst als Orakel für Konsistenz. Sie zeigt nur, dass Sättigung und Pareto-Filter nichts verlieren, nicht, dass Satz P richtig umgesetzt ist.

**B39.** Dort läuft keine Bildraumhebung. `antigravity-14-3-h6-u-eins-zwei-rest/src/verify_satzp_120.py` benutzt `selections` aus `opus-14-3-h6-budget/src/budget.py` mit derselben Sättigung. [H] Die größte Auswahl hat 8 Schlüssel, und es gilt need = 8. Eine tatsächliche Aktivmenge mit mindestens 8 Aktiven liegt in einer gesättigten Auswahl mit höchstens 8 Schlüsseln, ist also gleich ihr. Die Verletzung von (P-d) an allen gesättigten Auswahlen schließt daher alles aus. Die Maximalitätsfrage stellt sich bei B39 nicht.

**Urteil E49: trägt.** Die Vollständigkeit bezüglich maximaler Auswahlen folgt aus der Monotonie aller Schritte in der Maske [H]. An allen Masken von 022 und 112 ist sie bestätigt [N]: an allen Teilauswahlen, an allen Platzbelegungen unter den Kappen und an allen Bahnelementen. Offen bleibt nur, was E46 trägt: Satz P und die UC2/3-Bedingung als notwendige Bedingungen.

**Blätter ohne ungelesene Teile danach:** Keines wird dadurch ganz frei. E49 fällt aus den Restlisten von B39 und B41. B39 steht noch auf E11 (FA) und über E6 auf E9. B41 steht noch auf E11, E45 (ONB §3.1) und über E6 auf E9. Für E47 siehe 1.2.

### 1.2 E47: Volllauf ktype 1 und 2 mit `--no-noref` — trägt

**Gegenstand.** #2233 G2 hat ktype 0 voll mit `--no-noref` gerechnet, ktype 1 und 2 nur als Stichprobe wie in `run.sh`. Für ktype 1 und 2 lag damit nur der Lauf mit dem Schnitt `noref` vor, also mit der unbegründeten Annahme x_ref ≠ 0 bzw. y_ref ≠ 0 (#2233 B2, B3).

**Lauf [N].** In `antigravity-14-3-h6-einbettung/`: `brent_u1.cpp` unverändert mit g++ 13.3 übersetzt. `models.txt` aus OHS `stage_bc.py` neu erzeugt: 37 396 Zeilen, SHA-256 gleich `ref/models.sha256`. Aufruf je Scherbe `./brent_u1 models.txt k s 32 5 --no-noref`, also Ziel 5 wie im Standardlauf, 32 Scherben je ktype, vier gleichzeitig. Zusammengefasst mit `src/summary_u1.py`.

| | ktype 1 | ktype 2 |
|---|---|---|
| Rückgabecode des Treibers | 0 | 0 |
| Wandzeit | 2 230 s | 3 192 s |
| Scherben mit `SUMMARY`-Zeile | 32 von 32 | 32 von 32 |
| Ausgabe auf stderr | leer | leer |
| FOUND-Zeilen | 0 | 0 |
| `extra_lines` | 0 | 0 |
| models | 37 396 | 37 396 |
| flats | 284 492 151 | 129 809 415 |
| pruned | 281 272 928 | 127 614 019 |
| excl | 19 997 616 | 6 058 944 |
| sup | 45 968 928 | 59 907 600 |

Der Treiber hat die Rückgabecodes der einzelnen Scherben nicht getrennt festgehalten. Jede Scherbe hat aber ihre Schlusszeile geschrieben, und stderr ist leer. Ein Block aus vier Scherben dauerte höchstens 481 s, also weniger als 30 Minuten.

**Summenprobe [N].** Je ktype gilt excl + sup = 37 396 · 1 764 = 65 966 544:
- ktype 1: 19 997 616 + 45 968 928 = 65 966 544.
- ktype 2: 6 058 944 + 59 907 600 = 65 966 544.

Ein Feld `noref` gibt es in diesem Lauf nicht. Abgleich mit den Referenzläufen mit Schnitt (`ref/k1_full.txt`, `ref/k2_full.txt`):
- ktype 1: Dort gilt excl 12 204 132, noref 25 674 432, sup 28 087 980. Ohne Schnitt kommen 7 793 484 Fälle zu excl und 17 880 948 zu sup. Zusammen sind das 25 674 432, genau die früheren noref-Fälle.
- ktype 2: Dort gilt excl 6 058 944, noref 7 247 616, sup 52 659 984. excl bleibt gleich. sup wächst um 7 247 616, genau die früheren noref-Fälle.

Alle Fälle, die sonst `noref` abschneidet, fallen also im Flachtest oder über `sup`. Keiner führt zu einem Fund.

**Urteil E47: trägt.** Für den Ausschluss bei u = 1 werden x_ref ≠ 0 und y_ref ≠ 0 nicht gebraucht. Der Stichprobenvorbehalt aus #2233 B2/B3 entfällt für ktype 1 und 2. Zusammen mit ktype 0 aus #2233 G2 ist der Lauf mit `--no-noref` damit für alle drei K-Typen vollständig. Weiter offen bleibt, was der Lauf voraussetzt: die K-Typen aus ONB §3.1 (Prosa, E45) und die Modellerzeugung in OHS.

**Blätter ohne ungelesene Teile danach:** keines. E47 fällt aus der Restliste von B41. B41 steht noch auf E11, E45 und über E6 auf E9.

### 1.3 E15: Θ-Injektivität und Normalenrang 3n − s — trägt mit Präzisierung

**Gibt es schon eine Gegenlesung?** Teilweise, aber nicht unter dieser Marke.
- `claude/fable-gegenlesung-restprofile-9-11.md` (Fable, 10.12.) liest die Rahmendaten der A-Familie. Sie nennt ausdrücklich „Nicht geprüft: der Inhalt von K35a/b, (1), (3), P11“. Θ und 3n − s stehen in (1). Sie benutzt beides nur als Eingabe (Punkt 3d und Absatz C).
- `pruefung-restprofile-9-11-c16-gegenlesung.md` (Lesenotiz des Begleitchats) prüft §0 nicht.
- `opus-gegenlesung-bueschel-14-7.md` (#2010) §1.1 leitet beide Aussagen für den Gebrauch in B4 und B5 her, und zwar an fester Farbe. Die Θ-Decodierung (A2) ist dort an vier echten Verfahren über GF(2¹⁶) nachgerechnet. Die Eingangsliste von #2010 führt §0 trotzdem als übernommen. Daher kommt die Lücke in `weg-siebzig.md` §2.2.
- Weitere Dateien (`opus-gegenlesung-produktspann.md`, `opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md`, `gegenlesung-13-3-pi-zwei.md`) übernehmen den Rahmen aus §0, ohne (1) zu prüfen.

**Präzisierung 1 (Belegart).** §0 führt (1) selbst unter „übernommen (Quelle)“, ohne Herleitung und ohne Fundstelle. Eine Gegenlesung von §0 allein kann also nur bestätigen, dass die Aussagen stimmen. Sie kann keinen Beweis in §0 bestätigen. Die Herleitung unten ersetzt die fehlende Quelle.

**Normalenrang [H].** Δ(f, g, k) = (a₁f + a₂g, −f + a₂k, −g − a₁k) auf H³.
- Bild in J³₀: Für h ∈ H liegen h, a₁h, a₂h in J. Also liegen alle drei Komponenten in J. Weiter gilt 1·(a₁f + a₂g) + a₁(−f + a₂k) + a₂(−g − a₁k) = 0.
- Kern: Aus der zweiten und dritten Komponente folgt f = a₂k und g = −a₁k. Die erste Komponente ist dann a₁a₂k − a₂a₁k = 0 von selbst. Der Kern ist {(a₂k, −a₁k, k) : k, a₁k, a₂k ∈ H} = {… : k ∈ W}, und die Abbildung k ↦ (a₂k, −a₁k, k) ist injektiv.
- Also dim Δ(H³) = 3n − s. Das ist lineare Algebra in koordinatenweiser Multiplikation. Es gilt an jeder Farbe und in jeder Charakteristik.
- dim J³₀ = 3m − dim S folgt ebenso [H]: J³₀ ist der Kern von J³ → JP₁ = S, (j_i) ↦ Σ a_i j_i, und dim J = m [Ü #2010 §1.1]. Damit ist h* = ρ_J − 3n + s die Kodimension von Δ(H³) in J³₀.

**Θ-Injektivität [H mit Ü].** Ein Element j ∈ J³ ist j = (Gρ_t(v))_t für eine 3-zeilige Matrix G, weil J = im Q. Bis auf die Stellennormierung, die auf jeder Stelle invertierbar ist, gilt (Σ a_i j_i)_t = (A_t v)·(Gρ_t(v)) und Θ(j)_t = (A_t w)·(Gρ_t(v)). Die Brent-Folgerung (A2) aus #2010 lautet Σ_t ((A_t y)·(Gρ_t(z))) C_t = det(y, z)·G [Ü #2010, dort hergeleitet und nachgerechnet]. Mit y = w, z = v gilt Σ_t Θ(j)_t C_t = det(w, v)·G und det(w, v) ≠ 0. Aus Θ(j) = 0 folgt also G = 0 und damit j = 0. Dieselbe Formel gibt Z ∩ K′ = 0, wenn K′ der Raum der rohen Ausgaberelationen x mit Σ x_t C_t = 0 ist. Auf Y ist b = b₀a, also Θ(j)_Y = b₀(Σ a_i j_i)_Y = 0 für j ∈ J³₀. Das ist Z ⊆ F^Ω [H].

**Präzisierung 2.** Dass Θ auf J³₀ injektiv ist, folgt nach (A2) schon auf ganz J³. Der Zusatz J³₀ in (1) ist nicht nötig, aber richtig. Für 14.7 braucht man Θ und Δ an fester nichtbinärer Farbe, nicht im bewegten Rahmen. Beides gilt dort: Δ wegen der reinen linearen Algebra, Θ wegen (A2) an jedem Paar v, w mit det ≠ 0. #2010 K1 verlangt, diese Punktweisigkeit ausdrücklich zu nennen. Das wiederhole ich hier.

**Urteil E15 (Teil Θ und Normalenrang): trägt mit Präzisierung.** Die beiden Aussagen von (1), die B4 und B5 brauchen, stimmen. Die Herleitung ist die von #2010 §1.1 zusammen mit (A2). §0 selbst gibt keine. Den Teil Lemma F von E15 habe ich nicht gelesen. #2010 §1.1 hat ihn für feste nichtbinäre Farben bei m = 14 gelesen; das geht über die Marke „#1691 (für m = 10)“ in der Wegdatei hinaus.

**Blätter ohne ungelesene Teile danach:** Keines. E15 fällt aus den Restlisten von B4 und B5, soweit es um Θ und den Normalenrang geht. B4 und B5 stehen noch auf E11 (FA: (H2), (K1)) und E17 (GP).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[V] Die Monotonie aus 1.1 trägt auch für die anderen Hebungen derselben Familie.** Das betrifft `coupled_u0_n1.cpp`, `coupled_u0_n2.cpp` und `u0_n2_dj0_uc1.cpp` in AG endrest. Sie benutzen dieselben Bausteine `maximal_satzp_h6`, `uc1_holds` und Fixpunkt. Ich vermute, dass dort dieselbe Gegenprobe G1 bis G3 ebenso ausgeht. Ausnahme: die Läufe mit Suchgrenze (`--max-exam`), bei denen ohnehin kein Ausschluss behauptet wird.
2. **[V] Die Marke von `chatgpt-restprofile-9-11.md` §0 sollte zwischen den Teilen von (1) unterscheiden.** Θ, Δ und ρ_J sind mit 1.3 hergeleitet. dim A = d, dim L₀ = g + d und dim C = 3m + g + d sind es nicht. Sie gehen über Lemma D und die Fehlertripel in andere Blätter ein (B24–B41 über E33). Eine eigene Lesung dieser drei Gleichungen würde die Restliste weiter verkürzen.
3. **[V] Nach dieser Lesung steht B41 nur noch auf E11, E45 und E9 (über E6).** Der kürzeste Schritt wäre E45 (ONB §3.1, 15 K-Typen). Die Liste ist im Prüfer schon rechnerisch bestätigt (B2 #2233). Fehlt nur die Herleitung, dass es genau diese 15 sind.

---

## Verbrauch und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenzeit: Volllauf E47 ktype 1 in 2 230 s und ktype 2 in 3 192 s Wandzeit auf vier Kernen, in Blöcken von höchstens 481 s. Die Gegenproben G1 bis G3 dauerten zusammen wenige Minuten.
- Gegenproben G1 bis G3 als Kopie von `lift.cpp` mit den Schaltern `--nodedup`, `--sub`, `--noorb`, `--satzptest`, nur im Arbeitsverzeichnis, nicht im Repo. Laufzeiten jeweils unter einer Minute.
- Umgebung: g++ 13.3, Python 3.13, vier Kerne.
- Gelesen:
  - `CLAUDE.md`; Auftrag; `erkundung/weg-siebzig.md` ganz; `PROTOKOLL.md` nur die Gliederung und der Kopf von `STATUS.md`;
  - `opus-gegenlesung-eingaenge-siebzig.md` §§1.4–1.6 und Teil 2; `opus-gegenlesung-h6-u-eins.md` (e) bis (g), Gesamturteil, Teil 2;
  - `antigravity-14-3-h6-endrest.md` §§1–2; `antigravity-14-3-h6-endrest/run.sh`, README;
  - `chatgpt-f2-h6-u-eins/lift.cpp` ganz außer den Hilfsroutinen der Reinheitsprojektion; `satzp_h6.hpp` ganz; `SOURCES.md`; `run.sh` Schritt 1;
  - `antigravity-14-3-h6-u-eins-zwei-rest.md` §5.1 und `src/verify_satzp_120.py`; `opus-14-3-h6-budget/src/budget.py` `selections`;
  - `antigravity-14-3-h6-einbettung/` README, `run.sh`, `src/summary_u1.py`, die Zählstellen in `src/brent_u1.cpp`, `ref/`;
  - `chatgpt-restprofile-9-11.md` §0; `claude/fable-gegenlesung-restprofile-9-11.md`; `claude/pruefung-fable-gegenlesung-restprofile-9-11.md`; `pruefung-restprofile-9-11-c16-gegenlesung.md`; `opus-gegenlesung-bueschel-14-7.md` §§0–2; `chatgpt-14-7-ziel-b.md` §0 und §1.1;
  - Textsuche nach `restprofile-9-11` unter `erkundung/` und in `stand.yml`.
- `STATUS.md` außer dem Kopf, `LOG.md`, `archiv/`, `pruefvermerke/` und `versuche/` habe ich nicht gelesen. Ich beginne keinen eigenen Ansatz.
- Eingeblendet war nichts, was ein Prüfurteil vorwegnimmt.
- Diese Datei ändert weder `stand.yml` noch einen Status.
