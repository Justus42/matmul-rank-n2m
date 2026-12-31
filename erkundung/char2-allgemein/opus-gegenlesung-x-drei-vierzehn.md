Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Teil XIV (S14, S14a, S14b, J14)

- Auftrag: `erkundung/char2-allgemein/auftrag-opus-gegenlesung-x-drei-vierzehn.md`, Auftragsnummer `opus-gegenlesung-x-drei-vierzehn`.
- Gegenstand: `erkundung/char2-allgemein/chatgpt-f2-x-drei-vierzehn.md` und der Prüferordner `chatgpt-f2-x-drei-vierzehn/`.
- Vorberichte, deren Präzisierungen ich übernehme: `antigravity-gegenlesung-x-drei-acht-bis-zehn.md`, `antigravity-gegenlesung-x-drei-elf-bis-dreizehn.md`.
- Lesestand: `main` bei `ec99282`.
- Kennzeichnung: [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet.
- Offenlegung nach Regel 12 von `CLAUDE.md`: Mir wurden keine Prüfurteile aus dem Projektgedächtnis eingeblendet. Ich kenne die beiden Vorberichte, weil der Auftrag sie nennt.

---

## Teil 1: Urteil

### Übersicht

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | S14: η, η(μ) = 0, Surjektivität auf R_c, (S14.2) mit gemeinsamem S | trägt mit Präzisierung |
| (b) | (S14.3) und Einpunkt-Sperre S14a am gemeinsamen Punkt Q | trägt |
| (c) | §2: strukturelle Daten der 64 Zeilen mit gleicher Nullfarbe | trägt (eine kosmetische Präzisierung) |
| (d) | §3: S14b für Form 231, unsichtbare Bits, zwei überlebende Muster | trägt mit Präzisierung |
| (e) | §4: J14, Lift, 51 Bahnen und 4096 Tripel, `patch14.diff` | trägt mit Präzisierung |
| (f) | Prüferordner: `run.sh`, Referenzen, Gegenproben | trägt |

Kein Punkt erhält „trägt nicht“. Ich habe keine Lücke gefunden, an der ein Zeuge durchrutschen könnte. Neben den Programmen des Berichts habe ich drei eigene Gegenrechnungen gemacht: S14/S14a/S14b mit eigenem Code, die Bahnzerlegung mit selbst gebauter Gruppe und J14 ohne jede Symmetriereduktion.

---

### (a) S14: skalare Projektion und Rangbedingung (S14.2): trägt mit Präzisierung

- [H] **Projektion.** In R13 gilt U = (A⊗J) ⊕ (L₀⊗⟨e⟩). Damit ist M_P = J für P ∉ L₀, also η(H_{cP}) = 0 dort, und ε_{cP} = 0 außerhalb L₀ ist richtig. Für P ∈ L₀ ist η: H_{cP} → F₂ genau dann auf ⟨μ_{cP}⟩ abgestiegen, wenn η(μ_{cP}) = 0. Dann ist (A/⟨P⟩)⊗(H/⟨μ⟩) → A/⟨P⟩, s⊗h ↦ η(h)·s, linear und genau dann surjektiv, wenn η(H_{cP}) ≠ 0, also wenn P ∈ E_c. Der Mutant „η(μ) ≠ 0 ist nicht wohldefiniert“ in `controls14.py` trifft genau diesen Punkt.
- [Ü] **Surjektivität auf R_c mit unsichtbaren Bits.** Der Satz, dass T_c → ⊕_P D_{cP} ⊕ F₂^{j_c} surjektiv ist und das Bild von E_17 dort höchstens Kodimension σ_c hat, ist N12 zusammen mit K13.1. Beide sind in der Vorgegenlesung (Punkte (c) und (g)) als tragend bewertet. Mit der surjektiven η-Projektion folgt die Kodimension ≤ σ_c auch in R_c. Das ist [H] und lückenlos.
- [H] **Inaktive Spalten.** Ein Inaktiver (p, q, v) mit η(v) = 1 hat v ∉ J. Er braucht deshalb p, q, p+q ∈ L₀ mit v ∈ H_{0p} ∩ H_{1q} ∩ H_{2,p+q}. Daraus folgt (S14.1) direkt. In Farbe c liefert er am eigenen Punkt den Vektor s ⊗ v mit s ∈ L₀ ∖ ⟨P⟩. Nach η wird daraus der Erzeuger von L₀/⟨P⟩, der eindimensional ist. Die Orientierung (q,p,q) spielt deshalb keine Rolle. In meiner eigenen Rechnung habe ich statt der Orientierung „den anderen Punkt von L₀“ eingesetzt und dasselbe Ergebnis erhalten [N]. Weil der Rahmen (p, q) eine Eigenschaft der Spalte selbst ist, gibt es **einen** Rahmensatz S für alle drei Farben. Drei unabhängige Mengen wären eine unzulässige Lockerung, und der Bericht nimmt sie nicht vor.
- [H] **(S14.2)** ist damit eine korrekte notwendige Bedingung. Die zusätzliche Schranke |S| ≤ 17 − ne in `eta.py` (`mask.bit_count() > 17-ne`) ist ebenfalls zulässig: Jeder Rahmen in S braucht einen eigenen Inaktiven.
- **Präzisierungen.**
  1. [Ü] In §1.1 steht „koordinatenweise Auswertung in C, dann Reduktion modulo ⟨P⟩“. Das setzt voraus, dass die lokalen Blockfunktionen `block[c][a][P]` Repräsentanten der Klasse des aktiven Kreuzes in D_{cP} sind und dass η auf ihren C-Koordinaten mit η auf der Klasse übereinstimmt. Diese Darstellung kommt aus G11/N12 (Vorgegenlesung (a) und (c)) und wird in XIV nicht neu begründet. Der Bericht sollte das als Eingang nennen.
  2. [Ü] Die Labelbits der aktiven Kreuze auf den unsichtbaren Y-Koordinaten werden in `eta.py`, in `independent14.py` und in meiner Rechnung gleich gelesen (`pql[2] & invs[c]`). Insoweit ist die „unabhängige“ Rechnung nicht unabhängig. Das Leseformat stammt aus K13.1 bzw. `xiii.cpp` (`Al`).
  3. [H] „Dimensionsunabhängig“ heißt hier: unabhängig von dim J und von m. Wesentlich bleibt die Rang-eins-Normale, also dim L₀/⟨P⟩ = 1 und damit eine einzige inaktive Richtung je Punkt. Für Normalen höheren Rangs gilt der Preis „zwei gegen eins“ in dieser Form nicht. Der Bericht sagt das in seiner letzten Tabellenzeile selbst.

### (b) (S14.3) und S14a: trägt

- [H] (S14.3): Bei σ_c = 0 muss R_c ganz getroffen werden, also auch jeder Faktor A/⟨P⟩ mit Rang 2. Ist P ∈ E_c ∖ D_c und verschwinden dort alle aktiven η-Projektionen, dann bleiben nur inaktive Beiträge. Sie liegen alle in der Geraden L₀/⟨P⟩ und erreichen höchstens Rang 1. Daraus folgt E_c ⊆ D_c, und D_c ⊆ E_c gilt wegen F_{cP} ⊆ H_{cP}. Die Voraussetzung „aktive Stütze ⊆ D_c“ prüft `same()` mit `af == flags[c]` für alle drei Farben. Ich habe sie unabhängig auf allen 74 Karten nachgerechnet [N].
- [H] S14a, Schlusskette am Punkt Q:
  1. σ_lo = 0 und D_lo = {Q} ergeben mit (S14.3) E_lo = {Q}.
  2. Nach (S14.1) hat jeder e-Inaktive in Farbe lo den Punkt Q.
  3. Die drei Punkte p, q, p+q eines Rahmens sind paarweise verschieden. In Farbe hi liegt der e-Inaktive also an einem Punkt ≠ Q.
  4. Q ∈ D_hi ⊆ E_hi und σ_hi = 0 = j_hi verlangen Rang 2 in A/⟨Q⟩. Dort gibt es nur aktive Spalten, und die haben Rang 1. Widerspruch.

  Die Kette braucht weder E_hi außerhalb von Q noch irgendeine J-Koordinate. Sie gilt für jedes u, weil `ev()` verlangt, dass alle verwendeten η-Werte Konstanten sind. Ich sehe keine Lücke.
- [N] Die Gegenprobe zeigt, dass die gemeinsame Inzidenz tatsächlich gebraucht wird: Fügt man die inaktive Richtung an Q in Farbe hi hinzu, ergibt sich auf allen 64 Karten Rang 2. Das habe ich selbst nachgerechnet.

### (c) §2: strukturelle Daten der 64 Zeilen: trägt

[N] Ich habe ein eigenes Skript geschrieben. Es übernimmt nur den Kartenleser `audit12.read`, der schon gegengelesen ist, und berechnet alles andere neu: J, η, L₀, η(μ), η(F), die aktiven Projektionen in A/⟨P⟩ (über zwei Annullatoren von P), j_c und σ_c. Ergebnis auf allen 64 Karten:

- η(μ_{cP}) ≡ 0. Alle η(F) und alle η-Projektionen der aktiven Blöcke sind Konstanten. Die aktive Stütze ist ⊆ D_c, |D_lo| = 1, Q ∈ D_hi, der Rang an Q in hi ist 1 und mit der inaktiven Richtung 2.
- Verteilung: |D_hi| = 2 bei 16 Zeilen, |D_hi| = 3 bei 48 Zeilen. Das stimmt mit der Tafel in §2 überein.

Selbst nachgeprüfte Karten:

| Karte | L₀∖0 | η | β, g, t | σ | D₀, D₁, D₂ | Q | hi-Spalten an Q (in A/⟨Q⟩) | inaktive Richtung |
|---|---|---|---|---|---|---|---|---|
| `101_3_0` | 2,5,7 | 1 | (8,10,7), (0,1,0), (0,0,1) | (1,0,0) | {2,5}, {2,5,7}, {5} | 5 | (0,1),0,0,(0,1),0,0 | (1,0) |
| `177_19_0` | 3,5,6 | 3 | (8,7,10), (0,0,1), (0,1,0) | (1,0,0) | {3,5,6}, {5}, {3,5,6} | 5 | (0,1),0,0,(0,1),0,0,0 | (1,1) |
| `157_24_0` | 2,5,7 | 3 | (8,7,10), (0,0,1), (0,1,0) | (1,0,0) | {2,5,7}, {5}, {2,5,7} | 5 | Rang 1 | Rang mit Richtung 2 |

Die dritte Farbe hat β = 8, g = t = 0 und j = 2 (beide Y-Punkte sind dort null). Daraus folgt σ = 1, wie der Bericht angibt.

- **Präzisierung (kosmetisch):** Die Kontrolltafel in §2 hat vier Kopfspalten, aber fünf Zellen je Zeile. Die erste Spalte („zwei/drei e-positive hohe Stellen“) und die Zahl |D_hi| doppeln sich.

### (d) §3: S14b für Form 231: trägt mit Präzisierung

- [N] Meine eigene Rechnung zählt alle E_c ⊇ D_c (E_c ⊆ L₀) und alle S ⊆ sechs Rahmen auf, verlangt (S14.1) und |S| ≤ 17 − ne und rechnet den Rang farbweise mit eigener Elimination. Die D-Masken stimmen Zeile für Zeile mit der Tafel in §3 überein (`1_0`: 2,6,7; `2_0`: 6,2,7; `3_0`: 4,6,7; `4_0`: 6,4,7; `6_0`–`9_0` und `11_0`: 6,6,7; `10_0`: 6,6,6). Genau zwei gemeinsame Muster überleben: `231_2_0` mit E = (6,3,7), S = 52, und `231_3_0` mit E = (5,6,7), S = 35. Die anderen acht Zeilen haben keines.
- [H] Bitkonvention: L₀∖0 = (3,5,6), Rahmen lexikographisch. Dann ist S = 52 = {(5,3),(6,3),(6,5)} und S = 35 = {(3,5),(3,6),(6,5)}, wie in §4.1 angegeben.
- [N] Ergänzende Beobachtung: Bei allen zehn Zeilen ist j = (1,1,0). Die beiden Überlebenden sind genau die Zeilen, in denen der Schlupf σ = 1 auf einer Farbe mit unsichtbarem Bit liegt: `2_0` hat σ = (0,1,0), `3_0` hat σ = (1,0,0). Die acht anderen haben σ = (0,0,1) auf der Farbe ohne unsichtbares Bit.
- **Präzisierung:** Die unsichtbaren Bits gehen nur über die aktiven Labels ein. Inaktive tragen dort nichts bei. Beides kommt aus K13.1 [Ü], siehe (a) Präzisierung 2. Die globale e-Brent-Projektion (`global_test`) ändert laut `assert` nichts und wird für die negativen Entscheidungen nicht gebraucht. Das ist so richtig.

### (e) §4: J14, Lift, Bahnen, Patch: trägt mit Präzisierung

- [H] **Lift.** Ist (E, S) das einzige überlebende Muster, dann hat jeder Rahmen in S mindestens einen e-Inaktiven (p, q, e+j). Wählt man je Rahmen einen davon, entsteht ein Tripel aus (e+J)³, also 4096 Möglichkeiten. Jeder Zeuge liegt in mindestens einem solchen Ast. Die Bedingungen „v_r ∈ H an den drei Slots des Rahmens“, „η(H_{cP}) ≠ 0 ⇔ P ∈ E_c“ und „e-Inaktive nur auf Rahmen aus S“ sind notwendig. Der Fall „mehrere e-Inaktive auf einem Rahmen“ bleibt zugelassen.
- [N] **`patch14.diff`.** `base13.cpp` ist bytegleich mit `chatgpt-f2-x-drei-dreizehn/xiii.cpp`, und der Patch erzeugt `four.cpp` exakt. Inhaltlich prüft der Patch drei Dinge:
  - `forced()` gibt `join(forced, extra)` zurück. Damit wirkt `extra` überall als untere Schranke von H. In `rootopts()` geht das in `root`, in den Brent-Rangtest `Q.n − br ≥ 17 − ne` und in die Filterung der Inaktiven ein. Jede dieser Stellen bleibt eine gültige notwendige Bedingung, wenn eine untere Schranke von H vergrößert wird. Beim Brent-Test gilt das wegen der Submodularität: rank(B+I) − rank(B) fällt mit wachsendem B. [H]
  - `eflag` kodiert `bool(M & ~Jmask) == fl-Bit`, also genau η(H) ≠ 0 ⇔ P ∈ E_c. Außerhalb L₀ ist `eflag` = 0, was mit M_P = J ohnehin gilt. Die Positionen sind wie in `eta.py`: L₀ aufsteigend, Rahmen lexikographisch. [N]
  - Die Inaktivenliste wird auf J-Koeffizienten und auf e-Koeffizienten mit Rahmen in S eingeschränkt. Das ist exakt, sofern S die Menge der e-belegten Rahmen ist. [H]
- [N] **Bahnen, eigene Gruppe.** Ich habe die Gruppe {g ∈ GL(C): g(J) = J, g(e) = e, g(1) = 1, g(2) = 2} selbst gebaut. Auf beiden Karten gilt e = 1 und 3 ∈ J, die Gruppe ist also der Stabilisator von 3 in GL(J). Sie hat 1344 Elemente, lässt alle M_P invariant und bildet die Inaktivenliste auf sich ab. Sie zerlegt (e+J)³ in genau 51 Bahnen. Die 51 Repräsentanten in `ref/tree2.txt` und `ref/tree3.txt` liegen in paarweise verschiedenen Bahnen und überdecken alle 4096 Tripel. Die Invarianz der ganzen affinen Karte zeigt `gauge13.py`. Dieses Programm ist mit dem in XIII gegengelesenen bytegleich [Ü/N].
- [N] **J14 ohne jede Symmetrie** (eigene Gegenprobe im Modus `direct`, Identität als einzige Abbildung):
  - Wurzeltest für alle 2 × 4096 Tripel: Je Karte bestehen 2016 Tripel. Das ist genau die Vereinigung der Bahnen der fünf offenen Repräsentanten (Bahngrößen 168, 168, 168, 168, 1344). Alle anderen 2080 Tripel fallen schon an der Wurzel. Die Bahnreduktion an der Wurzel ist also empirisch exakt.
  - Volle Teilbäume der zehn offenen Repräsentanten ohne Symmetrie und mit Deckel 20000: alle `pass=0`, `cap=0`, `exactleaves=0`. Die Größen sind 27, 27, 36, 82 und 1038 Knoten (`231_2_0`) bzw. 27, 82, 27, 36 und 1042 Knoten (`231_3_0`). Auch ohne Symmetrie bleibt jeder Baum unter dem Berichtsdeckel 1500.
  - Einen Lauf über alle 2016 bestehenden Tripel mit vollen Teilbäumen ohne Symmetrie habe ich nach etwa zehn Minuten abgebrochen. Der Grund ist die 30-Minuten-Grenze für Rechenblöcke, nicht ein Fehlschlag. Die 399 Teilbäume, die bis dahin für `231_2_0` liefen, endeten alle mit `pass=0` und `cap=0`.
- **Präzisierungen.**
  1. Die Kopplung zwischen dem skalaren Muster aus `eta.py` und den Argumenten von `four` (`6 3 7 52` bzw. `5 6 7 35`) steht nur als Konstante in `run.sh` und `verify_trees.py`. `four.cpp` prüft sie nicht selbst (Kommentar: „Masks are verified by the independent eta-channel program“). Die Werte stimmen. Eine Lean- oder Zertifikatsfassung sollte sie aber als eine einzige Quelle führen.
  2. J14 hängt weiter an der Baumlogik und den Filtern aus XIII (Br13, C13, J13, K13, S12). Deren Präzisierungen aus der Vorgegenlesung gelten unverändert: kein `assert(k == 0)`, kein `assert(ne <= 7)`, `vis` heißt eigentlich „unsichtbar“. Für beide Karten gilt k = 0 und ne = 6 [N].
  3. Die Gegenrechnung im schwächeren Modus 31 zeigt, dass das Ergebnis nicht am stärksten K13.2-Filter hängt. Die Läufe ohne Symmetrie zeigen, dass es auch nicht an der Bahnreduktion hängt.

### (f) Prüferordner: trägt

[N] `sh run.sh` unverändert ausgeführt:

| Rückgabecode | Wandzeit | Benutzer-/Systemzeit | Referenzen |
|---:|---:|---:|---|
| 0 | 33,6 s | 51,7 s / 0,3 s | 10 von 10 bytegleich (`controls`, `direct`, `eta`, `gauge`, `independent`, `orbits`, `tree2`, `tree3`, `weak2`, `weak3`), `SHA256SUMS` in Ordnung, `all checks OK` |

- [N] Die gepinnten Dateien `pinned-SHA256SUMS`, `pinned-cards.sha256` und `pinned-summary13.txt` sind bytegleich mit `SHA256SUMS`, `cards.sha256` und `ref/summary13.txt` im XIII-Ordner. Die 74 Karten in `data/` sind bytegleich mit denen im XIII-Ordner. `gauge13.py`, `audit12.py`, `pointlift.py` und `pappus79.json` sind bytegleich mit den Vorgängerordnern.
- [N] Gegenproben im Bericht, alle reproduziert:
  - Der 79er erfüllt alle 192 Brent-Koeffizienten.
  - 1632 Vergleiche des skalaren Quotientenlemmas ohne Verletzung.
  - Die Mutanten für η(μ) ≠ 0 und für „gleicher Punkt in zwei Farben“.
  - Der Lauf mit Repräsentant (2,5,9) ohne Symmetrie: 27 Knoten.
  - Die schwächeren Modi mit 1545 bzw. 1620 Knoten.

  Der 79er-Test prüft nur die allgemeine skalare Ungleichung mit j_c = 0. Die Kopplung über die Rahmen und die unsichtbaren Bits testet er nicht positiv. Der Bericht sagt das selbst.

### Schlusszeile

**Nach meinem Urteil ist der H6-Zweig (0,1,1), π′ = 2, θ = 2, h = 5, n = 1 bei m = 14 relativ zu den übernommenen Eingängen leer.** Übernommen sind (IH_m), E8, PR⁺, CQ8, B10/GL10, T11/G11, Q, OST, N12/S12, Br12, Br13/C13/J13/K13, die 74 Restkarten aus XIII und die in den Vorgegenlesungen genannte Abhängigkeit VIII → IX an NR/GNR. Den Status setzt Justus.

---

## Teil 2: Was sich ergibt (höchstens drei Punkte, alle [V])

1. **[V] S14 für Normalen vom Rang zwei.** Bei dim J = 3 ist die Normale vom Rang 2, und η: C → F₂² hat Kern J. Ein e-Inaktiver liefert am Punkt P dann den Vektor s ⊗ η(v) in (A/⟨P⟩) ⊗ F₂². Weil s weiter vom Rahmen allein festgelegt ist, erreichen die inaktiven Beiträge pro Punkt höchstens Rang 2 statt der verfügbaren 4. Eine Einpunkt-Sperre der Art „vier verlangt, höchstens drei erreichbar“ könnte offene Zweige mit (k₂, dim J) = (0, 3) oder (1, 3) treffen, falls dort noch welche übrig sind. Prüfen sollte man zuerst, ob die Rahmen dann auf eine einzige Ebene beschränkt bleiben.
2. **[V] J14 ohne Bäume durch eine zweite Projektion.** Ohne Symmetrie bestehen an der Wurzel genau fünf Bahnen (vier der Größe 168, eine der Größe 1344). Eine zweite skalare Projektion, etwa auf die festgehaltene ε-Ebene ⟨1, 2⟩ modulo eines geeigneten Teilraums von J, angewandt mit den drei Pflichtkoeffizienten als zusätzlichen erzwungenen Vektoren, könnte diese fünf Bahnen ohne Teilbaum schließen. Das würde die Lean-Fassung von J14 auf ein endliches Rangzertifikat verkürzen.
3. **[V] Lean-Schnitt für S14a.** Die Einpunkt-Sperre braucht als Daten je Karte nur Q, die konstanten η-Projektionen der aktiven Spalten an Q in der hohen Farbe (Rang 1), die Stützenbedingung „aktiv ⊆ D_lo“ und σ_lo = σ_hi = j_lo = j_hi = 0. Ein Zertifikat mit diesen Werten für alle 64 Karten, dazu ein allgemeines Lemma „die drei Punkte eines Rahmens sind paarweise verschieden“, ersetzt die 64 Kartenbäume. Offen ist, ob die Konstanz der η-Werte aus den affinen G11-Karten in Lean billig herzuleiten ist oder als Kartenprüfung eingehen muss.
