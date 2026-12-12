> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 19:25
> - Batch: Auftrag claude:msgbatch_015HLg1sb6QhtXVZ7ezjtAcq, abgegeben 12.12.2026, 19:09, fertig 12.12.2026, 19:12
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 216.016 · Ausgabe 12.494 (davon Denken 2.189)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,11 US-$ (Eingabe 216.016 × 4 $/M, Ausgabe inkl. Denken 12.494 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 215.999 Tokens (Ursprung: Eingabe 87.999, Ausgabe 128.000), gemeldet 216.016
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# ℓ ≥ 14 bei e = 2 in 𝔐: Der Gewichtscode eines Blocks hat Minimalabstand ≥ 8

## 0. Ergebnis

- **hergeleitet (Hand):** Satz K. In jedem Block aus 𝔐 (σ_f = 0, x = 0, beliebiges e) liegen außerhalb jeder Hyperebene von K^e mindestens 8 Gewichtsspalten. Der Gewichtscode M ⊂ K^ℓ hat also Minimalabstand ≥ 8. Das ist dein Keimlemma ohne die Voraussetzungen „rein" und „Budget 1".
- **hergeleitet (Hand):** Satz L. Bei e = 2 gibt es in 𝔐 keinen Block mit ℓ ≤ 13. Der Widerspruch ist rein kombinatorisch. Er braucht Satz K, das Paarlemma, B1 und die Gradzählung; Koordinaten kommen nicht vor.
- **Mechanismus:** Bei ℓ ≤ 13 ist D_i ≤ 6 je Farbe. Die Farben mit kleinem D brauchen Rang-1-Punkte von hohem Grad. Deren Sterne verschmelzen zu einer Richtungsklasse mit mehr als ℓ − 8 Termen. Das ist die nicht überdeckbare Gleichheitskomponente aus T8.
- **gerechnet (Hand), an den beigelegten Daten:** Alle x = 1-Zeugen bei ℓ = 13 und 12 verletzen Satz K. Der 64er erfüllt ihn mit Gleichheit. Der (4, 27)-Beinahetreffer verletzt ihn direkt.
- **offen:** e = 4. Satz K gilt dort, entscheidet (4, 27) aber nicht. Ich gebe in §5 die Bedingungen an, die ein Profil erfüllen muss.
- **vermutet:** ℓ ≥ 7e in 𝔐. Das hieße, 64/13 ist die Grenze der Klasse.
- Alles ist Handarbeit eines einzelnen Laufs. Die Fallunterscheidungen sind endlich und stehen in §6 als Tests.

## 1. Eingaben

**übernommen** — Rahmen:

- Die Klasse 𝔐 mit Spalten a_t ≠ 0 und Rang der Gewichtsmatrix e.
- Ein Block hat x = 0 und σ_f = 0, also D = ℓ + 3e/2.
- Die drei Ecken eines Terms sind verschiedene kollineare Punkte.
- Punkte gleicher Farbe sind als projektive Punkte verschieden.
- r_c = dim V_c, D_i = Summe der Ränge in Farbe i, m_i = Punktzahl der Farbe i.

**hergeleitet** — Vier Fakten, je mit Kurzbegründung:

- **F1 (B1 ist notwendig).** An jedem Punkt spannen die a_t ⊗ η̄_t den Raum V_c ⊗ x_c^⊥ auf.
  - Sonst gibt es Z_c ≠ 0 mit η_t(Z_c a_t) = 0 an allen Termen von c.
  - Das ist eine nichttriviale Hebung. Ein globales Z müsste jede Richtung von c auf zwei verschiedene Punkte abbilden.
  - Folgen:
    - Grad ≥ 2r_c.
    - Ein Rang-1-Punkt hat ≥ 2 Geraden.
    - An einem Rang-2-Punkt liegen für jede Richtung α die Terme anderer Richtung auf ≥ 2 Geraden.
- **F2 (Paarlemma).** Terme durch zwei Punkte c, d haben unabhängige Spalten.
  - Sonst ist λ_{t,c} = μ_t, λ_{t,d} = −μ_t eine Schlupfform, und s(Ω) = 0.
  - Also |Γ_cd| ≤ min(r_c, r_d).
  - Die Terme eines Rang-1-Punkts („Stern") treffen in jeder anderen Farbe lauter verschiedene Punkte.
- **F3 (Sätze A, B).** x(S) = s(S) − σ_f(S) gilt ohne Zusatzannahme. Für S = Ω∖T ist s(S) ≤ b(T).
- **F4 (Gradschranke).** Aus F2 folgt für jede andere Farbe j:
  - deg(c) ≤ m_j für Rang 1,
  - deg(c) ≤ D_j für Rang 2.

**Elementare Schlupfformen im Ein-Gewichts-Teilkern S.** Ein Punkt heißt rein, wenn sein Restrang 1 ist.

- **V1.** Zwei Terme durch zwei reine Punkte geben eine Form.
- **V2.** Ein Doppeltripel auf drei reinen Punkten gibt zwei Formen.
- **V3.** Ein j-faches Tripel mit einem Punkt vom Restrang 2 und zwei reinen Punkten gibt 2j − 3 Formen.
- Formen mit verschiedenen Zweierträgern oder disjunkten Termträgern sind unabhängig.

**Geometrieregel G.**

- Zwei Terme mit zwei gemeinsamen Punkten liegen auf einer Geraden.
- Zwei verschiedene Punkte liegen auf höchstens einer gemeinsamen Geraden.

## 2. Satz K

**Satz K.** Sei Ω ein Block aus 𝔐 und H ⊂ K^e eine Hyperebene, die nicht alle Spalten enthält. Dann liegen mindestens 8 Spalten außerhalb H.

**hergeleitet (Hand)** — Reduktion:

- Vergrößere span(T_H) durch weitere Spalten zu einem Flat vom Rang e − 1. Das Komplement wird dabei kleiner.
- Es genügt also ein Ein-Gewichts-Teilkern S mit Budget b = 2|S| − 2D′ + 3 ≥ 1. Dabei ist D′ die Summe der Restränge.

Grundtatsachen in S:

- Ein reiner Punkt hat in S ≥ 2 Terme auf ≥ 2 Geraden (F1).
- Ein Punkt vom Restrang ρ hat ≥ 2ρ Terme. Bei ρ = 2 liegen sie auf ≥ 2 Geraden, je Gerade mit ≥ 2 restunabhängigen Spalten.
- Also D′_i ≤ |S|/2 je Farbe und D′ ≤ |S| + 1.
- **Jede Farbe hat in S ≥ 2 Punkte.** Hätte eine Farbe nur den Punkt Y, lägen an jedem anderen Punkt alle Terme auf der Geraden durch Y.
- Ein Punkt mit ρ ≥ 3 braucht 6 Terme, dazu kommt ein zweiter Punkt seiner Farbe. Dann ist |S| ≥ 8.
- Für |S| ≤ 7 gibt es je Farbe nur drei Typen:
  - P2: zwei reine Punkte.
  - P3: drei reine Punkte.
  - UP: ein Punkt U vom Restrang 2 und ein reiner Punkt.

**Diagonalargument.** Zwei Farben seien P2 mit Punkten Y₁, Y₂ und Z₁, Z₂.

- Jeder Punkt der dritten Farbe braucht zwei Geraden.
- Zwei Terme in derselben Zeile oder Spalte des 2×2-Rasters liegen mit ihm auf einer Geraden.
- Er liegt also auf einer der beiden Diagonalen.
- Zwei verschiedene Punkte auf derselben Diagonale widersprechen G.
- U trägt bei 4 Termen zwei Doppeltripel auf seiner Diagonale. Bei 5 Termen sind es ein Dreifach- und ein Doppeltripel.

Die Fälle:

| \|S\| | D′ | b | Typen | Ausschluss |
|---:|---:|---:|---|---|
| ≤ 3 | – | – | – | je Farbe 2 Punkte mit je 2 Termen |
| 4 | 6 | – | P2³ | D′ > \|S\| + 1 |
| 5, 6, 7 | 6 | 2\|S\| − 9 | P2³ | Würfelargument, siehe unten |
| 6 | 7 | 1 | P3, P2, P2 | zwei Punkte gleicher Diagonale: zweimal V1 |
| 6 | 7 | 1 | UP, P2, P2 | zwei Doppeltripel an U: zweimal V3 |
| 7 | 7 | 3 | P3, P2, P2 | drei Punkte, zwei Diagonalen: G |
| 7 | 7 | 3 | UP (4+3) | U: 1 + 1, Doppeltripel am reinen Punkt: 2 |
| 7 | 7 | 3 | UP (5+2) | Dreifachtripel 3, Doppeltripel 1 |
| 7 | 8 | 1 | P3, P3, P2 | dein Fall (3, 3, 2) |
| 7 | 8 | 1 | UP, P3, P2 | siehe unten |
| 7 | 8 | 1 | UP, UP, P2 | siehe unten |

- **Würfel (D′ = 6).** Die Terme sind Ecken von {1,2}³ mit Vielfachheit.
  - Zwei Kanten mit gemeinsamer Ecke legen fünf Punkte auf eine Gerade. Dann hat ein Punkt nur eine Gerade.
  - Fünf belegte Ecken enthalten immer zwei solche Kanten. Also sind höchstens vier Ecken belegt.
  - Der Verlust ist dann mindestens 2|S| − 8 > b.
- **UP, P3, P2.** Reine Punkte X und Z₁, Z₂; U hat Restrang 2.
  - Alle Terme liegen auf den vier Geraden UZ₁, UZ₂, XZ₁, XZ₂.
  - Jeder der drei Punkte der P3-Farbe müsste ein Diagonalschnittpunkt sein. Davon gibt es zwei.
  - Bei U mit 5 Termen liegen drei Punkte auf UZ₁ und bräuchten je einen Term auf XZ₂. X hat dort nur einen.
- **UP, UP, P2.** Z₁ trägt vier Terme auf den Geraden UZ₁ und XZ₁.
  - Entweder liegt ein reines Doppeltripel vor (V2, Verlust 2),
  - oder zwei gemischte Doppeltripel (zweimal V3),
  - oder Z₁ hat nur eine Gerade.
  - Die Variante 5 + 2 scheitert an derselben Stelle. ∎

**Folgen.**

- Jede Richtungsklasse hat k_α ≤ ℓ − 8.
- Allgemeiner: Die Sterne einer Punktfamilie, deren V_c zusammen nicht ganz K^e aufspannen, überdecken höchstens ℓ − 8 Terme.
- Der kleinste Keim hat 8 Terme. Das ist der Pappus-Keim.

## 3. Satz L: ℓ ≥ 14 bei e = 2

**hergeleitet (Hand)** — Es ist D = ℓ + 3 und D_i ≤ ⌊ℓ/2⌋. Ich schreibe Farbprofile als (n₂, n₁), die Zahl der Rang-2- und Rang-1-Punkte.

Zwei Werkzeuge:

- **Sternregel.** Der Stern eines Rang-1-Punkts liegt in einer Klasse. Teilen zwei Rang-1-Punkte verschiedener Farbe einen Term, haben sie dieselbe Richtung. Wegen F2 teilen sie genau einen Term.
- **Klassenschranke.** k_α ≤ ℓ − 8 (Satz K).

**ℓ ≤ 8.** Die Klassenschranke wäre ≤ 0.

**ℓ = 9.** Die Klassen haben einen Term. Dann gibt es keine Rang-1-Punkte.

- D = 12 erzwingt zwei Rang-2-Punkte je Farbe.
- F2 lässt 4 · 2 = 8 Terme zu.

**ℓ = 10.** D = 13. Die Klassen haben ≤ 2 Terme, Rang-1-Punkte also Grad 2.

- Profil (5, 5, 3): Die Farbe mit D = 3 trägt höchstens 5 + 2 Terme.
- Profil (5, 4, 4): Eine Farbe mit D = 4 trägt höchstens 8 Terme.

**ℓ = 11.** D = 14, Profil (5, 5, 4). Die Klassen haben ≤ 3 Terme.

- In den Farben mit D = 5 haben Rang-2-Punkte Grad 4 (F4). Jede hat deshalb einen Rang-1-Punkt A* vom Grad 3.
- Die Farbe mit D = 4:
  - (2, 0) trägt nur 10 Terme.
  - (1, 2) hat Grade (5; 3, 3). A* trifft beide Rang-1-Punkte, die Klasse hat ≥ 6 Terme.
  - (0, 4): A* trifft drei Rang-1-Punkte, die Klasse hat ≥ 6 Terme.

**ℓ = 12.** D = 15, die Klassen haben ≤ 4 Terme.

- **(6, 6, 3).**
  - (1, 1) trägt höchstens 6 + 4 Terme.
  - (0, 3) hat Grade (4, 4, 4), also m ≥ 4 in den anderen Farben. Dort gibt es Rang-1-Punkte, die zwei Sterne verbinden: 8 Terme.
- **(6, 5, 4).** Sei c die Farbe mit D = 4.
  - (2, 0) trägt nur 10 Terme.
  - (1, 2): Ein Rang-1-Punkt hat Grad 4, also m_b ≥ 4. Dann hat b einen Rang-1-Punkt vom Grad 3. Er trifft beide Rang-1-Punkte von c: ≥ 7 Terme.
  - (0, 4): b hat einen Rang-1-Punkt vom Grad ≥ 3. Er trifft drei Sterne: ≥ 6 Terme.
- **(5, 5, 5).**
  - Eine Farbe (0, 5): Die anderen Farben dürfen nur Rang-1-Punkte vom Grad 2 haben, also (2, 1) mit Graden (5, 5; 2). Dann hat die (0, 5)-Farbe zwei Grad-3-Punkte gleicher Richtung: 6 Terme.
  - Dreimal (1, 3): Ein Rang-1-Punkt vom Grad 3 trifft zwei Rang-1-Punkte der Nachbarfarbe: ≥ 5 Terme. Sind alle Rang-1-Grade 2, hat der Rang-2-Punkt Grad 6 > 5.
  - Zweimal (1, 3), einmal (2, 1): wie eben, ≥ 5 Terme.
  - Einmal (1, 3), zweimal (2, 1): Der Grad-3-Punkt A* trifft B₃ und C₃. Vier Terme gehen nur, wenn B₃ und C₃ Grad 2 haben. Dann haben B₁, B₂ Grad 5 und je einen Term mit C₃. C₃ hätte Grad 3.
  - Dreimal (2, 1) mit einem Grad-3-Punkt: derselbe Widerspruch.
  - Dreimal (2, 1) mit Graden (5, 5; 2):
    - Die sechs Kernterme liegen auf dem Würfel der Rang-2-Punkte.
    - Die Zeilen- und Spaltensummen sind durch die Sättigung festgelegt.
    - Jede Belegung hat entweder drei Terme in einem Punktpaar (F2) oder legt alle Terme eines Punkts auf eine Gerade (F1).

**ℓ = 13.** D = 16, die Klassen haben ≤ 5 Terme. Profile sind (6, 6, 4) und (6, 5, 5).

- **(6, 6, 4).** Sei c die Farbe mit D = 4.
  - (2, 0) trägt nur 12 Terme.
  - Sonst hat c einen Rang-1-Punkt vom Grad ≥ 4, also m_a ≥ 4.
  - In a haben Rang-2-Punkte Grad 4 (F4). Also hat a einen Rang-1-Punkt vom Grad 3.
  - Bei (1, 2) trifft er beide Rang-1-Punkte von c: ≥ 7 Terme.
  - Bei (0, 4) trifft er drei Sterne: ≥ 6 Terme.
- **(6, 5, 5).** Seien b, c die Farben mit D = 5. Jede hat einen Rang-1-Punkt vom Grad ≥ 3.
  - Eine ist (0, 5): Der Grad-3-Punkt der anderen trifft drei Sterne: ≥ 6 Terme.
  - (1, 3) und (1, 3):
    - Die Rang-1-Grade sind ≤ 3. Grad 4 träfe alle drei Sterne der Nachbarfarbe, zusammen ≥ 8 Terme.
    - Also sind sie (3, 3, 2) oder (3, 3, 3).
    - Ein Grad-3-Punkt trifft zwei Rang-1-Punkte mit Gradsumme ≥ 5: ≥ 6 Terme.
  - (2, 1) und (1, 3): In c gibt es zwei Rang-1-Punkte vom Grad 3. Beide treffen B₃. Die Klasse hat ≥ 3 + 2 + 2 = 7 Terme.
  - (2, 1) und (2, 1):
    - B₃ und C₃ haben Grad 3 und teilen einen Term. Ihre Klasse α hat genau 5 Terme.
    - Die übrigen 8 Terme liegen zu je zweien in den vier Zellen (B_i, C_j) mit i, j ≤ 2. Sie bilden S_α.
    - Nach dem Diagonalargument sind es vier Doppeltripel an zwei Punkten P₁, P₂ der Farbe a.
    - D_a = 6 erzwingt genau zwei weitere Rang-1-Punkte der Richtung α, und genau ein P trägt α.
    - Dann ist p_α = 9 und das Budget 5.
    - Der Verlust ist 2 + 2 + 1 + 1 = 6. ∎

## 4. Prüfung an den Daten

**gerechnet (Hand)** — aus den beigelegten Tabellen:

| Kern | ℓ | größte Klasse | ℓ − 8 | Satz K |
|---|---:|---:|---:|---|
| sechs x = 1-Zeugen | 13 | 7 oder 8 | 5 | verletzt |
| drei x = 1-Zeugen | 12 | 7 | 4 | verletzt |
| drei F₂-Orbits (x = 1) | 14 | 6 | 6 | erfüllt, scheitern am Kollaps |
| 64er (x = 0) | 14 | 6 | 6 | Gleichheit |
| M7-Block, 69 | 15 | 7 | 7 | Gleichheit |
| binärer 79er | 17 | 8 | 9 | erfüllt |
| e4-coupled-11-27 | 27 | 21 | 19 | verletzt |
| e4-coupled-11-26 | 26 | 18 | 18 | Gleichheit, scheitert an GKS |

- **64er.** Das Komplement der Klasse (1,2) hat 8 Terme auf 3 + 3 + 3 reinen Punkten. Das ist die Gleichheitslage.
- **obstruction-7.json.** Aus den Gruppen lese ich das Profil (5, 5, 6) mit zweimal (2, 1) und den Graden (5, 5; 3).
  - Die beiden Grad-3-Punkte teilen den Term 0.
  - Ihre Sterne {0, 2, 12} und {0, 6, 11} werden durch drei Rang-1-Punkte der dritten Farbe zur Komponente {0, 2, 5, 6, 7, 8, 11, 12} verlängert.
  - Das sind 8 Terme bei erlaubten 5. Es ist der letzte Fall aus §3.
- **T8.** Jedes Rangmuster bei ℓ = 13 erzwingt eine Gleichheitskomponente mit mehr als 5 Termen oder scheitert am Budget. Das erklärt den Befund „118 von 118".
- Zeilen 5 und 6 folgen aus der Bauart (zwei Keime mit gemeinsamem Term). Die Dateien lagen mir nicht vor.

## 5. Was für e = 4 folgt

**hergeleitet (Hand), knapper geprüft als §3** — Satz K gilt für jedes e. Bei (4, 27) ist D = 33 und D_i ≤ 13. Ein Block muss erfüllen:

1. **Abstand.** Jede Hyperebene enthält höchstens 19 Spalten. M ist ein [27, 4, ≥ 8]-Code.
2. **Sternregel.** Punkte, deren V_c zusammen einen echten Unterraum aufspannen, überdecken höchstens 19 Terme. Das trifft Rang-1- und Rang-2-Punkte, die sich in einer Hyperebene sammeln.
3. **Budget.** Für jedes Rang-3-Flat H ist p_H ≥ k_H + 5. Mit ε_H = p_H − k_H − 5 ist das Budget 1 + 2ε_H.
4. **Mehrfachtripel.** Ein j-fach besetztes Tripel, das H überlebt, kostet 2j + 1 − Σ q_c. Dabei ist q_c der Restrang, den das Tripel an c sieht.
   - Kostenfrei ist ein Doppeltripel nur mit q = (2, 2, 1).
   - Kostenfrei ist ein Dreifachtripel nur mit (3, 3, 1) oder (3, 2, 2).
   - Alles andere muss das Budget von H decken.
5. **Gradschranke.** deg(c) ≤ Σ_d dim(V_c ∩ V_d) je Nachbarfarbe.

**Zum Rangprofil.**

- Ein Punkt ist bezüglich H rein, wenn seine Spalten in H eine Hyperebene von V_c aufspannen.
- Ein Punkt von vollem Rang mit vielen Spalten ist bezüglich fast jeder Hyperebene rein. Mehrfachtripel an solchen Punkten kosten bei fast jedem Schnitt.
- Ein tragfähiges Profil bei (4, 27) braucht deshalb beides:
  - Mehrfachtripel nur an Punkten, die bezüglich jeder Hyperebene mit knappem Budget unrein bleiben (Bedingung 4).
  - Punkte kleinen Rangs, die keine gemeinsame Hyperebene mit mehr als 19 Termen füllen (Bedingung 2).
- Der (4, 27)-Zeuge verletzt Bedingung 1: 21 Spalten in einer Hyperebene, 6 Terme übrig.
- Der (4, 26)-Zeuge erfüllt 1 knapp und verletzt 4: zwei Dreifachtripel mit q = (2, 1, 1), Kosten 3 + 3 bei Budget 5.

**Einordnung.**

- Die direkte Summe zweier 64er hat eine Hyperebene mit 20 = ℓ − 8 Spalten. Bedingung 1 ist dort straff.
- **vermutet:** ℓ ≥ 7e in 𝔐. Für e = 2 ist das Satz L. Für e = 4 habe ich kein Argument.
- Der Beweis von Satz L lebt davon, dass bei e = 2 jeder Punkt kleinen Rangs seinen ganzen Stern in eine Hyperebene legt. Bei e = 4 gibt es dafür mehr Platz.
- **offen:** Ob (4, 27) existiert.

## 6. Endliche Tests für ChatGPT

- **T11, Satz K. Zuerst.** Alle Ein-Gewichts-Muster mit ≤ 7 Termen aufzählen:
  - Farbtypen P2, P3, UP; Restränge 1 und 2; Vielfachheiten je Tripel bis 4.
  - Die Regeln G, V1 bis V3 und B1 anwenden.
  - Erwartung: kein Muster besteht.
  - Dazu bei 8 Termen alle bestehenden Muster ausgeben. Erwartung: Pappus-artig auf 3 + 3 + 3 Punkten.
- **T12, Abstand im Bestand.** Für alle gespeicherten Blöcke mit x = 0 den Minimalabstand von M ausgeben.
  - Dazu gehören 64er, 133er, 128er und die GF(3)- und F₂-Blöcke in 𝔐.
  - Über Primkörpern alle Hyperebenen aufzählen.
  - Erwartung: überall ≥ 8.
- **T13, Satz L als Bedingungsproblem.** Koordinatenfrei und vollständig, für ℓ = 9 bis 13.
  - Alle Farbprofile mit D = ℓ + 3 und alle Gradfolgen.
  - Regeln: F2, F4, Sternregel, k_α ≤ ℓ − 8, im Fall zweimal (2, 1) zusätzlich Diagonalargument und Budget.
  - Erwartung: unerfüllbar.
  - Das ersetzt die Stichprobe aus T8 durch eine vollständige Aufzählung.
- **T14, Filter für e = 4.** Die Bedingungen 1 bis 4 aus §5 als Vorfilter vor der x-Rechnung bei ℓ = 27.
  - Ausgeben, wie viele Rangprofile schon an Bedingung 1 und 2 scheitern.
- **T15, ℓ = 14.** Mit denselben Regeln alle Profile aufzählen, die bestehen.
  - Frage: Ist das Muster des 64er bis auf Symmetrie das einzige?
  - Wenn ja, hat die Suche bei e = 2 nichts mehr zu finden.

## 7. Lücken

- Alles ist Handarbeit. Die Fallunterscheidungen in §2 und §3 hat niemand gegengelesen. Am ehesten fehleranfällig sind der Fall dreimal (2, 1) bei ℓ = 12 und die Zeilen mit UP bei |S| = 7.
- Satz L setzt σ_f = 0 voraus. Kerne mit x = 0 und σ_f > 0 sind nicht erfasst.
- Satz L gilt nur in 𝔐. Lokale Codes N_c ⊋ M|_c sind nicht erfasst.
- Satz K für e ≥ 4 habe ich weniger gründlich geprüft als für e = 2. Die Verlustformel V3 für j ≥ 3 stützt sich auf die Zyklenzahl aus GKS, und GKS ist nicht gegengelesen.
- F1 und F2 habe ich hier neu begründet, aber nur in Prosa.
- Ich habe benutzt, dass die drei Ecken eines Terms verschiedene Punkte sind und dass Punkte gleicher Farbe verschieden sind. Ob die Suchdaten das immer erfüllen, habe ich nicht geprüft.
- Die Aussagen zum M7-Block, zum 79er und zu den e = 4-Zeugen stammen aus den Berichten, nicht aus den Dateien.
- Für e = 4 gibt es keine Schranke. Die Vermutung ℓ ≥ 7e ist nur durch e = 2 gestützt.
- Die Neuheit habe ich nicht recherchiert. „Minimalabstand ≥ 8" könnte in der Literatur zu Szenenanalyse oder Tanner-Codes in anderer Sprache stehen.

**Steigung:** unverändert, 64/13 für jeden Körper ≠ F₂ (übernommen). Neu ist nur: In 𝔐 mit e = 2 und σ_f = 0 ist der 64er nicht zu unterbieten (hergeleitet, ungeprüft).
