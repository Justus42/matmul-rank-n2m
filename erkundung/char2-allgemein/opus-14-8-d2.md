Außerhalb der Stufen, ungeprüft, kein Status.

# opus-14-8-d2 · Gemeinsame Ω-Auswahl an allen sieben Punkten: h=7 (D₂) und h=6

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| h=7, D₂-Klasse gleicher Außenpunkt: ausgeschlossen für (2,2,1) und (2,2,2) | hergeleitet und nachgerechnet | Modell same-7-7, alle Tafeln der Siebener-Passliste: 864 bei u=2 und 1872 bei u=1 nach Punktpreis. Keine besteht die gemeinsame Auswahl. Unter den übernommenen Eingängen (§0). |
| h=7, D₂-Klasse verschiedene Außenpunkte: ausgeschlossen für (2,2,1) und (2,2,2) | hergeleitet und nachgerechnet | Modelle diff-3-5 (152 Tafeln bei u=2, 132 bei u=1) und diff-3-7 (152 bzw. 208). Keine besteht die gemeinsame Auswahl. Unter den übernommenen Eingängen. |
| h=6, (2,2,1): ausgeschlossen | hergeleitet und nachgerechnet | Alle 27 Tafeln mit u=1 aus Codex' Sechserregister, im Modell von `codex-14-8-schluss/linear.py` mit wirklichen Blöcken. 7 Tafeln fallen schon am exakten Punktpreis, 20 erst an der gemeinsamen Auswahl. |
| h=6, (2,2,2): offen | nachgerechnet | Von den 12 Tafeln, die bei Codex den Punktpreis erreichen, fallen 9. Drei Tafeln haben Zeugen, die alle hier codierten Bedingungen zugleich erfüllen: (81,1024,8226,131072), (81,1024,65536,8224) und (81,1024,65536,16544). Hängestelle §6. |
| Die Produktbedingung (19+u unabhängige Ω-Produkte) wird in der Suche nicht verwendet | hergeleitet | Alle Ausschlüsse gelten also auch ohne sie. Die 11 Zeugen bei h=6 erfüllen sie mit Produktrang 37 bis 62 ≥ 21 (§5). |
| Mit exaktem Punktpreis statt Codex' gekapptem Preis fallen bei h=6 schon 7 der 27 Tafeln mit u=1 und 2 der 12 mit u=2 | nachgerechnet | §4 |
| Das Budget 27−u ist bei h=6 nirgends die einzige Hürde | nachgerechnet | Mit Budget 28−u ändert sich keine der 1490 Instanzen (§7). |

