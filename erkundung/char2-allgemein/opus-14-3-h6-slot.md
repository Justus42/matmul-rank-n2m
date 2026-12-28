Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1: Satz Q bei j = 10 und der Fall (12, 1, 12)

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-slot.md` (Auftragsnummer `opus-14-3-h6-slot`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-slot/`. Gescheiterte Ansätze: `versuche/V-OH6SL-h6-slot.md`.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Jeder Ausschluss gilt relativ zu den Eingängen in §2.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OGL = `opus-14-3-h6-gleichheit.md` (mein Vorbericht: Lemma E, Satz Q, Lemma A, `quot.cpp`, `verify.py`, Restregister mit 111 Zeilen)
- ORR = `opus-14-3-h6-rho-eins-rest.md` (Fallliste, Lemma G, Lemma Z)
- OST = `opus-14-3-h6-saettigt.md` (Satz 1, Brent-Test, ψ, Y-Tabelle)
- FBA = `erkundung/a10-a12/fable-beweisarchitektur.md` §3 (Lemma S)

**Nicht gegengelesen** sind OGL, ORR und OST. Antigravity liest den u = 0-Strang derzeit gegen (`auftrag-antigravity-gegenlesung-h6-opus.md`, darunter OGL §3 und Satz Q). Ein Ergebnis liegt auf `main` noch nicht vor. Ändert die Gegenlesung einen Eingang, gilt sie.

## 1. Ergebnis

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| **Satz Q bei j = 10, mit Lemma A** (§4.2) | **Keine** der 85 018 Slotkonfigurationen (Bahnen unter GL₃ × GL₄, Fall I und II) besteht. | [N] | Satz Q, Lemma E, Lemma A (OGL) |
| **Satz Q bei j = 10, ohne Lemma A** (§4.3) | Auch von den 181 000 Bahnen ohne die Bedingung von Lemma A besteht **keine**. Das Ergebnis hängt also nicht an Lemma A. | [N] | Satz Q, Lemma E (OGL) |
| Neues Verfahren (§3) | Aufzählung in GL₄-Normalform, kanonische Form unter GL₃ × GL₄, Test mit Zählschranke. Bei d = 1, 2, 3 gleiche Bahnen, Überlebende und besten Spanne wie `quot.cpp`, bei d = 3 in 1,6 s statt 4½ min. | [H], [N] | – |
| **Restregister** (§5) | Die 9 Zeilen mit slackS = 0 und j = 10 fallen weg, darunter **(11, 1, 10)**. Offen bleiben 102 statt 111 Zeilen. | [H], [N] | Satz Q, Lemma E, die Fallliste von ORR |
| (12, 1, 12) (§6) | Nicht geschlossen. Drei Ansätze ohne Fortschritt, Hängestelle benannt. | [H] | – |
| Bestehende j = 12/13-Konfigurationen | Nicht geprüft: Es gibt kein Werkzeug, das A⊗X_in mitnimmt (§6). | – | – |

**Offen bei r = 0:** nur noch (12, 1, 12).

## 2. Eingänge

Rahmen wie in OGL §2: u = 0, ρ′ = 1, A = F₂³, X = F₂¹⁴, V = B ⊕ D mit dim B = 25, zwei Y-Referenzen, |Ω| = 17. [Ü]

- (E1) **Lemma S** (FBA §3; Werte nach `opus-14-3-kappa.md` E6 mit (IH₁₄)): f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27. [Ü]
- (E2) **Lemma E und Satz Q** aus OGL §§3–4. Bei j = 10 heißt das [Ü, eigener Vorbericht, nicht gegengelesen]:
  - Q̄ = X/X_in hat die Dimension 4, s_B = dim φ(B) = 25 − 19 = 6;
  - Σ dim Ŝ_{c,P} ≤ 6 in Fall I und ≤ 7 in Fall II;
  - Σ Ŝ = Q̄;
  - (LS): dim(φ(V) ∩ (A⊗Q′)³) ≤ f_{10+dim Q′} − f₁₀, also ≤ 2, 3, 5, 8 für dim Q′ = 1, 2, 3, 4;
  - [Y₁], [Y₂] unabhängig modulo φ(B);
  - (BR): Die ē aller Lösungen von (L) spannen (A⊗Q̄)/φ_E(B^E) auf.
