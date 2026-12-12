Außerhalb der Stufen, ungeprüft, kein Status.

# T-3 — Vollständige Atomprofil- und Paarungsaufzählung bis (e, ℓ) = (4, 26)

## 0. Ergebnis

**gerechnet (Programm)** — Nulltreffer. Unter den Koordinaten-, Bilanz- und Paarungsbedingungen von 𝔎 aus `claude/fable-umleitung.md` §2, erweitert um doppelte Umleitungen und Umleitungen außerhalb von Z_v, gibt es kein paarbares Vier-Atom-System mit Kostensumme ≤ 26. Die endgültige Suche benutzt weder eine Symmetriereduktion noch Fables Spannregel als Ausschlussannahme. Sie umfasst auch Selbstpaarungen, wiederholte Atomtypen sowie Ketten und Dreiecke aus gemeinsam gewichteten umgeleiteten Termen.

**gerechnet (Programm)** — Es gibt 108 lokal ausgeglichene Kosten-5-Profile auf dem beschrifteten Netz (27 ohne Doppelumleitung, 54 mit zwei und 27 mit vier Doppelumleitungen). Keines überlebt die notwendige Partnergeradenbedingung. Dieser Ausschluss hängt nicht von der Zahl der anderen Atome ab. Im hier betrachteten paarbaren Modell kommen Kosten 5 somit nicht vor. Auch sämtliche 288 lokalen Kosten-3- und Kosten-4-Profile scheitern an derselben Bedingung.

**gerechnet (Programm)** — Nach dem Einzelfilter repräsentiert die Suche 387.026.874 ungeordnete Vierer-Multimengen mit Wiederholung und Kostensumme ≤ 26; 1.339.506 davon erfüllen den Paritätsfilter und wurden dem Paarungsalgorithmus zugeführt. Null erreichen drei paarbare Geradenklassen. Daher gab es keinen Zielkern, an dem rank N, dim W, dim U und x zu rechnen waren. Als separate Positivkontrolle wurde F27 aus den Atomprofilen und den gefundenen Paarungen rekonstruiert und direkt über GF(11) gerechnet: (D, rank N, m, dim W, dim U, x) = (33, 29, 25, 48, 75, 0). Kein neuer Tensoralgorithmus, kein Zertifikat.

## 1. Lesestand

