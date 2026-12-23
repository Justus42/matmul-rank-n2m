Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Hängt R₂(⟨3,2,12⟩) = 60 an E₁₁ oder an R₂(⟨3,2,11⟩) = 55?

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-gegenlesung-m12-ohne-e11.md](auftrag-opus-gegenlesung-m12-ohne-e11.md), Auftragsnummer `opus-gegenlesung-m12-ohne-e11`. **Lesestand:** [`17bacec77244ced5ec1fe3c1d3fdc45c1b00eb80`](https://github.com/Justus42/matmul-rank-n2m/commit/17bacec77244ced5ec1fe3c1d3fdc45c1b00eb80) auf `main` (Merge von #1970). Das ist der erste Commit der ersten Elternlinie von `main`, der den Auftrag enthält; sein Vorgänger `cc7f29f` enthält ihn nicht. Meine Arbeitskopie stand genau auf diesem Commit.

**Belegarten.** *hergeleitet*: eigene Rechnung oder Lesung in diesem Bericht. *nachgerechnet*: eigener Programmlauf, Ausgaben im Ordner [opus-gegenlesung-m12-ohne-e11/](opus-gegenlesung-m12-ohne-e11/). *übernommen*: aus der genannten Datei, ohne eigene Prüfung des Inhalts. *vermutet*: nicht belegt. Die Kennzeichnung am Anfang eines Absatzes oder einer Tabellenzeile gilt bis zur nächsten.

Abkürzungen wie im Auftrag: FB = [fable-beweisarchitektur.md](fable-beweisarchitektur.md), AS = [codex-astra-a11-a12-f2.md](codex-astra-a11-a12-f2.md), RB = [opus-lean-rahmenbruecke.md](../char2-allgemein/opus-lean-rahmenbruecke.md) mit dem Paket `paket-rahmenbruecke`, FR = Paket `paket-f2-rest` ([BinaryRestProfiles.lean](../char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean)). R(k) steht für R_F₂(⟨3,2,k⟩).

## Teil 1: Urteil

### Übersicht

| Knoten | Gegenstand | Benutzt 55, E₁₁ oder Lemma S mit k = 11? | Urteil |
|---|---|---|---|
| K0 | Obergrenze 60 | nein | trägt |
| K1 | Untergrenze 59, unabhängige Produkte | nein | trägt |
| K2 | Profilliste bei 12: genau A₁₂ und C₁₂ | nein | trägt |
| K3 | Rahmenbrücke bei m = 12 | nein | trägt |
| K4a | A₁₂ über FB Satz 3 (Lemma S, S1, S2) | **ja**: S1 und S2 brauchen R(11) = 55 | wird nicht gebraucht |
| K4b | A₁₂: straff ⇒ Astras Datensatz mit k = 13 | nein | trägt |
| K4c | A₁₂: AS §§3–6, Abstieg und Rahmentest | nein | trägt |
| K4 | A₁₂ insgesamt | nein | **trägt mit Korrektur** (der Lesart in der Lage, siehe unten) |
| K5a | C₁₂: Paarliste (Astra e11-c12 §§1–3) | nein | trägt |
| K5b | C₁₂: E₁₁-Hebel §3, §5 als Rahmeneingang | Methode aus E₁₁ §§3–5, nicht das Ergebnis | trägt, mit Vorbehalt V1 |
| K5c | C₁₂: Helium-Reste §§4.1, 5.1 | nein | trägt |
| K5d | C₁₂: Fälle Nr. 1–8 | nein | trägt |
| K5e | C₁₂: drei Einsetzstellen (Lemma S) | im Text einmal „Rangwerte bis 11“ | **trägt mit Korrektur** (Restbreite 2 statt 1) |
| K5f | C₁₂: (B4) bei j = 1 in Nr. 4 | **ja**: (B4) bei j = 1 ist R(11) = 55 | **trägt mit Korrektur** (Schranke 18 aus `opus-c12-j1-lauf.md`) |
| K5g | C₁₂: Suchprogramme | nein | trägt; zwei Projektionsschritte nur nachgelaufen (V2) |
| K5 | C₁₂ insgesamt | nein | **trägt mit Korrektur** |

### Gesamturteil

**Hergeleitet, mit nachgerechneten Programmen: R₂(12) = 60 hängt weder an E₁₁ noch an R₂(11) = 55 noch an Lemma S mit k = 11.** Urteil: **trägt mit Korrektur.** Die Abhängigkeit in [lage-n2m.md](../lage-n2m.md) §3 (Zeile 129: „A₁₂: Lemma S mit k ≤ 11“; Zeile 155: „m = 11 und m = 12 hängen weiter an E₁₁“; Zeilen 158–159) beschreibt nur Fables Weg über Satz 3. Dieser Weg wird nicht gebraucht. A₁₂ fällt über die Rahmenbrücke (straff) und AS §§3–6, und AS benutzt keinen kleineren Rang. Das hat Helium in #1699 schon festgestellt, und die Lage nennt diese Gegenlesung in Zeile 41 selbst. C₁₂ braucht die 55 nach den beiden Ersetzungen K5e und K5f nicht. Das bestätigt Opus #1942 mit eigener Rechnung.

**Hergeleitet.** Benutzt werden nur diese Ränge kleinerer Breite:
- R(9) ≥ 45: in Lean über `ZMod 2` (`five_mul_le_rank` in `paket-k5-k7`, `binary_nine_rank_zmod_two` in FR).
- R(2) = 11: Literatur (Alekseyev 1985), im Repo in [ergebnisse/einzelheiten-lean.md](../../ergebnisse/einzelheiten-lean.md) Z. 36–38 und in der README-Tabelle. Lean gibt bisher nur R(2) ≥ 10. Gebraucht wird die 11 nur an einer Stelle (K5e, zwei Dreier mit 19 Paaren).
- R(1) = 6: elementar (Abflachung).

Weitere Eingänge sind die Untergrenze 59 aus B-040 und die Obergrenze 60 aus B-043.

**Hergeleitet.** Der Auftrag verlangt einen Abbruch an einem Knoten, der die 55 wirklich braucht. Einen solchen Knoten habe ich nicht gefunden. Die drei Stellen, an denen die 55 im Text steht oder in einer Formel enthalten ist (K4a, K5e erste Zeile, K5f), haben einen Ersatz, der ohne 55 trägt.

**Nachgerechnet.** Alle benutzten Programme liefen neu: 37 Vergleiche gegen die abgelegten Ausgaben fremder Programme, alle gleich. Darunter sind die 126 Seeds des Dreieratoms in beiden Fassungen (`tl.cpp`, `tl_fast.cpp`) und der volle Lauf des unabhängigen Lift-Nachbaus mit `compare.py` (Tabelle unten).

### K0: Obergrenze 60

**Übernommen.** R(12) ≤ 60 nach Hopcroft–Kerr (B-043, README-Tabelle). Die Obergrenze berührt die Frage nicht. **Trägt.**

### K1: Untergrenze 59 und unabhängige Produkte

**Übernommen.** 5R ≥ 24m + 7 für m ≥ 12 über jedem Körper (B-040, `rank_three_two_yang_plus_one`, README Z. 18), also R(12) ≥ 59.

**Hergeleitet.** Dieselbe 59 gibt in den Paketen auch `binary_slope` (39m ≤ 8r, 468/8 = 58,5). Für den Ausschluss nimmt man ein Verfahren der Länge 59 an. Wegen R(12) ≥ 59 ist es minimal, seine Produkte sind also unabhängig (`indepProducts_of_le` in `RBCount.lean`). Das ist die einzige Rangvoraussetzung der Rahmenbrücke. **Trägt.**

### K2: Profilliste bei 12

**Übernommen.** `binary_rest_profile_twelve` (FR, Z. 165–172) gibt für jedes binäre Verfahren der Länge 59 eines der Profile A₁₂ = (3,0,0,0,4,3,0) oder C₁₂ = (4,0,1,0,1,4,0), geordnet als (v,g,d,e,h*,n,s). Der Satz hat außer r + 1 = 5m keine Rangvoraussetzung. Actions-Lauf [51121404400](https://github.com/Justus42/matmul-rank-n2m/actions/runs/51121404400): Job „Build paket-f2-rest and report axioms“ grün, im Log kein `sorryAx`.

**Hergeleitet.** Zwischen diesem Lauf (Commit `83306dc`) und dem Lesestand hat sich unter `erkundung/char2-allgemein/lean/` nur `paket-e11-rang-drei` geändert. Der grüne Lauf gilt also für den gelesenen Inhalt von FR und RB. Der Lauf auf dem Lesestand selbst (51250560199) war bei meiner Abfrage noch nicht fertig.

**Nachgerechnet.** [profil12.py](opus-gegenlesung-m12-ohne-e11/profil12.py), [Ausgabe](opus-gegenlesung-m12-ohne-e11/profil12.txt), zählt die Profile bei m = 12, r = 59, s = 0 aus den Voraussetzungen von `rest_arith` neu ab. Es bleiben fünf Kandidaten. `six_n_le_S` lässt genau A₁₂ und C₁₂ übrig, gleich `restProfiles 12`. Mit 2g ≤ d + e allein überlebte noch B₁₂ = (4,0,0,1,1,4,0). B₁₂ fällt in Lean an `six_n_le_S`. Die Prosa-Liste der Defektreduktion mit B₁₂ (Ausschluss dort über L = 24 > 23) wird damit nicht gebraucht.

**Trägt.** A₁₂ und C₁₂ sind alle Profile. E₁₁ ist ein Profil bei m = 11 und kommt bei m = 12 nicht vor.

### K3: Rahmenbrücke bei m = 12

**Übernommen.** Der Satz `binary_rest_profile_omega` (RB, `RBFrame.lean` Z. 414) gilt für 10 ≤ m ≤ 15, r + 1 = 5m und unabhängige Produkte. Er gibt in **einem** bewegten Rahmen M zugleich das Profil in `restProfiles m` und die Schranke |Ω| + r ≤ 6m + 4g + 4d (K3). Dazu kommen `six_mul_le` (6m ≤ r + |Ω|, K4), `count_le` (12m ≤ 2r + |Ω| + |Ω′|) und `rightVal_ne_zero_of_card_le`. Actions: Job „Build paket-rahmenbruecke and report axioms“ im selben Lauf grün, kein `sorryAx`.

**Hergeleitet (Nachvollzug bei m = 12, r = 59).**
- **A₁₂, g = d = 0.** K3 gibt |Ω| ≤ 72 − 59 = 13, K4 gibt |Ω| ≥ 13. Also |Ω| = 13 = m + 1 und |Ω| + r = 6m. Damit greift `rightVal_ne_zero_of_card_le`: Alle rechten Werte auf Ω sind ≠ 0 (T3). In `count_le` steht 144 ≤ 118 + 13 + |Ω′| mit Ω′ ⊆ Ω (`omega'_subset`). Also ist |Ω′| = 13 und die Summe wird zur Gleichheit 144 = 144. Jede Teilungleichung der Summe ist dann scharf: (W1), (W2) je Farbe, (W3) und Σ dim D_c = dim V₀. Das ist FB Satz 1 mit σ₁ = σ₂ = σ₃ = 0, das Verfahren ist **straff**. FB Satz 1′ gibt dann (T1)–(T4): V₀ = D₁ ⊕ D₂ ⊕ D₃ mit Dimension 2m − 1 = 23 und Kodimension 13, und die 13 Klassen bilden eine Basis von E/V₀. Die Zahlen stehen auch in profil12.txt, Teil 2.
- **C₁₂, g = 0, d = 1.** K3 und K4 geben 13 ≤ |Ω| ≤ 17. Das verträgt sich mit Astras |Ω| = 13 + u + d_Ω + q_Ω mit u ≤ d_Ω + q_Ω ≤ 2 (K5a). Die Brücke legt hier nichts fest. Die C₁₂-Kette leitet ihre Eingänge selbst her.
- Bei m = 11 hat `eleven_omega_rval` den zweiten Ausgang „Profil E₁₁“, weil `restProfiles 11` E₁₁ enthält. Bei m = 12 gibt es diesen Ausgang nicht. **Die Brücke bei 12 enthält E₁₁ an keiner Stelle.**
- Profil und Schranke stehen im selben M. Die Rahmeninvarianz (FA Satz I, H5) wird für A₁₂ deshalb nicht gebraucht.

**Hergeleitet.** In Lean gibt es keinen Satz `twelve_omega_rval`. Der Beweis von `eleven_omega_rval` (RBBridge.lean Z. 103–125) geht mit 12 und 59 wörtlich durch, mit `binary_slope` für 59 ≤ R wie bei `ten_rank_ge_49`. Ohne Lean-Werkzeugkette in der Sitzung habe ich das nicht gebaut.

**Trägt.** g = d = 0 ⇒ straff gilt bei m = 12 in der vom Auftrag gemeinten Form. Lean belegt |Ω| = 13 und rechte Werte ≠ 0. Den Gleichheitsschluss auf σ = 0 habe ich aus dem Beweisgang von `count_le` gelesen; er ist in Lean nicht als eigener Satz formuliert.

### K4: A₁₂

**K4a. Übernommen (FB §6, §3, §7).** Satz 3 setzt R(k) ≥ 5k für alle k < m voraus. Lemma S, S1 und S2 brauchen bei m = 12 die Werte für k = 10 und 11 (FB §3, „aus dem jeweils vorigen Schritt“). Die Tabelle in FB §7 schreibt bei 12: „sobald R_{F₂}(⟨3,2,11⟩) = 55 steht“. **Dieser Weg braucht die 55. Er wird nicht gebraucht.**

**K4b. Hergeleitet.** FB §2, letzter Absatz vor der Tabelle: (T1)–(T3) sind genau Astras Datensatz aus AS §3 mit k = m + 1. Gemeint sind Kodimension m + 1, Endpunkttensoren in V₀, Klassen als Basis und direkte Farbspanne mit Dimensionssumme 2m − 1. Mit K3 liegt dieser Datensatz für jeden 59er vom Profil A₁₂ vor, mit m = 12 und k = 13. Astras eigener Eingang (AS §1 und §2, erster Absatz) leitet dasselbe |Ω| = m + 1 in Prosa aus den Rahmenidentitäten ab. Die Rahmenbrücke ersetzt damit das Restrisiko, das Helium in #1699, Teil 2 Punkt 3 genannt hat („Rahmenidentitäten bei m = 12“), für A₁₂ durch Lean und FB Satz 1′. **Trägt.**

**K4c. Übernommen.** AS §1, letzter Absatz: „Weder ein Wert von L noch … oder ein kleinerer Rangsatz werden im Folgenden benötigt.“ Helium #1699 ([Lesenotiz](begleitchat-lesenotiz.md) Z. 205–222) bestätigt das: Die behaupteten Verzichte sind echt, und §§2–6 samt `test.py` tragen, bedingt auf §1.

**Hergeleitet.** Der Abstieg in AS §§3–4 läuft innerhalb der abstrakten Daten (8 ≤ m ≤ 12, m + 1 ≤ k ≤ 13). Er benutzt nur Dimensionsschranken und die Relationsungleichung Σ(2^{b′−s_n} − 1) ≤ 2^{b′} − 1. Die Hilfsfälle k > m + 1 fallen in AS §4 an b ≥ 3 gegen b ≤ 2. Der Anfang m = 8, 9 fällt in AS §4 selbst. Kein Schritt setzt einen Rang ⟨3,2,k⟩ ein.

**Nachgerechnet.**
- Mein Scan ([scan.py](opus-gegenlesung-m12-ohne-e11/scan.py), [scan.txt](opus-gegenlesung-m12-ohne-e11/scan.txt)) findet in AS, `test.py`, AF ([chatgpt-a-familie-9-11.md](../char2-allgemein/chatgpt-a-familie-9-11.md)) und dem A₁₀-Bericht nur Fehltreffer. Das sind ein Commit-Hash mit „c55“ und das Wort „Einsetzen“ in anderer Bedeutung. Der Rangsatz in AF §7 (Projektion auf m′ = 9) liegt außerhalb der von AS benutzten AF §§0, 2–3.
- `profil12.py` Teil 3 rechnet Astras Farbrangzahlen aus §3 neu. Bei m = 12, k = 13 sind es vier Tripel mit r_c ∈ {7, 8, 9} und Defekt höchstens 1, gleich der Zeile „m 12 r [(7,7,7),(7,7,8),(7,7,9),(7,8,8)] max defect 1“ in Astras `run.log`.
- Astras `test.py` neu gelaufen, Ausgabe zeichengleich mit `run.log`.
- Unabhängig davon die Neufassung des Rahmentests `opus-moonshot-a13-f2/rahmen.py` mit S = 16, reduziert und `--full` ([rahmen16.txt](opus-gegenlesung-m12-ohne-e11/rahmen16.txt), [rahmen16-full.txt](opus-gegenlesung-m12-ohne-e11/rahmen16-full.txt)). Ergebnis: S = 14 ohne Überlebende; S = 15 und S = 16 mit Kapazität höchstens 11, nötig sind 12 bzw. 13. „all budgets fail the capacity test“. A₁₂ hat das Budget 16 (AS §5).

**K4 insgesamt: trägt mit Korrektur.** A₁₂ fällt ohne Lemma S und ohne einen Rang ⟨3,2,k⟩ mit k ≥ 10. Zu korrigieren ist die Lesart „A₁₂ über Lemma S mit k ≤ 11“ in der Lage §3. Sie gilt nur für FBs Weg.

### K5: C₁₂

**Übernommen (Grundlage).** Opus #1942 ([moonshots/3213-fanokern/opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md](../moonshots/3213-fanokern/opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md) §§7–8) hat die Abhängigkeitsfrage für Nr. 1–8 schon gestellt. Ergebnis dort: trägt mit Präzisierung, Richtigkeit der Fallbeweise nicht geprüft. Ich habe die Frage unabhängig wiederholt. Der Scan über 32 Fallbeweis-Dateien und 10 Rahmeneingänge ist in scan.txt abgelegt. Die drei Einsetzstellen habe ich selbst nachgerechnet, alle Programme neu laufen lassen.

**K5a. Paarliste.** *Übernommen:* AS e11-c12 §§1–3 ([codex-astra-e11-c12-f2.md](codex-astra-e11-c12-f2.md)) leitet die Paare (10,18), (11,20), (11,21), (12,23) aus Brent, K35a, Θ-Injektivität und dem formalen Multiplikationsrang her; (10,18) fällt in §3. *Nachgerechnet:* `test.py` zeichengleich. Der Scan findet in §§1–3 keinen Rang kleinerer Breite. **Trägt.**

**K5b. E₁₁-Hebel.** *Übernommen:* [chatgpt-c12-f2-e11-hebel.md](chatgpt-c12-f2-e11-hebel.md) §3 schließt u = 0 bei k_H = 11 und u = 1 mit ℓ₀ = 0 über U_F und Θ. §5 behandelt k_H = 12 formal. *Hergeleitet:* Die Datei benutzt keinen Rang und kein Ergebnis über E₁₁. Z. 35 sagt ausdrücklich: „Kein Anschluss an einen Status oder an eine Obergrenze für den Gesamtrang.“ Im Absatz „L = 21, u = 1, ℓ₀ = 1“ (Z. 67–71) wird für den Teilfall ℒ ⊂ HP₂ der Beweis aus [chatgpt-e11-f2-letzter-datensatz.md](chatgpt-e11-f2-letzter-datensatz.md) §§3–5 übertragen: U-Gerade aus Q_F, Wedge-Argument, drei binäre Rechtsformen, ⟨2,2,3⟩-Projektion. Übertragen wird die **Methode**, nicht die Folgerung „E₁₁ fällt“ (§6 dort). *Nachgerechnet:* `c12-e11-hebel-pruefer.py` zeichengleich mit `begleitchat-lauf.txt`. **Trägt**, mit Vorbehalt V1.

**K5c. Helium-Reste.** *Übernommen:* [antigravity-c12-reste.md](antigravity-c12-reste.md) §5.1 schließt (12,23) mit u = 0 in den Teilfällen (0,1) und (1,0), §4.1 einen Zweig von (11,21) mit u = 2 durch Übertragung von Astras E₁₁-u2-Lücke §5, wieder als Methode. *Nachgerechnet:* `c12_reste_check.py` zeichengleich. Der Scan findet keinen Rang. **Trägt.**

**K5d. Nr. 1–8.** *Übernommen:* die Tabelle in #1942 §8 (verfolgter Rang-Eingang je Fall). *Hergeleitet:* Mein Scan ordnet jeden Treffer in den Fallbeweis-Dateien zu. Außer den Stellen in K5e und K5f sind es Rangtabellen der Suchen, die Aussage 59 ≤ R ≤ 60, algebraisches „Einsetzen“ und Fables C₁₂-Ansatz. Letzterer ([fable-c12-neuer-ansatz.md](fable-c12-neuer-ansatz.md): (B4), (B5), Satz C mit 50 und 55) trägt keinen der acht Fälle. Er wird nur in K5f zitiert. Die Folgerung „R = 55“ der E₁₁-Datei (Kopf und §6) zitiert keine C₁₂-Datei als Eingang. **Trägt.**

**K5e. Einsetzstellen.** *Hergeleitet:* Lemma S (FB §3) lautet dim(V ∩ (F₂³ ⊗ U′)³) ≤ r − 3j − R(m − j). Die linke Seite wächst mit U′. Liegen N unabhängige gute Pfade über einem Rechtsraum der Dimension j ≤ 10, vergrößert man ihn auf Dimension 10 und erhält N ≤ 59 − 30 − R(2).

| Stelle | gebraucht | Rechnung | Rang-Eingang |
|---|---|---|---|
| [gemeinsamer-lift](chatgpt-c12-gemeinsamer-lift.md) §2, Z. 38 (Nr. 2): 21 Pfade ⇒ j ≥ 11 | Text: „21 ≤ 2j − 1“ mit „unteren Rangwerten für schmalere Breiten“, bei j = 1 also R(11) | 59 − 30 − 10 = 19 < 21, mit R(2) = 11 sogar 18; alternativ Dimension 11: 59 − 33 − 6 = 20 < 21 | R(2) ≥ 10 (Lean) genügt |
| [nr1-rest](chatgpt-c12-nr1-rest.md) Z. 63 (Nr. 1): 20 bzw. 19 Paare ⇒ Spann ≥ 11 | schon so formuliert | 59 − 30 − R(2) = 18 | 20 Paare: R(2) ≥ 10; 19 Paare: R(2) ≥ 11 |
| [atomreste](chatgpt-c12-atomreste.md) Z. 29 (Labeltest): 6 Pfade in Rechtsdimension ≤ 3 | Text: „2·3 − 1 = 5“ | 59 − 9 − R(9) ≤ 5 < 6 | R(9) ≥ 45 (Lean) |

Das deckt sich mit #1942 §7. **Trägt mit Korrektur:** In gemeinsamer-lift §2 ist „Rangwerte bis 11“ durch „Restbreite 2“ zu ersetzen. Auch die Fundstelle von R(2) = 11 ist zu ergänzen: #1942 §7 hat im Repo keine gefunden, sie steht in `ergebnisse/einzelheiten-lean.md` Z. 36–38.

**K5f. (B4) bei j = 1 (Nr. 4 und der Fünferteil von Nr. 5, 6).** *Übernommen:* [chatgpt-c12-singulaere-projektion.md](chatgpt-c12-singulaere-projektion.md) Z. 38–40 benutzt Fables (B4). Danach kommt ein rechter Nichtnullwert in höchstens einem W_{P,c} vor, und daraus folgt die Punktsumme ≥ 21 − j. (B4) ist Lemma S mit R(12 − j) = 5(12 − j) ([fable-c12-neuer-ansatz.md](fable-c12-neuer-ansatz.md) Z. 102), **bei j = 1 also R(11) = 55**. [opus-c12-j1-lauf.md](opus-c12-j1-lauf.md) §1 leitet ohne (B4) nur ≥ 18 her und lässt die Suche mit Schranke 18 neu laufen: 0 verträgliche Kombinationen. #1942 Punkt 6 hat das gegengelesen. *Nachgerechnet:* `search4orb-j1` voll und die Variante „nur 18/19“, beide zeichengleich mit `ausgabe-j1-voll.txt` und `ausgabe-j1-zusatz.txt`. **Trägt mit Korrektur:** Der Beweis von Nr. 4 muss auf `opus-c12-j1-lauf.md` verweisen, nicht auf (B4).

**K5g. Suchprogramme.** *Nachgerechnet:* siehe die Tabelle des Nachlaufs. Alle Fallprogramme liefen neu und stimmen mit den abgelegten Ausgaben überein. Die Grad-eins-Lifts von Nr. 2 (`lift.cpp`, `tl.cpp`/`tl_fast.cpp`) haben einen unabhängigen Nachbau ([opus-nachbau-c12-lifts.md](opus-nachbau-c12-lifts.md), #1956), den ich ebenfalls voll laufen ließ. Er erreicht in vollen Zuständen Rang 11 statt 10; das ist die Korrektur einer Nebenangabe aus #1956 und bleibt weit unter den nötigen 15. **Trägt**, mit Vorbehalt V2.

**K5 insgesamt: trägt mit Korrektur (K5e, K5f).** Die C₁₂-Kette braucht weder die 55 noch die Nichtexistenz von E₁₁ noch Lemma S mit k = 11. Die Richtigkeit der Fallbeweise selbst habe ich nicht geprüft, nur ihre Eingänge und Programme.

### Nachlauf der Programme

**Nachgerechnet.** [run.sh](opus-gegenlesung-m12-ohne-e11/run.sh) kopiert jeden fremden Ordner in einen Schattenbaum unter `mktemp`, übersetzt dort (g++ 13, `-O3`), lässt laufen und vergleicht mit den abgelegten Ausgaben. Das Repo wird nicht beschrieben. Gesamtprotokoll: [nachlauf.txt](opus-gegenlesung-m12-ohne-e11/nachlauf.txt). Vier Kerne.

| Teil von run.sh | Knoten | Programme (Ordner) | Ergebnis | Zeit |
|---|---|---|---|---|
| `eigen` | K2, K3, K4c | profil12.py, scan.py | eigene Ausgaben abgelegt | 1 s |
| `a12` | K4c | `codex-astra-a11-a12-f2/test.py`; `opus-moonshot-a13-f2/rahmen.py 16` und `16 --full` | test.py zeichengleich; Rahmentest (keine abgelegte Ausgabe für S = 16, hier abgelegt): Kapazität ≤ 11 < 12, 13 | 81 s |
| `c12a` | K5a, K5b, Nr. 3, Nr. 4 | Astra e11-c12 `test.py`; Hebel-Prüfer; `codex-astra-c12-rest3` search, lift; `chatgpt-c12-singulaere-projektion` search, search4orb full, beweglich-exakt.py; `opus-c12-j1-lauf` j1 voll, nur 18/19 | 9 von 9 zeichengleich | 92 s |
| `c12b` | Nr. 1, 5–8, Lemma B, K5c | restfaelle, l0-reste, nr1-luecke, nr1-drei-rahmen, nr1-rest (SHA256SUMS samt vier `.out`), nr2-grad2, Helium nr7-nr8 (2), Opus nr7-a1 (7), nr7-iia3, lemma-b, Helium c12-reste, Opus moonshot-c12 `lokal.py` | 19 von 19 zeichengleich | 168 s |
| `c12c` | Nr. 2 | gemeinsamer-lift projection + lift; atomreste trio, zwei, grad2.py; `tl_fast` alle 126 Seeds + check-coverage; `tl.cpp i 6` (6 Shards); 55 Einzelläufe `tl_fast N` | 7 von 7 gleich (Einzelheiten unten) | 255 s |
| `c12d` | Nr. 2 | `opus-nachbau-c12-lifts/run.sh --full` mit `compare.py` | „comparison OK“; Fall 2: 126 Seeds, 0 Treffer, höchstens 19 verträgliche Produkte und Rang 11 in vollen Zuständen | 1066 s |

**Hergeleitet (Atomreste).** Die Seed-Zeilen von `tl`/`tl_fast` zählen innerhalb eines Prozesses weiter (`completed`, `best slots`, `best exact lift rank`). Die abgelegten `shards/` sind abgebrochene Läufe der langsameren Fassung `tl.cpp` mit `i 6`. Die übrigen 55 Seeds liegen als Einzelläufe von `tl_fast.cpp` in `finish/`. *Nachgerechnet:*
- Neue Läufe `tl i 6` haben die abgelegten Shards als Anfangsstück, Zeile für Zeile. Sie laufen hier über alle 126 Seeds durch und erreichen höchstens 19 Kandidaten und Ausgaberang 10, ohne `FULL RANK`.
- Die 55 Einzelläufe sind zeichengleich mit `finish/`.
- Ein vollständiger neuer `tl_fast`-Lauf über alle 126 Seeds besteht `check-coverage.py`: „126/126 Seeds; maximale Kandidatenzahl 19; maximaler geprüfter Ausgaberang 10“. Kein `FULL RANK`.

Mein erster Vergleich der Spalten von `seed-index.txt` war wegen dieser Zählweise falsch angelegt; Helium hat die `shards/`-Abweichung schon notiert ([antigravity-gegenlesung-c12-lift-atome.md](antigravity-gegenlesung-c12-lift-atome.md), A2b).

### Vorbehalte

- **V1 (hergeleitet): Methodischer Zwilling.** Der Teilfall (11,21), u = 1, (d_Ω, q_Ω) = (1,1), ℓ₀ = 1, ℒ ⊂ HP₂ in Hebel §3 schließt mit demselben Beweismuster wie E₁₁ (11,21) in `chatgpt-e11-f2-letzter-datensatz.md` §§3–5. Ebenso schließt Helium-Reste §4.1 mit Astras E₁₁-u2-Lücke §5. Eine **logische** Abhängigkeit von E₁₁ oder der 55 besteht nicht. Die Richtigkeit hängt aber teilweise am selben Argument: Hätte E₁₁ §§3–5 einen Fehler, wäre dieser Teilfall von C₁₂ erneut zu prüfen. In den Gegenlesungen, die ich gefunden habe, ist die übertragene Kette selbst (Wedge, drei binäre Rechtsformen, ⟨2,2,3⟩-Projektion) für C₁₂ nicht eigens geprüft:
  - Opus #1860 (`opus-c12-eingaenge.md`, E2) prüft die formalen Budgets bei (11,21) und „kein Annullator in HP₂“, also die Eingänge der Übertragung.
  - Fable #1855 (`gegenlesung-c12-nr2-nr7.md`) übernimmt diese Budgets und behandelt den Gegenfall Nr. 8 (f ∉ HP₂).
  - Opus #1942 prüft nur die Abhängigkeit.

  Gesucht habe ich mit grep nach „Hebel §3“, „E₁₁ §§3–5“, „letzter-datensatz“, „ℒ ⊂ HP₂“ und „ℓ₀ = 1“ in allen Dateien, die den Hebel zitieren. Die Liste kann trotzdem unvollständig sein. Bei Helium §4.1 dürfte der Zweig ohnehin von der Suche zu Nr. 4 erfasst sein (vermutet).
- **V2 (übernommen, nachgerechnet): Projektionsschritt.** `projection.cpp` (gemeinsamer Lift) und `trio.cpp` (Atomreste) mit Astras Orbitgeneratoren sind gelesen und nachgelaufen, aber nicht unabhängig nachgebaut. Das sagt auch die Lesenotiz zu #1956. Ich habe sie nur nachlaufen lassen.
- **V3 (hergeleitet): Prosa.** In Lean liegen bei m = 12 nur die Profilliste (K2), die Rahmenbrücke (K3, ohne Wrapper bei 12) und die Rangwerte 59 und 45. AS §§2–6, die ganze C₁₂-Kette und FB Satz 1′ sind Prosa mit Programmen.
- **V4 (hergeleitet, Nebenbefund).** Die vier `.out`-Dateien von `chatgpt-c12-nr1-rest` stehen nicht im Repo, weil `.gitignore` Z. 19 `*.out` ausschließt. Die Lesenotiz (Z. 850) sagt dagegen, sie lägen seit #1846 im Repo. Die Hashes in `SHA256SUMS` erlauben trotzdem den Vergleich; meine Neuläufe stimmen mit allen vier überein.

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet:** Die Lage §3 kann R₂(12) = 60 von E₁₁ lösen. Das schwächste Glied bei 12 wären dann die Prosa der C₁₂-Kette und die Eingänge in AS §2. Bei 11 bleibt E₁₁ (11,21) bestehen. Die Pfeile 11 → 12 in Lage Z. 128–129 gelten nur noch für FBs Weg.
2. **Vermutet:** In Lean lässt sich „60 ≤ R(⟨3,2,12⟩), falls A₁₂ und C₁₂ fallen“ ohne jede E₁₁-Voraussetzung formulieren. Die Bausteine `twelve_rank_ge_59` und `twelve_omega_rval` wären wörtliche Abschriften der Fassungen bei 10 und 11. Anders als `eleven_rank_of_rest` hätte der Satz keinen Ausgang `NoProfile11`.
3. **Vermutet:** Eine gezielte Gegenlesung des Absatzes „L = 21, u = 1, ℓ₀ = 1“ in Hebel §3 (Übertragung von E₁₁ §§3–5, V1) würde den letzten methodischen Berührungspunkt mit E₁₁ klären. Umgekehrt dürfte ein Lean-Beweis für E₁₁ (11,21) mit u = 1 sich auf diesen C₁₂-Teilfall übertragen lassen.

## Anhang

### Ordner [opus-gegenlesung-m12-ohne-e11/](opus-gegenlesung-m12-ohne-e11/)

- `run.sh`: Nachlauf in sechs Teilen (`eigen`, `a12`, `c12a`, `c12b`, `c12c`, `c12d`). Jeder Teil ist ein Rechenblock unter 30 Minuten.
- `profil12.py`, `profil12.txt`: Profilliste, Rahmenzahlen bei 12, Astras Farbrangzahlen (Python 3, Standardbibliothek).
- `scan.py`, `scan.txt`: Volltextsuche nach Rang-Eingängen über die Dateien des Baums.
- `rahmen16.txt`, `rahmen16-full.txt`: Ausgaben von `opus-moonshot-a13-f2/rahmen.py 16` (ohne und mit `--full`).
- `nachlauf.txt`: Protokoll aller Vergleiche.

### Rechenblöcke und Verbrauch

**Nachgerechnet (Wanduhr).** Sieben Rechenblöcke, jeder unter 30 Minuten:
1. Erste Läufe von profil12.py und scan.py, unter 1 s.
2. `eigen` und `a12`, 83 s.
3. `c12a`, 92 s.
4. `c12b`, 168 s.
5. `c12c` mit zwei Wiederholungen nach Korrektur des Shard-Vergleichs, Wanduhr zusammen etwa 15 min.
6. `c12d`, 17 min 46 s. Gelaufen ist eine Kopie von `run.sh`, die nur `HERE` fest setzt, damit ich `run.sh` währenddessen bearbeiten konnte.
7. Schlusslauf `eigen` und `c12c` mit der endgültigen `run.sh`, 4 min 17 s.

Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Build. Die Werkzeugkette fehlt in der Sitzung; die Actions-Ergebnisse habe ich über die REST-Schnittstelle gelesen.

**Hergeleitet.** [versuche/](../../versuche/) gelesen (Liste; `V-A11-A12-farbrang`, `V-BA-beweisarchitektur`, `V-C12-neuer-ansatz-global` §2, `V-E11-C12-pfadraeume`, `V-RB-LEAN-rahmenbruecke` ganz). Einen neuen Ansatz habe ich nicht begonnen. Ein gescheiterter Ansatz ist nicht abzulegen. `V-C12-neuer-ansatz-global` §2 („Einsetzen mit 55 allein“ gibt keinen Widerspruch) bestätigt nebenbei: Die 55 wäre für C₁₂ auch kein Hebel.

### Gelesen

`CLAUDE.md`; `PROTOKOLL.md` (§§1–2, 4–11); `STATUS.md` (Anfang); `LOG.md` (Teile 934–938); der Auftrag; `erkundung/lage-n2m.md`; FB ganz; AS ganz samt `run.log`; RB-Bericht ganz; `RBBridge.lean`, `RBCount.lean` (Satzliste, `count_le`), `RBFrame.lean` (`binary_rest_profile_omega`); FR (`restProfiles`, `rest_arith`, `binary_rest_profile`, `…_twelve`, `binary_nine_rank_zmod_two`); `paket-kubik/BinaryKubik.lean` (`binary_slope`); `paket-k5-k7/K5Restrict.lean` (`five_mul_le_rank`); `erkundung/char2-allgemein/opus-gegenlesung-typ-3000-4001.md` (Teil 1 und 2); FA (Satz I, H5); `a10-a12/begleitchat-lesenotiz.md` (Abschnitte zu A₁₁/A₁₂, C₁₂, #1699); `moonshots/3213-fanokern/begleitchat-lesenotiz.md` (#1942, #1956); #1942 ganz (§§1–8 genau); `codex-astra-e11-c12-f2.md` §§1–3; `chatgpt-c12-f2-e11-hebel.md` §§1–5; `opus-c12-eingaenge.md` Teil 1 (Tabelle, A, R3); `gegenlesung-c12-nr2-nr7.md` (Ergebnis, Eingangsliste); `chatgpt-e11-f2-letzter-datensatz.md` (Gliederung, §6); `antigravity-c12-reste.md` (Tabelle, §§1–2); `opus-moonshot-c12.md` (Tabelle, §§1–2); `chatgpt-c12-singulaere-projektion.md` §§1–2; `opus-c12-j1-lauf.md` (Ergebnis, §§1–2); `fable-c12-neuer-ansatz.md` (B4, B5); `chatgpt-c12-gemeinsamer-lift.md` §2; `chatgpt-c12-atomreste.md` §§1–2 und `check-coverage.py`; `chatgpt-c12-nr1-rest.md` Z. 60–64; `opus-c12-nr7-a1.md` (Stellen); `opus-nachbau-c12-lifts.md` (Kopf, Läufe); `antigravity-gegenlesung-c12-lift-atome.md` (A2b); `chatgpt-a-familie-9-11.md` (Gliederung, §7); `README.md` (Tabellen); `ergebnisse/einzelheiten-lean.md` Z. 30–41; die `run.sh` aller nachgelaufenen Ordner; `.github/workflows/erkundung-n2n.yml` (Pfade). Dazu die Trefferzeilen des Scans in allen Dateien seiner Liste.

### Offenlegung

Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Ich bin als Gegenleser tätig, nicht als Prüfer nach Abschnitt 5; `STATUS.md` und `LOG.md` habe ich deshalb gelesen. Den Status setze ich nicht.