- (E3) **Lemma A** aus OGL §5.3: Liegt bei j = 10 ein x̄ ≠ 0 in zwei verschiedenen Slotgruppen, so ist die Lage ausgeschlossen. [Ü, eigener Vorbericht, nicht gegengelesen.]
  - Den Beweis habe ich für diesen Bericht noch einmal gelesen [H]. Er braucht Lemma S bei j = 11, ker(G′ → B) = ⟨w⟩ mit der Punktrelation in Farbe 0, b′_in = f₁₀ + 1 (Fall I) bzw. f₁₀ (Fall II) und das Ergebnis von OGL bei j = 11 (426 Bahnen, keine besteht, mit Fall II).
  - Die Gleichung Σ_g dim(W′_g ∩ U) = Σ_g dim(W′_g ∩ X_in) + m mit U = X_in + ⟨x⟩ und m Slotgruppen, die x̄ enthalten, ist dabei genau: dim(W′_g ∩ U) − dim(W′_g ∩ X_in) = dim(Ŝ_g ∩ ⟨x̄⟩).
  - Antigravitys Gegenleseauftrag nennt OGL §3 und Satz Q, nicht ausdrücklich §5.3. Deshalb rechne ich j = 10 zusätzlich ohne Lemma A (§4.3).
- (E4) **Fallliste und Restregister** von ORR und OGL (`../opus-14-3-h6-gleichheit/ref/register.txt`). [Ü, nicht gegengelesen]

Die Y-Tabelle, ψ und die Schlüsselmenge (p, q, t) mit p ≠ q und t ∈ {1, 2, 3} übernehme ich aus OST §4.2 über OGL [Ü]. Die Testfunktion von `quot.cpp` ist in `slot.cpp` wörtlich übernommen (Option `quottest`) und dient als Gegenprobe (§4.4).

## 3. Verfahren

Programm `src/slot.cpp`. Bedingungen wie in `quot.cpp` (OGL §5.1). Neu sind drei Teile.

### 3.1 Aufzählung in GL(Q̄)-Normalform

**[H] Lemma N.** Jede Slotkonfiguration mit Σ Ŝ = Q̄ ist unter GL(Q̄) zu einer Konfiguration in Normalform äquivalent. Normalform heißt: Man geht die 21 Gruppen in fester Reihenfolge durch, mit C = ⟨e₀, …, e_{k−1}⟩ dem Spann der bisherigen Slots. Jeder Slot S, der C vergrößert, ist (S ∩ C) ⊕ ⟨e_k, …, e_{k+t−1}⟩ mit t = dim(S + C) − dim C.

*Beweis.* Wähle beim Durchgang für jeden vergrößernden Slot S Vektoren in S, die modulo C unabhängig sind und zusammen mit C den Raum S + C aufspannen. Sie werden die nächsten Basisvektoren. In dieser Basis hat jeder vergrößernde Slot die genannte Form, und die übrigen Slots liegen im bisherigen Spann. ∎

Die Tiefensuche wählt für jede Gruppe nur Slots in Normalform. Sie schneidet ab bei:
- Σ dim > s_B + extra;
- dim φ(B) > s_B;
- mehr als `extra` Abhängigkeiten;
- (LS) für φ(B) allein (monoton, wie in `quot.cpp`);
- zu wenig Restbudget, um Q̄ noch aufzuspannen;
- mit Option `disj` (Lemma A): ein Vektor ≠ 0 in zwei Slots.

### 3.2 Kanonische Form

**[H]** Die kanonische Form einer Konfiguration ist das lexikographische Minimum über alle g ∈ GL₃ und alle Basiswahlen nach Lemma N (alle angepassten Basen). Die Menge der Normalformen in der Bahn hängt nur von der Bahn ab. Ihr Minimum ist also eine Bahninvariante, und es liegt in der Bahn.

Beschleunigung: Die Indizes der Teilräume sind zuerst nach Dimension geordnet. Daher hat die kanonische Form die kleinste Dimensionsfolge, und nur die g ∈ GL₃ mit kleinster Dimensionsfolge werden weiter verfolgt.

### 3.3 Test

