Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Teil V und der Bericht zum dualen Defektkern

Auftrag: `erkundung/char2-allgemein/auftrag-opus-gegenlesung-x-drei-fuenf.md` (Auftragsnummer `opus-gegenlesung-x-drei-fuenf`). Gegenstand: `erkundung/char2-allgemein/chatgpt-f2-x-drei-fuenf.md` (im Folgenden **V**) mit dem Prüferordner `chatgpt-f2-x-drei-fuenf/`, und `erkundung/char2-allgemein/chatgpt-f2-dualer-defektkern.md` (im Folgenden **DK**) mit dem Prüferordner `chatgpt-f2-dualer-defektkern/`. Lesestand `main` bei cebf557 (Merge #2198). Die Berichte selbst nennen den Lesestand ecd8f45.

Kennzeichnung: **[H]** von Hand nachvollzogen, **[N]** nachgerechnet, **[Ü]** übernommen, **[V]** vermutet.

Kurznamen wie in V: ORR = `opus-14-3-h6-rho-eins-rest.md`, OFZ = `opus-14-3-h6-fall-zwei.md`, OAX = `opus-14-3-h6-abgleich-x-drei.md`, ONB = `opus-14-3-h6-nichtbinaer.md`, OBU = `opus-14-3-h6-budget.md`, KM = `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md`, NR = `chatgpt-f2-normalen-relationspreis.md`, GNR = meine Gegenlesung `opus-gegenlesung-normalen-relationspreis.md`.

## 0. Kurzfassung

| Punkt | Urteil |
|---|---|
| (a) V §1 Werkzeugaudit, L_{c,P} statt Ein-Label-Palette | trägt mit Präzisierung |
| (b) V §2 Satz PR⁺ und Satz SP | trägt mit Präzisierung |
| (c) V §3 Stufen A bis D | trägt |
| (d) V §4 Satz SR1 | trägt mit Präzisierung |
| (e) V §5 Keilmaske und Satz NK | trägt mit Präzisierung |
| (f) V §6 Satz MPreis, (MB), Δ, inverse Slotformel | trägt |
| (g) V §7 r = 2 und r = 3 | trägt mit Präzisierung |
| (h) V §8 Satz ZK und Anwendung | trägt mit Präzisierung |
| (i) Prüferordner V | Rückgabecode 0, 116 s Wandzeit, 26 von 26 Referenzen gleich, alle fünf Gegenproben vorhanden und wie beschrieben |
| (j) DK §1 Satz DK, (DK), 162θ | trägt mit Präzisierung |
| (k) DK §2 (VR), (2), (VP), 79er | trägt |
| (l) DK §3 SP19 und §3.1 | trägt mit Präzisierung |
| (m) DK §5 Pilot, H6 bei k₂ = 2 | trägt mit Präzisierung (nur in der Unterklasse) |
| (n) Prüferordner DK | Rückgabecode 0, 14,7 s Wandzeit, 8 von 8 Referenzen gleich |

Ich habe keine Stelle gefunden, an der eine Aussage bricht. Die Präzisierungen betreffen Wortlaut, Reichweite und Zählangaben. Zwei davon sind inhaltlich wichtig:

1. **SR1 bei k = 1 hängt allein an Stufe D.** Ohne den Codeworttest bestehen bei r = 1 und Kapazität 12 noch 4 Hüllen mit Kosten 11 und 184 mit Kosten 12 den K4-/SP-Träger­test (§2.3). Der Ausschluss von k = 1 ruht also auf Satz D (Gewicht ≥ 9) und der Restbudget-Rechnung von Stufe D. Beides trägt nach meiner Prüfung, aber dort liegt das Gewicht.
2. **Der H6-Satz von DK §5 gilt nur in der Unterklasse.** Gemeint ist: derselbe Keilkoeffizient γ, α ∈ C, verschiedene Normalen, Mindestkapazität 5. Die Kopfzeile von DK („Für H6 mit k₂ = 2 fällt damit r = 3“) ist nur mit diesem Zusatz richtig.

Die Übernahmen aus meinen Berichten (ORR Lemma Z, T′, G; OFZ-Zählung; OBU Lemma A; ONB-Rahmen; KM.1, KV) sind richtig wiedergegeben. Einzelheiten in §3.

## 1. Rahmen der Gegenlesung

Gelesen habe ich V und DK ganz, dazu `CLAUDE.md`, den Kopf von `PROTOKOLL.md` und `STATUS.md`, ORR ganz, aus OFZ §6, aus OAX die Ergebnistafel und §2, aus ONB §1 und §2, aus OBU die Lemmata A und B, aus KM die Stellen zu KV, KM und KM.1, und meine GNR-Kurzfassung. Programme: `support.cpp`, `independent.py`, `joint.py`, `keil_full.py`, den Kopf von `fano.cpp` und `produce.sh` in V; `price.py`, `core.py` (Basisroutinen) und `produce.sh` in DK. Alle Referenzausgaben beider Ordner habe ich mit den Tafeln der Berichte abgeglichen.

Eigene Nachrechnungen (§2.3, §2.12): Das Original `opus-14-3-h6-rho-eins-rest/src/csp.cpp` mit relmin = 7 gegen die Hüllentafeln von `fano.cpp`; `support.cpp` ohne Codeworttest; eine eigene Aufzählung der Graphschranke von SP19 (Skript in Anhang A).

## 2. Teil 1: Urteile

### 2.1 (a) Werkzeugaudit — trägt mit Präzisierung

**[H] Teilräume L_{c,P}.** Die Labelmenge an einem Punkt ist das Bild der linearen Abbildung {x : P⊗x ∈ D_c} → D_c/B_c, also ein Teilraum. Bei θ ≥ 2 kann δ_c ≥ 2 sein. Ein einzelnes Label je Punkt ist dann zu eng. Der Ersatz ist richtig.

Die beiden Zusatzaussagen habe ich nachgerechnet:
- Ein Label ℓ ∈ L_{c,P} bestimmt x bis auf W′_{c,P} ⊂ W_c. Der Rechtswert in X/W_c ist also wohldefiniert.
- Gilt P⊗x + Q⊗y ∈ B_c mit P ≠ Q, so wende man eine Linearform φ auf A an mit φ(P) = 1 und φ(Q) = 0. Man erhält x = Σ_R φ(R) w_R ∈ W_c. Derselbe Labelwert an zwei verschiedenen Punkten hat also Rechtswert null in X/W_c.

**Präzisierung.** Die übrigen Zeilen der Tafel (Kt mit +θ, K12, NP, N(11,7,8), N2R, O, N0) sind Reichweitenangaben über Sätze aus I bis IV und NR. Ich habe sie nicht einzeln neu hergeleitet. Keine davon geht in die Ausschlüsse von §4 ein. §§5–7 brauchen nur N, C und K(A,B), §8 nur K, KM und N. Das sagt V selbst (§1, letzter Absatz), und es stimmt mit den Programmen überein.

Eine Kleinigkeit: V §1 nennt NR „nicht gegengelesen“. Am Lesestand cebf557 liegt GNR vor.

### 2.2 (b) Satz PR⁺ und Satz SP — trägt mit Präzisierung

**[H] PR⁺.** Jeden Schritt habe ich nachgerechnet:
- Je Rechtskoordinate hat die Lösungsmenge von Σ_P P·ξ(w_P) = 0 die Dimension 7 − 3 = 4.
- Die affinen Karten P ↦ d + J(P) lösen das System, weil die Summe aller sieben Punkte null ist und die vier Punkte außerhalb einer Ebene ebenfalls die Summe null haben. Sie sind auf den sieben Punkten injektiv parametrisiert. Sie bilden also alle Lösungen.
- **Präzisierung zur Gleichheit der α_P.** Die Begründung in V („die einzige Relation der Fanoquadrate ist ihre Gesamtsumme“) zeigt das nicht unmittelbar. Direkt geht es so: Aus c_P·P = u + L(P) für alle P ≠ 0 (u ∈ A_F, L linear, über F nach Wahl einer F-Basis von M) folgt mit P = e₁, e₂, e₁+e₂ die Gleichung u = (c₁₂+c₁)e₁ + (c₁₂+c₂)e₂. Mit e₁, e₃, e₁+e₃ folgt u = (c₁₃+c₁)e₁ + (c₁₃+c₃)e₃. Der Vergleich gibt c₁ = c₂ = c₃ = c₁₂ = c₁₃ und u = 0. Also sind alle α_P gleich und ℰ(d) = 0. Das Ergebnis von V stimmt.
- Ist α = 0, so liegen alle w_P im höchstens zweidimensionalen K₂. Nach f₁ ≤ 1 kommt jeder Nichtnullwert höchstens einmal vor. Dann liegen mindestens vier der sieben Punkte in der Nullfaser. Diese ist ein affiner Teilraum von A, also eine Ebene ohne 0 oder ganz A. Im ersten Fall ist die andere Faser eine lineare Ebene mit drei Nichtnullpunkten und gleichem Wert, gegen f₁ ≤ 1. Also ist α ≠ 0.
- Bei d = 0 spannen die P⊗J(P) die symmetrischen Tensoren in A⊗J(A) auf, Dimension 6 > f₃ = 5. Also ist d ≠ 0. Weiter gilt J(A) ∩ ker ℰ = 0. Rechte Dimension 4, Tensorrang 6, alle w_P ≠ 0.

`independent.py` bestätigt die Ränge 3/6 (d = 0) und 4/6 (d ≠ 0).

**[H] Konsequenz k₂ ≥ 1** (d ≠ 0 in ker ℰ) gilt, ebenso k₂ = 1 bei m = 13. Bei m = 15 hängt sie an α ≠ 0, wie V sagt.

**[H] SP.** Die inaktive Ausrichtung ℰ(a_i) = p_i⊗ν_i, ℰ(b_i) = q_i⊗ν_i mit gemeinsamem ν_i ist KV mit N_b = 0 (KM Zeile 1). Jede lokale Rohrelation hat Σ ν_i = 0. Für P ∉ M₀ gilt Σ_{i∈S_P} ν_i = α. Mit einer F₂-Linearform h, h(α) = 1, und λ_i = h(ν_i) folgen alle vier Gleichungen von (SP). Die zweite bis vierte folgen, weil die Zeilen der Spalten in den lokalen Codes liegen (ORR Lemma Z (4)). Die Ausdehnung der ersten Gleichung auf die Punkte von W ∖ M₀ ist richtig: Dort ist p̄_i = 0, die Wahl von s_i ändert v′_i nicht, wohl aber die Summe.

### 2.3 (c) Stufen A bis D — trägt

**[N] Stufe A.** `fano.cpp` ist aus ORR `csp.cpp` abgeleitet. Ich habe das unveränderte Original mit relmin = 7 laufen lassen:
- `csp 3 12 7 total=12` gibt dieselbe Hüllentafel wie `ref/fano-r1.txt`: (11,10): 314, (12,10): 2 372, (12,11): 280, (12,12): 852; 1 487 Bahnen, 19 458 899 Knoten.
- `csp 15 6 7 total=5`, `15 7 7 total=6` und `15 8 7 total=7` geben genau die H-Zeilen von `fano-r2-6/7/8.txt`.

Der Hüllenteil von `fano.cpp` stimmt also mit dem Original überein.

**[H] Stufe B (Vollständigkeit der Suche).** Ich habe `support.cpp` gelesen.
- Die Typen tragen Spalten in einem festen Komplement von W. Die Vertreter `quo(v)` sind die Vektoren mit Null an den Pivotstellen von W, also ein linearer Teilraum. Der Rang der n⊗v in A⊗A ist darum genau der Rang modulo W⊗Q^⊥ aus Lemma T′. Er kann `need` nicht übersteigen.
- Die Verzweigung über ein fehlendes Bit ist zulässig. Der Rest eines Typs modulo der Basis liegt im Restraum R, und ein Bit, das auf einem verfügbaren Rest vorkommt, ist auf R nicht identisch null. Jede vollständige Auswahl muss also einen Typ mit diesem Bit enthalten. Dasselbe gilt für das Syndromziel.
- Spätere Zweige schließen frühere Angebote aus (lokale Kopie von `av`). Jede Teilmenge wird höchstens einmal besucht.
- Die Kapazitätsschranke je Farbe ist zulässig. Ein Typ erhöht den Rang einer Gruppe höchstens um eins, und die Zahl verschiedener Typen ist höchstens κ.

**[H] Stufe C (K4).** Der formale Test ist richtig aufgebaut: dreifache Kopie von K* in A⊗F₂^{2|I|}, dazu die reinen Tensoren p⊗a, q⊗b, (p+q)⊗(a+b), dann der Zuwachs der q⊗a. Die Hebung „Summe über die Vorkommen eines Typs“ bildet Codezeilen und die Rohrelationen (η(p_i)s_i) auf wirkliche Relationen ab und reine Tensoren auf reine Tensoren. Ein Rangdefekt hebt also, wie V sagt. Weil K* ⊂ K gilt, ist der formale Test eine Lockerung.

Die **Nicht-Monotonie** stimmt: Beim Hinzufügen eines Typs bekommen die alten Codezeilen eine neue Koordinate. Eine alte Abhängigkeit kann dadurch verschwinden. Das Programm setzt nach einem Scheitern am Blatt mit allen Erweiterungen bis zur Kapazität fort (`choice=av`).

**[H] Stufe D (Codeworttest k = 1).**
- ker T_in = L₀ ∩ L₁ ∩ L₂ als Teilräume von F₂^κ.
- Bei Tot ≤ 12 und D_col ≥ 11 bleibt höchstens eine zusätzliche Coderichtung. Also sind mindestens zwei Farben exakt induziert.
- `kernelword` zählt die Wörter **aller drei** induzierten Farbcodes auf. Damit ist das richtige Wort sicher dabei.
- Die Gewichtsschranke |M|_I + (κ − |I|) ≥ 9 ist richtig.
- Gezählt wird die Summe der Zusatzdimensionen über alle 21 Gruppen. Weil M auf Kopien konstant ist, entscheidet die Rechnung auf I dasselbe wie auf der Mehrfachmenge.
- Die 21 Zusatz-Syndrombits erzwingen Σ_{i∈Gruppe} λ_i M_i = 0. K4 wird mit den M-Zeilen geprüft.

Die Lockerung bei Restbudget ≥ 3 (`return true`) greift in §4 nicht, denn dort ist das Restbudget höchstens 1.

**[N] Wie viel an Stufe D hängt.** Ich habe `support 3 12 1` (ohne Budget, also ohne Codeworttest) auf dieselbe Hüllenliste angesetzt. Ergebnis: Kosten 11: 4 von 42 bestehen, Kosten 12: 184 von 1 300. Der Ausschluss von k = 1 kommt also ganz aus Stufe D. Mit Budget 12 bestehen 0 (`ref/r1-k1.txt`, 11 092 Gewichtskandidaten, keiner mit passendem Restbudget).

### 2.4 (d) Satz SR1 — trägt mit Präzisierung

**[H] Zahlen.**
- r ≤ 12 − rank T = 12 − κ + k (ORR Lemma Z (3)), also κ ≤ 11 + k.
- In Fall II gilt b′_in = j + κ − k + e ≤ f_j. Für j ≤ 11 folgt j ≥ κ − k + e + 1.
- **k = 0:** κ ≤ 11 und Tot = 2κ − j − e ≤ κ − 1 ≤ 10. Für j ≥ 12 gilt dasselbe, weil dann j ≥ κ + 1.
- **k = 1, κ ≤ 11:** Tot ≤ κ + 1 ≤ 12.
- **k = 1, κ = 12:** Bei j = 12 wäre b′_in ≥ 23 > 22 = f₁₂. Also ist j ≥ 13, und Tot ≤ 24 − 13 + 1 = 12. Bei j = 13 erzwingt f₁₃ = 24 zusätzlich e = 0.

Die Zahlen stimmen mit ORR §6 überein: (12,1,1,II,13) mit Tot 12 und (11,1,1,II,11) mit Tot 12.

**[H] Vollständigkeit der Rechnung.** Alle r = 1-Lagen fallen unter die Rechnung mit Kapazität ≤ 12 und Kosten ≤ 12. Die kleinste Hüllenkost mit relmin = 7 und SP ist 11 (§2.3). Bei k = 0 folgt der Widerspruch 11 > 10 ohne weitere Rechnung. Bei k = 1 trägt Stufe D. Die Einordnung „fünf der 78 Fall-II-Zeilen“ stimmt mit OFZ §6 überein: 82 offen, davon 5 mit r = 1; alle k = 1-Fall-I-Zeilen sind geschlossen, und r = 1, k = 0 war schon in ORR ausgeschlossen. Also liegen alle fünf r = 1-Zeilen in Fall II.

**Präzisierungen.**
1. „außer eventuell κ = 12, k = 1, j = 12“: Die Ungleichung j ≥ κ − k + 1 = 12 gilt dort. Was bei j = 12 versagt, ist Lemma S selbst (23 > 22). Die Folgerung j ≥ 13 stimmt.
2. „Weil W eine Gerade (eindimensional) ist“: V₁ ist ein eindimensionaler Teilraum, in der Fano-Sprache ein **Punkt**. Die Folgerung M₀ = W ∖ {0} (ein Fehlpunkt) stimmt.
3. Die Übertragung auf m = 13 am Ende von §4 ist als Skizze zu lesen. Den Griesmer-Schritt für κ ≤ 12 habe ich nicht nachgeprüft.

### 2.5 (e) Keilmaske und Satz NK — trägt mit Präzisierung

**[H] Normalenschranke.** d_n ≤ i_n und D_N ≤ 8 bei zwei Y-Referenzen sind Satz N aus NR (GNR (a): trägt). Die allgemeine Zählung „Y viermal, Ω sechsmal“ stimmt: Eine Normale tötet p und q eines Ω genau dann, wenn sie die Normale seiner Geraden ist.

**[N] Tafel NK.** Ich habe jede Zeile gegen die Referenzen geprüft. Die Spalten `pass` in `ref/normal-cap{5,9,…,15}.txt` geben genau die Tafel von V §5 (gleiche Y / verschiedene Y):
- ≥ 5 aktive: 5 / 6
- ≥ 9: 4 / 5
- ≥ 10: ≤ 3 / 5
- ≥ 11 und ≥ 12: ≤ 2 / 4
- ≥ 13 und ≥ 14: ≤ 1 / 2
- ≥ 15: 0 / 0

Bei Ziel 10 und D_N = 5 sind es genau 24 Signaturzeilen: vier d-Vektoren mal sechs Paare verschiedener Nullfarben, alle mit verschiedenen Y-Punkten. Die vier d-Vektoren sind (0,0,2,0,1,1,1), (0,1,1,0,1,0,2), (1,0,1,0,0,1,2) und (1,1,2,0,0,0,1). `masks.txt` gibt 6 bzw. 8 maximale Masken mit Kapazität 18 bzw. 16.

**Präzisierungen.**
1. Die Werte mit „≤“ sind obere Schranken, nicht erreichte Werte. `joint.py` prüft nur Signaturen ab der angegebenen Untergrenze. Bei gleichen Y-Punkten und ≥ 10 aktiven ist also nur D_N ≤ 3 gezeigt, nicht D_N = 3. V sagt das richtig („höchstens“).
2. Die Filter in `keil_full.masks` (beide Keile nicht null, mindestens zwei verschiedene Normalen, Rang der Punkte ≥ 3) sind die drei Folgerungen aus Satz K(A,B) bei m ≤ 14 und k_H = 12. NK hängt also an K(A,B) und an der Abschlussroutine C aus NR. V nennt beides. Für m = 15 mit gemeinsamer Ebene und fünf binären Koeffizienten gilt NK ausdrücklich nicht.

### 2.6 (f) Satz MPreis und die inverse Slotformel — trägt

**[H] e ≥ r − t.** Für η ∈ Ann M₀ liegt R_η in J′ ∩ G′_in. Aus M₀ ⊂ V_r folgt ker r̄ = Ann V_r ⊂ Ann M₀. Der Rang auf Ann M₀ ist darum (3 − t) − (3 − r) = r − t.

**[H] (MB).**
- d_n^in := dim X_in/W_n^in ist 2κ_n − rk pr_n(K): Eine inaktive Gerade ≠ L_n trifft L_n in genau einem Punkt, ihre zwei anderen Werte liegen in W_n.
- Vor dem Töten der Slots hat X/W_n^in die Dimension d_n^in + v.
- Für jede Normale n, die M₀ trifft, liefert Σ_P n(P) w_P = 0 eine Abhängigkeit unter den Slotvektoren an fehlenden Punkten modulo W_n^in. Man wählt dazu die Komplementbasis an (0,P) mit w_P darin.
- Es gibt 8 − 2^{3−t} solche Normalen, und s′ = s + 1.

**[H] Δ und MPreis.**
- K wird erzeugt von K* (D_col induzierte Zeilen, dazu die r − t Rohrelationen), höchstens Tot − D_col weiteren lokalen Richtungen und e − (r − t) nichtlokalen.
- Für Tot − D_col braucht man, dass gemeinsame Wörter der induzierten Codes in ker T liegen. Das gilt, also k′ ≤ k.
- Eine lokale Richtung trifft höchstens die drei Normalen durch ihren Gruppenpunkt, eine nichtlokale höchstens sieben.
- Die Rohrelationen sind modulo K_loc unabhängig. Die Äquivalenz (r_η,0) ∈ K_loc ⇔ R_η ∈ Im T_in habe ich nachgerechnet.
- Beim Einsetzen heben sich κ, j und e auf: 2κ − 6κ + 4κ, 3j + 4j − 7j und 3e − 7e + 4e. Übrig bleibt 7m − 4β − 7k + Δ + 4 − 2^{3−t}. Bei H6 ist 7m − 4β = −2.

**[H] Inverse Slotformel.** M_{n,P} = n(P) hat Zeilengewicht 4, zwei Zeilen schneiden sich in 2 Stellen. Also MMᵀ = 2I + 2J, (I + J)⁻¹ = I − J/8, und s′_P = ½ Σ_{n(P)=1} c_n − s′ mit Σ c_n = 4s′.

Den Zeugen aus §7 habe ich von Hand nachgerechnet: c = (6,6,4,6,6,6,6) aus d_in, d, v = 5 und M₀ = {1,2}; daraus s′ = (1,1,2,2,1,1,2) mit Summe 10. `independent.py` prüft die Formel an 3⁷ = 2 187 Tupeln.

Die Gleichheitsanwendung ist zulässig. Ist die Summe der Ungleichungen scharf, so ist jede einzelne scharf, je Normale in (MB) und je Normale in der Rangschranke. Genau das benutzt `eqslot` in `support.cpp`.

### 2.7 (g) r = 2 und r = 3 — trägt mit Präzisierung

**[H] Schranken bei r = 2.** Es gilt κ ≤ 10 bei k = 0. Aus j ≥ κ + e + 1 (j ≤ 11) und e ≥ 2 − t folgt Tot ≤ κ − 1 bei t = 2 und Tot ≤ κ − 3 bei t = 1. Für j ≥ 12 gilt dieselbe Schranke für **alle** κ ≤ 10 (2κ − 12 ≤ κ − 1 und 2κ − 13 ≤ κ − 3). Die Einschränkung „κ ≤ 8“ in V ist also unnötig. Jeder Punkt außerhalb M₀ braucht ein Inaktives in (0,P), denn w_P ≠ 0 nach PR⁺. Daher κ ≥ 6 bei t = 1 und κ ≥ 4 bei t = 2.

**[N] Abgleich mit den Referenzen.**
- κ ≤ 5: kleinste Hüllenkost 5 (`fano-r2-6.txt` und mein `csp`-Lauf), Tot ≤ 4.
- κ = 6, t = 2: `r2-six.txt` zeigt 96 Hüllen und Fehlpunktmarken, keine mit Verlust ≤ 4. Also Δ ≥ 5 und D_N ≥ 5 > 4.
- κ = 7, 8, t = 1: `r2-seven-t1.txt` bzw. `r2-eight-t1.txt` zeigen keinen Fund.
- κ = 7, t = 2: `r2-seven-loss4.txt` zeigt keinen Fund bei Verlust ≤ 4. In `r2-seven-eq.txt` bestehen 96 + 14 = 110, mit 84 d-Vektoren.
- κ = 8, t = 2: `r2-eight-t2.txt` gibt 96 + 68, keine bei Kosten 7.
- κ = 9, t = 1: `r2-nine-t1.txt` gibt bei Kosten 5 einen Zeugen mit neun Typen und Verlust 7.

**[H] r = 3.** Ich habe alle drei Schranken nachgerechnet:
- t = 1, κ = 6: Δ ≥ 14 − 6 = 8 (Rohrelationen nur auf den κ a-Koordinaten), also D_N ≥ 6 > 4.
- t = 2, κ = 4: Δ ≥ 3, also D_N ≥ 3 > 2.
- t = 3, κ ≤ 2: D_N ≥ 1 > 0.

**Präzisierungen.**
1. κ = 6 und κ = 7 bei t = 1 fallen schon durch Tot ≤ κ − 3 ≤ 4 < 5. SP, K4 und der Normalenverlust werden dort nicht gebraucht. Erst bei κ = 8, t = 1 (Tot ≤ 5) trägt die Rechnung.
2. Alle Aussagen in §7 gelten für **Fall II** (MPreis setzt Fall II voraus) und k = 0, für κ ≤ 8 also nach Satz D von selbst. Die Kopfzeile „Bei r = 2, k = 0 fällt κ ≤ 6 ganz“ sollte „in Fall II“ nennen. Fall I steht nach V §9 bei NR.

### 2.8 (h) Satz ZK — trägt mit Präzisierung

**[H] Schritt für Schritt.**
- Das Faserprodukt N = N₁ ×_{N₀} N₂ hat Dimension 4 + 4 − 2 = 6.
- Die Restriktion von L = Ann U auf A⊗C₂ ist injektiv. Wenn z auf A⊗C₂ verschwindet, faktorisiert z über A⊗N₁, und U geht auf A⊗N₁. Also t_U ≤ 6.
- Der Schnitt mit n₂⊗C₂* hat Dimension ≥ t_U − 4.
- Aus KM.1 folgt n₁⊗z(a) ∈ L, weil z auf Δ_{n₁} verschwindet.
- Für n₂(a) = 0 gibt die Injektivität z(a) = 0. Also z = n₂⊗ζ, und mit n₂(a) = 1 liegt auch n₁⊗ζ in L.
- (id⊗ζ)ℰ hat sein Bild in L₁ ∩ L₂ = ⟨P*⟩, und ζ ↦ λ_ζ ist injektiv.
- λ_ζ liegt in Z_n für die drei Normalen durch P*. Eine davon tötet P₁, also i_n ≤ 1 und t_U ≤ 5.
- Gleichheit erzwingt die Unabhängigkeit von P₁, P₂, P*, und λ_ζ tötet die Inaktiven. Also j ≤ m − 1.

**[H] Anwendung.** Bei m = 14 ist t_U = 18 − (14 − k₂): k₂ = 2 gibt 6 > 5, k₂ = 1 gibt 5. Bei m = 13 ist k₂ = 1 und t_U = 6. Bei m = 15 gibt k₂ = 3, 2, 1 die Werte t_U = 6, 5, 4. Alles stimmt.

**Präzisierungen.**
1. Δ_{n₁} ⊂ L₂⊗C₂ braucht zweierlei. Erstens die Definition von Δ_f in KM.1 (nur Ω mit ⟨p,q⟩ ⊄ ker f). Zweitens, dass die Keilkoeffizienten der Ω des zweiten Kanals im binären Spann der ε_cγ₂ liegen. Das zweite folgt aus der Labelbestimmtheit der Keile (KW in KM §2.3), nicht aus KM allein. V sagt das nicht ausdrücklich.
2. „N ist der volle Koordinatenspann von U“ braucht, dass die sichtbaren Y-Skalierungen ε_cγ_i als Koordinaten von U-Elementen auftreten, nicht nur in den Quotienten. Das ist die Stelle, an der F-Unabhängigkeit und die Ein-Normalen-Lage je Y eingehen. V nennt beide Grenzen am Ende von §8.

### 2.9 (i) Prüferordner V

**[N]** `PYTHONSAFEPATH=1 sh run.sh` (Python 3.13.18, g++ 13.3.0, 4 Kerne, ohne `taskset`):
- Rückgabecode 0, Wandzeit 1 min 56,1 s.
- 26 von 26 Referenzen byteweise gleich.
- `sha256sum -c SHA256SUMS` ohne Abweichung.

Die fünf Gegenproben aus §10:
1. Ohne K4: `counter-k4.txt` mit 18 bzw. 106 bestehenden Hüllen. Der Zeuge hat in `independent.txt` Zuwachs 8 statt 10.
2. Ohne Keilmaske: `counter-normal.txt` mit 18 Signaturen bei D_N = 7 (verschiedene Y). Mit Maske gibt es bei Ziel 5 keine mit D_N ≥ 7.
3. Der r = 2-Träger: `independent.txt` mit sechs Typen, K4-Zuwachs 6, Kosten 5, d_in = (0,0,0,0,1,0,1), Verlust 5.
4. d = 0: Ränge 3/6, gegen f₃ = 5.
5. Die inverse Slotformel an 2 187 Tupeln.

Alle fünf sind vorhanden und zeigen, was V sagt. `independent.py` ist eine eigene Rangroutine, aber kein unabhängiger Nachbau der Suche. Die Suchvollständigkeit habe ich darum von Hand geprüft (§2.3).

### 2.10 (j) Satz DK — trägt mit Präzisierung

**[H] Herleitung.**
- Φ verschwindet auf V. Ihr Bild hat Dimension ≤ θ, also c ≤ 6θ.
- (1): Σ_f A⊗fU = A⊗N ⊂ U + A⊗C und U ⊂ A⊗N, also U + A⊗C = A⊗N′.
- L → (A⊗C)* ist injektiv.
- R_{f,a}(z) = f⊗z(a) liegt in L_C, mit Hebung f⊗Z(a).
- Hebungsspalten g_d, und g(R_{f,a}z) = g(z)(a)·f.
- Kern von D → G/I gleich Klassen mit Vertreter in Σ(U), weil Ann Ann U = U.
- Die Zerlegung (DK) und dim U_core = 3(c+q) − l, weil L genau der Annullator von U_core in (A⊗N_core)* ist.
- Die Kette 3c + 3q − l ≤ 3c + 8l ≤ 27c ≤ 162θ.

**Präzisierung.** Damit ε_iN_b ∈ A⊗C gilt, muss man festhalten: Φ von einem einzelnen Farbpfad eines Ω ist λ_c·(ℓ_c∧ℰ(ρ_c)) = W_c(b), der **ungewichtete** Keil (KV: ℓ_c∧ℰ(ρ_c) = ε_cW_c). Darum liegen die Koeffizienten von ε₀W_c und ε₁W_c, also auch von ε₂W_c, in C. N_b ist binär-linear in W₀, W₁. Mit „Keil ∘ (id⊗ℰ)“ in DK §1 ist genau das gemeint. Es sollte aber ausgeschrieben werden, denn mit gewichteten Keilen wäre die Aussage falsch.

### 2.11 (k) (VR), (2), (VP) und die Gegenprobe am 79er — trägt

**[H] (VR).** Die Hebung W_Q → R_K/S_K ist wohldefiniert, weil zwei Hebungen sich um ⊕(F_ℓ ∩ K²) unterscheiden. Ein Rang-eins-Element von R_K ist ℓ⊗v mit v ∈ F_ℓ ∩ K², und deren Summen spannen S_K. Kern gleich π²W, Surjektivität aus der Rang-eins-Erzeugung von R.

**[H] (2).** R_K ∩ τ(E) = τ(A⊗K), weil τ injektiv ist. Dann gilt dim R_K = dim Π(R_K) + dim τ(A⊗K), ebenso für S_K. Die Differenz ist p + b. Mit dim W_Q = s_Q − r_Q folgt (2).

**[H] (VP).** S_K + ⟨2b Rang-eins-Summanden⟩ ist rang-eins-erzeugt in (A⊕A)⊗(K⊕K) und enthält τ(A⊗K). Daraus folgt R₂(dim K) ≤ dim S_K + 2b und dann (VP). (3) ist (VP) mit r = 5m − s umgestellt.

**[N] 79er.** `catalogue.txt` zeigt bei allen 373 Teilräumen des 79ers p = 0 und b − p − (r_Q − 5dim Q) ≥ 1. Für den Zeugen gilt b = 1, p = 0 und Rang des reinen Kerns 63. Damit ist 79 = 15 + 64. Die Ungleichung (VP) mit R₂(13) ≤ 65 passt. 84er und 89er geben ebenfalls je 373 Schnitte, HK7 und HK8 je einen Schnitt mit H = 1. Die Aussage „Bildraumabspaltung spaltet nicht additiv ab“ ist durch den konkreten Zeugen belegt.

Hinweis zur Wortwahl: DK nennt diese Aussage in der Ergebnistafel „widerlegt“. Das ist eines der fünf Statuswörter, und den Status setzt in diesem Bereich nur Justus. Als Beschreibung des Gegenbeispiels ist es sachlich richtig.

### 2.12 (l) SP19 und die Bilanz §3.1 — trägt mit Präzisierung

**[H] Aufbau.**
- π = (id⊗s₀)ℰ richtet alles aus, weil s₀ den Keilraum C tötet. Ein Ω hat den Pfad (νp⊗p, νq⊗q, ν(p+q)⊗(p+q)) mit binärem ν.
- Farbe 0 enthält S ⊕ 0 ⊕ 0, also V_Q = S ⊕ (V_Q ∩ (0 ⊕ S ⊕ S)) und r_Q = 15 + d.
- Die Graphstufe: Kantenvektoren als Inzidenzvektoren bei d ≤ 5, Blöcke vollständig bipartit, Dimension a + b bzw. a_i + b_i − 1, Zyklenraum aus Rechtecken.
- Bei d ≤ 3 gibt es nur die Formen (1,1), (1,2) und (2,2) mit Schiefrang ≤ 2.

**[N] Eigene Nachrechnung** (Anhang A, unabhängig von `price.py`). Ich habe alle Teilräume T ⊂ S ⊕ S aufgezählt, die von Paarvektoren (s(q), s(r)) erzeugt werden, und für jedes T den Rang des Schiefkerns berechnet:

| d | verschiedene Räume | größter Schiefkern |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 63 | 0 |
| 2 | 1 855 | 1 |
| 3 | 32 753 | 2 |
| 4 | 377 321 | 3 |

Damit ist r_Q ≥ 19 bestätigt, und 3 wird erst bei d = 4 erreicht.

**Präzisierung 1 (Zählangabe).** DK §3 nennt „1, 63, 2116, 48454 Räume“. Das sind Zählungen von **Basen**, nicht von Räumen. `core.basis` erzeugt eine Pivotbasis ohne Rückreduktion, und `price.py` sammelt diese Tupel als Schlüssel. Derselbe Raum erscheint dann mehrfach. Die richtigen Zahlen sind 1 855 und 32 753. Die Maxima 0, 0, 1, 2 und damit SP19 ändern sich nicht. Auch die Histogrammzahlen in `price.txt` zählen Basen.

**[H] §3.1.**
- χ ≥ 2: Die beiden Y-Kopien geben je eine Relation Σ_P (P,·)⊗(·,w_P) = 0 in getrennten Fasern, nach π nicht null.
- Aus (2) und (3) folgt s_Q ≥ 2r_Q − 15 + s + χ, bei s = 1 also 18 + 2d.
- Ich habe alle Blockformen mit d = 4 und d = 5 durchgesehen. Schiefrang 3 erreichen nur der Nullblock (2,2) bei d = 4 sowie (2,3), (3,2) und Nullblock (2,2) mit Block (1,1) bei d = 5. Der letzte hat s_Q ≤ 27 < 28 und fällt nur durch χ ≥ 2. Das stimmt mit `shapes.txt` und der Gegenprobe ohne χ überein.
- Die Folgerungen zu b = 5, p = 0, vier bzw. sechs Rahmen und den Fehlpunkten (vier bzw. sechs Summen q_i + r_j; fehlende Richtung q₁ + q₂) habe ich nachgerechnet.

**Präzisierung 2.** Die Sätze „zwei volle Farben ⇒ r_Q ≥ 23“ und „drei volle Farben ⇒ r_Q = 27“ sind in DK nur skizziert. Den zweiten (9 + 18) habe ich nachgerechnet, den ersten nicht. Beide werden im Bericht nicht weiter benutzt.

### 2.13 (m) Pilot zur gemeinsamen Keilrichtung — trägt mit Präzisierung

**[H] Rahmen.**
- C = ⟨ε₀γ, ε₁γ⟩ hat Dimension 2.
- U/(U ∩ A⊗C) ≅ A⊗(N′/C) folgt aus (1). Die F-Spanne modulo Fγ geben v ≥ 3.
- A⊗α ⊂ U ∩ A⊗C (PR⁺, α ∈ C) gibt 3v + 3 ≤ m − k₂ ≤ 14, also v = 3 und dim N = 5.
- t_U = 15 − (m − k₂).
- L_C ⊂ A*⊗ann_C(α) mit Dimension 3, und q ≤ 3.

**[N] Tafel §5.2.** Die Zeilen `colors … maxcap` in `ref/lift.txt` geben genau die Tafel. Die Zählungen 3 + 765 + 32 385 + 291 465, nach reiner Erzeugung 3 + 84 + 2 814 + 77 574, ergeben am Ende 2 bzw. 1 Markierung. `verify.txt` bestätigt Rang 50 und Kapazität 6, 6, 5 der drei t_U = 3-Modelle und die drei t_U = 2, q = 0-Modelle.

**[H] Anwendung auf H6 bei k₂ = 2.** Bei m = 14 ist t_U = 3.
- Verschiedene Nullfarben haben Kapazität 5, also 17 − κ ≤ 5, κ ≥ 12 und r ≤ k ≤ 1.
- Gleiche Nullfarben haben Kapazität 6, also κ ≥ 11 und r ≤ 1 + k.
- Bei κ ≤ 12 bleibt für r ≥ 2 nur (κ, k, r) = (11, 1, 2) mit sechs Aktiven.

Die Rechnung stimmt. Sie braucht nur r ≤ 12 − κ + k (ORR Lemma Z (3)) und κ ≤ 12, nicht die Fallunterscheidung I/II.

**[N] Punktkopplung.** `pointjoin.txt`: In beiden Modellen mit gleichen Nullfarben bleibt bei Ziel 6 höchstens D_N = 5, nur mit d = (1,1,1,0,0,0,2). Ohne die Gleichheitsrelationen gibt `jointcore.txt` D_N ≤ 6.

**Präzisierungen.**
1. Alles gilt nur in der Unterklasse: zwei Y-Referenzen, beide Keile nicht null, verschiedene Normalen, **exakt derselbe** γ, α ∈ C, Auswertungsrang 12, Mindestkapazität 5. DK §5 sagt das („in dieser Unterklasse“). Die Kopfzeile der Ergebnistafel („Für H6 mit k₂ = 2 fällt damit r = 3“) muss diesen Zusatz tragen. Nicht erfasst sind F-abhängige, nicht gleiche γ, α ∉ C (dort SP19) und α = 0.
2. „r = 0, 1 fallen aus dem vorangehenden Bericht“: r = 1 fällt nur in Fall II (SR1), r = 0 und r = 1 in Fall I nur bedingt über NR. Für die Aussage über r ≥ 2 wird das nicht gebraucht.
3. DK §4 sagt, die Punktfunktional-Herleitung „ersetze“ die von ZK. Das gilt nur für die Folgerung D_N ≥ 3Σ dim J_P und j ≤ m − Σ dim J_P. Die **Existenz** eines J_P ≠ 0 liefert §4 nicht. Die kommt in ZK aus dem dualen Schnitt und im Pilot aus der Rechnung.

### 2.14 (n) Prüferordner DK

**[N]** `PYTHONSAFEPATH=1 sh run.sh`: Rückgabecode 0, Wandzeit 14,7 s, 8 von 8 Referenzen byteweise gleich, `sha256sum -c SHA256SUMS` ohne Abweichung.

Die beiden Gegenproben stehen in den Referenzen:
- 79er gegen Rangadditivität: `catalogue.txt`, Zeile „counterexample to splitting“.
- d = 5 ohne χ: `shapes.txt`.

Zur Raumzählung in `price.txt` siehe §2.12.

## 3. Übernahmen aus den Opus-Berichten

| Eingang | Wo in V/DK | Befund |
|---|---|---|
| ORR Lemma Z (1)–(4), r ≤ 12 − rank T, M₀ ⊂ V_r | V §2.1, §4, §6; DK §5.2 | richtig. V benutzt zusätzlich S_P auf W ∖ M₀; das ist eine zulässige Erweiterung (§2.2) |
| ORR Lemma G (1)–(3), K_loc, e | V §2.1, §4, §6 | richtig; dim K_loc = Tot − k und dim K/K_loc = e stimmen |
| ORR Lemma T′, Satz 4, csp.cpp | V §3 Stufe A | richtig; relmin 6 → 7 ist durch PR⁺ (statt AGU Hilfssatz 2) gedeckt; Hüllentafeln mit dem Original gleich (§2.3) |
| OFZ §6 (82 offen, 5 mit r = 1) | V §4 | richtig; alle fünf liegen in Fall II |
| OAX (alle Zeilen θ = 2, Tupel (0,1,1), π′ = 2) | V §9 | richtig eingeordnet |
| OBU Lemma A (gesättigte Gruppen ausgerichtet) | V §2 (PR⁺ „Ausrichtung reiner Gruppen“) | richtig |
| ONB (k_H ≥ 12 − u, k ≤ 2 + u, κ₀ ≤ 12/14/15) | V §1, §2 | richtig; κ ≤ 12 bei ρ′ = 1 braucht zusätzlich OUNb §4 (κ₀ = 13, 14 aus), wie ORR (E5′) |
| KV, KM, KM.1 | V §2.1, §8; DK §1 | richtig; Δ_f in DK ist der Spann der wirklichen ε_{c(b)}N_b wie in KM.1 |

## 4. Teil 2: Was sich ergibt (vermutet)

**[V] 1. Punktfunktionale als Slotschranke im inversen Slottest.** Gibt es ein J_P ≠ 0 (ZK bei t_U = 5, Pilot bei t_U = 3), so tötet λ ∈ J_P ganz X_in und alle reinen Gruppen außerhalb P. Weil die reinen Gruppen X erzeugen, ist λ auf einem Slotvektor an P nicht null. Also gilt s′_P ≥ dim J_P an jedem solchen Punkt. Zugleich gilt d_n ≥ dim J_P für die drei Normalen durch P (DK §4). Das sind zwei ganzzahlige Zusatzbedingungen für die Formel s′_P = ½ Σ c_n − s′ aus V §6.1. Kostenlos einzubauen wären sie in `eqslot` für die 110 Gleichheitshüllen bei κ = 7, t = 2, und in den einen Rest (11, 1, 2) des Pilots, dort mit P = P* = 4 und d = (1,1,1,0,0,0,2). Ob J_P in der Gleichheitslage von κ = 7 ohne ZK-Voraussetzung existiert, ist offen. Gesucht wäre eine Aussage „D_N = 5 mit d_n ≥ 1 auf den drei Normalen durch einen Punkt ⇒ J_P ≠ 0“.

**[V] 2. Ein spaltenfreier Codewort-Inzidenztest für k = 1 bei r = 2.** Bei r = 2 ist D_col klein, und Stufe D wird gelockert (Restbudget ≥ 3). Das Wort M ∈ ker T vom Gewicht ≥ 9 lässt sich aber ohne Spalten fassen:
- Alle Werte a_i, b_i, a_i + b_i sind nicht null. Darum schneidet supp M jede der 21 Gruppen in 0 oder mindestens 2 Elementen.
- Nach Lemma L (OPR) ist D_{c,Q} auf (A/Q)⊗⟨M|_{(c,Q)}⟩ injektiv. Darum liegen die Elemente von supp M in jeder getroffenen Gruppe auf **mindestens zwei verschiedenen Geraden** durch Q.

Bei κ = 9, 10, 11 mit höchstens zwei Inaktiven außerhalb des Trägers ist das eine reine Inzidenzbedingung an die Liniendaten (p_i, q_i) aus F₂³. Sie hängt nicht von m ab und ist endlich und klein. Zusammen mit K4 auf den M-Zeilen könnte sie die offenen k = 1-Klassen bei r = 2 (κ = 9, 10, 11) und den Pilotrest (11, 1, 2) direkt treffen. Ich habe nicht gerechnet, ob solche Geradenmengen existieren.

**[V] 3. Die Lücke zwischen ZK und Pilot.** ZK braucht F-unabhängige γ₁, γ₂, der Pilot gleiche γ. Dazwischen liegt γ₂ = a(z)γ₁ mit a ∉ F₂. Dort ist c = dim₂⟨ε_cγ_i⟩ ∈ {3, 4}, und DK gibt mit l ≤ 3c und q ≤ dim N′/C weiterhin ein endliches Kernmodell unabhängig von m. Ich vermute, dass `prepare.py` und `lift.cpp` mit C der Dimension 3 bzw. 4 und denselben Ankern, Schlüsseln und Tests ohne neue Theorie laufen. Dann wäre der ganze Zwei-Y-Zweig mit zwei nichtnulligen Keilen und verschiedenen Normalen bei m = 14 in drei endliche Rechnungen zerlegt: F-unabhängig (ZK), F-abhängig (DK mit c = 3, 4), gleich (Pilot). Prüfen müsste man vorher, wie viele binäre Richtungen ε_c·a(z)γ₁ für die tatsächlich möglichen a(z) entstehen. DK §6 Priorität 2 nennt das schon, aber noch ohne diese Zerlegung des Rests (0, 1, 1), π′ = 2.

## 5. Grenzen

- Kein Lean, keine neuen Programme im Repo. Das Prüfskript in Anhang A steht nur in diesem Bericht.
- Nicht neu hergeleitet: Satz D, Lemma S mit den Werten f_j, Satz K(A,B), die Abschlussroutine C aus NR (dafür GNR), KW, die Rechnungen zu I bis IV, die Übertragung von SR1 auf m = 13.
- Die Suchprogramme `fano.cpp`, `support.cpp`, `closure.py` und `lift.cpp` habe ich nicht unabhängig nachgebaut. `support.cpp` habe ich ganz gelesen. Den Hüllenteil von `fano.cpp` habe ich gegen das Original `csp.cpp` laufen lassen. `closure.py` und `lift.cpp` habe ich nur über die Ausgaben geprüft.
- `versuche/` habe ich nicht gelesen. Ich habe keinen eigenen Ansatz begonnen.

## 6. Offenlegung und Verbrauch

- Gelesen: wie in §1. `LOG.md`, `pruefvermerke/` und `archiv/` nicht.
- Keine Subagenten, keine Fremdmodelle.
- Rechenzeit: zwei Läufe `run.sh` (2 min und 15 s), `csp.cpp` vier Läufe (zusammen unter 30 s), `support.cpp` ohne Budget (4 s), Anhang A (etwa 1 min). Jeder Block unter 30 Minuten.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.

## Anhang A: Prüfskript zur SP19-Graphschranke

Aufruf `python3 -I sp19.py`. Zählt die Teilräume von S ⊕ S, die von Paarvektoren erzeugt werden, als Mengen, also ohne Mehrfachzählung, bis Dimension 4. Ausgabe wie in §2.12.

```python
def sq(p):
    v=0
    for i in range(3):
        for j in range(i,3):
            if (p>>i&1) and (p>>j&1): v|=1<<(i*3+j)
    return v
def wedge(q,r):
    w=0
    for k,(i,j) in enumerate(((0,1),(0,2),(1,2))):
        if ((q>>i&1)&(r>>j&1))^((q>>j&1)&(r>>i&1)): w|=1<<k
    return w
def add(B,x):
    for b in B: x=min(x,x^b)
    return sorted(B+[x],reverse=True) if x else B
edges=[(q,r) for q in range(8) for r in range(8) if (q,r)!=(0,0)]
vec={e:sq(e[0])|(sq(e[1])<<9) for e in edges}
gens=sorted(set(vec.values()))
spaces={0:[frozenset([0])]}
for d in range(1,5):
    new=set()
    for S in spaces[d-1]:
        for g in gens:
            if g not in S: new.add(frozenset(S|{x^g for x in S}))
    spaces[d]=list(new)
for d in range(5):
    mx=0
    for T in spaces[d]:
        E=[e for e in edges if vec[e] in T]
        B=[];P=[]
        for e in E: B=add(B,vec[e]|(wedge(*e)<<18)); P=add(P,vec[e])
        mx=max(mx,len(B)-len(P))
    print('d',d,'spaces',len(spaces[d]),'max skew kernel',mx)
```
