Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots A₁₃-Restfall über F₂

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-gegenlesung-a13-restfall.md](auftrag-opus-gegenlesung-a13-restfall.md).

**Gegenstand:** [chatgpt-a13-restfall.md](chatgpt-a13-restfall.md) mit dem Prüfer [a13verify.py](chatgpt-a13-restfall/a13verify.py). Der Abstieg aus [opus-moonshot-a13-f2.md](opus-moonshot-a13-f2.md) ist nicht Gegenstand dieser Lesung. Ich lese nur den Anschluss an seinen §1.6.

**Lesestand:** `a9e4a638fa8e00df1c3f83fad9216f130894f1e3` (`main`).

**Belegarten.** *hergeleitet*: eigener Schluss oder Schritt für Schritt nachvollzogene Herleitung. *nachgerechnet*: mit Programm gezählt. *übernommen*: aus der genannten Quelle, hier nicht nachgesehen. Die Kennzeichnung am Absatzanfang gilt bis zur nächsten.

**Programme** in [opus-gegenlesung-a13-restfall/](opus-gegenlesung-a13-restfall/), Python 3.10+, nur Standardbibliothek, alles über [run.sh](opus-gegenlesung-a13-restfall/run.sh):
- [pruefer-lauf.log](opus-gegenlesung-a13-restfall/pruefer-lauf.log): Dots Prüfer neu ausgeführt (10 s). Die Ausgabe ist zeichengleich mit [ausgabe-begleitchat.txt](chatgpt-a13-restfall/ausgabe-begleitchat.txt).
- [nachbau.py](opus-gegenlesung-a13-restfall/nachbau.py) mit [nachbau.log](opus-gegenlesung-a13-restfall/nachbau.log) (13 s) und [nachbau-allH.log](opus-gegenlesung-a13-restfall/nachbau-allH.log) (92 s): eigener Nachbau des endlichen Tests ohne Code aus `a13verify.py`. Die Bedingungen habe ich aus Dots Text neu formuliert.

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit zusammen unter drei Minuten.