**[H]** Für jede Y-Form (P₁, n₁, P₂, n₂) und jeden Schlüssel κ ist die Lösungsmenge von (L) ein linearer Raum G_κ in (x̄, ȳ, ū). Seine Projektion auf ū heißt U_κ. Es gilt

  S(ū) = Σ_{κ : ū ∈ U_κ} (⟨e_κ(ū)⟩ + M_κ),  M_κ = e(G_κ ∩ {ū = 0}).

Das Programm rechnet:
1. **Hälften:** Für jede Hälfte (P, n, ā, b̄) die Unabhängigkeit modulo φ(B) und (LS) für φ(B) + ⟨Y⟩. Beides ist für das Paar notwendig.
2. **Zählschranke:** Es läuft durch alle Elemente aller U_κ und zählt für jedes ū mit zulässigen Hälften N(ū) = Σ_{κ ∋ ū} ([e_κ(ū) ≠ 0] + dim M_κ) ≥ dim S(ū).
3. **Genaue Rechnung:** Nur wo N(ū) ≥ tdim, wird S(ū) genau gerechnet. Besteht (BR), folgen die Paar-Unabhängigkeit und (LS) für φ(V).

Weitere Beschleunigungen:
- Der (x̄, ȳ)-Teil der Elimination hängt nicht von der Y-Form ab und wird je Schlüssel einmal gerechnet. Die Spalten der Y-Hälften kommen aus Tabellen.
- Vertauschen von Y₁ und Y₂ (mit t₁ ↔ t₂) bildet den Test auf sich ab. Gerechnet werden nur Formen mit (P₁, n₁) ≤ (P₂, n₂).

**[H] Vollständigkeit.**
- Jede Lage liefert nach Satz Q eine Slotkonfiguration, eine Y-Form und ein ū, die alle Prüfungen bestehen.
- Lemma N und die kanonische Form erfassen jede Bahn. Die Schnitte der Tiefensuche sind notwendige Bedingungen.
- Die Zählschranke ist eine obere Schranke für dim S(ū).
- Die Vertauschung ist eine Symmetrie des Tests.

## 4. Rechnung

### 4.1 Gegenproben an d = 1, 2, 3

**[N]** (alle in `run.sh`):
- `slot.cpp` findet 3, 129 und 426 Bahnen, davon bestehen 3, 65 und 0. Das sind dieselben Zahlen wie bei `quot.cpp` (OGL §5.2).
- Mit Option `allu` (bester Spann über alle ū, genau gerechnet) stimmen die Verteilungen des besten Spanns mit den Referenzen von `quot.cpp` überein, bei d = 3 also 66, 351 und 3 Bahnen mit 2, 3 und 4 von 5 und 6 Bahnen mit 2 von 6.
- `verify.py` aus OGL bestätigt alle 65 bestehenden Konfigurationen von `slot.cpp` bei d = 2.
- Bei d = 3 ändert Lemma A die Bahnen nicht: wieder 426. Das passt dazu, dass dort f₁₂ − f₁₁ = 1 jeden doppelten Punkt schon über (LS) verbietet.

### 4.2 j = 10 mit Lemma A

**[N]** `slot 4 1 disj` (d = 4, Fall I und II, Lemma A):

| Größe | Wert |
|---|---|
| Normalformen | 19 579 899 |
| Bahnen | **85 018**: 84 997 mit Σ dim Ŝ = 6, 21 mit Σ dim Ŝ = 7 (Fall II mit einer Abhängigkeit) |
| Dimensionstypen der Slots | (1,1,1,1,1,1): 62 788; (2,1,1,1,1): 20 862; (2,2,1,1): 1 047; (3,1,1,1): 270; (2,2,2): 30; (1⁷): 18; (2,1,1,1,1,1): 3 |
| Zieldimension tdim | 6 bei 83 753, 7 bei 1 263, 8 bei 2 Bahnen |
| Y-Formen nach Hälften-Filter | 19 639 158, davon 5 905 569 mit vollem Gesamtspann |
| ū mit Zählschranke ≥ tdim | 218 930 (genau gerechnet) |
| ū, an denen die Zählschranke abschneidet | 24 538 645 759 |
| **bestehen** | **0** |

Wandzeit etwa 4 min für die Aufzählung und 2 × 12 min für den Test auf zwei Kernen.

