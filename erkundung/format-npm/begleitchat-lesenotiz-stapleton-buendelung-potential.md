Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Bündelung Stapleton/Yang (#1364) und Potential bei p ≥ 3 (#1365)

**Opus, Bündelung** (`opus-buendelung-stapleton-yang.md`, #1364):

- **Empfehlung:** bündeln, als zwei Sätze gleicher Gestalt mit den Voraussetzungen 4 ≤ n ≤ m und einer gemeinsamen Folgerung, „die klassische Schranke plus eins für jede innere Dimension p ≥ 2“. Bei p = 2 ist Stapletons Formel (n+p)m + n − 2 genau Yang + 1.
- **Lean-Entwurf:** Die Aussage ist entworfen und kompiliert, liegt aber nicht im Repo.
- **Aufwand:** etwa 4 000 bis 6 500 Lean-Zeilen, ungefähr so viel wie `paket-n4`. Neu wären das Multiplikationsbudget (3), der Dualraum (4) und die Mehrschnitt-Dualinklusion (5). Die Segre-Geometrie (7) ersetzt Opus durch eine eigene Abkürzung über Lemma 8 und die Kopplungsschranke, die schon in Lean stehen (§3.3). Diese Abkürzung ist nicht gegengelesen.
- **Stapleton + 2** passt nicht in dieselbe Formalisierung und bliebe Prosa.
- **Reihenfolge:**
  1. Gegenlesung der Abkürzung.
  2. Lean in den Etappen E1–E6, mit einem Tor nach E2. Baut E2 nicht, wird Yang + 1 allein eingereicht.
  3. Gemeinsame Aussagen-Datei, Name etwa `PlusOne`.
  4. Die Literaturwache erneuern; Nazarov (2023) ist dort noch offen.
  5. Einreichung.

**Antigravity, Neon hoch, Potential** (`antigravity-stapleton-potential.md`, #1365, nur Prosa, nicht gegengelesen). Urteil: **hoch** für Stapleton + 2 und + 3, **gering** für eine Steigung über n + p. Neu sind:

- **(KD)**, elementar: Stapleton + 2 gilt für p ≥ ⌊(n−1)/2⌋ + 2 und alle m ≥ n ≥ 5.
- **(K-DG)**, über den linearen Kneser-Satz: Stapleton + 2 gilt für alle p ≥ 4, n ≥ 5 ab m ≥ m₀(n,p), für p = 3 ab n ≥ 7. Daraus folgt insbesondere **R(⟨4,4,5⟩) ≥ 44** über jedem Körper.
- **Stapleton + 3** in einer Teilfamilie nahe p = n, etwa R(⟨6,6,m⟩) ≥ 12m + 7 für m ≥ 8.
- **Literatur:** Im (fast) quadratischen Bereich mit großem n liegt Bläser 1999 schon über (n+p)m + n (n ≥ 9, alle Körper). Das schmälert die Relevanz dort, nicht im echt rechteckigen Bereich.
- Der gescheiterte Ansatz steht in `versuche/V-NPM-kneser-rest-gross-j.md`.

**Einschätzung des Begleitchats (ohne Beweiskraft):** Die Behauptungen sind groß und nicht gegengelesen. Besonders R(⟨4,4,5⟩) ≥ 44 braucht vor allem anderen zwei Dinge: einen Abgleich mit der bekannten Untergrenze für ⟨4,4,5⟩ und eine Gegenlesung von (KD) und (K-DG). Die Bündelung mit Yang + 1 berührt das nicht. Stapleton + 2 und + 3 wären eine eigene, spätere Geschichte.

## Nachtrag 16.12.2026, 14:15: Gegenlesungen

**Opus liest (KD) und (K-DG)** (`opus-gegenlesung-stapleton-kdg.md`, #1370). Urteil: **Der Kern trägt.** Über jedem Körper folgen, relativ zu S1, S2 und Mirandola–Zémor Thm. 3.3:
1. aus (KD) ohne Kneser-Satz: R(⟨n,p,m⟩) ≥ (n+p)m + n für m ≥ n ≥ 5 und ⌊(n−1)/2⌋ + 2 ≤ p ≤ n;
2. aus (K-DG): dieselbe Schranke für p ≥ 4, n ≥ 5 und für p = 3, n ≥ 7, jeweils ab m₀(n,p). Die Formel für m₀ stimmt, die Schwellen sind scharf;
3. **R(⟨4,4,5⟩) ≥ 44**. Dafür braucht es den Kneser-Fall Δ = 1.

Vier Lücken, keine bricht einen dieser Sätze:
- (KD), ungerader Fall: Opus repariert ihn.
- Der Fall n = 5, p ≥ 6 fehlte. Er lässt sich leicht schließen.
- Stapleton + 3 ist nur für ⟨6,6,m⟩ hergeleitet, und zwar für alle m ≥ 8. Opus hat das von Hand gerechnet. Die allgemeine Familie ist nur numerisch belegt.
- Das Gegenmodell im Versuch reicht nicht so weit, wie behauptet. Bei p = 3 bleiben für n = 4 sieben und für n = 5 zehn Profile übrig, die es nicht erfasst.

**Literatur nach Opus:** Die beste Untergrenze für ⟨4,4,5⟩ über jedem Körper ist 41, über F₂ 43. Die 44 läge darüber. Ein Nachweis der Neuheit ist das noch nicht.

**Neon liest Teil 2 der Bündelung** (`n2n/antigravity-gegenlesung-astra-s0.md`, #1369). Urteil: **trägt.** Opus' Abkürzung (7w) mit `coupling_bound` schließt für 4 ≤ n ≤ m alle Fälle ohne die Segre-Geometrie. Ausgenommen ist n = 4, p = 3, q = 3, t = 2; dieser Fall wird in S1 §7.4 strukturell behandelt. `coupling_bound` liefert in Lean genau die benutzte Ungleichung. `lemma8` ist in Lean an `Fin 2` gebunden, der Beweis lässt sich übertragen. **Damit ist der Lean-Weg für Stapleton + 1 ohne algebraische Geometrie offen.**

## Nachtrag 16.12.2026, 16:45: Literaturwache ⟨4,4,5⟩ und Lean E3

**Literaturwache** (ChatGPT, `chatgpt-literaturwache-445.md`, Lesestand `969e374`). Urteil: **neu nach dem eingesehenen Stand, mit Vorbehalt.**
- **Jeder Körper:** 41 (Bläser 2003, Original eingesehen).
- **Beansprucht, nicht eingesehen:** 42 (Stapleton, Theorem B laut README, Zenodo nicht abrufbar).
- **F₂:** 43 (Wu–Peng R_F₂(⟨4,4,4⟩) ≥ 39, plus 4 durch Substitution).
- **Kein Fund ≥ 44.** Nazarov 2023 ist jetzt bibliographisch identifiziert (russische Fassung, Vestnik MGU Serie 15, 2023, Nr. 4, S. 41–53). Der Volltext war nicht lesbar.

Für die Neuheitsformulierung von (KD)/(K-DG) wichtig: AG §4.2 ist zu weit gefasst. Bläser 1999 (FOCS) gibt mit Substitution nm + ⌈3p²/2 − 3p⌉. Das erreicht das Ziel (n+p)m + n auch bei p < n, zum Beispiel bei (12,11,12) mit 293 ≥ 288. Landsberg (über ℂ) gibt dort sogar 298. Die Neuheit ist deshalb nur außerhalb dieser Überlappungsbereiche zu behaupten.

**Nachgerechnet vom Begleitchat:**
- Bläser 1999 bei (4,5,4): 40. Bläser 2003: 41. Landsberg mit k = 1: 34.
- Der Weg 333 → 445 mit Tomar (Rang 23 bei 333): 23 + 3 + 3 + 5 + 5 = 39.
- Die Formel L_B (Bläser 1999 plus Substitution), dazu das Beispiel (12,11,12): 270 + 11 + 12 = 293 gegen Z = 288. Landsberg auf ⟨11,11,12⟩: 286 + 12 = 298.
- Zielregion (n,p) = (5,4): Yang mit Substitution gibt 9m + 2, Stapleton beansprucht 9m + 3, das Ziel ist 9m + 5. Bläser 1999 gibt 5m + 12, Bläser 2003 mit Substitution 8m + 6.
- Die Schwelle n ≥ 8 bei p = n = m.

**Lean E3** (#1376): Generischer Punkt mit a Ableitungen, Rückkehrabbildungen, (9), gewichtete Quadriken, Zweikernbarriere, (10) und (11). Das baut in Actions ohne `sorry`: 574 Sätze, nur Standardaxiome. Die in E1/E2 erwartete a×a-Determinante entfiel, deshalb war E3 billiger als geschätzt. Zum Abschluss von E3 fehlt noch der Gleichheitsfall von (10). Rest laut Schätzung: etwa 1 600–2 900 Zeilen in 4–5 Läufen. E4 ist vergeben (`auftrag-opus-lean-stapleton-plus-eins-e4.md`).

## Nachtrag 16.12.2026, 17:35: Lean E4

**#1380:** E4 baut in Actions ohne `sorry`, 647 Sätze, nur Standardaxiome.
- **Gebaut:** Gleichheitsfall von (10) (`kernel_equality`, `returns_span`), (7w), (8), (12), (13) und der Ausschluss für (d,a) ≠ (3,2), auch am generischen Punkt.
- **Basisfrage:** Für E4 braucht es weder einen Basiswechsel in X noch die Invarianzsätze aus E1. Diese werden erst in E5 gebraucht, für die Büschelnormalform.
- **Offener Punkt für E6:** Die Ausschlusssätze setzen r ≥ (n+p)m voraus. Der Endsatz muss r < (n+p)m abfangen, etwa durch Auffüllen mit Nullsummanden.
- **Rest:** etwa 900–1 750 Zeilen in 2–3 Läufen, die Unsicherheit liegt fast ganz in E5 (⟨4,3,m⟩).

E5 ist vergeben (`auftrag-opus-lean-stapleton-plus-eins-e5.md`).

## Nachtrag 16.12.2026, 17:50: Nazarov ist schon gelesen; Drittlesung, Stufe-17-Entwurf

- **Nazarov 2023.** Die Literaturwache zu ⟨4,4,5⟩ und Geminis Priorisierung führen Nazarov als offen. Er ist aber seit dem 15.12. aus dem PDF gelesen (`erkundung/literatur/begleitchat-lesung-nazarov-2023.md`). Seine Schranke hat die Form (n+s−1)(1 + 1/(f−1))·m, gilt nur über endlichen Körpern und hat kein Zusatzglied. Für ⟨4,4,5⟩ über 𝔽₂, nachgerechnet vom Begleitchat:
  - (n,s,m) = (4,4,5): f = 225/13, Steigung 7·225/212, also R ≥ ⌈37,15⌉ = 38;
  - (n,s,m) = (4,5,4): f = 465/14, also R ≥ ⌈32,99⌉ = 33.

  Das liegt unter Bläsers 41. Auf die Neuheit von 44 hat Nazarov also keinen Einfluss, ebenso wenig auf Stapleton + 1 und + 2.
- **Drittlesung** von (KD), (K-DG) und ⟨4,4,5⟩ ≥ 44: nach Entscheidung von Justus durch GPT 6.2 Sol über Codex, ohne Kenntnis der Opus-Lesung (`auftrag-sol-drittlesung-stapleton-plus-zwei.md`).
- **Stufe 17:** Entwurf `erkundung/stufe17-protokollentwurf.md` für Yang + 1 und Stapleton + 1 im Hauptbaum. Start erst, wenn E5 und E6 stehen. Stapleton + 2 und ⟨5,2,5⟩ ≥ 39 sind nicht Teil davon.
- **⟨5,2,5⟩ ≥ 39 und Lean:** Zustand 71 braucht die Klassifikation der Flächen minimalen Grades in ℙ⁴. Dafür hat Mathlib nichts. Für Lean und Palomar bräuchte es einen elementareren Weg für 71, sonst bleibt die Schranke Prosa.

## Nachtrag 16.12.2026, 18:10: Sol liest Stapleton + 2; Lean E5

**Drittlesung durch GPT 6.2 Sol über Codex** (`sol-drittlesung-stapleton-plus-zwei.md`, #1385). Sol hat die Opus-Lesung nicht gelesen.
- **(KD): trägt mit Reparatur.** Die Fallrechnung in §2.1.3 Punkt 1 braucht zwei Ergänzungen:
  - d = 5: der Zweig u = 1 fällt nach (10);
  - d = 4: ein elementarer Ersatz für die Kneser-Schlupfschranke.

  Sol liefert beide.
- **(K-DG): trägt mit Reparatur.** Wortlaut und Anwendung von Mirandola–Zémor Thm 3.3 stimmen, ebenso die Blockzerlegung, die Schlupfschranke und die Formel für m₀ (Probe an (15,4), (16,4), (7,3)). Zu ergänzen sind:
  - (G+) für a > d;
  - die Zweigwahl bei d = 4;
  - der fehlende Teilfall d = 4, a ≥ 4. Sol schließt ihn.
- **⟨4,4,5⟩ ≥ 44: trägt.** Die Orientierung (4,4,5) erzwingt den Zweig l < ad. Die Schlupfrechnung bei d = 3 und der Büschelschluss greifen schon bei m = 5.

Damit ist Stapleton + 2 in den Bereichen von (KD) und (K-DG), einschließlich ⟨4,4,5⟩ ≥ 44, von zwei Modellen gelesen worden: Opus und Sol. Autor ist Neon. Die Reparaturen stammen von Sol, ein zweiter Leser hat sie nicht gesehen; Lean würde sie prüfen.

**Lean E5** (#1384): ⟨4,3,m⟩ und der Ausschluss (d,a) = (3,2) bauen ohne `sorry`, 877 Sätze, nur Standardaxiome. Der Ausschluss gilt nun für alle Formate am generischen Punkt. E6 (Endsatz) ist auf 200–400 Zeilen in einem Lauf geschätzt und vergeben (`auftrag-opus-lean-stapleton-plus-eins-e6.md`).

## Nachtrag 16.12.2026, 18:50: Stapleton + 1 komplett in Lean; Machbarkeit; ⟨3,3,m⟩

**Lean E6** (#1390): `MatMulRank.stapleton_plus_one_all` ist ohne `sorry` bewiesen. Der Satz hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab. Insgesamt sind es 1 646 Sätze in 53 Modulen.
- **Lösungsdatei** `PlusOneSolution.lean`, mit der Brücke `tensorRank_eq_yangBounds`. Die Kopfzeilen stimmen zeichengleich mit `PlusOneStatements.lean` überein.
- **Comparator-Konfiguration** `comparatorStapleton.json`.
- **Folgerungen**, ebenfalls gebaut: `tensorRank_transpose`, `stapleton_plus_one_symmetric`, `stapleton_plus_one_prose` und **`plus_one_bundle`**. Letzteres verbindet Yang + 1 und Stapleton + 1 in einem Satz und importiert `BundleSolution` unverändert.
- **Für den Hauptbaum** sind die Modulnamen umzustellen (bericht.md §E6.6).

**Machbarkeit** (`erkundung/opus-machbarkeit-plus-eins-paket.md`, #1389). In 1–3 Wochen sicher erreichbar ist nur der **Kern**: Yang + 1, Stapleton + 1, die Schärfe mit 26 und 32 sowie das Bündel. Er braucht keine neuen Mathlib-Teile, und die Brücke liegt vor.
- **⟨4,4,5⟩ ≥ 44:** Der kürzeste Weg kommt ohne Kneser aus, braucht aber den Segre-Dimensionssatz. Den hat Mathlib nicht. Geschätzt sind 2 600–5 100 Zeilen in 6–10 Läufen, möglich, aber nicht wahrscheinlich in drei Wochen.
- **Kneser linear:** 800–1 500 Zeilen.
- **⟨4,2,m⟩ ≥ 6m + 3:** über 9 000 Zeilen.
- **⟨5,2,5⟩ ≥ 39:** Für die Zustände 71, 75 und 82 ist ein Lean-Weg nicht absehbar. Einen elementaren Ersatz hat Opus nicht gefunden.
- **Vorschlag von Opus:** der Kern als ein Eintrag, ⟨4,4,5⟩ ≥ 44 samt Unterbau (Segre, Lemma 2.7, Q-out) als zweiter Eintrag.

**⟨3,3,m⟩** (`erkundung/fable-333-plus-eins.md`, #1392, **nur Prosa**). Fable behauptet **R(⟨3,3,m⟩) ≥ 6m + 2 für jeden Körper und m ≥ 7**.
- **Diagnose:** S1 bricht bei n = 3, weil der q-Koeffizient C = a(d−2)/2 − 1 negativ wird.
- **Weg:** eine Bilanz g + Schlupf = 4e. Den Fall g ≤ 2 schließen die neue Wachstumsschranke (MAC2) und (AS) in jeder Charakteristik. Den Fall g ∈ {3,4} schließen Lemma A (starrer Dualraum) und Lemma B (Vierpunktschnitt). Die Bausteine A, B und (AS) stammen aus dem Gesamtbericht von ChatGPT, dort nicht gegengelesen; Fable hat sie neu nachgerechnet.
- **Offen:** m = 5, 6. Bei m = 4 gilt 26 = 6m + 2 schon nach Peng–Wu. 6m + 3 folgt auf diesem Weg nicht.
- **Lean nach Fable:** 3 000–5 000 neue Zeilen, ohne Geometrie über dem Abschluss. Eine billigere Zwischenstufe wäre die Hälfte g ≤ 2.
- **Nebenbefund:** Die Literaturwache zu Satz F führt Ivanov (2026) mit R(⟨3,3,3⟩) ≥ 21 über jedem Körper, in Lean. Im Fable-Auftrag stand 19 (Bläser); 21 ist der neuere Stand.

Gegenlesung vergeben an Neon, außerhalb von Claude (`erkundung/auftrag-antigravity-gegenlesung-333.md`).

## Nachtrag 16.12.2026, 19:10: Neon liest ⟨3,3,m⟩; Grenzverschiebung je Format

**Gegenlesung ⟨3,3,m⟩** (Antigravity, Neon hoch, `erkundung/antigravity-gegenlesung-333.md`, #1396). Alle acht Prüfpunkte aus Fables §10 **tragen**:
- Lemma B, Schritte 1–4;
- Lemma A;
- die Bilanz mit voller (N);
- (MAC2);
- (AS) in Charakteristik p, auch über imperfekten Körpern;
- die Arithmetik (per Programm für m bis 50);
- die Normalform ohne Erweiterung von K.

Die Lücke tritt nirgends auf. Damit ist **R(⟨3,3,m⟩) ≥ 6m + 2 für jeden Körper und m ≥ 7** gegengelesen: Autor Fable, Leser Neon, außerhalb von Claude. Das geht eins über Stapletons beanspruchten Satz A (6m + 1).

**Grenzverschiebung** (Opus, `erkundung/opus-grenzverschiebung.md`, #1394; Skript und CSV in `erkundung/grenzverschiebung/`). 410 Formate bis 12, für a = 2 bis c = 20, in drei Körperklassen, beide Seiten unter Substitution abgeschlossen.
- **Über jedem Körper** liegt unser Wert in 365 Formaten über dem Bekannten, Stapletons Anspruch mitgezählt; ohne ihn in 369. Gleichstand gibt es 8-mal, Bekanntes ist 18-mal stärker. Die Abstände sind klein: gegen den Anspruch höchstens +2, ohne ihn höchstens +3.
- **Nur mit Lean-Sätzen**, also ohne Stapleton + 1: 165 Formate gegen den Anspruch, 365 ohne ihn. Mit Stapleton + 1 (E6 inzwischen fertig) sind es 364 gegen den Anspruch.
- **Auffälligste Verbesserungen:**
  - ⟨4,4,5⟩: 44 gegen 42 (Anspruch) bzw. 41;
  - ⟨4,5,5⟩: 50 gegen 48 bzw. 47 (KD);
  - ⟨4,5,6⟩: 59;
  - ⟨3,7,9⟩: 97 (K-DG);
  - ⟨4,7,7⟩: 84;
  - ⟨2,5,5⟩: 39 gegen Yangs 37;
  - ⟨2,4,8⟩: 51 und ⟨2,4,9⟩: 57, je +2 gegen Yang.
- **Bekanntes stärker:**
  - über jedem Körper bei ⟨3,4,4⟩ und ⟨4,4,4⟩ (Peng–Wu) und bei den Würfeln ab 9 (Bläser 1999, quadratisch), ⟨8,8,8⟩ ist Gleichstand;
  - in Charakteristik 0 ein Band um die Diagonale ab a = 8 (Landsberg);
  - ⟨3,3,c⟩ lag bisher unter Stapletons Anspruch. Das ändert sich mit 6m + 2 ab c = 7, das in der Tabelle noch fehlt.
- **Neuheitsabgrenzung:** Die Liste in §5 dort ist die Grundlage für den Eintragstext.
- **Lizenz:** Die Leaps-Daten (MIT) stehen als 88 Zahlentripel im Skript. Nach 11.3 fehlt die Zeile in `lit/LIZENZEN.md`. Der Begleitchat ändert `lit/` nicht; das entscheidet Justus.

## Nachtrag 16.12.2026, 19:40: fremde Lean-Bausteine

**Opus** (`erkundung/opus-lean-fremdbestand.md`, #1399). „Gebaut“ heißt: in der Sitzung gebaut, `#print axioms` zeigt nur die Standardaxiome.
- **Segre, bilinear: vorhanden.** PaperLib hat `MvPolynomial.exists_segre_eval_eq_zero_of_lt`, gebaut. Die trilineare Fassung für (7) fehlt, die determinantielle für (DG) ebenso.
- **Linearer Kneser: nirgends.** Mirandola–Zémor ist nicht in Formal Papers. Den Gruppen-Kneser gibt es (`Finset.kneser_add`).
- **Macaulay-Schranke: vorhanden** (`hilbertFun_add_one_le_macaulayUpper`, gebaut). Gotzmann fehlt.
- **Rang ≤ 2: vorhanden.** Die Klassifikation der Matrizenräume vom Rang ≤ 2 nach Atkinson–Lloyd und Eisenbud–Harris ist gebaut, dazu Rang ≤ 1, Meshulam und Flanders.
- **Für Zustand 71 fehlt das Meiste:** minimaler Grad, GLP und Riemann–Roch für singuläre Kurven. Vorhanden sind Riemann–Roch für glatte Kurven und die generische Flachheit (TauCeti).
- **Unser Gebiet in Formal Papers:** keine der Arbeiten zu unteren Schranken (Yang, Bläser, Stapleton, Wu–Peng), also keine Vorwegnahme. Landsberg–Ottaviani 2015 ist formalisiert und liegt weit unter unseren Schranken.
- **Lizenz:** Apache 2.0. Übernahme als Lake-Abhängigkeit (zieht TauCeti und cslib nach, Mathlib-Stand gleich) oder herausgelöst als Kopie (für Segre etwa 4 000–6 000 Zeilen). **Offen:** Nimmt Palomar eine Lösung an, die außer Mathlib weitere Pakete importiert?
- **Neuschätzung:**
  - ⟨4,4,5⟩ ≥ 44: 2 250–4 400 Zeilen in 5–9 Läufen (vorher 2 600–5 100);
  - (KD) bei Δ = 0: 800–1 600 Zeilen;
  - ⟨3,3,m⟩: unverändert 3 000–5 000 Zeilen;
  - MAC-K: 300–600 Zeilen;
  - Zustand 82/κ2: Adapter 200–500 Zeilen. Zustand 71 bleibt Prosa.

## Nachtrag 16.12.2026, 21:00: Lean ⟨3,3,m⟩, Etappen 1 und 2

- **#1406, Etappe 1.** Die vorhandenen Paketdateien tragen d = a = 2 ohne Änderung. Neu ist nur h = a·m − s bei d = 2 (`finrank_range_Hq_two`). Gebaut sind:
  - Kette, (MAC2), (L12) und (K);
  - die Bilanz `balance`;
  - (AS) in jedem Grad und jeder Charakteristik (`higherClosure_gen`); der Abstieg geht über einen maximalen Minor unter Frobenius;
  - die Hälfte g ≤ 2 (`gen_half_g_le_two'`, für m ≥ 6) und `gen_e_one_g_mem`.

  Abweichungen von Fable sind in §3.5 des Berichts beschrieben, darunter (Z2) nicht als eigener Satz und g = 0, 1 nur ab m ≥ 6.
- **#1405, Etappe 2 Teil A:** Lemma A abstrakt (Klassenzerlegung, S₀ über K mit Wᵀ(S₀ ⊗ F) = L).
- **#1407, Etappe 2 Teil B:** Lemma B abstrakt (Spezialisierung über Minoren, sl aus vier Punkten, Spurfaktorisierung, (B)). `hgen` bleibt als Hypothese.
- **Bau:** Die drei PRs kollidieren in der Bauliste. Der Begleitchat hat sie in #1408 zusammengeführt (Konflikt nur in `paket-stapleton-module.txt`, alle Blöcke behalten). Der Bau dort zeigt, ob alles zusammen grün ist.
- **Rest (Etappe 3):** Anbinden von A und B, die Hälfte g ∈ {3,4} und der Endsatz `three_three_plus_one` (`auftrag-opus-lean-333-etappe3.md`).

## Nachtrag 16.12.2026, 21:30: Astra schließt m = 5 und m = 6 bei ⟨3,3,m⟩

**Codex, GPT 6.3 Astra, medium** (`erkundung/codex-astra-333-m5-m6.md`, #1412, **nur Prosa**). Behauptet ist R_K(⟨3,3,5⟩) ≥ 32 und R_K(⟨3,3,6⟩) ≥ 38 über jedem Körper.
- **§1:** Die Profilliste, nachgerechnet, mit Skript, ergibt fünf Zeilen.
- **§2:** Bei g = 2 und m = 5 lässt die Gleichheit im höheren Abschluss nur eine Dimension in der letzten Schicht zu.
- **§3:** Bei g = 3 beschränkt eine gemeinsame Polynomdarstellung der projizierten Zeilen dim Q auf höchstens m + 2. Gegen 8 bzw. 9 oder 10 ist das ein Widerspruch.

**Folge, falls das trägt:** R(⟨3,3,m⟩) ≥ 6m + 2 gilt dann über jedem Körper für **jedes** m ≥ 1:
- m = 1, 2 sind klassisch;
- m = 3 folgt aus Ivanov (21);
- m = 4 folgt aus Peng–Wu (26);
- m = 5, 6 aus Astra;
- m ≥ 7 aus Fable.

Für den Eintrag zählt nur, was in Lean steht. Mit einer Etappe 4 wäre das m ≥ 5. Die Fälle m ≤ 4 nennt der Text mit Quelle.

Gegenlesung vergeben an Neon (`erkundung/auftrag-antigravity-gegenlesung-333-m5-m6.md`).

## Nachtrag 16.12.2026, 22:00: ⟨3,3,m⟩ in Lean ab m = 7; m = 5, 6 gegengelesen

**Lean, Etappe 3** (#1409, Claude Code, Opus 5.5): Der Endsatz `MatMulRank.three_three_plus_one` sagt 6m + 2 ≤ R_K(⟨3,3,m⟩) für m ≥ 7 über jedem Körper.
- Er baut ohne `sorry`.
- In Actions: `SORRY-COUNT|0`, 2017 Sätze, nur Standardaxiome.
- Aussagen-Datei und Lösungsdatei sind abgeglichen (pp.all, `diff` leer). Die Comparator-Konfiguration liegt bei.
- Abweichungen: Die Einbettung ist `Sgᵀ · Φ_F`; Lemma B läuft über R = K[x][x₀₀⁻¹], ohne Rangübertrag. Die Normalform braucht `3 ≤ d` nicht.

**Gegenlesung Astra m = 5, 6** (#1415, Antigravity, Gemini 4 Neon): alle vier Punkte **tragen**, auch in Charakteristik 2 und 3 und über endlichen Körpern. Die Zeilenraumbarriere (Z) ist für den Schluss entbehrlich.

**Damit gilt in der Erkundung:**
- R(⟨3,3,m⟩) ≥ 6m + 2 für m ≥ 7 in Lean;
- für m = 5, 6 gegengelesen;
- für m ≤ 4 aus der Literatur.

Lean-Etappe 4 für m = 5, 6 ist vergeben (`erkundung/format-npm/auftrag-opus-lean-333-etappe4.md`).

**Astra A₁₀/A₁₁:** Nach Justus arbeitet Astra zuerst an B₁₀ und B₁₁. Das ist vertretbar, weil diese beiden Profile nur in Charakteristik 2 auftreten und m = 10 mit m = 11 verbinden. Der Kern bleibt A₁₀.

## Nachtrag 16.12.2026, 22:30: Lean-Etappe 4 (#1419)

**Claude Code, Opus 5.5.** Neue Dateien: `ThreeThreeEquality`, `ThreeThreeSmall` und `ThreeThreeRowsOne`. Alles baut ohne `sorry` mit Standardaxiomen, 2107 Sätze.

- **Astra §2 ist vollständig formalisiert:** `finrank_chain_le_one`, `gen_half_g_le_two_five`.
- **Die Profilrechnung für m ≥ 5** steht unter der Voraussetzung `RowBoundOne`.
- **Astra §3** ist teilweise formalisiert:
  - §3.3 und die Schlussrechnung von §3.2 sind bewiesen.
  - Offen ist die Dichotomie `RowsDichotomy` (§3.1–3.2): ggT-Kürzung in K[z₁, z₂] und Gradbuchführung.
- **Endsatz nur bedingt:** `three_three_rank_ge_five_of_dichotomy`.

Opus schätzt mehr als eine weitere Sitzung. Fortsetzung: `erkundung/format-npm/auftrag-opus-lean-333-etappe4b.md`. Stufe 17 wird eingefroren, wenn 4b steht.

## Nachtrag 16.12.2026, 23:00: Lean ⟨3,3,m⟩ ab m = 5 fertig (#1423)

**Claude Code, Opus 5.5, Etappe 4b.** `ThreeThreeDichotomy` beweist `RowsDichotomy K` für jeden Körper. Opus hält die Formulierung für richtig getroffen und nicht zu stark; eine Abschwächung war nicht nötig.

Der Endsatz `MatMulRank.three_three_plus_one_ge_five`, 6m + 2 ≤ R_K(⟨3,3,m⟩) für m ≥ 5 über jedem Körper:
- steht in eigener Aussagen-Datei, Lösungsdatei und Comparator-Konfiguration;
- ist mit der Aussagen-Datei abgeglichen;
- baut in Actions grün: `SORRY-COUNT|0`, 2164 Sätze, nur Standardaxiome.

Damit gilt R(⟨3,3,m⟩) ≥ 6m + 2 für jedes m ≥ 1: ab m = 5 in Lean, darunter aus der Literatur.

**Prüfung durch den Begleitchat:** Am Kopf von #1423 haben alle 461 `.lean`-Dateien des Repos einen `module`-Kopf, keine hat mehr als 10 000 Zeilen. Vor den Schlussläufen ist das zu wiederholen.

## Nachtrag 17.12.2026, 14:15: Machbarkeitsprobe ⟨3,3,m⟩ ≥ 6m + 3 (Dot)

**Quelle:** `chatgpt-333-plus-zwei-machbarkeit.md` (OpenAI ChatGPT, dot assistant; nur Prosa und symbolische Rechnung, nicht gegengelesen). Lesestand `c012ce4`.

**Ergebnis: kein m₀, Abbruchregel angewandt.**
- **Eingrenzung, hergeleitet:**
  - Eine dünne Rückkehr (g ≤ 2) widerspricht (AS) schon ab m ≥ 7.
  - Ein stabiler Dualraum (Δ = 0) ist nach Lemma B ab m ≥ 34 ausgeschlossen.
  - Für m ≥ 34 bleiben also nur 3 ≤ g ≤ 6 und Δ ∈ {1, 2}.
- **Hindernis, benannt:** Für jedes ungerade m ≥ 35 überstehen mindestens zwei numerische Profile alle geprüften Filter: g = 3 bzw. 4, Δ = 1, w = j − m = (m − 1)/2. Der große Dualrang w schaltet (DG) und (K-DG) ab, die Lemmata A/B brauchen Δ = 0, und eine wachsende Rückkehrkette 3, 4, 5, … verträgt sich mit (AS) und (MAC2).
- **Was fehlt:** eine Kopplung des um eins wachsenden Dualraums mit der Kette an denselben Koeffizienten, etwa ein Mehrpunktschnitt bei Δ > 0.

**Nachgerechnet (von Hand):**
- s ≥ (3m − 4)/2 und dim C_u ≥ (m − 4)/2.
- C(⌊m/2⌋ + 3, 2) > 2m ⟺ (m − 3)(m − 5) > 0.
- D + 8t₁ ≤ 3m/2 + 61 − 15g/2 − 15ε₁, also (7/6)m ≤ 38,5, also m ≤ 33.
- Die beiden Belegungen erfüllen (Bil), 2h = l + g und t₁ = 2m + l − 2j. Die Kette mit s + 3 = (3m + 1)/2 ≤ 2m stimmt.

**Einschätzung:** Ein sauberes Negativergebnis. 6m + 3 ist mit dem jetzigen Werkzeugkasten nicht in Reichweite, weil gerade der Fall Δ > 0 mit großem Dualrang fehlt. Ich würde das parken. Wieder aufgreifen lohnt erst, wenn ein Werkzeug für Δ > 0 entsteht, etwa aus der Arbeit an A₁₀/A₁₁ oder an (K-DG). Eine Gegenlesung lohnt jetzt nicht, weil kein Satz behauptet wird.
## Nachtrag 17.12.2026, 14:30: ⟨3,3,m⟩, Δ = 1 ab m = 148 ausgeschlossen (ChatGPT, „Dobby“)

**Quelle:** `chatgpt-333-delta-eins-ausschluss.md` (OpenAI ChatGPT, persönlicher Assistent „Dobby“; nur Prosa, nicht gegengelesen). Setzt die Machbarkeitsprobe fort.

**Behauptet:** Für r = 6m + 2, g ≥ 3 und Δ = 1 gilt m ≤ 147. Damit bleiben für m ≥ 148 nur Δ = 2 und g ∈ {3, 4}. 6m + 3 ist nicht bewiesen. Der Beweis:
- Das Blockbudget aus (K-DG) erzwingt genau einen Ausnahmeblock I mit d_I = 2.
- Eine konstante Hülle S₀ ersetzt dort G_I durch H = 𝒦^⊥ ∩ F^I. Lemma B, auf die Hülle übertragen, ergibt h_I − b ≥ 7m/6 − 47/2.
- Ein Zweierbüschel und (SN) mit einer Nullrichtung im Block begrenzen die Projektion von 𝒦 auf I. Daraus folgt h_I − b ≤ m + 1.

**Nachgerechnet (von Hand):**
- t₁ ≤ 3 aus (Bil);
- j ≤ 3m/2 + 1 − t₁/2;
- (unten) 3m − j − 8t₁ − m/3 ≥ 7m/6 − 1 − 7,5·t₁ ≥ 7m/6 − 47/2;
- (Büschel) dim(H + z⁻¹H) = 2h_I − b + 1 ≤ |I|;
- (oben) |I| − h_I ≤ (3m + 2) − 2m;
- der Schluss m/6 ≤ 49/2, also m ≤ 147.

Die Arithmetik stimmt.

**Kritische Stellen** (Dot nennt sie selbst):
- Lemma B mit der konstanten Hülle, obwohl S₀ ⊗ F größer sein darf als der echte Dualraum. Das ist der heikelste Schritt.
- Die Sättigung des Blockbudgets.
- Ob die Projektion von 𝒦 auf I genau dem Annullator von H entspricht.

**Einschätzung:** Ein echter Schritt über das Hindernis der Machbarkeitsprobe hinaus. Offen bleibt der Zweig Δ = 2. Eine Gegenlesung lohnt, sobald auch Δ = 2 einen Stand hat, gebündelt, oder vorher, falls Δ = 2 länger dauert.

## Nachtrag 17.12.2026, 15:15: ⟨3,3,m⟩, Zwischenstand bei Δ = 2 (Dot/Dobby)

**Quelle:** `chatgpt-333-delta-zwei-zwischenstand.md` (OpenAI ChatGPT, dot assistant; intern „Dobby“). Nur Prosa, nicht gegengelesen.

**Behauptet:**
- Bei Δ = 2, g ≥ 3 und m ≥ 52 gibt es keine gemeinsame linke Nullrichtung aller Ausnahmeblöcke. Es bleiben ein Dreirichtungsblock oder zwei Zweirichtungsblöcke.
- Im Dreirichtungsblock (g = 4) gilt |I| ≥ b + 7m/4 − 1/2.
- Ein lokales Modell (doppelte Auswertungen, ohne (AS) und ohne Brent) zeigt, dass der MDS-Schluss nach Mirandola–Zémor nicht allein aus SN und dem Zeilenraum folgt.
- Selbst unter einer Kegelschnittannahme ist nur b + 7m/4 − 1/2 ≤ |I| ≤ b + 3m + 4 gezeigt.
- Kein Beweis von 6m + 3.

**Nachgerechnet:**
- m/6 ≤ 1 + 7,5·t₁ mit t₁ ≤ 1, also m ≤ 51.
- Mit h_I − b ≥ 7m/6 − 1 und |I| ≥ h_I + (h_I − b + 2)/2 folgt |I| ≥ b + 7m/4 − 1/2.

**Einschätzung:** Dobby hält ehrlich an. Ein weiterer Schritt braucht einen Brent-Schritt, der Ausnahmeblock und Rückkehrkette verbindet. Das ist jetzt Gegenstand des Fable-Auftrags `auftrag-fable-delta-positiv.md`.

## Nachtrag 17.12.2026, 16:45: Kanalzerlegung, Δ = 2-Rest geschlossen, ⟨3,3,m⟩ ≥ 6m + 3 ab m = 148 (Fable, Pull Request 1478)

**Quelle:** `fable-delta-positiv.md` (Claude Code, Fable). Entwurf aus einer Sitzung, nicht gegengelesen.

**Behauptet:**
- **(KZ) Kanalzerlegung:** Das Werkzeug umgeht Δ. Es arbeitet mit dem Dualrest t₁ = B_*, der misst, wie weit die a Kanäle des Punktschnitts voneinander abhängen.
  - Bei t₁ = 0 zerfällt der Schnitt in gleiche Kanäle.
  - Bei t₁ = 1 überlappen die Kanäle höchstens in einem Vektor π.
  - Großes Δ erzwingt über die Bilanz kleines t₁.
- **(KS) Kanalsatz** für ⟨3,3,m⟩, r = 6m + 2, m ≥ 24: Es gibt keinen Punktschnitt mit (t′ = 0, g ≤ 4) oder (t′ = 1, g ≤ 3). Damit fällt der ganze Δ = 2-Rest, ohne die Hüllenfassung von Lemma B.
- **Folgerung:** R_K(⟨3,3,m⟩) ≥ 6m + 3 für m ≥ 148 über jedem Körper, relativ zu drei nicht gegengelesenen Eingängen:
  - dünne Rückkehr und Δ = 0 (Machbarkeitsprobe);
  - Δ = 1 mit der Hüllenfassung von Lemma B (Dobby).
  
  Die Schwelle 148 stammt allein aus Δ = 1.
- **(CH) Neuer Filter** für ⟨n,p,m⟩ ohne Bedingung an w und Δ: l ≥ a·w + (a·d − ρ)/(a − 1). Er greift in dem Zweig mit großem j, in dem (DG) und (K-DG) abgeschaltet sind.
  - Die Restprofile aus V-NPM bei n = 6, p = 3 (Lücke L4) verletzen (CH).
  - Bei n = p = 4 fallen die Profile mit w = 3, die mit w = 2 bleiben.
  - Abgezählt ist das noch nicht.
- **Steigung über n + p:** kein Ansatz.

**Einschätzung:** Das ist das wichtigste Ergebnis des Tages. Erstmals steht ein vollständiger Beweisweg für 6m + 3 bei ⟨3,3,m⟩ da, und mit (CH) ein Werkzeug, das direkt die Lücken der Lückenkarte trifft. Alles hängt an der Gegenlesung von (KZ) und (KS), vor allem §5.2, und an den Eingängen Δ = 0 und Δ = 1. Diese Gegenlesung sollte gebündelt kommen, als Nächstes.

## Nachtrag 17.12.2026, 17:15: Gegenlesung der Kanalzerlegung, zwei Leser (Opus #1483, Neon #1484)

**Opus** (`opus-gegenlesung-kanalzerlegung.md`, Lesestand `66efa76`): Alle sieben Punkte tragen.
- (KZ), (DK) und (KS) einschließlich §5.2.
- **E1:** Bei Δ = 0 fällt der Fall ab m ≥ 34. Die dünne Rückkehr fällt sogar schon ab m ≥ 6.
- **E2:** Die Hüllenfassung von Lemma B stimmt, relativ zum Blockbudget (BLOCK) nach Mirandola–Zémor; Schwelle 147.
- Die Zusammensetzung ist lückenlos.
- **(CH) mit Nachzählung der V-NPM-Restprofile:**
  - Bei n = 6, p = 3 fallen alle gezählten Profile (6 ≤ m ≤ 20).
  - Bei n = p = 4 fallen 9 von 12 bzw. 10 von 13. Drei bleiben: zwei mit w = 2, B_* = 3 und eines mit l = 7, k = 5, w = 1, B_* = 4.

**Neon über Antigravity** (`antigravity-gegenlesung-kanalzerlegung.md`, Lesestand `66efa76`, nur der Kern): (KZ), (KS) und die Zusammensetzung tragen. Dazu zwei kleine Anmerkungen zur Formulierung von (KZ) 5 und eine Darstellungslücke im asymptotischen Abschluss von (DK).

**Folge:** R_K(⟨3,3,m⟩) ≥ 6m + 3 für jedes m ≥ 148 über jedem Körper. Das ist durch zwei Leser verschiedener Anbieter gegengelesen. Opus hat auch alle Eingänge gelesen, Neon nur den Kern. Grundlage sind `fable-333-plus-eins.md`, S1 und das Kneser-Blockbudget. Kein Status.

**Offen:**
- **Bereich 5 ≤ m ≤ 147:** Dort gibt es nur 6m + 2. Die Schwelle 148 kommt allein aus Δ = 1, sie zu senken ist der nächste natürliche Schritt.
- **Lücke L4** (n = 6, p = 3): Ob (CH) sie für alle m schließt, oder nur für die gezählten m ≤ 20, ist zu klären.
- **n = p = 4:** Drei Restprofile bleiben.

## Nachtrag 17.12.2026, 17:15: (CH) über die kleinen Lücken (Opus, Pull Request 1492)

**Bericht:** `opus-ch-luecken.md`, Lesestand `0114121` (Merge von #1491). Opus hat (CH) mit dem Sternbudget zu einer linearen Profilungleichung (CH*) umgeformt und die Profilmengen für alle m bestimmt. Ab einer expliziten Schwelle M* hängt keine Filterentscheidung mehr von m ab.

| Lücke | Format | Ergebnis |
|---|---|---|
| L4 | n = 6, p = 3, m ≥ 6 | geschlossen: R_K(⟨6,3,m⟩) ≥ 9m + 6 für alle m ≥ 6, relativ zu S1, S2, (K-DG) und (KZ)/(CH) |
| L3 | n = 5, p = 3 | offen, 13 Restprofile, alle mit u = 0, δ ∈ {1, 2} |
| L1 | n = 4, p = 3 | offen, 65 Restprofile ab m = 10 |
| L2 | n = p = 4 | offen, 2 Restprofile (0, 2, 6, 9, k, 11, 2) mit k ∈ {6, 7}, σ_w = 0, B_* = 3 |

**Nachgerechnet vom Begleitchat:**
- Beide Skripte aus Anhang A und C neu ausgeführt: Zählungen und Restlisten stimmen mit dem Bericht überein (L4 leer für 6 ≤ m ≤ 150, L2 zwei Profile, L3 13 Profile, L1 65 ab m = 10, Stabilität ab M*).
- Die Prosa zu L4 (§3, sechs Schritte) von Hand nachgerechnet: 2δ + 5u + q ≤ 5, dann δ ≥ 1 über S1 (10), (Q-out) bei s > 0 (k + l ≤ 19 < 20), bei s = 0 nur m = 6 mit zwei Fällen, beide widersprüchlich. Stimmt.
- Das dritte Restprofil bei n = p = 4 aus der Gegenlesung der Kanalzerlegung, (0, 1, 4, 7, 5, 9, 1), fällt jetzt durch S1 §7.3. Die Übertragung auf a = 3 stand schon in der Kdg-Gegenlesung §4.1 und bei Sol §3.

**Einschätzung:**
- L4 ist die erste Lücke der Lückenkarte, die für alle m zu ist. Die Herleitung ist kurz und reine Prosa. Sie hängt aber an denselben ungeprüften Werkzeugen wie (CH) selbst; gegengelesen ist sie noch nicht.
- Der Strukturbefund erklärt, warum (CH) bei n = 4 und n = 5 schwächer wird: Die q-Glieder in (CH*) heben sich auf. Für L1 und L3 braucht es also ein anderes Werkzeug, nicht mehr Rechnung mit (CH).
- L2 ist mit zwei Profilen das kleinste offene Ziel. Beide liegen bei Δ = 0 und im Gleichheitsfall von (KZ). Auftrag an Dot: `auftrag-chatgpt-l2-restprofile.md`.
- Gegenlesung erst gebündelt, wenn Dots L2-Ergebnis zurück ist.

## Nachtrag 17.12.2026, 17:45: L2 geschlossen? Mehrschnitt mit gemeinsamer rechter Richtung (Dot)

**Bericht:** `chatgpt-l2-restprofile.md` (OpenAI ChatGPT, dot assistant), Lesestand `9ef4721`, nach dem Auftrag `auftrag-chatgpt-l2-restprofile.md`.

**Behauptung:** Beide L2-Restprofile fallen für jedes m ≥ 6. Also R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6 über jedem Körper, relativ zu S1, (KD) und der Restliste von Opus (#1492).

**Kern, neuer Schritt (MS4):** Bei Δ = 0 ist der Ausgabedualraum konstant, S' = S₀ ⊗ F mit dim S₀ = j. Für einen konstanten Dreierraum E ⊂ X gilt 3m − dim D_E ≤ 3B_*. Daraus folgt 3m ≤ (m + 2) + 9, also m ≤ 5. Der Beweis von (MS4):
1. **Rangbudget je Schnitt:** Nach dem konstanten Quotienten Q_E hat jeder Punktschnitt höchstens B_* Dimensionen. Das gilt auch an speziellen Punkten, weil die Minoren polynomial verschwinden.
2. **Eine gemeinsame rechte Richtung v:** Jedes A_i: V* → E* hat einen Kern, denn 4 > 3. Damit lässt sich die Zeile i des Spur-1-Schnitts (p₀v = 1) produktweise in die drei Spur-0-Schnitte p₁, p₂, p₃ ⊥ v schieben, bei demselben B_i(v).
3. **Der Spur-1-Schnitt erzeugt alles:** Die Brent-Identität bei P = x p₀, Q = v yᵀ gibt Σ_i f(O_i)(L_i(p₀) ⊗ B_i(v)) = f für jede Form f. Also erzeugen die Zeilen ganz (E ⊗ Y)*.

**Nachgelesen vom Begleitchat** (Prosa, keine Gegenlesung im Sinn des Protokolls):
- Schritt 2 stimmt: p'_i = p₀ − κ_i/κ_i(v) liegt in v^⊥, und A_i(p'_i) = A_i(p₀).
- Schritt 3 stimmt, direkt aus der Brent-Identität.
- Die Zahlen stimmen: B_* = 3, j = m + 2, 2m ≤ 11.
- Schritt 1 und die Konstanz von S' (Kürzung von diag(u₀)) habe ich nur auf Plausibilität gelesen. Das sind Dots Prüfpunkte (i) und (ii), sie gehören in die Gegenlesung.
- Für m = 5 gibt es schon ⟨4,4,5⟩ ≥ 44 (Eintrag `stapleton-plus-zwei-kdg`). Zusammen wäre ⟨4,4,m⟩ ≥ 8m + 4 für alle m ≥ 5.

**Reichweite (Hinweis des Begleitchats, ungeprüft):** (MS4) benutzt vom Profil nur Δ = 0, j und B_*. Mit dim E = a lautet es allgemein a·m − j ≤ a·B_*. Wo σ_w = 0 ist, ist Δ = 0. Mit den Restlisten aus #1492 nachgezählt:
- **L3:** Die 8 Profile mit σ_w = 0 fallen ab m = 14. Es bleiben 5 mit σ_w = 1.
- **L1:** Die 47 Profile mit σ_w = 0 fallen ab m = 13. Es bleiben 16 mit σ_w ≥ 1.

Ob die Übertragung auf a = 2 ohne Änderung trägt, ist nicht geprüft.

**Einschätzung:** Das ist ein starkes, kurzes Argument und, wenn es trägt, ein neues Werkzeug: Δ = 0 stirbt in allen Lücken für große m. Es braucht eine Gegenlesung, gebündelt mit L4 aus #1492. Vorher keine Folgeaufträge, die darauf bauen. Literaturwache für ⟨4,4,m⟩ ≥ 8m + 4 steht noch aus.

## Nachtrag 17.12.2026, 18:05: Gegenlesung L4 und (MS4), zwei Leser (Opus #1497, Neon #1498)

**Opus** (`opus-gegenlesung-l4-ms4.md`, Lesestand `1fb66c7`): Alle acht Punkte tragen.
- (CH-w), (CH*) und die Kneser-Kette bei d = 5, a = 2 und bei d = a = 3 sind nachgerechnet.
- L4 §3: Jeder der sechs Schritte ist nachgerechnet, die Voraussetzungen aller Werkzeuge sind geprüft.
- (MS4): Konstanz und Kürzung von diag(u₀), Rangbudget auch an speziellen Punkten (alle Karten), gemeinsame rechte Richtung (nur die drei festen Schranken werden benutzt), Erzeugung.
- Zusammensetzung zu R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6, relativ zur Grundlage und zur Restliste. Die Restliste ist nur teilweise nachgerechnet: Der Ausschluss für k = 5 und S1 §7.3/§7.4 sind offen gelassen.
- **Reichweite:** (MS4) gilt bei a = 2 unverändert als a·m − j ≤ a·B_* für Profile mit Δ = 0.
- Kontrollrechnung an Strassen ⊗ Strassen (⟨4,4,4⟩, Länge 49): Konstanz, rk 𝓡 = am + l und das Schnittbudget stimmen. Das ist eine Plausibilitätsprobe.

**Neon über Antigravity** (`antigravity-gegenlesung-ms4.md`, Lesestand `1fb66c7`, nur der Kern von (MS4)): Alle drei Punkte tragen. Der Schritt in M §1 ist elementar und braucht Mirandola–Zémor nicht.

**Folge:** R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6 über jedem Körper ist durch zwei Leser verschiedener Anbieter gegengelesen, relativ zu S1, S2, (KD), (K-DG), (KZ)/(CH) und der Restliste aus #1492. Mit ⟨4,4,5⟩ ≥ 44 (`stapleton-plus-zwei-kdg`) gilt die Schranke ab m = 5. Damit ist die Lücke L2 zu. Kein Status.

**Lücke in meinem Auftrag:** L4 hat nur ein Leser gelesen, und zwar Opus, also dasselbe Modell wie der Autor. Für die Marke „gegengelesen“ fehlt ein Leser eines anderen Modells. L4 behält deshalb die Marke „nur Prosa“. Die Herleitung ist kurz, eine knappe Lesung von L4 §3 durch Neon lässt sich an die nächste Gegenlesung hängen.

**Offen:**
- **L1 und L3:** Nach meiner Nachzählung (Nachtrag 17:45) fallen mit (MS4) die Profile mit σ_w = 0, in L3 ab m = 14 und in L1 ab m = 13. Es bleiben 5 bzw. 16 Profile mit σ_w ≥ 1. Für sie bräuchte es einen Mehrschnitt bei Δ ≥ 1.
- **Literaturwache** für ⟨4,4,m⟩ ≥ 8m + 4 und ⟨6,3,m⟩ ≥ 9m + 6.

## Nachtrag 17.12.2026, 18:20: Mehrschnitt mit beweglichen Dualräumen, Δ ≥ 1 (Dot)

**Bericht:** `chatgpt-mehrschnitt-delta-eins.md` (OpenAI ChatGPT, dot assistant), Lesestand `fb04be2`, nach `auftrag-chatgpt-mehrschnitt-delta-eins.md`.

**Behauptung:** Alle 21 Restprofile von L1 und L3 mit σ_w ≥ 1 fallen im Teilfall Δ ≥ 1 für m ≥ 12 (L3 allein ab m = 10).

**Kern:**
- **Blockzerlegung von G nach (BLOCK):** Gewöhnliche Blöcke (d_ν = 1) sind konstant. Jeder außergewöhnliche Block hat einen konstanten Annullator E_ν ⊂ X der Dimension ≥ n − d_ν.
- **(MM):** Der Quotient wird erst nach der Wahl der Schnitte gebildet, durch die Summe der transportierten Dualräume an zwei Punkten p₁, p₂ ∈ v^⊥. Jeder der beiden Punkte ist für sich generisch.
- **(M):** Gewöhnliche Blöcke kosten einmal, Blöcke im Annullator null, die übrigen außergewöhnlichen Blöcke b_ν je Schnitt.
- **Δ = 1:** m ≤ w + 2B_* − 2.
- **Δ = 2:** Zwei Zweierblöcke geben m ≤ w + 2B_*, ein Dreierblock m ≤ 2w + 3B_*. Δ = 2 betrifft nur das eine L1-Profil mit σ_w = 2.

**Nachgelesen vom Begleitchat** (keine Gegenlesung im Sinn des Protokolls):
- Die Rechnungen in §3 stimmen: Die Tabellenwerte folgen aus w, B_* und den drei Blockfällen, das Maximum ist 11.
- Die Fallunterscheidung über Σ(d_ν − 1) ≤ Δ ≤ σ_w ist vollständig.
- Die Wahl von p₁ = (1, z, −s − tz) gibt einen generischen Punkt in v^⊥, z und −s − tz sind algebraisch unabhängig.
- Nicht nachgelesen habe ich den Annullator E_ν (§1) und die Kostenabschätzung (M) im Einzelnen. Das sind Dots Prüfpunkte (i) bis (iii).

**Zusammensetzung (Begleitchat, nachgezählt auf der Restliste aus #1492):** Zusammen mit (MS4) für Δ = 0 fällt jeder Teilfall, in L1 ab m = 13 und in L3 ab m = 14. Die Schwelle kommt jeweils aus Δ = 0 bei σ_w = 0. Wenn Dots Δ ≥ 1 trägt, folgt relativ zur Grundlage:
- R_K(⟨4,3,m⟩) ≥ 7m + 4 für m ≥ 13;
- R_K(⟨5,3,m⟩) ≥ 8m + 5 für m ≥ 14.

Das schlösse L1 und L3 für große m.

**Einschätzung:** Das wäre nach L2 und L4 der dritte und vierte Fall von B+ an einem Tag. Das Argument ist eine echte Verallgemeinerung von (MS4), nicht nur eine Anwendung. Es braucht eine eigene Gegenlesung mit zwei Lesern verschiedener Anbieter, bevor etwas darauf aufbaut. Danach bleiben bei p = 3 nur kleine m (5 ≤ m ≤ 12 bzw. 13) und die Lücken L5 und L6.

## Nachtrag 17.12.2026, 18:25: L4 von Neon gegengelesen (#1501)

**Neon über Antigravity** (`antigravity-gegenlesung-l4.md`, Lesestand `fb04be2`): Alle drei Punkte tragen, nämlich (CH-w) und (CH*) mit der Zeile für d = 5, a = 2, die Kneser-Kette bei m ≥ 6 und die Schritte 3 bis 6 einschließlich s > 0 und s = 0. Eine Präzisierung ohne Lücke: (CH*) folgt aus (CH) und dem Stern, ist aber nicht gleichwertig dazu. §1 formuliert das richtig.

**Folge:** R_K(⟨6,3,m⟩) ≥ 9m + 6 für alle m ≥ 6 über jedem Körper ist jetzt durch zwei Leser verschiedener Anbieter gegengelesen: Opus (#1497, eigene Sitzung) und Neon (#1501). Das gilt relativ zu S1, S2 (Q-out), (K-DG) und (KZ)/(CH). Kein Status.

**Weiter:** Auftrag zur Gegenlesung von Dots Mehrschnitt bei Δ ≥ 1, `auftrag-gegenlesung-mehrschnitt-delta-eins.md`. Opus liest alles samt Zusammensetzung, Neon den Kern. Das Restbudget von Antigravity geht nach Justus' Entscheidung nur in Gegenlesungen.

## Nachtrag 17.12.2026, 18:35: Literaturwache 8m + 4 und 9m + 6, Benchmark der Obergrenzen (beide ChatGPT)

**Literaturwache** (`chatgpt-literaturwache-plus-zwei.md`):
- Kein externer Treffer erreicht ⟨4,4,m⟩ ≥ 8m + 4 (m ≥ 5) oder ⟨6,3,m⟩ ≥ 9m + 6 (m ≥ 6), auch nicht über einem einzelnen Körper oder für einzelne m. Die Gegenrechnung lief für m bis 100 über die Formeln mit Substitution.
- Am nächsten kommt Stapletons Anspruch mit 8m + 2 bzw. 9m + 4. Yang v3 mit Substitution gibt 8m + 1 bzw. 9m + 3. Bläser 2003 gibt bei ⟨4,4,m⟩ 7m + 6.
- Einzelwerte, „ohne Stapleton / mit Stapleton / unser Wert“: ⟨4,4,5⟩ 41/42/44 (über 𝔽₂ ist 43 bekannt, aus Wu–Peng mit Substitution), ⟨4,4,6⟩ 49/50/52, ⟨4,4,7⟩ 57/58/60, ⟨6,3,6⟩ 57/58/60, ⟨6,3,7⟩ 66/67/69.
- **Offen:** Nazarov 2023, eine Schranke über endlichen Körpern für beliebige Formate. Der Volltext war nicht abrufbar. Ein Nichtfund ist kein Neuheitsnachweis.
- **Neu seit Dezember:** Peng–Wu (9.12.) über jedem Körper 334 ≥ 26, 344 ≥ 32, 444 ≥ 37; Sun (3.12.) und Wu–Peng (4.12.) binär. Eriksson (AIRR, 10.12.) verarbeitet Daten aus unserem Repo, mit innerer Dimension 2. Vor einer Registrierung ist ein neuer Abgleich nötig.

**Benchmark** (`chatgpt-benchmark-obergrenzen.md`, Kataloge Lille, MMC, Perminov, AlphaEvolve, Kauers–Moosbauer, Leaps in Bounds, Stand 17.12.):

| Format | beste Obergrenzsteigung (jeder Körper; bei 2 ≠ 0) | unsere untere Steigung | Spielraum |
|---|---|---|---|
| ⟨4,2,m⟩ | 70/11 ≈ 6,36 | 6 | 0,36 |
| ⟨3,3,m⟩ | 6,9; bei 2 ≠ 0 20/3 ≈ 6,67 | 6 | 0,67 bis 0,9 |
| ⟨4,3,m⟩ | 9 | 7 | 2 |
| ⟨5,3,m⟩ | 45/4 = 11,25 | 8 | 3,25 |
| ⟨4,4,m⟩ | 23/2 = 11,5 | 8 | 3,5 |
| ⟨6,3,m⟩ | 27/2; bei 2 ≠ 0 40/3 | 9 | 4,3 bis 4,5 |

**Einschätzung:**
- Nach der Literaturwache wären 8m + 4 und 9m + 6 echte Verbesserungen über jedem Körper, zwei über Stapletons Anspruch.
- Für eine Pappus-Erkundung bei p ≥ 3 sind ⟨4,2,m⟩ und ⟨3,3,m⟩ die nahen Ziele. Dort ist der Spielraum klein und die Struktur ⟨3,2,m⟩ verwandt. Bei den übrigen Formaten liegen Ober- und Untergrenze weit auseinander, eine Verbesserung von oben wäre dort leichter zu haben, aber weniger aussagekräftig.

## Nachtrag 17.12.2026, 18:45: Mehrschnitt bei Δ ≥ 1 gegengelesen (Opus #1507, Neon #1506)

**Opus** (`opus-gegenlesung-mehrschnitt-delta-eins.md`, Lesestand `8cfc4c8`): Alle sieben Punkte tragen, keiner mit Lücke.
- Blöcke, konstanter Annullator, (MM) mit zwei generischen Schnitten, Blockpreis (M), die drei Blockfälle und die Tabelle mit dem Maximum 11 sind gelesen.
- Die Zusammensetzung hat Opus auf allen Restprofilen nachgerechnet: L1 fällt ab m = 13, L3 ab m = 14. Weder (KZ-Q) noch (KZ) 5 werden gebraucht.

**Neon über Antigravity** (`antigravity-gegenlesung-mehrschnitt-delta-eins.md`, Lesestand `8cfc4c8`, nur der Kern): Annullator, (MM) und (M) tragen.

**Folge:** Durch zwei Leser verschiedener Anbieter gegengelesen, relativ zu S1 (mit §7.3/§7.4), (BLOCK) nach Mirandola–Zémor, (MS4) und der Restliste aus #1492:
- R_K(⟨4,3,m⟩) ≥ 7m + 4 für m ≥ 13;
- R_K(⟨5,3,m⟩) ≥ 8m + 5 für m ≥ 14.

Damit sind alle vier kleinen Lücken L1 bis L4 für große m zu. Kein Status.

**Offen in B+:**
- kleine m in L1 (5 ≤ m ≤ 12) und L3 (5 ≤ m ≤ 13);
- der Schwellenrand L5/L6 (Auftrag an Dot: `auftrag-chatgpt-schwellenrand.md`);
- die Literaturwache für 7m + 4 und 8m + 5.

## Nachtrag 17.12.2026, 19:15: Schwellenrand (Dot)

**Bericht:** `chatgpt-schwellenrand.md` (OpenAI ChatGPT, dot assistant), Lesestand `c5a0c96`.

**Behauptung:** Das Restprofil (0, 0, d, 0) fällt im ganzen Schwellenrand L5 (p = 3, n ≥ 7, n ≤ m < m₀). Dasselbe Argument gilt für L6, sofern die analytische Reduktion aus `opus-plus-zwei-ueberall.md` §3 dort gilt. Insbesondere R_K(⟨7,3,7⟩) ≥ 77 und R_K(⟨7,3,8⟩) ≥ 87.

**Kern:** Dot fixiert eine Hyperebene D' im Ziel D, statt eine feste Rückkehrrichtung zu verlangen. Dann geht er so vor:
1. **(Z):** Der Pool N' = {η ∈ ker f₁ : f_i(η) ∈ D'} hat Dimension ≥ b − 2d + 1.
2. **Teilrückkehrraum:** Jedes η hat seinen eigenen Teilrückkehrraum H_η mit dim H_η ≥ d + 2 − δ.
3. **(Q), gewichteter quadratischer Preis auf H_η allein, in jeder Charakteristik:** dim 𝒜_H²B_η = C(dim H + 1, 2).
4. **Koordinatenverkürzung:** Man verkürzt um b − 2d Koordinaten und wählt η im Pool. Dann liegen alle Quadriken in einem Schnitt von P der Dimension 3d.
5. **Widerspruch:** Wegen δ ≤ ⌊d/2⌋ − 1 ist C(⌈d/2⌉ + 4, 2) > 3d.

Neu gegenüber Opus' gescheitertem Teilkern (Q-H) ist die Reihenfolge: zuerst das Ziel, dann der Vektor, dann dessen eigener Rückkehrraum. Kreuzterme X·H werden nicht gebraucht.

**Nachgelesen vom Begleitchat** (keine Gegenlesung im Sinn des Protokolls):
- (Z) und die Dimension von H_η stimmen.
- Die Verkürzung stimmt: Die Koordinaten sind auf P unabhängig, weil sie es auf B(N') sind. Das gewählte η erfüllt B_η ≠ 0, und die Produkte verschwinden koordinatenweise mit.
- Der Schritt in Charakteristik 2 stimmt: Eine reine Quadratsumme ist additiv und verschwindet daher auf dem Spann.
- Die Ungleichung am Ende und das Beispiel ⟨7,3,7⟩ (21 > 18) stimmen.
- Nur auf Plausibilität gelesen ist die Ableitungsidentität (A), samt Vorzeichen und des Terms aus der Ableitung von A_x.
- Das Argument braucht m < m₀ nicht. Es schließt das Profil überall, wo die Reduktion es liefert.

**Einschätzung:** Wenn das trägt, ist B+ bei p = 3 bis auf die kleinen m von L1 (5 ≤ m ≤ 12) und L3 (5 ≤ m ≤ 13) zu, und bei L6 bis auf die Reichweite der Reduktion. Gegenlesung nötig, wieder mit zwei Anbietern.

**Vorsicht, übergreifend:** Alle Ergebnisse von heute stehen auf demselben Rahmen: S1 (Hauptkette in Lean), S2, (KD), (BLOCK) und die Profilreduktionen. Ein Fehler dort träfe alle zugleich. Da die bekannten Obergrenzen weit über unseren Schranken liegen, kann kein Katalogwert einen solchen Fehler aufdecken. Eine Gegenprobe der Lemmata an echten Verfahren ist deshalb sinnvoll, ebenso eine Suche nach der Herkunft der Methoden.

## Nachtrag 17.12.2026, 19:40: ⟨3,3,m⟩ ≥ 6m + 3 ab m = 28 (Dot); Schwellenrand von Opus gegengelesen (#1513)

**Dot** (`chatgpt-333-schwelle.md`, Lesestand `7c9618a`): Die Schwelle sinkt von 148 auf 28.
- **Δ = 0:** (MS4) mit zwei Schnitten gibt m ≤ 2 + 3t ≤ 17.
- **Δ = 1, Hauptschritt:** (MM) gibt b ≥ 2m − j − 2t. Lemma B in der Hüllenfassung gibt u ≥ 3m − j − 8t − ⌊m/3⌋.
- **Δ = 1, neue Blockschranke:** Die Brent-Identität, auf Ausgabeformen mit Träger im Block I angewandt, zeigt, dass die rechten Faktoren auf I ganz V*⊗U* aufspannen, nicht nur eine Richtung. Zusammen mit dem Büschel aus z und H gibt das b + 2u + Parität ≤ m + 1.
- **Δ = 1, Fenster:** (5,0,1) fällt ab m = 12, (4,0,2) ab m = 19, (3,0,3) ab m = 28.
- **Δ = 2:** wie bisher über (KS) ab m = 24.

**Nachgerechnet vom Begleitchat:**
- die Umformung zu (11/6)m ≤ 4 + (33/2)t;
- die ganzzahligen Grenzfälle: t = 2 fällt bei m = 19 und 20, aber nicht bei 18; t = 3 fällt bei m = 28, 29, 30, aber nicht bei 27 (b ≥ 8, u ≥ 8, 24 ≤ 28);
- die Schranke j ≤ (3m + 2 − t)/2 aus t = 2m + l − 2j und l ≤ m + 2;
- t ≤ 3 bei Δ = 1 und t ≤ 5 bei Δ = 0 aus der Bilanz.

Nur auf Plausibilität gelesen sind die neue Inklusion V*⊗U* ⊆ span β_i (i ∈ I) und ihre Einschränkung auf T⊗Y, außerdem (3). Das sind Dots eigene Prüfpunkte. Nicht gegengelesen.

**Opus, Gegenlesung Schwellenrand** (`opus-gegenlesung-schwellenrand.md`, Lesestand `7c9618a`):
- Die Punkte 1 bis 6 tragen. Bei (A) fehlt in SR nur die Nennung des Terms aus ∂_iP₀ = e_iᵀ; die Rechnung selbst stimmt.
- Punkt 7 trägt mit einer Lücke in der Darstellung. Die Reduktion gilt in ganz L5 und L6, aber nur in der Reihenfolge (K-P+) → u = 0, dann (Q-out) → s = 0, dann (1) → δ ≥ a, dann (K-P+) → q = 0. Opus' früherer Bericht hat s = 0 ohne (K-P+) begründet.
- **Neon über Antigravity** (Leser 2, #1514, `antigravity-gegenlesung-schwellenrand.md`): Alle drei Punkte tragen. Das sind die Reduktion in L5 (mit demselben Hinweis zur Reihenfolge wie Opus), (Z) mit H_η und der Verkürzung, und (Q) mit (A), auch in Charakteristik 2.

**Folge:** Der Schwellenrand L5 ist von zwei Lesern verschiedener Anbieter gegengelesen, relativ zur Grundlage. Damit gilt R_K(⟨n,3,m⟩) ≥ (n+3)m + n für n ≥ 7, n ≤ m < m₀(n,3). Für L6 hat nur Opus die Reduktion gelesen, also dasselbe Modell wie ihr Autor. Kein Status.

## Nachtrag 17.12.2026, 20:15: ⟨3,3,m⟩ ab 28 gegengelesen (Opus #1518); Prüfstand an echten Verfahren (Opus #1520)

**Opus, Gegenlesung ⟨3,3,m⟩ ab 28** (`opus-gegenlesung-333-schwelle.md`, Lesestand `c23566f`):
- Die Punkte 1 bis 6 tragen. Dazu gehören die neue Inklusion V_K*⊗U* ⊆ span β_i (i ∈ I), die nur rohe Faktoren benutzt, und h_I ≤ 2k über den konstanten Annullator E_I. Punkt 4 trägt relativ zu Fables Lemma B in der Hüllenfassung.
- Punkt 7 trägt mit einer Lücke. Die Zwischenschwelle 19 bei t = 2 folgt nicht aus der angezeigten stetigen Ungleichung, die erst m ≥ 21 gibt. Bei m = 19 braucht man den Paritätsterm, bei m = 20 die ganzzahlige Rundung. Opus' ganzzahlige Kontrollrechnung bestätigt die Schwellen 12, 19 und 28. Die Gesamtschwelle 28 hängt nur an t = 3, und das ist im Text ganzzahlig vorgerechnet. Bei m = 27 bleibt ein zulässiger Fall übrig (j = 40, b = 8, u = 8).
- Die Fallzusammensetzung ist vollständig relativ zu den Eingängen: g ≤ 2 ab 7, Δ = 0 ab 18, Δ = 2 ab 24, Δ = 1 ab 28.

**Folge:** R_K(⟨3,3,m⟩) ≥ 6m + 3 für m ≥ 28 ist von einem Leser gegengelesen (Opus; Autor ist Dot, also ein anderer Anbieter), relativ zu den Eingängen. Der zweite Leser kommt später, gebündelt (Entscheidung von Justus). Kein Status.

**Opus, Prüfstand** (`opus-pruefstand-lemmata.md`): Die Lemmata S1 (5), (KD)/(BLOCK), (MS4), (MM)/(M), (Q)/(SN) und (Z) wurden an 13 echten Zerlegungen nachgerechnet, mit 49 Orientierungen bei p ≥ 3 und über GF(2³¹ − 1) und GF(2²⁰). Es gab 4 949 Einzelprüfungen und keine Verletzung. Die Verfahren stammen aus dem Katalog `solven-eu/matmulcatalog_schemes` (CC BY 4.0, nur gelesen) und drei künstlich verlängerte Verfahren.
- **gerechnet (Programm), Stichprobe des Begleitchats:** Die Skripte aus Anhang A habe ich extrahiert und V1 (Strassen ⊗ Strassen, ohne Katalog) über GF(2³¹ − 1) neu laufen lassen. Ergebnis: 58 Prüfungen ohne Fehlschlag, dasselbe Profil wie im Bericht (b = 12, l = 21, j = 9, Δ = 0, B_* = 6). Das ist eine Reproduktion, keine unabhängige Prüfung. Die Katalogfälle habe ich nicht nachgerechnet.
- **Aussagekraft (nach Opus):** Echte Verfahren liegen weit weg von den Restprofilen. Überall ist δ = 0, also ist (Z) nirgends anwendbar, und die Verkürzung aus dem Schwellenrand bleibt ungetestet. Ein außergewöhnlicher Block nach (MM) kam nur einmal vor (V12 in Orientierung ⟨8,3,6⟩, Charakteristik p, Δ = 1, mit scharfer Blockbudget- und Mirandola–Zémor-Schranke). Δ = 2 kam nie vor. Gut geprüft sind S1 (5), (KD)/(BLOCK) mit 56 Fällen j > 0, (MS4) bei Δ = 0 und die Quadrikeninjektivität (Q) bis dim H = n, auch in Charakteristik 2.
- **Einschätzung:** Der Prüfstand findet keinen gemeinsamen Fehler im Rahmen. Er stützt die Bausteine, die an echten Verfahren überhaupt greifen. Für (Z) und für Δ ≥ 2 sagt er nichts. Er ist kein Ersatz für die Gegenlesungen.

## Nachtrag 17.12.2026, 21:00: ⟨3,3,m⟩ ≥ 6m + 3 ab m = 16 (Dot, zwei Berichte)

**übernommen (Quelle)** — `chatgpt-333-unter-28.md` (Schwelle 18) und `chatgpt-333-schwelle-16.md` (Schwelle 16), beide Lesestand `3e24091`. Justus hat die Dateien hochgeladen.

- **Δ = 1, Schwelle 18:** Auf einer Ebene durch die Nullrichtung des Ausnahmeblocks liegen beide transportierten Kopien im selben konstanten Bild von H₀. Daraus folgt r_x ≥ b + d für jede Richtung x außerhalb von N, auch über dem algebraischen Abschluss. Zusammen mit u + 2k ≤ m + 1 ergibt das m + 1 ≥ 5d. Bei m = 19, t = 3 erzwingt Gleichheit h_I = k = 8. Dann müsste das Büschel λA₁ + μA₂ von 8 × 8-Matrizen überall invertierbar sein; det(A₁ + sA₂) hat aber über K̄ eine Nullstelle.
- **Δ = 2, ab 11:** In (DK) liegt der Polynombildraum in einem Kanal der Dimension m statt 2m. Fable hatte diese Ein-Kanal-Fassung nur angemerkt, nicht eingesetzt.
- **Schwelle 16:** Einen gewöhnlichen Block auf einer Ebene in seinem Annullator kürzen. Bei Δ = 0 gibt das m ≤ 3t ≤ 15. Bei Δ = 1 kommen b ≥ d + 1 und die neue Rückkehrbilanz (R) hinzu: 2k ≤ rk F_x ≤ h = 2m − dim C₀, für eine Nullrichtung x des Blocks. Mit t = 3 folgt 9m ≤ 5j + 25, also m ≤ 15.

**gerechnet (Hand)** — Nachgerechnet sind alle Schwellenrechnungen:
- Schwelle 18: t ≤ 2 gibt m ≤ 14, t = 3 gibt m ≤ 19; die Randfälle m = 18 und 19 sind durchgerechnet. Beim Δ = 2-Teil ist a = ⌊(3m − 8)/8⌋ ≥ 3 ab m = 11, und C(a + 3, 2) > (8a + 15)/3.
- Schwelle 16: m ≤ 3t bei Δ = 0; h = j − m + 3; 4d + 2 = 8m − 4j − 22; mit j ≤ (3m − 1)/2 ergibt sich m ≤ 15. Den Fall ohne gewöhnlichen Block schließt 2k ≥ 4m − 12 > (m + 5)/2 aus.

Die geometrischen Schritte sind nur gelesen, nicht gegengelesen: dasselbe konstante Bild beider Kopien, (P) über K̄, der gewählte Block kostet auf seiner Ebene null, und (R) mit C₀ ⊆ ker F_x.

**Folge:** Falls es trägt, gilt R_K(⟨3,3,m⟩) ≥ 6m + 3 für m ≥ 16, über jedem Körper, relativ zu den Eingängen. Bei m = 15 bleibt (nach Dot) Δ = 0 mit t = 5, j = 21 gleich am Rand. Gegenlesen muss das ein Nicht-OpenAI-Modell. Vorschlag: gebündelt mit L6 und der Δ = 2-Ein-Kanal-Fassung. Kein Status.

## Nachtrag 17.12.2026, 23:25: Sols verspätete Lesung zum früheren Δ = 1-Mehrschnitt bei ⟨3,3,m⟩

**übernommen (Quelle)** — `openrouter/sol-gegenlesung-delta-eins-mehrschnitt.md` (GPT 6.2 Sol, Batch, abgegeben 15:59, fertig 21:45, 0,07 US-$). Gegenstand ist Dots früherer Bericht `chatgpt-333-delta-eins-mehrschnitt.md`, jetzt mit abgelegt. Er ließ für Δ = 1 die Fenster bis m = 147 offen.
- (MS) trägt. Auch die Schlüsse auf die Nullrichtung in §3 tragen, ebenso die Fenstertabelle in §4 als grobe notwendige Schranke. Bei m = 147 lassen die gezeigten Filter noch Fälle zu.
- Das MDS-Hindernis in §5 trägt. Das Beispiel widerlegt nur die exakte Quadratdimension 2h, nicht die Obergrenze 2h.

**Einordnung:** Inhaltlich überholt. Dot hat die Schwelle seither auf 28 gesenkt (gegengelesen durch Opus), dann auf 18 und 16 (nicht gegengelesen). Sols Lesung bestätigt nur den Unterbau (MS), auf dem diese Schritte aufbauen.

## Nachtrag 18.12.2026, 06:30: Critical Pairs (Fable, Pull Request 1535) und quadratischer Preis (Dot)

**übernommen (Quelle)** — `fable-critical-pairs.md` (Claude Fable):
- Die Critical-Pair-Klassifikation passt nicht. Unsere Paare sind nicht Product-MDS, und bei Δ = 0 gibt es keinen Ausnahmeblock.
- Was trägt: Die Sättigung D^∨ ist ein Konduktor mit Stab(D^∨) = Stab(G), und der Zweierblock ist ein Kronecker-Block (KRO).
- Nebenbei entstand ein neuer Filter:
  - (RT): a·k(I) ≤ rk pr_I(B) ≤ ρ für Koordinatenmengen I, auf denen q_x verschwindet;
  - (RI): B_* ≥ a(m − ψ) + min(d, a(m − ψ)).
- Daraus folgt, relativ zu den Restlisten: Alle 74 Restprofile von L1 und alle 13 von L3 fallen für jedes m ≥ 5, die von L2 ab m ≥ 6. **Falls das trägt**, gilt R_K(⟨4,3,m⟩) ≥ 7m + 4 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für jedes m ≥ 5 über jedem Körper.
- ⟨3,3,m⟩ unter 16 bleibt offen, weil ρ dort mit m wächst.

**gelesen (Begleitchat), nicht gegengelesen:** Die Herleitung von (RI) habe ich nachvollzogen. Die Einschränkung von M auf X ⊗ T ⊗ Y₀ hat höchstens den Rang B_*, weil R ⊗ T* dort verschwindet und Kodimension B_* hat. Ihr Bild enthält B′ + q_xB′. Die Tabelle in §5.4 habe ich arithmetisch nachgerechnet. Fable selbst nennt zehn Prüfpunkte (§10). Ein Schluss, der drei Lücken auf einmal leert, braucht vor jeder Verwendung Gegenlesungen durch zwei Anbieter.

**übernommen (Quelle)** — `chatgpt-quadratischer-preis-hasse.md` (Dot, Autor von (Q)):
- (A) und (Q) tragen in Charakteristik 2. Die Diagonalterme fallen über den Träger weg (Auswertung auf einer dualen Basis), nicht über Ableitungen. Damit ist auch eine Relation über ganz F ausgeschlossen, nicht nur über K(z²).
- Einheitlicher Beweis: erste Hasse–Schmidt-Ableitung, Polarform, Träger. Ordnung zwei bringt nichts.
- Ein voller kubischer Preis ist unter denselben Hypothesen **falsch**. Gegenbeispiel: der AlphaTensor-47er für ⟨3,5,4⟩ über F₂(z₁, …, z₄). Dort ist H = X, und die Ränge sind 6 und 9 statt 6 und 10.
- Mit zweiter Rückkehr gilt der kubische Preis. Nachgewiesen ist sie in keinem offenen Profil.

**gerechnet (Programm)** — Dots Prüfprogramm hat der Begleitchat auf der unveränderten Katalogdatei laufen lassen (SHA-256 7e6c42bd… stimmt). Ausgabe: „Brent 3600 exakt über Z; Träger 16; Grade 2/3: 6/9“. Das kubische Gegenbeispiel ist damit reproduziert. Der Rangschritt in Charakteristik 2 ist nur durch den Autor nachgeprüft und kommt in die gebündelte Gegenlesung.

## Nachtrag 18.12.2026, 07:15: Sol liest (RT)/(RI) gegen

**übernommen (Quelle)** — `openrouter/sol-gegenlesung-rt-ri.md` (GPT 6.2 Sol über OpenRouter, Denkstufe high, Sofortanfrage, 0,24 US-$; Freigabe von Justus 06:04). Sol hat Fables Prüfpunkte 1 bis 6 aus §10 gelesen:
- Die Punkte 1 bis 4 und 6 tragen: (RT) in beiden Schritten, (RI) mit Zusatzterm, (G1) bis (G3) und R_ν ⊆ H₀(I_ν) ⊗ F.
- Punkt 5 (§5.4) trägt mit einer Lücke in der Darstellung. Die Fallaufzählung aus (BLOCK) allein schließt bei Δ > 0 die leere Liste der Ausnahmeblöcke nicht aus. Diesen Fall deckt aber (G1) ab.
- In L1 prüft Fables Skript eine Obermenge der Liste (Zeile `KZQ/rest`). Die Widersprüche folgen gleichmäßig in m, nicht aus einer Testgrenze.
- Gesamturteil Sol: Relativ zu den Eingängen fallen alle Restprofile von L1 und L3 für jedes m ≥ 5 und die von L2 für jedes m ≥ 6.

**Folge:** R_K(⟨4,3,m⟩) ≥ 7m + 4 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für jedes m ≥ 5 über jedem Körper sind jetzt von einem Anbieter (OpenAI) gegengelesen, relativ zu den Eingängen. Autor ist Fable (Anthropic). Der zweite Anbieter (Google, Neon) steht als Punkt 1 im Bündelauftrag vom 18.12. Kein Status.

## Nachtrag 18.12.2026, 07:25: Dots Verschärfung des Filters für L5 und L6

**übernommen (Quelle)** — `chatgpt-rt-verschaerfung-l5-l6.md` (Dot). Fables (RT) wird mit freien Nullbedingungen verschärft: Bei ρ = d < am gilt für jeden Block a·k_ν ≤ d_ν, und mit j_ν ≥ d_ν folgt ψ ≤ ⌊j/a⌋. Damit liefert (RI) im reduzierten Profil von L5 und L6, also (u, q, l, s) = (0, 0, d, 0), die Ungleichung (a − 1)(m + w) ≤ 0, also j ≤ 0. Das ist ein Widerspruch. Es ist ein zweiter, linearer Beweis für den Schwellenrand, ohne (Q) und ohne Ableitungen. Eine neue Rangschranke entsteht nicht. Für L6 gilt er relativ zur Reduktion aus Opus §3. Bei ⟨3,3,15⟩ greift er nicht (l ≠ d).

**gelesen (Begleitchat), nicht gegengelesen:**
- §1 nachvollzogen. Gilt t = b − r_I, wäre r_{I′} = b > ρ, ein Widerspruch. Sonst folgt r_I ≤ ρ − d + c.
- §3 ganzzahlig nachgerechnet: am − j = (a − 1)m − w ≥ d + 2 für a ≥ 2, m ≥ d + 1, w ≤ −1.
- Tragend und noch ungelesen: die Eingangszeile w ≤ 1 − a aus S2 (G+) und Δ ≤ σ_w < d sowie j_ν ≥ d_ν in §2.

Als Punkt 6 im Bündelauftrag an Neon aufgenommen.

## Nachtrag 18.12.2026, 07:45: Neon liest das Bündel gegen (Pull Request 1540)

**übernommen (Quelle)** — `antigravity-gegenlesung-buendel-1218.md` (Gemini 4 Neon über Antigravity, Lesestand `1278bf1`, also vor Punkt 6):

| Punkt | Urteil Neon |
|---|---|
| 1. (RT)/(RI), Fable §5 | trägt mit Lücke. Für L3 und L2 vollständig. In L1 erfüllt das Profil (3, 0, 0, 6, 6, 12, 3) mit u = 3 die Bedingung κ ≤ d − 1 nicht und hing am ungelesenen (KZ-Q). Neon schließt es direkt für alle m ≥ 5: Nach (KZ) 5 zerfällt der Schnitt bei B_* = 0 in zwei Kanäle mit k^i = 3 und s^i = m − 3, und S1 (10) gibt m ≥ m + 2. |
| 2. ⟨3,3,m⟩ ab 18 | trägt |
| 3. ⟨3,3,m⟩ ab 16 | trägt |
| 4. L6-Reduktion | trägt, in der Reihenfolge (K-P+) → u = 0 → (Q-out) → s = 0 → (1) → δ ≥ a → q = 0 |
| 5. (Q) in Charakteristik 2 | trägt |

**Folge**, jeweils relativ zu den Eingängen, kein Status:
- R_K(⟨4,3,m⟩) ≥ 7m + 4 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für jedes m ≥ 5 über jedem Körper. Das ist jetzt von zwei Anbietern gegengelesen (Sol, Neon). Für L1 braucht es Neons Ergänzung beim Profil mit u = 3. Die Ergänzung ist kurz, aber selbst nur von Neon gelesen.
- R_K(⟨3,3,m⟩) ≥ 6m + 3 für m ≥ 16: von einem Leser gegengelesen (Neon).
- Der Schwellenrand ist jetzt auch für L6 von zwei Lesern gegengelesen (Opus, Neon), relativ zur Reduktion.
- (Q) in Charakteristik 2 ist von einem Leser gegengelesen (Neon).
- Dots lineare Verschärfung für L5/L6 (Punkt 6) war nicht im Lesestand und ist noch ungelesen.

**Neu:** Dot bekommt `auftrag-chatgpt-333-unter-16.md`.

## Nachtrag 18.12.2026, 08:15: ⟨3,3,m⟩ unter 16, erster Durchgang (Dot)

**übernommen (Quelle)** — `chatgpt-333-unter-16.md`. Abbruch nach Abbruchregel, keiner der beiden Ränder bei m = 15 ist geschlossen. Gewonnen ist eine Strukturbeschreibung:
- Bei Δ = 0 erzwingt die Gleichheit im Mehrschnitt ein gemeinsames Kernprofil des Schnittenbüschels an jeder Klassenebene.
- Bei Δ = 1 ist der Spann der rohen rechten Faktoren im Ausnahmeblock genau V_K* ⊗ U* mit dim U* = 5, und u ≥ 3.
- Ein 5×6-Büschel zeigt, dass die Kontraktionsforderung allein keinen Widerspruch gibt.

Was fehlt, ist ein Brent-Schritt, der dieselben Terme in mehreren Quotienten koppelt. Weiter geht es als Moonshot M3 (Opus, rechnerisch).

## Nachtrag 18.12.2026, 07:30: M1 „plus drei“ (Dot)

**übernommen (Quelle)** — `../moonshots/chatgpt-m1-plus-drei.md`. Abbruch nach Abbruchregel: Eine Stufe über „plus zwei“ übersteht in L1 und L3 je ein Profil den ganzen bisherigen Filter, für alle m ≥ 11:
- ⟨4,3,m⟩, 7m + 4: (ρ,δ,q,l,k,h,w) = (3,2,4,7,7,10,1), B_* = 5;
- ⟨5,3,m⟩, 8m + 5: (4,2,2,6,8,16,0), B_* = 6.

Beide haben u = 0. Neu möglich ist ein voller linker Block mit Δ = d, dessen rechter Träger ganz V ist; dann ist (RI) leer. Der lineare Preis, der bei „plus zwei“ trägt, fällt also schon bei + 1 weg. Eine Steigung über n + p ist mit diesen Werkzeugen nicht in Sicht.

**gerechnet (Begleitchat, von Hand)** — die Zahlenbilanzen beider Zeugen und die Dimension nm des Modells.

**offen** — ein Brent-Schritt, der volle Blöcke bei Δ = d verbietet oder ihren rechten Träger zusammen mit der Kanalüberlappung beschränkt. Dasselbe fehlende Glied wie bei ⟨3,3,m⟩ unter 16.

## Nachtrag 18.12.2026, 07:45: M3 am Rand ⟨3,3,15⟩ (Opus)

**übernommen (Quelle)** — `../moonshots/opus-m3-rand-333.md` (#1546). Kein Hindernis aus Zählungen und Rängen der konstanten Hülle: Ein Teilmodell mit 92 Termen erfüllt bei Δ = 1 alles Modellierte. Es scheitert nur an Brent in den 20 Ausgaberichtungen außerhalb der Hülle. Strukturgewinn: Die Nullrichtung ist konstant, der Block bei u = 3 eine dreifache Polynommultiplikation.

**gerechnet (Begleitchat)** — Opus' Programme nachgefahren, Ausgaben stimmen.

**offen** — dasselbe Glied wie bei M1: Brent-Information außerhalb der Hülle, gekoppelt mit linken Eingaben außerhalb von N ⊗ V. Δ = 0 und u = 6 ungerechnet.

## Nachtrag 18.12.2026, 08:15: M4 Grenzsteigung (Gemini Deep Research)

**übernommen (Quelle)** — `../moonshots/gemini-dr-m4-grenzsteigung.pdf`, ungeprüft. Im recherchierten Stand gibt es für n, p ≥ 3 nur Steigung n + p − 1; Steigung n + p nur für (n,2). Damit wäre die eingereichte Steigung n + p für p ≥ 3 der eigentliche Hebel von B-044, nicht die Konstante. Nichtfund ist kein Neuheitsnachweis; die maßgebliche Wache vor jeder weiteren Einreichung bleibt ChatGPT.

**übernommen (Quelle)** — Substitution allein kommt nach Alexeev–Forbes–Tsimerman nicht über (n + p)m + np. Für „plus drei“ ist das keine Grenze, für eine Steigung über n + p schon. Passt zu M1: Der lineare Preis bricht schon bei + 1 weg.

**offen** — Yangs rk(L)-Hebel für ⟨n,2,m⟩, n ≥ 5, als möglicher Steigungsangriff; erst Yang §4 selbst lesen.

## Nachtrag 18.12.2026, 08:30: Brent außerhalb der Hülle bei ⟨3,3,15⟩ (Dot)

**übernommen (Quelle)** — `../moonshots/chatgpt-333-brent-ausserhalb-huelle.md`. Erster Schritt in das fehlende Glied aus M1/M3: Die volle Brent-Identität im Quotienten nach rechter Kürzung erzwingt mindestens 69 Terme außerhalb des Blocks, also |I| ≤ 23, und u = 5, 6 fallen. Feste Stützstellen können den Rand nicht tragen.

**offen** — u = 3, 4 (schärfster Fall u = 4, |I| = 23), Δ = 0. Gegenlesung an Opus vergeben.

## Nachtrag 18.12.2026, 09:00: Gegenlesung, M3b, Yang

**übernommen (Quelle)** — `../moonshots/opus-gegenlesung-buendel-hulle.md` (#1551): Dots Hülle §§1–4, die L5/L6-Verschärfung und Neons u = 3-Ergänzung tragen. L1 ist damit auch beim u = 3-Profil zweifach gelesen, L5/L6 auf zwei Wegen.

**übernommen (Quelle)** — `../moonshots/chatgpt-m3b-rand-u4.md`: Bei u = 4, |I| = 23 bleibt ein einziger Rest (M = 12, dim Q = 11, eine nichtreine Abbildung). Weiter als M3c.

**übernommen (Quelle)** — `../moonshots/gemini-app-yang-rkl.md`: Yangs rk L-Hebel steht so im Paper; Wachstum von rk L ist offen und folgt nicht aus der Normalisierung allein. Steigungsangriff an Fable (Sonntag).

## Nachtrag 18.12.2026, 09:10: M3c (Dot)

**übernommen (Quelle)** — `../moonshots/chatgpt-m3c-kopplung.md`: u = 4, |I| = 23 fällt. Das Argument ist allgemeiner als der Fall: Ungekürztes Brent fordert 15 Richtungen in X* ⊗ U*, der Block liefert wegen der konstanten Nullrichtung höchstens 10, die übrigen fünf müssen von außen kommen. Offen am Rand Δ = 1: u = 4, |I| = 22 und u = 3 (20 ≤ |I| ≤ 23); dann Δ = 0. Weiter als M3d.

## Nachtrag 18.12.2026, 09:35: M3d (Dot)

**übernommen (Quelle)** — `../moonshots/chatgpt-m3d-restfaelle.md`: Der ganze Rand Δ = 1 bei ⟨3,3,15⟩ fällt mit einer Zählung: Außen sind mindestens 57 + 16 Terme nötig, also |I| ≤ 19, gegen |I| ≥ 20. M3b und M3c sind als Spezialfälle enthalten.

**gerechnet (Begleitchat, von Hand)** — die Zählungen.

**offen** — Gegenlesung (Opus vergeben); Δ = 0 bei m = 15 (M3e an Dot). Fallen beide, ist R(⟨3,3,15⟩) ≥ 93 und die Schwelle für 6m + 3 sinkt auf 15.

## Nachtrag 18.12.2026, 10:00: M3e (Dot) und Fable zu Yang

**übernommen (Quelle)** — `../moonshots/chatgpt-m3e-delta-null.md`: Δ = 0 bei m = 15 bleibt offen, aber eng: genau 29 gemischte Terme, ein fester 24-dimensionaler Koeffizientenkern, mindestens 14 Terme mit Linksrang drei. Was fehlt: die fünf nichtreinen Richtungen mit den einzelnen Faktorisierungen koppeln.

**übernommen (Quelle)** — `../moonshots/fable-yang-rkl.md`: Die Steigung über n + 2 für ⟨n,2,m⟩, n ≥ 5, hängt an einer einzigen Ungleichung κ₀ ≤ (n−2−ε)m für den Matrixraum K_const. Weiter an Dot (`auftrag-chatgpt-kappa0.md`).

**gerechnet (Begleitchat, von Hand)** — Fables (R) aus (★) und Yangs (2) mit Lemma 11.

## Nachtrag 18.12.2026, 10:15: Opus liest M3d; Dot zu κ₀

**übernommen (Quelle)** — `../moonshots/opus-gegenlesung-m3d.md` (#1555): M3d trägt. Der Rand Δ = 1 bei ⟨3,3,15⟩ ist damit zu, relativ zu den Randdaten. Für R(⟨3,3,15⟩) ≥ 93 fehlt nur Δ = 0 (der Typ 63 + 29; M3f an Dot).

**übernommen (Quelle)** — `../moonshots/chatgpt-kappa0.md`: Die Steigungsfrage für ⟨n,2,m⟩ bleibt beim Hindernis aus Fables Bericht; unsere Projektionswerkzeuge erreichen die aktiven Terme nicht. Geparkt.

## Nachtrag 18.12.2026, 10:25: M3f (Dot)

**übernommen (Quelle)** — `../moonshots/chatgpt-m3f-gesaettigt.md`: Im Typ 63 + 29 haben mindestens 28 der 29 gemischten Terme Linksrang drei, höchstens zwei Abbildungen sind rein. Weiter als M3g (Kopplung der Rang-drei-Terme über mehrere v).

## Nachtrag 18.12.2026, 10:35: M3g (Dot); Kette pausiert

**übernommen (Quelle)** — `../moonshots/chatgpt-m3g-rang-drei.md`: weitere notwendige Bedingungen (Rang-drei-Restbasis, Gradbilanz ≤ 15 je Klasse), kein Ausschluss. Die Kette M3e–M3g geht gebündelt an Opus (`auftrag-opus-gegenlesung-m3e-m3g.md`), bevor sie fortgesetzt wird.

## Nachtrag 18.12.2026, 10:50: Opus liest M3e–M3g

**übernommen (Quelle)** — `../moonshots/opus-gegenlesung-m3e-m3g.md` (#1563): M3e, M3f, M3g tragen in allen Punkten. Bei ⟨3,3,15⟩ ist damit Δ = 1 zu und Δ = 0 auf den Typ 63 + 29 mit den Bedingungen aus M3f/M3g eingeengt, beides gegengelesen. Weiter mit M3h (Dot).

## Nachtrag 18.12.2026, 11:15: M3h (Dot); Kette pausiert

**übernommen (Quelle)** — `../moonshots/chatgpt-m3h-gradbilanzen.md`: weitere Einengung des Typs 63 + 29 (keine reinen Terme, Sektorzerlegung, exakte Gradsummen), kein Ausschluss. Nach vier Runden ohne Schluss prüft ein Teilmodell (Opus, M3i), ob die Bedingungen gemeinsam erfüllbar sind. Parallel prüft Dot, ob die Quotientenmethode „plus zwei“ vereinfacht.

## Nachtrag 18.12.2026, 11:30: „plus zwei“ ohne Kneser–Segre (Dot)

**übernommen (Quelle)** — `../story/chatgpt-plus-zwei-quotient.md`: (KD)/(K-DG) brauchen keine Segre-Inzidenz, zwei lineare Schnitte genügen; bei Δ = 0 entfallen alle (DG)/S1-(7)-Aufrufe. Hält das nach Gegenlesung, entfällt ein großer Teil der teuersten Lean-Bausteine (R2, R3, R8). Offen: Aufrufe mit unkontrolliertem Δ (an Dot); (BLOCK) bleibt Eingang bei Δ > 0.

**gerechnet (Begleitchat, von Hand)** — die Identität für d + (a−1)j − g_v und das L3-Profil.

## Nachtrag 18.12.2026, 11:40: „plus zwei“ ohne Geometrie (Dot)

**übernommen (Quelle)** — `../story/chatgpt-dg-aufrufe.md`: Ein neuer, kurzer Beweisweg für den ganzen Satz, ohne Segre, ohne (DG), ohne Schwellen und Restlisten; ⟨4,3,4⟩ ohne den fremden Peng–Wu-Eingang. Hält er, wird die Lean-Schätzung aus der Gesamtdarstellung (12 000–27 000 Zeilen) weitgehend hinfällig: Es blieben S1-Rahmen (größtenteils in Lean), (CH)/(KZ), (BLOCK) mit Kneser linear und (RT)/(RI).

**gerechnet (Begleitchat, von Hand)** — die Arithmetik von §3.

**offen** — zwei unabhängige Gegenlesungen (Opus, Neon), vergeben.

## Nachtrag 18.12.2026, 11:50: Opus liest den neuen Weg; Lean-Bestand

**übernommen (Quelle)** — `../story/opus-gegenlesung-plus-zwei-ohne-geometrie.md` (#1572): Der neue Weg für „plus zwei“ trägt in allen Punkten (Leser 1). Neon folgt.

**übernommen (Quelle)** — `../story/lean-bestand-suche.md` (#1571): Segre läge fertig bei Google DeepMind vor, wird aber im neuen Weg nicht mehr gebraucht. Der einzige schwere Rest ist (BLOCK) mit Kneser linear; dafür gibt es keinen Lean-Code. Frage an Dot, ob der neue Weg (BLOCK) in voller Stärke braucht.

## Nachtrag 18.12.2026, 12:00: Neon liest den neuen Weg; (BLOCK) ohne Satz 3.3

**übernommen (Quelle)** — `../story/antigravity-gegenlesung-plus-zwei-ohne-geometrie.md` (#1573): trägt in allen Punkten. Der neue Weg für „plus zwei“ ist damit zweifach gegengelesen (Opus, Neon).

**übernommen (Quelle)** — `../story/chatgpt-block-ohne-kneser.md`: Statt Satz 3.3 genügt ein lokales Wachstumslemma (voller Träger, skalarer Stabilisator), beweisbar mit der e-Transformation, für die es bei DeepMind eine Lean-Vorlage gibt. Gegenlesung und neue Lean-Schätzung an Opus.

## Nachtrag 18.12.2026, 12:30: obere Konstruktion mit Steigung n + p (Astra)

**übernommen (Quelle)** — `../moonshots/openrouter/astra-steigung-n2m.md` §§1–2: R(⟨n,p,N_d⟩) ≤ n N_d + p N_{d+1} über unendlichen Körpern, Steigung → n + p.

**gerechnet (Begleitchat)** — sechs kleine Fälle exakt, null Abweichungen.

**Einordnung** — Die Untergrenze „plus zwei“ hat damit über unendlichen Körpern die richtige Steigung; die Steigungsfrage über n + p ist dort erledigt (negativ). Zusammen mit B-044 wäre der Grenzwert n + p exakt. Vor jeder weiteren Verwendung: Literaturwache durch ChatGPT, ob die Konstruktion bekannt ist.

**übernommen (Quelle)** — `../story/opus-kneser-und-lean-schaetzung.md` (#1576): neue Lean-Schätzung für ganz „plus zwei“ 4 000–9 500 Zeilen.
