Außerhalb der Stufen, ungeprüft, kein Status.

# B89 – Binärer 89er und universelle obere Familienschranke ohne Ausnahme

**Gerechnet (Programm), 12.12.2026 – Treffer.** Ein explizites bilineares Verfahren für ⟨3,2,18⟩ mit 89 Produkten über F₂ liegt vor. Der unabhängige Prüfer des wieder eingelesenen JSON bestätigt alle 216 Matrixeinheitenpaare und alle 11.664 Brent-Gleichungen. Daraus folgt zusammen mit den vorhandenen Sätzen die obere Schranke

**R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ für jeden Körper K und jedes m ≥ 3**, ohne Ausnahme.

Kein Lean-Neubau, keine Übernahme nach Abschnitt 5, kein Statuswechsel, kein Push oder PR. Die neue Schranke ist eine Prosa-Folgerung; der 89er ist ein explizites Rechenzertifikat, kein neuer Lean-Satz. Der exakte Rang bei m=18 wird nicht behauptet.

## 1. Lesestand

Repo Justus42/matmul-rank-n2m, main bei `cfcbe1f19f8d9c4f32d0fc86038f6194c5619161` (Merge von PR #1026), ausschließlich lesend.

- [PR #1026](https://github.com/Justus42/matmul-rank-n2m/pull/1026), insbesondere `claude/fable-e4.md`, Nachtrag 18 in `begleitchat-lesenotiz-fable-dichte-bloecke.md` und der F27-Zertifikatsauftrag (alle unter `erkundung/steigung-fuenf/pappus/`). F27 hat nach Begleitchat-Rechnung x=0, aber in #1026 noch kein Brent-Zertifikat. Kein F27-Ergebnis als Eingabe für B89 benutzt.
- Unter demselben Pappus-Pfad: `codex-pappus-m1.md`, `chatgpt-fano-f1.md`, `claude/fable-dichte.md` (§§1,2,5), `claude/fable-pappus-mechanismus.md` (§§1,2), `chatgpt-pappus-m7.md` (Ergänzung), `chatgpt-pappus-m6.md`, `chatgpt-pappus-g1.md` (Keimaufzählung).
- Binäre Ausgangszertifikate `3x2x16-r79-gf2.json` (Blob 3dbe585a80a448dc1689a49288b8f0ce3579bd9a), `3x2x17-r84-gf2.json` (Blob 1075ceb53fb9e0a44996af197b245a54d2d3e85a). Beide lokal als kompakte Bitvektoren übernommen und erneut geprüft.
- Lean-Bericht `erkundung/steigung-150-31/lean/paket-pappus/bericht-pappus-rang-13.md` und `PappusFloor13.lean`, im vorherigen Strategielauf gelesen bei `ba0038d54d90ba070da2875aad9db7e86b252129`: `rank13_of_third`, `upper_bound_floor13`. Vorhandene Sätze `rank16`, `rank17_upper`, `rank_add_columns`, `hopcroft_kerr`; endgültigen Aussagen-Abgleich/Registry-Lauf wie geplant separat durchführen.

## 2. Bau des 89ers

**Gerechnet (Programm).** Der entscheidende Weg ist nicht die Mutation einer F27-Geometrie und auch nicht eine Kompression des fertigen 79ers. Er ist eine asymmetrische Fano-Kopplung (9+10 Terme) über eine einzelne Eckzeile, analog zu Codex M1 (9+9 mit 84 Produkten).

Die sieben Punkte von PG(2,2) werden als Nichtnull-Bitvektoren 1 bis 7 kodiert, Bit 0 ist die erste Koordinate. Ein Tripel (g,h,c) hat c=g XOR h; der linke Rahmen ist (g,h). Für Term t heißen die formalen rechten Zeilen ρ_t, σ_t, mit Eckzeilen σ_t, ρ_t, ρ_t+σ_t in den Farben 1,2,3. An jedem farbigen Punkt setzt man die Summe seiner Eckzeilen null. Die Termpositionen beider Keime bleiben getrennt, auch wenn ihre Tripel geometrisch übereinstimmen.

Keim A, 9 Terme (bekannter Fano-Keim aus M1):

```
(1,5,4) (1,6,7) (1,7,6)
(2,5,7) (2,6,4) (2,7,5)
(3,5,6) (3,6,5) (3,7,4)
```

Keim B, 10 Terme (aus der neuen lokalen Enumeration):

```
(1,4,5) (1,5,4) (1,6,7) (1,7,6)
(2,4,6) (2,5,7) (2,6,4) (2,7,5)
(3,4,7) (3,5,6)
```

Zusätzliche Zeilenrelation: Identifiziere die Farbe-2-Eckzeile des ersten Terms von A mit der Farbe-2-Eckzeile des sechsten Terms von B (beide haben h=5). Bei globaler nullbasierter Indizierung ist das ρ_0+ρ_14=0. Keine anderen Zeilen oder Terme zusätzlich identifizieren.

| Größe | A | B | Gekoppelt |
|---|---:|---:|---:|
| ℓ | 9 | 10 | 19 |
| rank N | 9 | 10 | 20 |
| m | 9 | 10 | 18 |
| dim P₁ | 6 | 7 | 13 |
| dim P₂ | 6 | 6 | 11 |
| dim P₃ | 5 | 6 | 11 |
| dim W | 17 | 19 | 35 |
| dim Q | 9 | 10 | 19 |
| dim(W+Q) | 26 | 29 | 54 |

Die Farbränge summieren sich zur Dimension von W. Q ist unabhängig modulo W. Alle rechten Termräume haben Rang 2. Der Quotient ist 18-dimensional. ε=ℓ+m−dim W=2 und σ=3m−ℓ−dim W=0.

**Ergänzung:** Die 19 Q-Vektoren und eine ausgewählte Basis aus 35 Eckelementen bilden eine Basis des 54-dimensionalen Ausgaberaums. Berechne die Dualbasis und verwende die farbweise Korrektur aus M7 (in Charakteristik 2 sind alle Minuszeichen Pluszeichen). Der Generator `glue.py` führt dies direkt aus. Es entstehen 19 Produkte vom Typ (2,2) und 70 vom Typ (1,1), insgesamt 89 = 6·18−19. Die Gültigkeit hängt nicht an einer ungeprüften allgemeinen geometrischen Behauptung: Die fertige Tensoridentität wird vollständig getestet.

## 3. Exakte Prüfung

**Gerechnet (Programm).** `glue.py` kontrolliert beim Aufbau sämtliche Dualbasis-Paarungen, anschließend die vollständige Tensoridentität per XOR-Akkumulation. `check_json.py` ist separat geschrieben, importiert weder Generator noch Such- oder Rangcode und liest das ausgelieferte JSON erneut ein. Er summiert die Tensorprodukte über den ganzen Zahlen und reduziert erst am Ende modulo 2. Alle Faktoren sind binär, nicht null, und haben die richtigen Matrixdimensionen. Seine Ausgabe:

```
sha256 897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c
{'m': 18, 'products': 89, 'pairs': 216, 'badpairs': 0,
 'brent': 11664, 'bad': 0, 'odd': 108,
 'types': '[((1, 1), 70), ((2, 2), 19)]'}
mutation: 6 fehlerhafte Paare und 6 fehlerhafte Brent-Einträge
```

Die Mutation kippt einen Eintrag von w im ersten Produkt. Sie ist nur eine Gegenprobe; die Originaldatei bleibt unverändert. Zwei getrennte Implementierungen im selben Chat sind noch keine unabhängige Prüfung nach Projektprotokoll. Begleitchat sollte die Originaldatei mit dem eigenen Prüfer nachrechnen.

## 4. Suchweg und Grenzen

**Gerechnet (Programm).** Zwei geprüfte 90er-Startverfahren (84+6 bzw. 79+11) wurden zunächst mit tensoridentitätserhaltenden Flips, Zusammenlegungen und begrenzten Aufspaltungen untersucht. Einfache Paarreduktion: 13.314.471 Flips in drei Läufen; danach erweiterte Gruppenreduktion über binäre lineare Abhängigkeiten: 2.532.653 Flips in zwei Läufen. Kein Rang unter 90. Keine erschöpfende Flip-Graph-Suche.

Der anschließende Keimweg war unmittelbar erfolgreich. `keim10.py` betrachtet einfache gefärbte Tripel mit 10 Termen, 11 farbigen Punkten, Grad mindestens 2. Farben werden nach Größe geordnet; die beiden Orbits der Dreiermengen in PG(2,2) werden durch (1,2,3) und (1,2,4) repräsentiert. Die Profile (3,3,5) und (3,4,4) werden angesetzt; kleinere Farbgrößen haben bereits weniger als 10 mögliche Punktpaare. Für die angesetzten Punktmengen werden sämtliche 10-Teilmengen zulässiger Tripel betrachtet. Ergebnis: 66 Teilmengen, 42 nach Grad- und Trägerfilter, 36 mit den gemessenen Rangbedingungen m=10, dim W=19, dim(W+Q)=29 und zweidimensionalen Termräumen. Diese 36 sind keine Isomorphieklassen und wurden nicht sämtlich vervollständigt. Bei der Verklebung mit dem bekannten Neuner war bereits der siebte Versuch ein voller Rangtreffer. Nach positiver vollständiger Brent-Prüfung wurde abgebrochen. Keine Suche nach 64,69,74 oder F27, kein vollständiger Ausschluss anderer Klassen.

## 5. Universelle Schranke ohne Ausnahme

**Hergeleitet (Prosa).** Schreibe R_K(m)=R_K(⟨3,2,m⟩).

Für K≠F₂ folgt die Aussage direkt aus `upper_bound_floor13` (⌊m/13⌋≥⌊m/16⌋). Für F₂ liegen jetzt die drei aufeinanderfolgenden oberen Schranken

```
R(16) ≤ 79 = 5·16−1
R(17) ≤ 84 = 5·17−1
R(18) ≤ 89 = 5·18−1
```

vor. Für 3≤m≤15 liefert Hopcroft–Kerr R(m)≤5m. Für m≥19 kann man per Spalten-Subadditivität und starker Induktion schreiben

```
R(m) ≤ R(16)+R(m−16)
     ≤ 79 + 5(m−16) − floor((m−16)/16)
      = 5m − floor(m/16).
```

Die Restbreite ist mindestens 3; die drei Basen 16,17,18 absorbieren die sonst problematischen Reste 1 und 2. Damit ist die Aussage für jeden Körper und jedes m≥3 hergeleitet. Alternativ kann man auch die Basen 16,17,18 zunächst für jeden Körper folgern und dieselbe Induktion ohne Fallunterscheidung ausführen. Die binären Koeffizienten übertragen das 89er-Verfahren auf jeden Körper der Charakteristik 2; außerhalb davon gibt die 13er-Schranke bei m=18 ebenfalls 89.

**Einordnung:** Das verbessert die obere asymptotische Steigung über F₂ nicht (79/16 bleibt). Es schließt genau die bisherige Ausnahme der universellen ganzzahligen Familienschranke und liefert eine obere Schranke 89 bei m=18 über jedem Körper. Claim A ergibt 88≤R_K(18)≤89, nicht R_K(18)=89. Die 89er-Schranke kann durch eine noch bessere Konstruktion weiter sinken.

Die gemeinsame untere Schranke 115R≥558m folgt ebenfalls aus den beiden vorhandenen charakteristikspezifischen Lean-Sätzen, da 1626·115−558·335=60>0. Sie ist unabhängig von B89.

## 6. Vorschlag an Codex (keine neue Forschung)

- Binäres JSON mit 89 Produkten nach dem Muster des Pakets `PappusBinary16` aufnehmen und die vollständige Tensoridentität kernelprüfen; daraus `tensorRank K 3 2 18 ≤ 89` in Char. 2. In Char. ≠2 folgt die gleiche Obergrenze aus `upper_bound_floor13`.
- Die universelle `upper_bound_floor16` nach dem Muster von `PappusFloor13.lean`: starke Induktion; Basen 3–15 (HK), 16,17,18; ab 19 `rank_add_columns`. Kein Problem der Restbreite 1 oder 2 mehr. Namen sind Vorschläge, keine bestehenden Deklarationen.
- Wenn die formelle Übernahme vor dem Einreichungsfreeze nicht möglich ist, B89 separat behandeln und nicht ungeprüft in die Registry-Hauptaussagen aufnehmen.

## 7. Bedeutung von #1026 und nächster Schritt

F27 ist für die Steigung deutlich wichtiger als B89, wenn der Schritt zum vollständigen Zertifikat trägt. #1026 belegt zunächst nur die Kernrechnung über GF(11). Fables Umleitungspunkte in allen drei Farben erklären, weshalb die frühere pauschale Klassengrenze ℓ≥7e nicht mehr als Ziel gelten sollte; eine erfolgreiche explizite Ergänzung würde die Vermutung widerlegen. B89 benutzt dagegen einen einfachen Zehnterkeim und eine Ein-Zeilen-Kopplung, keine F27-Voraussetzung.

Die laufenden drei Moonshots nicht unterbrechen. Der asymmetrische Keim ist eine zusätzliche binäre Positivkontrolle und kann später für kürzere Kopplungen verwendet werden. Keine Behauptung, dass dies einen 64er, 69er oder 74er liefert.

## 8. Reproduktion

ZIP enthält `keim10.py`, `glue.py`, `prepare.py`, `check_json.py`, `hit-kernel.json`, `keim10.json`, die kompakt kodierten alten Startverfahren, die optionalen negativen Flip-Graph-Läufe und das neue Verfahrens-JSON. Aus dem entpackten Verzeichnis:

```
python prepare.py
python keim10.py
python glue.py
python check_json.py 3x2x18-r89-gf2.json
```

Python-Standardbibliothek genügt. Optional C++17 für die negative Vorphase (`search.cpp`, `search2.cpp`). Die neuen Zertifikatsdaten und der Generator sind unabhängig von der negativen Vorphase.