Der beste Spann ist in der Ausgabe nur über die genau gerechneten ū genommen, also eine untere Schranke für das Maximum. Am höchsten ist er bei 36 Bahnen mit 4 von 6. Eine volle Rechnung über alle ū (`allu`) für die Bahn 2560 ergibt 5 von 6. Das ū dazu verletzt aber (LS) (§4.4).

**[H]+[N] Folgerung.** Satz Q schließt jede Lage mit slackS = 0 und j = 10 aus, relativ zu Lemma E, Satz Q und Lemma A. §4.3 nimmt Lemma A heraus.

### 4.3 j = 10 ohne Lemma A

**[N]** `slot 4 1` ohne `disj` (Befehlsfolge in `README.md`, nicht in `run.sh`):

| Größe | Wert |
|---|---|
| Normalformen | 43 352 411 |
| Bahnen | **181 000**: 85 018 ohne gemeinsamen Punkt zweier Slots, 95 982 mit einem solchen Punkt (86 253 mit Σ dim Ŝ = 6, 9 729 mit Σ dim Ŝ = 7) |
| Zieldimension tdim | 6 bei 169 187, 7 bei 11 757, 8 bei 56 Bahnen |
| Y-Formen nach Hälften-Filter | 41 811 000, davon 11 619 471 mit vollem Gesamtspann |
| ū mit Zählschranke ≥ tdim | 219 458 |
| ū, an denen die Zählschranke abschneidet | 29 907 062 482 |
| **bestehen** | **0** |

Wandzeit: Aufzählung etwa 12 min, Test in vier Teilen zu 10–12½ min, je zwei gleichzeitig. Jeder Block lag unter 30 Minuten.

**[N] Abgleich.** Die 85 018 Vertreter des Laufs mit Lemma A sind genau die Vertreter dieses Laufs ohne gemeinsamen Punkt (Vergleich der beiden Vertreterdateien, Zeile für Zeile). Das prüft die Aufzählung mit Lemma A gegen die ohne.

**[H]+[N] Folgerung.** Satz Q schließt jede Lage mit slackS = 0 und j = 10 aus, **relativ zu Lemma E und Satz Q allein**. Lemma A ist für j = 10 nicht nötig. Es beschleunigt die Rechnung nur (85 018 statt 181 000 Bahnen).

### 4.4 Gegenproben bei d = 4

**[N]** (alle in `run.sh`, außer wo vermerkt):
1. **Alter Test wörtlich:** Für die Bahnen 0 und 2560 gibt die wörtlich übernommene Testfunktion von `quot.cpp` (Option `quottest`, je etwa 40 s) denselben besten Spann wie der neue Test mit `allu`: 3 von 6 bzw. 5 von 6. Keine der beiden besteht.
2. **Zweite Umsetzung:** `verify.py` aus OGL bestätigt für Bahn 2560 mit Y₁ = (P1, n1, ā = 9, b̄ = 9) und Y₂ = (P2, n1, ā = 10, b̄ = 10) den Spann 5 von 6 und die Verletzung von (LS) (nicht in `run.sh`).
3. **Verfälschte Bedingung:** Mit zwei Dimensionen Luft in (BR) (`slack=2`) besteht Bahn 2560 mit Y₁ = (P1, n1, 9, 9) und Y₂ = (P2, n1, 7, 10). `verify.py` findet dafür den Spann 4 von 6, die Unabhängigkeit und (LS). Mit der echten Bedingung fällt die Bahn.
4. **Kanonische Formen:** Jeder der 85 018 Vertreter ist seine eigene kanonische Form. Je ein zufälliges Bild unter GL₃ × GL₄ hat dieselbe kanonische Form. Bei d = 2 und 3 gilt das mit 20 bzw. 5 Bildern je Vertreter.
5. **Elimination:** Für jeden zweitausendsten Vertreter (und bei d = 2 für alle) stimmen die Räume U_κ mit einer vollen Elimination aller 6d Spalten überein (Option `checku`).
6. **Kontrolle ohne (BR):** Im Teil 0/2000 bestehen alle 43 Bahnen, wenn (BR) weggelassen wird. Die Hälften-Filter, (LS) und die Unabhängigkeit schließen also nichts aus. Es ist (BR), das ausschließt.
7. **Verfälschte Referenz** wird abgelehnt, `SHA256SUMS` über Quellen und Referenzen. Die Vertreterdatei (5 MB) liegt nicht im Repo. `run.sh` vergleicht ihre SHA-256-Summe mit `ref/r4_sha256.txt`.