**Übernommen.** Lesestand ist commit [41ee913c7b18d5ff583311714763728dc05bf351](https://github.com/Justus42/matmul-rank-n2m/commit/41ee913c7b18d5ff583311714763728dc05bf351) («Begleitchat: Opus-Ergebnisse zu Sättigung und Kopplung, Dots Restzeilen, neue Aufträge»), der erste Commit auf main mit der Auftragsdatei. Beim Start der Sitzung war HEAD von main c2e2e47 (Merge #2058). Keine Fremdmodelle. Geändert werden nur dieser Bericht und der Ordner `opus-14-8-d2/`.

**Übernommen.** Tupel (d_Ω,q_Ω,u): (2,2,1) ist u=1, (2,2,2) ist u=2. Profil 14.8: m=14, r=69, |Ω|=19+u, |Y|=50−u, Ω-Ausgaberang 19, U_r=ker C_Ω mit dim U_r=u, Y-Pfaddimension 27−u.

## 0. Eingänge

**Übernommen** (ungeprüft, wie in den Quellen):
- Auftrag `auftrag-opus-14-8-d2.md`: die Ausschlüsse von h=7 D₃, h=7 dim V_sat=8 und h=7 c=4 aus `opus-14-8-sat8.md` und `opus-14-8-siebener.md` (dort nicht gegengelesen). Sie sind nicht Gegenstand hier.
- `opus-14-8-siebener.md`:
  - die drei binären D₂-Modelle mit ihren Y-Tafeln: same-7-7 für die Klasse mit gleichem Außenpunkt (8 Masken), diff-3-5 und diff-3-7 für die Klasse mit verschiedenen Außenpunkten (136 Masken);
  - die Stufen (a) bis (c) des gemeinsamen Lifts (§4 dort): universeller Zielspann, Ausgabelift mit wirklichen Blöcken, Schlüssel aus Produktrest, T-Rest, Normalenrest und ξ, Ein-Normalen-Filter, Punktpreis;
  - die Passlisten: Tafeln mit wenigstens einer PASS-Zeile in `opus-14-8-siebener/ref/lift-*.txt`.
- `codex-14-8-schluss.md` §§3–4 und `codex-14-8-schluss/linear.py`:
  - das gemeinsame Ausgabekriterium (Schlüssel z_t, dim⟨z_t⟩≤u, Rang[s z]=r_τ+dim⟨z_t⟩);
  - der Punktpreis: Für die wirklichen Ω-Kandidaten ist der Rang der lokalen Pfade mit Schlüssel am Punkt p höchstens h_p+u, mit Σh_p=27−u und h_p≤dim W_p*+b_p+freie Blöcke an p;
  - das h=6-Modell mit wirklichen Blockkosets, Zielkoordinaten und Ausgaberäumen;
  - das Register `codex-14-8-schluss/data/h6-orbits.tsv` (47 Tafeln, davon 27 mit u=1). Es ist nach Codex zeichengleich mit `chatgpt-14-8-d-vier/register/h6-u1-punktpreis.tsv`;
  - Codex' Ausschluss der 35 Tafeln mit u=2, die keinen Ausgaberaum haben.
- `chatgpt-sechzehner-flaggenpilot.md` §§3–5: nur als Hintergrund. Dots 44 bzw. 31 Bahnen bei u=2 beziehen sich auf die volle potentielle Y-Hülle. Ich rechne in Codex' Modell mit wirklichen Blöcken, das bei u=2 schon vor dem Punktpreis auf 12 Tafeln führt.

**Übernommen (Code).** `common.hpp`, `gen.cpp` und `models.py` sind unverändert aus `opus-14-8-siebener/` kopiert. Die Stufen (a) und (b) von `opus-14-8-siebener/lift.cpp` stehen unverändert in `simul.cpp`. Den Punktpreis (c) rechnet `simul.cpp` mit Stufe 5 (§1). `minimum_dimension` aus `lift.cpp` steht ebenfalls darin und dient nur der Gegenprobe `pointcheck`. `h6inst.py` portiert `codex-14-8-schluss/linear.py` und kopiert die Hilfsfunktionen aus `binary.py`. Den generischen Syzygientest lässt es weg. Das ist eine Relaxation; im Sechserregister entfernte er bei Codex keinen Raum.

## 1. Die gemeinsame Auswahl

**Hergeleitet.** Fest sind eine Tafel, u, ein injektiver Blocksatz und ein Schlüsselraum der Dimension k≤u, die den Ausgabelift bestehen. Ein Kandidat t ist eine Ω-Zeile mit Schlüssel im Schlüsselraum. Zu t gehören:
- der Vektor v_t=(s_t | Schlüsselindex) in F₂^N mit N=r_τ+k;
- an jedem der sieben Punkte p die lokale Zeile ρ_p(t): Pfad modulo O_p (volle reine Pfade und gewählte Blockpfade der anderen Punkte), mit Schlüsselindex.

Eine wirkliche Zerlegung wählt eine Menge S von Kandidaten, dieselbe an allen Punkten. Mit d_p(S)=dim W_p(S), W_p(S)=⟨ρ_p(t): t∈S⟩, und lower_p=max(0,d_p−u) gelten:
1. **Ausgaberang:** ⟨v_t: t∈S⟩=F₂^N.
2. **Punktpreis, gemeinsam:** d_p≤h_p+u (Codex §4). Mit Σh_p=27−u und h_p≤dim W_p*+b_p+frei_p folgt:
   - Σ_p lower_p ≤ 27−u;
   - Σ_p max(0, lower_p−dim W_p*−b_p) ≤ Auffüllung = 4−u−|Blocksatz|;
   - d_p ≤ cap_p = dim W_p*+b_p+Auffüllung+u.
3. **Produktzahl** (Siebenerbericht §8.1, Auftrag): Gebraucht werden r−|Y|=19+u Ω-Produkte. Ich lese das als Rangbedingung: ⟨Produkte von S⟩ hat mindestens Rang 19+u.

Der Punktpreis aus dem Siebenerbericht prüft Bedingung 2 an jedem Punkt einzeln, mit einer eigenen Kandidatenmenge je Punkt. Hier ist S an allen Punkten dieselbe.

**Hergeleitet.** Bedingung 2 hängt nur von den sieben Räumen W_p(S) ab. Sie wird schwächer, wenn S schrumpft. Die Bedingungen 1 und 3 werden stärker, wenn S wächst. Die Hülle cl(S)={t: ρ_p(t)∈W_p(S) für alle p} hat dieselben W_p. Gibt es also ein zulässiges S, dann auch ein abgeschlossenes. Bedingung 3 lasse ich in der Suche weg; das ist eine Relaxation. Eine frühere Fassung prüfte sie in der Suche, aber nur an der ersten Menge mit vollem v-Rang. Das war unvollständig, deshalb ist sie verworfen. Die Suche entscheidet daher:

> Gibt es eine abgeschlossene Kandidatenmenge C mit vollem v-Rang N, deren sieben lokale Dimensionen Bedingung 2 erfüllen?

**Hergeleitet (Suchverfahren, `search.hpp`).** Zustand ist eine abgeschlossene Menge C. Jeder Kandidat führt seine Reste modulo W_p mit, reduziert an den Pivots. Er liegt genau dann in der Hülle, wenn alle sieben Reste null sind.
- **Verzweigung.** Ist der v-Rang von C kleiner als N, wird eine Linearform φ≠0 mit φ(v_t)=0 für alle t∈C gewählt. Jede zulässige Obermenge enthält einen Kandidaten mit φ(v_t)=1. Verzweigt wird über diese Kandidaten t, Kind ist cl(C∪{t}). Gewählt wird die Kernform mit den wenigsten Treffern.
- **Verbotene Geschwister.** Ist das Kind von t abgearbeitet, darf t in den späteren Geschwistern nicht mehr vorkommen. Jede Lösung, die t enthält, liegt im Teilbaum von t: Ist t_j der erste Kandidat der Reihenfolge in der Lösung S*, so gilt cl(C∪{t_j})⊆S*, und S* meidet alle früheren. Die besuchten Zustände werden mit ihrer Verbotsmenge gemerkt.
- **Schranke 1.** Ein später hinzukommender Kandidat muss schon allein von C aus Bedingung 2 erfüllen, denn die Kosten sind monoton. Tragen die so bezahlbaren Kandidaten zusammen mit C nicht den Rang N, wird abgebrochen.
- **Schranke 2.** Hat ein Punkt nur noch Platz für r≤3 weitere Dimensionen, liegen die Reste aller späteren Kandidaten dort in einem r-dimensionalen Raum. Er enthält höchstens 2^r−1 Restwerte ≠0. Wegen der Submodularität des Rangs ist der erreichbare v-Rang höchstens der Rang der Basis plus die Summe der 2^r−1 größten Zugewinne einzelner Restwerte. Die Basis besteht aus C und den bezahlbaren Kandidaten mit Rest null.
- **Untergrenzen.** Der exakte Einzelpunktpreis (Stufe 5) ist eine Untergrenze für jedes d_p.

Ohne Suchgrenze ist das Verfahren exakt. Es endet, weil jedes Kind echt größer ist.

**Hergeleitet (Stufen).**
- **Stufe 5:** derselbe Algorithmus an einem Punkt allein, als Minimierung von d_p. Das ist der Punktpreis des Siebenerberichts, ohne Suchgrenze. Gegenprobe `pointcheck` vergleicht mit `minimum_dimension` aus `lift.cpp` (§7). Danach die Buchführung aus Bedingung 2.
- **Stufe 6a:** die Suche mit Hülle und Kosten nur an zwei Punkten; die anderen fünf gehen mit ihrem Stufe-5-Preis ein. Scheitert ein Paar, scheitert auch die volle Suche.
- **Stufe 6b:** die volle Suche an allen sieben Punkten.

Gleiche Instanzen (gleiche Zeilen, Kappen, Basen und Preise) werden nur einmal gerechnet.

**Nachgerechnet (Zeugen).** Findet Stufe 6b eine Menge, prüfen die Programme sie ein zweites Mal direkt an den rohen Zeilen, ohne Koordinaten und Reste: Hülle, v-Rang, Dimensionen, Kappen, Budget, Auffüllung und Produktrang. Bei h=7 macht das `simul.cpp` selbst. Bei h=6 macht es `h6inst.py` in Python, unabhängig vom C++-Code.

## 2. h=7: die beiden D₂-Klassen (`simul.cpp`)

**Nachgerechnet** (`ref/h7-summary.txt`, `ref/simul-*.txt`, `ref/h7-siebener.txt`). `simul.cpp` rechnet für jede Tafel der Passlisten die Stufen (a) bis (c) des Siebenerberichts neu. Für jeden Blocksatz und Schlüsselraum, der den Punktpreis besteht, folgen die Stufen 6a und 6b. Stufe 5 reproduziert die Zahlen des Siebenerberichts genau.

| Modell | Klasse | Tafeln (Passliste) | u=2: Punktpreis / gemeinsam | u=1: Punktpreis / gemeinsam | Schlüsselräume nach Stufe 5 | fallen in 6a | fallen in 6b |
|---|---|---:|---:|---:|---:|---:|---:|
| same-7-7 | gleicher Außenpunkt | 1872 | 864 / 0 | 1872 / 0 | 6336 | 3744 | 2592 |
| diff-3-5 | verschiedene Außenpunkte | 252 | 152 / 0 | 132 / 0 | 2064 | 1552 | 512 |
| diff-3-7 | verschiedene Außenpunkte | 240 | 152 / 0 | 208 / 0 | 1728 | 1312 | 416 |

Schlüsselräume werden mit Wiederholungen gezählt, auch die aus dem Zwischenspeicher.

**Hergeleitet.** Keine Tafel der drei Modelle hat bei u=1 oder u=2 einen Blocksatz und Schlüsselraum mit gemeinsamer Ω-Auswahl. Nach dem Siebenerbericht vertreten die drei Modelle die beiden D₂-Klassen vollständig. Beide Klassen sind damit für (2,2,1) und (2,2,2) ausgeschlossen, unter den Eingängen von §0. Die Produktbedingung wird dafür nicht gebraucht.

**Nachgerechnet** (Gegenproben §7). Der Ausschluss ist robust. Auf der Stichprobe von §7 entstehen keine Zeugen, wenn die Hülle Punkt 7 ignoriert (`simclosure`) oder das Budget um eins steigt (`simbudget`). Ohne Kappen und Auffüllung (`simcap`, nur außerhalb von `run.sh` auf den ersten 30 Tafeln von diff-3-5) ändert sich nur die Aufteilung auf 6a und 6b; Zeugen gibt es auch dann nicht. Erst mit v-Rang N−1 (`simrank`) entstehen Zeugen. Sie bestehen die Rohdatenprüfung unter derselben Schwächung.

## 3. h=6: Instanzen (`h6inst.py`)

**Hergeleitet.** `h6inst.py` folgt `linear.py`: Modell je Tafel, wirkliche Blockkosets, Zielkoordinaten, gemeinsamer Schlüssel und Ausgaberäume. Für jeden Ausgaberaum, der den Ausgabelift besteht, schreibt es eine Instanz:
- die Kandidaten mit v_t und den sieben lokalen Zeilen. Lokal heißt: Pfad modulo den vollen reinen Pfaden und den gewählten Blockpfaden der anderen Punkte, wie in Codex' Punktpreis;
- Kappen und Basen aus dim W_p*, b_p, Auffüllung und u.

Gleiche Zeilen werden zusammengefasst. Sie liegen immer gemeinsam in der Hülle.

**Nachgerechnet** (`ref/h6-codex.txt`, `ref/h6-stat.txt`). Die Zähler stimmen für alle 74 Paare aus Tafel und u mit `codex-14-8-schluss/ref/linear.txt` überein: Zielrang, Blocksätze, vergrößerter Zielkern, Ausgaberäume und bestehende Blocksätze. Summen: u=2 7532 Blocksätze, 138 Ausgaberäume, 117 bestehende Blocksätze; u=1 25916, 1352, 1352. Zusammen 1490 Instanzen.

## 4. h=6: Ergebnisse je Tafel (`h6sim.cpp`)

**Nachgerechnet** (`ref/h6-tables.txt`, `ref/h6sim.txt`). Spalten: Instanzen (Ausgaberäume), davon nach Stufe 5, nach Stufe 6a, mit Zeugen. Keine Suche hat eine Grenze, keine Instanz bleibt unentschieden.

u=2 (die 12 Tafeln, die bei Codex den Punktpreis erreichen):

| Tafel | Instanzen | nach Stufe 5 | nach 6a | Zeugen | Ergebnis |
|---|---:|---:|---:|---:|---|
| (81,1024,8226,131072) | 37 | 37 | 37 | 7 | Zeuge |
| (81,1024,8352,131072) | 2 | 1 | 0 | 0 | ausgeschlossen |
| (81,1024,65536,8224) | 4 | 4 | 2 | 2 | Zeuge |
| (81,1024,65536,16544) | 19 | 11 | 3 | 2 | Zeuge |
| (145,1024,16420,131072) | 12 | 8 | 0 | 0 | ausgeschlossen |
| (147,1088,65699,131072) | 7 | 0 | 0 | 0 | ausgeschlossen |
| (4306,1024,8226,131072) | 1 | 1 | 0 | 0 | ausgeschlossen |
| (8273,1024,16420,131072) | 14 | 10 | 0 | 0 | ausgeschlossen |
| (8337,1024,16420,131072) | 4 | 2 | 0 | 0 | ausgeschlossen |
| (8593,1024,16420,131072) | 2 | 0 | 0 | 0 | ausgeschlossen |
| (16529,1024,16420,131072) | 4 | 2 | 0 | 0 | ausgeschlossen |
| (16529,1024,32808,131072) | 32 | 2 | 0 | 0 | ausgeschlossen |

u=1 (alle 27 Tafeln):

| Tafel | Instanzen | nach Stufe 5 | nach 6a | Ergebnis |
|---|---:|---:|---:|---|
| (81,1024,8226,131072) | 101 | 101 | 101 | ausgeschlossen (6b) |
| (81,1024,8352,131072) | 4 | 3 | 0 | ausgeschlossen |
| (81,1024,65536,8224) | 20 | 13 | 1 | ausgeschlossen (6b) |
| (81,1024,65536,16544) | 139 | 51 | 11 | ausgeschlossen (6b) |
| (83,1152,65536,16416) | 48 | 16 | 0 | ausgeschlossen |
| (83,1152,65536,33056) | 182 | 17 | 0 | ausgeschlossen |
| (83,1152,65664,16416) | 20 | 4 | 0 | ausgeschlossen |
| (83,1152,65664,16544) | 8 | 5 | 0 | ausgeschlossen |
| (145,1024,16420,131072) | 50 | 34 | 0 | ausgeschlossen |
| (145,1024,65536,16416) | 16 | 0 | 0 | ausgeschlossen (5) |
| (145,1024,65536,33056) | 80 | 0 | 0 | ausgeschlossen (5) |
| (4306,1024,8226,131072) | 2 | 2 | 2 | ausgeschlossen (6b) |
| (8273,1024,8226,131072) | 6 | 3 | 0 | ausgeschlossen |
| (8273,1024,16420,131072) | 53 | 44 | 0 | ausgeschlossen |
| (8274,1024,65536,16416) | 18 | 5 | 0 | ausgeschlossen |
| (8275,1024,65536,8224) | 4 | 0 | 0 | ausgeschlossen (5) |
| (8275,9344,65536,8224) | 8 | 0 | 0 | ausgeschlossen (5) |
| (8337,1024,16420,131072) | 12 | 6 | 0 | ausgeschlossen |
| (8593,1024,16420,131072) | 7 | 4 | 0 | ausgeschlossen |
| (16468,1024,65536,160) | 28 | 0 | 0 | ausgeschlossen (5) |
| (16468,1024,65536,32928) | 102 | 1 | 0 | ausgeschlossen |
| (16469,17664,65536,160) | 48 | 22 | 0 | ausgeschlossen |
| (16469,17664,65536,32928) | 190 | 7 | 0 | ausgeschlossen |
| (16529,1024,16420,131072) | 24 | 16 | 0 | ausgeschlossen |
| (16529,1024,32808,131072) | 126 | 11 | 0 | ausgeschlossen |
| (16529,1024,65536,16416) | 8 | 0 | 0 | ausgeschlossen (5) |
| (32913,1024,65536,288) | 48 | 0 | 0 | ausgeschlossen (5) |

**Hergeleitet.** Bei u=1 hat keine der 27 Tafeln eine gemeinsame Auswahl. (2,2,1) ist bei h=6 ausgeschlossen, unter den Eingängen von §0. Bei u=2 bleiben drei Tafeln mit Zeugen, (2,2,2) bei h=6 ist offen.

**Nachgerechnet.** Codex' Punktpreis war bei den meisten Schlüsselräumen gekappt und zählte dann nur die Untergrenze (Codex §4: Grenzen griffen bei 113 bzw. 1287 Tests). Der exakte Preis aus Stufe 5 entfernt schon allein sieben Tafeln mit u=1 (in der Tafel mit «(5)» markiert) und zwei mit u=2: (147,1088,65699,131072) und (8593,1024,16420,131072).

## 5. Die Zeugen bei h=6, u=2

**Nachgerechnet** (`ref/h6sim.txt`, `ref/h6-verify.txt`). Jede Zeile nennt eine Instanz, die Dimensionen d₁…d₇, die Kosten Σlower_p (Grenze 25), die Größe der Hülle und den Produktrang der Hülle. Alle 11 Zeugen bestehen die Rohdatenprüfung von `h6inst.py` mit Ausgaberang 19=N, Überschuss 0 über die Basen und Produktrang ≥21.

| Instanz | Tafel | Blocksatz | d₁…d₇ | Kosten | Hülle | Produktrang |
|---:|---|---|---|---:|---:|---:|
| 7 | (81,1024,8226,131072) | 6.1.9;6.2.6.48 | 6 6 6 5 6 4 5 | 24 | 218 | 60 |
| 9 | (81,1024,8226,131072) | 6.1.9;6.2.7.56 | 6 6 6 5 6 4 5 | 24 | 206 | 60 |
| 11 | (81,1024,8226,131072) | 6.2.1.8;6.2.6.48 | 6 5 6 5 6 5 5 | 24 | 210 | 60 |
| 12 | (81,1024,8226,131072) | 6.2.1.8;6.2.7.56 | 6 5 6 5 6 5 5 | 24 | 210 | 60 |
| 25 | (81,1024,8226,131072) | 6.1.54;6.2.7.56 | 6 6 6 5 6 4 5 | 24 | 206 | 60 |
| 29 | (81,1024,8226,131072) | 6.2.6.48;6.1.63 | 6 6 6 5 6 4 5 | 24 | 218 | 60 |
| 31 | (81,1024,8226,131072) | 6.2.6.48;6.2.7.56 | 6 5 6 5 6 5 5 | 24 | 210 | 60 |
| 146 | (81,1024,65536,8224) | 5.1.18;6.2.6.48 | 6 6 5 5 4 6 6 | 24 | 202 | 60 |
| 148 | (81,1024,65536,8224) | 5.2.2.16;6.2.6.48 | 6 5 6 5 6 5 6 | 25 | 214 | 62 |
| 177 | (81,1024,65536,16544) | 2.2.4.32;5.2.2.16 | 6 6 6 5 6 5 5 | 25 | 78 | 37 |
| 187 | (81,1024,65536,16544) | 5.2.2.16;6.2.6.48 | 6 5 5 5 6 6 6 | 25 | 78 | 37 |

Blocksatz in der Schreibweise von `h6inst.py`: Punkt.Größe.Fehlerwerte, Blöcke durch «;» getrennt. Alle drei Zeugentafeln haben Zielrang 18 (24 reine Potentialrichtungen, Codex §3).

**Hergeleitet.** Die Zeugen sind keine Zerlegungen. Sie zeigen nur: Ausgaberang, Schlüsselraum, die gemeinsamen lokalen Dimensionen mit Budget, Kappen und Auffüllung und die Produktzahl lassen sich in diesen drei Tafeln mit derselben Ω-Auswahl zugleich erfüllen.

## 6. Hängestelle: h=6, (2,2,2)

**Hergeleitet.** Drei Ansätze, jeder mit Fortschritt:
1. die exakte Suche über abgeschlossene Mengen mit den Schranken 1 und 2;
2. die Paarrelaxation 6a;
3. die verbotenen Geschwister.

Erst der dritte entscheidet alle Instanzen ohne Suchgrenze, darunter Instanz 187. Für h=7 und für h=6, u=1 reicht das zum Ausschluss. Für h=6, u=2 ist die gemeinsame Auswahl in den drei Tafeln (81,1024,8226,131072), (81,1024,65536,8224) und (81,1024,65536,16544) erfüllbar. Mit den hier codierten Bedingungen ist sie nicht auszuschließen, auch nicht mit der Produktzahl.

Die genaue Stelle: Codiert sind Rangbedingungen und Dimensionsbilanzen. Nicht codiert ist:
- Der Überschuss d_p−h_p≤u entsteht an jedem Punkt aus den Ausgaberelationen in U_r (Codex §4). Die Suche erlaubt ihn an jedem Punkt unabhängig. Eine wirkliche Zerlegung hat an allen Punkten dieselben u=2 Relationen.
- Die Zeugen schöpfen diesen Spielraum fast überall aus. Alle d_p sind mindestens 4, also lower_p=d_p−2. Aus h_p≥lower_p und Σh_p=25 folgt: Bei Kosten 24 ist d_p−h_p=2 an sechs Punkten und 1 an einem, bei Kosten 25 ist d_p−h_p=2 an allen sieben. Eine Kopplung über U_r würde hier ansetzen.
- Die Werte selbst sind nicht codiert: die Koeffizienten der Y-Pfade und der Ausgaben, also Gleichungen statt Ränge.

Diese gemeinsame Kopplung über U_r habe ich nicht formuliert. Die Zeugen stehen vollständig in `ref/h6sim.txt` (Zeilen WITNESS mit den gewählten Zeilen als PICKS). `h6inst.py` liest sie wieder ein.

## 7. Gegenproben

**Nachgerechnet** (`ref/gegenproben.txt`). Stichproben: die ersten 15 Tafeln der Passliste diff-3-5 (h=7) und die ersten 100 Instanzen (h=6). Jede Bedingung der Suche wird einmal abgeschwächt, jedes gleichwertige Verfahren einmal ersetzt. SAME/DIFF vergleicht die gesamte Ausgabe mit dem Lauf ohne Eingriff. «verdicts» vergleicht nur die Entscheidungen, ohne die Aufteilung auf 6a und 6b.
- **Abschwächungen** (dürfen DIFF geben, Zeugen müssen die Prüfung unter derselben Abschwächung bestehen):
  - `simrank`: v-Rang N−1, auch in Stufe 5;
  - `simclosure`: die Hülle ignoriert Punkt 7;
  - `simbudget`: Budget 28−u.
- **Gleichwertige Varianten** (müssen SAME geben):
  - `simlb`: ohne Stufe-5-Untergrenzen;
  - `nobound2`: ohne Schranke 2;
  - `noforbid`: ohne verbotene Geschwister;
  - `simphi`: nur die erste Kernform statt der mit den wenigsten Treffern (nur h=7);
  - `nopair`: ohne Stufe 6a (nur Entscheidungen verglichen);
  - `pointcheck`: Stufe 5 gegen `minimum_dimension` aus `lift.cpp`, je Punkt und Schlüsselraum.
- Bei h=6 prüft `h6inst.py` die Zeugen der Abschwächungen **ohne** Abschwächung. Es muss sie also verwerfen (verify-fail), soweit sie nicht auch echte Zeugen sind.

| Gegenprobe | Ausgabe | Entscheidungen | Zeugen | davon bestätigt |
|---|---|---|---:|---:|
| h7 `simrank` | DIFF | DIFF | 4 | 4 (Prüfung mit N−1) |
| h7 `simclosure` | SAME | SAME | 0 | – |
| h7 `simbudget` | SAME | SAME | 0 | – |
| h7 `simlb` | SAME | SAME | 0 | – |
| h7 `nobound2` | SAME | SAME | 0 | – |
| h7 `noforbid` | SAME | SAME | 0 | – |
| h7 `simphi` | SAME | SAME | 0 | – |
| h7 `nopair` | – | SAME | – | – |
| h7 `pointcheck` | 826 gleich, 0 verschieden | – | – | – |
| h6 `simrank` | DIFF | – | 72 | 2 (ohne Schwächung) |
| h6 `simclosure` | DIFF | – | 67 | 5 (ohne Schwächung) |
| h6 `simbudget` | SAME | – | 7 | 7 |
| h6 `simlb` | SAME | – | 7 | 7 |
| h6 `nobound2` | SAME | – | 7 | 7 |
| h6 `noforbid` | SAME | – | 7 | 7 |
| h6 `nopair` | – | SAME | – | – |

**Nachgerechnet.** Die Abschwächungen erzeugen bei h=6 viele Scheinzeugen, und `h6inst.py` verwirft sie. Die wenigen bestätigten liegen alle in Instanzen, die auch ohne Abschwächung Zeugen haben: bei `simclosure` die Instanzen 7, 11, 12, 29, 31, bei `simrank` 7 und 29. Die Stichprobe der ersten 100 Instanzen hat ohne Abschwächung Zeugen in 7, 9, 11, 12, 25, 29 und 31. Ein bestätigter Scheinzeuge in einer ausgeschlossenen Instanz hätte eine Lücke der Suche gezeigt.

**Nachgerechnet** (außerhalb von `run.sh`, Rechenblöcke unter 30 Minuten):
- `simbudget` auf allen 1490 Instanzen von h=6: keine Entscheidung ändert sich.
- `simcap` (Kappen und Auffüllung aus) auf den ersten 30 Tafeln von diff-3-5: DIFF in der Aufteilung auf 6a und 6b, aber kein Zeuge. Für `run.sh` ist diese Probe zu langsam.
- `simphi` bei h=6 ist zu langsam für `run.sh`: auf den ersten 180 Instanzen nach fünf Minuten nicht fertig, abgebrochen.

## 8. Reproduktion

**Nachgerechnet.** `opus-14-8-d2/run.sh` (POSIX) übersetzt `gen.cpp`, `simul.cpp` und `h6sim.cpp` und rechnet:
1. Modelle und Y-Tafeln der drei D₂-Modelle, Abgleich mit den Prüfsummen in `opus-14-8-siebener/ref/` (`ref/inputs.txt`); parallel dazu die h=6-Instanzen;
2. Abgleich der h=6-Zähler mit Codex (`ref/h6-codex.txt`) und die Passlisten aus `opus-14-8-siebener/ref/lift-*.txt`;
3. h=7, jedes Modell in zwei Teilen (`ref/simul-*.txt`, `ref/h7-summary.txt`, `ref/h7-siebener.txt`);
4. h=6 in zwei Teilen, Rohdatenprüfung der Zeugen (`ref/h6sim.txt`, `ref/h6-tables.txt`, `ref/h6-summary.txt`, `ref/h6-verify.txt`);
5. die Gegenproben.

Jede Ausgabe wird mit `ref/` verglichen. Es laufen immer höchstens zwei Prozesse. Reproduktionslauf mit `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh`, also auf genau zwei Kernen: Rückgabecode 0, «Referenzvergleich identisch», Laufzeit 1051 s (17,5 min). Ohne Kernbindung auf vier Kernen: 987 s. Benötigt werden Python 3 und ein C++17-Compiler. Die Ordner `opus-14-8-siebener/` und `codex-14-8-schluss/` müssen daneben liegen.

| Datei | Inhalt |
|---|---|
| `search.hpp` | Stufen 5 und 6: Suche über abgeschlossene Mengen |
| `simul.cpp` | h=7: Stufen (a) bis (c) aus `lift.cpp`, dann Stufen 5, 6a, 6b, Rohdatenprüfung |
| `h6inst.py` | h=6: Instanzen nach `linear.py`; mit Zeugendatei Rohdatenprüfung |
| `h6sim.cpp` | h=6: Stufen 5, 6a, 6b je Instanz |
| `common.hpp`, `gen.cpp`, `models.py` | unverändert aus `opus-14-8-siebener/` |
