Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots vier Defektprofile bei m = 15

**Auftragsnummer:** `opus-gegenlesung-defekt-m15` (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-defekt-m15.md`). **Autor:** Claude Code (Opus), eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 24.12.2026. **Lesestand:** `main` bei `498633245fdbf0ae52c9db6f5f519461b344b7e0`.

**Gegenstand:** `erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md` mit Ordner `chatgpt-sechzehner-defekt-m15/` (im Folgenden „Dot“). Dot schließt vier straffe Profile mit einem Defekt bei m = 15 aus, Tafel in `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` §6:

| Profil | (r_c, w_c), Defektfarbe zuerst | δ | b |
|---|---|---|---|
| A | (11, 9) (10, 10) (8, 8) | 4, 6, 8 | 1 oder 2 |
| B | (11, 9) (10, 9) (8, 8) | 4, 6, 8 | 1 oder 2 |
| C | (11, 9) (9, 9) (9, 9) | 4, 7, 7 | 1 oder 2 |
| D | (11, 9) (9, 9) (8, 8) | 4, 7, 8 | 2 |

**Belegarten.** *hergeleitet*: hier nachvollzogen oder neu hergeleitet. *nachgerechnet*: mit einem Programm aus `opus-gegenlesung-defekt-m15/` gerechnet. *übernommen*: Eingang, den weder Dot noch ich hier prüfen. Die Eingänge, die Dot übernimmt (Fables Wörterbuch und Lemmata, Aussage E, Opus' P1–P3, Opus' Typen- und Paarmaschine), habe ich nicht gegengelesen. Ich prüfe, ob Dots Schlüsse aus ihnen folgen und ob die Programme das tun, was der Text sagt.

---

## Teil 1: Urteil

### Tafel

| Gegenstand | Urteil | Wo es steht |
|---|---|---|
| **Profil A** (b = 2 und b = 1) | **trägt** | b = 2: §2; b = 1: §§3–5, unten 1.2–1.6 |
| **Profil B** (b = 2 und b = 1) | **trägt** | b = 2: §2; b = 1 fällt schon im Quotiententest §4 |
| **Profil C** (b = 2 und b = 1) | **trägt** | b = 2: §2; b = 1: §§3–6 |
| **Profil D** (b = 2) | **trägt** | §2 |
| §2.1 lokale Reparatur der Punktdirektheit | trägt, eine Formulierung zu streichen (K1) | 1.1 |
| §2.2 Paartest im Defektfall | trägt | 1.1 |
| §3.1 Verschmelzung, Ungleichung (1) | trägt | 1.2 |
| §3.2 relative Kapazität (2) | trägt, Richtung richtig | 1.2 |
| §4 Quotient des markierten Kerns | trägt; Δ = Σa_c ist im Programm nachgerechnet, nicht nur angegeben (K2) | 1.3 |
| §5 Vollständigkeit der Hebung | trägt | 1.4 |
| §6.2 Rangtest (3) als notwendige Bedingung | trägt | 1.5 |
| R₂(m) = 5m für m ≥ 10 | nirgends als Tatsache benutzt; IH₁₅ als Voraussetzung an benannten Stellen | 1.6 |

Keine Stelle trägt nicht. Die Korrekturen K1–K3 ändern kein Ergebnis.

**Lauf.** Dots `run.sh` endet mit Rückgabecode 0 und „Alle Referenzvergleiche und Gegenproben OK.“ (etwa 42 s). Beide Gegenproben greifen wirklich: Die zweite schaltet über `fano.py` den Klassenvertreter auf einen Endpunkt um, die Typenliste wird leer, und der Vergleich schlägt an (nachgerechnet).

**Eigene Gegenproben** (Ordner `opus-gegenlesung-defekt-m15/`, §1.7): eine unabhängige Nachrechnung des Sechserquotienten (§6), eine unabhängige Hebung (§5) mit weniger Bedingungen, eine Positivkontrolle der Ungleichungen aus §3 an den vier bekannten straffen Verfahren und ein Zufallstest der Rangaussage aus §3.2. Alle stimmen mit Dot überein.

### 1.1 §2: zwei Relationen

**Hergeleitet.** Die Reparatur der Punktdirektheit ist richtig, und sie ist lokal: Jede Relation T ∈ Λ, T ≠ 0, liefert an jedem Punkt, den sie in Farbe 0 trifft, ein eigenes Element von K_{P,0} ≠ 0. Diese liegen in verschiedenen Summanden von ker φ₀ = ⊕_P K_{P,0}, also trifft T höchstens δ₀ = 16 − r₀ − e₀ = 4 Punkte. Ein Defekt einer Teilfamilie (w_P ∈ G′_{P,0}, Σ P ⊗ w_P = 0, nicht alle null) ist nach Lemma H affin, nach dem Beweis von Lemma P mit injektivem x, und hat dann mindestens sechs Punkte mit w_P ≠ 0. Dafür braucht man nur S2 für die Teilräume G′ ⊆ G, nicht den Ausschluss des linearen Falls. Also ist jede Teilfamilie von T punktdirekt, und Lemma S mit S1 gibt Σ dim G′ ≤ 2j′ − 1 + κ. Die Herleitung von (S) in Dots Fassung (N − λ ≤ Σ dim G′ − j, j ≤ 2N − ρ, λ ≤ 1 bei minimalem T) ist Fables Lemma R3 mit diesem lokalen Ersatz. (G) und (L) brauchen keine Punktdirektheit: (G) folgt aus der Injektivität von R_τ, (L) aus (T2) und Geradensummen.

**K1 (Formulierung).** „Der lineare Fall a = 0 fällt wegen S1 bei j = 3“ ist für §2.1 überflüssig: Auch ein linearer Defekt hätte sieben Punkte. Der Satz zieht ohne Not IH₁₅ für die Breite 12 herein. Er kann entfallen.

**Hergeleitet (Paartest).** Die Bilanz ρ(Λ) ≤ 2|Ω| − (m − l) = 17 braucht nur l = 0 (übernommen, Opus P3; für D folgt l = 0 auch direkt aus Σ r_c = 28 ≤ 29 − 3l). Die Ordnung 10, 11, 14 und γ ≤ N + 1 ≤ 15 folgen wie bei Opus aus M₁ + M₂ + M₃ = 2M ≤ 32 und |T_i\*| ≥ 9. Der entscheidende Punkt stimmt: Eine Klassenabhängigkeit modulo der Endpunkttensoren im universellen Raum geht unter der linearen Abbildung U\* → X in eine Klassensumme in V₀ über und widerspricht (T2). Dafür braucht man weder Punktdirektheit noch das Fehlen eines Defekts. `gegen.c relaxed` ist zeichengleich Opus' Programm (nachgerechnet mit `diff`); es setzt (G), (L), 10 ≤ γ ≤ 18, 9 ≤ |F| ≤ 14 und M ≤ 16 voraus. Diese Voraussetzungen gelten nach §2.1 auch hier.

**Folge.** §2 hängt am Profil nur über |Ω| = 16, l = 0 und δ₀ ≤ 5. Es schließt b = 2 für alle vier Profile; D ist damit erledigt.

### 1.2 §3: markierter Kern und relative Kapazität

**Hergeleitet.** Bei b = 1 ist T die einzige Relation, also minimal. Das Verschmelzen als Basiswechsel innerhalb gleicher Rahmen von T erhält G_{P,c}, V₀, die Unabhängigkeit der Klassen und den Relationenraum; T wird zur Summe der N markierten Stellen. Ungleichung (1): Ein Punkt mit w_P ≠ 0, den T in Farbe 0 nicht trifft, braucht eine eigene unmarkierte Stelle; die Defektwerte dort sind in ⊕_P G_{P,0} unabhängig modulo der markierten Punkträume, und die Abbildung nach A ⊗ X hat einen Kern der Dimension e₀ = 1. Das gibt r₀ − r₀^T ≥ s − p₀ − 1. Beide Teile von (1) sind richtig, der zweite ist nicht scharf, aber auf der sicheren Seite. N ≤ 14 folgt aus s ≥ 6, p₀ ≤ 4.

**Hergeleitet (die Bedingungen in `marked.py`).** Ich habe jede Zeile von `bounds()` gegen den Text gelesen:
- r_c^T = N − p_c − a_c (lokale Punktdirektheit, jede getroffene Gruppe gibt mindestens eine lokale Relation);
- die lokalen Gleichungen aller drei Farben haben im Formalraum den Rang Σ_c dim K_c^T − 1 = γ + Σa_c − 1. Der Schluss „eine Relation zwischen den drei Farbgleichungsräumen ist dasselbe Stellenwort in allen Farben“ stimmt: An einer Stelle t heißt Σ_c e_c(k_c) = 0 wegen der Koeffizienten (1,0), (0,1), (1,1) gerade k₀(t) = k₁(t) = k₂(t). Daraus Σa_c ≤ Δ. (Zufallstest `lokal.py`, nachgerechnet.)
- N + j − 1 ≤ Σ r_c^T ≤ 2j − 1 + κ, 3w_c^T − r_c^T ≥ N (die Klassenvertreter ℓ_{c′}ρ_c liegen in A ⊗ W_c^T und sind unabhängig modulo V₀ ∩ A ⊗ W_c^T, das die r_c^T markierten Endpunkte enthält), r_c^T − w_c^T ≤ r_c − w_c (Monotonie), w_a^T + w_b^T ≥ j.
- Die Bedingung `max(rT−wt) > max(R−W)` ist schwächer als die farbweise Monotonie und deshalb zulässig; die farbweise Fassung steckt in der unteren Grenze der w^T-Schleife.
- κ = −1 für h ∈ {1, 2}, sonst κ = 0: Das ist die schwächste zulässige Wahl.

**Hergeleitet (relative Kapazität (2)).** Wegen Σ r_c = 29 = dim V₀ und V₀ = D₀ ⊕ D₁ ⊕ D₂ spannen schon die Ω-Endpunkte V₀ (die Ω-Farbspannen sind Teilräume der direkten Summanden mit Dimensionssumme 29). Also E = A ⊗ W_c + Σ_{d≠c}(Spann der Endpunkte der Farbe d): Die Klassenvertreter ℓ_{c′}ρ_c und die Endpunkte der Farbe c liegen in A ⊗ W_c, und der Unterschied zwischen zwei Vertretern derselben Klasse sind Endpunkte derselben Stelle. Unter A ⊗ X → A ⊗ (X/U) hat das Bild von A ⊗ W_c die Dimension 3·dim((W_c + U)/U) = 3(w_c − dim(W_c ∩ U)) ≤ 3(w_c − w_c^T), weil W_c^T ⊆ W_c ∩ U. Die Endpunkte der Farbe d tragen höchstens r_d − r_d^T bei, weil ihre markierten in A ⊗ U liegen. Die rechte Seite von (2) ist also eine obere Schranke für eine Dimension, die 3h sein muss. **Die Richtung stimmt.** Dasselbe gilt für (w_a − w_a^T) + (w_b − w_b^T) ≥ h aus W_a + W_b = X (l = 0).

**Nachgerechnet (Positivkontrolle, `kontrolle.py`).** Alle Ungleichungen aus §3.2, (2) eingeschlossen, gelten für jede minimale Relation jedes straffen Verfahrens der Länge 5m − 1 mit Σ r_c = 2m − 1, mit m statt 15. An den vier bekannten binären Sparblöcken (zwei 79er, 84er, 89er; Brent nachgerechnet, straff, punktdirekt, l = 0, Σ r_c = 2m − 1) gelten sie an allen zehn minimalen Relationen. Der kleinste Abstand in (2) ist 1 (die Dreizehnerrelation des Codex-79ers hat Abstand 1 in allen drei Farben). Eine falsche Richtung wäre hier aufgefallen. Die zwei nicht minimalen Relationen (84er mit 18, 89er mit 19 Stellen) lasse ich aus; für sie gilt λ ≥ 2.

### 1.3 §4: Quotient des markierten Kerns

**Hergeleitet.** Ist Δ = Σa_c, so wird der Kern von U\* → U von Bildern lokaler Relationen erzeugt, und jedes solche Bild liegt in einem universellen Punktraum G\*_{P,c}. `quotient.py` zählt alle Teilräume dieser Form auf (`combinations` über die Vereinigung der Punkträume, nach Elementbestand dedupliziert) und prüft danach notwendige Bedingungen: Ränge wie in der Zeile, Injektivität, Direktheit, Klassen, S2, S1 auf Zweiebenen. Die S1-Prüfung zählt nur markierte Endpunkte in A ⊗ U′; das ist eine untere Schranke für Σ_c dim(D_c ∩ A ⊗ U′), die Richtung stimmt.

**K2 (Belegart).** Dot schreibt, Δ = Σa_c gelte in den 76 Zeilen, „die nächste Rechnung kann dies auch direkt aus dem Register prüfen“. Sie tut es: `quotient.py` bricht mit `assert` ab, wenn eine Zeile Σa_c < Δ hat. Die Aussage ist also nachgerechnet, nicht nur angegeben. **Hergeleitet (Erklärung):** Aus den beiden Grenzen N + j − 1 ≤ Σ r_c^T ≤ 2j − 1 + κ folgt mit Σ r_c^T = 3N − γ − Σa_c und j = 2N − γ + 1 − Δ

  Σa_c ≤ Δ  und  2Δ − Σa_c ≤ N + 1 − γ + κ.

Für den Keim (N = γ − 1) folgt Δ = Σa_c = 0, für 11.11.1 (N = γ) Δ = Σa_c ≤ 1. Nur bei 11.12.1 (N = γ + 1) ist Σa_c < Δ zahlenmäßig möglich; dort schließt das Register es aus.

**Nachgerechnet.** Alle 28 Überlebenden haben Δ = 0, p₀ = 4 und r₀^T = w₀^T = N − 4 (`coverage.py` prüft das mit `assert`). B fällt vollständig an den Rängen.

### 1.4 §5: Hebung um eine oder drei Dimensionen

**Hergeleitet (Vollständigkeit).** Die Normalform verliert nichts:
- In den Farben 1, 2 ist r_c = w_c, also W_c = ⊕_P G_{P,c} direkt; die Bilder von W₁ und W₂ in X/U haben Dimension höchstens d₁ und d₂ und erzeugen X/U, also wegen d₁ + d₂ = h (Register) genau d_c, sind komplementär, und W_c ∩ U = W_c^T. Punktweise Ergänzungsbasen und ein Basiswechsel von X, der U punktweise festhält, machen sie zu den neuen Koordinatenvektoren; Vertauschungen innerhalb einer Farbe geben die nichtfallenden Folgen. Damit sind die vollen G_{P,1}, G_{P,2} bekannt.
- 12 − r₀^T = L steht im Register (`coverage.py`); also muss jede unmarkierte Stelle in Farbe 0 an ihrem Punkt eine neue Richtung bringen.
- W₀/W₀^T bildet surjektiv auf die neuen Koordinaten der größeren Farbe ab (die Projektion von x₀ = x₁ + x₂ dorthin ist die von x₁ bzw. x₂). Mit WD = max(d₁, d₂) (Register) ist das bijektiv, und W₀/W₀^T hat eine Basis aus Kandidatenklassen mit unabhängigen Projektionen. `lift.py` zählt genau diese auf.
- Das Vorabeinfügen der vollen gewöhnlichen Endpunkträume ist zulässig: Sie sind im fertigen Verfahren genau diese. Alle Abbrüche in `dfs` sind monoton (Rang, S2, neue lokale Richtung, Klassenunabhängigkeit modulo aller bisherigen Endpunkte).

**Nachgerechnet (unabhängige Hebung, `hebung.py`).** Eine eigene Suche über dieselben 9 Modelle (ohne Unterscheidung von s), mit **weniger** Bedingungen als `lift.py`: ohne S2, ohne Punktfilter, ohne die Defektgröße s und ohne die Aufzählung der W₀-Erweiterungen; nur neue lokale Richtung in Farbe 0, dim W₀ ≤ w₀, Klassen unabhängig modulo Endpunkten, am Ende Ränge 29 und 45 und dim W₀ = w₀. Ergebnis: 3 Modelle mit h = 1 (7 Zuordnungen je Modell), 6 mit h = 3 (196 je Modell), **kein Blatt, kein Treffer**. Gegenprobe: Ohne die Klassenbedingungen findet dieselbe Suche zu jeder der 21 + 1176 Zuordnungen eine Vervollständigung. Die Suche ist also nicht aus trivialem Grund leer, und es ist (T2), die schließt. Bei h = 1 schließt bei Dot schon der Punktfilter; bei mir, ohne ihn, die Klassenbedingung. Beides ist zulässig.

### 1.5 §6: der Sechserquotient

**Hergeleitet.** Jeder Schritt von §6.2 stimmt:
- Q = Q₁ ⊕ Q₂ mit Q_a = (A ⊗ X_a)/F_a, dim 6, und Q₁ = ⊕_Q (A/⟨Q⟩) ⊗ C_{1,Q}.
- Das Bild von E in Q wird von M (Bild der Endpunkte der Farbe 0) und den Klassen erzeugt; die Endpunkte der Farben 1, 2 verschwinden in Q.
- Der Endpunkt der Farbe 0 einer Stelle ist ([R′ ⊗ u], [Q′ ⊗ v]), weil Q′ ⊗ u und R′ ⊗ v Bilder gewöhnlicher Endpunkte sind. Die Klasse hat die Vertreter ([R′ ⊗ u], 0) (aus ℓ₂ρ₁) und (0, [Q′ ⊗ v]) (aus ℓ₁ρ₂). Also pr₂(Spann) = pr₂(M), pr₁(Spann) = pr₁(M), und (T2) verlangt beide gleich Q_a. Mit dim M ≤ r₀ − r₀^T = 6 sind beide Projektionen Isomorphismen.
- Eine Stelle mit u ≠ 0, v = 0 gäbe (α, 0) ∈ M mit α ≠ 0 (u liegt in genau einem C_{1,Q′}, und R′ ⊗ u ∉ F₁ wegen R′ ≠ Q′), gegen die Injektivität von pr₂ auf M. Stellen mit u = v = 0 tragen null bei.
- (u, v) ist das Bild von x₀ ∈ W₀, liegt also in Z. Der Kandidatenobermenge-Schluss ist richtig: Scheitert der Rang für die Obermenge, scheitert er für jede Auswahl.

`six.cpp` rechnet genau das: Zuordnungen als sortierte Tripel, F_a aus P_i ⊗ e_i, kanonische Reduktion modulo F_a, Teilräume durch Erweitern und Deduplizieren.

**Nachgerechnet (unabhängig, `sechs.py`).** Eigenes Programm ohne gemeinsamen Code: Teilräume als reduzierte Stufenformen (1395 bzw. 651 Teilräume der Dimension 3 bzw. 4 von F₂⁶, davon 168 und 294 mit beiden Projektionen surjektiv), A/⟨Q⟩ über zwei Linearformen statt Reduktion modulo F. Ergebnis: in allen 3 259 872 Fällen hat schon **die erste Projektion** Rang höchstens 5 (bei dim Z = 3 höchstens 3). Gegenprobe: Ohne die Bedingung (u, v) ∈ Z erreichen 1344 der 7056 Zuordnungspaare beide Ränge sechs; der Test ist also nicht aus trivialem Grund leer.

**Hergeleitet (Handargument für dim Z = 3).** Dann ist Z der Graph einer Isomorphie g, jedes u hat höchstens einen Kandidaten. An einem Punkt mit dim C_{1,Q} = 1 oder 2 gibt es höchstens 1 bzw. 3 Vektoren α in einem Raum der Dimension 2 bzw. 4. Also müssten alle drei Basisvektoren von X₁ an einem Punkt Q liegen; dann sind alle β von der Form [Q] ⊗ v und spannen an jedem R höchstens C_{2,R}, nicht (A/⟨R⟩) ⊗ C_{2,R}.

### 1.6 Kein Gebrauch von R₂(m) = 5m für m ≥ 10

**Hergeleitet (Durchsicht von Text und Programmen).** Dot benutzt die Ränge der Breiten 10 bis 14 nur als Induktionsvoraussetzung IH₁₅, wie Opus' Schlupfbericht sie fasst, nie als vorhandene Einzelfeststellung. Sie gehen an diesen Stellen ein:
- S2 (j = 1, Breite 14): §1, die S2-Prüfungen in `quotient.py` und `lift.py`, die Gestalt des Defekts (Lemma P);
- S1 auf Zweiebenen (j = 2, Breite 13): Test 5 in `quotient.py`;
- über die übernommenen Eingänge Opus P1–P3 (dort auch Breite 12 für den linearen Defekt).

Die Zahlenfilter in `marked.py` brauchen wegen j ≥ N ≥ 9 nur Breiten bis 6 und R₂(1) = 6, R₂(2) = 11. Aussage E braucht für den Siebener die Breite 9. Die Programme enthalten keine Rangtafel.

**K3 (Geltungsbereich).** Dots Tafel sagt „IH₁₅“; das ist richtig und sollte auch in jeder Weitergabe stehen. Ein unbedingter Satz für m ≤ 15 entsteht erst mit der Induktion über die kleinste sparende Breite. Das ist nicht Dots Gegenstand.

### 1.7 Läufe

Ordner `opus-gegenlesung-defekt-m15/`, Python 3 mit Standardbibliothek. `sh run.sh` (POSIX, mit `PYTHONSAFEPATH=1`) lässt zuerst Dots `run.sh` laufen, dann die vier eigenen Programme, und vergleicht mit `referenz.txt`. Rückgabecode 0, etwa sechs Minuten auf vier Kernen (die Hebung läuft parallel).

| Datei | Inhalt | Dauer |
|---|---|---|
| `sechs.py` | §6.2 unabhängig, mit Gegenprobe ohne Z | 5 s |
| `kontrolle.py` | Positivkontrolle der Ungleichungen aus §3 an den vier Sparblöcken | unter 1 s |
| `lokal.py` | Zufallstest (20 000 Fälle, feste Saat) der Rangaussage aus §3.2 | unter 1 s |
| `hebung.py` | §5 unabhängig, mit weniger Bedingungen; Gegenprobe `--no-classes` | etwa 4 min |

`hebung.py` liest als Eingang Dots Modellregister `ref/quotient-register.json`. Dots `run.sh` erzeugt es neu und vergleicht es mit dieser Datei; deshalb steht dieser Lauf zuerst.

---

## Teil 2: Was sich ergibt

Drei vermutete Punkte, ohne Beweis.

1. **Vermutet: Der rechte Raum einer minimalen Relation ist der universelle (Δ = 0).** Alle zehn minimalen Relationen der bekannten Sparblöcke haben Δ = 0 und a_c = 0 (`kontrolle.py`), ebenso alle 28 Überlebenden von §4. Gälte das allgemein für straffe Verfahren, entfiele die Kernaufzählung in §4.
2. **Vermutet: §6 lässt sich ohne Aufzählung führen.** Schon die erste Projektion erreicht nie Rang sechs, bei dim Z = 3 gibt es ein Handargument (§1.5). Für dim Z = 4 erwarte ich ein ähnliches Zählargument je Punkt (jedes u hat höchstens zwei Kandidaten v, v + v₀).
3. **Vermutet: Dieselbe Kette trägt bei den Defektprofilen für m = 16.** Opus' Tafel listet dort fünf Profile. Die bekannten 79er sind punktdirekt und widersprechen einem Ausschluss also nicht. Ob markierter Kern, relative Kapazität (2) und Hebung dort schließen, habe ich nicht untersucht.

---

## Offenlegung und Verbrauch

**Gelesen.** `CLAUDE.md`, aus `PROTOKOLL.md` die Abschnitte 1–2, 4, 5 und 11.1, aus `LOG.md` die letzten Einträge (darunter der Eintrag vom 24.12.2026, der Dots Bericht als abgelegt und nicht gegengelesen nennt und #2042 als aufgenommen), `STATUS.md` nicht. Der Auftrag, Dots Bericht mit allen Programmen, `opus-sechzehner-schlupf.md`, `opus-sechzehner-keimpaare.md` mit `kontrolle.py`, `a10-a12/fable-beweisarchitektur.md`, `fable-sechzehner-satz.md` §§3–6, `versuche/V-SS-sechzehner-schlupf.md`. Opus' paralleler Bericht `opus-sechzehner-defekt.md` (drei Profile mit b = 1) liegt vor; ich habe ihn nicht gelesen. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Längster Rechenblock etwa sechs Minuten (der Gesamtlauf `run.sh`).

**Gescheiterte Ansätze.** Keine; deshalb kein Eintrag unter `versuche/`.