**[H] Ein Fehler unterwegs.** In einer Zwischenfassung lief die Reduktion in `exact` in falscher Reihenfolge (steigende statt fallende Leitbits). Die Endergebnisse bei d = 2, 3 stimmten trotzdem. Gefunden habe ich den Fehler über die Gegenprobe 5 (Zählerabgleich). Die Fassung im Repo reduziert in fallender Reihenfolge, und alle Läufe in diesem Bericht stammen von ihr.

## 5. Neues Restregister

**[N]** `src/register.py` liest das Register von OGL und das Ergebnis von §4.2 (§4.3 gibt dasselbe ohne Lemma A). Ausgabe in `ref/register.txt`. Geschlossen sind die 9 Zeilen mit slackS = 0 und j = 10:

| κ₀ | k | r | Fall | j |
|---:|---:|---:|---|---:|
| 11 | 1 | 0 | I | 10 |
| 10 | 1 | 1 | I | 10 |
| 10 | 1 | 1 | II | 10 |
| 9 | 1 | 2 | I | 10 |
| 9 | 0 | 2 | II | 10 |
| 10 | 1 | 2 | II | 10 |
| 7 | 0 | 3 | I | 10 |
| 9 | 0 | 3 | II | 10 |
| 10 | 1 | 3 | II | 10 |

Offen bleiben 102 Zeilen:

| r | offene Zeilen | davon slackS = 0, j ∈ {12, 13} (Satz Q besteht) | slackS = 0, j ≤ 9 (Satz Q nicht gerechnet) | slackS > 0 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1: (12, 1, I, 12) | 0 | 0 |
| 1 | 9 | 4 | 1 | 4 |
| 2 | 33 | 5 | 4 | 24 |
| 3 | 59 | 4 | 10 | 45 |

**[H]** Satz Q bei j = 10 hängt nur an j (OGL §4). Deshalb fallen alle Zeilen mit j = 10 und slackS = 0 zugleich, für jedes r und beide Fälle.

## 6. Der Fall (12, 1, 12)

Lage (OGL §6): j = 12, d = 2, s_B = 3, Fall I, e = 0, also K = K_loc. 53 Slotbahnen bestehen Satz Q.

Drei Ansätze, alle ohne Fortschritt (Einzelheiten in `versuche/V-OH6SL-h6-slot.md`):

1. **[H] Lemma A bei j = 12.** Liegt x̄ in m ≥ 2 Slotgruppen, so ist dim B ∩ (A⊗U)³ ≥ f₁₂ + m ≥ f₁₃. Die Lage steigt nach j = 13 auf. Dort besteht Satz Q aber in allen 3 Konfigurationen. Kein Ausschluss.
2. **[H] Zahl der Aktiven.** 17 − κ₀ = 5 Vektoren ē_j, das Ziel hat höchstens die Dimension 4. Die Schranke greift nicht.
3. **[H] Dimensionszählung.** Aus OST Satz 1 und 42 = 25 + 12 + 5 folgt E = B^E ⊕ C_in ⊕ ⟨e₁, …, e₅⟩, direkt, mit dim C_in = 12. Mit s = dim φ_E(B^E) ergibt sich
   A⊗X_in = (B^E ∩ A⊗X_in) ⊕ C_in ⊕ L,  dim L = s − 1,
   wobei L von den Hebungen der Relationen zwischen φ_E(B^E) und den ē_j aufgespannt wird. Die Zählung (25 − s) + 12 + (s − 1) = 36 geht für jedes s auf. Ein Widerspruch müsste die X_in-Anteile der x_j, y_j kennen.

**Hängestelle (12, 1, 12):** Gebraucht wird ein Modell von A⊗X_in: B_in (Dimension 22) mit der Punktrelation, C_in mit K = K_loc und die X_in-Anteile der fünf Aktiven. Erst damit ist die Zerlegung aus Ansatz 3 prüfbar. Ein solches Werkzeug habe ich nicht gebaut. Deshalb habe ich auch nicht geprüft, ob es die bestehenden Konfigurationen bei j = 12 und 13 trifft.

## 7. Grenzen