**übernommen** — Nur lesender Zugriff auf [PR #1033](https://github.com/Justus42/matmul-rank-n2m/pull/1033), Merge bestätigt. Fixierter Merge-Commit [`d0303f6360f88ac9110a2db7ac719fe8b460716c`](https://github.com/Justus42/matmul-rank-n2m/commit/d0303f6360f88ac9110a2db7ac719fe8b460716c). Unter `erkundung/steigung-fuenf/pappus/` gelesen:

- `claude/fable-umleitung.md` (Blob `b4032a0e481db68cfcc030f49516250d1e825ee6`), insbesondere §§1–7.
- `begleitchat-f40-f108-bau.py`, `begleitchat-f27-bau.py` (Netz, Spalten- und JSON-Konventionen).
- `claude/fable-e4.md` §§1, 5 und `chatgpt-f27-zertifikat.md` §2 (F27 und formaler Fächerquotient).

**übernommen** — Unabhängige Gewichtsspalten auf jeder geometrischen Netzgeraden; W_τ und W_{τ,c} sind Koordinatenräume bezüglich derselben Atombasis; Zusatzpunkte haben Rang 1 und liegen auf zwei Netzgeraden. Die vorgegebene individuelle Bilanz wird als Suchbedingung verwendet. Keine Aussage über die Notwendigkeit dieser Modellannahmen in der größeren Klasse 𝔐.

## 2. Vollständige Profilaufzählung

**gerechnet (Programm)** — Geraden ℓ_ik = (A_i,B_{1+(k−i mod 3)},C_k), i,k = 1,2,3. Ein beschriftetes Profil besteht aus neun Masken M_τ ∈ {0,…,7}. Null bedeutet: Atom fehlt auf der Gerade. Sonst bezeichnen die Bits 1,2,4 die beibehaltenen Netzpunkte der Farben A,B,C. 7 = rein, 3/5/6 = einfache Umleitung, 1/2/4 = doppelte Umleitung. Eine dreifache Umleitung wurde nicht zugelassen: Auf jeder Gerade liegen genau zwei unterschiedliche Zusatzschnittpunkte des Netzes; dreimalige Ersetzung würde einen geometrischen Punkt im Term wiederholen. Die Geometrie wurde über GF(11) nachgerechnet (`control.py`).

**gerechnet (Programm)** — Für jeden der neun Netzpunkte werden genau fünf Zustände durchlaufen: keine beibehaltene Inzidenz, jede der drei Zweierauswahlen oder alle drei. Es sind exakt 5^9 = 1.953.125 Kombinationen; keine Stichprobe. Daraus ergeben sich die neun Masken eindeutig. Z_v umfasst Punkte mit null beibehaltenen Inzidenzen; Cov_v umfasst Punkte mit drei. B1 je Atom ist damit die Zustandsbedingung. Kosten k = Anzahl der Nichtnullmasken. red_v zählt einzelne ersetzte Farbinzidenzen, eine doppelte Umleitung also zweimal. Gefiltert wird k = |Cov_v| + 3, äquivalent zu 2k = 15 − 2|Z_v| + red_v. Für die Zählung wird ausdrücklich nicht verlangt, dass eine umgeleitete Inzidenz an Z_v liegt.

**gerechnet (Programm)** — Vollständige Zahlen (beschriftete Typen, nicht Bahnen):

| Kosten | B1 + Bilanz | zusätzlich Spannregel | s_v = 0 über GF(11) | notwendiger Partnergeradenfilter |
|---:|---:|---:|---:|---:|
| 3 | 126 | 0 | 126 | 0 |
| 4 | 162 | 0 | 162 | 0 |
| 5 | 108 | 108 | 108 | 0 |
| 6 | 144 | 144 | 144 | 72 |
| 7 | 432 | 432 | 432 | 432 |
| 8 | 1.728 | 1.728 | 1.728 | 1.728 |
| 9 | 5.304 | 5.304 | 4.800 | 5.304 |
| Summe | 8.004 | 7.716 | 7.500 | 7.536 |

Die Zusatzspalte s_v wird durch Rang der auf Cov_v eingeschränkten skalaren Spannungsmatrix berechnet; ihr Gesamtrang beträgt 6. Sie dient nur der Diagnose, nicht dem Ausschluss in der Vierersuche. Die Kosten-9-Profile können nach dem Partnergeradenfilter bei vier Atomen und Kosten ≤ 26 ohnehin nicht mehr vorkommen. 1.296 Kosten-8-Profile und 5.229 Kosten-9-Profile enthalten mindestens eine Umleitung außerhalb von Z_v. Kein Profil der Kosten ≤ 7 enthält eine solche Umleitung.

**gerechnet (Programm)** — Die vollständige Liste ist `atomtypen.csv` im ZIP (8.004 Datenzeilen, eine Zeile pro beschriftetem Typ; keine verkürzte Repräsentantenliste). Die Spalten `id`, `cost`, `Z`, `Cov`, `red`, `double`, `span`, `local_possible`, `outside_Z_redirects`, `scalar_s_GF11`, `l11` bis `l33` spezifizieren jeden Typ, einschließlich aller ausgeschlossenen Typen. `types_summary.txt` enthält zusätzlich die vollständige Kreuztabelle nach Kosten, red, Zahl doppelter Umleitungen und Filtern. `types_filtered.json` enthält die Zuordnung der Suchindizes zu den CSV-IDs.

## 3. Paarungsmodell und Einzelfilter

**hergeleitet (Prosa, Erläuterung der Rechenreduktion)** — Drei disjunkte Geraden bilden jeweils eine Klasse (i+k mod 3 konstant). Jede Umleitung benötigt eine zweite Gerade derselben Klasse. Ein Rang-1-Zusatzpunkt hat auf seinen zwei Geraden projektiv dasselbe Gewicht. Wegen der Unabhängigkeit der Spalten kann je Gerade höchstens ein Term diesen Zusatzpunkt derselben Farbe benutzen. Zwei Umleitungen eines Terms müssen zu zwei unterschiedlichen Geraden führen; sonst wären ihre geometrischen Ersatzpunkte gleich.

Die Zuordnung der Termplätze zu Atomen auf einer Gerade ist nicht die zusätzliche Annahme, dass alle Gewichtsspalten Einheitsvektoren wären. Für eine unabhängige Spaltenbasis und koordinatenartige W_{τ,c} kann man einen nichtverschwindenden Determinantenmonom-Pivot pro Spalte wählen. Ein Pivotatom der Spalte muss auf allen von ihr beibehaltenen Netzpunkten vorhanden sein. Für jede Farbe stimmen die Anzahl der beibehaltenen Spalten und die Dimension des zugehörigen Koordinatenraums überein. Daher hat die gewählte Pivotzuordnung exakt dieselbe Retentionsmaske. Bei einer gemeinsamen Gewichtslinie mehrerer umgeleiteter Terme muss jedes ihrer Pivotatome auf allen beteiligten Geraden vorhanden sein, jeweils mindestens an den durch den betreffenden Term beibehaltenen Punkten. Diese notwendige Bedingung lässt beliebige weitere Gewichtskoordinaten und Koeffizienten zu; es wird nicht nur auf Gewichte e_i+e_j eingeschränkt.

**gerechnet (Programm)** — Einzelfilter: Ist a die Zahl aktiver Geraden eines Atoms in einer Klasse und r die Zahl ersetzter Farben seines Platzes auf einer aktiven Gerade dieser Klasse, so muss r ≤ a−1 gelten. `prep_filtered.py` prüft dies für jede aktive Gerade jedes Profils. Bei Kosten 5 ist die Verteilung:

| red_v | doppelt umgeleitete Plätze | lokal ausgeglichen | überlebt Einzelfilter |
|---:|---:|---:|---:|
| 5 | 0 | 27 | 0 |
| 7 | 2 | 54 | 0 |
| 9 | 4 | 27 | 0 |

Die Kosten-6-Profile mit doppelter Umleitung (54 mit red=7, 18 mit red=9) fallen ebenfalls vollständig aus. Die verbleibenden 72 sind 18 Profile mit red=3 und 54 mit red=5. Einzelfilter heißt nicht, dass die verbleibenden Typen tatsächlich realisierbar sind.

## 4. Vollständige Vierersuche

**gerechnet (Programm)** — Die endgültige Rechnung sortiert alle verbleibenden Profile nach Kosten und Maskentupel; sie durchsucht Multimengen i ≤ j ≤ k ≤ l, einschließlich identischer Profile. Die Atomnamen sind beliebig, das Netz bleibt vollständig beschriftet. Keine Bahnenreduktion. Die einzig möglichen Kostentupel sind (6,6,6,6), (6,6,6,7), (6,6,6,8), (6,6,7,7). Für jede Klasse und Farbe muss die Anzahl der umgeleiteten Plätze gerade sein. Der XOR-Index überspringt genau die Verletzungen dieses Paritätsfilters.

**gerechnet (Programm)** — `search.cpp` behandelt in jeder Klasse die noch zu paarenden Plätze als Exact-Cover-Problem. Eine zusammenhängende Komponente gleicher Gewichtslinie enthält entweder zwei Plätze auf zwei Geraden (eine Kante), drei Plätze auf drei Geraden (ein Pfad mit doppelter Umleitung in der Mitte), oder drei Plätze auf drei Geraden (ein Dreieck mit drei doppelten Umleitungen). Ein Pfad oder Dreieck darf an einem Platz keine Farbe wiederholen. Jeder seiner Pivotatome muss in der auf jeder beteiligten Gerade zulässigen Gewichtskoordinatenmenge liegen. Selbstpaare sind zugelassen, und die Kanten können verschiedene Farben tragen. Pro geometrischem Schnitt und Farbe ist höchstens eine Kante zulässig. Tiefensuche deckt alle Plätze genau einmal; kein Greedy-Abbruch. Ein Cache speichert nur das Ergebnis der lokalen Entscheidung, invariant unter Umbenennung der vier Atome.

**gerechnet (Programm)** — Zahlen aus dem endgültigen Lauf; die Spalte „vor Parität“ wurde mit Multimengenkoeffizienten aus den Typenzahlen berechnet (nicht als Zahl physisch einzeln getesteter Tupel ausgeben):

| Kosten | vor Parität | nach Parität | Klasse 1 | Klassen 1–2 | alle drei Klassen |
|---:|---:|---:|---:|---:|---:|
| 24 | 1.215.450 | 25.362 | 180 | 0 | 0 |
| 25 | 28.003.968 | 0 | 0 | 0 | 0 |
| 26 | 357.807.456 | 1.314.144 | 9.558 | 54 | 0 |
| Summe | 387.026.874 | 1.339.506 | 9.738 | 54 | 0 |

Unveränderte Programmausgabe (`search-log.txt`):

```text
total 24 parity 25362 stages 180 0 0
total 25 parity 0 stages 0 0 0
total 26 parity 1314144 stages 9558 54 0
tested 1339506 passed 0 cache 257139
```

**hergeleitet (Prosa)** — Der Pairing-Algorithmus testet notwendige Bedingungen; er braucht für ein Nullresultat nicht die hinreichende Realisierbarkeit der Gewichte sicherzustellen. Insbesondere wäre eine weitere Prüfung der linearen Unabhängigkeit und der tatsächlichen Ränge erst bei einem Treffer erforderlich. Null Paarungstreffer, daher null GF(11)-Zielkernprüfungen. Kein fiktiver Rangwert für (4,26).

## 5. Direkte GF(11)-Positivkontrolle F27

**gerechnet (Programm)** — `control.py` rekonstruiert die F27-Atomprofile (Dreieck {A2,B1,C3}, drei Punktatome {A1},{B3},{C1}), ruft denselben Paarungsalgorithmus für diese vier Typen auf und baut dessen drei gefundenen Paare auf der vorgegebenen Geometrie. Kontrolle aller neun Linien und aller neun Zusatzschnittpunkte: jede Zusatzschnittstelle liegt auf genau den beiden erwarteten Netzgeraden. Alle Termtripel haben drei verschiedene geometrische Punkte. Die F27-Kontrolle liegt bewusst außerhalb der Zielgrenze; sie dient nicht als neuer Suchtreffer.

**gerechnet (Programm)** — Direkter Fächerquotient wie in `chatgpt-f27-zertifikat.md` §2: Für jede Termspalte werden die Nichtnullskalare g,h mit g+h=c über GF(11) gesucht; formaler Raum F=K^{2ℓ} mit Koordinaten (ρ_t,s_t). Die gewichteten Eckrelationen s_t, −ρ_t, ρ_t−s_t pro Farbe und Punkt erzeugen N. Die Ränge von W und U werden als Rangzuwächse über K³⊗N berechnet, mit W aus den drei Eckgeneratorfamilien und U=W+⟨g_t⊗ρ_t⟩. Modulare Elimination mit Ganzzahlen; keine komprimierte Schlupfformel für x. B1 wird an jedem farbigen Punkt direkt mit den Gewichten und Normalen geprüft.

| Größe | Wert |
|---|---:|
| ℓ | 27 |
| D | 33 |
| rank N | 29 |
| m | 25 |
| dim P_A, dim P_B, dim P_C | 16, 16, 16 |
| dim W | 48 |
| dim U | 75 |
| x = 4ℓ − D − dim U | 0 |

**gerechnet (Programm)** — Positivkontrolle erfolgreich. `control-log.txt` enthält die gefundenen Gruppen und die Rangwerte. Kein Ausbau zum Tensorverfahren; keine Brent-Prüfung.

## 6. Reproduktion und Abgrenzung

**gerechnet (Programm)** — Entpacken, in das ZIP-Verzeichnis wechseln, Python 3.10+ und C++17-Compiler verwenden:

```sh
python3 prep.py > enum-log.txt
python3 prep_filtered.py > types_summary.txt
g++ -std=c++17 -O3 search.cpp -o search
./search < types_filtered.txt > search-log.txt 2>&1
python3 control.py > control-log.txt
```

Die Programme benötigen keine externen Python-Pakete. Die vollständige Typenliste sowie Eingabedateien, Skripte und Originalausgaben sind im ZIP enthalten. `control.py` erzeugt zusätzlich bei der Reproduktion `control-f27.json` im Kernformat; diese Datei ist nur die F27-Kontrolle, kein Zielkern. Das ZIP enthält keinen neuen Zielkern und kein Tensorzertifikat.

**offen** — Die Rechnung betrifft ausschließlich die ausdrücklich spezifizierte ausgeglichene Koordinatenklasse: unabhängige Spalten auf jeder Netzgeraden, Zusatzpunkte vom Rang 1, zwei nichtkonkurrente Partnergeraden je Gerade, koordinatenartige Inzidenzräume, atomweise B1 und Bilanz. Kein Schluss auf unausgeglichene Atommodelle, Zusatzpunkte höheren Rangs, nichtkoordinatenartige Geradenräume oder ganz 𝔐. Die Notwendigkeit der atomweisen Bilanz für allgemeine 𝔎-Blockbedingungen wird hier nicht erneut hergeleitet; sie ist Eingabe des Tests T-3. Kein Statuswechsel. Kein Lean, keine Zertifikate, kein Push, kein PR, keine Repo-Änderung.
