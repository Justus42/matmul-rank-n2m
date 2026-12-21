Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: der Ausschluss von π′ = 1 im Profil 13.3

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-13-3-pi-eins.md` (Auftragsnummer `gegenlesung-13-3-pi-eins`).

**Lesestand:** Der Auftrag kam mit `afd4637` in den Zweig. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `4f9c1d0832e948911137ed234974dfc288aa0b35` (Merge von Pull Request #1884). An ihm habe ich gearbeitet.

**Gegenstand.** Die vier Berichte von ChatGPT unter `erkundung/moonshots/3213-fanokern/`:

- B1 = `chatgpt-straffe-kette-13-3.md`, Teil 2 (§§2.1–2.5),
- B2 = `chatgpt-13-3-pi-eins.md`,
- B3 = `chatgpt-13-3-pi-eins-rest.md`,
- B4 = `chatgpt-13-3-kappa-zehn.md`, §§1–5,

jeweils mit dem gleichnamigen Programmordner. Pfade unten sind relativ zu diesem Ordner.

**Belegarten.** *hergeleitet*: von mir nachvollzogen oder neu hergeleitet. *nachgerechnet*: mit einem eigenen Programm aus `gegenlesung-13-3-pi-eins/`. *reproduziert*: das mitgelieferte Programm selbst neu ausgeführt. *gelesen*: Programmtext gelesen, nicht neu geschrieben und nicht neu gerechnet. *übernommen*: Eingang, nach Auftrag nur auf den Anschluss angesehen. *vermutet*: ohne Beleg. Eine Kennzeichnung gilt bis zur nächsten.

**Urteilsstufen.** trägt / trägt mit Präzisierung / Lücke (benannt) / falsch (mit Gegenbeispiel). Wo ich einen Schritt nur gelesen, aber nicht bis ins Letzte nachvollzogen habe, steht das in der Begründung; dann ist „trägt“ ein Urteil nach Lesart.

---

## Kurzantwort

1. **Voller Lauf von `chatgpt-13-3-kappa-zehn/run.sh`** (reproduziert, §1). Alle 56 Geradenlastbahnen beider Zehnerzeilen, in Bereichen über `FIRST`/`LAST`, in zwei Rechenblöcken. Jeder Teillauf endet mit „Alle Ausgaben stimmen mit den beigelegten Referenzen überein.“; die `diff`-Vergleiche gegen `referenz/kappa8.txt`, `referenz/kappa9.txt`, `referenz/brent.txt` und `referenz/pi2.txt` sind leer. Kein Produktspann vom Rang 64, kein Brent-Kandidat.
2. **Kein Schritt ist falsch, keine Lücke mit Gegenbeispiel.** Die Fallunterscheidungen und Aufzählungen, die ich nachgezählt habe, sind vollständig: Punktlemma, Querkanal- und Kapazitätsbilanz mit allen Zeilen bei κ₀ = 9, 10, 11, Geradenlastbahnen, Rahmenkanonisierung, lokale Kernaufzählung, Rechtecktest, Eichfilter, Lift-Fallunterscheidung in B4.
3. **Präzisierungen** (keine ändert ein Ergebnis): P1 Auswertungsfilter in B1 §2.2 (Definition von 𝓔_v ausschreiben), P2 Übergabe an Teil 1 bei k₀ ≥ j + 1, P3 Blockdirektheit von B̄_e im Lemma B2 §3, P4 Rangargument im Geradenquotienten B2 §4, P5 die exakten Querdefizite 38/39 in `kappa.cpp`. Einzelheiten in §§2–5.
4. **Nach Lesart, nicht im Einzelnen nachvollzogen:** B1 §2.3 (Zwölfer-Einerkern, markierte Rechnung) und §2.4 (Lift bei j = 13), B3 §2 ab den 9.833.496 Ergänzungen (Programm `elf_opt.cpp` nur in Teilen gelesen), B3 §3 die fast gesättigten Varianten und der Viererquotient, B3 §5.1 ab den Dualblöcken und B3 §5.2 (Überlappungsfall). Dort habe ich die Herleitung gelesen und an den Stellen, die ich angefasst habe, nichts Falsches gefunden. Die Programme dazu hat der Begleitchat reproduziert; ich habe sie nicht unabhängig nachgerechnet.
5. **Gesamturteil (§8).** Unter den übernommenen Eingängen fällt π′ = 1 nach meiner Lesung: Der Schluss trägt mit den Präzisierungen P1–P5 an allen Stellen, die ich nachvollzogen habe, und B4 ist vollständig reproduziert. Offen im Sinn einer Gegenlesung bleiben die Teile aus Punkt 4; sie sind keine benannten Lücken, aber nicht von mir getragen.

---

## Teil 1: Urteile

### 1. Der volle Lauf von `chatgpt-13-3-kappa-zehn/run.sh`

**Reproduziert.** `run.sh` übersetzt `kappa.cpp`, rechnet für s = 8 (r = (7,8,8)) und s = 9 (r = (7,8,9)) die Bahnen `FIRST` bis `LAST`, vergleicht die Zeilen mit den passenden Zeilen der Referenz, dekodiert gegebenenfalls Treffer (`decode.py`), rechnet `pi2.py` und vergleicht auch diese Ausgaben. Mit `set -euo pipefail` bricht jede Abweichung den Lauf mit einem Exit-Code ungleich null ab. Ich habe `run.sh` unverändert mit `JOBS=1` in disjunkten Bereichen gestartet, je Rechenblock bis zu vier Bereiche nebeneinander (`gegenlesung-13-3-pi-eins/lauf-kappa-zehn.sh`). Die Bereiche überdecken 1–56; die Bahnen 57–96 haben eine Geradenlast über vier und werden im Programm vor jeder Rechnung übersprungen (§5).

| Block | Bereiche (`FIRST`–`LAST`) und Dauer in Sekunden | Ergebnis |
|---|---|---|
| 1 | 26 (249), 4 (1.060), 13 (694), 14 (472), 9–10 (858), 12 (672) | jeder Teillauf Exit-Code 0 mit Erfolgszeile |
| 2 | 8 (1.011), 23 (460), 11 (597), 2 (591), 21–22 (553), 1 (259), 3 (170), 24–25 (176), 15–20 (634), 6 (471), 7 (296), 5 (172), 27–56 (447) | jeder Teillauf Exit-Code 0 mit Erfolgszeile |

Jeder Teillauf gibt „Vollstaendig Brent-gepruefte 64er: 0“ aus; die Ausgaben außerhalb der Bahnzeilen (`pi2.py`, Brent-Zähler) sind in allen neunzehn Teilläufen zeichengleich (`gegenlesung-13-3-pi-eins/lauf-protokoll.txt`).

Die vollständigen Zeilen beider Fälle aus meinem Lauf liegen in `gegenlesung-13-3-pi-eins/lauf-kappa8.txt` und `lauf-kappa9.txt`; sie sind zeichengleich mit `referenz/kappa8.txt` und `referenz/kappa9.txt` (kontrolliert mit `cmp`). In allen 112 Zeilen sind die Zähler `lifts`, `geometry`, `active` und `full` null: Kein Kandidat kommt bis zum Aufbau von B. Der letzte Zähler, der in einzelnen Bahnen noch positiv ist, ist `raw` (1.406 bzw. 532 Datensätze nach der Raw-Prüfung, wie in B4 §5).

**Hergeleitet (zur Tabelle in B4 §5).** Die Spalte „Rang 15 in X/W₉“ (391.455.905 bzw. 458.212.660) ist größer als die Spalte „Lokale Dimensionsbudgets“ davor. Das ist kein Widerspruch: `pre15` zählt Kernpaare (R₇, R₈), `budgets` zählt Dimensionsverteilungen; zu einem Budget gehören viele Kernpaare. Die Tabelle ist also keine Trichterfolge, wie ihre Anordnung nahelegt. Die Zahlen selbst stimmen mit meinem Lauf überein.

### 2. B1, Teil 2: Paarzahl, inaktiver Kern, κ₀ ≤ 11

| Ort | Urteil | Begründung |
|---|---|---|
| §2.1 Rahmenidentitäten, y ≤ 50 | trägt (Anschluss) | **Übernommen**, richtig angeschlossen. Für den Zweig π′ = 1 wird aus §2.1 nur y = 50 − u − d_Ω − q_Ω ≤ 50 gebraucht: In der Paarbasis sind 48 Stellen Paarglieder, also höchstens zwei aktive Y. |
| §2.1 dim W = dim M, β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 | für π′ = 1 nicht tragend | **Hergeleitet** habe ich nur die Arithmetik: ε = 2(26 − u − d_Ω) − (50 − u − d_Ω − q_Ω) = 2 − u − d_Ω + q_Ω und (y − 3ε)/2 = 22 + u + d_Ω − 2q_Ω. Die Schritte 1–3 zu dim W = dim M (Eigenblöcke, Zeilenrang je Block) habe ich gelesen, aber nicht vollständig nachvollzogen. Sie begrenzen π′ ≤ 5 und gehören nicht zum Gegenstand. |
| §2.2 Ungleichungen r_c ≥ ⌈k₀/2⌉, Σr_c ≤ min(25 − π′, 3j − k₀, f_j), b ≥ k₀ − D + j | trägt | **Hergeleitet.** r_c ≥ ⌈k₀/2⌉ folgt aus q ≤ ⌊n/2⌋ je Punkt-Farb-Gruppe (Beweis in B2 §4, s. u.). b ≥ k₀ − D + j: Die universelle Rechtsform hat 2k₀ Variable und 3k₀ − D lokale Relationen, von denen genau b über die drei Farben abhängen; ihre Breite D + b − k₀ muss mindestens j sein. 3j − k₀ und f_j sind Lemma S (übernommen). |
| §2.2 7b ≤ 3k₀ − D, 6b ≤ 2k₀ − j | trägt mit Präzisierung | **Hergeleitet.** Beide stammen aus Teil 1 (Nichtauslassung: eine Nichtnullrelation lässt höchstens eine Fano-Gerade aus). Der Beweis dort benutzt nur die Unabhängigkeit der Kreuzklassen modulo dem reinen Teil und überträgt sich wörtlich auf eine Auswahl inaktiver Terme modulo B^E. Das sollte im Text stehen, statt „ersetze k durch k₀“. |
| §2.2 Übergabe an Teil 1 bei k₀ ≥ j + 1 | trägt mit Präzisierung (P2) | **Hergeleitet.** Die Ergänzung der Endpunktspanne zu einem Raum der Kodimension k₀ mit unabhängigen Kreuzklassen wird nur angegeben, nicht ausgeführt. Für den Gegenstand betrifft die Übergabe genau eine Zeile bei κ₀ = 11: j = 10, r = (6,6,7), b = 2, D = 19 (bei j ≤ 9 gilt 3j − 11 < 18 ≤ D). Diese Zeile hat b = 2 und S = 7b = 14; sie fällt am Rahmentest von Teil 1 §2 (kein Treffer bei S = 14) genauso wie die Fälle k₀ = 13 und (k₀, j) = (12, 12), bei denen B1 den Rahmentest direkt anwendet. Die Ergänzung wird dafür nicht gebraucht. Für κ₀ ≤ 10 benutzt B2 die Übergabe nicht: `budget.py` zählt alle j direkt. |
| §2.2 k₀ = 14, 13, (12, 12) | trägt (Anschluss) | **Gelesen** (`budgets.py`, `iter_core`): Die Defektschranken e_c ≤ k₀ − r_c und Opus' Defekt-0/1/2-Schranken sind so kodiert, wie der Text sagt. k₀ = 14 über Teil 1, die übrigen über b = 2 und den Rahmentest (übernommen). |
| §2.2 Auswertungsfilter: e_c = 0 für π′ = 1, κ₀ ≤ 11, und b = 0 fällt bei k₀ = 12 | trägt mit Präzisierung (P1) | **Hergeleitet**, siehe unten. Dieser Schritt trägt den ganzen Zweig: Alle späteren Zählungen setzen e_c = 0 voraus. |
| §2.3 Zwölfer-Einerkern | trägt nach Lesart | **Hergeleitet:** Die Bahnvertreter sind vollständig: 3-Mengen der Fano-Ebene zerfallen unter GL(3,2) in 7 kollineare und 28 nichtkollineare, 4-Mengen in 28 mit Gerade und 7 ohne (Komplemente). Drei oder vier markierte Punkte in der größten Farbe: mindestens drei, weil die Relation mindestens sechs Geraden trifft; höchstens 12 − r_c ≤ 4. j_T ≥ N + 1 für N = 11, 12 wegen f₁₁ = 20 < 21 und f₁₂ = 22 < 23. **Gelesen:** die Übertragung von Fables R3/Satz 2 und die Quotienten N = 9, 10, 11, 12. Die Programme hat der Begleitchat reproduziert (`begleitchat-lauf-straffe-kette-13-3.txt`); ich habe sie nicht neu gerechnet. |
| §2.4 b = 1 bei κ₀ = 11 | trägt nach Lesart | **Hergeleitet:** Die vier b = 1-Zeilen aus `ausgabe/budgets.txt` sind (6,8,8) und (7,7,8) bei j = 12, D = 22 sowie (7,8,8) und (8,8,8) bei j = 13. Bei j = 12 ist D = f₁₂, der Schnitt also gesättigt (Breite eins, B̄ vom Rang zwei, fünf sichtbare aktive Matrizen). Die Reduktion bei j = 13 auf N = 9, D = 23 ist richtig gerechnet. **Gelesen:** `quot1all.py`, `projected.cpp extra`. |
| §2.5 sechs Tripel, universelle Rechtsform | trägt | **Hergeleitet.** Die sechs b = 0-Zeilen mit j = 13, D = 24, e = 0 stehen so in `ausgabe/budgets.txt`. 33 − 24 = 9 lokale Relationen, formal unabhängig wegen b = 0, also Breite 22 − 9 = 13 ohne freien Quotienten. |

**Hergeleitet (zum Auswertungsfilter, P1).** Der Text ist an zwei Stellen zu knapp, lässt sich aber aus Opus' normierungsfreier Form von Satz I (`opus-gegenlesung-produktspann.md` §1, Teil n, übernommen) vollständig lesen:

- H_v ist der Raum der linearen φ = (φ₀, φ₁, φ₂): X_F → F³, für die die drei Minoren ℓ_i φ_j(ρ) − ℓ_j φ_i(ρ) auf ev_v(V) verschwinden. 𝓔_v(x) ist die Auswertung φ ↦ φ(x). Liegt (P ⊗ y)_c in V, so ist ev_v davon λ_c(v) P ⊗ y mit λ_c(v) ≠ 0, und die Minoren geben φ(y) ∈ ⟨P⟩ für alle φ, also 𝓔_v(y) ∈ P ⊗ H_v*. Das ist der Satz „ein reiner Pfad erzwingt …“.
- An einem inaktiven Ω-Term ist jedes z_c rein in V, also φ(ρ_c) = η_c(φ) ℓ_c. Aus ρ₃ = ρ₁ + ρ₂, ℓ₃ = ℓ₁ + ℓ₂ und der Unabhängigkeit von ℓ₁, ℓ₂ folgt η₁ = η₂ = η₃.
- Bei einer Punkt-Tensorrelation gibt die Summe über eine Gerade 𝓔_v(x₀) ∈ ⟨P, Q⟩ ⊗ H_v*; der Schnitt über alle Geraden ist null, also 𝓔_v(x₀) = 0 und ein gemeinsames α. Sechs Nichtnullwerte erzwingen α = 0 und legen das dreidimensionale Bild von x in den höchstens zweidimensionalen Kern (k_H ≥ 11, übernommen aus Lemma D). U_α hat über F Dimension höchstens 3 + (13 − k_H) ≤ 5, also auch höchstens fünf F₂-unabhängige binäre Vektoren.
- Die „mindestens vier Dimensionen“: Haben beide anderen Farben zwei verschiedene Punkte, so geben zwei reine Tensoren an verschiedenen Punkten je zwei Dimensionen. Ist eine Farbe konstant, hat die andere drei verschiedene Punkte, und ihre drei Tensoren werden unter 𝓔_v zu Q ⊗ Q ⊗ α, die für drei verschiedene Q unabhängig sind. 6 + 4 = 10 > f₅ = 9.
- „Mindestens 14 − D_c⁺ Rang-eins-Gruppen“ braucht, dass alle sieben Punkte besetzt sind. Das steht im Text: sechs Nichtnullwerte sind ausgeschlossen, und mehr als ein Nullwert ist wegen der Injektivität von x unmöglich.

Präzisierung P1: 𝓔_v und H_v sollten so ausgeschrieben werden, und der Text sollte sagen, dass der Schluss genau u ≤ 1 braucht (k_H ≥ 11). Das ist bei π′ = 1 erfüllt (u + d_Ω + q_Ω ≤ 2, u ≤ d_Ω + q_Ω). Den Rang 𝓔_v = k_H und Lemma D habe ich als Eingang genommen.

### 3. B2 (`chatgpt-13-3-pi-eins.md`)

| Ort | Urteil | Begründung |
|---|---|---|
| §1 Eingänge | trägt (Anschluss) | Richtig angeschlossen: π′ = 1, V = B ⊕ ⟨w⟩, a = 16 − κ₀ aktive mit verschiedenen linken Matrizen, höchstens zwei aktive Y derselben Nullfarbe (A3, A4 bei Fable; y ≤ 50 aus B1). |
| §2 G_c ≥ L_c | trägt | **Hergeleitet.** Die Kreuzkontraktion ℓ_d ⊗ ρ_c bildet τ(N) auf N ab, also deckt das Bild des Produktspanns ganz A ⊗ Y_c. Inaktive Terme verschwinden (ρ_c ∈ W_c), Paarglieder landen im Bild von B^E; ich habe für ein Y-Paarglied alle sechs geordneten Farbpaare durchgesehen. B_c selbst verschwindet, also Rang höchstens 24 − β_c. |
| §2 transvers: G_c ≤ 3, höchstens ein transverser Kanal, höchstens ein Y | trägt | **Hergeleitet.** Die Koeffizienten der Aktiven in τ(N) summieren sich zu null (Π modulo B), daher liegt das Bild der Aktiven in A ⊗ x. Zwei transverse Kanäle legten die linke Matrix fest (eine statt mindestens fünf). Bei festem ℓ_c = P gibt es genau eine Y-Matrix mit gegebener anderer Nullfarbe. |
| §2 nichttransvers: G_c ≤ y_c | trägt | **Hergeleitet.** w_c ∈ A ⊗ W_c, also ρ_c ∈ W_c bei ℓ_c ≠ 0; nur Y mit Nullfarbe c tragen bei. |
| §2 Beispiel (6,7,11) und (7,7,10) | trägt | **Hergeleitet.** L_c ≤ 3 erzwingt w_c = 6, L_d ≤ y_d ≤ 1 erzwingt w_d = 7. Bei κ₀ = 11 erzeugen die inaktiven Endpunkte alle B_c, also W_c + W_d = X und 6 + 7 = 13. |
| §3 Lemma über direkt zerlegte rechte Punktblöcke | trägt mit Präzisierung (P3) | **Hergeleitet,** Schritt für Schritt. Präzisierung: Der Satz „in deren T-Blöcken …, zwei Differenzen geben H_T ⊗ x_T ⊂ E_T“ braucht, dass B̄_e die direkte Summe seiner Blockanteile ist. Das gilt, weil B̄_e von projizierten inaktiven e-Endpunkten erzeugt wird und jeder davon in genau einem Block liegt (ρ̄_e = ρ̄_d ∈ U_{ℓ_d}). Bei κ₀ < 11 gibt es zusätzliche reine e-Vektoren, die Blöcke mischen; B2 §6 sagt das selbst. Die Formel dim G_c = 3 dim Y_c − dim B̄_d − dim B̄_e + Σ I_T folgt dann blockweise. Anwendung (6,7,11): 21 ≤ 7 + 11 ist falsch, also fällt die Zeile. „Mindestens vier aktive Ω“: a = 5, genau ein Y. |
| §4 Geradenquotient h ≤ 1 | trägt mit Präzisierung (P4) | **Hergeleitet.** Paare und Inaktive verschwinden wie beschrieben; dafür braucht man, dass jeder reine Vektor P ⊗ y eines B_c an einem Punkt außerhalb L sein y im Punktblock U_{c,P} hat, also e_c = 0 (direkte Punktsummen). Das Rangargument (B4 §3 sagt es deutlicher) braucht noch einen Satz: Für Rang-eins-Tensoren a_t ⊗ b_t mit a_t ≠ 0 ist dim Spann{a_t ⊗ b_t} ≥ dim Spann{b_t}, denn zu unabhängigen b_t sind die a_t ⊗ b_t unabhängig. Mit dem Abflachungsrang 2h und der Pfadschranke h + 1 folgt h ≤ 1. |
| §4 lokale Schranken q ≤ ⌊n/2⌋ und q ≤ n − max_L n_L | trägt | **Hergeleitet.** Die Kreuzklasse eines Rahmens am Punkt T der Farbe c ist modulo T ⊗ U_T gleich [ℓ_d] ⊗ ρ_c ∈ (A/T) ⊗ U_T, und diese Abbildung ist auf dem Spann der Kreuze injektiv (ihr Kern liegt in B^E). Auf einer Geraden L ∋ T sind die beiden anderen Punkte modulo T gleich. |
| §4 Aufzählung der Geradenlasten | trägt | **Nachgerechnet** (`geradenlasten.py`, eigene GL(3,2) aus allen invertierbaren 3×3-Matrizen): 136 Bahnen mit Summe 11, nach besetzten Geraden 1, 5, 20, 42, 43, 18, 7 wie in `linebudget.py`. Die 51 Überlebenden des aggregierten Filters habe ich nicht neu gezählt; der Filter ist ein notwendiger und wird für keinen Ausschluss allein gebraucht. |
| §5 Punktlemma | trägt | **Nachgerechnet** (`punktlemma.cpp`, unabhängig vom Quotientenmodell in `pointbound.py`): Ich habe den Paarraum direkt modelliert, mit Punktblöcken der Dimension 0, 1 oder 2 an allen sieben Punkten, mit und ohne zusätzliche Blöcke außerhalb des Trägers, und für jede Nichtnullklasse die Punkte mit Rang-eins-Vertreter gezählt (57.171 Konfigurationen). Ergebnis: ohne Relation höchstens 2; bei einer Relation mit 2, 3, 4, 5, 6, 7 Trägerblöcken höchstens 4, 3, 2, 2, 2, 2. Drei Punkte kommen nur bei genau drei Trägern vor. Der Fall mit zwei Trägern ist durch f₁ = 1 verboten (dasselbe Argument wie im Text). |
| §5 Kopplung: θ = 2 fällt; θ = 1 transvers nur (6,7,11) mit κ₀ ≥ 9; θ = 1 nichttransvers nur (7,8,9) mit κ₀ ≥ 10; κ₀ ≤ 8 fällt | trägt | **Hergeleitet.** In aktiven Kanälen ist ℓ_c ≠ 0 für alle Aktiven, zwei Farbpunkte legen die linke Matrix fest, also a ≤ Produkt der Kapazitäten. Die Rechnung im Text stimmt in allen drei Ästen; bei θ = 2 mit transversem Kanal ist die Schranke sogar drei statt vier. κ₀ ≤ 8 folgt ohne Zeilenliste aus a ≥ 8 > 7. **Nachgerechnet** (`zeilenbilanz.py`, nach dem Wortlaut von B1 §2.2 und B2 §§2, 5 neu geschrieben): bei θ = 1 bleiben 2, 52 und 35 Zeilen bei κ₀ = 11, 10, 9, kanonisch 28 und 20; bei θ = 2 und bei κ₀ ≤ 8 keine. Bei κ₀ = 11 bleiben genau (6,7,11) und (7,8,9). Das stimmt mit `ausgabe.txt` und `ledger.py` überein. |
| §5 Kontrolllauf (6,8,10), Last 0001334 | nicht tragend | Laut Text kein Eingang. Nicht neu gerechnet. |
| §6 Blatt (7,8,9) und dichter Dreierschnitt | trägt | **Hergeleitet:** dim(R₇ ∩ R₈) = 1: Eine Relation Σγ_i x⁹_i = 0 ist in der universellen Form genau γ ∈ (R₇ ∩ R₈) + R₉; die Breite 8 statt 9 verlangt genau eine Dimension, b = 0 macht den Schnitt mit R₉ trivial. Der dichte Schnitt ist eine Reduktion, kein Ausschluss, und wird so bezeichnet. |

### 4. B3 (`chatgpt-13-3-pi-eins-rest.md`)

| Ort | Urteil | Begründung |
|---|---|---|
| §1 Querdefizite | trägt | **Hergeleitet.** X/W₉: G₉ = 0 (keine Y mit Nullfarbe 9), also Bild von B₇ + B₈ gleich 15 = 7 + 8, injektiv und direkt. X/W₇: L₇ = 15 + 7 − 21 = 1 ≤ G₇ ≤ 1, weil alle Y dieselbe Klasse haben; Bild 17 = 8 + 9. Ebenso X/W₈: G₈ = 0, Bild 15, also dim(B^E ∩ A ⊗ W₈) = 9. Genau diese drei Zahlen prüft `kappa.cpp` als 38/39/39 (P5). |
| §2 γ ∈ R₀ ∩ R₁, Markierung, Gruppenschranken | trägt | **Hergeleitet.** Die Neunerrelation ist γ ∈ (R₀ ∩ R₁) + R₂ wie in §3 oben. Basiswechsel innerhalb identischer Rahmen legen γ auf eine Stelle je Block. Die Einschränkung auf eine markierte Siebener- oder Achtergruppe ist eine lokale Relation, nicht auf einer Geraden; verschiedene Gruppen verbrauchen unabhängige lokale Richtungen, also höchstens dim R₀ = 4 bzw. dim R₁ = 3 Gruppen. Drittfarbe: genau drei nichtlokale Träger nach dem Punktlemma, dazu höchstens dim R₂ = 2 Gruppen mit lokaler Einschränkung, also 3 bis 5. **Gelesen:** `markedreps.cpp` setzt genau diese Bedingungen um und kanonisiert unter allen 168 Elementen. |
| §2 Ergänzungen, Eichfilter, 283 Saaten, Fünfertest | trägt nach Lesart | **Gelesen** in Teilen (`elf_opt.cpp`). Der Eichfilter verwirft ein Datum nur, wenn ein Nachbar unter einer γ-erhaltenden Transvektion kleiner ist; das Minimum jeder Bahn der davon erzeugten Gruppe bleibt erhalten, also verliert der Filter nichts. Der Fünfertest (Mitgliedschaft der Defektklasse im Bild 𝒴_A für die sechs möglichen Matrizen, gefordert fünf) ist eine notwendige Bedingung, deren Scheitern ausschließt. Nicht nachgerechnet. |
| §3 gesättigte Schnitte j = 10, 11, 12 | trägt | **Hergeleitet:** Lemma S in exakter Form (übernommen) gibt bei D = f_j, dass der Schnitt genau der inaktive reine Teil ist; der Defekt lebt, die aktiven Matrizen bleiben verschieden, der Quotient ist ein Verfahren optimaler Länge 6, 11, 15. **Gelesen** (`sat_cut.cpp`): Normiert wird nur die teuerste Farbe unter GL des rechten Raums, die Linksmuster nur unter GL(3,2); beide Gruppen wirken unabhängig, also ist die Kombination zulässig. Im transversen Fall P = 1 und die fehlende Ω-Richtung fest: Der Stabilisator eines Punkts ist auf den sechs übrigen Punkten transitiv. Im nichttransversen Fall verlangt das Muster mindestens ein Y; das folgt aus G₇ ≥ 1. Der Volltest vergleicht den Rang des Produktspanns mit der Länge; Gleichheit ist genau „voll“. |
| §3 fast gesättigt, Viererquotient κ₀ = 9, j = 9; Fall j = 10, r = (6,6,6) | trägt nach Lesart | **Hergeleitet:** Die drei Überschussmuster (0,1,6), (1,1,5), (0,2,5) sind genau die drei kanonischen Zeilen mit j = 9 (siehe `zeilenbilanz.py`). Die Einzelargumente habe ich gelesen; (0,1,6) ist unmittelbar, die beiden anderen nicht in jeder Unterverzweigung nachgerechnet. |
| §4 κ₀ = 10, j = 12, b = 1, r = (7,7,7) | trägt | **Hergeleitet.** Höchstens drei markierte Gruppen je Farbe (10 − 7 lokale Richtungen), höchstens neun verschiedene Rahmen, Gleichheit nur als volles Rechteck P × Q disjunkter Dreiermengen. Wäre |P + Q| = 3, so wäre p + Q = P + Q für alle p ∈ P, also Q invariant unter einer Translation ≠ 0, also |Q| gerade. Die Zeile ist die einzige mit j = 12, b = 1 (`zeilenbilanz.py`). |
| §4 (6,8,9), (7,7,9) und gemeinsamer Kern bei (7,8,8), (7,8,9) | trägt nach Lesart | **Hergeleitet:** Der Vortest (14 inaktive Siebener/Achterendpunkte unabhängig in X/W₉) folgt aus §1. **Reproduziert** hat das der Begleitchat, ich nicht. |
| §5 3 dim(W_c ∩ W_d) ≤ δ | trägt | **Hergeleitet.** Über X/(W_c + W_d) verschwinden die c- und d-Paare und die inaktiven e-Endpunkte; die Aktiven geben ℓ_d ⊗ x̄; fünf verschiedene Ω-Richtungen liegen in keiner affinen Ebene (vier Punkte), ihre Differenzen spannen A. Also A ⊗ Y′ im Bild der δ zusätzlichen e-Vektoren. |
| §5.1 G′ der Dimension 3 + δ | trägt | **Hergeleitet:** d und e projizieren nach W_c injektiv und direkt auf 18 Dimensionen, inaktiv 18 − δ, also 21 − 18 + δ; G_c = 3 genau (L_c = 3). |
| §5.1 Dualblöcke, Vergleichssystem, Rechnungen | trägt nach Lesart | **Gelesen.** Die gekoppelte Bedingung ist als notwendige formuliert („Koeffizienten der inaktiven Darstellungen auf beiden Seiten nicht gleichgesetzt“). Die Zahlen (72, 158.720, 132.474 usw.) hat der Begleitchat reproduziert. Nicht nachgerechnet. |
| §5.2 Überlappungsfall | trägt nach Lesart | **Hergeleitet:** die affinen Relationen der sechs Ω-Punkte (zwei Dimensionen, Basis aus Summen zweier Paare {Q, Q + P}). **Gelesen:** der Rest. Der d-seitige Test lässt 384 Belegungen zu; erst die c-seitige Bedingung schließt. Das ist der verwickeltste Teil des ganzen Zweigs und der beste Kandidat für eine zweite, unabhängige Rechnung. |
| §6 Bilanz | trägt | **Nachgerechnet:** Meine Zeilenliste deckt sich mit `ledger.py`. Jede der 28 bzw. 20 kanonischen Zeilen fällt unter genau einen der genannten Wege; 34 Zeilen sind gesättigt. Die zwei offenen Zeilen sind die aus B4. Die Kanonisierung nach Farbreihenfolge ist zulässig (die drei Farben werden durch GL(2) auf der Zweierseite vertauscht); bei gleichen β-Werten würde sie Zeilen höchstens doppelt behalten, nie verlieren. |

### 5. B4 (`chatgpt-13-3-kappa-zehn.md`), §§1–5

| Ort | Urteil | Begründung |
|---|---|---|
| §1 Eingänge, Rechteck | trägt (Anschluss) | Bei κ₀ = 10 sind a = 6 = 2 · 3 aktive Matrizen nötig, also das ganze Rechteck {p, p + T} × Q. Der Achterdefekt hat seinen Vertreter p ⊗ x im Block T: Eine Klasse mit den zwei Punkten p, p + T ist in jedem Block S ≠ T null, denn dort legt sie P modulo S fest. |
| §2 Fünferquotient | trägt | **Hergeleitet.** In X/W₉ ist x⁷_i ≡ x⁸_i, die Relationen sind R₇ und R₈, die Werte erzeugen den Raum, Dimension 10 − 5 = 5 = 13 − 8. Für eine aktive Ω-Stelle (P, q): Achterrechte in x + U_{8,P} (für P = p + T über T ⊗ x ∈ B₈), Siebenerrechte in U_{7,P+q} (Kanal 7 ohne Defekt), Neunerrechte in W₉; Summenregel gibt x̄ ∈ E_{P+q} + F_P. |
| §2 Rechtecktest im Code | trägt | **Nachgerechnet** (`kappa_stichprobe.cpp`): `grid9` aus `kappa.cpp` gegen eine eigene Umsetzung des Wortlauts (Spannmitgliedschaft durch Elimination) an 300.000 Zufallsdaten in drei Stichprobenarten, 150.999 positive Fälle: keine Abweichung. |
| §3 Rahmenaufzählung | trägt | **Hergeleitet/gelesen:** Geradenlasten werden als lexikographisches Maximum ihrer Bahn gewählt, die Rahmen je Gerade als Multimenge, und eine Multimenge wird nur unter dem Stabilisator ihrer Last verglichen; jede Bahn bleibt mit genau einem Vertreter. Der Stabilisator ist eine Gruppe, die Richtung der Wirkung spielt keine Rolle. **Nachgerechnet:** 96 Lastbahnen mit Summe 10, davon 56 mit allen Lasten ≤ 4 (`geradenlasten.py`), wie in B4 §5. n_L ≤ 4 folgt aus 2n_L − 2 ≤ 7 bzw. 6 lokalen Relationen. |
| §3 lokale Kerne | trägt | **Nachgerechnet:** `rr` gegen eine Aufzählung aller Unterräume per Brute Force (400 Zufallsgruppen bis sechs Stellen): gleiche Mengen, keine Doppelten. Schranke min(⌊n/2⌋, n − max_L n_L) wie in B2 §4. |
| §3 Geradenquotient, h = 0 an der Geraden durch p, p + T | trägt | **Hergeleitet.** Nach Kontraktion mit der Normalen dieser Geraden haben alle Aktiven die eine 1×2-Form mit Nullfarbe 8; ihr Spann der linken Faktoren ist eindimensional, der Abflachungsrang 2h verlangt h = 0. Im Code: `wo[h] = 13` bzw. 12 mit dem Zusatzpaar außerhalb der Geraden (Zeile (7,8,8)), 14 bzw. 13 mit r ∉ W_out (Zeile (7,8,9)); sonst `wo ≥ 11` bzw. 12 als lockere Vorstufe, exakt `Wout ≥ 12` in `examine`. |
| §3 Eichfilter | trägt | **Hergeleitet.** `gauges` wendet Transvektionen x_i ↦ x_i + x_j unter identischen Rahmen auf die Koeffizienten an (u_j ↦ u_j + u_i, gleich in allen drei Farben) und verwirft nur, wenn ein Nachbar einen kleineren reduzierten Schlüssel hat. Der Schlüssel ist kanonisch (reduzierte Stufenform), das Bahnminimum bleibt. |
| §3 Bedingung R₉ ∩ R₇ = R₉ ∩ R₈ = 0 im Code | trägt | **Hergeleitet** (im Text nicht ausdrücklich): Ein u ∈ R₇ ∩ R₉ gibt eine Achterrelation Σu_i x⁸_i = 0; die Achterpunktblöcke sind direkt (Breite 8 = r₈), also u ∈ R₈, also u = 0 wegen R₇ ∩ R₈ = 0. Ebenso für R₈ ∩ R₉ mit Breite 7 = r₇. |
| §4 Lift | trägt | **Hergeleitet.** (7,8,8): Das Zusatzpaar c ⊗ y mit y ∈ W₉ = ⊕U_{9,q}; Anteil bei c abziehbar; ein einziger Fremdblock gäbe einen gemeinsamen Vektor zweier Punktspanne (gegen f₁ = 1), mehr als zwei Fremdblöcke mehr als drei Träger (gegen das Punktlemma). Also y = i + j aus zwei Gruppen a, b, c ∉ {a, b}; der Code durchläuft alle a < b, alle i, j ≠ 0 und alle c. (7,8,9): Die rohen Neunerblöcke sind automatisch direkt (eine Rohrelation wäre in R₇ ∩ R₈), der Quotient ist eine Linie r = i + j + k aus drei Gruppen; der Code durchläuft alle. U_{9,q} enthält alle rechten Werte reiner Anteile bei q: Ich habe die Fallunterscheidung im Text (Term a ⊗ (i, j, k) in der formalen Summe) nachvollzogen. Nullwerte inaktiver Ω-Stellen machen eine Kreuzklasse null: in allen drei Fällen richtig. |
| §4 Produktspanntest | trägt | **Gelesen/hergeleitet:** Für jede der 63 linken Matrizen wird 𝒴_A als Kern exakt berechnet und der Spann der A ⊗ B in den 156 Koordinaten von F₂^{3×2} ⊗ F₂^{2×13} aufgebaut. dim Π⁻¹(V) = 39 + 25 = 64, also ist Rang 64 notwendig und hinreichend für „von Rang-eins-Tensoren aufgespannt“. Dieser Test wird in keinem der beiden Fälle erreicht (`active` = 0). |
| §5 Zahlen | trägt | **Reproduziert**, §1. |

### 6. Vollständigkeit der Fallunterscheidungen und Aufzählungen (Sammelliste)

**Hergeleitet oder nachgerechnet, vollständig:**
- θ ∈ {1, 2} und die drei Äste bei θ = 1 (transvers, nichttransvers; Y nur in der inaktiven Nullfarbe): B2 §5.
- Alle Zeilen (j, b, r, β) bei κ₀ = 9, 10, 11, κ₀ ≤ 8 leer: `zeilenbilanz.py`.
- Jede kanonische Zeile hat einen Ausschlussweg: `ledger.py`, gegen meine Liste.
- Punktlemma mit allen Trägergrößen und Blockdimensionen bis zwei: `punktlemma.cpp`.
- Geradenlastbahnen (96, 136) und die Lastschranke 4: `geradenlasten.py`.
- Bahnvertreter der markierten Punktmengen in B1 §2.3 (zwei Dreier-, zwei Viererbahnen).
- In B4: Rahmenmultimengen unter dem Laststabilisator, lokale Kerne (`rr`), Rechtecktest (`grid9`), Lift-Fälle, alle Paare {p, p + T}, alle x ≠ 0 im Block T, alle Dreipunktklassen auf K.

**Normierungen und Eichfilter.** Überall, wo ich sie gelesen habe (`kappa.cpp`, `elf_opt.cpp`, `sat_cut.cpp`, `markedreps.cpp`), behält der Filter das Minimum jeder Bahn einer echten Symmetriegruppe und wird nur mit Nachbarn unter Erzeugern dieser Gruppe verglichen. Das verliert nichts. Linke Normierungen (GL(3,2)) und rechte Normierungen (GL des rechten Raums) werden nur gleichzeitig angewandt, wenn sie auf verschiedene Daten wirken.

### 7. Notwendige Bedingungen und Ausschlüsse

An keiner Stelle zieht ein Bericht aus dem **Bestehen** einer notwendigen Bedingung einen Schluss. Alle Ausschlüsse kommen aus dem **Scheitern** notwendiger Bedingungen (Rangfilter, Rechtecktest, Fünfertest, Vergleichssysteme, Produktspannrang). Die Berichte kennzeichnen das selbst. Die einzige Stelle, an der ein Programm eine hinreichende Aussage braucht, ist der Produktspanntest: Rang 64 wäre dort nur ein Kandidat, und es folgte die Brent-Dekodierung (`decode.py`). Er wird nie erreicht.

Eine Stelle, an der Bestehen und Ausschluss leicht zu verwechseln wären, ist die Länge-7-Außenlage in B3 §5.2: Der kleine Einerquotient **besteht** dort (`cutwide 1 1 9 0 0 3`, „voll 1“). B3 schließt diesen Fall nicht aus dem Quotienten, sondern erst mit der gekoppelten c-seitigen Bedingung. Das ist richtig so dargestellt.

### 8. Gesamturteil: Fällt π′ = 1?

**Hergeleitet aus den Urteilen oben.** Die Kette ist:

1. κ₀ ≤ 11 und e_c = 0 (B1 §§2.2–2.4), mit P1 und P2.
2. θ = 2 fällt, κ₀ ≤ 8 fällt, bei θ = 1 nur die Typen (6,7,11) transvers und (7,8,9) nichttransvers (B2 §§2, 5).
3. κ₀ = 11: (6,7,11) fällt durch das Lemma B2 §3 (mit P3), (7,8,9) durch die markierte Rechnung B3 §2.
4. κ₀ = 9 fällt (B3 §§3, 5), κ₀ = 10 bis auf zwei Zeilen (B3 §§3–5).
5. Die zwei Zeilen fallen (B4, vollständig reproduziert).

Ich habe keinen falschen Schritt und keine benannte Lücke gefunden. Die Teile 1, 2, 5 und die Rahmen der Teile 3 und 4 habe ich nachvollzogen oder nachgerechnet. Nicht bis ins Letzte nachvollzogen sind B1 §§2.3–2.4, B3 §2 (Ergänzungsrechnung), B3 §3 (fast gesättigt, Viererquotient) und B3 §§5.1–5.2 (Blockkopplung); dort trägt der Schluss nach Lesart, und die Programme sind nur vom Begleitchat reproduziert.

**Mein Urteil:** π′ = 1 fällt unter den übernommenen Eingängen (Fables Architektur, Opus' Gegenlesung, straffe Kette Teil 1 einschließlich Rahmentest, Lemma S mit den Rängen kleinerer Breite, Lemma H, Lemma D), sofern die eben genannten Teile tragen. Für eine unabhängige Bestätigung wären B3 §5.2 und B3 §2 die ersten Stellen.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Der Auswertungsfilter trägt bei π′ = 2, 3 nicht mehr unverändert.** Bei π′ = 2 gibt es 46 Paarstellen, also u + d_Ω + q_Ω ≤ 4 und u ≤ 2. Mit k_H ≥ 12 − u ≥ 10 hat U_α bis zu sechs Dimensionen, und 6 + 4 = 10 ≤ f₆ = 11 ist kein Widerspruch mehr. e_c > 0 ist dann nicht mehr ausgeschlossen, und alle Zeilenzählungen werden breiter. Vermutet: Der erste Engpass bei π′ = 2 ist dieser Filter, nicht die Rahmenrechnung. Er lässt sich vielleicht retten, indem man u = 2 gesondert behandelt (dann d_Ω + q_Ω = 2, q_Ω = 1, also β ≥ 22 + u + d_Ω − 2 ≥ 23 nach B1 §2.1, das ist genau π′ = 2, also eng) oder indem man statt einer Farbe die Relationen zweier Farben gegen denselben Raum U_α stellt.
2. **Kapazitätsbilanz je Defektklasse.** Bei π′ = 2 tragen die aktiven Produkte verschiedene Paare (linke Matrix, Nichtnullklasse der Defektebene); B4 §6 benutzt das schon im Einerquotienten. Für jede der drei Klassen η gilt das Punktlemma kanalweise, und die Querkanalschranke gilt je Kanal für den von der Ebene aufgespannten Defekt. Vermutet: Eine Bilanz Σ_η cap(η) ≥ a = 18 − κ₀ zusammen mit den Querkanalschranken liefert eine Untergrenze für κ₀ wie κ₀ ≥ 9 bei π′ = 1 und schneidet die kleinen κ₀ ohne Fano-Aufzählung ab.
3. **`kappa.cpp` als allgemeiner Prüfer.** Die Kette Geradenlasten → Rahmen → lokale Kerne → Projektionsvortest → universeller Lift → exakter Produktspanntest ist in B4 sauber getrennt, und jede Stufe ist einzeln nachprüfbar (zwei davon habe ich gegen eigene Umsetzungen getestet). Für die vier Zeilen π′ = 2, κ₀ = 11, j = 13 hat die universelle Rechtsform schon Breite 13 ohne freien Quotienten (B4 §6). Vermutet: Ersetzt man den Rechtecktest durch einen Test auf eine Defektebene (alle drei Nichtnullklassen gemeinsam) und behält den Produktspanntest, wird diese Rechnung in der Größenordnung von B4 machbar. Für π′ = 3 gibt der Geradenquotient nur h ≤ 3 und hilft kaum; dort wären dichte Schnitte, die eine Defektrichtung töten, das bessere Werkzeug (Abbau von π′ durch Lemma S in exakter Form).

---

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Eigene Programme** (`gegenlesung-13-3-pi-eins/`, Englisch kommentiert, ohne fremden Code; `kappa_stichprobe.cpp` bindet `kappa.cpp` aus dem Repo nur ein, um dessen Funktionen zu testen):

| Datei | Zweck | Ergebnis |
|---|---|---|
| `punktlemma.cpp` | Punktlemma direkt im Paarraum | 2 / 4, 3, 2, 2, 2, 2 |
| `geradenlasten.py` | Lastbahnen unter GL(3,2) | 96 (56 mit Last ≤ 4), 136 |
| `zeilenbilanz.py` | Zeilen und Kapazitätsfilter | 2, 52, 35; kanonisch 28, 20; κ₀ ≤ 8 leer |
| `kappa_stichprobe.cpp` | `grid9` und `rr` gegen eigene Umsetzungen | keine Abweichung |
| `lauf-kappa-zehn.sh` | voller Lauf in Bereichen | §1 |
| `lauf-kappa8.txt`, `lauf-kappa9.txt`, `lauf-protokoll.txt` | Ausgaben des vollen Laufs | zeichengleich mit der Referenz |

Aufruf: `g++ -O2 -std=c++17 punktlemma.cpp && ./a.out`, `python3 geradenlasten.py`, `python3 zeilenbilanz.py`, `g++ -O2 -std=c++17 kappa_stichprobe.cpp && ./a.out` (aus dem Ordner `gegenlesung-13-3-pi-eins/`); der volle Lauf mit `bash lauf-kappa-zehn.sh LOGORDNER`, die Bereiche als Zeilen „FIRST LAST“ auf der Standardeingabe (die beiden Bereichslisten stehen in `lauf-protokoll.txt`).

**Rechenblöcke.** Zwei Blöcke für den vollen Lauf. Block 1 von 17:34:58 bis 17:54:02 UTC (gut neunzehn Minuten), Block 2 von 17:53:42 bis 18:20:54 UTC (gut siebenundzwanzig Minuten), jeder unter `timeout 1780`; die beiden überlappen um zwanzig Sekunden, weil Block 2 startete, als in Block 1 nur noch ein Teillauf rechnete. Meine eigenen Kontrollen (`punktlemma.cpp` etwa dreizehn Sekunden, `kappa_stichprobe.cpp` etwa vier Sekunden, die Python-Zählungen jeweils unter einer Sekunde) liefen im Zeitfenster von Block 1 mit. Weitere Blöcke habe ich nicht gebraucht; die anderen `run.sh` (straffe Kette, π′ = 1, Rest) habe ich nicht erneut laufen lassen, ihre Ausgaben habe ich aus den beigelegten Referenzen und den Begleitchat-Läufen gelesen und an den tragenden Stellen mit eigenen Zählungen nachgerechnet.

**Gelesen.** `CLAUDE.md`; `PROTOKOLL.md` §§5 und 11.1 und die Gliederung; der Auftrag; B1 ganz (Teil 1 nur als Eingang), B2, B3, B4 ganz; `fable-beweisarchitektur-m13.md` §§0, 3–6; `opus-gegenlesung-produktspann.md` §1; die Programme `kappa.cpp`, `run.sh` (alle vier), `budget.py`, `pointbound.py`, `linebudget.py`, `ledger.py`, `budgets.py`, `check-results.py`, `markedreps.cpp`, `sat_cut.cpp` ganz, `elf_opt.cpp` und `overlap_cside.py` in Teilen; die README-Dateien; `begleitchat-lauf-13-3-kappa-zehn.txt`, `begleitchat-lauf-13-3-pi-eins.txt` (nur Kopf), `begleitchat-lauf-13-3-pi-eins-rest.txt` (Anfang), `begleitchat-lauf-straffe-kette-13-3.txt`, `begleitchat-lesenotiz.md` (Anfang). `STATUS.md` und `LOG.md` habe ich nicht gelesen; `versuche/` nur nach verwandten Einträgen durchsucht (keiner zu π′ = 1).

**Offenlegung.** Die Begleitchat-Läufe und die Lesenotiz enthalten Zwischenstände anderer Leser; ich habe sie gesehen, bevor ich mein Urteil schrieb. Sie betreffen die Reproduktion der Programme, kein Urteil über die Herleitungen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Keine Fremdmodelle, keine Subagenten.

**Verbrauch.** Ein Agent (ich), keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit siehe Rechenblöcke.