- **Satz Q bei j = 10 ist eine vollständige Aufzählung, kein Beweis von Hand.** Die Vollständigkeit hängt an Lemma N, der kanonischen Form, der Zählschranke und der Kodierung von Y-Tabelle und ψ. Die Kodierung ist dieselbe wie in `quot.cpp`. Die Gegenproben in §4.1 und §4.4 prüfen die neuen Teile.
- **Eingänge:** Lemma E und Satz Q aus OGL (nicht gegengelesen; Gegenlesung durch Antigravity läuft), Lemma S mit den Werten f_j, die Fallliste von ORR (nicht gegengelesen) und Satz 1 aus OST. Lemma A (OGL §5.3) braucht nur der schnellere Lauf in §4.2. Der Lauf in §4.3 kommt ohne Lemma A aus.
- **Prüfumfang:** `run.sh` rechnet den Lauf mit Lemma A ganz nach. Der Lauf ohne Lemma A braucht mehr als 30 Minuten. Er ist durch Referenzen (`ref/d4nd_p*.txt`, `ref/r4nd_sha256.txt`) und die Befehlsfolge in `README.md` belegt, aber nicht in `run.sh`.
- **Abbruchregel:**
  - Teil 1 (j = 10): erledigt.
  - Teil 2 ((12, 1, 12)): drei Ansätze ohne Fortschritt, Hängestelle in §6.

## 8. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt g++ (C++17), python3 (nur Standardbibliothek, Aufruf mit `-I -B`), cmp, sed, awk und sha256sum. `verify.py` und die Referenzen von `quot.cpp` liest es aus `../opus-14-3-h6-gleichheit/`. Höchstens zwei Prozesse laufen gleichzeitig. Geschrieben wird nur in ein Verzeichnis von `mktemp -d`. Ablauf:

1. Vertreter bei d = 4 mit Lemma A, gegen `ref/enum4.txt` und `ref/r4_sha256.txt`. Parallel:
2. d = 1, 2, 3 gegen `ref/` und gegen die Referenzen von `quot.cpp`;
3. `verify.py` auf den 65 bestehenden Konfigurationen bei d = 2;
4. kanonische Formen bei d = 2, 3;
5. Elimination bei d = 2.
6. Test bei d = 4 in zwei Hälften gegen `ref/d4_p0.txt`, `ref/d4_p1.txt`, keine bestehende Konfiguration.
7. Wörtlicher Test von `quot.cpp` auf den Bahnen 0 und 2560.
8. Verfälschte Bedingung (`slack=2`) gegen `ref/slack2_rep2560.txt`, mit `verify.py`.
9. Kanonische Formen, Elimination und Kontrolle ohne (BR) bei d = 4.
10. Restregister gegen `ref/register.txt`, verfälschte Referenz, `SHA256SUMS`.

Der Lauf ohne Lemma A (§4.3) ist nicht in `run.sh`. Er braucht mehr als 30 Minuten und steht als eigene Befehlsfolge in `README.md`.

**[N]** Probelauf unter `sh` (dash): Rückgabecode 0, alle Prüfungen bestanden, 17 min 50 s Wandzeit (31 min CPU), während auf zwei weiteren Kernen andere Läufe liefen.

## 9. Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, der Auftrag, `versuche/V-OH6GL-h6-gleichheit.md`, OGL ganz mit `quot.cpp`, `verify.py`, `register.py`, `run.sh` und `ref/register.txt`, aus `auftrag-antigravity-gegenlesung-h6-opus.md` die Liste der Gegenlesung.
  - `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
- **Projektgedächtnis:** nichts geschrieben. Eingeblendet wurde nichts.
- **Verbrauch:** keine Subagenten, keine Fremdmodelle.
- **Rechenzeit:** etwa 6 Kernstunden.
  - Lauf mit Lemma A: zweimal voll (erster Lauf und Referenzlauf), je etwa 4 min Aufzählung und 2 × 12–17 min Test.
  - Lauf ohne Lemma A: zwei Aufzählungen zu 11½ bzw. 15 min (erste zur Größenschätzung, zweite mit Vertreterdatei), Test in vier Teilen zu 10–12½ min.
  - Ein Probelauf von `run.sh`.
  - Entwicklung: abgebrochene Größenschätzungen und Teilläufe (je unter 5 min), Profilläufe, Gegenproben mit `quottest` (je etwa 40 s).
  - Jeder Rechenblock lag unter 30 Minuten.