**Gelesen.** `CLAUDE.md`; der Auftrag; `chatgpt-a13-restfall.md` ganz mit Prüfer und Ausgabe; `opus-moonshot-a13-f2.md` ganz; `versuche/V-A13-b1-rahmentest.md` und `rest_b1.py`; `codex-astra-a11-a12-f2.md` §§1–3; `fable-beweisarchitektur.md` §§3–4 (Lemma S, Lemma H, Lemma P); `lage-n2m.md` §3; aus `moonshots/3213-fanokern/chatgpt-straffe-kette-13-3.md` die Zeilen zum Restfall (Textsuche). Aus `STATUS.md` nur den Kopf. `PROTOKOLL.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt und nichts daraus braucht.

---

## Teil 1: Urteil

| Prüfpunkt | Urteil |
|---|---|
| A. Quotientenschluss 4 > 3 | **trägt** |
| B. Abdeckung des endlichen Tests, fünf Rahmen mit N = 9 | **trägt** |
| C. Braucht der Restfall die 55, die 60 oder E₁₁? | **nein**, weder der Restfall noch sein Anschluss an Opus §1.6 |
| Gesamturteil | **trägt**, bedingt auf die übernommenen Eingänge aus Opus §1.6 und Astra §§2–3 (Liste in 1.4) |

Ich habe keine Korrektur, die das Ergebnis berührt. Eine Ungenauigkeit im Text ist in 1.5 genannt. Sie ändert nichts.

### 1.1 Eingänge aus Opus §1.6 und ihre Herkunft

**Hergeleitet.** Dot setzt genau die Daten von Opus §1.6 voraus: (m, k) = (13, 14), r = (10, 7, 8), e = (1, 0, 0), b = 1, l = 0, triviale Punktraumschnitte je Farbe, drei Farbe-0-Punkte H mit eindimensionalem lokalem Kern. Die Werte w = (8, 7, 8) folgen daraus:
- w₁ = 7 und w₂ = 8 aus w_c ≤ r_c und k ≤ 3w_c − r_c (14 ≤ 3w₁ − 7 gibt w₁ ≥ 7, 14 ≤ 3w₂ − 8 gibt w₂ ≥ 22/3, also 8).
- w₀ = 8: Aus k ≤ 3w₀ − 10 folgt w₀ ≥ 8. Astras Lemma „Defekt ≤ 1 ⇒ e_c = 0“ (§3) gibt mit e₀ = 1 den Defekt 2, also w₀ = 8. Das Lemma ist **übernommen**. Opus hat es nachvollzogen, ich habe es gelesen und keinen Bezug auf Ränge kleinerer Breite gefunden.

Damit ist Σ_P dim D_{Pc} = (11, 7, 8) und D = 26. Dots Kopf nennt genau diese Zahlen.

**Hergeleitet.** Dots drei Hilfsschlüsse im Abschnitt „Eingänge“ sind richtig:
- W₁ = ⊕_P D_{P1}, weil 7 = r₁ = w₁ = Σ_P dim D_{P1}.
- V ∩ (A ⊗ W₁) = T₁: Jede Klasse hat einen Vertreter Q ⊗ u_{t,1} mit u_{t,1} ∈ W₁, also ist A ⊗ W₁ → (A ⊗ W)/V surjektiv. Der Kern hat Dimension 21 − 14 = 7 und enthält T₁ (Dimension 7).
- Jedes Farbenpaar spannt W: u_{t,2} = u_{t,0} + u_{t,1} gibt W₂ ⊆ W₀ + W₁, ebenso für die anderen Paare. Mit l = 0 folgt W = W_c + W_{c′}.

### 1.2 Prüfpunkt B: der endliche Test

**Hergeleitet.** Die Reduktion auf eine **Menge** markierter Rahmen trägt. Sind t₁, …, t_s Stellen mit demselben geordneten Rahmen (P₀, P₁, P₂), so ist die Klassenabbildung auf ihrem Spann linear, denn P₁ ist fest. Ergänzt man v = Σ e_{t_i} zu einer Basis dieses Spanns, bleiben die Klassen eine Basis, die Endpunkttensoren liegen in V und alle D_{Pc} bleiben gleich. Die Relation 1_T hat danach in diesem Rahmen genau einen Eintrag. Ein neuer Stellenvektor mit einem rechten Nullwert hätte Klasse null, weil sich die Klasse in jeder Farbe darstellen lässt.

**Hergeleitet.** Die Schranke N ≤ 11 trägt. Die Farbe-0-Relation (v_P) ist nach Lemma H affin, v_P = x(P) + x₀. Lemma H ist **übernommen** aus Fable §4; es ist rein kombinatorisch (die 16 Nullsummenmengen der Fano-Ebene). Ist x(a) = 0 mit a ≠ 0, so gilt v_P = v_{P+a} für die drei Paare außerhalb a. Wegen D_{P0} ∩ D_{P+a,0} = 0 sind diese sechs Werte null. Eine nichtnulle affine Funktion auf den sieben Punkten hat aber höchstens vier Nullstellen (Komponentenweise: φ hat vier Einsen, φ + 1 drei, die Konstante 1 sieben). Also ist x injektiv, und höchstens ein v_P ist null. Mindestens sechs Punkte tragen ein v_P ≠ 0, davon mindestens drei außerhalb H. Jeder dieser Punkte braucht eine Stelle mit Farbe-0-Punkt dort, und die ist unmarkiert. Also 14 − N ≥ 3. Nebenbei liegt keine Farbe-0-Tensorrelation auf den markierten Gruppen allein, denn sie hätte höchstens drei Punkte.

**Hergeleitet.** Die Schranken w_T ≥ N und D^T ≤ 3N − S tragen. N ≤ 3w_T − D^T: Die markierten Klassen sind unabhängig, haben Vertreter in A ⊗ W^T, und V ∩ (A ⊗ W^T) enthält die markierten Endpunkttensoren vom Rang D^T. N − 1 ≤ D^T − w_T: Der Kern der Abbildung F^T → ⊕ D^T_{Pc} ist Λ ∩ F^T = ⟨1_T⟩, und ihr Bild liegt im Kern der Summation ⊕ D^T_{Pc} → W^T, die surjektiv ist. Beides zusammen gibt 2N − 1 ≤ 2w_T. D^T ≤ 3N − S, weil jede getroffene Gruppe die Summenrelation trägt. Daraus folgt S ≤ N + 1, Opus' Vorfilter S ≤ N + 2 ist also sicher.

**Hergeleitet.** Der universelle Raum trägt. Jeder echte W^T ist Bild des universellen Raums (zwei freie Erzeuger je markierter Stelle, modulo der Gruppensummen), denn die echten Werte erfüllen die Gruppensummen und spannen W^T. Lineare Abhängigkeit der Klassen modulo Endpunkttensoren bleibt unter diesem Bild erhalten. Hat der universelle Raum Dimension n ∈ {N, N + 1}, so hat der Kern wegen w_T ≥ N Dimension höchstens n − N ≤ 1. Ein eindimensionaler Kern wird über F₂ von genau einem Nichtnullvektor erzeugt. Der Prüfer zählt also jeden möglichen W^T genau einmal.

**Hergeleitet.** Alle sechs Bedingungen des Prüfers sind notwendig:
1. |g| ≤ 2 dim D^T_{Pc} je Gruppe: Die Klassen der Gruppe liegen im Bild von A ⊗ D^T_{Pc} modulo P ⊗ D^T_{Pc}, Dimension 2 dim D^T_{Pc}, und sind unabhängig.
2. Farbe-0-Gruppen haben Rang |g| − 1: Der lokale Kern ist eindimensional und enthält die Summenrelation.
3. d₁ = w₁^T aus W₁ = ⊕ D_{P1}.
4. d ≤ (11, 7, 8) komponentenweise.
5. w_c^T + (14 − N) ≥ w_c: Jede unmarkierte Stelle trägt höchstens einen Vektor zu W_c bei.
6. Rang der Endpunkttensoren D^T (Farbdirektheit von V und Punktdirektheit auf T) und Klassenrang N.

Die Symmetriereduktion auf H = {1, 2, 3} und {1, 2, 4} ist zulässig, weil GL₃(F₂) auf allen Daten wirkt und H bis auf GL₃ kollinear oder nicht kollinear ist. Die Farben werden nicht reduziert; alle 42 geordneten Rahmen sind Kandidaten.

**Nachgerechnet.** Dots Prüfer läuft und gibt zeichengleich die abgelegte Ausgabe. Mein Nachbau zählt mit eigener Linearalgebra und eigener Aufzählung (Bitmasken über die 18 Kandidaten statt `combinations`, Kern als zusätzliche Relation statt Koordinatenstreichung). Ergebnis:

| | kollinear | nicht kollinear |
|---|---:|---:|
| Opus' Vorfilter | 125 | 83 |
| N > 11 | 25 | 57 |
| universeller Klassentest fällt | 44 | 24 |
| in den Quotiententest | 56 | 2 |

Die Profiltabelle stimmt Zeile für Zeile mit Dots Tabelle überein, einschließlich der Anzahlen 4 + 1, 4 + 1, 36, 576, 336, 11 040, 12.

**Nachgerechnet.** Ohne Symmetriereduktion, über alle 35 Dreiermengen H, ist jede Zahl das Siebenfache (kollinear) bzw. Achtundzwanzigfache (nicht kollinear) der reduzierten. Das passt zu den Bahnlängen 7 und 28 unter GL₃(F₂). Die Reduktion verliert also nichts.

**Hergeleitet und nachgerechnet.** Woher die fünf kommen und warum die anderen fallen: Die Bedingung 13 ≤ w_T + (8 − w₀^T) + (7 − w₁^T) aus W = W₀ + W₁ lässt nur die Zeile N = 9, w_T = 9, d = w^T = (6, 5, 6), mit 9 + 2 + 2 = 13. Alle anderen Zeilen geben 11 oder 12. Mein Nachbau prüft zusätzlich die beiden anderen Farbenpaare. Das Minimum über alle drei Paare stimmt in jeder Zeile mit dem Wert der Paarung (0, 1) überein; die Auswahl ändert sich nicht. Die fünf Rahmenmengen stehen in `nachbau.log`. In allen fünf ist der universelle Raum schon neundimensional, es gibt keinen Kern. Jede hat neun Rahmen auf sechs Geraden. Bei den vier kollinearen fehlt genau die Gerade H, an jedem Punkt von H liegen drei Rahmen.

**Hergeleitet.** Der endliche Test deckt also alle Rahmen ab. Jede echte Konfiguration ergibt eine Rahmenmenge aus Opus' 208, besteht den universellen Klassentest, hat N ≤ 11, und ihr W^T ist einer der aufgezählten Quotienten.

### 1.3 Prüfpunkt A: der Quotientenschluss 4 > 3

**Hergeleitet.** Ich habe jeden Schritt nachvollzogen.

1. U = W^T, dim U = 9, dim W/U = 4. Die Bilder W̄_c haben Dimension höchstens w_c − w_c^T = 2 je Farbe. Jedes Paar spannt W/U, also sind alle drei zweidimensional und paarweise komplementär. W̄₂ ist dann der Graph eines Isomorphismus φ: W̄₀ → W̄₁, und u_{t,2} = u_{t,0} + u_{t,1} gibt ū_{t,1} = φ(ū_{t,0}). Die Form (λ, 0), (0, λ), (λ, λ) stimmt.
2. Das Bild von A ⊗ W₁^T im Klassenraum hat Dimension 15 − 5 = 10. Die Gleichung T₁ ∩ (A ⊗ W₁^T) = ⊕_P P ⊗ D^T_{P1} folgt durch Projektion auf die Summanden A ⊗ D_{P1} von A ⊗ W₁ = ⊕_P A ⊗ D_{P1}. Mit V ∩ (A ⊗ W₁) = T₁ (1.1) ist das der ganze Schnitt mit V.
3. Also hat V ∩ (A ⊗ U) Dimension höchstens 27 − 10 = 17. Die 17 markierten Endpunkttensoren sind unabhängig (Bedingung 6) und liegen darin. Gleichheit, und dim V̄ = 25 − 17 = 8.
4. T₁ ∩ (A ⊗ U) = T₁^T, weil V = T₀ ⊕ T₁ ⊕ T₂ direkt ist und T_c^T ⊆ T_c. Also dim T̄₁ = 7 − 5 = 2, dim T̄₂ = 8 − 6 = 2, mit rechtem Spann W̄₁ bzw. W̄₂.
5. Hätte derselbe Wert λ ≠ 0 in Farbe 1 zwei verschiedene Punkte P, Q, so spannten P ⊗ λ und Q ⊗ λ schon den Rang-zwei-Raum T̄₁, und dessen rechter Spann wäre ⟨λ⟩. Widerspruch. Also bestimmt ū_{t,1} = φ(λ) den Punkt P_{t,1}, und die Klasse P_{t,1} ⊗ (λ, 0) hängt nur von λ ab.
6. (A ⊗ W)/V → (A ⊗ (W/U))/V̄ ist surjektiv, das Ziel hat Dimension 12 − 8 = 4. Die 14 Klassen bilden eine Basis der Quelle, ihre Bilder müssten das Ziel spannen. Sie liegen aber in einer Menge aus 0 und höchstens drei weiteren Vektoren. 4 > 3.

**Eingänge des Quotientenschlusses** (hergeleitet aus der Liste oben): N = 9, w_T = 9, w^T = (6, 5, 6), d^T = (6, 5, 6) mit D^T = 17 aus dem endlichen Test; r = (10, 7, 8), w = (8, 7, 8), l = 0, Farbdirektheit V = T₀ ⊕ T₁ ⊕ T₂, Klassenbasis und die Klassendarstellung in jeder Farbe aus Opus und Astra. Der Schluss braucht weder die konkreten fünf Rahmenmengen noch die fünf unmarkierten Stellen, nur das Profil. Den Punkt P₂ braucht er entgegen Dots Formulierung nicht; P₁ und der Farbe-0-Wert reichen, wie Dot selbst im nächsten Satz schreibt.

### 1.4 Prüfpunkt C: 55, 60 und E₁₁

**Hergeleitet.** Der Restfall selbst benutzt keinen Rangwert kleinerer Breite. Ich habe jede Stelle von `chatgpt-a13-restfall.md` darauf gelesen. Die Bausteine sind:
- die abstrakten Daten bei (13, 14) aus Opus §1.6;
- Lemma H (Fable §4), rein kombinatorisch;
- Astras Lemma „Defekt ≤ 1 ⇒ e_c = 0“ (§3) für w₀ = 8, mit Bezug nur auf triviale Schnitte und die Fano-Geometrie;
- „jede Nichtnullrelation lässt höchstens eine Gerade aus“ (Astra §4, übernommen) für mindestens sechs Geraden;
- eigene Linearalgebra und der endliche Test.

**Hergeleitet.** Eine Stelle verdient Erwähnung. Fables Lemma P zieht die Injektivität von x aus S2, also aus Lemma S, und Lemma S braucht R₂(k) = 5k für k < m, bei m = 13 also die 55 und die 60. Dot benutzt Lemma P **nicht**. Er ersetzt S2 durch die trivialen Punktraumschnitte D_{P0} ∩ D_{Q0} = 0 des terminalen Falls. Das reicht, denn S2 wird dort nur für „verschiedene Punkte, verschiedene Nichtnullwerte“ in einer Farbe gebraucht. Der Ersatz ist korrekt.

**Hergeleitet.** Auch der Anschluss an Opus' Abstieg braucht keine Ränge. Der Abstieg führt abstrakte Daten nach unten. Astras Induktion schließt sie für 8 ≤ m ≤ 12 ohne kleineren Rangsatz aus (Astra §1, letzter Absatz, übernommen). Die Daten bei (13, 14) sind Daten, kein Verfahren, und E₁₁ kommt darin nicht vor.

**Übernommen, nicht Teil dieser Lesung.** Die Startdaten von A₁₃ kommen aus Astras §1-Eingängen bei m = 13 (Restprofile, AF), für die Opus §5 Punkt 2 keine eigene Quelle für m = 13 nennt. Der Weg über ⟨3,2,13⟩ nimmt stattdessen Dots 14er-Kerntest §§2–3 als Eingang. Ob diese Eingänge die 55 benutzen, habe ich nicht untersucht. `lage-n2m.md` §3 führt die direkten Nutzungen der 55 in 13.3 als durch Dots Atlas ersetzt.

### 1.5 Ungenauigkeit ohne Folgen

In Ansatz 2 schreibt Dot, jedes λ ≠ 0 bestimme „in diesen beiden Farben die jeweiligen Punkte P₁, P₂; damit ist auch P₀ bestimmt“. Für die Klasse genügt P₁ (1.3, Schritt 5). Der Satz ist richtig, aber länger als nötig.

### 1.6 Gesamturteil

**Hergeleitet und nachgerechnet.** Der Restfall (10, 7, 8), e = (1, 0, 0), b = 1 bei (13, 14) ist leer, gegeben die Eingänge in 1.1 und 1.4. Der endliche Test ist vollständig und reproduziert sich in einem unabhängigen Nachbau. Der Quotientenschluss trägt mit den Eingängen in 1.3. Weder der Restfall noch sein Anschluss an Opus §1.6 brauchen die 55, die 60 oder die Nichtexistenz von E₁₁. Für A₁₃ bleiben damit nur die Eingänge des Abstiegs offen, nicht der Restfall.

---

## Teil 2: Vermutete Punkte

1. **Vermutet.** Der Quotientenschluss aus 1.3 benutzt nur das Profil (N, w_T, w^T, d^T). Eine Version, die jede Zeile der Profiltabelle direkt behandelt, könnte den Quotiententest ersetzen und nur den universellen Klassentest und die Schranke N ≤ 11 als Rechnung lassen. Die übrigen Zeilen fallen schon an der Spannbedingung, das spricht dafür, dass die Rechnung hier nur eine Vorsortierung leistet.
2. **Vermutet.** Der Restfall eignet sich für eine Lean-Fassung: Die Rechnung umfasst 2 · 2¹⁸ Teilmengen mit kleinen Rängen über F₂, die Herleitung kurze Linearalgebra. Der aufwendige Teil wäre die Formalisierung der Eingänge aus Opus §1.6, nicht der Restfall.
3. **Vermutet.** Die einzige Stelle der A₁₃-Kette mit möglichem Bezug auf die 55 oder die 60 liegt bei den Startdaten (Astras §1 bei m = 13 bzw. Dots 14er-Kerntest §§2–3), nicht im Abstieg und nicht im Restfall. Eine Gegenlesung dieser Eingänge auf Rangbezüge wäre der nächste Schritt.
